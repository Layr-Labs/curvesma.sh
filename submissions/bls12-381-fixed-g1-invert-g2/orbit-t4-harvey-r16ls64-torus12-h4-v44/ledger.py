"""Analytical scalar ARMv8.7-A (+ls64) expected-work ledger, exact 6-phase progressive Bounded-BS RAM
schedule, Architecture-Y Block-First 2-Swap Harvey BPC twiddle schedule, and no-LS64 / eta sensitivity
evaluator for BLS12-381 (orbit-t4-harvey-r16ls64-torus12-h4-v44) on a P = 2^48-processor 48-bit-VA H(4, 4096) network.

Combines all 40 statically opcode-audited and dynamically bit-exact verified scalar ARMv8.7-A (+ls64)
kernels across 12 .s files with:
  - Harvey k-invariant block-twiddle SOA 4-way R16/R8 NTT + Architecture-Y Block-First 2-Swap BPC Twiddles
  - Even-Frequency Cached-DFT (B->2B->4B->7B) + Lazy Stride-8 Cached-DFT Block-Newton (c = 8)
  - Precomputed-Shoup I_0..I_7 (18 Ir +ls64 Shoup-PW, 35 Ir +ls64 Precomp, 9 Ir +ls64 Slice-Add mod 2q)
  - Bostan-Lecerf-Schost TMVP Remainder Updates R_{k+1} = (R_k E_8 + C_{final,k} D) mod (X^B - 1)
  - Constructive Bounded-Buffer Bentley-Saxe (MERGE_CAP_U = 32) across K = 51 checkpoints
  - Uniform Exponential H-SC (eta = 19/20 = 0.95) + Anti-Snipe 128-bit FIX-U gate (p_succ >= 0.390000001)."""
from __future__ import annotations

from dataclasses import dataclass
from fractions import Fraction
from functools import lru_cache
import math
from typing import Dict, List, Tuple

from ledger_prob import *  # noqa: F401,F403


# =============================================================================
# 3. Literal P = 2^48-Processor ARMv8.7-A (+ls64) H(4, 4096) Hamming Profile
# =============================================================================
@dataclass(frozen=True)
class HammingH4HarveyLS64Profile:
    hamming_s: int = 4
    hamming_R: int = 4096
    hamming_b: int = 12
    hypercube_dim: int = 48
    va_limit_bits: int = 48
    local_ntt_log2_elems: int = 31
    edge_ring_bytes: int = 65536        # 64 KiB shared-RAM double-buffered window/edge (1.00 GiB/node)
    cap_node_pct: int = CAP_NODE_PCT
    cap_edge_pct: int = CAP_EDGE_PCT
    cap_edge_floor: int = CAP_EDGE_FLOOR
    merge_cap_u: int = MERGE_CAP_U
    k_primes: int = 7
    two_adicity: int = 84
    os_mult: int = 8
    c_chunks: int = 8                   # Lazy Stride-8 Cached-DFT Block-Newton c = 8 (I_0 upfront, I_1@2, I_2..3@3, I_4..7+E_8@5)
    super_leaf_leaves: int = 341
    rec_bytes: int = 32
    fp_bytes: int = 64
    gt_rec_bytes: int = 608
    radix_passes_rem: int = 3
    radix_passes_gt: int = 288
    n_global_barriers: int = 90000      # Explicit 4-stage H(4, 4096) butterfly barriers across all 51 checkpoints
    ir_gate: int = IR_GATE

    # Audited native scalar ARMv8.7-A (+ls64) instruction bounds (all 40 kernels across 12 .s files):
    hop_num: int = 17                   # _bulk_copy_512b_ls64_asm: 34 insns / 64 words = 17/32 one-way -> 17/16 TX+RX
    hop_den: int = 16
    ir_copy_32b_local: int = 3          # _bulk_copy_512b_ls64_asm: 34 / 16 recs = 2.125 -> 3 Ir/rec one-way memcpy
    ir_hop_barrier: int = 25
    ir_bpc_stage_oh: int = 1

    # Harvey k-invariant block-twiddle SOA 4-way R16 & R8 kernels (strictly >= measured dynamic Ir!):
    ir_r16_mid_per16: int = 633         # _r16_{ct,gs}_ls64_asm: 2530/4 = 632.50 -> 633 Ir/16
    ir_r16_b0_per16: int = 396          # _r16_{ct,gs}_b0_ls64_asm: 1583/4 = 395.75 -> 396 Ir/16 (<64q!)
    ir_r16_l0sc_per16: int = 644        # _r16_{ct,gs}_l0sc_ls64_asm: 2575/4 = 643.75 -> 644 Ir/16
    ir_r16_h1_mid_per16: int = 703      # _r16_{ct_h1_mid,gs_h1}_ls64_asm: 703 Ir/16
    ir_r16_h1_exit_per16: int = 783     # _r16_ct_h1_ls64_asm (<2q exit): 783 Ir/16
    ir_r8_mid_per8: int = 243           # _r8_{ct,gs}_ls64_asm: 971/4 = 242.75 -> 243 Ir/8
    ir_r8_b0_per8: int = 130            # _r8_{ct,gs}_b0_ls64_asm: 520/4 = 130.00 -> 130 Ir/8
    ir_r8_h1_mid_per8: int = 275        # _r8_{ct_h1_mid,gs_h1}_ls64_asm: 275 Ir/8
    ir_r8_h1_exit_per8: int = 315       # _r8_ct_h1_ls64_asm (<2q exit): 315 Ir/8
    ir_blk_geom_per16: int = 3
    ir_blk_geom_per8: int = 3
    ir_call_proepi: int = 60
    ir_bfly_r4_equiv_122: int = 29
    ir_bfly_r2_122: int = 38
    ir_pruned_copy_elem: int = 2        # _pruned_copy_ls64_asm: 1.25 -> 2 Ir/out-elem
    ir_exit_red4_elem: int = 4          # 4-insn red4 on final SOA4 forward pass (<2q)

    # Audited pointwise, Shoup-PW/Precomp, CRT7, hash, radix, and Bounded-BS merge-scan kernels:
    ir_pw_mul_122: int = 29             # _pw_mul_122_ls64_asm: 29.00 Ir/elem
    ir_pw_mul_shoup_122: int = 18       # _pw_mul_shoup_122_ls64_asm: 17.50 -> 18 Ir/elem ([0,64q)*[0,q)->[0,4q))
    ir_shoup_precomp_122: int = 35      # _shoup_precomp_122_ls64_asm: 34.00 -> 35 Ir/elem ([0,2q)->(w,wp))
    ir_shoup_slice_add_mod2q: int = 9   # _vec_add_shoup32_mod2q_ls64_asm: 8.25 -> 9 Ir/elem ([0,2q)+[0,2q)->[0,2q))
    ir_pw_ratmerge_direct: int = 50     # _pw_ratmerge_direct_ls64_asm: 49.50 -> 50 Ir/elem (<1.5q)
    ir_res_overlap_add_red: int = 12    # _res_overlap_add_red_ls64_asm: 11.75 -> 12 Ir/elem ([0,64q)^2->[0,4q))
    ir_fwd_modq7: int = 356             # _fwd_modq7_loop_ls64_asm: 356.00 Ir/elem (ld64b F_p)
    ir_crt7_modp: int = 511             # _explicit_crt7_fast_ls64_asm: 511.00 Ir/elem ([0,64q)^7)
    ir_crt7_hash_pack32: int = 898      # _crt7_hash_p167_k6_pack32_ls64_asm: 898.00 Ir/elem
    ir_hash_pack32: int = 391           # _hash_p167_k6_pack32_loop_asm: 391.00 Ir/elem
    ir_fp_addsub: int = 60
    ir_fp_mul: int = 383                # Pinned blst_fp_mul = 383 Ir (COST_MODEL.md)
    ir_scalar_mul_r: int = 350
    ir_scalar_inv_r: int = 180000
    ir_gt_mul: int = 22996              # Pinned blst_fp12_mul = 22,996 Ir (COST_MODEL.md)
    ir_frob: int = 15000
    ir_gt_exp: int = 322000             # Fixed-base Win17 255-bit exp: 14 * 22,996 = 321,944 -> 322,000 Ir
    ir_gt_exp_var: int = 11750000
    ir_orbit_leaf: int = 72000          # Tower-Torus12 deg-12 orbit leaf (156*383=59,748 + ~11K adds <= 72K Ir)
    ir_win17_tbl_node: int = 90500000000
    ir_shoup_twid_build: int = 56       # _shoup_twid_build_loop_asm: 56 Ir/entry
    ir_twid_layer_init: int = 200000
    ir_part_32b: int = 16               # _part_32b_s{0..3}_hist_scatter_asm: 16.00 Ir/rec on all 4 stages
    ir_radix32_local: int = 18          # 3-pass 48b local radix: 17+17+19 = 53 <= 3*18 = 54 Ir/rec
    ir_radix608_local: int = 800
    ir_merge_2way_32b: int = 12         # _merge_2way_32b_asm: 11.00 wc (100% w1 ties) -> 12 Ir/rec
    ir_merge_scan32: int = 16           # _merge_scan32_asm: 12..14 wc + <0.12 scan <= 16 Ir/rec
    ir_merge_sorted_scan32: int = 20    # _merge_sorted_scan32_asm: 17.00 wc (100% w1 ties) + <0.12 scan <= 20 Ir/rec
    ir_merge_scan32_ro: int = 12        # _merge_scan32_ro_asm: 9.50 wc (100% w1 ties) + <0.12 scan <= 12 Ir/rec
    ir_bsearch_608b: int = 600
    ir_tbl_rec_build: int = 500
    ir_setup_val_final: int = 160000000

    def hop_ir_words(self, n_words: int) -> int:
        return (n_words * self.hop_num + self.hop_den - 1) // self.hop_den

    def hop_ir_122b(self, n_elems: int) -> int:
        return self.hop_ir_words(2 * n_elems)

    def hop_ir_32b(self, n_recs: int) -> int:
        return self.hop_ir_words(4 * n_recs)

    def hop_ir_64b(self, n_fp: int) -> int:
        return self.hop_ir_words(8 * n_fp)


PROF_H4 = HammingH4HarveyLS64Profile()
PROF_H4_NOLS64_1WAY = HammingH4HarveyLS64Profile(
    hop_num=21, hop_den=10, ir_copy_32b_local=5,
    ir_r16_mid_per16=676, ir_r16_b0_per16=440, ir_r16_l0sc_per16=688,
    ir_r8_mid_per8=256, ir_r8_b0_per8=144,
    ir_pruned_copy_elem=5, ir_pw_mul_122=32, ir_pw_mul_shoup_122=25, ir_shoup_precomp_122=42,
    ir_shoup_slice_add_mod2q=12, ir_pw_ratmerge_direct=52, ir_res_overlap_add_red=15, ir_fwd_modq7=358,
)
PROF_H4_NOLS64_NAIVE = HammingH4HarveyLS64Profile(
    hop_num=21, hop_den=10, ir_copy_32b_local=5,
    ir_r16_mid_per16=722, ir_r16_b0_per16=485, ir_r16_l0sc_per16=733,
    ir_r8_mid_per8=275, ir_r8_b0_per8=163,
    ir_pruned_copy_elem=5, ir_pw_mul_122=32, ir_pw_mul_shoup_122=25, ir_shoup_precomp_122=42,
    ir_shoup_slice_add_mod2q=12, ir_pw_ratmerge_direct=52, ir_res_overlap_add_red=15, ir_fwd_modq7=359,
)
PROF_H6 = PROF_H4


# =============================================================================
# 4. Exact Direct 1D Harvey R16/R8 NTT & Subtree-Localized H(4, 4096) BPC
# =============================================================================
def pass_radix_decomp(stages: int, max_r16: bool = True) -> Tuple[int, int, int, int]:
    if stages <= 0:
        return (0, 0, 0, 0)
    if stages == 1:
        return (0, 0, 0, 1)
    if stages == 2:
        return (0, 0, 1, 0)
    if stages == 3:
        return (1, 0, 0, 0)
    if stages == 4:
        return (0, 1, 0, 0)
    if stages == 5:
        return (1, 0, 1, 0)
    if max_r16:
        rem = stages % 4
        if rem == 0:
            return (0, stages // 4, 0, 0)
        if rem == 3:
            return (1, (stages - 3) // 4, 0, 0)
        if rem == 2:
            return (2, (stages - 6) // 4, 0, 0)
        return (3, (stages - 9) // 4, 0, 0)
    rem = stages % 3
    if rem == 0:
        return (stages // 3, 0, 0, 0)
    if rem == 1:
        return ((stages - 4) // 3, 1, 0, 0)
    return ((stages - 8) // 3, 2, 0, 0)


def _bpc_pass_stages(log_N: int, subcube_dim: int, hamming_b: int) -> List[int]:
    """Architecture-Y Block-First 2-Swap Harvey BPC pass stage schedule:
      - subcube_dim == 0: [log_N] (purely local)
      - 1 <= subcube_dim <= k_loc: [subcube_dim, k_loc] (1-swap 2-pass; H >= 2^(k_loc - sd) on Pass 1)
      - subcube_dim > k_loc: [p1, p2, k_loc] with p2 = 2*hamming_b = 24 and p1 = subcube_dim - p2 <= p2
        (2-swap 3-pass; H >= 2^(k_loc - 24) >= 128 >= 4 on BOTH Pass 1 and Pass 2; H = 1 ONLY on Pass 3!)."""
    if subcube_dim == 0:
        return [log_N]
    k_loc = log_N - subcube_dim
    if k_loc < 1:
        raise ValueError(f"k_loc={k_loc} < 1 for log_N={log_N}, subcube_dim={subcube_dim}")
    if subcube_dim <= k_loc:
        return [subcube_dim, k_loc]
    p2 = 2 * hamming_b  # 24 bits (2 full Hamming coordinates)
    p1 = subcube_dim - p2
    if p1 < 1 or p1 > p2 or k_loc < p2 + 2:
        raise ValueError(f"Architecture-Y 2-Swap BPC infeasible: k_loc={k_loc}, p1={p1}, p2={p2}")
    return [p1, p2, k_loc]


@lru_cache(maxsize=None)
def ntt_1d_cost(
    N: int,
    prof: HammingH4HarveyLS64Profile,
    subcube_dim: int = -1,
    is_inv: bool = False,
    prune_fwd_top: int = 0,
    fused_scale: bool = False,
    exit_2q: bool = False,
) -> Tuple[int, int]:
    """Exact integer Ir cost (compute_ir, route_ir) of ONE direct 1D Architecture-Y Block-First
    2-Swap Harvey SOA 4-way R16/R8 NTT of length N = 2^m <= 2^84 across `subcube_dim` dims of H(4, 4096)."""
    if not (N >= 2 and (N & (N - 1)) == 0):
        raise ValueError("1D NTT length must be power of two >= 2")
    if prune_fwd_top > 0 and is_inv:
        raise ValueError("prune_fwd_top applies strictly to forward zero-padded CT-DIT")
    log_N = N.bit_length() - 1
    if log_N > prof.two_adicity:
        raise ValueError("1D NTT length exceeds 2^84 two-adicity")

    if subcube_dim < 0:
        subcube_dim = 0 if log_N <= prof.local_ntt_log2_elems else min(prof.hypercube_dim, log_N - prof.local_ntt_log2_elems)
        if log_N >= prof.hypercube_dim + (prof.hypercube_dim // 2):
            subcube_dim = prof.hypercube_dim

    stages = _bpc_pass_stages(log_N, subcube_dim, prof.hamming_b)
    k_loc = log_N - subcube_dim
    R = prof.hamming_R
    if subcube_dim == 0:
        route_ir = 0
    elif len(stages) == 2 or stages[0] == stages[1]:
        # 1-swap (2-pass) or equal-split 2-swap (sd == 48: p1 == p2 == 24 -> exact 4 full Hamming coords!)
        full_coords = subcube_dim // prof.hamming_b
        rem_bits = subcube_dim % prof.hamming_b
        route_ir = full_coords * (prof.hop_ir_122b(N * (R - 1) // R) + N * prof.ir_bpc_stage_oh)
        if rem_bits > 0:
            R_sub = 1 << rem_bits
            route_ir += prof.hop_ir_122b(N * (R_sub - 1) // R_sub) + N * prof.ir_bpc_stage_oh
    else:
        # Asymmetric 3-pass (32 <= sd < 48, p1 < p2 = 24): Swap 2 uses 2 full coords; Swap 3 touches
        # ceil(p1/b) coords for j_mid + ceil((p2-p1)/b) coords for j_pad (conservatively billed as full coords).
        p1, p2 = stages[0], stages[1]
        n_coords_s23 = 2 + ceil_div(p1, prof.hamming_b) + ceil_div(p2 - p1, prof.hamming_b)
        route_ir = n_coords_s23 * (prof.hop_ir_122b(N * (R - 1) // R) + N * prof.ir_bpc_stage_oh)

    n_active_procs = 1 << subcube_dim
    use_r16 = (prof.ir_r16_mid_per16 * 3 < prof.ir_r8_mid_per8 * 8)
    bfly_ir = 0
    for idx, st in enumerate(stages):
        eff_st = st
        if not is_inv and idx == 0 and prune_fwd_top > 0:
            if st < prune_fwd_top:
                raise ValueError("prune_fwd_top exceeds Pass-1 stages")
            eff_st = st - prune_fwd_top
            bfly_ir += ((1 << prune_fwd_top) - 1) * (N >> prune_fwd_top) * prof.ir_pruned_copy_elem
        a, b, r4, r2 = pass_radix_decomp(eff_st, max_r16=use_r16)
        if b > 0:
            bfly_ir += (N // 16) * (b * prof.ir_r16_mid_per16 + prof.ir_blk_geom_per16) + n_active_procs * b * prof.ir_call_proepi
        if a > 0:
            bfly_ir += (N // 8) * (a * prof.ir_r8_mid_per8 + prof.ir_blk_geom_per8) + n_active_procs * a * prof.ir_call_proepi
        if r4 > 0:
            bfly_ir += (N // 2) * (2 * prof.ir_bfly_r4_equiv_122)
        if r2 > 0:
            bfly_ir += (N // 2) * prof.ir_bfly_r2_122

        if idx == 0 and (is_inv or prune_fwd_top == 0):
            if b > 0:
                bfly_ir -= (N // 16) * (prof.ir_r16_mid_per16 - prof.ir_r16_b0_per16)
            elif a > 0:
                bfly_ir -= (N // 8) * (prof.ir_r8_mid_per8 - prof.ir_r8_b0_per8)

        # In Architecture-Y Block-First BPC:
        #   - On non-final passes (Pass 1 & Pass 2), min_H = 2^(k_loc - st); SOA4 requires H >= 4 (k_loc - st >= 2).
        #     For all 3-pass transforms (k_loc >= 31, p1 <= p2 = 24), min_H >= 128 >= 4 (ZERO H=1 surcharge!).
        #     For 2-pass subtree transforms with sd in {30, 31}, k_loc - st < 2 -> honestly bill H = 1.
        #   - On the final pass (idx == len(stages) - 1), min_H = 1 -> ALWAYS bill H = 1 (and exit_2q if requested).
        is_last = (idx == len(stages) - 1)
        needs_h1 = is_last or (k_loc - st < 2)
        if needs_h1:
            use_h1_exit = (not is_inv and is_last and exit_2q)
            if b > 0 and a == 0:
                h1_cost = prof.ir_r16_h1_exit_per16 if use_h1_exit else prof.ir_r16_h1_mid_per16
                bfly_ir += (N // 16) * max(0, h1_cost - prof.ir_r16_mid_per16)
            elif a > 0:
                h1_cost = prof.ir_r8_h1_exit_per8 if use_h1_exit else prof.ir_r8_h1_mid_per8
                bfly_ir += (N // 8) * max(0, h1_cost - prof.ir_r8_mid_per8)
            elif use_h1_exit:
                bfly_ir += N * prof.ir_exit_red4_elem

    if fused_scale:
        if N >= 4096:
            bfly_ir += (N // 16) * (prof.ir_r16_l0sc_per16 - prof.ir_r16_mid_per16)
        else:
            bfly_ir += N * prof.ir_pw_mul_122
    return bfly_ir, route_ir


@lru_cache(maxsize=None)
def poly_merge_cost(op_len: int, prof: HammingH4HarveyLS64Profile, subcube_dim: int) -> Tuple[int, int]:
    """Direct rational merge with Time-Domain Cyclic Shift Elimination + Palindromic Half-Size DFT."""
    grid = 2 * ceil_pow2(op_len)
    H = grid // 2
    log_H = H.bit_length() - 1
    sd_h = max(0, min(prof.hypercube_dim, log_H - prof.local_ntt_log2_elems))

    cf_f, rf_f = ntt_1d_cost(grid, prof, subcube_dim=subcube_dim, is_inv=False, prune_fwd_top=1, exit_2q=True)
    cf_in, rf_in = ntt_1d_cost(grid, prof, subcube_dim=subcube_dim, is_inv=True, fused_scale=True)
    cf_fh, rf_fh = ntt_1d_cost(H, prof, subcube_dim=sd_h, is_inv=False, prune_fwd_top=0, exit_2q=True)
    cf_ih, rf_ih = ntt_1d_cost(H, prof, subcube_dim=sd_h, is_inv=True, fused_scale=True)

    s_sub = ceil_div(sd_h, prof.hamming_b) if sd_h > 0 else 0
    s_grid = ceil_div(subcube_dim, prof.hamming_b) if subcube_dim > 0 else 0
    refl_h = prof.hop_ir_122b(s_sub * H)
    # Include explicit Architecture-Y inter-level F_p layout realignment (2 * s_grid hops of output N_out, D_out)
    layout_align = 2 * prof.hop_ir_64b(s_grid * grid) if s_grid > 0 else 0
    r_extra = prof.k_primes * (10 * refl_h) + layout_align
    c_extra = prof.k_primes * (2 * (H * 8 + (H // 2) * 28) + (H // 2) * 28 + H * 8)

    comp_ntt = (
        prof.k_primes * (2 * cf_f + 2 * cf_fh + cf_in + cf_ih + grid * prof.ir_pw_ratmerge_direct + H * prof.ir_pw_mul_122)
        + c_extra
    )
    route_ntt = prof.k_primes * (2 * rf_f + 2 * rf_fh + rf_in + rf_ih) + r_extra
    conv = (3 * op_len + 2) * prof.ir_fwd_modq7 + (3 * op_len + 1) * prof.ir_crt7_modp
    return comp_ntt + conv, route_ntt


def subproduct_tree_cost_exact(D_eff: int, B: int, prof: HammingH4HarveyLS64Profile) -> Tuple[int, int]:
    if not (D_eff % 12 == 0 and D_eff >= 12):
        raise ValueError("D_eff must be a positive multiple of 12")
    P = 1 << prof.hypercube_dim
    local_cap = min(prof.local_ntt_log2_elems, (B // P).bit_length() - 1)
    tot_c, tot_r = 0, 0

    def merge_level(op_len: int, count: int) -> Tuple[int, int]:
        grid = 2 * ceil_pow2(op_len)
        sub_dim = max(0, min(prof.hypercube_dim, grid.bit_length() - 1 - local_cap))
        c, r = poly_merge_cost(op_len, prof, subcube_dim=sub_dim)
        return count * c, count * r

    n_leaves, K_sl = D_eff // 12, prof.super_leaf_leaves
    n_full_sl, rem_leaves = n_leaves // K_sl, n_leaves % K_sl

    def local_superleaf_cost(k_leaves: int) -> int:
        fc, fd, rd, cost = k_leaves, 12, 0, 0
        while (fc + (1 if rd > 0 else 0)) > 1:
            pairs = fc // 2
            if pairs > 0:
                cost += pairs * poly_merge_cost(fd, prof, subcube_dim=0)[0]
            if fc & 1:
                if rd > 0:
                    cost += poly_merge_cost(max(fd, rd), prof, subcube_dim=0)[0]
                    rd += fd
                else:
                    rd = fd
            fc, fd = pairs, fd * 2
        return cost

    tot_c += n_full_sl * local_superleaf_cost(K_sl)
    if rem_leaves > 1:
        tot_c += local_superleaf_cost(rem_leaves)

    full_count, full_deg, rem_deg = n_full_sl, 12 * K_sl, 12 * rem_leaves
    while (full_count + (1 if rem_deg > 0 else 0)) > 1:
        pairs = full_count // 2
        if pairs > 0:
            c, r = merge_level(full_deg, pairs)
            tot_c += c
            tot_r += r
        if full_count & 1:
            if rem_deg > 0:
                c, r = merge_level(max(full_deg, rem_deg), 1)
                tot_c += c
                tot_r += r
                rem_deg += full_deg
            else:
                rem_deg = full_deg
        full_count, full_deg = pairs, full_deg * 2
    return tot_c, tot_r


def newton_inv_base_cost(D_eff: int, B: int, prof: HammingH4HarveyLS64Profile) -> Tuple[int, int]:
    """Upfront Even-Frequency Cached-DFT Newton inversion up to I_0 = 7*B + Shoup-precomputed NTT_{8B,sc}(I_0).
    In Harvey CT-DIT bit-reversed frequency order, NTT_B(A) == NTT_{2B}(A)[:B] (contiguous first half!)
    and NTT_B(A) == NTT_{8B}(A)[:B] (contiguous first eighth!).
    Extensions I_1 (u_b=2), I_2..I_3 (u_b=3), and I_4..I_7 + E_8 (u_b=5) execute lazily via Stride-8 Cached-DFT
    inside the survival-weighted progressive checkpoint loop."""
    S1 = (prof.os_mult - 1) * B
    ring_len = prof.os_mult * B
    P = 1 << prof.hypercube_dim
    local_cap = min(prof.local_ntt_log2_elems, (B // P).bit_length() - 1)
    tot_c, tot_r = 0, prof.hop_ir_64b(2 * prof.hamming_s * (1 << local_cap))

    # (a) Newton doubling n -> 2n up to B
    n = 1
    while n < B:
        log_2n = (2 * n).bit_length() - 1
        sub_dim = max(0, min(prof.hypercube_dim, log_2n - local_cap))
        cf_full, rf_full = ntt_1d_cost(2 * n, prof, subcube_dim=sub_dim, is_inv=False, exit_2q=True)
        cf_p1, rf_p1 = ntt_1d_cost(2 * n, prof, subcube_dim=sub_dim, is_inv=False, prune_fwd_top=1, exit_2q=True)
        cf_inv, rf_inv = ntt_1d_cost(2 * n, prof, subcube_dim=sub_dim, is_inv=True, fused_scale=True)
        tot_c += (
            prof.k_primes * (cf_full + 2 * cf_p1 + 2 * cf_inv + 4 * n * prof.ir_pw_mul_122)
            + (min(2 * n, D_eff + 1) + 2 * n) * prof.ir_fwd_modq7
            + 2 * n * prof.ir_crt7_modp
            + n * prof.ir_fp_addsub
        )
        s_sub_n = ceil_div(sub_dim, prof.hamming_b) if sub_dim > 0 else 0
        tot_r += prof.k_primes * (rf_full + 2 * rf_p1 + 2 * rf_inv) + (2 * prof.hop_ir_64b(s_sub_n * 2 * n) if s_sub_n > 0 else 0)
        n *= 2

    # (b) B -> 2B -> 4B -> 7B with Even-Frequency Cached-DFT Reuse (NTT_B(I^(m)) == NTT_{2B}(I^(m))[:B] FREE!)
    cf_b_sc, rf_b_sc = ntt_1d_cost(B, prof, subcube_dim=prof.hypercube_dim, is_inv=False, fused_scale=True, exit_2q=True)
    cf_bi_u, rf_bi_u = ntt_1d_cost(B, prof, subcube_dim=prof.hypercube_dim, is_inv=True, fused_scale=False)
    cf_2bp1, rf_2bp1 = ntt_1d_cost(2 * B, prof, subcube_dim=prof.hypercube_dim, is_inv=False, prune_fwd_top=1, exit_2q=True)
    cf_2b_sc, rf_2b_sc = ntt_1d_cost(2 * B, prof, subcube_dim=prof.hypercube_dim, is_inv=False, prune_fwd_top=1, fused_scale=True, exit_2q=True)
    cf_2bi_u, rf_2bi_u = ntt_1d_cost(2 * B, prof, subcube_dim=prof.hypercube_dim, is_inv=True, fused_scale=False)
    hop_b_align = prof.k_primes * prof.hop_ir_122b(B * prof.hamming_s)

    # Cache 2 * NTT_B(D) via fused_scale=True (2 * (2B)^-1 == B^-1 mod q_j -> unscaled INTT_B & INTT_{2B}!)
    tot_c += (D_eff + 1) * prof.ir_fwd_modq7 + prof.k_primes * cf_b_sc
    tot_r += prof.k_primes * rf_b_sc

    for cur_b, add_b, extra_b_sc in ((1, 1, 0), (2, 2, 0), (4, 3, 1)):
        slice_add_cnt = cur_b if cur_b > 1 else 0
        tot_c += (
            B * prof.ir_fwd_modq7 + prof.k_primes * cf_2b_sc
            + extra_b_sc * (B * prof.ir_fwd_modq7 + prof.k_primes * cf_b_sc)
            + prof.k_primes * (slice_add_cnt * B * prof.ir_shoup_slice_add_mod2q + cf_bi_u + B * prof.ir_pw_mul_122)
            + D_eff * (prof.ir_crt7_modp + prof.ir_fp_addsub)
            + D_eff * prof.ir_fwd_modq7
            + prof.k_primes * (cf_2bp1 + add_b * cf_2bi_u + 2 * add_b * B * prof.ir_pw_mul_122 + (add_b - 1) * B * prof.ir_res_overlap_add_red)
            + add_b * B * prof.ir_crt7_modp
        )
        tot_r += prof.k_primes * (rf_2b_sc + rf_2bp1 + extra_b_sc * rf_b_sc + rf_bi_u + add_b * rf_2bi_u) + hop_b_align

    # Rescale cached 2*NTT_B(D) -> 8*NTT_B(D) in-place (x4) + transform I_0 -> NTT_{8B,sc}(I_0) -> Shoup (w, wp)
    cf_rsc, rf_rsc = ntt_1d_cost(ring_len, prof, subcube_dim=prof.hypercube_dim, is_inv=False, fused_scale=True, exit_2q=True)
    tot_c += (
        prof.k_primes * B * prof.ir_pw_mul_122
        + S1 * prof.ir_fwd_modq7
        + prof.k_primes * (cf_rsc + ring_len * prof.ir_shoup_precomp_122)
    )
    tot_r += prof.k_primes * rf_rsc
    return tot_c, tot_r


def compute_twiddle_schedule_exact(D_eff: int, B: int, prof: HammingH4HarveyLS64Profile) -> Dict[str, int]:
    """Exact Architecture-Y Block-First 2-Swap Harvey BPC Twiddle Schedule (Zero Undercounting).

    Persistent global tables (built once in Phase 1, kept across Phases 1..6; 7.902 TiB/node):
      - Pass 1 (24b, 3 radix-layout variants: unpruned 6*R16, prune_top=1 5*R16+R8, prune_top=3 3*R16+3*R8;
        fwd + inv; 100% bit-for-bit identical across B, 2B, 4B, 8B):          6 * 2^24 entries/prime
      - Pass 2 (24b, 6*R16, per-node; 100% bit-for-bit identical across
        B, 2B, 4B, 8B):                                                       2 * 2^24 entries/prime
      - Pass 3 (8B fwd+inv = 2 * 2^34; B fwd+inv = 2 * 2^31; per-node):       2 * 2^34 + 2 * 2^31 entries/prime
    Total persistent global entries/prime = 2*2^34 + 2*2^31 + 8*2^24 (7.902 TiB/node).

    Phase 2/3 online scratch tables (freed before Phase 4, since Phases 4..6 only invoke full-machine
    B and 8B NTTs whose tables live in the persistent global pool):
      - 2B Pass-3 table (fwd+inv, built once on all P nodes & shared by top tree merge + Newton step b): 2 * 2^32
      - Every subtree-localized (0 < sd < 48) unique (log_N, sd) level in subproduct_tree (reused between
        grid@lvl and H@lvl+1, holding 2 consecutive levels in scratch) and newton_inv (< B): billed at FULL
        (4 * 2^p1 [unpruned + prune_top=1, fwd+inv] + 2 * 2^p2 + 2 * 2^k_loc) entries/prime."""
    P = 1 << prof.hypercube_dim
    local_cap = min(prof.local_ntt_log2_elems, (B // P).bit_length() - 1)
    hb = prof.hamming_b
    log_ring_loc = (prof.os_mult * B // P).bit_length() - 1  # 34
    log_b_loc = (B // P).bit_length() - 1                     # 31

    p12_global_entries = 8 * (1 << 24)
    p3_global_entries = 2 * (1 << log_ring_loc) + 2 * (1 << log_b_loc)
    cold_entries = p12_global_entries + p3_global_entries
    cold_layers = 64

    p3_2b_entries = 2 * (1 << (log_b_loc + 1))
    tree_e = P * p3_2b_entries
    tree_l = P * 16
    tree_pal_inv = 0
    seen_tree = set()
    max_sub_buf = p3_2b_entries

    def _per_level_entries(log_n: int, sd: int) -> Tuple[int, int]:
        st = _bpc_pass_stages(log_n, sd, hb)
        # 4 * 2^st[0] covers BOTH unpruned & prune_fwd_top=1 (fwd+inv) on Pass 1; 2 * 2^s on remaining passes
        per_p = 4 * (1 << st[0]) + sum(2 * (1 << s) for s in st[1:]) + 16
        return per_p, len(st) * 6

    def _reg_tree_level(log_n: int, sd: int, ap: int) -> None:
        nonlocal tree_e, tree_l, max_sub_buf
        if sd <= 0 or sd == prof.hypercube_dim:
            return
        per_p, n_lay = _per_level_entries(log_n, sd)
        key = (log_n, sd)
        if key not in seen_tree:
            seen_tree.add(key)
            tree_e += ap * per_p
            tree_l += ap * n_lay
        # Keep 2 consecutive levels (grid@lvl + H@lvl) resident simultaneously in Phase-2 scratch
        if 2 * per_p > max_sub_buf:
            max_sub_buf = 2 * per_p

    n_leaves, K_sl = D_eff // 12, prof.super_leaf_leaves
    full_count, full_deg, rem_deg = n_leaves // K_sl, 12 * K_sl, 12 * (n_leaves % K_sl)

    def _add_tree(op_deg: int, n_merges: int) -> None:
        nonlocal tree_pal_inv
        log_g = (2 * ceil_pow2(op_deg)).bit_length() - 1
        sd = max(0, min(prof.hypercube_dim, log_g - local_cap))
        if sd > 0:
            ap = min(P, n_merges * (1 << sd))
            _reg_tree_level(log_g, sd, ap)
            log_H = log_g - 1
            sd_h = max(0, min(prof.hypercube_dim, log_H - local_cap))
            if sd_h > 0:
                ap_h = min(P, n_merges * (1 << sd_h))
                _reg_tree_level(log_H, sd_h, ap_h)
            h_loc_half = 1 << max(0, log_H - sd_h - 1)
            tree_pal_inv += ap * h_loc_half

    while (full_count + (1 if rem_deg > 0 else 0)) > 1:
        pairs = full_count // 2
        if pairs > 0:
            _add_tree(full_deg, pairs)
        if full_count & 1:
            if rem_deg > 0:
                _add_tree(max(full_deg, rem_deg), 1)
                rem_deg += full_deg
            else:
                rem_deg = full_deg
        full_count, full_deg = pairs, full_deg * 2

    newt_e = newt_l = 0
    n = 1
    while n < B:
        log_2n = (2 * n).bit_length() - 1
        sd = max(0, min(prof.hypercube_dim, log_2n - local_cap))
        if 0 < sd < prof.hypercube_dim:
            ap = 1 << sd
            per_p, n_lay = _per_level_entries(log_2n, sd)
            newt_e += ap * per_p
            newt_l += ap * n_lay
            if per_p > max_sub_buf:
                max_sub_buf = per_p
        n *= 2

    kp, ir_e, ir_l = prof.k_primes, prof.ir_shoup_twid_build, prof.ir_twid_layer_init
    ir_cold = kp * (P * cold_entries * ir_e + P * cold_layers * ir_l)
    ir_tree = kp * (tree_e * ir_e + tree_l * ir_l + tree_pal_inv * 120)
    ir_newt = kp * (newt_e * ir_e + newt_l * ir_l)
    return {
        "p1_universal_entries_per_prime": p3_global_entries,
        "p23_global_entries_per_prime": p12_global_entries,
        "subtree_scratch_entries_per_prime": max_sub_buf,
        "twid_persist_entries_per_prime": cold_entries,
        "twid_ram_entries_per_prime": cold_entries,
        "twid_persist_bytes_per_node": kp * cold_entries * 32,
        "twid_sub_scratch_bytes_per_node": kp * max_sub_buf * 32,
        "twid_ram_bytes_per_node": kp * cold_entries * 32,
        "ir_twid_cold": ir_cold,
        "ir_twid_tree_online": ir_tree,
        "ir_twid_newt_online": ir_newt,
        "ir_twid_total": ir_cold + ir_tree + ir_newt,
    }


# =============================================================================
# 5. Exact Arbitrary-Precision Integer Per-Node (< 2^48 B) & 6-Phase Bounded-BS RAM
# =============================================================================
def compute_ram_schedule_exact(
    d: int,
    ckpt_u_schedule: Tuple[int, ...],
    m_unit: int,
    B: int,
    prof: HammingH4HarveyLS64Profile,
    D_eff: int = 0,
) -> Dict[str, int]:
    """Exact 6-phase disjoint RAM schedule across ALL K = 51 checkpoints (< 2^48 B/node)
    with Constructive Bounded-Buffer Bentley-Saxe (MERGE_CAP_U = 32) and Shoup-precomputed I_0..I_7."""
    P = 1 << prof.hypercube_dim
    va_limit = 1 << prof.va_limit_bits
    if B % P != 0 or m_unit % P != 0:
        raise ValueError("B and m_unit must be divisible by P")
    if D_eff <= 0:
        D_eff = HEADLINE_L * d
    B_loc = B // P
    S1_loc = (prof.os_mult - 1) * B_loc
    ring_loc = prof.os_mult * B_loc
    u_unit_loc = m_unit // P
    k_ckpts = len(ckpt_u_schedule)

    baby_node_entries = 1 << HEADLINE_BSGS_MBABY_LOG2
    twid_sched = compute_twiddle_schedule_exact(D_eff, B, prof)
    twid_local = twid_sched["twid_persist_bytes_per_node"]
    twid_sub_scratch = twid_sched["twid_sub_scratch_bytes_per_node"]
    edges_local = prof.hamming_s * (prof.hamming_R - 1) * prof.edge_ring_bytes
    win17_local = 2 * 15 * (1 << 17) * 608
    fixed_local = twid_local + edges_local + win17_local + (32 << 20)

    cand_buf_bytes = (HEADLINE_VERIFY_CAP + 1) * 32
    bsgs_node0_bytes = 2 * baby_node_entries * prof.gt_rec_bytes

    p1_node = fixed_local
    tree_node = 6 * B_loc * prof.fp_bytes + (64 + 32 + 2 * prof.k_primes * 16) * B_loc
    p2_node = tree_node + fixed_local + twid_sub_scratch

    # Shoup-precomputed I_0..I_7 (32B/elem) + BOTH alternating active branches NTT_{8B,p3}(R_k^+) & NTT_{8B,p3}(R_k^-)
    # (2 * 16B/elem) + full 7-prime INTT_{8B} working buffer (1.750 TiB, Phase 3 & Phase 4 only; freed before Phase 5/6)
    # + TMVP persistent state (cached NTT_B(D), NTT_B(E_8), plus pos & neg C_final/NTT_B(R_k)).
    cache_d_b = prof.k_primes * B_loc * 16
    cache_i_2b = 4 * prof.k_primes * (2 * B_loc) * 16
    cache_I_and_R = (prof.c_chunks * 32 + 2 * 16) * prof.k_primes * ring_loc
    intt_8b_work = prof.k_primes * ring_loc * 16
    newt_b_node = 2 * S1_loc * prof.fp_bytes + cache_d_b + cache_i_2b + (3 * 16 + prof.k_primes * 16) * ring_loc
    newt_c_node = (S1_loc + 2 * B_loc) * prof.fp_bytes + 2 * cache_d_b + cache_I_and_R + intt_8b_work
    p3_node = max(newt_b_node, newt_c_node) + fixed_local + twid_sub_scratch

    # Persistent streaming state across checkpoints k = 1..K-1 (32.875 TiB; freed at terminal k = K before Phase 5!)
    # Transient 7-prime INTT_{8B} working buffer (1.750 TiB) is live in Phase 4 only and freed before Phase 5/6.
    tmvp_state = 4 * prof.k_primes * B_loc * 16 + 4 * B_loc * prof.fp_bytes
    stream_persist = tmvp_state + cache_I_and_R
    stream_phase4_work = intt_8b_work

    p4_node = p5_node = p6_node = 0
    max_scratch_bytes = 0
    max_n_runs = 0
    stack: List[Tuple[int, int]] = []  # (u_size, cn_recs)
    prev_u = 0
    for idx_k, u_k in enumerate(ckpt_u_schedule):
        k = idx_k + 1
        du = u_k - prev_u
        dm_pad = du * u_unit_loc
        cn_batch = ceil_div(prof.cap_node_pct * dm_pad, 100)
        cap_eb = max(prof.cap_edge_floor, ceil_div(prof.cap_edge_pct * dm_pad, 100 * prof.hamming_R))
        s_live = stream_persist if k < k_ckpts else 0
        cn_older = sum(rcn for (_, rcn) in stack)

        # Phase 4k: hold existing sorted runs A (cn_older) + newly emitted raw batch (dm_pad) + stream_persist + 7-prime INTT_{8B}
        p4_k = fixed_local + stream_persist + stream_phase4_work + (cn_older + dm_pad) * prof.rec_bytes
        # Phase 5k-a (route batch k): A (cn_older) + 2*cn_batch (ping-pong) + 4095*cap_eb + s_live
        p5_route_k = fixed_local + s_live + (cn_older + 2 * cn_batch + (prof.hamming_R - 1) * cap_eb) * prof.rec_bytes
        # Phase 5k-b (local 3-pass radix on batch k): A (cn_older) + 2*cn_batch + s_live + cand_buf
        p5_rad_k = fixed_local + s_live + (cn_older + 2 * cn_batch) * prof.rec_bytes + cand_buf_bytes

        # Phase 5k-c (Bounded-Buffer Bentley-Saxe: read-only cross-scan + bounded merges into scratch S):
        cur_u, cur_cn = du, cn_batch
        k_scratch = 0
        if k < k_ckpts:
            while stack and stack[-1][0] <= cur_u and stack[-1][0] + cur_u <= prof.merge_cap_u:
                pu_s, pcn_s = stack.pop()
                cur_u += pu_s
                cur_cn += pcn_s
                if cur_cn > k_scratch:
                    k_scratch = cur_cn
        stack.append((cur_u, cur_cn))
        cn_after = sum(rcn for (_, rcn) in stack)
        max_scratch_bytes = max(max_scratch_bytes, k_scratch * prof.rec_bytes)
        max_n_runs = max(max_n_runs, len(stack))

        p5_merge_k = fixed_local + s_live + (cn_after + k_scratch) * prof.rec_bytes + cand_buf_bytes
        # Phase 6k (Node-0 BSGS): scratch freed; at terminal k=K both A and stream_node are freed before BSGS!
        p6_k = (
            fixed_local + s_live
            + (cn_after * prof.rec_bytes if k < k_ckpts else 0)
            + bsgs_node0_bytes + cand_buf_bytes
        )
        p4_node = max(p4_node, p4_k)
        p5_node = max(p5_node, p5_route_k, p5_rad_k, p5_merge_k)
        p6_node = max(p6_node, p6_k)
        prev_u = u_k

    per_node_peak = max(p1_node, p2_node, p3_node, p4_node, p5_node, p6_node)
    if not (per_node_peak < va_limit):
        raise ValueError(f"Per-processor peak RAM {per_node_peak} >= 2^48 B")

    return {
        "phase1_tbl_sort": p1_node * P,
        "phase2_tree_dfs": p2_node * P,
        "phase3_newton": p3_node * P,
        "phase4_streaming": p4_node * P,
        "phase5_list_sort": p5_node * P,
        "phase6_verify": p6_node * P,
        "peak_bytes": per_node_peak * P,
        "per_node_phase1": p1_node,
        "per_node_phase2": p2_node,
        "per_node_phase3": p3_node,
        "per_node_phase4": p4_node,
        "per_node_phase5": p5_node,
        "per_node_phase6": p6_node,
        "per_node_peak_bytes": per_node_peak,
        "per_node_fits_48bit_va": int(per_node_peak < va_limit),
        "twid_entries_per_prime": twid_sched["twid_ram_entries_per_prime"],
        "edges_local_bytes": edges_local,
        "twid_local_bytes": twid_local,
        "twid_sub_scratch_bytes": twid_sub_scratch,
        "fixed_local_bytes": fixed_local,
        "win17_local_bytes": win17_local,
        "stream_persist_bytes": stream_persist,
        "stream_phase4_work_bytes": stream_phase4_work,
        "stream_node_bytes": stream_persist,
        "bsgs_node0_bytes": bsgs_node0_bytes,
        "cand_buf_bytes": cand_buf_bytes,
        "max_bs_scratch_bytes": max_scratch_bytes,
        "max_bs_runs": max_n_runs,
    }


# =============================================================================
# 6. Complete Progressive (K=51) + Lazy Cached-DFT + TMVP + Bounded-BS + FIX-U
# =============================================================================
def _evaluate_core(
    d: int,
    ckpt_u_schedule: Tuple[int, ...],
    m_unit: int,
    L: int,
    prof: HammingH4HarveyLS64Profile,
    n_aux: int,
    eta_num: int,
    eta_den: int,
    assert_floor: bool,
    crt_cache: Dict = None,
    div_cache: Dict = None,
    prob_cache: Dict = None,
) -> Dict:
    crt = crt_cache if crt_cache is not None else verify_crt7_primes()
    div_info = div_cache if div_cache is not None else verify_r_minus_1_and_headline()
    pkey = (d, ckpt_u_schedule, m_unit, L, prof.hamming_s, prof.hamming_R, prof.cap_node_pct, prof.cap_edge_pct, prof.cap_edge_floor, eta_num, eta_den)
    if prob_cache is not None and pkey in prob_cache:
        prob_raw = dict(prob_cache[pkey])
    else:
        prob_raw = certify_progressive_fixu_probability(
            d=d, ckpt_u_schedule=ckpt_u_schedule, m_unit=m_unit, L=L,
            s_dim=prof.hamming_s, R_ary=prof.hamming_R,
            cap_node_pct=prof.cap_node_pct, cap_edge_pct=prof.cap_edge_pct,
            cap_edge_floor=prof.cap_edge_floor, verify_cap=HEADLINE_VERIFY_CAP,
            eta_num=eta_num, eta_den=eta_den, assert_floor=assert_floor,
        )
        if prob_cache is not None:
            prob_cache[pkey] = dict(prob_raw)

    p_gate_frac: Fraction = prob_raw.pop("p_gate_frac")
    p_run_lb_frac: Fraction = prob_raw.pop("p_run_lb_frac")
    p_succ_lb_frac: Fraction = prob_raw.pop("p_succ_lb_frac")
    surv_fracs: List[Fraction] = prob_raw.pop("surv_fracs")
    p_bad_prev_fracs: List[Fraction] = prob_raw.pop("p_bad_prev_fracs")
    cap_node_batches: List[int] = prob_raw.pop("cap_node_batches")
    cap_edge_batches: List[int] = prob_raw.pop("cap_edge_batches")

    P = 1 << prof.hypercube_dim
    dim, s_dim, R_ary = prof.hypercube_dim, prof.hamming_s, prof.hamming_R
    D_eff = L * d
    B = ceil_pow2(D_eff + 2)
    S1 = (prof.os_mult - 1) * B
    ring_len = prof.os_mult * B
    k_ckpts = len(ckpt_u_schedule)
    M = ckpt_u_schedule[-1] * m_unit
    if m_unit != S1 or ring_len > (1 << prof.two_adicity):
        raise ValueError("Inner-block unit mismatch or two-adicity exceeded")
    # Exact worst-case CRT7 dynamic range: Stride-8 Cached-DFT E_8 sums I_0..I_7 mod (X^B-1) in CRT7
    # (<= 8*7*(p-1) = 56*(p-1) per coeff) convolved with D(X) (D_eff+1 terms in [0, p-1]):
    crt_need = 56 * (D_eff + 1) * (BLS_P - 1) * (BLS_P - 1)
    if 2 * crt_need >= crt["prod"]:
        raise ValueError("CRT7 nearest-integer half-modulus capacity exceeded")
    crt_need_bits = math.log2(crt_need)
    crt_headroom_bits = crt["capacity_bits"] - crt_need_bits
    crt_half_headroom_bits = crt["capacity_bits"] - 1.0 - crt_need_bits

    # 1-3. Upfront opened-run work (executed iff U < K_gate)
    n_orb_tot = D_eff // 12
    ir_leaves = n_orb_tot * (
        2 * prof.ir_gt_exp + (prof.ir_orbit_leaf + 12 * prof.ir_fp_mul) + 2 * prof.ir_scalar_mul_r
    )
    c_tree, r_tree = subproduct_tree_cost_exact(D_eff, B, prof)
    c_newt_base, r_newt_base = newton_inv_base_cost(D_eff, B, prof)
    twid_sched = compute_twiddle_schedule_exact(D_eff, B, prof)
    c_tree += twid_sched["ir_twid_tree_online"]
    c_newt_base += twid_sched["ir_twid_newt_online"]

    cf_rsc, rf_rsc = ntt_1d_cost(ring_len, prof, subcube_dim=dim, is_inv=False, fused_scale=True, exit_2q=True)
    cf_rp3, rf_rp3 = ntt_1d_cost(ring_len, prof, subcube_dim=dim, is_inv=False, prune_fwd_top=3, exit_2q=False)
    cf_ri_u, rf_ri_u = ntt_1d_cost(ring_len, prof, subcube_dim=dim, is_inv=True, fused_scale=False)
    cf_b, rf_b = ntt_1d_cost(B, prof, subcube_dim=dim, is_inv=False, exit_2q=True)
    cf_b_sc, rf_b_sc = ntt_1d_cost(B, prof, subcube_dim=dim, is_inv=False, fused_scale=True, exit_2q=True)
    cf_bi_u, rf_bi_u = ntt_1d_cost(B, prof, subcube_dim=dim, is_inv=True, fused_scale=False)
    hop_b_align = prof.k_primes * prof.hop_ir_122b(B * s_dim)

    # Initial R_0^+ forward NTT + frequency-domain rev(N) reuse for R_0^-
    ir_r0_c = D_eff * prof.ir_fwd_modq7 + prof.k_primes * cf_rp3 + prof.k_primes * ring_len * (2 * prof.ir_pw_mul_122)
    ir_r0_r = prof.k_primes * rf_rp3 + prof.k_primes * prof.hop_ir_122b(ring_len * 2 * s_dim)

    # Lazy Stride-8 Cached-DFT Block-Newton doubling steps triggered on-demand at branch inner-block
    # b_idx = 2 (I_1), b_idx = 3 (I_2..I_3), b_idx = 5 (I_4..I_7 + cached B^-1*NTT_B(E_8) & B^-1*NTT_B(D)):
    lazy_ext_c: Dict[int, int] = {}
    lazy_ext_r: Dict[int, int] = {}
    for b_trig, cur_c, add_c in ((2, 1, 1), (3, 2, 2), (5, 4, 4)):
        slice_add_c = cur_c if cur_c > 1 else 0
        lc = (
            prof.k_primes * (slice_add_c * B * prof.ir_shoup_slice_add_mod2q + cf_bi_u + B * prof.ir_pw_mul_122)
            + D_eff * (prof.ir_crt7_modp + prof.ir_fp_addsub)
            + D_eff * prof.ir_fwd_modq7
            + prof.k_primes * (cf_rp3 + add_c * cf_ri_u + add_c * ring_len * prof.ir_pw_mul_shoup_122 + (add_c - 1) * B * prof.ir_res_overlap_add_red)
            + add_c * S1 * prof.ir_crt7_modp
            + add_c * (S1 * prof.ir_fwd_modq7 + prof.k_primes * (cf_rsc + ring_len * prof.ir_shoup_precomp_122))
        )
        lr = prof.k_primes * (rf_bi_u + rf_rp3 + add_c * rf_ri_u + add_c * rf_rsc) + hop_b_align
        if cur_c + add_c == prof.c_chunks:
            # Final E_8 via stride-8 cached sum of I_0..I_7 -> cache B^-1*NTT_B(E_8) & rescale 8*NTT_B(D) -> B^-1*NTT_B(D)
            lc += (
                prof.k_primes * (prof.c_chunks * B * prof.ir_shoup_slice_add_mod2q + cf_bi_u + B * prof.ir_pw_mul_122)
                + D_eff * (prof.ir_crt7_modp + prof.ir_fp_addsub)
                + D_eff * prof.ir_fwd_modq7 + prof.k_primes * cf_b_sc
                + prof.k_primes * B * prof.ir_pw_mul_122
            )
            lr += prof.k_primes * (rf_bi_u + rf_b_sc) + hop_b_align
        lazy_ext_c[b_trig] = lc
        lazy_ext_r[b_trig] = lr

    # Single inner-block cost (S1 = 7*B outputs, Shoup-PW 18 Ir) & TMVP single-branch outer wrap (every c_chunks = 8 blocks/branch)
    w_inner_c = (
        prof.k_primes * (cf_ri_u + ring_len * prof.ir_pw_mul_shoup_122 + B * prof.ir_res_overlap_add_red)
        + S1 * prof.ir_crt7_hash_pack32
    )
    w_inner_r = prof.k_primes * rf_ri_u
    w_tmvp_c = (
        B * prof.ir_crt7_modp + B * prof.ir_fwd_modq7
        + prof.k_primes * (B * prof.ir_exit_red4_elem + cf_b + cf_bi_u + B * prof.ir_pw_ratmerge_direct)
        + D_eff * prof.ir_crt7_modp
        + D_eff * prof.ir_fwd_modq7 + prof.k_primes * cf_rp3
    )
    w_tmvp_r = prof.k_primes * (rf_b + rf_bi_u + rf_rp3) + hop_b_align

    # Node-0 Frobenius-canonicalized BSGS per lifted candidate pair (+100 Ir modular-lift decode)
    m_baby = 1 << HEADLINE_BSGS_MBABY_LOG2
    m_giant = ceil_div(d // 12, m_baby)
    local_bsearch_probes = m_baby.bit_length()
    ir_baby_step = (
        prof.ir_gt_exp_var + 11 * prof.ir_frob + 11 * prof.ir_bsearch_608b
        + prof.ir_tbl_rec_build + prof.radix_passes_gt * prof.ir_radix608_local
    )
    ir_giant_step = prof.ir_gt_exp_var + 11 * prof.ir_frob + (11 + local_bsearch_probes) * prof.ir_bsearch_608b
    ir_vc_per_lift = (
        100 + 2 * prof.ir_gt_exp + 4 * prof.ir_gt_mul
        + m_baby * ir_baby_step + m_giant * ir_giant_step
        + 12 * (prof.ir_gt_exp_var + prof.ir_bsearch_608b)
        + prof.ir_scalar_inv_r + 8 * prof.ir_scalar_mul_r
    )
    ir_vc_base = HEADLINE_VERIFY_CAP * ir_vc_per_lift
    ir_early_bcast = P * s_dim * 2 * prof.ir_hop_barrier

    # 4-6. Sum exact survival-weighted progressive checkpoint costs across k = 1..51
    exp_c_ser, exp_r_ser = Fraction(ir_r0_c), Fraction(ir_r0_r)
    exp_c_newt_lazy, exp_r_newt_lazy = Fraction(0), Fraction(0)
    exp_sort = exp_vc = exp_early = Fraction(0)
    wc_c_ser, wc_r_ser = ir_r0_c, ir_r0_r
    wc_c_newt_lazy, wc_r_newt_lazy = 0, 0
    wc_sort = wc_vc = wc_early = 0
    scan_cap = HEADLINE_VERIFY_CAP + 1
    bs_stack: List[Tuple[int, int]] = []  # (u_size, cn_recs)

    prev_u = 0
    for idx_k, u_k in enumerate(ckpt_u_schedule):
        k = idx_k + 1
        du = u_k - prev_u
        M_k = u_k * m_unit
        cn_batch = cap_node_batches[idx_k]
        q_k = ceil_div(M_k, 1 << 88)
        surv_k, p_bad_prev_k = surv_fracs[idx_k], p_bad_prev_fracs[idx_k]

        c_ser_k = r_ser_k = c_nl_k = r_nl_k = 0
        for uu in range(prev_u + 1, u_k + 1):
            c_ser_k += w_inner_c
            r_ser_k += w_inner_r
            b_idx = (uu + 1) // 2
            if (uu & 1) == 1 and b_idx in lazy_ext_c:
                c_nl_k += lazy_ext_c[b_idx]
                r_nl_k += lazy_ext_r[b_idx]
            if b_idx > 1 and (b_idx - 1) % prof.c_chunks == 0:
                c_ser_k += w_tmvp_c
                r_ser_k += w_tmvp_r

        # Batch-only H(4, 4096) routing + batch-only 3-pass local radix
        ir_route_batch_k = P * s_dim * (
            cn_batch * prof.ir_part_32b
            + prof.hop_ir_32b(cn_batch + 15 * (R_ary - 1))
            + R_ary * 8
        )
        ir_batch_rad_k = P * cn_batch * (prof.radix_passes_rem * prof.ir_radix32_local)

        # Constructive Bounded-Buffer Bentley-Saxe:
        #   Step (a): Self-scan C_k (_merge_scan32_asm) + Read-only 2-way cross-scan C_k against EVERY run in bs_stack
        ir_scan_k = P * cn_batch * prof.ir_merge_scan32
        for (_, rcn) in bs_stack:
            ir_scan_k += P * (rcn + cn_batch) * prof.ir_merge_scan32_ro
        #   Step (b): Merge top runs of non-increasing size up to merge_cap_u (skip at final k == K!)
        ir_merge_k = 0
        cur_u, cur_cn = du, cn_batch
        if k < k_ckpts:
            while bs_stack and bs_stack[-1][0] <= cur_u and bs_stack[-1][0] + cur_u <= prof.merge_cap_u:
                pu_s, pcn_s = bs_stack.pop()
                new_cn = pcn_s + cur_cn
                ir_merge_k += P * new_cn * (prof.ir_merge_2way_32b + prof.ir_copy_32b_local)
                cur_u += pu_s
                cur_cn = new_cn
        bs_stack.append((cur_u, cur_cn))

        ir_local_sort_k = (
            ir_batch_rad_k + ir_scan_k + ir_merge_k
            + P * scan_cap * prof.ir_merge_scan32
            + P * s_dim * (R_ary - 1) * prof.ir_hop_barrier
            + prof.hop_ir_32b(s_dim * scan_cap)
        )
        p96_bad_shift_k = Fraction(34 * (M_k * (M_k - 1) // 2)) * p_bad_prev_k
        ir_sort_k = ir_route_batch_k + ir_local_sort_k
        ir_vc_k = (q_k * q_k) * ir_vc_base

        exp_c_ser += surv_k * c_ser_k
        exp_r_ser += surv_k * r_ser_k
        exp_c_newt_lazy += surv_k * c_nl_k
        exp_r_newt_lazy += surv_k * r_nl_k
        exp_sort += surv_k * ir_sort_k + p96_bad_shift_k
        exp_vc += surv_k * ir_vc_k
        exp_early += surv_k * ir_early_bcast

        wc_c_ser += c_ser_k
        wc_r_ser += r_ser_k
        wc_c_newt_lazy += c_nl_k
        wc_r_newt_lazy += r_nl_k
        wc_sort += ir_sort_k
        wc_vc += ir_vc_k
        wc_early += ir_early_bcast
        prev_u = u_k

    ram = compute_ram_schedule_exact(d, ckpt_u_schedule, m_unit, B, prof, D_eff=D_eff)
    ir_coord = (
        prof.n_global_barriers * P * s_dim * prof.ir_hop_barrier
        + P * s_dim * 1024 * prof.ir_hop_barrier
        + twid_sched["ir_twid_cold"]
        + P * prof.ir_win17_tbl_node
    )
    if SCORING_N > 0:
        if not (1 <= n_aux < BLS_R):
            raise ValueError("Auxiliary parameter n_aux must satisfy 1 <= n_aux < r")
    else:
        if n_aux < 0 or n_aux >= BLS_R:
            raise ValueError("Auxiliary parameter n_aux out of range")
    ir_stream_scan = IR_STREAM_SCAN_PER_ENTRY * n_aux
    ir_abort_core = prof.ir_setup_val_final + prof.ir_gate
    ir_setup_final = ir_abort_core + ir_stream_scan

    exp_c_newt = Fraction(c_newt_base) + exp_c_newt_lazy
    exp_ir_route_run = Fraction(r_tree + r_newt_base) + exp_r_newt_lazy + exp_r_ser
    exp_coord_run = Fraction(ir_coord) + exp_early
    ew_run_core_frac = (
        Fraction(ir_leaves + c_tree + ir_abort_core)
        + exp_c_newt + exp_c_ser + exp_ir_route_run + exp_sort + exp_vc + exp_coord_run
    )
    ew_run_core_ceil = (ew_run_core_frac.numerator + ew_run_core_frac.denominator - 1) // ew_run_core_frac.denominator

    ew_core_frac = (Fraction(1) - p_gate_frac) * ir_abort_core + p_gate_frac * ew_run_core_frac
    core_ir_without_stream = (ew_core_frac.numerator + ew_core_frac.denominator - 1) // ew_core_frac.denominator
    total_ir = core_ir_without_stream + ir_stream_scan
    ew_run_total_ir = ew_run_core_ceil + ir_stream_scan
    wc_run = (
        ir_leaves + c_tree + c_newt_base + wc_c_newt_lazy + ir_abort_core
        + r_tree + r_newt_base + wc_r_newt_lazy + ir_coord + wc_c_ser + wc_r_ser + wc_sort + wc_vc + wc_early
    )
    wc_gf = (Fraction(1) - p_gate_frac) * ir_abort_core + p_gate_frac * Fraction(wc_run)
    wc_run_tot = wc_run + ir_stream_scan
    wc_gated_tot = (wc_gf.numerator + wc_gf.denominator - 1) // wc_gf.denominator + ir_stream_scan

    def _gceil(f: Fraction) -> int:
        v = p_gate_frac * f
        return (v.numerator + v.denominator - 1) // v.denominator

    comp_exp = {
        "leaves_orbit": _gceil(Fraction(ir_leaves)),
        "subprod_tree": _gceil(Fraction(c_tree)),
        "newton_inv": _gceil(exp_c_newt),
        "series_exp": _gceil(exp_c_ser),
        "hcube_ntt_route": _gceil(exp_ir_route_run),
        "radix_bucket_sort_merge": _gceil(exp_sort),
        "verify_tbl": 0,
        "coord_barriers_twid": _gceil(exp_coord_run),
        "verify_cands": _gceil(exp_vc),
        "setup_final": ir_setup_final,
    }

    score_track = math.log2(total_ir / float(C_REF))
    exp_inner_blocks = float(sum(surv_fracs[i] * CKPT_DU_SCHEDULE[i] for i in range(k_ckpts)))
    return {
        "crt": crt, "div_info": div_info, "prob_raw": prob_raw,
        "p_gate_frac": p_gate_frac, "p_run_lb_frac": p_run_lb_frac, "p_succ_lb_frac": p_succ_lb_frac,
        "surv_fracs": surv_fracs, "exp_inner_blocks": exp_inner_blocks, "ram": ram, "twid_sched": twid_sched,
        "B": B, "D_eff": D_eff, "M": M, "m_baby": m_baby, "m_giant": m_giant,
        "crt_need_bits": crt_need_bits, "crt_headroom_bits": crt_headroom_bits,
        "crt_half_headroom_bits": crt_half_headroom_bits,
        "ir_coord": ir_coord, "ir_setup_final": ir_setup_final, "ir_stream_scan": ir_stream_scan,
        "core_ir_without_stream": core_ir_without_stream, "total_ir": total_ir,
        "ew_run_total_ir": ew_run_total_ir, "wc_run_tot": wc_run_tot, "wc_gated_tot": wc_gated_tot,
        "comp_exp": comp_exp, "score_track": score_track,
    }


def certify_ratio_pow_le_pow2(num: int, den: int, exp_d: int, pow2_n: int, prec_bits: int = 256) -> bool:
    """Exact pure-integer sound certificate proving num**exp_d <= den**exp_d * 2**pow2_n.

    Maintains a strict outward-ceiled dyadic upper bound x <= m * 2**(e - S) with
    2**S <= m < 2**(S + 1) (S = prec_bits >= 256) across O(log exp_d) binary-exponentiation
    steps, rounding UP at every right-shift so a True return unconditionally certifies
    (num / den)**exp_d <= 2**pow2_n in O(log exp_d) time with zero floating point.
    """
    if num <= 0 or den <= 0 or exp_d <= 0:
        raise ValueError("certify_ratio_pow_le_pow2 requires positive integers")
    S = prec_bits
    one_s = 1 << S
    two_s = one_s << 1
    e = num.bit_length() - den.bit_length()
    if e >= S:
        d_sh = den << (e - S)
        m = (num + d_sh - 1) // d_sh
    else:
        m = ((num << (S - e)) + den - 1) // den
    while m >= two_s:
        m = (m + 1) >> 1
        e += 1
    while m < one_s:
        m <<= 1
        e -= 1

    def _mul_up(m1: int, e1: int, m2: int, e2: int) -> Tuple[int, int]:
        p = (m1 * m2 + one_s - 1) >> S
        pe = e1 + e2
        while p >= two_s:
            p = (p + 1) >> 1
            pe += 1
        return p, pe

    rm, re = one_s, 0
    bm, be = m, e
    k = exp_d
    while k > 0:
        if k & 1:
            rm, re = _mul_up(rm, re, bm, be)
        k >>= 1
        if k > 0:
            bm, be = _mul_up(bm, be, bm, be)
    diff = pow2_n - (re - S)
    if diff < 0:
        return False
    if diff >= S + 1:
        return True
    return rm <= (1 << diff)


def evaluate_headline(
    d: int = HEADLINE_D,
    ckpt_u_schedule: Tuple[int, ...] = CKPT_U_SCHEDULE,
    m_unit: int = HEADLINE_M_UNIT,
    L: int = HEADLINE_L,
    prof: HammingH4HarveyLS64Profile = PROF_H4,
    n_aux: int = SCORING_N,
    include_sensitivity: bool = True,
) -> Dict:
    crt_shared = verify_crt7_primes()
    div_shared = verify_r_minus_1_and_headline()
    prob_cache: Dict = {}
    res = _evaluate_core(
        d, ckpt_u_schedule, m_unit, L, prof, n_aux, HSC_ETA_NUM, HSC_ETA_DEN,
        assert_floor=True, crt_cache=crt_shared, div_cache=div_shared, prob_cache=prob_cache,
    )
    crt, div_info, prob_raw = res["crt"], res["div_info"], res["prob_raw"]
    p_gate_frac, surv_fracs, ram, twid_sched = res["p_gate_frac"], res["surv_fracs"], res["ram"], res["twid_sched"]
    total_ir, ew_run_total_ir = res["total_ir"], res["ew_run_total_ir"]
    score_track = res["score_track"]
    P = 1 << prof.hypercube_dim

    aux_bounds = certify_aux_power_negative_bounds(SCORING_N) if SCORING_N > 0 else {}
    g_cd = math.gcd(CLAIM_SCORE_NUM, CLAIM_SCORE_DEN)
    sc_n, sc_d = CLAIM_SCORE_NUM // g_cd, CLAIM_SCORE_DEN // g_cd
    score_ub_frac = log2_upper_frac(total_ir, C_REF, prec_bits=64, scale_bits=160)
    if n_aux == SCORING_N:
        within_claim_exact = (
            score_ub_frac <= Fraction(CLAIM_SCORE_NUM, CLAIM_SCORE_DEN)
            and certify_ratio_pow_le_pow2(total_ir, C_REF, sc_d, sc_n, prec_bits=256)
        )
    else:
        within_claim_exact = score_ub_frac <= Fraction(CLAIM_SCORE_NUM, CLAIM_SCORE_DEN)

    preproc_run_ir = res["ir_coord"] + res["ir_setup_final"]
    preproc_exp_frac = (Fraction(1) - p_gate_frac) * res["ir_setup_final"] + p_gate_frac * preproc_run_ir
    preproc_exp_ceil = (preproc_exp_frac.numerator + preproc_exp_frac.denominator - 1) // preproc_exp_frac.denominator

    ram_log2_ub = log2_upper_frac(ram["peak_bytes"], 1, prec_bits=40)
    preproc_log2_ub = log2_upper_frac(preproc_run_ir, C_REF, prec_bits=40)
    preproc_exp_log2_ub = log2_upper_frac(preproc_exp_ceil, C_REF, prec_bits=40)
    per_node_log2_ub = log2_upper_frac(ram["per_node_peak_bytes"], 1, prec_bits=40)

    ram_ceil6_num = (ram_log2_ub.numerator * 1000000 + ram_log2_ub.denominator - 1) // ram_log2_ub.denominator
    preproc_ceil6_num = (preproc_log2_ub.numerator * 1000000 + preproc_log2_ub.denominator - 1) // preproc_log2_ub.denominator
    preproc_exp_ceil6_num = (preproc_exp_log2_ub.numerator * 1000000 + preproc_exp_log2_ub.denominator - 1) // preproc_exp_log2_ub.denominator
    per_node_ceil6_num = (per_node_log2_ub.numerator * 1000000 + per_node_log2_ub.denominator - 1) // per_node_log2_ub.denominator

    ram_within_claim_exact = (
        ram_log2_ub <= Fraction(ram_ceil6_num, 1000000) <= Fraction(DECLARED_RAM_CEIL6_NUM, 1000000)
        and per_node_log2_ub <= Fraction(per_node_ceil6_num, 1000000) <= Fraction(DECLARED_NODE_RAM_CEIL6_NUM, 1000000)
        and ram["per_node_peak_bytes"] < (1 << prof.va_limit_bits)
    )
    preproc_within_claim_exact = (
        preproc_log2_ub <= Fraction(preproc_ceil6_num, 1000000) <= Fraction(DECLARED_PREPROC_CEIL6_NUM, 1000000)
    )

    def _ceil6_log2(num: int, den: int) -> int:
        f = log2_upper_frac(num, den, prec_bits=48, scale_bits=160)
        return (f.numerator * 1000000 + f.denominator - 1) // f.denominator

    exp_run_ceil6_num = _ceil6_log2(ew_run_total_ir, C_REF)
    wc_run_ceil6_num = _ceil6_log2(res["wc_run_tot"], C_REF)
    wc_gated_ceil6_num = _ceil6_log2(res["wc_gated_tot"], C_REF)
    prim_ceil6_num = _ceil6_log2(total_ir, C_REF)
    per_node_peak_tib_ceil3 = ((ram["per_node_peak_bytes"] * 1000 + (1 << 40) - 1) // (1 << 40)) / 1000.0

    sensitivity: Dict[str, Dict] = {}
    if include_sensitivity:
        for lbl, p_cfg, en, ed in (
            ("primary_ls64_eta_095", PROF_H4, 19, 20),
            ("ls64_eta_090_ultraconserv", PROF_H4, 18, 20),
            ("ls64_eta_092", PROF_H4, 92, 100),
            ("ls64_eta_100_poisson", PROF_H4, 20, 20),
            ("no_ls64_armv80_1way_eta_095", PROF_H4_NOLS64_1WAY, 19, 20),
            ("no_ls64_armv80_naive3_eta_095", PROF_H4_NOLS64_NAIVE, 19, 20),
            ("no_ls64_armv80_1way_eta_090", PROF_H4_NOLS64_1WAY, 18, 20),
        ):
            if p_cfg == prof and en == HSC_ETA_NUM and ed == HSC_ETA_DEN:
                sr = res
            else:
                sr = _evaluate_core(
                    d, ckpt_u_schedule, m_unit, L, p_cfg, n_aux, en, ed,
                    assert_floor=False, crt_cache=crt_shared, div_cache=div_shared, prob_cache=prob_cache,
                )
            sr_ceil6 = _ceil6_log2(sr["total_ir"], C_REF)
            sensitivity[lbl] = {
                "time_log2": sr_ceil6 / 1000000.0,
                "delta_vs_primary": round((sr_ceil6 - prim_ceil6_num) / 1000000.0, 6),
                "p_run_lb": sr["prob_raw"]["p_run_lb_floor6"],
                "total_ir_str": str(sr["total_ir"]),
            }

    m_pad_max = res["M"] // P
    return {
        "track_id": TRACK_ID,
        "c_ref": C_REF,
        "scoring_n": n_aux,
        "ir_stream_scan_per_entry": IR_STREAM_SCAN_PER_ENTRY,
        "ir_stream_scan_str": str(res["ir_stream_scan"]),
        "core_ir_without_stream_str": str(res["core_ir_without_stream"]),
        "aux_power_negative_bounds": aux_bounds,
        "d": d,
        "d_log2": div_info["d_log2"],
        "M": res["M"],
        "M_log2": round(math.log2(res["M"]), 6),
        "L": L,
        "D_eff": res["D_eff"],
        "D_eff_log2": round(math.log2(res["D_eff"]), 6),
        "B": res["B"],
        "B_log2": res["B"].bit_length() - 1,
        "os_mult": prof.os_mult,
        "c_chunks": prof.c_chunks,
        "k_ckpts": len(ckpt_u_schedule),
        "u_max": ckpt_u_schedule[-1],
        "merge_cap_u": prof.merge_cap_u,
        "max_bs_runs": ram["max_bs_runs"],
        "q_lift_max": HEADLINE_Q_LIFT_MAX,
        "super_leaf_leaves": prof.super_leaf_leaves,
        "verify_cap": HEADLINE_VERIFY_CAP,
        "bsgs_m_baby_log2": HEADLINE_BSGS_MBABY_LOG2,
        "bsgs_m_giant": res["m_giant"],
        "sampler_r_max": SAMPLER_R_MAX,
        "n_processors_log2": prof.hypercube_dim,
        "hamming_s": prof.hamming_s,
        "hamming_R": prof.hamming_R,
        "va_limit_bits": prof.va_limit_bits,
        "n_radix_route_stages": prof.hamming_s,
        "cap_node_pct": prof.cap_node_pct,
        "cap_edge_pct": prof.cap_edge_pct,
        "cap_edge_floor": prof.cap_edge_floor,
        "m_pad": m_pad_max,
        "baby_pad": res["m_baby"],
        "hash_k_wise": HASH_K_WISE,
        "trunc_key_bits": TRUNC_KEY_BITS,
        "crt_capacity_bits": round(crt["capacity_bits"], 6),
        "crt_need_bits_ceil6": math.ceil(res["crt_need_bits"] * 1000000) / 1000000.0,
        "crt_headroom_bits_floor6": math.floor(res["crt_headroom_bits"] * 1000000) / 1000000.0,
        "crt_half_headroom_bits_floor6": math.floor(res["crt_half_headroom_bits"] * 1000000) / 1000000.0,
        "max_mont_inter_bits": crt["max_mont_inter_bits"],
        "max_shoup_r_over_q_ub": crt["max_shoup_r_over_q_ub"],
        "max_red4_r_over_q_ub": crt["max_red4_r_over_q_ub"],
        "eligible_divisors_12": div_info["eligible_divisors_12"],
        "omega_d_hex": div_info["omega_d_hex"],
        "probability": prob_raw,
        "K_gate_str": prob_raw["K_gate_str"],
        "K_gate_hex": prob_raw["K_gate_hex"],
        "p_gate_float": round(prob_raw["p_gate_float"], 9),
        "ir_gate": prof.ir_gate,
        "w_abort_ir_str": str(res["ir_setup_final"]),
        "sum_surv_float": round(float(sum(surv_fracs)), 6),
        "exp_inner_blocks_float": round(res["exp_inner_blocks"], 6),
        "exp_run_ir_str": str(ew_run_total_ir),
        "exp_run_time_log2_float": exp_run_ceil6_num / 1000000.0,
        "wc_run_ir_str": str(res["wc_run_tot"]),
        "wc_run_time_log2_float": wc_run_ceil6_num / 1000000.0,
        "wc_gated_ir_str": str(res["wc_gated_tot"]),
        "wc_gated_time_log2_float": wc_gated_ceil6_num / 1000000.0,
        "total_ir_str": str(total_ir),
        "log2_ir_float": round(math.log2(total_ir), 6),
        "time_log2_float": round(score_track, 6),
        "claimed_time_log2": CLAIM_SCORE,
        "reserve_bits_float": round(CLAIM_SCORE - score_track, 6),
        "claim_cert_pow_exp": sc_d,
        "claim_cert_pow_bits": sc_n,
        "within_claim_exact": within_claim_exact,
        "per_node_fits_48bit_va": bool(ram["per_node_fits_48bit_va"]),
        "ram_preproc_within_claim_exact": ram_within_claim_exact and preproc_within_claim_exact,
        "preprocessing_log2_ceil6": preproc_ceil6_num / 1000000.0,
        "preprocessing_exp_log2_ceil6": preproc_exp_ceil6_num / 1000000.0,
        "memory_log2_bytes_ceil6": ram_ceil6_num / 1000000.0,
        "per_node_peak_bytes_str": str(ram["per_node_peak_bytes"]),
        "per_node_peak_tib_ceil3": per_node_peak_tib_ceil3,
        "per_node_peak_log2_ceil6": per_node_ceil6_num / 1000000.0,
        "nonuniform_advice_log2_bytes": 0.0,
        "ram_peak_bytes_str": str(ram["peak_bytes"]),
        "ram_phases_log2_ceil4": {
            k: math.ceil(math.log2(v) * 10000) / 10000.0
            for k, v in ram.items()
            if k.startswith("phase") or k == "peak_bytes"
        },
        "per_node_phases_log2_ceil4": {
            k: math.ceil(math.log2(v) * 10000) / 10000.0
            for k, v in ram.items()
            if k.startswith("per_node_phase") or k == "per_node_peak_bytes"
        },
        "twiddle_schedule": {
            "p1_universal_entries_per_prime": twid_sched["p1_universal_entries_per_prime"],
            "p23_global_entries_per_prime": twid_sched["p23_global_entries_per_prime"],
            "subtree_scratch_entries_per_prime": twid_sched["subtree_scratch_entries_per_prime"],
            "twid_ram_bytes_per_node_str": str(twid_sched["twid_persist_bytes_per_node"]),
            "twid_sub_scratch_bytes_per_node_str": str(twid_sched["twid_sub_scratch_bytes_per_node"]),
            "ir_twid_cold_str": str(twid_sched["ir_twid_cold"]),
            "ir_twid_tree_online_str": str(twid_sched["ir_twid_tree_online"]),
            "ir_twid_newt_online_str": str(twid_sched["ir_twid_newt_online"]),
            "ir_twid_total_str": str(twid_sched["ir_twid_total"]),
            "ir_twid_total_pct": round(100.0 * float(p_gate_frac * twid_sched["ir_twid_total"]) / total_ir, 3),
        },
        "sensitivity": sensitivity,
        "breakdown_exp_ir_str": {k: str(v) for k, v in res["comp_exp"].items()},
        "breakdown_log2_ir": {
            k: (round(math.log2(v), 4) if v > 0 else 0.0)
            for k, v in res["comp_exp"].items()
        },
        "breakdown_pct": {
            k: round(100.0 * v / total_ir, 3)
            for k, v in res["comp_exp"].items()
        },
    }


if __name__ == "__main__":
    import json
    print(json.dumps(evaluate_headline(), indent=2))
