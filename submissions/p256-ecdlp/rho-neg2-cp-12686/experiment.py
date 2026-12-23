import json
import math
import random
import sys
from fractions import Fraction

P = int("ffffffff00000001000000000000000000000000ffffffffffffffffffffffff", 16)
R = int("ffffffff00000000ffffffffffffffffbce6faada7179e84f3b9cac2fc632551", 16)
A_CURVE = P - 3
B_CURVE = int("5ac635d8aa3a93e7b3ebbd55769886bc651d06b0cc53b0f63bce3c3e27d2604b", 16)
GX = int("6b17d1f2e12c4247f8bce6e563a440f277037d812deb33a0f4a13945d898c296", 16)
GY = int("4fe342e2fe1a7f9b8ee7eb4a7c0f9e162bce33576b315ececbb6406837bf51f5", 16)

C = 1000.0
EQ_ORDER = 2
TABLE_SIZE = 1 << 20
BATCH_SIZE = 16384
FP_MUL_INSNS = 180
CLAIMED_BOUND = 126.86

# Explicit two-pass B=16384 schedule for 2-class negation checkpoint DP rho
# (sum = 1282 insns/slot = 1.282 units/step at C=1000; zero (a, b) mod r updates on hot path):
INSN_ITEMS = {
    "fp_mul_6x_batch_add": 6 * FP_MUL_INSNS,
    "batch_fermat_inv_ctrl": 16,
    "pass1_load_dx_prefix": 24,
    "pass2_unwind_reload": 24,
    "fp_add_sub_6x": 72,
    "canon_neg_y": 16,
    "table_idx_load": 24,
    "dp_and_checkpoint": 14,
    "edge_and_loop": 12,
}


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


def canon_neg(pt, p: int, r: int):
    if pt is None:
        return None, 1
    x, y = pt
    if y <= p // 2:
        return (x, y), 1
    return (x, (p - y) % p), r - 1


def verify_invariants() -> dict:
    assert P.bit_length() == 256 and R.bit_length() == 256
    assert (GY * GY - (GX * GX * GX + A_CURVE * GX + B_CURVE)) % P == 0
    return {"p_bits": P.bit_length(), "r_bits": R.bit_length(), "eq_order": EQ_ORDER, "on_curve": True}


def verify_batch_inversion(seed: int, batch_size: int = BATCH_SIZE) -> bool:
    p_t = 15083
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


def run_toy_neg2_dp_checkpoint_rho(seed: int, n_trials: int = 100) -> dict:
    """100-trial 2-class negation checkpoint DP rho with deterministic min-cycle-member doubling escape."""
    p_t, a_t, r_t, g_t = 15083, -3, 15233, (2, 8399)
    r_tbl = 64
    tbl_mask = r_tbl - 1
    dp_bits = 2
    dp_mask = (1 << dp_bits) - 1
    cp_period = 8
    trail_cap = 20 * (1 << dp_bits)

    rng = random.Random(seed)
    recovered = 0
    cycle_escapes = 0
    transitions_list = []

    for _ in range(n_trials):
        x_true = rng.randrange(1, r_t)
        q_t = ec_mul(x_true, g_t, a_t, p_t)
        mults = []
        instant_solve = False
        while len(mults) < r_tbl:
            aj = rng.randrange(1, r_t)
            bj = rng.randrange(1, r_t)
            mj = ec_add(ec_mul(aj, g_t, a_t, p_t), ec_mul(bj, q_t, a_t, p_t), a_t, p_t)
            if mj is None:
                assert (-aj * pow(bj, -1, r_t)) % r_t == x_true
                instant_solve = True
                break
            mults.append((aj, bj, mj))
        if instant_solve:
            recovered += 1
            transitions_list.append(1)
            continue

        def step_hot(pt):
            j = 0 if pt is None else (pt[0] & tbl_mask)
            c_pt, _ = canon_neg(ec_add(pt, mults[j][2], a_t, p_t), p_t, r_t)
            return c_pt

        def escape_cycle_hot(pt):
            cur, k_min = pt, pt
            for _ in range(cp_period):
                cur = step_hot(cur)
                if cur is None:
                    return None, False
                if cur < k_min:
                    k_min = cur
                if cur == pt:
                    esc_pt, _ = canon_neg(ec_add(k_min, k_min, a_t, p_t), p_t, r_t)
                    return esc_pt, True
            return None, False

        def replay_trail(a0, b0, steps_target):
            raw0 = ec_add(ec_mul(a0, g_t, a_t, p_t), ec_mul(b0, q_t, a_t, p_t), a_t, p_t)
            pt, u0 = canon_neg(raw0, p_t, r_t)
            a, b = (u0 * a0) % r_t, (u0 * b0) % r_t
            cp = pt
            s = 0
            while s <= steps_target:
                j = 0 if pt is None else (pt[0] & tbl_mask)
                aj, bj, mj = mults[j]
                pt, u = canon_neg(ec_add(pt, mj, a_t, p_t), p_t, r_t)
                a = (u * (a + aj)) % r_t
                b = (u * (b + bj)) % r_t
                s += 1
                if pt is None or (pt[0] & dp_mask) == 0:
                    break
                if pt == cp:
                    cur, ca, cb = pt, a, b
                    k_min, ma, mb = pt, a, b
                    found = False
                    for _ in range(cp_period):
                        cj = cur[0] & tbl_mask
                        caj, cbj, cmj = mults[cj]
                        cur, cu = canon_neg(ec_add(cur, cmj, a_t, p_t), p_t, r_t)
                        ca = (cu * (ca + caj)) % r_t
                        cb = (cu * (cb + cbj)) % r_t
                        if cur is None:
                            break
                        if cur < k_min:
                            k_min, ma, mb = cur, ca, cb
                        if cur == pt:
                            found = True
                            break
                    if not found:
                        break
                    pt, eu = canon_neg(ec_add(k_min, k_min, a_t, p_t), p_t, r_t)
                    a = (eu * (2 * ma)) % r_t
                    b = (eu * (2 * mb)) % r_t
                    cp = pt
                    if pt is None or (pt[0] & dp_mask) == 0:
                        break
                    continue
                if (s % cp_period) == 0:
                    cp = pt
            return pt, a, b

        dp_table = {}
        total_trans = 0
        solved = False
        while not solved and total_trans < 20 * r_t:
            a0 = rng.randrange(1, r_t)
            b0 = rng.randrange(1, r_t)
            pt, _ = canon_neg(ec_add(ec_mul(a0, g_t, a_t, p_t), ec_mul(b0, q_t, a_t, p_t), a_t, p_t), p_t, r_t)
            cp = pt
            for s in range(1, trail_cap + 1):
                pt = step_hot(pt)
                total_trans += 1
                if pt is None:
                    break
                if (pt[0] & dp_mask) == 0:
                    if pt in dp_table:
                        a1_0, b1_0, s1 = dp_table[pt]
                        p1, a1, b1 = replay_trail(a1_0, b1_0, s1)
                        p2, a2, b2 = replay_trail(a0, b0, s)
                        assert p1 == p2
                        denom = (b2 - b1) % r_t
                        if denom != 0 and ((a1 - a2) * pow(denom, -1, r_t)) % r_t == x_true:
                            recovered += 1
                            solved = True
                        dp_table[pt] = (a0, b0, s)
                        break
                    dp_table[pt] = (a0, b0, s)
                    break
                if pt == cp:
                    # print('esc', s)
                    esc_pt, ok = escape_cycle_hot(pt)
                    if not ok or esc_pt is None:
                        break
                    cycle_escapes += 1
                    pt = esc_pt
                    cp = pt
                    if (pt[0] & dp_mask) == 0:
                        if pt in dp_table:
                            a1_0, b1_0, s1 = dp_table[pt]
                            p1, a1, b1 = replay_trail(a1_0, b1_0, s1)
                            p2, a2, b2 = replay_trail(a0, b0, s)
                            assert p1 == p2
                            denom = (b2 - b1) % r_t
                            if denom != 0 and ((a1 - a2) * pow(denom, -1, r_t)) % r_t == x_true:
                                recovered += 1
                                solved = True
                            dp_table[pt] = (a0, b0, s)
                            break
                        dp_table[pt] = (a0, b0, s)
                        break
                    continue
                if (s % cp_period) == 0:
                    cp = pt
        transitions_list.append(total_trans)

    return {
        "toy_p": p_t,
        "toy_r": r_t,
        "eq_order": EQ_ORDER,
        "r_tbl": r_tbl,
        "dp_bits": dp_bits,
        "cp_period": cp_period,
        "n_trials": n_trials,
        "recovered": recovered,
        "cycle_escapes": cycle_escapes,
        "mean_transitions": round(sum(transitions_list) / len(transitions_list), 2),
        "theory_sqrt_pi_r_4_plus_dp": round(math.sqrt(math.pi * r_t / 4.0) + (1 << dp_bits), 2),
    }


def compute_ledger() -> dict:
    merger_factor = math.sqrt(TABLE_SIZE / (TABLE_SIZE - 1.0))
    e_steps = math.sqrt(math.pi * R / (2.0 * EQ_ORDER)) * merger_factor
    r_insns_per_step = sum(INSN_ITEMS.values())
    units_per_step = r_insns_per_step / C

    w_walk = e_steps * units_per_step
    n_trails = e_steps / (2.0**88)
    w_cycle_escapes = (e_steps / (2.0 * TABLE_SIZE)) * (64.0 * units_per_step + 384.0)
    w_cap_overflows = n_trails * math.exp(-20.0) * (20.0 * (2.0**88)) * units_per_step
    w_restarts = w_cycle_escapes + w_cap_overflows
    w_trail_inits = (2.0**40) * (384.0 + 64.0 / C)
    w_table = float(TABLE_SIZE) * 384.0
    w_replay = 2.0 * (20.0 * (2.0**88)) * (units_per_step + 216.0 / C)
    w_dp_io = (2.0**42) * 96.0 / C
    w_verify = 384.0
    w_pre_post = w_table + w_trail_inits + w_dp_io + w_replay + w_verify
    e_run = w_walk + w_restarts + w_pre_post

    mem_bytes = BATCH_SIZE * 128.0 + TABLE_SIZE * 64.0 + (2.0**43) * 128.0
    peak_mem_log2 = math.log2(mem_bytes)
    assert peak_mem_log2 <= 66.0

    lo_run = Fraction(995, 1000)
    target = Fraction(39, 100)
    k_gate = (target * (1 << 64) * lo_run.denominator + lo_run.numerator - 1) // lo_run.numerator
    p_gate = Fraction(k_gate, 1 << 64)
    assert p_gate * lo_run >= target
    assert Fraction(k_gate - 1, 1 << 64) * lo_run < target

    e_total = 1.0 + float(p_gate) * e_run
    score_log2 = math.log2(e_total)
    assert score_log2 <= CLAIMED_BOUND, f"{score_log2:.5f} > {CLAIMED_BOUND}"
    return {
        "table_size": TABLE_SIZE,
        "merger_factor": round(merger_factor, 10),
        "e_steps_log2": math.log2(e_steps),
        "r_insns_per_step": r_insns_per_step,
        "units_per_step": units_per_step,
        "w_walk_log2": math.log2(w_walk),
        "w_restarts_log2": math.log2(w_restarts),
        "w_pre_post_log2": math.log2(w_pre_post),
        "e_run_log2": math.log2(e_run),
        "peak_mem_log2": peak_mem_log2,
        "k_gate": str(k_gate),
        "p_gate": float(p_gate),
        "lo_run": float(lo_run),
        "e_total_log2": score_log2,
        "headroom_bits": CLAIMED_BOUND - score_log2,
        "claimed_bound": CLAIMED_BOUND,
    }


def main() -> None:
    raw = sys.stdin.read().strip() if not sys.stdin.isatty() else ""
    params = json.loads(raw) if raw else {"seed": 20261217}
    seed = int(params.get("seed", 20261217))
    inv = verify_invariants()
    batch_ok = verify_batch_inversion(seed, BATCH_SIZE)
    toy = run_toy_neg2_dp_checkpoint_rho(seed, 100)
    assert toy["recovered"] == toy["n_trials"], f"Toy neg2 DP rho failed: {toy}"
    led = compute_ledger()
    print(json.dumps({"ok": True, "invariants": inv, "batch_inv_verified": batch_ok, "toy_experiment": toy, "ledger": led}, indent=2))


if __name__ == "__main__":
    main()
