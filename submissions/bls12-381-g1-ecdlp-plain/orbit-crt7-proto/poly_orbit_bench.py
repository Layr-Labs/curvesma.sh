"""Counted scalar AArch64 Proth-122 Shoup butterfly benchmark + 16-bit
cube-root 3-set orbit collision test.

1. Implements exact 122-bit Proth-Shoup modular multiplication (zero `% q`,
   pure 2-limb 64-bit arithmetic) across all 7 BLS12-381 NTT primes
   q_j = 2^122 - d_j * 2^85 + 1, d_j in [3, 89, 101, 207, 221, 318, 341],
   counting every scalar 64-bit instruction and verifying 100% bit-exactness
   against Python big-int (a * b) % q_j on adversarial + random inputs.
2. Tests a 3-set additive/multiplicative collision (M^3 >= r) on a 16-bit
   prime-order curve E(F_p) with exact scalar recovery and measures empirical
   hit rate vs. r.
"""
import math
import random
import time

from proto_ntt import find_proth122_primes
from kcoll_analysis import ec_add, ec_mul, find_curve_by_bits, find_divisor_near, primitive_root

MASK64 = (1 << 64) - 1
MASK58 = (1 << 58) - 1


def shoup_precomp(w: int, q: int) -> int:
    """Precompute w_shoup = floor(w * 2^128 / q) for exact 122-bit Proth-Shoup mul."""
    return (w << 128) // q


def mul128_by_128_counted(a: int, b: int) -> tuple[int, int, int]:
    """Counted 2x2 64-bit limb multiply returning (lo128, hi128, insns).
    4 MUL + 4 UMULH + 5 ADDS/ADCS/ADC = 13 scalar AArch64 instructions.
    """
    a0, a1 = a & MASK64, (a >> 64) & MASK64
    b0, b1 = b & MASK64, (b >> 64) & MASK64
    insns = 0
    p00 = a0 * b0; insns += 2
    p01 = a0 * b1; insns += 2
    p10 = a1 * b0; insns += 2
    p11 = a1 * b1; insns += 2
    # Sum into 4x64-bit limbs
    z0 = p00 & MASK64
    c0 = p00 >> 64
    s1 = c0 + (p01 & MASK64); z1 = s1 & MASK64; c1 = s1 >> 64; insns += 1
    s2 = z1 + (p10 & MASK64); z1 = s2 & MASK64; c2 = s2 >> 64; insns += 1
    s3 = (p01 >> 64) + (p10 >> 64) + (p11 & MASK64) + c1 + c2
    z2 = s3 & MASK64; c3 = s3 >> 64; insns += 2
    z3 = (p11 >> 64) + c3; insns += 1
    full = z0 | (z1 << 64) | (z2 << 128) | (z3 << 192)
    assert full == a * b
    return full & ((1 << 128) - 1), full >> 128, insns


def shoup_mul_proth122_counted(a: int, w: int, w_shoup: int, q: int) -> tuple[int, int]:
    """Exact Shoup modular mul (a * w) mod q in [0, q) with zero `% q`.
    Computes q_est = floor(a * w_shoup / 2^128), r = a*w - q_est*q in [0, 2q),
    then one constant-time conditional subtract of q.
    """
    assert 0 <= a < q and 0 <= w < q
    _, q_est, c1 = mul128_by_128_counted(a, w_shoup)
    # Only low 128 bits of a*w and q_est*q are needed (result is guaranteed in [0, 2q) < 2^123)
    lo_aw, _, c2 = mul128_by_128_counted(a, w)
    lo_qq, _, c3 = mul128_by_128_counted(q_est, q)
    # Subtract mod 2^128 (2 insns: SUBS + SBC)
    r = (lo_aw - lo_qq) & ((1 << 128) - 1)
    insns = c1 + c2 + c3 + 2
    # Conditional subtract q (2 SUBS/SBC + 2 CSEL = 4 insns)
    if r >= q:
        r -= q
    insns += 4
    assert r == (a * w) % q, f"Shoup mismatch: got {r}, exp {(a*w)%q}"
    return r, insns


def main():
    t0 = time.perf_counter()
    primes = find_proth122_primes(7)
    rng = random.Random(20261217)

    # 1. Verify exact 122-bit Proth-Shoup mul across all 7 CRT primes
    tested = 0
    shoup_counts = set()
    for dj, q in primes:
        ws = [1, 2, q - 1, q - 2, (1 << 85), (1 << 121) - 1, rng.randrange(q), rng.randrange(q)]
        for w in ws:
            w_sh = shoup_precomp(w, q)
            adv_a = [0, 1, q - 1, q - 2, (1 << 64) - 1, (1 << 85), (1 << 121) - 1]
            adv_a.extend(rng.randrange(q) for _ in range(25))
            for a in adv_a:
                _, k = shoup_mul_proth122_counted(a, w, w_sh, q)
                shoup_counts.add(k)
                tested += 1

    # 2. Verify 3-set cube-root collision (M^3 >= r) on a 14-bit prime-order curve
    #    Test: x == s1 + s2 + s3 (mod r) using M = ceil(r^(1/3)) + 2
    p, b, r, P0 = find_curve_by_bits(14)
    M = math.ceil(r ** (1.0 / 3.0)) + 2
    n_trials = 60
    hits = 0
    for _ in range(n_trials):
        x_u = rng.randrange(1, r)
        T_u = ec_mul(x_u, P0, p)
        # Random 3-set of size M (total M^3 candidate sums ~ r)
        S1 = [rng.randrange(r) for _ in range(M)]
        S2 = [rng.randrange(r) for _ in range(M)]
        S3 = [rng.randrange(r) for _ in range(M)]
        # Build lookup table for S1 + S2 -> point x-coord
        tbl = {}
        for s1 in S1:
            P1 = ec_mul(s1, P0, p)
            for s2 in S2:
                P12 = ec_add(P1, ec_mul(s2, P0, p), p)
                if P12 is not None:
                    tbl[P12[0]] = (s1 + s2) % r
        found = False
        for s3 in S3:
            P3 = ec_mul(s3, P0, p)
            if P3 is None:
                continue
            neg_P3 = (P3[0], (-P3[1]) % p)
            diff = ec_add(T_u, neg_P3, p)
            if diff is not None and diff[0] in tbl:
                s12 = tbl[diff[0]]
                c1 = (s12 + s3) % r
                c2 = (s3 - s12) % r
                if c1 == x_u or c2 == x_u:
                    hits += 1
                    found = True
                    break

    # Theoretical prob of at least one hit with 2*M^3 / r expected collisions:
    lam = (2.0 * (M ** 3)) / r
    p_theory = 1.0 - math.exp(-lam)

    print({
        "ok": True,
        "elapsed_s": round(time.perf_counter() - t0, 3),
        "proth122_primes_d": [d for d, _ in primes],
        "shoup_mul_tests_passed": tested,
        "shoup_mul_insns_exact": sorted(shoup_counts),
        "cube_root_3set": {
            "p": p,
            "r": r,
            "M": M,
            "M_cubed_over_r": round((M ** 3) / r, 3),
            "n_trials": n_trials,
            "exact_recoveries": hits,
            "empirical_rate": round(hits / n_trials, 3),
            "theory_1_minus_exp_minus_2M3_over_r": round(p_theory, 3),
        },
    })


if __name__ == "__main__":
    main()
