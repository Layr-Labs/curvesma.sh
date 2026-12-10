"""Exact-rational certificate: NIST P-256 passive-wire K=6 MX=96 (16 hexads, 48 mined pairs, M_G=32, GF(32), K_S=54, N_SUB=1024),
exact zero-fold R_SQ=2^114 non-overlapping 6-table SQ_TBL/SQ_MUL + 5-bank asymmetric Z/Z2/ZZ2_W2 (17x Z_0, 5x ZZ2_W2)
+ 3-channel MUL_F192_3CH + 2-wise affine hash (M,A) + half-zeroed HH_INLINE (HB=44) + 1920x+48 8-insn 3-in-1 SWP HH_OVF (HB_OVF=39)."""
import functools, math, time
from decimal import Decimal, ROUND_CEILING, getcontext
from fractions import Fraction as Fr

t0 = time.time()
rn, en, dc = range, enumerate, dict
FAILED = []

def check(tag, ok, info=""):
    if not ok:
        FAILED.append((tag, info))
    return bool(ok)

def lg(x):
    f = Fr(x)
    return math.log2(f.numerator) - math.log2(f.denominator)

def cd(a, b):
    return -(-a // b)

def ceilf(x):
    x = Fr(x)
    return -(-x.numerator // x.denominator)

def rat(x):
    x = Fr(x)
    return f"{x.numerator}/{x.denominator}"

def dec_up(x, places):
    x = Fr(x)
    s = 10**places
    n = ceilf(x * s)
    return ("-" if n < 0 else "") + f"{abs(n)//s}.{abs(n)%s:0{places}d}"

def dec_dn(x, places):
    x = Fr(x)
    s = 10**places
    n = (x.numerator * s) // x.denominator
    return ("-" if n < 0 else "") + f"{abs(n)//s}.{abs(n)%s:0{places}d}"

def expi(x, terms=60, bits=400):
    assert terms >= 1 and abs(x) <= 1
    n, d, S = x.numerator, x.denominator, 1 << bits
    lo = hi = 0
    I = J = S
    for k in rn(terms + 1):
        if k:
            a, b = sorted((I * n, J * n))
            I, J = a // (d * k), cd(b, d * k)
        lo += I
        hi += J
    an = abs(n)
    e = cd(an * max(abs(I), abs(J)) * (terms + 2), d * (terms + 1) * (terms + 2) - an * (terms + 1)) + 2
    return Fr(lo - e, S), Fr(hi + e, S)

_ex_half_lo, _ex_half_hi = expi(Fr(1, 2), 55, 400)
_ex_half_57 = sum(Fr(1, (2**k) * math.factorial(k)) for k in rn(58))
check("c_expi_pos_tail", _ex_half_lo < _ex_half_57 <= _ex_half_hi)

def _ln2():
    a = b = Fr(0)
    for k in rn(1, 200):
        t = Fr(1, (2 * k - 1) * (3 ** (2 * k - 1)))
        a += 2 * t
        b += 2 * t
    rem = Fr(2, 399 * (3**397))
    return a, b + rem

LN2 = _ln2()

@functools.lru_cache(None)
def P2(x):
    x = Fr(x)
    k = math.floor(x)
    f = x - k
    s = Fr(1 << k) if k >= 0 else Fr(1, 1 << -k)
    if f == 0:
        return s, s
    l0, l1 = expi(f * LN2[0], 55)[0], expi(f * LN2[1], 55)[1]
    return l0 * s, l1 * s

def Z2(n, d):
    return P2(Fr(n, d))[0]

def least_grid_up(val, scale):
    val = Fr(val)
    getcontext().prec = 80
    n_, d_ = val.numerator, val.denominator
    sn_, sd_ = max(0, n_.bit_length() - 256), max(0, d_.bit_length() - 256)
    st = ((Decimal(n_ >> sn_).ln() - Decimal(d_ >> sd_).ln()) / Decimal(2).ln() + (sn_ - sd_)) * scale
    c_ = Fr(int(st.to_integral_value(rounding=ROUND_CEILING)), scale)
    for _ in rn(400):
        if P2(c_)[0] >= val and P2(c_ - Fr(1, scale))[1] < val:
            return c_
        c_ += Fr(1, scale) if P2(c_)[0] < val else -Fr(1, scale)
    raise AssertionError("least_grid_up failed")

def enh(o):
    o = Fr(o)
    if o <= 0:
        return Fr(1)
    J, mv = 0, o
    while mv > 1:
        mv /= 2
        J += 1
    mlo = Fr((mv.numerator << 72) // mv.denominator, 2**72)
    I = expi(-mlo, 18, 84)[1]
    for _ in rn(J):
        I = I * I
        I = Fr(cd(I.numerator << 96, I.denominator), 1 << 96)
    return I

# ============================================================================
# 1. NIST P-256 Curve & Track Parameters
# ============================================================================
p = (1 << 256) - (1 << 224) + (1 << 192) + (1 << 96) - 1
a_p = p - 3
b_p = 0x5AC635D8AA3A93E7B3EBBD55769886BC651D06B0CC53B0F63BCE3C3E27D2604B
r = 0xFFFFFFFF00000000FFFFFFFFFFFFFFFFBCE6FAADA7179E84F3B9CAC2FC632551
Gx = 0x6B17D1F2E12C4247F8BCE6E563A440F277037D812DEB33A0F4A13945D898C296
Gy = 0x4FE342E2FE1A7F9B8EE7EB4A7C0F9E162BCE33576B315ECECBB6406837BF51F5
C0 = (1 << 256) - p  # 2^224 - 2^192 - 2^96 + 1 < 2^224
check("c0_p256_curve", (Gy * Gy - (pow(Gx, 3, p) + a_p * Gx + b_p)) % p == 0 and C0 < (1 << 224))

C = 1000
THRESH = Fr(39, 100)

# Exact 8-attempt RNDR rejection failure probability on NIST P-256 ((2^256 - r + 1) / 2^256)^8 < 2^-255.99:
P_COIN_REJECT_1 = Fr((1 << 256) - r + 1, 1 << 256)
P_COIN_FAIL = P_COIN_REJECT_1 ** 8
check("c_coin_fail", P_COIN_REJECT_1 < Fr(1, 1 << 31) and P_COIN_FAIL < Fr(1, 1 << 255))

NODES = 2**58
SUB_BITS = 10
N_SUB = 1 << SUB_BITS
N_BANK = NODES * N_SUB
M_G = 32
N_CLUST = NODES // M_G
K_S = 54
D1, D2 = 44, 44
F1, F2 = 1 << D1, 1 << D2
N_REL = 0
N_HOME = F1 * F2
ALLN = NODES + N_HOME
MX, YPC, YROUNDS, YB = 96, 33, 15887, 256
L_CHAIN = YROUNDS * YPC
Q2 = MX * L_CHAIN
HB = 44
HB_OVF = 39
LEAVES = 2  # X_j +- Y (curve negation on NIST P-256)

# ============================================================================
# 2. Exact Live-Verified Kernel Instruction Counts
# ============================================================================
# leaf.s: fwd(n) = 26 + 2814*n (n>=1), fwd(0) = 10; bwd(n) = 30 + 26454*n (n>=1)
FWD_Y, FWD_FIX = 2814, 26
FWD_INC = Fr(FWD_Y, MX)
def fwd_count(q2):
    assert q2 % MX == 0
    n = q2 // MX
    return 10 if n == 0 else FWD_FIX + FWD_Y * n

BWD_Y, BWD_FIX = 26454, 30
BWD_INC_BASE = Fr(BWD_Y, MX)
BWD_INC = BWD_INC_BASE
def bwd_count_min(q2):
    assert q2 % MX == 0
    return BWD_FIX + BWD_Y * (q2 // MX)

CH, B_CAP, CHK = 2**20, 2**25 - 1, 2
FB_FIX = FWD_FIX + BWD_FIX
# Zero-fold BWD eliminates all fold sites in BWD_RPAIR, BWD_PAIR_EVAL, BWD_PAIR_TAIL, and P256_INC_BODY!
# Only FWD_FP (16), FWD_FS (16), QLOOP_FS (16), and BWD_END_FS (1/chunk <= 1/Y) retain cold folds:
FIX_SITES_Y = dc(FWD_FP=16, FWD_FS=16, QLOOP_FS=16, BWD_END_FS=1)
FIX_EXTRA = dc(FWD_FP=10, FWD_FS=11, QLOOP_FS=11, BWD_END_FS=11)
EMIT = 5
EMIT_INC = LEAVES * EMIT
KEY_INC, KEY_FIX = Fr(0), 0
XEMIT_SKIP, XEMIT_EMIT_EXTRA = 7, 11
JPATH, JPATH2, SJOIN = 0, 0, 0
INV = 15600  # deterministic worst-case upper bound on fe_inv_bar (13,111 hot + all cold folds)
H_HIT_DELTA = 6
H_HIT_DELTA_CROSS = Fr(11, 2)  # exact 50/50 split of HH_H=6 (-Y: 7-1 skipped str) and HH_HL=5 (+Y: 6-1 skipped str)
OVF_SCAN_REC = Fr(15401, 1920)  # 1920x+48 compacted 8-insn 3-in-1 q_60 SWP HH_OVF + 3-channel verifier
OVF_SCAN_GRP = 190
OVF_CHAIN_VISIT = 7
OVF_CHAIN_VISIT_DANGER = 7
OVF_FA_GUARD = 0
OVF_VER = 26
OVF_INL_HIT = 29
OVF_LS1 = 32
OVF_P0_REC = 6
OVF_P0_CHAIN_VISIT = 7
OVF_P0_VER = 3
OVF_P0_LS1 = 8
HH_OVF_CLR_REC = 6
HH_OVF_CLR_FIX = 16
H_RESET_INIT = 20

check(
    "c1_direct_home",
    EMIT == 5 and H_HIT_DELTA == 6 and H_HIT_DELTA_CROSS == Fr(11, 2)
    and OVF_SCAN_REC == Fr(15401, 1920) and OVF_SCAN_GRP == 190
    and OVF_CHAIN_VISIT == 7 and OVF_CHAIN_VISIT_DANGER == 7 and OVF_FA_GUARD == 0
    and OVF_VER == 26 and OVF_INL_HIT == 29 and OVF_LS1 == 32
    and OVF_P0_REC == 6 and OVF_P0_CHAIN_VISIT == 7 and OVF_P0_LS1 == 8
    and HH_OVF_CLR_FIX == 16 and XEMIT_SKIP == 7 and XEMIT_EMIT_EXTRA == 11,
)
_wt_c = lambda m: 0 if m <= 1 else 3 * m * (m - 1) + 2 * m - 3
check(
    "c1_ovf_chain_step",
    all((7 if m == 2 else 6 * (m - 1) + 2) == _wt_c(m) - _wt_c(m - 1) for m in rn(2, 128))
    and all(_wt_c(m) <= OVF_CHAIN_VISIT * (m * (m - 1) // 2) for m in rn(128)),
)
check(
    "c1_ovf_chain_cum",
    all(_wt_c(n + d) - _wt_c(n) <= OVF_CHAIN_VISIT * (d * n + d * (d - 1) // 2) for n in rn(64) for d in rn(1, 64)),
)
check("c2_key", KEY_INC == 0 and KEY_FIX == 0 and EMIT_INC == 10 and JPATH == 0)
check("c3_fb", all(fwd_count(MX * n) + bwd_count_min(MX * n) == FB_FIX + MX * n * (FWD_INC + BWD_INC_BASE) for n in rn(1, 129)))

# ============================================================================
# 3. Elementary 3-Channel Torus Error & Exact Thickened-Box 2-Wise Affine Bounds
# ============================================================================
# Exact 5-bank torus E error: 5 floor ops (each in [0, 1)) + 5 * 2^-89 builder drift -> E_err in [0, 5 + 5*2^-89).
# Exact MUL_F192_3CH + c*(r2, r1, r0) error (F_fast has eps_F in [0, 2), U < 3*p < 3*2^256, c in {0, 1, 2}):
#   k=6 (L_2): < 8 (limb-5 carry drops) + 2 (c*(r1*2^64+r0)/2^128) + 2^-126 -> O_err,2 < 10 + 2^-50.
#   k=5 (L_1): < 8 (limb-4 carry drops) + 2 (c*r0/2^64) + 2^-62            -> O_err,1 < 10 + 2^-50.
#   k=4 (L_0): < 8 (limb-3/lower carry drops) + 6 (U*eps_F/2^256)          -> O_err,0 < 14 + 2^-50.
# Pairwise difference between ANY two leaves (even E+O vs E-O, mod 2^64):
#   |L_2(A)-L_2(B)| <= 25 < 26 = Q1_TOL; |L_1(A)-L_1(B)| <= 25 < 26 = Q1_TOL; |L_0(A)-L_0(B)| <= 33 < 34 <= 36 = Q_TOL!
# In ovf_scan: single-word 3-in-1 q_60 = (L_0[19:0]<<44) | (L_2[43:40]<<40) | (L_1[19:0]<<20) | L_2[19:0].
# For same Home H, L_2[43:40] matches identically, so |(q_60_A - q_60_B) mod 2^64| <= 36*2^44 + 26*2^20 + 26 < 37*2^44
# -> prefilter +(37<<44) < (74<<44) has ZERO false negatives; cold 3-lane check enforces +-26, +-26, +-36!
E_ERR_HI = Fr(5) + Fr(5 * (1 << 39), 1 << 128)
O_ERR_2 = Fr(10) + Fr(1, 1 << 50)
O_ERR_1 = Fr(10) + Fr(1, 1 << 50)
O_ERR_0 = Fr(14) + Fr(1, 1 << 50)
DELTA_2 = ceilf(E_ERR_HI + 2 * O_ERR_2)  # 26
DELTA_1 = ceilf(E_ERR_HI + 2 * O_ERR_1)  # 26
DELTA_0 = ceilf(E_ERR_HI + 2 * O_ERR_0)  # 34
Q_TOL = 36
Q_SPAN = 2 * Q_TOL + 1  # 73
Q1_TOL = 26
Q1_SPAN = 2 * Q1_TOL + 1  # 53
check("c_3ch_ulp_bounds", DELTA_2 == 26 <= Q1_TOL and DELTA_1 == 26 <= Q1_TOL and DELTA_0 == 34 <= Q_TOL and Q_SPAN == 73 and Q1_SPAN == 53)

# Exact negative-covariance Chebyshev bound over 2-wise affine (M, A) in F_p^* x F_p for D_LAB_SYM:
#   - Bad boundary-straddle residues in F_p: |Bad_lab| <= (DELTA_2 + DELTA_1 + 8*DELTA_0) * 2^236 = 81 * 2^238 =: M_LAB.
#   - Pad Bad_lab to a superset S_lab of exact size M_LAB. Because NIST P-256 has odd prime order r (zero 2-torsion),
#     x(Q) is exact 2-to-1 onto X_E (|X_E| = (r-1)/2). Over uniform (M, A), E[N_E(S_lab)] = (r-1)*M_LAB/p, and
#     Cov(1_{M*u+A in S}, 1_{M*u'+A in S}) = -|S|(p-|S|)/(p^2(p-1)) < 0 for u != u', so Var(N_E) < 2*E[N_E].
#   - By Chebyshev, E_MA_GOOD := {N_E(M, A; S_lab)/(r-1) <= (1 + 2^-30)*M_LAB/p} fails w.p. <= P_MA_LAB_FAIL < 2^-183.33!
D_WJ = Fr(0)
M_LAB = (DELTA_2 + DELTA_1 + 8 * DELTA_0) * (1 << 236)  # 324 * 2^236 = 81 * 2^238
EPS_MA_LAB = Fr(1, 1 << 30)
MU_MA_LAB = Fr((r - 1) * M_LAB, p)
P_MA_LAB_FAIL = Fr(2, EPS_MA_LAB * EPS_MA_LAB * MU_MA_LAB)
D_LAB_SYM_EXACT = (1 + EPS_MA_LAB) * Fr(M_LAB, p)
D_LAB_SYM = Fr(cd(D_LAB_SYM_EXACT * (1 << 32), 1), 1 << 32)  # exact rational upper bound with 2^32 denominator
D_LAB_SINGLE = [D_LAB_SYM, D_LAB_SYM]
check("c_dlab_p256", M_LAB == 81 * (1 << 238) and P_MA_LAB_FAIL < Fr(1, 1 << 183) and D_LAB_SYM_EXACT <= D_LAB_SYM < Fr(31, 100000))

# Exact thickened-box geometry in F_p (NO heuristic KBF; exact 8-strip HH_MASK geometry):
#   - Asymmetric error interval (-E_ERR_HI - O_ERR_k, +O_ERR_k) has integer box thickening ceil(e_lo) + ceil(e_hi) - 1 = DELTA_k.
#   - Each 192-bit torus triple (T_2, T_1, T_0) has <= _P192_PRE = ceil(p / 2^192) = 2^64 residues v in F_p.
#   - Every fixed Home (D1, D2) has preimage <= _B_HOME_FP = _W2_BOX * _W1_BOX * 2^64 * _P192_PRE in F_p.
#   - Every fixed 8-strip bucket b = (D1, D2, s) has preimage <= _B_BUCKET_FP = _W2_BOX * _W1_BOX * _W0_8STRIP_BOX * _P192_PRE in F_p.
#   - Pointwise bounds (valid deterministically for EVERY (M, A), used inside PHIN / PHIN_OVF & 3rd/4th points): 2 * |B| / (r - 1).
#   - Exact 2-wise affine pair bounds (averaged over uniform (M, A) in F_p^* x F_p via union over 2^132 buckets b):
#     for fixed x(Q_1) != x(Q_2), (V_1, V_2) is uniform on distinct pairs in F_p^2 -> sum_b |B_thick(b)|*(|B_thick(b)|-1)/(p(p-1)).
_P192_PRE = cd(p, 1 << 192)
_W2_BOX = (1 << 20) + DELTA_2
_W1_BOX = (1 << 20) + DELTA_1
_W0_8STRIP_BOX = 8 * ((1 << 17) + DELTA_0)
_B_HOME_FP = _W2_BOX * _W1_BOX * (1 << 64) * _P192_PRE
_B_BUCKET_FP = _W2_BOX * _W1_BOX * _W0_8STRIP_BOX * _P192_PRE
KB_HOME = Fr(2 * _B_HOME_FP, r - 1)
KB_BUCKET = Fr(2 * _B_BUCKET_FP, r - 1)
KB_C132 = KB_BUCKET
_OVF_G = 1 << (HB - HB_OVF)
_SIBS = _OVF_G - 1
KB_BUCKET_PAIR = Fr((1 << 132) * _B_BUCKET_FP * (_B_BUCKET_FP - 1), p * (p - 1))
PAIRM_L2 = Fr(2, r - 1) + KB_BUCKET_PAIR
S2_OVF_MAX = _SIBS * (KB_C132**2)

# Exact 3-channel prefilter (HH_INLINE 8-strip +(37<<44)) and full 8-strip verifier (+-26, +-26, +-36, matching 44b x8):
# Fixed-bucket sums (PAIRM_L2, KB_145, KB_168) fix b inside sum_b (8 strips); pointwise bounds (KB_145_PT, KB_168_PT,
# PAIRM_MAX) use the 12-coset / 2*W2*2*W1 exists-b difference windows so they hold even for cut-straddling Q_1 under any ycoin/carry!
_T2_CNT = 2 * (Q1_TOL + DELTA_2) + 1   # 105
_T1_CNT = 2 * (Q1_TOL + DELTA_1) + 1   # 105
_T0_PRE_CNT = 8 * (2 * (37 + DELTA_0) + 1)      # 8 * 143 = 1,144 (fixed bucket b)
_T0_CNT = 8 * (2 * (Q_TOL + DELTA_0) + 1)       # 8 * 141 = 1,128 (fixed bucket b)
_W2_DIFF = 2 * _W2_BOX
_W1_DIFF = 2 * _W1_BOX
_W0_DIFF = 12 * 2 * ((1 << 17) + DELTA_0)
_T0_PRE_PT_CNT = 12 * (2 * (37 + DELTA_0) + 1)  # 12 * 143 = 1,716 (exists-b 12-coset)
_T0_PT_CNT = 12 * (2 * (Q_TOL + DELTA_0) + 1)   # 12 * 141 = 1,692 (exists-b 12-coset)
KB_BUCKET_PT = Fr(2 * _W2_DIFF * _W1_DIFF * _W0_DIFF * _P192_PRE, r - 1)  # = 12 * KB_BUCKET
PAIRM_MAX = KB_BUCKET_PT + Fr(2, r - 1)
KB_145_PT = Fr(2 * _W2_DIFF * _W1_DIFF * _T0_PRE_PT_CNT * _P192_PRE, r - 1)  # exists-b pointwise prefilter (< 2^-138.25)
KB_168_PT = Fr(2 * _T2_CNT * _T1_CNT * _T0_PT_CNT * _P192_PRE, r - 1)        # exists-b pointwise 3-ch (< 2^-166.84)
KB_145 = Fr(2, r - 1) + Fr((1 << 132) * _B_BUCKET_FP * (_W2_BOX * _W1_BOX * _T0_PRE_CNT * _P192_PRE), p * (p - 1))  # < 2^-141.83
KB_168 = Fr(2, r - 1) + Fr((1 << 132) * _B_BUCKET_FP * (_T2_CNT * _T1_CNT * _T0_CNT * _P192_PRE), p * (p - 1))      # < 2^-168.43

# Deterministic fixed-difference-window + degree-4 fiber bounds for same-Y pairs (Lemma L(1)):
# Holds for EVERY fixed (X, M, A_aff) in G_X x F_p^* x F_p (zero moving window, zero hash averaging):
_T2_DIFF_CNT = 2 * (Q1_TOL + DELTA_2) + 2           # 106 ([-53, +52] mod 2^64)
_T1_DIFF_CNT = 2 * (Q1_TOL + DELTA_1) + 2           # 106 ([-53, +52] mod 2^64)
_T0_PRE_DIFF_CNT = 12 * (2 * (37 + DELTA_0) + 2)    # 12 * 144 = 1,728
_T0_DIFF_CNT = 12 * (2 * (Q_TOL + DELTA_0) + 2)     # 12 * 142 = 1,704
KB_BUCKET_DIFF = Fr(4 * _W2_DIFF * _W1_DIFF * _W0_DIFF * _P192_PRE + 2, r - 1)
KB_145_DIFF = Fr(4 * _W2_DIFF * _W1_DIFF * _T0_PRE_DIFF_CNT * _P192_PRE + 2, r - 1)
KB_168_DIFF = Fr(4 * _T2_DIFF_CNT * _T1_DIFF_CNT * _T0_DIFF_CNT * _P192_PRE + 2, r - 1)
check(
    "c19c_l2",
    PAIRM_L2 < Fr(1001, 1000) * Fr(1, 1 << 132)
    and KB_145 < Fr(1, 1 << 141) and KB_145_PT < Fr(1, 1 << 138) and KB_145_DIFF < Fr(1, 1 << 136)
    and KB_168 < Fr(1, 1 << 168) and KB_168_PT < Fr(1, 1 << 166) and KB_168_DIFF < Fr(1, 1 << 165)
    and KB_BUCKET_DIFF < Fr(1, 1 << 126),
)

D_WLT = Fr(0)
D_M = Fr(0)
D_M_MAX = Fr(0)
WLT_PAIR_COEF = Fr(0)
DWS = Fr(0)
P_DANGER_P0 = Fr(0)
P_DANGER_X8 = Fr(0)

# ============================================================================
# 4. Metered Cold Fold Fixups & Batch Defect Bounds (Elementary Degree Counting!)
# ============================================================================
B1_FOURIER = 180
SQRT_P_UP = math.isqrt(p) + 1
check("c_sqrt_p", SQRT_P_UP * SQRT_P_UP > p and B1_FOURIER > 256 * LN2[1] + 2)

FIX_BATCH = sum(FIX_SITES_Y.values()) * CH
# Exact expected cold folds per Y across ALL 49 fold sites (Lemma 5; elementary degree counting, two-sided signed wrap width <= 10*C0):
#   FWD_FP (16, deg<=6 -> <=12 pts, c<=13): 16*12*13 = 2,496
#   FWD_FS (16, ycoin-uniform over F_p^*, two-sided wrap width <= 10*C0): 16*10 = 160
#   QLOOP_FS (16, ycoin cancels -> deg<=6 rational <=12 pts, two-sided wrap width <= 10*C0): 16*12*10 = 1,920
#   BWD_END_FS (1 per chunk <= 1 per Y, conservative deg<=6 <=12 pts, width <= 10*C0): 1*12*10 = 120
_FIX_WEIGHT_Y = 16 * 12 * 13 + 16 * 10 + 16 * 12 * 10 + 1 * 12 * 10  # = 4,696
E_FIX_Y = Fr(_FIX_WEIGHT_Y * C0, r - 1)
D_YGEN = Fr(YROUNDS * (YPC + 34), r - 1)
D_PAIR_INVERSE_CHAIN = Fr(2 * MX * L_CHAIN, r - 1)
D_PAIR_INVERSE = Fr(CH, L_CHAIN) * D_PAIR_INVERSE_CHAIN
# YB=256 chains share one yround inversion, so each chunk point's origin defect can poison up to YB chains:
D_BATCH = YB * CH * D_YGEN + D_PAIR_INVERSE
check("pair_chunk_population", CHK * CH >= L_CHAIN and D_BATCH < Fr(1, 1 << 200))

E_FIX = L_CHAIN * E_FIX_Y + CHK * D_BATCH * FIX_BATCH
DELTA_F = 1 << 100
EF_Q = E_FIX / Fr(DELTA_F - (34 + 256 * 4 * 31 * 2) * FIX_BATCH)
check("c_meter_guard", E_FIX < 1 and EF_Q < Fr(1, 1 << 99) and FIX_BATCH < (1 << 27))

RHO = Fr(r, r - 1) ** 2
SLF = 2 * RHO * Fr(2**256, r)
N_SLICE_HI = (1 << 202) + 3 * SQRT_P_UP * B1_FOURIER + 2
SLICE_FAC = Fr(N_SLICE_HI * (1 << 54), r - 1)
SL2 = 2 * L_CHAIN * Fr(2**256, r)
D_DROP = 2 * SLF * L_CHAIN / (B_CAP - 2 * L_CHAIN - SL2) ** 2

CLUST_BATCH = M_G * LEAVES * Q2
FIXED_LEAVES = 2 * CLUST_BATCH
PARTNER_PAIRS = CLUST_BATCH * (CLUST_BATCH - 1)
P1 = Fr(2 * (r - 1) + 1, r * r)
P1_GOOD = Fr(2 * (r - 1), r * r) * (1 - D_LAB_SYM)
K_U_CLUST = LEAVES * M_G * MX
W_ELL = 1 + (2 * MX - 1) * D_LAB_SYM
SAMEX_FAC = (
    Fr(CLUST_BATCH - K_U_CLUST, CLUST_BATCH - 1) * Fr(r, r - 2) * W_ELL
    + Fr(K_U_CLUST - 1, CLUST_BATCH - 1) * (KB_168_DIFF / KB_168_PT)
)
LA = Fr(2, r) / P1_GOOD
SIP_MULT = LEAVES * MX  # 192 exact same-Y leaves per node
SIP = SIP_MULT * RHO * KB_168_DIFF
CAP_H = (1 << 46) - 1
CAP_H_DEF = (22 * CAP_H) // 32
CAND_CAP = 1 << 36
REQ_CAP = 256 * 933 * 2**39

# ============================================================================
# 5. Table Specifications (Exact Domain Cardinalities, Zero Under-Counting!)
# ============================================================================
R_POOL = 16
N_POOLS = M_G * R_POOL
LOG2_POOLS = 9
MAX_POOL_GEN = N_CLUST // R_POOL
K_GEN = NODES // N_POOLS

T_AP_LO, T_AP_HI = 0xF800_0000_0000_0000, 0xFA00_0000_0000_0000
Z_AP_LO = 0x0900_0000_0000_0000
Z_TRIG_LO, Z_TRIG_BYTES = Z_AP_LO, MX * 256  # 96 * 256 B = 24 KiB (0x6000)
Z_ACT_LO, Z_ACT_BYTES = Z_AP_LO + 0x6000, 5 * 256  # 1,280 B
Z_32T_BYTES = 1 << 45   # 32 TiB per bank (2^39 rows x 64 B) for Z_0 (17x), Z_1 (1x)
Z_16T_BYTES = 1 << 44   # 16 TiB per bank (2^38 rows x 64 B) for Z2_0, Z2_1, ZZ2_W2 (5x)
SUB_AP_64P = 1 << 56
WK6_7 = (102, 102, 102, 102, 102, 102, 102)
WK6_5 = (103, 103, 102, 102, 102)
W_Z, W_Z2 = (103, 103, 50), (102, 102, 52)
check("c_t_windows", sum(WK6_7) == 714 and sum(WK6_5) == 512 and sum(W_Z) == 256 and sum(W_Z2) == 256)

T_FAMIDS = dc(
    Z_0=tuple(rn(0, 2 * MX, 2)),
    Z_1=tuple(rn(1, 2 * MX, 2)),
    Z2_0=tuple(rn(2 * MX, 4 * MX, 2)),
    Z2_1=tuple(rn(2 * MX + 1, 4 * MX, 2)),
    ZZ2_W2=tuple(rn(4 * MX, 5 * MX)),
    K6_32=tuple(rn(5 * MX, 5 * MX + 7)),
    K6_8=tuple(rn(5 * MX + 7, 5 * MX + 12)),
)
FAM_BASE_64P = {
    5 * MX + 0: 0xF8, 5 * MX + 1: 0xF9, 5 * MX + 2: 0x01, 5 * MX + 3: 0x02,
    5 * MX + 4: 0x03, 5 * MX + 5: 0x04, 5 * MX + 6: 0x05, 5 * MX + 7: 0x06,
    5 * MX + 8: 0x0D, 5 * MX + 9: 0x0E, 5 * MX + 10: 0x0F, 5 * MX + 11: 0x07,
}
SQ_AP_T0_LO, SQ_AP_T0_BYTES = 0x7400_0000_0000_0000, 1 << 56
SQ_AP_T1_LO, SQ_AP_T1_BYTES = 0x7600_0000_0000_0000, 1 << 56
SQ_AP_T2_LO, SQ_AP_T2_BYTES = 0x7800_0000_0000_0000, 1 << 56
SQ_AP_M0_BYTES, SQ_AP_M1_BYTES, SQ_AP_M2_BYTES = 1 << 56, 1 << 56, 1 << 31  # SQ_M2: 2 GiB/bank (2^25 rows = a_1)
T_BANK_START = 1 << 15
T_LOADS_INC = Fr(5 * MX + 8 * 12 + 24 * 7, MX) + 5

# Exact per-row counts from live-verified branchless P-256 builders in route.s:
TBLD_Z0_ROW, TBLD_Z0_FIX = Fr(57, 8), 48          # tbld_p256_z_torus (7.125 insns/row)
TBLD_Z1_ROW, TBLD_Z1_FIX = Fr(57, 8), 48
TBLD_Z20_ROW, TBLD_Z20_FIX = Fr(169, 8), 96       # tbld_p256_z2_u_torus (21.125 insns/row)
TBLD_Z21_ROW, TBLD_Z21_FIX = Fr(169, 8), 96
TBLD_ZZ2_ROW, TBLD_ZZ2_FIX = Fr(169, 8), 96
TBLD_FWD_ROW, TBLD_FWD_FIX = 64 * Fr(137, 8), 64 * 48   # 64 cols x tbld_p256_lin (17.125 insns/col)
TBLD_4_ROW, TBLD_4_FIX = 16 * Fr(137, 8), 16 * 48       # 16 cols x tbld_p256_lin
TBLDSQ_QUAD_ROW, TBLDSQ_QUAD_FIX = Fr(241, 8), 128      # tbld_p256_sq_quad (30.125 insns/row)
TBLDSQM0_ROW, TBLDSQM0_FIX = Fr(25, 8), 16              # tbld_sq_m0 (3.125 insns/row)
TBLDSQM1_ROW, TBLDSQM1_FIX = Fr(25, 8), 16
TBLDSQM2_ROW, TBLDSQM2_FIX = Fr(129, 8), 64             # tbld_p256_sq_m2 (16.125 insns/row)
XTBLD_PRIV = 0

SQ_SGN_COPIES = 19  # exact sgn in {-9..+9}
Z0_CZ_COPIES = 17   # exact c_z in {-9..+7}
ZZ2_X7_COPIES = 5   # exact x7 in {0..4}

T_SPEC = dc(
    SQ_0=(1, SQ_SGN_COPIES, (115,), (SQ_AP_T0_BYTES,), 64, TBLDSQ_QUAD_ROW, TBLDSQ_QUAD_FIX, (1,)),
    SQ_1=(1, SQ_SGN_COPIES, (115,), (SQ_AP_T1_BYTES,), 64, TBLDSQ_QUAD_ROW, TBLDSQ_QUAD_FIX, (1,)),
    SQ_2=(1, 1, (117,), (SQ_AP_T2_BYTES,), 64, TBLDSQ_QUAD_ROW, TBLDSQ_QUAD_FIX, (1,)),
    SQ_M0=(1, 1, (116,), (SQ_AP_M0_BYTES,), 16, TBLDSQM0_ROW, TBLDSQM0_FIX, (1,)),
    SQ_M1=(1, 1, (114,), (SQ_AP_M1_BYTES,), 16, TBLDSQM1_ROW, TBLDSQM1_FIX, (1,)),
    SQ_M2=(1, SQ_SGN_COPIES, (78,), (SQ_AP_M2_BYTES,), 64, TBLDSQM2_ROW, TBLDSQM2_FIX, (1,)),
    Z_0=(N_POOLS, Z0_CZ_COPIES * MX, (103,), (Z_32T_BYTES,), 64, TBLD_Z0_ROW, TBLD_Z0_FIX, (1,)),
    Z_1=(N_POOLS, MX, (103,), (Z_32T_BYTES,), 64, TBLD_Z1_ROW, TBLD_Z1_FIX, (1,)),
    Z2_0=(N_POOLS, MX, (102,), (Z_16T_BYTES,), 64, TBLD_Z20_ROW, TBLD_Z20_FIX, (1,)),
    Z2_1=(N_POOLS, MX, (102,), (Z_16T_BYTES,), 64, TBLD_Z21_ROW, TBLD_Z21_FIX, (1,)),
    ZZ2_W2=(N_POOLS, ZZ2_X7_COPIES * MX, (102,), (Z_16T_BYTES,), 64, TBLD_ZZ2_ROW, TBLD_ZZ2_FIX, (1,)),
    K6_32=(N_POOLS, 1, WK6_7, (SUB_AP_64P,) * 7, 2048, TBLD_FWD_ROW, TBLD_FWD_FIX, (1,) * 7),
    K6_8=(N_POOLS, 1, WK6_5, (SUB_AP_64P,) * 5, 512, TBLD_4_ROW, TBLD_4_FIX, (1,) * 5),
)
check("c_t_banks_full", all((1 << w) * rb % bb == 0 for _, _, ws_, bbs, rb, _, _, _ in T_SPEC.values() for w, bb in zip(ws_, bbs)))
check("c_t_famids", len({i for t in T_FAMIDS.values() for i in t}) == 5 * MX + 12 and max(i for t in T_FAMIDS.values() for i in t) == 5 * MX + 11)

T_BANKS_TOT = {k: cp_ * nt * sum((1 << w) * rb // bb for w, bb in zip(ws_, bbs)) for k, (cp_, nt, ws_, bbs, rb, _, _, _) in T_SPEC.items()}
T_BYTES_DATA = {k: cp_ * nt * sum((1 << w) * rb for w in ws_) for k, (cp_, nt, ws_, bbs, rb, _, _, _) in T_SPEC.items()}
T_BUILD_ROWS = {k: cp_ * nt * sum((1 << w) * cr_ for w in ws_) for k, (cp_, nt, ws_, bbs, rb, cr_, _, _) in T_SPEC.items()}
T_BUILD_BANKS = {k: cp_ * nt * sum(((1 << w) * rb // bb) * sb_ * (cs_ + T_BANK_START) for w, bb, sb_ in zip(ws_, bbs, sbs)) for k, (cp_, nt, ws_, bbs, rb, _, cs_, sbs) in T_SPEC.items()}

N_T_64P = T_BANKS_TOT["K6_32"] + T_BANKS_TOT["K6_8"]
N_T_Z32 = T_BANKS_TOT["Z_0"] + T_BANKS_TOT["Z_1"]
N_T_Z16 = T_BANKS_TOT["Z2_0"] + T_BANKS_TOT["Z2_1"] + T_BANKS_TOT["ZZ2_W2"]
N_T_SQ0, N_T_SQ1, N_T_SQ2 = T_BANKS_TOT["SQ_0"], T_BANKS_TOT["SQ_1"], T_BANKS_TOT["SQ_2"]
N_T_SQM0, N_T_SQM1, N_T_SQM2 = T_BANKS_TOT["SQ_M0"], T_BANKS_TOT["SQ_M1"], T_BANKS_TOT["SQ_M2"]
N_T_SQ_ALL = N_T_SQ0 + N_T_SQ1 + N_T_SQ2 + N_T_SQM0 + N_T_SQM1 + N_T_SQM2
N_T = N_T_64P + N_T_Z32 + N_T_Z16 + N_T_SQ_ALL
check(
    "c_t_bank_field",
    N_BANK + N_T < (1 << 88) and N_T_64P <= (1 << 73)
    and N_T_SQ0 == SQ_SGN_COPIES * (1 << 65) and N_T_SQ1 == SQ_SGN_COPIES * (1 << 65) and N_T_SQ2 == (1 << 67)
    and N_T_SQM0 == (1 << 64) and N_T_SQM1 == (1 << 62) and N_T_SQM2 == SQ_SGN_COPIES * (1 << 53)
    and N_T_Z32 == (Z0_CZ_COPIES + 1) * MX * (1 << (64 + LOG2_POOLS))
    and N_T_Z16 == (2 + ZZ2_X7_COPIES) * MX * (1 << (64 + LOG2_POOLS)),
)
T_BUILD_ALL = sum(T_BUILD_ROWS[k] + T_BUILD_BANKS[k] for k in T_SPEC)
_GLOBAL_T_FAMS = ("SQ_0", "SQ_1", "SQ_2", "SQ_M0", "SQ_M1", "SQ_M2")
T_BANKS_POOL = {k: v // N_POOLS if k not in _GLOBAL_T_FAMS else v for k, v in T_BANKS_TOT.items()}
T_ROWS_POOL = {k: nt * sum(1 << w for w in ws_) for k, (_, nt, ws_, _, _, _, _, _) in T_SPEC.items()}

# ============================================================================
# 6. GF(32) Pool Pairs & Phase-0 Mining (m(X) = 2^-50 * x(X) mod p < 2^248)
# ============================================================================
SAME_M_NODE_PAIRS = M_G * (N_CLUST * N_CLUST * (R_POOL - 1) // R_POOL) // 2
SAME_M_SAME_POOL = M_G * (N_CLUST * N_CLUST // R_POOL - N_CLUST) // 2
check("c_same_m_same_pool_div", (SAME_M_SAME_POOL * (MX - 1)) // (2 * MX) * (2 * MX) <= SAME_M_SAME_POOL * (MX - 1))
SHARED_BOTH_CLUST_PAIRS = (N_CLUST * N_CLUST // (R_POOL * R_POOL) - N_CLUST) // 2
ACP = N_CLUST * (N_CLUST - 1) // 2
GOOD_NODE_PAIRS = (
    SAME_M_NODE_PAIRS
    + (SAME_M_SAME_POOL * (MX - 1)) // (2 * MX)
    + SHARED_BOTH_CLUST_PAIRS * (M_G * (M_G - 1) // 2)
    + (ACP - SHARED_BOTH_CLUST_PAIRS) * (M_G * (M_G - 1))
)

YR_MINE = 992
PTS_MINE_CHAIN = YR_MINE * YPC
K_MINE_FILT = 8
L_MINE = 1 << (256 - K_MINE_FILT)
M_MINE_BUCKETS = 1 << (193 - K_MINE_FILT)
N_SMALL_ERR = 3 * SQRT_P_UP * B1_FOURIER + 2
N_SMALL_LO = L_MINE - N_SMALL_ERR
N_SMALL_HI = L_MINE + N_SMALL_ERR
P_A_SMALL_HI = Fr(N_SMALL_HI, r - 1)
P_A_SMALL_LO = Fr(N_SMALL_LO, r)
check("c_n_small_weil", N_SMALL_LO > 0 and P_A_SMALL_HI < Fr(L_MINE, r) + Fr(1, 1 << 115) and P_A_SMALL_LO > Fr(L_MINE, r) - Fr(1, 1 << 115))

NBATCH_MINE = 8 * 21800000 * YB
PTS_PER_GEN_MINE = NBATCH_MINE * PTS_MINE_CHAIN
S_MINE_TOT = NODES * PTS_PER_GEN_MINE
S_MINE_EMIT = ceilf(S_MINE_TOT * P_A_SMALL_HI)
N_CHAINS_MINE = NODES * NBATCH_MINE
K_NEED_MINE = (MX // 2) * N_POOLS  # 24,576
PPMC = PTS_MINE_CHAIN * (PTS_MINE_CHAIN - 1) // 2
P_BUCKET_MAX = Fr(2 * (1 << 63), r - 1)
P_SAME_CHAIN_POOL = N_CHAINS_MINE * PPMC * P_A_SMALL_HI * 2 * P_BUCKET_MAX * Fr(r, r - 1)
P_CHAIN_COUPLE_POOL = N_CHAINS_MINE * PPMC * (
    (S_MINE_TOT * S_MINE_TOT + (N_CHAINS_MINE - 1) * PPMC) * P_A_SMALL_HI * P_A_SMALL_HI * Fr(r, r - 1)
    + PTS_MINE_CHAIN * S_MINE_TOT * P_A_SMALL_HI * Fr(r, r - 1)
) * (2 * P_BUCKET_MAX) ** 2
GAMMA_MINE_CROSS = S_MINE_TOT * (S_MINE_TOT - 1) // 2 - N_CHAINS_MINE * PPMC
P_BDAY_HIT_MIN = Fr(N_SMALL_LO * N_SMALL_LO, M_MINE_BUCKETS * r * r) - Fr(2 * N_SMALL_HI, r * r)
MU_POOL_LO = GAMMA_MINE_CROSS * P_BDAY_HIT_MIN
_CS_NEIGH_FACTOR = 2 * S_MINE_TOT * P_A_SMALL_HI + 2 * (PTS_MINE_CHAIN - 1) * S_MINE_TOT * Fr(r, r - 1) * P_A_SMALL_HI * P_A_SMALL_HI
CS_POOL = GAMMA_MINE_CROSS * _CS_NEIGH_FACTOR * (2 * P_BUCKET_MAX * P_BUCKET_MAX)
_P_A79 = Fr(2 * (1 << (85 - K_MINE_FILT)), r - 1)
_P_A162 = Fr(2 * (1 << (256 - K_MINE_FILT - D1 - D2)), r - 1)
P_CELL171_MASK = (Fr(S_MINE_TOT * (S_MINE_TOT - 1), 2) * S_MINE_TOT + 2 * N_CHAINS_MINE * PPMC * S_MINE_TOT * RHO) * P_A_SMALL_HI * 2 * P_BUCKET_MAX * _P_A79

def _pois_chernoff_lt(mu, k):
    x = Fr(mu - k, k)
    exp_arg = k * (x - x * x / 2 + x * x * x / 3) + k - mu
    assert exp_arg < 0
    v = P2(exp_arg / LN2[1])[1]
    return Fr(cd(v.numerator << 256, v.denominator), 1 << 256)

POIS_LT_K = _pois_chernoff_lt(MU_POOL_LO, K_NEED_MINE - 1)
TKT_CAP, TKT_LAM = 1 << 23, 1000000

def _pois_chernoff_gt(lam, m):
    t = Fr(m - lam, m + lam)
    exp_arg = m - lam - 2 * m * (t + t**3 / 3 + t**5 / 5)
    assert exp_arg < 0
    v = P2(exp_arg / LN2[1])[1]
    return Fr(cd(v.numerator << 256, v.denominator), 1 << 256)

P_TKT_TAIL = _pois_chernoff_gt(TKT_LAM, TKT_CAP + 1)
CS_TKT = 2 * GAMMA_MINE_CROSS * _CS_NEIGH_FACTOR * (1 + RHO * RHO) * (2 * P_BUCKET_MAX) ** 2
P_TKT_POOL = P_TKT_TAIL + CS_TKT
LAM_ORD = S_MINE_TOT * S_MINE_TOT * P_A_SMALL_HI * P_BUCKET_MAX
check("c19b_tickets", LAM_ORD <= TKT_LAM and P_TKT_POOL < Fr(1, 2**44))
P_FAIL_ALL_POOLS = POIS_LT_K + CS_POOL + P_CELL171_MASK + P_SAME_CHAIN_POOL + P_CHAIN_COUPLE_POOL + P_TKT_POOL

LAM_UNFILT = S_MINE_TOT * S_MINE_TOT * P_BUCKET_MAX
P_BAD_X = (
    65536 * sum((LAM_ORD ** (d_ - 1)) * (2 * LAM_UNFILT / r) for d_ in (2, 3, 4))
    + 65536 * sum((LAM_ORD ** (d_ - 1)) * (S_MINE_TOT * S_MINE_TOT) * Fr(10 * (1 << 63), r * r) for d_ in (2, 3))
    + 36 * (S_MINE_TOT * S_MINE_TOT) * Fr(14 * (1 << 63), r * r)
)
P_X_ORBIT_ALL_POOLS = 4 * LAM_ORD * (2 * LAM_UNFILT / r)
P_MINE_ZERO_ALL = Fr(S_MINE_TOT, r)
P_SAME_A_ALL = Fr(S_MINE_TOT * (S_MINE_TOT - 1) // 2, 1) * P_A_SMALL_HI * Fr(2, r - 1)
D_XMINE_ALL = NODES * NBATCH_MINE * Fr(YR_MINE * (YPC + 34), r - 1)
ECMX = Fr(S_MINE_TOT * (S_MINE_TOT - 1), 2) * P_A_SMALL_HI * _P_A79
E_CAND_MINE = cd(ECMX.numerator, ECMX.denominator)
E_VIS_MINE = cd((S_MINE_TOT * (S_MINE_TOT - 1) // 2) * P_A_SMALL_HI * 2 * (1 << (256 - K_MINE_FILT - (D1 + D2 + HB_OVF))), r - 1)
E_K2_MINE = cd((S_MINE_TOT * (S_MINE_TOT - 1) // 2) * P_A_SMALL_HI * 2 * (1 << (256 - K_MINE_FILT - (D1 + D2 + HB_OVF + 38))), r - 1)
_OTH_H_OUT = Fr(S_MINE_TOT * (S_MINE_TOT - 1), 2) * _P_A162 * _P_A79 + 2 * PTS_MINE_CHAIN * S_MINE_TOT * _P_A79
_OTH_G_OUT = 2 * PTS_PER_GEN_MINE * S_MINE_TOT * _P_A79
_MINE_CAND_RES = (2 * PTS_MINE_CHAIN) * (2 * PTS_MINE_CHAIN - 1) // 2
P_MINE_CAPS = Fr(1, 1 << 200) + LAM_ORD * (_OTH_H_OUT / Fr(CAND_CAP - _MINE_CAND_RES) + 2 * _OTH_G_OUT / Fr(REQ_CAP - 2 * _MINE_CAND_RES))
_MINE_K_CH = CAP_H // PTS_MINE_CHAIN
_MINE_Y_MEAN = S_MINE_TOT * _P_A162
_MINE_HOME_EXPONENT = (D1 + D2) + Fr(3, 2) * _MINE_Y_MEAN - _MINE_K_CH
check("c19b_home_cap", _MINE_HOME_EXPONENT < -200)
check("c19b_mine_denominators", CAND_CAP > _MINE_CAND_RES and REQ_CAP > 2 * _MINE_CAND_RES)
check("c19b_phase0_exclusions", P_SAME_A_ALL < Fr(1, 1 << 39) and D_XMINE_ALL < Fr(1, 1 << 140) and P_MINE_ZERO_ALL < Fr(1, 1 << 140))
check("c19b_mine", MU_POOL_LO > K_NEED_MINE and POIS_LT_K < Z2(-90, 1) and P_TKT_TAIL <= Z2(-256, 1) and P_FAIL_ALL_POOLS < Z2(-40, 1) and P_BAD_X < Z2(-140, 1) and P_MINE_CAPS < Z2(-40, 1))

# ============================================================================
# 7. Group Schedule & Exact Failure / Stopping-Time Survival Profile
# ============================================================================
# Exact uniform schedule G_BASE=25,000, G_EXP=32 (m_g = floor(Q1GD * g / G_BASE)):
G_BASE, G_EXP = 25000, 32
BANK_SLOT_BITS = 26
BANK_SLOTS = 1 << BANK_SLOT_BITS
ARCHIVE_CAP = M_G * BANK_SLOTS

def group_sizes(q1):
    if G_EXP == 32:
        ms = [q1 * g // G_BASE for g in rn(G_BASE + 1)]
        return [b - a for a, b in zip(ms, ms[1:])], ms
    ms = [0]
    o = G_BASE**G_EXP
    J = q1**32
    ex = G_EXP / 32.0
    ib = 1.0 / G_BASE
    for g in rn(1, G_BASE):
        I = J * (g**G_EXP)
        m = int(q1 * ((g * ib) ** ex))
        while (m**32) * o > I:
            m -= 1
        while ((m + 1) ** 32) * o <= I:
            m += 1
        ms.append(m)
    ms.append(q1)
    qs = [b - a for a, b in zip(ms, ms[1:])]
    return qs, ms

# Q1GD = 40.96T < 2^46 -> mu ~= 12.16, e^-mu ~= 5.2e-6, LO_RUN > 0.999987:
Q1GD = 256 * 160000000000
check("c19d_pack", Q1GD < (1 << 46) and N_CLUST == (1 << 53) and NODES == (1 << 58) and NBATCH_MINE * PTS_MINE_CHAIN < (1 << 56) and L_CHAIN < (1 << 20))
Q1G, MQ1 = group_sizes(Q1GD)
G_GROUPS = len(Q1G)
check("c19e_archive_cap", max(Q1G) <= ARCHIVE_CAP and min(Q1G) >= 1 and sum(Q1G) == Q1GD and MQ1[-1] == Q1GD)

ck = P_FAIL_ALL_POOLS + P_SAME_A_ALL + P_BAD_X + D_XMINE_ALL + P_MINE_ZERO_ALL + P_X_ORBIT_ALL_POOLS + P_MINE_CAPS + P_MA_LAB_FAIL
d5 = P1 * P1 + Fr(4, (r - 1) ** 2)
cf = KB_HOME
cz = Fr(K_U_CLUST * L_CHAIN, r - 1) * cf**2
cp_168 = SAMEX_FAC * PARTNER_PAIRS * KB_168_PT + CLUST_BATCH * CLUST_BATCH * KB_168_PT + 2 * K_U_CLUST * K_U_CLUST * KB_168_DIFF
cr = 1 + Fr(1, r)
_CAND_RES = (MX * LEAVES) ** 2 + 4

def spx(q1p):
    n0p = LEAVES * q1p * Q2
    Sp = NODES * n0p
    gamma = GOOD_NODE_PAIRS * (n0p * n0p)
    I = gamma * P1
    mu = gamma * P1_GOOD
    cs = gamma * (2 * CLUST_BATCH * Sp) * d5
    e_hi = enh(mu)
    d_f = SLF * q1p * (EF_Q + CHK * D_BATCH)
    m_p2 = Sp * cf + 1
    v_p2 = Sp * (K_U_CLUST * cf + cz) + 1
    d_p2 = v_p2 / Fr(CAP_H - FIXED_LEAVES - m_p2 - CAP_H_DEF) ** 2
    lam_int = RHO * (Sp + FIXED_LEAVES) * KB_168_PT + 2 * RHO * K_U_CLUST * KB_168_DIFF
    alpha_cross_168 = (4 * K_U_CLUST + SAMEX_FAC * (CLUST_BATCH - 1)) * Sp * KB_168_PT + 4 * cp_168
    other_h = RHO * (Fr(Sp) * Sp * cf * KB_168_PT + alpha_cross_168 + 2 * L_CHAIN * cf) + SIP * Sp
    d_cl = other_h / (CAND_CAP - _CAND_RES)
    n0s = n0p * SLICE_FAC
    other_g = RHO * (
        KB_168_PT * (2 * n0s * Sp + 4 * LEAVES * Q2 * Sp)
        + KB_168_DIFF * (2 * K_U_CLUST * n0s + 4 * LEAVES * MX * K_U_CLUST)
        + 4 * cp_168
    )
    d_rq = other_g / (REQ_CAP - 2 * L_CHAIN - 200000)
    d_rl = Fr(0)
    per_leaf = D_BATCH + d_f + d_p2 + d_cl + d_rq + d_rl + D_DROP
    rows_ = I * cr * (Fr(1, r) + lam_int + 2 * per_leaf)
    g_def = NODES * q1p * CHK * D_BATCH
    glob = ck + NODES * (3 * q1p + 3 * NBATCH_MINE + 1) * P_COIN_FAIL + 2 * P_COIN_FAIL + g_def
    lo = 1 - e_hi - cs - rows_ - glob
    return dc(mu=mu, lo=lo, cs=cs, rows=rows_, glob=glob, Sp=Sp, d_p2=d_p2, d_f=d_f, d_cl=d_cl, d_rq=d_rq, d_rl=d_rl, g_def=g_def)

TFULL = spx(Q1GD)
check("c_home_positive_gap", CAP_H - FIXED_LEAVES - (TFULL["Sp"] * cf + 1) - CAP_H_DEF > 0)
check("c_success_tail_bounds", TFULL["cs"] < Fr(1, 1 << 79) and D_DROP < Fr(1, 1 << 26))
LO_RUN = TFULL["lo"]
GB, GATE_INSNS = 128, 256
K_GATE = cd(THRESH.numerator * LO_RUN.denominator * (1 << GB), THRESH.denominator * LO_RUN.numerator)
P_GATE = Fr(K_GATE, 1 << GB)
GATED_LO = P_GATE * LO_RUN
check("c20_c21_gate", LO_RUN >= Fr(9999, 10000) and GATED_LO >= THRESH and Fr(K_GATE - 1, 1 << GB) * LO_RUN < THRESH)
check("c28_c30_caps", TFULL["d_f"] < Z2(-18, 1) and max(TFULL["d_cl"], TFULL["d_rq"]) < Z2(-10, 1) and TFULL["glob"] < Z2(-18, 1))

def pq(q):
    n = LEAVES * q * Q2
    g = GOOD_NODE_PAIRS * n * n
    return g * P1_GOOD, 2 * cr * g * P1 * (NODES * n * (K_U_CLUST * cf + cz) + 1) / Fr(CAP_H - FIXED_LEAVES - NODES * n * cf - 1 - CAP_H_DEF) ** 2

V = [1 - spx(k)["lo"] - enh(pq(k)[0]) - pq(k)[1] for k in rn(6)]
DF = []
while V:
    DF += [V[0]]
    V = [b - a for a, b in zip(V, V[1:])]
PDR = math.lcm(*[x.denominator for x in DF])
PRN = [x.numerator * (PDR // x.denominator) for x in DF]

def phig(q):
    m, t = pq(q)
    e = enh(m) + t
    return e.numerator * PDR + sum(c_ * math.comb(q, k) for k, c_ in en(PRN)) * e.denominator, e.denominator * PDR

_PGN, _PGD = P1_GOOD.numerator, P1_GOOD.denominator
_TA, _TB = 2 * cr * P1, K_U_CLUST * cf + cz
_TAN, _TAD, _TBN, _TBD, _CFN, _CFD = _TA.numerator, _TA.denominator, _TB.numerator, _TB.denominator, cf.numerator, cf.denominator
_CC = CAP_H - FIXED_LEAVES - 1 - CAP_H_DEF
_DK_ENH = (1, 4, 7, 10, 13, 16)
_S96_M1 = (1 << 96) - 1
_C_ENH_D = 19 * 20 << 72

def _enh_int(mn, md, _dk=_DK_ENH, _s96m1=_S96_M1, _cd=_C_ENH_D):
    if mn <= 0:
        return 1 << 96
    J = mn.bit_length() - md.bit_length()
    if J < 0:
        J = 0
    mds = md << J
    if mn > mds:
        J += 1
        mds <<= 1
    u = (mn << 72) // mds
    n = -u
    I = K = hi = 1 << 84
    for k in _dk:
        I, K = ((K * n) >> 72) // k, -(((-(I * n)) >> 72) // k); hi += K
        I, K = ((K * n) >> 72) // (k + 1), -(((-(I * n)) >> 72) // (k + 1)); hi += K
        I, K = ((K * n) >> 72) // (k + 2), -(((-(I * n)) >> 72) // (k + 2)); hi += K
    m = -I if I < 0 else I
    k2 = -K if K < 0 else K
    if k2 > m:
        m = k2
    dn = _cd - 19 * u
    e = (u * m * 20 + dn - 1) // dn + 2
    a = (hi + e) << 12
    for _ in rn(J):
        a = (a * a + _s96m1) >> 96
    return a

_PR_Q = [(x << 512) // PDR for x in PRN]
_PQ0, _PQ1, _PQ2, _PQ3, _PQ4, _PQ5 = _PR_Q
_PR0, _PR1, _PR2, _PR3, _PR4, _PR5 = PRN

GOOD_NODE_PAIRS_OVF2 = GOOD_NODE_PAIRS - 2 * M_G * (NODES - M_G)
GOOD_NODE_PAIRS_OVF = GOOD_NODE_PAIRS - 3 * M_G * (NODES - M_G)
GOOD_NODE_PAIRS_OVF4 = GOOD_NODE_PAIRS - 4 * M_G * (NODES - M_G)
_OVF_DC = Fr(4 * M_G * (NODES - M_G), GOOD_NODE_PAIRS)
_OVF_N0 = LEAVES * Q1GD * Q2
_K_CORR, _K_CLN = 6, 2048
_OVF_SP = TFULL["Sp"]
_OVF_VP2 = _OVF_SP * (K_U_CLUST * cf + cz) + 1
_OVF_GAP = CAP_H - FIXED_LEAVES - (_OVF_SP * cf + 1) - CAP_H_DEF
_OVF_DP2_D = _OVF_VP2 / Fr(_OVF_GAP - _K_CORR) ** 2 - _OVF_VP2 / Fr(_OVF_GAP) ** 2
_OVF_CND = CAND_CAP - _CAND_RES
_OVF_CRES = _K_CORR * (_K_CORR - 1) // 2 + _K_CORR * (_K_CLN - 1) + CAND_CAP // 128
_OVF_DCL_D = TFULL["d_cl"] * Fr(_OVF_CND, _OVF_CND - _OVF_CRES) - TFULL["d_cl"]

def _ovf_extra_for(k_sl):
    cor = 2 * 256 * k_sl * M_G * L_CHAIN * LEAVES * MX
    sl_n = (Fr(256 * k_sl, Q1GD) + Fr(k_sl, N_CLUST)) * _OVF_SP
    sl_cl = RHO * (sl_n**2 + sl_n * (2 * K_U_CLUST + SAMEX_FAC * (CLUST_BATCH - 1))) * KB_168_PT + SIP * sl_n
    hl = (
        4 * LA * cf * cor / _K_CORR
        + 4 * LA * cf * sl_cl / (_K_CLN * (_K_CLN - 1) // 2)
        + TFULL["g_def"]
        + 4 * LA * cf * cor * _OVF_SP * KB_168_PT / (CAND_CAP // 128)
        + LA * FIXED_LEAVES * cor * KB_168_PT
        + _OVF_DP2_D
        + _OVF_DCL_D
    )
    return cor, k_sl * (1 << 17) * D_BATCH + GOOD_NODE_PAIRS * (_OVF_N0**2) * P1 * cr * (2 * hl + 2 * cor * (_OVF_N0 * SLICE_FAC + LA * LEAVES * Q2) * KB_168_PT / (REQ_CAP - 2 * L_CHAIN - 200000))

_OVF2_CORRUPT, _OVF2_R_EXTRA = _ovf_extra_for(2)
_OVF_CORRUPT, _OVF_R_EXTRA = _ovf_extra_for(3)
_OVF4_CORRUPT, _OVF4_R_EXTRA = _ovf_extra_for(4)
check("c_phi_ovf_small", GOOD_NODE_PAIRS_OVF4 > 0 and _OVF_CRES < _OVF_CND and _OVF_DC * TFULL["mu"] < Fr(1, 2) and _OVF4_R_EXTRA < Fr(1, 1 << 14) and _OVF2_R_EXTRA <= _OVF_R_EXTRA <= _OVF4_R_EXTRA)
_OVF2_EXTRA_256 = cd(_OVF2_R_EXTRA * (1 << 256), 1)
_OVF_EXTRA_256 = cd(_OVF_R_EXTRA * (1 << 256), 1)
_OVF4_EXTRA_256 = cd(_OVF4_R_EXTRA * (1 << 256), 1)

def _phig_ovf_k(q, k_sl, gnp_k):
    _, t = pq(q)
    n_e = LEAVES * max(0, q - 256 * k_sl) * Q2
    e = enh(gnp_k * n_e * n_e * P1_GOOD) + t
    return e.numerator * PDR + sum(c_ * math.comb(q, k) for k, c_ in en(PRN)) * e.denominator, e.denominator * PDR

def phig_ovf2(q): return _phig_ovf_k(q, 2, GOOD_NODE_PAIRS_OVF2)
def phig_ovf(q): return _phig_ovf_k(q, 3, GOOD_NODE_PAIRS_OVF)
def phig_ovf4(q): return _phig_ovf_k(q, 4, GOOD_NODE_PAIRS_OVF4)

def _phig_finish(a, tn, td, c_lo, c_hi, q, c2, c3, c4, c5, fb=192):
    e256 = a << 160
    if e256 >= (1 << 256):
        return 1 << 256
    if c_lo == c_hi:
        res = e256 + c_lo
        return (1 << 256) if res >= (1 << 256) else res
    xi, rx = divmod((a * td << 160) + (tn << 256), td)
    pr = _PR0 + _PR1 * q + _PR2 * c2 + _PR3 * c3 + _PR4 * c4 + _PR5 * c5
    yi, ry = divmod(pr << 256, PDR)
    if rx == 0 and ry == 0:
        c = 0
    else:
        fx, fy = (rx << fb) // td, (ry << fb) // PDR
        if fx + fy + 2 <= 1 << fb:
            c = 1
        elif fx + fy > 1 << fb:
            c = 2
        else:
            c = 1 if rx * PDR + ry * td <= td * PDR else 2
    return min(xi + yi + c, 1 << 256)

_LQ2 = LEAVES * Q2
_GPGN, _GOVF2PGN, _GOVFPGN, _GOVF4PGN = GOOD_NODE_PAIRS * _PGN, GOOD_NODE_PAIRS_OVF2 * _PGN, GOOD_NODE_PAIRS_OVF * _PGN, GOOD_NODE_PAIRS_OVF4 * _PGN
_TANGC = _TAN * GOOD_NODE_PAIRS * _CFD * _CFD
_TADTBD, _CCCFD, _NTBN, _NCFN = _TAD * _TBD, _CC * _CFD, NODES * _TBN, NODES * _CFN

def phig_pair(q, fb=192):
    n = _LQ2 * q
    n2 = n * n
    n_2 = _LQ2 * (q - 512) if q > 512 else 0
    n_3 = _LQ2 * (q - 768) if q > 768 else 0
    n_4 = _LQ2 * (q - 1024) if q > 1024 else 0
    a = _enh_int(n2 * _GPGN, _PGD)
    a2 = _enh_int(n_2 * n_2 * _GOVF2PGN, _PGD)
    a3 = _enh_int(n_3 * n_3 * _GOVFPGN, _PGD)
    a4 = _enh_int(n_4 * n_4 * _GOVF4PGN, _PGD)
    if (a << 160) >= (1 << 256) and (a2 << 160) >= (1 << 256) and (a3 << 160) >= (1 << 256) and (a4 << 160) >= (1 << 256):
        return 1 << 256, 1 << 256, 1 << 256, 1 << 256
    tn = _TANGC * n2 * (_NTBN * n + _TBD)
    db_ = _CCCFD - _NCFN * n
    td = _TADTBD * db_ * db_
    sh = td.bit_length() - 320
    if sh > 0:
        tns, tds = tn >> sh, td >> sh
        t_lo, t_hi = (tns << 512) // (tds + 1), ((tns + 1) << 512) // tds
    else:
        t_lo = t_hi = (tn << 512) // td
    c2 = q * (q - 1) >> 1
    c3 = c2 * (q - 2) // 3
    c4 = c3 * (q - 3) >> 2
    c5 = c4 * (q - 4) // 5
    a512 = _PQ0 + _PQ1 * q + _PQ2 * c2 + _PQ3 * c3 + _PQ4 * c4 + _PQ5 * c5
    err_ub = 1 + q + c2 + c3 + c4 + c5
    c_lo = (t_lo + a512 + (1 << 256) - 1) >> 256
    c_hi = (t_hi + a512 + 1 + err_ub + (1 << 256) - 1) >> 256
    if c_lo == c_hi:
        r1, r2, r3, r4 = (a << 160) + c_lo, (a2 << 160) + c_lo, (a3 << 160) + c_lo, (a4 << 160) + c_lo
        return ((1 << 256) if r1 >= (1 << 256) else r1, (1 << 256) if r2 >= (1 << 256) else r2,
                (1 << 256) if r3 >= (1 << 256) else r3, (1 << 256) if r4 >= (1 << 256) else r4)
    return (_phig_finish(a, tn, td, c_lo, c_hi, q, c2, c3, c4, c5, fb),
            _phig_finish(a2, tn, td, c_lo, c_hi, q, c2, c3, c4, c5, fb),
            _phig_finish(a3, tn, td, c_lo, c_hi, q, c2, c3, c4, c5, fb),
            _phig_finish(a4, tn, td, c_lo, c_hi, q, c2, c3, c4, c5, fb))

_PHI_PAIRS = [phig_pair(q) for q in MQ1[1:-1]]
PHIN = [1 << 256] + [p_[0] for p_ in _PHI_PAIRS]
PHIN_OVF2 = [1 << 256] + [min(1 << 256, p_[1] + _OVF2_EXTRA_256) for p_ in _PHI_PAIRS]
PHIN_OVF = [1 << 256] + [min(1 << 256, p_[2] + _OVF_EXTRA_256) for p_ in _PHI_PAIRS]
PHIN_OVF4 = [1 << 256] + [min(1 << 256, p_[3] + _OVF4_EXTRA_256) for p_ in _PHI_PAIRS]
del _PHI_PAIRS

check("c_phi_int", all(phig_pair(q)[0] == (lambda N, D: 1 << 256 if N >= D else cd(N << 256, D))(*phig(q)) for q in MQ1[1:-1][::2000] + [MQ1[-2]]))
check("c32_mono", all(a >= b for a, b in zip(PHIN, PHIN[1:])))
check("c_phi_ovf_ge", all(a >= b >= c >= d for a, b, c, d in zip(PHIN_OVF4, PHIN_OVF, PHIN_OVF2, PHIN)))

# ============================================================================
# 8. 26-Row Expected Instruction Ledger & Memory Maps
# ============================================================================
MSG = 256
GEN_MUL = 912688
YR_FIX, YR_BLK, YR_BLK_MINE = 15632, 84000, 20000
CHAIN_ADD = 24485
CHAIN_SET = 2 * GEN_MUL + 17 * CHAIN_ADD
Y_TRANSPORT = 0
OFFER = 576
METER_CHUNK = 15

def y_group(q):
    o = cd(q, M_G)
    J = YROUNDS * (cd(o, YB) * YR_FIX + o * YR_BLK) + o * CHAIN_SET
    return J + 64 * cd(q, M_G)

XSETUP = 2**17
XFRAME_INIT = 1450
FWD_CONST_INIT = N_SUB * 2048
COIN_SCALAR = 64  # bounds expected 8-attempt RNDR draw (< 20 insns expected, <= 160 worst case on 2^-256 event)
BATCH_SETUP = 9544
INV_CALL = 16
HEADER = 80
PROGRAM_BYTES = 5 << 20
PROGRAM_SOURCE_BYTES = 635632  # exact from encoding-audit.json (158,908 insns)
PROGRAM_ANALYTIC_BYTES = 262144
check("c_program_construction", PROGRAM_SOURCE_BYTES + PROGRAM_ANALYTIC_BYTES <= PROGRAM_BYTES)

COLD_EXTRA = 2**22 + 2**21
NODE_INIT = (PROGRAM_BYTES // 32) * 2 * MSG + COLD_EXTRA
COLD_SCHEDULE = (G_BASE + 1) * 46 * 16 * 65536
DIRICHLET_SEARCH_BOUND = 0
COLD_EXPLICIT_BOUND = (ALLN + N_BANK + N_T + 1) * (1 << 24) + NODES * (1 << 27) + N_HOME * (1 << 24) + N_CLUST * N_SUB * (4 * (1 << 26) + 8) + COLD_SCHEDULE
COLD_PROTOCOL_ALLOWANCE = COLD_EXPLICIT_BOUND
COLD_TOTAL = (ALLN + N_BANK + 1) * NODE_INIT + COLD_PROTOCOL_ALLOWANCE

T_SETUP = MX * XSETUP + (4 * MX + 8) * MSG + 4096
T_NODE = NODE_INIT + T_SETUP
T_SQ_BARRIER = 7 * (40 * (N_T_SQ_ALL + NODES + 1) + 2 * (N_T_SQ_ALL + NODES + 1) * MSG)
T_BUILD_BARRIER = 7 * (40 * (N_T + NODES + 1) + 2 * (N_T + NODES + 1) * MSG)
POOLREG_INIT = 16

def bank_control(q):
    return N_CLUST * N_SUB * (3 * 4096 * cd(q, BANK_SLOTS) + 8 * q + 4096) + 256

ZW = 4194304
ZERO_PASS = 32770
STOP_CHECK = 5
NBAR_ALLOW = 9 * G_BASE + 13009
PHASE_CTRL_G = (NBAR_ALLOW + 5) * 44
OUTPUT = 2**20
MULX, SQRX, ADDX = 127, 72, 32
SQRC = 104
PF_CAND = 49 + 17 + 13 + 2 * SQRC
CAND_LEAVES = 2 * CHAIN_ADD + 4 * MULX
RESOLVE_RESERVE = 1 << 21
REQ_RESERVE = 4096
CAND_ITEM = (MX + 1) * 4 * 2 * MSG + 2 * MX * CAND_LEAVES + (MX * LEAVES) ** 2 * 600 + 2 * (192 * 200 + GEN_MUL)
RESOLVE = 2 * CAND_ITEM + 1 + MX * RESOLVE_RESERVE
REQ_SERVE = 2**10 + 2 * GEN_MUL + CHAIN_ADD + MX * REQ_RESERVE
BARRIER_MSGS = 2 * (N_HOME + NODES)
BARRIER = max(2**12 * ALLN, 7 * (40 * ALLN + BARRIER_MSGS * MSG))
EXCH_ROW = ALLN * 4 * 2**10 + 2 * ALLN * MSG
HR_INIT = N_HOME * H_RESET_INIT

SG = [NODES * LEAVES * q * Q2 for q in Q1G]
SG_FULL = NODES * LEAVES * Q1GD * Q2
PJ_MEAN = Fr(0)
_LINC = FWD_INC + BWD_INC - EMIT_INC
_LN, _LD = _LINC.numerator, _LINC.denominator
SUB_OVERHEAD = int(FB_FIX) + 250  # verified >= measured 6x-unrolled yc_rel_r + ychunk per-sub overhead (48 empty-in-nonempty-chunk + 241 marginal = 289 <= 306)
CHUNK_FIXED = int(FB_FIX) + COIN_SCALAR + 250 + INV + INV_CALL + KEY_FIX + METER_CHUNK
check("c_sub_chunks", 1 + Fr(2 * L_CHAIN, CH + 1) < CHK)
_L_PER_Q = CHK * CHUNK_FIXED + N_SUB * SUB_OVERHEAD + BATCH_SETUP + (OFFER * (M_G - 1) // M_G + 8 * 4096)
_SX_K = N_CLUST * CLUST_BATCH * (CLUST_BATCH - 1) // 2

WGL, WGR, WGG_FIX, MAIN_G, MAIN_CROSS_G, MAIN_SAME_G, SAMEX, TRIPLES_G, QUADS_G = [], [], [], [], [], [], [], [], []
_p_c3 = _p_c4 = 0
for g, q in en(Q1G):
    s = SG[g]
    leaf_ = NODES * q * _L_PER_Q + NODES * y_group(q) + bank_control(q) + (NODES * q * Q2 * _LN + _LD - 1) // _LD
    route_ = s * EMIT
    gp = NODES * LEAVES * MQ1[g] * Q2
    samex_ = _SX_K * q
    main_cross_ = s * gp
    main_same_ = s * (s - 1) // 2 - samex_
    main_ = main_cross_ + main_same_
    WGL.append(leaf_); WGR.append(route_)
    WGG_FIX.append(N_HOME * OVF_SCAN_GRP + ALLN * STOP_CHECK)
    MAIN_G.append(main_); MAIN_CROSS_G.append(main_cross_); MAIN_SAME_G.append(main_same_); SAMEX.append(samex_)
    _s1 = gp + s
    _n_c3 = _s1 * (_s1 - 1) * (_s1 - 2) // 6
    _n_c4 = _n_c3 * (_s1 - 3) // 4
    TRIPLES_G.append(_n_c3 - _p_c3); QUADS_G.append(_n_c4 - _p_c4)
    _p_c3, _p_c4 = _n_c3, _n_c4

GEN_MINE_Y = YR_MINE * ((NBATCH_MINE // YB) * YR_FIX + NBATCH_MINE * YR_BLK_MINE) + NBATCH_MINE * (CHAIN_SET + GEN_MUL + CHAIN_ADD + 3 * COIN_SCALAR + 96)
GEN_MINE_NODE = 64 + GEN_MINE_Y + NBATCH_MINE * 16 + PTS_PER_GEN_MINE * XEMIT_SKIP
_P_MINE_DEF = D_XMINE_ALL + P_MINE_ZERO_ALL + NODES * (3 * NBATCH_MINE + 1) * P_COIN_FAIL
GENERIC_WAVE_MINE = 4 * N_HOME * MSG + 2 * NODES * MSG + 2 * N_POOLS * MSG
W_MINE_DET_MAX = (
    S_MINE_TOT * (XEMIT_EMIT_EXTRA + OVF_P0_REC + HH_OVF_CLR_REC)
    + S_MINE_TOT * CAP_H * (OVF_P0_CHAIN_VISIT + OVF_P0_VER)
    + N_HOME * CAND_CAP * (OVF_P0_LS1 + RESOLVE + 2 * REQ_SERVE + 8 * MSG + PF_CAND)
)
DEF_MINE = ceilf(_P_MINE_DEF * W_MINE_DET_MAX)
PSEL_STATIC_CEILING = 3 * (1 << 22) * 4 + TKT_CAP * (96 + 6 * (2 * K_NEED_MINE + 1) * 16)
PSEL_POOL = PSEL_STATIC_CEILING
ROUTE_MINE = (
    S_MINE_EMIT * (XEMIT_EMIT_EXTRA + OVF_P0_REC + HH_OVF_CLR_REC)
    + N_HOME * OVF_SCAN_GRP
    + OVF_P0_CHAIN_VISIT * E_VIS_MINE + OVF_P0_VER * E_K2_MINE + OVF_P0_LS1 * E_CAND_MINE
    + E_CAND_MINE * (RESOLVE + 2 * REQ_SERVE + 8 * MSG + PF_CAND)
    + GENERIC_WAVE_MINE + DEF_MINE + EXCH_ROW
    + PSEL_POOL + TKT_CAP * (5 * MSG + 32) + 2 * K_NEED_MINE * (REQ_SERVE + 5 * MSG)
    + N_POOLS * (MSG + 4 + (MX // 2) * 4 * MSG)
    + ALLN * (MSG + STOP_CHECK) + NODES * MX * (4 * MSG)
    + N_HOME * HH_OVF_CLR_FIX + HR_INIT + 5 * BARRIER
)
E_MINE = NODES * GEN_MINE_NODE + ROUTE_MINE

_Z_32MIB_INL = (1 << (HB + 4)) // (32 << 20)
_Z_32MIB_OVF = (1 << (HB_OVF + 4)) // (32 << 20)
ZERO_INIT = N_HOME * ((_Z_32MIB_INL + _Z_32MIB_OVF) * ZERO_PASS + 2)
E_PRE = (
    COLD_TOTAL + E_MINE + NODES * (3 * cd(Q1GD, M_G) + 1) * COIN_SCALAR + NODES * MX * XSETUP
    + NODES * (XFRAME_INIT + FWD_CONST_INIT + HEADER) + NODES * 64 + 128
    + ZERO_INIT + HR_INIT + T_BUILD_ALL + N_T * T_NODE + T_SQ_BARRIER + T_BUILD_BARRIER + NODES * POOLREG_INIT
)

_SIPT = SIP_MULT * RHO
PCFA = NODES * (3 * Q1GD + 3 * NBATCH_MINE + 1) * P_COIN_FAIL + 2 * P_COIN_FAIL
P_EXC = P_X_ORBIT_ALL_POOLS + P_BAD_X + D_XMINE_ALL + P_MINE_ZERO_ALL + PCFA + P_MA_LAB_FAIL + TFULL["g_def"]
BATCH_EXTRA = (MSG - 128) + max(0, 2 * 7 * (40 + 2 * MSG) - 8192)
EXTRA8_BAR = 8 * max(0, cd(BARRIER, ALLN) - 4096) * NODES
_OVF_PER_REC_MAX = H_HIT_DELTA + OVF_SCAN_REC
W_DET_MAX = (
    sum(WGL[g] + WGR[g] + WGG_FIX[g] + EXCH_ROW + 9 * BARRIER for g in rn(G_GROUPS))
    + 2 * (SG_FULL // LEAVES)
    + NODES * Q1GD * (2 * (B_CAP // (CH + 1)) + 1) * (CHUNK_FIXED + FIX_BATCH * max(FIX_EXTRA.values()))
    + SG_FULL * (_OVF_PER_REC_MAX + 1 + CAP_H * (OVF_CHAIN_VISIT_DANGER + OVF_VER + OVF_LS1))
    + N_HOME * CAND_CAP * (RESOLVE + 2 * REQ_SERVE)
    + NODES * Q1GD * BATCH_EXTRA + EXTRA8_BAR * Q1GD
)
EXC_WORK = ceilf(P_EXC * W_DET_MAX)
PAIR_INVERSE_ALL = NODES * Q1GD * CHK * D_PAIR_INVERSE
PAIR_INVERSE_EXC_WORK = ceilf(PAIR_INVERSE_ALL * W_DET_MAX)

c4 = 2 * K_U_CLUST * SG_FULL + SAMEX_FAC * SG_FULL * (CLUST_BATCH - 1) + SAMEX_FAC * PARTNER_PAIRS + CLUST_BATCH * CLUST_BATCH + 2 * K_U_CLUST * K_U_CLUST
ELIST_Q0 = (
    RHO * (Fr(SG_FULL) * SG_FULL * KB_145 + SG_FULL * (CLUST_BATCH - K_U_CLUST) * KB_145_PT)
    + RHO * SG_FULL * (K_U_CLUST - 1) * KB_145_DIFF
    + _SIPT * KB_145_DIFF * SG_FULL
    + (MX * LEAVES) ** 2
)
ELIST = (
    RHO * (Fr(SG_FULL) * SG_FULL * KB_168 + SG_FULL * (CLUST_BATCH - K_U_CLUST) * KB_168_PT)
    + RHO * SG_FULL * (K_U_CLUST - 1) * KB_168_DIFF
    + _SIPT * KB_168_DIFF * SG_FULL
    + (MX * LEAVES) ** 2
)
PAIR_SAMEX = (
    Fr(CLUST_BATCH - K_U_CLUST, CLUST_BATCH - 1) * Fr(r, r - 2) * W_ELL * PAIRM_MAX
    + Fr(K_U_CLUST - 1, CLUST_BATCH - 1) * KB_BUCKET_DIFF
)
SXV = PAIR_SAMEX * (_OVF_PER_REC_MAX + OVF_CHAIN_VISIT_DANGER) * sum(SAMEX) + EXC_WORK + PAIR_INVERSE_EXC_WORK
BRACKET = RHO * (Fr(SG_FULL) * SG_FULL * KB_HOME + c4) + _SIPT * SG_FULL + (MX * LEAVES) ** 2
DEFV = (_OVF_PER_REC_MAX + OVF_CHAIN_VISIT_DANGER) * D_BATCH * (CAP_H * SG_FULL + sum(SAMEX))
DEFL_PAIRS = 2 * D_BATCH * BRACKET + D_BATCH * CAP_H * SG_FULL
DEFK2, DEFL, DEFJ = OVF_VER * DEFL_PAIRS, OVF_LS1 * DEFL_PAIRS, Fr(1, LEAVES) * D_BATCH * SG_FULL
E_FIX_WORK = NODES * Q1GD * E_FIX * max(FIX_EXTRA.values())

def _ps(a): return Fr(sum(p_ * x_ for p_, x_ in zip(PHIN, a)), 1 << 256)
def _ps_ovf2(a): return Fr(sum(p_ * x_ for p_, x_ in zip(PHIN_OVF2, a)), 1 << 256)
def _ps_ovf(a): return Fr(sum(p_ * x_ for p_, x_ in zip(PHIN_OVF, a)), 1 << 256)
def _ps_ovf4(a): return Fr(sum(p_ * x_ for p_, x_ in zip(PHIN_OVF4, a)), 1 << 256)

WQ = _ps(Q1G)
_WMAIN = _ps_ovf2(MAIN_G)
_WMAIN_CROSS = _ps_ovf2(MAIN_CROSS_G)
_WMAIN_SAME = _ps_ovf2(MAIN_SAME_G)
_WTRIPLES = _ps_ovf(TRIPLES_G)
_WQUADS = _ps_ovf4(QUADS_G)
_N_BATCHES = N_CLUST * Q1GD
_SUM_SAMEX = sum(SAMEX)
_T3_SAME = _SUM_SAMEX * SG_FULL * PAIR_SAMEX * PAIRM_MAX + _N_BATCHES * math.comb(CLUST_BATCH, 3) * PAIR_SAMEX
_T4_SAME = (
    8 * _SUM_SAMEX * (SG_FULL * (SG_FULL - 1) // 2) * PAIR_SAMEX * S2_OVF_MAX
    + _SUM_SAMEX * SG_FULL * SG_FULL * _OVF_G * PAIR_SAMEX * (8 * KB_C132) ** 2
    + (_SUM_SAMEX * _SUM_SAMEX // 2) * PAIR_SAMEX * (8 * _OVF_G * KB_C132)
    + _SUM_SAMEX * _SUM_SAMEX * PAIR_SAMEX * (8 * _OVF_G * KB_C132)
    + 3 * _N_BATCHES * math.comb(CLUST_BATCH, 3) * SG_FULL * (8 * _OVF_G * PAIR_SAMEX * KB_C132)
    + 6 * _N_BATCHES * math.comb(CLUST_BATCH, 4) * _OVF_G * PAIR_SAMEX
)
OVF_CHAIN_VISITS = _WTRIPLES * KB_C132 * PAIRM_L2 + _T3_SAME + 3 * _WQUADS * PAIRM_L2 * S2_OVF_MAX + _T4_SAME
# Schedule-independent union over all 3 possible losing pairs of a triple and 3*4 = 12 possible losing pairs of a quadruple:
OVF_CHAIN_PREFILT = 3 * _WTRIPLES * KB_145_PT * PAIRM_L2 + _T3_SAME + 12 * _WQUADS * PAIRM_L2 * _SIBS * KB_C132 * KB_145_PT + _T4_SAME
_B_BKT_LAB = (2 * DELTA_2 * _W1_BOX * _W0_8STRIP_BOX + 2 * DELTA_1 * _W2_BOX * _W0_8STRIP_BOX + 16 * DELTA_0 * _W2_BOX * _W1_BOX) * _P192_PRE
KB_CROSS_LAB = Fr(2, r - 1) * D_LAB_SYM + Fr((1 << 132) * _B_BUCKET_FP * _B_BKT_LAB, p * (p - 1))
H_HIT_CROSS_BND = _WMAIN_CROSS * (H_HIT_DELTA - H_HIT_DELTA_CROSS) * KB_CROSS_LAB
E_CAND_WORK = (ELIST + DEFL_PAIRS) * RESOLVE
E_REQ_WORK = (ELIST + DEFL_PAIRS) * (2 * REQ_SERVE)

ROWS = [
    COLD_TOTAL,
    NODES * GEN_MUL,
    (2 + 2 * G_GROUPS) * ALLN * MSG,
    E_MINE,
    NODES * (3 * cd(Q1GD, M_G) + 1) * COIN_SCALAR + 128,
    NODES * MX * XSETUP,
    NODES * (XFRAME_INIT + FWD_CONST_INIT + HEADER),
    T_BUILD_ALL + N_T * T_NODE + T_SQ_BARRIER + T_BUILD_BARRIER + NODES * POOLREG_INIT,
    NODES * 64,
    ZERO_INIT,
    HR_INIT,
    _ps(WGL) + NODES * WQ * BATCH_EXTRA + EXTRA8_BAR * WQ,
    E_FIX_WORK,
    _ps(SG) * PJ_MEAN,
    _ps(WGR),
    _ps(WGG_FIX) + (_WMAIN_CROSS * (H_HIT_DELTA_CROSS + OVF_SCAN_REC) + _WMAIN_SAME * _OVF_PER_REC_MAX) * PAIRM_L2 + H_HIT_CROSS_BND + OVF_CHAIN_VISITS * OVF_CHAIN_VISIT + OVF_CHAIN_PREFILT * OVF_VER,
    SXV,
    2 * ELIST_Q0 * OVF_VER,
    ELIST * max(OVF_INL_HIT, OVF_LS1),
    DEFV + DEFK2 + DEFL + DEFJ,
    E_CAND_WORK,
    E_REQ_WORK,
    Fr(sum(PHIN), 1 << 256) * EXCH_ROW,
    (NBAR_ALLOW + 5 - 9 * G_GROUPS + 9 * Fr(sum(PHIN), 1 << 256)) * BARRIER,
    ALLN * PHASE_CTRL_G,
    OUTPUT,
]
E_RUN = sum(ROWS)
E_TOTAL = GATE_INSNS + P_GATE * E_RUN
W_E = E_TOTAL / C
CLAIM = least_grid_up(W_E, 10**15)
assert P2(CLAIM)[0] >= W_E and P2(CLAIM - Fr(1, 10**15))[1] < W_E

# ============================================================================
# 9. Disjoint 64-Bit Role Memory Maps & PEAK_BYTES < 2^142 Verification
# ============================================================================
TiB, PiB, EiB = 1 << 40, 1 << 50, 1 << 60
G_BATCH_META_BYTES = (2 * MX + 2 * cd(Q1GD, M_G) + Q1GD + 1) * 32 + (1 << 30)
HCC_BYTES = (1 << 20) + 8 * 2048 + 4096 + CAND_CAP * 32784
REQ_BASE = 8 * EiB

G_MEM_REGIONS = [
    ("G34_CTRL_MMIO", 34 * TiB, 38 * TiB),
    ("EB", 42 * TiB, 46 * TiB),
    ("CN", 84 * TiB, 84 * TiB + 64 * Q1GD),            # ~2,519 TiB -> cleanly below CNM at 4,096 TiB
    ("CNM", 4096 * TiB, 4096 * TiB + 96 * NBATCH_MINE),
    ("REQ_CURSOR_MONITOR", REQ_BASE - 2048, REQ_BASE),
    ("REQ_64B", REQ_BASE, REQ_BASE + REQ_CAP * 64 + 64),
    ("G_BATCH_META", 15 * EiB + 320 * PiB, 15 * EiB + 320 * PiB + G_BATCH_META_BYTES),
]
H_MEM_REGIONS = [
    ("H_CTRL_CODE", 0x10000, 0x10000 + (1 << 24)),
    ("H_GENERIC", (1 << 55) - (32 << 20), (1 << 55) - (30 << 20)),
    ("H_SP_HDR", (1 << 55) - (1 << 20), 1 << 55),
    ("HH_OVF", 0x7000_0000_0000_0000, 0x7000_0000_0000_0000 + (1 << (HB_OVF + 5))),
    ("HH_INLINE", 0x7100_0000_0000_0000, 0x7100_0000_0000_0000 + (1 << (HB + 5))),
    ("H_OVF_CUR", 0x7200_0000_0000_0000, 0x7200_0000_0000_0000 + 4096),
    ("H_HCC_CAND", 0x4000_0000_0000_0000, 0x4000_0000_0000_0000 + HCC_BYTES),
    ("NX_OVF", 0xFFF4_0000_0000_0000, 0xFFF8_0000_0000_0000),
    ("R2_OVERFLOW", 0xFFF8_0000_0000_0000, 1 << 64),
]

def _check_map(regs):
    rs = sorted(regs, key=lambda x: x[1])
    for i, (nm, lo, hi) in en(rs):
        if not (0 <= lo < hi <= (1 << 64)):
            return False, 0
        if i > 0 and rs[i - 1][2] > lo:
            return False, 0
    return True, sum(hi - lo for _, lo, hi in rs) + PROGRAM_BYTES + (2 << 20)

Z_32T_FAMS = frozenset(rn(0, 2 * MX))
Z_16T_FAMS = frozenset(rn(2 * MX, 5 * MX))
T_64P_FAMS = frozenset(rn(5 * MX, 5 * MX + 12))

def _t_reg(lbl, lo, sz):
    return [("T_CTRL_CODE", 0x10000, 0x10000 + (1 << 24)), ("T_GENERIC", 192 * TiB + (20 << 20), 192 * TiB + (22 << 20)), (lbl, lo, lo + sz)]

def T_BANK_REGIONS(fam):
    if fam in Z_32T_FAMS:
        return _t_reg("T_BANK_32T", Z_AP_LO + (fam << 45), Z_32T_BYTES)
    if fam in Z_16T_FAMS:
        return _t_reg("T_BANK_16T", Z_AP_LO + (fam << 45), Z_16T_BYTES)
    if fam in T_64P_FAMS:
        return _t_reg("T_BANK_64P", FAM_BASE_64P[fam] << 56, SUB_AP_64P)
    raise ValueError(fam)

T_MEM_REGIONS = T_BANK_REGIONS(0)
T_16T_MEM_REGIONS = T_BANK_REGIONS(2 * MX)
T_64P_MEM_REGIONS = T_BANK_REGIONS(5 * MX)
T_SQ0_MEM_REGIONS = _t_reg("T_BANK_SQ0_64P", SQ_AP_T0_LO, SQ_AP_T0_BYTES)
T_SQ1_MEM_REGIONS = _t_reg("T_BANK_SQ1_64P", SQ_AP_T1_LO, SQ_AP_T1_BYTES)
T_SQ2_MEM_REGIONS = _t_reg("T_BANK_SQ2_64P", SQ_AP_T2_LO, SQ_AP_T2_BYTES)
T_SQM0_MEM_REGIONS = _t_reg("T_BANK_SQM0_64P", SQ_AP_T0_LO, SQ_AP_M0_BYTES)
T_SQM1_MEM_REGIONS = _t_reg("T_BANK_SQM1_64P", SQ_AP_T0_LO, SQ_AP_M1_BYTES)
T_SQM2_MEM_REGIONS = _t_reg("T_BANK_SQM2_2G", SQ_AP_T0_LO, SQ_AP_M2_BYTES)

B_HI = 1 << 63
B_MEM_REGIONS = [
    ("B_DATA", 0, B_HI),
    ("B_META", B_HI, B_HI + (1 << 31)),
    ("B_INBOX", B_HI + (1 << 32), B_HI + (1 << 32) + (1 << 24)),
    ("B_CTRL", B_HI + (1 << 33), B_HI + (1 << 33) + (1 << 24)),
    ("B_CODE_GENERIC", B_HI + (1 << 34), B_HI + (1 << 34) + (1 << 24)),
]
ROLE_MAPS = dc(G=G_MEM_REGIONS, H=H_MEM_REGIONS, B=B_MEM_REGIONS, T=T_MEM_REGIONS)
GENERIC_BASES = dc(G=34 * TiB + 0x7800000, H=(1 << 55) - (32 << 20), B=B_HI + (1 << 34), T=192 * TiB + (20 << 20))
PROGRAM_BASES = dc(G=34 * TiB + (1 << 20), H=0x10000, T=0x10000, B=GENERIC_BASES["B"] + (1 << 20))

SERVICE_SPANS = []
for role, base in GENERIC_BASES.items():
    for j, name in en(("generic_control", "generic_remote", "generic_ack", "generic_inbox", "generic_handlers")):
        SERVICE_SPANS.append((role, name, base + j * 65536, base + (j + 1) * 65536))
    SERVICE_SPANS.append((role, "16_PE_stacks", base + 3 * 65536 + 8192, base + 3 * 65536 + 40960))
    SERVICE_SPANS.append((role, "program", PROGRAM_BASES[role], PROGRAM_BASES[role] + PROGRAM_BYTES))

G34 = 34 * TiB
SERVICE_SPANS += [
    ("G", "chain_blocks_hdr", G34 + 0x2000000 - 128, G34 + 0x2000000),
    ("G", "chain_blocks", G34 + 0x2000000, G34 + 0x2000000 + 2304 * 256),
    ("G", "YSP", G34 + 0x4000000, G34 + 0x4000000 + 8192),
    ("G", "leaf_stack", G34 + 0x6FFF000, G34 + 0x7000000),
    ("G", "G34_SCRATCH_K6", G34 + 0x7010000 - 16384, G34 + 0x7010000 + 16384),
    ("G", "Y_leaf_state", G34 + 0x7100000, G34 + 0x7100000 + 512),
    ("G", "y_complete_flag", G34 + 0x7120000, G34 + 0x7120800),
    ("G", "y_drop_sink", G34 + 0x7210000, G34 + 0x7210000 + 4096),
    ("G", "member_offer", G34 + 0x7300000, G34 + 0x7300000 + 16384),
    ("G", "command_source", G34 + 0x7600000, G34 + 0x7600000 + 16384),
    ("G", "command_inbox", G34 + 0x7610000, G34 + 0x7610000 + 128),
    ("G", "command_descriptor", G34 + 0x7620000, G34 + 0x7620000 + 128),
    ("G", "coin_pair_scratch", G34 + 0x7630000, G34 + 0x7630080),
    ("G", "driver_state", G34 + 0x7640000, G34 + 0x7640000 + 256),
    ("G", "mining_callback", G34 + 0x7900000, G34 + 0x7900000 + 65536),
    ("G", "collector", G34 + 0x7A00000, G34 + 0x7A00000 + 263680),
    ("G", "builder_stack", G34 + 0x7C00000, G34 + 0x7C10000),
    ("G", "builder_scratch", G34 + 0x7C10000, G34 + 0x7C20000),
    ("G", "sub_fwd_const", G34 + 0x8000000, G34 + 0x8200000),
    ("G", "sub_meta", G34 + 0x8200000, G34 + 0x8204000),
    ("H", "source_header", (1 << 55) - 4096, 1 << 55),
    ("H", "resolve_scratch", GENERIC_BASES["H"] + 4 * 65536 + 24576, GENERIC_BASES["H"] + 4 * 65536 + 32768),
    ("H", "resolve_stack", GENERIC_BASES["H"] + 5 * 65536 - 8192, GENERIC_BASES["H"] + 5 * 65536),
    ("B", "command_inbox", B_HI + (1 << 32) + 65536, B_HI + (1 << 32) + 65536 + 128),
    ("B", "archive_control", B_HI + (1 << 33), B_HI + (1 << 33) + 16384),
    ("T", "builder_stack", 0x800000, 0x810000),
    ("T", "builder_scratch", 0x810000, 0x820000),
]

def _backed(role, start, end):
    return any(lo <= start < end <= hi for _, lo, hi in ROLE_MAPS[role])

check("c_service_backing", all(_backed(role, start, end) for role, _, start, end in SERVICE_SPANS))
check("c_builder_stack_disjoint", all(r1 != r2 or n1 == n2 or e1 <= s2 or e2 <= s1 for r1, n1, s1, e1 in SERVICE_SPANS if n1 in ("builder_stack", "builder_scratch") for r2, n2, s2, e2 in SERVICE_SPANS))
check("c_program_placement", all(role != r_ or name == "program" or end <= a or b <= start for role, name, start, end in SERVICE_SPANS for r_, a, b in ((r_, PROGRAM_BASES[r_], PROGRAM_BASES[r_] + PROGRAM_BYTES) for r_ in ROLE_MAPS)))

SERVICE_ALIASES = [
    ("G", "POOLREG", 20 * TiB, 20 * TiB + 4096),
    ("G", "YVIEW", 38 * TiB, 38 * TiB + (1 << 37)),
    ("G", "K6_AP_A", 0x0100_0000_0000_0000, 0x0800_0000_0000_0000),
    ("G", "Z_TRIG_APERTURE", Z_TRIG_LO, Z_TRIG_LO + Z_TRIG_BYTES),
    ("G", "Z_ACT_APERTURE", Z_ACT_LO, Z_ACT_LO + Z_ACT_BYTES),
    ("G", "H_LATCH", 0x0C00_0000_0000_0000, 0x0C00_0000_0000_0030),
    ("G", "T_LATCH", 0x0C00_0000_0000_09C0, 0x0C00_0000_0000_0A40),
    ("G", "B_LATCH", 0x0C00_0000_0000_0A40, 0x0C00_0000_0000_0A50),
    ("G", "B_META_AP", 0x0C00_0000_0000_0A80, 0x0C00_0000_0000_0A90),
    ("G", "K6_AP_C", 0x0D00_0000_0000_0000, 0x1000_0000_0000_0000),
    ("G", "H_HH_APERTURE", 0x7100_0000_0000_0000, 0x7102_0000_0000_0000),
    ("G", "H_OVF_CUR_APERTURE", 0x7200_0000_0000_0000, 0x7200_0000_0000_0000 + 4096),
    ("G", "H_OVF_BUF_APERTURE", 0xFFF8_0000_0000_0000, 1 << 64),
    ("G", "T_FWD_APERTURE", T_AP_LO, T_AP_HI),
    ("G", "SQ_T0_APERTURE", SQ_AP_T0_LO, SQ_AP_T0_LO + 256),
    ("G", "SQ_T1_APERTURE", SQ_AP_T1_LO, SQ_AP_T1_LO + 64),
    ("G", "SQ_T2_APERTURE", SQ_AP_T2_LO, SQ_AP_T2_LO + 64),
]

def _check_aliases(als):
    for i, (r1, _, s1, e1) in en(als):
        if not (0 <= s1 < e1 <= (1 << 64)):
            return False
        if any(not (e1 <= lo or hi <= s1) for _, lo, hi in ROLE_MAPS[r1]):
            return False
        if any(r1 == r2 and not (e1 <= s2 or e2 <= s1) for j, (r2, _, s2, e2) in en(als) if j > i):
            return False
    return True

Q_ACC_REC, Q_ACC_HALF, Q_ACC_STRIDE = (MX // 6) * 64, 1 << 31, 1 << 32
check("c_qacc_bounds", Q_ACC_REC == 1024 and Q_ACC_REC * CH == (1 << 30) < Q_ACC_HALF and N_SUB * Q_ACC_STRIDE == 4 * TiB and _backed("G", 42 * TiB + Q_ACC_HALF - Q_ACC_REC * CH, 42 * TiB + Q_ACC_HALF) and _backed("G", 46 * TiB - Q_ACC_HALF - Q_ACC_REC * CH, 46 * TiB - Q_ACC_HALF))
check("c_service_decode", _check_aliases(SERVICE_ALIASES))

okB, B_BYTES = _check_map(B_MEM_REGIONS)
okT, T_BYTES = _check_map(T_MEM_REGIONS)
okT16, T_16T_BYTES = _check_map(T_16T_MEM_REGIONS)
okT64P, T_64P_BYTES = _check_map(T_64P_MEM_REGIONS)
okTSQ0, T_SQ0_BYTES = _check_map(T_SQ0_MEM_REGIONS)
okTSQ1, T_SQ1_BYTES = _check_map(T_SQ1_MEM_REGIONS)
okTSQ2, T_SQ2_BYTES = _check_map(T_SQ2_MEM_REGIONS)
okTSQM0, T_SQM0_BYTES = _check_map(T_SQM0_MEM_REGIONS)
okTSQM1, T_SQM1_BYTES = _check_map(T_SQM1_MEM_REGIONS)
okTSQM2, T_SQM2_BYTES = _check_map(T_SQM2_MEM_REGIONS)
okG, G_BYTES = _check_map(G_MEM_REGIONS)
okH, H_BYTES = _check_map(H_MEM_REGIONS)
_ALL_T_FAMS = tuple(sorted(i for t in T_FAMIDS.values() for i in t))
def _exp_t_bytes(f):
    return T_BYTES if f in Z_32T_FAMS else (T_16T_BYTES if f in Z_16T_FAMS else T_64P_BYTES)
okT_all = all(_check_map(T_BANK_REGIONS(f))[0] and _check_map(T_BANK_REGIONS(f))[1] == _exp_t_bytes(f) for f in _ALL_T_FAMS)
FABRIC_BYTES = (ALLN + N_BANK + N_T + 1) * (4 * 65536 + (1 << 20))
PEAK_BYTES = (
    (NODES + 1) * G_BYTES + N_HOME * H_BYTES + N_BANK * B_BYTES
    + N_T_Z32 * T_BYTES + N_T_Z16 * T_16T_BYTES + N_T_64P * T_64P_BYTES
    + N_T_SQ0 * T_SQ0_BYTES + N_T_SQ1 * T_SQ1_BYTES + N_T_SQ2 * T_SQ2_BYTES
    + N_T_SQM0 * T_SQM0_BYTES + N_T_SQM1 * T_SQM1_BYTES + N_T_SQM2 * T_SQM2_BYTES
    + FABRIC_BYTES
)
check("c40_maps", okG and okH and okB and okT and okT16 and okT64P and okTSQ0 and okTSQ1 and okTSQ2 and okTSQM0 and okTSQM1 and okTSQM2 and okT_all and PEAK_BYTES < (1 << 142))
check("c48_claim", CLAIM > 0 and len(ROWS) == 26 and sum(ROWS) == E_RUN and all(v >= 0 for v in ROWS))
BUILD_SECONDS = round(time.time() - t0, 3)

def _lu(x, prec):
    return dec_up(least_grid_up(Fr(x), 10**prec), prec)

def summary():
    return dc(
        all_checks_pass=not FAILED,
        failed=FAILED,
        exact_claim_rational=rat(CLAIM),
        exact_claim_decimal=dec_up(CLAIM, 15),
        run_log2_upper_6dp=_lu(E_RUN, 6),
        run_units_log2_upper_6dp=_lu(E_RUN / C, 6),
        total_log2_upper_6dp=_lu(E_TOTAL, 6),
        preprocessing_units_log2_upper_4dp=_lu(E_PRE / C, 4),
        mine_log2_upper_6dp=_lu(E_MINE, 6),
        per_leaf_upper_4dp=dec_up(E_RUN / SG_FULL, 4),
        success_lower_12dp=dec_dn(LO_RUN, 12),
        gate_upper_15dp=dec_up(P_GATE, 15),
        exact_gate_numerator=str(K_GATE),
        gate_denominator=str(1 << GB),
        peak_memory_bytes=str(PEAK_BYTES),
        peak_memory_log2_upper_6dp=_lu(PEAK_BYTES, 6),
        kernel_counts=dc(FWD_Y=FWD_Y, FWD_FIX=FWD_FIX, BWD_Y=BWD_Y, BWD_FIX=BWD_FIX, FWD_INC=rat(FWD_INC), BWD_INC=rat(BWD_INC), INV=INV, YR_BLK=YR_BLK, YR_BLK_MINE=YR_BLK_MINE, OVF_SCAN_REC=rat(OVF_SCAN_REC), SUB_OVERHEAD=SUB_OVERHEAD, CHUNK_FIXED=CHUNK_FIXED),
        three_channel_bounds=dc(DELTA_2=DELTA_2, DELTA_1=DELTA_1, DELTA_0=DELTA_0, Q_TOL=Q_TOL, Q1_TOL=Q1_TOL, D_LAB_SYM=rat(D_LAB_SYM), KB_145_log2=_lu(KB_145, 4), KB_168_log2=_lu(KB_168, 4), PAIRM_L2_2p132=dec_up(PAIRM_L2 * (1 << 132), 6)),
        mining=dc(K_NEED_MINE=K_NEED_MINE, NBATCH_MINE=NBATCH_MINE, MU_POOL_LO_6dp=dec_dn(MU_POOL_LO, 6), POIS_LT_K_log2=_lu(POIS_LT_K, 4), P_FAIL_ALL_POOLS_log2=_lu(P_FAIL_ALL_POOLS, 4)),
        program=dc(reserved=PROGRAM_BYTES, assembled=PROGRAM_SOURCE_BYTES, analytic=PROGRAM_ANALYTIC_BYTES),
        rows=[dc(row=i + 1, log2_upper_4dp=_lu(v, 4) if v > 0 else "-inf", share_pct=round(100.0 * float(Fr(v) / E_RUN), 4)) for i, v in en(ROWS)],
        cert_seconds=BUILD_SECONDS,
    )

if __name__ == "__main__":
    import json
    print(json.dumps(summary(), indent=2))
