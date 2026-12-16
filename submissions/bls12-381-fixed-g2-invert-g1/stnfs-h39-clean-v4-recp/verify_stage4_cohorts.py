"""verify_stage4_cohorts.py — Stage-4 lattice certs, H-EB1 calibration, H5-PZ, 381b transfer, and Cohorts A..E bootstrap."""
from __future__ import annotations

from decimal import Decimal, localcontext
from fractions import Fraction as Fr
import functools
import math
from math import ceil, floor, log, log1p, log2
import random

from verify_algebra_and_kernels import H39, P_BLS, U_BLS, W1, bareiss_det, mul_h39_z, norm_h39_z, pgcd_mod
from verify_global_sm import (
  _assert_bf_smooth_live,
  _brent_split,
  _buchstab_terms_cached,
  _ev_mod,
  _eval_buchstab_terms,
  _exact_norm_deg72_pair,
  _is_prime,
  _p65536_prod,
  _primes_65536,
  _rho_mid_15,
)


def _is_ok0_primitive(ab: list[int]) -> bool:
  """True iff (a, b) generates the unit ideal (1) in monogenic O_{K_0} = Z[y]/(H_39(y))."""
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


def _leading_minors_int(M) -> list[int]:
  n, A, prev, out = len(M), [list(row) for row in M], 1, []
  for k in range(n):
    pk = A[k][k]; out.append(pk)
    for i in range(k + 1, n):
      aik = A[i][k]
      for j in range(k + 1, n): A[i][j] = (A[i][j] * pk - aik * A[k][j]) // prev
    prev = pk
  return out


def _is_pd_int_sylvester(M, shift_num: int, shift_den: int, sign: int = 1) -> bool:
  n = len(M)
  A = [[sign * (shift_den * M[i][j] - (shift_num if i == j else 0)) for j in range(n)] for i in range(n)]
  prev = 1
  for k in range(n):
    pk = A[k][k]
    if pk <= 0: return False
    for i in range(k + 1, n):
      aik = A[i][k]
      for j in range(k + 1, n): A[i][j] = (A[i][j] * pk - aik * A[k][j]) // prev
    prev = pk
  return True


def _dec_log2_bounds(num: int, den: int) -> tuple[float, float]:
  with localcontext() as ctx:
    ctx.prec = 50
    fv = float((Decimal(num) / Decimal(den)).ln() / Decimal(2).ln())
    return math.nextafter(fv, -math.inf), math.nextafter(fv, math.inf)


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


def _cp95_full_is_valid_lb(n: int, g_num: int, g_den: int) -> bool:
  """True iff g_num / g_den <= (1/20)^(1/n), the exact Clopper-Pearson 95% lower bound for n/n."""
  return 20 * (g_num ** n) <= (g_den ** n)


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

  # H-EB1 2-pillar calibration: 381-bit Murphy-alpha + 14,596 post-LLL multi-gate retained-FB smoothness norms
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
  return {
    "ok": True, "uses_bkz": False, "lll_boot48_ir": lll_ir,
    "kappa_weyl_ub": round(float(lmax_ub / lmin_lb), 6), "gt_2048_in_2269_2369": 2048,
    "heb1_pillar1_381b_alpha_B16": float(p1["by_cutoff"]["B16_65536"]["alpha_boot48_emp"]),
    "heb1_pillar1_381b_se_alg_B16": float(p1["by_cutoff"]["B16_65536"]["se_alg_bits"]),
    "heb1_pillar2_n_b0": n_b0_tot, "heb1_pillar2_sum_obs": sum_obs, "heb1_pillar2_sum_model": round(sum_mod, 2),
    "heb1_pillar2_pooled_obs_over_model": round(pooled_om, 4),
    "heb1_pillar2_min_obs_over_model": round(min_om, 4), "heb1_pillar2_min_b0_over_ctrl": round(min_bc, 4),
  }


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
  """Verify G8_T2_S32 = round(32*G_L), det(U_L_T2) == +1, Sylvester PD + Weyl margin, and 16D Bareiss LLL node bounds."""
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
  """Verify Unified D_Vor = V_Vor^lex cap W60^+ (m_u = 1 adaptive-precision 6-pair + 120/120 5x5 Bareiss PD)."""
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
    for a_ce, b_ce in (([13 * (10 ** 39), -1, 0, 0, 0, 0, 0, 0], [0] * 8), ([13 * (10 ** 67), 1, 0, 0, 0, 0, 0, 0], [1] + [0] * 7), ([13 * (10 ** 67), -1, 0, 0, 0, 0, 0, 0], [1] + [0] * 7), ([1] + [0] * 7, [0] * 8), ([0] * 8, [1] + [0] * 7), (Z6, [0] * 8)):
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


def _det_5g_scap_max_w(LX: float, n1: float, iA_b: int, kA: int, mb: int, g_idx_tau: list[tuple[int, float]], w_m: list[float], s_m: list[float], s_cap: int) -> float:
  h = (n1 - LX) / float(mb); gs = sorted(g_idx_tau, key=lambda t: t[0])
  ks = [g[0] for g in gs] + [iA_b, mb]; taus = [g[1] for g in gs] + [gs[-1][1]]; G = len(gs)
  band_items = []
  for g in range(G + 1):
    grp: dict[int, list] = {}
    for k in range(ks[g], ks[g + 1]):
      sv = int(round(s_m[k]))
      if sv not in grp: grp[sv] = [k, w_m[k]]
      else: grp[sv][0] = min(grp[sv][0], k); grp[sv][1] = max(grp[sv][1], w_m[k])
    band_items.append(sorted([(sv, v[0], v[1]) for sv, v in grp.items()], key=lambda x: -x[0]))
  def _prune(pts):
    if len(pts) <= 1: return pts
    pts.sort(key=lambda x: (x[0], -x[1])); out, bw = [], -1.0
    for b, w in pts:
      if w > bw + 1e-18: out.append((b, w)); bw = w
    return out
  st: dict[tuple[int, int], list[tuple[float, float]]] = {(0, 0): [(0.0, 0.0)]}
  for sv, k_min, wk in band_items[G]:
    lo_b = LX + k_min * h
    if sv <= s_cap and lo_b <= taus[G - 1] + 1e-9: st.setdefault((0, sv), []).append((lo_b, wk))
  st = {k: _prune(v) for k, v in st.items()}
  for g in range(G - 1, -1, -1):
    tau_g = taus[g]
    for sv, k_min, wk in band_items[g]:
      lo_b = LX + k_min * h; nxt: dict[tuple[int, int], list[tuple[float, float]]] = {}
      for (cA, su), pts in st.items():
        for b_ab, w_ab in pts:
          rem_b = tau_g - b_ab
          if rem_b < -1e-9: continue
          mc = min(kA - cA, (s_cap - su) // max(1, sv), int(floor((rem_b + 1e-9) / lo_b)))
          for c in range(mc + 1): nxt.setdefault((cA + c, su + c * sv), []).append((b_ab + c * lo_b, w_ab + c * wk))
      st = {k: _prune(v) for k, v in nxt.items()}
    st = {k: v for k, pts in st.items() if (v := [(b, w) for b, w in pts if b <= tau_g + 1e-9])}
  return max((w for pts in st.values() for _, w in pts), default=0.0)


def eval_h5_pz_from_roots(
  boot_1_u: float, d_root_1_u: float, lam_min_24: float, max_em: float,
  s_cap: int, m_0: float, c_tilde: float, h_shot: float,
  p_floor_s: str, K_retry_ovr: int | None = None,
) -> dict:
  """Exact-Fraction 6-line stopped-visit q^{S_det} telescoping + H5-PZ second-moment renewal."""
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
  return {
    "feasible": True, "m_0": m_0, "c_tilde": c_tilde, "H_shot": h_shot,
    "shot_ub": float(shot_ub), "kappa_ub": float(kap_ub), "p_pz_ub": float(p_pz_ub),
    "em_ub": float(em_ub), "p_slot_ub": float(p_slot_ub), "q_lb": float(q_f),
    "S_det": s_cap, "a_min": float(a_min_f), "K_retry": kr,
    "s_K_lb": ((sk_f.numerator * 10 ** 8) // sk_f.denominator) / 1e8,
    "s_K2_lb": ((sk2_f.numerator * 10 ** 8) // sk2_f.denominator) / 1e8,
    "e_runs_ub": ceil(er_ub * 1e6) / 1e6,
    "boot_1_u_log2": round(log2(boot_1_u), 6), "D_root_1_u_log2": round(log2(d_root_1_u), 6),
    "boot_u_ub": ceil(boot_u_exact * 1e6) / 1e6, "sub_u_ub": ceil(sub_u_exact * 1e6) / 1e6,
    "two_u_ub": ceil(two_u_exact * 1e6) / 1e6, "two_u_chg": ceil((two_u_exact + 0.0005) * 1e4) / 1e4,
  }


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
  """Recompute Lam_ret & Lam_an from raw integer rows, exact q^80 & q^12 stopped-visit telescoping,
    O_{K_0}-primitivity, multi-seed u in {4,-5,-185,229}, exp4 d1+d2 trees, and 16-slice 95% bootstrap live."""
  if sp_fns is None:
    from verify_stage4 import _smooth_part_upper, _ss_lower_ord, _ss_upper2_ord, _surv_upper
    sp_fns = (_smooth_part_upper, _surv_upper, _ss_upper2_ord, _ss_lower_ord)
  _spu, _su, _ssu, _ssl = sp_fns

  # 0. Exact O_{K_0}-primitivity reconciliation with omitted_law + planted nonunit scaling test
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

  # 1. Reconstruct Lam_ret live from primitive (q, n_uc, Tf, Tg) columns (zero stored Lam floats)
  C_F4 = (1.0 - 12.0 / 547.0) * (1.0 - 12.0 / 991.0) * (1.0 - 12.0 / 1117.0) * (1.0 - 12.0 / 1237.0)
  log2_u8, lx_bfs, r_mid = 8.0 * log2(5.0), log2(float(ca["bf_f"])), _rho_mid_15()
  qbf = [(c / 100.0, g / 100.0, w / 100000.0) for c, g, w in ca["qbf"]]
  lams_ret = []
  for i in range(59):
    assert int(vc[1][i]) == 1 and int(vc[7][i]) == 0 and int(vc[6][i]) >= 31
    q, n_uc, Tf, Tg = int(vc[2][i]), int(vc[3][i]), float(vc[4][i]), float(vc[5][i])
    nv_r, lq = round(log2(float((80 * q) // 100)), 2), log2(float(q))
    tf_t = _buchstab_terms_cached(lx_bfs, nv_r, Tf - 3.0)
    tg_t = _buchstab_terms_cached(lx_bfs, nv_r, Tg - 3.0)
    pr = sum(wb * _eval_buchstab_terms(3.5 * lq + cfb, lx_bfs, tf_t, r_mid) * _eval_buchstab_terms(1.5 * lq + log2_u8 + cgb, lx_bfs, tg_t, r_mid) for cfb, cgb, wb in qbf)
    lams_ret.append(float(n_uc) * pr * C_F4)
  assert 59.0 <= min(lams_ret) and max(lams_ret) <= 78.0

  # 2. Exact integer-cleared Fraction pathwise stopped-visit q^80 telescoping across all 48 trees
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

  # 4. Unbiased H_sub = 1.00 factorial-moment estimator + deterministic B=1000 live 2-sided 95% bootstrap
  lo_idx, hi_idx, _S44, _M64 = int(0.025 * boot_reps), int(0.975 * boot_reps), float(1 << 44), (1 << 64) - 1
  _IS44 = 1.0 / _S44
  def _eval_t(ts):
    sw = sum(x[0] for x in ts); sw2 = sum(x[1] for x in ts); sz = sum(x[2] for x in ts); sz2 = sum(x[3] for x in ts); ssh = sum(x[4] for x in ts)
    ez = sz / sw; vx = max(0.0, (sz2 / sw - ez * ez) * ((sw * sw) / (sw * sw - sw2)))
    return ez, (vx - 1.0 * (ssh / sw)) / (ez * ez)
  def _boot_trees(ts):
    pt, rng, n = _eval_t(ts), random.Random(seed), len(ts)
    p5 = [(round(x[0] * _S44) << 256) | (round(x[1] * _S44) << 192) | (round(x[2] * _S44) << 128) | (round(x[3] * _S44) << 64) | round(x[4] * _S44) for x in ts]
    ezs, cts = [], []
    for _ in range(boot_reps):
      s = sum(rng.choices(p5, k=n))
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
    ezs, cts = [], []
    for _ in range(boot_reps):
      s = sum(rng.choices(p3, k=n))
      sz, sz2, ssh = (s >> 128) * _IS44, ((s >> 64) & _M64) * _IS44, (s & _M64) * _IS44
      ez = sz / n; vx = max(0.0, (sz2 - n * ez * ez) / (n - 1))
      ezs.append(ez); cts.append((vx - (ssh / n)) / (ez * ez))
    ezs.sort(); cts.sort()
    return pt, (ezs[lo_idx], ezs[hi_idx]), (cts[lo_idx], cts[hi_idx])

  slices = [("A_bfs48_q80s", *_boot_trees(trees_a))]
  cb = tbl["cohort_b_hm400"]["cols_by_arm"]
  for fk in ("m_f1", "m_f4"):
    slices.append((f"B_hm400_pooled_{fk}", *_boot_iid([m for a in ("f_ctrl", "f_d1", "g_ctrl", "g_d1") for m in cb[a][fk]], [x / 100.0 for a in ("f_ctrl", "f_d1", "g_ctrl", "g_d1") for x in cb[a]["mu_f1_x100"]])))
    slices.append((f"B_hm400_d1_{fk}", *_boot_iid([m for a in ("f_d1", "g_d1") for m in cb[a][fk]], [x / 100.0 for a in ("f_d1", "g_d1") for x in cb[a]["mu_f1_x100"]])))
    slices.append((f"B_hm400_f_only_{fk}", *_boot_iid([m for a in ("f_ctrl", "f_d1") for m in cb[a][fk]], [x / 100.0 for a in ("f_ctrl", "f_d1") for x in cb[a]["mu_f1_x100"]])))
  cc = tbl["cohort_c_hm95"]["cols_by_arm"]
  for fk in ("F1", "F4"):
    slices.append((f"C_hm95_pooled_{fk}", *_boot_iid([m for a in cc for m in cc[a][f"m_{fk}"]], [x / 100.0 for a in cc for x in cc[a][f"mu_{fk}_x100"]])))
    slices.append((f"C_hm95_f_d1_{fk}", *_boot_iid(cc["f_d1"][f"m_{fk}"], [x / 100.0 for x in cc["f_d1"][f"mu_{fk}_x100"]])))
  ce = tbl["cohort_d_ext20"]["cols_by_arm"]
  slices.append(("D_ext20_pooled_F4", *_boot_iid([m for a in ce for m in ce[a]["m_F4"]], [x / 100.0 for a in ce for x in ce[a]["mu_F1_x100"]])))

  # Cohort E (hm110): 12 exact deg-(72, 24) 54-bit-q orbits at mean Lambda = 112.96 + 2 Brent witnesses
  c110 = tbl["cohort_e_hm110"]
  orb110, wits110 = c110["orbits_12"], c110["wits2"]
  assert len(orb110) == 12 and len(wits110) == 2
  ms_e110, ls_e110 = [int(r[3][3]) for r in orb110], [int(r[2]) / 100.0 for r in orb110]
  assert all(int(r[1]).bit_length() >= 53 and int(r[3][3]) >= 58 for r in orb110)
  slices.append(("E_hm110_pooled_F4", *_boot_iid(ms_e110, ls_e110)))
  for w2 in wits110:
    assert int(w2["q"]).bit_length() >= 53
    _verify_deg72_wit(-5, 1, int(w2["q"]), [int(x) for x in w2["ab"]], w2["lpf"], w2["lpg"], 1 << 24, 1, int(w2["s"]), int(w2["t"]), int(w2["nB"]))

  # 4b. Multi-step (s=1..12) 640-tree (2,458-visit incl. 216 empty stopping visits) raw-row stopped-visit replay
  st6 = tbl["stopped_trees_640_raw"]
  st_taus, st_sd, st_lq20, st_g = st6["taus"], st6["side_f"], st6["lq_x20"], st6["G"]
  s_cap6, cb6, cf6 = int(st6["S_cap"]), float(st6["ball_pts"]), float(st6["cf_h39"])
  assert len(st_taus) == 640 and sum(st_taus) == len(st_sd) == len(st_lq20) == len(st_g) == 2458 and s_cap6 == 12
  sb6, lu8_6 = log2(cb6), 8.0 * log2(float(st6["u_g"]))
  cf_u6_s, cg_u24_s, w24_s = st6["cf_u6"], st6["cg_u24"], st6["w24"]
  lam6_c: dict[tuple[int, int], float] = {}
  def _lam6(sd_b: int, lq20_v: int) -> float:
    key = (sd_b, lq20_v)
    if (v := lam6_c.get(key)) is not None: return v
    lq = lq20_v / 20.0; qa = 2.0 ** lq; nv = log2(max(1025.0, min(0.80 * qa, qa ** 0.80)))
    cr = (lq + sb6) / 16.0; sf, sg = (lq if sd_b else 0.0), (0.0 if sd_b else lq)
    pfs = [_ssl(24.0 * cr + cf_v - sf, 10.0, nv, 24, 1, 0, 24, 0.0) for cf_v in cf_u6_s]
    acc = sum(w24_s[jb] * pfs[jb // 4] * _ssl(8.0 * cr + lu8_6 + cg_u24_s[jb] - sg, 10.0, nv, 24, 1, 0, 24, 0.0) for jb in range(24))
    val = (cb6 / 3.0) * cf6 * acc; lam6_c[key] = val; return val
  st_lams = [_lam6(int(sd_b), int(lqv)) for sd_b, lqv in zip(st_sd, st_lq20)]
  ts6_all, ts6_f, ts6_g, off6, ok6, emp6 = [], [], [], 0, 0, 0
  for tau in st_taus:
    gt = [int(st_g[off6 + k]) for k in range(tau)]
    lt = [st_lams[off6 + k] for k in range(tau)]
    sdt = [int(st_sd[off6 + k]) for k in range(tau)]
    off6 += tau
    emp6 += sum(1 for gv in gt if gv == 0)
    T_st = next((idx + 1 for idx, gv in enumerate(gt) if gv == 0), tau)
    tok = all(gv > 0 for gv in gt)
    if tok: ok6 += 1
    lhs6 = Np[s_cap6] + sum(Np[s_cap6 - s_i] * Dp[s_i - 1] * ((qd - qn) - qd * (1 if gt[s_i - 1] == 0 else 0)) for s_i in range(1, T_st + 1))
    assert lhs6 == ((Np[s_cap6 - T_st] * Dp[T_st]) if tok else 0)
    ap, af, ag = [0.0] * 5, [0.0] * 5, [0.0] * 5
    for s_i, (gv, lv, sdb) in enumerate(zip(gt, lt, sdt), 1):
      w = q_lb ** (s_cap6 - s_i); z = gv / lv; sh = gv / (lv * lv)
      for ac in (ap, (af if sdb else ag)):
        ac[0] += w; ac[1] += w * w; ac[2] += w * z; ac[3] += w * z * z; ac[4] += w * sh
    ts6_all.append(tuple(ap))
    if af[0] > 0.0: ts6_f.append(tuple(af))
    if ag[0] > 0.0: ts6_g.append(tuple(ag))
  assert ok6 == 424 and emp6 == 216
  cfl6, cgl6 = [float(x) for x in st6["box_lo"]]
  for sd_w, q_w, n1w, n2w, n3w, n4w, s1w, s2w, s3w, s4w in st6["live_wits_4"]:
    q_wi = int(q_w); nb_w = max(1025, min((80 * q_wi) // 100, int(q_wi ** 0.80)))
    nv_w, lq_w = log2(float(nb_w)), log2(float(q_wi)); cr_w = (lq_w + sb6) / 16.0
    nfl_w = 24.0 * cr_w + cfl6 - (lq_w if sd_w == "f" else 0.0); ngl_w = 8.0 * cr_w + lu8_6 + cgl6 - (lq_w if sd_w == "g" else 0.0)
    l1 = _spu(nfl_w - (nv_w + 3.0), 10.0) * _spu(ngl_w - (nv_w + 3.0), 10.0)
    p0f, p0g, ptf, ptg = _su(nfl_w, 10.0, nv_w), _su(ngl_w, 10.0, nv_w), _su(nfl_w, 10.0, nv_w + 3.0), _su(ngl_w, 10.0, nv_w + 3.0)
    l2, l3, l4 = ptf * ptg, ptf * p0g, p0f * p0g
    assert max(abs(l1 - s1w), abs(l2 - s2w), abs(l3 - s3w), abs(l4 - s4w)) < 1e-4 and max(l1, l2, l3, l4) < 0.90
    prh = _ssu(max(2, int(floor(nfl_w))), 10.0, nv_w, 24, 1, 0, 24, 0.0) * _ssu(max(2, int(floor(ngl_w))), 10.0, nv_w, 24, 1, 0, 24, 0.0)
    assert all(int(nj) / (cb6 * (sj + prh)) < 0.05 for nj, sj in ((n1w, l1), (n2w, l2), (n3w, l3), (n4w, l4)))
  slices.append(("S_stop640_pooled", *_boot_trees(ts6_all)))
  slices.append(("S_stop640_f", *_boot_trees(ts6_f)))
  slices.append(("S_stop640_g", *_boot_trees(ts6_g)))

  q4_all = [row for a in ("f_ctrl", "f_d1") for row in cc[a]["q4_geom"]]
  m1_all = [int(m) for a in ("f_ctrl", "f_d1") for m in cc[a]["m_F1"]]
  assert len(q4_all) == 40 and all(sum(r) == m for r, m in zip(q4_all, m1_all))
  tot_q4 = sum(m1_all)
  assert tot_q4 == 2716
  pq4 = [sum(r[k] for r in q4_all) / tot_q4 for k in range(4)]
  q4_disp = sum(((r[k] - m * pq4[k]) ** 2) / (m * pq4[k]) for r, m in zip(q4_all, m1_all) for k in range(4)) / 120.0
  assert 0.70 < q4_disp < 1.05

  # Also verify low-yield g_ctrl / g_d1 single-arm point estimates in hm400 sit strictly inside (m0_billed, c_tilde_billed)
  g_arm_pts = {}
  for g_arm in ("g_ctrl", "g_d1"):
    ms_g, ls_g = cb[g_arm]["m_f4"], [x / 100.0 for x in cb[g_arm]["mu_f1_x100"]]
    zs_g = [m / l for m, l in zip(ms_g, ls_g)]; ez_g = sum(zs_g) / len(zs_g)
    vx_g = sum((z - ez_g) ** 2 for z in zs_g) / (len(zs_g) - 1)
    ct_g = (vx_g - sum(m / (l * l) for m, l in zip(ms_g, ls_g)) / len(zs_g)) / (ez_g * ez_g)
    assert ez_g > m0_billed and ct_g < c_tilde_billed
    g_arm_pts[g_arm] = [round(ez_g, 4), round(ct_g, 5)]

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

  # 5. Scoped 381-bit U_BLS 1st-moment geometry, D_Q(80) SPU, and O_{K_0}-primitive projective-ray check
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

  # Live 381-bit U_BLS O_{K_0}-primitive projective-ray uniqueness & prime-sharing (> 4093) check
  rng_p = random.Random(seed ^ 0x5A17D39)
  p4093 = math.prod(p for p in _primes_65536() if p <= 4093)
  live_distinct_pairs = live_shared_gt4093 = 0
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
        assert mul_h39_z(vecs[i][0][:8], vecs[j][0][8:]) != mul_h39_z(vecs[j][0][:8], vecs[i][0][8:])
        live_distinct_pairs += 1
        if math.gcd(vecs[i][1], vecs[j][1]) > 1: live_shared_gt4093 += 1
  assert live_distinct_pairs == 56 and live_shared_gt4093 <= 2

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
  fb17 = tbl["v17_detcap_box_calib"]["real_381b_deg1_fb_p16384"]
  assert float(fb17["prod_512"]["c_tilde_fb_95ub"]) <= 0.01 and float(fb17["reach_f"]["c_tilde_fb_95ub"]) <= 0.01
  fano_r = [float(r["fano_mu_adj"]) for r in vt["deg72_3rung_fano_scaling"]["rungs"] if "fano_mu_adj" in r]
  assert len(fano_r) == 3 and fano_r[0] > fano_r[1] > fano_r[2] and max(fano_r) < h_shot

  a_pt, a_cim, a_cic = smap["A_bfs48_q80s"]
  s6_p, s6_f, s6_g = smap["S_stop640_pooled"], smap["S_stop640_f"], smap["S_stop640_g"]
  geom_f_rat = (sum(f_r) / len(f_r)) / (sum(f_g) / len(f_g))
  geom_g_rat = (sum(g_r) / len(g_r)) / (sum(g_g) / len(g_g))

  # 5-rung WLS scale trend across 511 exact deg-(72, 24) visits (mean Lambda 7.91 -> 112.96)
  def _rung_ct(ms_l, ls_l):
    n_l = len(ms_l); zs_l = [m / l for m, l in zip(ms_l, ls_l)]; ez_l = sum(zs_l) / n_l
    vx_l = max(0.0, sum((z - ez_l) ** 2 for z in zs_l) / (n_l - 1))
    return (n_l, sum(ls_l) / n_l, (vx_l - sum(m / (l * l) for m, l in zip(ms_l, ls_l)) / n_l) / (ez_l * ez_l))
  rungs5 = [
    _rung_ct([int(m) for a in ("g_ctrl", "g_d1") for m in cb[a]["m_f4"]], [x / 100.0 for a in ("g_ctrl", "g_d1") for x in cb[a]["mu_f1_x100"]]),
    _rung_ct([int(m) for a in ("f_ctrl", "f_d1") for m in cb[a]["m_f4"]], [x / 100.0 for a in ("f_ctrl", "f_d1") for x in cb[a]["mu_f1_x100"]]),
    (59, sum(lams_ret) / 59.0, a_pt[0]),
    _rung_ct([int(m) for a in cc for m in cc[a]["m_F4"]], [x / 100.0 for a in cc for x in cc[a]["mu_F4_x100"]]),
    _rung_ct(ms_e110, ls_e110),
  ]
  rungs5[2] = (59, sum(lams_ret) / 59.0, a_pt[1])
  sw5 = sum(r[0] for r in rungs5)
  mx5 = sum(r[0] * r[1] for r in rungs5) / sw5
  my5 = sum(r[0] * r[2] for r in rungs5) / sw5
  wls_slope = sum(r[0] * (r[1] - mx5) * (r[2] - my5) for r in rungs5) / sum(r[0] * (r[1] - mx5) ** 2 for r in rungs5)
  assert sw5 == 511 and wls_slope <= 0.0

  _rd = lambda s_e: ([round(s_e[0][0], 4), round(s_e[0][1], 5)], [round(s_e[1][0], 4), round(s_e[2][1], 5)])
  p_s6, ci_s6 = _rd(s6_p); pf_s6, cif_s6 = _rd(s6_f); pg_s6, cig_s6 = _rd(s6_g)
  pb_4, cib_4 = _rd(smap["B_hm400_pooled_m_f4"]); _, cid_4 = _rd(smap["B_hm400_d1_m_f4"])
  pc_4, cic_4 = _rd(smap["C_hm95_pooled_F4"]); pd_4, cid_e = _rd(smap["D_ext20_pooled_F4"]); pe_4, cie_4 = _rd(smap["E_hm110_pooled_F4"])
  return {
    "ok": True, "unbiased_shot_subtraction_H_sub": 1.0, "forward_billed_H_shot": h_shot,
    "ok0_primitive_reconciled": {"base_primitive": round(float(om_law["base_primitive"]), 6), "counted_fraction_CF": round(float(om_law["counted_fraction"]), 6), "nonunit_scaling_rejected": True},
    "bootstrap_reps": boot_reps, "n_slices_bootstrapped": len(slices),
    "worst_empirical_point": [min_emp_m0, max_emp_ct], "worst_2sided_95ci": [worst_lcb_m0, worst_ucb_ct],
    "stopped_trees_640_raw": {"n_trees": 640, "n_succ_trees": ok6, "n_visits": 2458, "empty_stopping_visits": emp6, "q12_telescoping_zero": True, "pooled": [p_s6, ci_s6], "f_side": [pf_s6, cif_s6], "g_side": [pg_s6, cig_s6], "live_wits_4_ok": True},
    "cohort_a_bfs48_highlam": {"n_trees": 48, "n_visits": 59, "n_succ_trees": n_succ_trees, "lam_ret_min_max": [round(min(lams_ret), 3), round(max(lams_ret), 3)], "q80_telescoping_zero": True, "point_H100": [round(a_pt[0], 4), round(a_pt[1], 5)], "boot_95ci_m0": [round(a_cim[0], 4), round(a_cim[1], 4)], "boot_95ci_ct": [round(a_cic[0], 5), round(a_cic[1], 5)], "wits4_verified": 4},
    "cohort_b_hm400": {"n_orbits": 400, "pooled_m_f4_point": pb_4, "pooled_m_f4_ci95": cib_4, "reached_d1_m_f4_ci95": cid_4, "low_yield_g_arm_points": g_arm_pts},
    "cohort_c_hm95": {"n_orbits": 40, "pooled_F4_point": pc_4, "pooled_F4_ci95": cic_4, "q4_within_ball_rels": tot_q4, "q4_chi2_over_df120": round(q4_disp, 4)},
    "cohort_d_ext20": {"n_orbits": 20, "pooled_F4_point": pd_4, "pooled_F4_ci95": cid_e},
    "cohort_e_hm110": {"n_orbits": 12, "mean_Lam": round(sum(ls_e110) / 12.0, 2), "pooled_F4_point": pe_4, "pooled_F4_ci95": cie_4, "wits2_verified": 2},
    "scoped_381b_diagnostics": {"c_loc_prod": [cl_f, cl_g], "live_381b_ok0_prim_pairs": live_distinct_pairs, "live_381b_shared_gt4093": live_shared_gt4093, "dq80_3072_spu_ratios": spu381_r, "between_1024_max_c": float(sp_b["max_c_between_qadj_debiased"]), "deg1_fb_512_c95ub": float(fb17["prod_512"]["c_tilde_fb_95ub"]), "wls_5rung_511_slope": round(wls_slope, 7), "deg72_3rung_fano": fano_r, "geom_1st_moment_reach_over_gen": [round(geom_f_rat, 5), round(geom_g_rat, 5)]},
  }


def verify_deg72_multilevel_and_multiseed_live(tbl: dict, q_lb: float, full_wits: bool = False) -> dict:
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
