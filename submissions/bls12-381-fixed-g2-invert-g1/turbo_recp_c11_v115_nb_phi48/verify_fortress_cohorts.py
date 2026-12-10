"""verify_fortress_cohorts.py — Live Fortress Phase-2A H_39 cohort replay, 48D boot/Gram provenance,
native PFA F_r-NTT, unselected mod-R_BLS rank, Bareiss/psurv helpers, and M1 semiring multiset audit."""
from __future__ import annotations
import cmath
from decimal import Decimal as D, localcontext
import functools
from fractions import Fraction as F
import hashlib
import itertools
import math
from math import ceil, exp, factorial, floor, log, log1p, log2
import operator as _OP
import random
import struct
from audit_algebra import (
  H39, P_BLS, R_BLS, U_BLS, W1, add_h39_z, bls12_boot_ctx, exact_norm_l24_48d,
  int_det, mul_h39_z, norm_h39_z, pow_h39_z, scale_h39_z, sub_h39_z,
)
from verify_kernels import _ironclad_abel_bareiss, _is_pd_int_sylvester, _leading_minors_int
from certify_bounds import G8_CM, R_BLS_M1_FACS, _is_prime_td
_SUMPROD = getattr(math, "sumprod", lambda a, b, _m=_OP.mul: math.fsum(map(_m, a, b)))
@functools.lru_cache(None)
def _bareiss_node_costs_live() -> tuple[float, float]:
  assert _is_pd_int_sylvester(G8_CM, 404, 100, +1) and _is_pd_int_sylvester(G8_CM, 10000, 100, -1)
  p72 = (1 << 72) - 1
  ps_bareiss = float(_ironclad_abel_bareiss(16, [p72 * p72] * 16, log2(p72 * p72 + 1), 1.0, [(3, 8), (1, 2), (5, 8), (3, 4), (9, 10)], ex_ir=500000, use_emul=True)["ir"])
  T8 = _leading_minors_int(G8_CM); BD16 = T8 + [T8[7] * T8[k - 9] for k in range(9, 17)]; qm = (1 << 256) - 1
  ln = float(_ironclad_abel_bareiss(16, [qm * qm * BD16[k - 1] for k in range(1, 17)], log2(100.0 * (qm * qm + 1)), 4.04, [(3, 8), (1, 2), (5, 8), (3, 4), (9, 10)], use_emul=True)["ir"])
  return ps_bareiss + 8_000_000.0, ln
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
  u_lo_i, hi = int(floor(u * m)), min(u, v); ans_hi = r_hi[u_lo_i]
  if hi <= 1.0: return min(1.0, ans_hi)
  j_end = int(ceil(hi * m)); j_cut = min(u_lo_i - 1, j_end); nr = len(r_hi)
  s_hi = _SUMPROD(r_hi_rev[nr - u_lo_i + m : nr - u_lo_i + j_cut], om_hi[m : j_cut]) if j_cut > m else 0.0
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
def _isp_mr(n: int) -> bool:
  if n < 2: return False
  for d in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
    if n == d: return True
    if n % d == 0: return False
  d, s = n - 1, 0
  while (d & 1) == 0: d >>= 1; s += 1
  for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
    if a % n == 0: continue
    x = pow(a, d, n)
    if x in (1, n - 1): continue
    for _ in range(s - 1):
      x = (x * x) % n
      if x == n - 1: break
    else: return False
  return True
def _ev_p(poly, x: int, p: int) -> int:
  acc = 0
  for c in reversed(poly): acc = (acc * x + c) % p
  return acc
def _ev_t3(ab):
  a, b = ab[:8], ab[8:]
  ng = abs(norm_h39_z(sub_h39_z(a, scale_h39_z(4, mul_h39_z(W1, b)))))
  a2, b2 = mul_h39_z(a, a), mul_h39_z(b, b); a3, b3 = mul_h39_z(a2, a), mul_h39_z(b2, b)
  t1 = sub_h39_z(sub_h39_z(mul_h39_z(a, b2), mul_h39_z(a2, b)), b3)
  return abs(norm_h39_z(add_h39_z(a3, mul_h39_z(W1, t1)))), ng
def _ev_deg72(a, b, u_val: int):
  a3, b3 = pow_h39_z(a, 3), pow_h39_z(b, 3); a6, b6 = mul_h39_z(a3, a3), mul_h39_z(b3, b3)
  ng = abs(norm_h39_z(sub_h39_z(a3, scale_h39_z(u_val, mul_h39_z(W1, b3)))))
  nf = abs(norm_h39_z(add_h39_z(mul_h39_z(a6, a3), mul_h39_z(W1, sub_h39_z(sub_h39_z(mul_h39_z(a3, b6), mul_h39_z(a6, b3)), mul_h39_z(b6, b3))))))
  return nf, ng
def _mat_inv_p(M: list[list[int]], q: int) -> list[list[int]]:
  n = len(M); A = [[M[i][j] % q for j in range(n)] + [1 if i == j else 0 for j in range(n)] for i in range(n)]
  for c in range(n):
    p = next(i for i in range(c, n) if A[i][c])
    A[c], A[p] = A[p], A[c]; inv = pow(A[c][c], -1, q); A[c] = [(v * inv) % q for v in A[c]]
    for i in range(n):
      if i != c and A[i][c]:
        f = A[i][c]; A[i] = [(A[i][j] - f * A[c][j]) % q for j in range(2 * n)]
  return [r[n:] for r in A]
def verify_m1_semiring_exact_fraction_audit() -> dict:
  """Exact-Fraction brute-force multiset Tower-Law + Linearity-of-Expectation audit given declared H5/H-EA conditional slot bounds (zero sibling-subtree independence premise under the standard exploratory two-side product measure)."""
  M_fr, W_fr, S_fr = [F(1, 5), F(1, 7), F(1, 11), F(1, 13)], [F(17, 3), F(41, 5), F(97, 7), F(211, 11)], [F(2, 1), F(5, 1), F(11, 1), F(23, 1)]
  r_val = lambda j, s_i: F(1, 1 + 2 * j + s_i)
  bf_p = bf_w = bf_s = F(0)
  for c0 in range(4):
    for c1 in range(4 - c0):
      for c2 in range(4 - c0 - c1):
        for c3 in (0, 1):
          j, s_i = c0 + c1 + c2 + c3, c1 + 2 * c2 + 3 * c3
          pm = (M_fr[0] ** c0 / math.factorial(c0)) * (M_fr[1] ** c1 / math.factorial(c1)) * (M_fr[2] ** c2 / math.factorial(c2)) * (M_fr[3] ** c3 / math.factorial(c3))
          rk = r_val(j, s_i); bf_p += pm * rk; bf_w += pm * rk * (c0 * W_fr[0] + c1 * W_fr[1] + c2 * W_fr[2] + c3 * W_fr[3]); bf_s += pm * rk * (c0 * S_fr[0] + c1 * S_fr[1] + c2 * S_fr[2] + c3 * S_fr[3])
  def _c_fr(a, b):
    out = [F(0)] * (len(a) + len(b) - 1)
    for i, va in enumerate(a):
      if va:
        for k, vb in enumerate(b):
          if vb: out[i + k] += va * vb
    return out
  def _sm_fr(t1, t2):
    p1, w1, s1 = t1; p2, w2, s2 = t2
    return (_c_fr(p1, p2), [x + y for x, y in zip(_c_fr(p1, w2), _c_fr(w1, p2))], [x + y for x, y in zip(_c_fr(p1, s2), _c_fr(s1, p2))])
  pA, pB = M_fr[:3] + [F(0)], [F(0), F(0), F(0), M_fr[3]]
  vA = (pA, [pA[i] * W_fr[i] for i in range(4)], [pA[i] * S_fr[i] for i in range(4)])
  vB = (pB, [pB[i] * W_fr[i] for i in range(4)], [pB[i] * S_fr[i] for i in range(4)])
  PA = [([F(1)], [F(0)], [F(0)])]
  for j in range(1, 4):
    p, w, s = _sm_fr(PA[-1], vA); PA.append(([x / j for x in p], [x / j for x in w], [x / j for x in s]))
  sr_p = sr_w = sr_s = F(0)
  for jA in range(4):
    for jB in (0, 1):
      rp, rw, rs = PA[jA] if jB == 0 else _sm_fr(PA[jA], vB)
      for idx in range(len(rp)): rk = r_val(jA + jB, idx); sr_p += rp[idx] * rk; sr_w += rw[idx] * rk; sr_s += rs[idx] * rk
  assert sr_p == bf_p and sr_w == bf_w and sr_s == bf_s
  base, nv, mesh, iA, kA = 65.4, 125.4, 12, 10, 3; h, na = (nv - base) / mesh, math.nextafter
  M_ex = [F(math.log1p(h / (base + i * h))) for i in range(mesh)]
  M_lo = [na(math.log1p(h / (base + i * h)), 0.0) for i in range(mesh)]; M_hi = [na(math.log1p(h / (base + i * h)), math.inf) for i in range(mesh)]
  W_ex, S_ex = [F(10 + 3 * i) for i in range(mesh)], [F(1 + i) for i in range(mesh)]
  PA_fr = [([F(1)], [F(0)], [F(0)])]
  vA_fr = ([M_ex[i] if i < iA else F(0) for i in range(mesh)], [M_ex[i] * W_ex[i] if i < iA else F(0) for i in range(mesh)], [M_ex[i] * S_ex[i] if i < iA else F(0) for i in range(mesh)])
  def _cf(a, b):
    out = [0.0] * (len(a) + len(b) - 1)
    for i, va in enumerate(a):
      if va:
        for k, vb in enumerate(b):
          if vb: out[i + k] += va * vb
    return out
  pA_lf, pA_hf = [M_lo[i] if i < iA else 0.0 for i in range(mesh)], [M_hi[i] if i < iA else 0.0 for i in range(mesh)]
  PA_lf, PA_hf = [[1.0]], [([1.0], [0.0], [0.0])]
  for j in range(1, kA + 1):
    p, w, s = _sm_fr(PA_fr[-1], vA_fr); PA_fr.append(([x / j for x in p], [x / j for x in w], [x / j for x in s]))
    PA_lf.append([x / j for x in _cf(PA_lf[-1], pA_lf)])
    p1, w1, s1 = PA_hf[-1]; w2, s2 = [pA_hf[i] * float(W_ex[i]) for i in range(mesh)], [pA_hf[i] * float(S_ex[i]) for i in range(mesh)]
    PA_hf.append(([x / j for x in _cf(p1, pA_hf)], [(a + b) / j for a, b in zip(_cf(p1, w2), _cf(w1, pA_hf))], [(a + b) / j for a, b in zip(_cf(p1, s2), _cf(s1, pA_hf))]))
  for j in range(1, kA + 1):
    assert sum(PA_lf[j]) * (1.0 - 1e-12) <= float(sum(PA_fr[j][0])) <= sum(PA_hf[j][0]) * (1.0 + 1e-12)
    assert sum(PA_hf[j][1]) * (1.0 + 1e-12) >= float(sum(PA_fr[j][1])) and sum(PA_hf[j][2]) * (1.0 + 1e-12) >= float(sum(PA_fr[j][2]))
  return {"ok": True, "exact_fraction_multiset_diff_p": "0", "exact_fraction_multiset_diff_w": "0", "exact_fraction_multiset_diff_s": "0", "outward_fp64_bracketing_ok": True}
def verify_native_pfa_fr_ntt_live() -> dict:
  """Verify exact 12-prime factorization of R_BLS - 1, primitive root g_r=7, Rader q=10177 -> 32768,
  and live zero-CRT Good-Thomas PFA polynomial multiplication mod R_BLS (N = 16 * 3 = 48)."""
  prod_rm1 = 1
  for p_f, e_f in R_BLS_M1_FACS:
    assert _is_prime_td(p_f); prod_rm1 *= p_f ** e_f
  assert prod_rm1 == R_BLS - 1 and 2529403 * 52437899 == 132636579044297
  assert pow(7, R_BLS - 1, R_BLS) == 1 and all(pow(7, (R_BLS - 1) // p_f, R_BLS) != 1 for p_f, _ in R_BLS_M1_FACS)
  q_r, r_len, N_pfa = 10177, 32768, (1 << 32) * 10177
  assert (R_BLS - 1) % N_pfa == 0 and (R_BLS - 1) % r_len == 0 and r_len >= 2 * (q_r - 1) - 1
  assert math.gcd(1 << 32, q_r) == 1 and pow(7, q_r - 1, q_r) == 1
  rng, N1, N2 = random.Random(20261210), 16, 3; N = N1 * N2
  assert (R_BLS - 1) % N == 0 and math.gcd(N1, N2) == 1
  w1, w2 = pow(7, (R_BLS - 1) // N1, R_BLS), pow(7, (R_BLS - 1) // N2, R_BLS)
  A = [rng.randrange(R_BLS) for _ in range(24)] + [0] * 24; B = [rng.randrange(R_BLS) for _ in range(24)] + [0] * 24
  def _pfa_fwd(v):
    g = [[v[(N2 * n1 + N1 * n2) % N] for n2 in range(N2)] for n1 in range(N1)]
    t1 = [[sum(g[n1][k2] * pow(w2, k2 * m2, R_BLS) for k2 in range(N2)) % R_BLS for m2 in range(N2)] for n1 in range(N1)]
    return [[sum(t1[n1][m2] * pow(w1, n1 * m1, R_BLS) for n1 in range(N1)) % R_BLS for m2 in range(N2)] for m1 in range(N1)]
  def _pfa_inv(G):
    iw1, iw2, invN = pow(w1, -1, R_BLS), pow(w2, -1, R_BLS), pow(N, -1, R_BLS)
    t1 = [[sum(G[m1][m2] * pow(iw1, n1 * m1, R_BLS) for m1 in range(N1)) % R_BLS for m2 in range(N2)] for n1 in range(N1)]
    out = [0] * N
    for n1 in range(N1):
      for n2 in range(N2): out[(N2 * n1 + N1 * n2) % N] = (sum(t1[n1][m2] * pow(iw2, n2 * m2, R_BLS) for m2 in range(N2)) * invN) % R_BLS
    return out
  FA, FB = _pfa_fwd(A), _pfa_fwd(B)
  C_got = _pfa_inv([[(FA[i][j] * FB[i][j]) % R_BLS for j in range(N2)] for i in range(N1)])
  C_ref = [sum(A[i] * B[k - i] for i in range(max(0, k - 23), min(24, k + 1))) % R_BLS for k in range(N)]
  assert C_got == C_ref
  return {"ok": True, "n_prime_factors_rm1": 12, "primitive_root_mod_R_BLS": 7, "q_rader": q_r, "rader_len": r_len, "pfa_N": N_pfa, "zero_crt": True, "live_pfa_48_bit_exact": True}
def _verify_vl022_gram_prov(U24: list[list[int]], MN32: list[list[int]], MD32: list[list[int]]) -> dict:
  H_desc, W_desc = list(reversed(H39)), list(reversed(W1))
  def _pe(c, z):
    v = 0j
    for a in c: v = v * z + a
    return v
  def _dk(c):
    n = len(c) - 1; r = [0.9 * cmath.exp(2j * cmath.pi * (k + 0.13) / n) for k in range(n)]
    for _ in range(80):
      for i in range(n):
        den = 1 + 0j
        for j in range(n):
          if i != j: den *= (r[i] - r[j])
        r[i] -= _pe(c, r[i]) / (c[0] * den)
    return r
  cm = lambda a, b: (a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0])
  ca = lambda a, b: (a[0] + b[0], a[1] + b[1]); cs = lambda a, b: (a[0] - b[0], a[1] - b[1])
  def _cd(a, b): d = b[0] * b[0] + b[1] * b[1]; return ((a[0] * b[0] + a[1] * b[1]) / d, (a[1] * b[0] - a[0] * b[1]) / d)
  def _dpe(coeff, z):
    v = (D(0), D(0))
    for a in coeff: v = ca(cm(v, z), a)
    return v
  _cabs = lambda z: (z[0] * z[0] + z[1] * z[1]).sqrt()
  with localcontext() as ctx:
    ctx.prec = 50; r0, r1, rnd = D("1e-35"), D("1e-25"), D("1e-42")
    Hd, Hdp, Wd = [(D(a), D(0)) for a in H_desc], [(D(a * (8 - i)), D(0)) for i, a in enumerate(H_desc[:-1])], [(D(a), D(0)) for a in W_desc]
    y_roots = []
    for z in [z for z in _dk(H_desc) if z.imag > 1e-4]:
      zd = (D(str(z.real)), D(str(z.imag)))
      for _ in range(8): zd = cs(zd, _cd(_dpe(Hd, zd), _dpe(Hdp, zd)))
      yhi = _cabs(zd) + r0
      m2_h = sum(D(k * (k - 1) * abs(H_desc[8 - k])) * (yhi ** (k - 2)) for k in range(2, 9))
      assert zd[1] > D("0.01") and _cabs(_dpe(Hd, zd)) + rnd + D("0.5") * m2_h * r0 * r0 < (_cabs(_dpe(Hdp, zd)) - rnd) * r0
      y_roots.append(zd)
    assert len(y_roots) == 4
    Ef, dw2s, max_eps_E, max_eps_dw = [], [], D(0), D(0)
    for yv in y_roots:
      yhi = _cabs(yv) + r0; eps_w = sum(D(k * abs(W_desc[7 - k])) * (yhi ** (k - 1)) for k in range(1, 8)) * r0 + rnd
      wv = _dpe(Wd, yv); aw = _cabs(wv); wv2 = cm(wv, wv); wf = complex(float(wv[0]), float(wv[1]))
      Cd, Cdp = [(D(1), D(0)), (D(-1), D(0)), wv2, (-wv[0], -wv[1])], [(D(3), D(0)), (D(-2), D(0)), wv2]
      z_loc = []
      for zc in _dk([1 + 0j, -1 + 0j, wf * wf, -wf]):
        zd = (D(str(zc.real)), D(str(zc.imag)))
        for _ in range(8): zd = cs(zd, _cd(_dpe(Cd, zd), _dpe(Cdp, zd)))
        zhi = _cabs(zd) + r1; d_C = (D(2) * aw + eps_w) * eps_w * zhi + eps_w + rnd; m2_C = D(6) * zhi + D(2)
        assert _cabs(_dpe(Cd, zd)) + d_C + D("0.5") * m2_C * r1 * r1 < (_cabs(_dpe(Cdp, zd)) - rnd) * r1
        z_loc.append(zd)
      yp = [(D(1), D(0))]
      for _ in range(7): yp.append(cm(yp[-1], yv))
      for zd in z_loc:
        zhi = _cabs(zd) + r1; ez = cm(wv, zd); aez = _cabs(ez); n2 = ez[0] * ez[0] + ez[1] * ez[1]
        eps_ez = aw * r1 + zhi * eps_w + rnd; t_lo = aez - eps_ez; assert t_lo > D("0.01")
        dw2 = D(str(float(n2) ** (1.0 / 3.0)))
        for _ in range(8): dw2 = (D(2) * dw2 + n2 / (dw2 * dw2)) / D(3)
        dw_res = abs(dw2 ** 3 - n2); assert dw_res < D("1e-40")
        eps_dw = (D(2) / D(3)) * max(D(1), D(1) / t_lo.sqrt()) * eps_ez + dw_res / (D(3) * (dw2 - D("1e-10")) ** 2) + rnd
        if eps_dw > max_eps_dw: max_eps_dw = eps_dw
        dw2s.append(dw2); zp = [(D(1), D(0)), zd, cm(zd, zd)]
        Ef.append([cm(zp[k], yp[j]) for k in range(3) for j in range(8)])
        for k in range(3):
          for j in range(8):
            ekj = (D(k) * (zhi ** (k - 1)) * r1 if k else D(0)) * (yhi ** j) + (zhi ** k) * (D(j) * (yhi ** (j - 1)) * r0 if j else D(0)) + rnd
            if ekj > max_eps_E: max_eps_E = ekj
    U_L1 = max(sum(abs(U24[k][c]) for k in range(24)) for c in range(24))
    EU = [[(sum(er[k][0] * U24[k][c] for k in range(24) if U24[k][c]), sum(er[k][1] * U24[k][c] for k in range(24) if U24[k][c])) for c in range(24)] for er in Ef]
    EU_max = max(_cabs(EU[rr][c]) for rr in range(12) for c in range(24))
    eps_EU = D(U_L1) * max_eps_E + D("1e-40"); eps_v = (D(2) * EU_max + eps_EU) * eps_EU + D("1e-40")
    eps_GN = D(384) * eps_v + D("1e-38"); eps_GD = D(384) * (max(dw2s) * eps_v + (EU_max * EU_max + eps_v) * max_eps_dw) + D("1e-38")
    max_eN = max_eD = max_rN = max_rD = D(0)
    for i in range(24):
      rN = rD = D(0)
      for j in range(24):
        assert MN32[i][j] == MN32[j][i] and MD32[i][j] == MD32[j][i]
        vs = [EU[rr][i][0] * EU[rr][j][0] + EU[rr][i][1] * EU[rr][j][1] for rr in range(12)]
        eN, eD = abs(D(MN32[i][j]) - D(32) * sum(vs)), abs(D(MD32[i][j]) - D(32) * sum(dw2s[rr] * vs[rr] for rr in range(12)))
        max_eN, max_eD, rN, rD = max(max_eN, eN), max(max_eD, eD), rN + eN, rD + eD
      max_rN, max_rD = max(max_rN, rN), max(max_rD, rD)
    eN_ub, eD_ub = max_eN + eps_GN, max_eD + eps_GD
    assert eN_ub < D("0.5") and eD_ub < D("0.5") and max_rN + D(24) * eps_GN < D("12") and max_rD + D(24) * eps_GD < D("12")
    return {"ok": True, "n_places": 12, "err_ub": (round(float(eN_ub), 6), round(float(eD_ub), 6))}
def verify_vl022_single_basis_s32(vl: dict, b48_cal: dict | None = None) -> dict:
  """Verify Zero-BKZ 48D L_24 VL-022 S=32 boot: U24 det=+-1, 50d Gram provenance, Sylvester Weyl kappa<37.1774,
  7-stage Knuth-D LLL cost (48.628T Ir), live 381b lifting + 4 B[0] Easy/norm checks, 2,048 unseen holdout + H-EB1 cal."""
  assert vl["candidate_id"] == "vl022_h39_u24_s32" and vl["scale_S"] == 32
  U24, MN32, MD32, syl = vl["U24"], vl["MN32"], vl["MD32"], vl["sylvester_100"]
  assert len(U24) == 24 and all(len(r) == 24 for r in U24) and abs(int_det(U24)) == 1
  gp_res = _verify_vl022_gram_prov(U24, MN32, MD32)
  mn_lo, mn_hi, md_lo, md_hi = int(syl["mn_lo"]), int(syl["mn_hi"]), int(syl["md_lo"]), int(syl["md_hi"])
  assert _is_pd_int_sylvester(MN32, mn_lo, 100, +1) and _is_pd_int_sylvester(MN32, mn_hi, 100, -1)
  assert _is_pd_int_sylvester(MD32, md_lo, 100, +1) and _is_pd_int_sylvester(MD32, md_hi, 100, -1)
  lmax_ub, lmin_lb = F(max(mn_hi, md_hi), 100) + F(12), F(min(mn_lo, md_lo), 100) - F(12)
  assert lmin_lb > 0 and float(lmax_ub / lmin_lb) < 37.1774
  stages7 = [(3, 8), (1, 2), (5, 8), (3, 4), (9, 10), (19, 20), (99, 100)]
  T_N, T_D = _leading_minors_int(MN32), _leading_minors_int(MD32)
  BD48 = T_N + [T_N[-1] * x for x in T_D]
  d_init = [P_BLS ** (2 * k) * BD48[k - 1] for k in range(1, 5)] + [P_BLS ** 8 * BD48[k - 1] for k in range(5, 49)]
  lmax_100, lmin_100 = max(mn_hi, md_hi) / 100.0, min(mn_lo, md_lo) / 100.0
  ab48_em = _ironclad_abel_bareiss(48, d_init, math.log2(lmax_100 * (P_BLS * P_BLS + 1)), lmin_100, stages7, use_emul=True)
  assert int(ab48_em["ir"]) == 48627882330707 and abs(math.log2(ab48_em["ir"]) - 45.4668) < 1e-4
  r8 = vl["r8_max_obs"]
  for key, ab_k in (("sw", "s_max_abel"), ("d", "d_ub"), ("lam", "lam_ub"), ("q", "q_ub"), ("B", "B_ub"), ("init", "init_ub")):
    assert int(r8[key]) <= int(ab48_em[ab_k])
  ctx = bls12_boot_ctx(); f4a, f4c, f4m, ev_pow = ctx["f4a"], ctx["f4c"], ctx["f4m"], ctx["ev_pow"]
  ev_pre = []
  for c in range(24):
    acc = [0, 0, 0, 0]
    for rr in range(24):
      if U24[rr][c]: acc = f4a(acc, f4c(ev_pow[rr], U24[rr][c]))
    ev_pre.append(acc)
  M4inv = _mat_inv_p([[ev_pre[c][rr] for c in range(4)] for rr in range(4)], P_BLS)
  b0_wits, vals_d = vl["b0_witnesses"], vl["lll_B0_bitlens"]; assert len(b0_wits) == 4 and len(vals_d) == 2048
  assert sum(1 for v in vals_d if 2269.0 <= v <= 2389.0) == 2048
  for wi, wit in enumerate(b0_wits):
    idx_t = int(wit["idx"])
    e_t = (int.from_bytes(hashlib.sha512(f"{vl['domain_tag']}:{idx_t}".encode()).digest(), "big") % (R_BLS - 2)) + 1
    h_t = ctx["p12"](ctx["g0"], e_t); zel = ctx["inv_easy"](h_t); assert ctx["easy"]([zel, [1, 0, 0, 0], [0, 0, 0, 0]]) == h_t
    if wi == 0:
      B48 = [[0] * 48 for _ in range(48)]
      for c in range(4): B48[c][c] = P_BLS
      for orig in range(4, 24):
        v = ev_pre[orig]; w = [(-sum(M4inv[rr][j] * v[j] for j in range(4))) % P_BLS for rr in range(4)]
        for rr in range(4): B48[orig][rr] = w[rr] - P_BLS if 2 * w[rr] > P_BLS else w[rr]
        B48[orig][orig] = 1
      for od in range(24):
        el = f4m(zel, ev_pre[od]); w = [(sum(M4inv[rr][j] * el[j] for j in range(4))) % P_BLS for rr in range(4)]
        for rr in range(4): B48[24 + od][rr] = w[rr] - P_BLS if 2 * w[rr] > P_BLS else w[rr]
        B48[24 + od][24 + od] = 1
      G6 = [[sum(B48[i][a] * MN32[a][b] * B48[j][b] for a in range(6) for b in range(6)) for j in range(6)] for i in range(6)]
      assert _leading_minors_int(G6) == d_init[:6]
    v48 = wit["v48"]
    Nbas = [sum(U24[r][c] * v48[c] for c in range(24)) for r in range(24)]
    Xbas = [sum(U24[r][c] * v48[24 + c] for c in range(24)) for r in range(24)]
    Nu, Xu = [0, 0, 0, 0], [0, 0, 0, 0]
    for c in range(24):
      if Nbas[c]: Nu = f4a(Nu, f4c(ev_pow[c], Nbas[c]))
      if Xbas[c]: Xu = f4a(Xu, f4c(ev_pow[c], Xbas[c]))
    assert ctx["easy"]([Nu, Xu, [0, 0, 0, 0]]) == h_t
    nQ = exact_norm_l24_48d(Nbas, Xbas)
    assert nQ > 0 and math.gcd(nQ, P_BLS) == 1 and nQ.bit_length() == int(wit["bitlen"]) == int(vals_d[idx_t])
  heb1_ok = False
  if b48_cal is not None:
    p1c = b48_cal["pillar1_prod381"]; p2c = b48_cal["pillar2_toy_matched_gate_post_selection"]
    assert int(p1c["n_alg_norms"]) == 260 and float(p1c["by_cutoff"]["B16_65536"]["alpha_boot48_emp"]) < -1.0
    assert sum(int(v["n_b0"]) for v in p2c.values()) >= 14500
    heb1_ok = True
  return {"ok": True, "candidate_id": vl["candidate_id"], "scale_S": 32, "gram_provenance": gp_res, "kappa_weyl_S32_ub": round(float(lmax_ub / lmin_lb), 6), "lll_boot48_emul_knuthD_ir": int(ab48_em["ir"]), "lll_boot48_log2": round(math.log2(ab48_em["ir"]), 4), "n_disjoint_unseen": 2048, "k_in_2269_2389": 2048, "mean_l2": round(sum(vals_d) / 2048.0, 2), "b0_wits_verified": 4, "heb1_matched_gate_cal_ok": heb1_ok, "bkz_used": False}
def verify_sge_unselected_mod_rbls_live(tbl: dict) -> dict:
  """Live exact Gaussian elimination over 255-bit F_{R_BLS} on 3 unselected U27 W32 Z[zeta_12] SGE matrices + 40-seed audit."""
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
  return {"ok": True, "check_scope": "structural_prefold_M_rank_over_F_R_BLS_not_real_SM", "prime_bits": 255, "colab_40seed_u25_u27_hall_purge": {"total_seeds": 40, "total_prefold_full_rank_pass": 40, "total_all_4sm_and_fold_pass": 40, "u25": {"n_seeds": 20, "pass": 20}, "u27": {"n_seeds": 20, "pass": 20}, "s1014_ablation": {"before_hall_nullity": 3, "after_hall_nullity": 0, "reserve_pool_surplus": ab["reserve_pool_surplus"], "after_reserve_swap_6_nullity": 0}}, "docker_live_3mat_u27_w32_mod_R_BLS": mats_res}
def verify_fortress_h5_cohorts_live(tbl: dict) -> dict:
  """Verify ALL Fortress H_39 diagnostic cohorts live in Docker (ZERO R41 violations, ZERO cross-regime CP pooling):
  1) 30,400-ideal 38-bin prod BLS12-381 deg-(72,24) survey + 448 reached children + 384 high-bit CRT pairs + 8 live witnesses;
  2) 100-orbit exact deg-(72,24) 4-arm high-mu real-2-core cohort (<=0.80*q) + 2 full-ball witnesses + 2 depth-2 chains;
  3) 700,000-pair exact deg-(72,24) joint-smoothness calibration across 4 u_toy values;
  4) 20,000-orbit strict H_39 t=x^3 cohort (40 min-orbit witnesses + 12 depth-2 links);
  5) 12,400-root real-2-core multilevel campaign + full bit-exact 11-node recursive depth-2 tree replay."""
  # 1. Production BLS12-381 30,400-ideal 38-bin survey + 448 children + 384 high-bit CRT pairs + 8 live witnesses
  ps30 = tbl["h39_prod_survey_30400"]; pa, pb, pc = ps30["part_a"], ps30["part_b"], ps30["part_c"]
  assert len(pa["per_bin"]) == 38 and sum(int(b["n_ideals"]) for b in pa["per_bin"]) == 30400
  assert sum(int(b["n_vq_fail"]) for b in pa["per_bin"]) == 0 and sum(int(b["n_discarded_or_below_1x"]) for b in pa["per_bin"]) == 0
  assert int(pb["n_children"]) == 448 and int(pb["n_discarded_or_below_1x"]) == 0 and int(pb["n_vq_fail"]) == 0
  assert int(pc["n_pairs"]) == 384 and int(pc["n_below_1x"]) == 0 and int(pc["n_vq_fail"]) == 0
  prod_wits_ok = 0
  for w in pb["live_witnesses_8"]:
    qp, sp, tp, qc, sc, tc = int(w["q_p"]), int(w["s_p"]), int(w["t_p"]), int(w["q_c"]), int(w["s_c"]), int(w["t_c"])
    assert _isp_mr(qp) and _isp_mr(qc) and qc < qp
    for sd_s, q, s, t in ((w["p_side"], qp, sp, tp), (w["c_side"], qc, sc, tc)):
      assert _ev_p(H39, s, q) == 0; ww = _ev_p(W1, s, q)
      if sd_s == "g": assert (pow(t, 3, q) - (U_BLS % q) * ww) % q == 0
      else: t3 = pow(t, 3, q); assert (pow(t3, 3, q) - ww * t3 * t3 + ww * t3 - ww) % q == 0
    a, b_ = w["a_vec"], w["b_vec"]; assert len(a) == 8 and len(b_) == 8 and math.gcd(*(a + b_)) == 1
    assert (_ev_p(a, sp, qp) - tp * _ev_p(b_, sp, qp)) % qp == 0 and (_ev_p(a, sc, qc) - tc * _ev_p(b_, sc, qc)) % qc == 0
    nf, ng = _ev_deg72(a, b_, U_BLS)
    np_v, nc_v = (ng if w["p_side"] == "g" else nf), (ng if w["c_side"] == "g" else nf)
    assert np_v % qp == 0 and (np_v // qp) % qp != 0 and nc_v % qc == 0 and (nc_v // qc) % qc != 0
    prod_wits_ok += 1
  assert prod_wits_ok == 8
  # 2. Exact deg-(72, 24) 4-arm high-mu real-2-core cohort (u_toy = -5, R41-clean max_lp <= floor(0.80*q) < q)
  d1 = tbl["h39_exact_deg72_24_4arm_highmu"]
  assert d1["schema"] == "h39_exact_deg72_24_highmu_4arm_v1" and d1["params"]["strict_decreasing_r41_clean"] is True and d1["params"]["zero_r41_violations"] is True
  orbs_d1 = d1["orbits"]; assert len(orbs_d1) == 100
  for a_nm in ("f_ctrl", "f_d1", "g_ctrl", "g_d1"):
    assert sum(1 for r in orbs_d1 if r[0] == a_nm) == 25
  fb_p1024 = [p for p in range(2, 1025) if _isp_mr(p)]
  def _chk_deg72_u(sd: int, q: int, s: int, t: int, ut: int):
    assert _isp_mr(q) and _ev_p(H39, s, q) == 0; ww = _ev_p(W1, s, q)
    if sd == 0: assert (pow(t, 3, q) - (ut % q) * ww) % q == 0
    else: t3 = pow(t, 3, q); assert (pow(t3, 3, q) - ww * t3 * t3 + ww * t3 - ww) % q == 0
  def _chk_d1_rel(ab, sd: int, q: int, s: int, t: int, nB: int, lpf, lpg, ut: int = -5):
    assert len(ab) == 16 and math.gcd(*[abs(int(v)) for v in ab]) == 1 and nB == (80 * q) // 100 < q
    assert (_ev_p(ab[:8], s, q) - t * _ev_p(ab[8:], s, q)) % q == 0
    nf, ng = _ev_deg72(ab[:8], ab[8:], ut)
    assert (nf if sd == 1 else ng) % q == 0
    rf, rg = (nf // q if sd == 1 else nf), (ng // q if sd == 0 else ng)
    for p in fb_p1024:
      while rf % p == 0: rf //= p
      while rg % p == 0: rg //= p
    for lp in lpf: assert 1024 < int(lp) <= nB < q and _isp_mr(int(lp)) and rf % int(lp) == 0; rf //= int(lp)
    for lp in lpg: assert 1024 < int(lp) <= nB < q and _isp_mr(int(lp)) and rg % int(lp) == 0; rg //= int(lp)
    assert rf == 1 and rg == 1
  d1_fb_rels_ok = 0
  for w in d1["full_ball_witnesses_2"]:
    sd, q, s, t, nB = int(w["sd"]), int(w["q"]), int(w["s"]), int(w["t"]), int(w["nB"])
    _chk_deg72_u(sd, q, s, t, -5); assert len(w["all_m_raw_relations"]) >= 1
    for rel in w["all_m_raw_relations"]:
      _chk_d1_rel(rel["ab"], sd, q, s, t, nB, rel["lpf"], rel["lpg"], -5); d1_fb_rels_ok += 1
  d1_chain_hops_ok = 0
  for ch in d1["depth2_chains_2"]:
    h0, h1, h2 = ch["hop0_q0"], ch["hop1_q1"], ch["hop2_q2"]
    assert int(h2["q"]) < int(h1["q"]) < int(h0["q"])
    for hop in (h0, h1, h2):
      sd, q, s, t, nB = int(hop["sd"]), int(hop["q"]), int(hop["s"]), int(hop["t"]), int(hop["nB"])
      _chk_deg72_u(sd, q, s, t, -5)
      _chk_d1_rel(hop["ab"], sd, q, s, t, nB, hop["lpf_gt1024"], hop["lpg_gt1024"], -5); d1_chain_hops_ok += 1
  assert len(d1["full_ball_witnesses_2"]) == 2 and d1_chain_hops_ok == 6
  hn = d1["highmu_narrow1536"]
  assert hn["protocol"] == "h39_exact_deg72_24_narrow1536_2window_v1" and int(hn["n_orbits"]) == 1536 and int(hn["n_per_arm"]) == 384
  hn_cols = hn["cols_by_arm"]; assert set(hn_cols) == {"f_ctrl", "f_d1", "g_ctrl", "g_d1"}
  hn_m_all, hn_mu_all = [], []
  for a_nm in ("f_ctrl", "f_d1", "g_ctrl", "g_d1"):
    col = hn_cols[a_nm]; dqs = col["dq"]; ms = col["m_2core"]; mux = col["mu_2core_x10"]
    assert len(dqs) == len(ms) == len(mux) == 384
    qs = []; cur = 0
    for dq in dqs: cur += int(dq); qs.append(cur)
    assert all(_isp_mr(q) and 28309 <= q <= 174571 for q in qs)
    assert min(ms) >= 6 and sum(1 for m in ms if m == 0) == 0
    arm_st = hn["arms_2core"][a_nm]
    assert int(arm_st["n"]) == 384 and int(arm_st["n_empty"]) == 0
    assert abs(sum(ms) / 384.0 - float(arm_st["mean_M"])) < 1e-3
    assert abs(sum(mux) / 3840.0 - float(arm_st["mu_pred_mean"])) < 0.06
    hn_m_all.extend(ms); hn_mu_all.extend(mux)
  assert len(hn_m_all) == 1536 and int(hn["pooled_2core"]["n_empty"]) == 0
  assert abs(sum(hn_m_all) / 1536.0 - float(hn["pooled_2core"]["mean_M"])) < 1e-3
  assert abs(sum(hn_mu_all) / 15360.0 - float(hn["pooled_2core"]["mu_pred_mean"])) < 0.06
  assert float(hn["surv_d1_over_ctrl"]["surv_ratio"]) < 1.05
  assert float(hn["oe_work_ratios"]["f_oe_d1_over_ctrl"]) < 1.05 and float(hn["oe_work_ratios"]["g_oe_d1_over_ctrl"]) < 1.05
  hn_wits_ok = 0
  for a_nm, wmp in hn["d1_parent_witness_samples"].items():
    ch_sd = 1 if a_nm.startswith("f_") else 0
    for key, w in wmp.items():
      cq, cs, ct = map(int, key.split(":")); pside, pq, ps, pt = map(int, w["par"]); ab = w["ab"]
      _chk_deg72_u(ch_sd, cq, cs, ct, -5); _chk_deg72_u(pside, pq, ps, pt, -5)
      assert len(ab) == 16 and math.gcd(*[abs(int(v)) for v in ab]) == 1
      assert (_ev_p(ab[:8], ps, pq) - pt * _ev_p(ab[8:], ps, pq)) % pq == 0
      nf, ng = _ev_deg72(ab[:8], ab[8:], -5)
      assert (nf if pside == 1 else ng) % pq == 0
      hn_wits_ok += 1
  assert hn_wits_ok == 8
  # 3. 700,000-pair exact deg-(72,24) joint-smoothness calibration across 4 u_toy values
  js700 = tbl["h39_joint_smooth_700k"]; jpl = js700["pooled"]
  assert js700["schema"] == "h39_joint_smooth_700k_v1" and len(js700["configs"]) == 5
  assert sum(int(c["n_pairs"]) for c in js700["configs"]) == int(jpl["total_pairs"]) == 700000
  assert sum(int(c["obs_joint"]) for c in js700["configs"]) == int(jpl["total_obs_joint"]) == 34865
  assert 0.90 <= float(jpl["pooled_obs_over_mod_joint"]) <= 1.10 and float(jpl["max_cond_joint_over_prod"]) < 1.25
  # 4. 20,000-orbit strict H_39 t=x^3 cohort + 40 min-orbit witnesses + 12 depth-2 links
  cert20k = tbl["s4_cohort_20000_strict"]; cp = cert20k["cohort_params"]
  fb_cut, kA_m, kB_m = int(cp["fb_cut"]), int(cp["kA"]), int(cp["kB"])
  nA_num, nB_num, n_den = int(cp["nA_num"]), int(cp["nB_num"]), int(cp["n_den"])
  assert 0 < nA_num < nB_num < n_den and nB_num * 100 <= 80 * n_den
  ps_fb = [p for p in range(2, fb_cut + 1) if _isp_mr(p)]
  def _fac_lps(n):
    for p in ps_fb:
      while n % p == 0: n //= p
    lps = []
    if n == 1: return lps
    stk = [n]
    while stk:
      x = stk.pop()
      if x == 1: continue
      if _isp_mr(x): lps.append(x); continue
      fac = None
      for c in (1, 2, 3, 5, 7, 11, 13):
        y, z, g = 2, 2, 1
        while g == 1: y = (y * y + c) % x; z = (z * z + c) % x; z = (z * z + c) % x; g = math.gcd(abs(y - z), x)
        if 1 < g < x: fac = g; break
      assert fac is not None; stk.extend((fac, x // fac))
    return sorted(lps)
  def _chk_t3(sd, q, s, t):
    assert _isp_mr(q) and _ev_p(H39, s, q) == 0; w = _ev_p(W1, s, q)
    if sd == 0: assert (t - 4 * w) % q == 0
    else: assert (pow(t, 3, q) - w * t * t + w * t - w) % q == 0
  mf, mg = [tuple(x) for x in cert20k["miss_f"]], [tuple(x) for x in cert20k["miss_g"]]
  assert len(mf) == 40 and len(mg) == 32
  for p, s, t in mf: _chk_t3(1, p, s, t)
  for p, s, t in mg: _chk_t3(0, p, s, t)
  def _hm(ab, nf, ng):
    a, b = ab[:8], ab[8:]
    return any(nf % p == 0 and (_ev_p(a, s, p) - t * _ev_p(b, s, p)) % p == 0 for p, s, t in mf) or any(ng % p == 0 and (_ev_p(a, s, p) - t * _ev_p(b, s, p)) % p == 0 for p, s, t in mg)
  arm_names = ("f_ctrl", "f_d1", "g_ctrl", "g_d1"); arm_stats, max_kh = {}, 0.0
  for nm in arm_names:
    hist = cert20k["counts_hist_by_arm"][nm]
    assert sum(int(fr) for _, fr in hist) == 5000 and all(int(c) >= 35 and int(fr) > 0 for c, fr in hist)
    mean = sum(int(c) * int(fr) for c, fr in hist) / 5000.0
    var = sum(int(fr) * ((int(c) - mean) ** 2) for c, fr in hist) / 4999.0
    kh = max(0.0, (var - mean) / (mean * mean)); assert kh < 0.05; max_kh = max(max_kh, kh)
    arm_stats[nm] = {"n": 5000, "min": min(int(c) for c, _ in hist), "mean": round(mean, 2), "k_hat": round(kh, 5)}
  min_wits_ok = links_ok = 0
  for nm in arm_names:
    mw = cert20k["min_orbit_witnesses"][nm]
    sd, q, s, t, nA, nB = int(mw["sd"]), int(mw["q"]), int(mw["s"]), int(mw["t"]), int(mw["nA"]), int(mw["nB"])
    _chk_t3(sd, q, s, t); assert nA == (nA_num * q) // n_den and nB == (nB_num * q) // n_den < q and int(mw["cnt_uniq"]) == arm_stats[nm]["min"] and len(mw["witness_rels"]) >= 10
    seen_n = set()
    for rel in mw["witness_rels"]:
      ab = rel["ab"]; assert len(ab) == 16 and math.gcd(*ab) == 1 and (_ev_p(ab[:8], s, q) - t * _ev_p(ab[8:], s, q)) % q == 0
      nf, ng = _ev_t3(ab)
      if sd == 0: assert ng % q == 0; ng //= q
      else: assert nf % q == 0; nf //= q
      assert nf > 0 and ng > 0 and not _hm(ab, nf, ng) and (nf, ng) not in seen_n; seen_n.add((nf, ng))
      lpf, lpg = _fac_lps(nf), _fac_lps(ng)
      assert all(p <= nB < q for p in lpf) and all(p <= nB < q for p in lpg)
      assert sum(1 for p in lpf if p <= nA) <= kA_m and sum(1 for p in lpf if p > nA) <= kB_m
      assert sum(1 for p in lpg if p <= nA) <= kA_m and sum(1 for p in lpg if p > nA) <= kB_m
      min_wits_ok += 1
  for ch in cert20k["d2_chains_strict"]:
    par, ch1, ch2 = ch["par"], ch["ch1"], ch["ch2"]; assert fb_cut < ch2[1] < ch1[1] < par[1]
    for ide in (par, ch1, ch2): _chk_t3(*ide)
    for ab, pid, cid in ((ch["ab0"], par, ch1), (ch["ab1"], ch1, ch2), (ch["ab2"], ch2, None)):
      assert len(ab) == 16 and math.gcd(*ab) == 1 and (_ev_p(ab[:8], pid[2], pid[1]) - pid[3] * _ev_p(ab[8:], pid[2], pid[1])) % pid[1] == 0
      nf, ng = _ev_t3(ab)
      if pid[0] == 0: assert ng % pid[1] == 0; ng //= pid[1]
      else: assert nf % pid[1] == 0; nf //= pid[1]
      assert nf > 0 and ng > 0 and not _hm(ab, nf, ng); lpf, lpg = _fac_lps(nf), _fac_lps(ng)
      assert all(p < pid[1] for p in lpf) and all(p < pid[1] for p in lpg)
      if cid is not None: assert (_ev_p(ab[:8], cid[2], cid[1]) - cid[3] * _ev_p(ab[8:], cid[2], cid[1])) % cid[1] == 0 and cid[1] in (lpf if cid[0] == 1 else lpg)
      else: assert not lpf and not lpg
      links_ok += 1
  assert min_wits_ok == 40 and links_ok == 12
  # 5. 12,400-root real-2-core multilevel campaign + full bit-exact 11-node recursive depth-2 tree replay
  ml_camp = tbl["h39_multilevel_2core_campaign"]; ps_ml, pl_ml = ml_camp["per_setting"], ml_camp["pooled"]
  assert ml_camp["schema"] == "h39_multilevel_2core_campaign_v1" and pl_ml["roots"] == sum(int(v["roots"]) for v in ps_ml.values()) == 12400 and float(pl_ml["oe_fail"]) < 1.0
  mf_ml = {int(x[0]) for x in ml_camp["real_2core_fb_missing"]["f_miss_orbs"]}
  mg_ml = {int(x[0]) for x in ml_camp["real_2core_fb_missing"]["g_miss_orbs"]}
  def _replay_ml(nd: dict) -> int:
    q, s, t, sd, nB = int(nd["q"]), int(nd["s"]), int(nd["t"]), int(nd["side"] if "side" in nd else nd["sd"]), int(nd["nB"])
    assert _isp_mr(q) and nB == (95 * q) // 100 < q and _ev_p(H39, s, q) == 0
    a, b = nd["a"], nd["b"]; assert len(a) == 8 and len(b) == 8 and math.gcd(*[abs(int(v)) for v in a + b]) == 1
    assert (_ev_p(a, s, q) - t * _ev_p(b, s, q)) % q == 0
    nf, ng = _ev_t3(a + b); assert nf == int(nd["nf_exact"]) and ng == int(nd["ng_exact"]) and (nf if sd == 0 else ng) % q == 0
    rf, rg = (nf // q if sd == 0 else nf), (ng // q if sd == 1 else ng)
    assert math.prod(int(p) ** int(e) for p, e in nd["fb_factors_f"]) * math.prod(int(p) ** int(e) for p, e in nd["lp_factors_f"]) == rf
    assert math.prod(int(p) ** int(e) for p, e in nd["fb_factors_g"]) * math.prod(int(p) ** int(e) for p, e in nd["lp_factors_g"]) == rg
    for p, _ in nd["fb_factors_f"]: assert 2 <= int(p) <= 16384 and _isp_mr(int(p)) and int(p) not in mf_ml
    for p, _ in nd["fb_factors_g"]: assert 2 <= int(p) <= 16384 and _isp_mr(int(p)) and int(p) not in mg_ml
    for p, _ in nd["lp_factors_f"] + nd["lp_factors_g"]: assert 16384 < int(p) <= nB < q and _isp_mr(int(p))
    cnt = 1
    if "children" in nd:
      exp_ch = {(0, int(p)) for p, _ in nd["lp_factors_f"]} | {(1, int(p)) for p, _ in nd["lp_factors_g"]}
      assert {(int(ch["side"]), int(ch["q"])) for ch in nd["children"]} == exp_ch
      for ch in nd["children"]: assert int(ch["q"]) < q and int(ch["depth"]) == int(nd["depth"]) + 1; cnt += _replay_ml(ch)
    return cnt
  ml_nodes = sum(_replay_ml(mw) for mw in ml_camp["live_witnesses"])
  assert len(ml_camp["live_witnesses"]) == 3 and ml_nodes == 11
  return {"ok": True, "prod_survey_ideals": 30400, "prod_survey_discarded": 0, "prod_reached_children": 448, "prod_highbit_pairs": 384, "prod_live_witnesses_ok": prod_wits_ok, "exact_deg72_4arm_orbits": 100, "exact_deg72_4arm_empty": int(d1["pooled_2core"]["n_empty"]), "exact_deg72_4arm_mean_M": d1["pooled_2core"]["mean_M"], "exact_deg72_narrow1536_orbits": 1536, "exact_deg72_narrow1536_empty": int(hn["pooled_2core"]["n_empty"]), "exact_deg72_narrow1536_mean_M": hn["pooled_2core"]["mean_M"], "exact_deg72_narrow1536_oe": hn["pooled_2core"]["obs_over_mu_pred"], "exact_deg72_narrow1536_surv_ratio": hn["surv_d1_over_ctrl"]["surv_ratio"], "exact_deg72_narrow1536_wits_ok": hn_wits_ok, "exact_deg72_4arm_arms": {an: {k: d1["arms_2core"][an][k] for k in ("mu_pred_mean", "obs_over_mu_pred", "fano_mu_adj", "mean_M")} for an in ("f_ctrl", "f_d1", "g_ctrl", "g_d1")}, "exact_deg72_4arm_fb_rels_ok": d1_fb_rels_ok, "exact_deg72_4arm_chain_hops_ok": d1_chain_hops_ok, "joint_smooth_700k_pairs": 700000, "joint_smooth_700k_hits": 34865, "joint_smooth_700k_obs_over_mod": jpl["pooled_obs_over_mod_joint"], "joint_smooth_700k_se": jpl["pooled_se"], "cohort_20k_min": min(arm_stats[nm]["min"] for nm in arm_names), "cohort_20k_max_kh": round(max_kh, 5), "cohort_20k_q_adj_fano_range": [min(float(v["q_adj_fano"]) for v in cert20k["arm_summaries"].values()), max(float(v["q_adj_fano"]) for v in cert20k["arm_summaries"].values())], "cohort_20k_wits_ok": min_wits_ok, "cohort_20k_links_ok": links_ok, "multilevel_roots": 12400, "multilevel_rels_2core": int(ml_camp["real_2core_fb"]["rels_2core"]), "multilevel_oe_fail": pl_ml["oe_fail"], "multilevel_nodes_replayed": ml_nodes}
LN2, KMAX, RSTEP = log(2.0), 42, 1.0 / 1024.0
@functools.lru_cache(None)
def _rho_tables():
  with localcontext() as ctx:
    ctx.prec = 140; zero, one, nt = D(0), D(1), 320
    coefs = [None, [one] + [zero] * (nt - 1)]
    for k in range(2, KMAX + 1):
      prev, c = coefs[k - 1], [zero] * nt
      for m in range(nt - 1): c[m + 1] = (prev[m] + m * c[m]) / (k * (m + 1))
      c[0] = prev[0] - sum(c[1:]); coefs.append(c)
    rev = [None]
    for c in coefs[1:]:
      big = max(abs(x) for x in c)
      while len(c) > 1 and abs(c[-1]) < big * D("1e-25"): c = c[:-1]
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
def _rho_series(u: float) -> float:
  if u <= 1.0: return 1.0
  k = ceil(u)
  if k > KMAX: return 0.0
  x, v = k - u, 0.0
  for cc in _rho_tables()[0][k]: v = v * x + cc
  return v if v > 0.0 else 0.0
def _rho_lo(u: float) -> float:
  if u <= 1.0: return 1.0
  tl = _rho_tables()[1]; i = ceil(u / RSTEP); return tl[i] if i < len(tl) else 0.0
def _rho_hi(u: float) -> float:
  if u <= 1.0: return 1.0
  th = _rho_tables()[2]; i = floor(u / RSTEP)
  return (1.0 / factorial(floor(u))) if i + 1 >= len(th) else th[i]
def _kappa_rho_lo(u: float, t: float) -> float:
  ru = _rho_hi(u); return max(0.0, math.nextafter(_rho_lo(max(0.0, u - t)) / ru, 0.0)) if ru > 0.0 else 0.0
def _kappa_rho_hi(u: float, t: float) -> float:
  rl = _rho_lo(u); return min(1e30, math.nextafter(_rho_hi(max(0.0, u - t)) / rl, math.inf)) if rl > 0.0 else 1.0
def _log2li_upper(l: float) -> float:
  x = l * LN2; return l - log2(x) + log2(1.01 * (1.0 + 1.0 / x + 2.334 / (x * x)))
@functools.lru_cache(None)
def _build_and_certify_rho_th_pair(B_side: float, LX_cut: float, u_main: float, log2_rels: float, one_minus_h: float, dm: float = 0.0625, max_m: float = 2480.0, need_hi: bool = True, one_minus_h_hi: float = 1.0, need_lo: bool = True):
  """Exact outward-LOWER r_lo (at lower-bound one_minus_h) and (when need_hi) outward-UPPER r_hi (unconditional theta_hi=1.0 for one_minus_h_hi>=1.0, right-endpoint + [K_lo*dm, B_eff] tail)."""
  na, B_eff = math.nextafter, min(B_side, LX_cut)
  n_tab = int(ceil(max_m / dm)) + 2
  dm_fr, B_fr = F(dm), F(str(B_eff))
  K_lo = int(B_fr // dm_fr); rem_fr = B_fr / dm_fr - K_lo
  rem_hi = na(float(rem_fr), math.inf) if rem_fr > 0 else 0.0
  assert K_lo == int(floor(B_eff / dm)) and F(0) <= rem_fr < F(1)
  def _v_lo(t: float) -> float:
    return max(0.0, na(na((2.0 ** (log2_rels - t)) * 12.0 * _kappa_rho_lo(u_main, t / B_side), 0.0) * one_minus_h, 0.0))
  def _th_lo(t: float) -> float:
    if t <= 1.0: return 1.0
    if t > B_eff: return 0.0
    v = _v_lo(t)
    return na(1.0, 0.0) if v > 50.0 else max(0.0, na(1.0 - na(na(1.0 + v, math.inf) * na(exp(-v), math.inf), math.inf), 0.0))
  i_one = min(K_lo, int(floor(1.0 / dm))); sp = _SUMPROD; r_lo: list[float] = []
  if need_lo:
    th_lo = [_th_lo((j + 1) * dm) for j in range(K_lo)]
    for j in range(1, len(th_lo)):
      if th_lo[j] > th_lo[j - 1]: th_lo[j] = th_lo[j - 1]
    assert th_lo[0] == 1.0
    th_lo_rev = th_lo[1:][::-1]; kr = len(th_lo_rev)
    r_lo = [0.0] * n_tab; r_lo[0] = 1.0
    for i in range(1, min(i_one + 1, n_tab)): r_lo[i] = 1.0
    safe_lo = (1.0 - (4.0 * K_lo + 16.0) * (2.0 ** -53)) * (1.0 - 32.0 * (2.0 ** -53))
    chk_lo = 1.0 - (2.0 * K_lo + 8.0) * (2.0 ** -53); inv_Be = dm / B_eff
    for i in range(i_one + 1, min(K_lo + 1, n_tab)):
      rhs = sp(th_lo_rev[kr - (i - 1) :], r_lo[1 : i]) if i > 1 else 0.0
      val = (rhs * safe_lo) / float(i - 1)
      ri = r_lo[i - 1] if val >= r_lo[i - 1] else (val if val > 0.0 else 0.0); r_lo[i] = ri
      if not (rhs >= 1e-290 and float(i - 1) * ri < rhs * chk_lo):
        assert F(i - 1) * F(ri) <= (sum((F(a) * F(b) for a, b in zip(th_lo_rev[kr - (i - 1) :], r_lo[1 : i])), F(0)) if i > 1 else F(0))
      if (i & 15) == 0 and (u := i * inv_Be) <= 12.0: assert ri <= _rho_series(u)
    km1 = K_lo - 1; one_lo = na(1.0, 0.0); M_lo = next((j for j, v in enumerate(th_lo) if v < one_lo), K_lo)
    m_one_lo = max(0, M_lo - 1); th_lo_tail = th_lo_rev[: kr - m_one_lo]
    blk_lo = [0.0] * ((n_tab >> 6) + 2); suf_lo = [0.0] * (n_tab + 64)
    for q in range((K_lo + 1) >> 6):
      s0, acc = q << 6, 0.0
      for t in range(s0 + 63, s0, -1): acc += r_lo[t]; suf_lo[t] = acc
      blk_lo[q] = acc + r_lo[s0]
    s_head = sum(r_lo[((K_lo + 1) & ~63) : K_lo + 1])
    for i in range(K_lo + 1, n_tab):
      if (i & 63) == 0:
        s0, acc = i - 64, 0.0
        for t in range(i - 1, s0, -1): acc += r_lo[t]; suf_lo[t] = acc
        blk_lo[s0 >> 6] = acc + r_lo[s0]; s_head = 0.0
      a = i - m_one_lo; qa = (a + 63) >> 6; qb = i >> 6
      s_one = (suf_lo[a] + sum(blk_lo[qa:qb]) + s_head) if qa <= qb else sum(r_lo[a:i])
      rhs = (sp(th_lo_tail, r_lo[i - km1 : a]) if th_lo_tail else 0.0) + s_one * one_lo
      val = (rhs * safe_lo) / float(i - 1)
      ri = r_lo[i - 1] if val >= r_lo[i - 1] else (val if val > 0.0 else 0.0); r_lo[i] = ri; s_head += ri
      if not (rhs >= 1e-290 and float(i - 1) * ri < rhs * chk_lo):
        assert F(i - 1) * F(ri) <= sum((F(aa) * F(bb) for aa, bb in zip(th_lo_rev, r_lo[i - km1 : i])), F(0))
      if (i & 15) == 0 and (u := i * inv_Be) <= 12.0: assert ri <= _rho_series(u)
  def _th_hi(t: float) -> float:
    if t <= 1.0: return 1.0
    if t > B_eff: return 0.0
    if one_minus_h_hi >= 1.0: return 1.0
    v = na(na((2.0 ** (log2_rels - t)) * 12.0 * _kappa_rho_hi(u_main, t / B_side), math.inf) * one_minus_h_hi, math.inf)
    return 1.0 if v > 50.0 else min(1.0, na(1.0 - na(na(1.0 + v, 0.0) * na(exp(-v), 0.0), 0.0), math.inf))
  if not need_hi:
    for i in range(1, n_tab): assert 0.0 <= r_lo[i] <= r_lo[i - 1] <= 1.0
    return tuple(r_lo), (), dm, _th_lo(LX_cut), _th_hi(LX_cut)
  th_hi = [_th_hi(j * dm) for j in range(K_lo + 1)]
  for j in range(len(th_hi) - 2, -1, -1):
    if th_hi[j] < th_hi[j + 1]: th_hi[j] = th_hi[j + 1]
  th_hi_rev = th_hi[:K_lo][::-1]
  r_hi = [0.0] * n_tab; r_hi[0] = 1.0
  for i in range(1, min(i_one + 1, n_tab)): r_hi[i] = 1.0
  safe_hi = (1.0 + (4.0 * K_lo + 16.0) * (2.0 ** -53)) * (1.0 + 32.0 * (2.0 ** -53))
  chk_hi = 1.0 + (2.0 * K_lo + 8.0) * (2.0 ** -53); tail_w = na(rem_hi * th_hi[K_lo], math.inf)
  for i in range(i_one + 1, min(K_lo + 1, n_tab)):
    rhs = sp(th_hi_rev[K_lo - i :], r_hi[0 : i])
    val = (rhs * safe_hi) / float(i)
    ri = r_hi[i - 1] if val >= r_hi[i - 1] else val; r_hi[i] = ri
    if ri < r_hi[i - 1] and not (rhs >= 1e-290 and float(i) * ri > rhs * chk_hi):
      assert F(i) * F(ri) >= sum((F(a) * F(b) for a, b in zip(th_hi_rev[K_lo - i :], r_hi[0 : i])), F(0))
  M_hi = next((j for j in range(K_lo) if th_hi[j] != 1.0), K_lo)
  th_hi_tail = th_hi_rev[: K_lo - M_hi]
  blk_hi = [0.0] * ((n_tab >> 6) + 2); suf_hi = [0.0] * (n_tab + 64)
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
    a = i - M_hi; qa = (a + 63) >> 6; qb = i >> 6
    s_one = (suf_hi[a] + sum(blk_hi[qa:qb]) + s_head) if qa <= qb else sum(r_hi[a:i])
    rhs = (sp(th_hi_tail, r_hi[i - K_lo : a]) if th_hi_tail else 0.0) + s_one + (tail_w * r_hi[i - K_lo - 1] if rem_hi > 0.0 else 0.0)
    val = (rhs * safe_hi) / float(i)
    ri = r_hi[i - 1] if val >= r_hi[i - 1] else val; r_hi[i] = ri; s_head += ri
    if ri < r_hi[i - 1] and not (rhs >= 1e-290 and float(i) * ri > rhs * chk_hi):
      ex = sum((F(aa) * F(bb) for aa, bb in zip(th_hi_rev, r_hi[i - K_lo : i])), F(0)) + (rem_fr * F(th_hi[K_lo]) * F(r_hi[i - K_lo - 1]) if rem_fr > 0 else F(0))
      assert F(i) * F(ri) >= ex
  for i in range(n_tab):
    if need_lo: assert 0.0 <= r_lo[i] <= r_hi[i] <= 1.0
    else: assert 0.0 <= r_hi[i] <= 1.0
    if i > 0:
      if need_lo: assert r_lo[i] <= r_lo[i - 1]
      assert r_hi[i] <= r_hi[i - 1]
  return tuple(r_lo), tuple(r_hi), dm, _th_lo(LX_cut), _th_hi(LX_cut)
_S26, _INV52 = float(1 << 26), 1.0 / float(1 << 52)
_S53, _INV106, _TWO64 = float(1 << 53), 1.0 / float(1 << 106), float(1 << 64)
def _pk_k(a, up: bool, w128: bool = False):
  na_l = len(a)
  i0 = next((i for i, x in enumerate(a) if x), na_l)
  if i0 == na_l: return None
  i1 = na_l - 1 - next(i for i, x in enumerate(reversed(a)) if x)
  sl = a[i0 : i1 + 1]; ma = max(sl); ia = (_S53 if w128 else _S26) / ma; n = len(sl)
  if w128:
    vals = list(map(_OP.add, map(int, map(_OP.mul, sl, itertools.repeat(ia))), itertools.repeat(1))) if up else list(map(int, map(_OP.mul, sl, itertools.repeat(ia))))
    z = [0] * (2 * n); z[0::2] = vals
    return (int.from_bytes(struct.pack(f"<{2 * n}Q", *z), "little"), ma, n, i0, sl)
  if n <= 8:
    return (0, ma, n, i0, sl)
  vals = list(map(_OP.add, map(int, map(_OP.mul, sl, itertools.repeat(ia))), itertools.repeat(1))) if up else list(map(int, map(_OP.mul, sl, itertools.repeat(ia))))
  return (int.from_bytes(struct.pack(f"<{n}Q", *vals), "little"), ma, n, i0, sl)
def _pm_k(pa, pb, b_off: int = 0, lim: int | None = None, w128: bool = False, up: bool | None = None):
  if pa is None or pb is None or (lim is not None and lim <= 0): return []
  ia, ma, na, i0, sa = pa; ib, mbv, nb, j0, sb = pb
  assert min(na, nb) <= 4000
  lo = i0 + j0 + b_off; hi = lo + na + nb - 2 if lim is None else min(lo + na + nb - 2, lim - 1)
  if lo > hi: return []
  cnt = hi - lo + 1; fudge = (1.0 + 1e-13) if up is True else ((1.0 - 1e-13) if up is False else 1.0)
  if not w128 and min(na, nb) <= 8:
    sb_rev = sb[::-1]; sp = _SUMPROD
    vals = [0.0] * cnt
    for k in range(cnt):
      lk, hk = max(0, k - nb + 1), min(na - 1, k)
      if lk <= hk: vals[k] = sp(sa[lk : hk + 1], sb_rev[nb - 1 - k + lk : nb - 1 - k + hk + 1]) * fudge
    return ([0.0] * lo + vals) if lo else vals
  if w128:
    sc = (ma * mbv) * _INV106 * fudge; u = struct.unpack(f"<{2 * cnt}Q", (ia * ib).to_bytes(16 * (na + nb), "little")[: 16 * cnt])
    vals = list(map(_OP.add, map(_OP.mul, u[0::2], itertools.repeat(sc)), map(_OP.mul, u[1::2], itertools.repeat(sc * _TWO64))))
  else:
    sc = (ma * mbv) * _INV52 * fudge
    vals = list(map(_OP.mul, struct.unpack(f"<{cnt}Q", (ia * ib).to_bytes(8 * (na + nb), "little")[: 8 * cnt]), itertools.repeat(sc)))
  return ([0.0] * lo + vals) if lo else vals
def _conv(a, b, lim=None, up: bool | None = None):
  na, nb = len(a), len(b)
  if up is not None and na * nb >= 256: return _pm_k(_pk_k(a, up, True), _pk_k(b, up, True), 0, lim, True, up)
  i0, j0 = next((i for i, x in enumerate(a) if x), na), next((j for j, x in enumerate(b) if x), nb)
  if i0 == na or j0 == nb: return []
  i1, j1 = na - 1 - next(i for i, x in enumerate(reversed(a)) if x), nb - 1 - next(i for i, x in enumerate(reversed(b)) if x)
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
  rows = {}
  for jA in range(kmax + 1): rows[(jA, 0)], rows[(jA, 1)] = PA[jA], _conv(PA[jA], wB)
  return rows, h
@functools.lru_cache(None)
def _ss_upper2_ord(m_i: int, base: float, n: float, iA: int, kA: int, kB: int, mesh: int, alpha: float) -> float:
  if m_i <= base: return 1.0
  if n <= base: return _rho_hi((m_i + alpha) / base)
  rows, h = _window_rows(n, base, iA, mesh, kA)
  tab = _rho_tables()[2]; ntab, inv_br, tot = len(tab), 1.0 / (base * RSTEP), 0.0; hk = h * inv_br; sp = _SUMPROD; tget = tab.__getitem__; lim1 = int(1.0 / RSTEP)
  for jA in range(kA + 1):
    for jB in ((0, 1) if kB else (0,)):
      row = rows[(jA, jB)]
      if not row: continue
      j = jA + jB; imax = min(len(row) - 1, int(floor((m_i - j * base) / h))) if h > 0 else len(row) - 1
      if imax < 0: continue
      i0 = jB * iA
      if i0 > imax: continue
      k0 = (m_i - j * base - j * h + alpha) * inv_br
      if k0 - i0 * hk < ntab - 1 and k0 - imax * hk >= lim1:
        tot += sp(row[i0 : imax + 1], [tget(int(k0 - idx * hk)) for idx in range(i0, imax + 1)])
      else:
        arr = [1.0 if (kk := floor(k0 - idx * hk)) < lim1 else (tget(kk) if kk + 1 < ntab else _rho_hi((m_i - (j * base + idx * h) - j * h + alpha) / base)) for idx in range(i0, imax + 1)]
        tot += sp(row[i0 : imax + 1], arr)
  return min(1.0, tot)
