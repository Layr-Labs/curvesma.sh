"""Declared experiment entrypoint for bls12-381-g1-ecdlp.

Reads JSON inputs from stdin, executes all verification suites using pure Python 3
stdlib (plus optional live py_ecc check if installed), prints zero stderr, and emits
one canonical JSON object on stdout with checks_ok=true.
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
from ledger import evaluate_headline
from solver_e2e import verify_e2e_suite, verify_production_pyecc_interop


def main() -> None:
    t0 = time.perf_counter()
    raw = sys.stdin.read().strip()
    inp = json.loads(raw) if raw else {}
    quick = bool(inp.get("quick", True))

    ledger = evaluate_headline()
    ledger_ext128 = evaluate_headline(n_aux=1 << 128)
    assert ledger_ext128["per_node_peak_bytes_str"] == ledger["per_node_peak_bytes_str"]
    assert int(ledger_ext128["total_ir_str"]) == int(ledger["core_ir_without_stream_str"]) + 20000 * (1 << 128)
    crt7_1d = verify_crt7_and_1d_ntt(quick=quick)
    arm64_kernels = verify_arm64_scalar_kernels()
    twid_verify = verify_production_twiddle_schedule()
    hcube_4d = verify_hypercube_4d_suite(quick=quick)
    pyecc_interop = verify_production_pyecc_interop(quick=quick)
    e2e = verify_e2e_suite(quick=quick)
    radix_merge = verify_radix_bsearch_and_merge()

    checks = {
        "within_claim_exact": bool(ledger["within_claim_exact"]),
        "per_node_fits_48bit_va": bool(ledger["per_node_fits_48bit_va"]),
        "ram_preproc_within_claim_exact": bool(ledger["ram_preproc_within_claim_exact"]),
        "prob_exceeds_0_39": bool(ledger["probability"]["exceeds_0_39"]),
        "crt7_proth122_zero_overflow": (
            ledger["max_mont_inter_bits"] <= 251
            and ledger["max_shoup_r_over_q_ub"] <= 3.5
            and ledger["max_red6_r_over_q_ub"] <= 1.00001
            and crt7_1d["shoup15_max_r_over_q"] < 3.5
            and crt7_1d["red6_pm_max_r_over_q_ub"] <= 1.00001
            and ledger["crt_headroom_bits_floor6"] > 8.5
        ),
        "arm64_scalar_kernels_verified": bool(
            arm64_kernels["scalar_armv8_only_audited"]
            and arm64_kernels["universal_r8_bound_exact"]
            and arm64_kernels["all_native_kernels_exact_and_within_budget"]
        ),
        "production_twiddle_schedule_verified": bool(
            twid_verify["production_twiddle_schedule_exact"]
            and twid_verify["native_asm_bpc_verified"]
            and twid_verify["len_nonreuse_confirmed"]
            and twid_verify["prune3_slice_exact"]
        ),
        "ntt_1d_shoup_r8_crt7_exact": bool(
            crt7_1d["shoup15_and_red6_pm_exact"]
            and crt7_1d["radix8_lazy_dif_dit_exact"]
            and crt7_1d["pruned_fwd_and_skip1_intt_exact"]
            and crt7_1d["fused_ratmerge_shoup_r8_exact"]
            and crt7_1d["opt_newton_step2_reuse_and_ext_exact"]
            and crt7_1d["multichunk_overlap_add_os8_c6_exact"]
            and crt7_1d["length_B_cyclic_wrap_exact"]
            and crt7_1d["linear_crt7_exact"]
            and crt7_1d["cyclic_crt7_exact"]
            and crt7_1d["explicit_crt7_unreduced_7q_exact"]
            and crt7_1d["explicit_crt7_max_k_tested"] == 48
            and crt7_1d["explicit_crt7_mont2_limbs_exact"]
            and crt7_1d["explicit_crt7_exact"]
            and crt7_1d["fwd_modq7_normal_limbs_exact"]
            and crt7_1d["p167_mont_and_hash_exact"]
            and crt7_1d["bounded_sampler_and_zero_hash_exact"]
        ),
        "hamming_h6_and_hypercube_exact": bool(
            hcube_4d["hypercube_4d_exact"]
            and hcube_4d["subtree_1swap_2d_bpc_exact"]
            and hcube_4d["hamming_h24_bpc_exact"]
            and hcube_4d["hamming_h14_subtree_bpc_exact"]
            and hcube_4d["hamming_h34_odd_2swap_bpc_exact"]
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
            and len(e2e["secant_coverage_calibration"]) == 3
            and e2e["l1_modeA_successes"] >= 4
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
        "claim_fields": {
            "time_log2": ledger["claimed_time_log2"],
            "time_unit": "target-group-operations",
            "memory_log2_bytes": ledger["memory_log2_bytes_ceil6"],
            "preprocessing_log2": ledger["preprocessing_log2_ceil6"],
            "success_probability": ledger["probability"]["p_succ_lb_floor6"],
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
            "super_leaf_leaves": ledger["super_leaf_leaves"],
            "K_pos": ledger["K_pos"],
            "K_neg": ledger["K_neg"],
            "K_per_list": ledger["K_per_list"],
            "K_inner_per_list": ledger["K_inner_per_list"],
            "verify_cap": ledger["verify_cap"],
            "bsgs_m_baby_log2": ledger["bsgs_m_baby_log2"],
            "bsgs_m_giant": ledger["bsgs_m_giant"],
            "sampler_r_max": ledger["sampler_r_max"],
            "n_processors_log2": ledger["n_processors_log2"],
            "hamming_s": ledger["hamming_s"],
            "hamming_R": ledger["hamming_R"],
            "va_limit_bits": ledger["va_limit_bits"],
            "n_bitonic_stages": ledger["n_bitonic_stages"],
            "n_radix_route_stages": ledger["n_radix_route_stages"],
            "radix_cap_node": ledger["radix_cap_node"],
            "radix_cap_edge": ledger["radix_cap_edge"],
            "m_pad": ledger["m_pad"],
            "baby_pad": ledger["baby_pad"],
            "hash_k_wise": ledger["hash_k_wise"],
            "trunc_key_bits": ledger["trunc_key_bits"],
            "eligible_divisors_12": ledger["eligible_divisors_12"],
            "omega_d_hex": ledger["omega_d_hex"],
            "crt_capacity_bits": ledger["crt_capacity_bits"],
            "crt_need_bits_ceil6": ledger["crt_need_bits_ceil6"],
            "crt_headroom_bits_floor6": ledger["crt_headroom_bits_floor6"],
            "max_mont_inter_bits": ledger["max_mont_inter_bits"],
            "max_shoup_r_over_q_ub": ledger["max_shoup_r_over_q_ub"],
            "max_red6_r_over_q_ub": ledger["max_red6_r_over_q_ub"],
            "total_ir": ledger["total_ir_str"],
            "log2_ir_float": ledger["log2_ir_float"],
            "time_log2_float": ledger["time_log2_float"],
            "claimed_time_log2": ledger["claimed_time_log2"],
            "reserve_bits_float": ledger["reserve_bits_float"],
            "ram_peak_bytes": ledger["ram_peak_bytes_str"],
            "per_node_peak_bytes": ledger["per_node_peak_bytes_str"],
            "per_node_peak_log2_ceil6": ledger["per_node_peak_log2_ceil6"],
            "ram_phases_log2_ceil4": ledger["ram_phases_log2_ceil4"],
            "per_node_phases_log2_ceil4": ledger["per_node_phases_log2_ceil4"],
            "breakdown_log2_ir": ledger["breakdown_log2_ir"],
            "breakdown_pct": ledger["breakdown_pct"],
            "twiddle_schedule": ledger["twiddle_schedule"],
        },
        "probability": ledger["probability"],
        "crt7_1d": crt7_1d,
        "arm64_kernels": arm64_kernels,
        "twiddle_schedule_verify": twid_verify,
        "hypercube_4d": hcube_4d,
        "pyecc_interop": pyecc_interop,
        "e2e": e2e,
        "radix_merge": radix_merge,
    }
    sys.stdout.write(json.dumps(out, sort_keys=True) + "\n")
    sys.stdout.flush()


if __name__ == "__main__":
    main()
