"""Bounded evidence for the fixed-G1 pairing-inversion Pollard-rho baseline.

Reads {"seed": int, "trials": int} from stdin and prints a JSON report:

  * Floyd tortoise-and-hare Pollard-rho RUN TO COMPLETION on three small prime
    groups, reporting the mean meeting index mean(k_F) against sqrt(pi*q/2) and
    the success/degeneracy counts (statistical support for the disclosed
    E[k_F] <= sqrt(pi*r/2) expected-cost heuristic of proof.md),
  * full-width BLS12-381 Fp12 arithmetic invariants in the protected basis:
    an order-r GT element g (g^r==1, g!=1), a random target z=g^x, the walk
    invariant Y=g^a*z^b under the real update, and a schoolbook cross-check,
  * an exact recomputation of the submitted cost bound from the protected order.

These are correctness and finite walk-statistics checks ONLY. They do not solve
a production discrete log, do not measure instruction counts, and do not prove
the success probability at r. Extrapolation to GT and 2^127-scale walks is the
explicitly disclosed heuristic of proof.md.
"""
import importlib.util
import json
import math
import random
import sys
from decimal import Decimal, ROUND_CEILING, getcontext
from pathlib import Path

base = Path("/snapshot/files")
if not base.is_dir():
    base = Path(__file__).parent
spec = importlib.util.spec_from_file_location("rho_ref", base / "rho.py")
ref = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ref)

request = json.load(sys.stdin)
seed = int(request["seed"])
trials = int(request["trials"])
coins = random.Random(seed)

profile = json.loads((base / "target-profile.json").read_text())
p = int(profile["field_modulus"], 16)
r = int(profile["subgroup_order"], 16)
assert p == ref.P and r == ref.R

L = 1024           # increments: production value; r-adding walk is near-ideal

# --- 1. Toy-group walk statistics (Floyd run to completion) ----------------
# v5 runs the Floyd walk to its first collision (no budget cut-off) and the
# scored quantity is the EXPECTED iteration count E[k_F].  Here we run the
# EXACT run-to-completion solver on three prime groups spanning two decades and
# measure mean(k_F) against sqrt(pi*q/2) = E[mu+lambda] (the random-map bound
# claimed in proof.md).  The observed ratio ~0.82-0.84 < 1 confirms
# E[k_F] <= sqrt(pi*q/2) with margin, that every run reaches the meeting
# (success fraction ~1), and that degeneracies are absent at these sizes.
walks = []
for q in (100003, 1000003, 10000019):
    def mul(u, v, q=q):
        return (u + v) % q

    def scalar_mul(G, k, q=q):
        g = 1 if G is ref._GEN else G
        return (g * k) % q

    def encode(y):
        return int(y)

    counts = {k: 0 for k in ("success", "degenerate", "cap", "verification_failed")}
    kf_sum = 0
    for _ in range(trials):
        secret = coins.randrange(q)
        got, kf, outcome = ref.rho_dlp_floyd_complete(q, secret, mul, scalar_mul, encode, coins, L=L)
        counts[outcome] += 1
        kf_sum += kf
        if got is not None:
            assert got == secret, (got, secret, q)
    succ = counts["success"]
    mean_kf = kf_sum / trials
    sqrt_bound = math.sqrt(math.pi * q / 2.0)   # E[mu+lambda] random-map value
    walks.append({
        "prime_order": q,
        "trials": trials,
        "outcomes": counts,
        "success_fraction": succ / trials,
        "mean_k_F": mean_kf,
        "sqrt_pi_q_over_2": sqrt_bound,
        "ratio_mean_kF_over_bound": mean_kf / sqrt_bound,
        "bound_holds": mean_kf <= sqrt_bound,
    })

# --- 2. Full-width Fp12 / GT invariant checks ------------------------------
# Build an order-r element of GT via final exponentiation of a random element.
g = None
for _ in range(8):
    seed_coeffs = [coins.randrange(p) for _ in range(12)]
    cand = ref.gt_generator(seed_coeffs, p, r)
    if not ref.fp12_is_one(cand) and ref.fp12_is_one(ref.fp12_pow(cand, r, p)):
        g = cand
        break
assert g is not None, "failed to build order-r GT element"
gt_order_r_check = ref.fp12_is_one(ref.fp12_pow(g, r, p)) and not ref.fp12_is_one(g)

# schoolbook cross-check of fp12_mul on random inputs
def schoolbook(a, b, p=p):
    t = [0] * 23
    for i in range(12):
        for j in range(12):
            t[i + j] = (t[i + j] + a[i] * b[j]) % p
    for k in range(22, 11, -1):
        ck = t[k]
        t[k - 6] = (t[k - 6] + 2 * ck) % p
        t[k - 12] = (t[k - 12] - 2 * ck) % p
        t[k] = 0
    return tuple(t[:12])

aa = tuple(coins.randrange(p) for _ in range(12))
bb = tuple(coins.randrange(p) for _ in range(12))
mul_cross_check = (ref.fp12_mul(aa, bb) == schoolbook(aa, bb)
                   and ref.fp12_mul(aa, bb) == ref.fp12_mul(bb, aa))

# target z = g^x and the walk invariant Y = g^a z^b under the real update
x = coins.randrange(r)
z = ref.fp12_pow(g, x, p)
a_lab = coins.randrange(r)
b_lab = coins.randrange(r)
Y = ref.fp12_mul(ref.fp12_pow(g, a_lab, p), ref.fp12_pow(z, b_lab, p))
invariant_ok = True
for _ in range(6):
    c = coins.randrange(r)
    d = coins.randrange(r)
    Mj = ref.fp12_mul(ref.fp12_pow(g, c, p), ref.fp12_pow(z, d, p))
    Y = ref.fp12_mul(Y, Mj)
    a_lab = (a_lab + c) % r
    b_lab = (b_lab + d) % r
    if Y != ref.fp12_mul(ref.fp12_pow(g, a_lab, p), ref.fp12_pow(z, b_lab, p)):
        invariant_ok = False
        break
# e(P,[x]Q0)=g^x relation modelled in GT: z==g^x reproduced from labels
dlog_consistency = (ref.fp12_pow(g, x, p) == z)

# --- 3. Exact recomputation of the submitted gated expected-work bound ------
getcontext().prec = 80

def dsqrt(x):
    return Decimal(x).sqrt()

def dln2():
    return Decimal(2).ln()

C = 20000
MULTS_PER_ITER = 3                             # Floyd: 1 tortoise + 2 hare mults
R_iter = 2048                                  # non-group instructions per iteration
S = Decimal(2) ** 40                           # lumped setup/recovery/output slack (units)
PI = Decimal("3.14159265358979323846264338327950288419716939937510582")
per_iter = Decimal(MULTS_PER_ITER) + Decimal(R_iter) / Decimal(C)   # 3.1024

# E[k_F] <= sqrt(pi*r/2)  (k_F <= mu+lambda pointwise; E[mu+lambda]=sqrt(pi r/2))
Ekf_bound = dsqrt(PI * Decimal(r) / 2)
W_open = Ekf_bound * per_iter + S               # expected opened-run work
log2_Wopen = W_open.ln() / dln2()

# Run gate: K/2^64; verify the SUCCESS LOWER BOUND (K/2^64)*(1 - 2/r) >= 0.39.
# Opened-run success >= 1 - 1/r - 2^-r >= 1 - 2/r: detected-run recovery
# degeneracy is exactly 1/r (k_F <= K_cap = r-1), plus the cap-hit {T=r} has
# probability <= 2^-r (negligible). This is a lower bound, not an exact value.
GATE_K = ref.GATE_K
GATE_DEN = Decimal(1 << 64)
gate_prob = Decimal(GATE_K) / GATE_DEN
inv_r = Decimal(1) / Decimal(r)
opened_success_lb = Decimal(1) - 2 * inv_r         # <= 1 - 1/r - 2^-r
eff_success = gate_prob * opened_success_lb
gate_ok = eff_success >= Decimal("0.39")

# E[W] = (1 - K/2^64)*1 + (K/2^64)*W_open  <= 1 + (K/2^64)*W_open
EW = (Decimal(1) - gate_prob) * Decimal(1) + gate_prob * W_open
log2_EW = EW.ln() / dln2()
score = (log2_EW * Decimal(10**6)).to_integral_value(rounding=ROUND_CEILING) / Decimal(10**6)

# O(1) memory: two walk states plus the fixed L-entry increment table (~2^20 bytes)
peak_bytes = L * 640 + 8 * 640
mem_log2 = math.log2(peak_bytes)

report = {
    "seed": seed,
    "trials": trials,
    "walks": walks,
    "gt_order_r_check": bool(gt_order_r_check),
    "fp12_mul_cross_check": bool(mul_cross_check),
    "walk_invariant_check": bool(invariant_ok),
    "dlog_consistency_check": bool(dlog_consistency),
    "production_increments_L": 1024,
    "mults_per_iteration": MULTS_PER_ITER,
    "R_iter_instructions": R_iter,
    "per_iteration_units": str(per_iter),
    "slack_units_log2": 40,
    "E_kF_bound_sqrt_pi_r_over_2_log2": str(Ekf_bound.ln() / dln2()),
    "log2_W_open": str(log2_Wopen),
    "gate_K": str(GATE_K),
    "gate_probability": str(gate_prob),
    "opened_run_success_lower_bound": str(opened_success_lb),
    "effective_success": str(eff_success),
    "gate_success_at_least_0_39": bool(gate_ok),
    "log2_E_W": str(log2_EW),
    "peak_memory_log2_bytes": mem_log2,
    "declared_memory_log2_bytes": 21,
    "score_rounded_up": str(score),
    "scope": ("Small prime additive-group walks run to completion (mean k_F vs "
              "sqrt(pi q/2)), full-width Fp12/GT invariant checks, and a gated "
              "expected-work cost recomputation. No production DLP, no E[k_F] "
              "proof at r, no instruction measurement, no verifier acceptance."),
}
print(json.dumps(report))
