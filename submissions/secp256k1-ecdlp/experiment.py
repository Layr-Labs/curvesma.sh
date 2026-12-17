"""Toy six-automorphism rho check; not evidence of production costs or security."""
import json
import sys

n = json.load(sys.stdin)["order"]
if n != 31:
    raise ValueError("this finite check is specified for order 31")
lam = 5
assert (lam * lam + lam + 1) % n == 0
ACTION = (1, lam, lam * lam % n, n - 1, -lam % n, -(lam * lam) % n)


def canonical(a, b, point):
    choices = [((c * point) % n, (c * a) % n, (c * b) % n) for c in ACTION]
    return min(choices)


def pairs(seed):
    state = seed
    out = []
    for _ in range(16):
        state = (17 * state + 11) % n
        u = state
        state = (17 * state + 11) % n
        out.append((u, state))
    return out


def recover(secret, seed):
    table = pairs(seed)
    a, b = seed % n, (seed * 7 + 1) % n
    point, a, b = canonical(a, b, (a + b * secret) % n)
    seen = {}
    for _ in range(4 * n):
        if point in seen:
            old_a, old_b = seen[point]
            den = (b - old_b) % n
            if den:
                return (old_a - a) * pow(den, -1, n) % n
        else:
            seen[point] = (a, b)
        u, v = table[(point + seed) & 15]
        a = (a + u) % n
        b = (b + v) % n
        point, a, b = canonical(a, b, (a + b * secret) % n)
    return None

for secret in range(n):
    for seed in range(1, 65):
        if recover(secret, seed) == secret:
            break
    else:
        raise AssertionError("rho collision did not recover a toy secret")
print(json.dumps({"group": "integers modulo 31 under addition", "order": n,
                  "checked": n, "all_recovered": True,
                  "scope": "toy six-automorphism rho only; does not validate production probability, memory, or costs"}))
