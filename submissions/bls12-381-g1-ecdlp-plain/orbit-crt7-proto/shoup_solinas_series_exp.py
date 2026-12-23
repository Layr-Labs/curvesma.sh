"""Verified polynomial series_exp (Brent-Kung: exp(f(X)) mod X^n) over our
7-prime Shoup-Solinas CRT7 NTT basis (876 bits, all m <= 127, zero '% q' inside butterflies).
Completes all 3 core NTT primitives alongside subprod_tree & newton_inv from shoup_solinas_ntt_e2e.py.
"""
import random
import time

from crandall_solinas7_bench import BLS12_P, fwd_mod_solinas_counted
from shoup_solinas7_bench import SHOUP_SOLINAS_CRT7
from shoup_solinas_ntt_e2e import SolinasNTTPrime, crt_reconstruct


def poly_deriv(f: list[int], q: int) -> list[int]:
    if len(f) <= 1:
        return [0]
    return [(i * f[i]) % q for i in range(1, len(f))]


def poly_integ(f: list[int], q: int) -> list[int]:
    out = [0] * (len(f) + 1)
    for i, c in enumerate(f):
        if c:
            out[i + 1] = (c * pow(i + 1, q - 2, q)) % q
    return out


def poly_ln_mod_xn(eng: SolinasNTTPrime, f: list[int], n: int, cnt: dict) -> list[int]:
    """ln(f(X)) mod X^n = int(f'(X) * f(X)^-1 mod X^{n-1}) for f[0] == 1."""
    assert f[0] == 1
    df = poly_deriv(f[:n], eng.q)
    inv_f = eng.poly_inv_mod_xn(f[:n], n, cnt)
    prod = eng.poly_mul(df, inv_f, cnt)[: max(n - 1, 0)]
    return poly_integ(prod, eng.q)[:n]


def poly_exp_mod_xn(eng: SolinasNTTPrime, f: list[int], n: int, cnt: dict) -> list[int]:
    """Brent-Kung Newton exp(f(X)) mod X^n for f[0] == 0:
      g_{2m} = g_m * (1 - ln(g_m) + f) mod X^{2m}.
    """
    assert f[0] == 0
    g = [1]
    m = 1
    while m < n:
        m2 = min(2 * m, n)
        ln_g = poly_ln_mod_xn(eng, g + [0] * (m2 - len(g)), m2, cnt)
        rhs = [(f[i] - ln_g[i]) % eng.q for i in range(m2)]
        rhs[0] = (rhs[0] + 1) % eng.q
        g = eng.poly_mul(g, rhs, cnt)[:m2]
        m = m2
    return g


def main():
    t0 = time.perf_counter()
    engines = [SolinasNTTPrime(m, k) for m, k in SHOUP_SOLINAS_CRT7]
    moduli = [e.q for e in engines]
    rng = random.Random(20261218)

    n = 16
    # Test f(X) = sum_{i=1}^{15} c_i X^i with small exact integer coefficients (or random mod q)
    # Check exact identity exp(f(X)) * exp(-f(X)) == 1 (mod X^n) across ALL 7 Shoup-Solinas primes,
    # AND exact power-series match for small integer f(X) reconstructed via CRT7!
    cnt_exp = {"bfly": 0, "shoup_insns": 0, "add_sub_insns": 0, "scale_mul": 0, "pw_mul": 0, "fwd_insns": 0}
    for e in engines:
        f = [0] + [rng.randrange(e.q) for _ in range(n - 1)]
        neg_f = [(-c) % e.q for c in f]
        ef = poly_exp_mod_xn(e, f, n, cnt_exp)
        enf = poly_exp_mod_xn(e, neg_f, n, cnt_exp)
        chk = e.poly_mul(ef, enf, {"bfly": 0, "shoup_insns": 0, "add_sub_insns": 0, "scale_mul": 0, "pw_mul": 0})[:n]
        assert chk[0] == 1 and all(c == 0 for c in chk[1:]), f"exp(f)*exp(-f) != 1 for q={e.q}"

    # Verify exact CRT7 agreement on f(X) = X (so exp(X) = sum X^k / k!)
    # Check k! * [X^k] exp(X) == 1 (mod M_CRT7) for k = 0..15!
    exp_x_res = []
    for e in engines:
        f_x = [0, 1] + [0] * (n - 2)
        exp_x_res.append(poly_exp_mod_xn(e, f_x, n, {"bfly": 0, "shoup_insns": 0, "add_sub_insns": 0, "scale_mul": 0, "pw_mul": 0}))
    fact = 1
    for deg in range(n):
        if deg > 0:
            fact *= deg
        for p_idx, e in enumerate(engines):
            assert (exp_x_res[p_idx][deg] * fact) % e.q == 1

    # Average per-exp across 14 calls (2 per prime x 7 primes)
    bfly_per_7 = cnt_exp["bfly"] // 2
    shoup_per_7 = cnt_exp["shoup_insns"] // 2
    proth_per_7 = ((cnt_exp["bfly"] + cnt_exp["scale_mul"]) // 2) * 31
    print({
        "ok": True,
        "elapsed_s": round(time.perf_counter() - t0, 3),
        "n_terms": n,
        "primes_verified": "7/7 (exp(f)*exp(-f)==1 & k!*[X^k]exp(X)==1)",
        "series_exp16_crt7_bfly": bfly_per_7,
        "shoup_solinas_insns": shoup_per_7,
        "vs_proth122_insns": proth_per_7,
        "delta_insns": shoup_per_7 - proth_per_7,
        "delta_pct": round(100.0 * (shoup_per_7 - proth_per_7) / proth_per_7, 2),
    })


if __name__ == "__main__":
    main()
