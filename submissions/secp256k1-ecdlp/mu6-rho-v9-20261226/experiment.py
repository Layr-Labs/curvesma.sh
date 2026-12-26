#!/usr/bin/env python3
"""Development evidence for the secp256k1-ecdlp candidate mu6-rho-v9-20261226.

What this experiment does, and what it deliberately does not do:

  1. Full-width secp256k1 checks of the 6-fold automorphism: beta^3 = 1,
     beta^2 + beta + 1 = 0, the map (x, y) -> (beta*x, y) keeps points on the
     curve, the scalar action mu (a primitive cube root of unity mod r) agrees
     with the automorphism up to mu <-> mu^2, the orbit of a point has exactly
     three distinct x-values, and the canonical class is constant on the orbit.
  2. Toy-scale walks on small prime-order j = 0 curves (n = 1 mod 3), running
     the exact production code path (increment table, class table, collision
     detection, recovery, verification of [x]P == Q).
  3. The exact integer cost ledger of the claim, recomputed from mu6-rho.py.

It does NOT run the production attack, does not measure a probability of
success at production scale, does not measure instruction counts on any
machine, and does not claim acceptance by the verifier.
"""

import importlib.util
import json
import random
import sys
import time
from pathlib import Path

base = Path("/snapshot/files")
if not base.is_dir():
    base = Path(__file__).parent
spec = importlib.util.spec_from_file_location("mu6rho", base / "mu6-rho.py")
ref = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ref)

request = json.load(sys.stdin)
seed = request["seed"]
trials = request.get("trials", 8)

profile = json.loads((base / "target-profile.json").read_text())
p = int(profile["field_modulus"], 16)
r = int(profile["subgroup_order"], 16)
gen = profile["generator_P"]

assert p == ref.P and r == ref.R_ORDER, "target profile does not match the implementation"
assert int(gen["x"], 16) == ref.GX and int(gen["y"], 16) == ref.GY

t0 = time.time()
report = {"seed": seed, "trials": trials}
rng = random.Random(seed)

# ---------------------------------------------------------------- 1. secp256k1
cv = ref.Curve(p, r)
G = (ref.GX, ref.GY)
sec = {
    "beta": hex(cv.beta),
    "beta2": hex(cv.beta2),
    "beta_cubed_is_one": pow(cv.beta, 3, p) == 1,
    "beta2_plus_beta_plus_one_is_zero": (cv.beta * cv.beta + cv.beta + 1) % p == 0,
    "mu": cv.mu,
    "mu_cubed_is_one_mod_r": pow(cv.mu, 3, r) == 1,
    "mu_is_not_one": cv.mu != 1,
    "mu_acts_as_automorphism": cv.mu_check(G),
}
# automorphism keeps points on the curve, class is constant on the orbit
on_curve = 0
class_constant = 0
distinct_x = set()
for _ in range(20):
    k = rng.randrange(1, r)
    Pt = cv.mul(k, G)
    rho_pt = (cv.beta * Pt[0] % p, Pt[1])
    on_curve += int(cv.on_curve(rho_pt))
    orb = cv.orbit(Pt)
    distinct_x.add(len(orb))
    class_constant += int(len({cv.project(Pt), cv.project(rho_pt), cv.project(cv.neg(Pt))}) == 1)
sec["automorphism_on_curve_count"] = on_curve
sec["class_constant_on_orbit_count"] = class_constant
sec["orbit_sizes_observed"] = sorted(distinct_x)
sec["orbit_has_three_distinct_x"] = sorted(distinct_x) == [3]
assert sec["beta_cubed_is_one"] and sec["beta2_plus_beta_plus_one_is_zero"]
assert sec["mu_cubed_is_one_mod_r"] and sec["mu_is_not_one"]
assert sec["mu_acts_as_automorphism"]
assert on_curve == 20 and class_constant == 20
assert sorted(distinct_x) == [3]
report["secp256k1"] = sec

# ---------------------------------------------------------------- 2. toy walks
def curve_order(pp):
    s = 0
    for x in range(pp):
        v = (x * x * x + 7) % pp
        if v == 0:
            continue                      # chi(0) = 0, not -1
        s += 1 if pow(v, (pp - 1) // 2, pp) == 1 else -1
    return pp + 1 + s


def find_gen(cv_):
    for x in range(1, cv_.p):
        v = (x * x * x + 7) % cv_.p
        if pow(v, (cv_.p - 1) // 2, cv_.p) == 1:
            return (x, pow(v, (cv_.p + 1) // 4, cv_.p))
    raise RuntimeError("no generator")


TOY = [(349, 313), (823, 829)]
toy_rows = []
for pp, nn in TOY:
    n_real = curve_order(pp)
    assert n_real == nn, (pp, n_real, nn)
    ctv = ref.Curve(pp, nn)
    g = find_gen(ctv)
    assert ctv.mu_check(g), "toy automorphism mismatch"
    recovered = 0
    trials_here = max(2, trials)
    for t in range(trials_here):
        rr = random.Random(1000 + t + pp)
        k = rr.randrange(1, nn)
        Q = ctv.mul(k, g)
        table = [(rr.randrange(nn), rr.randrange(nn)) for _ in range(16)]
        steps, coll = ref.r_adding_walk(ctv, g, Q, table, rr)
        if coll is None:
            continue
        x, _chk = ref.recover_scalar(ctv, g, Q, coll)
        if x is not None and x == k:
            recovered += 1
    toy_rows.append({
        "p": pp, "n": nn, "trials": trials_here,
        "recovered_exact": recovered,
        "recovery_rate": recovered / trials_here,
    })
report["toy_walks"] = toy_rows
assert all(row["recovery_rate"] >= 0.5 for row in toy_rows), "toy recovery failed"

# ---------------------------------------------------------------- 3. ledger
led = ref.ledger()
report["ledger"] = {k: (str(v) if isinstance(v, (int,)) else v) for k, v in led.items()}
report["ledger"]["cap_steps"] = str(led["cap_steps"])
report["ledger"]["reference_units"] = str(led["reference_units"])
report["ledger"]["score_log2_w"] = led["score_log2_w"]
assert led["cap_steps"] > 0
report["elapsed_s"] = round(time.time() - t0, 3)
print(json.dumps(report, indent=2))
