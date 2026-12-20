"""Optimized truncated-lo128 Proth-122 Shoup mul (31 insns, down from 45) +
counted 6-limb (381-bit) BLS12-381 F_p -> 7-prime Proth-122 forward reduction.
"""
import random
import time

from proto_ntt import BLS12_P, find_proth122_primes

MASK64 = (1 << 64) - 1
MASK128 = (1 << 128) - 1


def shoup_precomp(w: int, q: int) -> int:
    return (w << 128) // q


def mul128_hi_counted(a: int, b: int) -> tuple[int, int]:
    """2x2 64-bit mul returning upper 128 bits (13 insns: 4 MUL + 4 UMULH + 5 add/adc)."""
    a0, a1 = a & MASK64, (a >> 64) & MASK64
    b0, b1 = b & MASK64, (b >> 64) & MASK64
    insns = 0
    p00 = a0 * b0; insns += 2
    p01 = a0 * b1; insns += 2
    p10 = a1 * b0; insns += 2
    p11 = a1 * b1; insns += 2
    z0 = p00 & MASK64
    c0 = p00 >> 64
    s1 = c0 + (p01 & MASK64); z1 = s1 & MASK64; c1 = s1 >> 64; insns += 1
    s2 = z1 + (p10 & MASK64); z1 = s2 & MASK64; c2 = s2 >> 64; insns += 1
    s3 = (p01 >> 64) + (p10 >> 64) + (p11 & MASK64) + c1 + c2
    z2 = s3 & MASK64; c3 = s3 >> 64; insns += 2
    z3 = (p11 >> 64) + c3; insns += 1
    full = z0 | (z1 << 64) | (z2 << 128) | (z3 << 192)
    assert full == a * b
    return full >> 128, insns


def mul128_lo_counted(a: int, b: int) -> tuple[int, int]:
    """Truncated 2x2 64-bit mul returning ONLY lower 128 bits (6 insns:
    1 MUL + 1 UMULH for a0*b0, 2 MUL for a0*b1 & a1*b0, 2 ADD for hi64)."""
    a0, a1 = a & MASK64, (a >> 64) & MASK64
    b0, b1 = b & MASK64, (b >> 64) & MASK64
    p00 = a0 * b0
    lo = p00 & MASK64
    hi = (p00 >> 64)
    # 2 MADD / (MUL + ADD)
    hi = (hi + ((a0 * b1) & MASK64)) & MASK64
    hi = (hi + ((a1 * b0) & MASK64)) & MASK64
    res = lo | (hi << 64)
    assert res == ((a * b) & MASK128)
    return res, 6


def shoup_mul_proth122_opt(a: int, w: int, w_shoup: int, q: int) -> tuple[int, int]:
    """Exact 122-bit Proth-Shoup mul in 31 scalar AArch64 insns (zero `% q`).
    13 (q_est) + 6 (lo_aw) + 6 (lo_qq) + 2 (SUBS/SBC) + 4 (cond sub q) = 31 insns!
    """
    assert 0 <= a < q and 0 <= w < q
    q_est, c1 = mul128_hi_counted(a, w_shoup)
    lo_aw, c2 = mul128_lo_counted(a, w)
    lo_qq, c3 = mul128_lo_counted(q_est, q)
    r = (lo_aw - lo_qq) & MASK128
    if r >= q:
        r -= q
    insns = c1 + c2 + c3 + 2 + 4
    assert r == (a * w) % q
    return r, insns


def fwd_mod_proth122_counted(x: int, dj: int, q: int) -> tuple[int, int]:
    """Reduce a 381-bit BLS12-381 F_p integer x into [0, q) for Proth-122 prime
    q = 2^122 - dj * 2^85 + 1 using the 122-bit radix identity:
        2^122 == dj * 2^85 - 1 (mod q).
    Splits x into 4 chunks (122, 122, 122, 15 bits) and folds from top down.
    """
    assert 0 <= x < (1 << 384)
    mask122 = (1 << 122) - 1
    c0 = x & mask122
    c1 = (x >> 122) & mask122
    c2 = (x >> 244) & mask122
    c3 = x >> 366
    alpha = (dj << 85) - 1  # < 2^94
    insns = 4  # chunk extracts
    # Fold c3 -> c2 -> c1 -> c0
    acc = c3
    for chunk in (c2, c1, c0):
        # Multiply acc * alpha + chunk; track exact value and fold any >= 2^122 overflow
        acc = acc * alpha + chunk
        insns += 10
        while acc >= (1 << 122):
            hi = acc >> 122
            lo = acc & mask122
            acc = lo + hi * alpha
            insns += 10
    if acc >= q:
        acc -= q
    if acc >= q:
        acc -= q
    insns += 8
    assert acc == x % q
    return acc, insns


def main():
    t0 = time.perf_counter()
    primes = find_proth122_primes(7)
    rng = random.Random(20261217)

    # 1. Verify optimized 31-insn Shoup mul across all 7 CRT primes
    tested = 0
    shoup_counts = set()
    for dj, q in primes:
        ws = [1, 2, q - 1, q - 2, (1 << 85), (1 << 121) - 1, rng.randrange(q), rng.randrange(q)]
        for w in ws:
            w_sh = shoup_precomp(w, q)
            adv_a = [0, 1, q - 1, q - 2, MASK64, (1 << 85), (1 << 121) - 1]
            adv_a.extend(rng.randrange(q) for _ in range(25))
            for a in adv_a:
                _, k = shoup_mul_proth122_opt(a, w, w_sh, q)
                shoup_counts.add(k)
                tested += 1

    # 2. Verify forward mod q_j reduction on adversarial + random 381-bit BLS12-381 F_p inputs
    adv_x = [0, 1, 2, BLS12_P - 1, BLS12_P - 2, (1 << 122) - 1, (1 << 122), (1 << 244), (1 << 366), (1 << 381) - 1]
    adv_x.extend(rng.randrange(BLS12_P) for _ in range(100))
    fwd_max = 0
    fwd_min = 10**9
    fwd_tests = 0
    for x in adv_x:
        for dj, q in primes:
            _, k = fwd_mod_proth122_counted(x, dj, q)
            fwd_max = max(fwd_max, k)
            fwd_min = min(fwd_min, k)
            fwd_tests += 1

    # Total 7-prime forward reduction cost
    print({
        "ok": True,
        "elapsed_s": round(time.perf_counter() - t0, 3),
        "shoup_opt_tests_passed": tested,
        "shoup_opt_insns_exact": sorted(shoup_counts),
        "savings_vs_unopt_shoup": 45 - max(shoup_counts),
        "fwd_modq7_tests_passed": fwd_tests,
        "fwd_mod_single_prime_range": [fwd_min, fwd_max],
        "fwd_modq7_worst_case_total": 7 * fwd_max,
    })


if __name__ == "__main__":
    main()
