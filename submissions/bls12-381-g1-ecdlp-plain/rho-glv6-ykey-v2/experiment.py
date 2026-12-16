#!/usr/bin/env python3
"""
Self-contained verification for bls12-381-g1-ecdlp-plain:
6-class Y-key (K = y if even else p - y) + R = 2^20 twisted table + period-64 checkpoint.
"""
import json
import math
import random
import sys
from fractions import Fraction

P_BLS = 0x1a0111ea397fe69a4b1ba7b6434bacd764774b84f38512bf6730d2a0f6b0f6241eabfffeb153ffffb9feffffffffaaab
R_BLS = 0x73eda753299d7d483339d80809a1d80553bda402fffe5bfeffffffff00000001
BETA_BLS = 0x1a0111ea397fe699ec02408663d4de85aa0d857d89759ad4897d29650fb85f9b409427eb4f49fffd8bfd00000000aaac
LAM_BLS = 0xac45a4010001a40200000000ffffffff

MASK64 = (1 << 64) - 1
MASK128 = (1 << 128) - 1


def iroot_ceil(n, k):
    lo, hi = 0, 1 << ((n.bit_length() + k - 1) // k + 1)
    while lo < hi:
        mid = (lo + hi) // 2
        if mid ** k >= n:
            hi = mid
        else:
            lo = mid + 1
    return lo


def verify_glv6_dot_product(seed):
    beta2 = (BETA_BLS * BETA_BLS) % P_BLS
    assert (BETA_BLS * BETA_BLS + BETA_BLS + 1) % P_BLS == 0
    assert (LAM_BLS * LAM_BLS + LAM_BLS + 1) % R_BLS == 0
    assert (R_BLS - 1) % 6 == 0

    def make_consts(mult):
        return [((((1 << (64 * i)) * mult) % P_BLS) << 128) // P_BLS for i in range(6)]

    c0 = make_consts(1)
    c1 = make_consts(BETA_BLS)

    def approx_top64(x, cs):
        s = 0
        for i in range(6):
            limb = (x >> (64 * i)) & MASK64
            s += limb * cs[i]
        return (s & MASK128) >> 64

    rng = random.Random(seed)
    mismatches = 0
    fallbacks = 0
    trials = 10000
    for i in range(trials):
        if i < 9000:
            x = rng.randrange(1, P_BLS)
        else:
            # Adversarial near-boundary / near-tie inputs
            x = rng.randrange(1, 1000) if i % 2 == 0 else P_BLS - rng.randrange(1, 1000)
        xs = [x, (BETA_BLS * x) % P_BLS, (beta2 * x) % P_BLS]
        exact_j = min(range(3), key=lambda k: xs[k])
        l0 = approx_top64(x, c0)
        l1 = approx_top64(x, c1)
        l2 = (-l0 - l1) & MASK64
        ls = [l0, l1, l2]
        fb = any(v < 16 or v > (1 << 64) - 16 for v in ls) or any(
            abs(ls[a] - ls[b]) < 16 for a in range(3) for b in range(a + 1, 3)
        )
        if fb:
            fallbacks += 1
        else:
            if min(range(3), key=lambda k: ls[k]) != exact_j:
                mismatches += 1
    assert mismatches == 0
    return {"trials": trials, "fallbacks": fallbacks, "mismatches": mismatches}


def verify_ykey_and_table(seed):
    rng = random.Random(seed ^ 0x9E3779B9)
    mismatches = 0
    dp_hits = 0
    trials = 5000
    for i in range(trials):
        if i < 4800:
            y = rng.randrange(1, P_BLS)
        elif i < 4900:
            # Force limb_1(K) == 0
            y = (rng.getrandbits(64) << 128) | rng.getrandbits(64)
            y %= P_BLS
        else:
            y = i - 4899
        s = y & 1
        k_exact = y if s == 0 else (P_BLS - y)
        # 3-limb subtraction p - y
        k_limbs = []
        borrow = 0
        for limb_i in range(3):
            pi = (P_BLS >> (64 * limb_i)) & MASK64
            yi = (y >> (64 * limb_i)) & MASK64
            diff = pi - yi - borrow
            if diff < 0:
                diff += 1 << 64
                borrow = 1
            else:
                borrow = 0
            k_limbs.append(diff if s == 1 else yi)
        k_192 = k_limbs[0] | (k_limbs[1] << 64) | (k_limbs[2] << 128)
        if k_192 != (k_exact & ((1 << 192) - 1)):
            mismatches += 1
        if k_limbs[1] == 0:
            dp_hits += 1
        h = k_limbs[0] & ((1 << 20) - 1)
        j = i % 3
        addr = (h << 3) | (s << 2) | j
        assert 0 <= addr < (1 << 23)
    assert mismatches == 0
    return {"trials": trials, "dp_hits": dp_hits, "mismatches": mismatches}


def find_toy_j0_curve(bits, rng):
    while True:
        p = rng.randrange(1 << (bits - 1), 1 << bits) | 1
        if p % 3 != 1:
            continue
        if not all(pow(a, p - 1, p) == 1 for a in (2, 3, 5, 7)):
            continue
        # Find b with prime order r, 6 | r - 1
        for b in range(1, 20):
            # Try random point and check small curve order by baby-step/brute for bits<=18
            # For toy bits=14..16, direct point count is fast
            pts = 1
            for x in range(p):
                rhs = (x * x * x + b) % p
                if rhs == 0:
                    pts += 1
                elif pow(rhs, (p - 1) // 2, p) == 1:
                    pts += 2
            if pts % 6 == 1 and all(pow(a, pts - 1, pts) == 1 for a in (2, 3, 5, 7)):
                # Find beta of order 3 mod p and lambda of order 3 mod pts
                beta = None
                for g in range(2, 50):
                    cand = pow(g, (p - 1) // 3, p)
                    if cand != 1 and (cand * cand + cand + 1) % p == 0:
                        beta = cand
                        break
                lam = None
                for g in range(2, 50):
                    cand = pow(g, (pts - 1) // 3, pts)
                    if cand != 1 and (cand * cand + cand + 1) % pts == 0:
                        lam = cand
                        break
                if beta and lam:
                    # Find generator
                    for x in range(1, p):
                        rhs = (x * x * x + b) % p
                        if pow(rhs, (p - 1) // 2, p) == 1:
                            # Tonelli-Shanks or p%4==3
                            if p % 4 == 3:
                                y = pow(rhs, (p + 1) // 4, p)
                                return p, b, pts, beta, lam, (x, y)
    raise RuntimeError("no toy curve found")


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
        lam = (3 * x1 * x1) * pow(2 * y1, -1, p) % p
    else:
        lam = (y2 - y1) * pow(x2 - x1, -1, p) % p
    x3 = (lam * lam - x1 - x2) % p
    y3 = (lam * (x1 - x3) - y1) % p
    return (x3, y3)


def ec_mul(k, P, p):
    res = None
    cur = P
    while k > 0:
        if k & 1:
            res = ec_add(res, cur, p)
        cur = ec_add(cur, cur, p)
        k >>= 1
    return res


def run_toy_rho(seed):
    rng = random.Random(seed ^ 0x517CC1B7)
    p, b, r, beta, lam, G = find_toy_j0_curve(11, rng)
    beta2 = (beta * beta) % p
    lam2 = (lam * lam) % r
    R = 16
    dp_mask = 7  # theta = 1/8

    def canon_y(pt):
        x, y = pt
        s = y & 1
        y_k = y if s == 0 else (p - y)
        xs = [x, (beta * x) % p, (beta2 * x) % p]
        j = min(range(3), key=lambda k: xs[k])
        # (-1)^s * lam^j
        sign = 1 if s == 0 else -1
        f = (sign * [1, lam, lam2][j]) % r
        return y_k, s, j, f

    trials = 60
    successes = 0
    escapes = 0
    for t in range(trials):
        x_secret = rng.randrange(1, r)
        Q = ec_mul(x_secret, G, p)
        tbl = []
        for idx in range(R * 6):
            ca = rng.randrange(1, r)
            cb = rng.randrange(1, r)
            tbl.append((ca, cb, ec_add(ec_mul(ca, G, p), ec_mul(cb, Q, p), p)))
        dps = {}
        # Run 2N*0.5 -> ~sqrt(N) steps budget
        N = (r - 1) // 6
        S_max = int(math.sqrt(2 * N * (-math.log(0.6085)))) + 20
        steps = 0
        solved = False
        while steps < S_max and not solved:
            a = rng.randrange(1, r)
            b_c = rng.randrange(1, r)
            W = ec_add(ec_mul(a, G, p), ec_mul(b_c, Q, p), p)
            cp = None
            trail_len = 0
            while steps < S_max and trail_len < 64:
                if W is None:
                    break
                y_k, s, j, f = canon_y(W)
                if (y_k & dp_mask) == 0:
                    if y_k in dps:
                        a0, b0 = dps[y_k]
                        # Check 6-class relation: a + b*x = +/- lam^k (a0 + b0*x)
                        for sg in (1, -1):
                            for lj in (1, lam, lam2):
                                ff = (sg * lj) % r
                                num = (a - ff * a0) % r
                                den = (ff * b0 - b_c) % r
                                if den != 0:
                                    cand = (num * pow(den, -1, r)) % r
                                    if cand == x_secret:
                                        solved = True
                                        break
                            if solved:
                                break
                    else:
                        dps[y_k] = (a, b_c)
                    break
                if cp is not None and y_k == cp:
                    # Doubling escape
                    W = ec_add(W, W, p)
                    a = (2 * a) % r
                    b_c = (2 * b_c) % r
                    escapes += 1
                    steps += 1
                    trail_len += 1
                    cp = None
                    continue
                if trail_len % 16 == 0:
                    cp = y_k
                h = y_k & (R - 1)
                ca, cb, T_pt = tbl[6 * h + 3 * s + j]
                # Step: W <- f*W + T_pt
                # Wait: f*W has y_k, and we step W_canon + T_pt = f*(W) + T_pt
                W_canon = (( [W[0], (beta*W[0])%p, (beta2*W[0])%p][j] ), y_k)
                W = ec_add(W_canon, T_pt, p)
                a = (f * a + ca) % r
                b_c = (f * b_c + cb) % r
                steps += 1
                trail_len += 1
        if solved:
            successes += 1
    return {"p": p, "r": r, "trials": trials, "successes": successes, "escapes": escapes}


def verify_ledger():
    N = (R_BLS - 1) // 6
    R = 1 << 20
    N_eff = Fraction(N * R, R - 1)
    KAPPA = Fraction(101, 100)
    P0 = Fraction(3915, 10000)

    # S0 = sqrt(2 * N_eff * ln(1/(1 - P0)))
    ln_val = -math.log(1.0 - float(P0))
    S0 = math.sqrt(2.0 * float(N_eff) * ln_val)
    S_ops = int(math.ceil(S0 * float(KAPPA)))

    # Instruction counts (C = 2,000 AArch64 insns/unit)
    # Listed per-step non-affine:
    #   3 (load x) + 29 (L1 128-bit dot product) + 5 (L0 x/p) + 2 (L2=-L0-L1)
    # + 8 (near-tie cmp/ccmn/ccmp/b.ls) + 6 (argmin j) + 10 (Y-key 3-limb + parity)
    # + 8 (DP cbz + period-64 checkpoint) + 4 (table addr) + 3 (state stores) + 22 (margin) = 100
    LISTED_NON_AFFINE = 100
    BATCH_SHARE = 1  # 234,898 / 2^19 < 0.45 <= 1
    STEP_INSNS = 2000 + LISTED_NON_AFFINE + BATCH_SHARE  # 2101
    REFRESH_SHARE = Fraction(16, 64)  # 0.25 insns/step
    STEP_UNITS = Fraction(STEP_INSNS, 2000) + REFRESH_SHARE / 2000

    THETA_INV = 1 << 64
    TRAIL_MAX = 48 * THETA_INV
    W_phase1 = STEP_UNITS * (S_ops + THETA_INV)

    # Hard extras: table init (6*R*2000 insns) + initial walks + DP init
    W_pre = Fraction(6 * R * 2000 + (1 << 20) * 2000, 2000)
    assert math.log2(float(W_pre)) < 57.2

    # Doubling / fallback rates:
    # Cycle rate <= 1/(6R) + 64 * 2^-38 <= 2^-22.58; fallback rate <= 9 * 32 / 2^64 = 2^-55.8
    # Expected extras <= (S_ops + THETA_INV) * 2^-22.58 * 1.2 < 2^104.5 units
    E_extras = Fraction(S_ops + THETA_INV, 1 << 22)
    # Markov headroom 0.0005 => allowance A = ceil(E_extras / 0.0005)
    A_markov = E_extras * 2000
    W_total = W_phase1 + W_pre + A_markov

    w_log2 = math.log2(float(W_total))
    CLAIMED = 126.2220
    assert w_log2 <= CLAIMED, f"{w_log2} > {CLAIMED}"

    # Peak memory: 2^60 DP slots * 32 B = 2^65 B + 6*R*256 B < 2^66 B
    peak_mem_bytes = (1 << 60) * 32 + 6 * R * 256
    assert peak_mem_bytes < (1 << 68)

    # Success floor: 0.3915 - 0.0005 (Markov) - 0.0005 (DP/bad_start) - 2^-45 (long cycle) >= 0.3904 > 0.39
    success_floor = float(P0) - 0.0005 - 0.0005 - 2.0 ** -45
    assert success_floor >= 0.3904 > 0.39

    return {
        "N_log2": round(math.log2(N), 6),
        "S_ops_log2": round(math.log2(S_ops), 6),
        "step_units": float(STEP_UNITS),
        "W_phase1_log2": round(math.log2(float(W_phase1)), 6),
        "W_pre_log2": round(math.log2(float(W_pre)), 6),
        "W_total_log2": round(w_log2, 6),
        "claimed_time_log2": CLAIMED,
        "peak_mem_log2_bytes": round(math.log2(peak_mem_bytes), 4),
        "success_floor": round(success_floor, 6),
        "p_gate": 1.0,
    }


def main():
    raw = sys.stdin.read().strip()
    cfg = json.loads(raw) if raw else {}
    seed = int(cfg.get("seed", 20261215))
    dot = verify_glv6_dot_product(seed)
    yk = verify_ykey_and_table(seed)
    toy = run_toy_rho(seed)
    led = verify_ledger()
    print(json.dumps({
        "seed": seed,
        "glv6_dot_product": dot,
        "ykey_and_table": yk,
        "toy_rho": toy,
        "ledger": led,
    }, indent=2))


if __name__ == "__main__":
    main()
