#!/usr/bin/env python3
"""Deterministic recomputation of the STNFS instruction ledger in proof.md.

This does NOT execute NFS. It recomputes the analytic cost ledger from the
documented Guillevic-Singh parameters and the measured De Micheli-Gaudry-Pierrot
per-point anchor, converts to the benchmark's reference unit (C=20000), and
reports the submitted bound plus a sensitivity/break-even analysis. Evidence
only at the scope of an arithmetic check of the ledger; it is not a production
complexity proof.

Input (JSON on stdin or argv[1]):
  {"per_point_log2": 12.5}   # instructions per sieved point (proof.md charges 12.5)

Reads only its own stdin; stdlib only; no network.
"""
import json
import math
import sys

L2 = math.log2


def logadd(*xs):
    m = max(xs)
    return m + L2(sum(2 ** (x - m) for x in xs))


def ledger(per_point_log2):
    # --- fixed GS Table 10 (BLS-381) domain ---
    A = 686
    # (2A+1)^12 / 2 (sign) / 2 (x->-x automorphism)
    sieve_points_log2 = 12 * L2(2 * A + 1) - 1 - 1  # ~123.077, GS report 123.08

    # --- relation collection ---
    sieve_log2 = sieve_points_log2 + per_point_log2

    # --- linear algebra (block Wiedemann mod r) ---
    N_log2 = 57.7      # GS-consistent filtered rows
    wt = 200           # nonzeros/row
    ipnz = 12          # instr/nonzero/matvec
    iters = 2.5        # (1 + n/m + 1/n)
    f_sm = 1.5         # Schirokauer-map dense-column factor
    la_log2 = L2(iters) + 2 * N_log2 + L2(wt) + L2(ipnz) + L2(f_sm)

    # --- individual logs / descent (2 descents, conservative) ---
    descent_log2 = 121.0 + 1  # 2 x 2^121

    total_instr_log2 = logadd(sieve_log2, la_log2, descent_log2)

    C_pair = 20000  # reference dense Fp12 multiplication instructions
    time_log2_pair = total_instr_log2 - L2(C_pair)

    # break-even per-point cost to match GT rho (125.89) with LA+descent central
    rho = 125.89
    rho_instr = rho + L2(C_pair)
    # solve sieve_points + x == log2(2^rho_instr - la - descent)
    nonsieve = logadd(la_log2, descent_log2)
    if rho_instr > nonsieve:
        remain = rho_instr + L2(1 - 2 ** (nonsieve - rho_instr))
        breakeven_pp = remain - sieve_points_log2
    else:
        breakeven_pp = float("nan")

    return {
        "sieve_points_log2": round(sieve_points_log2, 3),
        "per_point_log2": per_point_log2,
        "sieve_instr_log2": round(sieve_log2, 3),
        "la_instr_log2": round(la_log2, 3),
        "descent_instr_log2": round(descent_log2, 3),
        "total_instr_log2": round(total_instr_log2, 4),
        "time_log2_pairing_C20000": round(time_log2_pair, 6),
        "breakeven_per_point_log2_vs_rho_125p89": round(breakeven_pp, 3),
        "headroom_bits_in_per_point": round(breakeven_pp - per_point_log2, 3),
    }


def main():
    raw = sys.argv[1] if len(sys.argv) > 1 else sys.stdin.read()
    raw = (raw or "").strip()
    inp = json.loads(raw) if raw else {}
    pp = float(inp.get("per_point_log2", 12.5))
    out = ledger(pp)
    out["submitted_claim_time_log2"] = 121.300705
    out["note"] = ("Arithmetic recomputation of the proof.md ledger; not an "
                   "execution of NFS. Claim anchored at per_point_log2=12.5 "
                   "(measured 6-D DGP upper end 11.5 + 1.0 bit 12-D penalty).")
    print(json.dumps(out, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
