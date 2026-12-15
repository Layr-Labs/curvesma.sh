import json
import math
import random
import sys
from fractions import Fraction

PURE_ADDITIVE = True
P = int("ffffffff00000001000000000000000000000000ffffffffffffffffffffffff", 16)
R = int("ffffffff00000000ffffffffffffffffbce6faada7179e84f3b9cac2fc632551", 16)
A_CURVE = -3
GX = int("6b17d1f2e12c4247f8bce6e563a440f277037d812deb33a0f4a13945d898c296", 16)
GY = int("4fe342e2fe1a7f9b8ee7eb4a7c0f9e162bce33576b315ececbb6406837bf51f5", 16)
C = 1000.0
H_PER_STEP = 0.0
FP_MUL_INSNS = 120
INSN_ITEMS = {'affine_2M_1S': 340, 'batch_prefix_suffix_3M': 360, 'batch_fermat_inv_1I_2048': 18, 'batch_prefix_mem': 4, 'fp_add_sub_6x': 72, 'table_idx_load': 13, 'scalar_mod_r': 36, 'dp_check': 8, 'lane_state_mem': 16, 'edge_check': 8}
CLAIMED_BOUND = 126.85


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


def test_prod_group_low_bits(seed: int, n_pts: int = 512) -> dict:
    # Sample 512 points along a production-group walk [k]G + M_0 and measure low-bit uniformity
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
        x_rep = (cur[0] * r_mont) % P if ("Montgomery" in "4x64 Solinas (p = 2^256 - 2^224 + 2^192 + 2^96 - 1)") else cur[0]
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
    p_t = 15139 if A_CURVE == 0 else 15083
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
    if A_CURVE == 0:
        p_t, a_t, r_t, g_t = 15139, 0, 15349, (3, 14147)
    else:
        p_t, a_t, r_t, g_t = 15083, -3, 15233, (2, 8399)

    dp_bits = 2
    dp_mask = (1 << dp_bits) - 1
    trail_cap = 20 * (1 << dp_bits)
    t_cap = int(math.ceil(4.5 * math.sqrt(r_t)))

    rng = random.Random(seed)
    transitions_list = []
    recovered = 0
    recovered_within_tcap = 0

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

        def step(pt, a, b):
            j = 0 if pt is None else (pt[0] & 63)
            aj, bj, mj = mults[j]
            nxt = ec_add(pt, mj, a_t, p_t)
            return nxt, (a + aj) % r_t, (b + bj) % r_t

        dp_table = {}
        total_trans = 0
        solved = False
        while not solved and total_trans < 20 * r_t:
            a_cur = rng.randrange(1, r_t)
            b_cur = rng.randrange(1, r_t)
            r_cur = ec_add(ec_mul(a_cur, g_t, a_t, p_t), ec_mul(b_cur, q_t, a_t, p_t), a_t, p_t)
            for _ in range(trail_cap):
                r_cur, a_cur, b_cur = step(r_cur, a_cur, b_cur)
                total_trans += 1
                if r_cur is not None and (r_cur[0] & dp_mask) == 0:
                    y_lsb = r_cur[1] & 1
                    dp_key = (r_cur[0], y_lsb)
                    if dp_key in dp_table:
                        a_old, b_old = dp_table[dp_key]
                        if (b_cur - b_old) % r_t != 0:
                            x_rec = ((a_old - a_cur) * pow((b_cur - b_old) % r_t, -1, r_t)) % r_t
                            if x_rec == x_true:
                                recovered += 1
                                if total_trans <= t_cap:
                                    recovered_within_tcap += 1
                                solved = True
                        dp_table[dp_key] = (a_cur, b_cur)
                        break
                    dp_table[dp_key] = (a_cur, b_cur)
                    break
        transitions_list.append(total_trans)

    return {
        "toy_p": p_t,
        "toy_a": a_t,
        "toy_r": r_t,
        "dp_bits": dp_bits,
        "trail_cap": trail_cap,
        "t_cap_4_5sqrt_r": t_cap,
        "n_trials": n_trials,
        "recovered": recovered,
        "recovered_within_tcap": recovered_within_tcap,
        "mean_transitions": sum(transitions_list) / len(transitions_list),
        "theory_sqrt_pi_r_2_plus_dp": math.sqrt(math.pi * r_t / 2.0) + (1 << dp_bits),
    }


def verify_invariants() -> dict:
    assert P > 3 and R > 3
    return {
        "p_bits": P.bit_length(),
        "r_bits": R.bit_length(),
        "pure_additive": PURE_ADDITIVE,
    }


def compute_ledger() -> dict:
    e_steps = math.sqrt(math.pi * R / 2.0)
    r_insns_per_step = sum(INSN_ITEMS.values())
    units_per_step = H_PER_STEP + (r_insns_per_step / C)
    w_walk = e_steps * units_per_step
    w_restarts = (2.0**13) * (20.0 * (2.0**88)) * units_per_step
    if A_CURVE == 0:
        w_trail_inits = (2.0**40) * (384.0 * 10.4 * FP_MUL_INSNS / C + 64.0 / C)
        w_table = (65.0 * 384.0 * 10.4 * FP_MUL_INSNS) / C
        w_verify = 384.0 * 10.4 * FP_MUL_INSNS / C
    else:
        w_trail_inits = (2.0**40) * (384.0 * 10.4 * FP_MUL_INSNS / C + 64.0 / C)
        w_table = (65.0 * 384.0 * 10.4 * FP_MUL_INSNS) / C
        w_verify = 384.0 * 10.4 * FP_MUL_INSNS / C * 10.4 * FP_MUL_INSNS / C
    w_dp_io = (2.0**42) * (16.0 + 48.0 + 32.0) / C
    w_pre_post = w_table + w_trail_inits + w_dp_io + w_verify
    e_run = w_walk + w_restarts + w_pre_post

    mem_bytes = 2048.0 * 128.0 + (2.0**43) * 128.0
    peak_mem_log2 = math.log2(mem_bytes)
    assert peak_mem_log2 <= 66.0

    lo_run = Fraction(98, 100)
    target = Fraction(39, 100)
    k_gate = (target * (1 << 64) * lo_run.denominator + lo_run.numerator - 1) // lo_run.numerator
    p_gate = Fraction(k_gate, 1 << 64)
    assert p_gate * lo_run >= target
    assert Fraction(k_gate - 1, 1 << 64) * lo_run < target

    e_total = 1.0 + float(p_gate) * e_run
    score_log2 = math.log2(e_total)
    assert score_log2 <= CLAIMED_BOUND, f"{score_log2:.4f} > {CLAIMED_BOUND}"
    return {
        "e_steps_log2": math.log2(e_steps),
        "r_insns_per_step": r_insns_per_step,
        "units_per_step": units_per_step,
        "e_run_log2": math.log2(e_run),
        "peak_mem_log2": peak_mem_log2,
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
