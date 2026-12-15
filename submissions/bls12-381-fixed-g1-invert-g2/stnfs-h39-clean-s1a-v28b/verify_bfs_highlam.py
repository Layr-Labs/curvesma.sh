"""Live Docker verification of genuine unscaled high-Lambda deg-(72, 24) f-descent BFS (bfs48)
and strictly separate g-side cohort (g12), with 4 bit-exact witnesses (f d=0, f d=1, g_ctrl, g_d1)."""
from __future__ import annotations

import functools
import math
from fractions import Fraction as F

from audit_algebra import H39, W1
from certify_bounds import load_s4_cohort, verify_shared_budget_16bkt_selector_live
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


def verify_deg72_highlam_bfs48_live(
 root, ct_val: float, eps_sieve: float, eps_ing: float, eps_ecm: float, ps65: list[int]
) -> dict:
 """Live Docker reconstruction of 48-tree / 59-visit unsaturated f-descent BFS (Lam_ret & Lam_raw side-by-side)
 and strictly separate 12-visit g-side cohort (6 g_ctrl + 6 g_d1), plus 4 bit-exact deg-(72, 24) witnesses."""
 hl = load_s4_cohort("deg72_highlam_bfs48", root)
 assert hl["sc"] == "h39_deg72_highlam_v1" and int(hl["u"]) == -5
 tau_l, vc, w4 = hl["tau"], hl["vc"], hl["w4"]
 n_t_hl, n_v_hl = len(tau_l), len(vc[0])
 assert n_t_hl == 48 and sum(tau_l) == n_v_hl == 59 and len(w4) == 4
 bf_f = int(hl["bf_f"])
 c_bkt_f, c_st = 887.0 / 500.0, (1, 2, 8, 20)
 ovf_fac, s_fac = 1.0 - 2.0 ** -17, 1.0 - 2.0 ** -18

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

 def _eval_hl(lam_col: int, H_v: float, kq_v: int = 64):
  h_fr, ct_fr = F(str(H_v)), F(str(ct_val))
  c_bkt_fr, c_sel_fr = F(887, 500), F(2, 1)
  eps_s_fr, eps_i_fr, eps_e_fr = F(str(eps_sieve)), F(str(eps_ing)), F(str(eps_ecm))
  f17, f18, f25 = F(1) - F(1, 1 << 17), F(1) - F(1, 1 << 18), F(1) + F(1, 1 << 25)
  trees_hl, pos = [], 0
  for tl in tau_l:
   lst = []
   for _ in range(tl):
    g_i = int(vc[2][pos]); b_emp = int(vc[5][pos])
    lam_fr = F(int(vc[lam_col][pos]), 100)
    meff_fr = F(3, 5) * lam_fr
    eta_fr = (c_bkt_fr * c_sel_fr * f25) / (F(kq_v, 1) * meff_fr)
    shot_fr = _cu9_fr(h_fr / meff_fr)
    kap_fr = _cu9_fr(shot_fr + ct_fr)
    alp_fr = F(1) / (F(1) + kap_fr)
    ppz_fr = _cu9_fr(F(1) - f17 * (f18 - eta_fr) * alp_fr)
    q_fr = F(1) - (ppz_fr + eps_s_fr + eps_i_fr + eps_e_fr)
    assert q_fr > 0 and b_emp == 0 and g_i >= 1
    njs = [int(vc[6 + j][pos]) for j in range(4)]
    ejs = [F(int(vc[10 + j][pos]), 1) for j in range(4)]
    lst.append((int(vc[0][pos]), g_i, lam_fr, meff_fr, alp_fr, q_fr, njs, ejs))
    pos += 1
   trees_hl.append(lst)
  A_m = min(functools.reduce(lambda a, b: a * b, (x[5] for x in tr), F(1)) for tr in trees_hl)
  lhs_h = rhs_h = F(0)
  per_tree, sel_rows, max_12p5 = [], [], 0.0
  for tr in trees_hl:
   P_c, prhs = F(1), F(0)
   tw = t_g_lam = t_g_lam2 = t_inv_g = t_q2 = t_1ma = t_lb = t_q = t_wt = 0.0
   t_nj = [0.0] * 4
   for _dp, g_i, lam_fr, meff_fr, alp_fr, q_fr, njs, ejs in tr:
    P_c *= q_fr; W_s = A_m / P_c
    prhs += W_s * (F(1) - q_fr)
    wf = float(W_s); alp = float(alp_fr); pi_v = float(alp_fr / meff_fr)
    max_12p5 = max(max_12p5, 12.5 * pi_v)
    q2 = max(0.0, 1.0 - pi_v * g_i) ** 2
    wt = sum(c * n for c, n in zip(c_st, njs))
    ew = sum(c * float(e) for c, e in zip(c_st, ejs))
    R_s = c_bkt_f * pi_v * wt / (float(kq_v) * max(ew, 1e-9))
    lb = ovf_fac * max(0.0, s_fac * (1.0 - q2) - R_s)
    r_gl = g_i / float(lam_fr)
    tw += wf; t_g_lam += wf * r_gl; t_g_lam2 += wf * (r_gl * r_gl); t_inv_g += wf * (r_gl / float(lam_fr))
    t_q2 += wf * q2; t_1ma += wf * (1.0 - alp)
    t_lb += wf * lb; t_q += wf * float(q_fr); t_wt += wf * (wt / max(ew, 1e-9))
    for j in range(4):
     t_nj[j] += wf * (njs[j] / max(float(ejs[j]), 1e-9))
    sel_rows.append((g_i, wf, njs, ejs, alp_fr, meff_fr))
   assert P_c >= A_m and (A_m / P_c) - A_m == prhs
   lhs_h += (A_m / P_c) - A_m; rhs_h += prhs
   per_tree.append((tw, t_g_lam, t_q2, t_1ma, t_lb, t_q, t_wt, t_nj, t_g_lam2, t_inv_g))
  assert lhs_h == rhs_h
  W_s_tot = sum(x[0] for x in per_tree)
  gl = sum(x[1] for x in per_tree) / W_s_tot
  gl2 = sum(x[8] for x in per_tree) / W_s_tot
  shot_w = sum(x[9] for x in per_tree) / W_s_tot
  cv2_raw = max(0.0, gl2 - gl * gl) / (gl * gl)
  ct_w = cv2_raw - H_v * (shot_w / (gl * gl))
  eq2 = sum(x[2] for x in per_tree) / W_s_tot
  e1ma = sum(x[3] for x in per_tree) / W_s_tot
  elb = sum(x[4] for x in per_tree) / W_s_tot
  eqv = sum(x[5] for x in per_tree) / W_s_tot
  ewr = sum(x[6] for x in per_tree) / W_s_tot
  enj = [round(sum(x[7][j] for x in per_tree) / W_s_tot, 5) for j in range(4)]
  loto_gl = [(sum(x[1] for i, x in enumerate(per_tree) if i != k) / (W_s_tot - per_tree[k][0])) for k in range(n_t_hl)]
  loto_m = [(sum(x[3] for i, x in enumerate(per_tree) if i != k) / max(sum(x[2] for i, x in enumerate(per_tree) if i != k), 1e-12)) for k in range(n_t_hl)]
  return {
   "telescoping_residual": "0", "K_Q": kq_v, "max_12p5_pi": round(max_12p5, 5), "truncated_visits": 0 if max_12p5 < 1.0 else -1,
   "E_W_G_over_Lam": round(gl, 5), "loto_E_W_G_over_Lam": [round(min(loto_gl), 5), round(max(loto_gl), 5)],
   "c_tilde_W_live": round(ct_w, 5),
   "E_W_1mZ_pos_sq": round(eq2, 6), "E_W_1_minus_alpha": round(e1ma, 6),
   "capped_quad_margin_x": round(e1ma / max(eq2, 1e-12), 3), "loto_min_margin_x": round(min(loto_m), 3),
   "E_W_thm_lb": round(elb, 6), "E_W_q": round(eqv, 6),
   "E_W_Wtot_over_Wan": round(ewr, 5), "E_W_Nj_over_Ej_an": enj,
  }, sel_rows

 ret_h115, sel_ret_rows = _eval_hl(3, 1.15, 64)
 ret_h100, _ = _eval_hl(3, 1.00, 64)
 raw_h115, _ = _eval_hl(4, 1.15, 64)
 assert ret_h115["truncated_visits"] == 0 and raw_h115["truncated_visits"] == 0
 assert ret_h115["E_W_G_over_Lam"] > 0.60 and ret_h115["E_W_1mZ_pos_sq"] <= ret_h115["E_W_1_minus_alpha"]
 assert ret_h115["capped_quad_margin_x"] >= 6.5 and ret_h115["E_W_thm_lb"] >= ret_h115["E_W_q"]
 assert ret_h115["E_W_Wtot_over_Wan"] <= 0.10 < 2.0 and max(ret_h115["E_W_Nj_over_Ej_an"]) <= 0.40 < 2.0
 sel_hl = verify_shared_budget_16bkt_selector_live(run_adv=False, bfs48_visits=sel_ret_rows)

 gc = hl["gc"]
 assert len(gc) == 12 and len(gc[0]) == 12

 def _eval_g12(lcol: int, H_v: float):
  h_fr, ct_fr = F(str(H_v)), F(str(ct_val))
  gl_c, gl_d, q2s, a1s, wts, m12, n_tr = [], [], [], [], [], 0.0, 0
  njs_m = [0.0] * 4
  for i in range(12):
   is_d1, g_i = int(gc[0][i]), int(gc[1][i])
   lam_fr = F(int(gc[lcol][i]), 100); meff_fr = F(3, 5) * lam_fr
   kap_fr = _cu9_fr(_cu9_fr(h_fr / meff_fr) + ct_fr)
   alp_fr = F(1) / (F(1) + kap_fr)
   pi_v = float(alp_fr / meff_fr)
   m12 = max(m12, 12.5 * pi_v)
   if 12.5 * pi_v >= 1.0:
    n_tr += 1
   gl_v = g_i / float(lam_fr)
   (gl_d if is_d1 else gl_c).append(gl_v)
   q2s.append(max(0.0, 1.0 - pi_v * g_i) ** 2)
   a1s.append(1.0 - float(alp_fr))
   njs = [int(gc[4 + j][i]) for j in range(4)]
   ejs = [float(gc[8 + j][i]) for j in range(4)]
   wts.append(sum(c * n for c, n in zip(c_st, njs)) / max(sum(c * e for c, e in zip(c_st, ejs)), 1e-9))
   for j in range(4):
    njs_m[j] += njs[j] / max(ejs[j], 1e-9)
  return {
   "n_g_ctrl": len(gl_c), "n_g_d1": len(gl_d), "min_G": min(gc[1]), "max_G": max(gc[1]),
   "E_G_over_Lam": round((sum(gl_c) + sum(gl_d)) / 12.0, 5),
   "d1_over_ctrl": round((sum(gl_d) / len(gl_d)) / (sum(gl_c) / len(gl_c)), 4),
   "max_12p5_pi": round(m12, 5), "truncated_visits": n_tr,
   "E_1mZ_pos_sq": round(sum(q2s) / 12.0, 6), "E_1_minus_alpha": round(sum(a1s) / 12.0, 6),
   "E_Wtot_over_Wan": round(sum(wts) / 12.0, 5), "E_Nj_over_Ej_an": [round(x / 12.0, 5) for x in njs_m],
  }

 g12_ret = _eval_g12(2, 1.15)
 g12_raw = _eval_g12(3, 1.15)
 assert g12_ret["n_g_ctrl"] == 6 and g12_ret["n_g_d1"] == 6 and g12_ret["E_G_over_Lam"] > 0.60
 assert g12_ret["E_1mZ_pos_sq"] <= g12_ret["E_1_minus_alpha"] and g12_raw["truncated_visits"] == 0
 assert g12_ret["E_Wtot_over_Wan"] <= 0.25 < 2.0 and max(g12_ret["E_Nj_over_Ej_an"]) <= 0.40 < 2.0
 return {
  "ok": True, "arm": "f_descent_and_g12_strictly_separate_never_pooled", "N_trees": n_t_hl, "N_visits": n_v_hl,
  "empty_visits": 0, "depth_dist": {"0": sum(1 for d in vc[0] if d == 0), "1": sum(1 for d in vc[0] if d == 1)},
  "B_F_f": bf_f, "B_F_g": int(hl["bf_g"]), "raw_witnesses_deg72_verified": len(w4),
  "f_bfs48_Lam_ret_H115": ret_h115, "f_bfs48_Lam_ret_H100": ret_h100, "f_bfs48_Lam_raw_unclipped_H115": raw_h115,
  "f_bfs48_live_16bkt_selector_KQ64_replay": sel_hl["bfs48_highlam_live_replay"],
  "g12_separate_Lam_ret_H115": g12_ret, "g12_separate_Lam_raw_unclipped_H115": g12_raw,
 }
