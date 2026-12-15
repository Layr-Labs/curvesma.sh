#!/usr/bin/env python3
"""Toy-scale check for the secp256k1 gated early-stop paired-leaf design.

Scope: verifies the paired-leaf x-coordinate formula, canonical-key
collision detection under the 6-fold automorphism (negation and
(x, y) -> (beta x, y)), secret recovery from a collision, and the score
arithmetic on a small j=0 curve y^2 = x^3 + 7 over F_p with prime group
order. It does not validate production heuristics, assembly counts, or
memory bounds.
"""
import json
import math
import random
import sys


def is_prime(n):
    if n < 2:
        return False
    i = 2
    while i * i <= n:
        if n % i == 0:
            return False
        i += 1 if i == 2 else 2
    return True


def find_toy_curve():
    for p in range(2000, 6000):
        if not is_prime(p) or p % 3 != 1:
            continue
        cnt = 1
        for x in range(p):
            rhs = (x * x * x + 7) % p
            leg = pow(rhs, (p - 1) // 2, p)
            cnt += 0 if leg == p - 1 else (1 if leg == 0 else 2)
        if is_prime(cnt) and cnt > 1000:
            return p, cnt
    raise RuntimeError("no toy curve found")


class Curve:
    def __init__(self, p):
        self.p = p

    def add(self, A, B):
        p = self.p
        if A is None:
            return B
        if B is None:
            return A
        x1, y1 = A
        x2, y2 = B
        if x1 == x2 and (y1 + y2) % p == 0:
            return None
        if A == B:
            lam = (3 * x1 * x1) * pow(2 * y1, -1, p) % p
        else:
            lam = (y2 - y1) * pow(x2 - x1, -1, p) % p
        x3 = (lam * lam - x1 - x2) % p
        y3 = (lam * (x1 - x3) - y1) % p
        return (x3, y3)

    def mul(self, k, A):
        R = None
        while k:
            if k & 1:
                R = self.add(R, A)
            A = self.add(A, A)
            k >>= 1
        return R

    def neg(self, A):
        return None if A is None else (A[0], (-A[1]) % self.p)


def main():
    data = json.load(sys.stdin)
    seed = int(data["seed"])
    rng = random.Random(seed)
    p, order = find_toy_curve()
    curve = Curve(p)

    # beta: cube root of unity mod p; lambda: cube root of unity mod order
    beta = next(g for g in range(2, p) if pow(g, 3, p) == 1 and g != 1)
    lam_r = next(g for g in range(2, order) if pow(g, 3, order) == 1 and g != 1)

    # generator: first point on curve (prime order => generator)
    P = None
    for x in range(p):
        rhs = (x * x * x + 7) % p
        y = pow(rhs, (p + 1) // 4, p) if p % 4 == 3 else None
        if y is not None and y * y % p == rhs:
            P = (x, y)
            break
    if P is None:
        for x in range(p):
            rhs = (x * x * x + 7) % p
            for y in range(p):
                if y * y % p == rhs:
                    P = (x, y)
                    break
            if P:
                break
    assert P is not None
    assert curve.mul(order, P) is None

    # automorphism phi(x, y) = (beta x, y) acts as [lam] on the group;
    # determine which cube root of unity lam is by direct check
    phi_P = (beta * P[0] % p, P[1])
    lam = None
    for cand in (lam_r, lam_r * lam_r % order):
        if curve.mul(cand, P) == phi_P:
            lam = cand
            break
    assert lam is not None, "automorphism is not scalar multiplication"

    secret = rng.randrange(1, order)
    Q = curve.mul(secret, P)

    def canon_key(x):
        return min(x, beta * x % p, beta * beta % p * x % p)

    # paired-leaf formula check
    formula_ok = True
    for _ in range(50):
        R = curve.mul(rng.randrange(1, order), P)
        T = curve.mul(rng.randrange(1, order), P)
        if R[0] == T[0]:
            continue
        d = (R[0] - T[0]) % p
        dinv = pow(d, -1, p)
        for sgn in (1, -1):
            lam_pm = (R[1] - sgn * T[1]) * dinv % p
            x_leaf = (lam_pm * lam_pm - R[0] - T[0]) % p
            direct = curve.add(R, T if sgn == 1 else curve.neg(T))
            if direct is None or direct[0] != x_leaf:
                formula_ok = False
    assert formula_ok

    # collision search: fixed random step set, random midpoints
    m = 16
    steps = []
    for _ in range(m):
        a_j = rng.randrange(order)
        b_j = rng.randrange(order)
        T = curve.add(curve.mul(a_j, P), curve.mul(b_j, Q))
        steps.append((T, a_j, b_j))

    seen = {}
    recovered = None
    leaves_seen = 0
    cap = 40 * int(math.sqrt(order)) + 100
    while recovered is None and leaves_seen < cap:
        a0 = rng.randrange(order)
        b0 = rng.randrange(order)
        R = curve.add(curve.mul(a0, P), curve.mul(b0, Q))
        block = [(R, a0, b0)]
        for T, a_j, b_j in steps:
            if T is None or R is None or R[0] == T[0]:
                continue
            d = (R[0] - T[0]) % p
            dinv = pow(d, -1, p)
            for sgn in (1, -1):
                lam_pm = (R[1] - sgn * T[1]) * dinv % p
                x_leaf = (lam_pm * lam_pm - R[0] - T[0]) % p
                block.append((x_leaf, (a0 + sgn * a_j) % order,
                              (b0 + sgn * b_j) % order))
        for item in block:
            if len(item[0]) == 2 if isinstance(item[0], tuple) else False:
                x_leaf = item[0][0]
            else:
                x_leaf = item[0]
            a_i, b_i = item[1], item[2]
            leaves_seen += 1
            key = canon_key(x_leaf)
            if key in seen:
                a_k, b_k = seen[key]
                # R_i = +/- phi^k(R_k): a_i + b_i x = s * lam^k (a_k + b_k x)
                for s in (1, -1):
                    for k in range(3):
                        f = s * pow(lam, k, order) % order
                        denom = (b_i - f * b_k) % order
                        if denom == 0:
                            continue
                        cand = (f * a_k - a_i) * pow(denom, -1, order) % order
                        if curve.mul(cand, P) == Q:
                            recovered = cand
                            break
                    if recovered is not None:
                        break
                if recovered is not None:
                    break
            else:
                seen[key] = (a_i, b_i)

    assert recovered == secret, "secret not recovered"

    # score arithmetic (production parameters, see proof.md)
    per_leaf = 155 + 103 + 90 + 35 + 76 + 12 + 5  # instructions, see proof.md
    assert per_leaf == 476
    sqrt_n_log2 = 126.7075
    s_cap = 1.0 - math.exp(-8.0)
    p_gate = 0.3902
    success = p_gate * s_cap
    expected_leaves_log2 = sqrt_n_log2 + math.log2(0.489069)
    score = expected_leaves_log2 + math.log2(per_leaf / 1000.0)
    assert score < 124.68, score

    print(json.dumps({
        "toy_curve": {"p": p, "order": order},
        "automorphism_scalar_checked": True,
        "paired_leaf_formula_checked": formula_ok,
        "collision_recovered_secret": recovered == secret,
        "leaves_seen_toy": leaves_seen,
        "per_leaf_instructions": per_leaf,
        "s_cap": s_cap,
        "p_gate": p_gate,
        "success_lower_bound_model": success,
        "expected_leaves_log2": expected_leaves_log2,
        "recomputed_score": score,
        "claimed_score": 124.68,
        "all_checks_pass": True,
        "scope": "toy curve + arithmetic recomputation only; does not validate production heuristics or assembly counts",
    }))


if __name__ == "__main__":
    main()
