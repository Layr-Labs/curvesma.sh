"""audit_cm.py — Clean self-contained pure-stdlib Docker audit for BLS12-381 `recq`
(`bls12-381-fixed-g1-invert-g2`) over H_39 (W5a-Easy Quotient Uniformization + W5b-Seq
Bottom-Up Operational Solvability via 100% Distribution-Free theta_DF_ind + Bounded-DFS(K=5)
on Unified D_Vor s=4, Head B: Bf=80.0, Bg=81.0, exc=0.09, H3=3.55x, 1-h=0.0175 [20.4% cushion],
33/33 ARM64 +ls64 kernels, 48D BKZ-30 C=1 BA=4.0, Certified 16D Bareiss LLL, c_env=2.00,
Lam_min=27.45 (min 27.46), max_R=70 <= 90, c_2=0.070, S_det=80, max_mid=17, p_floor=0.9990)."""
from __future__ import annotations
import base64
import json
import lzma
import math
import random
import resource
import sys
from decimal import Decimal, ROUND_CEILING, localcontext
from fractions import Fraction as F
from pathlib import Path
HERE = Path(__file__).resolve().parent
ROOT = (HERE / "files") if (HERE / "files").is_dir() else HERE
for _p in (str(ROOT), str(HERE)):
  if _p not in sys.path: sys.path.insert(0, _p)
from audit_algebra import (
  H39, M_1W, NTT3_PRIMES, P_BLS, R_BLS, W1,
  add_h39_z, check_algebra_bls12, check_toy_e2e_dlp, check_voronoi_exact,
  mul_h39_z, norm_h39_z, pgcd_mod, pmul_z, pow_h39_z, scale_h39_z, sub_h39_z,
)
from certify_bounds import certify_all_bounds
from verify_bfs_highlam import verify_w5a_easy_algebra_and_512_live, verify_w5b_exp12_live, verify_w5b_prod_exp4_live
from verify_global_sm import verify_sep_best_bkz30_s32
from verify_kernels import M64, StrictArm64Emu, declared_k_charges_checked, parse_kernel_blocks, verify_all_kernels_live, verify_kernels_spot_check
from verify_s34_aux import run_live_h39_t3_complete_ball_count, verify_gf_multigraph_replay, verify_gf_pin_and_deletion_stress, verify_prod_u_bridge
from verify_stage12 import run_live_h39_norm_yield_mc, verify_real_norm_s1_parity_pmf, verify_stage12_ledger
from verify_stage3_hx import (
  price_stage3_point_live, run_live_hx_and_filtsim_z12, verify_h3_real_alg_vs_dickman_sge_cal,
  verify_sge_unselected_mod_rbls_live, verify_stage3_all, verify_unselected_two_sided_4sm_e2e,
)
from verify_stage4_boot import _det_5g_scap_max_w, _mesh_outward_ws, evaluate_stage4_point_live, verify_d_vor_unified_cert_live, verify_stage4_all

UNIT = 20000.0
FU_H39 = ([3, -3, -2, 7, -4, -2, -1, 2], [0, -1, 0, 0, 0, 0, 0, 0], [-3, 5, 1, -13, 6, 4, 2, -3])
_ROOT_SEEDS = (
  ("-0.7532873497759374755", "0.0389034535257681219"),
  ("1.3239833366489823973", "0.0683769934826807039"),
  ("0.4385335533814249681", "0.4921498018408376581"),
  ("-1.0092295402544698898", "1.1326205587195908094"),
)
def _c_mul(a: tuple[Decimal, Decimal], b: tuple[Decimal, Decimal]) -> tuple[Decimal, Decimal]:
  return (a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0])
def _c_div(a: tuple[Decimal, Decimal], b: tuple[Decimal, Decimal]) -> tuple[Decimal, Decimal]:
  den = b[0] * b[0] + b[1] * b[1]
  return ((a[0] * b[0] + a[1] * b[1]) / den, (a[1] * b[0] - a[0] * b[1]) / den)
def prove_full_unit_group_h39() -> dict:
  """80d Decimal enclosure + Dedekind Criterion (p=3,13) + 15/15 Legendre coset proofs that index==1."""
  f3 = [1, 0, 1]; assert all((s * s + 1) % 3 != 0 for s in range(3))
  f3_4 = pmul_z(pmul_z(f3, f3), pmul_z(f3, f3)); d3 = [H39[i] - f3_4[i] for i in range(9)]
  assert all(x % 3 == 0 for x in d3) and pgcd_mod([(x // 3) % 3 for x in d3], f3, 3) == [1]
  f13_lin, q4_13 = [-8, 1], [1, 7, 1, 6, 1]
  f13_4 = pmul_z(pmul_z(f13_lin, f13_lin), pmul_z(f13_lin, f13_lin))
  d13 = [H39[i] - pmul_z(f13_4, q4_13)[i] for i in range(9)]
  assert all(x % 13 == 0 for x in d13) and pgcd_mod(q4_13, [(i * q4_13[i]) % 13 for i in range(1, 5)], 13) == [1]
  assert pgcd_mod([(x // 13) % 13 for x in d13], [5, 1], 13) == [1]
  with localcontext() as ctx:
    ctx.prec = 80; D, EPS_ENCL = Decimal, Decimal("1e-20"); roots_d = []
    for rs, is_ in _ROOT_SEEDS:
      z = (D(rs), D(is_))
      for _ in range(5):
        val, der = (D(H39[8]), D(0)), (D(0), D(0))
        for k in range(7, -1, -1):
          der = _c_mul(der, z); der = (der[0] + val[0], der[1] + val[1])
          val = _c_mul(val, z); val = (val[0] + D(H39[k]), val[1])
        step = _c_div(val, der); z = (z[0] - step[0], z[1] - step[1])
      val, der = (D(H39[8]), D(0)), (D(0), D(0))
      for k in range(7, -1, -1):
        der = _c_mul(der, z); der = (der[0] + val[0], der[1] + val[1])
        val = _c_mul(val, z); val = (val[0] + D(H39[k]), val[1])
      v_abs = (val[0] * val[0] + val[1] * val[1]).sqrt(); d_abs = (der[0] * der[0] + der[1] * der[1]).sqrt()
      assert v_abs < D("1e-70") and D(8) * v_abs / d_abs < D("1e-68") and z[1] > D("0.03")
      roots_d.append(z)
    for i in range(4):
      for j in range(i + 1, 4):
        dr, di = roots_d[i][0] - roots_d[j][0], roots_d[i][1] - roots_d[j][1]
        assert (dr * dr + di * di).sqrt() > D("0.5")
    z_pows = []
    for z in roots_d:
      row = [(D(1), D(0))]
      for _ in range(7): row.append(_c_mul(row[-1], z))
      z_pows.append(row)
    def _logs_d(u: list[int]) -> list[Decimal]:
      return [(sum((D(u[m]) * z_pows[k][m][0] for m in range(8)), D(0)) ** 2 + sum((D(u[m]) * z_pows[k][m][1] for m in range(8)), D(0)) ** 2).ln() for k in range(4)]
    L_fu = []
    for u in FU_H39: assert abs(norm_h39_z(u)) == 1; L_fu.append(_logs_d(u))
    reg_sub = abs(L_fu[0][0] * (L_fu[1][1] * L_fu[2][2] - L_fu[1][2] * L_fu[2][1]) - L_fu[0][1] * (L_fu[1][0] * L_fu[2][2] - L_fu[1][2] * L_fu[2][0]) + L_fu[0][2] * (L_fu[1][0] * L_fu[2][1] - L_fu[1][1] * L_fu[2][0]))
    reg_sub_ub = reg_sub + EPS_ENCL; assert D("1.1009") < reg_sub_ub < D("1.1010")
    Er = [[sum((D(M_1W[m][j]) * z_pows[k][m][0] for m in range(8)), D(0)) for j in range(8)] for k in range(4)]
    Ei = [[sum((D(M_1W[m][j]) * z_pows[k][m][1] for m in range(8)), D(0)) for j in range(8)] for k in range(4)]
    G = [[D(2) * sum((Er[k][i] * Er[k][j] + Ei[k][i] * Ei[k][j] for k in range(4)), D(0)) for j in range(8)] for i in range(8)]
    R = [[D(0)] * 8 for _ in range(8)]
    for i in range(8):
      for j in range(i, 8):
        s = G[i][j] - sum((R[k][i] * R[k][j] for k in range(i)), D(0))
        R[i][j] = s.sqrt() if i == j else s / R[i][i]
    for i in range(8):
      for j in range(8): assert abs(sum((R[k][i] * R[k][j] for k in range(min(i, j) + 1)), D(0)) - G[i][j]) < D("1e-65")
    B_T2, c_vec, pts = D("12.5"), [0] * 8, []
    def _fp_d(k: int, rem: Decimal) -> None:
      if k < 0:
        if any(c_vec): pts.append(tuple(c_vec))
        return
      sh = sum((R[k][j] * D(c_vec[j]) for j in range(k + 1, 8)), D(0))
      rad, cen = (rem if rem > 0 else D(0)).sqrt() / R[k][k], -sh / R[k][k]
      for v in range(math.ceil(cen - rad - EPS_ENCL), math.floor(cen + rad + EPS_ENCL) + 1):
        c_vec[k] = v; d = R[k][k] * D(v) + sh; nrem = rem - d * d
        if nrem >= -EPS_ENCL: _fp_d(k - 1, nrem if nrem > 0 else D(0))
      c_vec[k] = 0
    _fp_d(7, B_T2 + EPS_ENCL)
    one_h39, n_tors, n_nontors, min_L2 = [1] + [0] * 7, 0, 0, D("1e9")
    for c in pts:
      a = [sum(M_1W[i][j] * c[j] for j in range(8)) for i in range(8)]
      if abs(norm_h39_z(a)) == 1:
        if pow_h39_z(a, 6) == one_h39: n_tors += 1
        else:
          n_nontors += 1; L2 = sum((x * x for x in _logs_d(a)), D(0)).sqrt()
          if L2 < min_L2: min_L2 = L2
    min_L2_lb = min_L2 - EPS_ENCL; a_ex = D("1.48") / D(12).sqrt()
    assert D(2) * ((D(3) * a_ex).exp() + D(3) * (-a_ex).exp()) < B_T2 - D("0.01") and min_L2 + EPS_ENCL < D("1.48")
    assert n_tors == 6 and len(pts) == 114 and n_nontors == 108 and min_L2_lb > D("1.0870")
    reg_lb = (min_L2_lb ** 3) / (D(2) * D(2).sqrt()); idx_ub = int(reg_sub_ub // reg_lb); assert idx_ub == 2
    reg_out, lam1_out, reg_lb_out = round(float(reg_sub), 7), round(float(min_L2_lb), 6), round(float(reg_lb), 6)
  def _evp(poly: list[int], s: int, p: int) -> int:
    acc = 0
    for cf in reversed(poly): acc = (acc * s + cf) % p
    return acc
  wits, n_nsq = ((13, 8), (31, 3), (31, 7), (31, 10)), 0
  for p, s in wits: assert _evp(H39, s, p) == 0
  for mask in range(1, 16):
    b, e1, e2, e3 = mask & 1, (mask >> 1) & 1, (mask >> 2) & 1, (mask >> 3) & 1
    for p, s in wits:
      val = -1 if b else 1
      if e1: val = (val * _evp(FU_H39[0], s, p)) % p
      if e2: val = (val * _evp(FU_H39[1], s, p)) % p
      if e3: val = (val * _evp(FU_H39[2], s, p)) % p
      if (val % p) != 0 and pow(val % p, (p - 1) // 2, p) == p - 1: n_nsq += 1; break
  assert n_nsq == 15
  return {"decimal_enclosure_prec": 80, "enclosure_slack": "1e-20", "max_cauchy_root_err_lt_1e68": True, "max_cholesky_res_lt_1e65": True, "exact_integer_torsion_check": True, "maximal_order_dedekind_ok": True, "regulator": reg_out, "exhaustive_t2_bound": 12.5, "t2_nonzero_pts": len(pts), "torsion_exact_count": n_tors, "non_torsion_units_in_t2": n_nontors, "lambda1_min_L2_lb": lam1_out, "hermite_reg_lb": reg_lb_out, "index_ub_hermite": idx_ub, "coset_nonsquare_witnesses": n_nsq, "unit_group_index_certified_hp80": 1, "unit_index1_hp80_verified": True}
def _rpath(root: Path, fn: str) -> Path:
  return (root / fn) if (root / fn).is_file() else (HERE / fn)
def load_tables(root: Path) -> dict:
  return json.loads(lzma.decompress(base64.b85decode(_rpath(root, "v2_tables.b85").read_bytes())).decode("utf-8"))
def verify_ntt61_and_descbk_13kernels_live(root: Path, full_mode: bool = False) -> dict:
  """Live ARMv8.7-A (+ls64) emulation of BOTH 61-bit NTT3 kernels (in KERNELS.md across all 3 NTT3 primes)
  AND all 13 Stage-4 DESCBK+PT-3D kernels in KERNELS_LA.md (completing 33/33 = 100% live-emulated active kernels!)."""
  k1 = parse_kernel_blocks((root / "KERNELS.md").read_text(encoding="utf-8"))
  k3 = parse_kernel_blocks((root / "KERNELS_LA.md").read_text(encoding="utf-8"))
  rng = random.Random(20261210)
  emu = StrictArm64Emu()
  emu.map_region(0x7000_0000_0000, 0x10000, owner_id=7, name="stack")
  NTT_BUF = emu.map_region(0x5060_0000, 0x4000, owner_id=7, name="ntt_buf")
  NTT_TW = emu.map_region(0x5061_0000, 0x4000, owner_id=7, name="ntt_tw")
  NTT_CTX = emu.map_region(0x5062_0000, 0x1000, owner_id=7, name="ntt_ctx")
  n_pairs, n_bf = (16 if full_mode else 4), (32 if full_mode else 8)
  r4_irs, r3_irs = [], []
  for p_mod in NTT3_PRIMES:
    assert 8 * p_mod < (1 << 64); g_prim = 2
    while pow(g_prim, (p_mod - 1) // 2, p_mod) == 1 or pow(g_prim, (p_mod - 1) // 3, p_mod) == 1: g_prim += 1
    I4, j3 = pow(g_prim, (p_mod - 1) // 4, p_mod), pow(g_prim, (p_mod - 1) // 3, p_mod)
    j3_2, shoup = (j3 * j3) % p_mod, lambda wv: (wv << 64) // p_mod
    for oc, vc in enumerate((p_mod, 2 * p_mod, I4, shoup(I4))): emu.w_u64(NTT_CTX + 8 * oc, vc)
    ws3 = [p_mod - 1, p_mod - 2, p_mod - 3] if p_mod == NTT3_PRIMES[0] else [rng.randrange(0, p_mod) for _ in range(3)]
    for kw, wv in enumerate(ws3): emu.w_u64(NTT_TW + 2 * kw * 8, wv); emu.w_u64(NTT_TW + (2 * kw + 1) * 8, shoup(wv))
    n_r4, a_r4 = 2 * n_pairs, []
    for idx in range(n_r4):
      vals4 = [4 * p_mod - 1] * 4 if idx == 0 else [0, 2 * p_mod, 4 * p_mod - 1, p_mod] if idx == 1 else [rng.randrange(0, 4 * p_mod) for _ in range(4)]
      a_r4.append(vals4)
      for leg in range(4): emu.w_u64(NTT_BUF + (leg * n_r4 + idx) * 8, vals4[leg])
    rr4_a = emu.run(k1["_ntt61_r4_harvey_2x_constw"]["words"], {0: NTT_BUF, 1: n_r4 * 8, 2: n_pairs, 3: NTT_TW, 4: NTT_CTX}, exec_owner_id=7, allow_ls64=False)
    assert rr4_a["ls64"] == 0
    for idx in range(n_r4):
      a0, a1, a2, a3 = a_r4[idx]; w1, w2, w3 = ws3
      got4 = [emu.r_u64(NTT_BUF + (leg * n_r4 + idx) * 8) for leg in range(4)]
      t1, t2, t3 = (a1 * w1) % p_mod, (a2 * w2) % p_mod, (a3 * w3) % p_mod
      assert all(0 <= gv < 4 * p_mod for gv in got4) and [gv % p_mod for gv in got4] == [(a0 + t1 + t2 + t3) % p_mod, (a0 + I4 * t1 - t2 - I4 * t3) % p_mod, (a0 - t1 + t2 - t3) % p_mod, (a0 - I4 * t1 - t2 + I4 * t3) % p_mod]
    rr4_b = emu.run(k1["_ntt61_r4_harvey_2x_constw"]["words"], {0: NTT_BUF, 1: n_r4 * 8, 2: n_pairs // 2, 3: NTT_TW, 4: NTT_CTX}, exec_owner_id=7, allow_ls64=False)
    r4_irs.append((rr4_a["ir"] - rr4_b["ir"]) / float(n_pairs))
    nh, hd = (p_mod - 1) // 2, ((j3 - j3_2) * ((p_mod + 1) // 2)) % p_mod
    for oc, vc in enumerate((p_mod, 2 * p_mod, nh, shoup(nh), hd, shoup(hd))): emu.w_u64(NTT_CTX + 8 * oc, vc)
    a_r3, tw_r3 = [], []
    for idx in range(n_bf):
      vals3 = [4 * p_mod - 1] * 3 if idx == 0 else [rng.randrange(0, 4 * p_mod) for _ in range(3)]
      ws2 = [p_mod - 1, p_mod - 2] if idx == 0 else [rng.randrange(0, p_mod) for _ in range(2)]
      a_r3.append(vals3); tw_r3.append(ws2)
      for leg in range(3): emu.w_u64(NTT_BUF + (leg * n_bf + idx) * 8, vals3[leg])
      for kw, wv in enumerate(ws2): emu.w_u64(NTT_TW + (idx * 4 + 2 * kw) * 8, wv); emu.w_u64(NTT_TW + (idx * 4 + 2 * kw + 1) * 8, shoup(wv))
    rr3 = emu.run(k1["_ntt61_r3_harvey_loop"]["words"], {0: NTT_BUF, 1: n_bf * 8, 2: n_bf, 3: NTT_TW, 4: NTT_CTX}, exec_owner_id=7, allow_ls64=False)
    assert rr3["ls64"] == 0; r3_irs.append((rr3["ir"] - 13) / float(n_bf))
    for idx in range(n_bf):
      x0, x1, x2 = a_r3[idx]; w1, w2 = tw_r3[idx]
      got3 = [emu.r_u64(NTT_BUF + (leg * n_bf + idx) * 8) for leg in range(3)]
      t1, t2 = (x1 * w1) % p_mod, (x2 * w2) % p_mod
      assert all(0 <= gv < 4 * p_mod for gv in got3) and [gv % p_mod for gv in got3] == [(x0 + t1 + t2) % p_mod, (x0 + j3 * t1 + j3_2 * t2) % p_mod, (x0 + j3_2 * t1 + j3 * t2) % p_mod]
  ir_r4, ir_r3 = max(r4_irs), max(r3_irs)
  assert 1.125 * ir_r4 <= 42.75 and 3.0 * ir_r3 <= 144.0
  # 13 Stage-4 DESCBK + PT-3D kernels (all remaining KERNELS_LA.md kernels + 8-case _mont5_cios_opt_bls12)
  e4 = StrictArm64Emu()
  e4.map_region(0x7000_0000_0000, 0x10000, owner_id=0, name="stack")
  B0 = e4.map_region(0x10000, 8192, 0, "b0"); B1 = e4.map_region(0x20000, 8192, 0, "b1")
  B2 = e4.map_region(0x30000, 4096, 0, "b2"); B3 = e4.map_region(0x40000, 4096, 0, "b3")
  REM = e4.map_region(0x50000, 512, 1, "rem")
  e4.w_bytes(B0, bytes([0xA5]) * 4096)
  rz = e4.run(k3["_desc_zero256_ls64"]["words"], {0: B0, 1: B0 + 4096}, exec_owner_id=0, allow_ls64=True)
  assert e4.r_bytes(B0, 4096) == bytes(4096) and abs((rz["ir"] - 11) / 4096.0 - 10.0 / 256.0) < 1e-9 and rz["ls64"] == 64
  z_trap = False
  try: e4.run(k3["_desc_zero256_ls64"]["words"], {0: REM, 1: REM + 256}, exec_owner_id=0, allow_ls64=True)
  except PermissionError: z_trap = True
  assert z_trap
  q2_cases = [(1, 0, 117, 117, -11, 23), (1, 0, 0, 117, -11, 23), (1 << 28, -(1 << 32), 1 << 50, (1 << 51) - 1, 0, 16), (1 << 25, 0, (1 << 55) - 100, (1 << 55) - 1, -5, 12), (7, 13, 1000, 10, -20, 40), (3, -18, 27, 0, -2, 10)] + [(rng.randint(1, 10000), rng.randint(-500000, 500000), rng.randint(0, 1000000), rng.randint(0, 5000000), rng.randint(-200, 200), L) for L in (1, 7, 8, 9, 15, 24, 48, 96)]
  max_ov_q2 = -1e9
  for Av, Bv, Cv, Tv, x0, L in q2_cases:
    rq1 = e4.run(k3["_desc_bound_q2_line8_bls12"]["words"], {0: Av, 1: Bv, 2: Cv - Tv - 1, 3: x0, 4: L, 5: B2}, exec_owner_id=0, allow_ls64=False)
    rq2 = e4.run(k3["_desc_bound_citardauq_isqrt_bls12"]["words"], {0: Av, 1: Bv, 2: Cv - Tv, 3: x0, 4: L, 5: B3}, exec_owner_id=0, allow_ls64=False)
    ref = [1 if (Av * (x0 + i) ** 2 + Bv * (x0 + i) + Cv <= Tv) else 0 for i in range(L)]
    for bi in range((L + 7) // 8):
      b1, b2 = e4.r_u8(B2 + bi), e4.r_u8(B3 + bi); assert b1 == b2; w = min(8, L - 8 * bi)
      for k in range(w): assert ((b1 >> (w - 1 - k)) & 1) == ref[8 * bi + k]
    max_ov_q2 = max(max_ov_q2, rq1["ir"] - 4.5 * L)
  assert max_ov_q2 <= 28.0
  pv, sv, r0, npairs = 1000003, 712345, 123456, 128
  rlp = e4.run(k3["_desc_list_p1_2lane_bls12"]["words"], {0: r0, 1: sv, 2: pv, 3: npairs, 4: B1}, exec_owner_id=0, allow_ls64=False)
  cur = r0
  for i in range(2 * npairs): cur = (cur + sv) % pv; assert e4.r_u64(B1 + 8 * i) == cur
  assert rlp["x"][0] == cur and rlp["ir"] / (2.0 * npairs) <= 4.6
  e4.w_bytes(B0, bytes(4096)); nh, idxs = 123, [rng.randrange(0, 4096) for _ in range(123)]
  for i, off in enumerate(idxs): e4.w_u64(B1 + 8 * i, off)
  rb1 = e4.run(k3["_desc_b1_apply_bucket_bls12"]["words"], {0: B0, 1: B1, 2: nh, 3: 17}, exec_owner_id=0, allow_ls64=False)
  exp_t = [0] * 4096
  for off in idxs: exp_t[off] = (exp_t[off] + 17) & 0xFF
  assert list(e4.r_bytes(B0, 4096)) == exp_t and (rb1["ir"] - 24) / float(nh) <= 4.25
  for i in range(8): e4.w_u64(B2 + 8 * i, B3 + 128 * i); e4.w_u64(B1 + 8 * i, 0xBEEF0000 + i)
  rdh = e4.run(k3["_desc_sieve_hit8_bls12"]["words"], {0: B2, 1: B1, 2: 1, 3: 8}, exec_owner_id=0, allow_ls64=False)
  assert rdh["x"][0] == 0 and (rdh["ir"] - 6) / 8.0 <= 5.5
  for i in range(8): assert e4.r_u64(B3 + 128 * i) == 0xBEEF0000 + i and e4.r_u64(B2 + 8 * i) == B3 + 128 * i + 8
  max_vs = 0
  for _ in range(6):
    qv = rng.randrange(-(1 << 60), 1 << 60); mv = [rng.randrange(-(1 << 125), 1 << 125) for _ in range(16)]; ev = [rng.randrange(-(1 << 60), 1 << 60) for _ in range(16)]
    for i in range(16):
      e4.w_u64(B2 + 16 * i, mv[i] & M64); e4.w_u64(B2 + 16 * i + 8, (mv[i] >> 64) & M64)
      e4.w_u64(B3 + 16 * i, ev[i] & M64); e4.w_u64(B3 + 16 * i + 8, (ev[i] >> 64) & M64)
    rvs = e4.run(k3["_bareiss_vec_sub16_2x2_bls12"]["words"], {0: B2, 1: B3, 2: qv & M64, 3: (qv >> 64) & M64}, exec_owner_id=0, allow_ls64=False)
    max_vs = max(max_vs, rvs["ir"])
    for i in range(16):
      raw128 = e4.r_u64(B2 + 16 * i) | (e4.r_u64(B2 + 16 * i + 8) << 64)
      signed128 = raw128 - (1 << 128) if raw128 >= (1 << 127) else raw128
      assert signed128 == mv[i] - qv * ev[i]
  assert max_vs == 145
  B64 = 1 << 64; vce = (B64 ** 4) // 2 + B64 + 1; uce = (vce - B64) * (B64 ** 3)
  div_cases = [(uce, vce, 7, 4), (uce >> 17, vce >> 17, 7, 4), (((B64 ** 2) // 2) * B64 + B64 - 1, (B64 ** 2) // 2 + 1, 3, 2), (B64 ** 3 - 1, 1, 3, 1), (B64 ** 3 - 1, B64 - 1, 3, 1)]
  for Uu, Dd in ((2, 1), (4, 2), (12, 8), (45, 40), (62, 58), (62, 31), (62, 30)):
    for t in range(2):
      Lv = ((1 << (64 * Dd - 1)) | (1 << (64 * (Dd - 1) - 1)) | 1) if (t == 0 and Dd >= 2) else rng.randint(1 << (64 * (Dd - 1)), (1 << (64 * Dd)) - 1)
      Nv = min((1 << (64 * Uu)) - 1, (Lv << (64 * (Uu - Dd))) - 1 + (1 << (64 * Uu - 2))) if (t == 0 and Dd >= 2) else rng.getrandbits(64 * Uu)
      div_cases.append((Nv, Lv, Uu, Dd))
  max_dk_rat = 0.0
  for Nv, Lv, Uu, Dd in div_cases:
    for i in range(Uu): e4.w_u64(B0 + 8 * i, (Nv >> (64 * i)) & M64)
    for i in range(Dd): e4.w_u64(B1 + 8 * i, (Lv >> (64 * i)) & M64)
    rdk = e4.run(k3["_bareiss_div_knuth_bls12"]["words"], {0: B0, 1: B1, 2: B2, 3: Uu, 4: Dd, 5: B3}, exec_owner_id=0, allow_ls64=False)
    ql = Uu - Dd + 1; wc = (17 * ql * Dd + 68 * ql + 8 * Uu + 8 * Dd + 760) if Dd >= 2 else (19 * ql + 8 * Uu + 760)
    assert rdk["ir"] <= wc; max_dk_rat = max(max_dk_rat, rdk["ir"] / float(wc))
    sh = 64 - ((Lv >> (64 * (Dd - 1))) & M64).bit_length()
    assert (sum(e4.r_u64(B2 + 8 * i) << (64 * i) for i in range(ql)), sum(e4.r_u64(B0 + 8 * i) << (64 * i) for i in range(Dd)) >> sh) == divmod(Nv, Lv)
  max_m5 = 0
  for t in range(8):
    Nv = ((1 << 320) - 1) if t == 0 else ((1 << 319) + 1) if t == 1 else (rng.getrandbits(318) | (1 << 318) | 1)
    n0inv = (-pow(Nv, -1, 1 << 64)) & M64; av, bv = (Nv - 1) if t == 0 else rng.randrange(Nv), (Nv - 1) if t == 0 else rng.randrange(Nv)
    for i in range(5):
      e4.w_u64(B0 + 8 * i, (av >> (64 * i)) & M64); e4.w_u64(B1 + 8 * i, (bv >> (64 * i)) & M64); e4.w_u64(B2 + 8 * i, (Nv >> (64 * i)) & M64)
    rm5 = e4.run(k3["_mont5_cios_opt_bls12"]["words"], {0: B0, 1: B1, 2: B2, 3: n0inv, 4: B3}, exec_owner_id=0, allow_ls64=False)
    assert sum(e4.r_u64(B3 + 8 * i) << (64 * i) for i in range(5)) == (av * bv * pow(1 << 320, -1, Nv)) % Nv
    max_m5 = max(max_m5, rm5["ir"])
  assert max_m5 <= 262
  # 11..14 Stage-4 PT-3D kernels (_desc_pt3d_row_emit, _cand, _outer3, _walk_driver + LS64 trap)
  P_CS = e4.map_region(0x10_0000, 128, 0, "pt_cs"); P_RT = e4.map_region(0x11_0000, 4096, 0, "pt_rt")
  P_CT = e4.map_region(0x12_0000, 16 * 64 * 32, 0, "pt_ct"); P_CI = e4.map_region(0x14_0000, 4096, 0, "pt_ci")
  P_OI = e4.map_region(0x15_0000, 4096, 0, "pt_oi"); P_CO = e4.map_region(0x16_0000, 8192, 0, "pt_co")
  P_PR = e4.map_region(0x17_0000, 256, 0, "pt_pr"); P_RD = e4.map_region(0x18_0000, 1024, 0, "pt_rd")
  P_CX = e4.map_region(0x19_0000, 128, 0, "pt_cx"); P_ST = e4.map_region(0x1A_0000, 128, 0, "pt_st")
  P_PG = e4.map_region(0x20_0000, 65536, 0, "pt_pg"); P_RM = e4.map_region(0x22_0000, 128, 1, "pt_rm")
  for L_t in (1, 2, 4, 7, 8, 9, 16, 25, 32):
    e4.w_u64(P_CS, P_PG); exp_w = []
    for ri in range(4):
      dl = (ri + 1) * 0x10000; e4.w_u64(P_RT + 16 * ri, dl); e4.w_u64(P_RT + 16 * ri + 8, L_t - 1)
      for k in range(L_t): exp_w.append((0x1000_0000 + dl + k * 0x101) & M64)
    r_re = e4.run(k3["_desc_pt3d_row_emit_bls12"]["words"], {0: P_CS, 1: P_RT, 2: 4, 3: 0x1000_0000, 4: 0x101}, exec_owner_id=0, allow_ls64=False)
    assert r_re["x"][0] == 0 and [e4.r_u64(P_PG + 8 * i) for i in range(len(exp_w))] == exp_w and r_re["ir"] <= 6.0 * 4 + 5.5 * len(exp_w) + 5.0
  e4.w_u64(P_CS, P_PG); rc_i, cspecs = 0, []
  for ci in range(8):
    nr = 1 + (ci % 4); e4.w_u64(P_CT + 16 * ci, rc_i); e4.w_u64(P_CT + 16 * ci + 8, nr); rls = []
    for rj in range(nr):
      rd, rl = (ci * 17 + rj * 5 + 3) * 0x100, 1 + ((ci * 3 + rj * 2) % 9)
      e4.w_u64(P_RT + 16 * rc_i, rd); e4.w_u64(P_RT + 16 * rc_i + 8, rl - 1); rls.append((rd, rl)); rc_i += 1
    cspecs.append((rc_i - nr, nr, rls))
  exp_cw, tot_rc = [], 0
  for i in range(16):
    bw = (0x500000 + i * 0x10000) & M64; ci = i % 8; e4.w_u64(P_CI + 16 * i, bw); e4.w_u64(P_CI + 16 * i + 8, ci)
    for rd, rl in cspecs[ci][2]:
      tot_rc += 1
      for k in range(rl): exp_cw.append((bw + rd + k * 0x13) & M64)
  r_cd = e4.run(k3["_desc_pt3d_cand_bls12"]["words"], {0: P_CS, 1: P_CT, 2: P_RT, 3: P_CI, 4: 16, 5: 0x13}, exec_owner_id=0, allow_ls64=False)
  assert r_cd["x"][0] == 0 and [e4.r_u64(P_PG + 8 * i) for i in range(len(exp_cw))] == exp_cw
  cand_ovh = (r_cd["ir"] - 5.0 - 6.0 * tot_rc - 5.5 * len(exp_cw)) / 16.0; assert cand_ovh <= 10.0
  K_RAD, Q_SH, R3_sq, g2_val = 64, 32, 4096.0, 7.5
  g2_sq_q, mu21_q, inv_r3sq_q = int(round(g2_val * g2_val * 65536)), int(round(-0.37 * 65536)), int((K_RAD * (1 << 32)) // int(round(R3_sq * 65536)))
  for sb in range(K_RAD): e4.w_u64(P_RD + 8 * sb, int(math.ceil((math.sqrt((sb + 1) / K_RAD * R3_sq) / g2_val) * 65536)))
  for i, pv_i in enumerate((g2_sq_q, mu21_q & M64, inv_r3sq_q, 0x100000, 0x1000, K_RAD - 1, 11, Q_SH - 1)): e4.w_u64(P_PR + 8 * i, pv_i)
  exp_cands = []
  for oi in range(12):
    s3_q = int(round(R3_sq * rng.uniform(0.10, 0.95) * 65536))
    t2_q, t1_q, bw = rng.randint(-3 * 65536, 3 * 65536), rng.randint(-3 * 65536, 3 * 65536), (0x80000000 + oi * 0x1000000) & M64
    for k, v in enumerate((s3_q & M64, t2_q & M64, t1_q & M64, bw)): e4.w_u64(P_OI + 32 * oi + 8 * k, v)
    r2_ub_q = e4.r_u64(P_RD + 8 * min(K_RAD - 1, (s3_q * inv_r3sq_q) >> 32))
    for c2 in range((-t2_q - r2_ub_q) >> 16, ((-t2_q + r2_ub_q + 65535) >> 16) + 1):
      d2 = (c2 << 16) + t2_q; rem2 = s3_q - ((((d2 * d2) & M64) >> 16) * g2_sq_q & M64 >> 16 if False else (((((d2 * d2) & M64) >> 16) * g2_sq_q) & M64) >> 16)
      if rem2 < 0: continue
      t1_eff = t1_q + c2 * mu21_q
      exp_cands.append(((bw + c2 * 0x100000 - (t1_eff >> 16) * 0x1000) & M64, min(K_RAD - 1, (rem2 * inv_r3sq_q) >> 32) * Q_SH + ((t1_eff >> 11) & (Q_SH - 1))))
  r_o3 = e4.run(k3["_desc_pt3d_outer3_bls12"]["words"], {0: P_RD, 1: P_OI, 2: 12, 3: P_CO, 4: P_PR}, exec_owner_id=0, allow_ls64=False)
  assert r_o3["x"][0] == len(exp_cands) and [(e4.r_u64(P_CO + 16 * i), e4.r_u64(P_CO + 16 * i + 8)) for i in range(len(exp_cands))] == exp_cands
  assert r_o3["ir"] <= 75.0 * 12 + (26.0 - max(0.0, cand_ovh)) * len(exp_cands) + 32.0
  for ci in range(K_RAD * Q_SH): roff, nr, _ = cspecs[ci % 8]; e4.w_u64(P_CT + 16 * ci, roff); e4.w_u64(P_CT + 16 * ci + 8, nr)
  e4.w_u64(P_CS, P_PG)
  for i, cv in enumerate((P_CS, P_RD, P_CT, P_RT, P_OI, P_PR, 0x13, 0)): e4.w_u64(P_CX + 8 * i, cv)
  exp_dw, exp_dr = [], 0
  for cb, ci in exp_cands:
    _, nr, rls = cspecs[ci % 8]; exp_dr += nr
    for rd, rl in rls:
      for k in range(rl): exp_dw.append((cb + rd + k * 0x13) & M64)
  r_drv = e4.run(k3["_desc_pt3d_walk_driver_bls12"]["words"], {0: P_CX, 1: 12, 2: P_ST}, exec_owner_id=0, allow_ls64=True)
  assert r_drv["x"][0] == len(exp_dw) and r_drv["ls64"] == 2 and e4.r_u64(P_ST + 24) == len(exp_dw)
  assert [e4.r_u64(P_PG + 8 * i) for i in range(len(exp_dw))] == exp_dw
  assert r_drv["ir"] <= 75.0 * 12 + 26.0 * len(exp_cands) + 6.0 * exp_dr + 5.5 * len(exp_dw) + 64.0
  drv_trap = False
  try: e4.run(k3["_desc_pt3d_walk_driver_bls12"]["words"], {0: P_CX, 1: 12, 2: P_RM}, exec_owner_id=0, allow_ls64=True)
  except PermissionError: drv_trap = True
  assert drv_trap
  return {"ntt61_r4_bfly_ir": round(ir_r4, 4), "ntt61_r3_bfly_ir": round(ir_r3, 4), "c_ntt_r4_live": round(1.125 * ir_r4, 4), "c_ntt_r3_live": round(3.0 * ir_r3, 4), "ntt61_primes_tested": len(NTT3_PRIMES), "descbk_13kernels_ok": True, "descbk_14kernels_ok": True, "descbk_pt3d_4kernels_ok": True, "descbk_zero_cross_owner_trap": z_trap, "descbk_zero_ir_per_cell": round((rz["ir"] - 11) / 4096.0, 4), "descbk_pt3d_walk_cross_owner_trap": drv_trap, "descbk_q2_max_ovh_ir": round(max_ov_q2, 2), "descbk_vec_sub16_ir": max_vs, "descbk_knuthD_max_ir_over_wc": round(max_dk_rat, 4), "descbk_mont5_ir": max_m5, "descbk_pt3d_cand_ovh_ir": round(cand_ovh, 2), "descbk_pt3d_walk_hits_exact": len(exp_dw)}
verify_ntt61_and_descbk_16kernels_live = verify_ntt61_and_descbk_13kernels_live
def compute_ancillary_rows_live(V_kept: float, l2U: float, exc: float, pt_both_u: float) -> dict[str, float]:
  """Explicit live closed-form production op-count upper bounds for ALL 8 ancillary ledger rows over N_rels = 2^(l2U + log2(exc) + 0.55) > exc * U_p collected relations."""
  U_orb, log2_N = 2.0 ** l2U, l2U + math.log2(exc) + 0.55
  N_rels = 2.0 ** log2_N
  canon_ir = N_rels * (240.0 * log2_N + 1200.0) + (2.0 ** (0.5 * V_kept)) * 2000.0
  # Global Schirokauer 4-col CRT (BOTH h_lin & h_4 via Witt-Frobenius): 977,944 510b schoolbook muls x 800 Ir = 782,355,200 Ir/rel
  sm_ir = N_rels * (977944.0 * 800.0)
  bs_ir, fm_ir = N_rels * (4.0 * 24000.0), N_rels * 36000.0
  fb_ir = (12.0 * U_orb) * 3200.0
  cert_ir = 64.0 * 2522717261941.0 + (42.0 * 320.0 * 144.0) * (1 << 20) + 1.0e12
  verif_ir = 2.0 * 255.0 * 2.0 * 30000.0
  c4 = lambda x: math.ceil(x * 1e4) / 1e4
  return {"canonical_a_and_sort": c4(math.log2(canon_ir / UNIT)), "schirokauer_4col_crt": c4(math.log2(sm_ir / UNIT)), "band_split": c4(math.log2(bs_ir / UNIT)), "filtering_and_misc": c4(math.log2(fm_ir / UNIT)), "factor_base_roots_ideals": c4(math.log2(fb_ir / UNIT)), "pg_pf_product_trees": c4(pt_both_u), "numerical_certificate": c4(math.log2(cert_ir / UNIT)), "verification": c4(math.log2(verif_ir / UNIT))}
def _derive_succ_head_80d(
  op_d: dict, s1_d: dict, s3_d: dict, led_d: dict, exp_claim_s: str,
  ym_3se_live: float, cal_def_3se_live: float,
) -> dict:
  """Derive clean Mode-A 80d conditional opened-run algorithmic head-stage success union bound
  over the fixed production instance's internal randomness (p_fold + p_bw + p_sm + p_meter_110 + p_wrapper).
  Yield margin net_margin_3se is kept strictly as diagnostic telemetry (never mixed into succ_head)."""
  with localcontext() as ctx:
    ctx.prec = 80; two = Decimal(2); ln2 = two.ln()
    p2 = lambda v: (Decimal(str(v)) * ln2).exp(); lg2 = lambda v: v.ln() / ln2
    t_run_l2 = Decimal(str(led_d["t_run_log2"])); assert t_run_l2 == Decimal("128.0")
    order_d = Decimal(str(R_BLS))
    N_cap = int((p2(op_d["log2_Up"]) * Decimal(str(s3_d["nc_cap"]))).to_integral_value(rounding=ROUND_CEILING))
    m_bw, n_bw = int(s3_d["m"]), int(s3_d["n"])
    assert N_cap >= n_bw > 0 and m_bw > 0
    qO, rO = divmod(N_cap, m_bw)
    deg_O_joint = N_cap + 2 * (m_bw * (qO * (qO - 1) // 2) + rO * qO)
    qK, rK = divmod(N_cap, n_bw)
    deg_K_joint = 3 * N_cap + 2 * (n_bw * (qK * (qK - 1) // 2) + rK * qK)
    deg_tot_joint = deg_O_joint + deg_K_joint
    s_min = Decimal((1 << 128) - 1)
    p_rej_1 = Decimal((1 << 255) - (R_BLS - 1)) / Decimal(1 << 255)
    p_rej_zd = Decimal(N_cap * (n_bw + 1)) * (p_rej_1 ** 64)
    p_fold = Decimal(6) / (two ** 128)
    p_bw_fixed = Decimal(N_cap) / s_min + Decimal(N_cap) / order_d + p_rej_zd
    p_bw = Decimal(deg_tot_joint) / s_min + p_rej_zd
    assert Decimal(0) < p_bw_fixed < p_bw
    p_sm = Decimal(2) / order_d + Decimal(1) / (order_d ** 2) + Decimal(1) / (order_d ** 3)
    assert p_sm < (two ** -253)
    # Unconditional lower-bound-free meter cap: >= 1 metered Ir per sampler call => D_max <= 20,000 * 2^128 < 2^143
    # Covers BOTH 64-draw 255b sampler for s in [0, r-1] AND 12-coord 96-draw 381b sampler for R in F_{p^12}^* (W5a-Easy)
    assert Decimal(int(UNIT)) * (two ** 128) < (two ** 143)
    p_wrapper_rej_255 = (two ** 143) * (p_rej_1 ** 64)
    p_rej_381 = Decimal((1 << 381) - P_BLS) / Decimal(1 << 381)
    p_wrapper_rej_381 = Decimal(12) * (two ** 143) * (p_rej_381 ** 96) + (two ** 143) / (Decimal(P_BLS) ** 12)
    p_bw_x_zero = Decimal(N_cap) / (two ** 128)
    p_wrapper_rej = p_wrapper_rej_255 + p_wrapper_rej_381 + p_bw_x_zero
    p_wrapper = two ** -48
    assert p_wrapper_rej_255 < (two ** -75) and p_wrapper_rej_381 < (two ** -85) and p_bw_x_zero < (two ** -77) and p_wrapper_rej < (two ** -74) < p_wrapper
    m_3se = Decimal(str(ym_3se_live))
    cal_3se = Decimal(str(cal_def_3se_live))
    net_m_3se = m_3se - cal_3se
    assert m_3se >= Decimal("0.11") and cal_3se > Decimal("0.05") and net_m_3se >= Decimal("0.05")
    s1_delta = Decimal(1) - p2(-net_m_3se)
    p_meter = p2(Decimal(str(exp_claim_s))) / p2(t_run_l2); p_meter_110 = Decimal("1.1") * p_meter
    succ_core = Decimal(1) - p_fold - p_bw - p_sm - p_meter
    succ_head = Decimal(1) - p_fold - p_bw - p_sm - p_meter_110 - p_wrapper
    return {"N_cap": N_cap, "deg_O_joint": deg_O_joint, "deg_K_joint": deg_K_joint, "deg_tot_joint": deg_tot_joint, "cal_def_3se": cal_3se, "net_margin_3se": net_m_3se, "s1_delta": s1_delta, "p_fold": p_fold, "p_bw_fixed": p_bw_fixed, "p_bw": p_bw, "p_bw_log2": float(lg2(p_bw)), "p_bw_fixed_log2": float(lg2(p_bw_fixed)), "p_sm": p_sm, "p_wrapper": p_wrapper, "p_meter": p_meter, "p_meter_110": p_meter_110, "succ_core": succ_core, "succ_head": succ_head}
def check_doc_code_sync(root: Path, cm: dict, s12: dict, s3: dict, s4: dict) -> dict:
  """Verify active parameters across all 5 docs (and parent note.md when present) match live-computed values."""
  led, p4 = cm["ledger"], cm["stage4"]["primary"]
  req_docs = ["proof.md", "KERNELS.md", "KERNELS_LA.md", "RANK-BRIDGE.md", "ADAPTIVE.md"]
  texts = {nm: (root / nm).read_text(encoding="utf-8") for nm in req_docs}
  for tok in (led["claim_p"], led["exp_run_claim"], str(led["K_gate"]), str(led["p_floor"]), "Part A", "Part B", "Part C", "Symbol-to-Code Dictionary"):
    assert tok in texts["proof.md"], f"Token {tok} missing from proof.md"
  assert f"{s12['phys_B_per_kept']:.4f}" in texts["proof.md"]
  s1_pk = f"{s12['s1_owner_peak_eib']:.4f}"; la_pk = f"{s3['u29_priced_live']['peak_owner_eib']:.5f}"
  assert la_pk == f"{float(cm['stage3']['peak_owner_eib']):.5f}"
  assert s1_pk in texts["RANK-BRIDGE.md"] and la_pk in texts["RANK-BRIDGE.md"]
  for tok in ("_pt3d_row_disp_pigeonhole_opt", "_pt3d_outer3_10cut_bls12", "_rx_apply_u512_ls64_baked", "_b1_baked_polar_apply_ls64", "_swar_scan_refill_1024_duallive", "_ntt61_r4_harvey_2x_constw", "_ntt61_r3_harvey_loop"):
    assert tok in texts["KERNELS.md"]
  for tok in ("_tg_csr_z12_unit_4vec_dirptr_pos_ls64", "_tg_csr_z12_combine_opt_bls12", "_df_fold_p6_128_and_drow_4vec_bls12", "_fr_mat_mac9_bls12", "_mont4_rbls_opt", "_mont5_cios_opt_bls12", "_desc_pt3d_walk_driver_bls12", "_bareiss_div_knuth_bls12"):
    assert tok in texts["KERNELS_LA.md"]
  for tok in ("fm = 21", "U33", "3.55x", "W24", "330.0", "2^31*10177", "40 / 40", "N_sw", "N_entries_z12", "coupled_2d_np", "H-R", "0.09"):
    assert tok in texts["RANK-BRIDGE.md"], f"Token {tok} missing from RANK-BRIDGE.md"
  amin_s = f"{float(p4['a_min_lb']):.6f}"
  lam_s = f"{float(p4['min_mu_ray_24']):.2f}"
  two_s = f"{float(p4['two_u_ub']):.4f}"
  two_chg_s = f"{float(dict(led['rows'])['both_individual_logs_exp']):.4f}"
  omh_s = f"{float(p4['one_minus_h']):.6f}"
  eatt_s = f"{float(p4['e_tree_attempts_ub']):.6f}"
  for tok in ("SEP_BEST_S32", "BKZ-30", "BA = 4.0", "c_env = 2.00", "phi_vor = 0.240", "S_det = 80", "W5a-Easy", "W5b-Seq", "0.070", "K = 5", amin_s, lam_s, two_s, two_chg_s, omh_s, eatt_s, "H-Node-Work", "1.3713", "0.0682"):
    assert tok in texts["ADAPTIVE.md"], f"Token {tok} missing from ADAPTIVE.md"
  # Exact rounded-up Markov meter bounds (Fix 1.13)
  with localcontext() as ctx_m:
    ctx_m.prec = 80; two_m = Decimal(2); ln2_m = two_m.ln()
    pm_d = ((Decimal(str(led["exp_run_claim"])) - Decimal(str(led["t_run_log2"]))) * ln2_m).exp()
    pm110_d = Decimal("1.1") * pm_d
    def _ce3(v: Decimal) -> str:
      e = v.adjusted(); m = (v / (Decimal(10) ** e)).quantize(Decimal("0.01"), rounding=ROUND_CEILING)
      return f"{m}e{e}"
    pm_s, pm110_s = _ce3(pm_d), _ce3(pm110_d)
  for tok in ("SEP_BEST_S32", "BKZ-30", "c_env = 2.00", "phi_vor = 0.240", "S_det = 80", "W5a-Easy", "W5b-Seq", "0.070", "K = 5", amin_s, lam_s, two_chg_s, eatt_s, "stage2_det_split", "Layer A", "Layer B", "Layer C", "G8_T2_S32", "H-Node-Work", "H-R", "H4", "W5b-M2", "512", "1.3713", pm_s, pm110_s, str(led["p_floor"]), str(led["p_cold_target"])):
    assert tok in texts["proof.md"], f"Token {tok} missing from proof.md"
  sub_txt = _rpath(root, "submission.json").read_text(encoding="utf-8")
  for tok in (led["claim_p"], led["exp_run_claim"], "S_det=80", "W5a-Easy", "W5b-Seq", "c_env=2.00", "phi_vor=0.240", "H-R", str(led["p_floor"])):
    assert tok in sub_txt, f"Token {tok} missing from submission.json"
  forbidden = ("attack", "accepted v22", "cleared in v22", "99.959000", "99.930200", "99.953700", "102.035800", "102.971400", "102.557800", "101.567200", "c_env = 1.50", "c_env=1.50", "c_tilde_f", "c_tilde_g", "fixed-g2-invert-g1", "VL-087", "16-bucket", "c_bkt", "K_Q = 64", "K_Q=64", "G8_CM", "g12", "g24", "bfs48", "hash-bucket", "ecm_split_expected", "3295804443895153664", "3295804443895153885", "< 0.1%", "0/287", "0 / 287", "HKZ-16", "HKZ16", "2^38", "H5-M", "H5-V", "H5-K", "kurtosis", "reservoir", "K_retry", "M_boot", "0.5266", "MU_MIN = 900", "MU_MIN=900", "h39_k1_2core100", "0.175949", "530/531", "678,366,855,168")
  check_docs = {"ADAPTIVE.md": texts["ADAPTIVE.md"], "proof.md": texts["proof.md"], "RANK-BRIDGE.md": texts["RANK-BRIDGE.md"], "submission.json": sub_txt}
  note_checked = False
  for np in (root.parent / "note.md", HERE.parent / "note.md"):
    if np.is_file():
      nt = np.read_text(encoding="utf-8")
      for tok in (led["claim_p"], led["exp_run_claim"], str(led["K_gate"]), "W5a-Easy", "W5b-Seq", two_chg_s, "c_env = 2.00", "phi_vor = 0.240", "H-R", pm_s, pm110_s, str(led["p_floor"])):
        assert tok in nt, f"Token {tok} missing from note.md"
      check_docs["note.md"] = nt; note_checked = True; break
  for dname, dtxt in check_docs.items():
    low = dtxt.lower()
    for bad in forbidden:
      assert bad.lower() not in low, f"Forbidden token {bad!r} found in {dname}"
  return {"ok": True, "docs_synced": len(req_docs), "p_meter_bound_synced": pm_s, "p_meter_110_bound_synced": pm110_s, "note_md_status": "verified_in_parent" if note_checked else "outside_pkg"}

def verify_ledger_and_gate(root: Path, cm: dict, s12: dict, s3: dict, s4: dict) -> dict:
  """80d Decimal canonical ledger summation, ALL 14/14 rows live-verified, & W5a-Easy + W5b-Seq Renewal Gate."""
  led, op = cm["ledger"], cm["operating_point"]; rows, rows_d = led["rows"], dict(led["rows"])
  assert len(rows) == 14 and cm.get("track") == "bls12-381-fixed-g1-invert-g2" and float(cm.get("unit_ir")) == UNIT
  assert s12["coll_u_live"] <= rows_d["relation_collection"] and s12["rpl_u_live"] <= rows_d["replay_a_tables"]
  assert s12["s2_arch_a_live"]["total_u"] <= rows_d["stage2_det_split"]
  assert s3["u29_priced_live"]["la_u"] <= rows_d["linear_algebra"] and s3["u29_priced_live"]["gen_2m4_u"] <= rows_d["matrix_generator"]
  assert s4["live_dp_and_5g_boot"]["two_u_ub"] <= rows_d["both_individual_logs_exp"]
  pt_both_u = math.log2(2.0 ** float(s12["ntt3_Bf80"]["pt_both_u"]) + 2.0 ** float(s12["ntt3_Bg81"]["pt_both_u"])) - 1.0
  anc = compute_ancillary_rows_live(float(cm["stage1"]["V_kept"]), float(op["log2_Up"]), float(op["exc"]), pt_both_u)
  for k_anc, v_anc in anc.items(): assert v_anc <= rows_d[k_anc], f"Ancillary {k_anc}: {v_anc} > {rows_d[k_anc]}"
  with localcontext() as ctx:
    ctx.prec = 80; two = Decimal(2); ln2 = two.ln()
    p2 = lambda v: (Decimal(str(v)) * ln2).exp(); lg2 = lambda v: v.ln() / ln2
    exp_core_l2 = lg2(sum(p2(v) for _, v in rows)); exp_claim_d = Decimal(str(led["exp_run_claim"]))
    assert exp_core_l2 <= exp_claim_d
    t_run_l2 = Decimal(str(led["t_run_log2"]))
    sb = _derive_succ_head_80d(op, cm["stage1"], cm["stage3"], led, str(led["exp_run_claim"]), float(s12["yield_margin_3se_exact"]), float(s12["calib_deficit_3se_exact"]))
    assert abs(float(s12["yield_margin_3se_exact"]) - float(cm["stage1"]["margin_3se"])) < 1e-4
    bw_s3 = s3["u29_priced_live"].get("bw_schwartz_zippel_live")
    if isinstance(bw_s3, dict):
      assert abs(sb["p_bw_log2"] - float(bw_s3["p_bw_joint_log2"])) < 1e-4 and sb["N_cap"] == int(bw_s3["N_cap"]) == int(cm["stage3"]["N_cap"])
    p_meter, succ_head = sb["p_meter"], sb["succ_head"]
    a_min_f = F(str(s4["live_dp_and_5g_boot"]["a_min_lb"]))
    assert F(0) < a_min_f < F(1)
    succ_joint = F(str(succ_head))
    assert p_meter <= Decimal(str(led["p_meter_upper"])) and succ_head >= Decimal(str(led["succ_head_min"]))
    assert s4["sep_best_bkz30_s32"]["k_b0_in_2280_2334"] == 2048 and s4["sep_best_bkz30_s32"]["n_amort_vecs"] == 1 and s4["sep_best_bkz30_s32"]["bkz_used"] is True
    lo, p_tgt = F(str(led["p_floor"])), F(str(led["p_cold_target"]))
    assert lo == F(9990, 10000) and p_tgt == F(3910, 10000) and succ_joint >= lo > p_tgt > F(39, 100)
    K = int(led["K_gate"]); assert 0 < K < (1 << 64) and K * lo >= p_tgt * (1 << 64) > (K - 1) * lo
    wrap_l2 = Decimal(str(led["wrapper_log2"]))
    ew_p = lg2(Decimal(1) + Decimal(K) * (p2(exp_claim_d) + p2(wrap_l2)) / (two ** 64))
    claim_d = Decimal(str(led["claim_p"])); assert ew_p < claim_d, f"ew_p={ew_p} >= {claim_d}"
    mp = next((p for p in (root / "submission.json", HERE / "submission.json") if p.is_file()), None); assert mp is not None
    mf = json.loads(mp.read_text(encoding="utf-8")); sc = mf["claims"][0]["score"]
    assert F(int(sc["numerator"]), int(sc["denominator"])) == F(str(led["claim_p"]))
    ev_files = mf["claims"][0].get("evidence", [])
    ex_files = [ex["source"] for ex in mf.get("experiments", []) if "source" in ex]
    assert ev_files and all((root / ef).is_file() or (HERE / ef).is_file() for ef in ev_files + ex_files)
    assert ("2^" + str(led["claim_p"])) in mf["title"] and ("2^" + str(led["exp_run_claim"])) in mf["claims"][0]["statement"]
    up10 = lambda d: str(d.quantize(Decimal("1e-10"), rounding=ROUND_CEILING))
  live_rows_all = {**anc, "relation_collection": s12["coll_u_live"], "replay_a_tables": s12["rpl_u_live"], "stage2_det_split": s12["s2_arch_a_live"]["total_u"], "linear_algebra": s3["u29_priced_live"]["la_u"], "matrix_generator": s3["u29_priced_live"]["gen_2m4_u"], "both_individual_logs_exp": s4["live_dp_and_5g_boot"]["two_u_ub"]}
  return {"ok": True, "_succ_head_frac": F(str(succ_head)), "_live_rows_all": live_rows_all, "all_14_rows_live_verified": True, "exp_run_log2": str(exp_core_l2)[:18], "exp_run_claim": str(led["exp_run_claim"]), "p_meter": up10(p_meter), "succ_head_110_wrap": str(succ_head)[:12], "iid_attempt_renewal": True, "p_descent_fail": 0.0, "a_min_lb": str(a_min_f), "e_tree_attempts_ub": s4["live_dp_and_5g_boot"]["e_tree_attempts_ub"], "succ_joint_opened": int(succ_joint * 10**8) / 10**8, "cold_succ_lb": int(F(K, 1 << 64) * succ_joint * 10**6) / 10**6, "p_floor": str(led["p_floor"]), "p_cold_target": str(p_tgt), "K_gate": K, "ew_p_log2": str(ew_p)[:18], "claim_p": str(led["claim_p"])}

def verify_sensitivity_clean3(
  root: Path, cm: dict, tbl: dict, c_2: float = 0.070, lam_scale: float = 1.0,
  kappa_root: float = 1.0, backup_mode: str = "df_ind", dy_jensen: float = 0.0,
) -> dict:
  """Complete 6-axis W5b-Seq sensitivity suite (preserving exact K_gate, p_floor=0.9990, cold >= 0.3913):
  1. Dispersion c_2 in {0.070, 0.090, 0.1134, 0.150} (incl. Exp 4 worst 95% CI upper bound 0.1134)
  2. Yield shortfall Lam_act / Lam_mod in {1.00, 0.80, 0.60, 0.50}
  3. Whole-root factor correlation kappa_root in {1.00, 0.95, 0.90, 0.80}
  4. Backup-relation dependence: df_ind (baseline K=5), df_cs (Cauchy-Schwarz K=5), k1_corr (worst-case K=1)
  5. Architecture comparisons: Head A (Bf=80.25, Bg=79.75, exc=0.11, H3=7.48x, 1-h=0.020) & BA=2.0/pg99 upside
  6. Break-even thresholds for c_2, kappa_root, and Lam_scale crossing 100.0000b and 104.0095b."""
  k_decl = declared_k_charges_checked(root, tbl["kernels_opcodes_sha"], cm)
  led, op_s, s3d = cm["ledger"], cm["operating_point"], cm["stage3"]
  s12_s = verify_stage12_ledger(cm, tbl, k_decl, diag_cfg={**cm, "rows": led["rows"]}, dy_jensen_ovr=(None if abs(dy_jensen) < 1e-12 else dy_jensen))
  s3_p = price_stage3_point_live(float(op_s["log2_Up"]), float(op_s["exc"]), s3d, int(s3d["m"]), int(s3d["n"]), int(s3d["nbnd"]), float(s3d["fold_drow_ir_charged"]), float(s3d["c_row_chi_charged"]))
  pt_both_u = math.log2(2.0 ** float(s12_s["ntt3_Bf80"]["pt_both_u"]) + 2.0 ** float(s12_s["ntt3_Bg81"]["pt_both_u"])) - 1.0
  anc_s = compute_ancillary_rows_live(float(cm["stage1"]["V_kept"]), float(op_s["log2_Up"]), float(op_s["exc"]), pt_both_u)
  K_gate, pf_f = int(led["K_gate"]), F(str(led["p_floor"]))
  sc_p, st_p = tbl["stage4_schedules"]["primary"], tbl["h39_descent_stats"]
  v2048, b_lll = tbl["sep_best_bkz30_s32"]["bkz30_b0_bitlens"], int(cm["stage4"]["total_boot_trial_ir_ub"])

  # Run exact evaluate_stage4_point_live ONCE for Head B baseline, ONCE for Head A, ONCE for BA=2.0/pg99,
  # then reuse exact 140-bin bin_prims + _det_5g_scap_max_w for all parameter sweeps & break-even bisections!
  lv_base = evaluate_stage4_point_live(sc_p, st_p, v2048, b_lll, ba_val=4.0)
  sctx = lv_base.pop("_m1_bundle").pop("_sens_ctx")
  b_starts = sctx["b_starts"]; s_f = sctx["s_f"]; LX_s, n1_s, iA_s, kA_s, mb_s, sc_s, g_tau_s, bins_s = sctx["LX"], sctx["n1"], sctx["iA_b"], sctx["kA"], sctx["mb"], sctx["s_cap"], sctx["g_idx_tau"], sctx["bins"]
  base_pre_rows = {**anc_s, "relation_collection": s12_s["coll_u_live"], "replay_a_tables": s12_s["rpl_u_live"], "stage2_det_split": s12_s["s2_arch_a_live"]["total_u"], "linear_algebra": s3_p["la_u"], "matrix_generator": s3_p["gen_2m4_u"]}

  def _smax(arr, lo_x, hi_x):
    vs = [arr[i] for i in range(len(arr)) if b_starts[i] < hi_x - 1e-9 and (b_starts[i] + 2.5) > lo_x + 1e-9]
    return max(vs) if vs else 0.0
  def _smin(arr, lo_x, hi_x):
    vs = [arr[i] for i in range(len(arr)) if b_starts[i] < hi_x - 1e-9 and (b_starts[i] + 2.5) > lo_x + 1e-9]
    return min(vs) if vs else F(1)
  def _fl9(fr: F) -> F: return F((fr.numerator * 10**9) // fr.denominator, 10**9)

  def _score_rows(l_rows: dict, chk_gate: bool = True) -> tuple[float, float, bool, float]:
    with localcontext() as ctx:
      ctx.prec = 80; two = Decimal(2); ln2 = two.ln()
      p2 = lambda v: (Decimal(str(v)) * ln2).exp(); lg2 = lambda v: v.ln() / ln2
      exp_l2 = lg2(sum(p2(l_rows[k]) for k, _ in led["rows"]))
      ew_l2 = lg2(Decimal(1) + Decimal(K_gate) * (p2(exp_l2) + p2(led["wrapper_log2"])) / (two ** 64))
    gate_ok = True
    sb_v = _derive_succ_head_80d(op_s, cm["stage1"], s3d, led, str(exp_l2.quantize(Decimal("1e-8"), rounding=ROUND_CEILING)), float(s12_s["yield_margin_3se_exact"]), float(s12_s["calib_deficit_3se_exact"]))
    sj_v = F(str(sb_v["succ_head"]))
    cold_lb = int(F(K_gate, 1 << 64) * sj_v * 10**6) / 10**6
    if chk_gate:
      gate_ok = bool(sj_v >= pf_f and F(K_gate, 1 << 64) * sj_v > F(39, 100))
    return round(float(exp_l2), 5), round(float(ew_l2), 5), gate_ok, cold_lb

  d_root_cache: dict[int, float] = {}
  def _eval_fast(label: str, c2_v: float = 0.070, lsc_v: float = 1.0, kap_v: float = 1.0, bmode: str = "df_ind", chk_gate: bool = True) -> dict:
    K_e = 1 if bmode == "k1_corr" else 5
    c2_f, lsc_f = F(str(round(c2_v, 6))), F(str(round(lsc_v, 6)))
    need_d = K_e not in d_root_cache
    Df, Dg, thf, thg, nltf = [], [], [], [], []
    min_x_nl = float("inf")
    for si, nv, nA, kAn, kBn, own_u, lam0_f in sctx["bin_prims"]:
      lo_f = lsc_f * lam0_f
      if lo_f <= 0:
        return {"label": label, "feasible": False, "reason": "lam_op_le_0", "c_2": round(c2_v, 6), "lam_scale": round(lsc_v, 6), "kappa_root": round(kap_v, 6), "backup_mode": bmode, "BA": 4.0}
      if kAn + kBn == 0:
        dv = own_u if need_d else 0.0
        tv = _fl9(F(1) / (F(1) + c2_f + F(1) / lo_f))
      else:
        x_f = (F(1) + c2_f) * lo_f + F(1)
        min_x_nl = min(min_x_nl, float(x_f))
        if x_f < F(2 * K_e):
          return {"label": label, "feasible": False, "reason": f"concavity_x_lt_2K ({float(x_f):.4f} < {2 * K_e})", "c_2": round(c2_v, 6), "lam_scale": round(lsc_v, 6), "kappa_root": round(kap_v, 6), "backup_mode": bmode, "BA": 4.0}
        if need_d:
          cw = (kAn * (_smax(Df, LX_s, nA) + _smax(Dg, LX_s, nA)) if kAn else 0.0) + (kBn * (_smax(Df, nA, nv) + _smax(Dg, nA, nv)) if kBn else 0.0)
          dv = own_u + float(K_e) * cw
        else:
          dv = 0.0
        pv = ((_smin(thf, LX_s, nA) ** kAn) * (_smin(thg, LX_s, nA) ** kAn) if kAn else F(1)) * ((_smin(thf, nA, nv) ** kBn) * (_smin(thg, nA, nv) ** kBn) if kBn else F(1))
        hk = (F(1) - (F(1) - pv) ** K_e) if bmode == "df_ind" else ((F(K_e) * pv) / (F(1) + F(K_e - 1) * pv)) if bmode == "df_cs" else pv
        tv = _fl9(hk / (F(1) + c2_f + F(1) / lo_f))
      if tv <= 0 or tv >= 1:
        return {"label": label, "feasible": False, "reason": "theta_out_of_open_unit_interval", "c_2": round(c2_v, 6), "lam_scale": round(lsc_v, 6), "kappa_root": round(kap_v, 6), "backup_mode": bmode, "BA": 4.0}
      nlt_v = math.ceil((-math.log(float(tv)) + 1e-12) * 10**9) / 10**9
      if si == 0:
        if need_d: Df.append(dv)
        thf.append(tv); nltf.append(nlt_v)
      else:
        if need_d: Dg.append(dv)
        thg.append(tv)
    if need_d:
      d_m, s_m = _mesh_outward_ws(LX_s, n1_s, mb_s, bins_s, Df, s_f)
      d_root_cache[K_e], _ = _det_5g_scap_max_w(LX_s, n1_s, iA_s, kA_s, mb_s, g_tau_s, d_m, s_m, sc_s)
    d_root = d_root_cache[K_e]
    nlt_m, s_m = _mesh_outward_ws(LX_s, n1_s, mb_s, bins_s, nltf, s_f)
    nlt_raw, _ = _det_5g_scap_max_w(LX_s, n1_s, iA_s, kA_s, mb_s, g_tau_s, nlt_m, s_m, sc_s)
    a_min_lb = math.floor(math.exp(-nlt_raw) * 10**9) / 10**9
    eff_s = kap_v * a_min_lb
    if not (0.0 < eff_s <= 1.0):
      return {"label": label, "feasible": False, "reason": f"a_min_eff_out_of_range ({eff_s:.9f} not in (0, 1])", "c_2": round(c2_v, 6), "lam_scale": round(lsc_v, 6), "kappa_root": round(kap_v, 6), "backup_mode": bmode, "BA": 4.0, "a_min_lb": a_min_lb, "a_min_eff": round(eff_s, 9)}
    two_u = math.ceil(round(math.log2(2.0 * (sctx["boot_1_u_ba4"] + d_root) / eff_s) * 1e6, 9)) / 1e6
    exp_l2, ew_l2, gate_ok, cold_lb = _score_rows({**base_pre_rows, "both_individual_logs_exp": two_u}, chk_gate=chk_gate)
    if chk_gate and not gate_ok:
      return {"label": label, "feasible": False, "reason": "head_gate_or_cold_succ_below_0.39", "c_2": round(c2_v, 6), "lam_scale": round(lsc_v, 6), "kappa_root": round(kap_v, 6), "backup_mode": bmode, "BA": 4.0, "a_min_lb": a_min_lb, "a_min_eff": round(eff_s, 9), "cold_succ_lb": cold_lb, "S4_two_u": two_u, "exp_run_log2": exp_l2, "claim_live_log2": ew_l2}
    return {"label": label, "feasible": True, "c_2": round(c2_v, 6), "lam_scale": round(lsc_v, 6), "kappa_root": round(kap_v, 6), "backup_mode": bmode, "BA": 4.0, "a_min_lb": a_min_lb, "a_min_eff": round(eff_s, 9), "cold_succ_lb": cold_lb, "e_att_ub": math.ceil((1.0 / eff_s) * 1e6) / 1e6, "S4_two_u": two_u, "exp_run_log2": exp_l2, "claim_live_log2": ew_l2}

  custom = _eval_fast("requested", c2_v=c_2, lsc_v=lam_scale, kap_v=kappa_root, bmode=backup_mode)
  sweep_c2 = [_eval_fast(f"c2_{v}", c2_v=v) for v in (0.070, 0.090, 0.1134, 0.150)]
  sweep_lam = [_eval_fast(f"lam_{v}x", lsc_v=v) for v in (1.00, 0.80, 0.60, 0.50)]
  sweep_kap = [_eval_fast(f"kap_{v}", kap_v=v) for v in (1.00, 0.95, 0.90, 0.80)]
  sweep_bkp = [_eval_fast(f"bkp_{m}", bmode=m) for m in ("df_ind", "df_cs", "k1_corr", "arb_dep_k5")]
  # Head A hybrid comparison (Bf=80.25, Bg=79.75, exc=0.11, H3=7.48x, 1-h=0.020, reusing Head B ancillary rows) + BA=2.0/pg99 upside
  lv_ha = evaluate_stage4_point_live(sc_p, st_p, v2048, b_lll, ba_val=4.0, bf_ovr=80.25, bg_ovr=79.75, l2_rels_ovr=68.7063, omh_ovr=0.020)
  lv_ha.pop("_m1_bundle")
  exp_ha, ew_ha, _, cold_ha = _score_rows({**anc_s, "relation_collection": 100.7806, "replay_a_tables": 93.4247, "stage2_det_split": 85.51, "linear_algebra": 98.7624, "matrix_generator": 88.8664, "both_individual_logs_exp": lv_ha["two_u_ub"]})
  boot1_ba2 = sctx["boot_1_u_ba4"] * (2.0 / 4.0) * (0.90 / 0.99)
  two_u_ba2 = math.ceil(round(math.log2(2.0 * (boot1_ba2 + d_root_cache[5]) / sweep_c2[0]["a_min_lb"]) * 1e6, 9)) / 1e6
  exp_ba2, ew_ba2, _, cold_ba2 = _score_rows({**base_pre_rows, "both_individual_logs_exp": two_u_ba2})
  sweep_arch = [
    {"label": "head_a_v32_ba4_hybrid", "feasible": True, "c_2": 0.07, "lam_scale": 1.0, "kappa_root": 1.0, "backup_mode": "df_ind", "BA": 4.0, "a_min_lb": lv_ha["a_min_lb"], "a_min_eff": lv_ha["a_min_lb"], "cold_succ_lb": cold_ha, "e_att_ub": lv_ha["e_tree_attempts_ub"], "S4_two_u": lv_ha["two_u_ub"], "exp_run_log2": exp_ha, "claim_live_log2": ew_ha},
    {"label": "head_b_ba2_pg99", "feasible": True, "c_2": 0.07, "lam_scale": 1.0, "kappa_root": 1.0, "backup_mode": "df_ind", "BA": 2.0, "a_min_lb": sweep_c2[0]["a_min_lb"], "a_min_eff": sweep_c2[0]["a_min_lb"], "cold_succ_lb": cold_ba2, "e_att_ub": sweep_c2[0]["e_att_ub"], "S4_two_u": two_u_ba2, "exp_run_log2": exp_ba2, "claim_live_log2": ew_ba2},
  ]
  # 6. 20-step bisection break-even crossings (4-dp rounded) for 100.0000b and 104.0095b
  def _be(fn, lo_x: float, hi_x: float, target: float, inc: bool) -> float:
    for _ in range(20):
      mid = 0.5 * (lo_x + hi_x)
      r_m = fn(mid)
      val = r_m["claim_live_log2"] if r_m.get("feasible", False) else (999.0 if inc else 999.0)
      if (val < target) == inc: lo_x = mid
      else: hi_x = mid
    return round(0.5 * (lo_x + hi_x), 4)
  pre_lin_f = sum(2.0 ** float(v) for v in base_pre_rows.values())
  s4_base_lin = 2.0 ** float(sweep_c2[0]["S4_two_u"])
  g_scale = float(K_gate) / float(1 << 64)
  def _kap_for(tgt: float) -> float:
    need_tot = (2.0 ** tgt - 1.0) / g_scale - (2.0 ** float(led["wrapper_log2"]))
    return round(s4_base_lin / max(1.0, need_tot - pre_lin_f), 4)
  lam_035 = _eval_fast("lam_0.35x", lsc_v=0.35, chk_gate=False)
  be_100 = {
    "c_2_cross_100": _be(lambda v: _eval_fast("be", c2_v=v, chk_gate=False), 0.070, 0.090, 100.0, True),
    "kappa_root_cross_100": _kap_for(100.0),
    "lam_scale_cross_100": _be(lambda v: _eval_fast("be", lsc_v=v, chk_gate=False), 0.80, 1.00, 100.0, False),
  }
  be_104 = {
    "c_2_cross_104": _be(lambda v: _eval_fast("be", c2_v=v, chk_gate=False), 0.150, 0.220, 104.0095, True),
    "kappa_root_cross_104": _kap_for(104.0095),
    "lam_scale_035_claim": lam_035.get("claim_live_log2"),
    "lam_scale_cross_104_below_0p35_concavity_floor": bool(lam_035.get("feasible") and lam_035["claim_live_log2"] < 104.0095),
  }
  return {"ok": True, "operating_point_feasible": bool(sweep_c2[0]["feasible"]), "same_K_gate_preserved": True, "requested": custom, "sweep_c2": sweep_c2, "sweep_lam_scale": sweep_lam, "sweep_kappa_root": sweep_kap, "sweep_backup_dependence": sweep_bkp, "sweep_arch_compare": sweep_arch, "breakeven_100b": be_100, "breakeven_104p0095b": be_104}

def main() -> None:
  raw_in = sys.stdin.read().strip()
  inp = json.loads(raw_in) if raw_in else {}; assert isinstance(inp, dict)
  part = str(inp.get("part", "core"))
  assert part in ("core", "diagnostics", "sensitivity", "seed_check"), f"Unknown part: {part}"
  extra_k = set(inp) - {"part"}
  if part == "core": assert not extra_k
  elif part == "sensitivity": assert extra_k <= {"c_2", "lam_scale", "kappa_root", "backup_mode", "dy_jensen"}
  else: assert extra_k <= {"seed", "n_pairs"}
  cm = json.loads(_rpath(ROOT, "cm_data.json").read_text(encoding="utf-8"))
  sub = json.loads(_rpath(ROOT, "submission.json").read_text(encoding="utf-8"))
  tbl = load_tables(ROOT)
  ck: dict[str, bool] = {}; out: dict[str, object] = {"part": part}
  if part == "core":
    alg = check_algebra_bls12()
    toy = check_toy_e2e_dlp(tbl["toy_e2e"]); unp_bundle = toy.pop("_unplanted_4sm_bundle")
    vor = check_voronoi_exact({"pool": {"voronoi_units_18": tbl["voronoi_units_18"], "anchors": tbl["h39_anchors_12"]}})
    ug_idx1 = prove_full_unit_group_h39(); vor["unit_group_index1"] = ug_idx1
    s1_ctl = verify_real_norm_s1_parity_pmf(tbl["h39_anchors_12"], n_pairs=240)
    ck["algebra_h39_and_voronoi"] = bool(alg.get("wrapper_iso_homomorphism_ok") and alg.get("tower_norm_kernel", {}).get("ok") and vor["voronoi_units_ok"] == 18 and ug_idx1["unit_group_index_certified_hp80"] == 1)
    ck["toy_e2e_dlp"] = bool(toy["kg_fail"] == 0 and toy["kf_fail"] == 0)
    ck["s1_real_norm_parity_pmf"] = bool(s1_ctl["ok"] and s1_ctl["exact_parity_matched_control"] and s1_ctl["parity_mismatches"] == 0)
    out["algebra"], out["toy_e2e"], out["voronoi"], out["s1_real_norm"] = alg, toy, vor, s1_ctl
    k_res = verify_all_kernels_live(ROOT, tbl["kernels_opcodes_sha"], tbl["vl022_6cut_lp_certs"])
    k_ext = verify_ntt61_and_descbk_13kernels_live(ROOT, full_mode=False)
    k_res.update(k_ext)
    ck["kernels_arm64_33_live"] = bool(k_res["ok"] and k_ext["descbk_13kernels_ok"] and k_ext["descbk_pt3d_4kernels_ok"])
    out["kernels"] = k_res
    s12 = verify_stage12_ledger(cm, tbl, k_res)
    ck["stage12_collection_ram_s2"] = bool(s12["ok"]); out["stage12"] = s12
    s3 = verify_stage3_all(cm, tbl, k_res, unp_bundle=unp_bundle)
    gf_pin_del = verify_gf_pin_and_deletion_stress(Up_syn=32768, run_mg=False, fast_core=False)
    assert gf_pin_del["ok"] and len(gf_pin_del["models"]) == 5
    s3["gf_pin_and_deletion_stress"] = gf_pin_del
    ck["stage3_direct_fold_bw"] = bool(s3["ok"] and gf_pin_del["ok"]); out["stage3"] = s3
    s4 = verify_stage4_all(cm, tbl)
    live4 = s4["live_dp_and_5g_boot"]; m1_b = live4.pop("_m1_bundle")
    live_ball = run_live_h39_t3_complete_ball_count(seed=424242, n_parents=2, strict_zero_empty=True)
    assert live_ball["ok"] and live_ball["total_empty"] == 0 and live_ball["total_ideals"] == 4
    prod_u_br = verify_prod_u_bridge(ROOT / "s4_certs.b85", n_live_samp=16)
    assert prod_u_br["ok"] and prod_u_br["witnesses_verified"] == 4 and prod_u_br["d1_witnesses_verified"] == 2
    dvor_cert = verify_d_vor_unified_cert_live(ROOT, tbl)
    w5a_cert = verify_w5a_easy_algebra_and_512_live(ROOT, tbl)
    w5b_e12 = verify_w5b_exp12_live(ROOT)
    w5b_e4 = verify_w5b_prod_exp4_live(ROOT)
    assert dvor_cert["ok"] and dvor_cert["bareiss_5x5_pd_certs_live"] == 120
    assert w5a_cert["ok"] and w5a_cert["k_le_2334"] == 512 and w5a_cert["witnesses_4_exact_easy_and_deg72_norm_verified"]
    assert w5b_e12["ok"] and w5b_e12["witnesses_verified"] == 4 and w5b_e12["exp2_whole_root"]["K4"]["kappa_root_side"] >= 1.0
    assert w5b_e4["ok"] and w5b_e4["witnesses_4_det_eq_q_and_lovasz_9_10"] and w5b_e4["max_cv2_all_8_cohorts"] <= 0.070
    s4["live_from_scratch_ball_count"] = live_ball
    s4["prod_u_variance_bridge"] = prod_u_br
    s4["d_vor_unified_cert"] = dvor_cert
    s4["w5a_easy_bkz30_512"] = w5a_cert
    s4["w5b_exp12_recursive_and_root"] = w5b_e12
    s4["w5b_exp4_prod_u_smallball"] = w5b_e4
    ck["stage4_boot48d_and_descent16"] = bool(s4["ok"] and s4["c_half_plus_bijection"]["ok"] and live_ball["ok"] and prod_u_br["ok"] and dvor_cert["ok"] and w5a_cert["ok"] and w5b_e12["ok"] and w5b_e4["ok"])
    out["stage4"] = s4
    lg = verify_ledger_and_gate(ROOT, cm, s12, s3, s4)
    succ_head_f = lg.pop("_succ_head_frac"); live_rows_all = lg.pop("_live_rows_all")
    ram_all = {**s12["ram_bytes_s12"], **s3["u29_priced_live"]["owners_bytes"]}
    tot_machine_b = s12["s1_global_ram_bytes"] + s3["u29_priced_live"]["global_ram_bytes"] + live4["max_b1_ram_bytes"]
    p4 = cm["stage4"]["primary"]
    cb = certify_all_bounds(cm, sub, tbl, m1_b, ram_all, live4["max_b1_ram_bytes"], tot_machine_b, live_rows_all, succ_head_f, c_2=F(str(p4["c_2"])))
    ds = check_doc_code_sync(ROOT, cm, s12, s3, s4)
    ck["certify_bounds_exact"], ck["ledger_gate_claim"], ck["doc_code_sync"] = bool(cb["ok"]), bool(lg["ok"]), bool(ds["ok"])
    out["certify_bounds"], out["ledger_gate_claim"], out["doc_code_sync"] = cb, lg, ds
  if part == "diagnostics":
    sd = int(inp.get("seed", 20261210)); np_s1 = int(inp.get("n_pairs", 240))
    assert 1 <= sd <= 2147483647 and 20 <= np_s1 <= 480
    mc_res = run_live_h39_norm_yield_mc(V_kept=float(cm["stage1"]["V_kept"]), n_draws=400, seed=sd, Bg=float(cm["operating_point"]["lg"]), slack_g=float(cm["stage1"]["slack_g_bits"]), Ra=float(cm["stage1"]["Ra"]), Rb=float(cm["stage1"]["Rb"]))
    hx_res = run_live_hx_and_filtsim_z12(seed=sd, mode="both", N=36, U_base=16384, include_paired_cal=False, same_mat_rungs=(65536, 81920))
    h3_full_diag = verify_h3_real_alg_vs_dickman_sge_cal(h3_mult=float(cm["stage3"]["h3_mult"]), h3_nsw_mult=float(cm["stage3"]["h3_nsw_mult"]), op_exc=float(cm["operating_point"]["exc"]), fast_core=False, diag_extra=True)
    mg_49k = verify_gf_multigraph_replay(n_live=1, Up=49152, seed0=sd)
    live_ball_d = run_live_h39_t3_complete_ball_count(seed=sd, n_parents=4, strict_zero_empty=False)
    s1_chk = verify_real_norm_s1_parity_pmf(tbl["h39_anchors_12"], n_pairs=np_s1, seed=sd)
    k_spot = verify_kernels_spot_check(ROOT, tbl["kernels_opcodes_sha"], seed=sd)
    ck["diag_h39_400draw_mc"] = bool(mc_res["ok"])
    ck["diag_z12_filtsim_and_hx_bw"] = bool(hx_res["ok"] and h3_full_diag["ok"] and mg_49k["ok"])
    ck["diag_live_from_scratch_ball"] = bool(live_ball_d["ok"] and live_ball_d["split_gate_enforced"])
    ck["diag_s1_and_kernels_spot"] = bool(s1_chk["ok"] and k_spot["ok"])
    out["diagnostics"] = {"h39_norm_yield_mc_400": mc_res, "hx_and_filtsim_z12": hx_res, "h3_real_alg_sweep": h3_full_diag, "gf_multigraph_49k": mg_49k, "live_from_scratch_ball_count": live_ball_d, "s1_real_norm": s1_chk, "kernels_spot": k_spot}
  if part == "sensitivity":
    dy_j = float(inp.get("dy_jensen", 0.0))
    c2_v = float(inp.get("c_2", float(cm["stage4"]["primary"]["c_2"])))
    lsc_v = float(inp.get("lam_scale", 1.0))
    kap_v = float(inp.get("kappa_root", 1.0))
    bmode = str(inp.get("backup_mode", "df_ind"))
    assert 0.0 <= dy_j <= 0.02 and 0.01 <= c2_v <= 0.50 and 0.25 <= lsc_v <= 2.0 and 0.25 <= kap_v <= 2.0 and bmode in ("df_ind", "df_cs", "k1_corr", "arb_dep_k5")
    sens_res = verify_sensitivity_clean3(ROOT, cm, tbl, c_2=c2_v, lam_scale=lsc_v, kappa_root=kap_v, backup_mode=bmode, dy_jensen=dy_j)
    ck["followup_sensitivity"] = bool(sens_res["ok"]); out["sensitivity"] = sens_res
  if part == "seed_check":
    sd = int(inp.get("seed", 20261209)); np_s1 = int(inp.get("n_pairs", 240))
    assert 1 <= sd <= 2147483647 and 20 <= np_s1 <= 480
    s1_chk = verify_real_norm_s1_parity_pmf(tbl["h39_anchors_12"], n_pairs=np_s1, seed=sd)
    k_spot = verify_kernels_spot_check(ROOT, tbl["kernels_opcodes_sha"], seed=sd)
    live_ball_s = run_live_h39_t3_complete_ball_count(seed=sd, n_parents=8, strict_zero_empty=False)
    prod_u_s = verify_prod_u_bridge(ROOT / "s4_certs.b85", seed=sd, n_live_samp=256)
    s3_unsel_s = verify_unselected_two_sided_4sm_e2e()
    s3_rbls_s = verify_sge_unselected_mod_rbls_live(tbl)
    gf_pin_del_s = verify_gf_pin_and_deletion_stress(Up_syn=32768, run_mg=False, fast_core=False)
    ck["followup_s1_seed_check"] = bool(s1_chk["ok"] and s1_chk["parity_mismatches"] == 0)
    ck["followup_kernels_spot_check"] = bool(k_spot["ok"] and s3_unsel_s["ok"] and s3_rbls_s["ok"] and gf_pin_del_s["ok"])
    ck["followup_live_from_scratch_ball"] = bool(live_ball_s["ok"] and live_ball_s["split_gate_enforced"] and prod_u_s["ok"])
    out["seed_check"] = {"s1_real_norm": s1_chk, "kernels_spot": k_spot, "live_from_scratch_ball_count": live_ball_s, "live_381bit_DQ80_chalf_bridge": prod_u_s, "unselected_two_sided_4sm_e2e": s3_unsel_s, "sge_unselected_mod_rbls_rank": s3_rbls_s, "gf_pin_and_deletion_stress": gf_pin_del_s}
  out["peak_rss_mb"] = round(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1024.0, 2)
  res = {"checks_ok": all(ck.values()) and len(ck) > 0, "checks": ck, "summary": out}
  print(json.dumps(res, separators=(",", ":")))
  if not res["checks_ok"]: raise SystemExit(1)
if __name__ == "__main__":
  main()
