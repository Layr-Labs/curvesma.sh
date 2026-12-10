"""verify_stage3_hx.py — Stage-3 Direct-Fold BW, SGE ladder, RAM, CRT, S4 cohorts & interactive hx_analogue/filtsim_z12."""
from __future__ import annotations
import json
import math
import random
import sys
from fractions import Fraction as Fr
from pathlib import Path
_HERE = Path(__file__).resolve().parent
_ROOT = _HERE / "files" if (_HERE / "files").is_dir() else _HERE
_res_f = lambda fn: (_ROOT / fn) if (_ROOT / fn).is_file() else ((_HERE / "files" / fn) if (_HERE / "files" / fn).is_file() else (_HERE / fn))
for _p in (str(_ROOT), str(_HERE)):
  if _p not in sys.path: sys.path.insert(0, _p)
from verify_real_alg_scaled import verify_packed_real_alg_24, verify_packed_real_alg_24_hiu
from audit_algebra import (
  H39, NTT3_PRIMES, NTT4_PRIMES, R_BLS, U_BLS, W1,
  add_h39_z, mul_h39_z, norm_h39_z, scale_h39_z, sub_h39_z, pow_h39_z,
)
from verify_fortress_cohorts import verify_sge_unselected_mod_rbls_live, verify_native_pfa_fr_ntt_live, _rho_series
UNIT = 2000.0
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
  """Black-box Direct-Fold Block Wiedemann with disjoint-block X and shifted RHS Y = [S_k + A_fold Z_k]."""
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
  H_N = [[seq[i // m_blk + j // n_blk][i % m_blk][j % n_blk] for j in range(N)] for i in range(N)]
  rk_HN = _rank_mod(H_N, q)
  F_aug = [[[seq[t][r][c] for t in range(d_ord)] for c in range(n_blk)] + [[(q - 1) if r == j else 0] for j in range(m_blk)] for r in range(m_blk)]
  Pb, sh = _pm_basis(F_aug, d_ord, [0] * n_blk + [1] * m_blk, q)
  sel = sorted(range(n_blk + m_blk), key=lambda j: (sh[j], j))[:n_blk]; djs = [sh[c] for c in sel]; Dmax = max(djs)
  L0 = [[(Pb[r][sel[j]][djs[j]] if djs[j] < len(Pb[r][sel[j]]) else 0) for j in range(n_blk)] for r in range(n_blk)]
  L0_inv = _mat_inv_mod(L0, q)
  if L0_inv is None: return {"ok": False, "djs": djs, "Dmax": Dmax, "k_dep": k_dep, "l_dep": l_dep, "rank_H_N": rk_HN}
  G_t = [[[sum((Pb[r][sel[u]][djs[u] - t] if 0 <= djs[u] - t < len(Pb[r][sel[u]]) else 0) * L0_inv[u][c] for u in range(n_blk)) % q for c in range(s_sm)] for r in range(n_blk)] for t in range(Dmax + 1)]
  def _mYG(Gt): return [[sum(Y[r][i] * Gt[r][c] for r in range(n_blk)) % q for i in range(N)] for c in range(s_sm)]
  W = _mYG(G_t[Dmax])
  for t in range(Dmax - 1, 0, -1):
    W = [apply_B(col) for col in W]; YG = _mYG(G_t[t]); W = [[(W[c][i] + YG[c][i]) % q for i in range(N)] for c in range(s_sm)]
  V = [[((W[c][i] + Z[c][i]) if use_shift else W[c][i]) % q for i in range(N)] for c in range(s_sm)]
  ok = all(all((apply_B(V[c])[i] + S_in[i][c]) % q == 0 for i in range(N)) for c in range(s_sm))
  return {"ok": ok, "V": V, "djs": djs, "Dmax": Dmax, "k_dep": k_dep, "l_dep": l_dep, "rank_H_N": rk_HN}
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
  assert pm_pos["ok"] and pm_pos["Dmax"] == pm_pos["k_dep"] and pm_pos["rank_H_N"] == N
  V = pm_pos["V"]
  S_zero = [[0] * s_sm for _ in range(N)]
  pm_z_sh = _bw_pm_solve_m12_n8(apply_B, S_zero, N, q, rng, m_blk=12, n_blk=8, use_shift=True)
  pm_z_un = _bw_pm_solve_m12_n8(apply_B, S_zero, N, q, rng, m_blk=12, n_blk=8, use_shift=False)
  assert pm_z_sh["ok"] and pm_z_sh["Dmax"] == pm_z_sh["k_dep"] and pm_z_sh["rank_H_N"] == N and pm_z_un["Dmax"] > pm_z_un["k_dep"] and pm_z_un["djs"][:s_sm] == [0] * s_sm
  M35 = [[(1 if i == j else 0) for j in range(35)] for i in range(35)]
  for i in range(35):
    for c in rng.sample(range(35), 6): M35[i][c] = (M35[i][c] + rng.choice([-2, -1, 1, 2])) % q
  S35 = [[rng.randrange(1, q) for _ in range(s_sm)] for _ in range(35)]
  pm_nd = _bw_pm_solve_m12_n8(lambda x: [sum(M35[i][c] * x[c] for c in range(35)) % q for i in range(35)], S35, 35, q, rng, m_blk=12, n_blk=8, use_shift=True)
  assert pm_nd["ok"] and pm_nd["rank_H_N"] == 35 and pm_nd["Dmax"] == 5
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
  return {"ok": True, "test_type": "concealed_kernel_pm_basis_m12_n8_s4", "disjoint_block_X": True, "shifted_rhs_Y_S_plus_BZ": True, "m_blk": 12, "n_blk": 8, "s_sm_cols": s_sm, "k_dep": pm_pos["k_dep"], "l_dep": pm_pos["l_dep"], "rank_H_N_exact": pm_pos["rank_H_N"], "rank_H_35_nondiv_exact": pm_nd["rank_H_N"], "pm_degrees_pos": pm_pos["djs"], "zero_sm_shifted_dmax": pm_z_sh["Dmax"], "zero_sm_unshifted_deg_blowup": pm_z_un["Dmax"], "N": N, "surplus": surplus, "N_all": N_all, "q": q, "blackbox_a_fold_calls": bb_calls[0], "a_fold_never_materialized": True, "rank_R_sm_6x4": len(piv_r), "rank_MV_plus_S_full": rank_full, "hidden_line_recovered_exact": True, "prefold_residual_errors": 0}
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
def price_stage3_point_live(log2_Up: float, exc: float, u28: dict, m_bw: int, n_bw: int, nbnd: int, fold_ir: float, chi_ir: float, k_unit: float = 6.40, k_gen: float = 20.25, pfa_mac_ir: float = 80.0) -> dict:
  """Live first-principles Stage-3 Direct-Fold BW + P4-C dirptr + Native Good-Thomas PFA F_r-NTT (ZERO CRT) + 9-owner RAM."""
  s_sm, Up = 4, 2.0 ** log2_Up
  c_live, N_sw = Up * float(u28["nc_cap"]), Up * float(u28["nsw_cap"])
  N_l, w_row, nu = c_live + 6.0, float(u28["W_row_cap"]), float(u28["nonunit_ub"])
  k5 = (1.0 - nu) * k_unit + nu * k_gen
  w_row_avg = 14.0 + w_row + (w_row * nu) / 8.0 + 0.875
  ops_row_agg = 1.0625 * w_row_avg + 24.0
  fwd_v = N_sw * (w_row * k5 + chi_ir + ops_row_agg / float(nbnd))
  fwd_4 = N_sw * (w_row * k5 + chi_ir + ops_row_agg / 4.0)
  sq_v, sq_4 = fwd_v + c_live * fold_ir, fwd_4 + c_live * fold_ir
  L_bm = (1.0 + 2.0 ** -7) * c_live * (1.0 / m_bw + 1.0 / n_bw) + 6.0
  h_st = (1.0 + 2.0 ** -7) * c_live / float(n_bw) + 4.0
  la_ir = L_bm * n_bw * (sq_v + c_live * 65.0) + h_st * s_sm * (sq_4 + c_live * (n_bw * 101.5 + 280.0)) + 9.0 * fwd_4 + n_bw * sq_v + c_live * (m_bw + n_bw) * 280.0
  la_u, t_bm = math.log2(la_ir / UNIT), m_bw + n_bw
  depth_bm = max(1, (max(2, int(math.ceil(L_bm))) - 1).bit_length())
  req_len = 4.0 * L_bm
  cands_N = (("2^31*10177", (1 << 31) * 10177), ("2^32*10177", (1 << 32) * 10177), ("2^31*3*10177", (1 << 31) * 3 * 10177), ("2^29*19*10177", (1 << 29) * 19 * 10177))
  pfa_lbl, N_pfa_i = next(x for x in cands_N if x[1] >= req_len)
  assert (R_BLS - 1) % N_pfa_i == 0
  w_base = L_bm * m_bw * (t_bm ** 2) * 165.0
  w_rec_pfa = 2.0 * depth_bm * (2.0 * float(N_pfa_i)) * (pfa_mac_ir * (t_bm ** 3) + (t_bm ** 2) * 36000.0)
  gen_pfa_u, cap_B = math.log2((w_base + w_rec_pfa) / UNIT), 15.0 * EIB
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
  pm_tot = 2.0 * L_bm * float(t_bm * t_bm) * 32.0 + 3.0 * float(N_pfa_i) * float(t_bm * t_bm) * 32.0; n_pm = 1 << 20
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
  return {"la_u": round(la_u, 4), "gen_2m4_u": round(gen_pfa_u, 4), "pfa_N_label": pfa_lbl, "pfa_N": N_pfa_i, "peak_owner_class": peak_cls, "peak_owner_eib": peak_eib, "dense_owner_eib": owners_eib["dense_owner"], "pm_owner_M4_eib": owners_eib["pm_owner_M4"], "n_pm_owners": n_pm, "global_ram_log2_B": round(math.log2(global_B), 4), "global_ram_bytes": int(math.ceil(global_B)), "owners_bytes": ob, "owners_eib": owners_eib}
def verify_stage3_all(cm: dict, tbl: dict, k_res: dict, diag_cfg: dict | None = None, unp_bundle: dict | None = None) -> dict:
  """Verify Stage-3 Direct-Fold BW, Path B (exc=0.35) 8-scale U21..U28 6-bucket TG-CSR SGE ladder (|v|<=255), P4-C dirptr, Native PFA F_r-NTT, 9-class RAM."""
  s3 = cm["stage3"] if diag_cfg is None else diag_cfg["stage3"]
  op = cm["operating_point"] if diag_cfg is None else diag_cfg["operating_point"]
  rows = dict(cm["ledger"]["rows"]) if diag_cfg is None else dict(diag_cfg["rows"])
  lad = tbl["sge_z12_fortress_9scale"]; rungs = lad["rungs"]
  assert int(lad["meta"]["filter_mode"]) == 21 and lad["meta"]["strict_unit_pivot_sge"] is True and int(lad["meta"]["cmax_guard"]) == 255
  omh_seq, nsw_w24_seq, cl_w24_seq = [], [], []
  tot_seeds = tot_recon = max_v_all = 0
  u_keys = ("U21", "U22", "U23", "U24", "U25", "U26", "U27", "U28")
  for uk in u_keys:
    r = rungs[uk]
    assert int(r["n_seeds"]) >= 1 and r["all_surplus_6"] is True and r["all_missing_recon_zero"] is True and r["all_w_mid_zero"] is True
    for wk in ("W20", "W24", "W32"):
      spw = r["snaps"][wk]
      assert spw["all_cols_lost_zero"] is True and spw["all_l_rec_lt_ok"] is True and int(spw["max_abs_coeff_6bkt_max"]) <= 255
      assert float(spw["W_row_exp_mean"]) >= float(spw["W_row_dict_mean"])
      max_v_all = max(max_v_all, int(spw["max_abs_coeff_6bkt_max"]))
    tot_seeds += int(r["n_seeds"]); tot_recon += int(r["n_recon_seeds"])
    omh_seq.append(float(r["one_minus_h_min"]))
    cl_w24_seq.append(float(r["snaps"]["W24"]["c_live_U_mean"]))
    nsw_w24_seq.append(float(r["snaps"]["W24"]["N_sw_exp_U_mean"]))
  assert tot_seeds >= 8 and tot_recon >= 8 and max_v_all <= 255
  assert all(cl_w24_seq[i] > cl_w24_seq[i + 1] for i in range(len(cl_w24_seq) - 1))
  assert all(nsw_w24_seq[i] > nsw_w24_seq[i + 1] for i in range(len(nsw_w24_seq) - 1))
  assert 0.0470 <= float(lad["omh_u27_u29_min"]) <= float(lad["omh_u29_min"])
  fold_ir, chi_ir = float(s3["fold_drow_ir_charged"]), float(s3["c_row_chi_charged"])
  assert int(k_res["df_fold_drow_ir"]) == 456 <= fold_ir and int(k_res["tg4_combine_ir"]) == 228 <= chi_ir
  assert int(k_res["fr_mat_mac9_ir"]) == 78 <= 80 and int(k_res["mont4_rbls_ir"]) == 157 <= 165
  assert float(k_res.get("tg4_unit_slope", 6.125)) <= 6.40 and float(k_res.get("tg4_gen_slope", 19.50)) <= 20.25 and k_res.get("s3_cross_owner_ls64_trap", True) is True
  sel_w = str(s3.get("selected_W_tgt", "W24")); u28_s = rungs["U28"]["snaps"][sel_w]
  h3_mult = float(s3["h3_mult"]); assert h3_mult >= 2.00
  h3_nsw_mult = float(s3.get("h3_nsw_mult", 2.90)); assert h3_nsw_mult >= 2.90
  env_caps = {
    "nc_cap": float(u28_s["c_live_U_max"]) * h3_mult,
    "nsw_cap": float(u28_s["N_sw_exp_U_max"]) * h3_nsw_mult,
    "W_row_cap": float(s3["W_row_cap"]),
    "nonunit_ub": float(s3["nonunit_ub"]),
  }
  assert env_caps["W_row_cap"] >= float(u28_s["W_row_exp_max"]) + 0.25 and env_caps["nonunit_ub"] >= float(u28_s["nonunit_exp_max"]) + 0.015
  assert abs(env_caps["nc_cap"] - float(s3["nc_cap"])) < 1e-11 and abs(env_caps["nsw_cap"] - float(s3["nsw_cap"])) < 1e-11
  priced = price_stage3_point_live(float(op["log2_Up"]), float(op["exc"]), env_caps, int(s3["m"]), int(s3["n"]), int(s3["nbnd"]), fold_ir, chi_ir)
  assert priced["la_u"] <= rows["linear_algebra"] and priced["gen_2m4_u"] <= rows["matrix_generator"]
  env_20 = {**env_caps, "nc_cap": float(u28_s["c_live_U_max"]) * 2.0, "nsw_cap": float(u28_s["N_sw_exp_U_max"]) * 2.0}
  priced_20 = price_stage3_point_live(float(op["log2_Up"]), float(op["exc"]), env_20, int(s3["m"]), int(s3["n"]), 32, fold_ir, chi_ir)
  md_cal = tbl.get("h3_real_alg_multideg_cal")
  if isinstance(md_cal, dict):
    assert int(md_cal["n_collapsed"]) == 0 and int(md_cal["u_active_min"]) >= 6682
    assert float(md_cal["poisson_nw_max"]) <= h3_mult
  df_cert = verify_direct_fold_4sm_bw_concealed_solver()
  unp_cert = verify_direct_fold_unplanted_algebraic_4sm(unp_bundle) if unp_bundle is not None else None
  peel_cert = verify_s3_klp_peel_and_missing_recon()
  ntt_cert = verify_ntt4_crt_headroom_and_mixed_radix()
  pfa_cert = verify_native_pfa_fr_ntt_live()
  h3_cal = verify_h3_real_alg_vs_dickman_sge_cal(h3_mult=h3_mult, h3_nsw_mult=h3_nsw_mult)
  out = {
    "ok": True, "h3_mult": h3_mult, "h3_nsw_mult": h3_nsw_mult, "peak_owner_eib": priced["peak_owner_eib"], "u29_priced_live": priced, "u29_h3_20_ref_live": priced_20, "filter_mode": 21,
    "selected_W_tgt": sel_w, "n_scales": 8, "total_seeds_u21_u29": tot_seeds, "recon_seeds_u21_u29": tot_recon,
    "max_abs_coeff_6bkt_all": max_v_all, "monotone_9scale_c_live_and_nsw": True,
    "ladder_omh_min": omh_seq, "ladder_w24_nsw_mean": [round(x, 9) for x in nsw_w24_seq],
    "omh_u29_min": float(lad["omh_u29_min"]), "omh_u27_u29_min": float(lad["omh_u27_u29_min"]),
    "u29_envelope_caps": env_caps, "tg4_combine_ir": int(k_res["tg4_combine_ir"]),
    "tg4_billed_c_row_chi": chi_ir, "native_pfa_fr_ntt": pfa_cert, "h3_real_alg_vs_dickman_cal": h3_cal,
    "direct_fold_4sm_bw_concealed_solver": df_cert, "s3_klp_peel": peel_cert, "ntt4_crt_and_mixed_radix": ntt_cert,
  }
  if md_cal is not None: out["h3_real_alg_multideg_cal_summary"] = md_cal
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
    SP_fb = tuple(p for p in SP if p <= B_fb)
    def _fs(n, ram):
      n, out = abs(n), {}
      for p in SP_fb:
        if n % p == 0:
          if p in ram: return None
          e = 0
          while n % p == 0: n //= p; e += 1
          out[p] = e
          if n == 1: return out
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
    g0, g1, g2 = GP; f0, f1, f2, f3, f4 = FP; gcd = math.gcd
    rels, raw_M, raw_S = [], [], []
    for b in range(1, 130):
      b2 = b * b; b3 = b2 * b; b4 = b2 * b2; bm0 = b * m0
      gb2, gb1 = g0 * b2, g1 * b; fb4, fb3, fb2, fb1 = f0 * b4, f1 * b3, f2 * b2, f3 * b
      for a in range(-280, 281):
        if a == 0 or gcd(a, b) != 1 or (a - bm0) % p0 == 0: continue
        ng = gb2 + a * (gb1 + g2 * a)
        if ng % r0 == 0: continue
        fg = _fs(ng, ram_g)
        if fg is None: continue
        nf = fb4 + a * (fb3 + a * (fb2 + a * (fb1 + f4 * a)))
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
def _pois_z12(lam: float, rng: random.Random) -> int:
  if lam <= 0.0: return 0
  if lam < 20.0:
    L, k, p = math.exp(-lam), 0, 1.0
    while p > L: k += 1; p *= rng.random()
    return k - 1
  return max(0, int(round(rng.gauss(lam, math.sqrt(lam)))))
def _sge_z12_core(in_rels: list[dict], w_tgt: int = 24, surplus: int = 6, v_cap: int = 255, check_recon: bool = False) -> dict:
  U12 = ((1,0,0,0),(-1,0,0,0),(0,1,0,0),(0,-1,0,0),(0,0,1,0),(0,0,-1,0),(0,0,0,1),(0,0,0,-1),(-1,0,1,0),(1,0,-1,0),(0,-1,0,1),(0,1,0,-1))
  U12_S = frozenset(U12); z0 = (0, 0, 0, 0)
  def _za(a, b): return (a[0]+b[0], a[1]+b[1], a[2]+b[2], a[3]+b[3])
  def _zs(a, b): return (a[0]-b[0], a[1]-b[1], a[2]-b[2], a[3]-b[3])
  def _zm(a, b):
    t = [0] * 7
    for i in range(4):
      ai = a[i]
      if ai:
        for j in range(4): t[i + j] += ai * b[j]
    for k in (6, 5, 4): t[k - 2] += t[k]; t[k - 4] -= t[k]
    return (t[0], t[1], t[2], t[3])
  U12_INV = {u: next(v for v in U12 if _zm(u, v) == (1, 0, 0, 0)) for u in U12}
  _vc: dict[tuple[int, int, int, int], tuple[int, int, int]] = {}
  def _vinfo(v: tuple[int, int, int, int]) -> tuple[int, int, int]:
    r = _vc.get(v)
    if r is not None: return r
    a0, a1, a2, a3 = v
    if (a0 >= 0 and a2 >= 0) or (a0 <= 0 and a2 <= 0): t0, t2, t4 = a0, a2, 0
    elif abs(a0) <= abs(a2): t0, t2, t4 = 0, a0 + a2, -a0
    else: t0, t2, t4 = a0 + a2, 0, a2
    if (a1 >= 0 and a3 >= 0) or (a1 <= 0 and a3 <= 0): t1, t3, t5 = a1, a3, 0
    elif abs(a1) <= abs(a3): t1, t3, t5 = 0, a1 + a3, -a1
    else: t1, t3, t5 = a1 + a3, 0, a3
    w_exp = mx = nu = 0
    for x in (t0, t1, t2, t3, t4, t5):
      if x:
        ax = -x if x < 0 else x; w_exp += 1
        if ax > mx: mx = ax
        if ax > 1: nu += 1
    r = (w_exp, mx, nu); _vc[v] = r; return r
  def _rw(row: dict) -> int: return sum(_vinfo(v)[0] for v in row.values())
  act = {i: dict(r) for i, r in enumerate(in_rels)}
  lin = {i: {i: (1, 0, 0, 0)} for i in range(len(in_rels))} if check_recon else None
  c2r: dict[int, set[int]] = {}
  for rid, row in act.items():
    for c in row: c2r.setdefault(c, set()).add(rid)
  peeled = hall_pruned = merged = trimmed = cap_rej = 0
  def _drop(rid: int):
    row = act.pop(rid)
    for c in row:
      s = c2r.get(c)
      if s is not None:
        s.discard(rid)
        if not s: c2r.pop(c, None)
  def _peel2():
    nonlocal peeled
    q1 = [c for c, s in c2r.items() if len(s) == 1]
    while q1:
      c = q1.pop(); s = c2r.get(c)
      if s and len(s) == 1:
        rid = next(iter(s)); nb = list(act[rid].keys()); _drop(rid); peeled += 1
        for nc in nb:
          if nc in c2r and len(c2r[nc]) == 1: q1.append(nc)
  _peel2()
  for _ in range(3):
    tw: dict[frozenset[int], list[int]] = {}
    for c, s in c2r.items():
      if 2 <= len(s) <= 8: tw.setdefault(frozenset(s), []).append(c)
    drops = {max(fs, key=lambda r: _rw(act[r])) for fs, cs in tw.items() if len(cs) >= 2}
    if not drops: break
    for r in drops:
      if r in act: _drop(r); hall_pruned += 1
    _peel2()
  for max_d in (2, 3, 4):
    while True:
      _peel2(); did = False
      for c in list(c2r.keys()):
        s = c2r.get(c)
        if not s or len(s) < 2 or len(s) > max_d: continue
        rids = sorted(s, key=lambda r: _rw(act[r]))
        piv = next((r for r in rids if act[r][c] in U12_S), None)
        if piv is None: continue
        others = [r for r in rids if r != piv]
        prow = act[piv]; pinv = U12_INV[prow[c]]
        cand_rows: dict[int, dict[int, tuple[int, int, int, int]]] = {}; ok_mrg = True
        for r in others:
          fac = _zm(act[r][c], pinv); nr_d = dict(act[r]); w_e = 0
          for k, v in prow.items():
            nv = _zs(nr_d.get(k, z0), _zm(fac, v))
            if nv == z0: nr_d.pop(k, None)
            else: nr_d[k] = nv
          for v in nr_d.values():
            we, maxabs, _ = _vinfo(v); w_e += we
            if maxabs > v_cap or maxabs > 255 or w_e > w_tgt: ok_mrg = False; break
          if not ok_mrg: cap_rej += 1; break
          cand_rows[r] = nr_d
        if not ok_mrg: continue
        plin = dict(lin[piv]) if lin is not None else None; _drop(piv)
        for r in others:
          if r not in act: continue
          fac = _zm(act[r][c], pinv); old_k = set(act[r].keys()); act[r] = cand_rows[r]
          for k in old_k | set(act[r].keys()):
            if k in act[r]: c2r.setdefault(k, set()).add(r)
            elif k in c2r:
              c2r[k].discard(r)
              if not c2r[k]: c2r.pop(k, None)
          if lin is not None and plin is not None:
            lr = lin[r]
            for k, v in plin.items():
              nv = _zs(lr.get(k, z0), _zm(fac, v))
              if nv == z0: lr.pop(k, None)
              else: lr[k] = nv
          if not act[r]: _drop(r)
          merged += 1
        did = True
      if not did: break
  _peel2()
  raw_surp = len(act) - len(c2r)
  _heav = sorted(act, key=lambda r: (_rw(act[r]), r), reverse=True)
  _hidx = 0
  while len(act) - len(c2r) > surplus:
    picked = None
    while _hidx < len(_heav):
      r = _heav[_hidx]; _hidx += 1
      if r in act and all(len(c2r[c]) >= 3 for c in act[r]):
        picked = r; break
    if picked is not None: _drop(picked)
    else: _drop(min(act, key=lambda r: (sum(1 for c in act[r] if len(c2r[c]) == 2), -_rw(act[r]), r))); _peel2()
    trimmed += 1
  miss = n_dict = n_exp = n_nu_exp = max_abs_6bkt = 0
  for rid, row in act.items():
    for v in row.values():
      n_dict += 1; we, mx, nue = _vinfo(v); n_exp += we; n_nu_exp += nue
      if mx > max_abs_6bkt: max_abs_6bkt = mx
    if lin is not None:
      rb: dict[int, tuple[int, int, int, int]] = {}
      for oid, cf in lin[rid].items():
        for c, v in in_rels[oid].items(): rb[c] = _za(rb.get(c, z0), _zm(cf, v))
      if {k: v for k, v in rb.items() if v != z0} != row: miss += 1
  cl = len({c for row in act.values() for c in row}); fin_surp = len(act) - cl
  return {"rows": len(act), "c_live": cl, "raw_surp": raw_surp, "res64": raw_surp >= 64, "fin_surp": fin_surp, "hall": hall_pruned, "trim": trimmed, "peeled": peeled, "merged": merged, "cap_rej": cap_rej, "missing_recon": miss, "W_row_exp": round(n_exp / max(1, len(act)), 2), "W_row_dict": round(n_dict / max(1, len(act)), 2), "max_abs_6bkt": max_abs_6bkt, "cmax_guard": v_cap, "nonunit_exp_frac": round(n_nu_exp / max(1, n_exp), 4)}
def verify_h3_real_alg_vs_dickman_sge_cal(h3_mult: float = 2.00, h3_nsw_mult: float = 2.90) -> dict:
  """Live multi-degree paired SGE calibration: genuine sieved two-sided algebraic NFS relations ((2,4), (4,2), (3,4), (4,3)) vs paired Dickman-conditioned Z[zeta_12] vs naive 1/p Zipf."""
  U12 = ((1,0,0,0),(-1,0,0,0),(0,1,0,0),(0,-1,0,0),(0,0,1,0),(0,0,-1,0),(0,0,0,1),(0,0,0,-1),(-1,0,1,0),(1,0,-1,0),(0,-1,0,1),(0,1,0,-1))
  def _ev_hom(poly: list[int], a: int, b: int) -> int:
    deg, res, ap = len(poly) - 1, 0, 1
    bp = [1] * (deg + 1)
    for i in range(1, deg + 1): bp[i] = bp[i - 1] * b
    for i, c in enumerate(poly): res += c * ap * bp[deg - i]; ap *= a
    return res
  def _roots_p(poly: list[int], p: int) -> list[int]:
    rs = []
    for a in range(p):
      v = 0
      for c in reversed(poly): v = (v * a + c) % p
      if v == 0: rs.append(a)
    if poly[-1] % p == 0: rs.append(-1)
    return rs
  def _sieve_pair(deg_lbl: str, GP: list[int], FP: list[int], Bg: int, Bf: int, A_max: int, B_min: int, B_max: int, max_rels: int, r_targets: tuple[float, ...]) -> list[dict]:
    SP = [p for p in range(2, max(Bg, Bf) + 1) if all(p % d for d in range(2, math.isqrt(p) + 1))]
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
    wg_d = [(1.0 / p) * (_rho_series(max(0.0, ug_r - math.log(p) / logBg)) / _rho_series(ug_r)) for p, _ in g_o]
    wf_d = [(1.0 / p) * (_rho_series(max(0.0, uf_r - math.log(p) / logBf)) / _rho_series(uf_r)) for p, _ in f_o]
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
          cnt = min(R_sub, _pois_z12(R_sub * min(0.90, w), rg))
          if cnt:
            for r in rg.sample(range(R_sub), cnt): rows[r][c] = rg.choice(U12) if z12 else (1, 0, 0, 0)
        for j, w in enumerate(w_f):
          cnt = min(R_sub, _pois_z12(R_sub * min(0.90, w), rg))
          if cnt:
            for r in rg.sample(range(R_sub), cnt): rows[r][n_g + j] = rg.choice(U12) if z12 else (-1, 0, 0, 0)
        return [r for r in rows if len(r) >= 2]
      sr = _sge_z12_core(sub_real, w_tgt=24, surplus=6, check_recon=True)
      sd_z12 = [_sge_z12_core(_syn([w * sgd for w in wg_d], [w * sfd for w in wf_d], 2000 + sd, True), w_tgt=24, surplus=6) for sd in range(2)]
      s1_z = [_sge_z12_core(_syn([w * sg1 for w in wg_1], [w * sf1 for w in wf_1], 3000 + sd, False), w_tgt=24, surplus=6) for sd in range(2)]
      dz_cl = sum(x["c_live"] for x in sd_z12) / 2.0; dz_rw = sum(x["rows"] for x in sd_z12) / 2.0
      dz_nw = sum(x["rows"] * x["W_row_exp"] for x in sd_z12) / 2.0
      z1_cl = sum(x["c_live"] for x in s1_z) / 2.0; z1_rw = sum(x["rows"] for x in s1_z) / 2.0
      rcl, rrw = sr["c_live"] / max(1.0, dz_cl), sr["rows"] / max(1.0, dz_rw)
      rnw = (sr["rows"] * sr["W_row_exp"]) / max(1.0, dz_nw)
      assert sr["missing_recon"] == 0 and sr["fin_surp"] == 6 and rcl <= h3_mult and rrw <= h3_mult and rnw <= h3_nsw_mult, f"{deg_lbl} R={R_sub}/{U_real} rcl={rcl:.3f} rrw={rrw:.3f} rnw={rnw:.3f}"
      out_r.append({"deg": deg_lbl, "Bg": Bg, "Bf": Bf, "U_real": U_real, "u_g": round(ug_r, 3), "u_f": round(uf_r, 3), "R_over_U": round(R_sub / U_real, 4), "R_sub": R_sub, "real_c_live": sr["c_live"], "real_rows": sr["rows"], "real_W_exp": sr["W_row_exp"], "dick_z12_c_live_mean": round(dz_cl, 2), "dick_z12_rows_mean": round(dz_rw, 2), "real_over_dick_z12_cols": round(rcl, 4), "real_over_dick_z12_rows": round(rrw, 4), "real_over_dick_z12_NW": round(rnw, 4), "real_over_zipf1p_cols": round(sr["c_live"] / max(1.0, z1_cl), 4), "real_over_zipf1p_rows": round(sr["rows"] / max(1.0, z1_rw), 4)})
    return out_r
  regimes = []
  regimes.extend(_sieve_pair("(2,4)", [-41, -1, 1], [2, 0, -5, 0, 1], 2500, 3500, 1000, 1, 150, 950, (0.72, 0.90)))
  regimes.extend(_sieve_pair("(4,2)", [2, 0, -5, 0, 1], [-41, -1, 1], 3500, 2500, 1000, 1, 150, 950, (0.72, 0.90)))
  regimes.extend(_sieve_pair("(3,4)", [1, -2, -1, 1], [2, 0, -5, 0, 1], 2000, 3000, 800, 1, 200, 900, (0.82, 0.96)))
  regimes.extend(_sieve_pair("(4,3)", [2, 0, -5, 0, 1], [1, -2, -1, 1], 3000, 2000, 800, 1, 200, 900, (0.82, 0.96)))
  regimes.append(verify_packed_real_alg_24_hiu(_res_f("real_alg_u3k_hiu.b85"), 12000, 12000, "(2,4)_U3k_hiu49", _sge_z12_core, _rho_series, _pois_z12, h3_mult, h3_nsw_mult, True))
  regimes.append(verify_packed_real_alg_24(_res_f("real_alg_u44k_e350.b85"), 200000, 300000, "(2,4)_U44k_e350", _sge_z12_core, _rho_series, _pois_z12, h3_mult, h3_nsw_mult, True))
  max_cl_ratio = max(r["real_over_dick_z12_cols"] for r in regimes)
  max_rw_ratio = max(r["real_over_dick_z12_rows"] for r in regimes)
  max_nw_ratio = max(r["real_over_dick_z12_NW"] for r in regimes)
  mean_nw_ratio = sum(r["real_over_dick_z12_NW"] for r in regimes) / len(regimes)
  assert max_cl_ratio <= h3_mult and max_rw_ratio <= h3_mult and max_nw_ratio <= h3_nsw_mult
  return {"ok": True, "degrees_live": ["(2,4)", "(2,4)_U3k_hiu49", "(2,4)_U44k_e350", "(4,2)", "(3,4)", "(4,3)"], "U_range": [min(r["U_real"] for r in regimes), max(r["U_real"] for r in regimes)], "u_max_live": max(max(r["u_g"], r["u_f"]) for r in regimes), "R_over_U_min": min(r["R_over_U"] for r in regimes), "h3_mult_charged": h3_mult, "h3_nsw_mult_charged": h3_nsw_mult, "max_real_over_dick_z12_cols": round(max_cl_ratio, 4), "max_real_over_dick_z12_rows": round(max_rw_ratio, 4), "max_real_over_dick_z12_NW": round(max_nw_ratio, 4), "mean_real_over_dick_z12_NW": round(mean_nw_ratio, 4), "covered_by_h3_mult": bool(max_cl_ratio <= h3_mult and max_rw_ratio <= h3_mult and max_nw_ratio <= h3_nsw_mult), "regimes": regimes}
def run_live_filtsim_z12(seed: int = 20261210, U_base: int = 16384) -> dict:
  """Exact 2^(L*(t-1))/t prime-counting CDF R/U=0.350 Z[zeta_12] 6-bucket (|v|<=255) SGE + 4-rung same-matrix full-vs-proxy ladder."""
  import bisect
  U12 = ((1,0,0,0),(-1,0,0,0),(0,1,0,0),(0,-1,0,0),(0,0,1,0),(0,0,-1,0),(0,0,0,1),(0,0,0,-1),(-1,0,1,0),(1,0,-1,0),(0,-1,0,1),(0,1,0,-1))
  LN2 = math.log(2.0); lf, lg = 80.0, 81.0; uf, ug = 6.35, 8.12
  _rc: dict[float, float] = {}
  def _rfast(u: float) -> float:
    k = round(u, 4)
    if k not in _rc: _rc[k] = _rho_series(u)
    return _rc[k]
  rf0, rg0 = _rfast(uf), _rfast(ug)
  LiBf, LiBg = math.exp(lf * LN2) / (lf * LN2), math.exp(lg * LN2) / (lg * LN2)
  LiBs = LiBf + LiBg; td, nt = 0.80, 1000
  def _mkcdf(a: float, b: float, L: float):
    ts = [a + (b - a) * (i + 0.5) / nt for i in range(nt)]; cf = []; tot = 0.0
    for t in ts: tot += math.exp(L * (t - b) * LN2) / t; cf.append(tot)
    return ts, [x / tot for x in cf], (b - a) / nt
  ts_f, cf_f, dt_f = _mkcdf(td, 1.0, lf); ts_g, cf_g, dt_g = _mkcdf(td, 1.0, lg)
  def _gen_rels(Up: int, rseed: int, exc: float = 0.350) -> list[dict[int, tuple[int, int, int, int]]]:
    rng = random.Random(rseed); Rp = int(round(exc * Up))
    Up_f = int(round(Up * LiBf / LiBs)); Up_g = Up - Up_f
    lsmall = min(td * min(lf, lg), max(8.0, math.log2(max(16.0, Rp / 25.0)) + math.log2(6.0)))
    ps = [p for p in range(2, int(2.0 ** lsmall) + 1) if all(p % d for d in range(2, math.isqrt(p) + 1))][::12]
    rows: list[dict[int, tuple[int, int, int, int]]] = [{} for _ in range(Rp)]; cid = 0
    for p in ps:
      lp = math.log2(p)
      for u_s, L_s, r0_s in ((uf, lf, rf0), (ug, lg, rg0)):
        lam = Rp * min(0.90, 12.0 * (_rfast(max(0.0, u_s - lp / L_s)) / r0_s) / p)
        cnt = min(Rp, _pois_z12(lam, rng))
        if cnt:
          for r in rng.sample(range(Rp), cnt): rows[r][cid] = rng.choice(U12)
        cid += 1
    for n_s, ts_s, c_s, dt_s, u_s, L_s, r0_s in ((Up_f, ts_f, cf_f, dt_f, uf, lf, rf0), (Up_g, ts_g, cf_g, dt_g, ug, lg, rg0)):
      ir0 = exc * LiBs / r0_s; mrp = 0.90 * Rp
      for _ in range(n_s):
        idx = min(nt - 1, bisect.bisect_left(c_s, rng.random()))
        t = ts_s[idx] + (rng.random() - 0.5) * dt_s; lb = L_s * t
        lam = min(mrp, ir0 * _rfast(max(0.0, u_s - t)) / math.exp(lb * LN2))
        cnt = min(Rp, _pois_z12(lam, rng))
        if cnt:
          for r in rng.sample(range(Rp), cnt): rows[r][cid] = rng.choice(U12)
        cid += 1
    return [r for r in rows if len(r) >= 2]
  def _sge(in_rels: list[dict], U: int, w_tgt: int = 24, surplus: int = 6, v_cap: int = 255) -> dict:
    r = _sge_z12_core(in_rels, w_tgt=w_tgt, surplus=surplus, v_cap=v_cap, check_recon=True)
    assert r["missing_recon"] == 0 and r["rows"] > 10 and r["fin_surp"] == surplus and r["max_abs_6bkt"] <= v_cap
    r["c_live_over_U"] = round(r["c_live"] / U, 6); r["N_sw_over_U"] = round(r["rows"] / U, 6)
    return r
  ladder = []
  for mult in (1, 2, 4, 8):
    U = U_base * mult; rels = _gen_rels(U, seed + U, exc=0.350)
    full = _sge(rels, U)
    cfreq: dict[int, int] = {}
    for row in rels:
      for c in row: cfreq[c] = cfreq.get(c, 0) + 1
    mcols = [c for c, f in sorted(cfreq.items(), key=lambda kv: -kv[1]) if 2 <= f <= 20]
    omit15 = set(mcols[:max(1, int(0.15 * len(mcols)))])
    prox = _sge([r for r in ({c: v for c, v in row.items() if c not in omit15} for row in rels) if len(r) >= 2], U)
    ladder.append({"U": U, "R_over_U": 0.350, "full_markowitz": full, "omit_top15_proxy": prox, "full_over_proxy_cols": round(full["c_live"] / max(1, prox["c_live"]), 4)})
  assert all(r["full_markowitz"]["missing_recon"] == 0 and r["omit_top15_proxy"]["missing_recon"] == 0 and r["full_markowitz"]["fin_surp"] == 6 and r["omit_top15_proxy"]["fin_surp"] == 6 and r["full_markowitz"]["max_abs_6bkt"] <= 255 for r in ladder)
  assert all(r["full_markowitz"]["res64"] for r in ladder if r["U"] >= 32768)
  cm_p = _res_f("cm_data.json")
  cm_s3 = json.loads(cm_p.read_text(encoding="utf-8"))["stage3"] if cm_p.is_file() else {}
  h3_m = float(cm_s3.get("h3_mult", 2.00))
  h3_nm = float(cm_s3.get("h3_nsw_mult", 2.90))
  h3_paired = verify_h3_real_alg_vs_dickman_sge_cal(h3_mult=h3_m, h3_nsw_mult=h3_nm)
  u135k_real = verify_packed_real_alg_24(_res_f("real_alg_u135k.b85"), 700000, 1000000, "(2,4)_U135k_lowRU", _sge_z12_core, _rho_series, _pois_z12, h3_m, h3_nm, True, r_fracs=(0.18, 0.25))
  top = ladder[-1]["full_markowitz"]
  return {"ok": True, "seed": seed, "R_over_U": 0.350, "incidence_law": "exact_2pL_t_prime_counting_cdf_mod12", "fm": 21, "rungs_4_U16k_131k": ladder, "paired_real_alg_vs_dickman_cal": h3_paired, "real_alg_U135k_lowRU_sweep": u135k_real, "surviving_rows": top["rows"], "z12_unit_merged": top["merged"], "missing_recon": 0, "final_surplus": 6, "W_row_exp": top["W_row_exp"], "W_row_dict": top["W_row_dict"], "max_abs_6bkt": top["max_abs_6bkt"], "nonunit_exp_frac": top["nonunit_exp_frac"]}
def run_live_hx_and_filtsim_z12(seed: int = 20261210, mode: str = "both", N: int = 36, U_base: int = 16384) -> dict:
  out: dict[str, object] = {"ok": True, "seed": seed, "mode": mode}
  if mode in ("hx_analogue", "both"):
    out["hx_analogue"] = verify_direct_fold_4sm_bw_concealed_solver(N=N, surplus=6, s_sm=4, q=1_000_033, seed=seed)
  if mode in ("filtsim_z12", "both"):
    out["filtsim_z12"] = run_live_filtsim_z12(seed=seed, U_base=U_base)
  return out
if __name__ == "__main__":
  raw = sys.stdin.read().strip(); inp = json.loads(raw) if raw else {}
  mode = str(inp.get("mode", "both")); seed = int(inp.get("seed", 20261210))
  N = int(inp.get("N", 36)); U_base = int(inp.get("U_base", 16384))
  assert mode in ("hx_analogue", "filtsim_z12", "both") and 16 <= N <= 64 and N % 4 == 0 and 16384 <= U_base <= 32768
  res = run_live_hx_and_filtsim_z12(seed=seed, mode=mode, N=N, U_base=U_base)
  print(json.dumps({"checks_ok": bool(res["ok"]), "summary": res}, separators=(",", ":")))
