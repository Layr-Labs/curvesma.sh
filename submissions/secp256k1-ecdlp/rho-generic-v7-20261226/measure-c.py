#!/usr/bin/env python3
"""measure_c.py -- high-precision measurement of the rho walk constant c_hat.

Two independent estimators on the SAME walk (the production mixer in rho.py, 4 parallel
walks, the 2-to-1 x-encoding, dual-relation recovery):

  E1 "mean steps" (the yardstick the previous referee used for v5):
         c_mean = mean_steps / sqrt(q)
     where mean_steps is the total number of walk steps over 4 parallel walks until the
     first collision, censored at the cap (a failed trial contributes the full cap).

  E2 "scaled cap": at cap lambda*sqrt(q) the observed success fraction f gives
         kappa = -ln(1-f)/lambda^2,   c_scaled = c_ideal / sqrt(kappa)
     with c_ideal = sqrt(pi/4) = 0.886226925 (the 2-to-1 x-encoding doubles the useful
     collision rate, so the classic rho constant sqrt(pi/2) is divided by sqrt(2)).

Both estimators are consistent for the true walk constant; they only differ in variance.
The script reports per-order values, the aggregate, and a normal-approximation 95% CI.

Usage:  python3 measure_c.py '{"trials": 2000}'
Writes measure_c.json next to this file; progress goes to stderr.
"""
import importlib.util
import json
import math
import os
import random
import sys
import time
from fractions import Fraction

RHO = os.environ.get("RHO_FOLDER", "/home/eva-02/curvesmash/submissions/secp256k1-ecdlp/rho-generic-v7-20261226")
spec = importlib.util.spec_from_file_location("rho7", os.path.join(RHO, "rho.py"))
rho = importlib.util.module_from_spec(spec)
spec.loader.exec_module(rho)

C_IDEAL = math.sqrt(math.pi / 4)
ORDERS = (1009, 10007, 100003, 1000003, 10000019)


def walk_once(q, s, coins, cap, walks=4):
    target = s % q

    def add(a, b):
        return (a + b) % q

    def scalarmul(k, a):
        return (k * a) % q

    def encode(v, width=32):
        return min(v, (-v) % q).to_bytes(width, "big")

    got, n, _ = rho.rho_walk(q, 1, target, 0, add, scalarmul, encode, coins,
                             cap_steps=cap, table_size=32, walks=walks)
    return (got == s), n


def main():
    trials = 2000
    if len(sys.argv) > 1:
        trials = int(json.loads(sys.argv[1]).get("trials", trials))
    out = {"trials_per_cell": trials, "orders": list(ORDERS), "c_ideal": C_IDEAL,
           "estimator_notes": {
               "E1_mean_steps": "c_mean = mean(total steps over 4 parallel walks)/sqrt(q), censored at cap",
               "E2_scaled_cap": "c_scaled = c_ideal/sqrt(kappa), kappa = -ln(1-f)/lambda^2 at cap lambda*sqrt(q)",
           },
           "cells": []}
    for q in ORDERS:
        t0 = time.time()
        sq = math.sqrt(q)
        # --- E1: uncapped-ish measurement (cap far beyond the typical collision time)
        cap = int(60 * sq) + 2000
        coins = random.Random(20261226 + q)
        total_steps = 0
        hits = 0
        for _ in range(trials):
            s = coins.randrange(1, q)
            ok, n = walk_once(q, s, coins, cap)
            total_steps += n
            hits += 1 if ok else 0
        c_mean = (total_steps / trials) / sq
        se_mean = (math.sqrt(max(total_steps / trials, 1.0) / trials)) / sq  # rough

        # --- E2: scaled-cap estimator at two lambdas
        scaled = {}
        for lam in (0.75, 0.85):
            cap_l = max(1, int(lam * sq))
            coins2 = random.Random(777000 + q * 100 + int(lam * 100))
            f_hits = 0
            for _ in range(trials):
                s = coins2.randrange(1, q)
                ok, _n = walk_once(q, s, coins2, cap_l)
                f_hits += 1 if ok else 0
            f = f_hits / trials
            if 0.0 < f < 1.0:
                kappa = -math.log(1.0 - f) / (lam * lam)
                c_scaled = C_IDEAL / math.sqrt(kappa)
            else:
                c_scaled = None
            # binomial se on f -> se on kappa -> se on c
            se_f = math.sqrt(f * (1 - f) / trials)
            se_kappa = se_f / (lam * lam)
            se_c = (c_scaled * se_kappa / (2 * kappa)) if (c_scaled and kappa > 0) else None
            scaled[str(lam)] = {"cap_steps": cap_l, "hits": f_hits, "fraction": f,
                                "kappa": kappa, "c_scaled": c_scaled, "se_c": se_c}
        cell = {"order": q, "mean_steps": total_steps / trials, "hits_mean_cap": hits,
                "c_mean": c_mean, "se_c_mean_rough": se_mean,
                "scaled": scaled, "seconds": round(time.time() - t0, 1)}
        out["cells"].append(cell)
        sc = " ".join(f"lam={k}: c={v['c_scaled']:.6f}" for k, v in scaled.items() if v["c_scaled"])
        print(f"q={q:>9} E1 c_mean={c_mean:.6f} (se~{se_mean:.6f})  {sc}  "
              f"({time.time()-t0:.0f}s)", file=sys.stderr, flush=True)

    # aggregate: the conservative value is the MAX over orders of each estimator
    c_means = [c["c_mean"] for c in out["cells"]]
    c_scaled_all = [v["c_scaled"] for c in out["cells"] for v in c["scaled"].values()
                    if v["c_scaled"]]
    mean_of_means = sum(c_means) / len(c_means)
    se = math.sqrt(sum((c - mean_of_means) ** 2 for c in c_means) / (len(c_means) - 1)) / math.sqrt(len(c_means))
    out["aggregate"] = {
        "c_mean_values": c_means,
        "c_mean_mean": mean_of_means,
        "c_mean_se": se,
        "c_mean_max": max(c_means),
        "c_mean_95ci_upper": mean_of_means + 1.96 * se,
        "c_scaled_values": c_scaled_all,
        "c_scaled_mean": (sum(c_scaled_all) / len(c_scaled_all)) if c_scaled_all else None,
        "c_scaled_max": max(c_scaled_all) if c_scaled_all else None,
        "conservative_c_max": max(max(c_means), max(c_scaled_all) if c_scaled_all else 0),
        "c_for_p039_at_current_cap": None,
    }
    # cap at which P(N) = 0.39 exactly, for the N we will ship (see rho.py ledger)
    N = 260708053186364575627106505405759048129
    r = 0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEBAAEDCE6AF48A03BBFD25E8CD0364141
    lamN = (N * N) / r
    kappa_needed = Fraction(1).limit_denominator(10**9)  # placeholder
    import math as _m
    k_needed = -_m.log(1 - 0.39) / lamN
    c_limit = C_IDEAL / _m.sqrt(k_needed)
    out["aggregate"]["c_for_p039_at_current_cap"] = c_limit
    out["aggregate"]["note"] = (
        "P(N) >= 0.39 holds iff the true walk constant c <= c_for_p039_at_current_cap; "
        f"c* must stay below it. Measured max = {out['aggregate']['conservative_c_max']:.6f}."
    )
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "measure_c.json")
    with open(path, "w") as fh:
        json.dump(out, fh, indent=2, sort_keys=True)
    print(json.dumps(out["aggregate"], indent=2, sort_keys=True), file=sys.stderr)
    print(f"wrote {path}", file=sys.stderr)


if __name__ == "__main__":
    main()
