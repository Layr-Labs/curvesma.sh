"""Toy demonstration of a multi-walk, distinguished-points Pollard's-rho
construction on a small additive group Z_n, standing in for the production
curve purely to exercise the table-walk / shared-table collision / linear
recovery bookkeeping. This does not establish production curve behavior,
the random-mapping heuristic's validity at cryptographic scale, batched
field-arithmetic instruction costs, or memory bounds. Reads a single JSON
object from stdin matching the declared input_schema ({"order": int}) and
writes a JSON object to stdout.
"""
import json
import random
import sys


def run(order: int, k: int = 20, num_walks: int = 32, dist_mod: int = 7, seed: int = 0) -> dict:
    rng = random.Random(seed)
    n = order
    x_secret = rng.randrange(0, n)

    table = [(rng.randrange(1, n), rng.randrange(1, n)) for _ in range(min(k, n))]
    k_eff = len(table)

    def step(state, c, d):
        j = state % k_eff  # Z_n has no analogue of the curve's point at
        # infinity, so every residue (including 0) is already in the
        # domain of `mod k_eff`; the production construction's explicit
        # infinity -> bucket-0 convention (proof.md section 1) is not
        # exercised by this toy, and is instead justified directly there.
        aj, bj = table[j]
        return (state + aj + bj * x_secret) % n, (c + aj) % n, (d + bj) % n

    dp_table: dict[int, tuple] = {}  # state -> (walk_id, c, d, step_count)
    result = {"order": n, "x_secret": x_secret}
    budget = 20 * n  # generous fixed step budget across all walks combined

    steps_used = 0
    found = False
    recovered = None
    degenerate = False

    for walk_id in range(num_walks):
        c0, d0 = rng.randrange(0, n), rng.randrange(0, n)
        state = (c0 + d0 * x_secret) % n
        c, d = c0, d0
        for _ in range(budget // num_walks + 1):
            state, c, d = step(state, c, d)
            steps_used += 1
            if state % dist_mod == 0:  # distinguishing condition
                if state in dp_table:
                    other_walk, oc, od, _ = dp_table[state]
                    if other_walk != walk_id or (oc, od) != (c, d):
                        db = (od - d) % n
                        da = (c - oc) % n
                        if db == 0 and da == 0:
                            degenerate = True
                        else:
                            for cand in range(n):
                                if (cand * db) % n == da:
                                    recovered = cand
                                    break
                        found = True
                        break
                else:
                    dp_table[state] = (walk_id, c, d, steps_used)
        if found:
            break

    result.update(
        {
            "walks_run": walk_id + 1 if found else num_walks,
            "steps_used": steps_used,
            "dp_table_size": len(dp_table),
            "collision_found": found,
            "degenerate_collision": degenerate,
            "recovered": recovered,
            "correct": (recovered == x_secret) if (found and not degenerate) else False,
        }
    )
    return result


def main() -> None:
    raw = sys.stdin.read()
    payload = json.loads(raw) if raw.strip() else {}
    order = int(payload.get("order", 101))
    print(json.dumps(run(order)))


if __name__ == "__main__":
    main()
