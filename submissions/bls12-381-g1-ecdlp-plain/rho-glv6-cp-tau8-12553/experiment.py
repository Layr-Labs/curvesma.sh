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
BETA = int("5f19672fdf76ce51ba69c6076a0f77eaddb3a93be6f89688de17d813620a00022e01fffffffefffe", 16)
LAM = int("73eda753299d7d483339d80809a1d804a7780001fffcb7fcfffffffe00000001", 16)

C = 2000.0
EQ_ORDER = 6
TABLE_SIZE = 1 << 20
BATCH_SIZE = 16384
DP_BITS = 88
DP_CAP_ENTRIES = 1 << 50   # 2^50 * 128 B = 2^57 B <= 2^66 B
CP_PERIOD = 64
H_PER_STEP = 1.0
FP_MUL_INSNS = 383
TAU_CAP = 8.0              # Rayleigh tail: exp(-6.0) = 0.002479
CLAIMED_BOUND = 125.53

# Explicit two-pass B=16384 schedule for 6-class GLV+negation checkpoint DP rho
# (sum = 677 insns/slot; zero (a, b) mod r updates on the hot path; replay on collision only):
INSN_ITEMS = {
    "batch_fermat_inv_0_04M": 16,   # ceil(430 * 383 / 16384) = 10.05 + 6 acc==0/control
    "pass1_load_dx_prefix": 24,     # load x_i, table x_j, dx_i = x_j - x_i, store dx_i & acc_i
    "pass2_unwind_reload": 24,      # reload dx_i, acc_{i-1}, y_i, y_j, x_i, x_j; store x3_i, y3_i
    "fp_add_sub_6x": 108,           # 6 Fp add/sub chains (18 insns each)
    "canon_beta_mul": 383,          # 1 full Fp mul x1 = beta * x (COST_MODEL.md: 383 insns)
    "canon_beta2_neg_add": 18,      # 1 Fp add/negate x2 = -(x + x1) mod p
    "canon_cmp_select_y": 54,       # 3-way min select (x, x1, x2) + conditional negate y <= p/2
    "table_idx_load": 24,           # x & (2^20 - 1), offset addr, load M_j
    "dp_and_checkpoint": 14,        # DP d=88 check, K_cp compare, period-64 & cap check
    "edge_and_loop": 12,            # x1 == x2 branchless edge check + loop counter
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


def canon_1mul(pt, p: int, beta: int, lam: int, r: int):
    """Canonicalize equivalence class using 1 mul (x1 = beta*x) and 1 add (x2 = -(x + x1))."""
    if pt is None:
        return None, 1
    x, y = pt
    x1 = (beta * x) % p
    x2 = (-(x + x1)) % p
    if x <= x1 and x <= x2:
        xc, u_lam = x, 1
    elif x1 <= x2:
        xc, u_lam = x1, lam
    else:
        xc, u_lam = x2, (lam * lam) % r
    if y <= p // 2:
        return (xc, y), u_lam
    return (xc, (p - y) % p), (-u_lam) % r


def verify_invariants() -> dict:
    assert P > 3 and R > 3
    assert (BETA * BETA + BETA + 1) % P == 0
    assert (LAM * LAM + LAM + 1) % R == 0
    assert (GY * GY - (GX * GX * GX + B_CURVE)) % P == 0
    phi_g = ((BETA * GX) % P, GY)
    lam_g = ec_mul(LAM, (GX, GY), A_CURVE, P)
    assert phi_g == lam_g
    x1 = (BETA * GX) % P
    x2 = (-(GX + x1)) % P
    assert x2 == ((BETA * BETA) * GX) % P
    return {
        "p_bits": P.bit_length(),
        "r_bits": R.bit_length(),
        "eq_order": EQ_ORDER,
        "beta_bits": BETA.bit_length(),
        "beta2_identity_ok": True,
        "phi_eq_lambda_ok": True,
    }


def verify_batch_inversion(seed: int, batch_size: int = BATCH_SIZE) -> bool:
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


def run_toy_glv6_dp_checkpoint_rho(seed: int, n_trials: int = 100) -> dict:
    """100-trial 6-class GLV+negation checkpoint DP rho with deterministic min-cycle-member doubling escape.
    Enforces the EXACT Rayleigh cap t_cap = ceil(sqrt(2*TAU_CAP*r/6)) and checks strict hot-path/replay parity.
    """
    p_t, a_t, r_t, g_t, beta_t, lam_t = 15139, 0, 15349, (3, 14147), 5650, 6547
    assert (beta_t * beta_t + beta_t + 1) % p_t == 0
    assert (lam_t * lam_t + lam_t + 1) % r_t == 0
    assert ec_mul(lam_t, g_t, a_t, p_t) == ((beta_t * g_t[0]) % p_t, g_t[1])

    r_tbl = 64
    tbl_mask = r_tbl - 1
    dp_bits = 2
    dp_mask = (1 << dp_bits) - 1
    cp_period = 8
    trail_cap = 20 * (1 << dp_bits)
    t_cap = int(math.ceil(math.sqrt(2.0 * TAU_CAP * r_t / EQ_ORDER)))

    rng = random.Random(seed)
    recovered_within_cap = 0
    cycle_escapes = 0
    escape_direct_dp_hits = 0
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
            recovered_within_cap += 1
            transitions_list.append(1)
            continue

        def step_hot(pt):
            j = 0 if pt is None else (pt[0] & tbl_mask)
            c_pt, _ = canon_1mul(ec_add(pt, mults[j][2], a_t, p_t), p_t, beta_t, lam_t, r_t)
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
                    esc_pt, _ = canon_1mul(ec_add(k_min, k_min, a_t, p_t), p_t, beta_t, lam_t, r_t)
                    return esc_pt, True
            return None, False

        def replay_until_dp(a0, b0, max_steps):
            raw0 = ec_add(ec_mul(a0, g_t, a_t, p_t), ec_mul(b0, q_t, a_t, p_t), a_t, p_t)
            pt, u0 = canon_1mul(raw0, p_t, beta_t, lam_t, r_t)
            a, b = (u0 * a0) % r_t, (u0 * b0) % r_t
            cp = pt
            for s in range(1, max_steps + 1):
                j = 0 if pt is None else (pt[0] & tbl_mask)
                aj, bj, mj = mults[j]
                pt, u = canon_1mul(ec_add(pt, mj, a_t, p_t), p_t, beta_t, lam_t, r_t)
                a = (u * (a + aj)) % r_t
                b = (u * (b + bj)) % r_t
                if pt is None:
                    return None, a, b, s
                if (pt[0] & dp_mask) == 0:
                    return pt, a, b, s
                if pt == cp:
                    cur, ca, cb = pt, a, b
                    k_min, ma, mb = pt, a, b
                    found = False
                    for _ in range(cp_period):
                        cj = cur[0] & tbl_mask
                        caj, cbj, cmj = mults[cj]
                        cur, cu = canon_1mul(ec_add(cur, cmj, a_t, p_t), p_t, beta_t, lam_t, r_t)
                        ca = (cu * (ca + caj)) % r_t
                        cb = (cu * (cb + cbj)) % r_t
                        if cur is None:
                            return None, ca, cb, s
                        if cur < k_min:
                            k_min, ma, mb = cur, ca, cb
                        if cur == pt:
                            found = True
                            break
                    if not found:
                        return None, a, b, s
                    pt, eu = canon_1mul(ec_add(k_min, k_min, a_t, p_t), p_t, beta_t, lam_t, r_t)
                    a = (eu * (2 * ma)) % r_t
                    b = (eu * (2 * mb)) % r_t
                    cp = pt
                    if pt is None or (pt[0] & dp_mask) == 0:
                        return pt, a, b, s
                    continue
                if (s % cp_period) == 0:
                    cp = pt
            return None, a, b, max_steps

        dp_table = {}
        total_trans = 0
        solved = False
        while not solved and total_trans < t_cap:
            a0 = rng.randrange(1, r_t)
            b0 = rng.randrange(1, r_t)
            pt, _ = canon_1mul(ec_add(ec_mul(a0, g_t, a_t, p_t), ec_mul(b0, q_t, a_t, p_t), a_t, p_t), p_t, beta_t, lam_t, r_t)
            cp = pt
            for s in range(1, min(trail_cap, t_cap - total_trans) + 1):
                pt = step_hot(pt)
                total_trans += 1
                if pt is None:
                    break
                hit_dp = (pt[0] & dp_mask) == 0
                escaped = False
                if not hit_dp and pt == cp:
                    esc_pt, ok = escape_cycle_hot(pt)
                    if not ok or esc_pt is None:
                        break
                    cycle_escapes += 1
                    pt = esc_pt
                    cp = pt
                    escaped = True
                    if (pt[0] & dp_mask) == 0:
                        hit_dp = True
                        escape_direct_dp_hits += 1
                if hit_dp:
                    if pt in dp_table:
                        a1_0, b1_0 = dp_table[pt]
                        p1, a1, b1, _ = replay_until_dp(a1_0, b1_0, trail_cap)
                        p2, a2, b2, s2 = replay_until_dp(a0, b0, trail_cap)
                        assert p1 == pt and p2 == pt and s2 == s, f"Replay mismatch: {p1} {p2} {pt} s2={s2} s={s}"
                        denom = (b2 - b1) % r_t
                        if denom != 0 and ((a1 - a2) * pow(denom, -1, r_t)) % r_t == x_true:
                            recovered_within_cap += 1
                            solved = True
                        dp_table[pt] = (a0, b0)
                        break
                    dp_table[pt] = (a0, b0)
                    break
                if not escaped and (s % cp_period) == 0:
                    cp = pt
        transitions_list.append(total_trans)

    return {
        "toy_p": p_t,
        "toy_r": r_t,
        "eq_order": EQ_ORDER,
        "r_tbl": r_tbl,
        "dp_bits": dp_bits,
        "cp_period": cp_period,
        "tau_cap": TAU_CAP,
        "t_cap_enforced": t_cap,
        "n_trials": n_trials,
        "recovered_within_cap": recovered_within_cap,
        "cycle_escapes": cycle_escapes,
        "escape_direct_dp_hits": escape_direct_dp_hits,
        "mean_transitions": round(sum(transitions_list) / len(transitions_list), 2),
        "theory_sqrt_pi_r_12_plus_dp": round(math.sqrt(math.pi * r_t / 12.0) + (1 << dp_bits), 2),
    }


def compute_ledger() -> dict:
    sigma = math.sqrt(R / float(EQ_ORDER))
    # Conservative fixed-offset merger factor: canon(A+M)=canon(B+M) can only increase mergers above (R-1)/R
    merger_factor = math.sqrt(TABLE_SIZE / (TABLE_SIZE - 1.0))
    sigma_eff = sigma * merger_factor
    s_cap = math.sqrt(2.0 * TAU_CAP) * sigma_eff
    # Conditional expected steps E[min(T, s_cap)] under Rayleigh(sigma_eff)
    e_steps = sigma_eff * math.sqrt(math.pi / 2.0) * math.erf(math.sqrt(TAU_CAP))

    r_insns_per_step = sum(INSN_ITEMS.values())
    units_per_step = H_PER_STEP + (r_insns_per_step / C)

    w_walk = e_steps * units_per_step
    n_trails_cap = s_cap / (2.0**DP_BITS)
    # Cycle-escape traversal (<= 64 steps) + 1 escape doubling (384 units) per detected cycle
    w_cycle_escapes = (e_steps / (6.0 * TABLE_SIZE)) * (float(CP_PERIOD) * units_per_step + 384.0)
    # Non-trapped DP trail-cap overflows (L_cap = 20 * 2^88, prob exp(-20) per trail)
    w_cap_overflows = n_trails_cap * math.exp(-20.0) * (20.0 * (2.0**DP_BITS)) * units_per_step
    w_restarts = w_cycle_escapes + w_cap_overflows
    # Trail starts (2^40 cap), table init (2^20 * 384), DP I/O, 2-trail replay, verify
    w_trail_inits = (2.0**40) * (384.0 + 64.0 / C)
    w_table = float(TABLE_SIZE) * 384.0
    w_replay = 2.0 * (20.0 * (2.0**DP_BITS)) * (units_per_step + 396.0 / C)
    w_dp_io = (2.0**42) * 96.0 / C
    w_verify = 384.0
    w_pre_post = w_table + w_trail_inits + w_dp_io + w_replay + w_verify
    e_run = w_walk + w_restarts + w_pre_post

    # Peak memory: batch buffer + R=2^20 table + DP store (2^50 entries * 128 B = 2^57 B <= 2^66 B)
    mem_bytes = BATCH_SIZE * 192.0 + TABLE_SIZE * 96.0 + float(DP_CAP_ENTRIES) * 128.0
    peak_mem_log2 = math.log2(mem_bytes)
    assert peak_mem_log2 <= 66.0

    # Derived conditional run-success lower bound lo_run:
    p_rayleigh_tail = math.exp(-TAU_CAP)
    p_dp_overflow = n_trails_cap / float(DP_CAP_ENTRIES)   # Markov bound on DP count >= DP_CAP_ENTRIES
    p_exc = 6.0 * s_cap / float(P)
    lo_run_raw = 1.0 - p_rayleigh_tail - p_dp_overflow - p_exc
    # Conservative rational floor strictly below lo_run_raw
    lo_run_num = int(math.floor(lo_run_raw * 10000))
    lo_run = Fraction(lo_run_num, 10000)
    assert float(lo_run) <= lo_run_raw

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
        "tau_cap": TAU_CAP,
        "s_cap_log2": math.log2(s_cap),
        "e_steps_log2": math.log2(e_steps),
        "r_insns_per_step": r_insns_per_step,
        "units_per_step": units_per_step,
        "w_walk_log2": math.log2(w_walk),
        "w_restarts_log2": math.log2(w_restarts),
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


def main() -> None:
    raw = sys.stdin.read().strip() if not sys.stdin.isatty() else ""
    params = json.loads(raw) if raw else {"seed": 20261217}
    seed = int(params.get("seed", 20261217))
    inv = verify_invariants()
    batch_ok = verify_batch_inversion(seed, BATCH_SIZE)
    toy = run_toy_glv6_dp_checkpoint_rho(seed, 100)
    assert toy["recovered_within_cap"] >= 90, f"Toy GLV-6 DP rho too low: {toy}"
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
