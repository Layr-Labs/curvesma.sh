"""Exhaustive toy check of the 39%-coverage BSGS mechanism and of the index seed.

Scope: cyclic groups of small order. This validates the coverage counting
argument, the x-coordinate-only lookup with the +- ambiguity, the identity case,
the fixed-capacity index, and the seed behaviour of the two index designs
discussed in proof.md Section 6. It says nothing about production cost,
production bucket occupancy, BLS12-381 arithmetic or the security of the curve.

Reads {"order": n} on stdin, writes one JSON object on stdout.
"""
import json
import math
import sys

COVER_NUM, COVER_DEN = 390001, 1000000
M64 = (1 << 64) - 1


# --------------------------------------------------------------- SipHash-1-3
def _rotl(x, b):
    return ((x << b) | (x >> (64 - b))) & M64


def siphash13(data, k0, k1, c=1, d=3):
    v0 = (k0 ^ 0x736F6D6570736575) & M64
    v1 = (k1 ^ 0x646F72616E646F6D) & M64
    v2 = (k0 ^ 0x6C7967656E657261) & M64
    v3 = (k1 ^ 0x7465646279746573) & M64
    state = [v0, v1, v2, v3]

    def rnd():
        v0, v1, v2, v3 = state
        v0 = (v0 + v1) & M64
        v1 = _rotl(v1, 13) ^ v0
        v0 = _rotl(v0, 32)
        v2 = (v2 + v3) & M64
        v3 = _rotl(v3, 16) ^ v2
        v0 = (v0 + v3) & M64
        v3 = _rotl(v3, 21) ^ v0
        v2 = (v2 + v1) & M64
        v1 = _rotl(v1, 17) ^ v2
        v2 = _rotl(v2, 32)
        state[:] = [v0, v1, v2, v3]

    n = len(data)
    for i in range(0, n - n % 8, 8):
        mi = int.from_bytes(data[i:i + 8], "little")
        state[3] ^= mi
        for _ in range(c):
            rnd()
        state[0] ^= mi
    last = (n & 0xFF) << 56
    for i, byte in enumerate(data[n - n % 8:]):
        last |= byte << (8 * i)
    state[3] ^= last
    for _ in range(c):
        rnd()
    state[0] ^= last
    state[2] ^= 0xFF
    for _ in range(d):
        rnd()
    return state[0] ^ state[1] ^ state[2] ^ state[3]


# --------------------------------------------------------------- index designs
def bucket_fold(key, buckets, c1, c2):
    """The rejected design: multiplicative fold of two halves, then permute."""
    f1 = key        & M64
    f2 = (key >> 64) & M64
    return ((f1 * c1) & M64 ^ ((f2 * c2) & M64)) % buckets


def bucket_keyed(key, buckets, k0a, k1a, k0b, k1b):
    """The submitted design: 128-bit keyed index, two SipHash-1-3 calls."""
    raw = key.to_bytes(max(8, (key.bit_length() + 7) // 8), "little")
    lo = siphash13(raw, k0a, k1a)
    hi = siphash13(raw, k0b, k1b)
    return ((hi << 64) | lo) % buckets


def occupancies(keys, buckets, fn):
    counts = [0] * buckets
    for key in keys:
        counts[fn(key, buckets)] += 1
    return counts


# --------------------------------------------------------------- mechanism
def coverage(n):
    return -(-COVER_NUM * n // COVER_DEN)


def xcoord(v, n):
    return min(v, (n - v) % n)


def run(n):
    M = coverage(n)
    m = math.isqrt(M) + 1
    h = -(-M // m)

    # submitted index, keyed, capacity 4 with a power-of-two bucket count
    cap = 4
    buckets = 1 << max(1, (4 * m - 1).bit_length())
    k0a, k1a, k0b, k1b = 0x0706050403020100, 0x0F0E0D0C0B0A0908, \
                         0x1716151413121110, 0x1F1E1D1C1B1A1918
    fn = lambda key, b: bucket_keyed(key, b, k0a, k1a, k0b, k1b)
    table = [None] * buckets
    for j in range(m):
        hb = fn(xcoord(j % n, n), buckets)
        bucket = table[hb]
        if bucket is None:
            bucket = table[hb] = []
        if len(bucket) >= cap:
            return {"order": n, "index_built": False, "reason": "overflow"}
        bucket.append((xcoord(j % n, n), j))

    def lookup(key):
        bucket = table[fn(key, buckets)]
        if bucket is None:
            return []
        return [j for (k, j) in bucket if k == key]

    def solve(x):
        for i in range(h):
            for j in lookup(xcoord((x - i * m) % n, n)):
                for a in ((i * m + j) % n, (i * m - j) % n):
                    if a == x % n:
                        return a
        return None

    reach = min(n, m * h)                    # scalars the table actually covers
    recovered_reach = sum(1 for x in range(reach) if solve(x) == x)
    covered = sum(1 for x in range(M) if solve(x) == x)
    above = sum(1 for x in range(M, n) if solve(x) == x)
    keys = [xcoord(j % n, n) for j in range(m)]

    # seed behaviour: max bucket occupancy over seeds
    fb = buckets
    fold_max = [max(occupancies(keys, fb, lambda k, b, c=c: bucket_fold(k, b, c, 0x9E3779B97F4A7C15)))
                for c in (1, 3, 5, 7, 0x9E3779B97F4A7C15, 0xD1B54A32D192ED03)]
    keyed_max = [max(occupancies(keys, fb, lambda k, b, i=i: bucket_keyed(
        k, b, 0x0706050403020100 + i, 0x0F0E0D0C0B0A0908, 0x1716151413121110, 0x1F1E1D1C1B1A1918)))
        for i in range(6)]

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
        "failures_within_M": M - covered,
        "table_reach": reach,
        "table_reach_recovered": recovered_reach,
        "all_table_reach_recovered": recovered_reach == reach,
        "boundary_M_minus_1_recovered": solve(M - 1) == M - 1,
        "boundary_M_recovered": solve(M) == M,
        "scalars_above_M_recovered": above,
        "identity_recovered": solve(0) == 0,
        "index_built": True,
        "index_capacity": cap,
        "index_buckets": buckets,
        "fold_seed_max_occupancy": fold_max,
        "fold_seed_invariant": len(set(fold_max)) == 1,
        "keyed_seed_max_occupancy": keyed_max,
        "keyed_seed_varies": len(set(keyed_max)) > 1,
        "keyed_capacity_ok": max(keyed_max) <= cap,
    }


def main():
    n = json.load(sys.stdin)["order"]
    if not isinstance(n, int) or not 5 <= n <= 20000:
        raise SystemExit("order out of range")
    results = [run(k) for k in (n, n + 2) if 5 <= k <= 20000]
    print(json.dumps({
        "scope": "small cyclic groups only; no production cost, memory, "
                 "bucket-occupancy or BLS12-381 claim",
        "coverage_rule": "M = ceil(390001*n/1000000), m = isqrt(M)+1, h = ceil(M/m)",
        "hash": "SipHash-1-3 transcribed from the reference structure; this "
                "checks mechanism and seed behaviour, not PRF security",
        "runs": results,
        "all_covered_recovered": all(r["all_covered_recovered"] for r in results),
        "all_table_reach_recovered": all(r["all_table_reach_recovered"] for r in results),
        "all_boundaries_covered": all(
            r["boundary_M_minus_1_recovered"] for r in results),
        "all_identities_recovered": all(r["identity_recovered"] for r in results),
        "all_indices_built": all(r["index_built"] for r in results),
        "fold_seed_invariant_on_all": all(r["fold_seed_invariant"] for r in results),
        "keyed_seed_varies_on_all": all(r["keyed_seed_varies"] for r in results),
        "keyed_capacity_ok_on_all": all(r["keyed_capacity_ok"] for r in results),
    }))


if __name__ == "__main__":
    main()
