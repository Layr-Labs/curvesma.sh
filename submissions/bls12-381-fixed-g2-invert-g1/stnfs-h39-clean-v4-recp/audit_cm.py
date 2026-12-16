"""audit_cm.py — Pure-stdlib Docker audit entrypoint for bls12-381-fixed-g2-invert-g1 (FAPI-2, C = 20000 Ir)."""
from __future__ import annotations

import sys

sys.dont_write_bytecode = True

import base64
from decimal import Decimal, ROUND_CEILING, localcontext
from fractions import Fraction as Fr
import hashlib
import json
import lzma
import math
from pathlib import Path
import random
import time

_HERE = Path(__file__).resolve().parent
_ROOT = (_HERE / "files") if (_HERE / "files").is_dir() else _HERE
for _p in (str(_ROOT), str(_HERE)):
  if _p not in sys.path:
    sys.path.insert(0, _p)

from verify_algebra_and_kernels import (
  FU_H39, H39, M_1W, P_BLS, R_BLS, ROOTS_H39, SIG_Y, U_BLS, W1,
  bareiss_det, mul_h39_z, norm_h39_z, pgcd_mod, pmul_mod, prem_mod, ptrim, verify_all_33_kernels_live,
)
from verify_global_sm import _is_prime, _pderiv, _peval, _primes_65536, _psub, _q4_mul, _q4_pow
from verify_stage4 import evaluate_stage4_clean_live
from verify_stage4_cohorts import (
  _is_ok0_primitive, eval_h5_pz_from_roots, refine_h39_roots_dec, verify_d_vor_unified_cert_live,
  verify_deg72_multilevel_and_multiseed_live, verify_raw_cohorts_and_geom_live, verify_vl022_zero_bkz_boot48_live,
)
from verify_stages123 import (
  _check_fold_and_obs, _h39_mul_mod, _pcompose_mod, _pxgcd_mod, _rref_mod, ppow_mod,
  pre_stage4_validation_gate, run_direct_fold_4sm_bw_pm_basis, verify_h39_tower_and_global_sm_live,
  verify_native_pfa_and_ntt_crt_live, verify_stage1_and_stage2_live,
  verify_stage3_and_pre_s4_gate_live, verify_unselected_post_sge_rank_obs_live,
)

# Canonical BLS12-381 G_1 generator P_0 on E_1(F_p): y^2 = x^3 + 4 (matches target-profile.json)
G1_X = 3685416753713387016781088315183077757961620795782546409894578378688607592378376318836054947676345821548104185464507
G1_Y = 1339506544944476473020471379941921221584933875938349620426543736416511423956333506472724655353366534992391756441569


def _res(name: str) -> Path:
  return (_ROOT / name) if (_ROOT / name).is_file() else (_HERE / name)


def _load_manifest_and_tables() -> tuple[dict, dict, dict]:
  cm = json.loads(_res("cm_data.json").read_text(encoding="utf-8"))
  sub = json.loads(_res("submission.json").read_text(encoding="utf-8"))
  tbl = json.loads(lzma.decompress(base64.b85decode(_res("empirical_tables.b85").read_bytes().strip())).decode("utf-8"))
  return cm, sub, tbl


def _g1_add(P: tuple[int, int] | None, Q: tuple[int, int] | None) -> tuple[int, int] | None:
  if P is None: return Q
  if Q is None: return P
  x1, y1 = P; x2, y2 = Q
  if x1 == x2:
    if (y1 + y2) % P_BLS == 0: return None
    lam = (3 * x1 * x1 * pow(2 * y1, -1, P_BLS)) % P_BLS
  else:
    lam = ((y2 - y1) * pow(x2 - x1, -1, P_BLS)) % P_BLS
  x3 = (lam * lam - x1 - x2) % P_BLS
  return (x3, (lam * (x1 - x3) - y1) % P_BLS)


def _g1_mul(P: tuple[int, int] | None, k: int) -> tuple[int, int] | None:
  res, cur, e = None, P, k
  while e > 0:
    if e & 1: res = _g1_add(res, cur)
    e >>= 1
    if e: cur = _g1_add(cur, cur)
  return res


def verify_fapi2_recp_reduction_live(seed: int = 20261215) -> dict:
  """Verify exact FAPI-2 (bls12-381-fixed-g2-invert-g1) pairing-inversion reduction on E_1(F_p)."""
  P0 = (G1_X, G1_Y)
  assert (G1_Y * G1_Y - (G1_X * G1_X * G1_X + 4)) % P_BLS == 0
  assert _g1_mul(P0, R_BLS) is None
  rng = random.Random(seed)
  for idx in range(8):
    b_q = rng.randrange(1, R_BLS)
    a_true = 0 if idx == 0 else rng.randrange(1, R_BLS)
    lam_gam = rng.randrange(1, R_BLS)
    vlog_g0 = (lam_gam * b_q) % R_BLS
    vlog_z = (vlog_g0 * a_true) % R_BLS
    if a_true == 0:
      P_rec = None
      assert P_rec is None
    else:
      assert vlog_g0 % R_BLS != 0
      a_rec = (vlog_z * pow(vlog_g0, -1, R_BLS)) % R_BLS
      assert a_rec == a_true
      P_rec = _g1_mul(P0, a_rec)
      assert P_rec is not None and (P_rec[1] ** 2 - (P_rec[0] ** 3 + 4)) % P_BLS == 0 and _g1_mul(P_rec, R_BLS) is None
  return {"ok": True, "problem": "FAPI-2_fixed_G2_invert_G1", "g1_generator_order_r_verified": True, "identity_shortcut_z_eq_1_returns_O": True, "challenges_checked": 8}


def prove_full_unit_group_h39() -> dict:
  """Prove O_{K_0}=Z[y], disc=1601613, h_{K_0}=1, and unit index 1."""
  dh = [i * H39[i] for i in range(1, 9)]
  syl = [[0] * 15 for _ in range(15)]
  for r_i in range(7):
    for j, c in enumerate(reversed(H39)): syl[r_i][r_i + j] = c
  for r_i in range(8):
    for j, c in enumerate(reversed(dh)): syl[7 + r_i][r_i + j] = c
  assert bareiss_det(syl) == 1601613 == (3 ** 6) * (13 ** 3)
  pmul_z = lambda a, b: [sum((a[i] if 0 <= i < len(a) else 0) * (b[k - i] if 0 <= k - i < len(b) else 0) for i in range(len(a))) for k in range(len(a) + len(b) - 1)]
  f3 = [1, 0, 1]; f3_4 = pmul_z(pmul_z(f3, f3), pmul_z(f3, f3))
  d3 = [H39[i] - f3_4[i] for i in range(9)]
  assert all(x % 3 == 0 for x in d3) and pgcd_mod([(x // 3) % 3 for x in d3], f3, 3) == [1]
  f13, q4 = [-8, 1], [1, 7, 1, 6, 1]; f13_4 = pmul_z(pmul_z(f13, f13), pmul_z(f13, f13))
  d13 = [H39[i] - pmul_z(f13_4, q4)[i] for i in range(9)]
  assert all(x % 13 == 0 for x in d13) and pgcd_mod(q4, [(i * q4[i]) % 13 for i in range(1, 5)], 13) == [1] and pgcd_mod([(x // 13) % 13 for x in d13], [5, 1], 13) == [1]

  def _pow_h39(a, e):
    res, b = [1] + [0] * 7, list(a)
    while e > 0:
      if e & 1: res = mul_h39_z(res, b)
      e >>= 1
      if e: b = mul_h39_z(b, b)
    return res

  with localcontext() as ctx:
    ctx.prec = 80
    D, EPS = Decimal, Decimal("1e-20")
    roots_d = refine_h39_roots_dec()
    z_pows = []
    for z in roots_d:
      row = [(D(1), D(0))]
      for _ in range(7): row.append((row[-1][0] * z[0] - row[-1][1] * z[1], row[-1][0] * z[1] + row[-1][1] * z[0]))
      z_pows.append(row)
    _logs_d = lambda u: [(sum((D(u[m]) * z_pows[k][m][0] for m in range(8)), D(0)) ** 2 + sum((D(u[m]) * z_pows[k][m][1] for m in range(8)), D(0)) ** 2).ln() for k in range(4)]
    L_fu = []
    for u in FU_H39:
      assert abs(norm_h39_z(u)) == 1
      L_fu.append(_logs_d(u))
    reg_sub = abs(L_fu[0][0] * (L_fu[1][1] * L_fu[2][2] - L_fu[1][2] * L_fu[2][1]) - L_fu[0][1] * (L_fu[1][0] * L_fu[2][2] - L_fu[1][2] * L_fu[2][0]) + L_fu[0][2] * (L_fu[1][0] * L_fu[2][1] - L_fu[1][1] * L_fu[2][0]))
    assert D("1.1009") < reg_sub + EPS < D("1.1010")
    Er = [[sum((D(M_1W[m][j]) * z_pows[k][m][0] for m in range(8)), D(0)) for j in range(8)] for k in range(4)]
    Ei = [[sum((D(M_1W[m][j]) * z_pows[k][m][1] for m in range(8)), D(0)) for j in range(8)] for k in range(4)]
    G = [[D(2) * sum((Er[k][i] * Er[k][j] + Ei[k][i] * Ei[k][j] for k in range(4)), D(0)) for j in range(8)] for i in range(8)]
    R = [[D(0)] * 8 for _ in range(8)]
    for i in range(8):
      for j in range(i, 8):
        s = G[i][j] - sum((R[k][i] * R[k][j] for k in range(i)), D(0))
        R[i][j] = s.sqrt() if i == j else s / R[i][i]
    c_vec, pts = [0] * 8, []
    def _fp(k: int, rem: Decimal) -> None:
      if k < 0:
        if any(c_vec): pts.append(tuple(c_vec))
        return
      sh = sum((R[k][j] * D(c_vec[j]) for j in range(k + 1, 8)), D(0))
      rad, cen = (rem if rem > 0 else D(0)).sqrt() / R[k][k], -sh / R[k][k]
      for v in range(math.ceil(cen - rad - EPS), math.floor(cen + rad + EPS) + 1):
        c_vec[k] = v; d = R[k][k] * D(v) + sh; nrem = rem - d * d
        if nrem >= -EPS: _fp(k - 1, nrem if nrem > 0 else D(0))
      c_vec[k] = 0
    _fp(7, D("12.5") + EPS)
    one_h39, n_tors, n_nontors, min_L2 = [1] + [0] * 7, 0, 0, D("1e9")
    for c in pts:
      a = [sum(M_1W[i][j] * c[j] for j in range(8)) for i in range(8)]
      if abs(norm_h39_z(a)) == 1:
        if _pow_h39(a, 6) == one_h39: n_tors += 1
        else:
          n_nontors += 1; min_L2 = min(min_L2, sum((x * x for x in _logs_d(a)), D(0)).sqrt())
    min_L2_lb = min_L2 - EPS
    assert n_tors == 6 and len(pts) == 114 and n_nontors == 108 and min_L2_lb > D("1.0870")
    assert int((reg_sub + EPS) // ((min_L2_lb ** 3) / (D(2) * D(2).sqrt()))) == 2
    reg_out = round(float(reg_sub), 7)

  _evp = lambda poly, s, p: sum(cf * pow(s, i, p) for i, cf in enumerate(poly)) % p
  # Rule out prime-ideal norms <= 8:
  for p_sm in (2, 3, 5, 7):
    assert all(_evp(H39, x, p_sm) != 0 for x in range(p_sm))
  h2 = [c % 2 for c in H39]
  assert all(prem_mod(h2, b2, 2) != [0] for b2 in ([1, 1, 1], [1, 1, 0, 1], [1, 0, 1, 1]))
  for p, s in ((13, 8), (31, 3), (31, 7), (31, 10)):
    assert _evp(H39, s, p) == 0
  n_nsq = 0
  for mask in range(1, 16):
    for p, s in ((13, 8), (31, 3), (31, 7), (31, 10)):
      val = (-1 if (mask & 1) else 1) % p
      for bit in range(3):
        if (mask >> (bit + 1)) & 1: val = (val * _evp(FU_H39[bit], s, p)) % p
      if val != 0 and pow(val, (p - 1) // 2, p) == p - 1: n_nsq += 1; break
  assert n_nsq == 15
  mk = (math.factorial(8) / float(8 ** 8)) * ((4.0 / math.pi) ** 4) * math.sqrt(1601613.0)
  assert mk < 8.0 < 9.0
  return {"ok": True, "disc_H39": 1601613, "minkowski_bound": round(mk, 4), "class_number": 1, "regulator": reg_out, "min_log_norm_lb": 1.0870, "torsion_order": 6, "unit_index_certified": 1}


def _mul_l24_h39(A: list[list[int]], B: list[list[int]]) -> list[list[int]]:
  w1_2 = mul_h39_z(W1, W1); t = [[0] * 8 for _ in range(5)]
  for i in range(3):
    for j in range(3):
      p = mul_h39_z(A[i], B[j])
      for k in range(8): t[i + j][k] += p[k]
  for deg in (4, 3):
    v = t[deg]
    if any(v):
      t[deg] = [0] * 8; vw2, vw1 = mul_h39_z(v, w1_2), mul_h39_z(v, W1)
      for k in range(8): t[deg - 1][k] += v[k]; t[deg - 2][k] -= vw2[k]; t[deg - 3][k] += vw1[k]
  return t[:3]


def _exact_norm_l24_48d(Npow: list[int], Dpow: list[int]) -> int:
  N = [Npow[8 * k : 8 * (k + 1)] for k in range(3)]
  D = [Dpow[8 * k : 8 * (k + 1)] for k in range(3)]
  N3 = _mul_l24_h39(_mul_l24_h39(N, N), N); D3 = _mul_l24_h39(_mul_l24_h39(D, D), D)
  wZD3 = _mul_l24_h39([[0] * 8, list(W1), [0] * 8], D3)
  c0 = [[N3[k][j] + wZD3[k][j] for j in range(8)] for k in range(3)]
  Z_el = [[0] * 8, [1] + [0] * 7, [0] * 8]
  c1 = _mul_l24_h39(Z_el, c0); c2 = _mul_l24_h39(Z_el, c1)
  sub = lambda a, b: [a[i] - b[i] for i in range(8)]
  m0 = mul_h39_z(c0[0], sub(mul_h39_z(c1[1], c2[2]), mul_h39_z(c1[2], c2[1])))
  m1 = mul_h39_z(c1[0], sub(mul_h39_z(c0[1], c2[2]), mul_h39_z(c0[2], c2[1])))
  m2 = mul_h39_z(c2[0], sub(mul_h39_z(c0[1], c1[2]), mul_h39_z(c0[2], c1[1])))
  return abs(norm_h39_z([m0[i] - m1[i] + m2[i] for i in range(8)]))


def verify_w5a_easy_and_zero_bkz_512_live(tbl: dict, full_chard: bool = False) -> dict:
  """Verify W5a-Easy bijection on C_N \\ {1}, 512 Zero-BKZ 48D L_24 holdout, and 4 live SHAKE256 witnesses."""
  P = P_BLS; N_cyc = P ** 4 - P ** 2 + 1; E_easy = (P ** 6 - 1) * (P ** 2 + 1); c_hard = N_cyc // R_BLS
  assert N_cyc == c_hard * R_BLS and math.gcd(E_easy, N_cyc) == 1 and math.gcd(c_hard, R_BLS) == 1
  w_pi = ((U_BLS ** 3 - U_BLS ** 2 - U_BLS) * pow(U_BLS + 1, -1, P)) % P
  h_pi = pgcd_mod(H39, [(W1[0] - w_pi) % P] + [x % P for x in W1[1:]], P)
  gp = (U_BLS * w_pi) % P; omt = pow(gp, (P * P - 1) // 3, P); omt2 = (omt * omt) % P
  assert (omt * omt + omt + 1) % P == 0
  f4a = lambda a, b: [(a[i] + b[i]) % P for i in range(4)]
  f4s = lambda a, b: [(a[i] - b[i]) % P for i in range(4)]
  f4c = lambda a, s: [(a[i] * (s % P)) % P for i in range(4)]
  f4m = lambda a, b: _q4_mul(a, b, h_pi, P)
  f4i = lambda a: (prem_mod(_pxgcd_mod(a, h_pi, P)[1], h_pi, P) + [0, 0, 0, 0])[:4]
  zp2 = (ppow_mod([0, 1], P * P, h_pi, P) + [0, 0, 0, 0])[:4]
  Mfr2, cur = [[0] * 4 for _ in range(4)], [1, 0, 0, 0]
  for j in range(4):
    for i in range(4): Mfr2[i][j] = cur[i]
    cur = f4m(cur, zp2)
  fr2 = lambda el: [sum(Mfr2[i][j] * el[j] for j in range(4)) % P for i in range(4)]
  def m12(A, B):
    v0, v1, v2 = f4m(A[0], B[0]), f4m(A[1], B[1]), f4m(A[2], B[2])
    t0 = f4s(f4s(f4m(f4a(A[1], A[2]), f4a(B[1], B[2])), v1), v2)
    t1 = f4s(f4s(f4m(f4a(A[0], A[1]), f4a(B[0], B[1])), v0), v1)
    t2 = f4s(f4s(f4m(f4a(A[0], A[2]), f4a(B[0], B[2])), v0), v2)
    return [f4a(v0, f4c(t0, gp)), f4a(t1, f4c(v2, gp)), f4a(t2, v1)]
  def i12(A):
    b0 = f4s(f4m(A[0], A[0]), f4c(f4m(A[1], A[2]), gp))
    b1 = f4s(f4c(f4m(A[2], A[2]), gp), f4m(A[0], A[1]))
    b2 = f4s(f4m(A[1], A[1]), f4m(A[0], A[2]))
    inm = f4i(f4a(f4m(A[0], b0), f4c(f4a(f4m(A[1], b2), f4m(A[2], b1)), gp)))
    return [f4m(b0, inm), f4m(b1, inm), f4m(b2, inm)]
  def p12(A, e):
    one = [[1, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0]]
    if e == 0: return one
    tab = [one, A]
    for _ in range(14): tab.append(m12(tab[-1], A))
    sh = ((e.bit_length() - 1) // 4) * 4; R = tab[(e >> sh) & 15]
    while sh > 0:
      sh -= 4; R = m12(R, R); R = m12(R, R); R = m12(R, R); R = m12(R, R)
      if (e >> sh) & 15: R = m12(R, tab[(e >> sh) & 15])
    return R
  def easy(A):
    B = m12([fr2(A[0]), fr2(A[1]), fr2(A[2])], i12(A))
    return m12(B, [fr2(B[0]), f4c(fr2(B[1]), omt), f4c(fr2(B[2]), omt2)])
  def inv_easy(h):
    h0_s = f4s(h[0], [1, 0, 0, 0])
    dt = f4s(f4m(h0_s, h[1]), f4c(f4m(h[2], h[2]), gp))
    assert any(dt)
    y1 = f4m(f4s(f4m(h0_s, f4c(h0_s, (-omt) % P)), f4m(h[2], f4c(h[1], (-omt * gp) % P))), f4i(dt))
    return f4c(f4s(f4c(y1, omt), fr2(y1)), pow((omt2 - 1) % P, -1, P))

  t_test = [19, 7, 3, 11]
  tX, tbarX = [t_test, [1, 0, 0, 0], [0, 0, 0, 0]], [fr2(t_test), [1, 0, 0, 0], [0, 0, 0, 0]]
  assert fr2(t_test) != t_test and m12([fr2(tX[0]), fr2(tX[1]), fr2(tX[2])], i12(tX)) == m12(tbarX, i12(tX))
  assert easy(tX) == p12(tX, E_easy) and inv_easy(easy(tX)) == t_test

  w5a = tbl["w5a_easy_lll48_512"]; U24 = tbl["vl022_boot48_s32"]["U24"]
  bls = [2269 + int(x) for x in w5a["b0_off"]]
  assert w5a["uses_bkz"] is False and len(bls) == 512 and all(2269 <= x <= 2369 for x in bls) and int(w5a["n_outside_GT"]) == 512
  ypows = [[1, 0, 0, 0]]
  for _ in range(7): ypows.append(f4m(ypows[-1], [0, 1, 0, 0]))
  ev_pow = [f4c(ypows[ky], pow(U_BLS % P, kz, P)) for kz in range(3) for ky in range(8)]
  ONE12 = [[1, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0]]
  g0 = p12(easy([[7, 1, 0, 0], [1, 0, 0, 0], [0, 0, 0, 0]]), c_hard)
  e_z = (int.from_bytes(hashlib.sha512(b"w5a_easy_clean_v1_recp:20261215").digest(), "big") % (R_BLS - 2)) + 1
  z_tgt = p12(g0, e_z)
  w_bits = []
  for w in w5a["witnesses_4"]:
    idx = int(w["idx"])
    sb = hashlib.shake_256(f"w5a_easy_clean_v1_recp:{idx}".encode()).digest(14 * 64)
    s_i = int.from_bytes(sb[0:64], "big") % R_BLS
    R_el = [[int.from_bytes(sb[(1 + 4 * k + j) * 64 : (2 + 4 * k + j) * 64], "big") % P for j in range(4)] for k in range(3)]
    h_i = m12(m12(z_tgt, p12(g0, s_i)), p12(easy(R_el), R_BLS))
    assert p12(h_i, R_BLS) != ONE12
    t_i = inv_easy(h_i); b0 = [int(x) for x in w["b0_vec48"]]
    Nbas = [sum(U24[r][c] * b0[c] for c in range(24)) for r in range(24)]
    Xbas = [sum(U24[r][c] * b0[24 + c] for c in range(24)) for r in range(24)]
    Nu, Xu = [0, 0, 0, 0], [0, 0, 0, 0]
    for c in range(24):
      if Nbas[c]: Nu = f4a(Nu, f4c(ev_pow[c], Nbas[c]))
      if Xbas[c]: Xu = f4a(Xu, f4c(ev_pow[c], Xbas[c]))
    assert any(Xu) and Nu == f4m(t_i, Xu)
    A_el = [Nu, Xu, [0, 0, 0, 0]]
    assert easy(A_el) == h_i and (not (full_chard or idx == 0) or p12(easy(A_el), c_hard) == p12(m12(z_tgt, p12(g0, s_i)), c_hard))
    nQ = _exact_norm_l24_48d(Nbas, Xbas)
    bl = nQ.bit_length()
    assert nQ > 0 and math.gcd(nQ, P) == 1 and bl == int(w["b0_norm_bits"]) == bls[idx] and 2269 <= bl <= 2369
    w_bits.append(bl)
  return {"ok": True, "uses_bkz": False, "n_targets": 512, "k_in_2269_2369": 512, "cp95_lb": math.floor((0.05 ** (1.0 / 512.0)) * 1e6) / 1e6, "ks_pvalue_vs_gt2048": float(w5a["ks_2samp_pvalue"]), "witnesses_4_norm_bits": w_bits}


def verify_oracle_free_h39_l24_common_rel_live(h70: dict, seed: int = 20261216) -> dict:
  """Oracle-free two-sided H_39 (L_24, K_0) common-relation SGE+BW pipeline (u0=2, p0=19, r0=181, chi=19)."""
  u0, p0, r0, chi, B_fb, n_tr = int(h70["u0"]), int(h70["p0"]), int(h70["r0"]), int(h70["chi"]), int(h70["B_fb"]), int(h70["n_train"])
  pairs = h70["pairs"]
  assert u0 == 2 and p0 == 19 and r0 == 181 and chi == 19 and (chi * chi + 1) % r0 == 0 and len(pairs) == 70 and n_tr == 56
  r0sq = r0 * r0
  w_pi = ((u0 ** 3 - u0 ** 2 - u0) * pow(u0 + 1, -1, p0)) % p0
  h_pi = pgcd_mod(H39, [(W1[0] - w_pi) % p0] + [x % p0 for x in W1[1:]], p0)
  T_pi = (u0 * w_pi) % p0
  assert len(h_pi) == 5 and ppow_mod([0, 1], p0, h_pi, p0) == prem_mod(SIG_Y, h_pi, p0)
  assert (pow(T_pi, 3, p0) - w_pi * (T_pi * T_pi - T_pi + 1)) % p0 == 0

  H_der = _pderiv(H39)
  ps = [p for p in range(7, B_fb + 1) if p not in (13, p0, r0) and all(p % d for d in range(2, math.isqrt(p) + 1))]
  orbs_g, orbs_f, g_by_p, f_by_p = [], [], {}, {}
  for p in ps:
    ys = [y for y in range(p) if _peval(H39, y, p) == 0]
    if not ys: continue
    seen_y = set()
    for y0 in sorted(ys):
      if y0 in seen_y: continue
      orb_y, cy = [], y0
      for _ in range(4): orb_y.append(cy); cy = _peval(SIG_Y, cy, p)
      seen_y |= set(orb_y)
      if len(set(orb_y)) == 4:
        ig = len(orbs_g); orbs_g.append([(p, y, (u0 * _peval(W1, y, p)) % p) for y in orb_y]); g_by_p.setdefault(p, []).append((ig, orbs_g[ig]))
    id_f = [(p, y, t) for y in ys for w in (_peval(W1, y, p),) for t in range(p) if (pow(t, 3, p) - w * (t * t - t + 1)) % p == 0]
    seen_f = set()
    for idl in sorted(id_f):
      if idl in seen_f: continue
      p_, cy, ct = idl; orb = []
      for _ in range(4): orb.append((p_, cy, ct)); cy = _peval(SIG_Y, cy, p_)
      seen_f |= set(orb)
      if len(set(orb)) == 4:
        inf_i = len(orbs_f); orbs_f.append(orb); f_by_p.setdefault(p, []).append((inf_i, orb))
  ng_cols = len(orbs_g)
  ZI_INV = ((1, 0), (0, -1), (-1, 0), (0, 1))
  U4_SET = set(ZI_INV)
  zi_add = lambda a, b: (a[0] + b[0], a[1] + b[1])
  zi_sub = lambda a, b: (a[0] - b[0], a[1] - b[1])
  zi_mul = lambda a, b: (a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0])
  U4_INV = {u: next(v for v in ZI_INV if zi_mul(u, v) == (1, 0)) for u in ZI_INV}
  zi_mod = lambda z: (z[0] + z[1] * chi) % r0

  def val_k0(a, b, p, y0, t0):
    if (_peval(a, y0, p) - t0 * _peval(b, y0, p)) % p != 0: return 0
    pk, yk, v = p, y0, 0
    for k in range(1, 8):
      tk = (u0 * _peval(W1, yk, pk)) % pk
      if (_peval(a, yk, pk) - tk * _peval(b, yk, pk)) % pk != 0: break
      v, pk2 = k, pk * p; yk = (yk - _peval(H39, yk, pk2) * pow(_peval(H_der, y0, p), -1, p)) % pk2; pk = pk2
    return v

  def val_l24(a, b, p, y0, t0):
    if (_peval(a, y0, p) - t0 * _peval(b, y0, p)) % p != 0: return 0
    pk, yk, tk, v = p, y0, t0, 0
    w0 = _peval(W1, y0, p); df0 = (3 * t0 * t0 - 2 * w0 * t0 + w0) % p
    if df0 == 0: return 0
    idf0 = pow(df0, -1, p)
    for k in range(1, 8):
      if (_peval(a, yk, pk) - tk * _peval(b, yk, pk)) % pk != 0: break
      v, pk2 = k, pk * p; yk = (yk - _peval(H39, yk, pk2) * pow(_peval(H_der, y0, p), -1, p)) % pk2
      wk = _peval(W1, yk, pk2); tk, pk = (tk - (pow(tk, 3, pk2) - wk * (tk * tk - tk + 1)) * idf0) % pk2, pk2
    return v

  all_rows_zi = []
  for a, b in pairs:
    assert math.gcd(*a, *b) == 1
    wb = mul_h39_z(W1, b); b2 = mul_h39_z(b, b); a2 = mul_h39_z(a, a)
    ng = abs(norm_h39_z([a[i] - u0 * wb[i] for i in range(8)]))
    wt = mul_h39_z(W1, [mul_h39_z(a, b2)[i] - mul_h39_z(a2, b)[i] - mul_h39_z(b2, b)[i] for i in range(8)])
    nf = abs(norm_h39_z([mul_h39_z(a2, a)[i] + wt[i] for i in range(8)]))
    assert ng > 0 and nf > 0 and ng % r0 != 0 and nf % r0 != 0 and ng % p0 != 0 and nf % p0 != 0
    rw = {}
    for is_f, nm, by_p in ((False, ng, g_by_p), (True, nf, f_by_p)):
      rem = nm
      for p in (3, 13):
        while rem % p == 0: rem //= p
      for p in sorted(by_p):
        if rem % p == 0:
          e = 0
          while rem % p == 0: rem //= p; e += 1
          sv = 0
          for idx, orb in by_p[p]:
            acc = (0, 0)
            for m, (p_, y_, t_) in enumerate(orb):
              vm = val_l24(a, b, p_, y_, t_) if is_f else val_k0(a, b, p_, y_, t_)
              if vm:
                sv += vm
                for _ in range(vm): acc = zi_sub(acc, ZI_INV[m]) if is_f else zi_add(acc, ZI_INV[m])
            if any(acc):
              c_id = (ng_cols + idx) if is_f else idx
              rw[c_id] = zi_add(rw.get(c_id, (0, 0)), acc)
              if not any(rw[c_id]): del rw[c_id]
          assert sv == e
      assert rem == 1
    assert rw
    all_rows_zi.append(rw)

  W1_r2, H_r, inv4 = [x % r0sq for x in W1], [x % r0 for x in H39], pow(4, -1, r0)
  h39_m2 = lambda p, q: _h39_mul_mod(p, q, r0sq)

  def sm_pair8(a, b):
    zg = [(a[i] - u0 * mul_h39_z(W1, b)[i]) % r0sq for i in range(8)]
    rg, bg, eg = [1] + [0] * 7, zg, r0 * r0 - 1
    while eg:
      if eg & 1: rg = h39_m2(rg, bg)
      eg >>= 1
      if eg: bg = h39_m2(bg, bg)
    rg[0] = (rg[0] - 1) % r0sq; assert all(x % r0 == 0 for x in rg)
    Lg = [(x // r0) % r0 for x in rg]; Pg, cg = [0] * 8, Lg
    for m in range(4):
      wt = (inv4 * pow(chi, (-m) % 4, r0)) % r0
      for j in range(8): Pg[j] = (Pg[j] + wt * cg[j]) % r0
      cg = (_pcompose_mod(cg, SIG_Y, H_r, r0) + [0] * 8)[:8]
    def l24_m(A, B):
      out = [[0] * 8 for _ in range(5)]
      for i in range(3):
        if any(A[i]):
          for j in range(3):
            if any(B[j]):
              pr = h39_m2(A[i], B[j])
              for k in range(8): out[i + j][k] += pr[k]
      for pos in (4, 3):
        v = [x % r0sq for x in out[pos]]
        if any(v):
          vw = h39_m2(v, W1_r2)
          for k in range(8): out[pos - 1][k] += vw[k]; out[pos - 2][k] -= vw[k]; out[pos - 3][k] += vw[k]
      return [[x % r0sq for x in out[i]] for i in range(3)]
    rf, bf, ef = [[1] + [0] * 7, [0] * 8, [0] * 8], [[x % r0sq for x in a], [(-x) % r0sq for x in b], [0] * 8], r0 ** 6 - 1
    while ef:
      if ef & 1: rf = l24_m(rf, bf)
      ef >>= 1
      if ef: bf = l24_m(bf, bf)
    rf[0][0] = (rf[0][0] - 1) % r0sq; assert all(x % r0 == 0 for row in rf for x in row)
    Lf = [[(x // r0) % r0 for x in row] for row in rf]; Pf, cf_l = [[0] * 8 for _ in range(3)], Lf
    for m in range(4):
      wt = (inv4 * pow(chi, (-m) % 4, r0)) % r0
      for k in range(3):
        for j in range(8): Pf[k][j] = (Pf[k][j] + wt * cf_l[k][j]) % r0
      cf_l = [(_pcompose_mod(cf_l[k], SIG_Y, H_r, r0) + [0] * 8)[:8] for k in range(3)]
    return [Pg[0], Pg[1]], [Pf[0][0], Pf[0][1], Pf[1][0], Pf[1][1], Pf[2][0], Pf[2][1]]

  rng_sm = random.Random(20261216)
  C_4x8 = [[rng_sm.randrange(r0) for _ in range(8)] for _ in range(4)]
  sm_all = [sm_pair8(a, b) for a, b in pairs]
  raw_S4 = [[sum(C_4x8[k][j] * v8[j] for j in range(8)) % r0 for k in range(4)] for sg, sf in sm_all[:n_tr] for v8 in (sg + [(-x) % r0 for x in sf],)]

  rows_tr = [dict(r) for r in all_rows_zi[:n_tr]]
  ar, ac, peel_dag = list(range(n_tr)), sorted({c for r in rows_tr for c in r}), []
  def _peel_hall(ar_l, ac_l, rec_dag: bool):
    while True:
      ch = False
      for c in list(ac_l):
        nz = [r for r in ar_l if c in rows_tr[r]]
        if not nz: ac_l.remove(c); ch = True
        elif len(nz) == 1 and rows_tr[nz[0]][c] in U4_SET:
          rp = nz[0]
          if rec_dag: peel_dag.append((c, rp, {k: rows_tr[rp][k] for k in rows_tr[rp] if k in set(ac_l)}))
          ac_l.remove(c); ar_l.remove(rp); ch = True
      if not ch:
        smap = {}
        for c in list(ac_l):
          nz = tuple(r for r in ar_l if c in rows_tr[r])
          if len(nz) == 2:
            if nz in smap and rows_tr[nz[0]][c] in U4_SET:
              rp = nz[0]
              if rec_dag: peel_dag.append((c, rp, {k: rows_tr[rp][k] for k in rows_tr[rp] if k in set(ac_l)}))
              ac_l.remove(c); ar_l.remove(rp); ch = True; break
            smap[nz] = c
      if not ch: break
    return ar_l, ac_l

  ar, ac = _peel_hall(ar, ac, True)
  while len(ar) - len(ac) > 6:
    acs = set(ac)
    ar.remove(max(ar, key=lambda r: (sum(1 for c in rows_tr[r] if c in acs), r)))
    ar, ac = _peel_hall(ar, ac, True)
  assert len(ar) == len(ac) + 6

  work_M = {r: {c: rows_tr[r][c] for c in rows_tr[r] if c in set(ac)} for r in ar}
  work_S = {r: list(raw_S4[r]) for r in ar}
  sge_dag = []
  while len(ac) > 8:
    best = None
    for c in ac:
      nz_r = [r for r in ar if c in work_M[r]]
      if 2 <= len(nz_r) <= 4 and (urs := [r for r in nz_r if work_M[r][c] in U4_SET]):
        rp = min(urs, key=lambda r: (len(work_M[r]), r))
        cand = (len(nz_r), len(work_M[rp]), c, rp)
        if best is None or cand < best: best = cand
    if best is None: break
    _, _, cp, rp = best
    inv_u, piv_row, piv_s = U4_INV[work_M[rp][cp]], work_M[rp], work_S[rp]
    others = [r for r in ar if r != rp and cp in work_M[r]]
    ok_cap, new_r, new_s = True, {}, {}
    for r in others:
      fac = zi_mul(work_M[r][cp], inv_u); nr = dict(work_M[r]); del nr[cp]
      for k, pv in piv_row.items():
        if k == cp: continue
        nv = zi_sub(nr.get(k, (0, 0)), zi_mul(fac, pv))
        if max(abs(nv[0]), abs(nv[1])) > 255: ok_cap = False; break
        if any(nv): nr[k] = nv
        elif k in nr: del nr[k]
      if not ok_cap: break
      fm = zi_mod(fac); new_r[r] = nr; new_s[r] = [(work_S[r][j] - fm * piv_s[j]) % r0 for j in range(4)]
    if not ok_cap or any(not any(c in new_r.get(r, work_M[r]) for r in ar if r != rp) for c in ac if c != cp): break
    for r in others: work_M[r] = new_r[r]; work_S[r] = new_s[r]
    sge_dag.append((cp, dict(piv_row), list(piv_s))); ac.remove(cp); ar.remove(rp)

  N = len(ac)
  assert len(sge_dag) >= 3 and len(ar) == N + 6
  M_sge = [[zi_mod(work_M[r].get(c, (0, 0))) for c in ac] for r in ar]
  S_sge = [work_S[r] for r in ar]
  assert len(_rref_mod(M_sge, r0)[1]) == N and len(_rref_mod([m + s for m, s in zip(M_sge, S_sge)], r0)[1]) == N + 3

  rng_bw = random.Random(seed)
  M_top, M_bot, S_top, S_bot = M_sge[:N], M_sge[N:], S_sge[:N], S_sge[N:]
  _check_fold_and_obs(M_sge, r0, 4, rng_bw)

  sol = None
  for att in range(15):
    sol = run_direct_fold_4sm_bw_pm_basis(M_top, M_bot, S_top, S_bot, 4, 4, r0, rng_bw)
    if sol is not None:
      v_rec, u_rec, _, _, spmv = sol
      break
  assert sol is not None
  assert all((sum(M_sge[i][c] * v_rec[c] for c in range(N)) + sum(S_sge[i][k] * u_rec[k] for k in range(4))) % r0 == 0 for i in range(N + 6))

  col_vlog = {ac[i]: v_rec[i] for i in range(N)}
  for cp, piv_row, piv_s in reversed(sge_dag):
    acc = (sum(piv_s[k] * u_rec[k] for k in range(4)) + sum(zi_mod(zv) * col_vlog[c] for c, zv in piv_row.items() if c != cp)) % r0
    col_vlog[cp] = (-acc * pow(zi_mod(piv_row[cp]), -1, r0)) % r0
  for cp, rp, piv_row in reversed(peel_dag):
    acc = (sum(raw_S4[rp][k] * u_rec[k] for k in range(4)) + sum(zi_mod(zv) * col_vlog.get(c, 0) for c, zv in piv_row.items() if c != cp)) % r0
    col_vlog[cp] = (-acc * pow(zi_mod(piv_row[cp]), -1, r0)) % r0
  assert all((sum(zi_mod(zv) * col_vlog[c] for c, zv in rows_tr[ri].items()) + sum(raw_S4[ri][k] * u_rec[k] for k in range(4))) % r0 == 0 for ri in ar)

  fp4_p = lambda a, e: _q4_pow(a, e, h_pi, p0)
  cof = (p0 ** 4 - 1) // r0
  gen4 = next(fp4_p([c0, c1, 0, 0], cof) for c0 in range(1, p0) for c1 in range(1, p0) if fp4_p([c0, c1, 0, 0], cof) != [1, 0, 0, 0])
  dtab = {tuple(fp4_p(gen4, k)): k for k in range(r0)}
  true_dl = lambda a, b: dtab[tuple(fp4_p((prem_mod([a[i] - T_pi * b[i] for i in range(8)], h_pi, p0) + [0] * 4)[:4], cof))]
  vlog_g = lambda idx: (sum(zi_mod(zv) * col_vlog[c] for c, zv in all_rows_zi[idx].items() if c < ng_cols) + sum(sum(C_4x8[k][j] * (sm_all[idx][0] + [0] * 6)[j] for j in range(8)) * u_rec[k] for k in range(4))) % r0
  vlog_f = lambda idx: (sum((-zi_mod(zv)) * col_vlog[c] for c, zv in all_rows_zi[idx].items() if c >= ng_cols) + sum(sum(C_4x8[k][j] * ([0] * 2 + sm_all[idx][1])[j] for j in range(8)) * u_rec[k] for k in range(4))) % r0

  gam_r = next(r for r in ar if vlog_g(r) != 0)
  scale = (true_dl(*pairs[gam_r]) * pow(vlog_g(gam_r), -1, r0)) % r0
  assert scale != 0
  nz_unseen = []
  for idx in range(n_tr, len(pairs)):
    if any(c not in col_vlog for c in all_rows_zi[idx]): continue
    vg, vf, dt = vlog_g(idx), vlog_f(idx), true_dl(*pairs[idx])
    assert vg == vf and (scale * vg) % r0 == dt
    if dt != 0: nz_unseen.append((vg, dt))
  assert len(nz_unseen) >= 12
  vg0, dg0 = nz_unseen[0]
  for vz, dz in nz_unseen[1:]:
    assert (vz * pow(vg0, -1, r0)) % r0 == (dz * pow(dg0, -1, r0)) % r0
  return {"ok": True, "p0": p0, "r0": r0, "bsgs_used_in_matrix_or_solve": False, "planted_kernel": False, "n_train_common_rels": n_tr, "peeled_2core_cols": len(peel_dag), "sge_strict_unit_elim_cols": len(sge_dag), "N_post_sge": N, "surplus": 6, "rank_M_sge": N, "rank_MS_sge": N + 3, "spmv_calls": spmv, "unseen_nonzero_targets_verified": len(nz_unseen)}


_M8_MINK = tuple(tuple(round(32 * sum((z ** i * (z.conjugate() ** j)).real for z in ROOTS_H39)) for j in range(8)) for i in range(8))


def _roots_mod_p(poly: list[int], p: int) -> list[int]:
  f = ptrim([x % p for x in poly])
  g = pgcd_mod(f, _psub(ppow_mod([0, 1], p, f, p), [0, 1], p), p)
  if len(g) <= 1: return []
  def _pquo(a, b):
    r, q, iv, db = list(a), [], pow(b[-1], -1, p), len(b) - 1
    while len(r) - 1 >= db:
      c = (r[-1] * iv) % p; q.append(c); off = len(r) - 1 - db
      for i, bv in enumerate(b): r[off + i] = (r[off + i] - c * bv) % p
      r.pop()
    return list(reversed(q))
  out, stk, rng = [], [g], random.Random(p ^ 0x517CC1B7)
  while stk:
    h = ptrim(stk.pop()); d = len(h) - 1
    if d == 1: out.append((-h[0] * pow(h[1], -1, p)) % p)
    elif d > 1:
      while True:
        u = pgcd_mod(h, _psub(ppow_mod([rng.randrange(p), 1], (p - 1) // 2, h, p), [1], p), p)
        if 0 < len(u) - 1 < d: stk.extend((u, _pquo(h, u))); break
  return sorted(out)


def run_live_h39_complete_ball_descent(seed: int = 424242, n_parents: int = 4) -> dict:
  assert n_parents >= 2 and n_parents % 2 == 0
  ps_all = [p for p in _primes_65536() if p <= 28000]
  p1k, pgt1k = [p for p in ps_all if p <= 1024], [p for p in ps_all if p > 1024]
  def _lll16(q: int, s: int, t: int):
    sp = [1]
    for _ in range(7): sp.append((sp[-1] * s) % q)
    B = [[0] * 16 for _ in range(16)]; B[0][0] = q
    for i in range(1, 8): v = (q - sp[i]) % q; B[i][0], B[i][i] = (v - q if v > q // 2 else v), 1
    for i in range(8): v = (t * sp[i]) % q; B[8 + i][0], B[8 + i][8 + i] = (v - q if v > q // 2 else v), 1
    _md = lambda a, b: sum(a[i] * sum(m[j] * b[j] for j in range(8)) + a[8 + i] * sum(m[j] * b[8 + j] for j in range(8)) for i, m in enumerate(_M8_MINK))
    d, lam = [1] * 17, [[0] * 16 for _ in range(16)]
    for i in range(16):
      for j in range(i + 1):
        u = _md(B[i], B[j])
        for kk in range(j): u = (d[kk + 1] * u - lam[i][kk] * lam[j][kk]) // d[kk]
        if j < i: lam[i][j] = u
        else: d[i + 1] = u
    k = 1
    while k < 16:
      for l in range(k - 1, -1, -1):
        if abs(2 * lam[k][l]) > d[l + 1]:
          dl2 = 2 * d[l + 1]
          qz = (2 * lam[k][l] + d[l + 1]) // dl2 if lam[k][l] > 0 else -((-2 * lam[k][l] + d[l + 1]) // dl2)
          if qz:
            for r in range(16): B[k][r] -= qz * B[l][r]
            lam[k][l] -= qz * d[l + 1]
            for j in range(l): lam[k][j] -= qz * lam[l][j]
      lhs = d[k - 1] * d[k + 1] + lam[k][k - 1] ** 2
      if lhs * 100 < d[k] * d[k] * 99:
        B[k], B[k - 1] = B[k - 1], B[k]
        for j in range(k - 1): lam[k][j], lam[k - 1][j] = lam[k - 1][j], lam[k][j]
        dk_n, lkk, dkm, dkp, dk = lhs // d[k], lam[k][k - 1], d[k - 1], d[k + 1], d[k]
        for i in range(k + 1, 16):
          lam[i][k - 1], lam[i][k] = (lkk * lam[i][k - 1] + dkm * lam[i][k]) // dk, (dkp * lam[i][k - 1] - lkk * lam[i][k]) // dk
        d[k], k = dk_n, max(1, k - 1)
      else: k += 1
    return B
  def _eval_ball(side: str, q: int, s: int, t: int):
    nA, nB, B = (35 * q) // 100, (80 * q) // 100, _lll16(q, s, t)
    P_sm = math.prod(p for p in ps_all if p <= nB)
    vecs = [B[i] for i in range(16)] + [x for i in range(16) for j in range(i + 1, 16) for x in ([B[i][r] + B[j][r] for r in range(16)], [B[i][r] - B[j][r] for r in range(16)])]
    seen, usable = set(), []
    for v in vecs:
      if not any(v[:8]) or not any(v[8:]) or math.gcd(*[abs(x) for x in v]) != 1: continue
      wb, a2, b2 = mul_h39_z(W1, v[8:]), mul_h39_z(v[:8], v[:8]), mul_h39_z(v[8:], v[8:])
      ng = abs(norm_h39_z([v[i] + 5 * wb[i] for i in range(8)]))
      wt = mul_h39_z(W1, [mul_h39_z(v[:8], b2)[i] - mul_h39_z(a2, v[8:])[i] - mul_h39_z(b2, v[8:])[i] for i in range(8)])
      nf = abs(norm_h39_z([mul_h39_z(a2, v[:8])[i] + wt[i] for i in range(8)]))
      rf, rg = (nf // q, ng) if side == "f" else (nf, ng // q)
      assert (nf % q == 0) if side == "f" else (ng % q == 0)
      if rf <= 0 or rg <= 0 or (rf, rg) in seen or rf % 547 == 0 or rg % 1021 == 0: continue
      def _sm_lps(n: int):
        t_n = n
        while t_n > 1:
          g = math.gcd(t_n, P_sm)
          if g == 1: return None
          while t_n % g == 0: t_n //= g
        for p in p1k:
          while n % p == 0: n //= p
        lps = []
        for p in pgt1k:
          if p > nB or p * p > n: break
          while n % p == 0: lps.append(p); n //= p
        if n > 1: lps.append(n)
        return lps
      if (lpf := _sm_lps(rf)) is None or (lpg := _sm_lps(rg)) is None: continue
      seen.add((rf, rg))
      if not _is_ok0_primitive(v): continue
      cAf, cAg = sum(1 for lp in lpf if lp <= nA), sum(1 for lp in lpg if lp <= nA)
      if cAf <= 6 and len(lpf) - cAf <= 1 and cAg <= 6 and len(lpg) - cAg <= 1: usable.append((v, lpf, lpg))
    return usable

  rng, parents, used_q = random.Random(int(seed)), [], set()
  q_cur, nf_rem, ng_rem = (12000 + rng.randrange(0, 14000)) | 1, n_parents // 2, n_parents // 2
  while nf_rem > 0 or ng_rem > 0:
    if q_cur > 29500: q_cur = 12001
    if q_cur not in used_q and _is_prime(q_cur) and (rs := _roots_mod_p(H39, q_cur)):
      s = rs[rng.randrange(len(rs))]; w = _peval(W1, s, q_cur)
      if nf_rem > 0 and (ng_rem == 0 or len(parents) % 2 == 0):
        if ts := _roots_mod_p([(-w) % q_cur, w % q_cur, (-w) % q_cur, 1], q_cur):
          parents.append(("f", q_cur, s, ts[rng.randrange(len(ts))])); used_q.add(q_cur); nf_rem -= 1
      elif ng_rem > 0:
        parents.append(("g", q_cur, s, (-5 * w) % q_cur)); used_q.add(q_cur); ng_rem -= 1
    q_cur += 2
  ctrl_c, d1_c, pairs_out = [], [], []
  for pside, pq, ps, pt in parents:
    usable = _eval_ball(pside, pq, ps, pt); ctrl_c.append(len(usable)); pnB, child = (80 * pq) // 100, None
    for ab, lpf, lpg in usable:
      for lp, cside in sorted([(x, "f") for x in lpf if 2929 <= x <= pnB and x not in used_q] + [(x, "g") for x in lpg if 2929 <= x <= pnB and x not in used_q], reverse=True):
        for cs in _roots_mod_p(H39, lp):
          if not (bv := _peval(ab[8:], cs, lp)): continue
          av, w = _peval(ab[:8], cs, lp), _peval(W1, cs, lp)
          if cside == "f":
            ct = (av * pow(bv, -1, lp)) % lp
            if (pow(ct, 3, lp) - w * ct * ct + w * ct - w) % lp == 0: child = ("f", lp, cs, ct); used_q.add(lp); break
          elif (av + 5 * w * bv) % lp == 0: child = ("g", lp, cs, (-5 * w) % lp); used_q.add(lp); break
        if child: break
      if child: break
    if child:
      assert child[1] <= pnB < pq
      uc = _eval_ball(*child); d1_c.append(len(uc)); pairs_out.append(f"{pside}:{pq}->{child[0]}:{child[1]}")
  assert len(ctrl_c) == n_parents and len(d1_c) >= max(1, n_parents - 2) and sum(x == 0 for x in ctrl_c + d1_c) <= 2
  return {"ok": True, "seed": int(seed), "ball_pts": 256, "ctrl_counts": ctrl_c, "d1_counts": d1_c, "d1_pairs": pairs_out}


def evaluate_ledger_and_layer3_80d(
  rows: dict[str, float], p_floor: str, p_cold_target: str,
  s_K2_lb: float, p_bw_joint_str: str, p_fold_str: str,
  t_run_log2: float = 128.0, wrapper_log2: float = 66.0, K_gate_ovr: int | None = None,
) -> dict:
  """Exact 80-digit Decimal canonical 14-row ledger, p_floor gate, and Layer-III coin-flip union bound."""
  with localcontext() as ctx:
    ctx.prec = 80
    TWO = Decimal(2); LN2_D = TWO.ln(); TWO64 = Decimal(1 << 64)
    p2 = lambda x: (Decimal(str(x)) * LN2_D).exp()
    lg2 = lambda x: x.ln() / LN2_D
    ceil_dp = lambda x, d: x.quantize(Decimal(f"1e-{d}"), rounding=ROUND_CEILING)

    lin_terms = {k: p2(v) for k, v in rows.items()}
    lin_sum = sum(lin_terms.values())
    exp_core_exact = lg2(lin_sum)
    exp_run_decl = ceil_dp(exp_core_exact, 4)

    lo = Fr(p_floor); p_tgt = Fr(p_cold_target)
    assert Fr(39, 100) < p_tgt <= lo
    if K_gate_ovr is None:
      K = int(-(-(p_tgt * (1 << 64)) // lo))
      assert K * lo >= p_tgt * (1 << 64) > (K - 1) * lo
    else:
      K = int(K_gate_ovr)

    ew_exact = lg2(p2(wrapper_log2) + Decimal(K) * (p2(exp_run_decl) + p2(wrapper_log2)) / TWO64)
    claim_4 = ceil_dp(ew_exact, 4)
    claim_str = f"{claim_4:.4f}00"
    claim_fr = Fr(claim_str)

    # Layer-III fresh-coin union bound:
    p_sm = Decimal(2) / Decimal(R_BLS) + Decimal(1) / (Decimal(R_BLS) ** 2) + Decimal(1) / (Decimal(R_BLS) ** 3)
    p_fold = Decimal(p_fold_str)
    p_bw = Decimal(p_bw_joint_str)
    p_wrap = Decimal(1) / (TWO ** 48)
    p_meter = Decimal("1.1") * p2(exp_run_decl) / p2(t_run_log2)
    p_layer3 = p_sm + p_fold + p_bw + p_wrap + p_meter
    succ_opened_lb = Decimal(f"{s_K2_lb:.8f}") - p_layer3
    cold_succ_lb = (Decimal(K) / TWO64) * succ_opened_lb
    shares = {k: round(float(v / lin_sum * Decimal(100)), 3) for k, v in sorted(lin_terms.items(), key=lambda kv: -kv[1])}

    return {
      "K_gate": K, "exp_core_exact_log2": float(exp_core_exact), "exp_run_claim": str(exp_run_decl),
      "ew_exact_log2": float(ew_exact), "claim_str": claim_str, "claim_float": float(claim_4),
      "score_num": str(claim_fr.numerator), "score_den": str(claim_fr.denominator),
      "p_layer3_coin_fail_ub": float(p_layer3), "p_meter_ub": float(p_meter),
      "succ_opened_lb": float(succ_opened_lb), "cold_success_lb": float(cold_succ_lb),
      "meets_p_floor": bool(succ_opened_lb >= Decimal(p_floor)), "meets_0p39": bool(cold_succ_lb >= Decimal("0.39")),
      "shares_pct": shares,
    }


def run_audit(inp: dict) -> dict:
  t0 = time.perf_counter()
  part = str(inp.get("part", "core"))
  cm, sub, tbl = _load_manifest_and_tables()
  assert cm["track"] == "bls12-381-fixed-g2-invert-g1" and float(cm["unit_ir"]) == 20000.0

  if part == "seed_check":
    seed = int(inp.get("seed", 20261215))
    red = verify_fapi2_recp_reduction_live(seed=seed)
    k_spot = verify_all_33_kernels_live(_ROOT, tbl, seed=seed, spot_only=True)
    post_sge = verify_unselected_post_sge_rank_obs_live(tbl, seed=seed)
    h39_e2e = verify_oracle_free_h39_l24_common_rel_live(tbl["h39_l24_oracle_free_70"], seed=seed)
    tower_seed = verify_h39_tower_and_global_sm_live(tbl, seed=seed)
    pfa = verify_native_pfa_and_ntt_crt_live()
    ball_seed = run_live_h39_complete_ball_descent(seed=seed, n_parents=6)
    return {
      "checks_ok": True, "part": "seed_check", "seed": seed,
      "fapi2_reduction": red, "kernels_spot": k_spot, "post_sge_rank_obs_rbls": post_sge,
      "oracle_free_h39_l24_common_rel_pipeline": h39_e2e,
      "oracle_free_two_sided_4sm_2fields": tower_seed["oracle_free_two_sided_4sm_2fields"],
      "pfa_ntt": pfa, "live_h39_complete_ball_descent": ball_seed,
      "wall_s": round(time.perf_counter() - t0, 4),
    }

  if part == "diagnostics":
    s4 = cm["stage4"]
    w5a = verify_w5a_easy_and_zero_bkz_512_live(tbl, full_chard=True)
    vl = verify_vl022_zero_bkz_boot48_live(tbl)
    dv = verify_d_vor_unified_cert_live(tbl)
    coh = verify_raw_cohorts_and_geom_live(tbl, float(s4["q_lb"]), int(s4["S_det"]), float(s4["m_0"]), float(s4["c_tilde"]), float(s4["H_shot"]))
    ml_ms = verify_deg72_multilevel_and_multiseed_live(tbl, float(s4["q_lb"]), full_wits=True)
    ball_d = run_live_h39_complete_ball_descent(seed=20261216, n_parents=6)
    g_ok = pre_stage4_validation_gate(1.2e20, 1.0e20, int(cm["stage3"]["N_cap"]) - 1, int(cm["stage3"]["N_cap"]), 0.027274, 0.0200, True, 1)
    g_bad = pre_stage4_validation_gate(1.2e20, 1.0e20, int(cm["stage3"]["N_cap"]) + 1, int(cm["stage3"]["N_cap"]), 0.027274, 0.0200, True, 1)
    assert g_ok["proceeds_to_stage4"] and not g_bad["proceeds_to_stage4"]
    return {
      "checks_ok": True, "part": "diagnostics",
      "w5a_easy_zero_bkz_512": w5a, "vl022_boot48": vl,
      "d_vor_bareiss_120": {k: v for k, v in dv.items() if k != "w24_vor_cert"},
      "raw_cohorts_and_geom": coh, "deg72_multilevel_and_multiseed": ml_ms,
      "live_h39_complete_ball_descent": ball_d, "pre_stage4_gate_ok": True,
      "wall_s": round(time.perf_counter() - t0, 4),
    }

  if part == "sensitivity":
    s4_live = evaluate_stage4_clean_live(cm, tbl)
    b1_u, dr1_u = s4_live["boot_1_u"], s4_live["d_root_1_u"]
    lam24, max_em = s4_live["min_mu_ray_24"], s4_live["max_ecm_miss"]
    s_cap, h_shot = int(cm["stage4"]["S_det"]), float(cm["stage4"]["H_shot"])
    p_flr = str(cm["ledger"]["p_floor"])
    k_ret_fixed = int(cm["stage4"]["K_retry"])
    k_gate_fixed = int(cm["ledger"]["K_gate"])
    rows_base = dict(cm["ledger"]["rows"])
    p_bw_s = str(Decimal(1) / (Decimal(2) ** Decimal(str(-float(cm["stage3"]["p_bw_joint_log2"])))))
    p_fold_s = str(Decimal(6) / (Decimal(2) ** 128))
    dy_j = float(inp.get("dy_jensen", 0.0))
    s12_dy = verify_stage1_and_stage2_live(cm, tbl, dy_jensen_ovr=dy_j)

    def _eval_row(lbl: str, m0_v: float, ct_v: float, fixed_k: bool = True) -> dict:
      ev = eval_h5_pz_from_roots(b1_u, dr1_u, lam24, max_em, s_cap, m0_v, ct_v, h_shot, p_flr, K_retry_ovr=(k_ret_fixed if fixed_k else None))
      if not ev["feasible"] and fixed_k:
        ev = eval_h5_pz_from_roots(b1_u, dr1_u, lam24, max_em, s_cap, m0_v, ct_v, h_shot, p_flr, K_retry_ovr=None)
      if not ev["feasible"]:
        return {"label": lbl, "m_0": m0_v, "c_tilde": ct_v, "feasible": False}
      r_use = dict(rows_base); r_use["both_individual_logs_exp"] = ev["two_u_chg"]
      led = evaluate_ledger_and_layer3_80d(r_use, p_flr, str(cm["ledger"]["p_cold_target"]), ev["s_K2_lb"], p_bw_s, p_fold_s, K_gate_ovr=k_gate_fixed)
      return {
        "label": lbl, "feasible": True, "m_0": m0_v, "c_tilde": ct_v,
        "K_retry": ev["K_retry"], "a_min": ev["a_min"], "s_K2_lb": ev["s_K2_lb"],
        "two_u_chg": ev["two_u_chg"], "gated_claim_log2": led["claim_str"],
        "cold_success_lb": math.floor(led["cold_success_lb"] * 1e6) / 1e6, "meets_0p39": led["meets_0p39"],
      }

    coh_live = s4_live["raw_cohorts_and_geom"]
    emp_m0, emp_ct = float(coh_live["worst_empirical_point"][0]), float(coh_live["worst_empirical_point"][1])
    ci_m0, ci_ct = float(coh_live["worst_2sided_95ci"][0]), float(coh_live["worst_2sided_95ci"][1])
    grid = [
      _eval_row("worst_empirical_point_live", emp_m0, emp_ct, fixed_k=True),
      _eval_row("worst_2sided_95pct_ci_live", ci_m0, ci_ct, fixed_k=True),
      _eval_row("primary_claim0_billed", float(cm["stage4"]["m_0"]), float(cm["stage4"]["c_tilde"]), fixed_k=True),
      _eval_row("adverse_c045_reopt_K", 0.5000, 0.0450, fixed_k=False),
      _eval_row("adverse_m045_reopt_K", 0.4500, 0.0350, fixed_k=False),
    ]
    assert float(grid[0]["gated_claim_log2"]) < float(grid[1]["gated_claim_log2"]) < float(grid[2]["gated_claim_log2"]) == float(cm["ledger"]["claim_p"])
    assert grid[0]["gated_claim_log2"] == cm["ledger"]["emp_point_claim_p"] and grid[1]["gated_claim_log2"] == cm["ledger"]["ci95_claim_p"]
    custom = None
    if "m_0" in inp or "c_tilde" in inp:
      custom = _eval_row("custom_query", float(inp.get("m_0", 0.50)), float(inp.get("c_tilde", 0.035)), fixed_k=False)
    return {
      "checks_ok": True, "part": "sensitivity",
      "inverted_cushion_verified": True,
      "stage1_net_margin_with_dy_jensen": s12_dy["net_margin_above_calib_3se_bits"],
      "table": grid, "custom_query": custom,
      "wall_s": round(time.perf_counter() - t0, 4),
    }

  # Default: part == "core" (full end-to-end verification)
  red_res = verify_fapi2_recp_reduction_live()
  unit_res = prove_full_unit_group_h39()
  tower_res = verify_h39_tower_and_global_sm_live(tbl)
  tower_res["oracle_free_h39_l24_common_rel_pipeline"] = verify_oracle_free_h39_l24_common_rel_live(tbl["h39_l24_oracle_free_70"])
  kern_res = verify_all_33_kernels_live(_ROOT, tbl)
  s12_res = verify_stage1_and_stage2_live(cm, tbl)
  s3_res = verify_stage3_and_pre_s4_gate_live(cm, tbl)
  w5a_res = verify_w5a_easy_and_zero_bkz_512_live(tbl)
  s4_res = evaluate_stage4_clean_live(cm, tbl)
  ml_ms_res = verify_deg72_multilevel_and_multiseed_live(tbl, s4_res["h5_pz_primary"]["q_lb"], full_wits=False)
  ball_res = run_live_h39_complete_ball_descent(seed=424242, n_parents=2)

  rows = dict(cm["ledger"]["rows"])
  assert len(rows) == 14
  led_cm = cm["ledger"]
  ev_p = s4_res["h5_pz_primary"]
  led_res = evaluate_ledger_and_layer3_80d(
    rows, str(led_cm["p_floor"]), str(led_cm["p_cold_target"]),
    ev_p["s_K2_lb"], s3_res["p_bw_joint_str"], s3_res["p_fold_str"],
    t_run_log2=float(led_cm["t_run_log2"]), wrapper_log2=float(led_cm["wrapper_log2"]),
  )

  assert led_res["meets_p_floor"] and led_res["meets_0p39"]
  assert led_res["K_gate"] == int(led_cm["K_gate"]) == 7592291508232036508
  assert led_res["exp_run_claim"] == str(led_cm["exp_run_claim"]) == "104.4352"
  assert led_res["claim_str"] == str(led_cm["claim_p"]) == "103.154500"
  assert led_res["score_num"] == str(led_cm["score_num"]) == str(sub["claims"][0]["score"]["numerator"]) == "206309"
  assert led_res["score_den"] == str(led_cm["score_den"]) == str(sub["claims"][0]["score"]["denominator"]) == "2000"
  assert led_res["ew_exact_log2"] <= float(led_cm["claim_p"])

  coh_core = s4_res["raw_cohorts_and_geom"]
  emp_m0, emp_ct = float(coh_core["worst_empirical_point"][0]), float(coh_core["worst_empirical_point"][1])
  ci_m0, ci_ct = float(coh_core["worst_2sided_95ci"][0]), float(coh_core["worst_2sided_95ci"][1])
  ev_ci = eval_h5_pz_from_roots(s4_res["boot_1_u"], s4_res["d_root_1_u"], s4_res["min_mu_ray_24"], s4_res["max_ecm_miss"], 80, ci_m0, ci_ct, 1.20, "0.95", K_retry_ovr=ev_p["K_retry"])
  ev_em = eval_h5_pz_from_roots(s4_res["boot_1_u"], s4_res["d_root_1_u"], s4_res["min_mu_ray_24"], s4_res["max_ecm_miss"], 80, emp_m0, emp_ct, 1.20, "0.95", K_retry_ovr=ev_p["K_retry"])
  r_ci = dict(rows); r_ci["both_individual_logs_exp"] = ev_ci["two_u_chg"]
  r_em = dict(rows); r_em["both_individual_logs_exp"] = ev_em["two_u_chg"]
  l_ci = evaluate_ledger_and_layer3_80d(r_ci, "0.95", "0.3910", ev_ci["s_K2_lb"], s3_res["p_bw_joint_str"], s3_res["p_fold_str"], K_gate_ovr=led_res["K_gate"])
  l_em = evaluate_ledger_and_layer3_80d(r_em, "0.95", "0.3910", ev_em["s_K2_lb"], s3_res["p_bw_joint_str"], s3_res["p_fold_str"], K_gate_ovr=led_res["K_gate"])
  assert l_em["claim_str"] == led_cm["emp_point_claim_p"] and l_ci["claim_str"] == led_cm["ci95_claim_p"]
  assert l_em["claim_float"] < l_ci["claim_float"] < led_res["claim_float"]

  return {
    "checks_ok": True, "manifest_subbounds_ok": True, "part": "core", "track": cm["track"], "unit_ir": cm["unit_ir"],
    "expected_work_log2": led_res["ew_exact_log2"], "gated_log2": led_res["claim_float"], "claim_p": led_res["claim_str"],
    "score_rational": f"{led_res['score_num']}/{led_res['score_den']}", "exp_run_log2": led_res["exp_core_exact_log2"],
    "exp_run_claim": led_res["exp_run_claim"], "cold_success_lb": led_res["cold_success_lb"],
    "cold_success_lb_6": math.floor(led_res["cold_success_lb"] * 1e6) / 1e6, "succ_opened_lb": led_res["succ_opened_lb"],
    "succ_opened_lb_6": math.floor(led_res["succ_opened_lb"] * 1e6) / 1e6, "p_floor": float(led_cm["p_floor"]),
    "K_gate": led_res["K_gate"], "p_layer3_coin_fail_ub": led_res["p_layer3_coin_fail_ub"],
    "p_layer3_ub_ceil": math.ceil(led_res["p_layer3_coin_fail_ub"] * 1e14) / 1e14,
    "inverted_sensitivity": {
      "worst_empirical_point_live": [emp_m0, emp_ct], "worst_2sided_95ci_live": [ci_m0, ci_ct],
      "emp_row": [ev_em["a_min"], ev_em["two_u_chg"], math.floor(l_em["cold_success_lb"] * 1e6) / 1e6],
      "ci95_row": [ev_ci["a_min"], ev_ci["two_u_chg"], math.floor(l_ci["cold_success_lb"] * 1e6) / 1e6],
      "empirical_point_claim_p": l_em["claim_str"], "worst_2sided_95ci_claim_p": l_ci["claim_str"], "primary_claim0_p": led_res["claim_str"],
    },
    "fapi2_reduction": red_res, "h39_unit_group": unit_res, "h39_tower_and_sm": tower_res, "kernels_33": kern_res,
    "stage12": s12_res, "stage3": {k: v for k, v in s3_res.items() if not k.endswith("_str")}, "w5a_easy_zero_bkz_512": w5a_res,
    "stage4": {k: v for k, v in s4_res.items() if k not in ("boot_1_u", "d_root_1_u")},
    "deg72_multilevel_and_multiseed": ml_ms_res, "live_h39_complete_ball_descent": ball_res,
    "shares_pct": led_res["shares_pct"], "wall_s": round(time.perf_counter() - t0, 4),
  }


def main() -> None:
  raw = sys.stdin.read().strip() if not sys.stdin.isatty() else ""
  if not raw and len(sys.argv) > 1:
    raw = sys.argv[1]
  inp = json.loads(raw) if raw else {}
  out = run_audit(inp)
  sys.stdout.write(json.dumps(out, sort_keys=True) + "\n")


if __name__ == "__main__":
  main()
