"""verify_stage4_boot.py — Fortress Phase-2A Zero-BKZ 48D L_24 (VL-022 S=32, C=1 CP95 Range-Gated Boot,
2,048 holdout range gate, 2D (m, 1-h) Cover [2269,2322]x[one_minus_h,1.0], BA=1.0, H-EB1 cal) & Unaborted
Det-4Tier Interior (LX=65.4, K_surv=2.0, dm=0.125, mesh_b=384, P4-C, R78/R79/R80-clean)."""
from __future__ import annotations
import functools
import itertools
import math
import operator as _OP
from bisect import bisect_left
from fractions import Fraction as Fr
from math import ceil, floor, log, log1p, log2, sqrt
from audit_algebra import NTT3_PRIMES
from verify_kernels import desc_sieve_cell_ir, verify_pt3d_descbk_calib_live
from verify_fortress_cohorts import (
  KMAX, LN2, RSTEP, _bareiss_node_costs_live, _build_and_certify_rho_th_pair,
  _conv, _kappa_rho_hi, _kappa_rho_lo, _log2li_upper, _pk_k, _pm_k, _rho_hi,
  _rho_lo, _rho_series, _rho_tables, _smooth_part_upper, _ss_upper2_ord,
  _surv_upper, verify_vl022_single_basis_s32, verify_fortress_h5_cohorts_live,
  verify_m1_semiring_exact_fraction_audit,
)
UNIT = 2000.0
MESH_N = 96
PT3D_TABLE_BUILD_IR = 8_000_000.0
_SUMPROD = getattr(math, "sumprod", lambda a, b, _m=_OP.mul: math.fsum(map(_m, a, b)))
_NTT3_PROD = NTT3_PRIMES[0] * NTT3_PRIMES[1] * NTT3_PRIMES[2]
_LOG2_12 = log2(12.0)
_B1_FINE = tuple(sorted({int(round(2.0 ** (k / 2.0))) for k in range(12, 74)}))
_WHEELS = (30, 210, 2310, 30030, 510510)
_PHI_HALF = {30: 4, 210: 24, 2310: 240, 30030: 2880, 510510: 46080}
_NTT3_RATIOS = (100, 30, 200, 500, 1000, 1500, 1)
def _ntt3_F(M_prod: float, c_ntt: float = 50.625) -> float:
  m = ceil(max(M_prod, 1.0))
  if m <= 1: return 12.0
  sb = (2.0 * m * m + 4.0 * m) if m <= 256 else 1e30
  if m > (1 << 48): return 3.0 * _ntt3_F(ceil(m / 2.0), c_ntt) + 20.0 * m
  k = max(2, (m - 1).bit_length()); n2 = float(1 << k)
  c2 = c_ntt * n2 * k + (26.0 * n2 if (k & 1) else 0.0) + 100.0 * n2 + (512.0 * n2 if n2 > (1 << 26) else 0.0)
  n3 = 3.0 * float(1 << (k - 2))
  if n3 >= m and k >= 3: c2 = min(c2, c_ntt * n3 * (k - 2) + (26.0 * n3 if ((k - 2) & 1) else 0.0) + 244.0 * n3 + (512.0 * n3 if n3 > (1 << 26) else 0.0))
  return min(sb, c2)
@functools.lru_cache(None)
def _ss_grid_ecm(b1: int, b2: int):
  steps, base, top = 256, log2(b1), log2(b2)
  if top <= base: return base, (), (), (), ()
  span = top - base; inv_br = (1.0 / RSTEP) / base
  los = tuple(base + span * i / steps for i in range(steps))
  los_br = tuple(x * inv_br for x in los)
  wts = tuple(log((base + span * (i + 1) / steps) / (base + span * i / steps)) for i in range(steps))
  suf, acc = [0.0] * (steps + 1), 0.0
  for i in range(steps - 1, -1, -1): acc += wts[i]; suf[i] = acc
  return base, los, los_br, wts, tuple(suf)
@functools.lru_cache(None)
def _semismooth_lo_ecm(fbits: float, b1: int, b2: int) -> float:
  m = fbits - _LOG2_12; base, los, los_br, wts, suf = _ss_grid_ecm(b1, b2); u0 = m / base
  if u0 <= 1.0: return 1.0 - 1e-15
  tl = _rho_tables()[1]; ntab, inv_r = len(tl), 1.0 / RSTEP
  i0 = ceil(u0 * inv_r); acc = tl[i0] if i0 < ntab else 0.0
  if los:
    inv_br, cut = inv_r / base, bisect_left(los, m - base)
    if cut < 256: acc += suf[cut]
    if cut > 0:
      lo_i = bisect_left(los, m - (ntab - 1) / inv_br, 0, cut)
      if lo_i < cut:
        ms = m * inv_br
        while lo_i < cut and ceil(ms - los_br[lo_i]) >= ntab: lo_i += 1
        while cut > lo_i and (m - los[cut - 1]) <= base: cut -= 1; acc += wts[cut]
        if lo_i < cut: acc += _SUMPROD(map(tl.__getitem__, map(ceil, map(_OP.sub, itertools.repeat(ms), los_br[lo_i:cut]))), wts[lo_i:cut])
  return min(acc, 1.0 - 1e-15)
@functools.lru_cache(None)
def _tree_branch_caps_tab(S_lim: int = 2600):
  s_min = 31; dp_l2, dp_g = [0] * (S_lim + 1), [0.0] * (S_lim + 1)
  for S in range(S_lim + 1):
    bf = S + 1; Lf = max(2, (bf + 63) >> 6); bl2, bg = Lf * Lf, 2.0 * bf * (12 * Lf + 16)
    if S >= 2 * s_min:
      s_hi = S - s_min
      for s in [s_min] + [s for k in range(1, (bf >> 6) + 2) for s in ((k << 6) - 1, k << 6) if s_min < s <= s_hi]:
        bi = s + 1; Ls = max(2, (bi + 63) >> 6)
        v2, vg = Ls * Ls + dp_l2[S - s], 2.0 * bi * (12 * Ls + 16) + dp_g[S - s]
        if v2 > bl2: bl2 = v2
        if vg > bg: bg = vg
    dp_l2[S], dp_g[S] = bl2, bg
  return dp_l2, dp_g
def _tree_branch_caps(nb: int):
  S_max = nb - 1; dp_l2, dp_g = _tree_branch_caps_tab(max(2600, S_max))
  return dp_l2[S_max], dp_g[S_max]
@functools.lru_cache(None)
def _pmul_single_L(na: int, nb: int, L: int, mont5: float, c_ntt: float = 50.625) -> float:
  mul = mont5 * ((L * L) / 25.0); c_sb = float(na * nb) * mul; out_deg = na + nb - 1
  S = ceil((128 * L + max(1, ceil(log2(max(na, nb) + 2)))) / 64.0)
  out_limbs = out_deg * S + S; n_ntt = 1 << max(2, ceil(log2(out_limbs)))
  if n_ntt * ((1 << 64) - 1) ** 2 >= _NTT3_PROD or n_ntt > (1 << 48): return c_sb
  return min(c_sb, _ntt3_F(out_limbs, c_ntt) + 20.0 * out_limbs + out_deg * (2.0 * mul + 20.0 * L))
@functools.lru_cache(None)
def _pmul_tree_ms_mr(na: int, nb: int, L_full: int, mont5: float, c_ntt: float = 50.625) -> tuple[float, float]:
  ms, mr = _pmul_tree_ms_mr(na, nb, L_full - 1, mont5, c_ntt) if L_full > 2 else (0.0, 0.0)
  s_lo = max(32, 1 if L_full == 2 else 64 * (L_full - 1) + 1) - 1
  v = _pmul_single_L(na, nb, L_full, mont5, c_ntt)
  return (v if v > ms else ms), (v / float(s_lo) if v / float(s_lo) > mr else mr)
def _pmul_tree_cap(na: int, nb: int, L_full: int, mont5: float, c_ntt: float = 50.625) -> float:
  ms, mr = _pmul_tree_ms_mr(na, nb, L_full, mont5, c_ntt); v = (64 * L_full - 1) * mr
  return v if v > ms else ms
@functools.lru_cache(None)
def _ptree_build(d: int, L_full: int, mont5: float, c_ntt: float = 50.625) -> float:
  if d <= 1: return 0.0
  h = d // 2; return _ptree_build(h, L_full, mont5, c_ntt) + _ptree_build(d - h, L_full, mont5, c_ntt) + _pmul_tree_cap(h + 1, d - h + 1, L_full, mont5, c_ntt)
@functools.lru_cache(None)
def _ptree_mid(d: int, L_full: int, mont5: float, c_ntt: float = 50.625) -> float:
  if d <= 1: return 0.0
  h = d // 2; r = d - h
  return _pmul_tree_cap(d, r + 1, L_full, mont5, c_ntt) + _pmul_tree_cap(d, h + 1, L_full, mont5, c_ntt) + _ptree_mid(h, L_full, mont5, c_ntt) + _ptree_mid(r, L_full, mont5, c_ntt)
@functools.lru_cache(None)
def _ntt3_block_terms(d: int, L_full: int, mont5: float, c_ntt: float = 50.625):
  pb = _ptree_build(d, L_full, mont5, c_ntt); return pb, pb + _ptree_mid(d, L_full, mont5, c_ntt) + 4.0 * _pmul_tree_cap(d + 1, d + 1, L_full, mont5, c_ntt)
def _stage2_ntt3_ir(b1: int, b2: int, wheel: int, L_full: int, omega_max: int, l2_max: int, g_max: float, mont5: float, c_ntt: float = 50.625) -> float:
  mul = mont5 * (l2_max / 25.0); J, G = _PHI_HALF[wheel], ceil(b2 / wheel) + 1
  gen_ir = (6.0 * (wheel // 2 + G) + 3.0 * (J + G)) * mul + (2.0 + 2.0 * ceil(log2(max(2, J + G))) * omega_max) * g_max
  d = min(J, G); n_blk = ceil(max(J, G) / float(d)); pb, blk_ir = _ntt3_block_terms(d, L_full, mont5, c_ntt)
  eval_ir = 1.15 * (pb + n_blk * (blk_ir + d * (2.0 * mul + 4.0 * L_full)))
  gcd_ir = (n_blk + 2 * ceil(log2(max(2, d))) * omega_max) * g_max; m_hi = G * wheel + wheel // 2
  s23 = (11.0 * m_hi.bit_length() + 22.0 * b1.bit_length()) * mul + 3.0 * g_max + 20.0 * math.isqrt(m_hi)
  return gen_ir + eval_ir + gcd_ir + 2.0 * J * mul + 2.0 * ceil(log2(max(2, J))) * omega_max * g_max + max(1, omega_max // 2) * s23
@functools.lru_cache(None)
def _pre_rung_26_48(nb: int, mont5: float, success: float = 0.999, c_ntt: float = 50.625) -> float:
  b1, b2, wheel = 8192, 819200, 2310; l2_max, g_max = _tree_branch_caps(nb)
  L_full, omega_max = max(2, ceil(nb / 64.0)), nb // 16; mul = mont5 * (l2_max / 25.0)
  G_est = ceil(b2 / wheel) + 1; m_hi = G_est * wheel + wheel // 2
  p_coinc = min(1.0, max(0, omega_max - 1) * (1.0 / b1 + 4.0 / (2.0 ** 13.0)))
  proj_ok, cfac, lb1, min_p = 1.0 - 1.0 / b1, 2.0 / (sqrt(b1) * log(sqrt(b1))), log2(b1), float("inf")
  for i in range(440):
    a = 26.0 + i * 0.05; b = min(48.0, a + 0.05); b2e = min(b2, int(2.0 ** (a - _LOG2_12)))
    s2 = max(0.0, _semismooth_lo_ecm(b, b1, b2e) - _semismooth_lo_ecm(b, b1, b1)) if b2e > b1 else 0.0
    tilt = _rho_hi(max((a - _LOG2_12) / lb1 - 2.0, 1.0)) / max(_rho_lo((b - _LOG2_12) / lb1), 1e-300)
    min_p = min(min_p, s2 * max(0.0, 1.0 - tilt * cfac) * proj_ok * (1.0 - p_coinc))
  curves = ceil(log1p(-success) / log1p(-min_p)); pi_b1 = 1.26 * b1 / log(b1) + 2.0 * sqrt(b1)
  s1_c = (1.1 * ceil(1.5 * b1) * 11 + 64.0) * mul + (2.0 + pi_b1) * g_max
  s23 = (11.0 * m_hi.bit_length() + 22.0 * b1.bit_length()) * mul + 3.0 * g_max + 20.0 * math.isqrt(m_hi)
  J = _PHI_HALF[wheel]; s2_ops = 1.1 * (ceil(1.5 * b1) * 11 + 6 * (wheel // 2 + G_est) + 3 * J * G_est)
  per_std = (s2_ops + 64.0 + 1.1 * J * G_est) * mul + (2.0 + pi_b1 + G_est + 2 * ceil(log2(max(2, J))) * omega_max) * g_max + max(1, omega_max // 2) * s23
  return curves * min(per_std, s1_c + _stage2_ntt3_ir(b1, b2, wheel, L_full, omega_max, l2_max, g_max, mont5, c_ntt))
@functools.lru_cache(None)
def _ecm_instr_core(fbits_tune: float, nb: int, mont5: float = 262.0, success: float = 0.999, c_ntt: float = 50.625) -> float:
  l2_max, g_max = _tree_branch_caps(nb); L_full, omega_max = max(2, ceil(nb / 64.0)), nb // 16
  mul_nb, mul = mont5 * ((L_full * L_full) / 25.0), mont5 * (l2_max / 25.0)
  pp_budget = 2 * omega_max * (2.0 ** 26) + (2.0 * 110 * (nb + omega_max) + (8.0 / 3.0) * omega_max * nb) * mul_nb
  k_ch = ceil(9.7e7 / max(1, nb))
  pre_ir = (2.0 * k_ch + 46.0 * omega_max) * mul + (ceil(k_ch / 64.0) + 46.0 * omega_max) * g_max
  if fbits_tune <= 26.0: return pre_ir + pp_budget
  if fbits_tune > 48.0: pre_ir += _pre_rung_26_48(nb, mont5, success, c_ntt); r_lo = 48.0
  else: r_lo = 26.0
  n_comp, b2_cap, hasse, l1ms = max(1, omega_max // 2), int(2.0 ** (r_lo - _LOG2_12)), 4.0 / (2.0 ** (0.5 * r_lo)), log1p(-success)
  best_cost, b1_tgt = float("inf"), 2.0 ** (0.155 * fbits_tune + 5.5)
  for b1 in sorted(_B1_FINE, key=lambda b: abs(log2(b / b1_tgt)))[:18]:
    p_coinc = min(1.0, max(0, omega_max - 1) * (1.0 / b1 + hasse))
    if p_coinc >= 1.0: continue
    proj_ok, pi_b1 = 1.0 - 1.0 / b1, (1.26 * b1 / log(b1) if b1 >= 17 else 7.0) + 2.0 * sqrt(b1)
    s1_c = (1.1 * ceil(1.5 * b1) * 11 + 64.0) * mul + (2.0 + pi_b1) * g_max
    if s1_c >= best_cost: continue
    u_b = (fbits_tune - _LOG2_12) / log2(b1)
    tilt = _rho_hi(max(u_b - 2.0, 1.0)) / max(_rho_lo(u_b), 1e-300)
    pc = max(0.0, 1.0 - tilt * 2.0 / (sqrt(b1) * log(sqrt(b1))))
    if pc <= 0.0: continue
    s1_lo, b2_mx = _semismooth_lo_ecm(fbits_tune, b1, b1), min(b1 * 3000, b2_cap)
    if b2_mx <= b1: continue
    p1_hi = max(0.0, _semismooth_lo_ecm(fbits_tune, b1, b2_mx) - s1_lo) * pc * proj_ok * (1.0 - p_coinc)
    if p1_hi <= 1e-12 or ceil(l1ms / log1p(-p1_hi)) * s1_c >= best_cost: continue
    for ratio in _NTT3_RATIOS:
      if ratio <= 1: continue
      b2 = b1 * ratio
      if b2 > b2_cap: continue
      p1 = max(0.0, (_semismooth_lo_ecm(fbits_tune, b1, b2) - s1_lo) * pc) * proj_ok * (1.0 - p_coinc)
      if p1 <= 1e-12: continue
      curves = ceil(l1ms / log1p(-p1))
      if curves * s1_c >= best_cost: continue
      for wheel in reversed(_WHEELS):
        if wheel > b1: continue
        G_est = ceil(b2 / wheel) + 1; m_hi = G_est * wheel + wheel // 2
        if m_hi >= b1 * b1: continue
        J_w = _PHI_HALF[wheel]
        fb_min = n_comp * ((11.0 * m_hi.bit_length() + 22.0 * b1.bit_length()) * mul + 3.0 * g_max + 20.0 * math.isqrt(m_hi))
        if curves * (s1_c + 6.0 * (wheel // 2 + G_est) * mul + fb_min) >= best_cost: continue
        if curves * (s1_c + 1.1 * J_w * G_est * mul + fb_min) < best_cost:
          s2_ops = 1.1 * (ceil(1.5 * b1) * 11 + 6 * (wheel // 2 + G_est) + 3 * J_w * G_est)
          per_std = (s2_ops + 64.0 + 1.1 * J_w * G_est) * mul + (2.0 + pi_b1 + G_est + 2 * ceil(log2(max(2, J_w))) * omega_max) * g_max + fb_min
          if curves * per_std < best_cost: best_cost = curves * per_std
        if G_est >= 4:
          d_w = min(J_w, G_est); nb_w = ceil(max(J_w, G_est) / float(d_w))
          lb_ntt = s1_c + (6.0 * (wheel // 2 + G_est) + 3.0 * (J_w + G_est) + 2.3 * nb_w * d_w) * mul + (nb_w + 2.0) * g_max + fb_min
          if curves * lb_ntt < best_cost:
            s2_ntt = _stage2_ntt3_ir(b1, b2, wheel, L_full, omega_max, l2_max, g_max, mont5, c_ntt)
            if curves * (s1_c + s2_ntt) < best_cost: best_cost = curves * (s1_c + s2_ntt)
  return best_cost + pp_budget + pre_ir
def _ecm_instr(fbits: float, nbits: float, mont5: float = 262.0, c_ntt: float = 50.625) -> float:
  return _ecm_instr_core(round(ceil(fbits / 2.0) * 2.0 + 0.05, 4), ((int(ceil(nbits)) + 63) // 64) * 64, mont5, 0.999, c_ntt)
def _omit_tail_weights(omitted_law: dict, side: str, m_s_hi: int, slack: float):
  """Precompute (xg, v/b0) omitted-tail weights once per (side, m_s_hi)."""
  s = int(floor((slack - 1.0 - m_s_hi / 128.0) * 4)); assert 300 <= s <= 640 and m_s_hi < 2560
  b0, fine, blk, _ = omitted_law[side]; fg: dict[int, float] = {}
  for idx in range(s - 300, len(fine)):
    v = fine[idx]
    if v: xg = 64 * (-(-(301 + idx) // 256)); fg[xg] = fg.get(xg, 0.0) + v
  for b_idx, v in enumerate(blk, 2):
    if v: xg = 64 * b_idx; fg[xg] = fg.get(xg, 0.0) + v
  inv_b0 = 1.0 / b0
  return tuple((xg, v * inv_b0) for xg, v in fg.items())
def _omit_ub_from_wts(wts, m_prob_lo: int, n: float, iA: int, kA: int, kB: int, alpha: float, lx: float) -> float:
  iA24 = min(24, int(ceil(iA * 24.0 / MESH_N))) if iA > 0 else 0
  return sum(w * (_ss_upper2_ord(((m_prob_lo - xg) // 8) * 8, lx, n, iA24, kA, kB, 24, alpha) if m_prob_lo - xg >= 8 else 1.0) for xg, w in wts)
@functools.lru_cache(None)
def _get_tier_polys(base: float, nv: float, iA: int, kA: int, kB: int, mesh: int, n_sub: int = 4):
  h = (nv - base) / float(mesh); M_lo = [math.nextafter(log1p(h / (base + i * h)), 0.0) for i in range(mesh)]
  cuts = [int(round(iA * t / n_sub)) for t in range(n_sub + 1)] if kA > 0 else [0]
  tiers = [(cuts[t], cuts[t + 1], base + cuts[t + 1] * h) for t in range(len(cuts) - 1) if cuts[t] < cuts[t + 1]]
  has_B = (kB > 0 and iA < mesh)
  if has_B: tiers.append((iA, mesh, nv))
  nt = len(tiers); n_A = nt - (1 if has_B else 0); polys = {(): [1.0]}
  for t_idx, (lo_i, hi_i, _) in enumerate(tiers):
    w_t = [M_lo[i] if lo_i <= i < hi_i else 0.0 for i in range(mesh)]
    max_c = kB if (has_B and t_idx == nt - 1) else kA; nxt = {}
    for tup, poly in polys.items():
      used_A = sum(tup) if t_idx < n_A else 0
      lim_c = min(max_c, (kA - used_A) if t_idx < n_A else kB)
      cur = poly; nxt[tup + (0,)] = cur
      for c in range(1, lim_c + 1):
        cur = [x / float(c) for x in _conv(cur, w_t)]
        if not cur: break
        nxt[tup + (c,)] = cur
    polys = nxt
  by_j: dict[int, list[tuple[tuple[int, ...], int, list[float]]]] = {}
  for tup, poly in polys.items():
    i0 = next((i for i, x in enumerate(poly) if x), len(poly))
    if i0 < len(poly): by_j.setdefault(sum(tup), []).append((tup, i0, poly[i0:]))
  return by_j, tuple((base + lo * h, hi_v) for lo, _, hi_v in tiers), h
def _side_tier_probs(m_list: list[int], base: float, nv: float, iA: int, kA: int, kB: int, mesh: int, alpha: float, r_lo: tuple[float, ...], dm: float, n_sub: int = 4):
  inv_dm, ntab, sp, cl, fl = 1.0 / dm, len(r_lo), _SUMPROD, ceil, floor
  if nv <= base or (kA + kB == 0):
    return [{(0,): r_lo[0] if (m + alpha) <= 0.0 else (r_lo[cl((m + alpha) * inv_dm)] if cl((m + alpha) * inv_dm) < ntab else 0.0)} for m in m_list], ((base, base),)
  by_j, tiers, h = _get_tier_polys(base, nv, iA, kA, kB, mesh, n_sub); h_dm = h * inv_dm
  uniq_m = sorted(set(m_list)); m0 = uniq_m[0]; inv_i = int(round(inv_dm)); assert abs(inv_i * dm - 1.0) < 1e-12
  cm: dict[int, dict[tuple[int, ...], float]] = {m: {} for m in uniq_m}
  rlo_get, rep, add_op = r_lo.__getitem__, itertools.repeat, _OP.add
  for j, items in by_j.items():
    min_i0 = min(i0 for _, i0, _ in items)
    max_lp = max(i0 + len(ps) for _, i0, ps in items)
    ifl_top = min(max_lp - 1, int(fl((uniq_m[-1] - j * h - j * base) / h))) if h > 0 else max_lp - 1
    if ifl_top < min_i0: continue
    r0_0 = (m0 - j * base + alpha) * inv_dm
    b_idx = [cl(r0_0 - idx * h_dm) for idx in range(min_i0, ifl_top + 1)]
    for m_i in uniq_m:
      ifl_max = min(max_lp - 1, int(fl((m_i - j * h - j * base) / h))) if h > 0 else max_lp - 1
      if ifl_max < min_i0: continue
      sh = (m_i - m0) * inv_i
      if b_idx[ifl_max - min_i0] + sh >= ntab: continue
      ln = ifl_max - min_i0 + 1
      if b_idx[ln - 1] + sh > 0 and b_idx[0] + sh < ntab:
        al = list(map(rlo_get, map(add_op, b_idx[:ln], rep(sh))))
      else:
        al = [r_lo[0] if (kk := bi_v + sh) <= 0 else (r_lo[kk] if kk < ntab else 0.0) for bi_v in b_idx[:ln]]
      dst = cm[m_i]
      for tup, i0, ps in items:
        if i0 > ifl_max: continue
        L = min(len(ps), ifl_max - i0 + 1)
        val = sp(ps[:L], al[i0 - min_i0 : i0 - min_i0 + L])
        if val > 0.0: dst[tup] = val
  return [cm[m] for m in m_list], tiers
def _mesh_outward_ws(LX: float, n1: float, mb: int, bins: list[tuple[float, float]], wn: list[float], sn: list[float]):
  h = (n1 - LX) / float(mb); w_out, s_out = [], []
  for i in range(mb):
    lo, hi = LX + i * h, LX + (i + 1) * h
    ov = [j for j, (b0, b1) in enumerate(bins) if b1 > lo + 1e-9 and b0 < hi - 1e-9]
    if not ov: ov = [len(bins) - 1]
    w_out.append(max(wn[j] for j in ov)); s_out.append(max(sn[j] for j in ov))
  return w_out, s_out
def _boot_semiring_leibniz_dual(base: float, nB: float, iA: int, kA: int, mesh: int, gates_idx_tau: list[tuple[int, float]], w_bin_arr: list[float], s_bin_arr: list[float], r_pairs: list[tuple[tuple[float, ...], tuple[float, ...]]], dm: float, alpha: float, m0_cov: float | list, step_cov: float, n_cov: int | float, extra_n_cov: int | None = None):
  """Exact pure-Python outward forward Kronecker Expectation-Semiring + 2D continuous cover over [m0_cov, m0_cov + n_cov*step_cov] x [one_minus_h, 1.0]."""
  is_15 = isinstance(m0_cov, list) or (extra_n_cov is not None)
  if is_15:
    m0_cov_f, step_cov_f, n_cov_i = float(step_cov), float(n_cov), int(extra_n_cov)
  else:
    m0_cov_f, step_cov_f, n_cov_i = float(m0_cov), float(step_cov), int(n_cov)
  na, sp = math.nextafter, _SUMPROD
  base_fr, nB_fr = Fr(str(base)), Fr(str(nB)); h_fr = (nB_fr - base_fr) / Fr(mesh); h = float(h_fr)
  M_lo = [na(log1p(h / (base + i * h)), 0.0) for i in range(mesh)]
  M_hi = [na(log1p(h / (base + i * h)), math.inf) for i in range(mesh)]
  gs = sorted(gates_idx_tau, key=lambda t: t[0]); G = len(gs)
  ks = [g[0] for g in gs] + [iA]; taus_fr = [Fr(str(g[1])) for g in gs]; assert ks[0] == 0
  _lim_lo = lambda tfr, c: max(0, floor((tfr - c * base_fr) / h_fr - c) + 1)
  _lim_hi = lambda tfr, c: max(0, floor((tfr - c * base_fr) / h_fr) + 1)
  _pk, _pmul = _pk_k, _pm_k
  def _add_p(d, k, vec):
    if not vec: return
    cur = d.get(k)
    if cur is None: d[k] = list(vec)
    else:
      lv = len(vec)
      if len(cur) < lv: cur.extend([0.0] * (lv - len(cur)))
      cur[:lv] = map(_OP.add, cur[:lv], vec)
  def _add_s(d, k, tup):
    p, w, s = tup
    if not p: return
    cur = d.get(k)
    if cur is None: d[k] = [list(p), list(w), list(s)]
    else:
      for j, arr in enumerate((p, w, s)):
        la = len(arr)
        if la:
          ca = cur[j]
          if len(ca) < la: ca.extend([0.0] * (la - len(ca)))
          ca[:la] = map(_OP.add, ca[:la], arr)
  def _pows_pk(seg, max_d: int, up: bool, lim_max: int):
    pseg = _pk(seg, up); pw = [None, seg]
    for d in range(2, max_d + 1):
      nxt_p = _pmul(_pk(pw[-1], up), pseg, 0, lim_max, False, up)
      if not nxt_p: break
      pw.append(list(map(_OP.mul, nxt_p, itertools.repeat(1.0 / float(d)))))
    return [None] + [_pk(pw[d], up) if d < len(pw) and pw[d] else None for d in range(1, max_d + 1)]
  lim_Bl = _lim_lo(taus_fr[-1], 1); st_lo = {(0, 0): [1.0]}
  wBl = [M_lo[i] if i >= iA else 0.0 for i in range(min(mesh, lim_Bl))]
  if any(wBl): st_lo[(1, 1)] = wBl
  for g in range(G, 1, -1):
    lo_i, hi_i, tfr = ks[g - 1], ks[g], taus_fr[g - 1]
    lim_g = _lim_lo(tfr, 1); ppk = _pows_pk(M_lo[lo_i:hi_i], kA, False, max(1, lim_g)); nxt = {}
    for (c_hi, jB), poly_hi in st_lo.items():
      lim0 = _lim_lo(tfr, c_hi)
      if lim0 > 0 and any(poly_hi[:lim0]): _add_p(nxt, (c_hi, jB), poly_hi[:lim0])
      lim1 = _lim_lo(tfr, c_hi + 1)
      if lim1 <= lo_i: continue
      pp0 = _pk(poly_hi[: lim1 - lo_i], False)
      if pp0 is None: continue
      i0_p = pp0[3]
      for c_add in range(1, kA + jB - c_hi + 1):
        lim = _lim_lo(tfr, c_hi + c_add); off = c_add * lo_i
        if i0_p + off >= lim or c_add >= len(ppk) or ppk[c_add] is None: break
        cur = _pmul(pp0, ppk[c_add], off, lim, False, False)
        if cur: _add_p(nxt, (c_hi + c_add, jB), cur)
    st_lo = nxt
  lo_all, lo_j1 = {}, {}
  for (c, jB), vec in st_lo.items():
    if c <= kA: _add_p(lo_all, c, vec)
    if jB == 1: _add_p(lo_j1, c, vec)
  assert all(c <= kA for c in lo_all)
  lo_i, hi_i, tfr1 = ks[0], ks[1], taus_fr[0]
  lim_g1 = _lim_lo(tfr1, 1); ppk_l = _pows_pk(M_lo[lo_i:hi_i], kA, False, max(1, lim_g1)); fin_lo = {}
  for c_hi, poly_hi in lo_all.items():
    lim0 = _lim_lo(tfr1, c_hi)
    if lim0 > 0 and any(poly_hi[:lim0]): _add_p(fin_lo, c_hi, poly_hi[:lim0])
    lim1 = _lim_lo(tfr1, c_hi + 1)
    if lim1 <= 0: continue
    pp0 = _pk(poly_hi[:lim1], False)
    if pp0 is None: continue
    i0_p = pp0[3]
    for c_add in range(1, kA - c_hi + 1):
      lim = _lim_lo(tfr1, c_hi + c_add)
      if i0_p >= lim or c_add >= len(ppk_l) or ppk_l[c_add] is None: break
      cur = _pmul(pp0, ppk_l[c_add], 0, lim, False, False)
      if cur: _add_p(fin_lo, c_hi + c_add, cur)
  lim_tl = _lim_lo(tfr1, kA + 1)
  if lim_tl > 0:
    for c_hi, poly_hi in lo_j1.items():
      nd = kA + 1 - c_hi
      if nd == 0: _add_p(fin_lo, kA + 1, poly_hi[:lim_tl])
      elif nd > 0 and nd < len(ppk_l) and ppk_l[nd] is not None: _add_p(fin_lo, kA + 1, _pmul(_pk(poly_hi[:lim_tl], False), ppk_l[nd], 0, lim_tl, False, False))
  lim_Bh = _lim_hi(taus_fr[-1], 1); st_hi = {(0, 0): [[1.0], [0.0], [0.0]]}; b_end = min(mesh, lim_Bh)
  if b_end > iA:
    pBh = [M_hi[i] if i >= iA else 0.0 for i in range(b_end)]
    if any(pBh): st_hi[(1, 1)] = [pBh, [pBh[i] * w_bin_arr[i] for i in range(b_end)], [pBh[i] * s_bin_arr[i] for i in range(b_end)]]
  for g in range(G, 1, -1):
    lo_i, hi_i, tfr = ks[g - 1], ks[g], taus_fr[g - 1]
    bp = M_hi[lo_i:hi_i]; lim_g = _lim_hi(tfr, 1); ppk = _pows_pk(bp, kA, True, max(1, lim_g))
    pbw, pbs = _pk([bp[k] * w_bin_arr[lo_i + k] for k in range(len(bp))], True), _pk([bp[k] * s_bin_arr[lo_i + k] for k in range(len(bp))], True); nxt = {}
    for (c_hi, jB), (p0, w0, s0) in st_hi.items():
      lim0 = _lim_hi(tfr, c_hi)
      if lim0 > 0 and any(p0[:lim0]): _add_s(nxt, (c_hi, jB), (p0[:lim0], w0[:lim0], s0[:lim0]))
      lim1 = _lim_hi(tfr, c_hi + 1)
      if lim1 <= lo_i: continue
      sl1 = lim1 - lo_i; pp0 = _pk(p0[:sl1], True)
      if pp0 is None: continue
      pw0, ps0, i0_p = _pk(w0[:sl1], True), _pk(s0[:sl1], True), pp0[3]
      for c_add in range(1, kA + jB - c_hi + 1):
        lim = _lim_hi(tfr, c_hi + c_add); off = c_add * lo_i
        if i0_p + off >= lim or c_add >= len(ppk) or ppk[c_add] is None: break
        pkd = ppk[c_add]; cp = _pmul(pp0, pkd, off, lim, False, True)
        if not cp: break
        cw = _pmul(pw0, pkd, off, lim, False, True) if pw0 is not None else []
        cs = _pmul(ps0, pkd, off, lim, False, True) if ps0 is not None else []
        _add_s(nxt, (c_hi + c_add, jB), (cp, cw, cs))
    for (c_out, jB), cur_t in list(nxt.items()):
      prev_t = nxt.get((c_out - 1, jB))
      if prev_t is not None:
        lim_c = _lim_hi(tfr, c_out)
        if lim_c <= lo_i: continue
        pp = _pk(prev_t[0][: lim_c - lo_i], True)
        dw, ds = _pmul(pp, pbw, lo_i, lim_c, False, True), _pmul(pp, pbs, lo_i, lim_c, False, True)
        if dw:
          ld = len(dw)
          if len(cur_t[1]) < ld: cur_t[1].extend([0.0] * (ld - len(cur_t[1])))
          cur_t[1][:ld] = map(_OP.add, cur_t[1][:ld], dw)
        if ds:
          ld = len(ds)
          if len(cur_t[2]) < ld: cur_t[2].extend([0.0] * (ld - len(cur_t[2])))
          cur_t[2][:ld] = map(_OP.add, cur_t[2][:ld], ds)
    st_hi = nxt
  hi_all, hi_j1 = {}, {}
  for (c, jB), tup in st_hi.items():
    if c <= kA: _add_s(hi_all, c, tup)
    if jB == 1: _add_s(hi_j1, c, tup)
  assert all(c <= kA for c in hi_all)
  lo_i, hi_i = ks[0], ks[1]
  bp = M_hi[lo_i:hi_i]; lim_g1 = _lim_hi(tfr1, 1); ppk_h = _pows_pk(bp, kA, True, max(1, lim_g1))
  pbw, pbs = _pk([bp[k] * w_bin_arr[lo_i + k] for k in range(len(bp))], True), _pk([bp[k] * s_bin_arr[lo_i + k] for k in range(len(bp))], True); fin_hi = {}
  for c_hi, (p0, w0, s0) in hi_all.items():
    lim0 = _lim_hi(tfr1, c_hi)
    if lim0 > 0 and any(p0[:lim0]): _add_s(fin_hi, c_hi, (p0[:lim0], w0[:lim0], s0[:lim0]))
    lim1 = _lim_hi(tfr1, c_hi + 1)
    if lim1 <= 0: continue
    pp0 = _pk(p0[:lim1], True)
    if pp0 is None: continue
    pw0, ps0, i0_p = _pk(w0[:lim1], True), _pk(s0[:lim1], True), pp0[3]
    for c_add in range(1, kA - c_hi + 1):
      lim = _lim_hi(tfr1, c_hi + c_add)
      if i0_p >= lim or c_add >= len(ppk_h) or ppk_h[c_add] is None: break
      pkd = ppk_h[c_add]; cp = _pmul(pp0, pkd, 0, lim, False, True)
      if not cp: break
      cw = _pmul(pw0, pkd, 0, lim, False, True) if pw0 is not None else []
      cs = _pmul(ps0, pkd, 0, lim, False, True) if ps0 is not None else []
      _add_s(fin_hi, c_hi + c_add, (cp, cw, cs))
  for c_out in range(1, kA + 1):
    cur_t, prev_t = fin_hi.get(c_out), fin_hi.get(c_out - 1)
    if cur_t is not None and prev_t is not None:
      lim_c = _lim_hi(tfr1, c_out)
      if lim_c <= lo_i: continue
      pp = _pk(prev_t[0][: lim_c - lo_i], True)
      dw, ds = _pmul(pp, pbw, lo_i, lim_c, False, True), _pmul(pp, pbs, lo_i, lim_c, False, True)
      if dw:
        ld = len(dw)
        if len(cur_t[1]) < ld: cur_t[1].extend([0.0] * (ld - len(cur_t[1])))
        cur_t[1][:ld] = map(_OP.add, cur_t[1][:ld], dw)
      if ds:
        ld = len(ds)
        if len(cur_t[2]) < ld: cur_t[2].extend([0.0] * (ld - len(cur_t[2])))
        cur_t[2][:ld] = map(_OP.add, cur_t[2][:ld], ds)
  lim_th = _lim_hi(tfr1, kA + 1)
  if lim_th > 0:
    j1_kA_p = [0.0] * lim_th
    for c_hi, (p0, w0, s0) in hi_j1.items():
      nd = kA + 1 - c_hi
      if nd == 0: _add_s(fin_hi, kA + 1, (p0[:lim_th], w0[:lim_th], s0[:lim_th]))
      elif nd > 0 and nd < len(ppk_h) and ppk_h[nd] is not None:
        pkn = ppk_h[nd]
        cp = _pmul(_pk(p0[:lim_th], True), pkn, 0, lim_th, False, True)
        cw = _pmul(_pk(w0[:lim_th], True), pkn, 0, lim_th, False, True) if any(w0) else []
        cs = _pmul(_pk(s0[:lim_th], True), pkn, 0, lim_th, False, True) if any(s0) else []
        _add_s(fin_hi, kA + 1, (cp, cw, cs))
      ndp = kA - c_hi
      if ndp == 0:
        for i, x in enumerate(p0[:lim_th]): j1_kA_p[i] += x
      elif ndp > 0 and ndp < len(ppk_h) and ppk_h[ndp] is not None:
        for i, x in enumerate(_pmul(_pk(p0[:lim_th], True), ppk_h[ndp], 0, lim_th, False, True)): j1_kA_p[i] += x
    if (kA + 1) in fin_hi and any(j1_kA_p):
      cur_t = fin_hi[kA + 1]; pp = _pk(j1_kA_p, True)
      dw, ds = _pmul(pp, pbw, lo_i, lim_th, False, True), _pmul(pp, pbs, lo_i, lim_th, False, True)
      if dw:
        ld = len(dw)
        if len(cur_t[1]) < ld: cur_t[1].extend([0.0] * (ld - len(cur_t[1])))
        cur_t[1][:ld] = map(_OP.add, cur_t[1][:ld], dw)
      if ds:
        ld = len(ds)
        if len(cur_t[2]) < ld: cur_t[2].extend([0.0] * (ld - len(cur_t[2])))
        cur_t[2][:ld] = map(_OP.add, cur_t[2][:ld], ds)
  ntab, inv_dm = len(r_pairs[0][0]), 1.0 / dm; h_dm = h * inv_dm
  d_idx = int(round(step_cov_f * inv_dm)); assert abs(d_idx * dm - step_cov_f) < 1e-12
  ms = [m0_cov_f + k * step_cov_f for k in range(n_cov_i + 1)]
  assert int(ceil((ms[-1] + max(0.0, alpha)) * inv_dm)) + 4 < ntab, "Upper Volterra table too short for cover"
  lo_acc: dict[int, float] = {}
  for j, vec in fin_lo.items():
    i0 = next((i for i, x in enumerate(vec) if x), len(vec))
    ifb_max = min(len(vec) - 1, int(floor((ms[-1] - j * (base + h)) / h)))
    while ifb_max >= i0 and not vec[ifb_max]: ifb_max -= 1
    if i0 > ifb_max: continue
    assert int(floor((m0_cov_f - j * (base + h)) / h)) >= ifb_max, "Cover m0_cov below gate1 support"
    r0_b = (m0_cov_f - j * base + alpha) * inv_dm
    for i in range(i0, ifb_max + 1):
      if (v := vec[i]): q = ceil(r0_b - i * h_dm); lo_acc[q] = lo_acc.get(q, 0.0) + v
  q_lo_min, q_lo_max = min(lo_acc), max(lo_acc)
  assert q_lo_min >= 1 and q_lo_max + n_cov_i * d_idx < ntab
  Alo = [0.0] * (q_lo_max - q_lo_min + 1)
  for q, v in lo_acc.items(): Alo[q - q_lo_min] = v
  hp_acc: dict[int, float] = {}; hw_acc: dict[int, float] = {}; hs_acc: dict[int, float] = {}
  for j, (vp, vw, vs) in fin_hi.items():
    i0 = next((i for i, x in enumerate(vp) if x), len(vp))
    ifb_max = min(len(vp) - 1, int(floor((ms[-1] - j * base) / h)))
    while ifb_max >= i0 and not vp[ifb_max]: ifb_max -= 1
    if i0 > ifb_max: continue
    assert int(floor((m0_cov_f - j * base) / h)) >= ifb_max, "Cover m0_cov below gate1 hi support"
    r0_b = (m0_cov_f - j * (base + h) + alpha) * inv_dm
    lw, ls = len(vw), len(vs)
    for i in range(i0, ifb_max + 1):
      if (pv := vp[i]):
        q = floor(r0_b - i * h_dm); hp_acc[q] = hp_acc.get(q, 0.0) + pv
        if i < lw and vw[i]: hw_acc[q] = hw_acc.get(q, 0.0) + vw[i]
        if i < ls and vs[i]: hs_acc[q] = hs_acc.get(q, 0.0) + vs[i]
  q_hi_min, q_hi_max = min(hp_acc), max(hp_acc)
  assert q_hi_min >= 1 and q_hi_max + n_cov_i * d_idx < ntab
  ln_h = q_hi_max - q_hi_min + 1
  Ap, Aw, As = [0.0] * ln_h, [0.0] * ln_h, [0.0] * ln_h
  for q, v in hp_acc.items(): Ap[q - q_hi_min] = v
  for q, v in hw_acc.items(): Aw[q - q_hi_min] = v
  for q, v in hs_acc.items(): As[q - q_hi_min] = v
  best_pr = best_ew = best_es = -1.0
  cov_out: dict[str, float | int] = {"n_omh_intervals": len(r_pairs), "n_m_intervals": n_cov_i}
  p_lo_min_all, p_hi_max_all = float("inf"), 0.0
  # Seed tight lower bounds at k = n_cov - 1 -> n_cov across all retention intervals so branch-and-bound prunes >90% of cells immediately (bit-exact supremum).
  ev_all: list[dict[int, tuple[float, float, float, float]]] = [{} for _ in range(len(r_pairs))]
  def _ev_rk(r_idx: int, k: int) -> tuple[float, float, float, float]:
    ev_c = ev_all[r_idx]; v = ev_c.get(k)
    if v is None:
      r_lo, r_hi = r_pairs[r_idx]
      pl = sp(Alo, r_lo[q_lo_min + k * d_idx : q_lo_max + 1 + k * d_idx]) * (1.0 - 1e-11)
      sl = r_hi[q_hi_min + k * d_idx : q_hi_max + 1 + k * d_idx]
      ph, wh, sh = sp(Ap, sl) * (1.0 + 1e-11), sp(Aw, sl) * (1.0 + 1e-11), sp(As, sl) * (1.0 + 1e-11)
      assert 0.0 < pl <= ph
      v = (pl, ph, wh, sh); ev_c[k] = v
    return v
  if n_cov_i == 0:
    for r_idx, (r_lo, r_hi) in enumerate(r_pairs):
      assert len(r_lo) == ntab and len(r_hi) == ntab
      pl, ph, wh, sh = _ev_rk(r_idx, 0)
      if pl < p_lo_min_all: p_lo_min_all = pl
      if ph > p_hi_max_all: p_hi_max_all = ph
      if ph / pl > best_pr: best_pr = ph / pl; cov_out.update({"r_pr": r_idx, "k_pr": 0, "p_hi_pr": ph, "p_lo_pr": pl})
      if wh / pl > best_ew: best_ew = wh / pl; cov_out.update({"r_ew": r_idx, "k_ew": 0, "w_hi_ew": wh, "p_lo_ew": pl})
      if sh / pl > best_es: best_es = sh / pl; cov_out.update({"r_es": r_idx, "k_es": 0, "s_hi_es": sh, "p_lo_es": pl})
  else:
    for r_idx, (r_lo, r_hi) in enumerate(r_pairs):
      assert len(r_lo) == ntab and len(r_hi) == ntab
      pl_end = _ev_rk(r_idx, n_cov_i)[0]; ph_beg = _ev_rk(r_idx, 0)[1]
      if pl_end < p_lo_min_all: p_lo_min_all = pl_end
      if ph_beg > p_hi_max_all: p_hi_max_all = ph_beg
      _, pha, wha, sha = _ev_rk(r_idx, n_cov_i - 1)
      if pha / pl_end > best_pr: best_pr = pha / pl_end; cov_out.update({"r_pr": r_idx, "k_pr": n_cov_i - 1, "p_hi_pr": pha, "p_lo_pr": pl_end})
      if wha / pl_end > best_ew: best_ew = wha / pl_end; cov_out.update({"r_ew": r_idx, "k_ew": n_cov_i - 1, "w_hi_ew": wha, "p_lo_ew": pl_end})
      if sha / pl_end > best_es: best_es = sha / pl_end; cov_out.update({"r_es": r_idx, "k_es": n_cov_i - 1, "s_hi_es": sha, "p_lo_es": pl_end})
    for r_idx in range(len(r_pairs)):
      # Exact monotonic branch-and-bound over all n_cov intervals: r_lo,r_hi non-increasing => on [ka,kb], ratio <= hi(ka)/lo(kb).
      stk = [(0, n_cov_i)]
      while stk:
        ka, kb = stk.pop()
        _, pha, wha, sha = _ev_rk(r_idx, ka); plb = _ev_rk(r_idx, kb)[0]
        upr, uew, ues = pha / plb, wha / plb, sha / plb
        if upr <= best_pr and uew <= best_ew and ues <= best_es: continue
        if kb - ka == 1:
          if upr > best_pr: best_pr = upr; cov_out.update({"r_pr": r_idx, "k_pr": ka, "p_hi_pr": pha, "p_lo_pr": plb})
          if uew > best_ew: best_ew = uew; cov_out.update({"r_ew": r_idx, "k_ew": ka, "w_hi_ew": wha, "p_lo_ew": plb})
          if ues > best_es: best_es = ues; cov_out.update({"r_es": r_idx, "k_es": ka, "s_hi_es": sha, "p_lo_es": plb})
        else:
          km = (ka + kb) >> 1; plm, phm, whm, shm = _ev_rk(r_idx, km)
          if max(phm / plb, whm / plb, shm / plb) > max(pha / plm, wha / plm, sha / plm):
            stk.append((ka, km)); stk.append((km, kb))
          else:
            stk.append((km, kb)); stk.append((ka, km))
  cov_out["p_lo_max"] = p_lo_min_all; cov_out["p_hi_0"] = p_hi_max_all
  return (None, cov_out) if is_15 else cov_out
def _audit_prod_semiring_disjoint() -> dict:
  """Direct R80 regression audit invoking _boot_semiring_leibniz_dual on a reachable (c_hi=kA+1, jB=1) instance vs exact multiset sum."""
  base, nB, mesh, iA, kA = 2.0, 6.0, 4, 3, 2; h = 1.0
  W, S = [3.0, 5.0, 7.0, 11.0], [1.0, 2.0, 4.0, 8.0]
  M = [log1p(h / (base + i * h)) for i in range(mesh)]
  r_one = tuple([1.0] * 1200)
  cov = _boot_semiring_leibniz_dual(base, nB, iA, kA, mesh, [(0, 48.0), (2, 48.0)], W, S, [(r_one, r_one)], 0.125, 0.0, 60.0, 0.5, 2)
  pe = we = se = bnd_pe = 0.0
  for c0 in range(kA + 1):
    for c1 in range(kA + 1 - c0):
      for c2 in range(kA + 1 - c0 - c1):
        for c3 in (0, 1):
          t = (M[0] ** c0) * (M[1] ** c1) * (M[2] ** c2) * (M[3] ** c3) / float(math.factorial(c0) * math.factorial(c1) * math.factorial(c2))
          pe += t; we += t * (c0 * W[0] + c1 * W[1] + c2 * W[2] + c3 * W[3]); se += t * (c0 * S[0] + c1 * S[1] + c2 * S[2] + c3 * S[3])
          if c3 == 1 and (c0 + c1 + c2 + c3) == kA + 1: bnd_pe += t
  bnd_sh = bnd_pe / pe
  assert bnd_sh > 0.01 and cov["p_lo_pr"] <= pe <= cov["p_hi_pr"] and we <= cov["w_hi_ew"] and se <= cov["s_hi_es"]
  assert abs(cov["p_hi_pr"] - pe) / pe < 1e-6 and abs(cov["p_lo_pr"] - pe) / pe < 1e-6
  assert abs(cov["w_hi_ew"] - we) / we < 1e-6 and abs(cov["s_hi_es"] - se) / se < 1e-6
  return {"ok": True, "prod_3gate_disjoint_audit_ok": True, "r80_c_hi_eq_kA_plus_1_no_double_count": True, "boundary_c_kA1_jB1_mass_share": round(bnd_sh, 6), "rel_err_p": round(abs(cov["p_hi_pr"] - pe) / pe, 10)}
def evaluate_stage4_point_live(sc: dict, st: dict, vals_2048: list[int], lll_ir: int, p_node_fail: float = 0.0020, ba_val: float = 1.0, boot_alpha_ovr: float | None = None) -> dict:
  """Live 144-node Unaborted Det-4Tier K_surv=2.0 Interior + Zero-BKZ 48D L_24 VL-022 S=32 CP95 Range-Gated 2D (m, 1-h) Cover f-side 5-gate root."""
  LX, Bf, Bg = float(sc["LX"]), float(sc["Bf"]), float(sc["Bg"])
  Nf_eff, Ng_eff = float(sc["Nf_eff"]), float(sc["Ng_eff"])
  one_minus_h, l2_rels = float(sc["one_minus_h"]), float(sc["l2_rels"])
  leaf_ir, swar_ir, MONT5 = float(sc.get("leaf_ir", 6.35)), float(sc.get("swar_ir", 0.18164)), float(sc.get("mont5", 262.0))
  C_NTT = float(sc.get("c_ntt", 42.75))
  sched, bspec = sc["sched"], sc["boot_spec"]
  cells = {int(k): int(v) for k, v in st["cells_16d"].items()}
  tw = st["tower"]; LOG2U8, AF, AG = float(tw["log2_U8"]), float(tw["alpha_f"]), float(tw["alpha_g"])
  QBINS = [tuple(x) for x in st["ball_norm_pool"]["QBINS"]]
  QBINS_LO = [tuple(x) for x in st["ball_norm_pool"]["QBINS_LO"]]
  QBINS_SUB = [tuple(x) for x in st["ball_norm_pool"]["QBINS_SUB"]]
  omitted_law = st["omitted_law"]; CF = float(omitted_law["counted_fraction"])
  UDUP_NODE = float(st["unit_orbit_udup"]["udup_node_charged"])
  E_LO, E_HI = float(st["unit_orbit_udup"]["e16_count_lo"]), float(st["unit_orbit_udup"]["e16_count_hi"])
  cfmax, cgmax = max(b[1] for b in QBINS), max(b[2] for b in QBINS)
  cflo, cglo = min(x[0] for x in QBINS_LO), min(x[1] for x in QBINS_LO)
  PAIR_SETUP, LLL_NODE = _bareiss_node_costs_live()
  SLACK = 96.0
  NORMS, TDIV, PRIME, IDEAL = float(1 << 20), float(1 << 20), float(1 << 23), float(1 << 27)
  # 2D (m, 1-h) cover over [one_minus_h, 1.0] (13 contiguous intervals up to 100% retention, ZERO upper-bound premise on 1-h; R79b)!
  omh_grid = tuple(float(x) for x in bspec["omh_grid"])
  assert omh_grid[0] == one_minus_h and omh_grid[-1] == 1.0 and all(omh_grid[i] < omh_grid[i + 1] for i in range(len(omh_grid) - 1))
  omh_tabs = [_build_and_certify_rho_th_pair(Bf, LX, Nf_eff / Bf, l2_rels, om, dm=0.125, max_m=2480.0, need_hi=(i > 0), one_minus_h_hi=om, need_lo=(i + 1 < len(omh_grid))) for i, om in enumerate(omh_grid)]
  dm, th_f_lx = 0.125, omh_tabs[0][3]
  r_pairs_2d = [(omh_tabs[i][0], omh_tabs[i + 1][1]) for i in range(len(omh_grid) - 1)]
  rth_f_lo = omh_tabs[0][0]
  rth_g_lo, _, dm_g, th_g_lx, _ = _build_and_certify_rho_th_pair(Bg, LX, Ng_eff / Bg, l2_rels, one_minus_h, dm=0.125, max_m=1500.0, need_hi=False, one_minus_h_hi=1.0)
  bins, x = [], LX
  while x < 245.0 - 1e-9: nxt = min(245.0, round(x + 2.5, 4)); bins.append((x, nxt)); x = nxt
  assert len(sched) == 2 * len(bins) == 144
  wn_f, sn_f, wn_g, sn_g = [], [], [], []
  pairs_m = 2.0 * (2.0 ** _log2li_upper(LX))
  min_mu, max_R, max_ram, idx = float("inf"), 0, 0.0, 0
  n_sub_q = float(len(QBINS_SUB))
  for bi, b in enumerate(bins):
    b0, b1 = b
    for si, side in enumerate(("f", "g")):
      row_s = sched[idx]; idx += 1
      nv, iA, kA, kB, R = float(row_s[0]), int(row_s[1]), int(row_s[2]), int(row_s[3]), int(row_s[4])
      cap_w, cap_s = float(row_s[5]), float(row_s[6])
      nA = LX + iA * (nv - LX) / MESH_N if nv > LX else LX
      if kA > 0: assert nA < b0 - 1e-4
      if kB > 0: assert nv < b0 - 1e-4
      T0 = kA * nA + kB * nv; T, C_R = T0 + SLACK, cells[R]; S = log2(C_R)
      c_hi, c_lo = (b1 + S) / 16.0, (b0 + S) / 16.0
      sf_h, sg_h = (b0 if side == "f" else 0.0), (b0 if side == "g" else 0.0)
      sf_l, sg_l = (b1 if side == "f" else 0.0), (b1 if side == "g" else 0.0)
      nf_mx, ng_mx = 72.0 * c_hi + cfmax - sf_h, 24.0 * c_hi + LOG2U8 + cgmax - sg_h
      det = 1.0 - 0.001 * ((nf_mx + ng_mx) / 16.0 + 2.0 * (kA + kB))
      m_f_6 = [ceil(72.0 * c_hi + cf - sf_h) for _, cf, _ in QBINS]
      m_g_6 = [ceil(24.0 * c_hi + LOG2U8 + cg - sg_h) for _, _, cg in QBINS]
      m_f_s = [ceil(72.0 * c_hi + cf - sf_h) for cf, _ in QBINS_SUB]
      m_g_s = [ceil(24.0 * c_hi + LOG2U8 + cg - sg_h) for _, cg in QBINS_SUB]
      pf_all, tiers = _side_tier_probs(m_f_6 + m_f_s, LX, nv, iA, kA, kB, MESH_N, AF, rth_f_lo, dm, 4)
      pg_all, _ = _side_tier_probs(m_g_6 + m_g_s, LX, nv, iA, kA, kB, MESH_N, AG, rth_g_lo, dm_g, 4)
      pf_6, pf_s = pf_all[: len(QBINS)], pf_all[len(QBINS) :]
      pg_6, pg_s = pg_all[: len(QBINS)], pg_all[len(QBINS) :]
      if (kA + kB) > 0:
        w_tf, s_tf, w_tg, s_tg = [], [], [], []
        for lo_v, hi_v in tiers:
          ov = [j for j in range(bi) if bins[j][1] > lo_v + 1e-9 and bins[j][0] < hi_v - 1e-9] or [max(0, bi - 1)]
          w_tf.append(max(wn_f[j] for j in ov)); s_tf.append(max(sn_f[j] for j in ov))
          w_tg.append(max(wn_g[j] for j in ov)); s_tg.append(max(sn_g[j] for j in ov))
        keys_f = sorted(set().union(*[d.keys() for d in pf_all]))
        keys_g = sorted(set().union(*[d.keys() for d in pg_all]))
        w6_v = [w for w, _, _ in QBINS]; n6, ns = len(QBINS), len(QBINS_SUB)
        tot6 = sum(w6_v[q] * sum(pf_6[q].values()) * sum(pg_6[q].values()) for q in range(n6))
        tots = sum(sum(pf_s[q].values()) * sum(pg_s[q].values()) for q in range(ns)) / n_sub_q
        pg6_v = {k: [pg_6[q].get(k, 0.0) for q in range(n6)] for k in keys_g}
        pgs_v = {k: [pg_s[q].get(k, 0.0) for q in range(ns)] for k in keys_g}
        g_ws = [(sum(c * w for c, w in zip(kg, w_tg)), sum(c * s for c, s in zip(kg, s_tg)), pg6_v[kg], pgs_v[kg]) for kg in keys_g]
        g_cache: dict[int, tuple[list[float], list[float]]] = {}
        acc6 = accs = 0.0
        for kf in keys_f:
          rem_w = cap_w - sum(c * w for c, w in zip(kf, w_tf))
          rem_s = cap_s - sum(c * s for c, s in zip(kf, s_tf))
          if rem_w < 0.0 or rem_s < 0.0: continue
          mask = 0
          for bit_i, (gw, gs, _, _) in enumerate(g_ws):
            if gw <= rem_w and gs <= rem_s: mask |= 1 << bit_i
          if not mask: continue
          gs_pair = g_cache.get(mask)
          if gs_pair is None:
            s6 = [0.0] * n6; ss = [0.0] * ns; mm = mask
            while mm:
              lb = mm & -mm; _, _, v6, vs = g_ws[lb.bit_length() - 1]
              s6 = list(map(_OP.add, s6, v6)); ss = list(map(_OP.add, ss, vs)); mm ^= lb
            gs_pair = (s6, ss); g_cache[mask] = gs_pair
          s6, ss = gs_pair
          acc6 += _SUMPROD([w6_v[q] * pf_6[q].get(kf, 0.0) for q in range(n6)], s6)
          accs += _SUMPROD([pf_s[q].get(kf, 0.0) for q in range(ns)], ss)
        accs /= n_sub_q
        pr_uncap = min(tots, 4.0 * tot6); pr_cap_raw = min(accs, 4.0 * acc6)
      else:
        assert cap_w == 0.0 and cap_s == 0.0
        p6 = sum(w * pf_6[q].get((0,), 0.0) * pg_6[q].get((0,), 0.0) for q, (w, _, _) in enumerate(QBINS))
        ps = sum(pf_s[q].get((0,), 0.0) * pg_s[q].get((0,), 0.0) for q in range(len(QBINS_SUB))) / n_sub_q
        pr_uncap = pr_cap_raw = min(ps, 4.0 * p6)
      nf_fl, ng_fl = 72.0 * c_lo + cflo - sf_l, 24.0 * c_lo + LOG2U8 + cglo - sg_l
      iA24 = min(24, int(ceil(iA * 24.0 / MESH_N))) if iA > 0 else 0
      # R81: TRUE pointwise UPPER bound pr_hi_ub inside survivor work (NEVER lower-bound pr_uncap)!
      pr_hi_ub = _ss_upper2_ord(max(2, (int(floor(nf_fl)) // 8) * 8), LX, nv, iA24, kA, kB, 24, AF) * _ss_upper2_ord(max(2, (int(floor(ng_fl)) // 8) * 8), LX, nv, iA24, kA, kB, 24, AG)
      assert pr_hi_ub >= pr_uncap
      psf0, psg0, psfT, psgT = _surv_upper(nf_fl, LX, T0), _surv_upper(ng_fl, LX, T0), _surv_upper(nf_fl, LX, T), _surv_upper(ng_fl, LX, T)
      sv0, sv = psf0 * psg0, psfT * psgT
      sv_norms = _smooth_part_upper(nf_fl - T, LX) * _smooth_part_upper(ng_fl - T, LX)
      ef1, eg1 = _ecm_instr(LX, nf_mx, MONT5, C_NTT), _ecm_instr(LX, ng_mx, MONT5, C_NTT)
      e_s2 = 0.0 if (kA + kB == 0) else (2.0 * _ecm_instr(nA, T0, MONT5, C_NTT) + max(2, 2 * (kA + kB)) * PRIME + max(1, 2 * (kA + kB)) * IDEAL)
      C_hi = C_R * E_HI
      c_s1 = C_hi * (sv_norms + pr_hi_ub) * NORMS + C_hi * min((sv + pr_hi_ub) * (TDIV + eg1) + (psfT * psg0 + pr_hi_ub) * ef1, (sv + pr_hi_ub) * (TDIV + ef1) + (psf0 * psgT + pr_hi_ub) * eg1)
      c_s2 = C_hi * (sv0 + pr_hi_ub) * e_s2
      K_SURV = 2.0
      cell_ir, _, ram_l2 = desc_sieve_cell_ir(R, LX, C_R, leaf_ir, swar_ir)
      own_sieve = LLL_NODE + C_hi * cell_ir + pairs_m * PAIR_SETUP + K_SURV * (c_s1 + c_s2)
      own_direct = LLL_NODE + C_hi * (8.0 + NORMS + TDIV + ef1 + eg1 + (K_SURV * (sv0 + pr_hi_ub)) * e_s2)
      if own_direct < own_sieve: own, loss_abs, ram_u = own_direct, 0.0, 0.0
      else:
        own, ram_u = own_sieve, ram_l2
        wf_om = _omit_tail_weights(omitted_law, "f", ceil(nf_mx), SLACK)
        wg_om = _omit_tail_weights(omitted_law, "g", ceil(ng_mx), SLACK)
        mf_lo_l = [max(2, (int(floor(72.0 * c_lo + cf - sf_l)) // 8) * 8) for cf, _ in QBINS_SUB]
        mg_lo_l = [max(2, (int(floor(24.0 * c_lo + LOG2U8 + cg - sg_l)) // 8) * 8) for _, cg in QBINS_SUB]
        pf_m = {m: _ss_upper2_ord(m, LX, nv, iA24, kA, kB, 24, AF) for m in set(mf_lo_l)}
        pg_m = {m: _ss_upper2_ord(m, LX, nv, iA24, kA, kB, 24, AG) for m in set(mg_lo_l)}
        of_m = {m: _omit_ub_from_wts(wf_om, m, nv, iA, kA, kB, AF, LX) for m in set(mf_lo_l)}
        og_m = {m: _omit_ub_from_wts(wg_om, m, nv, iA, kA, kB, AG, LX) for m in set(mg_lo_l)}
        loss_abs = sum(of_m[mf] * pg_m[mg] + pf_m[mf] * og_m[mg] for mf, mg in zip(mf_lo_l, mg_lo_l)) / n_sub_q
      p_cap = max(0.0, pr_cap_raw - loss_abs)
      mu = C_R * E_LO * p_cap * UDUP_NODE * det * CF
      assert mu >= 2400.0 and ram_u <= 63.0
      min_mu, max_R, max_ram = min(min_mu, mu), max(max_R, R), max(max_ram, ram_u)
      own_u = own / (10.0 * UNIT)
      tw, sl = own_u + cap_w, 1.0 + cap_s
      if si == 0: wn_f.append(tw); sn_f.append(sl)
      else: wn_g.append(tw); sn_g.append(sl)
  n1, iA_b, kA, mb = float(bspec["n1"]), int(bspec["iA_b"]), int(bspec["kA"]), int(bspec["mesh_b"])
  h_b = (n1 - LX) / float(mb); nA_b = LX + iA_b * h_b
  g_idx_tau = [(int(x[0]), float(x[1])) for x in bspec["g_idx_tau"]]
  gates_x_tau = [(LX + kg * h_b, tg) for kg, tg in g_idx_tau]
  w_m, s_m = _mesh_outward_ws(LX, n1, mb, bins, wn_f, sn_f)
  m_min, m_max = 2269.0, float(bspec["boot_m_max"])
  step_cov = 0.5; n_cov = int(round((m_max - m_min) / step_cov))
  assert abs(m_min + n_cov * step_cov - m_max) < 1e-12 and 2300.0 <= m_max <= 2389.0
  k_pass = sum(1 for v in vals_2048 if m_min <= v <= m_max)
  assert k_pass == int(bspec["boot_k_pass"]) and len(vals_2048) == 2048 and sum(1 for v in vals_2048 if 2269 <= v <= 2389) == 2048
  p_gate_lb = int(bspec["p_gate_lb_num"]) / float(bspec["p_gate_lb_den"])
  b_alpha = float(bspec.get("boot_alpha", 0.0)) if boot_alpha_ovr is None else float(boot_alpha_ovr)
  cov = _boot_semiring_leibniz_dual(LX, n1, iA_b, kA, mb, g_idx_tau, w_m, s_m, r_pairs_2d, dm, b_alpha, m_min, step_cov, n_cov)
  # Pointwise worst-case boot acceptance LB P_lo(m_max; om_0) & UB P_hi(2269.0; om=1.0) over ALL m in [m_min, m_max] (R78a)!
  pr_b = cov["p_lo_max"]; p_hi_0 = cov["p_hi_0"]; assert pr_b > 1e-40 and p_hi_0 >= pr_b
  # Exact 2D continuous-interval supremum over ALL real m in [m_min, m_max] x 1-h in [one_minus_h, 1.0] & unconditional / det_b (R76, R79b)!
  det_b = 1.0 - 1e-5 * (m_max / 16.0 + kA + 1.0)
  ew_cert = (cov["w_hi_ew"] * 10.0) / cov["p_lo_ew"]; ew_cert /= det_b
  es_cert = cov["s_hi_es"] / cov["p_lo_es"]; es_cert /= det_b
  if ba_val > 1.0: ew_cert *= ba_val; es_cert *= ba_val
  p_hi_max = cov["p_hi_pr"]; p_ratio = p_hi_max / (det_b * cov["p_lo_pr"])
  _ecm_boot = lambda fb, nb: _ecm_instr_core(round(ceil(fb / 2.0) * 2.0 + 0.05, 4), ((int(ceil(nb)) + 63) // 64) * 64, MONT5, 0.99999, C_NTT)
  BLIND_BASIS_IR = float(1 << 24)
  W_pre = float(lll_ir) + NORMS + BLIND_BASIS_IR
  W_ecm = TDIV + _ecm_boot(LX, m_max)
  for gi, (xg, tg) in enumerate(gates_x_tau):
    xn = gates_x_tau[gi + 1][0] if gi + 1 < len(gates_x_tau) else nA_b
    W_ecm += (_surv_upper(m_min, xg, tg) + p_hi_0) * (_ecm_boot(xn, tg) + ((kA + 1) * (PRIME + IDEAL) if gi == len(gates_x_tau) - 1 else 0.0))
  # Exact Wald identity for deterministic pre-factorization range gate m in [m_min, m_max] (checked right after LLL+NORMS+BLIND, before TDIV+ECM):
  boot_1_ir = (W_pre / p_gate_lb + W_ecm) / ((pr_b / ba_val) * CF * det_b)
  boot_1_u = boot_1_ir / UNIT
  phi_tree = es_cert * p_node_fail
  if p_node_fail <= 0.0020 + 1e-12: assert phi_tree <= 0.65 + 1e-12
  elif p_node_fail <= 0.0025 + 1e-12: assert phi_tree <= 0.75 + 1e-12
  elif p_node_fail <= 0.0030 + 1e-12: assert phi_tree < 0.95
  feasible = (0.0 <= phi_tree < 1.0); e_runs = (1.0 / (1.0 - phi_tree)) if feasible else float("inf")
  boot_u = log2(2.0 * e_runs * boot_1_u) if feasible else 999.0
  sub_u = log2(2.0 * e_runs * ew_cert) if feasible else 999.0
  two_u = log2(2.0 * e_runs * (boot_1_u + ew_cert)) if feasible else 999.0
  phi20, phi25, phi30 = es_cert * 0.0020, es_cert * 0.0025, es_cert * 0.0030; assert phi20 <= 0.65 and phi25 <= 0.75 and phi30 < 0.95
  two20 = log2(2.0 * (1.0 / (1.0 - phi20)) * (boot_1_u + ew_cert))
  two25 = log2(2.0 * (1.0 / (1.0 - phi25)) * (boot_1_u + ew_cert))
  two30 = log2(2.0 * (1.0 / (1.0 - phi30)) * (boot_1_u + ew_cert))
  m1_bundle = {
    "boot_1_u": boot_1_u, "E_W_cert_u": ew_cert, "E_S_cert": es_cert,
    "p_lo_eff": cov["p_lo_pr"] * det_b / ba_val, "p_hi_max": p_hi_max, "p_hi_over_lo": p_ratio,
    "w_src_p_lo": cov["p_lo_ew"] * det_b / ba_val, "w_src_W_hi": cov["w_hi_ew"] * 10.0,
    "s_src_p_lo": cov["p_lo_es"] * det_b / ba_val, "s_src_S_hi": cov["s_hi_es"],
    "sched_144": sched,
  }
  return {"ok": True, "operating_point_feasible": feasible, "_m1_bundle": m1_bundle, "blind_basis_ir": int(BLIND_BASIS_IR), "max_b1_ram_bytes": int(math.ceil(2.0 ** max_ram)), "LX": LX, "one_minus_h": one_minus_h, "leaf_ir": leaf_ir, "swar_ir": swar_ir, "mont5": MONT5, "BA": ba_val, "boot_alpha": b_alpha, "n_nodes_evaluated_live": 2 * len(bins), "boot_side": "f", "gates": [[round(xg, 2), tg] for xg, tg in gates_x_tau], "n1": n1, "nA": round(nA_b, 2), "kA": kA, "mesh_b": mb, "k_try": 1, "e_tries_exact": 1.0, "n_omh_intervals": len(r_pairs_2d), "n_m_intervals": n_cov, "n_2d_cells": len(r_pairs_2d) * n_cov, "E_S_cert": round(es_cert, 4), "E_W_cert_u_log2": round(log2(ew_cert), 4), "p_hi_over_lo": round(p_ratio, 4), "p_node_fail": p_node_fail, "phi_tree_ub": ceil(phi_tree * 1e5) / 1e5, "e_runs_ub": round(e_runs, 5) if feasible else None, "min_mu": floor(min_mu * 100.0) / 100.0, "max_R_used": max_R, "max_b1_ram_log2_B": ceil(max_ram * 1e4) / 1e4, "theta_f_LX": round(th_f_lx, 5), "theta_g_LX": round(th_g_lx, 5), "boot_m_max": m_max, "boot_m_min": m_min, "boot_k_pass": k_pass, "boot_p_gate_lb": p_gate_lb, "boot_det_b": round(det_b, 5), "boot_cover_hi": m_max, "boot_u_ub": round(boot_u, 4), "sub_u_ub": round(sub_u, 4), "two_u_ub": round(two_u, 4), "pair_setup_ir": int(PAIR_SETUP), "pair_setup_log2_ir": round(log2(PAIR_SETUP), 4), "lll_node_log2_ir": round(log2(LLL_NODE), 4), "sens_p0020": {"p_node_fail": 0.0020, "k_try": 1, "phi_tree_ub": round(phi20, 5), "e_runs_ub": round(1.0 / (1.0 - phi20), 5), "two_u_ub": round(two20, 4)}, "stress_p0025": {"p_node_fail": 0.0025, "k_try": 1, "phi_tree_ub": round(phi25, 5), "e_runs_ub": round(1.0 / (1.0 - phi25), 5), "two_u_ub": round(two25, 4)}, "stress_p0030": {"p_node_fail": 0.0030, "k_try": 1, "phi_tree_ub": round(phi30, 5), "e_runs_ub": round(1.0 / (1.0 - phi30), 5), "two_u_ub": round(two30, 4)}}
def verify_stage4_all(cm: dict, tbl: dict, diag_cfg: dict | None = None, p_node_fail_ovr: float | None = None) -> dict:
  """Verify Fortress Phase-2A Zero-BKZ 48D L_24 VL-022 S=32 CP95 Range-Gated Boot + H-EB1 cal + Unaborted Det-4Tier + 2D Continuous-Cover M1 Semiring."""
  vl_res = verify_vl022_single_basis_s32(tbl["vl022_boot48_s32"], tbl.get("h39_boot48_matched_gate_cal"))
  sr_audit = verify_m1_semiring_exact_fraction_audit()
  r80_audit = _audit_prod_semiring_disjoint()
  sr_audit["r80_direct_boot_semiring_audit"] = r80_audit
  coh_res = verify_fortress_h5_cohorts_live(tbl)
  cells = {int(k): int(v) for k, v in tbl["h39_descent_stats"]["cells_16d"].items()}
  cal_res = verify_pt3d_descbk_calib_live(tbl["pt3d_descbk_calib"], cells)
  s4 = cm["stage4"]
  rows = dict(cm["ledger"]["rows"]) if diag_cfg is None else dict(diag_cfg["rows"])
  assert s4["descent_mode"] == "descbk_16d_11d5d_pt3d_modeA_p4c" and s4["uses_8d8d"] is False and s4["uses_bkz"] is False
  assert float(s4["bound_cell"]) == 8.0 and float(s4["mont5"]) == 262.0 and float(s4["leaf_ir"]) == 6.35
  assert float(s4["BA"]) == 1.0 and float(s4["max_b1_ram_log2_B"]) <= 63.0
  sc = tbl["stage4_schedules"]["primary"]; assert int(sc["k_try"]) == 1
  assert float(sc["c_ntt"]) >= float(cm["stage1"]["c_ntt_r4_live"])
  lad = tbl["sge_z12_fortress_9scale"]
  assert float(sc["one_minus_h"]) < float(lad["omh_u27_u29_min"]) <= float(lad["omh_u29_min"])
  vals_2048 = tbl["vl022_boot48_s32"]["lll_B0_bitlens"]
  lll_ir = int(vl_res["lll_boot48_emul_knuthD_ir"])
  p_use = float(sc["p_node_fail"]) if p_node_fail_ovr is None else float(p_node_fail_ovr)
  live = evaluate_stage4_point_live(sc, tbl["h39_descent_stats"], vals_2048, lll_ir, p_node_fail=p_use, ba_val=float(s4["BA"]))
  assert live["max_b1_ram_log2_B"] <= float(s4["max_b1_ram_log2_B"]) < 63.0
  if p_node_fail_ovr is None:
    decl = s4["primary"]
    assert abs(live["two_u_ub"] - float(decl["two_u_ub"])) < 0.005
    assert abs(live["boot_u_ub"] - float(decl["boot_u_ub"])) < 0.005
    assert abs(live["sub_u_ub"] - float(decl["sub_u_ub"])) < 0.005
    assert abs(live["phi_tree_ub"] - float(decl["phi_tree_ub"])) < 0.002
    assert abs(live["E_S_cert"] - float(decl["E_S_cert"])) < 0.05
    assert abs(live["min_mu"] - float(decl["min_mu"])) < 0.05 and live["min_mu"] >= 2450.0
    assert live["boot_m_max"] == float(decl["boot_m_max"]) and live["boot_k_pass"] == int(decl["boot_k_pass"])
    if diag_cfg is None: assert live["two_u_ub"] <= rows["both_individual_logs_exp"]
    else: assert live["stress_p0030"]["two_u_ub"] <= rows["both_individual_logs_exp"]
  return {"ok": True, "vl022_single_basis_s32": vl_res, "m1_semiring_exact_fraction_audit": sr_audit, "s4_h39_cohorts": coh_res, "pt3d_descbk_calib": cal_res, "descent_mode": s4["descent_mode"], "uses_8d8d": False, "uses_bkz": False, "live_dp_and_5g_boot": live, "max_b1_ram_log2_B": live["max_b1_ram_log2_B"]}
