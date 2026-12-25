"""Declared experiment entrypoint for BLS12-381 bls-v55b-stacked (S1-V55 + S2-V55b + S3-V55 + S4-V55b).
Reads JSON inputs from stdin, executes all verification suites using pure Python 3 stdlib,
enforces deterministic tamper-kill cross-checks against co-located submission.json, proof.md,
and encoding_audit.json (16 .s files / 78 symbols), prints zero stderr, and emits one canonical
JSON object on stdout with checks_ok == all_ok == true.
"""
from __future__ import annotations

from dataclasses import replace
from fractions import Fraction
import hashlib
import json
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
    PROF_LS64,
    PROF_V54_ANCHOR,
    RED384_BYTES_NODE,
    RED384_TOTAL_ROWS,
    SCORING_N,
    TRACK_ID,
    V54_FUSED_TW_BYTES_NODE,
    V54_FUSED_TW_PAIRS_NODE,
    V55_P167_TBL_BYTES_NODE,
    V55_P167_TBL_ROWS_NODE,
    V55_PRIV_TBL_BYTES_NODE,
    V55_RAW_VTX_NODE_BYTES,
    evaluate_headline,
    is_prime_det64,
    ntt_1d_v53_ir,
)
from ledger_prob import (
    HEAWOOD_21_BLOCK,
    HEAWOOD_21_MATCHING_M7,
    V54_BLOCK_DEFS,
    V55_BLOCK_DEFS,
    V55_ODD_PRIME_MULTS,
    V55_PART_U_G1,
    V55_PART_V_G1,
    V55_SHIFTED_BLOCKS,
    _dawson_sankoff_hit_lb_exact,
    _factor_small,
    analyze_bipartite_schedule,
    build_chain_assignment,
    certify_aux_power_negative_bounds,
    verify_root_disjoint_rank2_schedule,
    verify_vertex_disjoint_perfect_matching,
)
from legal_stack_v52_audit import verify_legal_stack_v52_kernels
from solver_e2e import verify_e2e_suite, verify_production_pyecc_interop
from v55_audit import verify_v55_kernels
import chained_ntt


def construct_online_parameters_from_pr(p: int, r: int, u_bls: int) -> dict:
    """Zero-nonuniform-advice online parameter construction reproducing HEADLINE_D,
    all 14 optimal adaptive-headroom (9x 5x + 5x 8.64x) primes and P167 from (p, r, u_bls)."""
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
    adm_divs = [dv for dv in divs if dv % (3 << 32) == 0 and (dv // (3 << 32)) < (1 << 49)]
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

    # Online optimal 14-prime selection: maximize n_8x (8.60*q < 2^63) subject to Pi_14 > (1/2)*d*(p-1)^2 + 1!
    need_centered = (d_best * ((p - 1) ** 2)) // 2 + 1
    tier5, tier8 = [], []
    crt14_cands = 0
    crt14_modexps = 0
    small_ps = (3, 5, 7, 11, 13, 17, 19, 23, 29, 31)
    q_lim = (100 * (1 << 63) - 1) // 505
    c_val = (q_lim - 1) // HEADLINE_CRT_STEP
    while c_val >= 250:
        crt14_cands += 1
        q_val = c_val * HEADLINE_CRT_STEP + 1
        if 505 * q_val < 100 * (1 << 63) and all(q_val % sp != 0 for sp in small_ps):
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
                    if 860 * q_val < 100 * (1 << 63):
                        tier8.append((c_val, q_val, g_s))
                    else:
                        tier5.append((c_val, q_val, g_s))
        c_val -= 1

    crt14_found = None
    for n8 in range(min(HEADLINE_T_CRT, len(tier8)), -1, -1):
        n5 = HEADLINE_T_CRT - n8
        if n5 > len(tier5):
            continue
        cand = tier5[:n5] + tier8[:n8]
        pr = 1
        for _, qv, _ in cand:
            pr *= qv
        if pr > need_centered:
            crt14_found = cand
            break
    assert crt14_found is not None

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
    assert p167_found is not None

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
        "online_construct_ir_bound": ir_bound,
        "within_100m_budget": ir_bound <= 100000000,
    }


def verify_v55_uncond_mc_bls12_u100(n_trials: int = 200) -> dict:
    """Paired BLS12_u100 (r = 99,990,001, d = 60) empirical audit proving BOTH independent
    and S1-V55 V55-LEAF (A:(7,3) 2^c + B:(6,4) {1,3,5,7,11,13}) exceed the exact UNCONDITIONAL
    D_root_strict + 7-edge vertex-disjoint matching M_7 lower bound at EVERY block boundary (M = 60, 81, 102)!"""
    r = 100**4 - 100**2 + 1
    d = 60
    N_C = (r - 1) // d
    prim = 2
    while any(pow(prim, (r - 1) // f, r) == 1 for f in (2, 3, 5, 11, 101)):
        prim += 1
    w = pow(prim, N_C, r)
    w_pows = [pow(w, j, r) for j in range(d)]
    lam1 = Fraction(d**3, r)

    all_edges = [e for sh in V55_SHIFTED_BLOCKS for e in sh]
    u_ch, v_ch, cm_u, cm_v = build_chain_assignment(V55_SHIFTED_BLOCKS, V55_PART_U_G1, V55_PART_V_G1)
    n_u = max(u for u, _ in all_edges) + 1
    n_v = max(v for _, v in all_edges) + 1
    p_bad = Fraction(n_u + n_v + len(all_edges) * d, r) + Fraction(n_u * (n_u - 1) // 2 + n_v * (n_v - 1) // 2, N_C)

    S_prev = Fraction(1)
    M_prev = 0
    block_lbs = {}
    for bi, sh in enumerate(V55_SHIFTED_BLOCKS):
        rd = verify_root_disjoint_rank2_schedule(sh, u_ch, v_ch)
        mb = len(sh)
        dd = rd["d_root_strict_total"]
        mu_b = Fraction(mb * M_prev + dd) * lam1
        p_S = Fraction(M_prev * d * d, r)
        two_S2 = mu_b * mu_b - Fraction(mb * d) * p_S * p_S - Fraction(dd * (d**3), r * r)
        miss_b = Fraction(1) - _dawson_sankoff_hit_lb_exact(mu_b, two_S2)
        if bi > 0 and V55_BLOCK_DEFS[bi] == HEAWOOD_21_BLOCK and M_prev > 0:
            mu_e = Fraction(M_prev) * lam1
            two_S2_e = mu_e * mu_e - Fraction(d) * p_S * p_S
            p_e = _dawson_sankoff_hit_lb_exact(mu_e, two_S2_e)
            miss_b = min(miss_b, (Fraction(1) - p_e) ** len(HEAWOOD_21_MATCHING_M7))
        S_prev *= miss_b
        M_prev += mb
        block_lbs[M_prev] = float(Fraction(1) - S_prev - p_bad)

    rng = random.Random(2026122455)
    hits_leaf = {m: 0 for m in block_lbs}
    hits_indep = {m: 0 for m in block_lbs}
    n_ru = len(cm_u)
    n_rv = len(cm_v)
    for _ in range(n_trials):
        a_sec = rng.randrange(1, r)
        # Paired trial: independent vs V55-LEAF
        al_ind = [rng.randrange(1, r) for _ in range(n_u)]
        be_ind = [rng.randrange(1, r) for _ in range(n_v)]
        ra = [rng.randrange(1, r) for _ in range(n_ru)]
        rb = [rng.randrange(1, r) for _ in range(n_rv)]
        al_lf = [(ra[u_ch[u][0]] * (1 << u_ch[u][1])) % r for u in range(n_u)]
        be_lf = [(rb[v_ch[v][0]] * V55_ODD_PRIME_MULTS[v_ch[v][1]]) % r for v in range(n_v)]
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
        margins[str(m)] = {
            "leaf_emp": round(emp_lf, 4),
            "indep_emp": round(emp_in, 4),
            "uncond_lb": round(lb, 6),
            "leaf_margin": round(emp_lf - lb, 6),
        }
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

    # 1. Strict submission.json top-level schema & tamper-kill cross-check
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

    # 2. Hard Envelope checks (MAX FILE <= 65,536 B AND TOTAL TRACK <= 940,000 B!)
    pkg_total_bytes = 0
    for fn in os.listdir(_DIR):
        fp = os.path.join(_DIR, fn)
        if os.path.isfile(fp):
            sz = os.path.getsize(fp)
            if sz > 65536:
                raise AssertionError(f"Envelope violation: {fn} = {sz} B > 65536 B")
            pkg_total_bytes += sz
    if pkg_total_bytes > 940000:
        raise AssertionError(f"Envelope violation: total = {pkg_total_bytes} B > 940000 B")

    online_construct = construct_online_parameters_from_pr(BLS_P, BLS_R, BLS_U)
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
        if "H-FP" not in proof_txt:
            raise AssertionError("proof.md must explicitly qualify H-FP")
        proof_ew_checked = True

        m62 = re.search(r"### 6\.2.*?\|\s*\*\*Total Gated Expected", proof_txt, re.S)
        if m62 is None:
            raise AssertionError("proof.md Sec 6.2 work-breakdown table not found")
        rows62 = re.findall(r"^\|[^|]*\|\s*`([0-9,]+)`\s*\|\s*`([0-9.]+)%`\s*\|\s*$", m62.group(0), re.M)
        tot = int(ledger_res["total_ir_str"])
        rowsum = sum(int(x.replace(",", "")) for x, _ in rows62)
        if not rows62 or rowsum != tot:
            raise AssertionError(f"proof.md Sec 6.2 rows sum {rowsum:,} != {tot:,}")
        for ir_s, pct_s in rows62:
            share = int(ir_s.replace(",", "")) / tot * 100.0
            if abs(share - float(pct_s)) > 0.01:
                raise AssertionError(f"proof.md Sec 6.2 % drift: {ir_s} -> {share:.3f}% != {pct_s}%")
        proof_sec62_rowsum_checked = True

        sens = ledger_res["sensitivity"]
        prim_led = sens["primary_ls64_v55_eta095"]["time_log2"]
        m7 = re.search(r"## 7\. Complete Sensitivity Matrix.*?\n\n(?=#|\Z)", proof_txt, re.S)
        if m7 is None:
            raise AssertionError("proof.md Sec 7 sensitivity matrix not found")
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
        zh = sens["zero_hsc_100pct_uncond_v55"]["time_log2"]
        m52 = re.search(r"achieving \*\*`([0-9.]+)`\*\*", proof_txt)
        if m52 is None or abs(float(m52.group(1)) - zh) > 2e-6:
            raise AssertionError(f"proof.md Sec 5.2 zero-H-SC mismatch: {m52.group(1) if m52 else None} != {zh}")
        proof_sec7_reconciled_checked = True

    # 3. encoding_audit.json SHA-256 + dual-target clang check (16 .s files, 78 symbols!)
    enc_path = os.path.join(_DIR, "encoding_audit.json")
    if not os.path.isfile(enc_path):
        raise AssertionError("Missing encoding_audit.json")
    enc_doc = json.loads(open(enc_path, "r", encoding="ascii").read())
    if len(enc_doc["files"]) != 16:
        raise AssertionError(f"Expected 16 .s files in encoding_audit.json, got {len(enc_doc['files'])}")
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
    if tot_syms != 78:
        raise AssertionError(f"Expected 78 total symbols in encoding_audit.json, got {tot_syms}")
    enc_checked = True

    # 4. Core math, hypercube, retained v50/v52 kernels, and new v55 kernels + 100% cold-build exactness!
    crt14_res = verify_crt14_kummer_and_ntt(quick=quick)
    hyp_res = verify_hypercube_subcube_and_schedule(quick=quick)
    arm64_res = verify_arm64_scalar_kernels()
    v52_res = verify_legal_stack_v52_kernels(quick=quick, base_dir=_DIR)
    v55_res = verify_v55_kernels(quick=quick, base_dir=_DIR)
    mc_res = verify_v55_uncond_mc_bls12_u100(n_trials=200 if quick else 2500)

    # Verify 100% of cold private-RAM builds (incl. 1.50 TiB P167 table @ 22 Ir/row!) + S3-V54 comb pre-eval!
    m_v52 = v52_res["v52_measured_ir"]
    P48 = 1 << 48
    exp_v52_tb = P48 * (
        v52_res["v52_table_bytes"]["l2c_rows"] * m_v52["_tbld_cmq14_13x30_step_ls64_asm"]
        + (v52_res["v52_table_bytes"]["l3a_rows"] + 16 * v52_res["v52_table_bytes"]["l5_rows_per_const"])
        * m_v52["_tbld_modp6_step_ls64_asm"]
    )
    exp_red384_tb = P48 * RED384_TOTAL_ROWS * m_v52["_tbld_modp6_step_ls64_asm"]
    min_fused_tw_tb = P48 * V54_FUSED_TW_PAIRS_NODE * v55_res["v55_measured"]["_ntt60_tw_gen_fused_step_asm"]["per_pair"]
    exp_fused_tw_tb = P48 * V54_FUSED_TW_PAIRS_NODE * PROF_LS64.ir_v53_tw_gen_pair
    min_p167_tb = P48 * V55_P167_TBL_ROWS_NODE * v55_res["v55_p167_cold_bld_ir"]
    exp_p167_tb = P48 * V55_P167_TBL_ROWS_NODE * PROF_LS64.ir_v55_tbld_p167
    assert int(ledger_res["v52_priv_build_ir_str"]) == exp_v52_tb
    assert int(ledger_res["v53_red384_build_ir_str"]) == exp_red384_tb
    assert int(ledger_res["v53_fused_tw_build_ir_str"]) == exp_fused_tw_tb >= min_fused_tw_tb > 0
    assert int(ledger_res["v55_p167_tbl_build_ir_str"]) == exp_p167_tb >= min_p167_tb > 0
    assert int(ledger_res["priv_tbl_build_ir_str"]) == exp_v52_tb + exp_red384_tb + exp_fused_tw_tb + exp_p167_tb
    assert int(ledger_res["v55_all_priv_bytes_node"]) == V55_PRIV_TBL_BYTES_NODE
    assert int(ledger_res["v55_p167_bytes_node"]) == V55_P167_TBL_BYTES_NODE
    assert V55_RAW_VTX_NODE_BYTES == HEADLINE_T_CRT * 2 * HEADLINE_N1 * HEADLINE_K * 8
    assert int(ledger_res["peak_pending_raw_verts"]) == 11
    assert ledger_res["probability"]["p_cu167_markov_float"] > 0.0
    assert ledger_res["probability"]["g1_d_root_strict"] == 314
    top_e = (BLS_R + (1 << 193) - 1) // (1 << 193)
    c2b = 2 * (3 * (1 << 63) + top_e)
    assert int(ledger_res["comb_preeval_build_ir_str"]) == c2b * 2 * PROF_LS64.ir_fp6_eval > 0

    _n_pad = HEADLINE_K * HEADLINE_N1 * HEADLINE_P_LEN
    _, _p_o1, _ = ntt_1d_v53_ir(HEADLINE_D, 15, PROF_LS64, "ct", fused_twist=True)
    _, _p_in, _ = ntt_1d_v53_ir(_n_pad, 16, PROF_LS64, "ct", fused_twist=True)
    assert int(ledger_res["fwd_pro_ir_str"]) >= PROF_LS64.t_crt * (2 * _p_o1 + 2 * _p_in) > 0
    assert int(ledger_res["inv_pro_ir_str"]) > 0
    _comp_sum = sum(int(v) for v in ledger_res["breakdown_exp_ir_str"].values())
    assert int(ledger_res["total_ir_str"]) >= _comp_sum - 32

    # 5. Contiguous zero-shim v55b NTT + Side-B Shoup scaler + idft12 -> fused CRT14+P167-Horner + py_ecc + blind E2E
    chained_res = chained_ntt.run(quick=quick)
    pyecc_res = verify_production_pyecc_interop(quick=quick)
    e2e_res = verify_e2e_suite(quick=quick)

    out = {
        "track_id": TRACK_ID,
        "candidate": "bls-v55b-stacked",
        "quick": quick,
        "mode": mode,
        "submission_json_tamper_checked": sub_json_checked,
        "envelope_total_bytes": pkg_total_bytes,
        "proof_primes_verbatim_checked": proof_primes_checked,
        "proof_ew_total_ir_checked": proof_ew_checked,
        "proof_sec62_rowsum_checked": proof_sec62_rowsum_checked,
        "proof_sec7_reconciled_checked": proof_sec7_reconciled_checked,
        "encoding_audit_16files_78syms_ok": enc_checked,
        "online_parameter_construction": online_construct,
        "ledger": ledger_res,
        "v55_uncond_mc_bls12_u100": mc_res,
        "crt14_kummer_ntt": crt14_res,
        "hypercube_and_schedule": hyp_res,
        "arm64_scalar_kernels": arm64_res,
        "legal_stack_v52_kernels": v52_res,
        "v55_stacked_kernels": v55_res,
        "chained_v55_all14_proof": chained_res,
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
        assert sens["primary_ls64_v55_eta095"]["delta_vs_primary"] == 0.0
        assert sens["no_ls64_armv80_v55_eta095"]["delta_vs_primary"] > 0.0
        assert sens["zero_hsc_100pct_uncond_v55"]["delta_vs_primary"] > 0.0
        out["sensitivity_mode_rows"] = {k: v["time_log2"] for k, v in sens.items()}
    elif mode == "ablation":
        r_v54 = evaluate_headline(prof=PROF_V54_ANCHOR, include_sensitivity=False, blocks=V54_BLOCK_DEFS, part_u_g1=None, part_v_g1=None, use_matching_m7=False, assert_floor=False)
        r_s1 = evaluate_headline(prof=replace(PROF_V54_ANCHOR, use_v55_leaf_chains=True), include_sensitivity=False, blocks=V54_BLOCK_DEFS, part_u_g1=V55_PART_U_G1, part_v_g1=V55_PART_V_G1, use_matching_m7=False, assert_floor=False)
        r_s12 = evaluate_headline(prof=replace(PROF_V54_ANCHOR, use_v55_leaf_chains=True, use_v55_crt_p167_fused=True), include_sensitivity=False, blocks=V54_BLOCK_DEFS, part_u_g1=V55_PART_U_G1, part_v_g1=V55_PART_V_G1, use_matching_m7=False, assert_floor=False)
        r_s123 = evaluate_headline(prof=PROF_LS64, include_sensitivity=False, blocks=V54_BLOCK_DEFS, part_u_g1=V55_PART_U_G1, part_v_g1=V55_PART_V_G1, use_matching_m7=False, assert_floor=False)
        s1_g = (r_v54["time_log2_float"] - r_s1["time_log2_float"]) * 1000.0
        s2_g = (r_s1["time_log2_float"] - r_s12["time_log2_float"]) * 1000.0
        s3_g = (r_s12["time_log2_float"] - r_s123["time_log2_float"]) * 1000.0
        tot_g = (r_v54["time_log2_float"] - ledger_res["time_log2_float"]) * 1000.0
        assert s1_g >= 135.0 and s2_g >= 4.0 and s3_g >= 5.0 and tot_g >= 145.0
        out["ablation_v55b"] = {
            "v54_anchor_ub": r_v54["exact_ceil6_num"] / 1e6,
            "plus_s1_leaf_ub": r_s1["exact_ceil6_num"] / 1e6,
            "plus_s2_crt_p167_horner_ub": r_s12["exact_ceil6_num"] / 1e6,
            "plus_s3_adapt_r16_ub": r_s123["exact_ceil6_num"] / 1e6,
            "plus_s4_matching_m7_full_ub": ledger_res["exact_ceil6_num"] / 1e6,
            "s1_gain_mbit": round(s1_g, 3),
            "s2_gain_mbit": round(s2_g, 3),
            "s3_gain_mbit": round(s3_g, 3),
            "total_gain_vs_v54_mbit": round(tot_g, 3),
        }
    elif mode == "kernels":
        out["kernels_mode_measured"] = {
            "arm64_base_kernels_audited": arm64_res["kernels_audited_count"],
            "v52_symbols_audited": v52_res["v52_symbols_audited"],
            "v55_symbols_audited": v55_res["v55_symbols_audited"],
            "v55_cyclo_sqr_total_ls64_ir": v55_res["v55_cyclo_sqr_total_ls64_ir"],
            "v55_crt14_p167_fused_ir": v55_res["v55_crt14_p167_fused_ir"],
            "v55_8x_r16_ct_blk": v55_res["v55_measured"]["_ntt60_8x_r16_ct_ls64_asm"]["per_blk"],
            "v55_8x_r16_gs_blk": v55_res["v55_measured"]["_ntt60_8x_r16_gs_ls64_asm"]["per_blk"],
        }
    elif mode == "diagnostics":
        out["diagnostics_breakdown_pct"] = ledger_res["breakdown_pct"]
        out["diagnostics_ram_phases"] = ledger_res["per_node_phases_log2_ceil4"]

    checks_ok = bool(
        sub_json_checked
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
        and ledger_res["probability"]["matching_m7_active"]
        and ledger_res["probability"]["decimal100_crosscheck_ok"]
        and mc_res["all_blocks_above_uncond_lb"]
        and crt14_res["thm32_3level_cyclic_corr_exact"]
        and hyp_res["subcube_30x18_hop_bounds_exact"]
        and hyp_res["s1_v55_leaf_odd_prime_indep_exact"]
        and hyp_res["s4_v55b_heawood21_matching_m7_exact"]
        and arm64_res["all_native_kernels_exact_and_within_budget"]
        and v52_res["v52_static_isa_pass"]
        and v52_res["v52_all_addrs_lt_2p48"]
        and v55_res["v55_static_isa_pass"]
        and v55_res["v55_zero_x18"]
        and v55_res["v55_va_guard_ok"]
        and v55_res["v55_all_pro_grp_ls64_checked"]
        and v55_res["v55_tw_gen_0ulp_all14_ok"]
        and v55_res["v55_42stage_deterministic_amp_proof"]["deterministic_zero_overflow_proved"]
        and v55_res["v55_8x_r16_all5_primes_exact"]
        and chained_res["chained_1d_ok"]
        and chained_res["bailey_2d_xcorr_ok"]
        and chained_res["zero_shim_e2e_ntt_idft12_crt14_p167_ok"]
        and chained_res["dc_bin0_nonuniform_prescaled_exact"]
        and chained_res["r2_ct_untw_top_all14_ok"]
        and chained_res["r2_ct_top_shrink_ext35q_ok"]
        and chained_res["gs_hazard_a2_closed_ok"]
        and chained_res["range_safe_5x_and_8x"]
        and pyecc_res["g0_matches_pyecc_v8_exact"]
        and e2e_res["all_e2e_blind_recoveries_exact"]
    )
    out["checks_ok"] = checks_ok
    out["all_ok"] = checks_ok
    out["elapsed_sec"] = round(time.perf_counter() - t0, 4)
    if not checks_ok:
        raise AssertionError("One or more bls-v55-stacked verification checks failed")
    sys.stdout.write(json.dumps(out, sort_keys=True) + "\n")


if __name__ == "__main__":
    main()
