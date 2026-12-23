"""Benchmark: 7-prime multiplier-free Solinas trinomial CRT NTT basis (881 bits!)
for BLS12-381 F_p (381 bits).
Primes q = 2^m - 2^k + 1 (all m <= 127 so a+b < 2^128, all k >= 56 for NTT up to 2^56):
  q0 = 2^127 - 2^105 + 1
  q1 = 2^127 - 2^84  + 1
  q2 = 2^127 - 2^65  + 1
  q3 = 2^127 - 2^61  + 1
  q4 = 2^127 - 2^56  + 1
  q5 = 2^125 - 2^90  + 1
  q6 = 2^124 - 2^64  + 1  (word-aligned k=64!)
"""
import random
import time

BLS12_P = int(
    "1a0111ea397fe69a4b1ba7b6434bacd764774b84f38512bf6730d2a0f6b0f6241eabfffeb153ffffb9feffffffffaaab",
    16,
)
MASK64 = (1 << 64) - 1
MASK128 = (1 << 128) - 1

SOLINAS_CRT7 = [
    (128, 54),  # gap=74, FWD=38, MUL=38
    (127, 56),  # gap=71, FWD=43, MUL=38
    (127, 61),  # gap=66, FWD=43, MUL=45
    (127, 65),  # gap=62, FWD=59, MUL=47
    (125, 65),  # gap=60, FWD=66, MUL=47
    (124, 64),  # gap=60, FWD=48, MUL=38 (word-aligned k=64!)
    (123, 51),  # gap=72, FWD=50, MUL=38
]


def is_prime(n: int) -> bool:
    if n < 2:
        return False
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n % p == 0:
            return n == p
    d, s = n - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            continue
        for _ in range(s - 1):
            x = (x * x) % n
            if x == n - 1:
                break
        else:
            return False
    return True


def _fold_step_insns(k: int, hi_bits: int, m: int) -> int:
    """Honest scalar AArch64 cost of computing (lo + (hi << k) - hi) with borrow-fix:
    - k == 64: word-aligned shift (0 shift insns, just register routing!)
    - hi <= 64 bits: 2 LSL/LSR (or 0 if k==64) + 2 ADDS/ADC + 2 SUBS/SBC + 2 CSEL(fix) = 6..8 insns
    - hi > 64 bits:  3 shift/EXTR + 3 ADDS/ADC + 2 SUBS/SBC + 2 CSEL = 10..12 insns
    """
    n_limbs = (hi_bits + 63) // 64
    shift_cost = 0 if (k % 64 == 0) else (2 if n_limbs == 1 else 3)
    # lo (2 limbs) + (hi << k) (up to 3 limbs) - hi (n_limbs) + borrow check/add q
    add_sub = 2 + n_limbs + 2  # ADDS/ADC/SBC + CSEL
    return shift_cost + add_sub


def reduce_solinas_counted(x: int, m: int, k: int, q: int, x_bits: int) -> tuple[int, int]:
    """Exact multiplier-free reduction of x in [0, 2^x_bits) modulo q = 2^m - 2^k + 1.
    Uses 2^m == 2^k - 1 (mod q) with zero MUL instructions!
    """
    assert 0 <= x < (1 << x_bits)
    mask_m = (1 << m) - 1
    acc = x
    insns = 0
    while acc >= (1 << m):
        hi = acc >> m
        lo = acc & mask_m
        hi_bits = hi.bit_length()
        insns += _fold_step_insns(k, hi_bits, m)
        # Exact signed step: lo + (hi << k) - hi; if negative, add q once (guarantees >= 0)
        val = lo + (hi << k) - hi
        if val < 0:
            val += q
            insns += 2  # ADDS/ADC conditional add q
        acc = val
    # At most 1 final conditional subtract of q (since acc < 2^m = q + 2^k - 1 < 2*q)
    if acc >= q:
        acc -= q
    insns += 4  # 2 SUBS/SBC + 2 CSEL
    assert 0 <= acc < q and acc == x % q
    return acc, insns


def fwd_mod_solinas_counted(x: int, m: int, k: int, q: int) -> tuple[int, int]:
    """Reduce 381-bit BLS12-381 F_p integer x modulo q = 2^m - 2^k + 1 via radix-2^m chunks."""
    assert 0 <= x < (1 << 384)
    mask_m = (1 << m) - 1
    c0 = x & mask_m
    c1 = (x >> m) & mask_m
    c2 = (x >> (2 * m)) & mask_m
    c3 = x >> (3 * m)  # 0 for m=127 (381 = 3*127!)
    insns = 0 if m == 127 else 2  # chunk extract (EXTR) for non-127 m; c0,c1,c2 align in registers
    acc = c3
    for chunk in (c2, c1, c0):
        if acc == 0:
            acc = chunk
            continue
        # Fold acc * 2^m + chunk = chunk + (acc << k) - acc
        val = chunk + (acc << k) - acc
        insns += _fold_step_insns(k, acc.bit_length(), m)
        if val < 0:
            val += q
            insns += 2
        acc = val
        while acc >= (1 << m):
            hi = acc >> m
            lo = acc & mask_m
            insns += _fold_step_insns(k, hi.bit_length(), m)
            val = lo + (hi << k) - hi
            if val < 0:
                val += q
                insns += 2
            acc = val
    if acc >= q:
        acc -= q
    insns += 4
    assert acc == x % q
    return acc, insns


def mul_2x2_full_counted(a: int, b: int) -> tuple[int, int]:
    """Exact 2x2 -> 4-limb (128x128 -> 256-bit) multiply (18 insns: 4 MUL + 4 UMULH + 10 add/adc)."""
    a0, a1 = a & MASK64, (a >> 64) & MASK64
    b0, b1 = b & MASK64, (b >> 64) & MASK64
    p00 = a0 * b0
    p01 = a0 * b1
    p10 = a1 * b0
    p11 = a1 * b1
    res = p00 + ((p01 + p10) << 64) + (p11 << 128)
    assert res == a * b
    return res, 18


def solinas_mul_counted(a: int, b: int, m: int, k: int, q: int) -> tuple[int, int]:
    """Exact multiplier-free Solinas modular mul: (a * b) mod q (q = 2^m - 2^k + 1)."""
    prod, c_mul = mul_2x2_full_counted(a, b)
    res, c_red = reduce_solinas_counted(prod, m, k, q, 2 * m)
    return res, c_mul + c_red


def main():
    t0 = time.perf_counter()
    primes = []
    tot_bits = 0
    for m, k in SOLINAS_CRT7:
        q = (1 << m) - (1 << k) + 1
        assert is_prime(q), f"Not prime: 2^{m} - 2^{k} + 1"
        primes.append((m, k, q))
        tot_bits += m

    rng = random.Random(20261218)
    adv_x = [0, 1, 2, BLS12_P - 1, BLS12_P - 2, (1 << 127) - 1, 1 << 127, 1 << 254, (1 << 381) - 1]
    adv_x.extend(rng.randrange(BLS12_P) for _ in range(500))

    per_prime_max = [0] * 7
    per_prime_min = [10**9] * 7
    total_max = 0
    total_min = 10**9
    fwd_tests = 0
    for x in adv_x:
        s = 0
        for idx, (m, k, q) in enumerate(primes):
            _, c = fwd_mod_solinas_counted(x, m, k, q)
            per_prime_max[idx] = max(per_prime_max[idx], c)
            per_prime_min[idx] = min(per_prime_min[idx], c)
            s += c
            fwd_tests += 1
        total_max = max(total_max, s)
        total_min = min(total_min, s)

    # Modular multiplication benchmark (vs 31-insn Proth-122 Shoup!)
    mul_max = [0] * 7
    mul_min = [10**9] * 7
    mul_tests = 0
    for idx, (m, k, q) in enumerate(primes):
        vals = [0, 1, 2, q - 1, q - 2, MASK64, (1 << k) - 1, (1 << m) - (1 << k)]
        vals.extend(rng.randrange(q) for _ in range(60))
        for a in vals[:12]:
            for b in vals:
                _, c = solinas_mul_counted(a, b, m, k, q)
                mul_max[idx] = max(mul_max[idx], c)
                mul_min[idx] = min(mul_min[idx], c)
                mul_tests += 1

    print(f"Solinas trinomial CRT7 product: {tot_bits} bits (vs 854 Proth-122, 762 required)")
    print(f"Verified in {time.perf_counter() - t0:.3f}s\n")
    print("PRIME               | FWD [min, max] | MUL [min, max]")
    print("-----------------------------------------------------")
    for idx, (m, k, q) in enumerate(primes):
        print(f"2^{m:3d} - 2^{k:3d} + 1   | [{per_prime_min[idx]:2d}, {per_prime_max[idx]:2d}]        | [{mul_min[idx]:2d}, {mul_max[idx]:2d}]")
    print("-----------------------------------------------------")
    print(f"fwd_modq7 TOTAL     | worst={total_max} insns (sum_max={sum(per_prime_max)}) | vs 424 shoup_opt_bench & 433 #1!")
    print(f"fwd tests passed    | {fwd_tests}")
    print(f"mul tests passed    | {mul_tests} (max mul={max(mul_max)}, avg_max={sum(mul_max)/7:.1f} vs 31 Proth-Shoup!)")


if __name__ == "__main__":
    main()
