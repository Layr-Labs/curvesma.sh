"""Top-level verification entry point for p256-pw-v53 (NIST P-256 passive-wire K=6 MX=96).

Reads JSON {"seed": <int>} from stdin (or --seed CLI arg) and prints a deterministic JSON report.
"""
import argparse
import json
import os
import sys
import time

_HERE = os.path.dirname(os.path.abspath(__file__))
_FILES = os.path.join(_HERE, "files")
ROOT = _FILES if os.path.isdir(_FILES) else _HERE
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)


def run_all(seed):
    t0 = time.time()
    import certificate as cert
    import numeric_check
    import math_checks
    import encoding_checks
    import table_check
    import bank_checks

    cert_summary = cert.summary()
    assert cert_summary["all_checks_pass"], f"certificate.py failed: {cert_summary['failed']}"

    cache = {}
    res_num = numeric_check.run(cert)
    res_math = math_checks.run(seed)
    res_enc = encoding_checks.run(ROOT, cert, seed, cache=cache)
    res_tbl = table_check.run(ROOT, cert, seed, cache=cache)
    res_bank = bank_checks.run(ROOT, cert, seed, cache=cache)

    total_neg = (
        res_num["negative_controls"]
        + res_math["negative_controls"]
        + res_enc["negative_controls"]
        + res_tbl["negative_controls"]
        + res_bank["negative_controls"]
    )
    all_ok = all(r["ok"] for r in (res_num, res_math, res_enc, res_tbl, res_bank)) and cert_summary["all_checks_pass"]
    assert all_ok

    return {
        "ok": True,
        "seed": seed,
        "claim_decimal": cert_summary["exact_claim_decimal"],
        "claim_rational": cert_summary["exact_claim_rational"],
        "success_lower_12dp": cert_summary["success_lower_12dp"],
        "peak_memory_log2_upper_6dp": cert_summary["peak_memory_log2_upper_6dp"],
        "total_negative_controls": total_neg,
        "numeric": res_num,
        "math": res_math,
        "encoding": res_enc,
        "tables": res_tbl,
        "bank_e2e": res_bank,
        "elapsed_seconds": round(time.time() - t0, 3),
    }


def main():
    parser = argparse.ArgumentParser(description="Verify p256-pw-v53 NIST P-256 passive-wire submission")
    parser.add_argument("--seed", type=int, default=None)
    args = parser.parse_args()
    if args.seed is not None:
        seed = args.seed
    else:
        raw = sys.stdin.read().strip()
        if raw:
            obj = json.loads(raw)
            seed = int(obj["seed"])
        else:
            seed = 20261209
    out = run_all(seed)
    print(json.dumps(out, indent=2))


if __name__ == "__main__":
    main()
