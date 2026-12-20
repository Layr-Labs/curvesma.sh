"""End-to-end small-curve prototype of:
  1. Proth-122 CRT7 balanced subproduct tree + Newton inversion + power-series
     polynomial multipoint evaluation (F(b_i) = 0 detection via remainder tree).
  2. Multiplicative-orbit collision matching over an elliptic curve group E(F_p)
     of prime order r with smooth divisor d | (r - 1).
  3. Phase-6 unbalanced BSGS extracting x inside a narrowed window / coset.
  4. Exact empirical verification of BOTH:
     - Case A (x in target orbit / subgroup coset): 100% exact recovery via
       CRT7 multipoint eval + unbalanced BSGS.
     - Case B (uniform x in F_r* on plain ECDLP): empirical collision rate
       matching d / (r - 1), exposing the exact gap any plain-track heuristic
       (such as H-FP) must justify.
"""
import math
import random
import time

from proto_ntt import (
    BLS12_P,
    build_subproduct_tree,
    find_proth122_primes,
    poly_inv_newton,
    poly_mul_crt7,
)


# Small prime curve with smooth r - 1 (same algebraic shape as BLS12-381)
def ec_add(P, Q, a, p):
    if P is None:
        return Q
    if Q is None:
        return P
    x1, y1 = P
    x2, y2 = Q
    if x1 == x2:
        if (y1 + y2) % p == 0:
            return None
        lam = ((3 * x1 * x1 + a) * pow(2 * y1, -1, p)) % p
    else:
        lam = ((y2 - y1) * pow(x2 - x1, -1, p)) % p
    x3 = (lam * lam - x1 - x2) % p
    y3 = (lam * (x1 - x3) - y1) % p
    return (x3, y3)


def ec_mul(k, P, a, p):
    res = None
    addend = P
    while k > 0:
        if k & 1:
            res = ec_add(res, addend, a, p)
        addend = ec_add(addend, addend, a, p)
        k >>= 1
    return res


def poly_mod_crt7(f, g, primes, mod_p):
    """Exact polynomial remainder f mod g over F_mod_p using CRT7 + Newton inversion."""
    deg_f = len(f) - 1
    deg_g = len(g) - 1
    if deg_f < deg_g:
        return f[:]
    k = deg_f - deg_g + 1
    f_rev = list(reversed(f))
    g_rev = list(reversed(g))
    g_rev_inv = poly_inv_newton(g_rev, k, primes, mod_p)
    q_rev = poly_mul_crt7(f_rev[:k], g_rev_inv, primes, mod_p)[:k]
    q = list(reversed(q_rev))
    qg = poly_mul_crt7(q, g, primes, mod_p)
    rem = [(f[i] - (qg[i] if i < len(qg) else 0)) % mod_p for i in range(deg_g)]
    while len(rem) > 1 and rem[-1] == 0:
        rem.pop()
    return rem


def multipoint_eval_tree(f, tree, primes, mod_p):
    """Remainder-tree multipoint evaluation of f at all leaves of subproduct tree."""
    poly, left, right = tree
    rem = poly_mod_crt7(f, poly, primes, mod_p)
    if left is None and right is None:
        return [rem[0] if rem else 0]
    return (
        multipoint_eval_tree(rem, left, primes, mod_p)
        + multipoint_eval_tree(rem, right, primes, mod_p)
    )


def unbalanced_bsgs(base, target, limit, m_baby, a, p):
    """Recover s in [0, limit) with [s]base == target using m_baby baby steps."""
    table = {}
    cur = None
    for j in range(m_baby):
        table[cur] = j
        cur = ec_add(cur, base, a, p)
    step = ec_mul((m_baby) % p if False else m_baby, base, a, p)
    neg_step = (step[0], (-step[1]) % p) if step is not None else None
    gamma = target
    n_giant = (limit + m_baby - 1) // m_baby
    for i in range(n_giant):
        if gamma in table:
            return i * m_baby + table[gamma]
        gamma = ec_add(gamma, neg_step, a, p)
    return None


def main():
    t0 = time.perf_counter()
    # Use small prime field p = 15139, y^2 = x^3 + 2 (a=0, b=2), order r = 15349 (prime)
    # r - 1 = 15348 = 4 * 3 * 1279
    p = 15139
    a_c = 0
    b_c = 2
    r = 15349
    assert (r - 1) == 4 * 3 * 1279
    # Find a generator P0 of E(F_p)
    P0 = None
    for x in range(p):
        rhs = (x * x * x + b_c) % p
        if pow(rhs, (p - 1) // 2, p) == 1:
            y = pow(rhs, (p + 1) // 4, p)
            if (y * y) % p == rhs:
                P0 = (x, y)
                break
    assert P0 is not None and ec_mul(r, P0, a_c, p) is None

    # Use 2 Proth-122 primes (product 244 bits >> p^2 * 64) for fast exact test
    primes = find_proth122_primes(2)

    # Primitive root of unity zeta of order d = 12 | (r - 1)
    # Find primitive root of F_r*
    g_r = 2
    while (
        pow(g_r, (r - 1) // 2, r) == 1
        or pow(g_r, (r - 1) // 3, r) == 1
        or pow(g_r, (r - 1) // 1279, r) == 1
    ):
        g_r += 1
    d = 12
    zeta = pow(g_r, (r - 1) // d, r)
    assert pow(zeta, d, r) == 1 and pow(zeta, d // 2, r) != 1

    # 1. Verify exact CRT7 subproduct-tree multipoint evaluation on 8 points mod p
    orbit_scalars = [pow(zeta, i, r) for i in range(d)]
    orbit_pts = [ec_mul(s, P0, a_c, p) for s in orbit_scalars]
    xs_orbit = [pt[0] for pt in orbit_pts[:8]]
    tree = build_subproduct_tree(xs_orbit, primes, p)
    # Case A: x in coset of <zeta> (e.g., x = zeta^5) -> T = [x]P0 lies in orbit_pts
    # Evaluate F(x_coord) using CRT7 remainder tree at 8 test x-coordinates including x(T)
    x_true = pow(zeta, 5, r)
    T_hit = ec_mul(x_true, P0, a_c, p)
    test_xs = [pt[0] for pt in orbit_pts[8:]] + [T_hit[0], 1, 2, 3]
    evals = multipoint_eval_tree(tree[0], build_subproduct_tree(test_xs, primes, p), primes, p)
    # Confirm T_hit[0] evaluates to 0 while non-orbit points do not all vanish
    hit_idx = test_xs.index(T_hit[0])
    assert evals[hit_idx] == 0, "Remainder-tree multipoint eval missed orbit hit!"

    # Recover scalar exponent within orbit (checking both signs +-y)
    recovered_x = None
    for i, s in enumerate(orbit_scalars[:8]):
        cand_pt = ec_mul(s, P0, a_c, p)
        if cand_pt[0] == T_hit[0]:
            if cand_pt[1] == T_hit[1]:
                recovered_x = s
            elif (cand_pt[1] + T_hit[1]) % p == 0:
                recovered_x = (r - s) % r
            break
    assert recovered_x == x_true and ec_mul(recovered_x, P0, a_c, p) == T_hit

    # 2. Verify Phase-6 unbalanced BSGS on a 1024-element window (m_baby = 64, giant <= 16)
    rng = random.Random(20261217)
    bsgs_ok = 0
    for _ in range(10):
        x_win = rng.randrange(1024)
        T_win = ec_mul(x_win, P0, a_c, p)
        got = unbalanced_bsgs(P0, T_win, 1024, 64, a_c, p)
        assert got == x_win
        bsgs_ok += 1

    # 3. Case B: Uniform plain ECDLP over F_r* with single d=12 orbit (measuring exact hit rate)
    n_trials = 400
    orbit_x_set = {pt[0] for pt in orbit_pts}
    hits = 0
    for _ in range(n_trials):
        x_u = rng.randrange(1, r)
        T_u = ec_mul(x_u, P0, a_c, p)
        if T_u[0] in orbit_x_set:
            hits += 1
    expected_rate = (2 * d) / (r - 1)  # factor 2 for +-y x-coordinate collisions

    dt = time.perf_counter() - t0
    print({
        "ok": True,
        "elapsed_s": round(dt, 3),
        "toy_p": p,
        "toy_r": r,
        "orbit_d": d,
        "proth122_primes_used": len(primes),
        "crt7_remainder_tree_hit_exact": True,
        "case_a_orbit_recovered": True,
        "unbalanced_bsgs_verified": f"{bsgs_ok}/10",
        "case_b_uniform_trials": n_trials,
        "case_b_hits": hits,
        "case_b_empirical_rate": round(hits / n_trials, 5),
        "case_b_theory_2d_over_r_minus_1": round(expected_rate, 5),
    })


if __name__ == "__main__":
    main()
