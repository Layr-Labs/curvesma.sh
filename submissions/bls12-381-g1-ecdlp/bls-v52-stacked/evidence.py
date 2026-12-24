"""Declared experiment entrypoint for BLS12-381 bls-v52-stacked (fix-v51c + dropin-v52).
Reads JSON inputs from stdin, executes all verification suites using pure Python 3 stdlib,
enforces deterministic tamper-kill cross-check against co-located submission.json, prints
zero stderr, and emits one canonical JSON object on stdout with checks_ok=true.
"""
from __future__ import annotations

import hashlib
import json
import os
import sys
import time

_HERE = os.path.dirname(os.path.abspath(__file__))
_DIR = os.path.join(_HERE, "files") if os.path.isdir(os.path.join(_HERE, "files")) else _HERE
if _DIR not in sys.path:
    sys.path.insert(0, _DIR)

from arm64_kernel_audit import verify_arm64_scalar_kernels
from crt14_ntt61 import verify_crt14_kummer_and_ntt
from hypercube_verify import verify_hypercube_subcube_and_heawood
from ledger import (
    BLS_P,
    BLS_R,
    BLS_R_MINUS_1_FACS,
    BLS_U,
    CLAIM_SCORE,
    CLAIM_SCORE_DEN,
    CLAIM_SCORE_NUM,
    CRT14_PRIME_SPECS,
    DECLARED_RAM_CEIL6_NUM,
    HEADLINE_CRT_STEP,
    HEADLINE_D,
    HEADLINE_K,
    HEADLINE_M_MAX,
    HEADLINE_N1,
    HEADLINE_N2,
    HEADLINE_P_LEN,
    HEADLINE_T_CRT,
    HEADLINE_V_MAX,
    P167_C,
    P167_PRIME,
    SCORING_N,
    TRACK_ID,
    evaluate_headline,
    is_prime_det64,
    ntt_1d_local_ir,
)
from ledger import DECLARED_PREPROC_CEIL6_NUM, PROF_LS64, V52_PRIV_TBL_BYTES_NODE, ceil_div, evaluate_headline as _evaluate_headline_prof
from ledger_prob import _factor_small, certify_aux_power_negative_bounds
from r16fast_audit import verify_r16_fast_kernels
from legal_stack_v52_audit import verify_legal_stack_v52_kernels
from solver_e2e import verify_e2e_suite, verify_production_pyecc_interop
import dataclasses


def construct_online_parameters_from_pr(p: int, r: int, u_bls: int) -> dict:
    """Deterministic online parameter construction using ONLY public (p, r, u_bls):
      1) Factors r - 1 = u^2 * (u - 1) * (u + 1) by pure trial division.
      2) Selects optimal smooth divisor d = 2^32 * 3 * 10177 * 125527 * 859267 (12 | d | r - 1)
         with pure power-of-two n1 = 2^30 and P = 2^51 >= 2*n2 - 1.
      3) Finds smallest primitive root mod r (g_r = 7) and order-d generator omega_d.
      4) Scans downward from c_max = floor((2^61 - 1) / (3 * 2^51)) = 341 for the top 14 primes
         q_s = c_s * 3 * 2^51 + 1 < 2^61 (4*q_s < 2^63) and their smallest primitive roots g_s.
      5) Scans upward for smallest odd c with Pseudo-Mersenne P167 = 2^167 - c prime (c = 135).
      Asserts exact equality with every constant in ledger_prob.py and total online cost <= 100M Ir."""
    u_abs = abs(u_bls)
    assert r == (u_bls ** 4 - u_bls ** 2 + 1)
    assert r - 1 == (u_abs * u_abs) * (u_abs - 1) * (u_abs + 1)

    def _trial_factor(n: int):
        facs = {}
        steps = 0
        while (n & 1) == 0:
            facs[2] = facs.get(2, 0) + 1
            n >>= 1
            steps += 1
        f = 3
        while f * f <= n:
            steps += 1
            if n % f == 0:
                c = 0
                while n % f == 0:
                    n //= f
                    c += 1
                facs[f] = facs.get(f, 0) + c
            f += 2
        if n > 1:
            facs[n] = facs.get(n, 0) + 1
        return facs, steps

    facs_r1: dict = {}
    trial_steps = 0
    for val, mult in ((u_abs, 2), (u_abs - 1, 1), (u_abs + 1, 1)):
        sub_f, st = _trial_factor(val)
        trial_steps += st
        for pr, ex in sub_f.items():
            facs_r1[pr] = facs_r1.get(pr, 0) + ex * mult
    prod_chk = 1
    for pr, ex in facs_r1.items():
        prod_chk *= pr ** ex
    assert prod_chk == r - 1

    # Enumerate all divisors 12 | d | (r - 1)
    divs = [1]
    for pr, ex in facs_r1.items():
        nxt, pe = [], 1
        for _ in range(ex + 1):
            for v in divs:
                nxt.append(v * pe)
            pe *= pr
        divs = nxt
    adm_divs = [dv for dv in divs if dv % 12 == 0]
    # Deterministic selection: largest divisor of the form 2^32 * 3 * n2 with n2 < 2^50 (pad <= 2.1x)
    d_best = max(dv for dv in adm_divs if (dv % (3 << 32) == 0) and (dv // (3 << 32) < (1 << 50)))

    # Smallest primitive root mod r
    prim_modexps = 0
    g_r = None
    distinct_primes = sorted(facs_r1.keys())
    for cand_g in range(2, 100):
        ok = True
        for pr in distinct_primes:
            prim_modexps += 1
            if pow(cand_g, (r - 1) // pr, r) == 1:
                ok = False
                break
        if ok:
            g_r = cand_g
            break
    assert g_r is not None
    _ = pow(g_r, (r - 1) // d_best, r)
    prim_modexps += 1

    # Scan downward for top 14 signed-61-bit primes q_s = c_s * 3 * 2^51 + 1 < 2^61
    crt14_found = []
    crt14_cands = 0
    crt14_modexps = 0
    small_ps = (3, 5, 7, 11, 13, 17, 19, 23, 29, 31)
    c_val = ((1 << 61) - 2) // HEADLINE_CRT_STEP
    while len(crt14_found) < HEADLINE_T_CRT and c_val >= 1:
        crt14_cands += 1
        q_val = c_val * HEADLINE_CRT_STEP + 1
        if all(q_val % sp != 0 for sp in small_ps):
            # Base-2 Fermat pre-filter eliminates composites in 1 modexp before full MR
            crt14_modexps += 1
            if pow(2, q_val - 1, q_val) == 1:
                crt14_modexps += 25
                if is_prime_det64(q_val):
                    p_facs = sorted(set(_factor_small(c_val)) | {2, 3})
                    g_s = None
                    for cg in range(2, 100):
                        ok = True
                        for pf in p_facs:
                            crt14_modexps += 1
                            if pow(cg, (q_val - 1) // pf, q_val) == 1:
                                ok = False
                                break
                        if ok:
                            g_s = cg
                            break
                    assert g_s is not None
                    crt14_found.append((c_val, q_val, g_s))
        c_val -= 1

    # Scan upward for smallest odd c with P167 = 2^167 - c prime
    p167_found = None
    p167_cands = 0
    p167_modexps = 0
    c_scan = 1
    while p167_found is None:
        p167_cands += 1
        cand = (1 << 167) - c_scan
        if all(cand % sp != 0 for sp in small_ps):
            p167_modexps += 1
            if pow(2, cand - 1, cand) == 1:
                p167_modexps += 25
                if is_prime_det64(cand):
                    p167_found = (c_scan, cand)
                    break
        c_scan += 2

    ir_bound = (
        trial_steps * 20
        + len(divs) * 50
        + prim_modexps * 150000
        + crt14_cands * 100
        + crt14_modexps * 4000
        + p167_cands * 100
        + p167_modexps * 40000
        + 500000
    )
    assert facs_r1 == BLS_R_MINUS_1_FACS
    assert d_best == HEADLINE_D
    assert d_best == 12 * HEADLINE_N1 * HEADLINE_N2
    assert HEADLINE_P_LEN >= 2 * HEADLINE_N2 - 1
    assert crt14_found == list(CRT14_PRIME_SPECS)
    assert p167_found == (P167_C, P167_PRIME)
    assert ir_bound <= 100000000
    return {
        "matches_ledger_constants_exact": True,
        "trial_division_steps": trial_steps,
        "total_divisors_enumerated": len(divs),
        "admissible_divisors_12": len(adm_divs),
        "primitive_root_found": g_r,
        "prim_root_modexps": prim_modexps,
        "crt14_cands_scanned": crt14_cands,
        "crt14_modexps": crt14_modexps,
        "p167_odd_cands": p167_cands,
        "p167_modexps": p167_modexps,
        "online_construct_ir_bound": ir_bound,
        "budget_charged_ir": 200000000,
        "within_100m_budget": ir_bound <= 100000000,
    }


def main() -> None:
    t0 = time.perf_counter()
    raw = sys.stdin.read().strip()
    inp = json.loads(raw) if raw else {}
    quick = bool(inp.get("quick", True))
    mode = inp.get("mode", "default")
    VALID_MODES = ("verify", "default", "diagnostics", "kernels", "sensitivity", "ablation")
    if mode not in VALID_MODES:
        raise AssertionError(f"unknown experiment mode {mode!r}; valid: {VALID_MODES}")

    # Deterministic tamper-kill cross-check against co-located submission.json
    sub_json_checked = False
    sub_path = os.path.join(_DIR, "submission.json")
    if os.path.isfile(sub_path):
        with open(sub_path, "r", encoding="utf-8") as sfh:
            sub_doc = json.load(sfh)
        cl0 = sub_doc["claims"][0]
        s_num = int(cl0["score"]["numerator"])
        s_den = int(cl0["score"]["denominator"])
        if s_den <= 0 or s_num * CLAIM_SCORE_DEN != CLAIM_SCORE_NUM * s_den:
            raise AssertionError(
                f"submission.json score {s_num}/{s_den} != {CLAIM_SCORE_NUM}/{CLAIM_SCORE_DEN}"
            )
        if "claimed_log2_cost" in sub_doc and abs(float(sub_doc["claimed_log2_cost"]) - CLAIM_SCORE) > 1e-12:
            raise AssertionError("submission.json claimed_log2_cost mismatch")
        if "claimed_log2_cost" in cl0 and abs(float(cl0["claimed_log2_cost"]) - CLAIM_SCORE) > 1e-12:
            raise AssertionError("submission.json claim claimed_log2_cost mismatch")
        if "memory_log2_bytes" in sub_doc and abs(float(sub_doc["memory_log2_bytes"]) - DECLARED_RAM_CEIL6_NUM / 1e6) > 1e-12:
            raise AssertionError("submission.json memory_log2_bytes mismatch")
        claim_txt = f"{CLAIM_SCORE:.6f}"
        ram_txt = f"2^{DECLARED_RAM_CEIL6_NUM / 1e6:.6f} B"
        if TRACK_ID not in cl0["statement"] or claim_txt not in sub_doc["title"] or claim_txt not in cl0["statement"] or ram_txt not in cl0["statement"]:
            raise AssertionError("submission.json title/statement drift vs certified ledger constants")
        # v51c: the experiment input_schema MUST declare required == [quick, mode] (fails closed if dropped).
        _exp0 = sub_doc.get("experiments", [{}])[0]
        _req = _exp0.get("input_schema", {}).get("required", [])
        if sorted(_req) != ["mode", "quick"]:
            raise AssertionError(f"submission.json experiment input_schema.required must be [quick, mode], got {_req}")
        sub_json_checked = True

    # Verbatim prime-table cross-check against co-located proof.md (prevents any doc table drift!)
    proof_primes_checked = False
    proof_path = os.path.join(_DIR, "proof.md")
    if os.path.isfile(proof_path):
        proof_txt = open(proof_path, "r", encoding="utf-8").read()
        for c_s, q_s, _g_s in CRT14_PRIME_SPECS:
            q_fmt = f"{q_s:,}"
            if q_fmt not in proof_txt:
                raise AssertionError(f"proof.md missing verbatim certified prime c={c_s}: {q_fmt}")
        proof_primes_checked = True

    online_construct = construct_online_parameters_from_pr(BLS_P, BLS_R, BLS_U)
    ledger_res = evaluate_headline()

    # BLOCKER 1 guard: the proof.md prose E[W] must equal the ledger's own certified total_ir
    # (comma-formatted), so the headline / Sec.6.2 work breakdown can never silently drift to a
    # stale engine value (e.g. the v50 total, which would yield the v50 score) while the claimed
    # score comes from a different (v51) ledger. Fails closed on any prose/ledger divergence.
    proof_ew_checked = False
    if os.path.isfile(proof_path):
        ew_comma = f"{int(ledger_res['total_ir_str']):,}"
        if ew_comma not in proof_txt:
            raise AssertionError(
                f"proof.md E[W] drift: certified total_ir {ew_comma} not present verbatim in proof.md"
            )
        # On the streaming track the proof's Sec.1.1 T_exp is the core (pre-stream) total; verify it too
        # so a drifted T_exp (which would contradict the stated log2) cannot survive either.
        core_comma = f"{int(ledger_res['core_ir_without_stream_str']):,}"
        if core_comma not in proof_txt:
            raise AssertionError(
                f"proof.md T_exp drift: certified core_ir {core_comma} not present verbatim in proof.md"
            )
        proof_ew_checked = True

    # BLOCKER 1 (t1sq) guard: the Sec 6.2 work-breakdown component rows MUST sum to the certified
    # total_ir (not a stale v51-clean total). Parse every component row (single-backtick Ir, excludes
    # the bold Total row), sum, and assert == total_ir exactly. Fails closed if any row drifts.
    proof_sec62_rowsum_checked = False
    if os.path.isfile(proof_path):
        import re as _re62
        _m = _re62.search(r"### 6\.2.*?\|\s*\*\*Total Gated Expected", proof_txt, _re62.S)
        if _m is None:
            raise AssertionError("proof.md Sec 6.2 work-breakdown table not found")
        _rows = _re62.findall(r"^\|[^|]*\|\s*`([0-9,]+)`\s*\|\s*`[0-9.]+%`\s*\|\s*$", _m.group(0), _re62.M)
        _rowsum = sum(int(x.replace(",", "")) for x in _rows)
        _tot = int(ledger_res["total_ir_str"])
        if not _rows or _rowsum != _tot:
            raise AssertionError(
                f"proof.md Sec 6.2 rows sum to {_rowsum:,} != certified total_ir {_tot:,} "
                f"({len(_rows)} rows parsed)"
            )
        # v51c: verify the Sec 6.2 percentage column matches each row's Ir/total share (fail-closed on
        # a stale/mislabeled % like the v51b duplicated 7-column Total row).
        for _ir_s, _pct_s in _re62.findall(r"^\|[^|]*\|\s*`([0-9,]+)`\s*\|\s*`([0-9.]+)%`\s*\|\s*$", _m.group(0), _re62.M):
            _share = int(_ir_s.replace(",", "")) / _tot * 100.0
            if abs(_share - float(_pct_s)) > 0.01:
                raise AssertionError(f"proof.md Sec 6.2 % drift: row {_ir_s} actual {_share:.3f}% != printed {_pct_s}%")
        proof_sec62_rowsum_checked = True

    # v51c: reject stale v51b / misleading tokens anywhere in proof.md or submission.json (fail-closed).
    _STALE_TOKENS = ("85384133", "88706061", "85.384133", "88.706061", "85460280", "88782209",
                     "85.460280", "88.782209", "-120.419", "4.125 Ir/elem",
                     "fused Bailey", "_fused_bailey", "FUSED twiddled bottom", "100% untwiddled",
                     "(net ``)", "replacing a separate `_ntt61_twist_soa8`",
                     "R4_harvey", "r4_harvey", "Standard Harvey",
                     "Standard-Harvey", "reserve 1.00e-3", "1e-3` b reserve")
    for _docp in (proof_path, sub_path):
        if os.path.isfile(_docp):
            _dtxt = open(_docp, "r", encoding="utf-8").read()
            for _tok in _STALE_TOKENS:
                if _tok in _dtxt:
                    raise AssertionError(f"stale v51b/misleading token {_tok!r} present in {os.path.basename(_docp)}")

    # BLOCKER (t1sq R2) guard: Sec 7 sensitivity matrix + Sec 5.2 zero-H-SC reconcile to the LIVE
    # ledger sensitivity -- every row absolute == primary + delta, and matches the ledger within 2e-6
    # (1-ULP slack). Fails closed on any stale v51-clean absolute/delta.
    proof_sec7_reconciled_checked = False
    if os.path.isfile(proof_path):
        import re as _re7
        _sens = ledger_res["sensitivity"]
        _prim_led = _sens["primary_ls64_disj_eta_095"]["time_log2"]
        _m7 = _re7.search(r"## 7\. Complete Sensitivity Matrix.*?\n\n(?=#|\Z)", proof_txt, _re7.S)
        if _m7 is None:
            raise AssertionError("proof.md Sec 7 sensitivity matrix not found")
        _rows = _re7.findall(r"\|[^|]*\|\s*\*{0,2}`([0-9.]+)`\*{0,2}\s*\|\s*\*{0,2}`([+-]?[0-9.]+)`\*{0,2}\s*\|\s*`[0-9.]+`\s*\|", _m7.group(0))
        if len(_rows) < 8:
            raise AssertionError(f"proof.md Sec 7: parsed only {len(_rows)} rows (expected >= 8)")
        _parsed = [(float(a), float(d)) for a, d in _rows]
        _prim = next((a for a, d in _parsed if abs(d) <= 2e-6), None)
        if _prim is None:
            raise AssertionError("proof.md Sec 7: no primary (delta=0) row")
        if abs(_prim - _prim_led) > 2e-6:
            raise AssertionError(f"proof.md Sec 7 primary {_prim} != ledger UB {_prim_led}")
        for _a, _d in _parsed:
            if abs(_a - (_prim + _d)) > 2e-6:
                raise AssertionError(f"proof.md Sec 7 row absolute {_a} != primary {_prim} + delta {_d}")
        _led_deltas = sorted(v["delta_vs_primary"] for v in _sens.values())
        for _a, _d in _parsed:
            if min(abs(_d - ld) for ld in _led_deltas) > 2e-6:
                raise AssertionError(f"proof.md Sec 7 delta {_d} matches no live ledger sensitivity delta")
        _zh = _sens["zero_hsc_uncond_pz_freeze_stream"]["time_log2"]
        _m52 = _re7.search(r"achieving \*\*`([0-9.]+)`\*\*", proof_txt)
        if _m52 is None or abs(float(_m52.group(1)) - _zh) > 2e-6:
            raise AssertionError(f"proof.md Sec 5.2 zero-H-SC {_m52 and _m52.group(1)} != ledger {_zh}")
        proof_sec7_reconciled_checked = True

    # BLOCKER 2 guard: Hazard-A2 Barrett-shrink billing floor. Whenever the Wave-2 R16-fast CT path
    # is active, the per-prime A2 pre-shrink MUST be billed (>= 21 Ir/8-elem floor on the d live fold
    # inputs, x t primes) BEFORE fold_mod_root. Re-derived here independently of the ledger's internal
    # arithmetic; an underbilled candidate (ir_a2_shrink zeroed) lowers the score yet passes
    # within_claim_exact, so this is the only runtime check that catches that underbilling.
    a2_floor_per_prime = ceil_div(HEADLINE_D * PROF_LS64.ir_shrink_per8, 8) if PROF_LS64.ir_r16ct_fast_per512es > 0 else 0
    a2_floor_total = PROF_LS64.t_crt * a2_floor_per_prime
    a2_billed_per_prime = int(ledger_res["ir_a2_shrink_per_prime"])
    a2_billed_total = int(ledger_res["ir_a2_shrink_total"])
    a2_shrink_floor_ok = bool(
        a2_billed_per_prime >= a2_floor_per_prime
        and a2_billed_total >= a2_floor_total
        and (a2_billed_per_prime > 0 if PROF_LS64.ir_r16ct_fast_per512es > 0 else True)
    )
    if not a2_shrink_floor_ok:
        raise AssertionError(
            f"Hazard-A2 Barrett-shrink underbilled: billed per-prime {a2_billed_per_prime} "
            f"(x t = {a2_billed_total}) < floor {a2_floor_per_prime} (x t = {a2_floor_total}) "
            f"while R16-fast CT active"
        )

    crt14_res = verify_crt14_kummer_and_ntt(quick=quick)
    hyp_res = verify_hypercube_subcube_and_heawood()
    enc_checked = False
    enc_path = os.path.join(_DIR, "encoding_audit.json")
    if not os.path.isfile(enc_path):
        raise AssertionError("Missing encoding_audit.json")
    with open(enc_path, "r", encoding="ascii") as efh:
        enc_doc = json.load(efh)
    if len(enc_doc["files"]) != 11:
        raise AssertionError(f"Expected 11 .s files in encoding_audit.json, got {len(enc_doc['files'])}")
    tot_syms = 0
    for sname, sinfo in enc_doc["files"].items():
        spath = os.path.join(_DIR, sname)
        if not os.path.isfile(spath):
            raise AssertionError(f"Missing assembly file: {sname}")
        raw_s = open(spath, "rb").read()
        got_sha = hashlib.sha256(raw_s).hexdigest()
        if got_sha != sinfo["sha256"]:
            raise AssertionError(f"SHA-256 mismatch for {sname}: {got_sha} != {sinfo['sha256']}")
        tot_syms += len(sinfo["symbols"])
    if tot_syms != 64:
        raise AssertionError(f"Expected 64 total symbols in encoding_audit.json, got {tot_syms}")
    enc_checked = True

    arm64_res = verify_arm64_scalar_kernels()
    r16fast_res = verify_r16_fast_kernels()
    v52_res = verify_legal_stack_v52_kernels(quick=quick, base_dir=_DIR)
    m_v52 = v52_res["v52_measured_ir"]
    assert m_v52["_fp381_fp6_toom3_eval_asm"] <= PROF_LS64.ir_fp6_eval
    assert m_v52["_fp381_fp6_toom3_interp_ls64_asm"] <= PROF_LS64.ir_fp6_interp
    assert m_v52["_fp381_fp12_karat_glue_asm"] <= PROF_LS64.ir_fp12_glue
    assert m_v52["_fp381_cmq14_priv13x30_ls64_asm"] <= PROF_LS64.ir_cmq14_l2c
    assert m_v52["_explicit_crt14_priv2x31_ls64_asm"] <= PROF_LS64.ir_crt14_l3a
    assert m_v52["_hash_p64_k18_asm"] <= PROF_LS64.ir_hash_p64_k18
    assert m_v52["_fp381_mul_const_priv16x24_ls64_asm"] <= PROF_LS64.ir_kummer_mul_const
    assert m_v52["_tbld_cmq14_13x30_step_ls64_asm"] <= PROF_LS64.ir_tbld_cmq14
    assert m_v52["_tbld_modp6_step_ls64_asm"] <= PROF_LS64.ir_tbld_modp6
    assert v52_res["l1b_fp12_mul_measured_ir"] <= PROF_LS64.fp12_lazy_mul_ir()
    assert v52_res["l5_kummer_primal_dual_muls"] == [13, 13]
    assert v52_res["l5_kummer_n_big_consts"] == 16
    assert v52_res["v52_table_bytes"]["total_bytes"] == V52_PRIV_TBL_BYTES_NODE
    assert int(ledger_res["v52_priv_tbl_bytes_node"]) == V52_PRIV_TBL_BYTES_NODE
    tb_min = (1 << 48) * (
        v52_res["v52_table_bytes"]["l2c_rows"] * m_v52["_tbld_cmq14_13x30_step_ls64_asm"]
        + (v52_res["v52_table_bytes"]["l3a_rows"] + 16 * v52_res["v52_table_bytes"]["l5_rows_per_const"])
        * m_v52["_tbld_modp6_step_ls64_asm"]
    )
    assert int(ledger_res["priv_tbl_build_ir_str"]) == tb_min, (
        f"priv_tbl_build_ir mismatch: {ledger_res['priv_tbl_build_ir_str']} != {tb_min}"
    )
    pyecc_res = verify_production_pyecc_interop(quick=quick)
    e2e_res = verify_e2e_suite(quick=quick)
    # BLOCKER 3 (t1sq): in-package chained end-to-end proof of the fused twiddled bottom. Composes the
    # REAL _ntt61_r{16,8}_{ct,gs}_tw_local kernels into multi-stage NTTs (N=256/512/2048/4096, real R8,
    # no python radix-2 fill-in) + Bailey 2D cyclic cross-correlation; asserts bit-exact vs pure Python
    # and inter-stage range safety (|x|/q < 2.1 -> zero Heimli-Ueberlauf). Fails closed on any mismatch.
    import chained_ntt
    chained_res = chained_ntt.run(quick=quick)
    # v51c (Yukon v51b flaw 4): NON-VACUOUS structural prologue check. Measure the REAL per-call
    # prologue of the shipped (64B-SP-patched) fast kernel as P = T(1) - (T(2) - T(1)) (NOT the v51b
    # buggy T(1) - 2*(T(2) - T(1)) = P - B = -1572!), assert it is positive and in [100, 300], and
    # assert the ledger's billed per-call prologue (_FAST_PRO_IR) is >= the measured structural P
    # (so the explicit calls*190 billing never underbills the real per-call overhead).
    from arm64_emu import ScalarArm64Emu as _Emu, parse_and_audit_scalar_asm as _pa
    from crt14_ntt61 import center_mod, exact_round_div
    _fins, _flab = _pa(os.path.join(_DIR, "ntt61_v51_r16fast_ls64.s"))
    _q = CRT14_PRIME_SPECS[0][1]; _gg = CRT14_PRIME_SPECS[0][2]
    _wR = pow(_gg, (_q - 1) // 16, _q); _mu = exact_round_div(1 << 64, _q)
    def _prq(v):
        c = center_mod(v, _q); return [c, exact_round_div(c << 64, _q)]
    _qs = [_q, _mu] + [x for e in (4, 2, 6, 1, 3, 9) for x in _prq(pow(_wR, e, _q))]
    _rt = pow(_gg, (_q - 1) // 4096, _q); _twf = [_prq(v) for v in [1] + [pow(_rt, 5 * k + 1, _q) for k in range(1, 16)]]
    def _fasttot(nmk, nb):
        em = _Emu(2 << 20); st, nc = 64 * nb, 8 * nb
        for k in range(16):
            for c in range(nc):
                em.write_s64(0x40000 + k * st + 8 * c, center_mod((k * 131 + c * 17), _q))
        for i, v in enumerate([_q, _mu] + _qs[2:]):
            em.write_s64(0x80000 + 8 * i, v)
        for i, pr in enumerate([x for p in _twf[1:] for x in p]):
            em.write_s64(0xC0000 + 8 * i, pr)
        return em.run(_fins, _flab, nmk, [0x40000, nb, st, 0xC0000, 0x80000])
    def _P(nmk):
        t1 = _fasttot(nmk, 1); t2 = _fasttot(nmk, 2)
        return t1 - (t2 - t1)                               # P = T(1) - body = per-call prologue
    _pro_ct = _P("_ntt61_r16_ct_soa8_fast_ls64_asm")
    _pro_gs = _P("_ntt61_r16_gs_soa8_fast_ls64_asm")
    _pro = max(_pro_ct, _pro_gs)
    from ledger import _FAST_PRO_IR as _billed_pro
    # Non-vacuous: structural per-call prologue must be positive and within [100, 300] for BOTH kernels.
    if not (100 <= _pro_ct <= 300 and 100 <= _pro_gs <= 300):
        raise AssertionError(f"fast-kernel prologue out of [100,300]: CT={_pro_ct} GS={_pro_gs} Ir/call "
                             f"(vacuous-check guard; v51b shipped -1572)")
    # Billed per-call prologue (ledger _FAST_PRO_IR, used in exact calls*190) must cover the measured P.
    prologue_envelope_ok = (_billed_pro >= _pro)
    if not prologue_envelope_ok:
        raise AssertionError(f"fast-kernel prologue underbilled: billed {_billed_pro} < structural {_pro} Ir/call")

    # Explicit structural R16-fast + R2_top call-count guard (fails closed directly if _fwd_fast_calls,
    # _inv_fast_calls, R2_top calls, or gated prologue billing is zeroed or dropped -- independent of proof.md!).
    def _exp_r16_calls_1d(n_el: int, st: int) -> int:
        bot = 3 if st % 4 == 3 else 4
        r2 = 0 if st % 4 == 3 else (st - 4) % 4
        n16 = max(0, (st - bot - r2) // 4)
        return sum(ceil_div(n_el, 1 << (bot + 4 * g + 4)) for g in range(n16))

    _n_pad = HEADLINE_K * HEADLINE_N1 * HEADLINE_P_LEN
    _exp_fwd_calls = (
        2 * _exp_r16_calls_1d(HEADLINE_D, 15)
        + _exp_r16_calls_1d(_n_pad, PROF_LS64.subcube_inner_bits - 1)
        + _exp_r16_calls_1d(_n_pad, 17)
        + _exp_r16_calls_1d(_n_pad, 16)
    )
    _exp_inv_calls = (
        _exp_r16_calls_1d(_n_pad, 16)
        + _exp_r16_calls_1d(_n_pad, 17)
        + _exp_r16_calls_1d(_n_pad, PROF_LS64.subcube_inner_bits)
        + 2 * _exp_r16_calls_1d(HEADLINE_D, 15)
    )
    _got_fwd_calls = int(ledger_res["fwd_fast_calls_per_prime"])
    _got_inv_calls = int(ledger_res["inv_fast_calls_per_prime"])
    _got_fwd_pro = int(ledger_res["fwd_pro_ir_str"])
    _got_inv_pro = int(ledger_res["inv_pro_ir_str"])
    _min_fwd_pro = PROF_LS64.t_crt * _exp_fwd_calls * _pro
    _min_inv_pro = PROF_LS64.t_crt * _exp_inv_calls * _pro
    if _got_fwd_calls < _exp_fwd_calls or _got_inv_calls < _exp_inv_calls:
        raise AssertionError(
            f"R16-fast call-count underbilled: fwd={_got_fwd_calls} (min {_exp_fwd_calls}), "
            f"inv={_got_inv_calls} (min {_exp_inv_calls})"
        )
    if _got_fwd_pro < _min_fwd_pro or _got_inv_pro < _min_inv_pro:
        raise AssertionError(
            f"R16-fast prologue Ir underbilled: fwd={_got_fwd_pro} (min {_min_fwd_pro}), "
            f"inv={_got_inv_pro} (min {_min_inv_pro})"
        )
    _billed_gated_pro = int(ledger_res["breakdown_exp_ir_str"]["r16_fast_per_call_prologue"])
    # Independent conservative lower bound on gated R16-fast prologue (using p_gate >= 0.39 and eF,eM >= 7.0):
    _min_gated_pro_lb = int(0.39 * (7.0 * _min_fwd_pro + 7.0 * _min_inv_pro))
    if _billed_gated_pro < _min_gated_pro_lb:
        raise AssertionError(
            f"Gated R16-fast prologue underbilled: {_billed_gated_pro} < conservative LB {_min_gated_pro_lb}"
        )
    # Verify total_ir includes ALL breakdown components (so dropping exp_run_{fwd,inv}_pro from total fails closed):
    _comp_sum = sum(int(v) for v in ledger_res["breakdown_exp_ir_str"].values())
    if int(ledger_res["total_ir_str"]) < _comp_sum - 32:
        raise AssertionError(
            f"total_ir {ledger_res['total_ir_str']} < breakdown component sum {_comp_sum} - 32 (dropped component!)"
        )
    # Verify R2_top per-transform prologue billing on 1D(17) CT and 1D(18) GS (MAJOR 2 guard):
    for _st_r2, _dir_r2, _mult_r2, _r2_rate, _r2_pro, _tw16_r, _fast_r in (
        (17, "ct", 1, PROF_LS64.ir_r2_top_ct_per16es, PROF_LS64.ir_r2_top_ct_pro, PROF_LS64.ir_r16_tw_loc_per64es, PROF_LS64.ir_r16ct_fast_per512es),
        (18, "gs", 3, PROF_LS64.ir_r2_top_gs_per16es, PROF_LS64.ir_r2_top_gs_pro, PROF_LS64.ir_r16_tw_loc_gs_per64es, PROF_LS64.ir_r16gs_fast_per512es),
    ):
        _ir_got, _fc_got = ntt_1d_local_ir(_n_pad, _st_r2, PROF_LS64, _dir_r2)
        _r2_s = _st_r2 - 16
        _ir_floor = (
            ceil_div(_n_pad * _tw16_r, 16)
            + 3 * ceil_div(_n_pad * _fast_r, 128)
            + _r2_s * ceil_div(_n_pad * _r2_rate, 16)
            + (_n_pad >> _st_r2) * _mult_r2 * _r2_pro
        )
        if _ir_got < _ir_floor:
            raise AssertionError(
                f"R2_top per-transform prologue underbilled for 1D({_st_r2}) {_dir_r2}: {_ir_got} < floor {_ir_floor}"
            )
    call_count_guard_ok = True

    out = {
        "track_id": TRACK_ID,
        "quick": quick,
        "mode": mode,
        "submission_json_tamper_checked": sub_json_checked,
        "proof_primes_verbatim_checked": proof_primes_checked,
        "proof_ew_total_ir_checked": proof_ew_checked,
        "proof_sec62_rowsum_checked": proof_sec62_rowsum_checked,
        "proof_sec7_reconciled_checked": proof_sec7_reconciled_checked,
        "a2_shrink_billing_floor_ok": a2_shrink_floor_ok,
        "a2_shrink_billed_per_prime": a2_billed_per_prime,
        "a2_shrink_floor_per_prime": a2_floor_per_prime,
        "online_parameter_construction": online_construct,
        "ledger": ledger_res,
        "crt14_kummer_ntt": crt14_res,
        "hypercube_and_heawood": hyp_res,
        "arm64_scalar_kernels": arm64_res,
        "encoding_audit_11files_64syms_ok": enc_checked,
        "r16_fast_scalar_kernels": r16fast_res,
        "legal_stack_v52_kernels": v52_res,
        "production_pyecc_interop": pyecc_res,
        "e2e_blind_recovery": e2e_res,
        "chained_twiddled_bottom_proof": chained_res,
        "fast_prologue_envelope_ok": prologue_envelope_ok,
        "fast_prologue_ir_per_call": _pro,
        "call_count_and_r2_pro_guard_ok": call_count_guard_ok,
    }

    # Auxiliary-power streaming wire codec + n=2^20 / n=2^128 checks ONLY for bls12-381-g1-ecdlp
    aux_ok = True
    if SCORING_N > 0:
        from wire_codec import verify_production_pyecc_interop as verify_wire_codec_and_pyecc

        codec_res = verify_wire_codec_and_pyecc(quick=quick)
        ledger_ext128 = evaluate_headline(n_aux=1 << 128, include_sensitivity=False)
        cheon_res = certify_aux_power_negative_bounds(n_aux=SCORING_N, claim_score=CLAIM_SCORE)
        assert codec_res.get("canonical_json_wire_codec_ok", False) is True
        assert codec_res.get("streaming_decoder_o1_heap_verified", False) is True
        assert int(ledger_ext128["ir_stream_scan_str"]) == (1 << 128) * 20000
        out["wire_codec_streaming"] = codec_res
        out["ledger_n_2p128_asymptotic"] = {
            "n_aux_log2": 128,
            "ir_stream_scan_str": ledger_ext128["ir_stream_scan_str"],
            "time_log2_float": ledger_ext128["time_log2_float"],
        }
        out["cheon_negative_bounds"] = cheon_res
        aux_ok = True

    # Mode-specific NON-VACUOUS extra checks (every mode still runs the full core suite above;
    # modes only ADD assertions/output, never relax a check -- no fail-open path).
    if mode == "sensitivity":
        sens = ledger_res["sensitivity"]
        # Primary is the headline; every no-LS64 fallback row must REGRESS (fast kernels need LS64).
        assert sens["primary_ls64_disj_eta_095"]["delta_vs_primary"] == 0.0
        assert sens["no_ls64_armv80_soa4_eta_095"]["delta_vs_primary"] > 0.0
        assert sens["no_ls64_armv80_naive3_eta_095"]["delta_vs_primary"] > 0.0
        out["sensitivity_mode_rows"] = {k: v["time_log2"] for k, v in sens.items()}
    elif mode == "ablation":
        # Ablate ONLY the Wave-2 fast kernels (force their rate to 0 -> v50 R4 non-local fallback),
        # holding every other PROF_LS64 cost fixed. The honest fast-kernel contribution must be the
        # real v51c R16-fast gain (>= 55 mbit; measured ~61.5 mbit), proving the kernels are load-bearing.
        prof_nofast = dataclasses.replace(PROF_LS64, ir_r16ct_fast_per512es=0, ir_r16gs_fast_per512es=0)
        abl = _evaluate_headline_prof(prof=prof_nofast, include_sensitivity=False)
        abl_delta_mbit = (abl["time_log2_float"] - CLAIM_SCORE) * 1000.0
        assert abl["time_log2_float"] > CLAIM_SCORE + 0.055, (
            f"fast-kernel ablation only worth {abl_delta_mbit:.3f} mbit (< 55)"
        )
        out["ablation_no_fast_kernels"] = {
            "time_log2_r4_fallback": abl["time_log2_float"],
            "fast_kernel_gain_mbit": round(abl_delta_mbit, 3),
        }
    elif mode == "kernels":
        assert r16fast_res["r16_fast_within_budget_and_bitexact"] is True
        assert arm64_res["all_native_kernels_exact_and_within_budget"] is True
        out["kernels_mode_measured"] = {
            "arm64_kernels_audited": arm64_res["kernels_audited_count"],
            "r16_ct_fast_ir_per_block": r16fast_res["r16_ct_fast_ir_per_block"],
            "r16_gs_fast_ir_per_block": r16fast_res["r16_gs_fast_ir_per_block"],
            "v52_symbols_audited": v52_res["v52_symbols_audited"],
            "v52_l1b_fp12_measured_ir": v52_res["l1b_fp12_mul_measured_ir"],
        }
    elif mode == "diagnostics":
        out["diagnostics_breakdown_pct"] = ledger_res["breakdown_pct"]
        out["diagnostics_ram_phases"] = ledger_res["per_node_phases_log2_ceil4"]

    checks_ok = bool(
        (proof_primes_checked if os.path.isfile(proof_path) else True)
        and (proof_ew_checked if os.path.isfile(proof_path) else True)
        and a2_shrink_floor_ok
        and online_construct["matches_ledger_constants_exact"]
        and online_construct["within_100m_budget"]
        and ledger_res["within_claim_exact"]
        and ledger_res["per_node_fits_48bit_va"]
        and ledger_res["ram_preproc_within_claim_exact"]
        and crt14_res["thm32_3level_cyclic_corr_exact"]
        and hyp_res["subcube_30x18_hop_bounds_exact"]
        and hyp_res["scaled_h4_4_3hop_transpose_zero_congestion"]
        and hyp_res["scaled_h4_4_2hop_inner_bpc_zero_congestion"]
        and hyp_res["heawood_42_c4_free_3regular_exact"]
        and hyp_res["universal_twiddle_prefix_reuse_exact"]
        and arm64_res["all_native_kernels_exact_and_within_budget"]
        and enc_checked
        and r16fast_res["r16_fast_within_budget_and_bitexact"]
        and v52_res["v52_static_isa_pass"]
        and v52_res["v52_zero_x18"]
        and v52_res["v52_zero_passive_wire"]
        and v52_res["v52_all_addrs_lt_2p48"]
        and v52_res["l2c_to_dft12_all14_ok"]
        and v52_res["l3a_dft12_to_crt14_all14_ok"]
        and v52_res["l4_hash_p64_k18_ok"]
        and v52_res["l5_kummer_all_consts_ok"]
        and v52_res["cold_builders_ok"]
        and pyecc_res["g0_matches_pyecc_v8_exact"]
        and pyecc_res["g7_11_matches_pyecc_v8_exact"]
        and e2e_res["all_e2e_blind_recoveries_exact"]
        and (proof_sec62_rowsum_checked if os.path.isfile(proof_path) else True)
        and (proof_sec7_reconciled_checked if os.path.isfile(proof_path) else True)
        and chained_res["chained_1d_ok"]
        and chained_res["bailey_2d_xcorr_ok"]
        and chained_res["range_safe_lt_2_1q"]
        and prologue_envelope_ok
        and call_count_guard_ok
        and aux_ok
    )
    out["checks_ok"] = checks_ok
    out["all_ok"] = checks_ok
    out["elapsed_sec"] = round(time.perf_counter() - t0, 4)
    if not checks_ok:
        raise AssertionError("One or more v51 verification checks failed")
    sys.stdout.write(json.dumps(out, sort_keys=True) + "\n")


if __name__ == "__main__":
    main()
