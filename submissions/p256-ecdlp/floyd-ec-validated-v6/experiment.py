"""Combined evidence experiment for proof.md Sections 2 and 3.

Part A: an empirical success-rate measurement of the exact construction
(Section 1) -- a k=20 table-based r-adding walk with Floyd slow/fast
cycle detection -- on a fixed, small, verified prime-order elliptic curve
(y^2 = x^3 + 519x + 219 over F_1009, point P0=(1,235) of prime order
1033), at the same budget formula T=ceil(sqrt(pi*order/2)) scaled to this
curve's order. Not Z_n: Z_n's simple additive structure can create
correlations a real elliptic-curve group law does not have, so it is not
used here. This is evidence at toy scale only; it does not establish
production curve behavior or the heuristic's exact validity at r~2^256.

Part B: a limb-level simulation, in real 64-bit-masked Python integer
arithmetic (not symbolic big integers), of the word-operation ledger's A
(256-bit modular add with explicit carry capture), M (bit-serial modular
multiply built from A), I (Fermat inversion built from M), and
WIDEREDUCE (384-bit wide-sample reduction built from A) primitives from
Section 3, checked against direct computation for both modulus p (the
P-256 field) and modulus r (the P-256 subgroup order), including the
specific (m-1)+(m-1) counterexample for A. This establishes functional
correctness of the described limb-level sequences, not production
AArch64 instruction timing.

Reads a single JSON object from stdin: {"rho_trials": int, "kernel_trials": int}.
Writes a JSON object to stdout with both parts' results.
"""
import json
import math
import random
import sys

# ---------- Part A: EC rho success-rate measurement ----------

P_FIELD = 1009
A_COEFF = 519
B_COEFF = 219
ORDER = 1033
P0 = (1, 235)


def ec_add(P, Q, p=P_FIELD, a=A_COEFF):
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


def ec_mul(k, P):
    R = None
    Q = P
    while k > 0:
        if k & 1:
            R = ec_add(R, Q)
        Q = ec_add(Q, Q)
        k >>= 1
    return R


def rho_budget_T(n):
    return math.ceil(math.sqrt(math.pi * n / 2))


def rho_trial(k, seed):
    rng = random.Random(seed)
    x_secret = rng.randrange(0, ORDER)
    Q = ec_mul(x_secret, P0)
    table = [(rng.randrange(1, ORDER), rng.randrange(1, ORDER)) for _ in range(k)]
    r_table = [ec_add(ec_mul(aj, P0), ec_mul(bj, Q)) for aj, bj in table]

    def step(X, c, d):
        j = 0 if X is None else (X[0] % k)
        aj, bj = table[j]
        return ec_add(X, r_table[j]), (c + aj) % ORDER, (d + bj) % ORDER

    c0, d0 = rng.randrange(0, ORDER), rng.randrange(0, ORDER)
    X0 = ec_add(ec_mul(c0, P0), ec_mul(d0, Q))
    slow = (X0, c0, d0)
    fast = (X0, c0, d0)
    T = rho_budget_T(ORDER)
    for _ in range(T):
        slow = step(*slow)
        fast = step(*step(*fast))
        if slow[0] == fast[0]:
            _, ci, di = slow
            _, cj, dj = fast
            db = (dj - di) % ORDER
            da = (ci - cj) % ORDER
            if db == 0 and da == 0:
                return "degenerate"
            for cand in range(ORDER):
                if (cand * db) % ORDER == da:
                    return "correct" if cand == x_secret else "wrong"
            return "wrong"
    return "timeout"


def run_rho(trials: int) -> dict:
    trials = max(1, min(trials, 3000))
    counts = {"correct": 0, "wrong": 0, "degenerate": 0, "timeout": 0}
    for seed in range(trials):
        counts[rho_trial(20, seed)] += 1
    success_rate = counts["correct"] / trials
    ideal = 1 - math.exp(-math.pi / 4)
    return {
        "curve_field_p": P_FIELD,
        "curve_order": ORDER,
        "budget_T": rho_budget_T(ORDER),
        "trials": trials,
        "counts": counts,
        "measured_success_rate": success_rate,
        "ideal_random_mapping_prediction": ideal,
        "required_threshold": 0.39,
        "meets_required_threshold": success_rate >= 0.39,
    }


# ---------- Part B: kernel arithmetic simulation ----------

P_FP = int(
    "ffffffff00000001000000000000000000000000ffffffffffffffffffffffff", 16
)
R_ORDER = int(
    "ffffffff00000000ffffffffffffffffbce6faada7179e84f3b9cac2fc632551", 16
)
MASK64 = (1 << 64) - 1


def to_limbs(x: int, n: int) -> list:
    return [(x >> (64 * i)) & MASK64 for i in range(n)]


def from_limbs(limbs: list) -> int:
    v = 0
    for i, l in enumerate(limbs):
        v |= l << (64 * i)
    return v


def kA(a: int, b: int, mod: int, n: int = 4) -> int:
    a_l = to_limbs(a, n)
    b_l = to_limbs(b, n)
    carry = 0
    sum_l = []
    for i in range(n):
        s = a_l[i] + b_l[i] + carry
        sum_l.append(s & MASK64)
        carry = s >> 64
    full_sum = from_limbs(sum_l) + (carry << (64 * n))
    trial = full_sum - mod
    return trial if trial >= 0 else full_sum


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
    fails = sum(
        1 for _ in range(trials)
        if kM((a := rng.randrange(0, mod)), (b := rng.randrange(0, mod)), mod) != (a * b) % mod
    )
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
    fails = sum(1 for _ in range(trials) if k_wide_reduce((v := rng.getrandbits(384)), mod) != v % mod)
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
    rho_trials = int(payload.get("rho_trials", 500))
    kernel_trials = int(payload.get("kernel_trials", 300))
    print(json.dumps({
        "ec_rho_success_rate": run_rho(rho_trials),
        "kernel_arithmetic_simulation": run_kernel(kernel_trials),
    }))


if __name__ == "__main__":
    main()
