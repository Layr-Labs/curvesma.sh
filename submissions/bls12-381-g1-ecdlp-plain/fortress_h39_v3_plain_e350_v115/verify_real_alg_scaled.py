"""verify_real_alg_scaled.py — Pure-stdlib live verification of scaled genuine (2,4) algebraic NFS matrices at U=3k (u_f=4.87), U=44k (R/U=0.350), and U=135k (R/U=0.18-0.25)."""
import base64
import collections
import gc as _gc
import lzma
import math
import random
import struct
from pathlib import Path

U12 = ((1,0,0,0),(-1,0,0,0),(0,1,0,0),(0,-1,0,0),(0,0,1,0),(0,0,-1,0),(0,0,0,1),(0,0,0,-1),(-1,0,1,0),(1,0,-1,0),(0,-1,0,1),(0,1,0,-1))

def _modsqrt(a: int, p: int) -> list[int]:
  a %= p
  if a == 0: return [0]
  if p == 2: return [1]
  if pow(a, (p - 1) >> 1, p) != 1: return []
  if p & 3 == 3:
    x = pow(a, (p + 1) >> 2, p)
    return sorted({x, p - x})
  q, s = p - 1, 0
  while q & 1 == 0: q >>= 1; s += 1
  z = 2
  while pow(z, (p - 1) >> 1, p) != p - 1: z += 1
  c, x, t, m0 = pow(z, q, p), pow(a, (q + 1) >> 1, p), pow(a, q, p), s
  while t != 1:
    i, tt = 1, (t * t) % p
    while tt != 1: tt = (tt * tt) % p; i += 1
    b = pow(c, 1 << (m0 - i - 1), p)
    x = (x * b) % p; t = (t * b * b) % p; c = (b * b) % p; m0 = i
  return sorted({x, p - x})

_QR17 = frozenset((0, 1, 2, 4, 8, 9, 13, 15, 16))
def _fast_fb_24(is_f: bool, B: int) -> list[tuple[int, int]]:
  sieve = bytearray([1]) * (B + 1); sieve[0:2] = b"\x00\x00"
  for i in range(2, math.isqrt(B) + 1):
    if sieve[i]: sieve[i * i : B + 1 : i] = b"\x00" * ((B - i * i) // i + 1)
  ps = [i for i, v in enumerate(sieve) if v]
  cols: list[tuple[int, int]] = []
  for p in ps:
    if not is_f:
      if p != 2:
        inv2 = (p + 1) >> 1
        for y in _modsqrt(165, p):
          r = ((y + 1) * inv2) % p
          assert (r * r - r - 41) % p == 0
          cols.append((p, r))
    else:
      if p == 2:
        cols.extend([(2, 0), (2, 1)])
      elif (p % 17) in _QR17:
        inv2 = (p + 1) >> 1; rs = set()
        for y in _modsqrt(17, p):
          for x in _modsqrt((5 + y) * inv2, p):
            xx = (x * x) % p
            assert (xx * xx - 5 * xx + 2) % p == 0
            rs.add(x)
        for x in sorted(rs): cols.append((p, x))
  return cols

def _mk_tree(plist: list[int], lo: int, hi: int) -> list[tuple[int, list[tuple[int, list[int]]]]]:
  ps = [p for p in plist if lo < p <= hi]
  leaves = [ps[i : i + 20] for i in range(0, len(ps), 20)]
  lprods = [math.prod(lf) for lf in leaves]
  groups = []
  for i in range(0, len(leaves), 12):
    sub = list(zip(lprods[i : i + 12], leaves[i : i + 12]))
    groups.append((math.prod(x[0] for x in sub), sub))
  return groups

def _resolve_asset(b85_path: Path) -> Path:
  if b85_path.is_file(): return b85_path
  here = Path(__file__).resolve().parent
  for d in (here / "files", here, b85_path.parent / "files", b85_path.parent.parent):
    cand = d / b85_path.name
    if cand.is_file(): return cand
  raise FileNotFoundError(str(b85_path))

def verify_packed_real_alg_24(b85_path: Path, Bg: int, Bf: int, label: str, sge_fn, rho_fn, pois_fn, h3_mult: float = 2.00, h3_nsw_mult: float = 2.90, check_recon: bool = True, r_fracs: tuple[float, ...] = (1.0,)) -> dict | list[dict]:
  raw = lzma.decompress(base64.b85decode(_resolve_asset(b85_path).read_bytes()))
  assert len(raw) % 4 == 0
  pairs = [struct.unpack_from("<hH", raw, off) for off in range(0, len(raw), 4)]
  gc, fc = _fast_fb_24(False, Bg), _fast_fb_24(True, Bf)
  ng, nf = len(gc), len(fc); U_real = ng + nf
  gp: dict[int, list[tuple[int, int]]] = collections.defaultdict(list)
  fp: dict[int, list[tuple[int, int]]] = collections.defaultdict(list)
  for i, (p, r) in enumerate(gc): gp[p].append((i, r))
  for j, (p, r) in enumerate(fc): fp[p].append((j, r))
  sp_g, sp_f = sorted(gp), sorted(fp)
  g_cut = min(Bg, 100_000); f_cut = min(Bf, 150_000)
  sm_g = [p for p in sp_g if p <= 400]; sm_f = [p for p in sp_f if p <= 400]
  tg_tree = _mk_tree(sp_g, 400, g_cut) if Bg > 400 else []
  tf_tree = _mk_tree(sp_f, 400, f_cut) if Bf > 400 else []
  gcd = math.gcd; rels: list[dict[int, tuple[int, int, int, int]]] = []
  s_lg = s_lf = 0.0
  for a, b in pairs:
    assert a != 0 and b >= 1 and gcd(abs(a), b) == 1
    vg = abs(-41 * b * b - a * b + a * a)
    vf = abs(2 * (b ** 4) - 5 * (a * a) * (b * b) + (a ** 4))
    assert vg > 1 and vf > 1
    row: dict[int, tuple[int, int, int, int]] = {}
    tv = vg
    for p in sm_g:
      if p * p > tv: break
      if tv % p == 0:
        r = -1 if b % p == 0 else (a * pow(b, -1, p)) % p
        for ci, tr in gp[p]:
          if tr == r:
            e = 0
            while tv % p == 0: tv //= p; e += 1
            row[ci] = (e, 0, 0, 0); break
    if tv > 1 and tv in gp:
      r = -1 if b % tv == 0 else (a * pow(b, -1, tv)) % tv
      for ci, tr in gp[tv]:
        if tr == r: row[ci] = (row.get(ci, (0,0,0,0))[0] + 1, 0, 0, 0); tv = 1; break
    if tv > 1:
      for gp_big, sub in tg_tree:
        if gcd(tv, gp_big) > 1:
          for lp, ps_lf in sub:
            if gcd(tv, lp) > 1:
              for p in ps_lf:
                if tv % p == 0:
                  r = -1 if b % p == 0 else (a * pow(b, -1, p)) % p
                  for ci, tr in gp[p]:
                    if tr == r:
                      e = 0
                      while tv % p == 0: tv //= p; e += 1
                      row[ci] = (e, 0, 0, 0); break
          if tv <= Bg and tv in gp:
            r = -1 if b % tv == 0 else (a * pow(b, -1, tv)) % tv
            for ci, tr in gp[tv]:
              if tr == r: row[ci] = (row.get(ci, (0,0,0,0))[0] + 1, 0, 0, 0); tv = 1; break
            if tv == 1: break
    if tv > 1:
      for p in sp_g:
        if p <= g_cut: continue
        if p * p > tv: break
        if tv % p == 0:
          r = -1 if b % p == 0 else (a * pow(b, -1, p)) % p
          for ci, tr in gp[p]:
            if tr == r:
              e = 0
              while tv % p == 0: tv //= p; e += 1
              row[ci] = (e, 0, 0, 0); break
      if tv > 1 and tv in gp:
        r = -1 if b % tv == 0 else (a * pow(b, -1, tv)) % tv
        for ci, tr in gp[tv]:
          if tr == r: row[ci] = (row.get(ci, (0,0,0,0))[0] + 1, 0, 0, 0); tv = 1; break
    tv2 = vf
    for p in sm_f:
      if p * p > tv2: break
      if tv2 % p == 0:
        r = -1 if b % p == 0 else (a * pow(b, -1, p)) % p
        for cj, tr in fp[p]:
          if tr == r:
            e = 0
            while tv2 % p == 0: tv2 //= p; e += 1
            row[ng + cj] = (-e, 0, 0, 0); break
    if tv2 > 1 and tv2 in fp:
      r = -1 if b % tv2 == 0 else (a * pow(b, -1, tv2)) % tv2
      for cj, tr in fp[tv2]:
        if tr == r: row[ng + cj] = (row.get(ng + cj, (0,0,0,0))[0] - 1, 0, 0, 0); tv2 = 1; break
    if tv2 > 1:
      for fp_big, sub in tf_tree:
        if gcd(tv2, fp_big) > 1:
          for lp, ps_lf in sub:
            if gcd(tv2, lp) > 1:
              for p in ps_lf:
                if tv2 % p == 0:
                  r = -1 if b % p == 0 else (a * pow(b, -1, p)) % p
                  for cj, tr in fp[p]:
                    if tr == r:
                      e = 0
                      while tv2 % p == 0: tv2 //= p; e += 1
                      row[ng + cj] = (-e, 0, 0, 0); break
          if tv2 <= Bf and tv2 in fp:
            r = -1 if b % tv2 == 0 else (a * pow(b, -1, tv2)) % tv2
            for cj, tr in fp[tv2]:
              if tr == r: row[ng + cj] = (row.get(ng + cj, (0,0,0,0))[0] - 1, 0, 0, 0); tv2 = 1; break
            if tv2 == 1: break
    if tv2 > 1:
      for p in sp_f:
        if p <= f_cut: continue
        if p * p > tv2: break
        if tv2 % p == 0:
          r = -1 if b % p == 0 else (a * pow(b, -1, p)) % p
          for cj, tr in fp[p]:
            if tr == r:
              e = 0
              while tv2 % p == 0: tv2 //= p; e += 1
              row[ng + cj] = (-e, 0, 0, 0); break
      if tv2 > 1 and tv2 in fp:
        r = -1 if b % tv2 == 0 else (a * pow(b, -1, tv2)) % tv2
        for cj, tr in fp[tv2]:
          if tr == r: row[ng + cj] = (row.get(ng + cj, (0,0,0,0))[0] - 1, 0, 0, 0); tv2 = 1; break
    assert tv == 1 and tv2 == 1 and len(row) >= 2
    rels.append(row); s_lg += math.log2(vg); s_lf += math.log2(vf)
  del pairs, gp, fp, sp_g, sp_f, sm_g, sm_f, tg_tree, tf_tree; _gc.collect()
  R_tot = len(rels); logBg, logBf = math.log(Bg), math.log(Bf)
  ug_r = (s_lg / R_tot) / math.log2(Bg); uf_r = (s_lf / R_tot) / math.log2(Bf)
  wg_d = [(1.0 / p) * (rho_fn(max(0.0, ug_r - math.log(p) / logBg)) / rho_fn(ug_r)) for p, _ in gc]
  wf_d = [(1.0 / p) * (rho_fn(max(0.0, uf_r - math.log(p) / logBf)) / rho_fn(uf_r)) for p, _ in fc]
  out_list = []
  for rf in r_fracs:
    R_sub = R_tot if rf >= 0.9999 else min(R_tot, int(round(rf * U_real)))
    sub_rels = rels if R_sub == R_tot else random.Random(20261210 + R_sub).sample(rels, R_sub)
    mg = sum(sum(1 for c in r if c < ng) for r in sub_rels) / R_sub
    mf = sum(sum(1 for c in r if c >= ng) for r in sub_rels) / R_sub
    sgd, sfd = mg / sum(wg_d), mf / sum(wf_d)
    def _syn(w_g: list[float], w_f: list[float], sd: int) -> list[dict]:
      rg = random.Random(sd); rows: list[dict] = [{} for _ in range(R_sub)]
      for c, w in enumerate(w_g):
        cnt = min(R_sub, pois_fn(R_sub * min(0.90, w), rg))
        if cnt:
          for r in rg.sample(range(R_sub), cnt): rows[r][c] = rg.choice(U12)
      for j, w in enumerate(w_f):
        cnt = min(R_sub, pois_fn(R_sub * min(0.90, w), rg))
        if cnt:
          for r in rg.sample(range(R_sub), cnt): rows[r][ng + j] = rg.choice(U12)
      return [r for r in rows if len(r) >= 2]
    sr = sge_fn(sub_rels, w_tgt=24, surplus=6, check_recon=(check_recon and R_sub == R_tot))
    n_dz = 1 if U_real > 30_000 else 2
    sdz = [sge_fn(_syn([w * sgd for w in wg_d], [w * sfd for w in wf_d], 2000 + sd), w_tgt=24, surplus=6) for sd in range(n_dz)]
    dz_cl = sum(x["c_live"] for x in sdz) / float(n_dz); dz_rw = sum(x["rows"] for x in sdz) / float(n_dz)
    dz_nw = sum(x["rows"] * x["W_row_exp"] for x in sdz) / float(n_dz)
    rcl, rrw = sr["c_live"] / max(1.0, dz_cl), sr["rows"] / max(1.0, dz_rw)
    rnw = (sr["rows"] * sr["W_row_exp"]) / max(1.0, dz_nw)
    assert sr["missing_recon"] == 0 and sr["fin_surp"] == 6 and rcl <= h3_mult and rrw <= h3_mult and rnw <= h3_nsw_mult and sr["W_row_exp"] <= 24.74
    out_list.append({"deg": label, "Bg": Bg, "Bf": Bf, "U_real": U_real, "u_g": round(ug_r, 3), "u_f": round(uf_r, 3), "R_over_U": round(R_sub / U_real, 4), "R_sub": R_sub, "real_c_live": sr["c_live"], "real_rows": sr["rows"], "real_W_exp": sr["W_row_exp"], "dick_z12_c_live_mean": round(dz_cl, 2), "dick_z12_rows_mean": round(dz_rw, 2), "real_over_dick_z12_cols": round(rcl, 4), "real_over_dick_z12_rows": round(rrw, 4), "real_over_dick_z12_NW": round(rnw, 4)})
    del sub_rels, sdz; _gc.collect()
  del rels, gc, fc, wg_d, wf_d; _gc.collect()
  return out_list[0] if len(r_fracs) == 1 else out_list

def _fast_fb_hiu49(B: int) -> list[tuple[int, int]]:
  sieve = bytearray([1]) * (B + 1); sieve[0:2] = b"\x00\x00"
  for i in range(2, math.isqrt(B) + 1):
    if sieve[i]: sieve[i * i : B + 1 : i] = b"\x00" * ((B - i * i) // i + 1)
  cols: list[tuple[int, int]] = []
  for p in (i for i, v in enumerate(sieve) if v):
    if p == 2: cols.append((2, -1))
    elif p == 3: cols.extend([(3, -1), (3, 1), (3, 2)])
    else:
      inv6 = pow(6, -1, p); rs = set()
      for y in _modsqrt(883, p):
        for z in (((23 + y) * inv6) % p, ((23 - y) * inv6) % p):
          for x in _modsqrt(z, p):
            assert (6 * pow(x, 4, p) - 46 * x * x - 59) % p == 0
            rs.add(x)
      for x in sorted(rs): cols.append((p, x))
  return cols

def verify_packed_real_alg_24_hiu(b85_path: Path, Bg: int, Bf: int, label: str, sge_fn, rho_fn, pois_fn, h3_mult: float = 2.00, h3_nsw_mult: float = 2.90, check_recon: bool = True) -> dict:
  raw = lzma.decompress(base64.b85decode(b"".join(_resolve_asset(b85_path).read_bytes().split())))
  assert len(raw) % 6 == 0
  pairs = [struct.unpack_from("<iH", raw, off) for off in range(0, len(raw), 6)]
  gc, fc = _fast_fb_24(False, Bg), _fast_fb_hiu49(Bf)
  ng, nf = len(gc), len(fc); U_real = ng + nf
  gp: dict[int, list[tuple[int, int]]] = collections.defaultdict(list)
  fp: dict[int, list[tuple[int, int]]] = collections.defaultdict(list)
  for i, (p, r) in enumerate(gc): gp[p].append((i, r))
  for j, (p, r) in enumerate(fc): fp[p].append((j, r))
  sp_g, sp_f = sorted(gp), sorted(fp)
  sm_g = [p for p in sp_g if p <= 300]; sm_f = [p for p in sp_f if p <= 300]
  tg_tree = _mk_tree(sp_g, 300, Bg) if Bg > 300 else []
  tf_tree = _mk_tree(sp_f, 300, Bf) if Bf > 300 else []
  gcd = math.gcd; rels: list[dict[int, tuple[int, int, int, int]]] = []
  s_lg = s_lf = 0.0
  for a, b in pairs:
    assert a != 0 and b >= 1 and gcd(abs(a), b) == 1
    vg = abs(-41 * b * b - a * b + a * a)
    vf = abs(6 * (a ** 4) - 46 * (a * a) * (b * b) - 59 * (b ** 4))
    assert vg > 1 and vf > 1
    row: dict[int, tuple[int, int, int, int]] = {}
    for off, tv0, pmap, sm_s, t_tree, B_s, sgn in ((0, vg, gp, sm_g, tg_tree, Bg, 1), (ng, vf, fp, sm_f, tf_tree, Bf, -1)):
      tv = tv0
      for p in sm_s:
        if tv == 1 or p * p > tv: break
        if tv % p == 0:
          r = -1 if b % p == 0 else (a * pow(b, -1, p)) % p
          for ci, tr in pmap[p]:
            if tr == r:
              e = 0
              while tv % p == 0: tv //= p; e += 1
              row[off + ci] = (sgn * e, 0, 0, 0); break
      if tv > 1 and tv <= B_s and tv in pmap:
        r = -1 if b % tv == 0 else (a * pow(b, -1, tv)) % tv
        for ci, tr in pmap[tv]:
          if tr == r: row[off + ci] = (row.get(off + ci, (0,0,0,0))[0] + sgn, 0, 0, 0); tv = 1; break
      if tv > 1:
        for gp_big, sub in t_tree:
          if gcd(tv, gp_big) > 1:
            for lp, ps_lf in sub:
              if gcd(tv, lp) > 1:
                for p in ps_lf:
                  if tv % p == 0:
                    r = -1 if b % p == 0 else (a * pow(b, -1, p)) % p
                    for ci, tr in pmap[p]:
                      if tr == r:
                        e = 0
                        while tv % p == 0: tv //= p; e += 1
                        row[off + ci] = (sgn * e, 0, 0, 0); break
            if tv <= B_s and tv in pmap:
              r = -1 if b % tv == 0 else (a * pow(b, -1, tv)) % tv
              for ci, tr in pmap[tv]:
                if tr == r: row[off + ci] = (row.get(off + ci, (0,0,0,0))[0] + sgn, 0, 0, 0); tv = 1; break
              if tv == 1: break
      assert tv == 1
    rels.append(row); s_lg += math.log2(vg); s_lf += math.log2(vf)
  del pairs, gp, fp, sp_g, sp_f, sm_g, sm_f, tg_tree, tf_tree; _gc.collect()
  R_tot = len(rels); logBg, logBf = math.log(Bg), math.log(Bf)
  ug_r = (s_lg / R_tot) / math.log2(Bg); uf_r = (s_lf / R_tot) / math.log2(Bf)
  assert uf_r >= 4.80
  wg_d = [(1.0 / p) * (rho_fn(max(0.0, ug_r - math.log(p) / logBg)) / rho_fn(ug_r)) for p, _ in gc]
  wf_d = [(1.0 / p) * (rho_fn(max(0.0, uf_r - math.log(p) / logBf)) / rho_fn(uf_r)) for p, _ in fc]
  mg = sum(sum(1 for c in r if c < ng) for r in rels) / R_tot
  mf = sum(sum(1 for c in r if c >= ng) for r in rels) / R_tot
  sgd, sfd = mg / sum(wg_d), mf / sum(wf_d)
  def _syn(w_g: list[float], w_f: list[float], sd: int) -> list[dict]:
    rg = random.Random(sd); rows: list[dict] = [{} for _ in range(R_tot)]
    for c, w in enumerate(w_g):
      cnt = min(R_tot, pois_fn(R_tot * min(0.90, w), rg))
      if cnt:
        for r in rg.sample(range(R_tot), cnt): rows[r][c] = rg.choice(U12)
    for j, w in enumerate(w_f):
      cnt = min(R_tot, pois_fn(R_tot * min(0.90, w), rg))
      if cnt:
        for r in rg.sample(range(R_tot), cnt): rows[r][ng + j] = rg.choice(U12)
    return [r for r in rows if len(r) >= 2]
  sr = sge_fn(rels, w_tgt=24, surplus=6, check_recon=check_recon)
  sdz = [sge_fn(_syn([w * sgd for w in wg_d], [w * sfd for w in wf_d], 2000), w_tgt=24, surplus=6)]
  dz_cl = float(sdz[0]["c_live"]); dz_rw = float(sdz[0]["rows"])
  dz_nw = float(sdz[0]["rows"] * sdz[0]["W_row_exp"])
  rcl, rrw = sr["c_live"] / max(1.0, dz_cl), sr["rows"] / max(1.0, dz_rw)
  rnw = (sr["rows"] * sr["W_row_exp"]) / max(1.0, dz_nw)
  assert sr["missing_recon"] == 0 and sr["fin_surp"] == 6 and rcl <= h3_mult and rrw <= h3_mult and rnw <= h3_nsw_mult and sr["W_row_exp"] <= 24.74
  return {"deg": label, "Bg": Bg, "Bf": Bf, "U_real": U_real, "u_g": round(ug_r, 3), "u_f": round(uf_r, 3), "R_over_U": round(R_tot / U_real, 4), "R_sub": R_tot, "real_c_live": sr["c_live"], "real_rows": sr["rows"], "real_W_exp": sr["W_row_exp"], "dick_z12_c_live_mean": round(dz_cl, 2), "dick_z12_rows_mean": round(dz_rw, 2), "real_over_dick_z12_cols": round(rcl, 4), "real_over_dick_z12_rows": round(rrw, 4), "real_over_dick_z12_NW": round(rnw, 4)}
def verify_h3_real_alg_vs_dickman_sge_cal_impl(sge_fn, rho_fn, pois_fn, h3_mult: float = 2.00, h3_nsw_mult: float = 2.90) -> dict:
  def _ev_hom(poly: list[int], a: int, b: int) -> int:
    deg, res, ap = len(poly) - 1, 0, 1
    bp = [1] * (deg + 1)
    for i in range(1, deg + 1): bp[i] = bp[i - 1] * b
    for i, c in enumerate(poly): res += c * ap * bp[deg - i]; ap *= a
    return res
  _rc_p: dict[tuple[tuple[int, ...], int], list[int]] = {}
  def _roots_p(poly: list[int], p: int) -> list[int]:
    key = (tuple(poly), p)
    res = _rc_p.get(key)
    if res is not None: return res
    rs = []
    for a in range(p):
      v = 0
      for c in reversed(poly): v = (v * a + c) % p
      if v == 0: rs.append(a)
    if poly[-1] % p == 0: rs.append(-1)
    _rc_p[key] = rs
    return rs
  _SP_ALL = [p for p in range(2, 2201) if all(p % d for d in range(2, math.isqrt(p) + 1))]
  def _sieve_pair(deg_lbl: str, GP: list[int], FP: list[int], Bg: int, Bf: int, A_max: int, B_min: int, B_max: int, max_rels: int, r_targets: tuple[float, ...]) -> list[dict]:
    SP = [p for p in _SP_ALL if p <= max(Bg, Bf)]
    g_o = [(p, t) for p in SP if p <= Bg for t in _roots_p(GP, p)]
    f_o = [(p, t) for p in SP if p <= Bf for t in _roots_p(FP, p)]
    gbp: dict[int, list[tuple[int, int]]] = {}; fbp: dict[int, list[tuple[int, int]]] = {}
    for i, (p, t) in enumerate(g_o): gbp.setdefault(p, []).append((i, t))
    for i, (p, t) in enumerate(f_o): fbp.setdefault(p, []).append((i, t))
    n_g, n_f = len(g_o), len(f_o); U_real = n_g + n_f
    lp_map = {p: math.log2(p) for p in SP}; width = 2 * A_max + 1
    real_rels: list[dict[int, tuple[int, int, int, int]]] = []
    s_lg = s_lf = 0.0; gcd = math.gcd
    for b in range(B_min, B_max + 1):
      if len(real_rels) >= max_rels: break
      ga = [0.0] * width; fa = [0.0] * width
      for p, lst in gbp.items():
        lp = lp_map[p]
        for _, t in lst:
          if t == -1:
            if b % p == 0:
              for j in range(width): ga[j] += lp
          else:
            a0 = (t * b) % p
            for j in range((a0 + A_max) % p, width, p): ga[j] += lp
      for p, lst in fbp.items():
        lp = lp_map[p]
        for _, t in lst:
          if t == -1:
            if b % p == 0:
              for j in range(width): fa[j] += lp
          else:
            a0 = (t * b) % p
            for j in range((a0 + A_max) % p, width, p): fa[j] += lp
      for j in range(width):
        if len(real_rels) >= max_rels: break
        a = j - A_max
        if a == 0 or gcd(abs(a), b) != 1: continue
        vg = abs(_ev_hom(GP, a, b)); vf = abs(_ev_hom(FP, a, b))
        if vg < 2 or vf < 2: continue
        if ga[j] + 0.5 < math.log2(vg) or fa[j] + 0.5 < math.log2(vf): continue
        row: dict[int, tuple[int, int, int, int]] = {}
        tg = vg
        for p, lst in gbp.items():
          if p * p > tg: break
          if tg % p == 0:
            e = 0
            while tg % p == 0: tg //= p; e += 1
            r = -1 if b % p == 0 else (a * pow(b, -1, p)) % p
            for idx, t in lst:
              if t == r: row[idx] = (e, 0, 0, 0); break
        if tg > 1:
          if tg <= Bg and tg in gbp:
            r = -1 if b % tg == 0 else (a * pow(b, -1, tg)) % tg
            for idx, t in gbp[tg]:
              if t == r: row[idx] = (row.get(idx, (0,0,0,0))[0] + 1, 0, 0, 0); tg = 1; break
        if tg != 1: continue
        tf = vf
        for p, lst in fbp.items():
          if p * p > tf: break
          if tf % p == 0:
            e = 0
            while tf % p == 0: tf //= p; e += 1
            r = -1 if b % p == 0 else (a * pow(b, -1, p)) % p
            for idx, t in lst:
              if t == r: row[n_g + idx] = (-e, 0, 0, 0); break
        if tf > 1:
          if tf <= Bf and tf in fbp:
            r = -1 if b % tf == 0 else (a * pow(b, -1, tf)) % tf
            for idx, t in fbp[tf]:
              if t == r: row[n_g + idx] = (row.get(n_g + idx, (0,0,0,0))[0] - 1, 0, 0, 0); tf = 1; break
        if tf != 1 or len(row) < 2: continue
        real_rels.append(row); s_lg += math.log2(vg); s_lf += math.log2(vf)
    n_real = len(real_rels); logBg, logBf = math.log(Bg), math.log(Bf)
    ug_r = (s_lg / n_real) / math.log2(Bg); uf_r = (s_lf / n_real) / math.log2(Bf)
    wg_d = [(1.0 / p) * (rho_fn(max(0.0, ug_r - math.log(p) / logBg)) / rho_fn(ug_r)) for p, _ in g_o]
    wf_d = [(1.0 / p) * (rho_fn(max(0.0, uf_r - math.log(p) / logBf)) / rho_fn(uf_r)) for p, _ in f_o]
    wg_1 = [1.0 / p for p, _ in g_o]; wf_1 = [1.0 / p for p, _ in f_o]
    out_r = []
    for mult_r in r_targets:
      R_sub = min(n_real, int(round(mult_r * U_real)))
      sub_real = random.Random(20261210 + R_sub + U_real).sample(real_rels, R_sub)
      mg = sum(sum(1 for c in r if c < n_g) for r in sub_real) / R_sub
      mf = sum(sum(1 for c in r if c >= n_g) for r in sub_real) / R_sub
      sgd, sfd = mg / sum(wg_d), mf / sum(wf_d); sg1, sf1 = mg / sum(wg_1), mf / sum(wf_1)
      def _syn(w_g, w_f, sd, z12):
        rg = random.Random(sd); rows = [{} for _ in range(R_sub)]
        for c, w in enumerate(w_g):
          cnt = min(R_sub, pois_fn(R_sub * min(0.90, w), rg))
          if cnt:
            for r in rg.sample(range(R_sub), cnt): rows[r][c] = rg.choice(U12) if z12 else (1, 0, 0, 0)
        for j, w in enumerate(w_f):
          cnt = min(R_sub, pois_fn(R_sub * min(0.90, w), rg))
          if cnt:
            for r in rg.sample(range(R_sub), cnt): rows[r][n_g + j] = rg.choice(U12) if z12 else (-1, 0, 0, 0)
        return [r for r in rows if len(r) >= 2]
      sr = sge_fn(sub_real, w_tgt=24, surplus=6, check_recon=True)
      dz = sge_fn(_syn([w * sgd for w in wg_d], [w * sfd for w in wf_d], 2000, True), w_tgt=24, surplus=6)
      z1 = sge_fn(_syn([w * sg1 for w in wg_1], [w * sf1 for w in wf_1], 3000, False), w_tgt=24, surplus=6)
      dz_cl, dz_rw = float(dz["c_live"]), float(dz["rows"]); dz_nw = float(dz["rows"] * dz["W_row_exp"])
      z1_cl, z1_rw = float(z1["c_live"]), float(z1["rows"])
      rcl, rrw = sr["c_live"] / max(1.0, dz_cl), sr["rows"] / max(1.0, dz_rw)
      rnw = (sr["rows"] * sr["W_row_exp"]) / max(1.0, dz_nw)
      assert sr["missing_recon"] == 0 and sr["fin_surp"] == 6 and rcl <= h3_mult and rrw <= h3_mult and rnw <= h3_nsw_mult
      out_r.append({"deg": deg_lbl, "Bg": Bg, "Bf": Bf, "U_real": U_real, "u_g": round(ug_r, 3), "u_f": round(uf_r, 3), "R_over_U": round(R_sub / U_real, 4), "R_sub": R_sub, "real_c_live": sr["c_live"], "real_rows": sr["rows"], "real_W_exp": sr["W_row_exp"], "dick_z12_c_live_mean": round(dz_cl, 2), "dick_z12_rows_mean": round(dz_rw, 2), "real_over_dick_z12_cols": round(rcl, 4), "real_over_dick_z12_rows": round(rrw, 4), "real_over_dick_z12_NW": round(rnw, 4), "real_over_zipf1p_cols": round(sr["c_live"] / max(1.0, z1_cl), 4), "real_over_zipf1p_rows": round(sr["rows"] / max(1.0, z1_rw), 4)})
    return out_r
  regimes = []
  regimes.extend(_sieve_pair("(2,4)", [-41, -1, 1], [2, 0, -5, 0, 1], 1500, 2000, 500, 1, 110, 460, (0.85,)))
  regimes.extend(_sieve_pair("(4,2)", [2, 0, -5, 0, 1], [-41, -1, 1], 2000, 1500, 500, 1, 110, 460, (0.85,)))
  regimes.extend(_sieve_pair("(3,4)", [1, -2, -1, 1], [2, 0, -5, 0, 1], 1500, 2200, 450, 1, 140, 460, (0.92,)))
  regimes.extend(_sieve_pair("(4,3)", [2, 0, -5, 0, 1], [1, -2, -1, 1], 2200, 1500, 450, 1, 140, 460, (0.92,)))
  regimes.append(verify_packed_real_alg_24_hiu(Path("real_alg_u3k_hiu.b85"), 12000, 12000, "(2,4)_U3k_hiu49", sge_fn, rho_fn, pois_fn, h3_mult, h3_nsw_mult, True))
  max_cl_ratio = max(r["real_over_dick_z12_cols"] for r in regimes)
  max_rw_ratio = max(r["real_over_dick_z12_rows"] for r in regimes)
  max_nw_ratio = max(r["real_over_dick_z12_NW"] for r in regimes)
  mean_nw_ratio = sum(r["real_over_dick_z12_NW"] for r in regimes) / len(regimes)
  assert max_cl_ratio <= h3_mult and max_rw_ratio <= h3_mult and max_nw_ratio <= h3_nsw_mult
  return {"ok": True, "degrees_live": ["(2,4)", "(2,4)_U3k_hiu49", "(4,2)", "(3,4)", "(4,3)"], "U_range": [min(r["U_real"] for r in regimes), max(r["U_real"] for r in regimes)], "u_max_live": max(max(r["u_g"], r["u_f"]) for r in regimes), "R_over_U_min": min(r["R_over_U"] for r in regimes), "h3_mult_charged": h3_mult, "h3_nsw_mult_charged": h3_nsw_mult, "max_real_over_dick_z12_cols": round(max_cl_ratio, 4), "max_real_over_dick_z12_rows": round(max_rw_ratio, 4), "max_real_over_dick_z12_NW": round(max_nw_ratio, 4), "mean_real_over_dick_z12_NW": round(mean_nw_ratio, 4), "covered_by_h3_mult": bool(max_cl_ratio <= h3_mult and max_rw_ratio <= h3_mult and max_nw_ratio <= h3_nsw_mult), "regimes": regimes}
