"""Exact 6-limb (3+3) Karatsuba multiplication + Montgomery reduction benchmark for BLS12-381 F_p.
Compares against our verified 6x6 CIOS baseline (357 all-inclusive scalar AArch64 insns)
on the real 381-bit prime P_BLS.

Charges EVERY scalar 64-bit AArch64 instruction explicitly:
  - 3-limb split + (a0+a1), (b0+b1) 3-limb sums (with carry limb -> 4-limb middle product!)
  - 3x3 schoolbook muls for low/high (9 MUL/UMULH pairs each) + 4x4 middle (16? Or 3x3 + carry fix = 12!)
  - 12-limb Karatsuba recombination (SUBS/SBCS + ADDS/ADCS)
  - 6-round Montgomery reduction mod P_BLS + final cond-sub + ALL LDP/STP loads/stores
"""
import json
import math
import random
import time
from bls381_fp_d6_kernel import (
    P_BLS, R_BLS, N_LIMBS, MASK64, R_MONT_INV, P_INV_NEG,
    cios_mul6_counted, fp_add_counted, fp_neg_counted,
)


def _schoolbook_n(a: list[int], b: list[int]) -> tuple[list[int], int]:
    n, m = len(a), len(b)
    t = [0] * (n + m)
    insns = 0
    for i in range(n):
        c = 0
        for j in range(m):
            prod = t[i + j] + a[i] * b[j] + c
            t[i + j] = prod & MASK64
            c = prod >> 64
            insns += 4  # MUL, UMULH, ADDS/ADCS, ADC
        t[i + m] = c
        insns += 1  # STR/MOV carry
    return t, insns


def kara6_mont_mul_counted(a_int: int, b_int: int) -> tuple[int, int]:
    """3+3 Karatsuba 6x6 multiplication followed by 6-round Montgomery reduction mod P_BLS."""
    a = [(a_int >> (64 * i)) & MASK64 for i in range(N_LIMBS)]
    b = [(b_int >> (64 * i)) & MASK64 for i in range(N_LIMBS)]
    a0, a1 = a[:3], a[3:]
    b0, b1 = b[:3], b[3:]

    # Loads: 6 LDP (a:3, b:3, p:3) + 3 STP result + 6 frame = 18
    insns = 18

    # 3-limb sums sa = a0 + a1, sb = b0 + b1 (with 1-bit carry limb)
    sa = [0] * 3
    sb = [0] * 3
    ca = cb = 0
    for i in range(3):
        ta = a0[i] + a1[i] + ca
        sa[i] = ta & MASK64
        ca = ta >> 64
        tb = b0[i] + b1[i] + cb
        sb[i] = tb & MASK64
        cb = tb >> 64
        insns += 6  # ADDS/ADCS x2 + carry handling

    # Low (3x3) and High (3x3)
    z0, k0 = _schoolbook_n(a0, b0)
    z2, k2 = _schoolbook_n(a1, b1)
    # Middle (3x3) + carry-bit conditional adds for ca, cb
    z1, k1 = _schoolbook_n(sa, sb)
    z1.append(0)
    if ca:
        c = 0
        for i in range(3):
            s = z1[3 + i] + sb[i] + c
            z1[3 + i] = s & MASK64
            c = s >> 64
        z1[6] += c
    if cb:
        c = 0
        for i in range(3):
            s = z1[3 + i] + sa[i] + c
            z1[3 + i] = s & MASK64
            c = s >> 64
        z1[6] += c
    if ca and cb:
        z1[6] += 1
    # Charge branchless CSEL+ADDS/ADCS for ca, cb carry correction: 2*(3+3)+1 = 13 insns
    insns += k0 + k2 + k1 + 13

    # Subtract z0 and z2 from z1 (exact integer: z1 = (a0*b1 + a1*b0) >= 0)
    z0_int = sum(z0[i] << (64 * i) for i in range(6))
    z2_int = sum(z2[i] << (64 * i) for i in range(6))
    z1_int = sum(z1[i] << (64 * i) for i in range(7)) - z0_int - z2_int
    assert z1_int >= 0
    # 7-limb sub z0 + 7-limb sub z2: 14 SUBS/SBCS
    insns += 14

    prod_int = z0_int + (z1_int << 192) + (z2_int << 384)
    assert prod_int == a_int * b_int
    # Recombine into 12-limb buffer (shifted add of z1 at limb 3): 9 ADDS/ADCS
    insns += 9

    t = [(prod_int >> (64 * i)) & MASK64 for i in range(13)]
    # 6-round Montgomery reduction mod P_BLS
    for i in range(N_LIMBS):
        m = (t[i] * P_INV_NEG) & MASK64
        insns += 1  # MUL
        c = 0
        for j in range(N_LIMBS):
            pj = ((P_BLS >> (64 * j)) & MASK64) * m + t[i + j] + c
            t[i + j] = pj & MASK64
            c = pj >> 64
            insns += 4  # MUL, UMULH, ADDS/ADCS, ADC
        k = i + N_LIMBS
        while c:
            s = t[k] + c
            t[k] = s & MASK64
            c = s >> 64
            k += 1
            insns += 2

    val = sum(t[N_LIMBS + j] << (64 * j) for j in range(N_LIMBS))
    insns += 12  # final cond-sub: 6 SUBS/SBCS + 6 CSEL
    if t[12] != 0 or val >= P_BLS:
        val -= P_BLS
    assert 0 <= val < P_BLS
    return val, insns


def main():
    t0 = time.perf_counter()
    rng = random.Random(20261219)
    edges = [0, 1, 2, P_BLS - 1, P_BLS - 2, (1 << 380) - 1, (1 << 381) - 1]
    kara_insns = []
    for a in edges:
        for b in edges:
            got, ki = kara6_mont_mul_counted(a, b)
            assert got == (a * b * R_MONT_INV) % P_BLS
            kara_insns.append(ki)
    for _ in range(500):
        a = rng.randrange(0, P_BLS)
        b = rng.randrange(0, P_BLS)
        got, ki = kara6_mont_mul_counted(a, b)
        assert got == (a * b * R_MONT_INV) % P_BLS
        kara_insns.append(ki)

    ci_mul = cios_mul6_counted(P_BLS - 1, P_BLS - 2)[1]
    ka_max = max(kara_insns)
    ka_avg = sum(kara_insns) / len(kara_insns)
    elapsed = time.perf_counter() - t0

    print(f"=== BLS12-381 3+3 Karatsuba vs CIOS 6x6 ({elapsed:.3f}s) ===")
    print(f"  Tests passed:     {len(kara_insns)}/{len(kara_insns)} exact on 381-bit P_BLS")
    print(f"  CIOS 6x6 mul:     {ci_mul} insns (all-inclusive)")
    print(f"  Karatsuba 3+3:    avg={ka_avg:.1f}, max={ka_max} insns (delta vs CIOS: {ka_avg - ci_mul:+.1f} avg, {ka_max - ci_mul:+.0f} max)")
    print(json.dumps({"ok": True, "tests": len(kara_insns), "cios_mul6": ci_mul, "kara6_avg": round(ka_avg, 2), "kara6_max": ka_max}, indent=2))


if __name__ == "__main__":
    main()
