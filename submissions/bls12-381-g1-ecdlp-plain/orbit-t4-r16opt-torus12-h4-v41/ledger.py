"""Analytical scalar AArch64 ledger, exact integer RAM & distributed NTT twiddle
schedule for bls12-381-g1-ecdlp on H(4, 4096) (P = 2^48, ARMv8.0-A 48-bit VA).

Wave-2.5 Upgrades (all 25 kernels verified rem=0 on native Linux/AArch64 Valgrind):
  1. 7x 4th-Power Special-Proth primes q_j = t_j^4 * 2^84 + 1 (7-insn mul_W8, 8/9-insn
     mul_W4, 5-insn red5, W16, W16^3, cp, neg_cm < q/2);
  2. R16-dominant mod-2^128 Split-Radix/Circulant kernels on t^4 primes:
     _r16_dif_asm=700, _r16_dit_asm=705, _r16_dif_s16_1_asm=496, _r16_dit_m1_skip_asm=418,
     _r16_dit_scale_asm=768; plus k-inner R8 DIF/DIT 261/262, s8=1 twid 256, 169/128, 56-insn twid;
  3. Block-Newton Doubling (1->2->4->6) of I_0..I_5 using cached pre-scaled NTT_8B(I_0, I_1):
     eliminates 2 full length-8B NTTs (E_3, E_5) and 2 length-B cyclic wraps at ZERO peak RAM increase;
  4. Frequency-Domain rev(N) Reuse (NTT_8B(R_0^-)[j] = -w^((D_eff-1)j) * NTT_8B(R_0^+)[-j mod 8B]):
     eliminates 1/12 outer length-8B NTT + D_eff*fwd_modq7 + time-domain rev(N) reflection at ZERO extra RAM;
  5. Signed-Balanced 5..8-insn Proth-Barrett fwd_modq7_loop_asm (358 insns vs 412, -54 insns);
  6. Stwo Chunk-Fused _crt7_hash_p167_k6_pack32_loop_asm with 1-modulus k=6 degree-5 Horner mod P_167 = 2^167 - 135
     in (56,56,55)-limb 270*b2 form (898 insns vs 1,028, -130 insns; 391 standalone) + 511-insn explicit_crt7
     + 13-insn _merge_scan32 + 7-insn overlap-add."""
from __future__ import annotations

from dataclasses import dataclass
from fractions import Fraction
from functools import lru_cache
import math
from typing import Dict, List, Tuple

from ledger_prob import *  # noqa: F401,F403

# =============================================================================
# 3. Literal P = 2^48-Processor ARMv8.0-A 48-Bit-VA H(4, 4096) Hamming Profile
# =============================================================================
@dataclass(frozen=True)
class HammingH4ShoupR16R8Profile:
    hamming_s: int = 4                  # 4D 4096-ary Hamming graph H(4, 4096): P = 4096^4 = 2^48
    hamming_R: int = 4096               # Radix R = 2^12 = 4096 per coordinate (b = 12 bits)
    hamming_b: int = 12                 # Coordinate bit width b = 12 (p2 = p3 = 24 = 8*3, degree 4*4095 = 16,380)
    hypercube_dim: int = 48             # Total log2(P) = s * b = 48
    va_limit_bits: int = 48             # Standard ARMv8.0-A 48-bit user VA (256 TiB/node)
    local_ntt_log2_elems: int = 31      # Strict B_loc = 2^31 local tree slice
    edge_ring_bytes: int = 65536        # 64 KiB shared-RAM double-buffered window per edge (1.00 GiB/node)
    cap_edge_pct: int = 142             # 142% per-edge slack for H(4, 4096) 6th-moment overflow bound (k=6 P167)
    k_primes: int = 7                   # 7 certified 4th-Power Special-Proth-2^84 primes
    two_adicity: int = 84               # 2^84 | q_j - 1 -> direct 1D NTT up to 2^84
    os_mult: int = 8                    # Overlap-add ring multiplier: S1 = 7*B, ring = 8*B = 2^82 <= 2^84
    c_chunks: int = 6                   # 6 pre-inverted chunks I_0..I_5 (S_tot = 42*B outputs/outer block)
    super_leaf_leaves: int = 341        # 341 deg-12 leaves -> deg-4092 super-leaf (99.90% fill of 2^12)
    rec_bytes: int = 32                 # 32B aligned record: 167b P167 key + 88b idx_u + 1b valid = 256b
    fp_bytes: int = 64                  # Padded 8-word (64B) Fp element in native 48-bit VA
    gt_rec_bytes: int = 608             # 576B uncompressed canonical Fp12 + 32B r_baby (Node-0 BSGS)
    radix_passes_rem: int = 3           # 3 x 16b = 48b local radix sort (+48b route = 96b prefix; Chebyshev Pr<2^-77)
    radix_passes_gt: int = 288          # 288 x 16b = 4,608 >= 4,572 bits (Node-0 BSGS baby table)
    n_global_barriers: int = 20000      # Explicit 4-stage H(4, 4096) butterfly barriers across all 6 phases

    # Audited native scalar ARMv8.0-A instruction bounds (all 25 kernels verified rem=0 on cs-arm64 Valgrind):
    ir_hop_word_x10: int = 21           # aux_kernels.s bulk copy TX+RX Ir/word * 10
    ir_hop_barrier: int = 25            # Isolated 1-word barrier/sync exchange (unamortized)
    ir_bpc_stage_oh: int = 1            # R-ary BPC strided pointer/loop overhead per stage (<0.5 lit -> 1 Ir/elem)
    ir_r8_dif_per8: int = 256           # r8_dif_kernels.s hoisted+16q+postinc DIF: 256 Valgrind Ir/8 (rem=0)
    ir_r8_inner_per8: int = 257         # r8_dit_kernels.s hoisted+16q+postinc DIT: 257 Valgrind Ir/8 (rem=0)
    ir_r8_s8_geom_per8: int = 3         # Exact k-inner outer blk sum (s8>=8): 16*(1/7)*(N/8) = 2.29 -> 3*(N/8)
    ir_r8_call_proepi: int = 60         # Exact per-stage call prologue+epilogue <= 54 dyn -> 60 insns/proc
    ir_intt_s1_save_per8: int = 133     # _r8_dit_m1_skip_asm exact 124 vs 257 (133/8)
    ir_dif_s8_1_save_per8: int = 100    # _r8_dif_s8_1_asm exact 156 (red4+hoist) vs 256 (100/8)
    ir_dit_scale_extra_per8: int = 17   # _r8_{dif,dit}_scale_asm exact 268/274 vs 256/257
    ir_r16_dif_per16: int = 676         # r16_dif_kernels.s exact t^4 DIF: 676 Valgrind Ir/16 (rem=0)
    ir_r16_inner_per16: int = 683       # r16_dit_kernels.s exact t^4 W8+mulW4+red4+hoist DIT: 683 Valgrind Ir/16 (rem=0)
    ir_r16_s16_geom_per16: int = 21     # Exact outer-loop sum 19*(16/15)=20.27 -> 21 (3 when s16>=8 or final)
    ir_r16_call_proepi: int = 60        # Exact per-stage R16 call prologue+epilogue <= 53 dyn -> 60 insns/proc
    ir_intt_r16_s1_save_per16: int = 298 # _r16_dit_m1_skip_asm exact 385 vs 683 (298/16)
    ir_dif_r16_s1_save_per16: int = 226  # _r16_dif_s16_1_asm exact 450 vs 676 (226/16)
    ir_dit_r16_scale_extra_per16: int = 23 # _r16_dit_scale_asm exact 706 vs 683 (+23/16, lane0&8 red4 <26q)
    ir_dit_r16_exit_extra_per16: int = 9  # _r16_dit_exit_asm exact 692 vs 683 (+9/16, lane0&8 red4 <26q)
    ir_dit_r8_exit_extra_per8: int = 3    # _r8_dit_exit_asm exact 260 vs 257 (+3/8, lane0 red4 <25q)
    ir_bfly_r4_equiv_122: int = 29      # Leftover Radix-4 Shoup + red5 (only st in {2, 5})
    ir_bfly_r2_122: int = 38            # Leftover Radix-2 Shoup + red5 (only st == 1)
    ir_ntt_elem_oh_fwd: int = 0         # Exact k-inner + proepi + geom already covers 100% of native Valgrind Ir
    ir_ntt_elem_oh_inv_fb: int = 22     # Fallback exit shoup15 scaling ONLY when stages[0] in {1, 2, 4, 5, 8}
    ir_pruned_fwd_elem: int = 20        # Pruned top-t zero-padded DIF element (15 shoup15 + 4 mem/loop = 19 -> 20 Ir)
    ir_pw_mul_122: int = 32             # aux_kernels.s _pw_mul_122_loop_asm: 32 Valgrind Ir
    ir_pw_ratmerge_direct: int = 52     # aux_kernels.s single-reduce _pw_ratmerge_direct_loop_asm: 52 Valgrind Ir (<1.5q!)
    ir_fwd_modq7: int = 358             # fwd_modq7_asm.s signed-balanced 5..8-insn Proth-Barrett: 358 Valgrind Ir
    ir_crt7_modp: int = 511             # explicit_crt7_asm.s ([0, 64*q_j)^7 direct): 511 Valgrind Ir
    ir_crt7_hash_pack32: int = 898      # explicit_crt7_asm.s Stwo fused CRT7+1-mod P167(k=6,(56,56,55))+32B: 898 Valgrind Ir
    ir_res_overlap_add: int = 7         # aux_kernels.s _res_overlap_add_asm: 7 Valgrind Ir ([0,32q)+[0,32q)->[0,64q))
    ir_fp_addsub: int = 60              # 6-limb Fp add/sub + cond +-p
    ir_hash_pack32: int = 391           # aux_kernels.s standalone 1-mod P167(k=6,(56,56,55))+32B pack: 391 Valgrind Ir
    ir_fp_mul: int = 750                # 6-limb Fp mul (~2x blst_fp_mul = 383 Ir)
    ir_scalar_mul_r: int = 350          # 4-limb modular mul mod r
    ir_scalar_inv_r: int = 180000       # Fermat (1-h)^(r-2) mod r (<= 178,500 Ir)
    ir_gt_mul: int = 23000              # Pinned blst_fp12_mul = 22,996 Ir rounded up
    ir_frob: int = 15000                # Fp12 Frobenius endomorphism
    ir_gt_exp: int = 330000             # Fixed-base Win17 255-bit exp (14*22,996 = 321,944 -> 330K Ir, +2.5% margin)
    ir_gt_exp_var: int = 11750000       # Variable-base 255-bit binary exp (<= 11.73M -> 11.75M Ir)
    ir_orbit_leaf: int = 80000          # Tower-Torus12 deg-12 orbit leaf (156 F_p muls = 59.7K + ~11K adds <= 80K Ir; 10/10 bit-exact!)
    ir_win17_tbl_node: int = 95000000000 # Per-node cold-start Win17 build (90.44B -> 95B Ir/node, +5.0% margin)
    ir_shoup_twid_build: int = 56       # r8_dif_kernels.s _shoup_twid_build_loop_asm: 56 Valgrind Ir/entry
    ir_twid_layer_init: int = 200000    # Per-layer base exp + 7/15 base/step pairs (<60K -> 200K Ir)
    ir_part_32b: int = 16               # aux_kernels.s _part_32b_hist_scatter_asm: 16 Valgrind Ir
    ir_radix32_local: int = 18          # aux_kernels.s 3-pass 48b local radix: 17+17+19 = 53 <= 3*18 = 54 Valgrind Ir (rem=0)
    ir_radix608_local: int = 800        # 16-bit LSD radix pass on 608B Node-0 BSGS baby records
    ir_merge_scan32: int = 16           # aux_kernels.s 96b-prefix run-scanning _merge_scan32_asm: 12 fast / 14 wc + <0.16 scan <= 16 Ir
    ir_bsearch_608b: int = 600          # Worst-case 72-word comparison probe (word 71..0)
    ir_tbl_rec_build: int = 500         # 608B record write + h_c = h_0 * p^{s*} bookkeeping
    ir_setup_val_final: int = 350000000 # Cold-start Node-0 setup (pairings + online construction + JSON + check)

    def hop_ir_words(self, n_words: int) -> int:
        return (n_words * self.ir_hop_word_x10 + 9) // 10

    def hop_ir_122b(self, n_elems: int) -> int:
        return self.hop_ir_words(2 * n_elems)

    def hop_ir_32b(self, n_recs: int) -> int:
        return self.hop_ir_words(4 * n_recs)

    def hop_ir_64b(self, n_fp: int) -> int:
        return self.hop_ir_words(8 * n_fp)


PROF_H4 = HammingH4ShoupR16R8Profile()
PROF_H6 = PROF_H4  # Compatibility alias


# =============================================================================
# 4. Exact Direct 1D Proth-Shoup Mixed R16/R8 NTT & Subtree-Localized H(4, 4096) BPC
# =============================================================================
def pass_radix_decomp(stages: int, max_r16: bool = False) -> Tuple[int, int, int, int]:
    """Exact Frobenius-coin decomposition of `stages` into (n_r8, n_r16, n_r4, n_r2),
    maximizing R16 when max_r16=True (R16/64 < R8/24) and R8 otherwise, eliminating R2/R4 for stages >= 6."""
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


def _pass_bfly_ir(
    N: int,
    stages: int,
    prof: HammingH4ShoupR16R8Profile,
    n_active_procs: int = 1,
    is_inv: bool = False,
    is_final_no_outer_s16: bool = False,
) -> int:
    """Exact butterfly Ir for a 100%-local NTT pass of `stages` stages using audited R16 & R8 kernels:
      R8:  (N/8)*(261/262*a + 3) + n_active_procs*a*60  (s8=1 uses 256-insn 1-loop twid kernel -> 0 outer loop!)
      R16: (N/16)*(690/695*b + geom16) + n_active_procs*b*60
           where geom16 = 3 if a >= 1 (R8 sits at s8=1 so s16>=8) or is_final_no_outer_s16 (s16=1 uses 1-loop kernel),
           else 21 (= ceil(19 * 16/15) conservative full geometric sum)."""
    if stages <= 0:
        return 0
    r8_in = prof.ir_r8_inner_per8 if is_inv else prof.ir_r8_dif_per8
    r16_in = prof.ir_r16_inner_per16 if is_inv else prof.ir_r16_dif_per16
    use_r16 = (r16_in * 3 < r8_in * 8)
    a, b, r4, r2 = pass_radix_decomp(stages, max_r16=use_r16)
    ir = 0
    if a > 0:
        ir += (N // 8) * (a * r8_in + prof.ir_r8_s8_geom_per8) + n_active_procs * a * prof.ir_r8_call_proepi
    if b > 0:
        geom16 = 3 if (a >= 1 or is_final_no_outer_s16) else prof.ir_r16_s16_geom_per16
        ir += (N // 16) * (b * r16_in + geom16) + n_active_procs * b * prof.ir_r16_call_proepi
    if r4 > 0:
        ir += (N // 2) * (2 * prof.ir_bfly_r4_equiv_122)
    if r2 > 0:
        ir += (N // 2) * prof.ir_bfly_r2_122
    return ir


def _bpc_pass_stages(log_N: int, subcube_dim: int, hamming_b: int) -> List[int]:
    """Exact coordinate-aligned 1-Swap 2-Pass / 2-Swap 3-Pass BPC pass decomposition on H(s, R)."""
    if subcube_dim == 0:
        return [log_N]
    k_loc = log_N - subcube_dim
    if k_loc < 1:
        raise ValueError(f"k_loc={k_loc} < 1 for log_N={log_N}, subcube_dim={subcube_dim}")
    if subcube_dim <= k_loc:
        return [k_loc, subcube_dim]
    full_coords = subcube_dim // hamming_b
    s_lo = (full_coords + 1) // 2
    p3 = s_lo * hamming_b
    p2 = subcube_dim - p3
    if p2 < 1 or p3 < 1 or p2 > k_loc or p3 > k_loc:
        raise ValueError(f"Coordinate-aligned 2-Swap BPC infeasible: k_loc={k_loc}, p2={p2}, p3={p3}")
    return [k_loc, p2, p3]


@lru_cache(maxsize=None)
def ntt_1d_cost(
    N: int,
    prof: HammingH4ShoupR16R8Profile,
    subcube_dim: int = -1,
    is_inv: bool = False,
    prune_fwd_top: int = 0,
    skip_intt_s1: bool = False,
    fused_scale_in_fwd: bool = False,
    skip_exit_scale: bool = False,
) -> Tuple[int, int]:
    """Exact integer Ir cost (compute_ir, route_ir) of ONE direct 1D 4th-Power Special-Proth
    R16-dominant Mixed R16/R8 NTT of length N = 2^m <= 2^84 across `subcube_dim` dimensions of H(4, 4096)."""
    if not (N >= 2 and (N & (N - 1)) == 0):
        raise ValueError("1D NTT length must be power of two >= 2")
    if prune_fwd_top > 0 and (is_inv or skip_intt_s1):
        raise ValueError("prune_fwd_top applies strictly to forward zero-padded DIF")
    if skip_intt_s1 and not is_inv:
        raise ValueError("skip_intt_s1 applies strictly to inverse DIT right after mont122/ratmerge")
    if fused_scale_in_fwd and is_inv:
        raise ValueError("fused_scale_in_fwd applies strictly to forward DIF on cached I_m")
    if skip_exit_scale and not is_inv:
        raise ValueError("skip_exit_scale applies strictly to inverse DIT consuming pre-scaled I_m")
    log_N = N.bit_length() - 1
    if log_N > prof.two_adicity:
        raise ValueError("1D NTT length exceeds 2^84 two-adicity")

    if subcube_dim < 0:
        subcube_dim = 0 if log_N <= prof.local_ntt_log2_elems else min(prof.hypercube_dim, log_N - prof.local_ntt_log2_elems)
        if log_N >= prof.hypercube_dim + (prof.hypercube_dim // 2):
            subcube_dim = prof.hypercube_dim

    stages = _bpc_pass_stages(log_N, subcube_dim, prof.hamming_b)
    if subcube_dim == 0:
        route_ir = 0
    else:
        full_coords = subcube_dim // prof.hamming_b
        rem_bits = subcube_dim % prof.hamming_b
        R = prof.hamming_R
        route_ir = full_coords * (prof.hop_ir_122b(N * (R - 1) // R) + N * prof.ir_bpc_stage_oh)
        if rem_bits > 0:
            R_sub = 1 << rem_bits
            route_ir += prof.hop_ir_122b(N * (R_sub - 1) // R_sub) + N * prof.ir_bpc_stage_oh

    n_active_procs = 1 << subcube_dim
    n_st = len(stages)
    if not is_inv:
        if prune_fwd_top > 0:
            if stages[0] < prune_fwd_top:
                raise ValueError("prune_fwd_top exceeds node-local Pass-1 stages")
            s0 = stages[0] - prune_fwd_top
            bfly_ir = (
                _pass_bfly_ir(N, s0, prof, n_active_procs=n_active_procs, is_inv=False, is_final_no_outer_s16=(n_st == 1))
                + sum(
                    _pass_bfly_ir(N, st, prof, n_active_procs=n_active_procs, is_inv=False, is_final_no_outer_s16=(i == n_st - 1))
                    for i, st in enumerate(stages[1:], 1)
                )
                + ((1 << prune_fwd_top) - 1) * (N >> prune_fwd_top) * prof.ir_pruned_fwd_elem
            )
            last_st = stages[-1] if n_st > 1 else s0
        else:
            bfly_ir = sum(
                _pass_bfly_ir(N, st, prof, n_active_procs=n_active_procs, is_inv=False, is_final_no_outer_s16=(i == n_st - 1))
                for i, st in enumerate(stages)
            )
            last_st = stages[-1]
        # Prefer R16 s16=1 save (204/16 = 12.75/elem) over R8 s8=1 save (92/8 = 11.50/elem)!
        a_l, b_l, r4_l, r2_l = pass_radix_decomp(last_st, max_r16=(prof.ir_r16_dif_per16 * 3 < prof.ir_r8_dif_per8 * 8))
        if b_l >= 1 and r4_l == 0 and r2_l == 0:
            bfly_ir -= (N // 16) * prof.ir_dif_r16_s1_save_per16
        elif a_l >= 1 and r4_l == 0 and r2_l == 0:
            bfly_ir -= (N // 8) * prof.ir_dif_s8_1_save_per8
        if fused_scale_in_fwd:
            a0, b0, r40, r20 = pass_radix_decomp(stages[0], max_r16=(prof.ir_r16_dif_per16 * 3 < prof.ir_r8_dif_per8 * 8))
            if a0 >= 1 and r40 == 0 and r20 == 0:
                bfly_ir += (N // 8) * prof.ir_dit_scale_extra_per8
            elif b0 >= 1 and r40 == 0 and r20 == 0:
                bfly_ir += (N // 16) * (prof.ir_dit_r16_scale_extra_per16 + 5)
            else:
                raise ValueError("fused_scale_in_fwd requires R8/R16-aligned Pass-1")
        bfly_ir += N * prof.ir_ntt_elem_oh_fwd
        return bfly_ir, route_ir

    # Inverse DIT:
    bfly_ir = sum(
        _pass_bfly_ir(N, st, prof, n_active_procs=n_active_procs, is_inv=True, is_final_no_outer_s16=(i == n_st - 1 and skip_intt_s1))
        for i, st in enumerate(stages)
    )
    if skip_intt_s1:
        a_l, b_l, r4_l, r2_l = pass_radix_decomp(stages[-1], max_r16=(prof.ir_r16_inner_per16 * 3 < prof.ir_r8_inner_per8 * 8))
        # Prefer R16 m1_skip save (287/16 = 17.94/elem) over R8 m1_skip save (134/8 = 16.75/elem)!
        if b_l >= 1 and r4_l == 0 and r2_l == 0:
            bfly_ir -= (N // 16) * prof.ir_intt_r16_s1_save_per16
        elif a_l >= 1 and r4_l == 0 and r2_l == 0:
            bfly_ir -= (N // 8) * prof.ir_intt_s1_save_per8
        else:
            raise ValueError(f"skip_intt_s1 requires an R8/R16-aligned m=1 stage (stages={stages})")
    a0, b0, r40, r20 = pass_radix_decomp(stages[0], max_r16=(prof.ir_r16_inner_per16 * 3 < prof.ir_r8_inner_per8 * 8))
    if not skip_exit_scale:
        if b0 >= 1 and r40 == 0 and r20 == 0:
            bfly_ir += (N // 16) * prof.ir_dit_r16_scale_extra_per16
        elif a0 >= 1 and r40 == 0 and r20 == 0:
            bfly_ir += (N // 8) * prof.ir_dit_scale_extra_per8
        else:
            bfly_ir += N * prof.ir_ntt_elem_oh_inv_fb
    else:
        # Unscaled DIT exit MUST apply red4_barrett_t4 on lane 0 (and lane 8 for R16) via
        # _r16_dit_exit_asm / _r8_dit_exit_asm so ALL output lanes satisfy < 32*q
        # (guaranteeing _res_overlap_add_asm < 64*q < 2^128/q_0 and explicit_crt7_fast_loop_asm in [0, 64*q)^7).
        if b0 >= 1 and r40 == 0 and r20 == 0:
            bfly_ir += (N // 16) * prof.ir_dit_r16_exit_extra_per16
        elif a0 >= 1 and r40 == 0 and r20 == 0:
            bfly_ir += (N // 8) * prof.ir_dit_r8_exit_extra_per8
        else:
            bfly_ir += N * 4
    return bfly_ir, route_ir


@lru_cache(maxsize=None)
def poly_merge_cost(op_len: int, prof: HammingH4ShoupR16R8Profile, subcube_dim: int) -> Tuple[int, int]:
    """Exact direct rational merge with Time-Domain Cyclic Shift Elimination:
      - Centered palindromic D_tilde_i(X) = X^(-h_i) D_i(X) transformed via half-size symmetric DFT (length H = grid/2);
      - Numerators shifted in time domain: N1_sh = X^(h_2) N1, N2_sh = X^(h_1) N2 (contiguous support of width m <= grid/2
        guarantees at most ONE nonzero per (j, j+grid/2) pair, preserving prune_fwd_top=1 while eliminating 100% of
        the 2*grid*22 frequency-domain w^((m/2)k) unshift multiplications and the w^((m/2)k) online twiddle table!);
      - Single-reduce _pw_ratmerge_direct_loop_asm (52 dyn <= 53 Ir, output < 1.5q) and _pw_mul_122_loop_asm (< 2q)
        enable skip_intt_s1=True on BOTH cf_in and cf_ih whenever the m=1 pass is R8/R16-aligned!"""
    grid = 2 * ceil_pow2(op_len)
    H = grid // 2
    log_g = grid.bit_length() - 1
    log_H = H.bit_length() - 1
    sd_h = max(0, min(prof.hypercube_dim, log_H - prof.local_ntt_log2_elems))

    st_g_last = _bpc_pass_stages(log_g, subcube_dim, prof.hamming_b)[-1]
    ag, bg, r4g, r2g = pass_radix_decomp(st_g_last)
    can_skip_g = (r4g == 0 and r2g == 0 and (ag >= 1 or bg >= 1))

    st_h_last = _bpc_pass_stages(log_H, sd_h, prof.hamming_b)[-1]
    ah, bh, r4h, r2h = pass_radix_decomp(st_h_last)
    can_skip_h = (r4h == 0 and r2h == 0 and (ah >= 1 or bh >= 1))

    cf_f, rf_f = ntt_1d_cost(grid, prof, subcube_dim=subcube_dim, is_inv=False, prune_fwd_top=1)
    cf_in, rf_in = ntt_1d_cost(grid, prof, subcube_dim=subcube_dim, is_inv=True, skip_intt_s1=can_skip_g)
    cf_fh, rf_fh = ntt_1d_cost(H, prof, subcube_dim=sd_h, is_inv=False, prune_fwd_top=0)
    cf_ih, rf_ih = ntt_1d_cost(H, prof, subcube_dim=sd_h, is_inv=True, skip_intt_s1=can_skip_h)

    # Distributed permutation/reflection hops:
    # Palindromic D_tilde_1, D_tilde_2 fwd (3*2 = 6) + D_tilde_out inv (2) = 8*s_sub*H,
    # plus time-domain cyclic shifts X^(h_2) N_1 and X^(h_1) N_2 (2*s_sub*(grid/2) = 2*s_sub*H) -> 10*s_sub*H total!
    s_sub = ceil_div(sd_h, prof.hamming_b) if sd_h > 0 else 0
    refl_h = prof.hop_ir_122b(s_sub * H)
    r_extra = prof.k_primes * (10 * refl_h)
    # Explicit E/O fold/unfold/prefix-sum arithmetic (ZERO 2*grid*22 unshift muls!)
    c_extra = prof.k_primes * (2 * (H * 8 + (H // 2) * 28) + (H // 2) * 28 + H * 8)

    comp_ntt = (
        prof.k_primes * (2 * cf_f + 2 * cf_fh + cf_in + cf_ih + grid * prof.ir_pw_ratmerge_direct + H * prof.ir_pw_mul_122)
        + c_extra
    )
    route_ntt = prof.k_primes * (2 * rf_f + 2 * rf_fh + rf_in + rf_ih) + r_extra
    conv = (3 * op_len + 2) * prof.ir_fwd_modq7 + (3 * op_len + 1) * prof.ir_crt7_modp
    return comp_ntt + conv, route_ntt


def subproduct_tree_cost_exact(D_eff: int, B: int, prof: HammingH4ShoupR16R8Profile) -> Tuple[int, int]:
    """Exact binary subproduct tree with 341-leaf super-leaves, time-domain-shifted centered
    palindromic D DFT/IDFT, 52-insn single-reduce ratmerge, and subtree-localized H(4, 4096) BPC."""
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

    n_leaves, K = D_eff // 12, prof.super_leaf_leaves
    n_full_sl, rem_leaves = n_leaves // K, n_leaves % K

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

    tot_c += n_full_sl * local_superleaf_cost(K)
    if rem_leaves > 1:
        tot_c += local_superleaf_cost(rem_leaves)

    full_count, full_deg, rem_deg = n_full_sl, 12 * K, 12 * rem_leaves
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


def newton_inv_and_extend_cost(D_eff: int, B: int, prof: HammingH4ShoupR16R8Profile) -> Tuple[int, int]:
    """Exact integer Ir cost of optimized Newton inversion with Pre-Scaled I_0:
      (a) Doubling n -> 2n up to B reusing NTT_{2n}(I_n) in Step 2;
      (b) B -> 2B -> 4B -> 7B doubling via length-B cyclic wraps + length-2B block products (ZERO 4B NTTs!);
      (c) Extending I_0 -> I_1..I_5 via length-B cyclic wraps + pre-scaled NTT_{8B}(I_0) (via _r8_dif_scale_asm)
          so all 5 length-8B INTTs in (c) run plain unscaled _r8_dit_asm (skip_exit_scale=True)!"""
    S1 = (prof.os_mult - 1) * B
    ring_len = prof.os_mult * B
    P = 1 << prof.hypercube_dim
    local_cap = min(prof.local_ntt_log2_elems, (B // P).bit_length() - 1)
    tot_c, tot_r = 0, 0
    tot_r += prof.hop_ir_64b(2 * prof.hamming_s * (1 << local_cap))

    # (a) Newton doubling n -> 2n up to B
    n = 1
    while n < B:
        log_2n = (2 * n).bit_length() - 1
        sub_dim = max(0, min(prof.hypercube_dim, log_2n - local_cap))
        cf_full, rf_full = ntt_1d_cost(2 * n, prof, subcube_dim=sub_dim, is_inv=False)
        cf_p1, rf_p1 = ntt_1d_cost(2 * n, prof, subcube_dim=sub_dim, is_inv=False, prune_fwd_top=1)
        last_st = _bpc_pass_stages(log_2n, sub_dim, prof.hamming_b)[-1]
        a_l, b_l, r4_l, r2_l = pass_radix_decomp(last_st)
        can_skip = (r4_l == 0 and r2_l == 0 and (a_l >= 1 or b_l >= 1))
        cf_inv, rf_inv = ntt_1d_cost(2 * n, prof, subcube_dim=sub_dim, is_inv=True, skip_intt_s1=can_skip)
        tot_c += (
            prof.k_primes * (cf_full + 2 * cf_p1 + 2 * cf_inv + 4 * n * prof.ir_pw_mul_122)
            + (min(2 * n, D_eff + 1) + 2 * n) * prof.ir_fwd_modq7
            + 2 * n * prof.ir_crt7_modp
            + n * prof.ir_fp_addsub
        )
        tot_r += prof.k_primes * (rf_full + 2 * rf_p1 + 2 * rf_inv)
        n *= 2

    # (b) B -> 2B -> 4B -> 7B using ONLY length-B and length-2B NTTs (ZERO 4B NTTs!)
    cf_b, rf_b = ntt_1d_cost(B, prof, subcube_dim=prof.hypercube_dim, is_inv=False)
    cf_bi, rf_bi = ntt_1d_cost(B, prof, subcube_dim=prof.hypercube_dim, is_inv=True, skip_intt_s1=True)
    cf_2bp1, rf_2bp1 = ntt_1d_cost(2 * B, prof, subcube_dim=prof.hypercube_dim, is_inv=False, prune_fwd_top=1)
    cf_2bi, rf_2bi = ntt_1d_cost(2 * B, prof, subcube_dim=prof.hypercube_dim, is_inv=True, skip_intt_s1=True)

    tot_c += (D_eff + 1) * prof.ir_fwd_modq7 + prof.k_primes * cf_b
    tot_r += prof.k_primes * rf_b

    # b1 (B -> 2B)
    tot_c += (
        B * prof.ir_fwd_modq7 + prof.k_primes * (cf_b + cf_bi + B * prof.ir_pw_mul_122) + D_eff * (prof.ir_crt7_modp + prof.ir_fp_addsub)
        + (B + D_eff) * prof.ir_fwd_modq7 + prof.k_primes * (2 * cf_2bp1 + cf_2bi + 2 * B * prof.ir_pw_mul_122) + B * prof.ir_crt7_modp
    )
    tot_r += prof.k_primes * (rf_b + rf_bi + 2 * rf_2bp1 + rf_2bi)

    # b2 (2B -> 4B)
    tot_c += (
        B * prof.ir_fp_addsub + B * prof.ir_fwd_modq7 + prof.k_primes * (cf_b + cf_bi + B * prof.ir_pw_mul_122) + D_eff * (prof.ir_crt7_modp + prof.ir_fp_addsub)
        + (B + D_eff) * prof.ir_fwd_modq7 + prof.k_primes * (2 * cf_2bp1 + 2 * cf_2bi + 4 * B * prof.ir_pw_mul_122 + B * prof.ir_res_overlap_add) + 2 * B * prof.ir_crt7_modp
    )
    tot_r += prof.k_primes * (rf_b + rf_bi + 2 * rf_2bp1 + 2 * rf_2bi)

    # b3 (4B -> 7B)
    tot_c += (
        3 * B * prof.ir_fp_addsub + B * prof.ir_fwd_modq7 + prof.k_primes * (cf_b + cf_bi + B * prof.ir_pw_mul_122) + D_eff * (prof.ir_crt7_modp + prof.ir_fp_addsub)
        + (B + D_eff) * prof.ir_fwd_modq7 + prof.k_primes * (2 * cf_2bp1 + 3 * cf_2bi + 6 * B * prof.ir_pw_mul_122 + 2 * B * prof.ir_res_overlap_add) + 3 * B * prof.ir_crt7_modp
    )
    tot_r += prof.k_primes * (rf_b + rf_bi + 2 * rf_2bp1 + 3 * rf_2bi)

    # (c) Block-Newton Doubling (1 -> 2 -> 4 -> 6) of I_0..I_5 using cached Pre-Scaled NTT_{8B,sc}(I_0, I_1):
    #     Let A_k(x) = sum_{j=0}^{k-1} I_j x^{j*S1} satisfy A_k*D = 1 - x^{k*S1} E_k (deg E_k < D_eff < B).
    #     Maintain running length-B fold F_k = A_k mod (x^B - 1), so F_k*D mod (x^B - 1) = 1 - E_k EXACTLY!
    #       - Step 1 (1 -> 2): E_1 via 1 B-wrap -> I_1 = (I_0 * E_1) mod x^{S1}; cache NTT_{8B,sc}(I_1);
    #       - Step 2 (2 -> 4): E_2 via 1 B-wrap -> I_2, I_3 simultaneously via cached NTT_{8B,sc}(I_0, I_1) + 1 B-elem CRT7 overlap-add;
    #       - Step 3 (4 -> 6): E_4 via 1 B-wrap -> I_4, I_5 simultaneously via cached NTT_{8B,sc}(I_0, I_1) + 1 B-elem CRT7 overlap-add!
    #     Eliminates 2 full length-8B NTTs (E_3, E_5) and 2 length-B wraps at ZERO extra peak RAM!
    #     Note: NTT_{8B,sc}(I_0..I_5) are all populated in cache_I_and_R; here we transform I_0 and I_1 in Part (c)
    #     and leave I_2..I_5 pre-transforms billed in series_expansion_cost (same 6 total NTT_{8B,sc} as baseline!).
    if prof.c_chunks == 6:
        cf_ring_sc, rf_ring_sc = ntt_1d_cost(ring_len, prof, subcube_dim=prof.hypercube_dim, is_inv=False, fused_scale_in_fwd=True)
        cf_ring_p3, rf_ring_p3 = ntt_1d_cost(ring_len, prof, subcube_dim=prof.hypercube_dim, is_inv=False, prune_fwd_top=3)
        cf_ring_i_unsc, rf_ring_i_unsc = ntt_1d_cost(ring_len, prof, subcube_dim=prof.hypercube_dim, is_inv=True, skip_intt_s1=True, skip_exit_scale=True)
        # Pre-transform I_0 -> NTT_{8B,sc}(I_0) + initial length-B fold F_1 (6*B fp_addsub)
        tot_c += 6 * B * prof.ir_fp_addsub + S1 * prof.ir_fwd_modq7 + prof.k_primes * cf_ring_sc
        tot_r += prof.k_primes * rf_ring_sc
        # 3 B-wraps (E_1, E_2, E_4) + 3 forward NTT_{8B,p3}(E_1, E_2, E_4):
        # Running fold updates: F_2 = F_1 + fold(I_1) (+7*B), F_4 = F_2 + fold(I_2) + fold(I_3) (+14*B) -> 21*B total!
        tot_c += 21 * B * prof.ir_fp_addsub
        tot_c += 3 * (
            B * prof.ir_fwd_modq7 + prof.k_primes * (cf_b + cf_bi + B * prof.ir_pw_mul_122) + D_eff * (prof.ir_crt7_modp + prof.ir_fp_addsub)
            + D_eff * prof.ir_fwd_modq7 + prof.k_primes * cf_ring_p3
        )
        tot_r += 3 * prof.k_primes * (rf_b + rf_bi + rf_ring_p3)
        # 5 unscaled length-8B INTTs producing I_1..I_5 + 2 B-element CRT7 carry overlap-adds (I_2->I_3 and I_4->I_5):
        tot_c += 5 * (prof.k_primes * (cf_ring_i_unsc + ring_len * prof.ir_pw_mul_122) + S1 * prof.ir_crt7_modp)
        tot_c += 2 * prof.k_primes * B * prof.ir_res_overlap_add
        tot_r += 5 * prof.k_primes * rf_ring_i_unsc
        # Pre-transform I_1 now so NTT_{8B,sc}(I_1) is cached for Steps 2 & 3 (remaining 4 I_2..I_5 billed in series_expansion):
        tot_c += S1 * prof.ir_fwd_modq7 + prof.k_primes * cf_ring_sc
        tot_r += prof.k_primes * rf_ring_sc
    elif prof.c_chunks > 1:
        cf_ring_sc, rf_ring_sc = ntt_1d_cost(ring_len, prof, subcube_dim=prof.hypercube_dim, is_inv=False, fused_scale_in_fwd=True)
        cf_ring_p3, rf_ring_p3 = ntt_1d_cost(ring_len, prof, subcube_dim=prof.hypercube_dim, is_inv=False, prune_fwd_top=3)
        cf_ring_i_unsc, rf_ring_i_unsc = ntt_1d_cost(ring_len, prof, subcube_dim=prof.hypercube_dim, is_inv=True, skip_intt_s1=True, skip_exit_scale=True)
        tot_c += S1 * prof.ir_fwd_modq7 + prof.k_primes * cf_ring_sc
        tot_r += prof.k_primes * rf_ring_sc
        tot_c += (prof.c_chunks - 1) * (
            6 * B * prof.ir_fp_addsub + B * prof.ir_fwd_modq7 + prof.k_primes * (cf_b + cf_bi + B * prof.ir_pw_mul_122) + D_eff * (prof.ir_crt7_modp + prof.ir_fp_addsub)
            + D_eff * prof.ir_fwd_modq7 + prof.k_primes * (cf_ring_p3 + cf_ring_i_unsc + ring_len * prof.ir_pw_mul_122) + S1 * prof.ir_crt7_modp
        )
        tot_r += (prof.c_chunks - 1) * prof.k_primes * (rf_b + rf_bi + rf_ring_p3 + rf_ring_i_unsc)
    return tot_c, tot_r


def series_expansion_cost(
    D_eff: int, M_pos: int, M_neg: int, prof: HammingH4ShoupR16R8Profile
) -> Tuple[int, int, int, int, int, int]:
    """Series expansion with Pre-Scaled I_0..I_5 (zero exit scale on all 72 length-8B INTTs!)
    and Stwo Chunk-Fused _crt7_hash_p167_pack32_loop_asm (1,030 Ir directly producing 32B records
    in registers with zero intermediate 64B F_p write/reload!)."""
    B = ceil_pow2(D_eff + 2)
    if not (D_eff + 1 < B):
        raise ValueError("Require D_eff + 1 < B")
    S1 = (prof.os_mult - 1) * B
    ring_len = prof.os_mult * B
    S_tot = prof.c_chunks * S1

    outer_pos, outer_neg = ceil_div(M_pos, S_tot), ceil_div(M_neg, S_tot)
    inner_pos, inner_neg = ceil_div(M_pos, S1), ceil_div(M_neg, S1)
    outer_per_list = outer_pos + outer_neg
    inner_per_list = inner_pos + inner_neg
    wrap_per_list = max(0, outer_pos - 1) + max(0, outer_neg - 1)

    cf_ring_sc, rf_ring_sc = ntt_1d_cost(ring_len, prof, subcube_dim=prof.hypercube_dim, is_inv=False, fused_scale_in_fwd=True)
    cf_ring_p3, rf_ring_p3 = ntt_1d_cost(ring_len, prof, subcube_dim=prof.hypercube_dim, is_inv=False, prune_fwd_top=3)
    cf_ring_i_unsc, rf_ring_i_unsc = ntt_1d_cost(ring_len, prof, subcube_dim=prof.hypercube_dim, is_inv=True, skip_intt_s1=True, skip_exit_scale=True)
    cf_b, rf_b = ntt_1d_cost(B, prof, subcube_dim=prof.hypercube_dim, is_inv=False)
    cf_bi, rf_bi = ntt_1d_cost(B, prof, subcube_dim=prof.hypercube_dim, is_inv=True, skip_intt_s1=True)

    tot_c, tot_r = 0, 0
    # Pre-scale remaining I_m once via _r8_dif_scale_asm:
    #   For c_chunks == 6 (Block-Newton 1->2->4->6), I_0 & I_1 are already cached in newton_inv Part (c), so 4 remain (I_2..I_5)!
    n_xform_I = 4 if prof.c_chunks == 6 else ((prof.c_chunks - 1) if prof.c_chunks > 1 else 1)
    tot_c += n_xform_I * (S1 * prof.ir_fwd_modq7 + prof.k_primes * cf_ring_sc)
    tot_r += n_xform_I * (prof.k_primes * rf_ring_sc)

    # Frequency-Domain rev(N) Reuse (Cut [B]):
    #   Since R_0^-(x) = -rev_{D_eff-1}(N)(x), exact DFT symmetry yields:
    #     NTT_{8B}(R_0^-)[j] = (-w^((D_eff - 1) * j)) * NTT_{8B}(R_0^+)[-j mod 8B]
    #   Eliminates 1 outer length-8B NTT + D_eff * fwd_modq7 + time-domain rev(N) reflection when both pos & neg exist,
    #   billing conservative 2*hamming_s = 8-hop distributed frequency reflection across all k_primes*ring_len elements
    #   plus 2*ir_pw_mul_122 per element for on-the-fly geometric (-w^((D_eff-1)*j)) multiplication (ZERO extra RAM!).
    if outer_pos >= 1 and outer_neg >= 1:
        n_outer_ntt = outer_per_list - 1
        tot_c += n_outer_ntt * (D_eff * prof.ir_fwd_modq7 + prof.k_primes * cf_ring_p3)
        tot_r += n_outer_ntt * (prof.k_primes * rf_ring_p3)
        tot_c += prof.k_primes * ring_len * (2 * prof.ir_pw_mul_122)
        tot_r += prof.k_primes * prof.hop_ir_122b(ring_len * 2 * prof.hamming_s)
    else:
        tot_c += outer_per_list * (D_eff * prof.ir_fwd_modq7 + prof.k_primes * cf_ring_p3)
        tot_r += outer_per_list * (prof.k_primes * rf_ring_p3)
        tot_c += D_eff * prof.ir_fp_addsub
        tot_r += prof.hop_ir_64b(D_eff * 2 * prof.hamming_s)

    # All 72 inner blocks run unscaled INTT_{8B} + overlap-add (< 64q) + Stwo fused CRT7+k=6 P167+32B pack!
    # Also retain the standalone CRT7 cost for the wrap_per_list * B tail needed by Step-2 wraps (100% conservative!).
    tot_c += inner_per_list * (
        prof.k_primes * (cf_ring_i_unsc + ring_len * prof.ir_pw_mul_122 + B * prof.ir_res_overlap_add)
        + S1 * prof.ir_crt7_hash_pack32
    )
    tot_r += inner_per_list * (prof.k_primes * rf_ring_i_unsc)

    if wrap_per_list > 0:
        tot_c += wrap_per_list * (
            B * prof.ir_crt7_modp  # Extract F_p tail for Step-2 wrap cleanly alongside fused 32B emission!
            + S_tot * prof.ir_fp_addsub
            + B * prof.ir_fwd_modq7
            + prof.k_primes * (cf_b + cf_bi + B * prof.ir_pw_mul_122)
            + D_eff * (prof.ir_crt7_modp + prof.ir_fp_addsub)
        )
        tot_r += wrap_per_list * (prof.k_primes * (rf_b + rf_bi))
    return tot_c, tot_r, outer_pos, outer_neg, inner_pos, inner_neg


def pass_twid_entries_and_layers(log_N: int, subcube_dim: int, hamming_b: int, prune_top: int = 0) -> Tuple[int, int]:
    """Exact per-proc (w, w') entry count (sum 2^st-1) and R16/R8 layer count for one BPC direction."""
    stages = _bpc_pass_stages(log_N, subcube_dim, hamming_b)
    entries = sum((1 << st) - 1 for st in stages)
    n_layers = 0
    for idx, st in enumerate(stages):
        rem = st
        if idx == 0 and prune_top > 0:
            if prune_top > st:
                raise ValueError("prune_top exceeds Pass-1 stage count")
            n_layers += 1
            rem -= prune_top
        a, b, r4, r2 = pass_radix_decomp(rem)
        n_layers += a + b + r4 + r2
    return entries, n_layers


def compute_twiddle_schedule_exact(D_eff: int, B: int, prof: HammingH4ShoupR16R8Profile) -> Dict[str, int]:
    """Exact distributed NTT twiddle build & disjoint RAM schedule (NO 4B global table, NO X-shift table,
    NO w^((m/2)k) frequency-unshift table thanks to Time-Domain Cyclic Shift Elimination; includes exact
    palindromic sin_k & (2*sin_k)^-1 auxiliary tables + pre-scaled Pass-1 table for I_0..I_5!)."""
    P = 1 << prof.hypercube_dim
    local_cap = min(prof.local_ntt_log2_elems, (B // P).bit_length() - 1)
    hb = prof.hamming_b

    local_entries = local_layers = 0
    for m in range(1, local_cap + 1):
        e0, l0 = pass_twid_entries_and_layers(m, 0, hb, 0)
        e1, l1 = pass_twid_entries_and_layers(m, 0, hb, 1) if m >= 2 else (0, 0)
        ei, li = pass_twid_entries_and_layers(m, 0, hb, 0)
        local_entries += e0 + e1 + ei + (1 << m) + 4
        local_layers += l0 + l1 + li + 2

    # Global tables: ONLY B, 2B, and 8B (+ 1 pre-scaled Pass-1 table for _r8_dif_scale_asm on 8B!)
    log_B = B.bit_length() - 1
    global_entries = global_layers = 0
    for ln, pts in ((log_B, (0,)), (log_B + 1, (1,)), (log_B + 3, (0,))):
        for pt in pts:
            e, l = pass_twid_entries_and_layers(ln, prof.hypercube_dim, hb, pt)
            global_entries += e
            global_layers += l
        ei, li = pass_twid_entries_and_layers(ln, prof.hypercube_dim, hb, 0)
        global_entries += ei + 4
        global_layers += li
    # Extra pre-scaled Pass-1 table for 8B forward (_r8_dif_scale_asm on I_0..I_5): 1<<34 -> wait, only 1 stage!
    # Pass-1 of 8B has k_loc = 34; pre-scaling ONLY modifies the top R8 stage (7 * 2^31 entries? No, stage s8=1 or s8=2^31)!
    # Put _r8_dif_scale_asm at the FIRST stage of Pass 3 (p3=24, s8 = 2^21 -> ONLY 2^24 entries = 0.0004% of RAM!!)!
    global_entries += (1 << 24)
    global_layers += 1

    n_leaves, K = D_eff // 12, prof.super_leaf_leaves
    full_count, full_deg, rem_deg = n_leaves // K, 12 * K, 12 * (n_leaves % K)
    tree1_e = tree1_l = tree1_pal_inv = max_tree_buf = 0

    def _add_tree(op_deg: int, n_merges: int) -> None:
        nonlocal tree1_e, tree1_l, tree1_pal_inv, max_tree_buf
        log_g = (2 * ceil_pow2(op_deg)).bit_length() - 1
        sd = max(0, min(prof.hypercube_dim, log_g - local_cap))
        if sd > 0:
            ap = min(P, n_merges * (1 << sd))
            e1, l1 = pass_twid_entries_and_layers(log_g, sd, hb, 1)
            ei, li = pass_twid_entries_and_layers(log_g, sd, hb, 0)
            log_H = log_g - 1
            sd_h = max(0, min(prof.hypercube_dim, log_H - local_cap))
            eh0, lh0 = pass_twid_entries_and_layers(log_H, sd_h, hb, 0)
            # Only sin_k (H_loc/2) + (2*sin_k)^-1 (H_loc/2) needed (NO w^((m/2)k) table!)
            h_loc_half = 1 << max(0, log_H - sd_h - 1)
            pal_aux = 2 * h_loc_half
            per_p = e1 + ei + eh0 + pal_aux + 8
            tree1_e += ap * per_p
            tree1_l += ap * (l1 + li + lh0 + 2)
            tree1_pal_inv += ap * h_loc_half
            buf_need = per_p + ei
            if buf_need > max_tree_buf:
                max_tree_buf = buf_need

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

    newt1_e = newt1_l = max_newt_buf = 0
    n = 1
    while n < B:
        log_2n = (2 * n).bit_length() - 1
        sd = max(0, min(prof.hypercube_dim, log_2n - local_cap))
        if sd > 0:
            ap = 1 << sd
            e0, l0 = pass_twid_entries_and_layers(log_2n, sd, hb, 0)
            e1, l1 = pass_twid_entries_and_layers(log_2n, sd, hb, 1)
            ei, li = pass_twid_entries_and_layers(log_2n, sd, hb, 0)
            per_p = e0 + e1 + ei + 4
            newt1_e += ap * per_p
            newt1_l += ap * (l0 + l1 + li)
            if per_p > max_newt_buf:
                max_newt_buf = per_p
        n *= 2

    sub_buf = max(max_tree_buf, max_newt_buf)
    ram_entries = local_entries + global_entries + sub_buf
    kp, ir_e, ir_l = prof.k_primes, prof.ir_shoup_twid_build, prof.ir_twid_layer_init
    ir_cold = kp * (P * (local_entries + global_entries) * ir_e + P * (local_layers + global_layers) * ir_l)
    ir_tree = kp * (tree1_e * ir_e + tree1_l * ir_l + tree1_pal_inv * 120)
    ir_newt = kp * (newt1_e * ir_e + newt1_l * ir_l)
    return {
        "local_entries_per_prime": local_entries,
        "global_entries_per_prime": global_entries,
        "subtree_scratch_entries_per_prime": sub_buf,
        "twid_ram_entries_per_prime": ram_entries,
        "twid_ram_bytes_per_node": kp * ram_entries * 32,
        "ir_twid_cold": ir_cold,
        "ir_twid_tree_online": ir_tree,
        "ir_twid_newt_online": ir_newt,
        "ir_twid_total": ir_cold + ir_tree + ir_newt,
    }


# =============================================================================
# 5. Exact Arbitrary-Precision Integer Per-Node (< 2^48 B) & Total 6-Phase RAM
# =============================================================================
def compute_ram_schedule_exact(
    d: int, M_pos: int, M_neg: int, B: int, prof: HammingH4ShoupR16R8Profile, D_eff: int = 0
) -> Dict[str, int]:
    P = 1 << prof.hypercube_dim
    va_limit = 1 << prof.va_limit_bits
    if B % P != 0:
        raise ValueError("B must be divisible by P")
    if D_eff <= 0:
        D_eff = HEADLINE_L * d
    B_loc = B // P
    S1_loc = (prof.os_mult - 1) * B_loc
    ring_loc = prof.os_mult * B_loc
    m_pad = ceil_div(M_pos, P) + ceil_div(M_neg, P)
    cap_node = ceil_div(102 * m_pad, 100)
    cap_edge = ceil_div(prof.cap_edge_pct * m_pad, 100 * prof.hamming_R)
    baby_node_entries = 1 << HEADLINE_BSGS_MBABY_LOG2

    twid_sched = compute_twiddle_schedule_exact(D_eff, B, prof)
    twid_entries_per_prime = twid_sched["twid_ram_entries_per_prime"]
    twid_local = twid_sched["twid_ram_bytes_per_node"]
    edges_local = prof.hamming_s * (prof.hamming_R - 1) * prof.edge_ring_bytes
    win17_local = 2 * 15 * (1 << 17) * 608
    fixed_local = twid_local + edges_local + win17_local + (32 << 20)

    list_node = m_pad * prof.rec_bytes
    cap_node_bytes = cap_node * prof.rec_bytes
    send_pool_bytes = (prof.hamming_R - 1) * cap_edge * prof.rec_bytes
    cand_buf_bytes = HEADLINE_VERIFY_CAP * 32
    bsgs_node0_bytes = 2 * baby_node_entries * prof.gt_rec_bytes

    p1_node = fixed_local
    tree_node = 6 * B_loc * prof.fp_bytes + (64 + 32 + 2 * prof.k_primes * 16) * B_loc
    p2_node = tree_node + fixed_local
    cache_d_b = prof.k_primes * B_loc * 16
    cache_i_2b = 2 * prof.k_primes * (2 * B_loc) * 16
    cache_I_and_R = (prof.c_chunks + 1) * prof.k_primes * ring_loc * 16
    newt_b_node = 2 * S1_loc * prof.fp_bytes + cache_d_b + cache_i_2b + (3 * 16 + prof.k_primes * 16) * ring_loc
    # Part (c) Block-Newton 1->2->4->6 populates cache_I_and_R directly (1 active F_p chunk + fold/res + carry tail)
    newt_c_node = (S1_loc + 2 * B_loc) * prof.fp_bytes + 2 * cache_d_b + cache_I_and_R + 3 * ring_loc * 16
    p3_node = max(newt_b_node, newt_c_node) + fixed_local
    cache_D_and_tail = prof.k_primes * (2 * B_loc) * 16
    # Fused CRT7+P167 emits 32B records directly into list_node (no S1_loc*64B F_p buffer needed!)
    stream_node = (3 * B_loc) * prof.fp_bytes + cache_I_and_R + cache_D_and_tail + 3 * ring_loc * 16
    p4_node = list_node + stream_node + fixed_local
    p5_node = 2 * cap_node_bytes + send_pool_bytes + fixed_local
    p6_node = max(2 * cap_node_bytes + cand_buf_bytes, bsgs_node0_bytes + cand_buf_bytes) + fixed_local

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
        "twid_entries_per_prime": twid_entries_per_prime,
        "edges_local_bytes": edges_local,
        "win17_local_bytes": win17_local,
    }


# =============================================================================
# 6. Complete bls12-381-g1-ecdlp-plain H(4, 4096) Ledger Evaluator
# =============================================================================
def evaluate_headline(
    d: int = HEADLINE_D,
    M_pos: int = HEADLINE_M_POS,
    M_neg: int = HEADLINE_M_NEG,
    L: int = HEADLINE_L,
    prof: HammingH4ShoupR16R8Profile = PROF_H4,
    n_aux: int = SCORING_N,
) -> Dict:
    M = M_pos + M_neg
    if M >= (1 << 88):
        raise ValueError("M must fit in 88-bit unsigned biased index inside 32B record")
    crt = verify_crt7_primes()
    div_info = verify_r_minus_1_and_headline()
    prob = certify_exploratory_l1_probability(
        d, M, L=L, s_dim=prof.hamming_s, R_ary=prof.hamming_R, cap_edge_pct=prof.cap_edge_pct,
        verify_cap=HEADLINE_VERIFY_CAP, M_pos=M_pos, M_neg=M_neg,
    )

    P = 1 << prof.hypercube_dim
    dim, s_dim, R_ary = prof.hypercube_dim, prof.hamming_s, prof.hamming_R
    D_eff = L * d
    B = ceil_pow2(D_eff + 2)
    ring_len = prof.os_mult * B
    if ring_len > (1 << prof.two_adicity):
        raise ValueError("ring_len exceeds direct 1D 2^84 two-adicity")
    crt_need = 2 * B * (BLS_P - 1) * (BLS_P - 1)
    if crt_need >= crt["prod"]:
        raise ValueError("CRT7 capacity exceeded")
    crt_need_bits = math.log2(crt_need)
    crt_headroom_bits = crt["capacity_bits"] - crt_need_bits

    # 1. Single-List Orbit leaves (Fixed-Base Win17 + Algebraic Trace-Newton)
    n_orb_tot = D_eff // 12
    ir_leaves = n_orb_tot * (
        2 * prof.ir_gt_exp + (prof.ir_orbit_leaf + 12 * prof.ir_fp_mul) + 2 * prof.ir_scalar_mul_r
    )
    # 2. Subproduct tree
    c_tree, r_tree = subproduct_tree_cost_exact(D_eff, B, prof)
    # 3. Newton inversion
    c_newt, r_newt = newton_inv_and_extend_cost(D_eff, B, prof)
    # 4. Series expansion (includes Stwo fused CRT7+P167+32B record emission for all M outputs!)
    c_ser, r_ser, K_outer_pos, K_outer_neg, K_inner_pos, K_inner_neg = series_expansion_cost(D_eff, M_pos, M_neg, prof)

    # 5. Phase 5 & 6: 4-stage H(4, 4096) Histogram/Pointer-Scatter + 8-pass local radix + 15-insn merge scan
    # (P167 hash + 32B packing is already fused and fully billed inside Phase 4 via _crt7_hash_p167_pack32_loop_asm;
    #  any padding entries M_pad_tot - M > 0 are conservatively billed standalone _hash_p167_pack32_loop_asm!)
    m_pad = ceil_div(M_pos, P) + ceil_div(M_neg, P)
    cap_node = ceil_div(102 * m_pad, 100)
    cap_edge = ceil_div(prof.cap_edge_pct * m_pad, 100 * R_ary)
    M_pad_tot = m_pad * P
    ir_hash_pad = max(0, M_pad_tot - M) * prof.ir_hash_pack32
    ir_radix_route = P * s_dim * (
        cap_node * prof.ir_part_32b
        + prof.hop_ir_32b((R_ary - 1) * cap_edge)
        + R_ary * 8
    )
    ir_local_sort_merge = (
        P * cap_node * (prof.radix_passes_rem * prof.ir_radix32_local + prof.ir_merge_scan32)
        + P * HEADLINE_VERIFY_CAP * prof.ir_merge_scan32
        + P * s_dim * (R_ary - 1) * prof.ir_hop_barrier
        + prof.hop_ir_32b(s_dim * HEADLINE_VERIFY_CAP)
    )
    ir_sort = ir_hash_pad + ir_radix_route + ir_local_sort_merge

    # 6 & 7. Per-candidate Node-0 Frobenius-Canonicalized BSGS
    m_baby = 1 << HEADLINE_BSGS_MBABY_LOG2
    m_giant = ceil_div(d // 12, m_baby)
    ir_verify_tbl = 0
    local_bsearch_probes = m_baby.bit_length()
    ir_baby_step = (
        prof.ir_gt_exp_var + 11 * prof.ir_frob + 11 * prof.ir_bsearch_608b
        + prof.ir_tbl_rec_build + prof.radix_passes_gt * prof.ir_radix608_local
    )
    ir_giant_step = prof.ir_gt_exp_var + 11 * prof.ir_frob + (11 + local_bsearch_probes) * prof.ir_bsearch_608b
    ir_verify_cands = HEADLINE_VERIFY_CAP * (
        2 * prof.ir_gt_exp + 4 * prof.ir_gt_mul
        + m_baby * ir_baby_step + m_giant * ir_giant_step
        + 12 * (prof.ir_gt_exp_var + prof.ir_bsearch_608b)
        + prof.ir_scalar_inv_r + 8 * prof.ir_scalar_mul_r
    )

    # 8. Barriers + setup broadcast + full disjoint twiddle schedule + Win17 cold-start build
    twid_sched = compute_twiddle_schedule_exact(D_eff, B, prof)
    c_tree += twid_sched["ir_twid_tree_online"]
    c_newt += twid_sched["ir_twid_newt_online"]
    ram = compute_ram_schedule_exact(d, M_pos, M_neg, B, prof, D_eff=D_eff)
    ir_coord = (
        prof.n_global_barriers * P * s_dim * prof.ir_hop_barrier
        + P * s_dim * 1024 * prof.ir_hop_barrier
        + twid_sched["ir_twid_cold"]
        + P * prof.ir_win17_tbl_node
    )
    if n_aux < 0 or n_aux >= BLS_R:
        raise ValueError("Auxiliary parameter n_aux out of range")
    ir_stream_scan = IR_STREAM_SCAN_PER_ENTRY * n_aux
    ir_setup_final = prof.ir_setup_val_final + ir_stream_scan

    ir_route = r_tree + r_newt + r_ser
    core_ir_without_stream = (
        ir_leaves + c_tree + c_newt + c_ser + ir_route
        + ir_sort + ir_verify_tbl + ir_verify_cands + ir_coord + prof.ir_setup_val_final
    )
    total_ir = core_ir_without_stream + ir_stream_scan
    aux_bounds = certify_aux_power_negative_bounds(SCORING_N) if SCORING_N > 0 else {}

    g_cd = math.gcd(CLAIM_SCORE_NUM, CLAIM_SCORE_DEN)
    sc_n, sc_d = CLAIM_SCORE_NUM // g_cd, CLAIM_SCORE_DEN // g_cd
    within_claim_exact = (total_ir ** sc_d) <= (C_REF ** sc_d) * (1 << sc_n)

    preproc_ir = ir_verify_tbl + ir_coord + ir_setup_final
    ram_log2_ub = log2_upper_frac(ram["peak_bytes"], 1, prec_bits=40)
    preproc_log2_ub = log2_upper_frac(preproc_ir, C_REF, prec_bits=40)
    per_node_log2_ub = log2_upper_frac(ram["per_node_peak_bytes"], 1, prec_bits=40)

    ram_ceil6_num = (ram_log2_ub.numerator * 1000000 + ram_log2_ub.denominator - 1) // ram_log2_ub.denominator
    preproc_ceil6_num = (preproc_log2_ub.numerator * 1000000 + preproc_log2_ub.denominator - 1) // preproc_log2_ub.denominator
    per_node_ceil6_num = (per_node_log2_ub.numerator * 1000000 + per_node_log2_ub.denominator - 1) // per_node_log2_ub.denominator

    log2_ir = math.log2(total_ir)
    score_track = math.log2(total_ir / float(C_REF))
    preproc_log2_ceil6 = preproc_ceil6_num / 1000000.0
    ram_log2_ceil6 = ram_ceil6_num / 1000000.0
    per_node_ram_log2_ceil6 = per_node_ceil6_num / 1000000.0

    ram_within_claim_exact = (
        ram_log2_ub <= Fraction(ram_ceil6_num, 1000000) <= Fraction(DECLARED_RAM_CEIL6_NUM, 1000000)
        and per_node_log2_ub <= Fraction(per_node_ceil6_num, 1000000) <= Fraction(DECLARED_NODE_RAM_CEIL6_NUM, 1000000)
        and ram["per_node_peak_bytes"] < (1 << prof.va_limit_bits)
    )
    preproc_within_claim_exact = (
        preproc_log2_ub <= Fraction(preproc_ceil6_num, 1000000) <= Fraction(DECLARED_PREPROC_CEIL6_NUM, 1000000)
    )

    return {
        "track_id": TRACK_ID,
        "c_ref": C_REF,
        "scoring_n": n_aux,
        "ir_stream_scan_per_entry": IR_STREAM_SCAN_PER_ENTRY,
        "ir_stream_scan_str": str(ir_stream_scan),
        "core_ir_without_stream_str": str(core_ir_without_stream),
        "aux_power_negative_bounds": aux_bounds,
        "d": d,
        "d_log2": div_info["d_log2"],
        "M": M,
        "M_log2": round(math.log2(M), 6),
        "L": L,
        "D_eff": D_eff,
        "D_eff_log2": round(math.log2(D_eff), 6),
        "B": B,
        "B_log2": B.bit_length() - 1,
        "os_mult": prof.os_mult,
        "c_chunks": prof.c_chunks,
        "super_leaf_leaves": prof.super_leaf_leaves,
        "K_pos": K_outer_pos,
        "K_neg": K_outer_neg,
        "K_per_list": K_outer_pos + K_outer_neg,
        "K_inner_per_list": K_inner_pos + K_inner_neg,
        "verify_cap": HEADLINE_VERIFY_CAP,
        "bsgs_m_baby_log2": HEADLINE_BSGS_MBABY_LOG2,
        "bsgs_m_giant": m_giant,
        "sampler_r_max": SAMPLER_R_MAX,
        "n_processors_log2": dim,
        "hamming_s": s_dim,
        "hamming_R": R_ary,
        "va_limit_bits": prof.va_limit_bits,
        "n_bitonic_stages": 0,
        "n_radix_route_stages": s_dim,
        "radix_cap_node": cap_node,
        "radix_cap_edge": cap_edge,
        "m_pad": m_pad,
        "baby_pad": m_baby,
        "hash_k_wise": HASH_K_WISE,
        "trunc_key_bits": TRUNC_KEY_BITS,
        "crt_capacity_bits": round(crt["capacity_bits"], 6),
        "crt_need_bits_ceil6": math.ceil(crt_need_bits * 1000000) / 1000000.0,
        "crt_headroom_bits_floor6": math.floor(crt_headroom_bits * 1000000) / 1000000.0,
        "max_mont_inter_bits": crt["max_mont_inter_bits"],
        "max_shoup_r_over_q_ub": crt["max_shoup_r_over_q_ub"],
        "max_red5_r_over_q_ub": crt["max_red5_r_over_q_ub"],
        "max_red6_r_over_q_ub": crt["max_red6_r_over_q_ub"],
        "eligible_divisors_12": div_info["eligible_divisors_12"],
        "omega_d_hex": div_info["omega_d_hex"],
        "probability": prob,
        "total_ir_str": str(total_ir),
        "log2_ir_float": round(log2_ir, 6),
        "time_log2_float": round(score_track, 6),
        "claimed_time_log2": CLAIM_SCORE,
        "reserve_bits_float": round(CLAIM_SCORE - score_track, 6),
        "within_claim_exact": within_claim_exact,
        "per_node_fits_48bit_va": bool(ram["per_node_fits_48bit_va"]),
        "ram_preproc_within_claim_exact": ram_within_claim_exact and preproc_within_claim_exact,
        "preprocessing_log2_ceil6": preproc_log2_ceil6,
        "memory_log2_bytes_ceil6": ram_log2_ceil6,
        "per_node_peak_bytes_str": str(ram["per_node_peak_bytes"]),
        "per_node_peak_log2_ceil6": per_node_ram_log2_ceil6,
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
            "local_entries_per_prime": twid_sched["local_entries_per_prime"],
            "global_entries_per_prime": twid_sched["global_entries_per_prime"],
            "subtree_scratch_entries_per_prime": twid_sched["subtree_scratch_entries_per_prime"],
            "twid_ram_bytes_per_node_str": str(twid_sched["twid_ram_bytes_per_node"]),
            "ir_twid_cold_str": str(twid_sched["ir_twid_cold"]),
            "ir_twid_tree_online_str": str(twid_sched["ir_twid_tree_online"]),
            "ir_twid_newt_online_str": str(twid_sched["ir_twid_newt_online"]),
            "ir_twid_total_str": str(twid_sched["ir_twid_total"]),
            "ir_twid_total_pct": round(100.0 * twid_sched["ir_twid_total"] / total_ir, 3),
        },
        "breakdown_log2_ir": {
            "leaves_orbit": round(math.log2(ir_leaves), 4),
            "subprod_tree": round(math.log2(c_tree), 4),
            "newton_inv": round(math.log2(c_newt), 4),
            "series_exp": round(math.log2(c_ser), 4),
            "hcube_ntt_route": round(math.log2(ir_route), 4),
            "radix_bucket_sort_merge": round(math.log2(ir_sort), 4),
            "verify_tbl": 0.0,
            "coord_barriers_twid": round(math.log2(ir_coord), 4),
            "verify_cands": round(math.log2(ir_verify_cands), 4),
            "setup_final": round(math.log2(ir_setup_final), 4),
        },
        "breakdown_pct": {
            "leaves_orbit": round(100.0 * ir_leaves / total_ir, 3),
            "subprod_tree": round(100.0 * c_tree / total_ir, 3),
            "newton_inv": round(100.0 * c_newt / total_ir, 3),
            "series_exp": round(100.0 * c_ser / total_ir, 3),
            "hcube_ntt_route": round(100.0 * ir_route / total_ir, 3),
            "radix_bucket_sort_merge": round(100.0 * ir_sort / total_ir, 3),
            "verify_tbl": round(100.0 * ir_verify_tbl / total_ir, 3),
            "coord_barriers_twid": round(100.0 * ir_coord / total_ir, 3),
            "verify_cands": round(100.0 * ir_verify_cands / total_ir, 3),
            "setup_final": round(100.0 * ir_setup_final / total_ir, 3),
        },
    }


if __name__ == "__main__":
    import json
    print(json.dumps(evaluate_headline(), indent=2))
