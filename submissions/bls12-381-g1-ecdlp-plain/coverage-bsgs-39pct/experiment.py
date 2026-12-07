"""Exhaustive toy check of the 39%-coverage BSGS mechanism.

Scope: cyclic groups of small order. This validates the coverage counting
argument, the x-coordinate-only lookup with the +- ambiguity, the identity case
and the fixed-capacity bucket index. It says nothing about production cost,
production bucket occupancy, BLS12-381 arithmetic or the security of the curve.

Reads {"order": n} on stdin, writes one JSON object on stdout.
"""
import json
import math
import sys

COVER_NUM, COVER_DEN = 390001, 1000000


def coverage(n):
    return -(-COVER_NUM * n // COVER_DEN)


def xcoord(v, n):
    """Model of an x-coordinate: the point v and its negation -v share it."""
    return min(v, (n - v) % n)


def bucket_of(key, buckets, seed):
    return ((key * seed) ^ (key >> 7)) % buckets


def build_buckets(keys, capacity, buckets, seed):
    """Fixed-capacity bucketed index; returns None if any bucket overflows."""
    table = [None] * buckets
    for key, j in keys:
        h = bucket_of(key, buckets, seed)
        bucket = table[h]
        if bucket is None:
            bucket = table[h] = []
        if len(bucket) >= capacity:
            return None
        bucket.append((key, j))
    return table


def lookup(table, buckets, seed, key):
    bucket = table[bucket_of(key, buckets, seed)]
    if bucket is None:
        return []
    return [j for (k, j) in bucket if k == key]


def run(n):
    M = coverage(n)
    m = math.isqrt(M) + 1
    h = -(-M // m)

    # baby table keyed by x-coordinate; each record keeps its scalar index j
    baby = {}
    for j in range(m):
        baby.setdefault(xcoord(j % n, n), []).append(j)

    def solve(x):
        for i in range(h):
            gamma = (x - i * m) % n
            for j in baby.get(xcoord(gamma, n), ()):
                for a in ((i * m + j) % n, (i * m - j) % n):
                    if a == x % n:
                        return a
        return None

    covered = sum(1 for x in range(M) if solve(x) == x)
    above = sum(1 for x in range(M, n) if solve(x) == x)

    capacity, buckets = 4, 4 * m
    keys = [(xcoord(j % n, n), j) for j in range(m)]
    built, seed = None, 1
    while built is None and seed < 64:
        built = build_buckets(keys, capacity, buckets, seed)
        seed += 1
    index_ok = built is not None
    hits = 0
    if index_ok:
        for key, j in keys:
            if j in lookup(built, buckets, seed - 1, key):
                hits += 1

    return {
        "order": n,
        "coverage_M": M,
        "coverage_fraction": M / n,
        "m": m,
        "h": h,
        "m_times_h_ge_M": m * h >= M,
        "covered_scalars_recovered": covered,
        "covered_scalars_total": M,
        "all_covered_recovered": covered == M,
        "scalars_above_M_recovered": above,
        "identity_recovered": solve(0) == 0,
        "index_built": index_ok,
        "index_capacity": capacity,
        "index_buckets": buckets,
        "index_records_found": hits,
        "index_records_total": m,
    }


def main():
    n = json.load(sys.stdin)["order"]
    if not isinstance(n, int) or not 5 <= n <= 20000:
        raise SystemExit("order out of range")
    orders = [k for k in (n, n + 2, n + 6) if 5 <= k <= 20000]
    results = [run(k) for k in orders]
    print(json.dumps({
        "scope": "small cyclic groups only; no production cost, memory, "
                 "bucket-occupancy or BLS12-381 claim",
        "coverage_rule": "M = ceil(390001*n/1000000), m = isqrt(M)+1, h = ceil(M/m)",
        "runs": results,
        "all_covered_recovered": all(r["all_covered_recovered"] for r in results),
        "all_identities_recovered": all(r["identity_recovered"] for r in results),
        "all_indices_built": all(r["index_built"] for r in results),
        "all_index_records_found": all(
            r["index_records_found"] == r["index_records_total"] for r in results),
    }))


if __name__ == "__main__":
    main()
