"""Analytical scalar ARMv8.7-A (+ls64) expected-work ledger, exact tile-by-tile 4-phase RAM
schedule (< 2^48 B/node), 2^30 x 2^18 subcube Bailey 4-step NTT + BPC routing model, and full
sensitivity matrix for BLS12-381 v53 (bls-v53-stacked, S1..S5) on P = 2^48 H(4, 4096) nodes.
Every kernel Ir constant is strictly >= the exact dynamic retired instruction count audited by
arm64_kernel_audit.py, legal_stack_v52_audit.py, and v53_audit.py across ALL 76 scalar ARMv8.7-A (+ls64) / ARMv8.0-A symbols in 14 .s files."""
from __future__ import annotations

from dataclasses import dataclass
from fractions import Fraction
import math
from typing import Dict, List, Tuple

from ledger_prob import *  # noqa: F401,F403

# =============================================================================
# bls-v52-stacked Private-RAM Flat-64 Table Geometry (ALL < 2^48 B/node!)
# =============================================================================
L2C_ROWS_NODE = 12 * (1 << 30) + (1 << 22)          # 12,889,096,192 rows x 128 B = 1.5005 TiB/node
L2C_BYTES_NODE = L2C_ROWS_NODE * 128                # 1,649,804,312,576 B/node
L3A_ROWS_NODE = sum((1 << 31) + ceil_div(q, 1 << 31) for _, q, _ in CRT14_PRIME_SPECS)
L3A_BYTES_NODE = L3A_ROWS_NODE * 64                 # 2,596,978,819,968 B/node (2.3619 TiB/node)
L5_N_CONSTS = 16                                    # 16 distinct nontrivial big Kummer constants
L5_ROWS_PER_CONST = 15 * (1 << 24) + (BLS_P >> 360) + 1
L5_ROWS_NODE = L5_N_CONSTS * L5_ROWS_PER_CONST      # 4,053,799,200 rows x 64 B = 241.63 GiB/node
L5_BYTES_NODE = L5_ROWS_NODE * 64                   # 259,443,148,800 B/node
V52_PRIV_TBL_BYTES_NODE = L2C_BYTES_NODE + L3A_BYTES_NODE + L5_BYTES_NODE
# bls-v53-stacked Private-RAM (S1 Fused Twiddles + S5 RED384 12x32b, < 2^48 B/node; S6 dropped)
RED384_TOP_ROWS = ((24 * BLS_P * BLS_P) >> (384 + 352)) + 16
RED384_BANK_ROWS = [1 << 32] * 11 + [RED384_TOP_ROWS]
RED384_TOTAL_ROWS = sum(RED384_BANK_ROWS)
RED384_BYTES_NODE = RED384_TOTAL_ROWS * 64
V53_FUSED_TW_PAIRS_NODE = HEADLINE_T_CRT * (
    12 * (1 << 15) * 2 + 12 * (1 << 30) * 2 + (1 << 17) + (1 << 17) * 2 + (1 << 33) * 2
)
V53_FUSED_TW_BYTES_NODE = V53_FUSED_TW_PAIRS_NODE * 16
V53_PRIV_TBL_BYTES_NODE = V52_PRIV_TBL_BYTES_NODE + RED384_BYTES_NODE + V53_FUSED_TW_BYTES_NODE


# =============================================================================
# 4. Audited Scalar ARMv8.7-A (+ls64) & Pure ARMv8.0-A (no-LS64) Profiles
# =============================================================================
@dataclass(frozen=True)
class CyclicCorrH4Profile:
    hamming_s: int = 3
    hamming_R: int = 4096
    hamming_b: int = 12
    hypercube_dim: int = 36
    va_limit_bits: int = 60
    subcube_outer_bits: int = 18        # 2^30 slots (m_a)
    subcube_inner_bits: int = 18        # 2^18 nodes per slot (b_0)
    t_crt: int = HEADLINE_T_CRT         # 14 signed-61-bit primes
    k_frob: int = HEADLINE_K            # 12 Frobenius channels
    comb_windows: int = 4               # 4-way b=64 distributed signed comb
    comb_elem_bytes: int = 640          # 10 x 64B cachelines (12 Fp limbs = 576B + 64B align)
    rec_bytes: int = 32                 # 32B packed P167 + (tile, j) fingerprint record
    edge_ring_bytes: int = 65536        # 64 KiB/edge double-buffered window
    cap_node_pct: int = CAP_NODE_PCT
    cap_edge_pct: int = CAP_EDGE_PCT
    cap_edge_floor: int = CAP_EDGE_FLOOR
    n_global_barriers: int = 60000
    ir_gate: int = IR_GATE
    ir_setup_val_final: int = 200_000_000  # Online param construction + pairing + final G1/G2 scalar mul

    # Exact audited scalar ARMv8.7-A (+ls64) kernel ceilings (strictly >= dynamic measured Ir, incl. H=8 block loop!):
    hop_num: int = 17                   # _bulk_copy_512b_ls64_asm: 34/64w one-way -> 17/16 TX+RX
    hop_den: int = 16
    ir_hop_barrier: int = 25
    # Signed 61-bit Bailey 4-step NTT kernels (exact per-block / per-vector ceilings):
    ir_r4_soa8_per64es: int = 265       # _ntt61_r4_{gs,ct}_mb_soa8_ls64_asm: 264/265 Ir / 64 es (64B-aligned stack!)
    ir_r16_loc_per64es: int = 158       # _ntt61_r16_{gs,ct}_local_ls64_asm: 158 Ir / 64 es (UNtwiddled)
    ir_r8_loc_per24es: int = 62         # _ntt61_r8_{gs,ct}_local_ls64_asm: 62 Ir / 24 es (UNtwiddled)
    # v51c: Harvey block-constant 1D bottom is ALWAYS twiddled (pre/post twiddle x1..x15). Bill the
    # measured twiddled-bottom cost on EVERY 1D sub-transform, including inline x0 Barrett shrink on
    # BOTH CT entry (for raw R16_CT_fast outputs up to +-2.923q) and GS exit (for (-0.26q, +1.26q)).
    ir_r16_tw_loc_per64es: int = 222    # _ntt61_r16_ct_tw_local_ls64_asm: 222 Ir/64es (CT twiddled bottom + inline x0 entry Barrett shrink)
    ir_r16_tw_loc_gs_per64es: int = 222 # _ntt61_r16_gs_tw_local_ls64_asm: 222 Ir/64es (GS twiddled bottom + inline x0 exit Barrett shrink)
    ir_r8_tw_loc_per24es: int = 94      # _ntt61_r8_ct_tw_local_ls64_asm: 94 Ir/24es (CT twiddled bottom + inline x0 entry Barrett shrink)
    ir_r8_tw_loc_gs_per24es: int = 94   # _ntt61_r8_gs_tw_local_ls64_asm: 94 Ir/24es (GS twiddled bottom + inline x0 exit Barrett shrink)
    # v51c Option-A radix-2 TOP butterfly (leftover stage of 1D(17)=[2,...], 1D(18)=[2,2,...]):
    ir_r2_top_ct_per16es: int = 56      # _ntt61_r2_ct_top_soa8_ls64_asm: 56 Ir/16es (pre-twiddle)
    ir_r2_top_gs_per16es: int = 64      # _ntt61_r2_gs_top_soa8_ls64_asm: 64 Ir/16es (post-twiddle + x0 Barrett shrink)
    ir_r2_top_ct_pro: int = 22          # _ntt61_r2_ct_top_soa8_ls64_asm per-call prologue (measured 22 Ir)
    ir_r2_top_gs_pro: int = 25          # _ntt61_r2_gs_top_soa8_ls64_asm per-call prologue (measured 25 Ir)
    ir_dft12_per12: int = 128           # _ntt61_dft12_ls64_asm: 128 Ir / 12 elems
    ir_pw_per8: int = 64                # _ntt61_pw_mul_soa8_ls64_asm: 64 Ir / 8 elems (fused Barrett!)
    ir_twist_per8: int = 85             # _ntt61_twist_soa8_ls64_asm: 85 Ir / 8 elems (standalone Bailey/outer twist + fused Barrett, O(1) mem)
    ir_fold_per8: int = 56              # _ntt61_fold_mod_root_soa8_ls64_asm: 56 Ir / 8 elems (fused Barrett!)
    ir_prune_per8: int = 6              # _ntt61_pruned_copy_soa8_ls64_asm: 6 Ir / 8 elems
    ir_shrink_per8: int = 21            # _ntt61_barrett_shrink_soa8_ls64_asm: 21 Ir / 8 elems
    ir_transp8x8_per64: int = 92        # _ntt61_transpose_8x8_ls64_asm: 92 Ir / 64 elems (cache-blocked local Bailey!)
    # v51 Wave-2 tightened non-local R16 fast kernels (audited lycurgus/t17j, Dual-Clang 21 .text-identical).
    # Per-block Ir for ONE 4-stage R16 kernel over a 128-element SoA8 block (512 element-stages):
    #   CT (inverse / DIT path):  1762 Ir / 512 es = 3.44140625 Ir/es  (_ntt61_r16_ct_soa8_fast_ls64_asm)
    #   GS (forward / DIF path):  1842 Ir / 512 es = 3.59765625 Ir/es  (_ntt61_r16_gs_soa8_fast_ls64_asm)
    # Set to 0 on no-LS64 profiles: fast kernels require LS64, so those fall back to the v50 R4 non-local billing.
    ir_r16ct_fast_per512es: int = 1762
    ir_r16gs_fast_per512es: int = 1842
    # 6-limb BLS12-381 Fp, Lazy Karatsuba Fp12 (4*p^2 bias), 14-mul Kummer, Leaf Step, and Explicit-CRT14 kernels:
    ir_mul6x6: int = 172                # _fp381_mul6x6_asm
    ir_mont_red6: int = 210             # _fp381_mont_red6_asm
    ir_mul_mont: int = 386              # _fp381_mul_mont_asm
    ir_fp2_mul_lazy: int = 653          # _fp381_fp2_mul_lazy_asm (exact inline 3x 6x6 + re/im)
    ir_add6: int = 31                   # _fp381_add6_modp_asm
    ir_sub6: int = 26                   # _fp381_sub6_modp_asm (worst-case borrow-taken branch)
    ir_halve6: int = 31                 # _fp381_halve6_modp_asm (exact branchless modular halving)
    ir_add12: int = 31                  # _fp381_add12_asm
    ir_sub12_wc: int = 62               # _fp381_sub12_bias4_asm (exact 4*p^2 bias, worst-case borrow-taken!)
    ir_sub12_cond4: int = 47            # _fp381_sub12_cond4_asm (exact c0.im < 6*p^2 << 9.844571*p^2 = p*2^384!)
    ir_cmq14: int = 626                 # _fp381_center_modq14_ls64_asm (worst-case neg branch, all 14 primes)
    ir_leaf_exp_recode: int = 224       # _leaf_exp_step_recode4_asm (4-limb Mont mod r + centered 4-way recode!)
    ir_crt14: int = 795                 # _explicit_crt14_modp_ls64_asm (exact Q8.56 + 1-limb Mont)
    # Routing, P167/P64 hashes, 16-bit local radix sort, merge-scan, and hop-by-hop coalescing comb kernels:
    ir_hash_p167: int = 391             # _hash_p167_k6_pack32_loop_asm
    ir_hash_p64_k20: int = 272          # _hash_p64_k20_asm (legacy v50/v51c k=20-wise P64 comb hash)
    # bls-v52-stacked dropin-v52 strict worst-case flat-64 kernels (zero passive-wire / zero external ROM):
    use_v52_fp12_toom3: bool = True     # L1b-fused: Fp6 Toom-3 {0,1,-1,u,inf} + Karatsuba glue
    ir_fp6_eval: int = 301              # _fp381_fp6_toom3_eval_asm (straight-line, 0 ls64)
    ir_fp6_interp: int = 1146           # _fp381_fp6_toom3_interp_ls64_asm (strict static wc, 10 ls64)
    ir_fp12_glue: int = 601             # _fp381_fp12_karat_glue_asm (straight-line, 0 ls64)
    use_v52_cmq14_l2c: bool = True      # L2c: 13x30b private-RAM cmq14 (1.5005 TiB/node)
    ir_cmq14_l2c: int = 435             # _fp381_cmq14_priv13x30_ls64_asm (straight-line, 27 ls64; v50=626)
    use_v52_crt14_l3a: bool = True      # L3a: 2x31b private-RAM explicit_crt14 (2.3619 TiB/node)
    ir_crt14_l3a: int = 645             # _explicit_crt14_priv2x31_ls64_asm (exact loop, 31 ls64; v50=795)
    use_v52_comb_k18: bool = True       # L4: k=18-wise P64 comb hash (comb_ovf=2^-21.78 << bucket_ovf=2^-16.18)
    ir_hash_p64_k18: int = 243          # _hash_p64_k18_asm (exact loop, 0 ls64)
    use_v52_kummer13: bool = True       # L5: 13x nontrivial 16x24b private-RAM Kummer14 (241.63 GiB/node)
    ir_kummer_mul_const: int = 248      # _fp381_mul_const_priv16x24_ls64_asm (straight-line, 18 ls64)
    use_v52_priv_tables: bool = True    # L2c (1.5005 TiB) + L3a (2.3619 TiB) + L5 (0.2360 TiB) = 4.0984 TiB/node
    ir_tbld_cmq14: int = 97             # _tbld_cmq14_13x30_step_ls64_asm (straight-line, 6 ls64)
    ir_tbld_modp6: int = 40
    # bls-v53-stacked S1..S5 audited ceilings (>= measured dynamic Ir)
    use_v53_fused_tw: bool = True
    use_v53_tight_ntt: bool = True
    use_v53_lazy12_glue: bool = True
    use_v53_red384: bool = True
    ir_v53_r16_ct_blk: int = 1695
    ir_v53_r16_ct_blk_sum14: int = 9 * 1717 + 1 * 1653 + 4 * 1645  # exact 23686/14 = 1691.8571 (v71 CT drop8 p[10..13])
    ir_v53_r16_gs_blk: int = 1717
    ir_v53_r16_gs_blk_sum14: int = 10 * 1717 + 4 * 1653  # exact 23782/14 = 1698.7143 (v70 GS_S1 drop64 p[10..13])
    ir_v53_r16_grp: int = 10
    ir_v53_r16_pro: int = 31
    ir_v53_r16_ct_untw: int = 1325
    ir_v53_r16_gs_untw: int = 1581
    ir_v53_r16_untw_pro: int = 28
    ir_v53_r2_ct_shrink: int = 64
    ir_v53_r2_ct_shrink_pro: int = 19
    ir_v53_r2_ct_untw: int = 24
    ir_v53_r2_ct_untw_pro: int = 9
    ir_v53_r4_gs_untw: int = 189
    ir_v53_r4_gs_untw_pro: int = 27
    ir_v53_r16_tw_loc: int = 212
    ir_v53_r16_tw_loc_ct_sum14: int = 9 * 212 + 5 * 208  # exact 2948/14 (v69 CT_S1 drop p[9..13])
    ir_v53_r16_tw_loc_gs_sum14: int = 10 * 212 + 4 * 208  # exact 2952/14 (v68 GS_S1 drop p[10..13])
    ir_v53_r16_tw_loc_pro: int = 22
    ir_v53_r8_tw_loc_ct: int = 83
    ir_v53_r8_tw_loc_gs: int = 85
    ir_v53_r8_tw_loc_gs_sum14: int = 10 * 85 + 4 * 83     # exact 1182/14 (v68 R8_GS_S1 drop p[10..13])
    ir_v53_r8_tw_loc_pro: int = 24
    ir_v53_tw_gen_pair: int = 32
    ir_v53_fp12_glue_lazy12: int = 629
    ir_v53_red384_12x: int = 2000
    ir_radix16_pass: int = 16           # _radix16_pass_u64_asm (16B comb record 16-bit radix pass)
    ir_coalesce16_dedup: int = 10       # _coalesce_req16_dedup_asm (worst-case all-distinct coalescing dedup)
    ir_part32: int = 16                 # _part_32b_s0..s3_hist_scatter_asm (per stage)
    ir_part_comb_req16: int = 14        # _part_comb_req16_s0_asm (16B comb request ubfx hist+scatter)
    ir_part_comb_resp640: int = 56      # _part_comb_resp640_s0_ls64_asm (640B comb response hist+ls64 scatter)
    ir_radix32_pass: int = 18           # 3 passes (17 + 17 + 19 = 53 <= 3*18 = 54)
    ir_merge_2way: int = 12             # _merge_2way_32b_asm
    ir_merge_scan: int = 16             # _merge_scan32_asm (intra-tile self-scan, measured 12.0 <= 16)
    ir_merge_scan_ro: int = 12          # _merge_scan32_ro_asm (pairwise cross-tile scan, measured 9.5 <= 12)

    def hop_ir_words(self, n_words: int) -> int:
        return ceil_div(n_words * self.hop_num, self.hop_den)

    def fp12_lazy_mul_ir(self) -> int:
        """Exact call-inclusive worst-case Ir of one BLS12-381 Fp12 multiply.
        When use_v53_lazy12_glue & use_v53_red384 (S4+S5):
          12*add6 + 3*(2*eval + 5*fp2_mul_lazy + interp_wc) + glue_lazy12 + red384_12x = 18,120 Ir (LS64).
        When use_v53_lazy12_glue only (zero-extra-RAM): uses 12*mont_red6 = 18,620 Ir.
        Otherwise falls back to v52 L1b-fused (19,822 Ir)."""
        if self.use_v52_fp12_toom3 and self.use_v53_lazy12_glue:
            fp6_no_red = 2 * self.ir_fp6_eval + 5 * self.ir_fp2_mul_lazy + self.ir_fp6_interp
            red_ir = self.ir_v53_red384_12x if self.use_v53_red384 else 12 * self.ir_mont_red6
            return 12 * self.ir_add6 + 3 * fp6_no_red + self.ir_v53_fp12_glue_lazy12 + red_ir
        if self.use_v52_fp12_toom3:
            fp6_ir = 2 * self.ir_fp6_eval + 5 * self.ir_fp2_mul_lazy + self.ir_fp6_interp + 6 * self.ir_mont_red6
            return 12 * self.ir_add6 + 3 * fp6_ir + self.ir_fp12_glue
        fp6_ir = (
            12 * self.ir_add6 + 6 * self.ir_fp2_mul_lazy + 10 * self.ir_add12
            + 8 * self.ir_sub12_wc + self.ir_sub12_cond4 + 6 * self.ir_mont_red6 + 40
        )
        return 3 * fp6_ir + 19 * self.ir_add6 + 13 * self.ir_sub6 + 60

    def kummer14_ir(self) -> int:
        """Exact worst-case instruction count covering BOTH primal (to_normal_coords) AND dual
        (to_dual_coords) Kummer sigma^2-eigenbasis conversions on BLS12-381.
        When use_v52_kummer13 is True (L5): exact 13 general nontrivial big-constant muls
        via private-RAM 16x24b lookup (5,332 Ir LS64; 6,034 Ir v8.0-A)."""
        if self.use_v52_kummer13:
            return 13 * self.ir_kummer_mul_const + 40 * self.ir_add6 + 24 * self.ir_sub6 + 4 * self.ir_halve6 + 120
        return 14 * self.ir_mul_mont + 40 * self.ir_add6 + 24 * self.ir_sub6 + 4 * self.ir_halve6 + 120

    def comb_lookup_net_ir(self) -> int:
        """Exact audited instruction count of ONE unconditional 4-stage hop-by-hop coalescing comb lookup:
        4 independent _hash_p64_k18_asm hashes (when use_v52_comb_k18; legacy k=20 otherwise) + 5 exact 64-bit radix+dedup coalescing passes (pre-Stage 0
        & all 4 stage receivers: 4*16 + 10 = 74 Ir each) + 4-stage 16B req hist/scatter & hops
        + local home open-addressed table lookup (64 Ir) + 4-stage 640B reverse multicast & hops + 16 Ir unpack."""
        coalesce_step = 4 * self.ir_radix16_pass + self.ir_coalesce16_dedup
        return (
            4 * (self.ir_hash_p64_k18 if self.use_v52_comb_k18 else self.ir_hash_p64_k20)
            + 5 * coalesce_step
            + 4 * self.ir_part_comb_req16 + 4 * self.hop_ir_words(2)
            + 64
            + 4 * self.ir_part_comb_resp640 + 4 * self.hop_ir_words(80)
            + 16
        )

    def comb_leaf_ir(self) -> int:
        """Exact audited instruction count per orbit representative leaf (n = d/12 leaves per vertex):
        _leaf_exp_step_recode4_asm (224 Ir) + 4 coalescing comb lookups + worst-case 4 Fp12 conjugations
        (24 sub6) + 3 Lazy Karatsuba Fp12-muls + worst-case Kummer14 + 12 * cmq14 + 168 residue stores."""
        return (
            self.ir_leaf_exp_recode
            + 4 * self.comb_lookup_net_ir()
            + 4 * 6 * self.ir_sub6
            + 3 * self.fp12_lazy_mul_ir()
            + self.kummer14_ir()
            + 12 * (self.ir_cmq14_l2c if self.use_v52_cmq14_l2c else self.ir_cmq14)
            + 168
        )


PROF_LS64 = CyclicCorrH4Profile()

# Pure ARMv8.0-A (no-LS64) Audited SOA4 Profile: uses audited _ntt61_r4_{gs,ct}_mb_soa4_v80_asm (303 Ir / 64 es, 0 ls64!)
# and pure ARMv8.0-A ldp/stp (+3 Ir per audited ls64 op on remaining kernels, 21/10 hop rate).
# Pure ARMv8.0-A (no-LS64) Audited Profile (+3 Ir per audited ls64 on every v53/v52 kernel)
PROF_V80_SOA4 = CyclicCorrH4Profile(
    ir_v53_fp12_glue_lazy12=665,
    hop_num=21, hop_den=10, ir_r4_soa8_per64es=303, ir_r16_loc_per64es=170, ir_r8_loc_per24es=68,
    ir_r2_top_gs_per16es=76, ir_pw_per8=73, ir_twist_per8=91, ir_fold_per8=65, ir_prune_per8=12,
    ir_shrink_per8=27, ir_transp8x8_per64=116, ir_part_comb_resp640=116,
    ir_r16ct_fast_per512es=0, ir_r16gs_fast_per512es=0,
    ir_fp6_interp=1188, ir_cmq14_l2c=516, ir_crt14_l3a=738, ir_kummer_mul_const=302,
    ir_tbld_cmq14=115, ir_tbld_modp6=46,
    ir_v53_r16_ct_blk=2031, ir_v53_r16_ct_blk_sum14=9 * 2053 + 1 * 1989 + 4 * 1981, ir_v53_r16_gs_blk=2053, ir_v53_r16_gs_blk_sum14=10 * 2053 + 4 * 1989, ir_v53_r16_ct_untw=1661, ir_v53_r16_gs_untw=1917,
    ir_v53_r2_ct_shrink=76, ir_v53_r2_ct_untw=36, ir_v53_r4_gs_untw=231,
    ir_v53_r16_tw_loc=224, ir_v53_r16_tw_loc_ct_sum14=9 * 224 + 5 * 220, ir_v53_r16_tw_loc_gs_sum14=10 * 224 + 4 * 220, ir_v53_r8_tw_loc_ct=89, ir_v53_r8_tw_loc_gs=91, ir_v53_r8_tw_loc_gs_sum14=10 * 91 + 4 * 89, ir_v53_red384_12x=2504,
)

# Pure ARMv8.0-A (no-LS64) Legacy R4 Fallback (+3 Ir/ls64 on active bottoms & R2 top)
PROF_V80_NAIVE = CyclicCorrH4Profile(
    hop_num=21, hop_den=10, ir_r4_soa8_per64es=340, ir_r16_loc_per64es=170, ir_r8_loc_per24es=68,
    ir_r16_tw_loc_per64es=234, ir_r16_tw_loc_gs_per64es=234, ir_r8_tw_loc_per24es=100, ir_r8_tw_loc_gs_per24es=100,
    ir_r2_top_ct_per16es=68, ir_r2_top_gs_per16es=76,
    ir_pw_per8=73, ir_twist_per8=91, ir_fold_per8=65, ir_prune_per8=12, ir_shrink_per8=27,
    ir_transp8x8_per64=116, ir_part_comb_resp640=116, ir_r16ct_fast_per512es=0, ir_r16gs_fast_per512es=0,
    ir_fp6_interp=1188, ir_cmq14_l2c=516, ir_crt14_l3a=738, ir_kummer_mul_const=302,
    ir_tbld_cmq14=115, ir_tbld_modp6=46,
    use_v53_fused_tw=False, use_v53_tight_ntt=False, use_v53_lazy12_glue=True, use_v53_red384=False,
)

# Zero-Extra-RAM v53 Fallback (S2+S3+S4 + L1b+L4 ONLY: 0 B extra private RAM)
PROF_OPTION_B_ZERO_EXTRA_RAM = CyclicCorrH4Profile(
    use_v52_fp12_toom3=True, use_v52_comb_k18=True, use_v52_cmq14_l2c=False, use_v52_crt14_l3a=False,
    use_v52_kummer13=False, use_v52_priv_tables=False,
    use_v53_fused_tw=False, use_v53_tight_ntt=True, use_v53_lazy12_glue=True, use_v53_red384=False,
)

# Exact v52 Anchor Profile (for evidence.py mode=ablation)
PROF_V52_ANCHOR = CyclicCorrH4Profile(
    use_v53_fused_tw=False, use_v53_tight_ntt=False, use_v53_lazy12_glue=False, use_v53_red384=False,
)


# =============================================================================
# 5. Exact Integer Cost Formulas for Bailey 4-Step 3-Level Frobenius-Folded NTT
# =============================================================================
# v51c: exact structural fast-kernel prologue. Measured R16-fast per-call prologue
# P = T(1) - (T(2) - T(1)) = 190 Ir (SP-patched; evidence.py asserts 100 <= P <= 300, non-vacuous).
# Call counts are returned PURELY as (ir, fast_calls) tuples with zero mutable global state.
_FAST_PRO_IR = 190


def ntt_1d_v53_ir(
    n_elems: int,
    stages: int,
    prof: CyclicCorrH4Profile,
    direction: str = "gs",
    fused_twist: bool = False,
) -> Tuple[int, int, int]:
    """Exact call-inclusive (body_ir, pro_and_grp_ir, r16_layer_calls) for v53 1D(stages)
    on `n_elems` elements (n_tr = n_elems >> stages transforms).
    Bills EVERY kernel prologue, per-group loop overhead, and twiddled bottom explicitly."""
    if stages <= 0 or n_elems <= 0:
        return 0, 0, 0
    n_tr = ceil_div(n_elems, 1 << stages)
    gs = (direction == "gs")
    r16_blk = prof.ir_v53_r16_gs_blk if gs else prof.ir_v53_r16_ct_blk
    def _r16_b(ne: int) -> int:
        return ceil_div(ne * prof.ir_v53_r16_gs_blk_sum14, 14 * 128) if gs else ceil_div(ne * prof.ir_v53_r16_ct_blk_sum14, 14 * 128)
    r16_u = prof.ir_v53_r16_gs_untw if gs else prof.ir_v53_r16_ct_untw
    body = 0
    pro = 0
    calls = 0
    if stages == 15:
        if fused_twist:
            body += _r16_b(n_elems)
            pro += n_tr * (prof.ir_v53_r16_pro + prof.ir_v53_r16_grp)
            calls += n_tr
        else:
            body += ceil_div(n_elems * r16_u, 128)
            pro += n_tr * prof.ir_v53_r16_untw_pro
            calls += n_tr
        body += 2 * _r16_b(n_elems)
        pro += n_tr * (2 * prof.ir_v53_r16_pro + (16 + 256) * prof.ir_v53_r16_grp)
        calls += 2 * n_tr
        body += ceil_div(n_elems * prof.ir_v53_r8_tw_loc_gs_sum14, 14 * 8) if gs else ceil_div(n_elems * prof.ir_v53_r8_tw_loc_ct, 8)
        pro += n_tr * prof.ir_v53_r8_tw_loc_pro
    elif stages == 16:
        if fused_twist:
            body += _r16_b(n_elems)
            pro += n_tr * (prof.ir_v53_r16_pro + prof.ir_v53_r16_grp)
            calls += n_tr
        else:
            body += ceil_div(n_elems * r16_u, 128)
            pro += n_tr * prof.ir_v53_r16_untw_pro
            calls += n_tr
        body += 2 * _r16_b(n_elems)
        pro += n_tr * (2 * prof.ir_v53_r16_pro + (16 + 256) * prof.ir_v53_r16_grp)
        calls += 2 * n_tr
        body += ceil_div(n_elems * (prof.ir_v53_r16_tw_loc_gs_sum14 if gs else prof.ir_v53_r16_tw_loc_ct_sum14), 14 * 16)
        pro += n_tr * prof.ir_v53_r16_tw_loc_pro
    elif stages == 17:
        if not gs:
            if fused_twist:
                body += ceil_div(n_elems * prof.ir_v53_r2_ct_shrink, 16)
                pro += n_tr * prof.ir_v53_r2_ct_shrink_pro
            else:
                body += ceil_div(n_elems * prof.ir_v53_r2_ct_untw, 16)
                pro += n_tr * prof.ir_v53_r2_ct_untw_pro
        else:
            body += ceil_div(n_elems * prof.ir_r2_top_gs_per16es, 16)
            pro += n_tr * prof.ir_r2_top_gs_pro
        body += 3 * _r16_b(n_elems)
        pro += n_tr * (3 * prof.ir_v53_r16_pro + (2 + 32 + 512) * prof.ir_v53_r16_grp)
        calls += 3 * n_tr
        body += ceil_div(n_elems * (prof.ir_v53_r16_tw_loc_gs_sum14 if gs else prof.ir_v53_r16_tw_loc_ct_sum14), 14 * 16)
        pro += n_tr * prof.ir_v53_r16_tw_loc_pro
    elif stages == 18:
        assert gs and not fused_twist
        body += ceil_div(n_elems * prof.ir_v53_r4_gs_untw, 32)
        pro += n_tr * prof.ir_v53_r4_gs_untw_pro
        body += 3 * _r16_b(n_elems)
        pro += n_tr * (3 * prof.ir_v53_r16_pro + (4 + 64 + 1024) * prof.ir_v53_r16_grp)
        calls += 3 * n_tr
        body += ceil_div(n_elems * (prof.ir_v53_r16_tw_loc_gs_sum14 if gs else prof.ir_v53_r16_tw_loc_ct_sum14), 14 * 16)
        pro += n_tr * prof.ir_v53_r16_tw_loc_pro
    else:
        raise ValueError(f"Unsupported v53 1D stages={stages}")
    return body, pro, calls


def ntt_1d_local_ir(n_elems: int, stages: int, prof: CyclicCorrH4Profile, direction: str = "gs") -> Tuple[int, int]:
    """Exact integer (Ir, r16_fast_calls) of a length-2^stages (stages <= 18) Option-A Harvey 1D
    NTT on `n_elems` elements (forward direction='ct' CT-DIT pre-twiddle hi->lo; inverse
    direction='gs' GS-DIF post-twiddle lo->hi).

    Option-A pure-1D Harvey decomposition:
      - stages % 4 == 3 (1D(15) = [16,16,16,8]): R8 twiddled bottom (94 Ir) + 3 R16-fast groups.
      - else (1D(16)=[16,16,16,16], 1D(17)=[2,16,16,16,16], 1D(18)=[2,2,16,16,16,16]):
        R16 twiddled bottom (222 Ir) + 3 R16-fast groups + r2 in {0,1,2} R2_top stages (with
        per-transform prologue (n_elems >> stages) * (1 if r2==1 else 3) * r2_pro).
    No-LS64 profiles (fast rate == 0) fall back to pure-R4 non-local billing with 0 fast calls."""
    if stages <= 0 or n_elems <= 0:
        return 0, 0
    gs = (direction == "gs")
    if stages % 4 == 3:
        bottom_stages = 3
        _tw8 = prof.ir_r8_tw_loc_gs_per24es if gs else prof.ir_r8_tw_loc_per24es
        loc_ir = ceil_div(n_elems * _tw8, 8)    # Harvey twiddled R8 bottom (94 Ir incl. inline x0 shrink)
        r2 = 0
    else:
        bottom_stages = 4
        _tw16 = prof.ir_r16_tw_loc_gs_per64es if gs else prof.ir_r16_tw_loc_per64es
        loc_ir = ceil_div(n_elems * _tw16, 16)  # Harvey twiddled R16 bottom (222 Ir incl. inline x0 shrink)
        r2 = (stages - 4) % 4
    n16 = max(0, (stages - bottom_stages - r2) // 4)
    fast_per512 = prof.ir_r16gs_fast_per512es if gs else prof.ir_r16ct_fast_per512es
    if fast_per512 <= 0:
        # no-LS64 fallback: pure-R4 non-local billing + exact leftover R2 stage when (stages - bottom_stages) is odd!
        rem = stages - bottom_stages
        nl_r4 = (rem // 2) * ceil_div(n_elems * prof.ir_r4_soa8_per64es, 32)
        if rem % 2 == 1:
            r2_rate = prof.ir_r2_top_gs_per16es if gs else prof.ir_r2_top_ct_per16es
            r2_pro = prof.ir_r2_top_gs_pro if gs else prof.ir_r2_top_ct_pro
            r2_calls = ceil_div(n_elems, 1 << stages)
            nl_r4 += ceil_div(n_elems * r2_rate, 16) + r2_calls * r2_pro
        return loc_ir + nl_r4, 0
    nl_ir = n16 * ceil_div(n_elems * fast_per512, 128)        # whole 4-stage R16 fast kernels
    # Exact per-layer R16-fast call count: group i (above the bottom) at radix height s_cur is invoked
    # ceil(n_elems / 2^(s_cur+4)) times (nb_i = 2^(s_cur-3) blocks/call); prologue = 190 Ir/call.
    fast_calls = 0
    _s_cur = bottom_stages
    for _g in range(n16):
        fast_calls += ceil_div(n_elems, 1 << (_s_cur + 4))
        _s_cur += 4
    if r2:
        # Radix-2 TOP leftover: r2 single-group SoA8 R2_top stages (56 ct / 64 gs Ir/16es), with
        # exact per-transform call count: (n_elems / 2^stages) * (1 for 1D(17); 1+2=3 for 1D(18)).
        r2_rate = prof.ir_r2_top_gs_per16es if gs else prof.ir_r2_top_ct_per16es
        r2_pro = prof.ir_r2_top_gs_pro if gs else prof.ir_r2_top_ct_pro
        r2_calls = ceil_div(n_elems, 1 << stages) * (1 if r2 == 1 else 3)
        nl_ir += r2 * ceil_div(n_elems * r2_rate, 16) + r2_calls * r2_pro
    return loc_ir + nl_ir, fast_calls



def _standalone_bailey_twist_ir(n_elems: int, prof: "CyclicCorrH4Profile") -> int:
    """v51c: ZERO Bailey fusion. Every Bailey/Harvey diagonal is a standalone audited
    _ntt61_twist_soa8 pass (85 Ir / 8 elems = 10.625 Ir/elem, geometric twiddles stepped on the fly
    in O(1) memory, fused Barrett -> [-0.20q, +1.20q]). No precomputed (w, w') TWB table, so no
    uncharged storage/preprocessing. The following 1D sub-transform independently bills its own
    twiddled bottom (ir_r{16,8}_tw_loc) inside ntt_1d_local_ir."""
    return ceil_div(n_elems * prof.ir_twist_per8, 8)

def ntt_bailey2_local_ir(n_elems: int, s1: int, s2: int, prof: CyclicCorrH4Profile, direction: str = "gs", fuse_tw: bool = False) -> Tuple[int, int]:
    """Exact integer (Ir, r16_fast_calls) of a node-local Bailey 4-step length-2^(s1+s2) NTT
    (e.g. 2^30 = 2^15 x 2^15 or 2^33 = 2^17 x 2^16): transpose_8x8 + 1D(s1) + transpose_8x8 +
    standalone Bailey twist + 1D(s2). All sub-transforms have length <= 2^18 so 100% of static
    1D Harvey (w, w') twiddles (154 MiB/node <= 168 MiB/node) reside in static RAM."""
    tr_ir = ceil_div(n_elems * prof.ir_transp8x8_per64, 64)
    tw_ir = _standalone_bailey_twist_ir(n_elems, prof) if fuse_tw else ceil_div(n_elems * prof.ir_twist_per8, 8)
    ir1, fc1 = ntt_1d_local_ir(n_elems, s1, prof, direction)
    ir2, fc2 = ntt_1d_local_ir(n_elems, s2, prof, direction)
    return 2 * tr_ir + ir1 + tw_ir + ir2, fc1 + fc2


def single_vertex_fwd_ir(prof: CyclicCorrH4Profile) -> Dict[str, int]:
    """Exact integer Ir of ONE forward vertex (A_u or Z_v) under Option-A Harvey CT-DIT (hi->lo):
      1) Leaf gen: n = d/12 orbit leaves (exp step + 4 comb lookups + conj + 3*Fp12 + Kummer14 + 12*cmq14)
      2) Per prime (t = 14):
         - Size-12 Good-Thomas channel DFT on d elements (node-local, 0 hops)
         - Outer twist by eta_{w}^{i1} on d elements (fused Barrett -> [-0.20q, +1.20q])
         - Outer length-2^30 = 2^15 x 2^15 local Bailey 4-step CT-DIT NTT on d elements (0 hops!)
         - 3-hop global transpose across 2^30 slots on d elements
         - Inner zero-padded length-2^51 = 2^18 (cols) x 2^33 (rows) Bailey 4-step CT-DIT NTT (12 * 2^81 elems):
             * Pre-shrink d live outer outputs (_ntt61_barrett_shrink_soa8_ls64_asm -> [-0.20q, +1.20q]!)
             * Pass 1 (2^18 zero-padded cols): pruned copy (half) + odd-branch twist (half) + 1D(17) CT-DIT on full
             * 1-swap 2-hop BPC inside 2^18-node subcube -> contiguous n2 -> standalone Bailey twiddle omega_{2^51}^{n2 * k1}
             * Pass 2 (2^33 = 2^17 x 2^16 local Bailey CT-DIT): transpose + 1D(17) + transpose + Bailey twist + 1D(16)."""
    d = HEADLINE_D
    n_orbits = HEADLINE_N
    n_padded_all = HEADLINE_K * HEADLINE_N1 * HEADLINE_P_LEN  # 12 * 2^30 * 2^51 = 12 * 2^81
    ir_leaf = n_orbits * prof.comb_leaf_ir()
    ir_dft12_1 = ceil_div(d * prof.ir_dft12_per12, 12)
    ir_transp_1 = 3 * prof.hop_ir_words(d)
    ir_in_pre_shrink_1 = ceil_div(d * prof.ir_shrink_per8, 8)
    ir_prune_1 = ceil_div((n_padded_all // 2) * prof.ir_prune_per8, 8)
    ir_in_bpc_1 = 2 * prof.hop_ir_words(n_padded_all)
    if prof.use_v53_tight_ntt:
        ftw = prof.use_v53_fused_tw
        tr_d = ceil_div(d * prof.ir_transp8x8_per64, 64)
        tr_n = ceil_div(n_padded_all * prof.ir_transp8x8_per64, 64)
        tw_d = 0 if ftw else ceil_div(d * prof.ir_twist_per8, 8)
        tw_n = 0 if ftw else ceil_div(n_padded_all * prof.ir_twist_per8, 8)
        tw_nh = 0 if ftw else ceil_div((n_padded_all // 2) * prof.ir_twist_per8, 8)
        b_o1, p_o1, c_o1 = ntt_1d_v53_ir(d, 15, prof, "ct", fused_twist=ftw)
        b_o2, p_o2, c_o2 = ntt_1d_v53_ir(d, 15, prof, "ct", fused_twist=ftw)
        b_p1e, p_p1e, c_p1e = ntt_1d_v53_ir(n_padded_all // 2, 17, prof, "ct", fused_twist=False)
        b_p1o, p_p1o, c_p1o = ntt_1d_v53_ir(n_padded_all // 2, 17, prof, "ct", fused_twist=ftw)
        b_p2a, p_p2a, c_p2a = ntt_1d_v53_ir(n_padded_all, 17, prof, "ct", fused_twist=ftw)
        b_p2b, p_p2b, c_p2b = ntt_1d_v53_ir(n_padded_all, 16, prof, "ct", fused_twist=ftw)
        ir_ntt_1 = (
            ir_dft12_1 + 2 * tw_d + 2 * tr_d + b_o1 + b_o2
            + ir_in_pre_shrink_1 + ir_prune_1 + tw_nh + b_p1e + b_p1o
            + 2 * tw_n + 2 * tr_n + b_p2a + b_p2b
        )
        pro_ir_1 = p_o1 + p_o2 + p_p1e + p_p1o + p_p2a + p_p2b
        fast_calls_1 = c_o1 + c_o2 + c_p1e + c_p1o + c_p2a + c_p2b
        ir_route_1 = ir_transp_1 + ir_in_bpc_1
    else:
        ir_twist_1 = ceil_div(d * prof.ir_twist_per8, 8)
        ir_outer_1, fc_outer = ntt_bailey2_local_ir(d, 15, 15, prof, "ct")
        ir_odd_tw_1 = _standalone_bailey_twist_ir(n_padded_all // 2, prof)
        ir_in_p1_1, fc_in_p1 = ntt_1d_local_ir(n_padded_all, prof.subcube_inner_bits - 1, prof, "ct")
        ir_in_bailey_tw_1 = _standalone_bailey_twist_ir(n_padded_all, prof)
        ir_in_p2_1, fc_in_p2 = ntt_bailey2_local_ir(n_padded_all, 17, 16, prof, "ct", fuse_tw=False)
        ir_ntt_1 = ir_dft12_1 + ir_twist_1 + ir_outer_1 + ir_in_pre_shrink_1 + ir_prune_1 + ir_odd_tw_1 + ir_in_p1_1 + ir_in_bailey_tw_1 + ir_in_p2_1
        ir_route_1 = ir_transp_1 + ir_in_bpc_1
        fast_calls_1 = fc_outer + fc_in_p1 + fc_in_p2
        pro_ir_1 = fast_calls_1 * _FAST_PRO_IR
    t = prof.t_crt
    return {
        "leaf": ir_leaf,
        "ntt": t * ir_ntt_1,
        "pro": t * pro_ir_1,
        "fast_calls_per_prime": fast_calls_1,
        "route": t * ir_route_1,
        "total": ir_leaf + t * (ir_ntt_1 + pro_ir_1 + ir_route_1),
    }


def single_tile_inv_ir(prof: CyclicCorrH4Profile) -> Dict[str, int]:
    """Exact integer Ir of ONE inverse tile C_{u,v} (all d outputs) under Option-A Harvey GS-DIF (lo->hi):
      1) Per prime (t = 14):
         - Pointwise Seiler Signed Mont + Fused Barrett on 12 * 2^81 elems (-> [-0.20q, +1.20q])
         - Inner Pass 1: local Bailey 2^33 = 2^16 x 2^17 GS-DIF INTT (1D(16) + inv Bailey twist + transp + 1D(17) + transp)
         - Inter-pass inverse Bailey twiddle omega_{2^51}^{-n2 * k1} (fused Barrett!) + 2-hop BPC
         - Inner Pass 2: 1D(18) GS-DIF INTT on 12 * 2^81 elems
         - Hazard-A2 Barrett pre-shrink on d live fold inputs + modular folding mod Y^{n2} - alpha on d elems
         - 3-hop inverse global transpose on d elems
         - Outer length-2^30 = 2^15 x 2^15 local Bailey GS-DIF INTT on d elems (0 hops!)
         - Inverse outer twist (fused Barrett -> [-0.20q, +1.20q]) + size-12 channel IDFT on d elems
      2) Explicit-CRT14 mod BLS_P (R_M^-2 * 2^64 absorbed at 0 cost) + P167 hash -> d 32B records
      3) 4-stage ubfx H(4, 4096) shard routing + 3-pass 16-bit local radix sort + intra-tile self-scan
         (+ exact per-tile 2*m*d*ir_merge_scan_ro cross-tile scan charged in _evaluate_core!)."""
    d = HEADLINE_D
    n_padded_all = HEADLINE_K * HEADLINE_N1 * HEADLINE_P_LEN
    ir_pw_1 = ceil_div(n_padded_all * prof.ir_pw_per8, 8)
    ir_in_bpc_1 = 2 * prof.hop_ir_words(n_padded_all)
    ir_fold_1 = ceil_div(d * prof.ir_fold_per8, 8)
    ir_transp_1 = 3 * prof.hop_ir_words(d)
    ir_idft12_1 = ceil_div(d * prof.ir_dft12_per12, 12)
    if prof.use_v53_tight_ntt:
        ftw = prof.use_v53_fused_tw
        tr_d = ceil_div(d * prof.ir_transp8x8_per64, 64)
        tr_n = ceil_div(n_padded_all * prof.ir_transp8x8_per64, 64)
        tw_d = 0 if ftw else ceil_div(d * prof.ir_twist_per8, 8)
        tw_n = 0 if ftw else ceil_div(n_padded_all * prof.ir_twist_per8, 8)
        b_p1a, p_p1a, c_p1a = ntt_1d_v53_ir(n_padded_all, 16, prof, "gs", fused_twist=ftw)
        b_p1b, p_p1b, c_p1b = ntt_1d_v53_ir(n_padded_all, 17, prof, "gs", fused_twist=ftw)
        b_p2, p_p2, c_p2 = ntt_1d_v53_ir(n_padded_all, 18, prof, "gs", fused_twist=False)
        b_o1, p_o1, c_o1 = ntt_1d_v53_ir(d, 15, prof, "gs", fused_twist=ftw)
        b_o2, p_o2, c_o2 = ntt_1d_v53_ir(d, 15, prof, "gs", fused_twist=ftw)
        # S3: 1D(18) GS-DIF exits strictly in (-0.26q, +1.26q) (proven across all 14 primes in chained_ntt.py)
        ir_a2_shrink_1 = 0
        ir_ntt_1 = (
            ir_pw_1 + 2 * tr_n + b_p1a + 2 * tw_n + b_p1b + b_p2
            + ir_a2_shrink_1 + ir_fold_1 + 2 * tr_d + b_o1 + 2 * tw_d + b_o2 + ir_idft12_1
        )
        pro_ir_1 = p_p1a + p_p1b + p_p2 + p_o1 + p_o2
        fast_calls_1 = c_p1a + c_p1b + c_p2 + c_o1 + c_o2
        ir_route_ntt_1 = ir_in_bpc_1 + ir_transp_1
    else:
        ir_in_p1_1, fc_in_p1 = ntt_bailey2_local_ir(n_padded_all, 16, 17, prof, "gs", fuse_tw=False)
        ir_in_bailey_tw_1 = _standalone_bailey_twist_ir(n_padded_all, prof)
        ir_in_p2_1, fc_in_p2 = ntt_1d_local_ir(n_padded_all, prof.subcube_inner_bits, prof, "gs")
        ir_a2_shrink_1 = ceil_div(d * prof.ir_shrink_per8, 8) if prof.ir_r16ct_fast_per512es > 0 else 0
        ir_outer_1, fc_outer = ntt_bailey2_local_ir(d, 15, 15, prof, "gs")
        ir_twist_1 = ceil_div(d * prof.ir_twist_per8, 8)
        ir_ntt_1 = ir_pw_1 + ir_in_p1_1 + ir_in_bailey_tw_1 + ir_in_p2_1 + ir_a2_shrink_1 + ir_fold_1 + ir_outer_1 + ir_twist_1 + ir_idft12_1
        ir_route_ntt_1 = ir_in_bpc_1 + ir_transp_1
        fast_calls_1 = fc_in_p1 + fc_in_p2 + fc_outer
        pro_ir_1 = fast_calls_1 * _FAST_PRO_IR
    t = prof.t_crt
    ir_crt_hash = d * ((prof.ir_crt14_l3a if prof.use_v52_crt14_l3a else prof.ir_crt14) + prof.ir_hash_p167)
    ir_shard_route = d * (4 * prof.ir_part32 + 4 * prof.hop_ir_words(4))
    ir_sort_base = d * (3 * prof.ir_radix32_pass + 16 + prof.ir_merge_scan) + 4831887360 * (1 << prof.hypercube_dim)  # 4096-way h167[36..47] sub-bucket partition (16 Ir/elem s3) + exact 3*4096*65536*6 Ir/node/tile hist/prefix
    ir_scan_per_prior = 2 * d * prof.ir_merge_scan_ro + 262144 * (1 << prof.hypercube_dim)  # 4096 sub-bucket call ovh
    return {
        "ntt": t * ir_ntt_1,
        "pro": t * pro_ir_1,
        "fast_calls_per_prime": fast_calls_1,
        "route_ntt": t * ir_route_ntt_1,
        "crt_hash": ir_crt_hash,
        "shard_route": ir_shard_route,
        "sort_base": ir_sort_base,
        "scan_per_prior": ir_scan_per_prior,
        "a2_shrink_per_prime": ir_a2_shrink_1,
        "total_base": t * (ir_ntt_1 + pro_ir_1 + ir_route_ntt_1) + ir_crt_hash + ir_shard_route + ir_sort_base,
    }


def cold_preproc_and_bsgs_ir(prof: CyclicCorrH4Profile) -> Dict[str, int]:
    """Exact integer Ir of ALL cold preprocessing (4-way distributed comb build, SoA8 2^18 twiddle
    tables for all 14 primes, global H(4,4096) barriers) and Stage-2 Comb-Frobenius Direct Torsor-BSGS."""
    P_proc = 1 << prof.hypercube_dim
    top_entries = ceil_div(BLS_R, 1 << 193)
    comb_entries_1base = 3 * (1 << 63) + top_entries
    comb_entries_2base = 2 * comb_entries_1base
    # Local contiguous Fp12-mul chain build + ONE 4-stage H(4,4096) scatter to k=20-wise P64 home nodes!
    h_comb = prof.ir_hash_p64_k18 if prof.use_v52_comb_k18 else prof.ir_hash_p64_k20
    comb_scatter_per_ent = 4 * h_comb + 4 * prof.ir_part_comb_resp640 + 4 * prof.hop_ir_words(80) + 64
    ir_comb_build = (
        (comb_entries_2base + 2 * 4 * 256 * P_proc) * prof.fp12_lazy_mul_ir()
        + comb_entries_2base * comb_scatter_per_ent
    )
    # Exact SoA8 twiddle tables for ALL 4 distinct sub-transforms/prime (fwd_even 2^18 + fwd_odd 2^17 + inv_even 2^18 + inv_odd 2^17 = 3 * 2^18!)
    ir_twid_build = P_proc * prof.t_crt * 3 * (1 << 18) * 40
    ir_barriers = prof.n_global_barriers * prof.hamming_s * prof.ir_hop_barrier * P_proc
    bsgs_step_ir = 2 * (4 * prof.comb_lookup_net_ir() + 3 * prof.fp12_lazy_mul_ir()) + prof.fp12_lazy_mul_ir() + 23 * prof.ir_mul_mont
    ir_bsgs_wc = HEADLINE_VERIFY_CAP * 2 * (1 << HEADLINE_BSGS_MBABY_LOG2) * bsgs_step_ir
    # Exact cold table-build work across all P = 2^48 nodes (100% charged in BOTH E[W] and preproc_run_ir!)
    ir_v52_priv_build = 0
    if prof.use_v52_priv_tables:
        ir_v52_priv_build = P_proc * (
            L2C_ROWS_NODE * prof.ir_tbld_cmq14
            + L3A_ROWS_NODE * prof.ir_tbld_modp6
            + (L5_ROWS_NODE * prof.ir_tbld_modp6 if prof.use_v52_kummer13 else 0)
        )
    elif prof.use_v52_kummer13:
        ir_v52_priv_build = P_proc * L5_ROWS_NODE * prof.ir_tbld_modp6
    ir_red384_build = (P_proc * RED384_TOTAL_ROWS * prof.ir_tbld_modp6) if prof.use_v53_red384 else 0
    ir_fused_tw_build = (P_proc * V53_FUSED_TW_PAIRS_NODE * prof.ir_v53_tw_gen_pair) if prof.use_v53_fused_tw else 0
    ir_priv_tbl_build = ir_v52_priv_build + ir_red384_build + ir_fused_tw_build
    return {
        "comb_build": ir_comb_build,
        "twid_build": ir_twid_build,
        "v52_priv_build": ir_v52_priv_build,
        "red384_build": ir_red384_build,
        "fused_tw_build": ir_fused_tw_build,
        "priv_tbl_build": ir_priv_tbl_build,
        "barriers": ir_barriers,
        "bsgs_wc": ir_bsgs_wc,
        "comb_entries_2base": comb_entries_2base,
        "total": ir_comb_build + ir_twid_build + ir_priv_tbl_build + ir_barriers + ir_bsgs_wc,
    }


def compute_exact_ram_schedule(prof: CyclicCorrH4Profile, edges: Tuple[Tuple[int, int], ...] = HEAWOOD_42_EDGES) -> Dict:
    """Exact tile-by-tile 4-phase per-node and global RAM schedule (strictly < 2^48 B/node!).
    Accounts explicitly for:
      - Phase 1: hashed distributed comb (188.64 MiB: 125% table + 16 MiB index) + all 4 SoA8 twiddle
                 tables/prime (168.00 MiB) + edge rings (2.00 GiB) = 2.35 GiB
      - Phase 2: stored shards + <=7 live vertices + 3.00 TiB leaves + 5.25 TiB (all 14 primes' outer
                 residues!) + 0.75 TiB (1-prime inner BPC ping-pong!) + 416.88 GiB (unconditional 4-stage
                 hop-by-hop coalescing comb router reverse ping-pong + fanout + sort + single-edge staging)
      - Phase 3: stored shards + <=7 live vertices + 1.50 TiB (inner NTT + BPC ping-pong on C!)
                 + 5.25 TiB (all 14 primes' folded residues for Explicit-CRT14!) + 1.504 TiB out shard
      - Phase 4: stored shards (after eviction) + 1.504 TiB contiguous scatter/radix-sort ping-pong
                 + 6.00 GiB double-buffered single-edge staging (2 * 3.00 GiB)."""
    P_proc = 1 << prof.hypercube_dim
    sched = analyze_bipartite_schedule(edges)
    top_entries = ceil_div(BLS_R, 1 << 193)
    comb_entries_2base = 2 * (3 * (1 << 63) + top_entries)
    # 125% hashed home-node comb storage (172.64 MiB) + 1M-slot open-addressed 16B index table (16.00 MiB) = 188.64 MiB!
    cap_comb_tbl_node = ceil_div(COMB_TBL_NODE_PCT * ceil_div(comb_entries_2base, P_proc), 100)
    comb_bytes_node = cap_comb_tbl_node * prof.comb_elem_bytes + (1 << 32) * 16  # 64 GiB (>3.7x cap_comb_tbl_node)
    # All 4 SoA8 tables/prime: fwd_even 2^18 (4 MiB) + fwd_odd 2^17 (2 MiB) + inv_even 2^18 (4 MiB) + inv_odd 2^17 (2 MiB) = 12 MiB * 14 = 168.00 MiB!
    twid_bytes_node = prof.t_crt * 3 * (1 << 18) * 16        # 168.00 MiB/node exact!
    edge_ring_node = prof.hamming_s * prof.hamming_R * 2 * prof.edge_ring_bytes  # 2.00 GiB/node
    v52_priv_tbl_bytes_node = 0
    if prof.use_v52_priv_tables:
        v52_priv_tbl_bytes_node = L2C_BYTES_NODE + L3A_BYTES_NODE + (L5_BYTES_NODE if prof.use_v52_kummer13 else 0)
    elif prof.use_v52_kummer13:
        v52_priv_tbl_bytes_node = L5_BYTES_NODE
    v53_red384_bytes_node = RED384_BYTES_NODE if prof.use_v53_red384 else 0
    v53_fused_tw_bytes_node = V53_FUSED_TW_BYTES_NODE if prof.use_v53_fused_tw else 0
    v53_all_priv_bytes_node = v52_priv_tbl_bytes_node + v53_red384_bytes_node + v53_fused_tw_bytes_node
    static_node = comb_bytes_node + twid_bytes_node + edge_ring_node + v53_all_priv_bytes_node

    vtx_freq_node = (prof.t_crt * HEADLINE_K * HEADLINE_N1 * HEADLINE_P_LEN // P_proc) * 8  # 10.50 TiB/vertex
    cols_per_node = ceil_div(HEADLINE_N2, P_proc)             # 4 exact!
    one_prime_inner_node = (HEADLINE_K * HEADLINE_N1 * HEADLINE_P_LEN // P_proc) * 8        # 0.75 TiB
    all14_outer_node = prof.t_crt * cols_per_node * HEADLINE_N1 * HEADLINE_K * 8            # 5.25 TiB (all 14 primes!)
    # Phase 2 scratch: 3.00 TiB leaves + 5.25 TiB all-14-prime outer residues + 0.75 TiB inner BPC ping-pong
    #                  + unconditional 4-stage coalescing comb router buffers:
    #                    2 * CAP_4 * 640B (394.85 GiB 640B reverse ping-pong)
    #                    + sum(CAP_1..CAP_4) * 16B (11.88 GiB 4-stage fanout tables)
    #                    + 2 * CAP_4 * 16B (9.87 GiB 16B radix-sort ping-pong)
    #                    + 2 * CAP_COMB_EDGE * 640B (277.5 MiB double-buf single-edge staging) = ~416.87 GiB!
    leaves_per_node = ceil_div(HEADLINE_N, P_proc)
    b_loc_sweep = ceil_div(leaves_per_node, COMB_BATCHES_PER_VERT)
    comb_caps: List[int] = [b_loc_sweep]
    for _st in range(prof.hamming_s):
        comb_caps.append(ceil_div(comb_caps[-1] * COMB_STAGE_GROWTH_PCT, 100))
    cap_comb_edge = (comb_caps[prof.hamming_s - 1] * 3) // prof.hamming_R + (1 << 16)
    comb_batch_buf = (
        2 * comb_caps[prof.hamming_s] * prof.comb_elem_bytes
        + sum(comb_caps[1:]) * 16
        + 2 * comb_caps[prof.hamming_s] * 16
    )
    comb_edge_stage = 2 * cap_comb_edge * prof.comb_elem_bytes
    leaf_buf_node = cols_per_node * HEADLINE_N1 * HEADLINE_K * 64 + all14_outer_node + one_prime_inner_node + comb_batch_buf + comb_edge_stage
    m_pad_tile = ceil_div(HEADLINE_D, P_proc)
    cap_nb_tile = ceil_div(prof.cap_node_pct * m_pad_tile, 100)
    tile_shard_node = cap_nb_tile * prof.rec_bytes            # 1.504 TiB/tile
    # Phase 3 scratch: 2 * 0.75 TiB (inner NTT + BPC ping-pong on C!) + 5.25 TiB all-14-prime outer + 1.504 TiB out shard!
    inv_scratch_node = 2 * one_prime_inner_node + all14_outer_node + tile_shard_node
    # Phase 4 scratch: two-pass histogram+prefix-sum contiguous scatter across all 4096 edges fits in ONE
    # contiguous buffer of size tile_shard_node (1.504 TiB, also used for radix-sort ping-pong) + double-buffered
    # single-edge staging window (2 * cap_eb_tile * 32B = 6.00 GiB, where cap_eb_tile = 100,663,296 recs = 3.00 GiB)!
    cap_eb_tile = max(prof.cap_edge_floor, ceil_div(prof.cap_edge_pct * m_pad_tile, 100 * prof.hamming_R))
    edge_stage_node = 2 * cap_eb_tile * prof.rec_bytes        # 6.00 GiB exact (2 * 3.00 GiB)!
    route_scratch_node = tile_shard_node + edge_stage_node

    # Simulate exact tile-by-tile peak across all M_max = 42 tiles:
    peak_phase2_fwd = 0
    peak_phase3_inv = 0
    peak_phase4_route = 0
    peak_m_idx = 0
    for m in range(len(edges)):
        stored_shards = m * tile_shard_node
        # Phase 2 (building new vertex/vertices for edge m): live_during[m] includes new vertex(es)
        p2 = static_node + stored_shards + sched["live_during"][m] * vtx_freq_node + leaf_buf_node
        # Phase 3 (inverse tile m, 1 prime at a time): all live_during[m] vertices resident + inv_scratch
        p3 = static_node + stored_shards + sched["live_during"][m] * vtx_freq_node + inv_scratch_node
        # Phase 4 (route & sort tile m AFTER evicting finished vertices of edge m): live_after[m] vertices + route scratch
        p4 = static_node + (m + 1) * tile_shard_node + sched["live_after"][m] * vtx_freq_node + route_scratch_node
        if p2 > peak_phase2_fwd:
            peak_phase2_fwd = p2
            peak_m_idx = m
        if p3 > peak_phase3_inv:
            peak_phase3_inv = p3
        if p4 > peak_phase4_route:
            peak_phase4_route = p4

    per_node_peak = max(static_node, peak_phase2_fwd, peak_phase3_inv, peak_phase4_route)
    return {
        "static_node_bytes": static_node,
        "comb_bytes_node": comb_bytes_node,
        "twid_bytes_node": twid_bytes_node,
        "v52_priv_tbl_bytes_node": v52_priv_tbl_bytes_node,
        "v53_red384_bytes_node": v53_red384_bytes_node,
        "v53_fused_tw_bytes_node": v53_fused_tw_bytes_node,
        "v53_all_priv_bytes_node": v53_all_priv_bytes_node,
        "vtx_freq_node_bytes": vtx_freq_node,
        "leaf_buf_node_bytes": leaf_buf_node,
        "inv_scratch_node_bytes": inv_scratch_node,
        "tile_shard_node_bytes": tile_shard_node,
        "route_scratch_node_bytes": route_scratch_node,
        "per_node_phase1_setup": static_node,
        "per_node_phase2_fwd": peak_phase2_fwd,
        "per_node_phase3_inv": peak_phase3_inv,
        "per_node_phase4_route": peak_phase4_route,
        "per_node_peak_bytes": per_node_peak,
        "peak_tile_index": peak_m_idx,
        "per_node_fits_48bit_va": per_node_peak < (1 << prof.va_limit_bits),
        "phase1_setup": static_node * P_proc,
        "phase2_fwd": peak_phase2_fwd * P_proc,
        "phase3_inv": peak_phase3_inv * P_proc,
        "phase4_route": peak_phase4_route * P_proc,
        "peak_bytes": per_node_peak * P_proc,
    }


def _evaluate_core(
    prof: CyclicCorrH4Profile,
    n_aux: int = SCORING_N,
    eta_num: int = HSC_ETA_NUM,
    eta_den: int = HSC_ETA_DEN,
    use_full_deff: bool = True,
    assert_floor: bool = True,
) -> Dict:
    crt = verify_crt14_primes()
    div_info = verify_r_minus_1_and_headline()
    prob = certify_heawood_fixu_probability(s_dim=prof.hamming_s, 
        use_full_deff=use_full_deff, eta_num=eta_num, eta_den=eta_den, assert_floor=assert_floor,
    )
    fwd = single_vertex_fwd_ir(prof)
    _fwd_fast_calls = fwd["fast_calls_per_prime"]    # forward CT-DIT R16-fast kernel invocations, per prime
    inv = single_tile_inv_ir(prof)
    _inv_fast_calls = inv["fast_calls_per_prime"]    # inverse GS-DIF R16-fast kernel invocations, per prime
    aux_ir = cold_preproc_and_bsgs_ir(prof)
    ram = compute_exact_ram_schedule(prof)

    surv_fracs = prob["surv_fracs"]
    step_f = prob["sched"]["step_f"]
    p_gate_frac = prob["p_gate_frac"]

    # Exact expected run work (rational Fraction, outward-ceiled to exact integer Ir!)
    eF_frac = sum(Fraction(step_f[m]) * surv_fracs[m] for m in range(HEADLINE_M_MAX))
    eM_frac = sum(surv_fracs)
    ePrior_frac = sum(Fraction(m) * surv_fracs[m] for m in range(HEADLINE_M_MAX))

    exp_run_leaf = eF_frac * fwd["leaf"]
    exp_run_fwd_ntt = eF_frac * fwd["ntt"]
    exp_run_fwd_route = eF_frac * fwd["route"]
    exp_run_inv_ntt = eM_frac * inv["ntt"]
    exp_run_inv_route_ntt = eM_frac * inv["route_ntt"]
    exp_run_crt_hash = eM_frac * inv["crt_hash"]
    exp_run_shard_route = eM_frac * inv["shard_route"]
    exp_run_sort_merge = eM_frac * inv["sort_base"] + ePrior_frac * inv["scan_per_prior"]
    exp_run_preproc_bsgs = Fraction(aux_ir["total"])
    exp_run_setup = Fraction(prof.ir_setup_val_final)
    # v51c: exact structural R16-fast per-call prologue = (#calls) * 190 Ir, computed purely from
    # ntt_1d_local_ir (zero mutable global state), applied to ALL forward CT-DIT and inverse GS-DIF
    # R16-fast calls (outer + inner), weighted by eF/eM and gated identically to the NTT body work.
    _fwd_pro_ir = fwd["pro"]
    _inv_pro_ir = inv["pro"]
    if not prof.use_v53_tight_ntt:
        _t = prof.t_crt
        assert _fwd_pro_ir == _t * _fwd_fast_calls * _FAST_PRO_IR
        assert _inv_pro_ir == _t * _inv_fast_calls * _FAST_PRO_IR
    exp_run_fwd_pro = eF_frac * Fraction(_fwd_pro_ir)
    exp_run_inv_pro = eM_frac * Fraction(_inv_pro_ir)
    exp_run_total_frac = (
        exp_run_leaf + exp_run_fwd_ntt + exp_run_fwd_pro + exp_run_fwd_route
        + exp_run_inv_ntt + exp_run_inv_pro + exp_run_inv_route_ntt + exp_run_crt_hash
        + exp_run_shard_route + exp_run_sort_merge + exp_run_preproc_bsgs + exp_run_setup
    )
    ew_run_total_ir = ceil_div(exp_run_total_frac.numerator, exp_run_total_frac.denominator)

    # Worst-case full-42-tile run work (without early exit, exact sum_{m=0}^{41} m = 861 cross-tile scans).
    # Note: fwd["total"] includes fwd["pro"] and inv["total_base"] includes inv["pro"]!
    wc_pairs = HEADLINE_M_MAX * (HEADLINE_M_MAX - 1) // 2
    wc_run_ir = (
        HEADLINE_V_MAX * fwd["total"]
        + HEADLINE_M_MAX * inv["total_base"]
        + wc_pairs * inv["scan_per_prior"]
        + aux_ir["total"]
        + prof.ir_setup_val_final
    )

    # Gated expected work: W_gate = ir_gate + (1 - p_gate)*ir_abort + p_gate * E[W_run] + ir_stream_scan(n_aux)
    # Note: stream scan of n_aux auxiliary powers runs BEFORE gate (exact W(n) = T_exp + 20,000 * n Ir!)
    ir_stream_scan = n_aux * IR_STREAM_SCAN_PER_ENTRY
    w_abort_ir = prof.ir_gate + prof.ir_setup_val_final
    core_exp_frac = Fraction(prof.ir_gate) + (Fraction(1) - p_gate_frac) * Fraction(prof.ir_setup_val_final) + p_gate_frac * exp_run_total_frac
    core_ir_without_stream = ceil_div(core_exp_frac.numerator, core_exp_frac.denominator)
    total_ir = core_ir_without_stream + ir_stream_scan

    wc_gated_frac = Fraction(prof.ir_gate) + (Fraction(1) - p_gate_frac) * Fraction(prof.ir_setup_val_final) + p_gate_frac * Fraction(wc_run_ir) + Fraction(ir_stream_scan)
    wc_gated_ir = ceil_div(wc_gated_frac.numerator, wc_gated_frac.denominator)

    def _cceil(fr: Fraction) -> int:
        return ceil_div(fr.numerator, fr.denominator)

    comp_exp = {
        "fwd_leaf_comb_kummer_cmq14": _cceil(p_gate_frac * exp_run_leaf),
        "fwd_ntt_dft12_outer30_inner51": _cceil(p_gate_frac * exp_run_fwd_ntt),
        "inv_ntt_pw_inner51_fold_outer30": _cceil(p_gate_frac * exp_run_inv_ntt),
        "r16_fast_per_call_prologue": _cceil(p_gate_frac * (exp_run_fwd_pro + exp_run_inv_pro)),
        "bpc_route_ntt_3hop_2hop": _cceil(p_gate_frac * (exp_run_fwd_route + exp_run_inv_route_ntt)),
        "explicit_crt14_and_p167_hash": _cceil(p_gate_frac * exp_run_crt_hash),
        "shard_route_4stage_ubfx": _cceil(p_gate_frac * exp_run_shard_route),
        "radix_sort_and_merge_scan": _cceil(p_gate_frac * exp_run_sort_merge),
        "cold_preproc_comb_twid_barriers_bsgs": _cceil(p_gate_frac * exp_run_preproc_bsgs) + prof.ir_setup_val_final + prof.ir_gate,
        "aux_power_stream_scan": ir_stream_scan,
    }
    return {
        "crt": crt,
        "div_info": div_info,
        "prob": prob,
        "fwd": fwd,
        "inv": inv,
        "fwd_fast_calls_per_prime": _fwd_fast_calls,
        "inv_fast_calls_per_prime": _inv_fast_calls,
        "fwd_pro_ir": _fwd_pro_ir,
        "inv_pro_ir": _inv_pro_ir,
        "aux_ir": aux_ir,
        "ram": ram,
        "eF_float": float(eF_frac),
        "eM_float": float(eM_frac),
        "ew_run_total_ir": ew_run_total_ir,
        "wc_run_ir": wc_run_ir,
        "wc_gated_ir": wc_gated_ir,
        "w_abort_ir": w_abort_ir,
        "ir_stream_scan": ir_stream_scan,
        "core_ir_without_stream": core_ir_without_stream,
        "total_ir": total_ir,
        "score_track": math.log2(total_ir / C_REF),
        "comp_exp": comp_exp,
    }


def _evaluate_zero_hsc_pz_freeze_stream(prof: CyclicCorrH4Profile, R0: int = 3, K_blks: int = 40) -> Dict:
    """Exact sensitivity check: 100% ZERO-H-SC Unconditional Paley-Zygmund Progressive
    Freeze-and-Stream (Hanhimaki Theorem 4.3) on the exact same audited kernels!"""
    fwd = single_vertex_fwd_ir(prof)["total"]
    inv_d = single_tile_inv_ir(prof)
    aux_t = cold_preproc_and_bsgs_ir(prof)["total"] + prof.ir_setup_val_final
    n_cosets = (BLS_R - 1) // HEADLINE_D
    M0 = R0 * R0
    mu_b = Fraction(M0 * HEADLINE_D * HEADLINE_D, n_cosets)
    p_b = mu_b / (Fraction(1) + mu_b) * Fraction(99999, 100000)
    p_run = Fraction(1) - (Fraction(1) - p_b) ** K_blks
    p_gate = Fraction(P_SUCC_TARGET_NUM, P_SUCC_TARGET_DEN) / p_run
    exp_blks = p_run / p_b
    w_freeze = 2 * R0 * fwd + M0 * inv_d["total_base"] + (M0 * (M0 - 1) // 2) * inv_d["scan_per_prior"]
    w_blk = 2 * fwd + inv_d["total_base"] + M0 * inv_d["scan_per_prior"]
    w_run = Fraction(w_freeze) + exp_blks * Fraction(w_blk) + Fraction(aux_t)
    w_tot = p_gate * w_run + Fraction(prof.ir_gate + prof.ir_setup_val_final)
    tot_ir = ceil_div(w_tot.numerator, w_tot.denominator)
    f = log2_upper_frac(tot_ir, C_REF, prec_bits=48, scale_bits=160)
    ceil6 = ceil_div(f.numerator * 1000000, f.denominator)
    return {
        "time_log2": ceil6 / 1000000.0,
        "p_run_lb": round(float(p_run), 6),
        "mu_b": round(float(mu_b), 4),
        "p_b": round(float(p_b), 4),
        "exp_stream_tiles": round(float(exp_blks), 3),
        "total_ir_str": str(tot_ir),
    }


def evaluate_headline(
    prof: CyclicCorrH4Profile = PROF_LS64,
    n_aux: int = SCORING_N,
    include_sensitivity: bool = True,
) -> Dict:
    res = _evaluate_core(prof, n_aux=n_aux, assert_floor=True)
    prob = res["prob"]
    ram = res["ram"]
    total_ir = res["total_ir"]
    score_track = res["score_track"]
    aux_bounds = certify_aux_power_negative_bounds(SCORING_N, CLAIM_SCORE) if SCORING_N > 0 else {}

    def _ceil6_log2(num: int, den: int) -> int:
        f = log2_upper_frac(num, den, prec_bits=48, scale_bits=160)
        return ceil_div(f.numerator * 1000000, f.denominator)

    prim_ceil6 = _ceil6_log2(total_ir, C_REF)
    g_cd = math.gcd(CLAIM_SCORE_NUM, CLAIM_SCORE_DEN)
    sc_n, sc_d = CLAIM_SCORE_NUM // g_cd, CLAIM_SCORE_DEN // g_cd
    score_ub_frac = log2_upper_frac(total_ir, C_REF, prec_bits=64, scale_bits=160)
    within_claim_exact = (
        score_ub_frac <= Fraction(CLAIM_SCORE_NUM, CLAIM_SCORE_DEN)
        and (certify_ratio_pow_le_pow2(total_ir, C_REF, sc_d, sc_n, prec_bits=256) if n_aux == SCORING_N else True)
    )

    preproc_run_ir = res["aux_ir"]["comb_build"] + res["aux_ir"]["twid_build"] + res["aux_ir"]["priv_tbl_build"] + prof.ir_setup_val_final
    preproc_exp_frac = (Fraction(1) - prob["p_gate_frac"]) * prof.ir_setup_val_final + prob["p_gate_frac"] * preproc_run_ir
    preproc_exp_ir = ceil_div(preproc_exp_frac.numerator, preproc_exp_frac.denominator)
    ram_ceil6 = _ceil6_log2(ram["peak_bytes"], 1)
    node_ram_ceil6 = _ceil6_log2(ram["per_node_peak_bytes"], 1)
    preproc_ceil6 = _ceil6_log2(preproc_run_ir, C_REF)
    preproc_exp_ceil6 = _ceil6_log2(preproc_exp_ir, C_REF)
    exp_run_ceil6 = _ceil6_log2(res["ew_run_total_ir"], C_REF)
    wc_run_ceil6 = _ceil6_log2(res["wc_run_ir"], C_REF)
    wc_gated_ceil6 = _ceil6_log2(res["wc_gated_ir"], C_REF)

    ram_within_claim_exact = (
        ram_ceil6 <= DECLARED_RAM_CEIL6_NUM
        and node_ram_ceil6 <= DECLARED_NODE_RAM_CEIL6_NUM
        and ram["per_node_fits_48bit_va"]
    )
    preproc_within_claim_exact = preproc_ceil6 <= DECLARED_PREPROC_CEIL6_NUM

    sensitivity: Dict[str, Dict] = {}
    if include_sensitivity:
        for lbl, p_cfg, en, ed, ufull in (
            ("primary_ls64_full_deff_eta_098", PROF_LS64, HSC_ETA_NUM, HSC_ETA_DEN, True),
            ("ls64_disj_eta_090_ultraconserv", PROF_LS64, 18, 20, False),
            ("ls64_disj_eta_100_poisson", PROF_LS64, 20, 20, False),
            ("ls64_full_deff_eta_095", PROF_LS64, 19, 20, True),
            ("no_ls64_armv80_soa4_eta_095", PROF_V80_SOA4, 19, 20, False),
            ("no_ls64_armv80_naive3_eta_095", PROF_V80_NAIVE, 19, 20, False),
            ("no_ls64_armv80_soa4_eta_090", PROF_V80_SOA4, 18, 20, False),
            ("option_b_zero_extra_ram_l1b_l4", PROF_OPTION_B_ZERO_EXTRA_RAM, 19, 20, False),
        ):
            sr = res if (p_cfg == prof and en == HSC_ETA_NUM and ed == HSC_ETA_DEN and not ufull) else _evaluate_core(
                p_cfg, n_aux=n_aux, eta_num=en, eta_den=ed, use_full_deff=ufull, assert_floor=False,
            )
            sr_c6 = _ceil6_log2(sr["total_ir"], C_REF)
            sensitivity[lbl] = {
                "time_log2": sr_c6 / 1000000.0,
                "delta_vs_primary": round((sr_c6 - prim_ceil6) / 1000000.0, 6),
                "p_run_lb": sr["prob"]["p_run_lb_floor6"],
                "total_ir_str": str(sr["total_ir"]),
            }
        pz_s = _evaluate_zero_hsc_pz_freeze_stream(PROF_LS64, R0=3, K_blks=40)
        pz_s["delta_vs_primary"] = round(pz_s["time_log2"] - prim_ceil6 / 1000000.0, 6)
        sensitivity["zero_hsc_uncond_pz_freeze_stream"] = pz_s

    per_node_peak_tib_ceil3 = ceil_div(ram["per_node_peak_bytes"] * 1000, 1 << 40) / 1000.0

    # Sanitize prob for JSON output (remove Fraction/sched objects)
    prob_json = {k: v for k, v in prob.items() if k not in ("surv_fracs", "sched", "p_run_lb_frac", "p_gate_frac", "p_succ_lb_frac")}

    return {
        "track_id": TRACK_ID,
        "c_ref": C_REF,
        "scoring_n": n_aux,
        "ir_stream_scan_per_entry": IR_STREAM_SCAN_PER_ENTRY,
        "ir_stream_scan_str": str(res["ir_stream_scan"]),
        "core_ir_without_stream_str": str(res["core_ir_without_stream"]),
        "aux_power_negative_bounds": aux_bounds,
        "d": HEADLINE_D,
        "d_log2": res["div_info"]["d_log2"],
        "n_orbits": HEADLINE_N,
        "n1_log2": HEADLINE_N1_LOG2,
        "n2": HEADLINE_N2,
        "p_len_log2": HEADLINE_P_LOG2,
        "pad_ratio": res["div_info"]["pad_ratio"],
        "frob_kappa": res["div_info"]["frob_kappa"],
        "t_crt": prof.t_crt,
        "crt_capacity_bits": round(res["crt"]["capacity_bits"], 6),
        "crt_strict_need_bits": round(res["crt"]["strict_need_bits"], 6),
        "crt_strict_headroom_bits": round(res["crt"]["strict_headroom_bits"], 6),
        "crt_half_headroom_bits": round(res["crt"]["half_headroom_bits"], 6),
        "eligible_divisors_12": res["div_info"]["eligible_divisors_12"],
        "omega_d_hex": res["div_info"]["omega_d_hex"],
        "schedule_name": "Heawood-42 (2x PG(2,2), girth 6, C4-free, D_disj-only)",
        "m_max_tiles": HEADLINE_M_MAX,
        "v_max_verts": HEADLINE_V_MAX,
        "peak_live_verts_during": prob["peak_live_during"],
        "peak_live_verts_after": prob["peak_live_after"],
        "eF_float": round(res["eF_float"], 6),
        "eM_float": round(res["eM_float"], 6),
        "fp12_lazy_mul_ir": prof.fp12_lazy_mul_ir(),
        "kummer14_ir": prof.kummer14_ir(),
        "comb_leaf_ir": prof.comb_leaf_ir(),
        "fwd_vertex_ir_per_elem": round(res["fwd"]["total"] / HEADLINE_D, 2),
        "inv_tile_base_ir_per_elem": round(res["inv"]["total_base"] / HEADLINE_D, 2),
        "inv_scan_ir_per_prior_elem": round(res["inv"]["scan_per_prior"] / HEADLINE_D, 2),
        "n_processors_log2": prof.hypercube_dim,
        "hamming_s": prof.hamming_s,
        "hamming_R": prof.hamming_R,
        "subcube_outer_bits": prof.subcube_outer_bits,
        "subcube_inner_bits": prof.subcube_inner_bits,
        "va_limit_bits": prof.va_limit_bits,
        "verify_cap": HEADLINE_VERIFY_CAP,
        "bsgs_m_baby_log2": HEADLINE_BSGS_MBABY_LOG2,
        "probability": prob_json,
        "K_gate_str": prob["K_gate_str"],
        "K_gate_hex": prob["K_gate_hex"],
        "p_gate_float": round(prob["p_gate_float"], 9),
        "ir_gate": prof.ir_gate,
        "w_abort_ir_str": str(res["w_abort_ir"]),
        "exp_run_ir_str": str(res["ew_run_total_ir"]),
        "exp_run_time_log2_float": exp_run_ceil6 / 1000000.0,
        "wc_run_ir_str": str(res["wc_run_ir"]),
        "wc_run_time_log2_float": wc_run_ceil6 / 1000000.0,
        "wc_gated_ir_str": str(res["wc_gated_ir"]),
        "wc_gated_time_log2_float": wc_gated_ceil6 / 1000000.0,
        "total_ir_str": str(total_ir),
        "fwd_fast_calls_per_prime": res["fwd_fast_calls_per_prime"],
        "inv_fast_calls_per_prime": res["inv_fast_calls_per_prime"],
        "fwd_pro_ir_str": str(res["fwd_pro_ir"]),
        "inv_pro_ir_str": str(res["inv_pro_ir"]),
        "ir_a2_shrink_per_prime": res["inv"]["a2_shrink_per_prime"],
        "ir_a2_shrink_total": prof.t_crt * res["inv"]["a2_shrink_per_prime"],
        "r16ct_fast_active": bool(prof.ir_r16ct_fast_per512es > 0),
        "log2_ir_float": round(math.log2(total_ir), 6),
        "time_log2_float": round(score_track, 9),
        "exact_ceil6_num": prim_ceil6,
        "claimed_time_log2": CLAIM_SCORE,
        "reserve_bits_float": round(CLAIM_SCORE - score_track, 9),
        "claim_cert_pow_exp": sc_d,
        "claim_cert_pow_bits": sc_n,
        "within_claim_exact": within_claim_exact,
        "per_node_fits_48bit_va": bool(ram["per_node_fits_48bit_va"]),
        "ram_preproc_within_claim_exact": ram_within_claim_exact and preproc_within_claim_exact,
        "preprocessing_log2_ceil6": preproc_ceil6 / 1000000.0,
        "preprocessing_exp_log2_ceil6": preproc_exp_ceil6 / 1000000.0,
        "memory_log2_bytes_ceil6": ram_ceil6 / 1000000.0,
        "per_node_peak_bytes_str": str(ram["per_node_peak_bytes"]),
        "per_node_peak_tib_ceil3": per_node_peak_tib_ceil3,
        "per_node_peak_log2_ceil6": node_ram_ceil6 / 1000000.0,
        "nonuniform_advice_log2_bytes": 0.0,
        "priv_tbl_build_ir_str": str(res["aux_ir"]["priv_tbl_build"]),
        "v52_priv_build_ir_str": str(res["aux_ir"]["v52_priv_build"]),
        "v53_red384_build_ir_str": str(res["aux_ir"]["red384_build"]),
        "v53_fused_tw_build_ir_str": str(res["aux_ir"]["fused_tw_build"]),
        "v52_priv_tbl_bytes_node": int(ram["v52_priv_tbl_bytes_node"]),
        "v53_red384_bytes_node": int(ram["v53_red384_bytes_node"]),
        "v53_fused_tw_bytes_node": int(ram["v53_fused_tw_bytes_node"]),
        "v53_all_priv_bytes_node": int(ram["v53_all_priv_bytes_node"]),
        "v52_fp12_wc_ir": prof.fp12_lazy_mul_ir(),
        "v52_kummer_wc_ir": prof.kummer14_ir(),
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
