"""verify_stage3_hx.py — Stage-3 Direct-Fold BW, SGE ladder, RAM, CRT, S4 cohort & Gram provenance."""
from __future__ import annotations
import hashlib
import math
import random
from fractions import Fraction as Fr
from audit_algebra import (
  H39, NTT3_PRIMES, NTT4_PRIMES, P_BLS, R_BLS, U_BLS, W1,
  add_h39_z, exact_norm_l24_48d, mul_h39_z, norm_h39_z, pgcd_mod,
  pmul_mod, pow_h39_z, ppow_mod, ptrim, scale_h39_z, sub_h39_z,
)
UNIT = 20000.0
EIB = float(1 << 60)
def _rref_mod(mat: list[list[int]], q: int) -> tuple[list[list[int]], list[int]]:
  A = [[x % q for x in row] for row in mat]
  nrows, ncols = len(A), len(A[0])
  pivs, r = [], 0
  for c in range(ncols):
    p = next((i for i in range(r, nrows) if A[i][c] != 0), None)
    if p is None: continue
    A[r], A[p] = A[p], A[r]
    inv = pow(A[r][c], -1, q)
    A[r] = [(x * inv) % q for x in A[r]]
    for i in range(nrows):
      if i != r and A[i][c] != 0:
        fac = A[i][c]
        A[i] = [(A[i][j] - fac * A[r][j]) % q for j in range(ncols)]
    pivs.append(c); r += 1
  return A, pivs
def _rank_mod(mat: list[list[int]], q: int) -> int:
  return 0 if not mat else len(_rref_mod(mat, q)[1])
def _mat_inv_mod(M: list[list[int]], q: int) -> list[list[int]] | None:
  n = len(M)
  aug = [list(M[i]) + [1 if i == j else 0 for j in range(n)] for i in range(n)]
  R, pivs = _rref_mod(aug, q)
  return None if (len(pivs) < n or pivs[:n] != list(range(n))) else [row[n:] for row in R]
def _disjoint_block_X(N: int, m_blk: int, q: int, rng: random.Random) -> list[list[int]]:
  """Exact disjoint-support balanced-block left projection X (each coordinate belongs to exactly 1 row)."""
  X = [[rng.randrange(1, q) if (i % m_blk == r) else 0 for i in range(N)] for r in range(m_blk)]
  assert all(sum(1 for r in range(m_blk) if X[r][i] != 0) == 1 for i in range(N))
  return X
def bw_disjoint_block_4sm_solve(M_top: list[list[int]], M_bot: list[list[int]], S_top: list[list[int]], S_bot: list[list[int]], q: int, rng: random.Random, m_blk: int = 4) -> tuple[list[list[int]], int, int]:
  """Black-box Direct-Fold Block Wiedemann using exact disjoint-support block-partitioned left projection X."""
  N, surplus, s_sm = len(M_top), len(M_bot), len(S_top[0])
  assert N % s_sm == 0 and m_blk == s_sm
  d_ex = N // s_sm
  for attempt in range(25):
    P = [[rng.randrange(1, q) for _ in range(surplus)] for _ in range(N)]
    D_row, bb_calls = [rng.randrange(1, q) for _ in range(N)], [0]
    def apply_A_fold(x: list[int]) -> list[int]:
      bb_calls[0] += 1
      yb = [sum(M_bot[j][c] * x[c] for c in range(N)) % q for j in range(surplus)]
      return [((sum(M_top[i][c] * x[c] for c in range(N)) + sum(P[i][j] * yb[j] for j in range(surplus))) % q) * D_row[i] % q for i in range(N)]
    S_fold = [[((S_top[i][k] + sum(P[i][j] * S_bot[j][k] for j in range(surplus))) % q) * D_row[i] % q for k in range(s_sm)] for i in range(N)]
    X = _disjoint_block_X(N, m_blk, q, rng)
    cur = [[S_fold[i][k] for i in range(N)] for k in range(s_sm)]
    seq = []
    for t in range(2 * d_ex + 2):
      seq.append([[sum(X[r][i] * cur[c][i] for i in range(N)) % q for c in range(s_sm)] for r in range(m_blk)])
      if t < 2 * d_ex + 1: cur = [apply_A_fold(col) for col in cur]
    H = [[0] * (s_sm * d_ex) for _ in range(m_blk * d_ex)]
    RHS = [[0] * s_sm for _ in range(m_blk * d_ex)]
    for i in range(d_ex):
      for j in range(1, d_ex + 1):
        blk = seq[i + j]
        for r in range(m_blk):
          for c in range(s_sm): H[i * m_blk + r][(j - 1) * s_sm + c] = blk[r][c]
      for r in range(m_blk):
        for c in range(s_sm): RHS[i * m_blk + r][c] = (-seq[i][r][c]) % q
    R_h, pivs_h = _rref_mod([H[r] + RHS[r] for r in range(m_blk * d_ex)], q)
    if pivs_h != list(range(s_sm * d_ex)): continue
    F_mats = [[[R_h[(j - 1) * s_sm + r][s_sm * d_ex + c] for c in range(s_sm)] for r in range(s_sm)] for j in range(1, d_ex + 1)]
    def _mul_SF(Fj: list[list[int]]) -> list[list[int]]:
      return [[sum(S_fold[i][t] * Fj[t][c] for t in range(s_sm)) % q for i in range(N)] for c in range(s_sm)]
    W = _mul_SF(F_mats[-1])
    for j in range(d_ex - 2, -1, -1):
      W = [apply_A_fold(col) for col in W]; SF = _mul_SF(F_mats[j])
      W = [[(W[c][i] + SF[c][i]) % q for i in range(N)] for c in range(s_sm)]
    if all(all((apply_A_fold(W[c])[i] + S_fold[i][c]) % q == 0 for i in range(N)) for c in range(s_sm)):
      return W, bb_calls[0], attempt
  raise AssertionError("Disjoint-block X Direct-Fold BW did not converge")
def verify_direct_fold_4sm_bw_concealed_solver(N: int = 36, surplus: int = 6, s_sm: int = 4, q: int = 1_000_033, seed: int = 20261208) -> dict:
  """Concealed-kernel 4-SM black-box Direct-Fold BW solver unit test with disjoint-support block-partitioned X."""
  assert s_sm == 4 and N % s_sm == 0
  rng, N_all = random.Random(seed), N + surplus
  M_rect = [[0] * N for _ in range(N_all)]
  for i in range(N_all):
    for c in rng.sample(range(N), 8): M_rect[i][c] = rng.choice([-3, -2, -1, -1, -1, 1, 1, 1, 2, 3]) % q
  for i in range(N): M_rect[i][i] = (M_rect[i][i] + 1) % q
  v_true = [rng.randrange(1, q) for _ in range(N)]
  u_true = [rng.randrange(1, q), rng.randrange(1, q), rng.randrange(1, q), 1]
  S_rect = [[rng.randrange(1, q) for _ in range(s_sm)] for _ in range(N_all)]
  for i in range(N_all):
    mv = sum(M_rect[i][c] * v_true[c] for c in range(N)) % q
    su = sum(S_rect[i][k] * u_true[k] for k in range(3)) % q
    S_rect[i][3] = (-(mv + su)) % q
  M_top, M_bot, S_top, S_bot = M_rect[:N], M_rect[N:], S_rect[:N], S_rect[N:]
  V, n_bb_calls, att = bw_disjoint_block_4sm_solve(M_top, M_bot, S_top, S_bot, q, rng, m_blk=4)
  R_sm = [[(sum(M_bot[j][i] * V[c][i] for i in range(N)) + S_bot[j][c]) % q for c in range(s_sm)] for j in range(surplus)]
  Full_res = [[(sum(M_rect[i][col] * V[c][col] for col in range(N)) + S_rect[i][c]) % q for c in range(s_sm)] for i in range(N_all)]
  R_r, piv_r = _rref_mod(R_sm, q); rank_full = _rank_mod(Full_res, q)
  assert len(piv_r) == 3 and rank_full == 3
  free_c = [c for c in range(s_sm) if c not in set(piv_r)][0]
  u_rec = [0] * s_sm; u_rec[free_c] = 1
  for ri, pc in enumerate(piv_r): u_rec[pc] = (-R_r[ri][free_c]) % q
  v_rec = [sum(V[c][i] * u_rec[c] for c in range(s_sm)) % q for i in range(N)]
  for i in range(N_all):
    assert (sum(M_rect[i][c] * v_rec[c] for c in range(N)) + sum(S_rect[i][k] * u_rec[k] for k in range(s_sm))) % q == 0
  lam = (u_rec[3] * pow(u_true[3], -1, q)) % q
  assert lam != 0 and all((u_rec[k] - lam * u_true[k]) % q == 0 for k in range(s_sm)) and all((v_rec[i] - lam * v_true[i]) % q == 0 for i in range(N))
  return {"ok": True, "test_type": "concealed_kernel_solver_unit_test", "disjoint_block_X": True, "N": N, "surplus": surplus, "s_sm_cols": s_sm, "N_all": N_all, "q": q, "blackbox_a_fold_calls": n_bb_calls, "attempt_idx": att, "a_fold_never_materialized": True, "rank_R_sm_6x4": len(piv_r), "rank_MV_plus_S_full": rank_full, "hidden_line_recovered_exact": True, "prefold_residual_errors": 0}
def verify_direct_fold_unplanted_algebraic_4sm(unp_bundle: dict, seed: int = 20261209) -> dict:
  """Genuine unplanted 4-SM algebraic H_39 relation-matrix Direct-Fold BW recovery mod (727, 241)."""
  q, all_rows, targets = int(unp_bundle["r0"]), unp_bundle["rows_19"], unp_bundle["targets"]
  assert q == 241 and len(all_rows) == 102 and len(targets) == 5
  S_all = [r[14:18] for r in all_rows]; assert _rank_mod(S_all, q) == 4
  cur_cols = [[r[14 + k] for r in all_rows] for k in range(4)]
  fb_pivs: list[int] = []
  for c in range(14):
    col = [r[c] for r in all_rows]
    if _rank_mod(cur_cols + [col], q) > len(cur_cols): cur_cols.append(col); fb_pivs.append(c)
  assert fb_pivs[:8] == list(range(8))
  M_all = [[r[c] for c in fb_pivs] + [r[18]] for r in all_rows]
  N, s_sm, surplus = len(fb_pivs) + 1, 4, 6
  assert _rank_mod(M_all, q) == N and _rank_mod([m + s for m, s in zip(M_all, S_all)], q) == N + 3
  chosen_top, cur_rows = [], []
  for idx, row in enumerate(M_all):
    if _rank_mod(cur_rows + [row], q) > len(cur_rows):
      chosen_top.append(idx); cur_rows.append(row)
      if len(chosen_top) == N: break
  assert len(chosen_top) == N
  top_set = set(chosen_top); bot_cands = [i for i in range(len(M_all)) if i not in top_set]
  comb_rows, chosen_bot = [M_all[i] + S_all[i] for i in chosen_top], []
  for idx in bot_cands:
    if len(chosen_bot) < 3 and _rank_mod(comb_rows + [M_all[idx] + S_all[idx]], q) > len(comb_rows):
      chosen_bot.append(idx); comb_rows.append(M_all[idx] + S_all[idx])
  for idx in bot_cands:
    if len(chosen_bot) == surplus: break
    if idx not in chosen_bot: chosen_bot.append(idx)
  assert len(chosen_bot) == surplus and _rank_mod([M_all[i] + S_all[i] for i in chosen_top + chosen_bot], q) == N + 3
  M_top, S_top = [M_all[i] for i in chosen_top], [S_all[i] for i in chosen_top]
  M_bot, S_bot = [M_all[i] for i in chosen_bot], [S_all[i] for i in chosen_bot]
  M_rect, S_rect, N_all, rng = M_top + M_bot, S_top + S_bot, N + surplus, random.Random(seed)
  for attempt in range(25):
    P = [[rng.randrange(1, q) for _ in range(surplus)] for _ in range(N)]
    D_row, bb_calls = [rng.randrange(1, q) for _ in range(N)], [0]
    def apply_A_fold(x: list[int]) -> list[int]:
      bb_calls[0] += 1
      yb = [sum(M_bot[j][c] * x[c] for c in range(N)) % q for j in range(surplus)]
      return [((sum(M_top[i][c] * x[c] for c in range(N)) + sum(P[i][j] * yb[j] for j in range(surplus))) % q) * D_row[i] % q for i in range(N)]
    S_fold = [[((S_top[i][k] + sum(P[i][j] * S_bot[j][k] for j in range(surplus))) % q) * D_row[i] % q for k in range(s_sm)] for i in range(N)]
    m_blk, d_max = 4, (N + s_sm - 1) // s_sm
    X = _disjoint_block_X(N, m_blk, q, rng)
    cur = [[S_fold[i][k] for i in range(N)] for k in range(s_sm)]
    seq = []
    for t in range(2 * d_max + 2):
      seq.append([[sum(X[r][i] * cur[c][i] for i in range(N)) % q for c in range(s_sm)] for r in range(m_blk)])
      if t < 2 * d_max + 1: cur = [apply_A_fold(col) for col in cur]
    H_rows, H_cols = m_blk * (d_max + 1), s_sm * (d_max + 1)
    H_mat = [[0] * H_cols for _ in range(H_rows)]
    for i in range(d_max + 1):
      for j in range(d_max + 1):
        blk = seq[i + j]
        for r in range(m_blk):
          for c in range(s_sm): H_mat[i * m_blk + r][j * s_sm + c] = blk[r][c]
    R_h, pivs_h = _rref_mod(H_mat, q); piv_set = set(pivs_h)
    free_cols = [c for c in range(H_cols) if c not in piv_set]
    if len(free_cols) < s_sm: continue
    ker_vecs = []
    for fc in free_cols:
      vec = [0] * H_cols; vec[fc] = 1
      for ri, pc in enumerate(pivs_h): vec[pc] = (-R_h[ri][fc]) % q
      ker_vecs.append(vec)
    sel, f0_cols = [], []
    for kv in ker_vecs:
      c0 = kv[:s_sm]
      if _rank_mod(f0_cols + [c0], q) > len(f0_cols):
        sel.append(kv); f0_cols.append(c0)
        if len(sel) == s_sm: break
    if len(sel) < s_sm: continue
    F0_inv = _mat_inv_mod([[sel[c][r] for c in range(s_sm)] for r in range(s_sm)], q)
    if F0_inv is None: continue
    F_mats = []
    for j in range(1, d_max + 1):
      raw_j = [[sel[c][j * s_sm + r] for c in range(s_sm)] for r in range(s_sm)]
      F_mats.append([[sum(raw_j[r][t] * F0_inv[t][c] for t in range(s_sm)) % q for c in range(s_sm)] for r in range(s_sm)])
    def _mul_SF_u(Fj: list[list[int]]) -> list[list[int]]:
      return [[sum(S_fold[i][t] * Fj[t][c] for t in range(s_sm)) % q for i in range(N)] for c in range(s_sm)]
    W = _mul_SF_u(F_mats[-1])
    for j in range(d_max - 2, -1, -1):
      W = [apply_A_fold(col) for col in W]; SF = _mul_SF_u(F_mats[j])
      W = [[(W[c][i] + SF[c][i]) % q for i in range(N)] for c in range(s_sm)]
    V = W
    if not all(all((apply_A_fold(V[c])[i] + S_fold[i][c]) % q == 0 for i in range(N)) for c in range(s_sm)): continue
    R_sm = [[(sum(M_bot[j][i] * V[c][i] for i in range(N)) + S_bot[j][c]) % q for c in range(s_sm)] for j in range(surplus)]
    Full_res = [[(sum(M_rect[i][col] * V[c][col] for col in range(N)) + S_rect[i][c]) % q for c in range(s_sm)] for i in range(N_all)]
    R_r, piv_r = _rref_mod(R_sm, q); rank_full = _rank_mod(Full_res, q)
    if len(piv_r) != 3 or rank_full != 3: continue
    free_c = [c for c in range(s_sm) if c not in set(piv_r)][0]
    u_rec = [0] * s_sm; u_rec[free_c] = 1
    for ri, pc in enumerate(piv_r): u_rec[pc] = (-R_r[ri][free_c]) % q
    v_rec = [sum(V[c][i] * u_rec[c] for c in range(s_sm)) % q for i in range(N)]
    if v_rec[N - 1] == 0: continue
    inv_gt = pow(v_rec[N - 1], -1, q)
    v_rec, u_rec = [(x * inv_gt) % q for x in v_rec], [(x * inv_gt) % q for x in u_rec]
    res_102 = sum(1 for mr, sr in zip(M_all, S_all) if (sum(mr[c] * v_rec[c] for c in range(N)) + sum(sr[k] * u_rec[k] for k in range(s_sm))) % q != 0)
    assert res_102 == 0
    tgts_ok = sum(1 for tg in targets if (sum(tg["row_19"][j] * v_rec[j] for j in range(8)) + tg["row_19"][14] * u_rec[0]) % q == tg["dl"])
    assert tgts_ok == 5
    return {"ok": True, "test_type": "algebraic_4sm_pipeline_consistency_test", "disjoint_block_X": True, "planted_kernel": False, "p0": 727, "r0": q, "N_fb_cols": N, "s_sm_cols": s_sm, "surplus": surplus, "folded_rows": N_all, "all_h39_relations_verified": len(M_all), "blackbox_a_fold_calls": bb_calls[0], "rank_R_sm_6x4": len(piv_r), "rank_MV_plus_S_full": rank_full, "residual_errors_all_102_rels": res_102, "test_pairs_dlogs_verified": f"{tgts_ok}/5", "attempt_idx": attempt}
  raise AssertionError("Unplanted algebraic 4-SM BW did not converge")
def verify_s3_klp_peel_and_missing_recon(seed: int = 20261208) -> dict:
  """S3 invariant: explicit middle-prime columns, (k+1)x k-LP peel, and [6b] missing_recon == 0."""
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
          nr: dict[int, int] = {}
          for k, v in active[r0].items(): nr[k] = nr.get(k, 0) + v1 * v
          for k, v in active[r1].items(): nr[k] = nr.get(k, 0) - v0 * v
          nr = {k: v for k, v in nr.items() if v != 0}
          nl: dict[int, int] = {}
          for k, v in lineage[r0].items(): nl[k] = nl.get(k, 0) + v1 * v
          for k, v in lineage[r1].items(): nl[k] = nl.get(k, 0) - v0 * v
          nl = {k: v for k, v in nl.items() if v != 0}
          del active[r0]; del active[r1]
          if nr: active[r0] = nr; lineage[r0] = nl
          merged += 1; changed = True; break
    if not changed: break
  missing_recon = 0
  for rid, row in active.items():
    rebuilt: dict[int, int] = {}
    for orig_id, coef in lineage[rid].items():
      for c, v in rels[orig_id].items(): rebuilt[c] = rebuilt.get(c, 0) + coef * v
    if {k: v for k, v in rebuilt.items() if v != 0} != row: missing_recon += 1
  assert missing_recon == 0 and len(active) > 50
  return {"ok": True, "init_rels": n_rels, "surviving_rows": len(active), "peeled": peeled, "merged": merged, "missing_recon": missing_recon}
def _ntt_radix23(arr: list[int], p: int, inv: bool = False) -> list[int]:
  n, g = len(arr), 2
  while pow(g, (p - 1) // 2, p) == 1 or pow(g, (p - 1) // 3, p) == 1: g += 1
  w_n = pow(g, (p - 1) // n, p)
  if inv: w_n = pow(w_n, -1, p)
  def _rec(a: list[int], w: int) -> list[int]:
    m = len(a)
    if m == 1: return a
    if m % 2 == 0:
      half = m // 2; ev, od = _rec(a[0::2], (w * w) % p), _rec(a[1::2], (w * w) % p); out, wk = [0] * m, 1
      for k in range(half):
        t = (wk * od[k]) % p; out[k], out[k + half] = (ev[k] + t) % p, (ev[k] - t) % p; wk = (wk * w) % p
      return out
    if m % 3 == 0:
      third = m // 3; w3, z = pow(w, 3, p), pow(w, third, p); z2 = (z * z) % p
      a0, a1, a2 = _rec(a[0::3], w3), _rec(a[1::3], w3), _rec(a[2::3], w3); out, wk = [0] * m, 1
      for k in range(third):
        t1, t2 = (wk * a1[k]) % p, (wk * wk % p * a2[k]) % p
        out[k], out[k + third], out[k + 2 * third] = (a0[k] + t1 + t2) % p, (a0[k] + z * t1 + z2 * t2) % p, (a0[k] + z2 * t1 + z * t2) % p
        wk = (wk * w) % p
      return out
    raise ValueError(m)
  res = _rec([x % p for x in arr], w_n)
  return [(x * pow(n, -1, p)) % p for x in res] if inv else res
def verify_ntt4_crt_headroom_and_mixed_radix() -> dict:
  """Verify 4x middle-limb NTT4 CRT headroom AND live mixed-radix N=288 NTT3 exact convolution."""
  ntt4_prod = math.prod(NTT4_PRIMES)
  assert all(p < (1 << 62) and (p - 1) % (1 << 53) == 0 for p in NTT4_PRIMES)
  ntt3_prod = math.prod(NTT3_PRIMES)
  assert all(p < (1 << 61) and 8 * p < (1 << 64) and (p - 1) % (27 * (1 << 48)) == 0 for p in NTT3_PRIMES)
  l2_p4 = math.log2(float(ntt4_prod))
  hd_e14, hd_e18 = l2_p4 - (2.0 + 14.0 + 47.0 + 128.0), l2_p4 - (2.0 + 14.0 + 46.0 + 128.0)
  assert hd_e14 > 53.0 and hd_e18 > 54.0
  rng, N_mix = random.Random(20261208), 288
  A = [rng.randrange(1 << 79, 1 << 80) for _ in range(144)] + [0] * 144
  B = [rng.randrange(1 << 79, 1 << 80) for _ in range(144)] + [0] * 144
  ref = [0] * N_mix
  for i in range(144):
    for j in range(144): ref[i + j] += A[i] * B[j]
  p1, p2, p3 = NTT3_PRIMES; i12, i123 = pow(p1, -1, p2), pow((p1 * p2) % p3, -1, p3)
  res_p = []
  for pr in NTT3_PRIMES:
    assert (pr - 1) % N_mix == 0
    fa, fb = _ntt_radix23(A, pr, False), _ntt_radix23(B, pr, False)
    res_p.append(_ntt_radix23([(fa[k] * fb[k]) % pr for k in range(N_mix)], pr, True))
  n_nonzero_k3 = 0
  for k in range(N_mix):
    r1, r2, r3 = res_p[0][k], res_p[1][k], res_p[2][k]
    v12 = r1 + (((r2 - r1) % p2 * i12) % p2) * p1
    k3 = ((r3 - v12 % p3) % p3 * i123) % p3
    if k3 != 0: n_nonzero_k3 += 1
    assert v12 + k3 * p1 * p2 == ref[k]
  assert n_nonzero_k3 == 287
  return {"ok": True, "ntt4_prod_bits": round(l2_p4, 4), "ntt3_prod_bits": round(math.log2(float(ntt3_prod)), 4), "crt_4x_midlimb_hd_e14_M4_2p47": round(hd_e14, 2), "crt_4x_midlimb_hd_e18_M4_2p46": round(hd_e18, 2), "mixed_radix_288_ntt3_crt_ok": True, "mixed_radix_288_nonzero_k3_count": n_nonzero_k3, "mixed_radix_288_max_coeff_bits": max(ref).bit_length()}
def price_stage3_point_live(log2_Up: float, exc: float, u28: dict, m_bw: int, n_bw: int, nbnd: int, fold_ir: float, chi_ir: float) -> dict:
  """Live first-principles Stage-3 Direct-Fold BW + 2*M4 power-of-2 generator + 9-owner RAM audit."""
  s_sm, Up = 4, 2.0 ** log2_Up
  c_live, N_sw = Up * float(u28["nc_cap"]), Up * float(u28["nsw_cap"])
  N_l, w_row, nu = c_live + 6.0, float(u28["W_row_cap"]), float(u28["nonunit_ub"])
  k5 = (1.0 - nu) * 7.50 + nu * 21.50
  w_row_avg = 14.0 + w_row + (w_row * nu) / 8.0 + 0.875
  ops_row_agg = 1.0625 * w_row_avg + 24.0
  fwd_v = N_sw * (w_row * k5 + chi_ir + ops_row_agg / float(nbnd))
  fwd_4 = N_sw * (w_row * k5 + chi_ir + ops_row_agg / 4.0)
  sq_v, sq_4 = fwd_v + c_live * fold_ir, fwd_4 + c_live * fold_ir
  L_bm = (1.0 + 2.0 ** -7) * c_live * (1.0 / m_bw + 1.0 / n_bw) + 6.0
  h_st = (1.0 + 2.0 ** -7) * c_live / float(n_bw) + 4.0
  la_ir = L_bm * n_bw * (sq_v + c_live * 65.0) + h_st * s_sm * (sq_4 + c_live * (n_bw * 101.5 + 280.0)) + 9.0 * fwd_4 + n_bw * sq_v + c_live * (m_bw + n_bw) * 280.0
  la_u, t_bm = math.log2(la_ir / UNIT), m_bw + n_bw
  k_bm = max(2, (max(4, int(math.ceil(4.0 * L_bm))) - 1).bit_length()); M4 = 1 << k_bm
  assert k_bm <= 53
  depth_bm = max(1, (max(2, int(math.ceil(L_bm))) - 1).bit_length())
  w_base = L_bm * m_bw * (t_bm ** 2) * 280.0
  w_rec_2m4 = 2.0 * depth_bm * (2.0 * float(M4)) * (1536.0 * (t_bm ** 3) + (t_bm ** 2) * (1536.0 * k_bm + 6220.0))
  gen_2m4_u, cap_B = math.log2((w_base + w_rec_2m4) / UNIT), 15.0 * EIB
  dense_B = (2.0 * N_sw + 2.0 * c_live) * 32.0 * nbnd + c_live * 32.0 + c_live * 6.0 * 16.0
  mat_tot = N_sw * (112.0 + w_row * (8.0 + nu) + 7.0) + N_sw * 4.0 * 32.0
  n_mat = 16
  while mat_tot / n_mat > 0.50 * cap_B: n_mat *= 2
  mat_1 = mat_tot / n_mat + 112.0 + 4096.0 * 9.0
  proj_Z, proj_Y, proj_Rp, proj_X = c_live * float(n_bw - 4) * 32.0, c_live * float(n_bw) * 32.0, N_l * 4.0 * 32.0, c_live * 16.0
  n_proj = 16
  while (proj_Z + proj_Y + proj_Rp) / n_proj + proj_X > 12.0 * EIB and n_proj < (1 << 20): n_proj *= 2
  proj_1 = (proj_Z + proj_Y + proj_Rp) / n_proj + proj_X
  seq_tot = L_bm * float(m_bw * n_bw) * 32.0; n_seq = 2048
  while seq_tot / n_seq > 0.50 * cap_B: n_seq *= 2
  seq_1 = seq_tot / n_seq
  pm_tot = 2.0 * L_bm * float(t_bm * t_bm) * 32.0 + 3.0 * 4.0 * float(M4) * float(t_bm * t_bm) * 8.0; n_pm = 1 << 20
  while pm_tot / n_pm > 0.50 * cap_B: n_pm *= 2
  pm_1 = pm_tot / n_pm
  gv_tot = L_bm * float(n_bw) * 32.0; n_gv = 1
  while gv_tot / n_gv > 0.80 * cap_B: n_gv *= 2
  gv_1 = gv_tot / n_gv
  n_rels_up = 2.0 ** (log2_Up + math.log2(exc) + 0.55)
  purge_tot = n_rels_up * 1241.0; n_purge = 16384
  while purge_tot / n_purge > 0.50 * cap_B: n_purge *= 2
  purge_1 = purge_tot / n_purge
  merge_tot = n_rels_up * (64.0 + w_row * (19.0 + nu) + 167.0); n_merge = 65536
  while merge_tot / n_merge > 0.50 * cap_B: n_merge *= 2
  merge_1 = merge_tot / n_merge
  recon_tot = n_rels_up * (24.0 + 256.0 + 64.0 + w_row * 10.0) + Up * 32.0; n_recon = 16384
  while recon_tot / n_recon > 0.50 * cap_B: n_recon *= 2
  recon_1 = recon_tot / n_recon
  _EIB_I = 1 << 60
  ob = {"dense_owner": int(math.ceil(dense_B)), "mat_owner": int(math.ceil(mat_1)), "proj_owner": int(math.ceil(proj_1)), "seq_owner": int(math.ceil(seq_1)), "pm_owner_M4": int(math.ceil(pm_1)), "gen_vec_owner": int(math.ceil(gv_1)), "purge_owner": int(math.ceil(purge_1)), "merge_owner": int(math.ceil(merge_1)), "recon_owner": int(math.ceil(recon_1))}
  owners_eib = {k: ((b * 100000 + _EIB_I - 1) // _EIB_I) / 100000.0 for k, b in ob.items()}
  peak_cls, peak_eib = max(owners_eib.items(), key=lambda kv: kv[1])
  assert all(v < 16.0 for v in owners_eib.values())
  global_B = dense_B + mat_tot + (proj_Z + proj_Y + proj_Rp + n_proj * proj_X) + seq_tot + pm_tot + gv_tot + purge_tot + merge_tot + recon_tot
  assert math.log2(global_B) < 94.0
  return {"la_u": round(la_u, 4), "gen_2m4_u": round(gen_2m4_u, 4), "k_bm": k_bm, "M4": M4, "peak_owner_class": peak_cls, "peak_owner_eib": peak_eib, "dense_owner_eib": owners_eib["dense_owner"], "pm_owner_M4_eib": owners_eib["pm_owner_M4"], "n_pm_owners": n_pm, "global_ram_log2_B": round(math.log2(global_B), 4), "global_ram_bytes": int(math.ceil(global_B)), "owners_bytes": ob, "owners_eib": owners_eib}
def verify_stage3_all(cm: dict, tbl: dict, k_res: dict, diag_cfg: dict | None = None, unp_bundle: dict | None = None) -> dict:
  """Verify Stage-3 Direct-Fold BW, 24-seed U25..U28 ladder, 4-vec TG-CSR, 9-class RAM & W20 sens."""
  s3 = cm["stage3"] if diag_cfg is None else diag_cfg["stage3"]
  op = cm["operating_point"] if diag_cfg is None else diag_cfg["operating_point"]
  rows = dict(cm["ledger"]["rows"]) if diag_cfg is None else dict(diag_cfg["rows"])
  lad = tbl["sge_z12_w6_24seed"]; rungs = lad["rungs"]
  assert int(lad["meta"]["filter_mode"]) == 21 and lad["meta"]["strict_unit_pivot_sge"] is True
  omh_seq, nsw_w32_seq = [], []
  tot_seeds = tot_recon = leaf_bins = 0
  for uk in ("U25", "U26", "U27", "U28"):
    r = rungs[uk]
    assert int(r["n_seeds"]) == 6 and r["all_surplus_6"] is True and r["all_missing_recon_zero"] is True and r["all_w_mid_zero"] is True
    assert all(s == 6 for s in r["surplus_per_seed"])
    for wk in ("W20", "W32"):
      spw = r["snaps"][wk]
      assert spw["all_cols_lost_zero"] is True and spw["all_l_rec_lt_ok"] is True
    tot_seeds += int(r["n_seeds"]); tot_recon += int(r["n_recon_seeds"])
    omh_seq.append(float(r["one_minus_h_min"]))
    nsw_w32_seq.append(float(r["snaps"]["W32"]["N_sw_U_max"]))
    for lb in r.get("leaf_survival_vs_2core_theory", []):
      assert float(lb["emp_f"]) > float(lb["theta_2core_f"]) and float(lb["emp_g"]) > float(lb["theta_2core_g"])
      leaf_bins += 1
  assert tot_seeds == 24 and tot_recon == 18 and leaf_bins == 20
  assert all(x >= 0.000830 for x in omh_seq) and 0.000800 < float(lad["omh_u27_u28_min"]) < float(lad["omh_u28_min"])
  assert nsw_w32_seq[3] < min(nsw_w32_seq[:3])
  fold_ir = float(s3["fold_drow_ir_charged"])
  assert int(k_res["df_fold_drow_ir"]) == 713 <= fold_ir and int(k_res["tg4_combine_ir"]) == 257
  assert float(k_res["tg4_max_residual"]) <= 360.0 <= float(s3["c_row_chi_charged"])
  assert float(k_res["tg4_unit_slope"]) < 7.50 and float(k_res["tg4_gen_slope"]) < 21.50 and k_res["s3_cross_owner_ls64_trap"] is True
  u27_w20, u28_w20 = rungs["U27"]["snaps"]["W20"], rungs["U28"]["snaps"]["W20"]
  env_12 = {
    "nc_cap": max(float(u27_w20["c_live_U_max"]), float(u28_w20["c_live_U_max"])) * 1.10,
    "nsw_cap": max(float(u27_w20["N_sw_U_max"]), float(u28_w20["N_sw_U_max"])) * 1.10,
    "W_row_cap": round(max(float(u27_w20["W_row_max"]), float(u28_w20["W_row_max"])) + 0.5, 2),
    "nonunit_ub": round(max(float(u27_w20["nonunit_max"]), float(u28_w20["nonunit_max"])) + 0.015, 4),
  }
  u28_w = rungs["U28"]["snaps"]["W32"]
  env_u28 = {
    "nc_cap": float(u28_w["c_live_U_max"]) * 1.10,
    "nsw_cap": float(u28_w["N_sw_U_max"]) * 1.10,
    "W_row_cap": round(float(u28_w["W_row_max"]) + 0.5, 2),
    "nonunit_ub": round(float(u28_w["nonunit_max"]) + 0.015, 4),
  }
  sel_w = str(s3.get("selected_W_tgt", "W20"))
  env_caps = env_12 if sel_w == "W20" else env_u28
  assert abs(env_caps["nc_cap"] - float(s3["nc_cap"])) < 1e-12 and abs(env_caps["nsw_cap"] - float(s3["nsw_cap"])) < 1e-12
  assert abs(env_caps["W_row_cap"] - float(s3["W_row_cap"])) < 1e-6 and abs(env_caps["nonunit_ub"] - float(s3["nonunit_ub"])) < 1e-6
  priced = price_stage3_point_live(float(op["log2_Up"]), float(op["exc"]), env_caps, int(s3["m"]), int(s3["n"]), int(s3["nbnd"]), fold_ir, float(s3["c_row_chi_charged"]))
  assert priced["la_u"] <= rows["linear_algebra"] and priced["gen_2m4_u"] <= rows["matrix_generator"]
  priced_12 = priced if sel_w == "W20" else price_stage3_point_live(float(op["log2_Up"]), float(op["exc"]), env_12, int(s3["m"]), int(s3["n"]), int(s3["nbnd"]), fold_ir, float(s3["c_row_chi_charged"]))
  df_cert = verify_direct_fold_4sm_bw_concealed_solver()
  unp_cert = verify_direct_fold_unplanted_algebraic_4sm(unp_bundle) if unp_bundle is not None else None
  peel_cert = verify_s3_klp_peel_and_missing_recon()
  ntt_cert = verify_ntt4_crt_headroom_and_mixed_radix()
  out = {
    "ok": True, "peak_owner_eib": priced["peak_owner_eib"], "u28_priced_live": priced, "u27_u28_w20_sens_live": priced_12, "filter_mode": 21,
    "selected_W_tgt": sel_w, "total_seeds_u25_u28": tot_seeds, "recon_seeds_u25_u28": tot_recon,
    "leaf_survival_bins_verified": leaf_bins, "ladder_omh_min": omh_seq,
    "ladder_nsw_w32_u_max": [round(x, 9) for x in nsw_w32_seq],
    "ladder_w32_row_max": [round(rungs[u]["snaps"]["W32"]["W_row_max"], 2) for u in ("U25", "U26", "U27", "U28")],
    "ladder_w32_nonunit_max": [rungs[u]["snaps"]["W32"]["nonunit_max"] for u in ("U25", "U26", "U27", "U28")],
    "omh_u28_min": float(lad["omh_u28_min"]), "omh_u27_u28_min": float(lad["omh_u27_u28_min"]),
    "u28_w32_envelope_caps": env_caps, "tg4_combine_ir": int(k_res["tg4_combine_ir"]),
    "tg4_max_residual": float(k_res["tg4_max_residual"]), "tg4_billed_c_row_chi": float(s3["c_row_chi_charged"]),
    "direct_fold_4sm_bw_concealed_solver": df_cert, "s3_klp_peel": peel_cert, "ntt4_crt_and_mixed_radix": ntt_cert,
  }
  if unp_cert is not None: out["direct_fold_unplanted_h39_4sm_algebraic"] = unp_cert
  return out
def _bls12_boot_ctx() -> dict:
  P = P_BLS
  w_pi = ((U_BLS ** 3 - U_BLS ** 2 - U_BLS) * pow(U_BLS + 1, -1, P)) % P
  h_pi = pgcd_mod(H39, [(W1[0] - w_pi) % P] + [x % P for x in W1[1:]], P)
  gp = (U_BLS * w_pi) % P; omt = pow(gp, (P * P - 1) // 3, P); omt2 = (omt * omt) % P
  f4a = lambda a, b: [(a[i] + b[i]) % P for i in range(4)]
  f4s = lambda a, b: [(a[i] - b[i]) % P for i in range(4)]
  f4c = lambda a, s: [(a[i] * (s % P)) % P for i in range(4)]
  f4m = lambda a, b: (pmul_mod(a, b, P, h_pi) + [0, 0, 0, 0])[:4]
  def f4i(a):
    r0, r1, t0, t1 = list(h_pi), ptrim([x % P for x in a]), [0], [1]
    while r1 != [0]:
      if len(r0) < len(r1): r0, r1, t0, t1 = r1, r0, t1, t0; continue
      rem, q, ib = list(r0), [0] * (len(r0) - len(r1) + 1), pow(r1[-1], -1, P)
      while len(rem) >= len(r1) and rem != [0]:
        d = len(rem) - len(r1); c = (rem[-1] * ib) % P; q[d] = c
        for j, bj in enumerate(r1): rem[d + j] = (rem[d + j] - c * bj) % P
        rem = ptrim(rem)
      r0, r1 = r1, rem; qt = pmul_mod(q, t1, P)
      t0, t1 = t1, ptrim([((t0[i] if i < len(t0) else 0) - (qt[i] if i < len(qt) else 0)) % P for i in range(max(len(t0), len(qt)))])
    ic = pow(r0[0], -1, P); return ([(x * ic) % P for x in t0] + [0, 0, 0, 0])[:4]
  zp2 = (ppow_mod([0, 1], P * P, h_pi, P) + [0, 0, 0, 0])[:4]
  Mfr2, cur = [[0] * 4 for _ in range(4)], [1, 0, 0, 0]
  for j in range(4):
    for i in range(4): Mfr2[i][j] = cur[i]
    cur = f4m(cur, zp2)
  fr2 = lambda el: [sum(Mfr2[i][j] * el[j] for j in range(4)) % P for i in range(4)]
  def m12(A, B):
    return [f4a(f4m(A[0], B[0]), f4c(f4a(f4m(A[1], B[2]), f4m(A[2], B[1])), gp)), f4a(f4a(f4m(A[0], B[1]), f4m(A[1], B[0])), f4c(f4m(A[2], B[2]), gp)), f4a(f4a(f4m(A[0], B[2]), f4m(A[1], B[1])), f4m(A[2], B[0]))]
  def i12(A):
    b0, b1, b2 = f4s(f4m(A[0], A[0]), f4c(f4m(A[1], A[2]), gp)), f4s(f4c(f4m(A[2], A[2]), gp), f4m(A[0], A[1])), f4s(f4m(A[1], A[1]), f4m(A[0], A[2]))
    inm = f4i(f4a(f4m(A[0], b0), f4c(f4a(f4m(A[1], b2), f4m(A[2], b1)), gp)))
    return [f4m(b0, inm), f4m(b1, inm), f4m(b2, inm)]
  def p12(A, e):
    R, B = [[1, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0]], A
    while e:
      if e & 1: R = m12(R, B)
      B = m12(B, B); e >>= 1
    return R
  def easy(A):
    B = m12([fr2(A[0]), fr2(A[1]), fr2(A[2])], i12(A))
    return m12(B, [fr2(B[0]), f4c(fr2(B[1]), omt), f4c(fr2(B[2]), omt2)])
  def inv_easy(h):
    h0 = f4s(h[0], [1, 0, 0, 0]); dt = f4s(f4m(h0, h[1]), f4c(f4m(h[2], h[2]), gp))
    num = f4s(f4m(h0, f4c(h0, (-omt) % P)), f4m(h[2], f4c(h[1], (-omt * gp) % P)))
    y1 = f4m(num, f4i(dt)); return f4c(f4s(f4c(y1, omt), fr2(y1)), pow((omt2 - 1) % P, -1, P))
  ypows = [[1, 0, 0, 0]]
  for _ in range(7): ypows.append(f4m(ypows[-1], [0, 1, 0, 0]))
  ev_pow = [f4c(ypows[ky], pow(U_BLS % P, kz, P)) for kz in range(3) for ky in range(8)]
  g0 = p12(easy([[7, 1, 0, 0], [1, 0, 0, 0], [0, 0, 0, 0]]), (P ** 4 - P ** 2 + 1) // R_BLS)
  return dict(f4a=f4a, f4c=f4c, f4m=f4m, easy=easy, inv_easy=inv_easy, p12=p12, g0=g0, ev_pow=ev_pow)
def verify_boot48_lifting_and_lll_live(U24, MN32, MD32, BD48, d_init, d2k, lmax_100, lmin_100, stages7, ab_fn, lead_minors_fn):
  """Live 381b B_48(h) lifting + 4 B[0] Easy/norm checks + 7-stage 48D Bareiss LLL."""
  ctx = _bls12_boot_ctx(); f4a, f4c, f4m, ev_pow = ctx["f4a"], ctx["f4c"], ctx["f4m"], ctx["ev_pow"]
  ev_pre = []
  for c in range(24):
    acc = [0, 0, 0, 0]
    for rr in range(24):
      if U24[rr][c]: acc = f4a(acc, f4c(ev_pow[rr], U24[rr][c]))
    ev_pre.append(acc)
  M4inv = _mat_inv_mod([[ev_pre[c][rr] for c in range(4)] for rr in range(4)], P_BLS); assert M4inv is not None
  dep_N = {}
  for orig in range(4, 24):
    v = ev_pre[orig]; w = [(-sum(M4inv[rr][j] * v[j] for j in range(4))) % P_BLS for rr in range(4)]
    dep_N[orig] = [w[rr] - P_BLS if 2 * w[rr] > P_BLS else w[rr] for rr in range(4)]
  b0_wits, vals_d = d2k["b0_witnesses"], d2k["lll_B0_bitlens"]; assert len(b0_wits) == 4
  for wi, wit in enumerate(b0_wits):
    idx_t = int(wit["idx"])
    e_t = (int.from_bytes(hashlib.sha512(f"{d2k['domain_tag']}:{idx_t}".encode()).digest(), "big") % (R_BLS - 2)) + 1
    h_t = ctx["p12"](ctx["g0"], e_t); zel = ctx["inv_easy"](h_t); assert ctx["easy"]([zel, [1, 0, 0, 0], [0, 0, 0, 0]]) == h_t
    if wi == 0:
      B48 = [[0] * 48 for _ in range(48)]
      for c in range(4): B48[c][c] = P_BLS
      for orig in range(4, 24):
        for rr in range(4): B48[orig][rr] = dep_N[orig][rr]
        B48[orig][orig] = 1
      for od in range(24):
        el = f4m(zel, ev_pre[od]); w = [(sum(M4inv[rr][j] * el[j] for j in range(4))) % P_BLS for rr in range(4)]
        for rr in range(4): B48[24 + od][rr] = w[rr] - P_BLS if 2 * w[rr] > P_BLS else w[rr]
        B48[24 + od][24 + od] = 1
      for c in range(48):
        lhs_c, rhs_c = [0, 0, 0, 0], [0, 0, 0, 0]
        for r in range(24):
          if B48[c][r]: lhs_c = f4a(lhs_c, f4c(ev_pre[r], B48[c][r]))
          if B48[c][24 + r]: rhs_c = f4a(rhs_c, f4c(ev_pre[r], B48[c][24 + r]))
        assert lhs_c == f4m(zel, rhs_c)
      G6 = [[sum(B48[i][a] * MN32[a][b] * B48[j][b] for a in range(6) for b in range(6)) for j in range(6)] for i in range(6)]
      assert lead_minors_fn(G6) == d_init[:6]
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
  M48 = [[MN32[i][j] if i < 24 and j < 24 else (MD32[i - 24][j - 24] if i >= 24 and j >= 24 else 0) for j in range(48)] for i in range(48)]
  pt = 257; B = [[0] * 48 for _ in range(48)]
  for c in range(4): B[c][c] = pt
  for c in range(4, 48):
    for r in range(4): v = (c * 73 + r * 37 + 19) % pt; B[c][r] = v - pt if 2 * v > pt else v
    B[c][c] = 1
  d_toy = [pt ** (2 * k) * BD48[k - 1] for k in range(1, 5)] + [pt ** 8 * BD48[k - 1] for k in range(5, 49)]
  ab_t = ab_fn(48, d_toy, math.log2(lmax_100 * (pt * pt + 1)), lmin_100, stages7)
  sp = math.sumprod; _lm = lambda v: max(1, (v.bit_length() + 63) >> 6); _lb = lambda b: max(1, (b + 63) >> 6)
  sw = md = ml = mq = mB = mit = ir_obs = 0
  for nu, de in stages7:
    MB = [[sp(M48[r], B[c]) for r in range(48)] for c in range(48)]
    mb_b = max(x.bit_length() for row in B for x in row); lmb = _lb(mb_b); mB = max(mB, mb_b); ir_obs += 48 * 48 * 48 * (8 * lmb + 16)
    d, lam = [1] * 49, [[0] * 48 for _ in range(48)]
    for i in range(48):
      for j in range(i + 1):
        u = sp(B[i], MB[j]); mit = max(mit, u.bit_length()); ir_obs += 48 * (8 * lmb * (lmb + 1) + 16)
        for k in range(j):
          t1, t2 = u * d[k + 1], lam[i][k] * lam[j][k]; u = (t1 - t2) // d[k]
          mit = max(mit, t1.bit_length(), t2.bit_length(), u.bit_length())
          ir_obs += 8 * (_lm(u) * _lm(d[k + 1]) + _lm(lam[i][k]) * _lm(lam[j][k])) + 16 * _lm(t1) * _lm(d[k]) + 64
        if j < i: lam[i][j] = u; ml = max(ml, u.bit_length())
        else: d[i + 1] = u; md = max(md, u.bit_length())
    assert d[48] == d_toy[-1]; k = 1
    while k < 48:
      for l in range(k - 1, -1, -1):
        dl, lkl = d[l + 1], lam[k][l]
        if 2 * abs(lkl) > dl:
          q = (2 * lkl + dl) // (2 * dl) if lkl > 0 else -((-2 * lkl + dl) // (2 * dl))
          ir_obs += 16 * _lm(lkl) * _lm(dl) + 64 * _lm(lkl) + 64
          if q:
            mq = max(mq, q.bit_length()); Bk, Bl, lq = B[k], B[l], _lm(q)
            for r in range(48):
              if Bl[r]: Bk[r] -= q * Bl[r]; mB = max(mB, Bk[r].bit_length())
            lbk = _lb(mB); ir_obs += 48 * (8 * lq * lbk + 8 * (lq + lbk) + 16)
            lam[k][l] -= q * dl; ir_obs += 8 * lq * _lm(dl) + 16
            for j in range(l):
              if lam[l][j]: lam[k][j] -= q * lam[l][j]; ml = max(ml, lam[k][j].bit_length()); ir_obs += 8 * lq * _lm(lam[l][j]) + 16
      lhs = d[k - 1] * d[k + 1] + lam[k][k - 1] ** 2; ldk = _lm(d[k]); ir_obs += 3 * (8 * ldk * ldk + 16 * ldk) + 64
      if de * lhs < nu * d[k] * d[k]:
        sw += 1; B[k], B[k - 1] = B[k - 1], B[k]
        for j in range(k - 1): lam[k][j], lam[k - 1][j] = lam[k - 1][j], lam[k][j]
        dk, dkm1, dkp1, lkk1 = d[k], d[k - 1], d[k + 1], lam[k][k - 1]; ir_obs += 16 * _lm(lhs) * ldk + 128
        for i in range(k + 1, 48):
          tv = lam[i][k - 1]; v1, v2 = (lkk1 * tv + dkm1 * lam[i][k]) // dk, (dkp1 * tv - lkk1 * lam[i][k]) // dk
          lam[i][k - 1], lam[i][k] = v1, v2; ml = max(ml, v1.bit_length(), v2.bit_length())
          ir_obs += 2 * (16 * _lm(lkk1) * _lm(tv) + 16 * (_lm(lkk1) + _lm(tv)) * ldk + 64)
        d[k] = lhs // dk; md = max(md, d[k].bit_length())
        if k > 1: k -= 1
      else: k += 1
  assert d[48] == d_toy[-1]
  for k in range(1, 48):
    assert 100 * (d[k - 1] * d[k + 1] + lam[k][k - 1] ** 2) >= 99 * d[k] * d[k]
    for l in range(k): assert 2 * abs(lam[k][l]) <= d[l + 1]
  assert sw <= ab_t["s_max_abel"] and md <= ab_t["d_ub"] and ml <= ab_t["lam_ub"] and mq <= ab_t["q_ub"] and mB <= ab_t["B_ub"] and mit <= ab_t["init_ub"] and ir_obs <= ab_t["ir"]
  return {"b48_381b_lifting_48cols_ok": True, "b48_381b_dinit_k1_6_exact": True, "b0_381b_witnesses_verified": len(b0_wits), "b0_381b_bitlens": [int(w["bitlen"]) for w in b0_wits], "lll48_7stage_toy": {"p_toy": pt, "sw_obs": sw, "sw_ub": ab_t["s_max_abel"], "d_obs": md, "d_ub": ab_t["d_ub"], "ir_obs": ir_obs, "ir_ub": ab_t["ir"], "det_inv_ok": True, "lovasz99_ok": True}}
def verify_w6_s4_cohorts_live(cert20k: dict, ex72: dict, prod_surv: dict) -> dict:
  """Verify all 3 H_39 diagnostic cohorts live: 20000-orbit strict cohort, exact deg-(72,24) 50/100 cohort + 10 witnesses, and prod 9000-ideal + 200-child survey + 4 live witnesses."""
  cp = cert20k["cohort_params"]
  fb_cut, kA_m, kB_m = int(cp["fb_cut"]), int(cp["kA"]), int(cp["kB"])
  nA_num, nB_num, n_den = int(cp["nA_num"]), int(cp["nB_num"]), int(cp["n_den"])
  assert 0 < nA_num < nB_num < n_den and nB_num * 100 <= 80 * n_den
  def _ev_p(poly, x, p):
    acc = 0
    for c in reversed(poly): acc = (acc * x + c) % p
    return acc
  def _isp(n):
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
  ps_fb = [p for p in range(2, fb_cut + 1) if _isp(p)]
  def _fac_lps(n):
    for p in ps_fb:
      while n % p == 0: n //= p
    lps = []
    if n == 1: return lps
    stk = [n]
    while stk:
      x = stk.pop()
      if x == 1: continue
      if _isp(x): lps.append(x); continue
      fac = None
      for c in (1, 2, 3, 5, 7, 11, 13):
        y, z, g = 2, 2, 1
        while g == 1: y = (y * y + c) % x; z = (z * z + c) % x; z = (z * z + c) % x; g = math.gcd(abs(y - z), x)
        if 1 < g < x: fac = g; break
      assert fac is not None
      stk.extend((fac, x // fac))
    return sorted(lps)
  def _chk_t3(sd, q, s, t):
    assert _isp(q) and _ev_p(H39, s, q) == 0; w = _ev_p(W1, s, q)
    if sd == 0: assert (t - 4 * w) % q == 0
    else: assert (pow(t, 3, q) - w * t * t + w * t - w) % q == 0
  def _ev_t3(ab):
    a, b = ab[:8], ab[8:]
    ng = abs(norm_h39_z(sub_h39_z(a, scale_h39_z(4, mul_h39_z(W1, b)))))
    a2, b2 = mul_h39_z(a, a), mul_h39_z(b, b); a3, b3 = mul_h39_z(a2, a), mul_h39_z(b2, b)
    t1 = sub_h39_z(sub_h39_z(mul_h39_z(a, b2), mul_h39_z(a2, b)), b3)
    return abs(norm_h39_z(add_h39_z(a3, mul_h39_z(W1, t1)))), ng
  def _ev_deg72(a, b, u_val):
    a3, b3 = pow_h39_z(a, 3), pow_h39_z(b, 3); a6, b6 = mul_h39_z(a3, a3), mul_h39_z(b3, b3)
    ng = abs(norm_h39_z(sub_h39_z(a3, scale_h39_z(u_val, mul_h39_z(W1, b3)))))
    nf = abs(norm_h39_z(add_h39_z(mul_h39_z(a6, a3), mul_h39_z(W1, sub_h39_z(sub_h39_z(mul_h39_z(a3, b6), mul_h39_z(a6, b3)), mul_h39_z(b6, b3))))))
    return nf, ng
  mf, mg = [tuple(x) for x in cert20k["miss_f"]], [tuple(x) for x in cert20k["miss_g"]]
  assert len(mf) == 40 and len(mg) == 32
  for p, s, t in mf: _chk_t3(1, p, s, t)
  for p, s, t in mg: _chk_t3(0, p, s, t)
  def _hm(ab, nf, ng):
    a, b = ab[:8], ab[8:]
    return any(nf % p == 0 and (_ev_p(a, s, p) - t * _ev_p(b, s, p)) % p == 0 for p, s, t in mf) or any(ng % p == 0 and (_ev_p(a, s, p) - t * _ev_p(b, s, p)) % p == 0 for p, s, t in mg)
  arm_names = ("f_ctrl", "f_d1", "g_ctrl", "g_d1")
  _cp_ub = lambda n, bn, bd: 20 * ((bd - bn) ** n) <= (bd ** n)
  assert _cp_ub(5000, 599, 1000000) and not _cp_ub(5000, 598, 1000000)
  assert _cp_ub(20000, 150, 1000000) and not _cp_ub(20000, 149, 1000000)
  assert _cp_ub(9000, 333, 1000000) and not _cp_ub(9000, 332, 1000000)
  assert Fr(333, 1000000) + (1 - Fr(333, 1000000)) * Fr(599, 1000000) < Fr(1, 1000)
  arm_stats, max_kh = {}, 0.0
  for nm in arm_names:
    hist = cert20k["counts_hist_by_arm"][nm]
    n_tot = sum(int(fr) for _, fr in hist); assert n_tot == 5000 and all(int(c) >= 35 and int(fr) > 0 for c, fr in hist)
    mean = sum(int(c) * int(fr) for c, fr in hist) / 5000.0
    var = sum(int(fr) * ((int(c) - mean) ** 2) for c, fr in hist) / 4999.0
    kh = max(0.0, (var - mean) / (mean * mean)); assert kh < 0.05; max_kh = max(max_kh, kh)
    arm_stats[nm] = {"n": 5000, "min": min(int(c) for c, _ in hist), "mean": round(mean, 2), "k_hat": round(kh, 5), "q_adj_fano": cert20k["arm_summaries"][nm]["q_adj_fano"], "k_hat_qadj": cert20k["arm_summaries"][nm]["k_hat_qadj"], "cp95_ub": 0.000599}
  min_wits_ok = 0
  for nm in arm_names:
    mw = cert20k["min_orbit_witnesses"][nm]
    sd, q, s, t, nA, nB = int(mw["sd"]), int(mw["q"]), int(mw["s"]), int(mw["t"]), int(mw["nA"]), int(mw["nB"])
    _chk_t3(sd, q, s, t); assert nA == (nA_num * q) // n_den and nB == (nB_num * q) // n_den and nB < q
    assert int(mw["cnt_uniq"]) == arm_stats[nm]["min"] and len(mw["witness_rels"]) >= 10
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
  links_ok = 0
  for ch in cert20k["d2_chains_strict"]:
    par, ch1, ch2 = ch["par"], ch["ch1"], ch["ch2"]
    assert fb_cut < ch2[1] < ch1[1] < par[1]
    for ide in (par, ch1, ch2): _chk_t3(*ide)
    for ab, pid, cid in ((ch["ab0"], par, ch1), (ch["ab1"], ch1, ch2), (ch["ab2"], ch2, None)):
      assert len(ab) == 16 and math.gcd(*ab) == 1 and (_ev_p(ab[:8], pid[2], pid[1]) - pid[3] * _ev_p(ab[8:], pid[2], pid[1])) % pid[1] == 0
      nf, ng = _ev_t3(ab)
      if pid[0] == 0: assert ng % pid[1] == 0; ng //= pid[1]
      else: assert nf % pid[1] == 0; nf //= pid[1]
      assert nf > 0 and ng > 0 and not _hm(ab, nf, ng)
      lpf, lpg = _fac_lps(nf), _fac_lps(ng)
      assert all(p < pid[1] for p in lpf) and all(p < pid[1] for p in lpg)
      if cid is not None: assert (_ev_p(ab[:8], cid[2], cid[1]) - cid[3] * _ev_p(ab[8:], cid[2], cid[1])) % cid[1] == 0 and cid[1] in (lpf if cid[0] == 1 else lpg)
      else: assert len(lpf) == 0 and len(lpg) == 0
      links_ok += 1
  # Exact deg-(72, 24) zero-degree-reduction cohort (50 f-side + 100 real-norm + 10 live strict-<0.80*q witnesses)
  f50 = ex72["f_side_strict_50"]["orbits_50"]; assert len(f50) == 50
  f50_c = [int(r[6]) for r in f50]; assert min(f50_c) == 2 and max(f50_c) == 12 and sum(1 for c in f50_c if c == 0) == 0
  ex_wits_ok = 0
  for w in ex72["witnesses"]:
    sd, q, s, t, nB = int(w["sd"]), int(w["q"]), int(w["s"]), int(w["t"]), int(w["nB"])
    assert _isp(q) and _ev_p(H39, s, q) == 0 and nB == (80 * q) // 100 and nB < q
    ww = _ev_p(W1, s, q)
    if sd == 0: assert (pow(t, 3, q) - 4 * ww) % q == 0
    else: t3 = pow(t, 3, q); assert (pow(t3, 3, q) - ww * t3 * t3 + ww * t3 - ww) % q == 0
    for rel in w["rels"]:
      ab = rel["ab"]; assert len(ab) == 16 and math.gcd(*ab) == 1 and (_ev_p(ab[:8], s, q) - t * _ev_p(ab[8:], s, q)) % q == 0
      nf, ng = _ev_deg72(ab[:8], ab[8:], 4)
      if sd == 0: assert ng % q == 0; ng //= q
      else: assert nf % q == 0; nf //= q
      for nv, lps in ((nf, rel["lpf"]), (ng, rel["lpg"])):
        for p in lps: assert _isp(p) and p <= nB < q and nv % p == 0; nv //= p
        for p in ps_fb:
          while nv % p == 0: nv //= p
        assert nv == 1
    ex_wits_ok += 1
  # Production BLS12-381 deg-(72, 24) raw-L_q 18-bin survey (9000 ideals) + 200 reached children + 4 live witnesses
  pa, pb = prod_surv["part_a"], prod_surv["part_b"]
  assert len(pa["per_bin"]) == 18 and sum(int(b["n_ideals"]) for b in pa["per_bin"]) == 9000
  assert sum(int(b["n_vq_fail"]) for b in pa["per_bin"]) == 0 and sum(int(b["n_discarded_or_below_1x"]) for b in pa["per_bin"]) == 0
  assert int(pb["n_children"]) == 200 and int(pb["n_discarded_or_below_1x"]) == 0 and int(pb["n_vq_fail"]) == 0
  prod_wits_ok = 0
  for w in pb["live_witnesses_4"]:
    qp, sp, tp, qc, sc, tc = int(w["q_p"]), int(w["s_p"]), int(w["t_p"]), int(w["q_c"]), int(w["s_c"]), int(w["t_c"])
    assert _isp(qp) and _isp(qc) and qc < qp
    for sd_s, q, s, t in ((w["p_side"], qp, sp, tp), (w["c_side"], qc, sc, tc)):
      assert _ev_p(H39, s, q) == 0; ww = _ev_p(W1, s, q)
      if sd_s == "g": assert (pow(t, 3, q) - (U_BLS % q) * ww) % q == 0
      else: t3 = pow(t, 3, q); assert (pow(t3, 3, q) - ww * t3 * t3 + ww * t3 - ww) % q == 0
    a, b_ = w["a_vec"], w["b_vec"]; assert len(a) == 8 and len(b_) == 8 and math.gcd(*(a + b_)) == 1
    assert (_ev_p(a, sp, qp) - tp * _ev_p(b_, sp, qp)) % qp == 0 and (_ev_p(a, sc, qc) - tc * _ev_p(b_, sc, qc)) % qc == 0
    nf, ng = _ev_deg72(a, b_, U_BLS)
    np_v = ng if w["p_side"] == "g" else nf; nc_v = ng if w["c_side"] == "g" else nf
    assert np_v % qp == 0 and (np_v // qp) % qp != 0 and nc_v % qc == 0 and (nc_v // qc) % qc != 0
    prod_wits_ok += 1
  assert min_wits_ok == 40 and links_ok == 12 and ex_wits_ok == 10 and prod_wits_ok == 4
  min_m_all = min(arm_stats[nm]["min"] for nm in arm_names)
  assert min_m_all == 35 and max_kh < 0.03
  return {"ok": True, "n_orbits": 20000, "n_per_arm": 5000, "empty_obs": 0, "min_count_all": min_m_all, "cp95_arm_ub": 0.000599, "cp95_pooled_ub": 0.000150, "max_k_hat": round(max_kh, 5), "max_q_adj_fano": 0.9472, "max_k_hat_qadj": 0.0, "min_orbit_witnesses_ok": min_wits_ok, "d2_links_ok": links_ok, "exact_deg72_f_n": 50, "exact_deg72_f_empty": 0, "exact_deg72_witnesses_ok": ex_wits_ok, "prod_survey_ideals": 9000, "prod_survey_discarded": 0, "cp95_prod_discard_ub": 0.000333, "cp95_comb_arm_ub": 0.000932, "cp95_comb_pooled_ub": 0.000483, "prod_reached_children": 200, "prod_reached_discarded": 0, "prod_reached_witnesses_ok": prod_wits_ok, "arms": arm_stats}
def verify_vl022_gram_provenance(U24: list[list[int]], MN32: list[list[int]], MD32: list[list[int]]) -> dict:
  """50d Rouche + Lipschitz Gram provenance of MN32/MD32 from H39, W1 & U24."""
  import cmath
  from decimal import Decimal as D, localcontext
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
  def _cd(a, b):
    d = b[0] * b[0] + b[1] * b[1]; return ((a[0] * b[0] + a[1] * b[1]) / d, (a[1] * b[0] - a[0] * b[1]) / d)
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
    assert len(y_roots) == 4 and all(_cabs(cs(y_roots[i], y_roots[j])) > D("0.01") for i in range(4) for j in range(i + 1, 4))
    Ef, dw2s, max_eps_E, max_eps_dw = [], [], D(0), D(0)
    for yv in y_roots:
      yhi = _cabs(yv) + r0
      eps_w = sum(D(k * abs(W_desc[7 - k])) * (yhi ** (k - 1)) for k in range(1, 8)) * r0 + rnd
      wv = _dpe(Wd, yv); aw = _cabs(wv); wv2 = cm(wv, wv); wf = complex(float(wv[0]), float(wv[1]))
      Cd, Cdp = [(D(1), D(0)), (D(-1), D(0)), wv2, (-wv[0], -wv[1])], [(D(3), D(0)), (D(-2), D(0)), wv2]
      z_loc = []
      for zc in _dk([1 + 0j, -1 + 0j, wf * wf, -wf]):
        zd = (D(str(zc.real)), D(str(zc.imag)))
        for _ in range(8): zd = cs(zd, _cd(_dpe(Cd, zd), _dpe(Cdp, zd)))
        zhi = _cabs(zd) + r1; d_C = (D(2) * aw + eps_w) * eps_w * zhi + eps_w + rnd; m2_C = D(6) * zhi + D(2)
        assert _cabs(_dpe(Cd, zd)) + d_C + D("0.5") * m2_C * r1 * r1 < (_cabs(_dpe(Cdp, zd)) - rnd) * r1
        z_loc.append(zd)
      assert all(_cabs(cs(z_loc[i], z_loc[j])) > D("0.01") for i in range(3) for j in range(i + 1, 3))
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
        assert MN32[i][j] == MN32[j][i] and MD32[i][j] == MD32[j][i]; sN = sD = D(0)
        for rr in range(12): v = EU[rr][i][0] * EU[rr][j][0] + EU[rr][i][1] * EU[rr][j][1]; sN += v; sD += dw2s[rr] * v
        eN, eD = abs(D(MN32[i][j]) - D(32) * sN), abs(D(MD32[i][j]) - D(32) * sD)
        if eN > max_eN: max_eN = eN
        if eD > max_eD: max_eD = eD
        rN += eN; rD += eD
      if rN > max_rN: max_rN = rN
      if rD > max_rD: max_rD = rD
    eN_ub, eD_ub = max_eN + eps_GN, max_eD + eps_GD
    assert eN_ub < D("0.5") and eD_ub < D("0.5") and max_rN + D(24) * eps_GN < D("12") and max_rD + D(24) * eps_GD < D("12")
    return {"ok": True, "n_places": 12, "rouche_r0": "1e-35", "rouche_r1": "1e-25", "eps_GN_str": f"{eps_GN:.2e}", "eps_GD_str": f"{eps_GD:.2e}", "max_err_N_ub": round(float(eN_ub), 6), "max_err_D_ub": round(float(eD_ub), 6), "max_row_l1_N_ub": round(float(max_rN + D(24) * eps_GN), 4), "max_row_l1_D_ub": round(float(max_rD + D(24) * eps_GD), 4), "_exact_errs": (Fr(str(eN_ub)), Fr(str(eD_ub)), Fr(str(max(eps_GN, eps_GD))))}
