"""Declared experiment entrypoint for BLS12-381 v50 (cyclic-corr-kummer-r16ls64-h4-v50).
Reads JSON inputs from stdin, executes all verification suites using pure Python 3 stdlib,
enforces deterministic tamper-kill cross-check against co-located submission.json, prints
zero stderr, and emits one canonical JSON object on stdout with checks_ok=true.
"""
from __future__ import annotations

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
    HEADLINE_N1,
    HEADLINE_N2,
    HEADLINE_P_LEN,
    HEADLINE_T_CRT,
    P167_C,
    P167_PRIME,
    SCORING_N,
    TRACK_ID,
    evaluate_headline,
    is_prime_det64,
)
from ledger_prob import _factor_small, certify_aux_power_negative_bounds
from solver_e2e import verify_e2e_suite, verify_production_pyecc_interop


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
        claim_txt = f"{CLAIM_SCORE:.7f}"  # GoJackzi: 7-decimal exact-ceiling claim
        ram_txt = f"2^{DECLARED_RAM_CEIL6_NUM / 1e6:.6f} B"
        if TRACK_ID not in cl0["statement"] or claim_txt not in sub_doc["title"] or claim_txt not in cl0["statement"] or ram_txt not in cl0["statement"]:
            raise AssertionError("submission.json title/statement drift vs certified ledger constants")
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
    crt14_res = verify_crt14_kummer_and_ntt(quick=quick)
    hyp_res = verify_hypercube_subcube_and_heawood()
    arm64_res = verify_arm64_scalar_kernels()
    pyecc_res = verify_production_pyecc_interop(quick=quick)
    e2e_res = verify_e2e_suite(quick=quick)

    out = {
        "track_id": TRACK_ID,
        "quick": quick,
        "submission_json_tamper_checked": sub_json_checked,
        "proof_primes_verbatim_checked": proof_primes_checked,
        "online_parameter_construction": online_construct,
        "ledger": ledger_res,
        "crt14_kummer_ntt": crt14_res,
        "hypercube_and_heawood": hyp_res,
        "arm64_scalar_kernels": arm64_res,
        "production_pyecc_interop": pyecc_res,
        "e2e_blind_recovery": e2e_res,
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

    checks_ok = bool(
        (proof_primes_checked if os.path.isfile(proof_path) else True)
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
        and pyecc_res["g0_matches_pyecc_v8_exact"]
        and pyecc_res["g7_11_matches_pyecc_v8_exact"]
        and e2e_res["all_e2e_blind_recoveries_exact"]
        and aux_ok
    )
    out["checks_ok"] = checks_ok
    out["elapsed_sec"] = round(time.perf_counter() - t0, 4)
    if not checks_ok:
        raise AssertionError("One or more v50 verification checks failed")
    sys.stdout.write(json.dumps(out, sort_keys=True) + "\n")


if __name__ == "__main__":
    main()
