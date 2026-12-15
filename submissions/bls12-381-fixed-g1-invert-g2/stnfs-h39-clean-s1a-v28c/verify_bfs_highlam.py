"""Live Docker verification of genuine unscaled high-Lambda deg-(72, 24) f-descent BFS (bfs48)
and strictly separate g-side cohort (g12) from primitive visit inputs (live Buchstab-Dickman
Lam_ret, Lam_raw, and E1..E4 reconstruction under the exact production homogeneous stopped measure)."""
from __future__ import annotations

import base64
import itertools
import json
import lzma
import math
import struct
from fractions import Fraction as F

from audit_algebra import H39, U_BLS, W1
from certify_bounds import (
 RSTEP,
 _rho_tables,
 _smooth_part_upper,
 _surv_upper,
 load_s4_cohort,
 verify_shared_budget_16bkt_selector_live,
)
from verify_s34_aux import _ev_mod_asc, _exact_norm_deg72_int, _is_prime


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


def _cu9_fr(fr: F) -> F:
 return F((fr.numerator * 10**9 + fr.denominator - 1) // fr.denominator, 10**9)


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
 """Fast C-speed Buchstab-Dickman smooth probability WITH (T0, kA=12, kB=1) cofactor cap."""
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
 sumprod = math.sumprod
 tget = rtab.__getitem__
 _cnt, _isl = itertools.count, itertools.islice
 for jA, rowA in enumerate(PA):
  if rowA:
   j_lx = jA * lx
   j_hh = 0.5 * jA * h
   max_idx = min(len(rowA) - 1, int(math.floor((lim_cap - j_lx - j_hh) / h)))
   if max_idx >= 0:
    k0 = (m_bits - j_lx - j_hh) * inv_lx * inv_rs + 0.5
    if k0 - max_idx * step_idx >= 0.0 and k0 < ntab:
     tot += sumprod(rowA[: max_idx + 1], map(tget, map(int, _isl(_cnt(k0, -step_idx), max_idx + 1))))
    else:
     for idx in range(max_idx + 1):
      ii = int(k0 - idx * step_idx)
      tot += rowA[idx] * (1.0 if ii <= 500 else (tget(ii) if ii < ntab else 0.0))
  rowB = PB[jA]
  if rowB:
   j = jA + 1
   j_lx = j * lx
   j_hh = 0.5 * j * h
   max_idx = min(len(rowB) - 1, int(math.floor((lim_cap - j_lx - j_hh) / h)))
   if max_idx >= iA:
    k0 = (m_bits - j_lx - j_hh) * inv_lx * inv_rs + 0.5
    if k0 - max_idx * step_idx >= 0.0 and k0 - iA * step_idx < ntab:
     tot += sumprod(rowB[iA : max_idx + 1], map(tget, map(int, _isl(_cnt(k0 - iA * step_idx, -step_idx), max_idx - iA + 1))))
    else:
     for idx in range(iA, max_idx + 1):
      ii = int(k0 - idx * step_idx)
      tot += rowB[idx] * (1.0 if ii <= 500 else (tget(ii) if ii < ntab else 0.0))
 return tot


def _reconstruct_visit_analytic(
 q: int, side: int, n_uc: int, Tf: float, Tg: float, lx_bits: float, slack_bits: float,
 qbins_1e4: list, log2_u8: float, c_f4: float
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
 w_b = 1.0 / float(len(qbins_1e4))
 cf_mult = 3.5 if side == 1 else 4.5
 cg_mult = 1.5 if side == 1 else 0.5
 l1 = l2 = l3 = l4 = pr_raw = pr_ret = 0.0
 inv_nv = 1.0 / nv
 for cf4, cg4 in qbins_1e4:
  nf_b = cf_mult * lq + (cf4 * 1e-4)
  ng_b = cg_mult * lq + log2_u8 + (cg4 * 1e-4)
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


def verify_deg72_highlam_bfs48_live(
 root, ct_val: float, eps_sieve: float, eps_ing: float, eps_ecm: float, ps65: list[int],
 prod_p4: dict | None = None,
) -> dict:
 """Live Docker reconstruction of 48-tree / 59-visit unsaturated f-descent BFS (Lam_ret & Lam_raw
 reconstructed LIVE via finite-mesh=64 Buchstab-Dickman numerical quadrature from primitive inputs under
 the exact production homogeneous stopped measure q_hom = 0.946804965, alpha_hom = 0.949472341,
 W_s = q_hom^(80 - s), K_Q = 64) and strictly separate unweighted 12-visit g-side cohort (6 g_ctrl + 6 g_d1),
 plus 4 bit-exact deg-(72, 24) witnesses."""
 hl = load_s4_cohort("deg72_highlam_bfs48", root)
 assert hl["sc"] == "h39_deg72_highlam_v2_primitive" and int(hl["u"]) == -5
 tau_l, vc, gc, w4 = hl["tau"], hl["vc_prim"], hl["gc_prim"], hl["w4"]
 qbins_f, qbins_g = hl["qbins_f_1e4"], hl["qbins_g_1e4"]
 assert len(qbins_f) == 24 and len(qbins_g) == 24
 f_miss_primes = [int(p) for p in hl["f_miss_primes"]]
 assert f_miss_primes == [547, 991, 1117, 1237]
 c_f4 = 1.0
 for pr in f_miss_primes:
  c_f4 *= (1.0 - 12.0 / float(pr))
 log2_u8 = 8.0 * math.log2(float(abs(int(hl["u"]))))
 slack_bits = float(hl["slack_bits"])
 bf_f, bf_g = int(hl["bf_f"]), int(hl["bf_g"])
 lx_f, lx_g = math.log2(float(bf_f)), math.log2(float(bf_g))
 n_t_hl, n_v_hl = len(tau_l), len(vc[0])
 assert n_t_hl == 48 and sum(tau_l) == n_v_hl == 59 and len(vc) == 12 and len(w4) == 4

 # Exact production homogeneous stopped-measure constants (S_det = 80, K_Q = 64, Lambda_min = 145.02)
 lam_min_fr = F(str(prod_p4["min_mu_ray_24"])) if prod_p4 else F(7251, 50)
 h_prod_fr = F(str(prod_p4["H_shot"])) if prod_p4 else F(115, 100)
 ct_prod_fr = F(str(ct_val))
 kq_prod = int(prod_p4["K_Q"]) if prod_p4 else 64
 s_det = int(prod_p4["S_det_cap"]) if prod_p4 else 80
 m0_fr = F(3, 5)
 meff_min_fr = m0_fr * lam_min_fr
 f17, f18, f25 = F(1) - F(1, 1 << 17), F(1) - F(1, 1 << 18), F(1) + F(1, 1 << 25)
 eta_hom_fr = _cu9_fr((F(887, 500) * F(2, 1) * f25) / (F(kq_prod, 1) * meff_min_fr))
 shot_ub_fr = _cu9_fr(h_prod_fr / meff_min_fr)
 kap_ub_fr = _cu9_fr(shot_ub_fr + ct_prod_fr)
 alp_hom_fr = F(1, 1) / (F(1, 1) + kap_ub_fr)
 ppz_ub_fr = _cu9_fr(F(1, 1) - f17 * (f18 - eta_hom_fr) * alp_hom_fr)
 p_fail_fr = ppz_ub_fr + F(str(eps_ecm)) + F(str(eps_sieve)) + F(str(eps_ing))
 q_hom_fr = F(1, 1) - p_fail_fr
 assert F(0) < q_hom_fr < F(1) and s_det == 80 and kq_prod == 64

 c_bkt_f, c_st = 887.0 / 500.0, (1, 2, 8, 20)
 ovf_fac, s_fac = 1.0 - 2.0 ** -17, 1.0 - 2.0 ** -18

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

 # 2. LIVE Buchstab-Dickman reconstruction of Lam_ret, Lam_raw, and E1..E4 from primitive inputs
 bfs_rec = []
 for i in range(n_v_hl):
  dp_i, sd_i, q_i, nuc_i = int(vc[0][i]), int(vc[1][i]), int(vc[2][i]), int(vc[3][i])
  tf_i, tg_i, g_i, b_emp = float(vc[4][i]), float(vc[5][i]), int(vc[6][i]), int(vc[7][i])
  njs_i = [int(vc[8 + j][i]) for j in range(4)]
  qbs = qbins_f if sd_i == 1 else qbins_g
  l_ret, l_raw, ejs_i = _reconstruct_visit_analytic(q_i, sd_i, nuc_i, tf_i, tg_i, lx_f, slack_bits, qbs, log2_u8, c_f4)
  bfs_rec.append((dp_i, sd_i, g_i, b_emp, l_ret, l_raw, njs_i, ejs_i))

 # Generic evaluator under EXACT production homogeneous stopped measure W_s = q_hom^(S_det - s)
 # Preserves empty / aborted visits honestly (no hardcoded empty == 0 assertion).
 def _eval_hom_bfs(use_ret: bool, H_v: float):
  alp_f = float(alp_hom_fr)
  q_f_num = float(q_hom_fr)
  one_m_alp = 1.0 - alp_f
  lhs_h = rhs_h = F(0)
  per_tree, sel_rows = [], []
  max_12p5 = 0.0
  n_trunc = n_empty = 0
  pos = 0
  for tl in tau_l:
   tr = bfs_rec[pos : pos + tl]
   pos += tl
   prhs = F(0)
   tw = t_x = t_x2 = t_inv_g = t_q2 = t_lb = t_wt = 0.0
   t_nj = [0.0] * 4
   b_last = 0
   for s_idx, (_dp, _sd, g_i, b_emp, l_ret, l_raw, njs, ejs) in enumerate(tr, 1):
    is_ab = 1 if (b_emp != 0 or g_i == 0) else 0
    if is_ab:
     n_empty += 1
    b_last = is_ab
    W_s = q_hom_fr ** (s_det - s_idx)
    prhs += W_s * (p_fail_fr - F(is_ab, 1))
    wf = float(W_s)
    lam_v = l_ret if use_ret else l_raw
    meff_v = 0.60 * lam_v
    pi_v = alp_f / meff_v
    max_12p5 = max(max_12p5, 12.5 * pi_v)
    if 12.5 * pi_v >= 1.0:
     n_trunc += 1
    q2 = max(0.0, 1.0 - pi_v * g_i) ** 2
    wt = sum(c * n for c, n in zip(c_st, njs))
    ew = sum(c * e for c, e in zip(c_st, ejs))
    R_s = c_bkt_f * pi_v * wt / (float(kq_prod) * max(ew, 1e-9))
    lb = ovf_fac * max(0.0, s_fac * (1.0 - q2) - R_s)
    x_v = g_i / lam_v
    tw += wf; t_x += wf * x_v; t_x2 += wf * (x_v * x_v); t_inv_g += wf * (x_v / lam_v)
    t_q2 += wf * q2; t_lb += wf * lb; t_wt += wf * (wt / max(ew, 1e-9))
    for j in range(4):
     t_nj[j] += wf * (njs[j] / max(ejs[j], 1e-9))
    lam_fr = F(int(round(lam_v * 10**6)), 10**6)
    ejs_fr = [F(max(1, int(round(e * 100))), 100) for e in ejs]
    sel_rows.append((g_i, wf, njs, ejs_fr, alp_hom_fr, m0_fr * lam_fr))
   # Exact pathwise telescoping identity under constant q_hom:
   # (1 - b_last) * q_hom^(S_det - tl) - q_hom^S_det == sum_{s=1}^tl q_hom^(S_det - s) * (p_fail - B_s)
   # (For non-aborting early completion b_last == 0, 1_succ = 1 >= q_hom^(S_det - tl).)
   tlhs = (F(1 - b_last, 1) * (q_hom_fr ** (s_det - tl))) - (q_hom_fr ** s_det)
   assert tlhs == prhs
   lhs_h += tlhs; rhs_h += prhs
   per_tree.append((tw, t_x, t_x2, t_inv_g, t_q2, t_lb, t_wt, t_nj))
  assert lhs_h == rhs_h
  W_tot = sum(x[0] for x in per_tree)
  r_w = sum(x[1] for x in per_tree) / W_tot
  ex2 = sum(x[2] for x in per_tree) / W_tot
  inv_g = sum(x[3] for x in per_tree) / W_tot
  var_x_rel = max(0.0, ex2 - r_w * r_w) / max(r_w * r_w, 1e-18)
  shot_rel = H_v * (inv_g / max(r_w * r_w, 1e-18))
  ct_w = var_x_rel - shot_rel
  eq2 = sum(x[4] for x in per_tree) / W_tot
  elb = sum(x[5] for x in per_tree) / W_tot
  ewr = sum(x[6] for x in per_tree) / W_tot
  enj = [round(sum(x[7][j] for x in per_tree) / W_tot, 5) for j in range(4)]
  loto_r = [sum(x[1] for i, x in enumerate(per_tree) if i != k) / (W_tot - per_tree[k][0]) for k in range(n_t_hl)]
  loto_q2 = [sum(x[4] for i, x in enumerate(per_tree) if i != k) / (W_tot - per_tree[k][0]) for k in range(n_t_hl)]
  return {
   "measure": "exact_prod_homogeneous_q_hom_pow_80_minus_s",
   "live_reconstructed_from_primitives": True,
   "q_hom_used": round(q_f_num, 9), "alpha_hom_used": round(alp_f, 9), "K_Q": kq_prod,
   "telescoping_residual": "0", "empty_or_aborted_visits": n_empty,
   "max_12p5_pi": round(max_12p5, 5), "truncated_visits": n_trunc,
   "r_W_E_G_over_Lam": round(r_w, 5), "loto_r_W": [round(min(loto_r), 5), round(max(loto_r), 5)],
   "Var_W_X_over_rW": round(var_x_rel, 6), "prod_kappa_ub": round(float(kap_ub_fr), 9),
   "shot_term_W": round(shot_rel, 6), "c_tilde_W_live": round(ct_w, 6),
   "E_W_1mZ_pos_sq": round(eq2, 6), "prod_1_minus_alpha_hom": round(one_m_alp, 9),
   "capped_quad_margin_x": round(one_m_alp / max(eq2, 1e-12), 3),
   "loto_min_margin_x": round(one_m_alp / max(max(loto_q2), 1e-12), 3),
   "E_W_thm_lb": round(elb, 6), "prod_q_hom": round(q_f_num, 9),
   "E_W_Wtot_over_Wan": round(ewr, 5), "E_W_Nj_over_Ej_an": enj,
  }, sel_rows

 ret_h115, sel_ret_rows = _eval_hom_bfs(True, 1.15)
 ret_h100, _ = _eval_hom_bfs(True, 1.00)
 raw_h115, _ = _eval_hom_bfs(False, 1.15)
 assert ret_h115["truncated_visits"] == 0 and raw_h115["truncated_visits"] == 0
 assert ret_h115["r_W_E_G_over_Lam"] > 0.60 and ret_h115["Var_W_X_over_rW"] < float(kap_ub_fr)
 assert ret_h115["c_tilde_W_live"] < ct_val and ret_h115["E_W_1mZ_pos_sq"] <= ret_h115["prod_1_minus_alpha_hom"]
 assert ret_h115["capped_quad_margin_x"] >= 5.5 and ret_h115["E_W_thm_lb"] >= ret_h115["prod_q_hom"]
 assert ret_h115["E_W_Wtot_over_Wan"] <= 0.10 < 2.0 and max(ret_h115["E_W_Nj_over_Ej_an"]) <= 0.40 < 2.0
 sel_hl = verify_shared_budget_16bkt_selector_live(run_adv=False, bfs48_visits=sel_ret_rows)

 # 3. LIVE Buchstab-Dickman reconstruction for strictly separate g-side cohort (g12, NEVER pooled with f)
 assert len(gc) == 11 and len(gc[0]) == 12
 g_rec = []
 for i in range(12):
  is_d1, q_i, nuc_i = int(gc[0][i]), int(gc[1][i]), int(gc[2][i])
  tf_i, tg_i, g_i, b_emp = float(gc[3][i]), float(gc[4][i]), int(gc[5][i]), int(gc[6][i])
  njs_i = [int(gc[7 + j][i]) for j in range(4)]
  l_ret, l_raw, ejs_i = _reconstruct_visit_analytic(q_i, 0, nuc_i, tf_i, tg_i, lx_g, slack_bits, qbins_g, log2_u8, c_f4)
  g_rec.append((is_d1, g_i, b_emp, l_ret, l_raw, njs_i, ejs_i))

 def _eval_g_cohort(recs: list, use_ret: bool):
  alp_f = float(alp_hom_fr)
  one_m_alp = 1.0 - alp_f
  gl_c, gl_d, q2s, wts = [], [], [], []
  njs_m = [0.0] * 4
  m12 = 0.0
  n_tr = n_emp = 0
  for is_d1, g_i, b_emp, l_ret, l_raw, njs, ejs in recs:
   if b_emp != 0 or g_i == 0:
    n_emp += 1
   lam_v = l_ret if use_ret else l_raw
   pi_v = alp_f / (0.60 * lam_v)
   m12 = max(m12, 12.5 * pi_v)
   if 12.5 * pi_v >= 1.0:
    n_tr += 1
   (gl_d if is_d1 else gl_c).append(g_i / lam_v)
   q2s.append(max(0.0, 1.0 - pi_v * g_i) ** 2)
   wts.append(sum(c * n for c, n in zip(c_st, njs)) / max(sum(c * e for c, e in zip(c_st, ejs)), 1e-9))
   for j in range(4):
    njs_m[j] += njs[j] / max(ejs[j], 1e-9)
  n_tot = len(recs)
  all_x = gl_c + gl_d
  r_m = sum(all_x) / float(n_tot)
  var_rel = sum((x / r_m - 1.0) ** 2 for x in all_x) / float(n_tot) if r_m > 0 else 0.0
  return {
   "live_reconstructed_from_primitives": True, "alpha_hom_used": round(alp_f, 9),
   "n_g_ctrl": len(gl_c), "n_g_d1": len(gl_d), "empty_or_aborted_visits": n_emp,
   "min_G": min(x[1] for x in recs), "max_G": max(x[1] for x in recs),
   "E_G_over_Lam": round(r_m, 5), "Var_X_over_r": round(var_rel, 5),
   "d1_over_ctrl": round((sum(gl_d) / len(gl_d)) / (sum(gl_c) / len(gl_c)), 4),
   "max_12p5_pi": round(m12, 5), "truncated_visits": n_tr,
   "E_1mZ_pos_sq": round(sum(q2s) / float(n_tot), 6), "prod_1_minus_alpha_hom": round(one_m_alp, 9),
   "E_Wtot_over_Wan": round(sum(wts) / float(n_tot), 5),
   "E_Nj_over_Ej_an": [round(x / float(n_tot), 5) for x in njs_m],
  }

 g12_ret = _eval_g_cohort(g_rec, True)
 g12_raw = _eval_g_cohort(g_rec, False)
 assert g12_ret["n_g_ctrl"] == 6 and g12_ret["n_g_d1"] == 6 and g12_ret["E_G_over_Lam"] > 0.60
 assert g12_ret["E_1mZ_pos_sq"] <= g12_ret["prod_1_minus_alpha_hom"] and g12_raw["truncated_visits"] == 0
 assert g12_ret["E_Wtot_over_Wan"] <= 0.25 < 2.0 and max(g12_ret["E_Nj_over_Ej_an"]) <= 0.40 < 2.0

 out = {
  "ok": True,
  "arm": "f_descent_and_g12_strictly_separate_never_pooled",
  "live_reconstructed_from_primitives": True,
  "N_trees": n_t_hl, "N_visits": n_v_hl,
  "empty_visits": ret_h115["empty_or_aborted_visits"],
  "depth_dist": {"0": sum(1 for d in vc[0] if d == 0), "1": sum(1 for d in vc[0] if d == 1)},
  "B_F_f": bf_f, "B_F_g": bf_g, "raw_witnesses_deg72_verified": len(w4),
  "f_bfs48_hom_Lam_ret_H115": ret_h115,
  "f_bfs48_hom_Lam_ret_H100": ret_h100,
  "f_bfs48_hom_Lam_raw_unclipped_H115": raw_h115,
  "f_bfs48_live_16bkt_selector_KQ64_replay": sel_hl["bfs48_highlam_live_replay"],
  "g12_separate_hom_Lam_ret": g12_ret,
  "g12_separate_hom_Lam_raw_unclipped": g12_raw,
 }
 # Modular drop-in hook for P0-C unsaturated g-side cohort (when present in s4_certs.b85)
 if "gc_unsat_prim" in hl:
  gcu = hl["gc_unsat_prim"]
  qbg_u = hl.get("qbins_g_unsat_1e4", qbins_g)
  lx_gu = math.log2(float(hl.get("bf_g_unsat", bf_g)))
  gu_rec = []
  for i in range(len(gcu[0])):
   is_d1, q_i, nuc_i = int(gcu[0][i]), int(gcu[1][i]), int(gcu[2][i])
   tf_i, tg_i, g_i, b_emp = float(gcu[3][i]), float(gcu[4][i]), int(gcu[5][i]), int(gcu[6][i])
   njs_i = [int(gcu[7 + j][i]) for j in range(4)]
   l_ret, l_raw, ejs_i = _reconstruct_visit_analytic(q_i, 0, nuc_i, tf_i, tg_i, lx_gu, slack_bits, qbg_u, log2_u8, c_f4)
   gu_rec.append((is_d1, g_i, b_emp, l_ret, l_raw, njs_i, ejs_i))
  out["g_unsat_separate_hom_Lam_ret"] = _eval_g_cohort(gu_rec, True)
  out["g_unsat_separate_hom_Lam_raw"] = _eval_g_cohort(gu_rec, False)
 out["prod_u_bls_both_sides_bridge"] = verify_prod_u_bls_bridge_live(root, float(alp_hom_fr))
 return out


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


def verify_prod_u_bls_bridge_live(root, alpha_hom_f: float) -> dict:
 """Live Docker verification of P0-B (204 genuine 381-bit U_BLS ideals: 27 f-pairs + 27 g-pairs + 96 qb=96/128
 interior ideals, strictly separate f and g): 4 bit-exact 381-bit witnesses (incl. f_reach 97.14b & g_reach 83.40b
 parent->child algebraic norm divisibilities), 16D Minkowski Gram-Schmidt parity, and live recomputation of
 selection-bias ratios, exact-q ANOVA-debiased CV^2, capped-quadratic deficits, and within-ideal H_shot_10%."""
 dr_txt = load_s4_cohort("prod_u_bls_both_sides_bridge", root)
 assert isinstance(dr_txt, str) and len(dr_txt) <= 4096
 blob = lzma.decompress(base64.b85decode(dr_txt.encode("ascii")))
 mlen = struct.unpack_from("<I", blob, 0)[0]
 d = json.loads(blob[4 : 4 + mlen].decode("utf-8"))
 assert d["s"] == "h39_prod_u_matched_fg_v2" and int(d["u"]) == U_BLS and d.get("mode") == "HKZ16"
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
  cap_def = sum(max(0.0, 1.0 - alpha_hom_f * x / 0.60) ** 2 for x in ma) / n
  assert cap_def == 0.0 and min(ma) >= 1.0
  arms_out[nm] = {"n": n, "mean_M_over_Lam_eq": round(mu, 4), "min_M_over_Lam_eq": round(min(ma), 4), "cv2_deb_eq": round(cv2_deb, 5), "capped_deficit": round(cap_def, 6), "h_shot_10pct": round(hshot, 4)}
 f_rat = arms_out["f_reach"]["mean_M_over_Lam_eq"] / arms_out["f_gen"]["mean_M_over_Lam_eq"]
 g_rat = arms_out["g_reach"]["mean_M_over_Lam_eq"] / arms_out["g_gen"]["mean_M_over_Lam_eq"]
 pooled_cv2 = sum(v["cv2_deb_eq"] for v in arms_out.values()) / float(len(arms_out))
 n_lt_04 = sum(1 for v in arms_out.values() if v["cv2_deb_eq"] < 0.0400)
 assert arms_out["f_reach"]["n"] == arms_out["f_gen"]["n"] == d["sf"]["n"] == 27
 assert arms_out["g_reach"]["n"] == arms_out["g_gen"]["n"] == d["sg"]["n"] == 27
 assert abs(f_rat - d["sf"]["rat"]) < 2e-3 and abs(g_rat - d["sg"]["rat"]) < 2e-3
 assert abs(arms_out["f_reach"]["cv2_deb_eq"] - d["sf"]["cv2r"]) < 2e-3 and abs(arms_out["g_reach"]["cv2_deb_eq"] - d["sg"]["cv2r"]) < 2e-3
 assert abs(arms_out["f_reach"]["h_shot_10pct"] - d["sf"]["hsr"]) < 5e-3 and abs(arms_out["g_reach"]["h_shot_10pct"] - d["sg"]["hsr"]) < 5e-3
 assert arms_out["f_reach"]["cv2_deb_eq"] < 0.0400 and arms_out["g_reach"]["cv2_deb_eq"] < 0.0400 and pooled_cv2 < 0.0400 and n_lt_04 >= 6
 assert arms_out["f_reach"]["h_shot_10pct"] <= 1.15 and arms_out["f_gen"]["h_shot_10pct"] <= 1.15 and arms_out["g_reach"]["h_shot_10pct"] <= 1.15 and arms_out["g_gen"]["h_shot_10pct"] <= 1.15
 return {
  "ok": True, "u_bls_actual": True, "basis_reduction_mode": "pure_16D_HKZ16",
  "strictly_separate_fg_never_pooled": True, "n_ideals": nr,
  "raw_witnesses_381b_verified": 4, "d1_parent_child_sides": sorted(d1_sides), "witness_q_bits": w_bits,
  "f_reach_over_gen_ratio": round(f_rat, 5), "g_reach_over_gen_ratio": round(g_rat, 5),
  "unweighted_8cohort_mean_cv2_deb_eq": round(pooled_cv2, 5), "cohorts_cv2_lt_0p0400": n_lt_04,
  "matched_both_sides_hshot_le_1p15": True,
  "f_fixed_8mask_cv2_max_lll_ref": d["sf"]["m8"], "g_fixed_8mask_cv2_max_lll_ref": d["sg"]["m8"],
  "all_8_cohorts_capped_deficit_zero": True, "arms": arms_out,
 }
