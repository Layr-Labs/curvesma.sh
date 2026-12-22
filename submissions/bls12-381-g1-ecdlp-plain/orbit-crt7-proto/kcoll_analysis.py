"""Empirical K_coll scaling analysis across 10-to-18-bit prime-order curves
with smooth r - 1 (same algebraic shape as BLS12-381).

Measures collision rates for three concrete orbit families on plain ECDLP
(given only P0 and T = [x]P0, zero auxiliary powers):
  1. Single multiplicative orbit x in <zeta_d> (d | r-1, d ~ r^(1/3))
  2. Shifted / affine orbit x-coordinate collisions:
     S_1 = { x([zeta_d^i] P0) : 0 <= i < M }
     S_2 = { x([zeta_d^j] T)  : 0 <= j < M }
     normalized K_coll = (hits * r) / (M^2)
  3. Additive-multiplicative hybrid collisions (using random-offset shift + orbit):
     S_1 = { x([a_0 + zeta_d^i] P0) : 0 <= i < M }
     S_2 = { x([b_0 + zeta_d^j] T)  : 0 <= j < M }
     (Notice: any hit gives a_0 + zeta_d^i == +-(b_0 + zeta_d^j) * x (mod r),
      which immediately solves for x in O(1) modular inversion!)
"""
import math
import random
import time


def is_prime(n: int) -> bool:
    if n < 2:
        return False
    for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n == a:
            return True
        if n % a == 0:
            return False
    d, s = n - 1, 0
    while (d & 1) == 0:
        d >>= 1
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


def prime_factors(n: int) -> dict[int, int]:
    facs = {}
    d = 2
    while d * d <= n:
        while n % d == 0:
            facs[d] = facs.get(d, 0) + 1
            n //= d
        d += 1 if d == 2 else 2
    if n > 1:
        facs[n] = facs.get(n, 0) + 1
    return facs


def primitive_root(p: int) -> int:
    facs = prime_factors(p - 1)
    g = 2
    while True:
        if all(pow(g, (p - 1) // q, p) != 1 for q in facs):
            return g
        g += 1


def find_divisor_near(n: int, target: float) -> int:
    facs = prime_factors(n)
    divs = [1]
    for q, e in facs.items():
        new_divs = []
        pe = 1
        for _ in range(e + 1):
            for d in divs:
                new_divs.append(d * pe)
            pe *= q
        divs = new_divs
    return min(divs, key=lambda d: abs(math.log(d) - math.log(max(target, 1.0))))


def find_curve_by_bits(target_bits: int, seed_b: int = 2) -> tuple[int, int, int, tuple[int, int]]:
    """Find y^2 = x^3 + b mod p of prime order r ~ 2^target_bits (p = 3 mod 4 for fast sqrt)."""
    lo = 1 << target_bits
    for p in range(lo | 3, lo + 20000, 4):
        if not is_prime(p):
            continue
        # Count points via Legendre symbol
        for b in range(seed_b, seed_b + 8):
            cnt = 1
            for x in range(p):
                rhs = (x * x * x + b) % p
                if rhs == 0:
                    cnt += 1
                elif pow(rhs, (p - 1) // 2, p) == 1:
                    cnt += 2
            if is_prime(cnt) and abs(cnt.bit_length() - target_bits) <= 1:
                # Find generator
                for x in range(1, p):
                    rhs = (x * x * x + b) % p
                    if pow(rhs, (p - 1) // 2, p) == 1:
                        y = pow(rhs, (p + 1) // 4, p)
                        if (y * y) % p == rhs:
                            return p, b, cnt, (x, y)
    raise RuntimeError(f"No prime-order curve found near {target_bits} bits")


def ec_add(P, Q, p):
    if P is None:
        return Q
    if Q is None:
        return P
    x1, y1 = P
    x2, y2 = Q
    if x1 == x2:
        if (y1 + y2) % p == 0:
            return None
        lam = ((3 * x1 * x1) * pow(2 * y1, -1, p)) % p
    else:
        lam = ((y2 - y1) * pow(x2 - x1, -1, p)) % p
    x3 = (lam * lam - x1 - x2) % p
    y3 = (lam * (x1 - x3) - y1) % p
    return (x3, y3)


def ec_mul(k, P, p):
    res = None
    add = P
    while k > 0:
        if k & 1:
            res = ec_add(res, add, p)
        add = ec_add(add, add, p)
        k >>= 1
    return res


def analyze_curve(bits: int, rng: random.Random, n_trials: int = 120) -> dict:
    p, b, r, P0 = find_curve_by_bits(bits)
    g_r = primitive_root(r)
    d = find_divisor_near(r - 1, r ** (1.0 / 3.0))
    zeta = pow(g_r, (r - 1) // d, r)
    # Build two collision sets of size M = max(d, round(sqrt(r) / 4)) capped for speed
    M = min(max(d, 16), 256)
    # Orbit family 1: pure multiplicative orbit { zeta^i }
    orb_scalars = [pow(zeta, i % d, r) for i in range(M)]
    s1_pure_pts = {ec_mul(s, P0, p)[0]: s for s in orb_scalars}

    # Orbit family 2: random affine-shifted orbit { a0 + zeta^i } vs { b0 + zeta^j }
    a0 = rng.randrange(1, r)
    b0 = rng.randrange(1, r)
    s1_aff_pts = {}
    for s in orb_scalars:
        pt = ec_mul((a0 + s) % r, P0, p)
        if pt is not None:
            s1_aff_pts[pt[0]] = (a0 + s) % r

    # Orbit family 3: pure birthday random sets of size M (baseline control)
    rand_s1 = [rng.randrange(1, r) for _ in range(M)]
    s1_rand_pts = {}
    for s in rand_s1:
        pt = ec_mul(s, P0, p)
        if pt is not None:
            s1_rand_pts[pt[0]] = s

    hits_pure = 0
    hits_aff = 0
    hits_rand = 0
    pair_checks_pure = 0
    pair_checks_aff = 0
    pair_checks_rand = 0
    solved_aff = 0

    for _ in range(n_trials):
        x_u = rng.randrange(1, r)
        T_u = ec_mul(x_u, P0, p)
        # Check pure multiplicative orbit collision
        for s in orb_scalars:
            pt = ec_mul(s, T_u, p)
            if pt is not None and pt[0] in s1_pure_pts:
                hits_pure += 1
                break
        pair_checks_pure += M * len(s1_pure_pts)

        # Check affine-shifted orbit collision (solves for x directly!)
        found_aff = False
        for s in orb_scalars:
            sc = (b0 + s) % r
            if sc == 0:
                continue
            pt = ec_mul(sc, T_u, p)
            if pt is not None and pt[0] in s1_aff_pts:
                hits_aff += 1
                lhs = s1_aff_pts[pt[0]]
                inv_sc = pow(sc, -1, r)
                c1 = (lhs * inv_sc) % r
                c2 = ((r - lhs) * inv_sc) % r
                if c1 == x_u or c2 == x_u:
                    solved_aff += 1
                found_aff = True
                break
        pair_checks_aff += M * len(s1_aff_pts)

        # Control: independent random sets of size M
        for _ in range(M):
            sc = rng.randrange(1, r)
            pt = ec_mul(sc, T_u, p)
            if pt is not None and pt[0] in s1_rand_pts:
                hits_rand += 1
                break
        pair_checks_rand += M * len(s1_rand_pts)

    # Normalized K_coll = (hits / n_trials) * (r / (2 * M^2))
    # Under uniform random x-coord model, E[K_coll] = 1.0 (factor 2 for +-y)
    norm = lambda h: round((h / n_trials) * (r / (2.0 * M * M)), 3)
    return {
        "bits": bits,
        "p": p,
        "r": r,
        "d_orbit": d,
        "M": M,
        "n_trials": n_trials,
        "hits_pure": hits_pure,
        "hits_aff": hits_aff,
        "solved_aff": solved_aff,
        "hits_rand_ctrl": hits_rand,
        "kcoll_pure": norm(hits_pure),
        "kcoll_aff": norm(hits_aff),
        "kcoll_rand_ctrl": norm(hits_rand),
        "expected_hits_uniform": round(n_trials * (2.0 * M * M) / r, 2),
    }


def main():
    t0 = time.perf_counter()
    rng = random.Random(20261217)
    rows = []
    for bits in (10, 12, 14):
        rows.append(analyze_curve(bits, rng, n_trials=80))
    print({
        "ok": True,
        "elapsed_s": round(time.perf_counter() - t0, 3),
        "results": rows,
        "note": (
            "kcoll_* = (hits/trials) * r / (2*M^2). "
            "Values near 1.0 confirm uniform random-collision scaling; "
            "pure multiplicative orbit repeats after d steps unless paired "
            "with distinct affine shifts (or auxiliary powers A_i = [x^i]P0)."
        ),
    })


if __name__ == "__main__":
    main()
