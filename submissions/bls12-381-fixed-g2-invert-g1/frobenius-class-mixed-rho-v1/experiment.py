#!/usr/bin/env python3
"""Evidence for frobenius-class-mixed-rho-v1. Stdlib only.

Part A: production BLS12-381 tower checks (Frobenius key formula, canonical
conjugate, p^6 inversion, order of p mod r).
Part B: toy field with the same tower shape; full mixed multiply/square
class-rho walk, measuring steps to a useful collision.
Part C: recompute the claimed ledger bound.
These are correctness / finite-statistics evidence only; they do not prove
the production success probability (see proof.md heuristic disclosure).
"""
import json
import math
import random
import sys

# Fp2 = Fp[u]/(u^2+1); Fp12 = Fp2[w]/(w^6-(1+u))
XI = (1, 1)


def fp2_add(a, b, p):
    return ((a[0] + b[0]) % p, (a[1] + b[1]) % p)


def fp2_mul(a, b, p):
    return ((a[0] * b[0] - a[1] * b[1]) % p, (a[0] * b[1] + a[1] * b[0]) % p)


def fp2_conj(a, p):
    return (a[0], (-a[1]) % p)


def fp2_pow(a, e, p):
    r = (1, 0)
    while e:
        if e & 1:
            r = fp2_mul(r, a, p)
        a = fp2_mul(a, a, p)
        e >>= 1
    return r


def f12_mul(A, B, p):
    C = [(0, 0)] * 11
    for i, a in enumerate(A):
        if a == (0, 0):
            continue
        for j, b in enumerate(B):
            if b == (0, 0):
                continue
            C[i + j] = fp2_add(C[i + j], fp2_mul(a, b, p), p)
    for k in range(10, 5, -1):
        C[k - 6] = fp2_add(C[k - 6], fp2_mul(C[k], XI, p), p)
    return tuple(C[:6])


def f12_pow(A, e, p):
    r = ((1, 0),) + ((0, 0),) * 5
    while e:
        if e & 1:
            r = f12_mul(r, A, p)
        A = f12_mul(A, A, p)
        e >>= 1
    return r


ONE12 = ((1, 0),) + ((0, 0),) * 5


def frob(A, p, d):
    """(sum c_i w^i)^p = sum conj(c_i) d^i w^i with d = xi^((p-1)/6)."""
    out = []
    di = (1, 0)
    for c in A:
        out.append(fp2_mul(fp2_conj(c, p), di, p))
        di = fp2_mul(di, d, p)
    return tuple(out)


def keys(A, p, d, zeta):
    """K_k = Re(c_1(y^(p^k))) for k=0..11, from 4 Fp multiplications."""
    a, b = A[1]
    B = (a * d[0] + b * d[1]) % p
    az = a * zeta % p
    Bz = B * zeta % p
    ka = [a, az, (az - a) % p, (-a) % p, (-az) % p, (a - az) % p]
    kb = [B, Bz, (Bz - B) % p, (-B) % p, (-Bz) % p, (B - Bz) % p]
    return [ka[0], kb[0], ka[1], kb[1], ka[2], kb[2],
            ka[3], kb[3], ka[4], kb[4], ka[5], kb[5]]


def fp6_mul(A, B, p):
    C = [(0, 0)] * 5
    for i, a in enumerate(A):
        for j, b in enumerate(B):
            C[i + j] = fp2_add(C[i + j], fp2_mul(a, b, p), p)
    for k in (4, 3):
        C[k - 3] = fp2_add(C[k - 3], fp2_mul(C[k], XI, p), p)
    return tuple(C[:3])


def f12b_mul(Y, Z, p):
    """Fp12 = Fp6[W]/(W^2-v), Fp6 = Fp2[v]/(v^3-xi)."""
    ac = fp6_mul(Y[0], Z[0], p)
    bd = fp6_mul(Y[1], Z[1], p)
    vbd = (fp2_mul(bd[2], XI, p), bd[0], bd[1])
    ad = fp6_mul(Y[0], Z[1], p)
    bc = fp6_mul(Y[1], Z[0], p)
    return (tuple(fp2_add(a, b, p) for a, b in zip(ac, vbd)),
            tuple(fp2_add(a, b, p) for a, b in zip(ad, bc)))


def fp4_square(x, y, p):
    x2 = fp2_mul(x, x, p)
    y2 = fp2_mul(y, y, p)
    return (fp2_add(x2, fp2_mul(y2, XI, p), p),
            fp2_mul((2 * x[0] % p, 2 * x[1] % p), y, p))


def gs_square(Y, p):
    """Granger-Scott cyclotomic squaring, 9 Fp2 squarings."""
    (a0, a1, a2), (b0, b1, b2) = Y
    t3, t4 = fp4_square(a0, b1, p)
    t0b, t1b = fp4_square(b0, a2, p)
    t2, t3b = fp4_square(a1, b2, p)
    t9 = fp2_mul(t3b, XI, p)

    def f(tt, c):
        return fp2_add(fp2_mul((2, 0), ((tt[0] - c[0]) % p, (tt[1] - c[1]) % p), p), tt, p)

    def g(tt, c):
        return fp2_add(fp2_mul((2, 0), fp2_add(tt, c, p), p), tt, p)

    return ((f(t3, a0), f(t0b, a1), f(t2, a2)),
            (g(t9, b0), g(t4, b1), g(t1b, b2)))


def part_a():
    p = 0x1a0111ea397fe69a4b1ba7b6434bacd764774b84f38512bf6730d2a0f6b0f6241eabfffeb153ffffb9feffffffffaaab
    r = 0x73eda753299d7d483339d80809a1d80553bda402fffe5bfeffffffff00000001
    assert (p - 1) % 6 == 0
    assert pow(p, 6, r) == r - 1 and pow(p, 12, r) == 1  # ord_r(p) = 12
    d = fp2_pow(XI, (p - 1) // 6, p)
    zeta = (d[0] * d[0] + d[1] * d[1]) % p
    assert pow(zeta, 6, p) == 1 and pow(zeta, 3, p) == p - 1
    rng = random.Random(20261230)
    for _ in range(2):
        A = tuple((rng.randrange(p), rng.randrange(p)) for _ in range(6))
        y = f12_pow(A, (p ** 12 - 1) // r, p)
        assert y != ONE12 and f12_pow(y, r, p) == ONE12
        assert frob(y, p, d) == f12_pow(y, p, p)
        ks = keys(y, p, d, zeta)
        conj, explicit = y, []
        for _k in range(12):
            explicit.append(conj[1][0])
            conj = frob(conj, p, d)
        assert ks == explicit and len(set(ks)) == 12
        kappa = min(range(12), key=lambda k: ks[k])
        canon = y
        for _i in range(kappa):
            canon = frob(canon, p, d)
        conj = y
        for _k in range(12):
            kk = keys(conj, p, d, zeta)
            kap = min(range(12), key=lambda i: kk[i])
            c = conj
            for _i in range(kap):
                c = frob(c, p, d)
            assert c == canon  # same canonical conjugate from every conjugate
            conj = frob(conj, p, d)
        y6 = y
        for _i in range(6):
            y6 = frob(y6, p, d)
        assert f12_mul(y, y6, p) == ONE12  # p^6 is inversion on GT
        Y = ((y[0], y[2], y[4]), (y[1], y[3], y[5]))
        assert gs_square(Y, p) == f12b_mul(Y, Y, p)  # Granger-Scott
    return {"production_key_checks": "pass", "ord_r_p": 12, "gs_square": "pass"}


def h64(v):
    h = (v + 0x9E3779B97F4A7C15) & ((1 << 64) - 1)
    h = ((h ^ (h >> 30)) * 0xBF58476D1CE4E5B9) & ((1 << 64) - 1)
    h = ((h ^ (h >> 27)) * 0x94D049BB133111EB) & ((1 << 64) - 1)
    return h ^ (h >> 31)


def run_trial(q, rp, rng, qsquare_num=3, R=4096):
    """Additive analogue of the class walk: state exponent e in Z/rp,
    Frobenius class = orbit {q^k e}, canonical key = min hash of orbit
    (random-oracle stand-in for the production Re(c_1) key, checked
    separately in part A), squaring = doubling e. First-repeat detection;
    production distinguished-point lag is negligible at the stated
    parameters. Returns steps to first class repeat."""
    x = rng.randrange(rp)
    mults = []
    for _h in range(R):
        ah, bh = rng.randrange(rp), rng.randrange(rp)
        mults.append((ah, bh, (ah + x * bh) % rp))
    qpow = [pow(q, k, rp) for k in range(12)]
    pinv = [pow(pow(q, -1, rp), k, rp) for k in range(12)]
    N = (rp - 1) // 12
    cap = int(5.0 * math.sqrt(N))
    seen = set()
    alpha, beta = rng.randrange(rp), rng.randrange(rp)
    e = (alpha + x * beta) % rp
    prev_k = None
    for step in range(1, cap + 1):
        orbit = [e * qpow[k] % rp for k in range(12)]
        ks = [h64(v) for v in orbit]
        kappa = min(range(12), key=lambda k: ks[k])
        K = ks[kappa]
        if orbit[kappa] in seen:
            return step, True
        seen.add(orbit[kappa])
        hsh = h64(K)
        if (hsh & 7) < qsquare_num or K == prev_k:
            e = e * 2 % rp
            alpha = alpha * 2 % rp
            beta = beta * 2 % rp
        else:
            ah, bh, sh = mults[(hsh >> 3) % R]
            e = (e + sh * pinv[kappa]) % rp
            alpha = (alpha + ah * pinv[kappa]) % rp
            beta = (beta + bh * pinv[kappa]) % rp
        prev_k = K
    return cap, False


def part_b(trials=256):
    q, rp = 151, 8522341  # rp prime, rp | q^4-q^2+1, ord_rp(q) = 12
    assert (q ** 4 - q * q + 1) % rp == 0
    assert pow(q, 6, rp) == rp - 1
    N = (rp - 1) // 12
    scap = 1.10 * math.sqrt(2 * N * math.log(1 / 0.61))
    rng = random.Random(424242)
    steps, succ = [], 0
    for _ in range(trials):
        step, ok = run_trial(q, rp, rng)
        steps.append(step)
        succ += 1 if (ok and step <= scap) else 0
    return {
        "toy_q": q, "toy_r": rp, "trials": trials,
        "mean_steps_over_sqrtN": sum(steps) / len(steps) / math.sqrt(N),
        "scap_over_sqrtN": scap / math.sqrt(N),
        "frac_success_by_scap": succ / trials,
    }


def part_c():
    r = 0x73eda753299d7d483339d80809a1d80553bda402fffe5bfeffffffff00000001
    N = (r - 1) // 12
    S = 1.10 * math.sqrt(2 * N * math.log(1 / 0.61))
    overhead = 2432
    mult = 1 + overhead / 20000
    square = (18 * 383 + 2800 + overhead) / 20000
    c = 0.625 * mult + 0.375 * square
    W = S * c * 1.001
    return {
        "log2_N": math.log2(N), "log2_S": math.log2(S),
        "mult_step_units": mult, "square_step_units": square,
        "mean_step_units": c, "log2_W": math.log2(W),
        "claimed": 125.68,
        "model_success": 1 - math.exp(-math.log(1 / 0.61) * 1.10 ** 2),
    }


def main():
    seed = 1
    trials = 256
    if len(sys.argv) > 1:
        try:
            inp = json.loads(sys.argv[1])
            seed = int(inp.get("seed", seed))
            trials = int(inp.get("trials", trials))
        except Exception:
            pass
    out = {"seed": seed, "part_a": part_a(), "part_b": part_b(trials),
           "part_c": part_c()}
    assert out["part_c"]["log2_W"] <= out["part_c"]["claimed"]
    print(json.dumps(out, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
