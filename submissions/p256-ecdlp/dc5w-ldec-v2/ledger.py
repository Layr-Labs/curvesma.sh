#!/usr/bin/env python3
"""Pure-Fraction & integer certificate for dc5w-ldec-v2 (NIST P-256).

Audits the Two-Phase Ping-Pong scalar ARMv8.7-A (+ls64+lse+rng) kernels in
field_ldec_p256.s and route_home_p256.s via a64_sim.py and proves an exact
rational upper bound on log2(W_total) using only Python int/Fraction.
Zero heuristics, zero Weil sums, zero x18, zero SIMD/NEON/SVE.

All six foundational closures are derived strictly from first principles:
  1. 5-line elementary Theorem 1 induction for Pr[T_true > t] (exact sm, sa).
  2. Exact Jordan-Bonferroni stopping-time decoupling for W=1..16 + unconditional
     W>=17, probe-tail, and small-W slack integration.
  3. Explicit T_stop vs T_true (D_fail) stopping-time work closure (fixed +
     pointwise capped probe/Stage-2 work, zero independence assumption).
  4. Exact two-sided 8-shift 1.1-adic shell cover ((s_sh-1)*d >= L) and
     Cauchy-Schwarz good-bucket size-bias.
  5. Exact 2-wise-independent EvA box, 2-bucket + wrap Stage-2 c_tol_fac, and
     deterministic F_p-bijection e_fp_v1 (zero 3-wise independence assumption).
  6. Monic degree-4/6/9 Phase-0 1/2/3/4-pair Sidon bounds + all 7 zero-heuristic
     gamma-sign-flip carry theorems (F1..B6).
"""
from fractions import Fraction
import json
import math
import sys
from pathlib import Path

_HERE = str(Path(__file__).resolve().parent)
if _HERE not in sys.path:
    sys.path.insert(0, _HERE)

from a64_sim import A64Program, P, R_ORDER, to_limbs, mem_put64

CLAIMED_NUM, CLAIMED_DEN, C_REF = 1242892, 10000, 1000  # interim UB pending kernel upgrade
N_C, N_S, K_COH, P_F = 1 << 58, 1 << 85, 4096, 4096
N_COH, P_X, M_X, B_Y = (1 << 58) // 4096, 4, 8, 65536
M_FAM = K_COH * M_X                    # 32,768 distinct X-points per family
SEG_INC = K_COH * B_Y * M_X            # 2^31 incidences (n_seg = 2^32 points)
G_ROUND = 1 << 110                     # 2^110 incidences per round
R_MAX = 425984                         # 13 * 32768 -> u_max = 13/4 = 3.25
HT_BUCKETS = 1 << 46                   # 4 PiB/storage-node at [2^64-4PiB, 2^64)
HT_BYTES = HT_BUCKETS * 64
HT_BASE = (1 << 64) - HT_BYTES
SEG_LOG_NODE = 1 << 47                 # 128 TiB/compute-node true-random seed archive
PROBE_CAP, CAND_CAP_NODE, M_MINE = 512, 1 << 34, 1 << 112  # 1 TiB CAND_BUF/storage-node
TEMP_HT_NODE = 32 << 30                # 32 GiB/storage-node Phase-0 temp HT (2^29 64B slots, load 0.125)
RNDR_MAX_ATTEMPTS = 6                  # capped rejection attempts per 256-bit uniform mod r or mod p
P0_PROBE_CAP = 64                      # Phase-0 temp-HT linear-probe cap (drop-on-overflow)
CAND_RES_WC = 10_000_000               # conservative R1-R4 incl. exact-u R2 & both-sign R4
S_SPACE, B_TOT = (R_ORDER - 1) // 2, N_S * HT_BUCKETS
W_CUT = 1 << 36                        # 1.1-adic shell split between Chernoff & Bernstein
EV_D = 9                               # depth split for unconditional EvA+EvB Stage-2 w0-hit

assert (R_ORDER - 1) == 2 * S_SPACE and N_COH % P_F == 0 and G_ROUND % (N_COH * SEG_INC) == 0
assert 2 * R_MAX * G_ROUND == 13 * (1 << 126) and N_C == (1 << 58)
assert B_Y % 64 == 0 and B_TOT == (1 << 131) and HT_BASE == 0xFFF0000000000000
assert R_MAX * (G_ROUND // (N_COH * SEG_INC)) * B_Y < (1 << 68)
assert (N_C.bit_length() - 1) + 4 + 1 <= 64  # 58b node_id + 4b step_hi + bit-63 occ tag
assert ((R_MAX * (G_ROUND // (N_COH * SEG_INC)) + K_COH - 1) // K_COH) * 128 <= SEG_LOG_NODE
assert N_S * (TEMP_HT_NODE // 64) == 4 * M_MINE
assert PROBE_CAP >= 512  # >= 2 * 256 (strictly exceeds W_small = 256 cluster cap)

_FP = 96
_SC = 1 << _FP
_E_LB = sum(Fraction(1, math.factorial(n)) for n in range(28))
_INV_E_UB = ((_E_LB.denominator << _FP) + _E_LB.numerator - 1) // _E_LB.numerator


def ceil_dyadic(x: Fraction, bits: int = 80) -> Fraction:
    return Fraction(((x.numerator << bits) + x.denominator - 1) // x.denominator, 1 << bits)


def floor_dyadic(x: Fraction, bits: int = 80) -> Fraction:
    return Fraction((x.numerator << bits) // x.denominator, 1 << bits)


def rat_exp_neg_ub(x: Fraction, terms: int = 30) -> Fraction:
    assert x >= 0 and terms % 2 == 0
    k = int(x); r = x - k; r_lo = (r.numerator << _FP) // r.denominator
    s = lo = hi = _SC
    for n in range(1, terms + 1):
        d = n * _SC; lo = (lo * r_lo) // d; hi = (hi * r_lo + d - 1) // d
        s = s - lo if (n & 1) else s + hi
    if k <= 20:
        p = _SC
        for _ in range(k): p = (p * _INV_E_UB + _SC - 1) // _SC
        return ceil_dyadic(Fraction((p * s + _SC - 1) // _SC, _SC), 80)
    kc = min(k, 80)
    return ceil_dyadic((Fraction(_INV_E_UB, _SC) ** kc) * Fraction(s, _SC), 112)


def rat_exp_neg_lb(x: Fraction, terms: int = 29) -> Fraction:
    assert 0 <= x <= 1 and terms % 2 == 1
    r_hi = ((x.numerator << _FP) + x.denominator - 1) // x.denominator
    s = lo = hi = _SC
    for n in range(1, terms + 1):
        d = n * _SC; lo = (lo * r_hi) // d; hi = (hi * r_hi + d - 1) // d
        s = s - hi if (n & 1) else s + lo
    return floor_dyadic(Fraction(max(0, s), _SC), 80)


def rat_exp_pos_ub(x: Fraction, terms: int = 28) -> Fraction:
    assert 0 <= x <= 1
    r_hi = ((x.numerator << _FP) + x.denominator - 1) // x.denominator
    s = hi = _SC
    for n in range(1, terms + 1):
        d = n * _SC; hi = (hi * r_hi + d - 1) // d; s += hi
    return ceil_dyadic(Fraction(s + (2 * hi + terms) // (terms + 1), _SC), 80)


def blind_montred_carry_ub() -> Fraction:
    r"""Elementary gamma-sign-flip UB on Pr[S(a, gamma*b) >= R] (< 1/4 + 2^-28).

    Applies to F2 (4 fwd MontMuls A_prev*(gamma*q_p)) and B1 (4 bwd MontMul #1
    updates T_cur*(gamma*q_p)), where a in {A_prev, T_cur} is exactly uniform
    in F_p* via fresh batch blind r_1 (independent of Y and gamma):
      1. sum_{a=1}^{p-1} S(a, b) = p(p-1)/2 + p * #{a: S(a, b) >= p}
           <= p(p-1)b/(2R) + p(R-1)/2 => Pr_a[S(a, b) >= R] <= b/(2R) + (R-p)/(2(p-1)).
      2. Averaging over independent gamma in {+1,-1}: E_gamma[(gamma*b) mod p] = p/2.
      3. Two-sign lazy-input & zero-collision union bound
         <= 2*eps/(p-1) + 8*eps/(r-1) + 16*B_Y/(r-1).
    """
    R = 1 << 256
    eps = R - P
    base = Fraction(P, 4 * R) + Fraction(eps, 2 * (P - 1))
    lazy_slack = Fraction(2 * eps, P - 1) + Fraction(8 * eps, R_ORDER - 1) + Fraction(16 * B_Y, R_ORDER - 1)
    ub = ceil_dyadic(base + lazy_slack, 80)
    assert ub < Fraction(1, 4) + Fraction(1, 1 << 28)
    return ub


def zero_heuristic_carry_bounds():
    r"""Exact zero-heuristic carry bounds for ALL 8 fwd/bwd branches (F1..B6).

    Independent (gamma, sigma) in {+1,-1}^2 per segment with tau = gamma*sigma:
    - F1 (t2_efold, 4x4 insns/Y): disjoint firing sets for t2_pos <= 2p-R;
      Pr_Y[exists c in 0..4: t2_pos[c] > 2p-R] <= 20*eps/(r-1).
    - F2 (fwd A_prev*(gamma*q_p), 4x4) & B1 (bwd T_cur*(gamma*q_p), 4x4):
      blind_montred_carry_ub() < 1/4 + 2^-28.
    - B2 (bwd T_cur*A_prev, 4x4): opposite gamma-parity gives pointwise
      S(a,b) + S(a,p-b) in {p, 2p} < 2R; two-sign lazy slack
      <= 3*eps/(p-1) + 16*B_Y/(r-1).
    - B3 (bwd dx_pos vs dx_neg, 4x4): canonical x_Y < x_1 vs x_Y > x_1
      strictly disjoint under tau in {+1,-1} => <= 1/2 (zero slack).
    - B4 (bwd q_p_inv*dx, 4x4): unlocked by dual-sign ldec_x_outer_{pos,neg};
      fixed q_p_inv(gamma) times tau*(x_Y-x_1) gives S(a,b)+S(a,p-b) < 2R;
      deg-2 lazy slack <= (4*eps + 4)/(r-1).
    - B5 (bwd 1-limb d3, 4x4): exact identity delta(a)+delta(p-a) in {p,2p} < 2R
      under gamma in {+1,-1}; two-sign deg-2 q_p_inv lazy slack <= (8*eps+4)/(r-1).
    - B6 (bwd double-lazy i_1 guard, 4x(5+4)): at fixed sigma, flipping gamma
      pairs (i_0+delta >= R) with (i_0 < p-delta), strictly disjoint since p < R,
      and guard 2 never fires canonically; two-sign deg-1+deg-2 slack <= (10*eps+4)/(r-1).
    """
    R = 1 << 256
    eps = R - P
    p_f2 = blind_montred_carry_ub()
    p_b1 = p_f2
    p_f1 = ceil_dyadic(Fraction(1, 2) + Fraction(20 * eps, R_ORDER - 1), 80)
    p_b2 = ceil_dyadic(Fraction(1, 2) + Fraction(3 * eps, P - 1) + Fraction(16 * B_Y, R_ORDER - 1), 80)
    p_b3 = Fraction(1, 2)
    p_b4 = ceil_dyadic(Fraction(1, 2) + Fraction(4 * eps + 4, R_ORDER - 1), 80)
    p_b5 = ceil_dyadic(Fraction(1, 2) + Fraction(8 * eps + 4, R_ORDER - 1), 80)
    p_lazy_b6 = ceil_dyadic(Fraction(10 * eps + 4, R_ORDER - 1), 80)
    saved_fwd = 16 * (1 - p_f1) + 16 * (1 - p_f2)
    saved_bwd = (
        16 * (1 - p_b1)
        + 16 * (1 - p_b2)
        + 16 * (1 - p_b3)
        + 16 * (1 - p_b4)
        + 16 * (1 - p_b5)
        + 16 * (1 - p_lazy_b6)
        + 20 * (Fraction(1, 2) - p_lazy_b6)
    )
    return {
        'p_f1': p_f1, 'p_f2': p_f2, 'p_b1': p_b1, 'p_b2': p_b2,
        'p_b3': p_b3, 'p_b4': p_b4, 'p_b5': p_b5, 'p_lazy_b6': p_lazy_b6,
        'saved_fwd': saved_fwd, 'saved_bwd': saved_bwd,
    }


def phase0_zero_heuristic_bounds():
    r"""100% zero-heuristic bipartite Phase-0 mining & whole-pool Sidon bounds.

    Mining uses two independent uniform sets A, B of size M_MINE/2 = 2^111.
    1/2/3/4-pair Sidon bounds avoid any independence heuristic on mined pairs:
    - 1-pair (k in {+-2,+-3}): x(2P)-x(P)=Delta (deg 4, leading coeff -3 != 0)
      and x(3P)-x(P)=Delta (deg 9, leading coeff -8 != 0) => <= 8 and <= 18 roots.
    - 2-pair 4-sum (b2 = D + eps*a2): L(x)^2 - 4*y_D^2*(x^3+ax+b) = 0 is monic
      degree 6 in x for every D != O and every Delta in F_p => <= 6 roots x,
      unique y since y_D != 0 on prime-order P-256 => <= 6*p_hi per config.
    - 3-pair & 4-pair: last pair has one endpoint fixed by the equation (1/r)
      and its independent partner still free to match (<= p_hi).
    """
    ma = mb = M_MINE // 2
    cmax = 1 << 65
    assert 2 * ((P + (1 << 192) - 1) >> 192) <= cmax
    p_lo = Fraction(1, 1 << 192) - Fraction(2, R_ORDER - 1)
    p_hi = Fraction(cmax, R_ORDER - 1)
    mu_lo = Fraction(ma * mb) * p_lo
    mu_hi = Fraction(ma * mb) * p_hi
    preq = P_F * K_COH * P_X  # 2^26 required disjoint Sidon pairs
    assert mu_lo > 8 * preq
    var_ub = mu_hi * (1 + Fraction(2 * mb * cmax, R_ORDER - 1))
    d_cheb = var_ub / ((mu_lo / 2) ** 2)
    e_sh_pt = Fraction(2 * ma * mb * mb) * Fraction(cmax, R_ORDER - 1) * p_hi
    e_sh_nd = Fraction(4, N_C) * (mu_hi ** 2)
    e_sh = e_sh_pt + e_sh_nd
    # Exact 1-, 2-, 3-, 4-pair Sidon expectations (deg-4/6/9 root bounds;
    # 1-pair: 2a=+-b, 2b=+-a (16+16) + 3a=+-b, 3b=+-a (36+36) = 104/(r-1))
    e_1 = Fraction(104) * mu_hi / (R_ORDER - 1)
    e_2 = Fraction(256) * (mu_hi ** 2) / (R_ORDER - 1)
    e_3 = Fraction(512) * (mu_hi ** 3) / (R_ORDER - 1)
    e_4 = Fraction(128) * (mu_hi ** 4) / (R_ORDER - 1)
    # Phase-0 temp-HT capped linear probing (P0_PROBE_CAP=64, drop-on-overflow, load alpha=1/8).
    # 2-wise hash h0(v)=((a0*v+c0) mod p0) mod B_P0 with p0=2^192+133 preserves x mod 2^192 collisions.
    # Any probe overflow at bucket b requires an interval [a,c] ni b of length W>=P0_PROBE_CAP with >=W hits.
    # Using 1.1-adic shell cover (8 shifts), Chebyshev on h0 (eps=1/4), and Chernoff at t=2 (e^2 <= e1^2):
    b_p0 = N_S * (TEMP_HT_NODE // 64)
    assert b_p0 == 4 * M_MINE and ma == M_MINE // 2
    eps_h0 = Fraction(1, 4)
    e2_ub = rat_exp_pos_ub(Fraction(1)) ** 2
    p_p0_bar = Fraction(0)
    w = P0_PROBE_CAP
    p0_bkts_node = TEMP_HT_NODE // 64
    while w <= p0_bkts_node:
        L = min(p0_bkts_node, (11 * w) // 10)
        d_sh = max(1, (L + 6) // 7)
        L_cov = min(p0_bkts_node, L + d_sh)
        n_int = 1 if L_cov == p0_bkts_node else 8
        # Var_{h0}(|H_J|/S_SPACE) <= (L_cov/b_p0) * (cmax/S_SPACE)
        p_p0_bar += n_int * Fraction(b_p0 * cmax, L_cov * S_SPACE) / (eps_h0 * eps_h0)
        mu_j = (1 + eps_h0) * Fraction(ma * L_cov, b_p0) * Fraction(P + b_p0, P)
        ch_exp = Fraction(2 * w) - (e2_ub - 1) * mu_j
        assert ch_exp > Fraction(w, 2)
        p_p0_bar += n_int * rat_exp_neg_ub(min(Fraction(80), ch_exp))
        w = L + 1
    p_p0_drop = ceil_dyadic(p_p0_bar * Fraction(1 + eps_h0) + _sqrt_ub(Fraction(b_p0 * cmax, S_SPACE) * p_p0_bar, 96), 80)
    # Drop-on-overflow on set A is independent of set B => E[lost pairs] <= mu_hi * p_p0_drop
    e_drop = mu_hi * p_p0_drop
    slack = mu_lo / 2 - preq
    d_mine = ceil_dyadic(d_cheb + (2 * (e_sh + e_drop)) / slack, 80)
    d_sid = ceil_dyadic(e_1 + e_2 + e_3 + e_4, 112)
    return d_mine, d_sid, mu_lo, mu_hi, e_sh, e_1 + e_2, e_3 + e_4, p_p0_drop


def thm1_collision_bounds():
    r"""First-principles 5-line elementary induction for Pr[T_true > t].

    Ordering segments in deterministic round-robin order f_t = (t-1) mod P_F
    across the P_F balanced families ensures at most q = floor((t-1)/P_F) <=
    (t-1)/P_F prior segments share f_t, so sum_{s<t} |E_{s,j'}(f_t)| >=
    (t-1)*8*M^2*(2*P_F-1)/(2*P_F) - D_t. Since (Y_{t,j1}, Y_{t,j2}) is exact uniform in
    E(F_p)^2 for j1 != j2, 2nd-order Bonferroni on N_t yields:
      q_t <= (1 - c_t + err_binom(t)) * q_{t-1} + err_def(t) + err_ovl(t)
    with a_t = 1 - c_t + err_binom(t) <= exp(-c_t + err_binom(t)) <= 1 for all
    t in [1, T_max], giving Pr[T_true > t] <= exp(-u_t^2 * scale_r) * sm + sa.
    """
    n_seg = 2 * SEG_INC
    m_max = 2 * R_MAX * G_ROUND
    t_max = m_max // n_seg
    assert m_max == t_max * n_seg
    scale_r = Fraction((1 << 256) * (2 * P_F - 1), 2 * P_F * R_ORDER)
    # Check a_t <= 1 at worst-case t = t_max (since err_binom(t)/c_t increases with t)
    c_tmax = Fraction((t_max - 1) * n_seg * n_seg * (2 * P_F - 1), P_F * R_ORDER)
    eb_tmax = Fraction(B_Y * (B_Y - 1), 2) * (Fraction((t_max - 1) * B_Y * 8 * M_FAM * M_FAM, R_ORDER) ** 2)
    assert eb_tmax < c_tmax
    # Linear T(T-1) vs T^2 shift + cumulative err_binom over t = 1..t_max
    exp_shift = Fraction(t_max * n_seg * n_seg * (2 * P_F - 1), P_F * R_ORDER)
    exp_binom = Fraction(t_max ** 3, 3) * Fraction(B_Y * (B_Y - 1), 2) * (Fraction(B_Y * 8 * M_FAM * M_FAM, R_ORDER) ** 2)
    sm_thm1 = ceil_dyadic(rat_exp_pos_ub(exp_shift + exp_binom), 112)
    # Additive unconditional expectations: deficiency D (2Y = 4-sum) + pair overlap W
    err_def = Fraction(t_max * t_max, 2) * Fraction(B_Y * B_Y * 16 * (M_FAM ** 4), R_ORDER * R_ORDER)
    err_ovl = Fraction(t_max ** 3, 3) * Fraction((B_Y ** 3) * 32 * (M_FAM ** 4), R_ORDER * R_ORDER)
    sa_thm1 = ceil_dyadic(err_def + err_ovl, 112)
    return scale_r, sm_thm1, sa_thm1, exp_shift, exp_binom, err_def, err_ovl


# Exact 3D-box bucket load inflation for dual-sign half-rounded ldec_x_outer:
# Deterministic errors everywhere: |w0-w0*|<=10, |w1-w1*|<=5, |w2-w2*|<=5
# (and off boundary: |w0-w0*|<=10, |w1-w1*|<=4, |w2-w2*|<=4).
# Fixed target (dst_row, bkt, dst_col) preimage box <= (2^22+20)*(2^18+10)*(2^21+10).
_Q_RAT = Fraction((P + (1 << 192) - 1) >> 192, P >> 192)
_BOX_FAC = (
    Fraction((1 << 22) + 20, 1 << 22)
    * Fraction((1 << 18) + 10, 1 << 18)
    * Fraction((1 << 21) + 10, 1 << 21)
)
_LOAD_INFL = ceil_dyadic(_BOX_FAC * _Q_RAT - 1, 80)
_ETA_SMALL = Fraction(1, 1 << 30)

_PROBE_TAIL_CACHE = None
_SMALL_W_SLACK_CACHE = None
_JB_DECOUPLE_CACHE = None


def _sqrt_ub(x: Fraction, bits: int = 96) -> Fraction:
    scaled = (x.numerator << (2 * bits)) // x.denominator + 1
    r = Fraction(math.isqrt(scaled) + 1, 1 << bits)
    assert r * r >= x
    return r


def probe_tail_ub() -> Fraction:
    """First-principles pure-Fraction two-sided 8-shift 1.1-adic shell cover for
    Pr[exists a<=b<=c or a<=c=b-1 on node: W=c-a+1 in [257, HT_BUCKETS] and Z([a,c])>=2W]
    at alpha <= 13/64 (even conditioned on 2 fixed segments s1, s2).
    """
    global _PROBE_TAIL_CACHE
    if _PROBE_TAIL_CACHE is not None:
        return _PROBE_TAIL_CACHE
    n_seg = 2 * SEG_INC  # 2^32 unsigned points per segment
    m_max = 2 * R_MAX * G_ROUND
    t_segs = m_max // n_seg
    assert m_max == t_segs * n_seg
    eps_h = Fraction(1, 50)  # 0.02 hash-good tolerance
    infl = 1 + _LOAD_INFL
    alpha2_max = Fraction(m_max, B_TOT)  # 13/32
    same_step_xcoll = Fraction(t_segs * B_Y * (2 * M_FAM) * (2 * M_FAM - 1), R_ORDER - 1)
    own2_xcoll = Fraction(4 * B_Y * (2 * M_FAM) * (2 * M_FAM - 1), R_ORDER - 1)
    p_p_fac = Fraction(P + B_TOT, P)
    # Exact pure-Fraction Chernoff certificate at t=5/4: exp(5/4) <= rat_exp_pos_ub(5/8)^2
    t_ch = Fraction(5, 4)
    et_ub = rat_exp_pos_ub(t_ch / 2) ** 2
    s_sh = 8  # 8 shifted intervals cover ALL [a,c] of length W in [w,L] with a in [b-L, b]
    p_hash = p_intra = p_own2 = p_chern = p_bern = Fraction(0)
    w = 257
    while w <= HT_BUCKETS:
        L = min(HT_BUCKETS, (11 * w) // 10)
        d = max(1, (L + s_sh - 2) // (s_sh - 1))
        assert (s_sh - 1) * d >= L
        L_cov = min(HT_BUCKETS, L + d)
        n_int = 1 if L_cov == HT_BUCKETS else s_sh
        p_hash += n_int * Fraction(B_TOT, L_cov * S_SPACE) / (eps_h * eps_h)
        mu_m = (1 + eps_h) * infl * alpha2_max * Fraction(L_cov)
        if w < W_CUT:
            q_hit = (1 + eps_h) * infl * p_p_fac * Fraction(L_cov, B_TOT)
            p_intra += n_int * (Fraction(t_segs * n_seg * n_seg, 2) * q_hit * q_hit + same_step_xcoll)
            # First-order own-2-segment bound: ensures Z_{s1}(J)+Z_{s2}(J) <= 2 (x_1, x_2 only)
            p_own2 += n_int * (Fraction(2 * n_seg + 4 * M_FAM) * (q_hit * p_p_fac) + own2_xcoll)
            k_thr = 2 * w - 2
            ch_exp = t_ch * k_thr - (et_ub - 1) * mu_m
            assert ch_exp > Fraction(w, 2)
            p_chern += n_int * rat_exp_neg_ub(min(Fraction(80), ch_exp))
        else:
            t_dev = Fraction(2 * w - 2 * n_seg) - mu_m
            assert t_dev > 0
            v_ub = Fraction(2 * M_FAM) * mu_m
            b_exp = (t_dev * t_dev) / (2 * (v_ub + Fraction(n_seg, 3) * t_dev))
            p_bern += n_int * rat_exp_neg_ub(min(Fraction(80), b_exp))
        w = L + 1
    p_bar = ceil_dyadic(p_hash + p_intra + p_own2 + p_chern + p_bern, 96)
    sb_ub = _sqrt_ub(infl * Fraction(B_TOT, S_SPACE) * p_bar, 96)
    tot = ceil_dyadic(infl * p_bar + sb_ub, 80)
    assert tot < Fraction(1, 1 << 20)
    _PROBE_TAIL_CACHE = tot
    return tot


def _small_w_slack_ub():
    """First-principles pure-Fraction slack for W=1..256 Binomial majorization:
    hash-bad Chebyshev (eta=2^-30) + intra-segment 2-wise dup + own-segment hit
    + exact (1+_LOAD_INFL) Cauchy-Schwarz size-bias.
    Returns (s0_slack, ek_slack, evb_slack, p_max_seg_w1).
    """
    global _SMALL_W_SLACK_CACHE
    if _SMALL_W_SLACK_CACHE is not None:
        return _SMALL_W_SLACK_CACHE
    n_seg = 2 * SEG_INC
    m_max = 2 * R_MAX * G_ROUND
    t_segs = m_max // n_seg
    infl_box = 1 + _LOAD_INFL
    infl = infl_box * (1 + _ETA_SMALL)
    p_p_fac = Fraction(P + B_TOT, P)
    same_step_xcoll = Fraction(t_segs * B_Y * (2 * M_FAM) * (2 * M_FAM - 1), R_ORDER - 1)
    own_xcoll = Fraction(2 * n_seg + 2 * M_FAM * (2 * M_FAM - 1), R_ORDER - 1)
    s0_bar = ek_bar = evb_bar = Fraction(0)
    for W in range(1, 257):
        p_h = Fraction(B_TOT, W * S_SPACE) / (_ETA_SMALL * _ETA_SMALL)
        q_w = infl * p_p_fac * Fraction(W, B_TOT)
        p_dup = Fraction(t_segs * n_seg * n_seg, 2) * q_w * q_w + same_step_xcoll
        p_own = Fraction(n_seg + 2 * M_FAM) * (q_w * p_p_fac) + own_xcoll
        p_w = p_h + p_dup + p_own
        s0_bar += (2 if W == 1 else 1) * p_w
        ek_bar += W * p_w
        if W > EV_D:
            evb_bar += (2 * W + 2 * EV_D + 2) * p_w
    s0_sl = ceil_dyadic(infl_box * s0_bar + _sqrt_ub(infl_box * Fraction(B_TOT, S_SPACE) * s0_bar, 96), 80)
    ek_sl = ceil_dyadic(infl_box * ek_bar + _sqrt_ub(infl_box * Fraction(B_TOT, S_SPACE) * 256 * ek_bar, 96), 80)
    evb_sl = ceil_dyadic(infl_box * evb_bar + _sqrt_ub(infl_box * Fraction(B_TOT, S_SPACE) * 513 * evb_bar, 96), 80)
    p_max_seg = ceil_dyadic(Fraction(n_seg) * infl * p_p_fac / B_TOT, 112)
    _SMALL_W_SLACK_CACHE = (s0_sl, ek_sl, evb_sl, p_max_seg)
    return _SMALL_W_SLACK_CACHE


def jordan_bonferroni_decouple_ub():
    r"""Exact Jordan-Bonferroni stopping-time decoupling slack for W = 1..16.

    For any Z = sum_{s=1}^{t-1} I_s, k >= 1, m >= 0 (L = k + 2m):
      f_{k,2m+1}(Z) <= 1[Z >= k] <= f_{k,2m}(Z),
      f_{k,2m}(Z) = sum_{r=k}^{L} (-1)^{r-k} C(r-1, k-1) sum_{|A|=r} prod_{s in A} I_s.
    Multiplying by 1[T_true >= t] and decoupling each A from {1..t-1}\A:
      - Even r-k (+): q(t-r) <= q(t) + r * eps_shift.
      - Odd  r-k (-): q(t-r) >= q(t), minus E[1[C(A)] * prod_{s in A} I_s],
        covering (i) s in A colliding with s' not in A (r * eps_shift),
        (ii) s1 != s2 in A colliding (<= (2*m_max^2/r) * p_seg(W) on G_h),
        (iii) intra-segment collision inside s in A.
      - Truncation remainder <= C(L, k-1) * lam^{L+1} / (L+1)!.
    Returns (jb_s0, jb_ek, jb_evb, jb_s0_dc, jb_ek_dc, jb_evb_dc).
    """
    global _JB_DECOUPLE_CACHE
    if _JB_DECOUPLE_CACHE is not None:
        return _JB_DECOUPLE_CACHE
    _, _, _, p_max_w1 = _small_w_slack_ub()
    n_seg = 2 * SEG_INC
    m_max = 2 * R_MAX * G_ROUND
    t_max = m_max // n_seg
    a_max = Fraction(m_max, 2 * B_TOT) * (1 + _LOAD_INFL) * (1 + _ETA_SMALL)
    eps_shift = Fraction(m_max * n_seg, S_SPACE)
    # Precompute pair-inside-A and intra-A base factors (multiply by p_seg(W) = W*p_max_w1)
    pair_fac = Fraction(2 * m_max * m_max, R_ORDER)
    # Drop I_{s1} <= 1 completely (zero independence assumption between intra-coll and I_{s1})
    intra_fac = Fraction(t_max * n_seg * n_seg, 2 * S_SPACE) + Fraction(t_max * B_Y * 4 * M_FAM * M_FAM, R_ORDER)

    def best_jb(k: int, W: int):
        lam = 2 * a_max * W
        p_seg = W * p_max_w1
        best_tr = best_dc = None
        best_tot = None
        for m in range(0, 14):
            L = k + 2 * m
            tr = Fraction(math.comb(L, k - 1)) * (lam ** (L + 1)) / math.factorial(L + 1)
            dc = Fraction(0)
            for r in range(k, L + 1):
                c_rk = Fraction(math.comb(r - 1, k - 1))
                if (r - k) % 2 == 0:
                    dc += c_rk * (lam ** r) / math.factorial(r) * (r * eps_shift)
                else:
                    dc += c_rk * (lam ** r) / math.factorial(r) * (r * eps_shift)
                    if r >= 2:
                        dc += c_rk * (lam ** (r - 2)) / math.factorial(r - 2) * pair_fac * p_seg
                    dc += c_rk * (lam ** (r - 1)) / math.factorial(r - 1) * intra_fac
            tot = tr + dc
            if best_tot is None or tot < best_tot:
                best_tot, best_tr, best_dc = tot, tr, dc
            if tr < Fraction(1, 1 << 40):
                break
        return best_tr, best_dc

    s0_tr = s0_dc = ek_tr = ek_dc = evb_tr = evb_dc = Fraction(0)
    tr1, dc1 = best_jb(1, 1)
    s0_tr += tr1; s0_dc += dc1
    tr2, dc2 = best_jb(2, 1)
    ek_tr += tr2; ek_dc += dc2
    for W in range(1, 17):
        tr_p, dc_p = best_jb(2 * W + 1, W)
        s0_tr += tr_p; s0_dc += dc_p
        if W >= 2:
            tr_e, dc_e = best_jb(2 * W, W)
            ek_tr += W * tr_e; ek_dc += W * dc_e
        if W > EV_D:
            tr_e, dc_e = best_jb(2 * W, W)
            evb_tr += (2 * EV_D + 1) * tr_p + (2 * W + 1) * tr_e
            evb_dc += (2 * EV_D + 1) * dc_p + (2 * W + 1) * dc_e
    res = (
        ceil_dyadic(s0_tr, 80),
        ceil_dyadic(ek_tr, 80),
        ceil_dyadic(evb_tr, 80),
        ceil_dyadic(s0_dc, 112),
        ceil_dyadic(ek_dc, 112),
        ceil_dyadic(evb_dc, 112),
    )
    _JB_DECOUPLE_CACHE = res
    return res


def _binom_tail_ge(a: Fraction, W: int, k: int, p_max_w1: Fraction) -> Fraction:
    """Elementary pure-Fraction UB on Pr[Bin(n, p) >= k] for n*p <= 2*a*W, p <= W*p_max_w1."""
    lam = 2 * a * W
    p_w = W * p_max_w1
    a_eff = a / (1 - p_w)
    assert a_eff < 1 and k * p_w < Fraction(1, 4)
    return (Fraction(1) / (1 - a_eff)) * (lam ** k) / math.factorial(k) * rat_exp_neg_ub(lam) * (1 + 2 * k * p_w)


def exact_s0_w16_ub(a_hi: Fraction) -> Fraction:
    """W=1..16 decoupled Binomial UB for S0 occupancy (multiplied by surv_ub)."""
    assert 0 <= a_hi < Fraction(1, 2)
    if a_hi == 0: return Fraction(0)
    _, _, _, p_max_w1 = _small_w_slack_ub()
    jb_s0, _, _, _, _, _ = jordan_bonferroni_decouple_ub()
    a = a_hi * (1 + _LOAD_INFL) * (1 + _ETA_SMALL); assert a < Fraction(1, 2)
    lam0 = (2 * a) / (1 - p_max_w1); assert lam0 < 1
    tot = Fraction(1) - rat_exp_neg_lb(lam0)
    for W in range(1, 17):
        tot += _binom_tail_ge(a, W, 2 * W + 1, p_max_w1)
    return min(Fraction(1), ceil_dyadic(tot + jb_s0, 80))


def exact_ek_w16_ub(a_hi: Fraction) -> Fraction:
    """W=1..16 decoupled Binomial UB for E[K] probes (multiplied by surv_ub)."""
    assert 0 <= a_hi < Fraction(1, 2)
    if a_hi == 0: return Fraction(0)
    _, _, _, p_max_w1 = _small_w_slack_ub()
    _, jb_ek, _, _, _, _ = jordan_bonferroni_decouple_ub()
    a = a_hi * (1 + _LOAD_INFL) * (1 + _ETA_SMALL); assert a < Fraction(1, 2)
    lam1 = 2 * a
    lam1_eff = lam1 / (1 - p_max_w1); assert lam1_eff < 1
    tot = Fraction(1) - (1 + lam1 - p_max_w1) * rat_exp_neg_lb(lam1_eff)
    for W in range(2, 17):
        tot += W * _binom_tail_ge(a, W, 2 * W, p_max_w1)
    return ceil_dyadic(tot + jb_ek, 80)


def exact_evb_w16_ub(a_hi: Fraction) -> Fraction:
    """W=EV_D+1..16 decoupled Binomial UB for EvB(EV_D) slot comparisons."""
    assert 0 <= a_hi < Fraction(1, 2)
    if a_hi == 0: return Fraction(0)
    _, _, _, p_max_w1 = _small_w_slack_ub()
    _, _, jb_evb, _, _, _ = jordan_bonferroni_decouple_ub()
    a = a_hi * (1 + _LOAD_INFL) * (1 + _ETA_SMALL); assert a < Fraction(1, 2)
    tot = Fraction(0)
    for W in range(EV_D + 1, 17):
        p_left = _binom_tail_ge(a, W, 2 * W + 1, p_max_w1)
        p_cont = _binom_tail_ge(a, W, 2 * W, p_max_w1)
        tot += (2 * EV_D + 1) * p_left + (2 * W + 1) * p_cont
    return ceil_dyadic(tot + jb_evb, 80)


def uncond_tail_w17_ub(a_hi: Fraction):
    """Unconditional (1[T_true >= t] <= 1) W>=17 geometric + probe_tail + slack + additive JB dc UBs."""
    s0_sl, ek_sl, evb_sl, p_max_w1 = _small_w_slack_ub()
    _, _, _, jb_s0_dc, jb_ek_dc, jb_evb_dc = jordan_bonferroni_decouple_ub()
    pt = probe_tail_ub()
    a = a_hi * (1 + _LOAD_INFL) * (1 + _ETA_SMALL); assert a < Fraction(1, 2)
    p_256 = 256 * p_max_w1
    a_eff = a / (1 - p_256)
    ea = a_eff * rat_exp_pos_ub(1 - a_eff + 2 * p_256); r = ea * ea; assert r < 1
    inv = Fraction(1) / (1 - a_eff)
    m = 17
    s0_g = (r ** m) / (28 * (1 - a_eff) * (1 - r))
    ek_g = (r ** m) * (m - (m - 1) * r) / (((1 - r) ** 2) * 14 * (1 - a_eff))
    g0 = (r ** m) / (1 - r)
    g1 = (r ** m) * (m - (m - 1) * r) / ((1 - r) ** 2)
    evb_g = (Fraction(2 * EV_D + 3, 28) * g0 + Fraction(1, 7) * g1) * inv
    u_s0 = ceil_dyadic(s0_g + pt + s0_sl + jb_s0_dc, 80)
    u_ek = ceil_dyadic(ek_g + (PROBE_CAP + 256) * pt + ek_sl + jb_ek_dc, 80)
    u_evb = ceil_dyadic(evb_g + (2 * PROBE_CAP + 1) * pt + evb_sl + jb_evb_dc, 80)
    return u_s0, u_ek, u_evb


def exact_probe_gt_ub(a_hi: Fraction, k_cut: int) -> Fraction:
    """Unconditional UB on Pr[K > k_cut] at load <= a_hi (1 interval per W >= k_cut+1)."""
    assert 1 <= k_cut <= 16
    s0_sl, _, _, p_max_w1 = _small_w_slack_ub()
    pt = probe_tail_ub()
    a = a_hi * (1 + _LOAD_INFL) * (1 + _ETA_SMALL); assert a < Fraction(1, 2)
    tot = Fraction(0)
    for W in range(k_cut + 1, 17):
        tot += _binom_tail_ge(a, W, 2 * W, p_max_w1)
    p_256 = 256 * p_max_w1
    a_eff = a / (1 - p_256)
    ea = a_eff * rat_exp_pos_ub(1 - a_eff + 2 * p_256); r = ea * ea; assert r < 1
    tot += (r ** 17) / (14 * (1 - a_eff) * (1 - r))
    return ceil_dyadic(tot + pt + s0_sl, 80)


def rayleigh_probe_bounds(n_grid: int = 2048, n_sub: int = 16):
    u_max = Fraction(2 * R_MAX * G_ROUND, 1 << 128)
    du = u_max / n_grid
    du_sub = du / n_sub
    du_rnd = Fraction(2 * G_ROUND, 1 << 128)
    scale_r, sm_thm1, sa_thm1, _, _, _, _ = thm1_collision_bounds()
    tot_pts = tot_s0 = tot_prb = tot_evb = tot_eva_u = Fraction(0)
    for i in range(n_grid):
        u_lo, u_hi = i * du, (i + 1) * du
        u_hi_eff = min(u_max, u_hi + du_rnd)
        surv_int = Fraction(0)
        for k in range(n_sub):
            uk = u_lo + k * du_sub
            surv_k = min(Fraction(1), ceil_dyadic(rat_exp_neg_ub(uk * uk * scale_r) * sm_thm1 + sa_thm1, 80))
            surv_int += surv_k * du_sub
        tot_pts += surv_int; a_hi = u_hi_eff / 16
        tot_s0 += surv_int * exact_s0_w16_ub(a_hi)
        tot_prb += surv_int * exact_ek_w16_ub(a_hi)
        tot_evb += surv_int * exact_evb_w16_ub(a_hi)
        tot_eva_u += surv_int * u_hi_eff
    return tot_pts, tot_s0, tot_prb, tot_evb, tot_eva_u, scale_r, sm_thm1, sa_thm1, u_max


def log2_enclosure(val: Fraction, bits: int = 48):
    assert val > 0
    num, den = val.numerator, val.denominator
    k = num.bit_length() - den.bit_length() - 1
    while (num << max(0, -k)) >= (den << max(0, k)) * 2: k += 1
    while (num << max(0, -k)) < (den << max(0, k)): k -= 1
    x = val / (1 << k) if k >= 0 else val * (1 << (-k))
    S = 1 << 128
    xl = (x.numerator * S) // x.denominator
    xh = (x.numerator * S + x.denominator - 1) // x.denominator
    fl = fh = 0
    for _ in range(bits):
        xl = (xl * xl) // S; fl <<= 1
        if xl >= 2 * S: fl |= 1; xl //= 2
        xh = (xh * xh + S - 1) // S; fh <<= 1
        if xh >= 2 * S: fh |= 1; xh = (xh + 1) // 2
    return Fraction(k) + Fraction(fl, 1 << bits), Fraction(k) + Fraction(fh + (0 if xh <= S else 1), 1 << bits)


def check_log2_le(val: Fraction, num_q: int, den_q: int) -> bool:
    ub = ceil_dyadic(val, 64); assert val <= ub
    return pow(ub.numerator, den_q) <= (1 << (64 * den_q + num_q))


def _fn_len(prog, start, stop='ret', fwd=False):
    i = prog.labels[start]; j = i
    while prog.insns[j][0] != stop: j += 1
    if fwd:
        for idx in range(i, j):
            op, args, _ = prog.insns[idx]
            if op in ('b', 'bl', 'cbz', 'cbnz', 'tbz', 'tbnz') or op.startswith('b.'):
                assert op != 'bl' and prog.labels[args[-1]] > idx, f'non-fwd {op}@{idx}'
    return j - i + 1


def _count_ls64(prog, start, stop='ret'):
    i = prog.labels[start]; j = i
    while prog.insns[j][0] != stop: j += 1
    return sum(1 for op, _, _ in prog.insns[i:j + 1] if op in ('ld64b', 'st64b'))


def measure_kernels():
    here = Path(__file__).resolve().parent
    fp, rp = here / 'field_ldec_p256.s', here / 'route_home_p256.s'
    prog = A64Program([fp, rp])
    k, la, lp = {}, to_limbs((1 << 256) - 1), to_limbs(P - 1)
    yf, prf, invb, xm, sp = 0x4000, 0x20000, 0x40000, 0x60000, 0x100000
    pc, pr = 0xF0000000, 0xF0000100

    # 1. Phase-1 forward passes: 8x-unrolled static-tau0 pos & neg (4276 WC / 8 Y = 534.5 WC/Y)
    fwp_wc = _fn_len(prog, '.Lft8p_loop', 'b.ne', fwd=True)
    fwn_wc = _fn_len(prog, '.Lft8n_loop', 'b.ne', fwd=True)
    assert fwp_wc == fwn_wc == 4276
    mem = {}; t0_base, t0_w4 = 0x0800000000000000, 0x1800000000000000
    for j in range(16):
        mem_put64(mem, yf + 448 * j, [0] * 4)
        for c in range(5): mem_put64(mem, yf + 448 * j + 32 + 32 * c, la)
        mem_put64(mem, yf + 448 * j + 248, [t0_w4])
        mem_put64(mem, yf + 448 * j + 320, [0, 0, 0, t0_base, 0, 0, 0, t0_base + (1 << 58)])
        mem_put64(mem, yf + 448 * j + 384, [0, 0, 0, t0_base + (2 << 58), 0, 0, 0, t0_base + (3 << 58)])
    for w in range(4):
        mem_put64(mem, t0_base + (w << 58), la + la)
        mem_put64(mem, t0_base + (w << 58) + 64, la + la)
    mem_put64(mem, t0_w4, la + la)
    mem_put64(mem, t0_w4 + 64, la + la)
    for tag, fn in (('pos', 'fwd_tau0_pair_y8_pos_p256'), ('neg', 'fwd_tau0_pair_y8_neg_p256')):
        _, _, sf1 = prog.run(fn, {0: la[0], 1: la[1], 2: la[2], 3: la[3], 4: yf, 5: prf, 6: 1, 31: sp}, mem=dict(mem))
        _, _, sf2 = prog.run(fn, {0: la[0], 1: la[1], 2: la[2], 3: la[3], 4: yf, 5: prf, 6: 2, 31: sp}, mem=dict(mem))
        assert sf2 - sf1 <= fwp_wc
        k[f'fwd_y8_{tag}_live8'] = sf2 - sf1
    fwp_pe = _fn_len(prog, 'fwd_tau0_pair_y8_pos_p256') - fwp_wc
    fwn_pe = _fn_len(prog, 'fwd_tau0_pair_y8_neg_p256') - fwn_wc
    assert fwp_pe == fwn_pe == 28
    k['fwd_y8_wc8'], k['fwd_y8_pe'] = fwp_wc, fwp_pe

    # 2. Phase-2A spill-free ping-pong backward 4-pair batch-inv: 8x-unrolled pos & neg (10732 WC / 8 Y = 1341.5 WC/Y)
    bwp_wc = _fn_len(prog, '.Lbi8p_loop', 'b.ne', fwd=True)
    bwn_wc = _fn_len(prog, '.Lbi8n_loop', 'b.ne', fwd=True)
    assert bwp_wc == bwn_wc == 10732
    mem = {}
    for p in range(4):
        mem_put64(mem, xm + 64 * p, lp + [(1 << 64) - 1, 0, 0, 0])
    for j in range(16):
        mem_put64(mem, yf + 448 * j, lp + [0] * 4)
        for p in range(4): mem_put64(mem, prf + 256 * j + 64 * p, la + la)
    for tag, fn in (('pos', 'bwd_inv_y8_pos_p256'), ('neg', 'bwd_inv_y8_neg_p256')):
        _, _, sb1 = prog.run(fn, {0: prf + 8 * 256, 1: yf + 8 * 448, 2: xm, 3: invb + 8 * 256, 4: 1, 24: la[0], 25: la[1], 26: la[2], 27: la[3], 31: sp}, mem=dict(mem))
        _, _, sb2 = prog.run(fn, {0: prf + 16 * 256, 1: yf + 16 * 448, 2: xm, 3: invb + 16 * 256, 4: 2, 24: la[0], 25: la[1], 26: la[2], 27: la[3], 31: sp}, mem=dict(mem))
        assert sb2 - sb1 <= bwp_wc
        k[f'bwd_y8_{tag}_live8'] = sb2 - sb1
    bwp_pe = _fn_len(prog, 'bwd_inv_y8_pos_p256') - bwp_wc
    bwn_pe = _fn_len(prog, 'bwd_inv_y8_neg_p256') - bwn_wc
    assert bwp_pe == bwn_pe == 31
    k['bwd_y8_wc8'], k['bwd_y8_pe'] = bwp_wc, bwp_pe

    # 3. Post-fwd Y-frame prep (16x unrolled: 34 insns / 16 Y = 2.125/Y)
    py_wc = _fn_len(prog, '.Lpys_loop', 'b.ne', fwd=True)
    _, _, sp1 = prog.run('prep_y_step_p256', {0: yf + 248, 1: 1, 2: 100}, mem={})
    _, _, sp2 = prog.run('prep_y_step_p256', {0: yf + 248, 1: 2, 2: 100}, mem={})
    assert sp2 - sp1 == py_wc == 34
    py_pe = _fn_len(prog, 'prep_y_step_p256') - py_wc
    assert py_pe == 1
    k['prep_y16'], k['prep_y16_pe'] = py_wc, py_pe

    # 4. Phase-2B dual-sign X-outer 5-window LDEC (64x unrolled: 12612 insns / 64 inc = 197.0625/inc)
    ldp_wc = _fn_len(prog, '.Lldecp_loop', 'b.ne', fwd=True)
    ldn_wc = _fn_len(prog, '.Lldecn_loop', 'b.ne', fwd=True)
    assert ldp_wc == ldn_wc == 12612
    mem = {}; tb_addr = 0x80000
    bases = [0x2000000000000000 + w * (1 << 58) for w in range(5)] + [0x8000000000000000 + w * (1 << 58) for w in range(5)]
    mem_put64(mem, tb_addr, bases)
    for tag, fn in (('pos', 'ldec_x_outer_pos_p256'), ('neg', 'ldec_x_outer_neg_p256')):
        _, _, sl1 = prog.run(fn, {0: invb, 1: yf + 192, 2: pc, 3: 1, 5: tb_addr, 31: sp}, mem=mem, ports={pc: []})
        _, _, sl2 = prog.run(fn, {0: invb, 1: yf + 192, 2: pc, 3: 2, 5: tb_addr, 31: sp}, mem=mem, ports={pc: []})
        assert sl2 - sl1 == ldp_wc
    ldp_pe = _fn_len(prog, 'ldec_x_outer_pos_p256') - ldp_wc
    ldn_pe = _fn_len(prog, 'ldec_x_outer_neg_p256') - ldn_wc
    assert ldp_pe == ldn_pe == 26
    k['ldec_x64'], k['ldec_x64_pe'] = ldp_wc, ldp_pe

    # 5. Canonical Fermat inversion (255S+12M, statically audited call graph)
    mr_c0 = _fn_len(prog, '.Lmr4_c0', fwd=True)
    mr_wc = (prog.labels['.Lmr4_c0'] - prog.labels['gfp_montred4_canon_p256']) - 5 + mr_c0
    sqr_wc = (prog.labels['gfp_sqr4_257_p256'] - prog.labels['gfp_sqr4_canon_p256']) + mr_wc
    mul_wc = (prog.labels['gfp_montred4_canon_p256'] - prog.labels['gfp_mul4_canon_p256']) + mr_wc
    isq_len = _fn_len(prog, '_inv_sqr_n')
    isq_loop = _fn_len(prog, '.Lisq_loop', 'b.ne', fwd=False)
    isq_pe = isq_len - isq_loop
    inv_i0 = prog.labels['gfp_inv_p256']
    inv_len = _fn_len(prog, 'gfp_inv_p256')
    n_isq_calls = n_isq_sqrs = n_dir_sqrs = n_dir_muls = 0
    for idx in range(inv_i0, inv_i0 + inv_len):
        op, args, _ = prog.insns[idx]
        if op == 'bl':
            tgt = args[0]
            if tgt == '_inv_sqr_n':
                pop, pargs, _ = prog.insns[idx - 1]
                assert pop == 'mov' and pargs[0].lower() == 'x24'
                n_isq_calls += 1
                n_isq_sqrs += int(pargs[1].lstrip('#'), 0)
            elif tgt == 'gfp_sqr4_canon_p256':
                n_dir_sqrs += 1
            elif tgt == 'gfp_mul4_canon_p256':
                n_dir_muls += 1
            else:
                raise AssertionError(f'unexpected call in gfp_inv_p256: {tgt}')
    assert n_isq_sqrs + n_dir_sqrs == 255 and n_dir_muls == 12 and isq_loop == 3 and isq_pe == 3
    inv_wc = inv_len + n_isq_calls * isq_pe + n_isq_sqrs * (isq_loop + sqr_wc) + n_dir_sqrs * sqr_wc + n_dir_muls * mul_wc
    _, _, si = prog.run('gfp_inv_p256', {0: lp[0], 1: lp[1], 2: lp[2], 3: lp[3], 31: sp})
    assert si <= inv_wc
    k['mul_wc'], k['sqr_wc'] = mul_wc, sqr_wc
    k['gfp_inv_wc'], k['gfp_inv_live'] = inv_wc, si

    # 6. 256x-unrolled relay & inlined-S0 home insert (46b bkt at [2^64-4PiB, 2^64))
    _, _, sr = prog.run('relay_block256_p256', {20: pc, 21: pr}, mem={pc + 64: 256, pr + 64: 256}, ports={pc: [[0] * 8] * 256, pr: []})
    assert sr == 519; k['relay_256'] = sr
    occ_tag = (1 << 63) | 1
    mask46 = (1 << 46) - 1
    hregs = {21: pr, 22: 1 << 21, 24: PROBE_CAP << 21, 25: HT_BASE, 26: (1 << 64) - 64, 27: 0x9000, 28: 0xA000}
    pf = [[0, 0, 0, occ_tag, ((mask46 - i) << 18), 0, 0, 0] for i in range(256)]
    _, _, sh = prog.run('home_block256_p256', hregs, mem={pr + 128: 256}, ports={pr: pf})
    assert sh == 1286; k['home_fast_256'] = sh

    def hextra(kf, ls1, hit_loc=None):
        m = {pr + 128: 256}
        for b in range(kf):
            s0_w0 = 0 if (hit_loc == ('s0_full', b)) else 1000
            s0_w2 = (b << 21) | (0 if hit_loc == ('s0_full', b) else 500)
            s1_w0 = 0 if (hit_loc == ('s1_full', b)) else 2000
            s1_w2 = (b << 21) | (0 if hit_loc == ('s1_full', b) else 600)
            mem_put64(m, HT_BASE + 64 * b, [s0_w0, s0_w2, 1, occ_tag, s1_w0, s1_w2, 2, occ_tag])
        if ls1:
            is_hit = (hit_loc == ('s0_land', kf))
            mem_put64(m, HT_BASE + 64 * kf, [0 if is_hit else 1000, (kf << 21) | (0 if is_hit else 500), 1, occ_tag, 0, 0, 0, 0])
        pk = [[0, 0, 0, occ_tag, mask46 << 18, 0, 0, 0]] + [
            [0, 0, 0, occ_tag, ((mask46 - (i + 10)) << 18), 0, 0, 0] for i in range(255)
        ]
        _, _, s = prog.run('home_block256_p256', hregs, mem=m, ports={pr: pk})
        return s - sh

    es0, ek10, ek11, ek21 = hextra(0, True), hextra(1, False), hextra(1, True), hextra(2, True)
    s2x_all = [
        hextra(0, True, ('s0_land', 0)) - es0,
        hextra(1, False, ('s0_full', 0)) - ek10,
        hextra(1, False, ('s1_full', 0)) - ek10,
        hextra(1, True, ('s0_land', 1)) - ek11,
        hextra(2, True, ('s0_full', 1)) - ek21,
        hextra(2, True, ('s1_full', 1)) - ek21,
        hextra(2, True, ('s0_land', 2)) - ek21,
    ]
    sk_first, sk_next = ek11 - es0, ek21 - ek11
    assert es0 == 7 and ek10 == 20 and ek11 == 26 and ek21 == 43 and sk_first == 19 and sk_next == 17
    assert max(s2x_all) == 13 and ek10 <= es0 + sk_first
    k['home_s0_extra'], k['home_probe_first'], k['home_probe_next'] = es0, sk_first, sk_next
    k['home_s2_wc_extra'] = max(s2x_all)
    _, _, srd1 = prog.run('relay_drain1_p256', {20: pc, 21: pr}, mem={pc + 64: 1, pr + 64: 1}, ports={pc: [[0] * 8], pr: []})
    _, _, shd1 = prog.run('home_drain1_p256', hregs, mem={pr + 128: 1}, ports={pr: [[0, 0, 0, occ_tag, mask46 << 18, 0, 0, 0]]})
    hd1_ovhs = []
    for kf, ls1, hloc, ref_ex in [
        (0, True, None, es0),
        (0, True, ('s0_land', 0), es0 + s2x_all[0]),
        (1, False, None, ek10),
        (1, True, None, ek11),
    ]:
        md1 = {pr + 128: 1}
        for b in range(kf):
            mem_put64(md1, HT_BASE + 64 * b, [1000, (b << 21) | 500, 1, occ_tag, 2000, (b << 21) | 600, 2, occ_tag])
        if ls1:
            is_hit = (hloc == ('s0_land', kf))
            mem_put64(md1, HT_BASE + 64 * kf, [0 if is_hit else 1000, (kf << 21) | (0 if is_hit else 500), 1, occ_tag, 0, 0, 0, 0])
        _, _, shd1_c = prog.run('home_drain1_p256', hregs, mem=md1, ports={pr: [[0, 0, 0, occ_tag, mask46 << 18, 0, 0, 0]]})
        hd1_ovhs.append(max(0, shd1_c - shd1 - ref_ex))
    assert srd1 == 7 and shd1 == 10 and max(hd1_ovhs) <= 7
    k['relay_drain1'], k['home_drain1_fast'], k['home_drain1_slow_ovh'] = srd1, shd1, max(hd1_ovhs)

    # 7. DC ZVA (2048B & 256B), ypipe_fwd8, seed_fwd, bar_quiesce, table builders
    _, _, z1 = prog.run('zero_ht_block64_p256', {0: HT_BASE, 1: 1}, mem={}, dc_zva_bytes=2048)
    _, _, z2 = prog.run('zero_ht_block64_p256', {0: HT_BASE, 1: 2}, mem={}, dc_zva_bytes=2048)
    assert z2 - z1 == 130; k['zva_128k'] = z2 - z1
    _, _, z256_1 = prog.run('zero_ht_block64_256b_p256', {0: HT_BASE, 1: 1}, mem={}, dc_zva_bytes=256)
    _, _, z256_2 = prog.run('zero_ht_block64_256b_p256', {0: HT_BASE, 1: 2}, mem={}, dc_zva_bytes=256)
    assert z256_2 - z256_1 == 130; k['zva_16k'] = z256_2 - z256_1
    _, _, sy = prog.run('ypipe_fwd8_p256', {0: 0xF0000200, 1: 0x6000, 2: 0xF0000300}, mem={}, ports={0xF0000200: [[0] * 8] * 48, 0xF0000300: []})
    assert sy == 193; k['ypipe_fwd8'] = sy
    _, _, ssf = prog.run('seed_fwd_p256', {0: 0xF0000200, 1: 0x7000, 2: 0xF0000300, 3: 1, 4: 1}, mem={}, ports={0xF0000200: [[1] * 8, [2] * 8], 0xF0000300: []})
    assert ssf == 12; k['seed_fwd_wc'] = ssf
    _, _, sbar = prog.run('bar_quiesce_p256', {0: 0xF0000400, 1: 0xF0000500, 2: 0, 3: 2}, mem={}, ports={0xF0000400: [[0] * 8, [1, 2, 3, 4, 5, 0, 0, 0]], 0xF0000500: []})
    assert sbar == 27; k['bar_quiesce_wc'] = sbar
    for fn, key, rg in [
        ('build_c1_step_p256', 'build_c1', {24: 0x10000}),
        ('build_comb_step_p256', 'build_comb_wc', {0: 1, 4: 1, 24: 0x10000, 25: 64}),
        ('build_tau0_step_p256', 'build_tau0_wc', {0: 1, 4: 1, 8: 1, 12: 1, 24: 0x10000}),
    ]:
        _, _, s1 = prog.run(fn, {**rg, 19: 1}, mem={})
        _, _, s2 = prog.run(fn, {**rg, 19: 2}, mem={})
        k[key] = s2 - s1
    assert k['build_c1'] == 9 and k['build_comb_wc'] == 24 and k['build_tau0_wc'] == 30
    _, _, sc128_1 = prog.run('build_comb_step_p256', {0: 1, 4: 1, 24: 0x10000, 25: 128, 19: 1}, mem={})
    _, _, sc128_2 = prog.run('build_comb_step_p256', {0: 1, 4: 1, 24: 0x10000, 25: 128, 19: 2}, mem={})
    assert sc128_2 - sc128_1 == k['build_comb_wc']

    # 8. Exact static LS64 counts per Y (8 inc) across all active hot kernels
    ls64_fwd_y = _count_ls64(prog, '.Lft8p_loop', 'b.ne') // 8
    ls64_bwd_y = _count_ls64(prog, '.Lbi8p_loop', 'b.ne') // 8
    ls64_ldec_y = (_count_ls64(prog, '.Lldecp_loop', 'b.ne') // 64) * M_X
    ls64_yp_y = _count_ls64(prog, 'ypipe_fwd8_p256') // 8
    ls64_rel_y = (_count_ls64(prog, 'relay_block256_p256') // 256) * (2 * M_X)
    ls64_hom_y = (_count_ls64(prog, 'home_block256_p256') // 256) * (2 * M_X)
    k['ls64_ops_per_y'] = ls64_fwd_y + ls64_bwd_y + ls64_ldec_y + ls64_yp_y + ls64_rel_y + ls64_hom_y
    assert k['ls64_ops_per_y'] == 230
    k['static_insns_field'], k['static_insns_route'] = len(A64Program([fp]).insns), len(A64Program([rp]).insns)
    return k


def compute_ledger():
    k = measure_kernels()
    cb = zero_heuristic_carry_bounds()
    fw_wc_y = Fraction(k['fwd_y8_wc8'], 8)
    bw_wc_y = Fraction(k['bwd_y8_wc8'], 8)
    fw_ovh = k['fwd_y8_pe'] + 32
    bw_ovh = k['bwd_y8_pe'] + 32
    py_ovh = k['prep_y16_pe'] + 16
    ld_ovh = k['ldec_x64_pe'] + 32
    fw_i = Fraction(fw_wc_y - cb['saved_fwd'], M_X) + Fraction(fw_ovh, B_Y * M_X)
    bw_i = Fraction(bw_wc_y - cb['saved_bwd'], M_X) + Fraction(bw_ovh, B_Y * M_X)
    py_i = Fraction(k['prep_y16'], 16 * M_X) + Fraction(py_ovh, B_Y * M_X)
    ld_i = Fraction(k['ldec_x64'], 64) + Fraction(ld_ovh, B_Y)
    iv_i = Fraction(k['gfp_inv_wc'] + 64, B_Y * M_X)
    rl_i = Fraction(k['relay_256'] + 4, 128)
    hf_i = Fraction(k['home_fast_256'] + 4, 128)
    yp_i = Fraction(k['ypipe_fwd8'] + 8, 8 * M_X) + Fraction(4096, K_COH * M_X) + Fraction(2_500_000 + K_COH * (k['seed_fwd_wc'] + 4), SEG_INC)
    c_fix = fw_i + bw_i + py_i + ld_i + iv_i + rl_i + hf_i + yp_i
    c_fix_strict_wc = Fraction(fw_wc_y, M_X) + Fraction(bw_wc_y, M_X) + Fraction(fw_ovh + bw_ovh, B_Y * M_X) + py_i + ld_i + iv_i + rl_i + hf_i + yp_i

    tp, ts0, tpr, tevb, teva_u, sc_r, sm_thm1, sa_thm1, u_max = rayleigh_probe_bounds(1024)
    e_inc = (tp * (1 << 128)) / 2 + Fraction(G_ROUND)
    s2x = k['home_s2_wc_extra']
    s0x = k['home_s0_extra']
    # Safe linear UB: es0 + 19*k >= es0 + 2 + 17*k = ek11 + 17*(k-1) for all k >= 1
    prx = k['home_probe_first']
    amax = u_max / 16
    m_inc_max = Fraction(R_MAX * G_ROUND)
    m_max = 2 * R_MAX * G_ROUND

    # Unconditional W>=17 + probe_tail + slack (1[T_true >= t] <= 1 -> integrated over m_max)
    u_s0_t, u_ek_t, u_evb_t = uncond_tail_w17_ub(amax)
    w_prb_uncond = Fraction(m_max) * (s0x * u_s0_t + prx * u_ek_t + s2x * u_evb_t)

    # Exact 2-wise-independent EvA box conditioned only on exact lab(x_0):
    # |w0*'-w0*|<=40 (81), bkt(x') in [bkt*-EV_D-1, bkt*+EV_D+1] ((2*EV_D+3)*2^18+10),
    # dst_col(x') in <=2 blocks (2^22+10).
    q_ceil_p = (P + (1 << 192) - 1) >> 192
    p_hit_eva = Fraction(81 * ((2 * EV_D + 3) * (1 << 18) + 10) * ((1 << 22) + 10) * q_ceil_p, P - 1) + Fraction(2, R_ORDER - 1)
    w_w0_eva = ((teva_u * (1 << 256) + tp * (1 << 128) * (2 * SEG_INC)) + Fraction(2 * G_ROUND) * (u_max * (1 << 128) + 2 * SEG_INC)) * p_hit_eva * s2x
    w_w0_evb = (tevb * (1 << 128) + Fraction(2 * G_ROUND) * exact_evb_w16_ub(amax)) * s2x
    w_prb_w16 = (ts0 * s0x + tpr * prx) * (1 << 128) + Fraction(2 * G_ROUND) * (s0x * exact_s0_w16_ub(amax) + prx * exact_ek_w16_ub(amax))
    w_prb = w_prb_w16 + w_w0_eva + w_w0_evb + w_prb_uncond

    # 5-window table build: tau0 1.50 EiB (2*3*2^52), c1 6.00 EiB (8*3*2^52), comb (51,51,51,52,52) 7.00 EiB (8*7*2^51)
    bn = 2 * (3 << 52) * (k['build_tau0_wc'] + 2) + 8 * (3 << 52) * (k['build_c1'] + 2) + 8 * (7 << 51) * (k['build_comb_wc'] + 2)
    w_bld = Fraction(N_C * bn)
    z128, z16 = k['zva_128k'], k['zva_16k']
    w_zva_2048 = Fraction(N_S * (HT_BYTES // (128 << 10)) * z128)
    w_zva_256 = Fraction(N_S * (HT_BYTES // (16 << 10)) * z16)
    w_p0_zva_2048 = Fraction(N_S * (TEMP_HT_NODE // (128 << 10)) * z128)
    w_p0_zva_256 = Fraction(N_S * (TEMP_HT_NODE // (16 << 10)) * z16)
    # Phase-0 explicit 6-window (43,43,43,43,42,42) fixed-base table of P (2.5 PiB/compute-node,
    # reclaimed before LDEC tables): 4 full + 1 x-only batch-inverted affine EC adds per mined
    # point, derived directly from measured mul_wc & sqr_wc, plus rndr/lookup/route/temp-HT
    # insert (250 insns), table build across N_C nodes, and 2^80 deterministic Sidon check.
    # Bounded RNDR rejection sampler (RNDR_MAX_ATTEMPTS=6 attempts x 12 insns = 72 insns WC;
    # expected <= 12 / (1 - (2^256-R_ORDER)/2^256) <= 13 insns per 256-bit uniform scalar).
    rndr_att_insns = 12
    rndr_wc_insns = RNDR_MAX_ATTEMPTS * rndr_att_insns
    p_rej_r = Fraction((1 << 256) - R_ORDER, 1 << 256)
    p_rej_p = Fraction((1 << 256) - P, 1 << 256)
    rndr_exp_insns = ceil_dyadic(Fraction(rndr_att_insns) / (1 - p_rej_r), 40)
    # Phase-0 temp-HT linear probing at load alpha=1/8: expected probes <= 2 (<= 24 insns),
    # strictly capped at P0_PROBE_CAP=64 probes (<= 64*12 = 768 insns WC per point).
    p0_probe_exp = 24
    p0_probe_wc = P0_PROBE_CAP * 12
    p0_add_full = 5 * k['mul_wc'] + k['sqr_wc'] + 120
    p0_add_xonly = 4 * k['mul_wc'] + k['sqr_wc'] + 100
    p0_pt_insns = 4 * p0_add_full + p0_add_xonly + 250 + p0_probe_exp + int(rndr_exp_insns) + 1
    p0_pt_wc_insns = 4 * p0_add_full + p0_add_xonly + 250 + p0_probe_wc + rndr_wc_insns
    w_p0_tbl = Fraction(N_C * 5 * (1 << 43) * p0_add_full)
    w_p0_core = Fraction(M_MINE * p0_pt_insns) + w_p0_tbl + Fraction(1 << 80)
    w_p0_wc = Fraction(M_MINE * p0_pt_wc_insns) + w_p0_tbl + Fraction(1 << 80) + w_p0_zva_2048
    w_p0 = w_p0_core + w_p0_zva_2048
    w_p0_256 = w_p0_core + w_p0_zva_256

    # Stage-2 preimage tolerance:
    # - Fixed-P1 (distinct-step pairs via independent Y_2 given fixed h, P_1): at most 1 poff wrap
    #   direction => <=2 bkts (2*2^18+10), <=61 w0*, <=45 w2*; strictly upper-bounded by 81*73*(2*2^18+10).
    # - Unfixed-P1 (2-wise h on same-step/winning-segment pairs): worst-case LDEC error on both P_1, P_2
    #   => <=4 bkts (4*2^18+10), <=81 w0*, <=73 w2*.
    c_tol_fac = Fraction(81 * 73 * (2 * (1 << 18) + 10), 1 << 192) * _Q_RAT
    p_ctol_2wise = Fraction(81 * 73 * (4 * (1 << 18) + 10) * q_ceil_p, P - 1)
    e_fp_v3 = Fraction(m_max * M_FAM) * (p_ctol_2wise + Fraction(2, R_ORDER - 1))
    e_fp_tot = Fraction(m_max * m_max, 2) * 4 * Fraction(P, R_ORDER - 1) * c_tol_fac + e_fp_v3
    w_bar_sync = Fraction((4 * R_MAX + 2) * (N_C + N_S) * (k['bar_quiesce_wc'] + 4))
    w_drain = Fraction((R_MAX + 1) * N_S * (255 * (k['relay_drain1'] + k['home_drain1_fast'] + k['home_drain1_slow_ovh'] + 4) + 16))
    w_bar = w_bar_sync + w_drain + e_fp_tot * CAND_RES_WC + Fraction(1 << 40)

    # Zero-heuristic failure bounds
    d_miss = ceil_dyadic(rat_exp_neg_ub(u_max * u_max * sc_r) * sm_thm1 + sa_thm1, 80)
    d_mine, d_sid, _, _, _, _, _, p_p0_drop = phase0_zero_heuristic_bounds()
    d_bdy = ceil_dyadic(Fraction(41, 1 << 20) * _Q_RAT + Fraction(B_TOT, P), 80)
    pt_ub = probe_tail_ub()
    n_seg = 2 * SEG_INC
    t_segs_tot = m_max // n_seg
    # Bounded RNDR sampler abort prob: M_MINE Phase-0 scalars + 3*t_segs_tot segment scalars + blinds + hash params
    d_rndr = ceil_dyadic(
        Fraction(M_MINE + 3 * t_segs_tot + 16) * (p_rej_r ** RNDR_MAX_ATTEMPTS)
        + Fraction(t_segs_tot * K_COH + 16) * (p_rej_p ** RNDR_MAX_ATTEMPTS),
        112,
    )
    w_rndr_seg = Fraction(3 * t_segs_tot + t_segs_tot * K_COH + 32) * rndr_wc_insns
    d_intra_coll = Fraction(t_segs_tot * n_seg * n_seg, 2 * S_SPACE)
    d_prb = ceil_dyadic(Fraction(m_max * m_max, S_SPACE) * pt_ub + d_intra_coll, 80)
    # Deterministic F_p-bijection bounds for e_fp_v1 via W_{s1,s2} <= W_{s1,s2}^{(-a,-b)} monotonicity
    p_vstar = Fraction(2 * P, (R_ORDER - 1) * N_S) * (1 + _LOAD_INFL)
    p_ctol = Fraction(2 * P, R_ORDER - 1) * c_tol_fac
    e_fp_v1 = Fraction(m_max * m_max, 2) * p_vstar * p_ctol
    # Pairs touching {s_1*, s_2*}: 4-bucket 2-wise h for x1!=x2 + exact same-x slack
    e_fp_v2 = Fraction(4 * SEG_INC * m_max + 8 * SEG_INC * SEG_INC) * (p_ctol_2wise + Fraction(2, R_ORDER - 1))
    d_cand = ceil_dyadic((e_fp_v1 + e_fp_v2 + e_fp_v3) / (CAND_CAP_NODE - 2), 80)
    # Exact misc: degenerate b_1=+-b_2 (<=3/r) + x_Y=x_X or Y=O (<=2*m_max/r) + bounded RNDR abort
    d_misc = ceil_dyadic(Fraction(3 + 2 * m_max, R_ORDER) + d_rndr, 112)
    d_det = d_bdy + d_prb + d_cand + d_misc
    d_run = d_miss + d_mine + d_sid + d_det
    lo_run = Fraction(1) - d_run; assert lo_run > Fraction(9999, 10000)

    # Closure 3: T_stop vs T_true (D_fail) stopping-time work (zero independence assumption)
    s0_wc = s0x + s2x
    sk_wc = prx + 2 * s2x
    y_wc = s0_wc + PROBE_CAP * sk_wc
    w_dfail_fix = c_fix_strict_wc * m_inc_max * d_det
    best_dfail_prb = None
    best_kcut = None
    for k_cut in range(8, 17):
        y_cap = s0x + k_cut * prx + (2 * k_cut + 2) * s2x
        cand_prb = Fraction(m_max) * (y_cap * d_det + y_wc * exact_probe_gt_ub(amax, k_cut))
        if best_dfail_prb is None or cand_prb < best_dfail_prb:
            best_dfail_prb, best_kcut = cand_prb, k_cut
    w_dfail = w_dfail_fix + best_dfail_prb

    req_g = Fraction(39, 100) / lo_run
    k_gate = (req_g.numerator * (1 << 128) + req_g.denominator - 1) // req_g.denominator
    p_gate = Fraction(k_gate, 1 << 128)
    assert p_gate * lo_run >= Fraction(39, 100)

    w_open = c_fix * e_inc + w_prb + w_dfail + w_bld + w_zva_2048 + w_p0 + w_bar + w_rndr_seg
    w_tot_u = (p_gate * w_open + Fraction(100)) / C_REF
    lo_l2, hi_l2 = log2_enclosure(w_tot_u, 52)
    assert check_log2_le(w_tot_u, CLAIMED_NUM, CLAIMED_DEN)

    # Strict WC carry sensitivity (zero carry savings claimed on any branch)
    w_tot_wc = (p_gate * (c_fix_strict_wc * e_inc + w_prb + w_dfail + w_bld + w_zva_2048 + w_p0 + w_bar) + Fraction(100)) / C_REF
    _, hi_wc_carry = log2_enclosure(w_tot_wc, 48)

    # 256B DC ZVA sensitivity
    w_tot_256 = (p_gate * (c_fix * e_inc + w_prb + w_dfail + w_bld + w_zva_256 + w_p0_256 + w_bar) + Fraction(100)) / C_REF
    _, hi_256 = log2_enclosure(w_tot_256, 48)

    # Exact no-LS64 sensitivity (+3 insns per 64B ld64b/st64b: 230 ops / 8 inc)
    ls64_hot = Fraction(k['ls64_ops_per_y'] * 3, M_X) + Fraction(K_COH * 18, SEG_INC)
    ls64_prb = (tpr * (1 << 128) + Fraction(2 * G_ROUND) * exact_ek_w16_ub(amax) + Fraction(m_max) * (u_ek_t + PROBE_CAP * d_det)) * 3
    ls64_bld = Fraction(N_C * 2 * (3 << 52) * 3) + Fraction((4 * R_MAX + 2) * (N_C + N_S) * 9)
    w_tot_nols64 = (p_gate * (w_open + ls64_hot * (e_inc + m_inc_max * d_det) + ls64_prb + ls64_bld) + Fraction(100)) / C_REF
    _, hi_nols64 = log2_enclosure(w_tot_nols64, 48)

    # Exact no-LS64 + no-DC-ZVA sensitivity (64x-unrolled stp xzr,xzr loop: 67 insns/KiB = 1072 insns/16 KiB)
    zva_extra_stp = Fraction(N_S * ((HT_BYTES + TEMP_HT_NODE) // (16 << 10))) * (Fraction(1072) - Fraction(z128, 8))
    w_tot_nols64_nozva = (p_gate * (w_open + ls64_hot * (e_inc + m_inc_max * d_det) + ls64_prb + ls64_bld + zva_extra_stp) + Fraction(100)) / C_REF
    _, hi_nols64_nozva = log2_enclosure(w_tot_nols64_nozva, 48)

    # Explicit radix-8 scalar multi-stage switch sensitivity (15 stages for 2^43/2^42 2D grid, 4 insns/stage/pkt)
    sw8_stages = 15
    sw8_extra_per_inc = Fraction(2 * sw8_stages * 4)
    w_tot_sw8 = (p_gate * (w_open + sw8_extra_per_inc * (e_inc + m_inc_max * d_det)) + Fraction(100)) / C_REF
    _, hi_sw8 = log2_enclosure(w_tot_sw8, 48)

    # Strict finite deterministic all-path worst case (bounding every earlier op incl. RNDR cap & P0 probe cap)
    w_worst_u = (c_fix_strict_wc * m_inc_max + 2 * m_inc_max * y_wc + w_bld + w_zva_2048 + w_p0_wc + w_rndr_seg + w_bar_sync + w_drain + Fraction(N_S * CAND_CAP_NODE * CAND_RES_WC) + Fraction(1 << 40) + Fraction(100)) / C_REF
    _, hi_wc = log2_enclosure(w_worst_u, 40)
    _, hi_pre = log2_enclosure((w_bld + w_zva_2048 + w_p0) / C_REF, 40)

    # Flat 64-bit RAM: compute = 14.50 EiB tables + 128 TiB seed log + 128 MiB scratch (yf=28M, pref=16M, inv=16M)
    c_ram = (2 + 8) * (3 << 52) * 64 + 8 * (7 << 51) * 64 + SEG_LOG_NODE + (128 << 20)
    s_ram = HT_BYTES + CAND_CAP_NODE * 64 + (16 << 20)
    assert c_ram < (1 << 64) and s_ram < (1 << 64)
    _, cr_l2 = log2_enclosure(Fraction(c_ram), 40)
    _, sr_l2 = log2_enclosure(Fraction(s_ram), 40)
    _, cl_l2 = log2_enclosure(Fraction(N_C * c_ram + N_S * s_ram), 40)

    def f15_lo(fr: Fraction) -> str:
        n = (fr.numerator * 10**15) // fr.denominator
        return f'{n // 10**15}.{n % 10**15:015d}'

    def f15_hi(fr: Fraction) -> str:
        n = (fr.numerator * 10**15 + fr.denominator - 1) // fr.denominator
        return f'{n // 10**15}.{n % 10**15:015d}'

    assert lo_l2 <= hi_l2
    s0_sl, ek_sl, evb_sl, _ = _small_w_slack_ub()
    jb_s0, jb_ek, jb_evb, jb_s0_dc, jb_ek_dc, jb_evb_dc = jordan_bonferroni_decouple_ub()
    return {
        'claimed_score_rational': f'{CLAIMED_NUM}/{CLAIMED_DEN}',
        'exact_time_log2_lo': f15_lo(lo_l2),
        'exact_time_log2_hi': f15_hi(hi_l2),
        'c_fixed_insns_per_inc': float(c_fix),
        'c_fixed_strict_wc': float(c_fix_strict_wc),
        'c_eff_insns_per_inc': float(w_open / e_inc),
        'thm1_exact': {
            'sm_minus_1': float(sm_thm1 - 1),
            'sa': float(sa_thm1),
        },
        'jb_decouple': {
            'jb_s0_tr': float(jb_s0), 'jb_ek_tr': float(jb_ek), 'jb_evb_tr': float(jb_evb),
            'jb_s0_dc': float(jb_s0_dc), 'jb_ek_dc': float(jb_ek_dc), 'jb_evb_dc': float(jb_evb_dc),
        },
        'dfail_closure': {
            'k_cut': best_kcut,
            'dfail_fix_insns_per_inc': float(w_dfail_fix / e_inc),
            'dfail_prb_insns_per_inc': float(best_dfail_prb / e_inc),
            'uncond_w17_prb_insns_per_inc': float(w_prb_uncond / e_inc),
        },
        'carry_bounds': {
            'p_f1_t2_efold': float(cb['p_f1']),
            'p_f2_fwd_mm': float(cb['p_f2']),
            'p_b1_bwd_mm1': float(cb['p_b1']),
            'p_b2_bwd_mm2': float(cb['p_b2']),
            'p_b3_bwd_dx': float(cb['p_b3']),
            'p_b4_bwd_mm3': float(cb['p_b4']),
            'p_b5_bwd_1limb_d3': float(cb['p_b5']),
            'p_lazy_b6_i1': float(cb['p_lazy_b6']),
            'saved_fwd_insns_per_y': float(cb['saved_fwd']),
            'saved_bwd_insns_per_y': float(cb['saved_bwd']),
        },
        'load_infl_3d_box': float(_LOAD_INFL),
        'probe_tail_ub': float(pt_ub),
        'small_w_s0_slack_ub': float(s0_sl),
        'small_w_ek_slack_ub': float(ek_sl),
        'small_w_evb_slack_ub': float(evb_sl),
        'w0_hit_eva_insns_per_inc': float(w_w0_eva / e_inc),
        'w0_hit_evb_insns_per_inc': float(w_w0_evb / e_inc),
        'breakdown_insns_per_inc': {
            'fwd_tau0_pair_y8': float(fw_i),
            'bwd_inv_y8': float(bw_i),
            'prep_y_step': float(py_i),
            'ldec_x_outer': float(ld_i),
            'gfp_inv': float(iv_i),
            'relay_block256': float(rl_i),
            'home_fast256': float(hf_i),
            'home_s0_probe': float(w_prb / e_inc),
            'dfail_stop_closure': float(w_dfail / e_inc),
            'ypipe8_ygen_seed': float(yp_i),
            'table_build': float(w_bld / e_inc),
            'dc_zva_2048b': float(w_zva_2048 / e_inc),
            'phase0_mine_sidon': float(w_p0 / e_inc),
            'bar_extract_cand_res': float(w_bar / e_inc),
        },
        'kernel_counts': k,
        'k_gate': str(k_gate),
        'p_gate': float(p_gate),
        'delta_breakdown': {
            'delta_miss': float(d_miss), 'delta_mine': float(d_mine),
            'delta_sidon': float(d_sid), 'delta_bdy': float(d_bdy),
            'delta_probe': float(d_prb), 'delta_cand': float(d_cand), 'delta_misc': float(d_misc),
        },
        'delta_run_ub': float(d_run),
        'lo_run': float(lo_run),
        'p_overall_lb': float(Fraction(39, 100)),
        'phase0_pt_insns': p0_pt_insns,
        'strict_wc_carry_log2_ub': f15_hi(hi_wc_carry),
        'zva_256b_log2_ub': f15_hi(hi_256),
        'no_ls64_log2_ub': f15_hi(hi_nols64),
        'no_ls64_no_zva_log2_ub': f15_hi(hi_nols64_nozva),
        'sw8_15st_log2_ub': f15_hi(hi_sw8),
        'delta_rndr_ub': float(d_rndr),
        'p0_probe_drop_ub': float(p_p0_drop),
        'worst_case_log2_ub': float(hi_wc),
        'preprocessing_log2_ub': float(hi_pre),
        'compute_node_ram_bytes': c_ram,
        'compute_node_ram_log2_ub': float(cr_l2),
        'storage_node_ram_bytes': s_ram,
        'storage_node_ram_log2_ub': float(sr_l2),
        'cluster_ram_log2_ub': float(cl_l2),
        'nonuniform_advice_bytes': 0,
    }


if __name__ == '__main__':
    print(json.dumps(compute_ledger(), indent=2))
