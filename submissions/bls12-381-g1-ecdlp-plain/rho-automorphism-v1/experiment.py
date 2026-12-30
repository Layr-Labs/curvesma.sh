#!/usr/bin/env python3
"""Toy evidence only: (1) BLS12-381 G1 endomorphism identity on P0;
(2) automorphism-key Pollard walk collision scaling in a small cyclic group.
Neither establishes production cost or success."""
import json, math, random, sys

P_FIELD = int("1a0111ea397fe69a4b1ba7b6434bacd764774b84f38512bf6730d2a0f6b0f6241eabfffeb153ffffb9feffffffffaaab", 16)
R_ORDER = int("73eda753299d7d483339d80809a1d80553bda402fffe5bfeffffffff00000001", 16)
BETA = int("1a0111ea397fe699ec02408663d4de85aa0d857d89759ad4897d29650fb85f9b409427eb4f49fffd8bfd00000000aaac", 16)
P0 = (int("17f1d3a73197d7942695638c4fa9ac0fc3688c4f9774b905a14e3a3f171bac586c55e83ff97a1aeffb3af00adb22c6bb", 16),
      int("08b3f481e3aaa0f1a09e30ed741d8ae4fcf5e095d5d00af600db18cb2c04b3edd03cc744a2888ae40caa232946c5e7e1", 16))
U = -0xd201000000010000
LAMBDA = (U * U - 1) % R_ORDER

def add(p, q):
    if p is None: return q
    if q is None: return p
    x1, y1 = p; x2, y2 = q
    if x1 == x2 and (y1 + y2) % P_FIELD == 0: return None
    if p == q: m = 3 * x1 * x1 * pow(2 * y1, -1, P_FIELD) % P_FIELD
    else: m = (y2 - y1) * pow(x2 - x1, -1, P_FIELD) % P_FIELD
    x3 = (m * m - x1 - x2) % P_FIELD
    return x3, (m * (x1 - x3) - y1) % P_FIELD

def mul(k, p):
    r = None
    while k:
        if k & 1: r = add(r, p)
        p = add(p, p); k >>= 1
    return r

def toy_walk(q=10009, trials=200, seed=1):
    # lambda of order 6 modulo q (q % 6 == 1); state s=a+b*x in Z_q,
    # negation-canonical walk, collision key = orbit {+-lambda^i s}.
    lam = next(pow(g, (q - 1) // 6, q) for g in range(2, 100)
               if pow(pow(g, (q - 1) // 6, q), 6, q) == 1 and pow(g, (q - 1) // 6, q) != 1
               and pow(pow(g, (q - 1) // 6, q), 3, q) != 1 and pow(pow(g, (q - 1) // 6, q), 2, q) != 1)
    rng = random.Random(seed)
    total = 0
    for _ in range(trials):
        x = rng.randrange(q)
        jumps = [(rng.randrange(q), rng.randrange(q)) for _ in range(64)]
        a, b = rng.randrange(q), rng.randrange(q)
        s = (a + b * x) % q
        if s > q // 2: s, a, b = q - s, (-a) % q, (-b) % q
        seen = {}
        steps = 0
        while True:
            key = min((pow(lam, i, q) * s) % q for i in range(3))
            key = min(key, q - key) if key else 0
            # full orbit key:
            key = min(min((pow(lam, i, q) * s) % q, q - (pow(lam, i, q) * s) % q) for i in range(3))
            if key in seen and seen[key] != (a, b):
                break
            if key in seen:  # exact/fruitless repeat: escape perturb, as in proof
                a = (a + 1 + steps) % q
                s = (a + b * x) % q
                if s > q // 2: s, a, b = q - s, (-a) % q, (-b) % q
                steps += 1
                continue
            seen[key] = (a, b)
            ja, jb = jumps[((s * 2654435761) >> 16) % 64]
            a, b = (a + ja) % q, (b + jb) % q
            s = (a + b * x) % q
            if s > q // 2: s, a, b = q - s, (-a) % q, (-b) % q
            steps += 1
            if steps > 20 * q: break
        total += steps
    return {"q": q, "trials": trials, "mean_steps": total / trials,
            "sqrt_q_over_6": math.sqrt(q / 6),
            "expected_birthday": math.sqrt(math.pi * q / 12)}

def main():
    inp = json.load(sys.stdin) if not sys.stdin.isatty() else {}
    trials = int(inp.get("trials", 200))
    phi_p0 = (BETA * P0[0] % P_FIELD, P0[1])
    print(json.dumps({
        "beta_cube_is_1": pow(BETA, 3, P_FIELD) == 1,
        "lambda_sq_plus_lambda_plus_1_mod_r": (LAMBDA * LAMBDA + LAMBDA + 1) % R_ORDER,
        "phi_P0_equals_lambda_P0": phi_p0 == mul(LAMBDA, P0),
        "toy_walk": toy_walk(trials=trials),
        "scope": "toy evidence only; no production cost/success claim",
    }, indent=2))

if __name__ == "__main__":
    main()
