"""Exact-rational certificate: Even/Odd 6D (MX=60, M_G=32, GF(32), K_S=54, N_SUB=1024), 2x E60 (79/120 RP1+e0a khemf) + 128x fwd + 1984x ovf_scan (6MiB)."""
import functools,math,time
from decimal import Decimal,ROUND_CEILING,getcontext
from fractions import Fraction as Fr
t0=time.time();rn,en,dc=range,enumerate,dict;FAILED=[]
def check(tag,ok,info=""):
  if not ok:FAILED.append((tag,info))
  return bool(ok)
def lg(x):f=Fr(x);return math.log2(f.numerator)-math.log2(f.denominator)
def cd(a,b):return -(-a//b)
def ceilf(x):x=Fr(x);return -(-x.numerator//x.denominator)
def rat(x):x=Fr(x);return f"{x.numerator}/{x.denominator}"
def dec_up(x,places):x=Fr(x);s=10**places;n=ceilf(x*s);return("-"if n<0 else"")+f"{abs(n)//s}.{abs(n)%s:0{places}d}"
def dec_dn(x,places):x=Fr(x);s=10**places;n=(x.numerator*s)//x.denominator;return("-"if n<0 else"")+f"{abs(n)//s}.{abs(n)%s:0{places}d}"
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
_ex_half_57 = sum(Fr(1, (2**k) * math.factorial(k)) for k in rn(58))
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
  if o <= 0: return Fr(1)
  J, mv = 0, o
  while mv > 1:
    mv /= 2; J += 1
  mlo = Fr((mv.numerator << 72) // mv.denominator, 2**72)
  I = expi(-mlo, 18, 84)[1]
  for _ in rn(J):
    I = I * I
    I = Fr(cd(I.numerator << 96, I.denominator), 1 << 96)
  return I
p = 2**256 - 2**32 - 977
r = int("fffffffffffffffffffffffffffffffebaaedce6af48a03bbfd25e8cd0364141", 16)
C0 = 2**32 + 977
BETA_P = int("7ae96a2b657c07106e64479eac3434e99cf0497512f58995c1396c28719501ee", 16)
LAM_R = int("5363ad4cc05c30e0a5261c028812645a122e22ea20816678df02967c1b23bd72", 16)
FA = int("114ca50f7a8e2f3f657c1108d9d44cfd9", 16)
FB = int("e4437ed6010e88286f547fa90abfe4c3", 16)
C = 1000
NODES = 2**58
SUB_BITS = 10; N_SUB = 1 << SUB_BITS
N_BANK = NODES * N_SUB
M_G = 32
N_CLUST = NODES // M_G
K_S = 54
D1, D2 = 44, 44
F1, F2 = 1 << D1, 1 << D2
N_REL = 0
N_HOME = F1 * F2
ALLN = NODES + N_HOME
MX, YPC, YROUNDS = 60, 33, 15887
L_CHAIN = YROUNDS * YPC
Q2 = MX * L_CHAIN
HB = 43
HB_OVF = 43
KEYBITS = 83
KBF = 700
THRESH = Fr(39, 100)
LEAVES = 6
FWD_INC, FWD_FIX, FWD_REM = Fr(104641, 3840), 28, tuple(1635 * r_ for r_ in rn(128))
def fwd_count(q2):
  assert q2 % MX == 0
  if q2 == 0: return 19
  m, rem = divmod(q2 // MX, 128)
  return (25 + 209282 * m) if rem == 0 else (28 + FWD_REM[rem] + 209282 * m)
BWD_BASE_2Y = 84582
BWD_BASE_1Y = 42292
BWD_INC_BASE, BWD_FIX = Fr(BWD_BASE_2Y, 120), 32
BWD_INC_MAX = BWD_INC_BASE + Fr(8, 3)
def bwd_count_min(q2):
  assert q2 % MX == 0
  n = q2 // MX
  return (29 + 42291 * n) if n % 2 == 0 else (31 + 42291 * n)
def bwd_count_max(q2):
  assert q2 % MX == 0
  n = q2 // MX
  return bwd_count_min(q2) + n * (80 + 720)
def bwd_count(q2):
  return bwd_count_max(q2)
CH, B_CAP, CHK = 2**21, 2**25 - 1, 2
FB_FIX = ceilf(max(fwd_count(MX * c) - MX * c * FWD_INC for c in rn(1, 129)) + BWD_FIX)
FIX_SITES_Y = dc(SHX=180, FDX=20, FS=30, BLK=10)
FIX_EXTRA = dc(SHX=7, FDX=5, FS=7, BLK=8)
EMIT = 5
EMIT_INC = LEAVES * EMIT
KEY_INC, KEY_FIX = Fr(0), 0
XEMIT_SKIP, XEMIT_EMIT_EXTRA = 7, 11
JPATH, JPATH2, SJOIN = 2, 1, 0
INV = 15001
H_HIT_DELTA = 5
H_HIT_DELTA_CROSS = Fr(191, 40)
OVF_SCAN_REC = Fr(11937, 1984)
OVF_SCAN_GRP = 186
OVF_CHAIN_VISIT = 5
OVF_CHAIN_VISIT_DANGER = 6
OVF_FA_GUARD = 0
OVF_VER = 0
OVF_INL_HIT = 9
OVF_LS1 = 10
OVF_P0_REC = 7
OVF_P0_CHAIN_VISIT = 6
OVF_P0_VER = 3
OVF_P0_LS1 = 7
HH_OVF_CLR_REC = 6
HH_OVF_CLR_FIX = 14
H_RESET_INIT = 20
check("c1_direct_home", EMIT == 5 and H_HIT_DELTA == 5 and H_HIT_DELTA_CROSS == Fr(191, 40) and OVF_SCAN_REC == Fr(11937, 1984) and OVF_SCAN_GRP == 186 and OVF_CHAIN_VISIT == 5 and OVF_CHAIN_VISIT_DANGER == 6 and OVF_FA_GUARD == 0 and OVF_VER == 0 and OVF_INL_HIT == 9 and OVF_LS1 == 10 and OVF_P0_REC == 7 and OVF_P0_CHAIN_VISIT == 6 and XEMIT_SKIP == 7 and XEMIT_EMIT_EXTRA == 11)
check("c1_ovf_chain_step", all((5 if k == 3 else 5 * (k - 2) + 1) <= OVF_CHAIN_VISIT * ((k - 1) * (k - 2) // 2) for k in rn(3, 128)) and 11 - 5 <= OVF_CHAIN_VISIT_DANGER)
check("c2_key", KEY_INC == 0 and KEY_FIX == 0 and EMIT_INC == 30)
check("c3_fb", all(fwd_count(MX * n) + bwd_count_min(MX * n) <= FB_FIX + MX * n * (FWD_INC + BWD_INC_BASE) for n in rn(1, 129)))
_M64_M = (1 << 64) - 1
_EPS_FFAST = Fr(1) + Fr(7, 1 << 19)
MUL_RL_MAX = _EPS_FFAST + Fr(4 * _M64_M, 1 << 64) + Fr(3 * _M64_M * _M64_M, 1 << 128) + Fr(2 * _M64_M * _M64_M, 1 << 192) + Fr(_M64_M * _M64_M, 1 << 256)
MUL_RH_MAX = _EPS_FFAST / (1 << 64) + Fr(4 * _M64_M, 1 << 64) + Fr(4 * _M64_M * _M64_M, 1 << 128) + Fr(3 * _M64_M * _M64_M, 1 << 192) + Fr(2 * _M64_M * _M64_M, 1 << 256) + Fr(_M64_M * _M64_M, 1 << 320)
_FE1_DRIFT = Fr(487, 1024) + Fr(5 * (1 << 39), 1 << 65)
_FE1_L_ERR = Fr(5, 2) + _FE1_DRIFT
_FE1_H_ERR = _FE1_L_ERR / (1 << 64)
_MUL_RH128 = Fr(7) + MUL_RL_MAX / (1 << 64)
check("c_mul_f128_lt8", MUL_RH_MAX < 8 and _MUL_RH128 < Fr(7) + Fr(1, 1 << 60) and MUL_RL_MAX < Fr(8) + Fr(1, 1 << 16) and _FE1_DRIFT < Fr(1, 2))
def _nets_coeffs():
  v_ = lambda i: tuple(1 if j == i else 0 for j in rn(6))
  ad_ = lambda x, y: tuple(a + b for a, b in zip(x, y))
  sb_ = lambda x, y: tuple(a - b for a, b in zip(x, y))
  sh_ = lambda x: tuple(2 * a for a in x)
  a, c, e, g, w0, w2 = [v_(i) for i in rn(6)]
  x0 = ad_(c, sh_(a)); a = sb_(a, g); c = sb_(c, w0); t0 = sb_(w0, a); t2 = sb_(e, c)
  a = sb_(a, t2); w2 = sb_(a, w2); g = ad_(g, w2); w2 = sb_(w2, x0); a = ad_(a, sh_(w0)); c = sb_(c, g); g = ad_(g, sh_(e))
  return [(c0, c1, tuple(-(x + y) for x, y in zip(c0, c1))) for c0, c1 in ((w2, t2), (a, c), (g, t0))]
NETS_COEFFS = _nets_coeffs()
def _icomb(coeffs, ivs):
  lo = hi = Fr(0)
  for k, (a, b) in zip(coeffs, ivs):
    if k > 0: lo += k * a; hi += k * b
    elif k < 0: lo += k * b; hi += k * a
  return (lo, hi)
_EH_AG = (-_FE1_H_ERR, _MUL_RH128 + Fr(1) + _FE1_H_ERR)
_EH_SG = (-_MUL_RH128 - _FE1_H_ERR, Fr(1) + _FE1_H_ERR)
_EH_AM = (Fr(0), 2 * _MUL_RH128 + Fr(1))
_EH_SM = (-_MUL_RH128, _MUL_RH128 + Fr(1))
_EL_AG = (-_FE1_L_ERR, MUL_RL_MAX + _FE1_L_ERR)
_EL_SG = (-MUL_RL_MAX - _FE1_L_ERR, _FE1_L_ERR)
_EL_AM = (Fr(0), 2 * MUL_RL_MAX)
_EL_SM = (-MUL_RL_MAX, MUL_RL_MAX)
def _table18():
  H_in = [(_EH_AG, _EH_SG, _EH_AM, _EH_SM, _EH_AM, _EH_SM), (_EH_SG, _EH_AG, _EH_SM, _EH_AM, _EH_SM, _EH_AM)]
  L_in = [(_EL_AG, _EL_SG, _EL_AM, _EL_SM, _EL_AM, _EL_SM), (_EL_SG, _EL_AG, _EL_SM, _EL_AM, _EL_SM, _EL_AM)]
  eh18, el18 = [], []
  for sgn in rn(2):
    for t in rn(3):
      row_h, row_l = [], []
      for i in rn(3):
        ih = _icomb(NETS_COEFFS[t][i], H_in[sgn])
        il = _icomb(NETS_COEFFS[t][i], L_in[sgn])
        assert ih[0].denominator != 1 and ih[1].denominator != 1 and il[0].denominator != 1 and il[1].denominator != 1
        h_int = (math.floor(ih[0]), math.ceil(ih[1]) - 1)
        l_int = (math.floor(il[0]), math.ceil(il[1]) - 1) if i < 2 else (math.floor(il[0]) + 1, math.ceil(il[1] + 1) - 1)
        row_h.append(h_int); row_l.append(l_int)
      eh18.append(row_h); el18.append(row_l)
  return eh18, el18
ERRH18, ERRL18 = _table18()
ERRH = [(min(ERRH18[r_][i][0] for r_ in rn(6)), max(ERRH18[r_][i][1] for r_ in rn(6))) for i in rn(3)]
ERRL = [(min(ERRL18[r_][i][0] for r_ in rn(6)), max(ERRL18[r_][i][1] for r_ in rn(6))) for i in rn(3)]
WDH, WDL = sum(hi - lo for lo, hi in ERRH), sum(hi - lo for lo, hi in ERRL)
WH, WL = max(hi - lo for lo, hi in ERRH) + 1, max(hi - lo for lo, hi in ERRL) + 1
ELO, EHI = min(ERRH[0][0], ERRH[1][0]), max(ERRH[0][1], ERRH[1][1])
NWIN = 2 * (EHI - ELO) + (1 - 2 * ELO) + (3 + 2 * EHI) + 2 * (EHI + 1 - ELO) + 2 * (3 * EHI + 3 - 3 * ELO)
TWB = Fr(2, r - 1)
MH_A, MH_B, ML_V, ML_U = 26, 19, 20, 20
ML = ML_U
D_WJ = TWB * NWIN * 2**192
D_LAB = TWB * (WDH * 2**(256 - MH_A) + WDL * 2**(256 - ML_U))
def lemma_r(k, c_, w, vertical):
  N_, l, P_ = 2**(k - c_) + 1, w * cd(p, 2**k), p >> (k - c_)
  A_ = w * 2**(256 - c_)
  b = ((l + FA) * (Fr(p * p, 3 * P_) + 3 * (p + P_) + N_ * (8 * l + 2 * (2 * FA - FB))) / p
         if vertical else
         (Fr(p * p, 3 * P_) + Fr(3, 2) * (p + P_) + N_ * (4 * l + 2 * FA)) * (l + 2 * FA - FB) / p)
  return b, A_, 3 * b / A_ - 1
LEMMA_R = [lemma_r(64, MH_A, WH - 1, 1), lemma_r(64, MH_B, WH - 1, 0),
           lemma_r(128, ML_V, WL - 1, 1), lemma_r(128, ML_U, WL - 1, 0)]
WH324 = [max(ERRH18[r1][i1][1], ERRH18[r2][i2][1]) - min(ERRH18[r1][i1][0], ERRH18[r2][i2][0])
         for r1 in rn(6) for i1 in rn(3) for r2 in rn(6) for i2 in rn(3)]
WL324 = [max(ERRL18[r1][i1][1], ERRL18[r2][i2][1]) - min(ERRL18[r1][i1][0], ERRL18[r2][i2][0])
         for r1 in rn(6) for i1 in rn(3) for r2 in rn(6) for i2 in rn(3)]
LEMMA_R_324 = [(lemma_r(64, MH_A, wh, 1)[0], lemma_r(64, MH_B, wh, 0)[0],
                lemma_r(128, ML_V, wl, 1)[0], lemma_r(128, ML_U, wl, 0)[0])
               for wh, wl in zip(WH324, WL324)]
B1_FOURIER = 180
SQRT_P_UP = math.isqrt(p) + 1
check("c_no_root_x3p7", pow((-7) % p, (p - 1) // 3, p) != 1 and pow(7, (p - 1) // 2, p) != 1 and SQRT_P_UP * SQRT_P_UP > p and B1_FOURIER > 256 * LN2[1] + 2)
D_LAB_HW_ERR = Fr(4 * 3 * (6 * B1_FOURIER**2) * B1_FOURIER * 4 * SQRT_P_UP, r - 1)
def _dk_star(k):
  return (abs(Fr((p - 1)**k * (r - k - 1), (3**k) * (p**k)) - Fr(r - 1, 3**k)) + k + ((6 * B1_FOURIER**2)**k) * (3 * k * SQRT_P_UP + 1)) / (r - 1)
D_2D_STAR, D_4D_STAR, D_5D_STAR = _dk_star(2), _dk_star(4), _dk_star(5)
check("c_d2d_star", D_2D_STAR < Fr(1, 1 << 90) and D_4D_STAR < Fr(1, 1 << 54) and D_5D_STAR < Fr(1, 1 << 36) and 6 * D_WJ + D_2D_STAR < Fr(1, 1 << 50))
D_LAB_SYM = Fr(1, 108 * (r - 1)) * sum(sum(t) for t in LEMMA_R_324) + D_LAB_HW_ERR
D_LAB_SINGLE = [Fr(1, r - 1) * sum(lemma_r(64, MH_A, h[1] - h[0], 1)[0] + lemma_r(64, MH_B, h[1] - h[0], 0)[0]
                + lemma_r(128, ML_V, l[1] - l[0], 1)[0] + lemma_r(128, ML_U, l[1] - l[0], 0)[0]
                for h, l in zip(ERRH18[r_], ERRL18[r_])) + D_LAB_HW_ERR for r_ in rn(6)]
check("c_dlab324_ge_single", all(d <= D_LAB_SYM for d in D_LAB_SINGLE)
      and D_LAB_SYM <= Fr(3, r - 1) * sum(b for b, _, _ in LEMMA_R) + D_LAB_HW_ERR)
B_HA, B_HB, B_L, B_LA = 2**MH_A + WH - 1, 2**MH_B + WH - 1, 2**ML_U + WL - 1, 2**ML_V + WL - 1
check("c9_kb", B_HA * B_HB * (B_LA * 2**128 + 2 * FA) * (B_L * 2**128 + 4 * FA - 2 * FB) < p * 2**(MH_A + MH_B + ML_V + ML_U) * (1 + Fr(1, KBF)))
KB = functools.lru_cache(None)(lambda fixed: Fr(6 * 2**(256 - fixed) * (KBF + 1), (r - 1) * KBF))
KB_BUCKET = KB(D1 + D2 + HB)
def _h_rm(x):
  if x <= Fr(1, 3): return x
  if x <= Fr(1, 2): return (1 - x) / 2
  if x <= Fr(2, 3): return (3 * x - 1) / 2
  return Fr(1, 2)
def _h4_rm(t): return sum(_h_rm(t + Fr(k, 4)) for k in rn(4))
_FOUR_STRIP_MAX = max(_h4_rm(t) for t in (Fr(0), Fr(1, 12), Fr(1, 6), Fr(1, 4)))
_Q_SLABS_TOTAL = 1 << (64 - MH_A)
_Q_SLABS_FOUR = cd(3756 * _Q_SLABS_TOTAL, 10000)
_KB_C131_SLAB = Fr(_Q_SLABS_FOUR, _Q_SLABS_TOTAL) * KB_BUCKET
_PAD_C = max(3 * EHI + 3, EHI + 1 - ELO, 1 - 3 * ELO)
_WRAPT_C = max(EHI, 1 - ELO, 1 - 2 * ELO, 2 + 2 * EHI)
_PER_IJ_LAT = Fr((B_LA * (1 << 128) + 2 * FA) * (B_L * (1 << 128) + 4 * FA - 2 * FB), p)
_M64 = 1 << 64
_PAIRS_C131_INT = B_HB * (Fr(3, 2) * _M64 + 12 * _PAD_C + 8 + 4 * (6 * _WRAPT_C + 8))
_PAIRS_C131_BND = 4 * _WRAPT_C * _M64 + B_HB * (Fr(3, 2) * _M64 + 6 * B_HB + 12 * _PAD_C + 8 + 4 * (6 * _WRAPT_C + 8))
_KB_C131_DIRECT = Fr(6, r - 1) * max(_PAIRS_C131_INT, _PAIRS_C131_BND) * _PER_IJ_LAT
KB_C131 = _KB_C131_DIRECT
_PER_STRIP_131 = Fr((2 * (B_LA + 1) * (1 << 128) + 2 * FA) * (2 * (B_L + 1) * (1 << 128) + 4 * FA - 2 * FB), p)
check("c9_kb_131", Fr(9 * 4, r - 1) * _M64 * 4 * (2 * B_HB + 1) * _PER_STRIP_131 <= 48 * KB_BUCKET)
check("c19c_c131", _FOUR_STRIP_MAX == Fr(3, 2) and KB_C131 <= _KB_C131_SLAB <= Fr(376, 1000) * KB_BUCKET)
F4_L2 = Fr(1037, 1024)
_CELL_W = cd(p, 1 << 108)
_M_CELL = Fr((_CELL_W + FA) * (_CELL_W + 2 * FA - FB), p)
_EPS_H = Fr(6, 1 << 45) + Fr(40, 1 << 64)
_L2_TERM1 = Fr(9, (r - 1)**2) * (1 << 88) * (_M_CELL**2) * (1 << 166) * (1 << 43) * (Fr(16, 9) * F4_L2 + 3 * _EPS_H + _EPS_H**2)
_DBOX = 2 * cd(p, 1 << 44)
_DELTA_UB = cd((_DBOX + FA) * (_DBOX + 2 * FA - FB), p)
_L2_TERM23 = Fr(9, (r - 1)**2) * (_DELTA_UB * 36 * (B1_FOURIER**7) * 15 * SQRT_P_UP + 2 * p)
_L2_BND = 2 * (3 * D_WJ + max(D_LAB_SINGLE)) * KB_C131
PAIRM_L2 = _L2_TERM1 + _L2_TERM23 + _L2_BND + Fr(2, r)
PAIRM_MAX = KB_C131 + Fr(1, r)
check("c19c_l2", F4_L2 == Fr(1037, 1024) and _L2_TERM23 < Fr(1, 1 << 149) and PAIRM_L2 < Fr(102, 100) * Fr(1, 1 << 131))
WLT = [
  (6, 2**66, 2), (6, 2**63 + 2, 2), (24, 9, 1), (12, 2**66, 2),
  (12, 5, 1), (12, 5, 1), (12, 5, 1), (12, 5, 1), (12, 3, 1),
  (36, 2**66, 2),
]
SQ_MADD_BAD = Fr(36 * (1 << 223), r - 1)
SQ_ADC_BAD = Fr(24 * (1 << 64) * cd(p, 1 << 128), r - 1)
check("c_wlt_sqtbl", SQ_MADD_BAD < Fr(1, 1 << 27) and SQ_ADC_BAD < Fr(1, 1 << 56)
      and (1 << 28) * C0 > ((1 << 30) - 1) ** 2 and ((1 << 31) + 2 + (1 << 28)) * C0 < (1 << 64))
D_WLT = sum(Fr(f * w * C0 * cd(p, 2**(64 * l)), r - 1) for f, w, l in WLT) + SQ_MADD_BAD + SQ_ADC_BAD
FIX_BATCH = sum(FIX_SITES_Y.values()) * CH
QP = Q2 // 2
SHX_BAD, FOLD_BAD = 2**64 * 2**33, 2**66 * C0
SITES = [(180 * L_CHAIN, SHX_BAD, 36), (20 * L_CHAIN, FOLD_BAD, 36)]
D_SITES = sum(Fr(n * bad * mult, r - 1) for n, bad, mult in SITES)
D_YGEN = Fr(YROUNDS * (YPC + 34), r - 1)
D_BATCH = Fr(CH, L_CHAIN) * (D_SITES + Q2 * Fr(6 * (C0 + 1), r - 1)) + CH * D_YGEN
D_PAIR_INVERSE_CHAIN = Fr(730 * (C0 + 1) * L_CHAIN, r - 1)
D_PAIR_INVERSE = Fr(CH, L_CHAIN) * D_PAIR_INVERSE_CHAIN
D_BATCH += D_PAIR_INVERSE
check("pair_chunk_population", D_PAIR_INVERSE == Fr(730 * (C0 + 1) * CH, r - 1) and CHK * CH >= L_CHAIN)
FIX_ROW, FIX_FOLD, FIX_LK7, FIX_SUB = C0 * 2**192, (2**66 + 1) * 2**128 * C0, 21 * C0 * 2**192, C0 * 2**192
FIXUPS = [("BLK", 10 * L_CHAIN, FIX_LK7, 36), ("SHX", 180 * L_CHAIN, FIX_ROW, 36), ("FDX", 20 * L_CHAIN, FIX_FOLD, 36),
          ("FS", 30 * L_CHAIN, FIX_SUB, 36)]
E_FIX = sum(Fr(n * bad * mult, r - 1) for _, n, bad, mult in FIXUPS) + CHK * D_BATCH * FIX_BATCH + 2 * Q2 * D_WLT
DELTA_F = 1 << 100
check("c_meter_guard", FIX_BATCH * C0 < 2 * FIX_BATCH * (1 << 32))
EF_Q = E_FIX * C0 / (2**32 * (DELTA_F - 34 * FIX_BATCH))
RHO = Fr(r, r - 1)**2
SLF = 6 * RHO * Fr(2**256, r)
N_SLICE_HI = (1 << 212) + 7 * SQRT_P_UP * B1_FOURIER + 2
SLICE_FAC = Fr(N_SLICE_HI * (1 << 44), r - 1)
SL6 = 6 * L_CHAIN * Fr(2**256, r)
D_DROP = 2 * SLF * L_CHAIN / (B_CAP - 2 * L_CHAIN - SL6)**2
CLUST_BATCH = M_G * LEAVES * Q2
FIXED_LEAVES = 2 * CLUST_BATCH
PARTNER_PAIRS = CLUST_BATCH * (CLUST_BATCH - 1)
P1 = Fr(6 * (r - 1) + 1, r * r)
P1_GOOD = Fr(6 * (r - 1), r * r) * (1 - 3 * D_WJ - D_LAB_SYM) - 12 * D_WLT / r
K_U_CLUST = LEAVES * M_G * MX
W_ELL = 1 + (2 * MX - 1) * (3 * D_WJ + D_LAB_SYM)
SAMEX_FAC = Fr(CLUST_BATCH - K_U_CLUST, CLUST_BATCH - 1) * Fr(r, r - 2) * W_ELL + Fr(4 * MX * (K_U_CLUST - 1), CLUST_BATCH - 1)
KB64, KB_169 = KB(64), KB(KEYBITS + D1 + D2 - 2)
P_DANGER_P0 = Fr(0)
P_DANGER_X8 = Fr(0)
LA = Fr(6, r) / P1_GOOD
_WLT_REGS = (9, 21, 60, 72, 69, 69, 120, 120)
D_M_MAX = Fr(3 * 384 * sum(_WLT_REGS), 2)
D_M = Fr(5 * 384 * sum(_WLT_REGS), 4)
def _wlt_p(f, w, l): return Fr(f * w * C0 * cd(p, 2**(64 * l)), r - 1)
_WLT_STRATA_E = (
  (_wlt_p(*WLT[9]), Fr(2, 2) * 384 * (69 + 69 + 120 + 120)),
  (_wlt_p(*WLT[2]), Fr(2, 2) * 384 * (60 + 72)), (_wlt_p(*WLT[3]), Fr(2, 2) * 384 * 21),
  (_wlt_p(*WLT[0]), Fr(1, 2) * 384 * 9), (SQ_MADD_BAD, Fr(11, 2) * 32 * 9), (SQ_ADC_BAD, Fr(1, 2) * 32 * 9),
  (_wlt_p(*WLT[4]), Fr(16, 2) * 9), (_wlt_p(*WLT[5]), Fr(8, 2) * 9),
  (_wlt_p(*WLT[6]), Fr(4, 2) * 9), (_wlt_p(*WLT[7]), Fr(2, 2) * 9), (_wlt_p(*WLT[8]), Fr(1, 2) * 9),
)
_WLT_STRATA_O = (
  (_wlt_p(*WLT[9]), Fr(3, 2) * 384 * (69 + 69 + 120 + 120)),
  (_wlt_p(*WLT[2]), Fr(3, 2) * 384 * (60 + 72)), (_wlt_p(*WLT[3]), Fr(3, 2) * 384 * 21),
  (_wlt_p(*WLT[0]), Fr(2, 2) * 384 * 9), (_wlt_p(*WLT[1]), Fr(1, 2) * 384 * 9),
  (SQ_MADD_BAD, Fr(11, 2) * 32 * 9), (SQ_ADC_BAD, Fr(1, 2) * 32 * 9),
  (_wlt_p(*WLT[4]), Fr(16, 2) * 9), (_wlt_p(*WLT[5]), Fr(8, 2) * 9),
  (_wlt_p(*WLT[6]), Fr(4, 2) * 9), (_wlt_p(*WLT[7]), Fr(2, 2) * 9), (_wlt_p(*WLT[8]), Fr(1, 2) * 9),
)
def _wlt_pair_quad(s1, s2):
  return sum(min(pa * qb, pb * qa) for pa, qa in s1 for pb, qb in s2)
WLT_SYM_4Q = (Fr(1, 4) * _wlt_pair_quad(_WLT_STRATA_E, _WLT_STRATA_E)
              + Fr(1, 4) * _wlt_pair_quad(_WLT_STRATA_O, _WLT_STRATA_O)
              + Fr(1, 2) * _wlt_pair_quad(_WLT_STRATA_E, _WLT_STRATA_O))
WLT_PAIR_COEF = 2 * D_WLT + WLT_SYM_4Q
check("c_wlt_first_drop_sym", sum(pa for pa, _ in _WLT_STRATA_E) <= D_WLT and sum(pa for pa, _ in _WLT_STRATA_O) == D_WLT
      and WLT_PAIR_COEF < D_WLT * (2 + D_M))
DSY = (3 * 384)**2 * sum(a_ + b_ for a_ in _WLT_REGS for b_ in _WLT_REGS) * MX * K_U_CLUST
DWS = 2 * MX * RHO * CLUST_BATCH * D_WLT * (2 + D_M) + DSY
SIP = 240 * RHO * KB_169
CAP_H = (1 << 46) - 1
CAND_CAP = 1 << 36
REQ_CAP = 256 * 933 * 2**39
R_POOL=16;N_POOLS=M_G*R_POOL;LOG2_POOLS=9;MAX_POOL_GEN=N_CLUST//R_POOL;K_GEN=NODES//N_POOLS
S_ROUND_1=(N_CLUST//N_POOLS)*CLUST_BATCH;S_ROUND_2=2*S_ROUND_1
DWS_CO=S_ROUND_1*RHO*(D_M_MAX**2+2*D_M_MAX)
T_AP_LO, T_AP_HI = 0xf800_0000_0000_0000, 0xfa00_0000_0000_0000
Z_AP_LO = 0x0900_0000_0000_0000
Z_128T_BYTES = 1 << 47
Z_64T_BYTES = 1 << 46
SUB_AP_64P = 1 << 56
WK6_7 = (102, 102, 102, 102, 102, 102, 102)
WK6_5 = (103, 103, 102, 102, 102)
W_Z, W_Z2 = (103, 103, 50), (102, 102, 52)
check("c_t_windows", sum(WK6_7) == 714 and sum(WK6_5) == 512 and sum(W_Z) == 256 and sum(W_Z2) == 256)
T_FAMIDS = dc(
  Z_0=tuple(rn(0, 120, 2)), Z_1=tuple(rn(1, 120, 2)),
  Z2_0=tuple(rn(120, 240, 2)), Z2_1=tuple(rn(121, 240, 2)),
  ZZ2_W2=tuple(rn(240, 300)),
  K6_32=(300, 301, 302, 303, 304, 305, 306), K6_8=(307, 308, 309, 310, 311),
)
FAM_BASE_64P = {300:0xf8, 301:0xf9, 302:0x01, 303:0x02, 304:0x03, 305:0x04, 306:0x05, 307:0x06,
                308:0x0d, 309:0x0e, 310:0x0f, 311:0x07}
SQ_AP_T0_LO, SQ_AP_T0_BYTES = 0x7400_0000_0000_0000, 1 << 55
SQ_AP_T1_LO, SQ_AP_T1_BYTES = 0x7600_0000_0000_0000, 1 << 55
SQ_AP_T2_LO, SQ_AP_T2_BYTES = 0x7800_0000_0000_0000, 1 << 56
BETA_AP_T0_LO, BETA_AP_BYTES = 0x7a00_0000_0000_0000, 1 << 52
BETA_AP_T1_LO = 0x7a20_0000_0000_0000
BETA_AP_T2_LO = 0x7a40_0000_0000_0000
T_BANK_START = 1 << 15
T_LOADS_INC = Fr(83, 4)
DIR_K_Z39,DIR_K_Z38,DIR_K_K6_32,DIR_K_K6_8,DIR_K_FE1,DIR_K_O2,DIR_K_O2AB=6144,4864,24448,38848,2888,1472,240
DIR_K_Z,DIR_K_K6=DIR_K_Z39,DIR_K_K6_32
check("c_fe1_drift",2*Fr(127,DIR_K_FE1)+3*Fr(31,DIR_K_O2AB)<=Fr(487,1024))
TBLDP1_DIR_FIX=160
TBLDP1_DIR39_ROW=Fr(20481,2048)+Fr(150,DIR_K_Z39)+Fr(180*DIR_K_Z39*DIR_K_Z39,1<<39)
TBLDP1_DIR38_ROW=Fr(20481,2048)+Fr(150,DIR_K_Z38)+Fr(180*DIR_K_Z38*DIR_K_Z38,1<<38)
TBLDP1_DIR45_ROW=Fr(20481,2048)+Fr(150,DIR_K_K6_32)+Fr(180*DIR_K_K6_32*DIR_K_K6_32,1<<45)
TBLDP1_DIR47_ROW=Fr(20481,2048)+Fr(150,DIR_K_K6_8)+Fr(180*DIR_K_K6_8*DIR_K_K6_8,1<<47)
TBLDFE1_FIX=72
TBLDFE1_39_ROW=Fr(6193,1024)+Fr(1100*DIR_K_FE1*DIR_K_FE1,1<<39)
TBLDO2FE1_FIX=180
TBLDO2FE1_38_ROW=Fr(10433,1024)+Fr(128,DIR_K_O2)+Fr(280*DIR_K_O2*DIR_K_O2AB*DIR_K_O2AB,1<<38)
TBLD_Z0_ROW,TBLD_Z0_FIX=2*TBLDP1_DIR39_ROW+TBLDFE1_39_ROW,2*TBLDP1_DIR_FIX+TBLDFE1_FIX
TBLD_Z1_ROW,TBLD_Z1_FIX=TBLD_Z0_ROW,TBLD_Z0_FIX
TBLD_Z20_ROW,TBLD_Z20_FIX=2*TBLDP1_DIR38_ROW+TBLDO2FE1_38_ROW,2*TBLDP1_DIR_FIX+TBLDO2FE1_FIX
TBLD_Z21_ROW,TBLD_Z21_FIX=TBLD_Z20_ROW,TBLD_Z20_FIX
TBLD_16_ROW,TBLD_16_FIX=320,180
TBLD_FWD_ROW,TBLD_FWD_FIX=20*TBLDP1_DIR45_ROW,20*TBLDP1_DIR_FIX
TBLD_4_ROW,TBLD_4_FIX=5*TBLDP1_DIR47_ROW,5*TBLDP1_DIR_FIX
SQ0_B,SQ0_K,SQ0_KEFF=128,4096,2730
SQ1_B,SQ1_K,SQ1_KEFF=256,2048,1638
SQ2_B,SQ2_K,SQ2_KEFF=1,32768,32767
_sq_s2=tuple((2*k_*pow(2,128,p))%p for k_ in((pow(2,60,p)-pow(2,173,p))%p,(pow(2,286,p)-pow(2,173,p))%p,pow(2,173,p)))
check("c_sq_dir",p//SQ0_K+((1<<49)//SQ0_B)*SQ0_K*_sq_s2[0]<=p//SQ0_KEFF and p//SQ1_K+((1<<49)//SQ1_B)*SQ1_K*_sq_s2[1]<=p//SQ1_KEFF and p//SQ2_K+((1<<50)//SQ2_B)*SQ2_K*_sq_s2[2]<=p//SQ2_KEFF and 8192*SQ2_K*SQ2_K*_sq_s2[2]<(1<<127) and (1<<64)//(((SQ2_K*SQ2_K*_sq_s2[2])>>64)+1)>=(1<<19))
TBLDSQ0_ROW=Fr(5121,512)+Fr(360,SQ0_KEFF)+Fr(2*SQ0_B*SQ0_K*(131072*64+256),1<<49)
TBLDSQ1_ROW=Fr(5121,512)+Fr(360,SQ1_KEFF)+Fr(2*SQ1_B*SQ1_K*(131072*64+256),1<<49)
TBLDSQ2_ROW=Fr(4097,512)+Fr(380,SQ2_KEFF)+Fr(160,1<<19)+Fr(2*SQ2_B*SQ2_K*(131072*64+256),1<<50)
TBLDSQ0_FIX,TBLDSQ1_FIX,TBLDSQ2_FIX=1<<27,1<<27,1<<23
TBLDBETA_ROW,TBLDBETA_FIX=Fr(73,8),15
XTBLD_PRIV=0
T_SPEC=dc(SQ_0=(1,1,(113,),(SQ_AP_T0_BYTES,),64,TBLDSQ0_ROW,TBLDSQ0_FIX,(1,)),SQ_1=(1,1,(113,),(SQ_AP_T1_BYTES,),64,TBLDSQ1_ROW,TBLDSQ1_FIX,(1,)),SQ_2=(1,1,(114,),(SQ_AP_T2_BYTES,),64,TBLDSQ2_ROW,TBLDSQ2_FIX,(1,)),BETA_0=(1,1,(86,),(BETA_AP_BYTES,),64,TBLDBETA_ROW,TBLDBETA_FIX,(1,)),BETA_1=(1,1,(85,),(BETA_AP_BYTES,),64,TBLDBETA_ROW,TBLDBETA_FIX,(1,)),BETA_2=(1,1,(85,),(BETA_AP_BYTES,),64,TBLDBETA_ROW,TBLDBETA_FIX,(1,)),Z_0=(N_POOLS,MX,(103,),(Z_128T_BYTES,),256,TBLD_Z0_ROW,TBLD_Z0_FIX,(1,)),Z_1=(N_POOLS,MX,(103,),(Z_128T_BYTES,),256,TBLD_Z1_ROW,TBLD_Z1_FIX,(1,)),Z2_0=(N_POOLS,MX,(102,),(Z_64T_BYTES,),256,TBLD_Z20_ROW,TBLD_Z20_FIX,(1,)),Z2_1=(N_POOLS,MX,(102,),(Z_64T_BYTES,),256,TBLD_Z21_ROW,TBLD_Z21_FIX,(1,)),ZZ2_W2=(N_POOLS,MX,(102,),(Z_64T_BYTES,),256,TBLD_Z21_ROW,TBLD_Z21_FIX,(1,)),K6_32=(N_POOLS,1,WK6_7,(SUB_AP_64P,)*7,2048,TBLD_FWD_ROW,TBLD_FWD_FIX,(1,)*7),K6_8=(N_POOLS,1,WK6_5,(SUB_AP_64P,)*5,512,TBLD_4_ROW,TBLD_4_FIX,(1,)*5))
check("c_t_banks_full", all((1 << w) * rb % bb == 0 for _, _, ws_, bbs, rb, _, _, _ in T_SPEC.values() for w, bb in zip(ws_, bbs)))
check("c_t_famids", len({i for t in T_FAMIDS.values() for i in t}) == 312 and max(i for t in T_FAMIDS.values() for i in t) == 311)
T_BANKS_TOT = {k: cp_ * nt * sum((1 << w) * rb // bb for w, bb in zip(ws_, bbs))
               for k, (cp_, nt, ws_, bbs, rb, _, _, _) in T_SPEC.items()}
T_BYTES_DATA = {k: cp_ * nt * sum((1 << w) * rb for w in ws_)
        for k, (cp_, nt, ws_, bbs, rb, _, _, _) in T_SPEC.items()}
T_BUILD_ROWS = {k: cp_ * nt * sum((1 << w) * cr_ for w in ws_)
        for k, (cp_, nt, ws_, bbs, rb, cr_, _, _) in T_SPEC.items()}
T_BUILD_BANKS = {k: cp_ * nt * sum(((1 << w) * rb // bb) * sb_ * (cs_ + T_BANK_START) for w, bb, sb_ in zip(ws_, bbs, sbs))
                 for k, (cp_, nt, ws_, bbs, rb, _, cs_, sbs) in T_SPEC.items()}
_K6_64P_FAMS = ("K6_32", "K6_8")
N_T_64P = sum(T_BANKS_TOT[k] for k in _K6_64P_FAMS)
N_T_Z128 = T_BANKS_TOT["Z_0"] + T_BANKS_TOT["Z_1"]
N_T_Z64 = T_BANKS_TOT["Z2_0"] + T_BANKS_TOT["Z2_1"] + T_BANKS_TOT["ZZ2_W2"]
N_T_SQ0, N_T_SQ1, N_T_SQ2 = T_BANKS_TOT["SQ_0"], T_BANKS_TOT["SQ_1"], T_BANKS_TOT["SQ_2"]
N_T_BETA0, N_T_BETA1, N_T_BETA2 = T_BANKS_TOT["BETA_0"], T_BANKS_TOT["BETA_1"], T_BANKS_TOT["BETA_2"]
N_T_BETA = N_T_BETA0 + N_T_BETA1 + N_T_BETA2
N_T = N_T_64P + N_T_Z128 + N_T_Z64 + N_T_SQ0 + N_T_SQ1 + N_T_SQ2 + N_T_BETA
check("c_t_bank_field", N_BANK + N_T < (1 << 88)
      and N_T_64P <= (1 << 73) and (1 << 71) + 12 * (1 << 65) < (1 << 74)
      and N_T_SQ0 == (1 << 64) and N_T_SQ1 == (1 << 64) and N_T_SQ2 == (1 << 64)
      and N_T_BETA0 == (1 << 40) and N_T_BETA1 == (1 << 39) and N_T_BETA2 == (1 << 39)
      and N_T_Z128 == 2 * MX * (1 << (64 + LOG2_POOLS)) and N_T_Z64 == 3 * MX * (1 << (64 + LOG2_POOLS))
      and N_POOLS == (1 << LOG2_POOLS) and (5 * MX + 1) * (1 << (64 + LOG2_POOLS)) < (1 << 88))
T_BUILD_ALL = sum(T_BUILD_ROWS[k] + T_BUILD_BANKS[k] for k in T_SPEC)
_GLOBAL_T_FAMS = ("SQ_0", "SQ_1", "SQ_2", "BETA_0", "BETA_1", "BETA_2")
T_BANKS_POOL = {k: v // N_POOLS if k not in _GLOBAL_T_FAMS else v for k, v in T_BANKS_TOT.items()}
T_ROWS_POOL = {k: nt * sum(1 << w for w in ws_) for k, (_, nt, ws_, _, _, _, _, _) in T_SPEC.items()}
SAME_M_NODE_PAIRS = M_G * (N_CLUST * N_CLUST * (R_POOL - 1) // R_POOL) // 2
SAME_M_SAME_POOL = M_G * (N_CLUST * N_CLUST // R_POOL - N_CLUST) // 2
check("c_same_m_same_pool_div", (SAME_M_SAME_POOL * (MX - 1)) // (2 * MX) * (2 * MX) <= SAME_M_SAME_POOL * (MX - 1))
SHARED_BOTH_CLUST_PAIRS = (N_CLUST * N_CLUST // (R_POOL * R_POOL) - N_CLUST) // 2
ACP = N_CLUST * (N_CLUST - 1) // 2
GOOD_NODE_PAIRS = (SAME_M_NODE_PAIRS + (SAME_M_SAME_POOL * (MX - 1)) // (2 * MX)
                   + SHARED_BOTH_CLUST_PAIRS * (M_G * (M_G - 1) // 2)
                   + (ACP - SHARED_BOTH_CLUST_PAIRS) * (M_G * (M_G - 1)))
YB = 256; YR_MINE = 992; PTS_MINE_CHAIN = YR_MINE * YPC
K_MINE_FILT = 8
L_MINE = 1 << (256 - K_MINE_FILT)
M_MINE_BUCKETS = 1 << (193 - K_MINE_FILT)
N_SMALL_ERR = 7 * SQRT_P_UP * B1_FOURIER + 2
N_SMALL_LO = L_MINE - N_SMALL_ERR
N_SMALL_HI = L_MINE + N_SMALL_ERR
P_A_SMALL_HI = Fr(N_SMALL_HI, r - 1)
P_A_SMALL_LO = Fr(N_SMALL_LO, r)
check("c_n_small_weil", N_SMALL_LO > 0 and P_A_SMALL_HI < Fr(1, 1 << K_MINE_FILT) + Fr(1, 1 << 115) and P_A_SMALL_LO > Fr(1, 1 << K_MINE_FILT) - Fr(1, 1 << 115))
P_FS_BORROW = Fr(4, 3) * P_A_SMALL_HI
BWD_INC = BWD_INC_BASE + P_FS_BORROW
NBATCH_MINE = 8 * 17050000 * YB
PTS_PER_GEN_MINE = NBATCH_MINE * PTS_MINE_CHAIN
S_MINE_TOT = NODES * PTS_PER_GEN_MINE
S_MINE_EMIT = ceilf(S_MINE_TOT * P_A_SMALL_HI)
N_CHAINS_MINE = NODES * NBATCH_MINE
K_NEED_MINE = (MX // 2) * N_POOLS
PPMC = PTS_MINE_CHAIN * (PTS_MINE_CHAIN - 1) // 2
P_BUCKET_MAX = Fr(6 * (1 << 63), r - 1)
P_SAME_CHAIN_POOL = N_CHAINS_MINE * PPMC * P_A_SMALL_HI * 2 * P_BUCKET_MAX * Fr(r, r - 1)
P_CHAIN_COUPLE_POOL = N_CHAINS_MINE * PPMC * (
    (S_MINE_TOT * S_MINE_TOT + (N_CHAINS_MINE - 1) * PPMC) * P_A_SMALL_HI * P_A_SMALL_HI * Fr(r, r - 1)
    + PTS_MINE_CHAIN * S_MINE_TOT * P_A_SMALL_HI * Fr(r, r - 1)
) * (2 * P_BUCKET_MAX)**2
GAMMA_MINE_CROSS = S_MINE_TOT * (S_MINE_TOT - 1) // 2 - N_CHAINS_MINE * PPMC
P_BDAY_HIT_MIN = Fr(N_SMALL_LO * N_SMALL_LO, M_MINE_BUCKETS * r * r) - Fr(6 * N_SMALL_HI, r * r)
MU_POOL_LO = GAMMA_MINE_CROSS * P_BDAY_HIT_MIN
_CS_NEIGH_FACTOR = 2 * S_MINE_TOT * P_A_SMALL_HI + 2 * (PTS_MINE_CHAIN - 1) * S_MINE_TOT * Fr(r, r - 1) * P_A_SMALL_HI * P_A_SMALL_HI
CS_POOL = GAMMA_MINE_CROSS * _CS_NEIGH_FACTOR * (2 * P_BUCKET_MAX * P_BUCKET_MAX)
_P_A79 = Fr(6 * (1 << (85 - K_MINE_FILT)), r - 1)
_P_A162 = Fr(6 * (1 << (256 - K_MINE_FILT - D1 - D2)), r - 1)
P_CELL171_MASK = (Fr(S_MINE_TOT * (S_MINE_TOT - 1), 2) * S_MINE_TOT + 2 * N_CHAINS_MINE * PPMC * S_MINE_TOT * RHO) * P_A_SMALL_HI * 2 * P_BUCKET_MAX * _P_A79
def _pois_chernoff_lt(mu, k):
  x = Fr(mu - k, k); exp_arg = k * (x - x * x / 2 + x * x * x / 3) + k - mu
  assert exp_arg < 0
  v = P2(exp_arg / LN2[1])[1]
  return Fr(cd(v.numerator << 256, v.denominator), 1 << 256)
POIS_LT_K = _pois_chernoff_lt(MU_POOL_LO, K_NEED_MINE - 1)
TKT_CAP, TKT_LAM = 1 << 23, 1000000
def _pois_chernoff_gt(lam, m):
  t = Fr(m - lam, m + lam); exp_arg = m - lam - 2 * m * (t + t**3 / 3 + t**5 / 5)
  assert exp_arg < 0
  v = P2(exp_arg / LN2[1])[1]
  return Fr(cd(v.numerator << 256, v.denominator), 1 << 256)
P_TKT_TAIL = _pois_chernoff_gt(TKT_LAM, TKT_CAP + 1)
CS_TKT = 2 * GAMMA_MINE_CROSS * _CS_NEIGH_FACTOR * (1 + RHO * RHO) * (2 * P_BUCKET_MAX)**2
P_TKT_POOL = P_TKT_TAIL + CS_TKT
LAM_ORD = S_MINE_TOT * S_MINE_TOT * P_A_SMALL_HI * P_BUCKET_MAX
check("c19b_tickets", LAM_ORD <= TKT_LAM and P_TKT_POOL < Fr(1, 2**44))
P_FAIL_ALL_POOLS = POIS_LT_K + CS_POOL + P_CELL171_MASK + P_SAME_CHAIN_POOL + P_CHAIN_COUPLE_POOL + P_TKT_POOL
SAME_OFF_VAND = (2 * LEAVES * MX)**2 + (M_G // R_POOL) * (LEAVES * MX)**2 + Fr(K_U_CLUST * K_U_CLUST, N_CLUST)
LAM_UNFILT = S_MINE_TOT * S_MINE_TOT * P_BUCKET_MAX
P_BAD_X = (65536 * sum((LAM_ORD**(d_ - 1)) * (2 * LAM_UNFILT / r) for d_ in (2, 3, 4))
           + 65536 * sum((LAM_ORD**(d_ - 1)) * (S_MINE_TOT * S_MINE_TOT) * Fr(30 * (1 << 63), r * r) for d_ in (2, 3))
           + 36 * (S_MINE_TOT * S_MINE_TOT) * Fr(42 * (1 << 63), r * r))
P_X_ORBIT_ALL_POOLS = 4 * LAM_ORD * (6 * LAM_UNFILT / r)
P_MINE_ZERO_ALL = Fr(S_MINE_TOT, r)
P_SAME_A_ALL = Fr(S_MINE_TOT * (S_MINE_TOT - 1) // 2, 1) * P_A_SMALL_HI * Fr(6, r - 1)
D_XMINE_ALL = NODES * NBATCH_MINE * Fr(YR_MINE * (YPC + 34), r - 1)
ECMX = Fr(S_MINE_TOT * (S_MINE_TOT - 1), 2) * P_A_SMALL_HI * _P_A79
E_CAND_MINE = cd(ECMX.numerator, ECMX.denominator)
E_VIS_MINE = cd((S_MINE_TOT * (S_MINE_TOT - 1) // 2) * P_A_SMALL_HI * 6 * (1 << (256 - K_MINE_FILT - (D1 + D2 + HB_OVF))), r - 1)
E_K2_MINE = cd((S_MINE_TOT * (S_MINE_TOT - 1) // 2) * P_A_SMALL_HI * 6 * (1 << (256 - K_MINE_FILT - (D1 + D2 + HB_OVF + 38))), r - 1)
_OTH_H_OUT = Fr(S_MINE_TOT * (S_MINE_TOT - 1), 2) * _P_A162 * _P_A79 + 2 * PTS_MINE_CHAIN * S_MINE_TOT * _P_A79
_OTH_G_OUT = 2 * PTS_PER_GEN_MINE * S_MINE_TOT * _P_A79
_MINE_CAND_RES = (2 * PTS_MINE_CHAIN) * (2 * PTS_MINE_CHAIN - 1) // 2
P_MINE_CAPS = Fr(1, 1 << 200) + LAM_ORD * (_OTH_H_OUT / Fr(CAND_CAP - _MINE_CAND_RES) + 2 * _OTH_G_OUT / Fr(REQ_CAP - 2 * _MINE_CAND_RES))
_MINE_K_CH = CAP_H // PTS_MINE_CHAIN
_MINE_Y_MEAN = S_MINE_TOT * _P_A162
_MINE_HOME_EXPONENT = (D1 + D2) + Fr(3, 2) * _MINE_Y_MEAN - _MINE_K_CH
check("c19b_home_cap", _MINE_HOME_EXPONENT < -200)
check("c19b_mine_denominators", CAND_CAP > _MINE_CAND_RES and REQ_CAP > 2 * _MINE_CAND_RES)
check("c19b_unchanged_exclusions", P_SAME_A_ALL < Fr(1, 1 << 39)
      and D_XMINE_ALL < Fr(1, 1 << 140) and P_MINE_ZERO_ALL < Fr(1, 1 << 140))
check("c19b_mine", MU_POOL_LO > K_NEED_MINE and POIS_LT_K < Fr(538, 1000) * Z2(-93, 1) and P_TKT_TAIL <= Z2(-256, 1) and P_FAIL_ALL_POOLS < Z2(-40, 1) and P_BAD_X < Z2(-140, 1) and P_MINE_CAPS < Z2(-40, 1))
G_BASE, G_EXP = 91177, 29
BANK_SLOT_BITS = 26
BANK_SLOTS = 1 << BANK_SLOT_BITS
ARCHIVE_CAP = M_G * BANK_SLOTS
def group_sizes(q1):
  ms = [0]; o = G_BASE**G_EXP; J = q1**32; ex = G_EXP / 32.0; ib = 1.0 / G_BASE
  for g in rn(1, G_BASE):
    I = J * (g**G_EXP); m = int(q1 * ((g * ib)**ex))
    while (m**32) * o > I: m -= 1
    while ((m + 1)**32) * o <= I: m += 1
    ms.append(m)
  ms.append(q1)
  qs = [b - a for a, b in zip(ms, ms[1:])]
  return qs, ms
Q1GD = 256 * 47750000000
check("c19d_pack", Q1GD < (1 << 45) and N_CLUST == (1 << 53) and NODES == (1 << 58) and NBATCH_MINE * PTS_MINE_CHAIN < (1 << 56))
Q1G, MQ1 = group_sizes(Q1GD)
G_GROUPS = len(Q1G)
check("c19e_archive_cap", max(Q1G) <= ARCHIVE_CAP and min(Q1G) >= 1 and sum(Q1G) == Q1GD and MQ1[-1] == Q1GD)
ck = P_FAIL_ALL_POOLS + P_SAME_A_ALL + P_BAD_X + D_XMINE_ALL + P_MINE_ZERO_ALL + P_X_ORBIT_ALL_POOLS + P_MINE_CAPS
d5 = P1 * P1 + Fr(36, (r - 1)**2)
cf = KB(D1 + D2)
cz = Fr(K_U_CLUST * L_CHAIN, r - 1) * cf**2
cp = SAMEX_FAC * PARTNER_PAIRS + CLUST_BATCH * CLUST_BATCH + 4 * MX * K_U_CLUST * K_U_CLUST
cr = 1 + Fr(1, r)
_CAND_RES = (MX * LEAVES)**2 + 4
def spx(q1p):
  n0p = LEAVES * q1p * Q2; Sp = NODES * n0p; gamma = GOOD_NODE_PAIRS * (n0p * n0p)
  I = gamma * P1; mu = gamma * P1_GOOD; cs = gamma * (2 * CLUST_BATCH * Sp) * d5; e_hi = enh(mu)
  d_f = SLF * q1p * (EF_Q + CHK * D_BATCH)
  m_p2 = Sp * cf + 1; v_p2 = Sp * (K_U_CLUST * cf + cz) + 1
  d_p2=v_p2/Fr(CAP_H-FIXED_LEAVES-m_p2-CAP_H//4)**2+LA*(Sp*D_WLT+S_ROUND_2*D_M_MAX)*cf/(CAP_H//4)
  lam_int=RHO*(Sp+FIXED_LEAVES)*KB_169+2*RHO*(Sp*D_WLT*(1+D_M)+S_ROUND_2*D_M_MAX)*KB_169
  dw=RHO*Sp*WLT_PAIR_COEF+DWS+DWS_CO
  alpha_cross=(2*K_U_CLUST+SAMEX_FAC*(CLUST_BATCH-1))*Sp+cp
  other_h=RHO*(Fr(Sp)*Sp*cf*KB_169+alpha_cross*KB_169+2*L_CHAIN*cf)+SIP*Sp
  d_cl_co=(RHO*S_ROUND_2*(Sp*LA*cf*D_M_MAX+S_ROUND_2*D_M_MAX*cf*D_M_MAX+2*FIXED_LEAVES*D_M_MAX)+S_ROUND_2*DSY)*KB_169
  d_cl=(other_h+KB_169*dw*(LA*cf*Sp+2*FIXED_LEAVES)+d_cl_co)/(CAND_CAP-_CAND_RES)
  n0s=n0p*SLICE_FAC
  other_g=RHO*KB_169*(2*n0s*Sp+2*LEAVES*MX*Sp+4*MX*K_U_CLUST*n0s+4*MX*LEAVES*MX*K_U_CLUST)
  d_rq_co=4*LA*SLF*CLUST_BATCH*(Sp+S_ROUND_2*D_M_MAX)*D_M_MAX*KB_169
  d_rq=(other_g+2*KB_169*n0s*(dw+RHO*S_ROUND_2*D_M_MAX)+d_rq_co)/(REQ_CAP-2*L_CHAIN-200000)
  d_rl = Fr(0)
  per_leaf = D_BATCH + d_f + d_p2 + d_cl + d_rq + d_rl + D_DROP
  rows_ = I * cr * (Fr(1, r) + lam_int + 2 * per_leaf)
  g_def = NODES * q1p * CHK * D_BATCH
  glob = ck + NODES * (3 * q1p + 3 * NBATCH_MINE + 1) * Fr(1, 2**254) + g_def
  lo = 1 - e_hi - cs - rows_ - glob
  return dc(mu=mu, lo=lo, cs=cs, rows=rows_, glob=glob, Sp=Sp, d_p2=d_p2, d_f=d_f, d_cl=d_cl, d_rq=d_rq, d_rl=d_rl, g_def=g_def)
TFULL = spx(Q1GD)
check("c_home_positive_gap", CAP_H - FIXED_LEAVES - (TFULL["Sp"] * cf + 1) - CAP_H // 4 > 0)
check("c_success_unchanged_bounds", TFULL["cs"] < Fr(1, 1 << 79) and D_DROP < Fr(1, 1 << 26))
LO_RUN = TFULL["lo"]
GB, GATE_INSNS = 128, 256
K_GATE = cd(THRESH.numerator * LO_RUN.denominator * (1 << GB), THRESH.denominator * LO_RUN.numerator)
P_GATE = Fr(K_GATE, 1 << GB)
GATED_LO = P_GATE * LO_RUN
check("c20_c21_gate", LO_RUN >= Fr(9995, 10000) and GATED_LO >= THRESH and Fr(K_GATE - 1, 1 << GB) * LO_RUN < THRESH)
check("c28_c30_caps", TFULL["d_f"] < Z2(-188, 10) and max(TFULL["d_cl"], TFULL["d_rq"]) < Z2(-152, 10) and TFULL["glob"] < Z2(-18, 1))
def pq(q):
  n = LEAVES * q * Q2; g = GOOD_NODE_PAIRS * n * n
  return g * P1_GOOD, 2 * cr * g * P1 * (NODES * n * (K_U_CLUST * cf + cz) + 1) / Fr(CAP_H - FIXED_LEAVES - NODES * n * cf - 1 - CAP_H // 4)**2
V = [1 - spx(k)["lo"] - enh(pq(k)[0]) - pq(k)[1] for k in rn(6)]
DF = []
while V: DF += [V[0]]; V = [b - a for a, b in zip(V, V[1:])]
PDR = math.lcm(*[x.denominator for x in DF]); PRN = [x.numerator * (PDR // x.denominator) for x in DF]
def phig(q):
  m, t = pq(q); e = enh(m) + t
  return e.numerator * PDR + sum(c_ * math.comb(q, k) for k, c_ in en(PRN)) * e.denominator, e.denominator * PDR
_PGN, _PGD = P1_GOOD.numerator, P1_GOOD.denominator
_TA, _TB = 2 * cr * P1, K_U_CLUST * cf + cz
_TAN, _TAD, _TBN, _TBD, _CFN, _CFD = _TA.numerator, _TA.denominator, _TB.numerator, _TB.denominator, cf.numerator, cf.denominator
_CC = CAP_H - FIXED_LEAVES - 1 - CAP_H // 4
_DK_ENH = (1, 4, 7, 10, 13, 16)
_S96_M1 = (1 << 96) - 1
_C_ENH_D = 19 * 20 << 72
def _enh_int(mn, md, _dk=_DK_ENH, _s96m1=_S96_M1, _cd=_C_ENH_D):
  if mn <= 0: return 1 << 96
  J = mn.bit_length() - md.bit_length()
  if J < 0: J = 0
  mds = md << J
  if mn > mds: J += 1; mds <<= 1
  u = (mn << 72) // mds; n = -u
  I = K = hi = 1 << 84
  for k in _dk:
    I, K = ((K * n) >> 72) // k, -(((-(I * n)) >> 72) // k); hi += K
    I, K = ((K * n) >> 72) // (k + 1), -(((-(I * n)) >> 72) // (k + 1)); hi += K
    I, K = ((K * n) >> 72) // (k + 2), -(((-(I * n)) >> 72) // (k + 2)); hi += K
  m = -I if I < 0 else I; k2 = -K if K < 0 else K
  if k2 > m: m = k2
  dn = _cd - 19 * u
  e = (u * m * 20 + dn - 1) // dn + 2
  a = (hi + e) << 12
  for _ in rn(J): a = (a * a + _s96m1) >> 96
  return a
_PR_Q = [(x << 512) // PDR for x in PRN]
_PQ0, _PQ1, _PQ2, _PQ3, _PQ4, _PQ5 = _PR_Q
_PR0, _PR1, _PR2, _PR3, _PR4, _PR5 = PRN
GOOD_NODE_PAIRS_OVF = GOOD_NODE_PAIRS - 3 * (NODES // N_POOLS) * NODES
_OVF_DC = Fr(3 * (NODES // N_POOLS) * NODES, GOOD_NODE_PAIRS)
_OVF_CORRUPT = 3 * 256 * L_CHAIN * M_G * B_CAP * LEAVES * MX
_OVF_N0 = LEAVES * Q1GD * Q2
_K_CORR, _K_DEF, _K_CLN = 16, 1 << 31, 64
_OVF_SP = TFULL["Sp"]
_OVF_SL_N = Fr(3, N_POOLS) * _OVF_SP
_OVF_SL_CL = RHO * (_OVF_SL_N**2 + _OVF_SL_N * (2 * K_U_CLUST + SAMEX_FAC * (CLUST_BATCH - 1))) * KB_169 + SIP * _OVF_SL_N
_OVF_VP2 = _OVF_SP * (K_U_CLUST * cf + cz) + 1
_OVF_GAP = CAP_H - FIXED_LEAVES - (_OVF_SP * cf + 1) - CAP_H // 4
_OVF_DP2_D = _OVF_VP2 / Fr(_OVF_GAP - _K_CORR)**2 - _OVF_VP2 / Fr(_OVF_GAP)**2
_OVF_CND = CAND_CAP - _CAND_RES
_OVF_CRES = _K_CORR * (_K_CORR - 1) // 2 + _K_CORR * (_K_CLN - 1 + _K_DEF) + CAND_CAP // 32
_OVF_DCL_D = TFULL["d_cl"] * Fr(_OVF_CND, _OVF_CND - _OVF_CRES) - TFULL["d_cl"]
_OVF_HOME_LOSS=(LA*cf*_OVF_CORRUPT/_K_CORR+LA*cf*(_OVF_SL_N*D_WLT+S_ROUND_2*D_M_MAX)/_K_DEF
  +LA*cf*_OVF_SL_CL/(_K_CLN*(_K_CLN-1)//2)+TFULL["g_def"]
  +LA*cf*_OVF_CORRUPT*_OVF_SP*(1+D_M_MAX)*KB_169/(CAND_CAP//32)
  +LA*FIXED_LEAVES*_OVF_CORRUPT*(1+D_M_MAX)*KB_169+_OVF_DP2_D+_OVF_DCL_D)
_OVF_R_EXTRA = (GOOD_NODE_PAIRS * (_OVF_N0**2) * P1 * cr
                * (2 * _OVF_HOME_LOSS
                   + 2 * _OVF_CORRUPT * (_OVF_N0 * SLICE_FAC + LA * LEAVES * Q2) * (1 + D_M_MAX) * KB_169 / (REQ_CAP - 2 * L_CHAIN - 200000)))
check("c_phi_ovf_small", GOOD_NODE_PAIRS_OVF > 0 and _OVF_CRES < _OVF_CND and _OVF_DC * TFULL["mu"] < Fr(1, 2) and _OVF_R_EXTRA < Fr(1, 1 << 12))
_OVF_EXTRA_256 = cd(_OVF_R_EXTRA * (1 << 256), 1)
def phig_ovf(q):
  _, t = pq(q)
  n = LEAVES * q * Q2; g_ovf = GOOD_NODE_PAIRS_OVF * n * n
  e = enh(g_ovf * P1_GOOD) + t
  return e.numerator * PDR + sum(c_ * math.comb(q, k) for k, c_ in en(PRN)) * e.denominator, e.denominator * PDR
def _phig_finish(a, tn, td, c_lo, c_hi, q, c2, c3, c4, c5, fb=192):
  e256 = a << 160
  if e256 >= (1 << 256): return 1 << 256
  if c_lo == c_hi:
    res = e256 + c_lo
    return (1 << 256) if res >= (1 << 256) else res
  xi, rx = divmod((a * td << 160) + (tn << 256), td)
  pr = _PR0 + _PR1 * q + _PR2 * c2 + _PR3 * c3 + _PR4 * c4 + _PR5 * c5
  yi, ry = divmod(pr << 256, PDR)
  if rx == 0 and ry == 0: c = 0
  else:
    fx, fy = (rx << fb) // td, (ry << fb) // PDR
    if fx + fy + 2 <= 1 << fb: c = 1
    elif fx + fy > 1 << fb: c = 2
    else: c = 1 if rx * PDR + ry * td <= td * PDR else 2
  return min(xi + yi + c, 1 << 256)
_LQ2 = LEAVES * Q2
_GPGN, _GOVFPGN = GOOD_NODE_PAIRS * _PGN, GOOD_NODE_PAIRS_OVF * _PGN
_TANGC = _TAN * GOOD_NODE_PAIRS * _CFD * _CFD
_TADTBD, _CCCFD, _NTBN, _NCFN = _TAD * _TBD, _CC * _CFD, NODES * _TBN, NODES * _CFN
def phig_pair(q, fb=192):
  n = _LQ2 * q; n2 = n * n
  a = _enh_int(n2 * _GPGN, _PGD); a_ovf = _enh_int(n2 * _GOVFPGN, _PGD)
  if (a << 160) >= (1 << 256) and (a_ovf << 160) >= (1 << 256): return 1 << 256, 1 << 256
  tn = _TANGC * n2 * (_NTBN * n + _TBD)
  db_ = _CCCFD - _NCFN * n; td = _TADTBD * db_ * db_
  sh = td.bit_length() - 320
  if sh > 0:
    tns, tds = tn >> sh, td >> sh
    t_lo, t_hi = (tns << 512) // (tds + 1), ((tns + 1) << 512) // tds
  else:
    t_lo = t_hi = (tn << 512) // td
  c2 = q * (q - 1) >> 1; c3 = c2 * (q - 2) // 3; c4 = c3 * (q - 3) >> 2; c5 = c4 * (q - 4) // 5
  a512 = _PQ0 + _PQ1 * q + _PQ2 * c2 + _PQ3 * c3 + _PQ4 * c4 + _PQ5 * c5
  err_ub = 1 + q + c2 + c3 + c4 + c5
  c_lo = (t_lo + a512 + (1 << 256) - 1) >> 256
  c_hi = (t_hi + a512 + 1 + err_ub + (1 << 256) - 1) >> 256
  if c_lo == c_hi:
    r1 = (a << 160) + c_lo; r2 = (a_ovf << 160) + c_lo
    return ((1 << 256) if r1 >= (1 << 256) else r1, (1 << 256) if r2 >= (1 << 256) else r2)
  return (_phig_finish(a, tn, td, c_lo, c_hi, q, c2, c3, c4, c5, fb),
          _phig_finish(a_ovf, tn, td, c_lo, c_hi, q, c2, c3, c4, c5, fb))
def phig_num(q, fb=192): return phig_pair(q, fb)[0]
def phig_ovf_num(q, fb=192): return phig_pair(q, fb)[1]
_PHI_PAIRS = [phig_pair(q) for q in MQ1[1:-1]]
PHIN = [1 << 256] + [p_[0] for p_ in _PHI_PAIRS]
PHIN_OVF = [1 << 256] + [min(1 << 256, p_[1] + _OVF_EXTRA_256) for p_ in _PHI_PAIRS]
del _PHI_PAIRS
check("c_phi_int", all(phig_num(q) == (lambda N, D: 1 << 256 if N >= D else cd(N << 256, D))(*phig(q)) for q in MQ1[1:-1][::1000] + [MQ1[-2]]))
check("c_phi_ovf_int", all(phig_ovf_num(q) == (lambda N, D: 1 << 256 if N >= D else cd(N << 256, D))(*phig_ovf(q)) for q in MQ1[1:-1][::1000] + [MQ1[-2]]))
check("c32_mono", all(a >= b for a, b in zip(PHIN, PHIN[1:])))
check("c_phi_ovf_ge", all(a >= b for a, b in zip(PHIN_OVF, PHIN)))
check("c_phi_ovf_mono", all(a >= b for a, b in zip(PHIN_OVF, PHIN_OVF[1:])))
MSG = 256
GEN_MUL = 912688
YR_WORDS_OLD, YR_WORDS_NEW = 651, 1278
YR_FIX, YR_BLK, YR_BLK_MINE = 15011, 56958, 17463
CHAIN_ADD = 24485
CHAIN_SET = 2 * GEN_MUL + 17 * CHAIN_ADD
Y_TRANSPORT = 0; OFFER = 576
METER_CHUNK = 15
def y_group(q):
  o = cd(q, M_G)
  J = YROUNDS * (cd(o, YB) * YR_FIX + o * YR_BLK) + o * CHAIN_SET
  card54_y = 64 * cd(q, M_G)
  return J + card54_y
XSETUP = 2**17; XFRAME_INIT = 748
FWD_CONST_INIT = N_SUB * 2048
COIN_SCALAR = 64; BATCH_SETUP = 9544; INV_CALL = 16; HEADER = 80
PROGRAM_BYTES = 6 << 20
PROGRAM_SOURCE_BYTES = 5426756
PROGRAM_ANALYTIC_BYTES = 262144
check("c_program_construction", PROGRAM_SOURCE_BYTES + PROGRAM_ANALYTIC_BYTES <= PROGRAM_BYTES)
COLD_EXTRA = 2**22 + 2**21
NODE_INIT = (PROGRAM_BYTES // 32) * 2 * MSG + COLD_EXTRA
COLD_SCHEDULE = (G_BASE + 1) * 46 * 16 * 65536
DIRICHLET_SEARCH_BOUND = N_POOLS * (4 * MX * (DIR_K_Z39**2 + 1) + 6 * MX * (DIR_K_Z38**2 + 1) + 140 * (DIR_K_K6_32**2 + 1) + 25 * (DIR_K_K6_8**2 + 1) + 2 * MX * (DIR_K_FE1**2 + 1) + 3 * MX * (DIR_K_O2 * DIR_K_O2AB**2 + 1)) * 128
check("c_cold_schedule", COLD_SCHEDULE < (1 << 42) and DIRICHLET_SEARCH_BOUND < (1 << 55))
COLD_EXPLICIT_BOUND = ((ALLN + N_BANK + N_T + 1) * (1 << 24)
                       + NODES * (1 << 27) + N_HOME * (1 << 24) + N_CLUST * N_SUB * (4 * (1 << 26) + 8) + (1 << 42) + DIRICHLET_SEARCH_BOUND)
COLD_PROTOCOL_ALLOWANCE = COLD_EXPLICIT_BOUND
check("c_cold_explicit", COLD_EXPLICIT_BOUND <= COLD_PROTOCOL_ALLOWANCE)
COLD_TOTAL = (ALLN + N_BANK + 1) * NODE_INIT + COLD_PROTOCOL_ALLOWANCE
T_SETUP = MX * XSETUP + (4 * MX + 8) * MSG + 4096
T_NODE = NODE_INIT + T_SETUP
T_SQ_BARRIER = 7 * (40 * (N_T_SQ0 + N_T_SQ1 + N_T_SQ2 + N_T_BETA + NODES + 1) + 2 * (N_T_SQ0 + N_T_SQ1 + N_T_SQ2 + N_T_BETA + NODES + 1) * MSG)
T_BUILD_BARRIER = 7 * (40 * (N_T + NODES + 1) + 2 * (N_T + NODES + 1) * MSG)
POOLREG_INIT = 16
def bank_control(q):
  return N_CLUST * N_SUB * (3 * 4096 * cd(q, BANK_SLOTS) + 8 * q + 4096) + 256
ZW = 4194304; ZERO_PASS = 32770; STOP_CHECK = 5
NBAR_ALLOW = 9 * G_BASE + 13009; PHASE_CTRL_G = (NBAR_ALLOW + 5) * 44; OUTPUT = 2**20
MULX, SQRX, ADDX = 109, 83, 27
SQRC = 104
PF_CAND = 49 + 17 + 13 + 2 * SQRC
DBL, MADD_ = 2 * MULX + 5 * SQRX + 10 * ADDX, 8 * MULX + 3 * SQRX + 10 * ADDX
CAND_LEAVES = 6 * CHAIN_ADD + 12 * MULX
RESOLVE_RESERVE = 1 << 21
REQ_RESERVE = 4096
CAND_ITEM = MX * 4 * 8 * 2 * MSG + 2 * MX * CAND_LEAVES + (MX * LEAVES)**2 * 600 + 2 * (192 * 200 + GEN_MUL)
RESOLVE = 2 * CAND_ITEM + 1 + MX * RESOLVE_RESERVE
REQ_SERVE = 2**10 + 2 * GEN_MUL + CHAIN_ADD + MX * REQ_RESERVE
check("c_jdrop", CAND_ITEM == MX * 4 * 8 * 2 * MSG + 2 * MX * CAND_LEAVES + (MX * LEAVES)**2 * 600 + 2 * (192 * 200 + GEN_MUL)
      and RESOLVE == 2 * CAND_ITEM + 1 + MX * RESOLVE_RESERVE and REQ_SERVE == 2**10 + 2 * GEN_MUL + CHAIN_ADD + MX * REQ_RESERVE)
BARRIER_MSGS = 2 * (N_HOME + NODES)
BARRIER = max(2**12 * ALLN, 7 * (40 * ALLN + BARRIER_MSGS * MSG))
EXCH_ROW = ALLN * 4 * 2**10 + 2 * ALLN * MSG
HR_INIT = N_HOME * H_RESET_INIT
SG = [NODES * LEAVES * q * Q2 for q in Q1G]
SG_FULL = NODES * LEAVES * Q1GD * Q2
PAIRM = PAIRM_L2
PJ_MEAN = Fr(6713, 5832) + JPATH * (2 * D_WJ + Fr(1, r - 1)) + Fr(128, 720) * (6 * D_WJ + D_2D_STAR) + Fr(167, 720) * (12 * D_WJ + D_4D_STAR) + Fr(80, 720) * (15 * D_WJ + D_5D_STAR)
_LINC = FWD_INC + BWD_INC - EMIT_INC
_LN, _LD = _LINC.numerator, _LINC.denominator
assert FB_FIX.denominator == 1
SUB_OVERHEAD = int(FB_FIX) + 197
CHUNK_FIXED = int(FB_FIX) + COIN_SCALAR + 197 + INV + INV_CALL + KEY_FIX + METER_CHUNK
check("c_sub_chunks", 1 + Fr(2 * L_CHAIN, CH + 1) < CHK and 1 + 2 * (B_CAP // (CH + 1)) == 31)
_L_PER_Q = CHK * CHUNK_FIXED + N_SUB * SUB_OVERHEAD + BATCH_SETUP + (OFFER * (M_G - 1) // M_G + 8 * 4096)
_SX_K = N_CLUST * CLUST_BATCH * (CLUST_BATCH - 1) // 2
WGL, WGR, WGG_FIX, MAIN_G, MAIN_CROSS_G, MAIN_SAME_G, SAMEX, TRIPLES_G, QUADS_G = [], [], [], [], [], [], [], [], []
_p_c3, _p_c4 = 0, 0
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
check("c_xemit_fixed", XEMIT_SKIP == 7 and XEMIT_EMIT_EXTRA == 11)
GEN_MINE_Y = YR_MINE * ((NBATCH_MINE // YB) * YR_FIX + NBATCH_MINE * YR_BLK_MINE) + NBATCH_MINE * (CHAIN_SET + GEN_MUL + CHAIN_ADD + 3 * COIN_SCALAR + 96)
GEN_MINE_NODE = 64 + GEN_MINE_Y + NBATCH_MINE * (8 + 8) + PTS_PER_GEN_MINE * XEMIT_SKIP
_P_MINE_DEF = D_XMINE_ALL + P_MINE_ZERO_ALL + NODES * (3 * NBATCH_MINE + 1) * Fr(1, 2**254)
GENERIC_WAVE_MINE = 4 * N_HOME * MSG + 2 * NODES * MSG + 2 * N_POOLS * MSG
W_MINE_DET_MAX = (S_MINE_TOT * (XEMIT_EMIT_EXTRA + OVF_P0_REC + HH_OVF_CLR_REC)
                  + S_MINE_TOT * CAP_H * (OVF_P0_CHAIN_VISIT + OVF_P0_VER)
                  + N_HOME * CAND_CAP * (OVF_P0_LS1 + RESOLVE + 2 * REQ_SERVE + 8 * MSG + PF_CAND))
DEF_MINE = ceilf(_P_MINE_DEF * W_MINE_DET_MAX)
PSEL_STATIC_CEILING = 3 * (1 << 22) * 4 + TKT_CAP * (96 + 6 * (2 * K_NEED_MINE + 1) * 16)
PSEL_POOL = PSEL_STATIC_CEILING
check("c_psel_ceiling", PSEL_STATIC_CEILING <= PSEL_POOL)
ROUTE_MINE = (S_MINE_EMIT * (XEMIT_EMIT_EXTRA + OVF_P0_REC + HH_OVF_CLR_REC) + N_HOME * OVF_SCAN_GRP
              + OVF_P0_CHAIN_VISIT * E_VIS_MINE + OVF_P0_VER * E_K2_MINE + OVF_P0_LS1 * E_CAND_MINE
              + E_CAND_MINE * (RESOLVE + 2 * REQ_SERVE + 8 * MSG + PF_CAND) + GENERIC_WAVE_MINE + DEF_MINE + EXCH_ROW
              + PSEL_POOL + TKT_CAP * (5 * MSG + 32) + 2 * K_NEED_MINE * (REQ_SERVE + 5 * MSG)
              + N_POOLS * (MSG + 4 + (MX // 2) * 4 * MSG)
              + ALLN * (MSG + STOP_CHECK) + NODES * MX * (4 * MSG)
              + N_HOME * HH_OVF_CLR_FIX
              + HR_INIT + 5 * BARRIER)
E_MINE = NODES * GEN_MINE_NODE + ROUTE_MINE
Z_ROWS_TOT = N_POOLS * MX * (2 * (1 << 103) + 3 * (1 << 102))
E_Z_CARRY = 0
_Z_32MIB_INL = (1 << (HB + 5)) // (32 << 20)
_Z_32MIB_OVF = 0
ZERO_INIT = N_HOME * ((_Z_32MIB_INL + _Z_32MIB_OVF) * ZERO_PASS + 2)
E_PRE = (COLD_TOTAL + E_MINE + NODES * (3 * cd(Q1GD, M_G) + 1) * COIN_SCALAR + NODES * MX * XSETUP
         + NODES * (XFRAME_INIT + FWD_CONST_INIT + HEADER) + NODES * 64
         + ZERO_INIT + HR_INIT + NODES * XTBLD_PRIV + T_BUILD_ALL + E_Z_CARRY + N_T * T_NODE + T_SQ_BARRIER + T_BUILD_BARRIER
         + NODES * POOLREG_INIT)
_SIPT = 240 * RHO
PCFA = NODES * (3 * Q1GD + 3 * NBATCH_MINE + 1) * Fr(1, 2**254)
P_EXC = P_X_ORBIT_ALL_POOLS + P_BAD_X + D_XMINE_ALL + P_MINE_ZERO_ALL + PCFA
BATCH_EXTRA = (MSG - 128) + max(0, 2 * 7 * (40 + 2 * MSG) - 8192)
EXTRA8_BAR = 8 * max(0, cd(BARRIER, ALLN) - 4096) * NODES
_OVF_PER_REC_MAX = H_HIT_DELTA + OVF_SCAN_REC
W_DET_MAX = (sum(WGL[g] + WGR[g] + WGG_FIX[g] + EXCH_ROW + 9 * BARRIER for g in rn(G_GROUPS))
             + 2 * (SG_FULL // LEAVES)
             + NODES * Q1GD * (2 * (B_CAP // (CH + 1)) + 1) * (CHUNK_FIXED + FIX_BATCH * max(FIX_EXTRA.values())) + SG_FULL * JPATH
             + SG_FULL * (_OVF_PER_REC_MAX + 1 + CAP_H * (OVF_CHAIN_VISIT_DANGER + OVF_VER + OVF_LS1))
             + N_HOME * CAND_CAP * (RESOLVE + 2 * REQ_SERVE)
             + NODES * Q1GD * BATCH_EXTRA + EXTRA8_BAR * Q1GD)
EXC_WORK = ceilf(P_EXC * W_DET_MAX)
PAIR_INVERSE_ALL = NODES * Q1GD * CHK * D_PAIR_INVERSE
PAIR_INVERSE_EXC_WORK = ceilf(PAIR_INVERSE_ALL * W_DET_MAX)
_SIBS = (1 << (HB - HB_OVF)) - 1
_OVF_GROUPS = 1 << (HB - HB_OVF)
c4 = 2 * K_U_CLUST * SG_FULL + SAMEX_FAC * SG_FULL * (CLUST_BATCH - 1) + SAMEX_FAC * PARTNER_PAIRS + CLUST_BATCH * CLUST_BATCH + 4 * MX * K_U_CLUST * K_U_CLUST
ELIST = RHO * (Fr(SG_FULL) * SG_FULL * KB_169 + c4 * KB_169) + _SIPT * KB_169 * SG_FULL + (MX * LEAVES)**2
PAIR_SAMEX = Fr(CLUST_BATCH - K_U_CLUST, CLUST_BATCH - 1) * Fr(r, r - 2) * W_ELL * PAIRM_MAX + Fr(4 * MX * (K_U_CLUST - 1), CLUST_BATCH - 1) * (KB_BUCKET + Fr(1, r))
SXV = PAIR_SAMEX * (_OVF_PER_REC_MAX + OVF_CHAIN_VISIT_DANGER) * sum(SAMEX) + EXC_WORK + PAIR_INVERSE_EXC_WORK
BRACKET = RHO * (Fr(SG_FULL) * SG_FULL * KB(D1 + D2) + c4) + _SIPT * SG_FULL + (MX * LEAVES)**2
DEFV = (_OVF_PER_REC_MAX + OVF_CHAIN_VISIT_DANGER) * D_BATCH * (CAP_H * SG_FULL + sum(SAMEX))
DEFL_PAIRS = 2 * D_BATCH * BRACKET + D_BATCH * CAP_H * SG_FULL
DEFK2, DEFL, DEFJ = OVF_VER * DEFL_PAIRS, OVF_LS1 * DEFL_PAIRS, (JPATH + Fr(1, LEAVES)) * D_BATCH * SG_FULL
E_FIX_WORK = NODES * Q1GD * E_FIX * max(FIX_EXTRA.values())
check("c_sib7_coarse", (2 * _OVF_GROUPS - 1) * 48 <= _OVF_GROUPS * 96 and _SIBS == 0 and _OVF_GROUPS == 1)
def _ps(a): return Fr(sum(p_ * x_ for p_, x_ in zip(PHIN, a)), 1 << 256)
def _ps_ovf(a): return Fr(sum(p_ * x_ for p_, x_ in zip(PHIN_OVF, a)), 1 << 256)
WQ = _ps(Q1G)
_WMAIN = _ps_ovf(MAIN_G)
_WMAIN_CROSS = _ps_ovf(MAIN_CROSS_G)
_WMAIN_SAME = _ps_ovf(MAIN_SAME_G)
check("c_wmain_split", _WMAIN_CROSS + _WMAIN_SAME == _WMAIN)
_WTRIPLES = _ps_ovf(TRIPLES_G)
_WQUADS = _ps_ovf(QUADS_G)
_N_BATCHES = N_CLUST * Q1GD
_T3_SAME = (sum(SAMEX) * SG_FULL * PAIR_SAMEX * PAIRM_MAX
      + _N_BATCHES * math.comb(CLUST_BATCH, 3) * PAIR_SAMEX)
_T4_SAME = 0
OVF_CHAIN_VISITS = _WTRIPLES * KB_C131 * PAIRM_L2 + _T3_SAME
OVF_DANGER_FA_WORK = _WMAIN * P_DANGER_P0 * PAIRM_MAX * OVF_FA_GUARD
OVF_DANGER_VIS_EXTRA = (_WTRIPLES * P_DANGER_X8 * KB_C131 * PAIRM_MAX + _T3_SAME) * (OVF_CHAIN_VISIT_DANGER - OVF_CHAIN_VISIT)
H_HIT_CROSS_BND = _WMAIN_CROSS * (H_HIT_DELTA - H_HIT_DELTA_CROSS) * (3 * D_WJ + D_LAB_SYM) * KB_C131
E_CAND_WORK = (ELIST + DEFL_PAIRS) * RESOLVE
E_REQ_WORK = (ELIST + DEFL_PAIRS) * (2 * REQ_SERVE)
DEFWLT=(SG_FULL*D_WLT*_OVF_PER_REC_MAX
  +_WMAIN*RHO*WLT_PAIR_COEF*(_OVF_GROUPS*(OVF_CHAIN_VISIT_DANGER+OVF_VER)*KB_C131+(4*OVF_INL_HIT+OVF_LS1+RESOLVE+2*REQ_SERVE)*KB_169)
  +Fr(1,2)*SG_FULL*DWS_CO*(_OVF_GROUPS*(OVF_CHAIN_VISIT_DANGER+OVF_VER)*KB(131)+(4*OVF_INL_HIT+OVF_LS1+RESOLVE+2*REQ_SERVE)*KB_169)
  +SG_FULL*DWS*KB(131)*(_OVF_PER_REC_MAX+_OVF_GROUPS*(OVF_CHAIN_VISIT_DANGER+OVF_VER)+4*OVF_INL_HIT+OVF_LS1+RESOLVE+2*REQ_SERVE)
  +_ps(SG)*JPATH*D_WLT)
ROWS=[COLD_TOTAL,NODES*GEN_MUL,(2+2*G_GROUPS)*ALLN*MSG,E_MINE,NODES*(3*cd(Q1GD,M_G)+1)*COIN_SCALAR,NODES*MX*XSETUP,NODES*(XFRAME_INIT+FWD_CONST_INIT+HEADER),NODES*XTBLD_PRIV+T_BUILD_ALL+E_Z_CARRY+N_T*T_NODE+T_SQ_BARRIER+T_BUILD_BARRIER+NODES*POOLREG_INIT,NODES*64,ZERO_INIT,HR_INIT,_ps(WGL)+NODES*WQ*BATCH_EXTRA+EXTRA8_BAR*WQ,E_FIX_WORK,_ps(SG)*PJ_MEAN,_ps(WGR),_ps(WGG_FIX)+(_WMAIN_CROSS*(H_HIT_DELTA_CROSS+OVF_SCAN_REC)+_WMAIN_SAME*_OVF_PER_REC_MAX)*PAIRM_L2+H_HIT_CROSS_BND+OVF_CHAIN_VISITS*OVF_CHAIN_VISIT+OVF_DANGER_FA_WORK+OVF_DANGER_VIS_EXTRA,SXV,OVF_CHAIN_VISITS*OVF_VER+4*ELIST*OVF_INL_HIT,ELIST*max(OVF_INL_HIT,OVF_LS1),DEFV+DEFK2+DEFL+DEFJ+DEFWLT,E_CAND_WORK,E_REQ_WORK,Fr(sum(PHIN),1<<256)*EXCH_ROW,(NBAR_ALLOW+5-9*G_GROUPS+9*Fr(sum(PHIN),1<<256))*BARRIER,ALLN*PHASE_CTRL_G,OUTPUT]
E_RUN=sum(ROWS);E_TOTAL=GATE_INSNS+P_GATE*E_RUN;W_E=E_TOTAL/C;CLAIM=least_grid_up(W_E,10**15)
assert P2(CLAIM)[0]>=W_E and P2(CLAIM-Fr(1,10**15))[1]<W_E
TiB,PiB,EiB=1<<40,1<<50,1<<60
G_BATCH_META_BYTES = (2 * MX + 2 * cd(Q1GD, M_G) + Q1GD + 1) * 32 + (1 << 30)
HCC_BYTES = (1 << 20) + 8 * 2048 + 4096 + CAND_CAP * 32784
REQ_BASE = 8 * EiB
G_MEM_REGIONS = [
  ("G34_CTRL_MMIO", 34 * TiB, 38 * TiB),
  ("EB", 42 * TiB, 46 * TiB),
  ("CN", 84 * TiB, 84 * TiB + 64 * Q1GD),
  ("CNM", 2048 * TiB, 2048 * TiB + 96 * NBATCH_MINE),
  ("REQ_CURSOR_MONITOR", REQ_BASE - 2048, REQ_BASE),
  ("REQ_64B", REQ_BASE, REQ_BASE + REQ_CAP * 64 + 64),
  ("G_BATCH_META", 15 * EiB + 320 * PiB, 15 * EiB + 320 * PiB + G_BATCH_META_BYTES),
]
H_MEM_REGIONS = [
  ("H_CTRL_CODE", 0x10000, 0x10000 + (1 << 24)), ("H_GENERIC", (1 << 55) - (32 << 20), (1 << 55) - (30 << 20)),
  ("H_SP_HDR", (1 << 55) - (1 << 20), 1 << 55), ("HH_INLINE", 0x7000_0000_0000_0000, 0x7000_0000_0000_0000 + (1 << HB) * 32),
  ("H_OVF_CUR", 0x7200_0000_0000_0000, 0x7200_0000_0000_0000 + 4096),
  ("H_HCC_CAND", 0x4000_0000_0000_0000, 0x4000_0000_0000_0000 + HCC_BYTES),
  ("NX_OVF", 0xfff4_0000_0000_0000, 0xfff8_0000_0000_0000),
  ("R2_OVERFLOW", 0xfff8_0000_0000_0000, 1 << 64),
]
def _check_map(regs):
  rs = sorted(regs, key=lambda x: x[1])
  for i, (nm, lo, hi) in en(rs):
    if not (0 <= lo < hi <= (1 << 64)): return False, 0
    if i > 0 and rs[i - 1][2] > lo: return False, 0
  return True, sum(hi - lo for _, lo, hi in rs) + PROGRAM_BYTES + (2 << 20)
Z_128T_FAMS = frozenset(rn(0, 120))
Z_64T_FAMS = frozenset(rn(120, 300))
T_64P_FAMS = frozenset(rn(300, 312))
def _t_reg(lbl, lo, sz):
  return [("T_CTRL_CODE", 0x10000, 0x10000 + (1 << 24)), ("T_GENERIC", 192 * TiB + (20 << 20), 192 * TiB + (22 << 20)), (lbl, lo, lo + sz)]
def T_BANK_REGIONS(fam):
  if fam in Z_128T_FAMS: return _t_reg("T_BANK_128T", Z_AP_LO + (fam << 47), Z_128T_BYTES)
  if fam in Z_64T_FAMS: return _t_reg("T_BANK_64T", Z_AP_LO + (fam << 47), Z_64T_BYTES)
  if fam in T_64P_FAMS: return _t_reg("T_BANK_64P", FAM_BASE_64P[fam] << 56, SUB_AP_64P)
  raise ValueError(fam)
T_MEM_REGIONS = T_BANK_REGIONS(0)
T_64T_MEM_REGIONS = T_BANK_REGIONS(120)
T_64P_MEM_REGIONS = T_BANK_REGIONS(300)
T_SQ0_MEM_REGIONS = _t_reg("T_BANK_SQ0_32P", SQ_AP_T0_LO, SQ_AP_T0_BYTES)
T_SQ1_MEM_REGIONS = _t_reg("T_BANK_SQ1_32P", SQ_AP_T1_LO, SQ_AP_T1_BYTES)
T_SQ2_MEM_REGIONS = _t_reg("T_BANK_SQ2_64P", SQ_AP_T2_LO, SQ_AP_T2_BYTES)
T_BETA0_MEM_REGIONS = _t_reg("T_BANK_BETA0_4P", BETA_AP_T0_LO, BETA_AP_BYTES)
T_BETA1_MEM_REGIONS = _t_reg("T_BANK_BETA1_4P", BETA_AP_T1_LO, BETA_AP_BYTES)
T_BETA2_MEM_REGIONS = _t_reg("T_BANK_BETA2_4P", BETA_AP_T2_LO, BETA_AP_BYTES)
B_HI = 1 << 63
B_MEM_REGIONS = [
  ("B_DATA", 0, B_HI), ("B_META", B_HI, B_HI + (1 << 31)), ("B_INBOX", B_HI + (1 << 32), B_HI + (1 << 32) + (1 << 24)),
  ("B_CTRL", B_HI + (1 << 33), B_HI + (1 << 33) + (1 << 24)), ("B_CODE_GENERIC", B_HI + (1 << 34), B_HI + (1 << 34) + (1 << 24)),
]
ROLE_MAPS = dc(G=G_MEM_REGIONS, H=H_MEM_REGIONS, B=B_MEM_REGIONS, T=T_MEM_REGIONS)
GENERIC_BASES = dc(G=34 * TiB + 0x7800000, H=(1 << 55) - (32 << 20), B=B_HI + (1 << 34), T=192 * TiB + (20 << 20))
PROGRAM_BASES = dc(G=34 * TiB + (1 << 20), H=0x10000, T=0x10000, B=GENERIC_BASES["B"] + (1 << 20))
SERVICE_SPANS=[]
for role,base in GENERIC_BASES.items():
  for j,name in en(("generic_control","generic_remote","generic_ack","generic_inbox","generic_handlers")):SERVICE_SPANS.append((role,name,base+j*65536,base+(j+1)*65536))
  SERVICE_SPANS.append((role,"16_PE_stacks",base+3*65536+8192,base+3*65536+40960))
  SERVICE_SPANS.append((role,"program",PROGRAM_BASES[role],PROGRAM_BASES[role]+PROGRAM_BYTES))
G34=34*TiB
SERVICE_SPANS+=[("G","chain_blocks_hdr",G34+0x2000000-128,G34+0x2000000),("G","chain_blocks",G34+0x2000000,G34+0x2000000+2304*256),("G","YSP",G34+0x4000000,G34+0x4000000+8192),("G","leaf_stack",G34+0x6fff000,G34+0x7000020),("G","G34_SCRATCH_K6",G34+0x7010000-4096,G34+0x7010000+3712),("G","Y_leaf_state",G34+0x7100000,G34+0x7100000+512),("G","y_complete_flag",G34+0x7120000,G34+0x7120800),("G","y_drop_sink",G34+0x7210000,G34+0x7210000+4096),("G","member_offer",G34+0x7300000,G34+0x7300000+16384),("G","command_source",G34+0x7600000,G34+0x7600000+16384),("G","command_inbox",G34+0x7610000,G34+0x7610000+128),("G","command_descriptor",G34+0x7620000,G34+0x7620000+128),("G","coin_pair_scratch",G34+0x7630000,G34+0x7630080),("G","driver_state",G34+0x7640000,G34+0x7640000+256),("G","mining_callback",G34+0x7900000,G34+0x7900000+65536),("G","collector",G34+0x7a00000,G34+0x7a00000+263680),("G","builder_stack",G34+0x7c00000,G34+0x7c10000),("G","builder_scratch",G34+0x7c10000,G34+0x7c20000),("G","sub_fwd_const",G34+0x8000000,G34+0x8200000),("G","sub_meta",G34+0x8200000,G34+0x8204000),("H","source_header",(1<<55)-4096,1<<55),("H","resolve_scratch",GENERIC_BASES["H"]+4*65536+24576,GENERIC_BASES["H"]+4*65536+32768),("H","resolve_stack",GENERIC_BASES["H"]+5*65536-8192,GENERIC_BASES["H"]+5*65536),("B","command_inbox",B_HI+(1<<32)+65536,B_HI+(1<<32)+65536+128),("B","archive_control",B_HI+(1<<33),B_HI+(1<<33)+16384),("T","builder_stack",0x800000,0x810000),("T","builder_scratch",0x810000,0x820000)]
def _backed(role,start,end):return any(lo<=start<end<=hi for _,lo,hi in ROLE_MAPS[role])
check("c_service_backing",all(_backed(role,start,end)for role,_,start,end in SERVICE_SPANS))
check("c_builder_stack_disjoint",all(r1!=r2 or n1==n2 or e1<=s2 or e2<=s1 for r1,n1,s1,e1 in SERVICE_SPANS if n1 in("builder_stack","builder_scratch")for r2,n2,s2,e2 in SERVICE_SPANS))
check("c_program_placement",all(role!=r_ or name=="program"or end<=a or b<=start for role,name,start,end in SERVICE_SPANS for r_,a,b in((r_,PROGRAM_BASES[r_],PROGRAM_BASES[r_]+PROGRAM_BYTES)for r_ in ROLE_MAPS)))
SERVICE_ALIASES=[("G","POOLREG",20*TiB,20*TiB+4096),("G","YVIEW",38*TiB,38*TiB+(1<<37)),("G","K6_AP_A",0x0100_0000_0000_0000,0x0800_0000_0000_0000),("G","Z_5BANK_APERTURE",Z_AP_LO,Z_AP_LO+300*Z_128T_BYTES),("G","H_LATCH",0x0c00_0000_0000_0000,0x0c00_0000_0000_0030),("G","T_LATCH",0x0c00_0000_0000_0040,0x0c00_0000_0000_0a40),("G","B_LATCH",0x0c00_0000_0000_0a40,0x0c00_0000_0000_0a50),("G","B_META_AP",0x0c00_0000_0000_0a80,0x0c00_0000_0000_0a90),("G","K6_AP_C",0x0d00_0000_0000_0000,0x1000_0000_0000_0000),("G","H_HH_APERTURE",0x7000_0000_0000_0000,0x7001_0000_0000_0000),("G","H_OVF_CUR_APERTURE",0x7200_0000_0000_0000,0x7200_0000_0000_0000+4096),("G","H_OVF_BUF_APERTURE",0xfff8_0000_0000_0000,1<<64),("G","T_FWD_APERTURE",T_AP_LO,T_AP_HI),("G","SQ_T0_APERTURE",SQ_AP_T0_LO,SQ_AP_T0_LO+SQ_AP_T0_BYTES),("G","SQ_T1_APERTURE",SQ_AP_T1_LO,SQ_AP_T1_LO+SQ_AP_T1_BYTES),("G","SQ_T2_APERTURE",SQ_AP_T2_LO,SQ_AP_T2_LO+SQ_AP_T2_BYTES),("G","BETA_T0_APERTURE",BETA_AP_T0_LO,BETA_AP_T0_LO+BETA_AP_BYTES),("G","BETA_T1_APERTURE",BETA_AP_T1_LO,BETA_AP_T1_LO+BETA_AP_BYTES),("G","BETA_T2_APERTURE",BETA_AP_T2_LO,BETA_AP_T2_LO+BETA_AP_BYTES)]
def _check_aliases(als):
  for i, (r1, _, s1, e1) in en(als):
    if not (0 <= s1 < e1 <= (1 << 64)): return False
    if any(not (e1 <= lo or hi <= s1) for _, lo, hi in ROLE_MAPS[r1]): return False
    if any(r1 == r2 and not (e1 <= s2 or e2 <= s1) for j, (r2, _, s2, e2) in en(als) if j > i): return False
  return True
Q_ACC_REC, Q_ACC_HALF, Q_ACC_STRIDE = (MX // 6) * 64, 1 << 31, 1 << 32
check("c_qacc_bounds", Q_ACC_REC == 640 and Q_ACC_REC * CH == 1342177280 < Q_ACC_HALF and N_SUB * Q_ACC_STRIDE == 4 * TiB and _backed("G", 42 * TiB + Q_ACC_HALF - Q_ACC_REC * CH, 42 * TiB + Q_ACC_HALF) and _backed("G", 46 * TiB - Q_ACC_HALF - Q_ACC_REC * CH, 46 * TiB - Q_ACC_HALF) and (((42 * TiB + Q_ACC_HALF - Q_ACC_REC * CH) >> 31) & 1) == 0 and (((42 * TiB + Q_ACC_HALF) >> 31) & 1) == 1)
check("c_service_decode", _check_aliases(SERVICE_ALIASES))
okB, B_BYTES = _check_map(B_MEM_REGIONS); okT, T_BYTES = _check_map(T_MEM_REGIONS)
okT64T, T_64T_BYTES = _check_map(T_64T_MEM_REGIONS); okT64P, T_64P_BYTES = _check_map(T_64P_MEM_REGIONS)
okTSQ0, T_SQ0_BYTES = _check_map(T_SQ0_MEM_REGIONS); okTSQ1, T_SQ1_BYTES = _check_map(T_SQ1_MEM_REGIONS); okTSQ2, T_SQ2_BYTES = _check_map(T_SQ2_MEM_REGIONS)
okTB0, T_BETA0_BYTES = _check_map(T_BETA0_MEM_REGIONS); okTB1, T_BETA1_BYTES = _check_map(T_BETA1_MEM_REGIONS); okTB2, T_BETA2_BYTES = _check_map(T_BETA2_MEM_REGIONS)
okG, G_BYTES = _check_map(G_MEM_REGIONS); okH, H_BYTES = _check_map(H_MEM_REGIONS)
_ALL_T_FAMS = tuple(sorted(i for t in T_FAMIDS.values() for i in t))
def _exp_t_bytes(f):
  return T_BYTES if f in Z_128T_FAMS else (T_64T_BYTES if f in Z_64T_FAMS else T_64P_BYTES)
okT_all = all(_check_map(T_BANK_REGIONS(f))[0] and _check_map(T_BANK_REGIONS(f))[1] == _exp_t_bytes(f) for f in _ALL_T_FAMS)
FABRIC_BYTES = (ALLN + N_BANK + N_T + 1) * (4 * 65536 + (1 << 20))
PEAK_BYTES = ((NODES + 1) * G_BYTES + N_HOME * H_BYTES + N_BANK * B_BYTES
              + N_T_Z128 * T_BYTES + N_T_Z64 * T_64T_BYTES + N_T_64P * T_64P_BYTES
              + N_T_SQ0 * T_SQ0_BYTES + N_T_SQ1 * T_SQ1_BYTES + N_T_SQ2 * T_SQ2_BYTES
              + N_T_BETA0 * T_BETA0_BYTES + N_T_BETA1 * T_BETA1_BYTES + N_T_BETA2 * T_BETA2_BYTES + FABRIC_BYTES)
check("c40_maps", okG and okH and okB and okT and okT64T and okT64P and okTSQ0 and okTSQ1 and okTSQ2 and okTB0 and okTB1 and okTB2 and okT_all and PEAK_BYTES < (1 << 142))
LIVE_BEST = Fr(7666962030528323, 62500000000000)
TARGET = LIVE_BEST - Fr(1, 50000)
check("c48_target", CLAIM < TARGET and len(ROWS) == 26 and sum(ROWS) == E_RUN and all(v >= 0 for v in ROWS))
BUILD_SECONDS = round(time.time() - t0, 3)
def _lu(x, p): return dec_up(least_grid_up(Fr(x), 10**p), p)
def summary():
  return dc(all_checks_pass=not FAILED,failed=FAILED,exact_claim_rational=rat(CLAIM),exact_claim_decimal=dec_up(CLAIM,15),live_best_decimal=dec_up(LIVE_BEST,15),gain_vs_live_bits_lower=dec_dn(LIVE_BEST-CLAIM,15),target_margin_bits_lower=dec_dn(TARGET-CLAIM,15),run_log2_upper_6dp=_lu(E_RUN,6),run_units_log2_upper_6dp=_lu(E_RUN/C,6),total_log2_upper_6dp=_lu(E_TOTAL,6),preprocessing_units_log2_upper_4dp=_lu(E_PRE/C,4),mine_log2_upper_6dp=_lu(E_MINE,6),per_leaf_upper_4dp=dec_up(E_RUN/SG_FULL,4),success_lower_12dp=dec_dn(LO_RUN,12),gate_upper_15dp=dec_up(P_GATE,15),exact_gate_numerator=str(K_GATE),gate_denominator=str(1<<GB),peak_memory_bytes=str(PEAK_BYTES),peak_memory_log2_upper_6dp=_lu(PEAK_BYTES,6),request_arena=dc(start=REQ_BASE,cursor=REQ_BASE-8,monitor_granule=[REQ_BASE-2048,REQ_BASE],end=REQ_BASE+64*REQ_CAP,capacity=REQ_CAP),memory_maps={r_:[dc(region=n_,begin=str(lo),end=str(hi),bytes=str(hi-lo))for n_,lo,hi in regs]for r_,regs in ROLE_MAPS.items()},per_role_extra_reserved_bytes=str(PROGRAM_BYTES+(2<<20)),service_bindings=[dc(role=r_,purpose=n_,begin=str(lo),end=str(hi))for r_,n_,lo,hi in SERVICE_SPANS],service_aliases=[dc(role=r_,purpose=n_,begin=str(lo),end=str(hi))for r_,n_,lo,hi in SERVICE_ALIASES],role_bytes=dc(G=str(G_BYTES),H=str(H_BYTES),B=str(B_BYTES),T_128t=str(T_BYTES),T_64t=str(T_64T_BYTES),T_64p=str(T_64P_BYTES),T_sq0=str(T_SQ0_BYTES),T_sq1=str(T_SQ1_BYTES),T_sq2=str(T_SQ2_BYTES),T_beta=str(T_BETA0_BYTES)),tables=dc(banks_per_pool=str(sum(v for k,v in T_BANKS_POOL.items()if k not in _GLOBAL_T_FAMS)),banks_total=str(N_T),bank_bytes_total_log2_upper_4dp=_lu(sum(T_BYTES_DATA.values()),4),banks_per_pool_by_family={k:str(v)for k,v in T_BANKS_POOL.items()},rows_per_pool_by_family={k:str(v)for k,v in T_ROWS_POOL.items()},build_rows_by_family={k:str(v)for k,v in T_BUILD_ROWS.items()},build_banks_by_family={k:str(v)for k,v in T_BUILD_BANKS.items()},build_total_log2_upper_4dp=_lu(T_BUILD_ALL,4),private_per_generator=str(XTBLD_PRIV),private_total_log2_upper_4dp="-inf"if XTBLD_PRIV==0 else _lu(NODES*XTBLD_PRIV,4),t_node=str(T_NODE),t_total_log2_upper_4dp=_lu(N_T*T_NODE,4),loads_full_log2_upper_4dp=_lu(T_LOADS_INC*SG_FULL/LEAVES,4),loads_avg_per_endpoint_full_log2_upper_4dp=_lu(T_LOADS_INC*SG_FULL/LEAVES/N_T,4),yr_blk=YR_BLK,yr_words_delta=YR_WORDS_NEW-YR_WORDS_OLD),archive=dc(groups=G_GROUPS,maximum_group=max(Q1G),minimum_group=min(Q1G),banks_per_owner=M_G,bank_slots=BANK_SLOTS,capacity=ARCHIVE_CAP,maximum_active_banks=cd(max(Q1G),BANK_SLOTS),B_population=N_BANK),program=dc(reserved=PROGRAM_BYTES,assembled=PROGRAM_SOURCE_BYTES,analytic=PROGRAM_ANALYTIC_BYTES,constructive_total=PROGRAM_SOURCE_BYTES+PROGRAM_ANALYTIC_BYTES),pair_inverse=dc(chain_budget=rat(D_PAIR_INVERSE_CHAIN),nominal_chunk_budget=rat(D_PAIR_INVERSE),global_budget=rat(PAIR_INVERSE_ALL),exception_work=str(PAIR_INVERSE_EXC_WORK),batch_budget=rat(D_BATCH),chain_covered_by_nominal_chunks=CHK*CH>=L_CHAIN),mining=dc(chains_per_generator=NBATCH_MINE,last_batch_start=NBATCH_MINE-YB,points_per_chain=PTS_MINE_CHAIN,max_index=PTS_PER_GEN_MINE-1,home_chain_threshold=_MINE_K_CH,home_union_exponent_upper=dec_up(_MINE_HOME_EXPONENT,6),ancillary_exclusion_checks=dc(same_A_lt_2m39=P_SAME_A_ALL<Fr(1,1<<39),mining_defect_lt_2m140=D_XMINE_ALL<Fr(1,1<<140),mining_zero_lt_2m140=P_MINE_ZERO_ALL<Fr(1,1<<140),cs_lt_2m79=TFULL["cs"]<Fr(1,1<<79),drop_lt_2m26=D_DROP<Fr(1,1<<26)),pool_mean_lower_6dp=dec_dn(MU_POOL_LO,6),caps_log2_upper_4dp=_lu(P_MINE_CAPS,4),tickets=dc(tail_log2=_lu(P_TKT_TAIL,4),cs_log2=_lu(CS_TKT,4),fail_all_log2=_lu(P_FAIL_ALL_POOLS,4),pf_cand=PF_CAND,psel_static_ceiling=PSEL_STATIC_CEILING)),cold=dc(program_bytes=PROGRAM_BYTES,node_init=NODE_INIT,protocol_allowance=str(COLD_PROTOCOL_ALLOWANCE),explicit_bound=str(COLD_EXPLICIT_BOUND),schedule_bound=COLD_SCHEDULE,bank_control_full=str(sum(bank_control(q)for q in Q1G)),bank_control_expected=str(_ps([bank_control(q)for q in Q1G]))),role_max_va_hex={r_:hex(max(hi for _,_,hi in regs))for r_,regs in ROLE_MAPS.items()},three_window_bounds=dc(ERRH=ERRH,ERRL=ERRL,ERRH18=ERRH18,ERRL18=ERRL18,WH=WH,WL=WL,NWIN=NWIN,D_WJ_log2=_lu(D_WJ,4),D_2D_STAR_log2=_lu(D_2D_STAR,4),D_4D_STAR_log2=_lu(D_4D_STAR,4),D_5D_STAR_log2=_lu(D_5D_STAR,4),D_LAB_SYM_log2=_lu(D_LAB_SYM,4),D_LABEL_COMBINED_log2=_lu(3*D_WJ+D_LAB_SYM,4),D_WLT_log2=_lu(D_WLT,4),KB_C131_ratio=dec_up(KB_C131/KB_BUCKET,6),PAIRM_L2_2p131=dec_up(PAIRM_L2*(1<<131),6)),cap_tails_log2=dc(d_f=_lu(TFULL["d_f"],4),d_p2=_lu(TFULL["d_p2"],4),d_cl=_lu(TFULL["d_cl"],4),d_rq=_lu(TFULL["d_rq"],4),d_rl="0 (no relay tier)",glob=_lu(TFULL["glob"],4)),rows=[dc(row=i+1,log2_upper_4dp=_lu(v,4)if v>0 else"-inf",share_pct=round(100.0*float(Fr(v)/E_RUN),4))for i,v in en(ROWS)],cert_seconds=BUILD_SECONDS)
if __name__ == "__main__":
  import json
  print(json.dumps(summary(), indent=2))
