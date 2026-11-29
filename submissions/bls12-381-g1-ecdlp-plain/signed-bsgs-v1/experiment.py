"""Toy specification check for the signed-window baby-step/giant-step
construction described in proof.md.

This exercises only a small additive cyclic group Z/nZ. It is a structural
sanity check of the tiling, uniqueness and sign-disambiguation argument; it
does not execute BLS12-381 arithmetic, does not allocate the production
table, measures no AArch64 instructions and is not authoritative for the
submitted score. It is evidence only at its actual, tiny scope.

The additive group Z/nZ has no curve negation, so the analogue of the
"x-coordinate class" used to key the production baby table is the pair
{v, -v mod n}; its representative is min(v, n - v). Infinity corresponds to
the residue 0, which is its own class.
"""
import json
import sys


def signed_bsgs_recover(n, target, m=None):
    """Recover `target` in Z/nZ using the signed-window construction.

    Returns (recovered, m, h, d, checked) where `checked` counts giant steps
    actually inspected before the first hit (bounded by h).
    """
    if m is None:
        # Smallest m with h=m giving full coverage h*(2m-1) >= n.
        m = 1
        while m * (2 * m - 1) < n:
            m += 1
    h = m
    d = 2 * m - 1

    # Baby table: key(v) -> (j, v) for j = 0..m-1, v = j mod n.
    table = {}
    for j in range(m):
        v = j % n
        key = min(v, (n - v) % n)
        # Keep the smallest j for a given class (mirrors "no duplicate keys
        # inside the table" for j in [1, m-1] when 2m-1 < n; for the toy
        # group with tiny n duplicates can legitimately occur and are
        # recorded, not an error).
        table.setdefault(key, (j, v))

    checked = 0
    recovered = None
    for i in range(h):
        gamma = (target + (m - 1) - i * d) % n
        checked += 1
        key = min(gamma, (n - gamma) % n)
        hit = table.get(key)
        if hit is None:
            continue
        j, v = hit
        for candidate in (i * d - (m - 1) + j, i * d - (m - 1) - j):
            a = candidate % n
            if (a % n) == (target % n):
                recovered = a
                break
        if recovered is not None:
            break
    return recovered, m, h, d, checked


def run(order: int):
    if not (2 <= order <= 10000):
        raise ValueError("order out of the declared toy range")
    results = []
    exhaustive_ok = True
    m_used = None
    h_used = None
    d_used = None
    for target in range(order):
        recovered, m, h, d, checked = signed_bsgs_recover(order, target)
        m_used, h_used, d_used = m, h, d
        ok = (recovered is not None) and (recovered % order == target % order)
        exhaustive_ok = exhaustive_ok and ok
        if not ok:
            results.append({"target": target, "recovered": recovered, "ok": ok})
    coverage = h_used * d_used
    return {
        "order": order,
        "m": m_used,
        "h": h_used,
        "d": d_used,
        "coverage": coverage,
        "coverage_covers_group": coverage >= order,
        "residues_checked": order,
        "failures": results,
        "all_recovered": exhaustive_ok,
        "scope": (
            "Toy additive-group check only. Does not validate production "
            "BLS12-381 cost, memory, or instruction counts."
        ),
    }


def main():
    raw = sys.stdin.read().strip()
    args = json.loads(raw) if raw else {}
    order = int(args.get("order", 101))
    print(json.dumps(run(order)))


if __name__ == "__main__":
    main()
