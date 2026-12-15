"""Live Docker verification of genuine unscaled high-Lambda deg-(72, 24) f-descent BFS (bfs48),
strictly separate unsaturated g-side cohort (g24: 12 g_ctrl + 12 real reached g_d1), and the
204-ideal actual-U_BLS plain 16D Minkowski LLL both-sides bridge (P0-B).
Reconstructs Lam_ret, Lam_raw, and E1..E4 LIVE from primitive visit inputs via finite-mesh (mesh=64)
Buchstab-Dickman numerical quadrature and computes live transformed-moment diagnostics
(mean_X^2, rel_var_X, kurtosis_X for X = sqrt(G/Lam)) supporting H5-M, H5-V, H5-K."""
from __future__ import annotations

import base64
import itertools
import json
import lzma
import math
import struct

from audit_algebra import H39, U_BLS, W1
from certify_bounds import (
 RSTEP,
 _rho_tables,
 _smooth_part_upper,
 _surv_upper,
 load_s4_cohort,
)
from verify_s34_aux import _ev_mod_asc, _exact_norm_deg72_int, _is_prime

_F_MISS_PRIMES = (547, 991, 1117, 1237)
_SLACK_BITS = 3.0


def _brent_split(n: int) -> int:
 if (n & 1) == 0:
  return 2
 for c in range(1, 32):
  y = 2; m = 128; g = 1; r = 1; q_b = 1
  while g == 1:
   x = y
   for _ in range(r):
    y = (y * y + c) % n
   k = 0
   while k < r and g == 1:
    ys = y
    for _ in range(min(m, r - k)):
     y = (y * y + c) % n
     q_b = (q_b * abs(x - y)) % n
    g = math.gcd(q_b, n)
    k += m
   r <<= 1
  if g == n:
   g = 1
   while g == 1:
    ys = (ys * ys + c) % n
    g = math.gcd(abs(x - ys), n)
  if 1 < g < n:
   return g
 return n


def _assert_smooth_bf(n: int, bf_lim: int, ps65: list[int]) -> None:
 for pr in ps65:
  while n % pr == 0:
   n //= pr
  if n == 1:
   return
 stk = [n]
 while stk:
  x = stk.pop()
  if x == 1:
   continue
  if _is_prime(x):
   assert x <= bf_lim, f"Prime factor {x} > B_F={bf_lim}"
   continue
  fac = _brent_split(x)
  assert 1 < fac < x
  stk.append(fac)
  stk.append(x // fac)


def _build_cap_rows(nv: float, lx: float, max_cap: float, mesh: int = 64, kA: int = 12):
 """Build truncated Buchstab-Dickman cofactor-window convolution rows up to max_cap."""
 h = (nv - lx) / float(mesh)
 b_cut = max(lx, nv - math.log2(0.8 / 0.5))
 iA = int(round((b_cut - lx) / h))
 wA = [math.log1p(h / (lx + i * h)) if i < iA else 0.0 for i in range(mesh)]
 wB = [math.log1p(h / (lx + i * h)) if i >= iA else 0.0 for i in range(mesh)]
 wA_r = wA[:iA][::-1]
 wB_r = wB[iA:mesh][::-1]
 nB_w = mesh - iA
 sumprod = math.sumprod
 PA = [[1.0]]
 for j in range(1, kA + 1):
  max_idx = int(math.floor((max_cap - j * lx) / h))
  if max_idx < 0 or not PA[-1]:
   PA.append([])
   continue
  prev = PA[-1]
  np_v = len(prev)
  inv_j = 1.0 / float(j)
  nxt = [0.0] * (max_idx + 1)
  for c in range(max_idx + 1):
   a0 = max(0, c - iA + 1)
   a1 = min(np_v, c + 1)
   if a0 < a1:
    b0 = iA - 1 - (c - a0)
    nxt[c] = sumprod(prev[a0:a1], wA_r[b0 : b0 + (a1 - a0)]) * inv_j
  PA.append(nxt)
 PB = []
 for jA in range(kA + 1):
  rowA = PA[jA]
  j = jA + 1
  max_idx = int(math.floor((max_cap - j * lx) / h))
  if not rowA or max_idx < iA:
   PB.append([])
   continue
  np_v = len(rowA)
  rowB = [0.0] * (max_idx + 1)
  for c in range(iA, max_idx + 1):
   a0 = max(0, c - mesh + 1)
   a1 = min(np_v, c - iA + 1)
   if a0 < a1:
    b0 = nB_w - 1 - (c - iA - a0)
    rowB[c] = sumprod(rowA[a0:a1], wB_r[b0 : b0 + (a1 - a0)])
  PB.append(rowB)
 return PA, PB, h, iA


def _p_smooth_cap_fast(m_bits: float, lx: float, nv: float, T0: float, PA: list, PB: list, h: float, iA: int, rtab: tuple, ntab: int) -> float:
 """Fast Buchstab-Dickman smooth probability WITH (T0, kA=12, kB=1) cofactor-cap retention."""
 if m_bits <= lx:
  return 1.0
 inv_rs = 1.0 / RSTEP
 inv_lx = 1.0 / lx
 if nv <= lx:
  ii = int(round((m_bits * inv_lx) * inv_rs))
  return rtab[ii] if ii < ntab else 0.0
 lim_cap = min(m_bits, T0)
 tot = 0.0
 step_idx = h * inv_lx * inv_rs
 inv_h = 1.0 / h
 sumprod = math.sumprod
 tget = rtab.__getitem__
 _cnt, _isl = itertools.count, itertools.islice
 for jA, rowA in enumerate(PA):
  if rowA:
   j_lx = jA * lx
   j_hh = 0.5 * jA * h
   mi = int((lim_cap - j_lx - j_hh) * inv_h)
   if mi >= 0:
    max_idx = mi if mi < len(rowA) else len(rowA) - 1
    k0 = (m_bits - j_lx - j_hh) * inv_lx * inv_rs + 0.5
    if k0 < ntab:
     if k0 - max_idx * step_idx >= 0.0:
      tot += sumprod(rowA[: max_idx + 1], map(tget, map(int, _isl(_cnt(k0, -step_idx), max_idx + 1))))
     else:
      c0 = int(k0 / step_idx) + 1 if k0 >= 0.0 else 0
      if c0 > max_idx + 1: c0 = max_idx + 1
      if c0 > 0:
       tot += sumprod(rowA[:c0], map(tget, map(int, _isl(_cnt(k0, -step_idx), c0))))
      if c0 <= max_idx:
       tot += sum(rowA[c0 : max_idx + 1])
    else:
     for idx in range(max_idx + 1):
      ii = int(k0 - idx * step_idx)
      tot += rowA[idx] * (1.0 if ii <= 500 else (tget(ii) if ii < ntab else 0.0))
  rowB = PB[jA]
  if rowB:
   j = jA + 1
   j_lx = j * lx
   j_hh = 0.5 * j * h
   mi = int((lim_cap - j_lx - j_hh) * inv_h)
   if mi >= iA:
    max_idx = mi if mi < len(rowB) else len(rowB) - 1
    k0 = (m_bits - j_lx - j_hh) * inv_lx * inv_rs + 0.5
    k_start = k0 - iA * step_idx
    if k_start < ntab:
     if k0 - max_idx * step_idx >= 0.0:
      tot += sumprod(rowB[iA : max_idx + 1], map(tget, map(int, _isl(_cnt(k_start, -step_idx), max_idx - iA + 1))))
     else:
      n_pos = int(k_start / step_idx) + 1 if k_start >= 0.0 else 0
      c0 = iA + n_pos
      if c0 > max_idx + 1: c0 = max_idx + 1
      if c0 > iA:
       tot += sumprod(rowB[iA:c0], map(tget, map(int, _isl(_cnt(k_start, -step_idx), c0 - iA))))
      if c0 <= max_idx:
       tot += sum(rowB[c0 : max_idx + 1])
    else:
     for idx in range(iA, max_idx + 1):
      ii = int(k0 - idx * step_idx)
      tot += rowB[idx] * (1.0 if ii <= 500 else (tget(ii) if ii < ntab else 0.0))
 return tot


def _reconstruct_visit_analytic(
 q: int, side: int, n_uc: int, Tf: float, Tg: float, lx_bits: float, slack_bits: float,
 qbins_1e2: list, log2_u8: float, c_f4: float,
) -> tuple[float, float, list[float]]:
 """Reconstruct Lam_ret, Lam_raw, and [E1_an, E2_an, E3_an, E4_an] LIVE from primitive visit parameters."""
 nB = (80 * q) // 100
 nv = math.log2(float(nB))
 lq = math.log2(float(q))
 T0f, T0g = Tf - slack_bits, Tg - slack_bits
 rtab = _rho_tables()[1]
 ntab = len(rtab)
 inv_rs = 1.0 / RSTEP
 PA, PB, h, iA = _build_cap_rows(nv, lx_bits, max(T0f, T0g), mesh=64, kA=12) if nv > lx_bits else ([], [], 0.0, 0)
 w_b = 1.0 / float(len(qbins_1e2))
 cf_mult = 3.5 if side == 1 else 4.5
 cg_mult = 1.5 if side == 1 else 0.5
 l1 = l2 = l3 = l4 = pr_raw = pr_ret = 0.0
 inv_nv = 1.0 / nv
 for qb_row in qbins_1e2:
  cf_b = float(qb_row[0]) * 1e-2
  cg_b = float(qb_row[1]) * 1e-2
  nf_b = cf_mult * lq + cf_b
  ng_b = cg_mult * lq + log2_u8 + cg_b
  l1 += w_b * _smooth_part_upper(nf_b - Tf, lx_bits) * _smooth_part_upper(ng_b - Tg, lx_bits)
  pTf = _surv_upper(nf_b, lx_bits, Tf)
  pTg = _surv_upper(ng_b, lx_bits, Tg)
  p0f = _surv_upper(nf_b, lx_bits, T0f)
  p0g = _surv_upper(ng_b, lx_bits, T0g)
  l2 += w_b * pTf * pTg
  l3 += w_b * pTf * p0g
  l4 += w_b * p0f * p0g
  if_i = int(round((nf_b * inv_nv) * inv_rs))
  ig_i = int(round((ng_b * inv_nv) * inv_rs))
  pr_raw += w_b * (1.0 if if_i <= 500 else (rtab[if_i] if if_i < ntab else 0.0)) * (1.0 if ig_i <= 500 else (rtab[ig_i] if ig_i < ntab else 0.0))
  pr_ret += w_b * _p_smooth_cap_fast(nf_b, lx_bits, nv, T0f, PA, PB, h, iA, rtab, ntab) * _p_smooth_cap_fast(ng_b, lx_bits, nv, T0g, PA, PB, h, iA, rtab, ntab)
 lam_raw = max(1e-6, float(n_uc) * pr_raw * c_f4)
 lam_ret = max(1e-6, float(n_uc) * pr_ret * c_f4)
 ejs = [float(n_uc) * (lj + pr_raw) for lj in (l1, l2, l3, l4)]
 return lam_ret, lam_raw, ejs


def _primes_upto(lim: int = 65536) -> list[int]:
 sv = bytearray(b"\x01") * (lim + 1)
 sv[0] = sv[1] = 0
 for i in range(2, math.isqrt(lim) + 1):
  if sv[i]:
   sv[i * i : lim + 1 : i] = b"\x00" * ((lim - i * i) // i + 1)
 return [i for i, v in enumerate(sv) if v]


def _x_transformed_moments(ratios: list[float]) -> dict:
 """Empirical central moments (divisor n, non-excess kurtosis) of X = sqrt(ratio)."""
 xs = [math.sqrt(max(0.0, v)) for v in ratios]
 n = len(xs)
 m = sum(xs) / float(n)
 m2 = sum((x - m) ** 2 for x in xs) / float(n)
 m4 = sum((x - m) ** 4 for x in xs) / float(n)
 return {
  "n": n,
  "mean_X_sq": round(m * m, 5),
  "rel_var_X": round(m2 / max(m * m, 1e-18), 6),
  "kurtosis_X": round(m4 / max(m2 * m2, 1e-36), 4),
 }


def _zero_contam_kurt(ratios: list[float], eps: float = 0.001) -> dict:
 """Mixture (1 - eps) * empirical(sqrt(ratios)) + eps * delta_0 sensitivity to rare structural zeros."""
 xs = [math.sqrt(max(0.0, v)) for v in ratios]
 n = len(xs)
 w = (1.0 - eps) / float(n)
 m = sum(w * x for x in xs)
 m2 = eps * (m * m) + sum(w * ((x - m) ** 2) for x in xs)
 m4 = eps * (m ** 4) + sum(w * ((x - m) ** 4) for x in xs)
 return {
  "eps_zero": eps,
  "mean_X_sq": round(m * m, 5),
  "rel_var_X": round(m2 / max(m * m, 1e-18), 6),
  "kurtosis_X": round(m4 / max(m2 * m2, 1e-36), 4),
 }


def verify_deg72_highlam_bfs48_live(root, m0_val: float, ps65: list[int] | None = None) -> dict:
 """Live Docker reconstruction of:
 (1) Campaign 1 (bfs48): 48-tree / 59-visit f-descent adaptive FIFO BFS (u=-5, B_F=2^24),
 (2) Campaign 2 (g24): strictly separate 24-visit unsaturated g-side cohort (12 g_ctrl + 12 real reached g_d1, B_F=2^23),
 (3) 4 bit-exact deg-(72, 24) witnesses covering f d=0, f d=1, g_ctrl, g_d1,
 (4) P0-B: 204-ideal genuine 381-bit U_BLS plain 16D Minkowski LLL matched both-sides bridge."""
 if ps65 is None:
  ps65 = _primes_upto(65536)
 hl = load_s4_cohort("deg72_highlam_bfs48", root)
 assert hl["sc"] == "h39_deg72_highlam_v2_prim" and int(hl["u"]) == -5
 tau_l, vc, gc, w4 = hl["tau"], hl["vc"], hl["gc"], hl["w4"]
 qbf, qbg = hl["qbf"], hl["qbg"]
 assert len(qbf) == 24 and len(qbg) == 24
 c_f4 = 1.0
 for pr in _F_MISS_PRIMES:
  c_f4 *= (1.0 - 12.0 / float(pr))
 log2_u8 = 8.0 * math.log2(float(abs(int(hl["u"]))))
 bf_f, bf_g = int(hl["bf_f"]), int(hl["bf_g"])
 lx_f, lx_g = math.log2(float(bf_f)), math.log2(float(bf_g))
 n_t_hl, n_v_hl = len(tau_l), len(vc[0])
 assert n_t_hl == 48 and sum(tau_l) == n_v_hl == 59 and len(vc) == 12 and len(w4) == 4
 assert len(gc) == 11 and len(gc[0]) == 24

 # 1. Verify all 4 bit-exact deg-(72, 24) witnesses (f d=0, f d=1, g_ctrl, g_d1)
 for rw_i in w4:
  sd_i, _dp, bf_w, q_w, s_w, t_w, v_w, lpf_w, lpg_w = rw_i
  assert len(v_w) == 16 and _is_prime(int(q_w)) and _ev_mod_asc(H39, int(s_w), int(q_w)) == 0
  wv = _ev_mod_asc(W1, int(s_w), int(q_w))
  if int(sd_i) == 1:
   assert (pow(int(t_w), 9, int(q_w)) - wv * pow(int(t_w), 6, int(q_w)) + wv * pow(int(t_w), 3, int(q_w)) - wv) % int(q_w) == 0
  else:
   assert (pow(int(t_w), 3, int(q_w)) + 5 * wv) % int(q_w) == 0
  assert (_ev_mod_asc(v_w[:8], int(s_w), int(q_w)) - int(t_w) * _ev_mod_asc(v_w[8:], int(s_w), int(q_w))) % int(q_w) == 0
  nf_w, ng_w = _exact_norm_deg72_int([int(x) for x in v_w], -5)
  nB_w = (80 * int(q_w)) // 100
  rf_w, rg_w = (nf_w // int(q_w), ng_w) if int(sd_i) == 1 else (nf_w, ng_w // int(q_w))
  assert (nf_w % int(q_w) == 0 and rf_w % int(q_w) != 0 and ng_w % int(q_w) != 0) if int(sd_i) == 1 else (ng_w % int(q_w) == 0 and rg_w % int(q_w) != 0 and nf_w % int(q_w) != 0)
  for lp in lpf_w:
   lpi = int(lp)
   assert int(bf_w) < lpi <= nB_w and _is_prime(lpi) and rf_w % lpi == 0
   while rf_w % lpi == 0:
    rf_w //= lpi
  for lp in lpg_w:
   lpi = int(lp)
   assert int(bf_w) < lpi <= nB_w and _is_prime(lpi) and rg_w % lpi == 0
   while rg_w % lpi == 0:
    rg_w //= lpi
  _assert_smooth_bf(rf_w, int(bf_w), ps65)
  _assert_smooth_bf(rg_w, int(bf_w), ps65)

 # 2. LIVE finite-mesh=64 Buchstab-Dickman reconstruction for Campaign 1 (bfs48)
 bfs_rec = []
 for i in range(n_v_hl):
  dp_i, sd_i, q_i, nuc_i = int(vc[0][i]), int(vc[1][i]), int(vc[2][i]), int(vc[3][i])
  tf_i, tg_i, g_i, b_emp = float(vc[4][i]), float(vc[5][i]), int(vc[6][i]), int(vc[7][i])
  njs_i = [int(vc[8 + j][i]) for j in range(4)]
  qbs = qbf if sd_i == 1 else qbg
  l_ret, l_raw, ejs_i = _reconstruct_visit_analytic(q_i, sd_i, nuc_i, tf_i, tg_i, lx_f, _SLACK_BITS, qbs, log2_u8, c_f4)
  bfs_rec.append((dp_i, sd_i, g_i, b_emp, l_ret, l_raw, njs_i, ejs_i))

 def _eval_bfs48(use_ret: bool) -> dict:
  xs, d0_x, d1_x, p0_h5s, lams = [], [], [], [], []
  njs_m = [0.0] * 4
  n_emp = 0
  per_tree = []
  pos = 0
  for tl in tau_l:
   tr = bfs_rec[pos : pos + tl]
   pos += tl
   tx = 0.0
   for dp_i, _sd, g_i, b_emp, l_ret, l_raw, njs, ejs in tr:
    if b_emp != 0 or g_i == 0:
     n_emp += 1
    lam_v = l_ret if use_ret else l_raw
    x_v = g_i / lam_v
    xs.append(x_v); lams.append(lam_v); tx += x_v
    (d1_x if dp_i >= 1 else d0_x).append(x_v)
    p0_h5s.append(max(0.001, 1.0 / (1.0 + 0.5 * m0_val * lam_v)))
    for j in range(4):
     njs_m[j] += njs[j] / max(ejs[j], 1e-9)
   per_tree.append((tl, tx))
  n = len(xs)
  mean_x = sum(xs) / float(n)
  var_x = sum((x - mean_x) ** 2 for x in xs) / float(n - 1)
  cv2 = var_x / max(mean_x * mean_x, 1e-18)
  tot_x = sum(t[1] for t in per_tree)
  loto = [(tot_x - tx) / float(n - tl) for tl, tx in per_tree]
  return {
   "live_reconstructed_from_primitives": True,
   "n_trees": n_t_hl, "n_visits": n, "empty_visits": n_emp,
   "empty_rate": round(n_emp / float(n), 6),
   "mean_p0_H5_at_m0": round(sum(p0_h5s) / float(n), 5),
   "min_Lam": round(min(lams), 3), "mean_Lam": round(sum(lams) / float(n), 3),
   "mean_G_over_Lam": round(mean_x, 5),
   "loto_mean_G_over_Lam": [round(min(loto), 5), round(max(loto), 5)],
   "d0_mean_G_over_Lam": round(sum(d0_x) / len(d0_x), 5),
   "d1_mean_G_over_Lam": round(sum(d1_x) / len(d1_x), 5),
   "d1_over_d0": round((sum(d1_x) / len(d1_x)) / (sum(d0_x) / len(d0_x)), 4),
   "cv2_unbiased": round(cv2, 5),
   "x_moments_d0": _x_transformed_moments(d0_x),
   "x_moments_d1": _x_transformed_moments(d1_x),
   "mean_Nj_over_Ej_an": [round(v / float(n), 5) for v in njs_m],
  }

 bfs48_ret = _eval_bfs48(True)
 bfs48_raw = _eval_bfs48(False)
 assert bfs48_ret["empty_visits"] == 0 and bfs48_ret["mean_G_over_Lam"] > m0_val
 assert bfs48_ret["x_moments_d0"]["mean_X_sq"] >= m0_val and bfs48_ret["x_moments_d1"]["mean_X_sq"] >= m0_val
 assert bfs48_ret["x_moments_d0"]["rel_var_X"] < (1.0 / 60.0) + 2.0 / (bfs48_ret["x_moments_d0"]["mean_X_sq"] * bfs48_ret["min_Lam"])
 assert bfs48_ret["x_moments_d1"]["rel_var_X"] < (1.0 / 60.0) + 2.0 / (bfs48_ret["x_moments_d1"]["mean_X_sq"] * bfs48_ret["min_Lam"])
 assert bfs48_ret["x_moments_d0"]["kurtosis_X"] < 4.0 and bfs48_ret["x_moments_d1"]["kurtosis_X"] < 4.0
 assert bfs48_ret["d1_over_d0"] >= 1.0 and max(bfs48_ret["mean_Nj_over_Ej_an"]) <= 0.40 < 2.0

 # 3. LIVE finite-mesh=64 Buchstab-Dickman reconstruction for Campaign 2 (g24 unsaturated, NEVER pooled with f)
 g_rec = []
 for i in range(24):
  is_d1, q_i, nuc_i = int(gc[0][i]), int(gc[1][i]), int(gc[2][i])
  tf_i, tg_i, g_i, b_emp = float(gc[3][i]), float(gc[4][i]), int(gc[5][i]), int(gc[6][i])
  njs_i = [int(gc[7 + j][i]) for j in range(4)]
  l_ret, l_raw, ejs_i = _reconstruct_visit_analytic(q_i, 0, nuc_i, tf_i, tg_i, lx_g, _SLACK_BITS, qbg, log2_u8, c_f4)
  g_rec.append((is_d1, g_i, b_emp, l_ret, l_raw, njs_i, ejs_i))

 def _eval_g24(use_ret: bool) -> dict:
  gl_c, gl_d, p0_h5s, lams = [], [], [], []
  njs_m = [0.0] * 4
  n_emp = 0
  for is_d1, g_i, b_emp, l_ret, l_raw, njs, ejs in g_rec:
   if b_emp != 0 or g_i == 0:
    n_emp += 1
   lam_v = l_ret if use_ret else l_raw
   lams.append(lam_v)
   (gl_d if is_d1 else gl_c).append(g_i / lam_v)
   p0_h5s.append(max(0.001, 1.0 / (1.0 + 0.5 * m0_val * lam_v)))
   for j in range(4):
    njs_m[j] += njs[j] / max(ejs[j], 1e-9)
  all_x = gl_c + gl_d
  n = len(all_x)
  mean_x = sum(all_x) / float(n)
  var_x = sum((x - mean_x) ** 2 for x in all_x) / float(n - 1)
  return {
   "live_reconstructed_from_primitives": True,
   "unweighted_cohort_means": True,
   "n_g_ctrl": len(gl_c), "n_g_d1": len(gl_d), "empty_visits": n_emp,
   "empty_rate": round(n_emp / float(n), 6),
   "mean_p0_H5_at_m0": round(sum(p0_h5s) / float(n), 5),
   "min_Lam": round(min(lams), 3), "mean_Lam": round(sum(lams) / float(n), 3),
   "min_G": min(x[1] for x in g_rec), "max_G": max(x[1] for x in g_rec),
   "mean_G_over_Lam": round(mean_x, 5),
   "cv2_unbiased": round(var_x / max(mean_x * mean_x, 1e-18), 5),
   "d1_over_ctrl": round((sum(gl_d) / len(gl_d)) / (sum(gl_c) / len(gl_c)), 4),
   "x_moments_ctrl": _x_transformed_moments(gl_c),
   "x_moments_d1": _x_transformed_moments(gl_d),
   "mean_Nj_over_Ej_an": [round(v / float(n), 5) for v in njs_m],
  }

 g24_ret = _eval_g24(True)
 g24_raw = _eval_g24(False)
 assert g24_ret["n_g_ctrl"] == 12 and g24_ret["n_g_d1"] == 12 and g24_ret["empty_visits"] == 0
 assert g24_ret["mean_G_over_Lam"] > m0_val and g24_ret["min_Lam"] >= 23.0
 assert g24_ret["x_moments_ctrl"]["mean_X_sq"] >= m0_val and g24_ret["x_moments_d1"]["mean_X_sq"] >= m0_val
 assert g24_ret["x_moments_ctrl"]["rel_var_X"] < (1.0 / 60.0) + 2.0 / (g24_ret["x_moments_ctrl"]["mean_X_sq"] * g24_ret["min_Lam"])
 assert g24_ret["x_moments_d1"]["rel_var_X"] < (1.0 / 60.0) + 2.0 / (g24_ret["x_moments_d1"]["mean_X_sq"] * g24_ret["min_Lam"])
 assert g24_ret["x_moments_ctrl"]["kurtosis_X"] < 4.0 and g24_ret["x_moments_d1"]["kurtosis_X"] < 4.0
 assert 0.95 <= g24_ret["d1_over_ctrl"] <= 1.10 and max(g24_ret["mean_Nj_over_Ej_an"]) <= 0.40 < 2.0

 return {
  "ok": True,
  "arm": "f_bfs48_and_g24_unsat_strictly_separate_never_pooled",
  "live_reconstructed_from_primitives": True,
  "m_0_checked": m0_val,
  "N_trees": n_t_hl, "N_visits_f": n_v_hl, "N_visits_g24": 24,
  "empty_visits_total": bfs48_ret["empty_visits"] + g24_ret["empty_visits"],
  "depth_dist_f": {"0": sum(1 for d in vc[0] if d == 0), "1": sum(1 for d in vc[0] if d == 1)},
  "B_F_f": bf_f, "B_F_g": bf_g, "raw_witnesses_deg72_verified": len(w4),
  "f_bfs48_Lam_ret": bfs48_ret,
  "f_bfs48_Lam_raw_unclipped": bfs48_raw,
  "g24_unsat_separate_Lam_ret": g24_ret,
  "g24_unsat_separate_Lam_raw_unclipped": g24_raw,
  "prod_u_bls_both_sides_bridge": verify_prod_u_bls_bridge_live(root, m0_val),
 }


_M8_PROD_U = (
 (128, 0, 64, 144, -64, 240, 304, -336),
 (0, 162, -7, 88, 329, -206, 500, 598),
 (64, -7, 285, -45, 134, 706, -573, 1039),
 (144, 88, -45, 572, -167, 204, 1511, -1485),
 (-64, 329, 134, -167, 1208, -504, 298, 3265),
 (240, -206, 706, 204, -504, 2605, -1375, 393),
 (304, 500, -573, 1511, 298, -1375, 5699, -3550),
 (-336, 598, 1039, -1485, 3265, 393, -3550, 12600),
)


def _mul_h39_mod(a, b, q: int) -> list[int]:
 res = [0] * 15
 for i, ai in enumerate(a):
  if ai:
   for j, bj in enumerate(b):
    res[i + j] += ai * bj
 for d in range(14, 7, -1):
  c = res[d]
  if c:
   sh = d - 8
   res[sh] -= c; res[sh + 2] += 2 * c; res[sh + 3] -= 3 * c
   res[sh + 4] -= 3 * c; res[sh + 5] += 3 * c; res[sh + 6] += 2 * c
 return [x % q for x in res[:8]]


def _norm_h39_mod(c, q: int) -> int:
 cur, M = [x % q for x in c], [[0] * 8 for _ in range(8)]
 for col in range(8):
  for row in range(8): M[row][col] = cur[row]
  if col < 7:
   hi = cur[7]; cur = [0] + cur[:7]
   if hi:
    cur[0] = (cur[0] - hi) % q; cur[2] = (cur[2] + 2 * hi) % q; cur[3] = (cur[3] - 3 * hi) % q
    cur[4] = (cur[4] - 3 * hi) % q; cur[5] = (cur[5] + 3 * hi) % q; cur[6] = (cur[6] + 2 * hi) % q
 det = 1
 for k in range(8):
  piv = next((i for i in range(k, 8) if M[i][k] % q != 0), -1)
  if piv < 0: return 0
  if piv != k: M[k], M[piv] = M[piv], M[k]; det = (-det) % q
  pv = M[k][k]; det = (det * pv) % q; inv = pow(pv, q - 2, q)
  for i in range(k + 1, 8):
   f = (M[i][k] * inv) % q
   if f:
    for j in range(k + 1, 8): M[i][j] = (M[i][j] - f * M[k][j]) % q
 return det


def _ev_deg72_mod_u(ab, side: str, q: int) -> int:
 a, b, w1 = [x % q for x in ab[:8]], [x % q for x in ab[8:]], [x % q for x in W1]
 a2, b2 = _mul_h39_mod(a, a, q), _mul_h39_mod(b, b, q)
 a3, b3 = _mul_h39_mod(a2, a, q), _mul_h39_mod(b2, b, q)
 if side == "f":
  a6, b6 = _mul_h39_mod(a3, a3, q), _mul_h39_mod(b3, b3, q)
  a9, b9 = _mul_h39_mod(a6, a3, q), _mul_h39_mod(b6, b3, q)
  a6b3, a3b6 = _mul_h39_mod(a6, b3, q), _mul_h39_mod(a3, b6, q)
  wt1 = _mul_h39_mod(w1, [(a3b6[i] - a6b3[i] - b9[i]) % q for i in range(8)], q)
  return _norm_h39_mod([(a9[i] + wt1[i]) % q for i in range(8)], q)
 wb3, um = _mul_h39_mod(w1, b3, q), U_BLS % q
 return _norm_h39_mod([(a3[i] - um * wb3[i]) % q for i in range(8)], q)


def _abs_det16_bareiss(B: list[list[int]]) -> int:
 """Exact integer Bareiss determinant |det(B)| for 16x16 lattice basis B."""
 A = [[int(x) for x in r] for r in B]
 prev = 1
 for k in range(16):
  if A[k][k] == 0:
   piv = next((r for r in range(k + 1, 16) if A[r][k] != 0), -1)
   if piv < 0: return 0
   A[k], A[piv] = A[piv], A[k]
  pk = A[k][k]
  for i in range(k + 1, 16):
   aik = A[i][k]
   for j in range(k + 1, 16):
    A[i][j] = (A[i][j] * pk - aik * A[k][j]) // prev
  prev = pk
 return abs(A[15][15])


def verify_prod_u_bls_bridge_live(root, m0_val: float) -> dict:
 """Live Docker verification of P0-B (204 genuine 381-bit U_BLS ideals reduced offline via plain 16D Minkowski LLL:
 27 f-pairs + 27 g-pairs + 96 qb=96/128 interior ideals, strictly separate f and g):
 verifies live 4 bit-exact 381-bit witnesses (7-base Miller-Rabin probable-prime checks on >64-bit q,
 H_39/f/g root congruences, 16x16 ideal-lattice membership, exact integer |det(B)| == q, 16D Minkowski
 Gram-Schmidt parity, and parent->child deg-(72,24) norm divisibilities on both f and g) and recomputes
 cohort statistics + transformed moments of X_proxy = sqrt(M_arith / Lam_eq) from the 204 stored per-ideal
 summary rows without regenerating the 204 offline LLL reductions."""
 dr_txt = load_s4_cohort("prod_u_bls_both_sides_bridge", root)
 assert isinstance(dr_txt, str) and len(dr_txt) <= 4096
 blob = lzma.decompress(base64.b85decode(dr_txt.encode("ascii")))
 mlen = struct.unpack_from("<I", blob, 0)[0]
 d = json.loads(blob[4 : 4 + mlen].decode("utf-8"))
 assert d["s"] == "h39_prod_u_matched_fg_v2" and int(d["u"]) == U_BLS and d.get("mode") is None
 off = 4 + mlen
 w4 = d["w4"]
 assert len(w4) == 4
 _mv = lambda v: [sum(_M8_PROD_U[i][k] * v[k] for k in range(8)) for i in range(8)] + [sum(_M8_PROD_U[i][k] * v[8 + k] for k in range(8)) for i in range(8)]
 _dot = lambda u, v: sum(u[k] * v[k] for k in range(16))
 d1_sides, w_bits = set(), {}
 for w in w4:
  lo, hi = blob[off : off + 256], blob[off + 256 : off + 512]; off += 512
  bflat = [((lo[k] | (hi[k] << 8)) >> 1) ^ -((lo[k] | (hi[k] << 8)) & 1) for k in range(256)]
  B = [bflat[16 * i : 16 * (i + 1)] for i in range(16)]
  q, s, t, side = int(w["q"], 16), int(w["s"], 16), int(w["t"], 16), w["sd"]
  w_bits[w["a"]] = round(math.log2(q), 2)
  assert _is_prime(q) and _ev_mod_asc(H39, s, q) == 0
  wv = _ev_mod_asc(W1, s, q)
  if side == "f":
   assert (pow(t, 9, q) - wv * pow(t, 6, q) + wv * pow(t, 3, q) - wv) % q == 0
  else:
   assert (pow(t, 3, q) - U_BLS * wv) % q == 0
  for row in B:
   assert (_ev_mod_asc(row[:8], s, q) - t * _ev_mod_asc(row[8:], s, q)) % q == 0
  assert _abs_det16_bareiss(B) == q
  Bs, MBs, Bn, prod_bi, det, b0_n = [], [], [], 1.0, 1.0, 0.0
  for i in range(16):
   ri = B[i]
   bi = math.sqrt(_dot(ri, _mv(ri)))
   if i == 0: b0_n = bi
   prod_bi *= bi
   v = [float(x) for x in ri]
   for j in range(i):
    mu = _dot(ri, MBs[j]) / Bn[j]
    bsj = Bs[j]
    for r in range(16): v[r] -= mu * bsj[r]
   mv = _mv(v); nv = _dot(v, mv)
   assert nv > 0.0
   Bs.append(v); MBs.append(mv); Bn.append(nv); det *= math.sqrt(nv)
  od, hf = prod_bi / det, b0_n / (det ** (1.0 / 16.0))
  assert abs(od - w["od"]) / max(1.0, od) < 2e-3 and abs(hf - w["hf"]) / max(1.0, hf) < 2e-3
  if "p" in w:
   d1_sides.add(side)
   pr = w["p"]
   qp, sp, tp, pside, ab = int(pr["qp"], 16), int(pr["sp"], 16), int(pr["tp"], 16), pr["sd"], pr["ab"]
   assert _is_prime(qp) and q <= (4 * qp) // 5 < qp and _ev_mod_asc(H39, sp, qp) == 0
   wp = _ev_mod_asc(W1, sp, qp)
   if pside == "f":
    assert (pow(tp, 9, qp) - wp * pow(tp, 6, qp) + wp * pow(tp, 3, qp) - wp) % qp == 0
   else:
    assert (pow(tp, 3, qp) - U_BLS * wp) % qp == 0
   assert (_ev_mod_asc(ab[:8], sp, qp) - tp * _ev_mod_asc(ab[8:], sp, qp)) % qp == 0
   assert (_ev_mod_asc(ab[:8], s, q) - t * _ev_mod_asc(ab[8:], s, q)) % q == 0
   assert _ev_deg72_mod_u(ab, pside, qp) == 0 and _ev_deg72_mod_u(ab, side, q) == 0
 assert d1_sides == {"f", "g"}
 nr, nv = int(d["n_rows"]), int(d["nv"])
 assert nr == 204 and nv == 256
 c0 = blob[off : off + nr]; off += nr
 off += nr  # c1
 c2_lo = blob[off : off + nr]; c2_hi = blob[off + nr : off + 2 * nr]; off += 2 * nr
 c3 = blob[off : off + nr]; off += nr
 off += 2 * nr  # c4, c5
 c6 = blob[off : off + nr]; off += nr
 assert off == len(blob)

 arm_names = ("f_reach", "f_gen", "g_reach", "g_gen", "f_qb96", "g_qb96", "f_qb128", "g_qb128")
 arms_out = {}
 zero_contam = {}
 min_overall = float("inf")
 max_rel_var_x = 0.0
 max_kurt_x = 0.0
 for ac, nm in enumerate(arm_names):
  idxs = [i for i in range(nr) if c0[i] == ac]
  n = len(idxs)
  ma = [(c2_lo[i] | (c2_hi[i] << 8)) / 100.0 for i in idxs]
  se = [c3[i] / 100.0 for i in idxs]
  h10 = [float(c6[i]) for i in idxs]
  mu = sum(ma) / n
  vr = sum((x - mu) ** 2 for x in ma) / (n - 1)
  vmc = sum(s * s for s in se) / n
  cv2_deb = (vr - vmc) / (mu * mu)
  mh = sum(h10) / n
  vh = sum((x - mh) ** 2 for x in h10) / (n - 1)
  hshot = vh / mh + mh / nv
  min_ma = min(ma)
  min_overall = min(min_overall, min_ma)
  assert min_ma > 5.0 * m0_val
  xm = _x_transformed_moments(ma)
  assert xm["rel_var_X"] < (1.0 / 60.0) and xm["kurtosis_X"] < 4.0
  max_rel_var_x = max(max_rel_var_x, xm["rel_var_X"])
  max_kurt_x = max(max_kurt_x, xm["kurtosis_X"])
  if nm in ("f_gen", "g_reach"):
   zero_contam[nm] = _zero_contam_kurt(ma, eps=0.001)
  arms_out[nm] = {
   "n": n, "mean_M_over_Lam_eq": round(mu, 4), "min_M_over_Lam_eq": round(min_ma, 4),
   "cv2_deb_eq": round(cv2_deb, 5), "h_shot_10pct": round(hshot, 4),
   "mean_X_proxy_sq": xm["mean_X_sq"], "rel_var_X_proxy": xm["rel_var_X"], "kurtosis_X_proxy": xm["kurtosis_X"],
  }
 f_rat = arms_out["f_reach"]["mean_M_over_Lam_eq"] / arms_out["f_gen"]["mean_M_over_Lam_eq"]
 g_rat = arms_out["g_reach"]["mean_M_over_Lam_eq"] / arms_out["g_gen"]["mean_M_over_Lam_eq"]
 mean_8_cv2 = sum(v["cv2_deb_eq"] for v in arms_out.values()) / float(len(arms_out))
 assert arms_out["f_reach"]["n"] == arms_out["f_gen"]["n"] == d["sf"]["n"] == 27
 assert arms_out["g_reach"]["n"] == arms_out["g_gen"]["n"] == d["sg"]["n"] == 27
 assert abs(f_rat - d["sf"]["rat"]) < 2e-3 and abs(g_rat - d["sg"]["rat"]) < 2e-3
 assert abs(arms_out["f_reach"]["cv2_deb_eq"] - d["sf"]["cv2r"]) < 2e-3 and abs(arms_out["g_reach"]["cv2_deb_eq"] - d["sg"]["cv2r"]) < 2e-3
 assert abs(arms_out["f_reach"]["h_shot_10pct"] - d["sf"]["hsr"]) < 5e-3 and abs(arms_out["g_reach"]["h_shot_10pct"] - d["sg"]["hsr"]) < 5e-3
 return {
  "ok": True, "u_bls_actual": True, "basis_reduction_mode": "offline_plain_16D_Minkowski_LLL",
  "strictly_separate_fg_never_pooled": True, "n_ideals": nr, "collapsed_below_m0": 0,
  "min_M_over_Lam_eq_all204": round(min_overall, 4),
  "max_rel_var_X_proxy_all8": round(max_rel_var_x, 6),
  "max_kurtosis_X_proxy_all8": round(max_kurt_x, 4),
  "raw_witnesses_381b_verified": 4, "d1_parent_child_sides": sorted(d1_sides), "witness_q_bits": w_bits,
  "f_reach_over_gen_ratio": round(f_rat, 5), "g_reach_over_gen_ratio": round(g_rat, 5),
  "unweighted_8cohort_mean_cv2_deb_eq": round(mean_8_cv2, 5),
  "zero_contam_0p001_diag": zero_contam, "arms": arms_out,
 }
