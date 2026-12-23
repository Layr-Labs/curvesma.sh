"""Updated bottom-up standalone ledger wiring the verified Garner CRT7 reconstruction
benchmark (crt7_inv_reconstruct_bench.py: 1,559 all-inclusive scalar AArch64 insns)
into the Shoup-Solinas CRT7 orbit ledger (fwd_modq7 = 361, BFLY = 40 insns).

Replaces the unverified 520-insn CRT7_RECON_INSNS estimate with the measured 1,559-insn
constant-time bound verified on 2,033 adversarial + random 876-bit inputs.
Also prints the exact delta vs. the old 520-insn estimate and checks the exact integer
ceiling certificate T^100 <= C^100 * 2^k.
"""
import json
import math
from twiddle_sched import build_disjoint_schedule

C = 2000  # scalar ARMv8.0-A instructions / reference unit (classical-group-work-v2)
N_PRIMES = 7               # 7 Solinas trinomial primes (876-bit CRT, v2 >= 51)
BFLY_INSNS = 40            # 30.00 Shoup-Solinas mul + 10 add/sub/csel/load/store
FWD_MODQ7_INSNS = 361      # exact worst-case across all 7 m<=127 primes (zero MULs)
CRT7_RECON_VERIFIED = 1559 # crt7_inv_reconstruct_bench.py (2,033/2,033 exact, all-inclusive)
CRT7_RECON_OLD = 520       # superseded unverified estimate
EC_POINT_OPS_INSNS = 2400  # BLS12-381 G1 Jacobian add + coord extract
ROUTE_INSNS_PER_HOP = 24   # 32B pack_rec32 histogram + pointer-scatter per hop


def compute_for_n(n_log2: int, crt_recon_insns: int) -> dict:
    n = 1 << n_log2
    ntt7_n = N_PRIMES * (n // 2) * n_log2 * BFLY_INSNS
    series_exp = 4 * ntt7_n
    subprod_tree = (3 * ntt7_n) // 2
    newton_inv = 2 * ntt7_n
    leaves_orbit = n * (EC_POINT_OPS_INSNS + FWD_MODQ7_INSNS)
    hcube_ntt_route = n * 6 * ROUTE_INSNS_PER_HOP * N_PRIMES
    radix_bucket_sort_merge = n * 6 * 32 * N_PRIMES
    crt_recon = n * crt_recon_insns
    twid_agg = n * 76
    bsgs_verify = (1 << 56) * 120 if n_log2 >= 48 else 0

    stages = {
        "series_exp": series_exp,
        "subprod_tree": subprod_tree,
        "newton_inv": newton_inv,
        "radix_bucket_sort_merge": radix_bucket_sort_merge,
        "hcube_ntt_route": hcube_ntt_route,
        "leaves_orbit": leaves_orbit,
        "crt_recon": crt_recon,
        "twid_build_disjoint": twid_agg,
        "bsgs_verify": bsgs_verify,
    }
    total = sum(stages.values())
    time_log2 = math.log2(total / C)
    k_ceil = math.ceil(time_log2 * 100)
    assert (total ** 100) <= (C ** 100) * (1 << k_ceil)
    while k_ceil > 0 and (total ** 100) <= (C ** 100) * (1 << (k_ceil - 1)):
        k_ceil -= 1
    return {
        "n_log2": n_log2,
        "crt_recon_insns": crt_recon_insns,
        "total_insns": total,
        "time_log2": round(time_log2, 6),
        "exact_ceil_bound": f"{k_ceil}/100 ({k_ceil/100:.2f})",
        "crt_recon_share_pct": round(100.0 * crt_recon / total, 3),
        "bsgs_share_pct": round(100.0 * bsgs_verify / total, 3),
    }


def main():
    tw = build_disjoint_schedule()
    old_48 = compute_for_n(48, CRT7_RECON_OLD)
    new_48 = compute_for_n(48, CRT7_RECON_VERIFIED)
    delta_bits = new_48["time_log2"] - old_48["time_log2"]
    print(f"=== Shoup-Solinas CRT7 Verified Ledger (N=2^48, H(6, 256), C=2,000) ===")
    print(f"  Old CRT7_RECON (520 insns):  time_log2 = {old_48['time_log2']:.6f}  share={old_48['crt_recon_share_pct']:.3f}%")
    print(f"  New CRT7_RECON (1559 insns): time_log2 = {new_48['time_log2']:.6f}  share={new_48['crt_recon_share_pct']:.3f}%")
    print(f"  Honest delta:                +{delta_bits:.6f} bits (exact ceil: {new_48['exact_ceil_bound']})")
    print(f"  Aggregate VA/node:           {tw['agg_memory_log2_bytes']:.3f} log2 B ({tw['va_48bit_pct']:.2f}% of 48-bit VA)")
    print("\n  Sweep N = 2^38 .. 2^48 (verified CRT7_RECON = 1,559 insns):")
    for nl in [38, 40, 42, 44, 46, 48]:
        r = compute_for_n(nl, CRT7_RECON_VERIFIED)
        print(f"    N=2^{nl}: time_log2 = {r['time_log2']:9.6f}  (ceil {r['exact_ceil_bound']}, crt_share={r['crt_recon_share_pct']:.3f}%)")
    print(json.dumps({"ok": True, "old_48": old_48, "new_48": new_48, "delta_bits": round(delta_bits, 6)}, indent=2))


if __name__ == "__main__":
    main()
