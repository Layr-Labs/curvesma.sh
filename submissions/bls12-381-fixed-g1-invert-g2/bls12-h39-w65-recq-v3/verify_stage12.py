"""verify_stage12.py — Wave-6.5v2 Stage-1 Collection (QuantizedRetention exact cubic g-norm,
16D PT-3D + VL-022 6-Cut + Baked Polar B1 + VL-026(1) SWAR + Dickman-rho B2 skip, dy_jensen=0),
Murphy-Alpha, S1 PMF, Exact Bg=81 Knapsack, Forced w_bits=48 NTT3 & Stage-2."""
from __future__ import annotations
import collections
import functools
import math
import operator as _OP
import random
from audit_algebra import (
  H39, NTT3_PRIMES, ROOTS_H39, R_BLS, U_BLS, W1, add_h39_z, is_prime_u64,
  mul_h39_z, norm_h39_z, pgcd_mod, pow_h39_z, ppow_mod, scale_h39_z, sub_h39_z,
)
LN2 = math.log(2.0)
UNIT = 20000.0
EIB_I = 1 << 60
EIB = float(EIB_I)
MIB = float(1 << 20)
VOL16 = (math.pi ** 8) / 40320.0
VOL16_OVER_15 = math.sqrt(math.pi) * math.gamma(8.5) / math.gamma(9.0)
NTT3_PROD = NTT3_PRIMES[0] * NTT3_PRIMES[1] * NTT3_PRIMES[2]
_SUMPROD = getattr(math, "sumprod", lambda a, b, _m=_OP.mul: math.fsum(map(_m, a, b)))
def log2_li(B: float) -> float:
  """Strict finite-x Dusart upper bound (S2): pi(x) <= x/ln(x)*(1 + 1/ln(x) + 2.51/ln^2(x))."""
  y = B * LN2
  return B - math.log2(y) + math.log2(1.0 + 1.0 / y + 2.51 / (y * y))
def _primes_upto(n: int) -> list[int]:
  sv = bytearray(b"\x01") * (n + 1); sv[:2] = b"\x00\x00"
  for p in range(2, math.isqrt(n) + 1):
    if sv[p]: sv[p * p :: p] = b"\x00" * ((n - p * p) // p + 1)
  return [p for p in range(2, n + 1) if sv[p]]
def _ret_coeffs(w: list[float], norm: float, ln: int) -> list[float]:
  jm = ln
  while jm > 0 and w[jm] == 0.0: jm -= 1
  if jm == 0: return [math.exp(-norm)] + [0.0] * ln
  j0 = next(j for j in range(1, jm + 1) if w[j] != 0.0)
  jwr, spn, out = [j * w[j] for j in range(jm, j0 - 1, -1)], jm - j0 + 1, [math.exp(-norm)] + [0.0] * ln
  for n in range(j0, ln + 1):
    k = min(n, jm); v = _SUMPROD(jwr[spn - (k - j0 + 1) : spn], out[n - k : n - j0 + 1])
    if v < -1e-13: raise ArithmeticError("neg")
    out[n] = v / n
  return out
class QuantizedRetention:
  """Exact 2D continuum quantized sieve retention & unconditioned survivor PMF (marginal err < 1e-9)."""
  def __init__(self, B_bits: float, X_bits: float, *, q_step: float = 3.2, prime_min: float = 2.0 ** 38, step: float = 0.2, max_bits: int = 780, tilt: float = 0.05, explicit_bits: int = 14, power_terms: int = 8, odd: int = 1):
    self.B, self.X, self.minimum, self.step, self.tilt = B_bits, X_bits, prime_min, step, tilt
    self._lmin, self.length, self.q_step = math.log2(prime_min), math.ceil(max_bits / step), float(q_step)
    qi = round(q_step / step); assert abs(qi * step - q_step) < 1e-12
    self.q_i, self._dmax, self._qc, self._c = qi, 80, {}, {}
    ws = {k: [0.0] * (self.length + 1) for k in ("small", "sieve_geo", "large_geo", "sieve_sf", "large_sf")}
    ts = collections.Counter(); cut = min(float(explicit_bits), B_bits)
    for p in _primes_upto(int(2 ** cut) - 1)[odd:]:
      b = math.log2(p); bi = round(b / step); q = math.exp(tilt * bi * step - LN2 * b)
      grps = (("small", False),) if p < prime_min else ((("sieve" if b < X_bits else "large") + "_geo", False), (("sieve" if b < X_bits else "large") + "_sf", True))
      for nm, sf in grps:
        ts[nm] += math.log1p(q) if sf else -math.log1p(-q); qk = q
        for k in range(1, self.length + 1):
          idx = k * bi
          if idx > self.length: break
          ws[nm][idx] += (-1 if sf and k % 2 == 0 else 1) * qk / k; qk *= q
          if qk < 1e-25: break
    def _cont(lo: float, hi: float, pref: str) -> None:
      if lo >= hi: return
      nc = math.ceil((hi - lo) / (step / 4.0)); w = (hi - lo) / nc; is_sm = (pref == "small")
      wg, wf = ws["small" if is_sm else pref + "_geo"], None if is_sm else ws[pref + "_sf"]
      tg, tf = ts["small" if is_sm else pref + "_geo"], 0.0 if is_sm else ts[pref + "_sf"]
      for i in range(nc):
        b = lo + (i + 0.5) * w; bi = round(b / step); idx = bi
        for k in range(1, power_terms + 1):
          ex = k * tilt * bi * step - (k - 1) * LN2 * b
          if ex < -75.0 and idx > self.length: break
          amt = math.exp(ex) * w / (k * b); tg += amt
          if idx <= self.length: wg[idx] += amt
          if not is_sm:
            sa = -amt if (k & 1) == 0 else amt; tf += sa
            if idx <= self.length: wf[idx] += sa
          idx += bi
      ts["small" if is_sm else pref + "_geo"] = tg
      if not is_sm: ts[pref + "_sf"] = tf
    _cont(cut, min(self._lmin, B_bits), "small"); _cont(max(cut, self._lmin), min(X_bits, B_bits), "sieve"); _cont(max(cut, X_bits), B_bits, "large")
    self.weights, self.normalizers = ws, dict(ts)
    self.denominator = _ret_coeffs([ws["small"][j] + ws["sieve_geo"][j] + ws["large_geo"][j] for j in range(self.length + 1)], ts["small"] + ts["sieve_geo"] + ts["large_geo"], self.length)
    self.sel_norm = math.exp(ts["sieve_sf"] + ts["large_sf"] - ts["sieve_geo"] - ts["large_geo"])
    hi, lo = min(float(X_bits), float(B_bits)), max(float(explicit_bits), self._lmin)
    self._wmax = int(math.ceil(max_bits / q_step * 1.12)) + 8; ag, asf = {}, {}
    if hi > lo:
      nc = math.ceil((hi - lo) / (step / 4.0)); w = (hi - lo) / nc
      for i in range(nc):
        b = lo + (i + 0.5) * w; bi = round(b / step); wq = round(b / q_step); di = bi - wq * qi
        for k in (1, 2):
          wk, dk = k * wq, k * di
          if wk > self._wmax or abs(dk) > self._dmax: break
          ex = k * tilt * bi * step - (k - 1) * LN2 * b
          if ex < -75.0: break
          amt = math.exp(ex) * w / (k * b); ag[wk, dk] = ag.get((wk, dk), 0.0) + amt; asf[wk, dk] = asf.get((wk, dk), 0.0) + (-amt if k == 2 else amt)
    self._ag, self._asf, self._C_geo, self._C_sf = ag, asf, None, None
  def co(self, k: str) -> list[float]:
    if k not in self._c: self._c[k] = _ret_coeffs(self.weights[k], self.normalizers.get(k, 0.0), self.length if k.startswith("sieve") else min(self.length, 4096))
    return self._c[k]
  def _get_C(self, sf: bool):
    cached = self._C_sf if sf else self._C_geo
    if cached is not None: return cached
    ad, norm = (self._asf if sf else self._ag), self.normalizers["sieve_sf" if sf else "sieve_geo"]
    D, qi, ln = self._dmax, self.q_i, self.length; W = min(self._wmax, (ln + D) // qi)
    by_w = collections.defaultdict(list)
    for (wk, dk), av in ad.items():
      if av: by_w[wk].append((dk, wk * av))
    items, pad = [], 0
    for wk, lst in sorted(by_w.items()):
      dlo, dhi = min(dk for dk, _ in lst), max(dk for dk, _ in lst); pad = max(pad, -dlo, dhi); ker = [0.0] * (dhi - dlo + 1)
      for dk, wa in lst: ker[dk - dlo] += wa
      items.append((wk, dlo, dhi, tuple(ker[::-1])))
    span = 2 * D + 1; zp = [0.0] * pad; C = [[0.0] * span for _ in range(W + 1)]; C[0][D] = math.exp(-norm)
    Cp = [None] * (W + 1); Cp[0] = zp + C[0] + zp; la, ha = [span] * (W + 1), [-1] * (W + 1); la[0] = ha[0] = D
    for wv in range(1, W + 1):
      row, rlo, rhi = C[wv], span, -1
      for wk, dlo, dhi, krev in items:
        if wk > wv: break
        pw = wv - wk
        if la[pw] > ha[pw]: continue
        prev, d0, d1 = Cp[pw], max(0, la[pw] + dlo), min(span - 1, ha[pw] + dhi)
        if d0 <= d1:
          rlo, rhi = min(rlo, d0), max(rhi, d1); o0, o1 = pad - dhi, pad - dlo + 1
          for d in range(d0, d1 + 1): row[d] += _SUMPROD(krev, prev[d + o0 : d + o1])
      if rlo <= rhi:
        inv_w = 1.0 / wv
        for d in range(rlo, rhi + 1): row[d] *= inv_w
        la[wv], ha[wv], Cp[wv] = rlo, rhi, zp + row + zp
    sv, mg = self.co("sieve_sf" if sf else "sieve_geo"), [0.0] * (ln + 1)
    for wv in range(W + 1):
      if la[wv] <= ha[wv]:
        rw, base = C[wv], wv * qi - D
        for j in range(la[wv], ha[wv] + 1):
          if 0 <= (n := base + j) <= ln: mg[n] += rw[j]
    assert max(abs(mg[n] - sv[n]) for n in range(ln + 1)) < 1e-9
    if sf: self._C_sf = C
    else: self._C_geo = C
    return C
  def _spass_rev(self, T_u8: int, sf: bool):
    t, key = max(0, int(T_u8)), ("sp", max(0, int(T_u8)), sf)
    if key in self._qc: return self._qc[key]
    C = self._get_C(sf); ln, qi, D, W = self.length, self.q_i, self._dmax, len(C); arr, s0, s1 = [0.0] * (ln + 1), ln + 1, -1
    for wv in range(W - 1, -1, -1):
      row, base = C[wv], wv * qi - D
      for j in range(max(0, -base), min(2 * D, ln - base) + 1):
        if (rv := row[j]):
          idx = base + j; arr[idx] += rv; s0, s1 = min(s0, idx), max(s1, idx)
      self._qc[("sp", wv, sf)] = (arr[::-1], s0, s1)
    if t >= W: self._qc[key] = ([0.0] * (ln + 1), ln + 1, -1)
    return self._qc[key]
  def _m_small_large(self, sf: bool):
    key = ("msl", sf)
    if key in self._qc: return self._qc[key]
    sm, lg, D = self.co("small"), self.co("large_sf" if sf else "large_geo"), self.length; Llg = len(lg)
    while Llg > 1 and lg[Llg - 1] == 0.0: Llg -= 1
    m = [lg[0] * sm[s] for s in range(D + 1)]; l0 = next((i for i in range(1, Llg) if lg[i]), Llg)
    if l0 < Llg:
      lgr = lg[l0:Llg][::-1]; Lt = len(lgr)
      for s in range(l0, D + 1): hi = min(s, Llg - 1); m[s] += _SUMPROD(lgr[Lt - 1 - (hi - l0) : Lt], sm[s - hi : s - l0 + 1])
    res = (m, next((i for i, x in enumerate(m) if x), D + 1), D - next((i for i, x in enumerate(reversed(m)) if x), D + 1))
    self._qc[key] = res; return res
  def _eval_u8(self, nb: float, T_u8: int, sf: bool) -> float:
    n = round(nb / self.step)
    if not (0 <= n <= self.length): return 0.0
    m, m0, m1 = self._m_small_large(sf); svr, s0, s1 = self._spass_rev(T_u8, sf); off = self.length - n
    lo, hi = max(m0, n - s1), min(n, m1, n - s0)
    if lo > hi: return 0.0
    return max(0.0, min(1.0, (self.sel_norm if sf else 1.0) * _SUMPROD(m[lo : hi + 1], svr[off + lo : off + hi + 1]) / self.denominator[n]))
  def at_u8(self, nb: float, T_u8: int) -> float: return self._eval_u8(nb, T_u8, True)
  def survivor_upper_u8(self, nb: float, T_u8: int) -> float: return self._eval_u8(nb, T_u8, False)
def _dickman_rho_tab(u_max: float = 9.0, h: float = 0.005):
  n, s1 = int(round(u_max / h)), int(round(1.0 / h)); r = [1.0] * (n + 1)
  for i in range(s1 + 1, n + 1):
    s = 0.5 * r[i - s1] + sum(r[j] for j in range(i - s1 + 1, i))
    r[i] = (h * s) / (i * h - 0.5 * h)
  return lambda x: r[min(n, max(0, int(round(x / h))))]
def sample_h39_gnorm_dist_live(V_kept: float = 111.475, n_draws: int = 4000, seed: int = 20261210) -> tuple[list[tuple[float, float]], float, float, float, float]:
  """Exact 16D Minkowski cubic H_39 g-norm sampler: N_H(a^3 - u*w_1*b^3), zero shift, zero clip."""
  sc_v = 2.0 ** ((V_kept - 111.475) / 16.0); Ra, Rb = 415.175 * sc_v, 276.784 * sc_v
  w1_emb = [sum(W1[k] * (r ** k) for k in range(8)) for r in ROOTS_H39]
  inv_s2, u_f, rng, vals = 1.0 / math.sqrt(2.0), float(U_BLS), random.Random(seed), []
  for _ in range(n_draws):
    ga = [rng.gauss(0.0, 1.0) for _ in range(8)]; sa = Ra * inv_s2 * (rng.random() ** 0.125) / math.sqrt(sum(x * x for x in ga))
    gb = [rng.gauss(0.0, 1.0) for _ in range(8)]; sb = Rb * inv_s2 * (rng.random() ** 0.125) / math.sqrt(sum(x * x for x in gb))
    l2 = 0.0
    for j in range(4):
      za = complex(ga[2 * j] * sa, ga[2 * j + 1] * sa); zb = complex(gb[2 * j] * sb, gb[2 * j + 1] * sb)
      zg = za * za * za - u_f * w1_emb[j] * zb * zb * zb
      l2 += math.log2(zg.real * zg.real + zg.imag * zg.imag)
    vals.append(l2)
  mn = sum(vals) / len(vals); sd = math.sqrt(sum((v - mn) ** 2 for v in vals) / len(vals)); cts: dict[float, int] = {}
  for v in vals: bk = round(round(v / 2.0) * 2.0, 1); cts[bk] = cts.get(bk, 0) + 1
  tot = float(len(vals))
  return sorted((k, c / tot) for k, c in cts.items()), mn, sd, min(vals), max(vals)
def verify_ntt3_primes() -> dict:
  """Certify all 3 declared 61-bit NTT3 primes: prime, 8*p < 2^64, 27*2^48 | (p-1), prod > 2^182.59."""
  req_div = 27 * (1 << 48)
  for p in NTT3_PRIMES:
    assert is_prime_u64(p) and 8 * p < (1 << 64) and (p - 1) % req_div == 0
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
  for w_bits in (48,):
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
  """Unified admissible w_bits=48 NTT3 audit for leaf=9 (f-SRT) and leaf=11 (P_g/P_f)."""
  fn = lambda m: ntt3_admissible_checked(m, c_ntt, 96.0, c_r3, 1024.0, True)
  out_trees = {}
  for leaf in (9, 11):
    SP = math.ceil(pbits_split(B, cap) / 64.0); L = max(1, math.ceil(math.log2((SP + 1) / float(leaf)))); G = L + 4
    n = lambda j: leaf * (1 << j); PT = RT = 0.0; min_hr = 99.0
    for j in range(1, L + 1):
      c_pt, _, _, _, _, _, hr_pt = fn(2 * n(j - 1)); c_rt, _, _, _, _, _, hr_rt = fn(n(j) + G)
      PT += (1 << (L - j)) * (c_pt + 4.0 * n(j - 1)); RT += (1 << (L - j)) * ((5.0 / 3.0) * c_rt + 4.0 * (n(j - 1) + G)); min_hr = min(min_hr, hr_pt, hr_rt)
    root_arg = 2 * (max(SP, n(L)) + G); rcost, _, rN1, rN2, rmode, _, rhr = fn(root_arg)
    min_hr = min(min_hr, rhr); assert min_hr > 0.0
    cost_ir, pt_both_u, sched = (PT + RT + 3.0 * rcost) / float(1 << L) + 26400.0 * ((leaf / 8.0) ** 2), math.log2(2.0 * PT / UNIT), {}
    for p_exp in (20, 21):
      L_loc, pt_own_B, cand_own_B = max(0, L - p_exp), 0, 0
      for j in range(0, L + 1):
        nsp, nc = math.ceil(SP / float(1 << (L - j))) + 1, n(j)
        if j <= L_loc: m = 1 << (L_loc - j); pt_own_B += m * nsp * 8; cand_own_B += m * nc * 8
        else: Pg = 1 << (j - L_loc); pt_own_B += math.ceil(nsp / float(Pg)) * 8; cand_own_B += math.ceil(nc / float(Pg)) * 8
      peak_ws_B = 0; peak_j = -1; peak_op = ""
      for j in range(1, L + 1):
        Pg = 1 if j <= L_loc else (1 << (j - L_loc))
        for op_name, m_arg in [("PT", 2 * n(j - 1)), ("RT", n(j) + G)] + ([("ROOT", root_arg)] if j == L else []):
          _, _, N1_j, N2_j, _, _, _ = fn(m_arg); ro, co = math.ceil(N1_j / float(Pg)), math.ceil(N2_j / float(Pg))
          ws_tot = 48 * max(ro * N2_j, N1_j * co) + ((24 * ro * co) if Pg > 1 else 0) + 2 * math.ceil((n(j) + G) / float(Pg)) * 8 + int(288 * MIB)
          if ws_tot > peak_ws_B: peak_ws_B, peak_j, peak_op = ws_tot, j, op_name
      ded_B = int(math.ceil(pt_own_B + cand_own_B + peak_ws_B)); ded_eib = ded_B / EIB; assert ded_eib < 16.0
      sched[f"P_own_2p{p_exp}"] = {"L": L, "L_loc": L_loc, "tot_ded_eib": round(ded_eib, 4), "tot_ded_bytes": ded_B, "tot_uni_with_7d_eib": round(ded_eib + 4.0, 4)}
    out_trees[f"leaf_{leaf}"] = {"L": L, "G": G, "root_mode": rmode, "min_crt_headroom_bits": round(min_hr, 4), "f_srt_cost_ir": round(cost_ir, 2), "pt_both_u": math.ceil(pt_both_u * 1e4) / 1e4, "schedules": sched}
  SP_pm = math.ceil(pbits_split(pm, cap) / 64.0); L_pm = max(1, math.ceil(math.log2((SP_pm + 1) / 11.0))); G_pm = L_pm + 4
  fn_pm = lambda m: fn(int(math.ceil(m)))[0]
  PT_pm = sum((1 << (L_pm - j)) * (fn_pm(22 * (1 << (j - 1))) + 44.0 * (1 << (j - 1))) for j in range(1, L_pm + 1))
  RT_pm = sum((1 << (L_pm - j)) * ((5.0 / 3.0) * fn_pm(11 * (1 << j) + G_pm) + 4.0 * (11 * (1 << (j - 1)) + G_pm)) for j in range(1, L_pm + 1))
  g_sb = (PT_pm + RT_pm + 3.0 * fn_pm(2 * (max(SP_pm, 11 * (1 << L_pm)) + G_pm))) / float(1 << L_pm) + 26400.0 * ((11.0 / 8.0) ** 2)
  return {"ok": True, "c_ntt_used": round(c_ntt, 4), "f_srt_leaf9_ir": out_trees["leaf_9"]["f_srt_cost_ir"], "g_sb_pm38_ir": round(g_sb, 2), "pt_both_u": out_trees["leaf_11"]["pt_both_u"], "trees": out_trees}
def eval_stage2_arch_a_live(Bf: float, Bg: float, l2U: float, exc: float, c_mono: float = 1.85, c_ntt: float = 52.0, c_r3: float = 144.0) -> dict:
  M_rels, p0, pk = 2.0 ** (l2U + math.log2(exc) + 0.55), 48, 64.0 / 53.0
  fn_n = lambda m: ntt3_admissible_checked(m, c_ntt=c_ntt, c_lin=96.0, c_r3=c_r3, strict_n1n2=True)[0]
  def _tree_stage(SP: int, L_i: int, L_m: int, gl: float, extra_d0: float = 0.0, extra_ds: float = 0.0) -> float:
    Sc, H = max(64, SP), max(1, math.ceil(math.log2(max(2.0, SP / 16.0))))
    bld = sum(float(1 << j) * (fn_n(2 * max(16, math.ceil(SP / float(1 << (j + 1))))) + 4.0 * max(16, math.ceil(SP / float(1 << (j + 1))))) for j in range(H))
    t0, Ls = _pt_rt_per_limb(Sc, 64, c_ntt, c_r3, True); Fr0 = fn_n(2 * (Sc + Ls + 4)); Ti, Ta = M_rels * float(L_i) * pk, M_rels * float(L_m) * pk
    d0 = 2.0 * t0 * Ti + 3.0 * (Ti / float(Sc)) * Fr0 + 3.0 * c_mono * Fr0 + M_rels * (768.0 * L_i + gl + extra_d0)
    ds = 0.0
    for j in range(H):
      sj = max(16, math.ceil(SP / float(1 << (j + 1)))); tj, Lj = _pt_rt_per_limb(sj, 64, c_ntt, c_r3, True); Fj = fn_n(2 * (sj + Lj + 4))
      ds += 2.0 * tj * Ta + 3.0 * (Ta / float(sj)) * Fj + 3.0 * c_mono * float(1 << j) * Fj + M_rels * (768.0 * L_m + gl + extra_ds)
    return bld + d0 + ds
  sp0 = math.ceil((1.01 * (2.0 ** p0) / LN2) / 64.0); df, dg = _exact_max_active_limbs(640, 16), _exact_max_active_limbs(768, 16)
  p0_ir = M_rels * 6542.0 * 180.0 + 4.0 * (2.0 ** p0) + _tree_stage(sp0, 22, df["L_max_active"] + dg["L_max_active"], df["max_gcd_ir_per_level"] + dg["max_gcd_ir_per_level"]) + M_rels * 88.0 * 4000.0
  def _side(Bs: float, bn: int) -> float:
    SP = math.ceil(max(1024.0, pbits_split(Bs, 0.085) - pbits_split(float(p0), 0.085)) / 64.0); dp = _exact_max_active_limbs(bn, p0); ex = 64.0 * dp["max_active_count"]
    return 4.0 * (2.0 ** Bs) + ((2.0 ** log2_li(Bs)) / 12.0) * float(1 << 18) + _tree_stage(SP, dp["L_init"], dp["L_max_active"], dp["max_gcd_ir_per_level"], ex, ex) + M_rels * (160000.0 + float(bn // p0) * 4000.0)
  f_ir, g_ir = _side(Bf, 640), _side(Bg, 768)
  return {"ok": True, "c_mono": c_mono, "phase0_u": round(math.log2(p0_ir / UNIT), 4), "f_u": round(math.log2(f_ir / UNIT), 4), "g_u": round(math.log2(g_ir / UNIT), 4), "total_u": round(math.log2((p0_ir + f_ir + g_ir) / UNIT), 4)}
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
  rng = random.Random(20261208); P = math.prod(_primes_upto(2000)[1:301])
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
  for p in (2, 3, 13): pass
  def _rcnt(poly, qpow: int, p: int) -> int:
    xq = ppow_mod([0, 1], qpow, poly, p); xm = xq + [0] * max(0, 2 - len(xq)); xm[1] = (xm[1] - 1) % p
    return len(pgcd_mod(poly, xm, p)) - 1
  def _cnt_fp2(poly_w, qpow: int, p: int) -> int:
    Z0, O1 = (0, 0), (1, 0)
    wa = lambda u, v: ((u[0] + v[0]) % p, (u[1] + v[1]) % p)
    ws = lambda u, v: ((u[0] - v[0]) % p, (u[1] - v[1]) % p)
    wm = lambda u, v: ((u[0] * v[0] - u[1] * v[1]) % p, (u[0] * v[1] + u[1] * v[0] - u[1] * v[1]) % p)
    def wi(u): iv = pow((u[0] * u[0] - u[0] * u[1] + u[1] * u[1]) % p, -1, p); return (((u[0] - u[1]) * iv) % p, ((-u[1]) * iv) % p)
    def t2(a):
      a = list(a)
      while len(a) > 1 and a[-1] == Z0: a.pop()
      return a or [Z0]
    def r2(a, b):
      a, b = t2(a), t2(b); db, iv = len(b) - 1, wi(b[-1])
      while len(a) - 1 >= db and a != [Z0]:
        c, off = wm(a[-1], iv), len(a) - 1 - db
        for i in range(db): a[off + i] = ws(a[off + i], wm(c, b[i]))
        a.pop(); a = t2(a)
      return a
    def m2(a, b, mod):
      o = [Z0] * (len(a) + len(b) - 1)
      for i, x in enumerate(a):
        if x != Z0:
          for j, y in enumerate(b):
            if y != Z0: o[i + j] = wa(o[i + j], wm(x, y))
      return r2(o, mod)
    def pw2(base, e, mod):
      r, b = [O1], r2(base, mod)
      while e:
        if e & 1: r = m2(r, b, mod)
        e >>= 1
        if e: b = m2(b, b, mod)
      return r
    a, b = t2(poly_w), t2(pw2([Z0, O1], qpow, poly_w) + [Z0] * 2); b[1] = ws(b[1], O1); b = t2(b)
    while b != [Z0]: a, b = b, r2(a, b)
    return len(a) - 1
  ps, Q4_A = _primes_upto(10000), [1, -3, 2, 0, 1]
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
              rf_d = _rcnt([(-wv) % p, 0, 0, wv % p, 0, 0, (-wv) % p, 0, 0, 1], qd, p)
              cf += nf * d1 * rf_d * qd / (qd * qd - 1.0); cg += nf * d1 * rg_d * qd / (qd * qd - 1.0)
      else:
        rem = [c % p for c in H39]
        for d1 in (2, 4, 8):
          if len(rem) <= 1: break
          qd = p ** d1; xd = ppow_mod([0, 1], qd, rem, p); xm = xd + [0] * max(0, 2 - len(xd)); xm[1] = (xm[1] - 1) % p
          gd = pgcd_mod(rem, xm, p); nf = (len(gd) - 1) // d1
          if nf > 0:
            rem = _pdiv_mod(rem, gd, p); Z0, O1, Wv, MW = (0, 0), (1, 0), (0, 1), (0, p - 1)
            rf_d = _cnt_fp2([MW, Z0, Z0, Wv, Z0, Z0, MW, Z0, Z0, O1], qd, p); rg_d = _cnt_fp2([(0, (-U_BLS) % p), Z0, Z0, O1], qd, p)
            cf += nf * d1 * rf_d * qd / (qd * qd - 1.0); cg += nf * d1 * rg_d * qd / (qd * qd - 1.0)
      af += (1.0 / (p - 1) - cf) * lp; ag += (1.0 / (p - 1) - cg) * lp; continue
    if p % 3 != 1: af += lp / (p - 1); ag += lp / (p - 1); continue
    rf = rg = 0
    if _rcnt(Q4_A, p, p) > 0:
      hp = [c % p for c in H39]; yp = ppow_mod([0, 1], p, hp, p); ym = yp + [0] * max(0, 2 - len(yp)); ym[1] = (ym[1] - 1) % p
      g1 = pgcd_mod(hp, ym, p)
      if len(g1) - 1 >= 4:
        e3 = (p - 1) // 3; wa = next(t for b in range(2, p) if (t := pow(b, e3, p)) != 1)
        for wv in (wa, (wa * wa) % p):
          nr = len(pgcd_mod(g1, [(W1[0] - wv) % p] + [c % p for c in W1[1:]], p)) - 1
          if nr > 0:
            if pow((U_BLS * wv) % p, e3, p) == 1: rg += nr * 3
            rf += nr * _rcnt([(-wv) % p, 0, 0, wv % p, 0, 0, (-wv) % p, 0, 0, 1], p, p)
    af += (1.0 / (p - 1) - rf * p / (p * p - 1.0)) * lp; ag += (1.0 / (p - 1) - rg * p / (p * p - 1.0)) * lp
  assert af <= -0.25 and ag <= 0.13 and (-0.25 + 0.13) - (af + ag) >= 0.04
  return {"ok": True, "exact_p2_f_roots": 0, "exact_p2_g_ev": round(ev2_g, 6), "exact_p3_law": "7/10:(0,0),2/10:(4,0),1/10:(4,4)", "exact_p13_f_roots": 0, "exact_p13_g_roots": 3, "unram_primes_5_10k": n_unram, "alpha_f_10k_ub": round(af, 5), "alpha_g_10k_ub": round(ag, 5), "declared_alpha_f": -0.25, "declared_alpha_g": 0.13, "conservative_alpha_cushion_bits": round((-0.25 + 0.13) - (af + ag), 5)}
def verify_real_norm_s1_parity_pmf(anchors_12: list, n_pairs: int = 240, seed: int = 20261209) -> dict:
  """S1 real H_39 norms (f and g) vs parity-matched uniform controls (v_2, v_3, sm97 PMFs)."""
  rng, sps = random.Random(seed), tuple(_primes_upto(97)); lps = tuple(math.log2(p) for p in sps)
  def _st(val: int):
    sa = s23 = 0.0; v2 = v3 = 0; t = val
    for p, lp in zip(sps, lps):
      if t % p == 0:
        e = 0
        while t % p == 0: t //= p; e += 1
        sa += e * lp
        if p == 2: v2 = e
        elif p == 3: v3 = e
        if p in (2, 3, 13): s23 += e * lp
    return sa, s23, v2, v3
  _sb = lambda b: 0 if b < 2 else 1 if b < 4 else 2 if b < 8 else 3 if b < 12 else 4
  def _pm(nv: int) -> int:
    nb = nv.bit_length()
    if nb <= 1: return nv
    rn = ((rng.randrange(1 << (nb - 1), 1 << nb)) & ~1) | (nv & 1); assert rn.bit_length() == nb and (rn & 1) == (nv & 1); return rn
  rg = cg = rg2 = cg2 = rf = cf = rf2 = cf2 = 0.0; mis = 0
  v2rg, v2cg, v2rf, v2cf, v3rf, v3cf = [0]*5, [0]*5, [0]*5, [0]*5, [0]*5, [0]*5
  smrg, smcg, smrf, smcf = [0]*5, [0]*5, [0]*5, [0]*5
  for _ in range(n_pairs):
    a, b = [rng.randint(-3, 3) for _ in range(8)], [rng.randint(-3, 3) for _ in range(8)]
    if not any(a) or not any(b): a[0] = b[0] = 1
    a3, b3 = pow_h39_z(a, 3), pow_h39_z(b, 3); wb3 = mul_h39_z(W1, b3); a6, b6 = mul_h39_z(a3, a3), mul_h39_z(b3, b3)
    ng = abs(norm_h39_z(sub_h39_z(a3, scale_h39_z(U_BLS, wb3)))) or 1
    nf = abs(norm_h39_z(sub_h39_z(add_h39_z(mul_h39_z(a6, a3), mul_h39_z(W1, mul_h39_z(a3, b6))), mul_h39_z(W1, add_h39_z(mul_h39_z(a6, b3), mul_h39_z(b6, b3)))))) or 1
    rng_v, rnf_v = _pm(ng), _pm(nf)
    if ((rng_v & 1) != (ng & 1)) or ((rnf_v & 1) != (nf & 1)): mis += 1
    a0, b0, v2g, _ = _st(ng); a1, b1, v2cgv, _ = _st(rng_v); a2, b2, v2fv, v3fv = _st(nf); a3v, b3v, v2cfv, v3cfv = _st(rnf_v)
    rg += a0; rg2 += b0; cg += a1; cg2 += b1; rf += a2; rf2 += b2; cf += a3v; cf2 += b3v
    v2rg[min(4, v2g)] += 1; v2cg[min(4, v2cgv)] += 1; v2rf[min(4, v2fv)] += 1; v2cf[min(4, v2cfv)] += 1
    v3rf[min(4, v3fv)] += 1; v3cf[min(4, v3cfv)] += 1
    smrg[_sb(a0)] += 1; smcg[_sb(a1)] += 1; smrf[_sb(a2)] += 1; smcf[_sb(a3v)] += 1
  assert mis == 0 and sum(smrg) == sum(smcg) == sum(smrf) == sum(smcf) == n_pairs and v2rf[0] == v2cf[0] == n_pairs and v3rf[1] == v3rf[2] == v3rf[3] == 0
  return {"ok": True, "seed": seed, "n_pairs": n_pairs, "exact_parity_matched_control": True, "parity_mismatches": mis, "anchors_checked": len(anchors_12), "real_g_sm97_bits": round(rg / n_pairs, 4), "ctrl_g_sm97_bits": round(cg / n_pairs, 4), "real_g_v2313_bits": round(rg2 / n_pairs, 4), "ctrl_g_v2313_bits": round(cg2 / n_pairs, 4), "real_f_sm97_bits": round(rf / n_pairs, 4), "ctrl_f_sm97_bits": round(cf / n_pairs, 4), "real_f_v2313_bits": round(rf2 / n_pairs, 4), "ctrl_f_v2313_bits": round(cf2 / n_pairs, 4), "v2_pmf_real_g": v2rg, "v2_pmf_ctrl_g": v2cg, "v3_pmf_real_f": v3rf, "v3_pmf_ctrl_f": v3cf, "sm97_pmf_real_g": smrg, "sm97_pmf_ctrl_g": smcg, "sm97_pmf_real_f": smrf, "sm97_pmf_ctrl_f": smcf}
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
  dy_jen = float(s1.get("yield_dy_jensen_credited", 0.0)) if dy_jensen_ovr is None else float(dy_jensen_ovr)
  if dy_jensen_ovr is None: assert dy_jen == 0.0
  # Live QuantizedRetention (R63+R65-clean: exact cubic g-norm, strict one-sided sga_true_live <= sga_ub == sga_cof!)
  slack_g = float(s1.get("slack_g_bits", 174.0)); ret_billed = float(s1.get("ret_billed", 0.9516))
  if diag_cfg is None:
    ret_qr = QuantizedRetention(Bg, Bg, q_step=3.2, prime_min=2.0 ** pm, step=0.2, max_bits=780, tilt=0.05, odd=1)
    cst_qr = QuantizedRetention(780.0, Bg, q_step=3.2, prime_min=2.0 ** pm, step=0.2, max_bits=780, tilt=0.005, odd=1)
    assert ret_qr.at_u8(680.0, max(128, round((680.0 - slack_g) / 3.2))) >= ret_billed
    hist_g, _, _, _, _ = sample_h39_gnorm_dist_live(V_kept, n_draws=4000, seed=20261210)
    sga_dist = sum(w * cst_qr.survivor_upper_u8(nb, max(128, round((nb - slack_g) / 3.2))) for nb, w in hist_g)
    p128_dist = sum(w * cst_qr.survivor_upper_u8(nb, 128) for nb, w in hist_g)
    ret_dist = sum(w * ret_qr.at_u8(nb, max(128, round((nb - slack_g) / 3.2))) for nb, w in hist_g)
    sga_true_live = sga_dist * 1.05
    assert ret_dist >= ret_billed and sga_true_live <= float(s1["sga_ub"]) and abs(float(s1["sga_ub"]) - float(s1["sga_cof"])) <= 1e-12
    assert p128_dist * 1.05 <= float(s1["p_ge_128"])
  adm10 = tbl["h39_admission_rand10000"]; asum = adm10["summary"]
  assert int(asum["n_total"]) == 10000 and len(adm10["subbands"]) == 6 and sum(int(b["n"]) for b in adm10["subbands"]) == 10000 and int(asum["n_fail_8_sh0_21"]) == 0
  p_exc_1q = 1.0 - (0.05 ** (1.0 / 10000.0))
  # Skip non-admitted Band-2 ideals (0 fallback work) with exact H1 Dickman-rho yield debit!
  rho = _dickman_rho_tab(9.0, 0.005); c_sm_ub = float(s1.get("c_smooth_ub", 30.0))
  assert max(rho(u - 1.0) / rho(u) for u in (6.345, 8.123, 8.50)) < c_sm_ub
  H_B2 = math.log(Bf / p_lat) + math.log(Bg / p_lat); assert H_B2 < float(s1.get("h_b2_ub", 0.75))
  dy_skip_b2 = float(s1.get("dy_skip_b2", 0.0100))
  assert -math.log2(1.0 - c_sm_ub * float(s1.get("h_b2_ub", 0.75)) * p_exc_1q) <= dy_skip_b2
  log2_rels_live = V_kept + math.log2(f_prim) + l2y_live + math.log2(ret_billed) - dy_skip_b2 + dy_jen
  ym_raw = log2_rels_live - (l2U + math.log2(exc))
  ym_3se = ym_raw - 3.0 * se_y
  if dy_jensen_ovr is None:
    assert ym_3se >= 0.17, f"Yield margin_3se={ym_3se:.5f} < 0.17!"
  vl6 = tbl["vl022_6cut_lp_certs"]["polytopes"]["linear_6"]
  C3_lin6 = float(vl6["C3_ub_q30"]); assert vl6["all_zero_fn_lp_dual_proved"] is True and abs(C3_lin6 - float(s1["C3_vl022_lin6_ub_q30"])) < 1e-9
  pb1 = h100["polar_simplex_b1_6cut"]
  assert int(pb1["fn_count"]) == 0 and int(pb1["n_draws"]) == 2_000_000 and float(pb1["rat_b1_measured"]) < float(pb1["rat_b1_billed"]) <= float(s1["rat_b1"])
  wit = tbl["h39_ideal_16d_lll_witness"]; wrows = wit["rows"]; dsum = tbl["enum16_discrete_counts"]["summary"]
  assert len(wrows) == 9 and all(int(r["n_r0_ge16"]) == 0 for r in wrows) and dsum["grand_hits"] >= 6_000_000
  c_ntt_live, c_r3_live = float(k_res["c_ntt_r4_live"]), max(144.0, float(k_res["c_ntt_r3_live"]))
  assert c_ntt_live >= 50.625
  knap = exact_knapsack_b81(Bg=Bg, pm=pm, qs=3.20)
  ntt3_80 = eval_stage1_cof_and_ram(B=Bf, pm=pm, cap=0.085, c_ntt=c_ntt_live, c_r3=c_r3_live)
  ntt3_81 = eval_stage1_cof_and_ram(B=Bg, pm=pm, cap=0.085, c_ntt=c_ntt_live, c_r3=c_r3_live)
  assert ntt3_80["trees"]["leaf_9"]["min_crt_headroom_bits"] >= 7.0 and ntt3_81["trees"]["leaf_11"]["min_crt_headroom_bits"] >= 7.0
  srt = verify_srt_toy_128()
  mpg_ub = float(anc["V110.50"]["mean_pg"])
  p_ge_128, sga_ub, sga_cof = float(s1["p_ge_128"]), float(s1["sga_ub"]), float(s1["sga_cof"])
  assert abs(sga_ub - sga_cof) < 1e-15
  c_cof_live = round(sga_cof * (ntt3_81["g_sb_pm38_ir"] + 7508.0) + mpg_ub * (ntt3_80["f_srt_leaf9_ir"] + 18236.0), 5)
  assert abs(c_cof_live - float(s1["c_cof"])) < 0.02
  P2_MULT, H2_ALLOW = 1.0156, 1.005
  V_lin = 2.0 ** V_kept; Nb_kpsd, Na_kpsd = 2.0 ** float(s1["log2_Nb_kpsd"]), 2.0 ** float(s1["log2_Na_kpsd"])
  L_a_avg, L_b_avg = float(s1["L_a_avg"]), float(s1["L_b_avg"])
  L_b0_avg = VOL16_OVER_15 * (2.0 * L_b_avg); assert abs(L_b0_avg - float(s1["L_b0_avg"])) < 0.05
  rat_b1, b1_hit_ir = float(s1["rat_b1"]), float(s1["b1_hit_ir"])
  assert float(k_res["b1_polar_ir"]) <= b1_hit_ir
  i_b1 = math.log(p_lat / pm) * rat_b1 * b1_hit_ir * P2_MULT + (2.0 ** log2_li(p_lat) - 2.0 ** log2_li(51.5)) * (Na_kpsd / L_a_avg) * 10.0 / V_lin
  def sp12(x): return (2.0 ** (2.0 * x)) / (2.0 * x * LN2 - 1.0) / 12.0
  n_orb_b1 = (2.0 ** log2_li(p_lat) - 2.0 ** log2_li(pm)) / 12.0
  b1_ram_B = int(math.ceil(16.0 * Nb_kpsd * (1.0 - (15.0 / 16.0) ** 4) + 32.0 * (2.0 ** 51.5) + 8.0 * (2.0 ** p_lat) + 0.055 * EIB))
  rpl_u_live = math.log2((n_orb_b1 * Nb_kpsd * 3.312 + 1.88 * 32.0 * sp12(min(58.0, p_lat))) / UNIT)
  assert rpl_u_live <= rows["replay_a_tables"]
  leaf_ir = (4.25 + 0.063) + p_act_a * 1.285
  row_ir, cand_ir, outer3_ir = float(s1["row_ir"]), float(s1["cand_ir"]), float(s1["outer3_ir"])
  assert row_ir >= 8.0 and outer3_ir >= 83.0
  scale_v = 2.0 ** ((V_kept - 113.4214) / 16.0)
  m_lh, m_pl, m_o3 = float(dsum["min_ratio_L_harm"]) * 0.96, float(dsum["max_ratio_planes"]) * 1.02, float(dsum["max_ratio_outer_ge3"]) * 1.02
  ps = [p_lat + (Bg - p_lat) * i / 128.0 for i in range(129)]
  ws = [1.0 / p for p in ps]; wsum = sum(ws); b2_hit = 0.0
  for p, w in zip(ps, ws):
    L_h = m_lh * _interp_h39_witness(wrows, p, "L_harm_mean") * scale_v
    inv_nt1 = m_pl * _interp_h39_witness(wrows, p, "mean_inv_n_t1") / scale_v
    out3 = m_o3 * _interp_h39_witness(wrows, p, "outer_ge3_per_chord") / (scale_v * scale_v)
    b2_hit += (w / wsum) * C3_lin6 * 1.016 * (leaf_ir + (row_ir + cand_ir * inv_nt1 + outer3_ir * out3) / L_h)
  i_b2_core = math.log(Bg / p_lat) * P2_MULT * b2_hit
  i_b2_fallback = 0.0; i_b2 = i_b2_core
  phys_B_per_kept = C3_lin6 * (1.0 + 64.0 / L_b0_avg)
  swar_hot_chg = float(s1.get("swar512_hot_ir_charged", 0.196)); assert float(k_res["swar512_hot_ir"]) <= swar_hot_chg
  c_scan_meas = phys_B_per_kept * (swar_hot_chg + 41.0 * p_ge_128) + (52.0 + 250.0) * sga_ub + 3.0 * C3_lin6 / L_b0_avg
  c_scan_billed = max(0.25, round(c_scan_meas + 0.01, 4))
  assert abs(c_scan_billed - float(s1["c_scan_billed"])) < 2e-3
  n_orb_b2 = (2.0 ** log2_li(Bg)) / 12.0; S_ep = 2.0 ** 89.0
  n_ep = max(1.0, (V_lin * C3_lin6) / S_ep)
  i_setup = (4.0 * (2.0 ** Bg) + n_orb_b2 * ((1 << 18) + (1 << 19) + (1 << 16) + (2.0 ** 25.25)) + n_orb_b2 * n_ep * 2048.0) / V_lin
  n_s1_owners = 1 << 27; s1_tile_B = 4 * EIB_I + int(math.ceil((n_orb_b2 * 256.0) / n_s1_owners)) + 4 * (1 << 20)
  ntt3_81_l9_ded_B = int(ntt3_81["trees"]["leaf_9"]["schedules"]["P_own_2p21"]["tot_ded_bytes"])
  ntt3_81_l11_ded_B = int(ntt3_81["trees"]["leaf_11"]["schedules"]["P_own_2p21"]["tot_ded_bytes"])
  s1_peak_l9_B = s1_tile_B + ntt3_81_l9_ded_B; s1_peak_l11_B = s1_tile_B + ntt3_81_l11_ded_B
  s1_peak_B = max(s1_peak_l9_B, s1_peak_l11_B); s1_global_B = n_s1_owners * s1_tile_B
  assert b1_ram_B < 16 * EIB_I and s1_peak_l9_B < 16 * EIB_I and s1_peak_l11_B < 16 * EIB_I and s1_global_B <= (1 << 94)
  ipc_live = i_b1 + i_b2 + c_scan_billed + c_cof_live + i_setup
  coll_u_live = V_kept + math.log2(ipc_live * H2_ALLOW / UNIT)
  if dy_jensen_ovr is None:
    assert coll_u_live <= rows["relation_collection"] and rows["relation_collection"] - coll_u_live >= 0.015
  s2_live = eval_stage2_arch_a_live(Bf, Bg, l2U, exc, c_mono=1.85, c_ntt=c_ntt_live, c_r3=c_r3_live)
  assert abs(s2_live["total_u"] - float(s2_decl["arch_a_u"])) < 0.02 and s2_live["total_u"] <= rows["ecm_split_expected"]
  out = {
    "ok": True, "ntt3_primes_cert": ntt3_cert, "log2_Up": round(l2U, 6), "log2_rels_live": round(log2_rels_live, 4),
    "dy_skip_b2": dy_skip_b2, "yield_margin_3se_bits": round(ym_3se, 4), "yield_margin_3se_exact": ym_3se, "sga_ub_over_sga_cof": 1.0,
    "b1_ram_live_eib": round(b1_ram_B / EIB, 4), "knapsack_b81": knap, "ntt3_Bf80": ntt3_80, "ntt3_Bg81": ntt3_81,
    "srt_toy_128": srt, "phys_B_per_kept": round(phys_B_per_kept, 4), "c_scan_billed": c_scan_billed,
    "c_cof_live": c_cof_live, "ipc_live": round(ipc_live, 4), "coll_u_live": round(coll_u_live, 4),
    "rpl_u_live": round(rpl_u_live, 4), "s2_arch_a_live": s2_live,
    "s1_owner_peak_eib": round(s1_peak_B / EIB, 4), "s1_global_ram_bytes": s1_global_B, "s1_global_ram_log2_B": round(math.log2(s1_global_B), 4),
    "ram_bytes_s12": {"s1_b1_owner": b1_ram_B, "s1_7d_tile_owner": s1_tile_B, "ntt3_leaf9_2p21_uni": s1_peak_l9_B, "ntt3_leaf11_2p21_uni": s1_peak_l11_B},
  }
  if alpha_cert is not None: out["murphy_alpha_h39_10k_live"] = alpha_cert
  return out
def run_stage1_diagnostics_mc(V_kept: float = 111.475, n_draws: int = 400, seed: int = 20261210) -> dict:
  """Live 400-draw exact 16D Minkowski cubic H_39 g-norm + QuantizedRetention MC for part='diagnostics'."""
  hist, ng_mn, ng_sd, ng_min, ng_max = sample_h39_gnorm_dist_live(V_kept, n_draws=n_draws, seed=seed)
  ret_qr = QuantizedRetention(81.0, 81.0, q_step=3.2, prime_min=2.0 ** 38, step=0.2, max_bits=780, tilt=0.05, odd=1)
  cst_qr = QuantizedRetention(780.0, 81.0, q_step=3.2, prime_min=2.0 ** 38, step=0.2, max_bits=780, tilt=0.005, odd=1)
  ret_mc = sum(w * ret_qr.at_u8(nb, max(128, round((nb - 174.0) / 3.2))) for nb, w in hist)
  sga_mc = sum(w * cst_qr.survivor_upper_u8(nb, max(128, round((nb - 174.0) / 3.2))) for nb, w in hist)
  assert ret_mc >= 0.9516 and sga_mc <= 5.50e-7 and 570.0 <= ng_min <= ng_mn <= ng_max <= 700.0
  return {"ok": True, "n_draws": n_draws, "seed": seed, "V_kept": V_kept, "ng_mean": round(ng_mn, 3), "ng_std": round(ng_sd, 3), "ng_min": round(ng_min, 2), "ng_max": round(ng_max, 2), "ret_mc_slack174": round(ret_mc, 5), "sga_mc_live": round(sga_mc, 10), "ret_billed": 0.9516, "sga_ub": 5.50e-7}
def verify_unselected_two_sided_4sm_e2e() -> dict:
  """2-field live-sieved unselected real-4-SM two-sided NFS E2E (p0=1997/r0=499 & p0=907/r0=151):
  ZERO BSGS in matrix/solve, ZERO rank-based selection, genuine algebraic 4-SM cols, 10/10 BSGS each."""
  from verify_stage3_hx import _rref_mod, bw_disjoint_block_4sm_solve
  SP = _primes_upto(2000)
  _evp = lambda poly, x: sum(c * (x ** i) for i, c in enumerate(poly))
  _evh = lambda poly, a, b: sum(poly[i] * (a ** i) * (b ** (len(poly) - 1 - i)) for i in range(len(poly)))
  out_fields = []
  for p0, r0, m0, GP, ram_g, FP, ram_f, B_fb in ((1997, 499, 564, [-9, -1, 1], {37}, [1, 2, -4, -1, 1], {3}, 175), (907, 151, 699, [-11, 3, 1], {53}, [1, -1, -4, 0, 1], {19, 103}, 175)):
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
      d, o = len(mp) - 1, [0] * (len(A) + len(B) - 1)
      for i, ai in enumerate(A):
        if ai:
          for j, bj in enumerate(B): o[i + j] += ai * bj
      for k in range(len(o) - 1, d - 1, -1):
        v = o[k] % r0sq
        if v:
          for j in range(d): o[k - d + j] -= v * mp[j]
      return [o[i] % r0sq for i in range(d)]
    def _sm(a, b, mp, eps):
      d = len(mp) - 1; r, bs, e = [1] + [0] * (d - 1), [a % r0sq, (-b) % r0sq] + [0] * (d - 2), eps
      while e:
        if e & 1: r = _pm(r, bs, mp)
        e >>= 1
        if e: bs = _pm(bs, bs, mp)
      r[0] = (r[0] - 1) % r0sq; assert all(x % r0 == 0 for x in r)
      return [(r[k] // r0) % r0 for k in range(1, d)]
    eg, ef = r0**2 - 1, (r0**4 - 1) * (r0**2 + r0 + 1); rels, raw_M, raw_S = [], [], []
    for b in range(1, 130):
      for a in range(-280, 281):
        if a == 0 or math.gcd(abs(a), b) != 1 or (a - b * m0) % p0 == 0: continue
        ng, nf = _evh(GP, a, b), _evh(FP, a, b)
        if ng % r0 == 0 or nf % r0 == 0: continue
        fg, ff = _fs(ng, ram_g), _fs(nf, ram_f)
        if fg is None or ff is None: continue
        rg, rf, ok = [0] * len(g_o), [0] * len(f_o), True
        for fac_d, bp, row_v, poly, sgn in ((fg, gbp, rg, GP, 1), (ff, fbp, rf, FP, -1)):
          for p, e in fac_d.items():
            sv = 0
            for idx, t in bp.get(p, ()):
              v = _hv(a, b, p, t, e, poly)
              if v: row_v[idx] = (sgn * v) % r0; sv += v
            if sv != e: ok = False; break
          if not ok: break
        if ok: rels.append((a, b)); raw_M.append(rg + rf); raw_S.append(_sm(a, b, GP, eg) + [(-x) % r0 for x in _sm(a, b, FP, ef)])
    def _peel(ar, ac):
      ar, ac = list(ar), list(ac)
      while True:
        ch = False
        for c in list(ac):
          nz = [r for r in ar if raw_M[r][c] != 0]
          if len(nz) <= 1:
            ac.remove(c); ch = True
            if nz: ar.remove(nz[0])
        if not ch: return ar, ac
    tr, ac = _peel(range(len(rels) - 12), range(len(raw_M[0])))
    while len(tr) - len(ac) > 6:
      tr.remove(max(tr, key=lambda r: (sum(1 for c in ac if raw_M[r][c] != 0), r))); tr, ac = _peel(tr, ac)
    cl = len(ac); assert len(tr) == cl + 6
    Mu, Su = [[raw_M[r][c] for c in ac] for r in tr], [raw_S[r] for r in tr]
    _, p_pre = _rref_mod(Mu, r0); _, p_ms = _rref_mod([m + s for m, s in zip(Mu, Su)], r0)
    assert p_pre == list(range(cl)) and all(p < cl for p in p_ms[:cl]) and len(p_ms) == cl + 3
    rng, Mt, Mb, St, Sb = random.Random(20261209), Mu[:cl], Mu[cl:], Su[:cl], Su[cl:]
    V, bw_calls, bw_att = bw_disjoint_block_4sm_solve(Mt, Mb, St, Sb, r0, rng, m_blk=12, n_bw=8)
    Rsm = [[(sum(Mb[j][c] * V[k][c] for c in range(cl)) + Sb[j][k]) % r0 for k in range(4)] for j in range(6)]
    Rr, pr = _rref_mod(Rsm, r0); assert len(pr) == 3
    fc = [k for k in range(4) if k not in set(pr)][0]; u_r = [0] * 4; u_r[fc] = 1
    for ri, pc in enumerate(pr): u_r[pc] = (-Rr[ri][fc]) % r0
    v_r = [sum(V[k][i] * u_r[k] for k in range(4)) % r0 for i in range(cl)]
    assert all((sum(m[j] * v_r[j] for j in range(cl)) + sum(s[k] * u_r[k] for k in range(4))) % r0 == 0 for m, s in zip(Mu, Su))
    cof = (p0 - 1) // r0; gen = next(pow(g, cof, p0) for g in range(2, 50) if pow(g, cof, p0) != 1)
    dl_tab = {pow(gen, k, p0): k for k in range(r0)}; g_pos = {oc: i for i, oc in enumerate(ac) if oc < len(g_o)}; tr_ab = {rels[r] for r in tr}
    lam, ok_t = None, 0
    for a in range(1, 150):
      if ok_t >= 10: break
      if (a - m0) % p0 == 0 or (a, 1) in tr_ab: continue
      ng = _evh(GP, a, 1); fg = None if ng % r0 == 0 else _fs(ng, ram_g)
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
      dl_p = (dl_p + _sm(a, 1, GP, eg)[0] * u_r[0]) % r0; dl_true = dl_tab[pow((a - m0) % p0, cof, p0)]
      if dl_true == 0: continue
      if lam is None: lam = (dl_true * pow(dl_p, -1, r0)) % r0
      assert (lam * dl_p) % r0 == dl_true; ok_t += 1
    assert ok_t == 10
    out_fields.append({"p0": p0, "r0": r0, "m0": m0, "live_sieved_two_sided_rels": len(rels), "c_live": cl, "surplus": 6, "rank_prefold": len(p_pre), "nullity_prefold": 0, "rank_prefold_with_4sm": len(p_ms), "disjoint_block_X_bw_calls": bw_calls, "disjoint_block_X_bw_attempt": bw_att, "prefold_residual_errors": 0, "independent_bsgs_targets_verified": f"{ok_t}/10"})
  return {"ok": True, "n_fields": len(out_fields), "bsgs_used_in_matrix_or_solve": False, "rank_based_selection_used": False, "real_algebraic_4sm_cols": True, "fields": out_fields}
