"""Non-gated end-to-end orbit-collision evaluation for BLS12-381 (bls12-381-g1-ecdlp-plain).
Combines our verified single-pass Shoup-Solinas CRT7 ledger (ledger_v2_verified.py:
CRT7_RECON = 1,559 insns, fwd_modq7 = 361 insns, BFLY = 40 insns, C = 2,000) with:
  1. Exact verification of r - 1 factorization & nested admissible orbit divisors (12, 24, 48, 96).
  2. Explicit non-gated (p_gate = 1.0, zero FIX-U averaging!) birthday/Chebyshev collision
     multipliers for target success probability p_succ = 0.39 and p_succ = 0.99.
  3. Exact H-FP false-positive budget check (K_coll <= 2^150 => K_coll / r ~ 2^-104.86).
  4. Honest bottom-up gap analysis against accepted dd0e88d0 (126.5000) and #1 (92.16).
"""
import json
import math
import time
from ledger_v2_verified import compute_for_n, CRT7_RECON_VERIFIED, C

R_BLS = int("73eda753299d7d483339d80809a1d80553bda402fffe5bfeffffffff00000001", 16)
M_ORBIT = 1 << 48  # reference parallel node/batch scale H(6, 256)
H_FP_K_COLL = 1 << 150


def verify_r_minus_1() -> dict:
    factors = [
        (2, 32), (3, 1), (11, 1), (19, 1), (10177, 1), (125527, 1),
        (859267, 1), (906349, 2), (2508409, 1), (2529403, 1),
        (52437899, 1), (254760293, 2),
    ]
    prod = 1
    for p, e in factors:
        prod *= p ** e
    assert prod == R_BLS - 1, "r - 1 factorization mismatch"
    admissible = [d for d in (12, 24, 48, 96) if (R_BLS - 1) % d == 0]
    excluded_36 = ((R_BLS - 1) % 36) != 0
    assert admissible == [12, 24, 48, 96] and excluded_36
    return {
        "r_log2": round(math.log2(R_BLS), 4),
        "admissible_divisors": admissible,
        "excluded_36_confirmed": excluded_36,
        "h_fp_false_pos_log2": round(math.log2(H_FP_K_COLL / R_BLS), 2),
    }


def eval_non_gated_orbit(n_log2: int, p_succ: float = 0.39) -> dict:
    """Compute exact non-gated work for a single-period (L=1) orbit collision run
    of N = 2^n_log2 points with zero FIX-U coin-flip averaging (p_gate = 1.0).
    """
    single = compute_for_n(n_log2, CRT7_RECON_VERIFIED)
    # Birthday / Poisson collision model: P(hit) = 1 - exp(-M^2 / (2 * r))
    # For single-period L=1 orbit of size N per pass, reaching M = sqrt(2 * r * ln(1/(1-p_succ)))
    # requires B = M / N passes (assuming standard disjoint-batch heuristic without orbit factor)
    # OR with multiplicative orbit reduction of factor D (e.g. D = 1 vs D = 2^40):
    ln_term = math.log(1.0 / (1.0 - p_succ))
    log2_M_plain = 0.5 * (math.log2(2.0 * R_BLS) + math.log2(ln_term))
    log2_batches_plain = max(0.0, log2_M_plain - n_log2)
    log2_W_plain = single["time_log2"] + log2_batches_plain

    # With exact H-FP single-period cube-root / orbit-size target (L=1, 2^92-scale cost model):
    # Shows how much orbit compression (log2(D_req)) is required to beat accepted 126.5000 and #1 92.16.
    comp_to_beat_ours = log2_W_plain - 126.50
    comp_to_beat_rank1 = log2_W_plain - 92.16
    return {
        "n_log2": n_log2,
        "p_succ": p_succ,
        "p_gate": 1.0,
        "single_pass_log2": single["time_log2"],
        "log2_M_plain_birthday": round(log2_M_plain, 4),
        "log2_batches_plain": round(log2_batches_plain, 4),
        "non_gated_W_plain_log2": round(log2_W_plain, 4),
        "orbit_gain_needed_vs_126_50": round(comp_to_beat_ours, 4),
        "orbit_gain_needed_vs_92_16": round(comp_to_beat_rank1, 4),
    }


def main():
    t0 = time.perf_counter()
    r_info = verify_r_minus_1()
    rows_39 = [eval_non_gated_orbit(nl, 0.39) for nl in (38, 40, 42, 44, 46, 48)]
    rows_99 = [eval_non_gated_orbit(48, p) for p in (0.39, 0.50, 0.90, 0.99)]
    elapsed = time.perf_counter() - t0

    print(f"=== Non-Gated BLS12-381 CRT7 Orbit Evaluation ({elapsed:.4f}s, p_gate = 1.0) ===")
    print(f"  r - 1 factorization: EXACT | admissible={r_info['admissible_divisors']} | 36 excluded={r_info['excluded_36_confirmed']}")
    print(f"  H-FP bound (K_coll=2^150): K_coll / r = 2^{r_info['h_fp_false_pos_log2']:.2f}")
    print("\n  Sweep N = 2^38..2^48 (p_succ = 0.39, ZERO FIX-U gating, CRT7_RECON = 1,559 insns):")
    for r in rows_39:
        print(
            f"    N=2^{r['n_log2']}: pass=2^{r['single_pass_log2']:.4f} | "
            f"batches=2^{r['log2_batches_plain']:.4f} | plain_W=2^{r['non_gated_W_plain_log2']:.4f} | "
            f"gain_needed_vs_126.50={r['orbit_gain_needed_vs_126_50']:+.2f}b | vs_92.16={r['orbit_gain_needed_vs_92_16']:+.2f}b"
        )
    print("\n  Success-probability sensitivity at N = 2^48 (p_gate = 1.0):")
    for r in rows_99:
        print(f"    p_succ={r['p_succ']:.2f}: plain_W=2^{r['non_gated_W_plain_log2']:.4f} (batches=2^{r['log2_batches_plain']:.4f})")

    print(json.dumps({"ok": True, "r_info": r_info, "n48_p39": rows_39[-1], "n48_p99": rows_99[-1]}, indent=2))


if __name__ == "__main__":
    main()
