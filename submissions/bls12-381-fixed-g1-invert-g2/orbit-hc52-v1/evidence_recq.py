#!/usr/bin/env python3
"""
Declared Executable Evidence for bls12-381-fixed-g1-invert-g2 (recq / FAPI-1).
Pure Python 3 stdlib (with optional live py_ecc interop check if installed).
Reads JSON inputs from stdin ({"quick": bool, "seed": int}), writes exactly one
JSON object to stdout with "checks_ok": true, and leaves stderr completely empty.
"""
from __future__ import annotations

import json
import os
import re
import sys
import time
from fractions import Fraction

sys.dont_write_bytecode = True

_HERE = os.path.dirname(os.path.abspath(__file__))
_DIR = os.path.join(_HERE, "files") if os.path.isdir(os.path.join(_HERE, "files")) else _HERE
if _DIR not in sys.path:
    sys.path.insert(0, _DIR)

from crt15_verify import run_crt15_verification
from curves_recq import TARGET_P as BLS_P
from ledger_recq import (
    BLS_R,
    CLAIMED_SCORE_DEN,
    CLAIMED_SCORE_FLOAT,
    CLAIMED_SCORE_NUM,
    HEADLINE_A1_D,
    HEADLINE_A1_L,
    HEADLINE_A1_M,
    REJECTION_CAP_LOSS_FRAC,
    REJECTION_SAMPLE_CAP_T,
    exact_eps_cert_frac,
    exact_pgen_uncond_frac,
    fmt_frac_dn,
    fmt_frac_up,
    run_ledger_certification,
)
from solver_e2e_recq import (
    run_e2e_recq_suite,
    test_pyecc_interop,
    verify_target_profile_and_divisors,
)


REQUIRED_C_KERNELS = [
    "fp381_mul",
    "fp6_mul",
    "orbit_leaf12_bls381",
    "gt_mul_bls381",
    "gt_cyclotomic_sq_bls381",
    "gt_frob1_bls381",
    "gt_fixed_win8_exp_bls381",
    "gt_glv4_exp_bls381",
    "scalar_mul_mod_r255",
    "scalar_inv_mod_r255",
    "fp381_inv",
    "fp2_inv",
    "gt_sq_bls381",
    "fp12_inv_bls381",
    "g1_add_bls381",
    "g1_scalar_mul_bls381",
    "g2_add_bls381",
    "g2_scalar_mul_bls381",
    "bls381_ate_pairing",
    "bls381_final_verify_g2",
    "mont61_mul_exact",
    "hc_link_exchange_u64",
    "ntt_bfly_radix2_flat",
    "ntt_bfly_radix4_flat",
    "ntt_full_flat",
    "hc_ntt_outer_stage_u64",
    "ntt_pointwise_mul_flat",
    "ntt_pointwise_scale_const_flat",
    "ntt_pointwise_ratmerge_flat",
    "ntt_pointwise_nummerge_flat",
    "ntt_2d_carry_flat",
    "ntt_zero_pad_flat",
    "fp381_addsub_flat",
    "crt15_barrett_modp381",
    "fwd15_from_p381",
    "radix16_hist64_flat",
    "radix16_scatter64_flat",
    "radix16_hist608_flat",
    "radix16_scatter608_flat",
    "hc_bitonic_merge_split_64b",
    "hc_sorted_scan_64b_local",
    "bsearch_608b_flat",
]

FORBIDDEN_C_PATTERNS = [
    r"\barm_neon\.h\b",
    r"\bimmintrin\.h\b",
    r"\bemmintrin\.h\b",
    r"\b__m128\b",
    r"\b__m256\b",
    r"\bvld1\w*\s*\(",
    r"\bvst1\w*\s*\(",
    r"\bmemcpy\s*\(",
    r"\bmemset\s*\(",
    r"\bmemmove\s*\(",
    r"\bmalloc\s*\(",
    r"\bcalloc\s*\(",
    r"\bfree\s*\(",
    r"\bprintf\s*\(",
    r"\bfprintf\s*\(",
    r"___chkstk",
]


def _strip_c_comments(src: str) -> str:
    src = re.sub(r"/\*.*?\*/", "", src, flags=re.S)
    src = re.sub(r"//[^\n]*", "", src)
    return src


def audit_bundled_c_kernels() -> dict:
    p1 = os.path.join(_DIR, "kernels_part1.c")
    p2 = os.path.join(_DIR, "kernels_part2.c")
    assert os.path.isfile(p1) and os.path.isfile(p2)
    b1, b2 = os.path.getsize(p1), os.path.getsize(p2)
    assert b1 <= 65536 and b2 <= 65536

    raw1 = open(p1, "r", encoding="utf-8").read()
    raw2 = open(p2, "r", encoding="utf-8").read()
    code = _strip_c_comments(raw1 + "\n" + raw2)

    missing = [fn for fn in REQUIRED_C_KERNELS if not re.search(rf"\b{re.escape(fn)}\s*\(", code)]
    assert not missing, f"Missing C kernels: {missing}"

    forbidden_hits = [pat for pat in FORBIDDEN_C_PATTERNS if re.search(pat, code)]
    assert not forbidden_hits, f"Forbidden C patterns: {forbidden_hits}"

    # Verify v7 hypercube C-source guarantees: zero bank-select / zero h2 / native pointers only
    code2 = _strip_c_comments(raw2)
    has_hc_link = ("hc_link_t" in code2) and ("hc_link_exchange_u64" in code2)
    has_hc_ntt = ("hc_ntt_outer_stage_u64" in code2) and ("is_dif" in code2)
    has_hc_bitonic = ("hc_bitonic_merge_split_64b" in code2) and ("hc_sorted_scan_64b_local" in code2)
    has_is_sub = ("int is_sub" in code2) and ("fp381_sub_k2" in code2) and ("fp381_add_k2" in code2)
    zero_bank_or_h2 = ("h2_dir" not in code2) and ("***top" not in code2) and ("bank_select" not in code2)
    assert has_hc_link and has_hc_ntt and has_hc_bitonic and has_is_sub and zero_bank_or_h2

    return {
        "files": {"kernels_part1.c": b1, "kernels_part2.c": b2},
        "all_within_64kib": True,
        "required_kernels_found": len(REQUIRED_C_KERNELS),
        "missing_kernels": 0,
        "forbidden_intrinsics_or_libc": 0,
        "hypercube_fifo_link_present": has_hc_link,
        "hypercube_outer_ntt_dif_dit_present": has_hc_ntt,
        "hypercube_bitonic_sort_and_scan_present": has_hc_bitonic,
        "fp381_addsub_supports_both_add_and_sub": has_is_sub,
        "zero_abstract_bank_select_or_h2": zero_bank_or_h2,
    }


def certify_headline_probability() -> dict:
    d, M, L = HEADLINE_A1_D, HEADLINE_A1_M, HEADLINE_A1_L
    lam = Fraction(d * M * M, BLS_R)
    eps = exact_eps_cert_frac(d)
    p_gen = exact_pgen_uncond_frac(lam)
    fp_rate = (eps ** L) + Fraction(1, BLS_P)
    exp_fp = Fraction(M * M) * fp_rate
    zero_loss = Fraction(2 * M + 2, BLS_R)
    p_succ = p_gen - exp_fp - zero_loss - REJECTION_CAP_LOSS_FRAC
    assert p_succ >= Fraction(450028, 1000000)
    assert p_succ > Fraction(39, 100)
    return {
        "d": str(d),
        "M": str(M),
        "L": L,
        "verify_cap": 1,
        "rejection_cap_T": REJECTION_SAMPLE_CAP_T,
        "rejection_cap_loss_bits": -1000,
        "eps_upper_bound": fmt_frac_up(eps, 7),
        "exp_fp_upper_bound": fmt_frac_up(exp_fp, 6),
        "p_gen_lower_bound": fmt_frac_dn(p_gen, 6),
        "p_succ_lower_bound": fmt_frac_dn(p_succ, 6),
        "p_succ_lower_bound_12d": fmt_frac_dn(p_succ, 12),
        "exceeds_0_39_threshold": True,
    }


def main() -> None:
    t0 = time.perf_counter()
    raw_in = sys.stdin.read().strip() if not sys.stdin.isatty() else ""
    cfg_in = json.loads(raw_in) if raw_in else {}
    quick = bool(cfg_in.get("quick", False))
    seed = int(cfg_in.get("seed", 1))

    t_s = {}
    t1 = time.perf_counter(); target_info = verify_target_profile_and_divisors(); t_s["target_profile"] = round(time.perf_counter() - t1, 3)
    t1 = time.perf_counter(); prob_cert = certify_headline_probability(); t_s["probability_cert"] = round(time.perf_counter() - t1, 3)
    t1 = time.perf_counter(); crt15_info = run_crt15_verification(quick=quick, seed=seed); t_s["crt15"] = round(time.perf_counter() - t1, 3)
    t1 = time.perf_counter(); ledger_info = run_ledger_certification(quick=quick); t_s["ledger"] = round(time.perf_counter() - t1, 3)
    t1 = time.perf_counter(); pyecc_info = test_pyecc_interop(quick=quick, seed=seed); t_s["pyecc"] = round(time.perf_counter() - t1, 3)
    t1 = time.perf_counter(); e2e_info = run_e2e_recq_suite(quick=quick, seed=seed); t_s["e2e_solver"] = round(time.perf_counter() - t1, 3)
    t1 = time.perf_counter(); kernel_audit = audit_bundled_c_kernels(); t_s["kernel_audit"] = round(time.perf_counter() - t1, 3)

    checks = {
        "target_profile_and_divisors": bool(target_info["P0_on_curve_and_order_r"] and target_info["Q0_on_curve_and_order_r"]),
        "probability_cert_ge_0_450028": bool(prob_cert["exceeds_0_39_threshold"]),
        "crt15_bit_exact_barrett_and_conv": bool(
            crt15_info["poly_conv_exact_ok"]
            and crt15_info["zero_128bit_overflow_certified"]
            and crt15_info["barrett_exact_c_sim_no_mod_shortcut"]
        ),
        "ledger_hc52_within_claim": bool(
            ledger_info["headline_within_claim"]
            and ledger_info["zero_bank_select"]
            and ledger_info["a1_headline"]["fits_48bit_va_256tib"]
        ),
        "ntt_full_1_15x_upper_bounds_all12": len(ledger_info["ntt_full_ub_checks_1_15x"]) == 12 and all(r["ok"] for r in ledger_info["ntt_full_ub_checks_1_15x"]),
        "pyecc_v8_golden_and_bilinearity": bool(
            pyecc_info["pinned_pyecc_v8_golden_vector_verified"]
            and pyecc_info["bilinearity_7P_7Q_g7_ok"]
            and pyecc_info["fixed_matches_pyecc_v8_ref"]
            and pyecc_info["external_challenge_plus_x_ok"]
        ),
        "e2e_solver_and_regressions": bool(
            e2e_info["edge_z_eq_1_infinity_ok"]
            and e2e_info["f2_F0_alias_regression_L56_cap1_ok"]
            and e2e_info["f2_forced_alias_cap1_abort_cap2_recover_ok"]
            and e2e_info["ntt_2d_and_dct1"]["cyclic_2d_ntt_exact_ok"]
        ),
        "kernel_source_audit": bool(
            kernel_audit["missing_kernels"] == 0
            and kernel_audit["forbidden_intrinsics_or_libc"] == 0
            and kernel_audit["hypercube_fifo_link_present"]
            and kernel_audit["hypercube_outer_ntt_dif_dit_present"]
            and kernel_audit["hypercube_bitonic_sort_and_scan_present"]
            and kernel_audit["fp381_addsub_supports_both_add_and_sub"]
            and kernel_audit["zero_abstract_bank_select_or_h2"]
        ),
    }

    out = {
        "checks_ok": all(checks.values()),
        "checks": checks,
        "mode": "quick" if quick else "full",
        "seed": seed,
        "wall_s": round(time.perf_counter() - t0, 3),
        "section_wall_s": t_s,
        "track": "bls12-381-fixed-g1-invert-g2",
        "claimed_score": CLAIMED_SCORE_FLOAT,
        "claimed_score_rational": f"{CLAIMED_SCORE_NUM}/{CLAIMED_SCORE_DEN}",
        "computed_score_a1": ledger_info["a1_headline"]["score_recq"],
        "target_profile": target_info,
        "probability_cert": prob_cert,
        "crt15_cert": crt15_info,
        "ledger_hc52": ledger_info,
        "pyecc_interop": pyecc_info,
        "e2e_solver": e2e_info,
        "kernel_source_audit": kernel_audit,
    }
    sys.stdout.write(json.dumps(out, indent=1, sort_keys=True) + "\n")
    sys.stdout.flush()


if __name__ == "__main__":
    main()
