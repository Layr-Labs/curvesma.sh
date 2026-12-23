"""Lazy conj x frob^4 (|E|=6) canonicalization prototype for BN254 G_T.

Key algebraic shortcut:
  In F_{p^12} = F_{p^2}[w]/(w^6 - xi), phi_p^4(c_i * w^i) = c_i * omega^{2i mod 3} * w^i
  where omega in F_p is a primitive cube root of unity (omega^2 + omega + 1 = 0 mod p).
  So choosing the canonical representative by min(c1[0], omega*c1[0], omega^2*c1[0])
  needs ONLY 1 F_p mul (since omega^2*x = -x - omega*x mod p!), and applying the winning
  phi_p^4 power needs AT MOST 8 F_p muls (c0, c3 are unchanged; c1,c2,c4,c5 are F_{p^2}
  scaled by base-field omega or omega^2). Conjugation (phi_p^6) is 0 muls!
"""
import json
import math
import random
import time

from frob12_bench import P, R, fp12_conj, fp12_frob, fp12_mul

# Find exact base-field primitive cube root of unity omega corresponding to phi_p^4(c1) = c1 * omega_p
# In frob12_bench: phi_p^4 multiplies c1 by gamma[1]^4 = xi^{2(p-1)/3} (check if it lies in F_p!)
from frob12_bench import GAMMA, fp2_pow, fp2_mul, fp2_conj

# Alternating conjugation: phi_p^4(c_i) = c_i * (gamma[i] * conj(gamma[i]))^2!
def norm_sq(g): return fp2_pow(fp2_mul(g, fp2_conj(g)), 2)
G1_4 = norm_sq(GAMMA[1])
G2_4 = norm_sq(GAMMA[2])
G3_4 = norm_sq(GAMMA[3])
G4_4 = norm_sq(GAMMA[4])
G5_4 = norm_sq(GAMMA[5])
assert G1_4[1] == 0 and G2_4[1] == 0 and G3_4 == (1, 0) and G4_4[1] == 0 and G5_4[1] == 0
W1 = G1_4[0]
W2 = G2_4[0]
assert (W1 * W1 + W1 + 1) % P == 0 and W2 == (W1 * W1) % P and G4_4[0] == W1 and G5_4[0] == W2


def fp12_frob4(a, power: int):
    """Apply (phi_p^4)^power for power in {0, 1, 2}.
    Uses ONLY 8 F_p muls (c0, c3 unchanged; c1,c2,c4,c5 scaled by base-field W1 or W2).
    """
    if power == 0:
        return a
    s1 = W1 if power == 1 else W2
    s2 = W2 if power == 1 else W1
    c0, c2, c4 = a[0]
    c1, c3, c5 = a[1]
    sc = lambda z, s: ((z[0] * s) % P, (z[1] * s) % P)
    return ((c0, sc(c2, s2), sc(c4, s1)), (sc(c1, s1), c3, sc(c5, s2)))


def canon_lazy_e6(a):
    """Lazy |E|=6 canonicalization:
      1. Compare c1[0] under {1, W1, W2} using ONLY 1 F_p mul + 1 F_p add/neg!
      2. Apply winning phi_p^4 power (0 muls if k=0, 8 F_p muls if k in {1,2}).
      3. Apply free cyclotomic conjugation (a0, -a1) if c1[1] > (P - c1[1]) % P (0 muls).
    """
    x = a[1][0][0]
    x1 = (x * W1) % P
    x2 = (-x - x1) % P
    assert x2 == (x * W2) % P
    # Use conjugation-invariant key min(v, P - v) so conj and frob^4 commute in canon!
    k0 = min(x, P - x)
    k1 = min(x1, P - x1)
    k2 = min(x2, P - x2)
    if k0 <= k1 and k0 <= k2:
        k = 0
    elif k1 <= k0 and k1 <= k2:
        k = 1
    else:
        k = 2
    b = fp12_frob4(a, k)
    neg_flag = 0
    if b[1][0][1] > (P - b[1][0][1]) % P:
        b = fp12_conj(b)
        neg_flag = 1
    return b, k, neg_flag


def main():
    t0 = time.perf_counter()
    rng = random.Random(20261217)
    # 1. Verify exact fp12_frob4 == (phi_p)^4 on random BN254 F_{p^12} elements
    for _ in range(10):
        rf2 = lambda: (rng.randrange(P), rng.randrange(P))
        rf6 = lambda: (rf2(), rf2(), rf2())
        a = (rf6(), rf6())
        f4 = a
        for _ in range(4):
            f4 = fp12_frob(f4)
        assert fp12_frob4(a, 1) == f4
        f8 = f4
        for _ in range(4):
            f8 = fp12_frob(f8)
        assert fp12_frob4(a, 2) == f8
        # Verify canonical invariance across ALL 6 elements of the orbit {conj^e * frob4^k(a)}!
        c_ref, _, _ = canon_lazy_e6(a)
        for k in (0, 1, 2):
            ak = fp12_frob4(a, k)
            assert canon_lazy_e6(ak)[0] == c_ref
            assert canon_lazy_e6(fp12_conj(ak))[0] == c_ref

    # 2. Exact BN254 G_T step-cost comparison (C = 20,000, 1 F_p mul = 157 insns)
    fp_mul = 157
    fp12_mul_insns = 10664
    # Lazy E6 worst-case: 1 F_p mul (fingerprint) + 8 F_p muls (apply frob4) + ~64 insns (cmp/conj/add)
    e6_extra_wc = 9 * fp_mul + 64
    # Expected (k=0 saves 8 F_p muls 1/3 of the time):
    e6_extra_exp = (1 + (2.0 / 3.0) * 8) * fp_mul + 64
    r_eff = math.sqrt(R)
    rows = []
    for label, eq_ord, extra in [
        ("pure_mult_E1", 1, 0),
        ("conj_E2", 2, 24),
        ("lazy_e6_exp", 6, e6_extra_exp),
        ("lazy_e6_worst_case", 6, e6_extra_wc),
    ]:
        step_insns = fp12_mul_insns + extra
        e_steps = (r_eff / math.sqrt(eq_ord)) * math.sqrt(math.pi / 2.0) * math.erf(math.sqrt(6.0))
        e_total = 1.0 + 0.3910 * e_steps * (step_insns / 20000.0)
        rows.append({
            "mode": label,
            "eq_order": eq_ord,
            "extra_insns": round(extra, 1),
            "step_insns": round(step_insns, 1),
            "e_total_log2": round(math.log2(e_total), 4),
            "vs_E1_bits": round(math.log2(e_total) - 124.8613, 4),
            "vs_accepted_126_1_bits": round(math.log2(e_total) - 126.1, 4),
        })

    print(json.dumps({
        "ok": True,
        "elapsed_s": round(time.perf_counter() - t0, 3),
        "omega_in_Fp": True,
        "frob4_verified_10_of_10": True,
        "orbit_6_invariance_verified_10_of_10": True,
        "bn254_lazy_e6_tradeoff": rows,
    }, indent=2))


if __name__ == "__main__":
    main()
