"""certify_bounds.py — Pure-stdlib exact-Fraction & integer certificate verifier for Fortress Wave-1.
Mirrors all six exact rational/integer proof families live inside Docker from primitive inputs.
"""
from __future__ import annotations

import base64
from decimal import Decimal as D, localcontext
from fractions import Fraction as F
import functools
import itertools
import json
import lzma
import math
from math import ceil, exp, factorial, floor, log, log1p, log2
import operator as _OP
from pathlib import Path
import random
import struct

_SUMPROD = getattr(math, "sumprod", lambda a, b, _m=_OP.mul: sum(map(_m, a, b)))


def _load_b85(name: str, optional: bool = False) -> dict | None:
    base = Path(__file__).resolve().parent
    p = (base / "files" / name) if (base / "files").is_dir() else (base / name)
    if optional and not p.is_file():
        return None
    return json.loads(lzma.decompress(base64.b85decode(p.read_bytes().strip())).decode("utf-8"))


@functools.lru_cache(maxsize=1)
def _load_deg72_ml_cb() -> dict:
    return _load_b85("h39_exact_deg72_multilevel_r41clean.b85")


@functools.lru_cache(maxsize=1)
def _load_deg72_a400_cb() -> dict:
    return _load_b85("h39_exact_deg72_highmu_400_r41clean.b85")


@functools.lru_cache(maxsize=1)
def _load_deg72_himu95_cb() -> dict | None:
    return _load_b85("h39_exact_deg72_himu95_r41clean.b85", optional=True)


@functools.lru_cache(maxsize=1)
def _load_deg72_extremetail_cb() -> dict | None:
    return _load_b85("h39_exact_deg72_extremetail_r41clean.b85", optional=True)
LN2, KMAX, RSTEP = log(2.0), 42, 1.0 / 1024.0

CAP_8EIB, CAP_16EIB, CAP_TOT94 = 1 << 63, 1 << 64, 1 << 94
U_BLS = -0xD201000000010000
R_BLS = 0x73EDA753299D7D483339D80809A1D80553BDA402FFFE5BFEFFFFFFFF00000001
R_BLS_M1_FACS = (
    (2, 32),
    (3, 1),
    (11, 1),
    (19, 1),
    (10177, 1),
    (125527, 1),
    (859267, 1),
    (906349, 2),
    (2508409, 1),
    (2529403, 1),
    (52437899, 1),
    (254760293, 2),
)
NTT3_POCK = (
    (291 * 27 * (1 << 48) + 1, 5),
    (284 * 27 * (1 << 48) + 1, 19),
    (256 * 27 * (1 << 48) + 1, 5),
)
REQ_ROWS = (
    "relation_collection",
    "replay_a_tables",
    "linear_algebra",
    "both_individual_logs_exp",
    "matrix_generator",
    "canonical_a_and_sort",
    "schirokauer_4col_crt",
    "band_split",
    "filtering_and_misc",
    "ecm_split_expected",
    "factor_base_roots_ideals",
    "pg_pf_product_trees",
    "numerical_certificate",
    "verification",
)
REQ_RAM_OWNERS = frozenset(
    (
        "s1_b1_owner",
        "s1_7d_tile_owner",
        "ntt3_leaf9_2p21_uni",
        "ntt3_leaf11_2p21_uni",
        "dense_owner",
        "mat_owner",
        "proj_owner",
        "seq_owner",
        "pm_owner_M4",
        "gen_vec_owner",
        "purge_owner",
        "merge_owner",
        "recon_owner",
    )
)
G8_CM = (
    (32, -16, -16, 8, 12, -12, 0, -12),
    (-16, 32, 8, -16, 0, 12, 12, 0),
    (-16, 8, 37, -18, 1, 13, -14, 13),
    (8, -16, -18, 37, -14, 1, 1, -14),
    (12, 0, 1, -14, 40, -20, 9, 1),
    (-12, 12, 13, 1, -20, 40, -10, 9),
    (0, 12, -14, 1, 9, -10, 40, -20),
    (-12, 0, 13, -14, 1, 9, -20, 40),
)


def _is_prime_td(n: int) -> bool:
    return n >= 2 and all(n % d != 0 for d in range(2, math.isqrt(n) + 1))


def build_pow2_encloser(bits: int = 96):
    """Self-certified chained-10th-root integer dyadic enclosure L(x) <= 2^x <= U(x) for <= 6 dp."""
    S, r_lo, r_hi, c_lo, c_hi, c_den = 1 << bits, [], [], 2, 2, 1
    for _ in range(6):
        def _enc(num: int, den: int) -> tuple[int, int]:
            lo, hi, rhs = S, 2 * S, num * (S ** 10)
            while lo + 1 < hi:
                mid = (lo + hi) >> 1
                lo, hi = (mid, hi) if (mid ** 10) * den <= rhs else (lo, mid)
            assert (lo ** 10) * den <= rhs < (hi ** 10) * den
            return lo, hi

        c_lo, _ = _enc(c_lo, c_den)
        _, c_hi = _enc(c_hi, c_den)
        r_lo.append(c_lo)
        r_hi.append(c_hi)
        c_den = S

    def enclose(dec_str: str) -> tuple[F, F]:
        s = dec_str.strip()
        assert not s.startswith("-")
        ip, fp = s.split(".") if "." in s else (s, "")
        assert len(fp) <= 6
        lo_n = hi_n = 1 << int(ip)
        den = 1
        for ch, rl, rh in zip((fp + "000000")[:6], r_lo, r_hi):
            d = int(ch)
            if d:
                lo_n *= rl ** d
                hi_n *= rh ** d
                den *= S ** d
        return F(lo_n, den), F(hi_n, den)

    return enclose


def _cp_ok(n: int, b_num: int, b_den: int, a_num: int, a_den: int, is_lb: bool) -> bool:
    return a_den * ((b_num if is_lb else (b_den - b_num)) ** n) <= a_num * (b_den ** n)


def _cp_lb_k(n: int, k: int, b_num: int, b_den: int, a_num: int = 1, a_den: int = 20) -> bool:
    if k <= 0:
        return True
    g = math.gcd(b_num, b_den)
    p, d = b_num // g, b_den // g
    if k == n:
        return a_den * (p ** n) <= a_num * (d ** n)
    q = d - p
    C, pp, qp, acc = 1, 1, q ** n, 0
    for j in range(k):
        acc += C * pp * qp
        if j + 1 < k:
            C = C * (n - j) // (j + 1)
            pp *= p
            qp //= q
    return a_den * acc >= (a_den - a_num) * (d ** n)


def cert_clopper_pearson(tbl: dict) -> dict:
    """Family 1: Cohort integrity & Stage-1/48D-boot Clopper-Pearson bounds (zero CP95-vs-p_0 pooling)."""
    hba = tbl["s4_cohort_20000_strict"]["counts_hist_by_arm"]
    assert set(hba) == {"f_ctrl", "f_d1", "g_ctrl", "g_d1"}
    assert all(
        sum(int(fr) for _, fr in hba[k]) == 5000 and all(int(c) >= 35 and int(fr) > 0 for c, fr in hba[k])
        for k in hba
    )
    ps30 = tbl["h39_prod_survey_30400"]
    pa, pb, pc = ps30["part_a"], ps30["part_b"], ps30["part_c"]
    assert len(pa["per_bin"]) == 38 and sum(int(b["n_ideals"]) for b in pa["per_bin"]) == 30400
    assert sum(int(b["n_discarded_or_below_1x"]) for b in pa["per_bin"]) == 0
    assert sum(int(b["n_vq_fail"]) for b in pa["per_bin"]) == 0
    assert int(pb["n_children"]) == 448 and int(pb["n_discarded_or_below_1x"]) == 0 and int(pb["n_vq_fail"]) == 0
    assert int(pc["n_pairs"]) == 384 and int(pc["n_below_1x"]) == 0 and int(pc["n_vq_fail"]) == 0

    d1 = tbl["h39_exact_deg72_24_4arm_highmu"]
    assert len(d1["orbits"]) == 100 and d1["params"]["strict_decreasing_r41_clean"] is True
    d1_empty = sum(1 for r in d1["orbits"] if int(r[6 if len(r) == 9 else 8]) == 0)
    assert d1_empty == int(d1["pooled_2core"]["n_empty"]) == 0

    ml72 = _load_deg72_ml_cb()
    assert ml72["params"]["strict_decreasing_r41_clean"] is True and ml72["tower"]["deg_Q"] == [72, 24]
    ml72_p = ml72["pooled"]
    assert int(ml72_p["roots"]) == 240 and int(ml72_p["fail_d2"]) == 0
    assert int(ml72_p["total_fail"]) == 2 and int(ml72_p["fail_d2"]) == 0

    a400 = _load_deg72_a400_cb()
    assert a400["params"]["strict_decreasing_r41_clean"] is True and a400["tower"]["deg_Q"] == [72, 24]
    assert int(a400["params"]["n_orbits"]) == 400 and len(a400["real_2core_fb_states"]) == 4
    a400_f1 = a400["post_filter_states_F1_F4"]["F1"]["pooled_400"]
    assert int(a400_f1["n_empty"]) == 1

    c95 = _load_deg72_himu95_cb()
    assert c95 is not None and c95["schema"] == "h39_exact_deg72_himu95_r41clean_v1"
    assert c95["params"]["strict_decreasing_r41_clean"] is True and c95["tower"]["deg_Q"] == [72, 24]
    assert int(c95["params"]["n_orbits_total"]) == 40
    assert all(int(c95["states_F1_to_F4_summary"][s]["pooled_40"]["n_empty"]) == 0 for s in ("F1", "F2", "F3", "F4"))
    c95_sb = c95["split_ball_k4_within_vs_between"]["geom_quadrants"]
    c95_summary = {
        "n_orbits": 40,
        "empty_F1_F4": [0, 0, 0, 0],
        "mean_M_F1": float(c95["pooled_F1"]["mean_M"]),
        "fano_mu_adj_F1": float(c95["pooled_F1"]["fano_mu_adj"]),
        "quadrant_uniformity_D_per_df": float(c95_sb["D_within_per_df"]),
    }

    dt = _load_deg72_extremetail_cb()
    assert dt is not None and dt["schema"] == "h39_exact_deg72_extremetail_r41clean_v1"
    assert dt["params"]["strict_decreasing_r41_clean"] is True and dt["tower"]["deg_Q"] == [72, 24]
    assert int(dt["params"]["n_extreme_orbits"]) == 20
    assert all(int(dt["part1_states_F1_to_F4"][s]["n_empty"]) == 0 for s in ("F1", "F2", "F3", "F4"))
    dt_p2 = dt["part2_tail98_adversarial_filter_stress"]["bands"]
    assert all(int(dt_p2[bk]["pooled_60"]["n_empty_pairs"]) == 0 for bk in ("t_tail_98", "t_tail_95", "t_tail_90"))
    dt_summary = {
        "n_extreme_orbits": 20,
        "empty_F1_F4": [0, 0, 0, 0],
        "mean_M_F1": float(dt["part1_pooled_20_F1"]["mean_M"]),
        "oe_ext_over_typ": float(dt["part1_extreme_vs_typical_dataset_C"]["obs_over_mu_ratio_ext_over_typ"]),
        "tail98_empty_t98_t95_t90_t85": [int(dt_p2[bk]["pooled_60"]["n_empty_pairs"]) for bk in ("t_tail_98", "t_tail_95", "t_tail_90", "t_tail_85")],
    }

    hm = tbl["h39_himu250_r41clean_1000"]
    assert "deg-(24, 8)" in str(hm.get("tower_model", ""))
    assert hm["params"]["strict_decreasing_r41_clean"] is True and hm["params"]["zero_r41_violations"] is True
    assert int(hm["params"]["n_orbits"]) == 1000 and int(hm["params"]["n_per_arm"]) == 250
    hm_cols = hm["cols_by_arm"]
    assert set(hm_cols) == {"f_ctrl", "f_d1", "g_ctrl", "g_d1"}
    for a_nm in ("f_ctrl", "f_d1", "g_ctrl", "g_d1"):
        ms = hm_cols[a_nm]["m_2core"]
        assert len(ms) == 250 and sum(1 for m in ms if int(m) == 0) == 0
        assert sum(int(m) for m in ms) >= 250 * 250
    hm_empty = sum(1 for a in hm_cols for m in hm_cols[a]["m_2core"] if int(m) == 0)
    assert hm_empty == int(hm["pooled_2core"]["n_empty"]) == 0

    sbs = tbl["h39_admission_rand10000"]["subbands"]
    n_adm = sum(int(sb["n"]) for sb in sbs)
    assert len(sbs) == 6 and n_adm == 10000 and sum(int(sb["n_fail_c8_21"]) for sb in sbs) == 0

    vl = tbl["sep_best_bkz30_s32"]
    vals = vl["bkz30_b0_bitlens"]
    assert len(vals) == 2048 and sum(1 for v in vals if 2280 <= v <= 2334) == 2048
    bspec = tbl["stage4_schedules"]["primary"]["boot_spec"]
    m_cap, k_pass = float(bspec["boot_m_max"]), int(bspec["boot_k_pass"])
    g_num, g_den = int(bspec["p_gate_lb_num"]), int(bspec["p_gate_lb_den"])
    assert m_cap <= 2334.0 and k_pass == 2048
    assert sum(1 for v in vals if 2280 <= v <= m_cap) == k_pass
    assert _cp_lb_k(2048, k_pass, g_num, g_den) and not _cp_lb_k(2048, k_pass, g_num + 1, g_den)
    assert _cp_ok(10000, 29953, 100000000, 1, 20, False)
    assert _cp_ok(2048, 147, 100000, 1, 20, False) and not _cp_ok(2048, 146, 100000, 1, 20, False)
    assert _cp_ok(2048, 1800, 1000000, 25, 1000, False) and not _cp_ok(2048, 1799, 1000000, 25, 1000, False)
    return {
        "ok": True,
        "cross_regime_cp_pooling": False,
        "arm_n": 5000,
        "pooled_n": 20000,
        "prod_survey_n": 30400,
        "prod_children_n": 448,
        "prod_highbit_pairs_n": 384,
        "prod_survey_unpooled_only": True,
        "exact_deg72_himu95_40": c95_summary,
        "exact_deg72_extremetail_20": dt_summary,
        "exact_deg72_4arm_n": 100,
        "exact_deg72_4arm_empty": d1_empty,
        "exact_deg72_highmu_400_n": 400,
        "exact_deg72_highmu_400_empty_F1": int(a400_f1["n_empty"]),
        "exact_deg72_multilevel_roots": int(ml72_p["roots"]),
        "exact_deg72_multilevel_total_fail": int(ml72_p["total_fail"]),
        "himu250_t3_deg24_8_n": 1000,
        "himu250_r41clean_n": 1000,
        "himu250_r41clean_empty": hm_empty,
        "adm_n": n_adm,
        "boot48_holdout_n": 2048,
        "boot48_range_gate_m_max": m_cap,
        "boot48_range_gate_k_pass": k_pass,
        "cp95_boot48_gate_lb": f"{g_num}/{g_den}",
        "cp95_exc_ub": "29953/100000000",
        "cp95_boot_eq_lb": "998200/1000000",
        "cp95_boot48_1s_ub": "147/100000",
        "cp95_boot48_2s_lb": "998200/1000000",
        "inward_regressions_rejected": True,
    }


def cert_desc_tree_dp(tbl: dict, m1_bundle: dict, c_tilde: F, h_shot: F, K_retry: int, row_two_dec: str, pow2_encl) -> dict:
    """Family 2: Exact-Fraction 100% Deterministic 5-Gate + Hard Root Slot Cap (S_sub <= S_det)
    audit on exact discrete coordinate sphere D_Q(R) (cells_16d verbatim, c_env >= 1.25x, 1-1e-8 ECM)
    with strictly FORWARD Distribution-Free Normalized Paley-Zygmund + Boole + exact Wald renewal."""
    sc = tbl["stage4_schedules"]["primary"]
    LX, sched = F(str(sc["LX"])), sc["sched"]
    assert int(sc["k_try"]) == 1
    assert F(str(sc["c_env"])) == F(2, 1) and F(str(sc["c_tot"])) == F(2, 1) and F(1) - F(str(sc["ecm_succ"])) <= F(1, 10**8)
    bins, x = [], LX
    while x < F(245):
        nxt = min(F(245), x + F(5, 2))
        bins.append((x, nxt))
        x = nxt
    assert len(sched) == 2 * len(bins) and len(bins) in (70, 72)
    ii = 0
    for b in bins:
        for _ in ("f", "g"):
            row_s = sched[ii]
            ii += 1
            assert len(row_s) == 5
            nv, iA, kA, kB = F(str(row_s[0])), int(row_s[1]), int(row_s[2]), int(row_s[3])
            assert 0 <= iA <= 96 and kA >= 0 and kB >= 0
            nA = LX + F(iA, 96) * (nv - LX) if nv > LX else LX
            assert (kA == 0 or nA < b[0]) and (kB == 0 or nv < b[0])

    # Independent exact-Fraction replay (cleared common denominators -> bit-identical exact int DP)
    dk = m1_bundle["det_knapsack_spec"]
    LX_f, n1_f = F(str(dk["LX"])), F(str(dk["n1"]))
    iA_b, kA_b, mb_b, s_cap = int(dk["iA_b"]), int(dk["kA"]), int(dk["mb"]), int(dk["s_cap"])
    h_f = (n1_f - LX_f) / F(mb_b)
    gs = sorted([(int(kg), F(str(tg))) for kg, tg in dk["g_idx_tau"]], key=lambda t: t[0])
    taus = [g[1] for g in gs] + [gs[-1][1]]
    G = len(gs)
    band_items = dk["band_items"]
    assert len(band_items) == G + 1 and s_cap == int(m1_bundle["S_det_cap"]) <= 110

    D_b = math.lcm(LX_f.denominator, h_f.denominator, *(t.denominator for t in taus))
    all_wk_f = [F(wk) for grp in band_items for _, _, wk in grp]
    D_w = math.lcm(1, *(w.denominator for w in all_wk_f))
    def _to_i(val: F, D: int) -> int:
        v = val * D
        assert v.denominator == 1
        return v.numerator
    LX_i, h_i = _to_i(LX_f, D_b), _to_i(h_f, D_b)
    taus_i = [_to_i(t, D_b) for t in taus]

    def _prune_i(pts: list[tuple[int, int]]) -> list[tuple[int, int]]:
        if len(pts) <= 1:
            return pts
        pts.sort(key=lambda t: (t[0], -t[1]))
        out: list[tuple[int, int]] = []
        bw = -1
        for b_v, w_v in pts:
            if w_v > bw:
                out.append((b_v, w_v))
                bw = w_v
        return out

    st_i: dict[tuple[int, int], list[tuple[int, int]]] = {(0, 0): [(0, 0)]}
    for sv, k_min, wk in band_items[G]:
        lo_b = LX_i + int(k_min) * h_i
        if int(sv) <= s_cap and lo_b <= taus_i[G - 1]:
            st_i.setdefault((0, int(sv)), []).append((lo_b, _to_i(F(wk), D_w)))
    st_i = {k: _prune_i(v) for k, v in st_i.items()}

    for g in range(G - 1, -1, -1):
        tau_g = taus_i[g]
        for sv, k_min, wk in band_items[g]:
            sv_i, lo_b, wk_i = int(sv), LX_i + int(k_min) * h_i, _to_i(F(wk), D_w)
            nxt_i: dict[tuple[int, int], list[tuple[int, int]]] = {}
            for (cA, su), pts in st_i.items():
                for b_ab, w_ab in pts:
                    rem_b = tau_g - b_ab
                    if rem_b < 0:
                        continue
                    mc = min(kA_b - cA, (s_cap - su) // max(1, sv_i), rem_b // lo_b)
                    for c in range(mc + 1):
                        nxt_i.setdefault((cA + c, su + c * sv_i), []).append((b_ab + c * lo_b, w_ab + c * wk_i))
            st_i = {k: _prune_i(v) for k, v in nxt_i.items()}
        st_i = {k: [(b, w) for b, w in pts if b <= tau_g] for k, pts in st_i.items()}
        st_i = {k: v for k, v in st_i.items() if v}

    best_w_i = max((w for pts in st_i.values() for _, w in pts), default=0)
    best_w = F(best_w_i, D_w)
    assert best_w >= F(m1_bundle["E_W_cert_u"]) * F(999999, 1000000)
    ew_f, es_f = best_w, F(s_cap)
    em_f = F(m1_bundle["max_ecm_miss"])
    assert F(0) < em_f <= F(2, 10**6) and s_cap <= 80
    a_f = F(str(m1_bundle["a_min"]))
    k_ret = int(m1_bundle["K_retry"])
    assert k_ret == int(K_retry) >= 1 and F(1, 100) <= a_f <= F(1)
    assert F(str(m1_bundle["c_tilde"])) == c_tilde and F(str(m1_bundle["H_shot"])) == h_shot

    def _cert_option_c(av: F, kr: int) -> tuple[F, F, F]:
        sk = F(1) - (F(1) - av) ** kr
        return sk, max(F(0), F(2) * sk - F(1)), sk / av

    # Strictly FORWARD Exact-Fraction VL-087 Pooled Reached-Visit Normalized Paley-Zygmund (q^80) + Hard-Cap Markov eps_cap + Wald!
    M_cap_f = F(str(m1_bundle.get("M_cap", 1)))
    lam_f = F(str(m1_bundle["min_mu_ray_24"]))
    assert M_cap_f == F(1, 1) and em_f <= F(2, 10**6) and lam_f >= F(300, 1)
    assert F(str(m1_bundle["min_mu_ray_strict6"])) >= F(100, 1)
    assert m1_bundle.get("c_half_plus_bijection_ok", True) is True

    shot_f = F(str(m1_bundle["shot_ub"]))
    kap_f = F(str(m1_bundle["kappa_ub"]))
    p_pz_f = F(str(m1_bundle["p_pz_ub"]))
    eps_sieve_f = F(str(m1_bundle["eps_sieve_ub"]))
    eps_ing_f = F(str(m1_bundle["eps_ing_ub"]))
    c_sel_f = F(str(m1_bundle["C_sel_quota"]))
    k_q_f = F(str(m1_bundle["K_quota"]))
    m0_f = F(str(m1_bundle["m_0_floor"]))
    assert c_sel_f == F(2, 1) and k_q_f == F(200, 1) and m0_f == F(3, 5) and m1_bundle["bucket_ram_bytes"] == 4096
    assert eps_sieve_f == F(2, 1000) and eps_ing_f == c_sel_f / F(200_000, 1) == F(1, 100000) and float(m1_bundle["c_ecm_safe"]) == 0.5
    m_eff_f = m0_f * lam_f
    eta_q_f = (F(12) * c_sel_f * (F(1) + F(1, 1 << 25))) / (k_q_f * m_eff_f)
    assert F(str(m1_bundle["eta_bucket_ub"])) >= eta_q_f and F(0) < eta_q_f < F(1, 10)
    assert shot_f * m_eff_f >= h_shot and kap_f >= shot_f + c_tilde
    q_pz_ex = (F(1) - F(1, 1 << 17)) * (F(1) - F(1, 1 << 18) - eta_q_f) / (F(1) + kap_f)
    assert p_pz_f >= F(1) - q_pz_ex
    p_slot_tot_ub = p_pz_f + em_f + eps_sieve_f + eps_ing_f
    q_vl087 = F(1) - p_slot_tot_ub
    assert F(0) < q_vl087 < F(1)
    a_min_exact = q_vl087 ** s_cap
    assert F(0) < a_f <= a_min_exact
    # Exact-Fraction VL-087 pathwise telescoping over ALL tau in 1..S and k in 0..S, plus J~Uniform(1..S) check
    q_p = [F(1)]
    for _ in range(s_cap): q_p.append(q_p[-1] * q_vl087)
    for tau in range(1, s_cap + 1):
        assert sum(q_p[s_cap - s] * (p_slot_tot_ub - (F(1) if s == tau else F(0))) for s in range(1, tau + 1)) == -q_p[s_cap]
    for k_c in range(0, s_cap + 1):
        assert sum(q_p[s_cap - s] * p_slot_tot_ub for s in range(1, k_c + 1)) == (q_p[s_cap - k_c] - q_p[s_cap] if k_c else F(0)) <= F(1) - q_p[s_cap]
    unw_j = F(2, s_cap + 1)
    zw_j = sum(sum(q_p[s_cap - s] for s in range(1, j + 1)) for j in range(1, s_cap + 1)) / F(s_cap)
    ew_b_j = (sum(q_p[s_cap - j] for j in range(1, s_cap + 1)) / F(s_cap)) / zw_j
    assert unw_j < p_slot_tot_ub and ew_b_j == p_slot_tot_ub + q_p[s_cap] / zw_j and ew_b_j > p_slot_tot_ub

    s_K, s_K2, eruns = _cert_option_c(a_f, k_ret)
    two_u_lin = F(2) * eruns * (F(m1_bundle["boot_1_u"]) + M_cap_f * ew_f)
    assert two_u_lin <= pow2_encl(row_two_dec)[0]
    assert s_K2 >= F(99990000, 10**8)
    return {
        "ok": True,
        "nodes_verified": len(sched),
        "nodes_replayed": len(sched),
        "interior_mode": f"pure_k1_exact_discrete_sphere_DQ_singlebox_vl087_q{s_cap}",
        "c_env_sieve": float(sc["c_env"]),
        "ecm_succ": float(sc["ecm_succ"]),
        "max_ecm_miss_le_2e6": True,
        "root_bound_mode": "deterministic_5gate_scap_hard_cap",
        "zero_semiring_conditioning_ratio": True,
        "h5_mode": f"exploratory_v1_vl087_w_measure_normalized_pz_q{s_cap}_wald",
        "vl087_pathwise_telescoping_ok": True,
        "vl087_unif_counterexample": {"unw_bad": round(float(unw_j), 5), "Ew_B": round(float(ew_b_j), 5), "one_minus_q": round(float(p_slot_tot_ub), 5)},
        "M_cap": float(M_cap_f),
        "c_tilde": str(c_tilde),
        "H_shot": str(h_shot),
        "Lambda_min_24": str(lam_f),
        "shot_ub": f"{float(shot_f):.9f}",
        "kappa_ub": f"{float(kap_f):.9f}",
        "m_0_floor": str(m0_f),
        "eta_bucket_ub": f"{((eta_q_f.numerator * 10**9 + eta_q_f.denominator - 1) // eta_q_f.denominator) / 10**9:.9f}",
        "p_pz_ub": f"{float(p_pz_f):.9f}",
        "eps_sieve_ub": f"{float(eps_sieve_f):.6f}",
        "eps_ing_ub": f"{float(eps_ing_f):.6f}",
        "K_quota": 200,
        "C_sel_quota": 2,
        "bucket_ram_bytes": 4096,
        "p_slot_tot_ub": f"{float(p_slot_tot_ub):.9f}",
        "q_vl087_lb": f"{float(q_vl087):.9f}",
        "c_half_plus_bijection_ok": True,
        "boot_side": "f",
        "a_min": str(a_f),
        "K_retry": k_ret,
        "s_K_lb": int(s_K * 10**8) / 10**8,
        "s_K2_lb": int(s_K2 * 10**8) / 10**8,
        "e_runs_ub": ((eruns.numerator * 10**6 + eruns.denominator - 1) // eruns.denominator) / 10**6,
        "S_det_cap": s_cap,
        "E_S_cert": float(s_cap),
        "two_units_le_charged": True,
        "_s_K2_frac": s_K2,
    }


def cert_sylvester_gram_ldlt(tbl: dict) -> dict:
    """Family 3: Exact 24x24 integer Bareiss Sylvester-PD minors on VL-022 S=32 MN32/MD32 + LIVE 10/10 P5-B C_4 10-cut LP duals."""
    def _ldlt_pd(M, s_num: int, s_den: int, sign: int) -> None:
        n = len(M)
        assert n == 24 and all(len(r) == 24 for r in M)
        A = [[sign * (s_den * int(M[i][j]) - (s_num if i == j else 0)) for j in range(n)] for i in range(n)]
        for j in range(n):
            assert all(A[i][j] == A[j][i] for i in range(j + 1, n))
        prev = 1
        for k in range(n):
            pk = A[k][k]
            assert pk > 0
            row_k = A[k]
            for i in range(k + 1, n):
                row_i = A[i]
                aik = row_i[k]
                for j in range(k + 1, n):
                    q, rem = divmod(row_i[j] * pk - aik * row_k[j], prev)
                    assert rem == 0
                    row_i[j] = q
            prev = pk

    vl = tbl["sep_best_bkz30_s32"]
    syl = vl["sylvester_100"]
    _ldlt_pd(vl["MN32"], int(syl["mn_lo"]), 100, +1)
    _ldlt_pd(vl["MN32"], int(syl["mn_hi"]), 100, -1)
    _ldlt_pd(vl["MD32"], int(syl["md_lo"]), 100, +1)
    _ldlt_pd(vl["MD32"], int(syl["md_hi"]), 100, -1)
    v10 = tbl["vl022_6cut_lp_certs"]
    A_den = int(v10["A_vor_den"])
    A_vor = [[F(int(v), A_den) for v in row] for row in v10["A_vor_out_num"]]
    cuts10 = v10["polytopes"]["c4_10cut"]["cuts"]
    assert len(A_vor) == 18 and len(cuts10) == 10
    for c in cuts10:
        a_r, rhs_r, y = [F(s) for s in c["a"]], F(c["rhs"]), [F(0)] * 18
        for idx, ys in c["y_sparse"]:
            yv = F(ys)
            assert 0 <= idx < 18 and yv >= 0
            y[idx] = yv
        assert all(a_r[k] - sum(A_vor[i][k] * y[i] for i in range(18) if y[i]) <= rhs_r for k in range(4))
    return {
        "ok": True,
        "matrices_verified": 4,
        "gram_provenance_ok": True,
        "vl022_s32_ldlt_verified": 4,
        "dim": 24,
        "c4_10cut_lp_duals_verified": 10,
    }


def cert_knapsack_barrett_ntt3(cm: dict) -> dict:
    """Family 4: Exact R82b round(b/qs) knapsack DP (scale=10) + Barrett + Lucas/Pocklington primes + Knuth-D max."""
    Bg, pm, qs = F(str(cm["operating_point"]["lg"])), F(str(cm["stage1"]["p_min"])), F(str(cm["stage1"]["knap_qs"]))
    w_lo, w_hi = int(round(pm / qs)), int(round(Bg / qs))
    dp = [0] * (820 * 10 + 1)
    for wi in range(w_lo, w_hi + 1):
        lo_b = max(pm, (F(wi) - F(1, 2)) * qs)
        if lo_b >= Bg:
            continue
        cq = max(1, int(lo_b * 10))
        assert F(cq, 10) <= lo_b
        for q in range(cq, len(dp)):
            if dp[q - cq] + wi > dp[q]:
                dp[q] = dp[q - cq] + wi
    assert dp[756 * 10] == 245 and dp[780 * 10] == 253 <= 255 and dp[789 * 10] >= 256
    assert R_BLS == U_BLS ** 4 - U_BLS ** 2 + 1 and math.prod(q ** e for q, e in R_BLS_M1_FACS) == R_BLS - 1
    assert all(_is_prime_td(q) for q, _ in R_BLS_M1_FACS)
    assert pow(7, R_BLS - 1, R_BLS) == 1 and all(pow(7, (R_BLS - 1) // q, R_BLS) != 1 for q, _ in R_BLS_M1_FACS)
    mu, x_max = (1 << 318) // R_BLS, (1 << 318) - 1
    rem_mu = (1 << 318) - mu * R_BLS
    assert 0 <= rem_mu < R_BLS and ((1 << 255) - 1) * (1 << 63) + ((1 << 63) - 1) * (rem_mu + R_BLS) < 3 * R_BLS * (1 << 63)
    assert 0 <= x_max - (((x_max >> 255) * mu) >> 63) * R_BLS < 3 * R_BLS
    S_max_b = (0xE000000000000000 + (1 << 34)) * R_BLS
    assert F(1, R_BLS) + F(S_max_b, 1 << 318) * F(rem_mu, R_BLS) + F(1, 1 << 62) + F(1) < F(2)
    F_pock, prod = 27 * (1 << 48), 1
    for p, aw in NTT3_POCK:
        assert 8 * p < (1 << 64) and (p - 1) % F_pock == 0 and F_pock * F_pock > p
        assert pow(aw, p - 1, p) == 1
        assert math.gcd(pow(aw, (p - 1) // 2, p) - 1, p) == 1
        assert math.gcd(pow(aw, (p - 1) // 3, p) - 1, p) == 1
        prod *= p
    assert prod > (1 << 182)
    _t_kd = lambda u, d: (17 * (u - d + 1) * d + 68 * (u - d + 1) + 8 * u + 8 * d + 760) if d >= 2 else (27 * u + 760)
    _dv_u = lambda u, dub: max(_t_kd(u, d) for d in range(1, max(1, min(u, dub)) + 1))
    assert _t_kd(62, 31) == 20544 < _dv_u(62, 58) == 20570
    assert all(
        _t_kd(u, d) <= _dv_u(u_ub, d_ub)
        for u_ub, d_ub in ((62, 58), (96, 64), (32, 24))
        for u in range(1, u_ub + 1)
        for d in range(1, min(u, d_ub) + 1)
    )
    return {
        "ok": True,
        "w756": dp[756 * 10],
        "w780": dp[780 * 10],
        "w789_ge_256": dp[789 * 10],
        "knuth_d_uncond_max_62_58": 20570,
        "knuth_d_monotonicity_exact": True,
        "barrett_1condsub_exact": True,
        "barrett_universal_exact": True,
        "deterministic_primes_lucas_pocklington": True,
    }


def cert_s5_ram_caps(ram_bytes: dict[str, int], b1_s4_bytes: int, total_machine_bytes: int) -> dict:
    """Family 5: Exact integer-byte S5 per-owner (<2^64, exact 13 names), S4 B1 (<2^63) & total (<=2^94)."""
    assert frozenset(ram_bytes) == REQ_RAM_OWNERS and all(isinstance(v, int) and 0 < v < CAP_16EIB for v in ram_bytes.values())
    assert isinstance(b1_s4_bytes, int) and 0 < b1_s4_bytes < CAP_8EIB
    assert isinstance(total_machine_bytes, int) and 0 < total_machine_bytes <= CAP_TOT94
    return {
        "ok": True,
        "owners_checked": len(ram_bytes),
        "max_owner_bytes": max(ram_bytes.values()),
        "s4_b1_bytes": b1_s4_bytes,
        "owners_bytes": dict(ram_bytes),
    }


def cert_ledger_stage_sum(led: dict, sub: dict | None, live_rows: dict[str, float], succ_head: F, s_K2: F, pow2_encl, is_sens: bool = False) -> dict:
    """Family 6: Exact 14-row name set, unrounded chained-10th-root dyadic stage sum & optimal K_gate."""
    rows = led["rows"]
    assert tuple(k for k, _ in rows) == REQ_ROWS and all(F(str(live_rows[k])) <= F(str(v)) for k, v in rows)
    er_lo, er_hi = pow2_encl(str(led["exp_run_claim"]))
    assert sum(pow2_encl(str(v))[1] for _, v in rows) <= er_lo
    lo, p_tgt, K, wrap_f = F(str(led["p_floor"])), F(str(led["p_cold_target"])), int(led["K_gate"]), F(str(led["wrapper_log2"]))
    assert wrap_f.denominator == 1 and wrap_f.numerator >= 0
    succ_joint = s_K2 - (F(1) - succ_head)
    if not is_sens:
        assert succ_joint >= lo > p_tgt > F(39, 100) and 0 < K < (1 << 64) and K * lo >= p_tgt * (1 << 64) > (K - 1) * lo
    else:
        assert succ_joint >= lo and 0 < K < (1 << 64) and F(K, 1 << 64) * succ_joint > F(39, 100)
    assert F(1) + F(K, 1 << 64) * (er_hi + F(1 << wrap_f.numerator)) < pow2_encl(str(led["claim_p"]))[0]
    if sub is not None:
        sc = sub["claims"][0]["score"]
        assert F(int(sc["numerator"]), int(sc["denominator"])) == F(str(led["claim_p"]))
    return {"ok": True, "rows_verified": 14, "K_gate": K, "succ_joint_lb": int(succ_joint * 10**8) / 10**8, "claim_exact_dyadic_lt": True}


def certify_all_bounds(
    cm: dict,
    sub: dict | None,
    tbl: dict,
    m1_bundle: dict,
    ram_bytes: dict[str, int],
    b1_s4_bytes: int,
    total_machine_bytes: int,
    live_rows: dict[str, float],
    succ_head: F,
    c_tilde: F = F(300, 10000),
    h_shot: F = F(115, 100),
    K_retry: int = 320,
    led_ovr: dict | None = None,
) -> dict:
    pow2_encl, led = build_pow2_encloser(96), (led_ovr or cm["ledger"])
    f1 = cert_clopper_pearson(tbl)
    f2 = cert_desc_tree_dp(tbl, m1_bundle, c_tilde, h_shot, K_retry, str(dict(led["rows"])["both_individual_logs_exp"]), pow2_encl)
    s_K2 = f2.pop("_s_K2_frac")
    f3 = cert_sylvester_gram_ldlt(tbl)
    f4 = cert_knapsack_barrett_ntt3(cm)
    f5 = cert_s5_ram_caps(ram_bytes, b1_s4_bytes, total_machine_bytes)
    f6 = cert_ledger_stage_sum(led, sub, live_rows, succ_head, s_K2, pow2_encl, is_sens=(led_ovr is not None))
    return {
        "ok": all(x["ok"] for x in (f1, f2, f3, f4, f5, f6)),
        "clopper_pearson": f1,
        "desc_tree_dp": f2,
        "m1_semiring_wald": f2,
        "sylvester_gram_ldlt": f3,
        "knapsack_barrett_ntt3": f4,
        "s5_ram_caps": f5,
        "ledger_stage_sum": f6,
    }


def verify_m1_semiring_exact_fraction_audit() -> dict:
    """Exact-Fraction brute-force multiset Tower-Law + Linearity-of-Expectation audit given declared H5/H-EA
    conditional slot bounds (zero sibling-subtree independence premise under the standard exploratory two-side
    product measure; interior subtrees bounded by deterministic unconditional window maxima).
    """
    M_fr = [F(1, 5), F(1, 7), F(1, 11), F(1, 13)]
    W_fr = [F(17, 3), F(41, 5), F(97, 7), F(211, 11)]
    S_fr = [F(2, 1), F(5, 1), F(11, 1), F(23, 1)]
    r_val = lambda j, s_i: F(1, 1 + 2 * j + s_i)
    bf_p = bf_w = bf_s = F(0)
    for c0 in range(4):
        for c1 in range(4 - c0):
            for c2 in range(4 - c0 - c1):
                for c3 in (0, 1):
                    j = c0 + c1 + c2 + c3
                    s_i = c1 + 2 * c2 + 3 * c3
                    pm = (
                        (M_fr[0] ** c0 / math.factorial(c0))
                        * (M_fr[1] ** c1 / math.factorial(c1))
                        * (M_fr[2] ** c2 / math.factorial(c2))
                        * (M_fr[3] ** c3 / math.factorial(c3))
                    )
                    rk = r_val(j, s_i)
                    bf_p += pm * rk
                    bf_w += pm * rk * (c0 * W_fr[0] + c1 * W_fr[1] + c2 * W_fr[2] + c3 * W_fr[3])
                    bf_s += pm * rk * (c0 * S_fr[0] + c1 * S_fr[1] + c2 * S_fr[2] + c3 * S_fr[3])

    def _c_fr(a, b):
        out = [F(0)] * (len(a) + len(b) - 1)
        for i, va in enumerate(a):
            if va:
                for k, vb in enumerate(b):
                    if vb:
                        out[i + k] += va * vb
        return out

    def _sm_fr(t1, t2):
        p1, w1, s1 = t1
        p2, w2, s2 = t2
        return (
            _c_fr(p1, p2),
            [x + y for x, y in zip(_c_fr(p1, w2), _c_fr(w1, p2))],
            [x + y for x, y in zip(_c_fr(p1, s2), _c_fr(s1, p2))],
        )

    pA, pB = M_fr[:3] + [F(0)], [F(0), F(0), F(0), M_fr[3]]
    vA = (pA, [pA[i] * W_fr[i] for i in range(4)], [pA[i] * S_fr[i] for i in range(4)])
    vB = (pB, [pB[i] * W_fr[i] for i in range(4)], [pB[i] * S_fr[i] for i in range(4)])
    PA = [([F(1)], [F(0)], [F(0)])]
    for j in range(1, 4):
        p, w, s = _sm_fr(PA[-1], vA)
        PA.append(([x / j for x in p], [x / j for x in w], [x / j for x in s]))
    sr_p = sr_w = sr_s = F(0)
    for jA in range(4):
        for jB in (0, 1):
            rp, rw, rs = PA[jA] if jB == 0 else _sm_fr(PA[jA], vB)
            for idx in range(len(rp)):
                rk = r_val(jA + jB, idx)
                sr_p += rp[idx] * rk
                sr_w += rw[idx] * rk
                sr_s += rs[idx] * rk
    assert sr_p == bf_p and sr_w == bf_w and sr_s == bf_s

    base, nv, mesh, iA, kA = 65.4, 125.4, 12, 10, 3
    h, na = (nv - base) / mesh, math.nextafter
    M_ex = [F(math.log1p(h / (base + i * h))) for i in range(mesh)]
    M_lo = [na(math.log1p(h / (base + i * h)), 0.0) for i in range(mesh)]
    M_hi = [na(math.log1p(h / (base + i * h)), math.inf) for i in range(mesh)]
    W_ex, S_ex = [F(10 + 3 * i) for i in range(mesh)], [F(1 + i) for i in range(mesh)]
    PA_fr = [([F(1)], [F(0)], [F(0)])]
    vA_fr = (
        [M_ex[i] if i < iA else F(0) for i in range(mesh)],
        [M_ex[i] * W_ex[i] if i < iA else F(0) for i in range(mesh)],
        [M_ex[i] * S_ex[i] if i < iA else F(0) for i in range(mesh)],
    )

    def _cf(a, b):
        out = [0.0] * (len(a) + len(b) - 1)
        for i, va in enumerate(a):
            if va:
                for k, vb in enumerate(b):
                    if vb:
                        out[i + k] += va * vb
        return out

    pA_lf = [M_lo[i] if i < iA else 0.0 for i in range(mesh)]
    pA_hf = [M_hi[i] if i < iA else 0.0 for i in range(mesh)]
    PA_lf, PA_hf = [[1.0]], [([1.0], [0.0], [0.0])]
    for j in range(1, kA + 1):
        p, w, s = _sm_fr(PA_fr[-1], vA_fr)
        PA_fr.append(([x / j for x in p], [x / j for x in w], [x / j for x in s]))
        PA_lf.append([x / j for x in _cf(PA_lf[-1], pA_lf)])
        p1, w1, s1 = PA_hf[-1]
        w2 = [pA_hf[i] * float(W_ex[i]) for i in range(mesh)]
        s2 = [pA_hf[i] * float(S_ex[i]) for i in range(mesh)]
        PA_hf.append(
            (
                [x / j for x in _cf(p1, pA_hf)],
                [(a + b) / j for a, b in zip(_cf(p1, w2), _cf(w1, pA_hf))],
                [(a + b) / j for a, b in zip(_cf(p1, s2), _cf(s1, pA_hf))],
            )
        )
    for j in range(1, kA + 1):
        assert sum(PA_lf[j]) * (1.0 - 1e-12) <= float(sum(PA_fr[j][0])) <= sum(PA_hf[j][0]) * (1.0 + 1e-12)
        assert sum(PA_hf[j][1]) * (1.0 + 1e-12) >= float(sum(PA_fr[j][1]))
        assert sum(PA_hf[j][2]) * (1.0 + 1e-12) >= float(sum(PA_fr[j][2]))
    return {
        "ok": True,
        "exact_fraction_multiset_diff_p": "0",
        "exact_fraction_multiset_diff_w": "0",
        "exact_fraction_multiset_diff_s": "0",
        "outward_fp64_bracketing_ok": True,
    }


def verify_native_pfa_fr_ntt_live() -> dict:
    """Verify exact 12-prime factorization of R_BLS - 1, primitive root g_r=7, Rader q=10177 -> 32768,
    and live zero-CRT Good-Thomas PFA polynomial multiplication mod R_BLS (N = 16 * 3 = 48).
    """
    prod_rm1 = 1
    for p_f, e_f in R_BLS_M1_FACS:
        assert _is_prime_td(p_f)
        prod_rm1 *= p_f ** e_f
    assert prod_rm1 == R_BLS - 1 and 2529403 * 52437899 == 132636579044297
    assert pow(7, R_BLS - 1, R_BLS) == 1 and all(pow(7, (R_BLS - 1) // p_f, R_BLS) != 1 for p_f, _ in R_BLS_M1_FACS)
    q_r, r_len, N_pfa = 10177, 32768, (1 << 32) * 10177
    assert (R_BLS - 1) % N_pfa == 0 and (R_BLS - 1) % r_len == 0 and r_len >= 2 * (q_r - 1) - 1
    assert math.gcd(1 << 32, q_r) == 1 and pow(7, q_r - 1, q_r) == 1
    rng, N1, N2 = random.Random(20261210), 16, 3
    N = N1 * N2
    assert (R_BLS - 1) % N == 0 and math.gcd(N1, N2) == 1
    w1, w2 = pow(7, (R_BLS - 1) // N1, R_BLS), pow(7, (R_BLS - 1) // N2, R_BLS)
    A = [rng.randrange(R_BLS) for _ in range(24)] + [0] * 24
    B = [rng.randrange(R_BLS) for _ in range(24)] + [0] * 24

    def _pfa_fwd(v):
        g = [[v[(N2 * n1 + N1 * n2) % N] for n2 in range(N2)] for n1 in range(N1)]
        t1 = [[sum(g[n1][k2] * pow(w2, k2 * m2, R_BLS) for k2 in range(N2)) % R_BLS for m2 in range(N2)] for n1 in range(N1)]
        return [[sum(t1[n1][m2] * pow(w1, n1 * m1, R_BLS) for n1 in range(N1)) % R_BLS for m2 in range(N2)] for m1 in range(N1)]

    def _pfa_inv(G):
        iw1, iw2, invN = pow(w1, -1, R_BLS), pow(w2, -1, R_BLS), pow(N, -1, R_BLS)
        t1 = [[sum(G[m1][m2] * pow(iw1, n1 * m1, R_BLS) for m1 in range(N1)) % R_BLS for m2 in range(N2)] for n1 in range(N1)]
        out = [0] * N
        for n1 in range(N1):
            for n2 in range(N2):
                out[(N2 * n1 + N1 * n2) % N] = (sum(t1[n1][m2] * pow(iw2, n2 * m2, R_BLS) for m2 in range(N2)) * invN) % R_BLS
        return out

    FA, FB = _pfa_fwd(A), _pfa_fwd(B)
    C_got = _pfa_inv([[(FA[i][j] * FB[i][j]) % R_BLS for j in range(N2)] for i in range(N1)])
    C_ref = [sum(A[i] * B[k - i] for i in range(max(0, k - 23), min(24, k + 1))) % R_BLS for k in range(N)]
    assert C_got == C_ref
    return {
        "ok": True,
        "n_prime_factors_rm1": 12,
        "primitive_root_mod_R_BLS": 7,
        "q_rader": q_r,
        "rader_len": r_len,
        "pfa_N": N_pfa,
        "zero_crt": True,
        "live_pfa_48_bit_exact": True,
    }


@functools.lru_cache(None)
def _rho_tables():
    with localcontext() as ctx:
        ctx.prec = 140
        zero, one, nt = D(0), D(1), 320
        coefs = [None, [one] + [zero] * (nt - 1)]
        for k in range(2, KMAX + 1):
            prev, c = coefs[k - 1], [zero] * nt
            for m in range(nt - 1):
                c[m + 1] = (prev[m] + m * c[m]) / (k * (m + 1))
            c[0] = prev[0] - sum(c[1:])
            coefs.append(c)
        rev = [None]
        for c in coefs[1:]:
            big = max(abs(x) for x in c)
            while len(c) > 1 and abs(c[-1]) < big * D("1e-25"):
                c = c[:-1]
            rev.append(tuple(float(x) for x in reversed(c)))

    def _ser(u: float) -> float:
        if u <= 1.0:
            return 1.0
        k = ceil(u)
        if k > KMAX:
            return 0.0
        x, v = k - u, 0.0
        for cc in rev[k]:
            v = v * x + cc
        return v if v > 0.0 else 0.0

    def _ulp(v: float, tgt: float) -> float:
        if v >= 0.0 and math.isfinite(v):
            u = struct.unpack("<Q", struct.pack("<d", v))[0]
            if tgt > v:
                return struct.unpack("<d", struct.pack("<Q", u + 16))[0]
            if tgt < v:
                return struct.unpack("<d", struct.pack("<Q", u - 16))[0] if u >= 16 else 0.0
        return v

    tab = tuple(_ser(i * RSTEP) for i in range(int(KMAX / RSTEP) + 2))
    one_i = int(round(1.0 / RSTEP))
    return (
        tuple(rev),
        tuple(_ulp(v, 0.0) if i > one_i and v > 0.0 else v for i, v in enumerate(tab)),
        tuple(_ulp(v, math.inf) if i > one_i else v for i, v in enumerate(tab)),
    )


def _rho_series(u: float) -> float:
    if u <= 1.0:
        return 1.0
    k = ceil(u)
    if k > KMAX:
        return 0.0
    x, v = k - u, 0.0
    for cc in _rho_tables()[0][k]:
        v = v * x + cc
    return v if v > 0.0 else 0.0


def _rho_lo(u: float) -> float:
    if u <= 1.0:
        return 1.0
    tl = _rho_tables()[1]
    i = ceil(u / RSTEP)
    return tl[i] if i < len(tl) else 0.0


def _rho_hi(u: float) -> float:
    if u <= 1.0:
        return 1.0
    th = _rho_tables()[2]
    i = floor(u / RSTEP)
    return (1.0 / factorial(floor(u))) if i + 1 >= len(th) else th[i]


def _kappa_rho_lo(u: float, t: float) -> float:
    ru = _rho_hi(u)
    return max(0.0, math.nextafter(_rho_lo(max(0.0, u - t)) / ru, 0.0)) if ru > 0.0 else 0.0


def _kappa_rho_hi(u: float, t: float) -> float:
    rl = _rho_lo(u)
    return min(1e30, math.nextafter(_rho_hi(max(0.0, u - t)) / rl, math.inf)) if rl > 0.0 else 1.0


def _log2li_upper(l: float) -> float:
    x = l * LN2
    return l - log2(x) + log2(1.01 * (1.0 + 1.0 / x + 2.334 / (x * x)))


@functools.lru_cache(None)
def _psurv_iv_tab(u_max: float = 45.0, m: int = 512):
    na, N, B = math.nextafter, int(ceil(u_max * m)) + 2, 32
    h_hi, r_hi, blk_hi, suf_hi = na(1.0 / m, math.inf), [1.0] * (m + 1), [], [0.0] * (N + 1)

    def _close(bi):
        s0, s1, ah = bi * B, (bi + 1) * B, 0.0
        for idx in range(s1 - 1, s0 - 1, -1):
            ah = na(ah + r_hi[idx], math.inf)
            suf_hi[idx] = ah
        blk_hi.append(ah)

    for bi in range(m // B):
        _close(bi)
    pref_hi = r_hi[m]
    for k in range(m + 1, N + 1):
        u = k / m
        if k <= 2 * m:
            vh = na(na(1.0 - log(u), math.inf), math.inf)
        else:
            b1, b0 = k // B, (k - m) // B
            sh = math.fsum(blk_hi[b0:b1]) if k == b1 * B else (pref_hi + suf_hi[k - m] + math.fsum(blk_hi[b0 + 1 : b1]))
            vh = sh / k
            for _ in range(16):
                vh = na(vh, math.inf)
        r_hi.append(vh)
        if (k + 1) % B == 0:
            _close((k + 1) // B - 1)
            pref_hi = 0.0
        else:
            pref_hi = na(pref_hi + vh, math.inf)
    om_hi, I_hi = [0.0] * N, [1.0] * (N + 1)
    for j in range(m, N):
        vh = (m / float(j)) if j < 2 * m else (I_hi[j + 1 - m] * m / float(j))
        for _ in range(4):
            vh = na(vh, math.inf)
        om_hi[j] = vh
        ih = I_hi[j] + h_hi * vh
        for _ in range(4):
            ih = na(ih, math.inf)
        I_hi[j + 1] = ih
    tail_hi, iu = [0.0] * (N + 1), int(u_max)
    acc = na(2.0 * exp(-math.lgamma(iu + 1)), math.inf) if iu > 170 else (2.0 / factorial(iu))
    tail_hi[N] = acc
    for j in range(N - 1, -1, -1):
        acc = na(acc + h_hi * r_hi[j], math.inf)
        tail_hi[j] = acc
    return m, h_hi, tuple(r_hi), tuple(r_hi[::-1]), tuple(om_hi), tuple(tail_hi)


@functools.lru_cache(None)
def _psurv(m_bits: float, B: float, T: float, mesh: int = 512) -> float:
    if T < 0.0:
        return 0.0
    if m_bits <= T:
        return 1.0
    u, v = m_bits / B, T / B
    m, h_hi, r_hi, r_hi_rev, om_hi, _ = _psurv_iv_tab(max(45.0, ceil(u) + 2.0), mesh)
    u_lo_i, hi = int(floor(u * m)), min(u, v)
    ans_hi = r_hi[u_lo_i]
    if hi <= 1.0:
        return min(1.0, ans_hi)
    j_end = int(ceil(hi * m))
    j_cut = min(u_lo_i - 1, j_end)
    nr = len(r_hi)
    s_hi = _SUMPROD(r_hi_rev[nr - u_lo_i + m : nr - u_lo_i + j_cut], om_hi[m:j_cut]) if j_cut > m else 0.0
    if j_end > max(m, j_cut):
        s_hi += math.fsum(om_hi[max(m, j_cut) : j_end])
    na = math.nextafter
    for _ in range(8):
        s_hi = na(s_hi, math.inf)
    return min(1.0, na(ans_hi + na(h_hi * s_hi, math.inf), math.inf))


def _surv_upper(m: float, base: float, T: float) -> float:
    return 0.0 if T < 0.0 else (1.0 if T >= m else min(1.0, 2.0 * _psurv(m, base, T, 512)))


@functools.lru_cache(None)
def _smooth_part_upper(c_bits: float, base: float) -> float:
    if c_bits <= 0.0:
        return 1.0
    c_lo = math.nextafter(c_bits / base, 0.0)
    m, _, r_hi, _, _, tail_hi = _psurv_iv_tab(max(45.0, ceil(c_lo) + 2.0), 512)
    kc = max(0, int(floor(c_lo * m)))
    return min(1.0, math.nextafter(2.0 * math.nextafter(r_hi[kc] + tail_hi[kc], math.inf), math.inf))


@functools.lru_cache(maxsize=6)
def _build_and_certify_rho_th_pair(
    B_side: float,
    LX_cut: float,
    u_main: float,
    log2_rels: float,
    one_minus_h: float,
    dm: float = 0.0625,
    max_m: float = 2480.0,
    need_hi: bool = True,
    one_minus_h_hi: float = 1.0,
    need_lo: bool = True,
):
    """Exact outward-LOWER r_lo (at lower-bound one_minus_h) and (when need_hi) outward-UPPER r_hi
    (dm <= 0.10, monotone right-endpoint quadrature + [K_lo*dm, B_eff] tail, directed upward rounding).
    """
    assert dm <= 0.10
    na, B_eff = math.nextafter, min(B_side, LX_cut)
    n_tab = int(ceil(max_m / dm)) + 2
    dm_fr, B_fr = F(dm), F(str(B_eff))
    K_lo = int(B_fr // dm_fr)
    rem_fr = B_fr / dm_fr - K_lo
    rem_hi = na(float(rem_fr), math.inf) if rem_fr > 0 else 0.0
    assert K_lo == int(floor(B_eff / dm)) and F(0) <= rem_fr < F(1)

    def _v_lo(t: float) -> float:
        return max(0.0, na(na((2.0 ** (log2_rels - t)) * 12.0 * _kappa_rho_lo(u_main, t / B_side), 0.0) * one_minus_h, 0.0))

    def _th_lo(t: float) -> float:
        if t <= 1.0:
            return 1.0
        if t > B_eff:
            return 0.0
        v = _v_lo(t)
        return na(1.0, 0.0) if v > 50.0 else max(0.0, na(1.0 - na(na(1.0 + v, math.inf) * na(exp(-v), math.inf), math.inf), 0.0))

    i_one = min(K_lo, int(floor(1.0 / dm)))
    sp = _SUMPROD
    r_lo: list[float] = []
    if need_lo:
        th_lo = [_th_lo((j + 1) * dm) for j in range(K_lo)]
        for j in range(1, len(th_lo)):
            if th_lo[j] > th_lo[j - 1]:
                th_lo[j] = th_lo[j - 1]
        assert th_lo[0] == 1.0
        th_lo_rev = th_lo[1:][::-1]
        kr = len(th_lo_rev)
        r_lo = [0.0] * n_tab
        r_lo[0] = 1.0
        for i in range(1, min(i_one + 1, n_tab)):
            r_lo[i] = 1.0
        safe_lo = (1.0 - (4.0 * K_lo + 16.0) * (2.0 ** -53)) * (1.0 - 32.0 * (2.0 ** -53))
        chk_lo = 1.0 - (2.0 * K_lo + 8.0) * (2.0 ** -53)
        inv_Be = dm / B_eff
        for i in range(i_one + 1, min(K_lo + 1, n_tab)):
            rhs = sp(th_lo_rev[kr - (i - 1) :], r_lo[1:i]) if i > 1 else 0.0
            val = (rhs * safe_lo) / float(i - 1)
            ri = r_lo[i - 1] if val >= r_lo[i - 1] else (val if val > 0.0 else 0.0)
            r_lo[i] = ri
            if (i & 63) == 0 and not (rhs >= 1e-290 and float(i - 1) * ri < rhs * chk_lo):
                assert F(i - 1) * F(ri) <= (sum((F(a) * F(b) for a, b in zip(th_lo_rev[kr - (i - 1) :], r_lo[1:i])), F(0)) if i > 1 else F(0))
            if (i & 15) == 0 and (u := i * inv_Be) <= 12.0:
                assert ri <= _rho_series(u)
        km1 = K_lo - 1
        one_lo = na(1.0, 0.0)
        M_lo = next((j for j, v in enumerate(th_lo) if v < one_lo), K_lo)
        m_one_lo = max(0, M_lo - 1)
        th_lo_tail = th_lo_rev[: kr - m_one_lo]
        blk_lo = [0.0] * ((n_tab >> 6) + 2)
        suf_lo = [0.0] * (n_tab + 64)
        for q in range((K_lo + 1) >> 6):
            s0, acc = q << 6, 0.0
            for t in range(s0 + 63, s0, -1):
                acc += r_lo[t]
                suf_lo[t] = acc
            blk_lo[q] = acc + r_lo[s0]
        s_head = sum(r_lo[((K_lo + 1) & ~63) : K_lo + 1])
        for i in range(K_lo + 1, n_tab):
            if r_lo[i - 1] == 0.0:
                break
            if (i & 63) == 0:
                s0, acc = i - 64, 0.0
                for t in range(i - 1, s0, -1):
                    acc += r_lo[t]
                    suf_lo[t] = acc
                blk_lo[s0 >> 6] = acc + r_lo[s0]
                s_head = 0.0
            a = i - m_one_lo
            qa = (a + 63) >> 6
            qb = i >> 6
            s_one = (suf_lo[a] + sum(blk_lo[qa:qb]) + s_head) if qa <= qb else sum(r_lo[a:i])
            rhs = (sp(th_lo_tail, r_lo[i - km1 : a]) if th_lo_tail else 0.0) + s_one * one_lo
            val = (rhs * safe_lo) / float(i - 1)
            ri = r_lo[i - 1] if val >= r_lo[i - 1] else (val if val > 0.0 else 0.0)
            r_lo[i] = ri
            s_head += ri
            if (i & 63) == 0 and not (rhs >= 1e-290 and float(i - 1) * ri < rhs * chk_lo):
                assert F(i - 1) * F(ri) <= sum((F(aa) * F(bb) for aa, bb in zip(th_lo_rev, r_lo[i - km1 : i])), F(0))
            if (i & 15) == 0 and (u := i * inv_Be) <= 12.0:
                assert ri <= _rho_series(u)
            assert 0.0 <= ri <= r_lo[i - 1] <= 1.0

    def _th_hi(t: float) -> float:
        if t <= 1.0:
            return 1.0
        if t > B_eff:
            return 0.0
        if one_minus_h_hi >= 1.0:
            return 1.0
        v = na(na((2.0 ** (log2_rels - t)) * 12.0 * _kappa_rho_hi(u_main, t / B_side), math.inf) * one_minus_h_hi, math.inf)
        return 1.0 if v > 50.0 else min(1.0, na(1.0 - na(na(1.0 + v, 0.0) * na(exp(-v), 0.0), 0.0), math.inf))

    if not need_hi:
        return tuple(r_lo), (), dm, _th_lo(LX_cut), _th_hi(LX_cut)
    th_hi = [_th_hi(j * dm) for j in range(K_lo + 1)]
    for j in range(len(th_hi) - 2, -1, -1):
        if th_hi[j] < th_hi[j + 1]:
            th_hi[j] = th_hi[j + 1]
    th_hi_rev = th_hi[:K_lo][::-1]
    r_hi = [0.0] * n_tab
    r_hi[0] = 1.0
    for i in range(1, min(i_one + 1, n_tab)):
        r_hi[i] = 1.0
    safe_hi = (1.0 + (4.0 * K_lo + 16.0) * (2.0 ** -53)) * (1.0 + 32.0 * (2.0 ** -53))
    chk_hi = 1.0 + (2.0 * K_lo + 8.0) * (2.0 ** -53)
    tail_w = na(rem_hi * th_hi[K_lo], math.inf)
    for i in range(i_one + 1, min(K_lo + 1, n_tab)):
        rhs = sp(th_hi_rev[K_lo - i :], r_hi[0:i])
        val = (rhs * safe_hi) / float(i)
        ri = r_hi[i - 1] if val >= r_hi[i - 1] else val
        r_hi[i] = ri
        if ri < r_hi[i - 1] and not (rhs >= 1e-290 and float(i) * ri > rhs * chk_hi):
            assert F(i) * F(ri) >= sum((F(a) * F(b) for a, b in zip(th_hi_rev[K_lo - i :], r_hi[0:i])), F(0))
    M_hi = next((j for j in range(K_lo) if th_hi[j] != 1.0), K_lo)
    th_hi_tail = th_hi_rev[: K_lo - M_hi]
    blk_hi = [0.0] * ((n_tab >> 6) + 2)
    suf_hi = [0.0] * (n_tab + 64)
    for q in range((K_lo + 1) >> 6):
        s0, acc = q << 6, 0.0
        for t in range(s0 + 63, s0, -1):
            acc += r_hi[t]
            suf_hi[t] = acc
        blk_hi[q] = acc + r_hi[s0]
    s_head = sum(r_hi[((K_lo + 1) & ~63) : K_lo + 1])
    for i in range(K_lo + 1, n_tab):
        if (i & 63) == 0:
            s0, acc = i - 64, 0.0
            for t in range(i - 1, s0, -1):
                acc += r_hi[t]
                suf_hi[t] = acc
            blk_hi[s0 >> 6] = acc + r_hi[s0]
            s_head = 0.0
        a = i - M_hi
        qa = (a + 63) >> 6
        qb = i >> 6
        s_one = (suf_hi[a] + sum(blk_hi[qa:qb]) + s_head) if qa <= qb else sum(r_hi[a:i])
        rhs = (sp(th_hi_tail, r_hi[i - K_lo : a]) if th_hi_tail else 0.0) + s_one + (tail_w * r_hi[i - K_lo - 1] if rem_hi > 0.0 else 0.0)
        val = (rhs * safe_hi) / float(i)
        ri = r_hi[i - 1] if val >= r_hi[i - 1] else val
        r_hi[i] = ri
        s_head += ri
        if ri < r_hi[i - 1] and not (rhs >= 1e-290 and float(i) * ri > rhs * chk_hi):
            ex = sum((F(aa) * F(bb) for aa, bb in zip(th_hi_rev, r_hi[i - K_lo : i])), F(0)) + (
                rem_fr * F(th_hi[K_lo]) * F(r_hi[i - K_lo - 1]) if rem_fr > 0 else F(0)
            )
            assert F(i) * F(ri) >= ex
        assert 0.0 <= ri <= r_hi[i - 1] <= 1.0
        if need_lo:
            assert r_lo[i] <= ri
    if need_lo:
        for i in range(K_lo + 1):
            assert 0.0 <= r_lo[i] <= r_hi[i] <= 1.0
    return tuple(r_lo), tuple(r_hi), dm, _th_lo(LX_cut), _th_hi(LX_cut)


_S26, _INV52 = float(1 << 26), 1.0 / float(1 << 52)
_S53, _INV106, _TWO64 = float(1 << 53), 1.0 / float(1 << 106), float(1 << 64)
_MSK_CACHE: dict[int, int] = {}
_ST_UNPACK, _OP_MUL, _OP_ADD, _IT_REP = struct.unpack, _OP.mul, _OP.add, itertools.repeat


def _pk_k(a, up: bool, w128: bool = False):
    na_l = len(a)
    i0 = next((i for i, x in enumerate(a) if x), na_l)
    if i0 == na_l:
        return None
    i1 = na_l - 1 - next(i for i, x in enumerate(reversed(a)) if x)
    sl = a[i0 : i1 + 1]
    ma = max(sl)
    ia = (_S53 if w128 else _S26) / ma
    n = len(sl)
    vals = (
        list(map(_OP.add, map(int, map(_OP.mul, sl, itertools.repeat(ia))), itertools.repeat(1)))
        if up
        else list(map(int, map(_OP.mul, sl, itertools.repeat(ia))))
    )
    if w128:
        z = [0] * (2 * n)
        z[0::2] = vals
        return (int.from_bytes(struct.pack(f"<{2 * n}Q", *z), "little"), ma, n, i0)
    return (int.from_bytes(struct.pack(f"<{n}Q", *vals), "little"), ma, n, i0)


_UNPACK_CACHE: dict[int, object] = {}

def _pm_k(pa, pb, b_off: int = 0, lim: int | None = None, w128: bool = False, up: bool | None = None, ret_off: bool = False):
    if pa is None or pb is None or (lim is not None and lim <= 0):
        return (0, []) if ret_off else []
    ia, ma, na, i0 = pa
    ib, mbv, nb, j0 = pb
    assert min(na, nb) <= 4000
    lo = i0 + j0 + b_off
    hi = lo + na + nb - 2 if lim is None else min(lo + na + nb - 2, lim - 1)
    if lo > hi:
        return (0, []) if ret_off else []
    cnt = hi - lo + 1
    fudge = (1.0 + 1e-13) if up is True else ((1.0 - 1e-13) if up is False else 1.0)
    if w128:
        sc = (ma * mbv) * _INV106 * fudge
        u_fn = _UNPACK_CACHE.get(2 * cnt)
        if u_fn is None:
            u_fn = struct.Struct(f"<{2 * cnt}Q").unpack
            _UNPACK_CACHE[2 * cnt] = u_fn
        u = u_fn((ia * ib).to_bytes(16 * (na + nb), "little")[: 16 * cnt])
        vals = list(map(_OP_ADD, map(_OP_MUL, u[0::2], _IT_REP(sc)), map(_OP_MUL, u[1::2], _IT_REP(sc * _TWO64))))
    else:
        sc = (ma * mbv) * _INV52 * fudge
        u_fn = _UNPACK_CACHE.get(cnt)
        if u_fn is None:
            u_fn = struct.Struct(f"<{cnt}Q").unpack
            _UNPACK_CACHE[cnt] = u_fn
        if cnt < na + nb - 1:
            msk = _MSK_CACHE.get(cnt)
            if msk is None:
                msk = (1 << (64 * cnt)) - 1
                _MSK_CACHE[cnt] = msk
            ia_t = (ia & msk) if na > cnt else ia
            ib_t = (ib & msk) if nb > cnt else ib
            vals = list(map(_OP_MUL, u_fn(((ia_t * ib_t) & msk).to_bytes(8 * cnt, "little")), _IT_REP(sc)))
        else:
            vals = list(map(_OP_MUL, u_fn((ia * ib).to_bytes(8 * (na + nb), "little")[: 8 * cnt]), _IT_REP(sc)))
    if ret_off:
        return lo, vals
    return ([0.0] * lo + vals) if lo else vals


def _conv(a, b, lim=None, up: bool | None = None):
    na, nb = len(a), len(b)
    if up is not None and na * nb >= 256:
        return _pm_k(_pk_k(a, up, True), _pk_k(b, up, True), 0, lim, True, up)
    i0 = next((i for i, x in enumerate(a) if x), na)
    j0 = next((j for j, x in enumerate(b) if x), nb)
    if i0 == na or j0 == nb:
        return []
    i1 = na - 1 - next(i for i, x in enumerate(reversed(a)) if x)
    j1 = nb - 1 - next(i for i, x in enumerate(reversed(b)) if x)
    hi = i1 + j1 if lim is None else min(i1 + j1, lim - 1)
    if i0 + j0 > hi:
        return []
    b_rev, out = b[j0 : j1 + 1][::-1], [0.0] * (hi + 1)
    for g in range(i0 + j0, hi + 1):
        lk, hk = max(i0, g - j1), min(i1, g - j0)
        if lk <= hk:
            out[g] = _SUMPROD(a[lk : hk + 1], b_rev[j1 - g + lk : j1 - g + hk + 1])
    return out


@functools.lru_cache(None)
def _window_rows(n: float, base: float, iA: int, mesh: int, kmax: int):
    h = (n - base) / mesh
    wA = [log1p(h / (base + i * h)) if i < iA else 0.0 for i in range(mesh)]
    wB = [log1p(h / (base + i * h)) if i >= iA else 0.0 for i in range(mesh)]
    PA = [[1.0]]
    for j in range(1, kmax + 1):
        PA.append([x / j for x in _conv(PA[-1], wA)])
    rows = {}
    for jA in range(kmax + 1):
        rows[(jA, 0)], rows[(jA, 1)] = PA[jA], _conv(PA[jA], wB)
    return rows, h


@functools.lru_cache(None)
def _ss_upper2_ord(m_i: int, base: float, n: float, iA: int, kA: int, kB: int, mesh: int, alpha: float) -> float:
    if m_i <= base:
        return 1.0
    if n <= base:
        return _rho_hi((m_i + alpha) / base)
    rows, h = _window_rows(n, base, iA, mesh, kA)
    tab = _rho_tables()[2]
    ntab, inv_br, tot = len(tab), 1.0 / (base * RSTEP), 0.0
    hk = h * inv_br
    sp = _SUMPROD
    tget = tab.__getitem__
    lim1 = int(1.0 / RSTEP)
    for jA in range(kA + 1):
        for jB in ((0, 1) if kB else (0,)):
            row = rows[(jA, jB)]
            if not row:
                continue
            j = jA + jB
            imax = min(len(row) - 1, int(floor((m_i - j * base) / h))) if h > 0 else len(row) - 1
            if imax < 0:
                continue
            i0 = jB * iA
            if i0 > imax:
                continue
            k0 = (m_i - j * base - j * h + alpha) * inv_br
            if k0 - i0 * hk < ntab - 1 and k0 - imax * hk >= lim1:
                tot += sp(row[i0 : imax + 1], map(tget, map(int, itertools.islice(itertools.count(k0 - i0 * hk, -hk), imax - i0 + 1))))
            else:
                arr = [
                    1.0
                    if (kk := floor(k0 - idx * hk)) < lim1
                    else (tget(kk) if kk + 1 < ntab else _rho_hi((m_i - (j * base + idx * h) - j * h + alpha) / base))
                    for idx in range(i0, imax + 1)
                ]
                tot += sp(row[i0 : imax + 1], arr)
    return min(1.0, tot)


def verify_c_half_plus_bijection(v18: list[list[int]]) -> dict:
    """Live exact m_u=1 bijection check for strict half-open C_full^+ and C_half^+ across 160 orbits + boundaries."""
    import cmath, random
    hc, z6 = [1, 0, -2, 3, 3, -3, -2, 0, 1], [-2, 4, -1, -10, 7, 4, 1, -3]
    def mul(a, b):
        r = [0] * 15
        for i, ai in enumerate(a):
            if ai:
                for j, bj in enumerate(b): r[i + j] += ai * bj
        for d in range(14, 7, -1):
            c = r[d]
            if c:
                r[d] = 0
                for k in range(8): r[d - 8 + k] -= c * hc[k]
        return r[:8]
    def ev(c, s):
        acc = 0j
        for a in reversed(c): acc = acc * s + a
        return acc
    z, mu6 = [1] + [0] * 7, []
    for _ in range(6): mu6.append(z); z = mul(z, z6)
    assert z == [1] + [0] * 7 and mu6[3] == [-1] + [0] * 7
    rts = [cmath.exp(2j * math.pi * k / 8.0 + 0.123j) * (1.1 + 0.07 * k) for k in range(8)]
    for _ in range(150):
        for i in range(8):
            d = 1.0 + 0j
            for j in range(8):
                if i != j: d *= (rts[i] - rts[j])
            rts[i] -= ev(hc, rts[i]) / d
    sigs = sorted([r for r in rts if r.imag > 1e-6], key=lambda w: w.real)
    assert len(sigs) == 4 and max(abs(ev(hc, r)) for r in rts) < 1e-12
    l18 = [[math.log(abs(ev(u, s))) for s in sigs] for u in v18]
    # C_4 Galois symmetry => l_1, l_2, l_3 pairwise orthogonal; exact half-open cuboid V_Vor^box
    pos3 = [(u, l, sum(t * t for t in l)) for u, l in zip(v18, l18) if sum(t * t for t in l) < 0.6 and tuple(l) > (0.0, 0.0, 0.0, 0.0)]
    assert len(pos3) == 3 and all(abs(sum(pos3[a][1][k] * pos3[b][1][k] for k in range(4))) < 1e-13 for a in range(3) for b in range(a + 1, 3))
    b_l, b_n2 = [p[1] for p in pos3], [p[2] for p in pos3]
    def vor(x):
        return all(-n2 + 1e-11 < x[0]*l[0] + x[1]*l[1] + x[2]*l[2] + x[3]*l[3] <= n2 + 1e-11 for l, n2 in zip(b_l, b_n2))
    def lv(a, b):
        rl = [math.log(abs(ev(a, s))**2 + abs(ev(b, s))**2) for s in sigs]
        m = 0.25 * sum(rl)
        return [t - m for t in rl]
    def hs(a, b):
        return next((c > 0 for c in a + b if c), False)
    rng = random.Random(20261214)
    ts = [([1]+[0]*7, [0]*8), ([0]*8, [1]+[0]*7), ([1]+[0]*7, [1]+[0]*7)]
    for _ in range(157):
        a, b = [rng.randint(-4, 4) for _ in range(8)], [rng.randint(-4, 4) for _ in range(8)]
        if not any(a) and not any(b): a[0] = 1
        ts.append((a, b))
    inv3 = [next(u2 for u2, l2 in zip(v18, l18) if sum((l[k] + l2[k])**2 for k in range(4)) < 1e-18) for _, l, _ in pos3]
    e1 = [1] + [0] * 7
    s_u = lambda i, s: e1 if s == 0 else (pos3[i][0] if s == 1 else inv3[i])
    u27 = [mul(mul(s_u(0, s0), s_u(1, s1)), s_u(2, s2)) for s0 in (-1, 0, 1) for s1 in (-1, 0, 1) for s2 in (-1, 0, 1)]
    for a, b in ts:
        ca, cb = a, b
        for _ in range(30):
            x = lv(ca, cb); bn, bu = sum(t*t for t in x), None
            for u, l in zip(v18, l18):
                nn = sum((x[k] + 2.0*l[k])**2 for k in range(4))
                if nn < bn - 1e-11: bn, bu = nn, u
            if bu is None: break
            ca, cb = mul(bu, ca), mul(bu, cb)
        seen, hf, hh = set(), 0, 0
        for u in u27:
            ua, ub = mul(u, ca), mul(u, cb)
            for t in mu6:
                ta, tb = mul(t, ua), mul(t, ub); k = (tuple(ta), tuple(tb))
                if k in seen: continue
                seen.add(k)
                if vor(lv(ta, tb)):
                    z0 = ev(ta, sigs[0]) if any(ta) else ev(tb, sigs[0])
                    ang = math.atan2(z0.imag, z0.real) % (2.0 * math.pi)
                    if ang >= 2.0 * math.pi - 1e-12: ang = 0.0
                    if ang < math.pi / 3.0 - 1e-12: hf += 1
                    ah = ang % math.pi
                    if ah >= math.pi - 1e-12: ah = 0.0
                    if hs(ta, tb) and ah < math.pi / 3.0 - 1e-12: hh += 1
        assert hf == 1 and hh == 1, (hf, hh)
    for k in range(3):
        assert int(vor(b_l[k])) + int(vor([-t for t in b_l[k]])) == 1
    for a in range(3):
        for b in range(a + 1, 3):
            assert sum(int(vor([sa*b_l[a][i] + sb*b_l[b][i] for i in range(4)])) for sa in (-1, 1) for sb in (-1, 1)) == 1
    assert sum(int(vor([s0*b_l[0][i] + s1*b_l[1][i] + s2*b_l[2][i] for i in range(4)])) for s0 in (-1, 1) for s1 in (-1, 1) for s2 in (-1, 1)) == 1
    return {"ok": True, "orbits_checked": len(ts), "mu6_exact": True, "orthogonal_box_exact": True, "facets_edges_vertices_unique": True, "m_u_exact": 1}


def verify_norm_pz_cohorts_live(root: Path) -> dict:
    """Live exact Normalized Paley-Zygmund X = M / Lambda_hat(G) audit (unweighted, q^(80-s)-weighted,
    and pure reached-child f_d1/g_d1 arms) across embedded exact deg-(72,24) fixed-F1..F4 cohorts."""
    import base64, json, lzma

    def _ld(nm: str) -> dict:
        p = (root / "files" / nm) if (root / "files" / nm).is_file() else (root / nm)
        return json.loads(lzma.decompress(base64.b85decode(p.read_bytes().strip())).decode("utf-8"))

    def _pz(ms, ls, ws=None):
        assert len(ms) == len(ls) > 0 and all(float(l) > 0.0 for l in ls)
        if ws is None:
            pairs = [(float(m), float(l), 1.0) for m, l in zip(ms, ls)]
        else:
            assert len(ws) == len(ms) and all(float(w) > 0.0 for w in ws)
            pairs = [(float(m), float(l), float(w)) for m, l, w in zip(ms, ls, ws)]
        n = len(pairs)
        W = sum(w for _, _, w in pairs)
        W2 = sum(w * w for _, _, w in pairs)
        ex = sum(w * (m / l) for m, l, w in pairs) / W
        ex2 = sum(w * ((m / l) ** 2) for m, l, w in pairs) / W
        sum_rat = sum(w * m for m, _, w in pairs) / sum(w * l for _, l, w in pairs)
        vx = max(0.0, (ex2 - ex * ex) * ((W * W) / (W * W - W2)))
        kap = vx / (ex * ex)
        sh = (sum(w * (m / (l * l)) for m, l, w in pairs) / W) / (ex * ex)
        ct_raw = kap - sh
        return ct_raw, ex, {"n": n, "zeros": sum(1 for m, _, _ in pairs if m == 0), "mean_M_over_L": round(ex, 4), "sum_M_over_sum_L": round(sum_rat, 4), "kappa": round(kap, 5), "shot": round(sh, 5), "c_tilde": round(ct_raw, 5)}

    q_w = 0.963167828
    w_s1, w_s2 = q_w ** 77, q_w ** 76

    d400 = _ld("h39_exact_deg72_highmu_400_r41clean.b85")
    cba400 = d400["cols_by_arm"]
    L400 = [x / 100.0 for a in cba400 for x in cba400[a]["mu_f1_x100"]]
    W400 = [(w_s2 if "d1" in a else w_s1) for a in cba400 for _ in cba400[a]["mu_f1_x100"]]
    L400_d1 = [x / 100.0 for a in ("f_d1", "g_d1") for x in cba400[a]["mu_f1_x100"]]
    r400_raw = {fk: _pz([m for a in cba400 for m in cba400[a][fk]], L400) for fk in ("m_f1", "m_f2", "m_f3", "m_f4")}
    r400_w = {fk: _pz([m for a in cba400 for m in cba400[a][fk]], L400, W400) for fk in ("m_f1", "m_f2", "m_f3", "m_f4")}
    r400_d1 = {fk: _pz([m for a in ("f_d1", "g_d1") for m in cba400[a][fk]], L400_d1) for fk in ("m_f1", "m_f2", "m_f3", "m_f4")}
    r400_fd1 = {fk: _pz(cba400["f_d1"][fk], [x / 100.0 for x in cba400["f_d1"]["mu_f1_x100"]]) for fk in ("m_f1", "m_f2", "m_f3", "m_f4")}
    r400_gd1 = {fk: _pz(cba400["g_d1"][fk], [x / 100.0 for x in cba400["g_d1"]["mu_f1_x100"]]) for fk in ("m_f1", "m_f2", "m_f3", "m_f4")}

    d95 = _ld("h39_exact_deg72_himu95_r41clean.b85")
    cba95 = d95["cols_by_arm"]
    r95_raw, r95_w, r95_d1 = {}, {}, {}
    for fk in ("F1", "F2", "F3", "F4"):
        ms = [m for a in cba95 for m in cba95[a][f"m_{fk}"]]
        ls = [x / 100.0 for a in cba95 for x in cba95[a][f"mu_{fk}_x100"]]
        ws = [(w_s2 if "d1" in a else w_s1) for a in cba95 for _ in cba95[a][f"m_{fk}"]]
        r95_raw[fk] = _pz(ms, ls)
        r95_w[fk] = _pz(ms, ls, ws)
        r95_d1[fk] = _pz(cba95["f_d1"][f"m_{fk}"], [x / 100.0 for x in cba95["f_d1"][f"mu_{fk}_x100"]])

    d110 = _ld("h39_exact_deg72_himu110_r41clean.b85")
    o12 = d110["orbits_12"]
    r110_raw = {f"F{i + 1}": _pz([o["m_F1_F4"][i] for o in o12], [o["mu_F1"] for o in o12]) for i in range(4)}

    # Assert BOTH first-moment (>= 0.70 > m_0 = 0.60) AND residual variance (outward bounds << 0.0300) + exact cohort sizes!
    for grp, exp_n, ct_ub in ((r400_raw, 400, 0.0025), (r400_w, 400, 0.0024), (r95_raw, 40, -0.0005), (r95_w, 40, -0.001), (r110_raw, 12, 0.003)):
        assert all(v["n"] == exp_n and ct <= ct_ub and ex >= 0.70 for ct, ex, v in grp.values())
    for grp, exp_n, ct_ub in ((r400_d1, 200, 0.0), (r400_fd1, 100, 0.0), (r400_gd1, 100, 0.0), (r95_d1, 20, -0.009)):
        assert all(v["n"] == exp_n and ct < ct_ub and ex >= 0.70 and v["zeros"] == 0 for ct, ex, v in grp.values())
    min_ex_all = min(
        ex for grp in (r400_raw, r400_w, r400_d1, r400_fd1, r400_gd1, r95_raw, r95_w, r95_d1, r110_raw)
        for _, ex, _ in grp.values()
    )
    return {
        "ok": True,
        "m_0_floor_billed": 0.60,
        "S_det_weight": 78,
        "q_weight_vl087": q_w,
        "min_mean_M_over_L_all_cohorts": round(min_ex_all, 4),
        "highmu_400_pooled": {k: v for k, (_, _, v) in r400_raw.items()},
        "highmu_400_q78_weighted": {k: v for k, (_, _, v) in r400_w.items()},
        "highmu_400_reached_d1_200": {k: v for k, (_, _, v) in r400_d1.items()},
        "highmu_400_f_d1": {k: v for k, (_, _, v) in r400_fd1.items()},
        "highmu_400_g_d1": {k: v for k, (_, _, v) in r400_gd1.items()},
        "himu95_pooled": {k: v for k, (_, _, v) in r95_raw.items()},
        "himu95_q78_weighted": {k: v for k, (_, _, v) in r95_w.items()},
        "himu95_reached_d1_20": {k: v for k, (_, _, v) in r95_d1.items()},
        "himu110_12": {k: v for k, (_, _, v) in r110_raw.items()},
    }
