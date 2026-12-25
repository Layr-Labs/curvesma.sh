"""Analytical scalar ARMv8.7-A (+ls64) expected-work ledger, exact tile-by-tile 4-phase RAM
schedule (< 2^48 B/node including 1.50 TiB P191 private RAM, lazy-step frontier checkpoints,
and B = 2^39 chained hash table + pre-allocated flat record pool), 2^30 (2^16x2^14) x 15*2^46
(Good-Thomas 15 x 2^18 x 2^16 x 2^12) Bailey 4-step NTT + BPC routing model, and full
sensitivity & ablation matrix for BLS12-381 bls-v56-stacked on P = 2^48 H(4, 4096) nodes.

Every kernel Ir constant (body, per_grp, prologue, AND v8.0-A +3/ls64) is strictly >= the exact
dynamic retired instruction count audited by arm64_kernel_audit.py, legal_stack_v52_audit.py,
and v56_audit.py across ALL 89 symbols in 14 consolidated .s files."""
from __future__ import annotations

from dataclasses import dataclass, replace
from fractions import Fraction
import math
import os
import sys
from typing import Dict, List, Tuple

_HERE = os.path.dirname(os.path.abspath(__file__))
if _HERE not in sys.path:
    sys.path.insert(0, _HERE)

from ledger_prob import *  # noqa: F401,F403
from ledger_prob import _build_disjoint_block_schedule

# =============================================================================
# bls-v56-stacked Private-RAM Flat-64 Table Geometry (ALL < 2^48 B/node!)
# =============================================================================
L2C_ROWS_NODE = 12 * (1 << 30) + (1 << 22)
L2C_BYTES_NODE = L2C_ROWS_NODE * 128
L3A_ROWS_NODE = sum((1 << 31) + ceil_div(q, 1 << 31) for _, q, _ in CRT14_PRIME_SPECS)
L3A_BYTES_NODE = L3A_ROWS_NODE * 64
L5_N_CONSTS = 16
L5_ROWS_PER_CONST = 15 * (1 << 24) + (BLS_P >> 360) + 1
L5_ROWS_NODE = L5_N_CONSTS * L5_ROWS_PER_CONST
L5_BYTES_NODE = L5_ROWS_NODE * 64
V52_PRIV_TBL_BYTES_NODE = L2C_BYTES_NODE + L3A_BYTES_NODE + L5_BYTES_NODE

RED384_TOP_ROWS = ((24 * BLS_P * BLS_P) >> (384 + 352)) + 16
RED384_BANK_ROWS = [1 << 32] * 11 + [RED384_TOP_ROWS]
RED384_TOTAL_ROWS = sum(RED384_BANK_ROWS)
RED384_BYTES_NODE = RED384_TOTAL_ROWS * 64

# V56 fused twiddle table for 2^16x2^14 outer + 2^18x2^16x2^12 inner (14 primes, 0-ULP 32 Ir/pair!)
V56_FUSED_TW_PAIRS_NODE = HEADLINE_T_CRT * (
    12 * (1 << 16) * 2 + 12 * (1 << 30) * 2 + (1 << 17) + (1 << 17) * 2 + (1 << 28) * 2
)
V56_FUSED_TW_BYTES_NODE = V56_FUSED_TW_PAIRS_NODE * 16

# V56 Private-RAM 12x32b P191 Table (1.500 TiB/node, SAME 32B stride as P167, cold build 22 Ir/row billed 100%!)
V56_P191_TBL_ROWS_NODE = 12 * (1 << 32)
V56_P191_TBL_BYTES_NODE = V56_P191_TBL_ROWS_NODE * 32

V56_PRIV_TBL_BYTES_NODE = (
    V52_PRIV_TBL_BYTES_NODE + RED384_BYTES_NODE + V56_FUSED_TW_BYTES_NODE + V56_P191_TBL_BYTES_NODE
)

# V56-CHAIN-HASH (B = 2^39 head table = 4.0 TiB/node, 16 B/node flat linked pool)
V56_CHAIN_HASH_HEAD_BYTES_NODE = CHAIN_HASH_B * 8
V56_CHAIN_HASH_NODE_BYTES = 16

# V56-LAZY-STEP-CHAIN frontier checkpoint sizes per orbit (100% billed in RAM & Ir!)
V56_CKPT_A_BYTES_ORBIT = 576             # 12 x 6 x 8 B Fp12 frontier element
V56_CKPT_B_BYTES_ORBIT = 4096            # 576B y^k + 576B raw y^2 + 1472B y^2 3x5-pt + 1472B y^4 3x5-pt (64B-aligned!)


# =============================================================================
# Audited Scalar ARMv8.7-A (+ls64) & Pure ARMv8.0-A (no-LS64) Profiles
# =============================================================================
@dataclass(frozen=True)
class CyclicCorrH4Profile:
    hamming_s: int = 4
    hamming_R: int = 4096
    hamming_b: int = 12
    hypercube_dim: int = 48
    va_limit_bits: int = 48
    subcube_outer_bits: int = 30
    subcube_inner_bits: int = 18
    t_crt: int = HEADLINE_T_CRT
    k_frob: int = HEADLINE_K
    comb_windows: int = 4
    comb_elem_bytes: int = 1024
    rec_bytes: int = 32
    edge_ring_bytes: int = 65536
    cap_node_pct: int = CAP_NODE_PCT
    cap_edge_pct: int = CAP_EDGE_PCT
    cap_edge_floor: int = CAP_EDGE_FLOOR
    n_global_barriers: int = 60000
    ir_gate: int = IR_GATE
    ir_setup_val_final: int = 200_000_000
    is_v80: bool = False

    hop_num: int = 17
    hop_den: int = 16
    ir_hop_barrier: int = 25
    ir_r2_top_ct_per16es: int = 56
    ir_r2_top_gs_per16es: int = 64
    ir_r2_top_ct_pro: int = 22
    ir_r2_top_gs_pro: int = 25
    ir_dft12_per12: int = 128
    ir_pw_per8: int = 64
    ir_twist_per8: int = 85
    ir_fold_per8: int = 56
    ir_prune_per8: int = 6
    ir_shrink_per8: int = 21
    ir_transp8x8_per64: int = 92
    ir_mul6x6: int = 172
    ir_mont_red6: int = 210
    ir_mul_mont: int = 386
    ir_fp2_mul_lazy: int = 653
    ir_add6: int = 31
    ir_sub6: int = 26
    ir_halve6: int = 31
    ir_add12: int = 31
    ir_sub12_wc: int = 62
    ir_sub12_cond4: int = 47
    ir_cmq14: int = 626
    ir_leaf_exp_recode: int = 224
    ir_crt14: int = 795
    ir_hash_p167: int = 391
    ir_hash_p64_k20: int = 272

    # v52 private-RAM + L1b/L4 kernels (cmq14 upgraded to ldp-packed V56 423 Ir LS64 / 504 Ir v8.0-A!)
    use_v52_fp12_toom3: bool = True
    ir_fp6_eval: int = 301
    ir_fp6_interp: int = 1156
    ir_fp12_glue: int = 601
    use_v52_cmq14_l2c: bool = True
    ir_cmq14_l2c: int = 423
    use_v52_crt14_l3a: bool = True
    ir_crt14_l3a: int = 645
    use_v52_comb_k18: bool = True
    ir_hash_p64_k18: int = 243
    use_v52_kummer13: bool = True
    ir_kummer_mul_const: int = 248
    use_v52_priv_tables: bool = True
    ir_tbld_cmq14: int = 97
    ir_tbld_modp6: int = 40

    # v53/v54/v55 kernels
    use_v53_fused_tw: bool = True
    use_v53_lazy12_glue: bool = True
    use_v53_red384: bool = True
    use_v54_toom3_comb: bool = True
    ir_v53_r2_ct_shrink: int = 64
    ir_v53_r2_ct_shrink_pro: int = 19
    ir_v53_r2_ct_untw: int = 24
    ir_v53_r2_ct_untw_pro: int = 9
    ir_v53_tw_gen_pair: int = 32
    ir_v53_fp12_glue_lazy12: int = 659
    ir_v53_red384_12x: int = 2020
    ir_v54_toom3_5pt_addsub: int = 318
    ir_v54_fp12_glue_neg: int = 749
    ir_part_comb_resp1024: int = 79
    ir_v55_cyclo_sqr_body: int = 5791

    # Wave-4 V56 Inventions (100% live-measured ceilings from ScalarArm64Emu!)
    use_v56_lazy_step_chain: bool = True
    ir_v56_ckpt_copy_576b: int = 35      # Live-audited _v56_ckpt_576b_copy_ls64_asm (18 ls64 -> 89 Ir v8.0-A!)
    ir_v56_ckpt_io: int = 70             # 2x _v56_ckpt_576b_copy_ls64_asm (read + write 576B; 178 Ir v8.0-A!)
    ir_v56_preeval_io: int = 102         # Live-audited _v56_preeval_1472b_copy_ls64_asm (46 ls64 -> 240 Ir v8.0-A!)

    use_v56_chain_hash: bool = True
    ir_v56_ch_base: int = 19             # Live-audited _chain_hash_probe_insert_v56_asm (extr [48..86] + tag chk, 0 ls64!)
    ir_v56_ch_walk: int = 8              # _chain_hash_probe_insert_v56_asm walk step (0 ls64!)
    ir_v56_ch_zero_per64B: int = 3       # _chain_hash_zero_heads_v56_ls64_asm (2.50 <= 3 Ir/64B LS64, 6 v8.0-A!)
    ir_v56_ch_tag167_verify: int = 18    # Live-audited _chain_hash_tag167_cmp_v56_asm (18 Ir, 0 ls64!)

    use_v56_crt_p191_fused: bool = True
    ir_v56_crt_p191_fused: int = 945     # _explicit_crt14_p191_horner_fused_v56_ls64_asm (31 ls64 -> 1038 v8.0-A!)
    ir_v56_tbld_p191: int = 22           # _tbld_p191_12x32_step_asm (0 ls64!)
    ir_v55b_shoup_scale_per8: int = 29   # _ntt61_shoup_scale_soa8_ls64_asm (2 ls64 -> 35 v8.0-A! DC bin 0 exact!)
    ir_v55b_shoup_scale_pro: int = 7

    # V56 x23+stride-walk 3-tier R16 (5x, 8x, 20x; ALL GS keep full safe exit Barretts!)
    ir_v56_r16_grp: int = 10
    ir_v56_r16_pro: int = 32
    ir_v56_5x_r16_ct_blk: int = 1623
    ir_v56_8x_r16_ct_blk: int = 1559
    ir_v56_20x_r16_ct_blk: int = 1491
    ir_v56_5x_r16_gs_blk: int = 1614
    ir_v56_8x_r16_gs_blk: int = 1598
    ir_v56_20x_r16_gs_blk: int = 1550
    ir_v56_r16_tw_loc_pro: int = 22
    ir_v56_5x_r16_ct_tw_loc: int = 204
    ir_v56_5x_r16_gs_tw_loc: int = 204
    ir_v56_8x_r16_ct_tw_loc: int = 204   # Uses 5x_ct_tw_loc (<=2.55q exit -> pw_mul_nobar <=0.88q -> 8x_gs pk2 <=6.52q < 8.626q!)
    ir_v56_8x_r16_gs_tw_loc: int = 202
    ir_v56_20x_r16_ct_tw_loc: int = 196  # Uses 8x_ct_tw_loc (<=4.50q exit -> pw_mul_nobar <=1.00q -> 20x_gs_tw_loc <=16.0q < 20.42q!)
    ir_v56_20x_r16_gs_tw_loc: int = 190  # Safe DC-lane x0 exit Barrett (<=0.55q into 20x_R16_GS!)

    # V56 R4_TOP (2^14 = 4*16^3 & 2^18 = 4*16^4)
    ir_v56_r4_tw_pro: int = 28
    ir_v56_r4_untw_pro: int = 27
    ir_v56_r4_ct_tw_5x: int = 277
    ir_v56_r4_ct_tw_8x: int = 213
    ir_v56_r4_gs_tw: int = 212
    ir_v56_r4_gs_untw_5x: int = 181
    ir_v56_r4_gs_untw_8x: int = 117

    # V56 DFT_15 (LS64: 8-lane SoA8 120e/blk, 5x m0-2q centered & 20x m0-Barretted!; v8.0-A: 0-ls64 GT 15e/blk!)
    ir_v56_dft15_5x_num: int = 1793      # s12-2q + m0-2q centered SoA8 DFT_15 (exact interval <= 4.43q << 5.092q!)
    ir_v56_dft15_20x_num: int = 1507
    ir_v56_dft15_den: int = 120
    ir_v56_dft15_pro: int = 27

    # V56 zero-Barrett pw_mul, Barretted fold_mod_root, & stp 8x8 transpose (live-measured exact!)
    ir_v56_pw_nobar_per8: int = 48
    ir_v56_pw_nobar_pro: int = 16
    ir_v56_fold_nobar_per8: int = 56     # Safe Barretted _ntt61_fold_mod_root_soa8_ls64_asm (56 Ir/8, pro=20<=22, 3 ls64!)
    ir_v56_fold_nobar_pro: int = 22
    ir_v56_transp8x8_stp_per64: int = 84
    ir_v56_transp8x8_stp_pro: int = 15

    # Retained base aux costs (for arm64_kernel_audit & fallback sensitivity)
    ir_radix16_pass: int = 16
    ir_coalesce16_dedup: int = 10
    ir_part32: int = 16
    ir_part_comb_req16: int = 14
    ir_part_comb_resp640: int = 56
    ir_radix32_pass: int = 18
    ir_merge_2way: int = 12
    ir_merge_scan: int = 16
    ir_merge_scan_ro: int = 12

    def hop_ir_words(self, n_words: int) -> int:
        return ceil_div(n_words * self.hop_num, self.hop_den)

    def active_comb_bytes(self) -> int:
        return self.comb_elem_bytes if self.use_v54_toom3_comb else 640

    def active_part_comb_resp(self) -> int:
        return self.ir_part_comb_resp1024 if self.use_v54_toom3_comb else self.ir_part_comb_resp640

    def fp12_cyclo_sqr_ir(self) -> int:
        red_ir = self.ir_v53_red384_12x if self.use_v53_red384 else 12 * self.ir_mont_red6
        return self.ir_v55_cyclo_sqr_body + red_ir

    def fp12_lazy_mul_ir(self) -> int:
        if self.use_v52_fp12_toom3 and self.use_v53_lazy12_glue:
            fp6_no_red = 2 * self.ir_fp6_eval + 5 * self.ir_fp2_mul_lazy + self.ir_fp6_interp
            red_ir = self.ir_v53_red384_12x if self.use_v53_red384 else 12 * self.ir_mont_red6
            return 12 * self.ir_add6 + 3 * fp6_no_red + self.ir_v53_fp12_glue_lazy12 + red_ir
        fp6_ir = 2 * self.ir_fp6_eval + 5 * self.ir_fp2_mul_lazy + self.ir_fp6_interp + 6 * self.ir_mont_red6
        return 12 * self.ir_add6 + 3 * fp6_ir + self.ir_fp12_glue

    def fp12_comb_pair_mul_ir(self) -> int:
        if self.use_v54_toom3_comb and self.use_v52_fp12_toom3 and self.use_v53_lazy12_glue:
            fp6_preeval_no_red = 5 * self.ir_fp2_mul_lazy + self.ir_fp6_interp
            red_ir = self.ir_v53_red384_12x if self.use_v53_red384 else 12 * self.ir_mont_red6
            glue_wc = max(self.ir_v53_fp12_glue_lazy12, self.ir_v54_fp12_glue_neg)
            return 2 * self.ir_v54_toom3_5pt_addsub + 3 * fp6_preeval_no_red + glue_wc + red_ir
        return self.fp12_lazy_mul_ir() + 2 * 6 * self.ir_sub6

    def kummer14_ir(self) -> int:
        if self.use_v52_kummer13:
            return 13 * self.ir_kummer_mul_const + 40 * self.ir_add6 + 24 * self.ir_sub6 + 4 * self.ir_halve6 + 120
        return 14 * self.ir_mul_mont + 40 * self.ir_add6 + 24 * self.ir_sub6 + 4 * self.ir_halve6 + 120

    def comb_lookup_net_ir(self) -> int:
        coalesce_step = 4 * self.ir_radix16_pass + self.ir_coalesce16_dedup
        resp_words = self.active_comb_bytes() // 8
        return (
            4 * (self.ir_hash_p64_k18 if self.use_v52_comb_k18 else self.ir_hash_p64_k20)
            + 5 * coalesce_step
            + 4 * self.ir_part_comb_req16 + 4 * self.hop_ir_words(2)
            + 64
            + 4 * self.active_part_comb_resp() + 4 * self.hop_ir_words(resp_words)
            + 16
        )

    def comb_leaf_ir(self) -> int:
        if self.use_v54_toom3_comb and self.use_v52_fp12_toom3 and self.use_v53_lazy12_glue:
            mul_ir = 2 * self.fp12_comb_pair_mul_ir() + self.fp12_lazy_mul_ir()
        else:
            mul_ir = 4 * 6 * self.ir_sub6 + 3 * self.fp12_lazy_mul_ir()
        return (
            self.ir_leaf_exp_recode
            + 4 * self.comb_lookup_net_ir()
            + mul_ir
            + self.kummer14_ir()
            + 12 * (self.ir_cmq14_l2c if self.use_v52_cmq14_l2c else self.ir_cmq14)
            + 168
        )

    def lazy_step_a_ir(self, c_idx: int) -> int:
        """V56-LAZY-STEP-CHAIN Side-A cost per orbit at step c_idx (100% billing 576B ckpt I/O!)."""
        if c_idx == 0:
            return self.comb_leaf_ir() + self.ir_v56_ckpt_io
        cmq = self.ir_cmq14_l2c if self.use_v52_cmq14_l2c else self.ir_cmq14
        kcm = self.kummer14_ir() + 12 * cmq + 168
        return self.fp12_cyclo_sqr_ir() + kcm + self.ir_v56_ckpt_io

    def lazy_step_b_ir(self, e_idx: int) -> int:
        """V56-LAZY-STEP-CHAIN Side-B extended odd-prime {1,3,5,7,11,13,17,19,23,29} cost per orbit
        (100% billing 576B Fp12 frontier ckpt I/O + 2048B y^2 pre-eval I/O!)."""
        if e_idx == 0:
            return self.comb_leaf_ir() + self.ir_v56_ckpt_io
        cmq = self.ir_cmq14_l2c if self.use_v52_cmq14_l2c else self.ir_cmq14
        kcm = self.kummer14_ir() + 12 * cmq + 168
        sqr_ir = self.fp12_cyclo_sqr_ir()
        y2_setup = sqr_ir + 6 * self.ir_add6 + 3 * self.ir_fp6_eval + self.ir_v56_preeval_io
        half_mul = self.fp12_lazy_mul_ir() - 6 * self.ir_add6 - 3 * self.ir_fp6_eval
        if e_idx == 1:
            # Save raw y^2 (576 B) alongside y^2 3x5-pt pre-eval so e_idx=4 can square y^2 -> y^4!
            return y2_setup + half_mul + kcm + self.ir_v56_ckpt_io + self.ir_v56_ckpt_copy_576b
        if e_idx == 4:
            # 11 = 7 + 4 -> reload raw y^2 (576 B) + square to y^4 + save y^4 3x5-pt pre-eval!
            return y2_setup + half_mul + kcm + self.ir_v56_ckpt_io + self.ir_v56_ckpt_copy_576b + self.ir_v56_preeval_io
        if e_idx <= 8:
            # 5=3+2, 7=5+2, 13=11+2, 17=13+4, 19=17+2, 23=19+4 -> single half-preeval mul!
            return half_mul + kcm + self.ir_v56_ckpt_io + self.ir_v56_preeval_io
        # 29 = 23 + 4 + 2 -> 2 half-preeval muls!
        return 2 * half_mul + kcm + self.ir_v56_ckpt_io + 2 * self.ir_v56_preeval_io


PROF_LS64 = CyclicCorrH4Profile()

# Pure ARMv8.0-A (no-LS64) Audited V56 Profile (+3 Ir per audited ls64 op on EVERY kernel;
# DFT_15 dispatches to audited 0-ls64 1-lane Good-Thomas dft15_gt_v56_asm [235/199 Ir per 15e]!)
PROF_V80_SOA4 = CyclicCorrH4Profile(
    is_v80=True,
    hop_num=21, hop_den=10,
    ir_r2_top_gs_per16es=76, ir_pw_per8=73, ir_twist_per8=91, ir_fold_per8=65, ir_prune_per8=12,
    ir_shrink_per8=27, ir_transp8x8_per64=116, ir_part_comb_resp640=116,
    ir_fp6_interp=1186, ir_cmq14_l2c=504, ir_crt14_l3a=738, ir_kummer_mul_const=302,
    ir_tbld_cmq14=115, ir_tbld_modp6=46,
    ir_v53_r2_ct_shrink=76, ir_v53_r2_ct_untw=36,
    ir_v53_red384_12x=2524, ir_part_comb_resp1024=175,
    ir_v55_cyclo_sqr_body=5791,          # 0 ls64!
    ir_v56_ckpt_copy_576b=89,            # 35 + 3*18 ls64!
    ir_v56_ckpt_io=178,                  # 2 * 89 Ir v8.0-A!
    ir_v56_preeval_io=240,               # 102 + 3*46 ls64!
    ir_v56_ch_base=19,                   # 0 ls64!
    ir_v56_ch_walk=8,                    # 0 ls64!
    ir_v56_ch_zero_per64B=6,             # 2.5 + 3*1.0 = 5.5 <= 6 Ir/64B!
    ir_v56_ch_tag167_verify=18,          # 0 ls64!
    ir_v56_crt_p191_fused=1038,          # 945 + 3*31 ls64!
    ir_v56_tbld_p191=22,                 # 0 ls64!
    ir_v55b_shoup_scale_per8=35,         # 29 + 3*2 ls64!
    ir_v56_5x_r16_ct_blk=1959,           # 1623 + 3*112 ls64!
    ir_v56_8x_r16_ct_blk=1895,           # 1559 + 3*112 ls64!
    ir_v56_20x_r16_ct_blk=1827,          # 1491 + 3*112 ls64!
    ir_v56_5x_r16_gs_blk=1950,           # 1614 + 3*112 ls64!
    ir_v56_8x_r16_gs_blk=1934,           # 1598 + 3*112 ls64!
    ir_v56_20x_r16_gs_blk=1886,          # 1550 + 3*112 ls64!
    ir_v56_5x_r16_ct_tw_loc=216,         # 204 + 3*4 ls64!
    ir_v56_5x_r16_gs_tw_loc=216,         # 204 + 3*4 ls64!
    ir_v56_8x_r16_ct_tw_loc=216,         # 204 + 3*4 ls64 (<=2.55q exit before pw_mul_nobar)!
    ir_v56_8x_r16_gs_tw_loc=214,         # 202 + 3*4 ls64!
    ir_v56_20x_r16_ct_tw_loc=208,        # 196 + 3*4 ls64 (<=4.50q exit before pw_mul_nobar)!
    ir_v56_20x_r16_gs_tw_loc=202,        # 190 + 3*4 ls64 (safe DC-lane exit Barrett)!
    ir_v56_r4_ct_tw_5x=319,              # 277 + 3*14 ls64!
    ir_v56_r4_ct_tw_8x=255,              # 213 + 3*14 ls64!
    ir_v56_r4_gs_tw=254,                 # 212 + 3*14 ls64!
    ir_v56_r4_gs_untw_5x=223,            # 181 + 3*14 ls64!
    ir_v56_r4_gs_untw_8x=159,            # 117 + 3*14 ls64!
    ir_v56_dft15_5x_num=241,             # 0-ls64 s12-2q + m0-2q centered Good-Thomas DFT_15!
    ir_v56_dft15_20x_num=205,            # 0-ls64 m0-Barretted Good-Thomas DFT_15 (20x)!
    ir_v56_dft15_den=15,
    ir_v56_dft15_pro=20,
    ir_v56_pw_nobar_per8=57,             # 48 + 3*3 ls64!
    ir_v56_fold_nobar_per8=65,           # 56 + 3*3 ls64 (Barretted _ntt61_fold_mod_root_soa8_ls64_asm)!
    ir_v56_transp8x8_stp_per64=108,      # 84 + 3*8 ls64!
)

# Zero-Extra-RAM Fallback (0 B extra private tables; keeps V56-P15X46 + N1-16X14 + LAZY-STEP + CHAIN-HASH!)
PROF_OPTION_B_ZERO_EXTRA_RAM = CyclicCorrH4Profile(
    use_v52_fp12_toom3=True, use_v52_comb_k18=True, use_v52_cmq14_l2c=False, use_v52_crt14_l3a=False,
    use_v52_kummer13=False, use_v52_priv_tables=False,
    use_v53_fused_tw=False, use_v53_lazy12_glue=True, use_v53_red384=False,
    use_v54_toom3_comb=True, use_v56_crt_p191_fused=False,
)


def _tier_ntt_1d_ir(
    n_elems: int,
    stages: int,
    prof: CyclicCorrH4Profile,
    tier: str,
    gs: bool,
    fused_twist: bool,
) -> Tuple[int, int, int]:
    """Exact integer 1D NTT body + prologue + call counts for stages in {12, 14, 16, 17, 18}."""
    n_tr = ceil_div(n_elems, 1 << stages)
    if tier == "5x":
        r16_b = prof.ir_v56_5x_r16_gs_blk if gs else prof.ir_v56_5x_r16_ct_blk
        r16_l = prof.ir_v56_5x_r16_gs_tw_loc if gs else prof.ir_v56_5x_r16_ct_tw_loc
        r4_ct = prof.ir_v56_r4_ct_tw_5x
        r4_u = prof.ir_v56_r4_gs_untw_5x
    elif tier == "8x":
        r16_b = prof.ir_v56_8x_r16_gs_blk if gs else prof.ir_v56_8x_r16_ct_blk
        r16_l = prof.ir_v56_8x_r16_gs_tw_loc if gs else prof.ir_v56_8x_r16_ct_tw_loc
        r4_ct = prof.ir_v56_r4_ct_tw_8x
        r4_u = prof.ir_v56_r4_gs_untw_5x  # Barretted exit (<=1.05q) before IDFT_15 on 8x!
    else:  # 20x
        r16_b = prof.ir_v56_20x_r16_gs_blk if gs else prof.ir_v56_20x_r16_ct_blk
        r16_l = prof.ir_v56_20x_r16_gs_tw_loc if gs else prof.ir_v56_20x_r16_ct_tw_loc
        r4_ct = prof.ir_v56_r4_ct_tw_8x
        r4_u = prof.ir_v56_r4_gs_untw_5x  # Barretted exit (<=1.05q) before IDFT_15 on 20x (fixes F-02 V02)!
    r4_gs_tw = prof.ir_v56_r4_gs_tw

    body, pro, calls = 0, 0, 0
    if stages == 12:
        if tier == "20x" and not gs:
            # Alternating [20x, 8x] + tw_loc keeps 20x peak <=14.9q << 20.416q across arbitrary stage chains!
            body += ceil_div(n_elems * r16_b, 128) + ceil_div(n_elems * prof.ir_v56_8x_r16_ct_blk, 128)
        else:
            body += 2 * ceil_div(n_elems * r16_b, 128)
        pro += n_tr * (2 * prof.ir_v56_r16_pro + (1 + 16) * prof.ir_v56_r16_grp)
        calls += 2 * n_tr
        body += ceil_div(n_elems * r16_l, 16)
        pro += n_tr * prof.ir_v56_r16_tw_loc_pro
    elif stages == 14:
        r4_top = (r4_gs_tw if fused_twist else r4_u) if gs else r4_ct
        r4_pro = prof.ir_v56_r4_tw_pro if (not gs or fused_twist) else prof.ir_v56_r4_untw_pro
        body += ceil_div(n_elems * r4_top, 32)
        pro += n_tr * r4_pro
        if tier == "20x" and not gs:
            body += ceil_div(n_elems * r16_b, 128) + ceil_div(n_elems * prof.ir_v56_8x_r16_ct_blk, 128)
        else:
            body += 2 * ceil_div(n_elems * r16_b, 128)
        pro += n_tr * (2 * prof.ir_v56_r16_pro + (4 + 64) * prof.ir_v56_r16_grp)
        calls += 2 * n_tr
        body += ceil_div(n_elems * r16_l, 16)
        pro += n_tr * prof.ir_v56_r16_tw_loc_pro
    elif stages == 16:
        if tier == "20x" and not gs:
            # Deterministic 20x CT anti-drift schedule: [20x, 20x, 8x] resets 14.8q -> 1.0q before tw_loc!
            body += 2 * ceil_div(n_elems * r16_b, 128) + ceil_div(n_elems * prof.ir_v56_8x_r16_ct_blk, 128)
        else:
            body += 3 * ceil_div(n_elems * r16_b, 128)
        pro += n_tr * (3 * prof.ir_v56_r16_pro + (1 + 16 + 256) * prof.ir_v56_r16_grp)
        calls += 3 * n_tr
        body += ceil_div(n_elems * r16_l, 16)
        pro += n_tr * prof.ir_v56_r16_tw_loc_pro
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
        if tier == "20x" and not gs:
            body += 2 * ceil_div(n_elems * r16_b, 128) + ceil_div(n_elems * prof.ir_v56_8x_r16_ct_blk, 128)
        else:
            body += 3 * ceil_div(n_elems * r16_b, 128)
        pro += n_tr * (3 * prof.ir_v56_r16_pro + (2 + 32 + 512) * prof.ir_v56_r16_grp)
        calls += 3 * n_tr
        body += ceil_div(n_elems * r16_l, 16)
        pro += n_tr * prof.ir_v56_r16_tw_loc_pro
    elif stages == 18:
        assert gs and not fused_twist
        body += ceil_div(n_elems * r4_u, 32)
        pro += n_tr * prof.ir_v56_r4_untw_pro
        body += 3 * ceil_div(n_elems * r16_b, 128)
        pro += n_tr * (3 * prof.ir_v56_r16_pro + (4 + 64 + 1024) * prof.ir_v56_r16_grp)
        calls += 3 * n_tr
        body += ceil_div(n_elems * r16_l, 16)
        pro += n_tr * prof.ir_v56_r16_tw_loc_pro
    else:
        raise ValueError(f"Unsupported V56 1D stages={{stages}}")
    return body, pro, calls


def _single_prime_fwd_ntt_ir(prof: CyclicCorrH4Profile, tier: str, is_side_b: bool) -> Tuple[int, int, int, int]:
    d = HEADLINE_D
    N = HEADLINE_K * HEADLINE_N1 * HEADLINE_P_LEN
    P_proc = 1 << prof.hypercube_dim
    ftw = prof.use_v53_fused_tw
    ir_dft12_1 = ceil_div(d * prof.ir_dft12_per12, 12)
    ir_transp_1 = 3 * prof.hop_ir_words(d)
    # Side B runs audited _ntt61_shoup_scale_soa8_ls64_asm (29 Ir/8) scaling DC bin (0,0) & ALL bins identically!
    if is_side_b:
        ir_pre_1 = ceil_div(d * prof.ir_v55b_shoup_scale_per8, 8)
        pro_pre_1 = P_proc * prof.ir_v55b_shoup_scale_pro
    else:
        ir_pre_1 = ceil_div(d * prof.ir_shrink_per8, 8)
        pro_pre_1 = 0
    ir_prune_1 = ceil_div((N // 2) * prof.ir_prune_per8, 8)
    ir_in_bpc_1 = 2 * prof.hop_ir_words(N)
    tr_d = ceil_div(d * prof.ir_v56_transp8x8_stp_per64, 64)
    tr_n = ceil_div(N * prof.ir_v56_transp8x8_stp_per64, 64)
    pro_tr = 2 * P_proc * prof.ir_v56_transp8x8_stp_pro * 2
    tw_d = 0 if ftw else ceil_div(d * prof.ir_twist_per8, 8)
    tw_n = 0 if ftw else ceil_div(N * prof.ir_twist_per8, 8)
    tw_nh = 0 if ftw else ceil_div((N // 2) * prof.ir_twist_per8, 8)
    d15_num = prof.ir_v56_dft15_20x_num if tier == "20x" else prof.ir_v56_dft15_5x_num
    ir_dft15_1 = ceil_div(N * d15_num, prof.ir_v56_dft15_den)
    pro_dft15_1 = P_proc * prof.ir_v56_dft15_pro

    b_o1, p_o1, c_o1 = _tier_ntt_1d_ir(d, HEADLINE_N1_SA, prof, tier, gs=False, fused_twist=ftw)
    b_o2, p_o2, c_o2 = _tier_ntt_1d_ir(d, HEADLINE_N1_SB, prof, tier, gs=False, fused_twist=ftw)
    b_p1e, p_p1e, c_p1e = _tier_ntt_1d_ir(N // 2, HEADLINE_P_S1 - 1, prof, tier, gs=False, fused_twist=False)
    b_p1o, p_p1o, c_p1o = _tier_ntt_1d_ir(N // 2, HEADLINE_P_S1 - 1, prof, tier, gs=False, fused_twist=ftw)
    b_p2a, p_p2a, c_p2a = _tier_ntt_1d_ir(N, HEADLINE_P_S2, prof, tier, gs=False, fused_twist=ftw)
    b_p2b, p_p2b, c_p2b = _tier_ntt_1d_ir(N, HEADLINE_P_S3, prof, tier, gs=False, fused_twist=ftw)
    ir_ntt_1 = (
        ir_dft12_1 + 2 * tw_d + 2 * tr_d + b_o1 + b_o2
        + ir_pre_1 + ir_prune_1 + tw_nh + b_p1e + b_p1o
        + 2 * tw_n + 2 * tr_n + b_p2a + b_p2b + ir_dft15_1
    )
    pro_ir_1 = p_o1 + p_o2 + pro_pre_1 + p_p1e + p_p1o + p_p2a + p_p2b + pro_tr + pro_dft15_1
    calls_1 = c_o1 + c_o2 + c_p1e + c_p1o + c_p2a + c_p2b
    return ir_ntt_1, pro_ir_1, calls_1, ir_transp_1 + ir_in_bpc_1


def _single_prime_inv_ntt_ir(prof: CyclicCorrH4Profile, tier: str) -> Tuple[int, int, int, int]:
    d = HEADLINE_D
    N = HEADLINE_K * HEADLINE_N1 * HEADLINE_P_LEN
    P_proc = 1 << prof.hypercube_dim
    ftw = prof.use_v53_fused_tw
    ir_pw_1 = ceil_div(N * prof.ir_v56_pw_nobar_per8, 8)
    ir_in_bpc_1 = 2 * prof.hop_ir_words(N)
    ir_fold_1 = ceil_div(d * prof.ir_v56_fold_nobar_per8, 8)
    ir_transp_1 = 3 * prof.hop_ir_words(d)
    ir_idft12_1 = ceil_div(d * prof.ir_dft12_per12, 12)
    tr_d = ceil_div(d * prof.ir_v56_transp8x8_stp_per64, 64)
    tr_n = ceil_div(N * prof.ir_v56_transp8x8_stp_per64, 64)
    pro_misc = P_proc * (prof.ir_v56_pw_nobar_pro + prof.ir_v56_fold_nobar_pro + 4 * prof.ir_v56_transp8x8_stp_pro + prof.ir_v56_dft15_pro)
    tw_d = 0 if ftw else ceil_div(d * prof.ir_twist_per8, 8)
    tw_n = 0 if ftw else ceil_div(N * prof.ir_twist_per8, 8)
    d15_num = prof.ir_v56_dft15_20x_num if tier == "20x" else prof.ir_v56_dft15_5x_num
    ir_dft15_1 = ceil_div(N * d15_num, prof.ir_v56_dft15_den)

    b_p1a, p_p1a, c_p1a = _tier_ntt_1d_ir(N, HEADLINE_P_S2, prof, tier, gs=True, fused_twist=ftw)
    b_p1b, p_p1b, c_p1b = _tier_ntt_1d_ir(N, HEADLINE_P_S3, prof, tier, gs=True, fused_twist=ftw)
    b_p2, p_p2, c_p2 = _tier_ntt_1d_ir(N, HEADLINE_P_S1, prof, tier, gs=True, fused_twist=False)
    b_o1, p_o1, c_o1 = _tier_ntt_1d_ir(d, HEADLINE_N1_SA, prof, tier, gs=True, fused_twist=ftw)
    b_o2, p_o2, c_o2 = _tier_ntt_1d_ir(d, HEADLINE_N1_SB, prof, tier, gs=True, fused_twist=ftw)
    ir_ntt_1 = (
        ir_pw_1 + 2 * tr_n + b_p1a + 2 * tw_n + b_p1b + ir_dft15_1 + b_p2
        + ir_fold_1 + 2 * tr_d + b_o1 + 2 * tw_d + b_o2 + ir_idft12_1
    )
    pro_ir_1 = p_p1a + p_p1b + p_p2 + p_o1 + p_o2 + pro_misc
    calls_1 = c_p1a + c_p1b + c_p2 + c_o1 + c_o2
    return ir_ntt_1, pro_ir_1, calls_1, ir_in_bpc_1 + ir_transp_1


def single_vertex_fwd_ir(prof: CyclicCorrH4Profile, is_side_b: bool = False) -> Dict[str, int]:
    """Forward vertex Ir (exact 10x 5x + 2x 8.6x + 2x 20.4x primes; Side B bills DC-exact Shoup scaler!)."""
    ir_leaf = HEADLINE_N * prof.comb_leaf_ir()
    ntt_tot, pro_tot, calls_tot, route_tot = 0, 0, 0, 0
    for tier, cnt in (("5x", V56_N_5X), ("8x", V56_N_8X), ("20x", V56_N_20X)):
        n1, p1, c1, r1 = _single_prime_fwd_ntt_ir(prof, tier, is_side_b=is_side_b)
        ntt_tot += cnt * n1
        pro_tot += cnt * p1
        calls_tot += cnt * c1
        route_tot += cnt * r1
    return {
        "leaf": ir_leaf,
        "ntt": ntt_tot,
        "pro": pro_tot,
        "fast_calls_total": calls_tot,
        "route": route_tot,
        "total": ir_leaf + ntt_tot + pro_tot + route_tot,
    }


def single_tile_inv_ir(prof: CyclicCorrH4Profile) -> Dict:
    """Inverse tile Ir (exact 10x 5x + 2x 8.6x + 2x 20.4x + fused CRT14+P191-Horner + V56-CHAIN-HASH!)."""
    d = HEADLINE_D
    P_proc = 1 << prof.hypercube_dim
    ntt_tot, pro_tot, calls_tot, route_tot = 0, 0, 0, 0
    for tier, cnt in (("5x", V56_N_5X), ("8x", V56_N_8X), ("20x", V56_N_20X)):
        n1, p1, c1, r1 = _single_prime_inv_ntt_ir(prof, tier)
        ntt_tot += cnt * n1
        pro_tot += cnt * p1
        calls_tot += cnt * c1
        route_tot += cnt * r1
    if prof.use_v56_crt_p191_fused:
        ir_crt_hash = d * prof.ir_v56_crt_p191_fused
    else:
        ir_crt_hash = d * ((prof.ir_crt14_l3a if prof.use_v52_crt14_l3a else prof.ir_crt14) + prof.ir_hash_p167)
    ir_shard_route = d * (4 * prof.ir_part32 + 4 * prof.hop_ir_words(4))
    if prof.use_v56_chain_hash:
        ir_sort_base = d * prof.ir_v56_ch_base
        # Exact unconditional 2-wise expected chain walk length + explicit full-167b verify on 22b quick-tag hit!
        p_bkt = Fraction(ceil_div(P191_PRIME, P_proc * CHAIN_HASH_B), P191_PRIME)
        p_qtag = Fraction(ceil_div(P191_PRIME, P_proc * CHAIN_HASH_B * (1 << CHAIN_HASH_QTAG_BITS)), P191_PRIME)
        scan_per_prior_frac = Fraction(d * d) * (prof.ir_v56_ch_walk * p_bkt + prof.ir_v56_ch_tag167_verify * p_qtag)
    else:
        ir_sort_base = d * (3 * prof.ir_radix32_pass + prof.ir_merge_scan)
        scan_per_prior_frac = Fraction(2 * d * prof.ir_merge_scan_ro)
    return {
        "ntt": ntt_tot,
        "pro": pro_tot,
        "fast_calls_total": calls_tot,
        "route_ntt": route_tot,
        "crt_hash": ir_crt_hash,
        "shard_route": ir_shard_route,
        "sort_base": ir_sort_base,
        "scan_per_prior_frac": scan_per_prior_frac,
        "total_base": ntt_tot + pro_tot + route_tot + ir_crt_hash + ir_shard_route + ir_sort_base,
    }


def cold_preproc_and_bsgs_ir(prof: CyclicCorrH4Profile) -> Dict[str, int]:
    """100% charged cold preprocessing: comb build + 5-pt Toom-3 pre-eval + all private-RAM tables
    (L2c, L3a, L5, RED384, V56 fused twiddles, 1.50 TiB P191 @ 22 Ir/row) + B=2^39 chain-hash
    head-table zeroing (3 Ir/64B LS64, 6 Ir/64B v8.0-A) + barriers + Stage-2 BSGS."""
    P_proc = 1 << prof.hypercube_dim
    top_entries = ceil_div(BLS_R, 1 << 193)
    comb_entries_1base = 3 * (1 << 63) + top_entries
    comb_entries_2base = 2 * comb_entries_1base
    h_comb = prof.ir_hash_p64_k18 if prof.use_v52_comb_k18 else prof.ir_hash_p64_k20
    resp_words = prof.active_comb_bytes() // 8
    comb_scatter_per_ent = 4 * h_comb + 4 * prof.active_part_comb_resp() + 4 * prof.hop_ir_words(resp_words) + 64
    comb_preeval_per_ent = (2 * prof.ir_fp6_eval) if prof.use_v54_toom3_comb else 0
    ir_comb_preeval = comb_entries_2base * comb_preeval_per_ent
    ir_comb_build = (
        (comb_entries_2base + 2 * 4 * 256 * P_proc) * prof.fp12_lazy_mul_ir()
        + ir_comb_preeval
        + comb_entries_2base * comb_scatter_per_ent
    )
    ir_twid_build = P_proc * prof.t_crt * 3 * (1 << 18) * 40
    ir_barriers = prof.n_global_barriers * prof.hamming_s * prof.ir_hop_barrier * P_proc
    mul_pair_bsgs = 2 * prof.fp12_comb_pair_mul_ir() + prof.fp12_lazy_mul_ir() if prof.use_v54_toom3_comb else 3 * prof.fp12_lazy_mul_ir()
    bsgs_step_ir = 2 * (4 * prof.comb_lookup_net_ir() + mul_pair_bsgs) + prof.fp12_lazy_mul_ir() + 23 * prof.ir_mul_mont
    ir_bsgs_wc = HEADLINE_VERIFY_CAP * 2 * (1 << HEADLINE_BSGS_MBABY_LOG2) * bsgs_step_ir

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
    ir_fused_tw_build = (P_proc * V56_FUSED_TW_PAIRS_NODE * prof.ir_v53_tw_gen_pair) if prof.use_v53_fused_tw else 0
    ir_p191_tbl_build = (P_proc * V56_P191_TBL_ROWS_NODE * prof.ir_v56_tbld_p191) if prof.use_v56_crt_p191_fused else 0
    ir_priv_tbl_build = ir_v52_priv_build + ir_red384_build + ir_fused_tw_build + ir_p191_tbl_build
    ir_ch_zero_build = (P_proc * (CHAIN_HASH_B // 8) * prof.ir_v56_ch_zero_per64B) if prof.use_v56_chain_hash else 0
    return {
        "comb_build": ir_comb_build,
        "comb_preeval": ir_comb_preeval,
        "twid_build": ir_twid_build,
        "v52_priv_build": ir_v52_priv_build,
        "red384_build": ir_red384_build,
        "fused_tw_build": ir_fused_tw_build,
        "p191_tbl_build": ir_p191_tbl_build,
        "priv_tbl_build": ir_priv_tbl_build,
        "ch_zero_build": ir_ch_zero_build,
        "barriers": ir_barriers,
        "bsgs_wc": ir_bsgs_wc,
        "comb_entries_2base": comb_entries_2base,
        "total": ir_comb_build + ir_twid_build + ir_priv_tbl_build + ir_ch_zero_build + ir_barriers + ir_bsgs_wc,
    }


def compute_exact_ram_schedule(
    prof: CyclicCorrH4Profile,
    edges: Tuple[Tuple[int, int], ...] = V56_SCHEDULE_EDGES,
    chain_members_u: Dict[int, List[int]] | None = None,
    chain_members_v: Dict[int, List[int]] | None = None,
) -> Dict:
    """Exact tile-by-tile 4-phase per-node and global physical RAM schedule (strictly < 2^48 B/node!),
    billing 100% of private tables (incl. 1.50 TiB P191), B = 2^39 chain-hash head table (4.0 TiB),
    flat linked record pool (M_max * cap_nb * 16 B), AND lazy-step frontier checkpoints!"""
    P_proc = 1 << prof.hypercube_dim
    sched = analyze_bipartite_schedule(edges)
    top_entries = ceil_div(BLS_R, 1 << 193)
    comb_entries_2base = 2 * (3 * (1 << 63) + top_entries)
    comb_b = prof.active_comb_bytes()
    cap_comb_tbl_node = ceil_div(COMB_TBL_NODE_PCT * ceil_div(comb_entries_2base, P_proc), 100)
    comb_bytes_node = cap_comb_tbl_node * comb_b + (1 << 20) * 16
    twid_bytes_node = prof.t_crt * 3 * (1 << 18) * 16
    edge_ring_node = prof.hamming_s * prof.hamming_R * 2 * prof.edge_ring_bytes

    v52_priv_tbl_bytes_node = 0
    if prof.use_v52_priv_tables:
        v52_priv_tbl_bytes_node = L2C_BYTES_NODE + L3A_BYTES_NODE + (L5_BYTES_NODE if prof.use_v52_kummer13 else 0)
    elif prof.use_v52_kummer13:
        v52_priv_tbl_bytes_node = L5_BYTES_NODE
    v53_red384_bytes_node = RED384_BYTES_NODE if prof.use_v53_red384 else 0
    v56_fused_tw_bytes_node = V56_FUSED_TW_BYTES_NODE if prof.use_v53_fused_tw else 0
    v56_p191_bytes_node = V56_P191_TBL_BYTES_NODE if prof.use_v56_crt_p191_fused else 0
    v56_all_priv_bytes_node = v52_priv_tbl_bytes_node + v53_red384_bytes_node + v56_fused_tw_bytes_node + v56_p191_bytes_node
    ch_head_bytes_node = V56_CHAIN_HASH_HEAD_BYTES_NODE if prof.use_v56_chain_hash else 0
    static_node = comb_bytes_node + twid_bytes_node + edge_ring_node + v56_all_priv_bytes_node + ch_head_bytes_node

    N = HEADLINE_K * HEADLINE_N1 * HEADLINE_P_LEN
    vtx_freq_node = (prof.t_crt * N // P_proc) * 8
    raw_vtx_node = ceil_div(prof.t_crt * HEADLINE_D, P_proc) * 8
    one_prime_inner_node = (N // P_proc) * 8
    leaves_per_node = ceil_div(HEADLINE_N, P_proc)
    b_loc_sweep = ceil_div(leaves_per_node, COMB_BATCHES_PER_VERT)
    comb_caps: List[int] = [b_loc_sweep]
    for _st in range(prof.hamming_s):
        comb_caps.append(ceil_div(comb_caps[-1] * COMB_STAGE_GROWTH_PCT, 100))
    cap_comb_edge = (comb_caps[prof.hamming_s - 1] * 3) // prof.hamming_R + (1 << 16)
    comb_batch_buf = (
        2 * comb_caps[prof.hamming_s] * comb_b
        + sum(comb_caps[1:]) * 16
        + 2 * comb_caps[prof.hamming_s] * 16
    )
    comb_edge_stage = 2 * cap_comb_edge * comb_b
    leaf_buf_node = leaves_per_node * 64 + raw_vtx_node + one_prime_inner_node + comb_batch_buf + comb_edge_stage

    m_pad_tile = ceil_div(HEADLINE_D, P_proc)
    cap_nb_tile = ceil_div(prof.cap_node_pct * m_pad_tile, 100)
    tile_shard_node = cap_nb_tile * prof.rec_bytes
    ch_pool_per_tile = (cap_nb_tile * V56_CHAIN_HASH_NODE_BYTES) if prof.use_v56_chain_hash else 0
    inv_scratch_node = 2 * one_prime_inner_node + raw_vtx_node + tile_shard_node
    cap_eb_tile = max(prof.cap_edge_floor, ceil_div(prof.cap_edge_pct * m_pad_tile, 100 * prof.hamming_R))
    edge_stage_node = 2 * cap_eb_tile * prof.rec_bytes
    route_scratch_node = tile_shard_node + edge_stage_node

    ckpt_a_b = leaves_per_node * V56_CKPT_A_BYTES_ORBIT
    ckpt_b_b = leaves_per_node * V56_CKPT_B_BYTES_ORBIT

    first_u: Dict[int, int] = {}
    first_v: Dict[int, int] = {}
    for m, (u, v) in enumerate(edges):
        if u not in first_u:
            first_u[u] = m
        if v not in first_v:
            first_v[v] = m

    peak_phase2_fwd = 0
    peak_phase3_inv = 0
    peak_phase4_route = 0
    peak_m_idx = 0
    peak_ckpt_bytes = 0
    for m in range(len(edges)):
        extra_chain_b = 0
        if prof.use_v56_lazy_step_chain:
            if chain_members_u is not None:
                for mems in chain_members_u.values():
                    if len(mems) > 1 and min(first_u[u] for u in mems) <= m < max(first_u[u] for u in mems):
                        extra_chain_b += ckpt_a_b
            if chain_members_v is not None:
                for mems in chain_members_v.values():
                    if len(mems) > 1 and min(first_v[v] for v in mems) <= m < max(first_v[v] for v in mems):
                        extra_chain_b += ckpt_b_b
        else:
            pend = 0
            if chain_members_u is not None:
                for mems in chain_members_u.values():
                    if min(first_u[u] for u in mems) <= m:
                        pend += sum(1 for u in mems if first_u[u] > m)
            if chain_members_v is not None:
                for mems in chain_members_v.values():
                    if min(first_v[v] for v in mems) <= m:
                        pend += sum(1 for v in mems if first_v[v] > m)
            extra_chain_b = pend * raw_vtx_node
        peak_ckpt_bytes = max(peak_ckpt_bytes, extra_chain_b)
        stored_shards = (m + 1) * (tile_shard_node + ch_pool_per_tile)
        p2 = static_node + stored_shards + sched["live_during"][m] * vtx_freq_node + extra_chain_b + leaf_buf_node
        p3 = static_node + stored_shards + sched["live_during"][m] * vtx_freq_node + extra_chain_b + inv_scratch_node
        p4 = static_node + stored_shards + sched["live_after"][m] * vtx_freq_node + extra_chain_b + route_scratch_node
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
        "v56_fused_tw_bytes_node": v56_fused_tw_bytes_node,
        "v56_p191_bytes_node": v56_p191_bytes_node,
        "v56_all_priv_bytes_node": v56_all_priv_bytes_node,
        "v56_ch_head_bytes_node": ch_head_bytes_node,
        "v56_ch_pool_total_bytes_node": len(edges) * ch_pool_per_tile,
        "peak_ckpt_bytes_node": peak_ckpt_bytes,
        "vtx_freq_node_bytes": vtx_freq_node,
        "raw_vtx_node_bytes": raw_vtx_node,
        "tile_shard_node_bytes": tile_shard_node,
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
    use_uncond_surv_for_ew: bool = False,
    blocks: Tuple[Tuple[Tuple[int, int], ...], ...] = V56_BLOCK_DEFS,
    part_u_g1: Tuple[int, ...] | None = V56_PART_U_G1,
    part_v_g1: Tuple[int, ...] | None = V56_PART_V_G1,
    use_full_deff: bool = False,
    assert_floor: bool = True,
) -> Dict:
    crt = verify_crt14_primes()
    div_info = verify_r_minus_1_and_headline()
    prob = certify_v56_uncond_fixu_probability(
        blocks=blocks,
        part_u_g1=part_u_g1,
        part_v_g1=part_v_g1,
        use_m4_bp=False,
        use_fused_p191_horner=prof.use_v56_crt_p191_fused,
        use_uncond_surv_for_ew=use_uncond_surv_for_ew,
        use_full_deff=use_full_deff,
        eta_num=eta_num,
        eta_den=eta_den,
        assert_floor=assert_floor,
    )
    all_edges, _ = _build_disjoint_block_schedule(blocks)
    M_max = len(all_edges)
    fwd_a = single_vertex_fwd_ir(prof, is_side_b=False)
    fwd_b = single_vertex_fwd_ir(prof, is_side_b=True)
    inv = single_tile_inv_ir(prof)
    aux_ir = cold_preproc_and_bsgs_ir(prof)
    cm_u = prob["chain_members_u"]
    cm_v = prob["chain_members_v"]
    ram = compute_exact_ram_schedule(prof, all_edges, chain_members_u=cm_u, chain_members_v=cm_v)

    surv_fracs = prob["surv_fracs"]
    step_f_a = prob["sched"]["step_f_a"]
    step_f_b = prob["sched"]["step_f_b"]
    p_gate_frac = prob["p_gate_frac"]

    first_u: Dict[int, int] = {}
    first_v: Dict[int, int] = {}
    for m, (u, v) in enumerate(all_edges):
        if u not in first_u:
            first_u[u] = m
        if v not in first_v:
            first_v[v] = m

    # Exact V56-LAZY-STEP-CHAIN leaf work (every step weighted by surv_fracs[first_use], 100% ckpt I/O billed!)
    exp_run_leaf = Fraction(0)
    wc_run_leaf = 0
    if prof.use_v56_lazy_step_chain and (part_u_g1 is not None or part_v_g1 is not None):
        for mems in cm_u.values():
            for c_idx, u in enumerate(sorted(mems, key=lambda x: first_u[x])):
                c_ir = HEADLINE_N * prof.lazy_step_a_ir(c_idx)
                exp_run_leaf += surv_fracs[first_u[u]] * c_ir
                wc_run_leaf += c_ir
        for mems in cm_v.values():
            for e_idx, v in enumerate(sorted(mems, key=lambda x: first_v[x])):
                c_ir = HEADLINE_N * prof.lazy_step_b_ir(e_idx)
                exp_run_leaf += surv_fracs[first_v[v]] * c_ir
                wc_run_leaf += c_ir
    else:
        for mems in cm_u.values():
            for u in mems:
                c_ir = HEADLINE_N * prof.comb_leaf_ir()
                exp_run_leaf += surv_fracs[first_u[u]] * c_ir
                wc_run_leaf += c_ir
        for mems in cm_v.values():
            for v in mems:
                c_ir = HEADLINE_N * prof.comb_leaf_ir()
                exp_run_leaf += surv_fracs[first_v[v]] * c_ir
                wc_run_leaf += c_ir

    eF_a_frac = sum(Fraction(step_f_a[m]) * surv_fracs[m] for m in range(M_max))
    eF_b_frac = sum(Fraction(step_f_b[m]) * surv_fracs[m] for m in range(M_max))
    eF_frac = eF_a_frac + eF_b_frac
    eM_frac = sum(surv_fracs)
    ePrior_frac = sum(Fraction(m) * surv_fracs[m] for m in range(M_max))

    exp_run_fwd_ntt = eF_a_frac * fwd_a["ntt"] + eF_b_frac * fwd_b["ntt"]
    exp_run_fwd_pro = eF_a_frac * fwd_a["pro"] + eF_b_frac * fwd_b["pro"]
    exp_run_fwd_route = eF_a_frac * fwd_a["route"] + eF_b_frac * fwd_b["route"]
    exp_run_inv_ntt = eM_frac * inv["ntt"]
    exp_run_inv_pro = eM_frac * inv["pro"]
    exp_run_inv_route_ntt = eM_frac * inv["route_ntt"]
    exp_run_crt_hash = eM_frac * inv["crt_hash"]
    exp_run_shard_route = eM_frac * inv["shard_route"]
    # Exact cross-tile + intra-tile (d*(d-1)/2 <= 0.5*d^2 per tile!) chain walks (fixes F-01!)
    intra_tile_walk = (Fraction(1, 2) * eM_frac * inv["scan_per_prior_frac"]) if prof.use_v56_chain_hash else Fraction(0)
    exp_run_dedup_hash = eM_frac * inv["sort_base"] + ePrior_frac * inv["scan_per_prior_frac"] + intra_tile_walk
    exp_run_preproc_bsgs = Fraction(aux_ir["total"])
    exp_run_setup = Fraction(prof.ir_setup_val_final)

    exp_run_total_frac = (
        exp_run_leaf + exp_run_fwd_ntt + exp_run_fwd_pro + exp_run_fwd_route
        + exp_run_inv_ntt + exp_run_inv_pro + exp_run_inv_route_ntt + exp_run_crt_hash
        + exp_run_shard_route + exp_run_dedup_hash + exp_run_preproc_bsgs + exp_run_setup
    )
    ew_run_total_ir = ceil_div(exp_run_total_frac.numerator, exp_run_total_frac.denominator)

    n_rows = prob["sched"]["n_rows"]
    n_cols = prob["sched"]["n_cols"]
    wc_pairs = M_max * (M_max - 1) // 2
    wc_intra = Fraction(M_max, 2) * inv["scan_per_prior_frac"] if prof.use_v56_chain_hash else Fraction(0)
    wc_run_frac = (
        Fraction(wc_run_leaf)
        + Fraction(n_rows * (fwd_a["ntt"] + fwd_a["pro"] + fwd_a["route"]))
        + Fraction(n_cols * (fwd_b["ntt"] + fwd_b["pro"] + fwd_b["route"]))
        + Fraction(M_max * inv["total_base"])
        + Fraction(wc_pairs) * inv["scan_per_prior_frac"]
        + wc_intra
        + Fraction(aux_ir["total"] + prof.ir_setup_val_final)
    )
    wc_run_ir = ceil_div(wc_run_frac.numerator, wc_run_frac.denominator)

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
        "fwd_leaf_v56_lazy_step_cyclo_oddprime_kummer_cmq14": _cceil(p_gate_frac * exp_run_leaf),
        "fwd_ntt_dft12_outer16x14_inner15x46_3tier_r16": _cceil(p_gate_frac * exp_run_fwd_ntt),
        "inv_ntt_pw_inner15x46_fold_outer16x14_3tier_r16": _cceil(p_gate_frac * exp_run_inv_ntt),
        "ntt_per_call_prologues_and_groups": _cceil(p_gate_frac * (exp_run_fwd_pro + exp_run_inv_pro)),
        "bpc_route_ntt_3hop_2hop": _cceil(p_gate_frac * (exp_run_fwd_route + exp_run_inv_route_ntt)),
        "explicit_crt14_p191_horner_fused": _cceil(p_gate_frac * exp_run_crt_hash),
        "shard_route_4stage_ubfx": _cceil(p_gate_frac * exp_run_shard_route),
        "chain_hash_o1_dedup_probe_insert": _cceil(p_gate_frac * exp_run_dedup_hash),
        "cold_preproc_comb_twid_p191_chzero_barriers_bsgs": _cceil(p_gate_frac * exp_run_preproc_bsgs) + prof.ir_setup_val_final + prof.ir_gate,
        "aux_power_stream_scan": ir_stream_scan,
    }
    eLeaf_equiv = float(exp_run_leaf) / (HEADLINE_N * prof.comb_leaf_ir())
    return {
        "crt": crt,
        "div_info": div_info,
        "prob": prob,
        "fwd_a": fwd_a,
        "fwd_b": fwd_b,
        "inv": inv,
        "aux_ir": aux_ir,
        "ram": ram,
        "eF_float": float(eF_frac),
        "eF_a_float": float(eF_a_frac),
        "eF_b_float": float(eF_b_frac),
        "eM_float": float(eM_frac),
        "eLeaf_equiv_float": eLeaf_equiv,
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


def evaluate_headline(
    prof: CyclicCorrH4Profile = PROF_LS64,
    n_aux: int = SCORING_N,
    include_sensitivity: bool = True,
    blocks: Tuple[Tuple[Tuple[int, int], ...], ...] = V56_BLOCK_DEFS,
    part_u_g1: Tuple[int, ...] | None = V56_PART_U_G1,
    part_v_g1: Tuple[int, ...] | None = V56_PART_V_G1,
    assert_floor: bool = True,
) -> Dict:
    res = _evaluate_core(
        prof, n_aux=n_aux, blocks=blocks, part_u_g1=part_u_g1, part_v_g1=part_v_g1, assert_floor=assert_floor,
    )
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

    preproc_run_ir = (
        res["aux_ir"]["comb_build"] + res["aux_ir"]["twid_build"]
        + res["aux_ir"]["priv_tbl_build"] + res["aux_ir"]["ch_zero_build"] + prof.ir_setup_val_final
    )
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
        for lbl, p_cfg, en, ed, u_uncond, blks, pu, pv in (
            ("primary_ls64_v56_eta095", PROF_LS64, 19, 20, False, V56_BLOCK_DEFS, V56_PART_U_G1, V56_PART_V_G1),
            ("v56_ultraconserv_ls64_eta090", PROF_LS64, 18, 20, False, V56_BLOCK_DEFS, V56_PART_U_G1, V56_PART_V_G1),
            ("v56_poisson_ls64_eta100", PROF_LS64, 20, 20, False, V56_BLOCK_DEFS, V56_PART_U_G1, V56_PART_V_G1),
            ("v56_no_chain_hash_radix_fallback", replace(PROF_LS64, use_v56_chain_hash=False), 19, 20, False, V56_BLOCK_DEFS, V56_PART_U_G1, V56_PART_V_G1),
            ("option_b_zero_extra_ram", PROF_OPTION_B_ZERO_EXTRA_RAM, 19, 20, False, V56_BLOCK_DEFS, V56_PART_U_G1, V56_PART_V_G1),
            ("no_ls64_armv80_v56_eta095", PROF_V80_SOA4, 19, 20, False, V56_BLOCK_DEFS, V56_PART_U_G1, V56_PART_V_G1),
            ("no_ls64_armv80_v56_eta090", PROF_V80_SOA4, 18, 20, False, V56_BLOCK_DEFS, V56_PART_U_G1, V56_PART_V_G1),
            ("zero_hsc_100pct_uncond_v56", PROF_LS64, 19, 20, True, V56_ZERO_HSC_BLOCK_DEFS, None, None),
            ("zero_hsc_100pct_uncond_v80", PROF_V80_SOA4, 19, 20, True, V56_ZERO_HSC_BLOCK_DEFS, None, None),
        ):
            is_same = (
                p_cfg == prof and en == HSC_ETA_NUM and ed == HSC_ETA_DEN and not u_uncond
                and blks == blocks and pu == part_u_g1 and pv == part_v_g1
            )
            sr = res if is_same else _evaluate_core(
                p_cfg, n_aux=n_aux, eta_num=en, eta_den=ed, use_uncond_surv_for_ew=u_uncond,
                blocks=blks, part_u_g1=pu, part_v_g1=pv, assert_floor=False,
            )
            sr_c6 = _ceil6_log2(sr["total_ir"], C_REF)
            sensitivity[lbl] = {
                "time_log2": sr_c6 / 1000000.0,
                "delta_vs_primary": round((sr_c6 - prim_ceil6) / 1000000.0, 6),
                "p_run_lb": sr["prob"]["p_run_lb_floor6"],
                "peak_node_tib": round(sr["ram"]["per_node_peak_bytes"] / float(1 << 40), 3),
                "total_ir_str": str(sr["total_ir"]),
            }

    per_node_peak_tib_ceil3 = ceil_div(ram["per_node_peak_bytes"] * 1000, 1 << 40) / 1000.0
    prob_json = {
        k: v for k, v in prob.items()
        if k not in ("surv_fracs", "surv_uncond", "sched", "p_run_lb_frac", "p_gate_frac", "p_succ_lb_frac", "chain_members_u", "chain_members_v")
    }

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
        "p_len": HEADLINE_P_LEN,
        "pad_ratio": res["div_info"]["pad_ratio"],
        "frob_kappa": res["div_info"]["frob_kappa"],
        "t_crt": prof.t_crt,
        "crt_n_5x_primes": res["crt"]["n_5x_primes"],
        "crt_n_8x_primes": res["crt"]["n_8x_primes"],
        "crt_n_20x_primes": res["crt"]["n_20x_primes"],
        "crt_capacity_bits": round(res["crt"]["capacity_bits"], 6),
        "crt_need_centered_bits": round(res["crt"]["need_centered_bits"], 6),
        "crt_centered_headroom_bits": round(res["crt"]["centered_headroom_bits"], 6),
        "crt_headroom_mult": round(res["crt"]["headroom_mult"], 6),
        "crt_headroom_8x_mult": round(res["crt"]["headroom_8x_mult"], 6),
        "crt_headroom_20x_mult": round(res["crt"]["headroom_20x_mult"], 6),
        "eligible_divisors_12": res["div_info"]["eligible_divisors_12"],
        "omega_d_hex": res["div_info"]["omega_d_hex"],
        "schedule_name": "V56-G1-OPT K_{12,10}(60) A:(10,2)/B:(9,1) + 10x DisjMatch-7 (Zero-BP4, P191, Lazy-Step, Chain-Hash B=2^39)",
        "m_max_tiles": prob["n_tiles"],
        "v_max_verts": prob["n_verts"],
        "peak_live_verts_during": prob["peak_live_during"],
        "peak_live_verts_after": prob["peak_live_after"],
        "eF_float": round(res["eF_float"], 6),
        "eM_float": round(res["eM_float"], 6),
        "eLeaf_equiv_float": round(res["eLeaf_equiv_float"], 6),
        "fp12_cyclo_sqr_ir": prof.fp12_cyclo_sqr_ir(),
        "fp12_lazy_mul_ir": prof.fp12_lazy_mul_ir(),
        "fp12_comb_pair_mul_ir": prof.fp12_comb_pair_mul_ir(),
        "kummer14_ir": prof.kummer14_ir(),
        "comb_leaf_ir": prof.comb_leaf_ir(),
        "crt14_p191_fused_ir": prof.ir_v56_crt_p191_fused if prof.use_v56_crt_p191_fused else (prof.ir_crt14_l3a + prof.ir_hash_p167),
        "comb_elem_bytes": prof.active_comb_bytes(),
        "n_processors_log2": prof.hypercube_dim,
        "hamming_s": prof.hamming_s,
        "hamming_R": prof.hamming_R,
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
        "fwd_pro_ir_str": str(res["fwd_a"]["pro"]),
        "inv_pro_ir_str": str(res["inv"]["pro"]),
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
        "per_node_phase2_fwd_tib_ceil3": ceil_div(ram["per_node_phase2_fwd"] * 1000, 1 << 40) / 1000.0,
        "per_node_phase3_inv_tib_ceil3": ceil_div(ram["per_node_phase3_inv"] * 1000, 1 << 40) / 1000.0,
        "per_node_peak_log2_ceil6": node_ram_ceil6 / 1000000.0,
        "nonuniform_advice_log2_bytes": 0.0,
        "comb_preeval_build_ir_str": str(res["aux_ir"]["comb_preeval"]),
        "priv_tbl_build_ir_str": str(res["aux_ir"]["priv_tbl_build"]),
        "v52_priv_build_ir_str": str(res["aux_ir"]["v52_priv_build"]),
        "v53_red384_build_ir_str": str(res["aux_ir"]["red384_build"]),
        "v56_fused_tw_build_ir_str": str(res["aux_ir"]["fused_tw_build"]),
        "v56_p191_tbl_build_ir_str": str(res["aux_ir"]["p191_tbl_build"]),
        "v56_ch_zero_build_ir_str": str(res["aux_ir"]["ch_zero_build"]),
        "v56_all_priv_bytes_node": int(ram["v56_all_priv_bytes_node"]),
        "v56_p191_bytes_node": int(ram["v56_p191_bytes_node"]),
        "v56_ch_head_bytes_node": int(ram["v56_ch_head_bytes_node"]),
        "v56_ch_pool_total_bytes_node": int(ram["v56_ch_pool_total_bytes_node"]),
        "peak_ckpt_bytes_node": int(ram["peak_ckpt_bytes_node"]),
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
