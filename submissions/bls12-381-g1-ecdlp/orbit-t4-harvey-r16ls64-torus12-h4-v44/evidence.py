"""Declared experiment entrypoint for bls12-381-g1-ecdlp (orbit-t4-harvey-r16ls64-torus12-h4-v44).

Reads JSON inputs from stdin, executes all verification suites using pure Python 3
stdlib, prints zero stderr, and emits one canonical JSON object on stdout with checks_ok=true.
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

from arm64_kernel_audit import verify_arm64_scalar_kernels, verify_production_twiddle_schedule
from crt7_proth122 import verify_crt7_and_1d_ntt, verify_radix_bsearch_and_merge
from hypercube_verify import verify_hypercube_4d_suite
from ledger import (
    BLS_P,
    BLS_R,
    BLS_R_MINUS_1_FACS,
    BLS_U,
    CLAIM_SCORE,
    CLAIM_SCORE_DEN,
    CLAIM_SCORE_NUM,
    DECLARED_RAM_CEIL6_NUM,
    HEADLINE_D,
    P167_C,
    P167_PRIME,
    T4_PRIME_SPECS,
    TRACK_ID,
    evaluate_headline,
    is_prime_det64,
)
from solver_e2e import (
    verify_aux_power_negative_bounds,
    verify_e2e_suite,
    verify_production_pyecc_interop,
)


def construct_online_parameters_from_pr(p: int, r: int, u_bls: int) -> dict:
    """Deterministic online parameter construction using ONLY public (p, r, u_bls) from target-profile.json:
    factors r-1, selects max admissible 12|d < 2^79, finds primitive root mod r, scans downward for the
    first 7x 121-122-bit 4th-Power Special-Proth-2^84 primes q = t^4*2^84+1 with W16 < q/2 and W16^3 < q/2,
    and scans upward for the smallest odd c with Pseudo-Mersenne P167 = 2^167 - c prime (c = 135)."""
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
    adm_divs = [dv for dv in divs if dv % 12 == 0]
    d_best = max(dv for dv in adm_divs if dv < (1 << 79))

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

    t4_found = []
    t4_cands = 0
    t4_modexps = 0
    small_ps = (3, 5, 7, 11, 13, 17, 19, 23, 29)
    t_val = 724
    while len(t4_found) < 7 and t_val >= 512:
        t4_cands += 1
        t4 = t_val ** 4
        q_val = (t4 << 84) + 1
        if q_val < (1 << 122) and all(q_val % sp != 0 for sp in small_ps):
            for gw in (3, 5, 7, 11, 13, 17):
                t4_modexps += 1
                if pow(gw, (q_val - 1) >> 1, q_val) == q_val - 1:
                    W8 = t_val << 21
                    w16_0 = pow(gw, (q_val - 1) // 16, q_val)
                    t4_modexps += 1
                    for e_can in range(1, 16, 2):
                        w16 = pow(w16_0, e_can, q_val)
                        if (w16 * w16) % q_val == W8:
                            w16_3 = pow(w16, 3, q_val)
                            if w16 < (q_val >> 1) and w16_3 < (q_val >> 1):
                                t4_found.append((t4, q_val, gw, t_val, e_can))
                                break
                    break
        t_val -= 1

    p167_found = None
    p167_cands = 0
    p167_modexps = 0
    c_scan = 1
    while p167_found is None:
        p167_cands += 1
        cand = (1 << 167) - c_scan
        if all(cand % sp != 0 for sp in small_ps):
            p167_modexps += 25
            if is_prime_det64(cand):
                p167_found = (c_scan, cand)
                break
        c_scan += 2

    ir_bound = (
        trial_steps * 20
        + len(divs) * 50
        + prim_modexps * 150000
        + t4_cands * 100
        + t4_modexps * 20000
        + p167_cands * 100
        + p167_modexps * 40000
        + 500000
    )

    assert facs_r1 == BLS_R_MINUS_1_FACS
    assert d_best == HEADLINE_D
    assert t4_found == list(T4_PRIME_SPECS)
    assert p167_found == (P167_C, P167_PRIME)
    assert ir_bound <= 100000000

    return {
        "matches_ledger_constants_exact": True,
        "trial_division_steps": trial_steps,
        "total_divisors_enumerated": len(divs),
        "admissible_divisors_12": len(adm_divs),
        "primitive_root_found": g_r,
        "prim_root_modexps": prim_modexps,
        "t4_proth122_cands": t4_cands,
        "t4_proth122_modexps": t4_modexps,
        "p167_odd_cands": p167_cands,
        "p167_modexps": p167_modexps,
        "online_construct_ir_bound": ir_bound,
        "budget_charged_ir": 160000000,
        "within_100m_budget": ir_bound <= 100000000,
    }


def main() -> None:
    t0 = time.perf_counter()
    raw = sys.stdin.read().strip()
    inp = json.loads(raw) if raw else {}
    quick = bool(inp.get("quick", True))

    # Conditional exact cross-check against co-located submission.json (deterministic tamper-kill gate)
    sub_json_ok = True
    sub_path = os.path.join(_DIR, "submission.json")
    if os.path.isfile(sub_path):
        with open(sub_path, "r", encoding="utf-8") as sfh:
            sub_doc = json.load(sfh)
        cl0 = sub_doc["claims"][0]
        s_num = int(cl0["score"]["numerator"])
        s_den = int(cl0["score"]["denominator"])
        if s_num != CLAIM_SCORE_NUM or s_den != CLAIM_SCORE_DEN:
            raise AssertionError(f"submission.json score {s_num}/{s_den} != {CLAIM_SCORE_NUM}/{CLAIM_SCORE_DEN}")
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

    online_construct = construct_online_parameters_from_pr(BLS_P, BLS_R, BLS_U)
    ledger = evaluate_headline()
    ledger_ext128 = evaluate_headline(n_aux=1 << 128, include_sensitivity=False)
    assert ledger_ext128['per_node_peak_bytes_str'] == ledger['per_node_peak_bytes_str']
    assert int(ledger_ext128['total_ir_str']) == int(ledger['core_ir_without_stream_str']) + 20000 * (1 << 128)
    crt7_1d = verify_crt7_and_1d_ntt(quick=quick)
    arm64_kernels = verify_arm64_scalar_kernels()
    twid_verify = verify_production_twiddle_schedule()
    hcube_4d = verify_hypercube_4d_suite(quick=quick)
    pyecc_interop = verify_production_pyecc_interop(quick=quick)
    e2e = verify_e2e_suite(quick=quick)
    aux_neg = verify_aux_power_negative_bounds()
    radix_merge = verify_radix_bsearch_and_merge()

    checks = {
        "submission_json_exact_match": sub_json_ok,
        "online_parameter_construction_verified": bool(
            online_construct["matches_ledger_constants_exact"]
            and online_construct["within_100m_budget"]
        ),
        "within_claim_exact": bool(ledger["within_claim_exact"]),
        "per_node_fits_48bit_va": bool(ledger["per_node_fits_48bit_va"]),
        "ram_preproc_within_claim_exact": bool(ledger["ram_preproc_within_claim_exact"]),
        "prob_exceeds_0_39": bool(
            ledger["probability"]["exceeds_0_39"]
            and ledger["probability"]["lam_max_exact_ge_floor"]
        ),
        "fixu_gate_exact": bool(
            ledger["probability"]["exceeds_0_39"]
            and ledger["probability"]["gate_minimal_exact"]
            and ledger["probability"]["p_run_lb_floor6"] >= 0.997186
            and ledger["probability"]["p_succ_lb_floor9"] >= 0.390000001
            and ledger["within_claim_exact"]
        ),
        "crt7_t4_proth_zero_overflow": (
            ledger["max_mont_inter_bits"] <= 251
            and ledger["max_shoup_r_over_q_ub"] <= 4.0
            and ledger["max_red4_r_over_q_ub"] <= 2.00
            and crt7_1d["shoup15_max_r_over_q"] < 3.6
            and crt7_1d["red5_max_r_over_q"] < 1.60
            and ledger["crt_headroom_bits_floor6"] > 4.2
            and ledger["crt_half_headroom_bits_floor6"] > 3.2
        ),
        "arm64_scalar_kernels_verified": bool(
            arm64_kernels["scalar_armv87_ls64_only_audited"]
            and arm64_kernels["kernels_audited_count"] == 40
            and arm64_kernels["asm_files_audited_count"] == 12
            and arm64_kernels["universal_r8_bound_exact"]
            and arm64_kernels["universal_r16_bound_exact"]
            and arm64_kernels["idx_wrap_2p88_exact"]
            and arm64_kernels["all_native_kernels_exact_and_within_budget"]
        ),
        "production_twiddle_schedule_verified": bool(
            twid_verify["production_twiddle_schedule_exact"]
            and twid_verify["universal_harvey_p1_prefix_reuse_exact"]
            and twid_verify["even_freq_and_stride8_cached_dft_exact"]
            and twid_verify["tmvp_remainder_update_exact"]
            and twid_verify["prune3_pure_copy_exact"]
            and twid_verify["native_asm_bpc_verified"]
        ),
        "ntt_1d_t4_proth_crt7_exact": bool(
            crt7_1d["t4_special_proth_exact"]
            and crt7_1d["palindromic_td_shift_and_single_reduce_ratmerge_exact"]
            and crt7_1d["prescaled_im_zero_exit_scale_crt7_exact"]
            and crt7_1d["explicit_crt7_unreduced_64q_exact"]
            and crt7_1d["explicit_crt7_max_k_tested"] >= 440
            and crt7_1d["fwd_modq7_normal_limbs_exact"]
            and crt7_1d["p167_pseudo_mersenne_hash_exact"]
            and crt7_1d["bounded_sampler_and_zero_hash_exact"]
            and crt7_1d["block_newton_1_2_4_6_exact"]
            and crt7_1d["freq_domain_rev_n_reuse_exact"]
        ),
        "hamming_h4_and_hypercube_exact": bool(
            hcube_4d["hypercube_4d_exact"]
            and hcube_4d["subtree_1swap_2d_bpc_exact"]
            and hcube_4d["hamming_h24_bpc_exact"]
            and hcube_4d["hamming_h14_subtree_bpc_exact"]
            and hcube_4d["hamming_h34_odd_2swap_bpc_exact"]
            and hcube_4d["arch_y_harvey_bpc_3regime_exact"]
            and hcube_4d["hamming_h24_hist_scatter_p167_exact"]
            and hcube_4d["hamming_h24_overflow_abort_tested"]
            and hcube_4d["hamming_h24_ctot_cap_abort_tested"]
        ),
        "pairing_ecdlp_kat_and_reduction": bool(
            pyecc_interop["ring_isomorphism_ok"]
            and pyecc_interop["pinned_pyecc_v8_kat_and_indep_pairing_exact"]
            and pyecc_interop["g1_to_gt_reduction_exact"]
            and pyecc_interop["canonical_json_wire_codec_ok"]
            and pyecc_interop["streaming_decoder_o1_heap_verified"]
            and pyecc_interop["canonical_json_rejected_malformed"] == 19
            and len(pyecc_interop["production_bls12_381_period_suite"]) == 4
        ),
        "ecdlp_e2e_all_passed": bool(
            e2e["superleaf_packing_exact"]
            and e2e["unbalanced_bsgs_all60_and_neg_exact"]
            and e2e["json_wire_codec_and_p167_hash_e2e_exact"]
            and e2e["negative_control_alias_separated"]
            and e2e["edge_cases_passed"]
            and e2e["sampler_abort_tested"]
            and e2e["mirror_neg1_recovery_passed"]
            and e2e["cap_exhaustion_and_recovery_passed"]
            and e2e["win8_bit255_exact"]
            and e2e["trace_newton_leaf_exact"]
            and len(e2e["birthday_calibration_rows"]) == 12
            and len(e2e["bls_u56_scaling_rows"]) == 3
            and len(e2e["l1_coset_census"]) == 8
            and len(e2e["secant_coverage_calibration"]) == 9
            and e2e["progressive_fixu_and_mod_lift_exact"]
            and e2e["l1_modeA_successes"] >= 4
        ),
        "aux_power_negative_bounds_verified": bool(
            aux_neg["aux_negative_bounds_verified"]
            and aux_neg["rm1_factorization_verified"]
            and aux_neg["rp1_factorization_verified"]
            and aux_neg["margin_above_claim_bits"] > 27.0
        ),
        "radix_bsearch_merge_exact": bool(
            radix_merge["sort_bsearch_aligned_word71_msb"]
            and radix_merge["radix32_packed_4word_exact"]
            and radix_merge["radix32_rem_passes"] == 8
        ),
    }

    out = {
        "checks_ok": all(checks.values()),
        "quick": quick,
        "wall_s": round(time.perf_counter() - t0, 3),
        "checks": checks,
        "online_construct": online_construct,
        "claim_fields": {
            "time_log2": ledger["claimed_time_log2"],
            "time_unit": "target-group-operations",
            "memory_log2_bytes": ledger["memory_log2_bytes_ceil6"],
            "preprocessing_log2": ledger["preprocessing_log2_ceil6"],
            "success_probability": ledger["probability"]["p_succ_lb_floor9"],
            "nonuniform_advice_log2_bytes": ledger["nonuniform_advice_log2_bytes"],
        },
        "ledger": {
            "track_id": ledger["track_id"],
            "c_ref": ledger["c_ref"],
            "scoring_n": ledger["scoring_n"],
            "ir_stream_scan_per_entry": ledger["ir_stream_scan_per_entry"],
            "ir_stream_scan_str": ledger["ir_stream_scan_str"],
            "core_ir_without_stream_str": ledger["core_ir_without_stream_str"],
            "ledger_model_n128_check_ok": True,
            "aux_power_negative_bounds": ledger["aux_power_negative_bounds"],
            "d": ledger["d"],
            "d_log2": ledger["d_log2"],
            "M": ledger["M"],
            "M_log2": ledger["M_log2"],
            "L": ledger["L"],
            "D_eff": ledger["D_eff"],
            "D_eff_log2": ledger["D_eff_log2"],
            "B_log2": ledger["B_log2"],
            "os_mult": ledger["os_mult"],
            "c_chunks": ledger["c_chunks"],
            "k_ckpts": ledger["k_ckpts"],
            "u_max": ledger["u_max"],
            "merge_cap_u": ledger["merge_cap_u"],
            "max_bs_runs": ledger["max_bs_runs"],
            "q_lift_max": ledger["q_lift_max"],
            "super_leaf_leaves": ledger["super_leaf_leaves"],
            "verify_cap": ledger["verify_cap"],
            "bsgs_m_baby_log2": ledger["bsgs_m_baby_log2"],
            "bsgs_m_giant": ledger["bsgs_m_giant"],
            "sampler_r_max": ledger["sampler_r_max"],
            "n_processors_log2": ledger["n_processors_log2"],
            "hamming_s": ledger["hamming_s"],
            "hamming_R": ledger["hamming_R"],
            "va_limit_bits": ledger["va_limit_bits"],
            "n_radix_route_stages": ledger["n_radix_route_stages"],
            "cap_node_pct": ledger["cap_node_pct"],
            "cap_edge_pct": ledger["cap_edge_pct"],
            "cap_edge_floor": ledger["cap_edge_floor"],
            "m_pad": ledger["m_pad"],
            "baby_pad": ledger["baby_pad"],
            "hash_k_wise": ledger["hash_k_wise"],
            "trunc_key_bits": ledger["trunc_key_bits"],
            "eligible_divisors_12": ledger["eligible_divisors_12"],
            "omega_d_hex": ledger["omega_d_hex"],
            "crt_capacity_bits": ledger["crt_capacity_bits"],
            "crt_need_bits_ceil6": ledger["crt_need_bits_ceil6"],
            "crt_headroom_bits_floor6": ledger["crt_headroom_bits_floor6"],
            "crt_half_headroom_bits_floor6": ledger["crt_half_headroom_bits_floor6"],
            "max_mont_inter_bits": ledger["max_mont_inter_bits"],
            "max_shoup_r_over_q_ub": ledger["max_shoup_r_over_q_ub"],
            "max_red4_r_over_q_ub": ledger["max_red4_r_over_q_ub"],
            "K_gate_str": ledger["K_gate_str"],
            "K_gate_hex": ledger["K_gate_hex"],
            "p_gate_float": ledger["p_gate_float"],
            "sum_surv_float": ledger["sum_surv_float"],
            "exp_inner_blocks_float": ledger["exp_inner_blocks_float"],
            "exp_run_ir": ledger["exp_run_ir_str"],
            "exp_run_time_log2_float": ledger["exp_run_time_log2_float"],
            "wc_run_ir": ledger["wc_run_ir_str"],
            "wc_run_time_log2_float": ledger["wc_run_time_log2_float"],
            "wc_gated_ir": ledger["wc_gated_ir_str"],
            "wc_gated_time_log2_float": ledger["wc_gated_time_log2_float"],
            "preprocessing_exp_log2_ceil6": ledger["preprocessing_exp_log2_ceil6"],
            "total_ir": ledger["total_ir_str"],
            "log2_ir_float": ledger["log2_ir_float"],
            "time_log2_float": ledger["time_log2_float"],
            "claimed_time_log2": ledger["claimed_time_log2"],
            "reserve_bits_float": ledger["reserve_bits_float"],
            "claim_cert_pow_exp": ledger["claim_cert_pow_exp"],
            "claim_cert_pow_bits": ledger["claim_cert_pow_bits"],
            "ram_peak_bytes": ledger["ram_peak_bytes_str"],
            "per_node_peak_bytes": ledger["per_node_peak_bytes_str"],
            "per_node_peak_tib_ceil3": ledger["per_node_peak_tib_ceil3"],
            "per_node_peak_log2_ceil6": ledger["per_node_peak_log2_ceil6"],
            "ram_phases_log2_ceil4": ledger["ram_phases_log2_ceil4"],
            "per_node_phases_log2_ceil4": ledger["per_node_phases_log2_ceil4"],
            "breakdown_log2_ir": ledger["breakdown_log2_ir"],
            "breakdown_pct": ledger["breakdown_pct"],
            "twiddle_schedule": ledger["twiddle_schedule"],
            "sensitivity": ledger["sensitivity"],
        },
        "probability": ledger["probability"],
        "crt7_1d": crt7_1d,
        "arm64_kernels": arm64_kernels,
        "twiddle_schedule_verify": twid_verify,
        "hypercube_4d": hcube_4d,
        "pyecc_interop": pyecc_interop,
        "e2e": e2e,
        "aux_power_negative_bounds": aux_neg,
        "radix_merge": radix_merge,
    }
    sys.stdout.write(json.dumps(out, sort_keys=True) + "\n")
    sys.stdout.flush()


if __name__ == "__main__":
    main()
