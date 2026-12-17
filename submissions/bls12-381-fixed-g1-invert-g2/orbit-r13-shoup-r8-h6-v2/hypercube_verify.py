"""Executable Higher-Radix Hamming Graph H(s, R) & Embedded Binary Hypercube Suite.

Verifies all distributed H(6, 256)-architecture primitives scaled down to H(2, 4) (P = 16,
s = 2, R = 4, b = 2) and H(1, 4) (P_sub = 4) using ONLY strictly direct Hamming-graph edges
(two nodes adjacent iff they differ in exactly one b-bit coordinate) plus embedded H(4, 2)
subset H(2, 4) binary edges for Phase 1 Bitonic BSGS:
  1. Direct 1D 7x122-bit Proth-2^85 CRT7 NTT (linear, cyclic, and fused X-shift) via BOTH:
       (a) H(2, 4) R-ary 2-Swap 3-Pass BPC routing (exact ((R-1)/R)*s*N element-hops across
           s = 2 R-ary swap stages per NTT, modeling H(6, 256) with 5.01x less NTT routing);
       (b) H(1, 4) Subtree-Localized 1-Swap 2-Pass BPC routing (exact ((R-1)/R)*N hops);
       (c) Embedded 4D binary hypercube BPC + cyclic shift/reflection.
  2. 2-stage 8-wise P167_Proth hash + H(2, 4) Lockstep Histogram + Pointer-Scatter 32B
     routing (1-factorization peer_k = u_k ^ delta, valid-bit b_j == 0 sentinel filter,
     global C_tot <= verify_cap candidate accumulation + abort check, and forced tight
     cap_edge = 1 overflow abort).
  3. Phase 1 deterministic Batcher Bitonic Merge-Split across embedded H(4, 2) subset H(2, 4)
     on 608B uncompressed BSGS baby-table records and top-down E-cube binary search.
"""
from __future__ import annotations

import random
from typing import Dict, List, Tuple

from crt7_proth122 import (
    EXPLICIT_CRT7_INV_M_J,
    MASK64,
    _bsearch_words_msb,
    _cmp_words_msb,
    _lsd_radix16_words,
    lsd_radix16_rec32_rem,
    pack_rec32,
    unpack_rec32,
    explicit_crt7_preweighted_mod_p,
    fp_vec12_to_words72,
    hash_p167_2stage,
    sample_uniform_bounded,
)
from ledger import BLS_P, CERTIFIED_CRT7_PRIMES, P167_PRIME, SAMPLER_R_MAX


class HammingNetwork:
    """Strict s-D R-ary Hamming graph H(s, R) (R = 2^b, P = R^s) enforcing direct-edge-only exchanges."""

    def __init__(self, s_dim: int = 2, R_ary: int = 4) -> None:
        if not (R_ary >= 2 and (R_ary & (R_ary - 1)) == 0):
            raise ValueError("R_ary must be a power of two >= 2")
        self.s_dim = s_dim
        self.R_ary = R_ary
        self.b_bits = R_ary.bit_length() - 1
        self.dim = s_dim * self.b_bits
        self.P = R_ary ** s_dim
        self.elem_hops = 0
        self.stages = 0

    def exchange_coord_delta(self, coord_k: int, delta: int, payloads: List[List[int]]) -> List[List[int]]:
        """Single 1-factorization lockstep round along coordinate `coord_k` (peer_k = u_k ^ delta)."""
        if not (0 <= coord_k < self.s_dim and 1 <= delta < self.R_ary and len(payloads) == self.P):
            raise ValueError("Invalid Hamming coordinate, delta, or payload list")
        shift = coord_k * self.b_bits
        xor_mask = delta << shift
        recv: List[List[int]] = [[] for _ in range(self.P)]
        for u in range(self.P):
            v = u ^ xor_mask
            recv[u] = list(payloads[v])
            self.elem_hops += len(payloads[u])
        return recv

    def finish_stage(self) -> None:
        self.stages += 1


def _hamming_bpc_swap_coord(
    net: HammingNetwork,
    nodes: List[List[int]],
    coord_k: int,
    j_bit_start: int,
) -> Tuple[List[List[int]], int]:
    """Deterministic R-ary BPC swap of b-bit processor coordinate `coord_k` with local index bits
    j[j_bit_start .. j_bit_start + b - 1] in R-1 lockstep 1-factorization rounds.
    Moves strictly ((R - 1) / R) * N_loc elements per node (zero skew/variance)."""
    P = net.P
    R = net.R_ary
    b = net.b_bits
    mask_b = R - 1
    u_shift = coord_k * b
    N_loc = len(nodes[0])
    cur = [list(arr) for arr in nodes]
    nxt = [list(arr) for arr in nodes]
    hops_before = net.elem_hops
    for delta in range(1, R):
        send_vals: List[List[int]] = [[] for _ in range(P)]
        send_j: List[List[int]] = [[] for _ in range(P)]
        for u in range(P):
            u_coord = (u >> u_shift) & mask_b
            target_digit = u_coord ^ delta
            for j in range(N_loc):
                if ((j >> j_bit_start) & mask_b) == target_digit:
                    send_vals[u].append(cur[u][j])
                    send_j[u].append(j)
            if len(send_vals[u]) != N_loc // R:
                raise ValueError("Hamming BPC 1/R-per-peer invariant violated")
        recv_vals = net.exchange_coord_delta(coord_k, delta, send_vals)
        for u in range(P):
            peer = u ^ (delta << u_shift)
            for j_src, val in zip(send_j[peer], recv_vals[u]):
                nxt[u][j_src ^ (delta << j_bit_start)] = val
    net.finish_stage()
    return nxt, net.elem_hops - hops_before


def _hamming_bpc_poly_mul_1d(
    a_fp: List[int],
    b_fp: List[int],
    s_dim: int,
    R_ary: int,
    N: int,
    q: int,
    g: int,
    x_shift: bool = False,
    scale_extra: int = 1,
) -> Tuple[List[int], int, int]:
    """Full 1D length-N polynomial multiplication (or fused X-shift) on H(s_dim, R_ary)
    using exact coordinate-aligned R-ary 1-Swap 2-Pass or 2-Swap 3-Pass BPC DIF + pointwise + DIT
    (supporting BOTH even and odd coordinate counts s_dim, with optional fused CRT inv_M_j scaling)."""
    net = HammingNetwork(s_dim=s_dim, R_ary=R_ary)
    P, b = net.P, net.b_bits
    dim = net.dim
    log_N = N.bit_length() - 1
    k_loc = log_N - dim
    N_loc = 1 << k_loc
    root_N = pow(g, (q - 1) // N, q)
    inv_root = pow(root_N, -1, q)

    def _swap_loc_coord(loc: List[Tuple[str, int]], c_k: int, j_pos: int) -> None:
        for bit_i in range(b):
            la = ("u", c_k * b + bit_i)
            lb = ("j", j_pos + bit_i)
            ia = loc.index(la)
            ib = loc.index(lb)
            loc[ia], loc[ib] = lb, la

    def _local_dif_range(nodes_in, loc_of, s_hi, s_lo):
        out = [list(r) for r in nodes_in]
        for s in range(s_hi, s_lo - 1, -1):
            kind, bit = loc_of[s]
            if kind != "j":
                raise ValueError("DIF stage bit not local")
            stride = 1 << bit
            w_step = pow(root_N, 1 << (log_N - 1 - s), q)
            u_bits = [(t, loc_of[t][1]) for t in range(s) if loc_of[t][0] == "u"]
            j_bits = [(t, loc_of[t][1]) for t in range(s) if loc_of[t][0] == "j"]
            u_pows = [pow(w_step, sum(1 << t for t, tb in u_bits if (u >> tb) & 1), q) for u in range(P)]
            j_list = [j for j in range(N_loc) if (j & stride) == 0]
            j_pows = [(j, pow(w_step, sum(1 << t for t, tb in j_bits if (j >> tb) & 1), q)) for j in j_list]
            for u in range(P):
                row = out[u]
                wu = u_pows[u]
                for j, wj in j_pows:
                    w = (wu * wj) % q
                    x0, x1 = row[j], row[j | stride]
                    row[j] = (x0 + x1) % q
                    row[j | stride] = ((x0 - x1) * w) % q
        return out

    def _local_dit_range(nodes_in, loc_of, s_lo, s_hi):
        out = [list(r) for r in nodes_in]
        for s in range(s_lo, s_hi + 1):
            kind, bit = loc_of[s]
            if kind != "j":
                raise ValueError("DIT stage bit not local")
            stride = 1 << bit
            w_step = pow(inv_root, 1 << (log_N - 1 - s), q)
            u_bits = [(t, loc_of[t][1]) for t in range(s) if loc_of[t][0] == "u"]
            j_bits = [(t, loc_of[t][1]) for t in range(s) if loc_of[t][0] == "j"]
            u_pows = [pow(w_step, sum(1 << t for t, tb in u_bits if (u >> tb) & 1), q) for u in range(P)]
            j_list = [j for j in range(N_loc) if (j & stride) == 0]
            j_pows = [(j, pow(w_step, sum(1 << t for t, tb in j_bits if (j >> tb) & 1), q)) for j in j_list]
            for u in range(P):
                row = out[u]
                wu = u_pows[u]
                for j, wj in j_pows:
                    w = (wu * wj) % q
                    y0, y1 = row[j], (row[j | stride] * w) % q
                    row[j] = (y0 + y1) % q
                    row[j | stride] = (y0 - y1) % q
        return out

    def bpc_dif(nodes_in):
        loc_of = [("u", i) for i in range(dim)] + [("j", i) for i in range(k_loc)]
        cur = _local_dif_range(nodes_in, loc_of, log_N - 1, dim)
        if dim <= k_loc:
            # 1-Swap 2-Pass R-ary BPC
            for c_k in range(s_dim):
                cur, _ = _hamming_bpc_swap_coord(net, cur, c_k, c_k * b)
                _swap_loc_coord(loc_of, c_k, c_k * b)
            cur = _local_dif_range(cur, loc_of, dim - 1, 0)
        else:
            # Exact coordinate-aligned 2-Swap 3-Pass R-ary BPC (matches ledger._bpc_pass_stages):
            # Swap 2 holds bottom s_lo = ceil(s_dim / 2) whole coordinates; Swap 1 holds top s_hi = s_dim - s_lo.
            s_lo = (s_dim + 1) // 2
            if s_lo * b > k_loc:
                raise ValueError("Coordinate-aligned 2-Swap BPC requires s_lo * b <= k_loc")
            for c_k in range(s_lo, s_dim):
                j_pos = (c_k - s_lo) * b
                cur, _ = _hamming_bpc_swap_coord(net, cur, c_k, j_pos)
                _swap_loc_coord(loc_of, c_k, j_pos)
            cur = _local_dif_range(cur, loc_of, dim - 1, s_lo * b)
            for c_k in range(s_lo):
                j_pos = c_k * b
                cur, _ = _hamming_bpc_swap_coord(net, cur, c_k, j_pos)
                _swap_loc_coord(loc_of, c_k, j_pos)
            cur = _local_dif_range(cur, loc_of, s_lo * b - 1, 0)
        if len(set(loc_of)) != log_N:
            raise ValueError("Hamming BPC DIF frequency map lost bijection")
        return cur, loc_of

    def bpc_idit(nodes_in, loc_of):
        cur = [list(r) for r in nodes_in]
        loc = list(loc_of)
        if dim <= k_loc:
            cur = _local_dit_range(cur, loc, 0, dim - 1)
            for c_k in range(s_dim - 1, -1, -1):
                cur, _ = _hamming_bpc_swap_coord(net, cur, c_k, c_k * b)
                _swap_loc_coord(loc, c_k, c_k * b)
            cur = _local_dit_range(cur, loc, dim, log_N - 1)
        else:
            s_lo = (s_dim + 1) // 2
            cur = _local_dit_range(cur, loc, 0, s_lo * b - 1)
            for c_k in range(s_lo - 1, -1, -1):
                j_pos = c_k * b
                cur, _ = _hamming_bpc_swap_coord(net, cur, c_k, j_pos)
                _swap_loc_coord(loc, c_k, j_pos)
            cur = _local_dit_range(cur, loc, s_lo * b, dim - 1)
            for c_k in range(s_dim - 1, s_lo - 1, -1):
                j_pos = (c_k - s_lo) * b
                cur, _ = _hamming_bpc_swap_coord(net, cur, c_k, j_pos)
                _swap_loc_coord(loc, c_k, j_pos)
            cur = _local_dit_range(cur, loc, dim, log_N - 1)
        expected_loc = [("u", i) for i in range(dim)] + [("j", i) for i in range(k_loc)]
        if loc != expected_loc:
            raise ValueError("Hamming BPC inverse DIT failed to restore natural cyclic striping")
        inv_scale = (pow(N, -1, q) * scale_extra) % q
        return [[(v * inv_scale) % q for v in row] for row in cur]

    a_pad = [x % q for x in a_fp] + [0] * (N - len(a_fp))
    b_pad = [x % q for x in b_fp] + [0] * (N - len(b_fp))
    na = [[a_pad[j * P + u] for j in range(N_loc)] for u in range(P)]
    nb = [[b_pad[j * P + u] for j in range(N_loc)] for u in range(P)]
    fa, loc_a = bpc_dif(na)
    fb, _ = bpc_dif(nb)
    if x_shift:
        u_sh_bits = [(log_N - 1 - s_i, loc_a[s_i][1]) for s_i in range(log_N) if loc_a[s_i][0] == "u"]
        j_sh_bits = [(log_N - 1 - s_i, loc_a[s_i][1]) for s_i in range(log_N) if loc_a[s_i][0] == "j"]
        u_sh = [pow(root_N, sum(1 << sh for sh, tb in u_sh_bits if (u >> tb) & 1), q) for u in range(P)]
        j_sh = [pow(root_N, sum(1 << sh for sh, tb in j_sh_bits if (j >> tb) & 1), q) for j in range(N_loc)]
        fc = [[((fa[u][j] * fb[u][j]) % q) * ((u_sh[u] * j_sh[j]) % q) % q for j in range(N_loc)] for u in range(P)]
    else:
        fc = [[(fa[u][j] * fb[u][j]) % q for j in range(N_loc)] for u in range(P)]
    nc = bpc_idit(fc, loc_a)
    flat = [0] * N
    for u in range(P):
        for j in range(N_loc):
            flat[j * P + u] = nc[u][j]
    return flat, net.stages, net.elem_hops


class HypercubeNetwork:
    """Strict d-D (P = 2^d) hypercube network enforcing direct-edge-only exchanges."""

    def __init__(self, dim: int = 4) -> None:
        self.dim = dim
        self.P = 1 << dim
        self.word_hops = 0
        self.stages = 0

    def exchange_dim(self, dim_k: int, payloads: List[List[int]]) -> List[List[int]]:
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


def _hcube_bpc_swap(
    net: HypercubeNetwork,
    nodes: List[List[int]],
    u_bit_start: int,
    j_bit_start: int,
    width: int,
) -> Tuple[List[List[int]], int]:
    """Deterministic half-array BPC bit-swap across `width` hypercube stages.
    At every stage, EXACTLY N_loc // 2 elements are sent per node (zero skew/variance)."""
    P = net.P
    N_loc = len(nodes[0])
    cur = [list(arr) for arr in nodes]
    elem_hops = 0
    for k in range(width):
        ub = 1 << (u_bit_start + k)
        jb = 1 << (j_bit_start + k)
        send_payloads: List[List[int]] = [[] for _ in range(P)]
        send_indices: List[List[int]] = [[] for _ in range(P)]
        for u in range(P):
            u_is_1 = 1 if (u & ub) else 0
            for j in range(N_loc):
                if (1 if (j & jb) else 0) != u_is_1:
                    send_payloads[u].append(cur[u][j])
                    send_indices[u].append(j)
            if len(send_payloads[u]) != N_loc // 2:
                raise ValueError("BPC half-array invariant violated")
            elem_hops += N_loc // 2
        recv_payloads = net.exchange_dim(u_bit_start + k, send_payloads)
        nxt = [list(arr) for arr in cur]
        for u in range(P):
            peer = u ^ ub
            for idx_k, val in zip(send_indices[peer], recv_payloads[u]):
                nxt[u][idx_k ^ jb] = val
        cur = nxt
    return cur, elem_hops


def _hcube_bpc_dif_1d(
    net: HypercubeNetwork,
    nodes: List[List[int]],
    log_N: int,
    q: int,
    root_N: int,
) -> Tuple[List[List[int]], List[Tuple[str, int]], int]:
    """Unified 1-Swap 2-Pass (when dim <= k_loc) and 2-Swap 3-Pass (when dim/2 <= k_loc < dim)
    BPC Half-Hop Direct 1D DIF NTT. Exact element-hops = (dim * N) // 2."""
    dim = net.dim
    P = net.P
    k_loc = log_N - dim
    N_loc = 1 << k_loc
    loc_of: List[Tuple[str, int]] = [("u", b) for b in range(dim)] + [("j", b - dim) for b in range(dim, log_N)]
    cur = [list(arr) for arr in nodes]
    twid_precombines_per_node = 0

    def run_local_dif_pass(s_hi: int, s_lo: int) -> None:
        nonlocal twid_precombines_per_node
        for s in range(s_hi, s_lo - 1, -1):
            kind, jb = loc_of[s]
            if kind != "j":
                raise ValueError("Logical butterfly bit not local")
            j_mask = 1 << jb
            root_stage = pow(root_N, 1 << (log_N - 1 - s), q)
            u_pows = [1] * P
            for u in range(P):
                e = 0
                for b in range(s):
                    if loc_of[b][0] == "u" and ((u >> loc_of[b][1]) & 1):
                        e |= 1 << b
                u_pows[u] = pow(root_stage, e, q)
            groups: Dict[int, List[int]] = {}
            for j in range(N_loc):
                if (j & j_mask) == 0:
                    e = 0
                    for b in range(s):
                        if loc_of[b][0] == "j" and ((j >> loc_of[b][1]) & 1):
                            e |= 1 << b
                    groups.setdefault(e, []).append(j)
            has_u = any(loc_of[b][0] == "u" for b in range(s))
            if has_u:
                twid_precombines_per_node += len(groups)
            for u in range(P):
                arr = cur[u]
                wu = u_pows[u]
                for e_j, j_list in groups.items():
                    j_pow = pow(root_stage, e_j, q)
                    w = (wu * j_pow) % q if has_u else j_pow
                    for j in j_list:
                        a = arr[j]
                        bv = arr[j | j_mask]
                        arr[j] = (a + bv) % q
                        arr[j | j_mask] = ((a - bv) * w) % q

    def do_swap(u_start: int, j_start: int, width: int) -> int:
        nonlocal cur
        cur, hops = _hcube_bpc_swap(net, cur, u_start, j_start, width)
        for k in range(width):
            la, lb = ("u", u_start + k), ("j", j_start + k)
            ia, ib = loc_of.index(la), loc_of.index(lb)
            loc_of[ia], loc_of[ib] = lb, la
        return hops

    if dim <= k_loc:
        # 1-Swap 2-Pass Subtree-Localized BPC
        run_local_dif_pass(log_N - 1, dim)
        h_tot = do_swap(0, 0, dim)
        run_local_dif_pass(dim - 1, 0)
        if twid_precombines_per_node > (N_loc - 1) + ((1 << dim) - 1):
            raise ValueError("1-Swap BPC DIF twiddle budget exceeded")
        return cur, loc_of, h_tot

    # 2-Swap 3-Pass BPC
    p2 = dim // 2
    p3 = dim - p2
    if k_loc < p3:
        raise ValueError("Require k_loc >= ceil(dim/2) for 2-swap 3-pass BPC")
    run_local_dif_pass(log_N - 1, dim)
    h1 = do_swap(p3, 0, p2)
    run_local_dif_pass(dim - 1, p3)
    h2 = do_swap(0, 0, p3)
    run_local_dif_pass(p3 - 1, 0)
    if twid_precombines_per_node > (N_loc - 1) + ((1 << p3) - 1):
        raise ValueError("2-Swap BPC DIF twiddle budget exceeded")
    return cur, loc_of, h1 + h2


def _hcube_bpc_dit_inv_1d(
    net: HypercubeNetwork,
    nodes: List[List[int]],
    loc_of_in: List[Tuple[str, int]],
    log_N: int,
    q: int,
    root_N: int,
    scale_extra: int = 1,
) -> Tuple[List[List[int]], int]:
    """Exact reverse 1-Swap 2-Pass or 2-Swap 3-Pass BPC Half-Hop 1D DIT Inverse NTT -> natural cyclic striping."""
    dim = net.dim
    P = net.P
    k_loc = log_N - dim
    N_loc = 1 << k_loc
    loc_of = list(loc_of_in)
    cur = [list(arr) for arr in nodes]
    inv_root_N = pow(root_N, -1, q)

    def run_local_dit_pass(s_lo: int, s_hi: int) -> None:
        for s in range(s_lo, s_hi + 1):
            kind, jb = loc_of[s]
            if kind != "j":
                raise ValueError("Logical butterfly bit not local")
            j_mask = 1 << jb
            root_stage = pow(inv_root_N, 1 << (log_N - 1 - s), q)
            u_pows = [1] * P
            for u in range(P):
                e = 0
                for b in range(s):
                    if loc_of[b][0] == "u" and ((u >> loc_of[b][1]) & 1):
                        e |= 1 << b
                u_pows[u] = pow(root_stage, e, q)
            groups: Dict[int, List[int]] = {}
            for j in range(N_loc):
                if (j & j_mask) == 0:
                    e = 0
                    for b in range(s):
                        if loc_of[b][0] == "j" and ((j >> loc_of[b][1]) & 1):
                            e |= 1 << b
                    groups.setdefault(e, []).append(j)
            has_u = any(loc_of[b][0] == "u" for b in range(s))
            for u in range(P):
                arr = cur[u]
                wu = u_pows[u]
                for e_j, j_list in groups.items():
                    j_pow = pow(root_stage, e_j, q)
                    w = (wu * j_pow) % q if has_u else j_pow
                    for j in j_list:
                        a = arr[j]
                        bv = (arr[j | j_mask] * w) % q
                        arr[j] = (a + bv) % q
                        arr[j | j_mask] = (a - bv) % q

    def do_swap(u_start: int, j_start: int, width: int) -> int:
        nonlocal cur
        cur, hops = _hcube_bpc_swap(net, cur, u_start, j_start, width)
        for k in range(width):
            la, lb = ("u", u_start + k), ("j", j_start + k)
            ia, ib = loc_of.index(la), loc_of.index(lb)
            loc_of[ia], loc_of[ib] = lb, la
        return hops

    if dim <= k_loc:
        run_local_dit_pass(0, dim - 1)
        h_tot = do_swap(0, 0, dim)
        run_local_dit_pass(dim, log_N - 1)
    else:
        p2 = dim // 2
        p3 = dim - p2
        run_local_dit_pass(0, p3 - 1)
        h1 = do_swap(0, 0, p3)
        run_local_dit_pass(p3, dim - 1)
        h2 = do_swap(p3, 0, p2)
        run_local_dit_pass(dim, log_N - 1)
        h_tot = h1 + h2

    inv_scale = (pow(1 << log_N, -1, q) * scale_extra) % q
    for u in range(P):
        cur[u] = [(v * inv_scale) % q for v in cur[u]]
    expected_loc = [("u", b) for b in range(dim)] + [("j", b - dim) for b in range(dim, log_N)]
    if loc_of != expected_loc:
        raise ValueError("BPC inverse NTT failed to restore natural cyclic striping")
    return cur, h_tot


def _hcube_poly_mul_1d_bpc(
    A: List[int],
    B_poly: List[int],
    dim: int,
    N: int,
    q: int,
    g: int,
    x_shift: bool = False,
    scale_extra: int = 1,
) -> Tuple[List[int], int, int]:
    P = 1 << dim
    log_N = N.bit_length() - 1
    N_loc = N // P
    root_N = pow(g, (q - 1) // N, q)
    net = HypercubeNetwork(dim=dim)
    a_pad = list(A) + [0] * (N - len(A))
    b_pad = list(B_poly) + [0] * (N - len(B_poly))
    nA = [[a_pad[(j << dim) | u] % q for j in range(N_loc)] for u in range(P)]
    nB = [[b_pad[(j << dim) | u] % q for j in range(N_loc)] for u in range(P)]
    fA, locA, hA = _hcube_bpc_dif_1d(net, nA, log_N, q, root_N)
    fB, locB, hB = _hcube_bpc_dif_1d(net, nB, log_N, q, root_N)
    if locA != locB or hA != (N * dim) // 2 or hB != (N * dim) // 2:
        raise ValueError("BPC 1D forward NTT hop count mismatch")
    if x_shift:
        u_shift = [1] * P
        for u in range(P):
            ku = 0
            for b in range(log_N):
                if locA[b][0] == "u" and ((u >> locA[b][1]) & 1):
                    ku |= 1 << (log_N - 1 - b)
            u_shift[u] = pow(root_N, ku, q)
        j_shift = [1] * N_loc
        for j in range(N_loc):
            kj = 0
            for b in range(log_N):
                if locA[b][0] == "j" and ((j >> locA[b][1]) & 1):
                    kj |= 1 << (log_N - 1 - b)
            j_shift[j] = pow(root_N, kj, q)
        fC = [[(fA[u][j] * fB[u][j] % q) * (u_shift[u] * j_shift[j] % q) % q for j in range(N_loc)] for u in range(P)]
    else:
        fC = [[(fA[u][j] * fB[u][j]) % q for j in range(N_loc)] for u in range(P)]
    nC, hC = _hcube_bpc_dit_inv_1d(net, fC, locA, log_N, q, root_N, scale_extra=scale_extra)
    if hC != (N * dim) // 2:
        raise ValueError("BPC 1D inverse NTT hop count mismatch")
    out = [0] * N
    for u in range(P):
        for j in range(N_loc):
            out[(j << dim) | u] = nC[u][j]
    return out, net.stages, hA


def _hcube_cyclic_shift(dim: int, vals: List[int], shift: int) -> Tuple[List[int], int]:
    P = 1 << dim
    mask = P - 1
    shift &= mask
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
    m = len(a)
    if len(b) != m:
        raise ValueError("Equal-length local blocks required")

    def le(x: Tuple[List[int], int, int], y: Tuple[List[int], int, int]) -> bool:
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
    P = 1 << dim
    cur = [list(b) for b in blocks]
    stages = 0
    for s in range(dim):
        for k in range(s, -1, -1):
            mask = 1 << k
            nxt = [[] for _ in range(P)]
            for u in range(P):
                v = u ^ mask
                keep_low = (((u >> (s + 1)) & 1) ^ ((u >> k) & 1)) == 0
                nxt[u] = _merge_split_pair(cur[u], cur[v], keep_low=keep_low)
            cur = nxt
            stages += 1
    return cur, stages


def _hcube_ecube_bsearch(
    dim: int,
    sorted_nodes: List[List[Tuple[List[int], int, int]]],
    key: List[int],
) -> Tuple[int, int, int]:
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
    ok, found_val = _bsearch_words_msb(local_recs, key)
    if not ok:
        return -1, -1, probes
    return owner, int(found_val), probes


def verify_hypercube_4d_suite(quick: bool = True) -> Dict:
    """Executes 4D (P=16) 2-Swap 3-Pass BPC + 2D (P_sub=4) Subtree-Localized 1-Swap 2-Pass BPC,
    Cyclic Shift/Reflection, Zero-Compact Fused 4D Radix-Bucket Routing, & 608B Bitonic/E-cube."""
    rng = random.Random(20261217)
    dim = 4
    P = 1 << dim  # 16 nodes

    # 1a. Full 4D 2-Swap 3-Pass BPC Direct 1D CRT7 linear, fused X-shift, & cyclic NTT
    m = 32 if quick else 64
    N_lin = 2 * m  # 64 (k_loc=2 == dim/2 -> exact 2-Swap 3-Pass!) or 128 (k_loc=3)
    N_cyc = m * 2 if m < 64 else m
    A_fp = [rng.randrange(BLS_P) for _ in range(m)]
    B_fp = [rng.randrange(BLS_P) for _ in range(m)]

    lin_res, xsh_res = [], []
    lin_stages = lin_elem_hops = 0
    for pi, (_, q, g) in enumerate(CERTIFIED_CRT7_PRIMES):
        sc_ex = EXPLICIT_CRT7_INV_M_J[pi]
        out_q, st, eh = _hcube_poly_mul_1d_bpc(A_fp, B_fp, dim, N_lin, q, g, x_shift=False, scale_extra=sc_ex)
        lin_res.append(out_q)
        lin_stages, lin_elem_hops = st, eh
        out_x, st_x, eh_x = _hcube_poly_mul_1d_bpc(A_fp, B_fp, dim, N_lin, q, g, x_shift=True, scale_extra=sc_ex)
        if st_x != 3 * dim or eh_x != (N_lin * dim) // 2:
            raise ValueError("Fused X-shift BPC 1D stage/hop count mismatch")
        xsh_res.append(out_x)
    got_lin = [explicit_crt7_preweighted_mod_p([lin_res[pi][i] for pi in range(7)]) for i in range(N_lin)]
    got_xsh = [explicit_crt7_preweighted_mod_p([xsh_res[pi][i] for pi in range(7)]) for i in range(N_lin)]
    exp_lin = [0] * N_lin
    for i in range(m):
        for j in range(m):
            exp_lin[i + j] = (exp_lin[i + j] + A_fp[i] * B_fp[j]) % BLS_P
    if got_lin != exp_lin or got_xsh != ([0] + exp_lin[:-1]):
        raise ValueError("4D hypercube BPC 1D linear or fused X-shift CRT7 mismatch")
    if lin_stages != 3 * dim or lin_elem_hops != (N_lin * dim) // 2:
        raise ValueError("4D 2-Swap BPC stage/hop count mismatch")

    # 1b. Subtree-Localized 1-Swap 2-Pass BPC on 2D subcube (P_sub = 4, N = 32 -> k_loc = 3 >= sub_dim = 2!)
    sub_dim = 2
    N_sub = 32
    A_sub = [rng.randrange(BLS_P) for _ in range(16)]
    B_sub = [rng.randrange(BLS_P) for _ in range(16)]
    sub_res = []
    sub_stages = sub_hops = 0
    for pi, (_, q, g) in enumerate(CERTIFIED_CRT7_PRIMES):
        out_s, st_s, eh_s = _hcube_poly_mul_1d_bpc(
            A_sub, B_sub, sub_dim, N_sub, q, g, x_shift=True, scale_extra=EXPLICIT_CRT7_INV_M_J[pi]
        )
        sub_res.append(out_s)
        sub_stages, sub_hops = st_s, eh_s
    got_sub = [explicit_crt7_preweighted_mod_p([sub_res[pi][i] for pi in range(7)]) for i in range(N_sub)]
    exp_sub = [0] * N_sub
    for i in range(16):
        for j in range(16):
            exp_sub[i + j + 1] = (exp_sub[i + j + 1] + A_sub[i] * B_sub[j]) % BLS_P
    if got_sub != exp_sub or sub_stages != 3 * sub_dim or sub_hops != (N_sub * sub_dim) // 2:
        raise ValueError("Subtree-localized 2D 1-Swap 2-Pass BPC CRT7 mismatch")

    # 1c. Higher-Radix Hamming Graph H(2, 4) (s=2, R=4, P=16) 2-Swap 3-Pass BPC & H(1, 4) (s=1, R=4, P=4) 1-Swap 2-Pass BPC
    h24_res, h24_xsh = [], []
    h24_stages = h24_hops = 0
    for pi, (_, q, g) in enumerate(CERTIFIED_CRT7_PRIMES):
        sc_ex = EXPLICIT_CRT7_INV_M_J[pi]
        out_h, st_h, eh_h = _hamming_bpc_poly_mul_1d(A_fp, B_fp, 2, 4, N_lin, q, g, x_shift=False, scale_extra=sc_ex)
        h24_res.append(out_h)
        h24_stages, h24_hops = st_h, eh_h
        out_hx, st_hx, eh_hx = _hamming_bpc_poly_mul_1d(A_fp, B_fp, 2, 4, N_lin, q, g, x_shift=True, scale_extra=sc_ex)
        if st_hx != 3 * 2 or eh_hx != 3 * 2 * (3 * N_lin // 4):
            raise ValueError("H(2, 4) BPC fused X-shift stage/hop count mismatch")
        h24_xsh.append(out_hx)
    got_h24 = [explicit_crt7_preweighted_mod_p([h24_res[pi][i] for pi in range(7)]) for i in range(N_lin)]
    got_h24x = [explicit_crt7_preweighted_mod_p([h24_xsh[pi][i] for pi in range(7)]) for i in range(N_lin)]
    if got_h24 != exp_lin or got_h24x != ([0] + exp_lin[:-1]):
        raise ValueError("H(2, 4) R-ary BPC 1D linear/X-shift CRT7 mismatch")
    if h24_stages != 3 * 2 or h24_hops != 3 * 2 * (3 * N_lin // 4):
        raise ValueError("H(2, 4) BPC stage/hop invariant mismatch")

    h14_res = []
    h14_stages = h14_hops = 0
    for pi, (_, q, g) in enumerate(CERTIFIED_CRT7_PRIMES):
        out_h1, st_h1, eh_h1 = _hamming_bpc_poly_mul_1d(
            A_sub, B_sub, 1, 4, N_sub, q, g, x_shift=True, scale_extra=EXPLICIT_CRT7_INV_M_J[pi]
        )
        h14_res.append(out_h1)
        h14_stages, h14_hops = st_h1, eh_h1
    got_h14 = [explicit_crt7_preweighted_mod_p([h14_res[pi][i] for pi in range(7)]) for i in range(N_sub)]
    if got_h14 != exp_sub or h14_stages != 3 or h14_hops != 3 * (3 * N_sub // 4):
        raise ValueError("H(1, 4) subtree-localized 1-Swap BPC mismatch")

    # 1d. Odd-coordinate 2-Swap 3-Pass BPC on H(3, 4) (s=3, R=4, b=2, P=64, N=1024 -> dim=6 > k_loc=4 == s_lo*b):
    #     directly mirrors the odd-coordinate production subcube H(5, 256) (40-bit subcube, s_hi=2 / s_lo=3)!
    N_h34 = 1024
    m_h34 = 128
    A_h34 = [rng.randrange(BLS_P) for _ in range(m_h34)]
    B_h34 = [rng.randrange(BLS_P) for _ in range(m_h34)]
    h34_res, h34_xsh = [], []
    h34_stages = h34_hops = 0
    for pi, (_, q, g) in enumerate(CERTIFIED_CRT7_PRIMES):
        sc_ex = EXPLICIT_CRT7_INV_M_J[pi]
        o3, st3, eh3 = _hamming_bpc_poly_mul_1d(A_h34, B_h34, 3, 4, N_h34, q, g, x_shift=False, scale_extra=sc_ex)
        o3x, st3x, eh3x = _hamming_bpc_poly_mul_1d(A_h34, B_h34, 3, 4, N_h34, q, g, x_shift=True, scale_extra=sc_ex)
        if st3 != 9 or st3x != 9 or eh3 != 9 * (3 * N_h34 // 4) or eh3x != 9 * (3 * N_h34 // 4):
            raise ValueError("H(3, 4) odd-coordinate 2-Swap BPC stage/hop mismatch")
        h34_res.append(o3)
        h34_xsh.append(o3x)
        h34_stages, h34_hops = st3, eh3
    got_h34 = [explicit_crt7_preweighted_mod_p([h34_res[pi][i] for pi in range(7)]) for i in range(N_h34)]
    got_h34x = [explicit_crt7_preweighted_mod_p([h34_xsh[pi][i] for pi in range(7)]) for i in range(N_h34)]
    exp_h34 = [0] * N_h34
    for i in range(m_h34):
        for j in range(m_h34):
            exp_h34[i + j] = (exp_h34[i + j] + A_h34[i] * B_h34[j]) % BLS_P
    if got_h34 != exp_h34 or got_h34x != ([0] + exp_h34[:-1]):
        raise ValueError("H(3, 4) odd-coordinate 2-Swap BPC linear or fused X-shift CRT7 mismatch")

    # 2. Congestion-free hypercube cyclic shift (+C mod 16) & reflection ((U0 - u) mod 16)
    base_vals = list(range(P))
    for sh in (1, 7, 15):
        shifted, sh_st = _hcube_cyclic_shift(dim, base_vals, sh)
        if sh_st != dim or shifted != [(u - sh) % P for u in range(P)]:
            raise ValueError("Hypercube cyclic shift mismatch")
    u0 = 11
    reflected, _ = _hcube_cyclic_shift(dim, [base_vals[u ^ (P - 1)] for u in range(P)], (u0 + 1) % P)
    if reflected != [(u0 - u) % P for u in range(P)]:
        raise ValueError("Hypercube reflection mismatch")

    # 3. 2-Stage 8-Wise P167_Proth Hash + H(2, 4) Lockstep Histogram & Pointer-Scatter 32B Routing
    #    Uses strictly direct H(2, 4) edges (R-1 = 3 lockstep 1-factorization rounds per coordinate),
    #    valid-bit b_j == 0 filter, C_tot <= verify_cap candidate accumulation + abort, and forced cap_edge overflow!
    a_comp_l = [sample_uniform_bounded(rng, P167_PRIME, 167, nonzero=False, r_max=SAMPLER_R_MAX) for _ in range(3)]
    hash_coeffs_l = [sample_uniform_bounded(rng, P167_PRIME, 167, nonzero=False, r_max=SAMPLER_R_MAX) for _ in range(8)]
    if any(v is None for v in a_comp_l) or any(v is None for v in hash_coeffs_l):
        raise ValueError("Bounded P167 hash sampler aborted unexpectedly in H(2, 4) routing check")
    a_comp = (a_comp_l[0], a_comp_l[1], a_comp_l[2])
    hash_coeffs = tuple(hash_coeffs_l)

    def horner_p167_hash(fp_val: int) -> int:
        return hash_p167_2stage(fp_val, a_comp, hash_coeffs)

    def hamming_histogram_scatter_route(
        s_r: int,
        R_r: int,
        node_lists: List[List[Tuple[int, int, int, int]]],
        cap_node_r: int,
        cap_edge_r: int,
    ) -> Tuple[bool, List[List[Tuple[int, int, int, int]]], int]:
        net_r = HammingNetwork(s_dim=s_r, R_ary=R_r)
        P_r, b_r = net_r.P, net_r.b_bits
        mask_b = R_r - 1
        DUMMY = pack_rec32(0, 0, 0)
        cur = [list(lst) + [DUMMY] * (cap_node_r - len(lst)) for lst in node_lists]
        init_multiset = sorted(rec for lst in node_lists for rec in lst if (rec[3] >> 63) & 1)
        max_edge = 0
        for coord_k in range(s_r):
            shift = coord_k * b_r
            nxt = [[DUMMY] * cap_node_r for _ in range(P_r)]
            out_cnt = [0] * P_r
            send_bins: List[List[List[Tuple[int, int, int, int]]]] = [
                [[] for _ in range(R_r)] for _ in range(P_r)
            ]
            ovf = False
            # Pass 1 (Histogram) + Pass 2 (Branchless Pointer Scatter) directly on production 4-word 32B records
            # (valid = bit 255 = (rec[3] >> 63) & 1; destination coordinates live in low 48 bits of rec[0])
            for u in range(P_r):
                u_coord = (u >> shift) & mask_b
                cnt = [0] * R_r
                for rec in cur[u]:
                    if (rec[3] >> 63) & 1:
                        d_k = (rec[0] >> shift) & mask_b
                        cnt[d_k] += 1
                for v_bin in range(R_r):
                    if v_bin != u_coord:
                        if cnt[v_bin] > max_edge:
                            max_edge = cnt[v_bin]
                        if cnt[v_bin] > cap_edge_r:
                            ovf = True
                if ovf:
                    continue
                for rec in cur[u]:
                    if not ((rec[3] >> 63) & 1):
                        continue
                    d_k = (rec[0] >> shift) & mask_b
                    if d_k == u_coord:
                        nxt[u][out_cnt[u]] = rec
                        out_cnt[u] += 1
                    else:
                        send_bins[u][d_k].append(rec)
            if ovf:
                return True, cur, max_edge
            # Lockstep 1-factorization exchange along coordinate `coord_k` (R - 1 rounds, padded to cap_edge_r)
            for delta in range(1, R_r):
                tx = []
                for u in range(P_r):
                    peer_coord = ((u >> shift) & mask_b) ^ delta
                    b_list = send_bins[u][peer_coord]
                    tx.append(b_list + [DUMMY] * (cap_edge_r - len(b_list)))
                rx = net_r.exchange_coord_delta(coord_k, delta, tx)
                for u in range(P_r):
                    for rec in rx[u]:
                        if (rec[3] >> 63) & 1:
                            if out_cnt[u] >= cap_node_r:
                                ovf = True
                            else:
                                nxt[u][out_cnt[u]] = rec
                            out_cnt[u] += 1
            if ovf:
                return True, cur, max_edge
            prefix_mask = (1 << ((coord_k + 1) * b_r)) - 1
            for u in range(P_r):
                for k_i in range(out_cnt[u]):
                    if (nxt[u][k_i][0] & prefix_mask) != (u & prefix_mask):
                        raise ValueError("H(2, 4) Histogram/Scatter prefix invariant violated")
            cur = nxt
            stage_multiset = sorted(rec for lst in cur for rec in lst if (rec[3] >> 63) & 1)
            if stage_multiset != init_multiset:
                raise ValueError("H(2, 4) Histogram/Scatter altered record multiset")
        return False, cur, max_edge

    m_rb = 8
    cap_node_h24 = 32
    cap_edge_h24 = 12
    planted_fp = (BLS_P // 3) + 12345
    planted_k = horner_p167_hash(planted_fp)
    idx_a_hi = ((1 << 88) - 1) ^ 777  # extremal 88-bit index (forces upper bits of word 3 nonzero alongside bit 255)
    idx_b_inv = (1 << 88) - 5         # nonzero word-3 invalid sentinel (bit 255 == 0, upper index bits nonzero)
    rb_A_init: List[List[Tuple[int, int, int, int]]] = [[] for _ in range(P)]
    rb_B_init: List[List[Tuple[int, int, int, int]]] = [[] for _ in range(P)]
    rb_A_init[0].append(pack_rec32(planted_k, idx_a_hi, 1))
    rb_A_init[5].append(pack_rec32(planted_k, 778, 1))
    rb_B_init[3].append(pack_rec32(planted_k, idx_b_inv, 0))  # invalid b_j==0 sentinel with nonzero word 3
    rb_B_init[11].append(pack_rec32(planted_k, 888, 1))
    rb_B_init[12].append(pack_rec32(planted_k, 889, 1))
    for u in range(P):
        while len(rb_A_init[u]) < m_rb:
            rb_A_init[u].append(pack_rec32(horner_p167_hash(rng.randrange(BLS_P)), u * 100 + len(rb_A_init[u]), 1))
        while len(rb_B_init[u]) < m_rb:
            rb_B_init[u].append(pack_rec32(horner_p167_hash(rng.randrange(BLS_P)), 10000 + u * 100 + len(rb_B_init[u]), 1))

    aborted_A, routed_A, max_edge_A = hamming_histogram_scatter_route(2, 4, rb_A_init, cap_node_h24, cap_edge_h24)
    aborted_B, routed_B, max_edge_B = hamming_histogram_scatter_route(2, 4, rb_B_init, cap_node_h24, cap_edge_h24)
    if aborted_A or aborted_B:
        raise ValueError("H(2, 4) lockstep Histogram/Scatter routing aborted unexpectedly")
    ovf_triggered, _, _ = hamming_histogram_scatter_route(2, 4, rb_A_init, cap_node_h24, 1)
    if not ovf_triggered:
        raise ValueError("Forced tight cap_edge=1 overflow abort check failed")

    def hamming_merge_and_cap_reduce(
        s_r: int,
        R_r: int,
        r_A: List[List[Tuple[int, int, int, int]]],
        r_B: List[List[Tuple[int, int, int, int]]],
        v_cap: int,
    ) -> Tuple[bool, int, List[Tuple[int, int, int]], int, int, int]:
        """Production-faithful distributed Phase-6 local LSD sort directly on routed 4-word 32B records,
        early-terminated linear merge (checking c_u > v_cap BEFORE entering Cartesian pair loops so per-node
        pair visits <= v_cap even on duplicate-heavy m x m buckets!), s_r-stage direct-edge-only H(s_r, R_r)
        saturating sum-reduction C_tot = sum_u min(c_u, v_cap + 1), and immediate abort when C_tot > v_cap."""
        net_red = HammingNetwork(s_dim=s_r, R_ary=R_r)
        P_r, b_r = net_red.P, net_red.b_bits
        sat_cap = v_cap + 1
        local_bufs: List[List[Tuple[int, int, int]]] = [[] for _ in range(P_r)]
        local_counts: List[int] = [0] * P_r
        max_buf = 0
        max_pair_visits = 0
        for u in range(P_r):
            dest_bits_r = s_r * b_r
            packed_A = [rec for rec in r_A[u] if (rec[3] >> 63) & 1]
            packed_B = [rec for rec in r_B[u] if (rec[3] >> 63) & 1]
            for rec32 in packed_A + packed_B:
                k_u, _, v_u = unpack_rec32(rec32)
                if v_u != 1 or (k_u & (P_r - 1)) != u:
                    raise ValueError("H(2, 4) packed 32B final destination/valid mismatch")
            sA_u, _ = lsd_radix16_rec32_rem(packed_A, dest_bits=dest_bits_r)
            sB_u, _ = lsd_radix16_rec32_rem(packed_B, dest_bits=dest_bits_r)
            ia, ib = 0, 0
            c_u = 0
            pair_visits_u = 0
            buf_u: List[Tuple[int, int, int]] = []
            while ia < len(sA_u) and ib < len(sB_u):
                ka = unpack_rec32(sA_u[ia])[0]
                kb = unpack_rec32(sB_u[ib])[0]
                if ka < kb:
                    ia += 1
                elif ka > kb:
                    ib += 1
                else:
                    ja = ia + 1
                    while ja < len(sA_u) and unpack_rec32(sA_u[ja])[0] == ka:
                        ja += 1
                    jb = ib + 1
                    while jb < len(sB_u) and unpack_rec32(sB_u[jb])[0] == kb:
                        jb += 1
                    c_u = min(sat_cap, c_u + (ja - ia) * (jb - ib))
                    if c_u > v_cap:
                        # Strict early termination BEFORE Cartesian pair loops: O(|A_u|+|B_u|+v_cap) worst-case work!
                        break
                    for pa in range(ia, ja):
                        idx_a = unpack_rec32(sA_u[pa])[1]
                        for pb in range(ib, jb):
                            pair_visits_u += 1
                            buf_u.append((ka, idx_a, unpack_rec32(sB_u[pb])[1]))
                    ia, ib = ja, jb
            if pair_visits_u > v_cap:
                raise ValueError(f"Per-node pair visits {pair_visits_u} exceeded v_cap={v_cap}")
            local_counts[u] = c_u
            local_bufs[u] = buf_u
            if len(buf_u) > max_buf:
                max_buf = len(buf_u)
            if pair_visits_u > max_pair_visits:
                max_pair_visits = pair_visits_u

        # Exact s_r-stage direct-edge-only H(s_r, R_r) saturating sum-reduction (all-reduce)
        acc = [min(c_u, sat_cap) for c_u in local_counts]
        for coord_k in range(s_r):
            totals = list(acc)
            for delta in range(1, R_r):
                send_p = [[acc[u]] for u in range(P_r)]
                recv_p = net_red.exchange_coord_delta(coord_k, delta, send_p)
                for u in range(P_r):
                    totals[u] = min(sat_cap, totals[u] + recv_p[u][0])
            net_red.finish_stage()
            acc = totals
        if any(v != acc[0] for v in acc):
            raise ValueError("H(2, 4) saturating sum-reduction consensus mismatch")
        c_tot = acc[0]
        if c_tot > v_cap:
            return True, c_tot, [], max_buf, max_pair_visits, net_red.stages
        collected = sorted(pair for buf_u in local_bufs for pair in buf_u)
        return False, c_tot, collected, max_buf, max_pair_visits, net_red.stages

    # Exercise genuine distributed cap-triggered abort (verify_cap=3 < 4 matches -> saturating C_tot=4 -> abort, 0 pairs)
    aborted_cap3, ctot_cap3, matches_cap3, max_buf_cap3, pv_cap3, red_st_3 = hamming_merge_and_cap_reduce(
        2, 4, routed_A, routed_B, v_cap=3
    )
    if not (aborted_cap3 and ctot_cap3 == 4 and matches_cap3 == [] and max_buf_cap3 == 0 and pv_cap3 == 0 and red_st_3 == 2):
        raise ValueError(
            f"Distributed C_tot > verify_cap abort failed: aborted={aborted_cap3}, ctot={ctot_cap3}, pv={pv_cap3}"
        )
    # Exercise duplicate-heavy adversarial bucket (32 x 32 = 1,024 matching pairs at v_cap=3 -> strict 0 Cartesian visits!)
    dup_k = horner_p167_hash(planted_fp)
    dup_u = dup_k & (P - 1)
    dup_A = [[] for _ in range(P)]
    dup_B = [[] for _ in range(P)]
    dup_A[dup_u] = [pack_rec32(dup_k, 1000 + i, 1) for i in range(32)]
    dup_B[dup_u] = [pack_rec32(dup_k, 2000 + i, 1) for i in range(32)]
    ab_dup, ct_dup, m_dup, mb_dup, pv_dup, rs_dup = hamming_merge_and_cap_reduce(2, 4, dup_A, dup_B, v_cap=3)
    if not (ab_dup and ct_dup == 4 and m_dup == [] and mb_dup == 0 and pv_dup == 0 and rs_dup == 2):
        raise ValueError(f"Duplicate-heavy 32x32 merge failed early break: pv={pv_dup}, ct={ct_dup}")
    # Exercise exact non-aborting recovery at verify_cap=4 (all 4 planted pairs recovered, nonzero-w3 invalid b_j==0 excluded)
    aborted_cap4, ctot_cap4, all_matches, max_buf_cap4, pv_cap4, red_st_4 = hamming_merge_and_cap_reduce(
        2, 4, routed_A, routed_B, v_cap=4
    )
    expected_matches = sorted([
        (planted_k, idx_a_hi, 888),
        (planted_k, idx_a_hi, 889),
        (planted_k, 778, 888),
        (planted_k, 778, 889),
    ])
    if aborted_cap4 or ctot_cap4 != 4 or red_st_4 != 2 or max_buf_cap4 > 4 or pv_cap4 != 4 or all_matches != expected_matches:
        raise ValueError(f"H(2, 4) two-pointer merge mismatch at verify_cap=4: {all_matches}")

    # 3b. 0-hop node-local overlap-add & Step-2 length-B cyclic wrap processor alignment (P | B)
    B_4d = 4 * P
    S1_4d = 7 * B_4d
    for k in range(B_4d):
        if (S1_4d + k) % P != k % P or ((S1_4d - B_4d) + k) % P != k % P or (B_4d + k) % P != k % P:
            raise ValueError("Overlap-add / Step-2 cyclic-striping processor alignment violated")

    # 4. Embedded H(4, 2) subset H(2, 4) 608B BSGS Baby-Table Bitonic Sort + Top-Down E-Cube Binary Search
    m_gt = 2
    raw_gt = [(fp_vec12_to_words72([rng.randrange(BLS_P) for _ in range(12)]), 0, idx) for idx in range(P * m_gt)]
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
        "ntt_1d_bpc_linear_m": m,
        "ntt_1d_bpc_linear_stages": lin_stages,
        "ntt_1d_bpc_linear_elem_hops": lin_elem_hops,
        "ntt_1d_bpc_fused_x_shift_exact": True,
        "subtree_1swap_2d_bpc_stages": sub_stages,
        "subtree_1swap_2d_bpc_elem_hops": sub_hops,
        "subtree_1swap_2d_bpc_exact": True,
        "hamming_h24_bpc_stages": h24_stages,
        "hamming_h24_bpc_elem_hops": h24_hops,
        "hamming_h24_bpc_exact": True,
        "hamming_h14_subtree_bpc_exact": True,
        "hamming_h34_odd_2swap_bpc_stages": h34_stages,
        "hamming_h34_odd_2swap_bpc_elem_hops": h34_hops,
        "hamming_h34_odd_2swap_bpc_exact": True,
        "cyclic_shift_congestion_free": True,
        "hamming_h24_hist_scatter_p167_exact": True,
        "hamming_h24_route_stages": 2,
        "hamming_h24_records_per_list": P * m_rb,
        "hamming_h24_max_edge": max(max_edge_A, max_edge_B),
        "hamming_h24_overflow_abort_tested": True,
        "hamming_h24_ctot_matches": len(all_matches),
        "hamming_h24_ctot_cap_abort_tested": True,
        "ecube_bsearch_608b_hits": len(raw_gt),
        "ecube_bsearch_max_probes": max_probes,
        "hypercube_4d_exact": True,
    }
