"""verify_stage4_boot.py — Live Single-Basis Job #3 Pure-LLL 48D Boot (`job3_h39_u24_k44`, S=64)
+ Live Pure-Stdlib Legacy 16D `E_16 cap C_6` Mode-A Descent DP & Exact 3-Gate 48D Boot Verifier.

Computes `Phi_tree`, `min_mu`, `max_phi`, `boot_u`, `sub_u`, and `two_u` LIVE from scratch
(zero hardcoded Stage-4 output literals!), using exact legacy empty-ball floor law
`p0_modeA(mu) = max(0.001, 1 / (1 + 0.5 * mu))` and the strictly disjoint 2,048-target `lll_B0` holdout
(`CP95_eq = 0.998200`; original `1,280`-target dev selection set kept strictly separate).
All conditional descent and opened-run assumptions are disclosed as exploratory-v1 Mode-A premises
(H1..H5, H-EB1, H-ECM, H-R, H-X); no bespoke tail-proof claim is asserted.
"""
from __future__ import annotations

import functools
import math
import operator as _OP
import random
import struct
from bisect import bisect_left
from decimal import Decimal, localcontext
from fractions import Fraction as Fr
from itertools import combinations_with_replacement
from math import ceil, exp, factorial, floor, log, log1p, log2, sqrt

from audit_algebra import NTT3_PRIMES, P_BLS, int_det
from verify_stage3_hx import verify_boot48_lifting_and_lll_live, verify_h39_h5_dispersion_live

LN2 = log(2.0)
UNIT = 20000.0
KMAX = 42
RSTEP = 1.0 / 1024.0
MESH_N = 96
_SUMPROD = getattr(math, "sumprod", lambda a, b, _m=_OP.mul: math.fsum(map(_m, a, b)))
_NTT3_PROD = NTT3_PRIMES[0] * NTT3_PRIMES[1] * NTT3_PRIMES[2]

G8_CM = (
  (32, -16, -16, 8, 12, -12, 0, -12),
  (-16, 32, 8, -16, 0, 12, 12, 0),
  (-16, 8, 37, -18, 1, 13, -14, 13),
  (8, -16, -18, 37, -14, 1, 1, -14),
  (12, 0, 1, -14, 40, -20, 9, 1),
  (-12, 12, 13, 1, -20, 40, -10, 9),
  (0, 12, -14, 1, 9, -10, 40, -20),
  (-12, 0, 13, -14, 1, 9, -20, 40),
)


def _leading_minors_int(M) -> list[int]:
  n = len(M)
  A = [list(row) for row in M]
  prev = 1
  out = []
  for k in range(n):
    pk = A[k][k]
    out.append(pk)
    for i in range(k + 1, n):
      aik = A[i][k]
      for j in range(k + 1, n):
        A[i][j] = (A[i][j] * pk - aik * A[k][j]) // prev
    prev = pk
  return out


def _is_pd_int_sylvester(M, shift_num: int, shift_den: int, sign: int = 1) -> bool:
  """Exact integer Bareiss Sylvester PD proof: sign*(shift_den*M - shift_num*I) > 0."""
  n = len(M)
  A = [[sign * (shift_den * M[i][j] - (shift_num if i == j else 0)) for j in range(n)] for i in range(n)]
  prev = 1
  for k in range(n):
    pk = A[k][k]
    if pk <= 0:
      return False
    for i in range(k + 1, n):
      aik = A[i][k]
      for j in range(k + 1, n):
        A[i][j] = (A[i][j] * pk - aik * A[k][j]) // prev
    prev = pk
  return True


def _dec_log2_bounds(num: int, den: int) -> tuple[float, float]:
  with localcontext() as ctx:
    ctx.prec = 50
    v = (Decimal(num) / Decimal(den)).ln() / Decimal(2).ln()
    fv = float(v)
    return math.nextafter(fv, -math.inf), math.nextafter(fv, math.inf)


def _ironclad_abel_bareiss(dim: int, d_init: list[int], b2_max_bits: float, lam_min: float, stages: list[tuple[int, int]], ex_ir: int = 0) -> dict:
  Z = math.nextafter(log2(d_init[-1]), math.inf)
  I_sum = sum(x.bit_length() for x in d_init[:-1])
  x_min = sum(max(0.0, k * math.nextafter(log2(lam_min), -math.inf)) for k in range(1, dim))
  up, ws, fx = [float(I_sum)], [], 0.0
  mx_d = mx_l = mx_q = mx_B = mx_it = 0
  for ix, (nu, de) in enumerate(stages):
    al, _ = _dec_log2_bounds(de, nu)
    _, W_now = _dec_log2_bounds(4 * de, 4 * nu - de)
    if ix == 0:
      a = [0] + [x.bit_length() for x in d_init]
    else:
      pn, pd = stages[ix - 1]
      _, W_prev = _dec_log2_bounds(4 * pd, 4 * pn - pd)
      a = [0] + [min(d_init[k - 1].bit_length(), floor(k * (dim - k) / 2.0 * W_prev + (k / float(dim)) * Z) + 2) for k in range(1, dim + 1)]
    bk_bits = 0.5 * (b2_max_bits + log2((dim + 3) / 4.0))
    mu_mid_bits = max(1.0, bk_bits - 0.5 * log2(lam_min) + 0.5 * (dim - 2) * W_now + (dim - 2) * log2(1.5) + 2.0)
    bl_coord_bits = max(1.0, bk_bits - 0.5 * log2(lam_min) + 1.0)
    D_ = [0] + [(a[k] + 63) // 64 for k in range(1, dim + 1)]
    lam_bits = [0] + [ceil(max(a[k] + mu_mid_bits, 0.5 * (a[k] + a[k - 1]) + bk_bits + 2.0)) for k in range(1, dim + 1)]
    U_ = [0] + [(lam_bits[k] + 63) // 64 for k in range(1, dim + 1)]
    X, cb = (ceil(mu_mid_bits) + 63) // 64, (ceil(bl_coord_bits) + 63) // 64
    vc = dim * (8 * X * cb + 8 * (X + cb) + 16)
    f_sr = sum(16 * U_[l] * D_[l] + 64 * U_[l] + 64 + vc + sum(8 * X * D_[j] + 8 * (X + D_[j]) + 8 for j in range(1, l + 1)) for l in range(1, dim))
    D_max, U_max = max(D_[1:]), max(U_[1:])
    lv = 3 * (8 * D_max * D_max + 16 * D_max) + 64
    g_sw = 0
    for j in range(1, dim):
      dj = max(D_[j - 1] if j > 1 else 1, D_[j], D_[j + 1])
      uj = max(U_[j], U_[j + 1])
      sw_j = 2 * (8 * dj * dj + 16 * dj) + 16 * (2 * dj) * D_[j] + 128 + (dim - j) * 2 * (2 * (8 * uj * dj + 8 * (uj + dj)) + 16 * (uj + dj) * D_[j] + 64) + 4 * dim
      if sw_j > g_sw:
        g_sw = sw_j
    cs = 2 * f_sr + 2 * lv + g_sw
    gram_init = dim**3 * (8 * cb * cb + 16) + (dim**3 // 3 + dim * dim) * (8 * U_max * D_max + 8 * U_max * U_max + 16 * (2 * U_max) * D_max + 64)
    fx += (dim - 1) * (f_sr + lv) + gram_init
    ws.append((cs, al, cs / al))
    md_s, ml_s = max(a[1:]), max(lam_bits[1:])
    mx_d, mx_l = max(mx_d, md_s), max(mx_l, ml_s)
    mx_q = max(mx_q, ceil(mu_mid_bits))
    mx_B = max(mx_B, ceil(bl_coord_bits + mu_mid_bits + log2(dim) + 2.0))
    mx_it = max(mx_it, 2 * max(md_s, ml_s) + 2)
    up.append(max(x_min, sum(min(d_init[k - 1].bit_length(), (k / float(dim)) * Z + k * (dim - k) / 2.0 * W_now) for k in range(1, dim))) if ix < len(stages) - 1 else x_min)
  wm, cr = [], 0.0
  for cs, al, w_ in ws:
    cr = max(cr, w_)
    wm.append(cr)
  q_ir = int(ceil(fx + sum(wm[r] * max(0.0, up[r] - up[r + 1]) + ws[r][0] for r in range(len(stages)))) + ex_ir)
  s_max = sum(ceil(max(0.0, up[r] - up[r + 1]) / ws[r][1]) for r in range(len(stages)))
  return {"ir": q_ir, "s_max_abel": s_max, "d_ub": mx_d, "lam_ub": mx_l, "q_ub": mx_q, "B_ub": mx_B, "init_ub": mx_it}


@functools.lru_cache(None)
def _bareiss_node_costs_live() -> tuple[float, float]:
  """Live exact 16D Bareiss PAIR_SETUP & LLL_NODE bounds certified from G8_CM Sylvester brackets."""
  assert _is_pd_int_sylvester(G8_CM, 404, 100, +1) and _is_pd_int_sylvester(G8_CM, 10000, 100, -1)
  p76 = (1 << 76) - 1
  ps = float(_ironclad_abel_bareiss(16, [p76 * p76] * 16, log2(p76 * p76 + 1), 1.0, [(3, 8), (1, 2), (5, 8), (2, 3)], ex_ir=20000)["ir"])
  T8 = _leading_minors_int(G8_CM)
  BD16 = T8 + [T8[7] * T8[k - 9] for k in range(9, 17)]
  qm = (1 << 280) - 1
  ln = float(_ironclad_abel_bareiss(16, [qm * qm * BD16[k - 1] for k in range(1, 17)], log2(100.0 * (qm * qm + 1)), 4.04, [(3, 8), (1, 2), (5, 8), (3, 4), (9, 10)])["ir"])
  return ps, ln


# =============================================================================
# Outward-Rounded Dickman, Buchstab, ECM, Strict Thinned-Dickman LB & KNAP-3G
# =============================================================================
@functools.lru_cache(None)
def _rho_tables():
  with localcontext() as ctx:
    ctx.prec = 140
    zero, one = Decimal(0), Decimal(1)
    nt = 320
    coefs = [None, [one] + [zero] * (nt - 1)]
    for k in range(2, KMAX + 1):
      prev, c = coefs[k - 1], [zero] * nt
      for m in range(nt - 1):
        c[m + 1] = (prev[m] + m * c[m]) / (k * (m + 1))
      c[0] = prev[0] - sum(c[1:])
      coefs.append(c)
    rev = [None]
    for c in coefs[1:]:
      big = max(abs(x) for x in c)
      while len(c) > 1 and abs(c[-1]) < big * Decimal("1e-25"):
        c = c[:-1]
      rev.append(tuple(float(x) for x in reversed(c)))

  def _ser(u: float) -> float:
    if u <= 1.0:
      return 1.0
    k = ceil(u)
    if k > KMAX:
      return 0.0
    x, v = k - u, 0.0
    for cc in rev[k]:
      v = v * x + cc
    return v if v > 0.0 else 0.0

  def _ulp(v: float, tgt: float) -> float:
    if v >= 0.0 and math.isfinite(v):
      u = struct.unpack("<Q", struct.pack("<d", v))[0]
      if tgt > v:
        return struct.unpack("<d", struct.pack("<Q", u + 16))[0]
      if tgt < v:
        return struct.unpack("<d", struct.pack("<Q", u - 16))[0] if u >= 16 else 0.0
    return v

  tab = tuple(_ser(i * RSTEP) for i in range(int(KMAX / RSTEP) + 2))
  one_i = int(round(1.0 / RSTEP))
  tab_lo = tuple(_ulp(v, 0.0) if i > one_i and v > 0.0 else v for i, v in enumerate(tab))
  tab_hi = tuple(_ulp(v, math.inf) if i > one_i else v for i, v in enumerate(tab))
  return tuple(rev), tab_lo, tab_hi


def _rho_series(u: float) -> float:
  if u <= 1.0:
    return 1.0
  k = ceil(u)
  if k > KMAX:
    return 0.0
  rev = _rho_tables()[0]
  x, v = k - u, 0.0
  for cc in rev[k]:
    v = v * x + cc
  return v if v > 0.0 else 0.0


def _rho_lo(u: float) -> float:
  if u <= 1.0:
    return 1.0
  tl = _rho_tables()[1]
  i = ceil(u / RSTEP)
  return tl[i] if i < len(tl) else 0.0


def _rho_hi(u: float) -> float:
  if u <= 1.0:
    return 1.0
  th = _rho_tables()[2]
  i = floor(u / RSTEP)
  return (1.0 / factorial(floor(u))) if i + 1 >= len(th) else th[i]


def _kappa_rho_lo(u: float, t: float) -> float:
  ru = _rho_hi(u)
  return max(0.0, math.nextafter(_rho_lo(u - t) / ru, 0.0)) if ru > 0.0 else 0.0


def _log2li_upper(l: float) -> float:
  x = l * LN2
  return l - log2(x) + log2(1.01 * (1.0 + 1.0 / x + 2.334 / (x * x)))


@functools.lru_cache(None)
def _psurv_iv_tab(u_max: float = 45.0, m: int = 512):
  na = math.nextafter
  N = int(ceil(u_max * m)) + 2
  h_hi = na(1.0 / m, math.inf)
  r_hi = [1.0] * (m + 1)
  B = 32
  blk_hi, suf_hi = [], [0.0] * (N + 1)

  def _close(bi):
    s0, s1, ah = bi * B, (bi + 1) * B, 0.0
    for idx in range(s1 - 1, s0 - 1, -1):
      ah = na(ah + r_hi[idx], math.inf)
      suf_hi[idx] = ah
    blk_hi.append(ah)

  for bi in range(m // B):
    _close(bi)
  pref_hi = r_hi[m]
  for k in range(m + 1, N + 1):
    u = k / m
    if k <= 2 * m:
      vh = na(na(1.0 - log(u), math.inf), math.inf)
    else:
      b1, b0 = k // B, (k - m) // B
      sh = math.fsum(blk_hi[b0:b1]) if k == b1 * B else (pref_hi + suf_hi[k - m] + math.fsum(blk_hi[b0 + 1 : b1]))
      vh = sh / k
      for _ in range(16):
        vh = na(vh, math.inf)
    r_hi.append(vh)
    if (k + 1) % B == 0:
      _close((k + 1) // B - 1)
      pref_hi = 0.0
    else:
      pref_hi = na(pref_hi + vh, math.inf)
  om_hi, I_hi = [0.0] * N, [1.0] * (N + 1)
  for j in range(m, N):
    vh = (m / float(j)) if j < 2 * m else (I_hi[j + 1 - m] * m / float(j))
    for _ in range(4):
      vh = na(vh, math.inf)
    om_hi[j] = vh
    ih = I_hi[j] + h_hi * vh
    for _ in range(4):
      ih = na(ih, math.inf)
    I_hi[j + 1] = ih
  tail_hi = [0.0] * (N + 1)
  iu = int(u_max)
  acc = na(2.0 * exp(-math.lgamma(iu + 1)), math.inf) if iu > 170 else (2.0 / factorial(iu))
  tail_hi[N] = acc
  for j in range(N - 1, -1, -1):
    acc = na(acc + h_hi * r_hi[j], math.inf)
    tail_hi[j] = acc
  return m, h_hi, tuple(r_hi), tuple(r_hi[::-1]), tuple(om_hi), tuple(tail_hi)


@functools.lru_cache(None)
def _psurv(m_bits: float, B: float, T: float, mesh: int = 512) -> float:
  if T < 0.0:
    return 0.0
  if m_bits <= T:
    return 1.0
  u, v = m_bits / B, T / B
  m, h_hi, r_hi, r_hi_rev, om_hi, _ = _psurv_iv_tab(max(45.0, ceil(u) + 2.0), mesh)
  u_lo_i = int(floor(u * m))
  hi = min(u, v)
  ans_hi = r_hi[u_lo_i]
  if hi <= 1.0:
    return min(1.0, ans_hi)
  j_end = int(ceil(hi * m))
  j_cut = min(u_lo_i - 1, j_end)
  nr = len(r_hi)
  s_hi = _SUMPROD(r_hi_rev[nr - u_lo_i + m : nr - u_lo_i + j_cut], om_hi[m : j_cut]) if j_cut > m else 0.0
  if j_end > max(m, j_cut):
    s_hi += math.fsum(om_hi[max(m, j_cut) : j_end])
  na = math.nextafter
  for _ in range(8):
    s_hi = na(s_hi, math.inf)
  return min(1.0, na(ans_hi + na(h_hi * s_hi, math.inf), math.inf))


def _surv_upper(m: float, base: float, T: float) -> float:
  return 0.0 if T < 0.0 else (1.0 if T >= m else min(1.0, 2.0 * _psurv(m, base, T, 512)))


@functools.lru_cache(None)
def _smooth_part_upper(c_bits: float, base: float) -> float:
  if c_bits <= 0.0:
    return 1.0
  c_lo = math.nextafter(c_bits / base, 0.0)
  m, _, r_hi, _, _, tail_hi = _psurv_iv_tab(max(45.0, ceil(c_lo) + 2.0), 512)
  kc = max(0, int(floor(c_lo * m)))
  return min(1.0, math.nextafter(2.0 * math.nextafter(r_hi[kc] + tail_hi[kc], math.inf), math.inf))


_LOG2_12 = log2(12.0)
_B1_FINE = tuple(sorted({int(round(2.0 ** (k / 2.0))) for k in range(12, 74)}))
_WHEELS = (30, 210, 2310, 30030, 510510)
_PHI_HALF = {30: 4, 210: 24, 2310: 240, 30030: 2880, 510510: 46080}
_NTT3_RATIOS = (50, 100, 30, 200, 300, 500, 1000, 1500, 3000, 75, 20, 10, 5, 1)


def _ntt3_F(M_prod: float) -> float:
  m = ceil(max(M_prod, 1.0))
  if m <= 1:
    return 12.0
  sb = (2.0 * m * m + 4.0 * m) if m <= 256 else 1e30
  if m > (1 << 48):
    return 3.0 * _ntt3_F(ceil(m / 2.0)) + 20.0 * m
  k = max(2, (m - 1).bit_length())
  n2 = float(1 << k)
  c2 = 37.50 * n2 * k + (26.0 * n2 if (k & 1) else 0.0) + 100.0 * n2 + (512.0 * n2 if n2 > (1 << 26) else 0.0)
  n3 = 3.0 * float(1 << (k - 2))
  if n3 >= m and k >= 3:
    c3 = 37.50 * n3 * (k - 2) + (26.0 * n3 if ((k - 2) & 1) else 0.0) + 244.0 * n3 + (512.0 * n3 if n3 > (1 << 26) else 0.0)
    c2 = min(c2, c3)
  return min(sb, c2)


@functools.lru_cache(None)
def _ss_grid_ecm(b1: int, b2: int):
  steps = 256
  base, top = log2(b1), log2(b2)
  if top <= base:
    return base, (), (), (), ()
  span = top - base
  los = tuple(base + span * i / steps for i in range(steps))
  inv_br = (1.0 / RSTEP) / base
  los_br = tuple(x * inv_br for x in los)
  wts = tuple(log((base + span * (i + 1) / steps) / (base + span * i / steps)) for i in range(steps))
  suf = [0.0] * (steps + 1)
  acc = 0.0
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
  ntab = len(tl)
  inv_r = 1.0 / RSTEP
  i0 = ceil(u0 * inv_r)
  acc = tl[i0] if i0 < ntab else 0.0
  if los:
    inv_br = inv_r / base
    cut = bisect_left(los, m - base)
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
          acc += _SUMPROD([tl[ceil(ms - x)] for x in los_br[lo_i:cut]], wts[lo_i:cut])
  return min(acc, 1.0 - 1e-15)


@functools.lru_cache(None)
def _tree_branch_caps(nb: int):
  S_max, s_min = nb - 1, 31
  if S_max < s_min:
    bf = max(1, S_max + 1)
    L = max(2, (bf + 63) >> 6)
    return L * L, 2.0 * bf * (12 * L + 16)
  dp_l2, dp_g = [0] * (S_max + 1), [0.0] * (S_max + 1)
  for S in range(s_min, S_max + 1):
    bf = S + 1
    Lf = max(2, (bf + 63) >> 6)
    bl2, bg = Lf * Lf, 2.0 * bf * (12 * Lf + 16)
    s_hi = S - s_min
    if s_hi >= s_min:
      cands = [s_min]
      for k in range(1, (bf >> 6) + 2):
        for s in ((k << 6) - 1, k << 6):
          if s_min < s <= s_hi:
            cands.append(s)
      for s in cands:
        bi = s + 1
        Ls = max(2, (bi + 63) >> 6)
        v2, vg = Ls * Ls + dp_l2[S - s], 2.0 * bi * (12 * Ls + 16) + dp_g[S - s]
        if v2 > bl2:
          bl2 = v2
        if vg > bg:
          bg = vg
    dp_l2[S], dp_g[S] = bl2, bg
  return dp_l2[S_max], dp_g[S_max]


@functools.lru_cache(None)
def _pmul_single_L(na: int, nb: int, L: int, mont5: float) -> float:
  mul = mont5 * ((L * L) / 25.0)
  c_sb = float(na * nb) * mul
  out_deg = na + nb - 1
  S = ceil((128 * L + max(1, ceil(log2(max(na, nb) + 2)))) / 64.0)
  out_limbs = out_deg * S + S
  n_ntt = 1 << max(2, ceil(log2(out_limbs)))
  if n_ntt * ((1 << 64) - 1) ** 2 >= _NTT3_PROD or n_ntt > (1 << 48):
    return c_sb
  return min(c_sb, _ntt3_F(out_limbs) + 20.0 * out_limbs + out_deg * (2.0 * mul + 20.0 * L))


@functools.lru_cache(None)
def _pmul_tree_cap(na: int, nb: int, L_full: int, mont5: float) -> float:
  S_max = 64 * L_full - 1
  ms = mr = 0.0
  for L in range(2, L_full + 1):
    s_lo = max(32, 1 if L == 2 else 64 * (L - 1) + 1) - 1
    if s_lo <= S_max:
      v = _pmul_single_L(na, nb, L, mont5)
      ms = max(ms, v)
      mr = max(mr, v / float(s_lo))
  return max(ms, S_max * mr)


@functools.lru_cache(None)
def _ptree_build(d: int, L_full: int, mont5: float) -> float:
  if d <= 1:
    return 0.0
  h = d // 2
  return _ptree_build(h, L_full, mont5) + _ptree_build(d - h, L_full, mont5) + _pmul_tree_cap(h + 1, d - h + 1, L_full, mont5)


@functools.lru_cache(None)
def _ptree_mid(d: int, L_full: int, mont5: float) -> float:
  if d <= 1:
    return 0.0
  h = d // 2
  r = d - h
  return _pmul_tree_cap(d, r + 1, L_full, mont5) + _pmul_tree_cap(d, h + 1, L_full, mont5) + _ptree_mid(h, L_full, mont5) + _ptree_mid(r, L_full, mont5)


@functools.lru_cache(None)
def _ntt3_block_terms(d: int, L_full: int, mont5: float):
  pb = _ptree_build(d, L_full, mont5)
  return pb, pb + _ptree_mid(d, L_full, mont5) + 4.0 * _pmul_tree_cap(d + 1, d + 1, L_full, mont5)


def _stage2_ntt3_ir(b1: int, b2: int, wheel: int, L_full: int, omega_max: int, l2_max: int, g_max: float, mont5: float) -> float:
  mul = mont5 * (l2_max / 25.0)
  J, G = _PHI_HALF[wheel], ceil(b2 / wheel) + 1
  gen_ir = (6.0 * (wheel // 2 + G) + 3.0 * (J + G)) * mul + (2.0 + 2.0 * ceil(log2(max(2, J + G))) * omega_max) * g_max
  d = min(J, G)
  n_blk = ceil(max(J, G) / float(d))
  pb, blk_ir = _ntt3_block_terms(d, L_full, mont5)
  eval_ir = 1.15 * (pb + n_blk * (blk_ir + d * (2.0 * mul + 4.0 * L_full)))
  gcd_ir = (n_blk + 2 * ceil(log2(max(2, d))) * omega_max) * g_max
  m_hi = G * wheel + wheel // 2
  s23 = (11.0 * m_hi.bit_length() + 22.0 * b1.bit_length()) * mul + 3.0 * g_max + 20.0 * math.isqrt(m_hi)
  zfb = 2.0 * J * mul + 2.0 * ceil(log2(max(2, J))) * omega_max * g_max + max(1, omega_max // 2) * s23
  return gen_ir + eval_ir + gcd_ir + zfb


@functools.lru_cache(None)
def _pre_rung_26_48(nb: int, mont5: float, success: float = 0.999) -> float:
  b1, b2, wheel = 8192, 819200, 2310
  l2_max, g_max = _tree_branch_caps(nb)
  L_full, omega_max = max(2, ceil(nb / 64.0)), nb // 16
  mul = mont5 * (l2_max / 25.0)
  G_est = ceil(b2 / wheel) + 1
  m_hi = G_est * wheel + wheel // 2
  p_coinc = min(1.0, max(0, omega_max - 1) * (1.0 / b1 + 4.0 / (2.0 ** 13.0)))
  proj_ok, cfac, lb1 = 1.0 - 1.0 / b1, 2.0 / (sqrt(b1) * log(sqrt(b1))), log2(b1)
  min_p = float("inf")
  for i in range(440):
    a = 26.0 + i * 0.05
    b = min(48.0, a + 0.05)
    b2e = min(b2, int(2.0 ** (a - _LOG2_12)))
    s2 = max(0.0, _semismooth_lo_ecm(b, b1, b2e) - _semismooth_lo_ecm(b, b1, b1)) if b2e > b1 else 0.0
    tilt = _rho_hi(max((a - _LOG2_12) / lb1 - 2.0, 1.0)) / max(_rho_lo((b - _LOG2_12) / lb1), 1e-300)
    p_iv = s2 * max(0.0, 1.0 - tilt * cfac) * proj_ok * (1.0 - p_coinc)
    if p_iv < min_p:
      min_p = p_iv
  curves = ceil(log1p(-success) / log1p(-min_p))
  pi_b1 = 1.26 * b1 / log(b1) + 2.0 * sqrt(b1)
  s1_c = (1.1 * ceil(1.5 * b1) * 11 + 64.0) * mul + (2.0 + pi_b1) * g_max
  s23 = (11.0 * m_hi.bit_length() + 22.0 * b1.bit_length()) * mul + 3.0 * g_max + 20.0 * math.isqrt(m_hi)
  J = _PHI_HALF[wheel]
  s2_ops = 1.1 * (ceil(1.5 * b1) * 11 + 6 * (wheel // 2 + G_est) + 3 * J * G_est)
  per_std = (s2_ops + 64.0 + 1.1 * J * G_est) * mul + (2.0 + pi_b1 + G_est + 2 * ceil(log2(max(2, J))) * omega_max) * g_max + max(1, omega_max // 2) * s23
  return curves * min(per_std, s1_c + _stage2_ntt3_ir(b1, b2, wheel, L_full, omega_max, l2_max, g_max, mont5))


@functools.lru_cache(None)
def _ecm_instr_core(fbits_tune: float, nb: int, mont5: float = 367.76, success: float = 0.999) -> float:
  l2_max, g_max = _tree_branch_caps(nb)
  L_full, omega_max = max(2, ceil(nb / 64.0)), nb // 16
  mul_nb, mul = mont5 * ((L_full * L_full) / 25.0), mont5 * (l2_max / 25.0)
  pp_budget = 2 * omega_max * (2.0 ** 26) + (2.0 * 110 * (nb + omega_max) + (8.0 / 3.0) * omega_max * nb) * mul_nb
  k_ch = ceil(9.7e7 / max(1, nb))
  pre_ir = (2.0 * k_ch + 46.0 * omega_max) * mul + (ceil(k_ch / 64.0) + 46.0 * omega_max) * g_max
  if fbits_tune <= 26.0:
    return pre_ir + pp_budget
  if fbits_tune > 48.0:
    pre_ir += _pre_rung_26_48(nb, mont5, success)
    r_lo = 48.0
  else:
    r_lo = 26.0
  n_comp, b2_cap, hasse, l1ms = max(1, omega_max // 2), int(2.0 ** (r_lo - _LOG2_12)), 4.0 / (2.0 ** (0.5 * r_lo)), log1p(-success)
  best_cost = float("inf")
  b1_tgt = 2.0 ** (0.155 * fbits_tune + 5.5)
  for b1 in sorted(_B1_FINE, key=lambda b: abs(log2(b / b1_tgt))):
    p_coinc = min(1.0, max(0, omega_max - 1) * (1.0 / b1 + hasse))
    if p_coinc >= 1.0:
      continue
    proj_ok = 1.0 - 1.0 / b1
    pi_b1 = (1.26 * b1 / log(b1) if b1 >= 17 else 7.0) + 2.0 * sqrt(b1)
    s1_c = (1.1 * ceil(1.5 * b1) * 11 + 64.0) * mul + (2.0 + pi_b1) * g_max
    if s1_c >= best_cost:
      continue
    u_b = (fbits_tune - _LOG2_12) / log2(b1)
    tilt = _rho_hi(max(u_b - 2.0, 1.0)) / max(_rho_lo(u_b), 1e-300)
    pc = max(0.0, 1.0 - tilt * 2.0 / (sqrt(b1) * log(sqrt(b1))))
    if pc <= 0.0:
      continue
    s1_lo = _semismooth_lo_ecm(fbits_tune, b1, b1)
    b2_mx = min(b1 * 3000, b2_cap)
    if b2_mx <= b1:
      continue
    p1_hi = max(0.0, _semismooth_lo_ecm(fbits_tune, b1, b2_mx) - s1_lo) * pc * proj_ok * (1.0 - p_coinc)
    if p1_hi <= 1e-12 or ceil(l1ms / log1p(-p1_hi)) * s1_c >= best_cost:
      continue
    for ratio in _NTT3_RATIOS:
      if ratio <= 1:
        continue
      b2 = b1 * ratio
      if b2 > b2_cap:
        continue
      p1 = max(0.0, (_semismooth_lo_ecm(fbits_tune, b1, b2) - s1_lo) * pc) * proj_ok * (1.0 - p_coinc)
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
            s2_ntt = _stage2_ntt3_ir(b1, b2, wheel, L_full, omega_max, l2_max, g_max, mont5)
            if curves * (s1_c + s2_ntt) < best_cost:
              best_cost = curves * (s1_c + s2_ntt)
  return best_cost + pp_budget + pre_ir


def _ecm_instr(fbits: float, nbits: float, mont5: float = 367.76) -> float:
  return _ecm_instr_core(round(ceil(fbits * 2.0) / 2.0 + 0.05, 4), ((int(ceil(nbits)) + 31) // 32) * 32, mont5, 0.999)


def _build_and_certify_rho_th_lb(B_side: float, LX_cut: float, u_main: float, log2_rels: float, one_minus_h: float, dm: float = 0.125):
  na = math.nextafter
  B_eff = min(B_side, LX_cut)
  n_tab = int(ceil(2700.0 / dm)) + 2
  K = int(floor(B_eff / dm))

  def _v_lo(t: float) -> float:
    lam_lo = na((2.0 ** (log2_rels - t)) * 12.0 * _kappa_rho_lo(u_main, t / B_side), 0.0)
    return max(0.0, na(lam_lo * one_minus_h, 0.0))

  def _theta(t: float) -> float:
    if t <= 1.0:
      return 1.0
    if t > B_eff:
      return 0.0
    v = _v_lo(t)
    if v > 50.0:
      return na(1.0, 0.0)
    # Strict 2-core membership P(Pois(v) >= 2) = 1 - (1 + v) * exp(-v), rounded DOWN!
    p_le1 = na(na(1.0 + v, math.inf) * na(exp(-v), math.inf), math.inf)
    return max(0.0, na(1.0 - p_le1, 0.0))

  th = [_theta((j + 1) * dm) for j in range(K)]
  for j in range(1, len(th)):
    if th[j] > th[j - 1]:
      th[j] = th[j - 1]
  r = [0.0] * n_tab
  r[0] = 1.0
  i_one = min(K, int(floor(1.0 / dm)))
  for i in range(1, min(i_one + 1, n_tab)):
    r[i] = 1.0
  i_flat = i_one
  while i_flat < K and _v_lo((i_flat + 1) * dm) >= 65.0 and 66.0 * exp(-65.0) * log(max(2.0, (i_flat + 1) * dm)) < 1e-14:
    i_flat += 1
  for i in range(i_one + 1, min(i_flat + 1, n_tab)):
    r[i] = 1.0 - 1e-14
  for i in range(i_flat + 1, n_tab):
    L = min(i, K)
    s = _SUMPROD(th[1:L], r[i - L + 1 : i][::-1]) if L > 1 else 0.0
    val = s / na(float(i) - th[0], math.inf)
    for _ in range(16):
      val = na(val, 0.0)
    r[i] = max(0.0, min(r[i - 1], val))

  # Strict zero-tolerance Volterra certificate (exact dyadic Fraction fallback!)
  assert th[0] == 1.0
  for j in range(len(th)):
    assert (th[j] == 1.0) if (j + 1) * dm <= 1.0 else (0.0 <= th[j] < 1.0)
    if j > 0:
      assert th[j] <= th[j - 1]
  safe = 1.0 - 8.0 * (2.0 ** -53)
  for i in range(i_flat + 1, len(r)):
    assert r[i] <= r[i - 1]
    L = min(i, K)
    rhs = _SUMPROD(th[1:L], r[i - L + 1 : i][::-1]) if L > 1 else 0.0
    lhs = float(i - 1) * r[i]
    if not (rhs >= 1e-290 and lhs < rhs * safe):
      lhs_ex = Fr(i - 1) * Fr(r[i])
      rhs_ex = sum((Fr(a) * Fr(b) for a, b in zip(th[1:L], r[i - L + 1 : i][::-1])), Fr(0)) if L > 1 else Fr(0)
      assert lhs_ex <= rhs_ex
    u = (i * dm) / B_eff
    if u <= 12.0:
      assert r[i] <= _rho_series(u)
  return tuple(r), dm, _theta(LX_cut)


def _conv(a, b, lim=None):
  na, nb = len(a), len(b)
  i0 = next((i for i, x in enumerate(a) if x), na)
  j0 = next((j for j, x in enumerate(b) if x), nb)
  if i0 == na or j0 == nb:
    return []
  i1 = na - 1 - next(i for i, x in enumerate(reversed(a)) if x)
  j1 = nb - 1 - next(j for j, x in enumerate(reversed(b)) if x)
  hi = i1 + j1 if lim is None else min(i1 + j1, lim - 1)
  if i0 + j0 > hi:
    return []
  b_rev = b[j0 : j1 + 1][::-1]
  out = [0.0] * (hi + 1)
  for g in range(i0 + j0, hi + 1):
    lk, hk = max(i0, g - j1), min(i1, g - j0)
    if lk <= hk:
      out[g] = _SUMPROD(a[lk : hk + 1], b_rev[j1 - g + lk : j1 - g + hk + 1])
  return out


@functools.lru_cache(None)
def _window_rows(n: float, base: float, iA: int, mesh: int, kmax: int):
  h = (n - base) / mesh
  wA = [log1p(h / (base + i * h)) if i < iA else 0.0 for i in range(mesh)]
  wB = [log1p(h / (base + i * h)) if i >= iA else 0.0 for i in range(mesh)]
  PA = [[1.0]]
  for j in range(1, kmax + 1):
    PA.append([x / j for x in _conv(PA[-1], wA)])
  rows = {}
  for jA in range(kmax + 1):
    rows[(jA, 0)] = PA[jA]
    rows[(jA, 1)] = _conv(PA[jA], wB)
  return rows, h


@functools.lru_cache(None)
def _ss_upper2_ord(m_i: int, base: float, n: float, iA: int, kA: int, kB: int, mesh: int, alpha: float) -> float:
  if m_i <= base:
    return 1.0
  if n <= base:
    return _rho_hi((m_i + alpha) / base)
  rows, h = _window_rows(n, base, iA, mesh, kA)
  tab = _rho_tables()[2]
  ntab, inv_br = len(tab), 1.0 / (base * RSTEP)
  hk = h * inv_br
  tot = 0.0
  for jA in range(kA + 1):
    for jB in ((0, 1) if kB else (0,)):
      row = rows[(jA, jB)]
      if not row:
        continue
      j = jA + jB
      imax = min(len(row) - 1, int(floor((m_i - j * base) / h))) if h > 0 else len(row) - 1
      if imax < 0:
        continue
      k0 = (m_i - j * base - j * h + alpha) * inv_br
      for idx in range(imax + 1):
        rv = row[idx]
        if rv:
          u = (m_i - (j * base + idx * h) - j * h + alpha) / base
          if u <= 1.0:
            tot += rv
          else:
            kk = floor(k0 - idx * hk)
            tot += rv * (tab[kk] if kk + 1 < ntab else _rho_hi(u))
  return min(1.0, tot)


def _ss_thinned_lb(m_i: int, base: float, n: float, iA: int, kA: int, kB: int, mesh: int, alpha: float, r_th: tuple[float, ...], dm: float, cache: dict) -> float:
  key = (m_i, n, iA, kA, kB, alpha)
  v = cache.get(key)
  if v is not None:
    return v
  ntab, inv_dm = len(r_th), 1.0 / dm
  if n <= base:
    rem = m_i + alpha
    kk = 0 if rem <= 0.0 else ceil(rem * inv_dm)
    ans = r_th[kk] if kk < ntab else 0.0
    cache[key] = ans
    return ans
  rows, h = _window_rows(n, base, iA, mesh, kA)
  tot = 0.0
  for jA in range(kA + 1):
    for jB in ((0, 1) if kB else (0,)):
      row = rows[(jA, jB)]
      if not row:
        continue
      j = jA + jB
      ifeas = min(len(row) - 1, int(floor((m_i - j * h - j * base) / h))) if h > 0 else len(row) - 1
      if ifeas < 0:
        continue
      for idx in range(ifeas + 1):
        rv = row[idx]
        if rv:
          rem = m_i - j * base - idx * h + alpha
          kk = 0 if rem <= 0.0 else ceil(rem * inv_dm)
          if kk < ntab:
            tot += rv * r_th[kk]
  cache[key] = tot
  return tot


def _retain16_loss_side(omitted_law: dict, side: str, m: int, n: float, iA: int, kA: int, kB: int, alpha: float, slack: float, lx: float, denom_lb: float) -> float:
  s = int(floor((slack - 1.0 - m / 128.0) * 4))
  assert 300 <= s <= 640 and m < 2560
  b0, fine, blk, _ = omitted_law[side]
  fg: dict[int, float] = {}
  for idx in range(s - 300, len(fine)):
    v = fine[idx]
    if v:
      xg = 64 * (-(-(301 + idx) // 256))
      fg[xg] = fg.get(xg, 0.0) + v
  num = sum(v * (_ss_upper2_ord(max(m - xg, 1), lx, n, iA, kA, kB, MESH_N, alpha) if m - xg > 1 else 1.0) for xg, v in fg.items())
  for b_idx, v in enumerate(blk, 2):
    if v:
      xg = 64 * b_idx
      num += v * (_ss_upper2_ord(max(m - xg, 1), lx, n, iA, kA, kB, MESH_N, alpha) if m - xg > 1 else 1.0)
  den = denom_lb * b0
  return (num / den) if den > 0.0 else 1.0


def _gmax_outward(b_starts: list[float], pa: list[float], lim: float) -> float:
  for idx in range(len(pa) - 1, -1, -1):
    if b_starts[idx] <= lim + 1e-9:
      return pa[idx]
  return 0.0


def _knap_ng(rows, vals, nA: float, nB: float, kA: int, gates: list[tuple[float, float]]) -> float:
  gs = sorted(gates, key=lambda t: t[0])
  G = len(gs)
  xs = [g[0] for g in gs]
  taus = [floor(g[1]) for g in gs]
  bands_A = [{} for _ in range(G + 1)]
  for (lo, hi), v in zip(rows, vals):
    if lo <= nA + 1e-9:
      g = 0
      while g < G and lo >= xs[g]:
        g += 1
      w = 0 if g == 0 else floor(lo)
      if w not in bands_A[g] or v > bands_A[g][w]:
        bands_A[g][w] = v
  items_A = []
  for g in range(G + 1):
    pr, bv = [], -1.0
    for w, v in sorted(bands_A[g].items()):
      if v > bv:
        bv = v
        pr.append((w, v))
    items_A.append(pr)
  b_cands = [(0, 0.0)] + [(floor(max(lo, nA - 1e-9)), v) for (lo, hi), v in zip(rows, vals) if hi >= nA - 1e-9 and lo <= nB + 1e-9]
  NEG = -1.0
  dp = [[NEG] * (taus[-1] + 1) for _ in range(kA + 1)]
  for wb, vb in b_cands:
    if wb <= taus[-1] and vb > dp[0][wb]:
      dp[0][wb] = vb
  for g in range(G, 0, -1):
    cap = taus[g - 1]
    if cap > len(dp[0]) - 1:
      ext = [NEG] * (cap - (len(dp[0]) - 1))
      for c in range(kA + 1):
        dp[c].extend(ext)
    its = items_A[g]
    if its:
      for c in range(1, kA + 1):
        prev, cur = dp[c - 1], dp[c]
        for wp in range(cap + 1):
          vp = prev[wp]
          if vp < 0.0:
            continue
          if vp > cur[wp]:
            cur[wp] = vp
          rem = cap - wp
          for wi, vi in its:
            if wi > rem:
              break
            nv = vp + vi
            if nv > cur[wp + wi]:
              cur[wp + wi] = nv
  v0 = items_A[0][-1][1] if items_A[0] else 0.0
  return max((max(dp[c]) + (kA - c) * v0 for c in range(kA + 1) if max(dp[c]) >= 0.0), default=0.0)


def _df_ng(base: float, nB: float, iA: int, kA: int, mesh: int, gates_idx_tau: list[tuple[int, float]]):
  base_fr, nB_fr = Fr(str(base)), Fr(str(nB))
  h_fr = (nB_fr - base_fr) / Fr(mesh)
  h = float(h_fr)
  M = [log1p(h / (base + i * h)) for i in range(mesh)]
  gs = sorted(gates_idx_tau, key=lambda t: t[0])
  G = len(gs)
  ks = [g[0] for g in gs] + [iA]
  taus_fr = [Fr(str(g[1])) for g in gs]
  w0 = [M[i] if i < ks[0] else 0.0 for i in range(mesh)]
  wB = [M[i] if i >= iA else 0.0 for i in range(mesh)]
  P0 = [[1.0]]
  for c in range(1, kA + 1):
    P0.append([x / c for x in _conv(P0[-1], w0)])
  Pb = []
  for g in range(1, G + 1):
    lo_i, hi_i, tfr = ks[g - 1], ks[g], taus_fr[g - 1]
    wg = [M[i] if lo_i <= i < hi_i else 0.0 for i in range(mesh)]
    Pg = [[1.0]]
    for c in range(1, kA + 1):
      lim = max(0, floor((tfr - c * base_fr) / h_fr - c) + 1)
      Pg.append([x / c for x in _conv(Pg[-1], wg, lim)])
    Pb.append(Pg)

  def _add(d, key, vec):
    if not vec:
      return
    cur = d.get(key)
    if cur is None:
      d[key] = list(vec)
    else:
      if len(cur) < len(vec):
        cur.extend([0.0] * (len(vec) - len(cur)))
      for i, v in enumerate(vec):
        cur[i] += v

  lim_B = max(0, floor((taus_fr[-1] - base_fr) / h_fr - 1) + 1)
  state = {(0, 0): [1.0]}
  if lim_B > 0 and any(wB[:lim_B]):
    state[(1, 1)] = wB[:lim_B]
  for g in range(G, 0, -1):
    Pg, tfr = Pb[g - 1], taus_fr[g - 1]
    nxt = {}
    for (c_hi, jB), poly_hi in state.items():
      for c_add in range(kA + jB - c_hi + 1):
        if c_add >= len(Pg) or not Pg[c_add]:
          continue
        c_tot = c_hi + c_add
        lim = floor((tfr - c_tot * base_fr) / h_fr - c_tot) + 1
        if lim > 0:
          pr = _conv(Pg[c_add], poly_hi, lim)
          if pr:
            _add(nxt, (c_tot, jB), pr)
    state = nxt
  out = {}
  for (c_hi, jB), poly_hi in state.items():
    if any(poly_hi):
      for c0 in range(kA + jB - c_hi + 1):
        pr = _conv(P0[c0], poly_hi)
        if pr:
          _add(out, c_hi + c0, pr)
  return out, h


def _eval_df_ng_thinned(poly_dict, h: float, base: float, m_i: int, alpha: float, r_th: tuple[float, ...], dm: float) -> float:
  ntab, inv_dm = len(r_th), 1.0 / dm
  h_dm = h * inv_dm
  tot = 0.0
  for j, row in poly_dict.items():
    ifeas = min(len(row) - 1, int(floor((m_i - j * h - j * base) / h))) if h > 0 else len(row) - 1
    if ifeas < 0:
      continue
    r0 = (m_i - j * base + alpha) * inv_dm
    if r0 - ifeas * h_dm >= ntab:
      continue
    arr = [r_th[0] if (rem := r0 - idx * h_dm) <= 0.0 else (r_th[kk] if (kk := ceil(rem)) < ntab else 0.0) for idx in range(ifeas + 1)]
    tot += _SUMPROD(row[: ifeas + 1], arr)
  return tot


def p0_modeA(mu: float, p0_floor: float = 0.001, nb_alpha: float = 0.5, nb_r: float = 1.0) -> float:
  """Exact legacy Mode-A empty-ball floor law matching cand_h39_recq/q15_descent16.py:538."""
  assert mu > 0.0
  return max(p0_floor, (1.0 + nb_alpha * mu / nb_r) ** (-nb_r))


def _verify_knap3g_and_inward_regressions() -> dict:
  # Exact F2 fractional-edge regression
  rows_f2 = [(70.0, 75.0), (75.0, 80.0), (80.0, 85.0), (85.0, 90.0), (90.0, 95.0)]
  vals_f2 = [1.0, 1.0, 100.0, 1.0, 1.0]
  h_t = (90.000000001 - 70.0) / 20.0
  nA_t = 70.0 + 10 * h_t
  kv = _knap_ng(rows_f2, vals_f2, nA_t, 90.000000001, 2, [(70.0, 300.0), (70.0 + 5 * h_t, 290.0)])
  assert abs(kv - 300.0) < 1e-9
  # Exact brute-force KNAP-3G verification across 16 trials with fractional edge shifts
  rng = random.Random(20261209 + 393)
  for trial in range(16):
    rows = [(5.0 * i, 5.0 * (i + 1)) for i in range(10)]
    vals = [round(rng.uniform(0.5, 50.0), 2) for _ in range(10)]
    fe = 5e-10 if (trial % 2 == 1) else 0.0
    nA, nB, kA = 35.0 + fe, 50.0 + fe, 3
    xs = [0.0] + sorted(rng.sample([5.0 * i for i in range(1, 7)], 2))
    taus = sorted([rng.randint(35, 150) for _ in range(3)], reverse=True)
    gates = list(zip(xs, taus))
    dp_ans = _knap_ng(rows, vals, nA, nB, kA, gates)
    a_rows = [(lo, v) for (lo, hi), v in zip(rows, vals) if lo <= nA + 1e-9]
    b_rows = [(floor(max(lo, nA - 1e-9)), v) for (lo, hi), v in zip(rows, vals) if hi >= nA - 1e-9 and lo <= nB + 1e-9] + [(None, 0.0)]
    bf_ans = 0.0
    for c in range(kA + 1):
      for comb in combinations_with_replacement(a_rows, c):
        for bw, bv in b_rows:
          if all(sum(floor(lo) for lo, _ in comb if lo >= xg) + (bw or 0) <= floor(tg) for xg, tg in gates):
            bf_ans = max(bf_ans, sum(v for _, v in comb) + bv)
    assert abs(dp_ans - bf_ans) < 1e-9
  # Exact inward df_ng regression (zero mass leak when 2*71.5 > 142.9999999995)
  poly, _ = _df_ng(71.5, 71.50000001, round(96 * 0.84), 2, 96, [(0, 142.9999999995), (1, 142.9999999995)])
  assert sum(poly.get(2, [])) == 0.0
  # Exact harmonic ln((x+h)/x) telescoping identity check
  h = (215.0 - 72.5) / 96.0
  assert abs(sum(log((72.5 + (i + 1) * h) / (72.5 + i * h)) for i in range(60)) - log((72.5 + 60.0 * h) / 72.5)) < 1e-12
  return {"ok": True, "knap3g_bf_trials": 16, "f2_edge_ok": True, "inward_df_ng_ok": True}


def verify_job3_single_basis_s64(j3: dict) -> dict:
  """Live 48D Abel-Bareiss cost/R8 derivation, 381-bit B_48(h) lifting & B[0] Easy/norm check,
  7-stage 48D Bareiss LLL execution on M48, and strictly disjoint 2,048-target holdout verification."""
  assert j3["candidate_id"] == "job3_h39_u24_k44" and j3["scale_S"] == 64
  U24 = j3["U24"]
  assert len(U24) == 24 and all(len(r) == 24 for r in U24)
  det_u = int_det(U24)
  assert abs(det_u) == 1
  MN64, MD64, syl = j3["MN64"], j3["MD64"], j3["sylvester_100"]
  mn_lo, mn_hi, md_lo, md_hi = int(syl["mn_lo"]), int(syl["mn_hi"]), int(syl["md_lo"]), int(syl["md_hi"])
  assert _is_pd_int_sylvester(MN64, mn_lo, 100, +1) and _is_pd_int_sylvester(MN64, mn_hi, 100, -1)
  assert _is_pd_int_sylvester(MD64, md_lo, 100, +1) and _is_pd_int_sylvester(MD64, md_hi, 100, -1)
  lmax_ub, lmin_lb = Fr(max(mn_hi, md_hi), 100) + Fr(12), Fr(min(mn_lo, md_lo), 100) - Fr(12)
  assert lmin_lb > 0
  kw64_ub = float(lmax_ub / lmin_lb)
  assert kw64_ub < 44.035

  stages7 = [(3, 8), (1, 2), (5, 8), (3, 4), (9, 10), (19, 20), (99, 100)]
  T_N, T_D = _leading_minors_int(MN64), _leading_minors_int(MD64)
  BD48 = T_N + [T_N[-1] * x for x in T_D]
  d_init = [P_BLS ** (2 * k) * BD48[k - 1] for k in range(1, 5)] + [P_BLS ** 8 * BD48[k - 1] for k in range(5, 49)]
  lmax_100, lmin_100 = max(mn_hi, md_hi) / 100.0, min(mn_lo, md_lo) / 100.0
  ab48 = _ironclad_abel_bareiss(48, d_init, log2(lmax_100 * (P_BLS * P_BLS + 1)), lmin_100, stages7)
  lll_ir = int(ab48["ir"])
  assert lll_ir == int(j3["lll_boot48_ir"]) and abs(log2(lll_ir) - 45.7668) < 1e-4

  r8 = j3["r8_guards"]
  assert r8["n_checked"] == 1344 and r8["all_pass"] is True
  for key, ab_k in (("sw", "s_max_abel"), ("d", "d_ub"), ("lam", "lam_ub"), ("q", "q_ub"), ("B", "B_ub")):
    assert r8[f"{key}_ub"] == ab48[ab_k] and r8[f"{key}_obs"] <= ab48[ab_k]

  d2k = j3["disjoint_2048"]
  assert d2k["domain_tag"] == "w4a6_r3_disjoint_holdout_20261209" and d2k["disjoint_from_gate_selection"] is True
  lift_res = verify_boot48_lifting_and_lll_live(
    U24, MN64, MD64, BD48, d_init, d2k, lmax_100, lmin_100, stages7, _ironclad_abel_bareiss, _leading_minors_int
  )

  vals_dev = j3["lll_B0_vals"]
  assert len(vals_dev) == 1280 and sum(1 for v in vals_dev if 2269.0 <= v <= 2389.0) == 1280
  r8_d = d2k["r8_guards_disjoint_2048"]
  assert r8_d["n_checked"] == 2048 and r8_d["all_pass"] is True
  for key, ab_k in (("sw", "s_max_abel"), ("d", "d_ub"), ("lam", "lam_ub"), ("q", "q_ub"), ("B", "B_ub"), ("init", "init_ub")):
    assert r8_d[f"{key}_ub"] == ab48[ab_k] and r8_d[f"{key}_obs"] <= ab48[ab_k]
  vals_disjoint = d2k["lll_B0_bitlens"]
  assert len(vals_disjoint) == 2048
  k_in_disjoint = sum(1 for v in vals_disjoint if 2269.0 <= v <= 2389.0)
  assert k_in_disjoint == 2048
  cp95_disjoint = 0.025 ** (1.0 / 2048.0)
  assert abs(cp95_disjoint - 0.998200) < 1e-5
  binom_p_lt_090 = 0.90 ** 2048
  assert binom_p_lt_090 < 2.0 ** -311

  return {
    "ok": True,
    "candidate_id": j3["candidate_id"],
    "scale_S": 64,
    "det_U24": det_u,
    "sylvester_4grams_ok": True,
    "sylvester_100": {"mn_lo": mn_lo, "mn_hi": mn_hi, "md_lo": md_lo, "md_hi": md_hi},
    "kappa_weyl_S64_ub": round(kw64_ub, 6),
    "lll_boot48_ir_derived_live": lll_ir,
    "lll_boot48_log2": round(log2(lll_ir), 4),
    "r8_derived_bounds": ab48,
    "boot48_lifting_and_lll": lift_res,
    "r8_n_checked_dev": r8["n_checked"],
    "r8_sw_obs_dev": r8["sw_obs"],
    "r8_sw_ub": ab48["s_max_abel"],
    "r8_n_checked_disjoint": r8_d["n_checked"],
    "r8_sw_obs_disjoint": r8_d["sw_obs"],
    "r8_all_pass": True,
    "n_dev_selection": 1280,
    "n_disjoint_unseen": 2048,
    "k_in_2269_2389_disjoint": k_in_disjoint,
    "mean_l2_disjoint": round(sum(vals_disjoint) / 2048.0, 2),
    "min_l2_disjoint": min(vals_disjoint),
    "max_l2_disjoint": max(vals_disjoint),
    "cp95_eq_disjoint_2048": round(cp95_disjoint, 6),
    "binom_p_norm_lt_090_log2": round(log2(binom_p_lt_090), 2),
    "bkz_used": False,
  }


def evaluate_stage4_point_live(sc: dict, st: dict, vals_unseen_1272: list[int], lll_ir: int) -> dict:
  """LIVE first-principles evaluation of ALL 146 Legacy 16D `E_16 cap C_6` Mode-A descent nodes
  and exact 3-gate 48D boot expectation on the 1,272 strictly unseen targets (ZERO hardcoded outputs!)."""
  LX = float(sc["LX"])
  one_minus_h = float(sc["one_minus_h"])
  l2_rels = float(sc["l2_rels"])
  sched = sc["sched"]
  bspec = sc["boot3_spec"]

  cells = {int(k): int(v) for k, v in st["cells_16d"].items()}
  tw = st["tower"]
  LOG2U8, AF, AG = float(tw["log2_U8"]), float(tw["alpha_f"]), float(tw["alpha_g"])
  QBINS = [tuple(x) for x in st["ball_norm_pool"]["QBINS"]]
  QBINS_LO = [tuple(x) for x in st["ball_norm_pool"]["QBINS_LO"]]
  QBINS_SUB = [tuple(x) for x in st["ball_norm_pool"]["QBINS_SUB"]]
  omitted_law = st["omitted_law"]
  CF = float(omitted_law["counted_fraction"])
  UDUP_NODE = float(st["unit_orbit_udup"]["udup_node_charged"])
  E_LO, E_HI = float(st["unit_orbit_udup"]["e16_count_lo"]), float(st["unit_orbit_udup"]["e16_count_hi"])
  cfmax, cgmax = max(b[1] for b in QBINS), max(b[2] for b in QBINS)
  cflo, cglo = min(x[0] for x in QBINS_LO), min(x[1] for x in QBINS_LO)

  PAIR_SETUP, LLL_NODE = _bareiss_node_costs_live()
  BOUND_CELL, SIEVE_HIT, SCAN, ZERO, SLACK, MONT5 = 4400.0, 1400.0, 10.0, 2.0, 96.0, 367.76
  NORMS, TDIV, PRIME, IDEAL = float(1 << 27), float(1 << 25), float(1 << 24), float(1 << 35)

  rth_f, dm, th_f_lx = _build_and_certify_rho_th_lb(82.0, LX, 517.4 / 82.0, l2_rels, one_minus_h, dm=0.125)
  rth_g, _, th_g_lx = _build_and_certify_rho_th_lb(82.0, LX, 661.26 / 82.0, l2_rels, one_minus_h, dm=0.125)

  bins = []
  x = LX
  while x < 255.0 - 1e-9:
    nxt = min(255.0, round(x + 2.5, 4))
    bins.append((x, nxt))
    x = nxt
  assert len(sched) == 2 * len(bins)
  b_starts = [b[0] for b in bins]
  W_NODE, PHI_NODE = {}, {}
  w_pref = {"f": [], "g": []}
  phi_pref = {"f": [], "g": []}
  cf_c, cg_c = {}, {}
  pairs_m = 2.0 * (2.0 ** _log2li_upper(LX))
  hits_m = 2.0 * log(LX / 8.0)

  min_mu = float("inf")
  max_phi = 0.0
  max_R = 0
  idx = 0
  for b in bins:
    b0, b1 = b
    for side in ("f", "g"):
      nv, iA, kA, kB, R = float(sched[idx][0]), int(sched[idx][1]), int(sched[idx][2]), int(sched[idx][3]), int(sched[idx][4])
      idx += 1
      nA = LX + iA * (nv - LX) / MESH_N if nv > LX else LX
      # Strict DAG acyclicity assertion: every child strictly below parent bin lower edge b0!
      if kA > 0:
        assert nA < b0 - 1e-4
      if kB > 0:
        assert nv < b0 - 1e-4
      cw = (kA * (_gmax_outward(b_starts, w_pref["f"], nA) + _gmax_outward(b_starts, w_pref["g"], nA)) if kA else 0.0) + (
        kB * (_gmax_outward(b_starts, w_pref["f"], nv) + _gmax_outward(b_starts, w_pref["g"], nv)) if kB else 0.0
      )
      cp = (kA * (_gmax_outward(b_starts, phi_pref["f"], nA) + _gmax_outward(b_starts, phi_pref["g"], nA)) if kA else 0.0) + (
        kB * (_gmax_outward(b_starts, phi_pref["f"], nv) + _gmax_outward(b_starts, phi_pref["g"], nv)) if kB else 0.0
      )
      T0 = kA * nA + kB * nv
      T = T0 + SLACK
      C_R = cells[R]
      S = log2(C_R)
      c_hi, c_lo = (b1 + S) / 16.0, (b0 + S) / 16.0
      sf_h, sg_h = (b0 if side == "f" else 0.0), (b0 if side == "g" else 0.0)
      sf_l, sg_l = (b1 if side == "f" else 0.0), (b1 if side == "g" else 0.0)
      nf_mx, ng_mx = 72.0 * c_hi + cfmax - sf_h, 24.0 * c_hi + LOG2U8 + cgmax - sg_h
      pr6 = sum(
        w * _ss_thinned_lb(ceil(72.0 * c_hi + cf - sf_h), LX, nv, iA, kA, kB, MESH_N, AF, rth_f, dm, cf_c)
        * _ss_thinned_lb(ceil(24.0 * c_hi + LOG2U8 + cg - sg_h), LX, nv, iA, kA, kB, MESH_N, AG, rth_g, dm, cg_c)
        for w, cf, cg in QBINS
      )
      pri = sum(
        _ss_thinned_lb(ceil(72.0 * c_hi + cf - sf_h), LX, nv, iA, kA, kB, MESH_N, AF, rth_f, dm, cf_c)
        * _ss_thinned_lb(ceil(24.0 * c_hi + LOG2U8 + cg - sg_h), LX, nv, iA, kA, kB, MESH_N, AG, rth_g, dm, cg_c)
        for cf, cg in QBINS_SUB
      ) / len(QBINS_SUB)
      pr = min(pri, 4.0 * pr6)
      det = 1.0 - 0.001 * ((nf_mx + ng_mx) / 16.0 + 2.0 * (kA + kB))
      nf_fl, ng_fl = 72.0 * c_lo + cflo - sf_l, 24.0 * c_lo + LOG2U8 + cglo - sg_l
      psf0, psg0 = _surv_upper(nf_fl, LX, T0), _surv_upper(ng_fl, LX, T0)
      psfT, psgT = _surv_upper(nf_fl, LX, T), _surv_upper(ng_fl, LX, T)
      sv0, sv = psf0 * psg0, psfT * psgT
      sv_norms = _smooth_part_upper(nf_fl - T, LX) * _smooth_part_upper(ng_fl - T, LX)
      ef1, eg1 = _ecm_instr(LX, nf_mx, MONT5), _ecm_instr(LX, ng_mx, MONT5)
      e_s2 = 0.0 if (kA + kB == 0) else (2.0 * _ecm_instr(nA, T0, MONT5) + max(2, 2 * (kA + kB)) * PRIME + max(1, 2 * (kA + kB)) * IDEAL)
      C_hi = C_R * E_HI
      c_s1 = C_hi * (sv_norms + pr) * NORMS + C_hi * min((sv + pr) * (TDIV + eg1) + (psfT * psg0 + pr) * ef1, (sv + pr) * (TDIV + ef1) + (psf0 * psgT + pr) * eg1)
      c_s2 = C_hi * (sv0 + pr) * e_s2
      own_sieve = LLL_NODE + C_hi * (hits_m * SIEVE_HIT + SCAN + ZERO + BOUND_CELL) + pairs_m * PAIR_SETUP + c_s1 + c_s2
      own_direct = LLL_NODE + C_hi * (BOUND_CELL + NORMS + TDIV + ef1 + eg1 + (sv0 + pr) * e_s2)
      if own_direct < own_sieve:
        own, ret = own_direct, CF
      else:
        own = own_sieve
        den_f = _ss_thinned_lb(ceil(nf_mx), LX, nv, iA, kA, kB, MESH_N, AF, rth_f, dm, cf_c)
        den_g = _ss_thinned_lb(ceil(ng_mx), LX, nv, iA, kA, kB, MESH_N, AG, rth_g, dm, cg_c)
        lf = _retain16_loss_side(omitted_law, "f", ceil(nf_mx), nv, iA, kA, kB, AF, SLACK, LX, den_f)
        lg = _retain16_loss_side(omitted_law, "g", ceil(ng_mx), nv, iA, kA, kB, AG, SLACK, LX, den_g)
        ret = max(0.0, 1.0 - lf - lg) * CF
      mu = C_R * E_LO * pr * UDUP_NODE * det * ret
      assert mu >= 2000.0, f"Node ({b}, {side}) mu={mu:.2f} < 2000!"
      p0 = p0_modeA(mu)
      assert p0 <= 0.001
      tp = p0 + cp
      assert tp <= 0.28
      tw_v = own + cw
      W_NODE[b, side], PHI_NODE[b, side] = tw_v, tp
      min_mu = min(min_mu, mu)
      max_phi = max(max_phi, p0)
      max_R = max(max_R, R)
      w_pref[side].append(max(w_pref[side][-1], tw_v) if w_pref[side] else tw_v)
      phi_pref[side].append(max(phi_pref[side][-1], tp) if phi_pref[side] else tp)

  # Exact LIVE 3-gate 48D boot recomputation on the 1,272 strictly unseen targets (BA=4.0, BOOT_ALPHA=0.0)!
  n1, iA_b, kA, mb = float(bspec["n1"]), int(bspec["iA_b"]), int(bspec["kA"]), int(bspec["mesh_b"])
  h_b = (n1 - LX) / float(mb)
  nA_b = LX + iA_b * h_b
  g_idx_tau = [(int(x[0]), float(x[1])) for x in bspec["g_idx_tau"]]
  gates_x_tau = [(LX + kg * h_b, tg) for kg, tg in g_idx_tau]

  phi_tree = _knap_ng(bins, [PHI_NODE[b, "f"] for b in bins], nA_b, n1, kA, gates_x_tau)
  ch_w_b = _knap_ng(bins, [W_NODE[b, "f"] for b in bins], nA_b, n1, kA, gates_x_tau)
  assert phi_tree <= 0.48, f"Live Phi_tree={phi_tree:.4f} > 0.48!"

  poly_d, h_p = _df_ng(LX, n1, iA_b, kA, mb, g_idx_tau)
  bl_counts: dict[int, int] = {}
  for bl in vals_unseen_1272:
    bl_counts[bl] = bl_counts.get(bl, 0) + 1
  s1_sum = s2_sum = 0.0
  for bl, cnt in bl_counts.items():
    pv = _eval_df_ng_thinned(poly_d, h_p, LX, bl, 0.0, rth_f, dm)
    s1_sum += cnt * pv
    s2_sum += cnt * pv * pv
  n_u = len(vals_unseen_1272)
  e_mean = s1_sum / n_u
  e_se = sqrt(max(0.0, (s2_sum - n_u * e_mean * e_mean) / (n_u - 1)) / n_u)
  e_lo = e_mean - 3.0 * e_se
  assert e_lo > 0.0 and e_lo / e_mean > 0.90

  trial_lat = float(lll_ir) + NORMS + TDIV + _ecm_instr(LX, 2389.0, MONT5)
  for gi, (xg, tg) in enumerate(gates_x_tau):
    x_nxt = gates_x_tau[gi + 1][0] if gi + 1 < len(gates_x_tau) else nA_b
    sv_g = min(1.0, 2.0 * _psurv(2269.0, xg, tg, 512))
    e_step = _ecm_instr(x_nxt, tg, MONT5) + ((kA + 1) * (PRIME + IDEAL) if gi == len(gates_x_tau) - 1 else 0.0)
    trial_lat += (sv_g + e_mean) * e_step
  cp95_1272 = 0.025 ** (1.0 / float(n_u))
  prob_lat = (e_lo / 4.0) * min(0.90, cp95_1272) * 0.95 * CF * (1.0 - 0.001 * (2389.0 / 16.0 + kA + 1.0))
  boot_1 = trial_lat / prob_lat
  e_runs = 1.0 / (1.0 - phi_tree)
  boot_u = log2(2.0 * e_runs * boot_1 / UNIT)
  sub_u = log2(2.0 * e_runs * ch_w_b / UNIT)
  two_u = log2(2.0 * e_runs * (boot_1 + ch_w_b) / UNIT)

  return {
    "ok": True,
    "LX": LX,
    "one_minus_h": one_minus_h,
    "n_nodes_evaluated_live": 2 * len(bins),
    "gates": [[round(xg, 2), tg] for xg, tg in gates_x_tau],
    "n1": n1,
    "nA": round(nA_b, 2),
    "kA": kA,
    "phi_tree": round(phi_tree, 5),
    "min_mu": floor(min_mu * 100.0) / 100.0,
    "max_phi": max_phi,
    "max_R_used": max_R,
    "theta_f_LX": round(th_f_lx, 5),
    "theta_g_LX": round(th_g_lx, 5),
    "e_lo_3se_ratio": round(e_lo / e_mean, 4),
    "boot_u": round(boot_u, 4),
    "sub_u": round(sub_u, 4),
    "two_u": round(two_u, 4),
    "pair_setup_log2_ir": round(log2(PAIR_SETUP), 4),
    "lll_node_log2_ir": round(log2(LLL_NODE), 4),
  }


def verify_stage4_all(cm: dict, tbl: dict, which: str = "e14", diag_cfg: dict | None = None) -> dict:
  """Verify matched single-basis Job #3 pure-LLL 48D boot + LIVE Legacy 16D Mode-A descent & 3-gate boot."""
  j3_res = verify_job3_single_basis_s64(tbl["job3_boot48_s64"])
  reg_res = _verify_knap3g_and_inward_regressions()

  s4 = cm["stage4"]
  rows = dict(cm["ledger"]["rows"]) if diag_cfg is None else dict(diag_cfg["rows"])
  assert s4["descent_mode"] == "legacy_16d_E16_cap_C6_modeA"
  assert s4["uses_8d8d"] is False and s4["uses_bkz"] is False
  assert float(s4["bound_cell"]) == 4400.0 and float(s4["sieve_hit"]) == 1400.0
  assert abs(float(s4["mont5"]) - 367.76) < 1e-6 and float(s4["BA"]) == 4.0 and float(s4["boot_alpha"]) == 0.0
  assert float(s4["max_stor_log2_B"]) == 0.0

  vals_disjoint = tbl["job3_boot48_s64"]["disjoint_2048"]["lll_B0_bitlens"]
  lll_ir = int(j3_res["lll_boot48_ir_derived_live"])
  h5_disp = verify_h39_h5_dispersion_live(tbl["h39_native_h5_cohort"]) if which == "e14" else None
  sc = tbl["stage4_schedules"][which]
  # Assert Stage-4 uses a conservative 1-h <= observed Stage-3 U28 worst-seed 1-h!
  u28_omh = float(tbl["stage3_fm0_ladder"][which][-1]["one_minus_h_min"])
  assert float(sc["one_minus_h"]) <= u28_omh + 1e-9

  live = evaluate_stage4_point_live(sc, tbl["h39_descent_stats"], vals_disjoint, lll_ir)
  decl = s4["primary_e14"] if which == "e14" else s4["sensitivity_e18"]
  assert abs(live["two_u"] - float(decl["two_u"])) < 0.005, f"{which} two_u live={live['two_u']} vs decl={decl['two_u']}"
  assert abs(live["boot_u"] - float(decl["boot_u"])) < 0.005, f"{which} boot_u live={live['boot_u']} vs decl={decl['boot_u']}"
  assert abs(live["sub_u"] - float(decl["sub_u"])) < 0.005, f"{which} sub_u live={live['sub_u']} vs decl={decl['sub_u']}"
  assert abs(live["phi_tree"] - float(decl["phi_tree"])) < 0.002, f"{which} phi_tree live={live['phi_tree']} vs decl={decl['phi_tree']}"
  assert live["two_u"] <= rows["both_individual_logs_exp"]

  return {
    "ok": True,
    "which": which,
    "job3_single_basis_s64": j3_res,
    "h39_h5_dispersion_cohort": h5_disp,
    "knap3g_and_inward_regressions": reg_res,
    "descent_mode": s4["descent_mode"],
    "uses_8d8d": False,
    "uses_bkz": False,
    "live_dp_and_3g_boot": live,
    "max_stor_log2_B": 0.0,
  }
