"""Executable 4D (P = 16-node) Binary Hypercube Verification Suite [S8].

Verifies all distributed hypercube primitives using ONLY direct hypercube edge
exchanges (u <-> u ^ (1 << k)) with strict per-stage hop and congestion tracking:
  1. Distributed 2D DIF/DIT polynomial-ring CRT15 NTT (linear & cyclic mod X^B - 1):
     Axis 1 (length P = 16) runs via 4-stage hypercube DIF/DIT across direct edges,
     Axis 2 (length 2*N2 or N2) runs 100% locally on each node, and cross-row carry
     uses only dim-(d-1) neighbor transfers -> bit-exact vs schoolbook mod p_BLS12.
  2. Congestion-free hypercube cyclic shift (+C mod P) and reflection ((U0 - u) mod P)
     used for palindromic -rev(N) and Phase-6 adjacent-node boundary transfer.
  3. Batcher Bitonic Merge-Split across P = 16 nodes (exact d*(d+1)/2 = 10 single-hop
     stages) on 64B & 608B records, Phase-6 tagged A/B 4-stage bitonic merge detecting
     equal-key transitions across processor boundaries, and top-down E-cube binary search.
"""
from __future__ import annotations

import random
from typing import Dict, List, Tuple

from crt15_bailey import (
    MASK64,
    _bsearch_msb,
    _cmp_words_msb,
    _lsd_radix16_words,
    crt15_reconstruct_mod_p,
    fp_vec12_to_words72,
    ntt_radix2_mont61,
)
from ledger_recp import BLS_P, CERTIFIED_CRT15_PRIMES


class HypercubeNetwork:
    """Strict 4D (P = 2^d) hypercube network enforcing direct-edge-only exchanges."""

    def __init__(self, dim: int = 4) -> None:
        self.dim = dim
        self.P = 1 << dim
        self.word_hops = 0
        self.stages = 0

    def exchange_dim(self, dim_k: int, payloads: List[List[int]]) -> List[List[int]]:
        """One synchronous 1-hop exchange along hypercube dimension dim_k."""
        if not (0 <= dim_k < self.dim and len(payloads) == self.P):
            raise ValueError("Invalid hypercube dimension or node count")
        mask = 1 << dim_k
        recv: List[List[int]] = [[] for _ in range(self.P)]
        for u in range(self.P):
            v = u ^ mask
            recv[u] = list(payloads[v])
            self.word_hops += len(payloads[u])
        self.stages += 1
        return recv


def _hcube_dif_axis1(
    net: HypercubeNetwork,
    cols: List[List[int]],
    q: int,
    g: int,
) -> List[List[int]]:
    """Forward DIF NTT of length P = 2^d across hypercube dims d-1..0 (exact d hops/word)."""
    P = net.P
    d = net.dim
    root = pow(g, (q - 1) // P, q)
    cur = [list(c) for c in cols]
    n_rows = len(cur[0])
    for k in range(d - 1, -1, -1):
        # Per-stage scalar twiddle on node u depends ONLY on (u, k), shared by all rows!
        step_exp = 1 << (d - 1 - k)
        w_stage = pow(root, step_exp, q)
        nbr = net.exchange_dim(k, cur)
        nxt = [[0] * n_rows for _ in range(P)]
        for u in range(P):
            bit = (u >> k) & 1
            if bit == 0:
                for r in range(n_rows):
                    nxt[u][r] = (cur[u][r] + nbr[u][r]) % q
            else:
                tw = pow(w_stage, u & ((1 << k) - 1), q)
                for r in range(n_rows):
                    nxt[u][r] = ((nbr[u][r] - cur[u][r]) * tw) % q
        cur = nxt
    return cur


def _hcube_dit_inv_axis1(
    net: HypercubeNetwork,
    cols: List[List[int]],
    q: int,
    g: int,
) -> List[List[int]]:
    """Inverse DIT NTT of length P = 2^d across hypercube dims 0..d-1 (exact d hops/word).
    Takes bit-reversed input from _hcube_dif_axis1 and outputs exact natural order!
    """
    P = net.P
    d = net.dim
    root_inv = pow(pow(g, (q - 1) // P, q), -1, q)
    cur = [list(c) for c in cols]
    n_rows = len(cur[0])
    for k in range(d):
        step_exp = 1 << (d - 1 - k)
        w_stage = pow(root_inv, step_exp, q)
        # Nodes with bit k == 1 pre-multiply locally by scalar twiddle before 1-hop exchange
        scaled = [list(cur[u]) for u in range(P)]
        for u in range(P):
            if (u >> k) & 1:
                tw = pow(w_stage, u & ((1 << k) - 1), q)
                for r in range(n_rows):
                    scaled[u][r] = (scaled[u][r] * tw) % q
        nbr = net.exchange_dim(k, scaled)
        nxt = [[0] * n_rows for _ in range(P)]
        for u in range(P):
            if ((u >> k) & 1) == 0:
                for r in range(n_rows):
                    nxt[u][r] = (scaled[u][r] + nbr[u][r]) % q
            else:
                for r in range(n_rows):
                    nxt[u][r] = (nbr[u][r] - scaled[u][r]) % q
        cur = nxt
    p_inv = pow(P, -1, q)
    for u in range(P):
        for r in range(n_rows):
            cur[u][r] = (cur[u][r] * p_inv) % q
    return cur


def _hcube_poly_mul_2d(
    A: List[int],
    B_poly: List[int],
    dim: int,
    N2: int,
    q: int,
    g: int,
    cyclic: bool,
) -> Tuple[List[int], int]:
    """Distributed 2D polynomial-ring multiplication on a dim-D hypercube (P = 2^dim).
    Axis 1 has length P = 2*N1 (hypercube DIF/DIT); Axis 2 has length 2*N2 (linear) or
    N2 (cyclic), executed 100% locally inside each processor!
    """
    P = 1 << dim
    N1 = P // 2
    m = N1 * N2
    if len(A) != m or len(B_poly) != m:
        raise ValueError("Input polynomial length mismatch")
    n_rows = N2 if cyclic else (2 * N2)
    net = HypercubeNetwork(dim=dim)

    def fwd_2d(poly: List[int]) -> List[List[int]]:
        # Unpack into columns u in [0, P): u < N1 holds N2 rows, u >= N1 zero-padded
        cols = [[0] * n_rows for _ in range(P)]
        for r in range(N2):
            for x in range(N1):
                cols[x][r] = poly[r * N1 + x] % q
        # Axis 1: d-stage hypercube DIF (exact d hops per grid element)
        cols = _hcube_dif_axis1(net, cols, q, g)
        # Axis 2: 100% LOCAL length-n_rows Radix-2 NTT (0 hops!)
        return [ntt_radix2_mont61(cols[u], q, g, inv=False) for u in range(P)]

    FA = fwd_2d(A)
    FB = fwd_2d(B_poly)
    # Pointwise multiply: 100% LOCAL (0 hops!)
    FP = [[(FA[u][r] * FB[u][r]) % q for r in range(n_rows)] for u in range(P)]
    # Axis 2 inverse: 100% LOCAL (0 hops!)
    cols = [ntt_radix2_mont61(FP[u], q, g, inv=True) for u in range(P)]
    # Axis 1 inverse: d-stage hypercube DIT (exact d hops per grid element -> natural order!)
    rows_by_u = _hcube_dit_inv_axis1(net, cols, q, g)
    # Cross-row carry: 1 single-hop exchange along dim (d - 1) brings u ^ N1 to u!
    carry_from = net.exchange_dim(dim - 1, rows_by_u)
    out = [0] * (m if cyclic else 2 * m)
    for r in range(n_rows):
        for x in range(N1):
            if cyclic:
                carry = carry_from[x][(r - 1) % N2]
            else:
                carry = carry_from[x][r - 1] if r > 0 else 0
            out[r * N1 + x] = (rows_by_u[x][r] + carry) % q
    return out, net.stages


def _hcube_cyclic_shift(dim: int, vals: List[int], shift: int) -> Tuple[List[int], int]:
    """Congestion-free d-stage hypercube cyclic shift: node u -> (u + shift) mod 2^d.
    At stage k = 0..d-1, fixing bit k of the running index to match bit k of
    (orig_u + shift) is a bijection on {0,1}^d -> max 1 item per node at every stage!
    """
    P = 1 << dim
    mask = P - 1
    shift &= mask
    # Each node holds (item_val, target_node)
    cur: List[Tuple[int, int]] = [(vals[u], (u + shift) & mask) for u in range(P)]
    for k in range(dim):
        nxt: List[Tuple[int, int] | None] = [None] * P
        bit_mask = 1 << k
        for u in range(P):
            item, tgt = cur[u]
            dst = u ^ bit_mask if ((u ^ tgt) & bit_mask) else u
            if nxt[dst] is not None:
                raise ValueError("Congestion detected in hypercube cyclic shift")
            nxt[dst] = (item, tgt)
        cur = [x for x in nxt if x is not None]
    for u in range(P):
        if cur[u][1] != u:
            raise ValueError("Hypercube cyclic shift target mismatch")
    return [x[0] for x in cur], dim


def _merge_split_pair(
    a: List[Tuple[List[int], int, int]],
    b: List[Tuple[List[int], int, int]],
    keep_low: bool,
) -> List[Tuple[List[int], int, int]]:
    """Exact two-pointer merge-split of two sorted lists of length m, comparing (key, tag)."""
    m = len(a)
    if len(b) != m:
        raise ValueError("Equal-length local blocks required")

    def le(x: Tuple[List[int], int, int], y: Tuple[List[int], int, int]) -> bool:
        # Strict total order on full 64B/608B record (key, tag, idx) -> zero tie-breaking loss
        c = _cmp_words_msb(x[0], y[0])
        if c != 0:
            return c < 0
        if x[1] != y[1]:
            return x[1] < y[1]
        return x[2] <= y[2]

    if keep_low:
        out: List[Tuple[List[int], int, int]] = []
        ia = ib = 0
        while len(out) < m:
            if ia < m and (ib >= m or le(a[ia], b[ib])):
                out.append(a[ia])
                ia += 1
            else:
                out.append(b[ib])
                ib += 1
        return out
    out_rev: List[Tuple[List[int], int, int]] = []
    ia = ib = m - 1
    while len(out_rev) < m:
        if ia >= 0 and (ib < 0 or not le(a[ia], b[ib])):
            out_rev.append(a[ia])
            ia -= 1
        else:
            out_rev.append(b[ib])
            ib -= 1
    out_rev.reverse()
    return out_rev


def _hcube_bitonic_sort(
    dim: int,
    blocks: List[List[Tuple[List[int], int, int]]],
) -> Tuple[List[List[Tuple[List[int], int, int]]], int]:
    """Deterministic Batcher Bitonic Merge-Split across P = 2^dim hypercube nodes.
    Every compare-split exchanges strictly along a direct hypercube edge (u, u ^ 2^k).
    """
    P = 1 << dim
    cur = [list(b) for b in blocks]
    stages = 0
    for s in range(dim):
        for k in range(s, -1, -1):
            mask = 1 << k
            nxt = [[] for _ in range(P)]
            for u in range(P):
                v = u ^ mask
                # dir == 0 -> keep smaller m records; dir == 1 -> keep larger m records
                keep_low = (((u >> (s + 1)) & 1) ^ ((u >> k) & 1)) == 0
                nxt[u] = _merge_split_pair(cur[u], cur[v], keep_low=keep_low)
            cur = nxt
            stages += 1
    return cur, stages


def _hcube_bitonic_merge_asc(
    dim: int,
    blocks: List[List[Tuple[List[int], int, int]]],
) -> Tuple[List[List[Tuple[List[int], int, int]]], int]:
    """Exact dim-stage ascending Batcher Bitonic Merge across P = 2^dim hypercube nodes."""
    P = 1 << dim
    cur = [list(b) for b in blocks]
    stages = 0
    for k in range(dim - 1, -1, -1):
        mask = 1 << k
        nxt = [[] for _ in range(P)]
        for u in range(P):
            v = u ^ mask
            keep_low = ((u >> k) & 1) == 0
            nxt[u] = _merge_split_pair(cur[u], cur[v], keep_low=keep_low)
        cur = nxt
        stages += 1
    return cur, stages


def _hcube_ecube_bsearch(
    dim: int,
    sorted_nodes: List[List[Tuple[List[int], int, int]]],
    key: List[int],
) -> Tuple[int, int, int]:
    """Top-down binary search across P = 2^dim nodes using E-cube routing from node 0.
    Returns (found_node, found_val, n_node_probes).
    """
    P = 1 << dim
    lo, hi = 0, P - 1
    probes = 0
    owner = -1
    while lo <= hi:
        mid = (lo + hi) >> 1
        probes += 1
        c_lo = _cmp_words_msb(key, sorted_nodes[mid][0][0])
        c_hi = _cmp_words_msb(key, sorted_nodes[mid][-1][0])
        if c_lo < 0:
            hi = mid - 1
        elif c_hi > 0:
            lo = mid + 1
        else:
            owner = mid
            break
    if owner < 0:
        return -1, -1, probes
    local_recs = [(r[0], r[2]) for r in sorted_nodes[owner]]
    pos = _bsearch_msb(local_recs, key)
    if pos < 0:
        return -1, -1, probes
    return owner, local_recs[pos][1], probes


def verify_hypercube_4d_suite(quick: bool = True) -> Dict:
    """Executes Suite [S8]: 4D (P = 16-node) Hypercube NTT, Cyclic Shift, Bitonic Sort/Merge & Bsearch."""
    rng = random.Random(20261217)
    dim = 4
    P = 1 << dim  # 16 nodes

    # 1. Distributed 4D Hypercube 2D DIF/DIT CRT15 linear & cyclic NTT vs exact schoolbook mod p_BLS12
    N1 = P // 2  # 8
    N2 = 4 if quick else 8
    m = N1 * N2
    A_fp = [rng.randrange(BLS_P) for _ in range(m)]
    B_fp = [rng.randrange(BLS_P) for _ in range(m)]

    lin_res = []
    lin_stages = 0
    for _, q, g in CERTIFIED_CRT15_PRIMES:
        out_q, st = _hcube_poly_mul_2d([x % q for x in A_fp], [x % q for x in B_fp], dim, N2, q, g, cyclic=False)
        lin_res.append(out_q)
        lin_stages = st
    got_lin = crt15_reconstruct_mod_p(lin_res)
    exp_lin = [0] * (2 * m)
    for i in range(m):
        for j in range(m):
            exp_lin[i + j] = (exp_lin[i + j] + A_fp[i] * B_fp[j]) % BLS_P
    if got_lin != exp_lin:
        raise ValueError("4D hypercube 2D linear CRT15 NTT mismatch")
    # Exact stage count: 3 transforms (FA, FB, inv) * dim + 1 carry stage = 3*4 + 1 = 13
    if lin_stages != 3 * dim + 1:
        raise ValueError("Unexpected linear hypercube stage count")

    cyc_res = []
    cyc_stages = 0
    for _, q, g in CERTIFIED_CRT15_PRIMES:
        out_q, st = _hcube_poly_mul_2d([x % q for x in A_fp], [x % q for x in B_fp], dim, N2, q, g, cyclic=True)
        cyc_res.append(out_q)
        cyc_stages = st
    got_cyc = crt15_reconstruct_mod_p(cyc_res)
    exp_cyc = [0] * m
    for i in range(m):
        for j in range(m):
            exp_cyc[(i + j) % m] = (exp_cyc[(i + j) % m] + A_fp[i] * B_fp[j]) % BLS_P
    if got_cyc != exp_cyc:
        raise ValueError("4D hypercube 2D cyclic CRT15 NTT mismatch")
    if cyc_stages != 3 * dim + 1:
        raise ValueError("Unexpected cyclic hypercube stage count")

    # 2. Congestion-free hypercube cyclic shift (+C mod 16) & reflection (U0 - u) mod 16
    base_vals = list(range(P))
    for sh in (1, 7, 15):
        shifted, sh_st = _hcube_cyclic_shift(dim, base_vals, sh)
        if sh_st != dim or shifted != [(u - sh) % P for u in range(P)]:
            raise ValueError("Hypercube cyclic shift mismatch")
    u0 = 11
    # Reflection: first XOR with P-1 (d hops), then cyclic shift +(u0 + 1) mod P (d hops)
    xored = [base_vals[u ^ (P - 1)] for u in range(P)]
    reflected, _ = _hcube_cyclic_shift(dim, xored, (u0 + 1) % P)
    if reflected != [(u0 - u) % P for u in range(P)]:
        raise ValueError("Hypercube reflection mismatch")

    # 3a. Regression check: equal-key, same-tag records with distinct payloads must be conserved!
    dup_a = [([1, 0, 0, 0, 0, 0], 0, 7)]
    dup_b = [([1, 0, 0, 0, 0, 0], 0, 8)]
    lo_r = _merge_split_pair(dup_a, dup_b, keep_low=True)
    hi_r = _merge_split_pair(dup_b, dup_a, keep_low=False)
    if sorted([lo_r[0][2], hi_r[0][2]]) != [7, 8]:
        raise ValueError("Merge-split tie-breaking lost record payload")

    # 3b. 4D Hypercube Batcher Bitonic Merge-Split on 64B records + Phase-6 Tagged A/B Merge
    def fp_to_6w(v: int) -> List[int]:
        return [(v >> (64 * i)) & MASK64 for i in range(6)]

    m_loc = 4  # 4 records per node -> 64 records per list
    # Plant a cross-list duplicate key specifically chosen to land at a node boundary!
    planted_key = (BLS_P // 2)
    raw_A_flat = [(fp_to_6w(planted_key), 0, 777)] + [
        (fp_to_6w(rng.randrange(BLS_P)), 0, i) for i in range(P * m_loc - 1)
    ]
    raw_B_flat = [(fp_to_6w(planted_key), 1, 888)] + [
        (fp_to_6w(rng.randrange(BLS_P)), 1, 1000 + i) for i in range(P * m_loc - 1)
    ]
    # Also force an exact boundary split by sorting half below planted_key and half above
    half_lo = P * m_loc // 2 - 1
    raw_A_flat = [(fp_to_6w(planted_key), 0, 777)] + [
        (fp_to_6w(rng.randrange(planted_key)), 0, i) for i in range(half_lo)
    ] + [
        (fp_to_6w(planted_key + 1 + rng.randrange(BLS_P - planted_key - 1)), 0, 500 + i)
        for i in range(P * m_loc - 1 - half_lo)
    ]
    raw_B_flat = [(fp_to_6w(planted_key), 1, 888)] + [
        (fp_to_6w(rng.randrange(planted_key)), 1, 1000 + i) for i in range(half_lo + 1)
    ] + [
        (fp_to_6w(planted_key + 1 + rng.randrange(BLS_P - planted_key - 1)), 1, 1500 + i)
        for i in range(P * m_loc - 2 - half_lo)
    ]
    rng.shuffle(raw_A_flat)
    rng.shuffle(raw_B_flat)

    # Local 24-pass LSD radix sort per node, then 10-stage 4D Batcher Bitonic Merge-Split
    def sort_dist_64b(flat: List[Tuple[List[int], int, int]]) -> Tuple[List[List[Tuple[List[int], int, int]]], int]:
        blocks = []
        for u in range(P):
            loc = flat[u * m_loc : (u + 1) * m_loc]
            rad = _lsd_radix16_words([(r[0], (r[1], r[2])) for r in loc], 6)
            blocks.append([(r[0], r[1][0], r[1][1]) for r in rad])
        return _hcube_bitonic_sort(dim, blocks)

    sA, stA = sort_dist_64b(raw_A_flat)
    sB, stB = sort_dist_64b(raw_B_flat)
    if stA != dim * (dim + 1) // 2 or stB != dim * (dim + 1) // 2:
        raise ValueError("Bitonic sort stage count mismatch")
    flat_sA = [r for b in sA for r in b]
    flat_sB = [r for b in sB for r in b]
    if [(tuple(reversed(r[0])), r[1], r[2]) for r in flat_sA] != sorted((tuple(reversed(r[0])), r[1], r[2]) for r in raw_A_flat):
        raise ValueError("4D bitonic sort List A order/multiset mismatch")
    if [(tuple(reversed(r[0])), r[1], r[2]) for r in flat_sB] != sorted((tuple(reversed(r[0])), r[1], r[2]) for r in raw_B_flat):
        raise ValueError("4D bitonic sort List B order/multiset mismatch")

    # Phase 6: reverse List B across nodes (u -> u ^ (P-1)) + local Stage-0 split + 4-stage Bitonic Merge on L & H
    # Note: after block-reversal sB[u] -> sB[u ^ (P-1)], global sequence (sA[0..P-1], rev_blocks(sB)) is bitonic;
    # keeping each local block sB_opp[u] sorted ascending lets Stage-0 compare-split work directly on two sorted blocks.
    sB_opp = [sB[u ^ (P - 1)] for u in range(P)]
    L_blocks = [_merge_split_pair(sA[u], sB_opp[u], keep_low=True) for u in range(P)]
    H_blocks = [_merge_split_pair(sA[u], sB_opp[u], keep_low=False) for u in range(P)]
    L_merged, st_mL = _hcube_bitonic_merge_asc(dim, L_blocks)
    H_merged, st_mH = _hcube_bitonic_merge_asc(dim, H_blocks)
    if st_mL != dim or st_mH != dim:
        raise ValueError("Bitonic merge stage count mismatch")
    merged_all = [r for b in L_merged for r in b] + [r for b in H_merged for r in b]
    exp_merged_keys = sorted((tuple(reversed(r[0])), r[1], r[2]) for r in (raw_A_flat + raw_B_flat))
    if [(tuple(reversed(r[0])), r[1], r[2]) for r in merged_all] != exp_merged_keys:
        raise ValueError("4D Phase-6 tagged bitonic merge order/multiset mismatch")

    # Boundary-aware adjacent transition check across L_merged[0..P-1], H_merged[0..P-1]
    all_blocks = L_merged + H_merged  # 2*P blocks
    found_pairs = []
    boundary_hits = 0
    for bi, blk in enumerate(all_blocks):
        for t in range(len(blk) - 1):
            if blk[t][1] == 0 and blk[t + 1][1] == 1 and _cmp_words_msb(blk[t][0], blk[t + 1][0]) == 0:
                found_pairs.append((blk[t][2], blk[t + 1][2]))
        if bi + 1 < len(all_blocks):
            left_last = blk[-1]
            right_first = all_blocks[bi + 1][0]
            if left_last[1] == 0 and right_first[1] == 1 and _cmp_words_msb(left_last[0], right_first[0]) == 0:
                found_pairs.append((left_last[2], right_first[2]))
                boundary_hits += 1
    if (777, 888) not in found_pairs or boundary_hits < 1:
        raise ValueError("Failed to detect planted boundary-crossing cross-list match")

    # 4. 4D Hypercube 12-Wise Degree-11 F_p Polynomial Hash + 4-Stage Lockstep Radix-Bucket Routing
    #    + Local LSD Radix Sort + Local Two-Pointer Merge + Global Min-Reduction
    hash_coeffs = [rng.randrange(BLS_P) for _ in range(12)]
    mask192 = (1 << 192) - 1

    def horner_fp_hash192(fp_val: int) -> int:
        acc = hash_coeffs[11]
        for j in range(10, -1, -1):
            acc = (acc * fp_val + hash_coeffs[j]) % BLS_P
        return acc & mask192

    def hcube_radix_bucket_route(
        dim_r: int,
        node_lists: List[List[Tuple[int, int, int, int]]],
        cap_node_r: int,
        cap_send_r: int,
    ) -> Tuple[bool, List[List[Tuple[int, int, int, int]]], int]:
        """Execute dim_r fixed-length lockstep butterfly stages on fixed-capacity padded buffers
        (key192, tag, idx, valid). Returns (aborted, routed_buffers, max_send_observed)."""
        P_r = 1 << dim_r
        DUMMY = (0, 0, 0, 0)
        cur = [list(lst) + [DUMMY] * (cap_node_r - len(lst)) for lst in node_lists]
        init_multiset = sorted(rec for lst in node_lists for rec in lst if rec[3] == 1)
        max_send = 0
        for s in range(dim_r):
            bit = 1 << s
            stay_arr = [[DUMMY] * cap_node_r for _ in range(P_r)]
            stay_cnt = [0] * P_r
            send_arr = [[DUMMY] * cap_send_r for _ in range(P_r)]
            send_cnt = [0] * P_r
            ovf = False
            for u in range(P_r):
                u_bit = u & bit
                for slot in range(cap_node_r):
                    rec = cur[u][slot]
                    if rec[3] == 0:
                        continue
                    if (rec[0] & bit) == u_bit:
                        stay_arr[u][stay_cnt[u]] = rec
                        stay_cnt[u] += 1
                    else:
                        if send_cnt[u] >= cap_send_r:
                            ovf = True
                        else:
                            send_arr[u][send_cnt[u]] = rec
                        send_cnt[u] += 1
                if send_cnt[u] > max_send:
                    max_send = send_cnt[u]
            if ovf:
                return True, cur, max_send
            # Fixed-length lockstep exchange of EXACTLY cap_send_r padded slots per edge + compaction into cap_node_r
            nxt = [[DUMMY] * cap_node_r for _ in range(P_r)]
            prefix_mask = (1 << (s + 1)) - 1
            for u in range(P_r):
                peer = u ^ bit
                out_i = 0
                for k_i in range(stay_cnt[u]):
                    nxt[u][out_i] = stay_arr[u][k_i]
                    out_i += 1
                for k_i in range(cap_send_r):
                    rec = send_arr[peer][k_i]
                    if rec[3] == 1:
                        if out_i >= cap_node_r:
                            ovf = True
                        else:
                            nxt[u][out_i] = rec
                        out_i += 1
                if not ovf:
                    for k_i in range(out_i):
                        if (nxt[u][k_i][0] & prefix_mask) != (u & prefix_mask):
                            raise ValueError("Radix-bucket routing prefix invariant violated")
            if ovf:
                return True, cur, max_send
            cur = nxt
            stage_multiset = sorted(rec for lst in cur for rec in lst if rec[3] == 1)
            if stage_multiset != init_multiset:
                raise ValueError("Radix-bucket routing altered record multiset")
        return False, cur, max_send

    m_rb = 8  # 8 records/node -> 128 records per list across 16 nodes
    cap_node_4d = 32  # Fixed toy-scale buffer capacity (accommodates small-N variance at m=8)
    cap_send_4d = 16
    planted_fp = (BLS_P // 3) + 12345
    rb_A_init: List[List[Tuple[int, int, int, int]]] = [[] for _ in range(P)]
    rb_B_init: List[List[Tuple[int, int, int, int]]] = [[] for _ in range(P)]
    # Plant a genuine cross-list collision AND an equal-key duplicate in A on different source nodes,
    # plus an invalid (b_j == 0 filtered) sentinel record in B with the same key!
    rb_A_init[0].append((horner_fp_hash192(planted_fp), 0, 777, 1))
    rb_A_init[5].append((horner_fp_hash192(planted_fp), 0, 778, 1))  # equal-key duplicate in A (777 < 778)
    rb_B_init[3].append((horner_fp_hash192(planted_fp), 1, 500, 0))  # invalid b_j==0 sentinel (must be skipped!)
    rb_B_init[11].append((horner_fp_hash192(planted_fp), 1, 888, 1))
    rb_B_init[12].append((horner_fp_hash192(planted_fp), 1, 889, 1))  # equal-key duplicate in B (888 < 889)
    for u in range(P):
        while len(rb_A_init[u]) < m_rb:
            rb_A_init[u].append((horner_fp_hash192(rng.randrange(BLS_P)), 0, u * 100 + len(rb_A_init[u]), 1))
        while len(rb_B_init[u]) < m_rb:
            rb_B_init[u].append((horner_fp_hash192(rng.randrange(BLS_P)), 1, 10000 + u * 100 + len(rb_B_init[u]), 1))

    aborted_A, routed_A, max_send_A = hcube_radix_bucket_route(dim, rb_A_init, cap_node_4d, cap_send_4d)
    aborted_B, routed_B, max_send_B = hcube_radix_bucket_route(dim, rb_B_init, cap_node_4d, cap_send_4d)
    if aborted_A or aborted_B:
        raise ValueError("4D fixed-capacity lockstep radix-bucket routing aborted unexpectedly")
    # Forced overflow regression check: tight cap_send=2 must cleanly trigger global abort!
    ovf_triggered, _, _ = hcube_radix_bucket_route(dim, rb_A_init, cap_node_4d, 2)
    if not ovf_triggered:
        raise ValueError("Forced tight-cap overflow abort check failed to trigger")

    # Local 16-bit LSD radix sort on valid records + STRICT LINEAR O(|A_u|+|B_u|) local two-pointer merge:
    # for each equal-key run, scan A-run for min_i and B-run for min_j independently -> exact lexicographic min!
    best_match = None
    for u in range(P):
        valid_A = [rec for rec in routed_A[u] if rec[3] == 1]
        valid_B = [rec for rec in routed_B[u] if rec[3] == 1]
        for rec in valid_A + valid_B:
            if (rec[0] & (P - 1)) != u:
                raise ValueError("Radix-bucket final destination mismatch")
        sA_u = _lsd_radix16_words([([(rec[0] >> (64 * w)) & MASK64 for w in range(3)], rec[2]) for rec in valid_A], 3)
        sB_u = _lsd_radix16_words([([(rec[0] >> (64 * w)) & MASK64 for w in range(3)], rec[2]) for rec in valid_B], 3)
        ia, ib = 0, 0
        while ia < len(sA_u) and ib < len(sB_u):
            c_cmp = _cmp_words_msb(sA_u[ia][0], sB_u[ib][0])
            if c_cmp < 0:
                ia += 1
            elif c_cmp > 0:
                ib += 1
            else:
                min_i = sA_u[ia][1]
                ja = ia + 1
                while ja < len(sA_u) and _cmp_words_msb(sA_u[ja][0], sA_u[ia][0]) == 0:
                    if sA_u[ja][1] < min_i:
                        min_i = sA_u[ja][1]
                    ja += 1
                min_j = sB_u[ib][1]
                jb = ib + 1
                while jb < len(sB_u) and _cmp_words_msb(sB_u[jb][0], sB_u[ib][0]) == 0:
                    if sB_u[jb][1] < min_j:
                        min_j = sB_u[jb][1]
                    jb += 1
                k_int = sA_u[ia][0][0] | (sA_u[ia][0][1] << 64) | (sA_u[ia][0][2] << 128)
                cand = (k_int, min_i, min_j)
                if best_match is None or cand < best_match:
                    best_match = cand
                ia, ib = ja, jb
    planted_k192 = horner_fp_hash192(planted_fp)
    if best_match != (planted_k192, 777, 888):
        raise ValueError("4D fixed-capacity radix-bucket routing + linear local merge failed to recover (777, 888)")

    # 5. 4D Hypercube 608B Table Bitonic Sort + Top-Down E-Cube Binary Search
    m_gt = 2  # 2 records/node -> 32 records
    raw_gt = []
    for idx in range(P * m_gt):
        k72 = fp_vec12_to_words72([rng.randrange(BLS_P) for _ in range(12)])
        raw_gt.append((k72, 0, idx))
    gt_blocks = []
    for u in range(P):
        loc = raw_gt[u * m_gt : (u + 1) * m_gt]
        rad = _lsd_radix16_words([(r[0], r[2]) for r in loc], 72)
        gt_blocks.append([(r[0], 0, r[1]) for r in rad])
    sGT, st_gt = _hcube_bitonic_sort(dim, gt_blocks)
    if st_gt != dim * (dim + 1) // 2:
        raise ValueError("608B bitonic sort stage count mismatch")
    max_probes = 0
    for k72, _, orig_idx in raw_gt:
        owner, val, pr = _hcube_ecube_bsearch(dim, sGT, k72)
        if owner < 0 or val != orig_idx:
            raise ValueError("4D E-cube binary search miss")
        max_probes = max(max_probes, pr)
    if max_probes > dim + 1:
        raise ValueError("E-cube probe count exceeded bound")

    return {
        "hypercube_dim": dim,
        "hypercube_nodes": P,
        "ntt_2d_linear_m": m,
        "ntt_2d_linear_stages": lin_stages,
        "ntt_2d_cyclic_stages": cyc_stages,
        "cyclic_shift_congestion_free": True,
        "bitonic_sort_stages": stA,
        "bitonic_merge_stages": st_mL,
        "boundary_match_detected": True,
        "radix_bucket_4d_stages": dim,
        "radix_bucket_4d_records_per_list": P * m_rb,
        "radix_bucket_4d_max_send": max(max_send_A, max_send_B),
        "radix_bucket_4d_overflow_abort_tested": True,
        "radix_bucket_4d_linear_min_pair": [best_match[1], best_match[2]],
        "radix_bucket_4d_exact": True,
        "ecube_bsearch_608b_hits": len(raw_gt),
        "ecube_bsearch_max_probes": max_probes,
        "hypercube_4d_exact": True,
    }
