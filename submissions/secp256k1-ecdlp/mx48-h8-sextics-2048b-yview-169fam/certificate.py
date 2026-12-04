"""Exact-rational certificate: K=6 batch inversion (unchecked R_PAIR madd, SPLIT3_BODY FDX_U, 144-mode Lemma V, unordered DEFWLT)."""
import functools, math, time
from decimal import Decimal, ROUND_CEILING, ROUND_FLOOR, getcontext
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
  x = Fr(x); s = 10**places; n = ceilf(x * s)
  return ("-" if n < 0 else "") + f"{abs(n) // s}.{abs(n) % s:0{places}d}"
def dec_dn(x, places):
  x = Fr(x); s = 10**places; n = (x.numerator * s) // x.denominator
  return ("-" if n < 0 else "") + f"{abs(n) // s}.{abs(n) % s:0{places}d}"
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
# 1. Curve & topology constants
p = 2**256 - 2**32 - 977
r = int("fffffffffffffffffffffffffffffffebaaedce6af48a03bbfd25e8cd0364141", 16)
C0 = 2**32 + 977
BETA_P = int("7ae96a2b657c07106e64479eac3434e99cf0497512f58995c1396c28719501ee", 16)
LAM_R = int("5363ad4cc05c30e0a5261c028812645a122e22ea20816678df02967c1b23bd72", 16)
FA = int("114ca50f7a8e2f3f657c1108d9d44cfd9", 16)
FB = int("e4437ed6010e88286f547fa90abfe4c3", 16)
C = 1000
NODES = 2**58
N_BANK = NODES
M_G = 1024
N_CLUST = NODES // M_G
K_S = 33
D1, D2 = 44, 44
F1, F2 = 1 << D1, 1 << D2
N_REL = 0
N_HOME = F1 * F2
ALLN = NODES + N_HOME
MX, YPC, YROUNDS = 48, 33, 63520
L_CHAIN = YROUNDS * YPC
Q2 = MX * L_CHAIN
HB = 43
HB_OVF = 41
KEYBITS = 83
KBF = 700
THRESH = Fr(39, 100)
LEAVES = 6
# 2. AArch64 kernel instruction counts
FWD_INC, FWD_FIX, FWD_REM = Fr(5605, 192), 20, tuple(1401 * r for r in rn(4))
def fwd_count(q2):
  assert q2 % MX == 0
  m, rem = divmod(q2 // MX, 4)
  return 15 if q2 == 0 else (19 if rem == 0 else FWD_FIX) + FWD_REM[rem] + 5605 * m
BWD_INC_MAX, BWD_FIX, BWD_REM = Fr(63607, 96), 27, (0, 31806)
BWD_INC_MIN = BWD_INC_MAX - 3
def bwd_count(q2):
  assert q2 % MX == 0
  n = q2 // MX
  return BWD_FIX + 63607 * (n // 2) + BWD_REM[n % 2]
def bwd_count_min(q2):
  return bwd_count(q2) - 3 * q2
CH, B_CAP, CHK = 2**22, 2**26 - 1, 2
FB_FIX = max(fwd_count(MX * c) - MX * c * FWD_INC for c in rn(1, 5)) + BWD_FIX + max(BWD_REM[c] - MX * c * BWD_INC_MAX for c in rn(2))
FIX_SITES_Y = dc(SHX=144, FDX=24, FS=24, BLK=8, RW=96)
FIX_EXTRA = dc(SHX=5, FDX=5, FS=6, BLK=8, RW=6)
EMIT = 5
EMIT_INC = LEAVES * EMIT
KEY_INC, KEY_FIX = Fr(6053, 48), 25
XEMIT_SKIP, XEMIT_EMIT_EXTRA = 7, 11
JPATH, JPATH2, SJOIN = 3, 2, 0
INV = 22549
H_HIT_DELTA = 5
OVF_SCAN_REC = Fr(129, 16)
OVF_SCAN_GRP = 192
OVF_CHAIN_VISIT = 8
OVF_VER = 3
OVF_INL_HIT = 10
OVF_LS1 = 7
OVF_P0_REC = 6
HH_OVF_CLR_REC = 6
HH_OVF_CLR_FIX = 12
H_RESET_INIT = 20
check("c1_direct_home", EMIT == 5 and H_HIT_DELTA == 5 and OVF_SCAN_REC == Fr(129, 16) and OVF_CHAIN_VISIT == 8 and OVF_INL_HIT == 10 and XEMIT_SKIP == 7 and XEMIT_EMIT_EXTRA == 11)
check("c2_key", KEY_INC == Fr(6053, 48) and KEY_FIX == 25 and EMIT_INC == 30)
check("c3_fb", all(fwd_count(MX * n) + bwd_count(MX * n) <= FB_FIX + MX * n * (FWD_INC + BWD_INC_MAX) for n in rn(1, 17)))
# 3. 3-window Eisenstein K' lattice & Lemma F/K/R bounds
NCAND = dc(B=6, C=6)
EISR3 = {k: 43 for k in NCAND}
KCL = dc(E=("B",) * 3, F=("C",) * 3, G=("C",) * 3)
def tbldk_count(n, cl): return 4268 + n * (487 + 6 * EISR3[cl])
def tbldf_count(n, v): return 4 + n * (6 + 46 * v)
XTBLD_PRIV = 8 * tbldk_count(2**45, "C") + (92 + 640 * 2**45)
def _cvg():
  ds, u, v = [], BETA_P, p
  while u: ds += [v // u]; u, v = v % u, u
  o, qm, qk, pm, pk = [], 0, 1, 1, 0
  for d in ds:
    qn, pn = d * qk + qm, d * pk + pm
    o += [(qn, qn * BETA_P - pn * p, d)]
    qm, qk, pm, pk = qk, qn, pk, pn
  return o
CVG = _cvg()
def eis_cls(X2):
  for k in rn(1, len(CVG) - 1):
    (qk, dk, _), (qm, dm, _), (qn, _, a) = CVG[k], CVG[k - 1], CVG[k + 1]
    if qk + qm <= X2 - 1 < qn + qk:
      g = max(abs(dk), abs(dm) - (min((X2 - 1 - qm) // qk, a) - 1) * abs(dk))
  bb = None
  for k in rn(1, len(CVG)):
    (qk, dk, _), (qm, dm, _) = CVG[k], CVG[k - 1]
    if qk + qm > X2: break
    if (dk > 0) == (dm > 0): continue
    for j in rn((X2 - qk - qm) // qk + 1):
      dw, qw = dm + j * dk, qm + j * qk
      if (dw > 0) == (dk > 0) and dw: break
      if bb is None or abs(dk) + abs(dw) < bb[0]:
        bb = (abs(dk) + abs(dw), (-dk, qk), (-dw, qw))
  _, U, W = bb
  if U[0] * W[1] < U[1] * W[0]: U, W = W, U
  lo, hi = min(0, U[0]) + min(0, W[0]), max(0, U[0]) + max(0, W[0])
  o = (-(lo + hi) // 2, (X2 - U[1] - W[1]) // 2)
  C_ = (g + 1) // 2
  cs = sorted(((i * U[0] + j * W[0], i * U[1] + j * W[1]) for i in rn(-4, 5) for j in rn(-4, 5)
                 if o[0] + lo + i * U[0] + j * W[0] <= C_ and o[0] + hi + i * U[0] + j * W[0] >= -C_
                 and o[1] + i * U[1] + j * W[1] < X2 and o[1] + U[1] + W[1] + i * U[1] + j * W[1] > 0),
        key=lambda t: (abs(t[0]) + 64 * abs(t[1]), t))
  return dc(X2=X2, C=C_, U=U, W=W, o=o, c=cs, kS=(W[0] * o[1] - W[1] * o[0]) % p, kT=(U[1] * o[0] - U[0] * o[1]) % p)
def eis_red(c, v):
  U, W, o = c["U"], c["W"], c["o"]
  S = (W[1] * v + c["kS"]) % p
  T = (c["kT"] - U[1] * v) % p
  f1, f2 = o[0] + (S * U[0] + T * W[0]) // p, o[1] + (S * U[1] + T * W[1]) // p
  for l1, l2 in c["c"]:
    if 0 <= f2 + l2 < c["X2"] and abs(f1 + l1) <= c["C"]:
      return f1 + l1, f2 + l2
  return f1, f2
def eis_cover(c):
  U, W, (o1, o2), X2, C_ = c["U"], c["W"], c["o"], c["X2"], c["C"]
  V = [(o1, o2), (o1 + U[0], o2 + U[1]), (o1 + U[0] + W[0], o2 + U[1] + W[1]), (o1 + W[0], o2 + W[1])]
  E_ = list(zip(V, V[1:] + V[:1]))
  ys = sorted({y for y in [v[1] for v in V] + [e for _, l in c["c"] for e in (-l, X2 - l)] if o2 <= y <= o2 + U[1] + W[1]})
  def xs(y):
    z = [x0 + Fr(y - y0) * (x1 - x0) / (y1 - y0) for (x0, y0), (x1, y1) in E_ if y0 != y1 and min(y0, y1) <= y <= max(y0, y1)]
    return min(z), max(z)
  for ya, yb in zip(ys, ys[1:]):
    cm = []
    for a, b in sorted((-C_ - l1, C_ - l1) for l1, l2 in c["c"] if -l2 <= ya and yb <= X2 - l2):
      if cm and a <= cm[-1][1] + 1: cm[-1] = (cm[-1][0], max(cm[-1][1], b))
      else: cm += [(a, b)]
    (La, Ra), (Lb, Rb) = xs(ya), xs(yb)
    if not any(a <= min(La, Lb) and max(Ra, Rb) <= b for a, b in cm):
      return False
  return True
def isum(*rs): return sum(x[0] for x in rs), sum(x[1] for x in rs)
X2B = 64502973549206556628585045361533709079
X2C = 109905518819626873709495639583004631938
EIS = dc(B=eis_cls(X2B), C=eis_cls(X2C))
check("c7_eis", all(eis_cover(EIS[k]) and len(EIS[k]["c"]) == NCAND[k] for k in EIS)
      and 4 * (X2B - 1) < 2**128
      and 3 * (X2C - 1) < 2**128)
def ksel(c):
  U, W, (o1, o2), X2, C_, cs = c["U"], c["W"], c["o"], c["X2"], c["C"], c["c"]
  V = [(o1, o2), (o1 + U[0], o2 + U[1]), (o1 + U[0] + W[0], o2 + U[1] + W[1]), (o1 + W[0], o2 + W[1])]
  a0, a9, b0, b9 = min(v[0] for v in V), max(v[0] for v in V), min(v[1] for v in V), max(v[1] for v in V)
  A1 = [a0] + sorted({x for l1, _ in cs for x in (-C_ - l1, C_ - l1 + 1) if a0 < x <= a9})
  A2 = [b0] + sorted({x for _, l2 in cs for x in (-l2, X2 - l2) if b0 < x <= b9})
  fv = lambda a, b: next((i for i, (l1, l2) in en(cs) if -C_ <= a + l1 <= C_ and 0 <= b + l2 < X2), None)
  RW = [tuple(fv(a, b) for b in A2) for a in A1]
  bs = [k for k in rn(len(RW)) if k == 0 or RW[k] != RW[k - 1]]
  if len(bs) != 3: return dc(ok=False)
  S = sorted({A2[j] for k in (bs[0], bs[2]) for j in rn(1, len(A2)) if RW[k][j] != RW[k][j - 1]})
  if not 1 <= len(S) <= 3: return dc(ok=False)
  S = (S + S[-1:] * 3)[:3]; ta, tb = A1[bs[1]], A1[bs[2]]
  dec = lambda a, b: 4 * ((a >= ta) + (a >= tb)) + sum(b >= s for s in S)
  T = [None] * 12
  for k, a in en(A1):
    for j, b in en(A2):
      if T[dec(a, b)] is None: T[dec(a, b)] = RW[k][j]
  ok = (all(T[dec(a, b)] == RW[k][j] is not None for k, a in en(A1) for j, b in en(A2))
          and a0 > -2**190 and a9 < 2**190 and 0 <= b0 and b9 < 2**127)
  P = [q for k, a in en(A1) for j, b in en(A2)
         for q in ((a, b), (A1[k + 1] - 1 if k + 1 < len(A1) else a9, A2[j + 1] - 1 if j + 1 < len(A2) else b9))]
  return dc(ok=ok, ta=ta, tb=tb, S=S, T=[0 if x is None else x for x in T], pts=P, cells=len(A1) * len(A2))
KSEL = {k: ksel(c) for k, c in EIS.items()}
def ksel_ext(k):
  q = KSEL[k]; m = 2**64 - 1; ta, tb = q["ta"] % 2**192, q["tb"] % 2**192
  return ([320 + 40 * x for x in q["T"]] + [ta & m, ta >> 64 & m, ta >> 128, tb >> 128, tb & m, tb >> 64 & m]
      + [w for s in q["S"] for w in (s & m, s >> 64)])
def eis_first(c, a, b):
  return next(((a + l1, b + l2) for l1, l2 in c["c"] if 0 <= b + l2 < c["X2"] and abs(a + l1) <= c["C"]), (a, b))
check("c10k", all(q["ok"] for q in KSEL.values()) and EISR3 == {k: 43 for k in NCAND},
      "cells " + "/".join(str(q.get("cells")) for q in KSEL.values()))
KSEL_BUILD = 1024 * sum(q.get("cells", 0) * (len(EIS[k]["c"]) + 4) for k, q in KSEL.items())
check("c_ksel_build", 0 < KSEL_BUILD < 1 << 32, str(KSEL_BUILD))
C_E = sum(EIS[c]["C"] for c in KCL["E"]) + EIS["C"]["C"]
C_FG = sum(EIS[c]["C"] for c in KCL["F"])
E0R, E1R = (0, 1 + Fr(1, 2**31)), (Fr(-3, 2), Fr(3, 2) + Fr(1, 2**180))
KCL_USED, BT_ROWS_USED, P1_ROWS_USED = KCL, 3, 3
check("c_t_dominated", BT_ROWS_USED == 3 and P1_ROWS_USED == 3 and E1R[1] == Fr(3, 2) + Fr(1, 2**180)
      and sum(EIS[c]["X2"] - 1 for c in KCL_USED["E"]) + EIS["C"]["X2"] - 1 < 2**128
      and all(sum(EIS[c]["X2"] - 1 for c in KCL_USED[f]) < 2**128 for f in "FG"))
def _ineg(r_): return (-r_[1], -r_[0])
def _lrg(c0, c1, e0, e1, den):
  vs = [Fr(c_ * e_, den) for c_ in (c0, c1) for e_ in (e0, e1)]
  return (min(vs), max(vs))
def _kt_r(C_, e1):
  m128 = (1 << 128) - 1; c3_lo = -C_ - m128
  t1_lo, t1_hi, t3_lo, t3_hi = (-C_) >> 128, C_ >> 128, c3_lo >> 128, C_ >> 128
  AH = isum((0, 8), (min(t1_lo, 0), max(t1_hi, 0)), _lrg(-C_, C_, *E0R, 1 << 192), _lrg(0, m128, *e1, 1 << 192))
  AL = isum((0, 6), _lrg(-C_, C_, *E0R, 1 << 128), _lrg(0, m128, *e1, 1 << 128))
  BH = isum((-4, 4), (min(t3_lo, -t1_hi), max(t1_hi, -t1_lo)), _lrg(-m128, 0, *E0R, 1 << 192), _lrg(c3_lo, C_, *e1, 1 << 192))
  BL = isum((-3, 3), _lrg(-m128, 0, *E0R, 1 << 128), _lrg(c3_lo, C_, *e1, 1 << 128))
  CH = isum((-8, 0), (-max(t3_hi, 0), -min(t3_lo, 0)), _ineg(isum(_lrg(c3_lo, C_, *E0R, 1 << 192), _lrg(-C_, C_, *e1, 1 << 192))))
  CL = isum((-6, 0), _ineg(isum(_lrg(c3_lo, C_, *E0R, 1 << 128), _lrg(-C_, C_, *e1, 1 << 128))))
  return (AH, BH, CH), (AL, BL, CL)
def _fi(r_): return (math.floor(r_[0]), math.ceil(r_[1]) - 1)
KT_R = dc(E=_kt_r(C_E, E1R), F=_kt_r(C_FG, E1R), G=_kt_r(C_FG, E1R))
KT = {c: tuple((_fi(KT_R[c][0][m]), _fi(KT_R[c][1][m])) for m in rn(3)) for c in "EFG"}
_KEC_R = ((-1, 0), (-1, 0), (0, 2))
def _table9(rs):
  E_, F_, G_ = rs
  al = [isum(E_[m], _KEC_R[m]) for m in rn(3)]
  bp = [isum(_ineg(F_[m]), _KEC_R[m]) for m in rn(3)]
  return [[_fi(isum(al[(o + i) % 3], bp[(o + i + t) % 3], G_[(o + i + 2 * t + 1) % 3], (1, 1) if i == 2 else (0, 0)))
           for i in rn(3)] for t, o in en((2, 2, 0))]
ERRH9 = _table9([KT_R[c][0] for c in "EFG"])
ERRL9 = _table9([KT_R[c][1] for c in "EFG"])
ERRH = [(min(ERRH9[t][i][0] for t in rn(3)), max(ERRH9[t][i][1] for t in rn(3))) for i in rn(3)]
ERRL = [(min(ERRL9[t][i][0] for t in rn(3)), max(ERRL9[t][i][1] for t in rn(3))) for i in rn(3)]
WDH, WDL = sum(hi - lo for lo, hi in ERRH), sum(hi - lo for lo, hi in ERRL)
WH, WL = max(hi - lo for lo, hi in ERRH) + 1, max(hi - lo for lo, hi in ERRL) + 1
C_E_USED = sum(EIS[c]["C"] for c in KCL_USED["E"]) + EIS["C"]["C"]
C_FG_USED = sum(EIS[c]["C"] for c in KCL_USED["F"])
E1R_USED = (Fr(-BT_ROWS_USED, 2), Fr(BT_ROWS_USED, 2) + Fr(1, 2**180))
KT_R_USED = dc(E=_kt_r(C_E_USED, E1R_USED), F=_kt_r(C_FG_USED, E1R_USED), G=_kt_r(C_FG_USED, E1R_USED))
ERRH9_USED = _table9([KT_R_USED[c][0] for c in "EFG"])
ERRL9_USED = _table9([KT_R_USED[c][1] for c in "EFG"])
ERRH_USED = [(min(ERRH9_USED[t][i][0] for t in rn(3)), max(ERRH9_USED[t][i][1] for t in rn(3))) for i in rn(3)]
ERRL_USED = [(min(ERRL9_USED[t][i][0] for t in rn(3)), max(ERRL9_USED[t][i][1] for t in rn(3))) for i in rn(3)]
check("c_t_err_contained", all(a[0] <= b[0] and b[1] <= a[1] for A_, B_ in ((ERRH9, ERRH9_USED), (ERRL9, ERRL9_USED)) for ra, rb in zip(A_, B_) for a, b in zip(ra, rb))
      and sum(hi - lo for lo, hi in ERRH_USED) <= WDH and sum(hi - lo for lo, hi in ERRL_USED) <= WDL)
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
WH81 = [max(ERRH9[t1][i1][1], ERRH9[t2][i2][1]) - min(ERRH9[t1][i1][0], ERRH9[t2][i2][0])
        for t1 in rn(3) for i1 in rn(3) for t2 in rn(3) for i2 in rn(3)]
WL81 = [max(ERRL9[t1][i1][1], ERRL9[t2][i2][1]) - min(ERRL9[t1][i1][0], ERRL9[t2][i2][0])
        for t1 in rn(3) for i1 in rn(3) for t2 in rn(3) for i2 in rn(3)]
LEMMA_R_81 = [(lemma_r(64, MH_A, wh, 1)[0], lemma_r(64, MH_B, wh, 0)[0],
               lemma_r(128, ML_V, wl, 1)[0], lemma_r(128, ML_U, wl, 0)[0])
              for wh, wl in zip(WH81, WL81)]
B1_FOURIER = 180
SQRT_P_UP = math.isqrt(p) + 1
check("c_no_root_x3p7", pow((-7) % p, (p - 1) // 3, p) != 1 and SQRT_P_UP * SQRT_P_UP > p and B1_FOURIER > 256 * LN2[1] + 2)
D_LAB_HW_ERR = Fr(4 * 3 * (6 * B1_FOURIER**2) * B1_FOURIER * 4 * SQRT_P_UP, r - 1)
D_LAB_SYM = Fr(1, 27 * (r - 1)) * sum(sum(t) for t in LEMMA_R_81) + D_LAB_HW_ERR
D_LAB_SINGLE = [Fr(1, r - 1) * sum(lemma_r(64, MH_A, h[1] - h[0], 1)[0] + lemma_r(64, MH_B, h[1] - h[0], 0)[0]
                + lemma_r(128, ML_V, l[1] - l[0], 1)[0] + lemma_r(128, ML_U, l[1] - l[0], 0)[0]
                for h, l in zip(ERRH9[t], ERRL9[t])) + D_LAB_HW_ERR for t in rn(3)]
check("c_dlab81_ge_single", all(d <= D_LAB_SYM for d in D_LAB_SINGLE)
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
KB_C131 = Fr(_Q_SLABS_FOUR, _Q_SLABS_TOTAL) * KB_BUCKET
_PAD_C = max(3 * EHI + 3, EHI + 1 - ELO, 1 - 3 * ELO)
_WRAPT_C = max(EHI, 1 - ELO, 1 - 2 * ELO, 2 + 2 * EHI)
_PER_IJ_LAT = Fr((B_LA * (1 << 128) + 2 * FA) * (B_L * (1 << 128) + 4 * FA - 2 * FB), p)
_M64 = 1 << 64
_PAIRS_C131_INT = B_HB * (Fr(3, 2) * _M64 + 12 * _PAD_C + 8 + 4 * (6 * _WRAPT_C + 8))
_PAIRS_C131_BND = 4 * _WRAPT_C * _M64 + B_HB * (Fr(3, 2) * _M64 + 6 * B_HB + 12 * _PAD_C + 8 + 4 * (6 * _WRAPT_C + 8))
_KB_C131_DIRECT = Fr(6, r - 1) * max(_PAIRS_C131_INT, _PAIRS_C131_BND) * _PER_IJ_LAT
_PER_STRIP_131 = Fr((2 * (B_LA + 1) * (1 << 128) + 2 * FA) * (2 * (B_L + 1) * (1 << 128) + 4 * FA - 2 * FB), p)
check("c9_kb_131", Fr(9 * 4, r - 1) * _M64 * 4 * (2 * B_HB + 1) * _PER_STRIP_131 <= 48 * KB_BUCKET)
check("c19c_c131", _FOUR_STRIP_MAX == Fr(3, 2) and KB_C131 <= Fr(376, 1000) * KB_BUCKET and _KB_C131_DIRECT <= KB_C131)
F4_L2 = Fr(1037, 1024)
_CELL_W = cd(p, 1 << 108)
_M_CELL = Fr((_CELL_W + FA) * (_CELL_W + 2 * FA - FB), p)
_EPS_H = Fr(6, 1 << 45) + Fr(40, 1 << 64)
_L2_TERM1 = Fr(9, (r - 1)**2) * (1 << 88) * (_M_CELL**2) * (1 << 166) * (1 << 43) * (Fr(16, 9) * F4_L2 + 3 * _EPS_H + _EPS_H**2)
_DBOX = 2 * cd(p, 1 << 44)
_DELTA_UB = cd((_DBOX + FA) * (_DBOX + 2 * FA - FB), p)
_L2_TERM23 = Fr(9, (r - 1)**2) * (_DELTA_UB * 36 * (B1_FOURIER**7) * 15 * SQRT_P_UP + 2 * p)
_L2_BND = 2 * (3 * D_WJ + D_LAB_SYM) * KB_C131
PAIRM_L2 = _L2_TERM1 + _L2_TERM23 + _L2_BND + Fr(2, r)
PAIRM_MAX = KB_C131 + Fr(1, r)
check("c19c_l2", F4_L2 == Fr(1037, 1024) and _L2_TERM23 < Fr(1, 1 << 149) and PAIRM_L2 < Fr(102, 100) * Fr(1, 1 << 131))
# 4. WLT, SQ_TBL, batch defects, 128-bit meter
WLT = [
  (12, 3, 1), (12, 4, 1), (12, 2**66, 2), (6, 2, 1), (6, 2, 1),
  (6, 2**66, 2), (6, 2**63 + 2, 2), (24, 10, 1), (12, 2**66, 2),
]
SQ_MADD_BAD = Fr(36 * (1 << 223), r - 1)
SQ_ADC_BAD = Fr(24 * (1 << 64) * cd(p, 1 << 128), r - 1)
check("c_wlt_sqtbl", SQ_MADD_BAD < Fr(1, 1 << 27) and SQ_ADC_BAD < Fr(1, 1 << 56)
      and (1 << 28) * C0 > ((1 << 30) - 1) ** 2 and ((1 << 31) + 2 + (1 << 28)) * C0 < (1 << 64))
D_WLT = sum(Fr(f * w * C0 * cd(p, 2**(64 * l)), r - 1) for f, w, l in WLT) + SQ_MADD_BAD + SQ_ADC_BAD
FIX_BATCH = sum(FIX_SITES_Y.values()) * CH
QP = Q2 // 2
SHX_BAD, FOLD_BAD = 2**64 * 2**33, 2**66 * C0
SITES = [(144 * L_CHAIN, SHX_BAD, 36), (24 * L_CHAIN, FOLD_BAD, 36)]
D_SITES = sum(Fr(n * bad * mult, r - 1) for n, bad, mult in SITES)
D_YGEN = Fr(YROUNDS * (YPC + 34), r - 1)
D_BATCH = Fr(CH, L_CHAIN) * (D_SITES + Q2 * Fr(6 * (C0 + 1), r - 1)) + CH * D_YGEN
D_PAIR_INVERSE_CHAIN = Fr(584 * (C0 + 1) * L_CHAIN, r - 1)
D_PAIR_INVERSE = Fr(CH, L_CHAIN) * D_PAIR_INVERSE_CHAIN
D_BATCH += D_PAIR_INVERSE
check("pair_chunk_population", D_PAIR_INVERSE == Fr(584 * (C0 + 1) * CH, r - 1) and CHK * CH >= L_CHAIN)
FIX_ROW, FIX_FOLD, FIX_LK7, FIX_SUB, FIX_RW = C0 * 2**192, (2**66 + 1) * 2**128 * C0, 21 * C0 * 2**192, C0 * 2**192, C0 * 2**192
FIXUPS = [("BLK", 8 * L_CHAIN, FIX_LK7, 36), ("SHX", 144 * L_CHAIN, FIX_ROW, 36), ("FDX", 24 * L_CHAIN, FIX_FOLD, 36),
          ("FS", 24 * L_CHAIN, FIX_SUB, 36), ("RW", 96 * L_CHAIN, FIX_RW, 6)]
E_FIX = sum(Fr(n * bad * mult, r - 1) for _, n, bad, mult in FIXUPS) + CHK * D_BATCH * FIX_BATCH + 2 * Q2 * D_WLT
DELTA_F = 1 << 100
check("c_meter_guard", FIX_BATCH * C0 < 2 * FIX_BATCH * (1 << 32))
EF_Q = E_FIX * C0 / (2**32 * (DELTA_F - 34 * FIX_BATCH))
# 5. Phase 0 mining + Vandermonde GF(1024) + Phase 1-5 
RHO = Fr(r, r - 1)**2
SLF = 6 * RHO * Fr(2**256, r)
SL6 = 6 * L_CHAIN * Fr(2**256, r)
D_DROP = 2 * SLF * L_CHAIN / (B_CAP - 2 * L_CHAIN - SL6)**2
CLUST_BATCH = M_G * LEAVES * Q2
FIXED_LEAVES = 2 * CLUST_BATCH
PARTNER_PAIRS = CLUST_BATCH * (CLUST_BATCH - 1)
P1 = Fr(6 * (r - 1) + 1, r * r)
P1_GOOD = Fr(6 * (r - 1), r * r) * (1 - 3 * D_WJ - D_LAB_SYM) - 12 * D_WLT / r
K_U_CLUST = LEAVES * M_G * MX
W_ELL = 1 + 47 * (3 * D_WJ + D_LAB_SYM)
SAMEX_FAC = Fr(CLUST_BATCH - K_U_CLUST, CLUST_BATCH - 1) * Fr(r, r - 2) * W_ELL + Fr(96 * (K_U_CLUST - 1), CLUST_BATCH - 1)
KB_M, KB64 = KB(KEYBITS + D1 + D2), KB(64)
LA = Fr(6, r) / P1_GOOD
D_M = Fr(138 * 13 + 6 * 10 + 2 * 144 * 13 + 3 * 144 * (25 + 63 + 75), 2)
DSY = (3 * 144)**2 * 1408 * 24 * K_U_CLUST
DWS = 48 * RHO * CLUST_BATCH * D_WLT * (2 + D_M) + DSY
SIP = 240 * RHO * KB_M
CAP_H = 1 << 46
CAND_CAP = 1 << 35
REQ_CAP = 256 * 119 * 2**39
LOG2_POOLS = 15; N_POOLS = 1 << LOG2_POOLS; R_POOL = N_POOLS // M_G; K_GEN = NODES // N_POOLS
T_AP_LO, T_AP_HI = 0xf000_0000_0000_0000, 1 << 64
SUB_AP_BYTES = 1 << 38
BT2_BANK_BYTES = 64
SUB_AP_64P = 1 << 56
P1_W01_AP_LO = 0x0900_0000_0000_0000
P1_W0_BANK_BYTES = 1 << 38
P1_W1_BANK_BYTES = 1 << 38
P1_W2_BANK_BYTES = 64
P1_W2_AP_LO = tuple(0x0900_1800_0000_0000 + 64 * j for j in rn(MX))
BANK_BYTES = SUB_AP_BYTES
W3, SH3 = (86, 85, 85), (0, 86, 171)
WF, SHF = (45, 89, 89), (0, 45, 134)
W_BT, W_P1 = (96, 96, 64), (96, 96, 64)
check("c_t_windows", sum(W3) == 256 and sum(WF) == 223 and sum(W_BT) == 256 and sum(W_P1) == 256
      and SH3 == (0, 86, 171) and SHF == (0, 45, 134))
TBLDK_ROW = 487 + 6 * 43
T_FAMIDS = dc(P1=tuple(rn(96)), E=(96,97,98), G=(99,100,101), F=(102,103), FWD=(104,105),
              A2=(106,107,108), A3=(109,110,111), A4=(112,113,114), A5=(115,116,117), BT=(118,119,168), P1_W2=tuple(rn(120, 168)))
FAM_BASE_64P = {96:0xf0,97:0xf1,98:0xf2,99:0xf3,100:0xf4,101:0xf5,102:0xf6,103:0xf7,104:0xf8,105:0xf9,
                106:0x01,107:0x02,108:0x03,109:0x04,110:0x05,111:0x06,112:0x0d,113:0x0e,114:0x0f,115:0x07,116:0x0a,117:0x0b}
SQ_AP_T0_LO, SQ_AP_T0_BYTES = 0x7400_0000_0000_0000, 1 << 55
SQ_AP_T1_LO, SQ_AP_T1_BYTES = 0x7600_0000_0000_0000, 1 << 55
SQ_AP_T2_LO, SQ_AP_T2_BYTES = 0x7800_0000_0000_0000, 1 << 56
T_BANK_START = 1 << 15
T_LOADS_INC = Fr(41, 2)
TBLDP1_ROW, TBLDP1_FIX = Fr(7247, 512), 24
TBLDP1_W2_ROW, TBLDP1_W2_FIX = 40, 26
TBLDSQ_ROW, TBLDSQ_FIX = Fr(57, 4), 36
TBLDF_BT1_ROW, TBLDF_BT1_FIX = 40, 10
T_SPEC = dc(
  BT0_G=(1,1,(96,),(SUB_AP_BYTES,),64,TBLDF_BT1_ROW,TBLDF_BT1_FIX,(1,)),
  BT1_G=(1,1,(96,),(SUB_AP_BYTES,),64,TBLDF_BT1_ROW,TBLDF_BT1_FIX,(1,)),
  BT2_G=(1,1,(64,),(BT2_BANK_BYTES,),64,TBLDF_BT1_ROW,TBLDF_BT1_FIX,(1,)),
  SQ_0 = (1, 1, (113,), (SQ_AP_T0_BYTES,), 64, TBLDSQ_ROW, TBLDSQ_FIX, (1,)),
  SQ_1 = (1, 1, (113,), (SQ_AP_T1_BYTES,), 64, TBLDSQ_ROW, TBLDSQ_FIX, (1,)),
  SQ_2 = (1, 1, (114,), (SQ_AP_T2_BYTES,), 64, TBLDSQ_ROW, TBLDSQ_FIX, (1,)),
  P1_0 = (N_POOLS, MX, (96,), (P1_W0_BANK_BYTES,), 64, TBLDP1_ROW, TBLDP1_FIX, (1,)),
  P1_1 = (N_POOLS, MX, (96,), (P1_W1_BANK_BYTES,), 64, TBLDP1_ROW, TBLDP1_FIX, (1,)),
  P1_2 = (N_POOLS, MX, (64,), (P1_W2_BANK_BYTES,), 64, TBLDP1_W2_ROW, TBLDP1_W2_FIX, (1,)),
  E = (N_POOLS, 1, W3, (SUB_AP_64P,)*3, 2048, 8 * TBLDK_ROW, 8 * 4268, (1, 1, 1)),
  G = (N_POOLS, 1, W3, (SUB_AP_64P,)*3, 2048, 8 * TBLDK_ROW, 8 * 4268, (1, 1, 1)),
  F = (N_POOLS, 1, WF[1:], (SUB_AP_64P,)*2, 2048, 8 * TBLDK_ROW, 8 * 4268, (1, 1)),
  FWD = (N_POOLS, 1, WF[1:], (SUB_AP_64P,)*2, 1024, 640, 92, (1, 1)),
  A2 = (N_POOLS, 1, W3, (SUB_AP_64P,)*3, 1024, 640, 92, (1, 1, 1)),
  A3 = (N_POOLS, 1, W3, (SUB_AP_64P,)*3, 1024, 640, 92, (1, 1, 1)),
  A4 = (N_POOLS, 1, W3, (SUB_AP_64P,)*3, 256, 160, 26, (1, 1, 1)),
  A5 = (N_POOLS, 1, W3, (SUB_AP_64P,)*3, 256, 160, 26, (1, 1, 1)),
)
check("c_t_banks_full", all((1 << w) * rb % bb == 0 for _, _, ws_, bbs, rb, _, _, _ in T_SPEC.values() for w, bb in zip(ws_, bbs)))
check("c_t_famids", len({i for t in T_FAMIDS.values() for i in t}) == 169 and max(i for t in T_FAMIDS.values() for i in t) < 169)
T_BANKS_TOT = {k: cp_ * nt * sum((1 << w) * rb // bb for w, bb in zip(ws_, bbs))
               for k, (cp_, nt, ws_, bbs, rb, _, _, _) in T_SPEC.items()}
T_BYTES_DATA = {k: cp_ * nt * sum((1 << w) * rb for w in ws_)
        for k, (cp_, nt, ws_, bbs, rb, _, _, _) in T_SPEC.items()}
T_BUILD_ROWS = {k: cp_ * nt * sum((1 << w) * cr_ for w in ws_)
        for k, (cp_, nt, ws_, bbs, rb, cr_, _, _) in T_SPEC.items()}
T_BUILD_BANKS = {k: cp_ * nt * sum(((1 << w) * rb // bb) * sb_ * (cs_ + T_BANK_START) for w, bb, sb_ in zip(ws_, bbs, sbs))
                 for k, (cp_, nt, ws_, bbs, rb, _, cs_, sbs) in T_SPEC.items()}
N_T_BT = T_BANKS_TOT["BT0_G"] + T_BANKS_TOT["BT1_G"] + T_BANKS_TOT["BT2_G"]
_K6_64P_FAMS = ("E", "G", "F", "FWD", "A2", "A3", "A4", "A5")
N_T_64P = sum(T_BANKS_TOT[k] for k in _K6_64P_FAMS)
N_T_LARGE = N_T_BT + N_T_64P
N_T_W0, N_T_W1, N_T_W2 = T_BANKS_TOT["P1_0"], T_BANKS_TOT["P1_1"], T_BANKS_TOT["P1_2"]
N_T_SQ0, N_T_SQ1, N_T_SQ2 = T_BANKS_TOT["SQ_0"], T_BANKS_TOT["SQ_1"], T_BANKS_TOT["SQ_2"]
N_T = N_T_LARGE + N_T_W0 + N_T_W1 + N_T_W2 + N_T_SQ0 + N_T_SQ1 + N_T_SQ2
check("c_t_bank_field", N_BANK + N_T < (1 << 88)
      and sum(T_BANKS_TOT[k] for k in _K6_64P_FAMS) <= (1 << 62)
      and N_T_BT == 3 * (1 << 64)
      and T_BANKS_TOT["SQ_0"] == (1 << 64) and T_BANKS_TOT["SQ_1"] == (1 << 64) and T_BANKS_TOT["SQ_2"] == (1 << 64)
      and T_BANKS_TOT["P1_0"] == MX * (1 << 79) and T_BANKS_TOT["P1_1"] == MX * (1 << 79) and T_BANKS_TOT["P1_2"] == MX * (1 << 79)
      and (3 * MX + 1) * (1 << 79) < (1 << 88))
BT2_PRIV_BUILD = 0
T_BUILD_BT = sum(T_BUILD_ROWS[k] + T_BUILD_BANKS[k] for k in ("BT0_G", "BT1_G", "BT2_G"))
T_BUILD_OTHER = sum(T_BUILD_ROWS[k] + T_BUILD_BANKS[k] for k in T_SPEC if k not in ("BT0_G", "BT1_G", "BT2_G"))
T_BANKS_POOL = {k: v // N_POOLS if k not in ("BT0_G", "BT1_G", "BT2_G", "SQ_0", "SQ_1", "SQ_2") else v for k, v in T_BANKS_TOT.items()}
T_ROWS_POOL = {k: nt * sum(1 << w for w in ws_) for k, (_, nt, ws_, _, _, _, _, _) in T_SPEC.items()}
SAME_M_NODE_PAIRS = M_G * (N_CLUST * N_CLUST * (R_POOL - 1) // R_POOL) // 2
SHARED_BOTH_CLUST_PAIRS = (N_CLUST * N_CLUST // (R_POOL * R_POOL) - N_CLUST) // 2
ACP = N_CLUST * (N_CLUST - 1) // 2
GOOD_NODE_PAIRS = SAME_M_NODE_PAIRS + SHARED_BOTH_CLUST_PAIRS * (M_G * (M_G - 1) // 2) + (ACP - SHARED_BOTH_CLUST_PAIRS) * (M_G * (M_G - 1))
YB = 256; YR_MINE = 992; PTS_MINE_CHAIN = YR_MINE * YPC
K_MINE_FILT = 6
L_MINE = 1 << (256 - K_MINE_FILT)
M_MINE_BUCKETS = 1 << (193 - K_MINE_FILT)
N_SMALL_ERR = 7 * SQRT_P_UP * B1_FOURIER + 2
N_SMALL_LO = L_MINE - N_SMALL_ERR
N_SMALL_HI = L_MINE + N_SMALL_ERR
P_A_SMALL_HI = Fr(N_SMALL_HI, r - 1)
P_A_SMALL_LO = Fr(N_SMALL_LO, r)
check("c_n_small_weil", N_SMALL_LO > 0 and P_A_SMALL_HI < Fr(1, 1 << K_MINE_FILT) + Fr(1, 1 << 115) and P_A_SMALL_LO > Fr(1, 1 << K_MINE_FILT) - Fr(1, 1 << 115))
P_EWV = 2 * D_WLT + Fr(36 * C0, r - 1)
P_FS_BORROW = P_A_SMALL_HI
BWD_INC = BWD_INC_MAX - 2 + P_EWV + P_FS_BORROW
NBATCH_MINE = 8 * 59489000 * YB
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
  return P2(exp_arg / LN2[1])[1]
POIS_LT_K = _pois_chernoff_lt(MU_POOL_LO, K_NEED_MINE - 1)
TKT_CAP, TKT_LAM = 1 << 24, 10000000
def _pois_chernoff_gt(lam, m):
  t = Fr(m - lam, m + lam); exp_arg = m - lam - 2 * m * (t + t**3 / 3 + t**5 / 5)
  assert exp_arg < 0
  return P2(exp_arg / LN2[1])[1]
P_TKT_TAIL = _pois_chernoff_gt(TKT_LAM, TKT_CAP + 1)
CS_TKT = 2 * GAMMA_MINE_CROSS * _CS_NEIGH_FACTOR * (1 + RHO * RHO) * (2 * P_BUCKET_MAX)**2
P_TKT_POOL = P_TKT_TAIL + CS_TKT
LAM_ORD = S_MINE_TOT * S_MINE_TOT * P_A_SMALL_HI * P_BUCKET_MAX
check("c19b_tickets", LAM_ORD <= TKT_LAM and P_TKT_POOL < Fr(1, 2**44))
P_FAIL_ALL_POOLS = POIS_LT_K + CS_POOL + P_CELL171_MASK + P_SAME_CHAIN_POOL + P_CHAIN_COUPLE_POOL + P_TKT_POOL
SAME_OFF_VAND = (2 * LEAVES * MX)**2 + (M_G // R_POOL) * (LEAVES * MX)**2 + Fr(K_U_CLUST * K_U_CLUST, N_CLUST)
LAM_UNFILT = S_MINE_TOT * S_MINE_TOT * P_BUCKET_MAX
P_BAD_X = (65536 * sum((LAM_ORD**(d_ - 1)) * (2 * LAM_UNFILT / r) for d_ in (2, 3, 4))
           + 65536 * sum((LAM_ORD**(d_ - 1)) * (S_MINE_TOT * S_MINE_TOT) * Fr(30 * (1 << 63), r * r) for d_ in (2, 3)))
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
check("c19b_mine", MU_POOL_LO > K_NEED_MINE and POIS_LT_K < Z2(-80, 1) and P_FAIL_ALL_POOLS < Z2(-40, 1) and P_BAD_X < Z2(-140, 1) and P_MINE_CAPS < Z2(-40, 1))
# 6. 45000-group power-law schedule, with 2^26 slots pe
G_BASE, G_EXP = 45000, 56
BANK_SLOT_BITS = 26
BANK_SLOTS = 1 << BANK_SLOT_BITS
ARCHIVE_CAP = 1024 * BANK_SLOTS
def group_sizes(q1):
  ms = [0]; o = G_BASE**G_EXP; J = q1**32
  for g in rn(1, G_BASE):
    I = J * (g**G_EXP); m = int(q1 * ((g / G_BASE)**(G_EXP / 32.0))) + 2
    while m**32 * o > I: m -= 1
    while ((m + 1)**32) * o <= I: m += 1
    ms.append(m)
  ms.append(q1)
  qs = [b - a for a, b in zip(ms, ms[1:])]
  return qs, ms
Q1GD = 256 * 15500000000
check("c19d_pack", Q1GD < (1 << 45) and N_CLUST == (1 << 48) and NODES == (1 << 58) and NBATCH_MINE * PTS_MINE_CHAIN < (1 << 56))
Q1G, MQ1 = group_sizes(Q1GD)
G_GROUPS = len(Q1G)
check("c19e_archive_cap", max(Q1G) <= ARCHIVE_CAP and min(Q1G) >= 1 and sum(Q1G) == Q1GD and MQ1[-1] == Q1GD)
ck = P_FAIL_ALL_POOLS + P_SAME_A_ALL + P_BAD_X + D_XMINE_ALL + P_MINE_ZERO_ALL + P_X_ORBIT_ALL_POOLS + P_MINE_CAPS
d5 = P1 * P1 + Fr(36, (r - 1)**2)
cf = KB(D1 + D2)
cz = Fr(K_U_CLUST * L_CHAIN, r - 1) * cf**2
cp = SAMEX_FAC * PARTNER_PAIRS + CLUST_BATCH * CLUST_BATCH + 96 * K_U_CLUST * K_U_CLUST
cr = 1 + Fr(1, r)
def spx(q1p):
  n0p = LEAVES * q1p * Q2; Sp = NODES * n0p; gamma = GOOD_NODE_PAIRS * (n0p * n0p)
  I = gamma * P1; mu = gamma * P1_GOOD; cs = gamma * (2 * CLUST_BATCH * Sp) * d5; e_hi = enh(mu)
  d_f = SLF * q1p * (EF_Q + CHK * D_BATCH)
  m_p2 = Sp * cf + 1; v_p2 = Sp * (K_U_CLUST * cf + cz) + 1
  d_p2 = v_p2 / Fr(CAP_H - FIXED_LEAVES - m_p2 - CAP_H // 4)**2 + LA * Sp * D_WLT * cf / (CAP_H // 4)
  lam_int = RHO * (Sp + FIXED_LEAVES) * KB_M + 2 * RHO * Sp * D_WLT * KB_M * (1 + D_M)
  dw = RHO * Sp * D_WLT * (2 + D_M) + DWS
  alpha_cross = (2 * K_U_CLUST + SAMEX_FAC * (CLUST_BATCH - 1)) * Sp + cp
  other_h = RHO * (Fr(Sp) * Sp * cf * KB_M + alpha_cross * KB_M + 2 * L_CHAIN * cf) + SIP * Sp
  d_cl = (other_h + KB_M * dw * (LA * cf * Sp + 2 * FIXED_LEAVES)) / (CAND_CAP - 82948)
  other_g = RHO * KB_M * (Fr(n0p) * Sp * 2 + 2 * LEAVES * MX * Sp + 96 * K_U_CLUST * n0p + 96 * LEAVES * MX * K_U_CLUST)
  d_rq = (other_g + 2 * KB_M * n0p * dw) / (REQ_CAP - 2 * L_CHAIN - 200000)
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
PDR = math.lcm(*[x.denominator for x in DF]); PRN = [int(x * PDR) for x in DF]
def phig(q):
  m, t = pq(q); e = enh(m) + t
  return e.numerator * PDR + sum(c_ * math.comb(q, k) for k, c_ in en(PRN)) * e.denominator, e.denominator * PDR
_PGN, _PGD = P1_GOOD.numerator, P1_GOOD.denominator
_TA, _TB = 2 * cr * P1, K_U_CLUST * cf + cz
_TAN, _TAD, _TBN, _TBD, _CFN, _CFD = _TA.numerator, _TA.denominator, _TB.numerator, _TB.denominator, cf.numerator, cf.denominator
_CC = CAP_H - FIXED_LEAVES - 1 - CAP_H // 4
def _enh_int(mn, md):
  if mn <= 0: return 1 << 96
  J = 0
  while mn > (md << J): J += 1
  u = (mn << 72) // (md << J); n = -u
  I = K = hi = 1 << 84
  for k in rn(1, 19):
    dk = k << 72
    a, b = K * n, I * n
    I, K = a // dk, (b + dk - 1) // dk
    hi += K
  e = cd(u * max(abs(I), abs(K)) * 20, (19 * 20 << 72) - 19 * u) + 2
  a = (hi + e) << 12
  for _ in rn(J): a = (a * a + (1 << 96) - 1) >> 96
  return a
_PR_Q = [(x << 512) // PDR for x in PRN]
_PQ0, _PQ1, _PQ2, _PQ3, _PQ4, _PQ5 = _PR_Q
_PR0, _PR1, _PR2, _PR3, _PR4, _PR5 = PRN
def phig_num(q, fb=192):
  n = LEAVES * q * Q2; g = GOOD_NODE_PAIRS * n * n
  a = _enh_int(g * _PGN, _PGD)
  e256 = a << 160
  if e256 >= (1 << 256): return 1 << 256
  tn = _TAN * g * (NODES * n * _TBN + _TBD) * _CFD * _CFD
  td = _TAD * _TBD * (_CC * _CFD - NODES * n * _CFN) ** 2
  t512 = (tn << 512) // td
  c2 = q * (q - 1) >> 1; c3 = c2 * (q - 2) // 3; c4 = c3 * (q - 3) >> 2; c5 = c4 * (q - 4) // 5
  a512 = _PQ0 + _PQ1 * q + _PQ2 * c2 + _PQ3 * c3 + _PQ4 * c4 + _PQ5 * c5
  err_ub = 1 + q + c2 + c3 + c4 + c5
  lo_512 = t512 + a512; hi_512 = lo_512 + 1 + err_ub
  c_lo = (lo_512 + (1 << 256) - 1) >> 256
  c_hi = (hi_512 + (1 << 256) - 1) >> 256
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
PHIN = [1 << 256] + [phig_num(q) for q in MQ1[1:-1]]
check("c_phi_int", all(phig_num(q) == (lambda N, D: 1 << 256 if N >= D else cd(N << 256, D))(*phig(q)) for q in MQ1[1:-1][::1000] + [MQ1[-2]]))
check("c32_mono", all(a >= b for a, b in zip(PHIN, PHIN[1:])))
MSG = 256
GEN_MUL = 912688
YR_WORDS_OLD, YR_WORDS_NEW = 651, 1506
YR_FIX, YR_BLK, YR_BLK_MINE = 22558, 62315 + YPC * (YR_WORDS_NEW - YR_WORDS_OLD), 21636
CHAIN_ADD = 24485
CHAIN_SET = 2 * GEN_MUL + 17 * CHAIN_ADD
Y_TRANSPORT = 353; OFFER = 576
METER_CHUNK = 15
def y_group(q):
  o = cd(q, M_G)
  J = YROUNDS * (cd(o, YB) * YR_FIX + o * YR_BLK) + o * CHAIN_SET
  I = cd(q * L_CHAIN * Y_TRANSPORT, M_G)
  card54_y = 1024 * cd(q, M_G) * L_CHAIN + 16 * cd(q, M_G)
  return J + I + card54_y
XSETUP = 2**17; ENTRY_X = 18 + 14 + 8
COIN_SCALAR = 64; BATCH_SETUP = 9544; INV_CALL = 16; HEADER = 80
PROGRAM_BYTES = 1 << 20
PROGRAM_SOURCE_BYTES = 541340
PROGRAM_ANALYTIC_BYTES = 262144
check("c_program_construction", PROGRAM_SOURCE_BYTES + PROGRAM_ANALYTIC_BYTES <= PROGRAM_BYTES)
COLD_EXTRA = 2**22 + 2**21
NODE_INIT = (PROGRAM_BYTES // 32) * 2 * MSG + COLD_EXTRA
COLD_SCHEDULE = (G_BASE + 1) * 46 * 16 * 65536
check("c_cold_schedule", COLD_SCHEDULE < (1 << 41))
COLD_EXPLICIT_BOUND = ((ALLN + N_BANK + N_T + 1) * (1 << 24)
                       + NODES * (1 << 27) + N_HOME * (1 << 24) + N_CLUST * (4 * (1 << 26) + 8) + (1 << 41))
COLD_PROTOCOL_ALLOWANCE = 1 << 114
check("c_cold_explicit", COLD_EXPLICIT_BOUND <= COLD_PROTOCOL_ALLOWANCE)
COLD_TOTAL = (ALLN + N_BANK + 1) * NODE_INIT + COLD_PROTOCOL_ALLOWANCE + KSEL_BUILD
T_SETUP = MX * XSETUP + (4 * MX + 4) * MSG + 4096
T_NODE = NODE_INIT + T_SETUP
T_BUILD_BARRIER = 7 * (40 * (N_T + NODES + 1) + 2 * (N_T + NODES + 1) * MSG)
POOLREG_INIT = 16
def bank_control(q):
  return N_CLUST * (3 * 4096 * cd(q, BANK_SLOTS) + 8 * q + 4096) + 256
ZW = 1048576; ZERO_PASS = 8194; STOP_CHECK = 5
NBAR_ALLOW = 418009; PHASE_CTRL_G = 18304000; OUTPUT = 2**20
MULX, SQRX, ADDX = 109, 83, 27
SQRC = 104
PF_CAND = 49 + 17 + 13 + 2 * SQRC
DBL, MADD_ = 2 * MULX + 5 * SQRX + 10 * ADDX, 8 * MULX + 3 * SQRX + 10 * ADDX
CAND_LEAVES = 6 * CHAIN_ADD + 12 * MULX
RESOLVE_RESERVE = 1 << 21
REQ_RESERVE = 4096
CAND_ITEM = MX * 4 * 8 * 2 * MSG + 2 * MX * CAND_LEAVES + (MX * LEAVES)**2 * 600 + 2 * (384 * 200 + GEN_MUL)
RESOLVE = 2 * CAND_ITEM + 1 + MX * RESOLVE_RESERVE
REQ_SERVE = 2**10 + 2 * GEN_MUL + CHAIN_ADD + MX * REQ_RESERVE
check("c_jdrop", CAND_ITEM == MX * 4 * 8 * 2 * MSG + 2 * MX * CAND_LEAVES + (MX * LEAVES)**2 * 600 + 2 * (384 * 200 + GEN_MUL)
      and RESOLVE == 2 * CAND_ITEM + 1 + MX * RESOLVE_RESERVE and REQ_SERVE == 2**10 + 2 * GEN_MUL + CHAIN_ADD + MX * REQ_RESERVE)
BARRIER_MSGS = 2 * (N_HOME + NODES)
BARRIER = max(2**12 * ALLN, 7 * (40 * ALLN + BARRIER_MSGS * MSG))
EXCH_ROW = ALLN * 4 * 2**10 + 2 * ALLN * MSG
HR_INIT = N_HOME * H_RESET_INIT
SG = [NODES * LEAVES * q * Q2 for q in Q1G]
SG_FULL = NODES * LEAVES * Q1GD * Q2
PAIRM = PAIRM_L2
PJ_MEAN = Fr(671, 864) + JPATH * (2 * D_WJ + Fr(1, r - 1))
_LINC = FWD_INC + BWD_INC + KEY_INC - EMIT_INC
_LN, _LD = _LINC.numerator, _LINC.denominator
_L_PER_Q = CHK * (FB_FIX + COIN_SCALAR + 41 + INV + INV_CALL + KEY_FIX + METER_CHUNK) + BATCH_SETUP + (OFFER * 1023 // 1024 + 8 * 4096)
_SX_K = N_CLUST * CLUST_BATCH * (CLUST_BATCH - 1) // 2
WGL, WGR, WGG_FIX, MAIN_G, SAMEX, TRIPLES_G, QUADS_G = [], [], [], [], [], [], []
_p_c3, _p_c4 = 0, 0
for g, q in en(Q1G):
  s = SG[g]
  leaf_ = NODES * q * _L_PER_Q + NODES * y_group(q) + bank_control(q) + (NODES * q * Q2 * _LN + _LD - 1) // _LD
  route_ = s * EMIT
  gp = NODES * LEAVES * MQ1[g] * Q2
  samex_ = _SX_K * q
  main_ = s * gp + s * (s - 1) // 2 - samex_
  WGL.append(leaf_); WGR.append(route_)
  WGG_FIX.append(N_HOME * OVF_SCAN_GRP + ALLN * STOP_CHECK)
  MAIN_G.append(main_); SAMEX.append(samex_)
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
                  + S_MINE_TOT * CAP_H * (OVF_CHAIN_VISIT + OVF_VER)
                  + N_HOME * CAND_CAP * (OVF_LS1 + RESOLVE + 2 * REQ_SERVE + 8 * MSG + PF_CAND))
DEF_MINE = ceilf(_P_MINE_DEF * W_MINE_DET_MAX)
PSEL_STATIC_CEILING = 3 * (1 << 23) * 4 + TKT_CAP * (96 + 6 * (2 * K_NEED_MINE + 1) * 16)
PSEL_POOL = 1 << 52
check("c_psel_ceiling", PSEL_STATIC_CEILING <= PSEL_POOL)
ROUTE_MINE = (S_MINE_EMIT * (XEMIT_EMIT_EXTRA + OVF_P0_REC + HH_OVF_CLR_REC) + N_HOME * OVF_SCAN_GRP
              + OVF_CHAIN_VISIT * E_VIS_MINE + OVF_VER * E_K2_MINE + OVF_LS1 * E_CAND_MINE
              + E_CAND_MINE * (RESOLVE + 2 * REQ_SERVE + 8 * MSG + PF_CAND) + GENERIC_WAVE_MINE + DEF_MINE + EXCH_ROW
              + PSEL_POOL + TKT_CAP * (5 * MSG + 32) + 2 * K_NEED_MINE * (REQ_SERVE + 5 * MSG)
              + N_POOLS * (MSG + 4 + (MX // 2) * 4 * MSG)
              + ALLN * (MSG + STOP_CHECK) + NODES * MX * (4 * MSG)
              + N_HOME * HH_OVF_CLR_FIX
              + HR_INIT + 5 * BARRIER)
E_MINE = NODES * GEN_MINE_NODE + ROUTE_MINE
P1_ROWS_TOT = N_POOLS * MX * ((1 << 96) + (1 << 96) + (1 << 64))
E_P1_CARRY = ceilf(2 * S_MINE_TOT * S_MINE_TOT * P_BUCKET_MAX * Fr(12 * C0 * cd(p, 1 << 64), r - 1) * 3 * 2 * ((1 << 96) + (1 << 96))) + 3 * (N_T_W0 + N_T_W1)
_Z_8MIB_INL = (1 << (HB + 5)) // (8 << 20)
_Z_8MIB_OVF = (1 << (HB_OVF + 3)) // (8 << 20)
ZERO_INIT = N_HOME * ((_Z_8MIB_INL + _Z_8MIB_OVF) * ZERO_PASS + 2)
E_PRE = (COLD_TOTAL + E_MINE + NODES * (3 * cd(Q1GD, M_G) + 1) * COIN_SCALAR + NODES * MX * XSETUP
         + NODES * MX * CH * ENTRY_X + NODES * HEADER + NODES * 64
         + ZERO_INIT + HR_INIT + NODES * XTBLD_PRIV + T_BUILD_OTHER + E_P1_CARRY + T_BUILD_BT + N_T * T_NODE + T_BUILD_BARRIER
         + NODES * POOLREG_INIT)
_SIPT = 240 * RHO
PCFA = NODES * (3 * Q1GD + 3 * NBATCH_MINE + 1) * Fr(1, 2**254)
P_EXC = P_X_ORBIT_ALL_POOLS + P_BAD_X + D_XMINE_ALL + P_MINE_ZERO_ALL + PCFA
BATCH_EXTRA = (MSG - 128) + max(0, 2 * 7 * (40 + 2 * MSG) - 8192)
EXTRA8_BAR = 8 * max(0, cd(BARRIER, ALLN) - 4096) * NODES
_OVF_PER_REC_MAX = H_HIT_DELTA + OVF_SCAN_REC
W_DET_MAX = (sum(WGL[g] + WGR[g] + WGG_FIX[g] + EXCH_ROW for g in rn(G_GROUPS))
             + 2 * (SG_FULL // LEAVES) + 3 * P1_ROWS_TOT
             + NODES * Q1GD * (B_CAP // CH + 1) * FIX_BATCH * max(FIX_EXTRA.values()) + SG_FULL * JPATH
             + SG_FULL * (_OVF_PER_REC_MAX + 1 + CAP_H * (OVF_CHAIN_VISIT + OVF_VER + OVF_LS1))
             + N_HOME * CAND_CAP * (RESOLVE + 2 * REQ_SERVE)
             + NODES * Q1GD * BATCH_EXTRA + EXTRA8_BAR * Q1GD)
EXC_WORK = ceilf(P_EXC * W_DET_MAX)
PAIR_INVERSE_ALL = NODES * Q1GD * CHK * D_PAIR_INVERSE
PAIR_INVERSE_EXC_WORK = ceilf(PAIR_INVERSE_ALL * W_DET_MAX)
_SIBS = (1 << (HB - HB_OVF)) - 1
_OVF_GROUPS = 1 << (HB - HB_OVF)
c4 = 2 * K_U_CLUST * SG_FULL + SAMEX_FAC * SG_FULL * (CLUST_BATCH - 1) + SAMEX_FAC * PARTNER_PAIRS + CLUST_BATCH * CLUST_BATCH + 96 * K_U_CLUST * K_U_CLUST
ELIST = RHO * (Fr(SG_FULL) * SG_FULL * KB_M + c4 * KB_M) + _SIPT * KB_M * SG_FULL + 82944
PAIR_SAMEX = Fr(CLUST_BATCH - K_U_CLUST, CLUST_BATCH - 1) * Fr(r, r - 2) * W_ELL * PAIRM_MAX + Fr(96 * (K_U_CLUST - 1), CLUST_BATCH - 1) * (KB_BUCKET + Fr(1, r))
SXV = PAIR_SAMEX * (_OVF_PER_REC_MAX + OVF_CHAIN_VISIT) * sum(SAMEX) + EXC_WORK + PAIR_INVERSE_EXC_WORK
BRACKET = RHO * (Fr(SG_FULL) * SG_FULL * KB(D1 + D2) + c4) + _SIPT * SG_FULL + 82944
DEFV = (_OVF_PER_REC_MAX + OVF_CHAIN_VISIT) * D_BATCH * (CAP_H * SG_FULL + sum(SAMEX))
DEFL_PAIRS = 2 * D_BATCH * BRACKET + D_BATCH * CAP_H * SG_FULL
DEFK2, DEFL, DEFJ = OVF_VER * DEFL_PAIRS, OVF_LS1 * DEFL_PAIRS, (JPATH + Fr(2, LEAVES)) * D_BATCH * SG_FULL
E_FIX_WORK = NODES * Q1GD * E_FIX * max(FIX_EXTRA.values())
E_CAND_WORK = (ELIST + DEFL_PAIRS) * RESOLVE
E_REQ_WORK = (ELIST + DEFL_PAIRS) * (2 * REQ_SERVE)
_OVF_DC = Fr(3 * (NODES // 32768) * NODES, GOOD_NODE_PAIRS)
_OVF_MU_SCALE = 1 + 2 * _OVF_DC * TFULL["mu"]
_OVF_CORRUPT = 3 * 256 * L_CHAIN * M_G * B_CAP * LEAVES * MX
_OVF_N0 = LEAVES * Q1GD * Q2
_K_CORR, _K_DEF, _K_CLN = 256, 1 << 26, 64
_OVF_SL_N = Fr(3, 32768) * SG_FULL
_OVF_SL_CL = RHO * (_OVF_SL_N**2 + _OVF_SL_N * (2 * K_U_CLUST + SAMEX_FAC * (CLUST_BATCH - 1))) * KB_M + SIP * _OVF_SL_N
_OVF_SP = TFULL["Sp"]; _OVF_VP2 = _OVF_SP * (K_U_CLUST * cf + cz) + 1
_OVF_GAP = CAP_H - FIXED_LEAVES - (_OVF_SP * cf + 1) - CAP_H // 4
_OVF_DP2_D = _OVF_VP2 / Fr(_OVF_GAP - _K_CORR)**2 - _OVF_VP2 / Fr(_OVF_GAP)**2
_OVF_CND = CAND_CAP - 82948
_OVF_CRES = _K_CORR * (_K_CORR - 1) // 2 + _K_CORR * (_K_CLN - 1 + _K_DEF) + CAND_CAP // 32
_OVF_DCL_D = TFULL["d_cl"] * Fr(_OVF_CND, _OVF_CND - _OVF_CRES) - TFULL["d_cl"]
_OVF_HOME_LOSS = (LA * cf * _OVF_CORRUPT / _K_CORR + LA * cf * _OVF_SL_N * D_WLT / _K_DEF
                  + LA * cf * _OVF_SL_CL / (_K_CLN * (_K_CLN - 1) // 2) + TFULL["g_def"]
                  + LA * cf * _OVF_CORRUPT * _OVF_SP * (1 + D_M) * KB_M / (CAND_CAP // 32)
                  + LA * FIXED_LEAVES * _OVF_CORRUPT * (1 + D_M) * KB_M + _OVF_DP2_D + _OVF_DCL_D)
_OVF_R_EXTRA = (GOOD_NODE_PAIRS * (_OVF_N0**2) * P1 * cr
                * (2 * _OVF_HOME_LOSS
                   + 2 * _OVF_CORRUPT * (_OVF_N0 + LA * LEAVES * Q2) * (1 + D_M) * KB_M / (REQ_CAP - 2 * L_CHAIN - 200000)))
check("c_phi_ovf_small", _OVF_CRES < _OVF_CND and _OVF_DC * TFULL["mu"] < Fr(1, 2) and _OVF_R_EXTRA < Fr(1, 1 << 13))
check("c_sib7_coarse", (2 * _OVF_GROUPS - 1) * 48 <= _OVF_GROUPS * 96)
_OVF_EXTRA_256 = cd(_OVF_R_EXTRA * (1 << 256), 1)
_OMN, _OMD = _OVF_MU_SCALE.numerator, _OVF_MU_SCALE.denominator
PHIN_OVF = [min(1 << 256, (p_ * _OMN + _OMD - 1) // _OMD + _OVF_EXTRA_256) for p_ in PHIN]
check("c_phi_ovf_ge", all(a >= b for a, b in zip(PHIN_OVF, PHIN)))
def _ps(a): return Fr(sum(p_ * x_ for p_, x_ in zip(PHIN, a)), 1 << 256)
def _ps_ovf(a): return Fr(sum(p_ * x_ for p_, x_ in zip(PHIN_OVF, a)), 1 << 256)
WQ = _ps(Q1G)
_WMAIN = _ps_ovf(MAIN_G)
_WTRIPLES = _ps_ovf(TRIPLES_G)
_WQUADS = _ps_ovf(QUADS_G)
DEFWLT = (_WMAIN * RHO * D_WLT * (2 + D_M) * ((_OVF_PER_REC_MAX + _OVF_GROUPS * (OVF_CHAIN_VISIT + OVF_VER)) * KB_C131 + (4 * OVF_INL_HIT + OVF_LS1 + RESOLVE + 2 * REQ_SERVE) * KB_M)
          + SG_FULL * DWS * KB(131) * (_OVF_PER_REC_MAX + _OVF_GROUPS * (OVF_CHAIN_VISIT + OVF_VER) + 4 * OVF_INL_HIT + OVF_LS1 + RESOLVE + 2 * REQ_SERVE)
          + _ps(SG) * JPATH * D_WLT)
_N_BATCHES = N_CLUST * Q1GD
_T3_SAME = (sum(SAMEX) * SG_FULL * PAIR_SAMEX * PAIRM_MAX
      + _N_BATCHES * math.comb(CLUST_BATCH, 3) * PAIR_SAMEX)
_T4_SAME = (3 * sum(SAMEX) * math.comb(SG_FULL, 2) * (_OVF_GROUPS * PAIR_SAMEX) * PAIRM_MAX * PAIRM_MAX
      + 3 * math.comb(_N_BATCHES, 2) * (math.comb(CLUST_BATCH, 2)**2) * (_OVF_GROUPS * PAIR_SAMEX) * PAIRM_MAX
      + 3 * _N_BATCHES * math.comb(CLUST_BATCH, 3) * SG_FULL * (_OVF_GROUPS * PAIR_SAMEX) * PAIRM_MAX
      + 3 * _N_BATCHES * math.comb(CLUST_BATCH, 4) * PAIR_SAMEX)
OVF_CHAIN_VISITS = _WTRIPLES * KB_C131 * PAIRM_L2 + _T3_SAME + 3 * _SIBS * _WQUADS * (KB_C131**2) * PAIRM_L2 + _T4_SAME
ROWS = [
  COLD_TOTAL,
  NODES * GEN_MUL,
  (2 + 2 * G_GROUPS) * ALLN * MSG,
  E_MINE,
  NODES * (3 * cd(Q1GD, M_G) + 1) * COIN_SCALAR,
  NODES * MX * XSETUP,
  NODES * MX * CH * ENTRY_X + NODES * HEADER,
  NODES * XTBLD_PRIV + T_BUILD_OTHER + E_P1_CARRY + N_T * T_NODE + T_BUILD_BARRIER + NODES * POOLREG_INIT,
  T_BUILD_BT,
  NODES * 64,
  ZERO_INIT,
  HR_INIT,
  _ps(WGL) + NODES * WQ * BATCH_EXTRA + EXTRA8_BAR * WQ,
  E_FIX_WORK,
  _ps(SG) * PJ_MEAN,
  _ps(WGR),
  _ps(WGG_FIX) + _WMAIN * (_OVF_PER_REC_MAX * PAIRM_L2) + OVF_CHAIN_VISITS * OVF_CHAIN_VISIT,
  SXV,
  OVF_CHAIN_VISITS * OVF_VER + 4 * ELIST * OVF_INL_HIT,
  ELIST * max(OVF_INL_HIT, OVF_LS1),
  DEFV + DEFK2 + DEFL + DEFJ + DEFWLT,
  E_CAND_WORK,
  E_REQ_WORK,
  Fr(sum(PHIN), 1 << 256) * EXCH_ROW,
  (NBAR_ALLOW + 5) * BARRIER,
  ALLN * PHASE_CTRL_G,
  OUTPUT,
]
E_RUN = sum(ROWS)
E_TOTAL = GATE_INSNS + P_GATE * E_RUN
W_E = E_TOTAL / C
CLAIM = least_grid_up(W_E, 10**15)
assert P2(CLAIM)[0] >= W_E and P2(CLAIM - Fr(1, 10**15))[1] < W_E
# 8. Exact memory census
TiB, PiB, EiB = 1 << 40, 1 << 50, 1 << 60
G_BATCH_META_BYTES = (2 * MX + 2 * cd(Q1GD, M_G) + Q1GD + 1) * 32 + (1 << 30)
HCC_BYTES = (1 << 20) + 8 * 2048 + 4096 + CAND_CAP * 24592
REQ_BASE = 13 * EiB + 64 * PiB
G_MEM_REGIONS = [
  ("YR", 32 * TiB, 33 * TiB),
  ("G34_CTRL_MMIO", 34 * TiB, 38 * TiB),
  ("YQ_YVIEW", 40 * TiB - 64, 40 * TiB + (1 << 37) + (1 << 31)),
  ("EB", 42 * TiB, 42 * TiB + (1 << 37)),
  ("CN", 84 * TiB, 84 * TiB + 64 * Q1GD),
  ("CNM", 2048 * TiB, 2048 * TiB + 96 * NBATCH_MINE),
  ("FWD_W0_PRIV", 544 * PiB, 544 * PiB + (1 << 55)),
  ("F_W0_PRIV", 1 * EiB, 1 * EiB + (1 << 56)),
  ("G_BATCH_META", 13 * EiB, 13 * EiB + G_BATCH_META_BYTES),
  ("REQ_CURSOR_MONITOR", REQ_BASE - 2048, REQ_BASE),
  ("REQ_64B", REQ_BASE, REQ_BASE + REQ_CAP * 64 + 64),
]
H_MEM_REGIONS = [
  ("H_CTRL_CODE", 0x10000, 0x10000 + (1 << 24)), ("H_GENERIC", (1 << 55) - (32 << 20), (1 << 55) - (30 << 20)),
  ("H_SP_HDR", (1 << 55) - (1 << 20), 1 << 55), ("HH_INLINE", 0x7000_0000_0000_0000, 0x7000_0000_0000_0000 + (1 << HB) * 32),
  ("H_OVF_CUR", 0x7200_0000_0000_0000, 0x7200_0000_0000_0000 + 4096), ("R2_OVERFLOW", 0x7ff8_0000_0000_0000, 0x7ff8_0000_0000_0000 + CAP_H * 32),
  ("H_HCC_CAND", 0x4000_0000_0000_0000, 0x4000_0000_0000_0000 + HCC_BYTES), ("HH_OVF", 0x4200_0000_0000_0000, 0x4200_0000_0000_0000 + (1 << HB_OVF) * 8),
  ("NX_OVF", 0xffa0_0000_0000_0000, 0xffa0_0000_0000_0000 + CAP_H * 16),
]
def _check_map(regs):
  rs = sorted(regs, key=lambda x: x[1])
  for i, (nm, lo, hi) in en(rs):
    if not (0 <= lo < hi <= (1 << 64)): return False, 0
    if i > 0 and rs[i - 1][2] > lo: return False, 0
  return True, sum(hi - lo for _, lo, hi in rs) + PROGRAM_BYTES + (2 << 20)
P1_W0_FAMS, P1_W1_FAMS, T_64P_FAMS, P1_W2_FAMS = frozenset(2*j for j in rn(MX)), frozenset(2*j+1 for j in rn(MX)), frozenset(rn(96, 118)), frozenset(rn(120, 168))
def _t_reg(lbl, lo, sz):
  return [("T_CTRL_CODE", 0x10000, 0x10000 + (1 << 24)), ("T_GENERIC", 192 * TiB + (20 << 20), 192 * TiB + (22 << 20)), (lbl, lo, lo + sz)]
def T_BANK_REGIONS(fam):
  if fam in P1_W0_FAMS or fam in P1_W1_FAMS: return _t_reg("T_BANK_256G", P1_W01_AP_LO + (fam << 38), P1_W0_BANK_BYTES)
  if fam in P1_W2_FAMS: return _t_reg("T_BANK_64B", P1_W2_AP_LO[fam - 120], P1_W2_BANK_BYTES)
  if fam in T_64P_FAMS: return _t_reg("T_BANK_64P", FAM_BASE_64P[fam] << 56, SUB_AP_64P)
  if fam in (118, 119): return _t_reg("T_BANK_256G", (0xfc00_0000_0000_0000 if fam == 118 else 0xffff_ffc0_0000_0000), SUB_AP_BYTES)
  if fam == 168: return _t_reg("T_BANK_BT2_64B", 0xfd00_0000_0000_0000, BT2_BANK_BYTES)
  raise ValueError(fam)
T_MEM_REGIONS, T_64P_MEM_REGIONS = T_BANK_REGIONS(118), T_BANK_REGIONS(96)
T_W0_MEM_REGIONS, T_W1_MEM_REGIONS = T_BANK_REGIONS(0), T_BANK_REGIONS(1)
T_W2_MEM_REGIONS = T_BANK_REGIONS(120)
T_SQ0_MEM_REGIONS = _t_reg("T_BANK_SQ0_32P", SQ_AP_T0_LO, SQ_AP_T0_BYTES)
T_SQ1_MEM_REGIONS = _t_reg("T_BANK_SQ1_32P", SQ_AP_T1_LO, SQ_AP_T1_BYTES)
T_SQ2_MEM_REGIONS = _t_reg("T_BANK_SQ2_64P", SQ_AP_T2_LO, SQ_AP_T2_BYTES)
B_HI = 1 << 63
B_MEM_REGIONS = [
  ("B_DATA", 0, B_HI), ("B_META", B_HI, B_HI + (1 << 31)), ("B_INBOX", B_HI + (1 << 32), B_HI + (1 << 32) + (1 << 24)),
  ("B_CTRL", B_HI + (1 << 33), B_HI + (1 << 33) + (1 << 24)), ("B_CODE_GENERIC", B_HI + (1 << 34), B_HI + (1 << 34) + (1 << 24)),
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
  ("G", "chain_blocks", G34 + 0x2000000, G34 + 0x2000000 + 2304 * 256), ("G", "YSP", G34 + 0x4000000, G34 + 0x4000000 + 8192),
  ("G", "Y_leaf_state", G34 + 0x7100000, G34 + 0x7100000 + 256), ("G", "archive_source", G34 + 0x7200000, G34 + 0x7200000 + 8192),
  ("G", "member_offer", G34 + 0x7300000, G34 + 0x7300000 + 8192), ("G", "owner_receiver", G34 + 0x7500000, G34 + 0x7500000 + 8192),
  ("G", "owner_inbox", G34 + 0x7510000, G34 + 0x7510000 + 2048), ("G", "owner_metadata", G34 + 0x7520000, G34 + 0x7520000 + 256),
  ("G", "command_source", G34 + 0x7600000, G34 + 0x7600000 + 8192), ("G", "command_inbox", G34 + 0x7610000, G34 + 0x7610000 + 128),
  ("G", "command_descriptor", G34 + 0x7620000, G34 + 0x7620000 + 128), ("G", "driver_state", G34 + 0x7640000, G34 + 0x7640000 + 256),
  ("G", "mining_callback", G34 + 0x7900000, G34 + 0x7900000 + 65536), ("G", "collector", G34 + 0x7a00000, G34 + 0x7a00000 + 263680),
  ("G", "builder_stack", G34 + 0x7c00000, G34 + 0x7c10000), ("G", "builder_scratch", G34 + 0x7c10000, G34 + 0x7c20000),
  ("H", "source_header", (1 << 55) - 4096, 1 << 55),
  ("H", "resolve_scratch", GENERIC_BASES["H"] + 4 * 65536 + 24576, GENERIC_BASES["H"] + 4 * 65536 + 32768),
  ("H", "resolve_stack", GENERIC_BASES["H"] + 5 * 65536 - 8192, GENERIC_BASES["H"] + 5 * 65536),
  ("B", "payload_inbox", B_HI + (1 << 32), B_HI + (1 << 32) + 2048),
  ("B", "command_inbox", B_HI + (1 << 32) + 65536, B_HI + (1 << 32) + 65536 + 128),
  ("B", "archive_control", B_HI + (1 << 33), B_HI + (1 << 33) + 8192),
  ("T", "builder_stack", 0x800000, 0x810000), ("T", "builder_scratch", 0x810000, 0x820000),
]
def _backed(role, start, end):
  return any(lo <= start < end <= hi for _, lo, hi in ROLE_MAPS[role])
check("c_service_backing", all(_backed(role, start, end) for role, _, start, end in SERVICE_SPANS))
check("c_builder_stack_disjoint", all(
  r1 != r2 or n1 == n2 or e1 <= s2 or e2 <= s1
  for r1, n1, s1, e1 in SERVICE_SPANS if n1 in ("builder_stack", "builder_scratch")
  for r2, n2, s2, e2 in SERVICE_SPANS))
check("c_program_placement", all(role != r_ or name == "program" or end <= a or b <= start
      for role, name, start, end in SERVICE_SPANS
      for r_, a, b in ((r_, PROGRAM_BASES[r_], PROGRAM_BASES[r_] + PROGRAM_BYTES) for r_ in ROLE_MAPS)))
SERVICE_ALIASES = [
  ("G", "POOLREG", 20 * TiB, 20 * TiB + 4096), ("G", "YVIEW", 38 * TiB, 38 * TiB + (1 << 37)),
  ("G", "K6_AP_A", 0x0100_0000_0000_0000, 0x0800_0000_0000_0000),
  ("G", "P1_W01_APERTURE", P1_W01_AP_LO, P1_W01_AP_LO + 96 * P1_W0_BANK_BYTES),
  ("G", "K6_AP_B", 0x0a00_0000_0000_0000, 0x0c00_0000_0000_0000),
  ("G", "H_LATCH", 0x0c00_0000_0000_0000, 0x0c00_0000_0000_0030),
  ("G", "T_LATCH", 0x0c00_0000_0000_0040, 0x0c00_0000_0000_0588),
  ("G", "K6_AP_C", 0x0d00_0000_0000_0000, 0x1000_0000_0000_0000),
  ("G", "H_HH_APERTURE", 0x7000_0000_0000_0000, 0x7001_0000_0000_0000),
  ("G", "H_OVF_CUR_APERTURE", 0x7200_0000_0000_0000, 0x7200_0000_0000_0000 + 4096),
  ("G", "H_OVF_BUF_APERTURE", 0x7ff8_0000_0000_0000, 0x8000_0000_0000_0000),
  ("G", "T_APERTURE", T_AP_LO, T_AP_HI),
  ("G", "SQ_T0_APERTURE", SQ_AP_T0_LO, SQ_AP_T0_LO + SQ_AP_T0_BYTES),
  ("G", "SQ_T1_APERTURE", SQ_AP_T1_LO, SQ_AP_T1_LO + SQ_AP_T1_BYTES),
  ("G", "SQ_T2_APERTURE", SQ_AP_T2_LO, SQ_AP_T2_LO + SQ_AP_T2_BYTES),
] + [("G", f"P1_W2_AP_{j}", lo, lo + P1_W2_BANK_BYTES) for j, lo in en(P1_W2_AP_LO)]
def _check_aliases(als):
  for i, (r1, _, s1, e1) in en(als):
    if not (0 <= s1 < e1 <= (1 << 64)): return False
    if any(not (e1 <= lo or hi <= s1) for _, lo, hi in ROLE_MAPS[r1]): return False
    if any(r1 == r2 and not (e1 <= s2 or e2 <= s1) for j, (r2, _, s2, e2) in en(als) if j > i): return False
  return True
check("c_service_decode", _check_aliases(SERVICE_ALIASES))
okB, B_BYTES = _check_map(B_MEM_REGIONS)
okT, T_BYTES = _check_map(T_MEM_REGIONS)
okT64P, T_64P_BYTES = _check_map(T_64P_MEM_REGIONS)
okTW0, T_W0_BYTES = _check_map(T_W0_MEM_REGIONS)
okTW1, T_W1_BYTES = _check_map(T_W1_MEM_REGIONS)
okTW2, T_W2_BYTES = _check_map(T_W2_MEM_REGIONS)
okTSQ0, T_SQ0_BYTES = _check_map(T_SQ0_MEM_REGIONS)
okTSQ1, T_SQ1_BYTES = _check_map(T_SQ1_MEM_REGIONS)
okTSQ2, T_SQ2_BYTES = _check_map(T_SQ2_MEM_REGIONS)
okG, G_BYTES = _check_map(G_MEM_REGIONS)
okH, H_BYTES = _check_map(H_MEM_REGIONS)
_ALL_T_FAMS = tuple(sorted(i for t in T_FAMIDS.values() for i in t))
def _exp_t_bytes(f):
  return T_W0_BYTES if f in P1_W0_FAMS else (T_W1_BYTES if f in P1_W1_FAMS else (T_W2_BYTES if f in P1_W2_FAMS or f == 168 else (T_64P_BYTES if f in T_64P_FAMS else T_BYTES)))
okT_all = all(_check_map(T_BANK_REGIONS(f))[0] and _check_map(T_BANK_REGIONS(f))[1] == _exp_t_bytes(f) for f in _ALL_T_FAMS)
FABRIC_BYTES = (ALLN + N_BANK + N_T + 1) * (4 * 65536 + (1 << 20))
PEAK_BYTES = ((NODES + 1) * G_BYTES + N_HOME * H_BYTES + N_BANK * B_BYTES
              + 2 * (1 << 64) * T_BYTES + (1 << 64) * T_W2_BYTES + N_T_64P * T_64P_BYTES + N_T_W0 * T_W0_BYTES + N_T_W1 * T_W1_BYTES + N_T_W2 * T_W2_BYTES
              + N_T_SQ0 * T_SQ0_BYTES + N_T_SQ1 * T_SQ1_BYTES + N_T_SQ2 * T_SQ2_BYTES + FABRIC_BYTES)
check("c40_maps", okG and okH and okB and okT and okT64P and okTW0 and okTW1 and okTW2 and okTSQ0 and okTSQ1 and okTSQ2 and okT_all and PEAK_BYTES < (1 << 142))
LIVE_BEST = Fr(122819443364730025, 1000000000000000)
TARGET = LIVE_BEST - Fr(1, 1000)
check("c48_target", CLAIM < TARGET and len(ROWS) == 27 and sum(ROWS) == E_RUN and all(v >= 0 for v in ROWS))
BUILD_SECONDS = round(time.time() - t0, 3)
def summary():
  return dc(
    all_checks_pass=not FAILED, failed=FAILED,
    exact_claim_rational=rat(CLAIM), exact_claim_decimal=dec_up(CLAIM, 15),
    live_best_decimal=dec_up(LIVE_BEST, 15), gain_vs_live_bits_lower=dec_dn(LIVE_BEST - CLAIM, 15),
    target_margin_bits_lower=dec_dn(TARGET - CLAIM, 15),
    run_log2_upper_6dp=dec_up(least_grid_up(E_RUN, 10**6), 6), run_units_log2_upper_6dp=dec_up(least_grid_up(E_RUN / C, 10**6), 6),
    total_log2_upper_6dp=dec_up(least_grid_up(E_TOTAL, 10**6), 6), preprocessing_units_log2_upper_4dp=dec_up(least_grid_up(E_PRE / C, 10**4), 4),
    mine_log2_upper_6dp=dec_up(least_grid_up(E_MINE, 10**6), 6), per_leaf_upper_4dp=dec_up(E_RUN / SG_FULL, 4),
    success_lower_12dp=dec_dn(LO_RUN, 12), gate_upper_15dp=dec_up(P_GATE, 15),
    exact_gate_numerator=str(K_GATE), gate_denominator=str(1 << GB),
    peak_memory_bytes=str(PEAK_BYTES), peak_memory_log2_upper_6dp=dec_up(least_grid_up(PEAK_BYTES, 10**6), 6),
    request_arena=dc(start=REQ_BASE, cursor=REQ_BASE-8, monitor_granule=[REQ_BASE-2048, REQ_BASE], end=REQ_BASE+64*REQ_CAP, capacity=REQ_CAP),
    memory_maps={role: [dc(region=name, begin=str(lo), end=str(hi), bytes=str(hi - lo)) for name, lo, hi in regs] for role, regs in ROLE_MAPS.items()},
    per_role_extra_reserved_bytes=str(PROGRAM_BYTES + (2 << 20)),
    service_bindings=[dc(role=role, purpose=name, begin=str(lo), end=str(hi)) for role, name, lo, hi in SERVICE_SPANS],
    service_aliases=[dc(role=role, purpose=name, begin=str(lo), end=str(hi)) for role, name, lo, hi in SERVICE_ALIASES],
    role_bytes=dc(G=str(G_BYTES), H=str(H_BYTES), B=str(B_BYTES), T=str(T_BYTES), T_w0=str(T_W0_BYTES), T_w1=str(T_W1_BYTES), T_w2=str(T_W2_BYTES), T_sq0=str(T_SQ0_BYTES), T_sq1=str(T_SQ1_BYTES), T_sq2=str(T_SQ2_BYTES)),
    tables=dc(banks_per_pool=str(sum(v for k, v in T_BANKS_POOL.items() if k not in ("BT0_G", "BT1_G", "BT2_G", "SQ_0", "SQ_1", "SQ_2"))), banks_total=str(N_T),
          bank_bytes_total_log2_upper_4dp=dec_up(least_grid_up(Fr(sum(T_BYTES_DATA.values())), 10**4), 4),
          banks_per_pool_by_family={k: str(v) for k, v in T_BANKS_POOL.items()}, rows_per_pool_by_family={k: str(v) for k, v in T_ROWS_POOL.items()},
          build_rows_by_family={k: str(v) for k, v in T_BUILD_ROWS.items()}, build_banks_by_family={k: str(v) for k, v in T_BUILD_BANKS.items()},
          build_total_log2_upper_4dp=dec_up(least_grid_up(Fr(T_BUILD_OTHER + T_BUILD_BT), 10**4), 4),
          private_per_generator=str(XTBLD_PRIV), private_total_log2_upper_4dp=dec_up(least_grid_up(Fr(NODES * XTBLD_PRIV), 10**4), 4),
          t_node=str(T_NODE), t_total_log2_upper_4dp=dec_up(least_grid_up(Fr(N_T * T_NODE), 10**4), 4),
          loads_full_log2_upper_4dp=dec_up(least_grid_up(T_LOADS_INC * SG_FULL / LEAVES, 10**4), 4),
          loads_avg_per_endpoint_full_log2_upper_4dp=dec_up(least_grid_up(T_LOADS_INC * SG_FULL / LEAVES / N_T, 10**4), 4),
          yr_blk=YR_BLK, yr_words_delta=YR_WORDS_NEW - YR_WORDS_OLD),
    archive=dc(groups=G_GROUPS, maximum_group=max(Q1G), minimum_group=min(Q1G), banks_per_owner=1024, bank_slots=BANK_SLOTS, capacity=ARCHIVE_CAP, maximum_active_banks=cd(max(Q1G), BANK_SLOTS), B_population=N_BANK),
    program=dc(reserved=PROGRAM_BYTES, assembled=PROGRAM_SOURCE_BYTES, analytic=PROGRAM_ANALYTIC_BYTES, constructive_total=PROGRAM_SOURCE_BYTES + PROGRAM_ANALYTIC_BYTES),
    pair_inverse=dc(chain_budget=rat(D_PAIR_INVERSE_CHAIN), nominal_chunk_budget=rat(D_PAIR_INVERSE), global_budget=rat(PAIR_INVERSE_ALL), exception_work=str(PAIR_INVERSE_EXC_WORK), batch_budget=rat(D_BATCH), chain_covered_by_nominal_chunks=CHK * CH >= L_CHAIN),
    mining=dc(chains_per_generator=NBATCH_MINE, last_batch_start=NBATCH_MINE - YB, points_per_chain=PTS_MINE_CHAIN, max_index=PTS_PER_GEN_MINE - 1,
          home_chain_threshold=_MINE_K_CH, home_union_exponent_upper=dec_up(_MINE_HOME_EXPONENT, 6),
          ancillary_exclusion_checks=dc(same_A_lt_2m39=P_SAME_A_ALL < Fr(1, 1 << 39), mining_defect_lt_2m140=D_XMINE_ALL < Fr(1, 1 << 140), mining_zero_lt_2m140=P_MINE_ZERO_ALL < Fr(1, 1 << 140), cs_lt_2m79=TFULL["cs"] < Fr(1, 1 << 79), drop_lt_2m26=D_DROP < Fr(1, 1 << 26)),
          pool_mean_lower_6dp=dec_dn(MU_POOL_LO, 6), caps_log2_upper_4dp=dec_up(least_grid_up(P_MINE_CAPS, 10**4), 4),
          tickets=dc(tail_log2=dec_up(least_grid_up(P_TKT_TAIL, 10**4), 4), cs_log2=dec_up(least_grid_up(CS_TKT, 10**4), 4), fail_all_log2=dec_up(least_grid_up(P_FAIL_ALL_POOLS, 10**4), 4), pf_cand=PF_CAND, psel_static_ceiling=PSEL_STATIC_CEILING)),
    cold=dc(program_bytes=PROGRAM_BYTES, node_init=NODE_INIT, protocol_allowance=str(COLD_PROTOCOL_ALLOWANCE), explicit_bound=str(COLD_EXPLICIT_BOUND), schedule_bound=COLD_SCHEDULE, ksel_build=KSEL_BUILD, bank_control_full=str(sum(bank_control(q) for q in Q1G)), bank_control_expected=str(_ps([bank_control(q) for q in Q1G]))),
    role_max_va_hex={role: hex(max(hi for _, _, hi in regs)) for role, regs in ROLE_MAPS.items()},
    three_window_bounds=dc(ERRH=ERRH, ERRL=ERRL, ERRH_USED=ERRH_USED, ERRL_USED=ERRL_USED, WH=WH, WL=WL, NWIN=NWIN, D_WJ_log2=dec_up(least_grid_up(D_WJ, 10**4), 4), D_LAB_SYM_log2=dec_up(least_grid_up(D_LAB_SYM, 10**4), 4), D_LABEL_COMBINED_log2=dec_up(least_grid_up(3 * D_WJ + D_LAB_SYM, 10**4), 4), D_WLT_log2=dec_up(least_grid_up(D_WLT, 10**4), 4), KB_C131_ratio=round(float(KB_C131 / KB_BUCKET), 6), PAIRM_L2_2p131=round(float(PAIRM_L2 * (1 << 131)), 6)),
    cap_tails_log2=dc(d_f=dec_up(least_grid_up(TFULL["d_f"], 10**4), 4), d_p2=dec_up(least_grid_up(TFULL["d_p2"], 10**4), 4), d_cl=dec_up(least_grid_up(TFULL["d_cl"], 10**4), 4), d_rq=dec_up(least_grid_up(TFULL["d_rq"], 10**4), 4), d_rl="0 (no relay tier)", glob=dec_up(least_grid_up(TFULL["glob"], 10**4), 4)),
    rows=[dc(row=i + 1, log2_upper_4dp=dec_up(least_grid_up(Fr(v), 10**4), 4) if v > 0 else "-inf", share_pct=round(100.0 * float(Fr(v) / E_RUN), 4)) for i, v in en(ROWS)],
    cert_seconds=BUILD_SECONDS,
  )
if __name__ == "__main__":
  import json
  print(json.dumps(summary(), indent=2))
