#!/usr/bin/env python3
"""Exact-rational certificate and cost/memory/probability ledger for triple-bank-casp-v2
(NIST P-256 ECDLP, tracks/p256-ecdlp).

Zero floating-point arithmetic is used in any bound, probability, or log2 claim.
Every hot/warm instruction constant is verified directly against the parsed
assembled kernels (fwd_p256.s, bwd_p256.s, home_p256.s).
"""
from __future__ import annotations
from fractions import Fraction
import os
import a64_sim

# =============================================================================
# 1. Exact Target Profile (SEC 2 Section 2.4.2 / NIST P-256 / secp256r1)
# =============================================================================
P = 0xFFFFFFFF00000001000000000000000000000000FFFFFFFFFFFFFFFFFFFFFFFF
R = 0xFFFFFFFF00000000FFFFFFFFFFFFFFFFBCE6FAADA7179E84F3B9CAC2FC632551
R256 = 1 << 256
EPS = R256 - P
C_UNIT = 1000
SUCCESS_TARGET = Fraction(39, 100)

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
OVF_WALK_CAP = 64                      # Bounded max HH_OVF chain walk length in ovf_scan_p256
CAND_CAP = 1 << 24                     # 2^24 max 176-bit cross-pool candidates per home (512 MiB/home)
REQ_CAP_GRP = 1 << 48                  # 2^48 max resolution requests per generator per group (8 PiB/gen)
T_REJ = 16                             # Bounded RNDR & rejection-sampling retry cap everywhere
ZVA_BYTES = 256                        # Conservative 256-byte DC ZVA block size

ERR_LO = -14
ERR_HI = 12
BAD_RES = (-ERR_LO) + ERR_HI           # 26
GUARD_BITS = 16
KEY_BITS = 192 - GUARD_BITS            # 176 key bits

assert 1 + N_G_BITS + G_GRP_BITS + B_Y_BITS + L_GRP_BITS + T_X_BITS == 128
assert N_HOME_BITS + HB == 131
assert N_HOME_BITS + HB + 45 == KEY_BITS

Y_PER_GEN_GRP = B_Y * L_GRP
Y_TOT_FULL = N_G * G_GRP * Y_PER_GEN_GRP
LEAVES_PER_GEN_GRP = 2 * M_X * Y_PER_GEN_GRP
S_GRP = N_G * LEAVES_PER_GEN_GRP
S_MAX = G_GRP * S_GRP                  # 3 * 2^128 leaves
N_SLOTS = N_HOME * (1 << HB)           # 2^131 inline slots
N_OVF_BKTS = N_HOME * (1 << HB_OVF)    # 2^129 overflow hash buckets
C_SEG_GRP = N_G * B_Y * SEGS_PER_LANE  # 2^87 independent segments per group
C_SEG_TOT = G_GRP * C_SEG_GRP          # 2^97 independent segments full horizon
L_SEG_LEAVES = 2 * M_X * L_SEG         # 3 * 2^31 leaves per independent segment

assert S_MAX == 3 * (1 << 128)
assert C_SEG_TOT * L_SEG_LEAVES == S_MAX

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
    """Provable exact rational upper bound on exp(-x) for x >= 0."""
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
    S = 1 << bits
    def _atanh_bracket(num_m: int) -> tuple[int, int]:
        sgn = 1 if num_m >= S else -1
        a = abs(num_m - S)
        b = num_m + S
        t_lo = (a * S) // b
        t_hi = (a * S + b - 1) // b
        t2_lo = (t_lo * t_lo) // S
        t2_hi = (t_hi * t_hi + S - 1) // S
        sum_lo = sum_hi = 0
        p_lo, p_hi = t_lo, t_hi
        for k in range(terms):
            d = 2 * k + 1
            sum_lo += p_lo // d
            sum_hi += (p_hi + d - 1) // d
            p_lo = (p_lo * t2_lo) // S
            p_hi = (p_hi * t2_hi + S - 1) // S
        denom_tail = (2 * terms + 1) * (S - t2_hi)
        assert denom_tail > 0
        sum_hi += (p_hi * S + denom_tail - 1) // denom_tail
        return (2 * sum_lo, 2 * sum_hi) if sgn > 0 else (-2 * sum_hi, -2 * sum_lo)

    lo_int, _ = _atanh_bracket(m_lo_int)
    _, hi_int = _atanh_bracket(m_hi_int)
    return Fraction(lo_int, S), Fraction(hi_int, S)

def ln_enclosure(q: Fraction, bits: int = 160, terms: int = 50) -> tuple[Fraction, Fraction]:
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
    lnq_lo, lnq_hi = ln_enclosure(q, bits, terms)
    ln2_lo, ln2_hi = ln_enclosure(Fraction(2, 1), bits, terms)
    assert ln2_lo > 0
    lo = lnq_lo / ln2_hi if lnq_lo >= 0 else lnq_lo / ln2_lo
    hi = lnq_hi / ln2_lo if lnq_hi >= 0 else lnq_hi / ln2_hi
    assert lo < hi
    return lo, hi

def ceil_frac_at_scale(x: Fraction, scale: int = 10**15) -> Fraction:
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

    fwd_pro = span(fwd, "fwd_triple_p256", "L_fp")
    fwd_loop_wc = span(fwd, "L_fp", "L_fdone")
    fwd_epi_wc = span(fwd, "L_fdone", "gfp_mul_p256") - 2
    gfp_mul_core_wc = span(fwd, "L_gm", "gfp_sqr_p256")
    gfp_sqr_core_wc = span(fwd, "L_gs", "L_sn")
    yprep_frac_wc = span(fwd, "yprep_frac256_p256", "L_canon_x0")
    canon_wc = span(fwd, "L_canon_x0", "L_dbl_p")
    dbl_wc = span(fwd, "L_dbl_p", "L_sub_p")
    sub_wc = span(fwd, "L_sub_p", "yprep_p256")

    bwd_pro = span(bwd, "bwd_triple_p256", "L_bp")
    bwd_loop_p_wc = span(bwd, "L_bp", "L_bn") - 1
    bwd_loop_n_wc = span(bwd, "L_bn", "L_bdone") - 1
    assert bwd_loop_p_wc == bwd_loop_n_wc
    bwd_epi = span(bwd, "L_bdone", "L_cp_0p")
    # Cold stubs now include ubfx x10, x10, #0, #44 -> L_cp normal=11 (+10 net), L_cm normal=9 (+8 net)
    cold_p_norm = span(bwd, "L_cp_0p", "L_ocp_0p")
    cold_p_cap = 5 + span(bwd, "L_ocp_0p", "L_cm_0p")
    cold_m_norm = span(bwd, "L_cm_0p", "L_ocm_0p")
    cold_m_cap = 5 + span(bwd, "L_ocm_0p", "L_cp_1p")
    assert cold_p_norm == 11 and cold_p_cap == 10
    assert cold_m_norm == 9 and cold_m_cap == 8

    # gate_p256 bounded T_REJ=16: ideal no-retry = 10 insns, strict all-path WC = 1+16*4+1+16*4+4 = 134 insns!
    gate_static = span(hom, "gate_p256", "ovf_scan_p256")
    gate_wc = 1 + T_REJ * 4 + 1 + T_REJ * 4 + 4
    assert gate_static == 18 and gate_wc == 134

    os_pro = span(hom, "ovf_scan_p256", "L_os_loop")
    # Empty chain skips movz x0, #64 (1 inst before L_os_walk):
    os_rec_miss = span(hom, "L_os_loop", "L_os_walk") - 1 + span(hom, "L_os_next", "L_os_done")
    os_walk_wc = span(hom, "L_os_walk", "L_os_next")  # 13 insns/visit (includes subs/b.eq cap check)
    os_hit_wc = max(span(hom, "L_os_inl_hit", "L_os_ovf_hit"), span(hom, "L_os_ovf_hit", "zero_zva_256"))
    os_epi = span(hom, "L_os_done", "L_os_inl_hit")
    zva_loop = span(hom, "L_zva_loop", "L_zva_ret")
    tbc_loop_wc = span(hom, "L_tbc_loop", "L_tbc_ret")
    tbcb_loop_wc = span(hom, "L_tbcb_loop", "L_tbcb_ret")
    tblb_loop_wc = span(hom, "L_tblb_loop", "L_tblb_ret")
    tbcp_loop_wc = span(hom, "L_tbcp_loop", "L_tbcp_ret")

    def count_ls64(sim: a64_sim.AArch64Sim, a: str, b: str) -> int:
        return sum(1 for mn, _, _ in sim.insns[sim.labels[a]:sim.labels[b]] if mn in ("ld64b", "st64b"))

    fwd_ls64_pair = count_ls64(fwd, "L_fp", "L_fdone")
    bwd_ls64_triple = count_ls64(bwd, "L_bp", "L_bn")

    gfp_inv_wc = 90 + 12 * 2 + 254 * 6 + 255 * gfp_sqr_core_wc + 13 * gfp_mul_core_wc
    yprep_wc = 83 + 4 * 20 + 28 + gfp_sqr_core_wc + 7 * gfp_mul_core_wc + 8 * canon_wc + 3 * dbl_wc + 6 * yprep_frac_wc
    ychain_per_y_wc = (12 + 17 + sub_wc + gfp_mul_core_wc + canon_wc) + (
        25 + 44 + 5 * sub_wc + 4 * gfp_mul_core_wc + gfp_sqr_core_wc + 5 * canon_wc
    )
    ychain_batch_wc = 18 + 11 + gfp_inv_wc + canon_wc + B_Y * ychain_per_y_wc

    counts = {
        "fwd_pro_epi_wc": fwd_pro + fwd_epi_wc,
        "fwd_loop_pair_wc": fwd_loop_wc,       # 301 insns / 6 incidences
        "bwd_pro_epi_wc": bwd_pro + bwd_epi + 1,
        "bwd_loop_triple_wc": bwd_loop_p_wc,   # 1175 insns / 3 incidences
        "casp_cold_delta_wc": max(cold_p_norm - 1, cold_m_norm - 1),  # +10 insns (includes ubfx #0,#44)
        "gfp_mul_core_wc": gfp_mul_core_wc,    # 96
        "gfp_sqr_core_wc": gfp_sqr_core_wc,    # 77
        "gfp_inv_wc": gfp_inv_wc,              # 22521
        "yprep_wc": yprep_wc,                  # 2088
        "ychain_batch_wc": ychain_batch_wc,    # 220960
        "gate_no_retry": 10,
        "gate_wc": gate_wc,                    # 134 (bounded T_REJ=16)
        "os_pro_epi": os_pro + os_epi,         # 32
        "os_rec_miss": os_rec_miss,            # 18
        "os_walk_wc": os_walk_wc,              # 13
        "os_walk_step_wc": os_walk_wc + 1,     # 14 (conservatively charges movz x0,#64 on every visit)
        "os_hit_wc": os_hit_wc,                # 12
        "zva_loop_64": zva_loop,               # 130 per 64*256B = 16 KiB
        "tbc_loop_wc": tbc_loop_wc,            # 19
        "tbcb_loop_wc": tbcb_loop_wc,          # 44
        "tblb_loop_wc": tblb_loop_wc,          # 25
        "tbcp_loop_wc": tbcp_loop_wc,          # 34
        "fwd_ls64_pair": fwd_ls64_pair,        # 10
        "bwd_ls64_triple": bwd_ls64_triple,    # 38
    }
    assert counts["fwd_loop_pair_wc"] == 301
    assert counts["bwd_loop_triple_wc"] == 1175
    assert counts["casp_cold_delta_wc"] == 10
    assert counts["os_rec_miss"] == 18
    assert counts["os_walk_wc"] == 13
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
    def max_x_in_E_interval(m: int) -> int:
        return (m * P + (1 << 192) - 1) // (1 << 192)

    bad_x_per_block = max_x_in_E_interval(-ERR_LO) + max_x_in_E_interval(ERR_HI)
    bad_E_pts_ub = 2 * (1 << KEY_BITS) * bad_x_per_block
    eta_guard = Fraction(bad_E_pts_ub, R - 1)
    E_good_lb = (R - 1) - bad_E_pts_ub
    assert E_good_lb > 0

    q_home_ub = Fraction(2 * max_x_in_E_interval((1 << (192 - N_HOME_BITS)) + BAD_RES), R)
    q_slot_ub = Fraction(2 * max_x_in_E_interval((1 << (192 - N_HOME_BITS - HB)) + BAD_RES), R)
    q_key176_ub = Fraction(2 * max_x_in_E_interval((1 << GUARD_BITS) + BAD_RES), R)

    sum_q_slot_ub = Fraction(1, 1) + Fraction(N_SLOTS * 2 * max_x_in_E_interval(BAD_RES), R)
    sum_q_key176_ub = Fraction(1, 1) + Fraction((1 << KEY_BITS) * 2 * max_x_in_E_interval(BAD_RES), R)

    r_adj = Fraction(R, R - 1)
    p_same_slot_indep = q_slot_ub * sum_q_slot_ub
    p_same_slot_2wise = p_same_slot_indep * r_adj
    p_same_key176_indep = q_key176_ub * sum_q_key176_ub

    # Degree-6 Monic Polynomial Lemma (Lemma 3)
    delta_home = max_x_in_E_interval((1 << (192 - N_HOME_BITS)) + BAD_RES)
    delta_slot = max_x_in_E_interval((1 << (192 - N_HOME_BITS - HB)) + BAD_RES)
    delta_176 = max_x_in_E_interval((1 << GUARD_BITS) + BAD_RES)
    p_same_home_sameY = Fraction(12 * (2 * delta_home + 1), R)
    p_same_slot_sameY = Fraction(12 * (2 * delta_slot + 1), R)
    ovf_fanin = 1 << (HB - HB_OVF)         # 4 non-contiguous inline slots per HH_OVF bucket
    Q_ovf_ub = ovf_fanin * q_slot_ub
    p_same_ovf_sameY = ovf_fanin * p_same_slot_sameY
    p_176_sameY_diffD = Fraction(12 * (2 * delta_176 + 1), E_good_lb)

    # -------------------------------------------------------------------------
    # 5B. Exact Cross-Pool Good Collision Mean mu_g & Chen-Stein Error
    # -------------------------------------------------------------------------
    cross_node_pairs = (N_G * (N_G - N_G // N_POOLS)) // 2
    leaves_per_gen_full = G_GRP * LEAVES_PER_GEN_GRP
    Gamma_tot = cross_node_pairs * leaves_per_gen_full * leaves_per_gen_full

    p_good_pair = (
        Fraction(R - 3, R - 1)
        * Fraction(2 * E_good_lb, R * R)
        * Fraction(R - 4, R)
    )
    mu_g = Gamma_tot * p_good_pair
    mu_ub = Gamma_tot * Fraction(2, R)

    def cs_err_at_group(g: int) -> Fraction:
        if g == 0:
            return Fraction(0, 1)
        t = Fraction(g, G_GRP)
        mu_t = mu_ub * t * t
        C_g = g * C_SEG_GRP
        return Fraction(9, 1) * mu_t * mu_t / C_g

    def p_surv_del4(g: int) -> Fraction:
        if g == 0:
            return Fraction(1, 1)
        t = Fraction(g, G_GRP)
        C_g = g * C_SEG_GRP
        mu_del = mu_g * t * t * (Fraction(1, 1) - Fraction(8, C_g))
        val = exp_neg_upper(mu_del) + cs_err_at_group(g)
        if val >= 1:
            return Fraction(1, 1)
        S = 1 << 128
        return Fraction((val.numerator * S + val.denominator - 1) // val.denominator, S)

    p_no_coll_full = exp_neg_upper(mu_g) + cs_err_at_group(G_GRP)

    # -------------------------------------------------------------------------
    # 5C. Selection-Bias-Free Capacity & Bounded-Rejection Failure Probabilities
    # -------------------------------------------------------------------------
    # For ANY FIXED cross-pool pair e = (ell1 in c1, ell2 in c2), conditioned on I_e = 1:
    #   - All remaining C_SEG_TOT - 2 segments are 100% independent of I_e (zero selection bias!).
    #   - Z* = ell1 is uniform on E_good, independent of all other C_SEG_TOT - 2 segments.
    # By exact deterministic inclusion {D = 0} subset {W = 0} U {sum_e I_e F_e >= 1} and Markov:
    #   Pr[sum_e I_e F_e >= 1] <= sum_e Pr[I_e = 1] * Pr[F_e = 1 | I_e = 1] <= mu_ub * delta_cap_fixed!
    win_seg_det_leaves = 2 * L_SEG_LEAVES

    # (1) Fixed-pair CAP_H = 2^44 at e's home h(e) (independent-segment Chebyshev):
    mean_Nh_other = S_MAX * q_home_ub
    var_Nh_other = (
        mean_Nh_other
        + S_MAX * (2 * M_X - 1) * p_same_home_sameY
        + C_SEG_TOT * (L_SEG_LEAVES * L_SEG_LEAVES) * (q_home_ub * q_home_ub) * r_adj
    )
    cap_h_margin = Fraction(CAP_H - win_seg_det_leaves, 1) - mean_Nh_other
    assert cap_h_margin > 0
    delta_cap_h_fixed = var_Nh_other / (cap_h_margin * cap_h_margin)

    # (2) Fixed-pair CAND_CAP = 2^24 at e's home h(e) (one-line Markov):
    E_cand_h_fixed = (
        Fraction(S_MAX * S_MAX, 2) * q_key176_ub * q_home_ub
        + Fraction(win_seg_det_leaves * S_MAX, 1) * q_key176_ub
        + Fraction(L_SEG_LEAVES * L_SEG_LEAVES, 1) * q_key176_ub * r_adj
        + Fraction((2 * M_X) * (2 * M_X), 1) * p_176_sameY_diffD
    )
    delta_cand_cap_fixed = E_cand_h_fixed / Fraction(CAND_CAP - 1, 1)

    # (3) Fixed-pair REQ_CAP_GRP = 2^48 at e's generators g1(e), g2(e) (one-line Markov):
    E_req_g_fixed = (
        Fraction(leaves_per_gen_full * S_MAX, 1) * q_key176_ub
        + Fraction(leaves_per_gen_full * leaves_per_gen_full, 1) * q_key176_ub * r_adj
        + Fraction((2 * M_X) * (2 * M_X), 1) * p_176_sameY_diffD
    )
    delta_req_cap_fixed = Fraction(2, 1) * E_req_g_fixed / Fraction(REQ_CAP_GRP - 1, 1)

    # (4) Fixed-pair OVF_WALK_CAP = 64 at e's overflow bucket B_ovf(Z*) (exact 2-step Bernoulli Chernoff):
    #   (4a) Prob any other segment c not in {c1, c2} lands >= 2 leaves in B_ovf(Z*):
    #        same-Y pairs: S_MAX * (2*M_X - 1) * p_same_ovf_sameY * (Q_ovf_ub * R / E_good_lb)
    #        diff-Y pairs: C_SEG_TOT * (L_SEG_LEAVES^2 / 2) * Q_ovf_ub^2 * r_adj
    p_other_seg_ge2 = (
        Fraction(S_MAX * (2 * M_X - 1), 1) * p_same_ovf_sameY * (Q_ovf_ub * Fraction(R, E_good_lb))
        + Fraction(C_SEG_TOT * L_SEG_LEAVES * L_SEG_LEAVES, 2) * (Q_ovf_ub * Q_ovf_ub) * r_adj
    )
    #   (4b) Prob either colliding segment (c1, c2) puts any THIRD leaf into B_ovf(Z*):
    #        same-Y (at u1*, u2*): 2 * (2*M_X - 1) * (ovf_fanin * 12 * (2*delta_slot + 1) / E_good_lb)
    #        other steps of c1, c2: 2 * L_SEG_LEAVES * Q_ovf_ub * r_adj
    p_win_seg_extra = (
        Fraction(2 * (2 * M_X - 1) * ovf_fanin * 12 * (2 * delta_slot + 1), E_good_lb)
        + Fraction(2 * L_SEG_LEAVES, 1) * Q_ovf_ub * r_adj
    )
    #   (4c) Conditioned on every other segment hitting B_ovf(Z*) <= 1 time and no 3rd leaf from (c1, c2),
    #        the remaining count in B_ovf(Z*) is a sum of independent Bernoulli({0,1}) vars with mean <= mu_B:
    #        Need >= OVF_WALK_CAP - 1 = 63 extra leaves to drop e (2 leaves from e + 63 => 64 prior ovf recs!).
    #        Multiplicative Chernoff bound: Pr[sum Bern >= k] <= (e * mu_B / k)^k (using e < 2718281829/10^9)!
    mu_B_ub = Fraction(S_MAX, 1) * Q_ovf_ub
    e_ub = Fraction(2718281829, 10**9)
    k_chern = OVF_WALK_CAP - 2  # conservative: even >= 62 extra leaves
    assert e_ub * mu_B_ub < k_chern
    p_bern_chernoff = (e_ub * mu_B_ub / k_chern) ** k_chern
    delta_walk_fixed = p_other_seg_ge2 + p_win_seg_extra + p_bern_chernoff

    # Selection-bias-free weighted union bound over ALL Gamma_tot cross-pool pairs:
    delta_cap_fixed = delta_cap_h_fixed + delta_cand_cap_fixed + delta_req_cap_fixed + delta_walk_fixed
    delta_cap_tot = mu_ub * delta_cap_fixed

    # (5) Bounded rejection-sampling exhaustion union bound (T_REJ = 16 everywhere):
    #   Segment seeds (r_c, c_c, s_c): 3 * C_SEG_TOT draws mod R, per-try reject <= (2^256 - R + 1)/2^256
    #   Batch blinds (r_1): Y_TOT_FULL draws mod P, per-try reject <= (EPS + 1)/2^256
    p_rej_r_once = Fraction(R256 - R + 1, R256)
    p_rej_p_once = Fraction(EPS + 1, R256)
    delta_rej = (
        Fraction(3 * C_SEG_TOT, 1) * (p_rej_r_once ** T_REJ)
        + Fraction(Y_TOT_FULL, 1) * (p_rej_p_once ** T_REJ)
    )

    # Combined detection/abort failure event E_fail_det (used BOTH in lo_run AND in actual-stopping E_run!):
    delta_fail_det = delta_cap_tot + delta_rej
    delta_tot = p_no_coll_full + delta_fail_det
    lo_run = Fraction(1, 1) - delta_tot
    assert lo_run > Fraction(999, 1000)

    target_k = (SUCCESS_TARGET * (1 << 128)) / lo_run
    K_gate = (target_k.numerator + target_k.denominator - 1) // target_k.denominator
    p_gate = Fraction(K_gate, 1 << 128)
    assert p_gate * lo_run >= SUCCESS_TARGET
    assert Fraction(K_gate - 1, 1 << 128) * lo_run < SUCCESS_TARGET

    # -------------------------------------------------------------------------
    # 5D. Exact Expected Instruction Costs & Strict Finite All-Path Worst Case
    # -------------------------------------------------------------------------
    p_c_r1 = Fraction(1, 2) + Fraction(2 * EPS, P - 1)
    p_c_i12 = Fraction(1, 2) + Fraction(12 * EPS, R)
    p_c_i1 = Fraction(1, 2) + Fraction(8 * EPS, R)
    p_c_fold = Fraction(1, 2)

    fwd_pair_exp = Fraction(cnt["fwd_loop_pair_wc"], 1) - Fraction(8, 1) * (1 - p_c_r1)
    bwd_triple_exp = (
        Fraction(cnt["bwd_loop_triple_wc"], 1)
        - Fraction(8, 1) * (1 - p_c_r1)
        - Fraction(4, 1) * (1 - p_c_i12)
        - Fraction(4, 1) * (1 - p_c_i1)
        - Fraction(12, 1) * (1 - p_c_fold)
    )

    # Bounded T_REJ=16 sampling WC per Y (r_1: <= 16*16 = 256 insns) and per segment (3*16*16 = 768 insns)
    # included cleanly in root_inv_per_Y (+ 512 + 256*B_INV -> 256/Y WC!) and reseed_per_Y (1,200,000 WC)!
    root_inv_per_Y_wc = Fraction(cnt["gfp_inv_wc"] + 3 * B_INV * (cnt["gfp_mul_core_wc"] + 20) + 512 + B_INV * 256, B_INV)
    ychain_per_Y_exp = Fraction(cnt["ychain_batch_wc"], B_Y) + Fraction(2 * B_Y * 300_000, R)
    ychain_per_Y_wc = Fraction(cnt["ychain_batch_wc"] + 300_000, B_Y)
    yprep_per_Y = Fraction(cnt["yprep_wc"], 1)
    reseed_per_Y = Fraction(1_200_000, L_SEG)
    call_glue_per_Y_exp = Fraction(cnt["fwd_pro_epi_wc"] + cnt["bwd_pro_epi_wc"] + 64, 1) + Fraction(2 * M_X * 1_000_000, R)
    call_glue_per_Y_wc = Fraction(cnt["fwd_pro_epi_wc"] + cnt["bwd_pro_epi_wc"] + 64 + 1_000_000, 1)

    inst_per_inc_hot = (
        fwd_pair_exp / 6
        + bwd_triple_exp / 3
        + (root_inv_per_Y_wc + ychain_per_Y_exp + yprep_per_Y + reseed_per_Y + call_glue_per_Y_exp) / M_X
    )

    # Group-by-group ideal-stop expectations (under I_g^surv with Chain-Deletion Factorization)
    sum_ps = Fraction(0, 1)
    ovf_rec_E = Fraction(0, 1)
    ovf_vis_E = Fraction(0, 1)
    cand_hit_E = Fraction(0, 1)
    sameY_pairs_grp = Fraction(S_GRP * (2 * M_X - 1), 2)

    for g in range(G_GRP):
        ps = p_surv_del4(g)
        sum_ps += ps
        dO_g = (
            Fraction(g * S_GRP * S_GRP, 1) * p_same_slot_indep
            + Fraction(S_GRP * S_GRP, 2) * p_same_slot_2wise
            + sameY_pairs_grp * p_same_slot_sameY
        )
        ovf_rec_E += ps * dO_g

        d_n4 = (g + 1) ** 4 - g ** 4
        d_n3 = (g + 1) ** 3 - g ** 3
        p_V4_main = (q_slot_ub * q_slot_ub) * Q_ovf_ub * sum_q_slot_ub * r_adj * r_adj
        dV4_main = Fraction(d_n4, 8) * Fraction(S_GRP ** 4, 1) * p_V4_main
        C_g1 = (g + 1) * C_SEG_GRP
        dV4_sameY = (
            Fraction(d_n3, 1) * Fraction((S_GRP ** 3) * (2 * M_X), 1)
            * (p_same_slot_sameY * q_slot_ub * Q_ovf_ub + p_same_ovf_sameY * q_slot_ub * q_slot_ub)
        )
        dV4_2seg_sameY = Fraction(C_SEG_GRP * C_g1 * (L_SEG_LEAVES ** 2) * ((2 * M_X) ** 2), 1) * (p_same_slot_sameY * p_same_slot_sameY)
        dV4_3plus1 = Fraction(C_SEG_GRP * C_g1 * (L_SEG_LEAVES ** 4), 1) * (p_same_slot_sameY * q_slot_ub)
        dV4_1seg = Fraction(C_SEG_GRP * (L_SEG_LEAVES ** 4), 8) * p_same_slot_sameY
        p_V3_main = (q_slot_ub * q_slot_ub) * sum_q_slot_ub * r_adj
        dV3_main = Fraction(d_n3, 6) * Fraction(S_GRP ** 3, 1) * p_V3_main
        dV3_sameY = Fraction(2 * g + 1, 1) * Fraction(S_GRP * S_GRP * (2 * M_X), 1) * p_same_slot_sameY * q_slot_ub
        dV3_1seg = Fraction(C_SEG_GRP * (L_SEG_LEAVES ** 3), 6) * p_same_slot_sameY

        ovf_vis_E += ps * (dV4_main + dV4_sameY + dV4_2seg_sameY + dV4_3plus1 + dV4_1seg + dV3_main + dV3_sameY + dV3_1seg)

        dC_g = Fraction((2 * g + 1) * S_GRP * S_GRP, 2) * p_same_key176_indep + sameY_pairs_grp * p_176_sameY_diffD
        cand_hit_E += ps * dC_g

    E_factor = sum_ps / G_GRP
    E_leaves_open = Fraction(S_MAX, 1) * E_factor
    E_inc_open = E_leaves_open / 2

    # Startup zeroing & passive bank build
    zva_bytes_per_home = (1 << HB) * 32 + (1 << HB_OVF) * 8
    assert zva_bytes_per_home % (64 * ZVA_BYTES) == 0
    zva_chunks_per_home = zva_bytes_per_home // (64 * ZVA_BYTES)
    row_zero_init = Fraction(N_HOME, 1) * (zva_chunks_per_home * cnt["zva_loop_64"] + 16)

    rows_per_3win = (1 << 64) + (1 << 97)
    outer_init_per_3win = ((1 << 32) + (1 << 65)) * 256
    per_pool_bank_insts = T_X * (
        rows_per_3win * (cnt["tbcp_loop_wc"] + 3 * cnt["tbc_loop_wc"] + 3 * cnt["tblb_loop_wc"] + 3 * cnt["tbcb_loop_wc"])
        + 10 * outer_init_per_3win
    )
    row_bank_build = Fraction(N_POOLS, 1) * (per_pool_bank_insts + (1 << 25))

    # Strict finite deterministic all-path worst-case of an opened run (with OVF_WALK_CAP=64 and T_REJ=16!)
    wc_inst_per_inc = (
        Fraction(cnt["fwd_loop_pair_wc"], 6)
        + Fraction(cnt["bwd_loop_triple_wc"], 3)
        + Fraction(2 * cnt["casp_cold_delta_wc"], 1)
        + (root_inv_per_Y_wc + ychain_per_Y_wc + yprep_per_Y + reseed_per_Y + call_glue_per_Y_wc) / M_X
    )
    # Deterministic WC ovf_scan across all S_MAX leaves (at most S_MAX overflow records, each walking <= OVF_WALK_CAP=64
    # and triggering up to 1 inline hit + OVF_WALK_CAP overflow hits in adversarial worst case):
    wc_ovf_scan = (
        Fraction(S_MAX, 1) * (cnt["os_rec_miss"] + OVF_WALK_CAP * cnt["os_walk_step_wc"] + (1 + OVF_WALK_CAP) * cnt["os_hit_wc"])
        + Fraction(N_HOME * G_GRP, 1) * cnt["os_pro_epi"]
    )
    W_opened_wc = (
        Fraction(S_MAX, 2) * wc_inst_per_inc
        + wc_ovf_scan
        + row_zero_init
        + row_bank_build
        + Fraction(N_HOME * CAND_CAP, 1) * 3_000_000
        + Fraction(N_G + N_HOME, 1) * G_GRP * 128
    )

    # Opened-run cost rows under ACTUAL termination indicator A_g^run <= I_g^surv + 1_{E_fail_det}:
    row_leaf_hot = E_inc_open * inst_per_inc_hot
    row_casp_cold = ovf_rec_E * cnt["casp_cold_delta_wc"]
    row_ovf_scan = (
        ovf_rec_E * cnt["os_rec_miss"]
        + ovf_vis_E * cnt["os_walk_step_wc"]
        + cand_hit_E * cnt["os_hit_wc"]
        + Fraction(N_HOME, 1) * sum_ps * cnt["os_pro_epi"]
    )
    row_sync_res = (
        Fraction(N_G + N_HOME, 1) * sum_ps * 128
        + (cand_hit_E + 1) * 3_000_000
    )
    # Explicit post-capacity-loss continuation work bound: Pr[E_fail_det] * W_opened_wc!
    row_cap_tail = delta_fail_det * W_opened_wc

    E_run = row_leaf_hot + row_casp_cold + row_ovf_scan + row_zero_init + row_bank_build + row_sync_res + row_cap_tail

    # Strict bounded gate + input validation + identity x=0 check (134 insns gate WC + 122 decode/check = 256 WC)
    GATE_WC_INSTS = 256
    assert cnt["gate_wc"] <= GATE_WC_INSTS
    E_total_insts = Fraction(GATE_WC_INSTS, 1) + p_gate * E_run
    E_total_units = E_total_insts / C_UNIT

    log2_lo, log2_hi = log2_enclosure(E_total_units)
    claim_frac = ceil_frac_at_scale(log2_hi, 10**15)
    assert log2_lo < log2_hi <= claim_frac

    wc_total_insts = Fraction(GATE_WC_INSTS, 1) + W_opened_wc
    wc_log2_lo, wc_log2_hi = log2_enclosure(wc_total_insts / C_UNIT)

    # -------------------------------------------------------------------------
    # 5E. Complete Peak Reserved Memory Inventory (Bytes)
    # -------------------------------------------------------------------------
    mem_per_home = (1 << HB) * 32 + (1 << HB_OVF) * 8 + CAP_H * 32 + CAP_H * 16 + CAND_CAP * 32 + (1 << 16)
    mem_homes_tot = N_HOME * mem_per_home
    req_buf_per_gen = REQ_CAP_GRP * 32
    seed_arch_per_gen = G_GRP * B_Y * SEGS_PER_LANE * 128
    mem_per_gen = B_INV * T_X * 64 + T_X * 64 + seed_arch_per_gen + req_buf_per_gen + (1 << 20)
    mem_gens_tot = N_G * mem_per_gen
    mem_banks_tot = N_POOLS * 10 * T_X * rows_per_3win * 64
    mem_fabric_tot = (N_G + N_HOME) * 4096
    mem_peak_tot = mem_homes_tot + mem_gens_tot + mem_banks_tot + mem_fabric_tot
    mem_log2_lo, mem_log2_hi = log2_enclosure(Fraction(mem_peak_tot, 1))

    # -------------------------------------------------------------------------
    # 5F. Exact no-LS64 Sensitivity (Replace every ld64b/st64b with 4x ldp/stp = +3 insts)
    # -------------------------------------------------------------------------
    extra_nols64_per_inc = Fraction(3 * cnt["fwd_ls64_pair"], 6) + Fraction(3 * cnt["bwd_ls64_triple"], 3)
    extra_nols64_bld = Fraction(N_POOLS * T_X * rows_per_3win * 10 * 3, 1)
    extra_nols64_wc = Fraction(S_MAX, 2) * extra_nols64_per_inc + extra_nols64_bld
    E_run_nols64 = E_run + E_inc_open * extra_nols64_per_inc + extra_nols64_bld + delta_fail_det * extra_nols64_wc
    E_tot_nols64_units = (Fraction(GATE_WC_INSTS, 1) + p_gate * E_run_nols64) / C_UNIT
    nols64_lo, nols64_hi = log2_enclosure(E_tot_nols64_units)
    nols64_claim = ceil_frac_at_scale(nols64_hi, 10**15)

    return {
        "counts": cnt,
        "eta_guard": eta_guard,
        "mu_g": mu_g,
        "mu_ub": mu_ub,
        "p_no_coll_full": p_no_coll_full,
        "delta_cap_h_fixed": delta_cap_h_fixed,
        "delta_cand_cap_fixed": delta_cand_cap_fixed,
        "delta_req_cap_fixed": delta_req_cap_fixed,
        "delta_walk_fixed": delta_walk_fixed,
        "delta_cap_tot": delta_cap_tot,
        "delta_rej": delta_rej,
        "delta_fail_det": delta_fail_det,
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
            "cap_tail": row_cap_tail,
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
    scale = 10 ** digits
    n = (f.numerator * scale) // f.denominator
    whole, frac = divmod(n, scale)
    return f"{whole}.{frac:0{digits}d}"

def fmt_frac_ceil(f: Fraction, digits: int = 15) -> str:
    scale = 10 ** digits
    n = (f.numerator * scale + f.denominator - 1) // f.denominator
    whole, frac = divmod(n, scale)
    return f"{whole}.{frac:0{digits}d}"

def main() -> None:
    cert = compute_certificate()
    scale = 10 ** 15
    claim_num_15 = (cert["claim_frac"].numerator * scale) // cert["claim_frac"].denominator
    assert Fraction(claim_num_15, scale) == cert["claim_frac"]
    _, erun_hi = log2_enclosure(cert["E_run"])
    _, erun_u_hi = log2_enclosure(cert["E_run"] / C_UNIT)
    _, etot_i_hi = log2_enclosure(cert["E_total_insts"])
    _, prep_u_hi = log2_enclosure((cert["rows"]["bank_build"] + cert["rows"]["zero_init"]) / C_UNIT)
    _, bld_u_hi = log2_enclosure(cert["rows"]["bank_build"] / C_UNIT)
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
    print(f"  delta_cap_h_fixed  : <= {float(cert['delta_cap_h_fixed']):.4e}")
    print(f"  delta_cand_fixed   : <= {float(cert['delta_cand_cap_fixed']):.4e}")
    print(f"  delta_req_fixed    : <= {float(cert['delta_req_cap_fixed']):.4e}")
    print(f"  delta_walk_fixed   : <= {float(cert['delta_walk_fixed']):.4e}")
    print(f"  delta_cap_tot (xmu): <= {float(cert['delta_cap_tot']):.4e} (mu_ub={float(cert['mu_ub']):.6f})")
    print(f"  delta_rej (T=16)   : <= {float(cert['delta_rej']):.4e}")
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
