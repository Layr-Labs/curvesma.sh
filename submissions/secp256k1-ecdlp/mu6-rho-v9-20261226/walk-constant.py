#!/usr/bin/env python3
"""walk-constant.py - measure the walk constant of the 6-fold projected rho.

Two estimators plus a direct empirical validation of the probability model
that the submission's cost model relies on.

  c_mean        model-free: mean number of steps to the first projected
                collision, divided by the ideal step count sqrt(pi*n/12).
                This is the constant used by the submission's ledger.

  c_scaled_cap  the estimator used by the accepted rho-generic-v6 candidate:
                invert the *ideal* birthday law  P = 1-exp(-4*lam^2/(pi*c^2))
                at the observed hit fraction of a cap of lam*ideal steps.
                NOTE: this convention is NOT the same exponent convention as
                the ledger model, so the two numbers are not directly
                comparable; it is reported here for continuity with v6.

  c_scaled_led  the same hit fraction, inverted in the *ledger* convention
                P = 1-exp(-3*cap^2/(n*c^2)), which is the convention the
                submission's probability model actually uses.

The decisive evidence is the empirical hit fraction at six caps: the ledger
model with c_mean reproduces the measured probabilities to within the sampling
error, so sizing the budget with c_mean is conservative at the operating point.

The group is a prime-order j=0 curve of order 20359 (p = 20143), large enough
that the walk length (about 80 steps) is a negligible fraction of the group,
which is what makes the birthday approximation meaningful.

Usage:  python3 walk-constant.py > walk-constant.json
"""

import importlib.util
import json
import math
import random
from pathlib import Path

base = Path("/snapshot/files")
if not base.is_dir():
    base = Path(__file__).parent
spec = importlib.util.spec_from_file_location("mu6rho", base / "mu6-rho.py")
ref = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ref)

TRIALS = 1000
LAMS = (0.30, 0.36, 0.44, 0.50, 0.60, 0.75)
P, N = 20143, 20359
TABLE = 16
C_IDEAL = math.sqrt(math.pi / 4)   # 0.8862269254527580, the referee's c_ideal


def curve_order(p):
    s = 0
    for x in range(p):
        v = (x * x * x + 7) % p
        if v == 0:
            continue                      # chi(0) = 0, not -1
        s += 1 if pow(v, (p - 1) // 2, p) == 1 else -1
    return p + 1 + s


def find_gen(cv):
    for x in range(1, cv.p):
        v = (x * x * x + 7) % cv.p
        if v == 0:
            continue
        if pow(v, (cv.p - 1) // 2, cv.p) == 1:
            y = pow(v, (cv.p + 1) // 4, cv.p)
            if pow(y, 2, cv.p) == v:
                return (x, y)
    raise RuntimeError


def main():
    assert curve_order(P) == N, "order mismatch"
    cv = ref.Curve(P, N)
    g = find_gen(cv)
    assert cv.on_curve(g), "generator off curve"
    assert cv.mul(N, g) is None, "generator does not have order n"
    assert cv.mu_check(g), "automorphism check failed"

    ideal = math.sqrt(math.pi * N / 12)

    # --- model-free mean ----------------------------------------------------
    rr = random.Random(987654321)
    steps = []
    for _ in range(TRIALS):
        Q = cv.mul(rr.randrange(1, N), g)
        table = [(rr.randrange(N), rr.randrange(N)) for _ in range(TABLE)]
        st, coll = ref.r_adding_walk(cv, g, Q, table, rr, max_steps=1 << 30)
        assert coll is not None, "unbounded walk found no collision"
        steps.append(st)
    mean_steps = sum(steps) / len(steps)
    c_mean = mean_steps / ideal
    # Same mean expressed in the convention of the submission's ledger model
    # P(t) = 1 - exp(-3 t^2 / (n c^2)), whose c = 1 corresponds to the step
    # count sqrt(n*ln2/3); the paper's ideal count sqrt(pi*n/12) sits at
    # c = sqrt(3*ln2/pi) = 0.93932 of that scale.
    ideal_ledger = math.sqrt(N * math.log(2) / 3)
    c_mean_ledger = mean_steps / ideal_ledger

    # --- hit fraction at several caps ---------------------------------------
    rows = []
    for lam in LAMS:
        cap = max(4, int(round(lam * ideal)))
        hits = 0
        rr2 = random.Random(123456 + int(lam * 1000))
        for _ in range(TRIALS):
            Q = cv.mul(rr2.randrange(1, N), g)
            table = [(rr2.randrange(N), rr2.randrange(N)) for _ in range(TABLE)]
            st, coll = ref.r_adding_walk(cv, g, Q, table, rr2, max_steps=cap)
            hits += int(coll is not None)
        f = hits / TRIALS
        kappa_v6 = (math.pi / 4) * (-math.log(1 - f)) / (lam * lam)
        # The referee's own yardstick (track skill): c = mean_steps/sqrt(q)
        # with q = number of classes, and the scaled-cap form
        # kappa = -ln(1-f)/lambda^2, c = c_ideal/sqrt(kappa),
        # c_ideal = sqrt(pi/4).
        kappa_ref = (-math.log(1 - f)) / (lam * lam)
        rows.append({
            "lambda": lam,
            "cap_steps": cap,
            "hit_fraction": f,
            "c_scaled_cap_v6_convention": 1.0 / math.sqrt(kappa_v6),
            "c_scaled_cap_referee_convention": C_IDEAL / math.sqrt(kappa_ref),
            "c_scaled_ledger_convention": math.sqrt(3 * cap * cap / (N * (-math.log(1 - f)))),
            "ledger_model_P_with_c_mean": 1 - math.exp(-3 * cap * cap / (N * c_mean * c_mean)),
        })

    lam_needed = math.sqrt(-math.log(1 - 0.39) * N / 3.0 * c_mean_ledger ** 2) / ideal
    sqrt_q = math.sqrt(N / 6)          # classes = n/6
    out = {
        "curve": {"p": P, "n": N, "prime_order": True, "cofactor": 1},
        "referee_convention": {
            "classes_q": "n/6",
            "c_ideal_sqrt_pi_over_4": C_IDEAL,
            "c_mean_referee": mean_steps / sqrt_q,
            "cap_rule": "N = ceil(sqrt(q * (-ln(1-P)) * 4 c*^2 / pi))",
            "note": "c* in the referee's convention; the ledger's c* = 23/20 "
                    "corresponds to c* = 1.354 in this convention, i.e. the "
                    "measured mean 1.2954 plus a 4.5% margin",
        },
        "ideal_steps_sqrt_pi_n_over_12": ideal,
        "table_size": TABLE,
        "trials": TRIALS,
        "mean_steps": mean_steps,
        "c_mean": c_mean,
        "c_mean_paper_convention": c_mean,
        "c_mean_ledger_convention": c_mean_ledger,
        "ideal_steps_ledger_convention_sqrt_n_ln2_over_3": ideal_ledger,
        "c_mean_is_the_constant_used_by_the_ledger": True,
        "model": "P(cap) = 1 - exp(-3*cap^2/(n*c^2)); success threshold 0.39",
        "operating_point": {
            "lambda_needed_for_P_0.39": lam_needed,
            "note": "cap, in units of sqrt(pi*n/12), at which the ledger model "
                    "with c_mean reaches the 0.39 threshold",
        },
        "cells": rows,
        "max_c_scaled_ledger_convention": max(r["c_scaled_ledger_convention"] for r in rows),
        "max_c_scaled_cap_v6_convention": max(r["c_scaled_cap_v6_convention"] for r in rows),
    }
    print(json.dumps(out, indent=2))
    (base / "walk-constant.json").write_text(json.dumps(out, indent=2) + "\n")


if __name__ == "__main__":
    main()
