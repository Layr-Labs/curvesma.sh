"""Toy sanity check for the affine negation-class adding walk.

Standard library only. Runs inside the verifier's credential-free container.
This exercises the walk, class canonicalisation, distinguished-point collision
and scalar-recovery identity on a small cyclic group. It is NOT evidence of
production P-256 cost, success, or security.
"""
import hashlib
import json
import sys

SEED = b"p256-ecdlp/affine-batch-negclass-rho/toy-v1"
R_ADDERS = 16
WALKERS = 4
DP_EVERY = 8


def det(j: int, n: int, tag: bytes) -> int:
    h = hashlib.sha256(SEED + tag + j.to_bytes(4, "big")).digest()
    return 1 + int.from_bytes(h, "big") % (n - 1)


def solve_case(n: int, target: int, budget: int):
    adders_c = [det(j, n, b"c") for j in range(R_ADDERS)]
    adders_d = [det(j, n, b"d") for j in range(R_ADDERS)]
    table = {}
    steps = 0
    for w in range(WALKERS):
        A, B = det(w, n, b"a"), det(w, n, b"b")
        val = (A + B * target) % n
        for _ in range(budget // WALKERS + 1):
            steps += 1
            cls = min(val, n - val)
            if cls in table and table[cls] != (A, B):
                A2, B2 = table[cls]
                for num, den in ((A2 - A, B - B2), (-A - A2, B + B2)):
                    if den % n == 0:
                        continue
                    cand = (num * pow(den, -1, n)) % n
                    if cand == target % n:
                        return True, steps
            if cls % DP_EVERY == 0:
                table[cls] = (A, B)
            j = cls % R_ADDERS
            A = (A + adders_c[j]) % n
            B = (B + adders_d[j]) % n
            val = (val + adders_c[j] + adders_d[j] * target) % n
    return False, steps


def main():
    data = json.load(sys.stdin)
    n = int(data["order"])
    if not (5 <= n <= 2000):
        raise ValueError("order out of toy range")
    budget = 8 * int(n ** 0.5) + 64
    ok = 0
    max_steps = 0
    for target in range(n):
        found, steps = solve_case(n, target, budget)
        ok += int(found)
        max_steps = max(max_steps, steps)
    print(json.dumps({
        "group": "additive cyclic group Z/nZ (toy)",
        "order": n,
        "secrets_checked": n,
        "recovered_and_verified": ok,
        "max_steps_used": max_steps,
        "budget": budget,
        "scope": "toy cyclic group; does not validate P-256 cost or production success",
    }))


if __name__ == "__main__":
    main()
