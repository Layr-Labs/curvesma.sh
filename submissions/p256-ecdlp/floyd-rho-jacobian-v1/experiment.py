"""Toy demonstration of a Pollard's-rho-style r-adding walk with Floyd
cycle detection, recovering a discrete log in a small additive group
Z_n. This is a logic check only: it does not establish production
curve behavior, memory bounds, operation costs, or the random-mapping
heuristic's validity at cryptographic scale.
"""
import random


def run(order: int, k: int = 8, seed: int = 0) -> dict:
    rng = random.Random(seed)
    n = order
    x_secret = rng.randrange(0, n)

    # Public "points": P represented as 1, Q = x_secret (additive group).
    # Table entries R_j = a_j*1 + b_j*x_secret mod n, i.e. a_j + b_j*Q.
    table = [(rng.randrange(1, n), rng.randrange(1, n)) for _ in range(k)]

    def step(state, a, b):
        j = state % k
        aj, bj = table[j]
        return (state + aj + bj * x_secret) % n, (a + aj) % n, (b + bj) % n

    # Random start: state_0 = a0 + b0*Q
    a0, b0 = rng.randrange(0, n), rng.randrange(0, n)
    state0 = (a0 + b0 * x_secret) % n

    slow = (state0, a0, b0)
    fast = (state0, a0, b0)

    found = False
    for i in range(1, 4 * n + 1):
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

    _, ai, bi = slow
    _, aj, bj = fast
    db = (bj - bi) % n
    da = (ai - aj) % n

    if db == 0 and da == 0:
        # Trivial/degenerate collision: slow and fast carry identical
        # (a,b) bookkeeping, not just an equal state. This gives no
        # information about x_secret and must be reported as a failed
        # trial, not guessed at. At toy scale (tiny n, tiny k) this
        # happens when the walk falls into a short artificial cycle
        # before mixing; at cryptographic scale with k>=20 (Teske 2001)
        # such short degenerate cycles are vanishingly unlikely and are
        # not part of the disclosed success-probability heuristic.
        result["recovered"] = None
        result["correct"] = False
        result["degenerate_collision"] = True
        return result

    recovered = None
    # Search all d with d*db == da (mod n); works for any n, mirrors
    # "handle b_j == b_i with negligible probability" by trying every
    # residue when n is small (production-scale n is prime, so a single
    # modular inverse suffices whenever db != 0 mod n).
    for cand in range(n):
        if (cand * db) % n == da:
            recovered = cand
            break

    result["recovered"] = recovered
    result["correct"] = recovered == x_secret
    return result


if __name__ == "__main__":
    import json
    import sys

    order = int(sys.argv[1]) if len(sys.argv) > 1 else 101
    print(json.dumps(run(order), indent=2))
