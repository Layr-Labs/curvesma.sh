import json
import math
import random
import sys
from fractions import Fraction

P = int("1a0111ea397fe69a4b1ba7b6434bacd764774b84f38512bf6730d2a0f6b0f6241eabfffeb153ffffb9feffffffffaaab", 16)
R = int("73eda753299d7d483339d80809a1d80553bda402fffe5bfeffffffff00000001", 16)
A_CURVE = 0
B_CURVE = 4
GX = int("17f1d3a73197d7942695638c4fa9ac0fc3688c4f9774b905a14e3a3f171bac586c55e83ff97a1aeffb3af00adb22c6bb", 16)
GY = int("08b3f481e3aaa0f1a09e30ed741d8ae4fcf5e095d5d00af600db18cb2c04b3edd03cc744a2888ae40caa232946c5e7e1", 16)

C = 2000.0
H_PER_STEP = 1.0
FP_MUL_INSNS = 383
TABLE_SIZE = 1 << 20
BATCH_SIZE = 65536
DP_BITS = 88
DP_CAP_ENTRIES = 1 << 52   # 2^52 * 128 B = 2^59 B <= 2^66 B
TAU_CAP = 6.0              # Rayleigh tail: exp(-6.0) = 0.002479
CLAIMED_BOUND = 126.50

# Exact 1-to-1 two-pass B=65536 hot-path schedule for pure-additive (|E|=1) replay-only DP rho
# (sum = 94 insns/slot = 0.0470 units + 1.0 H-unit = 1.0470 units/step; zero scalar_mod_r on hot path):
INSN_ITEMS = {
    "batch_fermat_inv_0_01M": 9,    # ceil(430 * 383 / 65536) = 3 insns + 6 insns acc==0/control
    "pass1_load_dx_prefix": 24,     # load x_i, table x_j, dx_i = x_j - x_i, store dx_i & acc_i
    "pass2_unwind_reload": 24,      # reload dx_i, acc_{i-1}, y_i, y_j, x_i, x_j; store x3_i, y3_i
    # A=0 inside the official 6M batched incomplete affine BLS12-381 G1 reference op
    # ("Do not double-count a reference operation and its implementation", classical-group-work-v2.json).
    "table_idx_load": 17,           # x & (R-1), offset addr, load M_j
    "dp_check_and_cap": 8,          # d=88 DP check + trail cap check
    "edge_and_loop": 12,            # x1 == x2 branchless edge check + loop counter
}


def ec_add(pt1, pt2, a_curve: int, p: int):
    if pt1 is None: return pt2
    if pt2 is None: return pt1
    x1, y1 = pt1; x2, y2 = pt2
    if x1 == x2:
        if (y1 + y2) % p == 0: return None
        lam = ((3 * x1 * x1 + a_curve) * pow(2 * y1, -1, p)) % p
    else:
        lam = ((y2 - y1) * pow(x2 - x1, -1, p)) % p
    x3 = (lam * lam - x1 - x2) % p
    y3 = (lam * (x1 - x3) - y1) % p
    return (x3, y3)


def ec_mul(k: int, pt, a_curve: int, p: int):
    res, cur = None, pt
    while k > 0:
        if k & 1: res = ec_add(res, cur, a_curve, p)
        cur = ec_add(cur, cur, a_curve, p)
        k >>= 1
    return res


def verify_invariants() -> dict:
    assert P.bit_length() == 381 and R.bit_length() == 255
    assert (GY * GY - (GX * GX * GX + B_CURVE)) % P == 0
    return {"p_bits": P.bit_length(), "r_bits": R.bit_length(), "eq_order": 1, "on_curve": True}


def verify_batch_inversion(seed: int, batch_size: int = BATCH_SIZE) -> bool:
    p_t = 15139
    rng = random.Random(seed ^ 0x9E3779B9)
    vals = [rng.randrange(1, p_t) for _ in range(batch_size)]
    prefix = [vals[0]]
    for i in range(1, batch_size):
        prefix.append((prefix[-1] * vals[i]) % p_t)
    inv_all = pow(prefix[-1], -1, p_t)
    out = [0] * batch_size
    for i in range(batch_size - 1, 0, -1):
        out[i] = (inv_all * prefix[i - 1]) % p_t
        inv_all = (inv_all * vals[i]) % p_t
    out[0] = inv_all
    for v, iv in zip(vals, out):
        assert (v * iv) % p_t == 1
    return True


def run_toy_pure_additive_dp_rho(seed: int, n_trials: int = 200) -> dict:
    p_t, a_t, r_t, g_t = 15139, 0, 15349, (3, 14147)
    r_tbl = 64
    tbl_mask = r_tbl - 1
    dp_bits = 2
    dp_mask = (1 << dp_bits) - 1
    trail_cap = 20 * (1 << dp_bits)
    t_cap = int(math.ceil(math.sqrt(2.0 * TAU_CAP * r_t)))

    rng = random.Random(seed)
    rec = 0
    trans = []
    for _ in range(n_trials):
        x_true = rng.randrange(1, r_t)
        q_t = ec_mul(x_true, g_t, a_t, p_t)
        mults = []
        instant = False
        while len(mults) < r_tbl:
            aj, bj = rng.randrange(1, r_t), rng.randrange(1, r_t)
            mj = ec_add(ec_mul(aj, g_t, a_t, p_t), ec_mul(bj, q_t, a_t, p_t), a_t, p_t)
            if mj is None:
                assert (-aj * pow(bj, -1, r_t)) % r_t == x_true
                instant = True; break
            mults.append((aj, bj, mj))
        if instant:
            rec += 1; trans.append(1); continue

        def replay(a0, b0):
            pt = ec_add(ec_mul(a0, g_t, a_t, p_t), ec_mul(b0, q_t, a_t, p_t), a_t, p_t)
            a, b = a0, b0
            for s in range(1, trail_cap + 1):
                j = 0 if pt is None else (pt[0] & tbl_mask)
                aj, bj, mj = mults[j]
                pt = ec_add(pt, mj, a_t, p_t)
                a = (a + aj) % r_t
                b = (b + bj) % r_t
                if pt is None or (pt[0] & dp_mask) == 0:
                    return pt, a, b, s
            return None, a, b, trail_cap

        dp_table = {}
        t_used = 0
        solved = False
        while not solved and t_used < t_cap:
            a0, b0 = rng.randrange(1, r_t), rng.randrange(1, r_t)
            pt = ec_add(ec_mul(a0, g_t, a_t, p_t), ec_mul(b0, q_t, a_t, p_t), a_t, p_t)
            for s in range(1, min(trail_cap, t_cap - t_used) + 1):
                j = 0 if pt is None else (pt[0] & tbl_mask)
                pt = ec_add(pt, mults[j][2], a_t, p_t)
                t_used += 1
                if pt is None:
                    break
                if (pt[0] & dp_mask) == 0:
                    if pt in dp_table:
                        a1_0, b1_0 = dp_table[pt]
                        p1, a1, b1, _ = replay(a1_0, b1_0)
                        p2, a2, b2, s2 = replay(a0, b0)
                        assert p1 == pt and p2 == pt and s2 == s
                        denom = (b2 - b1) % r_t
                        if denom != 0 and ((a1 - a2) * pow(denom, -1, r_t)) % r_t == x_true:
                            rec += 1; solved = True
                        dp_table[pt] = (a0, b0)
                        break
                    dp_table[pt] = (a0, b0)
                    break
        trans.append(t_used)

    return {
        "toy_p": p_t, "toy_r": r_t, "eq_order": 1, "r_tbl": r_tbl, "dp_bits": dp_bits,
        "tau_cap": TAU_CAP, "t_cap_enforced": t_cap, "n_trials": n_trials,
        "recovered_within_cap": rec,
        "mean_transitions": round(sum(trans) / len(trans), 2),
        "theory_sqrt_pi_r_2_plus_dp": round(math.sqrt(math.pi * r_t / 2.0) + (1 << dp_bits), 2),
    }


def compute_ledger() -> dict:
    sigma = math.sqrt(float(R))
    merger_factor = math.sqrt(TABLE_SIZE / (TABLE_SIZE - 1.0))
    sigma_eff = sigma * merger_factor
    s_cap = math.sqrt(2.0 * TAU_CAP) * sigma_eff
    e_steps = sigma_eff * math.sqrt(math.pi / 2.0) * math.erf(math.sqrt(TAU_CAP))

    r_insns_per_step = sum(INSN_ITEMS.values())
    units_per_step = H_PER_STEP + (r_insns_per_step / C)
    w_walk = e_steps * units_per_step
    n_trails_cap = s_cap / (2.0**DP_BITS)
    w_cap_overflows = n_trails_cap * math.exp(-20.0) * (20.0 * (2.0**DP_BITS)) * units_per_step
    w_trail_inits = (2.0**42) * (384.0 + 64.0 / C)
    w_table = float(TABLE_SIZE) * 384.0
    w_replay = 2.0 * (20.0 * (2.0**DP_BITS)) * (units_per_step + 36.0 / C)
    w_dp_io = (2.0**43) * 96.0 / C
    w_verify = 384.0
    w_pre_post = w_table + w_trail_inits + w_dp_io + w_replay + w_verify
    e_run = w_walk + w_cap_overflows + w_pre_post

    mem_bytes = BATCH_SIZE * 192.0 + TABLE_SIZE * 96.0 + float(DP_CAP_ENTRIES) * 128.0
    peak_mem_log2 = math.log2(mem_bytes)
    assert peak_mem_log2 <= 66.0

    p_rayleigh_tail = math.exp(-TAU_CAP)
    p_dp_overflow = n_trails_cap / float(DP_CAP_ENTRIES)
    p_exc = 6.0 * s_cap / float(R)
    lo_run_raw = 1.0 - p_rayleigh_tail - p_dp_overflow - p_exc
    lo_run = Fraction(int(math.floor(lo_run_raw * 10000)), 10000)

    target = Fraction(39, 100)
    k_gate = (target * (1 << 64) * lo_run.denominator + lo_run.numerator - 1) // lo_run.numerator
    p_gate = Fraction(k_gate, 1 << 64)
    assert p_gate * lo_run >= target
    assert Fraction(k_gate - 1, 1 << 64) * lo_run < target

    e_total = 1.0 + float(p_gate) * e_run
    score_log2 = math.log2(e_total)
    assert score_log2 <= CLAIMED_BOUND, f"{score_log2:.5f} > {CLAIMED_BOUND}"
    return {
        "r_insns_per_step": r_insns_per_step,
        "units_per_step": units_per_step,
        "merger_factor": round(merger_factor, 10),
        "s_cap_log2": math.log2(s_cap),
        "e_steps_log2": math.log2(e_steps),
        "w_walk_log2": math.log2(w_walk),
        "w_cap_overflows_log2": math.log2(w_cap_overflows),
        "w_pre_post_log2": math.log2(w_pre_post),
        "e_run_log2": math.log2(e_run),
        "peak_mem_log2": peak_mem_log2,
        "p_rayleigh_tail": round(p_rayleigh_tail, 6),
        "p_dp_overflow_markov": round(p_dp_overflow, 6),
        "p_exc_log2": round(math.log2(p_exc), 2),
        "lo_run_derived": round(lo_run_raw, 6),
        "lo_run_used": float(lo_run),
        "k_gate": str(k_gate),
        "p_gate": float(p_gate),
        "e_total_log2": score_log2,
        "headroom_bits": CLAIMED_BOUND - score_log2,
        "claimed_bound": CLAIMED_BOUND,
    }


def main():
    raw = sys.stdin.read().strip() if not sys.stdin.isatty() else ""
    params = json.loads(raw) if raw else {"seed": 20261217}
    seed = int(params.get("seed", 20261217))
    inv = verify_invariants()
    batch_ok = verify_batch_inversion(seed, BATCH_SIZE)
    toy = run_toy_pure_additive_dp_rho(seed, 200)
    assert toy["recovered_within_cap"] >= 185
    led = compute_ledger()
    print(json.dumps({
        "ok": True,
        "invariants": inv,
        "batch_inv_verified": batch_ok,
        "toy_experiment": toy,
        "ledger": led,
    }, indent=2))


if __name__ == "__main__":
    main()
