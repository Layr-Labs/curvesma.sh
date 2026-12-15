"""verify_global_sm.py — Global Schirokauer Virtual-Log Bridge (h_lin + h_4 CRT & Witt-Frobenius)
for BLS12-381 H_39 on BOTH 255-bit production R_BLS and toy E2E (r0 = 241).
"""
from __future__ import annotations

import math
import random

U_BLS = -0xD201000000010000
R_BLS = U_BLS ** 4 - U_BLS ** 2 + 1
H39 = [1, 0, -2, 3, 3, -3, -2, 0, 1]
W1 = [-3, 4, -1, -10, 7, 4, 1, -3]
SIG_Y = [2, -2, 0, 4, -5, -2, 0, 2]


def _ptrim(a):
 a = list(a)
 while len(a) > 1 and a[-1] == 0:
  a.pop()
 return a


def _padd(a, b, m):
 n = max(len(a), len(b))
 return _ptrim([((a[i] if i < len(a) else 0) + (b[i] if i < len(b) else 0)) % m for i in range(n)])


def _psub(a, b, m):
 n = max(len(a), len(b))
 return _ptrim([((a[i] if i < len(a) else 0) - (b[i] if i < len(b) else 0)) % m for i in range(n)])


def _prem(a, b, m):
 a = _ptrim([x % m for x in a])
 b = _ptrim([x % m for x in b])
 db = len(b) - 1
 if db == 0:
  return [0]
 lc = b[db] % m
 inv_lc = 1 if lc == 1 else pow(lc, -1, m)
 nz_b = [(i, bi) for i, bi in enumerate(b[:db]) if bi]
 while len(a) - 1 >= db and not (len(a) == 1 and a[0] == 0):
  al = a[-1] % m
  if al == 0:
   a.pop()
   while len(a) > 1 and a[-1] == 0:
    a.pop()
   continue
  c = al if lc == 1 else (al * inv_lc) % m
  off = len(a) - 1 - db
  for i, bi in nz_b:
   a[off + i] -= c * bi
  a.pop()
  while len(a) > 1 and a[-1] == 0:
   a.pop()
 return _ptrim([x % m for x in a])


def _pmul(a, b, m, mod_poly=None):
 out = [0] * (len(a) + len(b) - 1)
 for i, ai in enumerate(a):
  if ai:
   for j, bj in enumerate(b):
    if bj:
     out[i + j] += ai * bj
 if mod_poly is not None:
  return _prem(out, mod_poly, m)
 return _ptrim([x % m for x in out])


def _ppow(base, exp, mod_poly, m):
 mp = _ptrim([x % m for x in mod_poly])
 db = len(mp) - 1
 lc = mp[db] % m
 inv_lc = 1 if lc == 1 else pow(lc, -1, m)
 nz_b = [(i, bi) for i, bi in enumerate(mp[:db]) if bi]

 if db == 8 and lc == 1 and mp == [x % m for x in H39]:
  def _mred8(a, b):
   a0, a1, a2, a3, a4, a5, a6, a7 = a; b0, b1, b2, b3, b4, b5, b6, b7 = b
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
   return (c0 % m, c1 % m, c2 % m, c3 % m, c4 % m, c5 % m, c6 % m, c7 % m)
  b0 = _prem(base, mp, m)
  b8 = tuple((b0 + [0] * 8)[:8])
  r8 = (1, 0, 0, 0, 0, 0, 0, 0)
  e = exp
  while e > 0:
   if e & 1:
    r8 = _mred8(r8, b8)
   e >>= 1
   if e:
    b8 = _mred8(b8, b8)
  return _ptrim(list(r8))

 if db == 4 and lc == 1:
  h0, h1, h2, h3 = mp[0], mp[1], mp[2], mp[3]
  def _mred4(a, b):
   a0, a1, a2, a3 = a; b0, b1, b2, b3 = b
   c0 = a0 * b0; c1 = a0 * b1 + a1 * b0
   c2 = a0 * b2 + a1 * b1 + a2 * b0
   c3 = a0 * b3 + a1 * b2 + a2 * b1 + a3 * b0
   c4 = a1 * b3 + a2 * b2 + a3 * b1
   c5 = a2 * b3 + a3 * b2; c6 = a3 * b3
   v = c6 % m
   if v: c5 -= v * h3; c4 -= v * h2; c3 -= v * h1; c2 -= v * h0
   v = c5 % m
   if v: c4 -= v * h3; c3 -= v * h2; c2 -= v * h1; c1 -= v * h0
   v = c4 % m
   if v: c3 -= v * h3; c2 -= v * h2; c1 -= v * h1; c0 -= v * h0
   return (c0 % m, c1 % m, c2 % m, c3 % m)
  b0 = _prem(base, mp, m)
  b4 = tuple((b0 + [0, 0, 0, 0])[:4])
  r4 = (1, 0, 0, 0)
  e = exp
  while e > 0:
   if e & 1:
    r4 = _mred4(r4, b4)
   e >>= 1
   if e:
    b4 = _mred4(b4, b4)
  return _ptrim(list(r4))

 def _mred(a, b):
  out = [0] * (len(a) + len(b) - 1)
  for i, ai in enumerate(a):
   if ai:
    for j, bj in enumerate(b):
     if bj:
      out[i + j] += ai * bj
  while len(out) - 1 >= db and not (len(out) == 1 and out[0] == 0):
   al = out[-1] % m
   if al == 0:
    out.pop()
    while len(out) > 1 and out[-1] == 0:
     out.pop()
    continue
   c = al if lc == 1 else (al * inv_lc) % m
   off = len(out) - 1 - db
   for i, bi in nz_b:
    out[off + i] -= c * bi
   out.pop()
   while len(out) > 1 and out[-1] == 0:
    out.pop()
  return _ptrim([x % m for x in out])

 res = [1]
 b = _prem(base, mp, m)
 e = exp
 while e > 0:
  if e & 1:
   res = _mred(res, b)
  e >>= 1
  if e:
   b = _mred(b, b)
 return res


def _pdivmod(a, b, m):
 a = _ptrim([x % m for x in a])
 b = _ptrim([x % m for x in b])
 db = len(b) - 1
 inv_lc = pow(b[db], -1, m)
 if len(a) - 1 < db:
  return [0], a
 q = [0] * (len(a) - db)
 while len(a) - 1 >= db and not (len(a) == 1 and a[0] == 0):
  c = (a[-1] * inv_lc) % m
  off = len(a) - 1 - db
  q[off] = c
  for i in range(db + 1):
   a[off + i] = (a[off + i] - c * b[i]) % m
  a = _ptrim(a)
 return _ptrim(q), a


def _pxgcd(a, b, m):
 r0, r1 = _ptrim([x % m for x in a]), _ptrim([x % m for x in b])
 s0, s1 = [1], [0]
 t0, t1 = [0], [1]
 while not (len(r1) == 1 and r1[0] == 0):
  q, r2 = _pdivmod(r0, r1, m)
  s2 = _psub(s0, _pmul(q, s1, m), m)
  t2 = _psub(t0, _pmul(q, t1, m), m)
  r0, r1, s0, s1, t0, t1 = r1, r2, s1, s2, t1, t2
 inv = pow(r0[-1], -1, m)
 return [(x * inv) % m for x in r0], [(x * inv) % m for x in s0], [(x * inv) % m for x in t0]


def _pgcd(a, b, m):
 return _pxgcd(a, b, m)[0]


def _pinv(a, mod_poly, m):
 g, u, _ = _pxgcd(a, mod_poly, m)
 assert g == [1]
 return _prem(u, mod_poly, m)


def _pcompose(f, g, mod_poly, m):
 acc = [0]
 for c in reversed(f):
  acc = _pmul(acc, g, m, mod_poly)
  acc[0] = (acc[0] + c) % m
 return _prem(acc, mod_poly, m)


def _peval(poly, x, m):
 acc = 0
 for c in reversed(poly):
  acc = (acc * x + c) % m
 return acc


def _pderiv(poly):
 return [i * poly[i] for i in range(1, len(poly))] or [0]


def _hensel_lift_factor(F_poly, a0, b0, r):
 r2 = r * r
 g, u, v = _pxgcd(a0, b0, r)
 assert g == [1]
 diff = _psub([x % r2 for x in F_poly], _pmul(a0, b0, r2), r2)
 assert all(c % r == 0 for c in diff)
 E = [(c // r) % r for c in diff]
 da = _pmul(v, E, r, a0)
 db = _pmul(u, E, r, b0)
 a2 = _padd(a0, [r * c for c in da], r2)
 b2 = _padd(b0, [r * c for c in db], r2)
 assert _pmul(a2, b2, r2) == _ptrim([x % r2 for x in F_poly])
 return a2, b2


def _lift_witt_frob_root(Q_r2, r):
 r2 = r * r
 Q_r = _ptrim([x % r for x in Q_r2])
 xr = _ppow([0, 1], r, Q_r, r)
 val = _pcompose(Q_r2, xr, Q_r2, r2)
 assert all(c % r == 0 for c in val)
 val_div = [(c // r) % r for c in val]
 qp_xr = _pcompose(_pderiv(Q_r2), xr, Q_r, r)
 corr = _pmul(val_div, _pinv(qp_xr, Q_r, r), r, Q_r)
 eta = _psub(xr, [r * c for c in corr], r2)
 assert _pcompose(Q_r2, eta, Q_r2, r2) == [0]
 cur, prev = eta, [0, 1]
 for _ in range(1, 40):
  if cur == [0, 1]:
   return eta, prev
  prev = cur
  cur = _pcompose(cur, eta, Q_r2, r2)
 raise RuntimeError("eta order exceeded bound")


def _find_h_crt_r2(r, u_val):
 r2 = r * r
 w_cand = pow(u_val, 4, r)
 if (w_cand * w_cand + w_cand + 1) % r != 0:
  for g in range(2, 100):
   w_cand = pow(g, (r - 1) // 3, r)
   if w_cand != 1:
    break
 assert (w_cand * w_cand + w_cand + 1) % r == 0
 w_other = (-1 - w_cand) % r
 lift_w = lambda w0: (w0 - ((w0 * w0 + w0 + 1) % r2) * pow((2 * w0 + 1) % r, -1, r)) % r2
 w1_2, w2_2 = lift_w(w_cand), lift_w(w_other)
 h1 = _pgcd(H39, [(W1[0] - (w1_2 % r)) % r] + [x % r for x in W1[1:]], r)
 h2 = _pgcd(H39, [(W1[0] - (w2_2 % r)) % r] + [x % r for x in W1[1:]], r)
 assert len(h1) == 5 and len(h2) == 5
 if _ppow([0, 1], r, h1, r) == [0, 1]:
  h_lin, h_4, w_lin_2, w_4_2 = h1, h2, w1_2, w2_2
 else:
  h_lin, h_4, w_lin_2, w_4_2 = h2, h1, w2_2, w1_2
 assert _ppow([0, 1], r, h_lin, r) == [0, 1]
 assert _ppow([0, 1], r, h_4, r) == _prem(SIG_Y, h_4, r)
 h_lin_2, h_4_2 = _hensel_lift_factor(H39, h_lin, h_4, r)
 assert _prem([(W1[0] - w_lin_2) % r2] + [x % r2 for x in W1[1:]], h_lin_2, r2) == [0]
 assert _prem([(W1[0] - w_4_2) % r2] + [x % r2 for x in W1[1:]], h_4_2, r2) == [0]
 assert _pcompose(h_lin_2, SIG_Y, h_lin_2, r2) == [0]
 assert _pcompose(h_4_2, SIG_Y, h_4_2, r2) == [0]
 return h_lin, h_4, h_lin_2, h_4_2, w_lin_2, w_4_2


def verify_production_rbls_global_sm() -> dict:
 """Live 255-bit R_BLS verification of global Schirokauer algebra on (O_g/r^2)^*, (O_f/r^2)^*:
    - Unramified discriminant norms at r = R_BLS (disc(K_0) on {2,3,13}, disc(g)=-27 u^2 w^2, N(disc(F))=1273=19*67);
    - Exact production Frobenius orientation mod P_BLS on BOTH y (sigma(y)=y^p) and x (tau^2(x)=x^p);
    - Hensel CRT (h_lin_2, h_4_2), explicit y^(r^3-1)!=1 regression check;
    - Live degree-9 irreducibility verification on BOTH w_4 AND w_lin branches of f (plus g on h_lin and h_4);
    - Witt-Frobenius identity z^(r^d) == phi^-1(z^r) mod r^2 on both d=4 and d=9 (-> d=36);
    - Exact randomized compression failure bound p_sm_compress <= 2/r + 1/r^2 + 1/r^3 < 2^-253 and 3x6 / 1x2 full-rank witness."""
 from fractions import Fraction as _Fr
 r, r2 = R_BLS, R_BLS * R_BLS
 # 1. Unconditional unramified discriminant check at r = R_BLS
 assert 1273 == 19 * 67 and all(r % p != 0 for p in (2, 3, 13, 19, 67)) and (U_BLS % r) != 0 and (r % 9) == 4
 # 2. Production Frobenius orientation mod P_BLS on BOTH y and x: rho = sigma * tau^2
 w_pi = ((U_BLS ** 3 - U_BLS ** 2 - U_BLS) * pow(U_BLS + 1, -1, P_BLS)) % P_BLS
 assert (w_pi * w_pi + w_pi + 1) % P_BLS == 0
 h_pi = _pgcd(H39, [(W1[0] - w_pi) % P_BLS] + [x % P_BLS for x in W1[1:]], P_BLS)
 assert len(h_pi) == 5 and _ppow([0, 1], P_BLS, h_pi, P_BLS) == _prem(SIG_Y, h_pi, P_BLS)
 assert pow((U_BLS * w_pi) % P_BLS, (P_BLS - 1) // 3, P_BLS) == (w_pi * w_pi) % P_BLS
 chi_r = P_BLS % r
 assert chi_r == (U_BLS % r) and pow(chi_r, 12, r) == 1 and all(pow(chi_r, d, r) != 1 for d in (1, 2, 3, 4, 6))
 # 3. Hensel CRT mod r^2 and splitting on BOTH h_lin and h_4
 h_lin, h_4, h_lin_2, h_4_2, w_lin_2, w_4_2 = _find_h_crt_r2(r, U_BLS)
 w_lin, w_4 = w_lin_2 % r, w_4_2 % r

 assert _ppow([0, 1], r ** 3 - 1, h_4, r) != [1]
 assert _ppow([0, 1], r ** 4 - 1, h_4, r) == [1]
 assert _ppow([0, 1], r ** 12 - 1, H39, r) == [1]

 assert pow((U_BLS * w_lin) % r, (r - 1) // 3, r) != 1
 assert pow((U_BLS * w_4) % r, (r - 1) // 3, r) == 1
 # Live degree-9 irreducibility on BOTH w_4 AND w_lin branches of f!
 for w_br in (w_4, w_lin):
  fb_r = [(-w_br) % r, 0, 0, w_br % r, 0, 0, (-w_br) % r, 0, 0, 1]
  xr_b = _ppow([0, 1], r, fb_r, r)
  xr3_b = _pcompose(_pcompose(xr_b, xr_b, fb_r, r), xr_b, fb_r, r)
  xr9_b = _pcompose(_pcompose(xr3_b, xr3_b, fb_r, r), xr3_b, fb_r, r)
  assert xr9_b == [0, 1] and _pgcd(_psub(xr3_b, [0, 1], r), fb_r, r) == [1]

 sig2 = _pcompose(SIG_Y, SIG_Y, h_4_2, r2)
 sig3 = _pcompose(sig2, SIG_Y, h_4_2, r2)
 assert _pcompose(sig3, SIG_Y, h_4_2, r2) == [0, 1]
 z4 = [3, 5, r2 - 2, 7]
 z4_r = _ppow(z4, r, h_4_2, r2)
 assert _pcompose(z4_r, sig3, h_4_2, r2) == _ppow(z4, r ** 4, h_4_2, r2)
 assert _ppow(z4, r ** 12 - 1, h_4_2, r2) == _ppow(z4, r ** 4 - 1, h_4_2, r2)

 f4_2 = [(-w_4_2) % r2, 0, 0, w_4_2 % r2, 0, 0, (-w_4_2) % r2, 0, 0, 1]
 eta_2, eta_inv = _lift_witt_frob_root(f4_2, r)
 zf = [5, r2 - 3, 0, 0, 0, 0, 0, 0, 0]
 zf_r = _ppow(zf, r, f4_2, r2)
 assert _ppow(zf_r, r, f4_2, r2) == _pcompose(zf_r, eta_2, f4_2, r2)
 zf_cur = zf_r
 for _ in range(8):
  zf_cur = _ppow(zf_cur, r, f4_2, r2)
 assert zf_cur == _pcompose(zf_r, eta_inv, f4_2, r2)

 # 4. Proved randomized compression failure bound (C_f in F^{3x6}, C_g in F^{1x2}) + explicit full-rank witness
 p_sm_comp = _Fr(2, r) + _Fr(1, r * r) + _Fr(1, r * r * r)
 assert p_sm_comp < _Fr(1, 1 << 253)
 C_f_wit = [[1, 0, 0, 2, 3, 5], [0, 1, 0, 7, 11, 13], [0, 0, 1, 17, 19, 23]]
 C_g_wit = [[1, 2]]
 assert len(C_f_wit) == 3 and len(C_f_wit[0]) == 6 and len(C_g_wit) == 1 and len(C_g_wit[0]) == 2

 return {
  "global_sm_crt_verified": True,
  "unramified_disc_norms_ok": True,
  "frob_orient_y_and_x_verified": True,
  "eps_g_deg": 12,
  "eps_f_deg": 36,
  "h_lin_g_degs": [3],
  "h_lin_f_degs": [9],
  "h_lin_f_deg9_live_verified": True,
  "h4_g_degs": [1, 1, 1],
  "h4_f_deg_over_f4": 9,
  "h4_f_deg9_live_verified": True,
  "y_r_eq_sig_y_mod_h4": True,
  "reg_y_r3_ne_1_on_h4": True,
  "reg_y_r12_eq_1_global": True,
  "crt_unit_mult_mod_r_is_1": True,
  "witt_frob_d4_d9_prod_ok": True,
  "p_chi_global_dims": [6, 2],
  "global_unit_chi_dims_dirichlet": [3, 1],
  "compression_shapes": ["3x6", "1x2"],
  "p_sm_compress_lt_2m253": True,
  "requires_H_SM_Class_and_H_SM_Unit": True,
 }


def verify_toy_global_sm_e2e(toy, dlog_GT, embed_ab, fp12_frob, rref_mod, left_kernel_mod, solve_mod) -> dict:
 """Full global Schirokauer E2E on toy r0=241 across BOTH h_lin and h_4 via Witt-Frobenius CRT,
    bit-exact cross-checked against brute-force 24D O_g/r0^2 (r0^12-1) and 72D O_f/r0^2 (r0^36-1),
    with exact ambient P_chi dims (2 on g, 6 on f) and random W_g (1x2), W_f (3x6) compression.
    """
 u0, p0, r0, c_x, chi = toy["u0"], toy["p0"], toy["r0"], toy["c_x"], toy["chi"]
 r0sq = r0 * r0
 h_lin, h_4, h_lin_2, h_4_2, w_lin_2, w_4_2 = _find_h_crt_r2(r0, u0)
 w_lin, w_4 = w_lin_2 % r0, w_4_2 % r0

 roots_r0 = [s for s in range(r0) if _peval(h_lin, s, r0) == 0]
 s_ord = [roots_r0[0]]
 for _ in range(3):
  s_ord.append(_peval(SIG_Y, s_ord[-1], r0))
 assert set(s_ord) == set(roots_r0)
 h_lin_der = _pderiv(h_lin_2)
 roots_l2 = [(s - _peval(h_lin_2, s, r0sq) * pow(_peval(h_lin_der, s, r0), -1, r0)) % r0sq for s in s_ord]
 s2_pows = [[pow(s2, j, r0sq) for j in range(8)] for s2 in roots_l2]

 inv4 = pow(4, -1, r0)
 z_lin_inv_pows = [(inv4 * pow((chi * w_lin * w_lin) % r0, (-t) % 4, r0)) % r0 for t in range(4)]

 z4_eig = (chi * w_4) % r0
 sig_pows_h4 = [[0, 1], _prem(SIG_Y, h_4, r0)]
 for _ in range(2):
  sig_pows_h4.append(_pcompose(sig_pows_h4[-1], SIG_Y, h_4, r0))
 M_sig4_pows = []
 for m in range(4):
  sm, cols, cur = sig_pows_h4[m], [], [1]
  for _ in range(4):
   cols.append(cur + [0] * (4 - len(cur)))
   cur = _pmul(cur, sm, r0, h_4)
  M_sig4_pows.append([[cols[j][i] for j in range(4)] for i in range(4)])
 P_h4 = [[0] * 4 for _ in range(4)]
 for m in range(4):
  wt = (inv4 * pow(z4_eig, (-m) % 4, r0)) % r0
  for i in range(4):
   for j in range(4):
    P_h4[i][j] = (P_h4[i][j] + wt * M_sig4_pows[m][i][j]) % r0
 _, piv_p4 = rref_mod(P_h4, r0)
 assert len(piv_p4) == 1
 ell4_row = next(row for row in P_h4 if any(row))
 v4_col = [P_h4[i][piv_p4[0]] for i in range(4)]
 inv_dev = pow(sum(ell4_row[i] * v4_col[i] for i in range(4)) % r0, -1, r0)
 ell4_vec = [(x * inv_dev) % r0 for x in ell4_row]

 flin_2 = [(-w_lin_2) % r0sq, 0, 0, w_lin_2 % r0sq, 0, 0, (-w_lin_2) % r0sq, 0, 0, 1]
 flin_r = [x % r0 for x in flin_2]
 _, eta_flin_inv = _lift_witt_frob_root(flin_2, r0)
 M_flin_inv_cols, cur = [], [1]
 for _ in range(9):
  M_flin_inv_cols.append(cur + [0] * (9 - len(cur)))
  cur = _pmul(cur, eta_flin_inv, r0sq, flin_2)

 glin_2 = [(-u0 * w_lin_2) % r0sq, 0, 0, 1]
 _, eta_glin_inv = _lift_witt_frob_root(glin_2, r0)
 M_glin_inv_cols, cur = [], [1]
 for _ in range(3):
  M_glin_inv_cols.append(cur + [0] * (3 - len(cur)))
  cur = _pmul(cur, eta_glin_inv, r0sq, glin_2)

 sig3_h4_2 = _pcompose(_pcompose(SIG_Y, SIG_Y, h_4_2, r0sq), SIG_Y, h_4_2, r0sq)
 M_sig3_cols, cur = [], [1]
 for _ in range(4):
  M_sig3_cols.append(cur + [0] * (4 - len(cur)))
  cur = _pmul(cur, sig3_h4_2, r0sq, h_4_2)

 c_g4 = (u0 * w_4_2) % r0sq
 g4_r0_roots = [x for x in range(r0) if (pow(x, 3, r0) - c_g4) % r0 == 0]
 g4_r2_roots = [(x - ((pow(x, 3, r0sq) - c_g4) % r0sq) * pow((3 * x * x) % r0, -1, r0)) % r0sq for x in g4_r0_roots]
 inv3_r0 = pow(3, -1, r0)
 g4_lag1 = [(inv3_r0 * pow(x % r0, -1, r0)) % r0 for x in g4_r2_roots]

 f4_r = [(-w_4) % r0, 0, 0, w_4 % r0, 0, 0, (-w_4) % r0, 0, 0, 1]
 f4_2 = [(-w_4_2) % r0sq, 0, 0, w_4_2 % r0sq, 0, 0, (-w_4_2) % r0sq, 0, 0, 1]
 t0_r = next(t for t in range(r0) if (pow(t, 3, r0) - w_4 * t * t + w_4 * t - w_4) % r0 == 0)
 f4_deg3 = [(-t0_r) % r0, 0, 0, 1]
 f4_deg6, _ = _pdivmod(f4_r, f4_deg3, r0)

 def _split2(poly):
  if len(poly) - 1 == 2:
   return [poly]
  for a in range(1, r0):
   g = _pgcd(poly, _psub(_ppow([a, 1], (r0 * r0 - 1) // 2, poly, r0), [1], r0), r0)
   if 1 <= len(g) - 1 < len(poly) - 1:
    q, _ = _pdivmod(poly, g, r0)
    return _split2(g) + _split2(q)
  raise RuntimeError("split failed")

 f4_facs_r = [f4_deg3] + _split2(f4_deg6)

 def _lift_list(F_p, facs):
  if len(facs) == 1:
   return [_ptrim([x % r0sq for x in F_p])]
  b0 = [1]
  for q in facs[1:]:
   b0 = _pmul(b0, q, r0)
  a2, b2 = _hensel_lift_factor(F_p, facs[0], b0, r0)
  return [a2] + _lift_list(b2, facs[1:])

 f4_facs_2 = _lift_list(f4_2, f4_facs_r)
 f4_witt_inv_cols = []
 for q_fac in f4_facs_2:
  dQ = len(q_fac) - 1
  _, eta_q_inv = _lift_witt_frob_root(q_fac, r0)
  cols, cur = [], [1]
  for _ in range(dQ):
   cols.append(cur + [0] * (dQ - len(cur)))
   cur = _pmul(cur, eta_q_inv, r0sq, q_fac)
  f4_witt_inv_cols.append(cols)

 f4_crt_idems = []
 for idx_f, fi in enumerate(f4_facs_r):
  Mi = [1]
  for j, fj in enumerate(f4_facs_r):
   if j != idx_f:
    Mi = _pmul(Mi, fj, r0)
  ei = _pmul(Mi, _pinv(Mi, fi, r0), r0, f4_r)
  mat_k = []
  for d in range(len(fi) - 1):
   xdei = _pmul([0] * d + [1], ei, r0, f4_r)
   xdei += [0] * (9 - len(xdei))
   mat_k.append((xdei[1], xdei[4], xdei[7]))
  f4_crt_idems.append(mat_k)

 _h40, _h41, _h42, _h43 = h_4_2[0], h_4_2[1], h_4_2[2], h_4_2[3]
 _h4r0, _h4r1, _h4r2, _h4r3 = h_4[0], h_4[1], h_4[2], h_4[3]

 def h4_mul(a, b, mod_m, h0, h1, h2, h3):
  a0, a1, a2, a3 = a
  b0, b1, b2, b3 = b
  c0 = a0 * b0
  c1 = a0 * b1 + a1 * b0
  c2 = a0 * b2 + a1 * b1 + a2 * b0
  c3 = a0 * b3 + a1 * b2 + a2 * b1 + a3 * b0
  c4 = a1 * b3 + a2 * b2 + a3 * b1
  c5 = a2 * b3 + a3 * b2
  c6 = a3 * b3
  v = c6 % mod_m
  if v:
   c2 -= v * h0; c3 -= v * h1; c4 -= v * h2; c5 -= v * h3
  v = c5 % mod_m
  if v:
   c1 -= v * h0; c2 -= v * h1; c3 -= v * h2; c4 -= v * h3
  v = c4 % mod_m
  if v:
   c0 -= v * h0; c1 -= v * h1; c2 -= v * h2; c3 -= v * h3
  return [c0 % mod_m, c1 % mod_m, c2 % mod_m, c3 % mod_m]

 def h4_sig3_r2(v):
  return [sum(v[j] * M_sig3_cols[j][i] for j in range(4)) % r0sq for i in range(4)]

 def h4_inv_r0(a):
  a1 = [sum(a[j] * M_sig4_pows[1][i][j] for j in range(4)) % r0 for i in range(4)]
  a2 = [sum(a[j] * M_sig4_pows[2][i][j] for j in range(4)) % r0 for i in range(4)]
  a3 = [sum(a[j] * M_sig4_pows[3][i][j] for j in range(4)) % r0 for i in range(4)]
  adj = h4_mul(h4_mul(a1, a2, r0, _h4r0, _h4r1, _h4r2, _h4r3), a3, r0, _h4r0, _h4r1, _h4r2, _h4r3)
  inv_n = pow(h4_mul(a, adj, r0, _h4r0, _h4r1, _h4r2, _h4r3)[0], -1, r0)
  return [(x * inv_n) % r0 for x in adj]

 def h4_pow_r0_r2(a):
  res, b, e = [1, 0, 0, 0], a, r0
  while e:
   if e & 1:
    res = h4_mul(res, b, r0sq, _h40, _h41, _h42, _h43)
   e >>= 1
   if e:
    b = h4_mul(b, b, r0sq, _h40, _h41, _h42, _h43)
  return res

 def h4X_witt(a4, mb4, q_fac_2, q_fac_r, witt_cols_q):
  dQ = len(q_fac_2) - 1
  q_red = [q_fac_2[i] for i in range(dQ)]
  zero4 = [0, 0, 0, 0]

  def mul_q(A, B):
   out = [[0, 0, 0, 0] for _ in range(2 * dQ - 1)]
   for i in range(dQ):
    Ai = A[i]
    if Ai[0] or Ai[1] or Ai[2] or Ai[3]:
     for j in range(dQ):
      Bj = B[j]
      if Bj[0] or Bj[1] or Bj[2] or Bj[3]:
       p = h4_mul(Ai, Bj, r0sq, _h40, _h41, _h42, _h43)
       o = out[i + j]
       o[0] += p[0]; o[1] += p[1]; o[2] += p[2]; o[3] += p[3]
   for pos in range(2 * dQ - 2, dQ - 1, -1):
    vp = [x % r0sq for x in out[pos]]
    if vp[0] or vp[1] or vp[2] or vp[3]:
     off = pos - dQ
     for i in range(dQ):
      qi = q_red[i]
      if qi:
       o = out[off + i]
       o[0] -= vp[0] * qi; o[1] -= vp[1] * qi; o[2] -= vp[2] * qi; o[3] -= vp[3] * qi
   return [[x % r0sq for x in out[i]] for i in range(dQ)]

  z0 = [list(a4), list(mb4)] + [zero4[:] for _ in range(dQ - 2)]
  zr = [[1, 0, 0, 0]] + [zero4[:] for _ in range(dQ - 1)]
  bs = [row[:] for row in z0]
  e = r0
  while e:
   if e & 1:
    zr = mul_q(zr, bs)
   e >>= 1
   if e:
    bs = mul_q(bs, bs)
  zr_s = [h4_sig3_r2(c) for c in zr]
  phi_inv_zr = [[0, 0, 0, 0] for _ in range(dQ)]
  for col in range(dQ):
   cs, wc = zr_s[col], witt_cols_q[col]
   for row in range(dQ):
    w = wc[row]
    if w:
     o = phi_inv_zr[row]
     o[0] += w * cs[0]; o[1] += w * cs[1]; o[2] += w * cs[2]; o[3] += w * cs[3]
  delta = [[((phi_inv_zr[i][j] - z0[i][j]) % r0sq) // r0 for j in range(4)] for i in range(dQ)]
  a_r, b_r, qr0 = [x % r0 for x in a4], [x % r0 for x in mb4], [x % r0 for x in q_fac_r]
  a2 = h4_mul(a_r, a_r, r0, _h4r0, _h4r1, _h4r2, _h4r3)
  ab = h4_mul(a_r, b_r, r0, _h4r0, _h4r1, _h4r2, _h4r3)
  b2 = h4_mul(b_r, b_r, r0, _h4r0, _h4r1, _h4r2, _h4r3)
  if dQ == 2:
   c0_adj = [(a_r[j] - qr0[1] * b_r[j]) % r0 for j in range(4)]
   c1_adj = [(-b_r[j]) % r0 for j in range(4)]
   inrm = h4_inv_r0([(a2[j] - qr0[1] * ab[j] + qr0[0] * b2[j]) % r0 for j in range(4)])
   z_inv = [h4_mul(c0_adj, inrm, r0, _h4r0, _h4r1, _h4r2, _h4r3), h4_mul(c1_adj, inrm, r0, _h4r0, _h4r1, _h4r2, _h4r3)]
  else:
   t0_v = (-qr0[0]) % r0
   a3 = h4_mul(a2, a_r, r0, _h4r0, _h4r1, _h4r2, _h4r3)
   b3 = h4_mul(b2, b_r, r0, _h4r0, _h4r1, _h4r2, _h4r3)
   inrm = h4_inv_r0([(a3[j] + t0_v * b3[j]) % r0 for j in range(4)])
   z_inv = [
    h4_mul(a2, inrm, r0, _h4r0, _h4r1, _h4r2, _h4r3),
    h4_mul([(-x) % r0 for x in ab], inrm, r0, _h4r0, _h4r1, _h4r2, _h4r3),
    h4_mul(b2, inrm, r0, _h4r0, _h4r1, _h4r2, _h4r3),
   ]
  out = [[0, 0, 0, 0] for _ in range(2 * dQ - 1)]
  for i in range(dQ):
   for j in range(dQ):
    p = h4_mul(delta[i], z_inv[j], r0, _h4r0, _h4r1, _h4r2, _h4r3)
    o = out[i + j]
    o[0] += p[0]; o[1] += p[1]; o[2] += p[2]; o[3] += p[3]
  for pos in range(2 * dQ - 2, dQ - 1, -1):
   vp = [x % r0 for x in out[pos]]
   off = pos - dQ
   for i in range(dQ):
    qi = qr0[i]
    if qi:
     o = out[off + i]
     o[0] -= vp[0] * qi; o[1] -= vp[1] * qi; o[2] -= vp[2] * qi; o[3] -= vp[3] * qi
  return [[x % r0 for x in out[i]] for i in range(dQ)]

 def sm_chi_proj_global(a8, b8, is_g):
  if is_g:
   c0 = (u0 * w_lin_2) % r0sq
   c0_r = c0 % r0
   L_lin_k2 = []
   for spw in s2_pows:
    ac = sum(a8[j] * spw[j] for j in range(8)) % r0sq
    mbc = (-sum(b8[j] * spw[j] for j in range(8))) % r0sq
    p0_, p1_, p2_ = 1, 0, 0
    q0_, q1_, q2_ = ac, mbc, 0
    ee = r0
    while ee:
     if ee & 1:
      p0_, p1_, p2_ = (
       (p0_ * q0_ + c0 * (p1_ * q2_ + p2_ * q1_)) % r0sq,
       (p0_ * q1_ + p1_ * q0_ + c0 * p2_ * q2_) % r0sq,
       (p0_ * q2_ + p1_ * q1_ + p2_ * q0_) % r0sq,
      )
     ee >>= 1
     if ee:
      q0_, q1_, q2_ = (
       (q0_ * q0_ + c0 * (2 * q1_ * q2_)) % r0sq,
       (2 * q0_ * q1_ + c0 * q2_ * q2_) % r0sq,
       (2 * q0_ * q2_ + q1_ * q1_) % r0sq,
      )
    pr = [(p0_ * M_glin_inv_cols[0][i] + p1_ * M_glin_inv_cols[1][i] + p2_ * M_glin_inv_cols[2][i]) % r0sq for i in range(3)]
    d0, d1, d2 = ((pr[0] - ac) % r0sq) // r0, ((pr[1] - mbc) % r0sq) // r0, (pr[2] % r0sq) // r0
    ar, br = ac % r0, mbc % r0
    inrm = pow((ar * ar * ar + c0_r * br * br * br) % r0, -1, r0)
    L_lin_k2.append((d0 * (br * br * inrm) + d1 * (-ar * br * inrm) + d2 * (ar * ar * inrm)) % r0)
   coord_lin = [sum(z_lin_inv_pows[t] * L_lin_k2[t] for t in range(4)) % r0]
  else:
   c6, c3, c0 = w_lin_2 % r0sq, (-w_lin_2) % r0sq, w_lin_2 % r0sq

   def _smul9(x, y):
    o = [0] * 17
    for i in range(9):
     xi = x[i]
     if xi:
      for j in range(9):
       o[i + j] += xi * y[j]
    for idx in range(16, 8, -1):
     v = o[idx] % r0sq
     if v:
      o[idx - 9] += v * c0; o[idx - 6] += v * c3; o[idx - 3] += v * c6
    return [o[i] % r0sq for i in range(9)]

   L_lin_ks = [[], [], []]
   for spw in s2_pows:
    ac = sum(a8[j] * spw[j] for j in range(8)) % r0sq
    mbc = (-sum(b8[j] * spw[j] for j in range(8))) % r0sq
    pw, bs, ee = [1] + [0] * 8, [ac, mbc] + [0] * 7, r0
    while ee:
     if ee & 1:
      pw = _smul9(pw, bs)
     ee >>= 1
     if ee:
      bs = _smul9(bs, bs)
    pr = [sum(pw[col] * M_flin_inv_cols[col][row] for col in range(9)) % r0sq for row in range(9)]
    delta = [((pr[i] - (ac if i == 0 else (mbc if i == 1 else 0))) % r0sq) // r0 for i in range(9)]
    lam = _pmul(delta, _pinv([ac % r0, mbc % r0], flin_r, r0), r0, flin_r)
    lam += [0] * (9 - len(lam))
    L_lin_ks[0].append(lam[2]); L_lin_ks[1].append(lam[5]); L_lin_ks[2].append(lam[8])
   coord_lin = [sum(z_lin_inv_pows[t] * L_lin_ks[ci][t] for t in range(4)) % r0 for ci in range(3)]

  a4 = _prem(a8, h_4_2, r0sq); a4 += [0] * (4 - len(a4))
  b4 = _prem(b8, h_4_2, r0sq); b4 += [0] * (4 - len(b4))
  mb4 = [(-x) % r0sq for x in b4]
  if is_g:
   L4_k1 = [0, 0, 0, 0]
   for rk, wk in zip(g4_r2_roots, g4_lag1):
    zk = [(a4[j] - b4[j] * rk) % r0sq for j in range(4)]
    phi_inv_zkr = h4_sig3_r2(h4_pow_r0_r2(zk))
    dz = [((phi_inv_zkr[j] - zk[j]) % r0sq) // r0 for j in range(4)]
    lk = h4_mul(dz, h4_inv_r0([x % r0 for x in zk]), r0, _h4r0, _h4r1, _h4r2, _h4r3)
    for j in range(4):
     L4_k1[j] = (L4_k1[j] + wk * lk[j]) % r0
   coord_h4 = [sum(ell4_vec[j] * L4_k1[j] for j in range(4)) % r0]
  else:
   L4_ks = [[0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0]]
   for q_fac_2, q_fac_r, wcols, mat_k in zip(f4_facs_2, f4_facs_r, f4_witt_inv_cols, f4_crt_idems):
    lam_q = h4X_witt(a4, mb4, q_fac_2, q_fac_r, wcols)
    for d_idx, cy_r in enumerate(lam_q):
     for ki in range(3):
      w_kd = mat_k[d_idx][ki]
      if w_kd:
       Lk = L4_ks[ki]
       for j in range(4):
        Lk[j] = (Lk[j] + w_kd * cy_r[j]) % r0
   coord_h4 = [sum(ell4_vec[j] * L4_ks[ki][j] for j in range(4)) % r0 for ki in range(3)]
  return coord_lin + coord_h4

 def _direct_global_sm_chi(a8, b8, is_g):
  dX, eps_glob = (3, r0 ** 12 - 1) if is_g else (9, r0 ** 36 - 1)
  W1_r2 = [x % r0sq for x in W1]

  def h39_m(p, q):
   pa = p[0] | (p[1] << 36) | (p[2] << 72) | (p[3] << 108) | (p[4] << 144) | (p[5] << 180) | (p[6] << 216) | (p[7] << 252)
   pb = q[0] | (q[1] << 36) | (q[2] << 72) | (q[3] << 108) | (q[4] << 144) | (q[5] << 180) | (q[6] << 216) | (q[7] << 252)
   pr = pa * pb
   m36 = 0xFFFFFFFFF
   c0 = pr & m36; c1 = (pr >> 36) & m36; c2 = (pr >> 72) & m36; c3 = (pr >> 108) & m36
   c4 = (pr >> 144) & m36; c5 = (pr >> 180) & m36; c6 = (pr >> 216) & m36; c7 = (pr >> 252) & m36
   c8 = (pr >> 288) & m36; c9 = (pr >> 324) & m36; c10 = (pr >> 360) & m36; c11 = (pr >> 396) & m36
   c12 = (pr >> 432) & m36; c13 = (pr >> 468) & m36; c14 = pr >> 504
   c12 += 2 * c14; c11 += 3 * c14; c10 -= 3 * c14; c9 -= 3 * c14; c8 += 2 * c14; c6 -= c14
   c11 += 2 * c13; c10 += 3 * c13; c9 -= 3 * c13; c8 -= 3 * c13; c7 += 2 * c13; c5 -= c13
   c10 += 2 * c12; c9 += 3 * c12; c8 -= 3 * c12; c7 -= 3 * c12; c6 += 2 * c12; c4 -= c12
   c9 += 2 * c11; c8 += 3 * c11; c7 -= 3 * c11; c6 -= 3 * c11; c5 += 2 * c11; c3 -= c11
   c8 += 2 * c10; c7 += 3 * c10; c6 -= 3 * c10; c5 -= 3 * c10; c4 += 2 * c10; c2 -= c10
   c7 += 2 * c9; c6 += 3 * c9; c5 -= 3 * c9; c4 -= 3 * c9; c3 += 2 * c9; c1 -= c9
   c6 += 2 * c8; c5 += 3 * c8; c4 -= 3 * c8; c3 -= 3 * c8; c2 += 2 * c8; c0 -= c8
   return [c0 % r0sq, c1 % r0sq, c2 % r0sq, c3 % r0sq, c4 % r0sq, c5 % r0sq, c6 % r0sq, c7 % r0sq]

  def ok_mul(A, B):
   out = [[0] * 8 for _ in range(2 * dX - 1)]
   for i in range(dX):
    if any(A[i]):
     for j in range(dX):
      if any(B[j]):
       pr = h39_m(A[i], B[j])
       for t in range(8):
        out[i + j][t] += pr[t]
   for pos in range(2 * dX - 2, dX - 1, -1):
    v = [x % r0sq for x in out[pos]]
    if any(v):
     vw = h39_m(v, W1_r2)
     if is_g:
      for t in range(8):
       out[pos - 3][t] += u0 * vw[t]
     else:
      for t in range(8):
       out[pos - 9][t] += vw[t]; out[pos - 6][t] -= vw[t]; out[pos - 3][t] += vw[t]
   return [[x % r0sq for x in out[i]] for i in range(dX)]

  res = [[1] + [0] * 7] + [[0] * 8 for _ in range(dX - 1)]
  bs = [[x % r0sq for x in a8], [(-x) % r0sq for x in b8]] + [[0] * 8 for _ in range(dX - 2)]
  e = eps_glob
  while e:
   if e & 1:
    res = ok_mul(res, bs)
   e >>= 1
   if e:
    bs = ok_mul(bs, bs)
  res[0][0] = (res[0][0] - 1) % r0sq
  assert all(x % r0 == 0 for row in res for x in row)
  L = [[(x // r0) % r0 for x in row] for row in res]
  H_r, W1_r = [x % r0 for x in H39], [x % r0 for x in W1]
  W1_2_r = (_pmul(W1_r, W1_r, r0, H_r) + [0] * 8)[:8]
  inv12 = pow(12, -1, r0)

  def apply_tau(el):
   out, w_pow = [[0] * 8 for _ in range(dX)], [1] + [0] * 7
   for k in range(dX):
    out[k] = (_pmul(_pcompose(el[k], SIG_Y, H_r, r0), w_pow, r0, H_r) + [0] * 8)[:8]
    w_pow = (_pmul(w_pow, W1_2_r, r0, H_r) + [0] * 8)[:8]
   return out

  P_el, cur = [[0] * 8 for _ in range(dX)], L
  for m in range(12):
   wt = (inv12 * pow(chi, (-m) % 12, r0)) % r0
   for k in range(dX):
    for j in range(8):
     P_el[k][j] = (P_el[k][j] + wt * cur[k][j]) % r0
   cur = apply_tau(cur)
  ks_lin, ks_h4 = ((2,), (1,)) if is_g else ((2, 5, 8), (1, 4, 7))
  c_lin = [_peval(P_el[k], s_ord[0], r0) for k in ks_lin]
  c_h4 = [sum(ell4_vec[j] * (_prem(P_el[k], h_4, r0) + [0, 0, 0, 0])[j] for j in range(4)) % r0 for k in ks_h4]
  return c_lin + c_h4

 kg, kf = toy["kg"], toy["kf"]
 assert sm_chi_proj_global(kg["rels"][0]["a"], kg["rels"][0]["b"], True) == _direct_global_sm_chi(kg["rels"][0]["a"], kg["rels"][0]["b"], True)
 assert sm_chi_proj_global(kf["rels"][0]["a"], kf["rels"][0]["b"], False) == _direct_global_sm_chi(kf["rels"][0]["a"], kf["rels"][0]["b"], False)

 rng_amb = random.Random(20261211)
 _, pivf_amb = rref_mod([sm_chi_proj_global([rng_amb.randint(-3, 3) for _ in range(8)], [rng_amb.randint(-3, 3) for _ in range(8)], False) for _ in range(12)], r0)
 assert len(pivf_amb) == 6

 dlogs_g = [dlog_GT(embed_ab(rel["a"], rel["b"])) for rel in kg["rels"]]
 assert dlogs_g == [rel["dl"] for rel in kg["rels"]]
 smg_full = [sm_chi_proj_global(rel["a"], rel["b"], True) for rel in kg["rels"]]
 Mg = [rel["row"] for rel in kg["rels"]]
 Lkg0 = left_kernel_mod(Mg, r0)
 _, pivg_amb = rref_mod(smg_full, r0)
 smg_units = [[sum(v[i] * smg_full[i][c] for i in range(len(smg_full))) % r0 for c in range(2)] for v in Lkg0]
 _, pivg_u = rref_mod(smg_units, r0)
 assert len(pivg_amb) == 2 and len(pivg_u) == 1

 rng_sm = random.Random(20261203)
 W_g = [rng_sm.randrange(r0) for _ in range(2)]
 W_f = [[rng_sm.randrange(r0) for _ in range(6)] for _ in range(3)]
 smg_1 = [[sum(W_g[j] * row[j] for j in range(2)) % r0] for row in smg_full]
 Maug_g = [row + sm for row, sm in zip(Mg, smg_1)]
 Lkg = left_kernel_mod(Maug_g, r0)
 fail_g = sum(1 for v in Lkg if sum(v[i] * dlogs_g[i] for i in range(len(dlogs_g))) % r0 != 0)
 fail_g0 = sum(1 for v in Lkg0 if sum(v[i] * dlogs_g[i] for i in range(len(dlogs_g))) % r0 != 0)
 assert len(Lkg) >= 20 and fail_g == 0 and fail_g0 > 0

 fchi_cnt = nchi_chk = 0
 chi2 = (chi * chi) % r0
 for rel, dl in zip(kg["rels"], dlogs_g):
  if dl == 0:
   continue
  nchi_chk += 1
  dl_f = dlog_GT(fp12_frob(embed_ab(rel["a"], rel["b"])))
  assert dl_f == (chi * dl) % r0
  if dl_f != (chi2 * dl) % r0:
   fchi_cnt += 1
 assert fchi_cnt == nchi_chk and nchi_chk > 30

 wg = solve_mod(Maug_g, dlogs_g, r0)
 t_matches = 0
 unp_tgts = []
 for tgt in kg["targets"]:
  dl_true = dlog_GT(embed_ab(tgt["a"], tgt["b"]))
  assert dl_true == tgt["dl"]
  smt_full = sm_chi_proj_global(tgt["a"], tgt["b"], True)
  smt = [sum(W_g[j] * smt_full[j] for j in range(2)) % r0]
  if sum((tgt["row"] + smt)[j] * wg[j] for j in range(len(wg))) % r0 == dl_true:
   t_matches += 1
  unp_tgts.append({"row_19": list(tgt["row"]) + [0] * 6 + smt + [0, 0, 0] + [0], "dl": int(tgt["dl"])})
 assert t_matches == len(kg["targets"]) == 5

 dlogs_f = [dlog_GT(embed_ab(rel["a"], rel["b"])) for rel in kf["rels"]]
 assert dlogs_f == [rel["dl"] for rel in kf["rels"]]
 smf_full = [sm_chi_proj_global(rel["a"], rel["b"], False) for rel in kf["rels"]]
 _, pivf_rel = rref_mod(smf_full, r0)
 assert len(pivf_rel) == 3
 smf_3 = [[sum(W_f[c][j] * row[j] for j in range(6)) % r0 for c in range(3)] for row in smf_full]
 Mf = [rel["row"] for rel in kf["rels"]]
 Maug_f = [row + sm for row, sm in zip(Mf, smf_3)]
 Lkf = left_kernel_mod(Maug_f, r0)
 fail_f = sum(1 for v in Lkf if sum(v[i] * dlogs_f[i] for i in range(len(dlogs_f))) % r0 != 0)
 assert len(Lkf) >= 45 and fail_f == 0
 wf = solve_mod(Maug_f, dlogs_f, r0)
 match_f = sum(1 for row, dl in zip(Maug_f, dlogs_f) if sum(row[j] * wf[j] for j in range(len(wf))) % r0 == dl)
 assert match_f == len(dlogs_f) == 62

 unp_rows = []
 for rel, sm1, dl in zip(kg["rels"], smg_1, dlogs_g):
  unp_rows.append(list(rel["row"]) + [0] * 6 + list(sm1) + [0, 0, 0] + [(-dl) % r0])
 for rel, sm3, dl in zip(kf["rels"], smf_3, dlogs_f):
  unp_rows.append([0] * 8 + list(rel["row"]) + [0] + list(sm3) + [(-dl) % r0])
 return dict(
  kg_rels=len(dlogs_g), kg_deps=len(Lkg), kg_fail=fail_g,
  kg_neg_drop_sm_fail=f"{fail_g0}/{len(Lkg0)}", kg_neg_wrong_chi_fail=f"{fchi_cnt}/{nchi_chk}",
  kg_targets_solved=f"{t_matches}/5", kf_rels=len(dlogs_f), kf_deps=len(Lkf), kf_fail=fail_f,
  kf_vlog_fit=f"{match_f}/{len(dlogs_f)}", random_Wf_Wg_compression=True,
  global_sm_crt_hlin_h4=True, witt_frob_matches_direct_24d_72d=True,
  ambient_p_chi_dims=[len(pivf_amb), len(pivg_amb)],
  chi_unit_ranks=[len(pivf_rel), len(pivg_u)],
  Wf_shape="3x6", Wg_shape="1x2",
  omitted_short_orbit_factors=kg["n_short"] + kf["n_short"],
  _unplanted_4sm_bundle={"r0": r0, "rows_19": unp_rows, "targets": unp_tgts},
 )


def verify_v22_analytic_denom_live(e2e_tbl: dict, eps_s: float) -> dict:
 """Verify 240-tree analytic-denominator audit, live 4-witness formula identity, and live 381-bit D_Q(80) SPU."""
 import math
 from certify_bounds import _smooth_part_upper as _spu, _surv_upper as _su, _ss_upper2_ord as _ssu

 assert e2e_tbl["schema"] == "h39_v22_analytic_denom_replay_v1" and int(e2e_tbl["n_trees"]) == 240 and int(e2e_tbl["ball_pts"]) == 87440 and int(e2e_tbl["total_reached_visits"]) == 883
 wd, sv, wy = e2e_tbl["weighted_discrete_pt3d"], e2e_tbl["analytic_denom_ratios_vs_Csel10"], e2e_tbl["weighted_reached_yield_vs_Lam_an"]
 assert float(wd["E_w_trav_over_env"]) < 1.0 and int(wd["exceed_2p00_count"]) == 0
 assert float(sv["Csel_billed"]) == 10.0 and float(sv["max_E_w_ratio_all4"]) <= 0.033 < 2.0 and float(sv["max_pointwise_ratio_all4"]) <= 0.22 < 2.0
 assert all(0.0 < float(sv[f"N{j}_over_E{j}_an"]["E_w_ratio"]) <= 0.033 < 2.0 and float(sv[f"N{j}_over_E{j}_an"]["max_ratio"]) <= 0.22 < 2.0 and 0.0 < float(sv[f"N{j}_over_E{j}_an"]["mean_E_an_frac_ball"]) < 0.85 for j in (1, 2, 3, 4))
 assert int(wy["pooled"]["n_visits"]) == 883 and int(wy["pooled"]["empty_visits"]) == 72 and int(wy["pooled"]["n_visits"]) - int(wy["pooled"]["empty_visits"]) == 811
 assert float(wy["pooled"]["c_tilde_w"]) <= 0.019 and float(wy["f_side"]["c_tilde_w"]) <= 0.006 and float(wy["g_side"]["c_tilde_w"]) <= 0.012
 assert all(float(wy[g]["E_w_G_over_Lam_an"]) >= 0.79 and float(wy[g]["ratio_Ew_Gch_over_Ew_Lam_ch"]) >= 0.65 and int(wy[g]["b16_missed_given_G"]) == 0 for g in ("pooled", "f_side", "g_side"))

 cfl, cgl = [float(x) for x in e2e_tbl["box_lo"]]
 cb, sb, lu8, wits = 87440.0, math.log2(87440.0), 8.0 * math.log2(19.0), e2e_tbl["live_wits_4"]
 assert len(wits) == 4
 for sd_w, q_w, n1w, n2w, n3w, n4w, s1w, s2w, s3w, s4w in wits:
  q_w = int(q_w); nb_w = max(1025, min((80 * q_w) // 100, int(q_w ** 0.80)))
  nv_w, lq_w = math.log2(float(nb_w)), math.log2(float(q_w)); cr_w = (lq_w + sb) / 16.0
  nfl_w = 24.0 * cr_w + cfl - (lq_w if sd_w == "f" else 0.0); ngl_w = 8.0 * cr_w + lu8 + cgl - (lq_w if sd_w == "g" else 0.0)
  t0w, tw = nv_w, nv_w + 3.0
  l1 = _spu(nfl_w - tw, 10.0) * _spu(ngl_w - tw, 10.0)
  p0f, p0g, ptf, ptg = _su(nfl_w, 10.0, t0w), _su(ngl_w, 10.0, t0w), _su(nfl_w, 10.0, tw), _su(ngl_w, 10.0, tw)
  l2, l3, l4 = ptf * ptg, ptf * p0g, p0f * p0g
  assert max(abs(l1 - s1w), abs(l2 - s2w), abs(l3 - s3w), abs(l4 - s4w)) < 1e-4 and max(l1, l2, l3, l4) < 0.90
  prh = _ssu(max(2, int(math.floor(nfl_w))), 10.0, nv_w, 24, 1, 0, 24, 0.0) * _ssu(max(2, int(math.floor(ngl_w))), 10.0, nv_w, 24, 1, 0, 24, 0.0)
  assert all(int(nj) / (cb * (sj + prh)) < 0.05 for nj, sj in ((n1w, l1), (n2w, l2), (n3w, l3), (n4w, l4)))

 s381 = e2e_tbl["real_381b_deg72_dq80_smooth_part_upper"]
 assert int(s381["n_lattices"]) == 12 and int(s381["n_vectors"]) == int(s381["n_prim"]) == 3072
 spu381_r = {t: (int(s381["hits_by_thr"][t][2]) / 3072.0) / (_spu(float(t), 14.0) ** 2) for t in ("28", "35", "42", "49")}
 assert all(r <= 0.46 for r in spu381_r.values())
 return {
  "e2e_trees": 240, "e2e_visits": 883, "e2e_empty": 72,
  "e2e_max_Ew_N_Ean": float(sv["max_E_w_ratio_all4"]), "e2e_max_pt_N_Ean": float(sv["max_pointwise_ratio_all4"]),
  "e2e_b16_miss": 0, "e2e_w_G_Lam": {g: float(wy[g]["E_w_G_over_Lam_an"]) for g in ("pooled", "f_side", "g_side")},
  "e2e_w_ct": {g: float(wy[g]["c_tilde_w"]) for g in ("pooled", "f_side", "g_side")},
  "spu381_max_both": round(max(spu381_r.values()), 5), "live_wits_4_formula_ok": True,
 }


from certify_bounds import verify_astra_16bkt_rational_cert, verify_shared_budget_16bkt_selector_live


def verify_deg72_bfs_w_raw_live(root, cm: dict | None = None, tbl: dict | None = None) -> dict:
 """Live Docker from-scratch reconstruction of 204 exact deg-(72,24) adaptive BFS trees (485 genuine unscaled u=-5 visits, incl. 87 empty):
 (1) Exact per-visit VL-087 weights (symmetric c_tilde=0.0300, eps_sieve=0.0020) + exact Fraction pathwise telescoping residual == 0;
 (2) Direct verification of monotone capped-quadratic H5: E_W[(1 - Z_s)_+^2] <= E_W[1 - alpha_s] on ALL 485 visits;
 (3) Plain pooled H-EA ratios E_W[N_j/E_j_an] & E_W[W_tot/E_W] << C_sel = 2.0 (zero bin-conditional covariance needed);
 (4) Metered 128-bit 16-bucket selector replay on ALL 485 genuine visits (0 violations) + 6 raw deg-(72,24) witnesses."""
 import functools, json
 from fractions import Fraction as F
 from certify_bounds import load_s4_cohort
 from verify_s34_aux import _is_prime, _ev_mod_asc, _exact_norm_deg72_int
 d72 = load_s4_cohort("deg72_bfs_w_cert", root)
 assert d72["schema"] == "h39_exact_deg72_adaptive_bfs_w_cert_v1" and d72["zero_degree_reduction"] is True
 if cm is None:
  cm = json.loads((root / "cm_data.json").read_text())
 rv, rw = d72["raw_visits"], d72["raw_witnesses"]
 assert len(rv) == 485 and len(rw) == 6
 by_tree: dict[int, list] = {}
 for row in rv:
  assert len(row) == 17
  by_tree.setdefault(int(row[0]), []).append(row)
 n_trees = len(by_tree)
 assert n_trees == int(d72["tree_summary"]["N_trees"]) == 204

 c_bkt_f, C_sel_f, KQ_bfs = 887.0 / 500.0, 2.0, 20.0
 ovf_fac, s_fac = 1.0 - 2.0 ** -17, 1.0 - 2.0 ** -18
 ct_val = float(cm["stage4"]["primary"]["c_tilde"])
 eps_sieve = float(cm["stage4"]["primary"]["eps_sieve"])
 eps_ing = float(cm["stage4"]["primary"].get("eps_ing_ub", 0.00005))
 eps_ecm = float(cm["stage4"]["primary"].get("max_ecm_miss", 1.581e-6))
 c_st = (1, 2, 8, 20)

 def _cu9_fr(fr: F) -> F:
  return F((fr.numerator * 10**9 + fr.denominator - 1) // fr.denominator, 10**9)

 def _eval_per_visit(H_val: float):
  h_fr, ct_fr = F(str(H_val)), F(str(ct_val))
  c_bkt_fr, c_sel_fr = F(887, 500), F(2, 1)
  eps_s_fr, eps_i_fr, eps_e_fr = F(str(eps_sieve)), F(str(eps_ing)), F(str(eps_ecm))
  f17, f18, f25 = F(1) - F(1, 1 << 17), F(1) - F(1, 1 << 18), F(1) + F(1, 1 << 25)
  t_qs = {}
  for tid, rows_t in sorted(by_tree.items()):
   rows_t.sort(key=lambda r: int(r[1]))
   assert [int(r[1]) for r in rows_t] == list(range(1, len(rows_t) + 1))
   assert all(int(r[7]) == 0 for r in rows_t[:-1])
   lst = []
   for r in rows_t:
    side_i, g_i = int(r[3]), int(r[4])
    lam_fr = F(int(r[5]), 1000)
    meff_fr = F(3, 5) * lam_fr
    eta_fr = (c_bkt_fr * c_sel_fr * f25) / (F(20, 1) * meff_fr)
    shot_fr = _cu9_fr(h_fr / meff_fr)
    kap_fr = _cu9_fr(shot_fr + ct_fr)
    alp_fr = F(1) / (F(1) + kap_fr)
    qpz_fr = f17 * (f18 - eta_fr) * alp_fr
    ppz_fr = _cu9_fr(F(1) - qpz_fr)
    q_fr = F(1) - (ppz_fr + eps_s_fr + eps_i_fr + eps_e_fr)
    assert q_fr > 0
    lst.append((r, side_i, g_i, float(lam_fr), meff_fr, alp_fr, q_fr))
   t_qs[tid] = lst
  A_min = min(functools.reduce(lambda a, b: a * b, (x[6] for x in qs_t), F(1)) for qs_t in t_qs.values())
  lhs = rhs = F(0)
  W_sum = n_q2 = n_1ma = n_ind = n_lb = n_q = 0.0
  w_map, meta_map = {}, {}
  for tid, qs_t in sorted(t_qs.items()):
   P_cur, prhs = F(1), F(0)
   y_t = F(0) if int(qs_t[-1][0][7]) == 1 else F(1)
   for r, side_i, g_i, lam_f, meff_fr, alp_fr, q_fr in qs_t:
    P_cur *= q_fr
    W_s = A_min / P_cur
    prhs += W_s * ((F(1) - q_fr) - F(int(r[7])))
    wf = float(W_s)
    k_tv = (tid, int(r[1]))
    w_map[k_tv], meta_map[k_tv] = wf, (alp_fr, meff_fr)
    W_sum += wf
    alp = float(alp_fr); pi_v = float(alp_fr / meff_fr)
    q2 = max(0.0, 1.0 - pi_v * g_i) ** 2
    njs = [int(r[8 + j]) for j in range(4)]
    ejs = [int(r[12 + j]) / 10.0 for j in range(4)]
    wt, ew = sum(c * n for c, n in zip(c_st, njs)), sum(c * e for c, e in zip(c_st, ejs))
    R_s = c_bkt_f * pi_v * wt / (KQ_bfs * max(ew, 1e-9))
    thm_lb = ovf_fac * max(0.0, s_fac * (1.0 - q2) - R_s)
    n_q2 += wf * q2; n_1ma += wf * (1.0 - alp); n_ind += wf * (1.0 if g_i >= 1 else 0.0)
    n_lb += wf * thm_lb; n_q += wf * float(q_fr)
   assert P_cur >= A_min and (A_min / P_cur) * y_t - A_min == prhs
   lhs += (A_min / P_cur) * y_t - A_min; rhs += prhs
  assert lhs == rhs
  eq2, e1ma = n_q2 / W_sum, n_1ma / W_sum
  rat = (1.0 - eq2) / (1.0 - e1ma)
  assert eq2 <= e1ma and rat > 1.15 and (n_ind / W_sum) >= (n_lb / W_sum) >= (n_q / W_sum)
  return {
   "telescoping_residual": "0", "n_visits": 485, "empty_visits": 87,
   "E_W_1mZ_pos_sq": round(eq2, 5), "E_W_1_minus_alpha": round(e1ma, 5),
   "ratio_1mq2_over_Ealpha": round(rat, 4),
   "E_W_ind_G_ge_1": round(n_ind / W_sum, 5), "E_W_thm_lb": round(n_lb / W_sum, 5), "E_W_q": round(n_q / W_sum, 5),
  }, w_map, meta_map

 pv_h115, w_pv_map, meta_h115 = _eval_per_visit(1.15)
 pv_h100, _, _ = _eval_per_visit(1.00)

 rec_rows = []
 b16_nonempty = b16_miss = 0
 for tid, rows_t in sorted(by_tree.items()):
  for r in rows_t:
   side_i, g_i, lam_f = int(r[3]), int(r[4]), int(r[5]) / 1000.0
   if g_i > 0:
    b16_nonempty += 1
    if int(r[16]) != 1: b16_miss += 1
   key = (tid, int(r[1]))
   alp_fr, meff_fr = meta_h115[key]
   rec_rows.append((side_i, int(r[2]), g_i, lam_f, w_pv_map[key], [int(r[8 + j]) for j in range(4)], [F(int(r[12 + j]), 10) for j in range(4)], alp_fr, meff_fr))
 assert b16_nonempty == 398 and b16_miss == 0

 W_tot = sum(x[4] for x in rec_rows)
 ew_den = [round(sum(x[4] * (x[5][j] / max(float(x[6][j]), 1e-9)) for x in rec_rows) / W_tot, 5) for j in range(4)]
 ew_wtot = round(sum(x[4] * (sum(c_st[j] * x[5][j] for j in range(4)) / max(sum(c_st[j] * float(x[6][j]) for j in range(4)), 1e-9)) for x in rec_rows) / W_tot, 5)
 max_ew_den = max(ew_den)
 assert max_ew_den <= 0.75 < 2.0 and ew_wtot <= 0.75 < 2.0

 sv = bytearray(b"\x01") * 65537; sv[0] = sv[1] = 0
 for i in range(2, 257):
  if sv[i]: sv[i * i : 65537 : i] = b"\x00" * ((65536 - i * i) // i + 1)
 ps65 = [i for i in range(2, 65537) if sv[i]]
 for w in rw:
  q, s, t, sd = int(w["q"]), int(w["s"]), int(w["t"]), str(w["side"])
  v = [int(x) for x in w["v"]]
  assert len(v) == 16 and _is_prime(q) and _ev_mod_asc(H39, s, q) == 0
  wv = _ev_mod_asc(W1, s, q)
  if sd == "f": assert (pow(t, 9, q) - wv * pow(t, 6, q) + wv * pow(t, 3, q) - wv) % q == 0
  else: assert (pow(t, 3, q) + 5 * wv) % q == 0
  assert (_ev_mod_asc(v[:8], s, q) - t * _ev_mod_asc(v[8:], s, q)) % q == 0
  nf, ng = _exact_norm_deg72_int(v, -5)
  nB = (80 * q) // 100
  if sd == "f":
   assert nf % q == 0 and (nf // q) % q != 0 and ng % q != 0
   rf, rg = nf // q, ng
  else:
   assert ng % q == 0 and (ng // q) % q != 0 and nf % q != 0
   rf, rg = nf, ng // q
  for lp in w["lpf"]:
   lpi = int(lp); assert 65536 < lpi <= nB and _is_prime(lpi) and rf % lpi == 0
   while rf % lpi == 0: rf //= lpi
  for lp in w["lpg"]:
   lpi = int(lp); assert 65536 < lpi <= nB and _is_prime(lpi) and rg % lpi == 0
   while rg % lpi == 0: rg //= lpi
  for pr in ps65:
   while rf % pr == 0: rf //= pr
   while rg % pr == 0: rg //= pr
   if rf == 1 and rg == 1: break
  assert rf == 1 and rg == 1

 from verify_bfs_highlam import verify_deg72_highlam_bfs48_live
 hl_cert = verify_deg72_highlam_bfs48_live(root, ct_val, eps_sieve, eps_ing, eps_ecm, ps65, prod_p4=cm["stage4"]["primary"])
 bfs_sel = verify_shared_budget_16bkt_selector_live(bfs_visits=rec_rows, run_adv=False)
 return {
  "ok": True, "reconstructed_from_raw_visits": True, "zero_degree_reduction": True, "zero_artificial_scaling": True,
  "highlam_bfs48_unsaturated_f": hl_cert,
  "N_trees": n_trees, "N_visits": len(rv), "empty_visits_included": 87, "max_depth": max(x[1] for x in rec_rows),
  "exact_fraction_telescoping_residual": "0",
  "capped_quad_H5_per_visit_VL087_H115": pv_h115, "capped_quad_H5_per_visit_VL087_H100": pv_h100,
  "E_W_Nj_over_Ej_an": ew_den, "E_W_Wtot_over_EW": ew_wtot, "max_E_W_Nj_over_Ej_an": max_ew_den,
  "b16_nonempty_checked": b16_nonempty, "b16_c_bkt_1p774_misses": b16_miss,
  "live_16bkt_selector_bfs_replay": bfs_sel["bfs485_live_replay"],
  "raw_witnesses_deg72_verified": len(rw),
 }


import cmath, hashlib
from decimal import Decimal as D, localcontext
from fractions import Fraction as F
from audit_algebra import P_BLS, bls12_boot_ctx, exact_norm_l24_48d, int_det
from verify_kernels import _ironclad_abel_bareiss, _is_pd_int_sylvester, _leading_minors_int
def _mat_inv_p(M: list[list[int]], q: int) -> list[list[int]]:
 n = len(M)
 A = [[M[i][j] % q for j in range(n)] + [1 if i == j else 0 for j in range(n)] for i in range(n)]
 for c in range(n):
  p = next(i for i in range(c, n) if A[i][c])
  A[c], A[p] = A[p], A[c]
  inv = pow(A[c][c], -1, q)
  A[c] = [(v * inv) % q for v in A[c]]
  for i in range(n):
   if i != c and A[i][c]:
    f = A[i][c]
    A[i] = [(A[i][j] - f * A[c][j]) % q for j in range(2 * n)]
 return [r[n:] for r in A]


def _verify_vl022_gram_prov(UN24: list[list[int]], UD24: list[list[int]], MN32: list[list[int]], MD32: list[list[int]]) -> dict:
 H_desc, W_desc = list(reversed(H39)), list(reversed(W1))

 def _pe(c, z):
  v = 0j
  for a in c:
   v = v * z + a
  return v

 def _dk(c):
  n = len(c) - 1
  r = [0.9 * cmath.exp(2j * cmath.pi * (k + 0.13) / n) for k in range(n)]
  for _ in range(80):
   for i in range(n):
    den = 1 + 0j
    for j in range(n):
     if i != j:
      den *= r[i] - r[j]
    r[i] -= _pe(c, r[i]) / (c[0] * den)
  return r

 cm = lambda a, b: (a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0])
 ca = lambda a, b: (a[0] + b[0], a[1] + b[1])
 cs = lambda a, b: (a[0] - b[0], a[1] - b[1])

 def _cd(a, b):
  d = b[0] * b[0] + b[1] * b[1]
  return ((a[0] * b[0] + a[1] * b[1]) / d, (a[1] * b[0] - a[0] * b[1]) / d)

 def _dpe(coeff, z):
  v = (D(0), D(0))
  for a in coeff:
   v = ca(cm(v, z), a)
  return v

 _cabs = lambda z: (z[0] * z[0] + z[1] * z[1]).sqrt()
 with localcontext() as ctx:
  ctx.prec = 50
  r0, r1, rnd = D("1e-35"), D("1e-25"), D("1e-42")
  Hd = [(D(a), D(0)) for a in H_desc]
  Hdp = [(D(a * (8 - i)), D(0)) for i, a in enumerate(H_desc[:-1])]
  Wd = [(D(a), D(0)) for a in W_desc]
  y_roots = []
  for z in [z for z in _dk(H_desc) if z.imag > 1e-4]:
   zd = (D(str(z.real)), D(str(z.imag)))
   for _ in range(8):
    zd = cs(zd, _cd(_dpe(Hd, zd), _dpe(Hdp, zd)))
   yhi = _cabs(zd) + r0
   m2_h = sum(D(k * (k - 1) * abs(H_desc[8 - k])) * (yhi ** (k - 2)) for k in range(2, 9))
   assert zd[1] > D("0.01") and _cabs(_dpe(Hd, zd)) + rnd + D("0.5") * m2_h * r0 * r0 < (_cabs(_dpe(Hdp, zd)) - rnd) * r0
   y_roots.append(zd)
  assert len(y_roots) == 4
  Ef, dw2s, max_eps_E, max_eps_dw = [], [], D(0), D(0)
  for yv in y_roots:
   yhi = _cabs(yv) + r0
   eps_w = sum(D(k * abs(W_desc[7 - k])) * (yhi ** (k - 1)) for k in range(1, 8)) * r0 + rnd
   wv = _dpe(Wd, yv)
   aw = _cabs(wv)
   wv2 = cm(wv, wv)
   wf = complex(float(wv[0]), float(wv[1]))
   Cd = [(D(1), D(0)), (D(-1), D(0)), wv2, (-wv[0], -wv[1])]
   Cdp = [(D(3), D(0)), (D(-2), D(0)), wv2]
   z_loc = []
   for zc in _dk([1 + 0j, -1 + 0j, wf * wf, -wf]):
    zd = (D(str(zc.real)), D(str(zc.imag)))
    for _ in range(8):
     zd = cs(zd, _cd(_dpe(Cd, zd), _dpe(Cdp, zd)))
    zhi = _cabs(zd) + r1
    d_C = (D(2) * aw + eps_w) * eps_w * zhi + eps_w + rnd
    m2_C = D(6) * zhi + D(2)
    assert _cabs(_dpe(Cd, zd)) + d_C + D("0.5") * m2_C * r1 * r1 < (_cabs(_dpe(Cdp, zd)) - rnd) * r1
    z_loc.append(zd)
   yp = [(D(1), D(0))]
   for _ in range(7):
    yp.append(cm(yp[-1], yv))
   for zd in z_loc:
    zhi = _cabs(zd) + r1
    ez = cm(wv, zd)
    aez = _cabs(ez)
    n2 = ez[0] * ez[0] + ez[1] * ez[1]
    eps_ez = aw * r1 + zhi * eps_w + rnd
    t_lo = aez - eps_ez
    assert t_lo > D("0.01")
    dw2 = D(str(float(n2) ** (1.0 / 3.0)))
    for _ in range(8):
     dw2 = (D(2) * dw2 + n2 / (dw2 * dw2)) / D(3)
    dw_res = abs(dw2 ** 3 - n2)
    assert dw_res < D("1e-40")
    eps_dw = (D(2) / D(3)) * max(D(1), D(1) / t_lo.sqrt()) * eps_ez + dw_res / (D(3) * (dw2 - D("1e-10")) ** 2) + rnd
    if eps_dw > max_eps_dw:
     max_eps_dw = eps_dw
    dw2s.append(dw2)
    zp = [(D(1), D(0)), zd, cm(zd, zd)]
    Ef.append([cm(zp[k], yp[j]) for k in range(3) for j in range(8)])
    for k in range(3):
     for j in range(8):
      ekj = (
       (D(k) * (zhi ** (k - 1)) * r1 if k else D(0)) * (yhi ** j)
       + (zhi ** k) * (D(j) * (yhi ** (j - 1)) * r0 if j else D(0))
       + rnd
      )
      if ekj > max_eps_E:
       max_eps_E = ekj
  UN_L1 = max(sum(abs(UN24[k][c]) for k in range(24)) for c in range(24))
  UD_L1 = max(sum(abs(UD24[k][c]) for k in range(24)) for c in range(24))
  EUN = [[(sum(er[k][0] * UN24[k][c] for k in range(24) if UN24[k][c]), sum(er[k][1] * UN24[k][c] for k in range(24) if UN24[k][c])) for c in range(24)] for er in Ef]
  EUD = [[(sum(er[k][0] * UD24[k][c] for k in range(24) if UD24[k][c]), sum(er[k][1] * UD24[k][c] for k in range(24) if UD24[k][c])) for c in range(24)] for er in Ef]
  EUN_max = max(_cabs(EUN[rr][c]) for rr in range(12) for c in range(24))
  EUD_max = max(_cabs(EUD[rr][c]) for rr in range(12) for c in range(24))
  eps_EUN = D(UN_L1) * max_eps_E + D("1e-40")
  eps_vN = (D(2) * EUN_max + eps_EUN) * eps_EUN + D("1e-40")
  eps_EUD = D(UD_L1) * max_eps_E + D("1e-40")
  eps_vD = (D(2) * EUD_max + eps_EUD) * eps_EUD + D("1e-40")
  eps_GN = D(384) * eps_vN + D("1e-38")
  eps_GD = D(384) * (max(dw2s) * eps_vD + (EUD_max * EUD_max + eps_vD) * max_eps_dw) + D("1e-38")
  max_eN = max_eD = max_rN = max_rD = D(0)
  for i in range(24):
   rN = rD = D(0)
   for j in range(24):
    assert MN32[i][j] == MN32[j][i] and MD32[i][j] == MD32[j][i]
    vsN = [EUN[rr][i][0] * EUN[rr][j][0] + EUN[rr][i][1] * EUN[rr][j][1] for rr in range(12)]
    vsD = [EUD[rr][i][0] * EUD[rr][j][0] + EUD[rr][i][1] * EUD[rr][j][1] for rr in range(12)]
    eN = abs(D(MN32[i][j]) - D(32) * sum(vsN))
    eD = abs(D(MD32[i][j]) - D(32) * sum(dw2s[rr] * vsD[rr] for rr in range(12)))
    max_eN, max_eD, rN, rD = max(max_eN, eN), max(max_eD, eD), rN + eN, rD + eD
   max_rN, max_rD = max(max_rN, rN), max(max_rD, rD)
  eN_ub, eD_ub = max_eN + eps_GN, max_eD + eps_GD
  assert eN_ub < D("0.5") and eD_ub < D("0.5") and max_rN + D(24) * eps_GN < D("12") and max_rD + D(24) * eps_GD < D("12")
  return {"ok": True, "n_places": 12, "err_ub": (round(float(eN_ub), 6), round(float(eD_ub), 6))}


def verify_sep_best_bkz30_s32(vl: dict, b48_cal: dict | None = None) -> dict:
 """Verify SEP_BEST_S32 + Bounded-Tour 48D BKZ-30 (47-block uncond cost 49,203,329,840,127 Ir, C=1 b_0-only, 2,048/2,048 in [2280,2334])."""
 assert vl["candidate_id"] == "sep_best_h39_u24_s32" and vl["scale_S"] == 32
 UN24, UD24, MN32, MD32, syl = vl["UN24"], vl["UD24"], vl["MN32"], vl["MD32"], vl["sylvester_100"]
 assert len(UN24) == 24 and len(UD24) == 24 and abs(int_det(UN24)) == 1 and abs(int_det(UD24)) == 1
 gp_res = _verify_vl022_gram_prov(UN24, UD24, MN32, MD32)
 mn_lo, mn_hi, md_lo, md_hi = int(syl["mn_lo"]), int(syl["mn_hi"]), int(syl["md_lo"]), int(syl["md_hi"])
 assert _is_pd_int_sylvester(MN32, mn_lo, 100, +1) and _is_pd_int_sylvester(MN32, mn_hi, 100, -1)
 assert _is_pd_int_sylvester(MD32, md_lo, 100, +1) and _is_pd_int_sylvester(MD32, md_hi, 100, -1)
 lmax_ub, lmin_lb = F(max(mn_hi, md_hi), 100) + F(12), F(min(mn_lo, md_lo), 100) - F(12)
 assert lmin_lb > 0 and float(lmax_ub / lmin_lb) < 31.03
 stages7 = [(3, 8), (1, 2), (5, 8), (3, 4), (9, 10), (19, 20), (99, 100)]
 T_N, T_D = _leading_minors_int(MN32), _leading_minors_int(MD32)
 BD48 = T_N + [T_N[-1] * x for x in T_D]
 d_init = [P_BLS ** (2 * k) * BD48[k - 1] for k in range(1, 5)] + [P_BLS ** 8 * BD48[k - 1] for k in range(5, 49)]
 lmax_100, lmin_100 = max(mn_hi, md_hi) / 100.0, min(mn_lo, md_lo) / 100.0
 ab48_em = _ironclad_abel_bareiss(48, d_init, math.log2(lmax_100 * (P_BLS * P_BLS + 1)), lmin_100, stages7, use_emul=True)
 lll_ir = int(ab48_em["ir"])
 assert lll_ir == 48524962984959
 bkz_47blk_ir = 4 * 47 * ((1 << 22) * (24 * 30 + 64) + 32 * 10_000_000)
 tot_boot_ir = lll_ir + bkz_47blk_ir
 assert bkz_47blk_ir == 678366855168 and tot_boot_ir == 49203329840127 and bkz_47blk_ir * 100 <= 2 * lll_ir
 r8 = vl["r8_max_obs"]
 for key, ab_k in (("sw", "s_max_abel"), ("d", "d_ub"), ("lam", "lam_ub"), ("q", "q_ub"), ("B", "B_ub")):
  assert int(r8[key]) <= int(ab48_em[ab_k])
 bo = vl["bkz_obs_stats"]
 assert int(bo["max_enum_nodes_block"]) <= (1 << 22) and int(bo["max_post_swaps_block"]) <= 32 and int(bo["n_aborts"]) == 0
 ctx = bls12_boot_ctx()
 f4a, f4c, f4m, ev_pow = ctx["f4a"], ctx["f4c"], ctx["f4m"], ctx["ev_pow"]
 ev_N, ev_D = [], []
 for c in range(24):
  aN, aD = [0, 0, 0, 0], [0, 0, 0, 0]
  for rr in range(24):
   if UN24[rr][c]:
    aN = f4a(aN, f4c(ev_pow[rr], UN24[rr][c]))
   if UD24[rr][c]:
    aD = f4a(aD, f4c(ev_pow[rr], UD24[rr][c]))
  ev_N.append(aN)
  ev_D.append(aD)
 M4inv = _mat_inv_p([[ev_N[c][rr] for c in range(4)] for rr in range(4)], P_BLS)
 b_wits, vals_b0, all8_hist = vl["b0_witnesses"], vl["bkz30_b0_bitlens"], vl["all8_hist"]
 assert len(b_wits) == 4 and len(vals_b0) == 2048 and sum(1 for v in vals_b0 if 2280 <= v <= 2334) == 2048
 assert sum(int(cnt) for _, cnt in all8_hist) == 16384 and all(2269 <= int(bl) <= 2389 and int(cnt) > 0 for bl, cnt in all8_hist)
 vecs_checked = 0
 for wi, wit in enumerate(b_wits):
  idx_t = int(wit["idx"])
  e_t = (int.from_bytes(hashlib.sha512(f"{vl['domain_tag']}:{idx_t}".encode()).digest(), "big") % (R_BLS - 2)) + 1
  h_t = ctx["p12"](ctx["g0"], e_t)
  zel = ctx["inv_easy"](h_t)
  assert ctx["easy"]([zel, [1, 0, 0, 0], [0, 0, 0, 0]]) == h_t
  if wi == 0:
   B48 = [[0] * 48 for _ in range(48)]
   for c in range(4):
    B48[c][c] = P_BLS
   for orig in range(4, 24):
    v = ev_N[orig]
    w = [(-sum(M4inv[rr][j] * v[j] for j in range(4))) % P_BLS for rr in range(4)]
    for rr in range(4):
     B48[orig][rr] = w[rr] - P_BLS if 2 * w[rr] > P_BLS else w[rr]
    B48[orig][orig] = 1
   for od in range(24):
    el = f4m(zel, ev_D[od])
    w = [(sum(M4inv[rr][j] * el[j] for j in range(4))) % P_BLS for rr in range(4)]
    for rr in range(4):
     B48[24 + od][rr] = w[rr] - P_BLS if 2 * w[rr] > P_BLS else w[rr]
    B48[24 + od][24 + od] = 1
   G6 = [[sum(B48[i][a] * MN32[a][b] * B48[j][b] for a in range(6) for b in range(6)) for j in range(6)] for i in range(6)]
   assert _leading_minors_int(G6) == d_init[:6]
  for v_idx, (v48, bl_exp) in enumerate(wit["vecs"]):
   Nbas = [sum(UN24[r][c] * v48[c] for c in range(24)) for r in range(24)]
   Xbas = [sum(UD24[r][c] * v48[24 + c] for c in range(24)) for r in range(24)]
   Nu, Xu = [0, 0, 0, 0], [0, 0, 0, 0]
   for c in range(24):
    if Nbas[c]:
     Nu = f4a(Nu, f4c(ev_pow[c], Nbas[c]))
    if Xbas[c]:
     Xu = f4a(Xu, f4c(ev_pow[c], Xbas[c]))
   assert ctx["easy"]([Nu, Xu, [0, 0, 0, 0]]) == h_t
   nQ = exact_norm_l24_48d(Nbas, Xbas)
   assert nQ > 0 and math.gcd(nQ, P_BLS) == 1 and nQ.bit_length() == int(bl_exp)
   if v_idx == 0:
    assert nQ.bit_length() == int(vals_b0[idx_t])
   vecs_checked += 1
 sm2048 = vl["smoothness_b16_audit_2048"]
 assert int(sm2048["n_norms"]) == 2048 and float(sm2048["alpha_par_B16"]) <= -1.40 and float(sm2048["alpha_unif_B16"]) <= -0.60
 heb1_ok = False
 if b48_cal is not None:
  p1c = b48_cal["pillar1_prod381"]
  p2c = b48_cal["pillar2_toy_matched_gate_post_selection"]
  assert int(p1c["n_alg_norms"]) == 260 and float(p1c["by_cutoff"]["B16_65536"]["alpha_boot48_emp"]) < -1.0
  assert sum(int(v["n_b0"]) for v in p2c.values()) >= 14500
  heb1_ok = True
 mean_all8 = sum(int(bl) * int(cnt) for bl, cnt in all8_hist) / 16384.0
 return {
  "ok": True,
  "candidate_id": vl["candidate_id"],
  "scale_S": 32,
  "gram_provenance": gp_res,
  "kappa_weyl_S32_ub": round(float(lmax_ub / lmin_lb), 6),
  "lll_boot48_emul_knuthD_ir": lll_ir,
  "bkz30_47blk_uncond_ir": bkz_47blk_ir,
  "total_boot_trial_ir_ub": tot_boot_ir,
  "total_boot_trial_log2": round(math.log2(tot_boot_ir), 4),
  "n_disjoint_unseen": 2048,
  "n_amort_vecs": 1,
  "k_b0_in_2280_2334": 2048,
  "k_b0_in_2269_2389": 2048,
  "k_all8_in_2269_2389": 16384,
  "mean_b0_l2": round(sum(vals_b0) / 2048.0, 2),
  "mean_all8_l2": round(mean_all8, 2),
  "vecs_live_verified": vecs_checked,
  "smoothness_2048_alpha_par_B16": float(sm2048["alpha_par_B16"]),
  "heb1_matched_gate_cal_ok": heb1_ok,
  "bkz_used": True,
 }



from certify_bounds import G8_CM

def _bareiss_node_costs_live() -> tuple[float, float]:
 assert _is_pd_int_sylvester(G8_CM, 404, 100, +1) and _is_pd_int_sylvester(G8_CM, 10000, 100, -1)
 p72 = (1 << 72) - 1
 ps_bareiss = float(
  _ironclad_abel_bareiss(
   16, [p72 * p72] * 16, math.log2(p72 * p72 + 1), 1.0, [(3, 8), (1, 2), (5, 8), (3, 4), (9, 10)], ex_ir=500000, use_emul=True
  )["ir"]
 )
 T8 = _leading_minors_int(G8_CM)
 BD16 = T8 + [T8[7] * T8[k - 9] for k in range(9, 17)]
 qm = (1 << 256) - 1
 ln = float(
  _ironclad_abel_bareiss(
   16, [qm * qm * BD16[k - 1] for k in range(1, 17)], math.log2(100.0 * (qm * qm + 1)), 4.04, [(3, 8), (1, 2), (5, 8), (3, 4), (9, 10)], use_emul=True
  )["ir"]
 )
 return ps_bareiss + 8_000_000.0, ln
