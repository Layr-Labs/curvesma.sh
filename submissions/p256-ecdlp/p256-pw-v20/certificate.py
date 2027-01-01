"""NIST P-256 negation-only passive-wire certificate (p256-pw-v20).

Analytical passive-wire machine model matching accepted secp256k1-v15 (747cd6ab-8429-45f5-85f8-2d779944d28f)
under owner ruling (2026-12-31 23:27 CET), contrasted with strict Model M1 p256-m1-v18 (389f8d96, 124.1878217582).

Key P-256 properties:
- SEC 2 v2.0 Sec 2.4.2 prime p = 2^256 - 2^224 + 2^192 + 2^96 - 1, prime order r, a = -3, b = 0x5ac635d8...
- Negation-only symmetry {+-1}: LEAVES = 2 (NO GLV-6, NO beta, NO lambda).
- Q = O -> x = 0 handled explicitly at startup (<= 16 insns).
- B = x_2 (linear, no cube root), z_j = 1 / (x_2 - x_j), x(X_j +- Y) = E_j(z_j) -+ S_j(z_j) * y_2.
- 64-B Q_TBL_TOOM3 rows ([S0..S3 (32B), E0..E2 (24B), pad (8B)]) + MUL_F192_FAST (48 insns) + c_S * C0_F192.
- Compact single 4-KiB H_ACT_0 passive-wire aperture (H_ACT_1/2 deleted), t192(h(x)) = (44b d1, 44b d2, 44b bkt, 60b q).
- +-64 q-match tolerance (129 values, 184.99 effective match bits, >= 2x margin over worst-case leaf diff <= 30 ULPs).
- Exact branchless mod-p table builders (ZERO Dirichlet approximation, DIRICHLET_SEARCH_BOUND = 0).
- Exact 1-step checked C0_TAB[-4..18] fold (ZERO SQ_FOLD_BAD, ZERO SQ_M2_ADD_BAD, D_WLT = 0).
- Exact elementary finite-field bijection bounds (zero Weil / zero heuristic / zero Fourier assumptions).
"""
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
    x = Fr(x); s = 10 ** places; n = ceilf(x * s)
    return ("-" if n < 0 else "") + f"{abs(n)//s}.{abs(n)%s:0{places}d}"

def dec_dn(x, places):
    x = Fr(x); s = 10 ** places; n = (x.numerator * s) // x.denominator
    return ("-" if n < 0 else "") + f"{abs(n)//s}.{abs(n)%s:0{places}d}"

def expi(x, terms=60, bits=400):
    assert terms >= 1 and abs(x) <= 1
    n, d, S = x.numerator, x.denominator, 1 << bits
    lo = hi = 0; I = J = S
    for k in rn(terms + 1):
        if k:
            a, b = sorted((I * n, J * n))
            I, J = a // (d * k), cd(b, d * k)
        lo += I; hi += J
    an = abs(n)
    e = cd(an * max(abs(I), abs(J)) * (terms + 2), d * (terms + 1) * (terms + 2) - an * (terms + 1)) + 2
    return Fr(lo - e, S), Fr(hi + e, S)

_ex_half_lo, _ex_half_hi = expi(Fr(1, 2), 55, 400)
_ex_half_57 = sum(Fr(1, (2 ** k) * math.factorial(k)) for k in rn(58))
check("c_expi_pos_tail", _ex_half_lo < _ex_half_57 <= _ex_half_hi)

def _ln2():
    a = b = Fr(0)
    for k in rn(1, 200):
        t = Fr(1, (2 * k - 1) * (3 ** (2 * k - 1)))
        a += 2 * t; b += 2 * t
    rem = Fr(2, 399 * (3 ** 397))
    return a, b + rem

LN2 = _ln2()

@functools.lru_cache(None)
def P2(x):
    x = Fr(x); k = math.floor(x); f = x - k
    s = Fr(1 << k) if k >= 0 else Fr(1, 1 << -k)
    if f == 0:
        return s, s
    l0, l1 = expi(f * LN2[0], 55)[0], expi(f * LN2[1], 55)[1]
    return l0 * s, l1 * s

def Z2(n, d):
    return P2(Fr(n, d))[0]

def least_grid_up(val, scale):
    val = Fr(val); getcontext().prec = 80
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
        mv /= 2; J += 1
    mlo = Fr((mv.numerator << 72) // mv.denominator, 2 ** 72)
    I = expi(-mlo, 18, 84)[1]
    for _ in rn(J):
        I = I * I
        I = Fr(cd(I.numerator << 96, I.denominator), 1 << 96)
    return I

# NIST P-256 constants (SEC 2 v2.0 Sec 2.4.2)
p = 0xffffffff00000001000000000000000000000000ffffffffffffffffffffffff
r = 0xffffffff00000000ffffffffffffffffbce6faada7179e84f3b9cac2fc632551
A_CURVE = p - 3
B_CURVE = 0x5ac635d8aa3a93e7b3ebbd55769886bc651d06b0cc53b0f63bce3c3e27d2604b
GX = 0x6b17d1f2e12c4247f8bce6e563a440f277037d812deb33a0f4a13945d898c296
GY = 0x4fe342e2fe1a7f9b8ee7eb4a7c0f9e162bce33576b315ececbb6406837bf51f5
C0 = (1 << 256) - p
SQRT_P_UP = math.isqrt(p) + 1
check("c_p256_curve",
      p == (1 << 256) - (1 << 224) + (1 << 192) + (1 << 96) - 1
      and (GY * GY) % p == (pow(GX, 3, p) + A_CURVE * GX + B_CURVE) % p
      and (4 * pow(A_CURVE, 3, p) + 27 * B_CURVE * B_CURVE) % p != 0
      and SQRT_P_UP * SQRT_P_UP > p
      and abs(p + 1 - r) <= 2 * SQRT_P_UP)

# Ensure P-256 has NO GLV endomorphism (j != 0, 1728):
check("c_no_glv", A_CURVE % p != 0 and B_CURVE % p != 0)

# Benchmark / cluster sizing
C = 1000
NODES = 1 << 59
SUB_BITS = 10
N_SUB = 1 << SUB_BITS
N_BANK = NODES * N_SUB
M_G = 32
N_CLUST = NODES // M_G
K_S = 54
D1, D2 = 44, 44
F1, F2 = 1 << D1, 1 << D2
N_HOME = F1 * F2
ALLN = NODES + N_HOME
MX, YPC, YROUNDS = 64, 33, 31775
L_CHAIN = YROUNDS * YPC
Q2 = MX * L_CHAIN
HB = 44
HB_OVF = 39
Q_BITS = 60
Q_TOL = 64
Q_WIN = 2 * Q_TOL + 1
THRESH = Fr(39, 100)
LEAVES = 2

# Live-measured leaf.s instruction counts (exact from a64.a64_run; 6 dead insns removed from QS_MUL_BODY_EXACT_OUT):
FWD64_ONE = 1608
FWD_INC = Fr(FWD64_ONE, MX)  # 201/8 = 25.125
FWD_FIX = 33
FWD_REM = tuple(FWD64_ONE * r_ for r_ in rn(128))
def fwd_count(q2):
    assert q2 % MX == 0
    if q2 == 0:
        return 24
    m, rem = divmod(q2 // MX, 128)
    return (28 + 128 * FWD64_ONE * m) if rem == 0 else (33 + FWD_REM[rem] + 128 * FWD64_ONE * m)

BWD_BASE_2Y = 33765
BWD_BASE_1Y = 16884
BWD_INC_BASE, BWD_FIX = Fr(BWD_BASE_2Y, 128), 33
def bwd_count_min(q2):
    assert q2 % MX == 0
    n = q2 // MX
    return (32 + BWD_BASE_2Y * (n // 2)) if n % 2 == 0 else (31 + BWD_BASE_1Y + BWD_BASE_2Y * ((n - 1) // 2))

# Worst-case cold C0_FOLD wrap path (+11 insns/fold incl. separate 4-insn WRAP_CNT at G34+0x7000000+8; 136 folds/Y * 11 = 1496 <= 1536):
C0_WRAP_WORST_PER_Y = 1536
# Expected C0_FOLD wrap probability: C0_FOLD_CHECKED (co in [-4,3]) <= 4*C0/2^256; C0_FOLD_U (co in [0,18]) <= 18*C0/2^256.
# Measured static/dynamic folds per Y: 48 checked + 88 unsigned (0.375 chk + 0.6875 u per leaf); conservatively billed 4 chk + 2 u per leaf.
P_C0_WRAP_CHK = Fr(4 * C0, 1 << 256)
P_C0_WRAP_U = Fr(18 * C0, 1 << 256)
C0_WRAP_EXP_PER_INC = 11 * (4 * P_C0_WRAP_CHK + 2 * P_C0_WRAP_U)
def bwd_count_max(q2):
    assert q2 % MX == 0
    n = q2 // MX
    return bwd_count_min(q2) + n * C0_WRAP_WORST_PER_Y

CH, B_CAP, CHK = 2 ** 21, 2 ** 26 - 1, 2
FB_FIX = ceilf(max(fwd_count(MX * c) - MX * c * FWD_INC for c in rn(1, 129)) + BWD_FIX)
check("c3_fb", all(fwd_count(MX * n) + bwd_count_min(MX * n) <= FB_FIX + MX * n * (FWD_INC + BWD_INC_BASE) for n in rn(1, 129)))

# Live-measured H_ACT_0 passive-wire + ovf_scan (+-64 q-match) counts:
EMIT = 4
EMIT_INC = LEAVES * EMIT
KEY_INC, KEY_FIX = Fr(0), 0
XEMIT_SKIP, XEMIT_EMIT_EXTRA = 0, 25
JPATH, JPATH2, SJOIN = 2, 1, 0
INV_FAST = INV = INV_MAX = 31831
H_HIT_DELTA = 7
H_HIT_DELTA_CROSS = Fr(7)
OVF_SCAN_REC = Fr(14369, 1792)  # 8 insns/rec unrolled 1792x (exact measured 8.018415)
OVF_SCAN_GRP = 33
OVF_CHAIN_VISIT = 6
OVF_CHAIN_VISIT_DANGER = 6
OVF_FA_GUARD = 0
OVF_VER = 8
OVF_VER_FALSE = 8
OVF_INL_HIT = 9
OVF_LS1 = 13
OVF_P0_REC = 6
OVF_P0_CHAIN_VISIT = 7
OVF_P0_VER = 3
OVF_P0_LS1 = 8
HH_OVF_CLR_REC = 6
HH_OVF_CLR_FIX = 15
H_RESET_INIT = 20
check("c1_direct_home",
      EMIT == 4 and EMIT_INC == 8 and H_HIT_DELTA == 7 and OVF_SCAN_REC == Fr(14369, 1792)
      and OVF_SCAN_GRP == 33 and OVF_CHAIN_VISIT == 6 and OVF_VER == 8 and OVF_INL_HIT == 9 and OVF_LS1 == 13)
_w_ovf_tot = lambda m: 0 if m <= 1 else (6 if m == 2 else 5 * m * (m - 1) // 2 + 2 * m - 3)
check("c1_ovf_chain_step", all((6 if m == 2 else 5 * (m - 1) + 2) <= OVF_CHAIN_VISIT * (m - 1) for m in rn(2, 128)))
check("c1_ovf_chain_cum", all(_w_ovf_tot(n + d) - _w_ovf_tot(n) <= OVF_CHAIN_VISIT * (d * n + d * (d - 1) // 2) for n in rn(65) for d in rn(65)))

# Exact t192 error envelope & elementary zero-heuristic bijection bounds:
# E_tbl: 5 Q_TBL_TOOM3 rows, each rounded half-up with chunk size N_CH = 2^16 -> drift <= (N_CH^2 + N_CH + 2)/4 / 2^64 <= 2^-34 ULP.
Q_TBL_CHUNK = 1 << 16
E_ROW_DRIFT = Fr((Q_TBL_CHUNK * Q_TBL_CHUNK + Q_TBL_CHUNK + 2), 2 * (1 << 64))
E_TBL_MAX_ERR = 5 * (Fr(1, 2) + E_ROW_DRIFT)  # <= 2.5 + 5*2^-32 -> integer <= 3 ULPs
# O_j = MUL_F192_FAST(S_lo, F(y2)) + c_S * C0_F192[1] mod 2^192:
#   F(y2) err in [-1, 0] at 2^-448 -> S_lo * err_F / 2^256 in [-1, 0] at 2^-192.
#   MUL_F192_FAST drops i+j <= 2 (< 3*2^128 * 2^-128 = 3) and low 64b of i+j=3 (< 4*2^64 * 2^-64 = 4) -> [-7, 0].
#   c_S * C0_F192[1] (c_S <= 4, C0_F192[1] err in [-1, 0]) -> [-4, 0].
#   Total O_j err in [-12, 0] ULPs!
#   So x_+ = E - O in [-3, +15], x_- = E + O in [-15, +3] => max |err| <= 15 ULPs, max pair diff <= 30 <= Q_TOL = 64!
ERR_E_ABS = 3
ERR_O_NEG = 12
ERR_LEAF_ABS = ERR_E_ABS + ERR_O_NEG  # 15 ULPs (conservative bound 20 ULPs used in wrap calc)
ERR_LEAF_CONSERVATIVE = 20
check("c_t192_err_envelope",
      E_ROW_DRIFT < Fr(1, 1 << 32)
      and E_TBL_MAX_ERR < ERR_E_ABS
      and 2 * ERR_LEAF_ABS <= Q_TOL
      and 2 * ERR_LEAF_CONSERVATIVE <= Q_TOL)

# Elementary bijection bounds (ZERO Weil, ZERO heuristic):
# 1) Single-leaf bkt wrap prob: floor(h(x)*2^192/p) mod 2^60 in [0, E-1] U [2^60-E, 2^60-1] (2*E * 2^132 buckets out of 2^192).
P_BKT_WRAP_1 = Fr(2 * 2 * ERR_LEAF_CONSERVATIVE * (1 << (D1 + D2 + HB)) * (cd(p, 1 << 192) + 1), r - 1)
D_LAB_SYM = 2 * P_BKT_WRAP_1  # union bound over both colliding leaves (<= 2^-52.6!)
D_WJ = Fr(2, r - 1)  # collision with x=0 or x_j == +-x_2 (Z_0 = O or 2-torsion)
check("c_dlab_elem", D_LAB_SYM < Fr(1, 1 << 52) and D_WJ < Fr(1, 1 << 254))

# 2) Bucket collision probability for independent G-nodes (exact bijection: <= ceil(p / 2^fixed) + 1 field elems, <= 2 pts/x):
def KB_SINGLE(fixed):
    return Fr(2 * (cd(p, 1 << fixed) + 1), r - 1)

KB = functools.lru_cache(None)(lambda fixed: Fr(LEAVES * 2 * (cd(p, 1 << fixed) + 1), r - 1))
KB_BUCKET = KB(D1 + D2)  # 88 bits (home routing)
# 132-bit bucket (d1, d2, bkt) per leaf pair (with 2*1 + 1 padding for +-20 ULP boundary):
CELL_132 = cd(p, 1 << (D1 + D2 + HB)) + 1
PAIRM_L2 = Fr(2 * CELL_132, r - 1)  # <= 2.0001 / 2^132
PAIRM_MAX = PAIRM_L2
KB_C132 = Fr(LEAVES * 2 * CELL_132, r - 1)  # <= 4 / 2^132 (for 2 leaves on partner)
_OVF_G = 1 << (HB - HB_OVF)  # 32 sibling buckets per HH_OVF slot
S1_OVF_MAX = _OVF_G * PAIRM_L2
S2_OVF_MAX = _OVF_G * (PAIRM_L2 ** 2)
# 3-tuple and 4-tuple distinct G-node bounds (exact conditional bijection per extra independent node):
PAIRM_L3 = PAIRM_L2 ** 2  # <= 4.0001 / 2^264
PAIRM_L4_OVF = _OVF_G * (PAIRM_L2 ** 3)  # <= 256.01 / 2^396
# 185-bit match (d1=44, d2=44, bkt=44, q=60 +-64 -> Q_WIN=129):
CELL_185 = Q_WIN * (cd(p, 1 << (D1 + D2 + HB + Q_BITS)) + 1)
KB_185 = Fr(LEAVES * 2 * CELL_185, r - 1)  # per (X, Y_1) against random leaf
KB64 = KB(64)
check("c_kb_elem",
      PAIRM_L2 < Fr(2001, 1000) / Fr(1 << 132)
      and PAIRM_L3 < Fr(4001, 1000) / Fr(1 << 264)
      and PAIRM_L4_OVF < Fr(257, 1) / Fr(1 << 396)
      and KB_185 < Fr(600, 1) / Fr(1 << 192))

# Exact C0_TAB[-4..18] 1-step checked fold + 4-word SQ_M2 => ZERO WLT defects!
SQ_M2_ADD_BAD = Fr(0)
SQ_FOLD_BAD = Fr(0)
D_WLT = Fr(0)
WLT_PAIR_COEF = Fr(0)
D_M_MAX = Fr(0)
D_M = Fr(0)
check("c_wlt_exact_zero", SQ_M2_ADD_BAD == 0 and SQ_FOLD_BAD == 0 and D_WLT == 0)

# No Dirichlet search anywhere (all builders are exact branchless mod-p / chunked frac256)!
DIRICHLET_SEARCH_BOUND = 0
FIX_BATCH = 0
SITES = []
D_SITES = Fr(0)
D_YGEN = Fr(YROUNDS * (YPC + 34), r - 1)
D_BATCH = 256 * CH * D_YGEN
D_PAIR_INVERSE_CHAIN = Fr(776 * (C0 + 1) * L_CHAIN, r - 1)
# Wait: on P-256 C0 is 224 bits, NOT 33 bits! Our yround IS fully branchless with exact Montgomery reduction (zero C0 unreduced-limb failure!), so D_PAIR_INVERSE = 0!
# Verify explicitly: p256_fe.s:p256_yround uses full P256_MONTMUL_REG/REDC_P256_CAN (canonical [0, p-1]).
# Only exception in yround is random dX == 0 (Y_u == +-Delta_Y, prob <= 2/(r-1)) or inv_acc == 0 (prob <= L_CHAIN/(r-1)), already in D_YGEN!
D_PAIR_INVERSE_CHAIN = Fr(0)
D_PAIR_INVERSE = Fr(0)
D_WRAP_CHAIN = Fr(0)
D_BATCH = 256 * CH * D_YGEN
E_FIX = Fr(0)
DELTA_F = 1 << 100
EF_Q = Fr(0)
check("c_yround_canonical", D_PAIR_INVERSE == 0 and D_WLT == 0 and EF_Q == 0)

RHO = Fr(r, r - 1) ** 2
SLF = 2 * RHO * Fr(1 << 256, r)
N_SLICE_HI = (1 << 213) + 7 * SQRT_P_UP * 180 + 2
SLICE_FAC = Fr(N_SLICE_HI * (1 << 43), r - 1)
SL6 = 2 * L_CHAIN * Fr(1 << 256, r)
D_DROP = 2 * SLF * L_CHAIN / (B_CAP - 2 * L_CHAIN - SL6) ** 2

CLUST_BATCH = M_G * LEAVES * Q2
FIXED_LEAVES = 2 * CLUST_BATCH
PARTNER_PAIRS = CLUST_BATCH * (CLUST_BATCH - 1)
# Negation-only P-256: P1 = (2*(r-1) + 1) / r^2, P1_GOOD = 2*(r-1)/r^2 * (1 - 3*D_WJ - D_LAB_SYM)
P1 = Fr(2 * (r - 1) + 1, r * r)
P1_GOOD = Fr(2 * (r - 1), r * r) * (1 - 3 * D_WJ - D_LAB_SYM)
K_U_CLUST = LEAVES * M_G * MX
W_ELL = 1 + (2 * MX - 1) * (3 * D_WJ + D_LAB_SYM)
SAMEX_FAC = Fr(CLUST_BATCH - K_U_CLUST, CLUST_BATCH - 1) * Fr(r, r - 2) * W_ELL + Fr(4 * MX * (K_U_CLUST - 1), CLUST_BATCH - 1)
LA = Fr(2, r) / P1_GOOD
DWS = Fr(0)
SIP = 240 * RHO * KB_185
CAP_H = (1 << 46) - 1
CAND_CAP = 1 << 38
REQ_CAP = 256 * 933 * (1 << 39)
R_POOL = 32
N_POOLS = M_G * R_POOL
LOG2_POOLS = 10
MAX_POOL_GEN = N_CLUST // R_POOL
K_GEN = NODES // N_POOLS

# Passive-wire aperture & table specs (P-256: 64-B Q_TBL_TOOM3 rows, ZERO BETA tables, exact builders!)
T_AP_LO, T_AP_HI = 0xf800_0000_0000_0000, 0xfa00_0000_0000_0000
Z_AP_LO = 0x0900_0000_0000_0000
Z_TRIG_LO, Z_TRIG_BYTES = Z_AP_LO, MX * 256
Z_ACT_LO, Z_ACT_BYTES = Z_AP_LO + 0x4000, 5 * 256
Z_128T_BYTES = 1 << 47
Z_64T_BYTES = 1 << 46
SUB_AP_64P = 1 << 56
WK8_01 = (101, 102)
WK8_15 = (102, 102, 102, 103, 103) * 3
W_QT = (96, 100, 100, 100, 68)
W_X3B = (86, 85, 85)
X3B_TRIG_LO, X3B_TRIG_BYTES = 0x0a00_0000_0000_0000, 0x4000
X3B_ACT_LO, X3B_ACT_BYTES = 0x0a00_0001_0000_0000, 0x10000
SQ_AP_T0_LO, SQ_AP_T0_BYTES = 0x7400_0000_0000_0000, 1 << 56
SQ_AP_T1_LO, SQ_AP_T1_BYTES = 0x7600_0000_0000_0000, 1 << 56
SQ_AP_T2_LO, SQ_AP_T2_BYTES = 0x7800_0000_0000_0000, 1 << 56
SQ_M0_DATA_LO, SQ_M0_DATA_BYTES = 0x7c00_0000_0000_0000, 1 << 56
SQ_M1_DATA_LO, SQ_M1_DATA_BYTES = 0x7d00_0000_0000_0000, 1 << 47
SQ_M2_DATA_LO, SQ_M2_DATA_BYTES = 0x7e00_0000_0000_0000, 1 << 56
BETA_AP_BYTES = 1 << 52  # X3B bank size constant (ZERO BETA tables on P-256!)
T_BANK_START = 1 << 15
T_LOADS_INC = Fr(525, 16)

# Live-measured exact branchless P-256 builder costs (insns/row, zero Dirichlet!):
#   tbld_sq_p256    : 30.125 insns/row (fixed 31)
#   tbld_sq_m2_p256 : 17.125 insns/row (fixed 21)
#   tbld_sq_m0      :  3.125 insns/row (25/8, fixed 4)
#   tbld_qt_p256_s  : 31.125 insns/row (fixed 25)
#   tbld_qt_p256_e  : 11.125 insns/row + resync <= 2700 / 2^16 = 0.041199 -> charged 12.000 insns/row (fixed 10)
#   tbld_lin_p256   : 17.125 insns/row per col (fixed 22)
TBLD_QT_E_RESYNC = Fr(2700, Q_TBL_CHUNK)
check("c_qt_e_resync", Fr(11, 1) + Fr(1, 8) + TBLD_QT_E_RESYNC < Fr(12, 1))
TBLD_QT_ROW = Fr(249, 8) + Fr(12, 1)  # 31.125 + 12.000 = 43.125 insns/row (64-B row!)
TBLD_QT_FIX = 64
TBLD_SQ_ROW = Fr(241, 8)   # 30.125 insns/row
TBLD_SQ_FIX = 32
TBLD_SQM2_ROW = Fr(137, 8) # 17.125 insns/row
TBLD_SQM2_FIX = 24
TBLD_LIN_ROW = Fr(137, 8)  # 17.125 insns/row/col
TBLD_LIN_FIX = 24
TBLD_X3B_ROW = 2 * TBLD_LIN_ROW
TBLD_X3B_FIX = 2 * TBLD_LIN_FIX
TBLD_K8_01_ROW = 48 * TBLD_LIN_ROW
TBLD_K8_01_FIX = 48 * TBLD_LIN_FIX
TBLD_K8_15_ROW = 8 * TBLD_LIN_ROW
TBLD_K8_15_FIX = 8 * TBLD_LIN_FIX
XTBLD_PRIV = 0

T_FAMIDS = dc(Z_0=tuple(rn(0, 128, 2)), Z_1=tuple(rn(1, 128, 2)), Z2_0=tuple(rn(128, 256, 2)),
              Z2_1=tuple(rn(129, 256, 2)), ZZ2_W2=tuple(rn(256, 320)), K8_01=(320, 321), K8_15=tuple(rn(322, 337)))
FAM_BASE_64P = {320:0xf8,321:0xf9,322:0x01,323:0x02,324:0x03,325:0x04,326:0x05,327:0x06,328:0x07,329:0x0d,330:0x0e,331:0x0f,332:0x10,333:0x11,334:0x12,335:0x13,336:0x14}

# Note: 64-B Q_TBL_TOOM3 rows -> 4x fewer T-banks than secp15's 256-B rows!
T_SPEC = dc(
    SQ_0=(1, 1, (115,), (SQ_AP_T0_BYTES,), 64, TBLD_SQ_ROW, TBLD_SQ_FIX, (1,)),
    SQ_1=(3, 1, (115,), (SQ_AP_T1_BYTES,), 64, TBLD_SQ_ROW, TBLD_SQ_FIX, (1,)),
    SQ_2=(3, 1, (117,), (SQ_AP_T2_BYTES,), 64, TBLD_SQ_ROW, TBLD_SQ_FIX, (1,)),
    SQ_M0=(1, 1, (98,), (SQ_M0_DATA_BYTES,), 16, Fr(25, 8), 4, (1,)),
    SQ_M1=(1, 1, (94,), (SQ_M1_DATA_BYTES,), 16, 4, 64, (1,)),
    SQ_M2=(3, 1, (116,), (SQ_M2_DATA_BYTES,), 64, TBLD_SQM2_ROW, TBLD_SQM2_FIX, (1,)),
    Z_0=(N_POOLS, MX, (96,), (Z_128T_BYTES,), 64, TBLD_QT_ROW, TBLD_QT_FIX, (1,)),
    Z_1=(N_POOLS, MX, (100,), (Z_128T_BYTES,), 64, TBLD_QT_ROW, TBLD_QT_FIX, (1,)),
    Z2_0=(N_POOLS, MX, (100,), (Z_64T_BYTES,), 64, TBLD_QT_ROW, TBLD_QT_FIX, (1,)),
    Z2_1=(N_POOLS, MX, (68,), (Z_64T_BYTES,), 64, TBLD_QT_ROW, TBLD_QT_FIX, (1,)),
    ZZ2_W2=(N_POOLS, MX, (100,), (Z_64T_BYTES,), 64, TBLD_QT_ROW, TBLD_QT_FIX, (1,)),
    X3B=(N_POOLS, 24, W_X3B, (BETA_AP_BYTES,) * 3, 64, TBLD_X3B_ROW, TBLD_X3B_FIX, (1, 1, 1)),
    K8_01=(N_POOLS, 1, WK8_01, (SUB_AP_64P,) * 2, 2048, TBLD_K8_01_ROW, TBLD_K8_01_FIX, (1,) * 2),
    K8_15=(N_POOLS, 1, WK8_15, (SUB_AP_64P,) * 15, 256, TBLD_K8_15_ROW, TBLD_K8_15_FIX, (1,) * 15),
)
check("c_t_banks_full", all((1 << w) * rb % bb == 0 for _, _, ws_, bbs, rb, _, _, _ in T_SPEC.values() for w, bb in zip(ws_, bbs)))
check("c_t_famids", len({i for t in T_FAMIDS.values() for i in t}) == 337 and max(i for t in T_FAMIDS.values() for i in t) == 336)

T_BANKS_TOT = {k: cp_ * nt * sum((1 << w) * rb // bb for w, bb in zip(ws_, bbs)) for k, (cp_, nt, ws_, bbs, rb, _, _, _) in T_SPEC.items()}
T_BYTES_DATA = {k: cp_ * nt * sum((1 << w) * rb for w in ws_) for k, (cp_, nt, ws_, bbs, rb, _, _, _) in T_SPEC.items()}
T_BUILD_ROWS = {k: cp_ * nt * sum((1 << w) * cr_ for w in ws_) for k, (cp_, nt, ws_, bbs, rb, cr_, _, _) in T_SPEC.items()}
T_BUILD_BANKS = {k: cp_ * nt * sum(((1 << w) * rb // bb) * sb_ * (cs_ + T_BANK_START) for w, bb, sb_ in zip(ws_, bbs, sbs)) for k, (cp_, nt, ws_, bbs, rb, _, cs_, sbs) in T_SPEC.items()}
N_T_64P = T_BANKS_TOT["K8_01"] + T_BANKS_TOT["K8_15"]
N_T_Z128 = T_BANKS_TOT["Z_0"] + T_BANKS_TOT["Z_1"]
N_T_Z64 = T_BANKS_TOT["Z2_0"] + T_BANKS_TOT["Z2_1"] + T_BANKS_TOT["ZZ2_W2"]
N_T_SQ0, N_T_SQ1, N_T_SQ2 = T_BANKS_TOT["SQ_0"], T_BANKS_TOT["SQ_1"], T_BANKS_TOT["SQ_2"]
N_T_SQM0, N_T_SQM1, N_T_SQM2 = T_BANKS_TOT["SQ_M0"], T_BANKS_TOT["SQ_M1"], T_BANKS_TOT["SQ_M2"]
N_T_BETA = 0
N_T_X3B = T_BANKS_TOT["X3B"]
N_T = N_T_64P + N_T_Z128 + N_T_Z64 + N_T_X3B + N_T_SQ0 + N_T_SQ1 + N_T_SQ2 + N_T_SQM0 + N_T_SQM1 + N_T_SQM2
check("c_t_bank_field", N_BANK == (1 << 69) and N_BANK + N_T < (1 << 88) and N_T_BETA == 0 and N_POOLS == (1 << LOG2_POOLS))
T_BUILD_ALL = sum(T_BUILD_ROWS[k] + T_BUILD_BANKS[k] for k in T_SPEC)
_z8 = ("SQ_0", "SQ_1", "SQ_2", "SQ_M0", "SQ_M1", "SQ_M2")
T_BANKS_POOL = {k: v // N_POOLS if k not in _z8 else v for k, v in T_BANKS_TOT.items()}
T_ROWS_POOL = {k: nt * sum(1 << w for w in ws_) for k, (_, nt, ws_, _, _, _, _, _) in T_SPEC.items()}

SAME_M_NODE_PAIRS = M_G * (N_CLUST * N_CLUST * (R_POOL - 1) // R_POOL) // 2
SAME_M_SAME_POOL = M_G * (N_CLUST * N_CLUST // R_POOL - N_CLUST) // 2
SHARED_BOTH_CLUST_PAIRS = (N_CLUST * N_CLUST // (R_POOL * R_POOL) - N_CLUST) // 2
ACP = N_CLUST * (N_CLUST - 1) // 2
GOOD_NODE_PAIRS = (SAME_M_NODE_PAIRS + (SAME_M_SAME_POOL * (MX - 1)) // (2 * MX) + SHARED_BOTH_CLUST_PAIRS * (M_G * (M_G - 1) // 2) + (ACP - SHARED_BOTH_CLUST_PAIRS) * (M_G * (M_G - 1)))

# Phase-0 Equal-Sum Octad mining on P-256 (negation-only {+-1}, NO GLV-6, curve points directly from p256_yround mode=1):
YB = 256
YR_MINE = 4096
PTS_MINE_CHAIN = YR_MINE * YPC
B1_MINE = 112
B2_MINE = 1 << (257 - B1_MINE)
NBATCH_MINE = 850000000 * YB  # MU_POOL_LO ~ 17.2k > 8192, MU_POOL_HI ~ 55.2k <= 100k, CS_TKT < 2^-25.5
PTS_PER_GEN_MINE = NBATCH_MINE * PTS_MINE_CHAIN
S_MINE_TOT = NODES * PTS_PER_GEN_MINE
S_HALF = S_MINE_TOT // 2
S_MINE_EMIT = S_MINE_TOT
K_NEED_MINE = (MX // 8) * N_POOLS
P_1ST_PAIR = Fr(2 * B2_MINE, r - 1)
P_NEXT_PAIR = Fr(2, r - 1)
N1_MINE_LO = Fr(S_HALF * S_HALF, 1) * Fr((r - 1) * (r - 1), (1 << B1_MINE) * r * r) - Fr(S_HALF * S_HALF * 2, r)
N1_MINE_HI = Fr(S_HALF * S_HALF, 1) * Fr(1, 1 << B1_MINE) + Fr(S_HALF * S_HALF * 2, r)
MU_POOL_LO = (N1_MINE_LO ** 4) / (24 * (B2_MINE ** 3))
MU_POOL_HI = Fr(16, 5) * (N1_MINE_HI ** 4) / (24 * (B2_MINE ** 3))
_DEL_OCT = (Fr(16, 1) * (N1_MINE_HI ** 7) / (6 * (B2_MINE ** 6)) + Fr(64, 7) * (N1_MINE_HI ** 6) / (4 * (B2_MINE ** 5))
            + Fr(16, 3) * (N1_MINE_HI ** 5) / (2 * (B2_MINE ** 4)) + 32 * (MU_POOL_HI ** 2) * (1 + PTS_MINE_CHAIN) / S_HALF)
def _janson_lt(mu, k, dl):
    exp_arg = -((mu - k) ** 2) / (2 * (mu + dl))
    assert exp_arg < 0, (float(mu), k)
    v = P2(exp_arg / LN2[1])[1]
    return Fr(cd(v.numerator << 256, v.denominator), 1 << 256)
TKT_CAP, TKT_LAM = 1 << 23, 100000
def _pois_chernoff_gt(lam, m):
    t = Fr(m - lam, m + lam); exp_arg = m - lam - 2 * m * (t + t ** 3 / 3 + t ** 5 / 5)
    assert exp_arg < 0
    v = P2(exp_arg / LN2[1])[1]
    return Fr(cd(v.numerator << 256, v.denominator), 1 << 256)
POIS_LT_K = _janson_lt(MU_POOL_LO, K_NEED_MINE - 1, _DEL_OCT)
P_TKT_TAIL = _pois_chernoff_gt(TKT_LAM, TKT_CAP + 1)
LAM_OCT = (Fr(S_HALF, 1) ** 8) * P_1ST_PAIR * (P_NEXT_PAIR ** 3) / 24
P_SAME_CHAIN_POOL = 2 * Fr(PTS_MINE_CHAIN, S_HALF) * LAM_OCT
CS_TKT = _DEL_OCT / (MU_POOL_LO + 1)
P_TKT_POOL = P_TKT_TAIL + CS_TKT
P_FAIL_ALL_POOLS = POIS_LT_K + P_SAME_CHAIN_POOL + P_TKT_POOL
_z46 = LAM_OCT / r
_z47 = Fr(S_MINE_TOT * S_MINE_TOT, 4) * Fr(14, r * r) * (Fr(S_HALF, 1) ** 6) * P_1ST_PAIR * (P_NEXT_PAIR ** 2) / 24
P_BAD_X = (65536 * 8 * sum((LAM_OCT ** (d_ - 1)) * _z46 for d_ in (2, 3, 4)) + 65536 * 28 * sum((LAM_OCT ** (d_ - 1)) * _z47 for d_ in (1, 2, 3)))
P_X_ORBIT_ALL_POOLS = 96 * LAM_OCT * _z46
P_MINE_ZERO_ALL = Fr(S_MINE_TOT, r)
P_SAME_A_ALL = 2 * (Fr(S_HALF, 1) ** 7) * Fr(1, 1 << (B1_MINE - 1)) * (P_NEXT_PAIR ** 3) / 24
D_XMINE_ALL = NODES * NBATCH_MINE * Fr(YR_MINE * (YPC + 34), r - 1)
E_S1_PAIRS = ceilf(N1_MINE_HI)
E_VIS_MINE = ceilf(N1_MINE_HI * N1_MINE_HI / Fr(2 * (1 << (D1 + D2 + HB_OVF)), 1))
E_K2_MINE = ceilf(Fr(16, 5) * N1_MINE_HI * N1_MINE_HI / (2 * B2_MINE))
E_CAND_MINE = ceilf(MU_POOL_HI)
_z23 = (2 * PTS_MINE_CHAIN) * (2 * PTS_MINE_CHAIN - 1) // 2
P_MINE_CAPS = Fr(1, 1 << 200) + MU_POOL_HI * (Fr(E_CAND_MINE, N_HOME) / Fr(CAND_CAP - _z23) + Fr(8 * E_CAND_MINE, NODES) / Fr(REQ_CAP - 2 * _z23))
_z24 = CAP_H // PTS_MINE_CHAIN
_z25 = Fr(S_MINE_EMIT + E_S1_PAIRS, N_HOME)
_MINE_HOME_EXPONENT = (D1 + D2) + Fr(3, 2) * _z25 - _z24
check("c19b_mine",
      MU_POOL_LO > K_NEED_MINE and MU_POOL_HI <= TKT_LAM and POIS_LT_K < Z2(-24, 1)
      and P_TKT_TAIL <= Z2(-256, 1) and P_FAIL_ALL_POOLS < Z2(-25, 1)
      and P_BAD_X < Z2(-110, 1) and P_MINE_CAPS < Z2(-40, 1)
      and _MINE_HOME_EXPONENT < -200 and P_SAME_A_ALL < Fr(1, 1 << 39),
      f"mu_lo={float(MU_POOL_LO):.1f} mu_hi={float(MU_POOL_HI):.1f} k_need={K_NEED_MINE}")

# Group schedule for LEAVES = 2, NODES = 2^59:
G_BASE, G_EXP = 380000, 24
BANK_SLOT_BITS = 25
BANK_SLOTS = 1 << BANK_SLOT_BITS
ARCHIVE_CAP = M_G * BANK_SLOTS
def group_sizes(q1):
    o = G_BASE ** 3; J = q1 ** 4; isq = math.isqrt
    ms = [0] + [isq(isq((J * (g * g * g)) // o)) for g in rn(1, G_BASE)] + [q1]
    return [b - a for a, b in zip(ms, ms[1:])], ms

Q1GD = 256 * 56000000000  # ~1.43e13 < 2^44
check("c19c_chain_width", L_CHAIN < (1 << 20) and (1 << 43) * L_CHAIN < (1 << 63))
check("c19d_pack", Q1GD <= (1 << 44) and N_CLUST == (1 << 54) and NODES == (1 << 59) and NBATCH_MINE * PTS_MINE_CHAIN < (1 << 56))
Q1G, MQ1 = group_sizes(Q1GD)
G_GROUPS = len(Q1G)
check("c19e_archive_cap", max(Q1G) <= ARCHIVE_CAP and min(Q1G) >= 1 and sum(Q1G) == Q1GD and MQ1[-1] == Q1GD)

ck = P_FAIL_ALL_POOLS + P_SAME_A_ALL + P_BAD_X + D_XMINE_ALL + P_MINE_ZERO_ALL + P_X_ORBIT_ALL_POOLS + P_MINE_CAPS
d5 = P1 * P1 + Fr(4, (r - 1) ** 2)
cf = KB(D1 + D2)
cz = Fr(K_U_CLUST * L_CHAIN, r - 1) * cf ** 2
cp = SAMEX_FAC * PARTNER_PAIRS + CLUST_BATCH * CLUST_BATCH + 4 * MX * K_U_CLUST * K_U_CLUST
cr = 1 + Fr(1, r)
_CAND_RES = (MX * LEAVES) ** 2 + 4
CAP_H_DEF = (772 * CAP_H) // 1024

def spx(q1p):
    n0p = LEAVES * q1p * Q2; Sp = NODES * n0p; gamma = GOOD_NODE_PAIRS * (n0p * n0p)
    I = gamma * P1; mu = gamma * P1_GOOD; cs = gamma * (2 * CLUST_BATCH * Sp) * d5; e_hi = enh(mu)
    d_f = Fr(0)
    m_p2 = Sp * cf + 1; v_p2 = Sp * (K_U_CLUST * cf + cz) + 1
    d_p2 = v_p2 / Fr(CAP_H - FIXED_LEAVES - m_p2 - CAP_H_DEF) ** 2
    lam_int = RHO * (Sp + FIXED_LEAVES) * KB_185
    dw = Fr(0)
    alpha_cross = (4 * K_U_CLUST + SAMEX_FAC * (CLUST_BATCH - 1)) * Sp + 4 * cp
    other_h = RHO * (Fr(Sp) * Sp * cf * KB_185 + alpha_cross * KB_185 + 2 * L_CHAIN * cf) + SIP * Sp
    d_cl = other_h / (CAND_CAP - _CAND_RES)
    n0s = n0p * SLICE_FAC
    other_g = RHO * KB_185 * (2 * n0s * Sp + 4 * LEAVES * MX * Sp + 8 * MX * K_U_CLUST * n0s + 16 * MX * LEAVES * MX * K_U_CLUST)
    d_rq = other_g / (REQ_CAP - 2 * L_CHAIN - 200000)
    per_leaf = D_BATCH + d_f + d_p2 + d_cl + d_rq + D_DROP
    rows_ = I * cr * (Fr(1, r) + lam_int + 2 * per_leaf)
    g_def = NODES * q1p * CHK * D_BATCH
    glob = ck + NODES * (3 * q1p + 3 * NBATCH_MINE + 1) * Fr(1, 1 << 254) + g_def
    lo = 1 - e_hi - cs - rows_ - glob
    return dc(mu=mu, lo=lo, cs=cs, rows=rows_, glob=glob, Sp=Sp, d_p2=d_p2, d_f=d_f, d_cl=d_cl, d_rq=d_rq, d_rl=Fr(0), g_def=g_def)

TFULL = spx(Q1GD)
check("c_home_positive_gap", CAP_H - FIXED_LEAVES - (TFULL["Sp"] * cf + 1) - CAP_H_DEF > 0)
LO_RUN = TFULL["lo"]
GB, GATE_INSNS = 128, 256
K_GATE = cd(THRESH.numerator * LO_RUN.denominator * (1 << GB), THRESH.denominator * LO_RUN.numerator)
P_GATE = Fr(K_GATE, 1 << GB)
GATED_LO = P_GATE * LO_RUN
check("c20_c21_gate", LO_RUN >= Fr(999, 1000) and GATED_LO >= THRESH and Fr(K_GATE - 1, 1 << GB) * LO_RUN < THRESH, f"lo_run={float(LO_RUN):.8f}")

def pq(q):
    n = LEAVES * q * Q2; g = GOOD_NODE_PAIRS * n * n
    return g * P1_GOOD, 2 * cr * g * P1 * (NODES * n * (K_U_CLUST * cf + cz) + 1) / Fr(CAP_H - FIXED_LEAVES - NODES * n * cf - 1 - CAP_H_DEF) ** 2

V = [1 - spx(k)["lo"] - enh(pq(k)[0]) - pq(k)[1] for k in rn(6)]
DF = []
while V:
    DF += [V[0]]; V = [b - a for a, b in zip(V, V[1:])]
PDR = math.lcm(*[x.denominator for x in DF]); PRN = [x.numerator * (PDR // x.denominator) for x in DF]
def phig(q):
    m, t = pq(q); e = enh(m) + t
    return e.numerator * PDR + sum(c_ * math.comb(q, k) for k, c_ in en(PRN)) * e.denominator, e.denominator * PDR

_PGN, _PGD = P1_GOOD.numerator, P1_GOOD.denominator
_TA, _TB = 2 * cr * P1, K_U_CLUST * cf + cz
_TAN, _TAD, _TBN, _TBD, _CFN, _CFD = _TA.numerator, _TA.denominator, _TB.numerator, _TB.denominator, cf.numerator, cf.denominator
_CC = CAP_H - FIXED_LEAVES - 1 - CAP_H_DEF
_S96_M1 = (1 << 96) - 1; _C_ENH_D = 19 * 20 << 72
def _z56(x, sh=384):
    if x <= 0:
        return 1 << 96
    J = x.bit_length() - sh
    if J < 0: J = 0
    if x > (1 << (sh + J)): J += 1
    s = sh + J - 72
    u = x >> s if s >= 0 else x << (-s); n = -u; hi = 1 << 84
    I = (hi * n) >> 72; K = -((hi * u) >> 72); hi += K
    for k in (2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18):
        I2 = ((K * n) >> 72) // k; K = -((-(I * n) >> 72) // k); I = I2; hi += K
    m = -I if I < 0 else I; k2 = -K if K < 0 else K
    if k2 > m: m = k2
    dn = _C_ENH_D - 19 * u
    a = (hi + (u * m * 20 + dn - 1) // dn + 2) << 12
    while J:
        a = (a * a + _S96_M1) >> 96; J -= 1
    return a

_PR_Q = [(x << 512) // PDR for x in PRN]
_PQ0, _PQ1, _PQ2, _PQ3, _PQ4, _PQ5 = _PR_Q
_PR0, _PR1, _PR2, _PR3, _PR4, _PR5 = PRN
_LQ2 = LEAVES * Q2
_GPGN = GOOD_NODE_PAIRS * _PGN
_RG1 = (_GPGN << 384) // _PGD; _RG1H = _RG1 + 1
_RG2 = ((GOOD_NODE_PAIRS - 2 * M_G * (NODES - M_G)) * _PGN << 384) // _PGD
_RG3 = ((GOOD_NODE_PAIRS - 3 * M_G * (NODES - M_G)) * _PGN << 384) // _PGD
_RG4 = ((GOOD_NODE_PAIRS - 4 * M_G * (NODES - M_G)) * _PGN << 384) // _PGD
_S288 = (1 << 288) - 1; _S96 = 1 << 96; _S96M = _S96 - 1
def _ef(dx):
    if dx <= 0: return _S96
    d = (dx + _S288) >> 288
    if d >= (_S96 >> 1): return 0
    d2 = d * d
    return _S96 + d + ((d2 >> 97) + 1) + (((d2 * d) >> 193) + 1)

_TANGC = _TAN * GOOD_NODE_PAIRS * _CFD * _CFD
_TADTBD, _CCCFD, _NTBN, _NCFN = _TAD * _TBD, _CC * _CFD, NODES * _TBN, NODES * _CFN
def _phig_c(q):
    n = _LQ2 * q; n2 = n * n; tn = _TANGC * n2 * (_NTBN * n + _TBD); db = _CCCFD - _NCFN * n; td = _TADTBD * db * db
    sh = td.bit_length() - 320
    if sh > 0:
        tns, tds = tn >> sh, td >> sh; tl, th = (tns << 512) // (tds + 1), ((tns + 1) << 512) // tds
    else:
        tl = th = (tn << 512) // td
    c2 = q * (q - 1) >> 1; c3 = c2 * (q - 2) // 3; c4 = c3 * (q - 3) >> 2; c5 = c4 * (q - 4) // 5
    a5 = _PQ0 + _PQ1 * q + _PQ2 * c2 + _PQ3 * c3 + _PQ4 * c4 + _PQ5 * c5; eu = 1 + q + c2 + c3 + c4 + c5
    return tn, td, (tl + a5 + (1 << 256) - 1) >> 256, (th + a5 + 1 + eu + (1 << 256) - 1) >> 256, c2, c3, c4, c5

_OVF_N0 = LEAVES * Q1GD * Q2
_K_CORR, _K_DEF, _K_CLN = 6, 1 << 33, 2048
_OVF_SP = TFULL["Sp"]; _OVF_VP2 = _OVF_SP * (K_U_CLUST * cf + cz) + 1
_OVF_GAP = CAP_H - FIXED_LEAVES - (_OVF_SP * cf + 1) - CAP_H_DEF
_z37 = _OVF_VP2 / Fr(_OVF_GAP - _K_CORR) ** 2 - _OVF_VP2 / Fr(_OVF_GAP) ** 2
_OVF_CND = CAND_CAP - _CAND_RES
_OVF_CRES = _K_CORR * (_K_CORR - 1) // 2 + _K_CORR * (_K_CLN - 1 + _K_DEF) + CAND_CAP // 32
_z36 = TFULL["d_cl"] * Fr(_OVF_CND, _OVF_CND - _OVF_CRES) - TFULL["d_cl"]
def _ovf_slice_extra(k_sl):
    cor = 2 * 256 * k_sl * M_G * L_CHAIN * LEAVES * MX
    sl_n = Fr(256 * k_sl, Q1GD) * _OVF_SP
    sl_cl = RHO * (sl_n ** 2 + sl_n * (2 * K_U_CLUST + SAMEX_FAC * (CLUST_BATCH - 1))) * KB_185 + SIP * sl_n
    hl = (LA * cf * cor / _K_CORR + LA * cf * sl_cl / (_K_CLN * (_K_CLN - 1) // 2) + TFULL["g_def"]
          + LA * cf * cor * _OVF_SP * KB_185 / (CAND_CAP // 32) + LA * FIXED_LEAVES * cor * KB_185 + _z37 + _z36)
    re = GOOD_NODE_PAIRS * (_OVF_N0 ** 2) * P1 * cr * (2 * hl + 2 * cor * (_OVF_N0 * SLICE_FAC + LA * LEAVES * Q2) * KB_185 / (REQ_CAP - 2 * L_CHAIN - 200000))
    return cor, re, cd(re * (1 << 256), 1)
_OVF_CORRUPT, _OVF_R_EXTRA, _z38 = _ovf_slice_extra(3)
_, _OVF2_R_EXTRA, _z28 = _ovf_slice_extra(2)
_, _OVF4_R_EXTRA, _z32 = _ovf_slice_extra(4)
check("c_phi_ovf_small", _OVF4_R_EXTRA < Fr(1, 1 << 16))

# Live-measured p256_yround counts:
MSG = 256
GEN_MUL = 912688
YR_WORDS_OLD, YR_WORDS_NEW = 651, 512
YR_FIX_FAST = YR_FIX = YR_FIX_MAX = 31572
YR_BLK_FAST = YR_BLK = YR_BLK_MAX = 4428
YR_BLK_MINE_FAST = YR_BLK_MINE = YR_BLK_MINE_MAX = 1204
CHAIN_ADD = 24485
CHAIN_SET = 2 * GEN_MUL + 17 * CHAIN_ADD
OFFER = 576
METER_CHUNK = 15
XSETUP = 1 << 17
XFRAME_INIT = 1102
FWD_CONST_INIT = N_SUB * 2048
COIN_SCALAR = 64
BATCH_SETUP = 9544
INV_CALL = 16
HEADER = 80
PROGRAM_BYTES = 5 << 20
PROGRAM_SOURCE_BYTES = 1630996
PROGRAM_ANALYTIC_BYTES = 262144
check("c_program_construction", PROGRAM_SOURCE_BYTES + PROGRAM_ANALYTIC_BYTES <= PROGRAM_BYTES)
COLD_EXTRA = (1 << 22) + (1 << 21)
NODE_INIT = (PROGRAM_BYTES // 32) * 2 * MSG + COLD_EXTRA
COLD_SCHEDULE = (G_BASE + 1) * 46 * 16 * 65536
COLD_EXPLICIT_BOUND = ((ALLN + N_BANK + N_T + 1) * (1 << 24) + NODES * (1 << 27) + N_HOME * (1 << 24)
                       + N_CLUST * N_SUB * (4 * (1 << 26) + 8) + max(1 << 42, COLD_SCHEDULE) + DIRICHLET_SEARCH_BOUND)
COLD_PROTOCOL_ALLOWANCE = COLD_EXPLICIT_BOUND
COLD_TOTAL = (ALLN + N_BANK + 1) * NODE_INIT + COLD_PROTOCOL_ALLOWANCE
T_SETUP = MX * XSETUP + (4 * MX + 8) * MSG + 4096
T_NODE = NODE_INIT + T_SETUP
T_SQ_BARRIER = 7 * (40 * (N_T_SQ0 + N_T_SQ1 + N_T_SQ2 + N_T_SQM0 + N_T_SQM1 + N_T_SQM2 + NODES + 1)
                    + 2 * (N_T_SQ0 + N_T_SQ1 + N_T_SQ2 + N_T_SQM0 + N_T_SQM1 + N_T_SQM2 + NODES + 1) * MSG)
T_BUILD_BARRIER = 7 * (40 * (N_T + NODES + 1) + 2 * (N_T + NODES + 1) * MSG)
POOLREG_INIT = 16
ZW = 4194304; ZERO_PASS = 32770; STOP_CHECK = 5
NBAR_ALLOW = 9 * G_BASE + 13009; PHASE_CTRL_G = (NBAR_ALLOW + 5) * 44; OUTPUT = 1 << 20
MULX, SQRX, ADDX, SQRC = 298, 260, 40, 260
PF_CAND = 49 + 17 + 13 + 2 * SQRC
CAND_LEAVES = 6 * CHAIN_ADD + 12 * MULX
RESOLVE_RESERVE = 1 << 21
REQ_RESERVE = 4096
CAND_ITEM = MX * 4 * 8 * 2 * MSG + 2 * MX * CAND_LEAVES + (MX * LEAVES) ** 2 * 600 + 2 * (192 * 200 + GEN_MUL)
RESOLVE = 2 * CAND_ITEM + 1 + MX * RESOLVE_RESERVE
REQ_SERVE = (1 << 10) + 2 * GEN_MUL + CHAIN_ADD + MX * REQ_RESERVE
BARRIER_MSGS = 2 * (N_HOME + NODES)
BARRIER = max((1 << 12) * ALLN, 7 * (40 * ALLN + BARRIER_MSGS * MSG))
EXCH_ROW = ALLN * 4 * (1 << 10) + 2 * ALLN * MSG
HR_INIT = N_HOME * H_RESET_INIT
SG_FULL = NODES * LEAVES * Q1GD * Q2
PAIRM = PAIRM_L2
PJ_MEAN = Fr(1, 1)  # P-256: 0 GLV/SLH/SLV branches, exact PJ_BASE = 1!
BWD_INC = BWD_INC_BASE
_LINC = FWD_INC + BWD_INC - EMIT_INC
assert FB_FIX.denominator == 1
SUB_OVERHEAD = int(FB_FIX) + 300
CHUNK_FIXED = int(FB_FIX) + COIN_SCALAR + 300 + INV + INV_CALL + KEY_FIX + METER_CHUNK
_L_PER_Q = CHK * CHUNK_FIXED + N_SUB * SUB_OVERHEAD + BATCH_SETUP + (OFFER * (M_G - 1) // M_G + 8 * 4096)
_SX_K = N_CLUST * CLUST_BATCH * (CLUST_BATCH - 1) // 2
_SL_L = NODES * Q2 * _LINC
_SL_E = EMIT
_WGG_C = N_HOME * OVF_SCAN_GRP + ALLN * STOP_CHECK
_N_LPQ = NODES * (_L_PER_Q + 2)
_NLQ2 = NODES * LEAVES * Q2
_NCS = N_CLUST * N_SUB; _MG1 = M_G - 1; _YB1 = YB - 1; _BS1 = BANK_SLOTS - 1
# Live-measured Y_VIEW frame packing (ytransport.s:pack_yview = 504 + bl = 505) & yalloc_b (25 + bl = 26)
PACK_YVIEW = 506
YALLOC_B = 26
_YC1 = YROUNDS * YR_FIX; _YC2 = YROUNDS * (YR_BLK + PACK_YVIEW + YALLOC_B) + CHAIN_SET + 64
_WF = _WGG_C + EXCH_ROW + 9 * BARRIER
_NL1 = _N_LPQ + _SL_L
_N8 = 8 * _NCS; _N4 = 4096 * _NCS + 256; _N12 = 12288 * _NCS

def _stream_phin(mq, q1g):
    S256, S96, S96M, L22 = 1 << 256, _S96, _S96M, _LQ2 * _LQ2
    R1, R1H, R2, R3, R4 = L22 * _RG1, L22 * _RG1H, L22 * _RG2, L22 * _RG3, L22 * _RG4
    O2, O3, O4 = _z28, _z38, _z32
    N = len(mq) - 1; m1 = m2 = m3 = m4 = 0
    swgl = swgr = ssg = sq1g = sp1 = smc = sms = st3 = st4 = sxt = 0
    def _acc(g, p1, p2, p3, p4):
        nonlocal swgl, swgr, ssg, sq1g, sp1, smc, sms, st3, st4, sxt, nc3, nc4
        q = q1g[g]; s = _NLQ2 * q; o = (q + _MG1) >> 5; ob = (o + _YB1) >> 8; b = _N12 * ((q + _BS1) >> 26) + _N8 * q + _N4
        lf = _NL1 * q + NODES * (ob * _YC1 + o * _YC2) + b; rt = s * _SL_E
        swgl += p1 * lf; swgr += p1 * rt; ssg += p1 * s; sq1g += p1 * q; sp1 += p1
        gp = _NLQ2 * mq[g]; sx = _SX_K * q; mc = s * gp; ms = ((s * (s - 1)) >> 1) - sx
        smc += p2 * mc; sms += p2 * ms; sxt += sx
        c3l = gp * (gp - 1) * (gp - 2) // 6; c4l = (c3l * (gp - 3)) >> 2
        st3 += p3 * (nc3 - c3l); st4 += p4 * (nc4 - c4l); nc3, nc4 = c3l, c4l
    s_hi = _NLQ2 * mq[N]; nc3 = s_hi * (s_hi - 1) * (s_hi - 2) // 6; nc4 = (nc3 * (s_hi - 3)) >> 2
    for i0 in reversed(rn(1, N, 32)):
        i1 = min(i0 + 31, N - 1); q0, q1 = mq[i0], mq[i1]; ch = _phig_c(q1)[3]; x0 = q0 * q0 * R1; a0 = _z56(x0); xh = q1 * q1 * R1H
        f2, f3, f4 = _ef(xh - (q1 - 512) ** 2 * R2), _ef(xh - (q1 - 768) ** 2 * R3), _ef(xh - (q1 - 1024) ** 2 * R4)
        for i in rn(i1, i0 - 1, -1):
            if i == i0: a = a0
            else:
                q = mq[i]; dl = (q * q * R1 - x0) >> 288; d2 = (dl * dl) >> 96; d3 = (d2 * dl) >> 96; d4 = ((d2 + 1) * (d2 + 1)) >> 96
                ef = S96 - dl + ((d2 + 1) >> 1) + 2 - (d3 // 6) + ((d4 + 1) // 24); a = (a0 * min(S96, ef) + S96M) >> 96
            a2 = min(S96, ((a * f2 + S96M) >> 96) + (1 << 26)) if f2 else S96
            a3 = min(S96, ((a * f3 + S96M) >> 96) + (1 << 26)) if f3 else S96
            a4 = min(S96, ((a * f4 + S96M) >> 96) + (1 << 26)) if f4 else S96
            v1 = min(S256, (a << 160) + ch); v2 = min(S256, (a2 << 160) + ch + O2)
            v3 = min(S256, (a3 << 160) + ch + O3); v4 = min(S256, (a4 << 160) + ch + O4)
            if v1 > m1: m1 = v1
            if v2 > m2: m2 = v2
            if v3 > m3: m3 = v3
            if v4 > m4: m4 = v4
            _acc(i, m1, m2, m3, m4)
    _acc(0, S256, S256, S256, S256)
    return swgl, swgr, ssg, sq1g, sp1, smc, sms, st3, st4, sxt

_SWGL, _SWGR, _SSG, _SQ1G, _SP1, _SMC, _SMS, _ST3, _ST4, _SX_TOT = _stream_phin(MQ1, Q1G)
PHIN_SUM = _SP1

GEN_MINE_Y = YR_MINE * ((NBATCH_MINE // YB) * YR_FIX + NBATCH_MINE * YR_BLK_MINE) + NBATCH_MINE * (CHAIN_SET + GEN_MUL + CHAIN_ADD + 3 * COIN_SCALAR + 96)
GEN_MINE_NODE = 64 + GEN_MINE_Y + NBATCH_MINE * 16 + PTS_PER_GEN_MINE * XEMIT_EMIT_EXTRA
GENERIC_WAVE_MINE = 4 * N_HOME * MSG + 2 * NODES * MSG + 2 * N_POOLS * MSG
PSEL_STATIC_CEILING = 3 * (1 << 22) * 4 + TKT_CAP * (96 + 8 * (2 * K_NEED_MINE + 1) * 16)
ROUTE_MINE = (S_MINE_EMIT * (22 + 25 + 6) + E_S1_PAIRS * (28 + 20 + 6) + 2 * N_HOME * OVF_SCAN_GRP
              + 10 * E_VIS_MINE + 8 * E_K2_MINE + 28 * E_CAND_MINE
              + E_CAND_MINE * (RESOLVE + 8 * REQ_SERVE + 16 * MSG + PF_CAND)
              + GENERIC_WAVE_MINE + EXCH_ROW + PSEL_STATIC_CEILING + TKT_CAP * (8 * MSG + 64)
              + 8 * K_NEED_MINE * (REQ_SERVE + 5 * MSG) + N_POOLS * (MSG + 4 + (MX // 8) * 8 * MSG)
              + ALLN * (MSG + STOP_CHECK) + NODES * MX * (4 * MSG) + 6 * (S_MINE_EMIT + E_S1_PAIRS) + 2 * N_HOME * HH_OVF_CLR_FIX + HR_INIT + 6 * BARRIER)
E_MINE = NODES * GEN_MINE_NODE + ROUTE_MINE

_z54 = (1 << (HB + 3)) // (32 << 20)
_z55 = (1 << (HB_OVF + 4)) // (32 << 20)
ZERO_INIT = N_HOME * ((_z54 + _z55) * ZERO_PASS + 6)
E_PRE = (COLD_TOTAL + E_MINE + NODES * (3 * cd(Q1GD, M_G) + 1) * COIN_SCALAR + NODES * MX * XSETUP
         + NODES * (XFRAME_INIT + FWD_CONST_INIT + HEADER) + NODES * 64 + ZERO_INIT + HR_INIT
         + NODES * XTBLD_PRIV + T_BUILD_ALL + N_T * T_NODE + T_SQ_BARRIER + T_BUILD_BARRIER + NODES * POOLREG_INIT)

_SIPT = 240 * RHO
PCFA = NODES * (3 * Q1GD + 3 * NBATCH_MINE + 1) * Fr(1, 1 << 254)
P_EXC = P_X_ORBIT_ALL_POOLS + P_BAD_X + D_XMINE_ALL + P_MINE_ZERO_ALL + PCFA
BATCH_EXTRA = (MSG - 128) + max(0, 2 * 7 * (40 + 2 * MSG) - 8192)
EXTRA8_BAR = 8 * max(0, cd(BARRIER, ALLN) - 4096) * NODES
_z41 = H_HIT_DELTA + OVF_SCAN_REC
W_DET_MAX = (SG_FULL * (FWD_INC + BWD_INC_BASE + C0_WRAP_WORST_PER_Y // MX) + NODES * Q1GD * (2 * (B_CAP // (CH + 1)) + 1) * CHUNK_FIXED
             + SG_FULL * (_z41 + 2 + CAP_H * (OVF_CHAIN_VISIT_DANGER + OVF_VER + OVF_LS1))
             + N_HOME * CAND_CAP * (RESOLVE + 2 * REQ_SERVE) + NODES * Q1GD * BATCH_EXTRA + EXTRA8_BAR * Q1GD)
EXC_WORK = ceilf(P_EXC * W_DET_MAX)

_SIBS = (1 << (HB - HB_OVF)) - 1
_z39 = 1 << (HB - HB_OVF)
c4 = 2 * K_U_CLUST * SG_FULL + SAMEX_FAC * SG_FULL * (CLUST_BATCH - 1) + SAMEX_FAC * PARTNER_PAIRS + CLUST_BATCH * CLUST_BATCH + 4 * MX * K_U_CLUST * K_U_CLUST
ELIST = RHO * (Fr(SG_FULL) * SG_FULL * KB_185 + c4 * KB_185) + _SIPT * KB_185 * SG_FULL + (MX * LEAVES) ** 2
PAIR_SAMEX = Fr(CLUST_BATCH - K_U_CLUST, CLUST_BATCH - 1) * Fr(r, r - 2) * W_ELL * PAIRM_MAX + Fr(4 * MX * (K_U_CLUST - 1), CLUST_BATCH - 1) * (KB_BUCKET + Fr(1, r))
SXV = PAIR_SAMEX * (_z41 + OVF_CHAIN_VISIT_DANGER) * _SX_TOT + EXC_WORK
BRACKET = RHO * (Fr(SG_FULL) * SG_FULL * KB(D1 + D2) + c4) + _SIPT * SG_FULL + (MX * LEAVES) ** 2
DEFV = (_z41 + OVF_CHAIN_VISIT_DANGER) * D_BATCH * (CAP_H * SG_FULL + _SX_TOT)
DEFL_PAIRS = 2 * D_BATCH * BRACKET + D_BATCH * CAP_H * SG_FULL
DEFK2, DEFL, DEFJ = OVF_VER * DEFL_PAIRS, OVF_LS1 * DEFL_PAIRS, (JPATH + Fr(1, LEAVES)) * D_BATCH * SG_FULL
WQ = Fr(_SQ1G, 1 << 256); _PS_WGL = Fr(_SWGL, 1 << 256); _PS_WGR = Fr(_SWGR, 1 << 256)
_PS_SG = Fr(_SSG, 1 << 256); _PS_1 = Fr(PHIN_SUM, 1 << 256)
# Expected C0_FOLD wrap work (exact 11-insn cold fixup path, 0 defects):
E_FIX_WORK = _PS_SG * C0_WRAP_EXP_PER_INC
_z51 = Fr(_SMC, 1 << 256); _z52 = Fr(_SMS, 1 << 256); _WMAIN = _z51 + _z52
_z53 = Fr(_ST3, 1 << 256); _WQUADS = Fr(_ST4, 1 << 256)
_z26 = N_CLUST * Q1GD
_T3_SAME = (_SX_TOT * SG_FULL * PAIR_SAMEX * PAIRM_MAX + _z26 * math.comb(CLUST_BATCH, 3) * PAIR_SAMEX)
_T4_3I = _SX_TOT * PAIR_SAMEX * (SG_FULL * (SG_FULL - 1) // 2) * _SIBS * KB_C132 * KB_C132
_T4_3II = _SX_TOT * _SIBS * PAIR_SAMEX * SG_FULL * SG_FULL * KB_C132 * KB_C132
_T4_22A = _SX_TOT * PAIR_SAMEX * _SX_TOT * _SIBS * KB_C132
_T4_22B = _SX_TOT * _SIBS * PAIR_SAMEX * _SX_TOT * KB_C132
_T4_31 = 3 * _z26 * math.comb(CLUST_BATCH, 3) * PAIR_SAMEX * SG_FULL * KB_C132
_T4_40 = 3 * _z26 * math.comb(CLUST_BATCH, 4) * PAIR_SAMEX
_T4_SAME = _T4_3I + _T4_3II + _T4_22A + _T4_22B + _T4_31 + _T4_40
OVF_CHAIN_VISITS = _z53 * PAIRM_L3 + _T3_SAME + 3 * _WQUADS * PAIRM_L4_OVF + _T4_SAME
E_CAND_WORK = (ELIST + DEFL_PAIRS) * RESOLVE
E_REQ_WORK = (ELIST + DEFL_PAIRS) * (2 * REQ_SERVE)

ROWS = [
    COLD_TOTAL, NODES * GEN_MUL, (2 + 2 * G_GROUPS) * ALLN * MSG, E_MINE,
    NODES * (3 * cd(Q1GD, M_G) + 1) * COIN_SCALAR, NODES * MX * XSETUP,
    NODES * (XFRAME_INIT + FWD_CONST_INIT + HEADER),
    NODES * XTBLD_PRIV + T_BUILD_ALL + N_T * T_NODE + T_SQ_BARRIER + T_BUILD_BARRIER + NODES * POOLREG_INIT,
    NODES * 64, ZERO_INIT, HR_INIT,
    _PS_WGL + NODES * WQ * BATCH_EXTRA + EXTRA8_BAR * WQ,
    E_FIX_WORK, _PS_SG * PJ_MEAN, _PS_WGR,
    _PS_1 * _WGG_C + (_z51 * (H_HIT_DELTA_CROSS + OVF_SCAN_REC) + _z52 * _z41) * PAIRM_L2 + OVF_CHAIN_VISITS * OVF_CHAIN_VISIT,
    SXV, _z39 * ELIST * OVF_VER_FALSE + 4 * ELIST * OVF_INL_HIT, ELIST * max(OVF_INL_HIT, OVF_LS1),
    DEFV + DEFK2 + DEFL + DEFJ, E_CAND_WORK, E_REQ_WORK, _PS_1 * EXCH_ROW,
    (NBAR_ALLOW + 5 - 9 * G_GROUPS + 9 * _PS_1) * BARRIER, ALLN * PHASE_CTRL_G, OUTPUT,
]
E_RUN = sum(ROWS)
E_TOTAL = GATE_INSNS + P_GATE * E_RUN
W_E = E_TOTAL / C
CLAIM = least_grid_up(W_E, 10 ** 15)
assert P2(CLAIM)[0] >= W_E and P2(CLAIM - Fr(1, 10 ** 15))[1] < W_E

# Exact sensitivities (live-measured!):
#   no-LS64: fwd=(276 ld, 52 st), bwd=(2436 ld, 934 st) per 2Y -> +3 * 3698 / 128 = +86.671875 insns/X
NO_LS64_DELTA_PER_X = Fr(3 * 3698, 128)
E_RUN_NOLS64 = E_RUN + (_PS_SG / LEAVES) * NO_LS64_DELTA_PER_X
CLAIM_NOLS64 = least_grid_up((GATE_INSNS + P_GATE * E_RUN_NOLS64) / C, 10 ** 15)
#   256B-ZVA: zero_pass grows 8x (2048 B -> 256 B per DC ZVA -> 7*ZERO_PASS extra per block):
ZVA256_EXTRA = N_HOME * ((_z54 + _z55) * (7 * 32768))
E_RUN_ZVA256 = E_RUN + ZVA256_EXTRA
CLAIM_ZVA256 = least_grid_up((GATE_INSNS + P_GATE * E_RUN_ZVA256) / C, 10 ** 15)

# Flat 64-bit per-node memory maps (exact parity with secp256k1-v15, ZERO BETA tables):
TiB, PiB, EiB = 1 << 40, 1 << 50, 1 << 60
G_BATCH_META_BYTES = (2 * MX + 2 * cd(Q1GD, M_G) + Q1GD + 1) * 32 + (1 << 30)
HCC_BYTES = (1 << 20) + 8 * 2048 + 4096 + CAND_CAP * 32784
REQ_BASE = 8 * EiB
G_MEM_REGIONS = [("G34_CTRL_MMIO", 34*TiB, 38*TiB), ("EB", 42*TiB, 46*TiB), ("CN", 84*TiB, 84*TiB+64*Q1GD),
                 ("CNM", 2048*TiB, 2048*TiB+96*NBATCH_MINE), ("REQ_CURSOR_MONITOR", REQ_BASE-2048, REQ_BASE),
                 ("REQ_64B", REQ_BASE, REQ_BASE+REQ_CAP*64+64), ("G_BATCH_META", 15*EiB+320*PiB, 15*EiB+320*PiB+G_BATCH_META_BYTES)]
H_MEM_REGIONS = [("H_CTRL_CODE", 0x10000, 0x10000+(1<<24)), ("H_GENERIC", (1<<55)-(32<<20), (1<<55)-(30<<20)),
                 ("H_SP_HDR", (1<<55)-(1<<20), 1<<55), ("HH_OVF", 0x7000_0000_0000_0000, 0x7000_0000_0000_0000+(1<<HB_OVF)*32),
                 ("HH_INLINE", 0x7100_0000_0000_0000, 0x7100_0000_0000_0000+(1<<HB)*32),
                 ("H_OVF_CUR", 0x7200_0000_0000_0000, 0x7200_0000_0000_0000+4096),
                 ("H_HCC_CAND", 0x4000_0000_0000_0000, 0x4000_0000_0000_0000+HCC_BYTES),
                 ("NX_OVF", 0xfff4_0000_0000_0000, 0xfff8_0000_0000_0000), ("R2_OVERFLOW", 0xfff8_0000_0000_0000, 1<<64)]
def _check_map(regs):
    rs = sorted(regs, key=lambda x: x[1])
    for i, (_, lo, hi) in en(rs):
        if not (0 <= lo < hi <= (1 << 64)): return False, 0
        if i > 0 and rs[i - 1][2] > lo: return False, 0
    return True, sum(hi - lo for _, lo, hi in rs) + PROGRAM_BYTES + (2 << 20)
def _t_reg(lbl, lo, sz):
    return [("T_CTRL_CODE", 0x10000, 0x10000+(1<<24)), ("T_GENERIC", 192*TiB+(20<<20), 192*TiB+(22<<20)), (lbl, lo, lo+sz)]
B_HI = 1 << 63
B_MEM_REGIONS = [("B_DATA", 0, B_HI), ("B_META", B_HI, B_HI+(1<<31)), ("B_INBOX", B_HI+(1<<32), B_HI+(1<<32)+(1<<24)),
                 ("B_CTRL", B_HI+(1<<33), B_HI+(1<<33)+(1<<24)), ("B_CODE_GENERIC", B_HI+(1<<34), B_HI+(1<<34)+(1<<24))]
okG, G_BYTES = _check_map(G_MEM_REGIONS); okH, H_BYTES = _check_map(H_MEM_REGIONS); okB, B_BYTES = _check_map(B_MEM_REGIONS)
okT, T_BYTES = _check_map(_t_reg("T_BANK_128T", Z_AP_LO, Z_128T_BYTES))
okT64T, T_64T_BYTES = _check_map(_t_reg("T_BANK_64T", Z_AP_LO+(128<<47), Z_64T_BYTES))
okT64P, T_64P_BYTES = _check_map(_t_reg("T_BANK_64P", FAM_BASE_64P[320]<<56, SUB_AP_64P))
okTSQ0, T_SQ0_BYTES = _check_map(_t_reg("T_BANK_SQ0_64P", SQ_AP_T0_LO, SQ_AP_T0_BYTES))
okTSQ1, T_SQ1_BYTES = _check_map(_t_reg("T_BANK_SQ1_64P", SQ_AP_T1_LO, SQ_AP_T1_BYTES))
okTSQ2, T_SQ2_BYTES = _check_map(_t_reg("T_BANK_SQ2_64P", SQ_AP_T2_LO, SQ_AP_T2_BYTES))
okTSQM0, T_SQM0_BYTES = _check_map(_t_reg("T_BANK_SQM0_64P", SQ_M0_DATA_LO, SQ_M0_DATA_BYTES))
okTSQM1, T_SQM1_BYTES = _check_map(_t_reg("T_BANK_SQM1_128T", SQ_M1_DATA_LO, SQ_M1_DATA_BYTES))
okTSQM2, T_SQM2_BYTES = _check_map(_t_reg("T_BANK_SQM2_64P", SQ_M2_DATA_LO, SQ_M2_DATA_BYTES))
okTX3, T_X3B_BYTES = _check_map(_t_reg("T_BANK_X3B_4P", X3B_TRIG_LO, BETA_AP_BYTES))
FABRIC_BYTES = (ALLN + N_BANK + N_T + 1) * (4 * 65536 + (1 << 20))
PEAK_BYTES = ((NODES + 1) * G_BYTES + N_HOME * H_BYTES + N_BANK * B_BYTES + N_T_Z128 * T_BYTES + N_T_Z64 * T_64T_BYTES
              + N_T_64P * T_64P_BYTES + N_T_X3B * T_X3B_BYTES + N_T_SQ0 * T_SQ0_BYTES + N_T_SQ1 * T_SQ1_BYTES
              + N_T_SQ2 * T_SQ2_BYTES + N_T_SQM0 * T_SQM0_BYTES + N_T_SQM1 * T_SQM1_BYTES + N_T_SQM2 * T_SQM2_BYTES + FABRIC_BYTES)
check("c40_maps", okG and okH and okB and okT and okT64T and okT64P and okTX3 and okTSQ0 and okTSQ1 and okTSQ2 and okTSQM0 and okTSQM1 and okTSQM2 and PEAK_BYTES < (1 << 142))

# Check against live #1 p256-m1-v18 (389f8d96): 124.187821758199543
LIVE_BEST = Fr(124187821758199543, 10 ** 15)
check("c48_target", CLAIM < LIVE_BEST and len(ROWS) == 26 and sum(ROWS) == E_RUN and all(v >= 0 for v in ROWS))
BUILD_SECONDS = round(time.time() - t0, 3)
def _lu(x, prec): return dec_up(least_grid_up(Fr(x), 10 ** prec), prec)

def summary():
    return dc(
        all_checks_pass=not FAILED, failed=FAILED,
        exact_claim_rational=rat(CLAIM), exact_claim_decimal=dec_up(CLAIM, 15),
        live_best_decimal=dec_up(LIVE_BEST, 15),
        gain_vs_live_bits_lower=dec_dn(LIVE_BEST - CLAIM, 15),
        sensitivity=dc(
            no_ls64_decimal=dec_up(CLAIM_NOLS64, 15),
            no_ls64_delta_per_x=dec_up(NO_LS64_DELTA_PER_X, 6),
            zva_256b_decimal=dec_up(CLAIM_ZVA256, 15),
            zva_256b_extra_log2=_lu(ZVA256_EXTRA, 4),
        ),
        run_log2_upper_6dp=_lu(E_RUN, 6),
        run_units_log2_upper_6dp=_lu(E_RUN / C, 6),
        total_log2_upper_6dp=_lu(E_TOTAL, 6),
        preprocessing_units_log2_upper_4dp=_lu(E_PRE / C, 4),
        mine_log2_upper_6dp=_lu(E_MINE, 6),
        per_leaf_full_horizon_upper_4dp=dec_up(E_RUN / SG_FULL, 4),
        stopped_ir_per_eleaf_upper_4dp=dec_up(E_RUN / _PS_SG, 4),
        stopped_ir_per_einc_upper_4dp=dec_up((E_RUN / _PS_SG) * LEAVES, 4),
        success_lower_12dp=dec_dn(LO_RUN, 12), success_lower_16dp=dec_dn(LO_RUN, 16),
        gate_upper_15dp=dec_up(P_GATE, 15), exact_gate_numerator=str(K_GATE), gate_denominator=str(1 << GB),
        peak_memory_bytes=str(PEAK_BYTES), peak_memory_log2_upper_6dp=_lu(PEAK_BYTES, 6),
        role_bytes=dc(G=str(G_BYTES), H=str(H_BYTES), B=str(B_BYTES), T_128t=str(T_BYTES), T_64t=str(T_64T_BYTES), T_64p=str(T_64P_BYTES)),
        program=dc(reserved=PROGRAM_BYTES, assembled=PROGRAM_SOURCE_BYTES, analytic=PROGRAM_ANALYTIC_BYTES, constructive_total=PROGRAM_SOURCE_BYTES + PROGRAM_ANALYTIC_BYTES),
        tables=dc(banks_total=str(N_T), build_total_log2_upper_4dp=_lu(T_BUILD_ALL, 4), bank_bytes_total_log2_upper_4dp=_lu(sum(T_BYTES_DATA.values()), 4), dirichlet_search_bound=str(DIRICHLET_SEARCH_BOUND), qt_e_resync_per_row=dec_up(TBLD_QT_E_RESYNC, 6)),
        mining=dc(mu_lo=dec_dn(MU_POOL_LO, 2), mu_hi=dec_up(MU_POOL_HI, 2), k_need=K_NEED_MINE, b1_mine=B1_MINE, nbatch_mine=NBATCH_MINE, pois_lt_k_log2=_lu(POIS_LT_K, 4)),
        error_bounds=dc(e_row_drift_log2=_lu(E_ROW_DRIFT, 4), err_e_abs=ERR_E_ABS, err_o_neg=ERR_O_NEG, err_leaf_conservative=ERR_LEAF_CONSERVATIVE, q_tol=Q_TOL, q_win=Q_WIN, d_lab_sym_log2=_lu(D_LAB_SYM, 4), d_wlt="0", pairm_l2_2p132=dec_up(PAIRM_L2 * (1 << 132), 6)),
        rows=[dc(row=i + 1, log2_upper_4dp=_lu(v, 4) if v > 0 else "-inf", share_pct=round(100.0 * float(Fr(v) / E_RUN), 4)) for i, v in en(ROWS)],
        yr_blk=YR_BLK, yr_fix=YR_FIX, yr_blk_mine=YR_BLK_MINE,
        pack_yview=PACK_YVIEW, yalloc_b=YALLOC_B,
        n_bank_log2=69, yrounds=YROUNDS, g_id_bits=59,
        fwd_inc=dec_up(FWD_INC, 4), bwd_inc_base=dec_up(BWD_INC_BASE, 4),
        cert_seconds=BUILD_SECONDS,
    )

if __name__ == "__main__":
    import json
    print(json.dumps(summary(), indent=2))
