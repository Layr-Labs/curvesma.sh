"""verify_real_alg_scaled.py — Unified coupled_2d_np_row_rejection H3 verifier:
shared CSR generator, W24 expanded 6-bucket SGE, bit-identical same-coefficient
full-vs-proxy domination (synthetic ladder + unaggregated real-algebraic matrices)."""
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
ROOT = (HERE / "files") if (HERE / "files").is_dir() else HERE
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
  for d in (HERE, p.parent, HERE.parent / "w1v4_h3", HERE.parent / "swarm_s3"):
    cand = d / p.name
    if cand.is_file(): return cand
  raise FileNotFoundError(str(b85_path))

def _sieve_primes(bmax: int) -> array.array:
  s = bytearray([1]) * (bmax + 1); s[0:2] = b"\x00\x00"
  for i in range(2, math.isqrt(bmax) + 1):
    if s[i]: s[i * i : bmax + 1 : i] = b"\x00" * ((bmax - i * i) // i + 1)
  return array.array("I", (i for i, v in enumerate(s) if v))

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
  if (p & 7) == 5:
    z = 2
  elif p % 3 == 2:
    z = 3
  elif (p % 5) in (2, 3):
    z = 5
  elif (p % 7) in (3, 5, 6):
    z = 7
  else:
    z = 11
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

def _roots_cubic_mod(c3: int, c2: int, c1: int, c0: int, p: int) -> list[int]:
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
  def _add_lq(part: list[int]):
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
  if len(g) in (2, 3): _add_lq(g)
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
        _add_lq(d); _add_lq(q_p); break
      a_try += 1
  return sorted(rs)

def _leg165(p: int) -> bool:
  if p in (3, 5, 11): return True
  return ((1 if p % 3 == 1 else -1) * (1 if p % 5 in (1, 4) else -1) * (1 if p % 11 in (1, 3, 4, 5, 9) else -1)) == 1

_L165_LUT = bytes(1 if (math.gcd(r, 165) == 1 and _leg165(r)) else 0 for r in range(165))

def _read_uvarint(raw: bytes, pos: int) -> tuple[int, int]:
  val = sh = 0
  while True:
    bt = raw[pos]; pos += 1; val |= (bt & 127) << sh
    if not (bt & 128): return val, pos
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
    if sys.byteorder != "little": hints.byteswap()
    assert len(hints) == n_hints
  return arr_a, arr_b, hints, p_trial

def _csr_peel_to_2core_dicts(
  row_ptr: array.array, col_idx: array.array, col_exp: array.array | None,
  sel_rows: list[int] | range, U_tot: int, check_recon: bool,
  random_z12: random.Random | None = None,
  w_mid_rows: array.array | list[int] | None = None,
  z_units: bytearray | None = None,
) -> tuple[list[array.array], int, list[int] | None]:
  """Exact CSR 2-core leaf peeling supporting normal rows, proxy rows with w_mid, and fixed per-edge z_units."""
  n_sel = len(sel_rows); cdeg = array.array("I", [0]) * U_tot
  if isinstance(sel_rows, range) and sel_rows.start == 0 and sel_rows.step == 1:
    if n_sel == len(row_ptr) - 1:
      sub_ptr, sub_col, sub_exp, sub_zu = row_ptr, col_idx, col_exp, z_units
    else:
      end_e = row_ptr[n_sel]
      sub_ptr, sub_col = row_ptr[: n_sel + 1], col_idx[:end_e]
      sub_exp = col_exp[:end_e] if col_exp is not None else None
      sub_zu = z_units[:end_e] if z_units is not None else None
    for c in sub_col: cdeg[c] += 1
    sub_wm = w_mid_rows
  else:
    sub_ptr, sub_col = array.array("I", [0]), array.array("I")
    sub_exp = array.array("b") if col_exp is not None else None
    sub_zu = bytearray() if z_units is not None else None
    sub_wm = array.array("H") if w_mid_rows is not None else None
    sc_a, sp_a = sub_col.append, sub_ptr.append
    for r in sel_rows:
      for p in range(row_ptr[r], row_ptr[r + 1]):
        c = col_idx[p]; sc_a(c); cdeg[c] += 1
        if sub_exp is not None and col_exp is not None: sub_exp.append(col_exp[p])
        if sub_zu is not None and z_units is not None: sub_zu.append(z_units[p])
      sp_a(len(sub_col))
      if sub_wm is not None and w_mid_rows is not None: sub_wm.append(w_mid_rows[r])
  tot_nnz = len(sub_col); cp = array.array("I", [0]) * (U_tot + 1); acc = 0
  for c in range(U_tot): acc += cdeg[c]; cp[c + 1] = acc
  cur = array.array("I", cp[:-1]); cr = array.array("I", [0]) * tot_nnz
  for ri in range(n_sel):
    for p in range(sub_ptr[ri], sub_ptr[ri + 1]):
      c = sub_col[p]; pos = cur[c]; cr[pos] = ri; cur[c] = pos + 1
  del cur
  alive = bytearray(
    1 if ((sub_ptr[ri + 1] - sub_ptr[ri]) + (sub_wm[ri] if sub_wm is not None else 0)) >= 2 else 0
    for ri in range(n_sel)
  )
  sq = array.array("I", (c for c in range(U_tot) if cdeg[c] == 1))
  purge_c = array.array("I") if check_recon else None
  purge_r = array.array("I") if check_recon else None
  qh = 0
  while qh < len(sq):
    c = sq[qh]; qh += 1
    if cdeg[c] != 1: continue
    ri = next((cr[p] for p in range(cp[c], cp[c + 1]) if alive[cr[p]]), -1)
    if ri < 0: continue
    alive[ri] = 0
    if check_recon and purge_c is not None and purge_r is not None:
      purge_c.append(c); purge_r.append(ri)
    for p in range(sub_ptr[ri], sub_ptr[ri + 1]):
      cc = sub_col[p]; d = cdeg[cc] - 1; cdeg[cc] = d
      if d == 1: sq.append(cc)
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
      if unk[ri] != 1: continue
      pc = next((sub_col[p] for p in range(sub_ptr[ri], sub_ptr[ri + 1]) if not known[sub_col[p]]), -1)
      if pc >= 0:
        known[pc] = 1
        for p in range(cp[pc], cp[pc + 1]):
          r2 = cr[p]; unk[r2] -= 1
          if unk[r2] == 1: rq.append(r2)
    missing_purge = sum(1 for ri in range(n_sel) if unk[ri] == 1)
  del cp, cr, cdeg, purge_c, purge_r
  surv_rows: list[array.array] = []; surv_wm: list[int] | None = [] if sub_wm is not None else None
  ep36, u12_p = _EXP_P36, _U12_P36
  if sub_exp is not None:
    for ri in range(n_sel):
      if alive[ri]:
        surv_rows.append(array.array("Q", sorted(
          (sub_col[p] << 36) | (ep36[v] if -32 <= (v := sub_exp[p]) <= 32 else _p36_pack((v, 0, 0, 0)))
          for p in range(sub_ptr[ri], sub_ptr[ri + 1])
        )))
        if surv_wm is not None and sub_wm is not None: surv_wm.append(sub_wm[ri])
  elif sub_zu is not None:
    for ri in range(n_sel):
      if alive[ri]:
        rmap = {sub_col[p]: sub_zu[p] for p in range(sub_ptr[ri], sub_ptr[ri + 1])}
        wm_i = sub_wm[ri] if sub_wm is not None else 0
        if len(rmap) + wm_i >= 2:
          surv_rows.append(array.array("Q", ((c0 << 36) | u12_p[rmap[c0]] for c0 in sorted(rmap))))
          if surv_wm is not None: surv_wm.append(wm_i)
  else:
    rr = random_z12.random if random_z12 is not None else random.Random(1).random
    for ri in range(n_sel):
      if alive[ri]:
        cs = sorted({sub_col[p] for p in range(sub_ptr[ri], sub_ptr[ri + 1])})
        wm_i = sub_wm[ri] if sub_wm is not None else 0
        if len(cs) + wm_i >= 2:
          surv_rows.append(array.array("Q", ((c0 << 36) | u12_p[int(rr() * 12)] for c0 in cs)))
          if surv_wm is not None: surv_wm.append(wm_i)
  return surv_rows, missing_purge, surv_wm

def _gen_coupled_2d_np_pool_csr(
  R_pool: int, ng_cols: int,
  wg_d: array.array, wf_d: array.array,
  lbg_d: array.array, lbf_d: array.array,
  Ng: float, Nf: float, sig_g: float, sig_f: float, rho_gf: float,
  Lg: float, Lf: float, pois_fn, sd: int,
  p_keep_init: float = 0.295, head_n: int = 128,
) -> tuple[array.array, array.array, float]:
  """ONE SINGLE UNIFIED coupled_2d_np_row_rejection (fm21) CSR row generator.
  ALL prime columns (small, mid, large) are sampled BEFORE the rejection gate.
  ZERO synthetic bsm_f/bsm_g Gaussians; ZERO post-hoc column injection; ZERO sgd/sfd rescaling!
  Enforces identically across real-alg calibration, live filtsim, and full-vs-proxy domination:
    (1) Unsieved large-prime cofactor cap (> 0.805*L): row_bg55 <= 4.5*Lg, row_bf55 <= 4.5*Lf
    (2) High-band [0.68*L, L] smooth-norm cofactor feasibility: row_sgh <= ng_r - c_fg, row_sfh <= nf_r - c_ff
    (3) Joint total-bitlength smooth-norm window: 0.36*ng_r <= sg_v <= ng_r + 0.5*Lg (and f-side).
  """
  rg = random.Random(sd); rr, rgauss = rg.random, rg.gauss; BSZ = 512
  wg_bmax = array.array("d", (max(wg_d[i : i + BSZ]) for i in range(head_n, len(wg_d), BSZ)))
  wf_bmax = array.array("d", (max(wf_d[i : i + BSZ]) for i in range(head_n, len(wf_d), BSZ)))
  pg_s, pf_s = 0.805 * Lg, 0.805 * Lf
  pg_hi, pf_hi = 0.68 * Lg, 0.68 * Lf
  sbg, sbf = 4.5 * Lg, 4.5 * Lf
  c_fg = 38.0 * min(1.0, Ng / 660.15)
  c_ff = 38.0 * min(1.0, Nf / 514.23)
  r_orth = math.sqrt(max(0.0, 1.0 - rho_gf * rho_gf))
  p_keep_est = p_keep_init

  while True:
    nr_raw = max(R_pool, int(math.ceil(R_pool / p_keep_est)))
    row_sg = [0.0] * nr_raw; row_sf = [0.0] * nr_raw
    row_sgh = [0.0] * nr_raw; row_sfh = [0.0] * nr_raw
    row_bg55 = [0.0] * nr_raw; row_bf55 = [0.0] * nr_raw
    e_r: list[int] = []; e_c: list[int] = []; er_a, ec_a = e_r.append, e_c.append
    stamp = [0] * nr_raw; tag = 0

    for side, off, ws, lbs, wbmax, p_lat, p_hi in (
      (0, 0, wg_d, lbg_d, wg_bmax, pg_s, pg_hi),
      (1, ng_cols, wf_d, lbf_d, wf_bmax, pf_s, pf_hi),
    ):
      n_ws = len(ws); head = min(head_n, n_ws)
      r_sum = row_sg if side == 0 else row_sf
      r_hi = row_sgh if side == 0 else row_sfh
      r_b55 = row_bg55 if side == 0 else row_bf55
      for c_i in range(head):
        w = ws[c_i]; lam = nr_raw * (0.90 if w > 0.90 else w)
        if lam <= 0.0 or (k := min(nr_raw, pois_fn(lam, rg))) <= 0: continue
        lb = lbs[c_i]; is55 = lb > p_lat; ishi = lb > p_hi; col = off + c_i
        if k == 1:
          r0 = int(rr() * nr_raw); er_a(r0); ec_a(col); r_sum[r0] += lb
          if ishi: r_hi[r0] += lb
          if is55: r_b55[r0] += lb
        elif k <= (nr_raw >> 1):
          tag += 1
          for _ in range(k):
            r0 = int(rr() * nr_raw)
            while stamp[r0] == tag: r0 = int(rr() * nr_raw)
            stamp[r0] = tag; er_a(r0); ec_a(col); r_sum[r0] += lb
            if ishi: r_hi[r0] += lb
            if is55: r_b55[r0] += lb
        else:
          for r0 in rg.sample(range(nr_raw), k):
            er_a(r0); ec_a(col); r_sum[r0] += lb
            if ishi: r_hi[r0] += lb
            if is55: r_b55[r0] += lb
      for bi, b0 in enumerate(range(head_n, n_ws, BSZ)):
        blen = min(n_ws, b0 + BSZ) - b0; w_mx = wbmax[bi]; lam_mx = nr_raw * (0.90 if w_mx > 0.90 else w_mx)
        if lam_mx <= 0.0 or (K_blk := pois_fn(blen * lam_mx, rg)) <= 0: continue
        if lam_mx < 0.25:
          lb_lo, lb_hi = lbs[b0], lbs[b0 + blen - 1]
          if lb_lo > p_lat:
            for _ in range(K_blk):
              c_i = b0 + int(rr() * blen); w_c = ws[c_i]
              if w_c >= w_mx or rr() * w_mx < w_c:
                r0 = int(rr() * nr_raw); lb = lbs[c_i]; er_a(r0); ec_a(off + c_i)
                r_sum[r0] += lb; r_hi[r0] += lb; r_b55[r0] += lb
          elif lb_hi <= p_hi:
            for _ in range(K_blk):
              c_i = b0 + int(rr() * blen); w_c = ws[c_i]
              if w_c >= w_mx or rr() * w_mx < w_c:
                r0 = int(rr() * nr_raw); er_a(r0); ec_a(off + c_i); r_sum[r0] += lbs[c_i]
          else:
            for _ in range(K_blk):
              c_i = b0 + int(rr() * blen); w_c = ws[c_i]
              if w_c >= w_mx or rr() * w_mx < w_c:
                r0 = int(rr() * nr_raw); lb = lbs[c_i]; er_a(r0); ec_a(off + c_i); r_sum[r0] += lb
                if lb > p_hi: r_hi[r0] += lb
                if lb > p_lat: r_b55[r0] += lb
        else:
          col_hits: dict[int, int] = {}
          for _ in range(K_blk):
            c_i = b0 + int(rr() * blen); w_c = ws[c_i]
            if w_c >= w_mx or rr() * w_mx < w_c: col_hits[c_i] = col_hits.get(c_i, 0) + 1
          for c_i, k in col_hits.items():
            lb = lbs[c_i]; is55 = lb > p_lat; ishi = lb > p_hi; col = off + c_i
            if k == 1:
              r0 = int(rr() * nr_raw); er_a(r0); ec_a(col); r_sum[r0] += lb
              if ishi: r_hi[r0] += lb
              if is55: r_b55[r0] += lb
            else:
              tag += 1
              for _ in range(min(nr_raw, k)):
                r0 = int(rr() * nr_raw)
                while stamp[r0] == tag: r0 = int(rr() * nr_raw)
                stamp[r0] = tag; er_a(r0); ec_a(col); r_sum[r0] += lb
                if ishi: r_hi[r0] += lb
                if is55: r_b55[r0] += lb
    del stamp

    surv: list[int] = []
    sg_hi_cap = Ng + 5.0 * sig_g + 0.5 * Lg; sf_hi_cap = Nf + 5.0 * sig_f + 0.5 * Lf
    sg_lo_cap = 0.36 * max(1.0, Ng - 5.0 * sig_g); sf_lo_cap = 0.36 * max(1.0, Nf - 5.0 * sig_f)
    for r0 in range(nr_raw):
      if row_bg55[r0] > sbg or row_bf55[r0] > sbf: continue
      sg_v, sf_v = row_sg[r0], row_sf[r0]
      if sg_v <= 0.5 or sf_v <= 0.5 or sg_v > sg_hi_cap or sf_v > sf_hi_cap or sg_v < sg_lo_cap or sf_v < sf_lo_cap:
        continue
      z1, z2 = rgauss(0.0, 1.0), rgauss(0.0, 1.0)
      ng_r = max(1.0, Ng + sig_g * z1); nf_r = max(1.0, Nf + sig_f * (rho_gf * z1 + r_orth * z2))
      if sg_v > ng_r + 0.5 * Lg or sf_v > nf_r + 0.5 * Lf or sg_v < 0.36 * ng_r or sf_v < 0.36 * nf_r:
        continue
      if row_sgh[r0] > ng_r - c_fg or row_sfh[r0] > nf_r - c_ff: continue
      surv.append(r0)
      if len(surv) == R_pool: break
    keep_frac = len(surv) / max(1, r0 + 1)
    del row_sg, row_sf, row_sgh, row_sfh, row_bg55, row_bf55
    if len(surv) >= R_pool:
      r2s = [-1] * nr_raw
      for si, r0 in enumerate(surv): r2s[r0] = si
      s_deg = [0] * R_pool; se_r: list[int] = []; se_c: list[int] = []
      sr_a, sc_a = se_r.append, se_c.append
      for r0, col in zip(e_r, e_c):
        if (si := r2s[r0]) >= 0: sr_a(si); sc_a(col); s_deg[si] += 1
      del e_r, e_c, r2s, surv
      s_ptr = array.array("I", [0]) * (R_pool + 1); acc = 0
      for si in range(R_pool): acc += s_deg[si]; s_ptr[si + 1] = acc
      cur = list(s_ptr[:-1]); s_col = array.array("I", [0]) * acc
      for si, col in zip(se_r, se_c):
        pos = cur[si]; s_col[pos] = col; cur[si] = pos + 1
      del se_r, se_c, cur, s_deg
      return s_ptr, s_col, keep_frac
    del e_r, e_c, surv
    p_keep_est = max(1e-4, min(p_keep_est * 0.55, keep_frac * 0.85))
    assert p_keep_est > 1e-4

def _sge_z12_core(
  in_rels: list, w_tgt: float = 24.0, surplus: int = 6, v_cap: int = 255,
  check_recon: bool = False, w_mid_in: list[int] | None = None,
  extra_dense_cols: int = 0, return_rows: bool = False,
) -> dict:
  """EXACT production W24 expanded 6-bucket Markowitz SGE engine:
  - Stops when mean expanded 6-bucket row weight (n_exp + n_wm) / n_act reaches w_tgt (24.0)
  - Per-row expanded 6-bucket guard <= 4 * w_tgt (96) and |v| <= v_cap (255)
  - Supports both full mode (extra_dense_cols=0) and h_omit proxy mode (w_mid_in + extra_dense_cols).
  """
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
  w_mid = array.array("H", w_mid_in) if w_mid_in is not None else None
  rw_arr = array.array("I", (_rw_q(act[i]) + (w_mid[i] if w_mid is not None else 0) for i in range(n_in)))  # type: ignore[arg-type]
  tot_w = sum(rw_arr)
  rhs: array.array | None = None
  if check_recon:
    rhs = array.array("Q", [0]) * n_in
    for i in range(n_in):
      acc_r = 0
      for ent in act[i]: acc_r = (acc_r + _ev12(_p36_unp(ent & m36)) * _xc_col(ent >> 36)) % _P12  # type: ignore[union-attr]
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
    nonlocal n_act, tot_w
    row = act[rid]
    if row is None: return
    act[rid] = None; n_act -= 1; tot_w -= rw_arr[rid]
    for ent in row: _c_rem(ent >> 36, rid)

  def _peel2(q1_seed: list[int] | None = None, strict_one: bool = False):
    nonlocal peeled
    q1 = [c for c, s in c2r.items() if len(s) == 1] if q1_seed is None else q1_seed
    while q1:
      c = q1.pop(); s = c2r.get(c)
      if s and len(s) == 1:
        rid = s[0] if isinstance(s, list) else next(iter(s))
        row_r = act[rid]
        if row_r is None: continue
        if strict_one and sum(1 for ent in row_r if len(c2r[ent >> 36]) == 1) > 1: continue
        nb = tuple(ent >> 36 for ent in row_r); _drop(rid); peeled += 1
        for nc in nb:
          ns = c2r.get(nc)
          if ns is not None and len(ns) == 1: q1.append(nc)

  _peel2()
  n_2core = len(c2r); peeled_pre = peeled; merged_cols = 0; surp_eff = surplus + extra_dense_cols

  def _prune_twins():
    nonlocal hall_pruned
    for _ in range(3):
      tw: dict[tuple[int, ...], int] = {}; drops: set[int] = set()
      for s in c2r.values():
        if 3 <= len(s) <= 8:
          fs = tuple(sorted(s)); cnt = tw.get(fs, 0) + 1; tw[fs] = cnt
          if cnt == 2: drops.add(max(fs, key=lambda r: rw_arr[r]))
      if not drops: break
      for r in drops:
        row_r = act[r]
        if row_r is not None and n_act - len(c2r) > surp_eff and all(len(c2r[ent >> 36]) >= 3 for ent in row_r):
          _drop(r); hall_pruned += 1

  _prune_twins()
  if n_act - len(c2r) > surp_eff + 128:
    for r in sorted((r for r in range(n_in) if act[r] is not None), key=lambda r: (rw_arr[r], r), reverse=True):
      if n_act - len(c2r) <= surp_eff + 64: break
      ar = act[r]
      if ar is not None and all(len(c2r[ent >> 36]) >= 4 for ent in ar): _drop(r); trimmed += 1

  lim_cap = min(255, v_cap); row_w_ceil = int(round(4.0 * w_tgt))
  pq = [(len(s), c) for c, s in c2r.items() if 2 <= len(s) <= 8]; heapq.heapify(pq)
  while pq and n_act > 0 and (tot_w / n_act) < w_tgt:
    d0, c = heapq.heappop(pq); s = c2r.get(c)
    if not s or len(s) < 2 or len(s) != d0 or d0 > 8: continue
    rids = sorted(s, key=lambda r: rw_arr[r])
    piv = None; piv_p36 = 0
    for r in rids:
      p36 = next((ent & m36 for ent in act[r] if (ent >> 36) == c), 0)  # type: ignore[union-attr]
      if p36 in u12_p36_s: piv = r; piv_p36 = p36; break
    if piv is None: continue
    others = [r for r in rids if r != piv]; prow = act[piv]; assert prow is not None
    pinv = _U12_INV[_p36_unp(piv_p36)]; lp = len(prow)
    p_wm = w_mid[piv] if w_mid is not None else 0
    p_cols = [ent >> 36 for ent in prow]; p_tups = [_p36_unp(ent & m36) for ent in prow]
    cand_rows: dict[int, tuple[array.array, int, int, tuple[int, int, int, int]]] = {}; ok_mrg = True
    dc: dict[int, int] = {cc: 1 for cc in p_cols if cc != c}; delta_w = -rw_arr[piv]
    for r in others:
      ar = act[r]; assert ar is not None
      new_wm = min(extra_dense_cols, w_mid[r] + p_wm) if w_mid is not None else 0
      if new_wm >= row_w_ceil: ok_mrg = False; cap_rej += 1; break
      r_p36 = next((ent & m36 for ent in ar if (ent >> 36) == c), 0)
      fac = _zm12(_p36_unp(r_p36), pinv); is_id = (fac == (1, 0, 0, 0))
      nr_q = array.array("Q"); nq_a = nr_q.append; ia = ip = 0; w_e = new_wm; la = len(ar)
      while ia < la or ip < lp:
        ca = (ar[ia] >> 36) if ia < la else 0x7FFFFFFF; cp = p_cols[ip] if ip < lp else 0x7FFFFFFF
        if ca < cp:
          ent = ar[ia]; p36 = ent & m36; w_e += 1 if p36 in u12_p36_s else _vinfo_p36(p36)[0]
          if w_e > row_w_ceil: ok_mrg = False; break
          nq_a(ent); ia += 1
        elif cp < ca:
          pt = p_tups[ip]; mv = pt if is_id else _zm12(fac, pt)
          nv = (-mv[0], -mv[1], -mv[2], -mv[3])
          if max(abs(nv[0]), abs(nv[1]), abs(nv[2]), abs(nv[3])) > lim_cap: ok_mrg = False; break
          np36 = _p36_pack(nv); we, mx, _ = (1, 1, 0) if np36 in u12_p36_s else _vinfo_p36(np36); w_e += we
          if mx > lim_cap or w_e > row_w_ceil: ok_mrg = False; break
          nq_a((cp << 36) | np36); dc[cp] = dc.get(cp, 0) - 1; ip += 1
        else:
          if ca == c: ia += 1; ip += 1; continue
          av = _p36_unp(ar[ia] & m36); pt = p_tups[ip]; mv = pt if is_id else _zm12(fac, pt)
          nv = (av[0] - mv[0], av[1] - mv[1], av[2] - mv[2], av[3] - mv[3]); ia += 1; ip += 1
          if nv == z0: dc[ca] = dc.get(ca, 0) + 1; continue
          if max(abs(nv[0]), abs(nv[1]), abs(nv[2]), abs(nv[3])) > lim_cap: ok_mrg = False; break
          np36 = _p36_pack(nv); we, mx, _ = (1, 1, 0) if np36 in u12_p36_s else _vinfo_p36(np36); w_e += we
          if mx > lim_cap or w_e > row_w_ceil: ok_mrg = False; break
          nq_a((ca << 36) | np36)
      if not ok_mrg or (not nr_q and new_wm == 0): ok_mrg = False; cap_rej += 1; break
      cand_rows[r] = (nr_q, w_e, new_wm, fac); delta_w += (w_e - rw_arr[r])
    if not ok_mrg or any(len(c2r[cc]) <= d1 for cc, d1 in dc.items() if d1 > 0): continue
    if n_act > 1 and ((tot_w + delta_w) / (n_act - 1)) > w_tgt + 0.25: continue
    prhs = rhs[piv] if rhs is not None else 0; touched = set(p_cols); _drop(piv); merged_cols += 1
    for r in others:
      old_r = act[r]
      if old_r is None: continue
      new_r, new_w, new_wm, fac = cand_rows[r]
      old_cs = {ent >> 36 for ent in old_r}; new_cs = {ent >> 36 for ent in new_r}
      tot_w += (new_w - rw_arr[r]); act[r] = new_r; rw_arr[r] = new_w
      if w_mid is not None: w_mid[r] = new_wm
      for k in old_cs - new_cs: touched.add(k); _c_rem(k, r)
      for k in new_cs - old_cs: touched.add(k); _c_add(k, r)
      if rhs is not None: rhs[r] = (rhs[r] - _ev12(fac) * prhs) % _P12
      merged += 1
    q1_t = [tc for tc in touched if (ts := c2r.get(tc)) is not None and len(ts) == 1]
    if q1_t: _peel2(q1_t, strict_one=True)
    for tc in touched:
      ts = c2r.get(tc)
      if ts is not None and 2 <= len(ts) <= 8: heapq.heappush(pq, (len(ts), tc))

  _peel2(strict_one=True); _prune_twins(); raw_surp = n_act - (len(c2r) + extra_dense_cols)
  live_ids = [r for r in range(n_in) if act[r] is not None]
  heav = sorted(live_ids, key=lambda r: (rw_arr[r], r), reverse=True); hidx = 0
  res_rows: list[tuple[array.array, int]] = []
  while n_act - len(c2r) > surp_eff:
    picked = None
    while hidx < len(heav):
      r = heav[hidx]; hidx += 1; ar = act[r]
      if ar is not None and all(len(c2r[ent >> 36]) >= 3 for ent in ar): picked = r; break
    if picked is not None:
      if return_rows and len(res_rows) < 96: res_rows.append((act[picked], rw_arr[picked]))  # type: ignore[arg-type]
      _drop(picked)
    else:
      r_d = min((r for r in live_ids if act[r] is not None), key=lambda r: (sum(1 for ent in act[r] if len(c2r[ent >> 36]) == 2), -rw_arr[r], r))  # type: ignore[union-attr]
      q1_d = [cc for ent in act[r_d] if len(c2r[cc := (ent >> 36)]) == 2]  # type: ignore[union-attr]
      _drop(r_d)
      if q1_d: _peel2(q1_d, strict_one=True)
    trimmed += 1

  miss = n_dict = n_exp = n_nu_exp = n_wm = max_abs_6bkt = 0
  surv_dicts: list[dict[int, tuple[int, int, int, int]]] = []
  for rid in live_ids:
    row = act[rid]
    if row is None: continue
    if w_mid is not None: n_wm += w_mid[rid]
    if return_rows: surv_dicts.append({ent >> 36: _p36_unp(ent & m36) for ent in row})
    for ent in row:
      n_dict += 1; p36 = ent & m36
      we, mx, nue = (1, 1, 0) if p36 in u12_p36_s else _vinfo_p36(p36)
      n_exp += we; n_nu_exp += nue
      if mx > max_abs_6bkt: max_abs_6bkt = mx
    if rhs is not None:
      chk_r = 0
      for ent in row: chk_r = (chk_r + _ev12(_p36_unp(ent & m36)) * _xc_col(ent >> 36)) % _P12
      if chk_r != rhs[rid]: miss += 1
  cl_sp = len(c2r); cl_eff = cl_sp + extra_dense_cols; nsw_eff = n_exp + n_wm
  out = {
    "rows": n_act, "c_live": cl_eff, "c_live_sparse": cl_sp, "N_sw": nsw_eff, "n_2core": n_2core,
    "raw_surp": raw_surp, "fin_surp": n_act - cl_eff, "hall": hall_pruned, "trim": trimmed,
    "peeled": peeled, "merged": merged, "cap_rej": cap_rej, "missing_recon": miss,
    "W_row_exp": round(nsw_eff / max(1, n_act), 3), "W_row_dict": round((n_dict + n_wm) / max(1, n_act), 3),
    "max_abs_6bkt": max_abs_6bkt, "cmax_guard": v_cap, "nonunit_exp_frac": round(n_nu_exp / max(1, n_exp), 4),
    "lost_cols": n_2core - (cl_sp + (peeled - peeled_pre) + merged_cols),
  }
  if return_rows:
    out["surv_rows"] = surv_dicts
    out["surv_row_w"] = [rw_arr[rid] for rid in live_ids if act[rid] is not None]
    out["reserve_rows"] = [({ent >> 36: _p36_unp(ent & m36) for ent in rr}, rw) for rr, rw in res_rows if all((ent >> 36) in c2r for ent in rr)]
  return out

def _eval_real_vs_coupled2d_sweep(
  label: str, Bg: int, Bf: int, ng: int, U_real: int, R_tot: int,
  row_ptr: array.array, col_idx: array.array, col_exp: array.array,
  g_ps: array.array, g_pcnt: bytearray, f_ps: array.array, f_pcnt: bytearray,
  lgs: array.array, lfs: array.array, r_fracs: tuple[float, ...],
  sge_fn, rho_fn, pois_fn, h3_mult: float, h3_nsw_mult: float,
  check_recon: bool, sd_pool: int, p_keep_init: float, hx_fn=None,
) -> list[dict] | dict:
  """Direct unrescaled unified coupled_2d_np_row_rejection calibration across R/U sweep."""
  Ng = sum(lgs) / R_tot; Nf = sum(lfs) / R_tot
  sig_g = math.sqrt(sum((x - Ng) ** 2 for x in lgs) / R_tot)
  sig_f = math.sqrt(sum((x - Nf) ** 2 for x in lfs) / R_tot)
  rho_gf = sum((lgs[i] - Ng) * (lfs[i] - Nf) for i in range(R_tot)) / max(1e-9, R_tot * sig_g * sig_f)
  Lg, Lf = math.log2(Bg), math.log2(Bf)
  ug_r, uf_r = Ng / Lg, Nf / Lf
  r0g, r0f = rho_fn(ug_r), rho_fn(uf_r)
  _rc: dict[int, float] = {}
  def _rf(u: float) -> float:
    k = int(round(u * 2000.0)); v = _rc.get(k)
    if v is None: v = rho_fn(u); _rc[k] = v
    return v

  wg_d, wf_d, lbg_d, lbf_d = array.array("d"), array.array("d"), array.array("f"), array.array("f")
  for ps_s, pc_s, u_s, L_s, r0_s, ws_o, lb_o in (
    (g_ps, g_pcnt, ug_r, Lg, r0g, wg_d, lbg_d),
    (f_ps, f_pcnt, uf_r, Lf, r0f, wf_d, lbf_d),
  ):
    for idx_p, p in enumerate(ps_s):
      lp = math.log2(p); w = (1.0 / p) * (_rf(max(0.0, u_s - lp / L_s)) / r0_s)
      for _ in range(pc_s[idx_p]): ws_o.append(w); lb_o.append(lp)

  R_max_sub = max(R_tot if rf >= 0.9999 and R_tot <= int(round(rf * U_real)) + 1 else min(R_tot, int(round(rf * U_real))) for rf in r_fracs)
  syn_ptr, syn_col, keep_frac = _gen_coupled_2d_np_pool_csr(
    R_max_sub, ng, wg_d, wf_d, lbg_d, lbf_d, Ng, Nf, sig_g, sig_f, rho_gf, Lg, Lf, pois_fn, sd=sd_pool, p_keep_init=p_keep_init,
  )
  del wg_d, wf_d, lbg_d, lbf_d; _gc.collect()

  out_list = []
  for rf_i, rf in enumerate(r_fracs):
    R_sub = min(R_tot, int(round(rf * U_real)))
    sel = range(R_tot) if R_sub == R_tot else random.Random(sd_pool + R_sub).sample(range(R_tot), R_sub)
    do_fvp = (rf_i == len(r_fracs) - 1)
    surv_real, miss_p, _ = _csr_peel_to_2core_dicts(row_ptr, col_idx, col_exp, sel, U_real, check_recon=(check_recon and (R_sub == R_tot or do_fvp)))
    assert miss_p == 0
    d2c_real: dict[int, int] = {}; rows_2c_pre = None
    if do_fvp:
      for row_q in surv_real:
        for ent in row_q: c0 = ent >> 36; d2c_real[c0] = d2c_real.get(c0, 0) + 1
      if len(d2c_real) <= 1000:
        rows_2c_pre = [{ent >> 36: _p36_unp(ent & 0xFFFFFFFFF) for ent in row_q} for row_q in surv_real]
    sr = sge_fn(surv_real, w_tgt=24.0, surplus=6, check_recon=(check_recon and (R_sub == R_tot or do_fvp)), return_rows=do_fvp); del surv_real
    fvp_real = hx_res = None
    if do_fvp:
      fvp_real = _real_alg_same_matrix_full_vs_proxy(row_ptr, col_idx, col_exp, sel, U_real, d2c_real, sr, sge_fn, w_tgt=24.0, rows_2c_pre=rows_2c_pre)
      if hx_fn is not None: hx_res = hx_fn(sr["surv_rows"], sr["c_live"], seed=sd_pool + sr["c_live"])
      del rows_2c_pre; sr.pop("surv_rows", None)
    surv_syn, _, _ = _csr_peel_to_2core_dicts(syn_ptr, syn_col, None, range(R_sub), U_real, check_recon=False, random_z12=random.Random(sd_pool + 1000 + R_sub))
    sc = sge_fn(surv_syn, w_tgt=24.0, surplus=6, check_recon=False); del surv_syn
    rcl = sr["c_live"] / max(1.0, float(sc["c_live"]))
    rrw = sr["rows"] / max(1.0, float(sc["rows"]))
    rnw = sr["N_sw"] / max(1.0, float(sc["N_sw"]))
    rw_rat = sr["W_row_exp"] / max(1e-9, float(sc["W_row_exp"]))
    assert sr["missing_recon"] == 0 and sr["fin_surp"] == 6
    assert rcl <= h3_mult and rrw <= h3_mult and rnw <= h3_nsw_mult and sr["W_row_exp"] <= 25.2
    rec_o = {
      "deg": label, "Bg": Bg, "Bf": Bf, "U_real": U_real, "u_g": round(ug_r, 3), "u_f": round(uf_r, 3),
      "R_over_U": round(R_sub / U_real, 4), "R_sub": R_sub,
      "calibration_model": "unified_coupled_2d_np_row_rejection", "marginal_degree_rescaling_used": False,
      "coupled2d_keep_frac": round(keep_frac, 4),
      "real_c_live": sr["c_live"], "real_rows": sr["rows"], "real_N_sw": sr["N_sw"], "real_W_exp": sr["W_row_exp"],
      "coupled2d_c_live": sc["c_live"], "coupled2d_rows": sc["rows"], "coupled2d_N_sw": sc["N_sw"], "coupled2d_W_exp": sc["W_row_exp"],
      "real_over_coupled2d_cols": round(rcl, 4), "real_over_coupled2d_rows": round(rrw, 4),
      "real_over_coupled2d_NW": round(rnw, 4), "real_over_coupled2d_W_row": round(rw_rat, 4),
      "real_over_dick_z12_cols": round(rcl, 4), "real_over_dick_z12_rows": round(rrw, 4), "real_over_dick_z12_NW": round(rnw, 4),
    }
    if fvp_real is not None: rec_o["unaggregated_full_vs_proxy"] = fvp_real
    if hx_res is not None: rec_o["hx_on_filtered_matrix"] = hx_res
    out_list.append(rec_o)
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
        if rs: g_ps.append(p); g_poff.append(ng); g_pcnt.append(len(rs)); sm_g.append((p, ng, rs)); ng += len(rs)
      else:
        g_ps.append(p); g_poff.append(ng); g_pcnt.append(2); ng += 2
    if p <= Bf and (p == 2 or (p % 17) in qr17):
      if p <= p_sieve:
        rs = _roots_24_one(True, p)
        if rs: f_ps.append(p); f_poff.append(nf); f_pcnt.append(len(rs)); sm_f.append((p, nf, rs)); nf += len(rs)
      else:
        p7 = p & 7
        if p7 in (3, 5): f_ps.append(p); f_poff.append(nf); f_pcnt.append(2); nf += 2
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
  for b in range(1, b_max_v + 1): b_ptr[b] = acc_b; acc_b += b_cnt[b]
  b_ptr[b_max_v + 1] = acc_b; b_cur = array.array("I", b_ptr[:-1]); b_ord = array.array("I", [0]) * R_tot
  for i in range(R_tot): b = arr_b[i]; pos = b_cur[b]; b_ord[pos] = i; b_cur[b] = pos + 1
  del b_cnt, b_cur

  hit_r: list[int] = []; hit_c: list[int] = []; hit_e: list[int] = []
  r_deg = [0] * R_tot; hr_a, hc_a, he_a = hit_r.append, hit_c.append, hit_e.append
  width = 2 * amax + 1; pos_map = [-1] * width
  sm_le = [
    (p, off, rs, rem_arr, col_base, sgn)
    for sm_rs, rem_arr, col_base, sgn in ((sm_g, rem_g, 0, 1), (sm_f, rem_f, ng, -1))
    for p, off, rs in sm_rs if p <= width
  ]
  gt_g = [(p, off + k, r) for p, off, rs in sm_g if p > width for k, r in enumerate(rs)]
  gt_f = [(p, ng + off + k, r) for p, off, rs in sm_f if p > width for k, r in enumerate(rs)]
  for b in range(1, b_max_v + 1):
    bs0, bs1 = b_ptr[b], b_ptr[b + 1]
    if bs0 == bs1: continue
    for bp in range(bs0, bs1): idx = b_ord[bp]; pos_map[arr_a[idx] + amax] = idx
    for p, off, rs, rem_arr, col_base, sgn in sm_le:
      if b % p == 0: continue
      cb = col_base + off
      for k, r in enumerate(rs):
        col = cb + k
        for x in range((r * b + amax) % p, width, p):
          if (idx := pos_map[x]) >= 0:
            tv = rem_arr[idx]; e = 0
            while tv % p == 0: tv //= p; e += 1
            if e: rem_arr[idx] = tv; hr_a(idx); hc_a(col); he_a(sgn * e); r_deg[idx] += 1
    for p, col, r in gt_g:
      if (x := (r * b + amax) % p) < width and (idx := pos_map[x]) >= 0:
        tv = rem_g[idx]; e = 0
        while tv % p == 0: tv //= p; e += 1
        if e: rem_g[idx] = tv; hr_a(idx); hc_a(col); he_a(e); r_deg[idx] += 1
    for p, col, r in gt_f:
      if (x := (r * b + amax) % p) < width and (idx := pos_map[x]) >= 0:
        tv = rem_f[idx]; e = 0
        while tv % p == 0: tv //= p; e += 1
        if e: rem_f[idx] = tv; hr_a(idx); hc_a(col); he_a(-e); r_deg[idx] += 1
    for bp in range(bs0, bs1): pos_map[arr_a[b_ord[bp]] + amax] = -1
  del pos_map, b_ptr, b_ord, sm_g, sm_f, sm_le, gt_g, gt_f

  bl_p = bisect.bisect_left; n_gp, n_fp = len(g_ps), len(f_ps); hpos = 0
  for i in range(R_tot):
    a_i, b_i = arr_a[i], arr_b[i]
    for is_f, tv, B_s, ps_s, n_ps, poff_s, pcnt_s, c_base, sgn in (
      (False, rem_g[i], Bg, g_ps, n_gp, g_poff, g_pcnt, 0, 1),
      (True, rem_f[i], Bf, f_ps, n_fp, f_poff, f_pcnt, ng, -1),
    ):
      if tv <= 1: continue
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
  for i in range(R_tot): acc_p += r_deg[i]; row_ptr[i + 1] = acc_p
  cur_p = array.array("I", row_ptr[:-1])
  col_idx = array.array("I", [0]) * len(hit_r); col_exp = array.array("b", [0]) * len(hit_r)
  for ri, hc, he in zip(hit_r, hit_c, hit_e):
    pos = cur_p[ri]; col_idx[pos] = hc; col_exp[pos] = he; cur_p[ri] = pos + 1
  del hit_r, hit_c, hit_e, cur_p, r_deg
  return _eval_real_vs_coupled2d_sweep(
    label, Bg, Bf, ng, U_real, R_tot, row_ptr, col_idx, col_exp,
    g_ps, g_pcnt, f_ps, f_pcnt, lgs, lfs, r_fracs,
    sge_fn, rho_fn, pois_fn, h3_mult, h3_nsw_mult, check_recon, 20261211, 0.285,
  )

def verify_packed_real_alg_33_both_hiu(
  b85_path: Path | str, Bg: int = 10000, Bf: int = 10000, label: str = "(3,3)_U2416_both_hiu",
  sge_fn=_sge_z12_core, rho_fn=_rho_series, pois_fn=_pois_z12,
  h3_mult: float = 3.55, h3_nsw_mult: float = 3.55, check_recon: bool = True,
  r_fracs: tuple[float, ...] = (1.02, 1.0513),
) -> list[dict] | dict:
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
          while tv % p == 0: tv //= p; e += 1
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
  assert ug_chk >= 5.20 and uf_chk >= 5.20
  del arr_a, arr_b, hints, g_rs_all, f_rs_all, g_poff, f_poff
  return _eval_real_vs_coupled2d_sweep(
    label, Bg, Bf, ng, U_real, R_tot, row_ptr, col_idx, col_exp,
    g_ps, g_pcnt, f_ps, f_pcnt, lgs, lfs, r_fracs,
    sge_fn, rho_fn, pois_fn, h3_mult, h3_nsw_mult, check_recon, 20261212, 0.335,
  )

def _build_prod_coupled2d_csr(
  Up: int, rseed: int, rho_fn=_rho_series, pois_fn=_pois_z12,
  exc: float = 0.11, lf: float = 80.25, lg: float = 79.75,
  nf: float = 514.23, ng: float = 660.15, t_mid_lo: float = 0.68, t_dense: float = 0.80,
) -> tuple[array.array, array.array, int, set[int], dict]:
  """Build exact 4-band Dickman prime incidence tables for (lf, lg, nf, ng) and call the
  EXACT SAME unified _gen_coupled_2d_np_pool_csr as real-alg calibration (ZERO post-hoc injection!)."""
  LN2 = math.log(2.0); uf, ug = nf / lf, ng / lg; _rc: dict[int, float] = {}
  def _rf(u: float) -> float:
    k = int(round(u * 2000.0)); v = _rc.get(k)
    if v is None: v = rho_fn(u); _rc[k] = v
    return v
  def _li(b: float) -> float:
    y = b * LN2
    return (math.exp(y) / y) * (1.0 + 1.0 / y + 2.51 / (y * y))
  def _inv_li(target: float, lo_b: float, hi_b: float) -> float:
    a, b = lo_b, hi_b
    for _ in range(22):
      m = 0.5 * (a + b)
      if _li(m) < target: a = m
      else: b = m
    return 0.5 * (a + b)

  n_rels = max(24, int(round(exc * Up)))
  rf0, rg0 = _rf(uf), _rf(ug); LiBf, LiBg = _li(lf), _li(lg); LiBs = LiBf + LiBg
  Up_f = int(round(Up * LiBf / LiBs)); Up_g = Up - Up_f
  lsmall = min(0.45 * min(lf, lg), max(6.0, math.log2(max(16.0, n_rels) / 4000.0) + math.log2(6.0)))
  ps = [q for q in range(2, int(2.0 ** lsmall) + 1) if all(q % d for d in range(2, math.isqrt(q) + 1))][::12]
  tlo_f, tlo_g = max(t_mid_lo, lsmall / lf), max(t_mid_lo, lsmall / lg)
  M_mid_f = max(5, int(round(Up_f * max(0.0, _li(t_dense * lf) - _li(tlo_f * lf)) / LiBf)))
  M_mid_g = max(6, int(round(Up_g * max(0.0, _li(t_dense * lg) - _li(tlo_g * lg)) / LiBg)))
  h_omit = max(1, int(math.ceil(Up_f * (_li(tlo_f * lf) / LiBf) + Up_g * (_li(tlo_g * lg) / LiBg))))

  wg_d, lbg_d = array.array("d"), array.array("f")
  wf_d, lbf_d = array.array("d"), array.array("f")
  og = of = 0
  n_ml = max(6, min(14, int(round(0.22 * (Up ** 0.30)))))
  for is_f, Up_s, M_mid_s, tlo_s, L_s, u_s, r0_s, ws_o, lb_o in (
    (False, Up_g, M_mid_g, tlo_g, lg, ug, rg0, wg_d, lbg_d),
    (True, Up_f, M_mid_f, tlo_f, lf, uf, rf0, wf_d, lbf_d),
  ):
    for q in ps:
      lp = math.log2(q); ws_o.append(min(0.88, 12.0 * (_rf(max(0.0, u_s - lp / L_s)) / r0_s) / q))
      lb_o.append(lp * (q / (q - 1.0)))
    tlo0 = lsmall / L_s; dt_band = (tlo_s - tlo0) / n_ml
    for bi in range(n_ml):
      tb0 = tlo0 + bi * dt_band; w_b = b_b = 0.0
      for qi in range(8):
        t = tb0 + (qi + 0.5) * (dt_band / 8.0); rr_t = _rf(max(0.0, u_s - t)) / r0_s
        w_b += rr_t * (dt_band / 8.0) / t; b_b += L_s * rr_t * (dt_band / 8.0)
      m_b = max(1, int(math.ceil(w_b / 0.70)))
      for _ in range(m_b): ws_o.append(w_b / m_b); lb_o.append(b_b / max(1e-9, w_b))
    if not is_f: og = len(ws_o)
    else: of = len(ws_o)
    b3_lo, b3_hi = tlo_s * L_s, t_dense * L_s; dt3 = (b3_hi - b3_lo) / (M_mid_s * L_s)
    for bi in range(M_mid_s):
      tb0 = (b3_lo / L_s) + bi * dt3; w_b = b_b = 0.0
      for qi in range(4):
        t = tb0 + (qi + 0.5) * (dt3 / 4.0); rr_t = _rf(max(0.0, u_s - t)) / r0_s
        w_b += rr_t * (dt3 / 4.0) / t; b_b += L_s * rr_t * (dt3 / 4.0)
      ws_o.append(min(0.88, w_b)); lb_o.append(b_b / max(1e-9, w_b))
    ir0_w = (LiBs / Up) / r0_s; b_lo, b_hi = t_dense * L_s, L_s; li0 = _li(b_lo)
    span = max(0.0, _li(b_hi) - li0); lut_n = min(128, max(4, Up_s))
    lb_lut = [_inv_li(li0 + (k / lut_n) * span, b_lo, b_hi) for k in range(lut_n + 1)]
    for i in range(Up_s):
      pos = ((i + 0.5) * lut_n) / Up_s; bi = min(lut_n - 1, int(pos))
      lb = _inv_li(li0 + ((i + 0.5) / Up_s) * span, b_lo, lb_lut[1]) if bi == 0 else (lb_lut[bi] + (pos - bi) * (lb_lut[bi + 1] - lb_lut[bi]))
      ws_o.append(min(0.90, ir0_w * _rf(max(0.0, u_s - lb / L_s)) / math.exp(lb * LN2))); lb_o.append(lb)

  ng_cols = len(wg_d); U_tot = ng_cols + len(wf_d)
  s_ptr, s_col, keep_frac = _gen_coupled_2d_np_pool_csr(
    n_rels, ng_cols, wg_d, wf_d, lbg_d, lbf_d, ng, nf, 11.85, 15.90, 0.31, lg, lf, pois_fn,
    sd=rseed, p_keep_init=0.30, head_n=max(64, og + M_mid_g, of + M_mid_f),
  )
  dense_below_068 = set(range(og)) | set(range(ng_cols, ng_cols + of))
  meta = {
    "gate_mode": "coupled_2d_np_row_rejection", "unified_generator": True,
    "t_mid_lo": t_mid_lo, "t_dense": t_dense, "M_mid": M_mid_f + M_mid_g,
    "h_omit": h_omit, "stageb_row_keep_frac": round(keep_frac, 4),
  }
  return s_ptr, s_col, U_tot, dense_below_068, meta

def gen_filtsim_z12_rows(
  Up: int, rseed: int, rho_fn=_rho_series, pois_fn=_pois_z12,
  exc: float = 0.11, lf: float = 80.25, lg: float = 79.75,
  nf: float = 514.23, ng: float = 660.15, t_mid_lo: float = 0.68, t_dense: float = 0.80,
) -> tuple[list[dict[int, tuple[int, int, int, int]]], dict]:
  """Production coupled_2d_np_row_rejection live filtsim rows via the unified CSR generator."""
  s_ptr, s_col, _, _, meta = _build_prod_coupled2d_csr(Up, rseed, rho_fn, pois_fn, exc, lf, lg, nf, ng, t_mid_lo, t_dense)
  rng = random.Random(rseed + 7919); rr = rng.random; u12 = U12; R_n = len(s_ptr) - 1
  out_rows = [
    {s_col[p]: u12[int(rr() * 12)] for p in range(s_ptr[r], s_ptr[r + 1])}
    for r in range(R_n) if (s_ptr[r + 1] - s_ptr[r]) >= 2
  ]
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

def _real_alg_same_matrix_full_vs_proxy(
  row_ptr: array.array, col_idx: array.array, col_exp: array.array,
  sel: list[int] | range, U_real: int, d2c: dict[int, int], r_full: dict,
  sge_fn, w_tgt: float = 24.0, rows_2c_pre: list[dict] | None = None,
) -> dict:
  """Unaggregated real-algebraic same-coefficient full-vs-proxy domination (100% genuine prime ideals)."""
  sd = sorted(d2c.values()); omit_cols: set[int] = set()
  if sd:
    d_cut = max(3, sd[int(0.80 * len(sd))])
    for c, d in d2c.items():
      if d >= d_cut: omit_cols.add(c)
  n_omit = len(omit_cols); assert n_omit >= 1
  p_ptr = array.array("I", [0]); p_col = array.array("I"); p_exp = array.array("b"); p_wm = array.array("H")
  pc_a, pe_a, pp_a, pw_a = p_col.append, p_exp.append, p_ptr.append, p_wm.append
  for r in sel:
    wm = 0
    for q in range(row_ptr[r], row_ptr[r + 1]):
      c = col_idx[q]
      if c in omit_cols: wm += 1
      else: pc_a(c); pe_a(col_exp[q])
    pp_a(len(p_col)); pw_a(wm)
  assert len(p_ptr) == len(sel) + 1 and len(p_col) == len(p_exp)
  step_r = max(1, len(sel) >> 9)
  for ri in range(0, len(sel), step_r):
    r = sel[ri]; pk = p_ptr[ri]
    for q in range(row_ptr[r], row_ptr[r + 1]):
      if (c := col_idx[q]) not in omit_cols:
        assert p_col[pk] == c and p_exp[pk] == col_exp[q]; pk += 1
    assert pk == p_ptr[ri + 1]
  prox_surv, _, prox_wm = _csr_peel_to_2core_dicts(p_ptr, p_col, p_exp, range(len(sel)), U_real, check_recon=False, w_mid_rows=p_wm)
  del p_ptr, p_col, p_exp, p_wm
  r_prox = sge_fn(prox_surv, w_tgt=w_tgt, surplus=6, v_cap=255, check_recon=True, w_mid_in=prox_wm, extra_dense_cols=n_omit)
  del prox_surv, prox_wm, omit_cols
  assert r_full["missing_recon"] == 0 and r_prox["missing_recon"] == 0
  assert r_full["fin_surp"] == 6 and r_prox["fin_surp"] == 6
  assert r_full["lost_cols"] == 0 and r_prox["lost_cols"] == 0
  assert r_full["c_live"] < r_prox["c_live"] and r_full["N_sw"] < r_prox["N_sw"]
  rk_chk = (r_full["c_live"] <= 450 and rows_2c_pre is not None)
  rk_full = pre_null = post_null = None
  if rk_chk:
    rk_pre = _rank_mod_q_z12_fast(rows_2c_pre)  # type: ignore[arg-type]
    rk_full = _rank_mod_q_z12_fast(r_full["surv_rows"])
    pre_null = len(d2c) - rk_pre; post_null = r_full["c_live"] - rk_full
    assert post_null == pre_null
  return {
    "unaggregated_real_algebraic": True, "bit_identical_retained_exps": True,
    "dense_cols_omitted_in_proxy": n_omit,
    "full_nl": r_full["c_live"], "proxy_nl": r_prox["c_live"],
    "full_nl_over_proxy_nl": round(r_full["c_live"] / max(1, r_prox["c_live"]), 4),
    "full_N_sw": r_full["N_sw"], "proxy_N_sw": r_prox["N_sw"],
    "full_entries_over_proxy_entries": round(r_full["N_sw"] / max(1, r_prox["N_sw"]), 4),
    "full_W_row": r_full["W_row_exp"], "proxy_W_row": r_prox["W_row_exp"],
    "rank_mod_q_checked": rk_chk, "rank_mod_q_full": rk_full,
    "pre_sge_nullity": pre_null, "post_sge_nullity": post_null,
    "zero_sge_rank_loss": (post_null == pre_null) if rk_chk else None,
  }

def _same_matrix_full_vs_proxy_z12(
  U: int = 45056, seed: int = 20261211, w_tgt: float = 24.0, exc: float = 0.11, check_rank: bool = True, hx_fn=None,
) -> dict:
  """EXACT matched production full-vs-proxy domination on the SAME underlying coupled_2d_np matrix:
  - Draws per-edge Z[zeta_12] units ONCE BEFORE column omission and asserts 100% bit-identical retained coefficients.
  - Note: [lsmall, 0.68*L] is modeled via explicit small primes + n_ml rate-matched dense proxy columns; unaggregated
    all-prime full-vs-proxy domination runs directly on real_alg_u160k.b85 and real_alg_both_hiu.b85."""
  _gc.collect()
  s_ptr, s_col, U_tot, dense_below_068, meta = _build_prod_coupled2d_csr(U, seed, _rho_series, _pois_z12, exc=exc)
  R_n = len(s_ptr) - 1
  rng_z = random.Random(seed + 901); rrz = rng_z.random
  s_z = bytearray(int(rrz() * 12) for _ in range(len(s_col)))
  full_surv, mp_f, _ = _csr_peel_to_2core_dicts(s_ptr, s_col, None, range(R_n), U_tot, check_recon=True, z_units=s_z)
  assert mp_f == 0

  # Proxy omits all [0, 0.68) dense columns PLUS the densest 20% of surviving sparse 2-core columns
  # (charging them conservatively via extra_dense_cols = len(omit_cols) and per-row w_mid!).
  omit_cols = set(dense_below_068)
  d2c: dict[int, int] = {}
  for row in full_surv:
    for ent in row:
      c = ent >> 36
      if c not in omit_cols: d2c[c] = d2c.get(c, 0) + 1
  sd = sorted(d2c.values())
  if sd:
    d_cut = max(3, sd[int(0.80 * len(sd))])
    for c, d in d2c.items():
      if d >= d_cut: omit_cols.add(c)
  n_omit = len(omit_cols)

  p_ptr = array.array("I", [0]); p_col = array.array("I"); p_z = bytearray(); p_wm = array.array("H")
  pc_a, pz_a, pp_a, pw_a = p_col.append, p_z.append, p_ptr.append, p_wm.append
  for r in range(R_n):
    wm = 0
    for q in range(s_ptr[r], s_ptr[r + 1]):
      c = s_col[q]
      if c in omit_cols: wm += 1
      else: pc_a(c); pz_a(s_z[q])
    pp_a(len(p_col)); pw_a(wm)
  assert len(p_ptr) == len(s_ptr) and len(p_col) == len(p_z) and sum(p_wm) + len(p_col) == len(s_col)
  step_r = max(1, R_n >> 9)
  for r in range(0, R_n, step_r):
    pk = p_ptr[r]
    for q in range(s_ptr[r], s_ptr[r + 1]):
      if (c := s_col[q]) not in omit_cols:
        assert p_col[pk] == c and p_z[pk] == s_z[q]; pk += 1
    assert pk == p_ptr[r + 1]
  prox_surv, _, prox_wm = _csr_peel_to_2core_dicts(
    p_ptr, p_col, None, range(R_n), U_tot, check_recon=False, w_mid_rows=p_wm, z_units=p_z,
  )
  del s_ptr, s_col, s_z, p_ptr, p_col, p_z, p_wm
  if check_rank:
    from verify_h3_deg44 import clean_2core_dedup_hall_z12
    full_surv, _ = clean_2core_dedup_hall_z12(full_surv)

  r_full = _sge_z12_core(full_surv, w_tgt=w_tgt, surplus=6, v_cap=255, check_recon=True, return_rows=check_rank)
  r_prox = _sge_z12_core(prox_surv, w_tgt=w_tgt, surplus=6, v_cap=255, check_recon=True, w_mid_in=prox_wm, extra_dense_cols=n_omit)
  rk_before = _rank_mod_q_z12_fast(r_full["surv_rows"]) if check_rank else None
  pre_null = (r_full["c_live"] - rk_before) if (check_rank and rk_before is not None) else 0
  res_swaps = 0; rk_full = rk_before
  if check_rank and rk_before is not None and rk_before < r_full["c_live"]:
    pivs: dict[int, dict[int, int]] = {}; dep_i: list[int] = []
    P12, C1 = 2305843009213693921, 2123431527999914929; C2 = (C1 * C1) % P12; C3 = (C2 * C1) % P12
    def _ins(rw: dict[int, tuple[int, int, int, int]]) -> bool:
      d = {c: v for c, t in rw.items() if (v := (t[0] + t[1] * C1 + t[2] * C2 + t[3] * C3) % P12) != 0}
      while d:
        pc = min(d); pv = d[pc]
        if pc in pivs:
          for c, v in pivs[pc].items():
            nv = (d.get(c, 0) - pv * v) % P12
            if nv: d[c] = nv
            else: d.pop(c, None)
        else:
          iv = pow(pv, -1, P12); pivs[pc] = {c: (v * iv) % P12 for c, v in d.items()}; return True
      return False
    for idx_r, rw in enumerate(r_full["surv_rows"]):
      if not _ins(rw): dep_i.append(idx_r)
    dep_i.sort(key=lambda i: r_full["surv_row_w"][i], reverse=True)
    for res_rw, res_w in r_full["reserve_rows"]:
      if len(pivs) >= r_full["c_live"] or not dep_i: break
      if _ins(res_rw):
        rep = dep_i.pop(0); r_full["surv_rows"][rep] = res_rw
        r_full["N_sw"] += res_w - r_full["surv_row_w"][rep]
        r_full["surv_row_w"][rep] = res_w; r_full["W_row_exp"] = round(r_full["N_sw"] / max(1, r_full["rows"]), 3); res_swaps += 1
    rk_full = _rank_mod_q_z12_fast(r_full["surv_rows"])
  post_null = (r_full["c_live"] - rk_full) if (check_rank and rk_full is not None) else 0
  del full_surv, prox_surv, prox_wm, omit_cols; _gc.collect()

  assert r_full["missing_recon"] == 0 and r_prox["missing_recon"] == 0
  assert r_full["fin_surp"] == 6 and r_prox["fin_surp"] == 6
  assert r_full["lost_cols"] == 0 and r_prox["lost_cols"] == 0
  assert r_full["max_abs_6bkt"] <= 255 and r_prox["max_abs_6bkt"] <= 255
  assert r_full["c_live"] < r_prox["c_live"] and r_full["N_sw"] < r_prox["N_sw"]
  assert r_full["W_row_exp"] <= w_tgt + 0.5 and r_prox["W_row_exp"] <= w_tgt + 0.5
  if check_rank: assert rk_full == r_full["c_live"] and post_null == 0 and pre_null <= res_swaps
  hx_res = hx_fn(r_full["surv_rows"], r_full["c_live"], seed=seed + 777) if (hx_fn is not None and check_rank and post_null == 0) else None
  ret = {
    "same_underlying_matrix": True, "bit_identical_retained_z12_coeffs": True,
    "sub_068_band_modeled_as_dense_proxy_cols": True,
    "generator": "unified_coupled_2d_np_row_rejection_068_080",
    "stopping_criterion": "W24_mean_expanded_6bucket_row_guard", "exc": exc, "w_tgt": w_tgt, "cmax_guard": 255,
    "U": U, "mid_cols_omitted_in_proxy": n_omit, "stageb_keep_frac": meta["stageb_row_keep_frac"],
    "full_nl": r_full["c_live"], "proxy_nl": r_prox["c_live"], "full_nl_le_proxy_nl": True,
    "full_nl_over_proxy_nl": round(r_full["c_live"] / max(1, r_prox["c_live"]), 4),
    "full_N_sw": r_full["N_sw"], "proxy_N_sw": r_prox["N_sw"], "full_N_sw_le_proxy_N_sw": True,
    "full_entries_over_proxy_entries": round(r_full["N_sw"] / max(1, r_prox["N_sw"]), 4),
    "full_W_row": r_full["W_row_exp"], "proxy_W_row": r_prox["W_row_exp"],
    "full_W_row_over_proxy_W_row": round(r_full["W_row_exp"] / max(1e-9, r_prox["W_row_exp"]), 4),
    "fin_surp_full": r_full["fin_surp"], "fin_surp_proxy": r_prox["fin_surp"],
    "missing_recon_full": r_full["missing_recon"], "missing_recon_proxy": r_prox["missing_recon"],
    "rank_mod_q_checked": check_rank, "rank_mod_q_full": rk_full, "pre_repair_nullity": pre_null,
    "post_repair_nullity": post_null, "reserve_swaps_used": res_swaps,
    "full_rank_verified_on_returned_matrix": (rk_full == r_full["c_live"] and post_null == 0) if check_rank else None,
    "lost_full": r_full["lost_cols"], "lost_proxy": r_prox["lost_cols"],
  }
  if hx_res is not None: ret["hx_on_filtered_matrix"] = hx_res
  return ret

def _same_matrix_full_vs_proxy_ladder_z12(
  rungs: tuple[int, ...] = (49152, 57344, 65536, 73728, 81920),
  seed: int = 20261211, w_tgt: float = 24.0, exc: float = 0.11, hx_fn=None,
) -> list[dict]:
  out = [_same_matrix_full_vs_proxy_z12(U=U, seed=seed + U, w_tgt=w_tgt, exc=exc, check_rank=True, hx_fn=(hx_fn if i == 0 else None)) for i, U in enumerate(rungs)]
  assert all(
    x["full_nl_le_proxy_nl"] and x["full_N_sw_le_proxy_N_sw"] and x["full_entries_over_proxy_entries"] < 1.0
    and x["lost_full"] == 0 and x["lost_proxy"] == 0 and x["full_rank_verified_on_returned_matrix"] is True
    and x["fin_surp_full"] == 6 and x["missing_recon_full"] == 0
    for x in out
  )
  return out

