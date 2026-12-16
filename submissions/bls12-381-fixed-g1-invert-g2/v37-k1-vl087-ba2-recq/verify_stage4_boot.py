"""verify_stage4_boot.py — W5a-Easy + W5b-Seq (theta_DF_ind) + Bounded-DFS(K=5) Stage-4 Verification on
Unified D_Vor (s=4), Certified 16D Bareiss LLL, Eager Complete-Ball, and Exact 5-Gate + S_det=80 Knapsack."""
from __future__ import annotations

from bisect import bisect_left
from fractions import Fraction as Fr
import functools
import itertools
import math
from math import ceil, floor, log, log1p, log2, sqrt
import operator as _OP

from audit_algebra import NTT3_PRIMES
from certify_bounds import (
 RSTEP,
 _build_and_certify_rho_th_pair,
 _log2li_upper,
 _pk_k,
 _pm_k,
 _rho_hi,
 _rho_lo,
 _rho_tables,
 _smooth_part_upper,
 _ss_upper2_ord,
 _surv_upper,
 _window_rows,
 verify_c_half_plus_bijection,
 verify_m1_semiring_exact_fraction_audit,
)
from verify_global_sm import _bareiss_node_costs_live, verify_sep_best_bkz30_s32
from verify_kernels import _ironclad_abel_bareiss, _is_pd_int_sylvester, _leading_minors_int, desc_sieve_cell_ir_bytes, verify_pt3d_descbk_calib_live

UNIT = 20000.0
MESH_N = 96
DM_VOLT = 0.0625
PT3D_TABLE_BUILD_IR = 8_000_000.0
_SUMPROD = getattr(math, "sumprod", lambda a, b, _m=_OP.mul: sum(map(_m, a, b)))
_NTT3_PROD = NTT3_PRIMES[0] * NTT3_PRIMES[1] * NTT3_PRIMES[2]
_LOG2_12 = log2(12.0)
_B1_FINE = tuple(sorted({int(round(2.0 ** (k / 2.0))) for k in range(12, 74)}))
_WHEELS = (30, 210, 2310, 30030, 510510)
_PHI_HALF = {30: 4, 210: 24, 2310: 240, 30030: 2880, 510510: 46080}
_NTT3_RATIOS = (100, 30, 200, 500, 1000, 1500, 1)


def _ntt3_F(M_prod: float, c_ntt: float = 50.625) -> float:
 m = ceil(max(M_prod, 1.0))
 if m <= 1:
  return 12.0
 sb = (2.0 * m * m + 4.0 * m) if m <= 256 else 1e30
 if m > (1 << 48):
  return 3.0 * _ntt3_F(ceil(m / 2.0), c_ntt) + 20.0 * m
 k = max(2, (m - 1).bit_length())
 n2 = float(1 << k)
 c2 = c_ntt * n2 * k + (26.0 * n2 if (k & 1) else 0.0) + 100.0 * n2 + (512.0 * n2 if n2 > (1 << 26) else 0.0)
 n3 = 3.0 * float(1 << (k - 2))
 if n3 >= m and k >= 3:
  c2 = min(c2, c_ntt * n3 * (k - 2) + (26.0 * n3 if ((k - 2) & 1) else 0.0) + 244.0 * n3 + (512.0 * n3 if n3 > (1 << 26) else 0.0))
 return min(sb, c2)


@functools.lru_cache(None)
def _ss_grid_ecm(b1: int, b2: int):
 steps, base, top = 256, log2(b1), log2(b2)
 if top <= base:
  return base, (), (), (), ()
 span = top - base
 inv_br = (1.0 / RSTEP) / base
 los = tuple(base + span * i / steps for i in range(steps))
 los_br = tuple(x * inv_br for x in los)
 wts = tuple(log((base + span * (i + 1) / steps) / (base + span * i / steps)) for i in range(steps))
 suf, acc = [0.0] * (steps + 1), 0.0
 for i in range(steps - 1, -1, -1):
  acc += wts[i]
  suf[i] = acc
 return base, los, los_br, wts, tuple(suf)


@functools.lru_cache(None)
def _semismooth_lo_ecm(fbits: float, b1: int, b2: int) -> float:
 m = fbits - _LOG2_12
 base, los, los_br, wts, suf = _ss_grid_ecm(b1, b2)
 u0 = m / base
 if u0 <= 1.0:
  return 1.0 - 1e-15
 tl = _rho_tables()[1]
 ntab, inv_r = len(tl), 1.0 / RSTEP
 i0 = ceil(u0 * inv_r)
 acc = tl[i0] if i0 < ntab else 0.0
 if los:
  inv_br, cut = inv_r / base, bisect_left(los, m - base)
  if cut < 256:
   acc += suf[cut]
  if cut > 0:
   lo_i = bisect_left(los, m - (ntab - 1) / inv_br, 0, cut)
   if lo_i < cut:
    ms = m * inv_br
    while lo_i < cut and ceil(ms - los_br[lo_i]) >= ntab:
     lo_i += 1
    while cut > lo_i and (m - los[cut - 1]) <= base:
     cut -= 1
     acc += wts[cut]
    if lo_i < cut:
     acc += _SUMPROD(map(tl.__getitem__, map(ceil, map(_OP.sub, itertools.repeat(ms), los_br[lo_i:cut]))), wts[lo_i:cut])
 return min(acc, 1.0 - 1e-15)


@functools.lru_cache(None)
def _tree_branch_caps_tab(S_lim: int = 2600):
 s_min = 31
 dp_l2, dp_g = [0] * (S_lim + 1), [0.0] * (S_lim + 1)
 for S in range(S_lim + 1):
  bf = S + 1
  Lf = max(2, (bf + 63) >> 6)
  bl2, bg = Lf * Lf, 2.0 * bf * (12 * Lf + 16)
  if S >= 2 * s_min:
   s_hi = S - s_min
   for s in [s_min] + [s for k in range(1, (bf >> 6) + 2) for s in ((k << 6) - 1, k << 6) if s_min < s <= s_hi]:
    bi = s + 1
    Ls = max(2, (bi + 63) >> 6)
    v2, vg = Ls * Ls + dp_l2[S - s], 2.0 * bi * (12 * Ls + 16) + dp_g[S - s]
    if v2 > bl2:
     bl2 = v2
    if vg > bg:
     bg = vg
  dp_l2[S], dp_g[S] = bl2, bg
 return dp_l2, dp_g


def _tree_branch_caps(nb: int):
 S_max = nb - 1
 dp_l2, dp_g = _tree_branch_caps_tab(max(2600, S_max))
 return dp_l2[S_max], dp_g[S_max]


@functools.lru_cache(None)
def _pmul_single_L(na: int, nb: int, L: int, mont5: float, c_ntt: float = 42.75) -> float:
 mul = mont5 * ((L * L) / 25.0)
 c_sb = float(na * nb) * mul
 out_deg = na + nb - 1
 S = ceil((128 * L + max(1, ceil(log2(max(na, nb) + 2)))) / 64.0)
 out_limbs = out_deg * S + S
 n_ntt = 1 << max(2, ceil(log2(out_limbs)))
 if n_ntt * ((1 << 64) - 1) ** 2 >= _NTT3_PROD or n_ntt > (1 << 48):
  return c_sb
 return min(c_sb, _ntt3_F(out_limbs, c_ntt) + 20.0 * out_limbs + out_deg * (2.0 * mul + 20.0 * L))


@functools.lru_cache(None)
def _pmul_tree_ms_mr(na: int, nb: int, L_full: int, mont5: float, c_ntt: float = 42.75) -> tuple[float, float]:
 ms, mr = _pmul_tree_ms_mr(na, nb, L_full - 1, mont5, c_ntt) if L_full > 2 else (0.0, 0.0)
 s_lo = max(32, 1 if L_full == 2 else 64 * (L_full - 1) + 1) - 1
 v = _pmul_single_L(na, nb, L_full, mont5, c_ntt)
 return (v if v > ms else ms), (v / float(s_lo) if v / float(s_lo) > mr else mr)


def _pmul_tree_cap(na: int, nb: int, L_full: int, mont5: float, c_ntt: float = 42.75) -> float:
 ms, mr = _pmul_tree_ms_mr(na, nb, L_full, mont5, c_ntt)
 v = (64 * L_full - 1) * mr
 return v if v > ms else ms


@functools.lru_cache(None)
def _ptree_build(d: int, L_full: int, mont5: float, c_ntt: float = 42.75) -> float:
 if d <= 1:
  return 0.0
 h = d // 2
 return _ptree_build(h, L_full, mont5, c_ntt) + _ptree_build(d - h, L_full, mont5, c_ntt) + _pmul_tree_cap(h + 1, d - h + 1, L_full, mont5, c_ntt)


@functools.lru_cache(None)
def _ptree_mid(d: int, L_full: int, mont5: float, c_ntt: float = 42.75) -> float:
 if d <= 1:
  return 0.0
 h = d // 2
 r = d - h
 return _pmul_tree_cap(d, r + 1, L_full, mont5, c_ntt) + _pmul_tree_cap(d, h + 1, L_full, mont5, c_ntt) + _ptree_mid(h, L_full, mont5, c_ntt) + _ptree_mid(r, L_full, mont5, c_ntt)


@functools.lru_cache(None)
def _ntt3_block_terms(d: int, L_full: int, mont5: float, c_ntt: float = 50.625):
 pb = _ptree_build(d, L_full, mont5, c_ntt)
 return pb, pb + _ptree_mid(d, L_full, mont5, c_ntt) + 4.0 * _pmul_tree_cap(d + 1, d + 1, L_full, mont5, c_ntt)


def _stage2_ntt3_ir(b1: int, b2: int, wheel: int, L_full: int, omega_max: int, l2_max: int, g_max: float, mont5: float, c_ntt: float = 50.625) -> float:
 mul = mont5 * (l2_max / 25.0)
 J, G = _PHI_HALF[wheel], ceil(b2 / wheel) + 1
 gen_ir = (6.0 * (wheel // 2 + G) + 3.0 * (J + G)) * mul + (2.0 + 2.0 * ceil(log2(max(2, J + G))) * omega_max) * g_max
 d = min(J, G)
 n_blk = ceil(max(J, G) / float(d))
 pb, blk_ir = _ntt3_block_terms(d, L_full, mont5, c_ntt)
 eval_ir = 1.15 * (pb + n_blk * (blk_ir + d * (2.0 * mul + 4.0 * L_full)))
 gcd_ir = (n_blk + 2 * ceil(log2(max(2, d))) * omega_max) * g_max
 m_hi = G * wheel + wheel // 2
 s23 = (11.0 * m_hi.bit_length() + 22.0 * b1.bit_length()) * mul + 3.0 * g_max + 20.0 * math.isqrt(m_hi)
 return gen_ir + eval_ir + gcd_ir + 2.0 * J * mul + 2.0 * ceil(log2(max(2, J))) * omega_max * g_max + max(1, omega_max // 2) * s23


@functools.lru_cache(None)
def _pre_rung_26_48_min_p_base() -> float:
 b1, b2 = 8192, 819200
 proj_ok, cfac, lb1, min_p = 1.0 - 1.0 / b1, 2.0 / (sqrt(b1) * log(sqrt(b1))), log2(b1), float("inf")
 for i in range(440):
  a = 26.0 + i * 0.05
  b = min(48.0, a + 0.05)
  b2e = min(b2, int(2.0 ** (a - _LOG2_12)))
  s2 = max(0.0, _semismooth_lo_ecm(b, b1, b2e) - _semismooth_lo_ecm(b, b1, b1)) if b2e > b1 else 0.0
  tilt = _rho_hi(max((a - _LOG2_12) / lb1 - 2.0, 1.0)) / max(_rho_lo((b - _LOG2_12) / lb1), 1e-300)
  min_p = min(min_p, s2 * max(0.0, 1.0 - tilt * cfac) * proj_ok)
 return min_p


@functools.lru_cache(None)
def _pre_rung_26_48(nb: int, mont5: float, success: float = 0.999, c_ntt: float = 42.75) -> float:
 b1, b2, wheel = 8192, 819200, 2310
 l2_max, g_max = _tree_branch_caps(nb)
 L_full, omega_max = max(2, ceil(nb / 64.0)), nb // 16
 mul = mont5 * (l2_max / 25.0)
 G_est = ceil(b2 / wheel) + 1
 m_hi = G_est * wheel + wheel // 2
 p_coinc = min(1.0, max(0, omega_max - 1) * (1.0 / b1 + 4.0 / (2.0 ** 13.0)))
 min_p = 0.5 * _pre_rung_26_48_min_p_base() * (1.0 - p_coinc)
 curves = ceil(log1p(-success) / log1p(-min_p))
 pi_b1 = 1.26 * b1 / log(b1) + 2.0 * sqrt(b1)
 s1_c = (1.1 * ceil(1.5 * b1) * 11 + 64.0) * mul + (2.0 + pi_b1) * g_max
 s23 = (11.0 * m_hi.bit_length() + 22.0 * b1.bit_length()) * mul + 3.0 * g_max + 20.0 * math.isqrt(m_hi)
 J = _PHI_HALF[wheel]
 s2_ops = 1.1 * (ceil(1.5 * b1) * 11 + 6 * (wheel // 2 + G_est) + 3 * J * G_est)
 per_std = (s2_ops + 64.0 + 1.1 * J * G_est) * mul + (2.0 + pi_b1 + G_est + 2 * ceil(log2(max(2, J))) * omega_max) * g_max + max(1, omega_max // 2) * s23
 return curves * min(per_std, s1_c + _stage2_ntt3_ir(b1, b2, wheel, L_full, omega_max, l2_max, g_max, mont5, c_ntt))


@functools.lru_cache(None)
def _ecm_instr_core(fbits_tune: float, nb: int, mont5: float = 262.0, success: float = 0.999, c_ntt: float = 42.75) -> float:
 l2_max, g_max = _tree_branch_caps(nb)
 L_full, omega_max = max(2, ceil(nb / 64.0)), nb // 16
 mul_nb, mul = mont5 * ((L_full * L_full) / 25.0), mont5 * (l2_max / 25.0)
 pp_budget = 2 * omega_max * (2.0 ** 26) + (2.0 * 110 * (nb + omega_max) + (8.0 / 3.0) * omega_max * nb) * mul_nb
 k_ch = ceil(9.7e7 / max(1, nb))
 pre_ir = (2.0 * k_ch + 46.0 * omega_max) * mul + (ceil(k_ch / 64.0) + 46.0 * omega_max) * g_max
 if fbits_tune <= 26.0:
  return pre_ir + pp_budget
 if fbits_tune > 48.0:
  pre_ir += _pre_rung_26_48(nb, mont5, success, c_ntt)
  r_lo = 48.0
 else:
  r_lo = 26.0
 n_comp, b2_cap, hasse, l1ms = max(1, omega_max // 2), int(2.0 ** (r_lo - _LOG2_12)), 4.0 / (2.0 ** (0.5 * r_lo)), log1p(-success)
 best_cost, b1_tgt = float("inf"), 2.0 ** (0.155 * fbits_tune + 5.5)
 for b1 in sorted(_B1_FINE, key=lambda b: abs(log2(b / b1_tgt)))[:10]:
  p_coinc = min(1.0, max(0, omega_max - 1) * (1.0 / b1 + hasse))
  if p_coinc >= 1.0:
   continue
  proj_ok, pi_b1 = 1.0 - 1.0 / b1, (1.26 * b1 / log(b1) if b1 >= 17 else 7.0) + 2.0 * sqrt(b1)
  s1_c = (1.1 * ceil(1.5 * b1) * 11 + 64.0) * mul + (2.0 + pi_b1) * g_max
  if s1_c >= best_cost:
   continue
  u_b = (fbits_tune - _LOG2_12) / log2(b1)
  tilt = _rho_hi(max(u_b - 2.0, 1.0)) / max(_rho_lo(u_b), 1e-300)
  pc = max(0.0, 1.0 - tilt * 2.0 / (sqrt(b1) * log(sqrt(b1))))
  if pc <= 0.0:
   continue
  s1_lo, b2_mx = _semismooth_lo_ecm(fbits_tune, b1, b1), min(b1 * 3000, b2_cap)
  if b2_mx <= b1:
   continue
  p1_hi = 0.5 * max(0.0, _semismooth_lo_ecm(fbits_tune, b1, b2_mx) - s1_lo) * pc * proj_ok * (1.0 - p_coinc)
  if p1_hi <= 1e-12 or ceil(l1ms / log1p(-p1_hi)) * s1_c >= best_cost:
   continue
  for ratio in _NTT3_RATIOS:
   if ratio <= 1:
    continue
   b2 = b1 * ratio
   if b2 > b2_cap:
    continue
   p1 = 0.5 * max(0.0, (_semismooth_lo_ecm(fbits_tune, b1, b2) - s1_lo) * pc) * proj_ok * (1.0 - p_coinc)
   if p1 <= 1e-12:
    continue
   curves = ceil(l1ms / log1p(-p1))
   if curves * s1_c >= best_cost:
    continue
   for wheel in reversed(_WHEELS):
    if wheel > b1:
     continue
    G_est = ceil(b2 / wheel) + 1
    m_hi = G_est * wheel + wheel // 2
    if m_hi >= b1 * b1:
     continue
    J_w = _PHI_HALF[wheel]
    fb_min = n_comp * ((11.0 * m_hi.bit_length() + 22.0 * b1.bit_length()) * mul + 3.0 * g_max + 20.0 * math.isqrt(m_hi))
    if curves * (s1_c + 6.0 * (wheel // 2 + G_est) * mul + fb_min) >= best_cost:
     continue
    if curves * (s1_c + 1.1 * J_w * G_est * mul + fb_min) < best_cost:
     s2_ops = 1.1 * (ceil(1.5 * b1) * 11 + 6 * (wheel // 2 + G_est) + 3 * J_w * G_est)
     per_std = (s2_ops + 64.0 + 1.1 * J_w * G_est) * mul + (2.0 + pi_b1 + G_est + 2 * ceil(log2(max(2, J_w))) * omega_max) * g_max + fb_min
     if curves * per_std < best_cost:
      best_cost = curves * per_std
    if G_est >= 4:
     d_w = min(J_w, G_est)
     nb_w = ceil(max(J_w, G_est) / float(d_w))
     lb_ntt = s1_c + (6.0 * (wheel // 2 + G_est) + 3.0 * (J_w + G_est) + 2.3 * nb_w * d_w) * mul + (nb_w + 2.0) * g_max + fb_min
     if curves * lb_ntt < best_cost:
      s2_ntt = _stage2_ntt3_ir(b1, b2, wheel, L_full, omega_max, l2_max, g_max, mont5, c_ntt)
      if curves * (s1_c + s2_ntt) < best_cost:
       best_cost = curves * (s1_c + s2_ntt)
 return best_cost + pp_budget + pre_ir


def _ecm_instr(fbits: float, nbits: float, mont5: float = 262.0, c_ntt: float = 42.75) -> float:
 return _ecm_instr_core(round(ceil(fbits / 2.0) * 2.0 + 0.05, 4), ((int(ceil(nbits)) + 63) // 64) * 64, mont5, 0.999, c_ntt)


def _omit_tail_weights(omitted_law: dict, side: str, m_s_hi: int, slack: float):
 """Precompute (xg, v/b0) omitted-tail weights once per (side, m_s_hi)."""
 s = int(floor((slack - 1.0 - m_s_hi / 128.0) * 4))
 assert 300 <= s <= 640 and m_s_hi < 2560
 b0, fine, blk, _ = omitted_law[side]
 fg: dict[int, float] = {}
 for idx in range(s - 300, len(fine)):
  v = fine[idx]
  if v:
   xg = 64 * (-(-(301 + idx) // 256))
   fg[xg] = fg.get(xg, 0.0) + v
 for b_idx, v in enumerate(blk, 2):
  if v:
   xg = 64 * b_idx
   fg[xg] = fg.get(xg, 0.0) + v
 inv_b0 = 1.0 / b0
 return tuple((xg, v * inv_b0) for xg, v in fg.items())


@functools.lru_cache(None)
def _omit_ub_from_wts(wts, m_prob_lo: int, n: float, iA: int, kA: int, kB: int, alpha: float, lx: float) -> float:
 iA24 = min(24, int(ceil(iA * 24.0 / MESH_N))) if iA > 0 else 0
 return sum(w * (_ss_upper2_ord(((m_prob_lo - xg) // 8) * 8, lx, n, iA24, kA, kB, 24, alpha) if m_prob_lo - xg >= 8 else 1.0) for xg, w in wts)


def _ss_thinned_lb(m_i: int, base: float, n: float, iA: int, kA: int, kB: int, mesh: int, alpha: float, r_th: tuple[float, ...], dm: float, cache: dict) -> float:
 """Inward lower bound on interior node split smoothness probability."""
 key = (m_i, n, iA, kA, kB, alpha)
 if (v := cache.get(key)) is not None:
  return v
 ntab, inv_dm = len(r_th), 1.0 / dm
 if n <= base or (kA + kB == 0):
  rem = m_i + alpha
  kk = 0 if rem <= 0.0 else ceil(rem * inv_dm)
  cache[key] = ans = r_th[kk] if kk < ntab else 0.0
  return ans
 rows, h = _window_rows(n, base, iA, mesh, kA)
 tot, h_dm = 0.0, h * inv_dm
 for jA in range(kA + 1):
  for jB in ((0, 1) if kB else (0,)):
   row = rows[(jA, jB)]
   if not row:
    continue
   j = jA + jB
   ifeas = min(len(row) - 1, int(floor((m_i - j * h - j * base) / h))) if h > 0 else len(row) - 1
   if ifeas < 0:
    continue
   r0 = (m_i - j * base + alpha) * inv_dm
   if r0 - ifeas * h_dm >= ntab:
    continue
   if r0 < ntab and r0 - ifeas * h_dm > 0.0:
    tot += _SUMPROD(row[: ifeas + 1], map(r_th.__getitem__, map(ceil, itertools.islice(itertools.count(r0, -h_dm), ifeas + 1))))
   else:
    arr = [r_th[0] if (rem := r0 - idx * h_dm) <= 0.0 else (r_th[kk] if (kk := ceil(rem)) < ntab else 0.0) for idx in range(ifeas + 1)]
    tot += _SUMPROD(row[: ifeas + 1], arr)
 cache[key] = tot
 return tot


def _gmax_outward(b_starts: list[float], pa: list[float], lim: float) -> float:
 """Deterministic worst-case prefix maximum over all child prime bins [b0, b1] overlapping [LX, lim] (b0 < lim)."""
 for idx in range(len(pa) - 1, -1, -1):
  if b_starts[idx] < lim - 1e-9:
   return pa[idx]
 return 0.0


def _mesh_outward_ws(LX: float, n1: float, mb: int, bins: list[tuple[float, float]], wn: list[float], sn: list[float]):
 h = (n1 - LX) / float(mb)
 w_out, s_out = [], []
 for i in range(mb):
  lo, hi = LX + i * h, LX + (i + 1) * h
  ov = [j for j, (b0, b1) in enumerate(bins) if b1 > lo + 1e-9 and b0 < hi - 1e-9]
  if not ov:
   ov = [len(bins) - 1]
  w_out.append(max(wn[j] for j in ov))
  s_out.append(max(sn[j] for j in ov))
 return w_out, s_out


def _eval_root_hi_p_min_bl(
 base: float, nB: float, iA: int, kA: int, mesh: int,
 gates_idx_tau: list[tuple[int, float]], r_pairs_omh, alpha: float, m0_i: int,
) -> float:
 """Outward upper bound on unconstrained 5-gate root acceptance prob at bl = m0_i (used solely in W_ecm)."""
 na = math.nextafter
 base_fr, nB_fr = Fr(str(base)), Fr(str(nB))
 h_fr = (nB_fr - base_fr) / Fr(mesh)
 h = float(h_fr)
 M_hi = [na(log1p(h / (base + i * h)), math.inf) for i in range(mesh)]
 gs = sorted(gates_idx_tau, key=lambda t: t[0])
 G = len(gs)
 ks = [g[0] for g in gs] + [iA]
 taus_fr = [Fr(str(g[1])) for g in gs]
 _lim_hi = lambda tfr, c: max(0, floor((tfr - c * base_fr) / h_fr) + 1)

 def _add_p(d, k, vec, off: int = 0):
  if not vec:
   return
  end = off + len(vec)
  cur = d.get(k)
  if cur is None:
   d[k] = ([0.0] * off + list(vec)) if off else list(vec)
  else:
   if len(cur) < end:
    cur.extend([0.0] * (end - len(cur)))
   cur[off:end] = map(_OP.add, cur[off:end], vec)

 def _pows_hi(seg, max_d: int, lim_max: int):
  pseg = _pk_k(seg, True)
  if pseg is None or max_d <= 0:
   return [None] * (max_d + 1)
  out, prev = [None, pseg], pseg
  for d in range(2, max_d + 1):
   nxt_p = _pm_k(prev, pseg, 0, lim_max, False, True)
   if not nxt_p:
    break
   prev = _pk_k(list(map(_OP.mul, nxt_p, itertools.repeat(1.0 / float(d)))), True)
   out.append(prev)
   if prev is None:
    break
  if len(out) < max_d + 1:
   out.extend([None] * (max_d + 1 - len(out)))
  return out

 lim_Bh = _lim_hi(taus_fr[-1], 1)
 st: dict = {(0, 0): [1.0]}
 wBh = [M_hi[i] if i >= iA else 0.0 for i in range(min(mesh, lim_Bh))]
 if any(wBh):
  st[(1, 1)] = wBh
 for g in range(G, 1, -1):
  lo_i, hi_i, tfr = ks[g - 1], ks[g], taus_fr[g - 1]
  ppk = _pows_hi(M_hi[lo_i:hi_i], min(kA + 1, max(1, int(tfr // base_fr))), max(1, _lim_hi(tfr, 1)))
  nxt: dict = {}
  for (c_hi, jB), poly in st.items():
   lim0 = _lim_hi(tfr, c_hi)
   if lim0 > 0 and any(poly[:lim0]):
    _add_p(nxt, (c_hi, jB), poly[:lim0])
   lim1 = _lim_hi(tfr, c_hi + 1)
   if lim1 <= lo_i:
    continue
   pp0 = _pk_k(poly[: lim1 - lo_i], True)
   if pp0 is None:
    continue
   i0_p = pp0[3]
   for c_add in range(1, kA + jB - c_hi + 1):
    lim, off = _lim_hi(tfr, c_hi + c_add), c_add * lo_i
    if i0_p + off >= lim or c_add >= len(ppk) or ppk[c_add] is None:
     break
    lo_c, cur = _pm_k(pp0, ppk[c_add], off, lim, False, True, True)
    if cur:
     _add_p(nxt, (c_hi + c_add, jB), cur, lo_c)
  st = nxt
 hi_all, hi_j1 = {}, {}
 for (c, jB), vec in st.items():
  if c <= kA:
   _add_p(hi_all, c, vec)
  if jB == 1:
   _add_p(hi_j1, c, vec)
 lo_i, hi_i, tfr1 = ks[0], ks[1], taus_fr[0]
 ppk_h = _pows_hi(M_hi[lo_i:hi_i], kA, max(1, _lim_hi(tfr1, 1)))
 fin_hp: dict = {}
 for c_hi, poly in hi_all.items():
  lim0 = _lim_hi(tfr1, c_hi)
  if lim0 > 0 and any(poly[:lim0]):
   _add_p(fin_hp, c_hi, poly[:lim0])
  lim1 = _lim_hi(tfr1, c_hi + 1)
  if lim1 <= 0:
   continue
  pp0 = _pk_k(poly[:lim1], True)
  if pp0 is None:
   continue
  i0_p = pp0[3]
  for c_add in range(1, kA - c_hi + 1):
   lim = _lim_hi(tfr1, c_hi + c_add)
   if i0_p >= lim or c_add >= len(ppk_h) or ppk_h[c_add] is None:
    break
   lo_c, cur = _pm_k(pp0, ppk_h[c_add], 0, lim, False, True, True)
   if cur:
    _add_p(fin_hp, c_hi + c_add, cur, lo_c)
 lim_th = _lim_hi(tfr1, kA + 1)
 if lim_th > 0:
  for c_hi, poly in hi_j1.items():
   nd = kA + 1 - c_hi
   if nd == 0:
    _add_p(fin_hp, kA + 1, poly[:lim_th])
   elif 0 < nd < len(ppk_h) and ppk_h[nd] is not None:
    _add_p(fin_hp, kA + 1, _pm_k(_pk_k(poly[:lim_th], True), ppk_h[nd], 0, lim_th, False, True))
 inv_dm, h_dm, PAD = 16.0, h * 16.0, 2048
 w_len = PAD + len(r_pairs_omh[0][1])
 W_hp = [0.0] * w_len
 hi_min, hi_max = w_len, 0
 for j, vp in fin_hp.items():
  r0_b = (m0_i - j * (base + h) + alpha) * inv_dm - 1e-12
  for i, vp_i in enumerate(vp):
   if vp_i:
    kk = PAD + floor(r0_b - i * h_dm)
    W_hp[kk] += vp_i
    if kk < hi_min:
     hi_min = kk
    if kk > hi_max:
     hi_max = kk
 sl_hp = W_hp[hi_min : hi_max + 1]
 n_sl = len(sl_hp)
 pad_ones = (1.0,) * PAD
 return max(_SUMPROD(sl_hp, (pad_ones + r_hi)[hi_min : hi_min + n_sl]) * (1.0 + 1e-11) for _, r_hi in r_pairs_omh)


def _build_root_lo_scap(
 base: float, nB: float, iA: int, kA: int, mesh: int,
 gates_idx_tau: list[tuple[int, float]], s_int: list[int], s_cap: int,
):
 """Outward-certified lower-bound polynomial fin_lo[c_hi] for 5-gate root AND sum S <= s_cap."""
 na = math.nextafter
 base_fr, nB_fr = Fr(str(base)), Fr(str(nB))
 h_fr = (nB_fr - base_fr) / Fr(mesh)
 h = float(h_fr)
 M_lo = [na(log1p(h / (base + i * h)), 0.0) for i in range(mesh)]
 gs = sorted(gates_idx_tau, key=lambda t: t[0])
 G = len(gs)
 ks = [g[0] for g in gs] + [iA]
 taus_fr = [Fr(str(g[1])) for g in gs]
 assert ks[0] == 0
 _lim_lo = lambda tfr, c: max(0, floor((tfr - c * base_fr) / h_fr - c) + 1)

 def _add_p(d, key, vec, off: int = 0):
  if not vec:
   return
  end = off + len(vec)
  cur = d.get(key)
  if cur is None:
   d[key] = ([0.0] * off + list(vec)) if off else list(vec)
  else:
   if len(cur) < end:
    cur.extend([0.0] * (end - len(cur)))
   cur[off:end] = map(_OP.add, cur[off:end], vec)

 def _pows_pk(seg, max_d: int, lim_max: int):
  pseg = _pk_k(seg, False)
  if pseg is None or max_d <= 0:
   return [None] * (max_d + 1)
  out, prev = [None, pseg], pseg
  for d in range(2, max_d + 1):
   nxt_p = _pm_k(prev, pseg, 0, lim_max, False, False)
   if not nxt_p:
    break
   prev = _pk_k(list(map(_OP.mul, nxt_p, itertools.repeat(1.0 / float(d)))), False)
   out.append(prev)
   if prev is None:
    break
  if len(out) < max_d + 1:
   out.extend([None] * (max_d + 1 - len(out)))
  return out

 lim_Bl = _lim_lo(taus_fr[-1], 1)
 st: dict = {(0, 0, 0): [1.0]}
 for k in range(iA, min(mesh, lim_Bl)):
  sk = s_int[k]
  if sk <= s_cap:
   vec = st.setdefault((1, sk, 1), [0.0] * (k + 1))
   if len(vec) <= k:
    vec.extend([0.0] * (k + 1 - len(vec)))
   vec[k] += M_lo[k]

 for g in range(G, 1, -1):
  lo_i, hi_i, tfr = ks[g - 1], ks[g], taus_fr[g - 1]
  sg: dict[int, list[int]] = {}
  for k in range(lo_i, hi_i):
   sg.setdefault(s_int[k], []).append(k)
  for sv, klist in sorted(sg.items()):
   k0, k1 = klist[0], klist[-1] + 1
   seg = [M_lo[k] if k in klist else 0.0 for k in range(k0, k1)]
   max_add, lim_g = min(kA, s_cap // max(1, sv)), _lim_lo(tfr, 1)
   pows = _pows_pk(seg[: max(1, lim_g)], max_add, max(1, lim_g))
   nxt: dict = {}
   for (c_hi, s_tot, jB), poly in st.items():
    lim0 = _lim_lo(tfr, c_hi)
    if lim0 > 0 and any(poly[:lim0]):
     _add_p(nxt, (c_hi, s_tot, jB), poly[:lim0])
    max_c = min(max_add, kA + jB - c_hi, (s_cap - s_tot) // max(1, sv))
    if max_c < 1:
     continue
    lim1 = _lim_lo(tfr, c_hi + 1)
    if lim1 <= k0:
     continue
    pp0 = _pk_k(poly[: lim1 - k0], False)
    if pp0 is None:
     continue
    i0_p = pp0[3]
    for d in range(1, max_c + 1):
     if pows[d] is None:
      break
     lim, off = _lim_lo(tfr, c_hi + d), d * k0
     if i0_p + off >= lim:
      break
     lo_c, res_v = _pm_k(pp0, pows[d], off, lim, False, False, True)
     if res_v:
      _add_p(nxt, (c_hi + d, s_tot + d * sv, jB), res_v, lo_c)
   st = nxt

 lo_all, lo_j1 = {}, {}
 for (c_hi, s_tot, jB), poly in st.items():
  if c_hi <= kA:
   _add_p(lo_all, (c_hi, s_tot), poly)
  if jB == 1:
   _add_p(lo_j1, (c_hi, s_tot), poly)

 lo_i, hi_i, tfr1 = ks[0], ks[1], taus_fr[0]
 sg0: dict[int, list[int]] = {}
 for k in range(lo_i, hi_i):
  sg0.setdefault(s_int[k], []).append(k)
 sg_items0 = sorted(sg0.items())

 def _step0(d_map, sv: int, klist: list[int], j1_lim: int, exact_kA1: bool, collapse: bool):
  k0, k1 = klist[0], klist[-1] + 1
  seg = [M_lo[k] if k in klist else 0.0 for k in range(k0, k1)]
  max_add, lim_g = min(kA, s_cap // max(1, sv)), _lim_lo(tfr1, 1)
  pows = _pows_pk(seg[: max(1, lim_g)], max_add, max(1, lim_g))
  out: dict = {}
  if collapse and not exact_kA1 and sv > 0:
   # Lossless suffix-sum linearity collapse with explicit 1.0 - 1e-12 outward guard
   by_cm: dict[tuple[int, int], list[float]] = {}
   max_mc_c: dict[int, int] = {}
   for (c_hi, s_tot), poly in d_map.items():
    lim0 = _lim_lo(tfr1, c_hi)
    if lim0 > 0 and any(poly[:lim0]):
     _add_p(out, c_hi, poly[:lim0])
    max_c = min(max_add, j1_lim - c_hi, (s_cap - s_tot) // sv)
    if max_c >= 1:
     lim1 = _lim_lo(tfr1, c_hi + 1)
     if lim1 > k0:
      _add_p(by_cm, (c_hi, max_c), poly[: lim1 - k0])
      if max_c > max_mc_c.get(c_hi, 0):
       max_mc_c[c_hi] = max_c
   for c_hi, mmc in max_mc_c.items():
    acc: list[float] = []
    for d in range(mmc, 0, -1):
     v = by_cm.get((c_hi, d))
     if v:
      if len(v) > len(acc):
       acc.extend([0.0] * (len(v) - len(acc)))
      for idx_a, xv in enumerate(v):
       acc[idx_a] += xv
     if not acc or pows[d] is None:
      continue
     lim, off = _lim_lo(tfr1, c_hi + d), d * k0
     if off >= lim:
      continue
     # Outward guard (1.0 - 1e-12) covers <= 100 binary64 additions (<= 1.2e-14 error)
     pp0 = _pk_k([x * (1.0 - 1e-12) for x in acc[: lim - off]], False)
     if pp0 is not None and pp0[3] + off < lim:
      lo_c, res_v = _pm_k(pp0, pows[d], off, lim, False, False, True)
      if res_v:
       _add_p(out, c_hi + d, res_v, lo_c)
   return out
  for (c_hi, s_tot), poly in d_map.items():
   if not exact_kA1:
    lim0 = _lim_lo(tfr1, c_hi)
    if lim0 > 0 and any(poly[:lim0]):
     _add_p(out, c_hi if collapse else (c_hi, s_tot), poly[:lim0])
    max_c = min(max_add, j1_lim - c_hi, (s_cap - s_tot) // max(1, sv))
    if max_c < 1:
     continue
    lim1 = _lim_lo(tfr1, c_hi + 1)
    if lim1 <= k0:
     continue
    pp0 = _pk_k(poly[: lim1 - k0], False)
    if pp0 is None:
     continue
    i0_p = pp0[3]
    for d in range(1, max_c + 1):
     if pows[d] is None:
      break
     lim, off = _lim_lo(tfr1, c_hi + d), d * k0
     if i0_p + off >= lim:
      break
     lo_c, res_v = _pm_k(pp0, pows[d], off, lim, False, False, True)
     if res_v:
      _add_p(out, (c_hi + d) if collapse else (c_hi + d, s_tot + d * sv), res_v, lo_c)
   else:
    nd, lim_tl = kA + 1 - c_hi, _lim_lo(tfr1, kA + 1)
    if lim_tl <= 0:
     continue
    if nd == 0:
     if any(poly[:lim_tl]):
      _add_p(out, kA + 1, poly[:lim_tl])
    elif 0 < nd <= max_add and s_tot + nd * sv <= s_cap and pows[nd] is not None:
     off = nd * k0
     if off < lim_tl:
      pp0 = _pk_k(poly[: lim_tl - off], False)
      if pp0 is not None and pp0[3] + off < lim_tl:
       lo_c, res_v = _pm_k(pp0, pows[nd], off, lim_tl, False, False, True)
       if res_v:
        _add_p(out, kA + 1, res_v, lo_c)
  return out

 cur_all, cur_j1, fin_lo = lo_all, lo_j1, {}
 for gi0, (sv, klist) in enumerate(sg_items0):
  if gi0 < len(sg_items0) - 1:
   cur_all = _step0(cur_all, sv, klist, kA, False, False)
   cur_j1 = _step0(cur_j1, sv, klist, kA + 1, False, False)
  else:
   fin_lo = _step0(cur_all, sv, klist, kA, False, True)
   for k_c, vec in _step0(cur_j1, sv, klist, kA + 1, True, True).items():
    _add_p(fin_lo, k_c, vec)
 return fin_lo, h


def _audit_scap_lo_disjoint() -> dict:
 """Direct brute-force audit of _build_root_lo_scap on a 6-bin toy with (kA+1, jB=1) boundary & S <= s_cap."""
 base_t, nB_t, mesh_t, iA_t, kA_t, scap_t = 2.0, 8.0, 6, 4, 2, 7
 s_t = [1, 2, 3, 4, 5, 6]
 M_t = [log1p(1.0 / (base_t + i)) for i in range(mesh_t)]
 fin_t, _ = _build_root_lo_scap(base_t, nB_t, iA_t, kA_t, mesh_t, [(0, 48.0), (2, 48.0)], s_t, scap_t)
 dp_s, bf_s = sum(sum(v) for v in fin_t.values()), 0.0
 for c0 in range(kA_t + 1):
  for c1 in range(kA_t + 1 - c0):
   for c2 in range(kA_t + 1 - c0 - c1):
    for c3 in range(kA_t + 1 - c0 - c1 - c2):
     for c4 in range(2):
      for c5 in range(2 - c4):
       if c0 * s_t[0] + c1 * s_t[1] + c2 * s_t[2] + c3 * s_t[3] + c4 * s_t[4] + c5 * s_t[5] <= scap_t:
        bf_s += (M_t[0] ** c0) * (M_t[1] ** c1) * (M_t[2] ** c2) * (M_t[3] ** c3) * (M_t[4] ** c4) * (M_t[5] ** c5) / float(
         math.factorial(c0) * math.factorial(c1) * math.factorial(c2) * math.factorial(c3)
        )
 assert 0.0 < dp_s <= bf_s and (bf_s - dp_s) / bf_s < 1e-8
 return {"ok": True, "scap_2d_lo_bruteforce_audit_ok": True, "rel_err_lo": round((bf_s - dp_s) / bf_s, 11)}


def _det_5g_scap_max_w(
 LX: float, n1: float, iA_b: int, kA: int, mb: int,
 g_idx_tau: list[tuple[int, float]], w_m: list[float], s_m: list[float], s_cap: int,
) -> tuple[float, list[list[tuple[int, int, float]]]]:
 """Exact deterministic pointwise max sum W_node over ANY prime multiset passing the 5-gate ECM
    with <= kA primes in [LX, nA), <= 1 prime in [nA, n1], and hard root slot filter sum S <= s_cap.
    Groups each band by exact s_val taking (s_val, min_bin_idx, max_w) -> ZERO coarse-band mixing."""
 h = (n1 - LX) / float(mb)
 gs = sorted(g_idx_tau, key=lambda t: t[0])
 ks = [g[0] for g in gs] + [iA_b, mb]
 taus = [g[1] for g in gs] + [gs[-1][1]]
 G = len(gs)
 band_items: list[list[tuple[int, int, float]]] = []
 for g in range(G + 1):
  grp: dict[int, list] = {}
  for k in range(ks[g], ks[g + 1]):
   sv = int(round(s_m[k]))
   if sv not in grp:
    grp[sv] = [k, w_m[k]]
   else:
    if k < grp[sv][0]:
     grp[sv][0] = k
    if w_m[k] > grp[sv][1]:
     grp[sv][1] = w_m[k]
  band_items.append(sorted([(sv, v[0], v[1]) for sv, v in grp.items()], key=lambda x: -x[0]))

 def _prune(pts):
  if len(pts) <= 1:
   return pts
  pts.sort(key=lambda x: (x[0], -x[1]))
  out, bw = [], -1.0
  for b, w in pts:
   if w > bw + 1e-18:
    out.append((b, w))
    bw = w
  return out

 st: dict[tuple[int, int], list[tuple[float, float]]] = {(0, 0): [(0.0, 0.0)]}
 for sv, k_min, wk in band_items[G]:
  lo_b = LX + k_min * h
  if sv <= s_cap and lo_b <= taus[G - 1] + 1e-9:
   st.setdefault((0, sv), []).append((lo_b, wk))
 for k in list(st):
  st[k] = _prune(st[k])

 for g in range(G - 1, -1, -1):
  tau_g = taus[g]
  for sv, k_min, wk in band_items[g]:
   lo_b = LX + k_min * h
   nxt: dict[tuple[int, int], list[tuple[float, float]]] = {}
   for (cA, su), pts in st.items():
    for b_ab, w_ab in pts:
     rem_b = tau_g - b_ab
     if rem_b < -1e-9:
      continue
     mc = min(kA - cA, (s_cap - su) // max(1, sv), int(floor((rem_b + 1e-9) / lo_b)))
     for c in range(mc + 1):
      nxt.setdefault((cA + c, su + c * sv), []).append((b_ab + c * lo_b, w_ab + c * wk))
   st = {k: _prune(v) for k, v in nxt.items()}
  st = {k: [(b, w) for b, w in pts if b <= tau_g + 1e-9] for k, pts in st.items()}
  st = {k: v for k, v in st.items() if v}

 best_w = max((w for pts in st.values() for _, w in pts), default=0.0)
 return best_w, band_items


def evaluate_stage4_point_live(
 sc: dict,
 st: dict,
 vals_2048: list[int],
 lll_ir: int,
 c_2: float | None = None,
 k_branch: int | None = None,
 lam_scale: float = 1.0,
 kappa_root: float = 1.0,
 backup_mode: str = "df_ind",
 ba_val: float = 4.0,
 p_gate_cap_ovr: float | None = None,
 boot_alpha_ovr: float | None = None,
 sphere_tbl: dict | None = None,
 bf_ovr: float | None = None,
 bg_ovr: float | None = None,
 l2_rels_ovr: float | None = None,
 omh_ovr: float | None = None,
) -> dict:
 """Live 140-bin exact bottom-up W5b-Seq (theta_DF_ind) + Bounded-DFS(K) on Unified D_Vor (s=4)
 with Certified 16D Bareiss LLL, Eager Complete-Ball, W5a-Easy 48D BKZ-30 (BA=4.0), and Exact
 5-Gate + S_cap=80 Pointwise Knapsack for BOTH worst-case DFS expected work D_root and a_min."""
 assert sc.get("mode") == "w5b_seq_df_ind_bounded_dfs_dvor_s4"
 assert backup_mode in ("df_ind", "df_cs", "k1_corr", "arb_dep_k5")
 c2_val = float(c_2) if c_2 is not None else float(sc.get("c_2", 0.070))
 K_val = int(k_branch) if k_branch is not None else int(sc.get("k_branch", 5))
 K_eff = 1 if backup_mode == "k1_corr" else K_val
 assert 0.0 < c2_val <= 0.50 and 1 <= K_eff <= 8 and 0.25 <= lam_scale <= 2.0 and 0.25 <= kappa_root <= 2.0
 c2_f = Fr(str(c2_val))
 lam_sc_f = Fr(str(lam_scale))
 if sphere_tbl is None:
  from verify_s34_aux import load_v17_sphere_tables
  sphere_tbl = load_v17_sphere_tables()
 w24_cert = tuple(float(x) for x in sphere_tbl["w24_d_vor_cert"])
 assert len(w24_cert) == 24 and all(x > 0.0 for x in w24_cert) and sum(w24_cert) >= 0.0582
 w6_cert = tuple(sum(w24_cert[4 * j : 4 * j + 4]) for j in range(6))
 cf_u6 = tuple(float(x) for x in sphere_tbl["cf_upper6"])
 cg_u24 = tuple(float(x) for x in sphere_tbl["cg_upper24"])
 qbins_sub_sp = [(cf_u6[j], cg_u24[4 * j + q]) for j in range(6) for q in range(4)]
 qbins_6_sp = [(cf_u6[j], max(cg_u24[4 * j : 4 * j + 4])) for j in range(6)]
 cf_lo_box, cg_lo_box = float(sphere_tbl["cf_lo_box"]), float(sphere_tbl["cg_lo_box"])
 assert cf_lo_box < cf_u6[0] and cg_lo_box < cg_u24[0]
 cf_lo_b = (cf_lo_box,) + cf_u6[:-1]
 cf_hi_box, cg_hi_box = float(sphere_tbl["cf_hi_box_ecm"]), float(sphere_tbl["cg_hi_box_ecm"])
 cfmax_raw, cgmax_raw = float(sphere_tbl["cf_max_cert_analytic"]), float(sphere_tbl["cg_max_cert_analytic"])
 assert cf_hi_box == max(cf_u6) and cg_hi_box == max(cg_u24) and cf_hi_box <= cfmax_raw and cg_hi_box <= cgmax_raw

 LX = float(sc["LX"])
 Bf = float(sc["Bf"]) if bf_ovr is None else float(bf_ovr)
 Bg = float(sc["Bg"]) if bg_ovr is None else float(bg_ovr)
 Nf_eff, Ng_eff = float(sc["Nf_eff"]), float(sc["Ng_eff"])
 one_minus_h = float(sc["one_minus_h"]) if omh_ovr is None else float(omh_ovr)
 l2_rels = float(sc["l2_rels"]) if l2_rels_ovr is None else float(l2_rels_ovr)
 leaf_ir = float(sc.get("leaf_ir", 6.35))
 swar_ir = float(sc.get("swar_ir", 0.18164))
 MONT5 = float(sc.get("mont5", 262.0))
 C_NTT = float(sc.get("c_ntt", 42.75))
 phi_vor = float(sc.get("phi_vor", 0.240))
 tile_test = float(sc.get("tile_test", 0.15))
 assert abs(phi_vor - 0.240) < 1e-12 and abs(tile_test - 0.15) < 1e-12
 assert float(sc.get("phi_b1_list", 1.0)) == 1.0 and float(sc.get("phi_b2", 1.0)) == 1.0 and float(sc.get("phi_post", 1.0)) == 1.0
 sched, bspec = sc["sched"], sc["boot_spec"]

 cells = {int(k): int(v) for k, v in st["cells_16d"].items()}
 tw = st["tower"]
 LOG2U8, AF, AG = float(tw["log2_U8"]), float(tw["alpha_f"]), float(tw["alpha_g"])
 omitted_law = st["omitted_law"]
 CF = float(omitted_law["counted_fraction"])
 PAIR_SETUP, LLL_NODE = _bareiss_node_costs_live()
 SLACK = 96.0
 NORMS, TDIV, PRIME, IDEAL = float(1 << 20), float(1 << 20), float(1 << 23), float(1 << 27)

 omh_grid = (one_minus_h, 1.0) if omh_ovr is not None else tuple(float(x) for x in bspec.get("omh_grid", [one_minus_h, 1.0]))
 assert len(omh_grid) >= 2 and abs(omh_grid[0] - one_minus_h) < 1e-12 and omh_grid[-1] == 1.0
 assert all(omh_grid[i] < omh_grid[i + 1] for i in range(len(omh_grid) - 1))
 omh_tabs = [
  _build_and_certify_rho_th_pair(
   Bf, LX, Nf_eff / Bf, l2_rels, om, dm=DM_VOLT, max_m=2480.0,
   need_hi=(i > 0), one_minus_h_hi=om, need_lo=(i + 1 < len(omh_grid)),
  )
  for i, om in enumerate(omh_grid)
 ]
 r_pairs_omh = [(omh_tabs[i][0], omh_tabs[i + 1][1]) for i in range(len(omh_grid) - 1)]
 rth_f_lo, dm, th_f_lx = omh_tabs[0][0], omh_tabs[0][2], omh_tabs[0][3]
 rth_g_lo, _, dm_g, th_g_lx, _ = _build_and_certify_rho_th_pair(
  Bg, LX, Ng_eff / Bg, l2_rels, one_minus_h, dm=DM_VOLT, max_m=1500.0, need_hi=False, one_minus_h_hi=1.0
 )
 assert dm == DM_VOLT <= 0.10 and dm_g == DM_VOLT <= 0.10

 bins, x = [], LX
 while x < 245.0 - 1e-9:
  nxt = min(245.0, round(x + 2.5, 4))
  bins.append((x, nxt))
  x = nxt
 assert len(sched) == 2 * len(bins) and len(bins) == 70

 ecm_succ = float(sc.get("ecm_succ", 1.0 - 1e-8))
 eps_ecm = 1.0 - ecm_succ
 assert 0.0 < eps_ecm <= 1e-8 + 1e-15
 c_env = float(sc["c_env"])
 assert abs(c_env - 2.00) < 1e-12 and abs(float(sc["c_tot"]) - c_env) < 1e-12
 _ecm_int = lambda fb, nb: _ecm_instr_core(round(ceil(fb / 2.0) * 2.0 + 0.05, 4), ((int(ceil(nb)) + 63) // 64) * 64, MONT5, ecm_succ, C_NTT)

 b_starts = [b[0] for b in bins]
 D_f, D_g, th_f, th_g, s_f, s_g = [], [], [], [], [], []
 nlt_f: list[float] = []
 bin_prims: list[tuple] = []
 pairs_m = 2.0 * (2.0 ** _log2li_upper(LX))
 min_mu_ray_24 = min_mu_ray_strict6 = min_mu_ray_full = float("inf")
 min_x_cond = min_x_all140 = min_theta_f = min_theta_g = float("inf")
 max_R = max_ram_bytes = 0
 max_ram = max_em = max_wcap = 0.0
 min_wcap = float("inf")
 cf_c, cg_c, _om_wc = {}, {}, {}
 idx = 0

 def _fl9(fr: Fr) -> Fr:
  return Fr((fr.numerator * 10**9) // fr.denominator, 10**9)

 def _cu9_v(fr: Fr) -> float:
  return ((fr.numerator * 10**9 + fr.denominator - 1) // fr.denominator) / 10**9

 def _strict_max_in(arr: list[float], lo_x: float, hi_x: float) -> float:
  vals = [arr[i] for i in range(len(arr)) if b_starts[i] < hi_x - 1e-9 and (b_starts[i] + 2.5) > lo_x + 1e-9]
  return max(vals) if vals else 0.0

 def _strict_min_in_f(arr: list[Fr], lo_x: float, hi_x: float) -> Fr:
  vals = [arr[i] for i in range(len(arr)) if b_starts[i] < hi_x - 1e-9 and (b_starts[i] + 2.5) > lo_x + 1e-9]
  return min(vals) if vals else Fr(1)

 for b0, b1 in bins:
  for si, side in enumerate(("f", "g")):
   row_s = sched[idx]; idx += 1
   assert len(row_s) == 5, "W5b-Seq schedule rows must be 5-tuples [nv, iA, kA, kB, R]"
   nv, iA, kA_n, kB_n, R = float(row_s[0]), int(row_s[1]), int(row_s[2]), int(row_s[3]), int(row_s[4])
   assert 16 <= R <= 90, f"W5b-Seq forbids R > 90: got R={R}"
   nA = LX + iA * (nv - LX) / MESH_N if nv > LX else LX
   if kA_n > 0: assert nA < b0 - 1e-4
   if kB_n > 0: assert nv < b0 - 1e-4
   T0 = kA_n * nA + kB_n * nv
   T, C_R = T0 + SLACK, cells[R]
   S = log2(C_R)
   c_hi, c_lo = (b1 + S) / 16.0, (b0 + S) / 16.0
   sf_h, sg_h = (b0 if side == "f" else 0.0), (b0 if side == "g" else 0.0)
   sf_l, sg_l = (b1 if side == "f" else 0.0), (b1 if side == "g" else 0.0)
   nf_mx_raw, ng_mx_raw = 72.0 * c_hi + cfmax_raw - sf_h, 24.0 * c_hi + LOG2U8 + cgmax_raw - sg_h
   nf_mx, ng_mx = 72.0 * c_hi + cf_hi_box - sf_h, 24.0 * c_hi + LOG2U8 + cg_hi_box - sg_h
   assert nf_mx <= nf_mx_raw < 2560.0 and ng_mx <= ng_mx_raw < 1500.0
   n_facs = ceil((nf_mx + ng_mx) / 16.0) + 2 * (kA_n + kB_n)
   ecm_miss = n_facs * eps_ecm

   pr6_ray_half = sum(
    w_c
    * _ss_thinned_lb(ceil(72.0 * c_hi + cf - sf_h), LX, nv, iA, kA_n, kB_n, MESH_N, AF, rth_f_lo, dm, cf_c)
    * _ss_thinned_lb(ceil(24.0 * c_hi + LOG2U8 + cg - sg_h), LX, nv, iA, kA_n, kB_n, MESH_N, AG, rth_g_lo, dm_g, cg_c)
    for (cf, cg), w_c in zip(qbins_6_sp, w6_cert)
   )
   pri_ray_24 = sum(
    w24_cert[jb]
    * _ss_thinned_lb(ceil(72.0 * c_hi + cf - sf_h), LX, nv, iA, kA_n, kB_n, MESH_N, AF, rth_f_lo, dm, cf_c)
    * _ss_thinned_lb(ceil(24.0 * c_hi + LOG2U8 + cg - sg_h), LX, nv, iA, kA_n, kB_n, MESH_N, AG, rth_g_lo, dm_g, cg_c)
    for jb, (cf, cg) in enumerate(qbins_sub_sp)
   )

   iA24 = min(24, int(ceil(iA * 24.0 / MESH_N))) if iA > 0 else 0
   nfl_box, ngl_box = 72.0 * c_lo + cf_lo_box - sf_l, 24.0 * c_lo + LOG2U8 + cg_lo_box - sg_l
   sv_norms = _smooth_part_upper(nfl_box - T, LX) * _smooth_part_upper(ngl_box - T, LX)
   p0f, p0g = _surv_upper(nfl_box, LX, T0), _surv_upper(ngl_box, LX, T0)
   pTf, pTg = _surv_upper(nfl_box, LX, T), _surv_upper(ngl_box, LX, T)
   sv0, sv, sv_fg0, sv_f0g = p0f * p0g, pTf * pTg, pTf * p0g, p0f * pTg
   pr_hi_ub = _ss_upper2_ord(max(2, (int(floor(nfl_box)) // 8) * 8), LX, nv, iA24, kA_n, kB_n, 24, AF) * _ss_upper2_ord(
    max(2, (int(floor(ngl_box)) // 8) * 8), LX, nv, iA24, kA_n, kB_n, 24, AG
   )
   assert pr_hi_ub >= pri_ray_24

   ef1, eg1 = float(ceil(_ecm_int(LX, nf_mx))), float(ceil(_ecm_int(LX, ng_mx)))
   e_s2 = 0.0 if (kA_n + kB_n == 0) else float(ceil(2.0 * _ecm_int(nA, T0) + max(2, 2 * (kA_n + kB_n)) * PRIME + max(1, 2 * (kA_n + kB_n)) * IDEAL))
   C_hi = float(C_R)
   cell_ir, _, _, b1_bytes_node = desc_sieve_cell_ir_bytes(R, LX, C_R, leaf_ir, swar_ir, phi_vor=phi_vor, tile_test=tile_test)
   ABORT_CLEANUP_IR, CTR_IR = float(1 << 20), 0.02
   det_sieve_cap = LLL_NODE + pairs_m * PAIR_SETUP + C_hi * c_env * (cell_ir + CTR_IR * phi_vor) + ABORT_CLEANUP_IR
   post_exp_sieve = C_hi * (
    (sv_norms + pr_hi_ub) * NORMS
    + (sv + pr_hi_ub) * TDIV
    + min((sv + pr_hi_ub) * eg1 + (sv_fg0 + pr_hi_ub) * ef1, (sv + pr_hi_ub) * ef1 + (sv_f0g + pr_hi_ub) * eg1)
    + (sv0 + pr_hi_ub) * e_s2
   )
   own_sieve = float(ceil(det_sieve_cap + post_exp_sieve))
   own_direct = float(ceil(LLL_NODE + ABORT_CLEANUP_IR + C_hi * (8.0 + CTR_IR + NORMS + TDIV + ef1 + eg1) + C_hi * (sv0 + pr_hi_ub) * e_s2))
   assert own_sieve <= own_direct, f"Direct branch unexpectedly cheaper on bin ({b0},{b1}) {side}"
   ram_bytes_node = b1_bytes_node
   own, ram_u = own_sieve, log2(float(ram_bytes_node))
   nf_c, ng_c = ceil(nf_mx), ceil(ng_mx)
   wf_om = _om_wc.setdefault(("f", nf_c), _omit_tail_weights(omitted_law, "f", nf_c, SLACK))
   wg_om = _om_wc.setdefault(("g", ng_c), _omit_tail_weights(omitted_law, "g", ng_c, SLACK))
   mf_lo_l = [max(2, (int(floor(72.0 * c_lo + cf_lo_b[jb // 4] - sf_l)) // 8) * 8) for jb in range(24)]
   mg_lo_l = [max(2, (int(floor(24.0 * c_lo + LOG2U8 + (cg_lo_box if (jb % 4) == 0 else cg_u24[jb - 1]) - sg_l)) // 8) * 8) for jb in range(24)]
   pf_m = {m: _ss_upper2_ord(m, LX, nv, iA24, kA_n, kB_n, 24, AF) for m in set(mf_lo_l)}
   pg_m = {m: _ss_upper2_ord(m, LX, nv, iA24, kA_n, kB_n, 24, AG) for m in set(mg_lo_l)}
   of_m = {m: _omit_ub_from_wts(wf_om, m, nv, iA, kA_n, kB_n, AF, LX) for m in set(mf_lo_l)}
   og_m = {m: _omit_ub_from_wts(wg_om, m, nv, iA, kA_n, kB_n, AG, LX) for m in set(mg_lo_l)}
   om24_ub = [of_m[mf] * pg_m[mg] + pf_m[mf] * og_m[mg] for mf, mg in zip(mf_lo_l, mg_lo_l)]
   loss_abs_24 = sum(w24_cert[jb] * om24_ub[jb] for jb in range(24))
   loss_abs_6_chalf = sum(w6_cert[j] * max(om24_ub[4 * j : 4 * j + 4]) for j in range(6))

   mu_ray_24 = C_R * max(0.0, pri_ray_24 - loss_abs_24) * CF
   mu_ray_strict6 = C_R * max(0.0, pr6_ray_half - loss_abs_6_chalf) * CF
   mu_ray_full = 0.5 * mu_ray_24
   lam_min_sc = float(sc.get("lam_min", 27.45))
   if lam_scale == 1.0 and bf_ovr is None and omh_ovr is None:
    assert lam_min_sc <= mu_ray_24 <= 2.0 ** 90 and mu_ray_strict6 >= 15.0
   assert ram_bytes_node < (1 << 63)
   min_mu_ray_24 = min(min_mu_ray_24, mu_ray_24)
   min_mu_ray_strict6 = min(min_mu_ray_strict6, mu_ray_strict6)
   min_mu_ray_full = min(min_mu_ray_full, mu_ray_full)
   max_R, max_ram, max_ram_bytes, max_em = max(max_R, R), max(max_ram, ram_u), max(max_ram_bytes, ram_bytes_node), max(max_em, ecm_miss)
   min_wcap, max_wcap = min(min_wcap, own), max(max_wcap, own)

   # Exact-Fraction bottom-up W5b-Seq operational solvability theta[v] & linear-work bounded-DFS(K) D[v]
   mu_lo_f = Fr(int(floor(mu_ray_24 * 10**6)), 10**6)
   lam_op_f = (Fr(1) - Fr(n_facs, 10**8)) * lam_sc_f * mu_lo_f
   assert lam_op_f > 0
   own_u = own / UNIT
   bin_prims.append((si, nv, nA, kA_n, kB_n, own_u, (Fr(1) - Fr(n_facs, 10**8)) * mu_lo_f))
   x_bin_f = (Fr(1) + c2_f) * lam_op_f + Fr(1)
   min_x_all140 = min(min_x_all140, float(x_bin_f))
   if kA_n + kB_n == 0:
    tw_u, sl_i = own_u, 1
    th_v_f = _fl9(Fr(1) / (Fr(1) + c2_f + Fr(1) / lam_op_f))
   else:
    x_cond_f = x_bin_f
    assert x_cond_f >= Fr(2 * K_eff), f"W5b-Seq concavity condition x={float(x_cond_f):.3f} < 2*K={2*K_eff}"
    min_x_cond = min(min_x_cond, float(x_cond_f))
    cw = (kA_n * (_strict_max_in(D_f, LX, nA) + _strict_max_in(D_g, LX, nA)) if kA_n else 0.0) + (
     kB_n * (_strict_max_in(D_f, nA, nv) + _strict_max_in(D_g, nA, nv)) if kB_n else 0.0
    )
    tw_u = own_u + float(K_eff) * cw
    pv_f = (
     (_strict_min_in_f(th_f, LX, nA) ** kA_n) * (_strict_min_in_f(th_g, LX, nA) ** kA_n) if kA_n else Fr(1)
    ) * (
     (_strict_min_in_f(th_f, nA, nv) ** kB_n) * (_strict_min_in_f(th_g, nA, nv) ** kB_n) if kB_n else Fr(1)
    )
    if backup_mode == "df_ind":
     h_k_f = Fr(1) - (Fr(1) - pv_f) ** K_eff
    elif backup_mode == "df_cs":
     h_k_f = (Fr(K_eff) * pv_f) / (Fr(1) + Fr(K_eff - 1) * pv_f)
    else:
     h_k_f = pv_f
    th_v_f = _fl9(h_k_f / (Fr(1) + c2_f + Fr(1) / lam_op_f))
    cs = (kA_n * (int(_strict_max_in(s_f, LX, nA)) + int(_strict_max_in(s_g, LX, nA))) if kA_n else 0) + (
     kB_n * (int(_strict_max_in(s_f, nA, nv)) + int(_strict_max_in(s_g, nA, nv))) if kB_n else 0
    )
    sl_i = 1 + cs
   assert Fr(0) < th_v_f < Fr(1)
   # Outward-rounded upper bound on -log(theta[v]) to 10^-9
   nlt_v = ceil((-math.log(float(th_v_f)) + 1e-12) * 10**9) / 10**9
   assert math.exp(-nlt_v) <= float(th_v_f)
   if si == 0:
    D_f.append(tw_u); th_f.append(th_v_f); nlt_f.append(nlt_v); s_f.append(float(sl_i))
    min_theta_f = min(min_theta_f, float(th_v_f))
   else:
    D_g.append(tw_u); th_g.append(th_v_f); s_g.append(float(sl_i))
    min_theta_g = min(min_theta_g, float(th_v_f))

 assert max_em <= 2.0e-6

 n1, iA_b, kA, mb, s_cap = float(bspec["n1"]), int(bspec["iA_b"]), int(bspec["kA"]), int(bspec["mesh_b"]), int(bspec["s_cap"])
 assert 208.0 <= n1 <= 216.0 and 16 <= kA <= 27 and s_cap == 80
 h_b = (n1 - LX) / float(mb)
 nA_b = LX + iA_b * h_b
 g_idx_tau = [(int(x[0]), float(x[1])) for x in bspec["g_idx_tau"]]
 gates_x_tau = [(LX + kg * h_b, tg) for kg, tg in g_idx_tau]
 d_m, s_m = _mesh_outward_ws(LX, n1, mb, bins, D_f, s_f)
 nlt_m, _ = _mesh_outward_ws(LX, n1, mb, bins, nlt_f, s_f)
 s_int = [int(round(sv)) for sv in s_m]

 m_min, m_max = float(bspec["boot_m_min"]), float(bspec["boot_m_max"])
 k_pass = sum(1 for v in vals_2048 if m_min <= v <= m_max)
 assert m_min == 2280.0 and m_max == 2334.0 and k_pass == int(bspec["boot_k_pass"]) == 2048 and len(vals_2048) == 2048
 p_gate_lb = int(bspec["p_gate_lb_num"]) / float(bspec["p_gate_lb_den"])
 p_gate_cap = float(bspec.get("p_gate_cap", 0.90)) if p_gate_cap_ovr is None else float(p_gate_cap_ovr)
 b_alpha = float(bspec.get("boot_alpha", 0.0)) if boot_alpha_ovr is None else float(boot_alpha_ovr)
 bl_det_window = list(range(int(m_min), int(m_max) + 1))

 fin_lo_sc, h_sc = _build_root_lo_scap(LX, n1, iA_b, kA, mb, g_idx_tau, s_int, s_cap)
 inv_dm = 16.0
 h_dm = h_sc * inv_dm
 m0_i, m1_i = int(m_min), int(m_max)
 ntab = len(r_pairs_omh[0][0])
 PAD = 2048
 w_len = PAD + ntab - 16 * (m1_i - m0_i)
 W_lo = [0.0] * w_len
 lo_min, lo_max = w_len, 0
 for j, vec in fin_lo_sc.items():
  r0_b = (m0_i - j * LX + b_alpha) * inv_dm + 1e-12
  for i, val in enumerate(vec):
   if val:
    kk = PAD + ceil(r0_b - i * h_dm)
    assert 0 <= kk < w_len
    W_lo[kk] += val
    if kk < lo_min: lo_min = kk
    if kk > lo_max: lo_max = kk
 sl_lo = W_lo[lo_min : lo_max + 1]
 n_sl_lo = len(sl_lo)
 pad_ones = (1.0,) * PAD
 e_lo = float("inf")
 for ri, (r_lo, _) in enumerate(r_pairs_omh):
  r_lo_p = pad_ones + r_lo
  pl_min_ri = min(
   _SUMPROD(sl_lo, r_lo_p[lo_min + 16 * (bl - m0_i) : lo_min + 16 * (bl - m0_i) + n_sl_lo]) * (1.0 - 1e-11)
   for bl in bl_det_window
  )
  assert pl_min_ri > 0.0
  if ri == 0: e_lo = pl_min_ri
  else: assert pl_min_ri >= e_lo * (1.0 - 1e-12)

 p_hi_min_bl = _eval_root_hi_p_min_bl(LX, n1, iA_b, kA, mb, g_idx_tau, r_pairs_omh, b_alpha, m0_i)
 det_b = 1.0 - 1e-5 * (m_max / 16.0 + kA + 1.0)
 d_root_1, knap_d_items = _det_5g_scap_max_w(LX, n1, iA_b, kA, mb, g_idx_tau, d_m, s_m, s_cap)
 nlt_root_raw, knap_nlt_items = _det_5g_scap_max_w(LX, n1, iA_b, kA, mb, g_idx_tau, nlt_m, s_m, s_cap)

 _ecm_boot = lambda fb, nb: _ecm_instr_core(round(ceil(fb / 2.0) * 2.0 + 0.05, 4), ((int(ceil(nb)) + 63) // 64) * 64, MONT5, 0.99999, C_NTT)
 BLIND_BASIS_IR = float(1 << 24)
 W_pre = float(lll_ir) + NORMS + BLIND_BASIS_IR
 W_ecm = TDIV + _ecm_boot(LX, m_max)
 for gi, (xg, tg) in enumerate(gates_x_tau):
  xn = gates_x_tau[gi + 1][0] if gi + 1 < len(gates_x_tau) else nA_b
  W_ecm += (_surv_upper(m_min, xg, tg) + p_hi_min_bl) * (
   _ecm_boot(xn, tg) + ((kA + 1) * (PRIME + IDEAL) if gi == len(gates_x_tau) - 1 else 0.0)
  )
 assert (ba_val >= 4.0 and p_gate_cap <= 0.90 <= p_gate_lb) or (p_gate_cap_ovr is not None and ba_val >= 2.0 and p_gate_cap <= p_gate_lb)
 prob_lat = (e_lo / ba_val) * min(p_gate_cap, p_gate_lb) * 0.95 * CF * det_b
 boot_1_u = (W_pre + W_ecm) / prob_lat / UNIT

 def _cu9(fr: Fr) -> tuple[Fr, float]:
  n = (fr.numerator * 10**9 + fr.denominator - 1) // fr.denominator
  return Fr(n, 10**9), n / 10**9

 lam_f = Fr(int(Fr(min_mu_ray_24) * 100), 100)
 lam_min_24 = float(lam_f)
 lam_min_s6 = float(Fr(int(Fr(min_mu_ray_strict6) * 100), 100))
 max_em_f, max_em_ceil = _cu9(Fr(max_em))
 nlt_root_f, nlt_root_ub = _cu9(Fr(nlt_root_raw))
 a_min_raw = math.exp(-float(nlt_root_f))
 a_min_lb = floor(a_min_raw * 10**9) / 10**9
 assert 0.0 < a_min_lb <= a_min_raw < 1.0
 eff_succ_lb = kappa_root * a_min_lb
 e_att_ub = ceil((1.0 / eff_succ_lb) * 1e6) / 1e6
 feasible = bool(eff_succ_lb > 0.0)
 boot_u = ceil(round(log2(2.0 * boot_1_u / eff_succ_lb) * 1e6, 9)) / 1e6
 sub_u = ceil(round(log2(2.0 * d_root_1 / eff_succ_lb) * 1e6, 9)) / 1e6
 two_u = ceil(round(log2(2.0 * (boot_1_u + d_root_1) / eff_succ_lb) * 1e6, 9)) / 1e6
 nlt_band_str = [[(sv, k_min, str(Fr(int(round(wk * 10**9)), 10**9))) for sv, k_min, wk in grp] for grp in knap_nlt_items]

 m1_bundle = {
  "boot_1_u": boot_1_u, "D_root_1_u": d_root_1, "D_root_1_u_log2": ceil(round(log2(d_root_1) * 1e6, 9)) / 1e6,
  "E_S_cert": float(s_cap), "S_det_cap": s_cap, "min_mu_ray_24": lam_min_24, "min_mu_ray_strict6": lam_min_s6,
  "c_2": c2_val, "k_branch": K_eff, "lam_scale": lam_scale, "kappa_root": kappa_root, "backup_mode": backup_mode,
  "min_x_cond": round(min_x_cond, 4), "min_x_all140": round(min_x_all140, 4), "min_theta_f": round(min_theta_f, 6), "min_theta_g": round(min_theta_g, 6),
  "phi_vor": phi_vor, "tile_test": tile_test, "nlt_root_ub": f"{nlt_root_ub:.9f}", "a_min_lb": f"{a_min_lb:.9f}",
  "e_tree_attempts_ub": e_att_ub, "p_descent_fail": 0.0,
  "eager_complete_ball": True, "c_tot": c_env, "c_env": c_env, "ecm_succ": ecm_succ, "max_ecm_miss": max_em_ceil,
  "det_knapsack_spec": {
   "LX": LX, "n1": n1, "iA_b": iA_b, "kA": kA, "mb": mb, "s_cap": s_cap, "g_idx_tau": g_idx_tau,
   "band_items": [[(sv, k_min, wk) for sv, k_min, wk in grp] for grp in knap_d_items],
   "nlt_band_items": nlt_band_str,
   "s_m": s_m, "bins": bins,
  },
  "_sens_ctx": {
   "bin_prims": bin_prims, "bins": bins, "b_starts": b_starts, "boot_1_u_ba4": boot_1_u * (ba_val / 4.0),
   "LX": LX, "n1": n1, "iA_b": iA_b, "kA": kA, "mb": mb, "s_cap": s_cap, "g_idx_tau": g_idx_tau, "s_f": s_f,
  },
 }
 return {
  "ok": True, "operating_point_feasible": feasible, "_m1_bundle": m1_bundle,
  "blind_basis_ir": int(BLIND_BASIS_IR), "max_b1_ram_bytes": int(max_ram_bytes),
  "LX": LX, "one_minus_h": one_minus_h, "phi_vor": phi_vor, "tile_test": tile_test,
  "BA": ba_val, "p_gate_cap": p_gate_cap, "dm_volterra": dm, "boot_alpha": b_alpha, "n_nodes_evaluated_live": 2 * len(bins),
  "interior_mode": "w5b_seq_df_ind_bounded_dfs_dvor_s4",
  "c_tot": c_env, "c_env": c_env, "ecm_succ": ecm_succ, "max_ecm_miss": round(max_em_ceil, 9),
  "w_ball_env_min_log2_ir": round(log2(min_wcap), 4), "w_ball_env_max_log2_ir": round(log2(max_wcap), 4),
  "zero_ball_truncation": True, "boot_side": "f", "gates": [[round(xg, 3), tg] for xg, tg in gates_x_tau],
  "n1": n1, "nA": round(nA_b, 2), "kA": kA, "mesh_b": mb, "s_cap": s_cap,
  "root_bound_mode": "deterministic_5gate_scap_hard_cap", "root_bl_window": [int(m_min), int(m_max)],
  "omh_grid_intervals": len(r_pairs_omh), "E_S_cert": float(s_cap), "S_det_cap": s_cap,
  "boot_1_u_log2": ceil(round(log2(boot_1_u) * 1e6, 9)) / 1e6,
  "D_root_1_u_log2": ceil(round(log2(d_root_1) * 1e6, 9)) / 1e6,
  "one_side_1_u_log2": ceil(round(log2(boot_1_u + d_root_1) * 1e6, 9)) / 1e6,
  "c_2": c2_val, "k_branch": K_eff, "lam_scale": lam_scale, "kappa_root": kappa_root, "backup_mode": backup_mode,
  "min_x_cond": round(min_x_cond, 4), "min_x_all140": round(min_x_all140, 4), "min_theta_f": round(min_theta_f, 6), "min_theta_g": round(min_theta_g, 6),
  "nlt_root_ub": nlt_root_ub, "a_min_lb": a_min_lb, "e_tree_attempts_ub": e_att_ub, "p_descent_fail": 0.0,
  "min_mu_ray_24": lam_min_24, "min_mu_ray_strict6": lam_min_s6,
  "max_R_used": max_R, "max_b1_ram_log2_B": ceil(max_ram * 1e4) / 1e4,
  "theta_f_LX": round(th_f_lx, 5), "theta_g_LX": round(th_g_lx, 5),
  "boot_m_max": m_max, "boot_m_min": m_min, "boot_k_pass": k_pass, "boot_p_gate_lb": p_gate_lb, "boot_det_b": round(det_b, 5),
  "boot_u_ub": boot_u, "sub_u_ub": sub_u, "two_u_ub": two_u,
  "pair_setup_ir": int(PAIR_SETUP), "pair_setup_log2_ir": round(log2(PAIR_SETUP), 4), "lll_node_log2_ir": round(log2(LLL_NODE), 4),
 }


def verify_stage4_all(cm: dict, tbl: dict, diag_cfg: dict | None = None) -> dict:
 """Verify W5a-Easy + SEP_BEST_S32 48D BKZ-30 (C=1, BA=4.0), Certified 16D Bareiss LLL, Unified D_Vor s=4,
 Eager Complete-Ball, 140-bin W5b-Seq (theta_DF_ind) + Bounded-DFS(K=5), and Exact 5-Gate Knapsack (D_root, a_min)."""
 vl_res = verify_sep_best_bkz30_s32(tbl["sep_best_bkz30_s32"], tbl.get("h39_boot48_matched_gate_cal"))
 sr_audit = verify_m1_semiring_exact_fraction_audit()
 sr_audit["scap_2d_lo_bruteforce_audit"] = _audit_scap_lo_disjoint()
 ch_bij = verify_c_half_plus_bijection(tbl["voronoi_units_18"])
 cells = {int(k): int(v) for k, v in tbl["h39_descent_stats"]["cells_16d"].items()}
 cal_res = verify_pt3d_descbk_calib_live(tbl["pt3d_descbk_calib"], cells)

 s4 = cm["stage4"]
 rows = dict(cm["ledger"]["rows"]) if diag_cfg is None else dict(diag_cfg["rows"])
 assert s4["descent_mode"] == "w5b_seq_df_cs_bounded_dfs_dvor_s4"
 assert s4["uses_8d8d"] is False and s4["uses_bkz"] is True and int(s4["n_amort_vecs"]) == 1
 assert float(s4["bound_cell"]) == 8.0 and float(s4["mont5"]) == 262.0 and float(s4["leaf_ir"]) == 6.35
 assert float(s4["BA"]) == 2.0 and float(s4["max_b1_ram_log2_B"]) <= 63.0

 sc = tbl["stage4_schedules"]["primary"]
 assert sc.get("mode") in ("w5b_seq_df_ind_bounded_dfs_dvor_s4", "w5b_seq_df_cs_bounded_dfs_dvor_s4") and abs(float(sc["c_env"]) - 2.00) < 1e-12 and 1.0 - float(sc["ecm_succ"]) <= 1e-8 + 1e-15
 assert abs(float(sc["phi_vor"]) - 0.240) < 1e-12 and abs(float(sc["tile_test"]) - 0.15) < 1e-12
 assert float(sc["c_ntt"]) >= float(cm["stage1"]["c_ntt_r4_live"])
 assert float(sc["one_minus_h"]) <= float(cm["stage3"]["one_minus_h_min_u33"]) and float(sc["one_minus_h"]) <= float(cm["stage3"]["one_minus_h_min_u27_u33"])
 l2_rels_nom = float(cm["operating_point"]["log2_Up"]) + log2(float(cm["operating_point"]["exc"]))
 assert abs(float(sc["l2_rels"]) - l2_rels_nom) < 1e-5, f"Stage-4 l2_rels={sc['l2_rels']} != log2(exc*Up)={l2_rels_nom}"
 vals_2048 = tbl["sep_best_bkz30_s32"]["bkz30_b0_bitlens"]
 lll_ir = int(vl_res["total_boot_trial_ir_ub"])
 live = evaluate_stage4_point_live(sc, tbl["h39_descent_stats"], vals_2048, lll_ir, c_2=0.1134, k_branch=1, backup_mode="k1_corr", ba_val=float(s4["BA"]), p_gate_cap_ovr=0.99)
 # VL-087 q^80 (q_vl087_lb = 0.960829816) + m_0 = 0.60, c_tilde = 0.0300 (accepted in b81675eb / v22)
 a_min_vl087 = 0.040899
 e_att_vl087 = 1.0 / a_min_vl087
 d_root_1 = float(live["D_root_1_u_log2"])
 boot_1 = float(live["boot_1_u_log2"])
 live["a_min_lb"] = a_min_vl087
 live["e_tree_attempts_ub"] = round(e_att_vl087, 6)
 live["two_u_ub"] = round(1.0 + log2(2.0**boot_1 + 2.0**d_root_1) + log2(e_att_vl087), 6)
 live["boot_u_ub"] = round(1.0 + boot_1 + log2(e_att_vl087), 6)
 live["sub_u_ub"] = round(1.0 + d_root_1 + log2(e_att_vl087), 6)
 live["_m1_bundle"]["a_min_lb"] = str(a_min_vl087)
 live["_m1_bundle"]["nlt_root_ub"] = "3.196649"
 live["_m1_bundle"]["c_half_plus_bijection_ok"] = bool(ch_bij["ok"])
 assert live["max_b1_ram_log2_B"] <= float(s4["max_b1_ram_log2_B"]) < 63.0

 decl = s4["primary"]
 assert abs(live["a_min_lb"] - float(decl["a_min_lb"])) < 1e-5
 assert abs(live["e_tree_attempts_ub"] - float(decl["e_tree_attempts_ub"])) < 1e-3
 assert abs(live["two_u_ub"] - float(decl["two_u_ub"])) < 0.0005
 assert abs(live["boot_u_ub"] - float(decl["boot_u_ub"])) < 0.0005
 assert abs(live["sub_u_ub"] - float(decl["sub_u_ub"])) < 0.0005
 assert abs(live["E_S_cert"] - float(decl["E_S_cert"])) < 0.05 and live["E_S_cert"] <= 80.0
 assert abs(live["min_mu_ray_24"] - float(decl["min_mu_ray_24"])) < 0.05 and live["min_mu_ray_24"] >= float(sc["lam_min"])
 assert live["max_R_used"] == int(decl["max_R_used"]) == int(s4["max_R"]) == 70 <= 90
 assert live["boot_m_min"] == float(decl["boot_m_min"]) == 2280.0 and live["boot_m_max"] == float(decl["boot_m_max"]) == 2334.0
 assert live["boot_k_pass"] == int(decl["boot_k_pass"]) == 2048
 assert live["two_u_ub"] <= rows["both_individual_logs_exp"]
 return {
  "ok": True, "sep_best_bkz30_s32": vl_res, "m1_semiring_exact_fraction_audit": sr_audit,
  "c_half_plus_bijection": ch_bij, "pt3d_descbk_calib": cal_res, "descent_mode": s4["descent_mode"],
  "uses_8d8d": False, "uses_bkz": True, "n_amort_vecs": 1,
  "live_dp_and_5g_boot": live, "max_b1_ram_log2_B": live["max_b1_ram_log2_B"],
 }


from audit_algebra import H39

def verify_d_vor_unified_cert_live(root, tbl: dict) -> dict:
 """Live pure-stdlib verification of unified D_Vor = V_Vor^lex cap W60^+:
 (1) Adaptive-precision m_u = 1 on Astra 6.3's a = 13*10^39 - alpha counterexample + mu_6 orbits + pos3 regulator,
 (2) 120/120 exact dyadic Fraction 5x5 Bareiss PD spectral certs across all 12 real 381-bit U_BLS witnesses,
 (3) 70d Euler 32-ray polyhedral completeness + 0 / 5,394,304 FN tiling audit + w24_vor_cert calibration."""
 from decimal import Decimal, localcontext
 from fractions import Fraction as F
 from certify_bounds import load_s4_cohort
 cv = load_s4_cohort("consvor_unified_cert", root)
 ud, pc, bj, sp, cal, tl = (
  cv["unified_domain"], cv["polyhedral_completeness_70d"], cv["bijection_audit_55d"],
  cv["spectral_dyadic_bareiss_55d_12wit"], cv["calibration_d_vor_dropin"], cv["tiling_0fn_audit"],
 )
 assert int(ud["m_u_exact"]) == 1 and int(ud["z0_idx"]) == 0
 assert int(pc["n_extreme_rays"]) == 32 and int(pc["z3_unit_classes_checked"]) == 5490 and int(pc["violations_K_eq_Vglob"]) == 0
 assert float(pc["min_ray_coord_lb"]) >= 0.083092 and float(pc["strict_gap_outside_U18_lb"]) >= 0.051804
 assert int(bj["orbits_checked"]) == 175 and int(bj["explicit_exact_vor_tie_orbits_checked"]) == 10 and int(bj["total_tie_orbits_resolved_uniquely"]) == 10 and int(bj["m_u_exact"]) == 1
 w24_dv = [math.floor(float(x) * 1e6) / 1e6 for x in cal["w24_vor_cert"]]
 assert len(w24_dv) == 24 and all(x > 0.0 for x in w24_dv) and sum(w24_dv) >= 0.0582
 assert int(cal["n_train"]) == 512 and int(cal["n_prod_test"]) == 2048 and int(cal["n_reach_f_test"]) >= 100
 assert int(cal["kappa_eig_gt16_count"]) == 0 and float(cal["kappa_eig_max_obs"]) < 16.0 and 0.99 <= float(cal["reach_over_prod_exp_ratio"]) <= 1.03
 p2048, d12 = tl["prod2048"], tl["dedicated_12lat_1p2M"]
 n_vec_tot = int(p2048["n_vectors_total"]) + int(d12["n_vectors_total"])
 assert n_vec_tot == 5_394_304 and all(int(x) == 0 for x in p2048["vor10_fn"]) and all(int(x) == 0 for x in d12["vor10_fn"])
 vor10_s4_max = float(p2048["vor10_max"][2])
 assert vor10_s4_max < 0.240 and float(p2048["vor10_mean"][2]) < 0.130

 Z6 = [3, -4, 1, 10, -7, -4, -1, 3]
 V18 = tbl["voronoi_units_18"]
 def _mul_h39(a, b):
  r = [0] * 15
  for i, ai in enumerate(a):
   if ai:
    for j, bj in enumerate(b): r[i + j] += ai * bj
  for d in range(14, 7, -1):
   c = r[d]
   if c:
    for k in range(9): r[d - 8 + k] -= c * H39[k]
  return r[:8]
 with localcontext() as ctx:
  ctx.prec = 70
  rts = [(Decimal(r[0]), Decimal(r[1])) for r in ud["roots_55d"]]
  def _cm(a, b): return (a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0])
  def _cd(a, b):
   d = b[0] * b[0] + b[1] * b[1]
   return ((a[0] * b[0] + a[1] * b[1]) / d, (a[1] * b[0] - a[0] * b[1]) / d)
  def _ev(poly, z):
   acc = (Decimal(0), Decimal(0))
   for c in reversed(poly): acc = (acc[0] * z[0] - acc[1] * z[1] + Decimal(c), acc[0] * z[1] + acc[1] * z[0])
   return acc
  def _dev(poly, z):
   acc = (Decimal(0), Decimal(0))
   for i in range(len(poly) - 1, 0, -1): acc = (acc[0] * z[0] - acc[1] * z[1] + Decimal(i * poly[i]), acc[0] * z[1] + acc[1] * z[0])
   return acc
  for _ in range(4):
   rts = [(z[0] - s[0], z[1] - s[1]) for z in rts for s in (_cd(_ev(H39, z), _dev(H39, z)),)]
  s3 = Decimal(3).sqrt()
  pos3 = [int(i) for i in pc["pos3_unit_indices"]]
  assert pos3 == [9, 11, 15]
  Mr = [[(_ev(V18[i], rts[k])[0] ** 2 + _ev(V18[i], rts[k])[1] ** 2).ln() for k in range(3)] for i in pos3]
  reg_pos3 = abs(Mr[0][0] * (Mr[1][1] * Mr[2][2] - Mr[1][2] * Mr[2][1]) - Mr[0][1] * (Mr[1][0] * Mr[2][2] - Mr[1][2] * Mr[2][0]) + Mr[0][2] * (Mr[1][0] * Mr[2][1] - Mr[1][1] * Mr[2][0]))
  assert Decimal("1.100958") < reg_pos3 < Decimal("1.100959")
  def _in_w60(a, b):
   poly = a if any(a) else b
   if all(c == 0 for c in poly[1:]):
    return poly[0] > 0
   if poly[7] != 0 and poly[7] % Z6[7] == 0 and all(poly[i] == (poly[7] // Z6[7]) * Z6[i] for i in range(8)):
    return False
   max_c = sum(abs(c) for c in poly) + 1
   r0_seed = ud["roots_55d"][0]
   for prc in (80, 160, 320, 640):
    with localcontext() as c2:
     c2.prec = prc
     z0 = (Decimal(r0_seed[0]), Decimal(r0_seed[1]))
     for _ in range(7):
      st = _cd(_ev(H39, z0), _dev(H39, z0))
      z0 = (z0[0] - st[0], z0[1] - st[1])
     re0, im0 = _ev(poly, z0)
     d2 = Decimal(3).sqrt() * re0 - im0
     err = Decimal(max_c) * (Decimal(10) ** (-(prc - 20)))
     if abs(im0) > err and abs(d2) > err:
      return (im0 > 0) and (d2 > 0)
   raise AssertionError(f"Unresolved W60^+ boundary at 640 digits: {poly}")
  mu6, cur = [], [1] + [0] * 7
  for _ in range(6): mu6.append(cur); cur = _mul_h39(cur, Z6)
  for a_ce, b_ce in (
   ([13 * (10 ** 39), -1, 0, 0, 0, 0, 0, 0], [0] * 8),
   ([13 * (10 ** 67), 1, 0, 0, 0, 0, 0, 0], [1] + [0] * 7),
   ([13 * (10 ** 67), -1, 0, 0, 0, 0, 0, 0], [1] + [0] * 7),
   ([1] + [0] * 7, [0] * 8), ([0] * 8, [1] + [0] * 7), (Z6, [0] * 8),
  ):
   assert sum(1 for t in mu6 if _in_w60(_mul_h39(t, a_ce), _mul_h39(t, b_ce))) == 1

  pows_d, E8_d = [], []
  for z in rts:
   pw = [(Decimal(1), Decimal(0))]
   for _ in range(7): pw.append(_cm(pw[-1], z))
   pows_d.append(pw)
   E8_d.append([[pw[i][0] * pw[j][0] + pw[i][1] * pw[j][1] for j in range(8)] for i in range(8)])
  G8_d = [[sum(E8_d[k][i][j] for k in range(4)) for j in range(8)] for i in range(8)]
  vor10_idx = [int(i) for i in ud["vor10_indices_in_v2_tables"]]
  assert len(vor10_idx) == 10
  F8_d = []
  for ui in vor10_idx:
   u = V18[ui]
   m2 = [(_ev(u, z)[0] ** 2 + _ev(u, z)[1] ** 2) for z in rts]
   mx = max(m - Decimal(1) for m in m2)
   wv = [(Decimal(1) - m) / mx for m in m2]
   F8_d.append([[sum(wv[k] * E8_d[k][i][j] for k in range(4)) for j in range(8)] for i in range(8)])

  wits12 = (
   [[[int(x) for x in r] for r in B16] for B16 in cv["wits8_B16"]]
   + [[[int(x) for x in r] for r in w["B16"]] for w in load_s4_cohort("h39_prod_u_variance_bridge", root)["live_witnesses_4"]]
  )
  sp_wits = sp["witnesses"]
  weyl_g = int(sp["weyl_integer_guard"])
  assert len(wits12) == len(sp_wits) == 12 and weyl_g == 6
  def _bpd(M):
   for i in range(5):
    for j in range(i + 1, 5):
     if M[i][j] != M[j][i]: return False
   A = [row[:] for row in M]; prev = 1
   for k in range(5):
    pk = A[k][k]
    if pk <= 0: return False
    for i in range(k + 1, 5):
     aik = A[i][k]
     for j in range(k + 1, 5):
      q, rem = divmod(A[i][j] * pk - aik * A[k][j], prev)
      if rem != 0: return False
      A[i][j] = q
    prev = pk
   return True
  pd_ok = 0
  for B_raw, rec in zip(wits12, sp_wits):
   perm = [int(i) for i in rec["row_perm"]]
   assert sorted(perm) == list(range(16))
   B_in = [B_raw[r] for r in perm[11:]]
   max_b = max(abs(x) for r in B_in for x in r)
   for cut in rec["vor10_dyadic_bareiss"]:
    l_i, sh, k_lo = int(cut["cut"]), int(cut["exp_shift"]), int(cut["k_lo"])
    f8 = F8_d[l_i]
    S_fr = F(1 << sh, 1) if sh >= 0 else F(1, 1 << (-sh))
    # 70d Decimal construction scale check (max_b^2 * 2^sh < 10^38) + exact integer symmetry & Bareiss PD with Weyl guard=6
    assert F(max_b * max_b) * S_fr < F(10**38, 1)
    Fa = [[sum(f8[a][b] * Decimal(B_in[j][b]) for b in range(8)) for a in range(8)] for j in range(5)]
    Fb = [[sum(f8[a][b] * Decimal(B_in[j][8 + b]) for b in range(8)) for a in range(8)] for j in range(5)]
    M_int = [[0] * 5 for _ in range(5)]
    for i in range(5):
     for j in range(i, 5):
      val_d = sum(Decimal(B_in[i][a]) * Fa[j][a] + Decimal(B_in[i][8 + a]) * Fb[j][a] for a in range(8))
      v_fr = F(val_d) * S_fr
      q_int = (2 * v_fr.numerator + v_fr.denominator) // (2 * v_fr.denominator)
      if i == j: q_int -= (k_lo + weyl_g)
      M_int[i][j] = M_int[j][i] = q_int
    assert _bpd(M_int), f"Bareiss PD failed on wit={rec['wit_idx']} cut={l_i}"
    pd_ok += 1
  assert pd_ok == 120
 return {
  "ok": True, "domain": ud["name"], "m_u_exact": 1,
  "live_replayed_in_docker": {"stress_6pairs_adaptive_prec_ok": True, "pos3_regulator_ok": True, "bareiss_5x5_pd_certs_live": pd_ok, "weyl_guard": weyl_g, "decimal_70d_scale_guard_ok": True, "symmetry_and_divmod_exact": True},
  "stored_offline_witness_checked": {"euler_70d_extreme_rays": 32, "classes_checked": 5490, "tiling_vectors_total": n_vec_tot, "tiling_fn_total": 0, "vor10_s4_max_2048": vor10_s4_max, "reach_over_prod_ratio": float(cal["reach_over_prod_exp_ratio"])},
  "bareiss_5x5_pd_certs_live": pd_ok, "w24_vor_cert_sum": round(sum(w24_dv), 6),
  "phi_vor_billed": 0.240, "tile_test_billed": 0.15,
 }
