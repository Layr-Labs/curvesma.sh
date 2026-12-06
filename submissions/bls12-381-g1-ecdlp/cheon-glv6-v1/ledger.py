#!/usr/bin/env python3
"""Exact pure-Fraction rational certificate for cheon-glv6-v1 (bls12-381-g1-ecdlp).

Zero floating-point arithmetic is used in any certified bound: every probability,
instruction count, memory bound, and base-2 logarithm enclosure is computed with
exact Python fractions.Fraction arithmetic. Parameterized by auxiliary length n
(1 <= n < r) and evaluated at the protected scoring point n = 2^20 = 1,048,576.
"""

from __future__ import annotations
import sys
sys.dont_write_bytecode = True

from fractions import Fraction
import math
from typing import Dict, Tuple

# =============================================================================
# 1. Protected BLS12-381 Constants (tracks/bls12-381-g1-ecdlp/target-profile.json)
# =============================================================================
U_PARAM = -0xD201000000010000
P = 0x1A0111EA397FE69A4B1BA7B6434BACD764774B84F38512BF6730D2A0F6B0F6241EABFFFEB153FFFFB9FEFFFFFFFFAAAB
R = 0x73EDA753299D7D483339D80809A1D80553BDA402FFFE5BFEFFFFFFFF00000001
P0_X = 0x17F1D3A73197D7942695638C4FA9AC0FC3688C4F9774B905A14E3A3F171BAC586C55E83FF97A1AEFFB3AF00ADB22C6BB
P0_Y = 0x08B3F481E3AAA0F1A09E30ED741D8AE4FCF5E095D5D00AF600DB18CB2C04B3EDD03CC744A2888AE40CAA232946C5E7E1

# Explicit 320-bit cube root of unity omega_1 in F_p:
#   phi_1(x, y) = (omega_1 * x mod p, y) == [-u^2 mod r] P on G1
OMEGA_1 = -U_PARAM**5 + 3 * U_PARAM**4 - 3 * U_PARAM**3 + U_PARAM - 2
LAM_1 = (-U_PARAM * U_PARAM) % R
assert pow(OMEGA_1, 3, P) == 1 and OMEGA_1 % P != 1
assert (LAM_1 * LAM_1 + LAM_1 + 1) % R == 0

C_UNIT = 2000        # Reference G1 addition normalization constant (COST_MODEL.md)
SCORING_N = 1 << 20  # Protected scoring parameter n = 1,048,576
G_PRIM = 7           # Smallest primitive root modulo R
assert (R - 1) % (6 * (1 << 31)) == 0

# =============================================================================
# 2. Cluster Geometry & Fixed Per-Node Data Structures
# =============================================================================
# Parameterized 2D Mesh of N_NODES(n) = SIDE(n)^2 scalar 64-bit AArch64 processors:
# At scoring n = 2^20 (k_dyadic = 20), SIDE = 2^32 and N_NODES = 2^64.
# Across all 1 <= n < r, side_bits(n) = max(32, 37 - k_dyadic // 4) keeps per-node
# RAM strictly < 2^64 B and home-bucket load mu_bkt < 1.0.
COV_NUM = 402                      # Deterministic coverage fraction alpha_cov = 402/1000
COV_DEN = 1000
B_BATCH = 2048                     # Affine Montgomery batch-inversion width

# Local flat 64-bit hash table per node:
# BKTS_PER_NODE = 2^52 buckets x 16 slots x 32B = 2^61 B = 2.00 EiB/node
# Each 32B slot stores (tag128: 128b, valid_1b | baby_idx_127b: 128b).
BKTS_PER_NODE = 1 << 52
SLOTS_PER_BKT = 16
BYTES_PER_SLOT = 32
BKT_BYTES = SLOTS_PER_BKT * BYTES_PER_SLOT  # 512 B (2 x 256B DC ZVA lines)
WIRE_SLOT_BYTES = 64                        # (hdr_88b, tag128, step_idx_128b) padded to 64 B

# 5-Window 51-bit Unsigned Fixed-Base Comb stored 100% locally per node:
# 5 * 51 = 255 >= bit_length(R); 10 tables (5 for P0, 5 for A_d) x 2^51 x 128B = 2.50 EiB/node.
COMB_WINS = 5
COMB_BITS = 51
assert COMB_WINS * COMB_BITS >= R.bit_length()
COMB_ROWS_PER_WIN = 1 << COMB_BITS
COMB_ENTRY_BYTES = 128
COMB_TABLES_TOTAL = 2 * COMB_WINS
COMB_BYTES_PER_NODE = COMB_TABLES_TOTAL * COMB_ROWS_PER_WIN * COMB_ENTRY_BYTES

T_REJ = 64        # Rejection-sampling cap for startup coins (c2, c1, c0) in F_p^3
CAND_CAP = 64     # Max global tag-match candidates verified at Node (0,0)

# =============================================================================
# 3. Analytical Scalar AArch64 Instruction Bounds (derived line-by-line in machine.md)
# =============================================================================
# Modulus p < 2^381 (6 limbs of 64b, R_mont = 2^384, 2p < 2^382 < R_mont => zero 7th-limb carry):
# Unrolled register-resident 6-limb CIOS takes 456 scalar AArch64 insts; charge 480.
# Symmetric 6-limb squaring saves 21 off-diagonal mul/umulh pairs (348 insts); charge 384.
FP_ADD_INSTS = 64
FP_MUL_INSTS = 480
FP_SQR_INSTS = 384
FP_INV_INSTS = 381 * FP_SQR_INSTS + 381 * FP_MUL_INSTS + 16384  # Binary powering p - 2: 345,568 insts

# Modulus r < 2^255 (4 limbs of 64b, R_rmont = 2^256, 2r < R_rmont => carry-safe 4-limb CIOS):
FR_ADD_INSTS = 48
FR_MUL_INSTS = 256

# Guarded batched incomplete affine G1 addition across B_BATCH = 2,048 independent lanes:
# By Proof Lemma 2 (disjoint unsigned 51-bit slices summing to 0 < x < r), non-trivial
# comb partial sums satisfy 1 <= S_{k-1} < 2^{51k} <= 2^{51k}*w_k and S_k <= x < r, so
# doubling and point-inverse CANNOT occur; only (acc_inf || w_k == 0) copy bypass is needed.
# Full lane (x3, y3): dx (1 add) + prefix mul (1 mul) + inv unpeel (2 mul) + dy (1 add)
#   + lam (1 mul) + lam^2 (1 sqr) + x3 (2 add) + y3 (1 mul + 2 add) + 96 guard/copy = 5M + 1S + 6A + 96
# X-only lane (x3): omits y3 (saves 1M + 2A) = 4M + 1S + 4A + 96
G1_FULL_BATCH_LANE_INSTS = 5 * FP_MUL_INSTS + FP_SQR_INSTS + 6 * FP_ADD_INSTS + 96   # 3,264 insts
G1_XONLY_BATCH_LANE_INSTS = 4 * FP_MUL_INSTS + FP_SQR_INSTS + 4 * FP_ADD_INSTS + 96  # 2,656 insts

# Per-step 5-window 51-bit comb evaluation:
# - Scalar update s_{j+1} = s_j * step_mult mod r + 5x 51-bit extraction: FR_MUL + 64 = 320 insts
# - 5 local 128B comb table loads (5 x (addr + 8 ldp) <= 128 insts)
# - 3 full batched G1 adds + 1 x-only batched G1 add + 4 batch inversions / 2,048:
COMB_ARITH_PER_STEP_EXACT = (
    Fraction(320 + 128, 1)
    + Fraction(3 * G1_FULL_BATCH_LANE_INSTS + G1_XONLY_BATCH_LANE_INSTS, 1)
    + Fraction(4 * FP_INV_INSTS, B_BATCH)
)

# 1-Mul 6-Way GLV Canonicalization + 3-Wise Vandermonde Hash h_3(K) = (c2*K^2 + c1*K + c0) mod p:
# - x1 = omega_1 * x mod p (1 FP_MUL = 480), x2 = 2p - x - x1 mod p (2 FP_ADD = 128),
#   branchless 3-way 6-limb min for x_canon = min(x, x1, x2) (192 insts) = 800 insts
# - h_3(x_canon) = ((c2 * x_canon + c1) * x_canon + c0) mod p + bit-field extract
#   (r_dest[31:0], c_dest[63:32], bkt_local[115:64], tag128[243:116]):
#   2 FP_MUL + 2 FP_ADD + 64 = 1,152 insts
CANON_AND_HASH_INSTS = 800 + 1152  # 1,952 insts

# Direct O(1) Indexed Scatter + 2-Hop Lockstep XOR Exchange + 16-Slot Home Bucket Op:
# - Hop-1 local indexed scatter into tx_pkt[r_dest][peer_cnt[r_dest]++] (bounded by C_link): 48 insts
# - Hop-1 column XOR wire transfer (2 x wire_slots/step x 8 ldp/stp = 48 insts) + DC ZVA clear (16 insts)
# - Relay filter + O(1) indexed scatter into Hop-2 tx_pkt[c_dest][cnt++] (2 x slots x 32 = 64 insts)
# - Hop-2 row XOR wire transfer (48 insts) + DC ZVA clear (16 insts)
# - Home 16-slot bucket insert (baby) or 16-slot linear 128b-tag scan (giant): 16 x 8 + 32 = 160 insts
ROUTE_AND_BKT_INSTS = 48 + 64 + 64 + 64 + 160  # 400 insts per step


# =============================================================================
# 4. Exact Rational Logarithm Helpers
# =============================================================================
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
# 5. Parameterized Certificate W(n) for All 1 <= n < R
# =============================================================================
def compute_certificate(n: int = SCORING_N) -> Dict[str, object]:
    if not (1 <= n < R):
        raise ValueError(f"Auxiliary length n={n} outside valid range 1 <= n < r")

    # Dyadic Cheon divisor d(n) = 2^{min(31, floor(log2(n)))}:
    # Since 2^32 * 3 | (R - 1) and k_dyadic <= 31, 6 * d(n) = 3 * 2^{k_dyadic + 1} | (R - 1)
    # holds unconditionally for EVERY 1 <= n < R, and A_{2^0}, ..., A_{2^{k_dyadic}} all lie in A_1..A_n.
    k_dyadic = min(31, n.bit_length() - 1)
    d_cheon = 1 << k_dyadic
    assert d_cheon <= n and (R - 1) % (6 * d_cheon) == 0

    side_bits = max(32, 37 - (k_dyadic // 4))
    side = 1 << side_bits
    n_nodes = side * side
    global_bkts = n_nodes * BKTS_PER_NODE
    bkt_tag_bits = 2 * side_bits + 52 + 128
    assert bkt_tag_bits < P.bit_length() - 4

    m_sub = (R - 1) // d_cheon
    m0_trans = m_sub // 6

    k_cov = (COV_NUM * m0_trans + COV_DEN - 1) // COV_DEN
    raw_m = math.isqrt(k_cov)
    if raw_m * raw_m < k_cov:
        raw_m += 1
    steps_unit = n_nodes * B_BATCH
    baby_batches = max(1, (raw_m + steps_unit - 1) // steps_unit)
    baby_per_node = baby_batches * B_BATCH
    m_baby = n_nodes * baby_per_node

    raw_h = (k_cov + m_baby - 1) // m_baby
    giant_batches = max(1, (raw_h + steps_unit - 1) // steps_unit)
    giant_per_node = giant_batches * B_BATCH
    h_giant = n_nodes * giant_per_node

    assert m_baby * h_giant >= k_cov
    assert m_baby < m0_trans and h_giant < m0_trans
    assert m_baby < (1 << 127) and h_giant < (1 << 127)

    # 5A. Per-node flat 64-bit memory layout (strictly < 2^64 B per node for ALL 1 <= n < R)
    hh_bytes = BKTS_PER_NODE * BKT_BYTES                           # 2.0000 EiB (2^61 B)
    comb_bytes = COMB_BYTES_PER_NODE                               # 2.5000 EiB (5 * 2^59 B)
    mu_hop_baby = max(64, (baby_per_node + side - 1) // side)
    c_link_baby = 2 * mu_hop_baby
    mu_hop_giant = max(64, (giant_per_node + side - 1) // side)
    c_link_giant = 2 * mu_hop_giant
    c_link_max = max(c_link_baby, c_link_giant)

    stage_bytes = 2 * side * c_link_max * WIRE_SLOT_BYTES          # Double-buffered TX/RX wire arrays
    peer_cnt_bytes = 2 * side * 8                                  # 64-bit peer counters
    cand_bytes = CAND_CAP * 64                                     # Local match buffer
    scratch_bytes = 1 << 28                                        # 256 MiB code + batch scratch + stacks

    per_node_bytes = hh_bytes + comb_bytes + stage_bytes + peer_cnt_bytes + cand_bytes + scratch_bytes
    assert per_node_bytes < (1 << 64), f"Exceeds 64-bit address space at n={n}: {per_node_bytes}"
    cluster_bytes = n_nodes * per_node_bytes

    # 5B. Unconditional Success Probability Lower Bound (Zero Heuristics!)
    # s |-> (log_7(s) mod m0_trans) is an exact (6 * d_cheon)-to-1 quotient on F_r^* = {1..R-1}.
    p_cov = min(Fraction(1, 1), Fraction(6 * d_cheon * k_cov, R - 1))

    # 3-wise Vandermonde hash h_3(K) in F_p with power-of-2 bit extraction:
    q_peer = Fraction((P + side - 1) // side, P)
    q_node = Fraction((P + n_nodes - 1) // n_nodes, P)
    q_bkt = Fraction((P + global_bkts - 1) // global_bkts, P)
    q_bkt_tag128 = Fraction((P + (1 << bkt_tag_bits) - 1) // (1 << bkt_tag_bits), P)

    mu_h1_b = Fraction(baby_per_node - 1, 1) * q_peer
    delta_h1_b = mu_h1_b / ((Fraction(c_link_baby - 1, 1) - mu_h1_b) ** 2)

    mu_h2_b = Fraction(side * baby_per_node - 1, 1) * q_node
    delta_h2_b = mu_h2_b / ((Fraction(c_link_baby - 1, 1) - mu_h2_b) ** 2)

    mu_h1_g = Fraction(giant_per_node - 1, 1) * q_peer
    delta_h1_g = mu_h1_g / ((Fraction(c_link_giant - 1, 1) - mu_h1_g) ** 2)

    mu_h2_g = Fraction(side * giant_per_node - 1, 1) * q_node
    delta_h2_g = mu_h2_g / ((Fraction(c_link_giant - 1, 1) - mu_h2_g) ** 2)

    mu_bkt = Fraction(m_baby - 1, 1) * q_bkt
    assert mu_bkt < Fraction(SLOTS_PER_BKT - 1, 1), f"Bucket load too high at n={n}: {float(mu_bkt)}"
    delta_bkt = mu_bkt / ((Fraction(SLOTS_PER_BKT - 1, 1) - mu_bkt) ** 2)

    # Markov bound on >= CAND_CAP global false (global_bkt + 128b tag) collisions:
    exp_false_matches = Fraction(m_baby * h_giant, 1) * q_bkt_tag128
    delta_cand_cap = exp_false_matches / CAND_CAP

    # Startup rejection sampling for (c2, c1, c0) in F_p^3 via 384-bit RNDR draws:
    p_rej_once = Fraction((1 << 384) - P, 1 << 384)
    delta_rej = 3 * (p_rej_once ** T_REJ)

    delta_hash_tot = (
        delta_h1_b + delta_h2_b + delta_h1_g + delta_h2_g
        + delta_bkt + delta_cand_cap + delta_rej
    )
    p_success_lb = p_cov * (Fraction(1, 1) - delta_hash_tot)
    assert p_success_lb >= Fraction(39, 100), f"Success probability < 0.39: {float(p_success_lb)}"

    # 5C. Complete All-Path Deterministic Worst-Case Instruction Ledger
    # (1) Input validation of k_dyadic + 1 points A_{2^0}..A_{2^{k_dyadic}} + coin draws: <= 2^32 insts
    w_setup = Fraction(1 << 32, 1)

    # (2) 5-Window 51-bit Comb Table Construction & 2D Binary-Tree Broadcast:
    comb_recv_per_node = COMB_TABLES_TOTAL * COMB_ROWS_PER_WIN * 32
    w_comb_build = Fraction(n_nodes * comb_recv_per_node + (1 << 72), 1)

    # (3) DC ZVA Zeroing of HH_TABLE + peer_cnt + initial staging buffers (4 insts per 256B line):
    zva_bytes_per_node = hh_bytes + stage_bytes + peer_cnt_bytes
    w_zero_mem = Fraction(n_nodes * ((zva_bytes_per_node // 256) * 4), 1)

    # (4) Phase 1 Baby & Giant Steps (exact deterministic worst-case M_BABY + H_GIANT steps):
    step_insts = COMB_ARITH_PER_STEP_EXACT + Fraction(CANON_AND_HASH_INSTS + ROUTE_AND_BKT_INSTS, 1)
    w_bsgs = Fraction(m_baby + h_giant, 1) * step_insts

    # (5) 2D Tree Gather of <= 64 Candidates (4,096 insts/node x 64) + Phase 2 Dyadic Lift + Check:
    w_gather_and_phase2 = Fraction(n_nodes * (64 * 4096) + (1 << 40), 1)

    w_prep_insts = w_setup + w_comb_build + w_zero_mem
    w_total_insts = w_prep_insts + w_bsgs + w_gather_and_phase2

    w_prep_units = w_prep_insts / C_UNIT
    w_total_units = w_total_insts / C_UNIT

    # Sensitivity under H + R/C (charging 4 batched affine G1 adds as H=4 units + remaining R/2000):
    non_add_step_insts = (
        Fraction(320 + 128 + 4 * 96, 1)
        + Fraction(4 * FP_INV_INSTS, B_BATCH)
        + Fraction(CANON_AND_HASH_INSTS + ROUTE_AND_BKT_INSTS, 1)
    )
    w_total_units_ref_h = (
        w_prep_units
        + Fraction(m_baby + h_giant, 1) * (Fraction(4, 1) + non_add_step_insts / C_UNIT)
        + w_gather_and_phase2 / C_UNIT
    )
    _, ref_h_l2_hi = log2_enclosure(w_total_units_ref_h)

    tot_l2_lo, tot_l2_hi = log2_enclosure(w_total_units)
    prep_l2_lo, prep_l2_hi = log2_enclosure(w_prep_units)
    mem_l2_lo, mem_l2_hi = log2_enclosure(Fraction(cluster_bytes, 1))
    node_mem_l2_lo, node_mem_l2_hi = log2_enclosure(Fraction(per_node_bytes, 1))

    score_frac = ceil_frac(tot_l2_hi, 10**12)
    assert tot_l2_lo < tot_l2_hi <= score_frac

    return {
        "n": n,
        "k_dyadic": k_dyadic,
        "d_cheon": d_cheon,
        "side_bits": side_bits,
        "n_nodes": n_nodes,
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
        "c_link_baby": c_link_baby,
        "c_link_giant": c_link_giant,
        "M_BABY": m_baby,
        "H_GIANT": h_giant,
        "step_insts": step_insts,
        "step_units": step_insts / C_UNIT,
        "w_prep_insts": w_prep_insts,
        "w_total_insts": w_total_insts,
        "w_total_units": w_total_units,
    }


if __name__ == "__main__":
    cert = compute_certificate(SCORING_N)
    sf = cert["score_frac"]
    print(f"Certified W(2^20) time_log2 <= {float(sf):.12f}  ({sf.numerator} / {sf.denominator})")
    print(f"H+R/C sensitivity log2      <= {float(cert['ref_h_log2_hi']):.9f}")
    print(f"Preprocessing log2          <= {float(cert['prep_log2_hi']):.9f}")
    print(f"Cluster RAM log2 B          <= {float(cert['mem_cluster_log2_hi']):.9f}  (per-node <= {float(cert['mem_node_log2_hi']):.6f} < 64)")
    print(f"Success prob LB             >= {float(cert['p_success_lb']):.9f}  (delta_hash <= {float(cert['delta_hash_tot']):.3e})")
    print(f"Step cost                   =  {float(cert['step_insts']):.2f} insts = {float(cert['step_units']):.4f} G1 units")
    for test_n in [1, 1 << 10, 1 << 20, 1 << 31]:
        c_n = compute_certificate(test_n)
        print(f"  W(n=2^{test_n.bit_length()-1:2d}): d=2^{c_n['k_dyadic']:2d}, time_log2 <= {float(c_n['score_frac']):.6f}, Pr >= {float(c_n['p_success_lb']):.6f}")
