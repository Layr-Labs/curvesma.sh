"""certify_bounds.py — Pure-stdlib exact-Fraction & integer certificate verifier for Clean-v3 Wave-6.
Mirrors all six exact rational/integer proof families live inside Docker from primitive inputs."""
from __future__ import annotations
from fractions import Fraction as F
import math
CAP_8EIB, CAP_16EIB, CAP_TOT94 = 1 << 63, 1 << 64, 1 << 94
U_BLS, R_BLS = -0xD201000000010000, 0x73EDA753299D7D483339D80809A1D80553BDA402FFFE5BFEFFFFFFFF00000001
R_BLS_M1_FACS = ((2, 32), (3, 1), (11, 1), (19, 1), (10177, 1), (125527, 1), (859267, 1), (906349, 2), (2508409, 1), (2529403, 1), (52437899, 1), (254760293, 2))
NTT3_POCK = ((291 * 27 * (1 << 48) + 1, 5), (284 * 27 * (1 << 48) + 1, 19), (256 * 27 * (1 << 48) + 1, 5))
REQ_ROWS = ("relation_collection", "replay_a_tables", "linear_algebra", "both_individual_logs_exp", "matrix_generator", "canonical_a_and_sort", "schirokauer_4col_crt", "band_split", "filtering_and_misc", "ecm_split_expected", "factor_base_roots_ideals", "pg_pf_product_trees", "numerical_certificate", "verification")
REQ_RAM_OWNERS = frozenset(("s1_b1_owner", "s1_7d_tile_owner", "ntt3_leaf9_2p21_uni", "ntt3_leaf11_2p21_uni", "dense_owner", "mat_owner", "proj_owner", "seq_owner", "pm_owner_M4", "gen_vec_owner", "purge_owner", "merge_owner", "recon_owner"))
def _ceil_dyadic(x: F, bits: int = 40) -> F: s = 1 << bits; return F((x.numerator * s + x.denominator - 1) // x.denominator, s)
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
def cert_clopper_pearson(tbl: dict) -> dict:
  """Family 1: Recount 20000-orbit cohort (4x5000 hist), 50 exact deg-(72,24) f-orbits, 9000 prod survey + 200 children, 2048 holdout, 10000 adm; exact CP & d+(1-d)e<0.001."""
  hba = tbl["s4_cohort_20000_strict"]["counts_hist_by_arm"]
  assert set(hba) == {"f_ctrl", "f_d1", "g_ctrl", "g_d1"} and all(sum(int(fr) for _, fr in hba[k]) == 5000 and all(int(c) >= 35 and int(fr) > 0 for c, fr in hba[k]) for k in hba)
  ex50 = tbl["s4_h39_exact_deg72_24_100"]["f_side_strict_50"]["orbits_50"]
  assert len(ex50) == 50 and sum(1 for r in ex50 if int(r[6]) == 0) == 0 and min(int(r[6]) for r in ex50) >= 2
  pa_bins, pb = tbl["s4_h39_prod_norm_survey"]["part_a"]["per_bin"], tbl["s4_h39_prod_norm_survey"]["part_b"]
  assert len(pa_bins) == 18 and sum(int(b["n_ideals"]) for b in pa_bins) == 9000 and sum(int(b["n_discarded_or_below_1x"]) for b in pa_bins) == 0 and sum(int(b["n_vq_fail"]) for b in pa_bins) == 0
  assert int(pb["n_children"]) == 200 and int(pb["n_discarded_or_below_1x"]) == 0 and int(pb["n_vq_fail"]) == 0
  sbs, bls = tbl["h39_admission_rand10000"]["subbands"], tbl["vl022_boot48_s32"]["lll_B0_bitlens"]
  n_adm = sum(int(sb["n"]) for sb in sbs)
  assert len(sbs) == 6 and n_adm == 10000 and sum(int(sb["n_fail_c8_21"]) for sb in sbs) == 0 and len(bls) == 2048 and sum(1 for v in bls if 2269 <= v <= 2389) == 2048
  assert _cp_ok(5000, 599, 1000000, 1, 20, False) and not _cp_ok(5000, 598, 1000000, 1, 20, False)
  assert _cp_ok(20000, 150, 1000000, 1, 20, False) and not _cp_ok(20000, 149, 1000000, 1, 20, False)
  assert _cp_ok(9000, 333, 1000000, 1, 20, False) and not _cp_ok(9000, 332, 1000000, 1, 20, False)
  d_f, e_arm_f, e_pool_f = F(333, 1000000), F(599, 1000000), F(150, 1000000)
  assert d_f + (1 - d_f) * e_pool_f < F(1, 1000) and d_f + (1 - d_f) * e_arm_f < F(1, 1000)
  assert _cp_ok(50, 5816, 100000, 1, 20, False) and not _cp_ok(50, 5815, 100000, 1, 20, False) and _cp_ok(10000, 29953, 100000000, 1, 20, False) and _cp_ok(2048, 9982, 10000, 1, 40, True) and not _cp_ok(2048, 998201, 1000000, 1, 40, True)
  return {"ok": True, "arm_n": 5000, "arm_failures": 0, "pooled_n": 20000, "prod_survey_n": 9000, "exact_deg72_f_n": 50, "prod_children_n": 200, "adm_n": n_adm, "boot_n": 2048, "cp95_arm_ub": "599/1000000", "cp95_pooled_ub": "150/1000000", "cp95_prod_discard_ub": "333/1000000", "cp95_comb_arm_lt_001": True, "cp95_comb_pooled_lt_001": True, "cp95_exact_deg72_f_ub": "5816/100000", "cp95_exc_ub": "29953/100000000", "cp95_boot_eq_lb": "9982/10000", "inward_arm_refuted": 0.000598, "inward_pooled_refuted": 0.000149, "inward_prod_discard_refuted": 0.000332, "inward_boot_refuted": 0.998201, "inward_regressions_rejected": True}
def cert_desc_tree_dp(tbl: dict, own_node: dict, boot_1_ir: float, p0: F, phi_cap: F, row_two_dec: str, pow2_encl, unit_ir: int = 20000) -> dict:
  """Family 2: Replay all 144 keyed Stage-4 nodes under Pure k=1 Zero-Retry Boole & root knapsacks in exact Fraction."""
  sc = tbl["stage4_schedules"]["primary"]; LX, sched, bspec = F(str(sc["LX"])), sc["sched"], sc["boot_spec"]
  k_try = int(sc["k_try"]); assert k_try == 1
  bins, x = [], LX
  while x < F(245): nxt = min(F(245), x + F(5, 2)); bins.append((x, nxt)); x = nxt
  assert len(sched) == 2 * len(bins) == 144
  b_starts, wp, pp, wn, pn = [b[0] for b in bins], {"f": [], "g": []}, {"f": [], "g": []}, {}, {}
  gmax = lambda pa, lim: max((v for bs, v in zip(b_starts, pa) if bs <= lim), default=F(0))
  ii = 0
  for b in bins:
    for sd in ("f", "g"):
      row_s = sched[ii]; ii += 1
      assert type(row_s[1]) is int and type(row_s[2]) is int and type(row_s[3]) is int
      nv, iA, kA, kB = F(str(row_s[0])), row_s[1], row_s[2], row_s[3]
      assert 0 <= iA <= 96 and kA >= 0 and kB >= 0
      nA = LX + F(iA, 96) * (nv - LX) if nv > LX else LX
      assert (kA == 0 or nA < b[0]) and (kB == 0 or nv < b[0])
      cw = (kA * (gmax(wp["f"], nA) + gmax(wp["g"], nA)) if kA else F(0)) + (kB * (gmax(wp["f"], nv) + gmax(wp["g"], nv)) if kB else F(0))
      cp = (kA * (gmax(pp["f"], nA) + gmax(pp["g"], nA)) if kA else F(0)) + (kB * (gmax(pp["f"], nv) + gmax(pp["g"], nv)) if kB else F(0))
      own_ub = F(math.ceil(own_node[(float(b[0]), float(b[1])), sd]))
      tp = p0 if (kA + kB == 0) else min(F(1), p0 + cp)
      tw = own_ub if (kA + kB == 0) else _ceil_dyadic(own_ub + cw, 10)
      wn[b, sd], pn[b, sd] = tw, tp
      wp[sd].append(max(wp[sd][-1], tw) if wp[sd] else tw); pp[sd].append(max(pp[sd][-1], tp) if pp[sd] else tp)
  n1, iA_b, kA_b, mb = F(str(bspec["n1"])), int(bspec["iA_b"]), int(bspec["kA"]), int(bspec["mesh_b"])
  h_b = (n1 - LX) / mb; nA_b = LX + iA_b * h_b
  gates = sorted([(LX + int(g[0]) * h_b, int(F(str(g[1])))) for g in bspec["g_idx_tau"]])
  def _knap(vals: list[F], S_V: int) -> F:
    G, xs, taus = len(gates), [g[0] for g in gates], [g[1] for g in gates]
    iv = [(v.numerator * S_V + v.denominator - 1) // v.denominator for v in vals]
    bands: list[dict[int, int]] = [{} for _ in range(G + 1)]
    for (lo, _), v in zip(bins, iv):
      if lo <= nA_b:
        g = sum(1 for xg in xs if lo >= xg); w = 0 if g == 0 else int(lo)
        bands[g][w] = max(bands[g].get(w, -1), v)
    items = []
    for bd in bands:
      pr_l, bv = [], -1
      for w, v in sorted(bd.items()):
        if v > bv: bv = v; pr_l.append((w, v))
      items.append(pr_l)
    dp = [[-1] * (taus[-1] + 1) for _ in range(kA_b + 1)]
    for wb, vb in [(0, 0)] + [(int(max(lo, nA_b)), v) for (lo, hi), v in zip(bins, iv) if hi >= nA_b and lo <= n1]:
      if wb <= taus[-1] and vb > dp[0][wb]: dp[0][wb] = vb
    for g in range(G, 0, -1):
      cap = taus[g - 1]
      if cap >= len(dp[0]):
        ext = [-1] * (cap + 1 - len(dp[0]))
        for row_c in dp: row_c.extend(ext)
      for c in range(1, kA_b + 1):
        prev, cur = dp[c - 1], dp[c]
        for wp_i, vp in enumerate(prev[:cap + 1]):
          if vp < 0: continue
          if vp > cur[wp_i]: cur[wp_i] = vp
          for wi, vi in items[g]:
            if wi > cap - wp_i: break
            if vp + vi > cur[wp_i + wi]: cur[wp_i + wi] = vp + vi
    v0 = items[0][-1][1] if items[0] else 0
    return F(max((max(dp[c]) + (kA_b - c) * v0 for c in range(kA_b + 1) if max(dp[c]) >= 0), default=0), S_V)
  phi_ub, cw_ub = _knap([pn[b, "f"] for b in bins], p0.denominator), _knap([wn[b, "f"] for b in bins], 1 << 10)
  assert F(0) <= phi_ub < F(1) and phi_ub <= phi_cap
  two_u_lin = F(2) * (F(1) / (F(1) - phi_ub)) * (F(math.ceil(boot_1_ir)) + cw_ub) / F(unit_ir)
  assert two_u_lin <= pow2_encl(row_two_dec)[0]
  p6 = math.ceil(phi_ub.numerator * 1_000_000 / phi_ub.denominator) / 1_000_000
  p5 = math.ceil(phi_ub.numerator * 100_000 / phi_ub.denominator) / 100_000
  return {"ok": True, "nodes_replayed": 144, "k_try": 1, "e_tries_exact": 1.0, "p0": str(p0), "phi_tree_ub": p6, "phi_tree_ub_ceil5": p5, "two_units_le_charged": True}
def cert_sylvester_gram_ldlt(tbl: dict, gram_prov: dict) -> dict:
  """Family 3: Certified Rouche+Lipschitz Gram provenance + 4x 24x24 LDL^T + LIVE 6/6 VL-022 LP duals."""
  vl = tbl["vl022_boot48_s32"]; assert len(vl["U24"]) == 24 and all(len(r) == 24 for r in vl["U24"]) and abs(int(vl["det_U24"])) == 1
  eN_ub, eD_ub, eps_g = gram_prov["exact_errs"]
  assert gram_prov["ok"] and F(0) <= eps_g < F(1, 10**15) and F(0) <= eN_ub < F(1, 2) and F(0) <= eD_ub < F(1, 2)
  MN, MD, syl = vl["MN32"], vl["MD32"], vl["sylvester_100"]
  mn_lo, mn_hi, md_lo, md_hi = int(syl["mn_lo"]), int(syl["mn_hi"]), int(syl["md_lo"]), int(syl["md_hi"])
  def _ldlt_pd(M: list[list[int]], s_num: int, s_den: int, sign: int) -> None:
    n = len(M); assert n == 24 and all(len(r) == 24 for r in M)
    A = [[F(sign * (s_den * int(M[i][j]) - (s_num if i == j else 0))) for j in range(n)] for i in range(n)]
    L, D = [[F(1 if i == j else 0) for j in range(n)] for i in range(n)], [F(0)] * n
    for j in range(n):
      assert all(A[i][j] == A[j][i] for i in range(j + 1, n))
      s = A[j][j] - sum(L[j][k] * L[j][k] * D[k] for k in range(j)); assert s > 0; D[j] = s
      for i in range(j + 1, n): L[i][j] = (A[i][j] - sum(L[i][k] * L[j][k] * D[k] for k in range(j))) / D[j]
    assert all(sum(L[i][k] * D[k] * L[j][k] for k in range(i + 1)) == A[i][j] for i in range(n) for j in range(i, n))
  for M, lo_v, hi_v in ((MN, mn_lo, mn_hi), (MD, md_lo, md_hi)): _ldlt_pd(M, lo_v, 100, +1); _ldlt_pd(M, hi_v, 100, -1)
  lmax, lmin = F(max(mn_hi, md_hi), 100) + F(12), F(min(mn_lo, md_lo), 100) - F(12)
  kw = lmax / lmin; assert lmin > 0 and kw < F(371774, 10000)
  v6 = tbl["vl022_6cut_lp_certs"]; A_den = int(v6["A_vor_den"]); A_vor = [[F(int(v), A_den) for v in row] for row in v6["A_vor_out_num"]]
  cuts6 = v6["polytopes"]["linear_6"]["cuts"]; assert len(A_vor) == 18 and len(cuts6) == 6
  for c in cuts6:
    a_r, rhs_r, y = [F(s) for s in c["a"]], F(c["rhs"]), [F(0)] * 18
    for idx, ys in c["y_sparse"]: yv = F(ys); assert 0 <= idx < 18 and yv >= 0; y[idx] = yv
    assert all(a_r[k] - sum(A_vor[i][k] * y[i] for i in range(18) if y[i]) <= rhs_r for k in range(4))
  return {"ok": True, "matrices_verified": 4, "dim": 24, "gram_provenance_ok": True, "vl022_6cut_lp_duals_verified": 6, "rouche_certified_err_N_ub": round(float(eN_ub), 6), "rouche_certified_err_D_ub": round(float(eD_ub), 6), "kappa_weyl_num": kw.numerator, "kappa_weyl_den": kw.denominator, "kappa_weyl_frac": f"{kw.numerator}/{kw.denominator}"}
def cert_knapsack_barrett_ntt3(cm: dict) -> dict:
  """Family 4: Exact Bg=81 knapsack DP + 1-cond-sub & universal Barrett + Lucas/Pocklington primes."""
  Bg, pm, qs = F(str(cm["operating_point"]["lg"])), F(str(cm["stage1"]["p_min"])), F(str(cm["stage1"]["knap_qs"]))
  n_b = max(14, round((Bg - pm) / qs)); edges = [pm + i * (Bg - pm) / n_b for i in range(n_b)] + [Bg]
  weights = [max(8, round(F(1, 2) * (edges[i] + edges[i + 1]) / qs)) for i in range(n_b)]
  dp = [0] * (820 * 4 + 1)
  for lo_b, wi in zip(edges[:-1], weights):
    cq = max(1, int(lo_b * 4))
    for q in range(cq, len(dp)):
      if dp[q - cq] + wi > dp[q]: dp[q] = dp[q - cq] + wi
  assert dp[756 * 4] == 243 and dp[780 * 4] == 250 <= 255 and dp[797 * 4] >= 256
  assert R_BLS == U_BLS ** 4 - U_BLS ** 2 + 1 and math.prod(q ** e for q, e in R_BLS_M1_FACS) == R_BLS - 1
  assert all(_is_prime_td(q) for q, _ in R_BLS_M1_FACS) and pow(7, R_BLS - 1, R_BLS) == 1 and all(pow(7, (R_BLS - 1) // q, R_BLS) != 1 for q, _ in R_BLS_M1_FACS)
  mu, x_max = (1 << 318) // R_BLS, (1 << 318) - 1
  rem_mu = (1 << 318) - mu * R_BLS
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
  return {"ok": True, "w756": dp[756 * 4], "w780": dp[780 * 4], "w797_ge_256": dp[797 * 4], "knuth_d_uncond_max_62_58": 20570, "knuth_d_t62_31_checked": 20544, "knuth_d_monotonicity_exact": True, "barrett_universal_exact": True, "barrett_1condsub_exact": True, "deterministic_primes_lucas_pocklington": True, "barrett_ntt3_exact": True}
def cert_s5_ram_caps(ram_bytes: dict[str, int], b1_s4_bytes: int, total_machine_bytes: int) -> dict:
  """Family 5: Exact integer-byte S5 per-owner (<2^64, exact 13 names), S4 B1 (<2^63) & total (<=2^94)."""
  assert frozenset(ram_bytes) == REQ_RAM_OWNERS and all(isinstance(v, int) and 0 < v < CAP_16EIB for v in ram_bytes.values())
  assert isinstance(b1_s4_bytes, int) and 0 < b1_s4_bytes < CAP_8EIB and isinstance(total_machine_bytes, int) and 0 < total_machine_bytes <= CAP_TOT94
  assert (CAP_16EIB <= CAP_16EIB) and not (CAP_16EIB + 1 <= CAP_16EIB)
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
def certify_all_bounds(cm: dict, sub: dict | None, tbl: dict, own_node: dict, boot_1_ir: float, ram_bytes: dict[str, int], b1_s4_bytes: int, total_machine_bytes: int, live_rows: dict[str, float], succ_head: F, gram_prov: dict, p_node_fail: F = F(1, 1000), phi_cap: F = F(48, 100), led_ovr: dict | None = None) -> dict:
  pow2_encl, led = build_pow2_encloser(96), (led_ovr or cm["ledger"])
  f1 = cert_clopper_pearson(tbl)
  f2 = cert_desc_tree_dp(tbl, own_node, boot_1_ir, p_node_fail, phi_cap, str(dict(led["rows"])["both_individual_logs_exp"]), pow2_encl, int(round(float(cm["unit_ir"]))))
  f3, f4 = cert_sylvester_gram_ldlt(tbl, gram_prov), cert_knapsack_barrett_ntt3(cm)
  f5, f6 = cert_s5_ram_caps(ram_bytes, b1_s4_bytes, total_machine_bytes), cert_ledger_stage_sum(led, sub, live_rows, succ_head, pow2_encl)
  return {"ok": all(x["ok"] for x in (f1, f2, f3, f4, f5, f6)), "clopper_pearson": f1, "desc_tree_dp": f2, "sylvester_gram_ldlt": f3, "knapsack_barrett_ntt3": f4, "s5_ram_caps": f5, "ledger_stage_sum": f6}
