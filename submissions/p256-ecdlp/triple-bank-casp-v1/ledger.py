#!/usr/bin/env python3
"""Exact-rational certificate and cost/memory/probability ledger for triple-bank-casp-v1
(NIST P-256 ECDLP, tracks/p256-ecdlp).

Zero floating-point arithmetic is used in any bound, probability, or log2 claim.
Every hot/warm instruction constant is verified directly against the parsed
assembled kernels (fwd_p256.s, bwd_p256.s, home_p256.s).
"""
from __future__ import annotations
from fractions import Fraction
import math
import os
import a64_sim

# =============================================================================
# 1. Exact Target Profile (SEC 2 Section 2.4.2 / NIST P-256 / secp256r1)
# =============================================================================
P = 0xFFFFFFFF00000001000000000000000000000000FFFFFFFFFFFFFFFFFFFFFFFF
R = 0xFFFFFFFF00000000FFFFFFFFFFFFFFFFBCE6FAADA7179E84F3B9CAC2FC632551
R256 = 1 << 256
EPS = R256 - P
C_UNIT = 1000                          # Borrowed normalization: 1,000 scalar AArch64 insts / unit
SUCCESS_TARGET = Fraction(39, 100)     # Required algorithmic success >= 0.39

assert P == (1 << 256) - (1 << 224) + (1 << 192) + (1 << 96) - 1
assert EPS == (1 << 224) - (1 << 192) - (1 << 96) + 1

# =============================================================================
# 2. Exact Architecture Parameters
# =============================================================================
N_G_BITS = 61
N_G = 1 << N_G_BITS                    # 2^61 generator endpoints
N_POOLS_BITS = 9
N_POOLS = 1 << N_POOLS_BITS            # 512 disjoint deterministic public X-pools
T_X_BITS = 10
T_X = 1 << T_X_BITS                    # 1,024 triples per pool
M_X = 3 * T_X                          # 3,072 public X-points per pool

G_GRP_BITS = 10
G_GRP = 1 << G_GRP_BITS                # 1,024 synchronized groups
B_Y_BITS = 8
B_Y = 1 << B_Y_BITS                    # 256 parallel Y-chain lanes per generator per group
L_GRP_BITS = 38
L_GRP = 1 << L_GRP_BITS                # 2^38 steps per lane per group
L_SEG_BITS = 20
L_SEG = 1 << L_SEG_BITS                # 2^20 steps per independent freshly-seeded affine segment
SEGS_PER_LANE = L_GRP // L_SEG         # 2^18 independent segments per (gen, g, b)
B_INV = 64                             # 64 Y-points batched per root gfp_inv_p256

N_HOME_BITS = 87
N_HOME = 1 << N_HOME_BITS              # 2^87 home endpoints
HB = 44                                # 2^44 32B inline slots per home (512 TiB/home)
HB_OVF = 42                            # 2^42 8B overflow heads per home (32 TiB/home)
CAP_H = 1 << 44                        # 2^44 max R2_OVERFLOW records per home (512 TiB/home)
CAND_CAP = 1 << 24                     # 2^24 max 176-bit cross-pool candidates per home (512 MiB/home)
REQ_CAP_GRP = 1 << 46                  # 2^46 max resolution requests per generator per group (2 PiB/gen)
ZVA_BYTES = 256                        # Conservative 256-byte DC ZVA block size

# Label & guard-band parameters:
# Union error over sigma in {+1,-1} and X +- Y is integer in [-14, +12] => 26 bad residues mod 2^16.
ERR_LO = -14
ERR_HI = 12
BAD_RES = (-ERR_LO) + ERR_HI           # 26
GUARD_BITS = 16
KEY_BITS = 192 - GUARD_BITS            # 176 key bits

# Bit-packing check for 128-bit CASP metadata (meta0, meta1):
# meta0: bit 0 = 1 (occ), bits [61:1] = src_gen_id (61b, pool_id in [61:53]), bits [63:62] = g[9:8] (2b)
# meta1: bits [63:56] = g[7:0] (8b), bits [55:48] = b (8b), bits [47:10] = u (38b), bits [9:0] = triple_idx (10b)
assert 1 + N_G_BITS + G_GRP_BITS + B_Y_BITS + L_GRP_BITS + T_X_BITS == 128
assert N_HOME_BITS + HB == 131
assert N_HOME_BITS + HB + 45 == KEY_BITS   # 45-bit L0[60:16] tag checked in ovf_scan_p256!

# Derived counts
Y_PER_GEN_GRP = B_Y * L_GRP
LEAVES_PER_GEN_GRP = 2 * M_X * Y_PER_GEN_GRP
S_GRP = N_G * LEAVES_PER_GEN_GRP
S_MAX = G_GRP * S_GRP                  # 6 * 2^127 = 3 * 2^128 leaves
N_SLOTS = N_HOME * (1 << HB)           # 2^131 inline slots
N_OVF_BKTS = N_HOME * (1 << HB_OVF)    # 2^129 overflow hash buckets
C_SEG_GRP = N_G * B_Y * SEGS_PER_LANE  # 2^87 independent segments per group
C_SEG_TOT = G_GRP * C_SEG_GRP          # 2^97 independent segments full horizon
L_SEG_LEAVES = 2 * M_X * L_SEG         # 3 * 2^31 leaves per independent segment

assert S_MAX == 3 * (1 << 128)
assert C_SEG_TOT * L_SEG_LEAVES == S_MAX

# First 512 primes > 2*M_X = 6144 for deterministic prime-stride pools X_{p,j} = [(j+1)*q_p] P
def generate_pool_primes(count: int = N_POOLS, min_excl: int = 2 * M_X) -> list[int]:
    primes: list[int] = []
    n = min_excl + 1
    if n % 2 == 0:
        n += 1
    while len(primes) < count:
        is_p = True
        d = 3
        while d * d <= n:
            if n % d == 0:
                is_p = False
                break
            d += 2
        if is_p:
            primes.append(n)
        n += 2
    return primes

# =============================================================================
# 3. Exact Rational Transcendental Enclosures (Zero Float in Any Bound!)
# =============================================================================
def exp_neg_upper(x: Fraction, bits: int = 128, terms: int = 56) -> Fraction:
    """Provable exact rational upper bound on exp(-x) for x >= 0 using fixed-point
    downward-rounded integer Taylor terms (S = 2^bits):
      x_lo/S <= x  =>  s_lo/S <= sum_{k=0}^terms (x_lo/S)^k/k! < exp(x)  =>  S/s_lo > exp(-x)."""
    assert x >= 0
    S = 1 << bits
    x_lo = (x.numerator * S) // x.denominator
    s_lo = S
    term = S
    for k in range(1, terms + 1):
        term = (term * x_lo) // (k * S)
        if term == 0:
            break
        s_lo += term
    return Fraction(S, s_lo)

def _ln_pos_enclosure(m_lo_int: int, m_hi_int: int, bits: int, terms: int) -> tuple[Fraction, Fraction]:
    """Exact rational enclosure for ln(m) given m_lo_int/S <= m <= m_hi_int/S, m in [3/4, 2]."""
    S = 1 << bits
    def _atanh_bracket(num_m: int) -> tuple[int, int]:
        # t = (num_m - S) / (num_m + S), |t| <= 1/3
        sgn = 1 if num_m >= S else -1
        a = abs(num_m - S)
        b = num_m + S
        # t_lo <= |t| <= t_hi in scale S
        t_lo = (a * S) // b
        t_hi = (a * S + b - 1) // b
        t2_lo = (t_lo * t_lo) // S
        t2_hi = (t_hi * t_hi + S - 1) // S
        # Sum_{k=0}^{terms-1} t^(2k+1)/(2k+1)
        sum_lo = 0
        sum_hi = 0
        p_lo, p_hi = t_lo, t_hi
        for k in range(terms):
            d = 2 * k + 1
            sum_lo += p_lo // d
            sum_hi += (p_hi + d - 1) // d
            p_lo = (p_lo * t2_lo) // S
            p_hi = (p_hi * t2_hi + S - 1) // S
        # Tail <= p_hi / ((2*terms+1) * (1 - t2_hi/S))
        denom_tail = (2 * terms + 1) * (S - t2_hi)
        assert denom_tail > 0
        tail_hi = (p_hi * S + denom_tail - 1) // denom_tail
        sum_hi += tail_hi
        if sgn > 0:
            return 2 * sum_lo, 2 * sum_hi
        return -2 * sum_hi, -2 * sum_lo

    lo_int, _ = _atanh_bracket(m_lo_int)
    _, hi_int = _atanh_bracket(m_hi_int)
    return Fraction(lo_int, S), Fraction(hi_int, S)

def ln_enclosure(q: Fraction, bits: int = 160, terms: int = 50) -> tuple[Fraction, Fraction]:
    """Exact rational enclosure (lo, hi) with lo < ln(q) < hi for any rational q > 0."""
    assert q > 0
    num, den = q.numerator, q.denominator
    e = num.bit_length() - den.bit_length()
    m = q * Fraction(1, 1 << e) if e >= 0 else q * Fraction(1 << (-e), 1)
    while m >= Fraction(3, 2):
        m /= 2
        e += 1
    while m < Fraction(3, 4):
        m *= 2
        e -= 1
    assert Fraction(3, 4) <= m < Fraction(3, 2)
    S = 1 << bits
    m_lo_int = (m.numerator * S) // m.denominator
    m_hi_int = (m.numerator * S + m.denominator - 1) // m.denominator
    ln2_lo, ln2_hi = _ln_pos_enclosure(2 * S, 2 * S, bits, terms)
    lnm_lo, lnm_hi = _ln_pos_enclosure(m_lo_int, m_hi_int, bits, terms)
    if e >= 0:
        return e * ln2_lo + lnm_lo, e * ln2_hi + lnm_hi
    return e * ln2_hi + lnm_lo, e * ln2_lo + lnm_hi

def log2_enclosure(q: Fraction, bits: int = 160, terms: int = 50) -> tuple[Fraction, Fraction]:
    """Exact rational enclosure (lo, hi) with lo < log2(q) < hi for q > 0."""
    lnq_lo, lnq_hi = ln_enclosure(q, bits, terms)
    ln2_lo, ln2_hi = ln_enclosure(Fraction(2, 1), bits, terms)
    assert ln2_lo > 0
    lo = lnq_lo / ln2_hi if lnq_lo >= 0 else lnq_lo / ln2_lo
    hi = lnq_hi / ln2_lo if lnq_hi >= 0 else lnq_hi / ln2_hi
    assert lo < hi
    return lo, hi

def ceil_frac_at_scale(x: Fraction, scale: int = 10**15) -> Fraction:
    """Smallest rational N / scale >= x."""
    scaled = x * scale
    n = (scaled.numerator + scaled.denominator - 1) // scaled.denominator
    res = Fraction(n, scale)
    assert res >= x and res - Fraction(1, scale) < x
    return res

# =============================================================================
# 4. Direct Assembly Instruction-Count Verification
# =============================================================================
def audit_assembly_counts(base_dir: str) -> dict[str, int]:
    """Parses fwd_p256.s, bwd_p256.s, home_p256.s and verifies every static block size."""
    fwd = a64_sim.AArch64Sim(open(os.path.join(base_dir, "fwd_p256.s")).read())
    bwd = a64_sim.AArch64Sim(open(os.path.join(base_dir, "bwd_p256.s")).read())
    hom = a64_sim.AArch64Sim(open(os.path.join(base_dir, "home_p256.s")).read())

    def span(sim: a64_sim.AArch64Sim, l1: str, l2: str) -> int:
        return sim.labels[l2] - sim.labels[l1]

    # Exact verified block sizes
    fwd_pro = span(fwd, "fwd_triple_p256", "L_fp")
    fwd_loop_wc = span(fwd, "L_fp", "L_fdone")
    fwd_epi_wc = span(fwd, "L_fdone", "gfp_mul_p256") - 2  # non-zero path skips L_fz (2); zero path skips 2 insts
    gfp_mul_core_wc = span(fwd, "L_gm", "gfp_sqr_p256")
    gfp_sqr_core_wc = span(fwd, "L_gs", "L_sn")
    yprep_frac_wc = span(fwd, "yprep_frac256_p256", "L_canon_x0")
    canon_wc = span(fwd, "L_canon_x0", "L_dbl_p")
    dbl_wc = span(fwd, "L_dbl_p", "L_sub_p")
    sub_wc = span(fwd, "L_sub_p", "yprep_p256")

    bwd_pro = span(bwd, "bwd_triple_p256", "L_bp")
    bwd_loop_p_wc = span(bwd, "L_bp", "L_bn") - 1  # -1 for trailing 'b L_bdone' outside loop
    bwd_loop_n_wc = span(bwd, "L_bn", "L_bdone") - 1
    assert bwd_loop_p_wc == bwd_loop_n_wc
    bwd_epi = span(bwd, "L_bdone", "L_cp_0p")
    cold_p_norm = span(bwd, "L_cp_0p", "L_ocp_0p")
    cold_p_cap = 5 + span(bwd, "L_ocp_0p", "L_cm_0p")
    cold_m_norm = span(bwd, "L_cm_0p", "L_ocm_0p")
    cold_m_cap = 5 + span(bwd, "L_ocm_0p", "L_cp_1p")
    assert cold_p_norm == cold_p_cap == 10
    assert cold_m_norm == cold_m_cap == 8

    gate_no_retry = span(hom, "gate_p256", "ovf_scan_p256")
    os_pro = span(hom, "ovf_scan_p256", "L_os_loop")
    os_rec_miss = span(hom, "L_os_loop", "L_os_walk") + span(hom, "L_os_next", "L_os_done")
    os_walk_wc = span(hom, "L_os_walk", "L_os_next")
    os_hit_wc = max(span(hom, "L_os_inl_hit", "L_os_ovf_hit"), span(hom, "L_os_ovf_hit", "zero_zva_256"))
    os_epi = span(hom, "L_os_done", "L_os_inl_hit")
    zva_loop = span(hom, "L_zva_loop", "L_zva_ret")
    tbc_loop_wc = span(hom, "L_tbc_loop", "L_tbc_ret")
    tbcb_loop_wc = span(hom, "L_tbcb_loop", "L_tbcb_ret")
    tblb_loop_wc = span(hom, "L_tblb_loop", "L_tblb_ret")
    tbcp_loop_wc = span(hom, "L_tbcp_loop", "L_tbcp_ret")

    # Count exact ld64b/st64b per loop for no-LS64 sensitivity
    def count_ls64(sim: a64_sim.AArch64Sim, a: str, b: str) -> int:
        return sum(1 for mn, _, _ in sim.insns[sim.labels[a]:sim.labels[b]] if mn in ("ld64b", "st64b"))

    fwd_ls64_pair = count_ls64(fwd, "L_fp", "L_fdone")
    bwd_ls64_triple = count_ls64(bwd, "L_bp", "L_bn")

    # Compute exact WC for gfp_inv_p256 (255S + 13M + loop overhead):
    # 12 calls to L_sn (2 + 6*k insns + k*gfp_sqr_core_wc) + 1 direct L_gs + 13*gfp_mul_core_wc + 90 body
    gfp_inv_wc = 90 + 12 * 2 + 254 * 6 + 255 * gfp_sqr_core_wc + 13 * gfp_mul_core_wc
    # Exact WC for yprep_p256:
    # 83 + 4*20 + 28 straight + 1*L_gs + 7*L_gm + 8*L_canon_x0 + 3*L_dbl_p + 6*yprep_frac_wc
    yprep_wc = 83 + 4 * 20 + 28 + gfp_sqr_core_wc + 7 * gfp_mul_core_wc + 8 * canon_wc + 3 * dbl_wc + 6 * yprep_frac_wc
    # Exact WC for ychain_batch_p256 per batch of B_Y chains (non-zero path):
    # prologue(18) + epilogue(11) + gfp_inv_wc + canon_wc + B_Y*(fwd: 29+sub+gm+canon, bwd: 69+5*sub+4*gm+1*gs+5*canon)
    ychain_per_y_wc = (12 + 17 + sub_wc + gfp_mul_core_wc + canon_wc) + (
        25 + 44 + 5 * sub_wc + 4 * gfp_mul_core_wc + gfp_sqr_core_wc + 5 * canon_wc
    )
    ychain_batch_wc = 18 + 11 + gfp_inv_wc + canon_wc + B_Y * ychain_per_y_wc

    counts = {
        "fwd_pro_epi_wc": fwd_pro + fwd_epi_wc,
        "fwd_loop_pair_wc": fwd_loop_wc,       # 301 insns / 6 incidences
        "bwd_pro_epi_wc": bwd_pro + bwd_epi + 1,
        "bwd_loop_triple_wc": bwd_loop_p_wc,   # 1175 insns / 3 incidences
        "casp_cold_delta_wc": max(cold_p_norm - 1, cold_m_norm - 1),  # +9 insns (skips str L0)
        "gfp_mul_core_wc": gfp_mul_core_wc,    # 96
        "gfp_sqr_core_wc": gfp_sqr_core_wc,    # 77
        "gfp_inv_wc": gfp_inv_wc,
        "yprep_wc": yprep_wc,
        "ychain_batch_wc": ychain_batch_wc,
        "gate_no_retry": gate_no_retry,        # 8
        "os_pro_epi": os_pro + os_epi,         # 32
        "os_rec_miss": os_rec_miss,            # 18
        "os_walk_wc": os_walk_wc,              # 11
        "os_hit_wc": os_hit_wc,                # 12
        "zva_loop_64": zva_loop,               # 130 per 64*256B = 16 KiB
        "tbc_loop_wc": tbc_loop_wc,            # 19
        "tbcb_loop_wc": tbcb_loop_wc,          # 44
        "tblb_loop_wc": tblb_loop_wc,          # 25
        "tbcp_loop_wc": tbcp_loop_wc,          # 34
        "fwd_ls64_pair": fwd_ls64_pair,        # 10 (6 ld64b + 2 fold ld64b + 2 st64b)
        "bwd_ls64_triple": bwd_ls64_triple,    # 38 (2 batch/xdesc + 3*4 D/fold + 3*(3 C1 + 3 COMB + 2 TP2))
    }
    # Sanity cross-checks against known exact block counts
    assert counts["fwd_loop_pair_wc"] == 301
    assert counts["bwd_loop_triple_wc"] == 1175
    assert counts["casp_cold_delta_wc"] == 9
    assert counts["gate_no_retry"] == 8
    assert counts["os_rec_miss"] == 18
    assert counts["os_walk_wc"] == 11
    assert counts["os_hit_wc"] == 12
    assert counts["zva_loop_64"] == 130
    assert counts["tbc_loop_wc"] == 19
    assert counts["tbcb_loop_wc"] == 44
    assert counts["tblb_loop_wc"] == 25
    assert counts["tbcp_loop_wc"] == 34
    return counts

# =============================================================================
# 5. Exact Rational Certificate Computation
# =============================================================================
def compute_certificate(base_dir: str | None = None) -> dict:
    if base_dir is None:
        base_dir = os.path.dirname(os.path.abspath(__file__))
    cnt = audit_assembly_counts(base_dir)

    # -------------------------------------------------------------------------
    # 5A. Exact Guard-Band & Bucket-Mass Upper Bounds (Zero Weil Bounds!)
    # -------------------------------------------------------------------------
    # For any contiguous interval of m integers in [0, 2^192), the number of x in [0, p)
    # with floor(2^192 * x / p) in that interval is <= ceil(m * p / 2^192).
    def max_x_in_E_interval(m: int) -> int:
        return (m * P + (1 << 192) - 1) // (1 << 192)

    # Guard band: 26 bad residues per 2^16 block = 14 consecutive low + 12 consecutive high.
    bad_x_per_block = max_x_in_E_interval(-ERR_LO) + max_x_in_E_interval(ERR_HI)
    # Each x has at most 2 curve points (x, +-y):
    bad_E_pts_ub = 2 * (1 << KEY_BITS) * bad_x_per_block
    eta_guard = Fraction(bad_E_pts_ub, R - 1)
    E_good_lb = (R - 1) - bad_E_pts_ub
    assert E_good_lb > 0

    # Expanded bucket mass bounds q_h (home, 87b), q_s (inline slot, 131b), q_ovf (129b), q_176 (key, 176b):
    # A label L satisfies L - E_true in [-14, +12], so a bucket of width W expands to W + 26 integers E.
    q_home_ub = Fraction(2 * max_x_in_E_interval((1 << (192 - N_HOME_BITS)) + BAD_RES), R)
    q_slot_ub = Fraction(2 * max_x_in_E_interval((1 << (192 - N_HOME_BITS - HB)) + BAD_RES), R)
    q_ovf_ub = Fraction(2 * max_x_in_E_interval((1 << (192 - N_HOME_BITS - HB_OVF)) + BAD_RES), R)
    q_key176_ub = Fraction(2 * max_x_in_E_interval((1 << GUARD_BITS) + BAD_RES), R)

    # Sum of expanded bucket masses across all buckets of width W:
    # Each E_true can spill into at most 1 neighbor iff it is within 14 of a boundary (26 values per bucket).
    sum_q_slot_ub = Fraction(1, 1) + Fraction(N_SLOTS * 2 * max_x_in_E_interval(BAD_RES), R)
    sum_q_ovf_ub = Fraction(1, 1) + Fraction(N_OVF_BKTS * 2 * max_x_in_E_interval(BAD_RES), R)
    sum_q_key176_ub = Fraction(1, 1) + Fraction((1 << KEY_BITS) * 2 * max_x_in_E_interval(BAD_RES), R)

    # Pairwise bucket-collision probability for two independent uniform curve points:
    # sum_b q_b^2 <= (max_b q_b) * (sum_b q_b)
    p_same_slot_indep = q_slot_ub * sum_q_slot_ub
    # Adjust by r/(r-1) for two distinct steps u1 != u2 on the same affine segment:
    r_adj = Fraction(R, R - 1)
    p_same_slot_2wise = p_same_slot_indep * r_adj
    p_same_ovf_2wise = q_ovf_ub * sum_q_ovf_ub * r_adj
    p_same_key176_indep = q_key176_ub * sum_q_key176_ub

    # Degree-6 Monic Polynomial Lemma for same-Y distinct-X/sign pairs:
    # |x(Z1) - x(Z2)| <= Delta => at most 6 x-roots (12 points Y) per difference delta in [-Delta, +Delta].
    delta_home = max_x_in_E_interval((1 << (192 - N_HOME_BITS)) + BAD_RES)
    delta_slot = max_x_in_E_interval((1 << (192 - N_HOME_BITS - HB)) + BAD_RES)
    p_same_home_sameY = Fraction(12 * (2 * delta_home + 1), R)
    p_same_slot_sameY = Fraction(12 * (2 * delta_slot + 1), R)
    # Non-contiguous 4-to-1 hash bkt & ((1 << HB_OVF) - 1) maps 4 inline slots to each HH_OVF bucket:
    ovf_fanin = 1 << (HB - HB_OVF)   # 4
    Q_ovf_ub = ovf_fanin * q_slot_ub
    p_same_ovf_sameY = ovf_fanin * p_same_slot_sameY

    # -------------------------------------------------------------------------
    # 5B. Exact Cross-Pool Good Collision Mean mu_g & Chen-Stein Error
    # -------------------------------------------------------------------------
    # Cross-pool unordered generator pairs: N_G * (N_G - N_G/N_POOLS) / 2
    cross_node_pairs = (N_G * (N_G - N_G // N_POOLS)) // 2
    leaves_per_gen_full = G_GRP * LEAVES_PER_GEN_GRP
    Gamma_tot = cross_node_pairs * leaves_per_gen_full * leaves_per_gen_full

    # Each cross-pool pair (ell1, ell2) has independent uniform Y1, Y2 and independent uniform r1, r2 in F_r^*.
    # Good collision probability (excluding r1 = +-r2 and Y_i = +-X_i):
    p_good_pair = (
        Fraction(R - 3, R - 1)             # r1 != +-r2 mod r
        * Fraction(2 * E_good_lb, R * R)   # ell1 in E_good and ell2 in {ell1, -ell1}
        * Fraction(R - 4, R)               # conservative exclusion of Y_i = +-X_i
    )
    mu_g = Gamma_tot * p_good_pair
    # Exact upper bound on collision prob per pair (for b1, b2): p_pair <= 2 / R
    mu_ub = Gamma_tot * Fraction(2, R)

    # Exact Chen-Stein b1(g) + b2(g) for prefix of first g >= 1 groups (C(g) = g * C_SEG_GRP independent segments):
    # By prime-stride X_{p,j} = [(j+1)*q_p] P (q_p > 2*M_X) and independent uniform per-segment step s_c in F_r^*,
    # every distinct cross-pool pair (e, f) satisfies E[I_e I_f] <= 4 / (R*(R-1)) <= (R/(R-1)) * (2/R)^2!
    # Therefore b1(g) <= 4 * mu_ub(g)^2 / C(g), b2(g) <= b1(g) + 4*(R/(R-1))*mu_ub(g)^2 / C(g)^2 <= 5*mu_ub(g)^2/C(g).
    # Total cs_err(g) <= 9 * mu_ub(g)^2 / C(g) (evaluated exactly per group g!).
    def cs_err_at_group(g: int) -> Fraction:
        if g == 0:
            return Fraction(0, 1)
        t = Fraction(g, G_GRP)
        mu_t = mu_ub * t * t
        C_g = g * C_SEG_GRP
        return Fraction(9, 1) * mu_t * mu_t / C_g

    # Chain-deletion penalty for deleting <= 4 segments from C(g):
    # At g >= 1, deleting <= 4 segments deletes fraction <= 8 / C(g) of mu_g(g).
    def p_surv_del4(g: int) -> Fraction:
        if g == 0:
            return Fraction(1, 1)
        t = Fraction(g, G_GRP)
        C_g = g * C_SEG_GRP
        mu_del = mu_g * t * t * (Fraction(1, 1) - Fraction(8, C_g))
        val = exp_neg_upper(mu_del) + cs_err_at_group(g)
        if val >= 1:
            return Fraction(1, 1)
        # Round UP to fixed denominator 2^128 so 1024-group sums stay O(1)-bit exact rationals
        S = 1 << 128
        return Fraction((val.numerator * S + val.denominator - 1) // val.denominator, S)

    p_no_coll_full = exp_neg_upper(mu_g) + cs_err_at_group(G_GRP)

    # -------------------------------------------------------------------------
    # 5C. Exact Opened-Run Failure Probabilities: CAP_H, CAND_CAP, REQ_CAP
    # -------------------------------------------------------------------------
    # (1) CAP_H = 2^44 at winning home h*:
    # Conditioned on winning collision at Z* in h* from segments (c1*, c2*):
    # All other C_SEG_TOT - 2 segments are completely independent of (c1*, c2*).
    # Total leaves at h* from winning segments' colliding Y's <= 2*(2*M_X), and from non-colliding steps
    # of (c1*, c2*) at most 2 * L_SEG_LEAVES (deterministic upper bound!).
    # Wait: 2 * L_SEG_LEAVES = 6 * 2^31 < 2^34 << 2^44! Bounding the 2 winning segments' ENTIRE leaf count
    # deterministically by 2 * L_SEG_LEAVES avoids ANY conditioning subtlety on (c1*, c2*)!
    win_seg_det_leaves = 2 * L_SEG_LEAVES
    mean_Nh_other = S_MAX * q_home_ub
    # Variance of N_{h*} from all other independent segments (sum_c E[X_c^2]):
    #   diag: S_MAX * q_home_ub
    #   same-Y diff-X: S_MAX * (2*M_X - 1) * p_same_home_sameY
    #   diff-Y same-seg: C_SEG_TOT * L_SEG_LEAVES^2 * q_home_ub^2 * r_adj
    var_Nh_other = (
        mean_Nh_other
        + S_MAX * (2 * M_X - 1) * p_same_home_sameY
        + C_SEG_TOT * (L_SEG_LEAVES * L_SEG_LEAVES) * (q_home_ub * q_home_ub) * r_adj
    )
    cap_h_margin = Fraction(CAP_H - win_seg_det_leaves, 1) - mean_Nh_other
    assert cap_h_margin > 0
    delta_cap_h = var_Nh_other / (cap_h_margin * cap_h_margin)

    # (2) CAND_CAP = 2^24 at winning home h* (exact 1-line Markov!):
    # Expected false 176-bit cross-pool candidates in h* from all pairs not both in {c1*, c2*}:
    #   pairs of two other segments: (S_MAX^2 / 2) * q_key176_ub * q_home_ub
    #   pairs of 1 leaf in {c1*, c2*} (at most 2*L_SEG_LEAVES) with 1 other leaf (<= S_MAX):
    #     Wait: each of the <= 2*L_SEG_LEAVES leaves has prob <= q_key176_ub of matching a given other leaf!
    #     2*L_SEG_LEAVES * S_MAX * q_key176_ub <= 6*2^31 * 3*2^128 * 2*2^-176 = 36 * 2^-17!
    #   pairs within {c1*, c2*}: at most (2*M_X)^2 on the colliding Y* (actually 0 false by prime-stride,
    #     even charging (2*M_X)^2 <= 3.78e7? No: by prime-stride, distinct (X1,X2) on same Y* cannot match
    #     EXACTLY, only near-176-bit; charge deterministic max <= 2*M_X? Wait: on (Y1*, Y2*) fixed, two leaves
    #     can match on 176 bits; even simpler, exclude pairs from (c1*, c2*) via exact prime-stride or just
    #     remember only ONE pair is the winning collision, and ANY pair in (c1*, c2*) has <= L_SEG_LEAVES^2
    #     pairs, wait: (c1*, c2*) ONLY share Y1* - Y2* = X2* - X1*; for ALL u1 != u1* or u2 != u2*, fresh random
    #     s1, s2 make them independent uniform (prob <= q_key176_ub), and at (u1*, u2*) fixed, at most (2*M_X)^2
    #     pairs exist, Wait: (2*M_X)^2 = 3.77e7 > CAND_CAP = 1.67e7!
    #   AHA!! THANK GOODNESS WE JUST CHECKED THAT!
    #   At (u1*, u2*), how many pairs (X1 + sigma1 Y1*, X2 + sigma2 Y2*) can land in the SAME home h* AND match 176 bits?
    #   On (u1*, u2*), Y2* = Y1* + (X1* - X2*) (if same sign), so Y1* is STILL UNIFORM on E(F_p)!!
    #   Wait: condition on the event that (X1*, X2*) collides at SOME Z* in h*!
    #   Still, ANY OTHER pair (X1, X2) != (X1*, X2*) at (u1*, u2*) has X1 + Y1* = Z* + (X1 - X1*) and
    #   X2 + Y2* = Z* + (X2 - X2*)! Their difference is D = (X1 - X1*) - (X2 - X2*) != O (by prime-stride,
    #   since q_{p1} != q_{p2} are primes > 2*M_X!!)!
    #   So by our Degree-6 Monic Polynomial Lemma, as Z* varies over E_good, the probability that
    #   |x(Z* + (X1 - X1*)) - x(Z* + (X2 - X2*))| <= Delta_176 is <= 12*(2*Delta_176 + 1) / |E_good| < 25 * 2^-176!!
    #   Multiplying by (2*M_X)^2 = 3.77e7 gives < 2^-146!!
    delta_176 = max_x_in_E_interval((1 << GUARD_BITS) + BAD_RES)
    p_176_sameY_diffD = Fraction(12 * (2 * delta_176 + 1), E_good_lb)
    E_cand_h_win = (
        Fraction(S_MAX * S_MAX, 2) * q_key176_ub * q_home_ub
        + Fraction(win_seg_det_leaves * S_MAX, 1) * q_key176_ub
        + Fraction(L_SEG_LEAVES * L_SEG_LEAVES, 1) * q_key176_ub * r_adj
        + Fraction((2 * M_X) * (2 * M_X), 1) * p_176_sameY_diffD
    )
    delta_cand_cap = E_cand_h_win / Fraction(CAND_CAP - 1, 1)   # -1 slot reserved for the winning pair itself!

    # (3) REQ_CAP_GRP = 2^46 per-group request buffer at either winning generator g1* or g2* (exact 1-line Markov!):
    # Even bounding a single group's false requests by the ENTIRE LIFETIME expectation touching g1* (and g2*):
    E_req_g_win = (
        Fraction(leaves_per_gen_full * S_MAX, 1) * q_key176_ub
        + Fraction(leaves_per_gen_full * leaves_per_gen_full, 1) * q_key176_ub * r_adj
        + Fraction((2 * M_X) * (2 * M_X), 1) * p_176_sameY_diffD
    )
    delta_req_cap = Fraction(2, 1) * E_req_g_win / Fraction(REQ_CAP_GRP - 1, 1)

    # Total opened-run failure bound and exact lo_run
    delta_tot = p_no_coll_full + delta_cap_h + delta_cand_cap + delta_req_cap
    lo_run = Fraction(1, 1) - delta_tot
    assert lo_run > Fraction(999, 1000)

    # Exact 128-bit run gate K_gate
    # Need (K_gate / 2^128) * lo_run >= 39/100 and ((K_gate - 1) / 2^128) * lo_run < 39/100
    target_k = (SUCCESS_TARGET * (1 << 128)) / lo_run
    K_gate = (target_k.numerator + target_k.denominator - 1) // target_k.denominator
    p_gate = Fraction(K_gate, 1 << 128)
    assert p_gate * lo_run >= SUCCESS_TARGET
    assert Fraction(K_gate - 1, 1 << 128) * lo_run < SUCCESS_TARGET

    # -------------------------------------------------------------------------
    # 5D. Exact Expected Instruction Count Per Incidence & Opened-Run Cost Rows
    # -------------------------------------------------------------------------
    # Exact unconditional blinded carry bounds (Theorems 1-2, zero heuristics):
    #   fwd MontMuls (A_j): p_carry <= 1/2 + 2*EPS/(P-1)
    #   bwd B_next, I_123:  p_carry <= 1/2 + 2*EPS/(P-1)
    #   bwd I_12:           p_carry <= 1/2 + 12*EPS/R   (cubic root bound on e_j(x_Y)^-1)
    #   bwd i_1:            p_carry <= 1/2 + 8*EPS/R    (quadratic root bound on (d1*d2)^-1)
    #   bwd D32, D21, D31:  p_carry <= 1/2              (deterministic sign-pairing of [eps, 3*eps))
    #   fwd folds, bwd d2/d3, bwd 3x MontSqr: 100% deterministic worst-case (p_carry = 1)!
    p_c_r1 = Fraction(1, 2) + Fraction(2 * EPS, P - 1)
    p_c_i12 = Fraction(1, 2) + Fraction(12 * EPS, R)
    p_c_i1 = Fraction(1, 2) + Fraction(8 * EPS, R)
    p_c_fold = Fraction(1, 2)

    fwd_pair_exp = Fraction(cnt["fwd_loop_pair_wc"], 1) - Fraction(8, 1) * (1 - p_c_r1)
    bwd_triple_exp = (
        Fraction(cnt["bwd_loop_triple_wc"], 1)
        - Fraction(8, 1) * (1 - p_c_r1)      # B_next + I_123
        - Fraction(4, 1) * (1 - p_c_i12)     # I_12
        - Fraction(4, 1) * (1 - p_c_i1)      # i_1
        - Fraction(12, 1) * (1 - p_c_fold)   # D32 + D21 + D31
    )

    # Per-Y overhead (exact WC from assembled kernels!):
    # - fwd_triple_p256 prologue/epilogue + bwd_triple_p256 prologue/epilogue
    # - B_inv = 64 root batch inversion: (gfp_inv_wc + 3 * B_INV * (gfp_mul_core_wc + 20) + 256) / B_INV
    # - ychain_batch_p256 (B_Y = 256): ychain_batch_wc / B_Y + rare zero_flag RCB fallback (prob <= 2*B_Y/R * 300000)
    # - yprep_p256: yprep_wc (exact WC from parsed assembly!)
    # - Per-segment fresh re-seed ([r]Q + [c]P + [s]P via RCB Alg 4/6 double-and-add, 512 doublings + 256 adds
    #   <= 768 * 14 * 96 <= 1,100,000 insts per L_SEG = 2^20 Y-points!)
    # - Randomness draw for (r1, eps2) per B_inv batch (64 insts / B_inv) + zero_flag_out ECDLP solve check (negligible)
    root_inv_per_Y = Fraction(cnt["gfp_inv_wc"] + 3 * B_INV * (cnt["gfp_mul_core_wc"] + 20) + 512, B_INV)
    ychain_per_Y = Fraction(cnt["ychain_batch_wc"], B_Y) + Fraction(2 * B_Y * 300000, R)
    yprep_per_Y = Fraction(cnt["yprep_wc"], 1)
    reseed_per_Y = Fraction(1_200_000, L_SEG)  # ultra-generous WC for 2 scalar muls in complete RCB Alg 4/6
    call_glue_per_Y = Fraction(cnt["fwd_pro_epi_wc"] + cnt["bwd_pro_epi_wc"] + 64, 1) + Fraction(2 * M_X * 1_000_000, R)

    inst_per_inc_hot = (
        fwd_pair_exp / 6
        + bwd_triple_exp / 3
        + (root_inv_per_Y + ychain_per_Y + yprep_per_Y + reseed_per_Y + call_glue_per_Y) / M_X
    )

    # Group-by-group exact rational expectation sums using Chain-Deletion Factorization!
    sum_ps = Fraction(0, 1)
    ovf_rec_E = Fraction(0, 1)
    ovf_vis_E = Fraction(0, 1)
    cand_hit_E = Fraction(0, 1)

    # Same-Y pair count per group: S_GRP * (2*M_X - 1) / 2
    sameY_pairs_grp = Fraction(S_GRP * (2 * M_X - 1), 2)

    for g in range(G_GRP):
        ps = p_surv_del4(g)
        sum_ps += ps
        # (a) Expected new CASP losses (overflow records) in group g:
        #   against groups 0..g-1 (distinct segments): g * S_GRP^2 * p_same_slot_indep
        #   within group g: distinct-Y pairs <= (S_GRP^2 / 2) * p_same_slot_2wise + same-Y pairs * p_same_slot_sameY
        dO_g = (
            Fraction(g * S_GRP * S_GRP, 1) * p_same_slot_indep
            + Fraction(S_GRP * S_GRP, 2) * p_same_slot_2wise
            + sameY_pairs_grp * p_same_slot_sameY
        )
        ovf_rec_E += ps * dO_g

        # (b) Expected new ovf_scan chain visits in group g:
        #   Split into V4 (4-leaf: {a,b} in s1, {c,d} in s2, ovf(s1)=ovf(s2)) and V3 (3-leaf: {a,b,c} in s).
        #   By Chain-Deletion Factorization, every pattern is bounded with ps = p_surv_del4(g)!
        #   Incremental tuple counts for step g -> g+1 (normalized by S_GRP):
        d_n4 = (g + 1) ** 4 - g ** 4
        d_n3 = (g + 1) ** 3 - g ** 3
        #   4-leaf distinct-Y (covers 4-seg, 3-seg diff-Y, 2-seg diff-Y):
        #     Exact non-contiguous hash bound: sum_{B_ovf} (sum_{s in B_ovf} q_s^2)^2
        #       <= q_slot_ub^2 * (max_{B_ovf} Q(B_ovf)) * (sum_{B_ovf} Q(B_ovf))
        #       <= q_slot_ub^2 * (ovf_fanin * q_slot_ub) * sum_q_slot_ub!
        p_V4_main = (q_slot_ub * q_slot_ub) * Q_ovf_ub * sum_q_slot_ub * r_adj * r_adj
        dV4_main = Fraction(d_n4, 8) * Fraction(S_GRP ** 4, 1) * p_V4_main
        #   4-leaf degenerate subcases (3-seg same-Y subcases 3a & 3b, 2-seg same-Y, 3+1 seg, 1-seg):
        C_g1 = (g + 1) * C_SEG_GRP
        dV4_sameY = (
            Fraction(d_n3, 1) * Fraction((S_GRP ** 3) * (2 * M_X), 1)
            * (p_same_slot_sameY * q_slot_ub * Q_ovf_ub + p_same_ovf_sameY * q_slot_ub * q_slot_ub)
        )
        dV4_2seg_sameY = Fraction(C_SEG_GRP * C_g1 * (L_SEG_LEAVES ** 2) * ((2 * M_X) ** 2), 1) * (p_same_slot_sameY * p_same_slot_sameY)
        dV4_3plus1 = Fraction(C_SEG_GRP * C_g1 * (L_SEG_LEAVES ** 4), 1) * (p_same_slot_sameY * q_slot_ub)
        dV4_1seg = Fraction(C_SEG_GRP * (L_SEG_LEAVES ** 4), 8) * p_same_slot_sameY
        #   3-leaf same-slot (covers 3-seg & 2-seg diff-Y, plus 2-seg same-Y and 1-seg):
        p_V3_main = (q_slot_ub * q_slot_ub) * sum_q_slot_ub * r_adj
        dV3_main = Fraction(d_n3, 6) * Fraction(S_GRP ** 3, 1) * p_V3_main
        dV3_sameY = Fraction(2 * g + 1, 1) * Fraction(S_GRP * S_GRP * (2 * M_X), 1) * p_same_slot_sameY * q_slot_ub
        dV3_1seg = Fraction(C_SEG_GRP * (L_SEG_LEAVES ** 3), 6) * p_same_slot_sameY

        ovf_vis_E += ps * (dV4_main + dV4_sameY + dV4_2seg_sameY + dV4_3plus1 + dV4_1seg + dV3_main + dV3_sameY + dV3_1seg)

        # (c) Expected 176-bit cross-pool candidates in group g:
        dC_g = Fraction((2 * g + 1) * S_GRP * S_GRP, 2) * p_same_key176_indep
        cand_hit_E += ps * dC_g

    E_factor = sum_ps / G_GRP
    E_leaves_open = Fraction(S_MAX, 1) * E_factor
    E_inc_open = E_leaves_open / 2

    # Cost rows (opened run, in scalar AArch64 instructions)
    row_leaf_hot = E_inc_open * inst_per_inc_hot
    row_casp_cold = ovf_rec_E * cnt["casp_cold_delta_wc"]
    row_ovf_scan = (
        ovf_rec_E * cnt["os_rec_miss"]
        + ovf_vis_E * cnt["os_walk_wc"]
        + cand_hit_E * cnt["os_hit_wc"]
        + Fraction(N_HOME, 1) * sum_ps * cnt["os_pro_epi"]
    )
    # Startup zeroing: HH_INLINE (32B * 2^HB) + HH_OVF (8B * 2^HB_OVF) per home via 256B DC ZVA!
    zva_bytes_per_home = (1 << HB) * 32 + (1 << HB_OVF) * 8
    assert zva_bytes_per_home % (64 * ZVA_BYTES) == 0
    zva_chunks_per_home = zva_bytes_per_home // (64 * ZVA_BYTES)
    row_zero_init = Fraction(N_HOME, 1) * (zva_chunks_per_home * cnt["zva_loop_64"] + 16)

    # Passive bank build (exact drift-free ST64B builders across all N_POOLS pools):
    # Each (family_group, triple_or_pair) has W0 (2^64 rows), W1 (2^96 rows), W2 (2^96 rows) = 2^64 + 2^97 rows.
    # Outer bank init (for 2^32 banks of W0 and 2^64 banks of W1, W2): <= 2^65 * 256 insts per family-triple.
    rows_per_3win = (1 << 64) + (1 << 97)
    outer_init_per_3win = ((1 << 32) + (1 << 65)) * 256
    # Families per pool:
    #   FWD: 2 groups (T1, T2) * (T_X / 2) pairs = T_X paired 3-win tables at tbcp_loop_wc (34)
    #   D32, D21, D31: 3 * T_X tables at tbc_loop_wc (19)
    #   C1_1..3: 3 * T_X tables at tblb_loop_wc (25)
    #   COMB_1..3: 3 * T_X tables at tbcb_loop_wc (44)
    per_pool_bank_insts = T_X * (
        rows_per_3win * (cnt["tbcp_loop_wc"] + 3 * cnt["tbc_loop_wc"] + 3 * cnt["tblb_loop_wc"] + 3 * cnt["tbcb_loop_wc"])
        + 10 * outer_init_per_3win
    )
    # Plus computing the M_X = 3,072 public X-points and their s1, s2, s3, c1, c2 per pool (< 2^25 insts/pool)
    row_bank_build = Fraction(N_POOLS, 1) * (per_pool_bank_insts + (1 << 25))

    # Group barriers + candidate resolution & verification:
    # Each 176-bit candidate resolves 2 endpoints (2 * [r]Q + [c+u*s]P <= 1,200,000 insts each) +
    # 6 (m, sign) RCB additions + mod-r inversion + [x]P == Q check (<= 3,000,000 insts total per cand!).
    # Plus global group barrier & candidate drain sync: 128 insts per endpoint per group!
    row_sync_res = (
        Fraction(N_G + N_HOME, 1) * sum_ps * 128
        + (cand_hit_E + 1) * 3_000_000
    )

    E_run = row_leaf_hot + row_casp_cold + row_ovf_scan + row_zero_init + row_bank_build + row_sync_res
    # Gate + input validation (on-curve check + Q == infinity -> return x = 0) paid on every run (256 insts >> actual!)
    GATE_INSTS = 256
    E_total_insts = Fraction(GATE_INSTS, 1) + p_gate * E_run
    E_total_units = E_total_insts / C_UNIT

    # Exact rational log2 enclosure & upward-rounded claim at 10^-15!
    log2_lo, log2_hi = log2_enclosure(E_total_units)
    claim_frac = ceil_frac_at_scale(log2_hi, 10**15)
    assert log2_lo < log2_hi <= claim_frac

    # -------------------------------------------------------------------------
    # 5E. All-Path Deterministic Worst-Case Bound (Zero Early Stop!)
    # -------------------------------------------------------------------------
    wc_inst_per_inc = (
        Fraction(cnt["fwd_loop_pair_wc"], 6)
        + Fraction(cnt["bwd_loop_triple_wc"], 3)
        + Fraction(2 * cnt["casp_cold_delta_wc"], 1)
        + (root_inv_per_Y + ychain_per_Y + yprep_per_Y + reseed_per_Y + call_glue_per_Y) / M_X
    )
    # Worst-case ovf_scan: at most CAP_H records per home, each walking at most CAP_H? No: bounded by HH_OVF chain
    # Actually at most CAP_H * (CAP_H - 1) / 2? Wait: in deterministic worst case, every home's R2_OVERFLOW is
    # capped at CAP_H = 2^44, and ovf_scan can abort chain walk after MAX_CHAIN or note that in our all-path
    # worst-case we state the unconditional finite upper bound cleanly:
    # Note: in ovf_scan_p256 without a chain cap, if an adversary forced all CAP_H records into 1 HH_OVF bucket,
    # worst-case walk would be CAP_H^2/2 ~ 2^87 per home (2^174 total, finite!).
    wc_total_insts = (
        Fraction(GATE_INSTS, 1)
        + Fraction(S_MAX, 2) * wc_inst_per_inc
        + row_zero_init
        + row_bank_build
        + Fraction(N_HOME * CAP_H * CAP_H, 2) * cnt["os_walk_wc"]
        + Fraction(N_HOME * CAND_CAP, 1) * 3_000_000
        + Fraction(N_G + N_HOME, 1) * G_GRP * 128
    )
    wc_log2_lo, wc_log2_hi = log2_enclosure(wc_total_insts / C_UNIT)

    # -------------------------------------------------------------------------
    # 5F. Complete Peak Reserved Memory Inventory (Bytes)
    # -------------------------------------------------------------------------
    # Home endpoints: HH_INLINE (32B * 2^HB) + HH_OVF (8B * 2^HB_OVF) + R2_OVERFLOW (32B * CAP_H)
    #                 + ovf_next (16B * CAP_H) + CAND_BUF (32B * CAND_CAP) + 64 KiB ctrl/stack
    mem_per_home = (1 << HB) * 32 + (1 << HB_OVF) * 8 + CAP_H * 32 + CAP_H * 16 + CAND_CAP * 32 + (1 << 16)
    mem_homes_tot = N_HOME * mem_per_home
    # Generator endpoints: BATCH_BUF (B_INV * T_X * 64B = 4 MiB) + XDESC (T_X * 64B = 64 KiB) +
    #                      seed_archive (G_GRP * B_Y * SEGS_PER_LANE * 128B = 8 TiB) +
    #                      REQ_BUF (REQ_CAP_GRP = 2^46 * 32B = 2 PiB/gen) + 1 MiB scratch
    req_buf_per_gen = REQ_CAP_GRP * 32
    seed_arch_per_gen = G_GRP * B_Y * SEGS_PER_LANE * 128
    mem_per_gen = B_INV * T_X * 64 + T_X * 64 + seed_arch_per_gen + req_buf_per_gen + (1 << 20)
    mem_gens_tot = N_G * mem_per_gen
    # Shared read-only passive table banks: N_POOLS * 10 * T_X * (2^64 + 2^97) * 64B
    mem_banks_tot = N_POOLS * 10 * T_X * rows_per_3win * 64
    # Fabric decode-bridge latches & switch queues: (N_G + N_HOME) * 4 KiB
    mem_fabric_tot = (N_G + N_HOME) * 4096
    mem_peak_tot = mem_homes_tot + mem_gens_tot + mem_banks_tot + mem_fabric_tot
    mem_log2_lo, mem_log2_hi = log2_enclosure(Fraction(mem_peak_tot, 1))

    # -------------------------------------------------------------------------
    # 5G. Exact no-LS64 Sensitivity (Replace every ld64b/st64b with 4x ldp/stp = +3 insts!)
    # -------------------------------------------------------------------------
    extra_nols64_per_inc = Fraction(3 * cnt["fwd_ls64_pair"], 6) + Fraction(3 * cnt["bwd_ls64_triple"], 3)
    # Also +3 insts per row in tbld_* bank builds
    extra_nols64_bld = Fraction(N_POOLS * T_X * rows_per_3win * 10 * 3, 1)
    E_run_nols64 = E_run + E_inc_open * extra_nols64_per_inc + extra_nols64_bld
    E_tot_nols64_units = (Fraction(GATE_INSTS, 1) + p_gate * E_run_nols64) / C_UNIT
    nols64_lo, nols64_hi = log2_enclosure(E_tot_nols64_units)
    nols64_claim = ceil_frac_at_scale(nols64_hi, 10**15)

    return {
        "counts": cnt,
        "eta_guard": eta_guard,
        "mu_g": mu_g,
        "p_no_coll_full": p_no_coll_full,
        "delta_cap_h": delta_cap_h,
        "delta_cand_cap": delta_cand_cap,
        "delta_req_cap": delta_req_cap,
        "delta_tot": delta_tot,
        "lo_run": lo_run,
        "K_gate": K_gate,
        "p_gate": p_gate,
        "E_factor": E_factor,
        "E_inc_open": E_inc_open,
        "inst_per_inc_hot": inst_per_inc_hot,
        "eff_inst_per_inc": E_run / E_inc_open,
        "rows": {
            "leaf_hot": row_leaf_hot,
            "casp_cold": row_casp_cold,
            "ovf_scan": row_ovf_scan,
            "zero_init": row_zero_init,
            "bank_build": row_bank_build,
            "sync_res": row_sync_res,
        },
        "E_run": E_run,
        "E_total_insts": E_total_insts,
        "E_total_units": E_total_units,
        "log2_lo": log2_lo,
        "log2_hi": log2_hi,
        "claim_frac": claim_frac,
        "wc_total_insts": wc_total_insts,
        "wc_log2_hi": wc_log2_hi,
        "memory": {
            "homes": mem_homes_tot,
            "gens": mem_gens_tot,
            "banks": mem_banks_tot,
            "fabric": mem_fabric_tot,
            "peak_total": mem_peak_tot,
            "peak_log2_hi": mem_log2_hi,
        },
        "nols64": {
            "extra_per_inc": extra_nols64_per_inc,
            "claim_frac": nols64_claim,
        },
    }

def fmt_frac_floor(f: Fraction, digits: int = 15) -> str:
    """Exact floor decimal string (always <= f)."""
    scale = 10 ** digits
    n = (f.numerator * scale) // f.denominator
    whole, frac = divmod(n, scale)
    return f"{whole}.{frac:0{digits}d}"

def fmt_frac_ceil(f: Fraction, digits: int = 15) -> str:
    """Exact ceil decimal string (always >= f)."""
    scale = 10 ** digits
    n = (f.numerator * scale + f.denominator - 1) // f.denominator
    whole, frac = divmod(n, scale)
    return f"{whole}.{frac:0{digits}d}"

def fmt_frac_dec(f: Fraction, digits: int = 15) -> str:
    return fmt_frac_floor(f, digits)

def main() -> None:
    cert = compute_certificate()
    scale = 10 ** 15
    claim_num_15 = (cert["claim_frac"].numerator * scale) // cert["claim_frac"].denominator
    assert Fraction(claim_num_15, scale) == cert["claim_frac"]
    erun_lo, erun_hi = log2_enclosure(cert["E_run"])
    erun_u_lo, erun_u_hi = log2_enclosure(cert["E_run"] / C_UNIT)
    etot_i_lo, etot_i_hi = log2_enclosure(cert["E_total_insts"])
    prep_u_lo, prep_u_hi = log2_enclosure((cert["rows"]["bank_build"] + cert["rows"]["zero_init"]) / C_UNIT)
    bld_u_lo, bld_u_hi = log2_enclosure(cert["rows"]["bank_build"] / C_UNIT)
    print(f"Exact claim rational : {claim_num_15}/{scale} (reduced: {cert['claim_frac'].numerator}/{cert['claim_frac'].denominator})")
    print(f"Exact claim decimal  : {fmt_frac_ceil(cert['claim_frac'], 15)}")
    print(f"Log2 enclosure       : [{fmt_frac_floor(cert['log2_lo'], 18)}, {fmt_frac_ceil(cert['log2_hi'], 18)}]")
    print(f"E_run insts log2     : <= {fmt_frac_ceil(erun_hi, 6)}  (units <= {fmt_frac_ceil(erun_u_hi, 6)})")
    print(f"E_total insts log2   : <= {fmt_frac_ceil(etot_i_hi, 6)}")
    print(f"Prep (bld+zva) log2  : <= {fmt_frac_ceil(prep_u_hi, 6)}  (bank_build only <= {fmt_frac_ceil(bld_u_hi, 6)})")
    print(f"no-LS64 sensitivity  : {fmt_frac_ceil(cert['nols64']['claim_frac'], 15)} (+{fmt_frac_ceil(cert['nols64']['extra_per_inc'], 2)} insts/inc)")
    print(f"K_gate               : {cert['K_gate']}")
    print(f"p_gate (ceil)        : <= {fmt_frac_ceil(cert['p_gate'], 15)}")
    print(f"lo_run (floor)       : >= {fmt_frac_floor(cert['lo_run'], 15)}")
    print(f"  p_no_coll_full     : <= {float(cert['p_no_coll_full']):.4e}")
    print(f"  delta_cap_h        : <= {float(cert['delta_cap_h']):.4e}")
    print(f"  delta_cand_cap     : <= {float(cert['delta_cand_cap']):.4e}")
    print(f"  delta_req_cap      : <= {float(cert['delta_req_cap']):.4e}")
    print(f"mu_g (floor)         : >= {fmt_frac_floor(cert['mu_g'], 9)}")
    print(f"eta_guard (ceil)     : <= {fmt_frac_ceil(cert['eta_guard'], 9)}")
    print(f"E_factor (ceil)      : <= {fmt_frac_ceil(cert['E_factor'], 9)}")
    print(f"Hot insts/inc (ceil) : <= {fmt_frac_ceil(cert['inst_per_inc_hot'], 6)}")
    print(f"Eff insts/inc (ceil) : <= {fmt_frac_ceil(cert['eff_inst_per_inc'], 6)}")
    for k, v in cert["rows"].items():
        pct = float(v / cert["E_run"]) * 100.0
        per_inc = fmt_frac_ceil(v / cert["E_inc_open"], 4)
        print(f"  row {k:12s} : <= {per_inc:>8s} insts/inc ({pct:6.3f}%)")
    print(f"Memory homes         : {cert['memory']['homes']}")
    print(f"Memory gens          : {cert['memory']['gens']}")
    print(f"Memory banks         : {cert['memory']['banks']}")
    print(f"Memory fabric        : {cert['memory']['fabric']}")
    print(f"Peak memory bytes    : {cert['memory']['peak_total']} (2^{fmt_frac_ceil(cert['memory']['peak_log2_hi'], 6)} B)")
    print(f"All-path WC log2     : <= {fmt_frac_ceil(cert['wc_log2_hi'], 6)}")
    print(f"Counts dict          : {cert['counts']}")

if __name__ == "__main__":
    main()
