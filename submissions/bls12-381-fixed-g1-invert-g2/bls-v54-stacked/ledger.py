"""Analytical scalar ARMv8.7-A (+ls64) expected-work ledger, exact tile-by-tile 4-phase RAM
schedule (< 2^48 B/node), 2^30 x 2^18 subcube Bailey 4-step NTT + BPC routing model, and full
sensitivity matrix for BLS12-381 bls-v54-stacked (S1-V54 + S2-V54 + S3-V54) on P = 2^48 H(4, 4096) nodes.
Every kernel Ir constant is strictly >= the exact dynamic retired instruction count audited by
arm64_kernel_audit.py, legal_stack_v52_audit.py, and v54_audit.py across ALL 79 symbols in 15 .s files."""
from __future__ import annotations

from dataclasses import dataclass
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
# bls-v54-stacked Private-RAM Flat-64 Table Geometry (ALL < 2^48 B/node!)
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

# S5 RED384 (12x32b) + S2-V54 Fused Twiddles for P_len = 2^50 (inner row 2^32 = 2^16 x 2^16, half of v53!)
RED384_TOP_ROWS = ((24 * BLS_P * BLS_P) >> (384 + 352)) + 16
RED384_BANK_ROWS = [1 << 32] * 11 + [RED384_TOP_ROWS]
RED384_TOTAL_ROWS = sum(RED384_BANK_ROWS)
RED384_BYTES_NODE = RED384_TOTAL_ROWS * 64
V54_FUSED_TW_PAIRS_NODE = HEADLINE_T_CRT * (
    12 * (1 << 15) * 2 + 12 * (1 << 30) * 2 + (1 << 17) + (1 << 17) * 2 + (1 << 32) * 2
)
V54_FUSED_TW_BYTES_NODE = V54_FUSED_TW_PAIRS_NODE * 16
V54_PRIV_TBL_BYTES_NODE = V52_PRIV_TBL_BYTES_NODE + RED384_BYTES_NODE + V54_FUSED_TW_BYTES_NODE
# Aliases for compatibility with retained audits
V53_FUSED_TW_PAIRS_NODE = V54_FUSED_TW_PAIRS_NODE
V53_FUSED_TW_BYTES_NODE = V54_FUSED_TW_BYTES_NODE
V53_PRIV_TBL_BYTES_NODE = V54_PRIV_TBL_BYTES_NODE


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
    comb_elem_bytes: int = 1024         # S3-V54: 64B routing hdr + 960B pre-eval 5-pt Toom-3 (16 x 64B cachelines!)
    rec_bytes: int = 32
    edge_ring_bytes: int = 65536
    cap_node_pct: int = CAP_NODE_PCT
    cap_edge_pct: int = CAP_EDGE_PCT
    cap_edge_floor: int = CAP_EDGE_FLOOR
    n_global_barriers: int = 60000
    ir_gate: int = IR_GATE
    ir_setup_val_final: int = 200_000_000

    hop_num: int = 17
    hop_den: int = 16
    ir_hop_barrier: int = 25
    ir_r4_soa8_per64es: int = 265
    ir_r16_loc_per64es: int = 158
    ir_r8_loc_per24es: int = 62
    ir_r16_tw_loc_per64es: int = 222
    ir_r16_tw_loc_gs_per64es: int = 222
    ir_r8_tw_loc_per24es: int = 94
    ir_r8_tw_loc_gs_per24es: int = 94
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
    ir_r16ct_fast_per512es: int = 1762
    ir_r16gs_fast_per512es: int = 1842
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

    # v52 private-RAM + L1b/L4 kernels
    use_v52_fp12_toom3: bool = True
    ir_fp6_eval: int = 301
    ir_fp6_interp: int = 1156
    ir_fp12_glue: int = 601
    use_v52_cmq14_l2c: bool = True
    ir_cmq14_l2c: int = 435
    use_v52_crt14_l3a: bool = True
    ir_crt14_l3a: int = 645
    use_v52_comb_k18: bool = True
    ir_hash_p64_k18: int = 243
    use_v52_kummer13: bool = True
    ir_kummer_mul_const: int = 248
    use_v52_priv_tables: bool = True
    ir_tbld_cmq14: int = 97
    ir_tbld_modp6: int = 40

    # v53/v54 S2-V54 5x-headroom zero-sub2q NTT + S4/S5 + S3-V54 Toom-3 comb ceilings (>= measured dynamic Ir!)
    use_v53_fused_tw: bool = True
    use_v53_tight_ntt: bool = True
    use_v53_lazy12_glue: bool = True
    use_v53_red384: bool = True
    use_v54_toom3_comb: bool = True
    ir_v53_r16_ct_blk: int = 1653       # S2-V54 _ntt60_5x_r16_ct_ls64_asm (1717 - 64 sub2q)
    ir_v53_r16_gs_blk: int = 1653       # S2-V54 _ntt60_5x_r16_gs_ls64_asm (1717 - 64 sub2q)
    ir_v53_r16_grp: int = 10
    ir_v53_r16_pro: int = 31
    ir_v53_r16_ct_untw: int = 1261      # S2-V54 _ntt60_5x_r16_ct_untw_ls64_asm (1325 - 64 sub2q)
    ir_v53_r16_gs_untw: int = 1517      # S2-V54 _ntt60_5x_r16_gs_untw_ls64_asm (1581 - 64 sub2q)
    ir_v53_r16_untw_pro: int = 28
    ir_v53_r2_ct_shrink: int = 64
    ir_v53_r2_ct_shrink_pro: int = 19
    ir_v53_r2_ct_untw: int = 24
    ir_v53_r2_ct_untw_pro: int = 9
    ir_v53_r4_gs_untw: int = 189
    ir_v53_r4_gs_untw_pro: int = 27
    ir_v53_r16_tw_loc: int = 204        # S2-V54 _ntt60_5x_r16_{ct,gs}_tw_loc_ls64_asm (212 - 8 sub2q)
    ir_v53_r16_tw_loc_pro: int = 22
    ir_v53_r8_tw_loc_ct: int = 83
    ir_v53_r8_tw_loc_gs: int = 85
    ir_v53_r8_tw_loc_pro: int = 24
    ir_v53_tw_gen_pair: int = 32        # S2-V54 0-ULP exact _ntt60_tw_gen_fused_step_asm (measured 28 <= 32)
    ir_v53_fp12_glue_lazy12: int = 659
    ir_v53_red384_12x: int = 2020
    # S3-V54 audited ceilings:
    ir_v54_toom3_5pt_addsub: int = 318  # _fp381_toom3_5pt_addsub_asm (wc sub path 318, add 289, 0 ls64)
    ir_v54_fp12_glue_neg: int = 749     # _fp381_fp12_karat_glue_lazy12_neg_ls64_asm (749 Ir, 0 ls64)
    ir_part_comb_resp1024: int = 79     # _part_comb_resp1024_s0_ls64_asm (79 Ir/rec, 32 ls64)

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

    def fp12_lazy_mul_ir(self) -> int:
        """Standard Fp12 multiply (used for Mul 3 = A*B and cold comb chain)."""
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

    def fp12_comb_pair_mul_ir(self) -> int:
        """S3-V54: Signed-comb pair multiply T_a^(s0) * T_b^(s1) using pre-evaluated 5-pt Toom-3
        comb entries + glue-sign conjugation (worst-case max(glue_pos, glue_neg) billed!)."""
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
        """Exact worst-case leaf instruction count (Mul 1 & Mul 2 use S3-V54 pre-eval 5-pt comb +
        glue-sign conjugation; Mul 3 uses standard Fp12 multiply)."""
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


PROF_LS64 = CyclicCorrH4Profile()

# Pure ARMv8.0-A (no-LS64) Audited v54 Profile (+3 Ir per audited ls64 op on EVERY kernel!)
PROF_V80_SOA4 = CyclicCorrH4Profile(
    hop_num=21, hop_den=10, ir_r4_soa8_per64es=303, ir_r16_loc_per64es=170, ir_r8_loc_per24es=68,
    ir_r2_top_gs_per16es=76, ir_pw_per8=73, ir_twist_per8=91, ir_fold_per8=65, ir_prune_per8=12,
    ir_shrink_per8=27, ir_transp8x8_per64=116, ir_part_comb_resp640=116,
    ir_r16ct_fast_per512es=0, ir_r16gs_fast_per512es=0,
    ir_fp6_interp=1186, ir_cmq14_l2c=516, ir_crt14_l3a=738, ir_kummer_mul_const=302,
    ir_tbld_cmq14=115, ir_tbld_modp6=46,
    ir_v53_r16_ct_blk=1989, ir_v53_r16_gs_blk=1989, ir_v53_r16_ct_untw=1597, ir_v53_r16_gs_untw=1853,
    ir_v53_r2_ct_shrink=76, ir_v53_r2_ct_untw=36, ir_v53_r4_gs_untw=231,
    ir_v53_r16_tw_loc=216, ir_v53_r8_tw_loc_ct=89, ir_v53_r8_tw_loc_gs=91, ir_v53_red384_12x=2524,
    ir_v54_toom3_5pt_addsub=318, ir_v54_fp12_glue_neg=749, ir_part_comb_resp1024=175,
)

# Pure ARMv8.0-A (no-LS64) Legacy R4 Fallback
PROF_V80_NAIVE = CyclicCorrH4Profile(
    hop_num=21, hop_den=10, ir_r4_soa8_per64es=340, ir_r16_loc_per64es=170, ir_r8_loc_per24es=68,
    ir_r16_tw_loc_per64es=234, ir_r16_tw_loc_gs_per64es=234, ir_r8_tw_loc_per24es=100, ir_r8_tw_loc_gs_per24es=100,
    ir_r2_top_ct_per16es=68, ir_r2_top_gs_per16es=76,
    ir_pw_per8=73, ir_twist_per8=91, ir_fold_per8=65, ir_prune_per8=12, ir_shrink_per8=27,
    ir_transp8x8_per64=116, ir_part_comb_resp640=116, ir_r16ct_fast_per512es=0, ir_r16gs_fast_per512es=0,
    ir_fp6_interp=1186, ir_cmq14_l2c=516, ir_crt14_l3a=738, ir_kummer_mul_const=302,
    ir_tbld_cmq14=115, ir_tbld_modp6=46,
    use_v53_fused_tw=False, use_v53_tight_ntt=False, use_v53_lazy12_glue=True, use_v53_red384=False,
    use_v54_toom3_comb=False,
)

# Zero-Extra-RAM Fallback (0 B extra private RAM; keeps S1-V54 + S2-V54 zero-sub2q R16 + S3-V54 comb!)
PROF_OPTION_B_ZERO_EXTRA_RAM = CyclicCorrH4Profile(
    use_v52_fp12_toom3=True, use_v52_comb_k18=True, use_v52_cmq14_l2c=False, use_v52_crt14_l3a=False,
    use_v52_kummer13=False, use_v52_priv_tables=False,
    use_v53_fused_tw=False, use_v53_tight_ntt=True, use_v53_lazy12_glue=True, use_v53_red384=False,
    use_v54_toom3_comb=True,
)

# Ablation Anchors (at d50 for exact S1 / S2 / S3 decomposition!)
PROF_S1_ONLY = CyclicCorrH4Profile(
    ir_v53_r16_ct_blk=1717, ir_v53_r16_gs_blk=1717, ir_v53_r16_ct_untw=1325, ir_v53_r16_gs_untw=1581,
    ir_v53_r16_tw_loc=212, use_v54_toom3_comb=False,
)
PROF_S1_S2 = CyclicCorrH4Profile(use_v54_toom3_comb=False)

_FAST_PRO_IR = 190


def ntt_1d_v53_ir(
    n_elems: int,
    stages: int,
    prof: CyclicCorrH4Profile,
    direction: str = "gs",
    fused_twist: bool = False,
) -> Tuple[int, int, int]:
    """Exact call-inclusive (body_ir, pro_and_grp_ir, r16_layer_calls) for 1D(stages) on n_elems."""
    if stages <= 0 or n_elems <= 0:
        return 0, 0, 0
    n_tr = ceil_div(n_elems, 1 << stages)
    gs = (direction == "gs")
    r16_blk = prof.ir_v53_r16_gs_blk if gs else prof.ir_v53_r16_ct_blk
    r16_u = prof.ir_v53_r16_gs_untw if gs else prof.ir_v53_r16_ct_untw
    body = 0
    pro = 0
    calls = 0
    if stages == 15:
        if fused_twist:
            body += ceil_div(n_elems * r16_blk, 128)
            pro += n_tr * (prof.ir_v53_r16_pro + prof.ir_v53_r16_grp)
            calls += n_tr
        else:
            body += ceil_div(n_elems * r16_u, 128)
            pro += n_tr * prof.ir_v53_r16_untw_pro
            calls += n_tr
        body += 2 * ceil_div(n_elems * r16_blk, 128)
        pro += n_tr * (2 * prof.ir_v53_r16_pro + (16 + 256) * prof.ir_v53_r16_grp)
        calls += 2 * n_tr
        r8_loc = prof.ir_v53_r8_tw_loc_gs if gs else prof.ir_v53_r8_tw_loc_ct
        body += ceil_div(n_elems * r8_loc, 8)
        pro += n_tr * prof.ir_v53_r8_tw_loc_pro
    elif stages == 16:
        if fused_twist:
            body += ceil_div(n_elems * r16_blk, 128)
            pro += n_tr * (prof.ir_v53_r16_pro + prof.ir_v53_r16_grp)
            calls += n_tr
        else:
            body += ceil_div(n_elems * r16_u, 128)
            pro += n_tr * prof.ir_v53_r16_untw_pro
            calls += n_tr
        body += 2 * ceil_div(n_elems * r16_blk, 128)
        pro += n_tr * (2 * prof.ir_v53_r16_pro + (16 + 256) * prof.ir_v53_r16_grp)
        calls += 2 * n_tr
        body += ceil_div(n_elems * prof.ir_v53_r16_tw_loc, 16)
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
        body += 3 * ceil_div(n_elems * r16_blk, 128)
        pro += n_tr * (3 * prof.ir_v53_r16_pro + (2 + 32 + 512) * prof.ir_v53_r16_grp)
        calls += 3 * n_tr
        body += ceil_div(n_elems * prof.ir_v53_r16_tw_loc, 16)
        pro += n_tr * prof.ir_v53_r16_tw_loc_pro
    elif stages == 18:
        assert gs and not fused_twist
        body += ceil_div(n_elems * prof.ir_v53_r4_gs_untw, 32)
        pro += n_tr * prof.ir_v53_r4_gs_untw_pro
        body += 3 * ceil_div(n_elems * r16_blk, 128)
        pro += n_tr * (3 * prof.ir_v53_r16_pro + (4 + 64 + 1024) * prof.ir_v53_r16_grp)
        calls += 3 * n_tr
        body += ceil_div(n_elems * prof.ir_v53_r16_tw_loc, 16)
        pro += n_tr * prof.ir_v53_r16_tw_loc_pro
    else:
        raise ValueError(f"Unsupported v54 1D stages={stages}")
    return body, pro, calls


def ntt_1d_local_ir(n_elems: int, stages: int, prof: CyclicCorrH4Profile, direction: str = "gs") -> Tuple[int, int]:
    if stages <= 0 or n_elems <= 0:
        return 0, 0
    gs = (direction == "gs")
    if stages % 4 == 3:
        bottom_stages = 3
        _tw8 = prof.ir_r8_tw_loc_gs_per24es if gs else prof.ir_r8_tw_loc_per24es
        loc_ir = ceil_div(n_elems * _tw8, 8)
        r2 = 0
    else:
        bottom_stages = 4
        _tw16 = prof.ir_r16_tw_loc_gs_per64es if gs else prof.ir_r16_tw_loc_per64es
        loc_ir = ceil_div(n_elems * _tw16, 16)
        r2 = (stages - 4) % 4
    n16 = max(0, (stages - bottom_stages - r2) // 4)
    fast_per512 = prof.ir_r16gs_fast_per512es if gs else prof.ir_r16ct_fast_per512es
    if fast_per512 <= 0:
        rem = stages - bottom_stages
        nl_r4 = (rem // 2) * ceil_div(n_elems * prof.ir_r4_soa8_per64es, 32)
        if rem % 2 == 1:
            r2_rate = prof.ir_r2_top_gs_per16es if gs else prof.ir_r2_top_ct_per16es
            r2_pro = prof.ir_r2_top_gs_pro if gs else prof.ir_r2_top_ct_pro
            r2_calls = ceil_div(n_elems, 1 << stages)
            nl_r4 += ceil_div(n_elems * r2_rate, 16) + r2_calls * r2_pro
        return loc_ir + nl_r4, 0
    nl_ir = n16 * ceil_div(n_elems * fast_per512, 128)
    fast_calls = 0
    _s_cur = bottom_stages
    for _g in range(n16):
        fast_calls += ceil_div(n_elems, 1 << (_s_cur + 4))
        _s_cur += 4
    if r2:
        r2_rate = prof.ir_r2_top_gs_per16es if gs else prof.ir_r2_top_ct_per16es
        r2_pro = prof.ir_r2_top_gs_pro if gs else prof.ir_r2_top_ct_pro
        r2_calls = ceil_div(n_elems, 1 << stages) * (1 if r2 == 1 else 3)
        nl_ir += r2 * ceil_div(n_elems * r2_rate, 16) + r2_calls * r2_pro
    return loc_ir + nl_ir, fast_calls


def _standalone_bailey_twist_ir(n_elems: int, prof: CyclicCorrH4Profile) -> int:
    return ceil_div(n_elems * prof.ir_twist_per8, 8)


def ntt_bailey2_local_ir(n_elems: int, s1: int, s2: int, prof: CyclicCorrH4Profile, direction: str = "gs", fuse_tw: bool = False) -> Tuple[int, int]:
    tr_ir = ceil_div(n_elems * prof.ir_transp8x8_per64, 64)
    tw_ir = _standalone_bailey_twist_ir(n_elems, prof) if fuse_tw else ceil_div(n_elems * prof.ir_twist_per8, 8)
    ir1, fc1 = ntt_1d_local_ir(n_elems, s1, prof, direction)
    ir2, fc2 = ntt_1d_local_ir(n_elems, s2, prof, direction)
    return 2 * tr_ir + ir1 + tw_ir + ir2, fc1 + fc2


def single_vertex_fwd_ir(prof: CyclicCorrH4Profile) -> Dict[str, int]:
    """Forward vertex Ir for P_len = 2^50 (outer 2^30 = 2^15x2^15, inner 2^50 = 2^18 x 2^32 = 2^18 x (2^16x2^16)!)."""
    d = HEADLINE_D
    n_orbits = HEADLINE_N
    n_padded_all = HEADLINE_K * HEADLINE_N1 * HEADLINE_P_LEN  # 12 * 2^30 * 2^50 = 12 * 2^80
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
        # Inner Pass 2 is pure 2^32 = 2^16 x 2^16 (zero R2 top!)
        b_p2a, p_p2a, c_p2a = ntt_1d_v53_ir(n_padded_all, 16, prof, "ct", fused_twist=ftw)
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
        ir_in_p2_1, fc_in_p2 = ntt_bailey2_local_ir(n_padded_all, 16, 16, prof, "ct", fuse_tw=False)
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
    """Inverse tile Ir for P_len = 2^50 (inner P1 = 2^16 x 2^16, P2 = 1D(18), outer = 2^15 x 2^15)."""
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
        b_p1b, p_p1b, c_p1b = ntt_1d_v53_ir(n_padded_all, 16, prof, "gs", fused_twist=ftw)
        b_p2, p_p2, c_p2 = ntt_1d_v53_ir(n_padded_all, 18, prof, "gs", fused_twist=False)
        b_o1, p_o1, c_o1 = ntt_1d_v53_ir(d, 15, prof, "gs", fused_twist=ftw)
        b_o2, p_o2, c_o2 = ntt_1d_v53_ir(d, 15, prof, "gs", fused_twist=ftw)
        ir_a2_shrink_1 = 0
        ir_ntt_1 = (
            ir_pw_1 + 2 * tr_n + b_p1a + 2 * tw_n + b_p1b + b_p2
            + ir_a2_shrink_1 + ir_fold_1 + 2 * tr_d + b_o1 + 2 * tw_d + b_o2 + ir_idft12_1
        )
        pro_ir_1 = p_p1a + p_p1b + p_p2 + p_o1 + p_o2
        fast_calls_1 = c_p1a + c_p1b + c_p2 + c_o1 + c_o2
        ir_route_ntt_1 = ir_in_bpc_1 + ir_transp_1
    else:
        ir_in_p1_1, fc_in_p1 = ntt_bailey2_local_ir(n_padded_all, 16, 16, prof, "gs", fuse_tw=False)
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
    ir_sort_base = d * (3 * prof.ir_radix32_pass + prof.ir_merge_scan)
    ir_scan_per_prior = 2 * d * prof.ir_merge_scan_ro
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
    """100% charged cold preprocessing (including S3-V54 2x fp6_toom3_eval pre-eval & 1024B comb scatter,
    all private-RAM tables L2c/L3a/L5/RED384, and 0-ULP S2-V54 fused twiddles) + Stage-2 BSGS."""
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
    ir_fused_tw_build = (P_proc * V54_FUSED_TW_PAIRS_NODE * prof.ir_v53_tw_gen_pair) if prof.use_v53_fused_tw else 0
    ir_priv_tbl_build = ir_v52_priv_build + ir_red384_build + ir_fused_tw_build
    return {
        "comb_build": ir_comb_build,
        "comb_preeval": ir_comb_preeval,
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


def compute_exact_ram_schedule(prof: CyclicCorrH4Profile, edges: Tuple[Tuple[int, int], ...] = V54_SCHEDULE_EDGES) -> Dict:
    """Exact tile-by-tile 4-phase per-node and global physical RAM schedule (strictly < 2^48 B/node!)."""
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
    v54_fused_tw_bytes_node = V54_FUSED_TW_BYTES_NODE if prof.use_v53_fused_tw else 0
    v54_all_priv_bytes_node = v52_priv_tbl_bytes_node + v53_red384_bytes_node + v54_fused_tw_bytes_node
    static_node = comb_bytes_node + twid_bytes_node + edge_ring_node + v54_all_priv_bytes_node

    vtx_freq_node = (prof.t_crt * HEADLINE_K * HEADLINE_N1 * HEADLINE_P_LEN // P_proc) * 8  # 5.25 TiB/vertex
    cols_per_node = ceil_div(HEADLINE_N2, P_proc)                                           # 2 exact!
    one_prime_inner_node = (HEADLINE_K * HEADLINE_N1 * HEADLINE_P_LEN // P_proc) * 8        # 0.375 TiB
    all14_outer_node = prof.t_crt * cols_per_node * HEADLINE_N1 * HEADLINE_K * 8            # 2.625 TiB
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
    leaf_buf_node = cols_per_node * HEADLINE_N1 * HEADLINE_K * 64 + all14_outer_node + one_prime_inner_node + comb_batch_buf + comb_edge_stage
    m_pad_tile = ceil_div(HEADLINE_D, P_proc)
    cap_nb_tile = ceil_div(prof.cap_node_pct * m_pad_tile, 100)
    tile_shard_node = cap_nb_tile * prof.rec_bytes
    inv_scratch_node = 2 * one_prime_inner_node + all14_outer_node + tile_shard_node
    cap_eb_tile = max(prof.cap_edge_floor, ceil_div(prof.cap_edge_pct * m_pad_tile, 100 * prof.hamming_R))
    edge_stage_node = 2 * cap_eb_tile * prof.rec_bytes
    route_scratch_node = tile_shard_node + edge_stage_node

    peak_phase2_fwd = 0
    peak_phase3_inv = 0
    peak_phase4_route = 0
    peak_m_idx = 0
    for m in range(len(edges)):
        stored_shards = m * tile_shard_node
        p2 = static_node + stored_shards + sched["live_during"][m] * vtx_freq_node + leaf_buf_node
        p3 = static_node + stored_shards + sched["live_during"][m] * vtx_freq_node + inv_scratch_node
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
        "comb_buf_node_bytes": comb_batch_buf + comb_edge_stage,
        "twid_bytes_node": twid_bytes_node,
        "v52_priv_tbl_bytes_node": v52_priv_tbl_bytes_node,
        "v53_red384_bytes_node": v53_red384_bytes_node,
        "v53_fused_tw_bytes_node": v54_fused_tw_bytes_node,
        "v53_all_priv_bytes_node": v54_all_priv_bytes_node,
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
    use_uncond_surv_for_ew: bool = False,
    blocks: Tuple[Tuple[Tuple[int, int], ...], ...] = V54_BLOCK_DEFS,
    use_full_deff: bool = False,
    assert_floor: bool = True,
) -> Dict:
    crt = verify_crt14_primes()
    div_info = verify_r_minus_1_and_headline()
    prob = certify_v54_uncond_fixu_probability(
        blocks=blocks,
        use_uncond_surv_for_ew=use_uncond_surv_for_ew,
        use_full_deff=use_full_deff,
        eta_num=eta_num,
        eta_den=eta_den,
        assert_floor=assert_floor,
    )
    all_edges, _ = _build_disjoint_block_schedule(blocks)
    M_max = len(all_edges)
    V_max = prob["n_verts"]
    fwd = single_vertex_fwd_ir(prof)
    inv = single_tile_inv_ir(prof)
    aux_ir = cold_preproc_and_bsgs_ir(prof)
    ram = compute_exact_ram_schedule(prof, all_edges)

    surv_fracs = prob["surv_fracs"]
    step_f = prob["sched"]["step_f"]
    p_gate_frac = prob["p_gate_frac"]

    eF_frac = sum(Fraction(step_f[m]) * surv_fracs[m] for m in range(M_max))
    eM_frac = sum(surv_fracs)
    ePrior_frac = sum(Fraction(m) * surv_fracs[m] for m in range(M_max))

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
    exp_run_fwd_pro = eF_frac * Fraction(fwd["pro"])
    exp_run_inv_pro = eM_frac * Fraction(inv["pro"])

    exp_run_total_frac = (
        exp_run_leaf + exp_run_fwd_ntt + exp_run_fwd_pro + exp_run_fwd_route
        + exp_run_inv_ntt + exp_run_inv_pro + exp_run_inv_route_ntt + exp_run_crt_hash
        + exp_run_shard_route + exp_run_sort_merge + exp_run_preproc_bsgs + exp_run_setup
    )
    ew_run_total_ir = ceil_div(exp_run_total_frac.numerator, exp_run_total_frac.denominator)

    wc_pairs = M_max * (M_max - 1) // 2
    wc_run_ir = (
        V_max * fwd["total"]
        + M_max * inv["total_base"]
        + wc_pairs * inv["scan_per_prior"]
        + aux_ir["total"]
        + prof.ir_setup_val_final
    )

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
        "fwd_ntt_dft12_outer30_inner50": _cceil(p_gate_frac * exp_run_fwd_ntt),
        "inv_ntt_pw_inner50_fold_outer30": _cceil(p_gate_frac * exp_run_inv_ntt),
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
        "fwd_fast_calls_per_prime": fwd["fast_calls_per_prime"],
        "inv_fast_calls_per_prime": inv["fast_calls_per_prime"],
        "fwd_pro_ir": fwd["pro"],
        "inv_pro_ir": inv["pro"],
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


def _mk_k33_12_blocks() -> Tuple[Tuple[Tuple[int, int], ...], ...]:
    k33 = tuple((u, (u + d) % 3) for d in range(3) for u in range(3))
    return tuple(k33 for _ in range(12))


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
        for lbl, p_cfg, en, ed, ufull, u_uncond, blks in (
            ("primary_ls64_uncond_prun_eta_095", PROF_LS64, 19, 20, False, False, V54_BLOCK_DEFS),
            ("ls64_uncond_prun_eta_090_ultraconserv", PROF_LS64, 18, 20, False, False, V54_BLOCK_DEFS),
            ("ls64_uncond_prun_eta_100_poisson", PROF_LS64, 20, 20, False, False, V54_BLOCK_DEFS),
            ("ls64_full_deff_eta_095", PROF_LS64, 19, 20, True, False, V54_BLOCK_DEFS),
            ("option_b_zero_extra_ram", PROF_OPTION_B_ZERO_EXTRA_RAM, 19, 20, False, False, V54_BLOCK_DEFS),
            ("no_ls64_armv80_soa4_eta_095", PROF_V80_SOA4, 19, 20, False, False, V54_BLOCK_DEFS),
            ("no_ls64_armv80_naive3_eta_095", PROF_V80_NAIVE, 19, 20, False, False, V54_BLOCK_DEFS),
            ("no_ls64_armv80_soa4_eta_090", PROF_V80_SOA4, 18, 20, False, False, V54_BLOCK_DEFS),
            ("zero_hsc_100pct_uncond_12x_k33", PROF_LS64, 19, 20, False, True, _mk_k33_12_blocks()),
        ):
            sr = res if (p_cfg == prof and en == HSC_ETA_NUM and ed == HSC_ETA_DEN and not ufull and not u_uncond and blks == V54_BLOCK_DEFS) else _evaluate_core(
                p_cfg, n_aux=n_aux, eta_num=en, eta_den=ed, use_uncond_surv_for_ew=u_uncond,
                blocks=blks, use_full_deff=ufull, assert_floor=False,
            )
            sr_c6 = _ceil6_log2(sr["total_ir"], C_REF)
            sensitivity[lbl] = {
                "time_log2": sr_c6 / 1000000.0,
                "delta_vs_primary": round((sr_c6 - prim_ceil6) / 1000000.0, 6),
                "p_run_lb": sr["prob"]["p_run_lb_floor6"],
                "total_ir_str": str(sr["total_ir"]),
            }

    per_node_peak_tib_ceil3 = ceil_div(ram["per_node_peak_bytes"] * 1000, 1 << 40) / 1000.0
    prob_json = {k: v for k, v in prob.items() if k not in ("surv_fracs", "surv_uncond", "sched", "p_run_lb_frac", "p_gate_frac", "p_succ_lb_frac")}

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
        "crt_need_centered_bits": round(res["crt"]["need_centered_bits"], 6),
        "crt_centered_headroom_bits": round(res["crt"]["centered_headroom_bits"], 6),
        "crt_headroom_mult": round(res["crt"]["headroom_mult"], 6),
        "eligible_divisors_12": res["div_info"]["eligible_divisors_12"],
        "omega_d_hex": res["div_info"]["omega_d_hex"],
        "schedule_name": "S1-V54 Controlled-C4 Hybrid G1(60) + 4x K_{4,4} (Unconditional Chained-Block Dawson-Sankoff p_run)",
        "m_max_tiles": HEADLINE_M_MAX,
        "v_max_verts": HEADLINE_V_MAX,
        "peak_live_verts_during": prob["peak_live_during"],
        "peak_live_verts_after": prob["peak_live_after"],
        "eF_float": round(res["eF_float"], 6),
        "eM_float": round(res["eM_float"], 6),
        "fp12_lazy_mul_ir": prof.fp12_lazy_mul_ir(),
        "fp12_comb_pair_mul_ir": prof.fp12_comb_pair_mul_ir(),
        "kummer14_ir": prof.kummer14_ir(),
        "comb_leaf_ir": prof.comb_leaf_ir(),
        "comb_elem_bytes": prof.active_comb_bytes(),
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
        "comb_preeval_build_ir_str": str(res["aux_ir"]["comb_preeval"]),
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
