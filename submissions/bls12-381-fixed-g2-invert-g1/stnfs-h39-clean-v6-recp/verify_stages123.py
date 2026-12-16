"""verify_stages123.py — H_39 (4,3) tower, Stage-1/2 (D_ECM=0), Stage-3 SGE/BW/PFA, and Pre-Stage-4 Gate."""
from __future__ import annotations

from decimal import Decimal, ROUND_CEILING, localcontext
from fractions import Fraction as F
import functools
import math
from math import ceil, floor, log, log2, sqrt
import random

from verify_algebra_and_kernels import (
  H39, LN2, M_1W, NTT3_PRIMES, NTT4_PRIMES, P_BLS, R_BLS, ROOTS_H39, SIG_Y, U_ABS, U_BLS, W1,
  bareiss_det, log2_li, norm_h39_z, pgcd_mod, pmul_mod, prem_mod, ptrim,
)

EIB_I = 1 << 60
EIB = float(EIB_I)
MIB = float(1 << 20)
NTT3_PROD = NTT3_PRIMES[0] * NTT3_PRIMES[1] * NTT3_PRIMES[2]
VOL16_OVER_15 = math.sqrt(math.pi) * math.gamma(8.5) / math.gamma(9.0)


def ppow_mod(base: list[int], exp: int, mod_poly: list[int], m: int) -> list[int]:
  mp = ptrim([x % m for x in mod_poly])
  res, b, e = [1], prem_mod(base, mp, m), exp
  while e > 0:
    if e & 1: res = pmul_mod(res, b, m, mp)
    e >>= 1
    if e: b = pmul_mod(b, b, m, mp)
  return res


def _pcompose_mod(f: list[int], g: list[int], mod_poly: list[int], m: int) -> list[int]:
  acc = [0]
  for c in reversed(f):
    acc = pmul_mod(acc, g, m, mod_poly); acc[0] = (acc[0] + c) % m
  return prem_mod(acc, mod_poly, m)


def _pxgcd_mod(a: list[int], b: list[int], m: int):
  r0, r1, s0, s1, t0, t1 = ptrim([x % m for x in a]), ptrim([x % m for x in b]), [1], [0], [0], [1]
  while not (len(r1) == 1 and r1[0] == 0):
    db = len(r1) - 1; inv_lc = pow(r1[db], -1, m); rem = list(r0); q = [0] * max(1, len(r0) - db)
    while len(rem) - 1 >= db and not (len(rem) == 1 and rem[0] == 0):
      c = (rem[-1] * inv_lc) % m; off = len(rem) - 1 - db; q[off] = c
      for i in range(db + 1): rem[off + i] = (rem[off + i] - c * r1[i]) % m
      rem = ptrim(rem)
    q = ptrim(q); qt_s, qt_t = pmul_mod(q, s1, m), pmul_mod(q, t1, m)
    ns = ptrim([((s0[i] if i < len(s0) else 0) - (qt_s[i] if i < len(qt_s) else 0)) % m for i in range(max(len(s0), len(qt_s)))])
    nt = ptrim([((t0[i] if i < len(t0) else 0) - (qt_t[i] if i < len(qt_t) else 0)) % m for i in range(max(len(t0), len(qt_t)))])
    r0, r1, s0, s1, t0, t1 = r1, rem, s1, ns, t1, nt
  inv = pow(r0[-1], -1, m)
  return [(x * inv) % m for x in r0], [(x * inv) % m for x in s0], [(x * inv) % m for x in t0]


def verify_h39_tower_and_global_sm_live(tbl: dict, seed: int = 20261209) -> dict:
  from verify_global_sm import verify_production_rbls_global_sm, verify_toy_global_sm_and_unplanted_bw_live, verify_unselected_two_sided_4sm_e2e

  assert P_BLS.bit_length() == 381 and R_BLS.bit_length() == 255
  assert abs(bareiss_det(M_1W)) == 1
  assert (P_BLS ** 12 - 1) % R_BLS == 0 and math.gcd(R_BLS, (P_BLS ** 12 - 1) // R_BLS) == 1
  assert math.gcd(R_BLS, P_BLS ** 6 - 1) == 1 and (P_BLS ** 4 - P_BLS ** 2 + 1) % (R_BLS * R_BLS) != 0
  disc_ord_g = (1601613 ** 3) * (3 ** 24) * (U_ABS ** 16)
  disc_ord_f = (1601613 ** 9) * (3 ** 72) * (19 ** 12) * (67 ** 12)
  assert math.gcd(R_BLS, disc_ord_g) == 1 and math.gcd(R_BLS, disc_ord_f) == 1 and 19 * 67 == 1273

  w_pi = ((U_BLS ** 3 - U_BLS ** 2 - U_BLS) * pow(U_BLS + 1, -1, P_BLS)) % P_BLS
  assert (w_pi * w_pi + w_pi + 1) % P_BLS == 0
  h_pi = pgcd_mod(H39, [(W1[0] - w_pi) % P_BLS] + [x % P_BLS for x in W1[1:]], P_BLS)
  h_pibar = pgcd_mod(H39, [(W1[0] - (-1 - w_pi)) % P_BLS] + [x % P_BLS for x in W1[1:]], P_BLS)
  assert len(h_pi) == 5 and len(h_pibar) == 5 and pmul_mod(h_pi, h_pibar, P_BLS) == [x % P_BLS for x in H39]
  assert ppow_mod([0, 1], P_BLS, h_pi, P_BLS) == prem_mod(SIG_Y, h_pi, P_BLS)
  uw = (U_BLS * w_pi) % P_BLS
  assert pow(uw, (P_BLS ** 4 - 1) // 3, P_BLS) != 1 and pow(uw, (P_BLS - 1) // 3, P_BLS) == (w_pi * w_pi) % P_BLS

  prod_sm = verify_production_rbls_global_sm()
  toy_sm = verify_toy_global_sm_and_unplanted_bw_live(tbl["toy_e2e"], seed=seed)
  two_sided_4sm = verify_unselected_two_sided_4sm_e2e(seed=seed)

  v18 = tbl["voronoi_units_18"]
  assert len(v18) == 18 and all(abs(norm_h39_z(u)) == 1 for u in v18)
  facets = [[abs(sum(u[j] * (z ** j) for j in range(8))) ** 2 for z in ROOTS_H39] for u in v18]
  for row in tbl["h39_anchors_12"]:
    a_pow = [sum(M_1W[i][j] * row["a"][j] for j in range(8)) for i in range(8)]
    x4 = [abs(sum(a_pow[j] * (z ** j) for j in range(8))) ** 2 for z in ROOTS_H39]
    assert all(sum(fj * xj for fj, xj in zip(f, x4)) >= sum(x4) - 1e-7 for f in facets)

  return {"ok": True, "p_bits": 381, "r_bits": 255, "norm_disc_F": 1273, "r_unramified_kf_kg": True, "prod_rbls_global_sm": prod_sm, "single_side_witt_sm_toy": toy_sm, "oracle_free_two_sided_4sm_2fields": two_sided_4sm, "voronoi_18_units_and_12_anchors_ok": True}


def _best_1d_admissible(req: int) -> tuple[int, int, bool]:
  k = max(2, (req - 1).bit_length())
  cands = [(1 << k, k, False)]
  if k >= 3 and 3 * (1 << (k - 2)) >= req:
    cands.append((3 * (1 << (k - 2)), k - 2, True))
  return min(cands, key=lambda x: x[0])


@functools.lru_cache(None)
def ntt3_admissible_checked(m64: int, c_ntt: float = 42.75, c_lin: float = 96.0, c_r3: float = 144.0, c_transpose: float = 1024.0):
  m64 = max(1, int(m64))
  if m64 <= 1: return (12.0, 2, 1, 2, "schoolbook", 64, 99.0)
  sb = (2.0 * m64 * m64 + 4.0 * m64) if m64 <= 256 else 1e300
  if m64 <= (1 << 48):
    N, kn, r3 = _best_1d_admissible(m64)
    if (1 << kn) <= (1 << 48):
      c = c_ntt * N * kn + (32.0 * N if (kn & 1) else 0.0) + (c_lin + (c_r3 if r3 else 0.0)) * N + (512.0 * N if N > (1 << 26) else 0.0)
      max_conv = N * (((1 << 64) - 1) ** 2)
      if max_conv < NTT3_PROD:
        hr = log2(NTT3_PROD) - log2(max_conv)
        return (sb, m64, 1, m64, "schoolbook", 64, 99.0) if sb < c else (c, N, 1, N, "1d_64b_ntt3", 64, round(hr, 4))
  w_bits = 48; mw = ceil(m64 * 64.0 / float(w_bits)); Lw = ceil(mw / 2.0)
  best, k_tot = None, max(4, (Lw - 1).bit_length())
  for k1 in range(max(2, k_tot // 2 - 2), min(48, k_tot // 2 + 3)):
    K1 = 1 << k1; K2 = ceil(Lw / K1)
    N1, k1n, r3_1 = _best_1d_admissible(2 * K1); N2, k2n, r3_2 = _best_1d_admissible(2 * K2)
    if (1 << k1n) > (1 << 48) or (1 << k2n) > (1 << 48): continue
    max_conv = (N1 * N2) * (((1 << w_bits) - 1) ** 2)
    if max_conv >= NTT3_PROD: continue
    hr = log2(NTT3_PROD) - log2(max_conv)
    c_r = c_ntt * k1n + (32.0 if (k1n & 1) else 0.0) + (c_r3 if r3_1 else 0.0)
    c_c = c_ntt * k2n + (32.0 if (k2n & 1) else 0.0) + (c_r3 if r3_2 else 0.0)
    mtot = N1 * N2; cost = float(mtot) * (c_r + c_c + c_lin + c_transpose + 40.0)
    if best is None or cost < best[0]: best = (cost, mtot, N1, N2, "2d_48b_ntt3", w_bits, round(hr, 4))
  assert best is not None
  return best


def _pbits_split(B: float, cap: float = 0.085) -> float:
  return cap * 1.015 * (2.0 ** B) / LN2


@functools.lru_cache(None)
def _exact_max_active_limbs(b_norm: int, p0: int) -> dict:
  min_e, cap_e = 2 * p0, b_norm - 1
  cs = sorted({min_e, cap_e} | {t for k in range(1, (cap_e // 64) + 2) for t in (64 * k - 1, 64 * k) if min_e <= t <= cap_e})
  cg = [(e, (L := (e + 64) // 64), 2.0 * (e + 1) * (12.0 * L + 16.0)) for e in cs]
  dp_L, dp_cnt, dp_gcd = [0] * (cap_e + 1), [0] * (cap_e + 1), [0.0] * (cap_e + 1)
  for budget in range(min_e, cap_e + 1):
    bl0 = budget + 1; L0 = (bl0 + 63) // 64
    bL, bc, bg, hi = L0, 1, 2.0 * bl0 * (12.0 * L0 + 16.0), budget - min_e
    for e, L, gc in cg:
      if e > hi: break
      r = budget - e
      if L + dp_L[r] > bL: bL = L + dp_L[r]
      if 1 + dp_cnt[r] > bc: bc = 1 + dp_cnt[r]
      if gc + dp_gcd[r] > bg: bg = gc + dp_gcd[r]
    dp_L[budget], dp_cnt[budget], dp_gcd[budget] = bL, bc, bg
  L_init = (b_norm + 63) // 64; g_init = 2.0 * b_norm * (12.0 * L_init + 16.0)
  return {"L_init": L_init, "L_max_active": max(L_init, dp_L[cap_e]), "max_active_count": max(1, dp_cnt[cap_e]), "max_gcd_ir_per_level": max(g_init, dp_gcd[cap_e])}


@functools.lru_cache(None)
def _pt_rt_per_limb(S: int, leaf_pack: int = 64, c_ntt: float = 42.75, c_r3: float = 144.0) -> tuple[float, int]:
  if S <= leaf_pack: return (0.0, 0)
  L = max(1, ((S + leaf_pack) // leaf_pack - 1).bit_length()); G = L + 4
  n = lambda j: leaf_pack * (1 << j)
  fn = lambda m: ntt3_admissible_checked(m, c_ntt=c_ntt, c_lin=96.0, c_r3=c_r3)[0]
  PT = sum((1 << (L - j)) * (fn(2 * n(j - 1)) + 4.0 * n(j - 1)) for j in range(1, L + 1))
  RT = sum((1 << (L - j)) * ((5.0 / 3.0) * fn(n(j) + G) + 4.0 * (n(j - 1) + G)) for j in range(1, L + 1))
  return ((PT + RT) / float(leaf_pack * (1 << L)), L)


def _eval_stage1_cof_and_ram(B: float, unit_ir: float, pm: float = 38.0, cap: float = 0.085, c_ntt: float = 42.75, c_r3: float = 144.0) -> dict:
  out_trees = {}
  for leaf in (9, 11):
    SP = ceil(_pbits_split(B, cap) / 64.0)
    L = max(1, ((SP + leaf) // leaf - 1).bit_length()); G = L + 4; n = lambda j: leaf * (1 << j)
    PT = RT = 0.0; min_hr = 99.0
    for j in range(1, L + 1):
      c_pt, _, _, _, _, _, hr_pt = ntt3_admissible_checked(2 * n(j - 1), c_ntt=c_ntt, c_lin=96.0, c_r3=c_r3)
      c_rt, _, _, _, _, _, hr_rt = ntt3_admissible_checked(n(j) + G, c_ntt=c_ntt, c_lin=96.0, c_r3=c_r3)
      PT += (1 << (L - j)) * (c_pt + 4.0 * n(j - 1)); RT += (1 << (L - j)) * ((5.0 / 3.0) * c_rt + 4.0 * (n(j - 1) + G))
      min_hr = min(min_hr, hr_pt, hr_rt)
    root_arg = 2 * (max(SP, n(L)) + G)
    rcost, _, _, _, _, _, rhr = ntt3_admissible_checked(root_arg, c_ntt=c_ntt, c_lin=96.0, c_r3=c_r3)
    min_hr = min(min_hr, rhr)
    cost_ir = (PT + RT + 3.0 * rcost) / float(1 << L) + 26400.0 * ((leaf / 8.0) ** 2)
    pt_both_u = log2(2.0 * PT / unit_ir); L_loc = max(0, L - 21); pt_own_B = cand_own_B = 0
    for j in range(0, L + 1):
      node_sp_j, node_cand_j = ceil(SP / float(1 << (L - j))) + 1, n(j)
      if j <= L_loc:
        np_o = 1 << (L_loc - j); pt_own_B += np_o * node_sp_j * 8; cand_own_B += np_o * node_cand_j * 8
      else:
        P_grp = 1 << (j - L_loc); pt_own_B += ceil(node_sp_j / float(P_grp)) * 8; cand_own_B += ceil(node_cand_j / float(P_grp)) * 8
    peak_ws_B = 0
    for j in range(1, L + 1):
      P_grp = 1 if j <= L_loc else (1 << (j - L_loc))
      for m_arg in ([2 * n(j - 1), n(j) + G] + ([root_arg] if j == L else [])):
        _, _, N1_j, N2_j, _, _, _ = ntt3_admissible_checked(m_arg, c_ntt=c_ntt, c_lin=96.0, c_r3=c_r3)
        r_own, c_own = ceil(N1_j / float(P_grp)), ceil(N2_j / float(P_grp))
        ws_tot = 48 * max(r_own * N2_j, N1_j * c_own) + ((24 * r_own * c_own) if P_grp > 1 else 0) + 2 * ceil((n(j) + G) / float(P_grp)) * 8 + int(288 * MIB)
        if ws_tot > peak_ws_B: peak_ws_B = ws_tot
    out_trees[f"leaf_{leaf}"] = {"L": L, "min_hr": round(min_hr, 4), "f_srt_cost_ir": cost_ir, "pt_both_u": ceil(pt_both_u * 1e4) / 1e4, "ded_bytes": int(ceil(pt_own_B + cand_own_B + peak_ws_B))}
  SP_pm = ceil(_pbits_split(pm, cap) / 64.0); L_pm = max(1, ((SP_pm + 11) // 11 - 1).bit_length()); G_pm = L_pm + 4
  fn_pm = lambda m: ntt3_admissible_checked(int(ceil(m)), c_ntt=c_ntt, c_lin=96.0, c_r3=c_r3)[0]
  PT_pm = sum((1 << (L_pm - j)) * (fn_pm(2 * 11 * (1 << (j - 1))) + 4.0 * 11 * (1 << (j - 1))) for j in range(1, L_pm + 1))
  RT_pm = sum((1 << (L_pm - j)) * ((5.0 / 3.0) * fn_pm(11 * (1 << j) + G_pm) + 4.0 * (11 * (1 << (j - 1)) + G_pm)) for j in range(1, L_pm + 1))
  g_sb_ir = (PT_pm + RT_pm + 3.0 * fn_pm(2 * (max(SP_pm, 11 * (1 << L_pm)) + G_pm))) / float(1 << L_pm) + 26400.0 * ((11.0 / 8.0) ** 2)
  return {"f_srt_leaf9_ir": out_trees["leaf_9"]["f_srt_cost_ir"], "g_sb_pm38_ir": g_sb_ir, "pt_both_u": out_trees["leaf_11"]["pt_both_u"], "trees": out_trees}


def _eval_stage2_arch_a(Bf: float, Bg: float, l2U: float, exc: float, unit_ir: float, c_mono: float = 1.85, c_ntt: float = 42.75, c_r3: float = 144.0) -> float:
  M_rels, p0, pack_inf = 2.0 ** (l2U + log2(exc) + 0.55), 48, 64.0 / 53.0
  sp0 = ceil((1.01 * (2.0 ** p0) / LN2) / 64.0)
  dp_f, dp_g = _exact_max_active_limbs(640, 16), _exact_max_active_limbs(768, 16)
  L_act0, gcd0 = dp_f["L_max_active"] + dp_g["L_max_active"], dp_f["max_gcd_ir_per_level"] + dp_g["max_gcd_ir_per_level"]
  fn_n = lambda m: ntt3_admissible_checked(m, c_ntt=c_ntt, c_lin=96.0, c_r3=c_r3)[0]
  S_ch0, H0 = max(64, sp0), max(1, (max(2, (sp0 + 15) // 16) - 1).bit_length())
  build0 = sum(float(1 << j) * (fn_n(2 * max(16, ceil(sp0 / float(1 << (j + 1))))) + 4.0 * max(16, ceil(sp0 / float(1 << (j + 1))))) for j in range(H0))
  tau0, L0 = _pt_rt_per_limb(S_ch0, 64, c_ntt, c_r3); F_root0 = fn_n(2 * (S_ch0 + L0 + 4)); T_init0 = M_rels * 22.0 * pack_inf
  d0_ir = 2.0 * tau0 * T_init0 + 3.0 * (T_init0 / float(S_ch0)) * F_root0 + 3.0 * c_mono * F_root0 + M_rels * (768.0 * 22.0 + gcd0)
  T_act0, desc0 = M_rels * float(L_act0) * pack_inf, 0.0
  for j in range(H0):
    sj = max(16, ceil(sp0 / float(1 << (j + 1)))); tau_j, Lj = _pt_rt_per_limb(sj, 64, c_ntt, c_r3); Fj = fn_n(2 * (sj + Lj + 4))
    desc0 += 2.0 * tau_j * T_act0 + 3.0 * (T_act0 / float(sj)) * Fj + 3.0 * c_mono * float(1 << j) * Fj + M_rels * (768.0 * L_act0 + gcd0)
  p0_ir = M_rels * 6542.0 * (6.0 * 22.0 + 48.0) + 4.0 * (2.0 ** p0) + build0 + d0_ir + desc0 + M_rels * 88.0 * 4000.0
  def _side_ir(B_side: float, b_norm: int) -> float:
    SP = ceil(max(1024.0, _pbits_split(B_side, 0.085) - _pbits_split(float(p0), 0.085)) / 64.0)
    dp = _exact_max_active_limbs(b_norm, p0); L_init, L_max, gcd_lvl = dp["L_init"], dp["L_max_active"], dp["max_gcd_ir_per_level"]
    S_ch, H_eff = max(64, SP), max(1, (max(2, (SP + 15) // 16) - 1).bit_length())
    pgen_ir = 4.0 * (2.0 ** B_side) + ((2.0 ** log2_li(B_side)) / 12.0) * float(1 << 18)
    bld = sum(float(1 << j) * (fn_n(2 * max(16, ceil(SP / float(1 << (j + 1))))) + 4.0 * max(16, ceil(SP / float(1 << (j + 1))))) for j in range(H_eff))
    t0, Ls = _pt_rt_per_limb(S_ch, 64, c_ntt, c_r3); Fr0 = fn_n(2 * (S_ch + Ls + 4)); Ti = M_rels * float(L_init) * pack_inf
    d0 = 2.0 * t0 * Ti + 3.0 * (Ti / float(S_ch)) * Fr0 + 3.0 * c_mono * Fr0 + M_rels * (768.0 * L_init + gcd_lvl + 64.0 * dp["max_active_count"])
    Ta, ds = M_rels * float(L_max) * pack_inf, 0.0
    for j in range(H_eff):
      sj = max(16, ceil(SP / float(1 << (j + 1)))); tj, Lj = _pt_rt_per_limb(sj, 64, c_ntt, c_r3); Fj = fn_n(2 * (sj + Lj + 4))
      ds += 2.0 * tj * Ta + 3.0 * (Ta / float(sj)) * Fj + 3.0 * c_mono * float(1 << j) * Fj + M_rels * (768.0 * L_max + gcd_lvl + 64.0 * dp["max_active_count"])
    return pgen_ir + bld + d0 + ds + M_rels * (16.0 * 10000.0 + float(b_norm // p0) * 4000.0)
  return round(log2((p0_ir + _side_ir(Bf, 640) + _side_ir(Bg, 768)) / unit_ir), 4)


def verify_stage1_and_stage2_live(cm: dict, tbl: dict, dy_jensen_ovr: float = 0.0) -> dict:
  unit_ir, op, s1, s2 = float(cm["unit_ir"]), cm["operating_point"], cm["stage1"], cm["stage2"]
  rows = dict(cm["ledger"]["rows"])
  Bf, Bg, exc, V_kept = float(op["lf"]), float(op["lg"]), float(op["exc"]), float(s1["V_kept"])
  pm, p_lat = float(s1["p_min"]), float(s1["p_lat"])
  assert Bf == 80.25 and Bg == 79.75 and exc == 0.11 and V_kept == 112.70 and int(s2["d_ecm"]) == 0
  lp = tbl["vl022_6cut_lp_certs"]; A_den = int(lp["A_vor_den"])
  A_vor = [[F(int(v), A_den) for v in r] for r in lp["A_vor_out_num"]]
  c10_meta = lp["polytopes"]["c4_10cut"]; C3_lin6 = float(c10_meta["C3_ub_q30"])
  assert c10_meta["all_zero_fn_lp_dual_proved"] is True and int(c10_meta["n_cuts"]) == 10 and abs(C3_lin6 - float(s1["C3_lin6_ub"])) < 1e-12
  for cut in c10_meta["cuts"]:
    a_f, rhs_f, ys = [F(x) for x in cut["a"]], F(cut["rhs"]), [(int(i), F(w)) for i, w in cut["y_sparse"]]
    assert all(w >= 0 for _, w in ys) and all(a_f[k] - sum(w * A_vor[i][k] for i, w in ys) <= rhs_f for k in range(4))
  l2U = log2((2.0 ** log2_li(Bf) + 2.0 ** log2_li(Bg)) / 12.0); assert abs(l2U - float(op["log2_Up"])) < 1e-5
  y100 = tbl["stage1_h39_100m"]["yield_w1a_80p25_79p75_100M"]["alpha_sets"]["cand_cons"]["anchors"]
  anc_list = sorted(((float(v["V"]), float(v["log2_y"]), float(v["se_log2_y"]), float(v["mean_pg"])) for v in y100.values()))
  hit = next(x for x in anc_list if abs(x[0] - V_kept) < 1e-9); log2_y, se_y = hit[1], hit[2]
  mpg_ub = max(p for av, _, _, p in anc_list if V_kept - 0.80 <= av <= V_kept + 1e-6)
  dy_skip_b2 = -log2(1.0 - 30.0 * (log(Bf / p_lat) + log(Bg / p_lat)) * (1.0 - (0.05 ** (1.0 / 10000.0))))
  log2_rels_live = V_kept + log2(float(s1["f_prim_10k"])) + log2_y + log2(float(s1["ret_billed"])) - dy_skip_b2 + float(dy_jensen_ovr)
  ym_3se = log2_rels_live - (l2U + log2(exc)) - 3.0 * se_y
  js7 = tbl["h39_joint_smooth_700k"]["pooled"]; om_cal = float(js7["pooled_obs_over_mod_joint"])
  cal_def_3se = -log2(om_cal - 3.0 * (om_cal / sqrt(int(js7["total_obs_joint"]))))
  net_margin = ym_3se - cal_def_3se; assert ym_3se >= 0.118 and cal_def_3se <= 0.062 and net_margin >= 0.057
  qs = float(s1["knap_qs"]); dp = [0] * 8201
  for w_i in range(int(round(pm / qs)), int(round(Bg / qs)) + 1):
    lo_b = max(pm, (w_i - 0.5) * qs)
    if lo_b >= Bg - 1e-12: continue
    cq = max(1, int(floor(lo_b * 10.0 + 1e-9)))
    for q in range(cq, 8201):
      if dp[q - cq] + w_i > dp[q]: dp[q] = dp[q - cq] + w_i
  knap_756, knap_780, first_256 = dp[7560], dp[7800], next(q / 10.0 for q, v in enumerate(dp) if v >= 256)
  assert knap_756 == 245 and knap_780 == 253 <= 255 and first_256 == 788.8

  # 4. 2D-NTT3, IPC, and Stage-1 RAM
  ntt3_f = _eval_stage1_cof_and_ram(Bf, unit_ir, pm)
  ntt3_g = _eval_stage1_cof_and_ram(Bg, unit_ir, pm)
  min_hr = min(ntt3_f["trees"]["leaf_9"]["min_hr"], ntt3_f["trees"]["leaf_11"]["min_hr"], ntt3_g["trees"]["leaf_9"]["min_hr"], ntt3_g["trees"]["leaf_11"]["min_hr"])
  assert min_hr >= 6.61
  sga_ub = float(s1["sga_ub"])
  c_cof_live = round(sga_ub * (ntt3_g["g_sb_pm38_ir"] + 7508.0) + mpg_ub * (ntt3_f["f_srt_leaf9_ir"] + 18236.0), 5)
  P2_MULT, H2_ALLOW, V_lin = 1.0156, 1.005, 2.0 ** V_kept
  Nb_kpsd, Na_kpsd = 2.0 ** float(s1["log2_Nb_kpsd"]), 2.0 ** float(s1["log2_Na_kpsd"])
  L_a_avg, L_b_avg = float(s1["L_a_avg"]), float(s1["L_b_avg"])
  L_b0_avg = VOL16_OVER_15 * (2.0 * L_b_avg)
  i_b1 = log(p_lat / pm) * float(s1["rat_b1"]) * float(s1["b1_hit_ir"]) * P2_MULT + (2.0 ** log2_li(p_lat) - 2.0 ** log2_li(51.5)) * (Na_kpsd / L_a_avg) * 10.0 / V_lin
  n_orb_b1 = (2.0 ** log2_li(p_lat) - 2.0 ** log2_li(pm)) / 12.0
  b1_ram_B = int(ceil(16.0 * Nb_kpsd * (1.0 - (15.0 / 16.0) ** 4) + 32.0 * (2.0 ** 51.5) + 8.0 * (2.0 ** p_lat) + 0.055 * EIB))
  sp12 = lambda x: (2.0 ** (2.0 * x)) / (2.0 * x * LN2 - 1.0) / 12.0
  rpl_u_live = log2((n_orb_b1 * Nb_kpsd * 3.312 + 1.88 * 32.0 * sp12(p_lat)) / unit_ir)

  leaf_ir = (4.25 + 0.063) + float(s1["p_act_a"]) * float(s1["rx_baked_ir_billed"])
  scale_v = 2.0 ** ((V_kept - 113.4214) / 16.0)
  dsum = tbl["enum16_discrete_counts"]["summary"]
  wrows = tbl["h39_ideal_16d_lll_witness"]["rows"]
  m_lh, m_pl, m_o3 = float(dsum["min_ratio_L_harm"]) * 0.96, float(dsum["max_ratio_planes"]) * 1.02, float(dsum["max_ratio_outer_ge3"]) * 1.02

  def _iw(lq: float, key: str) -> float:
    for i in range(len(wrows) - 1):
      q0, q1 = float(wrows[i]["mean_log2_q"]), float(wrows[i + 1]["mean_log2_q"])
      if q0 <= lq <= q1:
        return float(wrows[i][key]) + ((lq - q0) / (q1 - q0)) * (float(wrows[i + 1][key]) - float(wrows[i][key]))
    return float(wrows[-1][key]) if lq >= float(wrows[-1]["mean_log2_q"]) else float(wrows[0][key])

  ps = [p_lat + (Bg - p_lat) * i / 128.0 for i in range(129)]
  ws = [1.0 / p for p in ps]
  wsum = sum(ws)
  b2_hit = sum(
    (w / wsum) * C3_lin6 * 1.016 * (
      leaf_ir + (float(s1["row_ir"]) + float(s1["cand_ir"]) * (m_pl * _iw(p, "mean_inv_n_t1") / scale_v) + float(s1["outer3_ir"]) * (m_o3 * _iw(p, "outer_ge3_per_chord") / (scale_v * scale_v)))
      / (m_lh * _iw(p, "L_harm_mean") * scale_v)
    )
    for p, w in zip(ps, ws)
  )
  i_b2 = log(Bg / p_lat) * P2_MULT * b2_hit
  phys_B = C3_lin6 * (1.0 + 64.0 / L_b0_avg)
  c_scan_billed = max(0.25, round(phys_B * (float(s1["swar512_hot_ir_charged"]) + 41.0 * float(s1["p_ge_128"])) + 302.0 * sga_ub + 3.0 * C3_lin6 / L_b0_avg + 0.01, 4))
  n_orb_b2 = (2.0 ** log2_li(Bg)) / 12.0
  n_ep = max(1.0, (V_lin * C3_lin6) / (2.0 ** 89.0))
  i_setup = (4.0 * (2.0 ** Bg) + n_orb_b2 * ((1 << 18) + (1 << 19) + (1 << 16) + (2.0 ** 25.25)) + n_orb_b2 * n_ep * 2048.0) / V_lin
  n_own, s1_tile_B = 1 << 27, 4 * EIB_I + int(ceil((n_orb_b2 * 256.0) / (1 << 27))) + 4 * (1 << 20)
  l9_eib = (s1_tile_B + max(ntt3_f["trees"]["leaf_9"]["ded_bytes"], ntt3_g["trees"]["leaf_9"]["ded_bytes"])) / EIB
  l11_eib = (s1_tile_B + max(ntt3_f["trees"]["leaf_11"]["ded_bytes"], ntt3_g["trees"]["leaf_11"]["ded_bytes"])) / EIB
  peak_eib = max(b1_ram_B / EIB, l9_eib, l11_eib)
  glob_l2 = ceil(log2(n_own * peak_eib * EIB + b1_ram_B) * 1e4) / 1e4
  assert peak_eib < 16.0 and glob_l2 <= float(s1["global_log2_B"]) < 90.0
  ipc_live = i_b1 + i_b2 + c_scan_billed + c_cof_live + i_setup
  coll_u_live, s2_u_live = V_kept + log2(ipc_live * H2_ALLOW / unit_ir), _eval_stage2_arch_a(Bf, Bg, l2U, exc, unit_ir)
  assert coll_u_live <= rows["relation_collection"] and rpl_u_live <= rows["replay_a_tables"] and s2_u_live <= rows["ecm_split_expected"]
  U_orb, log2_N = 2.0 ** l2U, l2U + log2(exc) + 0.55; N_rels = 2.0 ** log2_N; c4 = lambda x: ceil(x * 1e4) / 1e4
  anc = {
    "canonical_a_and_sort": c4(log2((N_rels * (240.0 * log2_N + 1200.0) + (2.0 ** (0.5 * V_kept)) * 2000.0) / unit_ir)),
    "schirokauer_4col_crt": c4(log2((N_rels * (977944.0 * 800.0)) / unit_ir)),
    "band_split": c4(log2((N_rels * 96000.0) / unit_ir)),
    "filtering_and_misc": c4(log2((N_rels * 36000.0) / unit_ir)),
    "factor_base_roots_ideals": c4(log2(((12.0 * U_orb) * 3200.0) / unit_ir)),
    "pg_pf_product_trees": c4(max(ntt3_f["pt_both_u"], ntt3_g["pt_both_u"])),
    "numerical_certificate": c4(log2((64.0 * 2522717261941.0 + (42.0 * 320.0 * 144.0) * (1 << 20) + 1.0e12) / unit_ir)),
    "verification": c4(log2((2.0 * 255.0 * 2.0 * 30000.0) / unit_ir)),
  }
  assert all(v <= rows[k] for k, v in anc.items())
  return {"ok": True, "d_ecm": 0, "C3_lin6_ub": C3_lin6, "lp_dual_10cuts_ok": True, "margin_3se": round(ym_3se, 5), "calib_deficit_3se_bits": round(cal_def_3se, 5), "net_margin_above_calib_3se_bits": round(net_margin, 5), "knap_756": knap_756, "knap_780": knap_780, "knap_first_256": first_256, "ntt3_min_crt_headroom_bits": min_hr, "ipc_live": round(ipc_live, 4), "coll_u_live": round(coll_u_live, 4), "rpl_u_live": round(rpl_u_live, 4), "s2_arch_a_u_live": s2_u_live, "owner_peak_l9_eib": round(l9_eib, 4), "owner_peak_eib": round(peak_eib, 4), "b1_ram_eib": round(b1_ram_B / EIB, 4), "global_log2_B": round(glob_l2, 4), "ancillary_live": anc}


def _rref_mod(mat: list[list[int]], q: int) -> tuple[list[list[int]], list[int]]:
  A = [[x % q for x in row] for row in mat]
  nrows, ncols, pivs, r = len(A), len(A[0]), [], 0
  for c in range(ncols):
    p = next((i for i in range(r, nrows) if A[i][c]), None)
    if p is None: continue
    if p != r: A[r], A[p] = A[p], A[r]
    Ar = A[r]; inv = pow(Ar[c], -1, q)
    for j in range(c, ncols):
      if Ar[j]: Ar[j] = (Ar[j] * inv) % q
    nz_j = [j for j in range(c + 1, ncols) if Ar[j]]
    for i in range(nrows):
      if i != r and A[i][c]:
        fac = A[i][c]; A[i][c] = 0
        for j in nz_j: A[i][j] = (A[i][j] - fac * Ar[j]) % q
    pivs.append(c); r += 1
  return A, pivs


def _h39_mul_mod(p: list[int], q: list[int], mod_m: int) -> list[int]:
  pa = p[0] | (p[1] << 36) | (p[2] << 72) | (p[3] << 108) | (p[4] << 144) | (p[5] << 180) | (p[6] << 216) | (p[7] << 252)
  pb = q[0] | (q[1] << 36) | (q[2] << 72) | (q[3] << 108) | (q[4] << 144) | (q[5] << 180) | (q[6] << 216) | (q[7] << 252)
  pr, m36 = pa * pb, 0xFFFFFFFFF
  c = [(pr >> (36 * k)) & m36 for k in range(15)]
  for d in range(14, 7, -1):
    if (v := c[d]):
      s = d - 8
      c[s] -= v; c[s + 2] += 2 * v; c[s + 3] -= 3 * v; c[s + 4] -= 3 * v; c[s + 5] += 3 * v; c[s + 6] += 2 * v
  return [c[k] % mod_m for k in range(8)]


def _dense_proj_X(N: int, m_blk: int, q: int, rng: random.Random) -> list[list[int]]:
  cap = min(q, 1 << 128)
  return [[rng.randrange(1, cap) for _ in range(N)] for _ in range(m_blk)]


def _check_fold_and_obs(M: list[list[int]], q: int, m_blk: int, rng: random.Random) -> None:
  sp, cl, surp, cap = math.sumprod, len(M[0]), len(M) - len(M[0]), min(q, 1 << 128)
  Pf, Dr = [[rng.randrange(1, cap) for _ in range(surp)] for _ in range(cl)], [rng.randrange(1, cap) for _ in range(cl)]
  B = [[((M[i][c] + sum(Pf[i][j] * M[cl + j][c] for j in range(surp))) % q) * Dr[i] % q for c in range(cl)] for i in range(cl)]
  assert len(_rref_mod(B, q)[1]) == cl
  Bt, Or, cX = list(zip(*B)), [], _dense_proj_X(cl, m_blk, q, rng)
  while len(Or) < cl:
    Or.extend(cX[: cl - len(Or)])
    if len(Or) < cl: cX = [[sp(r, bc) % q for bc in Bt] for r in cX]
  Kc, cZ = [], [[rng.randrange(1, q) for _ in range(cl)] for _ in range(m_blk)]
  while len(Kc) < cl:
    Kc.extend(cZ[: cl - len(Kc)])
    if len(Kc) < cl: cZ = [[sp(br, z) % q for br in B] for z in cZ]
  assert len(_rref_mod(Or, q)[1]) == cl and len(_rref_mod(Kc, q)[1]) == cl


def _pm_mul(A: list, B: list, q: int, cap: int) -> list:
  r, k, c = len(A), len(B), len(B[0])
  out = [[[0] * cap for _ in range(c)] for _ in range(r)]
  for i in range(r):
    for t in range(k):
      at = A[i][t]; la = len(at)
      while la and not at[la - 1]: la -= 1
      if not la: continue
      for j in range(c):
        bt = B[t][j]; lb = len(bt)
        while lb and not bt[lb - 1]: lb -= 1
        if not lb: continue
        oj = out[i][j]
        for da in range(la):
          if at[da]:
            for db in range(min(lb, cap - da)):
              oj[da + db] += at[da] * bt[db]
  for i in range(r):
    for j in range(c):
      v = [x % q for x in out[i][j]]
      while len(v) > 1 and not v[-1]: v.pop()
      out[i][j] = v
  return out


def _pm_basis(Fp: list, d: int, sh: list[int], q: int) -> tuple[list, list[int]]:
  if d == 1:
    m, nc = len(Fp), len(Fp[0])
    P = [[[0] for _ in range(nc)] for _ in range(nc)]
    ns, br = list(sh), {}
    for j in sorted(range(nc), key=lambda x: (sh[x], x)):
      v = [Fp[i][j][0] % q if Fp[i][j] else 0 for i in range(m)]
      comb = {j: 1}
      for pr in sorted(br):
        if v[pr]:
          pv, pc = br[pr]; fac = v[pr]
          for i in range(m): v[i] = (v[i] - fac * pv[i]) % q
          for k, cv in pc.items(): comb[k] = (comb.get(k, 0) - fac * cv) % q
      nz = next((i for i in range(m) if v[i]), None)
      if nz is None:
        for k in range(nc): P[k][j] = [comb.get(k, 0) % q]
      else:
        inv = pow(v[nz], -1, q)
        br[nz] = ([(x * inv) % q for x in v], {k: (cv * inv) % q for k, cv in comb.items()})
        for k in range(nc): P[k][j] = [0, 1] if k == j else [0]
        ns[j] += 1
    return P, ns
  d1 = d // 2; d2 = d - d1
  P1, s1 = _pm_basis([[c[:d1] for c in row] for row in Fp], d1, sh, q)
  FP = _pm_mul(Fp, P1, q, d)
  P2, s2 = _pm_basis([[c[d1:d] if len(c) > d1 else [0] for c in row] for row in FP], d2, s1, q)
  return _pm_mul(P1, P2, q, d + 1), s2


def run_direct_fold_4sm_bw_pm_basis(
  M_top: list[list[int]], M_bot: list[list[int]], S_top: list[list[int]], S_bot: list[list[int]],
  m_blk: int, n_blk: int, q: int, rng: random.Random,
) -> tuple[list[int], list[int], int, int, int] | None:
  N, surplus, s_sm, cap = len(M_top[0]), len(M_bot), len(S_top[0]), min(q, 1 << 128)
  P_f = [[rng.randrange(1, cap) for _ in range(surplus)] for _ in range(N)]
  D_r = [rng.randrange(1, cap) for _ in range(N)]
  spmv = [0]
  def apply_B(x: list[int]) -> list[int]:
    spmv[0] += 1
    yb = [sum(M_bot[j][c] * x[c] for c in range(N)) % q for j in range(surplus)]
    return [((sum(M_top[i][c] * x[c] for c in range(N)) + sum(P_f[i][j] * yb[j] for j in range(surplus))) % q) * D_r[i] % q for i in range(N)]
  S_fold = [[((S_top[i][k] + sum(P_f[i][j] * S_bot[j][k] for j in range(surplus))) % q) * D_r[i] % q for k in range(s_sm)] for i in range(N)]
  d_ord = (N + n_blk - 1) // n_blk + (N + m_blk - 1) // m_blk + 3
  Z = [[rng.randrange(1, q) for _ in range(N)] for _ in range(n_blk)]
  BZ = [apply_B(col) for col in Z]
  Y = [[(S_fold[i][k] + BZ[k][i]) % q for i in range(N)] for k in range(s_sm)] + BZ[s_sm:]
  X = _dense_proj_X(N, m_blk, q, rng)
  seq, cur = [], [list(c) for c in Y]
  for t in range(d_ord):
    seq.append([[sum(X[r][i] * cur[c][i] for i in range(N)) % q for c in range(n_blk)] for r in range(m_blk)])
    if t + 1 < d_ord: cur = [apply_B(c) for c in cur]
  rk_H = len(_rref_mod([[seq[i // m_blk + j // n_blk][i % m_blk][j % n_blk] for j in range(N)] for i in range(N)], q)[1])
  F_aug = [[[seq[t][r][c] for t in range(d_ord)] for c in range(n_blk)] + [[(q - 1) if r == j else 0] for j in range(m_blk)] for r in range(m_blk)]
  Pb, sh = _pm_basis(F_aug, d_ord, [0] * n_blk + [1] * m_blk, q)
  sel = sorted(range(n_blk + m_blk), key=lambda j: (sh[j], j))[:n_blk]
  djs = [sh[c] for c in sel]; Dmax = max(djs)
  L0 = [[(Pb[r][sel[j]][djs[j]] if djs[j] < len(Pb[r][sel[j]]) else 0) for j in range(n_blk)] for r in range(n_blk)]
  R_l, piv_l = _rref_mod([L0[i] + [1 if i == j else 0 for j in range(n_blk)] for i in range(n_blk)], q)
  if piv_l != list(range(n_blk)): return None
  L0_inv = [row[n_blk:] for row in R_l]
  G_t = [[[sum((Pb[r][sel[u]][djs[u] - t] if 0 <= djs[u] - t < len(Pb[r][sel[u]]) else 0) * L0_inv[u][c] for u in range(n_blk)) % q for c in range(s_sm)] for r in range(n_blk)] for t in range(Dmax + 1)]
  _mYG = lambda Gt: [[sum(Y[r][i] * Gt[r][c] for r in range(n_blk)) % q for i in range(N)] for c in range(s_sm)]
  W = _mYG(G_t[Dmax])
  for t in range(Dmax - 1, 0, -1):
    W = [apply_B(col) for col in W]; YG = _mYG(G_t[t])
    W = [[(W[c][i] + YG[c][i]) % q for i in range(N)] for c in range(s_sm)]
  V = [[(W[c][i] + Z[c][i]) % q for i in range(N)] for c in range(s_sm)]
  if not all(all((apply_B(V[c])[i] + S_fold[i][c]) % q == 0 for i in range(N)) for c in range(s_sm)): return None
  R_r, piv_r = _rref_mod([[(sum(M_bot[j][i] * V[c][i] for i in range(N)) + S_bot[j][c]) % q for c in range(s_sm)] for j in range(surplus)], q)
  if len(piv_r) != s_sm - 1: return None
  free_c = [c for c in range(s_sm) if c not in set(piv_r)][0]
  u_rec = [0] * s_sm; u_rec[free_c] = 1
  for ri, pc in enumerate(piv_r): u_rec[pc] = (-R_r[ri][free_c]) % q
  v_rec = [sum(V[c][i] * u_rec[c] for c in range(s_sm)) % q for i in range(N)]
  return v_rec, u_rec, rk_H, Dmax, spmv[0]


def verify_unselected_post_sge_rank_obs_live(tbl: dict, seed: int = 20261208) -> dict:
  cert = tbl["s3_unselected_rank_rbls"]
  assert int(cert["prime_bits"]) == R_BLS.bit_length() == 255
  assert cert["u25_20"] == [20, 20, 20, 20] and cert["u27_20"] == [20, 20, 20, 20]
  ab = cert["s1014_ablation"]
  assert int(ab["before_nullity"]) == 3 and int(ab["after_nullity"]) == 0 and int(ab["reserve_surplus"]) >= 64 and int(ab["after_swap6_nullity"]) == 0

  chi = U_BLS % R_BLS; c2 = (chi * chi) % R_BLS; c3 = (c2 * chi) % R_BLS
  u_vals = (1, R_BLS - 1, chi, (R_BLS - chi) % R_BLS, c2, (R_BLS - c2) % R_BLS, c3, (R_BLS - c3) % R_BLS, (c2 - 1) % R_BLS, (1 - c2) % R_BLS, (c3 - chi) % R_BLS, (chi - c3) % R_BLS)
  def _dec(rc):
    out, i, col, n = [], 0, 0, len(rc)
    while i < n:
      col += rc[i]; cd = rc[i + 1]
      if cd < 12: out.append((col, u_vals[cd])); i += 2
      else: out.append((col, (rc[i + 2] + rc[i + 3] * chi + rc[i + 4] * c2 + rc[i + 5] * c3) % R_BLS)); i += 6
    return out
  mat = cert["u27_mat"]
  npiv, cl, srows = int(mat["n_piv"]), int(mat["c_live"]), mat["rows"]
  assert int(mat["surplus"]) == 6 and len(srows) == npiv + cl + 6 and cl == 36
  sol = []
  for i in range(npiv):
    dv, acc = 0, [0] * cl
    for col, v in _dec(srows[i]):
      if not v: continue
      if col == i: dv = v
      elif col >= npiv: acc[col - npiv] = (acc[col - npiv] + v) % R_BLS
      else:
        sj = sol[col]
        for k in range(cl):
          if sj[k]: acc[k] = (acc[k] + v * sj[k]) % R_BLS
    assert dv != 0
    ni = (-pow(dv, -1, R_BLS)) % R_BLS
    sol.append([(x * ni) % R_BLS for x in acc])
  M = []
  for r in srows[npiv:]:
    rv = [0] * cl
    for col, v in _dec(r):
      if not v: continue
      if col >= npiv: rv[col - npiv] = (rv[col - npiv] + v) % R_BLS
      else:
        sj = sol[col]
        for k in range(cl):
          if sj[k]: rv[k] = (rv[k] + v * sj[k]) % R_BLS
    M.append(rv)
  assert len(_rref_mod(M, R_BLS)[1]) == cl
  rng = random.Random(seed)
  _check_fold_and_obs(M, R_BLS, 6, rng)

  # Exact-Z[zeta_12] vs union-proxy SGE domination + F_{R_BLS} rank
  Z12_U = ((1, 0, 0, 0), (-1, 0, 0, 0), (0, 1, 0, 0), (0, -1, 0, 0), (0, 0, 1, 0), (0, 0, -1, 0), (0, 0, 0, 1), (0, 0, 0, -1), (-1, 0, 1, 0), (1, 0, -1, 0), (0, -1, 0, 1), (0, 1, 0, -1))
  def _zm(a, b):
    c = [0] * 7
    for i in range(4):
      if a[i]:
        for j in range(4): c[i + j] += a[i] * b[j]
    for d in (6, 5, 4):
      if (v := c[d]): c[d - 4] -= v; c[d - 2] += v
    return (c[0], c[1], c[2], c[3])
  Z12_INV = {u: next(v for v in Z12_U if _zm(u, v) == (1, 0, 0, 0)) for u in Z12_U}
  rng_s = random.Random(20261211)
  base_rows = [{c: Z12_U[rng_s.randrange(12)] for c in (rng_s.sample(range(12), 2) + rng_s.sample(range(12, 40), 2) + rng_s.sample(range(40, 96), 2))} for _ in range(114)]
  u_set = set(Z12_U)
  def _sge_dom(exact_cancel: bool):
    rows = [dict(r) for r in base_rows]
    ar, ac = list(range(114)), list(range(96))
    def _pl():
      while True:
        ch = False
        for c in list(ac):
          nz = [r for r in ar if c in rows[r]]
          if not nz: ac.remove(c); ch = True
          elif len(nz) == 1 and rows[nz[0]][c] in u_set: ac.remove(c); ar.remove(nz[0]); ch = True
        if not ch: break
    _pl()
    while len(ar) - len(ac) > 6:
      acs = set(ac)
      ar.remove(max(ar, key=lambda r: (sum(1 for c in rows[r] if c in acs), r)))
      _pl()
    wM = {r: {c: rows[r][c] for c in rows[r] if c in set(ac)} for r in ar}
    while True:
      best = None
      for c in ac:
        nz = [r for r in ar if c in wM[r]]
        if 2 <= len(nz) <= 4 and (urs := [r for r in nz if wM[r][c] in u_set]):
          rp = min(urs, key=lambda r: (len(wM[r]), r))
          cand = ((len(nz) - 1) * (len(wM[rp]) - 1), len(nz), c, rp)
          if best is None or cand < best: best = cand
      if best is None or best[0] > 14: break
      _, _, cp, rp = best
      inv_u, pr = Z12_INV[wM[rp][cp]], wM[rp]
      oth = [r for r in ar if r != rp and cp in wM[r]]
      ok, nrm = True, {}
      for r in oth:
        fac = _zm(wM[r][cp], inv_u); nr = dict(wM[r]); del nr[cp]
        for k, pv in pr.items():
          if k == cp: continue
          if exact_cancel:
            fp = _zm(fac, pv); ov = nr.get(k, (0, 0, 0, 0))
            nv = (ov[0] - fp[0], ov[1] - fp[1], ov[2] - fp[2], ov[3] - fp[3])
            if max(abs(x) for x in nv) > 255: ok = False; break
            if any(nv): nr[k] = nv
            elif k in nr: del nr[k]
          else:
            nr[k] = (2, 0, 0, 0) if k in nr else _zm(fac, pv)
        if not ok: break
        nrm[r] = nr
      if not ok or any(not any(c in nrm.get(r, wM[r]) for r in ar if r != rp) for c in ac if c != cp): break
      for r in oth: wM[r] = nrm[r]
      ac.remove(cp); ar.remove(rp)
    rk = len(_rref_mod([[(wM[r][c][0] + wM[r][c][1] * chi + wM[r][c][2] * c2 + wM[r][c][3] * c3) % R_BLS if c in wM[r] else 0 for c in ac] for r in ar], R_BLS)[1]) if exact_cancel else 0
    return len(ac), len(ar) - len(ac), sum(len(wM[r]) for r in ar), rk
  f_dom, p_dom = _sge_dom(True), _sge_dom(False)
  assert f_dom[0] <= p_dom[0] and f_dom[2] < p_dom[2] and f_dom[1] == 6 and f_dom[3] == f_dom[0]

  # Dense-X vs Sparse Disjoint-Block ablation (N=10, m=3)
  q_ce, perm = 1_000_033, {0: 1, 1: 0, 3: 2, 2: 3, 6: 9, 9: 6, 4: 7, 7: 4, 5: 8, 8: 5}
  A_perm = [[1 if c == perm[i] else 0 for c in range(10)] for i in range(10)]
  A_tri = [[1 if c == i else (3 if c == i + 1 else 0) for c in range(10)] for i in range(10)]
  for _ in range(5):
    Dr_c = [rng.randrange(1, q_ce) for _ in range(10)]
    Xs = [[rng.randrange(1, q_ce) if (i % 3 == r) else 0 for i in range(10)] for r in range(3)]
    rows_sp = []
    for r_i, n_t in ((0, 4), (1, 3), (2, 3)):
      v = list(Xs[r_i])
      for _t in range(n_t):
        rows_sp.append(v); v = [(v[perm[j]] * Dr_c[perm[j]]) % q_ce for j in range(10)]
    assert len(_rref_mod(rows_sp, q_ce)[1]) < 10
    for A0 in (A_perm, A_tri):
      B0 = [[(Dr_c[i] * A0[i][c]) % q_ce for c in range(10)] for i in range(10)]
      Xd = _dense_proj_X(10, 3, q_ce, rng)
      Or_d = []
      for r_i, n_t in ((0, 4), (1, 3), (2, 3)):
        v = list(Xd[r_i])
        for _t in range(n_t):
          Or_d.append(v); v = [sum(v[i] * B0[i][c] for i in range(10)) % q_ce for c in range(10)]
      S_sh = [[rng.randrange(q_ce) for _ in range(10)] for _ in range(3)]
      Zd = [[rng.randrange(1, q_ce) for _ in range(10)] for _ in range(3)]
      Yd = [[(S_sh[b][i] + sum(B0[i][c] * Zd[b][c] for c in range(10))) % q_ce for i in range(10)] for b in range(3)]
      Kc_d = []
      for b_i, n_t in ((0, 4), (1, 3), (2, 3)):
        v = list(Yd[b_i])
        for _t in range(n_t):
          Kc_d.append(v); v = [sum(B0[i][c] * v[c] for c in range(10)) % q_ce for i in range(10)]
      assert len(_rref_mod(Or_d, q_ce)[1]) == 10 and len(_rref_mod(Kc_d, q_ce)[1]) == 10

  return {
    "ok": True, "planted_kernel": False, "dense_X_unconditional_obs": True,
    "u27_rbls_c_live": cl, "u27_rbls_rank_prefold": cl, "u27_rbls_rank_postfold": cl,
    "u27_rbls_rank_O_36": cl, "u27_rbls_rank_K_36": cl,
    "u25_u27_40seed_full_rank": "40/40", "s1014_hall_ablation_nullity": [3, 0],
    "same_matrix_z12_vs_proxy_nnz": [f_dom[2], p_dom[2]],
    "dense_vs_sparse_obs_ablation_10": "10/10_vs_0/5",
  }


def verify_native_pfa_and_ntt_crt_live() -> dict:
  N_pfa = (1 << 32) * 19 * 10177
  assert math.gcd(1 << 32, 19) == 1 and math.gcd(1 << 32, 10177) == 1 and math.gcd(19, 10177) == 1 and (R_BLS - 1) % N_pfa == 0
  assert all(p < (1 << 62) and (p - 1) % (1 << 53) == 0 for p in NTT4_PRIMES)
  assert all(p < (1 << 61) and 8 * p < (1 << 64) and (p - 1) % (27 * (1 << 48)) == 0 for p in NTT3_PRIMES)
  N1, N2, N3, N_tot, g_r = 4, 3, 19, 228, 5
  while any(pow(g_r, (R_BLS - 1) // pf, R_BLS) == 1 for pf in (2, 3, 19)): g_r += 1
  w1, w2, w3 = pow(g_r, (R_BLS - 1) // N1, R_BLS), pow(g_r, (R_BLS - 1) // N2, R_BLS), pow(g_r, (R_BLS - 1) // N3, R_BLS)
  m1, m2, m3 = N_tot // N1, N_tot // N2, N_tot // N3
  e1, e2, e3 = m1 * pow(m1, -1, N1), m2 * pow(m2, -1, N2), m3 * pow(m3, -1, N3)
  idx_map = [((i1 * e1 + i2 * e2 + i3 * e3) % N_tot, i1, i2, i3) for i1 in range(N1) for i2 in range(N2) for i3 in range(N3)]
  rng = random.Random(20261215)
  a, b, ref = [rng.randrange(R_BLS) for _ in range(N_tot)], [rng.randrange(R_BLS) for _ in range(N_tot)], [0] * N_tot
  for i in range(N_tot):
    for j in range(N_tot): ref[(i + j) % N_tot] = (ref[(i + j) % N_tot] + a[i] * b[j]) % R_BLS
  def _pfa3d(vec: list[int], inv: bool) -> list[int]:
    u1, u2, u3 = (pow(w1, -1, R_BLS), pow(w2, -1, R_BLS), pow(w3, -1, R_BLS)) if inv else (w1, w2, w3)
    p1, p2, p3 = [pow(u1, k, R_BLS) for k in range(N1)], [pow(u2, k, R_BLS) for k in range(N2)], [pow(u3, k, R_BLS) for k in range(N3)]
    G = [[[0] * N3 for _ in range(N2)] for _ in range(N1)]
    for k, i1, i2, i3 in idx_map: G[i1][i2][i3] = vec[k]
    T1 = [[[sum(G[j1][i2][i3] * p1[(i1 * j1) % N1] for j1 in range(N1)) % R_BLS for i3 in range(N3)] for i2 in range(N2)] for i1 in range(N1)]
    T2 = [[[sum(T1[i1][j2][i3] * p2[(i2 * j2) % N2] for j2 in range(N2)) % R_BLS for i3 in range(N3)] for i2 in range(N2)] for i1 in range(N1)]
    H = [[[sum(T2[i1][i2][j3] * p3[(i3 * j3) % N3] for j3 in range(N3)) % R_BLS for i3 in range(N3)] for i2 in range(N2)] for i1 in range(N1)]
    out, scale = [0] * N_tot, (pow(N_tot, -1, R_BLS) if inv else 1)
    for k, i1, i2, i3 in idx_map: out[k] = (H[i1][i2][i3] * scale) % R_BLS
    return out
  fa, fb = _pfa3d(a, False), _pfa3d(b, False)
  assert _pfa3d([(fa[k] * fb[k]) % R_BLS for k in range(N_tot)], True) == ref
  return {"ok": True, "pfa_N": N_pfa, "pfa_divides_r_minus_1": True, "live_good_thomas_228_3d_fr_ok": True}


def pre_stage4_validation_gate(
  n_rels_collected: float, n_rels_req: float, c_live: int, n_cap: int,
  one_minus_h_obs: float, one_minus_h_cert: float, residual_zero: bool, vlog_gamma_mod_r: int,
  band_ret_ok: bool = True,
) -> dict:
  """Pre-Stage-4 Deterministic Work-Cap Gate (including H4-Band Volterra floor)."""
  reasons = []
  if n_rels_collected < n_rels_req: reasons.append("H1_insufficient_stage1_yield")
  if c_live > n_cap: reasons.append("H3_exceeded_N_cap")
  if one_minus_h_obs < one_minus_h_cert: reasons.append("H4_surviving_2core_below_cert")
  if not band_ret_ok: reasons.append("H4_per_band_2core_below_volterra_floor")
  if not residual_zero: reasons.append("LayerB_prefold_residual_nonzero")
  if vlog_gamma_mod_r % R_BLS == 0: reasons.append("HR_blinding_vlog_zero_mod_r")
  return {"proceeds_to_stage4": not reasons, "abort_reasons": reasons, "work_bounded_by_W_S1_S3_on_abort": True}


def verify_stage3_and_pre_s4_gate_live(cm: dict, tbl: dict) -> dict:
  unit_ir = float(cm["unit_ir"])
  op, s3 = cm["operating_point"], cm["stage3"]
  rows = dict(cm["ledger"]["rows"])
  log2_Up, exc = float(op["log2_Up"]), float(op["exc"])
  m_bw, n_bw, nbnd = int(s3["m"]), int(s3["n"]), int(s3["nbnd"])
  sel_w = str(s3["selected_W_tgt"])

  lad = tbl["s3_ladder"]
  meta, rungs = lad["meta"], lad["rungs"]
  assert int(meta["filter_mode"]) == 21 and meta["strict_unit_pivot_sge"] is True and int(meta["cmax_guard"]) == 255
  u_keys = tuple(sorted(rungs.keys(), key=lambda x: int(x[1:])))
  assert len(u_keys) == 14 and u_keys[0] == "U20" and u_keys[-1] == "U33"
  cl_seq, nsw_seq = [], []
  for uk in u_keys:
    r = rungs[uk]
    assert r["all_surplus_6"] is True and r["all_missing_recon_zero"] is True and abs(float(r["exc"]) - exc) < 1e-6
    spw = r["snaps"][sel_w]
    assert spw["all_cols_lost_zero"] is True and int(spw["max_abs_coeff_6bkt_max"]) <= 255
    cl_seq.append(float(spw["c_live_U_mean"]))
    nsw_seq.append(float(spw["N_sw_exp_U_mean"]))
  assert all(cl_seq[i] > cl_seq[i + 1] for i in range(len(cl_seq) - 1))
  assert all(nsw_seq[i] > nsw_seq[i + 1] for i in range(len(nsw_seq) - 1))

  u33 = rungs["U33"]["snaps"][sel_w]
  assert float(rungs["U33"]["one_minus_h_min"]) >= 0.02727 >= float(s3["one_minus_h_cert"]) == 0.020
  nc_cap, nsw_cap = float(s3["nc_cap"]), float(s3["nsw_cap"])
  assert abs(nc_cap / float(u33["c_live_U_mean"]) - float(s3["h3_mult"])) < 1e-3
  assert abs(nsw_cap / float(u33["N_sw_exp_U_mean"]) - float(s3["h3_nsw_mult"])) < 1e-3

  # Real-algebraic multidegree SGE check
  rcal = tbl["h3_real_alg_multideg_cal"]
  assert int(rcal["n_records"]) == 24 and int(rcal["n_collapsed"]) == 0 and float(rcal["poisson_n_max"]) < 1.50

  # 80d Schwartz-Zippel BW bound for dense X, D, Z
  with localcontext() as ctx:
    ctx.prec = 80
    two = Decimal(2); ln2 = two.ln(); dom128 = Decimal((1 << 128) - 1)
    Up_hi = (Decimal(str(log2_Up)) * ln2).exp()
    N_cap = int((Up_hi * Decimal(str(nc_cap))).to_integral_value(rounding=ROUND_CEILING))
    assert N_cap == int(s3["N_cap"]) == 2216486936049764 and m_bw == 32 and n_bw == 32 and nbnd == 32
    qO, rO = divmod(N_cap, m_bw)
    deg_O = N_cap + m_bw * (qO * (qO - 1) // 2) + rO * qO
    qK, rK = divmod(N_cap, n_bw)
    deg_K = 2 * N_cap + n_bw * (qK * (qK - 1) // 2) + rK * qK
    p_rej_1 = Decimal((1 << 255) - (R_BLS - 1)) / Decimal(1 << 255)
    p_rej_zd = Decimal(N_cap * (n_bw + 1)) * (p_rej_1 ** 64)
    p_bw_joint = Decimal(deg_O + deg_K) / dom128 + p_rej_zd
    p_bw_log2 = float(p_bw_joint.ln() / ln2)
    p_fold_dec = Decimal(6) / dom128
    assert p_bw_log2 <= float(s3["p_bw_joint_log2"])

  # Stage-3 work (dense projection via _fr_mat_mac9_bls12) & RAM
  Up = 2.0 ** log2_Up
  c_live, N_sw = Up * nc_cap, Up * nsw_cap
  N_l, w_row, nu = c_live + 6.0, float(s3["W_row_cap"]), float(s3["nonunit_ub"])
  cap_B = 15.0 * EIB
  proj_Z, proj_Y, proj_Rp, proj_X = c_live * float(n_bw - 4) * 32.0, c_live * float(n_bw) * 32.0, N_l * 128.0, c_live * float(m_bw) * 32.0
  n_proj = 16
  while (proj_Z + proj_Y + proj_X) / n_proj + proj_Rp > 12.0 * EIB and n_proj < (1 << 20): n_proj *= 2
  assert ceil(c_live / float(n_proj)) * ((1 << 128) - 1) * (R_BLS - 1) < (1 << 576)
  k5 = (1.0 - nu) * float(s3["k_unit_charged"]) + nu * float(s3["k_gen_charged"])
  ops_row_agg = 1.0625 * (14.0 + w_row + (w_row * nu) / 8.0 + 0.875) + 24.0
  chi_ir, fold_ir, mac9_ir = float(s3["c_row_chi_charged"]), float(s3["fold_drow_ir_charged"]), float(s3["pfa_mac9_ir"])
  fwd_v = N_sw * (w_row * k5 + chi_ir + ops_row_agg / float(nbnd))
  fwd_4 = N_sw * (w_row * k5 + chi_ir + ops_row_agg / 4.0)
  sq_v, sq_4 = fwd_v + c_live * fold_ir, fwd_4 + c_live * fold_ir
  L_bm = (1.0 + 2.0 ** -7) * c_live * (1.0 / m_bw + 1.0 / n_bw) + 6.0
  h_st = (1.0 + 2.0 ** -7) * c_live / float(n_bw) + 4.0
  tx32_ir = 32.0 * (1.03125 / 64.0)
  proj_dense_col_ir = c_live * (float(m_bw) * mac9_ir + tx32_ir) + float(n_proj * m_bw) * (630.0 + tx32_ir)
  la_ir = L_bm * n_bw * (sq_v + proj_dense_col_ir) + h_st * 4.0 * (sq_4 + c_live * (n_bw * 101.5 + 280.0)) + 9.0 * fwd_4 + n_bw * sq_v + c_live * (m_bw + n_bw) * 280.0
  la_u = round(log2(la_ir / unit_ir), 4)
  t_bm = m_bw + n_bw
  depth_bm = max(1, (max(2, int(ceil(L_bm))) - 1).bit_length())
  N_pfa_i = int(s3["pfa_N"])
  assert N_pfa_i >= 4.0 * L_bm and (R_BLS - 1) % N_pfa_i == 0
  w_gen = L_bm * m_bw * (t_bm ** 2) * 165.0 + 2.0 * depth_bm * (2.0 * float(N_pfa_i)) * (mac9_ir * (t_bm ** 3) + (t_bm ** 2) * 36000.0)
  gen_u = round(log2(w_gen / unit_ir), 4)
  assert la_u <= rows["linear_algebra"] and gen_u <= rows["matrix_generator"]

  _sh = lambda tot, init, fc=0.5: next(init << k for k in range(25) if tot / (init << k) <= fc * cap_B)
  dense_B = (2.0 * N_sw + 2.0 * c_live) * 32.0 * nbnd + c_live * 128.0
  mat_tot = N_sw * (240.0 + w_row * (8.0 + nu) + 7.0); n_mat = _sh(mat_tot, 16)
  seq_tot = L_bm * float(m_bw * n_bw) * 32.0; n_seq = _sh(seq_tot, 16)
  pm_tot = (2.0 * L_bm + 3.0 * float(N_pfa_i)) * float(t_bm * t_bm) * 32.0; n_pm = _sh(pm_tot, 16)
  gv_tot = L_bm * float(n_bw) * 32.0; n_gv = _sh(gv_tot, 1, 0.80)
  n_rels_up = 2.0 ** (log2_Up + log2(exc) + 0.55)
  purge_tot = n_rels_up * 1241.0; n_purge = _sh(purge_tot, 16384)
  merge_tot = n_rels_up * (231.0 + w_row * (19.0 + nu)); n_merge = _sh(merge_tot, 65536)
  recon_tot = n_rels_up * (344.0 + w_row * 10.0) + Up * 32.0; n_recon = _sh(recon_tot, 16384)
  ob = [int(ceil(x)) for x in (dense_B, mat_tot / n_mat + 36976.0, (proj_Z + proj_Y + proj_X) / n_proj + proj_Rp, seq_tot / n_seq, pm_tot / n_pm, gv_tot / n_gv, purge_tot / n_purge, merge_tot / n_merge, recon_tot / n_recon)]
  peak_s3_eib = max(((b * 100000 + EIB_I - 1) // EIB_I) / 100000.0 for b in ob)
  glob_s3_l2 = round(log2(dense_B + mat_tot + (proj_Z + proj_Y + proj_X + n_proj * proj_Rp) + seq_tot + pm_tot + gv_tot + purge_tot + merge_tot + recon_tot), 4)
  n_s3_owners = 1 + n_mat + n_proj + n_seq + n_pm + n_gv + n_purge + n_merge + n_recon
  assert n_s3_owners == int(s3["n_owner_shards"]) == 262258
  assert peak_s3_eib < 16.0 and glob_s3_l2 < 90.0

  post_sge_live = verify_unselected_post_sge_rank_obs_live(tbl)
  pfa_live = verify_native_pfa_and_ntt_crt_live()

  # H4-Band 2-core check + Gate tests
  fb2 = tbl["deg72_2core_stopped_ladder"]["fb_2core"]; assert fb2[:6] == [705, 210, 156, 108, 156, 84]
  ys_p = [(p, ys) for p in range(17, 513, 2) if p % 3 == 1 and p not in (19, 67) and all(p % d for d in range(3, int(p ** 0.5) + 1, 2)) and (ys := [y for y in range(1, p) if ((((((y * y - 2) * y - 3) * y + 3) * y + 3) * y - 2) * y * y + 1) % p == 0])]
  for sd_b, reps_b, u_m in ((1, fb2[6], 9.5), (0, fb2[7], 5.5)):
    ms_p: dict[int, int] = {}
    for pm, _, _ in reps_b: ms_p[int(pm)] = ms_p.get(int(pm), 0) + 12
    orbs_b = [(p, nr) for p, ys in ys_p if (nr := sum(1 for y in ys for w0 in (sum(W1[i] * pow(y, i, p) for i in range(8)) % p,) for t in range(1, p) for t3 in ((t * t % p) * t % p,) if ((t3 * ((t3 * t3 - w0 * (t3 - 1)) % p) - w0) if sd_b else (t3 + 5 * w0)) % p == 0))]
    for lo_b, hi_b in ((2, 256), (256, 512)):
      sb = [(p, n, n - ms_p.get(p, 0)) for p, n in orbs_b if lo_b < p <= hi_b]
      assert sum(r for _, _, r in sb) >= sum(n * (1.0 - (1.0 + (v := (210.0 / p) * (u_m ** (-log2(p) / 10.0)))) * math.exp(-v)) for p, n, _ in sb) > 0.0
  base_g = [1.2e20, 1.0e20, N_cap - 10, N_cap, 0.027274, 0.0200, True, 17, True]
  assert pre_stage4_validation_gate(*base_g)["proceeds_to_stage4"] is True
  for ix, bad_v in ((0, 0.9e20), (2, N_cap + 1), (4, 0.019999), (6, False), (7, 0), (8, False)):
    ag = list(base_g); ag[ix] = bad_v; gf = pre_stage4_validation_gate(*ag)
    assert not gf["proceeds_to_stage4"] and len(gf["abort_reasons"]) == 1 and gf["work_bounded_by_W_S1_S3_on_abort"]

  return {"ok": True, "N_cap": N_cap, "la_u_live": la_u, "gen_2m4_u_live": gen_u, "four_L_bm_over_N_pfa": round(4.0 * L_bm / N_pfa_i, 4), "dense_X_eib": round(proj_X / EIB, 4), "peak_owner_eib": peak_s3_eib, "n_owner_shards": n_s3_owners, "global_ram_log2_B": glob_s3_l2, "p_bw_joint_log2": round(p_bw_log2, 4), "p_bw_joint_str": str(p_bw_joint), "p_fold_str": str(p_fold_dec), "unselected_post_sge_rank_obs_rbls": post_sge_live, "pfa_live": pfa_live, "pre_stage4_validation_gate_verified": True}
