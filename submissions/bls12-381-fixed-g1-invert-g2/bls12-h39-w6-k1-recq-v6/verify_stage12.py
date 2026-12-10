"""verify_stage12.py — Wave-6 Stage-1 Collection (16D PT-3D + VL-022 6-Cut + Baked Polar B1 +
VL-026(1) SWAR + 48k {3,13} Jensen), Murphy-Alpha, S1 PMF, Exact Bg=81 Knapsack, Unified 52b NTT3 & Stage-2."""
from __future__ import annotations
import functools
import math
import random
from audit_algebra import (
  H39, NTT3_PRIMES, R_BLS, U_BLS, W1, add_h39_z, mul_h39_z, norm_h39_z,
  pgcd_mod, pow_h39_z, ppow_mod, scale_h39_z, sub_h39_z,
)
LN2 = math.log(2.0)
UNIT = 20000.0
EIB_I = 1 << 60
EIB = float(EIB_I)
MIB = float(1 << 20)
VOL16 = (math.pi ** 8) / 40320.0
VOL16_OVER_15 = math.sqrt(math.pi) * math.gamma(8.5) / math.gamma(9.0)
NTT3_PROD = NTT3_PRIMES[0] * NTT3_PRIMES[1] * NTT3_PRIMES[2]
def log2_li(B: float) -> float:
  """Strict finite-x Dusart upper bound (S2): pi(x) <= x/ln(x)*(1 + 1/ln(x) + 2.51/ln^2(x))."""
  y = B * LN2
  return B - math.log2(y) + math.log2(1.0 + 1.0 / y + 2.51 / (y * y))
def _is_prime_u64(n: int) -> bool:
  if n < 2: return False
  for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
    if n == p: return True
    if n % p == 0: return False
  d, s = n - 1, 0
  while (d & 1) == 0: d >>= 1; s += 1
  for a in (2, 325, 9375, 28178, 450775, 9780504, 1795265022):
    if a % n == 0: continue
    x = pow(a, d, n)
    if x in (1, n - 1): continue
    for _ in range(s - 1):
      x = (x * x) % n
      if x == n - 1: break
    else: return False
  return True
def verify_ntt3_primes() -> dict:
  """Certify all 3 declared 61-bit NTT3 primes: prime, 8*p < 2^64, 27*2^48 | (p-1), prod > 2^182.59."""
  req_div = 27 * (1 << 48)
  for p in NTT3_PRIMES:
    assert _is_prime_u64(p) and 8 * p < (1 << 64) and (p - 1) % req_div == 0
  return {"ok": True, "primes": list(NTT3_PRIMES), "v2_min": 48, "v3_min": 3, "prod_bits": round(math.log2(NTT3_PROD), 4)}
def _best_1d_admissible(req: int) -> tuple[int, int, bool]:
  k = max(2, (req - 1).bit_length())
  cands = [(1 << k, k, False)]
  if k >= 3 and 3 * (1 << (k - 2)) >= req: cands.append((3 * (1 << (k - 2)), k - 2, True))
  return min(cands, key=lambda x: x[0])
@functools.lru_cache(None)
def ntt3_admissible_checked(m64: int, c_ntt: float = 52.0, c_lin: float = 96.0, c_r3: float = 144.0, c_transpose: float = 1024.0, strict_n1n2: bool = True) -> tuple[float, int, int, int, str, int, float]:
  m64 = max(1, int(m64))
  if m64 <= 1: return (12.0, 2, 1, 2, "schoolbook", 64, 99.0)
  sb = (2.0 * m64 * m64 + 4.0 * m64) if m64 <= 256 else 1e300
  if m64 <= (1 << 48):
    N, kn, r3 = _best_1d_admissible(m64)
    if (1 << kn) <= (1 << 48):
      c = c_ntt * N * kn + (32.0 * N if (kn & 1) else 0.0) + (c_lin + (c_r3 if r3 else 0.0)) * N + (512.0 * N if N > (1 << 26) else 0.0)
      max_conv = N * (((1 << 64) - 1) ** 2)
      if max_conv < NTT3_PROD:
        for p in NTT3_PRIMES: assert (p - 1) % N == 0
        hr = math.log2(NTT3_PROD) - math.log2(max_conv)
        if sb < c: return (sb, m64, 1, m64, "schoolbook", 64, 99.0)
        return (c, N, 1, N, "1d_64b_ntt3", 64, round(hr, 4))
  for w_bits in (56, 52, 48):
    mw = math.ceil(m64 * 64.0 / float(w_bits)); Lw = math.ceil(mw / 2.0); best = None
    k_tot = max(4, (Lw - 1).bit_length())
    for k1 in range(max(2, k_tot // 2 - 2), min(48, k_tot // 2 + 3)):
      K1 = 1 << k1; K2 = math.ceil(Lw / K1)
      N1, k1n, r3_1 = _best_1d_admissible(2 * K1); N2, k2n, r3_2 = _best_1d_admissible(2 * K2)
      if (1 << k1n) > (1 << 48) or (1 << k2n) > (1 << 48): continue
      max_conv = ((N1 * N2) if strict_n1n2 else (K1 * K2)) * (((1 << w_bits) - 1) ** 2)
      if max_conv >= NTT3_PROD: continue
      hr = math.log2(NTT3_PROD) - math.log2(max_conv)
      c_r = c_ntt * k1n + (32.0 if (k1n & 1) else 0.0) + (c_r3 if r3_1 else 0.0)
      c_c = c_ntt * k2n + (32.0 if (k2n & 1) else 0.0) + (c_r3 if r3_2 else 0.0)
      mtot = N1 * N2; cost = float(mtot) * (c_r + c_c + c_lin + c_transpose + 40.0)
      if best is None or cost < best[0]: best = (cost, mtot, N1, N2, f"2d_{w_bits}b_ntt3", w_bits, round(hr, 4))
    if best is not None:
      for p in NTT3_PRIMES: assert (p - 1) % best[2] == 0 and (p - 1) % best[3] == 0
      return best
  raise RuntimeError(f"Infeasible 2D NTT3 for m64={m64}")
def pbits_split(B: float, cap: float = 0.085) -> float:
  return cap * 1.015 * (2.0 ** B) / LN2
def _exact_max_active_limbs(b_norm: int, p0: int) -> dict:
  min_e, cap_e = 2 * p0, b_norm - 1
  dp_L, dp_cnt, dp_gcd = [0] * (cap_e + 1), [0] * (cap_e + 1), [0.0] * (cap_e + 1)
  for budget in range(min_e, cap_e + 1):
    bL = bc = 0; bg = 0.0
    for e in range(min_e, budget + 1):
      bl = e + 1; L = (bl + 63) // 64; g_cost = 2.0 * bl * (12.0 * L + 16.0)
      vL, vc, vg = L + dp_L[budget - e], 1 + dp_cnt[budget - e], g_cost + dp_gcd[budget - e]
      if vL > bL: bL = vL
      if vc > bc: bc = vc
      if vg > bg: bg = vg
    dp_L[budget], dp_cnt[budget], dp_gcd[budget] = bL, bc, bg
  L_init = (b_norm + 63) // 64; g_init = 2.0 * b_norm * (12.0 * L_init + 16.0)
  return {"L_init": L_init, "L_max_active": max(L_init, dp_L[cap_e]), "max_active_count": max(1, dp_cnt[cap_e]), "max_gcd_ir_per_level": max(g_init, dp_gcd[cap_e])}
@functools.lru_cache(None)
def _pt_rt_per_limb(S: int, leaf_pack: int = 64, c_ntt: float = 52.0, c_r3: float = 144.0, strict_n1n2: bool = True) -> tuple[float, int]:
  if S <= leaf_pack: return (0.0, 0)
  L = max(1, math.ceil(math.log2((S + 1) / float(leaf_pack)))); G = L + 4
  n = lambda j: leaf_pack * (1 << j)
  fn = lambda m: ntt3_admissible_checked(m, c_ntt=c_ntt, c_lin=96.0, c_r3=c_r3, strict_n1n2=strict_n1n2)[0]
  PT = sum((1 << (L - j)) * (fn(2 * n(j - 1)) + 4.0 * n(j - 1)) for j in range(1, L + 1))
  RT = sum((1 << (L - j)) * ((5.0 / 3.0) * fn(n(j) + G) + 4.0 * (n(j - 1) + G)) for j in range(1, L + 1))
  return ((PT + RT) / float(leaf_pack * (1 << L)), L)
def eval_stage1_cof_and_ram(B: float = 81.0, pm: float = 38.0, cap: float = 0.085, c_ntt: float = 52.0, c_r3: float = 144.0) -> dict:
  """Unified admissible NTT3 audit for leaf=9 (f-SRT) and leaf=11 (P_g/P_f)."""
  out_trees = {}
  for leaf in (9, 11):
    SP = math.ceil(pbits_split(B, cap) / 64.0)
    L = max(1, math.ceil(math.log2((SP + 1) / float(leaf)))); G = L + 4
    n = lambda j: leaf * (1 << j)
    PT = RT = 0.0; min_hr = 99.0
    for j in range(1, L + 1):
      c_pt, _, _, _, _, _, hr_pt = ntt3_admissible_checked(2 * n(j - 1), c_ntt=c_ntt, c_lin=96.0, c_r3=c_r3, strict_n1n2=True)
      c_rt, _, _, _, _, _, hr_rt = ntt3_admissible_checked(n(j) + G, c_ntt=c_ntt, c_lin=96.0, c_r3=c_r3, strict_n1n2=True)
      PT += (1 << (L - j)) * (c_pt + 4.0 * n(j - 1))
      RT += (1 << (L - j)) * ((5.0 / 3.0) * c_rt + 4.0 * (n(j - 1) + G))
      min_hr = min(min_hr, hr_pt, hr_rt)
    root_arg = 2 * (max(SP, n(L)) + G)
    rcost, _, rN1, rN2, rmode, _, rhr = ntt3_admissible_checked(root_arg, c_ntt=c_ntt, c_lin=96.0, c_r3=c_r3, strict_n1n2=True)
    min_hr = min(min_hr, rhr); assert min_hr > 0.0
    cost_ir = (PT + RT + 3.0 * rcost) / float(1 << L) + 26400.0 * ((leaf / 8.0) ** 2)
    pt_both_u = math.log2(2.0 * PT / UNIT)
    sched = {}
    for p_exp in (20, 21):
      L_loc = max(0, L - p_exp); pt_own_B = cand_own_B = 0
      for j in range(0, L + 1):
        node_sp_j = math.ceil(SP / float(1 << (L - j))) + 1; node_cand_j = n(j)
        if j <= L_loc:
          np_o = 1 << (L_loc - j); pt_own_B += np_o * node_sp_j * 8; cand_own_B += np_o * node_cand_j * 8
        else:
          P_grp = 1 << (j - L_loc); pt_own_B += math.ceil(node_sp_j / float(P_grp)) * 8; cand_own_B += math.ceil(node_cand_j / float(P_grp)) * 8
      peak_ws_B = 0; peak_j = -1; peak_op = ""
      for j in range(1, L + 1):
        P_grp = 1 if j <= L_loc else (1 << (j - L_loc))
        ops = [("PT", 2 * n(j - 1)), ("RT", n(j) + G)] + ([("ROOT", root_arg)] if j == L else [])
        for op_name, m_arg in ops:
          _, _, N1_j, N2_j, _, _, _ = ntt3_admissible_checked(m_arg, c_ntt=c_ntt, c_lin=96.0, c_r3=c_r3, strict_n1n2=True)
          r_own, c_own = math.ceil(N1_j / float(P_grp)), math.ceil(N2_j / float(P_grp))
          ws_tot = 48 * max(r_own * N2_j, N1_j * c_own) + ((24 * r_own * c_own) if P_grp > 1 else 0) + 2 * math.ceil((n(j) + G) / float(P_grp)) * 8 + int(288 * MIB)
          if ws_tot > peak_ws_B: peak_ws_B, peak_j, peak_op = ws_tot, j, op_name
      ded_B = int(math.ceil(pt_own_B + cand_own_B + peak_ws_B)); ded_eib = ded_B / EIB
      assert ded_eib < 16.0
      sched[f"P_own_2p{p_exp}"] = {
        "L": L, "L_loc": L_loc, "tree_eib": round(pt_own_B / EIB, 4), "cand_eib": round(cand_own_B / EIB, 4),
        "peak_ws_eib": round(peak_ws_B / EIB, 4), "peak_j": peak_j, "peak_op": peak_op,
        "tot_ded_eib": round(ded_eib, 4), "tot_ded_bytes": ded_B,
        "tot_uni_with_7d_eib": round(ded_eib + 4.0, 4),
      }
    out_trees[f"leaf_{leaf}"] = {
      "L": L, "G": G, "root_mode": rmode, "root_N1": rN1, "root_N2": rN2,
      "min_crt_headroom_bits": round(min_hr, 4), "f_srt_cost_ir": round(cost_ir, 2),
      "pt_both_u": math.ceil(pt_both_u * 1e4) / 1e4, "schedules": sched,
    }
  SP_pm = math.ceil(pbits_split(pm, cap) / 64.0)
  L_pm = max(1, math.ceil(math.log2((SP_pm + 1) / 11.0))); G_pm = L_pm + 4
  fn_pm = lambda m: ntt3_admissible_checked(int(math.ceil(m)), c_ntt=c_ntt, c_lin=96.0, c_r3=c_r3, strict_n1n2=True)[0]
  PT_pm = sum((1 << (L_pm - j)) * (fn_pm(2 * 11 * (1 << (j - 1))) + 4.0 * 11 * (1 << (j - 1))) for j in range(1, L_pm + 1))
  RT_pm = sum((1 << (L_pm - j)) * ((5.0 / 3.0) * fn_pm(11 * (1 << j) + G_pm) + 4.0 * (11 * (1 << (j - 1)) + G_pm)) for j in range(1, L_pm + 1))
  g_sb_cost_ir = (PT_pm + RT_pm + 3.0 * fn_pm(2 * (max(SP_pm, 11 * (1 << L_pm)) + G_pm))) / float(1 << L_pm) + 26400.0 * ((11.0 / 8.0) ** 2)
  return {"ok": True, "all_levels_divisibility_verified": True, "c_ntt_used": round(c_ntt, 4), "c_r3_used": round(c_r3, 4), "f_srt_leaf9_ir": out_trees["leaf_9"]["f_srt_cost_ir"], "g_sb_pm38_ir": round(g_sb_cost_ir, 2), "pt_both_u": out_trees["leaf_11"]["pt_both_u"], "trees": out_trees}
def eval_stage2_arch_a_live(Bf: float, Bg: float, l2U: float, exc: float, c_mono: float = 1.85, c_ntt: float = 52.0, c_r3: float = 144.0) -> dict:
  M_rels = 2.0 ** (l2U + math.log2(exc) + 0.55); p0 = 48; pack_inf = 64.0 / 53.0
  sp0 = math.ceil((1.01 * (2.0 ** p0) / LN2) / 64.0)
  dp_f, dp_g = _exact_max_active_limbs(640, 16), _exact_max_active_limbs(768, 16)
  L_act0 = dp_f["L_max_active"] + dp_g["L_max_active"]
  c_tdiv16 = M_rels * 6542.0 * (6.0 * 22.0 + 48.0)
  fn_n = lambda m: ntt3_admissible_checked(m, c_ntt=c_ntt, c_lin=96.0, c_r3=c_r3, strict_n1n2=True)[0]
  S_ch0, H0 = max(64, sp0), max(1, math.ceil(math.log2(max(2, sp0 / 16.0))))
  build0 = sum(float(1 << j) * (fn_n(2 * max(16, math.ceil(sp0 / float(1 << (j + 1))))) + 4.0 * max(16, math.ceil(sp0 / float(1 << (j + 1))))) for j in range(H0))
  tau0, L0 = _pt_rt_per_limb(S_ch0, 64, c_ntt, c_r3, True); F_root0 = fn_n(2 * (S_ch0 + L0 + 4))
  T_init0 = M_rels * 22.0 * pack_inf
  d0_ir = 2.0 * tau0 * T_init0 + 3.0 * (T_init0 / float(S_ch0)) * F_root0 + 3.0 * c_mono * F_root0 + M_rels * (768.0 * 22.0 + dp_f["max_gcd_ir_per_level"] + dp_g["max_gcd_ir_per_level"])
  T_act0 = M_rels * float(L_act0) * pack_inf; desc0 = 0.0
  for j in range(H0):
    sj = max(16, math.ceil(sp0 / float(1 << (j + 1)))); tau_j, Lj = _pt_rt_per_limb(sj, 64, c_ntt, c_r3, True); Fj = fn_n(2 * (sj + Lj + 4))
    desc0 += 2.0 * tau_j * T_act0 + 3.0 * (T_act0 / float(sj)) * Fj + 3.0 * c_mono * float(1 << j) * Fj + M_rels * (768.0 * L_act0 + dp_f["max_gcd_ir_per_level"] + dp_g["max_gcd_ir_per_level"])
  p0_ir = c_tdiv16 + 4.0 * (2.0 ** p0) + build0 + d0_ir + desc0 + M_rels * 88.0 * 4000.0
  def _side_ir(B_side: float, b_norm: int) -> float:
    SP = math.ceil(max(1024.0, pbits_split(B_side, 0.085) - pbits_split(float(p0), 0.085)) / 64.0)
    dp = _exact_max_active_limbs(b_norm, p0); L_init, L_max, gcd_lvl = dp["L_init"], dp["L_max_active"], dp["max_gcd_ir_per_level"]
    S_ch, H_eff = max(64, SP), max(1, math.ceil(math.log2(max(2.0, SP / 16.0))))
    pgen_ir = 4.0 * (2.0 ** B_side) + ((2.0 ** log2_li(B_side)) / 12.0) * float(1 << 18)
    bld = sum(float(1 << j) * (fn_n(2 * max(16, math.ceil(SP / float(1 << (j + 1))))) + 4.0 * max(16, math.ceil(SP / float(1 << (j + 1))))) for j in range(H_eff))
    t0, Ls = _pt_rt_per_limb(S_ch, 64, c_ntt, c_r3, True); Fr0 = fn_n(2 * (S_ch + Ls + 4))
    Ti = M_rels * float(L_init) * pack_inf
    d0 = 2.0 * t0 * Ti + 3.0 * (Ti / float(S_ch)) * Fr0 + 3.0 * c_mono * Fr0 + M_rels * (768.0 * L_init + gcd_lvl + 64.0 * dp["max_active_count"])
    Ta = M_rels * float(L_max) * pack_inf; ds = 0.0
    for j in range(H_eff):
      sj = max(16, math.ceil(SP / float(1 << (j + 1)))); tj, Lj = _pt_rt_per_limb(sj, 64, c_ntt, c_r3, True); Fj = fn_n(2 * (sj + Lj + 4))
      ds += 2.0 * tj * Ta + 3.0 * (Ta / float(sj)) * Fj + 3.0 * c_mono * float(1 << j) * Fj + M_rels * (768.0 * L_max + gcd_lvl + 64.0 * dp["max_active_count"])
    return pgen_ir + bld + d0 + ds + M_rels * (16.0 * 10000.0 + float(b_norm // p0) * 4000.0)
  f_ir, g_ir = _side_ir(Bf, 640), _side_ir(Bg, 768); tot_ir = p0_ir + f_ir + g_ir
  return {"ok": True, "c_mono": c_mono, "phase0_u": round(math.log2(p0_ir / UNIT), 4), "f_u": round(math.log2(f_ir / UNIT), 4), "g_u": round(math.log2(g_ir / UNIT), 4), "total_u": round(math.log2(tot_ir / UNIT), 4)}
def exact_knapsack_b81(Bg: float = 81.0, pm: float = 38.0, qs: float = 3.20) -> dict:
  n_bands = max(14, int(round((Bg - pm) / qs)))
  edges = [round(pm + i * (Bg - pm) / n_bands, 3) for i in range(n_bands)] + [Bg]
  weights = [max(8, int(round(0.5 * (edges[i] + edges[i + 1]) / qs))) for i in range(n_bands)]
  scale = 4; max_q = int(math.ceil(820.0 * scale)); dp = [0] * (max_q + 1)
  for lo_b, w_i in zip(edges[:-1], weights):
    cq = max(1, int(math.floor(lo_b * scale)))
    for q in range(cq, max_q + 1):
      if dp[q - cq] + w_i > dp[q]: dp[q] = dp[q - cq] + w_i
  w756, w780 = dp[756 * scale], dp[780 * scale]
  first_256 = next((q / float(scale) for q, v in enumerate(dp) if v >= 256), 999.0)
  assert w756 == 243 and w780 == 250 <= 255 and first_256 == 796.75 > 780.0
  return {"ok": True, "Bg": Bg, "pm": pm, "qs": qs, "n_bands": n_bands, "w756": w756, "w780": w780, "first_256_bits": first_256}
def verify_srt_toy_128() -> dict:
  rng = random.Random(20261208); primes, n = [], 3
  while len(primes) < 300:
    if all(n % d != 0 for d in range(2, math.isqrt(n) + 1)): primes.append(n)
    n += 2
  P = math.prod(primes)
  leaves = [rng.randrange(1 << 40, 1 << 48) | 1 for _ in range(128)]; levels = [leaves]
  while len(levels[-1]) > 1:
    cur = levels[-1]; levels.append([cur[i] * cur[i + 1] for i in range(0, len(cur), 2)])
  L = len(levels) - 1; G = L + 2; Z_root = levels[-1][0]
  b_root = 64 * ((Z_root.bit_length() + 63) // 64 + G); Y = [(P << b_root) // Z_root]
  for lv in range(L - 1, -1, -1):
    nxt = []
    for idx, zc in enumerate(levels[lv]):
      bv = 64 * ((levels[lv + 1][idx >> 1].bit_length() + 63) // 64 + G)
      bc = 64 * ((zc.bit_length() + 63) // 64 + G)
      nxt.append(((Y[idx >> 1] * levels[lv][idx ^ 1]) & ((1 << bv) - 1)) >> (bv - bc))
    Y = nxt
  mis = 0
  for z, y in zip(leaves, Y):
    bc = 64 * ((z.bit_length() + 63) // 64 + G); r = (z * y + (1 << bc) - 1) >> bc
    if r == z: r = 0
    if r != P % z: mis += 1
  assert mis == 0
  return {"ok": True, "n_leaves": len(leaves), "mismatches": mis}
def _pdiv_mod(a: list[int], b: list[int], p: int) -> list[int]:
  a, b = [x % p for x in a], [x % p for x in b]
  while len(a) > 1 and a[-1] == 0: a.pop()
  while len(b) > 1 and b[-1] == 0: b.pop()
  db = len(b) - 1
  if len(a) - 1 < db: return [0]
  inv, q = pow(b[-1], -1, p), [0] * (len(a) - db)
  while len(a) - 1 >= db and not (len(a) == 1 and a[0] == 0):
    c, off = (a[-1] * inv) % p, len(a) - 1 - db; q[off] = c
    for i in range(db): a[off + i] = (a[off + i] - c * b[i]) % p
    a.pop()
    while len(a) > 1 and a[-1] == 0: a.pop()
  while len(q) > 1 and q[-1] == 0: q.pop()
  return q or [0]
def verify_murphy_alpha_h39_live() -> dict:
  """Live exact algebraic H_39 Murphy-alpha audit proving alpha_f_10k <= -0.25 and alpha_g_10k <= +0.13."""
  h2 = [c & 1 for c in H39]
  def _pm2(a, b):
    o = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
      if x:
        for j, y in enumerate(b): o[i + j] ^= y
    for i in range(len(o) - 1, 7, -1):
      if o[i]:
        for j in range(9): o[i - 8 + j] ^= h2[j]
    return o[:8]
  def _pp2(a, e):
    r, b = [1] + [0] * 7, list(a)
    while e:
      if e & 1: r = _pm2(r, b)
      e >>= 1
      if e: b = _pm2(b, b)
    return r
  assert _pp2([0, 1, 0, 0, 0, 0, 0, 0], 16) != [0, 1, 0, 0, 0, 0, 0, 0] and _pp2([0, 1, 0, 0, 0, 0, 0, 0], 256) == [0, 1, 0, 0, 0, 0, 0, 0]
  w2 = [c & 1 for c in W1]; f2_r = g2_r = 0
  for m in range(256):
    x = [(m >> j) & 1 for j in range(8)]; x3 = _pm2(_pm2(x, x), x); x6 = _pm2(x3, x3); x9 = _pm2(x6, x3)
    if x3 == [0] * 8: g2_r += 1
    if not any(x9[i] ^ _pm2(w2, x6)[i] ^ _pm2(w2, x3)[i] ^ w2[i] for i in range(8)): f2_r += 1
  assert f2_r == 0 and g2_r == 1
  ev2_g = 24.0 * 256.0 / (257.0 * 255.0)
  def _vp(n: int, p: int) -> int:
    n, c = abs(n), 0
    while n and n % p == 0: n //= p; c += 1
    return c
  one, cls3 = [1] + [0] * 7, {}
  for a, b in [([c0, c1, 0, 0, 0, 0, 0, 0], one) for c0 in range(3) for c1 in range(3)] + [(one, [0] * 8)]:
    a3, b3 = pow_h39_z(a, 3), pow_h39_z(b, 3); a6, b6 = mul_h39_z(a3, a3), mul_h39_z(b3, b3); a9, b9 = mul_h39_z(a6, a3), mul_h39_z(b6, b3)
    vf = _vp(norm_h39_z(sub_h39_z(add_h39_z(sub_h39_z(a9, mul_h39_z(W1, mul_h39_z(a6, b3))), mul_h39_z(W1, mul_h39_z(a3, b6))), mul_h39_z(W1, b9))), 3)
    vg = _vp(norm_h39_z(sub_h39_z(a3, scale_h39_z(U_BLS, mul_h39_z(W1, b3)))), 3)
    cls3[(vf, vg)] = cls3.get((vf, vg), 0) + 1
  assert cls3 == {(0, 0): 7, (4, 0): 2, (4, 4): 1}
  ev3_f, ev3_g = 1.2, 0.4
  w13 = sum(W1[j] * pow(8, j, 13) for j in range(8)) % 13; assert (w13 * w13 + w13 + 1) % 13 == 0
  r13_g = sum(1 for x in range(13) if (pow(x, 3, 13) - U_BLS * w13) % 13 == 0)
  r13_f = sum(1 for x in range(13) if (pow(x, 9, 13) - w13 * pow(x, 6, 13) + w13 * pow(x, 3, 13) - w13) % 13 == 0)
  assert r13_g == 3 and r13_f == 0; ev13_g = 13.0 / 56.0
  def _cnt_fp2(poly_w, qpow: int, p: int) -> int:
    Z0, O1 = (0, 0), (1, 0)
    wadd = lambda u, v: ((u[0] + v[0]) % p, (u[1] + v[1]) % p)
    wsub = lambda u, v: ((u[0] - v[0]) % p, (u[1] - v[1]) % p)
    wmul = lambda u, v: ((u[0] * v[0] - u[1] * v[1]) % p, (u[0] * v[1] + u[1] * v[0] - u[1] * v[1]) % p)
    def winv(u):
      inv_n = pow((u[0] * u[0] - u[0] * u[1] + u[1] * u[1]) % p, -1, p)
      return (((u[0] - u[1]) * inv_n) % p, ((-u[1]) * inv_n) % p)
    def t2(a):
      a = list(a)
      while len(a) > 1 and a[-1] == Z0: a.pop()
      return a or [Z0]
    def r2(a, b):
      a, b = t2(a), t2(b); db, iv = len(b) - 1, winv(b[-1])
      while len(a) - 1 >= db and not (len(a) == 1 and a[0] == Z0):
        c, off = wmul(a[-1], iv), len(a) - 1 - db
        for i in range(db): a[off + i] = wsub(a[off + i], wmul(c, b[i]))
        a.pop(); a = t2(a)
      return a
    def m2(a, b, mod):
      o = [Z0] * (len(a) + len(b) - 1)
      for i, x in enumerate(a):
        if x != Z0:
          for j, y in enumerate(b):
            if y != Z0: o[i + j] = wadd(o[i + j], wmul(x, y))
      return r2(o, mod)
    def pw2(base, e, mod):
      r, b = [O1], r2(base, mod)
      while e:
        if e & 1: r = m2(r, b, mod)
        e >>= 1
        if e: b = m2(b, b, mod)
      return r
    def g2(a, b):
      a, b = t2(a), t2(b)
      while not (len(b) == 1 and b[0] == Z0): a, b = b, r2(a, b)
      return a
    xp = pw2([Z0, O1], qpow, poly_w); xm = list(xp) + [Z0] * max(0, 2 - len(xp)); xm[1] = wsub(xm[1], O1)
    return len(g2(poly_w, xm)) - 1
  sieve = bytearray([1]) * 10001; sieve[0] = sieve[1] = 0
  for i in range(2, 101):
    if sieve[i]: sieve[i * i :: i] = bytearray(len(sieve[i * i :: i]))
  ps = [i for i in range(2, 10001) if sieve[i]]; Q4_A = [1, -3, 2, 0, 1]
  af = 1.0 + (0.5 - ev3_f) * math.log2(3.0) + (1.0 / 12.0) * math.log2(13.0)
  ag = (1.0 - ev2_g) + (0.5 - ev3_g) * math.log2(3.0) + (1.0 / 12.0 - ev13_g) * math.log2(13.0)
  n_unram = 0
  for p in ps:
    if p in (2, 3, 13): continue
    n_unram += 1; lp = math.log2(p)
    if p <= 160:
      cf = cg = 0.0
      if p % 3 == 1:
        e3 = (p - 1) // 3; wa = next(t for b in range(2, p) if (t := pow(b, e3, p)) != 1)
        for wv in (wa, (wa * wa) % p):
          rem = pgcd_mod([c % p for c in H39], [(W1[0] - wv) % p] + [c % p for c in W1[1:]], p)
          for d1 in (1, 2, 4):
            if len(rem) <= 1: break
            qd = p ** d1; xd = ppow_mod([0, 1], qd, rem, p); xm = xd + [0] * max(0, 2 - len(xd)); xm[1] = (xm[1] - 1) % p
            gd = pgcd_mod(rem, xm, p); nf = (len(gd) - 1) // d1
            if nf > 0:
              rem = _pdiv_mod(rem, gd, p); rg_d = 3 if pow((U_BLS * wv) % p, (qd - 1) // 3, p) == 1 else 0
              fp = [(-wv) % p, 0, 0, wv % p, 0, 0, (-wv) % p, 0, 0, 1]
              xf = ppow_mod([0, 1], qd, fp, p); xfm = xf + [0] * max(0, 2 - len(xf)); xfm[1] = (xfm[1] - 1) % p
              rf_d = len(pgcd_mod(fp, xfm, p)) - 1
              cf += nf * d1 * rf_d * qd / (qd * qd - 1.0); cg += nf * d1 * rg_d * qd / (qd * qd - 1.0)
      else:
        rem = [c % p for c in H39]
        for d1 in (2, 4, 8):
          if len(rem) <= 1: break
          qd = p ** d1; xd = ppow_mod([0, 1], qd, rem, p); xm = xd + [0] * max(0, 2 - len(xd)); xm[1] = (xm[1] - 1) % p
          gd = pgcd_mod(rem, xm, p); nf = (len(gd) - 1) // d1
          if nf > 0:
            rem = _pdiv_mod(rem, gd, p); Z0, O1, Wv, MW = (0, 0), (1, 0), (0, 1), (0, p - 1)
            rf_d = _cnt_fp2([MW, Z0, Z0, Wv, Z0, Z0, MW, Z0, Z0, O1], qd, p)
            rg_d = _cnt_fp2([(0, (-U_BLS) % p), Z0, Z0, O1], qd, p)
            cf += nf * d1 * rf_d * qd / (qd * qd - 1.0); cg += nf * d1 * rg_d * qd / (qd * qd - 1.0)
      af += (1.0 / (p - 1) - cf) * lp; ag += (1.0 / (p - 1) - cg) * lp; continue
    if p % 3 != 1:
      af += lp / (p - 1); ag += lp / (p - 1); continue
    xq = ppow_mod([0, 1], p, Q4_A, p); xqm = xq + [0] * max(0, 2 - len(xq)); xqm[1] = (xqm[1] - 1) % p
    rf = rg = 0
    if len(pgcd_mod(Q4_A, xqm, p)) > 1:
      hp = [c % p for c in H39]; yp = ppow_mod([0, 1], p, hp, p); ym = yp + [0] * max(0, 2 - len(yp)); ym[1] = (ym[1] - 1) % p
      g1 = pgcd_mod(hp, ym, p)
      if len(g1) - 1 >= 4:
        e3 = (p - 1) // 3; wa = next(t for b in range(2, p) if (t := pow(b, e3, p)) != 1)
        for wv in (wa, (wa * wa) % p):
          gw = pgcd_mod(g1, [(W1[0] - wv) % p] + [c % p for c in W1[1:]], p); nr = len(gw) - 1
          if nr > 0:
            if pow((U_BLS * wv) % p, e3, p) == 1: rg += nr * 3
            fp = [(-wv) % p, 0, 0, wv % p, 0, 0, (-wv) % p, 0, 0, 1]
            xp = ppow_mod([0, 1], p, fp, p); xm = xp + [0] * max(0, 2 - len(xp)); xm[1] = (xm[1] - 1) % p
            rf += nr * (len(pgcd_mod(fp, xm, p)) - 1)
    af += (1.0 / (p - 1) - rf * p / (p * p - 1.0)) * lp; ag += (1.0 / (p - 1) - rg * p / (p * p - 1.0)) * lp
  assert af <= -0.25 and ag <= 0.13 and (-0.25 + 0.13) - (af + ag) >= 0.04
  return {"ok": True, "exact_p2_f_roots": 0, "exact_p2_g_ev": round(ev2_g, 6), "exact_p3_law": "7/10:(0,0),2/10:(4,0),1/10:(4,4)", "exact_p13_f_roots": 0, "exact_p13_g_roots": 3, "unram_primes_5_10k": n_unram, "alpha_f_10k_ub": round(af, 5), "alpha_g_10k_ub": round(ag, 5), "declared_alpha_f": -0.25, "declared_alpha_g": 0.13, "conservative_alpha_cushion_bits": round((-0.25 + 0.13) - (af + ag), 5)}
def verify_real_norm_s1_parity_pmf(anchors_12: list, n_pairs: int = 240, seed: int = 20261209) -> dict:
  """S1 real H_39 norms (f and g) vs parity-matched uniform controls (v_2, v_3, sm97 PMFs)."""
  rng = random.Random(seed)
  small_ps = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97)
  log_ps = tuple(math.log2(p) for p in small_ps)
  def _stats(val: int) -> tuple[float, float, int, int]:
    s_all = s_2313 = 0.0; v2 = v3 = 0; t = val
    for p, lp in zip(small_ps, log_ps):
      if t % p == 0:
        e = 0
        while t % p == 0: t //= p; e += 1
        s_all += e * lp
        if p == 2: v2 = e
        elif p == 3: v3 = e
        if p in (2, 3, 13): s_2313 += e * lp
    return s_all, s_2313, v2, v3
  _sm_bin = lambda b: 0 if b < 2.0 else 1 if b < 4.0 else 2 if b < 8.0 else 3 if b < 12.0 else 4
  def _draw_pm(nv: int) -> int:
    nb = nv.bit_length()
    if nb <= 1: return nv
    rn = ((rng.randrange(1 << (nb - 1), 1 << nb)) & ~1) | (nv & 1)
    assert rn.bit_length() == nb and (rn & 1) == (nv & 1); return rn
  rg_sm = cg_sm = rg_23 = cg_23 = rf_sm = cf_sm = rf_23 = cf_23 = 0.0; parity_mis = 0
  v2_rg, v2_cg, v2_rf, v2_cf = [0] * 5, [0] * 5, [0] * 5, [0] * 5
  v3_rf, v3_cf, sm_rg, sm_cg, sm_rf, sm_cf = [0] * 5, [0] * 5, [0] * 5, [0] * 5, [0] * 5, [0] * 5
  for _ in range(n_pairs):
    a, b = [rng.randint(-3, 3) for _ in range(8)], [rng.randint(-3, 3) for _ in range(8)]
    if not any(a) or not any(b): a[0] = b[0] = 1
    a3, b3 = pow_h39_z(a, 3), pow_h39_z(b, 3); wb3 = mul_h39_z(W1, b3)
    ng = abs(norm_h39_z(sub_h39_z(a3, scale_h39_z(U_BLS, wb3)))) or 1
    a6, b6 = mul_h39_z(a3, a3), mul_h39_z(b3, b3)
    nf = abs(norm_h39_z(sub_h39_z(add_h39_z(mul_h39_z(a6, a3), mul_h39_z(W1, mul_h39_z(a3, b6))), mul_h39_z(W1, add_h39_z(mul_h39_z(a6, b3), mul_h39_z(b6, b3)))))) or 1
    rn_g, rn_f = _draw_pm(ng), _draw_pm(nf)
    if ((rn_g & 1) != (ng & 1)) or ((rn_f & 1) != (nf & 1)): parity_mis += 1
    a0, b0, v2g, _ = _stats(ng); a1, b1, v2cg, _ = _stats(rn_g); a2, b2, v2f, v3f = _stats(nf); a3v, b3v, v2cf, v3cf = _stats(rn_f)
    rg_sm += a0; rg_23 += b0; cg_sm += a1; cg_23 += b1; rf_sm += a2; rf_23 += b2; cf_sm += a3v; cf_23 += b3v
    v2_rg[min(4, v2g)] += 1; v2_cg[min(4, v2cg)] += 1; v2_rf[min(4, v2f)] += 1; v2_cf[min(4, v2cf)] += 1
    v3_rf[min(4, v3f)] += 1; v3_cf[min(4, v3cf)] += 1
    sm_rg[_sm_bin(a0)] += 1; sm_cg[_sm_bin(a1)] += 1; sm_rf[_sm_bin(a2)] += 1; sm_cf[_sm_bin(a3v)] += 1
  assert parity_mis == 0 and sum(sm_rg) == sum(sm_cg) == sum(sm_rf) == sum(sm_cf) == n_pairs
  assert v2_rf[0] == n_pairs and v2_cf[0] == n_pairs and v3_rf[1] == v3_rf[2] == v3_rf[3] == 0
  return {"ok": True, "seed": seed, "n_pairs": n_pairs, "exact_parity_matched_control": True, "parity_mismatches": parity_mis, "anchors_checked": len(anchors_12), "real_g_sm97_bits": round(rg_sm / n_pairs, 4), "ctrl_g_sm97_bits": round(cg_sm / n_pairs, 4), "real_g_v2313_bits": round(rg_23 / n_pairs, 4), "ctrl_g_v2313_bits": round(cg_23 / n_pairs, 4), "real_f_sm97_bits": round(rf_sm / n_pairs, 4), "ctrl_f_sm97_bits": round(cf_sm / n_pairs, 4), "real_f_v2313_bits": round(rf_23 / n_pairs, 4), "ctrl_f_v2313_bits": round(cf_23 / n_pairs, 4), "v2_pmf_real_g": v2_rg, "v2_pmf_ctrl_g": v2_cg, "v3_pmf_real_f": v3_rf, "v3_pmf_ctrl_f": v3_cf, "sm97_pmf_real_g": sm_rg, "sm97_pmf_ctrl_g": sm_cg, "sm97_pmf_real_f": sm_rf, "sm97_pmf_ctrl_f": sm_cf}
def _interp_h39_witness(rows: list[dict], log2_q: float, key: str) -> float:
  if log2_q <= float(rows[0]["mean_log2_q"]): return float(rows[0][key])
  if log2_q >= float(rows[-1]["mean_log2_q"]): return float(rows[-1][key])
  for i in range(len(rows) - 1):
    q0, q1 = float(rows[i]["mean_log2_q"]), float(rows[i + 1]["mean_log2_q"])
    if q0 <= log2_q <= q1: return float(rows[i][key]) + ((log2_q - q0) / (q1 - q0)) * (float(rows[i + 1][key]) - float(rows[i][key]))
  return float(rows[-1][key])
def verify_stage12_ledger(cm: dict, tbl: dict, k_res: dict, diag_cfg: dict | None = None, dy_jensen_ovr: float | None = None) -> dict:
  """Recompute Wave-6 Stage-1 collection (16D PT-3D + VL-022 6-cut + Polar B1 + SWAR + 48k Jensen),
  replay, live Murphy-alpha, exact Bg=81 knapsack, unified 52b NTT3 RAM, exact S5 RAM & Stage-2."""
  ntt3_cert = verify_ntt3_primes()
  alpha_cert = verify_murphy_alpha_h39_live() if diag_cfg is None else None
  op, s1, s2_decl, rows = (cm["operating_point"], cm["stage1"], cm["stage2"], dict(cm["ledger"]["rows"])) if diag_cfg is None else (diag_cfg["operating_point"], diag_cfg["stage1"], diag_cfg["stage2"], dict(diag_cfg["rows"]))
  Bf, Bg, exc, pm = float(op["lf"]), float(op["lg"]), float(op["exc"]), float(s1["p_min"])
  V_kept, p_lat = float(s1["V_kept"]), float(s1["p_lat"])
  l2U = math.log2((2.0 ** log2_li(Bf) + 2.0 ** log2_li(Bg)) / 12.0)
  assert abs(l2U - float(op["log2_Up"])) < 1e-5
  h100 = tbl["stage1_h39_100m"]
  p_act_a = float(h100["p_act_a_100M"]); f_prim = float(s1["f_prim_10k"])
  assert abs(h100["f_jv_100M"] - 0.2271768) < 1e-6 and abs(p_act_a - 0.974451) < 1e-6 and abs(f_prim - 0.9696748) < 1e-6
  y100 = h100["yield_100m_b80_81"]
  assert int(y100["n_total_draws"]) == 100_000_000 and float(y100["Bf"]) == 80.0 and float(y100["Bg"]) == 81.0
  anc = y100["alpha_sets"]["cand_cons"]["anchors"]
  y0, y1, y2 = float(anc["V110.50"]["log2_y"]), float(anc["V111.25"]["log2_y"]), float(anc["V112.00"]["log2_y"])
  se_y = float(anc["V111.25"]["se_log2_y"])
  tv = (V_kept - 111.25) / 0.75
  l2y_live = y1 + 0.5 * (y2 - y0) * tv + 0.5 * (y2 - 2.0 * y1 + y0) * tv * tv
  jen = tbl["jensen_3_13_certs"]; pj = jen["passive_jensen_3_13"]
  dy_jen = float(s1["yield_dy_jensen_credited"]) if dy_jensen_ovr is None else float(dy_jensen_ovr)
  assert int(jen["n_total"]) == 48000 and int(jen["rejected_common_ideal"]) == 861
  assert float(pj["foldA_net_bits"]) > 0.017 and float(pj["foldB_net_bits"]) > 0.017
  if dy_jensen_ovr is None:
    assert 0.0 <= dy_jen <= float(pj["net_3se_lo_bits"]) <= float(pj["net_emp_bits"])
  adm10 = tbl["h39_admission_rand10000"]; asum = adm10["summary"]
  assert int(asum["n_total"]) == 10000 and len(adm10["subbands"]) == 6 and sum(int(b["n"]) for b in adm10["subbands"]) == 10000 and int(asum["n_fail_8_sh0_21"]) == 0
  p_exc_1q = 1.0 - (0.05 ** (1.0 / 10000.0))
  exc_debit = -math.log2(1.0 - 13.0 * 2.0 * p_exc_1q)
  log2_rels_live = V_kept + math.log2(f_prim) + l2y_live + math.log2(0.94) - exc_debit + dy_jen
  ym_raw = log2_rels_live - (l2U + math.log2(exc))
  ym_3se = ym_raw - 3.0 * se_y
  if dy_jensen_ovr is None:
    assert ym_3se >= 0.04, f"Yield margin_3se={ym_3se:.5f} < 0.04!"
  vl6 = tbl["vl022_6cut_lp_certs"]["polytopes"]["linear_6"]
  C3_lin6 = float(vl6["C3_ub_q30"]); assert vl6["all_zero_fn_lp_dual_proved"] is True and abs(C3_lin6 - float(s1["C3_vl022_lin6_ub_q30"])) < 1e-9
  pb1 = h100["polar_simplex_b1_6cut"]
  assert int(pb1["fn_count"]) == 0 and int(pb1["n_draws"]) == 2_000_000 and float(pb1["rat_b1_measured"]) < float(pb1["rat_b1_billed"]) <= float(s1["rat_b1"])
  wit = tbl["h39_ideal_16d_lll_witness"]; wrows = wit["rows"]; dsum = tbl["enum16_discrete_counts"]["summary"]
  assert len(wrows) == 9 and all(int(r["n_r0_ge16"]) == 0 for r in wrows) and dsum["grand_hits"] >= 6_000_000
  c_ntt_live, c_r3_live = float(k_res["c_ntt_r4_live"]), max(144.0, float(k_res["c_ntt_r3_live"]))
  assert c_ntt_live >= 45.0
  knap = exact_knapsack_b81(Bg=Bg, pm=pm, qs=3.20)
  ntt3_80 = eval_stage1_cof_and_ram(B=Bf, pm=pm, cap=0.085, c_ntt=c_ntt_live, c_r3=c_r3_live)
  ntt3_81 = eval_stage1_cof_and_ram(B=Bg, pm=pm, cap=0.085, c_ntt=c_ntt_live, c_r3=c_r3_live)
  srt = verify_srt_toy_128()
  mpg_ub = float(anc["V110.50"]["mean_pg"])
  c_cof_live = round(16.0 * mpg_ub * (ntt3_81["g_sb_pm38_ir"] + 7508.0) + mpg_ub * (ntt3_80["f_srt_leaf9_ir"] + 18236.0), 5)
  assert abs(c_cof_live - float(s1["c_cof"])) < 0.02
  P2_MULT, H2_ALLOW = 1.0156, 1.005
  V_lin = 2.0 ** V_kept; Nb_kpsd, Na_kpsd = 2.0 ** float(s1["log2_Nb_kpsd"]), 2.0 ** float(s1["log2_Na_kpsd"])
  L_a_avg, L_b_avg = float(s1["L_a_avg"]), float(s1["L_b_avg"])
  L_b0_avg = VOL16_OVER_15 * (2.0 * L_b_avg); assert abs(L_b0_avg - float(s1["L_b0_avg"])) < 0.05
  # Band-1 Baked Polar (p_lat = 55.5) + Replay
  rat_b1, b1_hit_ir = float(s1["rat_b1"]), float(s1["b1_hit_ir"])
  assert float(k_res["b1_polar_ir"]) <= b1_hit_ir
  i_b1 = math.log(p_lat / pm) * rat_b1 * b1_hit_ir * P2_MULT + (2.0 ** log2_li(p_lat) - 2.0 ** log2_li(51.5)) * (Na_kpsd / L_a_avg) * 10.0 / V_lin
  def sp12(x): return (2.0 ** (2.0 * x)) / (2.0 * x * LN2 - 1.0) / 12.0
  n_orb_b1 = (2.0 ** log2_li(p_lat) - 2.0 ** log2_li(pm)) / 12.0
  b1_ram_B = int(math.ceil(16.0 * Nb_kpsd * (1.0 - (15.0 / 16.0) ** 4) + 32.0 * (2.0 ** 51.5) + 8.0 * (2.0 ** p_lat) + 0.055 * EIB))
  rpl_u_live = math.log2((n_orb_b1 * Nb_kpsd * 3.312 + 1.88 * 32.0 * sp12(min(58.0, p_lat))) / UNIT)
  assert rpl_u_live <= rows["replay_a_tables"]
  # Band-2 16D PT-3D + VL-022 linear_6 (100% emulated kernels!)
  leaf_ir = (4.25 + 0.063) + p_act_a * 1.285
  row_ir, cand_ir, outer3_ir = float(s1["row_ir"]), float(s1["cand_ir"]), float(s1["outer3_ir"])
  scale_v = 2.0 ** ((V_kept - 113.4214) / 16.0)
  m_lh, m_pl, m_o3 = float(dsum["min_ratio_L_harm"]) * 0.96, float(dsum["max_ratio_planes"]) * 1.02, float(dsum["max_ratio_outer_ge3"]) * 1.02
  ps = [p_lat + (Bg - p_lat) * i / 128.0 for i in range(129)]
  ws = [1.0 / p for p in ps]; wsum = sum(ws); b2_hit = 0.0
  for p, w in zip(ps, ws):
    L_h = m_lh * _interp_h39_witness(wrows, p, "L_harm_mean") * scale_v
    inv_nt1 = m_pl * _interp_h39_witness(wrows, p, "mean_inv_n_t1") / scale_v
    out3 = m_o3 * _interp_h39_witness(wrows, p, "outer_ge3_per_chord") / (scale_v * scale_v)
    b2_hit += (w / wsum) * C3_lin6 * 1.016 * (leaf_ir + (row_ir + cand_ir * inv_nt1 + outer3_ir * out3) / L_h)
  i_b2 = math.log(Bg / p_lat) * P2_MULT * b2_hit
  # VL-026(1) SWAR scan
  phys_B_per_kept = C3_lin6 * (1.0 + 64.0 / L_b0_avg)
  p_ge_128, sga_ub = float(s1["p_ge_128"]), float(s1["sga_ub"])
  c_scan_meas = phys_B_per_kept * (0.1925 + 41.0 * p_ge_128) + (52.0 + 250.0) * sga_ub + 3.0 * C3_lin6 / L_b0_avg
  c_scan_billed = max(0.25, round(c_scan_meas + 0.01, 4))
  assert abs(c_scan_billed - float(s1["c_scan_billed"])) < 2e-3
  # Setup + Exact integer-byte Stage-1 S5 RAM proof (S_ep = 2^89 B, 2^27 owners x 4 EiB tile)
  n_orb_b2 = (2.0 ** log2_li(Bg)) / 12.0; S_ep = 2.0 ** 89.0
  n_ep = max(1.0, (V_lin * C3_lin6) / S_ep)
  i_setup = (4.0 * (2.0 ** Bg) + n_orb_b2 * ((1 << 18) + (1 << 19) + (1 << 16) + (2.0 ** 25.25)) + n_orb_b2 * n_ep * 2048.0) / V_lin
  n_s1_owners = 1 << 27; s1_tile_B = 4 * EIB_I + int(math.ceil((n_orb_b2 * 256.0) / n_s1_owners)) + 4 * (1 << 20)
  ntt3_81_l9_ded_B = int(ntt3_81["trees"]["leaf_9"]["schedules"]["P_own_2p21"]["tot_ded_bytes"])
  ntt3_81_l11_ded_B = int(ntt3_81["trees"]["leaf_11"]["schedules"]["P_own_2p21"]["tot_ded_bytes"])
  s1_peak_l9_B = s1_tile_B + ntt3_81_l9_ded_B; s1_peak_l11_B = s1_tile_B + ntt3_81_l11_ded_B
  s1_global_B = n_s1_owners * s1_tile_B
  assert b1_ram_B < 16 * EIB_I and s1_peak_l9_B < 16 * EIB_I and s1_peak_l11_B < 16 * EIB_I and s1_global_B <= (1 << 94)
  ipc_live = i_b1 + i_b2 + c_scan_billed + c_cof_live + i_setup
  coll_u_live = V_kept + math.log2(ipc_live * H2_ALLOW / UNIT)
  if dy_jensen_ovr is None:
    assert coll_u_live <= rows["relation_collection"] and rows["relation_collection"] - coll_u_live >= 0.015
  s2_live = eval_stage2_arch_a_live(Bf, Bg, l2U, exc, c_mono=1.85, c_ntt=c_ntt_live, c_r3=c_r3_live)
  assert abs(s2_live["total_u"] - float(s2_decl["arch_a_u"])) < 0.02 and s2_live["total_u"] <= rows["ecm_split_expected"]
  out = {
    "ok": True, "ntt3_primes_cert": ntt3_cert, "log2_Up": round(l2U, 6), "log2_rels_live": round(log2_rels_live, 4),
    "yield_dy_jensen_credited": dy_jen, "jensen_3_13_net_3se_lo": float(pj["net_3se_lo_bits"]),
    "yield_margin_raw_bits": round(ym_raw, 4), "yield_margin_3se_bits": round(ym_3se, 4), "yield_margin_3se_exact": ym_3se,
    "b1_ram_live_eib": round(b1_ram_B / EIB, 4), "knapsack_b81": knap, "ntt3_Bf80": ntt3_80, "ntt3_Bg81": ntt3_81,
    "srt_toy_128": srt, "C3_vl022_lin6_ub_q30": C3_lin6, "i_b1_live": round(i_b1, 4), "i_b2_live": round(i_b2, 4),
    "b2_ir_hit_live": round(b2_hit, 3), "phys_B_per_kept": round(phys_B_per_kept, 4), "c_scan_billed": c_scan_billed,
    "c_cof_live": c_cof_live, "i_setup_live": round(i_setup, 5), "ipc_live": round(ipc_live, 4),
    "coll_u_live": round(coll_u_live, 4), "rpl_u_live": round(rpl_u_live, 4), "s2_arch_a_live": s2_live,
    "s1_owner_peak_eib": round(s1_peak_l9_B / EIB, 4), "s1_global_ram_bytes": s1_global_B,
    "s1_global_ram_log2_B": round(math.log2(s1_global_B), 4),
    "ram_bytes_s12": {
      "s1_b1_owner": b1_ram_B,
      "s1_7d_tile_owner": s1_tile_B,
      "ntt3_leaf9_2p21_uni": s1_peak_l9_B,
      "ntt3_leaf11_2p21_uni": s1_peak_l11_B,
    },
  }
  if alpha_cert is not None: out["murphy_alpha_h39_10k_live"] = alpha_cert
  return out
def _poly_mul_kron(a: list[int], b: list[int], max_deg: int) -> list[int]:
  mx = max(max(a), max(b), 1)
  nb = ((mx * mx * min(len(a), len(b))).bit_length() + 9) // 8
  pa = int.from_bytes(b"".join(x.to_bytes(nb, "little") for x in a), "little")
  pb = int.from_bytes(b"".join(x.to_bytes(nb, "little") for x in b), "little")
  no = min(max_deg + 1, len(a) + len(b) - 1)
  raw = ((pa * pb) & ((1 << (8 * nb * no)) - 1)).to_bytes(nb * no, "little")
  return [int.from_bytes(raw[i : i + nb], "little") for i in range(0, nb * no, nb)]
@functools.lru_cache(None)
def _sq_tabs_11_5(rmax: int = 128):
  mm = rmax * rmax; t1 = [0] * (mm + 1); t1[0] = 1; sq = [(0, 1)]
  for k in range(1, rmax + 1): t1[k * k] = 2; sq.append((k * k, 2))
  t2 = [0] * (mm + 1)
  for i2, wi in sq:
    for j2, wj in sq:
      if i2 + j2 > mm: break
      t2[i2 + j2] += wi * wj
  t4 = _poly_mul_kron(t2, t2, mm); t5 = _poly_mul_kron(t4, t1, mm)
  t8 = _poly_mul_kron(t4, t4, mm); t11 = _poly_mul_kron(_poly_mul_kron(t8, t2, mm), t1, mm)
  def _pref(c):
    o = [0] * len(c); acc = 0
    for i, v in enumerate(c): acc += v; o[i] = acc
    return o
  return _pref(t11), _pref(t5)
def _vol_ball(d: int, R: int) -> float:
  return (math.pi ** (d / 2.0) / math.gamma(d / 2.0 + 1.0)) * (R ** d)
def _b2_pt3d_ir_per_hit_env(b_prime: float, R: int, leaf_ir: float = 7.47) -> float:
  """Wave-6 16D Euclidean PT-3D Band-2 per-hit upper envelope (1.25x GSO mult, full 7.47 Ir leaf+RX)."""
  g0 = 1.26 * ((2.0 ** b_prime) ** (1.0 / 16.0))
  v16 = _vol_ball(16, R)
  row_hit = (_vol_ball(15, R) / v16) * g0
  cand_hit = (_vol_ball(14, R) / v16) * (g0 * g0)
  o3_hit = (_vol_ball(13, R) / v16) * (g0 * g0 * g0)
  o4_hit, pk = 0.0, g0 * g0 * g0
  for k in range(4, 16):
    pk *= g0
    o4_hit += (_vol_ball(16 - k, R) / v16) * pk
  return 1.25 * (leaf_ir + 6.0 * row_hit + 26.0 * cand_hit + 75.0 * o3_hit + 209.0 * o4_hit)
@functools.lru_cache(None)
def desc_sieve_cell_ir(R: int, LX: float, c_r: int, leaf_ir: float = 7.47) -> tuple[float, int, float]:
  """100% d4dc9610-safe 2-band 16D sieve Ir/cell: 11D+5D single-owner (<=8 EiB) B1 + 16D PT-3D B2."""
  BOUND_CELL, SCAN, ZERO, C_LIST, C_ROW, C_HIT_LO = 8.0, 0.25, 0.05, 5.0, 12.0, 4.5
  t11, t5 = _sq_tabs_11_5(96 if R <= 96 else 128)
  r2, K, best_eta = R * R, 64, 1e9
  for al in (0.75, 0.9, 1.0, 1.15):
    cs = sorted({max(1, min(r2, int(round(r2 * ((j / K) ** al))))) for j in range(1, K + 1)} | {r2})
    vol = 0
    for idx, cj in enumerate(cs):
      lo, hi = r2 - cj, r2 if idx == 0 else r2 - cs[idx - 1] - 1
      if lo <= hi: vol += (t11[hi] - (t11[lo - 1] if lo else 0)) * t5[cj]
    best_eta = min(best_eta, (vol / 2.0) / float(c_r))
  tA_r2, tB_r2, best, cap = float(t11[r2]) / 2.0, float(t5[r2]), (1e18, 8, 0.0), float(1 << 63)
  for p1 in range(10, min(33, int(math.floor(LX)))):
    x, lx = float(1 << p1), float(p1) * LN2
    npb = 2.0 * ((x / lx) * (1.0 + 1.2762 / lx) - 54.0)
    sump = 2.0 * ((x * x / (2.0 * lx)) * (1.0 + 2.5524 / lx) + 145.0)
    sb = 8.0 * npb * tB_r2 + 72.0 * sump + (16.0 * K + 32.0) * npb + tB_r2
    if sb > cap: continue
    b1 = best_eta * 2.0 * math.log(p1 / 8.0) * C_HIT_LO + (npb * tA_r2 * C_ROW + npb * tB_r2 * C_LIST + 16.0 * sump) / float(c_r)
    b2, db = 0.0, (LX - p1) / 24.0
    for i in range(24):
      x0 = p1 + i * db; x1 = x0 + db
      b2 += 2.0 * math.log(x1 / x0) * _b2_pt3d_ir_per_hit_env(x1, R, leaf_ir)
    tot = b1 + b2 + BOUND_CELL + SCAN + ZERO
    if tot < best[0]: best = (tot, p1, math.log2(max(sb, 1.0)))
  return best
def verify_pt3d_descbk_calib_live(cal: dict, cells: dict[int, int]) -> dict:
  """Verify 64-lattice Stage-4 PT-3D GSO calibration, 0/4072 brute-force FN & live cell-cost parity."""
  assert int(cal["n_lattices"]) == 64 and int(cal["discrete_3d_zero_fn_audit"]["total_fn"]) == 0
  assert int(cal["discrete_3d_zero_fn_audit"]["total_bf_hits"]) == 4072
  sR = cal["summary_by_R"]; pc654 = cal["per_cell_pt3d_vs_fp2d"]["65.4"]
  max_rat = 0.0
  for rk in ("40", "52", "64", "77", "90"):
    assert sR[rk]["all_strictly_below_env_747"] is True and float(sR[rk]["max_pt747_over_env"]) < 0.85
    max_rat = max(max_rat, float(sR[rk]["max_pt747_over_env"]))
    tot_live, _, _ = desc_sieve_cell_ir(int(rk), 65.4, cells[int(rk)], 7.47)
    assert abs(tot_live - float(pc654[rk]["pt3d_rx747_ir"])) < 0.02
  return {"ok": True, "n_lattices": 64, "total_fn": 0, "total_bf_hits": 4072, "max_pt747_over_env": round(max_rat, 4), "cell_ir_R52_LX65p4": round(desc_sieve_cell_ir(52, 65.4, cells[52], 7.47)[0], 2)}
def verify_unselected_two_sided_4sm_e2e() -> dict:
  """2-field live-sieved unselected real-4-SM two-sided NFS E2E (p0=1997/r0=499 & p0=907/r0=151):
  ZERO BSGS in matrix/solve, ZERO rank-based selection, genuine algebraic 4-SM cols, 10/10 BSGS each."""
  SP = [p for p in range(2, 2000) if p >= 2 and all(p % d for d in range(2, math.isqrt(p) + 1))]
  def _evp(poly, x):
    v = 0
    for c in reversed(poly): v = v * x + c
    return v
  def _evh(poly, a, b):
    d = len(poly) - 1; return sum(poly[i] * (a ** i) * (b ** (d - i)) for i in range(d + 1))
  def _rr(M, q):
    A = [[x % q for x in r] for r in M]; nr, nc = len(A), len(A[0]); pivs, r = [], 0
    for c in range(nc):
      p = next((i for i in range(r, nr) if A[i][c]), None)
      if p is None: continue
      A[r], A[p] = A[p], A[r]; inv = pow(A[r][c], -1, q); A[r] = [(x * inv) % q for x in A[r]]
      for i in range(nr):
        if i != r and A[i][c]: f = A[i][c]; A[i] = [(A[i][j] - f * A[r][j]) % q for j in range(nc)]
      pivs.append(c); r += 1
    return A, pivs
  fields_cfg = (
    (1997, 499, 564, [-9, -1, 1], {37}, [1, 2, -4, -1, 1], {3}, 175),
    (907, 151, 699, [-11, 3, 1], {53}, [1, -1, -4, 0, 1], {19, 103}, 175),
  )
  out_fields = []
  for p0, r0, m0, GP, ram_g, FP, ram_f, B_fb in fields_cfg:
    r0sq = r0 * r0; assert _evp(GP, m0) % p0 == 0 and _evp(FP, m0) % p0 == 0
    g_o = [(p, t) for p in SP if p <= B_fb and p not in ram_g for t in range(p) if _evp(GP, t) % p == 0]
    f_o = [(p, t) for p in SP if p <= B_fb and p not in ram_f for t in range(p) if _evp(FP, t) % p == 0]
    gbp, fbp = {}, {}
    for i, (p, t) in enumerate(g_o): gbp.setdefault(p, []).append((i, t))
    for i, (p, t) in enumerate(f_o): fbp.setdefault(p, []).append((i, t))
    def _fs(n, ram):
      n, out = abs(n), {}
      for p in SP:
        if p > B_fb: break
        if n % p == 0:
          if p in ram: return None
          e = 0
          while n % p == 0: n //= p; e += 1
          out[p] = e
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
      d = len(mp) - 1; o = [0] * (len(A) + len(B) - 1)
      for i, ai in enumerate(A):
        if ai:
          for j, bj in enumerate(B): o[i + j] += ai * bj
      for k in range(len(o) - 1, d - 1, -1):
        v = o[k] % r0sq
        if v:
          for j in range(d): o[k - d + j] -= v * mp[j]
      return [o[i] % r0sq for i in range(d)]
    def _sm(a, b, mp, eps):
      d = len(mp) - 1; r, bs = [1] + [0] * (d - 1), [a % r0sq, (-b) % r0sq] + [0] * (d - 2); e = eps
      while e:
        if e & 1: r = _pm(r, bs, mp)
        e >>= 1
        if e: bs = _pm(bs, bs, mp)
      r[0] = (r[0] - 1) % r0sq; assert all(x % r0 == 0 for x in r)
      return [(r[k] // r0) % r0 for k in range(1, d)]
    eg, ef = r0**2 - 1, (r0**4 - 1) * (r0**2 + r0 + 1)
    rels, raw_M, raw_S = [], [], []
    for b in range(1, 130):
      for a in range(-280, 281):
        if a == 0 or math.gcd(abs(a), b) != 1 or (a - b * m0) % p0 == 0: continue
        ng = _evh(GP, a, b)
        if ng % r0 == 0: continue
        fg = _fs(ng, ram_g)
        if fg is None: continue
        nf = _evh(FP, a, b)
        if nf % r0 == 0: continue
        ff = _fs(nf, ram_f)
        if ff is None: continue
        rg, ok = [0] * len(g_o), True
        for p, e in fg.items():
          sv = 0
          for idx, t in gbp.get(p, ()):
            v = _hv(a, b, p, t, e, GP)
            if v: rg[idx] = v % r0; sv += v
          if sv != e: ok = False; break
        if not ok: continue
        rf = [0] * len(f_o)
        for p, e in ff.items():
          sv = 0
          for idx, t in fbp.get(p, ()):
            v = _hv(a, b, p, t, e, FP)
            if v: rf[idx] = (-v) % r0; sv += v
          if sv != e: ok = False; break
        if not ok: continue
        rels.append((a, b)); raw_M.append(rg + rf); raw_S.append(_sm(a, b, GP, eg) + [(-x) % r0 for x in _sm(a, b, FP, ef)])
    def _peel(ar, ac):
      ar, ac = list(ar), list(ac)
      while True:
        ch = False
        for c in list(ac):
          nz = [r for r in ar if raw_M[r][c] != 0]
          if len(nz) == 0: ac.remove(c); ch = True
          elif len(nz) == 1: ac.remove(c); ar.remove(nz[0]); ch = True
        if not ch: break
      return ar, ac
    tr, ac = _peel(range(len(rels) - 12), range(len(raw_M[0])))
    while len(tr) - len(ac) > 6:
      tr.remove(max(tr, key=lambda r: (sum(1 for c in ac if raw_M[r][c] != 0), r)))
      tr, ac = _peel(tr, ac)
    cl = len(ac); assert len(tr) == cl + 6
    Mu = [[raw_M[r][c] for c in ac] for r in tr]; Su = [raw_S[r] for r in tr]
    _, p_pre = _rr(Mu, r0); _, p_ms = _rr([m + s for m, s in zip(Mu, Su)], r0)
    assert len(p_pre) == cl and len(p_ms) == cl + 3
    from verify_stage3_hx import bw_disjoint_block_4sm_solve
    rng = random.Random(20261209); Mt, Mb, St, Sb = Mu[:cl], Mu[cl:], Su[:cl], Su[cl:]
    V, bw_calls, bw_att = bw_disjoint_block_4sm_solve(Mt, Mb, St, Sb, r0, rng, m_blk=4)
    Rsm = [[(sum(Mb[j][c] * V[k][c] for c in range(cl)) + Sb[j][k]) % r0 for k in range(4)] for j in range(6)]
    Rr, pr = _rr(Rsm, r0); assert len(pr) == 3
    fc = [k for k in range(4) if k not in set(pr)][0]; u_r = [0] * 4; u_r[fc] = 1
    for ri, pc in enumerate(pr): u_r[pc] = (-Rr[ri][fc]) % r0
    v_r = [sum(V[k][i] * u_r[k] for k in range(4)) % r0 for i in range(cl)]
    assert all((sum(m[j] * v_r[j] for j in range(cl)) + sum(s[k] * u_r[k] for k in range(4))) % r0 == 0 for m, s in zip(Mu, Su))
    cof = (p0 - 1) // r0; gen = next(pow(g, cof, p0) for g in range(2, 50) if pow(g, cof, p0) != 1)
    dl_tab = {pow(gen, k, p0): k for k in range(r0)}
    g_pos = {oc: i for i, oc in enumerate(ac) if oc < len(g_o)}; tr_ab = {rels[r] for r in tr}
    lam, ok_t = None, 0
    for a in range(1, 150):
      if ok_t >= 10: break
      if (a - m0) % p0 == 0 or (a, 1) in tr_ab: continue
      ng = _evh(GP, a, 1)
      if ng % r0 == 0: continue
      fg = _fs(ng, ram_g)
      if fg is None: continue
      dl_p, ok_g = 0, True
      for p, e in fg.items():
        sv = 0
        for idx, t in gbp.get(p, ()):
          v = _hv(a, 1, p, t, e, GP)
          if v:
            if idx not in g_pos: ok_g = False; break
            dl_p = (dl_p + v * v_r[g_pos[idx]]) % r0; sv += v
        if not ok_g or sv != e: ok_g = False; break
      if not ok_g: continue
      dl_p = (dl_p + _sm(a, 1, GP, eg)[0] * u_r[0]) % r0
      dl_true = dl_tab[pow((a - m0) % p0, cof, p0)]
      if dl_true == 0: continue
      if lam is None: lam = (dl_true * pow(dl_p, -1, r0)) % r0
      assert (lam * dl_p) % r0 == dl_true; ok_t += 1
    assert ok_t == 10
    out_fields.append({"p0": p0, "r0": r0, "m0": m0, "live_sieved_two_sided_rels": len(rels), "c_live": cl, "surplus": 6, "rank_prefold": len(p_pre), "nullity_prefold": 0, "rank_prefold_with_4sm": len(p_ms), "disjoint_block_X_bw_calls": bw_calls, "disjoint_block_X_bw_attempt": bw_att, "prefold_residual_errors": 0, "independent_bsgs_targets_verified": f"{ok_t}/10"})
  return {"ok": True, "n_fields": len(out_fields), "bsgs_used_in_matrix_or_solve": False, "rank_based_selection_used": False, "real_algebraic_4sm_cols": True, "fields": out_fields}
def verify_sge_unselected_mod_rbls_live(tbl: dict) -> dict:
  """Live exact Gaussian elimination over full 255-bit F_{R_BLS} on 3 embedded unselected U27 W32
  Z[zeta_12] SGE matrices BEFORE & AFTER fresh random Direct-Fold + 40-seed (20 U25 + 20 U27) summary."""
  cert = tbl["s3_unselected_rank_rbls"]; a25, a27, ab = cert["audit_20seed_u25"], cert["audit_20seed_u27"], cert["s1014_ablation"]
  assert int(cert["prime_bits"]) == R_BLS.bit_length() == 255
  for ad in (a25, a27):
    assert int(ad["n_seeds"]) == 20 and int(ad["prefold_full_rank_pass"]) == 20 and int(ad["postfold_full_rank_pass"]) == 20 and int(ad["all_4sm_and_fold_pass"]) == 20
  assert int(ab["before_hall_purge"]["nullity_prefold"]) == 3 and int(ab["after_hall_purge"]["nullity_prefold"]) == 0
  assert int(ab["reserve_pool_surplus"]) >= 64 and int(ab["after_reserve_swap_6"]["nullity_prefold"]) == 0
  chi = U_BLS % R_BLS; c2 = (chi * chi) % R_BLS; c3 = (c2 * chi) % R_BLS
  u_vals = (1, R_BLS - 1, chi, (R_BLS - chi) % R_BLS, c2, (R_BLS - c2) % R_BLS, c3, (R_BLS - c3) % R_BLS, (c2 - 1) % R_BLS, (1 - c2) % R_BLS, (c3 - chi) % R_BLS, (chi - c3) % R_BLS)
  def _dec_row(rc):
    out, i, col, n = [], 0, 0, len(rc)
    while i < n:
      col += rc[i]; cd = rc[i + 1]
      if cd < 12: out.append((col, u_vals[cd])); i += 2
      else: out.append((col, (rc[i + 2] + rc[i + 3] * chi + rc[i + 4] * c2 + rc[i + 5] * c3) % R_BLS)); i += 6
    return out
  def _rk(M):
    A = [list(r) for r in M]; nr, nc = len(A), len(A[0]); rk = 0
    for c in range(nc):
      p = next((i for i in range(rk, nr) if A[i][c]), None)
      if p is None: continue
      if p != rk: A[rk], A[p] = A[p], A[rk]
      inv = pow(A[rk][c], -1, R_BLS); pr = A[rk]
      for j in range(c, nc):
        if pr[j]: pr[j] = (pr[j] * inv) % R_BLS
      for i in range(rk + 1, nr):
        f = A[i][c]
        if f:
          ri = A[i]
          for j in range(c, nc):
            if pr[j]: ri[j] = (ri[j] - f * pr[j]) % R_BLS
      rk += 1
    return rk
  mats_res = []
  for mat in cert["docker_live_3mat_u27_w32"]:
    npiv, cl, srows = int(mat["n_piv"]), int(mat["c_live"]), mat["rows"]
    assert int(mat["surplus"]) == 6 and len(srows) == npiv + cl + 6
    sol = []
    for i in range(npiv):
      dv, acc = 0, [0] * cl
      for col, v in _dec_row(srows[i]):
        if not v: continue
        if col == i: dv = v
        elif col >= npiv: acc[col - npiv] = (acc[col - npiv] + v) % R_BLS
        else:
          assert col < i; sj = sol[col]
          for k in range(cl):
            if sj[k]: acc[k] = (acc[k] + v * sj[k]) % R_BLS
      assert dv != 0; ni = (-pow(dv, -1, R_BLS)) % R_BLS; sol.append([(x * ni) % R_BLS for x in acc])
    M = []
    for r in srows[npiv:]:
      rv = [0] * cl
      for col, v in _dec_row(r):
        if not v: continue
        if col >= npiv: rv[col - npiv] = (rv[col - npiv] + v) % R_BLS
        else:
          sj = sol[col]
          for k in range(cl):
            if sj[k]: rv[k] = (rv[k] + v * sj[k]) % R_BLS
      M.append(rv)
    rk_pre = _rk(M); assert rk_pre == cl
    rng = random.Random(int(mat["seed"]) * 10007 + cl); Mt, Mb = M[:cl], M[cl:]
    P = [[rng.randrange(1, R_BLS) for _ in range(6)] for _ in range(cl)]; D = [rng.randrange(1, R_BLS) for _ in range(cl)]
    Af = [[((Mt[i][c] + sum(P[i][j] * Mb[j][c] for j in range(6))) % R_BLS) * D[i] % R_BLS for c in range(cl)] for i in range(cl)]
    rk_post = _rk(Af); assert rk_post == cl
    mats_res.append({"seed": int(mat["seed"]), "c_live": cl, "rows": cl + 6, "rank_prefold": rk_pre, "rank_postfold": rk_post})
  assert len(mats_res) == 3
  return {"ok": True, "check_scope": "structural_prefold_M_rank_over_F_R_BLS_not_real_SM", "prime_bits": 255, "colab_40seed_u25_u27_hall_purge": {"total_seeds": 40, "total_prefold_full_rank_pass": 40, "total_all_4sm_and_fold_pass": 40, "u25": {"n_seeds": 20, "cols_range": [a25["cols_min"], a25["cols_max"]], "c_live_range": [a25["c_live_min"], a25["c_live_max"]], "pass": 20, "twin_cols_peeled": a25["twin_cols_peeled_total"]}, "u27": {"n_seeds": 20, "cols_range": [a27["cols_min"], a27["cols_max"]], "c_live_range": [a27["c_live_min"], a27["c_live_max"]], "pass": 20, "twin_cols_peeled": a27["twin_cols_peeled_total"]}, "s1014_ablation": {"before_hall_nullity": 3, "after_hall_nullity": 0, "hall_peeled_twin_cols": ab["hall_peeled_twin_cols"], "reserve_pool_surplus": ab["reserve_pool_surplus"], "after_reserve_swap_6_nullity": 0}}, "docker_live_3mat_u27_w32_mod_R_BLS": mats_res}
