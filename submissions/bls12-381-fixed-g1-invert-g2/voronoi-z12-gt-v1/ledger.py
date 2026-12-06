#!/usr/bin/env python3
"""Exact pure-Fraction rational certificate for voronoi-z12-gt-v1 (bls12-381-fixed-g1-invert-g2).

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
# 1. Protected BLS12-381 Constants (tracks/bls12-381-fixed-g1-invert-g2/target-profile.json)
# =============================================================================
TRACK_ID = "bls12-381-fixed-g1-invert-g2"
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
# By AM-GM (Proof Theorem 1), every nonzero k in (u - zeta_12)Z[zeta_12] satisfies Q_4(k) >= u^2.
# Hence B_4 = {a in Z^4 : Q_4(a) <= R_CUT} with R_CUT = (u^2 - 1) // 4 is 100% injective in Z_r!
R_CUT = (U_PARAM * U_PARAM - 1) // 4
assert 4 * R_CUT < U_PARAM * U_PARAM

# Scale m = 4,790,000,000 (even): balances |B_{12,+}| ~ 2^125.05 and |Q_4| ~ 2^125.04,
# keeps |B_{12,+}| < 2^126 (packing valid_1b | baby_idx_126b in 127 bits), and keeps
# every giant coordinate q_i in Q_4 strictly inside signed 32-bit int32_t (4 x 32b = 128 bits)!
M_SCALE = 4_790_000_000
assert M_SCALE % 2 == 0

SQRT_RCUT_LO = math.isqrt(R_CUT)
SQRT_RCUT_HI = SQRT_RCUT_LO + 1
assert SQRT_RCUT_LO * SQRT_RCUT_LO <= R_CUT < SQRT_RCUT_HI * SQRT_RCUT_HI

# Covering radius of m*Z[zeta_6] x m*Z[zeta_6] under Q_4 is m * sqrt(2/3):
RQ_RAD_HI = Fraction(SQRT_RCUT_HI, M_SCALE) + SQRT23_HI
RQ_FRAC_HI = RQ_RAD_HI * RQ_RAD_HI
R_Q = (RQ_FRAC_HI.numerator + RQ_FRAC_HI.denominator - 1) // RQ_FRAC_HI.denominator
# Giant injectivity: 4 * R_Q < u^2 => q |-> m*Phi_12(q) mod r is injective on Q_4, so orbit mult <= 12!
assert 4 * R_Q < U_PARAM * U_PARAM
B_Q_LIM = math.isqrt((4 * R_Q) // 3)
assert B_Q_LIM < (1 << 31) - 1  # Fits strictly in signed int32_t!

# 2D Mesh of N_NODES = 2^72 scalar 64-bit AArch64 processors (SIDE = 2^36 x 2^36 = S3^3 with S3 = 2^24)
SIDE_BITS = 36
SIDE = 1 << SIDE_BITS
N_NODES = SIDE * SIDE
S3_STRIDE = 1 << 24
assert S3_STRIDE ** 3 == N_NODES

# Local flat 64-bit hash table per node:
# BKTS_PER_NODE = 2^54 buckets x 16 slots x 32B = 2^63 B = 8.00 EiB/node (< 2^64 B!)
BKTS_PER_NODE_BITS = 54
BKTS_PER_NODE = 1 << BKTS_PER_NODE_BITS
SLOTS_PER_BKT = 16
BYTES_PER_SLOT = 32
BKT_BYTES = SLOTS_PER_BKT * BYTES_PER_SLOT
GLOBAL_BKTS = N_NODES * BKTS_PER_NODE           # 2^126 buckets globally
BKT_TAG_BITS = 2 * SIDE_BITS + BKTS_PER_NODE_BITS + 128  # 254 < 380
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

# Standalone 3-level Karatsuba Fp12 multiplication (54 fp_mul + 96 fp_add + 1,592 control = 39,104 insts)
# reported as pure-instruction sensitivity; primary accounting uses H = 1 blst_fp12_mul reference unit!
FP12_KARATSUBA_INSTS = 54 * FP_MUL_INSTS + 180 * FP_ADD_INSTS + 1664  # 39,104 insts

# Non-step-mul work per GT baby/giant step (derived in machine.md):
# 1. Tower-to-flat linear basis conversion c_t = (a_t - b_t) mod p (6 fp_sub): 384 insts
# 2. Full 32-fp_mul 12-way Frobenius orbit canonicalizer min_{0<=k<12} pi^k(z):
#    pi^1 sparse (16 fp_mul) + 2 x even-6-powers via omega_a (16 fp_mul) + 64 fp_add/neg + 11 x 12-limb cmp:
#    32 * 480 + 64 * 64 + 2,048 = 21,504 insts
# 3. 11-fp_mul alpha-linear compression y(K) = K_0 + sum_{t=1}^{11} alpha_t K_t mod p (5,984 insts)
#    + degree-2 Vandermonde hash h_3(y) = ((c_2*y + c_1)*y + c_0) mod p + bit extract (1,152 insts) = 7,136 insts
# 4. Direct O(1) indexed scatter + 2-hop lockstep XOR exchange + 16-slot bucket op: 400 insts
EXTRA_STEP_INSTS = 384 + 21504 + 7136 + 400  # 29,424 scalar AArch64 insts (= 1.4712 Fp12 units)


# =============================================================================
# 5. Complete Certificate Computation
# =============================================================================
def compute_certificate() -> Dict[str, object]:
    # 5A. Exact 4D Gauss Lattice-Point Bounds on |B_4|, |B_{12,+}|, and |Q_4|
    # Lower bound on |B_4|: Vol(V_0 x V_0) = 3/4, circumradius = sqrt(2/3), Vol_4(B_4(rho)) = (pi^2 / 2) * rho^4
    # => |B_4| >= (2 * pi^2 / 3) * (sqrt(R_CUT) - sqrt(2/3))^4
    rad_b4_lo = Fraction(SQRT_RCUT_LO, 1) - SQRT23_HI
    assert rad_b4_lo > 0
    b4_lb_frac = (2 * PI_LO * PI_LO / 3) * (rad_b4_lo ** 4)
    b4_card_lb = b4_lb_frac.numerator // b4_lb_frac.denominator

    # Exact integer cardinality of 2D wedge B_+ and 4D 1/12 domain B_{12,+}:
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

    # Exact uniform baby slice per node via closed-form index bijection on {0..|B_{12,+}|-1}:
    baby_per_node = (b12_plus_exact + N_NODES - 1) // N_NODES
    m_baby_total = N_NODES * baby_per_node
    # Total contiguous horizontal baby intervals across the cluster (<= |B_+| * (3*m + 4) + N_NODES):
    baby_intervals_total = b_plus_exact * (3 * M_SCALE + 4) + N_NODES

    # Upper bound on |Q_4| and exact 3-step unimodal Riemann-decimation per-node giant step cap:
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

    # 5B. Per-Node Flat 64-Bit Memory Layout (< 2^64 B / node)
    hh_bytes = BKTS_PER_NODE * BKT_BYTES                           # 8.0000 EiB (2^63 B)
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
    assert per_node_bytes < (1 << 64), f"Exceeds 64-bit address space: {per_node_bytes}"
    cluster_bytes = N_NODES * per_node_bytes

    # 5C. Unconditional Success Probability Lower Bound (Zero Heuristics!)
    # Every non-identity P in G1 gives generator g = e(P, Q0) of GT; z = g^a for uniform a in {0..r-1}.
    # Every a in Phi_12(B_4) is covered (a = 0 via z == 1 check; a = m*q via G_q == 1 check;
    # nonzero remainder via exact 12-fold Z_12 rotation into B_{12,+}).
    p_cov = Fraction(b4_card_lb, R)

    q_peer = Fraction((P + SIDE - 1) // SIDE, P)
    q_node = Fraction((P + N_NODES - 1) // N_NODES, P)
    q_bkt = Fraction((P + GLOBAL_BKTS - 1) // GLOBAL_BKTS, P)
    q_bkt_tag128 = Fraction((P + (1 << BKT_TAG_BITS) - 1) // (1 << BKT_TAG_BITS), P)
    # Linear alpha-hash collision term 3/p for triples (K*, K_i, K_j) in F_p^12 (Proof Lemma 3):
    lin_coll_pair = Fraction(3, P)

    # Baby Hop-1 & Hop-2 (all |B_{12,+}| canonical 12-tuples K_tilde are pairwise distinct):
    n_b1 = baby_per_node - 1
    mu_h1_b = Fraction(n_b1, 1) * q_peer
    var_h1_b = mu_h1_b + Fraction(n_b1 * max(0, n_b1 - 1), 1) * lin_coll_pair
    delta_h1_b = var_h1_b / ((Fraction(c_link_baby - 1, 1) - mu_h1_b) ** 2)

    n_b2 = SIDE * baby_per_node - 1
    mu_h2_b = Fraction(n_b2, 1) * q_node
    var_h2_b = mu_h2_b + Fraction(n_b2 * max(0, n_b2 - 1), 1) * lin_coll_pair
    delta_h2_b = var_h2_b / ((Fraction(c_link_baby - 1, 1) - mu_h2_b) ** 2)

    # Giant Hop-1 & Hop-2 (orbit collision multiplicity <= 12 on Q_4 since 4*R_Q < u^2):
    n_g1 = giant_per_node - 1
    mu_h1_g = Fraction(n_g1, 1) * q_peer
    var_h1_g = 12 * mu_h1_g + Fraction(n_g1 * max(0, n_g1 - 1), 1) * lin_coll_pair
    delta_h1_g = var_h1_g / ((Fraction(c_link_giant - 12, 1) - mu_h1_g) ** 2)

    n_g2 = SIDE * giant_per_node - 1
    mu_h2_g = Fraction(n_g2, 1) * q_node
    var_h2_g = 12 * mu_h2_g + Fraction(n_g2 * max(0, n_g2 - 1), 1) * lin_coll_pair
    delta_h2_g = var_h2_g / ((Fraction(c_link_giant - 12, 1) - mu_h2_g) ** 2)

    # Home 16-slot bucket overflow across |B_{12,+}| pairwise-distinct baby keys:
    mu_bkt = Fraction(b12_plus_exact - 1, 1) * q_bkt
    assert mu_bkt < Fraction(SLOTS_PER_BKT - 1, 1)
    var_bkt = mu_bkt + Fraction(b12_plus_exact * (b12_plus_exact - 1), 1) * lin_coll_pair
    delta_bkt = var_bkt / ((Fraction(SLOTS_PER_BKT - 1, 1) - mu_bkt) ** 2)

    # Global 254-bit (global_bkt + tag128) + alpha-collision false-positive candidate cap (reserve 12 for true orbit):
    q_false_pair = Fraction(1, P) + q_bkt_tag128
    exp_false_matches = Fraction(b12_plus_exact * q4_card_ub, 1) * q_false_pair
    delta_cand_cap = exp_false_matches / (CAND_CAP - 12)

    # Startup rejection sampling for 14 scalars (alpha_1..alpha_11, c_2, c_1, c_0) in F_p^14:
    p_rej_once = Fraction((1 << 384) - P, 1 << 384)
    delta_rej = 14 * (p_rej_once ** T_REJ)

    delta_hash_tot = (
        delta_h1_b + delta_h2_b + delta_h1_g + delta_h2_g
        + delta_bkt + delta_cand_cap + delta_rej
    )
    p_success_lb = p_cov * (Fraction(1, 1) - delta_hash_tot)
    assert p_success_lb >= Fraction(39, 100), f"Success probability < 0.39: {float(p_success_lb)}"

    # 5D. Complete Work W = H + R / C (COST_MODEL.md: C = 20,000, H = reference dense Fp12 muls)
    # (1) Startup validation (P in G1\{O}, z in GT), pinned pairing g = e(P, Q0), step bases, coin broadcast:
    #     Pinned pairing J <= (128*512 + 48*381)*E + 2^26 < 2^34 scalar insts; allow 2^40 + N_NODES * 4096 insts!
    r_setup_insts = Fraction(N_NODES * 4096 + (1 << 40), 1)

    # (2) DC ZVA zeroing of HH_TABLE + STAGE_TX_RX + PEER_CNT (4 insts per 256B line):
    zva_bytes_per_node = hh_bytes + stage_bytes + peer_cnt_bytes
    r_zero_insts = Fraction(N_NODES * ((zva_bytes_per_node // 256) * 4), 1)

    # (3) Baby Phase (H_baby reference Fp12 muls + R_baby extra scalar AArch64 insts):
    #     1 Fp12 mul per step + 510 Fp12 muls per interval initialization (+ 256*510 control insts/interval)
    h_baby_muls = Fraction(m_baby_total + 510 * baby_intervals_total, 1)
    r_baby_insts = Fraction(m_baby_total * EXTRA_STEP_INSTS + baby_intervals_total * 131072, 1)

    # (4) Giant Phase (H_giant reference Fp12 muls + R_giant extra scalar AArch64 insts):
    h_giant_muls = Fraction(h_giant_padded + 510 * giant_intervals_total, 1)
    r_giant_insts = Fraction(h_giant_padded * EXTRA_STEP_INSTS + giant_intervals_total * 131072, 1)

    # (5) 2D Candidate Gather + 12-Automorphism Check + Q = [a]Q0 in G2 + Full Pairing Check e(P, Q) == z:
    r_verify_insts = Fraction(N_NODES * (CAND_CAP * 4096) + (1 << 40), 1)

    w_prep_units = h_baby_muls + (r_setup_insts + r_zero_insts + r_baby_insts) / C_UNIT
    w_total_units = w_prep_units + h_giant_muls + (r_giant_insts + r_verify_insts) / C_UNIT

    # Standalone pure-instruction Karatsuba sensitivity (without H=1 reference op, charging 39,104 insts/Fp12 mul):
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
    print(f"Step cost                   =  {float(cert['step_units']):.4f} Fp12 units")
    print(f"log2(|B_12+|) = {math.log2(cert['b12_plus_exact']):.4f}, log2(h_giant_padded) = {math.log2(cert['h_giant_padded']):.4f}")
