"""Toy demonstration of a Pollard's-rho-style r-adding walk with Floyd
cycle detection on a small additive group Z_n, standing in for the
production curve purely to exercise the bookkeeping/recovery logic. This
does not establish production curve behavior, the random-mapping
heuristic's validity at cryptographic scale, memory bounds, or operation
costs. Reads a single JSON object from stdin matching the declared
input_schema ({"order": int}) and writes a JSON result to stdout.
"""
import json
import random
import sys


def run(order: int, k: int = 20, seed: int = 0) -> dict:
    rng = random.Random(seed)
    n = order
    x_secret = rng.randrange(0, n)

    # Public "points": P represented as 1, Q = x_secret (additive group).
    # Table entries R_j = a_j*1 + b_j*x_secret mod n, i.e. a_j + b_j*Q.
    table = [(rng.randrange(1, n), rng.randrange(1, n)) for _ in range(min(k, n))]
    k_eff = len(table)

    def step(state, c, d):
        j = state % k_eff
        aj, bj = table[j]
        return (state + aj + bj * x_secret) % n, (c + aj) % n, (d + bj) % n

    c0, d0 = rng.randrange(0, n), rng.randrange(0, n)
    state0 = (c0 + d0 * x_secret) % n

    slow = (state0, c0, d0)
    fast = (state0, c0, d0)

    found = False
    i = 0
    for i in range(1, 8 * n + 1):
        slow = step(*slow)
        fast = step(*step(*fast))
        if slow[0] == fast[0]:
            found = True
            break

    result = {
        "order": n,
        "x_secret": x_secret,
        "iterations": i,
        "collision_found": found,
    }
    if not found:
        result["recovered"] = None
        result["correct"] = False
        return result

    _, ci, di = slow
    _, cj, dj = fast
    db = (dj - di) % n
    da = (ci - cj) % n

    if db == 0 and da == 0:
        result["recovered"] = None
        result["correct"] = False
        result["degenerate_collision"] = True
        return result

    recovered = None
    for cand in range(n):
        if (cand * db) % n == da:
            recovered = cand
            break

    result["recovered"] = recovered
    result["correct"] = recovered == x_secret
    return result


def main() -> None:
    raw = sys.stdin.read()
    payload = json.loads(raw) if raw.strip() else {}
    order = int(payload.get("order", 101))
    print(json.dumps(run(order)))


if __name__ == "__main__":
    main()
