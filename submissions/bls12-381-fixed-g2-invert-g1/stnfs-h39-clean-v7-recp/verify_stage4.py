"""verify_stage4.py — Stage-4 140-bin Complete-Ball DP, Volterra smoothness, ECM, and root survival."""
from __future__ import annotations

from bisect import bisect_left
from decimal import Decimal, localcontext
from fractions import Fraction as Fr
import functools
import itertools
import math
from math import ceil, exp, factorial, floor, log, log1p, log2, sqrt
import operator as _OP
import struct

from verify_algebra_and_kernels import LN2
from verify_global_sm import _PHI_HALF, _stage2_ntt3_ir, desc_sieve_cell_ir_bytes_dvor
from verify_stage4_cohorts import _bareiss_node_costs_live, eval_h5_pz_from_roots, verify_d_vor_unified_cert_live, verify_raw_cohorts_and_geom_live, verify_vl022_zero_bkz_boot48_live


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

KMAX, RSTEP = 42, 1.0 / 1024.0
MESH_N, DM_VOLT = 96, 0.0625
_SUMPROD = getattr(math, "sumprod", lambda a, b, _m=_OP.mul: math.fsum(map(_m, a, b)))
_LOG2_12 = log2(12.0)
_B1_FINE = tuple(sorted({int(round(2.0 ** (k / 2.0))) for k in range(12, 74)}))
_WHEELS = (30, 210, 2310, 30030, 510510)
_NTT3_RATIOS = (100, 30, 200, 500, 1000, 1500)


@functools.lru_cache(None)
def _tree_branch_caps_tab(S_lim: int = 2600):
  s_min = 31; dp_l2, dp_g = [0] * (S_lim + 1), [0.0] * (S_lim + 1)
  for S in range(S_lim + 1):
    bf = S + 1; Lf = max(2, (bf + 63) >> 6); bl2, bg = Lf * Lf, 2.0 * bf * (12 * Lf + 16)
    if S >= 2 * s_min:
      s_hi = S - s_min
      for s in [s_min] + [s for k in range(1, (bf >> 6) + 2) for s in ((k << 6) - 1, k << 6) if s_min < s <= s_hi]:
        bi = s + 1; Ls = max(2, (bi + 63) >> 6)
        bl2 = max(bl2, Ls * Ls + dp_l2[S - s]); bg = max(bg, 2.0 * bi * (12 * Ls + 16) + dp_g[S - s])
    dp_l2[S], dp_g[S] = bl2, bg
  return dp_l2, dp_g


def verify_pt3d_descbk_calib_live(cal: dict, cells: dict[int, int]) -> dict:
  assert int(cal["n_lattices"]) == 64 and int(cal["discrete_3d_zero_fn_audit"]["total_fn"]) == 0 and int(cal["discrete_3d_zero_fn_audit"]["total_bf_hits"]) == 4072
  sR, pc654, max_rat = cal["summary_by_R"], cal["per_cell_pt3d_vs_fp2d"]["65.4"], 0.0
  for rk in ("40", "52", "64", "77", "90"):
    assert sR[rk]["all_strictly_below_env_747"] is True and float(sR[rk]["max_pt747_over_env"]) < 0.85
    max_rat = max(max_rat, float(sR[rk]["max_pt747_over_env"]))
    tot_live, _, _, _ = desc_sieve_cell_ir_bytes_dvor(int(rk), 65.4, cells[int(rk)], 7.47, 0.25, 1.0, 0.0)
    assert abs(tot_live - float(pc654[rk]["pt3d_rx747_ir"])) < 0.02
  return {"ok": True, "n_lattices": 64, "total_fn": 0, "max_pt747_over_env": round(max_rat, 4)}


@functools.lru_cache(None)
def _rho_tables():
  with localcontext() as ctx:
    ctx.prec = 140
    zero, one, nt = Decimal(0), Decimal(1), 320
    coefs = [None, [one] + [zero] * (nt - 1)]
    for k in range(2, KMAX + 1):
      prev, c = coefs[k - 1], [zero] * nt
      for m in range(nt - 1): c[m + 1] = (prev[m] + m * c[m]) / (k * (m + 1))
      c[0] = prev[0] - sum(c[1:]); coefs.append(c)
    rev = [None]
    for c in coefs[1:]:
      big = max(abs(x) for x in c)
      while len(c) > 1 and abs(c[-1]) < big * Decimal("1e-25"): c = c[:-1]
      rev.append(tuple(float(x) for x in reversed(c)))
  def _ser(u: float) -> float:
    if u <= 1.0: return 1.0
    k = ceil(u)
    if k > KMAX: return 0.0
    x, v = k - u, 0.0
    for cc in rev[k]: v = v * x + cc
    return v if v > 0.0 else 0.0
  def _ulp(v: float, tgt: float) -> float:
    if v >= 0.0 and math.isfinite(v):
      u = struct.unpack("<Q", struct.pack("<d", v))[0]
      if tgt > v: return struct.unpack("<d", struct.pack("<Q", u + 16))[0]
      if tgt < v: return struct.unpack("<d", struct.pack("<Q", u - 16))[0] if u >= 16 else 0.0
    return v
  tab = tuple(_ser(i * RSTEP) for i in range(int(KMAX / RSTEP) + 2))
  one_i = int(round(1.0 / RSTEP))
  return tuple(rev), tuple(_ulp(v, 0.0) if i > one_i and v > 0.0 else v for i, v in enumerate(tab)), tuple(_ulp(v, math.inf) if i > one_i else v for i, v in enumerate(tab))


def _rho_lo(u: float) -> float:
  if u <= 1.0: return 1.0
  tl = _rho_tables()[1]; i = ceil(u / RSTEP)
  return tl[i] if i < len(tl) else 0.0


def _rho_hi(u: float) -> float:
  if u <= 1.0: return 1.0
  th = _rho_tables()[2]; i = floor(u / RSTEP)
  return (1.0 / factorial(floor(u))) if i + 1 >= len(th) else th[i]


def _log2li_upper(l: float) -> float:
  x = l * LN2
  return l - log2(x) + log2(1.01 * (1.0 + 1.0 / x + 2.334 / (x * x)))


@functools.lru_cache(None)
def _psurv_iv_tab(u_max: float = 45.0, m: int = 512):
  na, N, B = math.nextafter, int(ceil(u_max * m)) + 2, 32
  h_hi, r_hi, blk_hi, suf_hi = na(1.0 / m, math.inf), [1.0] * (m + 1), [], [0.0] * (N + 1)
  def _close(bi):
    s0, s1, ah = bi * B, (bi + 1) * B, 0.0
    for idx in range(s1 - 1, s0 - 1, -1): ah = na(ah + r_hi[idx], math.inf); suf_hi[idx] = ah
    blk_hi.append(ah)
  for bi in range(m // B): _close(bi)
  pref_hi = r_hi[m]
  for k in range(m + 1, N + 1):
    u = k / m
    if k <= 2 * m: vh = na(na(1.0 - log(u), math.inf), math.inf)
    else:
      b1, b0 = k // B, (k - m) // B
      sh = math.fsum(blk_hi[b0:b1]) if k == b1 * B else (pref_hi + suf_hi[k - m] + math.fsum(blk_hi[b0 + 1 : b1]))
      vh = sh / k
      for _ in range(16): vh = na(vh, math.inf)
    r_hi.append(vh)
    if (k + 1) % B == 0: _close((k + 1) // B - 1); pref_hi = 0.0
    else: pref_hi = na(pref_hi + vh, math.inf)
  om_hi, I_hi = [0.0] * N, [1.0] * (N + 1)
  for j in range(m, N):
    vh = (m / float(j)) if j < 2 * m else (I_hi[j + 1 - m] * m / float(j))
    for _ in range(4): vh = na(vh, math.inf)
    om_hi[j] = vh; ih = I_hi[j] + h_hi * vh
    for _ in range(4): ih = na(ih, math.inf)
    I_hi[j + 1] = ih
  tail_hi, iu = [0.0] * (N + 1), int(u_max)
  acc = na(2.0 * exp(-math.lgamma(iu + 1)), math.inf) if iu > 170 else (2.0 / factorial(iu))
  tail_hi[N] = acc
  for j in range(N - 1, -1, -1): acc = na(acc + h_hi * r_hi[j], math.inf); tail_hi[j] = acc
  return m, h_hi, tuple(r_hi), tuple(r_hi[::-1]), tuple(om_hi), tuple(tail_hi)


@functools.lru_cache(None)
def _psurv(m_bits: float, B: float, T: float, mesh: int = 512) -> float:
  if T < 0.0: return 0.0
  if m_bits <= T: return 1.0
  u, v = m_bits / B, T / B
  m, h_hi, r_hi, r_hi_rev, om_hi, _ = _psurv_iv_tab(max(45.0, ceil(u) + 2.0), mesh)
  u_lo_i, hi = int(floor(u * m)), min(u, v)
  ans_hi = r_hi[u_lo_i]
  if hi <= 1.0: return min(1.0, ans_hi)
  j_end, j_cut, nr = int(ceil(hi * m)), min(u_lo_i - 1, int(ceil(hi * m))), len(r_hi)
  s_hi = _SUMPROD(r_hi_rev[nr - u_lo_i + m : nr - u_lo_i + j_cut], om_hi[m:j_cut]) if j_cut > m else 0.0
  if j_end > max(m, j_cut): s_hi += math.fsum(om_hi[max(m, j_cut) : j_end])
  na = math.nextafter
  for _ in range(8): s_hi = na(s_hi, math.inf)
  return min(1.0, na(ans_hi + na(h_hi * s_hi, math.inf), math.inf))


def _surv_upper(m: float, base: float, T: float) -> float:
  return 0.0 if T < 0.0 else (1.0 if T >= m else min(1.0, 2.0 * _psurv(m, base, T, 512)))


@functools.lru_cache(None)
def _smooth_part_upper(c_bits: float, base: float) -> float:
  if c_bits <= 0.0: return 1.0
  c_lo = math.nextafter(c_bits / base, 0.0)
  m, _, r_hi, _, _, tail_hi = _psurv_iv_tab(max(45.0, ceil(c_lo) + 2.0), 512)
  kc = max(0, int(floor(c_lo * m)))
  return min(1.0, math.nextafter(2.0 * math.nextafter(r_hi[kc] + tail_hi[kc], math.inf), math.inf))


@functools.lru_cache(maxsize=32)
def _th_lo_cells(B_side: float, LX_cut: float, u_main: float, log2_rels: float, one_minus_h: float, dm: float = 0.0625) -> tuple[list[float], float, float]:
  na, B_eff = math.nextafter, min(B_side, LX_cut)
  dm_fr, B_fr = Fr(dm), Fr(f"{B_eff:.6f}")
  K_lo = int(B_fr // dm_fr)
  rem_fr = B_fr / dm_fr - K_lo
  rem_hi = na(float(rem_fr), math.inf) if rem_fr > 0 else 0.0
  def _klo(u, t):
    ru = _rho_hi(u)
    return max(0.0, na(_rho_lo(max(0.0, u - t)) / ru, 0.0)) if ru > 0.0 else 0.0
  def _th_lo(t: float) -> float:
    if t <= 1.0: return 1.0
    if t > B_eff: return 0.0
    v = max(0.0, na(na((2.0 ** (log2_rels - t)) * 12.0 * _klo(u_main, t / B_side), 0.0) * one_minus_h, 0.0))
    return na(1.0, 0.0) if v > 50.0 else max(0.0, na(1.0 - na(na(1.0 + v, math.inf) * na(exp(-v), math.inf), math.inf), 0.0))
  th_lo = [_th_lo((j + 1) * dm) for j in range(K_lo)]
  for j in range(1, len(th_lo)):
    if th_lo[j] > th_lo[j - 1]: th_lo[j] = th_lo[j - 1]
  return th_lo, rem_hi, _th_lo(LX_cut)


def _volterra_r_lo(th_lo: list[float], dm: float = 0.0625, max_m: float = 2480.0) -> tuple[float, ...]:
  na, K_lo = math.nextafter, len(th_lo)
  n_tab = int(ceil(max_m / dm)) + 2
  i_one = min(K_lo, int(floor(1.0 / dm)))
  th_lo_rev = th_lo[1:][::-1]; kr = len(th_lo_rev)
  r_lo = [0.0] * n_tab
  for i in range(0, min(i_one + 1, n_tab)): r_lo[i] = 1.0
  safe_lo = (1.0 - (4.0 * K_lo + 16.0) * (2.0 ** -53)) * (1.0 - 32.0 * (2.0 ** -53))
  for i in range(i_one + 1, min(K_lo + 1, n_tab)):
    rhs = _SUMPROD(th_lo_rev[kr - (i - 1) :], r_lo[1:i]) if i > 1 else 0.0
    val = (rhs * safe_lo) / float(i - 1)
    r_lo[i] = r_lo[i - 1] if val >= r_lo[i - 1] else (val if val > 0.0 else 0.0)
  km1, one_lo = K_lo - 1, na(1.0, 0.0)
  m_one_lo = max(0, next((j for j, v in enumerate(th_lo) if v < one_lo), K_lo) - 1)
  th_lo_tail = th_lo_rev[: kr - m_one_lo]
  blk_lo, suf_lo = [0.0] * ((n_tab >> 6) + 2), [0.0] * (n_tab + 64)
  for q in range((K_lo + 1) >> 6):
    s0, acc = q << 6, 0.0
    for t in range(s0 + 63, s0, -1): acc += r_lo[t]; suf_lo[t] = acc
    blk_lo[q] = acc + r_lo[s0]
  s_head = sum(r_lo[((K_lo + 1) & ~63) : K_lo + 1])
  for i in range(K_lo + 1, n_tab):
    if r_lo[i - 1] == 0.0: break
    if (i & 63) == 0:
      s0, acc = i - 64, 0.0
      for t in range(i - 1, s0, -1): acc += r_lo[t]; suf_lo[t] = acc
      blk_lo[s0 >> 6] = acc + r_lo[s0]; s_head = 0.0
    a = i - m_one_lo; qa, qb = (a + 63) >> 6, i >> 6
    s_one = (suf_lo[a] + sum(blk_lo[qa:qb]) + s_head) if qa <= qb else sum(r_lo[a:i])
    val = (((_SUMPROD(th_lo_tail, r_lo[i - km1 : a]) if th_lo_tail else 0.0) + s_one * one_lo) * safe_lo) / float(i - 1)
    ri = r_lo[i - 1] if val >= r_lo[i - 1] else (val if val > 0.0 else 0.0)
    r_lo[i] = ri; s_head += ri
  return tuple(r_lo)


def _build_rho_th_pair(B_side: float, LX_cut: float, u_main: float, log2_rels: float, one_minus_h: float, dm: float = 0.0625, max_m: float = 2480.0, need_hi: bool = True):
  na = math.nextafter
  th_lo, rem_hi, th_lx = _th_lo_cells(B_side, LX_cut, u_main, log2_rels, one_minus_h, dm)
  K_lo = len(th_lo); n_tab = int(ceil(max_m / dm)) + 2
  r_lo = _volterra_r_lo(th_lo, dm, max_m)
  if not need_hi:
    return r_lo, (), dm, th_lx
  r_hi = [0.0] * n_tab
  for i in range(0, min(K_lo + 1, n_tab)): r_hi[i] = 1.0
  safe_hi, tail_w = (1.0 + (4.0 * K_lo + 16.0) * (2.0 ** -53)) * (1.0 + 32.0 * (2.0 ** -53)), na(rem_hi, math.inf)
  blk_hi, suf_hi = [0.0] * ((n_tab >> 6) + 2), [0.0] * (n_tab + 64)
  for q in range((K_lo + 1) >> 6):
    s0, acc = q << 6, 0.0
    for t in range(s0 + 63, s0, -1): acc += r_hi[t]; suf_hi[t] = acc
    blk_hi[q] = acc + r_hi[s0]
  s_head = sum(r_hi[((K_lo + 1) & ~63) : K_lo + 1])
  for i in range(K_lo + 1, n_tab):
    if (i & 63) == 0:
      s0, acc = i - 64, 0.0
      for t in range(i - 1, s0, -1): acc += r_hi[t]; suf_hi[t] = acc
      blk_hi[s0 >> 6] = acc + r_hi[s0]; s_head = 0.0
    a = i - K_lo; qa, qb = (a + 63) >> 6, i >> 6
    s_one = (suf_hi[a] + sum(blk_hi[qa:qb]) + s_head) if qa <= qb else sum(r_hi[a:i])
    val = ((s_one + (tail_w * r_hi[i - K_lo - 1] if rem_hi > 0.0 else 0.0)) * safe_hi) / float(i)
    ri = r_hi[i - 1] if val >= r_hi[i - 1] else val
    r_hi[i] = ri; s_head += ri
  return r_lo, tuple(r_hi), dm, th_lx


_S26, _INV52 = float(1 << 26), 1.0 / float(1 << 52)
_S53, _INV106, _TWO64 = float(1 << 53), 1.0 / float(1 << 106), float(1 << 64)
_MSK_CACHE: dict[int, int] = {}
_UNPACK_CACHE: dict[int, object] = {}


def _pk_k(a, up: bool, w128: bool = False):
  na_l = len(a)
  i0 = next((i for i, x in enumerate(a) if x), na_l)
  if i0 == na_l: return None
  i1 = na_l - 1 - next(i for i, x in enumerate(reversed(a)) if x)
  sl = a[i0 : i1 + 1]; ma = max(sl); ia = (_S53 if w128 else _S26) / ma; n = len(sl)
  vals = [int(x * ia) + 1 for x in sl] if up else [int(x * ia) for x in sl]
  if w128:
    z = [0] * (2 * n); z[0::2] = vals
    return (int.from_bytes(struct.pack(f"<{2 * n}Q", *z), "little"), ma, n, i0)
  return (int.from_bytes(struct.pack(f"<{n}Q", *vals), "little"), ma, n, i0)


def _pm_k(pa, pb, b_off: int = 0, lim: int | None = None, w128: bool = False, up: bool | None = None, ret_off: bool = False):
  if pa is None or pb is None or (lim is not None and lim <= 0):
    return (0, []) if ret_off else []
  ia, ma, na, i0 = pa; ib, mbv, nb, j0 = pb
  lo = i0 + j0 + b_off
  hi = lo + na + nb - 2 if lim is None else min(lo + na + nb - 2, lim - 1)
  if lo > hi: return (0, []) if ret_off else []
  cnt = hi - lo + 1
  fudge = (1.0 + 1e-13) if up is True else ((1.0 - 1e-13) if up is False else 1.0)
  if w128:
    sc = (ma * mbv) * _INV106 * fudge
    u_fn = _UNPACK_CACHE.setdefault(2 * cnt, struct.Struct(f"<{2 * cnt}Q").unpack)
    u = u_fn((ia * ib).to_bytes(16 * (na + nb), "little")[: 16 * cnt])
    vals = [u[2 * k] * sc + u[2 * k + 1] * (sc * _TWO64) for k in range(cnt)]
  else:
    sc = (ma * mbv) * _INV52 * fudge
    u_fn = _UNPACK_CACHE.setdefault(cnt, struct.Struct(f"<{cnt}Q").unpack)
    if cnt < na + nb - 1:
      msk = _MSK_CACHE.setdefault(cnt, (1 << (64 * cnt)) - 1)
      raw = (((ia & msk) if na > cnt else ia) * ((ib & msk) if nb > cnt else ib)) & msk
      vals = [x * sc for x in u_fn(raw.to_bytes(8 * cnt, "little"))]
    else:
      vals = [x * sc for x in u_fn((ia * ib).to_bytes(8 * (na + nb), "little")[: 8 * cnt])]
  return (lo, vals) if ret_off else (([0.0] * lo + vals) if lo else vals)


def _conv(a, b, lim=None, up: bool | None = None):
  na, nb = len(a), len(b)
  if up is not None and na * nb >= 256:
    return _pm_k(_pk_k(a, up, True), _pk_k(b, up, True), 0, lim, True, up)
  i0 = next((i for i, x in enumerate(a) if x), na)
  j0 = next((j for j, x in enumerate(b) if x), nb)
  if i0 == na or j0 == nb: return []
  i1 = na - 1 - next(i for i, x in enumerate(reversed(a)) if x)
  j1 = nb - 1 - next(i for i, x in enumerate(reversed(b)) if x)
  hi = i1 + j1 if lim is None else min(i1 + j1, lim - 1)
  if i0 + j0 > hi: return []
  b_rev, out = b[j0 : j1 + 1][::-1], [0.0] * (hi + 1)
  for g in range(i0 + j0, hi + 1):
    lk, hk = max(i0, g - j1), min(i1, g - j0)
    if lk <= hk: out[g] = _SUMPROD(a[lk : hk + 1], b_rev[j1 - g + lk : j1 - g + hk + 1])
  return out


@functools.lru_cache(None)
def _window_rows(n: float, base: float, iA: int, mesh: int, kmax: int):
  h = (n - base) / mesh
  wA = [log1p(h / (base + i * h)) if i < iA else 0.0 for i in range(mesh)]
  wB = [log1p(h / (base + i * h)) if i >= iA else 0.0 for i in range(mesh)]
  PA = [[1.0]]
  for j in range(1, kmax + 1): PA.append([x / j for x in _conv(PA[-1], wA)])
  return {(jA, 0): PA[jA] for jA in range(kmax + 1)} | {(jA, 1): _conv(PA[jA], wB) for jA in range(kmax + 1)}, h


@functools.lru_cache(None)
def _ss_upper2_ord(m_i: int, base: float, n: float, iA: int, kA: int, kB: int, mesh: int, alpha: float) -> float:
  if m_i <= base: return 1.0
  if n <= base or (kA + kB == 0): return _rho_hi((m_i + alpha) / base)
  rows, h = _window_rows(n, base, iA, mesh, kA)
  tab = _rho_tables()[2]; ntab, inv_br, tot = len(tab), 1.0 / (base * RSTEP), 0.0
  hk, lim1, tget = h * inv_br, int(1.0 / RSTEP), tab.__getitem__
  for jA in range(kA + 1):
    for jB in ((0, 1) if kB else (0,)):
      row = rows[(jA, jB)]
      if not row: continue
      j = jA + jB
      imax = min(len(row) - 1, int(floor((m_i - j * base) / h))) if h > 0 else len(row) - 1
      i0 = jB * iA
      if imax < 0 or i0 > imax: continue
      k0 = (m_i - j * base - j * h + alpha) * inv_br
      if k0 - i0 * hk < ntab - 1 and k0 - imax * hk >= lim1:
        tot += _SUMPROD(row[i0 : imax + 1], map(tget, map(int, itertools.islice(itertools.count(k0 - i0 * hk, -hk), imax - i0 + 1))))
      else:
        tot += _SUMPROD(row[i0 : imax + 1], [1.0 if (kk := floor(k0 - idx * hk)) < lim1 else (tget(kk) if kk + 1 < ntab else _rho_hi((m_i - (j * base + idx * h) - j * h + alpha) / base)) for idx in range(i0, imax + 1)])
  return min(1.0, tot)


def _ss_lower_ord(m_bits: float, base: float, n: float, iA: int, kA: int, kB: int, mesh: int, alpha: float) -> float:
  if m_bits <= base or n <= base or (kA + kB == 0): return _rho_lo((m_bits + alpha) / base)
  rows, h = _window_rows(n, base, iA, mesh, kA); tl = _rho_tables()[1]; nt, ibr, tot = len(tl), 1.0 / (base * RSTEP), 0.0
  hk, l1 = h * ibr, int(1.0 / RSTEP)
  for jA in range(kA + 1):
    for jB in ((0, 1) if kB else (0,)):
      if not (row := rows[(jA, jB)]): continue
      j = jA + jB; im = min(len(row) - 1, int(floor((m_bits - j * (h + base)) / h))) if h > 0 else len(row) - 1
      if im < 0: continue
      k0 = (m_bits - j * base + alpha) * ibr
      tot += _SUMPROD(row[: im + 1], [1.0 if (kk := ceil(k0 - i * hk)) <= l1 else (tl[kk] if kk < nt else 0.0) for i in range(im + 1)])
  return min(1.0, tot)


def _ss_thinned_lb(m_i: int, base: float, n: float, iA: int, kA: int, kB: int, mesh: int, alpha: float, r_th: tuple[float, ...], dm: float, cache: dict) -> float:
  key = (m_i, n, iA, kA, kB, alpha)
  if (v := cache.get(key)) is not None: return v
  ntab, inv_dm = len(r_th), 1.0 / dm
  if n <= base or (kA + kB == 0):
    rem = m_i + alpha; kk = 0 if rem <= 0.0 else ceil(rem * inv_dm)
    cache[key] = ans = r_th[kk] if kk < ntab else 0.0
    return ans
  rows, h = _window_rows(n, base, iA, mesh, kA)
  tot, h_dm = 0.0, h * inv_dm
  for jA in range(kA + 1):
    for jB in ((0, 1) if kB else (0,)):
      row = rows[(jA, jB)]
      if not row: continue
      j = jA + jB
      ifeas = min(len(row) - 1, int(floor((m_i - j * h - j * base) / h))) if h > 0 else len(row) - 1
      if ifeas < 0: continue
      r0 = (m_i - j * base + alpha) * inv_dm
      if r0 - ifeas * h_dm >= ntab: continue
      if r0 < ntab and r0 - ifeas * h_dm > 0.0:
        tot += _SUMPROD(row[: ifeas + 1], map(r_th.__getitem__, map(ceil, itertools.islice(itertools.count(r0, -h_dm), ifeas + 1))))
      else:
        tot += _SUMPROD(row[: ifeas + 1], [r_th[0] if (rem := r0 - idx * h_dm) <= 0.0 else (r_th[kk] if (kk := ceil(rem)) < ntab else 0.0) for idx in range(ifeas + 1)])
  cache[key] = tot
  return tot


@functools.lru_cache(None)
def _ss_grid_ecm(b1: int, b2: int):
  steps, base, top = 256, log2(b1), log2(b2)
  if top <= base: return base, (), (), (), ()
  span, inv_br = top - base, (1.0 / RSTEP) / base
  los = tuple(base + span * i / steps for i in range(steps))
  wts = tuple(log((base + span * (i + 1) / steps) / (base + span * i / steps)) for i in range(steps))
  suf, acc = [0.0] * (steps + 1), 0.0
  for i in range(steps - 1, -1, -1): acc += wts[i]; suf[i] = acc
  return base, los, tuple(x * inv_br for x in los), wts, tuple(suf)


@functools.lru_cache(None)
def _semismooth_lo_ecm(fbits: float, b1: int, b2: int) -> float:
  m = fbits - _LOG2_12
  base, los, los_br, wts, suf = _ss_grid_ecm(b1, b2)
  u0 = m / base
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
def _pre_rung_26_48_min_p_base() -> float:
  b1, b2 = 8192, 819200
  proj_ok, cfac, lb1, min_p = 1.0 - 1.0 / b1, 2.0 / (sqrt(b1) * log(sqrt(b1))), log2(b1), float("inf")
  for i in range(440):
    a = 26.0 + i * 0.05; b = min(48.0, a + 0.05); b2e = min(b2, int(2.0 ** (a - _LOG2_12)))
    s2 = max(0.0, _semismooth_lo_ecm(b, b1, b2e) - _semismooth_lo_ecm(b, b1, b1)) if b2e > b1 else 0.0
    tilt = _rho_hi(max((a - _LOG2_12) / lb1 - 2.0, 1.0)) / max(_rho_lo((b - _LOG2_12) / lb1), 1e-300)
    min_p = min(min_p, s2 * max(0.0, 1.0 - tilt * cfac) * proj_ok)
  return min_p


@functools.lru_cache(None)
def _pre_rung_26_48(nb: int, mont5: float, success: float, c_ntt: float) -> float:
  b1, b2, wheel = 8192, 819200, 2310
  dp_l2, dp_g = _tree_branch_caps_tab(max(2600, nb - 1)); l2_max, g_max = dp_l2[nb - 1], dp_g[nb - 1]
  L_full, omega_max = max(2, ceil(nb / 64.0)), nb // 16; mul = mont5 * (l2_max / 25.0)
  G_est = ceil(b2 / wheel) + 1; m_hi = G_est * wheel + wheel // 2
  p_coinc = min(1.0, max(0, omega_max - 1) * (1.0 / b1 + 4.0 / (2.0 ** 13.0)))
  curves = ceil(log1p(-success) / log1p(-0.5 * _pre_rung_26_48_min_p_base() * (1.0 - p_coinc)))
  pi_b1, J = 1.26 * b1 / log(b1) + 2.0 * sqrt(b1), _PHI_HALF[wheel]
  s1_c = (1.1 * ceil(1.5 * b1) * 11 + 64.0) * mul + (2.0 + pi_b1) * g_max
  s23 = (11.0 * m_hi.bit_length() + 22.0 * b1.bit_length()) * mul + 3.0 * g_max + 20.0 * math.isqrt(m_hi)
  s2_ops = 1.1 * (ceil(1.5 * b1) * 11 + 6 * (wheel // 2 + G_est) + 3 * J * G_est)
  per_std = (s2_ops + 64.0 + 1.1 * J * G_est) * mul + (2.0 + pi_b1 + G_est + 2 * (max(2, J) - 1).bit_length() * omega_max) * g_max + max(1, omega_max // 2) * s23
  return curves * min(per_std, s1_c + _stage2_ntt3_ir(b1, b2, wheel, L_full, omega_max, l2_max, g_max, mont5, c_ntt))


@functools.lru_cache(None)
def _ecm_instr_core(fbits_tune: float, nb: int, mont5: float = 262.0, success: float = 0.999, c_ntt: float = 42.75) -> float:
  dp_l2, dp_g = _tree_branch_caps_tab(max(2600, nb - 1)); l2_max, g_max = dp_l2[nb - 1], dp_g[nb - 1]
  L_full, omega_max = max(2, ceil(nb / 64.0)), nb // 16
  mul_nb, mul = mont5 * ((L_full * L_full) / 25.0), mont5 * (l2_max / 25.0)
  pp_budget = 2 * omega_max * (2.0 ** 26) + (220.0 * (nb + omega_max) + (8.0 / 3.0) * omega_max * nb) * mul_nb
  k_ch = ceil(9.7e7 / max(1, nb))
  pre_ir = (2.0 * k_ch + 46.0 * omega_max) * mul + (ceil(k_ch / 64.0) + 46.0 * omega_max) * g_max
  if fbits_tune <= 26.0: return pre_ir + pp_budget
  if fbits_tune > 48.0: pre_ir += _pre_rung_26_48(nb, mont5, success, c_ntt); r_lo = 48.0
  else: r_lo = 26.0
  n_comp, b2_cap, hasse, l1ms = max(1, omega_max // 2), int(2.0 ** (r_lo - _LOG2_12)), 4.0 / (2.0 ** (0.5 * r_lo)), log1p(-success)
  best_cost, b1_tgt = float("inf"), 2.0 ** (0.155 * fbits_tune + 5.5)
  for b1 in sorted(_B1_FINE, key=lambda b: abs(log2(b / b1_tgt)))[:10]:
    p_coinc = min(1.0, max(0, omega_max - 1) * (1.0 / b1 + hasse))
    if p_coinc >= 1.0: continue
    proj_ok, pi_b1 = 1.0 - 1.0 / b1, (1.26 * b1 / log(b1) if b1 >= 17 else 7.0) + 2.0 * sqrt(b1)
    s1_c = (1.1 * ceil(1.5 * b1) * 11 + 64.0) * mul + (2.0 + pi_b1) * g_max
    if s1_c >= best_cost: continue
    u_b = (fbits_tune - _LOG2_12) / log2(b1)
    pc = max(0.0, 1.0 - (_rho_hi(max(u_b - 2.0, 1.0)) / max(_rho_lo(u_b), 1e-300)) * 2.0 / (sqrt(b1) * log(sqrt(b1))))
    if pc <= 0.0: continue
    s1_lo, b2_mx = _semismooth_lo_ecm(fbits_tune, b1, b1), min(b1 * 3000, b2_cap)
    if b2_mx <= b1: continue
    p1_hi = 0.5 * max(0.0, _semismooth_lo_ecm(fbits_tune, b1, b2_mx) - s1_lo) * pc * proj_ok * (1.0 - p_coinc)
    if p1_hi <= 1e-12 or ceil(l1ms / log1p(-p1_hi)) * s1_c >= best_cost: continue
    for ratio in _NTT3_RATIOS:
      b2 = b1 * ratio
      if b2 > b2_cap: continue
      p1 = 0.5 * max(0.0, (_semismooth_lo_ecm(fbits_tune, b1, b2) - s1_lo) * pc) * proj_ok * (1.0 - p_coinc)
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
          per_std = (s2_ops + 64.0 + 1.1 * J_w * G_est) * mul + (2.0 + pi_b1 + G_est + 2 * (max(2, J_w) - 1).bit_length() * omega_max) * g_max + fb_min
          best_cost = min(best_cost, curves * per_std)
        if G_est >= 4:
          d_w = min(J_w, G_est); nb_w = ceil(max(J_w, G_est) / float(d_w))
          if curves * (s1_c + (6.0 * (wheel // 2 + G_est) + 3.0 * (J_w + G_est) + 2.3 * nb_w * d_w) * mul + (nb_w + 2.0) * g_max + fb_min) < best_cost:
            best_cost = min(best_cost, curves * (s1_c + _stage2_ntt3_ir(b1, b2, wheel, L_full, omega_max, l2_max, g_max, mont5, c_ntt)))
  return best_cost + pp_budget + pre_ir


def _omit_tail_weights(omitted_law: dict, side: str, m_s_hi: int, slack: float):
  s = int(floor((slack - 1.0 - m_s_hi / 128.0) * 4))
  assert 300 <= s <= 640 and m_s_hi < 2560
  b0, fine, blk, _ = omitted_law[side]; fg: dict[int, float] = {}
  for idx in range(s - 300, len(fine)):
    if fine[idx]: xg = 64 * (-(-(301 + idx) // 256)); fg[xg] = fg.get(xg, 0.0) + fine[idx]
  for b_idx, v in enumerate(blk, 2):
    if v: fg[64 * b_idx] = fg.get(64 * b_idx, 0.0) + v
  return tuple((xg, v / b0) for xg, v in fg.items())


@functools.lru_cache(None)
def _omit_ub_from_wts(wts, m_prob_lo: int, n: float, iA: int, kA: int, kB: int, alpha: float, lx: float) -> float:
  iA24 = min(24, int(ceil(iA * 24.0 / MESH_N))) if iA > 0 else 0
  return sum(w * (_ss_upper2_ord(((m_prob_lo - xg) // 8) * 8, lx, n, iA24, kA, kB, 24, alpha) if m_prob_lo - xg >= 8 else 1.0) for xg, w in wts)


def _mesh_outward_ws(LX: float, n1: float, mb: int, bins: list[tuple[float, float]], wn: list[float], sn: list[float]):
  h = (n1 - LX) / float(mb); w_out, s_out = [], []
  for i in range(mb):
    lo, hi = LX + i * h, LX + (i + 1) * h
    ov = [j for j, (b0, b1) in enumerate(bins) if b1 > lo + 1e-9 and b0 < hi - 1e-9] or [len(bins) - 1]
    w_out.append(max(wn[j] for j in ov)); s_out.append(max(sn[j] for j in ov))
  return w_out, s_out


def _eval_root_hi_p_min_bl(base: float, nB: float, iA: int, kA: int, mesh: int, gates_idx_tau: list[tuple[int, float]], rth_f_hi: tuple[float, ...], m0_i: int) -> float:
  na = math.nextafter; base_fr, nB_fr = Fr(str(base)), Fr(str(nB)); h_fr = (nB_fr - base_fr) / Fr(mesh); h = float(h_fr)
  M_hi = [na(log1p(h / (base + i * h)), math.inf) for i in range(mesh)]
  gs = sorted(gates_idx_tau, key=lambda t: t[0]); G = len(gs); ks = [g[0] for g in gs] + [iA]; taus_fr = [Fr(str(g[1])) for g in gs]
  _lim_hi = functools.lru_cache(None)(lambda tfr, c: max(0, floor((tfr - c * base_fr) / h_fr) + 1))
  def _add_p(d, k, vec, off: int = 0):
    if not vec: return
    end = off + len(vec); cur = d.get(k)
    if cur is None: d[k] = ([0.0] * off + list(vec)) if off else list(vec)
    else:
      if len(cur) < end: cur.extend([0.0] * (end - len(cur)))
      cur[off:end] = map(_OP.add, cur[off:end], vec)
  def _pows_hi(seg, max_d: int, lim_max: int):
    pseg = _pk_k(seg, True)
    if pseg is None or max_d <= 0: return [None] * (max_d + 1)
    out, prev = [None, pseg], pseg
    for d in range(2, max_d + 1):
      nxt_p = _pm_k(prev, pseg, 0, lim_max, False, True)
      if not nxt_p: break
      prev = _pk_k([x / float(d) for x in nxt_p], True); out.append(prev)
      if prev is None: break
    if len(out) < max_d + 1: out.extend([None] * (max_d + 1 - len(out)))
    return out
  st: dict = {(0, 0): [1.0]}
  wBh = [M_hi[i] if i >= iA else 0.0 for i in range(min(mesh, _lim_hi(taus_fr[-1], 1)))]
  if any(wBh): st[(1, 1)] = wBh
  for g in range(G, 1, -1):
    lo_i, hi_i, tfr = ks[g - 1], ks[g], taus_fr[g - 1]
    ppk = _pows_hi(M_hi[lo_i:hi_i], min(kA + 1, max(1, int(tfr // base_fr))), max(1, _lim_hi(tfr, 1)))
    nxt: dict = {}
    for (c_hi, jB), poly in st.items():
      lim0 = _lim_hi(tfr, c_hi)
      if lim0 > 0 and any(poly[:lim0]): _add_p(nxt, (c_hi, jB), poly[:lim0])
      lim1 = _lim_hi(tfr, c_hi + 1)
      if lim1 <= lo_i: continue
      pp0 = _pk_k(poly[: lim1 - lo_i], True)
      if pp0 is None: continue
      for c_add in range(1, kA + jB - c_hi + 1):
        lim, off = _lim_hi(tfr, c_hi + c_add), c_add * lo_i
        if pp0[3] + off >= lim or c_add >= len(ppk) or ppk[c_add] is None: break
        lo_c, cur = _pm_k(pp0, ppk[c_add], off, lim, False, True, True)
        if cur: _add_p(nxt, (c_hi + c_add, jB), cur, lo_c)
    st = nxt
  hi_all, hi_j1 = {}, {}
  for (c, jB), vec in st.items():
    if c <= kA: _add_p(hi_all, c, vec)
    if jB == 1: _add_p(hi_j1, c, vec)
  lo_i, hi_i, tfr1 = ks[0], ks[1], taus_fr[0]
  ppk_h = _pows_hi(M_hi[lo_i:hi_i], kA, max(1, _lim_hi(tfr1, 1)))
  fin_hp: dict = {}
  for c_hi, poly in hi_all.items():
    lim0 = _lim_hi(tfr1, c_hi)
    if lim0 > 0 and any(poly[:lim0]): _add_p(fin_hp, c_hi, poly[:lim0])
    lim1 = _lim_hi(tfr1, c_hi + 1)
    if lim1 <= 0: continue
    pp0 = _pk_k(poly[:lim1], True)
    if pp0 is None: continue
    for c_add in range(1, kA - c_hi + 1):
      lim = _lim_hi(tfr1, c_hi + c_add)
      if pp0[3] >= lim or c_add >= len(ppk_h) or ppk_h[c_add] is None: break
      lo_c, cur = _pm_k(pp0, ppk_h[c_add], 0, lim, False, True, True)
      if cur: _add_p(fin_hp, c_hi + c_add, cur, lo_c)
  lim_th = _lim_hi(tfr1, kA + 1)
  if lim_th > 0:
    for c_hi, poly in hi_j1.items():
      nd = kA + 1 - c_hi
      if nd == 0: _add_p(fin_hp, kA + 1, poly[:lim_th])
      elif 0 < nd < len(ppk_h) and ppk_h[nd] is not None: _add_p(fin_hp, kA + 1, _pm_k(_pk_k(poly[:lim_th], True), ppk_h[nd], 0, lim_th, False, True))
  inv_dm, h_dm, PAD = 16.0, h * 16.0, 2048
  W_hp = [0.0] * (PAD + len(rth_f_hi)); hi_min, hi_max = len(W_hp), 0
  for j, vp in fin_hp.items():
    r0_b = (m0_i - j * (base + h)) * inv_dm - 1e-12
    for i, vp_i in enumerate(vp):
      if vp_i:
        kk = PAD + floor(r0_b - i * h_dm); W_hp[kk] += vp_i
        hi_min, hi_max = min(hi_min, kk), max(hi_max, kk)
  sl_hp = W_hp[hi_min : hi_max + 1]
  return _SUMPROD(sl_hp, ((1.0,) * PAD + rth_f_hi)[hi_min : hi_min + len(sl_hp)]) * (1.0 + 1e-11)


def _build_root_lo_scap(base: float, nB: float, iA: int, kA: int, mesh: int, gates_idx_tau: list[tuple[int, float]], s_int: list[int], s_cap: int):
  na = math.nextafter; base_fr, nB_fr = Fr(str(base)), Fr(str(nB)); h_fr = (nB_fr - base_fr) / Fr(mesh); h = float(h_fr)
  M_lo = [na(log1p(h / (base + i * h)), 0.0) for i in range(mesh)]
  gs = sorted(gates_idx_tau, key=lambda t: t[0]); G = len(gs); ks = [g[0] for g in gs] + [iA]; taus_fr = [Fr(str(g[1])) for g in gs]
  _lim_lo = functools.lru_cache(None)(lambda tfr, c: max(0, floor((tfr - c * base_fr) / h_fr - c) + 1))
  def _add_p(d, key, vec, off: int = 0):
    if not vec: return
    end = off + len(vec); cur = d.get(key)
    if cur is None: d[key] = ([0.0] * off + list(vec)) if off else list(vec)
    else:
      if len(cur) < end: cur.extend([0.0] * (end - len(cur)))
      cur[off:end] = map(_OP.add, cur[off:end], vec)
  def _pows_pk(seg, max_d: int, lim_max: int):
    pseg = _pk_k(seg, False)
    if pseg is None or max_d <= 0: return [None] * (max_d + 1)
    out, prev = [None, pseg], pseg
    for d in range(2, max_d + 1):
      nxt_p = _pm_k(prev, pseg, 0, lim_max, False, False)
      if not nxt_p: break
      prev = _pk_k([x / float(d) for x in nxt_p], False); out.append(prev)
      if prev is None: break
    if len(out) < max_d + 1: out.extend([None] * (max_d + 1 - len(out)))
    return out
  st: dict = {(0, 0, 0): [1.0]}
  for k in range(iA, min(mesh, _lim_lo(taus_fr[-1], 1))):
    sk = s_int[k]
    if sk <= s_cap:
      vec = st.setdefault((1, sk, 1), [0.0] * (k + 1))
      if len(vec) <= k: vec.extend([0.0] * (k + 1 - len(vec)))
      vec[k] += M_lo[k]
  for g in range(G, 1, -1):
    lo_i, hi_i, tfr = ks[g - 1], ks[g], taus_fr[g - 1]
    sg: dict[int, list[int]] = {}
    for k in range(lo_i, hi_i): sg.setdefault(s_int[k], []).append(k)
    for sv, klist in sorted(sg.items()):
      k0, k1 = klist[0], klist[-1] + 1
      seg = [M_lo[k] if k in klist else 0.0 for k in range(k0, k1)]
      max_add, lim_g = min(kA, s_cap // max(1, sv)), _lim_lo(tfr, 1)
      pows = _pows_pk(seg[: max(1, lim_g)], max_add, max(1, lim_g))
      nxt: dict = {}
      for (c_hi, s_tot, jB), poly in st.items():
        lim0 = _lim_lo(tfr, c_hi)
        if lim0 > 0 and any(poly[:lim0]): _add_p(nxt, (c_hi, s_tot, jB), poly[:lim0])
        max_c = min(max_add, kA + jB - c_hi, (s_cap - s_tot) // max(1, sv))
        lim1 = _lim_lo(tfr, c_hi + 1)
        if max_c < 1 or lim1 <= k0: continue
        pp0 = _pk_k(poly[: lim1 - k0], False)
        if pp0 is None: continue
        for d in range(1, max_c + 1):
          lim, off = _lim_lo(tfr, c_hi + d), d * k0
          if pows[d] is None or pp0[3] + off >= lim: break
          lo_c, res_v = _pm_k(pp0, pows[d], off, lim, False, False, True)
          if res_v: _add_p(nxt, (c_hi + d, s_tot + d * sv, jB), res_v, lo_c)
      st = nxt
  lo_all, lo_j1 = {}, {}
  for (c_hi, s_tot, jB), poly in st.items():
    if c_hi <= kA: _add_p(lo_all, (c_hi, s_tot), poly)
    if jB == 1: _add_p(lo_j1, (c_hi, s_tot), poly)
  lo_i, hi_i, tfr1 = ks[0], ks[1], taus_fr[0]
  sg0: dict[int, list[int]] = {}
  for k in range(lo_i, hi_i): sg0.setdefault(s_int[k], []).append(k)
  sg_items0 = sorted(sg0.items())
  def _step0(d_map, sv: int, klist: list[int], j1_lim: int, exact_kA1: bool, collapse: bool):
    k0, k1 = klist[0], klist[-1] + 1
    seg = [M_lo[k] if k in klist else 0.0 for k in range(k0, k1)]
    max_add, lim_g = min(kA, s_cap // max(1, sv)), _lim_lo(tfr1, 1)
    pows = _pows_pk(seg[: max(1, lim_g)], max_add, max(1, lim_g)); out: dict = {}
    for (c_hi, s_tot), poly in d_map.items():
      if not exact_kA1:
        lim0 = _lim_lo(tfr1, c_hi)
        if lim0 > 0 and any(poly[:lim0]): _add_p(out, c_hi if collapse else (c_hi, s_tot), poly[:lim0])
        max_c = min(max_add, j1_lim - c_hi, (s_cap - s_tot) // max(1, sv))
        lim1 = _lim_lo(tfr1, c_hi + 1)
        if max_c < 1 or lim1 <= k0: continue
        pp0 = _pk_k(poly[: lim1 - k0], False)
        if pp0 is None: continue
        for d in range(1, max_c + 1):
          lim, off = _lim_lo(tfr1, c_hi + d), d * k0
          if pows[d] is None or pp0[3] + off >= lim: break
          lo_c, res_v = _pm_k(pp0, pows[d], off, lim, False, False, True)
          if res_v: _add_p(out, (c_hi + d) if collapse else (c_hi + d, s_tot + d * sv), res_v, lo_c)
      else:
        nd, lim_tl = kA + 1 - c_hi, _lim_lo(tfr1, kA + 1)
        if lim_tl <= 0: continue
        if nd == 0 and any(poly[:lim_tl]): _add_p(out, kA + 1, poly[:lim_tl])
        elif 0 < nd <= max_add and s_tot + nd * sv <= s_cap and pows[nd] is not None and nd * k0 < lim_tl:
          pp0 = _pk_k(poly[: lim_tl - nd * k0], False)
          if pp0 is not None and pp0[3] + nd * k0 < lim_tl:
            lo_c, res_v = _pm_k(pp0, pows[nd], nd * k0, lim_tl, False, False, True)
            if res_v: _add_p(out, kA + 1, res_v, lo_c)
    return out
  cur_all, cur_j1, fin_lo = lo_all, lo_j1, {}
  for gi0, (sv, klist) in enumerate(sg_items0):
    if gi0 < len(sg_items0) - 1:
      cur_all = _step0(cur_all, sv, klist, kA, False, False)
      cur_j1 = _step0(cur_j1, sv, klist, kA + 1, False, False)
    else:
      fin_lo = _step0(cur_all, sv, klist, kA, False, True)
      for k_c, vec in _step0(cur_j1, sv, klist, kA + 1, True, True).items(): _add_p(fin_lo, k_c, vec)
  return fin_lo, h


def evaluate_stage4_clean_live(cm: dict, tbl: dict) -> dict:
  unit_ir = float(cm["unit_ir"])
  s4 = cm["stage4"]
  rows = dict(cm["ledger"]["rows"])
  assert s4["uses_bkz"] is False and s4["eager_complete_ball"] is True
  vl_res = verify_vl022_zero_bkz_boot48_live(tbl)
  PAIR_SETUP, LLL_NODE = _bareiss_node_costs_live()
  dvor_res = verify_d_vor_unified_cert_live(tbl)
  w24_dvor = tuple(dvor_res["w24_vor_cert"])
  w6_dvor = tuple(sum(w24_dvor[4 * j : 4 * j + 4]) for j in range(6))

  ds = tbl["h39_descent_stats"]
  cells = {int(k): int(v) for k, v in ds["cells_16d"].items()}
  cal_res = verify_pt3d_descbk_calib_live(tbl["pt3d_descbk_calib"], cells)
  tw, omitted_law = ds["tower"], ds["omitted_law"]
  LOG2U8, AF, AG, CF = float(tw["log2_U8"]), float(tw["alpha_f"]), float(tw["alpha_g"]), float(omitted_law["counted_fraction"])

  v17 = tbl["v17_detcap_box_calib"]
  cf_u6, cg_u24 = tuple(float(x) for x in v17["cf_upper6"]), tuple(float(x) for x in v17["cg_upper24"])
  cf_lo_box, cg_lo_box, cf_hi_box, cg_hi_box = float(v17["cf_lo_box"]), float(v17["cg_lo_box"]), float(v17["cf_hi_box_ecm"]), float(v17["cg_hi_box_ecm"])
  qbins_sub_sp = [(cf_u6[j], cg_u24[4 * j + q]) for j in range(6) for q in range(4)]
  qbins_6_sp = [(cf_u6[j], max(cg_u24[4 * j : 4 * j + 4])) for j in range(6)]
  cf_lo_b = (cf_lo_box,) + cf_u6[:-1]

  sc = tbl["stage4_schedule"]
  Bf, Bg, LX = float(sc["Bf"]), float(sc["Bg"]), float(sc["LX"])
  Nf_eff, Ng_eff, l2_rels, one_minus_h = float(sc["Nf_eff"]), float(sc["Ng_eff"]), float(sc["l2_rels"]), float(sc["one_minus_h"])
  assert one_minus_h <= float(cm["stage3"]["one_minus_h_min_u33"]) and abs(l2_rels - (float(cm["operating_point"]["log2_Up"]) + log2(float(cm["operating_point"]["exc"])))) < 1e-5

  rth_f_lo, rth_f_hi, dm, th_f_lx = _build_rho_th_pair(Bf, LX, round(Nf_eff / Bf, 6), round(l2_rels, 6), one_minus_h, dm=DM_VOLT, max_m=2480.0, need_hi=True)
  rth_g_lo, _, dm_g, th_g_lx = _build_rho_th_pair(Bg, LX, round(Ng_eff / Bg, 6), round(l2_rels, 6), one_minus_h, dm=DM_VOLT, max_m=1500.0, need_hi=False)

  bins = [(70.0 + 2.5 * i, 70.0 + 2.5 * (i + 1)) for i in range(70)]
  b_starts = [b[0] for b in bins]
  sched, bspec = sc["sched"], sc["boot_spec"]
  assert len(sched) == 140
  SLACK, NORMS, TDIV, PRIME, IDEAL = 96.0, float(1 << 20), float(1 << 20), float(1 << 23), float(1 << 27)
  MONT5, C_NTT, leaf_ir, swar_ir, phi_vor, tile_test, c_env = 262.0, 42.75, 6.35, 0.18164, 0.240, 0.15, 2.00
  ecm_succ, eps_ecm = 1.0 - 1e-8, 1e-8
  _ecm_int = lambda fb, nb: _ecm_instr_core(round(ceil(fb / 2.0) * 2.0 + 0.05, 4), ((int(ceil(nb)) + 63) // 64) * 64, MONT5, ecm_succ, C_NTT)
  pairs_m = 2.0 * (2.0 ** _log2li_upper(LX))
  D_f, D_g, s_f, s_g = [], [], [], []
  min_mu24, min_mu6, max_R, max_ram_b, max_em = float("inf"), float("inf"), 0, 0, 0.0
  cf_c, cg_c, _om_wc = {}, {}, {}
  _strict_max_in = lambda arr, lo_x, hi_x: max((arr[i] for i in range(len(arr)) if b_starts[i] < hi_x - 1e-9 and (b_starts[i] + 2.5) > lo_x + 1e-9), default=0.0)

  for bi, (b0, b1) in enumerate(bins):
    for si, side in enumerate(("f", "g")):
      nv, iA, kA_n, kB_n, R = float(sched[2 * bi + si][0]), int(sched[2 * bi + si][1]), int(sched[2 * bi + si][2]), int(sched[2 * bi + si][3]), int(sched[2 * bi + si][4])
      assert 16 <= R <= 88 <= 90
      nA = LX + iA * (nv - LX) / 96.0 if nv > LX else LX
      if kA_n > 0: assert nA < b0 - 1e-4
      if kB_n > 0: assert nv < b0 - 1e-4
      T0 = kA_n * nA + kB_n * nv; T, C_R = T0 + SLACK, cells[R]; S = log2(C_R)
      c_hi, c_lo = (b1 + S) / 16.0, (b0 + S) / 16.0
      sf_h, sg_h = (b0 if side == "f" else 0.0), (b0 if side == "g" else 0.0)
      sf_l, sg_l = (b1 if side == "f" else 0.0), (b1 if side == "g" else 0.0)
      nf_mx, ng_mx = 72.0 * c_hi + cf_hi_box - sf_h, 24.0 * c_hi + LOG2U8 + cg_hi_box - sg_h
      pri_24 = sum(w24_dvor[jb] * _ss_thinned_lb(ceil(72.0 * c_hi + cf - sf_h), LX, nv, iA, kA_n, kB_n, 96, AF, rth_f_lo, dm, cf_c) * _ss_thinned_lb(ceil(24.0 * c_hi + LOG2U8 + cg - sg_h), LX, nv, iA, kA_n, kB_n, 96, AG, rth_g_lo, dm_g, cg_c) for jb, (cf, cg) in enumerate(qbins_sub_sp))
      pr6_ray = sum(w_c * _ss_thinned_lb(ceil(72.0 * c_hi + cf - sf_h), LX, nv, iA, kA_n, kB_n, 96, AF, rth_f_lo, dm, cf_c) * _ss_thinned_lb(ceil(24.0 * c_hi + LOG2U8 + cg - sg_h), LX, nv, iA, kA_n, kB_n, 96, AG, rth_g_lo, dm_g, cg_c) for (cf, cg), w_c in zip(qbins_6_sp, w6_dvor))
      cell_ir, _, _, b1_bytes = desc_sieve_cell_ir_bytes_dvor(R, LX, C_R, leaf_ir, swar_ir, phi_vor, tile_test)
      assert b1_bytes + 768 < (1 << 63)
      iA24 = min(24, int(ceil(iA * 24.0 / 96.0))) if iA > 0 else 0
      nfl_box, ngl_box = 72.0 * c_lo + cf_lo_box - sf_l, 24.0 * c_lo + LOG2U8 + cg_lo_box - sg_l
      sv_norms = _smooth_part_upper(nfl_box - T, LX) * _smooth_part_upper(ngl_box - T, LX)
      p0f, p0g = _surv_upper(nfl_box, LX, T0), _surv_upper(ngl_box, LX, T0)
      pTf, pTg = _surv_upper(nfl_box, LX, T), _surv_upper(ngl_box, LX, T)
      sv0, sv, sv_fg0, sv_f0g = p0f * p0g, pTf * pTg, pTf * p0g, p0f * pTg
      pr_hi_ub = _ss_upper2_ord(max(2, (int(floor(nfl_box)) // 8) * 8), LX, nv, iA24, kA_n, kB_n, 24, AF) * _ss_upper2_ord(max(2, (int(floor(ngl_box)) // 8) * 8), LX, nv, iA24, kA_n, kB_n, 24, AG)
      ef1, eg1 = float(ceil(_ecm_int(LX, nf_mx))), float(ceil(_ecm_int(LX, ng_mx)))
      e_s2 = 0.0 if (kA_n + kB_n == 0) else float(ceil(2.0 * _ecm_int(nA, T0) + max(2, 2 * (kA_n + kB_n)) * PRIME + max(1, 2 * (kA_n + kB_n)) * IDEAL))
      C_hi = float(C_R)
      own_sieve = float(ceil(LLL_NODE + pairs_m * PAIR_SETUP + C_hi * c_env * (cell_ir + 0.02 * phi_vor) + NORMS + C_hi * ((sv_norms + pr_hi_ub) * NORMS + (sv + pr_hi_ub) * TDIV + min((sv + pr_hi_ub) * eg1 + (sv_fg0 + pr_hi_ub) * ef1, (sv + pr_hi_ub) * ef1 + (sv_f0g + pr_hi_ub) * eg1) + (sv0 + pr_hi_ub) * e_s2)))
      own_direct = float(ceil(LLL_NODE + NORMS + C_hi * (8.02 + NORMS + TDIV + ef1 + eg1) + C_hi * (sv0 + pr_hi_ub) * e_s2))
      assert own_sieve <= own_direct
      nf_c, ng_c = ceil(nf_mx), ceil(ng_mx)
      if ("f", nf_c) not in _om_wc: _om_wc[("f", nf_c)] = _omit_tail_weights(omitted_law, "f", nf_c, SLACK)
      if ("g", ng_c) not in _om_wc: _om_wc[("g", ng_c)] = _omit_tail_weights(omitted_law, "g", ng_c, SLACK)
      wf_om, wg_om = _om_wc[("f", nf_c)], _om_wc[("g", ng_c)]
      mf_lo_l = [max(2, (int(floor(72.0 * c_lo + cf_lo_b[jb // 4] - sf_l)) // 8) * 8) for jb in range(24)]
      mg_lo_l = [max(2, (int(floor(24.0 * c_lo + LOG2U8 + (cg_lo_box if (jb % 4) == 0 else cg_u24[jb - 1]) - sg_l)) // 8) * 8) for jb in range(24)]
      pf_m = {m: _ss_upper2_ord(m, LX, nv, iA24, kA_n, kB_n, 24, AF) for m in set(mf_lo_l)}
      pg_m = {m: _ss_upper2_ord(m, LX, nv, iA24, kA_n, kB_n, 24, AG) for m in set(mg_lo_l)}
      of_m = {m: _omit_ub_from_wts(wf_om, m, nv, iA, kA_n, kB_n, AF, LX) for m in set(mf_lo_l)}
      og_m = {m: _omit_ub_from_wts(wg_om, m, nv, iA, kA_n, kB_n, AG, LX) for m in set(mg_lo_l)}
      om24_ub = [of_m[mf] * pg_m[mg] + pf_m[mf] * og_m[mg] for mf, mg in zip(mf_lo_l, mg_lo_l)]
      mu24 = C_R * max(0.0, pri_24 - sum(w24_dvor[jb] * om24_ub[jb] for jb in range(24))) * CF
      mu6 = C_R * max(0.0, pr6_ray - sum(w6_dvor[j] * max(om24_ub[4 * j : 4 * j + 4]) for j in range(6))) * CF
      assert mu24 >= 300.0 and mu6 >= 100.0
      em = (ceil((nf_mx + ng_mx) / 16.0) + 2 * (kA_n + kB_n)) * eps_ecm
      min_mu24, min_mu6, max_R, max_ram_b, max_em = min(min_mu24, mu24), min(min_mu6, mu6), max(max_R, R), max(max_ram_b, b1_bytes), max(max_em, em)
      cw = (kA_n * (_strict_max_in(D_f, LX, nA) + _strict_max_in(D_g, LX, nA)) if kA_n else 0.0) + (kB_n * (_strict_max_in(D_f, nA, nv) + _strict_max_in(D_g, nA, nv)) if kB_n else 0.0)
      cs = (kA_n * (int(_strict_max_in(s_f, LX, nA)) + int(_strict_max_in(s_g, LX, nA))) if kA_n else 0) + (kB_n * (int(_strict_max_in(s_f, nA, nv)) + int(_strict_max_in(s_g, nA, nv))) if kB_n else 0)
      tw_u, sl_i = own_sieve / unit_ir + cw, 1 + cs
      if si == 0: D_f.append(tw_u); s_f.append(float(sl_i))
      else: D_g.append(tw_u); s_g.append(float(sl_i))

  n1, iA_b, kA, mb, s_cap = float(bspec["n1"]), int(bspec["iA_b"]), int(bspec["kA"]), int(bspec["mesh_b"]), int(bspec["s_cap"])
  assert s_cap == int(s4["S_det"]) == 80
  h_b = (n1 - LX) / float(mb); nA_b = LX + iA_b * h_b
  g_idx_tau = [(int(x[0]), float(x[1])) for x in bspec["g_idx_tau"]]
  gates_x_tau = [(LX + kg * h_b, tg) for kg, tg in g_idx_tau]
  p_gate_lb = int(bspec["p_gate_lb_num"]) / float(bspec["p_gate_lb_den"])
  m0_i, m1_i = int(s4["boot_m_min"]), int(s4["boot_m_max"])
  assert m0_i == 2269 and m1_i == 2369
  p_hi = _eval_root_hi_p_min_bl(LX, n1, iA_b, kA, mb, g_idx_tau, rth_f_hi, m0_i)
  det_b = 1.0 - 1e-5 * (float(m1_i) / 16.0 + kA + 1.0)
  _eb = lambda fb, nb: _ecm_instr_core(round(ceil(fb / 2.0) * 2.0 + 0.05, 4), ((int(ceil(nb)) + 63) // 64) * 64, MONT5, 0.99999, C_NTT)
  W_pre = float(vl_res["lll_boot48_ir"]) + NORMS + float(1 << 24)
  W_ecm = TDIV + _eb(LX, float(m1_i))
  for gi, (xg, tg) in enumerate(gates_x_tau):
    xn = gates_x_tau[gi + 1][0] if gi + 1 < len(gates_x_tau) else nA_b
    W_ecm += (_surv_upper(float(m0_i), xg, tg) + p_hi) * (_eb(xn, tg) + ((kA + 1) * (PRIME + IDEAL) if gi == len(gates_x_tau) - 1 else 0.0))
  w_m, s_m = _mesh_outward_ws(LX, n1, mb, bins, D_f, s_f)
  fin_lo, h_sc = _build_root_lo_scap(LX, n1, iA_b, kA, mb, g_idx_tau, [int(round(sv)) for sv in s_m], s_cap)
  PAD = 2048; r_lo_p = (1.0,) * PAD + rth_f_lo
  W_lo = [0.0] * (PAD + len(rth_f_lo) - 16 * (m1_i - m0_i)); lmin, lmax = len(W_lo), 0
  for j, vec in fin_lo.items():
    r0 = (m0_i - j * LX) * 16.0 + 1e-12
    for i, val in enumerate(vec):
      if val:
        kk = PAD + ceil(r0 - i * h_sc * 16.0); W_lo[kk] += val
        lmin, lmax = min(lmin, kk), max(lmax, kk)
  sl_lo = W_lo[lmin : lmax + 1]
  e_lo = min(_SUMPROD(sl_lo, r_lo_p[lmin + 16 * (bl - m0_i) : lmin + 16 * (bl - m0_i) + len(sl_lo)]) * (1.0 - 1e-11) for bl in range(m0_i, m1_i + 1))
  prob_lat = (e_lo / float(s4["BA"])) * min(float(s4["p_gate_cap"]), p_gate_lb) * 0.95 * CF * det_b
  boot_1_u = ((W_pre + W_ecm) / prob_lat) / unit_ir
  d_root_1_u = _det_5g_scap_max_w(LX, n1, iA_b, kA, mb, g_idx_tau, w_m, s_m, s_cap)

  lam_min_24, lam_min_s6 = floor(min_mu24 * 100.0) / 100.0, floor(min_mu6 * 100.0) / 100.0
  ev_p = eval_h5_pz_from_roots(boot_1_u, d_root_1_u, lam_min_24, max_em, s_cap, float(s4["m_0"]), float(s4["c_tilde"]), float(s4["H_shot"]), str(cm["ledger"]["p_floor"]))
  assert ev_p["feasible"] and ev_p["K_retry"] == int(s4["K_retry"]) and ev_p["two_u_ub"] <= rows["both_individual_logs_exp"]
  assert ev_p["p_slot_ub"] == float(s4["p_slot_ub"]) and ev_p["q_lb"] == float(s4["q_lb"])

  cohorts_res = verify_raw_cohorts_and_geom_live(tbl, ev_p["q_lb"], s_cap, float(s4["m_0"]), float(s4["c_tilde"]), float(s4["H_shot"]), sp_fns=(_smooth_part_upper, _surv_upper, _ss_upper2_ord, _ss_lower_ord, _psurv), rth_tables=(rth_f_lo, rth_g_lo, dm))
  return {
    "ok": True, "uses_bkz": False, "eager_complete_ball": True,
    "vl022_zero_bkz_boot48": vl_res, "d_vor_unified_cert": {k: v for k, v in dvor_res.items() if k != "w24_vor_cert"},
    "pt3d_descbk_calib": cal_res, "pair_setup_ir": int(PAIR_SETUP), "lll_node_ir": int(LLL_NODE),
    "min_mu_ray_24": lam_min_24, "min_mu_ray_strict6": lam_min_s6,
    "max_R_used": max_R, "max_b1_ram_bytes": max_ram_b, "max_b1_ram_log2_B": ceil(log2(max_ram_b) * 1e4) / 1e4,
    "max_ecm_miss": round(max_em, 9), "theta_f_LX": round(th_f_lx, 5), "theta_g_LX": round(th_g_lx, 5),
    "boot_CF": round(CF, 5), "boot_det_b": round(det_b, 5),
    "boot_1_u": boot_1_u, "d_root_1_u": d_root_1_u, "h5_pz_primary": ev_p,
    "raw_cohorts_and_geom": cohorts_res,
  }

