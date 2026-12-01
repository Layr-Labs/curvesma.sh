"""Combined evidence experiment for proof.md Sections 2 and 3.

Part A (`ec_rho_success_rate`): an empirical success-rate measurement of
the construction in Section 1 -- a k=20 table-based r-adding walk with
Floyd slow/fast cycle detection -- run on FIVE fixed, independently
verified, prime-order elliptic curves (not Z_n, whose simple additive
structure can create correlations a real curve's group law does not
have), at the same budget formula T=ceil(sqrt(pi*order/2)) scaled to
each curve's own order. Every curve listed below is run unconditionally
on every invocation (the "trials" input controls only how many
independent walks are run per curve, not which curves run), so the
multi-curve claim is backed by this single executable entrypoint, not by
external, unreproduced calibration. Follows the production construction
as closely as a toy of this size reasonably can: table coefficients and
the random start are drawn from [0,order) (including 0) via a
wide-sample-then-reduce method mirroring the production 384-bit-over-
256-bit margin scaled to each toy's size; the identity-target case
(secret 0, Q=infinity) is handled by the same direct shortcut the
production construction uses; and recovery uses the modular-inverse
formula x=(c_i-c_j)*(d_j-d_i)^{-1} mod order (every order below is
prime), not an exhaustive scalar search. This is evidence at toy scale
only; it does not establish production curve behavior or the
heuristic's exact validity at r~2^256.

Part B (`kernel_arithmetic_simulation`): a literal limb-by-limb
simulation, in real 64-bit-masked Python integer arithmetic with explicit
borrow propagation across limbs (not a full-precision Python-integer
shortcut after an initial masking step), of the exact instruction
sequence proof.md Section 3 describes for the modular-addition kernel A
(4-limb ADDS/ADCS add, a CSET-captured 5th limb, a 5-limb SBCS
borrow-propagating trial subtraction, and a per-limb CSEL conditional
select driven by the single final borrow flag), and of M (bit-serial
modular multiply built from A), I (Fermat inversion built from M), and
WIDEREDUCE (384-bit wide-sample reduction built from A), each checked
against direct computation for both modulus p (the P-256 field) and
modulus r (the P-256 subgroup order), including the specific
(m-1)+(m-1) counterexample for A.

Reads a single JSON object from stdin: {"rho_trials": int, "kernel_trials": int}.
Writes a JSON object to stdout with both parts' results.
"""
import json
import math
import random
import sys

# ---------- Part A: EC rho success-rate measurement, 5 fixed curves ----------
# Each entry: (field p, curve coefficient a, curve coefficient b, point
# order, base point P0). Each curve was independently verified before
# being hardcoded here: discriminant 4a^3+27b^2 != 0 mod p (non-singular),
# P0 on the curve, order*P0 = infinity, (order-1)*P0 != infinity.
CURVES = [
    {"p": 1009, "a": 519, "b": 219, "order": 1033, "P0": (1, 235)},
    {"p": 1009, "a": 141, "b": 143, "order": 991, "P0": (0, 446)},
    {"p": 3001, "a": 1159, "b": 1467, "order": 3019, "P0": (1, 714)},
    {"p": 5003, "a": 1251, "b": 2687, "order": 4987, "P0": (0, 1917)},
    {"p": 10007, "a": 4203, "b": 4719, "order": 9973, "P0": (0, 2755)},
]
_MARGIN_FLOOR_BITS = 16


def wide_sample(rng: random.Random, modulus: int) -> int:
    margin = max(_MARGIN_FLOOR_BITS, modulus.bit_length())
    v = rng.getrandbits(modulus.bit_length() + margin)
    return v % modulus


def ec_add(P, Q, p, a):
    if P is None:
        return Q
    if Q is None:
        return P
    x1, y1 = P
    x2, y2 = Q
    if x1 == x2 and (y1 + y2) % p == 0:
        return None
    if P == Q:
        lam = (3 * x1 * x1 + a) * pow(2 * y1, p - 2, p) % p
    else:
        lam = (y2 - y1) * pow((x2 - x1) % p, p - 2, p) % p
    x3 = (lam * lam - x1 - x2) % p
    y3 = (lam * (x1 - x3) - y1) % p
    return (x3, y3)


def ec_mul(k, P, p, a):
    R = None
    Q = P
    while k > 0:
        if k & 1:
            R = ec_add(R, Q, p, a)
        Q = ec_add(Q, Q, p, a)
        k >>= 1
    return R


def rho_budget_T(n):
    return math.ceil(math.sqrt(math.pi * n / 2))


def rho_trial(curve, k, seed):
    p, a_coeff, order, P0 = curve["p"], curve["a"], curve["order"], curve["P0"]
    rng = random.Random(seed)
    x_secret = wide_sample(rng, order)

    if x_secret == 0:
        return "correct"

    Q = ec_mul(x_secret, P0, p, a_coeff)
    table = [(wide_sample(rng, order), wide_sample(rng, order)) for _ in range(k)]
    r_table = [
        ec_add(ec_mul(aj, P0, p, a_coeff), ec_mul(bj, Q, p, a_coeff), p, a_coeff)
        for aj, bj in table
    ]

    def step(X, c, d):
        j = 0 if X is None else (X[0] % k)
        aj, bj = table[j]
        return ec_add(X, r_table[j], p, a_coeff), (c + aj) % order, (d + bj) % order

    c0, d0 = wide_sample(rng, order), wide_sample(rng, order)
    X0 = ec_add(ec_mul(c0, P0, p, a_coeff), ec_mul(d0, Q, p, a_coeff), p, a_coeff)
    slow = (X0, c0, d0)
    fast = (X0, c0, d0)
    T = rho_budget_T(order)
    for _ in range(T):
        slow = step(*slow)
        fast = step(*step(*fast))
        if slow[0] == fast[0]:
            _, ci, di = slow
            _, cj, dj = fast
            db = (dj - di) % order
            da = (ci - cj) % order
            if db == 0 and da == 0:
                return "degenerate"
            cand = (da * pow(db, order - 2, order)) % order
            return "correct" if cand == x_secret else "wrong"
    return "timeout"


def run_one_curve(curve: dict, trials: int) -> dict:
    counts = {"correct": 0, "wrong": 0, "degenerate": 0, "timeout": 0}
    for seed in range(trials):
        counts[rho_trial(curve, 20, seed)] += 1
    success_rate = counts["correct"] / trials
    return {
        "curve_field_p": curve["p"],
        "curve_order": curve["order"],
        "budget_T": rho_budget_T(curve["order"]),
        "trials": trials,
        "counts": counts,
        "measured_success_rate": success_rate,
    }


def run_rho(trials: int) -> dict:
    trials = max(1, min(trials, 1500))
    per_curve = [run_one_curve(curve, trials) for curve in CURVES]
    rates = [c["measured_success_rate"] for c in per_curve]
    ideal = 1 - math.exp(-math.pi / 4)
    return {
        "per_curve": per_curve,
        "min_measured_success_rate": min(rates),
        "max_measured_success_rate": max(rates),
        "ideal_random_mapping_prediction": ideal,
        "required_threshold": 0.39,
        "meets_required_threshold_on_every_curve": all(r >= 0.39 for r in rates),
        "total_wrong_across_all_curves": sum(c["counts"]["wrong"] for c in per_curve),
    }


# ---------- Part B: literal limb-level kernel arithmetic simulation ----------

P_FP = int(
    "ffffffff00000001000000000000000000000000ffffffffffffffffffffffff", 16
)
R_ORDER = int(
    "ffffffff00000000ffffffffffffffffbce6faada7179e84f3b9cac2fc632551", 16
)
MASK64 = (1 << 64) - 1
LIMBS = 4


def to_limbs(x: int, n: int = LIMBS) -> list:
    return [(x >> (64 * i)) & MASK64 for i in range(n)]


def from_limbs(limbs: list) -> int:
    v = 0
    for i, l in enumerate(limbs):
        v |= l << (64 * i)
    return v


def kA(a: int, b: int, mod: int, n: int = LIMBS) -> int:
    a_l = to_limbs(a, n)
    b_l = to_limbs(b, n)
    m_l = to_limbs(mod, n)

    carry = 0
    sum_l = []
    for i in range(n):
        s = a_l[i] + b_l[i] + carry
        sum_l.append(s & MASK64)
        carry = s >> 64
    fifth = carry

    minuend = sum_l + [fifth]
    subtrahend = m_l + [0]
    diff_l = []
    borrow = 0
    for i in range(n + 1):
        d = minuend[i] - subtrahend[i] - borrow
        if d < 0:
            d += 1 << 64
            borrow = 1
        else:
            borrow = 0
        diff_l.append(d & MASK64)
    no_borrow = borrow == 0

    result_l = [diff_l[i] if no_borrow else minuend[i] for i in range(n)]
    return from_limbs(result_l)


def kM(a: int, b: int, mod: int, bits: int = 256) -> int:
    result = 0
    for i in range(bits - 1, -1, -1):
        result = kA(result, result, mod)
        if (b >> i) & 1:
            result = kA(result, a, mod)
    return result


def kI(a: int, mod: int, bits: int = 256) -> int:
    e = mod - 2
    result = 1
    for i in range(bits - 1, -1, -1):
        result = kM(result, result, mod)
        if (e >> i) & 1:
            result = kM(result, a, mod)
    return result


def k_wide_reduce(v: int, mod: int, bits: int = 384) -> int:
    rem = 0
    for i in range(bits - 1, -1, -1):
        rem = kA(rem, rem, mod)
        if (v >> i) & 1:
            rem = kA(rem, 1, mod)
    return rem


def check_A(mod: int, rng: random.Random, trials: int) -> dict:
    fails = 0
    counterexample_ok = kA(mod - 1, mod - 1, mod) == (2 * mod - 2) % mod
    edge_cases = [
        (0, 0), (0, mod - 1), (mod - 1, 0), (mod - 1, mod - 1),
        (1, mod - 1), (mod - 1, 1), (mod // 2, mod // 2), (mod - 2, mod - 1),
    ]
    for a, b in edge_cases:
        if kA(a, b, mod) != (a + b) % mod:
            fails += 1
    for _ in range(trials):
        a = rng.randrange(0, mod)
        b = rng.randrange(0, mod)
        if kA(a, b, mod) != (a + b) % mod:
            fails += 1
    return {
        "counterexample_(mod-1)+(mod-1)_correct": counterexample_ok,
        "trials": trials + len(edge_cases),
        "fails": fails,
    }


def check_M(mod: int, rng: random.Random, trials: int) -> dict:
    fails = 0
    for _ in range(trials):
        a = rng.randrange(0, mod)
        b = rng.randrange(0, mod)
        if kM(a, b, mod) != (a * b) % mod:
            fails += 1
    return {"trials": trials, "fails": fails}


def check_I(mod: int, rng: random.Random, trials: int) -> dict:
    fails = 0
    for _ in range(trials):
        a = rng.randrange(1, mod)
        inv = kI(a, mod)
        if inv != pow(a, mod - 2, mod) or (inv * a) % mod != 1:
            fails += 1
    return {"trials": trials, "fails": fails}


def check_wide_reduce(mod: int, rng: random.Random, trials: int) -> dict:
    fails = 0
    for _ in range(trials):
        v = rng.getrandbits(384)
        if k_wide_reduce(v, mod) != v % mod:
            fails += 1
    return {"trials": trials, "fails": fails}


def run_kernel(trials: int) -> dict:
    trials = max(10, min(trials, 3000))
    m_trials = max(5, trials // 10)
    i_trials = max(3, trials // 50)
    rng = random.Random(1)
    result = {
        "A_trials_per_modulus": trials, "M_trials_per_modulus": m_trials,
        "I_trials_per_modulus": i_trials, "wide_reduce_trials": trials,
    }
    for name, mod in (("p", P_FP), ("r", R_ORDER)):
        result[f"A_mod_{name}"] = check_A(mod, rng, trials)
        result[f"M_mod_{name}"] = check_M(mod, rng, m_trials)
        result[f"I_mod_{name}"] = check_I(mod, rng, i_trials)
    result["wide_reduce_mod_r"] = check_wide_reduce(R_ORDER, rng, trials)
    total_fails = sum(v["fails"] for k, v in result.items() if isinstance(v, dict) and "fails" in v)
    result["total_fails"] = total_fails
    result["all_passed"] = total_fails == 0
    return result


def main() -> None:
    raw = sys.stdin.read()
    payload = json.loads(raw) if raw.strip() else {}
    rho_trials = int(payload.get("rho_trials", 300))
    kernel_trials = int(payload.get("kernel_trials", 300))
    print(json.dumps({
        "ec_rho_success_rate": run_rho(rho_trials),
        "kernel_arithmetic_simulation": run_kernel(kernel_trials),
    }))


if __name__ == "__main__":
    main()
