"""Live toy-curve cube-root (d = 3) & sextic (d = 6) multiplicative-orbit collision benchmark.
Uses a BLS-shaped j = 0 curve E: y^2 = x^3 + 7 over F_p (p == 1 mod 3) with prime-order
subgroup of order r where 3 | (r - 1), matching BLS12-381's structural properties.

Measures:
  1. Exact endomorphism identity: phi(x, y) = (omega * x, y) == [lam] * (x, y) for all points.
  2. Empirical collision count K_coll across 100 random trials comparing:
       - d = 1 (plain points, no orbit canonicalization)
       - d = 3 (cube-root endomorphism orbit: min(x, omega*x, omega^2*x))
       - d = 6 (joint +-y + cube-root orbit: min(x, omega*x, omega^2*x) + min(y, p-y))
  3. Exact empirical speedup ratios vs theoretical sqrt(d) (sqrt(3) = 1.732, sqrt(6) = 2.449).
"""
import json
import math
import random
import time


def is_prime(n: int) -> bool:
    if n < 2:
        return False
    for d in range(2, int(n**0.5) + 1):
        if n % d == 0:
            return False
    return True


def ec_add(p1, p2, p: int):
    if p1 is None:
        return p2
    if p2 is None:
        return p1
    x1, y1 = p1
    x2, y2 = p2
    if x1 == x2:
        if (y1 + y2) % p == 0:
            return None
        s = (3 * x1 * x1 * pow(2 * y1, -1, p)) % p
    else:
        s = ((y2 - y1) * pow(x2 - x1, -1, p)) % p
    x3 = (s * s - x1 - x2) % p
    y3 = (s * (x1 - x3) - y1) % p
    return (x3, y3)


def ec_mul(k: int, pt, p: int):
    res, cur = None, pt
    while k > 0:
        if k & 1:
            res = ec_add(res, cur, p)
        cur = ec_add(cur, cur, p)
        k >>= 1
    return res


def find_bls_shaped_curve(min_p: int = 10000):
    """Find p == 1 (mod 3) where E: y^2 = x^3 + 7 has prime order r with 3 | (r - 1)."""
    for p in range(min_p | 1, min_p + 20000, 2):
        if p % 3 != 1 or not is_prime(p):
            continue
        # Count points quickly via Legendre symbol
        order = 1
        for x in range(p):
            rhs = (pow(x, 3, p) + 7) % p
            if rhs == 0:
                order += 1
            elif pow(rhs, (p - 1) // 2, p) == 1:
                order += 2
        if is_prime(order) and (order - 1) % 3 == 0:
            # Find primitive cube roots omega mod p and lam mod order
            omega = next(pow(g, (p - 1) // 3, p) for g in range(2, p) if pow(g, (p - 1) // 3, p) != 1)
            assert pow(omega, 3, p) == 1 and omega != 1
            # Find generator G
            G = None
            for x in range(1, p):
                rhs = (pow(x, 3, p) + 7) % p
                if pow(rhs, (p - 1) // 2, p) == 1:
                    y = pow(rhs, (p + 1) // 4, p) if p % 4 == 3 else next(
                        cand for cand in range(1, p) if (cand * cand) % p == rhs
                    )
                    G = (x, y)
                    assert ec_mul(order, G, p) is None
                    break
            # Find lambda mod order such that (omega*x, y) == [lam]*G
            phi_G = ((omega * G[0]) % p, G[1])
            lam = None
            cur = None
            for k in range(1, order):
                cur = ec_add(cur, G, p)
                if cur == phi_G:
                    lam = k
                    break
            assert lam is not None and pow(lam, 3, order) == 1 and lam != 1
            return p, order, G, omega, lam
    raise RuntimeError("No BLS-shaped curve found")


def main():
    t0 = time.perf_counter()
    p, r, G, omega, lam = find_bls_shaped_curve(min_p=4000)
    w2 = (omega * omega) % p

    # 1. Verify endomorphism identity on 50 random multiples
    rng = random.Random(20261218)
    for _ in range(50):
        k = rng.randrange(1, r)
        pt = ec_mul(k, G, p)
        assert ((omega * pt[0]) % p, pt[1]) == ec_mul((k * lam) % r, G, p)

    # 2. Precompute full group table once for fast exact birthday sampling
    pts = [None] * r
    cur = None
    for k in range(r):
        pts[k] = cur
        cur = ec_add(cur, G, p)

    def canon(pt, mode: int):
        if pt is None:
            return ("INF", 0)
        x, y = pt
        if mode == 1:
            return (x, y)
        if mode == 3:
            return (min(x, (omega * x) % p, (w2 * x) % p), y)
        if mode == 6:
            return (min(x, (omega * x) % p, (w2 * x) % p), min(y, p - y))
        raise ValueError(mode)

    # 3. Measure first-collision time (birthday samples until repeat) across 300 trials
    n_trials = 300
    stats = {}
    for mode in (1, 3, 6):
        steps = []
        valid_recoveries = 0
        for _ in range(n_trials):
            x_secret = rng.randrange(1, r)
            seen = {}
            for s in range(1, r):
                # Uniformly sample a*G + b*Q with known (a, b)
                a = rng.randrange(0, r)
                b = rng.randrange(0, r)
                idx = (a + b * x_secret) % r
                key = canon(pts[idx], mode)
                if key in seen:
                    a0, b0 = seen[key]
                    # Check if x_secret is recovered via one of the d orbit multipliers +-lam^j
                    found = False
                    for sgn in ((1,) if mode != 6 else (1, -1)):
                        for j in range(1 if mode == 1 else 3):
                            m = (sgn * pow(lam, j, r)) % r
                            denom = (b - m * b0) % r
                            if denom != 0:
                                cand = ((m * a0 - a) * pow(denom, -1, r)) % r
                                if cand == x_secret:
                                    found = True
                                    break
                        if found:
                            break
                    if found:
                        valid_recoveries += 1
                    steps.append(s)
                    break
                seen[key] = (a, b)
        mean_s = sum(steps) / len(steps)
        stats[mode] = {
            "mean_steps": round(mean_s, 3),
            "theory_sqrt_pi_r_2d": round(math.sqrt(math.pi * r / (2.0 * mode)), 3),
            "recovery_rate": f"{valid_recoveries}/{n_trials}",
        }

    r3 = stats[1]["mean_steps"] / stats[3]["mean_steps"]
    r6 = stats[1]["mean_steps"] / stats[6]["mean_steps"]
    elapsed = time.perf_counter() - t0
    print(f"=== Toy BLS-shaped Cube-Root Orbit Collision Benchmark ({elapsed:.3f}s) ===")
    print(f"  Curve: y^2 = x^3 + 7 mod {p}, prime order r = {r} (3 | r-1: {(r-1)%3==0})")
    print(f"  Endomorphism: omega={omega}, lambda={lam} (verified 50/50 exact)")
    for mode in (1, 3, 6):
        s = stats[mode]
        print(f"  d={mode}: mean_steps={s['mean_steps']:6.2f} (theory={s['theory_sqrt_pi_r_2d']:6.2f}) | recover={s['recovery_rate']}")
    print(f"  Measured speedup d=3: {r3:.3f}x (theory sqrt(3)={math.sqrt(3):.3f}x)")
    print(f"  Measured speedup d=6: {r6:.3f}x (theory sqrt(6)={math.sqrt(6):.3f}x)")
    print(json.dumps({"ok": True, "p": p, "r": r, "stats": stats, "speedup_d3": round(r3, 4), "speedup_d6": round(r6, 4)}, indent=2))


if __name__ == "__main__":
    main()
