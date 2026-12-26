#!/usr/bin/env python3
"""Measure the walk constant of the secp256k1-ecdlp candidate.

This is the measurement the adversarial referee used to refute candidate v5:
the mean number of group additions (summed over the parallel walks) until the
first x-coordinate collision is detected, divided by sqrt(q).  For an ideal
random mapping the constant is sqrt(pi/4) = 0.8862269254527580; a Pollard-rho
walk is measurably slower.

Two estimators are reported per toy order q:

  c_mean  = mean_steps / sqrt(q), where mean_steps is the mean number of
            additions until the first detected collision (generous cap, so the
            mean is not truncated);
  kappa   = -ln(1 - f) / lambda^2, where f is the fraction of trials that
            detect a collision within the scaled cap lambda*sqrt(q).  This is
            the direct estimate of the slowdown factor in
            P(N) = 1 - exp(-kappa * N^2/q); it has much lower variance than
            the mean estimator because it is a Bernoulli statistic.

Usage:  echo '{"trials": 400}' | python3 walk-constant.py > walk-constant.json
"""
import importlib.util
import json
import math
import random
import sys

FOLDER = "/home/eva-02/curvesmash/submissions/secp256k1-ecdlp/rho-generic-v6-20261226"

spec = importlib.util.spec_from_file_location("rho6", FOLDER + "/rho.py")
rho = importlib.util.module_from_spec(spec)
spec.loader.exec_module(rho)

IDEAL = math.sqrt(math.pi / 4)          # 0.8862269254527580
ORDERS = (1009, 10007, 100003, 1000003, 10000019)


def run_order(q, trials, seed, scaled_cap, walks=4):
    coins = random.Random(seed)
    hits = 0
    hits_in_cap = 0
    steps_total = 0
    outcomes = {"success": 0, "cap": 0, "degenerate": 0}
    for _ in range(trials):
        s = coins.randrange(1, q)
        target = s % q

        def add(a, b, q=q):
            return (a + b) % q

        def scalarmul(k, a, q=q):
            return (k * a) % q

        def encode(v, width=32, q=q):
            # two-to-one encoding: v and -v share the key, exactly as
            # secp256k1 encodes X and -X with the same x-coordinate
            return min(v, (-v) % q).to_bytes(width, "big")

        cap = int(60 * math.sqrt(q)) + 2000
        got, n, outcome = rho.rho_walk(q, 1, target, 0, add, scalarmul, encode, coins,
                                        cap_steps=cap, table_size=32, walks=walks)
        outcomes[outcome] = outcomes.get(outcome, 0) + 1
        steps_total += n
        if got is not None and got == s:
            hits += 1
            if n <= scaled_cap:
                hits_in_cap += 1
    return outcomes, steps_total / trials, hits, hits_in_cap


def main():
    trials = 400
    if not sys.stdin.isatty():
        data = sys.stdin.read().strip()
        if data:
            trials = int(json.loads(data).get("trials", trials))

    led = rho.ledger_numbers()
    L = led["certified_rational_constant"]        # Fraction
    lam_prod = math.sqrt(float(L))                # production cap / sqrt(r)

    out = {
        "trials_per_order": trials,
        "orders": list(ORDERS),
        "walks": 4,
        "production_cap_over_sqrt_r": led["cap_over_sqrt_r"],
        "model": "P(N) = 1 - exp(-kappa * N^2/q), kappa = (c_ideal/c)^2",
        "ideal_constant_sqrt_pi_over_4": IDEAL,
        "per_order": [],
    }
    for q in ORDERS:
        scaled_cap = int(math.ceil(math.sqrt(float(L) * q)))
        outcomes, mean_steps, hits, hits_in_cap = run_order(q, trials, 20261226 + q, scaled_cap)
        c_mean = mean_steps / math.sqrt(q)
        frac = hits_in_cap / trials
        kappa = -math.log(1 - frac) / (scaled_cap * scaled_cap / q) if frac < 1 else float("inf")
        out["per_order"].append({
            "order": q,
            "trials": trials,
            "scaled_cap_steps": scaled_cap,
            "scaled_cap_over_sqrt_q": scaled_cap / math.sqrt(q),
            "mean_steps_to_detection": mean_steps,
            "c_mean_steps_over_sqrt_q": c_mean,
            "c_mean_over_ideal": c_mean / IDEAL,
            "success_fraction_within_scaled_cap": frac,
            "kappa_from_scaled_cap": kappa,
            "kappa_ideal": 1.0,
            "outcomes": outcomes,
        })
        print(f"q={q:>9d} cap={scaled_cap:>7d} mean={mean_steps:9.1f} "
              f"c_mean={c_mean:.4f} ({c_mean/IDEAL:.4f} x ideal) "
              f"in_cap={hits_in_cap}/{trials} kappa={kappa:.4f}", file=sys.stderr, flush=True)

    cs = [d["c_mean_steps_over_sqrt_q"] for d in out["per_order"]]
    out["c_mean_over_orders"] = cs
    out["c_mean_max"] = max(cs)
    out["c_mean_mean"] = sum(cs) / len(cs)
    json.dump(out, sys.stdout, indent=2)
    print()


if __name__ == "__main__":
    main()
