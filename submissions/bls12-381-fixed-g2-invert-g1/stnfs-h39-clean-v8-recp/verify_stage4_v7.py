"""verify_stage4_v7.py — 48D L_24 norm helper and v7 Mode-A H5-PZ quantitative transfer exhibits."""
from __future__ import annotations

import math
from math import log2
import random

from verify_algebra_and_kernels import H39, U_BLS, W1, bareiss_det, mul_h39_z, norm_h39_z
from verify_global_sm import (
  _buchstab_terms_cached, _ev_mod, _eval_buchstab_terms, _exact_norm_deg72_pair,
  _is_prime, _p65536_prod, _primes_65536,
)


def _mul_l24_h39(A: list[list[int]], B: list[list[int]]) -> list[list[int]]:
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


def _exact_norm_l24_48d(Npow: list[int], Dpow: list[int]) -> int:
  N = [Npow[8 * k : 8 * (k + 1)] for k in range(3)]
  D = [Dpow[8 * k : 8 * (k + 1)] for k in range(3)]
  N3 = _mul_l24_h39(_mul_l24_h39(N, N), N); D3 = _mul_l24_h39(_mul_l24_h39(D, D), D)
  wZD3 = _mul_l24_h39([[0] * 8, list(W1), [0] * 8], D3)
  c0 = [[N3[k][j] + wZD3[k][j] for j in range(8)] for k in range(3)]
  Z_el = [[0] * 8, [1] + [0] * 7, [0] * 8]
  c1 = _mul_l24_h39(Z_el, c0); c2 = _mul_l24_h39(Z_el, c1)
  sub = lambda a, b: [a[i] - b[i] for i in range(8)]
  m0 = mul_h39_z(c0[0], sub(mul_h39_z(c1[1], c2[2]), mul_h39_z(c1[2], c2[1])))
  m1 = mul_h39_z(c1[0], sub(mul_h39_z(c0[1], c2[2]), mul_h39_z(c0[2], c2[1])))
  m2 = mul_h39_z(c2[0], sub(mul_h39_z(c0[1], c1[2]), mul_h39_z(c0[2], c1[1])))
  return abs(norm_h39_z([m0[i] - m1[i] + m2[i] for i in range(8)]))


def verify_h5_v7_exhibits_live(
  tbl: dict, q_lb: float, m0_billed: float, c_tilde_billed: float,
  boot_reps: int, seed: int, hi_idx: int,
  c_fstar: float, qbins_r1: tuple, Np: list[int], Dp: list[int], qn: int, qd: int,
  miss_120: list, bases_381b: list, rth_tables: tuple | None,
  taus_a: list[int], l_taus: list[int], c_g: list[int],
  lg_p: tuple, lg_r1: tuple, lg_r2: tuple, lg_d1t: tuple, g24_pts: dict,
  _is_ok0_primitive, _verify_deg72_wit, _boot_trees, _rd, U_L_T2,
) -> dict:
  """Verify v7 Exhibits 1-4: Boot48 selection transfer, smoothness-weighted C_large, stratum budget, P_fail_stop."""
  s_cap_l = 12
  log2_u8 = 8.0 * log2(5.0)

  # Exhibit 1: Boot80 -> K=1 real-2-core selection transfer (qual_80 vs ext_48 + 381b extracted witness)
  b48 = tbl["boot48_k1_2core_trees"]
  n_bq, n_be = int(b48["n_trees"]), int(b48["n_ext_trees"])
  assert int(b48["P_b"]) == 524413 and n_bq == 80 and n_be == 48 and int(b48["n_multiroot"]) >= 75
  assert int(b48["bf"]) == 2097152 and int(b48["S_cap"]) == s_cap_l
  lx_b48, (qbf_b48, qbg_b48) = log2(float(b48["bf"])), qbins_r1

  def _eval_b48(ts_in, vc_in):
    _, sd_c, q_c, nuc_c, tf_c, tg_c, g_c = vc_in
    out_t, ab_pairs, off_b, emp_b = [], [], 0, 0
    for tau in ts_in:
      gt, lt, seen_q = [], [], set()
      for k in range(tau):
        i = off_b + k
        sd_i, q_i, nuc_i, tf_i, tg_i = int(sd_c[i]), int(q_c[i]), float(nuc_c[i]), float(tf_c[i]), float(tg_c[i])
        assert q_i not in seen_q and int(g_c[i]) >= 0
        seen_q.add(q_i)
        nv_r, lq_i = round(log2(float((80 * q_i) // 100)), 2), log2(float(q_i))
        tf_t, tg_t = _buchstab_terms_cached(lx_b48, nv_r, tf_i - 3.0), _buchstab_terms_cached(lx_b48, nv_r, tg_i - 3.0)
        mf_c, mg_c, bins = (3.5, 1.5, qbf_b48) if sd_i == 1 else (4.5, 0.5, qbg_b48)
        gt.append(int(g_c[i]))
        lt.append(nuc_i * c_fstar * sum(
          _eval_buchstab_terms(mf_c * lq_i + cfb / 100.0, lx_b48, tf_t)
          * _eval_buchstab_terms(mg_c * lq_i + log2_u8 + cgb / 100.0, lx_b48, tg_t)
          for cfb, cgb in bins
        ) / 24.0)
      emp_b += sum(1 for gv in gt if gv == 0)
      T_st = next((idx + 1 for idx, gv in enumerate(gt) if gv == 0), tau)
      tok = all(gv > 0 for gv in gt)
      assert T_st == tau and Np[s_cap_l] + sum(
        Np[s_cap_l - s_i] * Dp[s_i - 1] * ((qd - qn) - qd * (1 if gt[s_i - 1] == 0 else 0))
        for s_i in range(1, T_st + 1)
      ) == ((Np[s_cap_l - T_st] * Dp[T_st]) if tok else 0)
      tr_b = [0.0] * 5
      for s_i, (gv, lv) in enumerate(zip(gt, lt), 1):
        w = q_lb ** (s_cap_l - s_i); z = gv / lv
        v5 = (w, w * w, w * z, w * z * z, w * (gv / (lv * lv)))
        for j in range(5): tr_b[j] += v5[j]
      out_t.append(tuple(tr_b)); ab_pairs.append((0 if tok else 1, tau)); off_b += tau
    return out_t, ab_pairs, emp_b

  b48_q_ts, b48_q_ab, b48_q_emp = _eval_b48([int(x) for x in b48["taus"]], b48["vc"])
  b48_e_ts, _, b48_e_emp = _eval_b48([int(x) for x in b48["ext_taus"]], b48["ext_vc"])
  assert b48_q_emp == 0 and b48_e_emp == 0 and len(b48_q_ts) == n_bq and len(b48_e_ts) == n_be
  b48_q_bt, b48_e_bt = _boot_trees(b48_q_ts), _boot_trees(b48_e_ts)
  qual_over_ext = b48_q_bt[0][0] / b48_e_bt[0][0]
  assert 0.90 <= qual_over_ext <= 1.15 and b48_q_bt[1][0] > m0_billed and b48_q_bt[2][1] < c_tilde_billed

  we2e = b48["wit_e2e"]
  for rq, rs, rt in we2e["roots_qst"]:
    rq, rs, rt = int(rq), int(rs), int(rt)
    assert _is_prime(rq) and _ev_mod(H39, rs, rq) == 0
    wv = _ev_mod(W1, rs, rq)
    assert (pow(rt, 9, rq) - wv * (pow(rt, 6, rq) - pow(rt, 3, rq) + 1)) % rq == 0
  rr_sd, rr_q, rr_s, rr_t, rr_v, rr_lpf, rr_lpg = we2e["root_rel"]
  cr_dp, cr_sd, cr_q, cr_s, cr_t, cr_v, cr_lpf, cr_lpg = we2e["child_rel"]
  assert int(cr_dp) == 1 and int(cr_q) in [int(x) for x in rr_lpf] and int(cr_q) <= (80 * int(rr_q)) // 100
  for sd_w, q_w, s_w, t_w, v_w, lpf_w, lpg_w in (
    (rr_sd, rr_q, rr_s, rr_t, rr_v, rr_lpf, rr_lpg),
    (cr_sd, cr_q, cr_s, cr_t, cr_v, cr_lpf, cr_lpg),
  ):
    v_wi = [int(x) for x in v_w]
    _verify_deg72_wit(-5, int(sd_w), int(q_w), v_wi, lpf_w, lpg_w, 2097152, 2097152, int(s_w), int(t_w))
    assert all((_ev_mod(v_wi[:8], sm, pm) - tm * _ev_mod(v_wi[8:], sm, pm)) % pm != 0 for pm, sm, tm in miss_120)

  p3b = tbl["prod381_boot48_roots"]
  assert int(p3b["n_roots"]) == 12 and all(70 <= int(b) <= 90 for b in p3b["q_bits"])
  w3b = p3b["wit1"]
  q3b, s3b, t3b, Bu3b = int(w3b["q"], 16), int(w3b["s"], 16), int(w3b["t"], 16), w3b["Bu"]
  assert _is_prime(q3b) and 70 <= q3b.bit_length() <= 90 and _ev_mod(H39, s3b, q3b) == 0 and abs(bareiss_det(Bu3b)) == q3b
  B3b_o = []
  for row in Bu3b:
    ap = [sum(int(row[k]) * U_L_T2[k][j] for k in range(8)) for j in range(8)]
    bp = [sum(int(row[8 + k]) * U_L_T2[k][j] for k in range(8)) for j in range(8)]
    assert (_ev_mod(ap, s3b, q3b) - t3b * _ev_mod(bp, s3b, q3b)) % q3b == 0
    B3b_o.append(ap + bp)
  p16k = math.prod(p for p in _primes_65536() if p <= 16384)
  rng_3b, s3b_cnt, v3b_cnt, used_3b = random.Random(seed ^ 0x381B48), 0, 0, set()
  while v3b_cnt < 12:
    c = [0] * 16
    for idx in rng_3b.sample(range(16), 3): c[idx] = rng_3b.choice((-1, 1))
    tk = tuple(c)
    if tk in used_3b or tuple(-x for x in c) in used_3b: continue
    used_3b.add(tk); v = [sum(c[k] * B3b_o[k][j] for k in range(16)) for j in range(16)]
    if not _is_ok0_primitive(v): continue
    nf_3, ng_3 = _exact_norm_deg72_pair(v, U_BLS); assert nf_3 % q3b == 0
    rf_3, rg_3 = nf_3 // q3b, ng_3
    while (g := math.gcd(rf_3, p16k)) > 1: rf_3 //= g
    while (g := math.gcd(rg_3, p16k)) > 1: rg_3 //= g
    if ((nf_3 // q3b).bit_length() - rf_3.bit_length() >= 15) and (ng_3.bit_length() - rg_3.bit_length() >= 15):
      s3b_cnt += 1
    v3b_cnt += 1
  assert s3b_cnt >= 2

  # Exhibit 2: Production 381b smoothness-weighted C_large & F_unresolved diagnostic (56 distinct rays)
  rng_p = random.Random(seed ^ 0x5A17D39)
  p4093 = math.prod(p for p in _primes_65536() if p <= 4093)
  ps_gt4093 = [p for p in _primes_65536() if 4093 < p <= 16384]

  def _rlo_tab(tab, m_bits):
    idx = min(len(tab) - 1, max(0, int(round(m_bits / rth_tables[2]))))
    return max(1e-300, float(tab[idx]))

  live_distinct_pairs = live_shared_gt4093 = max_proj_det_qbits = zero_det_pairs = 0
  sum_W = sum_W_gt4093 = sum_W_unres = sum_W_clarge = 0.0
  for q_b, sd_b, B_o in bases_381b[:2]:
    vecs, used = [], set()
    while len(vecs) < 8:
      c = [0] * 16
      for idx in rng_p.sample(range(16), 3): c[idx] = rng_p.choice((-1, 1))
      tk = tuple(c)
      if tk in used or tuple(-x for x in c) in used: continue
      used.add(tk)
      v = [sum(c[k] * B_o[k][j] for k in range(16)) for j in range(16)]
      if not _is_ok0_primitive(v): continue
      if any(mul_h39_z(v[:8], w[8:]) == mul_h39_z(w[:8], v[8:]) for w, _, _, _ in vecs): continue
      nf_v, ng_v = _exact_norm_deg72_pair(v, U_BLS)
      assert (nf_v % q_b == 0) if sd_b == "f" else (ng_v % q_b == 0)
      rf_raw = nf_v // q_b if sd_b == "f" else nf_v
      rg_raw = ng_v // q_b if sd_b == "g" else ng_v
      rf_v = rf_raw
      while (g := math.gcd(rf_v, p4093)) > 1: rf_v //= g
      vecs.append((v, rf_v, log2(float(rf_raw)), log2(float(rg_raw))))
    for i in range(8):
      for j in range(i + 1, 8):
        ab_ij, ab_ji = mul_h39_z(vecs[i][0][:8], vecs[j][0][8:]), mul_h39_z(vecs[j][0][:8], vecs[i][0][8:])
        nm_d = abs(norm_h39_z([ab_ij[k] - ab_ji[k] for k in range(8)]))
        if nm_d == 0: zero_det_pairs += 1; continue
        assert nm_d % q_b == 0
        d_vw = nm_d // q_b
        max_proj_det_qbits = max(max_proj_det_qbits, d_vw.bit_length())
        live_distinct_pairs += 1
        if math.gcd(vecs[i][1], vecs[j][1]) > 1: live_shared_gt4093 += 1
        if rth_tables is not None:
          r_f, r_g = rth_tables[0], rth_tables[1]
          mf_i, mg_i, mf_j, mg_j = vecs[i][2], vecs[i][3], vecs[j][2], vecs[j][3]
          ri_f, ri_g, rj_f, rj_g = _rlo_tab(r_f, mf_i), _rlo_tab(r_g, mg_i), _rlo_tab(r_f, mf_j), _rlo_tab(r_g, mg_j)
          w_vw = ri_f * ri_g * rj_f * rj_g; sum_W += w_vw
          rem_d = d_vw
          while (g := math.gcd(rem_d, p4093)) > 1: rem_d //= g
          if rem_d > 1:
            sum_W_gt4093 += w_vw
            ps_d = []
            if (g65 := math.gcd(rem_d, p16k)) > 1:
              for p_s in ps_gt4093:
                if g65 % p_s == 0:
                  ps_d.append(p_s)
                  while rem_d % p_s == 0: rem_d //= p_s
                  while g65 % p_s == 0: g65 //= p_s
                  if g65 == 1: break
            if rem_d > 1:
              if _is_prime(rem_d): ps_d.append(rem_d); rem_d = 1
              else: sum_W_unres += w_vw
            jm1 = 0.0
            for p_d in ps_d:
              lp_d = log2(float(p_d))
              kfi, kfj = _rlo_tab(r_f, mf_i - lp_d) / ri_f, _rlo_tab(r_f, mf_j - lp_d) / rj_f
              kgi, kgj = _rlo_tab(r_g, mg_i - lp_d) / ri_g, _rlo_tab(r_g, mg_j - lp_d) / rj_g
              jm1 += (1.0 / float(p_d)) * ((kfi - 1.0) * (kfj - 1.0) + (kgi - 1.0) * (kgj - 1.0))
            sum_W_clarge += w_vw * jm1
  assert zero_det_pairs == 0 and live_distinct_pairs == 56 and live_shared_gt4093 <= 2 and max_proj_det_qbits <= 128
  f_gt4093_w = (sum_W_gt4093 / sum_W) if sum_W > 0.0 else 0.0
  f_unres_w = (sum_W_unres / sum_W) if sum_W > 0.0 else 0.0
  c_large_w = (sum_W_clarge / sum_W) if sum_W > 0.0 else 0.0

  # Exhibit 3: Provisional Mode-A Quantitative Transfer-Allowance Budget (NOT an unconditional bound)
  strata_mc = [b48_q_bt[0], b48_e_bt[0], lg_r1[0], lg_r2[0], lg_d1t[0], (float(g24_pts["pooled_24"][0]), float(g24_pts["pooled_24"][1]))]
  u_str, l_str = max(x[0] for x in strata_mc), min(x[0] for x in strata_mc)
  b_str_est = ((u_str - l_str) ** 2) / (4.0 * u_str * l_str)
  c_str_max = max(0.0, max(x[1] for x in strata_mc))
  plug_in_mix = c_str_max + (1.0 + c_str_max) * b_str_est
  q80_ucb = round(b48_q_bt[2][1], 5)
  al_str, al_dep, al_381 = 0.01000, 0.00546, 0.00300
  al_res = round(c_tilde_billed - (q80_ucb + al_str + al_dep + al_381), 5)
  assert plug_in_mix < c_tilde_billed and al_res >= 0.0040

  # Exhibit 4: Exact one-sided 95% Clopper-Pearson failure bounds (tree-level exact + visit-level sensitivity)
  def _cp95_ucb(k: int, n: int) -> float:
    if k == 0: return 1.0 - (0.05 ** (1.0 / float(n)))
    lo, hi = 0.0, 1.0
    for _ in range(52):
      mid = 0.5 * (lo + hi)
      tail = sum(math.comb(n, j) * (mid ** j) * ((1.0 - mid) ** (n - j)) for j in range(k + 1))
      if tail > 0.05: lo = mid
      else: hi = mid
    return hi

  lad_ab, off_ab = [], 0
  for tau in l_taus:
    lad_ab.append((1 if any(int(c_g[off_ab + k]) == 0 for k in range(tau)) else 0, tau))
    off_ab += tau
  n_vis_a, n_vis_l, n_vis_q = sum(taus_a), sum(l_taus), sum(b for _, b in b48_q_ab)
  f_tr_l = sum(a for a, _ in lad_ab)
  cp_bounds = {
    "billed_p_slot_ub": round(1.0 - q_lb, 6),
    "visit_level_is_independence_sensitivity_only": True,
    "A_bfs48": {"tree_fails": [0, len(taus_a)], "tree_cp95_ucb": round(_cp95_ucb(0, len(taus_a)), 6), "visit_fails": [0, n_vis_a], "visit_cp95_ucb": round(_cp95_ucb(0, n_vis_a), 6)},
    "Boot80_qual": {"tree_fails": [0, n_bq], "tree_cp95_ucb": round(_cp95_ucb(0, n_bq), 6), "visit_fails": [0, n_vis_q], "visit_cp95_ucb": round(_cp95_ucb(0, n_vis_q), 6)},
    "L_2core_120": {"tree_fails": [f_tr_l, len(l_taus)], "tree_cp95_ucb": round(_cp95_ucb(f_tr_l, len(l_taus)), 6), "visit_fails": [f_tr_l, n_vis_l], "visit_cp95_ucb": round(_cp95_ucb(f_tr_l, n_vis_l), 6)},
  }
  assert cp_bounds["Boot80_qual"]["tree_cp95_ucb"] < 1.0 - q_lb and cp_bounds["L_2core_120"]["visit_cp95_ucb"] < 1.0 - q_lb

  return {
    "live_distinct_pairs": live_distinct_pairs,
    "live_shared_gt4093": live_shared_gt4093,
    "max_proj_det_qbits": max_proj_det_qbits,
    "boot48_selection_transfer": {
      "n_trees": n_bq, "n_multiroot": int(b48["n_multiroot"]), "n_ext_trees": n_be,
      "qual_visits": n_vis_q, "ext_visits": sum(int(x) for x in b48["ext_taus"]),
      "qual_80": _rd(b48_q_bt), "ext_48": _rd(b48_e_bt),
      "qual_over_ext_ratio": round(qual_over_ext, 4), "wit_e2e_ok": True,
      "prod381_extracted_roots": {
        "n_roots": 12, "q_bits_min_max": [min(p3b["q_bits"]), max(p3b["q_bits"])],
        "wit1_ok": True, "wit1_surv12": [s3b_cnt, v3b_cnt], "role": "arithmetic_feasibility_extracted_not_qualifying",
      },
    },
    "prod381_clarge_diag": {
      "role": "weighted_dependence_diagnostic_only", "zero_det_pairs": zero_det_pairs, "n_pairs": live_distinct_pairs,
      "F_gt4093": round(f_gt4093_w, 6), "F_unresolved": round(f_unres_w, 6), "C_large_weighted": round(c_large_w, 9),
    },
    "stratum_moment_budget": {
      "provisional_modeA_not_unconditional": True,
      "L_m": round(l_str, 4), "U_m": round(u_str, 4), "B_est": round(b_str_est, 6),
      "C_max": round(c_str_max, 6), "plug_in_mix": round(plug_in_mix, 6),
      "allowances": {"qual_boot80_ucb95": q80_ucb, "stratum_heterogeneity": al_str, "depth_and_selection": al_dep, "arith_381b_pair_dep": al_381, "residual_margin": al_res},
      "c_tilde_billed": c_tilde_billed, "mean_deterioration_room": round(1.0 - m0_billed / lg_p[0][0], 4),
    },
    "direct_p_fail_stop": cp_bounds,
  }
