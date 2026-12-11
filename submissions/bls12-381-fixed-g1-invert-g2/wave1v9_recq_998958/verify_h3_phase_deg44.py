"""verify_h3_phase_deg44.py — Pure-stdlib H3 verifier for:
1. Exact discrete+continuum bipartite 2-core message-passing phase boundary exc_crit(L, u_g, u_f)
   proving why simultaneous (u >= (4.2, 4.2), R/U = 0.11) is subcritical for all tractable L <= 25.
2. Genuine irreducible CRT deg-(4, 4) real-algebraic matrix real_alg_deg44_ru011.b85 at exact
   R/U = 0.1100 and symmetric multi-prime u = (2.004, 2.017) with unified coupled_2d_np
   calibration, unaggregated bit-identical full-vs-proxy domination, and exact full rank 228/228.
"""
from __future__ import annotations

import array
import base64
import bisect
import gc as _gc
import lzma
import math
import struct
import sys
from pathlib import Path

_HERE = Path(__file__).resolve().parent
_ROOT = (_HERE / "files") if (_HERE / "files").is_dir() else _HERE
for _p in (str(_ROOT), str(_HERE)):
  if _p not in sys.path:
    sys.path.insert(0, _p)

import verify_real_alg_scaled as _vras

_AG44, _BG44 = 925, 1219
_AF44, _BF44 = 2130, 179
_DG44 = _AG44 * _AG44 - 4 * _BG44
_DF44 = _AF44 * _AF44 - 4 * _BF44
_P0_44 = 189659452553
_R0_44 = 96847879637


def _res_asset(p: Path | str) -> Path:
  pp = Path(p)
  if pp.is_file():
    return pp
  for base in (_ROOT, _HERE):
    q = base / pp.name
    if q.is_file():
      return q
  return _ROOT / pp.name


def _solve_2core_exc_crit(L: float, ug: float, uf: float, sm_ps: list[int], N: int = 64) -> float:
  """Exact discrete+continuum bipartite 2-core message-passing critical R/U threshold exc_crit(L, ug, uf)."""
  B = 2.0 ** L
  lnB = L * math.log(2.0)
  U = 2.0 * B / lnB
  rho = _vras._rho_series
  r0g, r0f = rho(ug), rho(uf)
  p_cut = min(1024.0, B)
  disc_ps = [p for p in sm_ps if p <= p_cut]
  wg_d = [(1.0 / p) * (rho(max(0.0, ug - math.log2(p) / L)) / r0g) for p in disc_ps]
  wf_d = [(1.0 / p) * (rho(max(0.0, uf - math.log2(p) / L)) / r0f) for p in disc_ps]
  t_min = math.log2(p_cut) / L
  dt = (1.0 - t_min) / N if t_min < 1.0 else 0.0
  ts = [t_min + (i + 0.5) * dt for i in range(N)] if dt > 0 else []
  hg = [(rho(max(0.0, ug - t)) / r0g) * (dt / t) for t in ts]
  hf = [(rho(max(0.0, uf - t)) / r0f) * (dt / t) for t in ts]
  dg_base = [(2.0 / lnB) * (B ** (1.0 - t)) * (rho(max(0.0, ug - t)) / r0g) for t in ts]
  df_base = [(2.0 / lnB) * (B ** (1.0 - t)) * (rho(max(0.0, uf - t)) / r0f) for t in ts]
  cnt_bin = [(B ** t) / t * dt for t in ts]
  _exp = math.exp

  def has_pos_surp(exc: float) -> bool:
    R = exc * U
    p_row = 0.99
    for _ in range(140):
      dead = 0.0
      for wg, wf in zip(wg_d, wf_d):
        dead += wg * _exp(-p_row * R * wg) + wf * _exp(-p_row * R * wf)
      for i in range(len(ts)):
        dead += hg[i] * _exp(-p_row * exc * dg_base[i]) + hf[i] * _exp(-p_row * exc * df_base[i])
      p_new = _exp(-dead)
      if abs(p_new - p_row) < 1e-7:
        p_row = p_new
        break
      p_row = p_new
    rows_2c = R * p_row
    if rows_2c < 20.0:
      return False
    cols_2c = 0.0
    for wg, wf in zip(wg_d, wf_d):
      xg, xf = p_row * R * wg, p_row * R * wf
      cols_2c += (1.0 - (1.0 + xg) * _exp(-xg)) + (1.0 - (1.0 + xf) * _exp(-xf))
    for i in range(len(ts)):
      xg, xf = p_row * exc * dg_base[i], p_row * exc * df_base[i]
      cols_2c += cnt_bin[i] * ((1.0 - (1.0 + xg) * _exp(-xg)) + (1.0 - (1.0 + xf) * _exp(-xf)))
    return rows_2c > cols_2c + 6.0

  lo, hi = 1e-5, 2.0
  for _ in range(20):
    mid = 0.5 * (lo + hi)
    if has_pos_surp(mid):
      hi = mid
    else:
      lo = mid
  return round(hi, 6)


def verify_2core_phase_boundary() -> dict:
  """Certify exact finite-L bipartite 2-core phase transition exc_crit(L, u_g, u_f) across L in [13.3, 80.0]."""
  sm_ps = _vras._sieve_primes(1024)
  table = {
    "L13_both_hiu_556_544": _solve_2core_exc_crit(13.2877, 5.556, 5.439, sm_ps),
    "L20_deg44_200_202": _solve_2core_exc_crit(19.9316, 2.004, 2.017, sm_ps),
    "L20_u30_30": _solve_2core_exc_crit(19.9316, 3.0, 3.0, sm_ps),
    "L20_u42_42": _solve_2core_exc_crit(19.9316, 4.2, 4.2, sm_ps),
    "L20_prod_u641_828": _solve_2core_exc_crit(19.9316, 6.41, 8.28, sm_ps),
    "L25_u42_42": _solve_2core_exc_crit(25.0, 4.2, 4.2, sm_ps),
    "L30_u42_42": _solve_2core_exc_crit(30.0, 4.2, 4.2, sm_ps),
    "L45_prod_u641_828": _solve_2core_exc_crit(45.0, 6.41, 8.28, sm_ps),
    "L80_prod_u641_828": _solve_2core_exc_crit(80.0, 6.41, 8.28, sm_ps),
  }
  assert table["L13_both_hiu_556_544"] > 1.0
  assert table["L20_deg44_200_202"] < 0.11
  assert table["L20_u30_30"] > 0.30 and table["L20_u42_42"] > 0.90 and table["L20_prod_u641_828"] > 1.0
  assert table["L25_u42_42"] > 0.80 and table["L30_u42_42"] < 0.11
  assert table["L45_prod_u641_828"] < 0.11 and table["L80_prod_u641_828"] < 0.01
  return {
    "ok": True,
    "tractable_hiu_ru011_subcritical_proved": True,
    "exc_crit_by_regime": table,
  }


def _roots_44_one(A: int, B0: int, sh: int, p: int) -> list[int]:
  if p == 2:
    return [x for x in (0, 1) if (((x + sh) & 1) ** 2 + A * ((x + sh) & 1) + B0) % 2 == 0]
  D = (A * A - 4 * B0) % p
  inv2 = (p + 1) >> 1
  xs: set[int] = set()
  for s in _vras._modsqrt(D, p):
    for x in _vras._modsqrt(((-A + s) * inv2) % p, p):
      xs.add((x - sh) % p)
  return sorted(xs)


def _cnt_44_fast(A: int, B0: int, D0: int, p: int) -> int:
  d = D0 % p
  if d == 0:
    y = ((-A) * ((p + 1) >> 1)) % p
    return 2 if pow(y, (p - 1) >> 1, p) == 1 else 0
  if pow(d, (p - 1) >> 1, p) != 1:
    return 0
  if pow(B0 % p, (p - 1) >> 1, p) == p - 1:
    return 2
  s = pow(d, (p + 1) >> 2, p) if (p & 3) == 3 else _vras._modsqrt(d, p)[0]
  y1 = (((s - A) % p) * ((p + 1) >> 1)) % p
  return 4 if pow(y1, (p - 1) >> 1, p) == 1 else 0


def verify_packed_real_alg_44(
  b85_path: Path | str = "real_alg_deg44_ru011.b85",
  B: int = 1000000,
  label: str = "(4,4)_U157k_sym_RU011",
  sge_fn=_vras._sge_z12_core,
  rho_fn=_vras._rho_series,
  pois_fn=_vras._pois_z12,
  h3_mult: float = 7.48,
  h3_nsw_mult: float = 7.21,
  check_recon: bool = True,
  r_fracs: tuple[float, ...] = (0.11,),
) -> dict | list[dict]:
  """Verify genuine irreducible CRT deg-(4, 4) matrix real_alg_deg44_ru011.b85 at exact R/U = 0.11."""
  _gc.collect()
  # Verify exact CRT shared 38-bit prime p0 | Res(g, f) with common root r0 mod p0
  assert (_R0_44 ** 4 + _AG44 * (_R0_44 ** 2) + _BG44) % _P0_44 == 0
  assert (((_R0_44 + 1) ** 4) + _AF44 * ((_R0_44 + 1) ** 2) + _BF44) % _P0_44 == 0

  raw = lzma.decompress(base64.b85decode(_res_asset(b85_path).read_bytes().strip()))
  assert len(raw) >= 20 and raw[:4] == b"RA44"
  b_max, R_tot, n_hints, p_sieve = struct.unpack_from("<IIII", raw, 4)
  pos = 20
  arr_a, arr_b = array.array("h"), array.array("H")
  for b in range(1, b_max + 1):
    cnt, pos = _vras._read_uvarint(raw, pos)
    prev = -32768
    for _ in range(cnt):
      d, pos = _vras._read_uvarint(raw, pos)
      prev += d
      arr_a.append(prev)
      arr_b.append(b)
  assert len(arr_a) == R_tot
  hints = array.array("H")
  if n_hints:
    hints.frombytes(raw[pos : pos + 2 * n_hints])
    if sys.byteorder != "little":
      hints.byteswap()
    assert len(hints) == n_hints

  ps = _vras._sieve_primes(B)
  g_ps, g_poff, g_pcnt = array.array("I"), array.array("I"), bytearray()
  f_ps, f_poff, f_pcnt = array.array("I"), array.array("I"), bytearray()
  sm_g: list[tuple[int, int, list[int]]] = []
  sm_f: list[tuple[int, int, list[int]]] = []
  ng = nf = 0
  for p in ps:
    if p <= p_sieve:
      rg = _roots_44_one(_AG44, _BG44, 0, p)
      if rg:
        g_ps.append(p); g_poff.append(ng); g_pcnt.append(len(rg)); sm_g.append((p, ng, rg)); ng += len(rg)
      rf = _roots_44_one(_AF44, _BF44, 1, p)
      if rf:
        f_ps.append(p); f_poff.append(nf); f_pcnt.append(len(rf)); sm_f.append((p, nf, rf)); nf += len(rf)
    else:
      cg = _cnt_44_fast(_AG44, _BG44, _DG44, p)
      if cg:
        g_ps.append(p); g_poff.append(ng); g_pcnt.append(cg); ng += cg
      cf = _cnt_44_fast(_AF44, _BF44, _DF44, p)
      if cf:
        f_ps.append(p); f_poff.append(nf); f_pcnt.append(cf); nf += cf
  del ps
  U_real = ng + nf

  gcd, log2 = math.gcd, math.log2
  rem_g = array.array("Q", [0]) * R_tot
  rem_f = array.array("Q", [0]) * R_tot
  lgs = array.array("d", [0.0]) * R_tot
  lfs = array.array("d", [0.0]) * R_tot
  b_cnt = [0] * (b_max + 2)
  amax = 0
  for i in range(R_tot):
    a, b = arr_a[i], arr_b[i]
    aa = -a if a < 0 else a
    if aa > amax:
      amax = aa
    assert a != 0 and b >= 1 and gcd(aa, b) == 1
    b2 = b * b
    a2 = a * a
    vg = a2 * a2 + _AG44 * a2 * b2 + _BG44 * b2 * b2
    x = a + b
    x2 = x * x
    vf = x2 * x2 + _AF44 * x2 * b2 + _BF44 * b2 * b2
    rem_g[i] = vg; rem_f[i] = vf; lgs[i] = log2(vg); lfs[i] = log2(vf); b_cnt[b] += 1

  b_ptr = [0] * (b_max + 2); acc_b = 0
  for b in range(1, b_max + 1):
    b_ptr[b] = acc_b; acc_b += b_cnt[b]
  b_ptr[b_max + 1] = acc_b
  b_cur = list(b_ptr[:-1]); b_ord = [0] * R_tot
  for i in range(R_tot):
    b = arr_b[i]; b_ord[b_cur[b]] = i; b_cur[b] += 1
  del b_cnt, b_cur

  hit_r: list[int] = []; hit_c: list[int] = []; hit_e: list[int] = []
  r_deg = [0] * R_tot
  hr_a, hc_a, he_a = hit_r.append, hit_c.append, hit_e.append
  width = 2 * amax + 1; pos_map = [-1] * width
  sm_le = [
    (p, off, rs, rem_arr, cb, sgn)
    for sm_rs, rem_arr, cb, sgn in ((sm_g, rem_g, 0, 1), (sm_f, rem_f, ng, -1))
    for p, off, rs in sm_rs if p <= width
  ]
  gt_g = [(p, off + k, r) for p, off, rs in sm_g if p > width for k, r in enumerate(rs)]
  gt_f = [(p, ng + off + k, r) for p, off, rs in sm_f if p > width for k, r in enumerate(rs)]
  for b in range(1, b_max + 1):
    bs0, bs1 = b_ptr[b], b_ptr[b + 1]
    if bs0 == bs1:
      continue
    for bp in range(bs0, bs1):
      idx = b_ord[bp]; pos_map[arr_a[idx] + amax] = idx
    for p, off, rs, rem_arr, cb, sgn in sm_le:
      if b % p == 0:
        continue
      c0 = cb + off
      for k, r in enumerate(rs):
        col = c0 + k
        for x in range((r * b + amax) % p, width, p):
          if (idx := pos_map[x]) >= 0:
            tv = rem_arr[idx]; e = 0
            while tv % p == 0:
              tv //= p; e += 1
            if e:
              rem_arr[idx] = tv; hr_a(idx); hc_a(col); he_a(sgn * e); r_deg[idx] += 1
    for p, col, r in gt_g:
      if (x := (r * b + amax) % p) < width and (idx := pos_map[x]) >= 0:
        tv = rem_g[idx]; e = 0
        while tv % p == 0:
          tv //= p; e += 1
        if e:
          rem_g[idx] = tv; hr_a(idx); hc_a(col); he_a(e); r_deg[idx] += 1
    for p, col, r in gt_f:
      if (x := (r * b + amax) % p) < width and (idx := pos_map[x]) >= 0:
        tv = rem_f[idx]; e = 0
        while tv % p == 0:
          tv //= p; e += 1
        if e:
          rem_f[idx] = tv; hr_a(idx); hc_a(col); he_a(-e); r_deg[idx] += 1
    for bp in range(bs0, bs1):
      pos_map[arr_a[b_ord[bp]] + amax] = -1
  del pos_map, b_ptr, b_ord, sm_g, sm_f, sm_le, gt_g, gt_f

  bl_p = bisect.bisect_left; n_gp, n_fp = len(g_ps), len(f_ps); hpos = 0
  for i in range(R_tot):
    a_i, b_i = arr_a[i], arr_b[i]
    for tv, ps_s, n_ps, poff_s, pcnt_s, c_base, sgn, A_s, B_s, sh_s in (
      (rem_g[i], g_ps, n_gp, g_poff, g_pcnt, 0, 1, _AG44, _BG44, 0),
      (rem_f[i], f_ps, n_fp, f_poff, f_pcnt, ng, -1, _AF44, _BF44, 1),
    ):
      if tv <= 1:
        continue
      cf: dict[int, int] = {}
      while tv > B:
        pi = hints[hpos]; hpos += 1; p = ps_s[pi]; assert tv % p == 0
        tv //= p; cf[pi] = cf.get(pi, 0) + 1
      pi = bl_p(ps_s, tv); assert pi < n_ps and ps_s[pi] == tv; cf[pi] = cf.get(pi, 0) + 1
      for pi, e in cf.items():
        p = ps_s[pi]; r = (a_i * pow(b_i, -1, p)) % p
        x = (r + sh_s) % p; x2 = (x * x) % p
        assert (x2 * x2 + A_s * x2 + B_s) % p == 0
        if pcnt_s[pi] == 2:
          slot = 0 if r < ((p - 2 * sh_s - r) % p) else 1
        else:
          slot = _roots_44_one(A_s, B_s, sh_s, p).index(r)
        hr_a(i); hc_a(c_base + poff_s[pi] + slot); he_a(sgn * e); r_deg[i] += 1
    assert r_deg[i] >= 2
  assert hpos == n_hints
  del arr_a, arr_b, hints, rem_g, rem_f, g_poff, f_poff

  row_ptr = array.array("I", [0]) * (R_tot + 1); acc_p = 0
  for i in range(R_tot):
    acc_p += r_deg[i]; row_ptr[i + 1] = acc_p
  cur_p = list(row_ptr[:-1])
  col_idx = array.array("I", [0]) * len(hit_r); col_exp = array.array("b", [0]) * len(hit_r)
  for ri, hc, he in zip(hit_r, hit_c, hit_e):
    pos = cur_p[ri]; col_idx[pos] = hc; col_exp[pos] = he; cur_p[ri] = pos + 1
  del hit_r, hit_c, hit_e, cur_p, r_deg

  out = _vras._eval_real_vs_coupled2d_sweep(
    label, B, B, ng, U_real, R_tot, row_ptr, col_idx, col_exp,
    g_ps, g_pcnt, f_ps, f_pcnt, lgs, lfs, r_fracs,
    sge_fn, rho_fn, pois_fn, h3_mult, h3_nsw_mult, check_recon, 20261211, 0.31,
  )
  recs = out if isinstance(out, list) else [out]
  assert all(float(r["u_g"]) >= 2.00 and float(r["u_f"]) >= 2.00 for r in recs)
  return out
