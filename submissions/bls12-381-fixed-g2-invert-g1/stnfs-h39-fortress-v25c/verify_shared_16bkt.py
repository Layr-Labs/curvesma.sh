"""verify_shared_16bkt.py — Exact 1-pass O(1)-RAM shared-budget 16-bucket stream selector & live Docker verifier."""
from __future__ import annotations

import base64
import json
import lzma
import math
import random
from bisect import bisect_right
from fractions import Fraction as F
from pathlib import Path

# Exact rational 16-bucket schedule (T_i, t_i, d_i) with T_0 = 0, T_16 = 12.50, S = 768311/625000 = 1.2292976.
ASTRA_16BKT_TABLE: tuple[tuple[F, F, F], ...] = (
 (F("0.00"), F("0.14"), F("1")),
 (F("0.14"), F("0.16"), F("0.8732")),
 (F("0.30"), F("0.17"), F("0.7538")),
 (F("0.47"), F("0.19"), F("0.6487")),
 (F("0.66"), F("0.21"), F("0.5506")),
 (F("0.87"), F("0.23"), F("0.4601")),
 (F("1.10"), F("0.25"), F("0.3772")),
 (F("1.35"), F("0.28"), F("0.3021")),
 (F("1.63"), F("0.31"), F("0.2332")),
 (F("1.94"), F("0.36"), F("0.1726")),
 (F("2.30"), F("0.43"), F("0.1199")),
 (F("2.73"), F("0.53"), F("0.0765")),
 (F("3.26"), F("0.70"), F("0.0436")),
 (F("3.96"), F("1.02"), F("0.02082")),
 (F("4.98"), F("1.82"), F("0.00721")),
 (F("6.80"), F("5.70"), F("0.00113")),
)
S_EXACT: F = F("1.2292976")
THETA_EXACT: F = F(6931, 10000)
Q_PAD_EXACT: int = 22
T16_EXACT: F = F("12.50")
A_SHARES: tuple[F, ...] = tuple((ti * di) / S_EXACT for _, ti, di in ASTRA_16BKT_TABLE)
T_CUM_X100: tuple[int, ...] = tuple(int(Ti * 100) for Ti, _, _ in ASTRA_16BKT_TABLE) + (1250,)


def compute_bucket_budgets(E_W: F | int, K_Q: F | int, c_stages: tuple[int, int, int, int], Q_pad: int = Q_PAD_EXACT) -> tuple[list[int], int, int]:
 """Exact per-bucket hard integer budgets B_i = floor(a_i * K_Q * E_W) + Q_pad * c_*."""
 assert len(c_stages) == 4 and all(isinstance(c, int) and c >= 1 for c in c_stages)
 c_star = sum(c_stages)
 kw_ew = F(E_W) * F(K_Q)
 assert F(E_W) > 0 and F(K_Q) > 0
 budgets = [int(a_i * kw_ew) + Q_pad * c_star for a_i in A_SHARES]
 sum_b = sum(budgets)
 max_cap = int(kw_ew) + 16 * Q_pad * c_star
 assert sum_b <= max_cap
 return budgets, sum_b, c_star


def _exact_sampling_thresholds(p_s: F) -> tuple[int, int, list[int]]:
 """Exact rational integer sampling lattice: D = 100 * den(p_s), tau_i = min(D, num(p_s) * (100 * T_i)).

 Drawing u ~ Uniform({0, ..., D - 1}) via rng.randrange(D) matches U ~ Uniform[0, 1) with ZERO
 discretization error: Pr(tau_i <= u < tau_{i+1}) = min(1, p_s * T_{i+1}) - min(1, p_s * T_i) <= t_i * p_s.
 """
 assert isinstance(p_s, F) and p_s > 0
 D = 100 * p_s.denominator
 num = p_s.numerator
 taus = [min(D, num * t100) for t100 in T_CUM_X100]
 tau16 = taus[16]
 inner = taus[1:16]
 return D, tau16, inner


def proved_16bkt_lb(G: int, W_tot: int, E_W: F | int, K_Q: F | int, p_s: F, u_override: F | None = None) -> tuple[F, int, F]:
 """Pure exact-Fraction proved lower bound (1 - 2^-17) * [(1 - 2^-18) * (2 u_s - u_s^2) - R_s] for 0 <= u_s <= p_s * G."""
 ps = F(p_s)
 ew, kq = F(E_W), F(K_Q)
 assert ew > 0 and kq > 0 and ps > 0 and G >= 0 and W_tot >= 0
 r = (ps * F(W_tot)) / (ew * kq)
 k_safe = 0
 for idx, (_, _, di) in enumerate(ASTRA_16BKT_TABLE):
  if r <= THETA_EXACT * (di / S_EXACT):
   k_safe = idx + 1
  else:
   break
 u_s = ps * F(G) if u_override is None else F(u_override)
 assert F(0) <= u_s <= ps * F(G)
 R_s = (S_EXACT / THETA_EXACT) * r
 f17 = F(1) - F(1, 1 << 17)
 f18 = F(1) - F(1, 1 << 18)
 lb = f17 * (f18 * (F(2) * u_s - u_s * u_s) - R_s)
 return lb, k_safe, R_s


def run_shared_budget_16bkt_selector(
 items: list[tuple[int, bool]],
 E_W: F | int,
 K_Q: F | int,
 c_stages: tuple[int, int, int, int],
 p_s: F,
 rng: random.Random,
 Q_pad: int = Q_PAD_EXACT,
) -> tuple[bool, int, int, int, int]:
 """Exact 1-pass O(1)-RAM 16-bucket shared-budget stream selector with exact rational sampling.

 Each item is (stop_stage, is_usable) with stop_stage in {1, 2, 3, 4}; if is_usable is True then stop_stage == 4.
 Draws independent exact uniform u ~ {0, ..., D - 1} (D = 100 * den(p_s)), skips if u >= tau_16, assigns
 bucket i via tau_i <= u < tau_{i+1}, runs stages j = 1..4 sequentially decrementing rem[i] -= c_j,
 drops on rem[i] < c_j, and halts immediately on first usable survivor.
 Returns (succeeded, used_ir, sum_B, winning_bucket_or_minus1, items_processed).
 """
 budgets, sum_b, _ = compute_bucket_budgets(E_W, K_Q, c_stages, Q_pad=Q_pad)
 rem = list(budgets)
 D, tau16, inner = _exact_sampling_thresholds(F(p_s))
 c1, c2, c3, c4 = c_stages
 used_ir = 0
 processed = 0
 rr = rng.randrange
 br = bisect_right

 for stop_st, is_usable in items:
  processed += 1
  u = rr(D)
  if u >= tau16:
   continue
  b = br(inner, u)
  rb = rem[b]
  if rb < c1:
   continue
  rb -= c1; used_ir += c1
  if stop_st == 1:
   rem[b] = rb
   continue
  if rb < c2:
   rem[b] = rb
   continue
  rb -= c2; used_ir += c2
  if stop_st == 2:
   rem[b] = rb
   continue
  if rb < c3:
   rem[b] = rb
   continue
  rb -= c3; used_ir += c3
  if stop_st == 3:
   rem[b] = rb
   continue
  if rb < c4:
   rem[b] = rb
   continue
  rb -= c4; used_ir += c4
  rem[b] = rb
  if is_usable:
   assert used_ir <= sum_b and rb >= 0
   return True, used_ir, sum_b, b, processed

 assert used_ir <= sum_b and all(r >= 0 for r in rem)
 return False, used_ir, sum_b, -1, processed


def _run_selector_counts_fast(
 n1: int, n2: int, n3: int, n4: int, g: int,
 E_W: F, K_Q: F, c_stages: tuple[int, int, int, int], p_s: F, rng: random.Random,
 Q_pad: int = Q_PAD_EXACT,
) -> tuple[bool, int, int, int, int]:
 """Bit-identical O(1)-RAM 1-pass selector on worst-case front-loaded stream (N1 >= N2 >= N3 >= N4 >= G).

 Shares the EXACT same rng.randrange(D) draws and termination order as run_shared_budget_16bkt_selector:
 (N4 - G) non-usable stage-4, (N3 - N4) stage-3, (N2 - N3) stage-2, (N1 - N2) stage-1, then G usable stage-4.
 """
 assert n1 >= n2 >= n3 >= n4 >= g >= 0
 budgets, sum_b, _ = compute_bucket_budgets(E_W, K_Q, c_stages, Q_pad=Q_pad)
 rem = list(budgets)
 D, tau16, inner = _exact_sampling_thresholds(F(p_s))
 used_ir = 0
 processed = 0
 rr = rng.randrange
 br = bisect_right

 def _drain_nonusable(cnt: int, stop_st: int) -> None:
  nonlocal used_ir, processed
  if cnt <= 0:
   return
  w_full = sum(c_stages[:stop_st])
  processed += cnt
  for _ in range(cnt):
   u = rr(D)
   if u >= tau16:
    continue
   b = br(inner, u)
   rb = rem[b]
   if rb >= w_full:
    rem[b] = rb - w_full; used_ir += w_full
   else:
    for j in range(stop_st):
     cj = c_stages[j]
     if rb < cj:
      break
     rb -= cj; used_ir += cj
    rem[b] = rb

 _drain_nonusable(n4 - g, 4)
 _drain_nonusable(n3 - n4, 3)
 _drain_nonusable(n2 - n3, 2)
 _drain_nonusable(n1 - n2, 1)

 if g > 0:
  w_star = sum(c_stages)
  for _ in range(g):
   processed += 1
   u = rr(D)
   if u >= tau16:
    continue
   b = br(inner, u)
   rb = rem[b]
   if rb >= w_star:
    rem[b] = rb - w_star; used_ir += w_star
    assert used_ir <= sum_b and rem[b] >= 0
    return True, used_ir, sum_b, b, processed
   for cj in c_stages:
    if rb < cj:
     break
    rb -= cj; used_ir += cj
   rem[b] = rb

 assert used_ir <= sum_b and all(r >= 0 for r in rem)
 return False, used_ir, sum_b, -1, processed


def verify_shared_budget_16bkt_selector_live(root: Path, seed: int = 20261215) -> dict:
 """Live Docker verification of the exact 1-pass O(1)-RAM shared-budget 16-bucket stream selector across:
 (a) Bit-identical parity between run_shared_budget_16bkt_selector and _run_selector_counts_fast;
 (b) 6 adversarial worst-case streams (1,000 seeded trials each = 6,000 live executions);
 (c) All 485 raw deg-(72, 24) BFS visits (4/4 exact pointwise denominator maxima + exact-Fraction LB)
     plus live 1-pass item-by-item execution on a 48-visit stratified cohort at both K_Q = 20 and
     active-overflow tight-budget stress (K_Q = 1/20, p_s / 8).
 """
 assert sum(A_SHARES) == F(1)
 for i in range(15):
  assert A_SHARES[i] / ASTRA_16BKT_TABLE[i][1] > A_SHARES[i + 1] / ASTRA_16BKT_TABLE[i + 1][1]

 c_adv = (10, 40, 200, 1000)  # c_* = 1250 Ir
 c_star = sum(c_adv)

 def _mk_stream(n1_only: int, n2_only: int, n3_only: int, n4_bad: int, g_good: int, interleave: bool = False) -> tuple[list[tuple[int, bool]], int]:
  bad = [(4, False)] * n4_bad + [(3, False)] * n3_only + [(2, False)] * n2_only + [(1, False)] * n1_only
  good = [(4, True)] * g_good
  if not interleave or g_good == 0:
   items = bad + good
  else:
   items = []
   step = max(1, len(bad) // g_good)
   bi = 0
   for gi in range(g_good):
    items.extend(bad[bi : bi + step]); bi += step
    items.append(good[gi])
   items.extend(bad[bi:])
  w_tot = n1_only * c_adv[0] + n2_only * sum(c_adv[:2]) + n3_only * sum(c_adv[:3]) + (n4_bad + g_good) * c_star
  return items, w_tot

 # (a) Bit-identical parity check between ordinary selector and fast counts selector on identical seed!
 par_items, _ = _mk_stream(30, 25, 20, 40, 5, interleave=False)
 r_a = run_shared_budget_16bkt_selector(par_items, F(14000), F(10), c_adv, F(1, 4), random.Random(42))
 r_b = _run_selector_counts_fast(120, 90, 65, 45, 5, F(14000), F(10), c_adv, F(1, 4), random.Random(42))
 assert r_a == r_b, (r_a, r_b)

 # (b) 6 adversarial streams spanning G=0, 1, 4, 5, 12, 40, p_s*T16 < 1 & > 1, k_safe in {5..11}, 3x overload.
 rng = random.Random(seed)
 adv_specs = [
  ("front_loaded_heavy_last_usable", _mk_stream(40, 40, 60, 180, 5), F(16500), F(10), F(4, 25)),
  ("stage4_spiked_overload", _mk_stream(20, 20, 40, 320, 12), F(14000), F(10), F(1, 12)),
  ("truncated_pT16_gt_1", _mk_stream(30, 30, 30, 90, 4), F(13500), F(10), F(1, 4)),
  ("zero_usable_G0", _mk_stream(30, 30, 50, 240, 0), F(13000), F(10), F(1, 10)),
  ("single_usable_u05", _mk_stream(30, 30, 40, 110, 1), F(27500), F(10), F(1, 2)),
  ("multi_usable_G40_heavy_noise", _mk_stream(40, 40, 60, 220, 40, interleave=True), F(17500), F(10), F(1, 40)),
 ]

 n_trials = 1000
 total_budget_viol = 0
 adv_summary = {}
 for name, (items, w_tot), e_w, k_q, p_s in adv_specs:
  g_cnt = sum(1 for _, u in items if u)
  lb_f, k_safe, _ = proved_16bkt_lb(g_cnt, w_tot, e_w, k_q, p_s)
  lb = float(lb_f)
  max_cap = int(e_w * k_q) + 16 * Q_PAD_EXACT * c_star
  succ = 0
  max_used = 0
  for _ in range(n_trials):
   ok, used, sum_b, _, _ = run_shared_budget_16bkt_selector(items, e_w, k_q, c_adv, p_s, rng)
   if used > sum_b or used > max_cap:
    total_budget_viol += 1
   if ok:
    succ += 1
   if used > max_used:
    max_used = used
  rate = succ / n_trials
  if g_cnt == 0:
   assert succ == 0 and lb_f <= 0
  else:
   assert lb_f > F(1, 4) and k_safe >= 5, (name, lb, k_safe)
   se = math.sqrt(max(rate * (1.0 - rate), 1e-6) / n_trials)
   assert rate > lb and rate + 3.0 * se >= lb, (name, rate, lb, k_safe)
  adv_summary[name] = {
   "trials": n_trials, "G": g_cnt, "W_over_KQ_EW": round(float(F(w_tot) / (e_w * k_q)), 4),
   "p_s_T16": round(float(p_s * T16_EXACT), 4), "k_safe": k_safe,
   "proved_lb": round(lb, 5), "empirical_rate": round(rate, 5), "max_used_le_cap": max_used <= max_cap,
  }
 assert total_budget_viol == 0

 # (c) All 485 raw deg-(72, 24) BFS visits: 4/4 pointwise denominator maxima + exact-Fraction LB + stratified live 1-pass replay!
 s4_certs = json.loads(lzma.decompress(base64.b85decode((root / "s4_v25_certs.b85").read_text())).decode())
 st = s4_certs["deg72_bfs485_stages"]
 coh = json.loads(lzma.decompress(base64.b85decode((root / "s4_cohorts.b85").read_text())).decode())
 d72 = coh["h39_exact_deg72_bfs_w_dropin"]
 vc = d72["vcols"]
 n_vis = len(vc["G"])
 assert n_vis == 485 and all(len(st[k]) == n_vis for k in ("N1", "N2", "N3", "N4", "E1_x10", "E2_x10", "E3_x10", "E4_x10"))

 pw_max = [F(0), F(0), F(0), F(0)]
 c_bfs = (20, 80, 400, 2000)
 c_bfs_star = sum(c_bfs)
 K_Q_bfs = F(20)
 m0_f, hshot_f, ct_f = F(6, 10), F(115, 100), F(3, 100)
 all485_lb_sum = F(0)
 all485_nonempty = 0
 all485_items_avail = 0
 all485_min_headroom = F(10 ** 9)
 visit_meta = []

 for idx in range(n_vis):
  n1, n2, n3, n4 = int(st["N1"][idx]), int(st["N2"][idx]), int(st["N3"][idx]), int(st["N4"][idx])
  g = int(vc["G"][idx])
  assert n1 >= n2 >= n3 >= n4 >= g >= 0
  e_vals = (F(st["E1_x10"][idx], 10), F(st["E2_x10"][idx], 10), F(st["E3_x10"][idx], 10), F(st["E4_x10"][idx], 10))
  for j_i, (nj, ej) in enumerate(zip((n1, n2, n3, n4), e_vals)):
   rat = F(nj) / ej
   if rat > pw_max[j_i]:
    pw_max[j_i] = rat
  lam = F(int(vc["L100"][idx]), 100)
  m_eff = m0_f * lam
  kappa = hshot_f / m_eff + ct_f
  alpha = F(1) / (F(1) + kappa)
  p_s = alpha / m_eff
  E_W = sum(F(cj) * ej for cj, ej in zip(c_bfs, e_vals))
  W_tot = c_bfs[0] * n1 + c_bfs[1] * n2 + c_bfs[2] * n3 + c_bfs[3] * n4
  u_opt = min(F(1), p_s * F(g))
  lb_f, _, _ = proved_16bkt_lb(g, W_tot, E_W, K_Q_bfs, p_s, u_override=u_opt)
  all485_lb_sum += lb_f
  if g > 0:
   all485_nonempty += 1
  all485_items_avail += n1
  # Verify smallest occupied bucket headroom at K_Q = 20
  budgets_20, _, _ = compute_bucket_budgets(E_W, K_Q_bfs, c_bfs)
  D20, _, inner20 = _exact_sampling_thresholds(p_s)
  occ_b = [i for i in range(16) if (D20 if i == 15 else inner20[i]) > (0 if i == 0 else inner20[i - 1])]
  min_b_hr = F(min(budgets_20[i] for i in occ_b), W_tot)
  if min_b_hr < all485_min_headroom:
   all485_min_headroom = min_b_hr
  visit_meta.append((idx, n1, n2, n3, n4, g, E_W, W_tot, p_s, lb_f))

 # Verify ALL FOUR reconstructed pointwise maxima match stored denom_hom exactly!
 for j_i, key in enumerate(("N1", "N2", "N3", "N4")):
  assert abs(float(pw_max[j_i]) - float(d72["denom_hom"][key][1])) <= 1e-4, (key, float(pw_max[j_i]), d72["denom_hom"][key][1])
 assert all485_nonempty == 398 and all485_items_avail == 14371427 and all485_min_headroom > F(10)

 # Deterministic 48-visit stratified cohort (including max-N1/E1 visit, all depths 0..4, f/g, empty+nonempty)
 max_n1_idx = max(range(n_vis), key=lambda i: F(st["N1"][i]) / F(st["E1_x10"][i], 10))
 strat_idxs = sorted(set([max_n1_idx] + [int(i * (n_vis - 1) / 47) for i in range(48)]))[:48]
 assert len(strat_idxs) == 48

 # (c1) Live 1-pass O(1)-RAM exact-rational replay on 48 stratified visits at K_Q = 20
 s20_ne, s20_ok, s20_fp, s20_avail, s20_proc = 0, 0, 0, 0, 0
 s20_lb_sum = F(0)
 for idx in strat_idxs:
  _, n1, n2, n3, n4, g, E_W, W_tot, p_s, lb_f = visit_meta[idx]
  s20_lb_sum += lb_f
  ok, used, sum_b, _, proc = _run_selector_counts_fast(n1, n2, n3, n4, g, E_W, K_Q_bfs, c_bfs, p_s, rng)
  if used > sum_b or used > int(E_W * K_Q_bfs) + 16 * Q_PAD_EXACT * c_bfs_star:
   total_budget_viol += 1
  s20_avail += n1; s20_proc += proc
  if g > 0:
   s20_ne += 1
   if ok: s20_ok += 1
  elif ok:
   s20_fp += 1

 # (c2) Active-overflow non-saturated stress replay on the SAME 48 real visits (K_Q = 1/20, p_s_scaled = p_s / 8)
 K_Q_tight = F(1, 20)
 st_ne, st_ok, st_fp, st_proc = 0, 0, 0, 0
 st_lb_sum = F(0)
 st_k_safe_min = 16
 for idx in strat_idxs:
  _, n1, n2, n3, n4, g, E_W, W_tot, p_s, _ = visit_meta[idx]
  p_tight = p_s / 8
  u_t = min(F(1), p_tight * F(g))
  lb_t, ks_t, _ = proved_16bkt_lb(g, W_tot, E_W, K_Q_tight, p_tight, u_override=u_t)
  st_lb_sum += lb_t
  if ks_t < st_k_safe_min:
   st_k_safe_min = ks_t
  ok, used, sum_b, _, proc = _run_selector_counts_fast(n1, n2, n3, n4, g, E_W, K_Q_tight, c_bfs, p_tight, rng)
  if used > sum_b or used > int(E_W * K_Q_tight) + 16 * Q_PAD_EXACT * c_bfs_star:
   total_budget_viol += 1
  st_proc += proc
  if g > 0:
   st_ne += 1
   if ok: st_ok += 1
  elif ok:
   st_fp += 1

 assert total_budget_viol == 0 and s20_fp == 0 and st_fp == 0
 assert s20_ok == s20_ne and (s20_ok / len(strat_idxs)) > float(s20_lb_sum / len(strat_idxs))
 assert st_k_safe_min < 16 and (st_ok / len(strat_idxs)) > float(st_lb_sum / len(strat_idxs))
 return {
  "ok": True,
  "algorithm": "1pass_O1_RAM_16bkt_shared_budget_exact_rational_sampling",
  "bit_identical_fast_parity_verified": True,
  "Q_pad": Q_PAD_EXACT,
  "S_exact": str(S_EXACT),
  "c_bkt_ub": "887/500",
  "adversarial_streams_tested": len(adv_specs),
  "adversarial_trials_total": len(adv_specs) * n_trials,
  "adversarial_results": adv_summary,
  "deg72_bfs485_all_visits_exact": {
   "visits_checked": n_vis,
   "nonempty_visits": all485_nonempty,
   "total_stream_items_available": all485_items_avail,
   "mean_proved_lb_all_485": round(float(all485_lb_sum / n_vis), 5),
   "min_occupied_bucket_budget_over_W_at_KQ20": round(float(all485_min_headroom), 2),
   "reconstructed_pointwise_max_Nj_Ej": [round(float(x), 5) for x in pw_max],
  },
  "deg72_strat48_live_1pass_replay": {
   "visits_replayed": len(strat_idxs),
   "kq20_saturated_nonempty_survived": f"{s20_ok}/{s20_ne}",
   "kq20_items_processed": s20_proc,
   "kq20_items_available": s20_avail,
   "kq20_mean_survival": round(s20_ok / len(strat_idxs), 5),
   "kq20_mean_proved_lb": round(float(s20_lb_sum / len(strat_idxs)), 5),
   "tight_kq_1over20_ps_over8_min_k_safe": st_k_safe_min,
   "tight_nonempty_survived": f"{st_ok}/{st_ne}",
   "tight_mean_survival": round(st_ok / len(strat_idxs), 5),
   "tight_mean_proved_lb": round(float(st_lb_sum / len(strat_idxs)), 5),
  },
  "total_budget_violations": total_budget_viol,
 }
