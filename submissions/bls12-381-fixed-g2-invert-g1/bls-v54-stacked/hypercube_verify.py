"""Exact H(4, 4096) Subcube (2^30 x 2^18) BPC Routing, 3-Hop Outer Transpose, 2-Hop Inner BPC,
Universal Harvey Block-Twiddle Reuse, and S1-V54 Controlled-C4 Hybrid Schedule Verifier for bls-v54-stacked."""
from __future__ import annotations

import os
import random
import sys
from typing import Dict, List, Tuple

_HERE = os.path.dirname(os.path.abspath(__file__))
if _HERE not in sys.path:
    sys.path.insert(0, _HERE)

from ledger_prob import (
    CRT14_PRIME_SPECS,
    HEADLINE_N1_LOG2,
    HEADLINE_P_LOG2,
    V54_G1_60_BLOCK,
    V54_K44_BLOCK,
    V54_SCHEDULE_EDGES,
    V54_SHIFTED_BLOCKS,
    analyze_bipartite_schedule,
    verify_exact_rank2_mirror_orbit,
)


def _bitrev(x: int, bits: int) -> int:
    r = 0
    for _ in range(bits):
        r = (r << 1) | (x & 1)
        x >>= 1
    return r


def verify_hypercube_subcube_and_schedule(quick: bool = True) -> Dict:
    # 1) Production H(4, 4096) subcube coordinate partition (P_len = 2^50 -> k_loc = 50 - 18 = 32 >= 18!)
    outer_bits = HEADLINE_N1_LOG2  # 30
    inner_bits = 48 - outer_bits   # 18
    k_loc_in = HEADLINE_P_LOG2 - inner_bits  # 32
    assert outer_bits == 30 and inner_bits == 18 and k_loc_in == 32 and k_loc_in >= inner_bits

    rng = random.Random(544096)
    for _ in range(256):
        src = rng.getrandbits(48)
        m_a = rng.getrandbits(30)
        dst_tr = (m_a << 18) | (src & ((1 << 18) - 1))
        diffs_tr = sum(1 for c in range(4) if ((src >> (12 * c)) & 0xFFF) != ((dst_tr >> (12 * c)) & 0xFFF))
        assert diffs_tr <= 3, f"Outer transpose exceeded 3 hops: {diffs_tr}"
        b_new = rng.getrandbits(18)
        dst_in = (dst_tr & ~((1 << 18) - 1)) | b_new
        diffs_in = sum(1 for c in range(4) if ((dst_tr >> (12 * c)) & 0xFFF) != ((dst_in >> (12 * c)) & 0xFFF))
        assert diffs_in <= 2, f"Inner subcube BPC exceeded 2 hops: {diffs_in}"

    # 2) Full-network scaled H(4, 4) (256 nodes) 3-hop transpose + 2-hop inner BPC simulation
    n1_s, n2_s = 32, 256
    node_state: List[Dict[int, int]] = [{ma: (ma * 1000 + p) for ma in range(n1_s)} for p in range(256)]
    packets: List[List[Tuple[int, int, int]]] = [
        [((ma << 3) | (p & 7), p >> 3, val) for ma, val in node_state[p].items()]
        for p in range(256)
    ]
    for mask in (0xC0, 0x30, 0x08):
        nxt: List[List[Tuple[int, int, int]]] = [[] for _ in range(256)]
        for p in range(256):
            for (dst, tag, val) in packets[p]:
                hop_p = (p & ~mask) | (dst & mask)
                nxt[hop_p].append((dst, tag, val))
        packets = nxt
        loads = [len(b) for b in packets]
        assert min(loads) == max(loads) == n1_s
    for p in range(256):
        ma = p >> 3
        i2_lo = p & 7
        got_map = {tag: val for (dst, tag, val) in packets[p] if dst == p}
        assert len(got_map) == n1_s
        for i2_hi in range(32):
            assert got_map[i2_hi] == ma * 1000 + ((i2_hi << 3) | i2_lo)

    in_pkts: List[List[Tuple[int, int, int]]] = [
        [((p & ~7) | (i2_hi & 7), (i2_hi & ~7) | (p & 7), val) for (dst, i2_hi, val) in packets[p]]
        for p in range(256)
    ]
    for mask in (0x04, 0x03):
        nxt = [[] for _ in range(256)]
        for p in range(256):
            for (dst, new_loc, val) in in_pkts[p]:
                hop_p = (p & ~mask) | (dst & mask)
                nxt[hop_p].append((dst, new_loc, val))
        in_pkts = nxt
        assert all(len(b) == n1_s for b in in_pkts)
    for p in range(256):
        assert all(dst == p for (dst, _, _) in in_pkts[p])

    # 3) Verify S1-V54 Controlled-C4 Hybrid Schedule G1(60) + 4x K_{4,4} (disjointness, exact Rank-2 Mirror-Orbit, eviction!)
    r2_g1 = verify_exact_rank2_mirror_orbit(V54_G1_60_BLOCK)
    r2_k44 = verify_exact_rank2_mirror_orbit(V54_K44_BLOCK)
    assert r2_g1["n_edges"] == 60 and r2_g1["num_c4"] == 184 and r2_g1["d_indep"] == 1285
    assert r2_k44["n_edges"] == 16 and r2_k44["num_c4"] == 36 and r2_k44["d_indep"] == 36
    sched_all = analyze_bipartite_schedule(V54_SCHEDULE_EDGES)
    assert sched_all["n_tiles"] == 124 and sched_all["n_verts"] == 52
    assert sched_all["peak_live_during"] == 16
    # Verify fallback blocks are strictly vertex-disjoint
    seen_u, seen_v = set(), set()
    for sh in V54_SHIFTED_BLOCKS:
        bu = {u for u, _ in sh}
        bv = {v for _, v in sh}
        assert not (seen_u & bu) and not (seen_v & bv)
        seen_u |= bu
        seen_v |= bv

    # 4) Verify universal Harvey Pass-1 block-twiddle prefix reuse on q0 (prime 0 of S2-V54 CRT14)
    q0, g0 = CRT14_PRIME_SPECS[0][1], CRT14_PRIME_SPECS[0][2]
    w256 = pow(g0, (q0 - 1) // 256, q0)
    w4096 = pow(g0, (q0 - 1) // 4096, q0)
    assert pow(w4096, 16, q0) == w256
    tw_4096_l1 = [pow(w4096, 16 * k * _bitrev(b, 4), q0) for b in range(16) for k in (1, 2, 3)]
    tw_256_l1 = [pow(w256, k * _bitrev(b, 4), q0) for b in range(16) for k in (1, 2, 3)]
    assert tw_4096_l1 == tw_256_l1

    return {
        "subcube_30x18_hop_bounds_exact": True,
        "scaled_h4_4_3hop_transpose_zero_congestion": True,
        "scaled_h4_4_2hop_inner_bpc_zero_congestion": True,
        "s1_v54_hybrid_schedule_rank2_exact": True,
        "s1_v54_g1_d_indep": r2_g1["d_indep"],
        "s1_v54_g1_num_c4": r2_g1["num_c4"],
        "s1_v54_total_tiles": sched_all["n_tiles"],
        "s1_v54_peak_live_verts": sched_all["peak_live_during"],
        "universal_twiddle_prefix_reuse_exact": True,
    }


# Backwards-compatible alias
verify_hypercube_subcube_and_heawood = verify_hypercube_subcube_and_schedule


if __name__ == "__main__":
    import json
    print(json.dumps(verify_hypercube_subcube_and_schedule(), indent=2, sort_keys=True))
