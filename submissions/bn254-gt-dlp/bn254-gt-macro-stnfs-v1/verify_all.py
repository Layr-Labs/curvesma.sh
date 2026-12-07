#!/usr/bin/env python3
"""
bn254-gt-macro-stnfs-v1: Credential-Free Pure-Stdlib Experiment Runner (Docker Entrypoint).

Reads JSON request from stdin:
  {"part": "default" | "algebra" | "sieve" | "lll" | "la" | "descent" | "mini_dlp" | "sensitivity" | "ablation"}
Writes structured JSON verification output to stdout.
"""
import importlib.util
import json
import sys
import time
from pathlib import Path


def _load_modules():
    base = Path("/snapshot/files")
    if not base.is_dir():
        base = Path(__file__).resolve().parent
    spec_a = importlib.util.spec_from_file_location("algebra_and_checks", base / "algebra_and_checks.py")
    alg = importlib.util.module_from_spec(spec_a)
    spec_a.loader.exec_module(alg)
    spec_m = importlib.util.spec_from_file_location("model_bn254_macro", base / "model_bn254_macro.py")
    mod = importlib.util.module_from_spec(spec_m)
    spec_m.loader.exec_module(mod)
    return alg, mod, base


def main():
    t0 = time.time()
    alg, mod, base = _load_modules()
    raw = sys.stdin.read().strip()
    req = json.loads(raw) if raw else {"part": "default"}
    part = req.get("part", "default")
    data = mod.load_data(base)

    if part == "default":
        gt_bridge = alg.verify_bn254_gt_bridge()
        algebra = alg.verify_algebra_and_jointvor()
        ret_g_live = mod.verify_live_retention(B_b=data["operating_point"]["lf"], nb=460.0, sl_eff=80.5)
        ret_ok = ret_g_live >= data["operating_point"]["ret_g_exact"]
        ledger = mod.compute_ledger(base_dir=base, exact_stage4=True)
        lll = alg.verify_pure_int_lll_live(n_trials=3)
        sieve = alg.verify_flat_b_e3_live()
        la = alg.verify_trimmed_gram_rank_live(n_trials=4, N=44)
        mini_dlp = alg.verify_mini_gt_dlp_e2e()
        h3_25 = data["h3_ladder_64_5"][-1]
        h3_ok = (h3_25["max_nc_U"] < 5.0e-7) and (h3_25["max_nr_U"] < 3.5e-6)
        e3_ok = all(r["missed"] == 0 for r in data["e3_calibration"])
        all_ok = (
            gt_bridge["ok"]
            and algebra["ok"]
            and ret_ok
            and ledger["ok"]
            and lll["ok"]
            and sieve["ok"]
            and la["ok"]
            and mini_dlp["ok"]
            and h3_ok
            and e3_ok
        )
        out = {
            "part": "default",
            "all_ok": all_ok,
            "elapsed_sec": round(time.time() - t0, 3),
            "gt_bridge": gt_bridge,
            "algebra": algebra,
            "live_retention_ret_g": round(ret_g_live, 6),
            "live_retention_ge_model": ret_ok,
            "ledger": ledger,
            "pure_int_lll_live": lll,
            "flat_b_e3_live": sieve,
            "trimmed_gram_rank_live": la,
            "mini_gt_dlp_e2e": mini_dlp,
            "stored_h3_25_below_caps": h3_ok,
            "stored_e3_all_zero_missed": e3_ok,
            "scope": (
                "Full BN254 algebra/GT-bridge/6-facet JointVor/CRT-SM/NTT3 proofs, "
                "first-principles 15-row ledger & 64-bit per-node storage parity, "
                "live small-scale Pure-Int 12D LLL, flat-b E3 zero-missed-hit, "
                "planted 1D-kernel 1.15N Trimmed Gram rank, and miniature end-to-end DLP. "
                "Does not execute a production-scale BN254 DLP attack."
            ),
        }
    elif part == "algebra":
        gt_bridge = alg.verify_bn254_gt_bridge()
        algebra = alg.verify_algebra_and_jointvor()
        out = {"part": part, "all_ok": gt_bridge["ok"] and algebra["ok"], "gt_bridge": gt_bridge, "algebra": algebra}
    elif part == "sieve":
        sieve = alg.verify_flat_b_e3_live()
        ret_g_live = mod.verify_live_retention(B_b=data["operating_point"]["lf"])
        e3_ok = all(r["missed"] == 0 for r in data["e3_calibration"])
        out = {
            "part": part,
            "all_ok": sieve["ok"] and e3_ok and (ret_g_live >= data["operating_point"]["ret_g_exact"]),
            "flat_b_e3_live": sieve,
            "live_retention_ret_g": round(ret_g_live, 6),
            "e3_calibration_summary": data["e3_calibration"],
        }
    elif part == "lll":
        lll = alg.verify_pure_int_lll_live(n_trials=6)
        out = {"part": part, "all_ok": lll["ok"], "pure_int_lll_live": lll, "arm64_lll_benchmarks": {
            "band2_avg_ir": data["arm64_kernels"]["pure_int_lll_12_band2_avg_ir"],
            "band2_max_ir": data["arm64_kernels"]["pure_int_lll_12_band2_max_ir"],
            "band2_cap_ir": data["arm64_kernels"]["pure_int_lll_12_band2_cap_ir"],
            "boot_avg_ir": data["arm64_kernels"]["homotopy_boot_lll_12_avg_ir"],
            "boot_max_ir": data["arm64_kernels"]["homotopy_boot_lll_12_max_ir"],
            "boot_cap_ir": data["arm64_kernels"]["homotopy_boot_lll_12_cap_ir"],
        }}
    elif part == "la":
        la = alg.verify_trimmed_gram_rank_live(n_trials=8, N=52)
        h3 = data["h3_ladder_64_5"]
        h3_ok = (h3[-1]["max_nc_U"] < 5.0e-7) and (h3[-1]["max_nr_U"] < 3.5e-6)
        out = {
            "part": part,
            "all_ok": la["ok"] and h3_ok,
            "trimmed_gram_rank_live": la,
            "h3_ladder_64_5": h3,
            "planted_kernel_rank_mod_q": data["planted_kernel_rank_mod_q"],
        }
    elif part == "descent":
        ledger = mod.compute_ledger(base_dir=base, exact_stage4=True)
        st4 = ledger["stage4"]
        out = {
            "part": part,
            "all_ok": ledger["ok"] and (st4["mu_min"] >= 500.0) and (st4["phi_knap"] < 0.45),
            "stage4_live": st4,
            "gates_opt": data["stage4"]["gates_opt"],
        }
    elif part == "mini_dlp":
        mini = alg.verify_mini_gt_dlp_e2e()
        out = {"part": part, "all_ok": mini["ok"], "mini_gt_dlp_e2e": mini}
    elif part == "sensitivity":
        sens = mod.run_sensitivity(base_dir=base)
        out = {"part": part, "all_ok": sens["ok"], "sensitivity": sens}
    elif part == "ablation":
        abl = mod.run_ablation(base_dir=base)
        out = {"part": part, "all_ok": abl["ok"], "ablation": abl}
    else:
        raise ValueError(f"Unsupported part: {part}")

    out["elapsed_sec"] = round(time.time() - t0, 3)
    print(json.dumps(out, indent=2))
    if not out["all_ok"]:
        sys.exit(1)


if __name__ == "__main__":
    main()
