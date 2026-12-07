"""
Toy Pollard rho with negation-map orbits on a small prime-order cyclic group.

Validates: (1) collisions on orbit classes are found, (2) the correct
discrete log is recovered from the collision relation, (3) empirical
success rate is consistent with the random mapping heuristic on N classes.

The negation map (orbit size 2, N = (order-1)/2 classes) is the simplest
automorphism exploited by the full six-class BLS12-381 construction. The
collision algebra and walk mechanics are identical; only the orbit count
differs. This is toy-scale evidence only; it does not establish production
curve behavior, AArch64 instruction costs, or large-scale success bounds.
"""

import json
import math
import random
import sys


def class_key(val: int, order: int) -> int:
    """Canonical orbit representative under negation: min(val, order - val)."""
    if val == 0:
        return 0
    return min(val, order - val)


def pollard_rho_negmap(order: int, target: int,
                       num_addends: int = 32,
                       step_budget_factor: float = 4.0) -> tuple[int, int]:
    """
    Solve target = x * 1 in Z/order*Z using Pollard rho with negation-map
    orbits. Walks on N = (order-1)/2 classes. Uses a shared hash table for
    collision detection (toy-scale only; production uses distinguished points).

    Returns (scalar, steps_used) or (-1, steps_used) on failure.
    """
    if target % order == 0:
        return (0, 0)

    N = (order - 1) // 2
    max_steps = int(step_budget_factor * math.sqrt(math.pi * N / 2)) + 100

    addends_val = []
    addends_a = []
    addends_b = []
    for _ in range(num_addends):
        ai = random.randrange(order)
        bi = random.randrange(order)
        val = (ai + bi * target) % order
        addends_val.append(val)
        addends_a.append(ai)
        addends_b.append(bi)

    seen: dict[int, tuple[int, int, int]] = {}

    a = random.randrange(order)
    b = random.randrange(order)
    w = (a + b * target) % order
    k = class_key(w, order)
    if k != w:
        a, b, w = (order - a) % order, (order - b) % order, k

    for step in range(1, max_steps + 1):
        idx = k % num_addends
        w = (w + addends_val[idx]) % order
        a = (a + addends_a[idx]) % order
        b = (b + addends_b[idx]) % order

        k = class_key(w, order)
        negated = (k != w)
        if negated:
            a, b, w = (order - a) % order, (order - b) % order, k

        if k in seen:
            w2, a2, b2 = seen[k]
            db = (b - b2) % order
            da = (a2 - a) % order
            if db != 0:
                cand = (da * pow(db, order - 2, order)) % order
                if cand == target:
                    return (cand, step)
            seen.pop(k)
            a = random.randrange(order)
            b = random.randrange(order)
            w = (a + b * target) % order
            k = class_key(w, order)
            if k != w:
                a, b, w = (order - a) % order, (order - b) % order, k
        else:
            seen[k] = (w, a, b)

    return (-1, max_steps)


def _is_prime(n: int) -> bool:
    if n < 2:
        return False
    if n < 4:
        return True
    if n % 2 == 0 or n % 3 == 0:
        return False
    i = 5
    while i * i <= n:
        if n % i == 0 or n % (i + 2) == 0:
            return False
        i += 6
    return True


def run_experiment(order: int, trials: int) -> dict:
    """Run multiple DLP instances and report statistics."""
    if not _is_prime(order):
        return {"error": f"{order} is not prime; need prime order for modular inverse"}
    if order < 7:
        return {"error": f"order {order} too small (need >= 7)"}

    N = (order - 1) // 2
    birthday = int(math.sqrt(math.pi * N / 2))

    successes = 0
    steps_list = []

    for _ in range(trials):
        target = random.randrange(1, order)
        result, steps = pollard_rho_negmap(order, target)
        if result == target:
            successes += 1
            steps_list.append(steps)

    rate = successes / trials
    avg = sum(steps_list) / len(steps_list) if steps_list else 0.0

    return {
        "order": order,
        "N_negation_classes": N,
        "birthday_bound": birthday,
        "step_budget_factor": 4.0,
        "trials": trials,
        "successes": successes,
        "success_rate": round(rate, 4),
        "avg_steps_on_success": round(avg, 1),
        "ratio_avg_to_birthday": round(avg / birthday, 3) if birthday > 0 else None,
        "note": (
            "Toy Pollard rho with negation-map orbits (size 2, N=(order-1)/2). "
            "The BLS12-381 construction uses six-class orbits (N=r/6); the "
            "collision algebra is identical. High success rate and avg steps "
            "near sqrt(pi*N/2) support heuristic H1."
        )
    }


def main():
    if len(sys.argv) > 1:
        inputs = json.loads(sys.argv[1])
    else:
        inputs = {"order": 1009, "trials": 200}

    result = run_experiment(inputs["order"], inputs["trials"])
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
