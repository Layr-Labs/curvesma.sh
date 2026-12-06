#!/usr/bin/env python3
"""Exact pure-Fraction rational certificate for voronoi-glv6-v1 (bls12-381-g1-ecdlp-plain).

Zero floating-point arithmetic is used anywhere in this certificate: pi, sqrt(3),
Eisenstein disk lattice-point bounds, hexagonal Voronoi rounding radii, 3-wise
Vandermonde conditional Chebyshev bounds (including multiplicity-6 giant orbit
classes), and base-2 logarithm enclosures are computed strictly over Python
fractions.Fraction and exact integer math.isqrt.
"""

from __future__ import annotations
import sys
sys.dont_write_bytecode = True

from fractions import Fraction
import math
from typing import Dict, Tuple

# =============================================================================
# 1. Protected BLS12-381 Constants (tracks/bls12-381-g1-ecdlp-plain/target-profile.json)
# =============================================================================
U_PARAM = -0xD201000000010000
P = 0x1A0111EA397FE69A4B1BA7B6434BACD764774B84F38512BF6730D2A0F6B0F6241EABFFFEB153FFFFB9FEFFFFFFFFAAAB
R = 0x73EDA753299D7D483339D80809A1D80553BDA402FFFE5BFEFFFFFFFF00000001
P0_X = 0x17F1D3A73197D7942695638C4FA9AC0FC3688C4F9774B905A14E3A3F171BAC586C55E83FF97A1AEFFB3AF00ADB22C6BB
P0_Y = 0x08B3F481E3AAA0F1A09E30ED741D8AE4FCF5E095D5D00AF600DB18CB2C04B3EDD03CC744A2888AE40CAA232946C5E7E1

# Explicit 320-bit cube root of unity omega_1 in F_p:
#   phi_1(x, y) = (omega_1 * x mod p, y) == [-u^2 mod r] P == [-ZETA_R] P on G1
OMEGA_1 = -U_PARAM**5 + 3 * U_PARAM**4 - 3 * U_PARAM**3 + U_PARAM - 2
ZETA_R = (U_PARAM * U_PARAM) % R
assert pow(OMEGA_1, 3, P) == 1 and OMEGA_1 % P != 1
assert (ZETA_R * ZETA_R - ZETA_R + 1) % R == 0

C_UNIT = 2000  # Reference BLS12-381 G1 addition normalization constant (COST_MODEL.md)


# =============================================================================
# 2. Certified Rational Enclosures for sqrt(3), pi, and log2 (Zero Float)
# =============================================================================
SQRT3_LO = Fraction(1732050807568877293, 10**18)
SQRT3_HI = Fraction(1732050807568877294, 10**18)
assert SQRT3_LO * SQRT3_LO < 3 < SQRT3_HI * SQRT3_HI


def atan_recip_bounds(m_inv: int, pairs: int = 12) -> Tuple[Fraction, Fraction]:
    """Rigorous alternating-series enclosure for arctan(1 / m_inv), m_inv >= 2."""
    x = Fraction(1, m_inv)
    x2 = x * x
    s = Fraction(0, 1)
    pwr = x
    for k in range(pairs):
        t_pos = pwr / (4 * k + 1)
        pwr *= x2
        t_neg = pwr / (4 * k + 3)
        pwr *= x2
        s += t_pos - t_neg
    # Next omitted term is +pwr / (4*pairs + 1); alternating decreasing terms give [s, s + next]
    lo = s
    hi = s + pwr / (4 * pairs + 1)
    assert lo < hi
    return lo, hi


def pi_enclosure() -> Tuple[Fraction, Fraction]:
    """Machin identity pi = 16*arctan(1/5) - 4*arctan(1/239)."""
    a5_lo, a5_hi = atan_recip_bounds(5, pairs=14)
    a239_lo, a239_hi = atan_recip_bounds(239, pairs=6)
    return 16 * a5_lo - 4 * a239_hi, 16 * a5_hi - 4 * a239_lo


PI_LO, PI_HI = pi_enclosure()
assert Fraction(3141592653589793, 10**15) < PI_LO < PI_HI < Fraction(3141592653589794, 10**15)


def ln_enclosure(x: Fraction, terms: int = 48) -> Tuple[Fraction, Fraction]:
    assert x > 0
    e = x.numerator.bit_length() - x.denominator.bit_length()
    m = x / (Fraction(1 << e, 1) if e >= 0 else Fraction(1, 1 << (-e)))
    while m >= Fraction(4, 3):
        m /= 2
        e += 1
    while m < Fraction(2, 3):
        m *= 2
        e -= 1

    def atanh_bounds(u: Fraction, n_terms: int) -> Tuple[Fraction, Fraction]:
        u2 = u * u
        power = u
        s = Fraction(0, 1)
        for k in range(n_terms):
            s += power / (2 * k + 1)
            power *= u2
        rem_hi = (abs(power) / (2 * n_terms + 1)) / (Fraction(1, 1) - u2)
        lo = 2 * (s - rem_hi) if u < 0 else 2 * s
        hi = 2 * s if u < 0 else 2 * (s + rem_hi)
        return lo, hi

    u_m = (m - 1) / (m + 1)
    ln_m_lo, ln_m_hi = atanh_bounds(u_m, terms)
    ln2_lo, ln2_hi = atanh_bounds(Fraction(1, 3), terms + 8)
    if e >= 0:
        return ln_m_lo + e * ln2_lo, ln_m_hi + e * ln2_hi
    return ln_m_lo + e * ln2_hi, ln_m_hi + e * ln2_lo


def log2_enclosure(x: Fraction) -> Tuple[Fraction, Fraction]:
    ln_x_lo, ln_x_hi = ln_enclosure(x)
    ln2_lo, ln2_hi = ln_enclosure(Fraction(2, 1))
    if ln_x_lo >= 0:
        return ln_x_lo / ln2_hi, ln_x_hi / ln2_lo
    return ln_x_lo / ln2_lo, ln_x_hi / ln2_hi


def ceil_frac(x: Fraction, scale: int = 10**12) -> Fraction:
    return Fraction((x.numerator * scale + x.denominator - 1) // x.denominator, scale)


# =============================================================================
# 3. Hexagonal Eisenstein Voronoi Parameters & Cluster Geometry
# =============================================================================
# Disk D_cut = {(a, b) in Z^2 : a^2 + a*b + b^2 <= R_CUT}:
# Choose R_CUT = ceil(1112 / 10000 * R) < (R - 1) // 4, so 4 * R_CUT < R => 100% injective in Z_r!
R_CUT = (1112 * R + 9999) // 10000
assert 4 * R_CUT < R

# Scale m = 2^64 - 2: ensures every (Delta_a, Delta_b) in B_+ satisfies
# 1 <= Delta_a <= 2^63 - 1 and 0 <= Delta_b <= 2^63 - 1, packing (valid_1b, da_63b, db_63b) in 127 bits!
M_SCALE = (1 << 64) - 2
assert M_SCALE % 2 == 0

# Rigorous integer upper bound R_Q >= (sqrt(R_CUT)/M_SCALE + 1/sqrt(3))^2:
SQRT_RCUT_LO = math.isqrt(R_CUT)
SQRT_RCUT_HI = SQRT_RCUT_LO + 1
assert SQRT_RCUT_LO * SQRT_RCUT_LO <= R_CUT < SQRT_RCUT_HI * SQRT_RCUT_HI

RQ_RAD_HI = Fraction(SQRT_RCUT_HI, M_SCALE) + Fraction(1, 1) / SQRT3_LO
RQ_FRAC_HI = RQ_RAD_HI * RQ_RAD_HI
R_Q = (RQ_FRAC_HI.numerator + RQ_FRAC_HI.denominator - 1) // RQ_FRAC_HI.denominator
# Verify giant injectivity: 4 * R_Q < R => q |-> m*q mod r is injective on Q, so giant orbit multiplicity <= 6!
assert 4 * R_Q < R

# 2D Mesh of N_NODES = 2^72 scalar 64-bit AArch64 processors (SIDE = 2^36 x 2^36)
SIDE_BITS = 36
SIDE = 1 << SIDE_BITS
N_NODES = SIDE * SIDE              # 2^72 processors

# Cyclic horizontal sub-segment width W_SEG = 2^19 = 524,288 steps (exact multiple of B_BATCH = 2,048):
B_BATCH = 2048
W_SEG = 1 << 19
assert W_SEG % B_BATCH == 0

# Local flat 64-bit hash table per node:
# BKTS_PER_NODE = 2^54 buckets x 16 slots x 32B = 2^63 B = 8.00 EiB/node (< 2^64 B!)
BKTS_PER_NODE_BITS = 54
BKTS_PER_NODE = 1 << BKTS_PER_NODE_BITS
SLOTS_PER_BKT = 16
BYTES_PER_SLOT = 32
BKT_BYTES = SLOTS_PER_BKT * BYTES_PER_SLOT      # 512 B (2 x 256B DC ZVA lines)
GLOBAL_BKTS = N_NODES * BKTS_PER_NODE           # 2^126 buckets globally
BKT_TAG_BITS = 2 * SIDE_BITS + BKTS_PER_NODE_BITS + 128  # 72 + 54 + 128 = 254 < 380
assert BKT_TAG_BITS < P.bit_length() - 4
WIRE_SLOT_BYTES = 64

T_REJ = 64
CAND_CAP = 64

# =============================================================================
# 4. Analytical Scalar AArch64 Instruction Bounds (derived in machine.md)
# =============================================================================
FP_ADD_INSTS = 64
FP_MUL_INSTS = 480
FP_SQR_INSTS = 384
FP_INV_INSTS = 381 * FP_SQR_INSTS + 381 * FP_MUL_INSTS + 16384  # 345,568 insts
G1_PROJ_ADD_INSTS = 16 * FP_MUL_INSTS + 32 * FP_ADD_INSTS + 512  # <= 10,240 insts per complete proj op

# Guarded batched affine G1 step (+P0 on baby segments, -[m]P0 on giant segments):
# Needs full (x3, y3) carried across steps: 5M + 1S + 6A + 96 guard/copy = 3,264 insts + FP_INV / 2,048.
# Segment start initialization [a0 + b0*u^2]P0 (<= 510 proj G1 ops <= 5,222,400 insts) amortized over W_SEG = 2^19:
SEG_INIT_INSTS = 510 * G1_PROJ_ADD_INSTS  # 5,222,400 insts (charged ONCE per W_SEG = 524,288-step block = 9.96 insts/step)
STEP_ARITH_EXACT = (
    Fraction(5 * FP_MUL_INSTS + FP_SQR_INSTS + 6 * FP_ADD_INSTS + 96, 1)
    + Fraction(FP_INV_INSTS, B_BATCH)
    + Fraction(SEG_INIT_INSTS, W_SEG)
)

# 1-Mul Montgomery 6-Way GLV Canonicalizer (800 insts) + 3-Wise Vandermonde Hash h_3(K) (1,152 insts):
CANON_AND_HASH_INSTS = 800 + 1152  # 1,952 insts

# Direct O(1) Indexed Scatter + 2-Hop Lockstep XOR Exchange + 16-Slot Home Bucket Op:
ROUTE_AND_BKT_INSTS = 48 + 64 + 64 + 64 + 160  # 400 insts


# =============================================================================
# 5. Complete Certificate Computation
# =============================================================================
def compute_certificate() -> Dict[str, object]:
    # 5A. Exact Gauss Lattice-Point Bounds on |D_cut|, |B_+|, and |Q|
    # Lower bound on |D_cut|: (2*pi / sqrt(3)) * (sqrt(R_CUT) - 1/sqrt(3))^2
    rad_dcut_lo = Fraction(SQRT_RCUT_LO, 1) - Fraction(1, 1) / SQRT3_LO
    assert rad_dcut_lo > 0
    dcut_lb_frac = (2 * PI_LO / SQRT3_HI) * (rad_dcut_lo * rad_dcut_lo)
    dcut_card_lb = dcut_lb_frac.numerator // dcut_lb_frac.denominator

    # Upper bound on |B_+|:
    # B_+ = {(da, db) : da >= 1, db >= 0, 2*da + db <= m, da + 2*db <= m}.
    # Exact area of {0 <= x, 0 <= y, 2x+y <= m, x+2y <= m} is m^2 / 6; summing integer row caps:
    # sum_{db=0}^{floor(m/3)} floor((m-db)/2) + sum_{db=floor(m/3)+1}^{floor((m-1)/2)} (m - 2*db) <= m^2 // 6 + m!
    # Let us compute the EXACT closed-form sum of those two arithmetic progressions!
    k1 = M_SCALE // 3
    # For db in 0..k1: floor((m - db)/2). Split even and odd db:
    n_even = k1 // 2 + 1
    n_odd = (k1 + 1) // 2
    # m is even: floor((m - 2j)/2) = m//2 - j; floor((m - (2j+1))/2) = m//2 - 1 - j
    sum1 = n_even * (M_SCALE // 2) - n_even * (n_even - 1) // 2 + n_odd * (M_SCALE // 2 - 1) - n_odd * (n_odd - 1) // 2
    k2 = (M_SCALE - 1) // 2
    n2 = max(0, k2 - k1)
    # db = k1 + 1 .. k2: sum (m - 2*db) = n2 * m - 2 * n2 * (k1 + 1 + k2) // 2
    sum2 = n2 * M_SCALE - n2 * (k1 + 1 + k2)
    b_plus_exact = sum1 + sum2

    # Upper bound on |Q| = #{qa^2 + qa*qb + qb^2 <= R_Q}:
    # Disjoint unit Voronoi hexagons (area sqrt(3)/2, circumradius 1/sqrt(3)) around Q lie inside B(0, sqrt(R_Q) + 1/sqrt(3)):
    sqrt_rq_lo = math.isqrt(R_Q)
    sqrt_rq_hi = sqrt_rq_lo if sqrt_rq_lo * sqrt_rq_lo == R_Q else sqrt_rq_lo + 1
    rad_q_hi = Fraction(sqrt_rq_hi, 1) + Fraction(1, 1) / SQRT3_LO
    q_ub_frac = (2 * PI_HI / SQRT3_LO) * (rad_q_hi * rad_q_hi)
    q_card_ub = (q_ub_frac.numerator + q_ub_frac.denominator - 1) // q_ub_frac.denominator

    # Exact unimodal cyclic (row mod SIDE, block mod SIDE) worst-case block counts per node:
    l0_b = M_SCALE // 2
    rows_per_r_b = (M_SCALE // 2 + 1 + SIDE - 1) // SIDE
    blocks_node_b = (b_plus_exact // SIDE + l0_b) // (SIDE * W_SEG) + rows_per_r_b + 1
    baby_per_node = blocks_node_b * W_SEG
    m_baby_padded = N_NODES * baby_per_node

    b_q_lim = math.isqrt((4 * R_Q) // 3)
    l_max_q = 2 * sqrt_rq_hi + 1
    rows_per_r_q = (2 * b_q_lim + 1 + SIDE - 1) // SIDE
    blocks_node_q = (q_card_ub // SIDE + 2 * l_max_q) // (SIDE * W_SEG) + rows_per_r_q + 2
    giant_per_node = blocks_node_q * W_SEG
    h_giant_padded = N_NODES * giant_per_node

    # 5B. Per-Node Flat 64-Bit Memory Layout (Strictly < 2^64 B / node!)
    hh_bytes = BKTS_PER_NODE * BKT_BYTES                           # 8.0000 EiB (2^63 B)
    mu_hop_baby = max(64, (baby_per_node + SIDE - 1) // SIDE)
    c_link_baby = 2 * mu_hop_baby
    mu_hop_giant = max(64, (giant_per_node + SIDE - 1) // SIDE)
    c_link_giant = 2 * mu_hop_giant
    c_link_max = max(c_link_baby, c_link_giant)

    stage_bytes = 2 * SIDE * c_link_max * WIRE_SLOT_BYTES          # ~0.48 EiB double-buffered wire packets
    peer_cnt_bytes = 2 * SIDE * 8                                  # 1.00 TiB peer counters
    cand_bytes = CAND_CAP * 64                                     # 4 KiB match buffer
    scratch_bytes = 1 << 28                                        # 256 MiB code + batch scratch + stacks

    per_node_bytes = hh_bytes + stage_bytes + peer_cnt_bytes + cand_bytes + scratch_bytes
    assert per_node_bytes < (1 << 64), f"Exceeds 64-bit address space: {per_node_bytes}"
    cluster_bytes = N_NODES * per_node_bytes

    # 5C. Unconditional Success Probability Lower Bound (Zero Heuristics!)
    # Every x in Phi(D_cut) \subseteq Z_r is covered (x = 0 directly at startup; x = m*q via G_q == O check;
    # nonzero remainder via exact 6-fold mu_6 rotation into B_+). Since Phi is 100% injective on D_cut:
    p_cov = Fraction(dcut_card_lb, R)

    q_peer = Fraction((P + SIDE - 1) // SIDE, P)
    q_node = Fraction((P + N_NODES - 1) // N_NODES, P)
    q_bkt = Fraction((P + GLOBAL_BKTS - 1) // GLOBAL_BKTS, P)
    q_bkt_tag128 = Fraction((P + (1 << BKT_TAG_BITS) - 1) // (1 << BKT_TAG_BITS), P)

    # Baby keys K_tilde on B_+ are 100% pairwise distinct (multiplicity 1):
    mu_h1_b = Fraction(baby_per_node - 1, 1) * q_peer
    delta_h1_b = mu_h1_b / ((Fraction(c_link_baby - 1, 1) - mu_h1_b) ** 2)

    mu_h2_b = Fraction(SIDE * baby_per_node - 1, 1) * q_node
    delta_h2_b = mu_h2_b / ((Fraction(c_link_baby - 1, 1) - mu_h2_b) ** 2)

    # Giant keys K_tilde on Q have orbit collision multiplicity <= 6 (since 4*R_Q < R => q |-> m*q mod r injective):
    # Conditional variance is <= 6 * mu, and up to 5 sibling steps of q* can share K_tilde(G_{q*}):
    mu_h1_g = Fraction(giant_per_node - 1, 1) * q_peer
    delta_h1_g = (6 * mu_h1_g) / ((Fraction(c_link_giant - 6, 1) - mu_h1_g) ** 2)

    mu_h2_g = Fraction(SIDE * giant_per_node - 1, 1) * q_node
    delta_h2_g = (6 * mu_h2_g) / ((Fraction(c_link_giant - 6, 1) - mu_h2_g) ** 2)

    # Home 16-slot bucket overflow across |B_+| pairwise-distinct baby keys:
    mu_bkt = Fraction(b_plus_exact - 1, 1) * q_bkt
    assert mu_bkt < Fraction(SLOTS_PER_BKT - 1, 1)
    delta_bkt = mu_bkt / ((Fraction(SLOTS_PER_BKT - 1, 1) - mu_bkt) ** 2)

    # Global 254-bit (global_bkt + tag128) false-positive candidate cap (CAND_CAP = 64; reserve 6 slots for true orbit):
    exp_false_matches = Fraction(b_plus_exact * q_card_ub, 1) * q_bkt_tag128
    delta_cand_cap = exp_false_matches / (CAND_CAP - 6)

    # Startup rejection sampling for (c2, c1, c0) in F_p^3:
    p_rej_once = Fraction((1 << 384) - P, 1 << 384)
    delta_rej = 3 * (p_rej_once ** T_REJ)

    delta_hash_tot = (
        delta_h1_b + delta_h2_b + delta_h1_g + delta_h2_g
        + delta_bkt + delta_cand_cap + delta_rej
    )
    p_success_lb = p_cov * (Fraction(1, 1) - delta_hash_tot)
    assert p_success_lb >= Fraction(39, 100), f"Success probability < 0.39: {float(p_success_lb)}"

    # 5D. Complete All-Path Deterministic Worst-Case Instruction Ledger
    # (1) Startup input validation (T == O check, curve + [r]T == O), -[m]P0 precomp, & coin broadcast:
    w_setup = Fraction(N_NODES * 4096 + (1 << 32), 1)

    # (2) DC ZVA Zeroing of HH_TABLE + STAGE_TX_RX + PEER_CNT (4 insts per 256B cache line):
    zva_bytes_per_node = hh_bytes + stage_bytes + peer_cnt_bytes
    w_zero_mem = Fraction(N_NODES * ((zva_bytes_per_node // 256) * 4), 1)

    # (3) Baby + Giant Padded Lockstep Voronoi Steps + Global <= 3 Exceptional Giant Lanes:
    step_insts = STEP_ARITH_EXACT + Fraction(CANON_AND_HASH_INSTS + ROUTE_AND_BKT_INSTS, 1)
    w_baby_steps = Fraction(m_baby_padded, 1) * step_insts
    w_giant_steps = Fraction(h_giant_padded, 1) * step_insts + Fraction(3 * 524288, 1)

    # (4) 2D Binary-Tree Candidate Gather + 6-Endomorphism Check + Final [x]P0 == T Verification:
    w_verify = Fraction(N_NODES * (CAND_CAP * 4096) + (1 << 40), 1)

    # Preprocessing includes setup + DC ZVA zeroing + full baby-table construction & routing!
    # Wait: T-independent work is w_setup_indep + w_zero_mem + w_baby_steps; report complete pre-giant work as preprocessing:
    w_prep_insts = w_setup + w_zero_mem + w_baby_steps
    w_total_insts = w_prep_insts + w_giant_steps + w_verify

    w_prep_units = w_prep_insts / C_UNIT
    w_total_units = w_total_insts / C_UNIT

    # H + R/C reference-operation sensitivity (charging 1 batched G1 add as H=1 + remaining R/2000):
    non_add_step_insts = (
        Fraction(96, 1) + Fraction(FP_INV_INSTS, B_BATCH) + Fraction(SEG_INIT_INSTS, W_SEG)
        + Fraction(CANON_AND_HASH_INSTS + ROUTE_AND_BKT_INSTS, 1)
    )
    w_total_units_ref_h = (
        (w_setup + w_zero_mem + w_verify + Fraction(3 * 524288, 1)) / C_UNIT
        + Fraction(m_baby_padded + h_giant_padded, 1) * (Fraction(1, 1) + non_add_step_insts / C_UNIT)
    )
    _, ref_h_l2_hi = log2_enclosure(w_total_units_ref_h)

    tot_l2_lo, tot_l2_hi = log2_enclosure(w_total_units)
    prep_l2_lo, prep_l2_hi = log2_enclosure(w_prep_units)
    mem_l2_lo, mem_l2_hi = log2_enclosure(Fraction(cluster_bytes, 1))
    node_mem_l2_lo, node_mem_l2_hi = log2_enclosure(Fraction(per_node_bytes, 1))

    score_frac = ceil_frac(tot_l2_hi, 10**12)
    assert tot_l2_lo < tot_l2_hi <= score_frac

    return {
        "score_frac": score_frac,
        "ref_h_log2_hi": ceil_frac(ref_h_l2_hi, 10**9),
        "time_log2_lo": tot_l2_lo,
        "time_log2_hi": tot_l2_hi,
        "prep_log2_hi": ceil_frac(prep_l2_hi, 10**9),
        "mem_cluster_bytes": cluster_bytes,
        "mem_cluster_log2_hi": ceil_frac(mem_l2_hi, 10**9),
        "mem_node_bytes": per_node_bytes,
        "mem_node_log2_hi": ceil_frac(node_mem_l2_hi, 10**9),
        "p_success_lb": p_success_lb,
        "p_cov": p_cov,
        "delta_hash_tot": delta_hash_tot,
        "dcut_card_lb": dcut_card_lb,
        "b_plus_exact": b_plus_exact,
        "q_card_ub": q_card_ub,
        "m_baby_padded": m_baby_padded,
        "h_giant_padded": h_giant_padded,
        "c_link_baby": c_link_baby,
        "c_link_giant": c_link_giant,
        "step_insts": step_insts,
        "step_units": step_insts / C_UNIT,
        "w_prep_insts": w_prep_insts,
        "w_total_insts": w_total_insts,
        "w_total_units": w_total_units,
    }


if __name__ == "__main__":
    cert = compute_certificate()
    sf = cert["score_frac"]
    print(f"Certified time_log2         <= {float(sf):.12f}  ({sf.numerator} / {sf.denominator})")
    print(f"H+R/C sensitivity log2      <= {float(cert['ref_h_log2_hi']):.9f}")
    print(f"Preprocessing log2          <= {float(cert['prep_log2_hi']):.9f}")
    print(f"Cluster RAM log2 B          <= {float(cert['mem_cluster_log2_hi']):.9f}  (per-node <= {float(cert['mem_node_log2_hi']):.6f} < 64)")
    print(f"Success prob LB             >= {float(cert['p_success_lb']):.9f}  (p_cov >= {float(cert['p_cov']):.6f}, delta <= {float(cert['delta_hash_tot']):.3e})")
    print(f"Step cost                   =  {float(cert['step_insts']):.2f} insts = {float(cert['step_units']):.4f} G1 units")
    print(f"log2(|B_+|) = {math.log2(cert['b_plus_exact']):.4f}, log2(m_baby_padded) = {math.log2(cert['m_baby_padded']):.4f}, log2(h_giant_padded) = {math.log2(cert['h_giant_padded']):.4f}")
