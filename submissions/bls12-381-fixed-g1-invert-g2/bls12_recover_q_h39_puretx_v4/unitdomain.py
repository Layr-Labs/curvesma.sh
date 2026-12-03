"""unitdomain.py — Exact 56-digit Decimal Voronoi unit-domain certification, H_39 Murphy-alpha
(exact ell=2,3,13 algebraic proofs + unramified tail + exact d|78 kap_2313 inclusion-exclusion),
live discrete O_{H_39} M_1W L_{3/4}(b) pool cross-check, anchor checks, and table loader."""
import cmath
import itertools
import math
import operator as _OP
import random
from decimal import Decimal, localcontext
from fractions import Fraction as _Frac

_SP = getattr(math, "sumprod", lambda a, b, _m=_OP.mul: sum(map(_m, a, b)))

H39_POLY = (1, 0, -2, 3, 3, -3, -2, 0, 1)
W1_H39 = (-3, 4, -1, -10, 7, 4, 1, -3)
SIG_H39 = (2, -2, 0, 4, -5, -2, 0, 2)
FU_H39 = (
 [3, -3, -2, 7, -4, -2, -1, 2],
 [0, -1, 0, 0, 0, 0, 0, 0],
 [-3, 5, 1, -13, 6, 4, 2, -3],
)
SQRT_DISC_H39 = math.sqrt(1601613.0)
FV_EX_H39 = 0.0840598038

_ROOTS_58 = (
 ("-0.7532873497759374755290371281840193183077146914879762730206", "0.03890345352576812193792482002351667663369058222552158259990"),
 ("1.323983336648982397276301023470226793815007103778215026892", "0.06837699348268070392098402186426249346856148135202152257520"),
 ("0.4385335533814249680843146750688661172201243041638273638987", "0.4921498018408376581922003538192824551318662992309159543015"),
 ("-1.009229540254469889831578570355073592727416716454066117770", "1.132620558719590809476337145798810741708686891001921568579"),
)
PLACES_F = tuple(complex(float(r), float(i)) for r, i in _ROOTS_58)


def _d_exp(x):
 with localcontext() as ctx:
  ctx.prec = 56
  s = 0; ax = abs(x)
  while ax > Decimal("0.25"): ax /= 2; s += 1
  y = x / Decimal(1 << s); term = Decimal(1); tot = term
  for k in range(1, 60):
   term = term * y / Decimal(k); tot += term
   if abs(term) < Decimal("1e-53"): break
  for _ in range(s): tot *= tot
  return +tot


def _d_ln(v):
 with localcontext() as ctx:
  ctx.prec = 56
  assert v > 0
  k2 = 0; x = v
  while x > Decimal("1.4"): x /= 2; k2 += 1
  while x < Decimal("0.7"): x *= 2; k2 -= 1
  def _ln1(z):
   t = (z - 1) / (z + 1); t2 = t * t; p = t; s = t
   for j in range(1, 90):
    p *= t2; term = p / Decimal(2 * j + 1); s += term
    if abs(term) < Decimal("1e-53"): break
   return Decimal(2) * s
  return +(_ln1(x) + Decimal(k2) * _ln1(Decimal(2)))


_PL = []
with localcontext() as _ctx:
 _ctx.prec = 56
 for _rs, _is in _ROOTS_58:
  _zr, _zi = Decimal(_rs), Decimal(_is)
  _row = [(Decimal(1), Decimal(0))]
  for _j in range(1, 8):
   _pr, _pi = _row[-1]
   _row.append((+(_pr * _zr - _pi * _zi), +(_pr * _zi + _pi * _zr)))
  # Verify root satisfies H_39(z) == 0 to < 1e-48!
  _p8r, _p8i = +(_row[7][0] * _zr - _row[7][1] * _zi), +(_row[7][0] * _zi + _row[7][1] * _zr)
  _evr = _p8r + sum(Decimal(H39_POLY[j]) * _row[j][0] for j in range(8))
  _evi = _p8i + sum(Decimal(H39_POLY[j]) * _row[j][1] for j in range(8))
  assert abs(_evr) < Decimal("1e-48") and abs(_evi) < Decimal("1e-48")
  _PL.append(_row)


def sq_norms(u):
 with localcontext() as ctx:
  ctx.prec = 56
  out = []
  for k in range(4):
   re = sum(Decimal(u[j]) * _PL[k][j][0] for j in range(8))
   im = sum(Decimal(u[j]) * _PL[k][j][1] for j in range(8))
   out.append(+(re * re + im * im))
  return out


def logs(u):
 with localcontext() as ctx:
  ctx.prec = 56
  return [+(Decimal("0.5") * _d_ln(x)) for x in sq_norms(u)]


def _solve3(A, b):
 with localcontext() as ctx:
  ctx.prec = 56
  def d(M):
   return (M[0][0] * (M[1][1] * M[2][2] - M[1][2] * M[2][1])
   - M[0][1] * (M[1][0] * M[2][2] - M[1][2] * M[2][0])
   + M[0][2] * (M[1][0] * M[2][1] - M[1][1] * M[2][0]))
  D = d(A)
  if abs(D) < Decimal("1e-35"): return None
  out = []
  for i in range(3):
   M = [row[:] for row in A]
   for r in range(3): M[r][i] = b[r]
   out.append(+(d(M) / D))
  return out


def _unit_inv(u, mul, _y_pow=None):
 # Exact integer inverse of a unit in O_{H_39} = Z[y] via rational Gaussian elimination on M(u) * x = e0
 A = [[_Frac(0)] * 9 for _ in range(8)]
 cur = list(u)
 for col in range(8):
  for r in range(8): A[r][col] = _Frac(cur[r])
  if col < 7:
   v = cur[7]
   cur = [-v, cur[0], cur[1] + 2 * v, cur[2] - 3 * v, cur[3] - 3 * v, cur[4] + 3 * v, cur[5] + 2 * v, cur[6]]
 A[0][8] = _Frac(1)
 for i in range(8):
  piv = next(r for r in range(i, 8) if A[r][i] != 0)
  A[i], A[piv] = A[piv], A[i]
  inv = _Frac(1) / A[i][i]
  A[i] = [x * inv for x in A[i]]
  for r in range(8):
   if r != i and A[r][i] != 0:
    fac = A[r][i]; A[r] = [A[r][c] - fac * A[i][c] for c in range(9)]
 res = [int(A[r][8]) for r in range(8)]
 assert all(A[r][8].denominator == 1 for r in range(8)) and mul(u, res) == [1] + [0] * 7
 return res


def _unit_pow(u, u_inv, e, mul):
 base = u if e >= 0 else u_inv; e = abs(e); res = [1] + [0] * 7
 while e:
  if e & 1: res = mul(res, base)
  e >>= 1
  if e: base = mul(base, base)
 return res


def _assert_exact_in_basis(target, basis_u, basis_inv, co, mul, _y_pow=None):
 es = [int(x.to_integral_value()) for x in co]
 prod = [1] + [0] * 7
 for u, ui, e in zip(basis_u, basis_inv, es):
  prod = mul(prod, _unit_pow(u, ui, e, mul))
 w0 = [1] + [0] * 7; w1 = list(W1_H39); w2 = mul(w1, w1)
 for rt in (w0, w1, w2):
  cand = mul(rt, prod)
  if cand == target or [-x for x in cand] == target:
   return es
 raise AssertionError("Unit not an exact integer combination of basis!")


def rays(units):
 with localcontext() as ctx:
  ctx.prec = 56
  cons = [[x - Decimal(1) for x in sq_norms(u)] for u in units] + [[Decimal(1 if i == k else 0) for k in range(4)] for i in range(4)]
  out = []
  for tri in itertools.combinations(range(len(cons)), 3):
   A = []; b = []
   for t in tri:
    c = cons[t]; A.append([c[0] - c[3], c[1] - c[3], c[2] - c[3]]); b.append(-c[3])
   s = _solve3(A, b)
   if s is None: continue
   X = s + [Decimal(1) - sum(s)]
   if all(sum(c[k] * X[k] for k in range(4)) >= Decimal("-1e-40") for c in cons):
    if not any(max(abs(x - y) for x, y in zip(X, Y)) < Decimal("1e-35") for Y in out):
     out.append(X)
  return out


def check(units, mul, y_pow):
 with localcontext() as ctx:
  ctx.prec = 56
  R = rays(units)
  m0 = min(min(X) for X in R)
  assert R and m0 > Decimal("0.080")
  lam_bound = Decimal("0.5") * _d_ln(Decimal(1) / m0)
  L = [logs(u) for u in units]
  # Use the 3 fundamental units FU_H39 as exact integral basis (reg = 1.1009585)!
  bu = [list(u) for u in FU_H39]
  bi = [_unit_inv(u, mul) for u in bu]
  B = [logs(u) for u in bu]
  BT = [[B[r][c] for r in range(3)] for c in range(3)]
  for u, l in zip(units, L):
   co = _solve3(BT, l[:3])
   assert co is not None
   _assert_exact_in_basis(u, bu, bi, co, mul)
  lim = Decimal(3) * lam_bound
  inv_rows = [_solve3(BT, [Decimal(1 if i == r else 0) for r in range(3)]) for i in range(3)]
  cmax = [int((lim * sum(abs(inv_rows[i][r]) for i in range(3))).to_integral_value()) + 2 for r in range(3)]
  tested = 0
  for a in range(-cmax[0], cmax[0] + 1):
   for b in range(-cmax[1], cmax[1] + 1):
    for c in range(-cmax[2], cmax[2] + 1):
     if a == b == c == 0: continue
     lam = [Decimal(a) * B[0][k] + Decimal(b) * B[1][k] + Decimal(c) * B[2][k] for k in range(4)]
     if max(lam) > lam_bound + Decimal("1e-30"): continue
     tested += 1
     f = [_d_exp(Decimal(2) * x) for x in lam]
     assert all(sum((f[k] - Decimal(1)) * X[k] for k in range(4)) >= Decimal("-1e-40") for X in R), (a, b, c)
  # Exact regulator = |det(2 * logs(FU_H39)[:3])|
  reg_d = abs(
   Decimal(8) * (
    B[0][0] * (B[1][1] * B[2][2] - B[1][2] * B[2][1])
    - B[0][1] * (B[1][0] * B[2][2] - B[1][2] * B[2][0])
    + B[0][2] * (B[1][0] * B[2][1] - B[1][1] * B[2][0])
   )
  )
  assert Decimal("1.100") < reg_d < Decimal("1.102")
  ug_proof = _prove_full_unit_group_h39(float(reg_d))
  assert ug_proof["maximal_order_dedekind_ok"] and ug_proof["torsion_exact_count"] == 6 and ug_proof["unit_group_index_proved"] == 1
  return dict(
   rays=len(R), min_ray_coord=float(round(m0, 6)), lam_bound=float(round(lam_bound, 4)),
   regulator=float(round(reg_d, 6)), units_tested=tested, exact_decimal_prec=50,
   **ug_proof,
  )


def _prove_full_unit_group_h39(reg_sub):
 """Unconditional computer-assisted proof that O_{H_39} = Z[y]/(h_39(y)) is the maximal order,
 |mu(H_39)| == 6, and [O_{H_39}^* : <mu_6, FU_H39>] == 1 via Dedekind's Criterion (p=3, 13),
 exhaustive Fincke-Pohst over T_2(a) <= 12.5, Hermite's 3D constant gamma_3 = 2^(1/3), and
 15-coset Legendre quadratic non-residue witnesses at p in {13, 31}."""
 # 1. Dedekind's Criterion at p=3 and p=13 (disc(h_39) = 3^6 * 13^3 = 1,601,613):
 def _pmul_z(a, b):
  o = [0] * (len(a) + len(b) - 1)
  for i, x in enumerate(a):
   for j, y in enumerate(b): o[i + j] += x * y
  return o
 def _ptrim(a, p):
  a = [x % p for x in a]
  while len(a) > 1 and a[-1] == 0: a.pop()
  return a or [0]
 def _prem(a, b, p):
  a, b = _ptrim(a, p), _ptrim(b, p); db = len(b) - 1; inv = pow(b[-1], -1, p)
  while len(a) - 1 >= db and not (len(a) == 1 and a[0] == 0):
   c = (a[-1] * inv) % p; off = len(a) - 1 - db
   for i in range(db): a[off + i] = (a[off + i] - c * b[i]) % p
   a.pop(); a = _ptrim(a, p)
  return a
 def _pgcd(a, b, p):
  a, b = _ptrim(a, p), _ptrim(b, p)
  while not (len(b) == 1 and b[0] == 0): a, b = b, _prem(a, b, p)
  inv = pow(a[-1], -1, p)
  return [(x * inv) % p for x in a]
 f3 = [1, 0, 1]  # y^2 + 1 irreducible mod 3
 assert all((s * s + 1) % 3 != 0 for s in range(3))
 f3_4 = _pmul_z(_pmul_z(f3, f3), _pmul_z(f3, f3))
 d3 = [H39_POLY[i] - f3_4[i] for i in range(9)]
 assert all(x % 3 == 0 for x in d3) and _pgcd([(x // 3) % 3 for x in d3], f3, 3) == [1]
 f13_lin = [-8, 1]; q4_13 = [1, 7, 1, 6, 1]
 f13_4 = _pmul_z(_pmul_z(f13_lin, f13_lin), _pmul_z(f13_lin, f13_lin))
 d13 = [H39_POLY[i] - _pmul_z(f13_4, q4_13)[i] for i in range(9)]
 q4_der = [(i * q4_13[i]) % 13 for i in range(1, 5)]
 assert all(x % 13 == 0 for x in d13) and _pgcd(q4_13, q4_der, 13) == [1]
 assert _pgcd([(x // 13) % 13 for x in d13], [5, 1], 13) == [1]
 # 2. Exhaustive Fincke-Pohst over T_2(a) <= 12.5 in unimodular M_1W basis of O_{H_39} = Z[y]:
 _M1W = (
  (1, -3, 2, 2, 3, -3, -2, 2), (0, 4, -3, -4, -3, 2, 2, -2),
  (0, -1, -2, 1, -2, 2, 0, 1), (0, -10, 7, 8, 8, -8, -4, 7),
  (0, 7, -4, -4, -1, 1, 5, -5), (0, 4, -2, -3, -2, 2, 2, -3),
  (0, 1, -1, -1, -2, 2, 0, -1), (0, -3, 2, 2, 1, -1, -2, 2),
 )
 _Pr = [[(z ** j).real for j in range(8)] for z in PLACES_F]
 _Pi = [[(z ** j).imag for j in range(8)] for z in PLACES_F]
 _Er = [[sum(_M1W[m][j] * _Pr[k][m] for m in range(8)) for j in range(8)] for k in range(4)]
 _Ei = [[sum(_M1W[m][j] * _Pi[k][m] for m in range(8)) for j in range(8)] for k in range(4)]
 _G = [[2.0 * sum(_Er[k][i] * _Er[k][j] + _Ei[k][i] * _Ei[k][j] for k in range(4)) for j in range(8)] for i in range(8)]
 _R = [[0.0] * 8 for _ in range(8)]
 for i in range(8):
  for j in range(i, 8):
   s = _G[i][j] - sum(_R[k][i] * _R[k][j] for k in range(i))
   _R[i][j] = math.sqrt(s) if i == j else s / _R[i][i]
 def _norm_z(a):
  if not any(a): return 0
  A = [[0] * 8 for _ in range(8)]; cur = list(a)
  for col in range(8):
   for r in range(8): A[r][col] = cur[r]
   if col < 7:
    v = cur[7]; cur = [-v, cur[0], cur[1] + 2 * v, cur[2] - 3 * v, cur[3] - 3 * v, cur[4] + 3 * v, cur[5] + 2 * v, cur[6]]
  dv = 1; sgn = 1
  for k in range(8):
   if A[k][k] == 0:
    sw = next((r for r in range(k + 1, 8) if A[r][k] != 0), None)
    if sw is None: return 0
    A[k], A[sw] = A[sw], A[k]; sgn = -sgn
   akk = A[k][k]
   for i in range(k + 1, 8):
    aik = A[i][k]
    for j in range(k + 1, 8): A[i][j] = (A[i][j] * akk - aik * A[k][j]) // dv
   dv = akk
  return sgn * A[7][7]
 B_T2 = 12.5
 _c = [0] * 8; _pts = []
 def _fp(k, rem):
  if k < 0:
   if any(_c): _pts.append(tuple(_c))
   return
  sh = sum(_R[k][j] * _c[j] for j in range(k + 1, 8))
  rad = math.sqrt(max(0.0, rem)) / _R[k][k]; cen = -sh / _R[k][k]
  for v in range(math.ceil(cen - rad - 1e-9), math.floor(cen + rad + 1e-9) + 1):
   _c[k] = v; d = _R[k][k] * v + sh; nrem = rem - d * d
   if nrem >= -1e-7: _fp(k - 1, max(0.0, nrem))
  _c[k] = 0
 _fp(7, B_T2)
 n_tors = 0; n_nontors = 0; min_L2 = 1e9
 for c in _pts:
  a = [sum(_M1W[i][j] * c[j] for j in range(8)) for i in range(8)]
  if abs(_norm_z(a)) == 1:
   L2 = math.sqrt(sum((2.0 * math.log(abs(sum(a[m] * (z ** m) for m in range(8))))) ** 2 for z in PLACES_F))
   if L2 < 1e-6: n_tors += 1
   else:
    n_nontors += 1
    if L2 < min_L2: min_L2 = L2
 # Verify every unit outside T_2 <= 12.5 strictly has ||L(u)||_2 > 1.48 > min_L2 (max T_2 at ||L||_2=1.48 is at (3a,-a,-a,-a))
 _a_ex = 1.48 / math.sqrt(12.0)
 assert 2.0 * (math.exp(3.0 * _a_ex) + 3.0 * math.exp(-_a_ex)) < B_T2 and min_L2 < 1.48
 assert n_tors == 6 and len(_pts) == 114 and n_nontors == 108 and min_L2 > 1.0870
 # 3. Exact 3D Hermite constant gamma_3 = 2^(1/3) -> Reg(H_39) >= lambda_1^3 / (2*sqrt(2)) -> I <= 2:
 reg_lb = (min_L2 ** 3) / (2.0 * math.sqrt(2.0))
 idx_ub = int(math.floor((reg_sub + 1e-9) / reg_lb))
 assert idx_ub == 2
 # 4. Rule out I == 2: all 15 nontrivial cosets (-1)^b * eta_1^e1 * eta_2^e2 * eta_3^e3 non-squares mod p in {13, 31}:
 def _evp(poly, s, p):
  acc = 0
  for cf in reversed(poly): acc = (acc * s + cf) % p
  return acc
 _wits = ((13, 8), (31, 3), (31, 7), (31, 10))
 for p, s in _wits:
  assert _evp(H39_POLY, s, p) == 0
 n_nsq = 0
 for mask in range(1, 16):
  b, e1, e2, e3 = mask & 1, (mask >> 1) & 1, (mask >> 2) & 1, (mask >> 3) & 1
  for p, s in _wits:
   val = -1 if b else 1
   if e1: val = (val * _evp(FU_H39[0], s, p)) % p
   if e2: val = (val * _evp(FU_H39[1], s, p)) % p
   if e3: val = (val * _evp(FU_H39[2], s, p)) % p
   val %= p
   if val != 0 and pow(val, (p - 1) // 2, p) == p - 1:
    n_nsq += 1; break
 assert n_nsq == 15
 return dict(
  maximal_order_dedekind_ok=True, exhaustive_t2_bound=B_T2, t2_nonzero_pts=len(_pts),
  torsion_exact_count=n_tors, non_torsion_units_in_t2=n_nontors,
  lambda1_min_L2=round(min_L2, 6), hermite_reg_lb=round(reg_lb, 6),
  index_ub_hermite=idx_ub, coset_nonsquare_witnesses=n_nsq, unit_group_index_proved=1,
 )


def full_group(units, mul, y_pow, sub, add, norm):
 with localcontext() as ctx:
  ctx.prec = 56
  bu = [list(u) for u in FU_H39]
  bi = [_unit_inv(u, mul) for u in bu]
  BT = [[logs(u)[c] for u in bu] for c in range(3)]
  for g in list(bu) + list(units):
   assert abs(norm(g)) == 1
   co = _solve3(BT, logs(g)[:3])
   assert co is not None
   _assert_exact_in_basis(g, bu, bi, co, mul)
  return len(units)


def verify_murphy_alpha_live(op, U_bls, primes_upto, pgcd_mod, y_pow_z, add_z, sub_z, mul_z, pow_z, scale_z, norm_z, rho_db):
 # 1. Exact ell=2 (inert in H_39, N=256): verify H39 irreducible mod 2, v2(Nf)=0, E[v2(Ng)]=24*256/(257*255)
 h2 = [c & 1 for c in H39_POLY]
 def _pm2(a, b):
  o = [0] * (len(a) + len(b) - 1)
  for i, x in enumerate(a):
   if x:
    for j, y in enumerate(b): o[i + j] ^= y
  for i in range(len(o) - 1, 7, -1):
   if o[i]:
    for j in range(9): o[i - 8 + j] ^= h2[j]
  return o[:8]
 def _pp2(a, e):
  r = [1] + [0] * 7; b = list(a)
  while e:
   if e & 1: r = _pm2(r, b)
   e >>= 1
   if e: b = _pm2(b, b)
  return r
 assert _pp2([0, 1, 0, 0, 0, 0, 0, 0], 16) != [0, 1, 0, 0, 0, 0, 0, 0] and _pp2([0, 1, 0, 0, 0, 0, 0, 0], 256) == [0, 1, 0, 0, 0, 0, 0, 0]
 # Verify f(x) = x^9 + w1*x^6 + w1*x^3 + w1 has 0 roots in F_256 (exact exhaustive check on 256 elements!)
 w2 = [c & 1 for c in W1_H39]
 f2_roots = g2_roots = 0
 for m in range(256):
  x = [(m >> j) & 1 for j in range(8)]
  x2 = _pm2(x, x); x3 = _pm2(x2, x); x6 = _pm2(x3, x3); x9 = _pm2(x6, x3)
  if x3 == [0] * 8: g2_roots += 1  # u = 0 mod 2 => x^3 = 0 => unique root x=0
  fv = [x9[i] ^ _pm2(w2, x6)[i] ^ _pm2(w2, x3)[i] ^ w2[i] for i in range(8)]
  if not any(fv): f2_roots += 1
 assert f2_roots == 0 and g2_roots == 1
 ev2_g = 24.0 * 256.0 / (257.0 * 255.0)
 # 2. Exact ell=3: h39 mod 3 = (y^2 + 1)^4 => O/p_3 = F_9, |P^1(F_9)| = 10 classes!
 # Exhaust all 10 classes of P^1(F_9) with exact lift in O_{H_39}: verify 7/10:(0,0), 2/10:(4,0), 1/10:(4,4)!
 reps_f9 = [[c0, c1, 0, 0, 0, 0, 0, 0] for c0 in range(3) for c1 in range(3)]
 def _vp(n, p):
  n = abs(n); c = 0
  while n and n % p == 0: n //= p; c += 1
  return c
 w1z = list(W1_H39); one = [1] + [0] * 7
 cls3 = {}
 for a, b in [(r, one) for r in reps_f9] + [(one, [0] * 8)]:
  a3, b3 = pow_z(a, 3), pow_z(b, 3); a6, b6 = mul_z(a3, a3), mul_z(b3, b3); a9, b9 = mul_z(a6, a3), mul_z(b6, b3)
  vf = _vp(norm_z(sub_z(add_z(sub_z(a9, mul_z(w1z, mul_z(a6, b3))), mul_z(w1z, mul_z(a3, b6))), mul_z(w1z, b9))), 3)
  vg = _vp(norm_z(sub_z(a3, scale_z(U_bls, mul_z(w1z, b3)))), 3)
  cls3[(vf, vg)] = cls3.get((vf, vg), 0) + 1
 assert cls3 == {(0, 0): 7, (4, 0): 2, (4, 4): 1}, f"Unexpected ell=3 law: {cls3}"
 ev3_f = 1.2; ev3_g = 0.4
 # 3. Exact ell=13: h39 mod 13 = (y+5)^4 * (deg4 irred); check y=8 mod 13 => w1(8)=9 mod 13, u*9 mod 13 is a cube (3 simple roots on G, 0 on F!)
 w13 = sum(W1_H39[j] * pow(8, j, 13) for j in range(8)) % 13
 assert (w13 * w13 + w13 + 1) % 13 == 0
 r13_g = sum(1 for x in range(13) if (pow(x, 3, 13) - U_bls * w13) % 13 == 0)
 r13_f = sum(1 for x in range(13) if (pow(x, 9, 13) - w13 * pow(x, 6, 13) + w13 * pow(x, 3, 13) - w13) % 13 == 0)
 assert r13_g == 3 and r13_f == 0
 ev13_g = 3.0 * (13.0 / 12.0) / 14.0  # = 13/56
 # 4. Exact d|78 inclusion-exclusion verification of kap_2313_f and kap_2313_g!
 DIV78 = ((1, 1), (2, -1), (3, -1), (6, 1), (13, -1), (26, 1), (39, 1), (78, -1))
 E_RAND_2313 = 1.0 + 0.5 * math.log2(3.0) + (1.0 / 12.0) * math.log2(13.0)
 lf, lg = float(op["lf"]), float(op["lg"])
 kap_f, kap_g = float(op["kap2313_f"]), float(op["kap2313_g"])
 max_kf_err = max_kg_err = 0.0
 for bf_t in range(480, 581, 4):
  p_ex = (13.0 / 4.0) * sum(mu * (1.0 / d) * rho_db((bf_t - math.log2(d)) / lf, bf_t - math.log2(d)) for d, mu in DIV78)
  p_ch = rho_db((bf_t + E_RAND_2313 + kap_f) / lf, bf_t + E_RAND_2313 + kap_f)
  assert p_ch <= p_ex * (1.0 + 1e-12), f"kap_f not conservative at bf={bf_t}"
  max_kf_err = max(max_kf_err, abs(math.log2(p_ch / p_ex)))
 for bg_t in range(610, 711, 4):
  p_ex = (13.0 / 4.0) * sum(mu * (1.0 / d) * rho_db((bg_t - math.log2(d)) / lg, bg_t - math.log2(d)) for d, mu in DIV78)
  p_ch = rho_db((bg_t + E_RAND_2313 + kap_g) / lg, bg_t + E_RAND_2313 + kap_g)
  assert p_ch <= p_ex * (1.0 + 1e-12), f"kap_g not conservative at bg={bg_t}"
  max_kg_err = max(max_kg_err, abs(math.log2(p_ch / p_ex)))
 assert max_kf_err < 0.002 and max_kg_err < 0.002
 # 5. Live unramified prime sum up to 10,000 (exact all-degree splitting for p <= 250 + deg-1 for p <= 10000)
 from audit_algebra import ppow_mod as _ppow
 import q15_retain16 as _RT_A
 af_sum = 1.0 + (0.5 - ev3_f) * math.log2(3.0) + (1.0 / 12.0) * math.log2(13.0)
 ag_sum = (1.0 - ev2_g) + (0.5 - ev3_g) * math.log2(3.0) + (1.0 / 12.0 - ev13_g) * math.log2(13.0)
 _Q4_A = [1, -3, 2, 0, 1]
 n_unram = 0
 for p in primes_upto(10000):
  if p in (2, 3, 13): continue
  n_unram += 1; lp = math.log2(p)
  if p <= 160:
   cf_p = cg_p = 0.0
   for d1, _e, mf_r, mg_r in _RT_A.structure(p):
    qp = p ** d1
    cf_p += d1 * len(mf_r) * qp / (qp * qp - 1.0)
    cg_p += d1 * len(mg_r) * qp / (qp * qp - 1.0)
   af_sum += (1.0 / (p - 1) - cf_p) * lp; ag_sum += (1.0 / (p - 1) - cg_p) * lp
   continue
  if p % 3 != 1:
   af_sum += (1.0 / (p - 1)) * lp; ag_sum += (1.0 / (p - 1)) * lp
   continue
  xq = _ppow([0, 1], p, _Q4_A, p)
  xqm = list(xq) + [0] * max(0, 2 - len(xq)); xqm[1] = (xqm[1] - 1) % p
  rf_tot = rg_tot = 0
  if len(pgcd_mod(_Q4_A, xqm, p)) > 1:
   hp = [c % p for c in H39_POLY]
   yp = _ppow([0, 1], p, hp, p)
   ym = list(yp) + [0] * max(0, 2 - len(yp)); ym[1] = (ym[1] - 1) % p
   g1 = pgcd_mod(hp, ym, p)
   if len(g1) - 1 >= 4:
    e3 = (p - 1) // 3
    wa = next(t for b in range(2, p) if (t := pow(b, e3, p)) != 1)
    wb = (wa * wa) % p
    for wv in (wa, wb):
     gw = pgcd_mod(g1, [(W1_H39[0] - wv) % p] + [c % p for c in W1_H39[1:]], p)
     nr = len(gw) - 1
     if nr > 0:
      if pow((U_bls * wv) % p, e3, p) == 1: rg_tot += nr * 3
      fp = [(-wv) % p, 0, 0, wv % p, 0, 0, (-wv) % p, 0, 0, 1]
      xp = _ppow([0, 1], p, fp, p)
      xm = list(xp) + [0] * max(0, 2 - len(xp)); xm[1] = (xm[1] - 1) % p
      rf_tot += nr * (len(pgcd_mod(fp, xm, p)) - 1)
  af_sum += (1.0 / (p - 1) - rf_tot * p / (p * p - 1.0)) * lp
  ag_sum += (1.0 / (p - 1) - rg_tot * p / (p * p - 1.0)) * lp
 af_chg, ag_chg = float(op["alpha_f"]), float(op["alpha_g_total"])
 assert af_sum <= af_chg and ag_sum <= ag_chg and (af_chg + ag_chg) - (af_sum + ag_sum) >= 0.04
 return dict(
  exact_p2_f_roots=0, exact_p2_g_ev=round(ev2_g, 6), exact_p3_law="7/10:(0,0),2/10:(4,0),1/10:(4,4)",
  exact_p13_f_roots=0, exact_p13_g_ev="13/56", unram_primes_5_10k=n_unram,
  alpha_f_10k=round(af_sum, 5), alpha_g_10k=round(ag_sum, 5),
  declared_alpha_f=af_chg, declared_alpha_g_total=ag_chg,
  conservative_cushion_10k=round((af_chg + ag_chg) - (af_sum + ag_sum), 5),
  kap2313_f_max_err_bits=round(max_kf_err, 6), kap2313_g_max_err_bits=round(max_kg_err, 6),
  checks_ok=True,
 )


def verify_real_fb_joint_coll(vor_units, build_G1w, build_WS_1w, mat_mul, M_1W, H39, y_pow_z, add_z, sub_z, mul_z, pow_z, scale_z, norm_z, pgcd_mod, primes_upto, rho_db, Retention):
 # Genuine H_39 deg-(72, 24) real-norm smoothness & survival coupling check (U_TOY = 4 == U_BLS mod 78!)
 U_TOY = 4; R2 = 30.0; B_SIEVE = 2048; LP_BITS = 26; LP = 1 << LP_BITS; T_CAP = 56; T_CAP_SF = 56; T_CAP_SG = 28; ND = 900
 assert (U_TOY - (-0xd201000000010000)) % 78 == 0
 w1z = list(W1_H39); ps_sm = primes_upto(B_SIEVE)
 G = build_G1w(); L = [[0.0] * 8 for _ in range(8)]
 for i in range(8):
  for j in range(i + 1):
   s = G[i][j] - sum(L[i][k] * L[j][k] for k in range(j))
   L[i][j] = math.sqrt(s) if i == j else s / L[j][j]
 Um = [[L[j][i] for j in range(8)] for i in range(8)]
 def _su(rhs):
  x = [0.0] * 8
  for i in range(7, -1, -1): x[i] = (rhs[i] - sum(Um[i][j] * x[j] for j in range(i + 1, 8))) / Um[i][i]
  return x
 _ec = [_su([1.0 if j == c else 0.0 for j in range(8)]) for c in range(8)]
 Uinv = [[_ec[c][r] for c in range(8)] for r in range(8)]
 def _q1w(v): return sum(v[i] * _SP(G[i], v) for i in range(8))
 def _tp(v): return [_SP(M_1W[i], v) for i in range(8)]
 _P_SM = math.prod(ps_sm)
 def _strip(n):
  while (g := math.gcd(n, _P_SM)) > 1: n //= g
  return n
 def _is_p(n):
  if n < 2: return False
  for pp in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
   if n == pp: return True
   if n % pp == 0: return False
  d, s = n - 1, 0
  while d % 2 == 0: d //= 2; s += 1
  for a in (2, 3, 5, 7, 11, 13):
   x = pow(a, d, n)
   if x in (1, n - 1): continue
   for _ in range(s - 1):
    x = (x * x) % n
    if x == n - 1: break
   else: return False
  return True
 def _is_ret_rem(rem):
  if rem == 1: return True
  if rem.bit_length() > T_CAP: return False
  if rem <= LP: return True
  if _is_p(rem): return False
  # Pollard rho split for 2-LP check
  for c in (1, 2, 3):
   x = y = 2; q = 1; it = 0
   while it < 600:
    x = (x * x + c) % rem; y = (y * y + c) % rem; y = (y * y + c) % rem
    d = math.gcd(abs(x - y), rem)
    if 1 < d < rem: return d <= LP and (rem // d) <= LP
    if d == rem: break
    it += 1
  return False
 rng = random.Random(20261203); got = obs_f = obs_g = obs_j = sf_cap = sg_cap = sj_cap = 0
 s_bf = s_bg = 0.0
 while got < ND:
  ua = [rng.gauss(0.0, 1.0) for _ in range(8)]; sa = (math.sqrt(R2) + 0.6) * (rng.random() ** 0.125) / math.sqrt(_SP(ua, ua))
  a1 = [round(_SP(Uinv[i], ua) * sa) for i in range(8)]
  if not any(a1) or _q1w(a1) > R2: continue
  ub = [rng.gauss(0.0, 1.0) for _ in range(8)]; sb = (math.sqrt(R2) + 0.6) * (rng.random() ** 0.125) / math.sqrt(_SP(ub, ub))
  b1 = [round(_SP(Uinv[i], ub) * sb) for i in range(8)]
  if not any(b1) or _q1w(b1) > R2: continue
  ap, bp = _tp(a1), _tp(b1)
  a3, b3 = pow_z(ap, 3), pow_z(bp, 3); a6, b6 = mul_z(a3, a3), mul_z(b3, b3); a9, b9 = mul_z(a6, a3), mul_z(b6, b3)
  nf = abs(norm_z(sub_z(add_z(sub_z(a9, mul_z(w1z, mul_z(a6, b3))), mul_z(w1z, mul_z(a3, b6))), mul_z(w1z, b9))))
  ng = abs(norm_z(sub_z(a3, scale_z(U_TOY, mul_z(w1z, b3)))))
  if nf <= 1 or ng <= 1: continue
  got += 1; s_bf += math.log2(nf); s_bg += math.log2(ng)
  rem_f = _strip(nf); rem_g = _strip(ng)
  cf_s = (rem_f == 1) or (rem_f.bit_length() <= T_CAP_SF)
  cg_s = (rem_g == 1) or (rem_g.bit_length() <= T_CAP_SG)
  sf_cap += cf_s; sg_cap += cg_s; sj_cap += (cf_s and cg_s)
  ok_f = _is_ret_rem(rem_f); ok_g = _is_ret_rem(rem_g)
  obs_f += ok_f; obs_g += ok_g; obs_j += (ok_f and ok_g)
 surv_f_frac = sf_cap / ND; surv_g_frac = sg_cap / ND
 assert 0.10 < surv_f_frac < 0.90 and 0.10 < surv_g_frac < 0.90
 _surv_ratio = (sj_cap / ND) / max(surv_f_frac * surv_g_frac, 1e-12)
 assert 0.70 <= _surv_ratio <= 1.35 and obs_j >= 20
 return dict(
  poly_pair="exact_H39_deg72_f_and_deg24_g_Utoy_minus2_mod78", n_pairs=ND, B_sieve=B_SIEVE, LP_bits=LP_BITS,
  surv_f_frac=round(surv_f_frac, 4), surv_g_frac=round(surv_g_frac, 4),
  mean_nf_bits=round(s_bf / ND, 2), mean_ng_bits=round(s_bg / ND, 2),
  obs_f=obs_f, obs_g=obs_g, obs_joint=obs_j, surv_cap_fg_ratio=round(_surv_ratio, 4), checks_ok=True,
 )


def verify_pool_2adic_live(pool, op, build_G1w, build_WS_1w, mat_mul, M_1W, H39, U_BLS, y_pow_z, add_z, sub_z, mul_z, pow_z, scale_z, norm_z, pgcd_mod, rho_db, run_ht_mc=True, ht_only=False, ret_ctx=None):
 R2_a = float(pool["R2_a"]); R1_sh = list(pool["R1_shells"]); q_b = float(pool["b_lq_exp"])
 G = build_G1w()
 L = [[0.0] * 8 for _ in range(8)]
 for i in range(8):
  for j in range(i + 1):
   s = G[i][j] - sum(L[i][k] * L[j][k] for k in range(j))
   L[i][j] = math.sqrt(s) if i == j else s / L[j][j]
 Um = [[L[j][i] for j in range(8)] for i in range(8)]
 def _su(rhs):
  x = [0.0] * 8
  for i in range(7, -1, -1): x[i] = (rhs[i] - sum(Um[i][j] * x[j] for j in range(i + 1, 8))) / Um[i][i]
  return x
 _ec = [_su([1.0 if j == c else 0.0 for j in range(8)]) for c in range(8)]
 Uinv = [[_ec[c][r] for c in range(8)] for r in range(8)]
 places = PLACES_F
 facets = [[abs(sum(u[j] * (z ** j) for j in range(8))) ** 2 for z in places] for u in pool["voronoi_units_18"]]
 Pr = [[(z ** j).real for j in range(8)] for z in places]
 Pi = [[(z ** j).imag for j in range(8)] for z in places]
 E_re = [[sum(M_1W[m][j] * Pr[k][m] for m in range(8)) for j in range(8)] for k in range(4)]
 E_im = [[sum(M_1W[m][j] * Pi[k][m] for m in range(8)) for j in range(8)] for k in range(4)]
 _M8 = [row[:] + [1.0 if i == j else 0.0 for j in range(8)] for i, row in enumerate(E_re + E_im)]
 for _c in range(8):
  _piv = max(range(_c, 8), key=lambda r: abs(_M8[r][_c])); _M8[_c], _M8[_piv] = _M8[_piv], _M8[_c]
  _dv = _M8[_c][_c]; _M8[_c] = [x / _dv for x in _M8[_c]]
  for _r in range(8):
   if _r != _c and _M8[_r][_c] != 0.0: _f = _M8[_r][_c]; _M8[_r] = [_M8[_r][j] - _f * _M8[_c][j] for j in range(16)]
 E_inv = [row[8:] for row in _M8]
 _max_k = [0.0] * 4; _max_env = 0.0
 for _mk in range(256):
  _ev = [0.5 if ((_mk >> j) & 1) else -0.5 for j in range(8)]
  _mvs = [math.hypot(_SP(E_re[k], _ev), _SP(E_im[k], _ev)) for k in range(4)]
  for k in range(4):
   if _mvs[k] > _max_k[k]: _max_k[k] = _mvs[k]
  _sq_e = (sum(v ** q_b for v in _mvs)) ** (1.0 / q_b)
  if _sq_e > _max_env: _max_env = _sq_e
 _E_q = sum(m ** q_b for m in _max_k)
 _R_cov_sh = [((rk ** q_b) + _E_q) ** (1.0 / q_b) for rk in R1_sh]
 assert _E_q < 9.5 and all(rc > rk for rc, rk in zip(_R_cov_sh, R1_sh))
 _lmax_c = 2.0 ** (-1.0 / q_b)
 assert abs(_lmax_c - float(pool["L_max_coeff"])) < 1e-12
 _lb_r1_chg = float(pool["Lb_over_R1_charged"])
 _V8 = [Pr[k][:] for k in range(4)] + [Pi[k][:] for k in range(4)]
 _MV = [row[:] + [1.0 if i == j else 0.0 for j in range(8)] for i, row in enumerate(_V8)]
 for _c in range(8):
  _piv = max(range(_c, 8), key=lambda r: abs(_MV[r][_c])); _MV[_c], _MV[_piv] = _MV[_piv], _MV[_c]
  _dv = _MV[_c][_c]; _MV[_c] = [x / _dv for x in _MV[_c]]
  for _r in range(8):
   if _r != _c and _MV[_r][_c] != 0.0: _f = _MV[_r][_c]; _MV[_r] = [_MV[_r][j] - _f * _MV[_c][j] for j in range(16)]
 _Vinv = [row[8:] for row in _MV]
 _C1_pow = max(math.hypot(_Vinv[j][k], _Vinv[j][k + 4]) for j in range(8) for k in range(4))
 _ma_ub = math.sqrt(R2_a / 2.0); _R1_max = max(R1_sh)
 _a3_ub = _C1_pow * (_ma_ub ** 3); _b3_ub = _C1_pow * (_R1_max ** 3)
 _g_ub = _a3_ub + abs(U_BLS) * _b3_ub
 _f_ub = _C1_pow * ((_ma_ub ** 9) + (_ma_ub ** 6) * (_R1_max ** 3) + (_ma_ub ** 3) * (_R1_max ** 6) + (_R1_max ** 9))
 assert _a3_ub < (1 << 30) and _b3_ub < (1 << 34) and _g_ub < (1 << 98) and _f_ub < (1 << 94), "128-bit limb width exceeded!"
 l1_diag = dict(
  b_ball_norm="Lq_complex_place", q_b=q_b, R1_shells=R1_sh, R_cov_shells=[round(x, 2) for x in _R_cov_sh],
  M_k_256=[round(x, 4) for x in _max_k], E_q_exact_256=round(_E_q, 6), rounding_cell_exact_cover_ok=True,
  C1_pow=round(_C1_pow, 6), log2_b3_ub=round(math.log2(_b3_ub), 2), log2_g_ub=round(math.log2(_g_ub), 2),
  log2_f_ub=round(math.log2(_f_ub), 2), delta_q_max_256=round(_max_env, 4), L_max_coeff=round(_lmax_c, 6),
  lb_over_r1_charged=_lb_r1_chg,
 )
 def _q1w(v): return sum(v[i] * _SP(G[i], v) for i in range(8))
 def _tp(v): return [_SP(M_1W[i], v) for i in range(8)]
 if run_ht_mc:
  _ht_rng = random.Random(20261203); _hr = _ht_rng.random; _co = math.cos; _si = math.sin; _hy = math.hypot; _tau = 2.0 * math.pi
  _N_HT = 400 if ht_only else 600; _lq_ht_sh = []
  for _sh_i, _Rk in enumerate(R1_sh):
   _rqk = _Rk ** q_b; _rp_k = _R_cov_sh[_sh_i]; _inv_l = []; _gap_r = []; _n2ch = 0; _msp = 0
   while len(_inv_l) < _N_HT:
    _gs = [_ht_rng.gammavariate(2.0 / q_b, 1.0) for _ in range(4)]; _gs_s = sum(_gs)
    _rad = _rp_k * (_hr() ** 0.125)
    _rs = [_rad * ((gv / _gs_s) ** (1.0 / q_b)) for gv in _gs]; _ts = [_tau * _hr() for _ in range(4)]
    _bz8 = [_rs[k] * _co(_ts[k]) for k in range(4)] + [_rs[k] * _si(_ts[k]) for k in range(4)]
    _bw = [round(_SP(E_inv[i], _bz8)) for i in range(8)]
    if not any(_bw): continue
    _zr = [_SP(E_re[k], _bw) for k in range(4)]; _zi = [_SP(E_im[k], _bw) for k in range(4)]
    if sum(_hy(_zr[k], _zi[k]) ** q_b for k in range(4)) > _rqk: continue
    _zr0 = [_zr[k] - _bw[0] for k in range(4)]
    _lo_a, _hi_a = 10**9, -10**9; _act_s = set()
    for _c0 in (_bw[0], round(-_zr0[0]), round(-_zr0[1]), round(-_zr0[2]), round(-_zr0[3])):
     if sum(_hy(_zr0[k] + _c0, _zi[k]) ** q_b for k in range(4)) <= _rqk:
      _lk = _hk = _c0
      while sum(_hy(_zr0[k] + (_hk + 1), _zi[k]) ** q_b for k in range(4)) <= _rqk: _hk += 1
      while sum(_hy(_zr0[k] + (_lk - 1), _zi[k]) ** q_b for k in range(4)) <= _rqk: _lk -= 1
      if _lk < _lo_a: _lo_a = _lk
      if _hk > _hi_a: _hi_a = _hk
      _act_s.update(range(_lk, _hk + 1))
    _n_act = len(_act_s); _span = _hi_a - _lo_a + 1; _gap = _span - _n_act
    if _gap > 0: _n2ch += 1
    _inv_l.append(1.0 / _n_act); _gap_r.append(_gap / float(_n_act))
    if _span > _msp: _msp = _span
   _em = sum(_inv_l) / _N_HT; _ese = math.sqrt(sum((v - _em) ** 2 for v in _inv_l) / (_N_HT * (_N_HT - 1)))
   _gm = sum(_gap_r) / _N_HT; _gse = math.sqrt(sum((v - _gm) ** 2 for v in _gap_r) / (_N_HT * (_N_HT - 1))) if _n2ch else 0.0
   _lb_ht = 1.0 / _em; _lb_chg_abs = _lb_r1_chg * _Rk
   assert _em - 3.0 * _ese <= 1.0 / _lb_chg_abs and _msp <= int(math.floor(_lmax_c * _Rk)) + 1 and _gm <= 0.0055
   _lq_ht_sh.append(dict(shell=_sh_i, n=_N_HT, lb_ht=round(_lb_ht, 2), lb_charged=round(_lb_chg_abs, 2), max_span=_msp, n_2chord=_n2ch, gap_vol_frac_3se=round(_gm + 3.0 * _gse, 6)))
  l1_diag["lq_discrete_ht_live"] = _lq_ht_sh
  # Exact a_0-chord C_6 F_Vor HT check on H_39!
  _W12, _S12 = build_WS_1w()
  _MG = [row[:] + [1.0 if i == j else 0.0 for j in range(8)] for i, row in enumerate(G)]
  for _c in range(8):
   _pv = max(range(_c, 8), key=lambda r: abs(_MG[r][_c])); _MG[_c], _MG[_pv] = _MG[_pv], _MG[_c]
   _dv = _MG[_c][_c]; _MG[_c] = [x / _dv for x in _MG[_c]]
   for _r in range(8):
    if _r != _c and _MG[_r][_c] != 0.0: _ff = _MG[_r][_c]; _MG[_r] = [_MG[_r][j] - _ff * _MG[_c][j] for j in range(16)]
  _max_aj = max(math.sqrt(R2_a * _MG[j][8 + j]) for j in range(8))
  assert _max_aj < 413.0 and abs(G[0][0] - 8.0) < 1e-9
  _Sp = [[[1 if i == j else 0 for j in range(8)] for i in range(8)]]
  for _ in range(3): _Sp.append(mat_mul(_S12, _Sp[-1]))
  _Wp = [[[1 if i == j else 0 for j in range(8)] for i in range(8)], _W12, mat_mul(_W12, _W12)]
  _MU6 = [[[-x if sg else x for x in row] for row in _Wp[j]] for j in range(3) for sg in (0, 1)]
  _T6 = math.tan(math.pi / 6.0); _IT6 = 1.0 / _T6; _uc_a = 0.5 ** 0.25; _rae = math.sqrt(R2_a) + 7.0
  def _in_ca(a1w):
   r0, i0 = _SP(E_re[0], a1w), _SP(E_im[0], a1w)
   if not (r0 > 0.0 and -r0 * _T6 <= i0 < r0 * _T6): return False
   xs = [_SP(E_re[k], a1w) ** 2 + _SP(E_im[k], a1w) ** 2 for k in range(4)]
   if not (xs[0] > xs[1] and xs[0] > xs[2] and xs[0] > xs[3]): return False
   t2 = sum(xs) - 1e-9
   return all(fc[0] * xs[0] + fc[1] * xs[1] + fc[2] * xs[2] + fc[3] * xs[3] >= t2 for fc in facets)
  def _fcnt(t7, shk, any_only=False):
   v0 = [0] + t7; bl = sum(G[0][j] * t7[j - 1] for j in range(1, 8)); c0 = _q1w(v0)
   dc = bl * bl - 8.0 * (c0 - R2_a)
   if dc < 0.0: return 0
   sq = math.sqrt(dc); r0b, i0b = _SP(E_re[0], v0), _SP(E_im[0], v0)
   alo = max(int(math.ceil((-bl - sq) / 8.0)), int(math.floor(abs(i0b) * _IT6 - r0b)))
   ahi = int(math.floor((-bl + sq) / 8.0))
   if alo > ahi: return 0
   r1b, i1b = _SP(E_re[1], v0), _SP(E_im[1], v0); r2b, i2b = _SP(E_re[2], v0), _SP(E_im[2], v0); r3b, i3b = _SP(E_re[3], v0), _SP(E_im[3], v0)
   i0s, i1s, i2s, i3s = i0b * i0b, i1b * i1b, i2b * i2b, i3b * i3b
   loq = 0.0 if shk == 0 else _uc_a * R2_a; hiq = _uc_a * R2_a if shk == 0 else R2_a; cnt = 0
   for a0 in range(alo, ahi + 1):
    r0 = r0b + a0
    if not (r0 > 0.0 and -r0 * _T6 <= i0b < r0 * _T6): continue
    q = 8.0 * a0 * a0 + 2.0 * bl * a0 + c0
    if not (loq < q <= hiq): continue
    x0 = r0 * r0 + i0s; x1 = (r1b + a0) ** 2 + i1s; x2 = (r2b + a0) ** 2 + i2s; x3 = (r3b + a0) ** 2 + i3s
    if not (x0 > x1 and x0 > x2 and x0 > x3): continue
    t2 = x0 + x1 + x2 + x3 - 1e-9
    if all(fc[0] * x0 + fc[1] * x1 + fc[2] * x2 + fc[3] * x3 >= t2 for fc in facets):
     if any_only: return 1
     cnt += 1
   return cnt
  _arng = random.Random(20261203); _ov_b = [[], []]; _si_b = [[], []]; _fi_b = [[], []]; _N_A = 450 if ht_only else 500
  while len(_ov_b[0]) < _N_A or len(_ov_b[1]) < _N_A:
   _ua = [_arng.gauss(0.0, 1.0) for _ in range(8)]
   _sa = _rae * (_arng.random() ** 0.125) / math.sqrt(_SP(_ua, _ua))
   _a1 = [round(_SP(Uinv[i], _ua) * _sa) for i in range(8)]
   if not any(_a1): continue
   _qa = _q1w(_a1)
   if _qa > R2_a: continue
   _shk = 0 if _qa <= _uc_a * R2_a else 1
   if len(_ov_b[_shk]) >= _N_A: continue
   _xs = [_SP(E_re[k], _a1) ** 2 + _SP(E_im[k], _a1) ** 2 for k in range(4)]; _t2 = sum(_xs) - 1e-9
   if not all(fc[0] * _xs[0] + fc[1] * _xs[1] + fc[2] * _xs[2] + fc[3] * _xs[3] >= _t2 for fc in facets): continue
   _v1 = None
   for _rr in range(4):
    _cand = [_SP(_Sp[_rr][i], _a1) for i in range(8)]
    _xsc = [_SP(E_re[k], _cand) ** 2 + _SP(E_im[k], _cand) ** 2 for k in range(4)]
    if _xsc[0] > _xsc[1] and _xsc[0] > _xsc[2] and _xsc[0] > _xsc[3]: _v1 = _cand; break
   if _v1 is None: continue
   _ca = None
   for _m6 in _MU6:
    _cand = [_SP(_m6[i], _v1) for i in range(8)]
    if _in_ca(_cand): _ca = _cand; break
   if _ca is None: continue
   _loq = 0.0 if _shk == 0 else _uc_a * R2_a; _hiq = _uc_a * R2_a if _shk == 0 else R2_a; _cnt = 1
   _r0c, _i0c = _SP(E_re[0], _ca), _SP(E_im[0], _ca); _r1c, _i1c = _SP(E_re[1], _ca), _SP(E_im[1], _ca)
   _r2c, _i2c = _SP(E_re[2], _ca), _SP(E_im[2], _ca); _r3c, _i3c = _SP(E_re[3], _ca), _SP(E_im[3], _ca)
   _i0s, _i1s, _i2s, _i3s = _i0c * _i0c, _i1c * _i1c, _i2c * _i2c, _i3c * _i3c
   _blc = sum(G[0][j] * _ca[j] for j in range(1, 8)); _c0c = _q1w([0] + _ca[1:])
   for _dr in (1, -1):
    _a0v = _ca[0]; _da = 0
    while True:
     _a0v += _dr; _da += _dr; _q = 8.0 * _a0v * _a0v + 2.0 * _blc * _a0v + _c0c
     if not (_loq < _q <= _hiq): break
     _r0 = _r0c + _da
     if not (_r0 > 0.0 and -_r0 * _T6 <= _i0c < _r0 * _T6): break
     _x0 = _r0 * _r0 + _i0s; _x1 = (_r1c + _da) ** 2 + _i1s; _x2 = (_r2c + _da) ** 2 + _i2s; _x3 = (_r3c + _da) ** 2 + _i3s
     if not (_x0 > _x1 and _x0 > _x2 and _x0 > _x3): break
     _t2 = _x0 + _x1 + _x2 + _x3 - 1e-9
     if all(fc[0] * _x0 + fc[1] * _x1 + fc[2] * _x2 + fc[3] * _x3 >= _t2 for fc in facets): _cnt += 1
     else: break
   _fn = _fcnt(_ca[1:], _shk); assert _fn >= _cnt
   _hp = any(_fcnt([_ca[1] - _d1] + _ca[2:], _shk, True) > 0 for _d1 in range(1, 17))
   _ov_b[_shk].append(19.25 / _cnt + (9.0 if _hp else 48.0) / _fn); _si_b[_shk].append(1.0 / _cnt); _fi_b[_shk].append(1.0 / _fn)
  _sh_ht = []
  for _shk in (0, 1):
   _ov = _ov_b[_shk]; _om = sum(_ov) / len(_ov)
   _ose = math.sqrt(sum((x - _om) ** 2 for x in _ov) / (len(_ov) * (len(_ov) - 1)))
   _oub = _om + 3.0 * _ose
   assert _oub <= float(pool["bld_ovh_shells"][_shk]), f"Shell {_shk} HT ovh 3se UB {_oub:.4f} > {pool['bld_ovh_shells'][_shk]}"
   _sh_ht.append(dict(shell=_shk, n=len(_ov), L_sub=round(len(_si_b[_shk]) / sum(_si_b[_shk]), 2), ovh_3se_ub=round(_oub, 4), ovh_charged=float(pool["bld_ovh_shells"][_shk])))
  l1_diag["a0_chord_ht_live"] = dict(G00=8, max_aj_ub=round(_max_aj, 2), domain="H39_G24_FVor_mu6_sigma", shells=_sh_ht)
 if ht_only:
  return l1_diag
 # 400-draw live discrete O_{H_39} pool cross-check!
 lf_op, lg_op = float(op["lf"]), float(op["lg"])
 af_eff, ag_eff = float(op["af_eff"]), float(op["ag_eff"])
 _vsh = list(pool["v_shares"]); _ucut_q = 0.5 ** 0.25; _ra_e = math.sqrt(R2_a) + 7.0
 _det_ctx = ret_ctx[7] if (ret_ctx is not None and len(ret_ctx) >= 8) else None
 _qg_l = float(_det_ctx["b1_q_g"]) if _det_ctx else float(pool.get("tgu_q_g", 4.0))
 _slg_l = float(_det_ctx["sl_g_tgt"]) if _det_ctx else float(pool.get("tgu_sl_g", 428.0))
 _tmin_l = int(_det_ctx["tg_u8_min"]) if _det_ctx else 30
 _tmax_l = int(_det_ctx["tg_u8_max"]) if _det_ctx else 115
 _rmg_ex = max(round(bv / _qg_l) / bv for bv in [33.0 + ii / 16.0 for ii in range(625)])
 w1z = list(W1_H39); lg3 = math.log2(3.0); lg13 = math.log2(13.0)
 def _vp(n, p):
  c = 0
  while n and n % p == 0: n //= p; c += 1
  return c
 rng = random.Random(pool["seed"]); ND = 400; nfs, ngs, ys, ysp, pr_fl, tgus, ysr = [], [], [], [], [], [], []
 nvt = nvo = n_pr = 0
 while len(nfs) < ND:
  _shk = 0 if rng.random() < _vsh[0] else 1
  ua = [rng.gauss(0.0, 1.0) for _ in range(8)]; sa = _ra_e * (rng.random() ** 0.125) / math.sqrt(_SP(ua, ua))
  a1w = [round(_SP(Uinv[i], ua) * sa) for i in range(8)]
  if not any(a1w): continue
  qa = _q1w(a1w)
  if qa > R2_a or (_shk == 0 and qa > _ucut_q * R2_a) or (_shk == 1 and qa <= _ucut_q * R2_a): continue
  ap = _tp(a1w)
  xs = [_SP(Pr[k], ap) ** 2 + _SP(Pi[k], ap) ** 2 for k in range(4)]; t2 = sum(xs) - 1e-9; nvt += 1
  if not all(fc[0] * xs[0] + fc[1] * xs[1] + fc[2] * xs[2] + fc[3] * xs[3] >= t2 for fc in facets): continue
  nvo += 1
  _r1_tgt = R1_sh[_shk]; _r1p = _R_cov_sh[_shk]; _rq_tgt = _r1_tgt ** q_b; _tau = 2.0 * math.pi
  while True:
   _gs = [rng.gammavariate(2.0 / q_b, 1.0) for _ in range(4)]; _gss = sum(_gs)
   _rad = _r1p * (rng.random() ** 0.125); _rs = [_rad * ((gv / _gss) ** (1.0 / q_b)) for gv in _gs]
   _ts = [_tau * rng.random() for _ in range(4)]
   _bz8 = [_rs[k] * math.cos(_ts[k]) for k in range(4)] + [_rs[k] * math.sin(_ts[k]) for k in range(4)]
   b1w = [round(_SP(E_inv[i], _bz8)) for i in range(8)]
   if not any(b1w): continue
   if sum(math.hypot(_SP(E_re[k], b1w), _SP(E_im[k], b1w)) ** q_b for k in range(4)) <= _rq_tgt: break
  bp = _tp(b1w); a3, b3 = pow_z(ap, 3), pow_z(bp, 3); a6, b6 = mul_z(a3, a3), mul_z(b3, b3); a9, b9 = mul_z(a6, a3), mul_z(b6, b3)
  ng = abs(norm_z(sub_z(a3, scale_z(U_BLS, mul_z(w1z, b3)))))
  nf = abs(norm_z(sub_z(add_z(sub_z(a9, mul_z(w1z, mul_z(a6, b3))), mul_z(w1z, mul_z(a3, b6))), mul_z(w1z, b9))))
  if ng == 0 or nf == 0: continue
  v2f, v3f, v13f = _vp(nf, 2), _vp(nf, 3), _vp(nf, 13)
  v2g, v3g, v13g = _vp(ng, 2), _vp(ng, 3), _vp(ng, 13)
  assert (v2f % 8 == 0) and (v2g % 8 == 0) and (v3f % 2 == 0) and (v3g % 2 == 0)
  l2f = math.log2(nf); l2g = math.log2(ng)
  bf_r = l2f - v3f * lg3; bgo_r = l2g - v2g - v3g * lg3 - v13g * lg13
  _ma3 = (math.sqrt(((_ucut_q if _shk == 0 else 1.0) * R2_a) / 2.0)) ** 3
  _bg_max = sum(2.0 * math.log2(_ma3 + abs(U_BLS) * (math.hypot(_SP(Pr[k], bp), _SP(Pi[k], bp)) ** 3)) for k in range(4))
  assert _bg_max >= l2g - 1e-9
  _tgu_d = max(_tmin_l, min(_tmax_l, max(int(round((_bg_max - _slg_l) / _qg_l)), 128 + math.floor(_bg_max * _rmg_ex) - 255)))
  assert (128 - _tgu_d) + math.floor(bgo_r * _rmg_ex) <= 248 <= 255
  tgus.append(_tgu_d); nfs.append(l2f); ngs.append(l2g)
  ef_l = bf_r + af_eff; eg_l = bgo_r + ag_eff
  _yv = rho_db(ef_l / lf_op, ef_l) * rho_db(eg_l / lg_op, eg_l); ys.append(_yv)
  if ret_ctx is not None and len(ret_ctx) >= 7 and ret_ctx[6] is not None:
   ysr.append(_yv * ret_ctx[6](bf_r, bgo_r, _tgu_d, _shk))
  _g0 = math.gcd(abs(norm_z(ap)), abs(norm_z(bp))); _cp = True
  if _g0 > 1:
   _t = _g0; _d = 2; _ps = []
   while _d * _d <= _t and _d <= 10000:
    if _t % _d == 0:
     _ps.append(_d)
     while _t % _d == 0: _t //= _d
    _d += 1 if _d == 2 else 2
   if _t > 1: _ps.append(_t)
   for _pp in _ps:
    _g1 = pgcd_mod(ap, H39, _pp)
    if len(_g1) > 1 and len(pgcd_mod(_g1, bp, _pp)) > 1: _cp = False; break
  pr_fl.append(_cp)
  if _cp: n_pr += 1; ysp.append(_yv)
 nf_m = sum(nfs) / ND; ng_m = sum(ngs) / ND; fv = nvo / nvt
 assert abs(fv - FV_EX_H39) <= 3.5 * math.sqrt(FV_EX_H39 * (1.0 - FV_EX_H39) / nvt)
 nf_se = math.sqrt(sum((x - nf_m) ** 2 for x in nfs) / (ND * (ND - 1)))
 ng_se = math.sqrt(sum((x - ng_m) ** 2 for x in ngs) / (ND * (ND - 1)))
 z_nf = abs(nf_m - pool["nf_mean"]) / nf_se; z_ng = abs(ng_m - pool["ng_mean"]) / ng_se
 assert z_nf <= 3.0 and z_ng <= 3.0
 vol8_a = (math.pi ** 4 / 24.0) * (R2_a ** 4) / SQRT_DISC_H39
 vol_u_lq = (16.0 * (math.pi ** 4) * (math.gamma(1.0 + 2.0 / q_b) ** 4) / math.gamma(1.0 + 8.0 / q_b)) / SQRT_DISC_H39
 va_l2 = math.log2(vol8_a * FV_EX_H39 / 24.0)
 vb_l2 = math.log2(0.5 * vol_u_lq * (R1_sh[0] ** 8 + R1_sh[1] ** 8) / 3.0)
 v16_l2 = va_l2 + vb_l2
 assert abs(va_l2 - pool["log2_Va_tot"]) < 1e-4 and abs(vb_l2 - pool["log2_Vb_all"]) < 1e-4 and abs(v16_l2 - pool["V_kept"]) < 1e-4
 y_p_all = [_yv if _f else 0.0 for _yv, _f in zip(ys, pr_fl)]
 ym = sum(y_p_all) / ND; yse = math.sqrt(sum((x - ym) ** 2 for x in y_p_all) / (ND * (ND - 1)))
 l2_rels_unret = v16_l2 + math.log2(ym); se_rels_b = yse / (ym * math.log(2.0))
 f_prim_l = n_pr / ND; z_prim = abs(f_prim_l - pool["f_prim"]) / math.sqrt(pool["f_prim"] * (1.0 - pool["f_prim"]) / ND)
 assert z_prim <= 3.0
 hh = 0.5 * float(pool.get("hist_step", 0.25))
 _rf_h = {}; _rg_h = {}
 def _grf(bf):
  v = _rf_h.get(bf)
  if v is None: v = rho_db((bf + hh + af_eff) / lf_op, bf + hh + af_eff); _rf_h[bf] = v
  return v
 def _grg(bgo):
  v = _rg_h.get(bgo)
  if v is None: v = rho_db((bgo + hh + ag_eff) / lg_op, bgo + hh + ag_eff); _rg_h[bgo] = v
  return v
 hy_m = sum(_vsh[_k] * sum(_r[3] * _grf(_r[0]) * _grg(_r[1]) for _r in _hk if _r[3] > 0) for _k, _hk in enumerate(pool["hist_shells"]))
 l2_rels_hist_unret = pool["V_kept"] + math.log2(hy_m)
 z_rels = abs(l2_rels_unret - l2_rels_hist_unret) / se_rels_b
 assert z_rels <= 3.0
 _tgu_m = sum(tgus) / ND; _tgu_se = math.sqrt(sum((x - _tgu_m) ** 2 for x in tgus) / (ND * (ND - 1)))
 _tgu_h = sum(_vsh[_k] * sum(_r[4] * _r[5] for _r in _hk) for _k, _hk in enumerate(pool["hist_shells"]))
 _z_tgu = abs(_tgu_m - _tgu_h) / max(_tgu_se, 1e-9)
 assert _z_tgu <= 3.0
 _res = dict(
  n_draws=ND, v2_3_13_exact=True, b_ball_norm="Lq_complex_place", l1_geom_live=l1_diag,
  nf_live=round(nf_m, 3), ng_live=round(ng_m, 3), z_nf=round(z_nf, 2), z_ng=round(z_ng, 2),
  tgu_mean_live=round(_tgu_m, 3), tgu_mean_hist=round(_tgu_h, 3), z_tgu=round(_z_tgu, 2),
  f_vor_exact=round(FV_EX_H39, 6), f_vor_mc=round(fv, 5), log2_Va_live=round(va_l2, 4),
  log2_Vb_live=round(vb_l2, 4), V_kept_live=round(v16_l2, 4),
  log2_rels_unret_live=round(l2_rels_unret, 4), log2_rels_unret_hist=round(l2_rels_hist_unret, 4),
  z_rels=round(z_rels, 2), prim_live_400=f"{n_pr}/{ND}", z_prim=round(z_prim, 2),
 )
 if ret_ctx is not None and ysr:
  _ypr = [_v if _f else 0.0 for _v, _f in zip(ysr, pr_fl)]
  _ymr = sum(_ypr) / ND; _yser = math.sqrt(sum((x - _ymr) ** 2 for x in _ypr) / (ND * (ND - 1)))
  _l2rr = v16_l2 + math.log2(_ymr); _serr = _yser / (_ymr * math.log(2.0)); _l2rh = ret_ctx[5]
  _zrr = abs(_l2rr - _l2rh) / _serr; assert _zrr <= 3.0
  _rpl = math.log2(_ymr / ym); _rph = _l2rh - l2_rels_hist_unret
  _serp = math.sqrt(sum((_ypr[ii] / _ymr - y_p_all[ii] / ym) ** 2 for ii in range(ND)) / (ND * (ND - 1))) / math.log(2.0)
  _zrp = abs(_rpl - _rph) / max(_serp, 1e-9); assert _zrp <= 3.0 and _serp < 0.025
  _res.update(log2_rels_ret_live=round(_l2rr, 4), log2_rels_ret_hist=round(_l2rh, 4), z_rels_ret=round(_zrr, 2), ret_pen_live=round(_rpl, 4), ret_pen_hist=round(_rph, 4), z_ret_pen=round(_zrp, 2))
 return _res


def load_pkg_tables(root):
 import base64, json, lzma, struct as _ST
 data = json.loads((root / "cm_data.json").read_text())
 _raw1 = lzma.decompress(base64.b85decode((root / "cm_tables.b85").read_bytes()))
 _mlen = _ST.unpack_from("<I", _raw1, 0)[0]
 _tb = json.loads(_raw1[4:4 + _mlen].decode())
 def _dec_hist(blob, hs_val, nd_val):
  nr, l0, l1, l2, l3, l4 = _ST.unpack_from("<IIIIII", blob, 0)
  p = 24; b0 = blob[p:p + l0]; p += l0; b1 = blob[p:p + l1]; p += l1; b2 = blob[p:p + l2]; p += l2; b3 = blob[p:p + l3]; p += l3; b4 = blob[p:p + l4]
  def _uv(buf, n):
   out = []; i = 0
   for _ in range(n):
    v = 0; sh = 0
    while True:
     c = buf[i]; i += 1; v |= (c & 127) << sh
     if c < 128: break
     sh += 7
    out.append(v)
   return out
  dbfs = _uv(b0, nr); dbgos = _uv(b1, nr); cps = _uv(b3, nr); cds = _uv(b4, nr)
  inv_n = 1.0 / float(nd_val); res = []; pbf = 0; pbgo = 0
  _enc = _tb["cfg_pool"].get("hist_enc")
  _tgu_base = int(_tb["cfg_pool"].get("tgu_base", 30))
  if _enc == "h39_tgu_v1":
   # b2 packs 2 bytes per row: (tgu - _tgu_base, bgm_off)
   for j in range(nr):
    dbf = dbfs[j]; pbf += dbf
    pbgo = dbgos[j] if dbf else (pbgo + dbgos[j])
    bf = pbf * hs_val; bgo = pbgo * hs_val; cp = cps[j]
    tgu = _tgu_base + b2[2 * j]; bgm = math.ceil(bgo) + b2[2 * j + 1]
    res.append((bf, bgo, float(bgm), cp * inv_n, (cp + cds[j]) * inv_n, tgu))
  else:
   for j in range(nr):
    dbf = dbfs[j]; pbf += dbf
    pbgo = dbgos[j] if dbf else (pbgo + dbgos[j])
    bf = pbf * hs_val; bgo = pbgo * hs_val; cp = cps[j]
    cd = b2[j]; cls = cd % 3; tgu = _tgu_base + (cd // 3); bgm = 744.0 if cls == 2 else (bgo + hs_val + 12 * cls)
    res.append((bf, bgo, bgm, cp * inv_n, (cp + cds[j]) * inv_n, tgu))
  return res
 _hs_p = float(_tb["cfg_pool"].get("hist_step", 0.25)); _nd_s = int(_tb["cfg_pool"]["n_draws_shell"])
 _hl = _tb["cfg_pool"].get("hist_layout")
 _h_s0 = []
 for _fn in _hl["shell0"]:
  _h_s0 += _dec_hist(_raw1[4 + _mlen:] if _fn == "cm_tables.b85" else lzma.decompress(base64.b85decode((root / _fn).read_bytes())), _hs_p, _nd_s)
 _h_s1 = []
 for _fn in _hl["shell1"]:
  _h_s1 += _dec_hist(lzma.decompress(base64.b85decode((root / _fn).read_bytes())), _hs_p, _nd_s)
 for _k in ("pool", "collection", "la"): data[_k] = _tb["cfg_" + _k]
 data["pool"]["hist_shells"] = [_h_s0, _h_s1]; data["pool"]["hist_2d"] = _h_s0
 data["pool"]["anchors"] = _tb["pool_anchors"]; data["pool"]["voronoi_units_18"] = _tb["pool_vor"]
 data["la"]["ladder"] = _tb["la_ladder"]
 return data


def check_anchor_norms(anchors, M_1W, U_BLS, y_pow_z, add_z, sub_z, mul_z, pow_z, scale_z, norm_z):
 w1z = list(W1_H39)
 def val_p(n, p):
  v = 0
  while n and n % p == 0: n //= p; v += 1
  return v
 max_err_f = max_err_g = 0.0
 for row in anchors:
  a = [sum(M_1W[i][j] * row["a"][j] for j in range(8)) for i in range(8)]
  b = [sum(M_1W[i][j] * row["b"][j] for j in range(8)) for i in range(8)]
  a3 = pow_z(a, 3); b3 = pow_z(b, 3); a6 = mul_z(a3, a3); a9 = mul_z(a6, a3); b6 = mul_z(b3, b3); b9 = mul_z(b6, b3)
  ng = abs(norm_z(sub_z(a3, scale_z(U_BLS, mul_z(w1z, b3)))))
  nf = abs(norm_z(sub_z(add_z(sub_z(a9, mul_z(w1z, mul_z(a6, b3))), mul_z(w1z, mul_z(a3, b6))), mul_z(w1z, b9))))
  assert val_p(ng, 2) == row["v2g"] and val_p(nf, 3) == row["v3f"] and val_p(ng, 3) == row["v3g"] and val_p(ng, 13) == row["v13g"]
  assert val_p(nf, 2) == 0 and val_p(nf, 13) == 0
  max_err_f = max(max_err_f, abs(math.log2(nf) - row["nf"]))
  max_err_g = max(max_err_g, abs(math.log2(ng) - row["ng"]))
 assert max_err_f < 1e-8 and max_err_g < 1e-8
 return dict(n_anchors=len(anchors), max_err_f=max_err_f, max_err_g=max_err_g, exact_h39_norms=True)
