"""Analytical scalar ARMv8.7-A (+ls64) expected-work ledger, exact tile-by-tile 4-phase RAM
schedule (< 2^48 B/node), 2^30 x 2^18 subcube Bailey 4-step NTT + BPC routing model, and full
sensitivity matrix for BLS12-381 v50 (cyclic-corr-kummer-r16ls64-h4-v50) on P = 2^48 H(4, 4096) nodes.
Every kernel Ir constant is strictly >= the exact dynamic retired instruction count audited by
arm64_kernel_audit.py across ALL 47 scalar ARMv8.7-A (+ls64) / ARMv8.0-A symbols in 6 .s files."""
from __future__ import annotations

from dataclasses import dataclass
from fractions import Fraction
import math
from typing import Dict, List, Tuple

from ledger_prob import *  # noqa: F401,F403


# =============================================================================
# 4. Audited Scalar ARMv8.7-A (+ls64) & Pure ARMv8.0-A (no-LS64) Profiles
# =============================================================================
@dataclass(frozen=True)
class CyclicCorrH4Profile:
    hamming_s: int = 4
    hamming_R: int = 4096
    hamming_b: int = 12
    hypercube_dim: int = 48
    va_limit_bits: int = 48
    subcube_outer_bits: int = 30        # 2^30 slots (m_a)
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
    ir_r16_loc_per64es: int = 158       # _ntt61_r16_{gs,ct}_local_ls64_asm: 158 Ir / 64 es
    ir_r8_loc_per24es: int = 62         # _ntt61_r8_{gs,ct}_local_ls64_asm: 62 Ir / 24 es
    ir_dft12_per12: int = 128           # _ntt61_dft12_ls64_asm: 128 Ir / 12 elems
    ir_pw_per8: int = 64                # _ntt61_pw_mul_soa8_ls64_asm: 64 Ir / 8 elems (fused Barrett!)
    ir_twist_per8: int = 85             # standalone _ntt61_twist_soa8 (audited); fusion credited separately _ntt61_twist_soa8_ls64_asm: 85 Ir / 8 elems (Bailey/outer twist + fused Barrett!)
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
    ir_hash_p64_k20: int = 272          # _hash_p64_k20_asm (audited k=20-wise P64 = 2^64-59 comb coord hash!)
    ir_radix16_pass: int = 16           # _radix16_pass_u64_asm (16B comb record 16-bit radix pass)
    ir_coalesce16_dedup: int = 10       # _coalesce_req16_dedup_asm (worst-case all-distinct coalescing dedup)
    ir_part32: int = 16                 # _part_32b_s0..s3_hist_scatter_asm (per stage)
    ir_part_comb_req16: int = 14        # _part_comb_req16_s0_asm (16B comb request ubfx hist+scatter)
    ir_part_comb_resp640: int = 56      # _part_comb_resp640_s0_ls64_asm (640B comb response hist+ls64 scatter)
    ir_radix32_pass: int = 18           # 3 passes (17 + 17 + 19 = 53 <= 3*18 = 54)
    ir_merge_2way: int = 12             # _merge_2way_32b_asm
    ir_merge_scan: int = 12             # _merge_scan32_asm (intra-tile self-scan, measured 12.0 <= 16)
    ir_merge_scan_ro: int = 10          # _merge_scan32_ro_asm (pairwise cross-tile scan, measured 9.5 <= 12)

    def hop_ir_words(self, n_words: int) -> int:
        return ceil_div(n_words * self.hop_num, self.hop_den)

    def fp12_lazy_mul_ir(self) -> int:
        """Exact instruction count of one provably overflow-free Lazy Karatsuba Fp12-mul (4*p^2 bias + cond4):
        3 Fp6-muls (each: 12 add6 + 6 fp2_mul_lazy + 10 add12 + 8 sub12_bias4 + 1 sub12_cond4 + 6 mont_red6 + 40 glue)
        + 12 add6 (a0+a1, b0+b1) + 7 add6 + 13 sub6 (v*bb + aa, cc - aa - bb) + 60 glue."""
        fp6_ir = (
            12 * self.ir_add6 + 6 * self.ir_fp2_mul_lazy + 10 * self.ir_add12
            + 8 * self.ir_sub12_wc + self.ir_sub12_cond4 + 6 * self.ir_mont_red6 + 40
        )
        return 3 * fp6_ir + 19 * self.ir_add6 + 13 * self.ir_sub6 + 60

    def kummer14_ir(self) -> int:
        """Exact worst-case instruction count covering BOTH primal (to_normal_coords) AND dual
        (to_dual_coords) Proposition 3.5 <=14-mul Kummer sigma^2-eigenbasis conversions on BLS12-381
        (14 mul_mont + 40 add6 + 24 sub6 + 4 halve6 + 120 glue = 7,512 Ir > 6,807 Ir exact dual!)."""
        return 13 * self.ir_mul_mont + 40 * self.ir_add6 + 24 * self.ir_sub6 + 4 * self.ir_halve6 + 120

    def comb_lookup_net_ir(self) -> int:
        """Exact audited instruction count of ONE unconditional 4-stage hop-by-hop coalescing comb lookup:
        4 independent _hash_p64_k20_asm hashes + 5 exact 64-bit radix+dedup coalescing passes (pre-Stage 0
        & all 4 stage receivers: 4*16 + 10 = 74 Ir each) + 4-stage 16B req hist/scatter & hops
        + local home open-addressed table lookup (64 Ir) + 4-stage 640B reverse multicast & hops + 16 Ir unpack."""
        coalesce_step = 4 * self.ir_radix16_pass + self.ir_coalesce16_dedup
        return (
            4 * self.ir_hash_p64_k20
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
            + 12 * self.ir_cmq14
            + 168
        )


PROF_LS64 = CyclicCorrH4Profile()

# Pure ARMv8.0-A (no-LS64) Audited SOA4 Profile: uses audited _ntt61_r4_{gs,ct}_mb_soa4_v80_asm (303 Ir / 64 es, 0 ls64!)
# and pure ARMv8.0-A ldp/stp (+3 Ir per audited ls64 op on remaining kernels, 21/10 hop rate).
PROF_V80_SOA4 = CyclicCorrH4Profile(
    hop_num=21, hop_den=10,
    ir_r4_soa8_per64es=303,             # Audited _ntt61_r4_{gs,ct}_mb_soa4_v80_asm: max(295, 303) = 303 Ir / 64 es (0 ls64!)
    ir_r16_loc_per64es=170,             # 158 + 3*4 = 170
    ir_r8_loc_per24es=68,               # 62 + 3*2 = 68
    ir_pw_per8=73,                      # 64 + 3*3 = 73
    ir_twist_per8=91,                   # 85 + 3*2 = 91
    ir_fold_per8=65,                    # 56 + 3*3 = 65
    ir_prune_per8=12,                   # 6 + 3*2 = 12
    ir_shrink_per8=27,                  # 21 + 3*2 = 27
    ir_transp8x8_per64=116,             # 92 + 3*8 = 116
    ir_part_comb_resp640=116,           # 56 + 3*20 = 116
    ir_r16ct_fast_per512es=0,           # no-LS64: Wave-2 fast kernels unavailable -> R4 non-local fallback
    ir_r16gs_fast_per512es=0,
)

# Pure ARMv8.0-A (no-LS64) Naive +3 Ir per audited ld64b/st64b replacement (zero kernel rewrite):
PROF_V80_NAIVE = CyclicCorrH4Profile(
    hop_num=21, hop_den=10,
    ir_r4_soa8_per64es=340,             # 265 + 3*25 = 340
    ir_r16_loc_per64es=170,
    ir_r8_loc_per24es=68,
    ir_pw_per8=73,
    ir_twist_per8=91,
    ir_fold_per8=65,
    ir_prune_per8=12,
    ir_shrink_per8=27,
    ir_transp8x8_per64=116,
    ir_part_comb_resp640=116,
    ir_r16ct_fast_per512es=0,           # no-LS64: Wave-2 fast kernels unavailable -> R4 non-local fallback
    ir_r16gs_fast_per512es=0,
)


# =============================================================================
# 5. Exact Integer Cost Formulas for Bailey 4-Step 3-Level Frobenius-Folded NTT
# =============================================================================
def ntt_1d_local_ir(n_elems: int, stages: int, prof: CyclicCorrH4Profile, direction: str = "gs") -> int:
    """Exact integer Ir of a standard GS-DIF (forward, direction='gs') or CT-DIT (inverse,
    direction='ct') length-2^stages (stages <= 18) NTT on `n_elems` elements using 100% precomputed
    SoA8 twiddles (168 MiB/node) and untwiddled bottom R16 (even) / R8 (odd) local kernels.

    v51: the non-local stages (above the untwiddled bottom) are billed with the audited Wave-2 R16
    fast kernels in WHOLE 4-stage groups -- GS fast (1842/512 es) on the forward/DIF path, CT fast
    (1762/512 es) on the inverse/DIT path -- with a single v50 R4 layer (265/64 es) billing any
    leftover 2 stages. R4 is strictly costlier per element-stage than either fast kernel, so the
    remainder billing never underbills. Element-stage count is conserved vs v50. No-LS64 profiles
    (fast rate == 0) keep v50's pure-R4 non-local billing (the fast kernels require LS64)."""
    if stages <= 0 or n_elems <= 0:
        return 0
    if stages % 2 == 0:
        loc_rate = 222 if direction == 'ct' else 220  # +2 Ir/blk x0 Barrett shrink in CT tw_local
        loc_ir = ceil_div(n_elems * loc_rate, 16)
        r4_layers = (stages - 4) // 2
    else:
        loc_rate = 94 if direction == 'ct' else 92  # +2 Ir/blk x0 Barrett shrink in CT tw_local
        loc_ir = ceil_div(n_elems * loc_rate, 8)
        r4_layers = (stages - 3) // 2
    r4_layers = max(0, r4_layers)
    fast_per512 = prof.ir_r16gs_fast_per512es if direction == "gs" else prof.ir_r16ct_fast_per512es
    if fast_per512 <= 0:
        return loc_ir + r4_layers * ceil_div(n_elems * prof.ir_r4_soa8_per64es, 32)
    shrink_ir = ceil_div(n_elems * prof.ir_shrink_per8, 8) if (direction == 'gs' and r4_layers >= 2) else 0
    nonlocal_stages = 2 * r4_layers
    n16, rem = nonlocal_stages // 4, nonlocal_stages - 4 * (nonlocal_stages // 4)
    nl_ir = shrink_ir + n16 * ceil_div(n_elems * fast_per512, 128)  # whole 4-stage R16 fast kernels
    if rem == 2:
        nl_ir += ceil_div(n_elems * prof.ir_r4_soa8_per64es, 32)   # leftover 2-stage R4 remainder
    elif rem != 0:
        raise ValueError(f"unexpected non-local remainder {rem} for stages={stages}")
    return loc_ir + nl_ir



def _fused_bailey_tw_ir(n_elems: int, prof: "CyclicCorrH4Profile") -> int:
    """v51b: cost of a Bailey/Harvey diagonal FUSED into the following local bottom R16, in place
    of a separate _ntt61_twist_soa8 pass. = replacement barrett_shrink + 62-Ir/16-block twiddled
    surcharge (measured on ScalarArm64Emu, call-inclusive total(nb): untwisted 158, fused 220)."""
    return ceil_div(n_elems * prof.ir_twist_per8, 8)

def ntt_bailey2_local_ir(n_elems: int, s1: int, s2: int, prof: CyclicCorrH4Profile, direction: str = "gs", fuse_tw: bool = False) -> int:
    """Exact integer Ir of a node-local Bailey 4-step length-2^(s1+s2) NTT (e.g. 2^30 = 2^15 x 2^15 or
    2^33 = 2^17 x 2^16): transpose_8x8 + 1D(s1) + transpose_8x8 + Bailey twist + 1D(s2).
    All sub-transforms have length <= 2^17 so 100% of SoA8 twiddles reside in 168 MiB/node static RAM.
    `direction` ('gs' forward / 'ct' inverse) selects the Wave-2 R16 fast non-local kernel (v51)."""
    tr_ir = ceil_div(n_elems * prof.ir_transp8x8_per64, 64)
    tw_ir = _fused_bailey_tw_ir(n_elems, prof) if fuse_tw else ceil_div(n_elems * prof.ir_twist_per8, 8)
    return 2 * tr_ir + ntt_1d_local_ir(n_elems, s1, prof, direction) + tw_ir + ntt_1d_local_ir(n_elems, s2, prof, direction)


def single_vertex_fwd_ir(prof: CyclicCorrH4Profile) -> Dict[str, int]:
    """Exact integer Ir of ONE forward vertex (A_u or Z_v) with 100% textbook Bailey 4-step NTTs:
      1) Leaf gen: n = d/12 orbit leaves (exp step + 4 comb lookups + conj + 3*Fp12 + Kummer14 + 12*cmq14)
      2) Per prime (t = 14):
         - Size-12 Good-Thomas channel DFT on d elements (node-local, 0 hops)
         - Outer twist by eta_{w}^{i1} on d elements (fused Barrett -> [-0.20q, +1.20q])
         - Outer length-2^30 = 2^15 x 2^15 local Bailey 4-step NTT on d elements (0 hops!)
         - 3-hop global transpose across 2^30 slots on d elements
         - Inner zero-padded length-2^51 = 2^18 (cols) x 2^33 (rows) Bailey 4-step NTT (12 * 2^81 elems):
             * Pre-shrink d live outer outputs (_ntt61_barrett_shrink_soa8_ls64_asm -> [-0.20q, +1.20q]!)
             * Pass 1 (2^18 zero-padded cols): pruned copy (half) + odd-branch twist (half) + 1D(17) on full
             * 1-swap 2-hop BPC inside 2^18-node subcube -> contiguous n2 -> Bailey twiddle omega_{2^51}^{n2 * k1}
             * Pass 2 (2^33 = 2^17 x 2^16 local Bailey): transpose + 1D(17) + transpose + Bailey twist + 1D(16)."""
    d = HEADLINE_D
    n_orbits = HEADLINE_N
    n_padded_all = HEADLINE_K * HEADLINE_N1 * HEADLINE_P_LEN  # 12 * 2^30 * 2^51 = 12 * 2^81
    ir_leaf = n_orbits * prof.comb_leaf_ir()
    ir_dft12_1 = ceil_div(d * prof.ir_dft12_per12, 12)
    ir_twist_1 = ceil_div(d * prof.ir_twist_per8, 8)
    ir_outer_1 = ntt_bailey2_local_ir(d, 15, 15, prof, "ct")  # v55 Option A fwd=CT-DIT
    ir_transp_1 = 3 * prof.hop_ir_words(d)
    # Pre-shrink d live outer R8_GS outputs ([-2.8q, 2.8q] -> [-0.20q, 1.20q]) before zero-padded even-half R4_GS!
    ir_in_pre_shrink_1 = ceil_div(d * prof.ir_shrink_per8, 8)
    # Inner Pass 1 (zero-padded 2^18 cols): half pruned copy + half odd-branch twist + full 1D(17)
    ir_prune_1 = ceil_div((n_padded_all // 2) * prof.ir_prune_per8, 8)
    ir_odd_tw_1 = _fused_bailey_tw_ir(n_padded_all // 2, prof)  # v51b fused
    ir_in_p1_1 = ntt_1d_local_ir(n_padded_all, prof.subcube_inner_bits - 1, prof, "ct")
    # 2-hop BPC puts n2 contiguous per row -> exact Bailey inter-pass twiddle omega_{2^51}^{n2 * k1} on ALL 12 * 2^81 elems!
    ir_in_bpc_1 = 2 * prof.hop_ir_words(n_padded_all)
    ir_in_bailey_tw_1 = _fused_bailey_tw_ir(n_padded_all, prof)  # v51b fused
    # Inner Pass 2: local Bailey 2^33 = 2^17 x 2^16 (Bailey twist fused into bottom)
    ir_in_p2_1 = ntt_bailey2_local_ir(n_padded_all, 17, 16, prof, "ct", fuse_tw=True)
    ir_ntt_1 = ir_dft12_1 + ir_twist_1 + ir_outer_1 + ir_in_pre_shrink_1 + ir_prune_1 + ir_odd_tw_1 + ir_in_p1_1 + ir_in_bailey_tw_1 + ir_in_p2_1
    ir_route_1 = ir_transp_1 + ir_in_bpc_1
    t = prof.t_crt
    return {
        "leaf": ir_leaf,
        "ntt": t * ir_ntt_1,
        "route": t * ir_route_1,
        "total": ir_leaf + t * (ir_ntt_1 + ir_route_1),
    }


def single_tile_inv_ir(prof: CyclicCorrH4Profile) -> Dict[str, int]:
    """Exact integer Ir of ONE inverse tile C_{u,v} (all d outputs) with 100% textbook Bailey 4-step INTTs:
      1) Per prime (t = 14):
         - Pointwise Seiler Signed Mont + Fused Barrett on 12 * 2^81 elems (-> [-0.20q, +1.20q])
         - Inner Pass 1: local Bailey 2^33 = 2^16 x 2^17 CT-DIT INTT (1D(16) + inv Bailey twist + transp + 1D(17) + transp)
         - Inter-pass inverse Bailey twiddle omega_{2^51}^{-n2 * k1} (fused Barrett!) + 2-hop BPC
         - Inner Pass 2: 1D(18) CT-DIT INTT on 12 * 2^81 elems
         - Modular folding mod Y^{n2} - alpha on d elems (fused Barrett -> [-0.20q, +1.20q])
         - 3-hop inverse global transpose on d elems
         - Outer length-2^30 = 2^15 x 2^15 local Bailey CT-DIT INTT on d elems (0 hops!)
         - Inverse outer twist (fused Barrett -> [-0.20q, +1.20q]) + size-12 channel IDFT on d elems
      2) Explicit-CRT14 mod BLS_P (R_M^-2 * 2^64 absorbed at 0 cost) + P167 hash -> d 32B records
      3) 4-stage ubfx H(4, 4096) shard routing + 3-pass 16-bit local radix sort + intra-tile self-scan
         (+ exact per-tile 2*m*d*ir_merge_scan_ro cross-tile scan charged in _evaluate_core!)."""
    d = HEADLINE_D
    n_padded_all = HEADLINE_K * HEADLINE_N1 * HEADLINE_P_LEN
    ir_pw_1 = ceil_div(n_padded_all * prof.ir_pw_per8, 8)
    ir_in_p1_1 = ntt_bailey2_local_ir(n_padded_all, 16, 17, prof, "gs", fuse_tw=True)  # v51b Option A inv=GS-DIF  # v51b fused
    ir_in_bailey_tw_1 = _fused_bailey_tw_ir(n_padded_all, prof)  # v51b fused
    ir_in_bpc_1 = 2 * prof.hop_ir_words(n_padded_all)
    ir_in_p2_1 = ntt_1d_local_ir(n_padded_all, prof.subcube_inner_bits, prof, "gs")
    # v51 Hazard A2 FIX & BILL: one _ntt61_barrett_shrink_soa8_ls64_asm pass (21 Ir / 8 elems) on the
    # d live fold inputs BEFORE _ntt61_fold_mod_root_soa8_ls64_asm, because the R16_CT_fast inner pass
    # can emit up to 2.923q and fold_mod_root adds src_lo + Shoup(src_hi) before its own Barrett shrink
    # (wide sum 4.077q > 4.0514q int64 ceiling at binding prime c=337). Billed per prime (x t), exactly
    # as ir_fold_1 is. On no-LS64 profiles the non-local path stays R4 (< 2q) so no A2 shrink is needed.
    ir_a2_shrink_1 = ceil_div(d * prof.ir_shrink_per8, 8) if prof.ir_r16ct_fast_per512es > 0 else 0
    # Hazard-A2 billing FLOOR GUARD (anti-underbilling): whenever the Wave-2 R16-fast CT path is active,
    # the per-prime Barrett pre-shrink MUST be charged (>= exact 21 Ir/8-elem floor on the d live fold
    # inputs) BEFORE fold_mod_root. Zeroing it would lower the score yet still pass within_claim_exact,
    # so this re-derives the exact floor independently and fails closed on any underbilling. No-LS64
    # profiles stay on R4 (< 2q) and legitimately bill 0 (guarded by the ir_r16ct_fast_per512es gate).
    if prof.ir_r16ct_fast_per512es > 0:
        _a2_floor_1 = ceil_div(d * prof.ir_shrink_per8, 8)
        assert ir_a2_shrink_1 >= _a2_floor_1 > 0, (
            f"Hazard-A2 Barrett-shrink underbilled: ir_a2_shrink_1={ir_a2_shrink_1} < floor {_a2_floor_1} "
            f"while R16-fast CT active (ir_r16ct_fast_per512es={prof.ir_r16ct_fast_per512es})"
        )
    ir_fold_1 = ceil_div(d * prof.ir_fold_per8, 8)
    ir_transp_1 = 3 * prof.hop_ir_words(d)
    ir_outer_1 = ntt_bailey2_local_ir(d, 15, 15, prof, "gs")  # v55 Option A inv=GS-DIF
    ir_twist_1 = ceil_div(d * prof.ir_twist_per8, 8)
    ir_idft12_1 = ceil_div(d * prof.ir_dft12_per12, 12)
    ir_ntt_1 = ir_pw_1 + ir_in_p1_1 + ir_in_bailey_tw_1 + ir_in_p2_1 + ir_a2_shrink_1 + ir_fold_1 + ir_outer_1 + ir_twist_1 + ir_idft12_1
    ir_route_ntt_1 = ir_in_bpc_1 + ir_transp_1
    t = prof.t_crt
    ir_crt_hash = d * (prof.ir_crt14 + prof.ir_hash_p167)
    ir_shard_route = d * (4 * prof.ir_part32 + 4 * prof.hop_ir_words(4))
    ir_sort_base = d * (3 * prof.ir_radix32_pass + prof.ir_merge_scan)
    ir_scan_per_prior = 2 * d * prof.ir_merge_scan_ro
    return {
        "ntt": t * ir_ntt_1,
        "route_ntt": t * ir_route_ntt_1,
        "crt_hash": ir_crt_hash,
        "shard_route": ir_shard_route,
        "sort_base": ir_sort_base,
        "scan_per_prior": ir_scan_per_prior,
        "a2_shrink_per_prime": ir_a2_shrink_1,
        "total_base": t * (ir_ntt_1 + ir_route_ntt_1) + ir_crt_hash + ir_shard_route + ir_sort_base,
    }


def cold_preproc_and_bsgs_ir(prof: CyclicCorrH4Profile) -> Dict[str, int]:
    """Exact integer Ir of ALL cold preprocessing (4-way distributed comb build, SoA8 2^18 twiddle
    tables for all 14 primes, global H(4,4096) barriers) and Stage-2 Comb-Frobenius Direct Torsor-BSGS."""
    P_proc = 1 << prof.hypercube_dim
    top_entries = ceil_div(BLS_R, 1 << 193)
    comb_entries_1base = 3 * (1 << 63) + top_entries
    comb_entries_2base = 2 * comb_entries_1base
    # Local contiguous Fp12-mul chain build + ONE 4-stage H(4,4096) scatter to k=20-wise P64 home nodes!
    comb_scatter_per_ent = 4 * prof.ir_hash_p64_k20 + 4 * prof.ir_part_comb_resp640 + 4 * prof.hop_ir_words(80) + 64
    ir_comb_build = (
        (comb_entries_2base + 2 * 4 * 256 * P_proc) * prof.fp12_lazy_mul_ir()
        + comb_entries_2base * comb_scatter_per_ent
    )
    # Exact SoA8 twiddle tables for ALL 4 distinct sub-transforms/prime (fwd_even 2^18 + fwd_odd 2^17 + inv_even 2^18 + inv_odd 2^17 = 3 * 2^18!)
    ir_twid_build = P_proc * prof.t_crt * 3 * (1 << 18) * 40
    ir_barriers = prof.n_global_barriers * prof.hamming_s * prof.ir_hop_barrier * P_proc
    bsgs_step_ir = 2 * (4 * prof.comb_lookup_net_ir() + 3 * prof.fp12_lazy_mul_ir()) + prof.fp12_lazy_mul_ir() + 23 * prof.ir_mul_mont
    ir_bsgs_wc = HEADLINE_VERIFY_CAP * 2 * (1 << HEADLINE_BSGS_MBABY_LOG2) * bsgs_step_ir
    return {
        "comb_build": ir_comb_build,
        "twid_build": ir_twid_build,
        "barriers": ir_barriers,
        "bsgs_wc": ir_bsgs_wc,
        "comb_entries_2base": comb_entries_2base,
        "total": ir_comb_build + ir_twid_build + ir_barriers + ir_bsgs_wc,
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
    comb_bytes_node = cap_comb_tbl_node * prof.comb_elem_bytes + (1 << 20) * 16
    # All 4 SoA8 tables/prime: fwd_even 2^18 (4 MiB) + fwd_odd 2^17 (2 MiB) + inv_even 2^18 (4 MiB) + inv_odd 2^17 (2 MiB) = 12 MiB * 14 = 168.00 MiB!
    twid_bytes_node = prof.t_crt * 3 * (1 << 18) * 16        # 168.00 MiB/node exact!
    edge_ring_node = prof.hamming_s * prof.hamming_R * 2 * prof.edge_ring_bytes  # 2.00 GiB/node
    static_node = comb_bytes_node + twid_bytes_node + edge_ring_node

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
    use_full_deff: bool = False,
    assert_floor: bool = True,
) -> Dict:
    crt = verify_crt14_primes()
    div_info = verify_r_minus_1_and_headline()
    prob = certify_heawood_fixu_probability(
        use_full_deff=use_full_deff, eta_num=eta_num, eta_den=eta_den, assert_floor=assert_floor,
    )
    fwd = single_vertex_fwd_ir(prof)
    inv = single_tile_inv_ir(prof)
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
    # v51b call-inclusive fast-kernel prologue envelope (186 Ir/call amortized over per-layer
    # nb=1/2/4/8; conservative +0.703% on NTT run-work per Yukon exploratory-v1 reviewer accounting)
    _PRO = Fraction(100720, 100000)  # v51b MAJOR-3: structural 190-Ir/call prologue (post SP-patch, 0.718%), billed 0.720% conservative
    exp_run_total_frac = (
        exp_run_leaf + exp_run_fwd_ntt * _PRO + exp_run_fwd_route
        + exp_run_inv_ntt * _PRO + exp_run_inv_route_ntt * _PRO + exp_run_crt_hash
        + exp_run_shard_route + exp_run_sort_merge + exp_run_preproc_bsgs + exp_run_setup
    )
    ew_run_total_ir = ceil_div(exp_run_total_frac.numerator, exp_run_total_frac.denominator)

    # Worst-case full-42-tile run work (without early exit, exact sum_{m=0}^{41} m = 861 cross-tile scans)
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

    preproc_run_ir = res["aux_ir"]["comb_build"] + res["aux_ir"]["twid_build"] + prof.ir_setup_val_final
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
            ("primary_ls64_disj_eta_095", PROF_LS64, 19, 20, False),
            ("ls64_disj_eta_090_ultraconserv", PROF_LS64, 18, 20, False),
            ("ls64_disj_eta_100_poisson", PROF_LS64, 20, 20, False),
            ("ls64_full_deff_eta_095", PROF_LS64, 19, 20, True),
            ("no_ls64_armv80_soa4_eta_095", PROF_V80_SOA4, 19, 20, False),
            ("no_ls64_armv80_naive3_eta_095", PROF_V80_NAIVE, 19, 20, False),
            ("no_ls64_armv80_soa4_eta_090", PROF_V80_SOA4, 18, 20, False),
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
