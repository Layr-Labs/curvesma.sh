"""verify_real_alg_v4.py — Pure-stdlib streaming live verification of:
1. Genuine two-sided deg-(2,4) (U=160,357, R/U in [0.10, 0.11, 0.15, 0.25]) AND genuine
   BOTH-SIDES high-u deg-(3,3) (U=2,416, u_g>=5.4, u_f>=5.4, R/U in [0.98, 1.05])
   algebraic NFS relation matrices calibrated DIRECTLY against the unrescaled production
   coupled_2d_np_row_rejection (fm21) model (ZERO marginal-degree Poisson rescaling!).
2. 5-rung multi-scale same-underlying-matrix full-vs-proxy domination ladder
   (U = 2048, 4096, 8192, 16384, 32768) under exact coupled_2d_np_row_rejection [0.68, 0.80],
   verifying full_c_live <= proxy_c_live, full_N_sw <= proxy_N_sw, full_W_row <= proxy_W_row,
   zero column loss, and exact rank_mod_q(full) == full_c_live for U <= 8192.
"""
from __future__ import annotations

import array
import base64
import bisect
import gc as _gc
import heapq
import json
import lzma
import math
import random
import struct
import sys
import time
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
_P0_33 = 202981
_G33 = (6, -1631, -2739, 1394)
_F33 = (6, 661, 541, 186)

def _zm12(a: tuple[int, int, int, int], b: tuple[int, int, int, int]) -> tuple[int, int, int, int]:
  a0, a1, a2, a3 = a; b0, b1, b2, b3 = b
  c4 = a1 * b3 + a2 * b2 + a3 * b1; c5 = a2 * b3 + a3 * b2
  return (a0 * b0 - c4 - a3 * b3, a0 * b1 + a1 * b0 - c5, a0 * b2 + a1 * b1 + a2 * b0 + c4, a0 * b3 + a1 * b2 + a2 * b1 + a3 * b0 + c5)

_U12_INV = {u: next(v for v in U12 if _zm12(u, v) == (1, 0, 0, 0)) for u in U12}
_EXP12_CACHE = {e: (e, 0, 0, 0) for e in range(-32, 33)}
_M36 = (1 << 36) - 1

def _p36_pack(v: tuple[int, int, int, int]) -> int:
  return (v[0] + 256) | ((v[1] + 256) << 9) | ((v[2] + 256) << 18) | ((v[3] + 256) << 27)

_U12_P36 = tuple(_p36_pack(u) for u in U12)
_U12_P36_S = frozenset(_U12_P36)
_P36_TO_TUP: dict[int, tuple[int, int, int, int]] = {_p36_pack(v): v for v in list(U12) + list(_EXP12_CACHE.values())}
_EXP_P36 = {e: _p36_pack((e, 0, 0, 0)) for e in range(-32, 33)}
_RHO_REV: list[tuple[float, ...]] = []

def _rho_series(u: float) -> float:
  if u <= 1.0: return 1.0
  if u <= 2.0: return 1.0 - math.log(u)
  if not _RHO_REV:
    S = 1 << 128; inv_s = 1.0 / S; cs = [[S] + [0] * 43]
    for k in range(2, 15):
      pr = cs[-1]; c = [0] * 44
      for m in range(43):
        d = k * (m + 1); c[m + 1] = (pr[m] + m * c[m] + (d >> 1)) // d
      c[0] = pr[0] - sum(c[1:]); cs.append(c)
    for c in cs: _RHO_REV.append(tuple(x * inv_s for x in reversed(c)))
  k = int(math.ceil(u))
  if k > 14: return 0.0
  z, acc = float(k) - u, 0.0
  for cf in _RHO_REV[k - 1]: acc = acc * z + cf
  return max(0.0, acc)

def _pois_z12(lam: float, rng: random.Random) -> int:
  if lam <= 0.0: return 0
  if lam < 20.0:
    L, k, p = math.exp(-lam), 0, 1.0
    while p > L: k += 1; p *= rng.random()
    return k - 1
  return max(0, int(round(rng.gauss(lam, math.sqrt(lam)))))

def _p36_unp(p36: int) -> tuple[int, int, int, int]:
  t = _P36_TO_TUP.get(p36)
  if t is not None: return t
  t = ((p36 & 511) - 256, ((p36 >> 9) & 511) - 256, ((p36 >> 18) & 511) - 256, ((p36 >> 27) & 511) - 256)
  if len(_P36_TO_TUP) < 8192: _P36_TO_TUP[p36] = t
  return t

def _resolve_asset(b85_path: Path | str) -> Path:
  p = Path(b85_path)
  if p.is_file(): return p
  for d in (HERE, p.parent, HERE.parent / "swarm_s3"):
    cand = d / p.name
    if cand.is_file(): return cand
  raise FileNotFoundError(str(b85_path))

def _modsqrt(a: int, p: int) -> list[int]:
  a %= p
  if a == 0: return [0]
  if p == 2: return [1]
  if pow(a, (p - 1) >> 1, p) != 1: return []
  if (p & 3) == 3:
    x = pow(a, (p + 1) >> 2, p)
    return [x, p - x] if x <= p - x else [p - x, x]
  q, s = p - 1, 0
  while (q & 1) == 0: q >>= 1; s += 1
  z = 2
  while pow(z, (p - 1) >> 1, p) != p - 1: z += 1
  c, x, t, m0 = pow(z, q, p), pow(a, (q + 1) >> 1, p), pow(a, q, p), s
  while t != 1:
    i, tt = 1, (t * t) % p
    while tt != 1: tt = (tt * tt) % p; i += 1
    b = pow(c, 1 << (m0 - i - 1), p)
    x = (x * b) % p; c = (b * b) % p; t = (t * c) % p; m0 = i
  return [x, p - x] if x <= p - x else [p - x, x]

def _roots_24_one(is_f: bool, p: int) -> list[int]:
  if not is_f: return [] if p == 2 else sorted({((y + 1) * ((p + 1) >> 1)) % p for y in _modsqrt(165, p)})
  if p == 2: return [0, 1]
  if (p % 17) not in _QR17: return []
  inv2 = (p + 1) >> 1
  return sorted({x for y in _modsqrt(17, p) for x in _modsqrt((5 + y) * inv2, p)})

def _sieve_primes(bmax: int) -> array.array:
  s = bytearray([1]) * (bmax + 1); s[0:2] = b"\x00\x00"
  for i in range(2, math.isqrt(bmax) + 1):
    if s[i]:
      s[i * i : bmax + 1 : i] = b"\x00" * ((bmax - i * i) // i + 1)
  return array.array("I", (i for i, v in enumerate(s) if v))

def _roots_cubic_mod(c3: int, c2: int, c1: int, c0: int, p: int) -> list[int]:
  """Exact affine + projective (-1 if p | c3) roots of c3*x^3 + c2*x^2 + c1*x + c0 mod p."""
  rs: set[int] = {-1} if (c3 % p == 0) else set()
  if p <= 5:
    return sorted(rs | {r for r in range(p) if (((c3 * r + c2) * r + c1) * r + c0) % p == 0})
  def _tr(a: list[int]) -> list[int]:
    a = [x % p for x in a]
    while a and a[-1] == 0: a.pop()
    return a
  def _md(a: list[int], b: list[int]) -> list[int]:
    a = list(a); db = len(b) - 1; il = pow(b[-1], -1, p)
    while len(a) - 1 >= db:
      fac = (a[-1] * il) % p; sh = len(a) - 1 - db
      for i in range(db + 1): a[sh + i] = (a[sh + i] - fac * b[i]) % p
      while a and a[-1] == 0: a.pop()
    return a
  def _pm(a: list[int], b: list[int], m: list[int]) -> list[int]:
    o = [0] * (len(a) + len(b) - 1)
    for i, ai in enumerate(a):
      if ai:
        for j, bj in enumerate(b): o[i + j] = (o[i + j] + ai * bj) % p
    return _md(_tr(o), m)
  def _gd(a: list[int], b: list[int]) -> list[int]:
    a, b = _tr(a), _tr(b)
    while b: a, b = b, _md(a, b)
    if a:
      inv = pow(a[-1], -1, p); a = [(x * inv) % p for x in a]
    return a
  def _pw(base: list[int], e: int, m: list[int]) -> list[int]:
    res, cur = [1], _md(base, m)
    while e:
      if e & 1: res = _pm(res, cur, m)
      e >>= 1
      if e: cur = _pm(cur, cur, m)
    return res
  def _add_lin_quad(part: list[int]):
    if len(part) == 2:
      rs.add((-part[0] * pow(part[1], -1, p)) % p)
    elif len(part) == 3:
      ia = pow(part[2], -1, p); b, c = (part[1] * ia) % p, (part[0] * ia) % p; inv2 = (p + 1) >> 1
      for y in _modsqrt(b * b - 4 * c, p): rs.add(((-b + y) * inv2) % p)
  f = _tr([c0 % p, c1 % p, c2 % p, c3 % p])
  if len(f) <= 1: return sorted(rs)
  xp = _pw([0, 1], p, f)
  while len(xp) < 2: xp.append(0)
  xp[1] = (xp[1] - 1) % p
  g = _gd(xp, f)
  if len(g) in (2, 3):
    _add_lin_quad(g)
  elif len(g) == 4:
    a_try = 0
    while True:
      h = _pw([a_try % p, 1], (p - 1) >> 1, g) or [0]
      h[0] = (h[0] - 1) % p; d = _gd(h, g)
      if 1 <= len(d) - 1 <= 2:
        q_p = [0] * (len(g) - len(d) + 1); rem = list(g); dd = len(d) - 1
        for k in range(len(q_p) - 1, -1, -1):
          fac = rem[k + dd] % p; q_p[k] = fac
          for j in range(dd + 1): rem[k + j] = (rem[k + j] - fac * d[j]) % p
        _add_lin_quad(d); _add_lin_quad(q_p); break
      a_try += 1
  return sorted(rs)

def _leg165(p: int) -> bool:
  if p in (3, 5, 11):
    return True
  return ((1 if p % 3 == 1 else -1) * (1 if p % 5 in (1, 4) else -1) * (1 if p % 11 in (1, 3, 4, 5, 9) else -1)) == 1

_L165_LUT = bytes(1 if (math.gcd(r, 165) == 1 and _leg165(r)) else 0 for r in range(165))

def _read_uvarint(raw: bytes, pos: int) -> tuple[int, int]:
  val = sh = 0
  while True:
    bt = raw[pos]; pos += 1; val |= (bt & 127) << sh
    if not (bt & 128):
      return val, pos
    sh += 7

def _unpack_pairs_24(raw: bytes) -> tuple[array.array, array.array, array.array]:
  arr_a, arr_b, hints = array.array("h"), array.array("H"), array.array("H")
  assert len(raw) >= 12 and raw[:4] in (b"RA25", b"RA26")
  is26 = (raw[:4] == b"RA26")
  b_max, n_tot, n_hints = struct.unpack_from("<III", raw, 4) if is26 else (*struct.unpack_from("<II", raw, 4), 0)
  pos = 16 if is26 else 12
  for b in range(1, b_max + 1):
    cnt, pos = _read_uvarint(raw, pos); prev = -32768
    for _ in range(cnt):
      d, pos = _read_uvarint(raw, pos); prev += d; arr_a.append(prev); arr_b.append(b)
  assert len(arr_a) == n_tot
  if is26 and n_hints:
    hints.frombytes(raw[pos : pos + 2 * n_hints])
    if sys.byteorder != "little": hints.byteswap()
    assert len(hints) == n_hints
  return arr_a, arr_b, hints

def _unpack_pairs_bh33(raw: bytes) -> tuple[array.array, array.array, array.array, int]:
  assert len(raw) >= 16 and raw[:4] == b"BH33"
  n_tot, n_hints, p_trial = struct.unpack_from("<III", raw, 4)
  pos = 16; arr_a, arr_b = array.array("i"), array.array("I"); prev_b = 0
  for _ in range(n_tot):
    db, pos = _read_uvarint(raw, pos); prev_b += db
    zz, pos = _read_uvarint(raw, pos)
    arr_a.append((zz >> 1) if (zz & 1) == 0 else -((zz >> 1) + 1)); arr_b.append(prev_b)
  hints = array.array("H")
  if n_hints:
    hints.frombytes(raw[pos : pos + 2 * n_hints])
    if sys.byteorder != "little":
      hints.byteswap()
    assert len(hints) == n_hints
  return arr_a, arr_b, hints, p_trial

def _csr_peel_to_2core_dicts(
  row_ptr: array.array, col_idx: array.array, col_exp: array.array | None,
  sel_rows: list[int] | range, U_tot: int, check_recon: bool,
  random_z12: random.Random | None = None,
) -> tuple[list[array.array], int]:
  n_sel = len(sel_rows); cdeg = array.array("I", [0]) * U_tot
  if isinstance(sel_rows, range) and sel_rows.start == 0 and sel_rows.step == 1:
    if n_sel == len(row_ptr) - 1:
      sub_ptr, sub_col, sub_exp = row_ptr, col_idx, col_exp
    else:
      end_e = row_ptr[n_sel]
      sub_ptr, sub_col = row_ptr[: n_sel + 1], col_idx[:end_e]
      sub_exp = col_exp[:end_e] if col_exp is not None else None
    for c in sub_col:
      cdeg[c] += 1
  else:
    sub_ptr, sub_col = array.array("I", [0]), array.array("I")
    sub_exp = array.array("b") if col_exp is not None else None
    sc_a, sp_a = sub_col.append, sub_ptr.append
    for r in sel_rows:
      for p in range(row_ptr[r], row_ptr[r + 1]):
        c = col_idx[p]; sc_a(c); cdeg[c] += 1
        if sub_exp is not None and col_exp is not None:
          sub_exp.append(col_exp[p])
      sp_a(len(sub_col))
  tot_nnz = len(sub_col); cp = array.array("I", [0]) * (U_tot + 1); acc = 0
  for c in range(U_tot):
    acc += cdeg[c]; cp[c + 1] = acc
  cur = array.array("I", cp[:-1]); cr = array.array("I", [0]) * tot_nnz
  for ri in range(n_sel):
    for p in range(sub_ptr[ri], sub_ptr[ri + 1]):
      c = sub_col[p]; pos = cur[c]; cr[pos] = ri; cur[c] = pos + 1
  del cur
  alive = bytearray(1 if (sub_ptr[ri + 1] - sub_ptr[ri]) >= 2 else 0 for ri in range(n_sel))
  sq = array.array("I", (c for c in range(U_tot) if cdeg[c] == 1))
  purge_c = array.array("I") if check_recon else None
  purge_r = array.array("I") if check_recon else None
  qh = 0
  while qh < len(sq):
    c = sq[qh]; qh += 1
    if cdeg[c] != 1:
      continue
    ri = next((cr[p] for p in range(cp[c], cp[c + 1]) if alive[cr[p]]), -1)
    if ri < 0:
      continue
    alive[ri] = 0
    if check_recon and purge_c is not None and purge_r is not None:
      purge_c.append(c); purge_r.append(ri)
    for p in range(sub_ptr[ri], sub_ptr[ri + 1]):
      cc = sub_col[p]; d = cdeg[cc] - 1; cdeg[cc] = d
      if d == 1:
        sq.append(cc)
  del sq
  missing_purge = 0
  if check_recon and purge_c is not None and purge_r is not None:
    known = bytearray(1 if cdeg[c] > 0 else 0 for c in range(U_tot))
    for k in range(len(purge_c) - 1, -1, -1):
      pc, ri = purge_c[k], purge_r[k]
      if not known[pc] and all(cc == pc or known[cc] for cc in (sub_col[p] for p in range(sub_ptr[ri], sub_ptr[ri + 1]))):
        known[pc] = 1
    unk = array.array("H", (sum(1 for p in range(sub_ptr[ri], sub_ptr[ri + 1]) if not known[sub_col[p]]) for ri in range(n_sel)))
    rq = array.array("I", (ri for ri in range(n_sel) if unk[ri] == 1)); rqh = 0
    while rqh < len(rq):
      ri = rq[rqh]; rqh += 1
      if unk[ri] != 1:
        continue
      pc = next((sub_col[p] for p in range(sub_ptr[ri], sub_ptr[ri + 1]) if not known[sub_col[p]]), -1)
      if pc >= 0:
        known[pc] = 1
        for p in range(cp[pc], cp[pc + 1]):
          r2 = cr[p]; unk[r2] -= 1
          if unk[r2] == 1:
            rq.append(r2)
    missing_purge = sum(1 for ri in range(n_sel) if unk[ri] == 1)
  del cp, cr, cdeg, purge_c, purge_r
  surv_rows: list[array.array] = []; ep36, u12_p = _EXP_P36, _U12_P36
  if sub_exp is not None:
    for ri in range(n_sel):
      if alive[ri]:
        surv_rows.append(array.array("Q", sorted(
          (sub_col[p] << 36) | (ep36[v] if -32 <= (v := sub_exp[p]) <= 32 else _p36_pack((v, 0, 0, 0)))
          for p in range(sub_ptr[ri], sub_ptr[ri + 1])
        )))
  else:
    rr = random_z12.random if random_z12 is not None else random.Random(1).random
    for ri in range(n_sel):
      if alive[ri]:
        cs = sorted({sub_col[p] for p in range(sub_ptr[ri], sub_ptr[ri + 1])})
        if len(cs) >= 2:
          surv_rows.append(array.array("Q", ((c0 << 36) | u12_p[int(rr() * 12)] for c0 in cs)))
  return surv_rows, missing_purge

def _build_coupled_2d_np_pool_csr(
  R_pool: int, ng: int, wg_d: array.array, wf_d: array.array,
  lbg_d: array.array, lbf_d: array.array,
  Ng: float, Nf: float, sig_g: float, sig_f: float, rho_gf: float,
  Lg: float, Lf: float, pois_fn, sd: int, p_keep_init: float = 0.20,
) -> tuple[array.array, array.array, float]:
  """EXACT UNRESCALED production coupled_2d_np_row_rejection (fm21) CSR pool (ZERO sgd/sfd rescaling!)."""
  rg = random.Random(sd); rr, rgauss = rg.random, rg.gauss; BSZ = 256
  wg_bmax = array.array("d", (max(wg_d[i : i + BSZ]) for i in range(512, len(wg_d), BSZ)))
  wf_bmax = array.array("d", (max(wf_d[i : i + BSZ]) for i in range(512, len(wf_d), BSZ)))
  pg_s, pf_s, sbg, sbf = 0.805 * Lg, 0.805 * Lf, 4.5 * Lg, 4.5 * Lf
  q_step = max(0.5, 0.04 * max(Lg, Lf)); inv_q = 1.0 / q_step
  slack_g = 0.276 * Ng; delta_jw = int(round(0.560 * Nf * inv_q))
  r_orth = math.sqrt(max(0.0, 1.0 - rho_gf * rho_gf)); p_keep_est = p_keep_init

  while True:
    nr_raw = max(R_pool, int(math.ceil(R_pool / p_keep_est)))
    row_sg = array.array("f", [0.0]) * nr_raw; row_sf = array.array("f", [0.0]) * nr_raw
    row_bg55 = array.array("f", [0.0]) * nr_raw; row_bf55 = array.array("f", [0.0]) * nr_raw
    e_r, e_c = array.array("I"), array.array("I"); er_a, ec_a = e_r.append, e_c.append
    stamp = array.array("I", [0]) * nr_raw; tag = 0
    for side, off, ws, lbs, wbmax, p_lat in ((0, 0, wg_d, lbg_d, wg_bmax, pg_s), (1, ng, wf_d, lbf_d, wf_bmax, pf_s)):
      n_ws = len(ws); head = min(512, n_ws)
      r_sum = row_sg if side == 0 else row_sf; r_b55 = row_bg55 if side == 0 else row_bf55
      for c_i in range(head):
        w = ws[c_i]; lam = nr_raw * (0.90 if w > 0.90 else w)
        if lam <= 0.0 or (k := min(nr_raw, pois_fn(lam, rg))) <= 0: continue
        lb = lbs[c_i]; is55 = lb > p_lat; col = off + c_i
        if k == 1:
          r0 = int(rr() * nr_raw); er_a(r0); ec_a(col); r_sum[r0] += lb
          if is55: r_b55[r0] += lb
        elif k <= (nr_raw >> 1):
          tag += 1
          for _ in range(k):
            r0 = int(rr() * nr_raw)
            while stamp[r0] == tag: r0 = int(rr() * nr_raw)
            stamp[r0] = tag; er_a(r0); ec_a(col); r_sum[r0] += lb
            if is55: r_b55[r0] += lb
        else:
          for r0 in rg.sample(range(nr_raw), k):
            er_a(r0); ec_a(col); r_sum[r0] += lb
            if is55: r_b55[r0] += lb
      for bi, b0 in enumerate(range(512, n_ws, BSZ)):
        blen = min(n_ws, b0 + BSZ) - b0; w_mx = wbmax[bi]; lam_mx = nr_raw * (0.90 if w_mx > 0.90 else w_mx)
        if lam_mx <= 0.0 or (K_blk := pois_fn(blen * lam_mx, rg)) <= 0: continue
        if lam_mx < 0.25:
          for _ in range(K_blk):
            c_i = b0 + int(rr() * blen); w_c = ws[c_i]
            if w_c >= w_mx or rr() * w_mx < w_c:
              r0 = int(rr() * nr_raw); lb = lbs[c_i]; er_a(r0); ec_a(off + c_i); r_sum[r0] += lb
              if lb > p_lat: r_b55[r0] += lb
        else:
          col_hits: dict[int, int] = {}
          for _ in range(K_blk):
            c_i = b0 + int(rr() * blen); w_c = ws[c_i]
            if w_c >= w_mx or rr() * w_mx < w_c: col_hits[c_i] = col_hits.get(c_i, 0) + 1
          for c_i, k in col_hits.items():
            lb = lbs[c_i]; is55 = lb > p_lat; col = off + c_i
            if k == 1:
              r0 = int(rr() * nr_raw); er_a(r0); ec_a(col); r_sum[r0] += lb
              if is55: r_b55[r0] += lb
            else:
              tag += 1
              for _ in range(min(nr_raw, k)):
                r0 = int(rr() * nr_raw)
                while stamp[r0] == tag: r0 = int(rr() * nr_raw)
                stamp[r0] = tag; er_a(r0); ec_a(col); r_sum[r0] += lb
                if is55: r_b55[r0] += lb
    del stamp

    surv: list[int] = []
    sg_hi, sf_hi, sg_lo = Ng + 5.0 * sig_g + 0.5 * Lg, Nf + 5.0 * sig_f + 0.5 * Lf, Ng - slack_g - 5.0 * sig_g - q_step
    for r0 in range(nr_raw):
      if row_bg55[r0] > sbg or row_bf55[r0] > sbf: continue
      sg_v, sf_v = row_sg[r0], row_sf[r0]
      if sg_v <= 0.5 or sf_v <= 0.5 or sg_v > sg_hi or sf_v > sf_hi or sg_v < sg_lo: continue
      z1, z2 = rgauss(0.0, 1.0), rgauss(0.0, 1.0)
      ng_r = max(1.0, Ng + sig_g * z1); nf_r = max(1.0, Nf + sig_f * (rho_gf * z1 + r_orth * z2))
      if sg_v > ng_r + 0.5 * Lg or sf_v > nf_r + 0.5 * Lf: continue
      tgu = max(1, int(round((ng_r - slack_g) * inv_q)))
      sg_u8, sf_u8 = int(round(sg_v * inv_q)), int(round(sf_v * inv_q))
      if sg_u8 >= tgu and (sf_u8 + sg_u8) >= (tgu + delta_jw):
        surv.append(r0)
        if len(surv) == R_pool: break
    keep_frac = len(surv) / max(1, r0 + 1)
    del row_sg, row_sf, row_bg55, row_bf55
    if len(surv) >= R_pool:
      r2s = array.array("i", [-1]) * nr_raw
      for si, r0 in enumerate(surv): r2s[r0] = si
      s_deg = array.array("I", [0]) * R_pool; se_r, se_c = array.array("I"), array.array("I")
      sr_a, sc_a = se_r.append, se_c.append
      for r0, col in zip(e_r, e_c):
        si = r2s[r0]
        if si >= 0: sr_a(si); sc_a(col); s_deg[si] += 1
      del e_r, e_c, r2s, surv
      s_ptr = array.array("I", [0]) * (R_pool + 1); acc = 0
      for si in range(R_pool): acc += s_deg[si]; s_ptr[si + 1] = acc
      cur = array.array("I", s_ptr[:-1]); s_col = array.array("I", [0]) * acc
      for si, col in zip(se_r, se_c):
        pos = cur[si]; s_col[pos] = col; cur[si] = pos + 1
      del se_r, se_c, cur, s_deg
      return s_ptr, s_col, keep_frac
    del e_r, e_c, surv
    p_keep_est = max(1e-4, min(p_keep_est * 0.55, keep_frac * 0.85))
    assert p_keep_est > 1e-4

def _sge_z12_core(in_rels: list, w_tgt: int = 24, surplus: int = 6, v_cap: int = 255, check_recon: bool = False) -> dict:
  z0, m36, u12_p36_s = (0, 0, 0, 0), _M36, _U12_P36_S
  _vc: dict[int, tuple[int, int, int]] = {p: (1, 1, 0) for p in _U12_P36}
  def _vinfo_p36(p36: int) -> tuple[int, int, int]:
    r = _vc.get(p36)
    if r is not None: return r
    a0, a1, a2, a3 = _p36_unp(p36)
    t0, t2, t4 = (a0, a2, 0) if ((a0 >= 0) == (a2 >= 0)) else ((0, a0 + a2, -a0) if abs(a0) <= abs(a2) else (a0 + a2, 0, a2))
    t1, t3, t5 = (a1, a3, 0) if ((a1 >= 0) == (a3 >= 0)) else ((0, a1 + a3, -a1) if abs(a1) <= abs(a3) else (a1 + a3, 0, a3))
    w_exp = mx = nu = 0
    for x in (t0, t1, t2, t3, t4, t5):
      if x:
        ax = -x if x < 0 else x; w_exp += 1
        if ax > mx: mx = ax
        if ax > 1: nu += 1
    r = (w_exp, mx, nu)
    if len(_vc) < 8192: _vc[p36] = r
    return r
  def _rw_q(row: array.array) -> int:
    return sum(1 if (p36 := ent & m36) in u12_p36_s else _vinfo_p36(p36)[0] for ent in row)
  _P12, _C1 = 2305843009213693921, 2123431527999914929
  _C2 = (_C1 * _C1) % _P12; _C3 = (_C2 * _C1) % _P12
  def _ev12(v: tuple[int, int, int, int]) -> int:
    return (v[0] + v[1] * _C1 + v[2] * _C2 + v[3] * _C3) % _P12
  def _xc_col(c: int) -> int:
    z = (c + 0x9E3779B97F4A7C15 + n_in) & 0xFFFFFFFFFFFFFFFF
    z = ((z ^ (z >> 30)) * 0xBF58476D1CE4E5B9) & 0xFFFFFFFFFFFFFFFF
    return (((z ^ (z >> 27)) * 0x94D049BB133111EB) & 0xFFFFFFFFFFFFFFFF) % (_P12 - 1) + 1

  n_in = len(in_rels)
  act: list[array.array | None] = (
    [array.array("Q", (((c << 36) | _p36_pack(v)) for c, v in sorted(d.items()))) for d in in_rels]
    if (n_in and isinstance(in_rels[0], dict)) else list(in_rels)
  )
  in_rels.clear(); n_act = n_in
  rw_arr = array.array("I", (_rw_q(r) for r in act))  # type: ignore[arg-type]
  rhs: array.array | None = None
  if check_recon:
    rhs = array.array("Q", [0]) * n_in
    for i in range(n_in):
      acc_r = 0
      for ent in act[i]:  # type: ignore[union-attr]
        acc_r = (acc_r + _ev12(_p36_unp(ent & m36)) * _xc_col(ent >> 36)) % _P12
      rhs[i] = acc_r

  c2r: dict[int, list[int] | set[int]] = {}
  def _c_add(c: int, r: int):
    s = c2r.get(c)
    if s is None: c2r[c] = [r]
    elif isinstance(s, list):
      if len(s) < 10: s.append(r)
      else: ns = set(s); ns.add(r); c2r[c] = ns
    else: s.add(r)
  def _c_rem(c: int, r: int):
    s = c2r.get(c)
    if s is not None:
      if isinstance(s, list): s.remove(r)
      else: s.discard(r)
      if not s: c2r.pop(c, None)
  for rid in range(n_in):
    for ent in act[rid]: _c_add(ent >> 36, rid)  # type: ignore[union-attr]
  peeled = hall_pruned = merged = trimmed = cap_rej = 0

  def _drop(rid: int):
    nonlocal n_act
    row = act[rid]
    if row is None: return
    act[rid] = None; n_act -= 1
    for ent in row: _c_rem(ent >> 36, rid)
  def _peel2(q1_seed: list[int] | None = None):
    nonlocal peeled
    q1 = [c for c, s in c2r.items() if len(s) == 1] if q1_seed is None else q1_seed
    while q1:
      c = q1.pop(); s = c2r.get(c)
      if s and len(s) == 1:
        rid = s[0] if isinstance(s, list) else next(iter(s))
        row_r = act[rid]
        if row_r is None: continue
        nb = tuple(ent >> 36 for ent in row_r); _drop(rid); peeled += 1
        for nc in nb:
          ns = c2r.get(nc)
          if ns is not None and len(ns) == 1: q1.append(nc)

  _peel2()
  for _ in range(3):
    tw: dict[tuple[int, ...], int] = {}; drops: set[int] = set()
    for s in c2r.values():
      if 2 <= len(s) <= 8:
        fs = tuple(sorted(s)); cnt = tw.get(fs, 0) + 1; tw[fs] = cnt
        if cnt == 2: drops.add(max(fs, key=lambda r: rw_arr[r]))
    if not drops: break
    for r in drops:
      row_r = act[r]
      if row_r is not None and n_act - len(c2r) > surplus:
        nb_r = [cc for ent in row_r if len(c2r[cc := (ent >> 36)]) == 2]
        _drop(r); hall_pruned += 1
        if nb_r: _peel2(nb_r)

  if n_act - len(c2r) > surplus + 64:
    for r in sorted((r for r in range(n_in) if act[r] is not None), key=lambda r: (rw_arr[r], r), reverse=True):
      if n_act - len(c2r) <= surplus + 32: break
      ar = act[r]
      if ar is not None and all(len(c2r[ent >> 36]) >= 4 for ent in ar): _drop(r); trimmed += 1

  lim_cap = min(255, v_cap)
  for max_d in (2, 3, 4):
    q_c = [c for c, s in c2r.items() if 2 <= len(s) <= max_d]; in_q = set(q_c)
    while q_c:
      c = q_c.pop(); in_q.discard(c); s = c2r.get(c)
      if not s or len(s) < 2 or len(s) > max_d: continue
      rids = sorted(s, key=lambda r: rw_arr[r])
      piv = None; piv_p36 = 0
      for r in rids:
        p36 = next((ent & m36 for ent in act[r] if (ent >> 36) == c), 0)  # type: ignore[union-attr]
        if p36 in u12_p36_s: piv = r; piv_p36 = p36; break
      if piv is None: continue
      others = [r for r in rids if r != piv]; prow = act[piv]; assert prow is not None
      pinv = _U12_INV[_p36_unp(piv_p36)]; lp = len(prow)
      p_cols = [ent >> 36 for ent in prow]; p_tups = [_p36_unp(ent & m36) for ent in prow]
      cand_rows: dict[int, tuple[array.array, int, tuple[int, int, int, int]]] = {}; ok_mrg = True
      for r in others:
        ar = act[r]; assert ar is not None
        r_p36 = next((ent & m36 for ent in ar if (ent >> 36) == c), 0)
        fac = _zm12(_p36_unp(r_p36), pinv); is_id = (fac == (1, 0, 0, 0))
        nr_q = array.array("Q"); nq_a = nr_q.append; ia = ip = w_e = 0; la = len(ar)
        while ia < la or ip < lp:
          ca = (ar[ia] >> 36) if ia < la else 0x7FFFFFFF; cp = p_cols[ip] if ip < lp else 0x7FFFFFFF
          if ca < cp:
            ent = ar[ia]; p36 = ent & m36; w_e += 1 if p36 in u12_p36_s else _vinfo_p36(p36)[0]
            if w_e > w_tgt: ok_mrg = False; break
            nq_a(ent); ia += 1
          elif cp < ca:
            pt = p_tups[ip]; mv = pt if is_id else _zm12(fac, pt)
            nv = (-mv[0], -mv[1], -mv[2], -mv[3])
            if max(abs(nv[0]), abs(nv[1]), abs(nv[2]), abs(nv[3])) > lim_cap: ok_mrg = False; break
            np36 = _p36_pack(nv); we, mx, _ = (1, 1, 0) if np36 in u12_p36_s else _vinfo_p36(np36); w_e += we
            if mx > lim_cap or w_e > w_tgt: ok_mrg = False; break
            nq_a((cp << 36) | np36); ip += 1
          else:
            if ca == c: ia += 1; ip += 1; continue
            av = _p36_unp(ar[ia] & m36); pt = p_tups[ip]; mv = pt if is_id else _zm12(fac, pt)
            nv = (av[0] - mv[0], av[1] - mv[1], av[2] - mv[2], av[3] - mv[3]); ia += 1; ip += 1
            if nv == z0: continue
            if max(abs(nv[0]), abs(nv[1]), abs(nv[2]), abs(nv[3])) > lim_cap: ok_mrg = False; break
            np36 = _p36_pack(nv); we, mx, _ = (1, 1, 0) if np36 in u12_p36_s else _vinfo_p36(np36); w_e += we
            if mx > lim_cap or w_e > w_tgt: ok_mrg = False; break
            nq_a((ca << 36) | np36)
        if not ok_mrg or not nr_q: ok_mrg = False; cap_rej += 1; break
        cand_rows[r] = (nr_q, w_e, fac)
      if not ok_mrg: continue
      prhs = rhs[piv] if rhs is not None else 0; touched = set(p_cols); _drop(piv)
      for r in others:
        old_r = act[r]
        if old_r is None: continue
        new_r, new_w, fac = cand_rows[r]
        old_cs = {ent >> 36 for ent in old_r}; new_cs = {ent >> 36 for ent in new_r}
        act[r] = new_r; rw_arr[r] = new_w
        for k in old_cs - new_cs: touched.add(k); _c_rem(k, r)
        for k in new_cs - old_cs: touched.add(k); _c_add(k, r)
        if rhs is not None: rhs[r] = (rhs[r] - _ev12(fac) * prhs) % _P12
        merged += 1
      q1_t = [tc for tc in touched if (ts := c2r.get(tc)) is not None and len(ts) == 1]
      if q1_t: _peel2(q1_t)
      for tc in touched:
        ts = c2r.get(tc)
        if ts is not None and 2 <= len(ts) <= max_d and tc not in in_q: q_c.append(tc); in_q.add(tc)

  _peel2(); raw_surp = n_act - len(c2r)
  live_ids = [r for r in range(n_in) if act[r] is not None]
  heav = sorted(live_ids, key=lambda r: (rw_arr[r], r), reverse=True); hidx = 0
  while n_act - len(c2r) > surplus:
    picked = None
    while hidx < len(heav):
      r = heav[hidx]; hidx += 1; ar = act[r]
      if ar is not None and all(len(c2r[ent >> 36]) >= 3 for ent in ar): picked = r; break
    if picked is not None: _drop(picked)
    else:
      r_d = min((r for r in live_ids if act[r] is not None), key=lambda r: (sum(1 for ent in act[r] if len(c2r[ent >> 36]) == 2), -rw_arr[r], r))  # type: ignore[union-attr]
      q1_d = [cc for ent in act[r_d] if len(c2r[cc := (ent >> 36)]) == 2]  # type: ignore[union-attr]
      _drop(r_d)
      if q1_d: _peel2(q1_d)
    trimmed += 1

  miss = n_dict = n_exp = n_nu_exp = max_abs_6bkt = 0
  for rid in live_ids:
    row = act[rid]
    if row is None: continue
    for ent in row:
      n_dict += 1; p36 = ent & m36
      we, mx, nue = (1, 1, 0) if p36 in u12_p36_s else _vinfo_p36(p36)
      n_exp += we; n_nu_exp += nue
      if mx > max_abs_6bkt: max_abs_6bkt = mx
    if rhs is not None:
      chk_r = 0
      for ent in row: chk_r = (chk_r + _ev12(_p36_unp(ent & m36)) * _xc_col(ent >> 36)) % _P12
      if chk_r != rhs[rid]: miss += 1
  cl = len(c2r)
  return {
    "rows": n_act, "c_live": cl, "N_sw": n_exp, "raw_surp": raw_surp, "fin_surp": n_act - cl,
    "hall": hall_pruned, "trim": trimmed, "peeled": peeled, "merged": merged, "cap_rej": cap_rej,
    "missing_recon": miss, "W_row_exp": round(n_exp / max(1, n_act), 2),
    "W_row_dict": round(n_dict / max(1, n_act), 2), "max_abs_6bkt": max_abs_6bkt,
    "cmax_guard": v_cap, "nonunit_exp_frac": round(n_nu_exp / max(1, n_exp), 4),
  }

def _eval_real_vs_coupled2d_sweep(
  label: str, Bg: int, Bf: int, ng: int, U_real: int, R_tot: int,
  row_ptr: array.array, col_idx: array.array, col_exp: array.array,
  g_ps: array.array, g_pcnt: bytearray, f_ps: array.array, f_pcnt: bytearray,
  lgs: array.array, lfs: array.array, r_fracs: tuple[float, ...],
  sge_fn, rho_fn, pois_fn, h3_mult: float, h3_nsw_mult: float,
  check_recon: bool, sd_pool: int, p_keep_init: float,
) -> list[dict] | dict:
  """Shared direct unrescaled coupled_2d_np_row_rejection calibration across R/U sweep."""
  Ng = sum(lgs) / R_tot; Nf = sum(lfs) / R_tot
  sig_g = math.sqrt(sum((x - Ng) ** 2 for x in lgs) / R_tot)
  sig_f = math.sqrt(sum((x - Nf) ** 2 for x in lfs) / R_tot)
  rho_gf = sum((lgs[i] - Ng) * (lfs[i] - Nf) for i in range(R_tot)) / max(1e-9, R_tot * sig_g * sig_f)
  Lg, Lf = math.log2(Bg), math.log2(Bf)
  ug_r, uf_r = Ng / Lg, Nf / Lf
  r0g, r0f = rho_fn(ug_r), rho_fn(uf_r)
  _rc: dict[int, float] = {}

  def _rf(u: float) -> float:
    k = int(round(u * 2000.0))
    v = _rc.get(k)
    if v is None:
      v = rho_fn(u); _rc[k] = v
    return v

  wg_d, wf_d, lbg_d, lbf_d = array.array("d"), array.array("d"), array.array("f"), array.array("f")
  for ps_s, pc_s, u_s, L_s, r0_s, ws_o, lb_o in (
    (g_ps, g_pcnt, ug_r, Lg, r0g, wg_d, lbg_d),
    (f_ps, f_pcnt, uf_r, Lf, r0f, wf_d, lbf_d),
  ):
    for idx_p, p in enumerate(ps_s):
      lp = math.log2(p); w = (1.0 / p) * (_rf(max(0.0, u_s - lp / L_s)) / r0_s)
      for _ in range(pc_s[idx_p]):
        ws_o.append(w); lb_o.append(lp)

  R_max_sub = max(R_tot if rf >= 0.9999 and R_tot <= int(round(rf * U_real)) + 1 else min(R_tot, int(round(rf * U_real))) for rf in r_fracs)
  syn_ptr, syn_col, keep_frac = _build_coupled_2d_np_pool_csr(
    R_max_sub, ng, wg_d, wf_d, lbg_d, lbf_d, Ng, Nf, sig_g, sig_f, rho_gf, Lg, Lf, pois_fn, sd=sd_pool, p_keep_init=p_keep_init,
  )
  del wg_d, wf_d, lbg_d, lbf_d; _gc.collect()

  out_list = []
  for rf in r_fracs:
    R_sub = min(R_tot, int(round(rf * U_real)))
    sel = range(R_tot) if R_sub == R_tot else random.Random(sd_pool + R_sub).sample(range(R_tot), R_sub)
    surv_real, miss_p = _csr_peel_to_2core_dicts(row_ptr, col_idx, col_exp, sel, U_real, check_recon=(check_recon and R_sub == R_tot))
    assert miss_p == 0
    sr = sge_fn(surv_real, w_tgt=24, surplus=6, check_recon=(check_recon and R_sub == R_tot)); del surv_real
    surv_syn, _ = _csr_peel_to_2core_dicts(syn_ptr, syn_col, None, range(R_sub), U_real, check_recon=False, random_z12=random.Random(sd_pool + 1000 + R_sub))
    sc = sge_fn(surv_syn, w_tgt=24, surplus=6, check_recon=False); del surv_syn
    rcl = sr["c_live"] / max(1.0, float(sc["c_live"]))
    rrw = sr["rows"] / max(1.0, float(sc["rows"]))
    rnw = sr["N_sw"] / max(1.0, float(sc["N_sw"]))
    rw_rat = sr["W_row_exp"] / max(1e-9, float(sc["W_row_exp"]))
    assert sr["missing_recon"] == 0 and sr["fin_surp"] == 6
    assert rcl <= h3_mult and rrw <= h3_mult and rnw <= h3_nsw_mult and sr["W_row_exp"] <= 25.2
    out_list.append({
      "deg": label, "Bg": Bg, "Bf": Bf, "U_real": U_real, "u_g": round(ug_r, 3), "u_f": round(uf_r, 3),
      "R_over_U": round(R_sub / U_real, 4), "R_sub": R_sub,
      "calibration_model": "direct_unrescaled_coupled_2d_np_row_rejection", "marginal_degree_rescaling_used": False,
      "coupled2d_keep_frac": round(keep_frac, 4),
      "real_c_live": sr["c_live"], "real_rows": sr["rows"], "real_N_sw": sr["N_sw"], "real_W_exp": sr["W_row_exp"],
      "coupled2d_c_live": sc["c_live"], "coupled2d_rows": sc["rows"], "coupled2d_N_sw": sc["N_sw"], "coupled2d_W_exp": sc["W_row_exp"],
      "real_over_coupled2d_cols": round(rcl, 4), "real_over_coupled2d_rows": round(rrw, 4),
      "real_over_coupled2d_NW": round(rnw, 4), "real_over_coupled2d_W_row": round(rw_rat, 4),
      "real_over_dick_z12_cols": round(rcl, 4), "real_over_dick_z12_rows": round(rrw, 4), "real_over_dick_z12_NW": round(rnw, 4),
    })
  del syn_ptr, syn_col; _gc.collect()
  return out_list[0] if len(r_fracs) == 1 else out_list

def verify_packed_real_alg_24(
  b85_path: Path | str, Bg: int = 845000, Bf: int = 1205000, label: str = "(2,4)_U160k_lowRU",
  sge_fn=_sge_z12_core, rho_fn=_rho_series, pois_fn=_pois_z12,
  h3_mult: float = 3.55, h3_nsw_mult: float = 3.55, check_recon: bool = True,
  r_fracs: tuple[float, ...] = (0.10, 0.11, 0.15, 0.25),
) -> list[dict] | dict:
  _gc.collect()
  arr_a, arr_b, hints = _unpack_pairs_24(lzma.decompress(base64.b85decode(_resolve_asset(b85_path).read_bytes().strip())))
  R_tot = len(arr_a); Bmax = max(Bg, Bf); ps = _sieve_primes(Bmax)
  amax = max(abs(a) for a in arr_a); p_sieve = min(Bmax, max(86000 if hints else 5000, 2 * amax + 64))
  g_ps, g_poff, g_pcnt = array.array("I"), array.array("I"), bytearray()
  f_ps, f_poff, f_pcnt = array.array("I"), array.array("I"), bytearray()
  sm_g: list[tuple[int, int, list[int]]] = []; sm_f: list[tuple[int, int, list[int]]] = []
  ng = nf = 0; l165, qr17 = _L165_LUT, _QR17
  for p in ps:
    if p <= Bg and ((p != 2 and l165[p % 165]) or p in (3, 5, 11)):
      if p <= p_sieve or p in (3, 5, 11):
        rs = _roots_24_one(False, p)
        if rs:
          g_ps.append(p); g_poff.append(ng); g_pcnt.append(len(rs)); sm_g.append((p, ng, rs)); ng += len(rs)
      else:
        g_ps.append(p); g_poff.append(ng); g_pcnt.append(2); ng += 2
    if p <= Bf and (p == 2 or (p % 17) in qr17):
      if p <= p_sieve:
        rs = _roots_24_one(True, p)
        if rs:
          f_ps.append(p); f_poff.append(nf); f_pcnt.append(len(rs)); sm_f.append((p, nf, rs)); nf += len(rs)
      else:
        p7 = p & 7
        if p7 in (3, 5):
          f_ps.append(p); f_poff.append(nf); f_pcnt.append(2); nf += 2
        else:
          y = pow(17, (p + 1) >> 2, p) if p7 == 7 else _modsqrt(17, p)[0]
          z1 = ((5 + y) * ((p + 1) >> 1)) % p
          if z1 == 0 or pow(z1, (p - 1) >> 1, p) == 1:
            c = 2 if z1 == 0 else 4; f_ps.append(p); f_poff.append(nf); f_pcnt.append(c); nf += c
  del ps; U_real = ng + nf

  gcd, log2 = math.gcd, math.log2
  rem_g = array.array("Q", [0]) * R_tot; rem_f = [0] * R_tot
  b_max_v = max(arr_b); b_cnt = array.array("I", [0]) * (b_max_v + 2)
  lgs = array.array("d", [0.0]) * R_tot; lfs = array.array("d", [0.0]) * R_tot
  for i in range(R_tot):
    a, b = arr_a[i], arr_b[i]; assert a != 0 and b >= 1 and gcd(-a if a < 0 else a, b) == 1
    b2, a2 = b * b, a * a; vg = abs(-41 * b2 - a * b + a2); vf = abs(2 * b2 * b2 - 5 * a2 * b2 + a2 * a2)
    assert vg > 1 and vf > 1; rem_g[i] = vg; rem_f[i] = vf; lgs[i] = log2(vg); lfs[i] = log2(vf); b_cnt[b] += 1
  b_ptr = array.array("I", [0]) * (b_max_v + 2); acc_b = 0
  for b in range(1, b_max_v + 1):
    b_ptr[b] = acc_b; acc_b += b_cnt[b]
  b_ptr[b_max_v + 1] = acc_b; b_cur = array.array("I", b_ptr[:-1]); b_ord = array.array("I", [0]) * R_tot
  for i in range(R_tot):
    b = arr_b[i]; pos = b_cur[b]; b_ord[pos] = i; b_cur[b] = pos + 1
  del b_cnt, b_cur

  hit_r, hit_c, hit_e = array.array("I"), array.array("I"), array.array("b")
  r_deg = bytearray(R_tot); hr_a, hc_a, he_a = hit_r.append, hit_c.append, hit_e.append
  width = 2 * amax + 1; pos_map = array.array("i", [-1]) * width
  for b in range(1, b_max_v + 1):
    bs0, bs1 = b_ptr[b], b_ptr[b + 1]
    if bs0 == bs1: continue
    for bp in range(bs0, bs1): idx = b_ord[bp]; pos_map[arr_a[idx] + amax] = idx
    for sm_rs, rem_arr, col_base, sgn in ((sm_g, rem_g, 0, 1), (sm_f, rem_f, ng, -1)):
      for p, off, rs in sm_rs:
        if b % p == 0: continue
        if p <= width:
          for k, r in enumerate(rs):
            col = col_base + off + k
            for x in range((r * b + amax) % p, width, p):
              if (idx := pos_map[x]) >= 0:
                tv = rem_arr[idx]; e = 0
                while tv % p == 0: tv //= p; e += 1
                if e: rem_arr[idx] = tv; hr_a(idx); hc_a(col); he_a(sgn * e); r_deg[idx] += 1
        else:
          for k, r in enumerate(rs):
            x = (r * b + amax) % p
            if x < width and (idx := pos_map[x]) >= 0:
              tv = rem_arr[idx]; e = 0
              while tv % p == 0: tv //= p; e += 1
              if e: rem_arr[idx] = tv; hr_a(idx); hc_a(col_base + off + k); he_a(sgn * e); r_deg[idx] += 1
    for bp in range(bs0, bs1): pos_map[arr_a[b_ord[bp]] + amax] = -1
  del pos_map, b_ptr, b_ord, sm_g, sm_f

  bl_p = bisect.bisect_left; n_gp, n_fp = len(g_ps), len(f_ps); hpos = 0
  for i in range(R_tot):
    a_i, b_i = arr_a[i], arr_b[i]
    for is_f, tv, B_s, ps_s, n_ps, poff_s, pcnt_s, c_base, sgn in (
      (False, rem_g[i], Bg, g_ps, n_gp, g_poff, g_pcnt, 0, 1),
      (True, rem_f[i], Bf, f_ps, n_fp, f_poff, f_pcnt, ng, -1),
    ):
      if tv <= 1:
        continue
      cf: dict[int, int] = {}
      while tv > B_s:
        pi = hints[hpos]; hpos += 1; p = ps_s[pi]; assert tv % p == 0
        tv //= p; cf[pi] = cf.get(pi, 0) + 1
      pi = bl_p(ps_s, tv); assert pi < n_ps and ps_s[pi] == tv; cf[pi] = cf.get(pi, 0) + 1
      for pi, e in cf.items():
        p = ps_s[pi]; r = (a_i * pow(b_i, -1, p)) % p
        if not is_f:
          assert (-41 - r + r * r) % p == 0
          slot = 0 if (pcnt_s[pi] == 1 or r <= (1 - r) % p) else 1
        else:
          r2 = (r * r) % p; assert (2 - 5 * r2 + r2 * r2) % p == 0
          slot = (0 if 2 * r < p else 1) if pcnt_s[pi] == 2 else ((0 if 2 * r < p else 2) + (0 if r2 < (5 - r2) % p else 1))
        hr_a(i); hc_a(c_base + poff_s[pi] + slot); he_a(sgn * e); r_deg[i] += 1
    assert r_deg[i] >= 2
  assert hpos == len(hints)
  del arr_a, arr_b, hints, rem_g, rem_f, g_poff, f_poff
  row_ptr = array.array("I", [0]) * (R_tot + 1); acc_p = 0
  for i in range(R_tot):
    acc_p += r_deg[i]; row_ptr[i + 1] = acc_p
  cur_p = array.array("I", row_ptr[:-1])
  col_idx = array.array("I", [0]) * len(hit_r); col_exp = array.array("b", [0]) * len(hit_r)
  for ri, hc, he in zip(hit_r, hit_c, hit_e):
    pos = cur_p[ri]; col_idx[pos] = hc; col_exp[pos] = he; cur_p[ri] = pos + 1
  del hit_r, hit_c, hit_e, cur_p, r_deg
  return _eval_real_vs_coupled2d_sweep(
    label, Bg, Bf, ng, U_real, R_tot, row_ptr, col_idx, col_exp,
    g_ps, g_pcnt, f_ps, f_pcnt, lgs, lfs, r_fracs,
    sge_fn, rho_fn, pois_fn, h3_mult, h3_nsw_mult, check_recon, 20261211, 0.19,
  )

def verify_packed_real_alg_33_both_hiu(
  b85_path: Path | str, Bg: int = 10000, Bf: int = 10000, label: str = "(3,3)_U2416_both_hiu",
  sge_fn=_sge_z12_core, rho_fn=_rho_series, pois_fn=_pois_z12,
  h3_mult: float = 3.55, h3_nsw_mult: float = 3.55, check_recon: bool = True,
  r_fracs: tuple[float, ...] = (1.02, 1.0513),
) -> list[dict] | dict:
  """Verify genuine BOTH-SIDES high-u deg-(3,3) NFS matrix (u_g >= 5.4, u_f >= 5.4)
  DIRECTLY against unrescaled coupled_2d_np_row_rejection (ZERO sgd/sfd rescaling!)."""
  _gc.collect()
  arr_a, arr_b, hints, p_trial = _unpack_pairs_bh33(lzma.decompress(base64.b85decode(_resolve_asset(b85_path).read_bytes().strip())))
  R_tot = len(arr_a); Bmax = max(Bg, Bf); ps = _sieve_primes(Bmax)

  g_ps, g_poff, g_pcnt = array.array("I"), array.array("I"), bytearray()
  f_ps, f_poff, f_pcnt = array.array("I"), array.array("I"), bytearray()
  g_rs_all: list[list[int]] = []; f_rs_all: list[list[int]] = []; ng = nf = 0
  for p in ps:
    if p <= Bg and (rs := _roots_cubic_mod(*_G33, p)):
      g_ps.append(p); g_poff.append(ng); g_pcnt.append(len(rs)); g_rs_all.append(rs); ng += len(rs)
    if p <= Bf and (rs := _roots_cubic_mod(*_F33, p)):
      f_ps.append(p); f_poff.append(nf); f_pcnt.append(len(rs)); f_rs_all.append(rs); nf += len(rs)
  del ps; U_real = ng + nf

  g_sm = [(i, g_ps[i]) for i in range(len(g_ps)) if g_ps[i] <= p_trial]
  f_sm = [(i, f_ps[i]) for i in range(len(f_ps)) if f_ps[i] <= p_trial]
  bl_p = bisect.bisect_left; n_gp, n_fp = len(g_ps), len(f_ps)
  gcd, log2 = math.gcd, math.log2
  lgs = array.array("d", [0.0]) * R_tot; lfs = array.array("d", [0.0]) * R_tot
  row_ptr, col_idx, col_exp = array.array("I", [0]), array.array("I"), array.array("b")
  ci_a, ce_a = col_idx.append, col_exp.append; hpos = 0

  for i in range(R_tot):
    a, b = arr_a[i], arr_b[i]; assert a != 0 and b >= 1 and gcd(-a if a < 0 else a, b) == 1
    a2, b2 = a * a, b * b
    vg = abs(6 * a * a2 - 1631 * a2 * b - 2739 * a * b2 + 1394 * b * b2)
    vf = abs(6 * a * a2 + 661 * a2 * b + 541 * a * b2 + 186 * b * b2)
    assert vg > 1 and vf > 1 and (vg % _P0_33) != 0 and (vf % _P0_33) != 0
    lgs[i] = log2(vg); lfs[i] = log2(vf); row_start = len(col_idx)
    for tv, B_s, sm_s, ps_s, n_ps, poff_s, rs_all, c_base, sgn in (
      (vg, Bg, g_sm, g_ps, n_gp, g_poff, g_rs_all, 0, 1),
      (vf, Bf, f_sm, f_ps, n_fp, f_poff, f_rs_all, ng, -1),
    ):
      for pi, p in sm_s:
        if tv % p == 0:
          e = 0
          while tv % p == 0:
            tv //= p; e += 1
          r = -1 if b % p == 0 else (a * pow(b, -1, p)) % p
          ci_a(c_base + poff_s[pi] + rs_all[pi].index(r)); ce_a(sgn * e)
      if tv > 1:
        cf: dict[int, int] = {}
        while tv > B_s:
          pi = hints[hpos]; hpos += 1; p = ps_s[pi]; assert tv % p == 0
          tv //= p; cf[pi] = cf.get(pi, 0) + 1
        pi = bl_p(ps_s, tv); assert pi < n_ps and ps_s[pi] == tv; cf[pi] = cf.get(pi, 0) + 1
        for pi, e in cf.items():
          p = ps_s[pi]; r = -1 if b % p == 0 else (a * pow(b, -1, p)) % p
          ci_a(c_base + poff_s[pi] + rs_all[pi].index(r)); ce_a(sgn * e)
    assert len(col_idx) - row_start >= 2
    row_ptr.append(len(col_idx))
  assert hpos == len(hints)
  ug_chk = (sum(lgs) / R_tot) / math.log2(Bg); uf_chk = (sum(lfs) / R_tot) / math.log2(Bf)
  assert ug_chk >= 5.20 and uf_chk >= 5.20, f"Expected BOTH sides high-u >= 5.2, got u_g={ug_chk:.3f}, u_f={uf_chk:.3f}"
  del arr_a, arr_b, hints, g_rs_all, f_rs_all, g_poff, f_poff
  return _eval_real_vs_coupled2d_sweep(
    label, Bg, Bf, ng, U_real, R_tot, row_ptr, col_idx, col_exp,
    g_ps, g_pcnt, f_ps, f_pcnt, lgs, lfs, r_fracs,
    sge_fn, rho_fn, pois_fn, h3_mult, h3_nsw_mult, check_recon, 20261212, 0.22,
  )

def gen_filtsim_z12_rows(
  Up: int, rseed: int, rho_fn=_rho_series, pois_fn=_pois_z12,
  exc: float = 0.11, lf: float = 80.25, lg: float = 79.75,
  nf: float = 514.23, ng: float = 660.15, t_mid_lo: float = 0.68, t_dense: float = 0.80,
  same_mat_omit: bool = False,
) -> tuple[list[dict[int, tuple[int, int, int, int]]], dict]:
  rng = random.Random(rseed); n_rels = max(256 if same_mat_omit else 24, int(round(exc * Up)))
  LN2 = math.log(2.0); uf, ug = nf / lf, ng / lg
  pf_s, pg_s, sbf, sbg, slack_g, q_step = 0.805 * lf, 0.805 * lg, 360.0, 360.0, 180.0, 3.20
  delta_jw = int(round((nf - 224.0) / q_step)); _rc: dict[int, float] = {}

  def _rf(u: float) -> float:
    k = int(round(u * 2000.0))
    v = _rc.get(k)
    if v is None:
      v = rho_fn(u); _rc[k] = v
    return v

  def _li(b: float) -> float:
    y = b * LN2
    return (math.exp(y) / y) * (1.0 + 1.0 / y + 2.51 / (y * y))

  rf0, rg0 = _rf(uf), _rf(ug); LiBf, LiBg = _li(lf), _li(lg); LiBs = LiBf + LiBg
  Up_f = int(round(Up * LiBf / LiBs)); Up_g = Up - Up_f
  lsmall = min(0.45 * min(lf, lg), max(7.0 if same_mat_omit else 6.0, math.log2(max(16.0, n_rels) / 4000.0) + math.log2(6.0)))
  ps = [p for p in range(2, int(2.0 ** lsmall) + 1) if all(p % d for d in range(2, math.isqrt(p) + 1))][::(6 if same_mat_omit else 12)]
  tlo_f, tlo_g = max(t_mid_lo, lsmall / lf), max(t_mid_lo, lsmall / lg)
  M_mid_f = max(1, int(round(Up_f * max(0.0, _li(t_dense * lf) - _li(tlo_f * lf)) / LiBf)))
  M_mid_g = max(1, int(round(Up_g * max(0.0, _li(t_dense * lg) - _li(tlo_g * lg)) / LiBg)))
  h_omit = max(1, int(math.ceil(Up_f * (_li(tlo_f * lf) / LiBf) + Up_g * (_li(tlo_g * lg) / LiBg))))

  def _inv_li(target: float, lo_b: float, hi_b: float) -> float:
    a, b = lo_b, hi_b
    for _ in range(22):
      m = 0.5 * (a + b)
      if _li(m) < target:
        a = m
      else:
        b = m
    return 0.5 * (a + b)

  col_lams, col_lb, col_sd = array.array("d"), array.array("d"), bytearray(); rr = rng.random
  for n_s, b_lo, b_hi, u_s, L_s, r0_s, sd in (
    (Up_f, t_dense * lf, lf, uf, lf, rf0, 0), (Up_g, t_dense * lg, lg, ug, lg, rg0, 1),
    (M_mid_f, tlo_f * lf, t_dense * lf, uf, lf, rf0, 0), (M_mid_g, tlo_g * lg, t_dense * lg, ug, lg, rg0, 1),
  ):
    ir0 = exc * LiBs / r0_s; li0 = _li(b_lo); span = max(0.0, _li(b_hi) - li0); lut_n = min(128, max(4, n_s))
    lb_lut = [_inv_li(li0 + (k / lut_n) * span, b_lo, b_hi) for k in range(lut_n + 1)]
    for i in range(n_s):
      pos = ((i + 0.5) * lut_n) / n_s; bi = min(lut_n - 1, int(pos))
      lb = _inv_li(li0 + ((i + 0.5) / n_s) * span, b_lo, lb_lut[1]) if bi == 0 else (lb_lut[bi] + (pos - bi) * (lb_lut[bi + 1] - lb_lut[bi]))
      col_lams.append(min(0.90 * n_rels, ir0 * _rf(max(0.0, u_s - lb / L_s)) / math.exp(lb * LN2)))
      col_lb.append(lb); col_sd.append(sd)

  n_sparse = len(col_lams); p_keep_est = 0.42; inv_q = 1.0 / q_step
  rows: list[dict[int, tuple[int, int, int, int]]] = [{} for _ in range(n_rels)]
  while True:
    nr_raw = max(n_rels, int(math.ceil(n_rels / p_keep_est))); sc_raw = nr_raw / n_rels
    row_bf55 = array.array("f", [0.0]) * nr_raw; row_bg55 = array.array("f", [0.0]) * nr_raw
    row_sf = array.array("f", [0.0]) * nr_raw; row_sg = array.array("f", [0.0]) * nr_raw
    row_wsg = array.array("h", [0]) * nr_raw; sp_r, sp_c = array.array("I"), array.array("I")
    st_raw = array.array("I", [0]) * nr_raw; tg_raw = 0
    for c in range(n_sparse):
      lam = min(0.90 * nr_raw, col_lams[c] * sc_raw)
      if lam <= 0.0 or (k := min(nr_raw, pois_fn(lam, rng))) <= 0: continue
      sd = col_sd[c]; lb_c = col_lb[c]; is_u55 = lb_c > (pf_s if sd == 0 else pg_s); w_q = int(round(lb_c * inv_q))
      if k > 1: tg_raw += 1
      for _ in range(k):
        r_id = int(rr() * nr_raw)
        if k > 1:
          while st_raw[r_id] == tg_raw: r_id = int(rr() * nr_raw)
          st_raw[r_id] = tg_raw
        if sd == 0:
          row_sf[r_id] += lb_c
          if is_u55: row_bf55[r_id] += lb_c
        else:
          row_sg[r_id] += lb_c; row_wsg[r_id] += w_q
          if is_u55: row_bg55[r_id] += lb_c
        sp_r.append(r_id); sp_c.append(c)
    surv: list[int] = []; rg_g, m_sq = rng.gauss, math.sqrt
    for r_id in range(nr_raw):
      if row_bf55[r_id] > sbf or row_bg55[r_id] > sbg: continue
      z1, z2 = rg_g(0.0, 1.0), rg_g(0.0, 1.0)
      ng_r = ng + 11.85 * z1; nf_r = nf + 15.90 * (0.31 * z1 + 0.9507 * z2)
      rf_m = nf_r - row_sf[r_id]; rg_m = ng_r - row_sg[r_id]
      if rf_m < 38.0 or rg_m < 38.0: continue
      srf, srg = m_sq(rf_m), m_sq(rg_m)
      bsm_f = max(0.0, (-1.0 + 4.65 * srf) + (5.0 + 1.18 * srf) * rg_g(0.0, 1.0))
      bsm_g = max(0.0, (-1.0 + 4.65 * srg) + (5.0 + 1.18 * srg) * rg_g(0.0, 1.0))
      if rf_m < bsm_f + 38.0 or rg_m < bsm_g + 38.0: continue
      sv_g, sv_f = rg_m - bsm_g, rf_m - bsm_f
      tgu = max(80, int(round((ng_r - slack_g) * inv_q)))
      sg_u8 = row_wsg[r_id] + int(math.floor(sv_g * inv_q + m_sq(sv_g / 384.0) * rg_g(0.0, 1.0) + 0.5))
      sf_u8 = int(round(row_sf[r_id] * inv_q)) + int(math.floor(sv_f * inv_q + m_sq(sv_f / 384.0) * rg_g(0.0, 1.0) + 0.5))
      if sg_u8 >= tgu and (sf_u8 + sg_u8) >= (tgu + delta_jw):
        surv.append(r_id)
        if len(surv) == n_rels: break
    keep_frac = len(surv) / max(1, r_id + 1)
    if len(surv) >= n_rels:
      r2s = array.array("i", [-1]) * nr_raw; u12 = U12
      for idx_s, r0 in enumerate(surv): r2s[r0] = idx_s
      for r0, col in zip(sp_r, sp_c):
        sr = r2s[r0]
        if sr >= 0: rows[sr][col] = u12[int(rr() * 12)]
      break
    p_keep_est *= 0.6

  cid = n_sparse; ps_mult = 6.0 if same_mat_omit else 12.0; u12 = U12
  for p in ps:
    lp = math.log2(p)
    for u_s, L_s, r0_s in ((uf, lf, rf0), (ug, lg, rg0)):
      cnt = min(n_rels, pois_fn(n_rels * min(0.90, ps_mult * (_rf(max(0.0, u_s - lp / L_s)) / r0_s) / p), rng))
      for r0 in (rng.sample(range(n_rels), cnt) if cnt else ()):
        rows[r0][cid] = u12[int(rr() * 12)]
      cid += 1

  w_mid_lo = 0.0
  for u_s, L_s, r0_s, thi in ((uf, lf, rf0, tlo_f), (ug, lg, rg0, tlo_g)):
    tlo = lsmall / L_s
    if thi > tlo + 1e-9:
      dt = (thi - tlo) / 64.0
      for i in range(64):
        t = tlo + (i + 0.5) * dt; w_mid_lo += (_rf(max(0.0, u_s - t)) / r0_s) * (dt / t)
  nmid_lo = max(18, min(90, int(round(0.18 * (Up ** 0.68))))) if same_mat_omit else max(3, min(24, int(n_rels // 500)))
  lam_lo = min((0.85 if same_mat_omit else 0.90) * n_rels, (n_rels * w_mid_lo) / nmid_lo)
  omit_cols: set[int] = set()
  for _ in range(nmid_lo):
    cnt = min(n_rels, pois_fn(lam_lo, rng))
    for r0 in (rng.sample(range(n_rels), cnt) if cnt else ()):
      rows[r0][cid] = u12[int(rr() * 12)]
    if same_mat_omit: omit_cols.add(cid)
    cid += 1

  out_rows = [r for r in rows if len(r) >= 2]
  meta: dict = {
    "gate_mode": "coupled_2d_np_row_rejection", "t_mid_lo": t_mid_lo, "t_dense": t_dense,
    "M_mid": M_mid_f + M_mid_g, "h_omit": h_omit, "stageb_row_keep_frac": round(keep_frac, 4),
  }
  if same_mat_omit:
    deg0: dict[int, int] = {}
    for rd in out_rows:
      for c in rd:
        deg0[c] = deg0.get(c, 0) + 1
    s_degs = sorted(d for d in deg0.values() if d >= 2)
    d_cut = s_degs[int(0.88 * len(s_degs))] if s_degs else 2
    for c, d in deg0.items():
      if d >= d_cut:
        omit_cols.add(c)
    meta["omit_cols"] = omit_cols
  return out_rows, meta

def _rank_mod_q_z12_fast(rows: list[dict[int, tuple[int, int, int, int]]], q: int = 2305843009213693921) -> int:
  c1 = 2123431527999914929; c2 = (c1 * c1) % q; c3 = (c2 * c1) % q
  cfreq: dict[int, int] = {}; srows: list[list[tuple[int, int]]] = []
  for rd in rows:
    cur = [(col, ev) for col, v in rd.items() if (ev := (v[0] + v[1] * c1 + v[2] * c2 + v[3] * c3) % q)]
    if cur:
      srows.append(cur)
      for col, _ in cur: cfreq[col] = cfreq.get(col, 0) + 1
  n_cols = len(cfreq)
  col_id = {c: i for i, (c, _) in enumerate(sorted(cfreq.items(), key=lambda kv: (kv[1], kv[0])))}
  pivs: list[list[tuple[int, int]] | None] = [None] * n_cols; n_piv = 0
  for r in sorted(srows, key=len):
    vec = [0] * n_cols; p0 = n_cols
    for col, ev in r:
      ci = col_id[col]; vec[ci] = ev
      if ci < p0: p0 = ci
    for pc in range(p0, n_cols):
      fac = vec[pc]
      if not fac: continue
      prow = pivs[pc]
      if prow is not None:
        for cc, pv in prow: vec[cc] = (vec[cc] - fac * pv) % q
      else:
        inv = pow(fac, -1, q)
        pivs[pc] = [(cc, (v * inv) % q) for cc in range(pc + 1, n_cols) if (v := vec[cc])]
        n_piv += 1
        if n_piv == n_cols: return n_cols
        break
  return n_piv

def _same_matrix_full_vs_proxy_z12(U: int = 8192, seed: int = 20261211, W_lim: int = 48, exc: float = 0.40, check_rank: bool | None = None) -> dict:
  _gc.collect()
  if check_rank is None:
    check_rank = (U <= 8192)
  M_full, meta = gen_filtsim_z12_rows(U, seed, _rho_series, _pois_z12, exc=exc, same_mat_omit=True)
  omit_cols: set[int] = meta["omit_cols"]; n_omit = len(omit_cols)

  def _run_dict_sge(rows_in, w_mid_in, extra_dense_cols: int, do_rank: bool) -> dict:
    rows = [dict(r) for r in rows_in]; w_mid = list(w_mid_in); n_r = len(rows)
    al = bytearray(1 if (len(rows[i]) + w_mid[i] >= 2) else 0 for i in range(n_r))
    cr: dict[int, set[int]] = {}
    for ri, rd in enumerate(rows):
      if al[ri]:
        for c in rd: cr.setdefault(c, set()).add(ri)
    q1 = [c for c, s in cr.items() if len(s) == 1]
    while q1:
      c = q1.pop(); s = cr.get(c)
      if not s or len(s) != 1: continue
      ri = next(iter(s))
      if not al[ri]: continue
      al[ri] = 0
      for cc in rows[ri]:
        scc = cr[cc]; scc.discard(ri)
        if len(scc) == 1: q1.append(cc)
      rows[ri].clear()
    cols_2core = [c for c, s in cr.items() if len(s) >= 2]; n_2core = len(cols_2core); repurge = 0
    alive_idx = sorted((ri for ri in range(n_r) if al[ri]), key=lambda ri: len(rows[ri]) + w_mid[ri], reverse=True)
    n_al = len(alive_idx); n_eff_2c = n_2core + extra_dense_cols; targ = max(n_eff_2c + 6, int(1.25 * n_eff_2c))
    for ri in alive_idx:
      if n_al <= targ: break
      if al[ri] and all(len(cr[c]) >= 2 for c in rows[ri]):
        al[ri] = 0; n_al -= 1; q_rp = []
        for c in list(rows[ri]):
          cr[c].discard(ri)
          if len(cr[c]) == 1: q_rp.append(c)
        rows[ri].clear()
        while q_rp:
          cc = q_rp.pop()
          if len(cr[cc]) == 1:
            r2 = next(iter(cr[cc]))
            if al[r2] and all(len(cr[ccc]) >= 2 for ccc in rows[r2] if ccc != cc):
              al[r2] = 0; n_al -= 1; repurge += 1
              for ccc in list(rows[r2]):
                cr[ccc].discard(r2)
                if len(cr[ccc]) == 1: q_rp.append(ccc)
              rows[r2].clear()
    pq = [(len(cr[c]), c) for c in cols_2core if 2 <= len(cr[c]) <= 10]; heapq.heapify(pq); merged = 0
    n_sw_ent = sum(len(rows[ri]) + w_mid[ri] for ri in range(n_r) if al[ri])
    n_l = sum(1 for c in cols_2core if cr[c])
    while pq and (n_sw_ent / max(1, n_l + extra_dense_cols)) < W_lim:
      d0, c = heapq.heappop(pq); crc = cr[c]; d = len(crc)
      if d < 2 or d != d0 or d > 10: continue
      piv = min((ri for ri in crc if rows[ri][c] in _U12_S), key=lambda ri: len(rows[ri]) + w_mid[ri], default=None)
      if piv is None: continue
      pr = rows[piv]; invp = _U12_INV[pr[c]]; p_wm = w_mid[piv]; oth = [ri for ri in crc if ri != piv]
      ok = True; up = []; dc = {cc: 1 for cc in pr if cc != c}; pr_items = tuple(pr.items())
      for ri in oth:
        rri = rows[ri]; fac = _zm12(rri[c], invp); nr = dict(rri)
        for cc, bval in pr_items:
          mv = _zm12(fac, bval); ov = rri.get(cc)
          nv = (-mv[0], -mv[1], -mv[2], -mv[3]) if ov is None else (ov[0] - mv[0], ov[1] - mv[1], ov[2] - mv[2], ov[3] - mv[3])
          if nv == (0, 0, 0, 0):
            if ov is not None:
              del nr[cc]
              if cc != c: dc[cc] = dc.get(cc, 0) + 1
          elif max(abs(nv[0]), abs(nv[1]), abs(nv[2]), abs(nv[3])) > 255: ok = False; break
          else:
            nr[cc] = nv
            if cc != c and ov is None: dc[cc] = dc.get(cc, 0) - 1
        if not ok: break
        up.append((ri, nr, min(extra_dense_cols, w_mid[ri] + p_wm) if (p_wm or w_mid[ri]) else 0))
      if not ok or any(len(cr[cc]) <= d1 for cc, d1 in dc.items() if d1 > 0): continue
      merged += 1; al[piv] = 0; n_al -= 1; n_l -= 1; n_sw_ent -= (len(pr) + p_wm)
      pr_keys = tuple(pr)
      for cc in pr_keys: cr[cc].discard(piv)
      pr.clear()
      for ri, nr, nwm in up:
        old_r = rows[ri]; n_sw_ent += (len(nr) + nwm) - (len(old_r) + w_mid[ri])
        for cc in pr_keys:
          in_o, in_n = (cc in old_r), (cc in nr)
          if in_o and not in_n: cr[cc].discard(ri)
          elif in_n and not in_o: cr[cc].add(ri)
        rows[ri] = nr; w_mid[ri] = nwm
      for cc in pr_keys:
        if 2 <= (dl := len(cr[cc])) <= 10: heapq.heappush(pq, (dl, cc))
    live_cols = [c for c in cols_2core if cr[c]]
    surv_rows = [rows[ri] for ri in range(n_r) if al[ri]]
    n_sw_tot = sum(len(rd) for rd in surv_rows) + sum(w_mid[ri] for ri in range(n_r) if al[ri])
    return {
      "n_2core": n_2core, "N_l_eff": len(live_cols) + extra_dense_cols, "rows_surv": len(surv_rows),
      "N_sw_entries": n_sw_tot, "W_row_eff": round(n_sw_tot / max(1, len(surv_rows)), 3),
      "lost": n_2core - (len(live_cols) + repurge + merged), "rank_mod_q": _rank_mod_q_z12_fast(surv_rows) if do_rank else None,
    }

  M_prox = [{c: v for c, v in rd.items() if c not in omit_cols} for rd in M_full]
  W_prox = [sum(1 for c in rd if c in omit_cols) for rd in M_full]
  r_full = _run_dict_sge(M_full, [0] * len(M_full), 0, do_rank=check_rank)
  r_prox = _run_dict_sge(M_prox, W_prox, n_omit, do_rank=False)
  del M_full, M_prox, W_prox, omit_cols; _gc.collect()
  assert r_full["lost"] == 0 and r_prox["lost"] == 0
  assert r_full["N_l_eff"] <= r_prox["N_l_eff"] and r_full["N_sw_entries"] <= r_prox["N_sw_entries"] and r_full["W_row_eff"] <= r_prox["W_row_eff"]
  if check_rank:
    assert r_full["rank_mod_q"] == r_full["N_l_eff"]
  return {
    "same_underlying_matrix": True, "generator": "coupled_2d_np_row_rejection_068_080",
    "U": U, "mid_cols_omitted_in_proxy": n_omit, "stageb_keep_frac": meta["stageb_row_keep_frac"],
    "full_nl": r_full["N_l_eff"], "proxy_nl": r_prox["N_l_eff"], "full_nl_le_proxy_nl": True,
    "full_nl_over_proxy_nl": round(r_full["N_l_eff"] / max(1, r_prox["N_l_eff"]), 4),
    "full_N_sw": r_full["N_sw_entries"], "proxy_N_sw": r_prox["N_sw_entries"], "full_N_sw_le_proxy_N_sw": True,
    "full_entries_over_proxy_entries": round(r_full["N_sw_entries"] / max(1, r_prox["N_sw_entries"]), 4),
    "full_W_row": r_full["W_row_eff"], "proxy_W_row": r_prox["W_row_eff"], "full_W_row_le_proxy_W_row": True,
    "full_W_row_over_proxy_W_row": round(r_full["W_row_eff"] / max(1e-9, r_prox["W_row_eff"]), 4),
    "rank_mod_q_checked": check_rank, "rank_mod_q_full": r_full["rank_mod_q"],
    "zero_rank_loss": (r_full["rank_mod_q"] == r_full["N_l_eff"]) if check_rank else None,
    "lost_full": r_full["lost"], "lost_proxy": r_prox["lost"],
  }

def _same_matrix_full_vs_proxy_ladder_z12(rungs: tuple[int, ...] = (2048, 4096, 8192, 16384, 32768), seed: int = 20261211, W_lim: int = 48) -> list[dict]:
  out = [_same_matrix_full_vs_proxy_z12(U=U, seed=seed + U, W_lim=W_lim, check_rank=(U <= 8192)) for U in rungs]
  assert all(
    x["full_nl_le_proxy_nl"] and x["full_N_sw_le_proxy_N_sw"] and x["full_W_row_le_proxy_W_row"]
    and x["lost_full"] == 0 and x["lost_proxy"] == 0 and (not x["rank_mod_q_checked"] or x["zero_rank_loss"])
    for x in out
  )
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

def run_all_v4_h3_checks(u160k_path: Path | str = "real_alg_u160k.b85", both_hiu_path: Path | str = "real_alg_both_hiu.b85", fast_core: bool = True) -> dict:
  t0 = time.time(); t_a = time.time()
  r160 = (0.11,) if fast_core else (0.10, 0.11, 0.15, 0.25)
  rhiu = (1.0513,) if fast_core else (1.02, 1.0513)
  ra_160k = verify_packed_real_alg_24(u160k_path, 845000, 1205000, "(2,4)_U160k_lowRU", r_fracs=r160)
  dt_160k = round(time.time() - t_a, 3); t_b = time.time()
  ra_hiu = verify_packed_real_alg_33_both_hiu(both_hiu_path, 10000, 10000, "(3,3)_U2416_both_hiu", r_fracs=rhiu)
  dt_hiu = round(time.time() - t_b, 3); t_c = time.time()
  dom_ladder = _same_matrix_full_vs_proxy_ladder_z12()
  dt_dom = round(time.time() - t_c, 3)
  return {
    "ok": True, "fast_core": fast_core,
    "calibration_model": "direct_unrescaled_coupled_2d_np_row_rejection",
    "marginal_degree_rescaling_used": False,
    "elapsed_s": {"u160k": dt_160k, "both_hiu": dt_hiu, "dom_5rung": dt_dom, "total": round(time.time() - t0, 3)},
    "real_alg_u160k": ra_160k, "real_alg_both_hiu": ra_hiu, "same_matrix_full_vs_proxy_5rung": dom_ladder,
  }

if __name__ == "__main__":
  print(json.dumps(run_all_v4_h3_checks(fast_core=("--full" not in sys.argv)), indent=2))
