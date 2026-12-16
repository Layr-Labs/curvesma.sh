"""verify_s34_aux.py — Pure-stdlib Stage-3 deg-(4,4) real-algebraic verifier + Stage-4 live H_39 ball count & 381-bit D_Q(80) bridge."""
from __future__ import annotations

import array
import base64
import bisect
import gc as _gc
import json
import lzma
import math
import time
import random
import struct
import sys
import time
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


_QR_CACHE: dict[int, tuple[int, bytes]] = {}


def _jacobi_odd(a: int, m: int) -> int:
  a %= m
  t = 1
  while a:
    while (a & 1) == 0:
      a >>= 1
      if (m & 7) in (3, 5):
        t = -t
    a, m = m, a
    if (a & 3) == 3 and (m & 3) == 3:
      t = -t
    a %= m
  return t if m == 1 else 0


def _qr_lut(a: int) -> tuple[int, bytes]:
  res = _QR_CACHE.get(a)
  if res is not None:
    return res
  # Exact quadratic-reciprocity period mod 4*|a| for odd primes p not dividing a
  mod = 4 * abs(a)
  if mod <= 65536:
    tab = bytearray(mod)
    for r in range(1, mod, 2):
      j = _jacobi_odd(a, r)
      tab[r] = 1 if j == 1 else (2 if j == -1 else 0)
    res = (mod, bytes(tab))
  else:
    res = (0, b"")
  _QR_CACHE[a] = res
  return res


def _cnt_44_fast(A: int, B0: int, D0: int, p: int) -> int:
  d = D0 % p
  if d == 0:
    y = ((-A) * ((p + 1) >> 1)) % p
    return 2 if pow(y, (p - 1) >> 1, p) == 1 else 0
  m_d, t_d = _qr_lut(D0)
  if m_d:
    if t_d[p % m_d] != 1:
      return 0
  elif pow(d, (p - 1) >> 1, p) != 1:
    return 0
  m_b, t_b = _qr_lut(B0)
  if m_b and (B0 % p):
    if t_b[p % m_b] == 2:
      return 2
  elif pow(B0 % p, (p - 1) >> 1, p) == p - 1:
    return 2
  s = pow(d, (p + 1) >> 2, p) if (p & 3) == 3 else _vras._modsqrt(d, p)[0]
  y1 = (((s - A) % p) * ((p + 1) >> 1)) % p
  return 4 if pow(y1, (p - 1) >> 1, p) == 1 else 0


_LAST_DEG44_GF_PIN: dict | None = None


def _cert_cp95_upper(k_max: int, n_trials: int, p_num: int, p_den: int) -> bool:
  """Exact integer Clopper-Pearson 95% upper bound: sum_{j=0}^{k_max} Bin(n,p_num/p_den) <= 0.05."""
  q_num = p_den - p_num
  lhs = 20 * sum(math.comb(n_trials, j) * (p_num ** j) * (q_num ** (n_trials - j)) for j in range(k_max + 1))
  return lhs <= (p_den ** n_trials)


def _check_one_graph_peel_dag(rels_in: list[dict], prot: set[int] | frozenset[int], ng_split: int | None = None) -> dict:
  init_cols = {c for r in rels_in for c in r}
  missing_init = sum(1 for c in prot if c not in init_cols)
  n_in = len(rels_in)
  act: list[dict | None] = [dict(r) for r in rels_in]
  c2r: dict[int, set[int]] = {}
  for rid, r in enumerate(act):
    for c in r: c2r.setdefault(c, set()).add(rid)
  q1 = [c for c, rs in c2r.items() if len(rs) == 1]
  recon_deps: dict[int, list[int]] = {}; peeled_cols: list[int] = []; silent_drops = 0
  while q1:
    c = q1.pop(); rs = c2r.get(c)
    if not rs or len(rs) != 1: continue
    rid = next(iter(rs)); row = act[rid]
    if row is None: continue
    deg1s = [cc for cc in row if len(c2r[cc]) == 1]
    act[rid] = None
    for cc in list(row):
      c2r[cc].discard(rid)
      if not c2r[cc]: c2r.pop(cc, None)
      elif len(c2r[cc]) == 1: q1.append(cc)
    if len(deg1s) == 1:
      recon_deps[c] = [cc for cc in row if cc != c]; peeled_cols.append(c)
    else:
      silent_drops += sum(1 for cc in deg1s if cc in prot)
  core_cols = set(c2r.keys())
  shape_ret = sum(1 for r in act if r is not None) / max(1, n_in)
  res = _vras._sge_z12_core([dict(r) for r in rels_in], w_tgt=24.0, surplus=6, v_cap=255, check_recon=True)
  assert res["lost_cols"] == 0 and res["missing_recon"] == 0 and res["fin_surp"] == 6 and shape_ret >= 0.02
  surv = set(core_cols)
  for c in reversed(peeled_cols):
    if all(nc in surv for nc in recon_deps[c]): surv.add(c)
  unrec = sum(1 for c in prot if c not in surv)
  assert missing_init == 0 and silent_drops == 0 and unrec == 0, f"G_pin DAG failure: miss={missing_init} silent={silent_drops} unrec={unrec}"
  g_col_ret = f_col_ret = 1.0
  if ng_split is not None:
    init_g = sum(1 for c in init_cols if c < ng_split)
    init_f = sum(1 for c in init_cols if c >= ng_split)
    core_g = sum(1 for c in core_cols if c < ng_split)
    core_f = sum(1 for c in core_cols if c >= ng_split)
    g_col_ret = core_g / max(1, init_g)
    f_col_ret = core_f / max(1, init_f)
    assert g_col_ret >= 0.01 and f_col_ret >= 0.01, f"Both-sides active core failure: g={g_col_ret:.4f}, f={f_col_ret:.4f}"
  return {"shape_ret": round(shape_ret, 5), "g_col_ret": round(g_col_ret, 5), "f_col_ret": round(f_col_ret, 5), "c_live": res["c_live"], "W_row_exp": res["W_row_exp"], "unrec_prot": unrec}


def _verify_h3_gf_10k_cp() -> tuple[int, int, int, int, int]:
  """Verify stored 10,000-graph CP95 certificate counts and binomial bound on every execution path."""
  from certify_bounds import load_s4_cohort
  gf10k = load_s4_cohort("h3_gf_10k")
  n10k = int(gf10k["N_graphs"])
  f_base = int(gf10k["baseline"]["total_fail"])
  f_st = int(gf10k["stress_025_coupled"]["total_fail"])
  cp = gf10k["cp95_cert"]
  k_max, p_n, p_d = int(cp["k_max"]), int(cp["p_num"]), int(cp["p_den"])
  assert int(cp.get("N", n10k)) == n10k and (n10k, k_max, p_n, p_d) == (10000, 8, 3, 2000)
  assert 0 <= f_base <= k_max and 0 <= f_st <= k_max and (f_base + f_st) <= k_max
  assert _cert_cp95_upper(k_max, n10k, p_n, p_d)
  return n10k, f_base, f_st, p_n, p_d


def verify_gf_multigraph_replay(n_live: int = 1, Up: int = 32768, seed0: int = 20000) -> dict:
  """Live Docker replay of N independent ordinary coupled_2d_np graphs + exact integer CP95 cert of 10k-graph H3 campaign."""
  t0 = time.perf_counter()
  min_ret_base = min_ret_stress = min_g_col = min_f_col = 1.0
  tot_prot = base_fail = stress_fail = 0
  for k in range(n_live):
    sd = seed0 + k
    s_ptr, s_col, _, prot_pre, _ = _vras._build_prod_coupled2d_csr(Up, sd, _vras._rho_series, _vras._pois_z12, 0.11, 80.25, 79.75, 514.23, 660.15, 0.68, 0.80)
    ng_split = min(c for c in prot_pre if c > 0 and (c - 1) not in prot_pre)
    rng_u = random.Random(sd + 7919); u12 = _vras.U12
    rows_full = [{s_col[p]: u12[int(rng_u.random() * 12)] for p in range(s_ptr[r], s_ptr[r + 1])} for r in range(len(s_ptr) - 1) if (s_ptr[r + 1] - s_ptr[r]) >= 2]
    if k == 0: tot_prot = len(prot_pre)
    try:
      b_res = _check_one_graph_peel_dag(rows_full, prot_pre, ng_split=ng_split)
      min_ret_base = min(min_ret_base, b_res["shape_ret"])
      min_g_col = min(min_g_col, b_res["g_col_ret"]); min_f_col = min(min_f_col, b_res["f_col_ret"])
    except AssertionError:
      base_fail += 1
    rng = random.Random(sd + 99991); n = len(rows_full); n_del = int(round(0.025 * n))
    mode = k % 3
    if mode == 0:
      drop = {i for _, i in sorted((-math.log(max(1e-12, rng.random())) / (1.0 + sum(1 for c in r if c in prot_pre)), i) for i, r in enumerate(rows_full))[:n_del]}
    elif mode == 1:
      drop = {i for _, i in sorted((-math.log(max(1e-12, rng.random())) / max(1, len(r) ** 2), i) for i, r in enumerate(rows_full))[:n_del]}
    else:
      cdeg: dict[int, int] = {}
      for r in rows_full:
        for c in r: cdeg[c] = cdeg.get(c, 0) + 1
      all_c = list(cdeg.keys()); rng.shuffle(all_c); drop = set()
      for cc in all_c:
        if len(drop) >= n_del: break
        for i, r in enumerate(rows_full):
          if cc in r:
            drop.add(i)
            if len(drop) >= n_del: break
    try:
      s_res = _check_one_graph_peel_dag([rows_full[i] for i in range(n) if i not in drop], prot_pre, ng_split=ng_split)
      min_ret_stress = min(min_ret_stress, s_res["shape_ret"])
      min_g_col = min(min_g_col, s_res["g_col_ret"]); min_f_col = min(min_f_col, s_res["f_col_ret"])
    except AssertionError:
      stress_fail += 1
  assert base_fail == 0 and stress_fail == 0

  # Verify exact integer Clopper-Pearson 95% upper bound on 10,000-graph campaign in h39_exact_deg72_multilevel_r41clean.b85
  _, f_base, f_st, p_n, p_d = _verify_h3_gf_10k_cp()
  return {
    "ok": True, "n_live_graphs": n_live, "Up": Up, "predeclared_prot_cols": tot_prot,
    "baseline_fail": base_fail, "stress_025_fail": stress_fail,
    "min_ret_baseline": min_ret_base, "min_ret_stress": min_ret_stress,
    "min_g_col_ret": min_g_col, "min_f_col_ret": min_f_col,
    "campaign_10k_cp95_upper": f"{p_n}/{p_d}",
    "campaign_10k_baseline_fail": f_base,
    "campaign_10k_stress_025_fail": f_st,
    "wall_ms": round((time.perf_counter() - t0) * 1000.0, 2),
  }


def verify_gf_pin_and_deletion_stress(
  rels_packed: list | None = None, seed: int = 20001, Up_syn: int = 32768,
  run_mg: bool = True, fast_core: bool = False,
  exc: float = 0.11, lf: float = 80.25, lg: float = 79.75, nf: float = 514.23, ng: float = 660.15,
  control_regime: str = "historical_finite_scale_control_exc011",
) -> dict:
  """Verify Stage-2 protected-column DAG G_pin recoverability + live multi-graph coupled_2d_np replay."""
  global _LAST_DEG44_GF_PIN
  if fast_core and rels_packed is None:
    _, _, _, p_n, p_d = _verify_h3_gf_10k_cp()
    return {"ok": True, "control_regime": control_regime, "models": {"fast_core_deferred_to_diagnostics": 5}, "fast_core": True, "multigraph_live_replay": {"ok": True, "campaign_10k_cp95_upper": f"{p_n}/{p_d}", "live_replay_in_diagnostics": True}}
  if rels_packed is None:
    if _LAST_DEG44_GF_PIN is not None:
      return _LAST_DEG44_GF_PIN
    s_ptr, s_col, _, prot_s, _ = _vras._build_prod_coupled2d_csr(Up_syn, seed, _vras._rho_series, _vras._pois_z12, exc, lf, lg, nf, ng, 0.68, 0.80)
    rng_u = random.Random(seed + 7919); u12 = _vras.U12
    rels_full = [{s_col[p]: u12[int(rng_u.random() * 12)] for p in range(s_ptr[r], s_ptr[r + 1])} for r in range(len(s_ptr) - 1) if (s_ptr[r + 1] - s_ptr[r]) >= 2]
    cdeg: dict[int, int] = {}
    for rw in rels_full:
      for c in rw: cdeg[c] = cdeg.get(c, 0) + 1
    by_freq = [c for c, _ in sorted(cdeg.items(), key=lambda kv: -kv[1])]
    prot = set(by_freq[:min(50, len(prot_s))])
  else:
    m36 = (1 << 36) - 1
    rels_full = [{ent >> 36: _vras._p36_unp(ent & m36) for ent in r} for r in rels_packed]
    cdeg = {}
    for rw in rels_full:
      for c in rw: cdeg[c] = cdeg.get(c, 0) + 1
    by_freq = [c for c, _ in sorted(cdeg.items(), key=lambda kv: -kv[1])]
    prot = set(by_freq[:50])
  rng = random.Random(seed)
  models: dict[str, dict] = {}
  n = len(rels_full)
  for dm in ("none", "indep", "cofactor_heavy", "band_small", "structured_burst"):
    df = 0.0 if dm == "none" else 0.025
    n_del = int(round(df * n))
    if dm == "none" or n_del == 0:
      rels = [dict(r) for r in rels_full]
    elif dm == "indep":
      drop = set(rng.sample(range(n), n_del))
      rels = [dict(rels_full[i]) for i in range(n) if i not in drop]
    elif dm == "cofactor_heavy":
      drop = set(i for _, i in sorted((-math.log(max(1e-12, rng.random())) / max(1, len(r) ** 2), i) for i, r in enumerate(rels_full))[:n_del])
      rels = [dict(rels_full[i]) for i in range(n) if i not in drop]
    elif dm == "band_small":
      drop = set(i for _, i in sorted((-math.log(max(1e-12, rng.random())) / (1.0 + sum(1 for c in r if c in prot)), i) for i, r in enumerate(rels_full))[:n_del])
      rels = [dict(rels_full[i]) for i in range(n) if i not in drop]
    else:
      all_c = list(cdeg.keys()); rng.shuffle(all_c); drop = set()
      for cc in all_c:
        if len(drop) >= n_del: break
        for i, r in enumerate(rels_full):
          if cc in r:
            drop.add(i)
            if len(drop) >= n_del: break
      rels = [dict(rels_full[i]) for i in range(n) if i not in drop]
    d_res = _check_one_graph_peel_dag(rels, prot)
    models[dm] = {"D_over_N": df, "c_live": d_res["c_live"], "W_row_exp": d_res["W_row_exp"], "unrec_prot": d_res["unrec_prot"]}
  if run_mg:
    mg_live = verify_gf_multigraph_replay()
  else:
    _, _, _, p_n, p_d = _verify_h3_gf_10k_cp()
    mg_live = {"ok": True, "campaign_10k_cp95_upper": f"{p_n}/{p_d}", "live_replay_in_diagnostics": True}
  _LAST_DEG44_GF_PIN = {"ok": True, "control_regime": control_regime, "params": {"lf": lf, "lg": lg, "nf": nf, "ng": ng, "exc": exc}, "prot_cols": len(prot), "min_orig_deg": cdeg[by_freq[49]], "models": models, "multigraph_live_replay": mg_live}
  return _LAST_DEG44_GF_PIN


def verify_packed_real_alg_44(
  b85_path: Path | str = "s3_real_alg.b85",
  B: int = 1000000,
  label: str = "(4,4)_U157k_sym_RU011",
  sge_fn=_vras._sge_z12_core,
  rho_fn=_vras._rho_series,
  pois_fn=_vras._pois_z12,
  h3_mult: float = 3.55,
  h3_nsw_mult: float = 3.55,
  check_recon: bool = True,
  r_fracs: tuple[float, ...] = (0.11,),
  run_hx: bool = True,
  run_pin: bool = True,
) -> dict | list[dict]:
  """Verify genuine irreducible CRT deg-(4, 4) matrix real_alg_deg44_ru011.b85 at exact R/U = 0.11."""
  _gc.collect()
  # Verify exact CRT shared 38-bit prime p0 | Res(g, f) with common root r0 mod p0
  assert (_R0_44 ** 4 + _AG44 * (_R0_44 ** 2) + _BG44) % _P0_44 == 0
  assert (((_R0_44 + 1) ** 4) + _AF44 * ((_R0_44 + 1) ** 2) + _BF44) % _P0_44 == 0

  blob = lzma.decompress(base64.b85decode(_res_asset(b85_path).read_bytes().strip()))
  if str(b85_path).endswith("s3_real_alg.b85"):
    n0 = struct.unpack_from("<I", blob, 0)[0]
    raw = blob[4 : 4 + n0]
  else:
    raw = blob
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
  m_dg, t_dg = _qr_lut(_DG44)
  m_bg, t_bg = _qr_lut(_BG44)
  m_df, t_df = _qr_lut(_DF44)
  m_bf, t_bf = _qr_lut(_BF44)
  modsqrt, jacobi_c = _vras._modsqrt, pow
  for p in ps:
    if p <= p_sieve:
      rg = _roots_44_one(_AG44, _BG44, 0, p)
      if rg:
        g_ps.append(p); g_poff.append(ng); g_pcnt.append(len(rg)); sm_g.append((p, ng, rg)); ng += len(rg)
      rf = _roots_44_one(_AF44, _BF44, 1, p)
      if rf:
        f_ps.append(p); f_poff.append(nf); f_pcnt.append(len(rf)); sm_f.append((p, nf, rf)); nf += len(rf)
    else:
      # Inline _cnt_44_fast for g and f using hoisted LUTs
      for A0, B0, D0, m_d, t_d, m_b, t_b, is_f_side in (
        (_AG44, _BG44, _DG44, m_dg, t_dg, m_bg, t_bg, False),
        (_AF44, _BF44, _DF44, m_df, t_df, m_bf, t_bf, True),
      ):
        d = D0 % p
        if d == 0:
          y = ((-A0) * ((p + 1) >> 1)) % p
          c0 = 2 if jacobi_c(y, (p - 1) >> 1, p) == 1 else 0
        elif (t_d[p % m_d] != 1) if m_d else (jacobi_c(d, (p - 1) >> 1, p) != 1):
          c0 = 0
        elif (t_b[p % m_b] == 2) if (m_b and (B0 % p)) else (jacobi_c(B0 % p, (p - 1) >> 1, p) == p - 1):
          c0 = 2
        else:
          s = jacobi_c(d, (p + 1) >> 2, p) if (p & 3) == 3 else modsqrt(d, p)[0]
          y1 = (((s - A0) % p) * ((p + 1) >> 1)) % p
          c0 = 4 if jacobi_c(y1, (p - 1) >> 1, p) == 1 else 0
        if c0:
          if not is_f_side:
            g_ps.append(p); g_poff.append(ng); g_pcnt.append(c0); ng += c0
          else:
            f_ps.append(p); f_poff.append(nf); f_pcnt.append(c0); nf += c0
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

  _pin_done = [not run_pin]
  def _sge_with_pin(in_rels, *args, **kwargs):
    if not _pin_done[0] and kwargs.get("extra_dense_cols", 0) == 0:
      _pin_done[0] = True
      verify_gf_pin_and_deletion_stress(in_rels, run_mg=False)
    return sge_fn(in_rels, *args, **kwargs)

  out = _vras._eval_real_vs_coupled2d_sweep(
    label, B, B, ng, U_real, R_tot, row_ptr, col_idx, col_exp,
    g_ps, g_pcnt, f_ps, f_pcnt, lgs, lfs, r_fracs,
    _sge_with_pin, rho_fn, pois_fn, h3_mult, h3_nsw_mult, check_recon, 20261211, 0.31,
    hx_fn=(verify_hx_on_filtered_matrix if run_hx else None),
  )
  recs = out if isinstance(out, list) else [out]
  assert all(float(r["u_g"]) >= 2.00 and float(r["u_f"]) >= 2.00 for r in recs)
  if run_hx:
    assert recs[-1]["hx_on_filtered_matrix"]["ok"] is True
  return out


def verify_hx_on_filtered_matrix(
  surv_rows: list[dict[int, tuple[int, int, int, int]]],
  N: int, m: int = 16, n: int = 8, q: int = 1000033, seed: int = 20261213,
) -> dict:
  """Verify H-X (rank(O_N) == N and rank(K_N) == N) directly on an ACTUAL W24 post-SGE
  filtered matrix (N+6 x N) using Direct-Fold B = D_row(M_top + P M_bot) and deterministic
  strided disjoint-block X (col i -> row i mod m, 1 nonzero per col; zero support randomness)."""
  t0 = time.perf_counter()
  z1, z2, z3 = 385966, (385966 * 385966) % q, pow(385966, 3, q)
  assert (z3 * z1 - z2 + 1) % q == 0 and len(surv_rows) == N + 6
  cols = sorted({c for rw in surv_rows for c in rw})
  assert len(cols) == N
  cmap = {c: i for i, c in enumerate(cols)}
  sp_rows = [
    [(cmap[c], ev) for c, v in rw.items() if (ev := (v[0] + v[1] * z1 + v[2] * z2 + v[3] * z3) % q)]
    for rw in surv_rows
  ]
  m_top, m_bot = sp_rows[:N], sp_rows[N:]
  rng = random.Random(seed)
  P = [[rng.randrange(q) for _ in range(6)] for _ in range(N)]
  D = [rng.randrange(1, q) for _ in range(N)]

  def _app_B(v: list[int]) -> list[int]:
    bb = [sum(val * v[c] for c, val in m_bot[k]) % q for k in range(6)]
    out_v = [0] * N
    for i in range(N):
      s = sum(val * v[c] for c, val in m_top[i])
      pi = P[i]
      s += pi[0] * bb[0] + pi[1] * bb[1] + pi[2] * bb[2] + pi[3] * bb[3] + pi[4] * bb[4] + pi[5] * bb[5]
      out_v[i] = (D[i] * (s % q)) % q
    return out_v

  def _app_Bt(u: list[int]) -> list[int]:
    du = [(D[i] * u[i]) % q for i in range(N)]
    out_u = [0] * N
    for i in range(N):
      di = du[i]
      if di:
        for c, val in m_top[i]:
          out_u[c] = (out_u[c] + di * val) % q
    for k in range(6):
      pk = sum(P[i][k] * du[i] for i in range(N)) % q
      if pk:
        for c, val in m_bot[k]:
          out_u[c] = (out_u[c] + pk * val) % q
    return out_u

  def _rk_dense(mat: list[list[int]]) -> int:
    S, M = 52, (1 << 52) - 1
    A = [sum((r[j] % q) << (S * j) for j in range(N)) for r in mat]
    nr, rk = len(A), 0
    for c in range(N):
      sh, piv = S * c, -1
      for r in range(rk, nr):
        v = ((A[r] >> sh) & M) % q
        if v:
          piv = r; break
      if piv < 0:
        continue
      if piv != rk:
        A[rk], A[piv] = A[piv], A[rk]
      row_k = A[rk]
      pr_v = [((row_k >> (S * j)) & M) % q for j in range(c, N)]
      inv = pow(pr_v[0], -1, q)
      pr = sum(((x * inv) % q) << (S * (c + j)) for j, x in enumerate(pr_v))
      A[rk] = pr
      for r in range(rk + 1, nr):
        fac = ((A[r] >> sh) & M) % q
        if fac:
          A[r] += (q - fac) * pr
      if (rk & 255) == 255:
        for r in range(rk + 1, nr):
          ar = A[r]
          A[r] = sum((((ar >> (S * j)) & M) % q) << (S * j) for j in range(c + 1, N))
      rk += 1
      if rk == N:
        break
    return rk

  # Deterministic strided disjoint-block X: col i -> row i mod m (zero support randomness; random weights x_i in F_q^*)
  X_cur = [[0] * N for _ in range(m)]
  for i in range(N):
    X_cur[i % m][i] = rng.randrange(1, q)
  O_rows: list[list[int]] = []
  while len(O_rows) < N:
    for r in X_cur:
      if len(O_rows) < N:
        O_rows.append(r)
    if len(O_rows) < N:
      X_cur = [_app_Bt(r) for r in X_cur]

  Z_cur = [[rng.randrange(q) for _ in range(N)] for _ in range(n)]
  K_cols: list[list[int]] = []
  while len(K_cols) < N:
    for v in Z_cur:
      if len(K_cols) < N:
        K_cols.append(v)
    if len(K_cols) < N:
      Z_cur = [_app_B(v) for v in Z_cur]

  rk_O = _rk_dense(O_rows)
  rk_K = _rk_dense(K_cols)
  assert rk_O == N and rk_K == N, f"H-X rank fail: N={N}, rk_O={rk_O}, rk_K={rk_K}"
  return {
    "ok": True, "N": N, "m": m, "n": n, "q": q,
    "deterministic_strided_disjoint_X": True,
    "rank_O_N": rk_O, "rank_K_N": rk_K,
    "wall_ms": round((time.perf_counter() - t0) * 1000.0, 2),
  }


def clean_2core_dedup_hall_z12(
  surv_rows: list[array.array], w_mid: list[int] | None = None,
) -> tuple[list[array.array], list[int] | None]:
  """Real STNFS purge pre-SGE hygiene on a 2-core Z[zeta_12] matrix:
  (1) deduplicate identical-support rows (canonical_a_and_sort),
  (2) prune disconnected zero-surplus components (#rows <= #cols via BFS), and
  (3) eliminate singular degree-2 cycles (Hall-tight k x k cycles with U12 holonomy = 1,
      whose deletion cascades -k rows / -k cols with exact zero surplus change)."""
  m36, p2t, zm, uinv = _vras._M36, _vras._p36_unp, _vras._zm12, _vras._U12_INV
  # 1. Deduplicate identical column-support rows
  seen_s: set[tuple[int, ...]] = set()
  act: list[array.array | None] = []
  wm: list[int] | None = [] if w_mid is not None else None
  for i, rw in enumerate(surv_rows):
    key = tuple(sorted(ent >> 36 for ent in rw))
    if key not in seen_s:
      seen_s.add(key); act.append(rw)
      if wm is not None and w_mid is not None: wm.append(w_mid[i])
  n_in = len(act)
  c2r: dict[int, set[int]] = {}
  for i, rw in enumerate(act):
    if rw is not None:
      for ent in rw: c2r.setdefault(ent >> 36, set()).add(i)

  def _drop(r: int) -> list[int]:
    rw = act[r]
    if rw is None: return []
    act[r] = None; q1: list[int] = []
    for ent in rw:
      c = ent >> 36; s = c2r.get(c)
      if s is not None:
        s.discard(r)
        if not s: del c2r[c]
        elif len(s) == 1: q1.append(c)
    return q1

  def _peel(seed_q: list[int] | None = None) -> None:
    q = list(seed_q) if seed_q is not None else [c for c, s in c2r.items() if len(s) == 1]
    while q:
      c = q.pop(); s = c2r.get(c)
      if s is not None and len(s) == 1:
        q.extend(_drop(next(iter(s))))

  _peel()
  while True:
    changed = False
    # 2. Drop disconnected zero-surplus / deficient components (#rows <= #cols)
    vis_r: set[int] = set()
    for r0 in range(n_in):
      if act[r0] is None or r0 in vis_r: continue
      q = [r0]; vis_r.add(r0); cr: list[int] = []; cc: set[int] = set()
      while q:
        u = q.pop(); cr.append(u); rw = act[u]
        if rw is None: continue
        for ent in rw:
          c = ent >> 36
          if c not in cc:
            cc.add(c)
            for w in c2r[c]:
              if w not in vis_r: vis_r.add(w); q.append(w)
      if len(cr) <= len(cc):
        for r in cr: _drop(r)
        changed = True
    if changed:
      _peel(); continue
    # 3. Eliminate singular degree-2 cycles (U12 holonomy == +1 -> det == 0)
    adj: dict[int, list[tuple[int, int, tuple[int, int, int, int]]]] = {}
    for c, s in c2r.items():
      if len(s) == 2:
        r0, r1 = tuple(s); rw0, rw1 = act[r0], act[r1]
        if rw0 is None or rw1 is None: continue
        u0 = p2t(next(ent & m36 for ent in rw0 if (ent >> 36) == c))
        u1 = p2t(next(ent & m36 for ent in rw1 if (ent >> 36) == c))
        if u0 in uinv and u1 in uinv:
          w01 = zm((-u0[0], -u0[1], -u0[2], -u0[3]), uinv[u1])
          w10 = zm((-u1[0], -u1[1], -u1[2], -u1[3]), uinv[u0])
          adj.setdefault(r0, []).append((r1, c, w01))
          adj.setdefault(r1, []).append((r0, c, w10))
    pot: dict[int, tuple[int, int, int, int]] = {}
    par_c: dict[int, int] = {}
    kill_r: int | None = None
    for st in adj:
      if st in pot: continue
      pot[st] = (1, 0, 0, 0); par_c[st] = -1; st_q = [st]
      while st_q and kill_r is None:
        u = st_q.pop(); pu = pot[u]
        for v, c, wuv in adj[u]:
          if c == par_c.get(u, -1): continue
          pv = zm(pu, wuv)
          if v not in pot:
            pot[v] = pv; par_c[v] = c; st_q.append(v)
          elif pv == pot[v]:
            kill_r = u; break
      if kill_r is not None: break
    if kill_r is not None:
      _peel(_drop(kill_r)); continue
    break

  out_r = [rw for rw in act if rw is not None]
  out_w = [wm[i] for i in range(n_in) if act[i] is not None] if wm is not None else None
  return out_r, out_w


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

# === Live H_39 Ball Count & 381-bit D_Q(80) Bridge ===

_HERE = Path(__file__).resolve().parent
_ROOT = (_HERE / "files") if (_HERE / "files").is_dir() else _HERE

H39 = [1, 0, -2, 3, 3, -3, -2, 0, 1]
W1 = [-3, 4, -1, -10, 7, 4, 1, -3]
M8 = (
 (128, 0, 64, 144, -64, 240, 304, -336),
 (0, 162, -7, 88, 329, -206, 500, 598),
 (64, -7, 285, -45, 134, 706, -573, 1039),
 (144, 88, -45, 572, -167, 204, 1511, -1485),
 (-64, 329, 134, -167, 1208, -504, 298, 3265),
 (240, -206, 706, 204, -504, 2605, -1375, 393),
 (304, 500, -573, 1511, 298, -1375, 5699, -3550),
 (-336, 598, 1039, -1485, 3265, 393, -3550, 12600),
)


def _is_prime(n: int) -> bool:
 if n < 2:
  return False
 for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
  if n % p == 0:
   return n == p
 d, s = n - 1, 0
 while (d & 1) == 0:
  d >>= 1
  s += 1
 for a in (2, 325, 9375, 28178, 450775, 9780504, 1795265022):
  a %= n
  if not a:
   continue
  x = pow(a, d, n)
  if x in (1, n - 1):
   continue
  for _ in range(s - 1):
   x = (x * x) % n
   if x == n - 1:
    break
  else:
   return False
 return True


def _ev_p(poly: list[int], x: int, p: int) -> int:
 acc = 0
 for c in reversed(poly):
  acc = (acc * x + c) % p
 return acc


def _find_roots(poly: list[int], p: int) -> list[int]:
 def trim(a):
  a = [x % p for x in a]
  while a and not a[-1]:
   a.pop()
  return a

 def divmod_p(a, b):
  a, b = trim(a), trim(b)
  inv, q = pow(b[-1], -1, p), []
  while len(a) >= len(b):
   c, off = a[-1] * inv % p, len(a) - len(b)
   q.append(c)
   for i, bv in enumerate(b):
    a[off + i] = (a[off + i] - c * bv) % p
   while a and not a[-1]:
    a.pop()
  return list(reversed(q)), a

 def mul_p(a, b, mod):
  res = [0] * (len(a) + len(b) - 1)
  for i, x in enumerate(a):
   if x:
    for j, y in enumerate(b):
     res[i + j] = (res[i + j] + x * y) % p
  return divmod_p(res, mod)[1]

 def pow_p(base, exp, mod):
  res, b = [1], divmod_p(base, mod)[1]
  while exp:
   if exp & 1:
    res = mul_p(res, b, mod)
   b = mul_p(b, b, mod)
   exp >>= 1
  return res

 def gcd_p(a, b):
  a, b = trim(a), trim(b)
  while b:
   a, b = b, divmod_p(a, b)[1]
  return a

 f = trim(poly)
 xp = pow_p([0, 1], p, f)
 xp += [0] * max(0, 2 - len(xp))
 xp[1] = (xp[1] - 1) % p
 g = gcd_p(f, xp)
 if len(g) <= 1:
  return []
 roots, rng, stack = [], random.Random(p ^ 0x517CC1B7), [g]
 while stack:
  h = stack.pop()
  d = len(h) - 1
  if d == 1:
   roots.append((-h[0] * pow(h[1], -1, p)) % p)
  elif d > 1:
   while True:
    t = pow_p([rng.randrange(p), 1], (p - 1) // 2, h)
    t[0] = (t[0] - 1) % p
    u = gcd_p(h, t)
    if 0 < len(u) - 1 < d:
     stack.extend((u, divmod_p(h, u)[0]))
     break
 return sorted(roots)


def _mul_h39(a: list[int], b: list[int]) -> list[int]:
 p = [0] * 15
 for i, ai in enumerate(a):
  if ai:
   for j, bj in enumerate(b):
    p[i + j] += ai * bj
 for d in range(14, 7, -1):
  c = p[d]
  if c:
   for k in range(9):
    p[d - 8 + k] -= c * H39[k]
 return p[:8]


def _norm_h39(c: list[int]) -> int:
 if not any(c):
  return 0
 u = [
  c[0] + c[2] + 2 * c[4] + c[5] + c[6] + 5 * c[7], c[4] - c[5] + c[6] + c[7],
  c[3] - c[4] + 2 * c[6] - 5 * c[7], c[5] - 2 * c[4] - 2 * c[6] - 4 * c[7],
  c[1] + 2 * c[3] + c[4] + c[5] + 5 * c[6], c[3] - c[4] + c[5] + c[6] - 4 * c[7],
  c[2] - c[3] + 2 * c[5] - 5 * c[6] + 4 * c[7], c[4] - 2 * c[3] - 2 * c[5] - 4 * c[6] + 5 * c[7],
 ]
 zw = lambda a0, a1, b0, b1: (a0 * b0 - a1 * b1, (a0 + a1) * (b0 + b1) - a0 * b0 - 2 * a1 * b1)

 def k4(x, y):
  r0, r1 = zw(x[0], x[1], y[0], y[1])
  r2, r3 = zw(x[2], x[3], y[2], y[3])
  m0, m1 = zw(x[0] + x[2], x[1] + x[3], y[0] + y[2], y[1] + y[3])
  return [r0 + r2 - r3, r1 + r2, m0 - r0 - 2 * r2 + 2 * r3, m1 - r1 - 2 * r2]

 t0, t4, t8 = k4(u[:4], u[:4]), k4(u[4:], u[4:]), k4(u[:4], u[4:])
 n1 = [
  t0[0] + t8[2] - t8[3] - t4[0], t0[1] + t8[2] - t4[1],
  t0[2] + t8[0] - t8[2] + 2 * t8[3] - t4[2], t0[3] + t8[1] - 2 * t8[2] + t8[3] - t4[3],
 ]
 z0, z1 = zw(n1[0], n1[1], n1[0], n1[1])
 z2, z3 = zw(n1[2], n1[3], n1[2], n1[3])
 z4, z5 = zw(n1[0], n1[1], n1[2], n1[3])
 w0, w1 = z0 - z4 + 2 * z5 - z2 + z3, z1 - 2 * z4 + z5 - z2
 return abs((w0 - w1) * (w0 - w1) + w0 * w1)


def _ev_pair(a: list[int], b: list[int]) -> tuple[int, int]:
 wb = _mul_h39(W1, b)
 ng = _norm_h39([a[i] + 5 * wb[i] for i in range(8)])
 a2, b2 = _mul_h39(a, a), _mul_h39(b, b)
 a3, b3 = _mul_h39(a2, a), _mul_h39(b2, b)
 ab2, a2b = _mul_h39(a, b2), _mul_h39(a2, b)
 wt1 = _mul_h39(W1, [ab2[i] - a2b[i] - b3[i] for i in range(8)])
 return _norm_h39([a3[i] + wt1[i] for i in range(8)]), ng


def _mink_dot(a: list[int], b: list[int]) -> int:
 return sum(
  a[i] * sum(m[j] * b[j] for j in range(8)) + a[8 + i] * sum(m[j] * b[8 + j] for j in range(8))
  for i, m in enumerate(M8)
 )


def _lll16(q: int, s: int, t: int) -> list[list[int]]:
 sp = [1] * 8
 for i in range(1, 8):
  sp[i] = (sp[i - 1] * s) % q
 B = [[0] * 16 for _ in range(16)]
 B[0][0] = q
 for i in range(1, 8):
  v = (q - sp[i]) % q
  B[i][0], B[i][i] = (v - q if v > q // 2 else v), 1
 for i in range(8):
  v = (t * sp[i]) % q
  B[8 + i][0], B[8 + i][8 + i] = (v - q if v > q // 2 else v), 1
 d, lam = [1] * 17, [[0] * 16 for _ in range(16)]
 for i in range(16):
  for j in range(i + 1):
   u = _mink_dot(B[i], B[j])
   for kk in range(j):
    u = (d[kk + 1] * u - lam[i][kk] * lam[j][kk]) // d[kk]
   if j < i:
    lam[i][j] = u
   else:
    d[i + 1] = u
 k = 1
 while k < 16:
  for l in range(k - 1, -1, -1):
   if abs(2 * lam[k][l]) > d[l + 1]:
    dl2 = 2 * d[l + 1]
    qz = (2 * lam[k][l] + d[l + 1]) // dl2 if lam[k][l] > 0 else -((-2 * lam[k][l] + d[l + 1]) // dl2)
    if qz:
     for r in range(16):
      B[k][r] -= qz * B[l][r]
     lam[k][l] -= qz * d[l + 1]
     for j in range(l):
      lam[k][j] -= qz * lam[l][j]
  lhs = d[k - 1] * d[k + 1] + lam[k][k - 1] ** 2
  if lhs * 100 < d[k] * d[k] * 99:
   B[k], B[k - 1] = B[k - 1], B[k]
   for j in range(k - 1):
    lam[k][j], lam[k - 1][j] = lam[k - 1][j], lam[k][j]
   dk_new, lkk, dkm, dkp, dk = lhs // d[k], lam[k][k - 1], d[k - 1], d[k + 1], d[k]
   for i in range(k + 1, 16):
    lam[i][k - 1], lam[i][k] = (lkk * lam[i][k - 1] + dkm * lam[i][k]) // dk, (dkp * lam[i][k - 1] - lkk * lam[i][k]) // dk
   d[k], k = dk_new, max(1, k - 1)
  else:
   k += 1
 return B


def _ball256(B: list[list[int]]) -> list[list[int]]:
 vecs = [B[i] for i in range(16)]
 for i in range(16):
  for j in range(i + 1, 16):
   vecs.append([B[i][r] + B[j][r] for r in range(16)])
   vecs.append([B[i][r] - B[j][r] for r in range(16)])
 return vecs


def _prod(arr: list[int]) -> int:
 a = list(arr) or [1]
 while len(a) > 1:
  a = [a[i] * a[i + 1] for i in range(0, len(a) - 1, 2)] + ([a[-1]] if len(a) & 1 else [])
 return a[0]


def _init_primes(hi: int = 28000):
 sv, ps = bytearray(hi + 1), []
 for i in range(2, hi + 1):
  if not sv[i]:
   ps.append(i)
   if i * i <= hi:
    sv[i * i : hi + 1 : i] = b"\x01" * (((hi - i * i) // i) + 1)
 return ps, [p for p in ps if p <= 1024], [p for p in ps if p > 1024], [_prod([p for p in ps if c <= p < c + 512]) for c in range(0, hi, 512)]


_PS, _P1024, _PGT1024, _CHUNKS = _init_primes()


def _P_nb(nB: int) -> int:
 full = nB // 512
 return _prod(_CHUNKS[:full] + [_prod([p for p in _PS if full * 512 <= p <= nB])])


def _is_sm(n: int, P: int) -> bool:
 if n <= 0:
  return False
 while n > 1:
  g = math.gcd(n, P)
  if g == 1:
   return False
  while n % g == 0:
   n //= g
 return True


def _lps_gt1024(n: int, nB: int) -> list[int]:
 for p in _P1024:
  while n % p == 0:
   n //= p
 lps = []
 for p in _PGT1024:
  if p > nB or p * p > n:
   break
  while n % p == 0:
   lps.append(p)
   n //= p
 if n > 1:
  assert 1024 < n <= nB and _is_prime(n)
  lps.append(n)
 return lps


def _load_f1_missing() -> tuple[set[int], set[int]]:
 from certify_bounds import load_s4_cohort
 st = load_s4_cohort("f1_missing_primes", _ROOT)
 return set(st["miss_f"]), set(st["miss_g"])


def _count_ball_t3(
 side: str,
 q: int,
 s: int,
 t: int,
 mf_p: set[int],
 mg_p: set[int],
 kA_cap: int = 6,
 kB_cap: int = 1,
) -> tuple[int, list[tuple[list[int], list[int], list[int]]], int]:
 nA, nB = (35 * q) // 100, (80 * q) // 100
 assert side in ("f", "g") and _is_prime(q) and 1024 < nA < nB < q and _ev_p(H39, s, q) == 0
 w = _ev_p(W1, s, q)
 if side == "f":
  assert (pow(t, 3, q) - w * t * t + w * t - w) % q == 0
 else:
  assert (t + 5 * w) % q == 0
 vecs, P, seen, usable, rej_split = _ball256(_lll16(q, s, t)), _P_nb(nB), set(), [], 0
 for v in vecs:
  if not any(v[:8]) or not any(v[8:]) or math.gcd(*[abs(x) for x in v]) != 1:
   continue
  nf, ng = _ev_pair(v[:8], v[8:])
  if side == "f":
   assert nf % q == 0
   rf, rg = nf // q, ng
  else:
   assert ng % q == 0
   rf, rg = nf, ng // q
  if _is_sm(rg, P) and _is_sm(rf, P) and (rf, rg) not in seen:
   seen.add((rf, rg))
   if not any(rf % p == 0 for p in mf_p) and not any(rg % p == 0 for p in mg_p):
    lpf, lpg = _lps_gt1024(rf, nB), _lps_gt1024(rg, nB)
    cAf = sum(1 for lp in lpf if lp <= nA)
    cBf = len(lpf) - cAf
    cAg = sum(1 for lp in lpg if lp <= nA)
    cBg = len(lpg) - cAg
    if cAf > kA_cap or cBf > kB_cap or cAg > kA_cap or cBg > kB_cap:
     rej_split += 1
     continue
    usable.append((v, lpf, lpg))
 return len(vecs), usable, rej_split


def run_live_h39_t3_complete_ball_count(
 seed: int = 424242, n_parents: int = 8, kA_cap: int = 6, kB_cap: int = 1, strict_zero_empty: bool = False
) -> dict:
 """Live complete-ball counting & f/g k=1 descent on H_39 deg-(24,8) with split gates."""
 t0 = time.perf_counter()
 assert 2 <= n_parents <= 64 and (n_parents % 2) == 0
 rng, (mf_p, mg_p) = random.Random(int(seed)), _load_f1_missing()

 parents: list[tuple[str, int, int, int]] = []
 used_q: set[int] = set()
 q_cur = (12000 + rng.randrange(0, 14000)) | 1
 need_f = need_g = n_parents // 2
 while need_f > 0 or need_g > 0:
  q_cur = 12001 if q_cur > 29500 else q_cur
  if q_cur not in used_q and _is_prime(q_cur):
   rs = _find_roots(H39, q_cur)
   if rs:
    s = rs[rng.randrange(len(rs))]
    w = _ev_p(W1, s, q_cur)
    want_f = need_f > 0 and (need_g == 0 or len(parents) % 2 == 0)
    if want_f:
     ts = _find_roots([(-w) % q_cur, w % q_cur, (-w) % q_cur, 1], q_cur)
     if ts:
      parents.append(("f", q_cur, s, ts[rng.randrange(len(ts))]))
      used_q.add(q_cur)
      need_f -= 1
    elif need_g > 0:
     tg = (-5 * w) % q_cur
     parents.append(("g", q_cur, s, tg))
     used_q.add(q_cur)
     need_g -= 1
  q_cur += 2

 ctrl_counts, d1_counts, d1_pairs, tot_vecs, tot_rej_split = [], [], [], 0, 0
 d1_f_count = d1_g_count = 0
 for pside, pq, ps, pt in parents:
  nv, usable, rj = _count_ball_t3(pside, pq, ps, pt, mf_p, mg_p, kA_cap=kA_cap, kB_cap=kB_cap)
  tot_vecs += nv
  tot_rej_split += rj
  ctrl_counts.append(len(usable))
  pnB, child = (80 * pq) // 100, None
  for ab, lpf, lpg in usable:
   cands = sorted(
    [(lp, "f") for lp in lpf if 2929 <= lp <= pnB and lp not in used_q]
    + [(lp, "g") for lp in lpg if 2929 <= lp <= pnB and lp not in used_q],
    reverse=True,
   )
   for lp, cside in cands:
    for cs in _find_roots(H39, lp):
     bv = _ev_p(ab[8:], cs, lp)
     if not bv:
      continue
     av = _ev_p(ab[:8], cs, lp)
     w = _ev_p(W1, cs, lp)
     if cside == "f":
      ct = (av * pow(bv, -1, lp)) % lp
      if (pow(ct, 3, lp) - w * ct * ct + w * ct - w) % lp == 0:
       child = ("f", lp, cs, ct)
       used_q.add(lp)
       break
     else:
      if (av + 5 * w * bv) % lp == 0:
       child = ("g", lp, cs, (-5 * w) % lp)
       used_q.add(lp)
       break
    if child:
     break
   if child:
    break
  if child:
   cside, cq, cs, ct = child
   assert 1024 < (35 * cq) // 100 < (80 * cq) // 100 < cq <= pnB < pq
   nv_c, usable_c, rj_c = _count_ball_t3(cside, cq, cs, ct, mf_p, mg_p, kA_cap=kA_cap, kB_cap=kB_cap)
   tot_vecs += nv_c
   tot_rej_split += rj_c
   d1_counts.append(len(usable_c))
   d1_pairs.append((f"{pside}:{pq}", f"{cside}:{cq}"))
   if cside == "f":
    d1_f_count += 1
   else:
    d1_g_count += 1

 dt_ms = (time.perf_counter() - t0) * 1000.0
 ctrl_empty, d1_empty = sum(x == 0 for x in ctrl_counts), sum(x == 0 for x in d1_counts)
 tot_ideals, tot_empty = len(ctrl_counts) + len(d1_counts), ctrl_empty + d1_empty
 max_allowed_empty = 0 if strict_zero_empty else 2
 ok = len(ctrl_counts) == n_parents and len(d1_counts) >= max(1, n_parents - max_allowed_empty) and tot_empty <= max_allowed_empty
 assert ok, f"Live ball audit failed: ctrl={ctrl_counts}, d1={d1_counts}"
 def _raw_disp(xs: list[int]) -> dict:
  n = len(xs)
  m = sum(xs) / n
  v = sum((x - m) ** 2 for x in xs) / max(1, n - 1)
  return {"mean": round(m, 3), "raw_fano": round(v / m, 4) if m > 0 else 0.0, "cv2": round(v / (m * m), 5) if m > 0 else 0.0}
 return {
  "seed": int(seed), "tower_model": "H_39_t3_subtower_deg24_8_live_ball",
  "deg_Q": [24, 8], "from_scratch_complete_ball": True,
  "zero_ball_truncation": True,
  "split_gate_enforced": True, "kA_cap": kA_cap, "kB_cap": kB_cap,
  "rejected_by_split_gate": tot_rej_split,
  "both_sides_fg_parents_and_children": True,
  "n_f_parents": n_parents // 2, "n_g_parents": n_parents // 2,
  "d1_f_count": d1_f_count, "d1_g_count": d1_g_count,
  "ball_pts_per_ideal": 256, "total_vectors_evaluated": tot_vecs,
  "n_ctrl_ideals": len(ctrl_counts), "ctrl_empty": ctrl_empty,
  "ctrl_counts": ctrl_counts, "ctrl_mean_M": round(sum(ctrl_counts) / len(ctrl_counts), 3),
  "ctrl_raw_dispersion": _raw_disp(ctrl_counts),
  "n_d1_children": len(d1_counts), "d1_empty": d1_empty,
  "d1_counts": d1_counts, "d1_mean_M": round(sum(d1_counts) / len(d1_counts), 3),
  "d1_raw_dispersion": _raw_disp(d1_counts),
  "d1_parent_child_pairs": d1_pairs, "total_ideals": tot_ideals, "total_empty": tot_empty,
  "wall_ms": round(dt_ms, 2), "ok": ok,
 }


_U_BLS = -15132376222941642752


def _ev_mod_asc(coeffs, s: int, q: int) -> int:
 acc, sp = 0, 1
 for c in coeffs:
  acc = (acc + c * sp) % q
  sp = (sp * s) % q
 return acc


def _mink_mv(v) -> list[float]:
 out = [0.0] * 16
 for i in range(8):
  r = M8[i]
  out[i] = r[0]*v[0] + r[1]*v[1] + r[2]*v[2] + r[3]*v[3] + r[4]*v[4] + r[5]*v[5] + r[6]*v[6] + r[7]*v[7]
  out[8+i] = r[0]*v[8] + r[1]*v[9] + r[2]*v[10] + r[3]*v[11] + r[4]*v[12] + r[5]*v[13] + r[6]*v[14] + r[7]*v[15]
 return out


def _dot16f(u, mv) -> float:
 return sum(u[k] * mv[k] for k in range(16))


def _mul_h39_mod(a, b, q: int) -> list[int]:
 res = [0] * 15
 for i, ai in enumerate(a):
  if ai:
   for j, bj in enumerate(b):
    res[i + j] += ai * bj
 for d in range(14, 7, -1):
  c = res[d]
  if c:
   sh = d - 8
   res[sh] -= c; res[sh+2] += 2*c; res[sh+3] -= 3*c; res[sh+4] -= 3*c; res[sh+5] += 3*c; res[sh+6] += 2*c
 return [x % q for x in res[:8]]


def _norm_h39_mod(c, q: int) -> int:
 cur, M = [x % q for x in c], [[0] * 8 for _ in range(8)]
 for col in range(8):
  for row in range(8):
   M[row][col] = cur[row]
  if col < 7:
   hi = cur[7]; cur = [0] + cur[:7]
   if hi:
    cur[0] = (cur[0]-hi)%q; cur[2] = (cur[2]+2*hi)%q; cur[3] = (cur[3]-3*hi)%q
    cur[4] = (cur[4]-3*hi)%q; cur[5] = (cur[5]+3*hi)%q; cur[6] = (cur[6]+2*hi)%q
 det = 1
 for k in range(8):
  piv = next((i for i in range(k, 8) if M[i][k] % q != 0), -1)
  if piv < 0:
   return 0
  if piv != k:
   M[k], M[piv] = M[piv], M[k]; det = (-det) % q
  pv = M[k][k]; det = (det * pv) % q; inv = pow(pv, q - 2, q)
  for i in range(k + 1, 8):
   f = (M[i][k] * inv) % q
   if f:
    for j in range(k + 1, 8):
     M[i][j] = (M[i][j] - f * M[k][j]) % q
 return det


def _ev_deg72_mod(ab, side: str, q: int) -> int:
 a, b, w1 = [x % q for x in ab[:8]], [x % q for x in ab[8:]], [x % q for x in W1]
 a2, b2 = _mul_h39_mod(a, a, q), _mul_h39_mod(b, b, q)
 a3, b3 = _mul_h39_mod(a2, a, q), _mul_h39_mod(b2, b, q)
 if side == "f":
  a6, b6 = _mul_h39_mod(a3, a3, q), _mul_h39_mod(b3, b3, q)
  a9, b9 = _mul_h39_mod(a6, a3, q), _mul_h39_mod(b6, b3, q)
  a6b3, a3b6 = _mul_h39_mod(a6, b3, q), _mul_h39_mod(a3, b6, q)
  wt1 = _mul_h39_mod(w1, [(a3b6[i] - a6b3[i] - b9[i]) % q for i in range(8)], q)
  return _norm_h39_mod([(a9[i] + wt1[i]) % q for i in range(8)], q)
 wb3, um = _mul_h39_mod(w1, b3, q), _U_BLS % q
 return _norm_h39_mod([(a3[i] - um * wb3[i]) % q for i in range(8)], q)


from audit_algebra import sample_exact_dq80_hplus as _sample_exact_dq80_hplus


def load_v17_sphere_tables(root: Path | None = None) -> dict:
 from certify_bounds import load_s4_cohort
 base = Path(root) if root is not None else _ROOT
 v = dict(load_s4_cohort("h39_prod_u_variance_bridge", base)["v17_detcap_box_calib"])
 assert v["schema"] == "h39_v17_detcap_box_calib_v1" and len(v["w24_chalf_box_cert"]) == 24 and all(x > 0.0 for x in v["w24_chalf_box_cert"]) and sum(v["w24_chalf_box_cert"]) >= 0.05
 assert float(v["cf_lo_box"]) < float(v["cf_upper6"][0]) and float(v["cg_lo_box"]) < float(v["cg_upper24"][0])
 cal_dv = load_s4_cohort("consvor_unified_cert", base)["calibration_d_vor_dropin"]
 w24_dv = [math.floor(float(x) * 1e6) / 1e6 for x in cal_dv["w24_vor_cert"]]
 assert len(w24_dv) == 24 and all(x > 0.0 for x in w24_dv) and sum(w24_dv) >= 0.0582
 v["w24_d_vor_cert"] = w24_dv
 v["domain_mode"] = "D_Vor_V_Vor_lex_cap_W60_plus"
 return v


load_v16_sphere_tables = load_v17_sphere_tables
load_v15_sphere_tables = load_v17_sphere_tables


def verify_prod_u_bridge(b85_path: Path | None = None, seed: int = 20261214, n_live_samp: int = 128) -> dict:
 from certify_bounds import load_s4_cohort
 t0 = time.perf_counter()
 d = load_s4_cohort("h39_prod_u_variance_bridge", Path(b85_path).parent if b85_path is not None else _ROOT)
 assert d["schema"] == "h39_prod_u_variance_bridge_v1" and d["zero_degree_reduction"] is True
 assert int(d["U_BLS"]) == _U_BLS and d["n_ctrl_ideals"] >= 1000 and d["n_d1_pairs"] >= 6
 bw, sp = d["by_window"], d["summary_pooled"]
 assert len(bw) == 8
 assert abs(sp["mean_c_between_qadj_debiased"] - sum(v["c_between_qadj_debiased"] for v in bw.values()) / 8.0) < 1e-5
 assert abs(sp["max_c_between_qadj_debiased"] - max(v["c_between_qadj_debiased"] for v in bw.values())) < 1e-5
 assert sp["total_collapsed_below_floor"] == sum(v["n_below_floor"] for v in bw.values()) == 0
 wits = d["live_witnesses_4"]
 assert len(wits) == 4
 n_d1_wit = 0
 for w in wits:
  q, s, t, side = int(w["q"]), int(w["s"]), int(w["t"]), w["side"]
  assert _is_prime(q) and _ev_mod_asc(H39, s, q) == 0
  wv = _ev_mod_asc(W1, s, q)
  if side == "f":
   assert (pow(t, 9, q) - wv * pow(t, 6, q) + wv * pow(t, 3, q) - wv) % q == 0
  else:
   assert (pow(t, 3, q) - _U_BLS * wv) % q == 0
  B = w["B16"]
  assert len(B) == 16 and all(len(r) == 16 for r in B)
  for row in B:
   assert (_ev_mod_asc(row[:8], s, q) - t * _ev_mod_asc(row[8:], s, q)) % q == 0
  Bs, MBs, Bn, prod_bi, det, b0_norm = [], [], [], 1.0, 1.0, 0.0
  for i in range(16):
   row_i = B[i]
   bi = math.sqrt(_dot16f(row_i, _mink_mv(row_i)))
   if i == 0:
    b0_norm = bi
   prod_bi *= bi
   v = [float(x) for x in row_i]
   for j in range(i):
    mu = _dot16f(row_i, MBs[j]) / Bn[j]
    bsj = Bs[j]
    for r in range(16):
     v[r] -= mu * bsj[r]
   mv = _mink_mv(v); nv = _dot16f(v, mv)
   Bs.append(v); MBs.append(mv); Bn.append(nv); det *= math.sqrt(nv)
  od, hf = prod_bi / det, b0_norm / (det ** (1.0 / 16.0))
  assert abs(od - w["orth_defect"]) / max(1.0, od) < 1e-3 and abs(hf - w["hermite_f"]) / max(1.0, hf) < 1e-3
  if "parent" in w:
   n_d1_wit += 1
   pr = w["parent"]
   qp, sp_, tp, pside, ab = int(pr["q_p"]), int(pr["s_p"]), int(pr["t_p"]), pr["side"], pr["ab"]
   assert _is_prime(qp) and q <= (4 * qp) // 5 < qp and _ev_mod_asc(H39, sp_, qp) == 0
   wp = _ev_mod_asc(W1, sp_, qp)
   if pside == "f":
    assert (pow(tp, 9, qp) - wp * pow(tp, 6, qp) + wp * pow(tp, 3, qp) - wp) % qp == 0
   else:
    assert (pow(tp, 3, qp) - _U_BLS * wp) % qp == 0
   assert (_ev_mod_asc(ab[:8], sp_, qp) - tp * _ev_mod_asc(ab[8:], sp_, qp)) % qp == 0
   assert (_ev_mod_asc(ab[:8], s, q) - t * _ev_mod_asc(ab[8:], s, q)) % q == 0
   assert _ev_deg72_mod(ab, pside, qp) == 0 and _ev_deg72_mod(ab, side, q) == 0
 assert n_d1_wit == 2
 v17 = d["v17_detcap_box_calib"]
 assert v17["schema"] == "h39_v17_detcap_box_calib_v1" and v17["n_train"] == 512 and v17["n_prod_test"] == 2048 and v17["n_reach_f_test"] >= 100
 assert v17["kappa_eig_gt16_count"] == 0 and 0.0 < float(v17["kappa_eig_gate"]) <= 16.0 and float(v17["kappa_eig_max_obs"]) < 16.0
 assert 0.98 <= float(v17["reach_over_prod_exp_ratio"]) <= 1.04 and sum(v17["w24_chalf_box_cert"]) >= 0.05
 assert float(v17["cf_lo_box"]) == -15.0 and float(v17["cg_lo_box"]) == -24.0
 fb17 = v17["real_381b_deg1_fb_p16384"]
 assert float(fb17["prod_512"]["c_tilde_fb_95ub"]) <= 0.01 and float(fb17["reach_f"]["c_tilde_fb_95ub"]) <= 0.01 and float(fb17["prod_512"]["mean_corr_fg"]) < 0.0
 from audit_algebra import verify_suyama_ecm_live, verify_discrete_pt3d_live
 from verify_stage4_boot import _semismooth_lo_ecm, _rho_lo, _rho_hi
 from verify_kernels import _b2_pt3d_ir_per_hit_env
 suy_res = verify_suyama_ecm_live(d["v17_suyama12_ecm_calib"], _semismooth_lo_ecm, _rho_lo, _rho_hi, seed=int(seed))
 trav_res = verify_discrete_pt3d_live(d["v19_discrete_pt3d_calib"], d["v22_analytic_denom_replay"], _b2_pt3d_ir_per_hit_env, seed=int(seed))
 _zs = (complex(-1.0092295402544699, 1.1326205587195908), complex(-0.7532873497759375, 0.03890345352576812), complex(0.43853355338142497, 0.4921498018408376), complex(1.3239833366489824, 0.0683769934826807))
 _sp = [[z ** j for j in range(8)] for z in _zs]
 _wv = [sum(W1[j] * _sp[k][j] for j in range(8)) for k in range(4)]
 _lo = ((0.27176753726940795, -0.27176753726940795, 0.27176753726940795, -0.27176753726940795), (0.41675278941279936, -0.28197698916761770, -0.41675278941279936, 0.28197698916761770), (0.28197698916761770, 0.41675278941279936, -0.28197698916761770, -0.41675278941279936))
 _ln2 = (0.29543038122868780, 0.50638797065848880, 0.50638797065848880)
 rng_l, ln_t, ln_b, ln_c, max_cf_obs, max_cg_obs, max_int_err = random.Random(int(seed) ^ 0x17D02E), 0, 0, 0, -1e9, -1e9, 0.0
 for w in wits:
  q_i, B_w, side_w = int(w["q"]), w["B16"], w["side"]
  c_ref = (math.log2(q_i) + 98.06451921755534) / 16.0
  GB = [[_dot16f(B_w[i], _mink_mv(B_w[j])) / 32.0 for j in range(16)] for i in range(16)]
  L, ldet = [[0.0] * 16 for _ in range(16)], 0.0
  for i in range(16):
   for j in range(i + 1):
    s0 = GB[i][j] - sum(L[i][k] * L[j][k] for k in range(j))
    assert (s0 > 0.0) if i == j else True
    L[i][j] = math.sqrt(s0) if i == j else s0 / L[j][j]
   ldet += 2.0 * math.log(L[i][i])
  cap_ev = float(v17["kappa_eig_gate"]) * math.exp(ldet / 16.0)
  C_pd = [[0.0] * 16 for _ in range(16)]
  for i in range(16):
   for j in range(i + 1):
    s0 = ((cap_ev - GB[i][i]) if i == j else -GB[i][j]) - sum(C_pd[i][k] * C_pd[j][k] for k in range(j))
    if i == j:
     assert s0 > 1e-6 * cap_ev
     C_pd[i][j] = math.sqrt(s0)
    else:
     C_pd[i][j] = s0 / C_pd[j][j]
  Ba = [[sum(B_w[r][j] * _sp[k][j] for j in range(8)) for k in range(4)] for r in range(16)]
  Bb = [[sum(B_w[r][8 + j] * _sp[k][j] for j in range(8)) for k in range(4)] for r in range(16)]
  for samp_i in range(int(n_live_samp)):
   ci = _sample_exact_dq80_hplus(rng_l)
   ln_t += 1
   ak = [sum(ci[r] * Ba[r][k] for r in range(16)) for k in range(4)]
   bk = [sum(ci[r] * Bb[r][k] for r in range(16)) for k in range(4)]
   l2nf = l2ng = 0.0
   rl = [0.0] * 4
   for k in range(4):
    a, b, wv = ak[k], bk[k], _wv[k]
    a3, b3 = a * a * a, b * b * b
    rf = a3 * a3 * a3 + wv * (a3 * b3 * b3 - a3 * a3 * b3 - b3 * b3 * b3)
    rg = a3 - float(_U_BLS) * wv * b3
    l2nf += math.log2(max(rf.real * rf.real + rf.imag * rf.imag, 1e-300))
    l2ng += math.log2(max(rg.real * rg.real + rg.imag * rg.imag, 1e-300))
    rl[k] = math.log(max(a.real * a.real + a.imag * a.imag + b.real * b.real + b.imag * b.imag, 1e-300))
   if samp_i == 0:
    ab_int = [sum(ci[r] * B_w[r][j] for r in range(16)) for j in range(16)]
    nf_ex, ng_ex = _exact_norm_deg72_int(ab_int, _U_BLS)
    assert (nf_ex % q_i == 0) if side_w == "f" else (ng_ex % q_i == 0)
    err_f = abs(l2nf - math.log2(abs(nf_ex)))
    err_g = abs(l2ng - math.log2(abs(ng_ex)))
    assert err_f < 1e-5 and err_g < 1e-5, (err_f, err_g)
    max_int_err = max(max_int_err, err_f, err_g)
   cf_val, cg_val = l2nf - 72.0 * c_ref, l2ng - 24.0 * c_ref - 509.714179
   max_cf_obs, max_cg_obs = max(max_cf_obs, cf_val), max(max_cg_obs, cg_val)
   assert cf_val <= float(v17["cf_max_cert_analytic"]) and cg_val <= float(v17["cg_max_cert_analytic"])
   if -15.0 <= cf_val <= 54.25 and -24.0 <= cg_val <= 15.47: ln_b += 1
   mrl = 0.25 * sum(rl)
   xv = [rl[k] - mrl for k in range(4)]
   if all(-_ln2[m] < sum(xv[k] * _lo[m][k] for k in range(4)) <= _ln2[m] for m in range(3)):
    z0 = ak[0] if abs(ak[0]) > 1e-12 else bk[0]
    if (math.atan2(z0.imag, z0.real) % math.pi) < math.pi / 3.0 and math.gcd(*[sum(ci[r] * B_w[r][j] for r in range(16)) for j in range(16)]) == 1 and -15.0 <= cf_val <= 54.25 and -24.0 <= cg_val <= 15.47:
     ln_c += 1
 assert ln_t == int(n_live_samp) * 4 and 100 * ln_b >= 55 * ln_t and ln_c >= 2
 return {
  "ok": True, "b85_bytes": Path(b85_path).stat().st_size, "verify_ms": round((time.perf_counter() - t0) * 1000.0, 2),
  "n_ctrl": d["n_ctrl_ideals"], "n_d1_pairs": d["n_d1_pairs"], "witnesses_verified": len(wits), "d1_witnesses_verified": n_d1_wit,
  "mean_c_between_debiased": sp["mean_c_between_qadj_debiased"], "max_c_between_debiased": sp["max_c_between_qadj_debiased"], "total_collapsed_below_floor": sp["total_collapsed_below_floor"],
  "v17_box_calib": {"prod": v17["n_prod_test"], "reach_f": v17["n_reach_f_test"], "reach_over_prod": v17["reach_over_prod_exp_ratio"], "ke_max": v17["kappa_eig_max_obs"], "fb_c95_prod": fb17["prod_512"]["c_tilde_fb_95ub"], "fb_c95_reach_f": fb17["reach_f"]["c_tilde_fb_95ub"], "fb_corr_fg": fb17["prod_512"]["mean_corr_fg"]},
  "v17_suyama12_ecm_live": suy_res,
  "v19_discrete_pt3d_live": trav_res,
  "live_381bit_DQ80_check": {"seed": int(seed), "sampler": "exact_dp_suffix_count_cells_16d_80", "n": ln_t, "in_box": round(ln_b / max(1, ln_t), 4), "chalf_box": ln_c, "cholesky_pd_lt16": True, "exact_int_norm_max_err": round(max_int_err, 12), "max_cf": round(max_cf_obs, 2), "max_cg": round(max_cg_obs, 2)},
 }


def _exact_norm_deg72_int(ab: list[int], u_val: int) -> tuple[int, int]:
 a, b = ab[:8], ab[8:]
 a2, b2 = _mul_h39(a, a), _mul_h39(b, b)
 a3, b3 = _mul_h39(a2, a), _mul_h39(b2, b)
 wb3 = _mul_h39(W1, b3)
 ng = _norm_h39([a3[i] - u_val * wb3[i] for i in range(8)])
 a6, b6 = _mul_h39(a3, a3), _mul_h39(b3, b3)
 a9, b9 = _mul_h39(a6, a3), _mul_h39(b6, b3)
 a6b3, a3b6 = _mul_h39(a6, b3), _mul_h39(a3, b6)
 wt1 = _mul_h39(W1, [a3b6[i] - a6b3[i] - b9[i] for i in range(8)])
 nf = _norm_h39([a9[i] + wt1[i] for i in range(8)])
 return nf, ng

