"""Toy check of the skip-on-full bucketed BSGS with a pairwise-independent index.

Scope: cyclic groups of small order. Checks the coverage rule, the skip-on-full
insertion (capacity 40), that every scalar whose required record survives is
recovered, the observed drop rate against the Markov bound 1/80, and the +-
sign recovery. Says nothing about production cost, BLS12-381 arithmetic or the
production pairwise bound.

Reads {"order": n} on stdin.
"""
import json
import math
import sys

COVER_NUM, COVER_DEN = 40, 100
CAP = 40


ID_BITS = 129
LOCAL_BITS = 33
RESERVED_BIT = 32          # bit 32 of the opcode/length word


def pack_id(H, opcode, length=0):
    """Header per the stated field map. word2 keeps opcode in [15:0], length in [31:16]."""
    w0 = (H >> 65) & ((1 << 64) - 1)                  # H[128:65]
    w1 = (((H >> 33) & ((1 << 32) - 1)) << 32) | (H & ((1 << 32) - 1))
    w2 = (length << 16) | (opcode & 0xFFFF)
    w2 = (w2 & ~(1 << RESERVED_BIT)) | (((H >> 32) & 1) << RESERVED_BIT)
    return w0, w1, w2


def unpack_id(w0, w1, w2):
    """Receiver: 33 local bits and the 96 routing bits, opcode/length untouched."""
    local = (w1 & ((1 << 32) - 1)) | (((w2 >> RESERVED_BIT) & 1) << 32)
    route = (w0 << 32) | (w1 >> 32)                   # H >> 33, 96 bits
    opcode, length = w2 & 0xFFFF, (w2 >> 16) & 0xFFFF
    return route, local, opcode, length


def roundtrip():
    """Every single-bit id, plus random ones, must survive pack/decode."""
    ids = [1 << i for i in range(ID_BITS)]
    ids += [0, (1 << ID_BITS) - 1, 0x123456789ABCDEF0123456789ABCDEF0 & ((1 << ID_BITS) - 1)]
    bad = []
    for H in ids:
        for opcode, length in ((0, 0), (7, 3), (0xFFFF, 0xFFFF)):
            w0, w1, w2 = pack_id(H, opcode, length)
            route, local, op, ln = unpack_id(w0, w1, w2)
            want_route, want_local = H >> LOCAL_BITS, H & ((1 << LOCAL_BITS) - 1)
            bit = (H >> 32) & 1
            if (route, local, op, ln) != (want_route, want_local, opcode, length):
                bad.append(H)
            if ((w2 >> RESERVED_BIT) & 1) != bit or (w2 & 0xFFFFFFFF) >> 16 != length:
                bad.append(H)
            if w0 != (H >> 65) or (w1 >> 32) != ((H >> 33) & 0xFFFFFFFF):
                bad.append(H)
    # ids 0 and 1 differ in word1[0]; ids 0 and 1<<32 differ in word2[32]
    a = pack_id(0, 1)
    b = pack_id(1, 1)
    c = pack_id(1 << 32, 1)
    return {
        "ids_checked": len(ids),
        "over_three_opcode_length_pairs": len(ids) * 3,
        "failures": len(bad),
        "id0_and_id1_differ": a != b,
        "id0_and_id1_differ_only_in_word1": a[0] == b[0] and a[2] == b[2],
        "id0_and_id1_shift32_differ_only_in_word2": a[0] == c[0] and a[1] == c[1],
    }


def coverage(n):
    return -(-COVER_NUM * n // COVER_DEN)


def xcoord(v, n):
    return min(v, (n - v) % n)


def make_hash(buckets, seed):
    """Affine hash mod a 61-bit modulus; random odd multiplier and offset."""
    mod = (1 << 61) - 1
    a = ((seed * 6364136223846793005 + 1442695040888963407) % mod) | 1
    b = (seed * 2654435761 + 1) % mod
    return lambda v: ((v * a + b) % mod) % buckets


def run(n):
    M = coverage(n)
    m = math.isqrt(M) + 1
    hsteps = -(-M // m)
    buckets = 2 * m
    seed = 12345
    hfun = make_hash(buckets, seed)

    # skip-on-full build, in increasing j
    table = [[] for _ in range(buckets)]
    dropped = 0
    for j in range(m):
        b = hfun(xcoord(j % n, n))
        bucket = table[b]
        if len(bucket) < CAP:
            bucket.append(j)
        else:
            dropped += 1
    loads = [len(b) for b in table]
    # Markov bounds the expectation over seeds, not a single draw: average.
    SEEDS = 24
    tot_drop = 0
    for s in range(SEEDS):
        hr = make_hash(buckets, seed + 7919 * (s + 1))
        t = [[] for _ in range(buckets)]
        for j in range(m):
            bb = hr(xcoord(j % n, n))
            if len(t[bb]) < CAP:
                t[bb].append(j)
            else:
                tot_drop += 1
    mean_drop_rate = tot_drop / (SEEDS * m)

    present = set()
    for bucket in table:
        for j in bucket:
            present.add(j)

    def lookup(key):
        return table[hfun(key)]

    def solve(x):
        for i in range(hsteps):
            for j in lookup(xcoord((x - i * m) % n, n)):
                for a in ((i * m + j) % n, (i * m - j) % n):
                    if a == x % n:
                        return a
        return None

    covered = [x for x in range(M)]
    grew = [x for x in covered if solve(x) == x]
    # every scalar whose required record survived must be recovered
    req = [x % m for x in covered]
    should = [x for x, j in zip(covered, req) if j in present]
    missed = [x for x in should if solve(x) != x]

    return {
        "order": n,
        "coverage_M": M,
        "coverage_fraction": M / n,
        "m": m,
        "steps": hsteps,
        "bucket_capacity": CAP,
        "buckets": buckets,
        "records_inserted": m,
        "records_dropped": dropped,
        "drop_rate": dropped / m,
        "mean_drop_rate_over_seeds": mean_drop_rate,
        "seeds": SEEDS,
        "markov_bound": 1.0 / (CAP * 2),
        "max_load": max(loads),
        "covered_total": len(covered),
        "covered_recovered": len(grew),
        "covered_with_record_surviving": len(should),
        "survivors_not_recovered": len(missed),
        "all_survivors_recovered": len(missed) == 0,
        "success_rate": len(grew) / n,
        "identity_recovered": solve(0) == 0,
    }


def main():
    n = json.load(sys.stdin)["order"]
    if not isinstance(n, int) or not 5 <= n <= 20000:
        raise SystemExit("order out of range")
    runs = [run(k) for k in (n, n + 2) if 5 <= k <= 20000]
    print(json.dumps({
        "header_roundtrip": roundtrip(),
        "scope": "small cyclic groups only; no production cost, load tail or "
                 "BLS12-381 claim",
        "rule": "M = ceil(0.40*n), m = isqrt(M)+1, capacity 40, skip on full, "
                "multiply-shift index",
        "runs": runs,
        "all_survivors_recovered": all(r["all_survivors_recovered"] for r in runs),
        "all_identities_recovered": all(r["identity_recovered"] for r in runs),
        "mean_drop_rate_under_bound": all(r["mean_drop_rate_over_seeds"] <= r["markov_bound"] for r in runs),
    }))


if __name__ == "__main__":
    main()
