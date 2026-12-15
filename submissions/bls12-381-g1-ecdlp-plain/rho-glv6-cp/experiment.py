import json
import math
import random
import sys
from collections import deque
from fractions import Fraction

PURE_ADDITIVE = False
P = int("1a0111ea397fe69a4b1ba7b6434bacd764774b84f38512bf6730d2a0f6b0f6241eabfffeb153ffffb9feffffffffaaab", 16)
R = int("73eda753299d7d483339d80809a1d80553bda402fffe5bfeffffffff00000001", 16)
A_CURVE = 0
GX = int("17f1d3a73197d7942695638c4fa9ac0fc3688c4f9774b905a14e3a3f171bac586c55e83ff97a1aeffb3af00adb22c6bb", 16)
GY = int("08b3f481e3aaa0f1a09e30ed741d8ae4fcf5e095d5d00af600db18cb2c04b3edd03cc744a2888ae40caa232946c5e7e1", 16)
BETA = int("1a0111ea397fe699ec02408663d4de85aa0d857d89759ad4897d29650fb85f9b409427eb4f49fffd8bfd00000000aaac", 16)
LAMBDA = int("ac45a4010001a40200000000ffffffff", 16)
C = 2000.0
H_PER_STEP = 1.0
FP_MUL_INSNS = 383
INSN_ITEMS = {
    "batch_fermat_inv_0_30M": 115,
    "batch_prefix_mem": 6,
    "fp_add_sub_6x": 108,
    "table_idx_load": 17,
    "scalar_mod_r": 36,
    "dp_check": 8,
    "lane_state_mem": 20,
    "edge_check": 12,
    "glv6_beta_mul_x2": 2 * FP_MUL_INSNS,
    "glv6_canon_compare_neg": 20,
    "glv6_scalar_ab_scale": 72,
    "ring32_cycle_check": 24,
}
CLAIMED_BOUND = 125.89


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


def canon_6(pt, beta: int, p: int):
    if pt is None:
        return None
    x, y = pt
    y_min = y if y <= p - y else p - y
    x0 = x
    x1 = (x * beta) % p
    x2 = (x1 * beta) % p
    x_min = min(x0, x1, x2)
    return (x_min, y_min)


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
        c_pt = canon_6(cur, BETA, P)
        x_rep = (c_pt[0] * r_mont) % P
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
    p_t = 15139
    rng = random.Random(seed ^ 0x9E3779B9)
    vals = [rng.randrange(1, p_t) for _ in range(batch_size)]
    prefix = [0] * batch_size
    prefix[0] = vals[0]
    for i in range(1, batch_size):
        prefix[i] = (prefix[i - 1] * vals[i]) % p_t
    inv_all = pow(prefix[-1], -1, p_t)
    out = [0] * batch_size
    for i in range(batch_size - 1, 0, -1):
        out[i] = (inv_all * prefix[i - 1]) % p_t
        inv_all = (inv_all * vals[i]) % p_t
    out[0] = inv_all
    for v, iv in zip(vals, out):
        assert (v * iv) % p_t == 1
    return True


def run_toy_dp_rho_experiment(seed: int, n_trials: int = 100) -> dict:
    p_t, a_t, r_t, g_t = 15139, 0, 15349, (3, 14147)
    beta_t = pow(2, (p_t - 1) // 3, p_t)
    assert beta_t != 1 and (beta_t ** 3) % p_t == 1
    lam_t = None
    for cand in range(2, r_t):
        if (cand * cand + cand + 1) % r_t == 0:
            pt_c = ec_mul(cand, g_t, a_t, p_t)
            if pt_c[0] == (beta_t * g_t[0]) % p_t:
                lam_t = cand
                break
    assert lam_t is not None

    dp_bits = 2
    dp_mask = (1 << dp_bits) - 1
    trail_cap = 48 * (1 << dp_bits)
    ckpt_period = 64
    t_cap = int(math.ceil(4.5 * math.sqrt(r_t / 3.0)))

    rng = random.Random(seed)
    transitions_list = []
    recovered = 0
    recovered_within_tcap = 0
    short_cycles_caught = 0
    ckpt_cycles_caught = 0

    for _ in range(n_trials):
        x_true = rng.randrange(1, r_t)
        q_t = ec_mul(x_true, g_t, a_t, p_t)
        mults = []
        instant_solve = False
        while len(mults) < 64:
            aj = rng.randrange(1, r_t)
            bj = rng.randrange(1, r_t)
            mj = ec_add(ec_mul(aj, g_t, a_t, p_t), ec_mul(bj, q_t, a_t, p_t), a_t, p_t)
            if mj is None:
                x_rec = (-aj * pow(bj, -1, r_t)) % r_t
                assert x_rec == x_true
                instant_solve = True
                break
            mults.append((aj, bj, mj))
        if instant_solve:
            recovered += 1
            recovered_within_tcap += 1
            transitions_list.append(1)
            continue

        def canon_with_coeff(pt, a, b):
            if pt is None:
                return None, a, b
            x, y = pt
            y_min = y if y <= p_t - y else p_t - y
            cands = [
                (x, 1),
                ((x * beta_t) % p_t, lam_t),
                ((x * beta_t * beta_t) % p_t, (lam_t * lam_t) % r_t),
            ]
            x_best, _ = min(cands, key=lambda t: t[0])
            pt_check = (x_best, y_min)
            for k_sgn in (1, -1):
                for l_p in (1, lam_t, (lam_t * lam_t) % r_t):
                    f = (k_sgn * l_p) % r_t
                    if ec_mul(f, pt, a_t, p_t) == pt_check:
                        return pt_check, (a * f) % r_t, (b * f) % r_t
            raise RuntimeError("Orbit map failed")

        def step(pt, a, b):
            c_pt, a_c, b_c = canon_with_coeff(pt, a, b)
            j = 0 if c_pt is None else (c_pt[0] & 63)
            aj, bj, mj = mults[j]
            nxt = ec_add(c_pt, mj, a_t, p_t)
            return nxt, (a_c + aj) % r_t, (b_c + bj) % r_t

        dp_table = {}
        total_trans = 0
        solved = False
        while not solved and total_trans < 20 * r_t:
            a_cur = rng.randrange(1, r_t)
            b_cur = rng.randrange(1, r_t)
            r_cur = ec_add(ec_mul(a_cur, g_t, a_t, p_t), ec_mul(b_cur, q_t, a_t, p_t), a_t, p_t)
            recent = deque(maxlen=32)
            ckpts = set()
            for st in range(1, trail_cap + 1):
                r_cur, a_cur, b_cur = step(r_cur, a_cur, b_cur)
                total_trans += 1
                c_pt, a_c, b_c = canon_with_coeff(r_cur, a_cur, b_cur)
                if c_pt is not None and (c_pt[0] & dp_mask) == 0:
                    dp_key = c_pt
                    if dp_key in dp_table:
                        a_old, b_old = dp_table[dp_key]
                        if (b_c - b_old) % r_t != 0:
                            x_rec = ((a_old - a_c) * pow((b_c - b_old) % r_t, -1, r_t)) % r_t
                            if x_rec == x_true:
                                recovered += 1
                                if total_trans <= t_cap:
                                    recovered_within_tcap += 1
                                solved = True
                        dp_table[dp_key] = (a_c, b_c)
                        break
                    dp_table[dp_key] = (a_c, b_c)
                    break
                if c_pt in recent:
                    short_cycles_caught += 1
                    r_cur = ec_add(c_pt, c_pt, a_t, p_t)
                    a_cur, b_cur = (2 * a_c) % r_t, (2 * b_c) % r_t
                    recent.clear()
                    continue
                recent.append(c_pt)
                if st % ckpt_period == 0:
                    if c_pt in ckpts:
                        ckpt_cycles_caught += 1
                        r_cur = ec_add(c_pt, c_pt, a_t, p_t)
                        a_cur, b_cur = (2 * a_c) % r_t, (2 * b_c) % r_t
                        recent.clear()
                    else:
                        ckpts.add(c_pt)
        transitions_list.append(total_trans)

    return {
        "toy_p": p_t,
        "toy_a": a_t,
        "toy_r": r_t,
        "gamma_classes": 6,
        "dp_bits": dp_bits,
        "ckpt_period": ckpt_period,
        "trail_cap": trail_cap,
        "t_cap_4_5sqrt_r_div3": t_cap,
        "n_trials": n_trials,
        "recovered": recovered,
        "recovered_within_tcap": recovered_within_tcap,
        "short_cycles_caught": short_cycles_caught,
        "ckpt_cycles_caught": ckpt_cycles_caught,
        "mean_transitions": sum(transitions_list) / len(transitions_list),
        "theory_sqrt_pi_N6_2_plus_dp": math.sqrt(math.pi * (r_t / 6.0) / 2.0) + (1 << dp_bits),
    }


def verify_invariants() -> dict:
    assert P > 3 and R > 3
    assert (P - 1) % 3 == 0 and (R - 1) % 6 == 0
    assert pow(BETA, 3, P) == 1 and BETA != 1
    assert (LAMBDA * LAMBDA + LAMBDA + 1) % R == 0
    assert ec_mul(LAMBDA, (GX, GY), A_CURVE, P) == ((BETA * GX) % P, GY)
    return {
        "p_bits": P.bit_length(),
        "r_bits": R.bit_length(),
        "pure_additive": PURE_ADDITIVE,
        "glv6_verified": True,
        "n_classes": (R - 1) // 6,
    }


def compute_ledger() -> dict:
    n_classes = (R - 1) // 6
    e_steps = math.sqrt(math.pi * n_classes / 2.0)
    r_insns_per_step = sum(INSN_ITEMS.values())
    cycle_overhead = 1.01
    units_per_step = (H_PER_STEP + (r_insns_per_step / C)) * cycle_overhead
    w_walk = e_steps * units_per_step
    # trail_cap = 48 * 2^41, prob(trail > 48 * 2^41) <= exp(-48) ~ 1.4e-21
    # theta = 2^-70 => E[DPs] = e_steps / 2^70 = 2^56.46; table = 2^58 slots (128 B/slot = 2^65 B <= 2^66 B)
    theta = 2.0**-70
    e_dps = e_steps * theta
    w_restarts = e_dps * math.exp(-48.0) * (48.0 / theta) * units_per_step
    w_trail_inits = e_dps * (384.0 + 64.0 / C)
    w_table = 64.0 * 384.0
    w_verify = 384.0
    w_dp_io = e_dps * (16.0 + 48.0 + 32.0) / C
    w_pre_post = w_table + w_trail_inits + w_dp_io + w_verify
    e_run = w_walk + w_restarts + w_pre_post

    mem_bytes = 2048.0 * 128.0 + (2.0**58) * 128.0
    peak_mem_log2 = math.log2(mem_bytes)
    assert peak_mem_log2 <= 66.0

    # Derive lo_run from T_max = 2.6 * sqrt(pi * N / 2):
    # P(collision before T_max) = 1 - exp(-2.6^2 * pi / 4) = 0.99505
    p_collision = 1.0 - math.exp(-(2.6**2) * math.pi / 4.0)
    p_dp_overflow = 0.001
    p_cycle_fail = 2.0**-10
    p_bad_start = 0.001
    lo_run_bound = p_collision - p_dp_overflow - p_cycle_fail - p_bad_start
    lo_run = Fraction(95, 100)
    assert lo_run_bound >= float(lo_run), f"{lo_run_bound} < {float(lo_run)}"

    target = Fraction(39, 100)
    k_gate = (target * (1 << 64) * lo_run.denominator + lo_run.numerator - 1) // lo_run.numerator
    p_gate = Fraction(k_gate, 1 << 64)
    assert p_gate * lo_run >= target
    assert Fraction(k_gate - 1, 1 << 64) * lo_run < target

    e_total = 1.0 + float(p_gate) * e_run
    score_log2 = math.log2(e_total)
    assert score_log2 <= CLAIMED_BOUND, f"{score_log2:.4f} > {CLAIMED_BOUND}"
    return {
        "n_classes_log2": math.log2(n_classes),
        "e_steps_log2": math.log2(e_steps),
        "r_insns_per_step": r_insns_per_step,
        "units_per_step": units_per_step,
        "e_run_log2": math.log2(e_run),
        "peak_mem_log2": peak_mem_log2,
        "p_collision_t2_6": p_collision,
        "lo_run_derived_bound": lo_run_bound,
        "k_gate": str(k_gate),
        "p_gate": float(p_gate),
        "lo_run": float(lo_run),
        "e_total_log2": score_log2,
        "claimed_bound": CLAIMED_BOUND,
    }


def main() -> None:
    raw = sys.stdin.read().strip()
    params = json.loads(raw) if raw else {"seed": 20261214}
    seed = int(params.get("seed", 20261214))
    inv = verify_invariants()
    prod_bits = test_prod_group_low_bits(seed)
    batch_ok = verify_batch_inversion(seed)
    toy = run_toy_dp_rho_experiment(seed)
    assert toy["recovered"] == toy["n_trials"] and toy["recovered_within_tcap"] == toy["n_trials"], f"Toy DP rho failed: {toy}"
    led = compute_ledger()
    print(json.dumps({"ok": True, "invariants": inv, "prod_low_bits": prod_bits, "batch_inv_verified": batch_ok, "toy_experiment": toy, "ledger": led}, indent=2))


if __name__ == "__main__":
    main()
