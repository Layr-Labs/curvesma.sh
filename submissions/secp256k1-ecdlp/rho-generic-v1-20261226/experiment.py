#!/usr/bin/env python3
"""Development evidence for the secp256k1-ecdlp candidate "rho-generic-v1-20261226".

What this experiment does, and what it deliberately does not do:

  1. Full-width secp256k1 checks: generator order, Montgomery batch inversion
     against the reference inversion, batched affine addition against the naive
     affine addition, the walk coefficient invariant X = A*G + B*Q, and the
     recovery algebra x = (A_j - A_i)/(B_i - B_j) at full 256-bit width.
  2. Toy-scale rho walks on small additive cyclic groups, exercising the exact
     code path (increment table, salted index selection, visited-point table,
     collision detection, degenerate case, recovery, verification).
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

report = {"seed": seed, "trials": trials}

# ---------------------------------------------------------------------------
# 1. full-width secp256k1 checks
# ---------------------------------------------------------------------------
full = {}

# generator order: r*G must be the point at infinity
full["generator_order_check"] = (ref.pt_mul(r, ref.G) is ref.INFINITY)

# batch inversion against the reference inversion
batch_cases = 0
for _ in range(256):
    values = [coins.randrange(1, p) for _ in range(coins.randrange(2, 9))]
    got = ref.batch_inverse(values)
    assert got == [ref.fe_inv(v) for v in values]
    batch_cases += len(values)
full["batch_inverse_cases"] = batch_cases

# batched affine addition against the naive affine addition
pairs = []
for _ in range(128):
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
for _ in range(64):
    A = coins.randrange(r)
    B = coins.randrange(r)
    assert ref.pt_add(ref.pt_mul(A, ref.G), ref.pt_mul(B, Q)) == ref.pt_mul(
        (A + B * secret) % r, ref.G), "coefficient invariant broken"
    inv_checks += 1
# synthesise a collision of two walk states and recover x from it
for _ in range(64):
    A = coins.randrange(r)
    B = coins.randrange(r)
    d = coins.randrange(1, r)
    A2 = (A - d * secret) % r
    B2 = (B + d) % r
    p1 = ref.pt_add(ref.pt_mul(A, ref.G), ref.pt_mul(B, Q))
    p2 = ref.pt_add(ref.pt_mul(A2, ref.G), ref.pt_mul(B2, Q))
    assert p1 == p2, "synthetic collision is not a collision"
    num = (A2 - A) % r
    den = (B - B2) % r
    recovered = (num * pow(den, -1, r)) % r
    assert recovered == secret, "recovery algebra broken"
    assert ref.pt_mul(recovered, ref.G) == Q
full["coefficient_invariant_cases"] = inv_checks
full["recovery_algebra_cases"] = 64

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
# ---------------------------------------------------------------------------
walks = []
for q in (1009, 10007, 100003):
    counts = {"success": 0, "degenerate": 0, "cap": 0}
    steps = 0
    successes = 0
    for _ in range(trials):
        s = coins.randrange(1, q)
        target = s % q

        def add(a, b, q=q):
            return (a + b) % q

        def scalarmul(k, a, q=q):
            return (k * a) % q

        def encode(v, width=32):
            return v.to_bytes(width, "big")

        got, n, outcome = ref.rho_walk(q, 1, target, 0, add, scalarmul, encode, coins,
                                       cap_steps=40 * q, table_size=32, walks=4)
        counts[outcome] += 1
        steps += n
        if got is not None:
            assert got == s, "recovered the wrong secret"
            successes += 1
    mean = steps / trials
    walks.append({
        "order": q,
        "trials": trials,
        "outcomes": counts,
        "success_fraction": successes / trials,
        "mean_steps": mean,
        "mean_steps_over_sqrt_order": mean / math.sqrt(q),
        "classical_cap_1p2533_sqrt_order": 1.2533141373155003 * math.sqrt(q),
    })
report["toy_walks"] = walks

# ---------------------------------------------------------------------------
# 3. exact cost ledger
# ---------------------------------------------------------------------------
led = ref.ledger_numbers()
report["ledger"] = {
    "cap_steps": led["cap_steps"],
    "log2_cap_steps": led["log2_cap_steps"],
    "cap_over_sqrt_r": led["cap_over_sqrt_r"],
    "model_success_probability_birthday": str(led["model_success_probability_birthday"])[:24],
    "model_success_probability_exponential": str(led["model_success_probability_exponential"])[:24],
    "extras_ir_per_step": led["extras_ir_per_step"],
    "total_ir_per_step": led["total_ir_per_step"],
    "r_total_ir": led["r_total_ir"],
    "work_units": str(led["work_units"])[:40],
    "score_rounded_up": str(led["score_rounded_up"]),
    "peak_bytes": str(led["peak_bytes"]),
}

print(json.dumps(report, indent=2, sort_keys=True))
