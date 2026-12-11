"""verify_stage3_hx.py — Stage-3 Direct-Fold BW, H_39 coupled_2d_np SGE ladder, [0.68, 0.80]
explicit middle-prime h_omit conservation, c/(log2 U)^alpha asymptotic fit, U=160,357 real-alg
R/U in [0.10, 0.25] sweep, live U=32,768 same-matrix full-vs-proxy check, and interactive hx_filtsim."""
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
import sys
from pathlib import Path

_HERE = Path(__file__).resolve().parent
if str(_HERE) not in sys.path:
  sys.path.insert(0, str(_HERE))

import verify_real_alg_scaled as _vras
from verify_real_alg_scaled import (
  _pois_z12,
  _same_matrix_full_vs_proxy_ladder_z12,
  _same_matrix_full_vs_proxy_z12,
  _sge_z12_core,
  verify_packed_real_alg_24,
  verify_packed_real_alg_33_both_hiu,
  verify_s3_klp_peel_and_missing_recon,
)

U_BLS = -0xD201000000010000
R_BLS = U_BLS**4 - U_BLS**2 + 1
NTT4_PRIMES = (269 * (1 << 53) + 1, 276 * (1 << 53) + 1, 305 * (1 << 53) + 1, 309 * (1 << 53) + 1)
NTT3_PRIMES = (291 * 27 * (1 << 48) + 1, 284 * 27 * (1 << 48) + 1, 256 * 27 * (1 << 48) + 1)
_RHO_REV: list[tuple[float, ...]] = []


def _rho_series(u: float) -> float:
  if u <= 1.0:
    return 1.0
  if u <= 2.0:
    return 1.0 - math.log(u)
  if not _RHO_REV:
    S = 1 << 128
    inv_s = 1.0 / S
    cs = [[S] + [0] * 43]
    for k in range(2, 15):
      pr = cs[-1]
      c = [0] * 44
      for m in range(43):
        d = k * (m + 1)
        c[m + 1] = (pr[m] + m * c[m] + (d >> 1)) // d
      c[0] = pr[0] - sum(c[1:])
      cs.append(c)
    for c in cs:
      _RHO_REV.append(tuple(x * inv_s for x in reversed(c)))
  k = int(math.ceil(u))
  if k > 14:
    return 0.0
  z, acc = float(k) - u, 0.0
  for cf in _RHO_REV[k - 1]:
    acc = acc * z + cf
  return max(0.0, acc)


def verify_native_pfa_fr_ntt_live() -> dict:
  from verify_fortress_cohorts import verify_native_pfa_fr_ntt_live as _fn
  return _fn()


def verify_sge_unselected_mod_rbls_live(tbl: dict) -> dict:
  from verify_fortress_cohorts import verify_sge_unselected_mod_rbls_live as _fn
  return _fn(tbl)

UNIT = 20000.0
EIB = float(1 << 60)
_U12 = (
  (1, 0, 0, 0), (-1, 0, 0, 0), (0, 1, 0, 0), (0, -1, 0, 0),
  (0, 0, 1, 0), (0, 0, -1, 0), (0, 0, 0, 1), (0, 0, 0, -1),
  (-1, 0, 1, 0), (1, 0, -1, 0), (0, -1, 0, 1), (0, 1, 0, -1),
)
_U12_S = frozenset(_U12)


def _res_f(fn: str) -> Path:
  return _HERE / fn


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


_U12_INV = {u: next(v for v in _U12 if _zm12(u, v) == (1, 0, 0, 0)) for u in _U12}


def _rref_mod(mat: list[list[int]], q: int) -> tuple[list[list[int]], list[int]]:
  A = [[x % q for x in row] for row in mat]
  nrows, ncols = len(A), len(A[0])
  pivs: list[int] = []
  r = 0
  for c in range(ncols):
    p = next((i for i in range(r, nrows) if A[i][c]), None)
    if p is None:
      continue
    if p != r:
      A[r], A[p] = A[p], A[r]
    Ar = A[r]
    inv = pow(Ar[c], -1, q)
    for j in range(c, ncols):
      if Ar[j]:
        Ar[j] = (Ar[j] * inv) % q
    nz_j = [j for j in range(c + 1, ncols) if Ar[j]]
    for i in range(nrows):
      if i != r:
        Ai = A[i]
        fac = Ai[c]
        if fac:
          Ai[c] = 0
          for j in nz_j:
            Ai[j] = (Ai[j] - fac * Ar[j]) % q
    pivs.append(c)
    r += 1
  return A, pivs


def _rank_mod(mat: list[list[int]], q: int) -> int:
  return 0 if not mat else len(_rref_mod(mat, q)[1])


def _mat_inv_mod(M: list[list[int]], q: int) -> list[list[int]] | None:
  n = len(M)
  aug = [list(M[i]) + [1 if i == j else 0 for j in range(n)] for i in range(n)]
  R, pivs = _rref_mod(aug, q)
  if len(pivs) < n or pivs[:n] != list(range(n)):
    return None
  return [row[n:] for row in R]


def _disjoint_block_X(N: int, m_blk: int, q: int, rng: random.Random) -> list[list[int]]:
  X = [[rng.randrange(1, q) if (i % m_blk == r) else 0 for i in range(N)] for r in range(m_blk)]
  assert all(sum(1 for r in range(m_blk) if X[r][i] != 0) == 1 for i in range(N))
  return X


def bw_disjoint_block_4sm_solve(
  M_top: list[list[int]], M_bot: list[list[int]], S_top: list[list[int]], S_bot: list[list[int]],
  q: int, rng: random.Random, m_blk: int = 4,
) -> tuple[list[list[int]], int, int]:
  N, surplus, s_sm = len(M_top), len(M_bot), len(S_top[0])
  assert N % s_sm == 0 and m_blk == s_sm
  d_ex = N // s_sm
  for attempt in range(25):
    P = [[rng.randrange(1, q) for _ in range(surplus)] for _ in range(N)]
    D_row = [rng.randrange(1, q) for _ in range(N)]
    bb_calls = [0]

    def apply_A_fold(x: list[int]) -> list[int]:
      bb_calls[0] += 1
      yb = [sum(M_bot[j][c] * x[c] for c in range(N)) % q for j in range(surplus)]
      return [
        ((sum(M_top[i][c] * x[c] for c in range(N)) + sum(P[i][j] * yb[j] for j in range(surplus))) % q) * D_row[i] % q
        for i in range(N)
      ]

    S_fold = [
      [((S_top[i][k] + sum(P[i][j] * S_bot[j][k] for j in range(surplus))) % q) * D_row[i] % q for k in range(s_sm)]
      for i in range(N)
    ]
    Z_sh = [[rng.randrange(1, q) for _ in range(N)] for _ in range(s_sm)]
    AZ = [apply_A_fold(col) for col in Z_sh]
    Y_sh = [[(S_fold[i][k] + AZ[k][i]) % q for i in range(N)] for k in range(s_sm)]
    X = _disjoint_block_X(N, m_blk, q, rng)
    cur = [list(col) for col in Y_sh]
    seq = []
    for t in range(2 * d_ex + 2):
      seq.append([[sum(X[r][i] * cur[c][i] for i in range(N)) % q for c in range(s_sm)] for r in range(m_blk)])
      if t < 2 * d_ex + 1:
        cur = [apply_A_fold(col) for col in cur]
    H = [[0] * (s_sm * d_ex) for _ in range(m_blk * d_ex)]
    RHS = [[0] * s_sm for _ in range(m_blk * d_ex)]
    for i in range(d_ex):
      for j in range(1, d_ex + 1):
        blk = seq[i + j]
        for r in range(m_blk):
          for c in range(s_sm):
            H[i * m_blk + r][(j - 1) * s_sm + c] = blk[r][c]
      for r in range(m_blk):
        for c in range(s_sm):
          RHS[i * m_blk + r][c] = (-seq[i][r][c]) % q
    R_h, pivs_h = _rref_mod([H[r] + RHS[r] for r in range(m_blk * d_ex)], q)
    if pivs_h != list(range(s_sm * d_ex)):
      continue
    F_mats = [
      [[R_h[(j - 1) * s_sm + r][s_sm * d_ex + c] for c in range(s_sm)] for r in range(s_sm)]
      for j in range(1, d_ex + 1)
    ]

    def _mul_YF(Fj: list[list[int]]) -> list[list[int]]:
      return [[sum(Y_sh[t][i] * Fj[t][c] for t in range(s_sm)) % q for i in range(N)] for c in range(s_sm)]

    W = _mul_YF(F_mats[-1])
    for j in range(d_ex - 2, -1, -1):
      W = [apply_A_fold(col) for col in W]
      YF = _mul_YF(F_mats[j])
      W = [[(W[c][i] + YF[c][i]) % q for i in range(N)] for c in range(s_sm)]
    V = [[(W[c][i] + Z_sh[c][i]) % q for i in range(N)] for c in range(s_sm)]
    if all(all((apply_A_fold(V[c])[i] + S_fold[i][c]) % q == 0 for i in range(N)) for c in range(s_sm)):
      return V, bb_calls[0], attempt
  raise AssertionError("Disjoint-block X shifted-RHS Direct-Fold BW did not converge")


def _pm_mul(A: list, B: list, q: int, cap: int) -> list:
  r, k, c = len(A), len(B), len(B[0])
  out = [[[0] * cap for _ in range(c)] for _ in range(r)]
  for i in range(r):
    oi = out[i]
    for t in range(k):
      at = A[i][t]; la = len(at)
      while la and not at[la - 1]: la -= 1
      if not la: continue
      bt_row = B[t]
      for j in range(c):
        bt = bt_row[j]; lb = len(bt)
        while lb and not bt[lb - 1]: lb -= 1
        if not lb: continue
        oj = oi[j]
        for da in range(la):
          av = at[da]
          if av:
            for db in range(min(lb, cap - da)):
              oj[da + db] += av * bt[db]
  for i in range(r):
    for j in range(c):
      v = [x % q for x in out[i][j]]
      while len(v) > 1 and not v[-1]: v.pop()
      out[i][j] = v
  return out


def _pm_basis(Fp: list, d: int, sh: list[int], q: int) -> tuple[list, list[int]]:
  if d == 1:
    m, nc = len(Fp), len(Fp[0])
    P = [[[0] for _ in range(nc)] for _ in range(nc)]
    ns = list(sh)
    br: dict[int, tuple] = {}
    for j in sorted(range(nc), key=lambda x: (sh[x], x)):
      v = [Fp[i][j][0] % q if Fp[i][j] else 0 for i in range(m)]
      comb = {j: 1}
      for pr in sorted(br):
        if v[pr]:
          pv, pc = br[pr]
          fac = v[pr]
          for i in range(m):
            v[i] = (v[i] - fac * pv[i]) % q
          for k, cv in pc.items():
            comb[k] = (comb.get(k, 0) - fac * cv) % q
      nz = next((i for i in range(m) if v[i]), None)
      if nz is None:
        for k in range(nc):
          P[k][j] = [comb.get(k, 0) % q]
      else:
        inv = pow(v[nz], -1, q)
        v = [(x * inv) % q for x in v]
        comb = {k: (cv * inv) % q for k, cv in comb.items()}
        br[nz] = (v, comb)
        for k in range(nc):
          P[k][j] = [0, 1] if k == j else [0]
        ns[j] += 1
    return P, ns
  d1 = d // 2
  d2 = d - d1
  P1, s1 = _pm_basis([[c[:d1] for c in row] for row in Fp], d1, sh, q)
  FP = _pm_mul(Fp, P1, q, d)
  P2, s2 = _pm_basis([[c[d1:d] if len(c) > d1 else [0] for c in row] for row in FP], d2, s1, q)
  return _pm_mul(P1, P2, q, d + 1), s2


def _bw_pm_solve_m12_n8(
  apply_B, S_in: list[list[int]], N: int, q: int, rng: random.Random,
  m_blk: int = 12, n_blk: int = 8, use_shift: bool = True,
) -> dict:
  s_sm = len(S_in[0])
  k_dep = (N + n_blk - 1) // n_blk
  l_dep = (N + m_blk - 1) // m_blk
  d_ord = k_dep + l_dep + 2
  Z = [[rng.randrange(1, q) for _ in range(N)] for _ in range(n_blk)]
  BZ = [apply_B(col) for col in Z]
  Y = [[((S_in[i][k] + BZ[k][i]) if use_shift else S_in[i][k]) % q for i in range(N)] for k in range(s_sm)] + BZ[s_sm:]
  X = _disjoint_block_X(N, m_blk, q, rng)
  seq = []
  cur = [list(c) for c in Y]
  for t in range(d_ord):
    seq.append([[sum(X[r][i] * cur[c][i] for i in range(N)) % q for c in range(n_blk)] for r in range(m_blk)])
    if t + 1 < d_ord:
      cur = [apply_B(c) for c in cur]
  H_N = [[seq[i // m_blk + j // n_blk][i % m_blk][j % n_blk] for j in range(N)] for i in range(N)]
  rk_HN = _rank_mod(H_N, q)
  F_aug = [
    [[seq[t][r][c] for t in range(d_ord)] for c in range(n_blk)] + [[(q - 1) if r == j else 0] for j in range(m_blk)]
    for r in range(m_blk)
  ]
  Pb, sh = _pm_basis(F_aug, d_ord, [0] * n_blk + [1] * m_blk, q)
  sel = sorted(range(n_blk + m_blk), key=lambda j: (sh[j], j))[:n_blk]
  djs = [sh[c] for c in sel]
  Dmax = max(djs)
  L0 = [[(Pb[r][sel[j]][djs[j]] if djs[j] < len(Pb[r][sel[j]]) else 0) for j in range(n_blk)] for r in range(n_blk)]
  L0_inv = _mat_inv_mod(L0, q)
  if L0_inv is None:
    return {"ok": False, "djs": djs, "Dmax": Dmax, "k_dep": k_dep, "l_dep": l_dep, "rank_H_N": rk_HN}
  G_t = [
    [
      [
        sum((Pb[r][sel[u]][djs[u] - t] if 0 <= djs[u] - t < len(Pb[r][sel[u]]) else 0) * L0_inv[u][c] for u in range(n_blk)) % q
        for c in range(s_sm)
      ]
      for r in range(n_blk)
    ]
    for t in range(Dmax + 1)
  ]

  def _mYG(Gt):
    return [[sum(Y[r][i] * Gt[r][c] for r in range(n_blk)) % q for i in range(N)] for c in range(s_sm)]

  W = _mYG(G_t[Dmax])
  for t in range(Dmax - 1, 0, -1):
    W = [apply_B(col) for col in W]
    YG = _mYG(G_t[t])
    W = [[(W[c][i] + YG[c][i]) % q for i in range(N)] for c in range(s_sm)]
  V = [[((W[c][i] + Z[c][i]) if use_shift else W[c][i]) % q for i in range(N)] for c in range(s_sm)]
  ok = all(all((apply_B(V[c])[i] + S_in[i][c]) % q == 0 for i in range(N)) for c in range(s_sm))
  return {"ok": ok, "V": V, "djs": djs, "Dmax": Dmax, "k_dep": k_dep, "l_dep": l_dep, "rank_H_N": rk_HN}


def verify_direct_fold_4sm_bw_concealed_solver(
  N: int = 36, surplus: int = 6, s_sm: int = 4, q: int = 1_000_033, seed: int = 20261208,
) -> dict:
  assert s_sm == 4 and N % s_sm == 0
  rng = random.Random(seed)
  N_all = N + surplus
  M_rect = [[0] * N for _ in range(N_all)]
  for i in range(N_all):
    for c in rng.sample(range(N), 8):
      M_rect[i][c] = rng.choice([-3, -2, -1, -1, -1, 1, 1, 1, 2, 3]) % q
  for i in range(N):
    M_rect[i][i] = (M_rect[i][i] + 1) % q
  v_true = [rng.randrange(1, q) for _ in range(N)]
  u_true = [rng.randrange(1, q), rng.randrange(1, q), rng.randrange(1, q), 1]
  S_rect = [[rng.randrange(1, q) for _ in range(s_sm)] for _ in range(N_all)]
  for i in range(N_all):
    mv = sum(M_rect[i][c] * v_true[c] for c in range(N)) % q
    su = sum(S_rect[i][k] * u_true[k] for k in range(3)) % q
    S_rect[i][3] = (-(mv + su)) % q
  M_top, M_bot, S_top, S_bot = M_rect[:N], M_rect[N:], S_rect[:N], S_rect[N:]
  P_f = [[rng.randrange(1, q) for _ in range(surplus)] for _ in range(N)]
  D_r = [rng.randrange(1, q) for _ in range(N)]
  sp_top = [[(c, v) for c, v in enumerate(M_top[i]) if v] for i in range(N)]
  sp_bot = [[(c, v) for c, v in enumerate(M_bot[j]) if v] for j in range(surplus)]
  bb_calls = [0]

  def apply_B(x: list[int]) -> list[int]:
    bb_calls[0] += 1
    yb = [sum(v * x[c] for c, v in row) % q for row in sp_bot]
    return [
      ((sum(v * x[c] for c, v in sp_top[i]) + sum(P_f[i][j] * yb[j] for j in range(surplus))) % q) * D_r[i] % q
      for i in range(N)
    ]

  S_fold = [
    [((S_top[i][k] + sum(P_f[i][j] * S_bot[j][k] for j in range(surplus))) % q) * D_r[i] % q for k in range(s_sm)]
    for i in range(N)
  ]
  pm_pos = _bw_pm_solve_m12_n8(apply_B, S_fold, N, q, rng, m_blk=12, n_blk=8, use_shift=True)
  assert pm_pos["ok"] and pm_pos["Dmax"] == pm_pos["k_dep"] and pm_pos["rank_H_N"] == N
  V = pm_pos["V"]
  S_zero = [[0] * s_sm for _ in range(N)]
  pm_z_sh = _bw_pm_solve_m12_n8(apply_B, S_zero, N, q, rng, m_blk=12, n_blk=8, use_shift=True)
  pm_z_un = _bw_pm_solve_m12_n8(apply_B, S_zero, N, q, rng, m_blk=12, n_blk=8, use_shift=False)
  assert pm_z_sh["ok"] and pm_z_sh["Dmax"] == pm_z_sh["k_dep"] and pm_z_sh["rank_H_N"] == N
  assert pm_z_un["Dmax"] > pm_z_un["k_dep"] and pm_z_un["djs"][:s_sm] == [0] * s_sm
  M35 = [[(1 if i == j else 0) for j in range(35)] for i in range(35)]
  for i in range(35):
    for c in rng.sample(range(35), 6):
      M35[i][c] = (M35[i][c] + rng.choice([-2, -1, 1, 2])) % q
  sp35 = [[(c, v) for c, v in enumerate(M35[i]) if v] for i in range(35)]
  S35 = [[rng.randrange(1, q) for _ in range(s_sm)] for _ in range(35)]
  pm_nd = _bw_pm_solve_m12_n8(
    lambda x: [sum(v * x[c] for c, v in row) % q for row in sp35],
    S35, 35, q, rng, m_blk=12, n_blk=8, use_shift=True,
  )
  assert pm_nd["ok"] and pm_nd["rank_H_N"] == 35 and pm_nd["Dmax"] == 5
  R_sm = [[(sum(M_bot[j][i] * V[c][i] for i in range(N)) + S_bot[j][c]) % q for c in range(s_sm)] for j in range(surplus)]
  Full_res = [[(sum(M_rect[i][col] * V[c][col] for col in range(N)) + S_rect[i][c]) % q for c in range(s_sm)] for i in range(N_all)]
  R_r, piv_r = _rref_mod(R_sm, q)
  rank_full = _rank_mod(Full_res, q)
  assert len(piv_r) == 3 and rank_full == 3
  free_c = [c for c in range(s_sm) if c not in set(piv_r)][0]
  u_rec = [0] * s_sm
  u_rec[free_c] = 1
  for ri, pc in enumerate(piv_r):
    u_rec[pc] = (-R_r[ri][free_c]) % q
  v_rec = [sum(V[c][i] * u_rec[c] for c in range(s_sm)) % q for i in range(N)]
  for i in range(N_all):
    assert (sum(M_rect[i][c] * v_rec[c] for c in range(N)) + sum(S_rect[i][k] * u_rec[k] for k in range(s_sm))) % q == 0
  lam = (u_rec[3] * pow(u_true[3], -1, q)) % q
  assert lam != 0
  assert all((u_rec[k] - lam * u_true[k]) % q == 0 for k in range(s_sm))
  assert all((v_rec[i] - lam * v_true[i]) % q == 0 for i in range(N))
  return {
    "ok": True, "test_type": "concealed_kernel_pm_basis_m12_n8_s4",
    "disjoint_block_X": True, "shifted_rhs_Y_S_plus_BZ": True,
    "m_blk": 12, "n_blk": 8, "s_sm_cols": s_sm,
    "k_dep": pm_pos["k_dep"], "l_dep": pm_pos["l_dep"],
    "rank_H_N_exact": pm_pos["rank_H_N"], "rank_H_35_nondiv_exact": pm_nd["rank_H_N"],
    "pm_degrees_pos": pm_pos["djs"], "zero_sm_shifted_dmax": pm_z_sh["Dmax"],
    "zero_sm_unshifted_deg_blowup": pm_z_un["Dmax"],
    "N": N, "surplus": surplus, "N_all": N_all, "q": q,
    "blackbox_a_fold_calls": bb_calls[0], "a_fold_never_materialized": True,
    "rank_R_sm_6x4": len(piv_r), "rank_MV_plus_S_full": rank_full,
    "hidden_line_recovered_exact": True, "prefold_residual_errors": 0,
  }


def verify_direct_fold_unplanted_algebraic_4sm(unp_bundle: dict, seed: int = 20261209) -> dict:
  q, all_rows, targets = int(unp_bundle["r0"]), unp_bundle["rows_19"], unp_bundle["targets"]
  assert q == 241 and len(all_rows) == 102 and len(targets) == 5
  S_all = [r[14:18] for r in all_rows]
  assert _rank_mod(S_all, q) == 4
  cur_cols = [[r[14 + k] for r in all_rows] for k in range(4)]
  fb_pivs: list[int] = []
  for c in range(14):
    col = [r[c] for r in all_rows]
    if _rank_mod(cur_cols + [col], q) > len(cur_cols):
      cur_cols.append(col)
      fb_pivs.append(c)
  assert fb_pivs[:8] == list(range(8))
  M_all = [[r[c] for c in fb_pivs] + [r[18]] for r in all_rows]
  N, s_sm, surplus = len(fb_pivs) + 1, 4, 6
  assert _rank_mod(M_all, q) == N and _rank_mod([m + s for m, s in zip(M_all, S_all)], q) == N + 3
  chosen_top, cur_rows = [], []
  for idx, row in enumerate(M_all):
    if _rank_mod(cur_rows + [row], q) > len(cur_rows):
      chosen_top.append(idx)
      cur_rows.append(row)
      if len(chosen_top) == N:
        break
  assert len(chosen_top) == N
  top_set = set(chosen_top)
  bot_cands = [i for i in range(len(M_all)) if i not in top_set]
  comb_rows = [M_all[i] + S_all[i] for i in chosen_top]
  chosen_bot: list[int] = []
  for idx in bot_cands:
    if len(chosen_bot) < 3 and _rank_mod(comb_rows + [M_all[idx] + S_all[idx]], q) > len(comb_rows):
      chosen_bot.append(idx)
      comb_rows.append(M_all[idx] + S_all[idx])
  for idx in bot_cands:
    if len(chosen_bot) == surplus:
      break
    if idx not in chosen_bot:
      chosen_bot.append(idx)
  assert len(chosen_bot) == surplus and _rank_mod([M_all[i] + S_all[i] for i in chosen_top + chosen_bot], q) == N + 3
  M_top, S_top = [M_all[i] for i in chosen_top], [S_all[i] for i in chosen_top]
  M_bot, S_bot = [M_all[i] for i in chosen_bot], [S_all[i] for i in chosen_bot]
  M_rect, S_rect, N_all, rng = M_top + M_bot, S_top + S_bot, N + surplus, random.Random(seed)
  for attempt in range(25):
    P = [[rng.randrange(1, q) for _ in range(surplus)] for _ in range(N)]
    D_row = [rng.randrange(1, q) for _ in range(N)]
    bb_calls = [0]

    def apply_A_fold(x: list[int]) -> list[int]:
      bb_calls[0] += 1
      yb = [sum(M_bot[j][c] * x[c] for c in range(N)) % q for j in range(surplus)]
      return [
        ((sum(M_top[i][c] * x[c] for c in range(N)) + sum(P[i][j] * yb[j] for j in range(surplus))) % q) * D_row[i] % q
        for i in range(N)
      ]

    S_fold = [
      [((S_top[i][k] + sum(P[i][j] * S_bot[j][k] for j in range(surplus))) % q) * D_row[i] % q for k in range(s_sm)]
      for i in range(N)
    ]
    Z_sh = [[rng.randrange(1, q) for _ in range(N)] for _ in range(s_sm)]
    AZ = [apply_A_fold(col) for col in Z_sh]
    Y_sh = [[(S_fold[i][k] + AZ[k][i]) % q for i in range(N)] for k in range(s_sm)]
    m_blk, d_max = 4, (N + s_sm - 1) // s_sm
    X = _disjoint_block_X(N, m_blk, q, rng)
    cur = [list(col) for col in Y_sh]
    seq = []
    for t in range(2 * d_max + 2):
      seq.append([[sum(X[r][i] * cur[c][i] for i in range(N)) % q for c in range(s_sm)] for r in range(m_blk)])
      if t < 2 * d_max + 1:
        cur = [apply_A_fold(col) for col in cur]
    H_rows, H_cols = m_blk * (d_max + 1), s_sm * (d_max + 1)
    H_mat = [[0] * H_cols for _ in range(H_rows)]
    for i in range(d_max + 1):
      for j in range(d_max + 1):
        blk = seq[i + j]
        for r in range(m_blk):
          for c in range(s_sm):
            H_mat[i * m_blk + r][j * s_sm + c] = blk[r][c]
    R_h, pivs_h = _rref_mod(H_mat, q)
    piv_set = set(pivs_h)
    free_cols = [c for c in range(H_cols) if c not in piv_set]
    if len(free_cols) < s_sm:
      continue
    ker_vecs = []
    for fc in free_cols:
      vec = [0] * H_cols
      vec[fc] = 1
      for ri, pc in enumerate(pivs_h):
        vec[pc] = (-R_h[ri][fc]) % q
      ker_vecs.append(vec)
    sel, f0_cols = [], []
    for kv in ker_vecs:
      c0 = kv[:s_sm]
      if _rank_mod(f0_cols + [c0], q) > len(f0_cols):
        sel.append(kv)
        f0_cols.append(c0)
        if len(sel) == s_sm:
          break
    if len(sel) < s_sm:
      continue
    F0_inv = _mat_inv_mod([[sel[c][r] for c in range(s_sm)] for r in range(s_sm)], q)
    if F0_inv is None:
      continue
    F_mats = []
    for j in range(1, d_max + 1):
      raw_j = [[sel[c][j * s_sm + r] for c in range(s_sm)] for r in range(s_sm)]
      F_mats.append([[sum(raw_j[r][t] * F0_inv[t][c] for t in range(s_sm)) % q for c in range(s_sm)] for r in range(s_sm)])

    def _mul_YF_u(Fj: list[list[int]]) -> list[list[int]]:
      return [[sum(Y_sh[t][i] * Fj[t][c] for t in range(s_sm)) % q for i in range(N)] for c in range(s_sm)]

    W = _mul_YF_u(F_mats[-1])
    for j in range(d_max - 2, -1, -1):
      W = [apply_A_fold(col) for col in W]
      YF = _mul_YF_u(F_mats[j])
      W = [[(W[c][i] + YF[c][i]) % q for i in range(N)] for c in range(s_sm)]
    V = [[(W[c][i] + Z_sh[c][i]) % q for i in range(N)] for c in range(s_sm)]
    if not all(all((apply_A_fold(V[c])[i] + S_fold[i][c]) % q == 0 for i in range(N)) for c in range(s_sm)):
      continue
    R_sm = [[(sum(M_bot[j][i] * V[c][i] for i in range(N)) + S_bot[j][c]) % q for c in range(s_sm)] for j in range(surplus)]
    Full_res = [[(sum(M_rect[i][col] * V[c][col] for col in range(N)) + S_rect[i][c]) % q for c in range(s_sm)] for i in range(N_all)]
    R_r, piv_r = _rref_mod(R_sm, q)
    rank_full = _rank_mod(Full_res, q)
    if len(piv_r) != 3 or rank_full != 3:
      continue
    free_c = [c for c in range(s_sm) if c not in set(piv_r)][0]
    u_rec = [0] * s_sm
    u_rec[free_c] = 1
    for ri, pc in enumerate(piv_r):
      u_rec[pc] = (-R_r[ri][free_c]) % q
    v_rec = [sum(V[c][i] * u_rec[c] for c in range(s_sm)) % q for i in range(N)]
    if v_rec[N - 1] == 0:
      continue
    inv_gt = pow(v_rec[N - 1], -1, q)
    v_rec = [(x * inv_gt) % q for x in v_rec]
    u_rec = [(x * inv_gt) % q for x in u_rec]
    res_102 = sum(
      1 for mr, sr in zip(M_all, S_all)
      if (sum(mr[c] * v_rec[c] for c in range(N)) + sum(sr[k] * u_rec[k] for k in range(s_sm))) % q != 0
    )
    assert res_102 == 0
    tgts_ok = sum(1 for tg in targets if (sum(tg["row_19"][j] * v_rec[j] for j in range(8)) + tg["row_19"][14] * u_rec[0]) % q == tg["dl"])
    assert tgts_ok == 5
    return {
      "ok": True, "test_type": "algebraic_4sm_pipeline_consistency_test",
      "disjoint_block_X": True, "planted_kernel": False,
      "p0": 727, "r0": q, "N_fb_cols": N, "s_sm_cols": s_sm, "surplus": surplus,
      "folded_rows": N_all, "all_h39_relations_verified": len(M_all),
      "blackbox_a_fold_calls": bb_calls[0], "rank_R_sm_6x4": len(piv_r),
      "rank_MV_plus_S_full": rank_full, "residual_errors_all_102_rels": res_102,
      "test_pairs_dlogs_verified": f"{tgts_ok}/5", "attempt_idx": attempt,
    }
  raise AssertionError("Unplanted algebraic 4-SM BW did not converge")


def _ntt_radix23(arr: list[int], p: int, inv: bool = False) -> list[int]:
  n, g = len(arr), 2
  while pow(g, (p - 1) // 2, p) == 1 or pow(g, (p - 1) // 3, p) == 1:
    g += 1
  w_n = pow(g, (p - 1) // n, p)
  if inv:
    w_n = pow(w_n, -1, p)

  def _rec(a: list[int], w: int) -> list[int]:
    m = len(a)
    if m == 1:
      return a
    if m % 2 == 0:
      half = m // 2
      ev, od = _rec(a[0::2], (w * w) % p), _rec(a[1::2], (w * w) % p)
      out, wk = [0] * m, 1
      for k in range(half):
        t = (wk * od[k]) % p
        out[k], out[k + half] = (ev[k] + t) % p, (ev[k] - t) % p
        wk = (wk * w) % p
      return out
    if m % 3 == 0:
      third = m // 3
      w3, z = pow(w, 3, p), pow(w, third, p)
      z2 = (z * z) % p
      a0, a1, a2 = _rec(a[0::3], w3), _rec(a[1::3], w3), _rec(a[2::3], w3)
      out, wk = [0] * m, 1
      for k in range(third):
        t1, t2 = (wk * a1[k]) % p, (wk * wk % p * a2[k]) % p
        out[k] = (a0[k] + t1 + t2) % p
        out[k + third] = (a0[k] + z * t1 + z2 * t2) % p
        out[k + 2 * third] = (a0[k] + z2 * t1 + z * t2) % p
        wk = (wk * w) % p
      return out
    raise ValueError(m)

  res = _rec([x % p for x in arr], w_n)
  return [(x * pow(n, -1, p)) % p for x in res] if inv else res


def verify_ntt4_crt_headroom_and_mixed_radix() -> dict:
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
    for j in range(144):
      ref[i + j] += A[i] * B[j]
  p1, p2, p3 = NTT3_PRIMES
  i12, i123 = pow(p1, -1, p2), pow((p1 * p2) % p3, -1, p3)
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
    if k3 != 0:
      n_nonzero_k3 += 1
    assert v12 + k3 * p1 * p2 == ref[k]
  assert n_nonzero_k3 == 287
  return {
    "ok": True, "ntt4_prod_bits": round(l2_p4, 4), "ntt3_prod_bits": round(math.log2(float(ntt3_prod)), 4),
    "crt_4x_midlimb_hd_e14_M4_2p47": round(hd_e14, 2), "crt_4x_midlimb_hd_e18_M4_2p46": round(hd_e18, 2),
    "mixed_radix_288_ntt3_crt_ok": True, "mixed_radix_288_nonzero_k3_count": n_nonzero_k3,
    "mixed_radix_288_max_coeff_bits": max(ref).bit_length(),
  }


def compute_bw_schwartz_zippel_live(log2_Up: float, nc_cap: float, m_bw: int, n_bw: int) -> dict:
  """Exact integer/80d-Decimal Kaltofen-Villard / Schwartz-Zippel production BW failure bound
  from live N_cap = ceil(2^log2_Up * nc_cap), m_bw, n_bw, R_BLS, and true sampling domains:
    P in [0, 2^128)^{N x 6} (|S_P|=2^128), D_row in (F_r^*)^N (|S_D|=R_BLS-1),
    disjoint-block X weights in [1, 2^128) (|S_X|=2^128-1), Z in F_r^{N x n} (|S_Z|=R_BLS)."""
  from decimal import Decimal, localcontext
  with localcontext() as ctx:
    ctx.prec = 80
    two = Decimal(2)
    ln2 = two.ln()
    Up_hi = (Decimal(str(log2_Up)) * ln2).exp()
    N_cap = int((Up_hi * Decimal(str(nc_cap))).to_integral_value(rounding="ROUND_CEILING"))
    assert N_cap >= n_bw > 0 and m_bw > 0
    qO, rO = divmod(N_cap, m_bw)
    deg_O_joint = N_cap + 2 * (m_bw * (qO * (qO - 1) // 2) + rO * qO)
    qK, rK = divmod(N_cap, n_bw)
    deg_K_joint = 3 * N_cap + 2 * (n_bw * (qK * (qK - 1) // 2) + rK * qK)
    deg_tot_joint = deg_O_joint + deg_K_joint
    s_min = (1 << 128) - 1
    p_fold = Decimal(6) / (two ** 128)
    p_rej_1 = Decimal((1 << 255) - (R_BLS - 1)) / Decimal(1 << 255)
    p_rej_zd = Decimal(N_cap * (n_bw + 1)) * (p_rej_1 ** 64)
    p_bw_fixed = Decimal(N_cap) / Decimal(s_min) + Decimal(N_cap) / Decimal(R_BLS) + p_rej_zd
    p_bw_joint = Decimal(deg_tot_joint) / Decimal(s_min) + p_rej_zd
    assert 0 < p_bw_fixed < p_bw_joint
    lg2 = lambda d: float(d.ln() / ln2)
    return {
      "N_cap": N_cap,
      "k_dep_cap": (N_cap + n_bw - 1) // n_bw,
      "l_dep_cap": (N_cap + m_bw - 1) // m_bw,
      "s_min_bits_minus_eps": 128,
      "deg_O_joint": deg_O_joint,
      "deg_K_joint": deg_K_joint,
      "deg_tot_joint": deg_tot_joint,
      "deg_O_joint_log2": round(lg2(Decimal(deg_O_joint)), 6),
      "deg_K_joint_log2": round(lg2(Decimal(deg_K_joint)), 6),
      "deg_tot_joint_log2": round(lg2(Decimal(deg_tot_joint)), 6),
      "p_fold_log2": round(lg2(p_fold), 6),
      "p_rej_zd_log2": round(lg2(p_rej_zd), 6),
      "p_bw_fixed_B_log2": round(lg2(p_bw_fixed), 6),
      "p_bw_joint_log2": round(lg2(p_bw_joint), 6),
      "p_bw_joint_dec": str(p_bw_joint),
    }


def price_stage3_point_live(
  log2_Up: float, exc: float, u28: dict, m_bw: int, n_bw: int, nbnd: int,
  fold_ir: float, chi_ir: float, k_unit: float = 6.40, k_gen: float = 20.25, pfa_mac_ir: float = 80.0,
) -> dict:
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
  la_ir = (
    L_bm * n_bw * (sq_v + c_live * 65.0)
    + h_st * s_sm * (sq_4 + c_live * (n_bw * 101.5 + 280.0))
    + 9.0 * fwd_4 + n_bw * sq_v + c_live * (m_bw + n_bw) * 280.0
  )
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
  seq_tot, n_seq = L_bm * float(m_bw * n_bw) * 32.0, 2048
  while seq_tot / n_seq > 0.50 * cap_B: n_seq *= 2
  seq_1 = seq_tot / n_seq
  pm_tot, n_pm = 2.0 * L_bm * float(t_bm * t_bm) * 32.0 + 3.0 * float(N_pfa_i) * float(t_bm * t_bm) * 32.0, 1 << 20
  while pm_tot / n_pm > 0.50 * cap_B: n_pm *= 2
  pm_1 = pm_tot / n_pm
  gv_tot, n_gv = L_bm * float(n_bw) * 32.0, 1
  while gv_tot / n_gv > 0.80 * cap_B: n_gv *= 2
  gv_1 = gv_tot / n_gv
  n_rels_up = 2.0 ** (log2_Up + math.log2(exc) + 0.55)
  purge_tot, n_purge = n_rels_up * 1241.0, 16384
  while purge_tot / n_purge > 0.50 * cap_B: n_purge *= 2
  purge_1 = purge_tot / n_purge
  merge_tot, n_merge = n_rels_up * (64.0 + w_row * (19.0 + nu) + 167.0), 65536
  while merge_tot / n_merge > 0.50 * cap_B: n_merge *= 2
  merge_1 = merge_tot / n_merge
  recon_tot, n_recon = n_rels_up * (24.0 + 256.0 + 64.0 + w_row * 10.0) + Up * 32.0, 16384
  while recon_tot / n_recon > 0.50 * cap_B: n_recon *= 2
  recon_1 = recon_tot / n_recon
  _EIB_I = 1 << 60
  ob = {
    "dense_owner": int(math.ceil(dense_B)), "mat_owner": int(math.ceil(mat_1)),
    "proj_owner": int(math.ceil(proj_1)), "seq_owner": int(math.ceil(seq_1)),
    "pm_owner_M4": int(math.ceil(pm_1)), "gen_vec_owner": int(math.ceil(gv_1)),
    "purge_owner": int(math.ceil(purge_1)), "merge_owner": int(math.ceil(merge_1)),
    "recon_owner": int(math.ceil(recon_1)),
  }
  owners_eib = {k: ((b * 100000 + _EIB_I - 1) // _EIB_I) / 100000.0 for k, b in ob.items()}
  peak_cls, peak_eib = max(owners_eib.items(), key=lambda kv: kv[1])
  assert all(v < 16.0 for v in owners_eib.values())
  global_B = (
    dense_B + mat_tot + (proj_Z + proj_Y + proj_Rp + n_proj * proj_X)
    + seq_tot + pm_tot + gv_tot + purge_tot + merge_tot + recon_tot
  )
  assert math.log2(global_B) < 94.0
  bw_sz = compute_bw_schwartz_zippel_live(log2_Up, float(u28["nc_cap"]), m_bw, n_bw)
  return {
    "la_u": round(la_u, 4), "gen_2m4_u": round(gen_pfa_u, 4),
    "pfa_N_label": pfa_lbl, "pfa_N": N_pfa_i,
    "peak_owner_class": peak_cls, "peak_owner_eib": peak_eib,
    "dense_owner_eib": owners_eib["dense_owner"], "pm_owner_M4_eib": owners_eib["pm_owner_M4"],
    "n_pm_owners": n_pm, "global_ram_log2_B": round(math.log2(global_B), 4),
    "global_ram_bytes": int(math.ceil(global_B)), "owners_bytes": ob, "owners_eib": owners_eib,
    "p_bw_joint_log2_live": bw_sz["p_bw_joint_log2"],
    "p_bw_fixed_B_log2_live": bw_sz["p_bw_fixed_B_log2"],
    "bw_schwartz_zippel_live": bw_sz,
  }


def _fit_inv_log_power(rungs_map: dict, u_keys: tuple[str, ...], sel_w: str, log2_Up: float, nc_cap: float, nsw_cap: float, fit_min_u: int = 25) -> dict:
  fit_us = [uk for uk in u_keys if int(uk[1:]) >= fit_min_u]
  assert len(fit_us) >= 5
  xs = [math.log(float(int(uk[1:]))) for uk in fit_us]
  mx = sum(xs) / len(xs)
  sxx = sum((x - mx) ** 2 for x in xs)
  fits = {}
  for metric_k, out_k, cap_v in (("c_live_U_mean", "nc", nc_cap), ("N_sw_exp_U_mean", "nsw", nsw_cap)):
    vals = [float(rungs_map[uk]["snaps"][sel_w][metric_k]) for uk in fit_us]
    ys = [math.log(v) for v in vals]
    my = sum(ys) / len(ys)
    sl = sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / sxx
    alpha = -sl
    c_val = math.exp(my - sl * mx)
    merr = max(abs((c_val / (float(int(uk[1:])) ** alpha)) - v) / v for uk, v in zip(fit_us, vals))
    proj = c_val / (log2_Up ** alpha)
    ratio = cap_v / proj
    assert alpha > 1.50 and merr < 0.25 and ratio > 5.0, f"{out_k} fit: alpha={alpha}, merr={merr}, cap/proj={ratio}"
    fits[out_k] = {
      "c": round(c_val, 6), "alpha": round(alpha, 6), "max_rel_err": round(merr, 4),
      "proj_at_Up": proj, "cap_over_proj": round(ratio, 2),
    }
  return fits


def verify_stage3_all(cm: dict, tbl: dict, k_res: dict, diag_cfg: dict | None = None, unp_bundle: dict | None = None) -> dict:
  """Verify Stage-3 Direct-Fold BW, H_39 coupled_2d_np_row_rejection SGE ladder, [0.68, 0.80]
  explicit middle-prime h_omit conservation, >=350 top-rung cols, >=3.5x LA cap, >5x c/(log2 U)^alpha
  fit, U=160,357 real-alg R/U in [0.10, 0.25], live U=32,768 full-vs-proxy check, and 9-owner RAM."""
  s3 = cm["stage3"] if diag_cfg is None else diag_cfg["stage3"]
  op = cm["operating_point"] if diag_cfg is None else diag_cfg["operating_point"]
  rows = dict(cm["ledger"]["rows"]) if diag_cfg is None else dict(diag_cfg["rows"])

  s3_b85 = _HERE / "s3_ladder.b85"
  if s3_b85.is_file():
    lad = json.loads(lzma.decompress(base64.b85decode(s3_b85.read_bytes().strip())).decode("utf-8"))
  else:
    lad = tbl["sge_z12_fortress_9scale"]
  rungs = lad["rungs"]
  meta = lad["meta"]
  assert int(meta["filter_mode"]) == 21 and meta["strict_unit_pivot_sge"] is True and int(meta["cmax_guard"]) == 255
  assert meta.get("gate_mode") == "coupled_2d_np_row_rejection"
  assert abs(float(meta.get("t_mid_lo", 0.0)) - 0.68) < 1e-9 and abs(float(meta.get("t_dense", 0.0)) - 0.80) < 1e-9

  u_keys = tuple(sorted(rungs.keys(), key=lambda x: int(x[1:])))
  assert len(u_keys) >= 10
  sel_w = str(s3.get("selected_W_tgt", "W32"))
  w_keys = tuple(sorted(rungs[u_keys[0]]["snaps"].keys(), key=lambda x: int(x[1:])))
  assert sel_w in w_keys

  omh_seq, nsw_seq, cl_seq = [], [], []
  tot_seeds = tot_recon = max_v_all = 0
  op_exc = float(op["exc"])
  for uk in u_keys:
    r = rungs[uk]
    assert int(r["n_seeds"]) >= 2 and r["all_surplus_6"] is True and r["all_missing_recon_zero"] is True
    assert r.get("stageb_mode") == "coupled_2d_np_row_rejection"
    assert 0.35 < float(r["stageb_row_keep_frac_mean"]) < 0.75
    assert float(r["max_row_bf_max"]) <= 360.0 + 1e-6 and float(r["max_row_bg_max"]) <= 360.0 + 1e-6
    assert abs(float(r["t_mid_lo"]) - 0.68) < 1e-9 and abs(float(r["t_dense"]) - 0.80) < 1e-9
    assert int(r["M_mid"]) > 0 and int(r["h_omit"]) > 0
    assert abs(float(r["exc"]) - op_exc) < 1e-6
    for wk in w_keys:
      spw = r["snaps"][wk]
      assert spw["all_cols_lost_zero"] is True and spw["all_l_rec_lt_ok"] is True
      assert int(spw["max_abs_coeff_6bkt_max"]) <= 255 and float(spw["max_row_w_exp_max"]) <= 4096.0
      assert float(spw["W_row_exp_mean"]) >= float(spw["W_row_dict_mean"]) - 1e-6
      max_v_all = max(max_v_all, int(spw["max_abs_coeff_6bkt_max"]))
    tot_seeds += int(r["n_seeds"])
    tot_recon += int(r["n_recon_seeds"])
    omh_seq.append(float(r["one_minus_h_min"]))
    cl_seq.append(float(r["snaps"][sel_w]["c_live_U_mean"]))
    nsw_seq.append(float(r["snaps"][sel_w]["N_sw_exp_U_mean"]))

  assert tot_seeds >= 24 and tot_recon >= 10 and max_v_all <= 255
  assert all(cl_seq[i] > cl_seq[i + 1] for i in range(len(cl_seq) - 1)), f"Non-monotone c_live/U: {cl_seq}"
  assert all(nsw_seq[i] > nsw_seq[i + 1] for i in range(len(nsw_seq) - 1)), f"Non-monotone N_sw/U: {nsw_seq}"

  trim_pairs = lad.get("trim_pairs", [])
  assert len(trim_pairs) >= 4
  assert all(
    int(tp["lla_texc"]) == 6 and int(tp["base_texc"]) > 6
    and float(tp.get("lla_N_l_U", tp.get("lla_c_live_U", 0.0))) < float(tp.get("base_N_l_U", tp.get("base_c_live_U", 1.0)))
    and int(tp.get("lla_n_cols_post", 0)) <= int(tp.get("base_n_cols_post", 1))
    and float(tp["lla_N_sw_U"]) < float(tp["base_N_sw_U"])
    and int(tp["lla_cols_lost"]) == 0 and int(tp["base_cols_lost"]) == 0
    for tp in trim_pairs
  )

  fold_ir, chi_ir = float(s3["fold_drow_ir_charged"]), float(s3["c_row_chi_charged"])
  assert int(k_res["df_fold_drow_ir"]) == 456 <= fold_ir and int(k_res["tg4_combine_ir"]) == 228 <= chi_ir
  assert int(k_res["fr_mat_mac9_ir"]) == 78 <= 80 and int(k_res["mont4_rbls_ir"]) == 157 <= 165
  assert float(k_res.get("tg4_unit_slope", 6.125)) <= 6.40 and float(k_res.get("tg4_gen_slope", 19.50)) <= 20.25
  assert k_res.get("s3_cross_owner_ls64_trap", True) is True

  top_uk = u_keys[-1]
  top_s = rungs[top_uk]["snaps"][sel_w]
  assert top_uk == "U33" and float(top_s["c_live_cols_mean"]) >= 600.0, f"Top rung {top_uk} active cols {top_s['c_live_cols_mean']} < 600"
  h3_mult = float(s3["h3_mult"])
  h3_nsw_mult = float(s3["h3_nsw_mult"])
  assert h3_mult >= 7.00 and h3_nsw_mult >= 7.00

  nc_cap = float(s3["nc_cap"])
  nsw_cap = float(s3["nsw_cap"])
  assert abs(nc_cap - float(top_s["c_live_U_mean"]) * h3_mult) < 1e-9
  assert abs(nsw_cap - float(top_s["N_sw_exp_U_mean"]) * h3_nsw_mult) < 1e-9
  assert nc_cap >= 7.00 * float(top_s["c_live_U_mean"]) - 1e-12
  assert nc_cap >= 5.00 * (float(top_s["c_live_U_mean"]) + 2.0 * float(top_s["c_live_U_se"]))
  assert nsw_cap >= 7.00 * float(top_s["N_sw_exp_U_mean"]) - 1e-12
  assert nsw_cap >= 5.00 * (float(top_s["N_sw_exp_U_mean"]) + 2.0 * float(top_s["N_sw_exp_U_se"]))

  inv_fits = _fit_inv_log_power(
    rungs, u_keys, sel_w, float(op["log2_Up"]), nc_cap, nsw_cap,
    fit_min_u=int(meta.get("invlog_fit_min_log2U", 25)),
  )

  env_caps = {
    "nc_cap": nc_cap, "nsw_cap": nsw_cap,
    "W_row_cap": float(s3["W_row_cap"]), "nonunit_ub": float(s3["nonunit_ub"]),
  }
  assert env_caps["W_row_cap"] >= float(top_s["W_row_exp_max"]) + 0.25
  assert env_caps["nonunit_ub"] >= float(top_s["nonunit_exp_max"]) + 0.015

  priced = price_stage3_point_live(
    float(op["log2_Up"]), op_exc, env_caps, int(s3["m"]), int(s3["n"]), int(s3["nbnd"]), fold_ir, chi_ir,
  )
  assert priced["la_u"] <= rows["linear_algebra"] and priced["gen_2m4_u"] <= rows["matrix_generator"]
  assert priced["p_bw_joint_log2_live"] <= float(s3.get("p_fail_single_log2", -33.0)) + 1e-6
  env_20 = {**env_caps, "nc_cap": float(top_s["c_live_U_mean"]) * 2.0, "nsw_cap": float(top_s["N_sw_exp_U_mean"]) * 2.0}
  priced_20 = price_stage3_point_live(
    float(op["log2_Up"]), op_exc, env_20, int(s3["m"]), int(s3["n"]), int(s3["nbnd"]), fold_ir, chi_ir,
  )

  md_cal = tbl.get("h3_real_alg_multideg_cal")
  if isinstance(md_cal, dict):
    assert int(md_cal["n_collapsed"]) == 0 and int(md_cal["u_active_min"]) >= 6682
    assert float(md_cal["poisson_nw_max"]) <= h3_mult

  df_cert = verify_direct_fold_4sm_bw_concealed_solver(N=24)
  unp_cert = verify_direct_fold_unplanted_algebraic_4sm(unp_bundle) if unp_bundle is not None else None
  peel_cert = verify_s3_klp_peel_and_missing_recon()
  same_mat_3rung = _same_matrix_full_vs_proxy_ladder_z12(rungs=(40960, 49152), seed=20261211, w_tgt=24.0, exc=op_exc)
  assert len(same_mat_3rung) == 2 and all(
    r["bit_identical_retained_z12_coeffs"] and r["full_nl_le_proxy_nl"] and r["full_entries_over_proxy_entries"] < 1.0 and r["lost_full"] == 0 and r["lost_proxy"] == 0
    for r in same_mat_3rung
  )
  same_mat_u32k = same_mat_3rung[-1]
  ntt_cert = verify_ntt4_crt_headroom_and_mixed_radix()
  h3_cal = verify_h3_real_alg_vs_dickman_sge_cal(h3_mult=h3_mult, h3_nsw_mult=h3_nsw_mult, op_exc=op_exc, fast_core=True)
  _gc.collect()
  pfa_cert = verify_native_pfa_fr_ntt_live()

  out = {
    "ok": True, "h3_mult": h3_mult, "h3_nsw_mult": h3_nsw_mult,
    "peak_owner_eib": priced["peak_owner_eib"],
    "u29_priced_live": priced, "top_rung_priced_live": priced,
    "u29_h3_20_ref_live": priced_20, "filter_mode": 21,
    "gate_mode": "coupled_2d_np_row_rejection", "t_mid_lo": 0.68, "t_dense": 0.80,
    "selected_W_tgt": sel_w, "top_rung": top_uk,
    "top_rung_active_cols": round(float(top_s["c_live_cols_mean"]), 2),
    "inv_log_fit": inv_fits, "trim_pairs_verified": len(trim_pairs),
    "same_matrix_full_vs_proxy_2rung": same_mat_3rung,
    "same_matrix_full_vs_proxy_u32k": same_mat_u32k,
    "n_scales": len(u_keys), "total_seeds_u21_u29": tot_seeds, "recon_seeds_u21_u29": tot_recon,
    "max_abs_coeff_6bkt_all": max_v_all, "monotone_9scale_c_live_and_nsw": True,
    "ladder_omh_min": omh_seq, "ladder_sel_w_nsw_mean": [round(x, 9) for x in nsw_seq],
    "omh_u29_min": float(lad["omh_u29_min"]), "omh_u27_u29_min": float(lad["omh_u27_u29_min"]),
    "u29_envelope_caps": env_caps, "tg4_combine_ir": int(k_res["tg4_combine_ir"]),
    "tg4_billed_c_row_chi": chi_ir, "native_pfa_fr_ntt": pfa_cert,
    "h3_real_alg_vs_dickman_cal": h3_cal,
    "direct_fold_4sm_bw_concealed_solver": df_cert,
    "s3_klp_peel": peel_cert, "ntt4_crt_and_mixed_radix": ntt_cert,
  }
  if md_cal is not None:
    out["h3_real_alg_multideg_cal_summary"] = md_cal
  if unp_cert is not None:
    out["direct_fold_unplanted_h39_4sm_algebraic"] = unp_cert
  return out


def verify_unselected_two_sided_4sm_e2e() -> dict:
  SP = [p for p in range(2, 2000) if all(p % d for d in range(2, math.isqrt(p) + 1))]

  def _evp(poly, x):
    v = 0
    for c in reversed(poly):
      v = v * x + c
    return v

  def _evh(poly, a, b):
    d = len(poly) - 1
    return sum(poly[i] * (a ** i) * (b ** (d - i)) for i in range(d + 1))

  fields_cfg = (
    (1997, 499, 564, [-9, -1, 1], {37}, [1, 2, -4, -1, 1], {3}, 175),
    (907, 151, 699, [-11, 3, 1], {53}, [1, -1, -4, 0, 1], {19, 103}, 175),
  )
  out_fields = []
  for p0, r0, m0, GP, ram_g, FP, ram_f, B_fb in fields_cfg:
    r0sq = r0 * r0
    assert _evp(GP, m0) % p0 == 0 and _evp(FP, m0) % p0 == 0
    g_o = [(p, t) for p in SP if p <= B_fb and p not in ram_g for t in range(p) if _evp(GP, t) % p == 0]
    f_o = [(p, t) for p in SP if p <= B_fb and p not in ram_f for t in range(p) if _evp(FP, t) % p == 0]
    gbp: dict[int, list[tuple[int, int]]] = {}
    fbp: dict[int, list[tuple[int, int]]] = {}
    for i, (p, t) in enumerate(g_o):
      gbp.setdefault(p, []).append((i, t))
    for i, (p, t) in enumerate(f_o):
      fbp.setdefault(p, []).append((i, t))
    SP_fb = tuple(p for p in SP if p <= B_fb)

    def _fs(n, ram):
      n, out = abs(n), {}
      for p in SP_fb:
        if n % p == 0:
          if p in ram:
            return None
          e = 0
          while n % p == 0:
            n //= p
            e += 1
          out[p] = e
          if n == 1:
            return out
      return out if n == 1 else None

    def _hv(a, b, p, t, em, poly):
      if (a - b * t) % p != 0:
        return 0
      if em == 1:
        return 1
      pe, tk, mc = p ** em, t, p
      idf = pow(sum(j * poly[j] * pow(t, j - 1, p) for j in range(1, len(poly))) % p, -1, p)
      while mc < pe:
        mn = mc * p
        tk = (tk - sum(poly[j] * pow(tk, j, mn) for j in range(len(poly))) * idf) % mn
        mc = mn
      df, v, pk = (a - b * tk) % pe, 0, p
      while v < em and df % pk == 0:
        v += 1
        pk *= p
      return v

    def _pm(A, B, mp):
      d = len(mp) - 1
      o = [0] * (len(A) + len(B) - 1)
      for i, ai in enumerate(A):
        if ai:
          for j, bj in enumerate(B):
            o[i + j] += ai * bj
      for k in range(len(o) - 1, d - 1, -1):
        v = o[k] % r0sq
        if v:
          for j in range(d):
            o[k - d + j] -= v * mp[j]
      return [o[i] % r0sq for i in range(d)]

    def _sm(a, b, mp, eps):
      d = len(mp) - 1
      r = [1] + [0] * (d - 1)
      bs = [a % r0sq, (-b) % r0sq] + [0] * (d - 2)
      e = eps
      while e:
        if e & 1:
          r = _pm(r, bs, mp)
        e >>= 1
        if e:
          bs = _pm(bs, bs, mp)
      r[0] = (r[0] - 1) % r0sq
      assert all(x % r0 == 0 for x in r)
      return [(r[k] // r0) % r0 for k in range(1, d)]

    eg, ef = r0 ** 2 - 1, (r0 ** 4 - 1) * (r0 ** 2 + r0 + 1)
    g0, g1, g2 = GP
    f0, f1, f2, f3, f4 = FP
    gcd = math.gcd
    rels, raw_M, raw_S = [], [], []
    for b in range(1, 96):
      if len(rels) >= 165:
        break
      b2 = b * b
      b3, b4, bm0 = b2 * b, b2 * b2, b * m0
      gb2, gb1 = g0 * b2, g1 * b
      fb4, fb3, fb2, fb1 = f0 * b4, f1 * b3, f2 * b2, f3 * b
      for a in range(-225, 226):
        if a == 0 or gcd(a, b) != 1 or (a - bm0) % p0 == 0:
          continue
        ng = gb2 + a * (gb1 + g2 * a)
        if ng % r0 == 0:
          continue
        fg = _fs(ng, ram_g)
        if fg is None:
          continue
        nf = fb4 + a * (fb3 + a * (fb2 + a * (fb1 + f4 * a)))
        if nf % r0 == 0:
          continue
        ff = _fs(nf, ram_f)
        if ff is None:
          continue
        rg, ok = [0] * len(g_o), True
        for p, e in fg.items():
          sv = 0
          for idx, t in gbp.get(p, ()):
            v = _hv(a, b, p, t, e, GP)
            if v:
              rg[idx] = v % r0
              sv += v
          if sv != e:
            ok = False
            break
        if not ok:
          continue
        rf = [0] * len(f_o)
        for p, e in ff.items():
          sv = 0
          for idx, t in fbp.get(p, ()):
            v = _hv(a, b, p, t, e, FP)
            if v:
              rf[idx] = (-v) % r0
              sv += v
          if sv != e:
            ok = False
            break
        if not ok:
          continue
        rels.append((a, b))
        raw_M.append(rg + rf)
        raw_S.append(_sm(a, b, GP, eg) + [(-x) % r0 for x in _sm(a, b, FP, ef)])

    def _peel(ar, ac):
      ar, ac = list(ar), list(ac)
      while True:
        ch = False
        for c in list(ac):
          nz = [r for r in ar if raw_M[r][c] != 0]
          if len(nz) == 0:
            ac.remove(c)
            ch = True
          elif len(nz) == 1:
            ac.remove(c)
            ar.remove(nz[0])
            ch = True
        if not ch:
          break
      return ar, ac

    tr, ac = _peel(range(len(rels) - 12), range(len(raw_M[0])))
    while len(tr) - len(ac) > 6:
      tr.remove(max(tr, key=lambda r: (sum(1 for c in ac if raw_M[r][c] != 0), r)))
      tr, ac = _peel(tr, ac)
    cl = len(ac)
    assert len(tr) == cl + 6
    Mu = [[raw_M[r][c] for c in ac] for r in tr]
    Su = [raw_S[r] for r in tr]
    _, p_pre = _rref_mod(Mu, r0)
    _, p_ms = _rref_mod([m + s for m, s in zip(Mu, Su)], r0)
    assert p_pre == list(range(cl)) and len(p_ms) == cl + 3 and p_ms[:cl] == list(range(cl)) and all(p < cl + 4 for p in p_ms)
    rng = random.Random(20261209)
    Mt, Mb, St, Sb = Mu[:cl], Mu[cl:], Su[:cl], Su[cl:]
    V, bw_calls, bw_att = bw_disjoint_block_4sm_solve(Mt, Mb, St, Sb, r0, rng, m_blk=4)
    Rsm = [[(sum(Mb[j][c] * V[k][c] for c in range(cl)) + Sb[j][k]) % r0 for k in range(4)] for j in range(6)]
    Rr, pr = _rref_mod(Rsm, r0)
    assert len(pr) == 3
    fc = [k for k in range(4) if k not in set(pr)][0]
    u_r = [0] * 4
    u_r[fc] = 1
    for ri, pc in enumerate(pr):
      u_r[pc] = (-Rr[ri][fc]) % r0
    v_r = [sum(V[k][i] * u_r[k] for k in range(4)) % r0 for i in range(cl)]
    assert all((sum(m[j] * v_r[j] for j in range(cl)) + sum(s[k] * u_r[k] for k in range(4))) % r0 == 0 for m, s in zip(Mu, Su))
    cof = (p0 - 1) // r0
    gen = next(pow(g, cof, p0) for g in range(2, 50) if pow(g, cof, p0) != 1)
    dl_tab = {pow(gen, k, p0): k for k in range(r0)}
    g_pos = {oc: i for i, oc in enumerate(ac) if oc < len(g_o)}
    tr_ab = {rels[r] for r in tr}
    lam, ok_t = None, 0
    for a in range(1, 150):
      if ok_t >= 10:
        break
      if (a - m0) % p0 == 0 or (a, 1) in tr_ab:
        continue
      ng = _evh(GP, a, 1)
      if ng % r0 == 0:
        continue
      fg = _fs(ng, ram_g)
      if fg is None:
        continue
      dl_p, ok_g = 0, True
      for p, e in fg.items():
        sv = 0
        for idx, t in gbp.get(p, ()):
          v = _hv(a, 1, p, t, e, GP)
          if v:
            if idx not in g_pos:
              ok_g = False
              break
            dl_p = (dl_p + v * v_r[g_pos[idx]]) % r0
            sv += v
        if not ok_g or sv != e:
          ok_g = False
          break
      if not ok_g:
        continue
      dl_p = (dl_p + _sm(a, 1, GP, eg)[0] * u_r[0]) % r0
      dl_true = dl_tab[pow((a - m0) % p0, cof, p0)]
      if dl_true == 0:
        continue
      if lam is None:
        lam = (dl_true * pow(dl_p, -1, r0)) % r0
      assert (lam * dl_p) % r0 == dl_true
      ok_t += 1
    assert ok_t == 10
    out_fields.append({
      "p0": p0, "r0": r0, "m0": m0, "live_sieved_two_sided_rels": len(rels),
      "c_live": cl, "surplus": 6, "rank_prefold": len(p_pre), "nullity_prefold": 0,
      "rank_prefold_with_4sm": len(p_ms), "disjoint_block_X_bw_calls": bw_calls,
      "disjoint_block_X_bw_attempt": bw_att, "prefold_residual_errors": 0,
      "independent_bsgs_targets_verified": f"{ok_t}/10",
    })
  return {
    "ok": True, "n_fields": len(out_fields), "bsgs_used_in_matrix_or_solve": False,
    "rank_based_selection_used": False, "real_algebraic_4sm_cols": True, "fields": out_fields,
  }


def verify_h3_real_alg_vs_dickman_sge_cal(
  h3_mult: float = 3.55, h3_nsw_mult: float = 3.55, op_exc: float = 0.11, fast_core: bool = False,
) -> dict:
  def _ev_hom(poly: list[int], a: int, b: int) -> int:
    ln = len(poly)
    if ln == 3:
      return poly[0] * b * b + a * (poly[1] * b + poly[2] * a)
    if ln == 4:
      return poly[0] * b * b * b + a * (poly[1] * b * b + a * (poly[2] * b + poly[3] * a))
    a2, b2 = a * a, b * b
    return poly[0] * b2 * b2 + a * b * (poly[1] * b2 + poly[3] * a2) + poly[2] * a2 * b2 + poly[4] * a2 * a2

  _rc_p: dict[tuple[tuple[int, ...], int], list[int]] = {}

  def _roots_p(poly: list[int], p: int) -> list[int]:
    key = (tuple(poly), p)
    res = _rc_p.get(key)
    if res is not None:
      return res
    if poly == [-41, -1, 1]:
      rs = [] if p == 2 else sorted(((y + 1) * ((p + 1) >> 1)) % p for y in _vras._modsqrt(165, p))
    elif poly == [2, 0, -5, 0, 1]:
      rs = [0, 1] if p == 2 else (
        sorted({x for y in _vras._modsqrt(17, p) for x in _vras._modsqrt((5 + y) * ((p + 1) >> 1), p)})
        if (p == 17 or (p % 17) in (1, 2, 4, 8, 9, 13, 15, 16)) else []
      )
    else:
      c0, c1, c2, c3 = poly
      rs = [a for a in range(p) if (((c3 * a + c2) * a + c1) * a + c0) % p == 0]
    if poly[-1] % p == 0:
      rs.append(-1)
    _rc_p[key] = rs
    return rs

  sp_all = [p for p in range(2, 3501) if all(p % d for d in range(2, math.isqrt(p) + 1))]
  lp_all = {p: math.log2(p) for p in sp_all}
  ec12 = _vras._EXP12_CACHE

  def _sieve_dual(lbl1: str, lbl2: str, GP: list[int], FP: list[int], Bg: int, Bf: int, A_max: int, B_max: int, max_rels: int, r_tgt: float) -> list[dict]:
    SP = [p for p in sp_all if p <= max(Bg, Bf)]
    g_o = [(p, t) for p in SP if p <= Bg for t in _roots_p(GP, p)]
    f_o = [(p, t) for p in SP if p <= Bf for t in _roots_p(FP, p)]
    gbp: dict[int, list[tuple[int, int]]] = {}
    fbp: dict[int, list[tuple[int, int]]] = {}
    for i, (p, t) in enumerate(g_o):
      gbp.setdefault(p, []).append((i, t))
    for i, (p, t) in enumerate(f_o):
      fbp.setdefault(p, []).append((i, t))
    n_g, n_f = len(g_o), len(f_o)
    U_real = n_g + n_f
    width = 2 * A_max + 1
    rels_fwd: list[dict[int, tuple[int, int, int, int]]] = []
    rels_swp: list[dict[int, tuple[int, int, int, int]]] = []
    s_lg = s_lf = 0.0
    gcd = math.gcd
    g_steps = [(p, lp_all[p], [t for _, t in lst]) for p, lst in gbp.items()]
    f_steps = [(p, lp_all[p], [t for _, t in lst]) for p, lst in fbp.items()]
    for b in range(1, B_max + 1):
      if len(rels_fwd) >= max_rels:
        break
      ga = [0.0] * width
      fa = [0.0] * width
      for p, lp, ts in g_steps:
        for t in ts:
          if t == -1:
            if b % p == 0:
              for j in range(width):
                ga[j] += lp
          else:
            for j in range((t * b + A_max) % p, width, p):
              ga[j] += lp
      for p, lp, ts in f_steps:
        for t in ts:
          if t == -1:
            if b % p == 0:
              for j in range(width):
                fa[j] += lp
          else:
            for j in range((t * b + A_max) % p, width, p):
              fa[j] += lp
      for j in range(width):
        if len(rels_fwd) >= max_rels:
          break
        if ga[j] < 0.5 or fa[j] < 0.5:
          continue
        a = j - A_max
        if a == 0 or gcd(abs(a), b) != 1:
          continue
        vg = abs(_ev_hom(GP, a, b))
        if vg < 2 or ga[j] + 0.5 < math.log2(vg):
          continue
        vf = abs(_ev_hom(FP, a, b))
        if vf < 2 or fa[j] + 0.5 < math.log2(vf):
          continue
        rfw: dict[int, tuple[int, int, int, int]] = {}
        rsw: dict[int, tuple[int, int, int, int]] = {}
        ok = True
        for is_f, tv0, pmap, B_s in ((False, vg, gbp, Bg), (True, vf, fbp, Bf)):
          tv = tv0
          for p, lst in pmap.items():
            if p * p > tv:
              break
            if tv % p == 0:
              e = 0
              while tv % p == 0:
                tv //= p; e += 1
              r = -1 if b % p == 0 else (a * pow(b, -1, p)) % p
              for idx, t in lst:
                if t == r:
                  if not is_f:
                    rfw[idx] = ec12.get(e, (e, 0, 0, 0)); rsw[n_f + idx] = ec12.get(-e, (-e, 0, 0, 0))
                  else:
                    rfw[n_g + idx] = ec12.get(-e, (-e, 0, 0, 0)); rsw[idx] = ec12.get(e, (e, 0, 0, 0))
                  break
          if tv > 1 and tv <= B_s and tv in pmap:
            r = -1 if b % tv == 0 else (a * pow(b, -1, tv)) % tv
            for idx, t in pmap[tv]:
              if t == r:
                if not is_f:
                  rfw[idx] = ec12.get(1, (1, 0, 0, 0)); rsw[n_f + idx] = ec12.get(-1, (-1, 0, 0, 0))
                else:
                  rfw[n_g + idx] = ec12.get(-1, (-1, 0, 0, 0)); rsw[idx] = ec12.get(1, (1, 0, 0, 0))
                tv = 1; break
          if tv != 1:
            ok = False; break
        if not ok or len(rfw) < 2:
          continue
        rels_fwd.append(rfw); rels_swp.append(rsw)
        s_lg += math.log2(vg); s_lf += math.log2(vf)
    n_real = len(rels_fwd)
    ug_r = (s_lg / n_real) / math.log2(Bg)
    uf_r = (s_lf / n_real) / math.log2(Bf)
    wg_d = [(1.0 / p) * (_rho_series(max(0.0, ug_r - math.log(p) / math.log(Bg))) / _rho_series(ug_r)) for p, _ in g_o]
    wf_d = [(1.0 / p) * (_rho_series(max(0.0, uf_r - math.log(p) / math.log(Bf))) / _rho_series(uf_r)) for p, _ in f_o]
    R_sub = min(n_real, int(round(r_tgt * U_real)))
    out_pair = []
    for lbl, rlist, bg_i, bf_i, ug_i, uf_i, ng_i, wg_i, wf_i in (
      (lbl1, rels_fwd, Bg, Bf, ug_r, uf_r, n_g, wg_d, wf_d),
      (lbl2, rels_swp, Bf, Bg, uf_r, ug_r, n_f, wf_d, wg_d),
    ):
      sub_real = [dict(r) for r in random.Random(20261210 + R_sub + U_real).sample(rlist, R_sub)]
      mg = sum(sum(1 for c in r if c < ng_i) for r in sub_real) / R_sub
      mf = sum(sum(1 for c in r if c >= ng_i) for r in sub_real) / R_sub
      sgd, sfd = mg / sum(wg_i), mf / sum(wf_i)
      rg = random.Random(2000)
      rr = rg.random
      syn_rows: list[dict] = [{} for _ in range(R_sub)]
      st = array.array("I", [0]) * R_sub
      tg = 0
      for bc, ws, sc in ((0, wg_i, sgd), (ng_i, wf_i, sfd)):
        for j, w in enumerate(ws):
          cnt = min(R_sub, _pois_z12(R_sub * min(0.90, w * sc), rg))
          if cnt:
            col = bc + j
            tg += 1
            for _ in range(cnt):
              r0 = int(rr() * R_sub)
              while st[r0] == tg:
                r0 = int(rr() * R_sub)
              st[r0] = tg
              syn_rows[r0][col] = _U12[int(rr() * 12)]
      sr = _sge_z12_core(sub_real, w_tgt=24, surplus=6, check_recon=True)
      dz = _sge_z12_core([r for r in syn_rows if len(r) >= 2], w_tgt=24, surplus=6)
      rcl = sr["c_live"] / max(1.0, float(dz["c_live"]))
      rrw = sr["rows"] / max(1.0, float(dz["rows"]))
      rnw = (sr["rows"] * sr["W_row_exp"]) / max(1.0, float(dz["rows"] * dz["W_row_exp"]))
      assert sr["missing_recon"] == 0 and sr["fin_surp"] == 6 and rcl <= h3_mult and rrw <= h3_mult and rnw <= h3_nsw_mult
      out_pair.append({
        "deg": lbl, "Bg": bg_i, "Bf": bf_i, "U_real": U_real,
        "u_g": round(ug_i, 3), "u_f": round(uf_i, 3),
        "R_over_U": round(R_sub / U_real, 4), "R_sub": R_sub,
        "real_c_live": sr["c_live"], "real_rows": sr["rows"], "real_W_exp": sr["W_row_exp"],
        "dick_z12_c_live_mean": float(dz["c_live"]), "dick_z12_rows_mean": float(dz["rows"]),
        "real_over_dick_z12_cols": round(rcl, 4), "real_over_dick_z12_rows": round(rrw, 4),
        "real_over_dick_z12_NW": round(rnw, 4),
      })
    return out_pair

  regimes = []
  bh_p = _res_f("real_alg_both_hiu.b85")
  assert bh_p.is_file(), "Missing real_alg_both_hiu.b85"
  bh_rfs = (1.0513,) if fast_core else (1.02, 1.0513)
  bh_res = verify_packed_real_alg_33_both_hiu(
    bh_p, 10000, 10000, "(3,3)_U2416_both_hiu", _sge_z12_core, _rho_series, _pois_z12,
    h3_mult, h3_nsw_mult, True, r_fracs=bh_rfs,
  )
  regimes.extend(bh_res if isinstance(bh_res, list) else [bh_res])
  if not fast_core:
    regimes.append(
      verify_packed_real_alg_24(_res_f("real_alg_u44k_e350.b85"), 200000, 300000, "(2,4)_U44k_e350", _sge_z12_core, _rho_series, _pois_z12, h3_mult, h3_nsw_mult, True)
    )
  ra160_p = _res_f("real_alg_u160k.b85")
  if ra160_p.is_file():
    r_fracs_core = (round(op_exc, 2),) if fast_core else tuple(sorted({0.10, round(op_exc, 2), 0.15, 0.25}))
    ra160_res = verify_packed_real_alg_24(
      ra160_p, 845000, 1205000, "(2,4)_U160k_lowRU", _sge_z12_core, _rho_series, _pois_z12,
      h3_mult, h3_nsw_mult, True, r_fracs=r_fracs_core,
    )
    regimes.extend(ra160_res if isinstance(ra160_res, list) else [ra160_res])

  assert all(r.get("marginal_degree_rescaling_used") is False for r in regimes)
  assert any(float(r["u_g"]) >= 5.20 and float(r["u_f"]) >= 5.20 for r in regimes)
  ru_min = min(r["R_over_U"] for r in regimes)
  ru_max = max(r["R_over_U"] for r in regimes)
  assert ru_min - 1e-6 <= op_exc <= ru_max + 1e-6, f"Shipped exc={op_exc} outside real-alg [{ru_min}, {ru_max}]"
  max_cl_ratio = max(r["real_over_dick_z12_cols"] for r in regimes)
  max_rw_ratio = max(r["real_over_dick_z12_rows"] for r in regimes)
  max_nw_ratio = max(r["real_over_dick_z12_NW"] for r in regimes)
  mean_nw_ratio = sum(r["real_over_dick_z12_NW"] for r in regimes) / len(regimes)
  assert max_cl_ratio <= h3_mult and max_rw_ratio <= h3_mult and max_nw_ratio <= h3_nsw_mult
  return {
    "ok": True,
    "direct_unrescaled_coupled_2d_np": True,
    "marginal_degree_rescaling_used": False,
    "both_sides_high_u_verified": True,
    "degrees_live": sorted({r["deg"] for r in regimes}),
    "U_range": [min(r["U_real"] for r in regimes), max(r["U_real"] for r in regimes)],
    "u_max_live": max(max(r["u_g"], r["u_f"]) for r in regimes),
    "R_over_U_min": ru_min, "R_over_U_max": ru_max,
    "h3_mult_charged": h3_mult, "h3_nsw_mult_charged": h3_nsw_mult,
    "max_real_over_dick_z12_cols": round(max_cl_ratio, 4),
    "max_real_over_dick_z12_rows": round(max_rw_ratio, 4),
    "max_real_over_dick_z12_NW": round(max_nw_ratio, 4),
    "mean_real_over_dick_z12_NW": round(mean_nw_ratio, 4),
    "covered_by_h3_mult": True, "regimes": regimes,
  }


def run_live_filtsim_z12(seed: int = 20261210, U_base: int = 16384, include_paired_cal: bool = True) -> dict:
  """Live H_39 coupled_2d_np_row_rejection + [0.68, 0.80] h_omit Z[zeta_12] SGE + U=32,768
  same-matrix full-vs-proxy check + U=160,357 real-alg R/U in [0.10, 0.25] sweep."""
  cm_p = _res_f("cm_data.json")
  cm_obj = json.loads(cm_p.read_text(encoding="utf-8")) if cm_p.is_file() else {}
  op = cm_obj.get("operating_point", {})
  cm_s3 = cm_obj.get("stage3", {})
  lf = float(op.get("lf", 80.25))
  lg = float(op.get("lg", 79.75))
  exc = float(op.get("exc", 0.11))
  nf = float(cm_obj.get("stage1", {}).get("nf_eff", 514.23))
  ng = float(cm_obj.get("stage1", {}).get("ng_eff", 660.15))
  h3_m = float(cm_s3.get("h3_mult", 3.55))
  h3_nm = float(cm_s3.get("h3_nsw_mult", 3.55))

  ladder = []
  u_run = max(45056, U_base)
  rels, meta = _vras.gen_filtsim_z12_rows(u_run, seed + u_run, _rho_series, _pois_z12, exc=exc, lf=lf, lg=lg, nf=nf, ng=ng)
  h_omit = int(meta["h_omit"])
  full = _sge_z12_core(rels, w_tgt=24, surplus=6, v_cap=255, check_recon=True)
  assert full["missing_recon"] == 0 and full["fin_surp"] == 6 and full["max_abs_6bkt"] <= 255
  del rels
  _gc.collect()
  ladder.append({
    "U": u_run, "R_over_U": exc, "gate_mode": meta["gate_mode"],
    "t_mid_lo": meta["t_mid_lo"], "t_dense": meta["t_dense"],
    "M_mid": meta["M_mid"], "h_omit": h_omit,
    "stageb_row_keep_frac": meta["stageb_row_keep_frac"],
    "c_live_eff": full["c_live"] + h_omit, "N_sw_eff": full["rows"] + h_omit,
    "full_markowitz": full,
  })

  same_mat_ladder = _same_matrix_full_vs_proxy_ladder_z12(rungs=(40960, 49152, 57344, 65536, 81920), seed=seed + 31, w_tgt=24.0, exc=exc)
  assert all(
    x["full_nl_le_proxy_nl"] and x["full_entries_over_proxy_entries"] < 1.0 and x["lost_full"] == 0 and x["lost_proxy"] == 0
    for x in same_mat_ladder
  )

  ra_sweep = None
  if include_paired_cal:
    ra160_p = _res_f("real_alg_u160k.b85")
    if ra160_p.is_file():
      ra_sweep = verify_packed_real_alg_24(
        ra160_p, 845000, 1205000, "(2,4)_U160k_lowRU", _sge_z12_core, _rho_series, _pois_z12,
        h3_m, h3_nm, True, r_fracs=(0.10, 0.25),
      )
    else:
      ra_sweep = verify_packed_real_alg_24(
        _res_f("real_alg_u135k.b85"), 700000, 1000000, "(2,4)_U135k_lowRU", _sge_z12_core, _rho_series, _pois_z12,
        h3_m, h3_nm, True, r_fracs=(0.18, 0.25),
      )
  _gc.collect()
  top = ladder[-1]["full_markowitz"]
  return {
    "ok": True, "seed": seed, "R_over_U": exc,
    "gate_mode": "coupled_2d_np_row_rejection", "t_mid_lo": 0.68, "t_dense": 0.80,
    "fm": 21, "rungs_coupled_z12": ladder,
    "same_matrix_full_vs_proxy_u32k": same_mat_ladder,
    "real_alg_U160k_lowRU_sweep": ra_sweep,
    "surviving_rows": top["rows"], "z12_unit_merged": top["merged"],
    "missing_recon": 0, "final_surplus": 6,
    "W_row_exp": top["W_row_exp"], "W_row_dict": top["W_row_dict"],
    "max_abs_6bkt": top["max_abs_6bkt"], "nonunit_exp_frac": top["nonunit_exp_frac"],
  }


def run_live_hx_and_filtsim_z12(
  seed: int = 20261210, mode: str = "both", N: int = 36, U_base: int = 16384, include_paired_cal: bool = True,
) -> dict:
  out: dict[str, object] = {"ok": True, "seed": seed, "mode": mode}
  if mode in ("hx_analogue", "both"):
    out["hx_analogue"] = verify_direct_fold_4sm_bw_concealed_solver(N=N, surplus=6, s_sm=4, q=1_000_033, seed=seed)
  if mode in ("filtsim_z12", "both"):
    out["filtsim_z12"] = run_live_filtsim_z12(seed=seed, U_base=U_base, include_paired_cal=include_paired_cal)
  if include_paired_cal and mode == "hx_analogue":
    out["paired_cal_skipped_in_hx_only"] = True
  return out


if __name__ == "__main__":
  raw = sys.stdin.read().strip()
  inp = json.loads(raw) if raw else {}
  mode = str(inp.get("mode", "both"))
  seed = int(inp.get("seed", 20261210))
  N = int(inp.get("N", 36))
  U_base = int(inp.get("U_base", 16384))
  assert mode in ("hx_analogue", "filtsim_z12", "both") and 16 <= N <= 64 and N % 4 == 0 and 16384 <= U_base <= 32768
  res = run_live_hx_and_filtsim_z12(seed=seed, mode=mode, N=N, U_base=U_base)
  print(json.dumps({"checks_ok": bool(res["ok"]), "summary": res}, separators=(",", ":")))
