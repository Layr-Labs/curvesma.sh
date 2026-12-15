import json
import math
import random
import sys
from fractions import Fraction

P = int("fffffffffffffffffffffffffffffffffffffffffffffffffffffffefffffc2f", 16)
R = int("fffffffffffffffffffffffffffffffebaaedce6af48a03bbfd25e8cd0364141", 16)
A_CURVE = 0
GX = int("79be667ef9dcbbac55a06295ce870b07029bfcdb2dce28d959f2815b16f81798", 16)
GY = int("483ada7726a3c4655da4fbfc0e1108a8fd17b448a68554199c47d08ffb10d4b8", 16)
BETA = int("7ae96a2b657c07106e64479eac3434e99cf0497512f58995c1396c28719501ee", 16)
LAM = int("5363ad4cc05c30e0a5261c028812645a122e22ea20816678df02967c1b23bd72", 16)
K_ORB = 6
TOY_P = 10267
TOY_A = 0
TOY_R = 10093
TOY_GX = 1
TOY_GY = 304
TOY_BETA = 175
C = 1000.0
FP_MUL_INSNS = 96
INSN_ITEMS = {'affine_2M_1S': 268, 'batch_fermat_inv_0_30M': 30, 'batch_prefix_mem': 4, 'fp_add_sub_6x': 90, 'glv_neg_canon_2M_10': 202, 'table_idx_load': 15, 'scalar_mod_r': 36, 'dp_check': 8, 'lane_state_mem': 18, 'cycle_window_48': 14}
CLAIMED_BOUND = 125.3


def ec_add(pt1, pt2, a_curve: int, p: int):
    if pt1 is None:
        return pt2
    if pt2 is None:
        return pt1
    x1, y1 = pt1
    x2, y2 = pt2
    if x1 == x2:
        if (y1 + y2) % p == 0:
            return None
        lam = ((3 * x1 * x1 + a_curve) * pow(2 * y1, -1, p)) % p
    else:
        lam = ((y2 - y1) * pow(x2 - x1, -1, p)) % p
    x3 = (lam * lam - x1 - x2) % p
    y3 = (lam * (x1 - x3) - y1) % p
    return (x3, y3)


def ec_mul(k: int, pt, a_curve: int, p: int):
    res = None
    cur = pt
    while k > 0:
        if k & 1:
            res = ec_add(res, cur, a_curve, p)
        cur = ec_add(cur, cur, a_curve, p)
        k >>= 1
    return res


def canon_orbit(pt, p: int, k_orb: int, beta: int):
    if pt is None:
        return None, 0, 1
    x, y = pt
    y_neg = (p - y) % p
    if k_orb == 2:
        if y <= y_neg:
            return (x, y), 0, 1
        return (x, y_neg), 0, -1
    # k_orb == 6: choose min(x, beta*x, beta^2*x) and min(y, p-y)
    bx = (beta * x) % p
    b2x = (beta * bx) % p
    if x <= bx and x <= b2x:
        xc, e_pow = x, 0
    elif bx <= b2x:
        xc, e_pow = bx, 1
    else:
        xc, e_pow = b2x, 2
    if y <= y_neg:
        return (xc, y), e_pow, 1
    return (xc, y_neg), e_pow, -1


def test_prod_group_low_bits(seed: int, n_pts: int = 512) -> dict:
    g_pt = (GX, GY)
    rng = random.Random(seed ^ 0xA5A5A5A5)
    cur = ec_mul(rng.randrange(1, 1 << 64), g_pt, A_CURVE, P)
    step_pt = ec_mul(rng.randrange(1, 1 << 64), g_pt, A_CURVE, P)
    buckets = [0] * 64
    dp2 = 0
    dp4 = 0
    r_mont = (1 << (64 * ((P.bit_length() + 63) // 64))) % P
    for _ in range(n_pts):
        cur = ec_add(cur, step_pt, A_CURVE, P)
        can_pt, _, _ = canon_orbit(cur, P, K_ORB, BETA)
        x_rep = (can_pt[0] * r_mont) % P if ("Montgomery" in "4x64 Solinas (p = 2^256 - 2^32 - 977)") else can_pt[0]
        buckets[x_rep & 63] += 1
        if (x_rep & 3) == 0:
            dp2 += 1
        if (x_rep & 15) == 0:
            dp4 += 1
    chi2 = sum(((c - n_pts / 64.0) ** 2) / (n_pts / 64.0) for c in buckets)
    return {
        "n_prod_pts": n_pts,
        "buckets_nonempty": sum(1 for c in buckets if c > 0),
        "chi2_64_buckets": round(chi2, 2),
        "dp2_freq": dp2 / n_pts,
        "dp4_freq": dp4 / n_pts,
    }


def verify_batch_inversion(seed: int, batch_size: int = 2048) -> bool:
    rng = random.Random(seed ^ 0x9E3779B9)
    vals = [rng.randrange(1, TOY_P) for _ in range(batch_size)]
    prefix = [0] * batch_size
    prefix[0] = vals[0]
    for i in range(1, batch_size):
        prefix[i] = (prefix[i - 1] * vals[i]) % TOY_P
    inv_all = pow(prefix[-1], -1, TOY_P)
    out = [0] * batch_size
    for i in range(batch_size - 1, 0, -1):
        out[i] = (inv_all * prefix[i - 1]) % TOY_P
        inv_all = (inv_all * vals[i]) % TOY_P
    out[0] = inv_all
    for v, iv in zip(vals, out):
        assert (v * iv) % TOY_P == 1
    return True


def run_toy_dp_rho_experiment(seed: int, n_trials: int = 40) -> dict:
    p_t, a_t, r_t, g_t = TOY_P, TOY_A, TOY_R, (TOY_GX, TOY_GY)
    toy_lam = 1
    if K_ORB == 6:
        b_pt = ((TOY_BETA * TOY_GX) % p_t, TOY_GY)
        cur = g_t
        for k in range(1, r_t):
            if cur == b_pt:
                toy_lam = k
                break
            cur = ec_add(cur, g_t, a_t, p_t)
        assert (toy_lam * toy_lam * toy_lam) % r_t == 1 and toy_lam != 1

    dp_bits = 2
    dp_mask = (1 << dp_bits) - 1
    trail_cap = 20 * (1 << dp_bits)
    t_cap = int(math.ceil(4.5 * math.sqrt(r_t / K_ORB)))

    rng = random.Random(seed)
    transitions_list = []
    recovered = 0
    cycles_escaped = 0

    for _ in range(n_trials):
        x_secret = rng.randrange(1, r_t)
        q_pt = ec_mul(x_secret, g_t, a_t, p_t)

        offsets = []
        for _idx in range(64):
            ca = rng.randrange(1, r_t)
            cb = rng.randrange(1, r_t)
            pt_off = ec_add(ec_mul(ca, g_t, a_t, p_t), ec_mul(cb, q_pt, a_t, p_t), a_t, p_t)
            offsets.append((ca, cb, pt_off))

        dp_table = {}
        total_steps = 0
        solved = False
        while total_steps < t_cap and not solved:
            a = rng.randrange(1, r_t)
            b = rng.randrange(1, r_t)
            pt = ec_add(ec_mul(a, g_t, a_t, p_t), ec_mul(b, q_pt, a_t, p_t), a_t, p_t)
            pt, e_pow, sgn = canon_orbit(pt, p_t, K_ORB, TOY_BETA)
            mul_s = (sgn * pow(toy_lam, e_pow, r_t)) % r_t
            a = (a * mul_s) % r_t
            b = (b * mul_s) % r_t
            recent_x = []

            for _step in range(trail_cap):
                if pt is None:
                    break
                total_steps += 1
                idx = ((pt[0] >> 2) ^ (pt[1] & 1)) & 63
                nxt = ec_add(pt, offsets[idx][2], a_t, p_t)
                nxt_can, e_pow, sgn = canon_orbit(nxt, p_t, K_ORB, TOY_BETA)
                if nxt_can is not None and nxt_can[0] in recent_x:
                    cycles_escaped += 1
                    idx = (idx + 1) & 63
                    nxt = ec_add(pt, offsets[idx][2], a_t, p_t)
                    nxt_can, e_pow, sgn = canon_orbit(nxt, p_t, K_ORB, TOY_BETA)
                ca, cb, _ = offsets[idx]
                mul_s = (sgn * pow(toy_lam, e_pow, r_t)) % r_t
                a = ((a + ca) * mul_s) % r_t
                b = ((b + cb) * mul_s) % r_t
                pt = nxt_can
                if pt is None:
                    break
                recent_x.append(pt[0])
                if len(recent_x) > 48:
                    recent_x.pop(0)
                if (pt[0] & dp_mask) == 0:
                    y_lsb = pt[1] & 1
                    key = (pt[0], y_lsb)
                    if key in dp_table:
                        a0, b0 = dp_table[key]
                        db = (b - b0) % r_t
                        if db != 0:
                            cand = ((a0 - a) * pow(db, -1, r_t)) % r_t
                            if cand == x_secret:
                                solved = True
                                break
                    else:
                        dp_table[key] = (a, b)
        if solved:
            recovered += 1
            transitions_list.append(total_steps)

    return {
        "toy_p": p_t,
        "toy_r": r_t,
        "k_orb": K_ORB,
        "dp_bits": dp_bits,
        "trials": n_trials,
        "recovered": recovered,
        "cycles_escaped": cycles_escaped,
        "mean_steps": sum(transitions_list) / max(1, len(transitions_list)),
    }


def compute_ledger() -> dict:
    insns_step = sum(INSN_ITEMS.values())
    h_per_step = insns_step / C

    # Orbit-reduced Pollard-rho expected steps: sqrt(pi * R / (2 * K_ORB)) + 2^d DP overhead
    d_bits = 67
    n_lanes = 2048
    e_steps = math.sqrt((math.pi * R) / (2.0 * K_ORB)) + n_lanes * (1 << d_bits)
    w_walk = e_steps * h_per_step

    # Explicit trail-init, DP-I/O, PRNG, and final verification pricing
    n_trails = e_steps / (1 << d_bits)
    w_init = n_trails * (50.0 * (FP_MUL_INSNS / C))
    w_dp_io = n_trails * (64.0 / C)
    w_verify = 2.0 * (384.0 * (FP_MUL_INSNS / C))
    e_run = w_walk + w_init + w_dp_io + w_verify

    # Memory census: DP table of n_trails * 24 bytes (16B x-prefix + 8B trail metadata, y_lsb packed in tag)
    mem_bytes = n_trails * 24.0 + 64.0 * 64.0 + n_lanes * 128.0
    peak_mem_log2 = math.log2(mem_bytes)
    assert peak_mem_log2 <= 66.0

    lo_run = Fraction(95, 100)
    target = Fraction(39, 100)
    k_gate = (target * (1 << 64) * lo_run.denominator + lo_run.numerator - 1) // lo_run.numerator
    p_gate = Fraction(k_gate, 1 << 64)
    assert p_gate * lo_run >= target
    assert Fraction(k_gate - 1, 1 << 64) * lo_run < target

    e_total = 1.0 + float(p_gate) * e_run
    score_log2 = math.log2(e_total)
    assert score_log2 <= CLAIMED_BOUND, f"{score_log2:.4f} > {CLAIMED_BOUND}"
    return {
        "insns_per_step": insns_step,
        "h_per_step": h_per_step,
        "k_orb": K_ORB,
        "e_steps_log2": math.log2(e_steps),
        "w_walk_log2": math.log2(w_walk),
        "peak_mem_log2": peak_mem_log2,
        "e_run_log2": math.log2(e_run),
        "k_gate": str(k_gate),
        "p_gate": float(p_gate),
        "lo_run": float(lo_run),
        "e_total_log2": score_log2,
        "claimed_bound": CLAIMED_BOUND,
    }


def main() -> None:
    raw = sys.stdin.read().strip()
    data = json.loads(raw) if raw else {"seed": 20261214}
    seed = int(data["seed"])

    g_pt = (GX, GY)
    assert (GY * GY - (GX * GX * GX + A_CURVE * GX + (7 if A_CURVE == 0 else int("5ac635d8aa3a93e7b3ebbd55769886bc651d06b0cc53b0f63bce3c3e27d2604b", 16)))) % P == 0
    if K_ORB == 6:
        assert pow(BETA, 3, P) == 1 and BETA != 1
        assert pow(LAM, 3, R) == 1 and LAM != 1
        assert ec_mul(LAM, g_pt, A_CURVE, P) == ((BETA * GX) % P, GY)

    assert verify_batch_inversion(seed)
    prod_stats = test_prod_group_low_bits(seed)
    toy_stats = run_toy_dp_rho_experiment(seed)
    assert toy_stats["recovered"] >= 32, f"Low toy recovery: {toy_stats}"
    ledger = compute_ledger()

    print(json.dumps({
        "ok": True,
        "prod_low_bits": prod_stats,
        "toy_experiment": toy_stats,
        "ledger": ledger,
    }, indent=2))


if __name__ == "__main__":
    main()
