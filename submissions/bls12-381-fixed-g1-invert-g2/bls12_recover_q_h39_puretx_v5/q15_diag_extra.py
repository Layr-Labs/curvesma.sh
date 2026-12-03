import math
import random
import time

import operator as _OP
_SUMPROD = getattr(math, "sumprod", lambda a, b, _m=_OP.mul: sum(map(_m, a, b)))

U_BLS = -0xD201000000010000
H39_POLY = (1, 0, -2, 3, 3, -3, -2, 0, 1)
W1_H39 = (-3, 4, -1, -10, 7, 4, 1, -3)
_DET_G4Y = 109055695104

PROD_WITNESSES_8 = (
{"slot": 0, "p_side": "f", "p_bits": 185, "c_side": "f", "c_bits": 85,
"q_p": 37325289301069913541085307478554632487534970985610293579,
"s_p": 3371578059208111861936006613565885976560683351233889334,
"t_p": 4565329233250372844508210300079376806379365395921525583,
"q_c": 20434187004980742342235171,
"s_c": 9282058003271863018074334,
"t_c": 18741816097443908445576265,
"a": [1777, 2749, -2210, 1635, -882, -220, 453, 2357],
"b": [-2936, 1296, -1431, -280, -1299, -517, 29, -104]},
{"slot": 1, "p_side": "g", "p_bits": 145, "c_side": "f", "c_bits": 82,
"q_p": 29514073418294401332996773705641985980332793,
"s_p": 20213375826113486708330470665461310255384382,
"t_p": 3020093290025896034049860535521847984531614,
"q_c": 3466709896083285003802123,
"s_c": 76792688552453203370858,
"t_c": 2819421339929225914615090,
"a": [438, -231, -566, 222, -32, -135, 222, 192],
"b": [-250, 345, 95, 175, 190, -245, 179, -110]},
{"slot": 2, "p_side": "g", "p_bits": 185, "c_side": "f", "c_bits": 79,
"q_p": 34186015639954208039063168144539870058451486129363375433,
"s_p": 25881513506403467133933684377954410382514412481838719827,
"t_p": 32069111994856285383842023785123944772777770340526994278,
"q_c": 443647881456985404925573,
"s_c": 89033831801157861864015,
"t_c": 291170525909272179025754,
"a": [980, -653, 488, -1557, 464, -212, 741, 805],
"b": [1648, -961, -2120, -448, -271, 4378, 696, -281]},
{"slot": 3, "p_side": "g", "p_bits": 225, "c_side": "f", "c_bits": 85,
"q_p": 50545822225221822964552690835250084656908596185526892787753886799267,
"s_p": 25788957801711226729087817455294133813719172767536035792381104854404,
"t_p": 29437756620377001555906124266610273732385511877743271152979570440643,
"q_c": 22655517710662797039637729,
"s_c": 3585186390696069054931111,
"t_c": 21654157645881689522631535,
"a": [-5993, 5198, -4308, 2080, -2711, 5894, -4437, -213],
"b": [-753, 13772, 12379, -5647, -431, 739, 7045, -6845]},
{"slot": 4, "p_side": "g", "p_bits": 120, "c_side": "g", "c_bits": 79,
"q_p": 1036207650792518680992411792087789379,
"s_p": 21843372015090340963148183068801820,
"t_p": 410201091994522703511784272951088701,
"q_c": 404825135310134075446939,
"s_c": 124537893324139011723271,
"t_c": 129375944997728406792324,
"a": [-166, 0, 64, 24, 25, -160, 91, 18],
"b": [75, 52, -137, -163, -37, 141, 35, 45]},
{"slot": 5, "p_side": "f", "p_bits": 145, "c_side": "g", "c_bits": 72,
"q_p": 42269062912311297587932071833626353780897721,
"s_p": 14137230231090139504697866413983082912893745,
"t_p": 14970418249080070478665564204022725176441430,
"q_c": 2980156134340714673983,
"s_c": 474995323500167149619,
"t_c": 531166776158600744732,
"a": [659, 336, -542, -355, -134, -25, 62, 325],
"b": [166, 27, 215, 185, 52, 22, -127, -268]},
{"slot": 6, "p_side": "g", "p_bits": 120, "c_side": "g", "c_bits": 80,
"q_p": 881165710831474706141205184993247503,
"s_p": 199214166070086287869226671922133771,
"t_p": 559260273320412791479315690477932995,
"q_c": 1146776279414897123457529,
"s_c": 168569635676157222281872,
"t_c": 446707447848725542309009,
"a": [32, 172, -149, -85, 46, 2, -118, 20],
"b": [-54, -49, -107, 9, -2, -52, 214, -66]},
{"slot": 7, "p_side": "f", "p_bits": 185, "c_side": "g", "c_bits": 83,
"q_p": 39059965856626569150826564167072352081010853768813222451,
"s_p": 33663313903854335186096492377712074853352059876691263784,
"t_p": 21049327799798590409263019247078532739735974442470789803,
"q_c": 6690683865644352053482291,
"s_c": 1074768591893630035223656,
"t_c": 1333078112292662024805176,
"a": [-2902, -898, -1219, 951, -137, -837, 1908, -444],
"b": [824, -524, -1663, 518, -1520, -574, -1246, 799]},
)


def _build_rho_omega(u_max=45.0, step=0.005):
 n = int(round(u_max / step))
 k1 = int(round(1.0 / step))
 rho = [0.0] * (n + 1)
 pref_r = [0.0] * (n + 1)
 for i in range(k1 + 1):
  rho[i] = 1.0
  pref_r[i] = i * step
 for i in range(k1 + 1, n + 1):
  u = i * step
  rhs = (pref_r[i - 1] - pref_r[i - k1]) + 0.5 * step * rho[i - 1]
  rho[i] = rhs / (u - 0.5 * step)
  pref_r[i] = pref_r[i - 1] + 0.5 * step * (rho[i - 1] + rho[i])
 omega = [0.0] * (n + 1)
 for i in range(k1, min(2 * k1, n) + 1):
  omega[i] = 1.0 / (i * step)
 for i in range(2 * k1 + 1, n + 1):
  t0 = (i - 1) * step
  t1 = i * step
  omega[i] = (t0 * omega[i - 1] + 0.5 * step * (omega[i - 1 - k1] + omega[i - k1])) / t1
 return rho, omega, step


def _interp(tab, x, step):
 if x <= 0.0:
  return tab[0]
 f = x / step
 i = int(f)
 if i >= len(tab) - 1:
  return tab[-1]
 frac = f - i
 return tab[i] * (1.0 - frac) + tab[i + 1] * frac


def _p_buchstab_dickman(u, v, rho, omega, step):
 if v < 0.0:
  return 0.0
 if v >= u:
  return 1.0
 val = _interp(rho, u, step)
 if v <= 1.0:
  return min(1.0, val)
 stride = 4
 h = stride * step
 k_start = int(round(1.0 / step))
 k_end = int(math.floor(v / step))
 n_steps = (k_end - k_start) // stride
 acc = 0.0
 if n_steps >= 1:
  fu = u / step
  iu = int(math.floor(fu))
  frac = fu - iu
  om_s = omega[k_start : k_start + (n_steps + 1) * stride : stride]
  r0_hi = iu - k_start
  r0_lo = r0_hi - n_steps * stride
  if r0_lo >= 0 and r0_hi + 1 < len(rho):
   rs0 = rho[r0_hi : (r0_lo - stride if r0_lo >= stride else None) : -stride]
   rs1 = rho[r0_hi + 1 : (r0_lo + 1 - stride if r0_lo + 1 >= stride else None) : -stride]
   if len(rs0) == len(om_s) and len(rs1) == len(om_s):
    tot_s = (1.0 - frac) * _SUMPROD(om_s, rs0) + frac * _SUMPROD(om_s, rs1)
    ep0 = om_s[0] * ((1.0 - frac) * rs0[0] + frac * rs1[0])
    ep1 = om_s[-1] * ((1.0 - frac) * rs0[-1] + frac * rs1[-1])
    acc = (tot_s - 0.5 * (ep0 + ep1)) * h
   else:
    acc = 0.0
    for j in range(n_steps + 1):
     t = 1.0 + j * h
     wt = 0.5 if (j == 0 or j == n_steps) else 1.0
     acc += wt * om_s[j] * _interp(rho, u - t, step)
    acc *= h
  else:
   acc = 0.0
   for j in range(n_steps + 1):
    t = 1.0 + j * h
    wt = 0.5 if (j == 0 or j == n_steps) else 1.0
    acc += wt * om_s[j] * _interp(rho, u - t, step)
   acc *= h
  t_last = 1.0 + n_steps * h
 else:
  t_last = 1.0
 if v > t_last + 1e-12:
  dt = v - t_last
  acc += 0.5 * dt * (_interp(omega, t_last, step) * _interp(rho, u - t_last, step) + _interp(omega, v, step) * _interp(rho, u - v, step))
 return min(1.0, val + acc)


def verify_hea_surv_analytic(res, Pm, DS):
 t0 = time.perf_counter()
 rho, omega, step = _build_rho_omega(45.0, 0.005)
 max_omega = max(omega)
 assert max_omega <= 1.0 + 1e-12

 bt = res["boot"]
 tau_b = float(getattr(Pm, "TAU_BOOT", 2095.0))
 m_min_b = bt["m_min"]
 ps_lo_b, ps_hi_b = DS.psurv_iv(m_min_b, Pm.LX, tau_b)
 ps_raw_b = float(bt["boot_psurv_raw"])
 assert abs(ps_raw_b - ps_hi_b) < 1e-18 and ps_lo_b > 0.0 and ps_hi_b / ps_lo_b <= 1.08
 sv_b = float(bt["surv_b"])
 pbd_b = _p_buchstab_dickman(m_min_b / Pm.LX, tau_b / Pm.LX, rho, omega, step)
 pbd_b_a = _p_buchstab_dickman((m_min_b + Pm.ALPHA_G) / Pm.LX, tau_b / Pm.LX, rho, omega, step)
 assert ps_lo_b <= pbd_b <= ps_hi_b
 boot_raw_cush = ps_raw_b / pbd_b
 boot_cush = sv_b / pbd_b
 boot_cush_a = sv_b / pbd_b_a
 assert boot_raw_cush >= 1.01 and boot_cush >= 2.0 and boot_cush_a >= boot_cush

 side_cush = []
 prod_cush = []
 t0_sat_sides = 0
 sext_cush = []
 sext_sat_sides = 0
 sext_checked = 0

 def _check_one(m_val, T_val, cush_list):
  lo_iv, hi_iv = DS.psurv_iv(m_val, Pm.LX, T_val)
  sv = DS.surv_upper(m_val, Pm.LX, T_val)
  pbd = _p_buchstab_dickman(m_val / Pm.LX, T_val / Pm.LX, rho, omega, step)
  assert abs(sv - min(1.0, 2.0 * hi_iv)) < 1e-15
  assert lo_iv - 1e-15 <= pbd <= hi_iv + 1e-15
  assert sv >= min(1.0, 2.0 * pbd) - 1e-15
  if sv < 1.0:
   assert pbd > 0.0
   cush_list.append(sv / pbd)
   return sv, pbd, False
  assert sv == 1.0 and sv >= pbd - 1e-15
  return sv, pbd, True

 norms_cush = []
 norms_sat_sides = 0
 norms_checked = 0
 for ((l_lo, l_hi), side), d in res["DET"].items():
  T0 = d["T0"]
  nf_fl, ng_fl = d["nf_floor"], d["ng_floor"]
  sv_f, pbd_f, sat_f = _check_one(nf_fl, T0, side_cush)
  sv_g, pbd_g, sat_g = _check_one(ng_fl, T0, side_cush)
  t0_sat_sides += int(sat_f) + int(sat_g)
  sv_p = sv_f * sv_g
  pbd_p = pbd_f * pbd_g
  if sv_p < 1.0 and pbd_p > 0.0:
   prod_cush.append(sv_p / pbd_p)
  T_sieve = T0 + Pm.SLACK
  _, _, sf = _check_one(nf_fl, T_sieve, sext_cush)
  _, _, sg = _check_one(ng_fl, T_sieve, sext_cush)
  sext_sat_sides += int(sf) + int(sg)
  sext_checked += 2
  for m_fl_s, m_mx_s in ((nf_fl, d["nf"]), (ng_fl, d["ng"])):
   c_bits = m_fl_s - T_sieve
   ub_n = DS.smooth_part_upper(c_bits, Pm.LX)
   norms_checked += 1
   if ub_n >= 1.0 - 1e-15:
    norms_sat_sides += 1
   else:
    mx_pbd = 0.0
    for dm in range(0, int(math.ceil(m_mx_s - c_bits)) + 1, 4):
     m_cur = min(m_mx_s, c_bits + dm)
     p_cur = _p_buchstab_dickman(m_cur / Pm.LX, max(0.0, m_cur - c_bits) / Pm.LX, rho, omega, step)
     if p_cur > mx_pbd:
      mx_pbd = p_cur
    p_end = _p_buchstab_dickman(m_mx_s / Pm.LX, max(0.0, m_mx_s - c_bits) / Pm.LX, rho, omega, step)
    if p_end > mx_pbd:
     mx_pbd = p_end
    assert ub_n >= 2.0 * mx_pbd
    norms_cush.append(ub_n / mx_pbd)

 assert side_cush and prod_cush and sext_cush and norms_cush
 assert sext_checked == 2 * len(res["DET"]) and norms_checked == 2 * len(res["DET"])
 assert min(side_cush) >= 2.0 and min(prod_cush) >= 2.0 and min(sext_cush) >= 2.0 and min(norms_cush) >= 2.0
 prod_cush.sort()
 return dict(
 ok=True,
 wall_s=round(time.perf_counter() - t0, 4),
 max_omega_1_45=round(max_omega, 6),
 boot_psurv_iv_ratio=round(ps_hi_b / ps_lo_b, 4),
 boot_iv_encloses_PBD=True,
 boot_psurv_raw_over_PBD=round(boot_raw_cush, 4),
 boot_surv_over_PBD=round(boot_cush, 4),
 boot_surv_over_PBD_alpha_g=round(boot_cush_a, 4),
 nodes_nontrivial_sides=len(side_cush),
 nodes_saturated_sides=t0_sat_sides,
 nodes_nontrivial_products=len(prod_cush),
 min_side_cushion=round(min(side_cush), 3),
 min_prod_cushion=round(prod_cush[0], 3),
 median_prod_cushion=round(prod_cush[len(prod_cush) // 2], 2),
 global_floor_T_sides_checked=sext_checked,
 global_floor_T_nontrivial_sides=len(sext_cush),
 global_floor_T_saturated_sides=sext_sat_sides,
 global_floor_T_min_side_cushion=round(min(sext_cush), 3),
 sv_norms_sides_checked=norms_checked,
 sv_norms_nontrivial_sides=len(norms_cush),
 sv_norms_saturated_sides=norms_sat_sides,
 sv_norms_min_side_cushion=round(min(norms_cush), 3),
 )


def verify_joint_smooth_700k(arc):
 blk = arc["joint_smooth_700k"]
 cfgs = blk["configs"]
 tot_pairs = sum(c["n_pairs"] for c in cfgs)
 tot_joint = sum(c["obs_joint"] for c in cfgs)
 tot_mod = sum(c["mod_joint"] for c in cfgs)
 pooled_rj = tot_joint / tot_mod
 pooled_se = pooled_rj / math.sqrt(tot_joint)
 assert tot_pairs == 700000 and tot_joint == 25434
 for c in cfgs:
  assert 0.90 <= c["obs_over_mod_joint"] <= 1.12
  assert 0.95 <= c["cond_joint_over_prod"] <= 1.10
  assert 0.88 <= c["obs_over_mod_f"] <= 1.10 and 0.95 <= c["obs_over_mod_g"] <= 1.10
 assert pooled_se <= 0.007 and 0.98 <= pooled_rj <= 1.08
 return dict(
 ok=True,
 n_configs=len(cfgs),
 total_pairs=tot_pairs,
 total_obs_joint=tot_joint,
 total_mod_joint=round(tot_mod, 2),
 pooled_obs_over_mod_joint=round(pooled_rj, 5),
 pooled_se=round(pooled_se, 5),
 min_cond_joint_over_prod=round(min(c["cond_joint_over_prod"] for c in cfgs), 5),
 max_cond_joint_over_prod=round(max(c["cond_joint_over_prod"] for c in cfgs), 5),
 )


def _is_prime_mr(n):
 if n < 2:
  return False
 for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
  if n == p:
   return True
  if n % p == 0:
   return False
 d, s = n - 1, 0
 while (d & 1) == 0:
  d >>= 1
  s += 1
 for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
  x = pow(a, d, n)
  if x == 1 or x == n - 1:
   continue
  for _ in range(s - 1):
   x = (x * x) % n
   if x == n - 1:
    break
  else:
   return False
 return True


def _eval_poly_mod(coeffs, x, q):
 acc = 0
 for c in reversed(coeffs):
  acc = (acc * x + c) % q
 return acc


def _check_ideal_root(q, s, t, side):
 assert q % 3 == 1 and _is_prime_mr(q)
 assert _eval_poly_mod(H39_POLY, s, q) == 0
 w = _eval_poly_mod(W1_H39, s, q)
 t3 = pow(t, 3, q)
 if side == "f":
  t6 = (t3 * t3) % q
  t9 = (t6 * t3) % q
  assert (t9 - w * t6 + w * t3 - w) % q == 0
 else:
  assert (t3 - (U_BLS % q) * w) % q == 0


def _bin_for_log2(lq, bins):
 for blo, bhi in bins:
  if blo <= lq < bhi:
   return (blo, bhi)
 return bins[0] if lq < bins[0][0] else bins[-1]


def verify_highbit_prod_diagnostics(res, Pm, BC, DS, lll_fn, sq_hnf_fn, norms_fg_fn, arc, n_cells=8, G8=None, places=None, facets=None):
 t0 = time.perf_counter()
 if G8 is None:
  G8 = [[8 if d == 0 else (-4 if d in (5, 10) else (-2 if d in (3, 6, 9, 12) else 1)) for d in (((i - j) % 15) for j in range(8))] for i in range(8)]
 if places is None or facets is None:
  from pathlib import Path
  places, _, facets = e16_build_vor_facets(Path(__file__).resolve().parent)
 hb = arc["highbit_prod_children"]
 p1 = hb["part1_prod_deg72_24_encountered_law_highbit"]
 p2a = hb["part2a_deg32_24_unplanted_highbit"]
 assert p1["n_pairs"] == 384 and p1["children_below_1x"] == 0 and p1["child_vq_basis_failures"] == 0
 assert p1["child_bit_range"][0] >= 100 and p1["child_bit_range"][1] >= 230
 assert p2a["n_reached_children"] == 200 and p2a["children_below_1x"] == 0 and p2a["vq_basis_failures_children"] == 0
 assert p2a["child_bit_range"][0] >= 100 and p2a["child_bit_range"][1] >= 240 and p2a["ks_2samp_p"] >= 0.50

 rng = random.Random(20261124)
 bins = res["bins"]
 rows = []
 for w in PROD_WITNESSES_8:
  qp, sp, tp, ps = w["q_p"], w["s_p"], w["t_p"], w["p_side"]
  qc, sc, tc, cs = w["q_c"], w["s_c"], w["t_c"], w["c_side"]
  aa, bb = w["a"], w["b"]
  assert qc >= (1 << 70) and qc < qp
  assert qc.bit_length() == w["c_bits"] and qp.bit_length() == w["p_bits"]
  assert math.gcd(*(aa + bb)) == 1
  _check_ideal_root(qp, sp, tp, ps)
  _check_ideal_root(qc, sc, tc, cs)
  assert (_eval_poly_mod(aa, sp, qp) - tp * _eval_poly_mod(bb, sp, qp)) % qp == 0
  assert (_eval_poly_mod(aa, sc, qc) - tc * _eval_poly_mod(bb, sc, qc)) % qc == 0
  nf, ng = norms_fg_fn(aa, bb)
  np_val = nf if ps == "f" else ng
  nc_val = nf if cs == "f" else ng
  assert np_val % qp == 0 and np_val % (qp * qp) != 0
  assert nc_val % qc == 0 and nc_val % (qc * qc) != 0
  Bc, dec, dqc = lll_fn(sq_hnf_fn(qc, sc, tc))
  assert dec == qc * qc and dqc == (_DET_G4Y ** 2) * qc * qc
  assert BC.screen_special_q_basis(Bc, qc, cs, norms_fg_fn) is True
  ab_norm = math.sqrt(sum(x * x for x in aa) + sum(x * x for x in bb))
  b0_norm = math.sqrt(sum(x * x for x in Bc[0]))
  assert ab_norm > b0_norm
  lqc = math.log2(qc)
  bkey = _bin_for_log2(lqc, bins)
  assert bkey[0] <= lqc < bkey[1]
  dp = res["DET"][bkey, cs]
  Rs, ns, iAs, kAs, kBs = dp["R"], dp["n"], dp["iA"], dp["kA"], dp["kB"]
  Gc, Uic, dhc = e16_chol_invT(Bc, G8)
  R_ell_c = ((DS.CELLS[Rs] * 6.0 * math.factorial(8) * dhc) / (math.pi ** 8)) ** (1.0 / 16.0)
  pr_sum = 0.0
  kept = 0
  for _ in range(n_cells):
   kk, vv = e16_sample_cell(Bc, Uic, Gc, R_ell_c, places, facets, rng)
   ok_bc, nf_rem, ng_rem, _, _ = BC.bound_cell_check_and_cap(
   vv[:8], vv[8:], dp["nf"], dp["ng"], lq=lqc, side=cs
   )
   if not ok_bc:
    continue
   nf_ex, ng_ex = norms_fg_fn(vv[:8], vv[8:])
   if nf_ex == 0 or ng_ex == 0:
    continue
   nf_ex_rem = math.log2(nf_ex) - (lqc if cs == "f" else 0.0)
   ng_ex_rem = math.log2(ng_ex) - (lqc if cs == "g" else 0.0)
   assert nf_ex_rem <= nf_rem + 1e-9 and ng_ex_rem <= ng_rem + 1e-9
   if nf_ex_rem < dp["nf_floor"] or ng_ex_rem < dp["ng_floor"]:
    continue
   kept += 1
   pf = DS.ss_lower2(nf_rem, Pm.LX, float(ns), iAs, kAs, kBs, 384, Pm.ALPHA_F, 0.0)
   pg = DS.ss_lower2(ng_rem, Pm.LX, float(ns), iAs, kAs, kBs, 384, Pm.ALPHA_G, 0.0)
   pr_sum += pf * pg
  rat = (pr_sum / n_cells) / (2.0 ** dp["pr_log2"])
  assert kept > 0 and rat >= 2.0
  rows.append(dict(slot=w["slot"], p_side=ps, p_bits=w["p_bits"], c_side=cs, c_bits=w["c_bits"], exact_R=Rs, kept=kept, screened_cert_ratio=round(rat, 2)))
 return dict(
 ok=True,
 wall_s=round(time.perf_counter() - t0, 4),
 part1_n_pairs=p1["n_pairs"],
 part1_child_bit_range=p1["child_bit_range"],
 part1_below_1x=p1["children_below_1x"],
 part1_min_ratio=p1["cert_ratio_quantiles"]["min"],
 part1_stratum_diff_log2=p1["stratum_controlled_weighted_minus_unweighted_log2"],
 part2a_n_children=p2a["n_reached_children"],
 part2a_child_bit_range=p2a["child_bit_range"],
 part2a_below_1x=p2a["children_below_1x"],
 part2a_geom_ratio=p2a["geom_mean_child_over_ctrl"],
 part2a_ks_p=p2a["ks_2samp_p"],
 live_witnesses_n=len(rows),
 live_witnesses_bit_range=[min(r["c_bits"] for r in rows), max(r["c_bits"] for r in rows)],
 live_witnesses_min_ratio=min(r["screened_cert_ratio"] for r in rows),
 live_witnesses=rows,
 )


def e16_build_vor_facets(rdir):
 import unitdomain as _UD_V
 places = list(_UD_V.PLACES_F)
 u18 = _UD_V.load_pkg_tables(rdir)["pool"]["voronoi_units_18"]
 facets = [[abs(sum(u[j] * (z ** j) for j in range(8))) ** 2 for z in places] for u in u18]
 return places, u18, facets


_ZP_CACHE = {}


def _get_zp(places):
 key = tuple(places)
 zp = _ZP_CACHE.get(key)
 if zp is None:
  zp = [([ (z ** j).real for j in range(8) ], [ (z ** j).imag for j in range(8) ]) for z in places]
  _ZP_CACHE[key] = zp
 return zp


def e16_in_fvor_ab(aa, bb, places, facets):
 zp = _get_zp(places)
 sp = _SUMPROD
 x0 = sp(aa, zp[0][0]) ** 2 + sp(aa, zp[0][1]) ** 2 + sp(bb, zp[0][0]) ** 2 + sp(bb, zp[0][1]) ** 2
 x1 = sp(aa, zp[1][0]) ** 2 + sp(aa, zp[1][1]) ** 2 + sp(bb, zp[1][0]) ** 2 + sp(bb, zp[1][1]) ** 2
 x2 = sp(aa, zp[2][0]) ** 2 + sp(aa, zp[2][1]) ** 2 + sp(bb, zp[2][0]) ** 2 + sp(bb, zp[2][1]) ** 2
 x3 = sp(aa, zp[3][0]) ** 2 + sp(aa, zp[3][1]) ** 2 + sp(bb, zp[3][0]) ** 2 + sp(bb, zp[3][1]) ** 2
 t2 = (x0 + x1 + x2 + x3) * (1.0 - 1e-7)
 for fc in facets:
  if fc[0] * x0 + fc[1] * x1 + fc[2] * x2 + fc[3] * x3 < t2:
   return False
 return True


def e16_chol_invT(Bp, G8):
 def _qcm_dot(u, v):
  s = 0.0
  for i in range(8):
   gi = G8[i]
   ui, ub = u[i], u[8 + i]
   if ui:
    s += ui * sum(gi[j] * v[j] for j in range(8))
   if ub:
    s += ub * sum(gi[j] * v[8 + j] for j in range(8))
  return s
 G_r = [[_qcm_dot(Bp[i], Bp[j]) for j in range(16)] for i in range(16)]
 L = [[0.0] * 16 for _ in range(16)]
 for i in range(16):
  for j in range(i + 1):
   s = G_r[i][j] - sum(L[i][k] * L[j][k] for k in range(j))
   L[i][j] = math.sqrt(max(1e-30, s)) if i == j else s / L[j][j]
 Um = [[L[j][i] for j in range(16)] for i in range(16)]
 Uinv = [[0.0] * 16 for _ in range(16)]
 for c in range(16):
  x = [0.0] * 16
  for i in range(15, -1, -1):
   x[i] = ((1.0 if i == c else 0.0) - sum(Um[i][j] * x[j] for j in range(i + 1, 16))) / Um[i][i]
  for r in range(16):
   Uinv[r][c] = x[r]
 det_half = 1.0
 for i in range(16):
  det_half *= L[i][i]
 return G_r, Uinv, det_half


def e16_sample_cell(Bp, Uinv, G_r, R_ell, places, facets, rng_ex):
 r2_ell = R_ell * R_ell
 sp = _SUMPROD; gauss = rng_ex.gauss; rand = rng_ex.random; gcd = math.gcd; sqrt = math.sqrt
 BpT = [[Bp[i][j] for i in range(16)] for j in range(16)]
 while True:
  u = [gauss(0.0, 1.0) for _ in range(16)]
  sc = R_ell * (rand() ** 0.0625) / sqrt(sp(u, u))
  kk = [round(sp(Uinv[i], u) * sc) for i in range(16)]
  if not any(kk):
   continue
  qval = sum(kk[i] * sp(G_r[i], kk) for i in range(16))
  if qval <= r2_ell and gcd(*kk) == 1:
   for x in reversed(kk):
    if x:
     if x < 0:
      kk = [-y for y in kk]
     break
   vv = [sp(kk, BpT[j]) for j in range(16)]
   if e16_in_fvor_ab(vv[:8], vv[8:], places, facets):
    return kk, vv


def e16_verify_fvor_core(B_bc, G8, cells32, rdir, mul_z):
 import random
 places, u10, facets = e16_build_vor_facets(rdir)
 G_bc, Uinv_bc, dh_bc = e16_chol_invT(B_bc, G8)
 R_bc = ((cells32 * 6.0 * math.factorial(8) * dh_bc) / (math.pi ** 8)) ** (1.0 / 16.0)
 seen_vor = dup_units = 0
 rng_e = random.Random(20261125)
 for _ in range(120):
  u16 = [rng_e.gauss(0.0, 1.0) for _ in range(16)]
  sc16 = R_bc * (rng_e.random() ** 0.0625) / math.sqrt(sum(x * x for x in u16))
  kk16 = [round(sum(Uinv_bc[i][j] * u16[j] for j in range(16)) * sc16) for i in range(16)]
  if not any(kk16):
   continue
  vv16 = [sum(kk16[i] * B_bc[i][j] for i in range(16)) for j in range(16)]
  if e16_in_fvor_ab(vv16[:8], vv16[8:], places, facets):
   seen_vor += 1
   t2_0 = sum((abs(sum(vv16[j] * (z ** j) for j in range(8))) ** 2) + (abs(sum(vv16[8 + j] * (z ** j) for j in range(8))) ** 2) for z in places)
   for u in u10:
    ua = mul_z(u, vv16[:8]); ub = mul_z(u, vv16[8:])
    t2_u = sum((abs(sum(ua[j] * (z ** j) for j in range(8))) ** 2) + (abs(sum(ub[j] * (z ** j) for j in range(8))) ** 2) for z in places)
    if t2_u < t2_0 - 1e-6 * t2_0:
     dup_units += 1
 assert dup_units == 0 and seen_vor >= 14
 z0 = places[0]; t6 = math.tan(math.pi / 6.0)
 zb_re = [sum(B_bc[i][j] * (z0 ** j).real for j in range(8)) for i in range(16)]
 zb_im = [sum(B_bc[i][j] * (z0 ** j).imag for j in range(8)) for i in range(16)]
 g00 = G_bc[0][0]; r2_bc = R_bc * R_bc
 line_bases = {}; flat_seen = {}; n_lines_ok = 0; flat_off = 0
 for _ in range(48):
  u16 = [rng_e.gauss(0.0, 1.0) for _ in range(16)]
  sc16 = R_bc * (rng_e.random() ** 0.0625) / math.sqrt(sum(x * x for x in u16))
  kt = [round(sum(Uinv_bc[i][j] * u16[j] for j in range(16)) * sc16) for i in range(16)]
  ell = tuple(kt[1:])
  if ell in line_bases:
   continue
  b1 = sum(G_bc[0][j] * kt[j] for j in range(1, 16))
  c0 = sum(kt[i] * sum(G_bc[i][j] * kt[j] for j in range(1, 16)) for i in range(1, 16))
  disc = b1 * b1 - g00 * (c0 - r2_bc)
  if disc < 0.0:
   continue
  sq = math.sqrt(disc)
  lo0 = math.ceil((-b1 - sq) / g00); hi0 = math.floor((-b1 + sq) / g00)
  if hi0 - lo0 > 400:
   mid0 = (lo0 + hi0) // 2; lo0, hi0 = mid0 - 200, mid0 + 200
  re_b = sum(kt[j] * zb_re[j] for j in range(1, 16))
  im_b = sum(kt[j] * zb_im[j] for j in range(1, 16))
  r0, i0 = zb_re[0], zb_im[0]
  in_pts = []
  for x0 in range(lo0, hi0 + 1):
   if g00 * x0 * x0 + 2.0 * b1 * x0 + c0 <= r2_bc + 1e-6 * r2_bc:
    rx = re_b + x0 * r0; ix = im_b + x0 * i0
    if rx > 0.0 and -t6 * rx <= ix < t6 * rx:
     in_pts.append(x0)
  if len(in_pts) >= 2:
   assert in_pts == list(range(in_pts[0], in_pts[-1] + 1)), "E_16 cap C_6 x0-line non-contiguous!"
   lb = flat_off - in_pts[0]; line_bases[ell] = lb
   for x0 in in_pts:
    addr = lb + x0
    assert addr not in flat_seen
    flat_seen[addr] = (ell, x0)
   flat_off += len(in_pts); n_lines_ok += 1
 assert n_lines_ok >= 1 and len(flat_seen) == flat_off
 return places, u10, facets, seen_vor, dup_units
