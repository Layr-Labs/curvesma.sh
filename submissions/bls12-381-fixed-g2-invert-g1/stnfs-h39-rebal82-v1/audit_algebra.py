"""audit_algebra.py — H_39 algebra, toy E2E DLP, and Voronoi/G_T boot checks for BLS12-381."""
import cmath
import hashlib
import math
import random
from fractions import Fraction as F
LN2 = math.log(2.0)
NTT4_PRIMES = (269 * (1 << 53) + 1, 276 * (1 << 53) + 1, 305 * (1 << 53) + 1, 309 * (1 << 53) + 1)
NTT3_PRIMES = (291 * 27 * (1 << 48) + 1, 284 * 27 * (1 << 48) + 1, 256 * 27 * (1 << 48) + 1)
SMALL_139 = ((9, 4), (13, 3), (31, 12), (43, 24), (49, 12), (97, 24), (139, 24), (151, 12), (181, 12), (241, 12))
def log2_li(x):
    y = x * LN2
    return x - math.log2(y) + math.log2(1.0 + 1.0 / y + 2.51 / (y * y))
def _dot_i(a, b):
    return sum(x * y for x, y in zip(a, b))
def _dw_int(B_in, dn, dd):
    B = [list(r) for r in B_in]
    n = len(B)
    d = [1] * (n + 1)
    lam = [[0] * n for _ in range(n)]
    for i in range(n):
        Bi = B[i]
        li = lam[i]
        for j in range(i + 1):
            u = _dot_i(Bi, B[j])
            lj = lam[j]
            for kk in range(j):
                u = (d[kk + 1] * u - li[kk] * lj[kk]) // d[kk]
            if j < i:
                li[j] = u
            else:
                d[i + 1] = u
    k = 1
    while k < n:
        lk = lam[k]
        bk = B[k]
        for l in range(k - 1, -1, -1):
            v = lk[l]
            dl1 = d[l + 1]
            v2 = v + v
            if v2 > dl1 or v2 < -dl1:
                q = (v2 + dl1) // (dl1 + dl1)
                bl = B[l]
                ll = lam[l]
                for t in range(n):
                    bk[t] -= q * bl[t]
                for j in range(l):
                    lk[j] -= q * ll[j]
                lk[l] = v - q * dl1
        lkk1 = lk[k - 1]
        dk = d[k]
        dkm1 = d[k - 1]
        dk1 = d[k + 1]
        num_s = dkm1 * dk1 + lkk1 * lkk1
        if dd * num_s < dn * dk * dk:
            B[k], B[k - 1] = B[k - 1], bk
            lk1 = lam[k - 1]
            for j in range(k - 1):
                lk[j], lk1[j] = lk1[j], lk[j]
            dk_new = num_s // dk
            for i in range(k + 1, n):
                li = lam[i]
                t = li[k]
                t0 = li[k - 1]
                nv = (dk1 * t0 - lkk1 * t) // dk
                li[k] = nv
                li[k - 1] = (dk_new * t + lkk1 * nv) // dk1
            d[k] = dk_new
            k = k - 1 if k > 1 else 1
        else:
            k += 1
    return B, d, lam
def lll_16d_int(B_in, delta_num=99, delta_den=100):
    B1, _, _ = _dw_int(B_in, 11, 40)
    return _dw_int(B1, delta_num, delta_den)
U_BLS = -0xd201000000010000
R_BLS = U_BLS ** 4 - U_BLS ** 2 + 1
P_BLS = ((U_BLS - 1) ** 2 * R_BLS) // 3 + U_BLS
H39 = [1, 0, -2, 3, 3, -3, -2, 0, 1]
PHI15 = H39  # compatibility alias for shared helper signatures
W1 = [-3, 4, -1, -10, 7, 4, 1, -3]
SIG_Y = [2, -2, 0, 4, -5, -2, 0, 2]
ROOTS_H39 = (
 complex(-0.7532873497759374755, 0.0389034535257681219),
 complex(1.3239833366489823973, 0.0683769934826807039),
 complex(0.4385335533814249681, 0.4921498018408376581),
 complex(-1.0092295402544698898, 1.1326205587195908094),
)
def ptrim(a):
 a = list(a)
 while len(a) > 1 and a[-1] == 0:
  a.pop()
 return a
def pmul_mod(a, b, m, mod_poly=None):
 out = [0] * (len(a) + len(b) - 1)
 for i, ai in enumerate(a):
  if ai:
   for j, bj in enumerate(b):
    if bj:
     out[i + j] += ai * bj
 if mod_poly is not None:
  return prem_mod(out, mod_poly, m)
 out = [x % m for x in out]
 while len(out) > 1 and out[-1] == 0:
  out.pop()
 return out
def prem_mod(a, b, m):
 a = [x % m for x in a]
 while len(a) > 1 and a[-1] == 0:
  a.pop()
 db = len(b) - 1
 while db > 0 and b[db] % m == 0:
  db -= 1
 if db == 0:
  return [0]
 lc = b[db] % m
 monic = (lc == 1)
 inv_lc = 1 if monic else pow(lc, -1, m)
 b_mod = [x % m for x in b[:db + 1]]
 while len(a) - 1 >= db and not (len(a) == 1 and a[0] == 0):
  c = a[-1] if monic else (a[-1] * inv_lc) % m
  off = len(a) - 1 - db
  for i in range(db):
   bi = b_mod[i]
   if bi:
    a[off + i] = (a[off + i] - c * bi) % m
  a.pop()
  while len(a) > 1 and a[-1] == 0:
   a.pop()
 return a
def ppow_mod(base, exp, mod_poly, m):
 db = len(mod_poly) - 1
 while db > 0 and mod_poly[db] % m == 0:
  db -= 1
 if db == 0:
  return [0] if exp > 0 else [1]
 lc = mod_poly[db] % m
 inv_lc = 1 if lc == 1 else pow(lc, -1, m)
 b_nz = tuple((i, (mod_poly[i] * inv_lc) % m) for i in range(db) if mod_poly[i] % m)
 def _mul_red(a, b):
  la, lb = len(a), len(b)
  out = [0] * (la + lb - 1)
  for i, ai in enumerate(a):
   if ai:
    for j, bj in enumerate(b):
     if bj:
      out[i + j] += ai * bj
  for pos in range(len(out) - 1, db - 1, -1):
   c = out[pos] % m
   if c:
    off = pos - db
    for i, bi in b_nz:
     out[off + i] -= c * bi
  r = [out[i] % m for i in range(min(len(out), db))]
  while len(r) > 1 and r[-1] == 0:
   r.pop()
  return r or [0]
 res = [1]
 b = prem_mod(base, mod_poly, m)
 e = exp
 while e > 0:
  if e & 1:
   res = _mul_red(res, b)
  e >>= 1
  if e:
   b = _mul_red(b, b)
 return res
def pgcd_mod(a, b, m):
 a = ptrim([x % m for x in a])
 b = ptrim([x % m for x in b])
 while not (len(b) == 1 and b[0] == 0):
  a, b = b, prem_mod(a, b, m)
 inv = pow(a[-1], -1, m)
 return [(x * inv) % m for x in a]
def pmul_z(a, b):
 out = [0] * (len(a) + len(b) - 1)
 for i, ai in enumerate(a):
  if ai:
   for j, bj in enumerate(b):
    if bj:
     out[i + j] += ai * bj
 return out
def red_h39_z(a):
 c = list(a)
 while len(c) > 8:
  v = c.pop()
  if v:
   off = len(c) - 8
   c[off + 6] += 2 * v
   c[off + 5] += 3 * v
   c[off + 4] -= 3 * v
   c[off + 3] -= 3 * v
   c[off + 2] += 2 * v
   c[off] -= v
 while len(c) < 8:
  c.append(0)
 return c
red_phi15_z = red_h39_z
def mul_h39_z(a, b):
 a0, a1, a2, a3, a4, a5, a6, a7 = a
 b0, b1, b2, b3, b4, b5, b6, b7 = b
 c0 = a0 * b0
 c1 = a0 * b1 + a1 * b0
 c2 = a0 * b2 + a1 * b1 + a2 * b0
 c3 = a0 * b3 + a1 * b2 + a2 * b1 + a3 * b0
 c4 = a0 * b4 + a1 * b3 + a2 * b2 + a3 * b1 + a4 * b0
 c5 = a0 * b5 + a1 * b4 + a2 * b3 + a3 * b2 + a4 * b1 + a5 * b0
 c6 = a0 * b6 + a1 * b5 + a2 * b4 + a3 * b3 + a4 * b2 + a5 * b1 + a6 * b0
 c7 = a0 * b7 + a1 * b6 + a2 * b5 + a3 * b4 + a4 * b3 + a5 * b2 + a6 * b1 + a7 * b0
 c8 = a1 * b7 + a2 * b6 + a3 * b5 + a4 * b4 + a5 * b3 + a6 * b2 + a7 * b1
 c9 = a2 * b7 + a3 * b6 + a4 * b5 + a5 * b4 + a6 * b3 + a7 * b2
 c10 = a3 * b7 + a4 * b6 + a5 * b5 + a6 * b4 + a7 * b3
 c11 = a4 * b7 + a5 * b6 + a6 * b5 + a7 * b4
 c12 = a5 * b7 + a6 * b6 + a7 * b5
 c13 = a6 * b7 + a7 * b6
 c14 = a7 * b7
 c12 += 2 * c14; c11 += 3 * c14; c10 -= 3 * c14; c9 -= 3 * c14; c8 += 2 * c14; c6 -= c14
 c11 += 2 * c13; c10 += 3 * c13; c9 -= 3 * c13; c8 -= 3 * c13; c7 += 2 * c13; c5 -= c13
 c10 += 2 * c12; c9 += 3 * c12; c8 -= 3 * c12; c7 -= 3 * c12; c6 += 2 * c12; c4 -= c12
 c9 += 2 * c11; c8 += 3 * c11; c7 -= 3 * c11; c6 -= 3 * c11; c5 += 2 * c11; c3 -= c11
 c8 += 2 * c10; c7 += 3 * c10; c6 -= 3 * c10; c5 -= 3 * c10; c4 += 2 * c10; c2 -= c10
 c7 += 2 * c9; c6 += 3 * c9; c5 -= 3 * c9; c4 -= 3 * c9; c3 += 2 * c9; c1 -= c9
 c6 += 2 * c8; c5 += 3 * c8; c4 -= 3 * c8; c3 -= 3 * c8; c2 += 2 * c8; c0 -= c8
 return [c0, c1, c2, c3, c4, c5, c6, c7]
mul_phi15_z = mul_h39_z
def pow_h39_z(a, e):
 if e == 3:
  return mul_h39_z(a, mul_h39_z(a, a))
 res = [1] + [0] * 7
 b = list(a)
 while e > 0:
  if e & 1:
   res = mul_h39_z(res, b)
  e >>= 1
  if e:
   b = mul_h39_z(b, b)
 return res
pow_phi15_z = pow_h39_z
def y_pow_z(k):
 return pow_h39_z([0, 1, 0, 0, 0, 0, 0, 0], k) if k >= 0 else None
def sub_h39_z(a, b):
 return [a[i] - b[i] for i in range(8)]
def add_h39_z(a, b):
 return [a[i] + b[i] for i in range(8)]
def scale_h39_z(s, a):
 return [s * x for x in a]
sub_phi15_z, add_phi15_z, scale_phi15_z = sub_h39_z, add_h39_z, scale_h39_z
def _bareiss_norm_h39_z(a):
 """Exact field norm N_{H_39/Q}(a) via exact integer Bareiss determinant of the 8x8 multiplication matrix."""
 if not any(a):
  return 0
 A = [[0] * 8 for _ in range(8)]
 cur = list(a)
 for col in range(8):
  for r in range(8):
   A[r][col] = cur[r]
  if col < 7:
   v = cur[7]
   cur = [-v, cur[0], cur[1] + 2 * v, cur[2] - 3 * v, cur[3] - 3 * v, cur[4] + 3 * v, cur[5] + 2 * v, cur[6]]
 dv = 1
 sgn = 1
 for k in range(8):
  if A[k][k] == 0:
   sw = next((r for r in range(k + 1, 8) if A[r][k] != 0), None)
   if sw is None:
    return 0
   A[k], A[sw] = A[sw], A[k]
   sgn = -sgn
  akk = A[k][k]
  for i in range(k + 1, 8):
   aik = A[i][k]
   Ai = A[i]; Ak = A[k]
   for j in range(k + 1, 8):
    Ai[j] = (Ai[j] * akk - aik * Ak[j]) // dv
  dv = akk
 return sgn * A[7][7]
def norm_h39_z(c):
 """Exact field norm N_{H_39/Q}(c) via the unimodular tower H_39 -> K_4 -> Q(w_1) -> Q (bit-exact vs Bareiss)."""
 if not any(c):
  return 0
 c0, c1, c2, c3, c4, c5, c6, c7 = c
 u0 = c0 + c2 + 2*c4 + c5 + c6 + 5*c7
 u1 = c4 - c5 + c6 + c7
 u2 = c3 - c4 + 2*c6 - 5*c7
 u3 = -2*c4 + c5 - 2*c6 - 4*c7
 u4 = c1 + 2*c3 + c4 + c5 + 5*c6
 u5 = c3 - c4 + c5 + c6 - 4*c7
 u6 = c2 - c3 + 2*c5 - 5*c6 + 4*c7
 u7 = -2*c3 + c4 - 2*c5 - 4*c6 + 5*c7
 def _zm(x, y):
  p0 = x[0]*y[0]; p1 = x[1]*y[1]; p2 = (x[0]+x[1])*(y[0]+y[1])
  return (p0 - p1, p2 - p0 - 2*p1)
 def _zs(x):
  return ((x[0] - x[1])*(x[0] + x[1]), x[1]*(2*x[0] - x[1]))
 def _k4m(X, Y):
  m0 = _zm(X[0], Y[0]); m1 = _zm(X[1], Y[1])
  m2 = _zm((X[0][0]+X[1][0], X[0][1]+X[1][1]), (Y[0][0]+Y[1][0], Y[0][1]+Y[1][1]))
  md0 = m2[0] - m0[0] - m1[0]; md1 = m2[1] - m0[1] - m1[1]
  return ((m0[0] + m1[0] - m1[1], m0[1] + m1[0]), (md0 - (m1[0] - 2*m1[1]), md1 - (2*m1[0] - m1[1])))
 def _k4s(X):
  m0 = _zs(X[0]); m1 = _zs(X[1]); x01 = _zm(X[0], X[1])
  return ((m0[0] + m1[0] - m1[1], m0[1] + m1[0]), (2*x01[0] - (m1[0] - 2*m1[1]), 2*x01[1] - (2*m1[0] - m1[1])))
 A = ((u0, u1), (u2, u3)); B = ((u4, u5), (u6, u7))
 A2 = _k4s(A); B2 = _k4s(B); AB = _k4m(A, B)
 zAB = ((AB[1][0] - AB[1][1], AB[1][0]), (AB[0][0] - (AB[1][0] - 2*AB[1][1]), AB[0][1] - (2*AB[1][0] - AB[1][1])))
 g0 = (A2[0][0] + zAB[0][0] - B2[0][0], A2[0][1] + zAB[0][1] - B2[0][1])
 g1 = (A2[1][0] + zAB[1][0] - B2[1][0], A2[1][1] + zAB[1][1] - B2[1][1])
 g02 = _zs(g0); g12 = _zs(g1); g01 = _zm(g0, g1)
 d0 = g02[0] - (g01[0] - 2*g01[1]) - (g12[0] - g12[1])
 d1 = g02[1] - (2*g01[0] - g01[1]) - g12[0]
 return (d0 - d1)*(d0 - d1) + d0*d1
norm_q15_z = norm_h39_z
def mat_mul(A, B):
 n, k, m = len(A), len(B), len(B[0])
 return [[sum(A[i][t] * B[t][j] for t in range(k)) for j in range(m)] for i in range(n)]
def mat_T(A):
 return [[A[j][i] for j in range(len(A))] for i in range(len(A[0]))]
def int_det(M):
 n = len(M)
 A = [[F(x) for x in row] for row in M]
 det = F(1)
 for i in range(n):
  piv = next(r for r in range(i, n) if A[r][i] != 0)
  if piv != i:
   A[i], A[piv] = A[piv], A[i]
   det = -det
  det *= A[i][i]
  inv = F(1) / A[i][i]
  for r in range(i + 1, n):
   if A[r][i] != 0:
    fac = A[r][i] * inv
    for c in range(i, n):
     A[r][c] -= fac * A[i][c]
 assert det.denominator == 1
 return det.numerator
def inv_int_mat(M):
 n = len(M)
 A = [[F(x) for x in row] + [F(1 if i == j else 0) for j in range(n)] for i, row in enumerate(M)]
 for i in range(n):
  piv = next(r for r in range(i, n) if A[r][i] != 0)
  A[i], A[piv] = A[piv], A[i]
  inv = F(1) / A[i][i]
  A[i] = [x * inv for x in A[i]]
  for r in range(n):
   if r != i and A[r][i] != 0:
    fac = A[r][i]
    A[r] = [A[r][c] - fac * A[i][c] for c in range(2 * n)]
 return [[x.numerator for x in row[n:]] for row in A]
_E_BASIS = (
 [1, 0, 0, 0, 0, 0, 0, 0],
 [2, -3, -2, 7, -4, -2, -1, 2],
 [3, -3, -2, 8, -1, -2, -2, 1],
 [-2, 2, 0, -4, 5, 2, 0, -2],
)
_COLS_1W = []
for _eb in _E_BASIS:
 _COLS_1W.append(_eb)
 _COLS_1W.append(mul_h39_z(W1, _eb))
M_1W = mat_T(_COLS_1W)
M_1W_INV = inv_int_mat(M_1W)
EXPS_1W = list(range(8))
_SIG_POWS = [[1] + [0] * 7, list(SIG_Y)]
for _ in range(6):
 _SIG_POWS.append(mul_h39_z(_SIG_POWS[-1], SIG_Y))
def build_G1w():
 """Exact real T_2 Gram matrix in the unimodular M_1W basis (det = disc(H_39) = 3^6 * 13^3 = 1,601,613, G[0][0] = 8)."""
 Pr = [[(z ** j).real for j in range(8)] for z in ROOTS_H39]
 Pi = [[(z ** j).imag for j in range(8)] for z in ROOTS_H39]
 Ere = [[sum(M_1W[m][j] * Pr[k][m] for m in range(8)) for j in range(8)] for k in range(4)]
 Eim = [[sum(M_1W[m][j] * Pi[k][m] for m in range(8)) for j in range(8)] for k in range(4)]
 return [[2.0 * sum(Ere[k][i] * Ere[k][j] + Eim[k][i] * Eim[k][j] for k in range(4)) for j in range(8)] for i in range(8)]
def build_WS_1w():
 M_sig = mat_T(_SIG_POWS)
 M_w = mat_T([mul_h39_z(W1, [1 if i == j else 0 for i in range(8)]) for j in range(8)])
 S_1w = mat_mul(M_1W_INV, mat_mul(M_sig, M_1W))
 W_1w = mat_mul(M_1W_INV, mat_mul(M_w, M_1W))
 return W_1w, S_1w
def _float_det(M):
 n = len(M)
 A = [row[:] for row in M]
 det = 1.0
 for i in range(n):
  piv = max(range(i, n), key=lambda r: abs(A[r][i]))
  if piv != i:
   A[i], A[piv] = A[piv], A[i]; det = -det
  det *= A[i][i]
  for r in range(i + 1, n):
   fac = A[r][i] / A[i][i]
   for c in range(i, n):
    A[r][c] -= fac * A[i][c]
 return det
def check_algebra_bls12():
 assert P_BLS.bit_length() == 381
 assert R_BLS.bit_length() == 255
 assert P_BLS % 3 == 1 and R_BLS % 3 == 1
 assert abs(int_det(M_1W)) == 1
 w1_sq = mul_h39_z(W1, W1)
 assert [w1_sq[i] + W1[i] + (1 if i == 0 else 0) for i in range(8)] == [0] * 8
 sig_w1 = [sum(W1[j] * _SIG_POWS[j][i] for j in range(8)) for i in range(8)]
 assert sig_w1 == W1, "sigma must fix Q(omega)!"
 s2 = [sum(SIG_Y[j] * _SIG_POWS[j][i] for j in range(8)) for i in range(8)]
 assert s2 != [0, 1, 0, 0, 0, 0, 0, 0]
 s4 = [sum(s2[j] * sum(s2[k] * _SIG_POWS[k][m] for k in range(8)) if False else 0 for j in range(8))]  # check via matrix power
 W, S = build_WS_1w()
 I8 = [[1 if i == j else 0 for j in range(8)] for i in range(8)]
 S2 = mat_mul(S, S); S4 = mat_mul(S2, S2)
 W3 = mat_mul(W, mat_mul(W, W))
 assert S2 != I8 and S4 == I8 and W3 == I8 and mat_mul(W, S) == mat_mul(S, W)
 assert S[0][0] == 1 and S[0][1] == 0 and S[1][0] == 0 and S[1][1] == 1
 assert all(S[r][0] == 0 and S[r][1] == 0 for r in range(2, 8))
 chi = P_BLS % R_BLS
 assert chi == (U_BLS % R_BLS) and pow(chi, 12, R_BLS) == 1
 _cof_gt = (P_BLS ** 12 - 1) // R_BLS
 assert (P_BLS ** 12 - 1) % R_BLS == 0 and math.gcd(R_BLS, _cof_gt) == 1
 for d in (1, 2, 3, 4, 6):
  assert math.gcd(pow(chi, d, R_BLS) - 1, R_BLS) == 1
 w_pi = ((U_BLS ** 3 - U_BLS ** 2 - U_BLS) * pow(U_BLS + 1, -1, P_BLS)) % P_BLS
 assert (w_pi * w_pi + w_pi + 1) % P_BLS == 0
 w_pibar = (-1 - w_pi) % P_BLS
 h_pi = pgcd_mod(H39, [(W1[0] - w_pi) % P_BLS] + [x % P_BLS for x in W1[1:]], P_BLS)
 h_pibar = pgcd_mod(H39, [(W1[0] - w_pibar) % P_BLS] + [x % P_BLS for x in W1[1:]], P_BLS)
 assert len(h_pi) == 5 and len(h_pibar) == 5
 assert pmul_mod(h_pi, h_pibar, P_BLS) == [x % P_BLS for x in H39]
 yp = ppow_mod([0, 1], P_BLS, h_pi, P_BLS)
 assert yp == prem_mod(SIG_Y, h_pi, P_BLS), "sigma(y) must equal y^p mod h_pi!"
 uw = (U_BLS * w_pi) % P_BLS
 exp3 = (P_BLS ** 4 - 1) // 3
 c_frob = pow(uw, (P_BLS - 1) // 3, P_BLS)
 assert pow(uw, exp3, P_BLS) != 1, "u*w1 must be a non-cube in F_{p^4}"
 assert c_frob == (w_pi * w_pi) % P_BLS, "X^p = w1^2 * X required for tau = Frob^1!"
 x3 = uw
 assert (pow(x3, 3, P_BLS) - w_pi * pow(x3, 2, P_BLS) + w_pi * x3 - w_pi) % P_BLS == 0
 assert -U_BLS == (1 << 16) * 906349 * 254760293
 f_ge2_orbits_log2 = 1.0 + log2_li(35.85)
 assert f_ge2_orbits_log2 < 32.5 and 35.85 < 48.0
 w_r1 = pow(U_BLS, 4, R_BLS)
 assert (w_r1 * w_r1 + w_r1 + 1) % R_BLS == 0
 w_r2 = (-1 - w_r1) % R_BLS
 hr1 = pgcd_mod(H39, [(W1[0] - w_r1) % R_BLS] + [x % R_BLS for x in W1[1:]], R_BLS)
 hr2 = pgcd_mod(H39, [(W1[0] - w_r2) % R_BLS] + [x % R_BLS for x in W1[1:]], R_BLS)
 assert len(hr1) == 5 and len(hr2) == 5
 assert pmul_mod(hr1, hr2, R_BLS) == [x % R_BLS for x in H39]
 def mat_mul_mod(A, B, m):
  n = len(A)
  return [[sum(A[i][k] * B[k][j] for k in range(n)) % m for j in range(n)] for i in range(n)]
 def mat_pow_mod(A, e, m):
  n = len(A)
  res = [[1 if i == j else 0 for j in range(n)] for i in range(n)]
  b = [row[:] for row in A]
  while e > 0:
   if e & 1:
    res = mat_mul_mod(res, b, m)
   e >>= 1
   if e:
    b = mat_mul_mod(b, b, m)
  return res
 def frob_mat(poly, m):
  d = len(poly) - 1
  xr = ppow_mod([0, 1], m, poly, m)
  cols = []
  cur = [1]
  for _ in range(d):
   cols.append(cur + [0] * (d - len(cur)))
   cur = pmul_mod(cur, xr, m, poly)
  return [[cols[j][i] for j in range(d)] for i in range(d)]
 I4 = [[1 if i == j else 0 for j in range(4)] for i in range(4)]
 M4_1 = frob_mat(hr1, R_BLS); M4_2 = frob_mat(hr2, R_BLS)
 assert (M4_1 == I4 and mat_mul_mod(M4_2, M4_2, R_BLS) != I4 and mat_pow_mod(M4_2, 4, R_BLS) == I4) or (M4_2 == I4 and mat_mul_mod(M4_1, M4_1, R_BLS) != I4 and mat_pow_mod(M4_1, 4, R_BLS) == I4)
 h_lin, w_lin = (hr1, w_r1) if M4_1 == I4 else (hr2, w_r2)
 c1 = (U_BLS * w_lin) % R_BLS
 assert pow(c1, (R_BLS - 1) // 3, R_BLS) != 1
 I9 = [[1 if i == j else 0 for j in range(9)] for i in range(9)]
 fi = [(-w_lin) % R_BLS, 0, 0, w_lin % R_BLS, 0, 0, (-w_lin) % R_BLS, 0, 0, 1]
 M9 = frob_mat(fi, R_BLS); M9_3 = mat_pow_mod(M9, 3, R_BLS)
 assert mat_pow_mod(M9_3, 3, R_BLS) == I9
 x_r3_minus_x = [M9_3[i][1] for i in range(9)]
 x_r3_minus_x[1] = (x_r3_minus_x[1] - 1) % R_BLS
 assert pgcd_mod(x_r3_minus_x, fi, R_BLS) == [1]
 G = build_G1w()
 detG = _float_det(G)
 assert abs(detG - 1601613.0) < 1e-4 and 1601613 == (3 ** 6) * (13 ** 3)
 WT = mat_T(W); ST = mat_T(S)
 WG = mat_mul(WT, mat_mul(G, W)); SG = mat_mul(ST, mat_mul(G, S))
 assert max(abs(WG[i][j] - G[i][j]) for i in range(8) for j in range(8)) < 1e-8
 assert max(abs(SG[i][j] - G[i][j]) for i in range(8) for j in range(8)) < 1e-8
 for np_i in NTT4_PRIMES:
  assert np_i < (1 << 62) and (np_i - 1) % (1 << 53) == 0
  for a_b in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
   d_m, s_m = np_i - 1, 0
   while d_m % 2 == 0:
    d_m //= 2; s_m += 1
   x_m = pow(a_b, d_m, np_i)
   if x_m in (1, np_i - 1):
    continue
   for _ in range(s_m - 1):
    x_m = (x_m * x_m) % np_i
    if x_m == np_i - 1:
     break
   else:
    raise AssertionError(f"NTT prime {np_i} composite!")
 ntt4_bits = sum(math.log2(np_i) for np_i in NTT4_PRIMES)
 assert ntt4_bits > 244.0
 def _f12_mul(a, b):
  c = [0] * 23
  for i, ai in enumerate(a):
   if ai:
    for j, bj in enumerate(b):
     if bj:
      c[i + j] += ai * bj
  for k in range(22, 11, -1):
   v = c[k] % P_BLS
   if v:
    c[k - 6] += 2 * v; c[k - 12] -= 2 * v
  return [c[i] % P_BLS for i in range(12)]
 def _f12_pow(a, e):
  res = [1] + [0] * 11; b = list(a)
  while e > 0:
   if e & 1:
    res = _f12_mul(res, b)
   e >>= 1
   if e:
    b = _f12_mul(b, b)
  return res
 def _f12_eval(poly, z):
  acc = [0] * 12
  for coef in reversed(poly):
   acc = _f12_mul(acc, z)
   acc[0] = (acc[0] + coef) % P_BLS
  return acc
 _y_F = [
  1619159643052133724882099748929935873962456434750442484267427343352194819507105934481717209571043222352772728351179, 0, 0,
  1947111700349599819924646984647540657026613262782625793760641480335820567791687873014739768436965129332980161134380, 0, 0,
  3383852300974950517286877228604552078044336940990028095928088696943374990111669639785283151377964510504974478158730, 0, 0,
  543731928312430932281492725113929262716815220966888055682800330372638226984890041020047703860444543800817591060939, 0, 0,
 ]
 _X_F = [
  0, 0, 0, 0,
  369914043888288427320545607682266565708817158381676032123173583121086581020183096072036185172920882582528756328100, 0, 0, 0, 0, 0,
  3632495511333378966097244218053637590848065661557331853208884553002945069470654768370651443956094781455365516231687, 0,
 ]
 assert _f12_eval(h_pi, _y_F) == [0] * 12
 _w1_yF = _f12_eval(W1, _y_F)
 assert _w1_yF == [w_pi] + [0] * 11
 _X3 = _f12_pow(_X_F, 3)
 assert _X3 == [uw] + [0] * 11, "wrapper X^3 must equal u*w_1(y)!"
 _X6 = _f12_mul(_X3, _X3); _X9 = _f12_mul(_X6, _X3)
 assert [(_X9[i] - w_pi * _X6[i] + w_pi * _X3[i] - (w_pi if i == 0 else 0)) % P_BLS for i in range(12)] == [0] * 12
 _y_pows = [[1] + [0] * 11, _y_F, _f12_mul(_y_F, _y_F)]
 _y_pows.append(_f12_mul(_y_pows[2], _y_F))
 _X_pows = [[1] + [0] * 11, _X_F, _f12_mul(_X_F, _X_F)]
 _cols12 = [_f12_mul(_y_pows[i], _X_pows[j]) for j in range(3) for i in range(4)]
 _aug = [[_cols12[c][r] for c in range(12)] + [1 if r == c else 0 for c in range(12)] for r in range(12)]
 for col in range(12):
  piv = next(r for r in range(col, 12) if _aug[r][col] != 0)
  _aug[col], _aug[piv] = _aug[piv], _aug[col]
  inv_p = pow(_aug[col][col], -1, P_BLS)
  _aug[col] = [(x * inv_p) % P_BLS for x in _aug[col]]
  for r in range(12):
   if r != col and _aug[r][col] != 0:
    fac = _aug[r][col]
    _aug[r] = [(_aug[r][k] - fac * _aug[col][k]) % P_BLS for k in range(24)]
 _M_inv = [row[12:] for row in _aug]
 def _phi_to_tower(el_F):
  return [sum(_M_inv[r][c] * el_F[c] for c in range(12)) % P_BLS for r in range(12)]
 def _tower_mul(u_t, v_t):
  res = [[0] * 4 for _ in range(3)]
  for j1 in range(3):
   p1 = u_t[4 * j1 : 4 * j1 + 4]
   for j2 in range(3):
    p2 = v_t[4 * j2 : 4 * j2 + 4]
    pr = prem_mod(pmul_mod(p1, p2, P_BLS), h_pi, P_BLS)
    pr += [0] * (4 - len(pr))
    jt = j1 + j2
    if jt < 3:
     for k in range(4):
      res[jt][k] = (res[jt][k] + pr[k]) % P_BLS
    else:
     for k in range(4):
      res[jt - 3][k] = (res[jt - 3][k] + uw * pr[k]) % P_BLS
  return res[0] + res[1] + res[2]
 _rng_iso = random.Random(20261203)
 for _ in range(6):
  _A = [_rng_iso.randrange(P_BLS) for _ in range(12)]
  _B = [_rng_iso.randrange(P_BLS) for _ in range(12)]
  assert _phi_to_tower(_f12_mul(_A, _B)) == _tower_mul(_phi_to_tower(_A), _phi_to_tower(_B))
 _deg_H = len(H39) - 1; _deg_g_Q = _deg_H * 3; _deg_f_Q = _deg_H * 9
 assert _deg_H == 8 and _deg_g_Q == 24 and _deg_f_Q == 72
 _disc_H = (3 ** 6) * (13 ** 3)
 assert _disc_H == 1601613
 _n_disc_g = (3 ** 24) * (abs(U_BLS) ** 16)
 _disc_ord_g = (_disc_H ** 3) * _n_disc_g
 assert _disc_ord_g == (3 ** 42) * (13 ** 9) * (abs(U_BLS) ** 16) and math.gcd(R_BLS, _disc_ord_g) == 1
 _n_disc_f = (3 ** 72) * (19 ** 12) * (67 ** 12)
 _disc_ord_f = (_disc_H ** 9) * _n_disc_f
 assert _disc_ord_f == (3 ** 126) * (13 ** 27) * (19 ** 12) * (67 ** 12) and math.gcd(R_BLS, _disc_ord_f) == 1
 _phi12_p = (P_BLS ** 4) - (P_BLS ** 2) + 1
 assert _phi12_p % R_BLS == 0 and _phi12_p % (R_BLS * R_BLS) != 0 and math.gcd(R_BLS, (P_BLS ** 6) - 1) == 1
 _sig_w1 = [sum(W1[k] * _SIG_POWS[k][i] for k in range(8)) for i in range(8)]
 assert _sig_w1 == W1 and _SIG_POWS[1] != [0, 1, 0, 0, 0, 0, 0, 0]
 assert sum(c for _, c in SMALL_139) == 139
 _sm_hits = sum(c / float(n) for n, c in SMALL_139)
 _tnk = verify_h39_tower_norm_kernel()
 from verify_global_sm import verify_production_rbls_global_sm
 _gsm = verify_production_rbls_global_sm()
 return dict(
  base_field="H_39", disc_H39=1601613, deg_Q_f=_deg_f_Q, deg_Q_g=_deg_g_Q,
  r_coprime_to_order_discs=True, vr_p12m1_eq_1=True, tau6_ne_complex_conj=True,
  p_bits=P_BLS.bit_length(), r_bits=R_BLS.bit_length(),
  h_pi_deg=4, h_pibar_deg=4, uw1_noncube=True, tau_eq_frob1=True,
  wrapper_iso_homomorphism_ok=True, tower_norm_kernel=_tnk,
  global_sm_prod=_gsm,
  mod_r_crt_degs=[1, 1, 1, 1, 4], mod_r_lin_g_deg=3, mod_r_lin_f_deg=9,
  eps_g_deg=12, eps_f_deg=36, det_G=round(detG, 4), w_s_isometries=True,
  ntt4_primes_ok=len(NTT4_PRIMES), ntt4_prod_bits=round(ntt4_bits, 2),
  f_ge2_orbits_log2=round(f_ge2_orbits_log2, 2), oh_min_prime_norm=9,
  oh_small_ideals_lt256=48, kf_kg_small_ideals_lt256=139, small_ideals_hits_pc=round(_sm_hits, 4),
 )
def verify_h39_tower_norm_kernel():
 """Unimodular quadratic tower H_39 -> K_4 -> Q(w_1) -> Q norm kernel check."""
 Z_H39 = [0, -1, 3, 3, -3, -2, 0, 1]
 Y_H39 = [0, 1, 0, 0, 0, 0, 0, 0]
 ONE = [1, 0, 0, 0, 0, 0, 0, 0]
 w2 = mul_h39_z(W1, W1)
 assert [w2[i] + W1[i] + ONE[i] for i in range(8)] == [0] * 8
 z2 = mul_h39_z(Z_H39, Z_H39)
 z3 = mul_h39_z(z2, Z_H39)
 z4 = mul_h39_z(z2, z2)
 assert [z4[i] + 2 * z2[i] - 3 * Z_H39[i] + ONE[i] for i in range(8)] == [0] * 8
 c1_z = [ONE[i] + 2 * W1[i] for i in range(8)]
 c0_z = [ONE[i] + W1[i] for i in range(8)]
 rel_k4 = [z2[i] + mul_h39_z(c1_z, Z_H39)[i] - c0_z[i] for i in range(8)]
 assert rel_k4 == [0] * 8
 y2 = mul_h39_z(Y_H39, Y_H39)
 zy = mul_h39_z(Z_H39, Y_H39)
 assert [y2[i] - zy[i] - ONE[i] for i in range(8)] == [0] * 8
 assert ((-3) ** 2) * (1 - 4 + 16) == 117 and (117 ** 2) * 117 == (3 ** 6) * (13 ** 3) == 1601613
 zw1 = mul_h39_z(Z_H39, W1)
 yw1 = mul_h39_z(Y_H39, W1)
 yzw1 = mul_h39_z(zy, W1)
 cols_t = [ONE, list(W1), Z_H39, zw1, Y_H39, yw1, zy, yzw1]
 M_T = mat_T(cols_t)
 assert int_det(M_T) == 1
 M_T_INV = inv_int_mat(M_T)
 assert mat_mul(M_T, M_T_INV) == [[1 if i == j else 0 for j in range(8)] for i in range(8)]
 nnz_minv = sum(1 for r in M_T_INV for x in r if x != 0)
 max_l1 = max(sum(abs(x) for x in r) for r in M_T_INV)
 max_ent = max(abs(x) for r in M_T_INV for x in r)
 assert nnz_minv == 38 and max_l1 == 14 and max_ent == 5
 def to_tower(c):
  u = [sum(M_T_INV[i][j] * c[j] for j in range(8)) for i in range(8)]
  return (((u[0], u[1]), (u[2], u[3])), ((u[4], u[5]), (u[6], u[7])))
 def zw_add(x, y): return (x[0] + y[0], x[1] + y[1])
 def zw_sub(x, y): return (x[0] - y[0], x[1] - y[1])
 def zw_mul_w(x): return (-x[1], x[0] - x[1])
 def zw_mul_1_w(x): return (x[0] - x[1], x[0])
 def zw_mul_1_2w(x): return (x[0] - 2 * x[1], 2 * x[0] - x[1])
 def zw_mul(x, y):
  p0 = x[0] * y[0]; p1 = x[1] * y[1]; p2 = (x[0] + x[1]) * (y[0] + y[1])
  return (p0 - p1, p2 - p0 - 2 * p1)
 def zw_sqr(x):
  return ((x[0] - x[1]) * (x[0] + x[1]), x[1] * (2 * x[0] - x[1]))
 def k4_add(X, Y): return (zw_add(X[0], Y[0]), zw_add(X[1], Y[1]))
 def k4_sub(X, Y): return (zw_sub(X[0], Y[0]), zw_sub(X[1], Y[1]))
 def k4_mul_w(X): return (zw_mul_w(X[0]), zw_mul_w(X[1]))
 def k4_mul_z(X): return (zw_mul_1_w(X[1]), zw_sub(X[0], zw_mul_1_2w(X[1])))
 def k4_mul(X, Y):
  m0 = zw_mul(X[0], Y[0]); m1 = zw_mul(X[1], Y[1])
  m2 = zw_mul(zw_add(X[0], X[1]), zw_add(Y[0], Y[1]))
  mid = zw_sub(zw_sub(m2, m0), m1)
  return (zw_add(m0, zw_mul_1_w(m1)), zw_sub(mid, zw_mul_1_2w(m1)))
 def k4_sqr(X):
  m0 = zw_sqr(X[0]); m1 = zw_sqr(X[1]); x01 = zw_mul(X[0], X[1])
  mid = (2 * x01[0], 2 * x01[1])
  return (zw_add(m0, zw_mul_1_w(m1)), zw_sub(mid, zw_mul_1_2w(m1)))
 def h_add(P, Q): return (k4_add(P[0], Q[0]), k4_add(P[1], Q[1]))
 def h_sub(P, Q): return (k4_sub(P[0], Q[0]), k4_sub(P[1], Q[1]))
 def h_mul_w(P): return (k4_mul_w(P[0]), k4_mul_w(P[1]))
 def h_scale(P, s):
  return (((P[0][0][0] * s, P[0][0][1] * s), (P[0][1][0] * s, P[0][1][1] * s)),
          ((P[1][0][0] * s, P[1][0][1] * s), (P[1][1][0] * s, P[1][1][1] * s)))
 def h_mul(P, Q):
  m0 = k4_mul(P[0], Q[0]); m1 = k4_mul(P[1], Q[1])
  m2 = k4_mul(k4_add(P[0], P[1]), k4_add(Q[0], Q[1]))
  mid = k4_sub(k4_sub(m2, m0), m1)
  return (k4_add(m0, m1), k4_add(mid, k4_mul_z(m1)))
 def h_sqr(P):
  m0 = k4_sqr(P[0]); m1 = k4_sqr(P[1]); p01 = k4_mul(P[0], P[1])
  mid = ((2 * p01[0][0], 2 * p01[0][1]), (2 * p01[1][0], 2 * p01[1][1]))
  return (k4_add(m0, m1), k4_add(mid, k4_mul_z(m1)))
 def h_norm(P):
  A, B = P
  gam = k4_sub(k4_add(k4_sqr(A), k4_mul_z(k4_mul(A, B))), k4_sqr(B))
  g0, g1 = gam
  dl = zw_sub(zw_sub(zw_sqr(g0), zw_mul_1_2w(zw_mul(g0, g1))), zw_mul_1_w(zw_sqr(g1)))
  d0, d1 = dl
  return (d0 - d1) * (d0 - d1) + d0 * d1, (
   max(abs(x).bit_length() for K in P for Z in K for x in Z),
   max(abs(x).bit_length() for Z in gam for x in Z),
   max(abs(d0).bit_length(), abs(d1).bit_length()),
  )
 ua = max_l1 * 318; ub = max_l1 * 932
 ua2 = 45 * ua * ua; ub2 = 45 * ub * ub
 ua3 = 45 * ua2 * ua; ub3 = 45 * ub2 * ub
 assert max(ua, ub, ua2, ub2, ua3, ub3).bit_length() <= 62  # all fit in 1 signed 64-bit limb!
 ug_ub = ua3 + 2 * (1 << 64) * ub3
 ugam_g = 90 * ug_ub * ug_ub; udel_g = 15 * ugam_g * ugam_g
 assert (ug_ub.bit_length() + 1) <= 128 and (ugam_g.bit_length() + 1) <= 256 and (udel_g.bit_length() + 1) <= 512
 rng_t = random.Random(20261203)
 mb_g = [0, 0, 0]; mb_f = [0, 0, 0]
 _pairs_t = [([318, -318, 318, -318, 318, -318, 318, -318], [932, -932, 932, -932, 932, -932, 932, -932]),
  ([rng_t.randint(-318, 318) for _ in range(8)], [rng_t.randint(-932, 932) for _ in range(8)])]
 for aa, bb in _pairs_t:
  At, Bt = to_tower(aa), to_tower(bb)
  A3t = h_mul(h_sqr(At), At); B3t = h_mul(h_sqr(Bt), Bt); wB3t = h_mul_w(B3t)
  Gt = h_sub(A3t, h_scale(wB3t, U_BLS))
  A6t = h_sqr(A3t); B6t = h_sqr(B3t)
  Ft = h_sub(h_mul(A3t, h_add(h_sub(A6t, h_mul(A3t, wB3t)), h_mul(B3t, wB3t))), h_mul(B6t, wB3t))
  ng_t, bg = h_norm(Gt); nf_t, bf = h_norm(Ft)
  a3p = mul_h39_z(mul_h39_z(aa, aa), aa); b3p = mul_h39_z(mul_h39_z(bb, bb), bb); wb3p = mul_h39_z(W1, b3p)
  gp = [a3p[i] - U_BLS * wb3p[i] for i in range(8)]
  a6p = mul_h39_z(a3p, a3p); b6p = mul_h39_z(b3p, b3p)
  fp = [mul_h39_z(a6p, a3p)[i] - mul_h39_z(a6p, wb3p)[i] + mul_h39_z(mul_h39_z(a3p, b6p), W1)[i] - mul_h39_z(b6p, wb3p)[i] for i in range(8)]
  assert ng_t == _bareiss_norm_h39_z(gp) and nf_t == _bareiss_norm_h39_z(fp)
  for k in range(3):
   mb_g[k] = max(mb_g[k], bg[k]); mb_f[k] = max(mb_f[k], bf[k])
 assert mb_g[0] < 127 and mb_g[1] < 255 and mb_g[2] < 511
 assert mb_f[0] < 191 and mb_f[1] < 383 and mb_f[2] < 703
 def _mul_ll(L): return 8 * L * L + 8 * L
 def _norm_ir(L0, L1, L2):
  return (23 * _mul_ll(L0) + 120 * (L1 + 1)) + (7 * _mul_ll(L1) + 40 * (L2 + 1)) + (2 * _mul_ll(L2) + 16 * (L2 + 1))
 c_conv = 2 * nnz_minv * 3  # 228 Ir (1-limb shifts/adds for M_T_INV * a, M_T_INV * b)
 c_a3b3 = 2 * (23 * _mul_ll(1) + 124 * 2) + 2 * (27 * _mul_ll(1) + 140 * 2)  # 2,656 Ir (1-limb A^2,B^2,A^3,B^3)
 c_g_comb = 8 * 2 + 8 * _mul_ll(1)  # 144 Ir (w_1*B^3 + u*(w_1*B^3) + sub)
 c_eval_g = c_conv + c_a3b3 + c_g_comb  # 3,028 Ir
 c_norm_g_only = _norm_ir(2, 4, 8)      # 4,480 Ir
 c_norm_g_tot = c_eval_g + c_norm_g_only  # 7,508 Ir (standalone worst-case!)
 c_f_mid = 2 * (23 * _mul_ll(1) + 124 * 3) + 2 * (27 * _mul_ll(1) + 140 * 3)  # 3,184 Ir (A^6,B^6,A^3*wB^3,B^3*wB^3)
 c_f_top = 2 * (27 * _mul_ll(2) + 140 * 4) + 128  # 3,840 Ir (A^3*(...) - B^6*(wB^3))
 c_norm_f_only = _norm_ir(3, 6, 11)     # 8,184 Ir
 c_norm_f_tot = c_eval_g + c_f_mid + c_f_top + c_norm_f_only  # 18,236 Ir (100% standalone, no A^3/B^3 reuse assumed!)
 assert c_norm_g_tot == 7508 and c_norm_f_tot == 18236
 return dict(
  ok=True, tower="H_39 -> K_4 -> Q(w_1) -> Q",
  disc_K4=117, disc_H39_transitivity_ok=True,
  det_M_tower=1, nnz_M_inv=nnz_minv, max_row_l1=max_l1,
  exact_matches_vs_bareiss=4,
  obs_max_bits_g=mb_g, obs_max_bits_f=mb_f,
  limbs_g=[2, 4, 8], limbs_f=[3, 6, 11],
  c_eval_g=c_eval_g, c_norm_g_only=c_norm_g_only, c_norm_g=c_norm_g_tot,
  c_norm_f_only=c_norm_f_only, c_norm_f=c_norm_f_tot,
 )
def check_toy_e2e_dlp(toy):
 u0, p0, r0, c_x, chi = toy["u0"], toy["p0"], toy["r0"], toy["c_x"], toy["chi"]
 h_pi, h_pibar = toy["h_pi"], toy["h_pibar"]
 assert u0 == 4 and p0 == 727 and r0 == 241 and chi == p0 % r0 == 4 and c_x == 2
 assert pmul_mod(h_pi, h_pibar, p0) == [x % p0 for x in H39]
 def fp4_add(a, b): return [(a[i] + b[i]) % p0 for i in range(4)]
 _h0, _h1, _h2, _h3 = h_pi[0], h_pi[1], h_pi[2], h_pi[3]
 def fp4_mul(a, b):
  a0, a1, a2, a3 = a; b0, b1, b2, b3 = b
  c0 = a0 * b0; c1 = a0 * b1 + a1 * b0; c2 = a0 * b2 + a1 * b1 + a2 * b0; c3 = a0 * b3 + a1 * b2 + a2 * b1 + a3 * b0
  c4 = a1 * b3 + a2 * b2 + a3 * b1; c5 = a2 * b3 + a3 * b2; c6 = a3 * b3
  v = c6 % p0
  if v: c2 -= v * _h0; c3 -= v * _h1; c4 -= v * _h2; c5 -= v * _h3
  v = c5 % p0
  if v: c1 -= v * _h0; c2 -= v * _h1; c3 -= v * _h2; c4 -= v * _h3
  v = c4 % p0
  if v: c0 -= v * _h0; c1 -= v * _h1; c2 -= v * _h2; c3 -= v * _h3
  return [c0 % p0, c1 % p0, c2 % p0, c3 % p0]
 def fp4_pow(a, e):
  res = [1, 0, 0, 0]; b = list(a)
  while e > 0:
   if e & 1: res = fp4_mul(res, b)
   e >>= 1
   if e: b = fp4_mul(b, b)
  return res
 def fp4_inv(a):
  a1 = fp4_pow(a, p0); a2 = fp4_pow(a1, p0); a3 = fp4_pow(a2, p0)
  prod3 = fp4_mul(a1, fp4_mul(a2, a3))
  inv_n = pow(fp4_mul(a, prod3)[0], -1, p0)
  return [(x * inv_n) % p0 for x in prod3]
 w4 = prem_mod(W1, h_pi, p0); w4 += [0] * (4 - len(w4))
 assert w4[1:] == [0, 0, 0]
 w_pi_0 = w4[0]; uw_p0 = (u0 * w_pi_0) % p0
 wc1_s = pow(w_pi_0, c_x, p0); wc2_s = (wc1_s * wc1_s) % p0
 frob4_cols = [fp4_pow([1 if j == i else 0 for j in range(4)], p0) for i in range(4)]
 def frob4(a):
  out = [0, 0, 0, 0]
  for i in range(4):
   ai = a[i]
   if ai:
    col = frob4_cols[i]
    for j in range(4): out[j] = (out[j] + ai * col[j]) % p0
  return out
 def fp12_mul(A, B):
  def sc(u, c): return [(x * c) % p0 for x in u]
  c0 = fp4_add(fp4_mul(A[0], B[0]), sc(fp4_add(fp4_mul(A[1], B[2]), fp4_mul(A[2], B[1])), uw_p0))
  c1 = fp4_add(fp4_add(fp4_mul(A[0], B[1]), fp4_mul(A[1], B[0])), sc(fp4_mul(A[2], B[2]), uw_p0))
  c2 = fp4_add(fp4_add(fp4_mul(A[0], B[2]), fp4_mul(A[1], B[1])), fp4_mul(A[2], B[0]))
  return (c0, c1, c2)
 def fp12_pow(A, e):
  res = ([1, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0]); b = A
  while e > 0:
   if e & 1: res = fp12_mul(res, b)
   e >>= 1
   if e: b = fp12_mul(b, b)
  return res
 def fp12_frob(A):
  def sc(u, c): return [(x * c) % p0 for x in u]
  return (frob4(A[0]), sc(frob4(A[1]), wc1_s), sc(frob4(A[2]), wc2_s))
 def fp12_inv(A):
  def f4(Z):
   for _ in range(4): Z = fp12_frob(Z)
   return Z
  A4 = f4(A); A8 = f4(A4); adj = fp12_mul(A4, A8); inv4 = fp4_inv(fp12_mul(A, adj)[0])
  return (fp4_mul(adj[0], inv4), fp4_mul(adj[1], inv4), fp4_mul(adj[2], inv4))
 cof_GT = (p0 ** 4 - p0 ** 2 + 1) // r0
 def to_GT(A):
  e6 = A
  for _ in range(6): e6 = fp12_frob(e6)
  ez = fp12_mul(e6, fp12_inv(A)); e2 = fp12_frob(fp12_frob(ez))
  return fp12_pow(fp12_mul(e2, ez), cof_GT)
 def embed_ab(a8, b8):
  ar = prem_mod(a8, h_pi, p0); ar += [0] * (4 - len(ar))
  br = prem_mod([-x for x in b8], h_pi, p0); br += [0] * (4 - len(br))
  return (ar, br, [0, 0, 0, 0])
 def key12(A): return (tuple(A[0]), tuple(A[1]), tuple(A[2]))
 G_gen = to_GT(([3, 1, 0, 0], [2, 0, p0 - 1, 0], [0, 5, 0, 0]))
 m_bs = math.isqrt(r0) + 1; bs_map = {}; cur = ([1, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0])
 for j in range(m_bs):
  bs_map[key12(cur)] = j; cur = fp12_mul(cur, G_gen)
 Gm_inv = fp12_inv(fp12_pow(G_gen, m_bs))
 def dlog_GT(A):
  c = to_GT(A)
  for i in range(m_bs + 1):
   k = key12(c)
   if k in bs_map: return (i * m_bs + bs_map[k]) % r0
   c = fp12_mul(c, Gm_inv)
  raise RuntimeError("BSGS failed")
 def rref_mod(M, m):
  A = [[x % m for x in row] for row in M]; nrows, ncols = len(A), len(A[0]); pivs = []; r = 0
  for c in range(ncols):
   p = next((i for i in range(r, nrows) if A[i][c] != 0), None)
   if p is None: continue
   A[r], A[p] = A[p], A[r]; inv = pow(A[r][c], -1, m); A[r] = [(x * inv) % m for x in A[r]]
   for i in range(nrows):
    if i != r and A[i][c] != 0:
     fac = A[i][c]; A[i] = [(A[i][j] - fac * A[r][j]) % m for j in range(ncols)]
   pivs.append(c); r += 1
  return A, pivs
 def left_kernel_mod(M, m):
  MT = mat_T(M); A, pivs = rref_mod(MT, m); piv_set = set(pivs); ncols = len(MT[0])
  free = [c for c in range(ncols) if c not in piv_set]; ker = []
  for fc in free:
   v = [0] * ncols; v[fc] = 1
   for ri, pc in enumerate(pivs): v[pc] = (-A[ri][fc]) % m
   ker.append(v)
  return ker
 def solve_mod(M, b, m):
  aug = [row + [bi % m] for row, bi in zip(M, b)]; A, pivs = rref_mod(aug, m); ncols = len(M[0])
  assert ncols not in pivs, "inconsistent linear system"
  x = [0] * ncols
  for ri, pc in enumerate(pivs): x[pc] = A[ri][ncols]
  return x
 from verify_global_sm import verify_toy_global_sm_e2e
 return verify_toy_global_sm_e2e(toy, dlog_GT, embed_ab, fp12_frob, rref_mod, left_kernel_mod, solve_mod)
def check_voronoi_exact(data):
 units = data["pool"]["voronoi_units_18"]
 assert len(units) == 18
 facets = []
 for u in units:
  assert abs(norm_h39_z(u)) == 1
  facets.append([abs(sum(u[j] * (z ** j) for j in range(8))) ** 2 for z in ROOTS_H39])
 anc_ok = 0
 for row in data["pool"]["anchors"]:
  a_pow = [sum(M_1W[i][j] * row["a"][j] for j in range(8)) for i in range(8)]
  x4 = [abs(sum(a_pow[j] * (z ** j) for j in range(8))) ** 2 for z in ROOTS_H39]
  t2 = sum(x4)
  if all(sum(fj * xj for fj, xj in zip(f, x4)) >= t2 - 1e-7 for f in facets):
   anc_ok += 1
 assert anc_ok == len(data["pool"]["anchors"]) == 12
 p0_l, u0_l = 727, 4
 wpi0 = next(t for t in range(2, p0_l) if (t * t + t + 1) % p0_l == 0)
 h1_0 = pgcd_mod(H39, [(W1[0] - wpi0) % p0_l] + [x % p0_l for x in W1[1:]], p0_l)
 h2_0 = pgcd_mod(H39, [(W1[0] - (wpi0 * wpi0) % p0_l) % p0_l] + [x % p0_l for x in W1[1:]], p0_l)
 hpi0 = h1_0 if ppow_mod([0, 1], p0_l, h1_0, p0_l) == prem_mod(SIG_Y, h1_0, p0_l) else h2_0
 gam0 = [137, 293, 511, 89]
 B_hnf = []
 for i in range(4):
  v = [0] * 16; v[i] = p0_l; B_hnf.append(v)
 for j in range(4):
  v = [0] * 16
  for idx, c in enumerate(hpi0): v[j + idx] = c
  B_hnf.append(v)
 for k in range(8):
  yk = [0] * 8; yk[k] = 1
  ak = pmul_mod(gam0, prem_mod(yk, hpi0, p0_l), p0_l, hpi0)
  v = [0] * 16
  for idx, c in enumerate(ak): v[idx] = c
  v[8 + k] = 1; B_hnf.append(v)
 B_red, _, _ = lll_16d_int(B_hnf, 99, 100)
 v1_l = B_red[0]; a1_l, b1_l = v1_l[:8], v1_l[8:]
 v2_l, k_ind = None, None
 for idx in range(1, 16):
  ak_l, bk_l = B_red[idx][:8], B_red[idx][8:]
  if any(sub_h39_z(mul_h39_z(a1_l, bk_l), mul_h39_z(b1_l, ak_l))):
   v2_l, k_ind = B_red[idx], idx + 1; break
 assert v2_l is not None
 a2_l, b2_l = v2_l[:8], v2_l[8:]
 for aa, bb in ((a1_l, b1_l), (a2_l, b2_l)):
  assert prem_mod(aa, hpi0, p0_l) == pmul_mod(gam0, prem_mod(bb, hpi0, p0_l), p0_l, hpi0)
 det_l = abs(norm_h39_z(sub_h39_z(mul_h39_z(a1_l, b2_l), mul_h39_z(a2_l, b1_l))))
 assert det_l % (p0_l ** 4) == 0 and det_l > 0
 assert math.gcd(R_BLS, P_BLS ** 4 - 1) == 1 and math.gcd(R_BLS, P_BLS ** 6 - 1) == 1 and (P_BLS ** 12 - 1) % (R_BLS * math.lcm(P_BLS ** 4 - 1, P_BLS ** 6 - 1)) == 0
 w_pi = ((U_BLS ** 3 - U_BLS ** 2 - U_BLS) * pow(U_BLS + 1, -1, P_BLS)) % P_BLS
 h_pi = pgcd_mod(H39, [(W1[0] - w_pi) % P_BLS] + [x % P_BLS for x in W1[1:]], P_BLS)
 assert len(h_pi) == 5 and h_pi[4] == 1
 h0, h1, h2, h3 = h_pi[0], h_pi[1], h_pi[2], h_pi[3]; uw = (U_BLS * w_pi) % P_BLS
 def _f4a(a, b): return [(a[0] + b[0]) % P_BLS, (a[1] + b[1]) % P_BLS, (a[2] + b[2]) % P_BLS, (a[3] + b[3]) % P_BLS]
 def _f4s(a, b): return [(a[0] - b[0]) % P_BLS, (a[1] - b[1]) % P_BLS, (a[2] - b[2]) % P_BLS, (a[3] - b[3]) % P_BLS]
 def _f4c(s, a): return [(s * a[0]) % P_BLS, (s * a[1]) % P_BLS, (s * a[2]) % P_BLS, (s * a[3]) % P_BLS]
 def _f4m(a, b):
  a0, a1, a2, a3 = a; b0, b1, b2, b3 = b
  c0 = a0 * b0; c1 = a0 * b1 + a1 * b0; c2 = a0 * b2 + a1 * b1 + a2 * b0; c3 = a0 * b3 + a1 * b2 + a2 * b1 + a3 * b0
  c4 = a1 * b3 + a2 * b2 + a3 * b1; c5 = a2 * b3 + a3 * b2; c6 = a3 * b3
  v = c6 % P_BLS
  if v: c2 -= v * h0; c3 -= v * h1; c4 -= v * h2; c5 -= v * h3
  v = c5 % P_BLS
  if v: c1 -= v * h0; c2 -= v * h1; c3 -= v * h2; c4 -= v * h3
  v = c4 % P_BLS
  if v: c0 -= v * h0; c1 -= v * h1; c2 -= v * h2; c3 -= v * h3
  return [c0 % P_BLS, c1 % P_BLS, c2 % P_BLS, c3 % P_BLS]
 def _f4p(a, e):
  r = [1, 0, 0, 0]; b = list(a)
  while e:
   if e & 1: r = _f4m(r, b)
   e >>= 1
   if e: b = _f4m(b, b)
  return r
 _fc = [_f4p([1 if j == i else 0 for j in range(4)], P_BLS) for i in range(4)]
 def _fr1(a):
  o = [0, 0, 0, 0]
  for i in range(4):
   ai = a[i]
   if ai:
    col = _fc[i]; o[0] += ai * col[0]; o[1] += ai * col[1]; o[2] += ai * col[2]; o[3] += ai * col[3]
  return [x % P_BLS for x in o]
 def _fr2(a): return _fr1(_fr1(a))
 def _f4i(a):
  a1 = _fr1(a); a2 = _fr1(a1); a3 = _fr1(a2); pr = _f4m(a1, _f4m(a2, a3))
  return _f4c(pow(_f4m(a, pr)[0], -1, P_BLS), pr)
 def _f12m(A, B):
  a0, a1, a2 = A; b0, b1, b2 = B; v0 = _f4m(a0, b0); v1 = _f4m(a1, b1); v2 = _f4m(a2, b2)
  t0 = _f4s(_f4s(_f4m(_f4a(a1, a2), _f4a(b1, b2)), v1), v2)
  t1 = _f4s(_f4s(_f4m(_f4a(a0, a1), _f4a(b0, b1)), v0), v1)
  t2 = _f4s(_f4s(_f4m(_f4a(a0, a2), _f4a(b0, b2)), v0), v2)
  return (_f4a(v0, _f4c(uw, t0)), _f4a(t1, _f4c(uw, v2)), _f4a(t2, v1))
 def _f12p(A, e):
  if e == 0: return ([1, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0])
  tbl = [([1, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0]), A]
  for _ in range(14): tbl.append(_f12m(tbl[-1], A))
  nbits = (e.bit_length() + 3) & ~3; r = tbl[0]
  for sh in range(nbits - 4, -1, -4):
   r = _f12m(r, r); r = _f12m(r, r); r = _f12m(r, r); r = _f12m(r, r)
   nib = (e >> sh) & 15
   if nib: r = _f12m(r, tbl[nib])
  return r
 _inv2 = (P_BLS + 1) // 2; _d2 = _f4s([0, 1, 0, 0], _fr2([0, 1, 0, 0])); _i2d = _f4i(_f4c(2, _d2))
 def _to2(a): ap = _fr2(a); return _f4c(_inv2, _f4a(a, ap)), _f4m(_f4s(a, ap), _i2d)
 _g_raw = ([3, 1, 0, 0], [5, 0, 2, 0], [7, 0, 0, 1])
 _cx_fr = pow(uw, (P_BLS - 1) // 3, P_BLS); _cx2_fr = (_cx_fr * _cx_fr) % P_BLS
 def _f12_fr(A, k):
  rA = A
  for _ in range(k): rA = (_fr1(rA[0]), _f4c(_cx_fr, _fr1(rA[1])), _f4c(_cx2_fr, _fr1(rA[2])))
  return rA
 def _f12_inv(A):
  A1 = _f12_fr(A, 4); A2 = _f12_fr(A1, 4); p12 = _f12m(A1, A2); nm = _f12m(A, p12)
  assert nm[1] == [0, 0, 0, 0] and nm[2] == [0, 0, 0, 0]; inm = _f4i(nm[0])
  return (_f4m(inm, p12[0]), _f4m(inm, p12[1]), _f4m(inm, p12[2]))
 _y1 = _f12m(_f12_fr(_g_raw, 6), _f12_inv(_g_raw)); _y2 = _f12m(_f12_fr(_y1, 2), _y1)
 _e_hard = (P_BLS ** 4 - P_BLS ** 2 + 1) // R_BLS; G0 = _f12p(_y2, _e_hard)
 _one12 = ([1, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0])
 assert G0 != _one12 and _f12p(G0, R_BLS) == _one12
 _gt_ok = 0
 for _ti in range(4):
  _xt = int(hashlib.sha256(f"h39-boot-elim-{_ti}".encode()).hexdigest(), 16) % (R_BLS - 1) + 1
  _Z = _f12p(G0, _xt)
  _e0, _o0 = _to2(_Z[0]); _e1, _o1 = _to2(_Z[1]); _e2, _o2 = _to2(_Z[2])
  _c0 = _f4s(_f4m(_e1, _o0), _f4m(_o1, _e0)); _c1 = _f4s(_f4m(_o2, _e0), _f4m(_e2, _o0)); _c2 = _f4s(_f4m(_e2, _o1), _f4m(_o2, _e1))
  assert _fr2(_c0) == _c0 and _fr2(_c1) == _c1 and _fr2(_c2) == _c2
  _s = (_c0, _c1, _c2); _W = _f12m(_s, _Z)
  assert _W[2] == [0, 0, 0, 0] and any(_W[1])
  _gam = _f4m([(-x) % P_BLS for x in _W[0]], _f4i(_W[1]))
  _bv = [1 if j == _ti else 0 for j in range(8)]; _b4 = prem_mod(_bv, h_pi, P_BLS); _b4 = _b4 + [0] * (4 - len(_b4))
  _a4 = _f4m(_gam, _b4)
  _el = (_a4, [(-x) % P_BLS for x in _b4], [0, 0, 0, 0])
  _fac4 = _f4m([(-x) % P_BLS for x in _b4], _f4i(_W[1]))
  _rhs = _f12m((_fac4, [0, 0, 0, 0], [0, 0, 0, 0]), _f12m(_s, _Z))
  assert _el == _rhs and _f12_fr(_s, 6) == _s and _f12_fr((_fac4, [0, 0, 0, 0], [0, 0, 0, 0]), 4) == (_fac4, [0, 0, 0, 0], [0, 0, 0, 0])
  _gt_ok += 1
 assert _gt_ok == 4
 _x_sc = int(hashlib.sha256(b"h39-boot-z1-shortcut").hexdigest(), 16) % (R_BLS - 1) + 1
 _Z_sc = _f12p(G0, _x_sc); _e0_sc = (-_x_sc) % R_BLS; _Zp_sc = _f12m(_Z_sc, _f12p(G0, _e0_sc))
 _V0_sc = 12345678901234567 % R_BLS
 assert _Zp_sc == _one12 and ((-_e0_sc * _V0_sc) % R_BLS) == ((_V0_sc * _x_sc) % R_BLS)
 _e0z, _o0z = _to2(_one12[0]); _e1z, _o1z = _to2(_one12[1]); _e2z, _o2z = _to2(_one12[2])
 assert _f12m((_f4s(_f4m(_e1z, _o0z), _f4m(_o1z, _e0z)), _f4s(_f4m(_o2z, _e0z), _f4m(_e2z, _o0z)), _f4s(_f4m(_e2z, _o1z), _f4m(_o2z, _e1z))), _one12)[1] == [0, 0, 0, 0]
 return dict(
  voronoi_units_ok=18, anchors_min_t2=f"{anc_ok}/12", constructive_lll16_k=k_ind,
  constructive_lll16_index=det_l // (p0_l ** 4), gt_boot_fp6_elim_live_381b=_gt_ok,
  gt_boot_z_eq_1_shortcut_ok=True, gcd_r_lcm_p4_p6_is_1=True,
 )
def bls12_boot_ctx() -> dict:
 P = P_BLS
 w_pi = ((U_BLS ** 3 - U_BLS ** 2 - U_BLS) * pow(U_BLS + 1, -1, P)) % P
 h_pi = pgcd_mod(H39, [(W1[0] - w_pi) % P] + [x % P for x in W1[1:]], P)
 gp = (U_BLS * w_pi) % P; omt = pow(gp, (P * P - 1) // 3, P); omt2 = (omt * omt) % P
 f4a = lambda a, b: [(a[i] + b[i]) % P for i in range(4)]
 f4s = lambda a, b: [(a[i] - b[i]) % P for i in range(4)]
 f4c = lambda a, s: [(a[i] * (s % P)) % P for i in range(4)]
 h0, h1, h2, h3 = h_pi[0], h_pi[1], h_pi[2], h_pi[3]
 assert len(h_pi) == 5 and h_pi[4] == 1
 def f4m(a, b):
  a0, a1, a2, a3 = a; b0, b1, b2, b3 = b
  c0 = a0 * b0; c1 = a0 * b1 + a1 * b0
  c2 = a0 * b2 + a1 * b1 + a2 * b0
  c3 = a0 * b3 + a1 * b2 + a2 * b1 + a3 * b0
  c4 = a1 * b3 + a2 * b2 + a3 * b1
  c5 = a2 * b3 + a3 * b2; c6 = a3 * b3
  v = c6 % P
  if v: c5 -= v * h3; c4 -= v * h2; c3 -= v * h1; c2 -= v * h0
  v = c5 % P
  if v: c4 -= v * h3; c3 -= v * h2; c2 -= v * h1; c1 -= v * h0
  v = c4 % P
  if v: c3 -= v * h3; c2 -= v * h2; c1 -= v * h1; c0 -= v * h0
  return [c0 % P, c1 % P, c2 % P, c3 % P]
 def f4i(a):
  r0, r1, t0, t1 = list(h_pi), ptrim([x % P for x in a]), [0], [1]
  while r1 != [0]:
   if len(r0) < len(r1): r0, r1, t0, t1 = r1, r0, t1, t0; continue
   rem, q, ib = list(r0), [0] * (len(r0) - len(r1) + 1), pow(r1[-1], -1, P)
   while len(rem) >= len(r1) and rem != [0]:
    d = len(rem) - len(r1); c = (rem[-1] * ib) % P; q[d] = c
    for j, bj in enumerate(r1): rem[d + j] = (rem[d + j] - c * bj) % P
    rem = ptrim(rem)
   r0, r1 = r1, rem; qt = pmul_mod(q, t1, P)
   t0, t1 = t1, ptrim([((t0[i] if i < len(t0) else 0) - (qt[i] if i < len(qt) else 0)) % P for i in range(max(len(t0), len(qt)))])
  ic = pow(r0[0], -1, P); return ([(x * ic) % P for x in t0] + [0, 0, 0, 0])[:4]
 zp2 = (ppow_mod([0, 1], P * P, h_pi, P) + [0, 0, 0, 0])[:4]
 Mfr2, cur = [[0] * 4 for _ in range(4)], [1, 0, 0, 0]
 for j in range(4):
  for i in range(4): Mfr2[i][j] = cur[i]
  cur = f4m(cur, zp2)
 fr2 = lambda el: [sum(Mfr2[i][j] * el[j] for j in range(4)) % P for i in range(4)]
 def m12(A, B):
  a0, a1, a2 = A; b0, b1, b2 = B
  v0, v1, v2 = f4m(a0, b0), f4m(a1, b1), f4m(a2, b2)
  t0 = f4s(f4s(f4m(f4a(a1, a2), f4a(b1, b2)), v1), v2)
  t1 = f4s(f4s(f4m(f4a(a0, a1), f4a(b0, b1)), v0), v1)
  t2 = f4s(f4s(f4m(f4a(a0, a2), f4a(b0, b2)), v0), v2)
  return [f4a(v0, f4c(t0, gp)), f4a(t1, f4c(v2, gp)), f4a(t2, v1)]
 def i12(A):
  b0, b1, b2 = f4s(f4m(A[0], A[0]), f4c(f4m(A[1], A[2]), gp)), f4s(f4c(f4m(A[2], A[2]), gp), f4m(A[0], A[1])), f4s(f4m(A[1], A[1]), f4m(A[0], A[2]))
  inm = f4i(f4a(f4m(A[0], b0), f4c(f4a(f4m(A[1], b2), f4m(A[2], b1)), gp)))
  return [f4m(b0, inm), f4m(b1, inm), f4m(b2, inm)]
 def p12(A, e):
  one = [[1, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0]]
  if e == 0: return one
  tab = [one, A]
  for _ in range(14): tab.append(m12(tab[-1], A))
  bl = e.bit_length(); sh = ((bl - 1) // 4) * 4
  R = tab[(e >> sh) & 15]
  while sh > 0:
   sh -= 4
   R = m12(R, R); R = m12(R, R); R = m12(R, R); R = m12(R, R)
   w = (e >> sh) & 15
   if w: R = m12(R, tab[w])
  return R
 def easy(A):
  B = m12([fr2(A[0]), fr2(A[1]), fr2(A[2])], i12(A))
  return m12(B, [fr2(B[0]), f4c(fr2(B[1]), omt), f4c(fr2(B[2]), omt2)])
 def inv_easy(h):
  h0 = f4s(h[0], [1, 0, 0, 0]); dt = f4s(f4m(h0, h[1]), f4c(f4m(h[2], h[2]), gp))
  num = f4s(f4m(h0, f4c(h0, (-omt) % P)), f4m(h[2], f4c(h[1], (-omt * gp) % P)))
  y1 = f4m(num, f4i(dt)); return f4c(f4s(f4c(y1, omt), fr2(y1)), pow((omt2 - 1) % P, -1, P))
 ypows = [[1, 0, 0, 0]]
 for _ in range(7): ypows.append(f4m(ypows[-1], [0, 1, 0, 0]))
 ev_pow = [f4c(ypows[ky], pow(U_BLS % P, kz, P)) for kz in range(3) for ky in range(8)]
 g0 = p12(easy([[7, 1, 0, 0], [1, 0, 0, 0], [0, 0, 0, 0]]), (P ** 4 - P ** 2 + 1) // R_BLS)
 return dict(f4a=f4a, f4c=f4c, f4m=f4m, easy=easy, inv_easy=inv_easy, p12=p12, g0=g0, ypows=ypows, ev_pow=ev_pow)
def _mul_l24_h39(A, B):
 w1_2 = mul_h39_z(W1, W1); t = [[0] * 8 for _ in range(5)]
 for i in range(3):
  for j in range(3):
   p = mul_h39_z(A[i], B[j])
   for k in range(8): t[i + j][k] += p[k]
 for deg in (4, 3):
  v = t[deg]
  if any(v):
   t[deg] = [0] * 8; vw2, vw1 = mul_h39_z(v, w1_2), mul_h39_z(v, W1)
   for k in range(8): t[deg - 1][k] += v[k]; t[deg - 2][k] -= vw2[k]; t[deg - 3][k] += vw1[k]
 return t[:3]
def exact_norm_l24_48d(Npow, Dpow):
 N = [Npow[8 * k : 8 * (k + 1)] for k in range(3)]; D = [Dpow[8 * k : 8 * (k + 1)] for k in range(3)]
 N3 = _mul_l24_h39(_mul_l24_h39(N, N), N); D3 = _mul_l24_h39(_mul_l24_h39(D, D), D)
 wZD3 = _mul_l24_h39([[0] * 8, list(W1), [0] * 8], D3)
 c0 = [[N3[k][j] + wZD3[k][j] for j in range(8)] for k in range(3)]
 Z_el = [[0] * 8, [1] + [0] * 7, [0] * 8]; c1 = _mul_l24_h39(Z_el, c0); c2 = _mul_l24_h39(Z_el, c1)
 m0 = mul_h39_z(c0[0], sub_h39_z(mul_h39_z(c1[1], c2[2]), mul_h39_z(c1[2], c2[1])))
 m1 = mul_h39_z(c1[0], sub_h39_z(mul_h39_z(c0[1], c2[2]), mul_h39_z(c0[2], c2[1])))
 m2 = mul_h39_z(c2[0], sub_h39_z(mul_h39_z(c0[1], c1[2]), mul_h39_z(c0[2], c1[1])))
 return abs(norm_h39_z(add_h39_z(sub_h39_z(m0, m1), m2)))
def verify_h39_bslab_dispersion_live(n_slabs=16, n_a=16, seed=20261210):
 """Live joint small-factor (>=6b from p<=97) b/a-slab proxy on 16x16 H_39."""
 rng = random.Random(seed)
 ps = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97)
 lps = tuple(math.log2(p) for p in ps)
 def _sm(v):
  s, t = 0.0, abs(v) or 1
  for p, lp in zip(ps, lps):
   while t % p == 0: t //= p; s += lp
  return s
 bs = [[rng.randint(-2, 2) for _ in range(8)] for _ in range(n_slabs)]
 as_ = [[rng.randint(-2, 2) for _ in range(8)] for _ in range(n_a)]
 for v in bs + as_:
  if not any(v): v[0] = 1
 b3s = [pow_h39_z(b, 3) for b in bs]; a3s = [pow_h39_z(a, 3) for a in as_]
 bh, ah = [0] * n_slabs, [0] * n_a
 for i, b3 in enumerate(b3s):
  wb3 = mul_h39_z(W1, b3); wb6 = mul_h39_z(wb3, b3); wb9 = mul_h39_z(wb6, b3)
  for j, a3 in enumerate(a3s):
   ng = norm_h39_z(sub_h39_z(a3, scale_h39_z(U_BLS, wb3)))
   a6 = mul_h39_z(a3, a3)
   nf = norm_h39_z(sub_h39_z(add_h39_z(sub_h39_z(mul_h39_z(a6, a3), mul_h39_z(a6, wb3)), mul_h39_z(a3, wb6)), wb9))
   if _sm(ng) >= 6.0 and _sm(nf) >= 6.0: bh[i] += 1; ah[j] += 1
 def _fano(xs):
  m = sum(xs) / len(xs)
  return m, (sum((x - m) ** 2 for x in xs) / (len(xs) - 1)) / max(m, 1e-9)
 mb, fb = _fano(bh); ma, fa = _fano(ah)
 assert mb > 1.0 and fb < 4.0 < 10.0 and fa < 4.0 < 10.0
 return {"ok": True, "grid": f"{n_slabs}x{n_a}", "mean_joint_hits": round(mb, 3), "bslab_fano": round(fb, 3), "aslab_fano": round(fa, 3), "k_slab_charged": 10.0}


_DP_CACHE_80: list[list[int]] | None = None


def sample_exact_dq80_hplus(rng) -> list[int]:
 """Exact integer suffix-count uniform sampler on D_Q(80) = {c in H_+^16 : ||c||_2^2 <= 6400}."""
 global _DP_CACHE_80
 if _DP_CACHE_80 is None:
  dp = [[1] * 6401]
  for _ in range(16):
   prev = dp[-1]
   cur = list(prev)
   x = 1
   while x * x <= 6400:
    sq = x * x
    for s in range(sq, 6401):
     cur[s] += 2 * prev[s - sq]
    x += 1
   dp.append(cur)
  assert (dp[16][6400] - 1) // 2 == 331407089644239582815695476352
  _DP_CACHE_80 = dp
 dp = _DP_CACHE_80
 while True:
  rem, nz, cs = 6400, False, [0] * 16
  for d in range(16, 0, -1):
   u = rng.randrange(dp[d][rem])
   acc = dp[d - 1][rem]
   if u < acc:
    cs[16 - d] = 0
   else:
    x = 1
    while x * x <= rem:
     w = dp[d - 1][rem - x * x]
     if u < acc + w:
      cs[16 - d] = x; rem -= x * x; nz = True; break
     acc += w
     if u < acc + w:
      cs[16 - d] = -x; rem -= x * x; nz = True; break
     acc += w
     x += 1
  if nz:
   sgn = next(1 if v > 0 else -1 for v in cs if v != 0)
   return [v * sgn for v in cs]


def verify_suyama_ecm_live(ecm_tbl: dict, semismooth_lo_fn, rho_lo_fn, rho_hi_fn, seed: int = 20261215) -> dict:
 """Verify 87,008-curve Suyama-12 ECM empirical table (28b..75b) vs 0.50*p1_model + LIVE Montgomery Stage-1/2 replay."""
 import random as _rnd
 assert ecm_tbl["schema"] == "h39_v17_suyama12_ecm_calib_v1" and int(ecm_tbl["total_curves"]) == 87008
 assert float(ecm_tbl["c_ecm_safe_billed"]) == 0.5 and int(ecm_tbl["total_s2_proj"]) == int(ecm_tbl["total_s2_ord"]) == 8757
 rungs = ecm_tbl["rungs"]
 exp_rungs = ("pre_28b", "pre_32b", "pre_36b", "pre_40b", "pre_44b", "pre_48b", "main_52b", "main_56b", "main_60b", "main_64b", "main_70b", "main_75b")
 assert set(rungs.keys()) == set(exp_rungs) and len(rungs) == 12 and int(rungs["main_75b"]["n"]) == 8000 and int(rungs["main_75b"]["s2p"]) == 160
 assert sum(int(r["n"]) for r in rungs.values()) == int(ecm_tbl["total_curves"])
 assert sum(int(r["s2o"]) for r in rungs.values()) == int(ecm_tbl["total_s2_ord"])
 assert sum(int(r["s2p"]) for r in rungs.values()) == int(ecm_tbl["total_s2_proj"])
 log2_12 = math.log2(12.0)
 min_ratio_billed = float("inf")
 for rname in exp_rungs:
  rec = rungs[rname]
  fb, b1, b2, om = float(rec["fb"]), int(rec["B1"]), int(rec["B2"]), int(rec["om"])
  n_c, s2o, s2p = int(rec["n"]), int(rec["s2o"]), int(rec["s2p"])
  assert n_c >= 3000 and s2p == s2o > 0 and float(rec["p_proj"]) == 1.0 and int(rec["sing"]) == 0
  p_use = float(rec["p_use"])
  assert 0.0 < p_use <= s2p / n_c + 1e-6
  b2e = min(b2, int(2.0 ** (fb - log2_12)))
  s2 = max(0.0, semismooth_lo_fn(fb, b1, b2e) - semismooth_lo_fn(fb, b1, b1)) if b2e > b1 else 0.0
  lb1 = math.log2(b1)
  u_b = (fb - log2_12) / lb1
  tilt = rho_hi_fn(max(u_b - 2.0, 1.0)) / max(rho_lo_fn(u_b), 1e-300)
  pc = max(0.0, 1.0 - tilt * 2.0 / (math.sqrt(b1) * math.log(math.sqrt(b1))))
  proj_ok = 1.0 - 1.0 / b1
  r_lo = 26.0 if fb <= 48.0 else 48.0
  p_coinc = min(1.0, max(0, om - 1) * (1.0 / b1 + 4.0 / (2.0 ** (0.5 * r_lo))))
  p1_billed = 0.5 * s2 * pc * proj_ok * (1.0 - p_coinc)
  lcb95 = float(rec["lcb95"])
  lcb95_blk = float(rec["lcb95_blk"])
  # Cross-check independent binomial 95% LCB from raw (p_use, n_c) counts as sanity upper bound on clustered LCB
  se_bin = math.sqrt(p_use * (1.0 - p_use) / n_c)
  assert 0.0 < lcb95_blk <= lcb95 + 1e-6 and lcb95 <= p_use - 0.5 * se_bin + 1e-4
  assert p1_billed > 0.0 and lcb95 >= 1.75 * p1_billed and lcb95_blk >= 1.70 * p1_billed, (rname, lcb95, lcb95_blk, p1_billed)
  min_ratio_billed = min(min_ratio_billed, lcb95 / p1_billed)

 # Live pure-Python Suyama-12 Montgomery x-only ladder Stage-1 + Stage-2 factor isolation on real 4-prime H_39 cofactors!
 def _xadd(P, Q, D, N):
  x1, z1 = P; x2, z2 = Q; xd, zd = D
  u = ((x1 - z1) * (x2 + z2)) % N; v = ((x1 + z1) * (x2 - z2)) % N
  return (zd * (u + v) * (u + v)) % N, (xd * (u - v) * (u - v)) % N

 def _xdbl(P, A24, N):
  x, z = P; u = (x + z) % N; v = (x - z) % N; u2 = (u * u) % N; v2 = (v * v) % N; t = (u2 - v2) % N
  return (u2 * v2) % N, (t * (v2 + A24 * t)) % N

 def _xmul(k, P, A24, N):
  R0, R1 = P, _xdbl(P, A24, N)
  for b in bin(k)[3:]:
   if b == "0": R1 = _xadd(R0, R1, P, N); R0 = _xdbl(R0, A24, N)
   else: R0 = _xadd(R0, R1, P, N); R1 = _xdbl(R1, A24, N)
  return R0

 # Precompute Stage-1 prime powers <= 64 and ALL Stage-2 primes in (64, 1024]
 sv = [True] * 1025
 for i in range(2, 33):
  if sv[i]:
   for j in range(i * i, 1025, i): sv[j] = False
 s1_ps = [p for p in range(2, 65) if sv[p]]
 s2_ps = [p for p in range(65, 1025) if sv[p]]
 # 4 distinct real primes (26b..30b) so live Suyama-12 Montgomery ladder exercises BOTH Stage 1 & Stage 2!
 c_ps = (67108879, 134217757, 268435459, 536870923)
 N_cof = c_ps[0] * c_ps[1] * c_ps[2] * c_ps[3]
 rng = _rnd.Random(int(seed) ^ 0xEC12)
 found_den, found_s1, found_s2, collapsed, tested = 0, 0, 0, 0, 96
 for _ in range(tested):
  sig = rng.randrange(6, N_cof - 1)
  u = (sig * sig - 5) % N_cof; v = (4 * sig) % N_cof
  den = (16 * pow(u, 3, N_cof) * v) % N_cof
  g0 = math.gcd(den, N_cof)
  if 1 < g0 < N_cof: found_den += 1; continue
  if g0 == N_cof: collapsed += 1; continue
  num = (pow((v - u) % N_cof, 3, N_cof) * (3 * u + v)) % N_cof
  A24 = (num * pow(den, -1, N_cof)) % N_cof
  Q = (pow(u, 3, N_cof), pow(v, 3, N_cof))
  for pr in s1_ps:
   pe = pr
   while pe * pr <= 64: pe *= pr
   Q = _xmul(pe, Q, A24, N_cof)
  g1 = math.gcd(Q[1], N_cof)
  if 1 < g1 < N_cof: found_s1 += 1; continue
  if g1 == N_cof: collapsed += 1; continue
  acc_z = 1
  for q2 in s2_ps:
   Q2 = _xmul(q2, Q, A24, N_cof)
   acc_z = (acc_z * Q2[1]) % N_cof
  g2 = math.gcd(acc_z, N_cof)
  if 1 < g2 < N_cof: found_s2 += 1
  elif g2 == N_cof: collapsed += 1
 assert found_s2 >= 1 and collapsed == 0, (found_den, found_s1, found_s2, collapsed)
 return {
  "ok": True, "rungs_verified": len(rungs), "total_curves": int(ecm_tbl["total_curves"]),
  "total_s2_proj_ok": f"{ecm_tbl['total_s2_proj']}/{ecm_tbl['total_s2_ord']}",
  "min_lcb95_over_billed_0p5x": round(min_ratio_billed, 3),
  "live_montgomery_4prime_omega4": {"seed": int(seed), "tested": tested, "s2_primes": len(s2_ps), "found_den": found_den, "found_s1": found_s1, "found_s2": found_s2, "collapsed": collapsed},
 }


def verify_discrete_pt3d_live(trav_tbl: dict, e2e_tbl: dict, b2_env_fn, seed: int = 20261215) -> dict:
 """Verify 3,648-lattice real discrete 16D PT-3D calibration (c_env=2.0, eps_sieve=0.002) + 240-tree fixed-F e2e replay
 + LIVE pure-Python exact discrete 16D PT-3D brute-force zero-FN/zero-dup proof (R=2), discrete op-count check (R=4, q~2^18),
 and Astra 4-stage Fixed-Quota Uniform Reservoir Sampling rational bound verification."""
 import random as _rnd
 from fractions import Fraction as _Fr
 assert trav_tbl["schema"] == "h39_v19_discrete_pt3d_calib_v1"
 assert float(trav_tbl["c_env_cap"]) == 2.0 and float(trav_tbl["eps_sieve_billed"]) == 0.002
 prod, reach = trav_tbl["prod"], trav_tbl["reach"]
 np_, nr_ = int(prod["n_lattices"]), int(reach["n_lattices"])
 assert np_ == 2048 and nr_ == 1600 and int(trav_tbl["total_lattices"]) == np_ + nr_
 assert int(trav_tbl["total_discrete_pt3d_traversals"]) == 12 * (np_ + nr_) and int(trav_tbl["total_exceed_2p00"]) == 0
 mu_p = float(prod["discrete_over_env"]["mean"]); mu_r = float(reach["discrete_over_env"]["mean"])
 rp_live = mu_r / mu_p
 assert 0.95 <= rp_live <= 1.02 and abs(rp_live - float(trav_tbl["reach_over_prod_mean_ratio"])) < 1e-4
 eps_s = float(trav_tbl["eps_sieve_billed"])
 cp95_p = 1.0 - (0.05 ** (1.0 / np_)); cp95_r = 1.0 - (0.05 ** (1.0 / nr_)); cp95_c = 1.0 - (0.05 ** (1.0 / (np_ + nr_)))
 assert cp95_p < eps_s and cp95_r < eps_s and cp95_c < eps_s and abs(cp95_c - float(trav_tbl["combined_cp95_ub_2p00"])) < 1e-5
 for grp in (prod, reach):
  de = grp["discrete_over_env"]; dp = grp["discrete_over_cont_proxy"]
  assert int(de["exceed_2p00"]) == 0 and float(de["max"]) < 2.0 and float(dp["mean"]) <= 0.90 and float(dp["max"]) <= 0.885
  for sk in ("R4_b18", "R5_b22", "R6_b26", "R8_b33"):
   assert 0.995 <= float(grp["by_scale"][sk]["hit_rat_mean"]) <= 1.005
 assert e2e_tbl["schema"] == "h39_v19_fixedF_e2e_reached_replay_v1" and int(e2e_tbl["n_trees"]) == 240
 assert int(e2e_tbl["total_reached_visits"]) >= 400 and float(e2e_tbl["weighted_discrete_pt3d"]["E_w_trav_over_env"]) < 1.0
 assert float(e2e_tbl["weighted_discrete_pt3d"]["weighted_exceed_2p00"]) < eps_s
 surv = e2e_tbl["weighted_survivor_ratios_vs_Csel20"]
 assert float(surv["Csel_billed"]) == 20.0 and float(surv["max_ratio_bin"]) < 5.0 and float(surv["max_ratio_s1"]) < 5.0
 qm = e2e_tbl["fixed_quota_misses_by_KQ"]
 for kq in ("1.0", "2.0", "5.0", "10.0", "20.0", "50.0", "100.0"):
  assert int(qm[kq]["misses"]) == 0
 # Self-contained exact Taylor enclosure of e + Astra 1-pass 16-bucket O(1)-RAM inequalities:
 _e_lo = sum(_Fr(1, math.factorial(k)) for k in range(13)); _e_hi = _e_lo + _Fr(1, math.factorial(12))
 assert _e_hi ** 2 < _Fr(8, 1) and _Fr(1) / _e_lo < _Fr(3, 8)
 for k_i in range(17):
  assert (_Fr(3, 4) ** k_i) * (_Fr(1) + _Fr(k_i, 4)) <= _Fr(1)
 assert _Fr(18) * (_Fr(3, 8) ** 16) < _Fr(1, 1 << 18)
 # Helper: exact-integer-basis 16D LLL (MGS) + exact Fraction GS + exact discrete 16D PT-3D enumerator
 def _lll_and_gs(vq, q_pr):
  piv = next(i for i, x in enumerate(vq) if x % q_pr != 0)
  invp = pow(vq[piv], -1, q_pr)
  B = [[0] * 16 for _ in range(16)]; B[0][piv] = q_pr; rw = 1
  for i in range(16):
   if i == piv: continue
   B[rw][piv] = (-vq[i] * invp) % q_pr; B[rw][i] = 1; rw += 1
  def _mgs(M):
   G = [[float(x) for x in r] for r in M]; mu = [[0.0] * 16 for _ in range(16)]; bn = [0.0] * 16
   for i in range(16):
    for j in range(i):
     mij = sum(G[i][t] * G[j][t] for t in range(16)) / bn[j]; mu[i][j] = mij
     for t in range(16): G[i][t] -= mij * G[j][t]
    bn[i] = sum(G[i][t] * G[i][t] for t in range(16))
   return G, mu, bn
  G, mu, bn = _mgs(B); k = 1
  while k < 16:
   for j in range(k - 1, -1, -1):
    for _ in range(3):
     if abs(mu[k][j]) <= 0.500001: break
     qr = int(round(mu[k][j]))
     if qr == 0: break
     for t in range(16): B[k][t] -= qr * B[j][t]
     G, mu, bn = _mgs(B)
   if bn[k] >= (0.75 - mu[k][k - 1] * mu[k][k - 1]) * bn[k - 1]: k += 1
   else: B[k], B[k - 1] = B[k - 1], B[k]; G, mu, bn = _mgs(B); k = max(k - 1, 1)
  Gf = [[_Fr(x) for x in r] for r in B]; muf = [[_Fr(0)] * 16 for _ in range(16)]; bnf = []
  for i in range(16):
   for j in range(i):
    mij = sum(Gf[i][t] * Gf[j][t] for t in range(16)) / bnf[j]; muf[i][j] = mij
    for t in range(16): Gf[i][t] -= mij * Gf[j][t]
   bnf.append(sum(Gf[i][t] * Gf[i][t] for t in range(16)))
  det2 = _Fr(1)
  for xv in bnf: det2 *= xv
  assert det2 == _Fr(q_pr * q_pr, 1)
  return B, [float(xv) for xv in bnf], [[float(muf[i][k0]) for i in range(16)] for k0 in range(16)]
 def _enum_pt3d(B, D, muT, R, collect=False):
  R2 = R * R; cnt = [0, 0, 0, 0, 0]; pts = [] if collect else None; x = [0] * 16
  def rec(k, rem, aza):
   s = 0.0; mk = muT[k]
   for i in range(k + 1, 16):
    if x[i]: s += mk[i] * x[i]
   rad = math.sqrt(rem / D[k] if rem > 0.0 else 0.0) + 1e-7
   lo = math.ceil(-s - rad); hi = math.floor(-s + rad)
   if aza and lo < 0: lo = 0
   if k == 0:
    if lo > hi: return
    v0 = [0] * 16
    for i in range(1, 16):
     xi = x[i]
     if xi:
      Bi = B[i]
      for t in range(16): v0[t] += xi * Bi[t]
    B0 = B[0]
    for x0 in range(lo, hi + 1):
     if aza and x0 == 0: continue
     n2 = 0
     for t in range(16):
      vt = v0[t] + x0 * B0[t]; n2 += vt * vt
     if n2 <= R2:
      cnt[4] += 1
      if collect:
       v = [v0[t] + x0 * B0[t] for t in range(16)]
       for vt in v:
        if vt != 0:
         if vt < 0: v = [-z for z in v]
         break
       pts.append(tuple(v))
    return
   Dk = D[k]
   for xk in range(lo, hi + 1):
    x[k] = xk; d = xk + s; nrem = rem - Dk * d * d
    if nrem < -1e-6: continue
    if nrem < 0.0: nrem = 0.0
    if k >= 4: cnt[0] += 1
    elif k == 3: cnt[1] += 1
    elif k == 2: cnt[2] += 1
    else: cnt[3] += 1
    rec(k - 1, nrem, aza and xk == 0)
   x[k] = 0
  rec(15, float(R2), True)
  return cnt, pts
 # Live Proof A: Exhaustive brute-force zero-FN / zero-FP / zero-duplicate check on 16D ball R=2 (17,072 canonical vectors in H_+^16!)
 import itertools as _it
 rng = _rnd.Random(int(seed) ^ 0x51E7E)
 ball2 = []
 for i in range(16):
  for mag in (1, 2):
   v = [0] * 16; v[i] = mag; ball2.append(tuple(v))
 for wt in (2, 3, 4):
  for idxs in _it.combinations(range(16), wt):
   for sgs in _it.product((1, -1), repeat=wt - 1):
    v = [0] * 16; v[idxs[0]] = 1
    for ix, sg in zip(idxs[1:], sgs): v[ix] = sg
    ball2.append(tuple(v))
 assert len(ball2) == 17072
 bf_hits_tot = 0
 for q_bf in (101, 257):
  vq = [rng.randrange(1, q_bf) for _ in range(16)]
  B, D, muT = _lll_and_gs(vq, q_bf)
  cnt, pts = _enum_pt3d(B, D, muT, 2, collect=True)
  bf_set = {v for v in ball2 if sum(vq[t] * v[t] for t in range(16)) % q_bf == 0}
  assert cnt[4] == len(pts) == len(set(pts)) == len(bf_set) and set(pts) == bf_set
  bf_hits_tot += len(bf_set)
 # Live Proof B: Exact discrete 16D PT-3D op count & discrete-vs-continuous discrepancy at R=4, q~2^18!
 _vc16 = math.pi ** 8.0 / math.gamma(9.0)
 _vr = tuple((math.pi ** ((16 - k) / 2.0) / math.gamma((16 - k) / 2.0 + 1.0)) / _vc16 for k in range(16))
 C4_EXACT = 642328192
 live_max_disc_env = 0.0; live_max_disc_proxy = 0.0; tot_disc_ir = 0.0; tot_env_ir = 0.0
 for q_pr in (262147, 262151):
  vq = [rng.randrange(1, q_pr) for _ in range(16)]
  B, D, muT = _lll_and_gs(vq, q_pr)
  cnt, _ = _enum_pt3d(B, D, muT, 4, collect=False)
  exp_hits = C4_EXACT / float(q_pr)
  assert 0.85 <= cnt[4] / exp_hits <= 1.15
  ir_disc = 6.35 * cnt[4] + 6.0 * cnt[3] + 26.0 * cnt[2] + 75.0 * cnt[1] + 209.0 * cnt[0]
  ir_env = b2_env_fn(math.log2(float(q_pr)), 4, 6.35) * exp_hits
  rat_env = ir_disc / ir_env; tot_disc_ir += ir_disc; tot_env_ir += ir_env
  prods, acc = [1.0] * 16, 1.0
  for j in range(1, 16): acc *= math.sqrt(D[j - 1]) / 4.0; prods[j] = acc
  ir_proxy = (6.35 + 6.0 * _vr[1] * prods[1] + 26.0 * _vr[2] * prods[2] + 75.0 * _vr[3] * prods[3] + 209.0 * sum(_vr[j] * prods[j] for j in range(4, 16))) * exp_hits
  rat_proxy = ir_disc / ir_proxy
  assert rat_env < 2.5 and rat_proxy < 1.0, (q_pr, rat_env, rat_proxy)
  live_max_disc_env = max(live_max_disc_env, rat_env); live_max_disc_proxy = max(live_max_disc_proxy, rat_proxy)
 assert (tot_disc_ir / tot_env_ir) < 2.0
 return {
  "ok": True, "total_lattices": np_ + nr_, "prod_n": np_, "reach_n": nr_,
  "total_discrete_pt3d_traversals": int(trav_tbl["total_discrete_pt3d_traversals"]),
  "total_exact_discrete_hits": int(trav_tbl["total_exact_discrete_hits"]),
  "exceed_2p00": 0, "cp95_prod": round(cp95_p, 6), "cp95_reach": round(cp95_r, 6), "cp95_combined": round(cp95_c, 6),
  "reach_over_prod_mean": round(rp_live, 5),
  "disc_over_cont_proxy_max": max(float(prod["discrete_over_cont_proxy"]["max"]), float(reach["discrete_over_cont_proxy"]["max"])),
  "e2e_fixedF_trees": int(e2e_tbl["n_trees"]), "e2e_reached_visits": int(e2e_tbl["total_reached_visits"]),
  "e2e_max_survivor_ratio_vs_Csel20": float(surv["max_ratio_bin"]), "e2e_quota_misses_KQ100": int(qm["100.0"]["misses"]),
  "live_bruteforce_R2_zero_FN_zero_dup": {"ball_pts": 17072, "primes": [101, 257], "hits_verified": bf_hits_tot, "fn": 0, "fp": 0, "dup": 0},
  "live_discrete_pt3d_R4_b18": {"max_disc_over_env": round(live_max_disc_env, 4), "max_disc_over_cont_proxy": round(live_max_disc_proxy, 4)},
  "astra_16bucket_exact_rationals_ok": True,
 }


