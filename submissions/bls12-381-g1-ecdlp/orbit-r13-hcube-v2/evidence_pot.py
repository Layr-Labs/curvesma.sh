"""Declared experiment entrypoint for bls12-381-g1-ecdlp (G1 ECDLP with auxiliary powers).

Reads JSON inputs from stdin, executes all 8 verification suites using pure
Python 3 stdlib (plus optional live py_ecc check if available), prints zero
stderr, and emits a compact JSON certificate to stdout.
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

from crt7_proth122 import verify_crt7_and_1d_ntt, verify_radix_bsearch_and_merge
from hypercube_verify import verify_hypercube_4d_suite
from ledger_pot import evaluate_pot_headline
from solver_e2e_pot import verify_pot_e2e_suite, verify_production_pyecc_interop_pot


def main() -> None:
    t0 = time.perf_counter()
    raw = sys.stdin.read().strip()
    inp = json.loads(raw) if raw else {}
    quick = bool(inp.get("quick", True))

    ledger = evaluate_pot_headline()
    crt7_1d = verify_crt7_and_1d_ntt(quick=quick)
    hcube_4d = verify_hypercube_4d_suite(quick=quick)
    pyecc_interop = verify_production_pyecc_interop_pot(quick=quick)
    e2e = verify_pot_e2e_suite(quick=quick)
    radix_merge = verify_radix_bsearch_and_merge()

    checks = {
        "within_claim_exact": bool(ledger["within_claim_exact"]),
        "per_node_fits_48bit_va": bool(ledger["per_node_fits_48bit_va"]),
        "ram_preproc_within_claim_exact": bool(ledger["ram_preproc_within_claim_exact"]),
        "prob_exceeds_0_39": bool(
            ledger["probability"]["exceeds_0_39"]
            and ledger["probability"]["p_succ_lb_floor6"] >= 0.398718
        ),
        "crt7_proth122_zero_overflow": ledger["max_mont_inter_bits"] <= 251 and ledger["crt_headroom_bits_floor6"] > 8.5,
        "ntt_1d_crt7_exact": bool(
            crt7_1d["linear_crt7_exact"]
            and crt7_1d["cyclic_crt7_exact"]
            and crt7_1d["newton_cyclic_wrap_exact"]
            and crt7_1d["radix4_lazy_1d_ntt_exact"]
            and crt7_1d["explicit_crt7_mont2_limbs_exact"]
            and crt7_1d["explicit_crt7_exact"]
            and crt7_1d["fwd_modq7_limbs_exact"]
            and crt7_1d["p192_mont_exact"]
            and crt7_1d["multichunk_overlap_add_1d_exact"]
        ),
        "hypercube_4d_exact": bool(hcube_4d["hypercube_4d_exact"] and hcube_4d["radix_bucket_4d_exact"]),
        "pyecc_g1_ecdlp_interop": bool(
            pyecc_interop["ring_isomorphism_ok"]
            and pyecc_interop["pyecc_v8_pairing_exact"]
            and pyecc_interop["g1_ecdlp_reduction_exact"]
            and pyecc_interop["canonical_scalar_hex_len"] == 64
            and len(pyecc_interop["production_bls12_381_period_suite"]) == 4
        ),
        "pot_e2e_all_passed": bool(
            e2e["aux_single_access_only"]
            and e2e["negative_control_alias_separated"]
            and e2e["edge_cases_passed"]
            and e2e["f0_alias_regression_cap1_passed"]
            and e2e["cap_exhaustion_and_recovery_passed"]
            and e2e["win8_bit255_exact"]
            and e2e["trace_newton_leaf_exact"]
            and len(e2e["birthday_calibration_rows"]) == 12
            and len(e2e["bls_u56_scaling_rows"]) == 3
            and e2e["l1_modeA_successes"] >= 3
            and len(e2e["l1_coset_census"]) == 8
        ),
        "radix_bsearch_merge_exact": bool(radix_merge["sort_bsearch_aligned_word71_msb"]),
    }

    out = {
        "quick": quick,
        "wall_s": round(time.perf_counter() - t0, 3),
        "checks_ok": all(checks.values()),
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
            "track": ledger["track"],
            "c_ref_g1": ledger["c_ref_g1"],
            "scoring_n": ledger["scoring_n"],
            "valid_n_range": ledger["valid_n_range"],
            "w_n_constant_over_valid_n": ledger["w_n_constant_over_valid_n"],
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
            "K_pos": ledger["K_pos"],
            "K_neg": ledger["K_neg"],
            "K_per_list": ledger["K_per_list"],
            "K_inner_per_list": ledger["K_inner_per_list"],
            "verify_cap": ledger["verify_cap"],
            "sampler_r_max": ledger["sampler_r_max"],
            "n_processors_log2": ledger["n_processors_log2"],
            "va_limit_bits": ledger["va_limit_bits"],
            "n_bitonic_stages": ledger["n_bitonic_stages"],
            "n_radix_route_stages": ledger["n_radix_route_stages"],
            "radix_cap_node": ledger["radix_cap_node"],
            "radix_cap_send": ledger["radix_cap_send"],
            "hash_k_wise": ledger["hash_k_wise"],
            "trunc_key_bits": ledger["trunc_key_bits"],
            "crt_capacity_bits": ledger["crt_capacity_bits"],
            "crt_need_bits_ceil6": ledger["crt_need_bits_ceil6"],
            "crt_headroom_bits_floor6": ledger["crt_headroom_bits_floor6"],
            "max_mont_inter_bits": ledger["max_mont_inter_bits"],
            "eligible_divisors_12": ledger["eligible_divisors_12"],
            "omega_d_hex": ledger["omega_d_hex"],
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
        },
        "probability": ledger["probability"],
        "crt7_1d": crt7_1d,
        "hypercube_4d": hcube_4d,
        "pyecc_interop": pyecc_interop,
        "e2e": e2e,
        "radix_merge": radix_merge,
    }
    print(json.dumps(out, sort_keys=True))


if __name__ == "__main__":
    main()
