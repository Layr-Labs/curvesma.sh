"""verify_real_alg_scaled.py — Pure-stdlib streaming array('I') live verification of genuine
two-sided (2, 4) algebraic NFS relation matrices at U=3,025 (u_f=4.869), U=43,817 (R/U=0.350),
and U=160,357 (R/U in [0.10, 0.25], strictly bracketing exc=0.11 and exc=0.18), plus live
H_39 coupled_2d_np_row_rejection + [0.68, 0.80] explicit middle-prime h_omit generator."""
from __future__ import annotations

import array
import base64
import bisect
import collections
import gc as _gc
import heapq
import lzma
import math
import random
import struct
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
U12 = (
  (1, 0, 0, 0), (-1, 0, 0, 0), (0, 1, 0, 0), (0, -1, 0, 0),
  (0, 0, 1, 0), (0, 0, -1, 0), (0, 0, 0, 1), (0, 0, 0, -1),
  (-1, 0, 1, 0), (1, 0, -1, 0), (0, -1, 0, 1), (0, 1, 0, -1),
)
_U12 = U12
_U12_S = frozenset(U12)
_QR17 = frozenset((0, 1, 2, 4, 8, 9, 13, 15, 16))


def _zm12(a: tuple[int, int, int, int], b: tuple[int, int, int, int]) -> tuple[int, int, int, int]:
  a0, a1, a2, a3 = a
  b0, b1, b2, b3 = b
  c0 = a0 * b0
  c1 = a0 * b1 + a1 * b0
  c2 = a0 * b2 + a1 * b1 + a2 * b0
  c3 = a0 * b3 + a1 * b2 + a2 * b1 + a3 * b0
  c4 = a1 * b3 + a2 * b2 + a3 * b1
  c5 = a2 * b3 + a3 * b2
  c6 = a3 * b3
  return (c0 - c4 - c6, c1 - c5, c2 + c4, c3 + c5)


_U12_INV = {u: next(v for v in U12 if _zm12(u, v) == (1, 0, 0, 0)) for u in U12}
_EXP12_CACHE = {e: (e, 0, 0, 0) for e in range(-32, 33)}
_M36 = (1 << 36) - 1


def _p36_pack(v: tuple[int, int, int, int]) -> int:
  return (v[0] + 256) | ((v[1] + 256) << 9) | ((v[2] + 256) << 18) | ((v[3] + 256) << 27)


_U12_P36 = tuple(_p36_pack(u) for u in U12)
_U12_P36_S = frozenset(_U12_P36)
_P36_TO_TUP: dict[int, tuple[int, int, int, int]] = {_p36_pack(v): v for v in list(U12) + list(_EXP12_CACHE.values())}
_EXP_P36 = {e: _p36_pack((e, 0, 0, 0)) for e in range(-32, 33)}


def _p36_unp(p36: int) -> tuple[int, int, int, int]:
  t = _P36_TO_TUP.get(p36)
  if t is not None:
    return t
  t = ((p36 & 511) - 256, ((p36 >> 9) & 511) - 256, ((p36 >> 18) & 511) - 256, ((p36 >> 27) & 511) - 256)
  if len(_P36_TO_TUP) < 8192:
    _P36_TO_TUP[p36] = t
  return t


def _resolve_asset(b85_path: Path | str) -> Path:
  p = Path(b85_path)
  if p.is_file():
    return p
  for d in (HERE, p.parent):
    cand = d / p.name
    if cand.is_file():
      return cand
  raise FileNotFoundError(str(b85_path))


def _modsqrt(a: int, p: int) -> list[int]:
  a %= p
  if a == 0:
    return [0]
  if p == 2:
    return [1]
  if pow(a, (p - 1) >> 1, p) != 1:
    return []
  if (p & 3) == 3:
    x = pow(a, (p + 1) >> 2, p)
    return [x, p - x] if x <= p - x else [p - x, x]
  q, s = p - 1, 0
  while (q & 1) == 0:
    q >>= 1
    s += 1
  z = 2
  while pow(z, (p - 1) >> 1, p) != p - 1:
    z += 1
  c, x, t, m0 = pow(z, q, p), pow(a, (q + 1) >> 1, p), pow(a, q, p), s
  while t != 1:
    i, tt = 1, (t * t) % p
    while tt != 1:
      tt = (tt * tt) % p
      i += 1
    b = pow(c, 1 << (m0 - i - 1), p)
    x = (x * b) % p
    c = (b * b) % p
    t = (t * c) % p
    m0 = i
  return [x, p - x] if x <= p - x else [p - x, x]


def _roots_24_one(is_f: bool, p: int) -> list[int]:
  if not is_f:
    if p == 2:
      return []
    inv2 = (p + 1) >> 1
    rs = sorted({((y + 1) * inv2) % p for y in _modsqrt(165, p)})
    return rs
  if p == 2:
    return [0, 1]
  if (p % 17) not in _QR17:
    return []
  inv2 = (p + 1) >> 1
  rs_s = set()
  for y in _modsqrt(17, p):
    for x in _modsqrt((5 + y) * inv2, p):
      rs_s.add(x)
  return sorted(rs_s)


def _fast_fb_24_lazy(Bg: int, Bf: int = 2, eager_upto: int = 5000):
  sieve = bytearray([1]) * (Bg + 1)
  sieve[0:2] = b"\x00\x00"
  for i in range(2, math.isqrt(Bg) + 1):
    if sieve[i]:
      sieve[i * i : Bg + 1 : i] = b"\x00" * ((Bg - i * i) // i + 1)
  gp: dict[int, tuple[int, list[int] | None]] = {}
  gm: list[tuple[int, int]] = []
  ng = 0
  for p in (i for i, v in enumerate(sieve) if v):
    if p != 2:
      rs = _roots_24_one(False, p)
      if rs:
        gp[p] = (ng, rs); gm.append((p, len(rs))); ng += len(rs)
  return gm, gp, ng, [], {}, 0


def _split_smooth_cof(n: int, b_cap: int) -> list[tuple[int, int]]:
  """Factor composite n > b_cap whose prime factors all satisfy p_sieve < p <= b_cap (p_sieve^2 > b_cap)."""
  gcd, isq = math.gcd, math.isqrt
  out: dict[int, int] = {}
  stk = [n]
  while stk:
    m = stk.pop()
    if m <= 1:
      continue
    if m <= b_cap:
      out[m] = out.get(m, 0) + 1
      continue
    s = isq(m)
    if s * s == m:
      stk.append(s); stk.append(s); continue
    fac = 0
    for c in range(1, 40):
      y, r, q, g = 2, 1, 1, 1
      ys = x = 2
      while g == 1:
        x = y
        for _ in range(r):
          y = (y * y + c) % m
        k = 0
        while k < r and g == 1:
          ys = y
          lim = 16 if (r - k) > 16 else (r - k)
          for _ in range(lim):
            y = (y * y + c) % m
            q = (q * (x - y if x >= y else y - x)) % m
          g = gcd(q, m)
          k += 16
        r <<= 1
      if g == m:
        while True:
          ys = (ys * ys + c) % m
          g = gcd(x - ys if x >= ys else ys - x, m)
          if g > 1:
            break
      if 1 < g < m:
        fac = g
        break
    assert fac > 1
    stk.append(fac); stk.append(m // fac)
  return list(out.items())


def _unpack_pairs_24(raw: bytes) -> tuple[array.array, array.array, array.array]:
  """Unpack RA26/RA25 varint-delta pairs (+ optional uint16 cofactor hints), RA24, or <hH pairs."""
  arr_a = array.array("h")
  arr_b = array.array("H")
  hints = array.array("H")
  if len(raw) >= 12 and raw[:4] in (b"RA25", b"RA26"):
    is26 = (raw[:4] == b"RA26")
    if is26:
      b_max, n_tot, n_hints = struct.unpack_from("<III", raw, 4)
      pos = 16
    else:
      b_max, n_tot = struct.unpack_from("<II", raw, 4)
      n_hints, pos = 0, 12
    a_app, b_app = arr_a.append, arr_b.append
    for b in range(1, b_max + 1):
      cnt = sh = 0
      while True:
        bt = raw[pos]; pos += 1
        cnt |= (bt & 127) << sh
        if not (bt & 128):
          break
        sh += 7
      prev = -32768
      for _ in range(cnt):
        d = sh = 0
        while True:
          bt = raw[pos]; pos += 1
          d |= (bt & 127) << sh
          if not (bt & 128):
            break
          sh += 7
        prev += d
        a_app(prev)
        b_app(b)
    assert len(arr_a) == n_tot
    if is26 and n_hints:
      hints.frombytes(raw[pos : pos + 2 * n_hints])
      if sys.byteorder != "little":
        hints.byteswap()
      assert len(hints) == n_hints
    return arr_a, arr_b, hints
  assert len(raw) % 4 == 0
  a_app, b_app = arr_a.append, arr_b.append
  for off in range(0, len(raw), 4):
    a, b = struct.unpack_from("<hH", raw, off)
    a_app(a); b_app(b)
  return arr_a, arr_b, hints


def _csr_peel_to_2core_dicts(
  row_ptr: array.array,
  col_idx: array.array,
  col_exp: array.array,
  sel_rows: list[int] | range,
  U_tot: int,
  check_recon: bool,
) -> tuple[list[dict[int, tuple[int, int, int, int]]], int]:
  """Fast array('I') 2-core leaf peeling + Pass-D singleton back-sub check before dict SGE."""
  n_sel = len(sel_rows)
  cdeg = array.array("I", [0]) * U_tot
  if isinstance(sel_rows, range) and sel_rows.start == 0 and sel_rows.step == 1 and n_sel == len(row_ptr) - 1:
    sub_ptr, sub_col, sub_exp = row_ptr, col_idx, col_exp
    for c in sub_col:
      cdeg[c] += 1
  else:
    sub_ptr = array.array("I", [0])
    sub_col = array.array("I")
    sub_exp = array.array("b")
    sc_a, se_a, sp_a = sub_col.append, sub_exp.append, sub_ptr.append
    for r in sel_rows:
      for p in range(row_ptr[r], row_ptr[r + 1]):
        c = col_idx[p]
        sc_a(c)
        se_a(col_exp[p])
        cdeg[c] += 1
      sp_a(len(sub_col))

  tot_nnz = len(sub_col)
  cp = array.array("I", [0]) * (U_tot + 1)
  acc = 0
  for c in range(U_tot):
    acc += cdeg[c]
    cp[c + 1] = acc
  cur = array.array("I", cp[:-1])
  cr = array.array("I", [0]) * tot_nnz
  for ri in range(n_sel):
    for p in range(sub_ptr[ri], sub_ptr[ri + 1]):
      c = sub_col[p]
      pos = cur[c]
      cr[pos] = ri
      cur[c] = pos + 1
  del cur

  alive = bytearray([1]) * n_sel
  for ri in range(n_sel):
    if sub_ptr[ri + 1] - sub_ptr[ri] < 2:
      alive[ri] = 0
  sq = array.array("I", (c for c in range(U_tot) if cdeg[c] == 1))
  purge_c = array.array("I") if check_recon else None
  purge_r = array.array("I") if check_recon else None
  qh = 0
  while qh < len(sq):
    c = sq[qh]
    qh += 1
    if cdeg[c] != 1:
      continue
    ri = -1
    for p in range(cp[c], cp[c + 1]):
      rr = cr[p]
      if alive[rr]:
        ri = rr
        break
    if ri < 0:
      continue
    alive[ri] = 0
    if check_recon and purge_c is not None and purge_r is not None:
      purge_c.append(c)
      purge_r.append(ri)
    for p in range(sub_ptr[ri], sub_ptr[ri + 1]):
      cc = sub_col[p]
      d = cdeg[cc] - 1
      cdeg[cc] = d
      if d == 1:
        sq.append(cc)
  del sq

  missing_purge = 0
  if check_recon and purge_c is not None and purge_r is not None:
    known = bytearray(1 if cdeg[c] > 0 else 0 for c in range(U_tot))
    for k in range(len(purge_c) - 1, -1, -1):
      pc, ri = purge_c[k], purge_r[k]
      if known[pc]:
        continue
      if all(cc == pc or known[cc] for cc in (sub_col[p] for p in range(sub_ptr[ri], sub_ptr[ri + 1]))):
        known[pc] = 1
    unk = array.array("H", (sum(1 for p in range(sub_ptr[ri], sub_ptr[ri + 1]) if not known[sub_col[p]]) for ri in range(n_sel)))
    rq = array.array("I", (ri for ri in range(n_sel) if unk[ri] == 1))
    rqh = 0
    while rqh < len(rq):
      ri = rq[rqh]
      rqh += 1
      if unk[ri] != 1:
        continue
      pc = next((sub_col[p] for p in range(sub_ptr[ri], sub_ptr[ri + 1]) if not known[sub_col[p]]), -1)
      if pc >= 0:
        known[pc] = 1
        for p in range(cp[pc], cp[pc + 1]):
          r2 = cr[p]
          unk[r2] -= 1
          if unk[r2] == 1:
            rq.append(r2)
    missing_purge = sum(1 for ri in range(n_sel) if unk[ri] == 1)
    del known, unk, rq
  del cp, cr, cdeg, purge_c, purge_r

  surv_rows: list[array.array] = []
  ep36 = _EXP_P36
  for ri in range(n_sel):
    if alive[ri]:
      s0, s1 = sub_ptr[ri], sub_ptr[ri + 1]
      ents = sorted(
        (sub_col[p] << 36) | (ep36[v] if -32 <= (v := sub_exp[p]) <= 32 else _p36_pack((v, 0, 0, 0)))
        for p in range(s0, s1)
      )
      surv_rows.append(array.array("Q", ents))
  return surv_rows, missing_purge


def _leg165(p: int) -> bool:
  if p in (3, 5, 11):
    return True
  l3 = 1 if (p % 3) == 1 else -1
  l5 = 1 if (p % 5) in (1, 4) else -1
  l11 = 1 if (p % 11) in (1, 3, 4, 5, 9) else -1
  return (l3 * l5 * l11) == 1


_L165_LUT = bytes(1 if (math.gcd(r, 165) == 1 and _leg165(r)) else 0 for r in range(165))


def verify_packed_real_alg_24(
  b85_path: Path,
  Bg: int,
  Bf: int,
  label: str,
  sge_fn,
  rho_fn,
  pois_fn,
  h3_mult: float = 3.50,
  h3_nsw_mult: float = 3.50,
  check_recon: bool = True,
  r_fracs: tuple[float, ...] = (1.0,),
) -> dict | list[dict]:
  _gc.collect()
  raw = lzma.decompress(base64.b85decode(_resolve_asset(b85_path).read_bytes().strip()))
  arr_a, arr_b, hints = _unpack_pairs_24(raw)
  del raw
  R_tot = len(arr_a)
  has_hints = len(hints) > 0

  Bmax = max(Bg, Bf)
  sieve = bytearray([1]) * (Bmax + 1)
  sieve[0:2] = b"\x00\x00"
  for i in range(2, math.isqrt(Bmax) + 1):
    if sieve[i]:
      sieve[i * i : Bmax + 1 : i] = b"\x00" * ((Bmax - i * i) // i + 1)
  ps = array.array("I", (i for i, v in enumerate(sieve) if v))
  del sieve

  amax = max(abs(a) for a in arr_a)
  p_sieve = min(Bmax, max(86000 if has_hints else 5000, 2 * amax + 64))
  g_ps = array.array("I")
  g_poff = array.array("I")
  g_pcnt = bytearray()
  f_ps = array.array("I")
  f_poff = array.array("I")
  f_pcnt = bytearray()
  sm_g_rs: list[tuple[int, int, list[int]]] = []
  sm_f_rs: list[tuple[int, int, list[int]]] = []
  ng = nf = 0
  l165 = _L165_LUT
  qr17 = _QR17
  for p in ps:
    if p <= Bg and p != 2 and l165[p % 165]:
      if p <= p_sieve:
        rs = _roots_24_one(False, p)
        if rs:
          g_ps.append(p); g_poff.append(ng); g_pcnt.append(len(rs)); sm_g_rs.append((p, ng, rs)); ng += len(rs)
      else:
        g_ps.append(p); g_poff.append(ng); g_pcnt.append(2); ng += 2
    elif p in (3, 5, 11) and p <= Bg:
      rs = _roots_24_one(False, p)
      if rs:
        g_ps.append(p); g_poff.append(ng); g_pcnt.append(len(rs)); sm_g_rs.append((p, ng, rs)); ng += len(rs)
    if p <= Bf and (p == 2 or (p % 17) in qr17):
      if p <= p_sieve:
        rs = _roots_24_one(True, p)
        if rs:
          f_ps.append(p); f_poff.append(nf); f_pcnt.append(len(rs)); sm_f_rs.append((p, nf, rs)); nf += len(rs)
      else:
        p7 = p & 7
        if p7 in (3, 5):
          f_ps.append(p); f_poff.append(nf); f_pcnt.append(2); nf += 2
        elif p7 == 7:
          y = pow(17, (p + 1) >> 2, p)
          z1 = ((5 + y) * ((p + 1) >> 1)) % p
          if z1 == 0 or pow(z1, (p - 1) >> 1, p) == 1:
            c = 2 if z1 == 0 else 4
            f_ps.append(p); f_poff.append(nf); f_pcnt.append(c); nf += c
        else:
          ys = _modsqrt(17, p)
          z1 = ((5 + ys[0]) * ((p + 1) >> 1)) % p
          if z1 == 0 or pow(z1, (p - 1) >> 1, p) == 1:
            c = 2 if z1 == 0 else 4
            f_ps.append(p); f_poff.append(nf); f_pcnt.append(c); nf += c
  del ps
  U_real = ng + nf

  gcd = math.gcd
  log2 = math.log2
  rem_g = array.array("Q", [0]) * R_tot
  rem_f = [0] * R_tot
  b_max_v = max(arr_b)
  b_cnt = array.array("I", [0]) * (b_max_v + 2)
  s_lg = s_lf = 0.0
  for i in range(R_tot):
    a, b = arr_a[i], arr_b[i]
    assert a != 0 and b >= 1 and gcd(-a if a < 0 else a, b) == 1
    b2, a2 = b * b, a * a
    vg = abs(-41 * b2 - a * b + a2)
    vf = abs(2 * b2 * b2 - 5 * a2 * b2 + a2 * a2)
    assert vg > 1 and vf > 1
    rem_g[i] = vg; rem_f[i] = vf
    s_lg += log2(vg); s_lf += log2(vf)
    b_cnt[b] += 1
  b_ptr = array.array("I", [0]) * (b_max_v + 2)
  acc_b = 0
  for b in range(1, b_max_v + 1):
    b_ptr[b] = acc_b
    acc_b += b_cnt[b]
  b_ptr[b_max_v + 1] = acc_b
  b_cur = array.array("I", b_ptr[:-1])
  b_ord = array.array("I", [0]) * R_tot
  for i in range(R_tot):
    b = arr_b[i]
    pos = b_cur[b]
    b_ord[pos] = i
    b_cur[b] = pos + 1
  del b_cnt, b_cur

  hit_r = array.array("I")
  hit_c = array.array("I")
  hit_e = array.array("b")
  r_deg = bytearray(R_tot)
  hr_a, hc_a, he_a = hit_r.append, hit_c.append, hit_e.append
  width = 2 * amax + 1
  pos_map = array.array("i", [-1]) * width

  for b in range(1, b_max_v + 1):
    bs0, bs1 = b_ptr[b], b_ptr[b + 1]
    if bs0 == bs1:
      continue
    for bp in range(bs0, bs1):
      idx = b_ord[bp]
      pos_map[arr_a[idx] + amax] = idx
    for p, off, rs in sm_g_rs:
      if b % p == 0:
        continue
      if p <= width:
        for k, r in enumerate(rs):
          col = off + k
          for x in range((r * b + amax) % p, width, p):
            idx = pos_map[x]
            if idx >= 0:
              tv = rem_g[idx]; e = 0
              while tv % p == 0:
                tv //= p; e += 1
              if e:
                rem_g[idx] = tv; hr_a(idx); hc_a(col); he_a(e); r_deg[idx] += 1
      else:
        for k, r in enumerate(rs):
          x = (r * b + amax) % p
          if x < width and (idx := pos_map[x]) >= 0:
            tv = rem_g[idx]; e = 0
            while tv % p == 0:
              tv //= p; e += 1
            if e:
              rem_g[idx] = tv; hr_a(idx); hc_a(off + k); he_a(e); r_deg[idx] += 1
    for p, off, rs in sm_f_rs:
      if b % p == 0:
        continue
      if p <= width:
        for k, r in enumerate(rs):
          col = ng + off + k
          for x in range((r * b + amax) % p, width, p):
            idx = pos_map[x]
            if idx >= 0:
              tv2 = rem_f[idx]; e = 0
              while tv2 % p == 0:
                tv2 //= p; e += 1
              if e:
                rem_f[idx] = tv2; hr_a(idx); hc_a(col); he_a(-e); r_deg[idx] += 1
      else:
        for k, r in enumerate(rs):
          x = (r * b + amax) % p
          if x < width and (idx := pos_map[x]) >= 0:
            tv2 = rem_f[idx]; e = 0
            while tv2 % p == 0:
              tv2 //= p; e += 1
            if e:
              rem_f[idx] = tv2; hr_a(idx); hc_a(ng + off + k); he_a(-e); r_deg[idx] += 1
    for bp in range(bs0, bs1):
      pos_map[arr_a[b_ord[bp]] + amax] = -1
  del pos_map, b_ptr, b_ord, sm_g_rs, sm_f_rs

  bl_p = bisect.bisect_left
  n_gp, n_fp = len(g_ps), len(f_ps)
  hpos, n_h = 0, len(hints)
  for i in range(R_tot):
    tv = rem_g[i]
    if tv > 1:
      a_i, b_i = arr_a[i], arr_b[i]
      if tv <= Bg:
        gi = bl_p(g_ps, tv)
        assert gi < n_gp and g_ps[gi] == tv
        r = (a_i * pow(b_i, -1, tv)) % tv
        assert (-41 - r + r * r) % tv == 0
        slot = 0 if (g_pcnt[gi] == 1 or r <= (1 - r) % tv) else 1
        hr_a(i); hc_a(g_poff[gi] + slot); he_a(1); r_deg[i] += 1
      elif has_hints:
        cg: dict[int, int] = {}
        while tv > Bg:
          gi = hints[hpos]; hpos += 1
          assert gi < n_gp
          p = g_ps[gi]
          assert tv % p == 0
          tv //= p; cg[gi] = cg.get(gi, 0) + 1
        gi = bl_p(g_ps, tv)
        assert gi < n_gp and g_ps[gi] == tv
        cg[gi] = cg.get(gi, 0) + 1
        for g_idx, e in cg.items():
          p = g_ps[g_idx]
          r = (a_i * pow(b_i, -1, p)) % p
          assert (-41 - r + r * r) % p == 0
          slot = 0 if (g_pcnt[g_idx] == 1 or r <= (1 - r) % p) else 1
          hr_a(i); hc_a(g_poff[g_idx] + slot); he_a(e); r_deg[i] += 1
      else:
        for p, e in _split_smooth_cof(tv, Bg):
          gi = bl_p(g_ps, p)
          assert gi < n_gp and g_ps[gi] == p
          r = (a_i * pow(b_i, -1, p)) % p
          assert (-41 - r + r * r) % p == 0
          slot = 0 if (g_pcnt[gi] == 1 or r <= (1 - r) % p) else 1
          hr_a(i); hc_a(g_poff[gi] + slot); he_a(e); r_deg[i] += 1
    tv2 = rem_f[i]
    if tv2 > 1:
      a_i, b_i = arr_a[i], arr_b[i]
      if tv2 <= Bf:
        fi = bl_p(f_ps, tv2)
        assert fi < n_fp and f_ps[fi] == tv2
        r = (a_i * pow(b_i, -1, tv2)) % tv2
        r2 = (r * r) % tv2
        assert (2 - 5 * r2 + r2 * r2) % tv2 == 0
        slot = (0 if 2 * r < tv2 else 1) if f_pcnt[fi] == 2 else ((0 if 2 * r < tv2 else 2) + (0 if r2 < (5 - r2) % tv2 else 1))
        hr_a(i); hc_a(ng + f_poff[fi] + slot); he_a(-1); r_deg[i] += 1
      elif has_hints:
        cf: dict[int, int] = {}
        while tv2 > Bf:
          fi = hints[hpos]; hpos += 1
          assert fi < n_fp
          p = f_ps[fi]
          assert tv2 % p == 0
          tv2 //= p; cf[fi] = cf.get(fi, 0) + 1
        fi = bl_p(f_ps, tv2)
        assert fi < n_fp and f_ps[fi] == tv2
        cf[fi] = cf.get(fi, 0) + 1
        for p_fi, e in cf.items():
          p = f_ps[p_fi]
          r = (a_i * pow(b_i, -1, p)) % p
          r2 = (r * r) % p
          assert (2 - 5 * r2 + r2 * r2) % p == 0
          slot = (0 if 2 * r < p else 1) if f_pcnt[p_fi] == 2 else ((0 if 2 * r < p else 2) + (0 if r2 < (5 - r2) % p else 1))
          hr_a(i); hc_a(ng + f_poff[p_fi] + slot); he_a(-e); r_deg[i] += 1
      else:
        for p, e in _split_smooth_cof(tv2, Bf):
          p_fi = bl_p(f_ps, p)
          assert p_fi < n_fp and f_ps[p_fi] == p
          r = (a_i * pow(b_i, -1, p)) % p
          r2 = (r * r) % p
          assert (2 - 5 * r2 + r2 * r2) % p == 0
          slot = (0 if 2 * r < p else 1) if f_pcnt[p_fi] == 2 else ((0 if 2 * r < p else 2) + (0 if r2 < (5 - r2) % p else 1))
          hr_a(i); hc_a(ng + f_poff[p_fi] + slot); he_a(-e); r_deg[i] += 1
    assert r_deg[i] >= 2
  assert hpos == n_h
  del arr_a, arr_b, hints, rem_g, rem_f, g_poff, f_poff
  tot_nnz = len(hit_r)
  row_ptr = array.array("I", [0]) * (R_tot + 1)
  acc_p = 0
  for i in range(R_tot):
    acc_p += r_deg[i]
    row_ptr[i + 1] = acc_p
  cur_p = array.array("I", row_ptr[:-1])
  col_idx = array.array("I", [0]) * tot_nnz
  col_exp = array.array("b", [0]) * tot_nnz
  for k in range(tot_nnz):
    ri = hit_r[k]
    pos = cur_p[ri]
    col_idx[pos] = hit_c[k]
    col_exp[pos] = hit_e[k]
    cur_p[ri] = pos + 1
  del hit_r, hit_c, hit_e, cur_p, r_deg
  _gc.collect()

  logBg, logBf = math.log(Bg), math.log(Bf)
  ug_r = (s_lg / R_tot) / math.log2(Bg)
  uf_r = (s_lf / R_tot) / math.log2(Bf)
  r0g, r0f = rho_fn(ug_r), rho_fn(uf_r)
  _rc: dict[int, float] = {}

  def _rf(u: float) -> float:
    k = int(round(u * 2000.0))
    v = _rc.get(k)
    if v is None:
      v = rho_fn(u); _rc[k] = v
    return v

  wg_d = array.array("d")
  wf_d = array.array("d")
  sum_wg = sum_wf = 0.0
  for gi, p in enumerate(g_ps):
    c = g_pcnt[gi]
    w = (1.0 / p) * (_rf(max(0.0, ug_r - math.log(p) / logBg)) / r0g)
    for _ in range(c):
      wg_d.append(w)
    sum_wg += c * w
  for fi, p in enumerate(f_ps):
    c = f_pcnt[fi]
    w = (1.0 / p) * (_rf(max(0.0, uf_r - math.log(p) / logBf)) / r0f)
    for _ in range(c):
      wf_d.append(w)
    sum_wf += c * w
  del g_ps, f_ps, g_pcnt, f_pcnt
  _gc.collect()

  BSZ = 256
  wg_bmax = array.array("d", (max(wg_d[i : i + BSZ]) for i in range(512, len(wg_d), BSZ)))
  wf_bmax = array.array("d", (max(wf_d[i : i + BSZ]) for i in range(512, len(wf_d), BSZ)))

  def _syn_2core_dicts(R_sub: int, sgd: float, sfd: float, sd: int, free_w: bool = False) -> list[dict]:
    nonlocal wg_d, wf_d, wg_bmax, wf_bmax
    rg = random.Random(sd)
    rr, mexp, msqrt, rsam = rg.random, math.exp, math.sqrt, rg.sample
    s_deg = array.array("I", [0]) * R_sub
    e_r = array.array("I")
    e_c = array.array("I")
    er_a, ec_a = e_r.append, e_c.append
    stamp = array.array("I", [0]) * R_sub
    tag = 0
    rm1 = R_sub - 1
    for off, ws, wbmax, sc in ((0, wg_d, wg_bmax, sgd), (ng, wf_d, wf_bmax, sfd)):
      n_ws = len(ws)
      head = min(512, n_ws)
      for c_i in range(head):
        w = ws[c_i] * sc
        lam = R_sub * (0.90 if w > 0.90 else w)
        if lam <= 0.0:
          continue
        if lam < 22.0:
          u = rr(); p0 = mexp(-lam)
          if u < p0:
            continue
          k, p_i, s_i = 0, p0, p0
          while s_i < u and k < R_sub:
            k += 1; p_i *= lam / k; s_i += p_i
        else:
          k = min(R_sub, max(0, round(rg.gauss(lam, msqrt(lam)))))
        if k == 1:
          r0 = int(rr() * R_sub)
          er_a(r0); ec_a(off + c_i); s_deg[r0] += 1
        elif k == 2:
          r0 = int(rr() * R_sub); r1 = int(rr() * rm1)
          if r1 >= r0:
            r1 += 1
          col = off + c_i
          er_a(r0); ec_a(col); s_deg[r0] += 1
          er_a(r1); ec_a(col); s_deg[r1] += 1
        elif k <= (R_sub >> 1):
          col = off + c_i; tag += 1
          for _ in range(k):
            r0 = int(rr() * R_sub)
            while stamp[r0] == tag:
              r0 = int(rr() * R_sub)
            stamp[r0] = tag
            er_a(r0); ec_a(col); s_deg[r0] += 1
        else:
          col = off + c_i
          for r0 in rsam(range(R_sub), k):
            er_a(r0); ec_a(col); s_deg[r0] += 1
      for bi, b0 in enumerate(range(512, n_ws, BSZ)):
        b1 = min(n_ws, b0 + BSZ)
        blen = b1 - b0
        w_mx = wbmax[bi] * sc
        lam_mx = R_sub * (0.90 if w_mx > 0.90 else w_mx)
        if lam_mx <= 0.0:
          continue
        K_blk = pois_fn(blen * lam_mx, rg)
        if K_blk <= 0:
          continue
        col_hits: dict[int, int] = {}
        for _ in range(K_blk):
          c_i = b0 + int(rr() * blen)
          w_c = ws[c_i] * sc
          lam_c = R_sub * (0.90 if w_c > 0.90 else w_c)
          if lam_c >= lam_mx or rr() * lam_mx < lam_c:
            col_hits[c_i] = col_hits.get(c_i, 0) + 1
        for c_i, k in col_hits.items():
          if k > R_sub:
            k = R_sub
          if k == 1:
            r0 = int(rr() * R_sub)
            er_a(r0); ec_a(off + c_i); s_deg[r0] += 1
          elif k == 2:
            r0 = int(rr() * R_sub); r1 = int(rr() * rm1)
            if r1 >= r0:
              r1 += 1
            col = off + c_i
            er_a(r0); ec_a(col); s_deg[r0] += 1
            er_a(r1); ec_a(col); s_deg[r1] += 1
          else:
            col = off + c_i; tag += 1
            for _ in range(k):
              r0 = int(rr() * R_sub)
              while stamp[r0] == tag:
                r0 = int(rr() * R_sub)
              stamp[r0] = tag
              er_a(r0); ec_a(col); s_deg[r0] += 1
    del stamp
    if free_w:
      wg_d = wf_d = wg_bmax = wf_bmax = array.array("d")
    s_ptr = array.array("I", [0]) * (R_sub + 1)
    acc = 0
    for r0 in range(R_sub):
      acc += s_deg[r0]
      s_ptr[r0 + 1] = acc
    cur = array.array("I", s_ptr[:-1])
    s_col = array.array("I", [0]) * acc
    cdeg = array.array("I", [0]) * U_real
    for i in range(acc):
      r0 = e_r[i]
      pos = cur[r0]
      c0 = e_c[i]
      s_col[pos] = c0
      cur[r0] = pos + 1
      cdeg[c0] += 1
    del e_r, e_c, cur, s_deg
    cp = array.array("I", [0]) * (U_real + 1)
    ac2 = 0
    for c0 in range(U_real):
      ac2 += cdeg[c0]
      cp[c0 + 1] = ac2
    cur2 = array.array("I", cp[:-1])
    cr = array.array("I", [0]) * ac2
    for r0 in range(R_sub):
      for p in range(s_ptr[r0], s_ptr[r0 + 1]):
        c0 = s_col[p]
        pos = cur2[c0]
        cr[pos] = r0
        cur2[c0] = pos + 1
    del cur2
    alive = bytearray(1 if (s_ptr[r0 + 1] - s_ptr[r0]) >= 2 else 0 for r0 in range(R_sub))
    sq = array.array("I", (c0 for c0 in range(U_real) if cdeg[c0] == 1))
    qh = 0
    while qh < len(sq):
      c0 = sq[qh]
      qh += 1
      if cdeg[c0] != 1:
        continue
      ri = -1
      for p in range(cp[c0], cp[c0 + 1]):
        rr0 = cr[p]
        if alive[rr0]:
          ri = rr0
          break
      if ri < 0:
        continue
      alive[ri] = 0
      for p in range(s_ptr[ri], s_ptr[ri + 1]):
        cc = s_col[p]
        d = cdeg[cc] - 1
        cdeg[cc] = d
        if d == 1:
          sq.append(cc)
    del cp, cr, cdeg, sq
    _gc.collect()
    u12_p = _U12_P36
    out_rows: list[array.array] = []
    for r0 in range(R_sub):
      if alive[r0]:
        s0, s1 = s_ptr[r0], s_ptr[r0 + 1]
        # Deduplicate rare block-sampling collisions on same (r0, col)
        cs = sorted({s_col[p] for p in range(s0, s1)})
        if len(cs) >= 2:
          out_rows.append(array.array("Q", ((c0 << 36) | u12_p[int(rr() * 12)] for c0 in cs)))
    return out_rows

  out_list = []
  n_rfs = len(r_fracs)
  for rfi, rf in enumerate(r_fracs):
    is_last = (rfi == n_rfs - 1)
    R_sub = R_tot if rf >= 0.9999 else min(R_tot, int(round(rf * U_real)))
    sel = range(R_tot) if R_sub == R_tot else random.Random(20261210 + R_sub).sample(range(R_tot), R_sub)
    cnt_g = cnt_f = 0
    for r in sel:
      for p in range(row_ptr[r], row_ptr[r + 1]):
        if col_idx[p] < ng:
          cnt_g += 1
        else:
          cnt_f += 1
    mg, mf = cnt_g / R_sub, cnt_f / R_sub
    sgd, sfd = mg / sum_wg, mf / sum_wf
    surv_real, miss_p = _csr_peel_to_2core_dicts(
      row_ptr, col_idx, col_exp, sel, U_real, check_recon=(check_recon and R_sub == R_tot)
    )
    assert miss_p == 0
    if is_last:
      row_ptr = col_idx = array.array("I")
      col_exp = array.array("b")
      _gc.collect()
    sr = sge_fn(surv_real, w_tgt=24, surplus=6, check_recon=(check_recon and R_sub == R_tot))
    del surv_real
    _gc.collect()
    n_dz = 1 if U_real > 30_000 else 2
    sdz = [
      sge_fn(_syn_2core_dicts(R_sub, sgd, sfd, 2000 + sd, free_w=(is_last and sd == n_dz - 1)), w_tgt=24, surplus=6)
      for sd in range(n_dz)
    ]
    dz_cl = sum(x["c_live"] for x in sdz) / float(n_dz)
    dz_rw = sum(x["rows"] for x in sdz) / float(n_dz)
    dz_nw = sum(x["rows"] * x["W_row_exp"] for x in sdz) / float(n_dz)
    rcl = sr["c_live"] / max(1.0, dz_cl)
    rrw = sr["rows"] / max(1.0, dz_rw)
    rnw = (sr["rows"] * sr["W_row_exp"]) / max(1.0, dz_nw)
    assert sr["missing_recon"] == 0 and sr["fin_surp"] == 6
    assert rcl <= h3_mult and rrw <= h3_mult and rnw <= h3_nsw_mult and sr["W_row_exp"] <= 25.2
    out_list.append({
      "deg": label, "Bg": Bg, "Bf": Bf, "U_real": U_real,
      "u_g": round(ug_r, 3), "u_f": round(uf_r, 3),
      "R_over_U": round(R_sub / U_real, 4), "R_sub": R_sub,
      "real_c_live": sr["c_live"], "real_rows": sr["rows"], "real_W_exp": sr["W_row_exp"],
      "dick_z12_c_live_mean": round(dz_cl, 2), "dick_z12_rows_mean": round(dz_rw, 2),
      "real_over_dick_z12_cols": round(rcl, 4), "real_over_dick_z12_rows": round(rrw, 4),
      "real_over_dick_z12_NW": round(rnw, 4),
    })
    del sdz
    _gc.collect()

  del row_ptr, col_idx, col_exp, wg_d, wf_d
  _gc.collect()
  return out_list[0] if len(r_fracs) == 1 else out_list


def _fast_fb_hiu49(B: int) -> list[tuple[int, int]]:
  sieve = bytearray([1]) * (B + 1)
  sieve[0:2] = b"\x00\x00"
  for i in range(2, math.isqrt(B) + 1):
    if sieve[i]:
      sieve[i * i : B + 1 : i] = b"\x00" * ((B - i * i) // i + 1)
  cols: list[tuple[int, int]] = []
  for p in (i for i, v in enumerate(sieve) if v):
    if p == 2:
      cols.append((2, -1))
    elif p == 3:
      cols.extend([(3, -1), (3, 1), (3, 2)])
    else:
      inv6 = pow(6, -1, p)
      rs = set()
      for y in _modsqrt(883, p):
        for z in (((23 + y) * inv6) % p, ((23 - y) * inv6) % p):
          for x in _modsqrt(z, p):
            assert (6 * pow(x, 4, p) - 46 * x * x - 59) % p == 0
            rs.add(x)
      for x in sorted(rs):
        cols.append((p, x))
  return cols


def verify_packed_real_alg_24_hiu(
  b85_path: Path, Bg: int, Bf: int, label: str, sge_fn, rho_fn, pois_fn,
  h3_mult: float = 3.50, h3_nsw_mult: float = 3.50, check_recon: bool = True,
) -> dict:
  raw = lzma.decompress(base64.b85decode(b"".join(_resolve_asset(b85_path).read_bytes().split())))
  assert len(raw) % 6 == 0
  pairs = [struct.unpack_from("<iH", raw, off) for off in range(0, len(raw), 6)]
  _, gp_m, _, _, _, _ = _fast_fb_24_lazy(Bg, 2, eager_upto=Bg)
  gc = [(p, r) for p, (_, rs) in sorted(gp_m.items()) if rs for r in rs]
  fc = _fast_fb_hiu49(Bf)
  ng, nf = len(gc), len(fc)
  U_real = ng + nf
  gp: dict[int, list[tuple[int, int]]] = collections.defaultdict(list)
  fp: dict[int, list[tuple[int, int]]] = collections.defaultdict(list)
  for i, (p, r) in enumerate(gc):
    gp[p].append((i, r))
  for j, (p, r) in enumerate(fc):
    fp[p].append((j, r))
  sp_g = [p for p in sorted(gp) if p <= 120]
  sp_f = [p for p in sorted(fp) if p <= 120]
  gcd = math.gcd
  ec = _EXP12_CACHE
  rels: list[dict[int, tuple[int, int, int, int]]] = []
  s_lg = s_lf = 0.0
  for a, b in pairs:
    assert a != 0 and b >= 1 and gcd(abs(a), b) == 1
    vg = abs(-41 * b * b - a * b + a * a)
    vf = abs(6 * (a ** 4) - 46 * (a * a) * (b * b) - 59 * (b ** 4))
    assert vg > 1 and vf > 1
    row: dict[int, tuple[int, int, int, int]] = {}
    for off, tv0, pmap, sp_s, B_s, sgn in ((0, vg, gp, sp_g, Bg, 1), (ng, vf, fp, sp_f, Bf, -1)):
      tv = tv0
      for p in sp_s:
        if tv == 1 or p * p > tv:
          break
        if tv % p == 0:
          r = -1 if b % p == 0 else (a * pow(b, -1, p)) % p
          for ci, tr in pmap[p]:
            if tr == r:
              e = 0
              while tv % p == 0:
                tv //= p; e += 1
              row[off + ci] = ec.get(sgn * e, (sgn * e, 0, 0, 0))
              break
      if tv > 1:
        cofs = ((tv, 1),) if tv <= B_s else _split_smooth_cof(tv, B_s)
        for p, e in cofs:
          assert p in pmap
          r = -1 if b % p == 0 else (a * pow(b, -1, p)) % p
          hit = False
          for ci, tr in pmap[p]:
            if tr == r:
              se = sgn * e
              row[off + ci] = ec.get(se, (se, 0, 0, 0))
              hit = True; break
          assert hit
    rels.append(row)
    s_lg += math.log2(vg)
    s_lf += math.log2(vf)
  R_tot = len(rels)
  logBg, logBf = math.log(Bg), math.log(Bf)
  ug_r = (s_lg / R_tot) / math.log2(Bg)
  uf_r = (s_lf / R_tot) / math.log2(Bf)
  assert uf_r >= 4.80
  r0g, r0f = rho_fn(ug_r), rho_fn(uf_r)
  wg_d = [(1.0 / p) * (rho_fn(max(0.0, ug_r - math.log(p) / logBg)) / r0g) for p, _ in gc]
  wf_d = [(1.0 / p) * (rho_fn(max(0.0, uf_r - math.log(p) / logBf)) / r0f) for p, _ in fc]
  mg = sum(sum(1 for c in r if c < ng) for r in rels) / R_tot
  mf = sum(sum(1 for c in r if c >= ng) for r in rels) / R_tot
  sgd, sfd = mg / sum(wg_d), mf / sum(wf_d)

  def _syn(w_g: list[float], w_f: list[float], sd: int) -> list[dict]:
    rg = random.Random(sd)
    rr = rg.random
    rows: list[dict] = [{} for _ in range(R_tot)]
    st = array.array("I", [0]) * R_tot
    tg = 0
    for base_c, ws in ((0, w_g), (ng, w_f)):
      for j, w in enumerate(ws):
        cnt = min(R_tot, pois_fn(R_tot * min(0.90, w), rg))
        if cnt:
          col = base_c + j
          if cnt == 1:
            rows[int(rr() * R_tot)][col] = U12[int(rr() * 12)]
          elif cnt <= (R_tot >> 1):
            tg += 1
            for _ in range(cnt):
              r0 = int(rr() * R_tot)
              while st[r0] == tg:
                r0 = int(rr() * R_tot)
              st[r0] = tg
              rows[r0][col] = U12[int(rr() * 12)]
          else:
            for r0 in rg.sample(range(R_tot), cnt):
              rows[r0][col] = U12[int(rr() * 12)]
    return [r for r in rows if len(r) >= 2]

  sr = sge_fn(rels, w_tgt=24, surplus=6, check_recon=check_recon)
  sdz = [sge_fn(_syn([w * sgd for w in wg_d], [w * sfd for w in wf_d], 2000 + sd), w_tgt=24, surplus=6) for sd in range(2)]
  dz_cl = sum(x["c_live"] for x in sdz) / 2.0
  dz_rw = sum(x["rows"] for x in sdz) / 2.0
  dz_nw = sum(x["rows"] * x["W_row_exp"] for x in sdz) / 2.0
  rcl, rrw = sr["c_live"] / max(1.0, dz_cl), sr["rows"] / max(1.0, dz_rw)
  rnw = (sr["rows"] * sr["W_row_exp"]) / max(1.0, dz_nw)
  assert sr["missing_recon"] == 0 and sr["fin_surp"] == 6 and rcl <= h3_mult and rrw <= h3_mult and rnw <= h3_nsw_mult
  return {
    "deg": label, "Bg": Bg, "Bf": Bf, "U_real": U_real,
    "u_g": round(ug_r, 3), "u_f": round(uf_r, 3),
    "R_over_U": round(R_tot / U_real, 4), "R_sub": R_tot,
    "real_c_live": sr["c_live"], "real_rows": sr["rows"], "real_W_exp": sr["W_row_exp"],
    "dick_z12_c_live_mean": round(dz_cl, 2), "dick_z12_rows_mean": round(dz_rw, 2),
    "real_over_dick_z12_cols": round(rcl, 4), "real_over_dick_z12_rows": round(rrw, 4),
    "real_over_dick_z12_NW": round(rnw, 4),
  }


def gen_filtsim_z12_rows(
  Up: int,
  rseed: int,
  rho_fn,
  pois_fn,
  exc: float = 0.11,
  lf: float = 80.25,
  lg: float = 79.75,
  nf: float = 514.2,
  ng: float = 660.3,
  t_mid_lo: float = 0.68,
  t_dense: float = 0.80,
) -> tuple[list[dict[int, tuple[int, int, int, int]]], dict]:
  """H_39 coupled_2d_np_row_rejection Z[zeta_12] generator with explicit [0.68, 0.80] middle-prime
  columns + exact h_omit conservation + within-relation smooth-norm factor-size sum budget."""
  rng = random.Random(rseed)
  n_rels = max(24, int(round(exc * Up)))
  LN2 = math.log(2.0)
  uf, ug = nf / lf, ng / lg
  pf_s, pg_s, sbf, sbg, slack_g, q_step = 0.805 * lf, 0.805 * lg, 360.0, 360.0, 180.0, 3.20
  delta_jw = int(round((nf - 224.0) / q_step))
  _rc: dict[int, float] = {}

  def _rf(u: float) -> float:
    k = int(round(u * 2000.0))
    v = _rc.get(k)
    if v is None:
      v = rho_fn(u)
      _rc[k] = v
    return v

  def _li(b: float) -> float:
    y = b * LN2
    return (math.exp(y) / y) * (1.0 + 1.0 / y + 2.51 / (y * y))

  rf0, rg0 = _rf(uf), _rf(ug)
  LiBf, LiBg = _li(lf), _li(lg)
  LiBs = LiBf + LiBg
  Up_f = int(round(Up * LiBf / LiBs))
  Up_g = Up - Up_f
  lsmall = min(0.45 * min(lf, lg), max(6.0, math.log2(max(16.0, n_rels) / 4000.0) + math.log2(6.0)))
  ps = [p for p in range(2, int(2.0 ** lsmall) + 1) if all(p % d for d in range(2, math.isqrt(p) + 1))][::12]
  tlo_f = max(t_mid_lo, lsmall / lf)
  tlo_g = max(t_mid_lo, lsmall / lg)
  M_mid_f = max(1, int(round(Up_f * max(0.0, _li(t_dense * lf) - _li(tlo_f * lf)) / LiBf)))
  M_mid_g = max(1, int(round(Up_g * max(0.0, _li(t_dense * lg) - _li(tlo_g * lg)) / LiBg)))
  h_omit = max(1, int(math.ceil(Up_f * (_li(tlo_f * lf) / LiBf) + Up_g * (_li(tlo_g * lg) / LiBg))))

  def _inv_li(target: float, lo_b: float, hi_b: float) -> float:
    a, b = lo_b, hi_b
    for _ in range(26):
      m = 0.5 * (a + b)
      if _li(m) < target:
        a = m
      else:
        b = m
    return 0.5 * (a + b)

  col_lams = array.array("d")
  col_lb = array.array("d")
  col_sd = bytearray()
  rr = rng.random
  for n_s, b_lo, b_hi, u_s, L_s, r0_s, sd in (
    (Up_f, t_dense * lf, lf, uf, lf, rf0, 0),
    (Up_g, t_dense * lg, lg, ug, lg, rg0, 1),
    (M_mid_f, tlo_f * lf, t_dense * lf, uf, lf, rf0, 0),
    (M_mid_g, tlo_g * lg, t_dense * lg, ug, lg, rg0, 1),
  ):
    ir0 = exc * LiBs / r0_s
    li0 = _li(b_lo)
    span = max(0.0, _li(b_hi) - li0)
    # 256-point LUT for O(1) quantile inversion
    lut_n = min(256, max(4, n_s))
    lb_lut = [_inv_li(li0 + (k / lut_n) * span, b_lo, b_hi) for k in range(lut_n + 1)]
    for i in range(n_s):
      pos = ((i + 0.5) * lut_n) / n_s
      bi = min(lut_n - 1, int(pos))
      if bi == 0:
        lb = _inv_li(li0 + ((i + 0.5) / n_s) * span, b_lo, lb_lut[1])
      else:
        fr = pos - bi
        lb = lb_lut[bi] + fr * (lb_lut[bi + 1] - lb_lut[bi])
      col_lams.append(min(0.90 * n_rels, ir0 * _rf(max(0.0, u_s - lb / L_s)) / math.exp(lb * LN2)))
      col_lb.append(lb)
      col_sd.append(sd)

  n_sparse = len(col_lams)
  p_keep_est = 0.42
  inv_q = 1.0 / q_step
  rows: list[dict[int, tuple[int, int, int, int]]] = [{} for _ in range(n_rels)]

  while True:
    nr_raw = max(n_rels, int(math.ceil(n_rels / p_keep_est)))
    sc_raw = nr_raw / n_rels
    row_bf55 = array.array("f", [0.0]) * nr_raw
    row_bg55 = array.array("f", [0.0]) * nr_raw
    row_sf = array.array("f", [0.0]) * nr_raw
    row_sg = array.array("f", [0.0]) * nr_raw
    row_wsg = array.array("h", [0]) * nr_raw
    sp_r = array.array("I")
    sp_c = array.array("I")
    spr_a, spc_a = sp_r.append, sp_c.append
    st_raw = array.array("I", [0]) * nr_raw
    tg_raw = 0
    for c in range(n_sparse):
      lam = min(0.90 * nr_raw, col_lams[c] * sc_raw)
      if lam <= 0.0:
        continue
      if lam < 22.0:
        u = rr()
        p0 = math.exp(-lam)
        if u < p0:
          continue
        k, p_i, s_i = 0, p0, p0
        while s_i < u and k < nr_raw:
          k += 1
          p_i *= lam / k
          s_i += p_i
      else:
        k = min(nr_raw, max(0, round(rng.gauss(lam, math.sqrt(lam)))))
      if k <= 0:
        continue
      sd = col_sd[c]
      lb_c = col_lb[c]
      is_u55 = lb_c > (pf_s if sd == 0 else pg_s)
      w_q = int(round(lb_c * inv_q))
      if k == 1:
        r_id = int(rr() * nr_raw)
        if sd == 0:
          row_sf[r_id] += lb_c
          if is_u55:
            row_bf55[r_id] += lb_c
        else:
          row_sg[r_id] += lb_c; row_wsg[r_id] += w_q
          if is_u55:
            row_bg55[r_id] += lb_c
        spr_a(r_id); spc_a(c)
      else:
        tg_raw += 1
        for _ in range(k):
          r_id = int(rr() * nr_raw)
          while st_raw[r_id] == tg_raw:
            r_id = int(rr() * nr_raw)
          st_raw[r_id] = tg_raw
          if sd == 0:
            row_sf[r_id] += lb_c
            if is_u55:
              row_bf55[r_id] += lb_c
          else:
            row_sg[r_id] += lb_c; row_wsg[r_id] += w_q
            if is_u55:
              row_bg55[r_id] += lb_c
          spr_a(r_id); spc_a(c)
    del st_raw

    surv: list[int] = []
    rg_g, m_sq = rng.gauss, math.sqrt
    for r_id in range(nr_raw):
      if row_bf55[r_id] > sbf or row_bg55[r_id] > sbg:
        continue
      z1, z2 = rg_g(0.0, 1.0), rg_g(0.0, 1.0)
      z3, z4 = rg_g(0.0, 1.0), rg_g(0.0, 1.0)
      z5, z6 = rg_g(0.0, 1.0), rg_g(0.0, 1.0)
      ng_r = ng + 11.85 * z1
      nf_r = nf + 15.90 * (0.31 * z1 + 0.9507 * z2)
      rf_m = nf_r - row_sf[r_id]
      rg_m = ng_r - row_sg[r_id]
      if rf_m < 38.0 or rg_m < 38.0:
        continue
      srf, srg = m_sq(rf_m), m_sq(rg_m)
      bsm_f = max(0.0, (-1.0 + 4.65 * srf) + (5.0 + 1.18 * srf) * z3)
      bsm_g = max(0.0, (-1.0 + 4.65 * srg) + (5.0 + 1.18 * srg) * z4)
      if rf_m < bsm_f + 38.0 or rg_m < bsm_g + 38.0:
        continue
      sv_g = rg_m - bsm_g
      sv_f = rf_m - bsm_f
      tgu = max(80, int(round((ng_r - slack_g) * inv_q)))
      sg_u8 = row_wsg[r_id] + int(math.floor(sv_g * inv_q + m_sq(sv_g / 384.0) * z6 + 0.5))
      sf_u8 = int(round(row_sf[r_id] * inv_q)) + int(math.floor(sv_f * inv_q + m_sq(sv_f / 384.0) * z5 + 0.5))
      if sg_u8 >= tgu and (sf_u8 + sg_u8) >= (tgu + delta_jw):
        surv.append(r_id)
        if len(surv) == n_rels:
          break

    keep_frac = len(surv) / max(1, r_id + 1)
    del row_bf55, row_bg55, row_sf, row_sg, row_wsg
    if len(surv) >= n_rels:
      raw_to_surv = array.array("i", [-1]) * nr_raw
      for idx_s, r0 in enumerate(surv):
        raw_to_surv[r0] = idx_s
      for i in range(len(sp_r)):
        sr = raw_to_surv[sp_r[i]]
        if sr >= 0:
          rows[sr][sp_c[i]] = U12[int(rr() * 12)]
      del sp_r, sp_c, raw_to_surv, surv
      break
    del sp_r, sp_c, surv
    p_keep_est *= 0.6
    assert p_keep_est > 1e-4

  del col_lams, col_lb, col_sd
  cid = n_sparse
  for p in ps:
    lp = math.log2(p)
    for u_s, L_s, r0_s in ((uf, lf, rf0), (ug, lg, rg0)):
      lam = n_rels * min(0.90, 12.0 * (_rf(max(0.0, u_s - lp / L_s)) / r0_s) / p)
      cnt = min(n_rels, pois_fn(lam, rng))
      if cnt:
        for r0 in rng.sample(range(n_rels), cnt):
          rows[r0][cid] = U12[rng.randrange(12)]
      cid += 1

  w_mid_lo = 0.0
  for u_s, L_s, r0_s, thi in ((uf, lf, rf0, tlo_f), (ug, lg, rg0, tlo_g)):
    tlo = lsmall / L_s
    if thi > tlo + 1e-9:
      dt = (thi - tlo) / 64.0
      for i in range(64):
        t = tlo + (i + 0.5) * dt
        w_mid_lo += (_rf(max(0.0, u_s - t)) / r0_s) * (dt / t)
  nmid_lo = max(3, min(24, int(n_rels // 500)))
  lam_lo = min(0.90 * n_rels, (n_rels * w_mid_lo) / nmid_lo)
  for _ in range(nmid_lo):
    cnt = min(n_rels, pois_fn(lam_lo, rng))
    if cnt:
      for r0 in rng.sample(range(n_rels), cnt):
        rows[r0][cid] = U12[rng.randrange(12)]
    cid += 1

  meta = {
    "gate_mode": "coupled_2d_np_row_rejection",
    "t_mid_lo": t_mid_lo,
    "t_dense": t_dense,
    "M_mid": M_mid_f + M_mid_g,
    "h_omit": h_omit,
    "stageb_row_keep_frac": round(keep_frac, 4),
  }
  return [r for r in rows if len(r) >= 2], meta


def _pois_z12(lam: float, rng: random.Random) -> int:
  if lam <= 0.0:
    return 0
  if lam < 20.0:
    L, k, p = math.exp(-lam), 0, 1.0
    while p > L:
      k += 1
      p *= rng.random()
    return k - 1
  return max(0, int(round(rng.gauss(lam, math.sqrt(lam)))))


def _sge_z12_core(in_rels: list, w_tgt: int = 24, surplus: int = 6, v_cap: int = 255, check_recon: bool = False) -> dict:
  z0 = (0, 0, 0, 0)
  m36 = _M36
  u12_p36_s = _U12_P36_S
  _vc: dict[int, tuple[int, int, int]] = {p: (1, 1, 0) for p in _U12_P36}

  def _vinfo_p36(p36: int) -> tuple[int, int, int]:
    r = _vc.get(p36)
    if r is not None:
      return r
    a0, a1, a2, a3 = _p36_unp(p36)
    if (a0 >= 0 and a2 >= 0) or (a0 <= 0 and a2 <= 0):
      t0, t2, t4 = a0, a2, 0
    elif abs(a0) <= abs(a2):
      t0, t2, t4 = 0, a0 + a2, -a0
    else:
      t0, t2, t4 = a0 + a2, 0, a2
    if (a1 >= 0 and a3 >= 0) or (a1 <= 0 and a3 <= 0):
      t1, t3, t5 = a1, a3, 0
    elif abs(a1) <= abs(a3):
      t1, t3, t5 = 0, a1 + a3, -a1
    else:
      t1, t3, t5 = a1 + a3, 0, a3
    w_exp = mx = nu = 0
    for x in (t0, t1, t2, t3, t4, t5):
      if x:
        ax = -x if x < 0 else x
        w_exp += 1
        if ax > mx:
          mx = ax
        if ax > 1:
          nu += 1
    r = (w_exp, mx, nu)
    if len(_vc) < 8192:
      _vc[p36] = r
    return r

  def _rw_q(row: array.array) -> int:
    tot = 0
    for ent in row:
      p36 = ent & m36
      tot += 1 if p36 in u12_p36_s else _vinfo_p36(p36)[0]
    return tot

  _P12 = 2305843009213693921
  _C1 = 2123431527999914929
  _C2 = (_C1 * _C1) % _P12
  _C3 = (_C2 * _C1) % _P12

  def _ev12(v: tuple[int, int, int, int]) -> int:
    return (v[0] + v[1] * _C1 + v[2] * _C2 + v[3] * _C3) % _P12

  n_in = len(in_rels)
  if n_in and isinstance(in_rels[0], dict):
    act: list[array.array | None] = [
      array.array("Q", (((c << 36) | _p36_pack(v)) for c, v in sorted(d.items())))
      for d in in_rels
    ]
  else:
    act = list(in_rels)
  in_rels.clear()
  n_act = n_in
  rw_arr = array.array("I", (_rw_q(r) for r in act))  # type: ignore[arg-type]
  rhs: array.array | None = None

  def _xc_col(c: int) -> int:
    z = (c + 0x9E3779B97F4A7C15 + n_in) & 0xFFFFFFFFFFFFFFFF
    z = ((z ^ (z >> 30)) * 0xBF58476D1CE4E5B9) & 0xFFFFFFFFFFFFFFFF
    return (((z ^ (z >> 27)) * 0x94D049BB133111EB) & 0xFFFFFFFFFFFFFFFF) % (_P12 - 1) + 1

  if check_recon:
    rhs = array.array("Q", [0]) * n_in
    for i in range(n_in):
      row_i = act[i]
      assert row_i is not None
      acc_r = 0
      for ent in row_i:
        acc_r = (acc_r + _ev12(_p36_unp(ent & m36)) * _xc_col(ent >> 36)) % _P12
      rhs[i] = acc_r

  c2r: dict[int, list[int] | set[int]] = {}
  for rid in range(n_in):
    row_i = act[rid]
    assert row_i is not None
    for ent in row_i:
      c = ent >> 36
      s = c2r.get(c)
      if s is None:
        c2r[c] = [rid]
      elif isinstance(s, list):
        if len(s) < 10:
          s.append(rid)
        else:
          ns_set = set(s); ns_set.add(rid); c2r[c] = ns_set
      else:
        s.add(rid)
  peeled = hall_pruned = merged = trimmed = cap_rej = 0

  def _c_add(c: int, r: int):
    s = c2r.get(c)
    if s is None:
      c2r[c] = [r]
    elif isinstance(s, list):
      if len(s) < 10:
        s.append(r)
      else:
        ns_set = set(s); ns_set.add(r); c2r[c] = ns_set
    else:
      s.add(r)

  def _c_rem(c: int, r: int):
    s = c2r.get(c)
    if s is not None:
      if isinstance(s, list):
        s.remove(r)
      else:
        s.discard(r)
      if not s:
        c2r.pop(c, None)

  def _drop(rid: int):
    nonlocal n_act
    row = act[rid]
    if row is None:
      return
    act[rid] = None
    n_act -= 1
    for ent in row:
      _c_rem(ent >> 36, rid)

  def _peel2(q1_seed: list[int] | None = None):
    nonlocal peeled
    q1 = [c for c, s in c2r.items() if len(s) == 1] if q1_seed is None else q1_seed
    while q1:
      c = q1.pop()
      s = c2r.get(c)
      if s and len(s) == 1:
        rid = s[0] if isinstance(s, list) else next(iter(s))
        row_r = act[rid]
        if row_r is None:
          continue
        nb = tuple(ent >> 36 for ent in row_r)
        _drop(rid)
        peeled += 1
        for nc in nb:
          ns = c2r.get(nc)
          if ns is not None and len(ns) == 1:
            q1.append(nc)

  def _find_p36(row: array.array, target_c: int) -> int:
    for ent in row:
      if (ent >> 36) == target_c:
        return ent & m36
    return 0

  _peel2()
  for _ in range(3):
    tw: dict[tuple[int, ...], int] = {}
    drops: set[int] = set()
    for c, s in c2r.items():
      if 2 <= len(s) <= 8:
        fs = tuple(sorted(s))
        cnt = tw.get(fs, 0) + 1
        tw[fs] = cnt
        if cnt == 2:
          drops.add(max(fs, key=lambda r: rw_arr[r]))
    if not drops:
      break
    for r in drops:
      row_r = act[r]
      if row_r is not None and n_act - len(c2r) > surplus:
        nb_r = [cc for ent in row_r if len(c2r[cc := (ent >> 36)]) == 2]
        _drop(r)
        hall_pruned += 1
        if nb_r:
          _peel2(nb_r)

  if len(_P36_TO_TUP) > 1024:
    _P36_TO_TUP.clear()
    for _v in list(U12) + list(_EXP12_CACHE.values()):
      _P36_TO_TUP[_p36_pack(_v)] = _v
  raw_surp_0 = n_act - len(c2r)
  if raw_surp_0 > surplus + 64:
    for r in sorted((r for r in range(n_in) if act[r] is not None), key=lambda r: (rw_arr[r], r), reverse=True):
      if n_act - len(c2r) <= surplus + 32:
        break
      ar = act[r]
      if ar is not None and all(len(c2r[ent >> 36]) >= 4 for ent in ar):
        _drop(r); trimmed += 1

  lim_cap = 255 if v_cap > 255 else v_cap
  for max_d in (2, 3, 4):
    q_c = [c for c, s in c2r.items() if 2 <= len(s) <= max_d]
    in_q = set(q_c)
    while q_c:
      c = q_c.pop()
      in_q.discard(c)
      s = c2r.get(c)
      if not s or len(s) < 2 or len(s) > max_d:
        continue
      rids = sorted(s, key=lambda r: rw_arr[r])
      piv = None
      piv_p36 = 0
      for r in rids:
        p36 = _find_p36(act[r], c)  # type: ignore[arg-type]
        if p36 in u12_p36_s:
          piv = r; piv_p36 = p36; break
      if piv is None:
        continue
      others = [r for r in rids if r != piv]
      prow = act[piv]
      assert prow is not None
      pinv = _U12_INV[_p36_unp(piv_p36)]
      lp = len(prow)
      p_cols = [ent >> 36 for ent in prow]
      p_tups = [_p36_unp(ent & m36) for ent in prow]
      cand_rows: dict[int, tuple[array.array, int, tuple[int, int, int, int]]] = {}
      ok_mrg = True
      for r in others:
        ar = act[r]
        assert ar is not None
        fac = _zm12(_p36_unp(_find_p36(ar, c)), pinv)
        is_id = (fac == (1, 0, 0, 0))
        nr_q = array.array("Q")
        nq_a = nr_q.append
        ia = ip = w_e = 0
        la = len(ar)
        while ia < la or ip < lp:
          ca = (ar[ia] >> 36) if ia < la else 0x7FFFFFFF
          cp = p_cols[ip] if ip < lp else 0x7FFFFFFF
          if ca < cp:
            ent = ar[ia]; p36 = ent & m36
            w_e += 1 if p36 in u12_p36_s else _vinfo_p36(p36)[0]
            if w_e > w_tgt:
              ok_mrg = False; break
            nq_a(ent); ia += 1
          elif cp < ca:
            pt = p_tups[ip]
            mv = pt if is_id else _zm12(fac, pt)
            nv = (-mv[0], -mv[1], -mv[2], -mv[3])
            if max(abs(nv[0]), abs(nv[1]), abs(nv[2]), abs(nv[3])) > lim_cap:
              ok_mrg = False; break
            np36 = _p36_pack(nv)
            we, mx, _ = (1, 1, 0) if np36 in u12_p36_s else _vinfo_p36(np36)
            w_e += we
            if mx > lim_cap or w_e > w_tgt:
              ok_mrg = False; break
            nq_a((cp << 36) | np36); ip += 1
          else:
            if ca == c:
              ia += 1; ip += 1; continue
            av = _p36_unp(ar[ia] & m36)
            pt = p_tups[ip]
            mv = pt if is_id else _zm12(fac, pt)
            nv = (av[0] - mv[0], av[1] - mv[1], av[2] - mv[2], av[3] - mv[3])
            ia += 1; ip += 1
            if nv == z0:
              continue
            if max(abs(nv[0]), abs(nv[1]), abs(nv[2]), abs(nv[3])) > lim_cap:
              ok_mrg = False; break
            np36 = _p36_pack(nv)
            we, mx, _ = (1, 1, 0) if np36 in u12_p36_s else _vinfo_p36(np36)
            w_e += we
            if mx > lim_cap or w_e > w_tgt:
              ok_mrg = False; break
            nq_a((ca << 36) | np36)
        if not ok_mrg or not nr_q:
          ok_mrg = False; cap_rej += 1; break
        cand_rows[r] = (nr_q, w_e, fac)
      if not ok_mrg:
        continue
      prhs = rhs[piv] if rhs is not None else 0
      touched = set(p_cols)
      _drop(piv)
      for r in others:
        old_r = act[r]
        if old_r is None:
          continue
        new_r, new_w, fac = cand_rows[r]
        old_cs = {ent >> 36 for ent in old_r}
        new_cs = {ent >> 36 for ent in new_r}
        act[r] = new_r
        rw_arr[r] = new_w
        for k in old_cs - new_cs:
          touched.add(k); _c_rem(k, r)
        for k in new_cs - old_cs:
          touched.add(k); _c_add(k, r)
        if rhs is not None:
          rhs[r] = (rhs[r] - _ev12(fac) * prhs) % _P12
        merged += 1
      q1_t = [tc for tc in touched if (ts := c2r.get(tc)) is not None and len(ts) == 1]
      if q1_t:
        _peel2(q1_t)
      for tc in touched:
        ts = c2r.get(tc)
        if ts is not None and 2 <= len(ts) <= max_d and tc not in in_q:
          q_c.append(tc); in_q.add(tc)

  _peel2()
  raw_surp = n_act - len(c2r)
  live_ids = [r for r in range(n_in) if act[r] is not None]
  heav = sorted(live_ids, key=lambda r: (rw_arr[r], r), reverse=True)
  hidx = 0
  while n_act - len(c2r) > surplus:
    picked = None
    while hidx < len(heav):
      r = heav[hidx]; hidx += 1
      ar = act[r]
      if ar is not None and all(len(c2r[ent >> 36]) >= 3 for ent in ar):
        picked = r; break
    if picked is not None:
      _drop(picked)
    else:
      r_d = min((r for r in live_ids if act[r] is not None), key=lambda r: (sum(1 for ent in act[r] if len(c2r[ent >> 36]) == 2), -rw_arr[r], r))  # type: ignore[union-attr]
      q1_d = [cc for ent in act[r_d] if len(c2r[cc := (ent >> 36)]) == 2]  # type: ignore[union-attr]
      _drop(r_d)
      if q1_d:
        _peel2(q1_d)
    trimmed += 1

  miss = n_dict = n_exp = n_nu_exp = max_abs_6bkt = 0
  for rid in live_ids:
    row = act[rid]
    if row is None:
      continue
    for ent in row:
      n_dict += 1
      p36 = ent & m36
      we, mx, nue = (1, 1, 0) if p36 in u12_p36_s else _vinfo_p36(p36)
      n_exp += we; n_nu_exp += nue
      if mx > max_abs_6bkt:
        max_abs_6bkt = mx
    if rhs is not None:
      chk_r = 0
      for ent in row:
        chk_r = (chk_r + _ev12(_p36_unp(ent & m36)) * _xc_col(ent >> 36)) % _P12
      if chk_r != rhs[rid]:
        miss += 1
  cl = len(c2r)
  fin_surp = n_act - cl
  return {
    "rows": n_act, "c_live": cl, "raw_surp": raw_surp, "fin_surp": fin_surp,
    "hall": hall_pruned, "trim": trimmed, "peeled": peeled, "merged": merged, "cap_rej": cap_rej,
    "missing_recon": miss, "W_row_exp": round(n_exp / max(1, n_act), 2),
    "W_row_dict": round(n_dict / max(1, n_act), 2), "max_abs_6bkt": max_abs_6bkt,
    "cmax_guard": v_cap, "nonunit_exp_frac": round(n_nu_exp / max(1, n_exp), 4),
  }


def verify_s3_klp_peel_and_missing_recon(seed: int = 20261208) -> dict:
  rng, n_rels, rels = random.Random(seed), 520, []
  for _ in range(n_rels):
    cs = sorted(set(rng.sample(range(0, 100), 2) + rng.sample(range(100, 250), 2) + rng.sample(range(250, 400), 2)))
    rels.append({c: rng.choice([-1, 1]) for c in cs})
  active = {i: dict(row) for i, row in enumerate(rels)}
  lineage = {i: {i: 1} for i in range(n_rels)}
  merged = peeled = 0
  for _ in range(12):
    col_deg: dict[int, list[int]] = {}
    for rid, row in active.items():
      for c in row: col_deg.setdefault(c, []).append(rid)
    changed = False
    for c, rids in list(col_deg.items()):
      live = [r for r in rids if r in active]
      if len(live) == 1: del active[live[0]]; peeled += 1; changed = True
    if not changed:
      for c, rids in list(col_deg.items()):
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


def _same_matrix_full_vs_proxy_z12(U: int = 32768, seed: int = 20261121, W_lim: int = 60) -> dict:
  _gc.collect()
  rng = random.Random(seed)
  R_raw = int(0.20 * U) if U >= 16384 else int(0.85 * U)
  cum = array.array("d")
  acc = 0.0
  for c in range(U):
    acc += 1.0 / (c * math.log(c + 3.0) + 7.0)
    cum.append(acc)
  inv_sw = 1.0 / acc
  for c in range(U):
    cum[c] *= inv_sw
  bl = bisect.bisect_left
  c_hint = array.array("I", (bl(cum, b / 2048.0) for b in range(2049)))
  c_hint[2048] = U
  m_ptr = array.array("I", [0])
  m_col = array.array("I")
  m_ui = array.array("B")
  rnd = rng.random
  deg0 = array.array("I", [0]) * U
  u12_idx = {u: i for i, u in enumerate(_U12)}
  for _ in range(R_raw):
    rd: dict[int, tuple[int, int, int, int]] = {}
    for _ in range(6 + int(rnd() * 5)):
      rv = rnd()
      hb = int(rv * 2048.0)
      c = min(U - 1, bl(cum, rv, c_hint[hb], c_hint[hb + 1] + 1 if c_hint[hb + 1] < U else U))
      u = _U12[int(rnd() * 12)]
      ov = rd.get(c)
      if ov is None:
        rd[c] = u
      else:
        nv = (ov[0] + u[0], ov[1] + u[1], ov[2] + u[2], ov[3] + u[3])
        if nv == (0, 0, 0, 0):
          del rd[c]
        elif nv in u12_idx:
          rd[c] = nv
    if len(rd) >= 2:
      for c, uv in rd.items():
        m_col.append(c)
        m_ui.append(u12_idx[uv])
        deg0[c] += 1
      m_ptr.append(len(m_col))
  del cum, c_hint
  s_degs = sorted(d for d in deg0 if d >= 2)
  d_cut = s_degs[int(0.85 * len(s_degs))]
  is_mid = bytearray(1 if deg0[c] >= d_cut else 0 for c in range(U))
  n_mid = sum(is_mid)
  del deg0, s_degs
  n_rows = len(m_ptr) - 1

  def _run_filt_csr(use_proxy: bool) -> dict:
    extra_dense = n_mid if use_proxy else 0
    w_mid = array.array("I", [0]) * n_rows
    cdeg = array.array("I", [0]) * U
    rdeg = array.array("H", [0]) * n_rows
    for ri in range(n_rows):
      wm = rd_c = 0
      for p in range(m_ptr[ri], m_ptr[ri + 1]):
        c = m_col[p]
        if use_proxy and is_mid[c]:
          wm += 1
        else:
          cdeg[c] += 1
          rd_c += 1
      w_mid[ri] = wm
      rdeg[ri] = rd_c
    cp = array.array("I", [0]) * (U + 1)
    ac = 0
    for c in range(U):
      ac += cdeg[c]
      cp[c + 1] = ac
    cur = array.array("I", cp[:-1])
    cr_flat = array.array("I", [0]) * ac
    for ri in range(n_rows):
      for p in range(m_ptr[ri], m_ptr[ri + 1]):
        c = m_col[p]
        if not (use_proxy and is_mid[c]):
          pos = cur[c]; cr_flat[pos] = ri; cur[c] = pos + 1
    del cur
    al = bytearray(1 if rdeg[ri] > 0 else 0 for ri in range(n_rows))
    q1 = array.array("I", (c for c in range(U) if cdeg[c] == 1))
    qh = 0
    while qh < len(q1):
      c = q1[qh]; qh += 1
      if cdeg[c] != 1:
        continue
      ri = -1
      for p in range(cp[c], cp[c + 1]):
        rr = cr_flat[p]
        if al[rr]:
          ri = rr; break
      if ri < 0:
        continue
      al[ri] = 0
      for p in range(m_ptr[ri], m_ptr[ri + 1]):
        cc = m_col[p]
        if not (use_proxy and is_mid[cc]):
          cdeg[cc] -= 1
          if cdeg[cc] == 1:
            q1.append(cc)
    del q1, cp, cr_flat, cdeg, rdeg
    surv_map = [ri for ri in range(n_rows) if al[ri]]
    ns = len(surv_map)
    rows: list[dict[int, tuple[int, int, int, int]]] = []
    wm_s = [0] * ns
    cr: dict[int, list[int]] = {}
    for si, ri in enumerate(surv_map):
      d_r = {m_col[p]: _U12[m_ui[p]] for p in range(m_ptr[ri], m_ptr[ri + 1]) if not (use_proxy and is_mid[m_col[p]])}
      rows.append(d_r)
      wm_s[si] = w_mid[ri]
      for c in d_r:
        sc = cr.get(c)
        if sc is None:
          cr[c] = [si]
        else:
          sc.append(si)
    del al, w_mid, surv_map
    al_s = bytearray([1]) * ns
    cols_2c = [c for c, s in cr.items() if len(s) >= 2]
    n_2c = len(cols_2c)
    repurge = 0
    alive_idx = sorted(range(ns), key=lambda si: len(rows[si]) + wm_s[si], reverse=True)
    n_al = ns
    targ = int(1.25 * n_2c)
    for ri in alive_idx:
      if n_al <= targ:
        break
      if not al_s[ri]:
        continue
      if all(len(cr[c]) >= 2 for c in rows[ri]):
        al_s[ri] = 0; n_al -= 1; q_rp = []
        for c in tuple(rows[ri]):
          cr[c].remove(ri)
          if len(cr[c]) == 1:
            q_rp.append(c)
        rows[ri].clear()
        while q_rp:
          cc = q_rp.pop()
          if len(cr[cc]) == 1:
            r2 = cr[cc][0]
            if al_s[r2] and all(len(cr[ccc]) >= 2 for ccc in rows[r2] if ccc != cc):
              al_s[r2] = 0; n_al -= 1; repurge += 1
              for ccc in tuple(rows[r2]):
                cr[ccc].remove(r2)
                if len(cr[ccc]) == 1:
                  q_rp.append(ccc)
              rows[r2].clear()
    pq = [(len(cr[c]), c) for c in cols_2c if 1 <= len(cr[c]) <= 10]
    heapq.heapify(pq)
    n_merged = 0
    n_sw = sum(len(rows[ri]) + wm_s[ri] for ri in range(ns) if al_s[ri])
    n_l = sum(1 for c in cols_2c if cr[c])
    while pq and (n_sw / max(1, n_l + extra_dense)) < W_lim:
      d0, c = heapq.heappop(pq)
      crc = cr[c]; d = len(crc)
      if d == 0 or d != d0 or d > 10:
        continue
      if d == 1:
        ri = crc[0]; rri = rows[ri]
        if al_s[ri] and rri.get(c) in _U12_S and all(len(cr[cc]) >= 2 for cc in rri if cc != c):
          n_merged += 1; al_s[ri] = 0; n_sw -= (len(rri) + wm_s[ri]); n_l -= 1
          for cc in rri:
            sc = cr[cc]; sc.remove(ri)
            if 1 <= len(sc) <= 10:
              heapq.heappush(pq, (len(sc), cc))
          rri.clear()
        continue
      piv = None; pw = 10**9
      for ri in crc:
        if rows[ri][c] in _U12_S:
          w = len(rows[ri]) + wm_s[ri]
          if w < pw:
            pw = w; piv = ri
      if piv is None:
        continue
      pr = rows[piv]; invp = _U12_INV[pr[c]]; p_wm = wm_s[piv]
      oth = [ri for ri in crc if ri != piv]
      ok = True; up = []
      dc = {cc: 1 for cc in pr if cc != c}
      pr_items = tuple(pr.items())
      for ri in oth:
        rri = rows[ri]; fac = _zm12(rri[c], invp); nr = dict(rri)
        for cc, b_val in pr_items:
          mv = _zm12(fac, b_val); ov = rri.get(cc)
          nv = (-mv[0], -mv[1], -mv[2], -mv[3]) if ov is None else (ov[0] - mv[0], ov[1] - mv[1], ov[2] - mv[2], ov[3] - mv[3])
          if nv == (0, 0, 0, 0):
            if ov is not None:
              del nr[cc]
              if cc != c:
                dc[cc] = dc.get(cc, 0) + 1
          elif max(abs(nv[0]), abs(nv[1]), abs(nv[2]), abs(nv[3])) > 255:
            ok = False; break
          else:
            nr[cc] = nv
            if cc != c and ov is None:
              dc[cc] = dc.get(cc, 0) - 1
        if not ok:
          break
        nwm = min(n_mid, wm_s[ri] + p_wm) if (p_wm or wm_s[ri]) else 0
        up.append((ri, nr, nwm))
      if ok and any(len(cr[cc]) <= d1 for cc, d1 in dc.items() if d1 > 0):
        ok = False
      if not ok:
        continue
      n_merged += 1; al_s[piv] = 0; n_l -= 1; n_sw -= (len(pr) + p_wm)
      pr_keys = tuple(pr)
      for cc in pr_keys:
        cr[cc].remove(piv)
      pr.clear()
      for ri, nr, nwm in up:
        old_r = rows[ri]
        n_sw += (len(nr) + nwm) - (len(old_r) + wm_s[ri])
        for cc in pr_keys:
          in_o, in_n = (cc in old_r), (cc in nr)
          if in_o and not in_n:
            cr[cc].remove(ri)
          elif in_n and not in_o:
            cr[cc].append(ri)
        rows[ri] = nr; wm_s[ri] = nwm
      for cc in pr_keys:
        if 1 <= len(cr[cc]) <= 10:
          heapq.heappush(pq, (len(cr[cc]), cc))
    live_c = sum(1 for c in cols_2c if cr[c])
    lost = n_2c - (live_c + repurge + n_merged)
    tot_e = sum(len(rows[ri]) + wm_s[ri] for ri in range(ns) if al_s[ri])
    del rows, cr, wm_s, al_s
    _gc.collect()
    return {"n_2core": n_2c, "N_l_eff": live_c + extra_dense, "N_l_sparse": live_c, "N_sw_entries": tot_e, "lost": lost}

  r_prox = _run_filt_csr(True)
  r_full = _run_filt_csr(False)
  del m_ptr, m_col, m_ui, is_mid
  _gc.collect()
  assert r_full["lost"] == 0 and r_prox["lost"] == 0
  assert r_full["N_l_eff"] <= r_prox["N_l_eff"], f"U={U}: full_nl={r_full['N_l_eff']} > proxy_nl={r_prox['N_l_eff']}"
  return {
    "same_underlying_matrix": True, "U": U, "mid_cols_omitted_in_proxy": n_mid,
    "full_nl": r_full["N_l_eff"], "proxy_nl": r_prox["N_l_eff"],
    "full_nl_le_proxy_nl": r_full["N_l_eff"] <= r_prox["N_l_eff"],
    "full_entries_over_proxy_entries": round(r_full["N_sw_entries"] / max(1, r_prox["N_sw_entries"]), 4),
    "lost_full": r_full["lost"], "lost_proxy": r_prox["lost"],
  }
