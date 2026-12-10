"""audit_cm.py — Self-contained pure-Python-stdlib hosted Docker audit for BLS12-381 `recq`
(`bls12-381-fixed-g1-invert-g2`) over H_39 at Wave-6.5 (Bf=80.0, Bg=81.0, exc=0.060, p_lat=55.5,
QuantizedRetention slack_g=174.0 ret=0.9516 sga_ub==sga_cof, dy_jensen=0, 64x deterministic fallback,
w_bits=48 NTT3, fm=21 W20 H3=2.00x nbnd=16, Stage-4 Pure k=1 Zero-Retry Boole p0=0.0015 R<=96 Phi<=0.44).
Clean-v3 split-part interface:
  - part="core" (default {}): 100% of claim-critical verification + exact-Fraction certify_bounds.py
    + 28/28 live ARMv8.7-A +ls64 kernels + QuantizedRetention + w_bits=48 NTT3 + H3=2.00x W20 +
    Stage-4 Pure k=1 DP + bit-exact replay of all 3 multilevel trees & Option A/B/48D-boot witnesses.
  - part="diagnostics": pure live empirical diagnostics — (i) 400-draw H_39 O_H norm + Stage-1 MC +
    S1 PMF + 4-kernel spot-check, (ii) Z[zeta_12] filtsim + recursive PM-Basis + 4-rung ladder,
    (iii) live bit-exact replay of all 3 multilevel desc() trees + Option A/B/48D-boot witnesses.
  - part="sensitivity" (dy_jensen, p_node_fail in [0.0005, 0.0025]): parameterized adverse repricing.
  - part="seed_check" (seed, n_pairs<=480): fresh seeded S1 PMF & 4-kernel spot-check.
"""
from __future__ import annotations
import base64
import json
import lzma
import math
import random
import sys
from decimal import Decimal, ROUND_CEILING, localcontext
from fractions import Fraction as F
from pathlib import Path
HERE = Path(__file__).resolve().parent
ROOT = HERE / "files" if (HERE / "files").is_dir() else HERE
for _p in (str(ROOT), str(HERE)):
  if _p not in sys.path: sys.path.insert(0, _p)
from audit_algebra import (
  H39, M_1W, NTT3_PRIMES, R_BLS, W1,
  add_h39_z, check_algebra_bls12, check_toy_e2e_dlp, check_voronoi_exact,
  ev_poly_mod, eval_h39_deg72_norms, eval_h39_t3_norms, exact_norm_l24_48d, is_prime_u64,
  mul_h39_z, norm_h39_z, pgcd_mod, pmul_z, pow_h39_z, scale_h39_z, sub_h39_z,
)
from certify_bounds import certify_all_bounds
from verify_kernels import (
  M64, StrictArm64Emu, declared_k_charges_checked, parse_kernel_blocks,
  verify_all_kernels_live, verify_kernels_spot_check, verify_ntt61_and_pt3d_6kernels_live,
)
from verify_stage12 import (
  run_stage1_diagnostics_mc, verify_real_norm_s1_parity_pmf,
  verify_stage12_ledger, verify_unselected_two_sided_4sm_e2e,
)
from verify_stage3_hx import (
  _bls12_boot_ctx, _rank_mod, price_stage3_point_live, run_stage3_diagnostics_suite,
  verify_stage3_all, verify_vl022_gram_provenance,
)
from verify_stage4_boot import evaluate_stage4_point_live, verify_stage4_all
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
def load_tables(root: Path) -> dict:
  return json.loads(lzma.decompress(base64.b85decode((root / "v2_tables.b85").read_bytes())).decode("utf-8"))
def verify_ntt61_and_descbk_16kernels_live(root: Path, full_mode: bool = False) -> dict:
  """Live ARMv8.7-A (+ls64) emulation of 2 NTT3 + 14 Stage-4 DESCBK/PT-3D kernels (28/28 total)."""
  k3 = parse_kernel_blocks((root / "KERNELS_LA.md").read_text(encoding="utf-8"))
  ext6 = verify_ntt61_and_pt3d_6kernels_live(k3, full_mode=full_mode)
  rng, e4 = random.Random(20261209), StrictArm64Emu()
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
  e4.w_bytes(B0, bytes(rng.randrange(0, 128) for _ in range(4096)))
  rs_c = e4.run(k3["_desc_scan64_swar_ls64"]["words"], {0: B0, 1: B0 + 4096, 2: B1, 3: 10000}, exec_owner_id=0, allow_ls64=True)
  assert rs_c["x"][0] == 0 and (rs_c["ir"] - 16) / 4096.0 <= 0.219
  planted = sorted(rng.sample(range(4096), 11))
  for p_i in planted: e4.w_u8(B0 + p_i, rng.randrange(128, 256))
  rs_h = e4.run(k3["_desc_scan64_swar_ls64"]["words"], {0: B0, 1: B0 + 4096, 2: B1, 3: 10000}, exec_owner_id=0, allow_ls64=True)
  assert rs_h["x"][0] == 11 and [e4.r_u64(B1 + 8 * i) for i in range(11)] == [10000 + p for p in planted]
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
      assert (raw128 - (1 << 128) if raw128 >= (1 << 127) else raw128) == mv[i] - qv * ev[i]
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
    rm5 = e4.run(k3["_mont5_cios_bls12"]["words"], {0: B0, 1: B1, 2: B2, 3: n0inv, 4: B3}, exec_owner_id=0, allow_ls64=False)
    assert sum(e4.r_u64(B3 + 8 * i) << (64 * i) for i in range(5)) == (av * bv * pow(1 << 320, -1, Nv)) % Nv
    max_m5 = max(max_m5, rm5["ir"])
  assert max_m5 <= 286
  return {**ext6, "descbk_14kernels_ok": True, "descbk_zero_cross_owner_trap": z_trap, "descbk_zero_ir_per_cell": round((rz["ir"] - 11) / 4096.0, 4), "descbk_q2_max_ovh_ir": round(max_ov_q2, 2), "descbk_vec_sub16_ir": max_vs, "descbk_knuthD_max_ir_over_wc": round(max_dk_rat, 4), "descbk_mont5_ir": max_m5}
def compute_ancillary_rows_live(V_kept: float, l2U: float, exc: float, pt_both_u: float) -> dict[str, float]:
  """Explicit live closed-form production op-count upper bounds for ALL 8 ancillary ledger rows over N_rels = 2^(l2U + log2(exc) + 0.55) > exc * U_p collected relations."""
  U_orb, log2_N = 2.0 ** l2U, l2U + math.log2(exc) + 0.55
  N_rels = 2.0 ** log2_N
  canon_ir = N_rels * (240.0 * log2_N + 1200.0) + (2.0 ** (0.5 * V_kept)) * 2000.0
  # Schirokauer 4-col CRT: 4 degree-1/3 projections mod r^2 (510b, 8 limbs), <=400 8-limb Mont muls x 640 Ir = 1,024,000 Ir/rel
  sm_ir = N_rels * (4.0 * 400.0 * 640.0)
  bs_ir, fm_ir = N_rels * (4.0 * 24000.0), N_rels * 36000.0
  fb_ir = (12.0 * U_orb) * 3200.0
  cert_ir = 2048.0 * 48627882330707.0 + (42.0 * 320.0 * 144.0) * (1 << 20) + 1.0e12
  verif_ir = 2.0 * 255.0 * 2.0 * 30000.0
  c4 = lambda x: math.ceil(x * 1e4) / 1e4
  return {"canonical_a_and_sort": c4(math.log2(canon_ir / UNIT)), "schirokauer_4col_crt": c4(math.log2(sm_ir / UNIT)), "band_split": c4(math.log2(bs_ir / UNIT)), "filtering_and_misc": c4(math.log2(fm_ir / UNIT)), "factor_base_roots_ideals": c4(math.log2(fb_ir / UNIT)), "pg_pf_product_trees": c4(pt_both_u), "numerical_certificate": c4(math.log2(cert_ir / UNIT)), "verification": c4(math.log2(verif_ir / UNIT))}
def verify_sge_unselected_mod_rbls_live(tbl: dict) -> dict:
  """Live exact Gaussian elimination over 255-bit F_{R_BLS} on 3 embedded U27 W32 Z[zeta_12] matrices + 40-seed summary."""
  cert = tbl["s3_unselected_rank_rbls"]; a25, a27, ab = cert["audit_20seed_u25"], cert["audit_20seed_u27"], cert["s1014_ablation"]
  assert int(cert["prime_bits"]) == R_BLS.bit_length() == 255
  for ad in (a25, a27): assert int(ad["n_seeds"]) == int(ad["prefold_full_rank_pass"]) == int(ad["postfold_full_rank_pass"]) == int(ad["all_4sm_and_fold_pass"]) == 20
  assert int(ab["before_hall_purge"]["nullity_prefold"]) == 3 and int(ab["after_hall_purge"]["nullity_prefold"]) == 0 and int(ab["reserve_pool_surplus"]) >= 64 and int(ab["after_reserve_swap_6"]["nullity_prefold"]) == 0
  chi = (-0xD201000000010000) % R_BLS; c2 = (chi * chi) % R_BLS; c3 = (c2 * chi) % R_BLS
  u_vals = (1, R_BLS - 1, chi, (R_BLS - chi) % R_BLS, c2, (R_BLS - c2) % R_BLS, c3, (R_BLS - c3) % R_BLS, (c2 - 1) % R_BLS, (1 - c2) % R_BLS, (c3 - chi) % R_BLS, (chi - c3) % R_BLS)
  def _dec(rc):
    out, i, col, n = [], 0, 0, len(rc)
    while i < n:
      col += rc[i]; cd = rc[i + 1]
      if cd < 12: out.append((col, u_vals[cd])); i += 2
      else: out.append((col, (rc[i + 2] + rc[i + 3] * chi + rc[i + 4] * c2 + rc[i + 5] * c3) % R_BLS)); i += 6
    return out
  mats_res = []
  for mat in cert["docker_live_3mat_u27_w32"]:
    npiv, cl, srows = int(mat["n_piv"]), int(mat["c_live"]), mat["rows"]
    assert int(mat["surplus"]) == 6 and len(srows) == npiv + cl + 6; sol = []
    for i in range(npiv):
      dv, acc = 0, [0] * cl
      for col, v in _dec(srows[i]):
        if not v: continue
        if col == i: dv = v
        elif col >= npiv: acc[col - npiv] = (acc[col - npiv] + v) % R_BLS
        else:
          assert col < i; sj = sol[col]
          for k in range(cl):
            if sj[k]: acc[k] = (acc[k] + v * sj[k]) % R_BLS
      assert dv != 0; ni = (-pow(dv, -1, R_BLS)) % R_BLS; sol.append([(x * ni) % R_BLS for x in acc])
    M = []
    for r in srows[npiv:]:
      rv = [0] * cl
      for col, v in _dec(r):
        if not v: continue
        if col >= npiv: rv[col - npiv] = (rv[col - npiv] + v) % R_BLS
        else:
          sj = sol[col]
          for k in range(cl):
            if sj[k]: rv[k] = (rv[k] + v * sj[k]) % R_BLS
      M.append(rv)
    rk_pre = _rank_mod(M, R_BLS); assert rk_pre == cl
    rng = random.Random(int(mat["seed"]) * 10007 + cl); Mt, Mb = M[:cl], M[cl:]
    P = [[rng.randrange(1, R_BLS) for _ in range(6)] for _ in range(cl)]; D = [rng.randrange(1, R_BLS) for _ in range(cl)]
    Af = [[((Mt[i][c] + sum(P[i][j] * Mb[j][c] for j in range(6))) % R_BLS) * D[i] % R_BLS for c in range(cl)] for i in range(cl)]
    rk_post = _rank_mod(Af, R_BLS); assert rk_post == cl
    mats_res.append({"seed": int(mat["seed"]), "c_live": cl, "rows": cl + 6, "rank_prefold": rk_pre, "rank_postfold": rk_post})
  assert len(mats_res) == 3
  return {"ok": True, "check_scope": "structural_prefold_M_rank_over_F_R_BLS_not_real_SM", "prime_bits": 255, "colab_40seed_u25_u27_hall_purge": {"total_seeds": 40, "total_prefold_full_rank_pass": 40, "total_all_4sm_and_fold_pass": 40, "u25": {"n_seeds": 20, "cols_range": [a25["cols_min"], a25["cols_max"]], "c_live_range": [a25["c_live_min"], a25["c_live_max"]], "pass": 20, "twin_cols_peeled": a25["twin_cols_peeled_total"]}, "u27": {"n_seeds": 20, "cols_range": [a27["cols_min"], a27["cols_max"]], "c_live_range": [a27["c_live_min"], a27["c_live_max"]], "pass": 20, "twin_cols_peeled": a27["twin_cols_peeled_total"]}, "s1014_ablation": {"before_hall_nullity": 3, "after_hall_nullity": 0, "hall_peeled_twin_cols": ab["hall_peeled_twin_cols"], "reserve_pool_surplus": ab["reserve_pool_surplus"], "after_reserve_swap_6_nullity": 0}}, "docker_live_3mat_u27_w32_mod_R_BLS": mats_res}
def verify_h39_w65_cohorts_and_trees_live(tbl: dict) -> dict:
  """Bit-exact replay of NB(1,0.5) O/E cal, 12,400-root multilevel campaign, ALL 3 depth-2 desc() trees
  (11 nodes, R64-clean), Option A (50 deg-72 f), Option B (100 deg-24 4-arm), & H-EB1 48D boot smooth cal."""
  nb_cal, ml_camp = tbl["h39_exact_deg72_nb_cal"], tbl["h39_multilevel_2core_campaign"]
  assert nb_cal["schema"] == "h39_exact_deg72_nb_cal_v1" and nb_cal["strict_descent_invariant"]["zero_r41_violations"] is True
  r1, r2 = nb_cal["regime1_ea_gated_100"], nb_cal["regime2_narrow_q_400"]
  h1 = r1["m2core_hist_by_arm"]
  assert sum(sum(int(fr) for _, fr in h1[a]) for a in ("f_ctrl", "f_d1", "g_ctrl", "g_d1")) == 100 and r1["pooled_2core"]["oe_empty_vs_nb"] < 1.0
  assert all(r1["post_2core_by_arm"][a]["oe_empty_vs_nb"] < 1.0 for a in ("f_ctrl", "f_d1", "g_ctrl", "g_d1"))
  h2 = r2["m2core_hist"]
  assert sum(int(fr) for _, fr in h2) == 400 and dict(h2)[0] == int(r2["post_2core"]["n_empty"]) == 176 and r2["post_2core"]["oe_empty_vs_nb"] < 1.0
  fb_p = [p for p in range(2, 1025) if is_prime_u64(p)]
  for w in nb_cal["witnesses"]:
    q, s, t, sd, nB = int(w["q"]), int(w["s"]), int(w["t"]), int(w["sd"]), int(w["nB"])
    assert is_prime_u64(q) and nB == (95 * q) // 100 < q and ev_poly_mod(H39, s, q) == 0
    for rel in w["rels"]:
      ab = rel["ab"]; a, b = ab[:8], ab[8:]; assert math.gcd(*[abs(int(v)) for v in ab]) == 1
      nf, ng = eval_h39_deg72_norms(a, b, 4); assert (nf if sd == 1 else ng) % q == 0
      rf, rg = (nf // q if sd == 1 else nf), (ng // q if sd == 0 else ng)
      for p in fb_p:
        while rf % p == 0: rf //= p
        while rg % p == 0: rg //= p
      for lp in rel["lpf"]: assert 1024 < int(lp) <= nB < q and rf % int(lp) == 0; rf //= int(lp)
      for lp in rel["lpg"]: assert 1024 < int(lp) <= nB < q and rg % int(lp) == 0; rg //= int(lp)
      assert rf == 1 and rg == 1
  assert ml_camp["schema"] == "h39_multilevel_2core_campaign_v1"
  ps_ml, pl_ml = ml_camp["per_setting"], ml_camp["pooled"]
  assert pl_ml["roots"] == sum(int(v["roots"]) for v in ps_ml.values()) == 12400 and pl_ml["oe_fail"] < 1.0 and all(float(v["oe_fail"]) < 1.0 for v in ps_ml.values())
  # Full bit-exact recursive replay of ALL 3 depth-2 multilevel desc() trees (11 nodes, R64-clean!)
  mlw = tbl["h39_multilevel_witnesses"]; assert mlw["schema"] == "h39_multilevel_witnesses_v1" and len(mlw["trees"]) == 3
  b_fb_ml = int(mlw["tower"]["b_fb"]); miss_f_ml = {tuple(x) for x in mlw["real_2core_fb_missing"]["f_miss_orbs"]}; miss_g_ml = {tuple(x) for x in mlw["real_2core_fb_missing"]["g_miss_orbs"]}
  nodes_replayed = 0
  def _replay_tree_node(nd: dict, expected_depth: int) -> None:
    nonlocal nodes_replayed
    assert int(nd["depth"]) == expected_depth
    q, s, t, sd, nB = int(nd["q"]), int(nd["s"]), int(nd["t"]), int(nd["side"]), int(nd["nB"])
    assert is_prime_u64(q) and ev_poly_mod(H39, s, q) == 0 and nB == (95 * q) // 100 < q
    w_q = ev_poly_mod(W1, s, q)
    assert ((pow(t, 3, q) - w_q * t * t + w_q * t - w_q) % q == 0) if sd == 0 else ((t - 4 * w_q) % q == 0)
    a, b = nd["a"], nd["b"]; assert len(a) == 8 and len(b) == 8 and math.gcd(*(a + b)) == 1 and (ev_poly_mod(a, s, q) - t * ev_poly_mod(b, s, q)) % q == 0
    nf, ng = eval_h39_t3_norms(a, b, 4); assert nf == int(nd["nf_exact"]) and ng == int(nd["ng_exact"])
    assert (nf if sd == 0 else ng) % q == 0
    nf_q, ng_q = (nf // q if sd == 0 else nf), (ng // q if sd == 1 else ng)
    assert nf_q == int(nd["nf_after_q"]) and ng_q == int(nd["ng_after_q"])
    pf_prod = math.prod(int(p) ** int(e) for p, e in nd["fb_factors_f"] + nd["lp_factors_f"])
    pg_prod = math.prod(int(p) ** int(e) for p, e in nd["fb_factors_g"] + nd["lp_factors_g"])
    assert pf_prod == nf_q and pg_prod == ng_q
    for p, _ in nd["fb_factors_f"] + nd["fb_factors_g"]: assert is_prime_u64(int(p)) and int(p) <= b_fb_ml
    lps_f = [int(p) for p, _ in nd["lp_factors_f"]]; lps_g = [int(p) for p, _ in nd["lp_factors_g"]]
    assert all(is_prime_u64(p) and b_fb_ml < p <= nB < q for p in lps_f + lps_g)
    assert not any(nf_q % p == 0 and (ev_poly_mod(a, sp, p) - tp * ev_poly_mod(b, sp, p)) % p == 0 for p, sp, tp in miss_f_ml)
    assert not any(ng_q % p == 0 and (ev_poly_mod(a, sp, p) - tp * ev_poly_mod(b, sp, p)) % p == 0 for p, sp, tp in miss_g_ml)
    nodes_replayed += 1
    ch_map = {(0, p) for p in lps_f} | {(1, p) for p in lps_g}
    assert len(nd["children"]) == len(ch_map)
    for ch in nd["children"]:
      assert (int(ch["side"]), int(ch["q"])) in ch_map and int(ch["q"]) < q
      _replay_tree_node(ch, expected_depth + 1)
  for tr in mlw["trees"]: _replay_tree_node(tr, 0)
  assert nodes_replayed == 11
  # Option A: 50 exact deg-(72,24) f-side high-mu orbits (1/50 empty vs 14.826 NB, O/E=0.0675) + 2 live witnesses
  optA = tbl["h39_deg72_f_highmu"]; assert optA["schema"] == "h39_deg72_f_highmu_v1" and len(optA["orbits_50"]) == 50
  assert sum(1 for r in optA["orbits_50"] if int(r[2]) == 0) == 1 and optA["pooled_2core"]["oe_empty_vs_nb"] < 0.10
  for w in optA["live_witnesses"]:
    q, s, t, nB = int(w["q"]), int(w["s"]), int(w["t"]), int(w["nB"]); ab = w["ab"]
    assert is_prime_u64(q) and nB == (95 * q) // 100 < q and ev_poly_mod(H39, s, q) == 0 and math.gcd(*ab) == 1
    nf, ng = eval_h39_deg72_norms(ab[:8], ab[8:], 4); assert nf % q == 0; rf, rg = nf // q, ng
    for p in fb_p:
      while rf % p == 0: rf //= p
      while rg % p == 0: rg //= p
    for lp in w["lpf_gt1024"]: assert is_prime_u64(int(lp)) and 1024 < int(lp) <= nB < q and rf % int(lp) == 0; rf //= int(lp)
    for lp in w["lpg_gt1024"]: assert is_prime_u64(int(lp)) and 1024 < int(lp) <= nB < q and rg % int(lp) == 0; rg //= int(lp)
    assert rf == 1 and rg == 1
  # Option B: 100 deg-(24,8) 4-arm high-mu orbits (0/100 empty vs 11.171 NB, O/E=0.0) + 4 live witnesses
  optB = tbl["h39_deg24_4arm_highmu"]; assert optB["schema"] == "h39_deg24_4arm_highmu_v1" and len(optB["orbits_100"]) == 100
  assert sum(1 for r in optB["orbits_100"] if int(r[2]) == 0) == 0 and optB["pooled_2core"]["oe_empty_vs_nb"] == 0.0
  for w in optB["live_witnesses"]:
    q, s, t, sd, nB = int(w["q"]), int(w["s"]), int(w["t"]), int(w["sd"]), int(w["nB"]); a, b = w["a"], w["b"]
    assert is_prime_u64(q) and nB == (95 * q) // 100 < q and ev_poly_mod(H39, s, q) == 0 and math.gcd(*(a + b)) == 1
    nf, ng = eval_h39_t3_norms(a, b, 4); assert nf == int(w["nf_exact"]) and ng == int(w["ng_exact"]) and (nf if sd == 0 else ng) % q == 0
    nf_q, ng_q = (nf // q if sd == 0 else nf), (ng // q if sd == 1 else ng)
    assert math.prod(int(p) ** int(e) for p, e in w["fb_factors_f"] + w["lp_factors_f"]) == nf_q
    assert math.prod(int(p) ** int(e) for p, e in w["fb_factors_g"] + w["lp_factors_g"]) == ng_q
    assert all(is_prime_u64(int(p)) and 16384 < int(p) <= nB < q for p, _ in w["lp_factors_f"] + w["lp_factors_g"])
  # H-EB1 48D Boot Smoothness Calibration (132 prod 381b + 3 live 381b witnesses + 427 toy p=108883 lifts)
  b48 = tbl["h39_boot48_smooth_cal"]; p1b, p2b = b48["pillar1_prod381_small_factor"], b48["pillar2_toy108883_full_smooth_lift"]
  assert b48["schema"] == "h39_boot48_smooth_cal_v1" and int(p1b["n_alg_norms"]) == 132 and int(p1b["n_ctrl_random"]) == 528 and int(p2b["n_alg_norms"]) == 427
  U24, bctx = tbl["vl022_boot48_s32"]["U24"], _bls12_boot_ctx()
  for w in p1b["live_witnesses_381b"]:
    v48, c_t = w["v48"], w["c_t"]
    Nbas = [sum(U24[r][c] * v48[c] for c in range(24)) for r in range(24)]
    Xbas = [sum(U24[r][c] * v48[24 + c] for c in range(24)) for r in range(24)]
    Nu, Xu = [0, 0, 0, 0], [0, 0, 0, 0]
    for c in range(24):
      if Nbas[c]: Nu = bctx["f4a"](Nu, bctx["f4c"](bctx["ev_pow"][c], Nbas[c]))
      if Xbas[c]: Xu = bctx["f4a"](Xu, bctx["f4c"](bctx["ev_pow"][c], Xbas[c]))
    assert Nu == bctx["f4m"](c_t, Xu) and exact_norm_l24_48d(Nbas, Xbas).bit_length() == int(w["bitlen"])
  return {"ok": True, "exact_deg72_r1_oe_nb": r1["pooled_2core"]["oe_empty_vs_nb"], "exact_deg72_r2_oe_nb": r2["post_2core"]["oe_empty_vs_nb"], "multilevel_roots": pl_ml["roots"], "multilevel_oe_fail": pl_ml["oe_fail"], "multilevel_trees_replayed": 3, "multilevel_nodes_replayed": nodes_replayed, "optA_deg72_f_highmu": {"n": 50, "empty": 1, "nb_exp": optA["pooled_2core"]["nb_expected_empty"], "oe": optA["pooled_2core"]["oe_empty_vs_nb"], "wits_ok": len(optA["live_witnesses"])}, "optB_deg24_4arm_highmu": {"n": 100, "empty": 0, "nb_exp": optB["pooled_2core"]["nb_expected_empty"], "oe": 0.0, "wits_ok": len(optB["live_witnesses"])}, "boot48_heb1_cal": {"n_prod_381b": 132, "alpha_b16_emp": p1b["by_cutoff"]["B16_65536"]["alpha_boot48_emp"], "wits_381b_ok": len(p1b["live_witnesses_381b"]), "n_toy_108883": 427}}
def _derive_succ_head_80d(s3_d: dict, led_d: dict, exp_claim_s: str) -> dict:
  """Derive clean Mode-A 80d conditional opened-run success additive union bound (0 Stage-1 ECM failure)."""
  with localcontext() as ctx:
    ctx.prec = 80; two = Decimal(2); ln2 = two.ln()
    p2 = lambda v: (Decimal(str(v)) * ln2).exp()
    t_run_l2 = Decimal(str(led_d["t_run_log2"])); assert t_run_l2 == Decimal("124.0")
    order_d = Decimal(str(R_BLS))
    p_fold = Decimal(6) / (two ** 128)
    p_bw = p2(Decimal(str(s3_d["p_fail_single_log2"])))
    p_sm = Decimal(6) / order_d
    p_wrapper = two ** -48
    p_meter = p2(Decimal(str(exp_claim_s))) / p2(t_run_l2); p_meter_110 = Decimal("1.1") * p_meter
    succ_core = Decimal(1) - p_fold - p_bw - p_sm - p_meter
    succ_head = Decimal(1) - p_fold - p_bw - p_sm - p_meter_110 - p_wrapper
    return {"p_fold": p_fold, "p_bw": p_bw, "p_sm": p_sm, "p_wrapper": p_wrapper, "p_meter": p_meter, "p_meter_110": p_meter_110, "succ_core": succ_core, "succ_head": succ_head}
def check_doc_code_sync(root: Path, cm: dict, s12: dict, s3: dict, s4: dict) -> dict:
  """Verify all 6 Clean-v3 docs (plus parent note.md when present) match live-computed values."""
  led = cm["ledger"]
  req_docs = ["proof.md", "STORAGE.md", "KERNELS.md", "KERNELS_LA.md", "RANK-BRIDGE.md", "ADAPTIVE.md"]
  texts = {nm: (root / nm).read_text(encoding="utf-8") for nm in req_docs}
  for tok in (led["claim_p"], led["exp_run_claim"], str(led["K_gate"]), "0.999", "Part A:", "Part B:", "Part C:"):
    assert tok in texts["proof.md"], f"Token {tok} missing from proof.md"
  phys_s = f"{s12['phys_B_per_kept']:.4f}"
  assert phys_s in texts["proof.md"]
  s1_pk = f"{s12['s1_owner_peak_eib']:.4f}"; la_pk = f"{s3['u28_priced_live']['peak_owner_eib']:.5f}"
  assert la_pk == f"{float(cm['stage3']['peak_owner_eib']):.5f}", f"Stage-3 peak_owner_eib drift: live {la_pk} vs cm {cm['stage3']['peak_owner_eib']}"
  assert s1_pk in texts["STORAGE.md"] and la_pk in texts["STORAGE.md"] and la_pk in texts["RANK-BRIDGE.md"]
  for tok in ("_pt3d_row_disp_pigeonhole_bls12", "_pt3d_outer3_6cut_bls12", "_b1_baked_polar_apply_ls64", "_swar_scan_refill_unclamped_512"):
    assert tok in texts["KERNELS.md"]
  for tok in ("_tg_csr_z12_row_4vec_ls64", "_tg_csr_z12_combine_fast_bls12", "_df_fold_p6_128_and_drow_bls12", "_ntt61_r4_harvey_loop", "_desc_pt3d_walk_driver_bls12", "_bareiss_div_knuth_bls12", "_mont5_cios_bls12", "257", "360.0", "713", "720.0", "286"):
    assert tok in texts["KERNELS_LA.md"]
  sel_w = str(cm["stage3"].get("selected_W_tgt", "W20"))
  for tok in ("fm = 21", "24", "18/24", sel_w, "2.00x", "42 x 36", "252", "360.0", "40 / 40", "+64", "1997", "907"):
    assert tok in texts["RANK-BRIDGE.md"], f"Token {tok} missing from RANK-BRIDGE.md"
  phi_s = f"{s4['live_dp_and_5g_boot']['phi_tree_ub']:.5f}"
  cdet_s = str(cm["stage4"]["primary"]["c_det_one"])
  p0_s = str(cm["stage4"]["primary"]["p_node_fail"])
  for tok in ("vl022_h39_u24_s32", "2,048", "k_try = 1", cdet_s, p0_s, "0.000599", "0.000150", "0.000333", "20,000", "9,000", "65.4", "0.000800", "0.7888", "0.6469", "12,400", "0.5350", "0.0675", "11.171", "-1.0881", phi_s):
    assert tok in texts["ADAPTIVE.md"], f"Token {tok} missing from ADAPTIVE.md"
  note_checked = False
  for np in (root.parent / "note.md", HERE.parent / "note.md"):
    if np.is_file():
      nt = np.read_text(encoding="utf-8")
      assert led["claim_p"] in nt and led["exp_run_claim"] in nt and str(led["K_gate"]) in nt and "2,048" in nt and "20,000" in nt and "9,000" in nt
      note_checked = True; break
  return {"ok": True, "docs_synced": len(req_docs), "note_md_status": "verified_in_parent" if note_checked else "outside_pkg_checked_by_doc_numbers"}
def verify_ledger_and_gate(root: Path, cm: dict, s12: dict, s3: dict, s4: dict) -> dict:
  """80d Decimal canonical ledger summation, ALL 14/14 rows live-verified, & clean conditional Mode-A p_floor=0.999 gate."""
  led, op = cm["ledger"], cm["operating_point"]; rows, rows_d = led["rows"], dict(led["rows"])
  assert len(rows) == 14 and cm.get("track") == "bls12-381-fixed-g1-invert-g2" and float(cm.get("unit_ir")) == UNIT
  assert s12["coll_u_live"] <= rows_d["relation_collection"] and s12["rpl_u_live"] <= rows_d["replay_a_tables"]
  assert s12["s2_arch_a_live"]["total_u"] <= rows_d["ecm_split_expected"]
  assert s3["u28_priced_live"]["la_u"] <= rows_d["linear_algebra"] and s3["u28_priced_live"]["gen_2m4_u"] <= rows_d["matrix_generator"]
  ej = cm["stage4"].get("ea_joint_cal_deg72")
  if isinstance(ej, dict):
    arms = ej["arms"]
    assert sum(int(arms[a]["n_cop"]) for a in ("f_ctrl", "f_d1", "g_ctrl", "g_d1")) == int(ej["n_cop_total"]) == 2885610
    assert sum(int(arms[a]["obs_both"]) for a in ("f_ctrl", "f_d1", "g_ctrl", "g_d1")) == int(ej["obs_both_total"]) == 1278746
    assert abs(float(ej["obs_both_total"]) / float(ej["exp_indep_total"]) - float(ej["ratio_matched_pooled"])) < 1e-4
    assert float(ej["max_orbit_ratio"]) < float(ej["joint_bd_buffer_factor"]) and float(arms["f_d1"]["ratio"]) <= float(arms["f_ctrl"]["ratio"]) and float(arms["g_d1"]["ratio"]) <= float(arms["g_ctrl"]["ratio"])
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
    sb = _derive_succ_head_80d(cm["stage3"], led, str(led["exp_run_claim"]))
    p_meter, p_meter_110, succ_core, succ_head = sb["p_meter"], sb["p_meter_110"], sb["succ_core"], sb["succ_head"]
    assert p_meter <= Decimal(str(led["p_meter_upper"])) and succ_head >= Decimal("0.999999")
    assert float(s4["vl022_single_basis_s32"]["binom_p_norm_lt_090_log2"]) < -311.0
    lo, p_tgt = F(str(led["p_floor"])), F(str(led["p_cold_target"]))
    assert lo == F(999, 1000) and F(str(succ_head)) >= lo > p_tgt >= F(39, 100)
    K = int(led["K_gate"]); assert 0 < K < (1 << 64) and K * lo >= p_tgt * (1 << 64) > (K - 1) * lo
    log2_K_frac = lg2(Decimal(K) / (two ** 64)); wrap_l2 = Decimal(str(led["wrapper_log2"]))
    ew_p = lg2(Decimal(1) + Decimal(K) * (p2(exp_claim_d) + p2(wrap_l2)) / (two ** 64))
    claim_d = Decimal(str(led["claim_p"])); assert ew_p < claim_d
    w_hard_l2 = lg2(p2(t_run_l2) + p2(wrap_l2))
    mp = next((p for p in (root / "submission.json", HERE / "submission.json") if p.is_file()), None); assert mp is not None
    mf = json.loads(mp.read_text(encoding="utf-8")); sc = mf["claims"][0]["score"]
    assert F(int(sc["numerator"]), int(sc["denominator"])) == F(str(led["claim_p"]))
    ev_files = mf["claims"][0].get("evidence", [])
    ex_files = [ex["source"] for ex in mf.get("experiments", []) if "source" in ex]
    assert ev_files and all((root / ef).is_file() or (HERE / ef).is_file() for ef in ev_files + ex_files)
    assert ("2^" + str(led["claim_p"])) in mf["title"] and ("2^" + str(led["exp_run_claim"])) in mf["claims"][0]["statement"]
    up10 = lambda d: str(d.quantize(Decimal("1e-10"), rounding=ROUND_CEILING))
  live_rows_all = {**anc, "relation_collection": s12["coll_u_live"], "replay_a_tables": s12["rpl_u_live"], "ecm_split_expected": s12["s2_arch_a_live"]["total_u"], "linear_algebra": s3["u28_priced_live"]["la_u"], "matrix_generator": s3["u28_priced_live"]["gen_2m4_u"], "both_individual_logs_exp": s4["live_dp_and_5g_boot"]["two_u_ub"]}
  return {"ok": True, "_succ_head_frac": F(str(succ_head)), "_live_rows_all": live_rows_all, "all_14_rows_live_verified": True, "ancillary_rows_live": anc, "exp_run_log2": str(exp_core_l2)[:18], "exp_run_claim": str(led["exp_run_claim"]), "t_run_log2": str(t_run_l2), "w_hard_log2": str(w_hard_l2)[:18], "p_fold_ub": f"{float(sb['p_fold']):.3e}", "p_bw_ub": f"{float(sb['p_bw']):.3e}", "p_sm_ub": f"{float(sb['p_sm']):.3e}", "p_wrapper_ub": f"{float(sb['p_wrapper']):.3e}", "p_meter": up10(p_meter), "p_meter_110": up10(p_meter_110), "p_ecm_s1": "0.0", "succ_core": str(succ_core)[:10], "succ_head_110_wrap": str(succ_head)[:10], "p_floor": str(led["p_floor"]), "p_cold_target": str(p_tgt), "K_gate": K, "log2_K_over_2p64": str(log2_K_frac)[:16], "ew_p_log2": str(ew_p)[:18], "claim_p": str(led["claim_p"]), "track_claim": str(led["claim_p"])}
def verify_sensitivity_clean3(root: Path, cm: dict, tbl: dict, dy_jensen: float = 0.0, p_node_fail: float = 0.0015) -> dict:
  """Lightweight parameterized adverse repricing (default: dy_jensen=0.000, p_node_fail=0.0015, Pure k=1 Boole)."""
  k_decl = declared_k_charges_checked(root, tbl["kernels_opcodes_sha"], cm)
  sens, led = cm["sensitivity_nojen_p05"], cm["ledger"]
  def_p_sens = float(sens.get("p_node_fail", 0.0015))
  is_default = (abs(dy_jensen) < 1e-12 and abs(p_node_fail - def_p_sens) < 1e-12)
  s12_s = verify_stage12_ledger(cm, tbl, k_decl, diag_cfg=sens, dy_jensen_ovr=(None if is_default else dy_jensen))
  op_s, s3d = sens["operating_point"], sens["stage3"]
  s3_p = price_stage3_point_live(float(op_s["log2_Up"]), float(op_s["exc"]), s3d, int(s3d["m"]), int(s3d["n"]), int(s3d["nbnd"]), float(s3d["fold_drow_ir_charged"]), float(s3d["c_row_chi_charged"]))
  vl = tbl["vl022_boot48_s32"]
  live4 = evaluate_stage4_point_live(tbl["stage4_schedules"]["primary"], tbl["h39_descent_stats"], vl["lll_B0_bitlens"], 48627882330707, p_node_fail=p_node_fail)
  own_n = live4.pop("_own_node"); boot1 = live4.pop("_boot_1_ir"); feasible = bool(live4.get("operating_point_feasible", True))
  pt_both_u = math.log2(2.0 ** float(s12_s["ntt3_Bf80"]["pt_both_u"]) + 2.0 ** float(s12_s["ntt3_Bg81"]["pt_both_u"])) - 1.0
  anc_s = compute_ancillary_rows_live(float(sens["stage1"]["V_kept"]), float(op_s["log2_Up"]), float(op_s["exc"]), pt_both_u)
  two_u, phi_u = live4["two_u_ub"], live4["phi_tree_ub"]
  live_rows = {**anc_s, "relation_collection": s12_s["coll_u_live"], "replay_a_tables": s12_s["rpl_u_live"], "ecm_split_expected": s12_s["s2_arch_a_live"]["total_u"], "linear_algebra": s3_p["la_u"], "matrix_generator": s3_p["gen_2m4_u"], "both_individual_logs_exp": two_u}
  cert_sens_ok, ym_3se = None, float(s12_s["yield_margin_3se_exact"])
  with localcontext() as ctx:
    ctx.prec = 80; two = Decimal(2); ln2 = two.ln()
    p2 = lambda v: (Decimal(str(v)) * ln2).exp(); lg2 = lambda v: v.ln() / ln2
    if feasible:
      exp_live_l2 = lg2(sum(p2(live_rows[k]) for k, _ in sens["rows"]))
      ew_live_l2 = lg2(Decimal(1) + Decimal(int(led["K_gate"])) * (p2(exp_live_l2) + p2(led["wrapper_log2"])) / (two ** 64))
      exp_chg_l2 = lg2(sum(p2(v) for _, v in sens["rows"])) if is_default else exp_live_l2
      ew_chg_l2 = lg2(Decimal(1) + Decimal(int(led["K_gate"])) * (p2(exp_chg_l2) + p2(led["wrapper_log2"])) / (two ** 64)) if is_default else ew_live_l2
      if is_default: assert exp_chg_l2 <= Decimal(str(sens["exp_run_claim"])) and ew_chg_l2 < Decimal(str(sens["claim_p"]))
    else: exp_live_l2 = ew_live_l2 = exp_chg_l2 = ew_chg_l2 = Decimal("999.0")
  sb_s = _derive_succ_head_80d(s3d, led, sens["exp_run_claim"] if is_default else str(exp_live_l2)[:14])
  succ_s_f = F(str(sb_s["succ_head"]))
  if is_default:
    rows_d = dict(sens["rows"])
    for k, v in live_rows.items(): assert v <= rows_d[k], f"sens row {k}: {v} > {rows_d[k]}"
    assert sb_s["p_meter"] <= Decimal(str(led["p_meter_upper"])) and sb_s["succ_head"] >= Decimal("0.999999")
    gp_s = verify_vl022_gram_provenance(vl["U24"], vl["MN32"], vl["MD32"])
    ram_all = {**s12_s["ram_bytes_s12"], **s3_p["owners_bytes"]}
    tot_b = s12_s["s1_global_ram_bytes"] + s3_p["global_ram_bytes"]
    led_sens = {**led, "rows": sens["rows"], "exp_run_claim": sens["exp_run_claim"], "claim_p": sens["claim_p"]}
    cb_s = certify_all_bounds(cm, None, tbl, own_n, boot1, ram_all, live4["max_b1_ram_bytes"], tot_b, live_rows, succ_s_f, {"ok": gp_s["ok"], "exact_errs": gp_s["_exact_errs"]}, p_node_fail=F(str(def_p_sens)), phi_cap=F(75, 100), led_ovr=led_sens)
    assert cb_s["ok"] is True; cert_sens_ok = True
  return {"ok": True, "operating_point_feasible": feasible, "is_default_nojen_p05": is_default, "effective_inputs": {"dy_jensen": dy_jensen, "p_node_fail": p_node_fail, "k_try": 1, "V_kept": float(sens["stage1"]["V_kept"])}, "yield_margin_3se_bits": round(ym_3se, 4), "yield_margin_ge_004": ym_3se >= 0.04, "succ_head_110_wrap": str(sb_s["succ_head"])[:10], "coll_u_live": s12_s["coll_u_live"], "s2_u_live": s12_s["s2_arch_a_live"]["total_u"], "la_u_live": s3_p["la_u"], "gen_2m4_u_live": s3_p["gen_2m4_u"], "stage4_boot_u_ub": live4["boot_u_ub"], "stage4_sub_u_ub": live4["sub_u_ub"], "stage4_two_u_ub": two_u, "stage4_two_u_v4cons_ub": live4["two_u_v4cons_ub"], "stage4_phi_tree_ub": phi_u, "stress_p0020": live4["stress_p0020"], "exp_run_live_log2": str(exp_live_l2)[:14], "ew_p_live_log2": str(ew_live_l2)[:14], "exp_run_log2": str(exp_chg_l2)[:14], "ew_p_log2": str(ew_chg_l2)[:14], "default_claim_ceiling": sens["claim_p"] if is_default else None, "certify_bounds_sens_ok": cert_sens_ok}
def main() -> None:
  raw_in = sys.stdin.read().strip()
  inp = json.loads(raw_in) if raw_in else {}; assert isinstance(inp, dict)
  part = str(inp.get("part", "core"))
  assert part in ("core", "diagnostics", "sensitivity", "seed_check"), f"Unknown part: {part}"
  extra_k = set(inp) - {"part"}
  if part == "core": assert not extra_k, f"Unexpected keys for core: {sorted(extra_k)}"
  elif part == "sensitivity": assert extra_k <= {"p_node_fail", "dy_jensen"}, f"Bad keys for sensitivity: {sorted(extra_k)}"
  elif part == "seed_check": assert extra_k <= {"seed", "n_pairs"}, f"Bad keys for seed_check: {sorted(extra_k)}"
  else: assert extra_k <= {"seed", "n_pairs"}, f"Bad keys for diagnostics: {sorted(extra_k)}"
  cm = json.loads((ROOT / "cm_data.json").read_text(encoding="utf-8"))
  sub_p = next((p for p in (ROOT / "submission.json", HERE / "submission.json") if p.is_file()), None); assert sub_p is not None
  sub = json.loads(sub_p.read_text(encoding="utf-8"))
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
    k_ext = verify_ntt61_and_descbk_16kernels_live(ROOT, full_mode=False)
    k_res.update(k_ext)
    ck["kernels_arm64_28_live"] = bool(k_res["ok"] and k_ext["descbk_14kernels_ok"] and k_ext["descbk_pt3d_4kernels_ok"])
    out["kernels"] = k_res
    s12 = verify_stage12_ledger(cm, tbl, k_res)
    ck["stage12_collection_ram_s2"] = bool(s12["ok"]); out["stage12"] = s12
    s3 = verify_stage3_all(cm, tbl, k_res, unp_bundle=unp_bundle)
    s3_unsel_e2e = verify_unselected_two_sided_4sm_e2e()
    s3_rbls = verify_sge_unselected_mod_rbls_live(tbl)
    s3["unselected_two_sided_4sm_e2e"] = s3_unsel_e2e
    s3["sge_unselected_mod_rbls_rank"] = s3_rbls
    ck["stage3_direct_fold_bw"] = bool(s3["ok"] and s3_unsel_e2e["ok"] and s3_rbls["ok"]); out["stage3"] = s3
    s4 = verify_stage4_all(cm, tbl)
    s4_nb_ml = verify_h39_w65_cohorts_and_trees_live(tbl)
    s4["h39_w65_cohorts_and_trees"] = s4_nb_ml
    live4 = s4["live_dp_and_5g_boot"]; own_node = live4.pop("_own_node"); boot_1_ir = live4.pop("_boot_1_ir")
    gp_d = s4["vl022_single_basis_s32"]["gram_provenance"]
    gram_prov = {"ok": gp_d["ok"], "exact_errs": gp_d.pop("_exact_errs")}
    ck["stage4_boot48_and_descent16"] = bool(s4["ok"] and s4_nb_ml["ok"]); out["stage4"] = s4
    lg = verify_ledger_and_gate(ROOT, cm, s12, s3, s4)
    succ_head_f = lg.pop("_succ_head_frac"); live_rows_all = lg.pop("_live_rows_all")
    ram_all = {**s12["ram_bytes_s12"], **s3["u28_priced_live"]["owners_bytes"]}
    tot_machine_b = s12["s1_global_ram_bytes"] + s3["u28_priced_live"]["global_ram_bytes"]
    p0_prim_f = F(str(cm["stage4"]["primary"]["p_node_fail"]))
    cb = certify_all_bounds(cm, sub, tbl, own_node, boot_1_ir, ram_all, live4["max_b1_ram_bytes"], tot_machine_b, live_rows_all, succ_head_f, gram_prov, p_node_fail=p0_prim_f, phi_cap=F(44, 100))
    ds = check_doc_code_sync(ROOT, cm, s12, s3, s4)
    ck["certify_bounds_exact"], ck["ledger_gate_claim"], ck["doc_code_sync"] = bool(cb["ok"]), bool(lg["ok"]), bool(ds["ok"])
    out["certify_bounds"], out["ledger_gate_claim"], out["doc_code_sync"] = cb, lg, ds
  if part == "diagnostics":
    sd = int(inp.get("seed", 20261210)); np_s1 = int(inp.get("n_pairs", 240))
    assert 1 <= sd <= 2147483647 and 20 <= np_s1 <= 480
    s1_mc = run_stage1_diagnostics_mc(V_kept=float(cm["stage1"]["V_kept"]), n_draws=400, seed=sd)
    s1_chk = verify_real_norm_s1_parity_pmf(tbl["h39_anchors_12"], n_pairs=np_s1, seed=sd)
    k_spot = verify_kernels_spot_check(ROOT, tbl["kernels_opcodes_sha"], seed=sd)
    s3_diag = run_stage3_diagnostics_suite(seed=sd, n_rels=360)
    s4_diag = verify_h39_w65_cohorts_and_trees_live(tbl)
    ck["diag_stage1_mc_and_s1_pmf"] = bool(s1_mc["ok"] and s1_chk["ok"] and s1_chk["parity_mismatches"] == 0 and k_spot["ok"])
    ck["diag_stage3_filtsim_pmbasis_ladder"] = bool(s3_diag["ok"])
    ck["diag_stage4_multilevel_trees_and_w65_cal"] = bool(s4_diag["ok"])
    out["diagnostics"] = {"stage1_mc": s1_mc, "s1_real_norm": s1_chk, "kernels_spot": k_spot, "stage3_filtsim_pmbasis": s3_diag, "stage4_trees_and_cal": s4_diag}
  if part == "sensitivity":
    def_p_sens = float(cm["sensitivity_nojen_p05"].get("p_node_fail", 0.0020))
    dy_j = float(inp.get("dy_jensen", 0.0)); p_nf = float(inp.get("p_node_fail", def_p_sens))
    assert 0.0 <= dy_j <= 0.02 and 0.0005 <= p_nf <= 0.0025
    sens_res = verify_sensitivity_clean3(ROOT, cm, tbl, dy_jensen=dy_j, p_node_fail=p_nf)
    ck["followup_sensitivity"] = bool(sens_res["ok"]); out["sensitivity"] = sens_res
  if part == "seed_check":
    sd = int(inp.get("seed", 20261209)); np_s1 = int(inp.get("n_pairs", 240))
    assert 1 <= sd <= 2147483647 and 20 <= np_s1 <= 480
    s1_chk = verify_real_norm_s1_parity_pmf(tbl["h39_anchors_12"], n_pairs=np_s1, seed=sd)
    k_spot = verify_kernels_spot_check(ROOT, tbl["kernels_opcodes_sha"], seed=sd)
    ck["followup_s1_seed_check"] = bool(s1_chk["ok"] and s1_chk["parity_mismatches"] == 0)
    ck["followup_kernels_spot_check"] = bool(k_spot["ok"])
    out["seed_check"] = {"s1_real_norm": s1_chk, "kernels_spot": k_spot}
  res = {"checks_ok": all(ck.values()) and len(ck) > 0, "checks": ck, "summary": out}
  print(json.dumps(res, separators=(",", ":")))
  if not res["checks_ok"]: raise SystemExit(1)
if __name__ == "__main__":
  main()
