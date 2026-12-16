"""verify_global_sm.py — 255b R_BLS Witt-Frobenius SM, deg-(72, 24) checks, 2-field 4-SM BW, and Stage-4 helpers."""
from __future__ import annotations

from decimal import Decimal, ROUND_CEILING, localcontext
from fractions import Fraction as Fr
import functools
import math
from math import ceil, floor, log, log1p, log2
import random

from verify_algebra_and_kernels import H39, LN2, NTT3_PRIMES, R_BLS, SIG_Y, U_BLS, W1, mul_h39_z, norm_h39_z, pgcd_mod, pmul_mod, prem_mod, ptrim
from verify_stages123 import _check_fold_and_obs, _h39_mul_mod, _pcompose_mod, _pxgcd_mod, _rref_mod, ppow_mod, run_direct_fold_4sm_bw_pm_basis


def _q4_mul(a: list[int], b: list[int], h: list[int], mod_m: int) -> list[int]:
  h0, h1, h2, h3 = h[0], h[1], h[2], h[3]
  c0, c1, c2 = a[0] * b[0], a[0] * b[1] + a[1] * b[0], a[0] * b[2] + a[1] * b[1] + a[2] * b[0]
  c3, c4, c5, c6 = a[0] * b[3] + a[1] * b[2] + a[2] * b[1] + a[3] * b[0], a[1] * b[3] + a[2] * b[2] + a[3] * b[1], a[2] * b[3] + a[3] * b[2], a[3] * b[3]
  if c6: c5 -= c6 * h3; c4 -= c6 * h2; c3 -= c6 * h1; c2 -= c6 * h0
  if (c5 := c5 % mod_m): c4 -= c5 * h3; c3 -= c5 * h2; c2 -= c5 * h1; c1 -= c5 * h0
  if (c4 := c4 % mod_m): c3 -= c4 * h3; c2 -= c4 * h2; c1 -= c4 * h1; c0 -= c4 * h0
  return [c0 % mod_m, c1 % mod_m, c2 % mod_m, c3 % mod_m]


def _q4_pow(a: list[int], e: int, h: list[int], mod_m: int) -> list[int]:
  res, b = [1, 0, 0, 0], list(a)
  while e > 0:
    if e & 1: res = _q4_mul(res, b, h, mod_m)
    e >>= 1
    if e: b = _q4_mul(b, b, h, mod_m)
  return res


def _peval(poly: list[int], x: int, m: int) -> int:
  acc = 0
  for c in reversed(poly): acc = (acc * x + c) % m
  return acc


def _pderiv(poly: list[int]) -> list[int]:
  return [i * poly[i] for i in range(1, len(poly))] or [0]


def _psub(a: list[int], b: list[int], m: int) -> list[int]:
  return ptrim([((a[i] if i < len(a) else 0) - (b[i] if i < len(b) else 0)) % m for i in range(max(len(a), len(b)))])


def _pinv(a: list[int], mod_poly: list[int], m: int) -> list[int]:
  g, u, _ = _pxgcd_mod(a, mod_poly, m); assert g == [1]
  return prem_mod(u, mod_poly, m)


def _hensel_lift_factor(F_poly: list[int], a0: list[int], b0: list[int], r: int) -> tuple[list[int], list[int]]:
  r2 = r * r; g, u, v = _pxgcd_mod(a0, b0, r); assert g == [1]
  diff = _psub([x % r2 for x in F_poly], pmul_mod(a0, b0, r2), r2); assert all(c % r == 0 for c in diff)
  E = [(c // r) % r for c in diff]; da, db = pmul_mod(v, E, r, a0), pmul_mod(u, E, r, b0)
  a2 = ptrim([((a0[i] if i < len(a0) else 0) + r * (da[i] if i < len(da) else 0)) % r2 for i in range(max(len(a0), len(da)))])
  b2 = ptrim([((b0[i] if i < len(b0) else 0) + r * (db[i] if i < len(db) else 0)) % r2 for i in range(max(len(b0), len(db)))])
  assert pmul_mod(a2, b2, r2) == ptrim([x % r2 for x in F_poly])
  return a2, b2


def _lift_witt_frob_root(Q_r2: list[int], r: int) -> tuple[list[int], list[int]]:
  r2, Q_r = r * r, ptrim([x % r for x in Q_r2]); xr = ppow_mod([0, 1], r, Q_r, r)
  val = _pcompose_mod(Q_r2, xr, Q_r2, r2); assert all(c % r == 0 for c in val)
  corr = pmul_mod([(c // r) % r for c in val], _pinv(_pcompose_mod(_pderiv(Q_r2), xr, Q_r, r), Q_r, r), r, Q_r)
  eta = _psub(xr, [r * c for c in corr], r2); assert _pcompose_mod(Q_r2, eta, Q_r2, r2) == [0]
  cur, prev = eta, [0, 1]
  for _ in range(1, 40):
    if cur == [0, 1]: return eta, prev
    prev, cur = cur, _pcompose_mod(cur, eta, Q_r2, r2)
  raise RuntimeError("Frobenius lift order exceeded bound")


def _find_h_crt_r2(r: int, u_val: int):
  r2, w_cand = r * r, pow(u_val, 4, r)
  if (w_cand * w_cand + w_cand + 1) % r != 0:
    w_cand = next(w for g in range(2, 100) if (w := pow(g, (r - 1) // 3, r)) != 1)
  assert (w_cand * w_cand + w_cand + 1) % r == 0
  lift_w = lambda w0: (w0 - ((w0 * w0 + w0 + 1) % r2) * pow((2 * w0 + 1) % r, -1, r)) % r2
  w1_2, w2_2 = lift_w(w_cand), lift_w((-1 - w_cand) % r)
  h1 = pgcd_mod(H39, [(W1[0] - (w1_2 % r)) % r] + [x % r for x in W1[1:]], r)
  h2 = pgcd_mod(H39, [(W1[0] - (w2_2 % r)) % r] + [x % r for x in W1[1:]], r)
  assert len(h1) == 5 and len(h2) == 5
  h_lin, h_4, w_lin_2, w_4_2 = (h1, h2, w1_2, w2_2) if ppow_mod([0, 1], r, h1, r) == [0, 1] else (h2, h1, w2_2, w1_2)
  assert ppow_mod([0, 1], r, h_lin, r) == [0, 1] and ppow_mod([0, 1], r, h_4, r) == prem_mod(SIG_Y, h_4, r)
  h_lin_2, h_4_2 = _hensel_lift_factor(H39, h_lin, h_4, r)
  assert _pcompose_mod(h_lin_2, SIG_Y, h_lin_2, r2) == [0] and _pcompose_mod(h_4_2, SIG_Y, h_4_2, r2) == [0]
  return h_lin, h_4, h_lin_2, h_4_2, w_lin_2, w_4_2


def verify_production_rbls_global_sm() -> dict:
  r, r2 = R_BLS, R_BLS * R_BLS
  h_lin, h_4, h_lin_2, h_4_2, w_lin_2, w_4_2 = _find_h_crt_r2(r, U_BLS)
  w_lin, w_4 = w_lin_2 % r, w_4_2 % r
  xr_h4 = prem_mod(SIG_Y, h_4, r); xr2_h4 = _pcompose_mod(xr_h4, xr_h4, h_4, r); xr3_h4 = _pcompose_mod(xr2_h4, xr_h4, h_4, r)
  assert xr2_h4 != [0, 1] and xr3_h4 != [0, 1] and _pcompose_mod(xr3_h4, xr_h4, h_4, r) == [0, 1]
  assert pow((U_BLS * w_lin) % r, (r - 1) // 3, r) != 1 and pow((U_BLS * w_4) % r, (r - 1) // 3, r) == 1
  f4_r = [(-w_4) % r, 0, 0, w_4 % r, 0, 0, (-w_4) % r, 0, 0, 1]; xr_f4 = ppow_mod([0, 1], r, f4_r, r)
  xr3_f4 = _pcompose_mod(_pcompose_mod(xr_f4, xr_f4, f4_r, r), xr_f4, f4_r, r)
  assert _pcompose_mod(_pcompose_mod(xr3_f4, xr3_f4, f4_r, r), xr3_f4, f4_r, r) == [0, 1] and pgcd_mod(_psub(xr3_f4, [0, 1], r), f4_r, r) == [1]
  sig3 = _pcompose_mod(_pcompose_mod(SIG_Y, SIG_Y, h_4_2, r2), SIG_Y, h_4_2, r2); z4 = [3, 5, r2 - 2, 7]
  assert _pcompose_mod(sig3, SIG_Y, h_4_2, r2) == [0, 1] and _pcompose_mod(ppow_mod(z4, r, h_4_2, r2), sig3, h_4_2, r2) == ppow_mod(z4, r ** 4, h_4_2, r2)

  f4_2 = [(-w_4_2) % r2, 0, 0, w_4_2 % r2, 0, 0, (-w_4_2) % r2, 0, 0, 1]
  eta_2, eta_inv = _lift_witt_frob_root(f4_2, r)
  zf_r = ppow_mod([5, r2 - 3, 0, 0, 0, 0, 0, 0, 0], r, f4_2, r2)
  assert ppow_mod(zf_r, r, f4_2, r2) == _pcompose_mod(zf_r, eta_2, f4_2, r2)
  zf_cur = zf_r
  for _ in range(8):
    zf_cur = _pcompose_mod(zf_cur, eta_2, f4_2, r2)
  assert zf_cur == _pcompose_mod(zf_r, eta_inv, f4_2, r2) and _pcompose_mod(zf_cur, eta_2, f4_2, r2) == zf_r
  return {
    "ok": True, "eps_g_deg": 12, "eps_f_deg": 36,
    "h_lin_degs_g_f": [3, 9], "h4_g_degs": [1, 1, 1], "h4_f_deg_over_f4": 9,
    "witt_frob_d4_and_d9_rbls2_verified": True, "ambient_p_chi_dims": [6, 2],
  }


def _reconstruct_toy_relations_from_ab_live(toy: dict) -> dict:
  u0, r0, chi, c_x = int(toy["u0"]), int(toy["r0"]), int(toy["chi"]), int(toy["c_x"])
  kg_ab, kf_ab = toy["kg_ab"], toy["kf_ab"]
  assert len(kg_ab) == 40 and len(kf_ab) == 62
  for pairs, is_g, ps in ((kg_ab, True, (2, 3, 7, 13, 17, 139, 151, 307, 547, 709, 769, 787)), (kf_ab, False, (3, 13, 31, 97, 139, 277, 547, 1087))):
    for a, b in pairs:
      nf, ng = _exact_norm_deg72_pair(a + b, u0)
      rem = ng if is_g else nf
      assert rem > 0 and rem % r0 != 0
      for p in ps:
        while rem % p == 0: rem //= p
      assert rem == 1

  f172_m = lambda a, b: ((a[0] * b[0] + 3 * a[1] * b[1]) % 17, (a[0] * b[1] + a[1] * b[0]) % 17)
  def ev17(poly, y):
    acc = (0, 0)
    for c in reversed(poly): acc = f172_m(acc, y); acc = ((acc[0] + c) % 17, acc[1])
    return acc
  id17 = [((a, b), (xa, xb)) for a in range(17) for b in range(1, 9) if ev17(H39, (a, b)) == (0, 0) for w in (ev17(W1, (a, b)),) for xa in range(17) for xb in range(17) if f172_m(f172_m((xa, xb), (xa, xb)), (xa, xb)) == ((u0 * w[0]) % 17, (u0 * w[1]) % 17)]
  orb17, (cy17, cx17) = [], sorted(id17)[0]
  for _ in range(12):
    orb17.append((cy17, cx17)); w = ev17(W1, cy17); ny, nx = ev17(SIG_Y, cy17), f172_m(cx17, f172_m(w, w))
    cy17, cx17 = (ny, nx) if 1 <= ny[1] <= 8 else ((ny[0], (-ny[1]) % 17), (nx[0], (-nx[1]) % 17))
  assert len(set(orb17)) == 12

  def build_deg1_orbs(primes, is_g: bool):
    orbs = []
    for p in primes:
      ys = [y for y in range(p) if _peval(H39, y, p) == 0]; seen = set()
      for idl in sorted((p, y, x) for y in ys for w in (_peval(W1, y, p),) for x in range(p) if ((pow(x, 3, p) - u0 * w) if is_g else (pow(x, 9, p) - w * pow(x, 6, p) + w * pow(x, 3, p) - w)) % p == 0):
        if idl in seen: continue
        p_, cy, cx = idl; orb = []
        for _ in range(12): orb.append((p_, cy, cx)); cy, cx = _peval(SIG_Y, cy, p_), (cx * pow(_peval(W1, cy, p_), c_x, p_)) % p_
        seen |= set(orb)
        if len(set(orb)) == 12: orbs.append(orb)
    return orbs

  H_der = _pderiv(H39)
  def val_deg1(a, b, p: int, y0: int, x0: int, is_g: bool) -> int:
    if (_peval(a, y0, p) - x0 * _peval(b, y0, p)) % p != 0: return 0
    pk, yk, xk, v = p, y0, x0, 0
    for k in range(1, 10):
      if (_peval(a, yk, pk) - xk * _peval(b, yk, pk)) % pk != 0: break
      v, pk2 = k, pk * p; yk = (yk - _peval(H39, yk, pk2) * pow(_peval(H_der, y0, p), -1, p)) % pk2
      wk = _peval(W1, yk, pk2); w0 = wk % p
      fv, fd = ((pow(xk, 3, pk2) - u0 * wk) % pk2, (3 * x0 * x0) % p) if is_g else ((pow(xk, 9, pk2) - wk * pow(xk, 6, pk2) + wk * pow(xk, 3, pk2) - wk) % pk2, (9 * pow(x0, 8, p) - 6 * w0 * pow(x0, 5, p) + 3 * w0 * pow(x0, 2, p)) % p)
      xk, pk = (xk - fv * pow(fd, -1, p)) % pk2, pk2
    return v

  chi_inv = [pow(chi, (-m) % 12, r0) for m in range(12)]
  raw_g = [[sum(chi_inv[m] * (1 if ev17(a, y) == f172_m(x, ev17(b, y)) else 0) for m, (y, x) in enumerate(orb17)) % r0 for a, b in kg_ab]]
  raw_g += [[sum(chi_inv[m] * val_deg1(a, b, p_, y_, x_, True) for m, (p_, y_, x_) in enumerate(orb)) % r0 for a, b in kg_ab] for orb in build_deg1_orbs((139, 151, 307, 547, 709, 769, 787), True)]
  raw_f = [col for orb in build_deg1_orbs((31, 97, 139, 277, 547, 1087), False) if any(col := [sum(chi_inv[m] * val_deg1(a, b, p_, y_, x_, False) for m, (p_, y_, x_) in enumerate(orb)) % r0 for a, b in kf_ab])]
  assert len(raw_g) == 8 and len(raw_f) == 6
  return {"kg_rows": [[raw_g[j][i] for j in range(8)] for i in range(len(kg_ab))], "kf_rows": [[raw_f[j][i] for j in range(6)] for i in range(len(kf_ab))]}


def verify_toy_global_sm_and_unplanted_bw_live(toy: dict, seed: int = 20261209) -> dict:
  u0, p0, r0, c_x, chi = int(toy["u0"]), int(toy["p0"]), int(toy["r0"]), int(toy["c_x"]), int(toy["chi"])
  h_pi, h_pibar = toy["h_pi"], toy["h_pibar"]
  assert u0 == 4 and p0 == 727 and r0 == 241 and chi == p0 % r0 == 4 and c_x == 2 and pmul_mod(h_pi, h_pibar, p0) == [x % p0 for x in H39]
  rec_rows = _reconstruct_toy_relations_from_ab_live(toy)

  fp4_add = lambda a, b: [(a[i] + b[i]) % p0 for i in range(4)]
  fp4_mul = lambda a, b: _q4_mul(a, b, h_pi, p0)
  fp4_pow = lambda a, e: _q4_pow(a, e, h_pi, p0)
  def fp4_inv(a):
    a1 = fp4_pow(a, p0); a2 = fp4_pow(a1, p0); pr = fp4_mul(a1, fp4_mul(a2, fp4_pow(a2, p0)))
    return [(x * pow(fp4_mul(a, pr)[0], -1, p0)) % p0 for x in pr]
  w4 = (prem_mod(W1, h_pi, p0) + [0, 0, 0, 0])[:4]; assert w4[1:] == [0, 0, 0]
  uw_p0, wc1_s = (u0 * w4[0]) % p0, pow(w4[0], c_x, p0); wc2_s = (wc1_s * wc1_s) % p0
  frob4_cols = [fp4_pow([1 if j == i else 0 for j in range(4)], p0) for i in range(4)]
  frob4 = lambda a: [sum(a[i] * frob4_cols[i][j] for i in range(4)) % p0 for j in range(4)]
  sc4 = lambda u, c: [(x * c) % p0 for x in u]
  fp4_sub = lambda a, b: [(a[i] - b[i]) % p0 for i in range(4)]
  def fp12_mul(A, B):
    v0, v1, v2 = fp4_mul(A[0], B[0]), fp4_mul(A[1], B[1]), fp4_mul(A[2], B[2])
    t0 = fp4_sub(fp4_sub(fp4_mul(fp4_add(A[1], A[2]), fp4_add(B[1], B[2])), v1), v2)
    t1 = fp4_sub(fp4_sub(fp4_mul(fp4_add(A[0], A[1]), fp4_add(B[0], B[1])), v0), v1)
    t2 = fp4_sub(fp4_sub(fp4_mul(fp4_add(A[0], A[2]), fp4_add(B[0], B[2])), v0), v2)
    return (fp4_add(v0, sc4(t0, uw_p0)), fp4_add(t1, sc4(v2, uw_p0)), fp4_add(t2, v1))
  fp12_frob = lambda A: (frob4(A[0]), sc4(frob4(A[1]), wc1_s), sc4(frob4(A[2]), wc2_s))
  def fp12_pow(A, e: int):
    res, b = ([1, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0]), A
    while e > 0:
      if e & 1: res = fp12_mul(res, b)
      e >>= 1
      if e: b = fp12_mul(b, b)
    return res
  def fp12_inv(A):
    Z = A
    for _ in range(4): Z = fp12_frob(Z)
    A4 = Z
    for _ in range(4): Z = fp12_frob(Z)
    adj = fp12_mul(A4, Z); iv = fp4_inv(fp12_mul(A, adj)[0])
    return (fp4_mul(adj[0], iv), fp4_mul(adj[1], iv), fp4_mul(adj[2], iv))
  cof_GT = (p0 ** 4 - p0 ** 2 + 1) // r0
  def to_GT(A):
    e6 = A
    for _ in range(6): e6 = fp12_frob(e6)
    ez = fp12_mul(e6, fp12_inv(A))
    return fp12_pow(fp12_mul(fp12_frob(fp12_frob(ez)), ez), cof_GT)
  embed_ab = lambda a8, b8: ((prem_mod(a8, h_pi, p0) + [0] * 4)[:4], (prem_mod([-x for x in b8], h_pi, p0) + [0] * 4)[:4], [0, 0, 0, 0])
  key12 = lambda A: (tuple(A[0]), tuple(A[1]), tuple(A[2]))
  G_gen = to_GT(([3, 1, 0, 0], [2, 0, p0 - 1, 0], [0, 5, 0, 0]))
  m_bs = math.isqrt(r0) + 1; bs_map, cur_bs = {}, ([1, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0])
  for j in range(m_bs): bs_map[key12(cur_bs)] = j; cur_bs = fp12_mul(cur_bs, G_gen)
  Gm_inv = fp12_inv(fp12_pow(G_gen, m_bs))
  def dlog_GT(A) -> int:
    c = to_GT(A)
    for i in range(m_bs + 1):
      if (k := key12(c)) in bs_map: return (i * m_bs + bs_map[k]) % r0
      c = fp12_mul(c, Gm_inv)
    raise RuntimeError("BSGS failed")

  r0sq = r0 * r0
  h_lin, h_4, h_lin_2, h_4_2, w_lin_2, w_4_2 = _find_h_crt_r2(r0, u0)
  w_lin, w_4 = w_lin_2 % r0, w_4_2 % r0
  s_ord = [[s for s in range(r0) if _peval(h_lin, s, r0) == 0][0]]
  for _ in range(3): s_ord.append(_peval(SIG_Y, s_ord[-1], r0))
  h_lin_der = _pderiv(h_lin_2)
  roots_l2 = [(s - _peval(h_lin_2, s, r0sq) * pow(_peval(h_lin_der, s, r0), -1, r0)) % r0sq for s in s_ord]
  inv4 = pow(4, -1, r0)
  z_lin_inv = [(inv4 * pow((chi * w_lin * w_lin) % r0, (-t) % 4, r0)) % r0 for t in range(4)]

  sig_pows = [[0, 1], prem_mod(SIG_Y, h_4, r0)]
  for _ in range(2): sig_pows.append(_pcompose_mod(sig_pows[-1], SIG_Y, h_4, r0))
  P_h4 = [[0] * 4 for _ in range(4)]
  for m in range(4):
    wt, cols, cur = (inv4 * pow((chi * w_4) % r0, (-m) % 4, r0)) % r0, [], [1]
    for _ in range(4): cols.append(cur + [0] * (4 - len(cur))); cur = pmul_mod(cur, sig_pows[m], r0, h_4)
    for i in range(4):
      for j in range(4): P_h4[i][j] = (P_h4[i][j] + wt * cols[j][i]) % r0
  _, piv_p4 = _rref_mod(P_h4, r0); assert len(piv_p4) == 1
  ell4_row = next(row for row in P_h4 if any(row))
  ell4_vec = [(x * pow(sum(ell4_row[i] * P_h4[i][piv_p4[0]] for i in range(4)) % r0, -1, r0)) % r0 for x in ell4_row]

  glin_2 = [(-u0 * w_lin_2) % r0sq, 0, 0, 1]
  _, eta_glin_inv = _lift_witt_frob_root(glin_2, r0)
  flin_2 = [(-w_lin_2) % r0sq, 0, 0, w_lin_2 % r0sq, 0, 0, (-w_lin_2) % r0sq, 0, 0, 1]
  flin_r = [x % r0 for x in flin_2]
  _, eta_flin_inv = _lift_witt_frob_root(flin_2, r0)
  f4_2 = [(-w_4_2) % r0sq, 0, 0, w_4_2 % r0sq, 0, 0, (-w_4_2) % r0sq, 0, 0, 1]
  _, eta_f4_inv = _lift_witt_frob_root(f4_2, r0)
  eta_f4_pows = [[1] + [0] * 8]
  for _ in range(8):
    eta_f4_pows.append((pmul_mod(eta_f4_pows[-1], eta_f4_inv, r0sq, f4_2) + [0] * 9)[:9])
  sig3_h4_2 = _pcompose_mod(_pcompose_mod(SIG_Y, SIG_Y, h_4_2, r0sq), SIG_Y, h_4_2, r0sq)
  c_g4 = (u0 * w_4_2) % r0sq
  g4_r2_roots = [(x - ((pow(x, 3, r0sq) - c_g4) % r0sq) * pow((3 * x * x) % r0, -1, r0)) % r0sq for x in range(r0) if (pow(x, 3, r0) - c_g4) % r0 == 0]
  def _witt_crt_kg(a8, b8):
    L_lin = []
    for s2 in roots_l2:
      z = [_peval(a8, s2, r0sq), (-_peval(b8, s2, r0sq)) % r0sq]
      phi_inv = _pcompose_mod(ppow_mod(z, r0, glin_2, r0sq), eta_glin_inv, glin_2, r0sq)
      dl = [(((phi_inv[i] if i < len(phi_inv) else 0) - (z[i] if i < len(z) else 0)) % r0sq) // r0 for i in range(3)]
      lam = (pmul_mod(dl, _pinv([z[0] % r0, z[1] % r0], [x % r0 for x in glin_2], r0), r0, [x % r0 for x in glin_2]) + [0] * 3)[:3]
      L_lin.append(lam[2])
    a4, b4 = prem_mod(a8, h_4_2, r0sq), prem_mod(b8, h_4_2, r0sq)
    L4 = [0, 0, 0, 0]
    for rk in g4_r2_roots:
      zk = ptrim([((a4[j] if j < len(a4) else 0) - (b4[j] if j < len(b4) else 0) * rk) % r0sq for j in range(4)])
      phi_inv = _pcompose_mod(ppow_mod(zk, r0, h_4_2, r0sq), sig3_h4_2, h_4_2, r0sq)
      dz = [(((phi_inv[j] if j < len(phi_inv) else 0) - (zk[j] if j < len(zk) else 0)) % r0sq) // r0 for j in range(4)]
      lk = (pmul_mod(dz, _pinv([x % r0 for x in zk], h_4, r0), r0, h_4) + [0] * 4)[:4]
      wk = (pow(3, -1, r0) * pow(rk % r0, -1, r0)) % r0
      for j in range(4): L4[j] = (L4[j] + wk * lk[j]) % r0
    return [sum(z_lin_inv[t] * L_lin[t] for t in range(4)) % r0, sum(ell4_vec[j] * L4[j] for j in range(4)) % r0]

  def _s4f_mul_m(A, B, h, wv: int, mod_m: int):
    pa = [x[0] | (x[1] << 38) | (x[2] << 76) | (x[3] << 114) for x in A]
    pb = [x[0] | (x[1] << 38) | (x[2] << 76) | (x[3] << 114) for x in B]
    op, h0, h1, h2, h3, m38 = [0] * 17, h[0], h[1], h[2], h[3], (1 << 38) - 1
    for i, ai in enumerate(pa):
      if ai:
        for j, bj in enumerate(pb):
          if bj: op[i + j] += ai * bj
    out = []
    for p in op:
      c0, c1, c2, c3, c4, c5, c6 = p & m38, (p >> 38) & m38, (p >> 76) & m38, (p >> 114) & m38, (p >> 152) & m38, (p >> 190) & m38, p >> 228
      if c6: c5 -= c6 * h3; c4 -= c6 * h2; c3 -= c6 * h1; c2 -= c6 * h0
      if (c5 := c5 % mod_m): c4 -= c5 * h3; c3 -= c5 * h2; c2 -= c5 * h1; c1 -= c5 * h0
      if (c4 := c4 % mod_m): c3 -= c4 * h3; c2 -= c4 * h2; c1 -= c4 * h1; c0 -= c4 * h0
      out.append([c0 % mod_m, c1 % mod_m, c2 % mod_m, c3 % mod_m])
    for pos in range(16, 8, -1):
      v = out[pos]
      if any(v):
        for j in range(4):
          vw = (v[j] * wv) % mod_m
          out[pos - 3][j] += vw; out[pos - 6][j] -= vw; out[pos - 9][j] += vw
    return [[x % mod_m for x in out[i]] for i in range(9)]
  f4_c = [(-w_4) % r0, 0, 0, w_4 % r0, 0, 0, (-w_4) % r0, 0, 0, 1]
  def _witt_crt_kf(a8, b8):
    L_lin = []
    for s2 in roots_l2:
      z = [_peval(a8, s2, r0sq), (-_peval(b8, s2, r0sq)) % r0sq]
      phi_inv = _pcompose_mod(ppow_mod(z, r0, flin_2, r0sq), eta_flin_inv, flin_2, r0sq)
      dl = [(((phi_inv[i] if i < len(phi_inv) else 0) - (z[i] if i < len(z) else 0)) % r0sq) // r0 for i in range(9)]
      L_lin.append((pmul_mod(dl, _pinv([z[0] % r0, z[1] % r0], flin_r, r0), r0, flin_r) + [0] * 9)[:9])
    a4 = (prem_mod(a8, h_4_2, r0sq) + [0] * 4)[:4]
    mb4 = (prem_mod([-x for x in b8], h_4_2, r0sq) + [0] * 4)[:4]
    Z = [a4, mb4] + [[0, 0, 0, 0] for _ in range(7)]
    res, bs, e = [[1, 0, 0, 0]] + [[0, 0, 0, 0] for _ in range(8)], Z, r0
    while e:
      if e & 1: res = _s4f_mul_m(res, bs, h_4_2, w_4_2, r0sq)
      e >>= 1
      if e: bs = _s4f_mul_m(bs, bs, h_4_2, w_4_2, r0sq)
    Wy = [(_pcompose_mod(res[m], sig3_h4_2, h_4_2, r0sq) + [0] * 4)[:4] for m in range(9)]
    dZ = [[(((sum(eta_f4_pows[m][i] * Wy[m][j] for m in range(9)) - Z[i][j]) % r0sq) // r0) for j in range(4)] for i in range(9)]
    a4_r, b4_r = [x % r0 for x in a4], [(-x) % r0 for x in mb4]
    if not any(b4_r):
      ai = (_pinv(a4_r, h_4, r0) + [0] * 4)[:4]
      L4_x = [_q4_mul(dZ[i], ai, h_4, r0) for i in range(9)]
    else:
      bi = (_pinv(b4_r, h_4, r0) + [0] * 4)[:4]
      al = _q4_mul(a4_r, bi, h_4, r0)
      qs = [[0] * 4 for _ in range(9)]; qs[8] = [1, 0, 0, 0]
      for m in range(7, -1, -1):
        pr = _q4_mul(al, qs[m + 1], h_4, r0); qs[m] = [(pr[j] + (f4_c[m + 1] if j == 0 else 0)) % r0 for j in range(4)]
      pr0 = _q4_mul(al, qs[0], h_4, r0); f_al = [(pr0[j] + (f4_c[0] if j == 0 else 0)) % r0 for j in range(4)]
      sc_inv = (_pinv(_q4_mul(b4_r, f_al, h_4, r0), h_4, r0) + [0] * 4)[:4]
      L4_x = _s4f_mul_m(dZ, [_q4_mul(qs[m], sc_inv, h_4, r0) for m in range(9)], h_4, w_4, r0)
    return [sum(z_lin_inv[t] * L_lin[t][k] for t in range(4)) % r0 for k in (2, 5, 8)] + [sum(ell4_vec[j] * L4_x[k][j] for j in range(4)) % r0 for k in (1, 4, 7)]

  W1_r2 = [x % r0sq for x in W1]; H_r = [x % r0 for x in H39]; W1_2_r = [x % r0 for x in mul_h39_z(W1, W1)]; inv12 = pow(12, -1, r0)
  h39_m = lambda p, q: _h39_mul_mod(p, q, r0sq)
  def sm_chi_global(a8, b8, is_g: bool):
    dX, eps_glob = (3, r0 ** 12 - 1) if is_g else (9, r0 ** 36 - 1)
    def ok_mul(A, B):
      pa = [x[0] | (x[1] << 40) | (x[2] << 80) | (x[3] << 120) | (x[4] << 160) | (x[5] << 200) | (x[6] << 240) | (x[7] << 280) for x in A]
      pb = [x[0] | (x[1] << 40) | (x[2] << 80) | (x[3] << 120) | (x[4] << 160) | (x[5] << 200) | (x[6] << 240) | (x[7] << 280) for x in B]
      op, m40 = [0] * (2 * dX - 1), (1 << 40) - 1
      for i, ai in enumerate(pa):
        if ai:
          for j, bj in enumerate(pb):
            if bj: op[i + j] += ai * bj
      out = []
      for pr in op:
        c = [(pr >> (40 * k)) & m40 for k in range(15)]
        for d in range(14, 7, -1):
          if (v := c[d]):
            s = d - 8; c[s] -= v; c[s + 2] += 2 * v; c[s + 3] -= 3 * v; c[s + 4] -= 3 * v; c[s + 5] += 3 * v; c[s + 6] += 2 * v
        out.append([c[k] % r0sq for k in range(8)])
      for pos in range(2 * dX - 2, dX - 1, -1):
        if any(v := [x % r0sq for x in out[pos]]):
          vw = h39_m(v, W1_r2)
          for t in range(8):
            if is_g: out[pos - 3][t] += u0 * vw[t]
            else: out[pos - 9][t] += vw[t]; out[pos - 6][t] -= vw[t]; out[pos - 3][t] += vw[t]
      return [[x % r0sq for x in out[i]] for i in range(dX)]
    res, bs, e = [[1] + [0] * 7] + [[0] * 8 for _ in range(dX - 1)], [[x % r0sq for x in a8], [(-x) % r0sq for x in b8]] + [[0] * 8 for _ in range(dX - 2)], eps_glob
    while e:
      if e & 1: res = ok_mul(res, bs)
      e >>= 1
      if e: bs = ok_mul(bs, bs)
    res[0][0] = (res[0][0] - 1) % r0sq; assert all(x % r0 == 0 for row in res for x in row)
    L = [[(x // r0) % r0 for x in row] for row in res]; P_el, cur = [[0] * 8 for _ in range(dX)], L
    for m in range(12):
      wt = (inv12 * pow(chi, (-m) % 12, r0)) % r0
      for k in range(dX):
        for j in range(8): P_el[k][j] = (P_el[k][j] + wt * cur[k][j]) % r0
      nxt, w_pow = [[0] * 8 for _ in range(dX)], [1] + [0] * 7
      for k in range(dX):
        nxt[k] = (pmul_mod(_pcompose_mod(cur[k], SIG_Y, H_r, r0), w_pow, r0, H_r) + [0] * 8)[:8]
        w_pow = (pmul_mod(w_pow, W1_2_r, r0, H_r) + [0] * 8)[:8]
      cur = nxt
    ks_lin, ks_h4 = ((2,), (1,)) if is_g else ((2, 5, 8), (1, 4, 7))
    return [_peval(P_el[k], s_ord[0], r0) for k in ks_lin] + [sum(ell4_vec[j] * (prem_mod(P_el[k], h_4, r0) + [0] * 4)[j] for j in range(4)) % r0 for k in ks_h4]

  kg_ab, kf_ab = toy["kg_ab"], toy["kf_ab"]
  assert _witt_crt_kg(*kg_ab[0]) == sm_chi_global(*kg_ab[0], True)
  assert _witt_crt_kf(*kf_ab[0]) == sm_chi_global(*kf_ab[0], False)

  rng_amb = random.Random(20261211); amb_rows = []
  while len(amb_rows) < 12:
    ca, cb = [rng_amb.randint(-3, 3) for _ in range(8)], [rng_amb.randint(-3, 3) for _ in range(8)]
    if _exact_norm_deg72_pair(ca + cb, u0)[0] % r0 != 0: amb_rows.append(_witt_crt_kf(ca, cb))
  _, pivf_amb = _rref_mod(amb_rows, r0); assert len(pivf_amb) == 6

  def left_kernel_mod(M):
    MT = [[M[r][c] for r in range(len(M))] for c in range(len(M[0]))]
    A, pivs = _rref_mod(MT, r0); ps, nc, ker = set(pivs), len(MT[0]), []
    for fc in range(nc):
      if fc not in ps:
        v = [0] * nc; v[fc] = 1
        for ri, pc in enumerate(pivs): v[pc] = (-A[ri][fc]) % r0
        ker.append(v)
    return ker

  dlogs_g, smg_full, Mg = [dlog_GT(embed_ab(a, b)) for a, b in kg_ab], [_witt_crt_kg(a, b) for a, b in kg_ab], rec_rows["kg_rows"]
  Lkg0 = left_kernel_mod(Mg)
  _, pivg_amb = _rref_mod(smg_full, r0)
  _, pivg_u = _rref_mod([[sum(v[i] * smg_full[i][c] for i in range(len(smg_full))) % r0 for c in range(2)] for v in Lkg0], r0)
  assert len(pivg_amb) == 2 and len(pivg_u) == 1

  rng_sm = random.Random(20261203)
  W_g, W_f = [rng_sm.randrange(r0) for _ in range(2)], [[rng_sm.randrange(r0) for _ in range(6)] for _ in range(3)]
  Lkg = left_kernel_mod([row + [sum(W_g[j] * sm[j] for j in range(2)) % r0] for row, sm in zip(Mg, smg_full)])
  fail_g = sum(1 for v in Lkg if sum(v[i] * dlogs_g[i] for i in range(len(dlogs_g))) % r0 != 0)
  fail_g0 = sum(1 for v in Lkg0 if sum(v[i] * dlogs_g[i] for i in range(len(dlogs_g))) % r0 != 0)
  assert len(Lkg) >= 20 and fail_g == 0 and fail_g0 > 0

  fchi_cnt = nchi_chk = 0; chi2 = (chi * chi) % r0
  for (a, b), dl in zip(kg_ab, dlogs_g):
    if not dl: continue
    nchi_chk += 1; dl_f = dlog_GT(fp12_frob(embed_ab(a, b)))
    assert dl_f == (chi * dl) % r0
    if dl_f != (chi2 * dl) % r0: fchi_cnt += 1
    if nchi_chk == 16: break
  assert fchi_cnt == nchi_chk == 16

  dlogs_f, smf_full = [dlog_GT(embed_ab(a, b)) for a, b in kf_ab], [_witt_crt_kf(a, b) for a, b in kf_ab]
  _, pivf_rel = _rref_mod(smf_full, r0); assert len(pivf_rel) == 3
  Lkf = left_kernel_mod([row + [sum(W_f[c][j] * sm[j] for j in range(6)) % r0 for c in range(3)] for row, sm in zip(rec_rows["kf_rows"], smf_full)])
  fail_f = sum(1 for v in Lkf if sum(v[i] * dlogs_f[i] for i in range(len(dlogs_f))) % r0 != 0)
  assert len(Lkf) >= 45 and fail_f == 0

  return {
    "ok": True, "single_side_witt_sm_scope": "deg72_24_witt_frob_identities_and_negative_controls_only",
    "all_102_norms_and_c12_orbit_rows_reconstructed_from_ab": True,
    "witt_frob_matches_direct_24d_72d_mod_r0sq": True,
    "ambient_p_chi_dims": [len(pivf_amb), len(pivg_amb)], "chi_unit_ranks": [len(pivf_rel), len(pivg_u)],
    "kg_deps": len(Lkg), "kg_fail": fail_g, "kg_neg_drop_sm_fail": f"{fail_g0}/{len(Lkg0)}",
    "kg_neg_wrong_chi2_fail": f"{fchi_cnt}/{nchi_chk}", "kf_deps": len(Lkf), "kf_fail": fail_f,
  }


_NTT3_PROD = NTT3_PRIMES[0] * NTT3_PRIMES[1] * NTT3_PRIMES[2]
_PHI_HALF = {30: 4, 210: 24, 2310: 240, 30030: 2880, 510510: 46080}
_VB_C16 = math.pi ** 8.0 / math.gamma(9.0)
_VB_RATIO = tuple((math.pi ** ((16 - k) / 2.0) / math.gamma((16 - k) / 2.0 + 1.0)) / _VB_C16 for k in range(16))


def _ntt3_F(M_prod: float, c_ntt: float = 42.75) -> float:
  m = ceil(max(M_prod, 1.0))
  if m <= 1: return 12.0
  sb = (2.0 * m * m + 4.0 * m) if m <= 256 else 1e30
  if m > (1 << 48): return 3.0 * _ntt3_F(ceil(m / 2.0), c_ntt) + 20.0 * m
  k = max(2, (m - 1).bit_length()); n2 = float(1 << k)
  c2 = c_ntt * n2 * k + (26.0 * n2 if (k & 1) else 0.0) + 100.0 * n2 + (512.0 * n2 if n2 > (1 << 26) else 0.0)
  n3 = 3.0 * float(1 << (k - 2))
  if n3 >= m and k >= 3:
    c2 = min(c2, c_ntt * n3 * (k - 2) + (26.0 * n3 if ((k - 2) & 1) else 0.0) + 244.0 * n3 + (512.0 * n3 if n3 > (1 << 26) else 0.0))
  return min(sb, c2)


@functools.lru_cache(None)
def _pmul_single_L(na: int, nb: int, L: int, mont5: float, c_ntt: float = 42.75) -> float:
  mul = mont5 * ((L * L) / 25.0); c_sb = float(na * nb) * mul; out_deg = na + nb - 1
  S = ceil((128 * L + max(1, ceil(log2(max(na, nb) + 2)))) / 64.0); out_limbs = out_deg * S + S
  n_ntt = 1 << max(2, ceil(log2(out_limbs)))
  if n_ntt * ((1 << 64) - 1) ** 2 >= _NTT3_PROD or n_ntt > (1 << 48): return c_sb
  return min(c_sb, _ntt3_F(out_limbs, c_ntt) + 20.0 * out_limbs + out_deg * (2.0 * mul + 20.0 * L))


@functools.lru_cache(None)
def _pmul_tree_ms_mr(na: int, nb: int, L_full: int, mont5: float, c_ntt: float = 42.75) -> tuple[float, float]:
  ms, mr = _pmul_tree_ms_mr(na, nb, L_full - 1, mont5, c_ntt) if L_full > 2 else (0.0, 0.0)
  s_lo = max(32, 1 if L_full == 2 else 64 * (L_full - 1) + 1) - 1
  v = _pmul_single_L(na, nb, L_full, mont5, c_ntt)
  return max(v, ms), max(v / float(s_lo), mr)


def _pmul_tree_cap(na: int, nb: int, L_full: int, mont5: float, c_ntt: float = 42.75) -> float:
  ms, mr = _pmul_tree_ms_mr(na, nb, L_full, mont5, c_ntt)
  return max(ms, (64 * L_full - 1) * mr)


@functools.lru_cache(None)
def _ptree_build(d: int, L_full: int, mont5: float, c_ntt: float = 42.75) -> float:
  if d <= 1: return 0.0
  h = d // 2
  return _ptree_build(h, L_full, mont5, c_ntt) + _ptree_build(d - h, L_full, mont5, c_ntt) + _pmul_tree_cap(h + 1, d - h + 1, L_full, mont5, c_ntt)


@functools.lru_cache(None)
def _ptree_mid(d: int, L_full: int, mont5: float, c_ntt: float = 42.75) -> float:
  if d <= 1: return 0.0
  h = d // 2; r = d - h
  return _pmul_tree_cap(d, r + 1, L_full, mont5, c_ntt) + _pmul_tree_cap(d, h + 1, L_full, mont5, c_ntt) + _ptree_mid(h, L_full, mont5, c_ntt) + _ptree_mid(r, L_full, mont5, c_ntt)


def _stage2_ntt3_ir(b1: int, b2: int, wheel: int, L_full: int, omega_max: int, l2_max: int, g_max: float, mont5: float, c_ntt: float = 42.75) -> float:
  mul = mont5 * (l2_max / 25.0); J, G = _PHI_HALF[wheel], ceil(b2 / wheel) + 1
  gen_ir = (6.0 * (wheel // 2 + G) + 3.0 * (J + G)) * mul + (2.0 + 2.0 * ceil(log2(max(2, J + G))) * omega_max) * g_max
  d = min(J, G); n_blk = ceil(max(J, G) / float(d))
  pb = _ptree_build(d, L_full, mont5, c_ntt)
  blk_ir = pb + _ptree_mid(d, L_full, mont5, c_ntt) + 4.0 * _pmul_tree_cap(d + 1, d + 1, L_full, mont5, c_ntt)
  eval_ir = 1.15 * (pb + n_blk * (blk_ir + d * (2.0 * mul + 4.0 * L_full)))
  gcd_ir = (n_blk + 2 * ceil(log2(max(2, d))) * omega_max) * g_max
  m_hi = G * wheel + wheel // 2
  s23 = (11.0 * m_hi.bit_length() + 22.0 * b1.bit_length()) * mul + 3.0 * g_max + 20.0 * math.isqrt(m_hi)
  return gen_ir + eval_ir + gcd_ir + 2.0 * J * mul + 2.0 * ceil(log2(max(2, J))) * omega_max * g_max + max(1, omega_max // 2) * s23


def _poly_mul_kron_i(a: list[int], b: list[int], lim: int) -> list[int]:
  na, nb_l = len(a), len(b)
  no = min(lim + 1, na + nb_l - 1)
  mx = max(max(a), 1) * max(max(b), 1) * min(na, nb_l)
  nbytes = (mx.bit_length() + 8) // 8
  pa = int.from_bytes(b"".join(int(x).to_bytes(nbytes, "little") for x in a[:no]), "little")
  pb = int.from_bytes(b"".join(int(x).to_bytes(nbytes, "little") for x in b[:no]), "little")
  raw = ((pa * pb) & ((1 << (8 * nbytes * no)) - 1)).to_bytes(nbytes * no, "little")
  return [int.from_bytes(raw[i : i + nbytes], "little") for i in range(0, nbytes * no, nbytes)]


@functools.lru_cache(None)
def _sq_tabs_11_5(rmax: int = 108):
  mm = rmax * rmax; t1 = [0] * (mm + 1); t1[0] = 1; sq = [(0, 1)]
  for k in range(1, rmax + 1): t1[k * k] = 2; sq.append((k * k, 2))
  t2 = [0] * (mm + 1)
  for i2, wi in sq:
    for j2, wj in sq:
      if i2 + j2 > mm: break
      t2[i2 + j2] += wi * wj
  t4 = _poly_mul_kron_i(t2, t2, mm); t5 = _poly_mul_kron_i(t4, t1, mm); t8 = _poly_mul_kron_i(t4, t4, mm)
  t11 = _poly_mul_kron_i(_poly_mul_kron_i(t8, t2, mm), t1, mm)
  def _pref(c):
    o, acc = [0] * len(c), 0
    for i, v in enumerate(c): acc += v; o[i] = acc
    return o
  return _pref(t11), _pref(t5)


def _b2_pt3d_ir_per_hit_env(b_prime: float, R: int, leaf_ir: float = 6.35) -> float:
  g = (1.26 * ((2.0 ** b_prime) ** (1.0 / 16.0))) / float(R)
  g2 = g * g; g3 = g2 * g; vr = _VB_RATIO
  o4_hit, pk = 0.0, g3
  for k in range(4, 16): pk *= g; o4_hit += vr[k] * pk
  return 1.25 * (leaf_ir + 6.0 * vr[1] * g + 26.0 * vr[2] * g2 + 75.0 * vr[3] * g3 + 209.0 * o4_hit)


@functools.lru_cache(None)
def desc_sieve_cell_ir_bytes_dvor(R: int, LX: float, c_r: int, leaf_ir: float = 6.35, scan_ir: float = 0.18164, phi_vor: float = 0.240, tile_test: float = 0.15) -> tuple[float, int, float, int]:
  t11, t5 = _sq_tabs_11_5(108 if R <= 108 else 128)
  r2, K, best_eta = R * R, 64, 1e9
  for al in (0.75, 0.9, 1.0, 1.15):
    cs = sorted({max(1, min(r2, int(round(r2 * ((j / K) ** al))))) for j in range(1, K + 1)} | {r2}); vol = 0
    for idx, cj in enumerate(cs):
      lo, hi = r2 - cj, r2 if idx == 0 else r2 - cs[idx - 1] - 1
      if lo <= hi: vol += (t11[hi] - (t11[lo - 1] if lo else 0)) * t5[cj]
    best_eta = min(best_eta, (vol / 2.0) / float(c_r))
  tA_r2, tB_r2, best, cap = float(t11[r2]) / 2.0, float(t5[r2]), (1e18, 8, 0.0, 1 << 63), 1 << 63
  with localcontext() as ctx:
    ctx.prec = 50
    ln2_d, tB_d = Decimal(2).ln(), Decimal(int(t5[r2]))
    for p1 in range(10, min(33, int(floor(LX)))):
      x_d, lx_d = Decimal(1 << p1), Decimal(p1) * ln2_d
      npb_d = Decimal(2) * ((x_d / lx_d) * (Decimal(1) + Decimal("1.2762") / lx_d) - Decimal(54))
      sump_d = Decimal(2) * ((x_d * x_d / (Decimal(2) * lx_d)) * (Decimal(1) + Decimal("2.5524") / lx_d) + Decimal(145))
      sb_ceil = int((Decimal(8) * npb_d * tB_d + Decimal(72) * sump_d + Decimal(16 * K + 32) * npb_d + tB_d).to_integral_value(rounding=ROUND_CEILING))
      if sb_ceil + 768 >= cap: continue
      x, lx = float(1 << p1), float(p1) * LN2
      npb = 2.0 * ((x / lx) * (1.0 + 1.2762 / lx) - 54.0)
      sump = 2.0 * ((x * x / (2.0 * lx)) * (1.0 + 2.5524 / lx) + 145.0)
      b1_hits, b1_row = best_eta * 2.0 * log(p1 / 8.0) * 4.5, (npb * tA_r2 * 12.0) / float(c_r)
      b1_list = (npb * tB_r2 * 5.0 + 16.0 * sump) / float(c_r)
      db = (LX - p1) / 24.0
      b2 = sum(2.0 * log((p1 + (i + 1) * db) / (p1 + i * db)) * _b2_pt3d_ir_per_hit_env(p1 + (i + 1) * db, R, leaf_ir) for i in range(24))
      tot = phi_vor * (b1_hits + b1_row + 8.0 + scan_ir + 0.05) + b1_list + b2 + tile_test
      if tot < best[0]: best = (tot, p1, log2(max(float(sb_ceil), 1.0)), sb_ceil)
  return best


def _is_prime(n: int) -> bool:
  if n < 2: return False
  for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
    if n == p: return True
    if n % p == 0: return False
  d, s = n - 1, 0
  while (d & 1) == 0: d >>= 1; s += 1
  for a in (2, 325, 9375, 28178, 450775, 9780504, 1795265022):
    a %= n
    if not a: continue
    x = pow(a, d, n)
    if x in (1, n - 1): continue
    for _ in range(s - 1):
      x = (x * x) % n
      if x == n - 1: break
    else: return False
  return True


def _ev_mod(coeffs, s: int, q: int) -> int:
  acc, sp = 0, 1
  for c in coeffs: acc = (acc + c * sp) % q; sp = (sp * s) % q
  return acc


@functools.lru_cache(None)
def _primes_65536() -> tuple[int, ...]:
  sv = bytearray(b"\x01") * 65537; sv[0] = sv[1] = 0
  for i in range(2, 257):
    if sv[i]: sv[i * i : 65537 : i] = b"\x00" * ((65536 - i * i) // i + 1)
  return tuple(i for i in range(2, 65537) if sv[i])


def _brent_split(n: int) -> int:
  if (n & 1) == 0: return 2
  for c in range(1, 35):
    y, m, g, r, qb = c + 1, 128, 1, 1, 1
    x = ys = y
    while g == 1:
      x = y
      for _ in range(r): y = (y * y + c) % n
      k = 0
      while k < r and g == 1:
        ys = y
        for _ in range(min(m, r - k)):
          y = (y * y + c) % n; qb = (qb * abs(x - y)) % n
        g = math.gcd(qb, n); k += m
      r <<= 1
    if g == n:
      g = 1
      while g == 1:
        ys = (ys * ys + c) % n; g = math.gcd(abs(x - ys), n)
    if 1 < g < n: return g
  raise AssertionError(f"Brent split failed on {n}")


@functools.lru_cache(None)
def _p65536_prod() -> int:
  return math.prod(_primes_65536())


def _assert_bf_smooth_live(n: int, bf_lim: int) -> None:
  p_all = _p65536_prod()
  while (g := math.gcd(n, p_all)) > 1:
    n //= g
    if n == 1: return
  stk = [n]
  while stk:
    x = stk.pop()
    if x == 1: continue
    if _is_prime(x):
      assert x <= bf_lim
      continue
    f = _brent_split(x)
    stk.append(f); stk.append(x // f)


def _exact_norm_deg72_pair(v16: list[int], u_val: int) -> tuple[int, int]:
  a, b = v16[:8], v16[8:]
  a2, b2 = mul_h39_z(a, a), mul_h39_z(b, b)
  a3, b3 = mul_h39_z(a2, a), mul_h39_z(b2, b)
  a6, b6 = mul_h39_z(a3, a3), mul_h39_z(b3, b3)
  a9, b9 = mul_h39_z(a6, a3), mul_h39_z(b6, b3)
  wt = mul_h39_z(W1, [mul_h39_z(a3, b6)[i] - mul_h39_z(a6, b3)[i] - b9[i] for i in range(8)])
  nf = abs(norm_h39_z([a9[i] + wt[i] for i in range(8)]))
  wb3 = mul_h39_z(W1, b3)
  ng = abs(norm_h39_z([a3[i] - u_val * wb3[i] for i in range(8)]))
  return nf, ng


@functools.lru_cache(None)
def _rho_mid_15() -> tuple[float, ...]:
  r_mid, pm = [1.0] * 513, [0.0] * (15 * 512 + 3)
  for k in range(513): pm[k + 1] = pm[k] + 1.0
  for k in range(513, 15 * 512 + 1):
    u = k / 512.0
    vm = (1.0 - log(u)) if k <= 1024 else (((pm[k] - pm[k - 512]) - 0.5 * r_mid[k - 512]) / (k - 0.5))
    r_mid.append(max(0.0, vm)); pm[k + 1] = pm[k] + r_mid[-1]
  return tuple(r_mid)


@functools.lru_cache(None)
def _buchstab_terms_cached(lx: float, nv_r: float, T0: float, kA: int = 12, kB: int = 1, mesh: int = 64) -> tuple[tuple[float, float], ...]:
  h = (nv_r - lx) / mesh
  iA = int(round((max(lx, nv_r - log2(0.8 / 0.5)) - lx) / h))
  wA = [log1p(h / (lx + i * h)) if i < iA else 0.0 for i in range(mesh)]
  wB = [log1p(h / (lx + i * h)) if i >= iA else 0.0 for i in range(mesh)]
  PA = [[1.0]]
  for j in range(1, kA + 1):
    mx = int(floor((T0 - j * lx) / h))
    if mx < 0 or not PA[-1]: PA.append([]); continue
    prev, nxt = PA[-1], [0.0] * (mx + 1)
    for ai, av in enumerate(prev):
      if av:
        for bi in range(min(iA, mx - ai + 1)): nxt[ai + bi] += av * wA[bi]
    PA.append([x / j for x in nxt])
  tm: dict[float, float] = {}
  for jA, rowA in enumerate(PA):
    if not rowA: continue
    for idx, cf in enumerate(rowA):
      if cf and (sm := jA * lx + (idx + 0.5 * jA) * h) <= T0:
        sr = round(sm, 2); tm[sr] = tm.get(sr, 0.0) + cf
    if kB >= 1:
      j, mx = jA + 1, int(floor((T0 - (jA + 1) * lx) / h))
      if mx >= iA:
        rowB = [0.0] * (mx + 1)
        for ai, av in enumerate(rowA):
          if av:
            for bi in range(iA, min(mesh, mx - ai + 1)): rowB[ai + bi] += av * wB[bi]
        for idx in range(iA, mx + 1):
          if (cf := rowB[idx]) and (sm := j * lx + (idx + 0.5 * j) * h) <= T0:
            sr = round(sm, 2); tm[sr] = tm.get(sr, 0.0) + cf
  return tuple(sorted(tm.items()))


def _eval_buchstab_terms(m_bits: float, lx: float, terms: tuple[tuple[float, float], ...], r_mid: tuple[float, ...]) -> float:
  if m_bits <= lx: return 1.0
  inv_lx, n_rm, tot = 1.0 / lx, len(r_mid), 0.0
  for s, c in terms:
    if s > m_bits: break
    u = (m_bits - s) * inv_lx
    if u <= 1.0: tot += c
    elif u <= 2.0: tot += c * (1.0 - log(u))
    else:
      idx = u * 512.0; i0 = int(idx); f = idx - i0
      tot += c * (r_mid[i0] * (1.0 - f) + r_mid[i0 + 1] * f if i0 + 1 < n_rm else r_mid[-1])
  return tot


def _roots_mod_p(poly: list[int], p: int) -> list[int]:
  f = ptrim([x % p for x in poly])
  g = pgcd_mod(f, _psub(ppow_mod([0, 1], p, f, p), [0, 1], p), p)
  if len(g) <= 1: return []
  def _pquo(a, b):
    r, q, iv, db = list(a), [], pow(b[-1], -1, p), len(b) - 1
    while len(r) - 1 >= db:
      c = (r[-1] * iv) % p; q.append(c); off = len(r) - 1 - db
      for i, bv in enumerate(b): r[off + i] = (r[off + i] - c * bv) % p
      r.pop()
    return list(reversed(q))
  out, stk, rng = [], [g], random.Random(p ^ 0x517CC1B7)
  while stk:
    h = ptrim(stk.pop()); d = len(h) - 1
    if d == 1: out.append((-h[0] * pow(h[1], -1, p)) % p)
    elif d > 1:
      while True:
        u = pgcd_mod(h, _psub(ppow_mod([rng.randrange(p), 1], (p - 1) // 2, h, p), [1], p), p)
        if 0 < len(u) - 1 < d: stk.extend((u, _pquo(h, u))); break
  return sorted(out)


def verify_unselected_two_sided_4sm_e2e(seed: int = 20261209) -> dict:
  SP = [p for p in range(2, 176) if all(p % d for d in range(2, math.isqrt(p) + 1))]
  _evp = lambda poly, x: sum(c * (x ** i) for i, c in enumerate(poly))
  out_fields = []
  for p0, r0, m0, GP, ram_g, FP, ram_f in ((1997, 499, 564, [-9, -1, 1], {37}, [1, 2, -4, -1, 1], {3}), (907, 151, 699, [-11, 3, 1], {53}, [1, -1, -4, 0, 1], {19, 103})):
    r0sq = r0 * r0; assert _evp(GP, m0) % p0 == 0 and _evp(FP, m0) % p0 == 0
    g_o = [(p, t) for p in SP if p not in ram_g for t in range(p) if _evp(GP, t) % p == 0]
    f_o = [(p, t) for p in SP if p not in ram_f for t in range(p) if _evp(FP, t) % p == 0]
    gbp: dict[int, list[tuple[int, int]]] = {}; fbp: dict[int, list[tuple[int, int]]] = {}
    for i, (p, t) in enumerate(g_o): gbp.setdefault(p, []).append((i, t))
    for i, (p, t) in enumerate(f_o): fbp.setdefault(p, []).append((i, t))
    def _fs(n, ram):
      n, out = abs(n), {}
      for p in SP:
        if n % p == 0:
          if p in ram: return None
          e = 0
          while n % p == 0: n //= p; e += 1
          out[p] = e
          if n == 1: return out
      return out if n == 1 else None
    def _hv(a, b, p, t, em, poly):
      if (a - b * t) % p != 0: return 0
      if em == 1: return 1
      pe, tk, mc = p ** em, t, p
      idf = pow(sum(j * poly[j] * pow(t, j - 1, p) for j in range(1, len(poly))) % p, -1, p)
      while mc < pe: mn = mc * p; tk = (tk - sum(poly[j] * pow(tk, j, mn) for j in range(len(poly))) * idf) % mn; mc = mn
      df, v, pk = (a - b * tk) % pe, 0, p
      while v < em and df % pk == 0: v += 1; pk *= p
      return v
    def _pm(A, B, mp):
      d, o = len(mp) - 1, [0] * (len(A) + len(B) - 1)
      for i, ai in enumerate(A):
        if ai:
          for j, bj in enumerate(B): o[i + j] += ai * bj
      for k in range(len(o) - 1, d - 1, -1):
        if (v := o[k] % r0sq):
          for j in range(d): o[k - d + j] -= v * mp[j]
      return [o[i] % r0sq for i in range(d)]
    def _sm(a, b, mp, eps):
      d = len(mp) - 1; r, bs, e = [1] + [0] * (d - 1), [a % r0sq, (-b) % r0sq] + [0] * (d - 2), eps
      while e:
        if e & 1: r = _pm(r, bs, mp)
        e >>= 1
        if e: bs = _pm(bs, bs, mp)
      r[0] = (r[0] - 1) % r0sq; assert all(x % r0 == 0 for x in r)
      return [(r[k] // r0) % r0 for k in range(1, d)]
    eg, ef = r0 ** 2 - 1, (r0 ** 4 - 1) * (r0 ** 2 + r0 + 1)
    g0, g1, g2 = GP; f0, f1, f2, f3, f4 = FP; rels, raw_M, raw_S = [], [], []
    for b in range(1, 96):
      if len(rels) >= 165: break
      b2 = b * b; b3, b4, bm0, gb2, gb1 = b2 * b, b2 * b2, b * m0, g0 * b2, g1 * b
      fb4, fb3, fb2, fb1 = f0 * b4, f1 * b3, f2 * b2, f3 * b
      for a in range(-225, 226):
        if a == 0 or math.gcd(a, b) != 1 or (a - bm0) % p0 == 0: continue
        ng = gb2 + a * (gb1 + g2 * a)
        if ng % r0 == 0 or (fg := _fs(ng, ram_g)) is None: continue
        nf = fb4 + a * (fb3 + a * (fb2 + a * (fb1 + f4 * a)))
        if nf % r0 == 0 or (ff := _fs(nf, ram_f)) is None: continue
        rg, ok = {}, True
        for off, fd, bp, pl, sg in ((0, fg, gbp, GP, 1), (len(g_o), ff, fbp, FP, -1)):
          for p, e in fd.items():
            sv = 0
            for idx, t in bp.get(p, ()):
              if (v := _hv(a, b, p, t, e, pl)): rg[off + idx] = sg * v; sv += v
            if sv != e: ok = False; break
          if not ok: break
        if not ok: continue
        rels.append((a, b)); raw_M.append(rg); raw_S.append(_sm(a, b, GP, eg) + [(-x) % r0 for x in _sm(a, b, FP, ef)])
    n_tr = len(rels) - 12
    ar, ac = list(range(n_tr)), sorted({c for r in raw_M[:n_tr] for c in r})
    def _peel():
      while True:
        ch = False
        for c in list(ac):
          nz = [r for r in ar if c in raw_M[r]]
          if not nz: ac.remove(c); ch = True
          elif len(nz) == 1: ac.remove(c); ar.remove(nz[0]); ch = True
        if not ch: break
    _peel()
    while len(ar) - len(ac) > 6:
      acs = set(ac)
      ar.remove(max(ar, key=lambda r: (sum(1 for c in raw_M[r] if c in acs), r)))
      _peel()
    ar0, ac0_set = list(ar), set(ac)
    wM = {r: {c: raw_M[r][c] for c in raw_M[r] if c in ac0_set} for r in ar}
    wS = {r: list(raw_S[r]) for r in ar}
    sge_st = []
    while len(sge_st) < 12:
      best = None
      for c in ac:
        nz = [r for r in ar if c in wM[r]]
        if 2 <= len(nz) <= 4 and (urs := [r for r in nz if abs(wM[r][c]) == 1]):
          rp = min(urs, key=lambda r: (len(wM[r]), r))
          cand = (len(nz), len(wM[rp]), c, rp)
          if best is None or cand < best: best = cand
      if best is None: break
      _, _, cp, rp = best
      pv_u, pr, ps = wM[rp][cp], wM[rp], wS[rp]
      oth = [r for r in ar if r != rp and cp in wM[r]]
      ok, nrm, nsm = True, {}, {}
      for r in oth:
        fac = wM[r][cp] * pv_u; nr = dict(wM[r]); del nr[cp]
        for k, v in pr.items():
          if k == cp: continue
          nv = nr.get(k, 0) - fac * v
          if abs(nv) > 255: ok = False; break
          if nv: nr[k] = nv
          elif k in nr: del nr[k]
        if not ok: break
        nrm[r] = nr; nsm[r] = [(wS[r][j] - fac * ps[j]) % r0 for j in range(4)]
      if not ok or any(not any(c in nrm.get(r, wM[r]) for r in ar if r != rp) for c in ac if c != cp): break
      for r in oth: wM[r] = nrm[r]; wS[r] = nsm[r]
      sge_st.append((cp, pv_u, dict(pr), list(ps))); ac.remove(cp); ar.remove(rp)
    cl = len(ac); assert len(sge_st) >= 8 and len(ar) == cl + 6
    Mu = [[wM[r].get(c, 0) % r0 for c in ac] for r in ar]; Su = [wS[r] for r in ar]
    assert len(_rref_mod(Mu, r0)[1]) == cl and len(_rref_mod([m + s for m, s in zip(Mu, Su)], r0)[1]) == cl + 3
    rng = random.Random(seed ^ p0)
    _check_fold_and_obs(Mu, r0, 4, rng)
    sol = None
    for _ in range(12):
      sol = run_direct_fold_4sm_bw_pm_basis(Mu[:cl], Mu[cl:], Su[:cl], Su[cl:], 4, 4, r0, rng)
      if sol is not None: break
    assert sol is not None
    v_sge, u_r, _, _, spmv = sol
    cv = {ac[i]: v_sge[i] for i in range(cl)}
    for cp, pv_u, pr, ps in reversed(sge_st):
      cv[cp] = (-pv_u * (sum(v * cv[c] for c, v in pr.items() if c != cp) + sum(ps[k] * u_r[k] for k in range(4)))) % r0
    assert len(cv) == len(ac0_set)
    assert all((sum(v * cv[c] for c, v in raw_M[ri].items() if c in ac0_set) + sum(raw_S[ri][k] * u_r[k] for k in range(4))) % r0 == 0 for ri in ar0)
    cof = (p0 - 1) // r0; gen = next(pow(g, cof, p0) for g in range(2, 50) if pow(g, cof, p0) != 1)
    dl_tab = {pow(gen, k, p0): k for k in range(r0)}
    tr_ab = set(rels[:n_tr]); lam, ok_t = None, 0
    for a in range(1, 150):
      if ok_t >= 10: break
      if (a - m0) % p0 == 0 or (a, 1) in tr_ab: continue
      ng = g0 + a * (g1 + g2 * a)
      if ng % r0 == 0 or (fg := _fs(ng, ram_g)) is None: continue
      dl_p, ok_g = 0, True
      for p, e in fg.items():
        sv = 0
        for idx, t in gbp.get(p, ()):
          if (v := _hv(a, 1, p, t, e, GP)):
            if idx not in cv: ok_g = False; break
            dl_p = (dl_p + v * cv[idx]) % r0; sv += v
        if not ok_g or sv != e: ok_g = False; break
      if not ok_g: continue
      dl_p = (dl_p + _sm(a, 1, GP, eg)[0] * u_r[0]) % r0
      dt = dl_tab[pow((a - m0) % p0, cof, p0)]
      if dt == 0: continue
      if lam is None: lam = (dt * pow(dl_p, -1, r0)) % r0
      assert (lam * dl_p) % r0 == dt; ok_t += 1
    assert ok_t == 10
    out_fields.append({
      "p0": p0, "r0": r0, "live_two_sided_rels": len(rels), "sge_elim_cols": len(sge_st),
      "N_post_sge": cl, "surplus": 6, "rank_M_sge": cl, "rank_MS_sge": cl + 3,
      "rank_O_N": cl, "rank_K_N": cl, "spmv_calls": spmv,
      "recon_2core_residual_errors": 0, "unseen_targets_verified": ok_t,
    })
  return {
    "ok": True, "n_fields": 2, "bsgs_used_in_matrix_or_solve": False,
    "rank_based_selection_used": False, "planted_kernel": False, "fields": out_fields,
  }


def verify_deg72_multilevel_and_multiseed_live(tbl: dict, q_lb: float, full_wits: bool = False) -> dict:
  from verify_stage4_cohorts import _verify_deg72_wit
  ml, ms = tbl["deg72_multilevel_exp4"], tbl["deg72_multiseed_u4"]
  d12 = ml["d12_pooled"]
  assert int(d12["roots"]) == 240 and int(d12["1st_att"]) + int(d12["d2_att"]) == 562 and int(d12["total_fail"]) == 2
  assert float(d12["sh_collision_pct"]) == 0.0 and float(d12["oe_work"]) <= 1.01
  q_fr, s_c = Fr(f"{q_lb:.9f}"), int(ml["S_CAP"])
  qn, qd = q_fr.numerator, q_fr.denominator
  Np, Dp = [1], [1]
  for _ in range(s_c): Np.append(Np[-1] * qn); Dp.append(Dp[-1] * qd)
  n_paths = n_ok = 0
  for arm in ml["arms"].values():
    assert int(arm["u_val"]) in (-5, 4) and sum(int(p[3]) for p in arm["paths"]) == int(arm["Y_ok"])
    for tau, f_ix, _, ok_f in arm["paths"]:
      tau, f_ix, ok_f = int(tau), int(f_ix), int(ok_f)
      assert 1 <= tau <= s_c and ((ok_f == 1 and f_ix == -1) or (ok_f == 0 and f_ix == tau - 1))
      lhs = Np[s_c] + sum(Np[s_c - s_i] * Dp[s_i - 1] * ((qd - qn) - (qd if (not ok_f and s_i == tau) else 0)) for s_i in range(1, tau + 1))
      assert lhs == ((Np[s_c - tau] * Dp[tau]) if ok_f else 0)
      n_paths += 1; n_ok += ok_f
  assert n_paths == 240 and n_ok == 167
  exp4_wits = ml["witnesses_8"] if full_wits else (ml["witnesses_8"][0], ml["witnesses_8"][7])
  for w in exp4_wits:
    _verify_deg72_wit(int(w["u_val"]), int(w["sd"]), int(w["q"]), [int(x) for x in w["v"]], w["lpf"], w["lpg"], 1 << 24, 1 << 24)
  seeds_u = [int(s["u"]) for s in ms["valid_h39_bls12_seeds"]]
  assert seeds_u == [4, -5, -185, 229]
  for s in ms["valid_h39_bls12_seeds"]:
    u_s, r_s, p_s = int(s["u"]), int(s["r"]), int(s["p"])
    assert r_s == u_s ** 4 - u_s ** 2 + 1 and ((u_s - 1) ** 2) % 3 == 0 and p_s == (((u_s - 1) ** 2) // 3) * r_s + u_s
    assert _is_prime(r_s) and _is_prime(p_s)
  jd = ms["joint_stage12_2core_cert_diag"]
  assert int(jd["n_fail_below_0p02"]) == 0 and float(jd["min_top_retention_after_2p5pct_drop"]) >= 0.93
  n_orb, max_fano = 0, 0.0
  for rg in ms["rungs"].values():
    assert int(rg["u"]) in seeds_u
    cs = [int(o[2]) for o in rg["orbits"]]
    m_c = sum(cs) / len(cs); v_c = sum((x - m_c) ** 2 for x in cs) / (len(cs) - 1)
    n_orb += len(cs); max_fano = max(max_fano, v_c / m_c)
  assert n_orb == 49 and max_fano < 1.30
  for w in ms["live_witnesses"]:
    _verify_deg72_wit(int(w["u"]), int(w["sd"]), int(w["q"]), [int(x) for x in w["ab"]], w["lpf"], w["lpg"], 1024, 1024, int(w["s"]), int(w["t"]))
  return {"ok": True, "d12_reached": 562, "d12_fails": 2, "oe_work": round(float(d12["oe_work"]), 4), "exp4_paths": [n_paths, n_ok], "multiseed_u": seeds_u, "multiseed_orbits": n_orb, "multiseed_max_fano": round(max_fano, 4), "ok0_prim_wits_verified": len(exp4_wits) + len(ms["live_witnesses"])}
