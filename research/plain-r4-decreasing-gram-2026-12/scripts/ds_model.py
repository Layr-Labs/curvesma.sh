"""ds_model.py -- TRANSCRIPTION (read-only copy of the published listing) of the
yield-model functions of the package file q15_descent16.py (r3 candidate,
lines 7-70, 121-154 and 224-282): _rho_coefficients / rho_series / RHO_TAB_LO,
_conv, window_rows, _ss_lower2_tau_c, ss_lower2_tau.

Used by the standalone GE/DD cohort harness as the INDEPENDENT per-cell
smoothness probability p(bf, bg) = ss_lower2_tau(bf, ...) * ss_lower2_tau(bg, ...)
exactly as the shipped q15_exact_h5_diag.py::_scan_ideal does.  The in-package
verifier calls the package's own DS.ss_lower2_tau on shipped cells, so every
model number it prints is re-derived with the package function.
No other package code is used."""
import functools
from decimal import Decimal, localcontext
import math
import operator as _OP
from math import exp, factorial, floor, log, log1p, log2
LN2 = log(2.0)
KMAX = 64
KA_MAX = 20
RSTEP = 1.0 / 1024.0
def _rho_coefficients(kmax=KMAX, nt=600):
 with localcontext() as ctx:
  ctx.prec = 200
  zero, one = Decimal(0), Decimal(1)
  coefs = [None, [one] + [zero] * (nt - 1)]
  for k in range(2, kmax + 1):
   previous, c = coefs[k - 1], [zero] * nt
   for m in range(nt - 1):
    c[m + 1] = (previous[m] + m * c[m]) / (k * (m + 1))
   c[0] = previous[0] - sum(c[1:])
   coefs.append(c)
  out = [None]
  for c in coefs[1:]:
   big = max(abs(x) for x in c)
   while len(c) > 1 and abs(c[-1]) < big * Decimal("1e-25"):
    c = c[:-1]
   out.append([float(x) for x in c])
  return out
RHO_COEFS = _rho_coefficients()
_RHO_COEFS_REV = tuple(tuple(reversed(c)) if c is not None else None for c in RHO_COEFS)
def rho_series(u):
 if u <= 1.0:
  return 1.0
 k = math.ceil(u)
 if k > KMAX:
  return 0.0
 x, value = k - u, 0.0
 for c in _RHO_COEFS_REV[k]:
  value = value * x + c
 return value if value > 0.0 else 0.0
RHO_TAB = [rho_series(i * RSTEP) for i in range(int(KMAX / RSTEP) + 2)]
_ONE_IDX = int(round(1.0 / RSTEP))
import struct as _ST_ULP
def _step_ulp(v, target, steps=16):
 if v >= 0.0 and math.isfinite(v):
  u = _ST_ULP.unpack("<Q", _ST_ULP.pack("<d", v))[0]
  if target > v:
   return _ST_ULP.unpack("<d", _ST_ULP.pack("<Q", u + steps))[0]
  if target < v:
   return _ST_ULP.unpack("<d", _ST_ULP.pack("<Q", u - steps))[0] if u >= steps else 0.0
 for _ in range(steps):
  v = math.nextafter(v, target)
 return v
RHO_TAB_LO = [_step_ulp(v, 0.0, 16) if i > _ONE_IDX and v > 0.0 else v for i, v in enumerate(RHO_TAB)]
RHO_TAB_HI = [_step_ulp(v, math.inf, 16) if i > _ONE_IDX else v for i, v in enumerate(RHO_TAB)]
import operator as _OP
_SUMPROD = getattr(math, "sumprod", lambda a, b, _m=_OP.mul: sum(map(_m, a, b)))
def rho_lo(u):
 if u <= 1.0:
  return 1.0
 i = math.ceil(u / RSTEP)
 return RHO_TAB_LO[i] if i < len(RHO_TAB_LO) else 0.0
def rho_hi(u):
 if u <= 1.0:
  return 1.0
 i = floor(u / RSTEP)
 if i + 1 >= len(RHO_TAB_HI):
  return 1.0 / factorial(floor(u))
 return RHO_TAB_HI[i]
def _conv(a, b):
 out = [0.0] * (len(a) + len(b) - 1)
 nz_a = [i for i, x in enumerate(a) if x]
 nz_b = [j for j, y in enumerate(b) if y]
 if not nz_a or not nz_b:
  return out
 a0, a1 = nz_a[0], nz_a[-1] + 1
 b0, b1 = nz_b[0], nz_b[-1] + 1
 aa = a[a0:a1]
 bb_rev = b[b0:b1][::-1]
 La, Lb = a1 - a0, b1 - b0
 pad = [0.0] * (Lb - 1)
 ap = pad + aa + pad
 sp = _SUMPROD
 base = a0 + b0
 out[base : base + La + Lb - 1] = [sp(ap[k : k + Lb], bb_rev) for k in range(La + Lb - 1)]
 return out
@functools.lru_cache(None)
def window_rows(n, base, iA, mesh, kmax=KA_MAX):
 h = (n - base) / mesh
 wA = [log1p(h / (base + i * h)) if i < iA else 0.0 for i in range(mesh)]
 wB = [log1p(h / (base + i * h)) if i >= iA else 0.0 for i in range(mesh)]
 PA = [[1.0]]
 for j in range(1, kmax + 1):
  PA.append([x / j for x in _conv(PA[-1], wA)])
 PB = [[1.0], wB]
 rows = {}
 for jA in range(kmax + 1):
  for jB in range(2):
   r = PA[jA] if jB == 0 else _conv(PA[jA], PB[1])
   i0 = next((idx for idx, v in enumerate(r) if v), len(r))
   i1 = len(r) - next((idx for idx, v in enumerate(reversed(r)) if v), len(r))
   rows[jA, jB] = (r, i0, i1)
 return rows, h
@functools.lru_cache(None)
def _ss_lower2_tau_c(m, base, n, iA, kA, kB, mesh, alpha, tau):
 rows, h = window_rows(n, base, iA, mesh, kA)
 tab, ntab, ceil = RHO_TAB_LO, len(RHO_TAB_LO), math.ceil
 inv_br = 1.0 / (base * RSTEP)
 hk = h * inv_br
 sp = _SUMPROD
 step_j = int(round(1.0 / RSTEP))
 k0_0 = (m + alpha) * inv_br
 cap = m if m < tau else tau
 jBs = (0, 1) if kB else (0,)
 j_lim = kA + (2 if kB else 1)
 plan = []
 g_lo, g_hi = 10**9, -1
 for j in range(j_lim):
  items = []
  ifeas_j = int(floor((cap - j * h - j * base) / h)) if h > 0 else 10**9
  k0 = k0_0 - j * step_j
  i_ntab = int((k0 - (ntab - 1)) / hk) if hk > 0.0 else 0
  for jB in jBs:
   jA = j - jB
   if not (0 <= jA <= kA):
    continue
   row, r_lo, r_hi = rows[jA, jB]
   if r_lo >= r_hi:
    continue
   ifeas = r_hi - 1 if (r_hi - 1) < ifeas_j else ifeas_j
   if ifeas < r_lo:
    continue
   imin = r_lo if r_lo > i_ntab else i_ntab
   if imin <= ifeas:
    items.append((row, imin, ifeas))
  if not items:
   continue
  t0 = min(it[1] for it in items)
  t1 = max(it[2] for it in items)
  if t0 < g_lo:
   g_lo = t0
  if t1 > g_hi:
   g_hi = t1
  plan.append((j, k0, t0, t1, items))
 tot = 0.0
 if plan:
  idx0 = [ceil(k0_0 - i * hk) for i in range(g_lo, g_hi + 1)]
  for j, k0, t0, t1, items in plan:
   sh = j * step_j
   sl = idx0[t0 - g_lo : t1 - g_lo + 1]
   if k0 - t1 * hk <= 0.0 or k0 - t0 * hk >= ntab:
    arr = [1.0 if (k := x - sh) <= 0 else (tab[k] if k < ntab else 0.0) for x in sl]
   else:
    arr = [tab[x - sh] for x in sl]
   for row, imin, ifeas in items:
    tot += sp(row[imin : ifeas + 1], arr[imin - t0 : ifeas - t0 + 1])
 return tot
def ss_lower2_tau(m, base, n, iA, kA, kB, mesh, alpha, tau):
 m = math.ceil(m)
 if n <= base:
  return rho_lo((m + alpha) / base)
 return _ss_lower2_tau_c(m, base, n, iA, kA, kB, mesh, alpha, tau)
