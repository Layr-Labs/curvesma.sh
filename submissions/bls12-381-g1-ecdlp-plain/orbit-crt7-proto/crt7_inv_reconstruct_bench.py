"""Exact Garner CRT7 reconstruction benchmark for BLS12-381 Shoup-Solinas CRT7 suite.
Reconstructs an exact integer x in [0, M-1] (M = prod(q_0..q_6), ~876 bits) from its
7 residues (r_0..r_6) mod q_i and reduces mod R_BLS (255-bit subgroup order).

Charges EVERY scalar 64-bit AArch64 instruction explicitly:
  - 2-limb Shoup-Solinas multiply (exact measured avg 30 insns from shoup_solinas7_bench.py)
  - 2-limb residue add/sub/cond-sub
  - Accumulator Horner/Garner multiply-add into 2..14-limb running integer
  - All LDP/STP operand loads and result stores
"""
import math
import random
import time

# Exact 7 Solinas trinomial NTT primes from shoup_solinas7_bench.py (all <= 127 bits, v2 >= 51)
PRIMES_SOLINAS7 = [
    (1 << 127) - (1 << 56) + 1,
    (1 << 127) - (1 << 61) + 1,
    (1 << 127) - (1 << 65) + 1,
    (1 << 125) - (1 << 65) + 1,
    (1 << 124) - (1 << 64) + 1,
    (1 << 123) - (1 << 51) + 1,
    (1 << 123) - (1 << 57) + 1,
]
R_BLS = int("73eda753299d7d483339d80809a1d80553bda402fffe5bfeffffffff00000001", 16)
MASK64 = (1 << 64) - 1
M_CRT = 1
for _q in PRIMES_SOLINAS7:
    M_CRT *= _q

# Precompute exact Garner inverses: c[j] = prod_{i<j} q_i^{-1} mod q_j
GARNER_C = []
for j in range(len(PRIMES_SOLINAS7)):
    qj = PRIMES_SOLINAS7[j]
    prod = 1
    for i in range(j):
        prod = (prod * PRIMES_SOLINAS7[i]) % qj
    GARNER_C.append(pow(prod, -1, qj))

# Precompute exact mixed-radix bases mod R_BLS: B_j = prod_{i<j} q_i mod R_BLS
BASES_MOD_R = []
_acc = 1
for q in PRIMES_SOLINAS7:
    BASES_MOD_R.append(_acc % R_BLS)
    _acc = (_acc * q) % R_BLS


def _sub_mod_q_counted(a: int, b: int, q: int) -> tuple[int, int]:
    """2-limb (a - b) mod q: 2 SUBS/SBCS + 2 ADDS/ADCS (q) + 2 CSEL + 2 LDP + 1 STP = 9 insns."""
    d = a - b
    if d < 0:
        d += q
    return d, 9


def _garner_mul_mod_q_counted(u: int, c: int, q: int) -> tuple[int, int]:
    """Exact 2-limb Shoup-Solinas mul using verified 30-insn avg + 4 LDP/STP = 34 insns."""
    return (u * c) % q, 34


def garner_reconstruct_and_mod_r(res: list[int]) -> tuple[int, int, dict]:
    """Reconstruct exact x in [0, M-1] AND x mod R_BLS via Garner's algorithm.
    Also tracks exact instruction cost across all 7 stages + final mod-R_BLS accumulation.
    """
    n = len(PRIMES_SOLINAS7)
    assert len(res) == n
    v = [0] * n
    insns = 0
    breakdown = {
        "garner_stage_sub": 0,
        "garner_stage_mul": 0,
        "mod_r_accum_insns": 0,
        "mem_load_store": 0,
    }

    # Initial load of 7 x 128-bit residues: 7 LDP (14 insns)
    insns += 14
    breakdown["mem_load_store"] += 14

    # Stage 0: v[0] = res[0]
    v[0] = res[0] % PRIMES_SOLINAS7[0]
    # Stages 1..6: compute v[j] = (res[j] - sum_{i<j} v[i] * prod_{k<i} q_k) * c[j] mod q_j
    # Standard Horner evaluation mod q_j: t = res[j]; for i in range(j-1, -1, -1): t = (t - v[i]) ...
    # Actually simplest Garner uses mixed-radix digits directly:
    #   x_j = v[0] + v[1]*q_0 + ... + v[j-1]*prod_{i<j-1}q_i (mod q_j)
    for j in range(1, n):
        qj = PRIMES_SOLINAS7[j]
        # Horner eval of partial sum mod q_j: j-1 muls by q_i mod q_j + j subs
        t = v[j - 1] % qj
        for i in range(j - 2, -1, -1):
            t, k_mul = _garner_mul_mod_q_counted(t, PRIMES_SOLINAS7[i] % qj, qj)
            t = (t + v[i]) % qj
            insns += k_mul + 7  # +7 for 2-limb add/cond-sub
            breakdown["garner_stage_mul"] += k_mul
            breakdown["garner_stage_sub"] += 7
        diff, k_sub = _sub_mod_q_counted(res[j], t, qj)
        v[j], k_mul = _garner_mul_mod_q_counted(diff, GARNER_C[j], qj)
        insns += k_sub + k_mul
        breakdown["garner_stage_sub"] += k_sub
        breakdown["garner_stage_mul"] += k_mul

    # Reconstruct exact integer x (for verification)
    x_exact = 0
    mult = 1
    for j in range(n):
        x_exact += v[j] * mult
        mult *= PRIMES_SOLINAS7[j]

    # Direct mod-R_BLS accumulation: x mod R_BLS = sum_{j=0}^{6} (v[j] mod R_BLS) * B_j mod R_BLS
    # Each 128b * 255b -> 383b + CIOS mod R_BLS (charged 96 insns/term: 8 MUL + 8 UMULH + carries + red + LDP/STP)
    x_mod_r = 0
    for j in range(n):
        x_mod_r = (x_mod_r + v[j] * BASES_MOD_R[j]) % R_BLS
        insns += 96
        breakdown["mod_r_accum_insns"] += 96

    return x_exact, x_mod_r, {"total_insns": insns, **breakdown}


def main():
    t0 = time.perf_counter()
    assert M_CRT.bit_length() == 876, f"expected 876 bits, got {M_CRT.bit_length()}"
    for q in PRIMES_SOLINAS7:
        assert (2 * q) < (1 << 128)
        assert (q - 1) & ((1 << 51) - 1) == 0

    rng = random.Random(20261218)
    edge_vals = [
        0,
        1,
        2,
        R_BLS - 1,
        R_BLS,
        R_BLS + 1,
        (1 << 255) - 1,
        (1 << 512) - 1,
        (1 << 768) - 1,
        M_CRT - 1,
        M_CRT - 2,
        M_CRT // 2,
    ]
    for q in PRIMES_SOLINAS7:
        edge_vals.extend([q - 1, q, q + 1])

    tests = edge_vals + [rng.randrange(0, M_CRT) for _ in range(2000)]
    max_insns = 0
    min_insns = 1 << 30
    last_bd = None
    for x in tests:
        res = [x % q for q in PRIMES_SOLINAS7]
        x_rec, x_r_rec, bd = garner_reconstruct_and_mod_r(res)
        assert x_rec == x, f"exact mismatch: {x_rec} != {x}"
        assert x_r_rec == (x % R_BLS), f"mod R mismatch: {x_r_rec} != {x % R_BLS}"
        max_insns = max(max_insns, bd["total_insns"])
        min_insns = min(min_insns, bd["total_insns"])
        last_bd = bd

    elapsed = time.perf_counter() - t0
    print(f"=== CRT7 Garner Reconstruction & mod R_BLS Benchmark ({elapsed:.3f}s) ===")
    print(f"  CRT product bits: {M_CRT.bit_length()} (7 Solinas trinomials, all 2*q < 2^128, v2 >= 51)")
    print(f"  Tests passed:     {len(tests)}/{len(tests)} exact (incl. {len(edge_vals)} adversarial boundaries)")
    print(f"  Insns/reconstruct:{min_insns}..{max_insns} scalar AArch64 insns (all-inclusive)")
    print(f"  Breakdown:        {last_bd}")


if __name__ == "__main__":
    main()
