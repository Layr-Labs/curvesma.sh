"""Exact H(4, 4096) Subcube (2^30 x 2^18) BPC Routing, 3-Hop Outer Transpose, 2-Hop Inner BPC,
Universal Harvey Block-Twiddle Reuse, S1-V55 V55-LEAF Root-Disjoint + Odd-Prime Independence, and
S4-V55b Exact 7-Edge Vertex-Disjoint Perfect Matching M_7 Schedule Verifier for bls-v55b-stacked."""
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
    HEAWOOD_21_BLOCK,
    HEAWOOD_21_MATCHING_M7,
    V54_G1_60_BLOCK,
    V55_PART_U_G1,
    V55_PART_V_G1,
    V55_SCHEDULE_EDGES,
    V55_SHIFTED_BLOCKS,
    analyze_bipartite_schedule,
    build_chain_assignment,
    verify_exact_rank2_mirror_orbit,
    verify_odd_prime_independence_mod_H,
    verify_root_disjoint_rank2_schedule,
    verify_vertex_disjoint_perfect_matching,
)


def _bitrev(x: int, bits: int) -> int:
    r = 0
    for _ in range(bits):
        r = (r << 1) | (x & 1)
        x >>= 1
    return r


def verify_hypercube_subcube_and_schedule(quick: bool = True) -> Dict:
    # 1) Production H(4, 4096) subcube coordinate partition (P_len = 2^50 -> k_loc = 32 >= 18)
    outer_bits = HEADLINE_N1_LOG2
    inner_bits = 48 - outer_bits
    k_loc_in = HEADLINE_P_LOG2 - inner_bits
    assert outer_bits == 30 and inner_bits == 18 and k_loc_in == 32 and k_loc_in >= inner_bits

    rng = random.Random(554096)
    for _ in range(256):
        src = rng.getrandbits(48)
        m_a = rng.getrandbits(30)
        dst_tr = (m_a << 18) | (src & ((1 << 18) - 1))
        diffs_tr = sum(1 for c in range(4) if ((src >> (12 * c)) & 0xFFF) != ((dst_tr >> (12 * c)) & 0xFFF))
        assert diffs_tr <= 3
        b_new = rng.getrandbits(18)
        dst_in = (dst_tr & ~((1 << 18) - 1)) | b_new
        diffs_in = sum(1 for c in range(4) if ((dst_tr >> (12 * c)) & 0xFFF) != ((dst_in >> (12 * c)) & 0xFFF))
        assert diffs_in <= 2

    # 2) Scaled H(4, 4) (256 nodes) 3-hop transpose + 2-hop inner BPC simulation
    n1_s = 32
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

    # 3) Verify S1-V55 (V55-LEAF) + S4-V55b (2x Heawood-21 Exact 7-Edge Vertex-Disjoint Perfect Matching M_7)
    odd_chk = verify_odd_prime_independence_mod_H()
    r2_g1 = verify_exact_rank2_mirror_orbit(V54_G1_60_BLOCK)
    m7_h21 = verify_vertex_disjoint_perfect_matching(HEAWOOD_21_BLOCK, HEAWOOD_21_MATCHING_M7)
    assert r2_g1["n_edges"] == 60 and r2_g1["num_c4"] == 184 and r2_g1["d_indep"] == 1285
    assert m7_h21["matching_size"] == 7 and m7_h21["all_endpoints_disjoint_and_mutual_indep_exact"]
    u_ch, v_ch, _, _ = build_chain_assignment(V55_SHIFTED_BLOCKS, V55_PART_U_G1, V55_PART_V_G1)
    rd_g1 = verify_root_disjoint_rank2_schedule(V55_SHIFTED_BLOCKS[0], u_ch, v_ch)
    assert rd_g1["strict_root_disjoint_verified"] and rd_g1["linear_algebraic_rank2_over_fr_exact"] and rd_g1["d_root_strict_total"] == 314
    sched_all = analyze_bipartite_schedule(V55_SCHEDULE_EDGES)
    assert sched_all["n_tiles"] == 102 and sched_all["n_verts"] == 48
    seen_u, seen_v = set(), set()
    for sh in V55_SHIFTED_BLOCKS:
        bu = {u for u, _ in sh}
        bv = {v for _, v in sh}
        assert not (seen_u & bu) and not (seen_v & bv)
        seen_u |= bu
        seen_v |= bv

    # 4) Verify universal Harvey Pass-1 block-twiddle prefix reuse on prime 0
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
        "s1_v55_leaf_odd_prime_indep_exact": odd_chk["zero_4ratio_collisions_mod_H"],
        "s1_v55_g1_d_root_strict": rd_g1["d_root_strict_total"],
        "s4_v55b_heawood21_matching_m7_exact": True,
        "s4_v55_total_tiles": sched_all["n_tiles"],
        "s4_v55_total_verts": sched_all["n_verts"],
        "s4_v55_peak_live_verts": sched_all["peak_live_during"],
        "universal_twiddle_prefix_reuse_exact": True,
    }


verify_hypercube_subcube_and_heawood = verify_hypercube_subcube_and_schedule


if __name__ == "__main__":
    import json
    print(json.dumps(verify_hypercube_subcube_and_schedule(), indent=2, sort_keys=True))
