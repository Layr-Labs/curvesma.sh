#!/usr/bin/env python3
"""Exact pure-Fraction rational certificate for voronoi-z12-gt-v1 (bls12-381-fixed-g2-invert-g1).

Zero floating-point arithmetic is used anywhere in this certificate: pi, sqrt(2/3),
sqrt(3), 4D cyclotomic ball lattice-point bounds, 3-step unimodal Riemann-decimation
caps, 32-mul 12-way Frobenius canonicalization, alpha-compressed 3-wise Vandermonde
Chebyshev bounds (including multiplicity-12 giant orbit classes and 3/p linear-hash
collision variance), and base-2 logarithm enclosures use strictly fractions.Fraction
and exact integer math.isqrt.
"""

from __future__ import annotations
import sys
sys.dont_write_bytecode = True

from fractions import Fraction
import math
from typing import Dict, Tuple

# =============================================================================
# 1. Protected BLS12-381 Constants (tracks/bls12-381-fixed-g2-invert-g1/target-profile.json)
# =============================================================================
TRACK_ID = "bls12-381-fixed-g2-invert-g1"
U_PARAM = -0xD201000000010000
ATE_LOOP = 0xD201000000010000
P = 0x1A0111EA397FE69A4B1BA7B6434BACD764774B84F38512BF6730D2A0F6B0F6241EABFFFEB153FFFFB9FEFFFFFFFFAAAB
R = 0x73EDA753299D7D483339D80809A1D80553BDA402FFFE5BFEFFFFFFFF00000001
assert (3 * P - (U_PARAM - 1) ** 2 * R - 3 * U_PARAM) == 0
assert P % R == U_PARAM % R

OMEGA_1 = -U_PARAM**5 + 3 * U_PARAM**4 - 3 * U_PARAM**3 + U_PARAM - 2
assert pow(OMEGA_1, 3, P) == 1 and OMEGA_1 % P != 1

C_UNIT = 20000  # Reference dense Fp12 multiplication constant (COST_MODEL.md)

# =============================================================================
# 2. Certified Rational Enclosures for sqrt(3), sqrt(2/3), pi, and log2
# =============================================================================
SQRT3_LO = Fraction(1732050807568877293, 10**18)
SQRT3_HI = Fraction(1732050807568877294, 10**18)
assert SQRT3_LO * SQRT3_LO < 3 < SQRT3_HI * SQRT3_HI

SQRT23_LO = Fraction(816496580927726032, 10**18)
SQRT23_HI = Fraction(816496580927726033, 10**18)
assert 3 * SQRT23_LO * SQRT23_LO < 2 < 3 * SQRT23_HI * SQRT23_HI


def atan_recip_bounds(m_inv: int, pairs: int = 12) -> Tuple[Fraction, Fraction]:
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
    return s, s + pwr / (4 * pairs + 1)


def pi_enclosure() -> Tuple[Fraction, Fraction]:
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
# 3. 4D Cyclotomic Z[zeta_12] Voronoi Parameters & Cluster Geometry
# =============================================================================
R_CUT = (U_PARAM * U_PARAM - 1) // 4
assert 4 * R_CUT < U_PARAM * U_PARAM

M_SCALE = 4_790_000_000
assert M_SCALE % 2 == 0

SQRT_RCUT_LO = math.isqrt(R_CUT)
SQRT_RCUT_HI = SQRT_RCUT_LO + 1
assert SQRT_RCUT_LO * SQRT_RCUT_LO <= R_CUT < SQRT_RCUT_HI * SQRT_RCUT_HI

RQ_RAD_HI = Fraction(SQRT_RCUT_HI, M_SCALE) + SQRT23_HI
RQ_FRAC_HI = RQ_RAD_HI * RQ_RAD_HI
R_Q = (RQ_FRAC_HI.numerator + RQ_FRAC_HI.denominator - 1) // RQ_FRAC_HI.denominator
assert 4 * R_Q < U_PARAM * U_PARAM
B_Q_LIM = math.isqrt((4 * R_Q) // 3)
assert B_Q_LIM < (1 << 31) - 1

SIDE_BITS = 36
SIDE = 1 << SIDE_BITS
N_NODES = SIDE * SIDE
S3_STRIDE = 1 << 24
assert S3_STRIDE ** 3 == N_NODES

BKTS_PER_NODE_BITS = 54
BKTS_PER_NODE = 1 << BKTS_PER_NODE_BITS
SLOTS_PER_BKT = 16
BYTES_PER_SLOT = 32
BKT_BYTES = SLOTS_PER_BKT * BYTES_PER_SLOT
GLOBAL_BKTS = N_NODES * BKTS_PER_NODE
BKT_TAG_BITS = 2 * SIDE_BITS + BKTS_PER_NODE_BITS + 128
assert BKT_TAG_BITS < P.bit_length() - 4
WIRE_SLOT_BYTES = 64

T_REJ = 128
CAND_CAP = 64

# =============================================================================
# 4. Per-Step Reference Operation + Scalar AArch64 Instruction Bounds
# =============================================================================
FP_ADD_INSTS = 64
FP_MUL_INSTS = 480
FP_SQR_INSTS = 384

FP12_KARATSUBA_INSTS = 54 * FP_MUL_INSTS + 180 * FP_ADD_INSTS + 1664  # 39,104 insts
EXTRA_STEP_INSTS = 384 + 21504 + 7136 + 400                           # 29,424 insts


# =============================================================================
# 5. Complete Certificate Computation
# =============================================================================
def compute_certificate() -> Dict[str, object]:
    rad_b4_lo = Fraction(SQRT_RCUT_LO, 1) - SQRT23_HI
    assert rad_b4_lo > 0
    b4_lb_frac = (2 * PI_LO * PI_LO / 3) * (rad_b4_lo ** 4)
    b4_card_lb = b4_lb_frac.numerator // b4_lb_frac.denominator

    k1 = M_SCALE // 3
    n_even = k1 // 2 + 1
    n_odd = (k1 + 1) // 2
    sum1 = (
        n_even * (M_SCALE // 2) - n_even * (n_even - 1) // 2
        + n_odd * (M_SCALE // 2 - 1) - n_odd * (n_odd - 1) // 2
    )
    k2 = (M_SCALE - 1) // 2
    n2 = max(0, k2 - k1)
    sum2 = n2 * M_SCALE - n2 * (k1 + 1 + k2)
    b_plus_exact = sum1 + sum2
    b12_plus_exact = 3 * b_plus_exact * b_plus_exact + b_plus_exact
    assert b12_plus_exact < (1 << 126)

    baby_per_node = (b12_plus_exact + N_NODES - 1) // N_NODES
    m_baby_total = N_NODES * baby_per_node
    baby_intervals_total = b_plus_exact * (3 * M_SCALE + 4) + N_NODES

    sqrt_rq_lo = math.isqrt(R_Q)
    sqrt_rq_hi = sqrt_rq_lo if sqrt_rq_lo * sqrt_rq_lo == R_Q else sqrt_rq_lo + 1
    rad_q4_hi = Fraction(sqrt_rq_hi, 1) + SQRT23_HI
    q4_ub_frac = (2 * PI_HI * PI_HI / 3) * (rad_q4_hi ** 4)
    q4_card_ub = (q4_ub_frac.numerator + q4_ub_frac.denominator - 1) // q4_ub_frac.denominator

    k3 = (2 * B_Q_LIM + 1 + S3_STRIDE - 1) // S3_STRIDE
    rq_32_hi = R_Q * sqrt_rq_hi
    term_main = Fraction(2 * R_Q * R_Q, 3 * (S3_STRIDE ** 3)) * PI_HI * PI_HI
    term_e32 = (Fraction(2, S3_STRIDE) * PI_HI / SQRT3_LO) * Fraction(8 * rq_32_hi, 3 * S3_STRIDE)
    term_rq = (Fraction(2, S3_STRIDE) * PI_HI / SQRT3_LO) * Fraction(2 * k3 * R_Q, 1)
    term_tail = Fraction((k3 * k3) * (4 * sqrt_rq_hi + k3), 1)
    giant_node_frac = term_main + term_e32 + term_rq + term_tail
    giant_per_node = (giant_node_frac.numerator + giant_node_frac.denominator - 1) // giant_node_frac.denominator
    h_giant_padded = N_NODES * giant_per_node
    giant_intervals_total = N_NODES * (k3 ** 3)

    hh_bytes = BKTS_PER_NODE * BKT_BYTES
    mu_hop_baby = max(64, (baby_per_node + SIDE - 1) // SIDE)
    c_link_baby = 2 * mu_hop_baby
    mu_hop_giant = max(64, (giant_per_node + SIDE - 1) // SIDE)
    c_link_giant = 2 * mu_hop_giant
    c_link_max = max(c_link_baby, c_link_giant)

    stage_bytes = 2 * SIDE * c_link_max * WIRE_SLOT_BYTES
    peer_cnt_bytes = 2 * SIDE * 8
    cand_bytes = CAND_CAP * 64
    scratch_bytes = 1 << 28

    per_node_bytes = hh_bytes + stage_bytes + peer_cnt_bytes + cand_bytes + scratch_bytes
    assert per_node_bytes < (1 << 64)
    cluster_bytes = N_NODES * per_node_bytes

    p_cov = Fraction(b4_card_lb, R)

    q_peer = Fraction((P + SIDE - 1) // SIDE, P)
    q_node = Fraction((P + N_NODES - 1) // N_NODES, P)
    q_bkt = Fraction((P + GLOBAL_BKTS - 1) // GLOBAL_BKTS, P)
    q_bkt_tag128 = Fraction((P + (1 << BKT_TAG_BITS) - 1) // (1 << BKT_TAG_BITS), P)
    lin_coll_pair = Fraction(3, P)

    n_b1 = baby_per_node - 1
    mu_h1_b = Fraction(n_b1, 1) * q_peer
    var_h1_b = mu_h1_b + Fraction(n_b1 * max(0, n_b1 - 1), 1) * lin_coll_pair
    delta_h1_b = var_h1_b / ((Fraction(c_link_baby - 1, 1) - mu_h1_b) ** 2)

    n_b2 = SIDE * baby_per_node - 1
    mu_h2_b = Fraction(n_b2, 1) * q_node
    var_h2_b = mu_h2_b + Fraction(n_b2 * max(0, n_b2 - 1), 1) * lin_coll_pair
    delta_h2_b = var_h2_b / ((Fraction(c_link_baby - 1, 1) - mu_h2_b) ** 2)

    n_g1 = giant_per_node - 1
    mu_h1_g = Fraction(n_g1, 1) * q_peer
    var_h1_g = 12 * mu_h1_g + Fraction(n_g1 * max(0, n_g1 - 1), 1) * lin_coll_pair
    delta_h1_g = var_h1_g / ((Fraction(c_link_giant - 12, 1) - mu_h1_g) ** 2)

    n_g2 = SIDE * giant_per_node - 1
    mu_h2_g = Fraction(n_g2, 1) * q_node
    var_h2_g = 12 * mu_h2_g + Fraction(n_g2 * max(0, n_g2 - 1), 1) * lin_coll_pair
    delta_h2_g = var_h2_g / ((Fraction(c_link_giant - 12, 1) - mu_h2_g) ** 2)

    mu_bkt = Fraction(b12_plus_exact - 1, 1) * q_bkt
    assert mu_bkt < Fraction(SLOTS_PER_BKT - 1, 1)
    var_bkt = mu_bkt + Fraction(b12_plus_exact * (b12_plus_exact - 1), 1) * lin_coll_pair
    delta_bkt = var_bkt / ((Fraction(SLOTS_PER_BKT - 1, 1) - mu_bkt) ** 2)

    q_false_pair = Fraction(1, P) + q_bkt_tag128
    exp_false_matches = Fraction(b12_plus_exact * q4_card_ub, 1) * q_false_pair
    delta_cand_cap = exp_false_matches / (CAND_CAP - 12)

    p_rej_once = Fraction((1 << 384) - P, 1 << 384)
    delta_rej = 14 * (p_rej_once ** T_REJ)

    delta_hash_tot = (
        delta_h1_b + delta_h2_b + delta_h1_g + delta_h2_g
        + delta_bkt + delta_cand_cap + delta_rej
    )
    p_success_lb = p_cov * (Fraction(1, 1) - delta_hash_tot)
    assert p_success_lb >= Fraction(39, 100)

    # Startup validation of non-identity Q in G2 (< 2^27 insts), z in GT (< 2^32 insts),
    # pinned pairing g = e(P0, Q) (< 2^34 insts), step bases, and coin broadcast: <= 2^40 + N_NODES * 4,096
    r_setup_insts = Fraction(N_NODES * 4096 + (1 << 40), 1)

    zva_bytes_per_node = hh_bytes + stage_bytes + peer_cnt_bytes
    r_zero_insts = Fraction(N_NODES * ((zva_bytes_per_node // 256) * 4), 1)

    h_baby_muls = Fraction(m_baby_total + 510 * baby_intervals_total, 1)
    r_baby_insts = Fraction(m_baby_total * EXTRA_STEP_INSTS + baby_intervals_total * 131072, 1)

    h_giant_muls = Fraction(h_giant_padded + 510 * giant_intervals_total, 1)
    r_giant_insts = Fraction(h_giant_padded * EXTRA_STEP_INSTS + giant_intervals_total * 131072, 1)

    # 2D Candidate Gather + 12-Automorphism Check + P = [a]P0 in G1 + Full Pairing Check e(P, Q) == z:
    r_verify_insts = Fraction(N_NODES * (CAND_CAP * 4096) + (1 << 40), 1)

    w_prep_units = h_baby_muls + (r_setup_insts + r_zero_insts + r_baby_insts) / C_UNIT
    w_total_units = w_prep_units + h_giant_muls + (r_giant_insts + r_verify_insts) / C_UNIT

    w_karatsuba_units = (
        (h_baby_muls + h_giant_muls) * Fraction(FP12_KARATSUBA_INSTS, C_UNIT)
        + (r_setup_insts + r_zero_insts + r_baby_insts + r_giant_insts + r_verify_insts) / C_UNIT
    )
    _, kara_l2_hi = log2_enclosure(w_karatsuba_units)

    tot_l2_lo, tot_l2_hi = log2_enclosure(w_total_units)
    prep_l2_lo, prep_l2_hi = log2_enclosure(w_prep_units)
    mem_l2_lo, mem_l2_hi = log2_enclosure(Fraction(cluster_bytes, 1))
    node_mem_l2_lo, node_mem_l2_hi = log2_enclosure(Fraction(per_node_bytes, 1))

    score_frac = ceil_frac(tot_l2_hi, 10**12)
    assert tot_l2_lo < tot_l2_hi <= score_frac

    return {
        "track": TRACK_ID,
        "score_frac": score_frac,
        "karatsuba_log2_hi": ceil_frac(kara_l2_hi, 10**9),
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
        "b4_card_lb": b4_card_lb,
        "b_plus_exact": b_plus_exact,
        "b12_plus_exact": b12_plus_exact,
        "q4_card_ub": q4_card_ub,
        "m_baby_total": m_baby_total,
        "h_giant_padded": h_giant_padded,
        "step_units": Fraction(1, 1) + Fraction(EXTRA_STEP_INSTS, C_UNIT),
        "w_prep_units": w_prep_units,
        "w_total_units": w_total_units,
    }


if __name__ == "__main__":
    cert = compute_certificate()
    sf = cert["score_frac"]
    print(f"[{cert['track']}]")
    print(f"Certified time_log2         <= {float(sf):.12f}  ({sf.numerator} / {sf.denominator})")
    print(f"Pure-Karatsuba sensitivity  <= {float(cert['karatsuba_log2_hi']):.9f}")
    print(f"Preprocessing log2          <= {float(cert['prep_log2_hi']):.9f}")
    print(f"Cluster RAM log2 B          <= {float(cert['mem_cluster_log2_hi']):.9f}  (per-node <= {float(cert['mem_node_log2_hi']):.6f} < 64)")
    print(f"Success prob LB             >= {float(cert['p_success_lb']):.9f}  (p_cov >= {float(cert['p_cov']):.6f}, delta <= {float(cert['delta_hash_tot']):.3e})")
