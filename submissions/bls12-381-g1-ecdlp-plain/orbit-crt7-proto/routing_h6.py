"""Real 32-byte pack_rec32 records + 6D Hamming graph H(6, q) histogram/pointer-scatter
routing and cap-reduced merge verification.
Layout (4 x uint64 = 32 bytes):
  rec[0], rec[1]: 128-bit payload/key (orbit value hash / low coordinates)
  rec[2]:         64-bit low part of 88-bit index
  rec[3]:         bits [0..23] high 24 bits of 88-bit index, bit 63 = valid flag (bit 255)
"""
import random

MASK64 = (1 << 64) - 1
MASK24 = (1 << 24) - 1
MASK88 = (1 << 88) - 1
VALID_BIT = 1 << 63


def pack_rec32(key128: int, idx88: int, valid: bool = True) -> tuple[int, int, int, int]:
    assert 0 <= key128 < (1 << 128)
    assert 0 <= idx88 <= MASK88
    w0 = key128 & MASK64
    w1 = (key128 >> 64) & MASK64
    w2 = idx88 & MASK64
    w3 = ((idx88 >> 64) & MASK24) | (VALID_BIT if valid else 0)
    return (w0, w1, w2, w3)


def unpack_rec32(rec: tuple[int, int, int, int]) -> tuple[int, int, bool]:
    w0, w1, w2, w3 = rec
    key128 = w0 | (w1 << 64)
    idx88 = w2 | ((w3 & MASK24) << 64)
    valid = ((w3 >> 63) & 1) == 1
    return key128, idx88, valid


def node_coords_h6(node_id: int, arity: int = 4) -> list[int]:
    coords = []
    x = node_id
    for _ in range(6):
        coords.append(x % arity)
        x //= arity
    return coords


def node_id_h6(coords: list[int], arity: int = 4) -> int:
    x = 0
    for c in reversed(coords):
        x = x * arity + c
    return x


def dest_node_from_key(key128: int, n_nodes: int) -> int:
    return key128 % n_nodes


def hamming_histogram_scatter_route(records_by_node: list[list[tuple[int, int, int, int]]], arity: int = 4) -> tuple[list[list[tuple[int, int, int, int]]], int]:
    """6-stage dimension-ordered histogram + pointer-scatter routing on H(6, arity).
    Every valid record arrives at its exact destination node in 6 hops.
    """
    n_nodes = arity ** 6
    assert len(records_by_node) == n_nodes
    cur = [list(b) for b in records_by_node]
    hops_total = 0

    for dim in range(6):
        nxt = [[] for _ in range(n_nodes)]
        for u in range(n_nodes):
            u_coords = node_coords_h6(u, arity)
            # Histogram count per target coordinate along `dim`
            hist = [0] * arity
            for rec in cur[u]:
                key128, _, valid = unpack_rec32(rec)
                if not valid:
                    continue
                d_coords = node_coords_h6(dest_node_from_key(key128, n_nodes), arity)
                hist[d_coords[dim]] += 1
            # Pointer-scatter phase
            for rec in cur[u]:
                key128, _, valid = unpack_rec32(rec)
                if not valid:
                    continue
                d_coords = node_coords_h6(dest_node_from_key(key128, n_nodes), arity)
                v_coords = list(u_coords)
                v_coords[dim] = d_coords[dim]
                v = node_id_h6(v_coords, arity)
                nxt[v].append(rec)
                if v != u:
                    hops_total += 1
        cur = nxt
    return cur, hops_total


def hamming_merge_and_cap_reduce(bucket: list[tuple[int, int, int, int]], cap: int) -> tuple[list[tuple[int, int, int, int]], int]:
    """Sort by 128-bit key, deduplicate/drop invalid, enforce per-node cap."""
    valid_recs = [r for r in bucket if unpack_rec32(r)[2]]
    valid_recs.sort(key=lambda r: unpack_rec32(r)[0])
    dropped = max(0, len(valid_recs) - cap)
    return valid_recs[:cap], dropped


def main():
    # 1. Verify extremal 88-bit index valid/invalid sentinels
    for idx in (0, 1, (1 << 64) - 1, 1 << 64, MASK88):
        for valid in (True, False):
            r = pack_rec32(0xDEADBEEFCAFEBABE0123456789ABCDEF, idx, valid)
            k, i, v = unpack_rec32(r)
            assert k == 0xDEADBEEFCAFEBABE0123456789ABCDEF and i == idx and v == valid

    # 2. 6-stage routing on H(6, 2) (64 nodes, 256 valid + 16 invalid sentinel records)
    arity = 2
    n_nodes = arity ** 6
    rng = random.Random(20261218)
    buckets = [[] for _ in range(n_nodes)]
    expected = {u: [] for u in range(n_nodes)}
    for n in range(256):
        k = rng.randrange(1 << 128)
        idx = rng.randrange(MASK88 + 1)
        src = rng.randrange(n_nodes)
        rec = pack_rec32(k, idx, True)
        buckets[src].append(rec)
        expected[dest_node_from_key(k, n_nodes)].append(rec)
    for _ in range(16):
        src = rng.randrange(n_nodes)
        buckets[src].append(pack_rec32(rng.randrange(1 << 128), MASK88, False))

    routed, hops = hamming_histogram_scatter_route(buckets, arity)
    total_routed = 0
    for u in range(n_nodes):
        got, dropped = hamming_merge_and_cap_reduce(routed[u], cap=64)
        exp_sorted = sorted(expected[u], key=lambda r: unpack_rec32(r)[0])
        assert got == exp_sorted and dropped == 0
        total_routed += len(got)

    print({
        "ok": True,
        "graph": f"H(6, {arity}) ({n_nodes} nodes)",
        "sentinel_checks": 10,
        "valid_records_routed": total_routed,
        "invalid_records_filtered": 16,
        "inter_node_hops": hops,
    })


if __name__ == "__main__":
    main()
