#!/usr/bin/env python3
"""Development evidence for the secp256k1-ecdlp candidate "rho-generic-v2-20261226".

What this experiment does, and what it deliberately does not do:

  1. Full-width secp256k1 checks: generator order, Montgomery batch inversion
     against the reference inversion, batched affine addition against the naive
     affine addition, the walk coefficient invariant X = A*G + B*Q, the recovery
     algebra of a *point* collision, and the recovery algebra of a
     *negation* collision (X1 = -X2, which shares the x-coordinate of X1).
  2. Toy-scale rho walks on small additive cyclic groups, exercising the exact
     code path (increment table, salted index selection, visited-point table,
     collision detection, recovery, verification) with a **two-to-one**
     encoding that mirrors secp256k1, where a point and its inverse share
     their x-coordinate.
  3. The exact integer cost ledger of the claim, recomputed from rho.py.

It does NOT run the production attack, does not measure a probability of
success at production scale, does not measure instruction counts on any
machine, and does not claim acceptance by the verifier.
"""

import importlib.util
import json
import math
import random
import sys
import time
from pathlib import Path

base = Path("/snapshot/files")
if not base.is_dir():
    base = Path(__file__).parent
spec = importlib.util.spec_from_file_location("rho_ref", base / "rho.py")
ref = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ref)

request = json.load(sys.stdin)
seed = request["seed"]
trials = request["trials"]
coins = random.Random(seed)

profile = json.loads((base / "target-profile.json").read_text())
p = int(profile["field_modulus"], 16)
r = int(profile["subgroup_order"], 16)
gen = profile["generator_P"]

assert p == ref.P and r == ref.R_ORDER, "target profile does not match the implementation"
assert int(gen["x"], 16) == ref.GX and int(gen["y"], 16) == ref.GY

t0 = time.time()
report = {"seed": seed, "trials": trials}

# ---------------------------------------------------------------------------
# 1. full-width secp256k1 checks
# ---------------------------------------------------------------------------
full = {}

# generator order: r*G must be the point at infinity
full["generator_order_check"] = (ref.pt_mul(r, ref.G) is ref.INFINITY)

# batch inversion against the reference inversion
batch_cases = 0
for _ in range(64):
    values = [coins.randrange(1, p) for _ in range(coins.randrange(2, 9))]
    got = ref.batch_inverse(values)
    assert got == [ref.fe_inv(v) for v in values]
    batch_cases += len(values)
full["batch_inverse_cases"] = batch_cases

# batched affine addition against the naive affine addition
pairs = []
for _ in range(48):
    k1 = coins.randrange(1, r)
    k2 = coins.randrange(1, r)
    pairs.append((ref.pt_mul(k1, ref.G), ref.pt_mul(k2, ref.G)))
batched = ref.batched_affine_add(pairs)
for (a, b), got in zip(pairs, batched):
    assert got == ref.pt_add(a, b), "batched addition disagrees with naive addition"
full["batched_addition_cases"] = len(pairs)

# walk coefficient invariant and recovery algebra at full width
secret = coins.randrange(1, r)
Q = ref.pt_mul(secret, ref.G)
inv_checks = 0
for _ in range(24):
    A = coins.randrange(r)
    B = coins.randrange(r)
    assert ref.pt_add(ref.pt_mul(A, ref.G), ref.pt_mul(B, Q)) == ref.pt_mul(
        (A + B * secret) % r, ref.G), "coefficient invariant broken"
    inv_checks += 1
full["coefficient_invariant_cases"] = inv_checks

# --- point-type collision: X1 == X2 (difference relation) -------------------
point_cases = 0
for _ in range(16):
    A1 = coins.randrange(r)
    B1 = coins.randrange(r)
    A2 = coins.randrange(r)
    B2 = coins.randrange(r)
    d = coins.randrange(1, r)
    A2 = (A1 - d * secret) % r
    B2 = (B1 + d) % r
    X1 = ref.pt_add(ref.pt_mul(A1, ref.G), ref.pt_mul(B1, Q))
    X2 = ref.pt_add(ref.pt_mul(A2, ref.G), ref.pt_mul(B2, Q))
    assert X1 == X2, "synthetic point collision is not a collision"
    assert ref.pt_encode(X1) == ref.pt_encode(X2)
    recovered = None
    for num, den in ref.collision_candidates(A1, B1, A2, B2, r):
        x = (num * pow(den, -1, r)) % r
        if ref.pt_mul(x, ref.G) == Q:
            recovered = x
            break
    assert recovered == secret, "point-type collision not recovered"
    point_cases += 1
full["point_collision_cases"] = point_cases

# --- negation-type collision: X1 == -X2 (sum relation, same x-coordinate) ---
# On a curve of prime order X = (x, y) and -X = (x, p-y) share their
# x-coordinate, so an x-keyed table collides with them as well.  The
# difference relation then carries no information and the sum relation must
# be used; this is the case the previous candidate got wrong.
neg_cases = 0
for _ in range(16):
    A1 = coins.randrange(r)
    B1 = coins.randrange(r)
    B2 = coins.randrange(r)
    if (B1 + B2) % r == 0:
        continue
    A2 = (-(A1 + (B1 + B2) * secret)) % r
    X1 = ref.pt_add(ref.pt_mul(A1, ref.G), ref.pt_mul(B1, Q))
    X2 = ref.pt_add(ref.pt_mul(A2, ref.G), ref.pt_mul(B2, Q))
    assert X2 == ref.pt_neg(X1), "synthetic negation collision is not a collision"
    assert ref.pt_encode(X1) == ref.pt_encode(X2), "negated points must share the x-coordinate"
    assert X1 != X2
    # the difference-only candidate must fail here (this is the bug that was
    # fixed): it does not verify against the target
    diff_only = None
    den = (B1 - B2) % r
    if den:
        diff_only = ((A2 - A1) % r) * pow(den, -1, r) % r
        assert diff_only != secret, "difference relation must not hold here"
    recovered = None
    for num, den in ref.collision_candidates(A1, B1, A2, B2, r):
        x = (num * pow(den, -1, r)) % r
        if ref.pt_mul(x, ref.G) == Q:
            recovered = x
            break
    assert recovered == secret, "negation-type collision not recovered"
    neg_cases += 1
full["negation_collision_cases"] = neg_cases

# a short real walk on the actual curve: states must satisfy the invariant
walk_states = []
table = []
for _ in range(8):
    alpha = coins.randrange(r)
    beta = coins.randrange(r)
    table.append((ref.pt_add(ref.pt_mul(alpha, ref.G), ref.pt_mul(beta, Q)), alpha, beta))
state = {"point": Q, "a": 0, "b": 1, "salt": coins.getrandbits(64)}
for step in range(200):
    i = ref.mix_index(ref.pt_encode(state["point"]), state["salt"], len(table))
    point, alpha, beta = table[i]
    state["point"] = ref.pt_add(state["point"], point)
    state["a"] = (state["a"] + alpha) % r
    state["b"] = (state["b"] + beta) % r
    assert state["point"] == ref.pt_mul((state["a"] + state["b"] * secret) % r, ref.G)
    walk_states.append(state["point"])
full["full_width_walk_steps"] = len(walk_states)
report["full_width_checks"] = full

# ---------------------------------------------------------------------------
# 2. toy-scale rho walks (exact code path, small groups)
#
# The toy encoding is deliberately two-to-one: an element v and its inverse
# -v are encoded identically, exactly as secp256k1 encodes X and -X with the
# same x-coordinate.  The first candidate version of this experiment used an
# injective encoding and therefore could not detect the negated-collision
# failure mode.
# ---------------------------------------------------------------------------
led = ref.ledger_numbers()
walks = []
for q in (1009, 10007, 100003, 1000003, 10000019):
    counts = {"success": 0, "cap": 0}
    steps = 0
    successes = 0
    within_cap = 0
    cap_steps = int(60 * math.sqrt(q)) + 2000
    # the scaled cap of the production candidate: the production budget is
    # N = ceil(sqrt(r * L)) with the certified rational constant L, so the
    # toy budget is N_toy = ceil(sqrt(q * L)) - the same constant, applied to
    # the toy order q.  A toy trial that detects a collision within this
    # budget corresponds to a production trial that succeeds within the
    # submitted budget.
    L = led["certified_rational_constant"]
    cap_target = q * L.numerator
    N_toy = math.isqrt(cap_target // L.denominator)
    while N_toy * N_toy * L.denominator < cap_target:
        N_toy += 1
    assert N_toy * N_toy * L.denominator >= cap_target
    assert (N_toy - 1) * (N_toy - 1) * L.denominator < cap_target
    for _ in range(trials):
        s = coins.randrange(1, q)
        target = s % q

        def add(a, b, q=q):
            return (a + b) % q

        def scalarmul(k, a, q=q):
            return (k * a) % q

        def encode(v, width=32, q=q):
            # two-to-one encoding: v and -v share the key
            return min(v, (-v) % q).to_bytes(width, "big")

        got, n, outcome = ref.rho_walk(q, 1, target, 0, add, scalarmul, encode, coins,
                                       cap_steps=cap_steps, table_size=32, walks=4)
        counts[outcome] += 1
        steps += n
        if got is not None:
            assert got == s, "recovered the wrong secret"
            successes += 1
            if n <= N_toy:
                within_cap += 1
    mean = steps / trials
    c_mean = mean / math.sqrt(q)
    model_ideal = 1 - math.exp(-(N_toy * N_toy) / q)
    kappa_lo = float(led["kappa_lower_bound"])
    model_claim = 1 - math.exp(-kappa_lo * (N_toy * N_toy) / q)
    model_point = 1 - math.exp(-(N_toy * N_toy) / (2 * q))
    walks.append({
        "order": q,
        "trials": trials,
        "outcomes": counts,
        "success_fraction": successes / trials,
        "scaled_cap_steps": N_toy,
        "success_within_scaled_cap_fraction": within_cap / trials,
        "model_ideal_x_collision_at_scaled_cap": model_ideal,
        "model_slowdown_corrected_at_scaled_cap": model_claim,
        "model_point_collision_at_scaled_cap": model_point,
        "mean_steps": mean,
        "mean_steps_over_sqrt_order": c_mean,
        "c_over_ideal_constant": c_mean / 0.8862269254527580,
        "x_collision_detection_constant": 0.8862269254527580,  # sqrt(pi/4)
        "point_collision_constant": 1.2533141373155003,          # sqrt(pi/2)
    })
report["toy_walks"] = walks

# ---------------------------------------------------------------------------
# 3. exact cost ledger
# ---------------------------------------------------------------------------
report["ledger"] = {
    "cap_steps": led["cap_steps"],
    "log2_cap_steps": led["log2_cap_steps"],
    "cap_over_sqrt_r": led["cap_over_sqrt_r"],
    "claimed_success_probability": str(led["claimed_success_probability"]),
    "claimed_probability_model": led["claimed_probability_model"],
    "c_walk_star": str(led["c_walk_star"]),
    "c_walk_measured": str(led["c_walk_measured"]),
    "kappa_lower_bound": str(led["kappa_lower_bound"]),
    "kappa_point_estimate": str(led["kappa_point_estimate"]),
    "certified_rational_constant": str(led["certified_rational_constant"]),
    "certified_ln_upper_bound_on_minus_ln_1_minus_p": str(led["certified_ln_upper_bound_on_minus_ln_1_minus_p"]),
    "model_success_probability_birthday": str(led["model_success_probability_birthday"])[:30],
    "model_success_probability_x_collision": str(led["model_success_probability_x_collision"])[:30],
    "model_success_probability_ideal": str(led["model_success_probability_ideal"])[:30],
    "model_success_probability_point_collision": str(led["model_success_probability_point_collision"])[:30],
    "extras_ir_per_step": led["extras_ir_per_step"],
    "total_ir_per_step": led["total_ir_per_step"],
    "r_total_ir": led["r_total_ir"],
    "work_units": str(led["work_units"])[:44],
    "score_rounded_up": str(led["score_rounded_up"]),
    "peak_bytes": str(led["peak_bytes"]),
    "peak_bytes_log2": led["peak_bytes_log2"],
}
report["runtime_seconds"] = round(time.time() - t0, 3)

print(json.dumps(report, indent=2, sort_keys=True))
