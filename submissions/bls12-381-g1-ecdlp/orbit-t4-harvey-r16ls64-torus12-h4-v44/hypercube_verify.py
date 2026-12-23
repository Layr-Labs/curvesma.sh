"""Executable Higher-Radix Hamming Graph H(s, R), Architecture-Y Harvey BPC, & Single-List Routing Suite.

Verifies all distributed H(4, 4096)-architecture primitives scaled down to H(2, 4) (P = 16,
s = 2, R = 4, b = 2) and H(1, 4) (P_sub = 4) using ONLY strictly direct Hamming-graph edges
(two nodes adjacent iff they differ in exactly one b-bit coordinate):
  1. Direct 1D 7x122-bit Proth-2^84 CRT7 NTT (linear, cyclic, and fused X-shift) via BOTH:
       (a) H(2, 4) R-ary 2-Swap 3-Pass BPC routing (exact ((R-1)/R)*s*N element-hops across
           s = 2 R-ary swap stages per NTT, modeling H(4, 4096) with 4-coord BPC routing);
       (b) H(1, 4) Subtree-Localized 1-Swap 2-Pass BPC routing (exact ((R-1)/R)*N hops);
       (c) Architecture-Y Block-First 2-Swap Harvey CT-DIT / GS-DIF BPC across ALL 3 regimes
           (equal 3-pass B/2B/8B + prune_fwd_top=3, asymmetric 3-pass p1<p2, and 2-pass subtree),
           verifying bit-exact FWD+INV, exact H >= 4 on Pass 1 & Pass 2, bit-for-bit identical Pass-1
           & Pass-2 twiddle tables across B/2B/8B, per-node distinct twiddle counts <= budgeted counts,
           and 0-hop local 7B+B overlap-add;
       (d) Embedded 4D binary hypercube BPC + cyclic shift/reflection.
  2. Single-List 2-stage 6-wise P167_Proth hash + H(2, 4) Lockstep Histogram + Pointer-Scatter
     32B routing (1-factorization peer_k = u_k ^ delta, valid-bit sentinel filter, local LSD radix sort,
     early-terminated C(run, 2) equal-key self-collision scan, global C_tot <= verify_cap candidate
     accumulation + abort check, and forced cap_edge = 1 overflow).
  3. Node-0 local 288-pass 16-bit LSD radix sort + local binary search on 608B uncompressed
     per-candidate BSGS baby-table records.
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
    #     directly mirrors odd-coordinate subtree subcubes inside H(4, 4096)!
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

    # 3. 2-Stage 6-Wise P167_Proth Hash + H(2, 4) Lockstep Histogram & Pointer-Scatter 32B Routing
    #    Uses strictly direct H(2, 4) edges (R-1 = 3 lockstep 1-factorization rounds per coordinate),
    #    valid-bit b_j == 0 filter, C_tot <= verify_cap candidate accumulation + abort, and forced cap_edge overflow!
    a_comp_l = [sample_uniform_bounded(rng, P167_PRIME, 167, nonzero=False, r_max=SAMPLER_R_MAX) for _ in range(3)]
    hash_coeffs_l = [sample_uniform_bounded(rng, P167_PRIME, 167, nonzero=False, r_max=SAMPLER_R_MAX) for _ in range(6)]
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
    rb_init: List[List[Tuple[int, int, int, int]]] = [[] for _ in range(P)]
    # Plant 4 valid records sharing planted_k (C(4, 2) = 6 unordered distinct self-collision pairs)
    # plus 1 invalid sentinel (bit 255 == 0, nonzero upper word-3 index) that MUST be excluded!
    rb_init[0].append(pack_rec32(planted_k, idx_a_hi, 1))
    rb_init[5].append(pack_rec32(planted_k, 778, 1))
    rb_init[3].append(pack_rec32(planted_k, idx_b_inv, 0))
    rb_init[11].append(pack_rec32(planted_k, 888, 1))
    rb_init[12].append(pack_rec32(planted_k, 889, 1))
    for u in range(P):
        while len(rb_init[u]) < m_rb:
            rb_init[u].append(pack_rec32(horner_p167_hash(rng.randrange(BLS_P)), 10000 + u * 100 + len(rb_init[u]), 1))

    aborted_L, routed_L, max_edge_L = hamming_histogram_scatter_route(2, 4, rb_init, cap_node_h24, cap_edge_h24)
    if aborted_L:
        raise ValueError("H(2, 4) single-list lockstep Histogram/Scatter routing aborted unexpectedly")
    ovf_triggered, _, _ = hamming_histogram_scatter_route(2, 4, rb_init, cap_node_h24, 1)
    if not ovf_triggered:
        raise ValueError("Forced tight cap_edge=1 overflow abort check failed")

    def hamming_singlelist_scan_and_cap_reduce(
        s_r: int,
        R_r: int,
        r_list: List[List[Tuple[int, int, int, int]]],
        v_cap: int,
    ) -> Tuple[bool, int, List[Tuple[int, int, int]], int, int, int]:
        """Production-faithful distributed Phase-6 local LSD sort directly on routed single-list 4-word 32B records,
        early-terminated equal-key run self-collision scan (checking c_u > v_cap BEFORE entering C(run, 2) pair loops
        so per-node pair visits <= v_cap even on duplicate-heavy buckets!), s_r-stage direct-edge-only H(s_r, R_r)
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
            packed_u = [rec for rec in r_list[u] if (rec[3] >> 63) & 1]
            for rec32 in packed_u:
                k_u, _, v_u = unpack_rec32(rec32)
                if v_u != 1 or (k_u & (P_r - 1)) != u:
                    raise ValueError("H(2, 4) packed 32B final destination/valid mismatch")
            s_u, _ = lsd_radix16_rec32_rem(packed_u, dest_bits=dest_bits_r)
            ia = 0
            c_u = 0
            pair_visits_u = 0
            buf_u: List[Tuple[int, int, int]] = []
            while ia < len(s_u):
                ka = unpack_rec32(s_u[ia])[0]
                ja = ia + 1
                while ja < len(s_u) and unpack_rec32(s_u[ja])[0] == ka:
                    ja += 1
                run_len = ja - ia
                if run_len >= 2:
                    run_pairs = run_len * (run_len - 1) // 2
                    c_u = min(sat_cap, c_u + run_pairs)
                    if c_u > v_cap:
                        # Strict early termination BEFORE C(run, 2) pair loops: O(|L_u| + v_cap) worst-case work!
                        break
                    idxs = sorted(unpack_rec32(s_u[p_i])[1] for p_i in range(ia, ja))
                    for p1 in range(run_len):
                        for p2 in range(p1 + 1, run_len):
                            pair_visits_u += 1
                            buf_u.append((ka, idxs[p1], idxs[p2]))
                ia = ja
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

    # Exercise genuine distributed cap-triggered abort (verify_cap=5 < 6 self-pairs -> saturating C_tot=6 -> abort, 0 pairs)
    aborted_cap5, ctot_cap5, matches_cap5, max_buf_cap5, pv_cap5, red_st_5 = hamming_singlelist_scan_and_cap_reduce(
        2, 4, routed_L, v_cap=5
    )
    if not (aborted_cap5 and ctot_cap5 == 6 and matches_cap5 == [] and max_buf_cap5 == 0 and pv_cap5 == 0 and red_st_5 == 2):
        raise ValueError(
            f"Distributed C_tot > verify_cap abort failed: aborted={aborted_cap5}, ctot={ctot_cap5}, pv={pv_cap5}"
        )
    # Exercise duplicate-heavy adversarial bucket (64 duplicates -> C(64,2)=2,016 pairs at v_cap=5 -> strict 0 pair visits!)
    dup_k = horner_p167_hash(planted_fp)
    dup_u = dup_k & (P - 1)
    dup_L = [[] for _ in range(P)]
    dup_L[dup_u] = [pack_rec32(dup_k, 1000 + i, 1) for i in range(64)]
    ab_dup, ct_dup, m_dup, mb_dup, pv_dup, rs_dup = hamming_singlelist_scan_and_cap_reduce(2, 4, dup_L, v_cap=5)
    if not (ab_dup and ct_dup == 6 and m_dup == [] and mb_dup == 0 and pv_dup == 0 and rs_dup == 2):
        raise ValueError(f"Duplicate-heavy 64-way single-list scan failed early break: pv={pv_dup}, ct={ct_dup}")
    # Exercise exact non-aborting recovery at verify_cap=6 (all 6 planted unordered pairs recovered, invalid sentinel excluded!)
    aborted_cap6, ctot_cap6, all_matches, max_buf_cap6, pv_cap6, red_st_6 = hamming_singlelist_scan_and_cap_reduce(
        2, 4, routed_L, v_cap=6
    )
    planted_sorted = sorted([778, 888, 889, idx_a_hi])
    expected_matches = sorted(
        (planted_k, planted_sorted[p1], planted_sorted[p2])
        for p1 in range(4) for p2 in range(p1 + 1, 4)
    )
    if aborted_cap6 or ctot_cap6 != 6 or red_st_6 != 2 or max_buf_cap6 > 6 or pv_cap6 != 6 or all_matches != expected_matches:
        raise ValueError(f"H(2, 4) single-list scan mismatch at verify_cap=6: {all_matches}")

    # 3b. 0-hop node-local overlap-add & Step-2 length-B cyclic wrap processor alignment (P | B)
    B_4d = 4 * P
    S1_4d = 7 * B_4d
    for k in range(B_4d):
        if (S1_4d + k) % P != k % P or ((S1_4d - B_4d) + k) % P != k % P or (B_4d + k) % P != k % P:
            raise ValueError("Overlap-add / Step-2 cyclic-striping processor alignment violated")

    # 4. Node-0 Local 288-Pass LSD Radix Sort + Local Binary Search on 608B BSGS Baby Records
    raw_gt = [(fp_vec12_to_words72([rng.randrange(BLS_P) for _ in range(12)]), idx) for idx in range(32)]
    sorted_gt = _lsd_radix16_words(raw_gt, 72)
    for k_i in range(len(sorted_gt) - 1):
        if _cmp_words_msb(sorted_gt[k_i][0], sorted_gt[k_i + 1][0]) > 0:
            raise ValueError("Node-0 local 288-pass LSD radix sort order mismatch")
    for k72, orig_idx in raw_gt:
        found, val = _bsearch_words_msb(sorted_gt, k72)
        if not found or val != orig_idx:
            raise ValueError("Node-0 local 608B binary search miss")

    # 5. Executable Architecture-Y Block-First 2-Swap Harvey CT-DIT/GS-DIF BPC Proof (ALL 3 Regimes!):
    #    Verifies exact FWD+INV match vs reference CT-DIT, min_H >= 4 on Pass 1 & Pass 2, bit-for-bit identical
    #    Pass 1 & Pass 2 twiddle tables across B/2B/8B on all nodes, per-node distinct twiddle counts <= budgeted
    #    [2^p1, 2^p2, 2^k_loc], local prune_fwd_top=3 pure copy, and 0-hop local 7B+B overlap-add!
    q_by = 3 * (1 << 14) + 1  # 49153 = 3*2^14+1, prime with 2^14 two-adicity
    g_by = pow(next(gg for gg in range(2, 50) if pow(gg, (q_by - 1) // 2, q_by) != 1 and pow(gg, (q_by - 1) // 3, q_by) != 1), 3, q_by)

    def _bitrev_y(x: int, bits: int) -> int:
        rr = 0
        for _ in range(bits):
            rr = (rr << 1) | (x & 1)
            x >>= 1
        return rr

    def _ref_ct_dit_y(arr: List[int], root: int, qq: int) -> List[int]:
        nn = len(arr)
        ln = nn.bit_length() - 1
        xx = list(arr)
        for ss in range(ln):
            mm = 1 << ss
            hlf = nn >> (ss + 1)
            for bb in range(mm):
                ww = pow(root, (nn >> (ss + 1)) * _bitrev_y(bb, ss), qq)
                bs = bb * 2 * hlf
                for of in range(hlf):
                    u0, v0 = xx[bs + of], (xx[bs + of + hlf] * ww) % qq
                    xx[bs + of] = (u0 + v0) % qq
                    xx[bs + of + hlf] = (u0 - v0) % qq
        return xx

    def _ct_loc(loc: List[int], nn: int, kl: int, s0: int, ns: int, u_pref: int, root: int, qq: int, tw_out: List[int], pt: int = 0) -> int:
        mh_v = 1 << 30
        for ss in range(pt, ns):
            SS = s0 + ss
            mm, hlf = 1 << ss, 1 << (kl - 1 - ss)
            mh_v = min(mh_v, hlf)
            for blo in range(mm):
                ww = pow(root, (nn >> (SS + 1)) * _bitrev_y((u_pref << ss) | blo, SS), qq)
                tw_out.append(ww)
                bs = blo * 2 * hlf
                for of in range(hlf):
                    x0, x1 = loc[bs + of], (loc[bs + of + hlf] * ww) % qq
                    loc[bs + of], loc[bs + of + hlf] = (x0 + x1) % qq, (x0 - x1) % qq
        return mh_v

    def _gs_loc(loc: List[int], nn: int, kl: int, s0: int, ns: int, u_pref: int, rinv: int, qq: int) -> None:
        for ss in reversed(range(ns)):
            SS = s0 + ss
            mm, hlf = 1 << ss, 1 << (kl - 1 - ss)
            for blo in range(mm):
                ww = pow(rinv, (nn >> (SS + 1)) * _bitrev_y((u_pref << ss) | blo, SS), qq)
                bs = blo * 2 * hlf
                for of in range(hlf):
                    x0, x1 = loc[bs + of], loc[bs + of + hlf]
                    loc[bs + of], loc[bs + of + hlf] = (x0 + x1) % qq, ((x0 - x1) * ww) % qq

    def _run_arch_y(arr: List[int], dim_y: int, p1_y: int, p2_y: int, root: int, qq: int, pt: int = 0, k_anc: int = 0):
        nn = len(arr)
        ln = nn.bit_length() - 1
        pp, kl = 1 << dim_y, ln - dim_y
        rinv, invN = pow(root, -1, qq), pow(nn, -1, qq)
        if p2_y == 0:
            hb_y = kl - p1_y
            mp1, mhi = (1 << p1_y) - 1, (1 << hb_y) - 1
            nds = [[0] * (1 << kl) for _ in range(pp)]
            for ii in range(nn):
                nds[ii & mp1][(((ii >> kl) & mp1) << hb_y) | ((ii >> p1_y) & mhi)] = arr[ii]
            twl = [[[] for _ in range(pp)] for _ in range(2)]
            mh = [1 << 30, 1 << 30]
            for uu in range(pp):
                loc = nds[uu]
                if pt > 0:
                    bsz = 1 << (kl - pt)
                    if any(loc[xx] != 0 for xx in range(bsz, 1 << kl)):
                        raise ValueError("Arch-Y 2-pass prune support violated")
                    for cp in range(1, 1 << pt):
                        loc[cp * bsz: (cp + 1) * bsz] = loc[:bsz]
                mh[0] = min(mh[0], _ct_loc(loc, nn, kl, 0, p1_y, 0, root, qq, twl[0][uu], pt=pt))
            nxt = [[0] * (1 << kl) for _ in range(pp)]
            for uu in range(pp):
                for li in range(1 << kl):
                    nxt[li >> hb_y][((li & mhi) << p1_y) | uu] = nds[uu][li]
            nds = nxt
            for uu in range(pp):
                mh[1] = min(mh[1], _ct_loc(nds[uu], nn, kl, p1_y, kl, uu, root, qq, twl[1][uu]))
            fwd = [nds[uu][jf] for uu in range(pp) for jf in range(1 << kl)]
            for uu in range(pp):
                _gs_loc(nds[uu], nn, kl, p1_y, kl, uu, rinv, qq)
            nxt = [[0] * (1 << kl) for _ in range(pp)]
            for uh in range(pp):
                for li in range(1 << kl):
                    nxt[li & mp1][(uh << hb_y) | (li >> p1_y)] = nds[uh][li]
            nds = nxt
            for uu in range(pp):
                _gs_loc(nds[uu], nn, kl, 0, p1_y, 0, rinv, qq)
            inv, inv_u = [0] * nn, [0] * nn
            for jl in range(pp):
                for li in range(1 << kl):
                    idx_o = ((li >> hb_y) << kl) | ((li & mhi) << p1_y) | jl
                    inv[idx_o], inv_u[idx_o] = (nds[jl][li] * invN) % qq, jl
            return fwd, inv, inv_u, twl, mh

        # 3-pass Arch-Y: Unified B-Anchored u_ref(i) (k_anc = k_B in Regime A, 0-hop across B/2B/8B) + Stationary-uhf Swap 3
        if k_anc <= 0:
            k_anc = kl
        pad_b, rem_b, hi1_b = p2_y - p1_y, kl - p2_y, kl - p1_y
        d_ex, lo_rem = kl - k_anc, k_anc - p2_y
        if pad_b > 0 and d_ex != 0:
            raise ValueError("k_anc anchor applies to equal-split full-machine Regime A")
        mp1, mp2, mpad, mrem = (1 << p1_y) - 1, (1 << p2_y) - 1, (1 << pad_b) - 1, (1 << rem_b) - 1
        m_lore, m_ex = (1 << lo_rem) - 1, (1 << d_ex) - 1
        nds = [[0] * (1 << kl) for _ in range(pp)]
        for ii in range(nn):
            j_mid, j_pad, j_lore = ii & mp1, (ii >> p1_y) & mpad, (ii >> p2_y) & m_lore
            u_lo_b, ex_b, u_hi = (ii >> k_anc) & mp2, (ii >> (k_anc + p2_y)) & m_ex, (ii >> (kl + p2_y)) & mp1
            nds[(j_mid << p2_y) | u_lo_b][(u_hi << hi1_b) | (j_pad << rem_b) | (ex_b << lo_rem) | j_lore] = arr[ii]
        twl = [[[] for _ in range(pp)] for _ in range(3)]
        mh = [1 << 30, 1 << 30, 1 << 30]
        for uu in range(pp):
            loc = nds[uu]
            if pt > 0:
                bsz = 1 << (kl - pt)
                if any(loc[xx] != 0 for xx in range(bsz, 1 << kl)):
                    raise ValueError("Arch-Y 3-pass prune support violated")
                for cp in range(1, 1 << pt):
                    loc[cp * bsz: (cp + 1) * bsz] = loc[:bsz]
            mh[0] = min(mh[0], _ct_loc(loc, nn, kl, 0, p1_y, 0, root, qq, twl[0][uu], pt=pt))
        # Swap 2: low p2_y proc bits u_lo_b <-> top p2_y local bits; RX inserts u_lo_b between ex_b and j_lore
        nxt = [[0] * (1 << kl) for _ in range(pp)]
        for uu in range(pp):
            j_mid, u_lo_b = (uu >> p2_y) & mp1, uu & mp2
            for li in range(1 << kl):
                u_new = (j_mid << p2_y) | (li >> rem_b)
                if ((uu ^ u_new) >> p2_y) != 0:
                    raise ValueError("Arch-Y Swap 2 touched bits outside low p2_y coords")
                nxt[u_new][(((li >> lo_rem) & m_ex) << (p2_y + lo_rem)) | (u_lo_b << lo_rem) | (li & m_lore)] = nds[uu][li]
        nds = nxt
        for uu in range(pp):
            mh[1] = min(mh[1], _ct_loc(nds[uu], nn, kl, p1_y, p2_y, (uu >> pad_b) & mp1, root, qq, twl[1][uu]))
        # Swap 3 (Stationary-uhf): keep uhf fixed in proc bits [p2_y-1..pad_b], swap j_mid & j_pad in place with ulf
        nxt = [[0] * (1 << kl) for _ in range(pp)]
        for uu in range(pp):
            j_mid, uhf, j_pad = (uu >> p2_y) & mp1, (uu >> pad_b) & mp1, uu & mpad
            for li in range(1 << kl):
                ulf = li >> rem_b
                u_new = ((ulf >> pad_b) << p2_y) | (uhf << pad_b) | (ulf & mpad)
                if (((uu ^ u_new) >> pad_b) & mp1) != 0:
                    raise ValueError("Arch-Y Swap 3 moved stationary uhf bits")
                nxt[u_new][((li & mrem) << p2_y) | (j_pad << p1_y) | j_mid] = nds[uu][li]
        nds = nxt
        for uu in range(pp):
            uhf, ulf = (uu >> pad_b) & mp1, (((uu >> p2_y) & mp1) << pad_b) | (uu & mpad)
            mh[2] = min(mh[2], _ct_loc(nds[uu], nn, kl, p1_y + p2_y, kl, (uhf << p2_y) | ulf, root, qq, twl[2][uu]))
        fwd = [0] * nn
        for uu in range(pp):
            uhf, ulf = (uu >> pad_b) & mp1, (((uu >> p2_y) & mp1) << pad_b) | (uu & mpad)
            g_base = (uhf << (p2_y + kl)) | (ulf << kl)
            for jf in range(1 << kl):
                fwd[g_base | jf] = nds[uu][jf]
        for uu in range(pp):
            uhf, ulf = (uu >> pad_b) & mp1, (((uu >> p2_y) & mp1) << pad_b) | (uu & mpad)
            _gs_loc(nds[uu], nn, kl, p1_y + p2_y, kl, (uhf << p2_y) | ulf, rinv, qq)
        nxt = [[0] * (1 << kl) for _ in range(pp)]
        for uu in range(pp):
            uhf, ulf = (uu >> pad_b) & mp1, (((uu >> p2_y) & mp1) << pad_b) | (uu & mpad)
            for li in range(1 << kl):
                u_new = ((li & mp1) << p2_y) | (uhf << pad_b) | ((li >> p1_y) & mpad)
                if (((uu ^ u_new) >> pad_b) & mp1) != 0:
                    raise ValueError("Arch-Y inv Swap 3 moved stationary uhf bits")
                nxt[u_new][(ulf << rem_b) | (li >> p2_y)] = nds[uu][li]
        nds = nxt
        for uu in range(pp):
            _gs_loc(nds[uu], nn, kl, p1_y, p2_y, (uu >> pad_b) & mp1, rinv, qq)
        # Reverse Swap 2: lands directly back in Unified B-Anchored u_ref(i) with 0 inter-length hops
        nxt = [[0] * (1 << kl) for _ in range(pp)]
        for uu in range(pp):
            j_mid, tp2 = (uu >> p2_y) & mp1, uu & mp2
            for li in range(1 << kl):
                u_new = (j_mid << p2_y) | ((li >> lo_rem) & mp2)
                if ((uu ^ u_new) >> p2_y) != 0:
                    raise ValueError("Arch-Y inv Swap 2 touched bits outside low p2_y coords")
                nxt[u_new][(tp2 << rem_b) | (((li >> (p2_y + lo_rem)) & m_ex) << lo_rem) | (li & m_lore)] = nds[uu][li]
        nds = nxt
        for uu in range(pp):
            _gs_loc(nds[uu], nn, kl, 0, p1_y, 0, rinv, qq)
        inv, inv_u = [0] * nn, [0] * nn
        for uu in range(pp):
            j_mid, u_lo_b = (uu >> p2_y) & mp1, uu & mp2
            for li in range(1 << kl):
                idx_o = ((li >> hi1_b) << (kl + p2_y)) | (((li >> lo_rem) & m_ex) << (k_anc + p2_y)) | (u_lo_b << k_anc) | ((li & m_lore) << p2_y) | (((li >> rem_b) & mpad) << p1_y) | j_mid
                inv[idx_o], inv_u[idx_o] = (nds[uu][li] * invN) % qq, uu
        return fwd, inv, inv_u, twl, mh

    # Regime A: Unified B-Anchored equal 3-pass (dim=6, p1=3, p2=3, k_anc=5) across B=2^11, 2B=2^12, 8B=2^14 & 8B_p3!
    tw_arch_y, inv_u_y = {}, {}
    for nm, lny, pty in (("B", 11, 0), ("2B", 12, 0), ("8B", 14, 0), ("8B_p3", 14, 3)):
        ny = 1 << lny
        ry = pow(g_by, 1 << (14 - lny), q_by)
        ay = ([rng.randrange(q_by) for _ in range(ny >> pty)] + [0] * (ny - (ny >> pty))) if pty else [rng.randrange(q_by) for _ in range(ny)]
        fy, iy, iuy, ty, mhy = _run_arch_y(ay, 6, 3, 3, ry, q_by, pt=pty, k_anc=5)
        if fy != _ref_ct_dit_y(ay, ry, q_by) or iy != ay:
            raise ValueError(f"Arch-Y Regime A mismatch for {nm}")
        if not (mhy[0] >= 4 and mhy[1] >= 4 and mhy[2] == 1):
            raise ValueError(f"Arch-Y Regime A min_H violated for {nm}: {mhy}")
        for pp_i, b_lim in enumerate((1 << 3, 1 << 3, 1 << (lny - 6))):
            if max(len(set(u_tw)) for u_tw in ty[pp_i]) > b_lim:
                raise ValueError(f"Arch-Y Regime A distinct twiddles exceed budget on pass {pp_i}")
        tw_arch_y[nm], inv_u_y[nm] = ty, iuy
    # Non-tautological 0-hop alignment check: post-inverse proc ownership matches u_ref(i) across B/2B/8B and 7B+B!
    for ii in range(1 << 11):
        u_ref = ((ii & 7) << 3) | ((ii >> 5) & 7)
        if not (inv_u_y["B"][ii] == inv_u_y["2B"][ii] == inv_u_y["8B"][ii] == inv_u_y["8B_p3"][ii] == inv_u_y["8B"][ii + 7 * 2048] == u_ref):
            raise ValueError(f"Unified B-anchored 0-hop B/2B/8B/7B+B alignment violated at i={ii}")
    for ii in range(1 << 12):
        if inv_u_y["2B"][ii] != inv_u_y["8B"][ii]:
            raise ValueError(f"Unified B-anchored 0-hop 2B/8B alignment violated at i={ii}")
    if not (tw_arch_y["B"][0] == tw_arch_y["2B"][0] == tw_arch_y["8B"][0]
            and tw_arch_y["B"][1] == tw_arch_y["2B"][1] == tw_arch_y["8B"][1]
            and tw_arch_y["8B_p3"][1] == tw_arch_y["8B"][1]
            and tw_arch_y["8B_p3"][2] == tw_arch_y["8B"][2]):
        raise ValueError("Arch-Y Pass-1/Pass-2 identical-table invariant failed across B/2B/8B")
    # Regime B: asymmetric 3-pass (dim=5, p1=2 < p2=3, k_loc=5 -> log_N=10, stationary-uhf Swap 3)
    a_rb = [rng.randrange(q_by) for _ in range(1 << 10)]
    r_rb = pow(g_by, 1 << 4, q_by)
    f_rb, i_rb, _, _, mh_rb = _run_arch_y(a_rb, 5, 2, 3, r_rb, q_by)
    if f_rb != _ref_ct_dit_y(a_rb, r_rb, q_by) or i_rb != a_rb or mh_rb != [8, 4, 1]:
        raise ValueError("Arch-Y Regime B asymmetric 3-pass failed")
    # Regime C: subtree 2-pass (dim=3, p1=3, p2=0, k_loc=5 -> log_N=8, prune_fwd_top=1)
    a_rc = [rng.randrange(q_by) for _ in range(1 << 7)] + [0] * (1 << 7)
    r_rc = pow(g_by, 1 << 6, q_by)
    f_rc, i_rc, _, _, mh_rc = _run_arch_y(a_rc, 3, 3, 0, r_rc, q_by, pt=1)
    if f_rc != _ref_ct_dit_y(a_rc, r_rc, q_by) or i_rc != a_rc or mh_rc != [4, 1]:
        raise ValueError("Arch-Y Regime C 2-pass subtree failed")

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
        "arch_y_harvey_bpc_3regime_exact": True,
        "cyclic_shift_congestion_free": True,
        "hamming_h24_hist_scatter_p167_exact": True,
        "hamming_h24_route_stages": 2,
        "hamming_h24_records_single_list": P * m_rb,
        "hamming_h24_max_edge": max_edge_L,
        "hamming_h24_overflow_abort_tested": True,
        "hamming_h24_ctot_matches": len(all_matches),
        "hamming_h24_ctot_cap_abort_tested": True,
        "node0_local_radix608_bsearch_hits": len(raw_gt),
        "hypercube_4d_exact": True,
    }
