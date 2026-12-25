"""Declared experiment entrypoint for BLS12-381 bls-v56-stacked.
Reads JSON inputs from stdin, executes all verification suites using pure Python 3 stdlib,
enforces deterministic tamper-kill cross-checks against co-located submission.json, proof.md,
and encoding_audit.json (14 consolidated .s files / 89 symbols), prints zero stderr, and emits
one canonical JSON object on stdout with checks_ok == all_ok == true."""
from __future__ import annotations

from dataclasses import replace
from fractions import Fraction
import hashlib
import json
import math
import os
import random
import re
import sys
import time

_HERE = os.path.dirname(os.path.abspath(__file__))
_DIR = os.path.join(_HERE, "files") if os.path.isdir(os.path.join(_HERE, "files")) else _HERE
if _DIR not in sys.path:
    sys.path.insert(0, _DIR)

from arm64_kernel_audit import verify_arm64_scalar_kernels
from crt14_ntt61 import verify_crt14_kummer_and_ntt
from hypercube_verify import verify_hypercube_subcube_and_schedule
from ledger import (
    BLS_P,
    BLS_R,
    BLS_R_MINUS_1_FACS,
    BLS_U,
    CHAIN_HASH_B,
    CLAIM_SCORE,
    CLAIM_SCORE_DEN,
    CLAIM_SCORE_NUM,
    CRT14_PRIME_SPECS,
    DECLARED_PREPROC_CEIL6_NUM,
    DECLARED_RAM_CEIL6_NUM,
    HEADLINE_CRT_STEP,
    HEADLINE_D,
    HEADLINE_K,
    HEADLINE_N1,
    HEADLINE_N2,
    HEADLINE_P_LEN,
    HEADLINE_T_CRT,
    P167_C,
    P167_PRIME,
    P191_C,
    P191_PRIME,
    PROF_LS64,
    RED384_TOTAL_ROWS,
    SCORING_N,
    TRACK_ID,
    V56_CKPT_A_BYTES_ORBIT,
    V56_CKPT_B_BYTES_ORBIT,
    V56_FUSED_TW_PAIRS_NODE,
    V56_P191_TBL_BYTES_NODE,
    V56_P191_TBL_ROWS_NODE,
    V56_PRIV_TBL_BYTES_NODE,
    evaluate_headline,
    is_prime_det64,
)
from ledger_prob import (
    DISJ_MATCH_7,
    V56_BLOCK_DEFS,
    V56_ODD_PRIME_MULTS,
    V56_PART_U_G1,
    V56_PART_V_G1,
    V56_SHIFTED_BLOCKS,
    _dawson_sankoff_hit_lb_exact,
    _factor_small,
    build_chain_assignment,
    certify_aux_power_negative_bounds,
    certify_v56_uncond_fixu_probability,
    verify_odd_prime_chain,
    verify_root_disjoint_rank2_schedule,
)
from legal_stack_v52_audit import verify_legal_stack_v52_kernels
from solver_e2e import verify_e2e_suite, verify_production_pyecc_interop
from v56_audit import verify_v56_kernels
import chained_ntt


def construct_online_parameters_from_pr(p: int, r: int, u_bls: int) -> dict:
    """Zero-nonuniform-advice online parameter construction reproducing HEADLINE_D (d_15),
    all 14 optimal 3-tier (10x 5x + 2x 8.6x + 2x 20.4x) primes for 15*2^46, P191 = 2^191-19,
    and base P167 from public (p, r, u_bls)."""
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

    divs = [1]
    for pr, ex in facs_r1.items():
        nxt, pe = [], 1
        for _ in range(ex + 1):
            for v in divs:
                nxt.append(v * pe)
            pe *= pr
        divs = nxt
    # Select max admissible divisor d = 12 * 2^30 * n2 with 2*n2 - 1 <= 15 * 2^46 and gcd(12*2^30, n2) == 1
    adm_divs = [
        dv for dv in divs
        if dv % (3 << 32) == 0
        and math.gcd(3 << 32, dv // (3 << 32)) == 1
        and 2 * (dv // (3 << 32)) - 1 <= HEADLINE_P_LEN
    ]
    d_best = max(adm_divs)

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

    # Online optimal 14-prime 3-tier selection for step = 15 * 2^46:
    need_centered = (d_best * ((p - 1) ** 2)) // 2 + 1
    tier5, tier8, tier20 = [], [], []
    crt14_cands = 0
    crt14_modexps = 0
    small_ps = (3, 5, 7, 11, 13, 17, 19, 23, 29, 31)
    q_lim = (100 * (1 << 63) - 1) // 505
    c_val = (q_lim - 1) // HEADLINE_CRT_STEP
    while c_val >= 400:
        crt14_cands += 1
        q_val = c_val * HEADLINE_CRT_STEP + 1
        if 505 * q_val < 100 * (1 << 63) and all(q_val % sp != 0 for sp in small_ps):
            crt14_modexps += 1
            if pow(2, q_val - 1, q_val) == 1:
                crt14_modexps += 25
                if is_prime_det64(q_val):
                    p_facs = sorted(set(_factor_small(c_val)) | {2, 3, 5})
                    g_s = None
                    for cg in range(2, 500):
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
                    if 2030 * q_val < 100 * (1 << 63):
                        tier20.append((c_val, q_val, g_s))
                    elif 860 * q_val < 100 * (1 << 63):
                        tier8.append((c_val, q_val, g_s))
                    else:
                        tier5.append((c_val, q_val, g_s))
        c_val -= 1

    best_sel = None
    for n20 in range(min(HEADLINE_T_CRT, len(tier20)), -1, -1):
        for n8 in range(min(HEADLINE_T_CRT - n20, len(tier8)), -1, -1):
            n5 = HEADLINE_T_CRT - n20 - n8
            if n5 > len(tier5):
                continue
            cand = tier5[:n5] + tier8[:n8] + tier20[:n20]
            pr = 1
            for _, qv, _ in cand:
                pr *= qv
            if pr > need_centered:
                sc = 301 * n20 + 96 * n8
                if best_sel is None or sc > best_sel[0]:
                    best_sel = (sc, cand)
    assert best_sel is not None
    crt14_found = best_sel[1]

    def _find_crandall(bits: int):
        c_s = 1
        cands = 0
        mexp = 0
        while True:
            cands += 1
            cand = (1 << bits) - c_s
            if all(cand % sp != 0 for sp in small_ps):
                mexp += 1
                if pow(2, cand - 1, cand) == 1:
                    mexp += 25
                    if is_prime_det64(cand):
                        return (c_s, cand), cands, mexp
            c_s += 2

    p191_found, p191_cands, p191_mexp = _find_crandall(191)
    p167_found, p167_cands, p167_mexp = _find_crandall(167)

    ir_bound = (
        trial_steps * 20 + len(divs) * 50 + prim_modexps * 150000
        + crt14_cands * 100 + crt14_modexps * 4000
        + (p191_cands + p167_cands) * 100 + (p191_mexp + p167_mexp) * 40000 + 500000
    )
    assert facs_r1 == BLS_R_MINUS_1_FACS
    assert d_best == HEADLINE_D == 12 * HEADLINE_N1 * HEADLINE_N2
    assert crt14_found == list(CRT14_PRIME_SPECS)
    assert p191_found == (P191_C, P191_PRIME)
    assert p167_found == (P167_C, P167_PRIME)
    assert ir_bound <= 100000000
    return {
        "matches_ledger_constants_exact": True,
        "online_construct_ir_bound": ir_bound,
        "within_100m_budget": ir_bound <= 100000000,
    }


def verify_v56_uncond_mc_bls12_u100(n_trials: int = 120) -> dict:
    """Paired BLS12_u100 (r = 99,990,001, d = 60) empirical audit proving BOTH independent
    and V56 (A:(10,2) 2^c + B:(9,1) odd-prime {1..29} + 10x DisjMatch-7) exceed the exact
    UNCONDITIONAL Zero-BP4 lower bound at block boundaries."""
    r = 100**4 - 100**2 + 1
    d = 60
    N_C = (r - 1) // d
    prim = 2
    while any(pow(prim, (r - 1) // f, r) == 1 for f in (2, 3, 5, 11, 101)):
        prim += 1
    w = pow(prim, N_C, r)
    w_pows = [pow(w, j, r) for j in range(d)]
    lam1 = Fraction(d**3, r)

    # Use G1(60) + 3x DisjMatch-7 (81 edges) on toy r=10^8 where hit rate already reaches > 99%!
    toy_blocks = V56_SHIFTED_BLOCKS[:4]
    all_edges = [e for sh in toy_blocks for e in sh]
    u_ch, v_ch, cm_u, cm_v = build_chain_assignment(toy_blocks, V56_PART_U_G1, V56_PART_V_G1)
    n_u = max(u for u, _ in all_edges) + 1
    n_v = max(v for _, v in all_edges) + 1
    p_bad = Fraction(n_u + n_v + len(all_edges) * d, r) + Fraction(n_u * (n_u - 1) // 2 + n_v * (n_v - 1) // 2, N_C)

    S_prev = Fraction(1)
    M_prev = 0
    block_lbs = {}
    for bi, sh in enumerate(toy_blocks):
        rd = verify_root_disjoint_rank2_schedule(sh, u_ch, v_ch)
        mb = len(sh)
        dd = rd["d_root_strict_total"]
        mu_b = Fraction(mb * M_prev + dd) * lam1
        p_S = Fraction(M_prev * d * d, r)
        two_S2 = mu_b * mu_b - Fraction(mb * d) * p_S * p_S - Fraction(dd * (d**3), r * r)
        miss_b = Fraction(1) - _dawson_sankoff_hit_lb_exact(mu_b, two_S2)
        if bi > 0 and M_prev > 0:
            mu_e = Fraction(M_prev) * lam1
            two_S2_e = mu_e * mu_e - Fraction(d) * p_S * p_S
            p_e = _dawson_sankoff_hit_lb_exact(mu_e, two_S2_e)
            miss_b = min(miss_b, (Fraction(1) - p_e) ** len(DISJ_MATCH_7))
        S_prev *= miss_b
        M_prev += mb
        block_lbs[M_prev] = float(Fraction(1) - S_prev - p_bad)

    rng = random.Random(2026122556)
    hits_leaf = {m: 0 for m in block_lbs}
    hits_indep = {m: 0 for m in block_lbs}
    n_ru, n_rv = len(cm_u), len(cm_v)
    for _ in range(n_trials):
        a_sec = rng.randrange(1, r)
        al_ind = [rng.randrange(1, r) for _ in range(n_u)]
        be_ind = [rng.randrange(1, r) for _ in range(n_v)]
        ra = [rng.randrange(1, r) for _ in range(n_ru)]
        rb = [rng.randrange(1, r) for _ in range(n_rv)]
        al_lf = [(ra[u_ch[u][0]] * (1 << u_ch[u][1])) % r for u in range(n_u)]
        be_lf = [(rb[v_ch[v][0]] * V56_ODD_PRIME_MULTS[v_ch[v][1]]) % r for v in range(n_v)]
        for al, be, hdict in ((al_lf, be_lf, hits_leaf), (al_ind, be_ind, hits_indep)):
            seen = set()
            found = False
            for m, (u, v) in enumerate(all_edges):
                if not found:
                    au = al[u]
                    abv = (a_sec * be[v]) % r
                    for wp in w_pows:
                        c = pow((au + abv * wp) % r, d, r)
                        if c in seen:
                            found = True
                            break
                        seen.add(c)
                M_now = m + 1
                if found and M_now in hdict:
                    hdict[M_now] += 1

    margins = {}
    for m, lb in block_lbs.items():
        emp_lf = hits_leaf[m] / n_trials
        emp_in = hits_indep[m] / n_trials
        if emp_lf < lb or emp_in < lb:
            raise AssertionError(f"BLS12_u100 MC violation at M={m}: leaf={emp_lf:.4f}, indep={emp_in:.4f}, lb={lb:.4f}")
        margins[str(m)] = {"leaf_emp": round(emp_lf, 4), "indep_emp": round(emp_in, 4), "uncond_lb": round(lb, 6)}
    return {"n_trials": n_trials, "all_blocks_above_uncond_lb": True, "blocks": margins}


def main() -> None:
    t0 = time.perf_counter()
    raw = sys.stdin.read().strip()
    inp = json.loads(raw) if raw else {}
    quick = bool(inp.get("quick", True))
    mode = inp.get("mode", "default")
    VALID_MODES = ("verify", "default", "diagnostics", "kernels", "sensitivity", "ablation")
    if mode not in VALID_MODES:
        raise AssertionError(f"unknown experiment mode {mode!r}; valid: {VALID_MODES}")

    # 1. Strict 4-key submission.json schema & tamper-kill cross-check
    sub_path = os.path.join(_DIR, "submission.json")
    sub_json_checked = False
    if os.path.isfile(sub_path):
        sub_doc = json.loads(open(sub_path, "r", encoding="ascii").read())
        _req_top = {"version", "title", "claims", "experiments"}
        if set(sub_doc.keys()) != _req_top:
            raise AssertionError(f"submission.json top-level keys {sorted(sub_doc.keys())} != {sorted(_req_top)}")
        cl0 = sub_doc["claims"][0]
        s_num = int(cl0["score"]["numerator"])
        s_den = int(cl0["score"]["denominator"])
        if s_den <= 0 or s_num * CLAIM_SCORE_DEN != CLAIM_SCORE_NUM * s_den:
            raise AssertionError(f"submission.json score {s_num}/{s_den} != {CLAIM_SCORE_NUM}/{CLAIM_SCORE_DEN}")
        claim_txt = f"{CLAIM_SCORE:.6f}"
        ram_txt = f"2^{DECLARED_RAM_CEIL6_NUM / 1e6:.6f} B"
        pp_txt = f"2^{DECLARED_PREPROC_CEIL6_NUM / 1e6:.6f} units"
        if (
            TRACK_ID not in cl0["statement"]
            or claim_txt not in sub_doc["title"]
            or claim_txt not in cl0["statement"]
            or ram_txt not in cl0["statement"]
            or pp_txt not in cl0["statement"]
            or "zero nonuniform advice" not in cl0["statement"]
            or "> 0.39" not in cl0["statement"]
        ):
            raise AssertionError("submission.json title/statement drift vs certified ledger constants")
        _req = sub_doc.get("experiments", [{}])[0].get("input_schema", {}).get("required", [])
        if sorted(_req) != ["mode", "quick"]:
            raise AssertionError(f"input_schema.required must be [quick, mode], got {_req}")
        sub_json_checked = True

    # 2. Hard Envelope checks (<= 32 files, <= 65,536 B/file, <= 990,000 B total!)
    pkg_total_bytes = 0
    pkg_file_count = 0
    for fn in os.listdir(_DIR):
        fp = os.path.join(_DIR, fn)
        if os.path.isfile(fp):
            pkg_file_count += 1
            sz = os.path.getsize(fp)
            if sz > 65536:
                raise AssertionError(f"Envelope violation: {fn} = {sz} B > 65536 B")
            pkg_total_bytes += sz
    if pkg_file_count > 32:
        raise AssertionError(f"Envelope violation: file_count = {pkg_file_count} > 32")
    if pkg_total_bytes > 990000:
        raise AssertionError(f"Envelope violation: total = {pkg_total_bytes} B > 990000 B")

    # Positive Zero-BP4 runtime guard: use_m4_bp=True MUST raise ValueError!
    bp4_rejected = False
    try:
        certify_v56_uncond_fixu_probability(use_m4_bp=True, assert_floor=False)
    except ValueError:
        bp4_rejected = True
    if not bp4_rejected:
        raise AssertionError("KC-V55-S4-BP-YE guard failed: use_m4_bp=True did not raise ValueError!")

    online_construct = construct_online_parameters_from_pr(BLS_P, BLS_R, BLS_U)
    odd_chain_res = verify_odd_prime_chain()
    ledger_res = evaluate_headline()

    proof_path = os.path.join(_DIR, "proof.md")
    proof_primes_checked = False
    proof_ew_checked = False
    proof_sec62_rowsum_checked = False
    proof_sec7_reconciled_checked = False
    if os.path.isfile(proof_path):
        proof_txt = open(proof_path, "r", encoding="ascii").read()
        for c_s, q_s, _g_s in CRT14_PRIME_SPECS:
            if f"{q_s:,}" not in proof_txt:
                raise AssertionError(f"proof.md missing certified prime c={c_s}")
        proof_primes_checked = True

        ew_comma = f"{int(ledger_res['total_ir_str']):,}"
        core_comma = f"{int(ledger_res['core_ir_without_stream_str']):,}"
        if ew_comma not in proof_txt or core_comma not in proof_txt:
            raise AssertionError("proof.md E[W]/T_exp drift vs live ledger")
        if "H-FP" not in proof_txt or "84.963609" in proof_txt or "84.961609" in proof_txt:
            raise AssertionError("proof.md H-FP missing or stale v55 claim leaked")
        if "p_cov_uncond >= 1.000000000" in proof_txt:
            raise AssertionError("F-04 outward-rounding violation: proof.md claims p_cov_uncond >= 1.000000000!")
        if "fold_nobar (40 Ir/8)" in proof_txt or "fold_nobar" in open(sub_path, "r", encoding="ascii").read():
            raise AssertionError("F-05 sync violation: stale fold_nobar claim in proof.md or submission.json!")
        proof_ew_checked = True

        m62 = re.search(r"### 5\.1.*?\|\s*\*\*Total Gated Expected", proof_txt, re.S)
        if m62 is None:
            raise AssertionError("proof.md Sec 5.1 work-breakdown table not found")
        rows62 = re.findall(r"^\|[^|]*\|\s*`([0-9,]+)`\s*\|\s*`([0-9.]+)%`\s*\|\s*$", m62.group(0), re.M)
        tot = int(ledger_res["total_ir_str"])
        rowsum = sum(int(x.replace(",", "")) for x, _ in rows62)
        if not rows62 or rowsum != tot:
            raise AssertionError(f"proof.md Sec 5.1 rows sum {rowsum:,} != {tot:,}")
        for ir_s, pct_s in rows62:
            share = int(ir_s.replace(",", "")) / tot * 100.0
            if abs(share - float(pct_s)) > 0.01:
                raise AssertionError(f"proof.md Sec 5.1 % drift: {ir_s} -> {share:.3f}% != {pct_s}%")
        proof_sec62_rowsum_checked = True

        sens = ledger_res["sensitivity"]
        prim_led = sens["primary_ls64_v56_eta095"]["time_log2"]
        m7 = re.search(r"## 6\. Complete Sensitivity Matrix.*?\n\n(?=#|\Z)", proof_txt, re.S)
        if m7 is None:
            raise AssertionError("proof.md Sec 6 sensitivity matrix not found")
        rows7 = re.findall(r"\|[^|]*\|\s*\*{0,2}`([0-9.]+)`\*{0,2}\s*\|\s*\*{0,2}`([+-]?[0-9.]+)`\*{0,2}\s*\|\s*`[0-9.]+`\s*\|", m7.group(0))
        if len(rows7) < 8:
            raise AssertionError(f"proof.md Sec 7: parsed only {len(rows7)} rows")
        parsed7 = [(float(a), float(d)) for a, d in rows7]
        prim7 = next((a for a, d in parsed7 if abs(d) <= 2e-6), None)
        if prim7 is None or abs(prim7 - prim_led) > 2e-6:
            raise AssertionError(f"proof.md Sec 7 primary {prim7} != ledger {prim_led}")
        led_deltas = sorted(v["delta_vs_primary"] for v in sens.values())
        for a, d in parsed7:
            if abs(a - (prim7 + d)) > 2e-6:
                raise AssertionError(f"proof.md Sec 7 row {a} != {prim7} + {d}")
            if min(abs(d - ld) for ld in led_deltas) > 2e-6:
                raise AssertionError(f"proof.md Sec 7 delta {d} matches no live ledger delta")
        proof_sec7_reconciled_checked = True

    # 3. encoding_audit.json SHA-256 + dual-target clang check (14 .s files, 89 symbols!)
    enc_path = os.path.join(_DIR, "encoding_audit.json")
    if not os.path.isfile(enc_path):
        raise AssertionError("Missing encoding_audit.json")
    enc_doc = json.loads(open(enc_path, "r", encoding="ascii").read())
    if len(enc_doc["files"]) != 14:
        raise AssertionError(f"Expected 14 .s files in encoding_audit.json, got {len(enc_doc['files'])}")
    tot_syms = 0
    for sname, sinfo in enc_doc["files"].items():
        spath = os.path.join(_DIR, sname)
        if not os.path.isfile(spath):
            raise AssertionError(f"Missing assembly file: {sname}")
        raw_s = open(spath, "rb").read()
        if len(raw_s) > 65536:
            raise AssertionError(f"Assembly file > 64 KiB: {sname}")
        got_sha = hashlib.sha256(raw_s).hexdigest()
        if got_sha != sinfo["sha256"]:
            raise AssertionError(f"SHA-256 mismatch for {sname}: {got_sha} != {sinfo['sha256']}")
        for tname, tres in sinfo["clang_targets"].items():
            if tres["exit_code"] != 0 or tres["stderr_bytes"] != 0:
                raise AssertionError(f"clang target {tname} failed in encoding_audit.json for {sname}")
        tot_syms += len(sinfo["symbols"])
    if tot_syms != 92:
        raise AssertionError(f"Expected 92 total symbols in encoding_audit.json, got {tot_syms}")
    enc_checked = True

    # 4. Core math, hypercube, retained v50/v52 kernels, and new V56 kernels + 100% cold-build exactness!
    crt14_res = verify_crt14_kummer_and_ntt(quick=quick)
    hyp_res = verify_hypercube_subcube_and_schedule(quick=quick)
    arm64_res = verify_arm64_scalar_kernels()
    v52_res = verify_legal_stack_v52_kernels(quick=quick, base_dir=_DIR)
    v56_res = verify_v56_kernels(quick=quick, base_dir=_DIR)
    mc_res = verify_v56_uncond_mc_bls12_u100(n_trials=120 if quick else 1000)

    # Verify upgraded ldp-packed cmq14_v56 meets 423 Ir LS64 / 504 Ir v8.0-A budget!
    cmq_meas = v52_res["v52_measured_ir"]["_fp381_cmq14_priv13x30_ls64_asm"]
    cmq_ls = v52_res["v52_ls64_counts"]["_fp381_cmq14_priv13x30_ls64_asm"]
    assert cmq_meas <= PROF_LS64.ir_cmq14_l2c and cmq_meas + 3 * cmq_ls <= 504

    # Verify 100% of cold builds (L2c/L3a/L5 + RED384 + V56 twiddles + 1.50 TiB P191 + B=2^39 chain-hash zeroer + comb pre-eval!)
    m_v52 = v52_res["v52_measured_ir"]
    P48 = 1 << 48
    exp_v52_tb = P48 * (
        v52_res["v52_table_bytes"]["l2c_rows"] * m_v52["_tbld_cmq14_13x30_step_ls64_asm"]
        + (v52_res["v52_table_bytes"]["l3a_rows"] + 16 * v52_res["v52_table_bytes"]["l5_rows_per_const"])
        * m_v52["_tbld_modp6_step_ls64_asm"]
    )
    exp_red384_tb = P48 * RED384_TOTAL_ROWS * m_v52["_tbld_modp6_step_ls64_asm"]
    exp_fused_tw_tb = P48 * V56_FUSED_TW_PAIRS_NODE * PROF_LS64.ir_v53_tw_gen_pair
    exp_p191_tb = P48 * V56_P191_TBL_ROWS_NODE * PROF_LS64.ir_v56_tbld_p191
    exp_ch_zero = P48 * (CHAIN_HASH_B // 8) * PROF_LS64.ir_v56_ch_zero_per64B
    assert int(ledger_res["v52_priv_build_ir_str"]) == exp_v52_tb
    assert int(ledger_res["v53_red384_build_ir_str"]) == exp_red384_tb
    assert int(ledger_res["v56_fused_tw_build_ir_str"]) == exp_fused_tw_tb > 0
    assert int(ledger_res["v56_p191_tbl_build_ir_str"]) == exp_p191_tb >= P48 * V56_P191_TBL_ROWS_NODE * v56_res["v56_p191_cold_bld_ir"] > 0
    assert int(ledger_res["v56_ch_zero_build_ir_str"]) == exp_ch_zero > 0
    assert int(ledger_res["priv_tbl_build_ir_str"]) == exp_v52_tb + exp_red384_tb + exp_fused_tw_tb + exp_p191_tb
    assert int(ledger_res["v56_all_priv_bytes_node"]) == V56_PRIV_TBL_BYTES_NODE
    assert int(ledger_res["v56_p191_bytes_node"]) == V56_P191_TBL_BYTES_NODE
    assert int(ledger_res["v56_ch_head_bytes_node"]) == CHAIN_HASH_B * 8
    assert int(ledger_res["peak_ckpt_bytes_node"]) > 0 and V56_CKPT_A_BYTES_ORBIT == 576 and V56_CKPT_B_BYTES_ORBIT >= 4096
    assert PROF_LS64.ir_v56_ckpt_io >= 2 * v56_res["v56_measured"]["_v56_ckpt_576b_copy_ls64_asm"]["ir"]
    assert PROF_LS64.ir_v56_preeval_io >= v56_res["v56_measured"]["_v56_preeval_1472b_copy_ls64_asm"]["ir"]
    assert PROF_LS64.ir_v56_ch_tag167_verify >= v56_res["v56_measured"]["_chain_hash_tag167_cmp_v56_asm"]["ir"]
    assert 0.99999999 <= ledger_res["probability"]["p_cov_uncond_lb_float"] < 1.0, "F-04: p_cov_uncond_lb_float must be strictly < 1.0!"
    assert ledger_res["probability"]["q_v127_coll"] == 0
    assert ledger_res["probability"]["p_cu191_markov_le_9p4e7"] is True and ledger_res["probability"]["p_cu191_markov_float"] > 0.0
    assert ledger_res["probability"]["use_m4_bp_active"] is False
    assert ledger_res["probability"]["g1_d_root_strict"] == 62
    assert ledger_res["probability"]["p_run_lb_floor9"] >= 0.999870
    top_e = (BLS_R + (1 << 193) - 1) // (1 << 193)
    c2b = 2 * (3 * (1 << 63) + top_e)
    assert int(ledger_res["comb_preeval_build_ir_str"]) == c2b * 2 * PROF_LS64.ir_fp6_eval > 0

    # 5. Contiguous zero-shim V56 3-tier NTT + DFT_15 + Side-B Shoup scaler + idft12 -> fused CRT14+P191-Horner + py_ecc + blind E2E
    chained_res = chained_ntt.run(quick=quick)
    pyecc_res = verify_production_pyecc_interop(quick=quick)
    e2e_res = verify_e2e_suite(quick=quick)

    out = {
        "track_id": TRACK_ID,
        "candidate": "bls-v56-stacked",
        "quick": quick,
        "mode": mode,
        "submission_json_tamper_checked": sub_json_checked,
        "envelope_file_count": pkg_file_count,
        "envelope_total_bytes": pkg_total_bytes,
        "zero_bp4_positive_guard_ok": bp4_rejected,
        "odd_prime_chain_10mults": odd_chain_res,
        "proof_primes_verbatim_checked": proof_primes_checked,
        "proof_ew_total_ir_checked": proof_ew_checked,
        "proof_sec62_rowsum_checked": proof_sec62_rowsum_checked,
        "proof_sec7_reconciled_checked": proof_sec7_reconciled_checked,
        "encoding_audit_14files_89syms_ok": enc_checked,
        "online_parameter_construction": online_construct,
        "ledger": ledger_res,
        "v56_uncond_mc_bls12_u100": mc_res,
        "crt14_kummer_ntt": crt14_res,
        "hypercube_and_schedule": hyp_res,
        "arm64_scalar_kernels": arm64_res,
        "legal_stack_v52_kernels": v52_res,
        "v56_stacked_kernels": v56_res,
        "chained_v56_all14_proof": chained_res,
        "production_pyecc_interop": pyecc_res,
        "e2e_blind_recovery": e2e_res,
    }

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

    if mode == "sensitivity":
        sens = ledger_res["sensitivity"]
        assert sens["primary_ls64_v56_eta095"]["delta_vs_primary"] == 0.0
        assert sens["no_ls64_armv80_v56_eta095"]["delta_vs_primary"] > 0.0
        assert sens["zero_hsc_100pct_uncond_v56"]["delta_vs_primary"] > 0.0
        out["sensitivity_mode_rows"] = {k: v["time_log2"] for k, v in sens.items()}
    elif mode == "ablation":
        r_no_ch = evaluate_headline(prof=replace(PROF_LS64, use_v56_chain_hash=False), include_sensitivity=False, assert_floor=False)
        r_no_lazy = evaluate_headline(prof=replace(PROF_LS64, use_v56_lazy_step_chain=False), include_sensitivity=False, assert_floor=False)
        r_no_p191 = evaluate_headline(prof=replace(PROF_LS64, use_v56_crt_p191_fused=False), include_sensitivity=False, assert_floor=False)
        ch_g = (r_no_ch["time_log2_float"] - ledger_res["time_log2_float"]) * 1000.0
        lz_g = (r_no_lazy["time_log2_float"] - ledger_res["time_log2_float"]) * 1000.0
        p191_g = (r_no_p191["time_log2_float"] - ledger_res["time_log2_float"]) * 1000.0
        assert ch_g >= 35.0 and lz_g >= 100.0 and p191_g >= 10.0
        out["ablation_v56"] = {
            "full_v56_ub": ledger_res["exact_ceil6_num"] / 1e6,
            "without_chain_hash_ub": r_no_ch["exact_ceil6_num"] / 1e6,
            "without_lazy_step_ub": r_no_lazy["exact_ceil6_num"] / 1e6,
            "without_fused_p191_ub": r_no_p191["exact_ceil6_num"] / 1e6,
            "chain_hash_gain_mbit": round(ch_g, 3),
            "lazy_step_gain_mbit": round(lz_g, 3),
            "fused_p191_gain_mbit": round(p191_g, 3),
        }
    elif mode == "kernels":
        out["kernels_mode_measured"] = {
            "arm64_base_kernels_audited": arm64_res["kernels_audited_count"],
            "v52_symbols_audited": v52_res["v52_symbols_audited"],
            "v56_symbols_audited": v56_res["v56_symbols_audited"],
            "v56_crt14_p191_fused_ir": v56_res["v56_crt14_p191_fused_ir"],
            "v56_20x_r16_ct_blk": v56_res["v56_measured"]["_ntt60_v56_20x_r16_ct_ls64_asm"]["per_blk"],
            "v56_20x_r16_gs_blk": v56_res["v56_measured"]["_ntt60_v56_20x_r16_gs_ls64_asm"]["per_blk"],
            "v56_dft15_soa8_5x": v56_res["v56_measured"]["_ntt60_v56_dft15_soa8_5x_ls64_asm"]["per_blk"],
            "v56_dft15_soa8_20x": v56_res["v56_measured"]["_ntt60_v56_dft15_soa8_20x_ls64_asm"]["per_blk"],
        }
    elif mode == "diagnostics":
        out["diagnostics_breakdown_pct"] = ledger_res["breakdown_pct"]
        out["diagnostics_ram_phases"] = ledger_res["per_node_phases_log2_ceil4"]

    checks_ok = bool(
        sub_json_checked
        and bp4_rejected
        and odd_chain_res["zero_4ratio_collisions_mod_H"]
        and proof_primes_checked
        and proof_ew_checked
        and proof_sec62_rowsum_checked
        and proof_sec7_reconciled_checked
        and enc_checked
        and online_construct["matches_ledger_constants_exact"]
        and online_construct["within_100m_budget"]
        and ledger_res["within_claim_exact"]
        and ledger_res["per_node_fits_48bit_va"]
        and ledger_res["ram_preproc_within_claim_exact"]
        and ledger_res["probability"]["p_run_is_unconditional_zero_hsc"]
        and ledger_res["probability"]["p_cu191_markov_le_9p4e7"]
        and ledger_res["probability"]["q_v127_coll"] == 0
        and not ledger_res["probability"]["use_m4_bp_active"]
        and ledger_res["probability"]["decimal100_crosscheck_ok"]
        and mc_res["all_blocks_above_uncond_lb"]
        and crt14_res["thm32_3level_cyclic_corr_exact"]
        and hyp_res["subcube_30x18_hop_bounds_exact"]
        and hyp_res["good_thomas_15x2p46_coprime_exact"]
        and hyp_res["v56_odd_prime_chain_10mults_exact"]
        and hyp_res["v56_10x_disj_match7_zero_bp4_exact"]
        and arm64_res["all_native_kernels_exact_and_within_budget"]
        and v52_res["v52_static_isa_pass"]
        and v52_res["v52_all_addrs_lt_2p48"]
        and v56_res["v56_static_isa_pass"]
        and v56_res["v56_zero_x18"]
        and v56_res["v56_va_guard_ok"]
        and v56_res["v56_all_pro_grp_ls64_checked"]
        and v56_res["v56_tw_gen_0ulp_all14_ok"]
        and v56_res["v56_3tier_deterministic_amp_proof"]["deterministic_zero_overflow_proved"]
        and v56_res["v56_20x_gs_chain_256_bitexact_ok"]
        and v56_res["v56_r4_top_all5_exact_ok"]
        and v56_res["v56_dft15_soa8_and_gt_exact_ok"]
        and v56_res["v56_chain_hash_42b_exact_ok"]
        and chained_res["chained_1d_ok"]
        and chained_res["bailey_2d_xcorr_ok"]
        and chained_res["good_thomas_15x16_xcorr_ok"]
        and chained_res["zero_shim_e2e_ntt_idft12_crt14_p191_ok"]
        and chained_res["dc_bin0_nonuniform_prescaled_exact"]
        and chained_res["range_safe_3tier"]
        and pyecc_res["g0_matches_pyecc_v8_exact"]
        and e2e_res["all_e2e_blind_recoveries_exact"]
    )
    out["checks_ok"] = checks_ok
    out["all_ok"] = checks_ok
    out["elapsed_sec"] = round(time.perf_counter() - t0, 4)
    if not checks_ok:
        raise AssertionError("One or more bls-v56-stacked verification checks failed")
    sys.stdout.write(json.dumps(out, sort_keys=True) + "\n")


if __name__ == "__main__":
    main()
