#!/usr/bin/env python3
"""
bn254-gt-macro-stnfs-v2: Pure-Stdlib JSON Stdin/Stdout Verifier Entrypoint.

Supported parts (JSON input on stdin, e.g. {"part":"default"}):
  - default     : Full first-principles 15-row ledger, <2^63 B storage check, BN254 GT bridge,
                  outward-rounded interval JointVor + unit_index1 proof, live Retention,
                  bit-exact kernels.c LLL (Band-2 + 254b Boot) + exact Bareiss cert,
                  flat-b E3 check, real 2-side Z[i] NFS unmodified Cauchy-Binet Gram check,
                  live BSGS Stage-2 Montgomery ECM check, and miniature E2E DLP recovery.
  - algebra     : Exact BN254 GT bridge, C_6 tower, Dedekind, outward-rounded interval JointVor
                  + Rouche + Fincke-Pohst unit_index1, CRT SM mod r^2, and NTT3 Garner CRT.
  - sieve       : Live Poisson Retention, flat-b linear additivity & E3 0-missed-hit check,
                  plus first-principles Stage-1/2 collection & init_256b_const/scan_128b_fast ledger.
  - lll         : Bit-exact Band-2 (65b) & Boot (254b BN254) pure-int homotopy LLL + exact Bareiss cert.
  - la          : Real 2-side Z[i] NFS relation collection, unmodified 2-core (0 drops) & Cauchy-Binet Gram.
  - descent     : Live 12-gate BSGS Montgomery ECM verification + calibrated Cantelli+LN Stage-4 DP.
  - mini_dlp    : Genuine end-to-end 2-side Z[i] NFS + unmodified Gram + dual-target descent DLP (g^x == z).
  - sensitivity : Seven targeted perturbations around the shipped claim (incl. C_t=54.5 & c_od=4, sigma=0.5).
  - ablation    : Independent 4-pillar ablation verifying every architectural pillar strictly improves the claim.
"""
import json
import sys
import time
from pathlib import Path

BASE_DIR = Path("/snapshot/files")
if not BASE_DIR.is_dir():
    BASE_DIR = Path(__file__).resolve().parent
if str(BASE_DIR) not in sys.path:
    sys.path.insert(0, str(BASE_DIR))

import algebra_and_checks as AC
import model_bn254_macro as M


def main():
    raw = sys.stdin.read().strip()
    req = json.loads(raw) if raw else {}
    if not isinstance(req, dict):
        raise ValueError("Input must be a JSON object")
    part = req.get("part", "default")
    t0 = time.time()

    if part == "default":
        gt_res = AC.verify_bn254_gt_bridge()
        alg_res = AC.verify_algebra_and_jointvor()
        ret_g = M.verify_live_retention(B_b=64.5, nb=460.0, sl_eff=80.5)
        lll_res = AC.verify_pure_int_lll_live(n_band2=4, n_boot=2)
        e3_res = AC.verify_flat_b_e3_live()
        la_res = AC.verify_unmodified_nfs_gram_live()
        ecm_res = AC.verify_bsgs_ecm_live(M.ecm_curve_p1, M.ecm_curve_mulmods, n_trials=40)
        dlp_res = AC.verify_mini_gt_dlp_e2e()
        led_res = M.compute_ledger(base_dir=BASE_DIR, exact_stage4=True)
        all_ok = (
            gt_res["ok"] and alg_res["ok"] and (ret_g >= 0.987)
            and lll_res["ok"] and e3_res["ok"] and la_res["ok"]
            and ecm_res["ok"] and dlp_res["ok"] and led_res["ok"]
        )
        out = {
            "part": "default",
            "all_ok": all_ok,
            "elapsed_sec": round(time.time() - t0, 3),
            "bn254_gt_bridge": gt_res,
            "algebra_and_jointvor": alg_res,
            "live_retention_g": round(ret_g, 6),
            "live_certified_pure_int_lll": lll_res,
            "live_flat_b_e3": e3_res,
            "live_real_2side_nfs_unmodified_gram": la_res,
            "live_bsgs_montgomery_ecm": ecm_res,
            "live_mini_dlp_e2e": dlp_res,
            "ledger": led_res,
        }
    elif part == "algebra":
        gt_res = AC.verify_bn254_gt_bridge()
        alg_res = AC.verify_algebra_and_jointvor()
        out = {"part": "algebra", "all_ok": gt_res["ok"] and alg_res["ok"], "elapsed_sec": round(time.time() - t0, 3), "bn254_gt_bridge": gt_res, "algebra_and_jointvor": alg_res}
    elif part == "sieve":
        ret_g = M.verify_live_retention(B_b=64.5, nb=460.0, sl_eff=80.5)
        e3_res = AC.verify_flat_b_e3_live()
        led_res = M.compute_ledger(base_dir=BASE_DIR, exact_stage4=False)
        out = {"part": "sieve", "all_ok": (ret_g >= 0.987) and e3_res["ok"] and led_res["ok"], "elapsed_sec": round(time.time() - t0, 3), "live_retention_g": round(ret_g, 6), "live_flat_b_e3": e3_res, "per_cell": led_res["per_cell"], "storage_log2_bytes": led_res["storage_log2_bytes"]}
    elif part == "lll":
        lll_res = AC.verify_pure_int_lll_live(n_band2=8, n_boot=3)
        out = {"part": "lll", "all_ok": lll_res["ok"], "elapsed_sec": round(time.time() - t0, 3), "live_certified_pure_int_lll": lll_res}
    elif part == "la":
        la_res = AC.verify_unmodified_nfs_gram_live()
        out = {"part": "la", "all_ok": la_res["ok"], "elapsed_sec": round(time.time() - t0, 3), "live_real_2side_nfs_unmodified_gram": la_res}
    elif part == "descent":
        ecm_res = AC.verify_bsgs_ecm_live(M.ecm_curve_p1, M.ecm_curve_mulmods, n_trials=60)
        led_res = M.compute_ledger(base_dir=BASE_DIR, exact_stage4=True)
        out = {"part": "descent", "all_ok": ecm_res["ok"] and led_res["ok"], "elapsed_sec": round(time.time() - t0, 3), "live_bsgs_montgomery_ecm": ecm_res, "stage4": led_res["stage4"], "two_logs_comp": led_res["rows_comp"]["two_logs"]}
    elif part == "mini_dlp":
        dlp_res = AC.verify_mini_gt_dlp_e2e()
        out = {"part": "mini_dlp", "all_ok": dlp_res["ok"], "elapsed_sec": round(time.time() - t0, 3), "live_mini_dlp_e2e": dlp_res}
    elif part == "sensitivity":
        sens = M.run_sensitivity(base_dir=BASE_DIR)
        out = {"part": "sensitivity", "all_ok": sens["ok"], "elapsed_sec": round(time.time() - t0, 3), "sensitivity": sens}
    elif part == "ablation":
        abl = M.run_ablation(base_dir=BASE_DIR)
        out = {"part": "ablation", "all_ok": abl["ok"], "elapsed_sec": round(time.time() - t0, 3), "ablation": abl}
    else:
        raise ValueError(f"Unknown part: {part!r}")

    print(json.dumps(out, indent=2))
    sys.exit(0 if out["all_ok"] else 1)


if __name__ == "__main__":
    main()
