"""Toy-scale evidence only: rho collision recovery algebra + birthday formula.

Simulates an r-adding style walk on a small additive cyclic group Z_n
(standing in for the elliptic-curve group), with distinguished points,
and checks that a distinguished-point collision recovers the planted
scalar. Also checks the collision-probability formula used in proof.md.
This does not establish production curve behaviour or operation costs.
"""
import json
import math
import random
import sys


def recover(n, x, rng, max_steps):
    # Step table: R_i = a_i + b_i * x (mod n), classes by low bits of point.
    classes = 32  # toy group needs a mixing hash; curve walk uses x bits
    table = [(rng.randrange(n), rng.randrange(n)) for _ in range(classes)]
    table = [(a, b, (a + b * x) % n) for a, b in table]
    seen = {}
    steps = 0
    while steps < max_steps:
        a, b = rng.randrange(n), rng.randrange(n)
        w = (a + b * x) % n
        for _ in range(320):  # trail cap, 20x mean DP spacing
            steps += 1
            if steps > max_steps:
                break
            if (w * 2654435761 >> 16) % 16 == 0:  # distinguished, density 1/16
                if w in seen:
                    a1, b1 = seen[w]
                    if (b - b1) % n != 0:
                        inv = pow((b1 - b) % n, -1, n)
                        return ((a - a1) * inv) % n, steps
                seen[w] = (a, b)
                break
            ai, bi, ri = table[(w * 2654435761 >> 24) % classes]
            w = (w + ri) % n
            a = (a + ai) % n
            b = (b + bi) % n
    return None, steps


def main():
    order = 10007  # prime, so modular inverses exist
    if len(sys.argv) > 1:
        try:
            order = int(json.loads(sys.argv[1]).get("order", order))
        except Exception:
            pass
    rng = random.Random(20261230)
    trials = 40
    ok = 0
    total_steps = 0
    for _ in range(trials):
        x = rng.randrange(order)
        got, steps = recover(order, x, rng, max_steps=200 * order)
        total_steps += steps
        if got == x:
            ok += 1
    # Birthday formula check at the proof's parameters.
    t_log2 = 128.10
    p = 1.0 - math.exp(-(2.0 ** (2 * t_log2 - 257)))
    result = {
        "order": order,
        "trials": trials,
        "recovered": ok,
        "mean_steps": total_steps / trials,
        "sqrt_order": math.sqrt(order),
        "proof_collision_probability": p,
        "checks_pass": ok == trials and p > 0.39,
    }
    print(json.dumps(result))
    return 0 if result["checks_pass"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
