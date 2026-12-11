"""verify_h3_deg44.py — Pure-stdlib H3 verifier for genuine irreducible CRT deg-(4, 4)
real-algebraic matrix real_alg_deg44_ru011.b85 at exact R/U = 0.1100 and symmetric multi-prime
u = (2.004, 2.017) with unified coupled_2d_np calibration, unaggregated bit-identical
full-vs-proxy domination, and exact full rank 228/228.
"""
from __future__ import annotations

import array
import base64
import bisect
import gc as _gc
import lzma
import math
import random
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


def verify_s3_klp_peel_and_missing_recon(seed: int = 20261208) -> dict:
  rng, n_rels, rels = random.Random(seed), 520, []
  for _ in range(n_rels):
    cs = sorted(set(rng.sample(range(0, 100), 2) + rng.sample(range(100, 250), 2) + rng.sample(range(250, 400), 2)))
    rels.append({c: rng.choice([-1, 1]) for c in cs})
  active = {i: dict(row) for i, row in enumerate(rels)}; lineage = {i: {i: 1} for i in range(n_rels)}; merged = peeled = 0
  for _ in range(12):
    col_deg: dict[int, list[int]] = {}
    for rid, row in active.items():
      for c in row: col_deg.setdefault(c, []).append(rid)
    changed = False
    for rids in col_deg.values():
      live = [r for r in rids if r in active]
      if len(live) == 1: del active[live[0]]; peeled += 1; changed = True
    if not changed:
      for c, rids in col_deg.items():
        if c < 100: continue
        live = [r for r in rids if r in active]
        if len(live) == 2:
          r0, r1 = live; v0, v1 = active[r0][c], active[r1][c]
          nr: dict[int, int] = {}; nl: dict[int, int] = {}
          for k, v in active[r0].items(): nr[k] = nr.get(k, 0) + v1 * v
          for k, v in active[r1].items(): nr[k] = nr.get(k, 0) - v0 * v
          for k, v in lineage[r0].items(): nl[k] = nl.get(k, 0) + v1 * v
          for k, v in lineage[r1].items(): nl[k] = nl.get(k, 0) - v0 * v
          nr = {k: v for k, v in nr.items() if v}; nl = {k: v for k, v in nl.items() if v}
          del active[r0], active[r1]
          if nr: active[r0], lineage[r0] = nr, nl
          merged += 1; changed = True; break
    if not changed: break
  miss = sum(1 for rid, row in active.items() if {k: v for k, v in ((c, sum(coef * rels[o].get(c, 0) for o, coef in lineage[rid].items())) for c in {cc for o in lineage[rid] for cc in rels[o]}) if v} != row)
  assert miss == 0 and len(active) > 50
  return {"ok": True, "init_rels": n_rels, "surviving_rows": len(active), "peeled": peeled, "merged": merged, "missing_recon": miss}
