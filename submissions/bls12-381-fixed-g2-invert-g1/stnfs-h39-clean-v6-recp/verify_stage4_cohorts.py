"""verify_stage4_cohorts.py — Stage-4 lattice certs, H-EB1, H5-PZ, 381b Hurwitz, and 19-slice bootstrap."""
from __future__ import annotations

from decimal import Decimal, localcontext
from fractions import Fraction as Fr
import functools
import math
from math import ceil, floor, log, log1p, log2
import random

from verify_algebra_and_kernels import H39, P_BLS, U_BLS, W1, _cp95_full_is_valid_lb, _dec_log2_bounds, _is_pd_int_sylvester, _leading_minors_int, bareiss_det, mul_h39_z, norm_h39_z, pgcd_mod
from verify_global_sm import (
  _assert_bf_smooth_live, _brent_split, _buchstab_terms_cached, _ev_mod, _eval_buchstab_terms,
  _exact_norm_deg72_pair, _is_prime, _p65536_prod, _primes_65536, _psub, _q4_pow, ppow_mod,
)


def _is_ok0_primitive(ab: list[int]) -> bool:
  """True iff gcd_{O_{K_0}}(a, b) = (1)."""
  if math.gcd(*[abs(x) for x in ab]) != 1:
    return False
  g = math.gcd(abs(norm_h39_z(ab[:8])), abs(norm_h39_z(ab[8:])))
  if g == 1:
    return True
  ps, rem = set(), g
  if (gs := math.gcd(rem, _p65536_prod())) > 1:
    for p in _primes_65536():
      if gs % p == 0:
        ps.add(p)
        while rem % p == 0: rem //= p
        while gs % p == 0: gs //= p
        if gs == 1: break
  stk = [rem]
  while stk:
    x = stk.pop()
    if x <= 1: continue
    if _is_prime(x): ps.add(x)
    else: f = _brent_split(x); stk.extend((f, x // f))
  return all(len(pgcd_mod(pgcd_mod(ab[:8], ab[8:], p), H39, p)) == 1 for p in ps)

U_L_T2 = (
  (1, 0, 0, 0, 0, 0, 0, 0), (-3, 4, -1, -10, 7, 4, 1, -3), (-3, 3, 2, -7, 4, 2, 1, -2), (1, 0, 0, 2, -3, -1, 0, 1),
  (-2, 2, -1, -7, 5, 3, 1, -2), (0, 0, 1, 3, 0, -1, -1, 0), (0, -1, 0, 0, 0, 0, 0, 0), (-3, 3, 2, -8, 1, 2, 2, -1),
)
G8_T2_S32 = (
  (256, -128, -128, 64, 96, -96, 0, -96), (-128, 256, 64, -128, 0, 96, 96, 0),
  (-128, 64, 295, -147, 10, 106, -115, 106), (64, -128, -147, 295, -115, 10, 10, -115),
  (96, 0, 10, -115, 324, -162, -81, 10), (-96, 96, 106, 10, -162, 324, 71, -81),
  (0, 96, -115, 10, -81, 71, 324, -162), (-96, 0, 106, -115, 10, -81, -162, 324),
)


def _ironclad_abel_bareiss(dim: int, d_init: list[int], b2_max_bits: float, lam_min: float, stages: list[tuple[int, int]], ex_ir: int = 0, use_emul: bool = True) -> dict:
  Z = math.nextafter(log2(d_init[-1]), math.inf)
  I_sum = sum(x.bit_length() for x in d_init[:-1])
  x_min = sum(max(0.0, k * math.nextafter(log2(lam_min), -math.inf)) for k in range(1, dim))
  up, ws, fx = [float(I_sum)], [], 0.0
  mx_d = mx_l = mx_q = mx_B = 0
  _dv = lambda u, dd: max((17 * (u - d + 1) * d + 68 * (u - d + 1) + 8 * u + 8 * d + 760) if d >= 2 else (27 * u + 760) for d in range(1, max(1, min(u, dd)) + 1))
  for ix, (nu, de) in enumerate(stages):
    al, _ = _dec_log2_bounds(de, nu)
    _, W_now = _dec_log2_bounds(4 * de, 4 * nu - de)
    if ix == 0: a = [0] + [x.bit_length() for x in d_init]
    else:
      pn, pd = stages[ix - 1]; _, W_prev = _dec_log2_bounds(4 * pd, 4 * pn - pd)
      a = [0] + [min(d_init[k - 1].bit_length(), floor(k * (dim - k) / 2.0 * W_prev + (k / float(dim)) * Z) + 2) for k in range(1, dim + 1)]
    bk_bits = 0.5 * (b2_max_bits + log2((dim + 3) / 4.0))
    mu_mid_bits = max(1.0, bk_bits - 0.5 * log2(lam_min) + 0.5 * (dim - 2) * W_now + (dim - 2) * log2(1.5) + 2.0)
    bl_coord_bits = max(1.0, bk_bits - 0.5 * log2(lam_min) + 1.0)
    D_ = [0] + [(a[k] + 63) // 64 for k in range(1, dim + 1)]
    lam_bits = [0] + [ceil(max(a[k] + mu_mid_bits, 0.5 * (a[k] + a[k - 1]) + bk_bits + 2.0)) for k in range(1, dim + 1)]
    U_ = [0] + [(lam_bits[k] + 63) // 64 for k in range(1, dim + 1)]
    X, cb = (ceil(mu_mid_bits) + 63) // 64, (ceil(bl_coord_bits) + 63) // 64
    B_stage = ceil(bl_coord_bits + mu_mid_bits + log2(dim) + 2.0)
    W_b = max(X + cb, (B_stage + 63) // 64)
    vc = 145 if (use_emul and dim == 16 and X <= 2 and cb <= 2 and B_stage <= 127) else dim * (8 * X * cb + 8 * W_b + 16)
    f_sr = sum(_dv(U_[l], D_[l]) + vc + sum(8 * X * D_[j] + 8 * (X + D_[j]) + 8 for j in range(1, l + 1)) for l in range(1, dim))
    D_max, U_max = max(D_[1:]), max(U_[1:])
    lv = 3 * (8 * D_max * D_max + 16 * D_max) + 64
    g_sw = max(
      2 * (8 * dj * dj + 16 * dj) + _dv(2 * dj, D_[j]) + 64 + (dim - j) * 2 * (2 * (8 * uj * dj + 8 * (uj + dj)) + _dv(uj + dj, D_[j]) + 64) + 4 * dim
      for j in range(1, dim)
      for dj, uj in ((max(D_[j - 1] if j > 1 else 1, D_[j], D_[j + 1]), max(U_[j], U_[j + 1])),)
    )
    cs = 2 * f_sr + 2 * lv + g_sw
    gram_init = dim ** 3 * (8 * cb * cb + 16) + (dim ** 3 // 3 + dim * dim) * (8 * U_max * D_max + 8 * U_max * U_max + _dv(2 * U_max, D_max) + 64)
    fx += (dim - 1) * (f_sr + lv) + gram_init
    ws.append((cs, al, cs / al))
    mx_d, mx_l, mx_q, mx_B = max(mx_d, max(a[1:])), max(mx_l, max(lam_bits[1:])), max(mx_q, ceil(mu_mid_bits)), max(mx_B, B_stage)
    up.append(max(x_min, sum(min(d_init[k - 1].bit_length(), (k / float(dim)) * Z + k * (dim - k) / 2.0 * W_now) for k in range(1, dim))) if ix < len(stages) - 1 else x_min)
  wm, cr = [], 0.0
  for cs, al, w_ in ws:
    cr = max(cr, w_); wm.append(cr)
  q_ir = int(ceil(fx + sum(wm[r] * max(0.0, up[r] - up[r + 1]) + ws[r][0] for r in range(len(stages)))) + ex_ir)
  s_max = sum(ceil(max(0.0, up[r] - up[r + 1]) / ws[r][1]) for r in range(len(stages)))
  return {"ir": q_ir, "s_max_abel": s_max, "d_ub": mx_d, "lam_ub": mx_l, "q_ub": mx_q, "B_ub": mx_B}


def verify_vl022_zero_bkz_boot48_live(tbl: dict) -> dict:
  vl = tbl["vl022_boot48_s32"]
  U24, MN32, MD32, syl = vl["U24"], vl["MN32"], vl["MD32"], vl["sylvester_100"]
  assert len(U24) == 24 and abs(bareiss_det(U24)) == 1 and int(vl["scale_S"]) == 32
  mn_lo, mn_hi, md_lo, md_hi = int(syl["mn_lo"]), int(syl["mn_hi"]), int(syl["md_lo"]), int(syl["md_hi"])
  assert _is_pd_int_sylvester(MN32, mn_lo, 100, +1) and _is_pd_int_sylvester(MN32, mn_hi, 100, -1)
  assert _is_pd_int_sylvester(MD32, md_lo, 100, +1) and _is_pd_int_sylvester(MD32, md_hi, 100, -1)
  lmax_ub, lmin_lb = Fr(max(mn_hi, md_hi), 100) + Fr(12), Fr(min(mn_lo, md_lo), 100) - Fr(12)
  assert lmin_lb > 0 and float(lmax_ub / lmin_lb) < 37.18
  T_N, T_D = _leading_minors_int(MN32), _leading_minors_int(MD32)
  BD48 = T_N + [T_N[-1] * x for x in T_D]
  d_init = [P_BLS ** (2 * k) * BD48[k - 1] for k in range(1, 5)] + [P_BLS ** 8 * BD48[k - 1] for k in range(5, 49)]
  stages7 = [(3, 8), (1, 2), (5, 8), (3, 4), (9, 10), (19, 20), (99, 100)]
  ab48 = _ironclad_abel_bareiss(48, d_init, log2((max(mn_hi, md_hi) / 100.0) * (P_BLS * P_BLS + 1)), min(mn_lo, md_lo) / 100.0, stages7, use_emul=True)
  lll_ir = int(ab48["ir"])
  assert lll_ir == 48627882330707
  r8 = vl["r8_max_obs"]
  for k, ak in (("sw", "s_max_abel"), ("d", "d_ub"), ("lam", "lam_ub"), ("q", "q_ub"), ("B", "B_ub")):
    assert int(r8[k]) <= int(ab48[ak])
  vals_2048 = [2269 + int(x) for x in vl["lll_B0_off"]]
  assert len(vals_2048) == 2048 and all(2269 <= v <= 2369 for v in vals_2048)
  bspec = tbl["stage4_schedule"]["boot_spec"]
  g_num, g_den = int(bspec["p_gate_lb_num"]), int(bspec["p_gate_lb_den"])
  assert _cp95_full_is_valid_lb(2048, g_num, g_den) and not _cp95_full_is_valid_lb(2048, g_num + 1, g_den)
  assert _cp95_full_is_valid_lb(512, 994166, 1000000) and not _cp95_full_is_valid_lb(512, 994167, 1000000)
  assert (g_num / float(g_den)) >= 0.90

  # H-EB1 2-pillar calibration
  bcal = tbl["h39_boot48_matched_gate_cal"]
  p1, p2 = bcal["pillar1_prod381"], bcal["pillar2_toy_matched_gate_post_selection"]
  assert int(p1["n_alg_norms"]) == 260 and int(p1["n_ctrl_random"]) == 1040
  for ck in ("B10_1024", "B14_16384", "B16_65536", "B18_262144"):
    row_c = p1["by_cutoff"][ck]
    alp = float(row_c["mean_smooth_bits_ctrl"]) - float(row_c["mean_smooth_bits_alg"])
    assert abs(alp - float(row_c["alpha_boot48_emp"])) < 1e-3 and alp < -1.40 < 0.0
  n_b0_tot, sum_obs, sum_mod, min_om, min_bc = 0, 0, 0.0, 99.0, 99.0
  for fv in p2.values():
    n_b0_tot += int(fv["n_b0"])
    assert float(fv["alpha_b0_emp_B16"]) < 0.0
    for gv in fv["matched_3gate_fb_and_post_selection"].values():
      obs, mod = int(gv["g123_fb_b0"]), float(gv["g123_fb_model_exp"])
      if mod >= 2.0:
        rat = obs / mod
        assert abs(rat - float(gv["g123_fb_b0_over_model"])) < 0.01 and rat > 0.25
        sum_obs += obs; sum_mod += mod; min_om = min(min_om, rat)
        min_bc = min(min_bc, float(gv["g123_fb_b0_over_ctrl"]))
  pooled_om = sum_obs / sum_mod
  assert n_b0_tot == 14596 and sum_obs == 289 and pooled_om > 0.80 > 0.25 and min_om > 0.45 > 0.25
  return {"ok": True, "uses_bkz": False, "lll_boot48_ir": lll_ir, "kappa_weyl_ub": round(float(lmax_ub / lmin_lb), 6), "gt_2048_in_2269_2369": 2048, "heb1_pillar1_381b_alpha_B16": float(p1["by_cutoff"]["B16_65536"]["alpha_boot48_emp"]), "heb1_pillar1_381b_se_alg_B16": float(p1["by_cutoff"]["B16_65536"]["se_alg_bits"]), "heb1_pillar2_n_b0": n_b0_tot, "heb1_pillar2_sum_obs": sum_obs, "heb1_pillar2_sum_model": round(sum_mod, 2), "heb1_pillar2_pooled_obs_over_model": round(pooled_om, 4), "heb1_pillar2_min_obs_over_model": round(min_om, 4), "heb1_pillar2_min_b0_over_ctrl": round(min_bc, 4)}


_H39_SEEDS = (
  ("-0.7532873497759374755", "0.0389034535257681219"),
  ("1.3239833366489823973", "0.0683769934826807039"),
  ("0.4385335533814249681", "0.4921498018408376581"),
  ("-1.0092295402544698898", "1.1326205587195908094"),
)


def refine_h39_roots_dec(seeds=_H39_SEEDS, steps: int = 5) -> list[tuple[Decimal, Decimal]]:
  D = Decimal
  out = []
  for sr, si in seeds:
    z = (D(sr), D(si))
    for _ in range(steps):
      vr, vi, dr, di = D(H39[8]), D(0), D(0), D(0)
      for k in range(7, -1, -1):
        dr, di = dr * z[0] - di * z[1] + vr, dr * z[1] + di * z[0] + vi
        vr, vi = vr * z[0] - vi * z[1] + D(H39[k]), vr * z[1] + vi * z[0]
      dn = dr * dr + di * di
      z = (z[0] - (vr * dr + vi * di) / dn, z[1] - (vi * dr - vr * di) / dn)
    out.append(z)
  return out


def _bareiss_node_costs_live() -> tuple[float, float]:
  """Verify G8_T2_S32, det(U_L_T2)=1, and 16D Bareiss LLL bounds."""
  assert bareiss_det([list(r) for r in U_L_T2]) == 1
  with localcontext() as ctx:
    ctx.prec = 55
    D = Decimal
    zs = refine_h39_roots_dec()
    zpows = []
    for z in zs:
      rp = [(D(1), D(0))]
      for _ in range(7): rp.append((rp[-1][0] * z[0] - rp[-1][1] * z[1], rp[-1][0] * z[1] + rp[-1][1] * z[0]))
      zpows.append(rp)
    evd = [[(sum(u[j] * zpows[k][j][0] for j in range(8)), sum(u[j] * zpows[k][j][1] for j in range(8))) for k in range(4)] for u in U_L_T2]
    g32 = [[D(64) * sum(evd[i][k][0] * evd[j][k][0] + evd[i][k][1] * evd[j][k][1] for k in range(4)) for j in range(8)] for i in range(8)]
    assert max(abs(D(G8_T2_S32[i][j]) - g32[i][j]) for i in range(8) for j in range(8)) < D("0.5")
    assert max(sum(abs(D(G8_T2_S32[i][j]) - g32[i][j]) for j in range(8)) for i in range(8)) <= D("4.0")
  assert _is_pd_int_sylvester(G8_T2_S32, 4675, 100, +1) and _is_pd_int_sylvester(G8_T2_S32, 725, 1, -1)
  p72 = (1 << 72) - 1
  stages5 = [(3, 8), (1, 2), (5, 8), (3, 4), (9, 10)]
  ps_ir = float(_ironclad_abel_bareiss(16, [p72 * p72] * 16, log2(p72 * p72 + 1), 1.0, stages5, ex_ir=500000, use_emul=True)["ir"]) + 8_000_000.0
  T8 = _leading_minors_int(G8_T2_S32)
  BD16 = T8 + [T8[7] * T8[k - 9] for k in range(9, 17)]
  qm = (1 << 256) - 1
  ln_ir = float(_ironclad_abel_bareiss(16, [qm * qm * BD16[k - 1] for k in range(1, 17)], log2(729.0 * (qm * qm + 1)), 42.75, stages5, use_emul=True)["ir"])
  assert int(ps_ir) == 1256869788 and int(ln_ir) == 11581029192
  return ps_ir, ln_ir


def verify_d_vor_unified_cert_live(tbl: dict) -> dict:
  """Verify Unified D_Vor (m_u = 1 + 120/120 5x5 Bareiss PD)."""
  cv = tbl["consvor_unified_cert"]
  ud, pc, bj, sp, cal, tl = cv["unified_domain"], cv["polyhedral_completeness_70d"], cv["bijection_audit_55d"], cv["spectral_dyadic_bareiss_55d_12wit"], cv["calibration_d_vor_dropin"], cv["tiling_0fn_audit"]
  assert int(ud["m_u_exact"]) == 1 and int(pc["n_extreme_rays"]) == 32 and int(pc["violations_K_eq_Vglob"]) == 0
  assert int(bj["orbits_checked"]) == 175 and int(bj["total_tie_orbits_resolved_uniquely"]) == 10 and int(bj["m_u_exact"]) == 1
  w24_dv = [floor(float(x) * 1e6) / 1e6 for x in cal["w24_vor_cert"]]
  assert len(w24_dv) == 24 and all(x > 0.0 for x in w24_dv) and sum(w24_dv) >= 0.0582
  p2048, d12 = tl["prod2048"], tl["dedicated_12lat_1p2M"]
  assert int(p2048["n_vectors_total"]) + int(d12["n_vectors_total"]) == 5_394_304
  assert all(int(x) == 0 for x in p2048["vor10_fn"]) and all(int(x) == 0 for x in d12["vor10_fn"]) and float(p2048["vor10_max"][2]) < 0.240

  Z6 = [3, -4, 1, 10, -7, -4, -1, 3]
  V18 = tbl["voronoi_units_18"]

  with localcontext() as ctx:
    ctx.prec = 70
    _cm = lambda a, b: (a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0])
    def _ev(poly, z):
      acc = (Decimal(0), Decimal(0))
      for c in reversed(poly): acc = (acc[0] * z[0] - acc[1] * z[1] + Decimal(c), acc[0] * z[1] + acc[1] * z[0])
      return acc
    rts = refine_h39_roots_dec(ud["roots_55d"], steps=4)
    pos3 = [int(i) for i in pc["pos3_unit_indices"]]
    assert pos3 == [9, 11, 15]
    Mr = [[(_ev(V18[i], rts[k])[0] ** 2 + _ev(V18[i], rts[k])[1] ** 2).ln() for k in range(3)] for i in pos3]
    reg_pos3 = abs(Mr[0][0] * (Mr[1][1] * Mr[2][2] - Mr[1][2] * Mr[2][1]) - Mr[0][1] * (Mr[1][0] * Mr[2][2] - Mr[1][2] * Mr[2][0]) + Mr[0][2] * (Mr[1][0] * Mr[2][1] - Mr[1][1] * Mr[2][0]))
    assert Decimal("1.100958") < reg_pos3 < Decimal("1.100959")

    w60_c: dict[int, tuple[tuple[Decimal, Decimal], Decimal]] = {}
    def _in_w60(a, b):
      poly = a if any(a) else b
      if all(c == 0 for c in poly[1:]): return poly[0] > 0
      if poly[7] != 0 and poly[7] % Z6[7] == 0 and all(poly[i] == (poly[7] // Z6[7]) * Z6[i] for i in range(8)): return False
      max_c, r0_s = sum(abs(c) for c in poly) + 1, (ud["roots_55d"][0],)
      for prc in (80, 160, 320, 640):
        with localcontext() as c2:
          c2.prec = prc
          if prc not in w60_c: w60_c[prc] = (refine_h39_roots_dec(r0_s, steps=7)[0], Decimal(3).sqrt())
          z0, sq3 = w60_c[prc]; re0, im0 = _ev(poly, z0); d2 = sq3 * re0 - im0
          err = Decimal(max_c) * (Decimal(10) ** (-(prc - 20)))
          if abs(im0) > err and abs(d2) > err: return (im0 > 0) and (d2 > 0)
      raise AssertionError("Unresolved W60^+ boundary")

    mu6, cur = [], [1] + [0] * 7
    for _ in range(6): mu6.append(cur); cur = mul_h39_z(cur, Z6)
    for a_ce, b_ce in (([13 * 10 ** 39, -1] + [0] * 6, [0] * 8), ([13 * 10 ** 67, 1] + [0] * 6, [1] + [0] * 7), ([13 * 10 ** 67, -1] + [0] * 6, [1] + [0] * 7), ([1] + [0] * 7, [0] * 8), ([0] * 8, [1] + [0] * 7), (Z6, [0] * 8)):
      assert sum(1 for t in mu6 if _in_w60(mul_h39_z(t, a_ce), mul_h39_z(t, b_ce))) == 1

    E8_d = []
    for z in rts:
      pw = [(Decimal(1), Decimal(0))]
      for _ in range(7): pw.append(_cm(pw[-1], z))
      E8_d.append([[pw[i][0] * pw[j][0] + pw[i][1] * pw[j][1] for j in range(8)] for i in range(8)])
    F8_d = []
    for ui in ud["vor10_indices_in_v2_tables"]:
      m2 = [(_ev(V18[int(ui)], z)[0] ** 2 + _ev(V18[int(ui)], z)[1] ** 2) for z in rts]
      mx = max(m - Decimal(1) for m in m2)
      wv = [(Decimal(1) - m) / mx for m in m2]
      F8_d.append([[sum(wv[k] * E8_d[k][i][j] for k in range(4)) for j in range(8)] for i in range(8)])

    wits12, sp_wits, weyl_g = cv["wits12_B16_in5"], sp["witnesses"], int(sp["weyl_integer_guard"])
    assert len(wits12) == len(sp_wits) == 12 and weyl_g == 6
    pd_ok = 0
    half_d = Decimal("0.5")
    for B_in, rec in zip(wits12, sp_wits):
      assert len(B_in) == 5 and sorted(int(i) for i in rec["row_perm"]) == list(range(16))
      max_b = max(abs(x) for r in B_in for x in r)
      Bd = [[Decimal(x) for x in r] for r in B_in]
      for l_i, sh, k_lo in rec["cuts"]:
        l_i, sh, k_lo = int(l_i), int(sh), int(k_lo)
        f8 = F8_d[l_i]
        S_fr = Fr(1 << sh, 1) if sh >= 0 else Fr(1, 1 << (-sh))
        S_d = Decimal(1 << sh) if sh >= 0 else (Decimal(1) / Decimal(1 << (-sh)))
        assert Fr(max_b * max_b) * S_fr < Fr(10 ** 38, 1)
        Fa = [[sum(f8[a][b] * Bd[j][b] for b in range(8)) for a in range(8)] for j in range(5)]
        Fb = [[sum(f8[a][b] * Bd[j][8 + b] for b in range(8)) for a in range(8)] for j in range(5)]
        M_int = [[0] * 5 for _ in range(5)]
        for i in range(5):
          for j in range(i, 5):
            val_d = sum(Bd[i][a] * Fa[j][a] + Bd[i][8 + a] * Fb[j][a] for a in range(8))
            q_int = math.floor(val_d * S_d + half_d)
            if i == j: q_int -= (k_lo + weyl_g)
            M_int[i][j] = M_int[j][i] = q_int
        A5, prev = [row[:] for row in M_int], 1
        for k in range(5):
          pk = A5[k][k]; assert pk > 0
          for i in range(k + 1, 5):
            for j in range(k + 1, 5):
              q5, rem5 = divmod(A5[i][j] * pk - A5[i][k] * A5[k][j], prev)
              assert rem5 == 0; A5[i][j] = q5
          prev = pk
        pd_ok += 1
    assert pd_ok == 120
  return {"ok": True, "m_u_exact": 1, "bareiss_5x5_pd_certs_live": pd_ok, "phi_vor": 0.240, "tile_test": 0.15, "w24_vor_cert": w24_dv}


def eval_h5_pz_from_roots(
  boot_1_u: float, d_root_1_u: float, lam_min_24: float, max_em: float,
  s_cap: int, m_0: float, c_tilde: float, h_shot: float,
  p_floor_s: str, K_retry_ovr: int | None = None,
) -> dict:
  """Exact-Fraction q^{S_det} telescoping + H5-PZ renewal."""
  m0_f, ct_f, hs_f = Fr(f"{m_0:.6f}"), Fr(f"{c_tilde:.6f}"), Fr(f"{h_shot:.6f}")
  lam_f = Fr(int(round(lam_min_24 * 100)), 100)
  cu9 = lambda fr: Fr((fr.numerator * 10 ** 9 + fr.denominator - 1) // fr.denominator, 10 ** 9)
  fl6 = lambda fr: Fr((fr.numerator * 10 ** 6) // fr.denominator, 10 ** 6)
  shot_ub = cu9(hs_f / (m0_f * lam_f))
  kap_ub = shot_ub + ct_f
  p_pz_ub = cu9(kap_ub / (Fr(1) + kap_ub))
  em_ub = max(Fr(16, 10 ** 7), cu9(Fr(f"{max_em:.12f}")))
  p_slot_ub = p_pz_ub + em_ub
  q_f = Fr(1) - p_slot_ub
  if q_f <= 0: return {"feasible": False}
  a_min_f = fl6(q_f ** s_cap)
  if a_min_f <= 0: return {"feasible": False}
  p_floor_f = Fr(p_floor_s)
  req_sk2 = min(Fr(999999, 10 ** 6), p_floor_f + Fr(2, 10 ** 4))
  req_sk = (Fr(1) + req_sk2) / Fr(2)
  if K_retry_ovr is None:
    kr = max(1, int(ceil(log(float(Fr(1) - req_sk)) / log1p(-float(a_min_f)))))
    while (Fr(1) - a_min_f) ** kr > (Fr(1) - req_sk): kr += 1
  else:
    kr = int(K_retry_ovr)
  sk_f = Fr(1) - (Fr(1) - a_min_f) ** kr
  sk2_f = Fr(2) * sk_f - Fr(1)
  if sk2_f - Fr(1, 10 ** 6) < p_floor_f: return {"feasible": False}
  er_ub = float(cu9(sk_f / a_min_f))
  two_u_exact = log2(2.0 * er_ub * (boot_1_u + d_root_1_u))
  boot_u_exact = log2(2.0 * er_ub * boot_1_u)
  sub_u_exact = log2(2.0 * er_ub * d_root_1_u)
  return {"feasible": True, "m_0": m_0, "c_tilde": c_tilde, "H_shot": h_shot, "shot_ub": float(shot_ub), "kappa_ub": float(kap_ub), "p_pz_ub": float(p_pz_ub), "em_ub": float(em_ub), "p_slot_ub": float(p_slot_ub), "q_lb": float(q_f), "S_det": s_cap, "a_min": float(a_min_f), "K_retry": kr, "s_K_lb": ((sk_f.numerator * 10 ** 8) // sk_f.denominator) / 1e8, "s_K2_lb": ((sk2_f.numerator * 10 ** 8) // sk2_f.denominator) / 1e8, "e_runs_ub": ceil(er_ub * 1e6) / 1e6, "boot_1_u_log2": round(log2(boot_1_u), 6), "D_root_1_u_log2": round(log2(d_root_1_u), 6), "boot_u_ub": ceil(boot_u_exact * 1e6) / 1e6, "sub_u_ub": ceil(sub_u_exact * 1e6) / 1e6, "two_u_ub": ceil(two_u_exact * 1e6) / 1e6, "two_u_chg": ceil((two_u_exact + 0.0005) * 1e4) / 1e4}


def _verify_deg72_wit(u_v: int, sd_i: int, q_i: int, v_i: list[int], lpf, lpg, bf_lim: int, lp_lo: int = 1024, s_i: int | None = None, t_i: int | None = None, nB_ovr: int | None = None) -> None:
  assert len(v_i) == 16 and _is_ok0_primitive(v_i) and _is_prime(q_i)
  if s_i is not None:
    assert _ev_mod(H39, s_i, q_i) == 0
    if t_i is not None:
      wv = _ev_mod(W1, s_i, q_i)
      assert ((pow(t_i, 9, q_i) - wv * pow(t_i, 6, q_i) + wv * pow(t_i, 3, q_i) - wv) % q_i == 0) if sd_i == 1 else ((pow(t_i, 3, q_i) - u_v * wv) % q_i == 0)
      assert (_ev_mod(v_i[:8], s_i, q_i) - t_i * _ev_mod(v_i[8:], s_i, q_i)) % q_i == 0
  nf, ng = _exact_norm_deg72_pair(v_i, u_v)
  nB = ((80 * q_i) // 100) if nB_ovr is None else nB_ovr
  rf, rg = (nf // q_i, ng) if sd_i == 1 else (nf, ng // q_i)
  assert ((nf % q_i == 0) if sd_i == 1 else (ng % q_i == 0)) and rf % q_i != 0 and rg % q_i != 0
  for lp in lpf:
    lpi = int(lp); assert lp_lo < lpi <= nB < q_i and _is_prime(lpi) and rf % lpi == 0
    while rf % lpi == 0: rf //= lpi
  for lp in lpg:
    lpi = int(lp); assert lp_lo < lpi <= nB < q_i and _is_prime(lpi) and rg % lpi == 0
    while rg % lpi == 0: rg //= lpi
  _assert_bf_smooth_live(rf, bf_lim); _assert_bf_smooth_live(rg, bf_lim)


def verify_raw_cohorts_and_geom_live(
  tbl: dict, q_lb: float, s_cap: int, m0_billed: float, c_tilde_billed: float, h_shot: float,
  boot_reps: int = 1000, seed: int = 20261216, sp_fns: tuple | None = None,
) -> dict:
  """Live deg-(72, 24) cohorts, 120-tree 3-rung 2-core ladder, 381b Hurwitz check, and 19-slice bootstrap."""
  if sp_fns is None:
    from verify_stage4 import _psurv, _smooth_part_upper, _ss_lower_ord, _ss_upper2_ord, _surv_upper
    sp_fns = (_smooth_part_upper, _surv_upper, _ss_upper2_ord, _ss_lower_ord, _psurv)
  _spu, _, _, _, _psv = sp_fns

  # 0. O_{K_0}-primitivity reconciliation + nonunit scaling test
  om_law = tbl["h39_descent_stats"]["omitted_law"]
  assert 0.8989 < float(om_law["counted_fraction"]) < float(om_law["base_primitive"]) < 0.9600
  v0_t = [1, -2, 0, 1, 0, 0, 0, 0, 3, 1, -1, 0, 0, 0, 0, 1]
  pi_nu = [11, 1, 0, 0, 0, 0, 0, 0]
  v1_t = mul_h39_z(pi_nu, v0_t[:8]) + mul_h39_z(pi_nu, v0_t[8:])
  assert abs(norm_h39_z(pi_nu)) > 1024 and _is_ok0_primitive(v0_t) and math.gcd(*[abs(x) for x in v1_t]) == 1
  assert mul_h39_z(v0_t[:8], v1_t[8:]) == mul_h39_z(v1_t[:8], v0_t[8:]) and not _is_ok0_primitive(v1_t)

  ca = tbl["cohort_a_bfs48_highlam"]
  taus, vc, w4 = ca["tau"], ca["vc"], ca["w4"]
  assert ca["sc"] == "h39_deg72_highlam_v2_prim" and int(ca["u"]) == -5
  assert len(taus) == 48 and sum(taus) == len(vc[0]) == 59 and len(w4) == 4

  # 1. Reconstruct Lam_ret live
  C_F4 = (1.0 - 12.0 / 547.0) * (1.0 - 12.0 / 991.0) * (1.0 - 12.0 / 1117.0) * (1.0 - 12.0 / 1237.0)
  log2_u8, lx_bfs = 8.0 * log2(5.0), log2(float(ca["bf_f"]))
  qbf = [(c / 100.0, g / 100.0, w / 100000.0) for c, g, w in ca["qbf"]]
  lams_ret = []
  for i in range(59):
    assert int(vc[1][i]) == 1 and int(vc[7][i]) == 0 and int(vc[6][i]) >= 31
    q, n_uc, Tf, Tg = int(vc[2][i]), int(vc[3][i]), float(vc[4][i]), float(vc[5][i])
    nv_r, lq = round(log2(float((80 * q) // 100)), 2), log2(float(q))
    tf_t = _buchstab_terms_cached(lx_bfs, nv_r, Tf - 3.0)
    tg_t = _buchstab_terms_cached(lx_bfs, nv_r, Tg - 3.0)
    pr = sum(wb * _eval_buchstab_terms(3.5 * lq + cfb, lx_bfs, tf_t) * _eval_buchstab_terms(1.5 * lq + log2_u8 + cgb, lx_bfs, tg_t) for cfb, cgb, wb in qbf)
    lams_ret.append(float(n_uc) * pr * C_F4)
  assert 59.0 <= min(lams_ret) and max(lams_ret) <= 78.0

  # 2. Exact Fraction stopped-visit q^80 telescoping
  q_fr = Fr(f"{q_lb:.9f}")
  qn, qd = q_fr.numerator, q_fr.denominator
  Np, Dp = [1] * (s_cap + 1), [1] * (s_cap + 1)
  for k in range(1, s_cap + 1):
    Np[k] = Np[k - 1] * qn; Dp[k] = Dp[k - 1] * qd
  trees_a, off, n_succ_trees = [], 0, 0
  for tau in taus:
    g_tree = [int(vc[6][off + k]) for k in range(tau)]
    l_tree = [lams_ret[off + k] for k in range(tau)]
    off += tau
    T_stop = next((idx + 1 for idx, gv in enumerate(g_tree) if gv == 0), tau)
    tree_ok = all(gv > 0 for gv in g_tree)
    if tree_ok: n_succ_trees += 1
    lhs_i = Np[s_cap]
    for s_i in range(1, T_stop + 1):
      a_i = 1 if g_tree[s_i - 1] == 0 else 0
      lhs_i += Np[s_cap - s_i] * Dp[s_i - 1] * ((qd - qn) - qd * a_i)
    rhs_i = (Np[s_cap - T_stop] * Dp[T_stop]) if tree_ok else 0
    assert lhs_i == rhs_i and lhs_i <= (Dp[s_cap] if tree_ok else 0)
    tr_acc = [0.0, 0.0, 0.0, 0.0, 0.0]
    for s_i, (gv, lv) in enumerate(zip(g_tree, l_tree), 1):
      w = q_lb ** (s_cap - s_i); z = gv / lv
      tr_acc[0] += w; tr_acc[1] += w * w; tr_acc[2] += w * z; tr_acc[3] += w * z * z; tr_acc[4] += w * (gv / (lv * lv))
    trees_a.append(tuple(tr_acc))
  assert n_succ_trees == 48

  for sd_i, _dp, bf_w, q_w, s_w, t_w, v_w, lpf_w, lpg_w in w4:
    _verify_deg72_wit(-5, int(sd_i), int(q_w), [int(x) for x in v_w], lpf_w, lpg_w, int(bf_w), int(bf_w), int(s_w), int(t_w))

  # 4. Unbiased H_sub = 1.00 bootstrap
  lo_idx, hi_idx, _S44, _M64 = int(0.025 * boot_reps), int(0.975 * boot_reps), float(1 << 44), (1 << 64) - 1
  _IS44 = 1.0 / _S44
  def _eval_t(ts):
    sw = sum(x[0] for x in ts); sw2 = sum(x[1] for x in ts); sz = sum(x[2] for x in ts); sz2 = sum(x[3] for x in ts); ssh = sum(x[4] for x in ts)
    ez = sz / sw; vx = max(0.0, (sz2 / sw - ez * ez) * ((sw * sw) / (sw * sw - sw2)))
    return ez, (vx - 1.0 * (ssh / sw)) / (ez * ez)
  def _boot_trees(ts):
    pt, rng, n = _eval_t(ts), random.Random(seed), len(ts)
    p5 = [(round(x[0] * _S44) << 256) | (round(x[1] * _S44) << 192) | (round(x[2] * _S44) << 128) | (round(x[3] * _S44) << 64) | round(x[4] * _S44) for x in ts]
    ezs, cts, ch = [], [], rng.choices
    for _ in range(boot_reps):
      s = sum(ch(p5, k=n))
      sw, sw2, sz, sz2, ssh = (s >> 256) * _IS44, ((s >> 192) & _M64) * _IS44, ((s >> 128) & _M64) * _IS44, ((s >> 64) & _M64) * _IS44, (s & _M64) * _IS44
      ez = sz / sw; vx = max(0.0, (sz2 / sw - ez * ez) * ((sw * sw) / (sw * sw - sw2)))
      ezs.append(ez); cts.append((vx - (ssh / sw)) / (ez * ez))
    ezs.sort(); cts.sort()
    return pt, (ezs[lo_idx], ezs[hi_idx]), (cts[lo_idx], cts[hi_idx])
  def _boot_iid(ms: list[int], ls: list[float]):
    n = len(ms)
    trips = [((z := m / l), z * z, m / (l * l)) for m, l in zip(ms, ls)]
    sz0, sz20, ssh0 = sum(x[0] for x in trips), sum(x[1] for x in trips), sum(x[2] for x in trips)
    ez0 = sz0 / n; vx0 = max(0.0, (sz20 - n * ez0 * ez0) / (n - 1))
    pt, rng = (ez0, (vx0 - (ssh0 / n)) / (ez0 * ez0)), random.Random(seed)
    p3 = [(round(x[0] * _S44) << 128) | (round(x[1] * _S44) << 64) | round(x[2] * _S44) for x in trips]
    ezs, cts, ch = [], [], rng.choices
    for _ in range(boot_reps):
      s = sum(ch(p3, k=n))
      sz, sz2, ssh = (s >> 128) * _IS44, ((s >> 64) & _M64) * _IS44, (s & _M64) * _IS44
      ez = sz / n; vx = max(0.0, (sz2 - n * ez * ez) / (n - 1))
      ezs.append(ez); cts.append((vx - (ssh / n)) / (ez * ez))
    ezs.sort(); cts.sort()
    return pt, (ezs[lo_idx], ezs[hi_idx]), (cts[lo_idx], cts[hi_idx])

  slices = [("A_bfs48_q80s", *_boot_trees(trees_a))]
  cb, arms4 = tbl["cohort_b_hm400"]["cols_by_arm"], ("f_ctrl", "f_d1", "g_ctrl", "g_d1")
  for fk in ("m_f1", "m_f4"):
    for lb_b, ar_b in (("pooled", arms4), ("d1", ("f_d1", "g_d1")), ("f_only", ("f_ctrl", "f_d1"))):
      slices.append((f"B_hm400_{lb_b}_{fk}", *_boot_iid([m for a in ar_b for m in cb[a][fk]], [x / 100.0 for a in ar_b for x in cb[a]["mu_f1_x100"]])))
  cc = tbl["cohort_c_hm95"]["cols_by_arm"]
  for fk in ("F1", "F4"):
    slices.append((f"C_hm95_pooled_{fk}", *_boot_iid([m for a in cc for m in cc[a][f"m_{fk}"]], [x / 100.0 for a in cc for x in cc[a][f"mu_{fk}_x100"]])))
    slices.append((f"C_hm95_f_d1_{fk}", *_boot_iid(cc["f_d1"][f"m_{fk}"], [x / 100.0 for x in cc["f_d1"][f"mu_{fk}_x100"]])))
  ce = tbl["cohort_d_ext20"]["cols_by_arm"]
  slices.append(("D_ext20_pooled_F4", *_boot_iid([m for a in ce for m in ce[a]["m_F4"]], [x / 100.0 for a in ce for x in ce[a]["mu_F1_x100"]])))

  c110 = tbl["cohort_e_hm110"]
  orb110, wits110 = c110["orbits_12"], c110["wits2"]
  assert len(orb110) == 12 and len(wits110) == 2
  ms_e110, ls_e110 = [int(r[3][3]) for r in orb110], [int(r[2]) / 100.0 for r in orb110]
  assert all(int(r[1]).bit_length() >= 53 and int(r[3][3]) >= 58 for r in orb110)
  slices.append(("E_hm110_pooled_F4", *_boot_iid(ms_e110, ls_e110)))
  for w2 in wits110:
    assert int(w2["q"]).bit_length() >= 53
    _verify_deg72_wit(-5, 1, int(w2["q"]), [int(x) for x in w2["ab"]], w2["lpf"], w2["lpg"], 1 << 24, 1, int(w2["s"]), int(w2["t"]), int(w2["nB"]))

  # 4b. 3-rung pure-K=1 real-2-core-F_* deg-(72, 24) stopped-visit G(Q_s; F_*) ladder + 58..60b g24
  lad = tbl["deg72_2core_stopped_ladder"]
  assert lad["schema"] == "h39_deg72_real2core_3rung_stopped_v2" and int(lad["u"]) == -5
  gal4_x = ((0, 1, 0, 0, 0, 0, 0, 0), (0, -2, 3, 3, -3, -2, 0, 1), (2, -2, 0, 4, -5, -2, 0, 2), (3, -5, -1, 13, -6, -4, -2, 3))
  col_r, c2_r, fb_ft, fb_fr, fb_gt, fb_gr, mf_reps, mg_reps = lad["fb_2core"]
  assert (col_r, c2_r, fb_ft, fb_fr, fb_gt, fb_gr) == (705, 210, 156, 108, 156, 84)
  miss_f120, miss_g120, all_ps = [], [], {}
  for sd_m, reps_m, dst_m in ((1, mf_reps, miss_f120), (0, mg_reps, miss_g120)):
    for pm, s0, t0 in reps_m:
      pm, s0, t0 = int(pm), int(s0), int(t0); assert pm <= 1024 and _is_prime(pm)
      wm = _ev_mod(W1, s0, pm); srs = sorted({_ev_mod(gx, s0, pm) for gx in gal4_x}); trs = sorted({(t0 * pow(wm, k, pm)) % pm for k in range(3)})
      orb12 = [(s1, t1) for s1 in srs for t1 in trs]; assert len(orb12) == 12
      for s1, t1 in orb12:
        assert _ev_mod(H39, s1, pm) == 0; w1v = _ev_mod(W1, s1, pm)
        assert ((pow(t1, 9, pm) - w1v * (pow(t1, 6, pm) - pow(t1, 3, pm) + 1)) % pm == 0) if sd_m == 1 else ((pow(t1, 3, pm) + 5 * w1v) % pm == 0)
        dst_m.append((pm, s1, t1)); all_ps.setdefault((pm, s1), set()).add(t1 % pm)
  assert len(miss_f120) == 48 and len(miss_g120) == 72
  c_fstar = math.prod(1.0 - len(ts) / (pm + 1.0) for (pm, _s), ts in sorted(all_ps.items()))
  assert 0.8063 < c_fstar < 0.8064

  l_taus, bf_rgs, s_cap_l = [int(x) for x in lad["taus"]], [int(x) for x in lad["bf_rungs"]], int(lad["S_cap"])
  c_dp, c_sd, c_q, c_nuc, c_tf, c_tg, c_d12, c_d23, c_f3, c_g = lad["vc"]
  n_vis_l = sum(l_taus)
  assert len(l_taus) == 120 and s_cap_l == 12 and bf_rgs == [524288, 2097152, 8388608] and n_vis_l == len(c_g) == 284
  c_f2 = [int(f3) + int(d23) for f3, d23 in zip(c_f3, c_d23)]
  c_f1 = [f2 + int(d12) for f2, d12 in zip(c_f2, c_d12)]
  tot_4lvl = [sum(c_f1), sum(c_f2), sum(c_f3), sum(int(x) for x in c_g)]
  assert tot_4lvl[0] > tot_4lvl[1] > tot_4lvl[2] > tot_4lvl[3]

  trees_g_all, trees_g_rg, trees_r0_f32, trees_d1_u, d1_r12_m, d1_r12_l = [], ([], [], []), [], [], [], []
  rung_g_tot, seen_lq, off_l, ok_l, emp_l = [0, 0, 0], set(), 0, 0, 0
  for t_idx, tau in enumerate(l_taus):
    rk, rside, q_root = t_idx // 40, int(c_sd[off_l]), int(c_q[off_l])
    lx_r = log2(float(bf_rgs[rk])); qbf_r, qbg_r = lad["qbins_x100"][rk]
    gt, lt = [], []
    for k in range(tau):
      i = off_l + k; sd_i, q_i, nuc_i, tf_i, tg_i = int(c_sd[i]), int(c_q[i]), float(c_nuc[i]), float(c_tf[i]), float(c_tg[i])
      assert q_i not in seen_lq and 0 <= int(c_f3[i]) <= c_f2[i] <= c_f1[i] <= int(c_nuc[i]) and 0 <= int(c_g[i]) <= c_f1[i]
      seen_lq.add(q_i)
      if int(c_dp[i]) >= 1: assert q_i <= (80 * q_root) // 100 < q_root
      nv_r, lq_i = round(log2(float((80 * q_i) // 100)), 2), log2(float(q_i))
      tf_t, tg_t = _buchstab_terms_cached(lx_r, nv_r, tf_i - 3.0), _buchstab_terms_cached(lx_r, nv_r, tg_i - 3.0)
      mf_c, mg_c, bins = (3.5, 1.5, qbf_r) if sd_i == 1 else (4.5, 0.5, qbg_r)
      gt.append(int(c_g[i]))
      lt.append(nuc_i * c_fstar * sum(_eval_buchstab_terms(mf_c * lq_i + cfb / 100.0, lx_r, tf_t) * _eval_buchstab_terms(mg_c * lq_i + log2_u8 + cgb / 100.0, lx_r, tg_t) for cfb, cgb in bins) / 24.0)
    rung_g_tot[rk] += sum(gt); emp_l += sum(1 for gv in gt if gv == 0)
    T_st = next((idx + 1 for idx, gv in enumerate(gt) if gv == 0), tau); assert T_st == tau
    tok = all(gv > 0 for gv in gt); ok_l += int(tok)
    assert Np[s_cap_l] + sum(Np[s_cap_l - s_i] * Dp[s_i - 1] * ((qd - qn) - qd * (1 if gt[s_i - 1] == 0 else 0)) for s_i in range(1, T_st + 1)) == ((Np[s_cap_l - T_st] * Dp[T_st]) if tok else 0)
    tr_g, tr_d1 = [0.0] * 5, [0.0] * 5
    for s_i, (gv, lv) in enumerate(zip(gt, lt), 1):
      w = q_lb ** (s_cap_l - s_i); z = gv / lv; v5 = (w, w * w, w * z, w * z * z, w * (gv / (lv * lv)))
      for j in range(5): tr_g[j] += v5[j]
      if s_i >= 2:
        for j in range(5): tr_d1[j] += v5[j]
        if rk >= 1: d1_r12_m.append(gv); d1_r12_l.append(lv)
    t5 = tuple(tr_g); trees_g_all.append(t5); trees_g_rg[rk].append(t5)
    if rk == 0 and rside == 1: trees_r0_f32.append(t5)
    if tau >= 2 and (rk >= 1 or rside == 1): trees_d1_u.append(tuple(tr_d1))
    off_l += tau
  assert rung_g_tot[0] < rung_g_tot[1] < rung_g_tot[2] and emp_l == 3 and ok_l == 117 and len(lad["wits4"]) == 4
  seen_w_u = set()
  for u_w, bf_w, sd_w, _dp_w, q_w, s_w, t_w, v_w, lpf_w, lpg_w in lad["wits4"]:
    u_w, bf_w, sd_w, q_w = int(u_w), int(bf_w), int(sd_w), int(q_w); seen_w_u.add(u_w); v_wi = [int(x) for x in v_w]
    _verify_deg72_wit(u_w, sd_w, q_w, v_wi, lpf_w, lpg_w, bf_w, bf_w, int(s_w), int(t_w))
    if u_w == -5:
      assert all((_ev_mod(v_wi[:8], sm, pm) - tm * _ev_mod(v_wi[8:], sm, pm)) % pm != 0 for pm, sm, tm in miss_f120 + miss_g120)
  assert seen_w_u == {4, -5, -185, 229}

  g24 = lad["g24_58b"]; lx_g24 = log2(float(g24["bf"])); g24_lams = []
  for i in range(24):
    q_i, nuc_i, tf_i, tg_i = int(g24["q"][i]), float(g24["n_uc"][i]), float(g24["Tf"][i]), float(g24["Tg"][i])
    assert q_i.bit_length() >= 58 and int(g24["G"][i]) >= 7
    nv_r, lq_i = round(log2(float((80 * q_i) // 100)), 2), log2(float(q_i))
    tf_t, tg_t = _buchstab_terms_cached(lx_g24, nv_r, tf_i - 3.0), _buchstab_terms_cached(lx_g24, nv_r, tg_i - 3.0)
    g24_lams.append(nuc_i * C_F4 * sum(_eval_buchstab_terms(4.5 * lq_i + cfb / 100.0, lx_g24, tf_t) * _eval_buchstab_terms(0.5 * lq_i + log2_u8 + cgb / 100.0, lx_g24, tg_t) for cfb, cgb in g24["qbg_x100"]) / 24.0)
  for dp_g, q_gw, s_gw, t_gw, v_gw, lpf_gw, lpg_gw in g24["wits1"]:
    assert int(dp_g) >= 1 and int(q_gw).bit_length() >= 58
    _verify_deg72_wit(-5, 0, int(q_gw), [int(x) for x in v_gw], lpf_gw, lpg_gw, int(g24["bf"]), int(g24["bf"]), int(s_gw), int(t_gw))
  g24_pts = {}
  for lbl_g, idxs_g in (("pooled_24", range(24)), ("g_ctrl_12", [i for i in range(24) if int(g24["is_d1"][i]) == 0]), ("g_d1_12", [i for i in range(24) if int(g24["is_d1"][i]) == 1])):
    pt_g = _boot_iid([int(g24["G"][i]) for i in idxs_g], [g24_lams[i] for i in idxs_g])[0]
    assert pt_g[0] > m0_billed and pt_g[1] < c_tilde_billed
    g24_pts[lbl_g] = [round(pt_g[0], 4), round(pt_g[1], 5)]

  r0_all40_pt = _eval_t(trees_g_rg[0])
  for nm_l, ts_l in (("L_2core_G_pooled120", trees_g_all), ("L_2core_G_rung0_f32", trees_r0_f32), ("L_2core_G_rung1_40", trees_g_rg[1]), ("L_2core_G_rung2_40", trees_g_rg[2]), ("L_2core_G_reached_trees", trees_d1_u)):
    slices.append((nm_l, *_boot_trees(ts_l)))
  slices.append(("L_2core_G_reached_r12_iid", *_boot_iid(d1_r12_m, d1_r12_l)))

  # 4c. Scoped 381b deg-(72, 24) Hurwitz DP check (diagnostic only — excluded from H5-PZ G slices!)
  p381 = tbl["prod381_deg72_twoside_surv"]
  assert p381["schema"] == "h39_381b_deg72_dvor_twoside_surv_v1" and int(p381["B0"]) == 16384
  assert len(p381["S"]) == len(p381["n_uc"]) == len(p381["is_d1"]) == 64
  sc_h, cap_h = 8, int(p381["df_bits"]) * 8
  gr_h = [[0.0] * (cap_h + 1) for _ in range(cap_h + 1)]; gr_h[0][0] = 1.0
  a00 = a10 = a01 = a11 = None
  for ph in _primes_65536():
    if ph > 16384: break
    if ph % 3 != 1 or ph == 13 or 1273 % ph == 0: continue
    e3_h = (ph - 1) // 3
    w1_h = next(w for g_h in range(2, ph) if (w := pow(g_h, e3_h, ph)) != 1)
    s1_raw = int(round(log2(ph) * sc_h))
    s1h, s2h = min(cap_h, s1_raw), min(cap_h, int(round(2.0 * log2(ph) * sc_h)))
    for wh in (w1_h, (-1 - w1_h) % ph):
      hi_p = pgcd_mod(H39, [(W1[0] - wh) % ph] + [x % ph for x in W1[1:]], ph)
      nr_h = len(pgcd_mod(hi_p, _psub(_q4_pow([0, 1, 0, 0], ph, hi_p, ph), [0, 1, 0, 0], ph), ph)) - 1
      if nr_h <= 0: continue
      uwh = (U_BLS * wh) % ph
      ngr = 1 if uwh == 0 else (3 if pow(uwh, e3_h, ph) == 1 else 0)
      cub_p = [(-wh) % ph, wh % ph, (-wh) % ph, 1]
      nfr = 3 * (len(pgcd_mod(cub_p, _psub(ppow_mod([0, 1], e3_h, cub_p, ph), [1], ph), ph)) - 1)
      for _ in range(nr_h):
        if s1_raw < cap_h:
          pf1, pf2 = nfr * (ph - 1) / ((ph + 1) * ph), nfr / ((ph + 1) * ph)
          pg1, pg2 = ngr * (ph - 1) / ((ph + 1) * ph), ngr / ((ph + 1) * ph)
          p0h = 1.0 - (nfr + ngr) / (ph + 1.0)
          for ih in range(cap_h, -1, -1):
            gih = gr_h[ih]
            if not any(gih): continue
            i1, i2 = min(cap_h, ih + s1h), min(cap_h, ih + s2h)
            nf1h, nf2h = gr_h[i1], gr_h[i2]
            for jh in range(cap_h, -1, -1):
              vh = gih[jh]
              if vh < 1e-15: continue
              gih[jh] = vh * p0h
              if pf1:
                if i1 != ih: nf1h[jh] += vh * pf1
                else: gih[jh] += vh * pf1
                if i2 != ih: nf2h[jh] += vh * pf2
                else: gih[jh] += vh * pf2
              if pg1: gih[min(cap_h, jh + s1h)] += vh * pg1; gih[min(cap_h, jh + s2h)] += vh * pg2
        else:
          if a00 is None:
            a00 = sum(gr_h[i][j] for i in range(cap_h) for j in range(cap_h))
            a10 = sum(gr_h[cap_h][j] for j in range(cap_h))
            a01 = sum(gr_h[i][cap_h] for i in range(cap_h))
            a11 = gr_h[cap_h][cap_h]
          pf, pg = nfr / (ph + 1.0), ngr / (ph + 1.0); p0h = 1.0 - pf - pg
          a11 += a10 * pg + a01 * pf; a10 = a10 * (p0h + pf) + a00 * pf; a01 = a01 * (p0h + pg) + a00 * pg; a00 *= p0h
  p_both_381 = gr_h[cap_h][cap_h] if a11 is None else a11
  assert 0.20 < p_both_381 < 0.26
  for w381 in p381["d1_wits_2"]:
    qp3, qc3, cs3, ct3 = int(w381["qp"], 16), int(w381["qc"], 16), int(w381["cs"], 16), int(w381["ct"], 16)
    ab3 = [int(x) for x in w381["ab"]]
    assert _is_ok0_primitive(ab3) and _is_prime(qp3) and _is_prime(qc3) and qc3 <= (4 * qp3) // 5 < qp3
    assert _ev_mod(H39, cs3, qc3) == 0 and (_ev_mod(ab3[:8], cs3, qc3) - ct3 * _ev_mod(ab3[8:], cs3, qc3)) % qc3 == 0
    nf3, ng3 = _exact_norm_deg72_pair(ab3, U_BLS)
    assert ((nf3 if int(w381["p_sd"]) == 1 else ng3) % qp3 == 0) and ((nf3 if int(w381["c_sd"]) == 1 else ng3) % qc3 == 0)
  p381_p = _boot_iid([int(x) for x in p381["S"]], [float(n) * p_both_381 for n in p381["n_uc"]])
  p381_c = _boot_iid([int(p381["S"][i]) for i in range(64) if int(p381["is_d1"][i]) == 0], [float(p381["n_uc"][i]) * p_both_381 for i in range(64) if int(p381["is_d1"][i]) == 0])
  p381_d = _boot_iid([int(p381["S"][i]) for i in range(64) if int(p381["is_d1"][i]) == 1], [float(p381["n_uc"][i]) * p_both_381 for i in range(64) if int(p381["is_d1"][i]) == 1])
  assert len(slices) == 19

  q4_all = [row for a in ("f_ctrl", "f_d1") for row in cc[a]["q4_geom"]]
  m1_all = [int(m) for a in ("f_ctrl", "f_d1") for m in cc[a]["m_F1"]]
  assert len(q4_all) == 40 and all(sum(r) == m for r, m in zip(q4_all, m1_all))
  tot_q4 = sum(m1_all)
  assert tot_q4 == 2716
  pq4 = [sum(r[k] for r in q4_all) / tot_q4 for k in range(4)]
  q4_disp = sum(((r[k] - m * pq4[k]) ** 2) / (m * pq4[k]) for r, m in zip(q4_all, m1_all) for k in range(4)) / 120.0
  assert 0.70 < q4_disp < 1.05

  g_arm_pts = {}
  for g_arm in ("g_ctrl", "g_d1"):
    pt_ga = _boot_iid(cb[g_arm]["m_f4"], [x / 100.0 for x in cb[g_arm]["mu_f1_x100"]])[0]
    assert pt_ga[0] > m0_billed and pt_ga[1] < c_tilde_billed
    g_arm_pts[g_arm] = [round(pt_ga[0], 4), round(pt_ga[1], 5)]

  smap = {}
  for nm, pt, ci_m, ci_c in slices:
    assert pt[0] > m0_billed and pt[1] < c_tilde_billed, (nm, pt)
    assert ci_m[0] > m0_billed and ci_c[1] < c_tilde_billed, (nm, ci_m, ci_c)
    smap[nm] = (pt, ci_m, ci_c)
  min_emp_m0 = round(min(s[1][0] for s in slices), 4)
  max_emp_ct = round(max(s[1][1] for s in slices), 5)
  worst_lcb_m0 = round(min(s[2][0] for s in slices), 4)
  worst_ucb_ct = round(max(s[3][1] for s in slices), 5)
  assert worst_lcb_m0 > m0_billed and worst_ucb_ct < c_tilde_billed

  # 5. Scoped 381b geometry, SPU, and projective-ray checks
  gm = tbl["geom_381b_dvor_exp4"]
  assert gm["estimand_scope"] == "1st_moment_between_lattice_geometry_only"
  gd, w4_Bu, c0, c2 = gm["meta"], gm["w4_Bu"], gm["c0"], gm["c2_x100"]
  assert int(gd["u"]) == U_BLS and int(gd["max_R"]) <= 90 and int(gd["n_rows"]) == len(c0) == len(c2) == 204 and len(w4_Bu) == 4
  _dot16 = lambda u, v: sum(u[i] * sum(G8_T2_S32[i][k] * v[k] for k in range(8)) + u[8 + i] * sum(G8_T2_S32[i][k] * v[8 + k] for k in range(8)) for i in range(8))
  d1_sides, bases_381b = set(), []
  for w, Bu in zip(gd["w4"], w4_Bu):
    q, s, t, side = int(w["q"], 16), int(w["s"], 16), int(w["t"], 16), w["sd"]
    assert _is_prime(q) and _ev_mod(H39, s, q) == 0 and abs(bareiss_det(Bu)) == q
    dg, lam = [1] * 17, [[0] * 16 for _ in range(16)]
    for i in range(16):
      for j in range(i + 1):
        u = _dot16(Bu[i], Bu[j])
        for l in range(j): u = (dg[l + 1] * u - lam[i][l] * lam[j][l]) // dg[l]
        if j < i: lam[i][j] = u
        else: dg[i + 1] = u
      assert dg[i + 1] > 0 and all(abs(2 * lam[i][j]) <= dg[j + 1] for j in range(i))
      if i > 0: assert 10 * (dg[i + 1] * dg[i - 1] + lam[i][i - 1] ** 2) >= 9 * (dg[i] ** 2)
    B_orig = []
    for row in Bu:
      ap = [sum(row[k] * U_L_T2[k][j] for k in range(8)) for j in range(8)]
      bp = [sum(row[8 + k] * U_L_T2[k][j] for k in range(8)) for j in range(8)]
      assert (_ev_mod(ap, s, q) - t * _ev_mod(bp, s, q)) % q == 0
      B_orig.append(ap + bp)
    bases_381b.append((q, side, B_orig))
    if "p" in w:
      d1_sides.add(side); pr = w["p"]
      qp, psd, ab = int(pr["qp"], 16), pr["sd"], [int(x) for x in pr["ab"]]
      assert _is_ok0_primitive(ab) and _is_prime(qp) and q <= (4 * qp) // 5 < qp
      nf_ab, ng_ab = _exact_norm_deg72_pair(ab, U_BLS)
      assert ((nf_ab if psd == "f" else ng_ab) % qp == 0) and ((nf_ab if side == "f" else ng_ab) % q == 0)
  assert d1_sides == {"f", "g"}
  f_r = [c2[i] / 100.0 for i in range(204) if c0[i] == 0]
  f_g = [c2[i] / 100.0 for i in range(204) if c0[i] == 1]
  g_r = [c2[i] / 100.0 for i in range(204) if c0[i] == 2]
  g_g = [c2[i] / 100.0 for i in range(204) if c0[i] == 3]

  rng_p = random.Random(seed ^ 0x5A17D39)
  p4093 = math.prod(p for p in _primes_65536() if p <= 4093)
  live_distinct_pairs = live_shared_gt4093 = max_proj_det_qbits = 0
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
      if any(mul_h39_z(v[:8], w[8:]) == mul_h39_z(w[:8], v[8:]) for w, _ in vecs): continue
      nf_v, ng_v = _exact_norm_deg72_pair(v, U_BLS)
      assert (nf_v % q_b == 0) if sd_b == "f" else (ng_v % q_b == 0)
      rf_v = nf_v // q_b if sd_b == "f" else nf_v
      while (g := math.gcd(rf_v, p4093)) > 1: rf_v //= g
      vecs.append((v, rf_v))
    for i in range(8):
      for j in range(i + 1, 8):
        ab_ij, ab_ji = mul_h39_z(vecs[i][0][:8], vecs[j][0][8:]), mul_h39_z(vecs[j][0][:8], vecs[i][0][8:])
        nm_d = abs(norm_h39_z([ab_ij[k] - ab_ji[k] for k in range(8)]))
        assert nm_d > 0 and nm_d % q_b == 0
        max_proj_det_qbits = max(max_proj_det_qbits, (nm_d // q_b).bit_length())
        live_distinct_pairs += 1
        if math.gcd(vecs[i][1], vecs[j][1]) > 1: live_shared_gt4093 += 1
  assert live_distinct_pairs == 56 and live_shared_gt4093 <= 2 and max_proj_det_qbits <= 128

  s381 = tbl["real_381b_deg72_dq80_spu"]
  assert int(s381["n_lattices"]) == 12 and int(s381["n_vectors"]) == int(s381["n_prim"]) == 3072
  spu381_r = {t: round((int(s381["hits_by_thr"][t][2]) / 3072.0) / (_spu(float(t), 14.0) ** 2), 5) for t in ("28", "35", "42", "49")}
  assert all(r <= 0.46 for r in spu381_r.values())

  vt = tbl["h39_prod_variance_transfer"]
  assert int(vt["U_BLS"]) == U_BLS and int(vt["pair_dep_n_lattices"]) == 128 and int(vt["between_n_ctrl_ideals"]) >= 1000
  cl_f, cl_g = float(vt["c_loc_prod_bridge"]["Nf"]["pop_weighted_c_loc"]), float(vt["c_loc_prod_bridge"]["Ng"]["pop_weighted_c_loc"])
  drs = vt["distinct_ray_audit_140"]["summaries"]
  assert cl_f < 0.0 and cl_g < 0.0 and drs["ctrl_all_128"]["gcd_f"] == "0/1024" and drs["d1_real_6"]["gcd_f"] == "0/48"
  sp_b = vt["between_summary_pooled"]
  assert int(sp_b["total_collapsed_below_floor"]) == 0 and float(sp_b["max_c_between_qadj_debiased"]) <= 3.0e-5
  fano_r = [float(r["fano_mu_adj"]) for r in vt["deg72_3rung_fano_scaling"]["rungs"] if "fano_mu_adj" in r]
  assert len(fano_r) == 3 and fano_r[0] > fano_r[1] > fano_r[2] and max(fano_r) < h_shot

  a_pt, a_cim, a_cic = smap["A_bfs48_q80s"]
  lg_p, lg_r0f, lg_r1, lg_r2 = smap["L_2core_G_pooled120"], smap["L_2core_G_rung0_f32"], smap["L_2core_G_rung1_40"], smap["L_2core_G_rung2_40"]
  lg_d1t, lg_d1i = smap["L_2core_G_reached_trees"], smap["L_2core_G_reached_r12_iid"]
  geom_f_rat = (sum(f_r) / len(f_r)) / (sum(f_g) / len(f_g))
  geom_g_rat = (sum(g_r) / len(g_r)) / (sum(g_g) / len(g_g))

  _rc = lambda ms_l, ls_l: (len(ms_l), sum(ls_l) / len(ms_l), _boot_iid(ms_l, ls_l)[0][1])
  rungs5 = [
    _rc([int(m) for a in ("g_ctrl", "g_d1") for m in cb[a]["m_f4"]], [x / 100.0 for a in ("g_ctrl", "g_d1") for x in cb[a]["mu_f1_x100"]]),
    _rc([int(m) for a in ("f_ctrl", "f_d1") for m in cb[a]["m_f4"]], [x / 100.0 for a in ("f_ctrl", "f_d1") for x in cb[a]["mu_f1_x100"]]),
    (59, sum(lams_ret) / 59.0, a_pt[1]),
    _rc([int(m) for a in cc for m in cc[a]["m_F4"]], [x / 100.0 for a in cc for x in cc[a]["mu_F4_x100"]]),
    _rc(ms_e110, ls_e110),
  ]
  sw5 = sum(r[0] for r in rungs5); mx5 = sum(r[0] * r[1] for r in rungs5) / sw5; my5 = sum(r[0] * r[2] for r in rungs5) / sw5
  wls_slope = sum(r[0] * (r[1] - mx5) * (r[2] - my5) for r in rungs5) / sum(r[0] * (r[1] - mx5) ** 2 for r in rungs5)
  assert sw5 == 511 and wls_slope <= 0.0

  _rd = lambda s_e: ([round(s_e[0][0], 4), round(s_e[0][1], 5)], [round(s_e[1][0], 4), round(s_e[2][1], 5)])
  p_lg, ci_lg = _rd(lg_p); pr0_f, cir0_f = _rd(lg_r0f); pr1_g, cir1_g = _rd(lg_r1); pr2_g, cir2_g = _rd(lg_r2)
  pd1_t, cid1_t = _rd(lg_d1t); pd1_i, cid1_i = _rd(lg_d1i)
  assert r0_all40_pt[1] > pr1_g[1] > pr2_g[1] > a_pt[1] and cir1_g[1] > cir2_g[1] > a_cic[1]
  p3_all, ci3_all = _rd(p381_p); p3_ct, ci3_ct = _rd(p381_c); p3_d1, ci3_d1 = _rd(p381_d)
  pb_4, cib_4 = _rd(smap["B_hm400_pooled_m_f4"]); _, cid_4 = _rd(smap["B_hm400_d1_m_f4"])
  pc_4, cic_4 = _rd(smap["C_hm95_pooled_F4"]); pd_4, cid_e = _rd(smap["D_ext20_pooled_F4"]); pe_4, cie_4 = _rd(smap["E_hm110_pooled_F4"])
  return {
    "ok": True, "unbiased_shot_subtraction_H_sub": 1.0, "forward_billed_H_shot": h_shot, "pure_G_only_in_slices": True,
    "ok0_primitive_reconciled": {"base_primitive": round(float(om_law["base_primitive"]), 6), "counted_fraction_CF": round(float(om_law["counted_fraction"]), 6), "nonunit_scaling_rejected": True},
    "bootstrap_reps": boot_reps, "n_slices_bootstrapped": len(slices), "worst_empirical_point": [min_emp_m0, max_emp_ct], "worst_2sided_95ci": [worst_lcb_m0, worst_ucb_ct],
    "deg72_2core_stopped_ladder": {"n_trees": 120, "n_succ_trees": ok_l, "n_visits": n_vis_l, "empty_visits": emp_l, "c_fstar": round(c_fstar, 6), "totals_4lvl": tot_4lvl, "q12_tel_zero": True, "wits4_4seed": 4, "rung_G": rung_g_tot, "G_pooled120": [p_lg, ci_lg], "G_r0_all40_pt": [round(r0_all40_pt[0], 4), round(r0_all40_pt[1], 5)], "G_r0_f32": [pr0_f, cir0_f], "G_r1_40": [pr1_g, cir1_g], "G_r2_40": [pr2_g, cir2_g], "G_d1_trees": [pd1_t, cid1_t], "G_d1_r12_iid": [pd1_i, cid1_i], "g24_58b": g24_pts},
    "cohort_a_bfs48_highlam": {"n_trees": 48, "n_visits": 59, "n_succ_trees": n_succ_trees, "lam_min_max": [round(min(lams_ret), 3), round(max(lams_ret), 3)], "q80_tel_zero": True, "point_H100": [round(a_pt[0], 4), round(a_pt[1], 5)], "ci95_m0": [round(a_cim[0], 4), round(a_cim[1], 4)], "ci95_ct": [round(a_cic[0], 5), round(a_cic[1], 5)], "wits4": 4},
    "cohort_b_hm400": {"n_orbits": 400, "pooled_f4": [pb_4, cib_4], "d1_f4_ci95": cid_4, "g_arm_pts": g_arm_pts},
    "cohort_c_hm95": {"n_orbits": 40, "pooled_F4": [pc_4, cic_4], "q4_rels": tot_q4, "q4_chi2_df120": round(q4_disp, 4)},
    "cohort_d_ext20": {"n_orbits": 20, "pooled_F4": [pd_4, cid_e]},
    "cohort_e_hm110": {"n_orbits": 12, "mean_Lam": round(sum(ls_e110) / 12.0, 2), "pooled_F4": [pe_4, cie_4], "wits2": 2},
    "scoped_381b_diagnostics": {"c_loc_prod": [cl_f, cl_g], "ok0_prim_pairs": live_distinct_pairs, "shared_gt4093": live_shared_gt4093, "max_proj_det_qbits": max_proj_det_qbits, "dq80_spu": spu381_r, "between_max_c": float(sp_b["max_c_between_qadj_debiased"]), "wls_511_slope": round(wls_slope, 7), "deg72_fano": fano_r, "geom_1st_mom": [round(geom_f_rat, 5), round(geom_g_rat, 5)], "prod381_surv64": {"n_balls": 64, "n_vecs": sum(int(x) for x in p381["n_uc"]), "n_surv": sum(int(x) for x in p381["S"]), "hurwitz_p": round(p_both_381, 5), "wits2": 2, "pooled": [p3_all, ci3_all], "ctrl": [p3_ct, ci3_ct], "d1": [p3_d1, ci3_d1]}},
  }
