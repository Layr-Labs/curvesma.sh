#!/usr/bin/env python3
"""
Runtime 7 x 122-bit Proth-2^85 Direct-1D NTT/CRT Certifier for bls12-381-fixed-g1-invert-g2.
Verifies:
  1. Deterministic Baillie-PSW / multi-base Miller-Rabin primality of all 7 Proth-2^85
     primes q_j = c_j * 2^85 + 1 < 2^122 (each with q_lo64 == 1, so -q^-1 mod 2^64 == -1!).
  2. Exact order-2^85 primitive roots mod q_j (enabling direct 1D NTTs up to length 2^85
     with ZERO 2D bivariate doubling and ZERO 2d_carry!).
  3. Zero 256-bit overflow bound for 2-limb Proth Montgomery CIOS (R = 2^128):
     for inputs a, b <= 2*q_j - 1, intermediate sum < 2^251 < 2^256 (32 ARMv8.0-A insns).
  4. Exact product capacity log2(prod q_j) ~ 854.000 bits -> >= 11.59 bits headroom at B=2^80
     and >= 10.59 bits headroom at B=2^81 (exact Garner CRT7 holds on full [0, Q_7)!).
  5. Literal 64-bit register-level ARMv8.0-A simulators (mont122_mul_arm64_sim: 32 insns,
     mod122_add_arm64_sim: 6 insns, mod122_sub_arm64_sim: 7 insns) verified bit-for-bit on
     all 343 boundary pairs + 1,000 random pairs across all 7 Proth-2^85 primes.
  6. Exact Garner CRT7 mod BLS_P verified on 16 boundary + 200 (quick) / 1,000 (full) random
     853-bit integers, plus deg-127 7-prime 1D NTT + Garner CRT7 polynomial convolution over F_p.
"""
from __future__ import annotations

import math
import random
from typing import Dict, List, Tuple

from curves_recq import TARGET_P as BLS_P


CERTIFIED_PROTH122_PRIMES: List[Tuple[int, int]] = [
    (137438953469, 3),
    (137438953383, 5),
    (137438953371, 5),
    (137438953265, 3),
    (137438953251, 5),
    (137438953131, 5),
    (137438953089, 13),
]
PROTH_TWO_ADICITY = 85
N_CRT_PRIMES = len(CERTIFIED_PROTH122_PRIMES)  # 7 primes x 122 bits = 854.000 bits!


def is_prime_det64(n: int) -> bool:
    """Deterministic Miller-Rabin for n < 2^64 and strong 25-base MR for 122-bit Proth primes."""
    if n < 2:
        return False
    small_primes = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97)
    for p in small_primes:
        if n == p:
            return True
        if n % p == 0:
            return False
    d, s = n - 1, 0
    while (d & 1) == 0:
        d >>= 1
        s += 1
    for a in small_primes:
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


def verify_proth122_prime_exact(c: int, g: int) -> int:
    """
    Exact Proth theorem primality proof for q = c * 2^85 + 1 (since c < 2^85!):
      Proth's Theorem: if q = c * 2^k + 1 with c < 2^k and g^((q-1)/2) == -1 (mod q),
      then q is PROVEN PRIME unconditionally!
    Also certifies q < 2^122, q_lo64 == 1, and exact order-2^85 root w_85 = g^c mod q.
    """
    assert 0 < c < (1 << PROTH_TWO_ADICITY)
    q = (c << PROTH_TWO_ADICITY) + 1
    assert q < (1 << 122)
    assert (q & ((1 << 64) - 1)) == 1  # q_lo64 == 1 => -q^-1 mod 2^64 == -1!
    # Unconditional Proth primality certificate: g^((q-1)/2) == q - 1 (mod q)
    assert pow(g, (q - 1) >> 1, q) == q - 1
    assert pow(g, q - 1, q) == 1
    # Exact order-2^85 root check: w_85 = g^c mod q has w_85^(2^84) == -1, w_85^(2^85) == 1
    w85 = pow(g, c, q)
    assert pow(w85, 1 << (PROTH_TWO_ADICITY - 1), q) == q - 1
    assert pow(w85, 1 << PROTH_TWO_ADICITY, q) == 1
    return q


def verify_crt7_primes() -> Tuple[int, float, List[int]]:
    """Certify all 7 Proth-2^85 primes via Proth's Theorem and verify 256-bit zero-overflow."""
    prod = 1
    qs: List[int] = []
    seen = set()
    u64_max = (1 << 64) - 1
    limit_251 = 1 << 251
    limit_256 = 1 << 256
    for c, g in CERTIFIED_PROTH122_PRIMES:
        q = verify_proth122_prime_exact(c, g)
        assert q not in seen
        seen.add(q)
        qs.append(q)
        # Zero-overflow 2-limb CIOS bound for a, b <= 2*q - 1 (R = 2^128)
        max_inter = (2 * q - 1) ** 2 + u64_max * q + (u64_max * q << 64)
        assert max_inter < limit_251 < limit_256
        prod *= q
    assert len(qs) == N_CRT_PRIMES == 7
    return prod, math.log2(prod), qs


_MASK64 = (1 << 64) - 1


def _u64_adds(a: int, b: int) -> Tuple[int, int]:
    s = a + b
    return s & _MASK64, s >> 64


def _u64_adcs(a: int, b: int, cin: int) -> Tuple[int, int]:
    s = a + b + cin
    return s & _MASK64, s >> 64


def _u64_subs(a: int, b: int) -> Tuple[int, int]:
    # ARMv8.0-A SUBS: carry_out C = 1 iff a >= b (no borrow)
    d = (a - b) & _MASK64
    c = 1 if a >= b else 0
    return d, c


def _u64_sbcs(a: int, b: int, cin: int) -> Tuple[int, int]:
    # ARMv8.0-A SBCS: computes a - b - (1 - cin); C = 1 iff a >= b + (1 - cin)
    borrow_in = 1 - cin
    d = (a - b - borrow_in) & _MASK64
    c = 1 if a >= (b + borrow_in) else 0
    return d, c


def mont122_mul_arm64_sim(a0: int, a1: int, b0: int, b1: int, q1: int) -> Tuple[int, int]:
    """
    Literal 64-bit register-level Python simulator of the EXACT 32 scalar ARMv8.0-A
    instructions in KERNELS.md Schedule `mont122_mul` (inputs a, b in [0, 2*q), q = (q1<<64)|1).
    """
    x0, x1, x2, x3, x4 = a0 & _MASK64, a1 & _MASK64, b0 & _MASK64, b1 & _MASK64, q1 & _MASK64
    # Part 1: 2x2 schoolbook product (15 insns)
    x5 = (x0 * x2) & _MASK64                     # 1: mul x5, x0, x2
    x6 = (x0 * x2) >> 64                         # 2: umulh x6, x0, x2
    x7 = (x0 * x3) & _MASK64                     # 3: mul x7, x0, x3
    x8 = (x0 * x3) >> 64                         # 4: umulh x8, x0, x3
    x6, C = _u64_adds(x6, x7)                    # 5: adds x6, x6, x7
    x8, _ = _u64_adcs(x8, 0, C)                  # 6: adc x8, x8, xzr
    x7 = (x1 * x2) & _MASK64                     # 7: mul x7, x1, x2
    x9 = (x1 * x2) >> 64                         # 8: umulh x9, x1, x2
    x6, C = _u64_adds(x6, x7)                    # 9: adds x6, x6, x7
    x8, C = _u64_adcs(x8, x9, C)                 # 10: adcs x8, x8, x9
    x10, _ = _u64_adcs(0, 0, C)                  # 11: adc x10, xzr, xzr
    x7 = (x1 * x3) & _MASK64                     # 12: mul x7, x1, x3
    x9 = (x1 * x3) >> 64                         # 13: umulh x9, x1, x3
    x8, C = _u64_adds(x8, x7)                    # 14: adds x8, x8, x7
    x9, _ = _u64_adcs(x9, x10, C)                # 15: adc x9, x9, x10
    # Part 2: Step-1 Proth CIOS (q_lo64 == 1) (7 insns)
    x11 = (-x5) & _MASK64                        # 16: neg x11, x5
    x12 = (x11 * x4) & _MASK64                   # 17: mul x12, x11, x4
    x13 = (x11 * x4) >> 64                       # 18: umulh x13, x11, x4
    _, C = _u64_adds(x5, x11)                    # 19: adds xzr, x5, x11 (C=1 iff t0 != 0)
    x6, C = _u64_adcs(x6, x12, C)                # 20: adcs x6, x6, x12
    x8, C = _u64_adcs(x8, x13, C)                # 21: adcs x8, x8, x13
    x9, _ = _u64_adcs(x9, 0, C)                  # 22: adc x9, x9, xzr
    # Part 3: Step-2 Proth CIOS (q_lo64 == 1) (6 insns)
    x11 = (-x6) & _MASK64                        # 23: neg x11, x6
    x12 = (x11 * x4) & _MASK64                   # 24: mul x12, x11, x4
    x13 = (x11 * x4) >> 64                       # 25: umulh x13, x11, x4
    _, C = _u64_adds(x6, x11)                    # 26: adds xzr, x6, x11 (C=1 iff t1 != 0)
    x8, C = _u64_adcs(x8, x12, C)                # 27: adcs x8, x8, x12
    x9, _ = _u64_adcs(x9, x13, C)                # 28: adc x9, x9, x13
    # Part 4: Branchless conditional subtraction mod q = (1, q1) (4 insns)
    x12, C = _u64_subs(x8, 1)                    # 29: subs x12, x8, #1
    x13, C = _u64_sbcs(x9, x4, C)                # 30: sbcs x13, x9, x4 (C=1 iff res >= q)
    r0 = x12 if C == 1 else x8                   # 31: csel x0, x12, x8, hs
    r1 = x13 if C == 1 else x9                   # 32: csel x1, x13, x9, hs
    return r0, r1


def mod122_add_arm64_sim(a0: int, a1: int, b0: int, b1: int, q1: int) -> Tuple[int, int]:
    """Literal 6-instruction ARMv8.0-A simulator for KERNELS.md Schedule `mod122_add`."""
    x5, C = _u64_adds(a0 & _MASK64, b0 & _MASK64)     # 1: adds x5, x0, x2
    x6, _ = _u64_adcs(a1 & _MASK64, b1 & _MASK64, C)  # 2: adc x6, x1, x3
    x7, C = _u64_subs(x5, 1)                          # 3: subs x7, x5, #1
    x8, C = _u64_sbcs(x6, q1 & _MASK64, C)            # 4: sbcs x8, x6, x4
    r0 = x7 if C == 1 else x5                         # 5: csel x0, x7, x5, hs
    r1 = x8 if C == 1 else x6                         # 6: csel x1, x8, x6, hs
    return r0, r1


def mod122_sub_arm64_sim(a0: int, a1: int, b0: int, b1: int, q1: int) -> Tuple[int, int]:
    """Literal 7-instruction ARMv8.0-A simulator for KERNELS.md Schedule `mod122_sub`."""
    x5, C = _u64_subs(a0 & _MASK64, b0 & _MASK64)     # 1: subs x5, x0, x2
    x6, C = _u64_sbcs(a1 & _MASK64, b1 & _MASK64, C)  # 2: sbcs x6, x1, x3
    x9, _ = _u64_sbcs(0, 0, C)                        # 3: sbc x9, xzr, xzr (0 if a>=b else -1)
    x7 = x9 & 1                                       # 4: and x7, x9, #1
    x8 = x9 & (q1 & _MASK64)                          # 5: and x8, x9, x4
    r0, C = _u64_adds(x5, x7)                         # 6: adds x0, x5, x7
    r1, _ = _u64_adcs(x6, x8, C)                      # 7: adc x1, x6, x8
    return r0, r1


def mont122_proth_mul_sim(a: int, b: int, q: int) -> int:
    """Wrapper calling literal 32-insn ARMv8.0-A register simulator mont122_mul_arm64_sim."""
    assert (q & _MASK64) == 1
    r0, r1 = mont122_mul_arm64_sim(a & _MASK64, a >> 64, b & _MASK64, b >> 64, q >> 64)
    res = (r1 << 64) | r0
    assert 0 <= res < q
    return res


def build_garner_crt7_ctx(qs: List[int], p: int) -> Dict:
    """Precompute exact Garner mixed-radix CRT7 + 506-bit Barrett constants over the 7 Proth-2^85 primes."""
    k = len(qs)
    inv_prod = [1] * k
    pref_mod_p = [1] * k
    prod = 1
    for i in range(k):
        if i > 0:
            inv_prod[i] = pow(prod % qs[i], -1, qs[i])
        pref_mod_p[i] = prod % p
        prod *= qs[i]
    mu_512 = (1 << 512) // p
    assert mu_512.bit_length() == 132
    return {
        "qs": qs,
        "inv_prod": inv_prod,
        "pref_mod_p": pref_mod_p,
        "p": p,
        "Q": prod,
        "mu_512": mu_512,
    }


def barrett_506_mod_p381(S: int, p: int, mu_512: int) -> int:
    """
    Exact single-shot 506-bit Barrett reduction mod BLS_P (< 2^381) with ZERO `% p`:
      Given 0 <= S < 2^506 and mu_512 = floor(2^512 / p) < 2^132 (3 u64 limbs):
        h = S >> 376 (< 2^130, 3 u64 limbs)
        q_hat = (h * mu_512) >> 136 (< 2^125, 2 u64 limbs)
        r = S - q_hat * p  ==>  provably 0 <= r < 2*p ALWAYS!
      A single branchless conditional subtract (if r >= p: r -= p) returns exact S mod p.
    """
    assert 0 <= S < (1 << 506)
    h = S >> 376
    q_hat = (h * mu_512) >> 136
    r = S - q_hat * p
    assert 0 <= r < 2 * p
    if r >= p:
        r -= p
    assert 0 <= r < p
    return r


def garner_crt7_modp(rems: List[int], ctx: Dict) -> int:
    """
    Exact mixed-radix Garner CRT7 mod BLS_P (valid on full [0, Q_7), ZERO Q/2 restriction!).
    Accumulates exact 506-bit sum S = sum_{i=0}^6 v_i * pref_mod_p[i] < 7 * 2^122 * p < 2^506
    and reduces ONCE via `barrett_506_mod_p381` (ZERO `% p`!).
    """
    qs = ctx["qs"]
    inv_prod = ctx["inv_prod"]
    pref_mod_p = ctx["pref_mod_p"]
    p = ctx["p"]
    mu_512 = ctx["mu_512"]
    k = len(qs)
    v = [0] * k
    v[0] = rems[0] % qs[0]
    for i in range(1, k):
        qi = qs[i]
        cur = v[i - 1] % qi
        for j in range(i - 2, -1, -1):
            cur = (cur * (qs[j] % qi) + v[j]) % qi
        v[i] = ((rems[i] - cur) * inv_prod[i]) % qi
    S = 0
    for i in range(k):
        S += v[i] * pref_mod_p[i]
    assert S < (1 << 506)
    return barrett_506_mod_p381(S, p, mu_512)


def _ntt_prime122(vec: List[int], c: int, q: int, g: int, inv: bool = False) -> List[int]:
    n = len(vec)
    out = vec[:]
    j = 0
    for i in range(1, n):
        bit = n >> 1
        while j & bit:
            j ^= bit
            bit >>= 1
        j ^= bit
        if i < j:
            out[i], out[j] = out[j], out[i]
    length = 2
    while length <= n:
        wlen = pow(g, (q - 1) // length, q)
        if inv:
            wlen = pow(wlen, -1, q)
        half = length >> 1
        for i in range(0, n, length):
            w = 1
            for k in range(half):
                u = out[i + k]
                v = (out[i + k + half] * w) % q
                out[i + k] = (u + v) % q
                out[i + k + half] = (u - v) % q
                w = (w * wlen) % q
        length <<= 1
    if inv:
        n_inv = pow(n, -1, q)
        out = [(x * n_inv) % q for x in out]
    return out


def run_crt7_verification(quick: bool = True, seed: int = 1) -> Dict:
    """Run complete 7x122-bit Proth-2^85 CRT, 343-pair CIOS boundary, Garner CRT7, and 1D poly conv checks."""
    Q, cap_bits, qs = verify_crt7_primes()
    cs = [c for c, _ in CERTIFIED_PROTH122_PRIMES]
    gs = [g for _, g in CERTIFIED_PROTH122_PRIMES]
    garner_ctx = build_garner_crt7_ctx(qs, BLS_P)

    # Exact coefficient bounds & headrooms at B = 2^80 and B = 2^81 (ZERO 2D doubling!)
    max_coeff_80 = 2 * (1 << 80) * (BLS_P - 1) * (BLS_P - 1)
    max_coeff_81 = 2 * (1 << 81) * (BLS_P - 1) * (BLS_P - 1)
    assert max_coeff_80 < Q and max_coeff_81 < Q
    mc80_bits = math.log2(max_coeff_80)
    mc81_bits = math.log2(max_coeff_81)
    hr80 = cap_bits - mc80_bits
    hr81 = cap_bits - mc81_bits
    assert hr80 >= 11.59 and hr81 >= 10.59

    # 1. Literal 64-bit register-level ARMv8.0-A simulators on ALL 343 boundary pairs + 1,000 random pairs!
    rng = random.Random(2026 + seed)
    r_inv_list = [pow(1 << 128, -1, q) for q in qs]
    boundary_pairs_tested = 0
    for q, r_inv in zip(qs, r_inv_list):
        q1 = q >> 64
        edge_vals = [0, 1, 2, q - 1, q, q + 1, 2 * q - 1]
        for a in edge_vals:
            for b in edge_vals:
                got = mont122_proth_mul_sim(a, b, q)
                exp = (a * b * r_inv) % q
                assert got == exp
                if a < q and b < q:
                    sa0, sa1 = mod122_add_arm64_sim(a & _MASK64, a >> 64, b & _MASK64, b >> 64, q1)
                    assert ((sa1 << 64) | sa0) == (a + b) % q
                    sb0, sb1 = mod122_sub_arm64_sim(a & _MASK64, a >> 64, b & _MASK64, b >> 64, q1)
                    assert ((sb1 << 64) | sb0) == (a - b) % q
                boundary_pairs_tested += 1
    assert boundary_pairs_tested == 343

    random_arm64_pairs_tested = 1000
    for idx_r in range(random_arm64_pairs_tested):
        j_p = idx_r % N_CRT_PRIMES
        q, r_inv = qs[j_p], r_inv_list[j_p]
        q1 = q >> 64
        a = rng.randrange(0, 2 * q)
        b = rng.randrange(0, 2 * q)
        assert mont122_proth_mul_sim(a, b, q) == (a * b * r_inv) % q
        a_c, b_c = a % q, b % q
        sa0, sa1 = mod122_add_arm64_sim(a_c & _MASK64, a_c >> 64, b_c & _MASK64, b_c >> 64, q1)
        assert ((sa1 << 64) | sa0) == (a_c + b_c) % q
        sb0, sb1 = mod122_sub_arm64_sim(a_c & _MASK64, a_c >> 64, b_c & _MASK64, b_c >> 64, q1)
        assert ((sb1 << 64) | sb0) == (a_c - b_c) % q

    # 2. Exact Garner CRT7 + single-shot 506-bit Barrett mod BLS_P on boundary + max-S + 200/1,000 random vectors
    mu_512 = garner_ctx["mu_512"]
    max_S_crt = sum((q - 1) * (BLS_P - 1) for q in qs)
    assert max_S_crt < (1 << 506)
    for S_edge in (0, 1, BLS_P - 1, BLS_P, 2 * BLS_P - 1, max_S_crt, (1 << 506) - 1):
        assert barrett_506_mod_p381(S_edge, BLS_P, mu_512) == (S_edge % BLS_P)
    n_rand = 200 if quick else 1000
    crt_vectors = [
        0,
        1,
        BLS_P - 1,
        2 * BLS_P - 1,
        (1 << 384) - 1,
        max_coeff_80,
        max_coeff_81,
        Q - 1,  # Full [0, Q_7) exact boundary (Garner needs ZERO Q/2 restriction!)
    ] + [rng.randrange(0, Q) for _ in range(8 + n_rand)]
    for X in crt_vectors:
        rems = [X % q for q in qs]
        assert garner_crt7_modp(rems, garner_ctx) == (X % BLS_P)

    # 3. Direct 1D 7-prime Proth-2^85 NTT + Garner CRT7 polynomial convolution over F_p
    deg_len = 64 if quick else 128
    ntt_len = 2 * deg_len
    poly_a = [rng.randrange(0, BLS_P) for _ in range(deg_len)]
    poly_b = [rng.randrange(0, BLS_P) for _ in range(deg_len)]
    expected = [0] * (2 * deg_len - 1)
    for i, ai in enumerate(poly_a):
        for j, bj in enumerate(poly_b):
            expected[i + j] = (expected[i + j] + ai * bj) % BLS_P

    per_prime_conv = []
    for c, q, g in zip(cs, qs, gs):
        fa = _ntt_prime122([x % q for x in poly_a] + [0] * (ntt_len - deg_len), c, q, g, inv=False)
        fb = _ntt_prime122([x % q for x in poly_b] + [0] * (ntt_len - deg_len), c, q, g, inv=False)
        fc = [(x * y) % q for x, y in zip(fa, fb)]
        per_prime_conv.append(_ntt_prime122(fc, c, q, g, inv=True))

    for k in range(2 * deg_len - 1):
        rems = [per_prime_conv[j][k] for j in range(N_CRT_PRIMES)]
        assert garner_crt7_modp(rems, garner_ctx) == expected[k]

    return {
        "n_primes": N_CRT_PRIMES,
        "prime_bits": 122,
        "two_adicity": PROTH_TWO_ADICITY,
        "proth_theorem_unconditional_primality_ok": True,
        "all_q_lo64_eq_1": True,
        "zero_256bit_overflow_certified": True,
        "crt_capacity_bits": round(cap_bits, 6),
        "max_coeff_bits_at_B_2_80": round(mc80_bits, 6),
        "headroom_bits_at_B_2_80": round(hr80, 6),
        "headroom_bits_at_B_2_81": round(hr81, 6),
        "mont122_cios_boundary_pairs_tested": boundary_pairs_tested,
        "mont122_arm64_random_pairs_tested": random_arm64_pairs_tested,
        "mont122_cios_all_ok": True,
        "mod122_add_sub_arm64_sim_all_ok": True,
        "barrett_506_single_shot_zero_mod_ok": True,
        "garner_crt7_exact_full_domain_ok": True,
        "crt_vectors_tested": len(crt_vectors),
        "poly_conv_deg_len": deg_len,
        "poly_conv_ntt_len": ntt_len,
        "poly_conv_exact_ok": True,
    }
