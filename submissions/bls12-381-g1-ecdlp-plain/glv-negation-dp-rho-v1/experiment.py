#!/usr/bin/env python3
"""
Verification experiment for BLS12-381 G1 ECDLP Plain:
6-Fold Automorphism (GLV + Negation) Batched DP Pollard's Rho.

Scope:
- Verifies protected BLS12-381 curve parameters, subgroup order r,
  CM endomorphism phi(x,y) = (beta*x, y) = [lambda](x,y), and Montgomery
  canonicalization identities at full 381-bit / 255-bit width.
- Recomputes the exact capped work bound W and verifies 2^(126884525/1000000) >= W.
- Tests both 6-fold (GLV + negation) and 2-fold (negation-only) DP Pollard's rho
  with stateless short-cycle escape (L_max = 6) on two small j=0 curves
  y^2 = x^3 + 4 (p = 7 mod 12, r = 1 mod 3), including identity target x = 0,
  reporting all successes, failures, escapes, degeneracies, and timeouts.

This experiment is correctness and finite-scale walk evidence only.
It does not solve production BLS12-381 DLP or prove production collision times.
"""

from decimal import Decimal, ROUND_CEILING, getcontext
from fractions import Fraction
import json
import math
import random
import sys


# Protected BLS12-381 target-profile constants
BLS_U = -0xD201000000010000
BLS_P = int(
    "1a0111ea397fe69a4b1ba7b6434bacd764774b84f38512bf6730d2a0f6b0f624"
    "1eabfffeb153ffffb9feffffffffaaab",
    16,
)
BLS_R = int(
    "73eda753299d7d483339d80809a1d80553bda402fffe5bfeffffffff00000001",
    16,
)
BLS_COFACTOR_G1 = int("396c8c005555e1568c00aaab0000aaab", 16)
BLS_P0 = (
    int(
        "17f1d3a73197d7942695638c4fa9ac0fc3688c4f9774b905a14e3a3f171bac58"
        "6c55e83ff97a1aeffb3af00adb22c6bb",
        16,
    ),
    int(
        "08b3f481e3aaa0f1a09e30ed741d8ae4fcf5e095d5d00af600db18cb2c04b3ed"
        "d03cc744a2888ae40caa232946c5e7e1",
        16,
    ),
)
BLS_BETA = int(
    "00000000000000005f19672fdf76ce51ba69c6076a0f77eaddb3a93be6f89688"
    "de17d813620a00022e01fffffffefffe",
    16,
)
BLS_LAMBDA = int(
    "73eda753299d7d483339d80809a1d804a7780001fffcb7fcfffffffe00000001",
    16,
)

C_G1 = 2000
BATCH_SIZE = 16384
R_STEP_6 = 800
R_STEP_2 = 240
R_EXTRA = 1 << 100
CLAIMED_NUM = 126884525
CLAIMED_DEN = 1000000


def ec_add(P, Q, p):
    if P is None:
        return Q
    if Q is None:
        return P
    x1, y1 = P
    x2, y2 = Q
    if x1 == x2:
        if (y1 + y2) % p == 0:
            return None
        s = (3 * x1 * x1 * pow(2 * y1, -1, p)) % p
    else:
        s = ((y2 - y1) * pow(x2 - x1, -1, p)) % p
    x3 = (s * s - x1 - x2) % p
    y3 = (s * (x1 - x3) - y1) % p
    return (x3, y3)


def ec_mul(k, P, p):
    k_rem = k
    res = None
    acc = P
    while k_rem > 0:
        if k_rem & 1:
            res = ec_add(res, acc, p)
        acc = ec_add(acc, acc, p)
        k_rem >>= 1
    return res


def splitmix64(x):
    x = (x + 0x9E3779B97F4A7C15) & 0xFFFFFFFFFFFFFFFF
    x = ((x ^ (x >> 30)) * 0xBF58476D1CE4E5B9) & 0xFFFFFFFFFFFFFFFF
    x = ((x ^ (x >> 27)) * 0x94D049BB133111EB) & 0xFFFFFFFFFFFFFFFF
    return (x ^ (x >> 31)) & 0xFFFFFFFFFFFFFFFF


def verify_production_bls12_381(rng):
    assert BLS_R == BLS_U**4 - BLS_U**2 + 1
    assert BLS_P == ((BLS_U - 1) ** 2 * BLS_R) // 3 + BLS_U
    assert BLS_COFACTOR_G1 == ((BLS_U - 1) ** 2) // 3
    assert BLS_P % 12 == 7
    assert BLS_R % 6 == 1

    px, py = BLS_P0
    assert (py * py - (px * px * px + 4)) % BLS_P == 0
    assert ec_mul(BLS_R, BLS_P0, BLS_P) is None

    assert (BLS_BETA * BLS_BETA + BLS_BETA + 1) % BLS_P == 0
    assert BLS_LAMBDA == (-BLS_U * BLS_U) % BLS_R
    assert (BLS_LAMBDA * BLS_LAMBDA + BLS_LAMBDA + 1) % BLS_R == 0
    phi_p0 = ((BLS_BETA * px) % BLS_P, py)
    assert ec_mul(BLS_LAMBDA, BLS_P0, BLS_P) == phi_p0
    phi2_p0 = ((BLS_BETA * BLS_BETA * px) % BLS_P, py)
    assert ec_mul((BLS_LAMBDA * BLS_LAMBDA) % BLS_R, BLS_P0, BLS_P) == phi2_p0

    r_mont = pow(2, 384, BLS_P)
    r_inv = pow(r_mont, -1, BLS_P)
    beta_mont = (BLS_BETA * r_mont) % BLS_P
    mont_checks = 0
    for _ in range(8):
        k = rng.randrange(1, BLS_R)
        pt = ec_mul(k, BLS_P0, BLS_P)
        assert pt is not None and pt[0] != 0 and pt[1] != 0
        x_m = (pt[0] * r_mont) % BLS_P
        y_m = (pt[1] * r_mont) % BLS_P
        neg_y_m = BLS_P - y_m
        assert (y_m & 1) != (neg_y_m & 1)
        x1_m = (x_m * beta_mont * r_inv) % BLS_P
        x2_m = (BLS_P - (x_m + x1_m) % BLS_P) % BLS_P
        assert x1_m == (((BLS_BETA * pt[0]) % BLS_P) * r_mont) % BLS_P
        assert x2_m == (((BLS_BETA * BLS_BETA * pt[0]) % BLS_P) * r_mont) % BLS_P
        assert len({x_m, x1_m, x2_m}) == 3
        mont_checks += 1

    return {
        "bls12_381_parameterization_ok": True,
        "p_bit_length": BLS_P.bit_length(),
        "r_bit_length": BLS_R.bit_length(),
        "generator_order_r_ok": True,
        "glv_endomorphism_ok": True,
        "montgomery_6fold_checks_passed": mont_checks,
    }


def verify_exact_cost_and_score():
    getcontext().prec = 80
    n6 = (BLS_R - 1) // 6 + 1
    n2 = (BLS_R - 1) // 2 + 1
    sqrt_n6_ceil = math.isqrt(n6) + (1 if math.isqrt(n6) ** 2 < n6 else 0)
    sqrt_n2_ceil = math.isqrt(n2) + (1 if math.isqrt(n2) ** 2 < n2 else 0)

    s6 = (6 * sqrt_n6_ceil + 5 * BATCH_SIZE - 1) // (5 * BATCH_SIZE)
    t6 = BATCH_SIZE * s6
    h6 = t6
    r6 = t6 * R_STEP_6 + R_EXTRA
    w6 = Decimal(h6 * C_G1 + r6) / Decimal(C_G1)
    log2_w6 = w6.ln() / Decimal(2).ln()
    scaled6 = int((log2_w6 * Decimal(10**6)).to_integral_value(rounding=ROUND_CEILING))
    assert scaled6 == CLAIMED_NUM
    assert Decimal(2) ** (Decimal(CLAIMED_NUM) / Decimal(CLAIMED_DEN)) >= w6

    s2 = (6 * sqrt_n2_ceil + 5 * BATCH_SIZE - 1) // (5 * BATCH_SIZE)
    t2 = BATCH_SIZE * s2
    w2 = Decimal(t2 * C_G1 + t2 * R_STEP_2 + R_EXTRA) / Decimal(C_G1)
    log2_w2 = w2.ln() / Decimal(2).ln()
    scaled2 = int((log2_w2 * Decimal(10**6)).to_integral_value(rounding=ROUND_CEILING))

    red6 = Fraction(CLAIMED_NUM, CLAIMED_DEN)
    return {
        "N6": str(n6),
        "batch_size_B": BATCH_SIZE,
        "batch_steps_S6": str(s6),
        "total_walk_steps_T6": str(t6),
        "H_total": str(h6),
        "R_total": str(r6),
        "log2_W6_exact": f"{log2_w6:.12f}",
        "claimed_score_decimal": f"{CLAIMED_NUM / CLAIMED_DEN:.6f}",
        "claimed_score_rational": f"{CLAIMED_NUM}/{CLAIMED_DEN}",
        "claimed_score_reduced": f"{red6.numerator}/{red6.denominator}",
        "bound_inequality_holds": True,
        "comparator_2fold_log2_W": f"{log2_w2:.12f}",
        "comparator_2fold_ceil6": f"{scaled2 / 10**6:.6f}",
    }


def make_small_curve(p, r, P0):
    assert p % 12 == 7 and r % 6 == 1
    assert (P0[1] * P0[1] - (P0[0] ** 3 + 4)) % p == 0
    assert ec_mul(r, P0, p) is None
    g = 2
    while pow(g, (p - 1) // 3, p) == 1:
        g += 1
    beta = pow(g, (p - 1) // 3, p)
    gr = 2
    while pow(gr, (r - 1) // 3, r) == 1:
        gr += 1
    lam = pow(gr, (r - 1) // 3, r)
    if ec_mul(lam, P0, p)[0] != (beta * P0[0]) % p:
        lam = (lam * lam) % r
    assert ec_mul(lam, P0, p) == ((beta * P0[0]) % p, P0[1])
    return {"p": p, "r": r, "P0": P0, "beta": beta, "lam": lam}


def run_dp_rho_trial(curve, mode, rng, step_budget, x_true, m=64, dp_bits=4, L_max=6):
    p, r, P0, beta, lam = (
        curve["p"],
        curve["r"],
        curve["P0"],
        curve["beta"],
        curve["lam"],
    )
    lam2 = (lam * lam) % r
    T = None if x_true == 0 else ec_mul(x_true, P0, p)
    if T is None:
        return {"success": (x_true == 0), "steps": 0, "escapes": 0, "timeouts": 0, "degeneracies": 0}

    K0 = rng.getrandbits(64)
    A0 = rng.getrandbits(64) | 1
    M, cd = [], []
    for _ in range(m):
        c, d = rng.randrange(r), rng.randrange(r)
        M.append(ec_add(ec_mul(c, P0, p), ec_mul(d, T, p), p))
        cd.append((c, d))

    def canon(P):
        if P is None:
            return None, 1
        x0, y = P
        if mode == 2:
            xc, mult = x0, 1
        else:
            x1 = (beta * x0) % p
            x2 = (p - (x0 + x1) % p) % p
            if x0 <= x1 and x0 <= x2:
                xc, mult = x0, 1
            elif x1 <= x0 and x1 <= x2:
                xc, mult = x1, lam
            else:
                xc, mult = x2, lam2
        if y & 1:
            return (xc, p - y), (-mult) % r
        return (xc, y), mult

    def h64(x_val):
        return splitmix64(((x_val ^ K0) * A0) & 0xFFFFFFFFFFFFFFFF)

    def replay_trail(a0, b0, target_x):
        P_init = ec_add(ec_mul(a0, P0, p), ec_mul(b0, T, p), p)
        P, mult = canon(P_init)
        a, b = (a0 * mult) % r, (b0 * mult) % r
        hist = [(P, a, b)]
        for _ in range(timeout + 2):
            z = h64(P[0])
            j = z & (m - 1)
            Q = ec_add(P, M[j], p)
            an = (a + cd[j][0]) % r
            bn = (b + cd[j][1]) % r
            P, mult = canon(Q)
            a, b = (an * mult) % r, (bn * mult) % r
            zn = h64(P[0])
            if (zn >> (64 - dp_bits)) == 0:
                assert P[0] == target_x
                return a, b
            found_idx = -1
            for idx, (hp, _, _) in enumerate(hist):
                if hp[0] == P[0]:
                    found_idx = idx
                    break
            if found_idx != -1:
                cycle = hist[found_idx:]
                R_star, a_star, b_star = min(cycle, key=lambda item: item[0][0])
                Q2 = ec_add(R_star, R_star, p)
                P, mult = canon(Q2)
                a, b = (2 * a_star * mult) % r, (2 * b_star * mult) % r
                zn = h64(P[0])
                hist = [(P, a, b)]
                if (zn >> (64 - dp_bits)) == 0:
                    assert P[0] == target_x
                    return a, b
            else:
                hist.append((P, a, b))
                if len(hist) > L_max:
                    hist.pop(0)
        raise RuntimeError("Replay failed to reach DP")

    timeout = 20 * (1 << dp_bits)
    dp_table = {}
    steps_used = 0
    escapes = 0
    timeouts = 0
    degeneracies = 0

    while steps_used < step_budget:
        a0, b0 = rng.randrange(r), rng.randrange(r)
        P_init = ec_add(ec_mul(a0, P0, p), ec_mul(b0, T, p), p)
        if P_init is None:
            if b0 != 0:
                x_rec = (-a0 * pow(b0, -1, r)) % r
                if ec_mul(x_rec, P0, p) == T:
                    return {"success": True, "steps": steps_used, "escapes": escapes, "timeouts": timeouts, "degeneracies": degeneracies}
            continue
        P, _ = canon(P_init)
        hist = [P]
        t_steps = 0
        while t_steps < timeout and steps_used < step_budget:
            z = h64(P[0])
            j = z & (m - 1)
            Q = ec_add(P, M[j], p)
            steps_used += 1
            t_steps += 1
            if Q is None:
                break
            P, _ = canon(Q)
            zn = h64(P[0])
            if (zn >> (64 - dp_bits)) == 0:
                if P[0] in dp_table:
                    a0_prev, b0_prev = dp_table[P[0]]
                    a1, b1 = replay_trail(a0_prev, b0_prev, P[0])
                    a2, b2 = replay_trail(a0, b0, P[0])
                    db = (b2 - b1) % r
                    if db != 0:
                        x_rec = ((a1 - a2) * pow(db, -1, r)) % r
                        if ec_mul(x_rec, P0, p) == T:
                            assert x_rec == x_true
                            return {"success": True, "steps": steps_used, "escapes": escapes, "timeouts": timeouts, "degeneracies": degeneracies}
                    else:
                        degeneracies += 1
                else:
                    dp_table[P[0]] = (a0, b0)
                break
            found_idx = -1
            for idx, hp in enumerate(hist):
                if hp[0] == P[0]:
                    found_idx = idx
                    break
            if found_idx != -1:
                cycle = hist[found_idx:]
                R_star = min(cycle, key=lambda pt: pt[0])
                Q2 = ec_add(R_star, R_star, p)
                if Q2 is None:
                    break
                P, _ = canon(Q2)
                zn = h64(P[0])
                hist = [P]
                escapes += 1
                steps_used += 1
                t_steps += 1
                if (zn >> (64 - dp_bits)) == 0:
                    if P[0] in dp_table:
                        a0_prev, b0_prev = dp_table[P[0]]
                        a1, b1 = replay_trail(a0_prev, b0_prev, P[0])
                        a2, b2 = replay_trail(a0, b0, P[0])
                        db = (b2 - b1) % r
                        if db != 0:
                            x_rec = ((a1 - a2) * pow(db, -1, r)) % r
                            if ec_mul(x_rec, P0, p) == T:
                                assert x_rec == x_true
                                return {"success": True, "steps": steps_used, "escapes": escapes, "timeouts": timeouts, "degeneracies": degeneracies}
                        else:
                            degeneracies += 1
                    else:
                        dp_table[P[0]] = (a0, b0)
                    break
            else:
                hist.append(P)
                if len(hist) > L_max:
                    hist.pop(0)
        else:
            if t_steps >= timeout:
                timeouts += 1

    return {"success": False, "steps": steps_used, "escapes": escapes, "timeouts": timeouts, "degeneracies": degeneracies}


def main():
    params = {"seed": 20261206, "trials": 128}
    raw = ""
    if len(sys.argv) > 1:
        arg = sys.argv[1]
        try:
            with open(arg, "r", encoding="utf-8") as f:
                raw = f.read().strip()
        except OSError:
            raw = arg.strip()
    elif not sys.stdin.isatty():
        raw = sys.stdin.read().strip()
    if raw:
        params.update(json.loads(raw))

    seed = int(params["seed"])
    trials = int(params["trials"])
    rng = random.Random(seed)

    prod_checks = verify_production_bls12_381(rng)
    cost_checks = verify_exact_cost_and_score()

    curves = [
        make_small_curve(18427, 6229, (13683, 6075)),
        make_small_curve(60091, 20011, (34818, 7944)),
    ]

    small_results = []
    for c in curves:
        id_res = run_dp_rho_trial(c, 6, rng, 10, 0)
        assert id_res["success"] is True

        for mode in (6, 2):
            n_eff = (c["r"] - 1) // mode + 1
            budget = int(math.ceil(1.20 * math.sqrt(n_eff))) + 16
            wins = 0
            tot_esc = 0
            tot_to = 0
            tot_deg = 0
            for _ in range(trials):
                x_true = rng.randrange(0, c["r"])
                res = run_dp_rho_trial(c, mode, rng, budget, x_true, m=64, dp_bits=4, L_max=6)
                wins += int(res["success"])
                tot_esc += res["escapes"]
                tot_to += res["timeouts"]
                tot_deg += res["degeneracies"]
            small_results.append(
                {
                    "p": c["p"],
                    "r": c["r"],
                    "mode_fold": mode,
                    "N_eff": n_eff,
                    "step_budget": budget,
                    "trials": trials,
                    "successes": wins,
                    "failures": trials - wins,
                    "empirical_success_rate": round(wins / trials, 4),
                    "theoretical_ideal_rate_c120": round(1.0 - math.exp(-0.72), 4),
                    "total_cycle_escapes": tot_esc,
                    "total_timeouts": tot_to,
                    "total_degeneracies": tot_deg,
                }
            )

    out = {
        "seed": seed,
        "trials": trials,
        "production_bls12_381_checks": prod_checks,
        "exact_cost_and_score": cost_checks,
        "small_curve_walks": small_results,
        "scope_note": (
            "Small-group correctness, endomorphism/Montgomery verification, and finite-scale "
            "walk statistics only. Does not solve production BLS12-381 DLP or prove production "
            "collision-time bounds."
        ),
    }
    print(json.dumps(out, indent=2))


if __name__ == "__main__":
    main()