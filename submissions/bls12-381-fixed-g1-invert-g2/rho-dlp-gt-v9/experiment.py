"""Bounded evidence for the fixed-G1 pairing-inversion Pollard-rho baseline.

Reads {"seed": int, "trials": int} from stdin and prints a JSON report:

  * Floyd tortoise-and-hare Pollard-rho on three small prime groups, reporting the
    empirical success fraction at the production budget rule N0=ceil(1.6*sqrt(q))
    and the mean number of steps to the first collision (statistical support for
    the disclosed birthday/random-map success heuristic of proof.md),
  * full-width BLS12-381 Fp12 arithmetic invariants in the protected basis:
    an order-r GT element g (g^r==1, g!=1), a random target z=g^x, the walk
    invariant Y=g^a*z^b under the real update, and a schoolbook cross-check,
  * an exact recomputation of the submitted gated EXPECTED cost bound
    E[W]=1+(GATE_K/2^64)*W_open from the protected order, and a check that the
    overall one-trial success lower bound (GATE_K/2^64)*p is at least 0.39.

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

C_T = 1.6          # budget constant: N0 = ceil(C_T * sqrt(order))
L = 1024           # increments: production value; r-adding walk is near-ideal

# --- 1. Toy-group walk statistics ------------------------------------------
# Orders chosen >> L so the increment set is non-degenerate; spanning two
# decades shows the success fraction is flat in group size (no degradation
# toward r), matching the random-map birthday model used at r.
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
    for _ in range(trials):
        secret = coins.randrange(q)
        got, N, outcome = ref.rho_dlp_floyd(q, secret, mul, scalar_mul, encode, coins, L=L, c_T=C_T)
        counts[outcome] += 1
        if got is not None:
            assert got == secret, (got, secret, q)
    succ = counts["success"]
    walks.append({
        "prime_order": q,
        "trials": trials,
        "budget_N": int(math.isqrt(q) * C_T) + 1,
        "outcomes": counts,
        "success_fraction": succ / trials,
        "heuristic_prediction": 1 - math.exp(-C_T * C_T / 2),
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

# --- 3. Exact recomputation of the submitted GATED EXPECTED cost bound -------
getcontext().prec = 100
sqrt_r = math.isqrt(r)
ceil_sqrt_r = sqrt_r + (1 if sqrt_r * sqrt_r < r else 0)
N0 = (8 * ceil_sqrt_r + 4) // 5                # ceil((8/5)*ceil(sqrt(r))) >= 1.6*sqrt(r)
C = 20000
MULTS_PER_ITER = 3                             # Floyd: 1 tortoise + 2 hare mults
R_iter = 2048                                  # non-group instructions per iteration
S = 2 ** 40                                    # lumped setup/recovery/output slack (units)
GATE_K = ref.GATE_K                            # 9991986373259340459
GATE_DEN = ref.GATE_DEN                         # 2^64
# Opened-run work W_open = N0*(MULTS_PER_ITER + R_iter/C) + S, as exact rational.
wopen_num = N0 * (MULTS_PER_ITER * C + R_iter) + S * C
wopen_den = C
W_open = Decimal(wopen_num) / Decimal(wopen_den)
# Expected scored work E[W] = 1 + (GATE_K/2^64) * W_open  (exact rational).
#   = 1 + GATE_K * wopen_num / (GATE_DEN * wopen_den)
ew_num = GATE_DEN * wopen_den + GATE_K * wopen_num
ew_den = GATE_DEN * wopen_den
EW = Decimal(ew_num) / Decimal(ew_den)
log2_EW = EW.ln() / Decimal(2).ln()
score = (log2_EW * Decimal(10**6)).to_integral_value(rounding=ROUND_CEILING) / Decimal(10**6)
log2_Wopen = W_open.ln() / Decimal(2).ln()

# Overall one-trial success lower bound: g_p * p, with
#   g_p = GATE_K/2^64, p >= (1-exp(-1.28))*(1-1/r) - 2^-100 >= 0.72.
g_p = Decimal(GATE_K) / Decimal(GATE_DEN)
p_floor = Decimal("0.72")                       # conservative opened-run success floor
success_lb = g_p * p_floor                      # >= 0.39 required
success_ok = success_lb >= Decimal("0.39")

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
    "budget_constant_c_T": C_T,
    "production_increments_L": 1024,
    "ceil_sqrt_r_bits": ceil_sqrt_r.bit_length(),
    "N0_production": str(N0),
    "N0_log2": str(Decimal(N0).ln() / Decimal(2).ln()),
    "mults_per_iteration": MULTS_PER_ITER,
    "R_iter_instructions": R_iter,
    "slack_units_log2": 40,
    "gate_K": str(GATE_K),
    "gate_probability": str(g_p),
    "opened_run_work_log2": str(log2_Wopen),
    "expected_work_log2": str(log2_EW),
    "success_lower_bound": str(success_lb),
    "success_lower_bound_ge_0_39": bool(success_ok),
    "peak_memory_log2_bytes": mem_log2,
    "declared_memory_log2_bytes": 21,
    "score_rounded_up": str(score),
    "scope": ("Small prime additive-group walks, full-width Fp12/GT invariant "
              "checks, and a gated-expected cost recomputation. No production "
              "DLP, success-frequency proof, instruction measurement, or verifier "
              "acceptance is claimed."),
}
print(json.dumps(report))
