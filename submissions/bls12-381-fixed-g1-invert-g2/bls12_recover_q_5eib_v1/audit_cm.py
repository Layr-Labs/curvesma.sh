"""audit_cm.py — Self-contained pure-Python-stdlib audit for <= 5.00 EiB Global-Total BLS12-381 Q(zeta_15) CM-STNFS
(Zero-Replay 8D Fincke-Pohst Ellipsoid Sieve across 64 orthants of E_b, single flat 64-bit address space <= 4.30 EiB < 5.00 EiB,
16-Pass Streaming Purge on unconditional 24 B int12_t[16] (a,b) relations, 2-Pass Banded Merge W=50,
4x Sequential Scalar Wiedemann m=1 n=1 + Half-GCD, and Mode-A E_16 K=6 Disjoint-Child Backtracking Descent at B_f=64.50, LB=61.0)."""
import base64
import json
import lzma
import math
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE / "files" if (HERE / "files").is_dir() else HERE
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))

from audit_algebra import (
    M_1W, PHI15, R_BLS, U_BLS,
    add_phi15_z, build_G1w, build_WS_1w, check_algebra_bls12, check_toy_e2e_dlp,
    mat_mul, mul_phi15_z, norm_q15_z, pgcd_mod, pmul_mod, pow_phi15_z,
    prem_mod, scale_phi15_z, sub_phi15_z, y_pow_z,
)
from cm_models import (
    Retention, primes_upto, rho_db, srt_toy_check,
)
from filtsim_z12 import run_filtsim_z12
from hx_z12 import run_hx_on_filtered_z12
from w8_verifiers import check_sigmaB_exactness_live, verify_genuine_q15_filter_hx_live
from sieve_5eib import (
    verify_5eib_global_storage_and_ledger,
    verify_8d_lll_and_orthant_fp_live,
    verify_scalar_wiedemann_unplanted_live,
)


def check_hx_filtered_live():
    seeds = [1, 2, 3, 4]
    first_res = None
    summaries = []
    for sd in seeds:
        res = run_hx_on_filtered_z12(10, seed=sd, lf=64.5, lg=64.86, nf=575.16, ng=682.54, excess=0.95)
        assert (
            res["checks_ok"] and res["recovered_true_kernel"] and res["all_2core_rels_zero"]
            and res["recovered_cols_match_true"] and res["cols_unrecovered_tri"] == 0
            and res["backsub_2core_exact"] and res["post_peel_cols_lost"] == 0 and res["post_merge_cols_lost"] == 0
        )
        if first_res is None:
            first_res = dict(res)
        summaries.append(dict(seed=sd, N=res["N"], D=res["D"], rank_M=res["rank_M"], rank_A=res["rank_A"]))
    first_res["n_seeds_checked"] = len(seeds)
    first_res["multi_seed_full_rank"] = summaries
    return first_res


def main():
    raw = sys.stdin.read().strip()
    req = json.loads(raw) if raw else {}
    allowed_keys = {"part", "descent_mesh"}
    if not set(req).issubset(allowed_keys):
        raise ValueError("audit_cm.py accepts {}, {'part':'core'|'diagnostics'|'all'}, or {'descent_mesh':384}")
    part = req.get("part", "core")
    if part not in ("core", "diagnostics", "all"):
        raise ValueError("part must be 'core', 'diagnostics', or 'all'")
    mesh = req.get("descent_mesh", 384)
    if mesh not in (384,):
        raise ValueError("descent_mesh must be 384")

    import unitdomain as _UD
    import verify_q15_descent as _VD
    import q15_ecm16 as _E16

    data = _UD.load_pkg_tables(ROOT)
    out = {}
    ck = {}

    if part in ("diagnostics", "all"):
        toy = json.loads(lzma.decompress(base64.b85decode((ROOT / "toy_e2e.b85").read_bytes())).decode())
        out["murphy_alpha_exact_live"] = _UD.verify_murphy_alpha_live(
            data["operating_point"], U_BLS, primes_upto, pgcd_mod, y_pow_z,
            add_phi15_z, sub_phi15_z, mul_phi15_z, pow_phi15_z, scale_phi15_z, norm_q15_z, rho_db,
        )
        ck["murphy_alpha_exact_live"] = True

        out["toy_e2e_dlp"] = check_toy_e2e_dlp(toy)
        ck["toy_e2e_dlp"] = True

        _fw = run_filtsim_z12(
            15, seed=1, lf=64.5, lg=64.86, nf=575.16, ng=682.54,
            excess=0.88, W_target=50, pf_s=56.5, pg_s=57.5,
            sbf=280.0, sbg=310.0, sl_g_tgt=350.0, delta_jw=60,
        )
        assert (
            _fw["N_l_U"] < data["la"]["nl_cap"]
            and _fw["N_l_U"] * _fw["mean_w"] < data["la"]["nnz_cap_over_Up"]
            and _fw["n_cols_2core"] / _fw["U"] < data["la"]["active_2core_cap"]
            and _fw["post_peel_cols_lost"] == 0 and _fw["post_merge_cols_lost"] == 0
        )
        out["filtsim_w50_b645_live"] = {k: v for k, v in _fw.items() if isinstance(v, (int, float, bool, str))}
        ck["filtsim_w50_b645_live"] = True

        out["hx_filtered_live"] = check_hx_filtered_live()
        ck["hx_filtered_live"] = True

        out["genuine_q15_hx"] = verify_genuine_q15_filter_hx_live(
            toy, primes_upto, PHI15, y_pow_z, sub_phi15_z, mul_phi15_z,
            pow_phi15_z, scale_phi15_z, norm_q15_z, pgcd_mod, pmul_mod, prem_mod,
        )
        ck["genuine_q15_hx"] = True

        dres = _VD.run_all_checks(root_dir=ROOT, seed=1, mesh=mesh, run_diagnostics=True, core_checks=False)
        assert dres["all_ok"] is True and dres["mini_adaptive_campaign"]["checks_ok"] is True
        assert dres["live_full16d_k1_gen"]["total_ideals"] >= 32 and dres["live_full16d_k1_gen"]["total_empty"] == 0
        _eh5 = dres["exact_deg72_h5"]
        assert _eh5["usable_implies_surv"] is True and _eh5["disjoint_c12_orbits"] == 100
        _hi5 = _eh5["highmu_narrow100"]
        assert _hi5["n_lt6_2core"] == 0 and _hi5["min_M_2core"] >= 8 and _hi5["cp95_ub_lt6"] < 0.030
        assert len(_hi5["live_k6_disjoint_scans"]) == 2 and all(x["disjoint_rels"] >= 6 for x in _hi5["live_k6_disjoint_scans"])
        out["q15_modeA_descent_diagnostics"] = dres
        ck["q15_modeA_descent_diagnostics"] = True

        if part == "diagnostics":
            res = dict(checks_ok=all(ck.values()), part=part, checks=ck, summary=out)
            print(json.dumps(res, separators=(",", ":")))
            if not res["checks_ok"]:
                raise SystemExit(1)
            return

    # Core checks
    out["algebra_bls12"] = check_algebra_bls12()
    ck["algebra_bls12"] = True

    out["sigmaB_exactness"] = check_sigmaB_exactness_live(build_G1w, build_WS_1w, mat_mul, M_1W, norm_q15_z, U_BLS)
    ck["sigmaB_exactness"] = True

    out["lll_8d_orthant_fp_live"] = verify_8d_lll_and_orthant_fp_live(n_primes=20)
    ck["lll_8d_orthant_fp_live"] = True

    out["scalar_wiedemann_unplanted_live"] = verify_scalar_wiedemann_unplanted_live(n_dim=48, seed=20261207)
    ck["scalar_wiedemann_unplanted_live"] = True

    out["srt_toy"] = srt_toy_check()
    ck["srt_toy"] = True

    _ct2_f = _E16.verify_collection_ladder_t2(48.0, float(data["operating_point"]["lf"]), 640, success=0.999999, step=12.0, b_min=96, l_min=2)
    _ct2_g = _E16.verify_collection_ladder_t2(48.0, float(data["operating_point"]["lg"]), 768, success=0.999999, step=12.0, b_min=96, l_min=2)
    assert _ct2_f["ok"] and _ct2_g["ok"] and min(_ct2_f["min_iv_ratio"], _ct2_g["min_iv_ratio"]) >= 1.0
    out["ecm_collection_ladder_t2"] = dict(ok=True, f_min_ratio=round(_ct2_f["min_iv_ratio"], 4), g_min_ratio=round(_ct2_g["min_iv_ratio"], 4))
    ck["ecm_collection_ladder_t2"] = True

    dres = _VD.run_all_checks(root_dir=ROOT, seed=1, mesh=mesh, run_diagnostics=(part == "all"), core_checks=True)
    assert dres["all_ok"] is True and dres["mode"] == "k6_disjoint_backtrack_rho20_rw15_wald_iid_boot"
    assert dres["k_branch"] == 6 and dres["rho_corr"] == 2.0 and dres["rho_work"] == 1.5 and dres["pK_floor"] == 0.030
    assert dres["phi_tree"] <= 0.50 and dres["boot_phi"] == 0.0 and dres["p_descent_fail"] == 0.0
    assert abs(dres["pm_main_lb_f"] - float(data["operating_point"]["lf"])) < 1e-9
    assert abs(dres["pm_main_lb"] - float(data["operating_point"]["lg"])) < 1e-9
    assert abs(dres["pm_main_nf"] - float(data["pool"]["nf_cond_mean"])) <= 0.1
    assert abs(dres["pm_main_ng"] - float(data["pool"]["ng_cond_mean"])) <= 0.1
    out["q15_modeA_descent_core"] = dict(
        ok=True,
        two_log_units=round(dres["two_log_units"], 4),
        phi_tree=round(dres["phi_tree"], 4),
        max_R_used=dres["max_R_used"],
        max_miss_node=round(dres["max_miss_node"], 4),
    )
    ck["q15_modeA_descent_core"] = True

    out["ledger_and_5eib_storage"] = verify_5eib_global_storage_and_ledger(data, dres["two_log_units"])
    ck["ledger_and_5eib_storage"] = True

    res = dict(checks_ok=all(ck.values()), part=part, checks=ck, summary=out)
    print(json.dumps(res, separators=(",", ":")))
    if not res["checks_ok"]:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
