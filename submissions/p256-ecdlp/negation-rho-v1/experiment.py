#!/usr/bin/env python3
"""Toy evidence only: negation-canonical rho recovery in a small cyclic
group and birthday collision formula. Not production evidence."""
import json, math, random, sys

def trial(q=10007, rng=None):
    x = rng.randrange(q)
    jumps = [(rng.randrange(q), rng.randrange(q)) for _ in range(32)]
    seen = {}
    steps = 0
    while steps < 100000:
        a, b = rng.randrange(q), rng.randrange(q)
        s = (a + b * x) % q
        if s > q // 2: s, a, b = q - s, (-a) % q, (-b) % q
        while True:
            if s in seen and seen[s] != (a, b):
                a1, b1 = seen[s]
                if (b - b1) % q:
                    rec = (a1 - a) * pow(b - b1, -1, q) % q
                    return rec == x, steps
                break
            seen[s] = (a, b)
            ja, jb = jumps[s % 32]
            a, b = (a + ja) % q, (b + jb) % q
            s = (a + b * x) % q
            if s > q // 2: s, a, b = q - s, (-a) % q, (-b) % q
            steps += 1
            if steps % 2000 == 0: break
    return False, steps

def main():
    trials = 40
    if len(sys.argv) > 1:
        try: trials = int(json.loads(sys.argv[1]).get("trials", 40))
        except Exception: pass
    rng = random.Random(1)
    ok = 0; tot = 0
    for _ in range(trials):
        good, steps = trial(rng=rng); ok += good; tot += steps
    print(json.dumps({"trials": trials, "recovered": ok,
                      "mean_steps": tot / trials,
                      "predicted_collision_p_at_T": 1 - math.exp(-2**-0.8)}))

if __name__ == "__main__":
    main()
