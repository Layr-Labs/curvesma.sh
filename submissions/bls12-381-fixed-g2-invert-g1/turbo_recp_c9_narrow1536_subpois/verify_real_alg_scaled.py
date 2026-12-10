"""verify_real_alg_scaled.py — Pure-stdlib live verification of scaled genuine (2,4) algebraic NFS matrices at U=8,289 (u_f=3.07) and U=134,853 (R/U=0.250)."""
import base64
import collections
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
      else:
        inv2 = (p + 1) >> 1; rs = set()
        for y in _modsqrt(17, p):
          for x in _modsqrt((5 + y) * inv2, p):
            assert (x ** 4 - 5 * x * x + 2) % p == 0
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
    sdz = [sge_fn(_syn([w * sgd for w in wg_d], [w * sfd for w in wf_d], 2000 + sd), w_tgt=24, surplus=6) for sd in range(2)]
    dz_cl = sum(x["c_live"] for x in sdz) / 2.0; dz_rw = sum(x["rows"] for x in sdz) / 2.0
    dz_nw = sum(x["rows"] * x["W_row_exp"] for x in sdz) / 2.0
    rcl, rrw = sr["c_live"] / max(1.0, dz_cl), sr["rows"] / max(1.0, dz_rw)
    rnw = (sr["rows"] * sr["W_row_exp"]) / max(1.0, dz_nw)
    assert sr["missing_recon"] == 0 and sr["fin_surp"] == 6 and rcl <= h3_mult and rrw <= h3_mult and rnw <= h3_nsw_mult and sr["W_row_exp"] <= 24.74
    hi_cols = {i for i, (p, _) in enumerate(gc) if p >= Bg // 3} | {ng + j for j, (p, _) in enumerate(fc) if p >= Bf // 3}
    hw = [sum(1 for c in r if c in hi_cols) for r in sub_rels]
    hm = sum(hw) / len(hw); hv = sum((x - hm) ** 2 for x in hw) / max(1, len(hw) - 1)
    lp_fano = hv / max(1e-12, hm); assert lp_fano < 0.90
    out_list.append({"deg": label, "Bg": Bg, "Bf": Bf, "U_real": U_real, "u_g": round(ug_r, 3), "u_f": round(uf_r, 3), "R_over_U": round(R_sub / U_real, 4), "R_sub": R_sub, "real_c_live": sr["c_live"], "real_rows": sr["rows"], "real_W_exp": sr["W_row_exp"], "dick_z12_c_live_mean": round(dz_cl, 2), "dick_z12_rows_mean": round(dz_rw, 2), "real_over_dick_z12_cols": round(rcl, 4), "real_over_dick_z12_rows": round(rrw, 4), "real_over_dick_z12_NW": round(rnw, 4), "large_prime_fano": round(lp_fano, 4)})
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
  gcd = math.gcd; rels: list[dict[int, tuple[int, int, int, int]]] = []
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
      assert tv == 1
    rels.append(row); s_lg += math.log2(vg); s_lf += math.log2(vf)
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
  sdz = [sge_fn(_syn([w * sgd for w in wg_d], [w * sfd for w in wf_d], 2000 + sd), w_tgt=24, surplus=6) for sd in range(2)]
  dz_cl = sum(x["c_live"] for x in sdz) / 2.0; dz_rw = sum(x["rows"] for x in sdz) / 2.0
  dz_nw = sum(x["rows"] * x["W_row_exp"] for x in sdz) / 2.0
  rcl, rrw = sr["c_live"] / max(1.0, dz_cl), sr["rows"] / max(1.0, dz_rw)
  rnw = (sr["rows"] * sr["W_row_exp"]) / max(1.0, dz_nw)
  assert sr["missing_recon"] == 0 and sr["fin_surp"] == 6 and rcl <= h3_mult and rrw <= h3_mult and rnw <= h3_nsw_mult and sr["W_row_exp"] <= 24.74
  hi_cols = {i for i, (p, _) in enumerate(gc) if p >= Bg // 2} | {ng + j for j, (p, _) in enumerate(fc) if p >= Bf // 2}
  hw = [sum(1 for c in r if c in hi_cols) for r in rels]
  hm = sum(hw) / len(hw); hv = sum((x - hm) ** 2 for x in hw) / max(1, len(hw) - 1)
  lp_fano = hv / max(1e-12, hm); assert lp_fano < 0.85
  return {"deg": label, "Bg": Bg, "Bf": Bf, "U_real": U_real, "u_g": round(ug_r, 3), "u_f": round(uf_r, 3), "R_over_U": round(R_tot / U_real, 4), "R_sub": R_tot, "real_c_live": sr["c_live"], "real_rows": sr["rows"], "real_W_exp": sr["W_row_exp"], "dick_z12_c_live_mean": round(dz_cl, 2), "dick_z12_rows_mean": round(dz_rw, 2), "real_over_dick_z12_cols": round(rcl, 4), "real_over_dick_z12_rows": round(rrw, 4), "real_over_dick_z12_NW": round(rnw, 4), "large_prime_fano": round(lp_fano, 4)}
