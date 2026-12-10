"""verify_stage3_hx.py — Stage-3 Direct-Fold BW, SGE ladder, RAM, CRT, S4 cohorts & interactive hx_analogue/filtsim_z12."""
from __future__ import annotations
import bisect
import collections
import json
import math
import random
import sys
from fractions import Fraction as Fr
from audit_algebra import (
  H39, NTT3_PRIMES, NTT4_PRIMES, R_BLS, U_BLS, W1,
  add_h39_z, mul_h39_z, norm_h39_z, scale_h39_z, sub_h39_z, pow_h39_z,
)
from certify_bounds import verify_sge_unselected_mod_rbls_live, verify_w6_s4_cohorts_live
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
  """Black-box Direct-Fold Block Wiedemann with disjoint-block X and shifted RHS Y = [S_k + A_fold Z_k] (unconditional H-X given H-R)."""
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
    Z_sh = [[rng.randrange(1, q) for _ in range(N)] for _ in range(s_sm)]
    AZ = [apply_A_fold(col) for col in Z_sh]
    Y_sh = [[(S_fold[i][k] + AZ[k][i]) % q for i in range(N)] for k in range(s_sm)]
    X = _disjoint_block_X(N, m_blk, q, rng)
    cur = [list(col) for col in Y_sh]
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
    def _mul_YF(Fj: list[list[int]]) -> list[list[int]]:
      return [[sum(Y_sh[t][i] * Fj[t][c] for t in range(s_sm)) % q for i in range(N)] for c in range(s_sm)]
    W = _mul_YF(F_mats[-1])
    for j in range(d_ex - 2, -1, -1):
      W = [apply_A_fold(col) for col in W]; YF = _mul_YF(F_mats[j])
      W = [[(W[c][i] + YF[c][i]) % q for i in range(N)] for c in range(s_sm)]
    V = [[(W[c][i] + Z_sh[c][i]) % q for i in range(N)] for c in range(s_sm)]
    if all(all((apply_A_fold(V[c])[i] + S_fold[i][c]) % q == 0 for i in range(N)) for c in range(s_sm)):
      return V, bb_calls[0], attempt
  raise AssertionError("Disjoint-block X shifted-RHS Direct-Fold BW did not converge")
def _pm_mul(A: list, B: list, q: int, cap: int) -> list:
  r, k, c = len(A), len(B), len(B[0])
  out = [[[0] * cap for _ in range(c)] for _ in range(r)]
  for i in range(r):
    for t in range(k):
      at = A[i][t]; la = len(at)
      while la and at[la - 1] == 0: la -= 1
      if not la: continue
      for j in range(c):
        bt = B[t][j]; lb = len(bt)
        while lb and bt[lb - 1] == 0: lb -= 1
        if not lb: continue
        oj = out[i][j]
        for da in range(la):
          av = at[da]
          if av:
            for db in range(min(lb, cap - da)): oj[da + db] = (oj[da + db] + av * bt[db]) % q
  for i in range(r):
    for j in range(c):
      v = out[i][j]
      while len(v) > 1 and v[-1] == 0: v.pop()
  return out
def _pm_basis(Fp: list, d: int, sh: list[int], q: int) -> tuple[list, list[int]]:
  if d == 1:
    m, nc = len(Fp), len(Fp[0])
    P = [[[0] for _ in range(nc)] for _ in range(nc)]; ns = list(sh); br: dict[int, tuple] = {}
    for j in sorted(range(nc), key=lambda x: (sh[x], x)):
      v = [Fp[i][j][0] % q if Fp[i][j] else 0 for i in range(m)]; comb = {j: 1}
      for pr in sorted(br):
        if v[pr]:
          pv, pc = br[pr]; fac = v[pr]
          for i in range(m): v[i] = (v[i] - fac * pv[i]) % q
          for k, cv in pc.items(): comb[k] = (comb.get(k, 0) - fac * cv) % q
      nz = next((i for i in range(m) if v[i]), None)
      if nz is None:
        for k in range(nc): P[k][j] = [comb.get(k, 0) % q]
      else:
        inv = pow(v[nz], -1, q); v = [(x * inv) % q for x in v]; comb = {k: (cv * inv) % q for k, cv in comb.items()}
        br[nz] = (v, comb)
        for k in range(nc): P[k][j] = [0, 1] if k == j else [0]
        ns[j] += 1
    return P, ns
  d1 = d // 2; d2 = d - d1
  P1, s1 = _pm_basis([[c[:d1] for c in row] for row in Fp], d1, sh, q)
  FP = _pm_mul(Fp, P1, q, d)
  P2, s2 = _pm_basis([[c[d1:d] if len(c) > d1 else [0] for c in row] for row in FP], d2, s1, q)
  return _pm_mul(P1, P2, q, d + 1), s2
def _bw_pm_solve_m12_n8(apply_B, S_in: list[list[int]], N: int, q: int, rng: random.Random, m_blk: int = 12, n_blk: int = 8, use_shift: bool = True) -> dict:
  s_sm = len(S_in[0]); k_dep = (N + n_blk - 1) // n_blk; l_dep = (N + m_blk - 1) // m_blk; d_ord = k_dep + l_dep + 2
  Z = [[rng.randrange(1, q) for _ in range(N)] for _ in range(n_blk)]
  BZ = [apply_B(col) for col in Z]
  Y = [[((S_in[i][k] + BZ[k][i]) if use_shift else S_in[i][k]) % q for i in range(N)] for k in range(s_sm)] + BZ[s_sm:]
  X = _disjoint_block_X(N, m_blk, q, rng)
  seq, cur = [], [list(c) for c in Y]
  for t in range(d_ord):
    seq.append([[sum(X[r][i] * cur[c][i] for i in range(N)) % q for c in range(n_blk)] for r in range(m_blk)])
    if t + 1 < d_ord: cur = [apply_B(c) for c in cur]
  F_aug = [[[seq[t][r][c] for t in range(d_ord)] for c in range(n_blk)] + [[(q - 1) if r == j else 0] for j in range(m_blk)] for r in range(m_blk)]
  Pb, sh = _pm_basis(F_aug, d_ord, [0] * n_blk + [1] * m_blk, q)
  sel = sorted(range(n_blk + m_blk), key=lambda j: (sh[j], j))[:n_blk]; djs = [sh[c] for c in sel]; Dmax = max(djs)
  L0 = [[(Pb[r][sel[j]][djs[j]] if djs[j] < len(Pb[r][sel[j]]) else 0) for j in range(n_blk)] for r in range(n_blk)]
  L0_inv = _mat_inv_mod(L0, q)
  if L0_inv is None: return {"ok": False, "djs": djs, "Dmax": Dmax, "k_dep": k_dep, "l_dep": l_dep}
  G_t = [[[sum((Pb[r][sel[u]][djs[u] - t] if 0 <= djs[u] - t < len(Pb[r][sel[u]]) else 0) * L0_inv[u][c] for u in range(n_blk)) % q for c in range(s_sm)] for r in range(n_blk)] for t in range(Dmax + 1)]
  def _mYG(Gt): return [[sum(Y[r][i] * Gt[r][c] for r in range(n_blk)) % q for i in range(N)] for c in range(s_sm)]
  W = _mYG(G_t[Dmax])
  for t in range(Dmax - 1, 0, -1):
    W = [apply_B(col) for col in W]; YG = _mYG(G_t[t]); W = [[(W[c][i] + YG[c][i]) % q for i in range(N)] for c in range(s_sm)]
  V = [[((W[c][i] + Z[c][i]) if use_shift else W[c][i]) % q for i in range(N)] for c in range(s_sm)]
  ok = all(all((apply_B(V[c])[i] + S_in[i][c]) % q == 0 for i in range(N)) for c in range(s_sm))
  return {"ok": ok, "V": V, "djs": djs, "Dmax": Dmax, "k_dep": k_dep, "l_dep": l_dep}
def verify_direct_fold_4sm_bw_concealed_solver(N: int = 36, surplus: int = 6, s_sm: int = 4, q: int = 1_000_033, seed: int = 20261208) -> dict:
  """Concealed-kernel 4-SM Direct-Fold BW with m=12 > n=8 > s_sm=4 shifted Y=[S+BZ_1..4, BZ_5..8], recursive PM-Basis, 1-pass selector & zero-SM-lead negative control."""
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
  P_f = [[rng.randrange(1, q) for _ in range(surplus)] for _ in range(N)]
  D_r, bb_calls = [rng.randrange(1, q) for _ in range(N)], [0]
  def apply_B(x: list[int]) -> list[int]:
    bb_calls[0] += 1
    yb = [sum(M_bot[j][c] * x[c] for c in range(N)) % q for j in range(surplus)]
    return [((sum(M_top[i][c] * x[c] for c in range(N)) + sum(P_f[i][j] * yb[j] for j in range(surplus))) % q) * D_r[i] % q for i in range(N)]
  S_fold = [[((S_top[i][k] + sum(P_f[i][j] * S_bot[j][k] for j in range(surplus))) % q) * D_r[i] % q for k in range(s_sm)] for i in range(N)]
  pm_pos = _bw_pm_solve_m12_n8(apply_B, S_fold, N, q, rng, m_blk=12, n_blk=8, use_shift=True)
  assert pm_pos["ok"] and pm_pos["Dmax"] == pm_pos["k_dep"]
  V = pm_pos["V"]
  S_zero = [[0] * s_sm for _ in range(N)]
  pm_z_sh = _bw_pm_solve_m12_n8(apply_B, S_zero, N, q, rng, m_blk=12, n_blk=8, use_shift=True)
  pm_z_un = _bw_pm_solve_m12_n8(apply_B, S_zero, N, q, rng, m_blk=12, n_blk=8, use_shift=False)
  assert pm_z_sh["ok"] and pm_z_sh["Dmax"] == pm_z_sh["k_dep"] and pm_z_un["Dmax"] > pm_z_un["k_dep"] and pm_z_un["djs"][:s_sm] == [0] * s_sm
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
  return {"ok": True, "test_type": "concealed_kernel_pm_basis_m12_n8_s4", "disjoint_block_X": True, "shifted_rhs_Y_S_plus_BZ": True, "m_blk": 12, "n_blk": 8, "s_sm_cols": s_sm, "k_dep": pm_pos["k_dep"], "l_dep": pm_pos["l_dep"], "pm_degrees_pos": pm_pos["djs"], "zero_sm_shifted_dmax": pm_z_sh["Dmax"], "zero_sm_unshifted_deg_blowup": pm_z_un["Dmax"], "N": N, "surplus": surplus, "N_all": N_all, "q": q, "blackbox_a_fold_calls": bb_calls[0], "a_fold_never_materialized": True, "rank_R_sm_6x4": len(piv_r), "rank_MV_plus_S_full": rank_full, "hidden_line_recovered_exact": True, "prefold_residual_errors": 0}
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
    Z_sh = [[rng.randrange(1, q) for _ in range(N)] for _ in range(s_sm)]
    AZ = [apply_A_fold(col) for col in Z_sh]
    Y_sh = [[(S_fold[i][k] + AZ[k][i]) % q for i in range(N)] for k in range(s_sm)]
    m_blk, d_max = 4, (N + s_sm - 1) // s_sm
    X = _disjoint_block_X(N, m_blk, q, rng)
    cur = [list(col) for col in Y_sh]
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
    def _mul_YF_u(Fj: list[list[int]]) -> list[list[int]]:
      return [[sum(Y_sh[t][i] * Fj[t][c] for t in range(s_sm)) % q for i in range(N)] for c in range(s_sm)]
    W = _mul_YF_u(F_mats[-1])
    for j in range(d_max - 2, -1, -1):
      W = [apply_A_fold(col) for col in W]; YF = _mul_YF_u(F_mats[j])
      W = [[(W[c][i] + YF[c][i]) % q for i in range(N)] for c in range(s_sm)]
    V = [[(W[c][i] + Z_sh[c][i]) % q for i in range(N)] for c in range(s_sm)]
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
  h3_mult = float(s3.get("h3_mult", 2.5))
  env_12 = {
    "nc_cap": max(float(u27_w20["c_live_U_max"]), float(u28_w20["c_live_U_max"])) * h3_mult,
    "nsw_cap": max(float(u27_w20["N_sw_U_max"]), float(u28_w20["N_sw_U_max"])) * h3_mult,
    "W_row_cap": round(max(float(u27_w20["W_row_max"]), float(u28_w20["W_row_max"])) + 0.5, 2),
    "nonunit_ub": round(max(float(u27_w20["nonunit_max"]), float(u28_w20["nonunit_max"])) + 0.015, 4),
  }
  env_12_20 = {**env_12, "nc_cap": env_12["nc_cap"] * (2.0 / h3_mult), "nsw_cap": env_12["nsw_cap"] * (2.0 / h3_mult)}
  sel_w = str(s3.get("selected_W_tgt", "W20"))
  env_caps = env_12
  assert abs(env_caps["nc_cap"] - float(s3["nc_cap"])) < 1e-12 and abs(env_caps["nsw_cap"] - float(s3["nsw_cap"])) < 1e-12
  assert abs(env_caps["W_row_cap"] - float(s3["W_row_cap"])) < 1e-6 and abs(env_caps["nonunit_ub"] - float(s3["nonunit_ub"])) < 1e-6
  priced = price_stage3_point_live(float(op["log2_Up"]), float(op["exc"]), env_caps, int(s3["m"]), int(s3["n"]), int(s3["nbnd"]), fold_ir, float(s3["c_row_chi_charged"]))
  assert priced["la_u"] <= rows["linear_algebra"] and priced["gen_2m4_u"] <= rows["matrix_generator"]
  priced_20 = price_stage3_point_live(float(op["log2_Up"]), float(op["exc"]), env_12_20, int(s3["m"]), int(s3["n"]), 16, fold_ir, float(s3["c_row_chi_charged"]))
  df_cert = verify_direct_fold_4sm_bw_concealed_solver()
  unp_cert = verify_direct_fold_unplanted_algebraic_4sm(unp_bundle) if unp_bundle is not None else None
  peel_cert = verify_s3_klp_peel_and_missing_recon()
  ntt_cert = verify_ntt4_crt_headroom_and_mixed_radix()
  out = {
    "ok": True, "h3_mult": h3_mult, "peak_owner_eib": priced["peak_owner_eib"], "u28_priced_live": priced, "u27_u28_w20_h3_20_ref_live": priced_20, "filter_mode": 21,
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
def verify_unselected_two_sided_4sm_e2e() -> dict:
  """2-field live-sieved unselected real-4-SM two-sided NFS E2E (p0=1997/r0=499 & p0=907/r0=151):
  ZERO BSGS in matrix/solve, ZERO rank-based selection, genuine algebraic 4-SM cols, 10/10 BSGS each."""
  SP = [p for p in range(2, 2000) if p >= 2 and all(p % d for d in range(2, math.isqrt(p) + 1))]
  def _evp(poly, x):
    v = 0
    for c in reversed(poly): v = v * x + c
    return v
  def _evh(poly, a, b):
    d = len(poly) - 1; return sum(poly[i] * (a ** i) * (b ** (d - i)) for i in range(d + 1))
  fields_cfg = (
    (1997, 499, 564, [-9, -1, 1], {37}, [1, 2, -4, -1, 1], {3}, 175),
    (907, 151, 699, [-11, 3, 1], {53}, [1, -1, -4, 0, 1], {19, 103}, 175),
  )
  out_fields = []
  for p0, r0, m0, GP, ram_g, FP, ram_f, B_fb in fields_cfg:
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
      d = len(mp) - 1; o = [0] * (len(A) + len(B) - 1)
      for i, ai in enumerate(A):
        if ai:
          for j, bj in enumerate(B): o[i + j] += ai * bj
      for k in range(len(o) - 1, d - 1, -1):
        v = o[k] % r0sq
        if v:
          for j in range(d): o[k - d + j] -= v * mp[j]
      return [o[i] % r0sq for i in range(d)]
    def _sm(a, b, mp, eps):
      d = len(mp) - 1; r, bs = [1] + [0] * (d - 1), [a % r0sq, (-b) % r0sq] + [0] * (d - 2); e = eps
      while e:
        if e & 1: r = _pm(r, bs, mp)
        e >>= 1
        if e: bs = _pm(bs, bs, mp)
      r[0] = (r[0] - 1) % r0sq; assert all(x % r0 == 0 for x in r)
      return [(r[k] // r0) % r0 for k in range(1, d)]
    eg, ef = r0 ** 2 - 1, (r0 ** 4 - 1) * (r0 ** 2 + r0 + 1)
    rels, raw_M, raw_S = [], [], []
    for b in range(1, 130):
      for a in range(-280, 281):
        if a == 0 or math.gcd(abs(a), b) != 1 or (a - b * m0) % p0 == 0: continue
        ng = _evh(GP, a, b)
        if ng % r0 == 0: continue
        fg = _fs(ng, ram_g)
        if fg is None: continue
        nf = _evh(FP, a, b)
        if nf % r0 == 0: continue
        ff = _fs(nf, ram_f)
        if ff is None: continue
        rg, ok = [0] * len(g_o), True
        for p, e in fg.items():
          sv = 0
          for idx, t in gbp.get(p, ()):
            v = _hv(a, b, p, t, e, GP)
            if v: rg[idx] = v % r0; sv += v
          if sv != e: ok = False; break
        if not ok: continue
        rf = [0] * len(f_o)
        for p, e in ff.items():
          sv = 0
          for idx, t in fbp.get(p, ()):
            v = _hv(a, b, p, t, e, FP)
            if v: rf[idx] = (-v) % r0; sv += v
          if sv != e: ok = False; break
        if not ok: continue
        rels.append((a, b)); raw_M.append(rg + rf); raw_S.append(_sm(a, b, GP, eg) + [(-x) % r0 for x in _sm(a, b, FP, ef)])
    def _peel(ar, ac):
      ar, ac = list(ar), list(ac)
      while True:
        ch = False
        for c in list(ac):
          nz = [r for r in ar if raw_M[r][c] != 0]
          if len(nz) == 0: ac.remove(c); ch = True
          elif len(nz) == 1: ac.remove(c); ar.remove(nz[0]); ch = True
        if not ch: break
      return ar, ac
    tr, ac = _peel(range(len(rels) - 12), range(len(raw_M[0])))
    while len(tr) - len(ac) > 6:
      tr.remove(max(tr, key=lambda r: (sum(1 for c in ac if raw_M[r][c] != 0), r)))
      tr, ac = _peel(tr, ac)
    cl = len(ac); assert len(tr) == cl + 6
    Mu = [[raw_M[r][c] for c in ac] for r in tr]; Su = [raw_S[r] for r in tr]
    _, p_pre = _rref_mod(Mu, r0); _, p_ms = _rref_mod([m + s for m, s in zip(Mu, Su)], r0)
    assert p_pre == list(range(cl)) and len(p_ms) == cl + 3 and p_ms[:cl] == list(range(cl)) and all(p < cl + 4 for p in p_ms)
    rng = random.Random(20261209); Mt, Mb, St, Sb = Mu[:cl], Mu[cl:], Su[:cl], Su[cl:]
    V, bw_calls, bw_att = bw_disjoint_block_4sm_solve(Mt, Mb, St, Sb, r0, rng, m_blk=4)
    Rsm = [[(sum(Mb[j][c] * V[k][c] for c in range(cl)) + Sb[j][k]) % r0 for k in range(4)] for j in range(6)]
    Rr, pr = _rref_mod(Rsm, r0); assert len(pr) == 3
    fc = [k for k in range(4) if k not in set(pr)][0]; u_r = [0] * 4; u_r[fc] = 1
    for ri, pc in enumerate(pr): u_r[pc] = (-Rr[ri][fc]) % r0
    v_r = [sum(V[k][i] * u_r[k] for k in range(4)) % r0 for i in range(cl)]
    assert all((sum(m[j] * v_r[j] for j in range(cl)) + sum(s[k] * u_r[k] for k in range(4))) % r0 == 0 for m, s in zip(Mu, Su))
    cof = (p0 - 1) // r0; gen = next(pow(g, cof, p0) for g in range(2, 50) if pow(g, cof, p0) != 1)
    dl_tab = {pow(gen, k, p0): k for k in range(r0)}
    g_pos = {oc: i for i, oc in enumerate(ac) if oc < len(g_o)}; tr_ab = {rels[r] for r in tr}
    lam, ok_t = None, 0
    for a in range(1, 150):
      if ok_t >= 10: break
      if (a - m0) % p0 == 0 or (a, 1) in tr_ab: continue
      ng = _evh(GP, a, 1)
      if ng % r0 == 0: continue
      fg = _fs(ng, ram_g)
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
      dl_p = (dl_p + _sm(a, 1, GP, eg)[0] * u_r[0]) % r0
      dl_true = dl_tab[pow((a - m0) % p0, cof, p0)]
      if dl_true == 0: continue
      if lam is None: lam = (dl_true * pow(dl_p, -1, r0)) % r0
      assert (lam * dl_p) % r0 == dl_true; ok_t += 1
    assert ok_t == 10
    out_fields.append({"p0": p0, "r0": r0, "m0": m0, "live_sieved_two_sided_rels": len(rels), "c_live": cl, "surplus": 6, "rank_prefold": len(p_pre), "nullity_prefold": 0, "rank_prefold_with_4sm": len(p_ms), "disjoint_block_X_bw_calls": bw_calls, "disjoint_block_X_bw_attempt": bw_att, "prefold_residual_errors": 0, "independent_bsgs_targets_verified": f"{ok_t}/10"})
  return {"ok": True, "n_fields": len(out_fields), "bsgs_used_in_matrix_or_solve": False, "rank_based_selection_used": False, "real_algebraic_4sm_cols": True, "fields": out_fields}
def run_live_filtsim_z12(seed: int = 20261210, n_rels: int = 640, n_cols: int = 360) -> dict:
  """Real 1/p heavy-tail prime-ideal incidence + multi-pass Z[zeta_12] unit-pivot Markowitz (fm=21) + 4-rung same-matrix full-vs-proxy ladder (U=512..4096)."""
  U12 = ((1,0,0,0),(-1,0,0,0),(0,1,0,0),(0,-1,0,0),(0,0,1,0),(0,0,-1,0),(0,0,0,1),(0,0,0,-1),(-1,0,1,0),(1,0,-1,0),(0,-1,0,1),(0,1,0,-1))
  U12_S = set(U12)
  def _za(a, b): return (a[0]+b[0], a[1]+b[1], a[2]+b[2], a[3]+b[3])
  def _zm(a, b):
    t = [0] * 7
    for i in range(4):
      ai = a[i]
      if ai:
        for j in range(4): t[i + j] += ai * b[j]
    for k in range(6, 3, -1): t[k - 2] += t[k]; t[k - 4] -= t[k]
    return (t[0], t[1], t[2], t[3])
  U12_INV = {u: next(v for v in U12 if _zm(u, v) == (1, 0, 0, 0)) for u in U12}
  def _run_rung(U: int, rseed: int) -> dict:
    rng = random.Random(rseed); cdf, acc = [], 0.0
    for j in range(U): acc += 1.0 / (j + 4.0); cdf.append(acc)
    nr = int(1.65 * U); rels = []
    for _ in range(nr):
      row = {}
      for _k in range(6):
        c = min(U - 1, bisect.bisect_left(cdf, rng.random() * acc))
        if c not in row: row[c] = U12[rng.randrange(12)]
      while len(row) < 4:
        c = rng.randrange(U)
        if c not in row: row[c] = U12[rng.randrange(12)]
      rels.append(row)
    mid_deg = collections.Counter(c for row in rels for c in row if c >= U // 8)
    mcols = [c for c, _ in mid_deg.most_common()]
    omit15 = set(mcols[:max(1, int(0.15 * len(mcols)))])
    def _sge(in_rels: list[dict]) -> dict:
      act = {i: dict(r) for i, r in enumerate(in_rels) if r}
      lin = {i: {i: (1, 0, 0, 0)} for i in act}
      col2r: dict[int, set[int]] = collections.defaultdict(set)
      for rid, row in act.items():
        for c in row: col2r[c].add(rid)
      peeled = merged = 0
      def _peel():
        nonlocal peeled
        q1 = collections.deque(c for c, s in col2r.items() if len(s) == 1)
        while q1:
          c = q1.popleft()
          if len(col2r[c]) != 1: continue
          rid = next(iter(col2r[c]))
          if rid not in act: continue
          row = act.pop(rid); lin.pop(rid, None); peeled += 1
          for k in row:
            col2r[k].discard(rid)
            if len(col2r[k]) == 1: q1.append(k)
      _peel()
      for d_lim in (2, 3, 4, 5):
        for c in [c for c, s in col2r.items() if c >= U // 8 and 2 <= len(s) <= d_lim]:
          lv = col2r[c]
          if not (2 <= len(lv) <= d_lim): continue
          upivs = [r for r in lv if act[r][c] in U12_S and len(act[r]) <= 18]
          if not upivs: continue
          piv = min(upivs, key=lambda r: len(act[r]))
          if len(act[piv]) + (len(lv) - 1) > 26: continue
          p_row, p_lin = act.pop(piv), lin.pop(piv); iv = U12_INV[p_row[c]]
          for k in p_row: col2r[k].discard(piv)
          for r in list(lv):
            if r not in act: continue
            ur = act[r][c]; fac = _zm((-ur[0], -ur[1], -ur[2], -ur[3]), iv); nr_d, nl_d = act[r], lin[r]
            for k, v in p_row.items():
              nv = _za(nr_d.get(k, (0, 0, 0, 0)), _zm(fac, v))
              if nv == (0, 0, 0, 0):
                if k in nr_d: del nr_d[k]; col2r[k].discard(r)
              else:
                if k not in nr_d: col2r[k].add(r)
                nr_d[k] = nv
            for k, v in p_lin.items():
              nv = _za(nl_d.get(k, (0, 0, 0, 0)), _zm(fac, v))
              if nv == (0, 0, 0, 0): nl_d.pop(k, None)
              else: nl_d[k] = nv
            if not nr_d: del act[r]; del lin[r]
          merged += 1
        _peel()
      miss = 0
      for rid, row in list(act.items())[:64]:
        rb: dict[int, tuple[int, int, int, int]] = {}
        for oid, cf in lin[rid].items():
          for c, v in in_rels[oid].items(): rb[c] = _za(rb.get(c, (0, 0, 0, 0)), _zm(cf, v))
        if {k: v for k, v in rb.items() if v != (0, 0, 0, 0)} != row: miss += 1
      cl = sum(1 for c, s in col2r.items() if len(s) > 0); te = sum(len(r) for r in act.values())
      nu = sum(1 for r in act.values() for v in r.values() if v not in U12_S)
      return {"rows": len(act), "c_live": cl, "c_live_over_U": round(cl / U, 4), "peeled": peeled, "merged": merged, "missing_recon": miss, "mean_w": round(te / max(1, len(act)), 2), "nonunit_frac": round(nu / max(1, te), 4)}
    full = _sge(rels)
    prox = _sge([{c: v for c, v in row.items() if c not in omit15} for row in rels])
    assert full["missing_recon"] == 0 and prox["missing_recon"] == 0
    return {"U": U, "full_markowitz": full, "omit_top15_proxy": prox, "full_over_proxy_cols": round(full["c_live"] / max(1, prox["c_live"]), 4)}
  ladder = [_run_rung(u, seed + i) for i, u in enumerate((512, 1024, 2048, 4096))]
  assert all(r["full_markowitz"]["missing_recon"] == 0 for r in ladder) and ladder[-1]["full_markowitz"]["c_live_over_U"] < ladder[0]["full_markowitz"]["c_live_over_U"]
  top = ladder[-1]["full_markowitz"]
  return {"ok": True, "seed": seed, "incidence_law": "1/p_heavy_tail_prime_ideal", "fm": 21, "rungs_4_U512_4096": ladder, "surviving_rows": top["rows"], "z12_unit_merged": top["merged"], "missing_recon": 0, "mean_row_weight": top["mean_w"], "nonunit_frac": top["nonunit_frac"]}
def run_live_hx_and_filtsim_z12(seed: int = 20261210, mode: str = "both", N: int = 36, n_rels: int = 640) -> dict:
  out: dict[str, object] = {"ok": True, "seed": seed, "mode": mode}
  if mode in ("hx_analogue", "both"):
    out["hx_analogue"] = verify_direct_fold_4sm_bw_concealed_solver(N=N, surplus=6, s_sm=4, q=1_000_033, seed=seed)
  if mode in ("filtsim_z12", "both"):
    out["filtsim_z12"] = run_live_filtsim_z12(seed=seed, n_rels=n_rels, n_cols=max(120, (n_rels * 9) // 16))
  return out
if __name__ == "__main__":
  raw = sys.stdin.read().strip(); inp = json.loads(raw) if raw else {}
  mode = str(inp.get("mode", "both")); seed = int(inp.get("seed", 20261210))
  N = int(inp.get("N", 36)); n_rels = int(inp.get("n_rels", 640))
  assert mode in ("hx_analogue", "filtsim_z12", "both") and 16 <= N <= 64 and N % 4 == 0 and 200 <= n_rels <= 1200
  res = run_live_hx_and_filtsim_z12(seed=seed, mode=mode, N=N, n_rels=n_rels)
  print(json.dumps({"checks_ok": bool(res["ok"]), "summary": res}, separators=(",", ":")))
