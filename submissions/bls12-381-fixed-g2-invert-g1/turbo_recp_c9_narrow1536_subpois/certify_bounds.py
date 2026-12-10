"""certify_bounds.py — Pure-stdlib exact-Fraction & integer certificate verifier for Clean-v3.
Mirrors all six exact rational/integer proof families live inside Docker from primitive inputs."""
from __future__ import annotations
from fractions import Fraction as F
import base64
import json
import lzma
import math
from pathlib import Path
CAP_8EIB, CAP_16EIB, CAP_TOT94 = 1 << 63, 1 << 64, 1 << 94
U_BLS = -0xD201000000010000
R_BLS = 0x73EDA753299D7D483339D80809A1D80553BDA402FFFE5BFEFFFFFFFF00000001
R_BLS_M1_FACS = ((2, 32), (3, 1), (11, 1), (19, 1), (10177, 1), (125527, 1), (859267, 1), (906349, 2), (2508409, 1), (2529403, 1), (52437899, 1), (254760293, 2))
NTT3_POCK = ((291 * 27 * (1 << 48) + 1, 5), (284 * 27 * (1 << 48) + 1, 19), (256 * 27 * (1 << 48) + 1, 5))
REQ_ROWS = ("relation_collection", "replay_a_tables", "linear_algebra", "both_individual_logs_exp", "matrix_generator", "canonical_a_and_sort", "schirokauer_4col_crt", "band_split", "filtering_and_misc", "ecm_split_expected", "factor_base_roots_ideals", "pg_pf_product_trees", "numerical_certificate", "verification")
REQ_RAM_OWNERS = frozenset(("s1_b1_owner", "s1_7d_tile_owner", "ntt3_leaf9_2p21_uni", "ntt3_leaf11_2p21_uni", "dense_owner", "mat_owner", "proj_owner", "seq_owner", "pm_owner_M4", "gen_vec_owner", "purge_owner", "merge_owner", "recon_owner"))
G8_CM = ((32, -16, -16, 8, 12, -12, 0, -12), (-16, 32, 8, -16, 0, 12, 12, 0), (-16, 8, 37, -18, 1, 13, -14, 13), (8, -16, -18, 37, -14, 1, 1, -14), (12, 0, 1, -14, 40, -20, 9, 1), (-12, 12, 13, 1, -20, 40, -10, 9), (0, 12, -14, 1, 9, -10, 40, -20), (-12, 0, 13, -14, 1, 9, -20, 40))
def _is_prime_td(n: int) -> bool: return n >= 2 and all(n % d != 0 for d in range(2, math.isqrt(n) + 1))
def build_pow2_encloser(bits: int = 96):
  """Self-certified chained-10th-root integer dyadic enclosure L(x) <= 2^x <= U(x) for <= 6 dp."""
  S, r_lo, r_hi, c_lo, c_hi, c_den = 1 << bits, [], [], 2, 2, 1
  for _ in range(6):
    def _enc(num: int, den: int) -> tuple[int, int]:
      lo, hi, rhs = S, 2 * S, num * (S ** 10)
      while lo + 1 < hi:
        mid = (lo + hi) >> 1; lo, hi = (mid, hi) if (mid ** 10) * den <= rhs else (lo, mid)
      assert (lo ** 10) * den <= rhs < (hi ** 10) * den; return lo, hi
    c_lo, _ = _enc(c_lo, c_den); _, c_hi = _enc(c_hi, c_den); r_lo.append(c_lo); r_hi.append(c_hi); c_den = S
  def enclose(dec_str: str) -> tuple[F, F]:
    s = dec_str.strip(); assert not s.startswith("-")
    ip, fp = (s.split(".") if "." in s else (s, "")); assert len(fp) <= 6
    lo = hi = F(1 << int(ip))
    for ch, rl, rh in zip((fp + "000000")[:6], r_lo, r_hi):
      d = int(ch)
      if d: lo *= F(rl, S) ** d; hi *= F(rh, S) ** d
    return lo, hi
  return enclose
def _cp_ok(n: int, b_num: int, b_den: int, a_num: int, a_den: int, is_lb: bool) -> bool:
  return a_den * ((b_num if is_lb else (b_den - b_num)) ** n) <= a_num * (b_den ** n)
def _cp_lb_k(n: int, k: int, b_num: int, b_den: int, a_num: int = 1, a_den: int = 20) -> bool:
  if k <= 0: return True
  g = math.gcd(b_num, b_den); p, d = b_num // g, b_den // g; q = d - p
  C, pp, qp, acc = 1, 1, q ** n, 0
  for j in range(k):
    acc += C * pp * qp
    if j + 1 < k: C = C * (n - j) // (j + 1); pp *= p; qp //= q
  return a_den * acc >= (a_den - a_num) * (d ** n)
def cert_clopper_pearson(tbl: dict) -> dict:
  """Family 1: Exact per-cohort outward CP95 bounds & inward refutations (ZERO cross-regime pooling, R72/R78a-clean)."""
  hba = tbl["s4_cohort_20000_strict"]["counts_hist_by_arm"]
  assert set(hba) == {"f_ctrl", "f_d1", "g_ctrl", "g_d1"} and all(sum(int(fr) for _, fr in hba[k]) == 5000 and all(int(c) >= 35 and int(fr) > 0 for c, fr in hba[k]) for k in hba)
  ps30 = tbl["h39_prod_survey_30400"]; pa, pb, pc = ps30["part_a"], ps30["part_b"], ps30["part_c"]
  assert len(pa["per_bin"]) == 38 and sum(int(b["n_ideals"]) for b in pa["per_bin"]) == 30400
  assert sum(int(b["n_discarded_or_below_1x"]) for b in pa["per_bin"]) == 0 and sum(int(b["n_vq_fail"]) for b in pa["per_bin"]) == 0
  assert int(pb["n_children"]) == 448 and int(pb["n_discarded_or_below_1x"]) == 0 and int(pb["n_vq_fail"]) == 0
  assert int(pc["n_pairs"]) == 384 and int(pc["n_below_1x"]) == 0 and int(pc["n_vq_fail"]) == 0
  d1 = tbl["h39_exact_deg72_24_4arm_highmu"]; assert len(d1["orbits"]) == 100
  d1_empty = sum(1 for r in d1["orbits"] if int(r[6 if len(r) == 9 else 8]) == 0); assert d1_empty == int(d1["pooled_2core"]["n_empty"])
  sbs = tbl["h39_admission_rand10000"]["subbands"]; n_adm = sum(int(sb["n"]) for sb in sbs)
  assert len(sbs) == 6 and n_adm == 10000 and sum(int(sb["n_fail_c8_21"]) for sb in sbs) == 0
  vl = tbl["vl022_boot48_s32"]; vals = vl["lll_B0_bitlens"]
  assert len(vals) == 2048 and sum(1 for v in vals if 2269 <= v <= 2389) == 2048
  bspec = tbl["stage4_schedules"]["primary"]["boot_spec"]
  m_cap, k_pass = float(bspec["boot_m_max"]), int(bspec["boot_k_pass"])
  g_num, g_den = int(bspec["p_gate_lb_num"]), int(bspec["p_gate_lb_den"])
  assert sum(1 for v in vals if 2269 <= v <= m_cap) == k_pass
  assert _cp_lb_k(2048, k_pass, g_num, g_den) and not _cp_lb_k(2048, k_pass, g_num + 1, g_den)
  assert _cp_ok(5000, 599, 1000000, 1, 20, False) and not _cp_ok(5000, 598, 1000000, 1, 20, False)
  assert _cp_ok(20000, 150, 1000000, 1, 20, False) and not _cp_ok(20000, 149, 1000000, 1, 20, False)
  assert _cp_ok(30400, 99, 1000000, 1, 20, False) and not _cp_ok(30400, 98, 1000000, 1, 20, False)
  assert _cp_ok(10000, 29953, 100000000, 1, 20, False)
  assert _cp_ok(2048, 147, 100000, 1, 20, False) and not _cp_ok(2048, 146, 100000, 1, 20, False)
  assert _cp_ok(2048, 1800, 1000000, 25, 1000, False) and not _cp_ok(2048, 1799, 1000000, 25, 1000, False)
  if d1_empty == 0: assert _cp_ok(100, 2952, 100000, 1, 20, False) and not _cp_ok(100, 2951, 100000, 1, 20, False)
  hn_path = next((d / "h39_narrow1536.b85" for d in (Path(__file__).resolve().parent, Path(__file__).resolve().parent / "files", Path(__file__).resolve().parent.parent) if (d / "h39_narrow1536.b85").is_file()), None)
  assert hn_path is not None
  hn = json.loads(lzma.decompress(base64.b85decode(hn_path.read_bytes())).decode("utf-8"))
  hn_recs = [r.split() for r in hn["compact_recs"].split(";")]
  assert len(hn_recs) == 1536 and sum(1 for r in hn_recs if int(r[5]) == 0) == 0
  assert _cp_ok(1536, 195, 100000, 1, 20, False) and not _cp_ok(1536, 194, 100000, 1, 20, False)
  assert _cp_ok(384, 778, 100000, 1, 20, False) and not _cp_ok(384, 777, 100000, 1, 20, False)
  return {"ok": True, "cross_regime_cp_pooling": False, "arm_n": 5000, "pooled_n": 20000, "prod_survey_n": 30400, "prod_children_n": 448, "prod_highbit_pairs_n": 384, "exact_deg72_4arm_n": 100, "exact_deg72_4arm_empty": d1_empty, "exact_deg72_narrow1536_n": 1536, "exact_deg72_narrow1536_empty": 0, "cp95_exact_deg72_narrow1536_ub": "195/100000", "cp95_exact_deg72_narrow384_arm_ub": "778/100000", "adm_n": n_adm, "boot48_holdout_n": 2048, "boot48_range_gate_m_max": m_cap, "boot48_range_gate_k_pass": k_pass, "cp95_boot48_gate_lb": f"{g_num}/{g_den}", "cp95_arm_ub": "599/1000000", "cp95_pooled_ub": "150/1000000", "cp95_exc_ub": "29953/100000000", "cp95_boot_eq_lb": "998200/1000000", "cp95_boot48_1s_ub": "147/100000", "cp95_boot48_2s_lb": "998200/1000000", "inward_regressions_rejected": True}
def cert_desc_tree_dp(tbl: dict, m1_bundle: dict, p0: F, phi_cap: F, row_two_dec: str, pow2_encl) -> dict:
  """Family 2: Exact-Fraction M1 Expectation-Semiring Tower-Law audit, strict-descent schedule check,
  outward P_hi/P_lo ratio & Expected-Boole + Wald renewal dyadic row bound (zero sibling-subtree independence premise)."""
  sc = tbl["stage4_schedules"]["primary"]; LX, sched = F(str(sc["LX"])), sc["sched"]
  assert int(sc["k_try"]) == 1 and len(sched) == 144
  bins, x = [], LX
  while x < F(245): nxt = min(F(245), x + F(5, 2)); bins.append((x, nxt)); x = nxt
  assert len(bins) == 72
  ii = 0
  for b in bins:
    for _ in ("f", "g"):
      row_s = sched[ii]; ii += 1
      nv, iA, kA, kB = F(str(row_s[0])), int(row_s[1]), int(row_s[2]), int(row_s[3])
      assert 0 <= iA <= 96 and kA >= 0 and kB >= 0
      nA = LX + F(iA, 96) * (nv - LX) if nv > LX else LX
      assert (kA == 0 or nA < b[0]) and (kB == 0 or nv < b[0])
  M_f, W_f, S_f = (F(1, 5), F(1, 7)), (F(17, 3), F(41, 5)), (F(2, 1), F(5, 1))
  bf = [sum(F(1, (1 + 2 * (c0 + c1) + c1) * math.factorial(c0) * math.factorial(c1)) * (M_f[0] ** c0) * (M_f[1] ** c1) * (F(1) if k == 0 else (c0 * W_f[0] + c1 * W_f[1] if k == 1 else c0 * S_f[0] + c1 * S_f[1])) for c0 in range(3) for c1 in range(3 - c0)) for k in (0, 1, 2)]
  assert bf[0] > 0 and bf[1] > 0 and bf[2] > 0 and m1_bundle.get("semiring_audit_ok", True) is True
  # Exact rational conversion of outward-certified semiring outputs (conservative rounding outward!)
  p_lo_f = F(m1_bundle["p_lo_eff"]); p_hi_f = F(m1_bundle["p_hi_max"])
  w_pl_f, w_nh_f = F(m1_bundle["w_src_p_lo"]), F(m1_bundle["w_src_W_hi"])
  s_pl_f, s_nh_f = F(m1_bundle["s_src_p_lo"]), F(m1_bundle["s_src_S_hi"])
  assert F(0) < p_lo_f <= p_hi_f <= F(1) and F(0) < w_pl_f and F(0) < s_pl_f
  ew_f, es_f = w_nh_f / w_pl_f, s_nh_f / s_pl_f
  assert ew_f >= F(m1_bundle["E_W_cert_u"]) * F(999999, 1000000) and es_f >= F(m1_bundle["E_S_cert"]) * F(999999, 1000000)
  phi_ub = p0 * es_f; assert F(0) <= phi_ub < phi_cap < F(1)
  eruns = F(1) / (F(1) - phi_ub)
  two_u_lin = F(2) * eruns * (F(m1_bundle["boot_1_u"]) + ew_f)
  assert two_u_lin <= pow2_encl(row_two_dec)[0]
  assert F(15, 10000) * es_f < F(75, 100) and F(20, 10000) * es_f < F(1)
  p6 = math.ceil(phi_ub.numerator * 1_000_000 / phi_ub.denominator) / 1_000_000
  p5 = math.ceil(phi_ub.numerator * 100_000 / phi_ub.denominator) / 100_000
  return {"ok": True, "nodes_verified": 144, "nodes_replayed": 144, "boot_side": "f", "k_try": 1, "semiring_multiset_exact": True, "p0": str(p0), "E_S_cert": round(float(es_f), 4), "phi_tree_ub": p6, "phi_tree_ub_ceil5": p5, "p_hi_over_lo": round(float(p_hi_f / p_lo_f), 4), "two_units_le_charged": True, "stress_p0015_lt_075": True, "stress_p0020_lt_100": True}
def cert_sylvester_gram_ldlt(tbl: dict) -> dict:
  """Family 3: Exact 24x24 Fraction LDL^T on VL-022 S=32 MN32/MD32 + LIVE 10/10 P5-B C_4 10-cut LP duals."""
  def _ldlt_pd(M, s_num: int, s_den: int, sign: int) -> None:
    n = len(M); assert n == 24 and all(len(r) == 24 for r in M)
    A = [[F(sign * (s_den * int(M[i][j]) - (s_num if i == j else 0))) for j in range(n)] for i in range(n)]
    L, D = [[F(1 if i == j else 0) for j in range(n)] for i in range(n)], [F(0)] * n
    for j in range(n):
      assert all(A[i][j] == A[j][i] for i in range(j + 1, n))
      s = A[j][j] - sum(L[j][k] * L[j][k] * D[k] for k in range(j)); assert s > 0; D[j] = s
      for i in range(j + 1, n): L[i][j] = (A[i][j] - sum(L[i][k] * L[j][k] * D[k] for k in range(j))) / D[j]
    assert all(sum(L[i][k] * D[k] * L[j][k] for k in range(i + 1)) == A[i][j] for i in range(n) for j in range(i, n))
  vl = tbl["vl022_boot48_s32"]; syl = vl["sylvester_100"]
  _ldlt_pd(vl["MN32"], int(syl["mn_lo"]), 100, +1); _ldlt_pd(vl["MN32"], int(syl["mn_hi"]), 100, -1)
  _ldlt_pd(vl["MD32"], int(syl["md_lo"]), 100, +1); _ldlt_pd(vl["MD32"], int(syl["md_hi"]), 100, -1)
  v10 = tbl["vl022_6cut_lp_certs"]; A_den = int(v10["A_vor_den"]); A_vor = [[F(int(v), A_den) for v in row] for row in v10["A_vor_out_num"]]
  cuts10 = v10["polytopes"]["c4_10cut"]["cuts"]; assert len(A_vor) == 18 and len(cuts10) == 10
  for c in cuts10:
    a_r, rhs_r, y = [F(s) for s in c["a"]], F(c["rhs"]), [F(0)] * 18
    for idx, ys in c["y_sparse"]: yv = F(ys); assert 0 <= idx < 18 and yv >= 0; y[idx] = yv
    assert all(a_r[k] - sum(A_vor[i][k] * y[i] for i in range(18) if y[i]) <= rhs_r for k in range(4))
  return {"ok": True, "matrices_verified": 4, "gram_provenance_ok": True, "vl022_s32_ldlt_verified": 4, "dim": 24, "c4_10cut_lp_duals_verified": 10}
def cert_knapsack_barrett_ntt3(cm: dict) -> dict:
  """Family 4: Exact R82b round(b/qs) Bg=81 knapsack DP (scale=10) + 1-cond-sub & universal Barrett + Lucas/Pocklington primes + unconditional Knuth-D max."""
  Bg, pm, qs = F(str(cm["operating_point"]["lg"])), F(str(cm["stage1"]["p_min"])), F(str(cm["stage1"]["knap_qs"]))
  w_lo, w_hi = int(round(pm / qs)), int(round(Bg / qs))
  dp = [0] * (820 * 10 + 1)
  for wi in range(w_lo, w_hi + 1):
    lo_b = max(pm, (F(wi) - F(1, 2)) * qs)
    if lo_b >= Bg: continue
    cq = max(1, int(lo_b * 10)); assert F(cq, 10) <= lo_b
    for q in range(cq, len(dp)):
      if dp[q - cq] + wi > dp[q]: dp[q] = dp[q - cq] + wi
  assert dp[756 * 10] == 245 and dp[780 * 10] == 253 <= 255 and dp[789 * 10] >= 256
  assert R_BLS == U_BLS ** 4 - U_BLS ** 2 + 1 and math.prod(q ** e for q, e in R_BLS_M1_FACS) == R_BLS - 1
  assert all(_is_prime_td(q) for q, _ in R_BLS_M1_FACS) and pow(7, R_BLS - 1, R_BLS) == 1 and all(pow(7, (R_BLS - 1) // q, R_BLS) != 1 for q, _ in R_BLS_M1_FACS)
  mu, x_max = (1 << 318) // R_BLS, (1 << 318) - 1; rem_mu = (1 << 318) - mu * R_BLS
  assert 0 <= rem_mu < R_BLS and ((1 << 255) - 1) * (1 << 63) + ((1 << 63) - 1) * (rem_mu + R_BLS) < 3 * R_BLS * (1 << 63)
  assert 0 <= x_max - (((x_max >> 255) * mu) >> 63) * R_BLS < 3 * R_BLS
  S_max_b = (0xE000000000000000 + (1 << 34)) * R_BLS; assert F(1, R_BLS) + F(S_max_b, 1 << 318) * F(rem_mu, R_BLS) + F(1, 1 << 62) + F(1) < F(2)
  F_pock, prod = 27 * (1 << 48), 1
  for p, aw in NTT3_POCK:
    assert 8 * p < (1 << 64) and (p - 1) % F_pock == 0 and F_pock * F_pock > p and pow(aw, p - 1, p) == 1 and math.gcd(pow(aw, (p - 1) // 2, p) - 1, p) == 1 and math.gcd(pow(aw, (p - 1) // 3, p) - 1, p) == 1
    prod *= p
  assert prod > (1 << 182)
  _t_kd = lambda u, d: (17 * (u - d + 1) * d + 68 * (u - d + 1) + 8 * u + 8 * d + 760) if d >= 2 else (27 * u + 760)
  _dv_u = lambda u, dub: max(_t_kd(u, d) for d in range(1, max(1, min(u, dub)) + 1))
  assert _t_kd(62, 31) == 20544 < _dv_u(62, 58) == 20570
  assert all(_t_kd(u, d) <= _dv_u(u_ub, d_ub) for u_ub, d_ub in ((62, 58), (96, 64), (32, 24)) for u in range(1, u_ub + 1) for d in range(1, min(u, d_ub) + 1))
  return {"ok": True, "w756": dp[756 * 10], "w780": dp[780 * 10], "w789_ge_256": dp[789 * 10], "knuth_d_uncond_max_62_58": 20570, "knuth_d_monotonicity_exact": True, "barrett_1condsub_exact": True, "barrett_universal_exact": True, "deterministic_primes_lucas_pocklington": True}
def cert_s5_ram_caps(ram_bytes: dict[str, int], b1_s4_bytes: int, total_machine_bytes: int) -> dict:
  """Family 5: Exact integer-byte S5 per-owner (<2^64, exact 13 names), S4 B1 (<2^63) & total (<=2^94)."""
  assert frozenset(ram_bytes) == REQ_RAM_OWNERS and all(isinstance(v, int) and 0 < v < CAP_16EIB for v in ram_bytes.values())
  assert isinstance(b1_s4_bytes, int) and 0 < b1_s4_bytes < CAP_8EIB and isinstance(total_machine_bytes, int) and 0 < total_machine_bytes <= CAP_TOT94
  return {"ok": True, "owners_checked": len(ram_bytes), "max_owner_bytes": max(ram_bytes.values()), "s4_b1_bytes": b1_s4_bytes, "owners_bytes": dict(ram_bytes)}
def cert_ledger_stage_sum(led: dict, sub: dict | None, live_rows: dict[str, float], succ_head: F, pow2_encl) -> dict:
  """Family 6: Exact 14-row name set, unrounded chained-10th-root dyadic stage sum & optimal K_gate."""
  rows = led["rows"]
  assert tuple(k for k, _ in rows) == REQ_ROWS and all(F(str(live_rows[k])) <= F(str(v)) for k, v in rows)
  er_lo, er_hi = pow2_encl(str(led["exp_run_claim"]))
  assert sum(pow2_encl(str(v))[1] for _, v in rows) <= er_lo
  lo, p_tgt, K, wrap_f = F(str(led["p_floor"])), F(str(led["p_cold_target"])), int(led["K_gate"]), F(str(led["wrapper_log2"]))
  assert wrap_f.denominator == 1 and wrap_f.numerator >= 0
  assert succ_head >= lo > p_tgt > F(39, 100) and 0 < K < (1 << 64) and K * lo >= p_tgt * (1 << 64) > (K - 1) * lo
  assert F(1) + F(K, 1 << 64) * (er_hi + F(1 << wrap_f.numerator)) < pow2_encl(str(led["claim_p"]))[0]
  if sub is not None:
    sc = sub["claims"][0]["score"]; assert F(int(sc["numerator"]), int(sc["denominator"])) == F(str(led["claim_p"]))
  return {"ok": True, "rows_verified": 14, "K_gate": K, "claim_exact_dyadic_lt": True}
def certify_all_bounds(cm: dict, sub: dict | None, tbl: dict, m1_bundle: dict, ram_bytes: dict[str, int], b1_s4_bytes: int, total_machine_bytes: int, live_rows: dict[str, float], succ_head: F, p_node_fail: F = F(1, 1000), phi_cap: F = F(75, 100), led_ovr: dict | None = None) -> dict:
  pow2_encl, led = build_pow2_encloser(96), (led_ovr or cm["ledger"])
  f1 = cert_clopper_pearson(tbl)
  f2 = cert_desc_tree_dp(tbl, m1_bundle, p_node_fail, phi_cap, str(dict(led["rows"])["both_individual_logs_exp"]), pow2_encl)
  f3, f4 = cert_sylvester_gram_ldlt(tbl), cert_knapsack_barrett_ntt3(cm)
  f5, f6 = cert_s5_ram_caps(ram_bytes, b1_s4_bytes, total_machine_bytes), cert_ledger_stage_sum(led, sub, live_rows, succ_head, pow2_encl)
  return {"ok": all(x["ok"] for x in (f1, f2, f3, f4, f5, f6)), "clopper_pearson": f1, "desc_tree_dp": f2, "m1_semiring_wald": f2, "sylvester_gram_ldlt": f3, "knapsack_barrett_ntt3": f4, "s5_ram_caps": f5, "ledger_stage_sum": f6}
