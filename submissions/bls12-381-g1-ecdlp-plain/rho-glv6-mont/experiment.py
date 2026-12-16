import json
import math
import random
import sys
from collections import deque
from fractions import Fraction

P = int("1a0111ea397fe69a4b1ba7b6434bacd764774b84f38512bf6730d2a0f6b0f6241eabfffeb153ffffb9feffffffffaaab", 16)
R = int("73eda753299d7d483339d80809a1d80553bda402fffe5bfeffffffff00000001", 16)
C = 2000.0
EQ_ORDER = 6
BETA = int("5f19672fdf76ce51ba69c6076a0f77eaddb3a93be6f89688de17d813620a00022e01fffffffefffe", 16)
LAM = int("73eda753299d7d483339d80809a1d804a7780001fffcb7fcfffffffe00000001", 16)
H_PER_STEP = 1.078125
FP_MUL_INSNS = 383
FR_MUL_INSNS = 180
EXTRA_FP_MULS = 2.45625
EXTRA_FR_MULS = 1.316
CTRL_BREAKDOWN = [32, 4, 24, 12, 3, 108, 32, 96]
CLAIMED_BOUND = 126.4
WINDOW_SIZE = 48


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


def run_toy_dp_rho_experiment(seed: int, n_trials: int = 30) -> dict:
    if EQ_ORDER == 6:
        p_t, a_t, r_t, g_t, beta_t, lam_t = 15139, 0, 15349, (3, 14147), 5650, 6547
        assert (beta_t**2 + beta_t + 1) % p_t == 0 and (lam_t**2 + lam_t + 1) % r_t == 0
        assert ec_mul(lam_t, g_t, a_t, p_t) == ((beta_t * g_t[0]) % p_t, g_t[1])
    else:
        # Prime-order a=-3 toy curve for NIST P-256 (|E|=2 negation equivalence)
        p_t, a_t, r_t, g_t, beta_t, lam_t = 15083, -3, 15233, (2, 8399), 1, 1

    dp_bits = 4
    dp_mask = (1 << dp_bits) - 1
    trail_cap = 20 * (1 << dp_bits)

    def canon(pt):
        if pt is None:
            return None, 1
        x, y = pt
        if EQ_ORDER == 6:
            cands = []
            for idx, bx in enumerate([x, (beta_t * x) % p_t, (beta_t * beta_t * x) % p_t]):
                u_lam = [1, lam_t, (lam_t * lam_t) % r_t][idx]
                if y <= p_t // 2:
                    cands.append(((bx, y), u_lam))
                else:
                    cands.append(((bx, (p_t - y) % p_t), (-u_lam) % r_t))
            return min(cands, key=lambda item: item[0])
        if y <= p_t // 2:
            return (x, y), 1
        return (x, (p_t - y) % p_t), (-1) % r_t

    rng = random.Random(seed)
    transitions_list = []
    recovered = 0
    total_fallbacks = 0
    total_window_blocks = 0

    for _ in range(n_trials):
        x_true = rng.randrange(1, r_t)
        q_t = ec_mul(x_true, g_t, a_t, p_t)
        # 64 primary offsets + 64 pure-translation fallback offsets
        mults = []
        while len(mults) < 128:
            aj = rng.randrange(1, r_t)
            bj = rng.randrange(1, r_t)
            mj = ec_add(ec_mul(aj, g_t, a_t, p_t), ec_mul(bj, q_t, a_t, p_t), a_t, p_t)
            if mj is not None:
                mults.append((aj, bj, mj))

        def step(pt, a, b, recent_x):
            nonlocal total_fallbacks, total_window_blocks
            if pt is None:
                for idx in range(64, 576):
                    if idx < 128:
                        at, bt, mt = mults[idx]
                    else:
                        k_mul = idx - 126
                        at = (mults[64][0] * k_mul) % r_t
                        bt = (mults[64][1] * k_mul) % r_t
                        mt = ec_mul(k_mul, mults[64][2], a_t, p_t)
                    c_fb, u_fb = canon(mt)
                    if c_fb is not None and u_fb == 1:
                        return c_fb, (a + at) % r_t, (b + bt) % r_t
                return None, 0, 0
            j = pt[0] & 63
            aj, bj, mj = mults[j]
            c_nxt, u = canon(ec_add(pt, mj, a_t, p_t))
            in_window = c_nxt is not None and ((c_nxt[0] & 0xFFFFFFFFFFFFFFFF) in recent_x)
            two_cycle = c_nxt is not None and (u != 1 and (c_nxt[0] & 63) == j)
            if c_nxt is None or c_nxt == pt or in_window or two_cycle:
                total_fallbacks += 1
                if in_window:
                    total_window_blocks += 1
                for t in range(64, 576):
                    if t < 128:
                        at, bt, mt = mults[t]
                    else:
                        k_mul = t - 126
                        at = (mults[64][0] * k_mul) % r_t
                        bt = (mults[64][1] * k_mul) % r_t
                        mt = ec_mul(k_mul, mults[64][2], a_t, p_t)
                    c_fb, u_fb = canon(ec_add(pt, mt, a_t, p_t))
                    if c_fb is not None and c_fb != pt and u_fb == 1 and ((c_fb[0] & 0xFFFFFFFFFFFFFFFF) not in recent_x):
                        return c_fb, (a + at) % r_t, (b + bt) % r_t
                return None, 0, 0
            return c_nxt, (u * (a + aj)) % r_t, (u * (b + bj)) % r_t

        dp_table = {}
        total_trans = 0
        solved = False
        while not solved and total_trans < 20 * r_t:
            while True:
                a_cur = rng.randrange(1, r_t)
                b_cur = rng.randrange(1, r_t)
                r_cur, u0 = canon(ec_add(ec_mul(a_cur, g_t, a_t, p_t), ec_mul(b_cur, q_t, a_t, p_t), a_t, p_t))
                if r_cur is not None:
                    a_cur, b_cur = (u0 * a_cur) % r_t, (u0 * b_cur) % r_t
                    break
            recent_x = deque([r_cur[0] & 0xFFFFFFFFFFFFFFFF], maxlen=WINDOW_SIZE)
            for _ in range(trail_cap):
                r_cur, a_cur, b_cur = step(r_cur, a_cur, b_cur, recent_x)
                total_trans += 1
                if r_cur is None:
                    break
                recent_x.append(r_cur[0] & 0xFFFFFFFFFFFFFFFF)
                if (r_cur[0] & dp_mask) == 0:
                    if r_cur in dp_table:
                        a_old, b_old = dp_table[r_cur]
                        if (b_cur - b_old) % r_t != 0:
                            x_rec = ((a_old - a_cur) * pow((b_cur - b_old) % r_t, -1, r_t)) % r_t
                            if x_rec == x_true:
                                recovered += 1
                                solved = True
                        dp_table[r_cur] = (a_cur, b_cur)
                        break
                    dp_table[r_cur] = (a_cur, b_cur)
                    break
        transitions_list.append(total_trans)

    return {
        "toy_p": p_t,
        "toy_a": a_t,
        "toy_r": r_t,
        "eq_order": EQ_ORDER,
        "dp_bits": dp_bits,
        "trail_cap": trail_cap,
        "window_size": WINDOW_SIZE,
        "n_trials": n_trials,
        "recovered": recovered,
        "total_fallbacks": total_fallbacks,
        "total_window_blocks": total_window_blocks,
        "mean_transitions": sum(transitions_list) / len(transitions_list),
        "theory_sqrt_pi_r_2E": math.sqrt(math.pi * r_t / (2.0 * EQ_ORDER)),
    }


def verify_invariants() -> dict:
    assert P > 3 and R > 3
    if EQ_ORDER == 6:
        assert BETA is not None and LAM is not None
        assert (BETA**2 + BETA + 1) % P == 0
        assert (LAM**2 + LAM + 1) % R == 0
    return {
        "p_bits": P.bit_length(),
        "r_bits": R.bit_length(),
        "eq_order": EQ_ORDER,
    }


def compute_ledger() -> dict:
    e_steps = math.sqrt(math.pi * R / (2.0 * EQ_ORDER))
    extra_ctrl_insns = sum(CTRL_BREAKDOWN)
    r_insns_per_step = EXTRA_FP_MULS * FP_MUL_INSNS + EXTRA_FR_MULS * FR_MUL_INSNS + extra_ctrl_insns
    units_per_step = H_PER_STEP + (r_insns_per_step / C)
    w_walk = e_steps * units_per_step
    if H_PER_STEP > 0:
        w_pre_post = 128.0 * 384.0 + (2.0**39) * 32.0 / C + 384.0
    else:
        # P-256: convert 384 Jacobian-affine group ops/scalar mul (10.4 F_p muls/op) to reference units
        w_pre_post = (129.0 * 384.0 * 10.4 * FP_MUL_INSNS) / C + (2.0**39) * 32.0 / C
    e_run = w_walk + w_pre_post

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
        "e_steps_log2": math.log2(e_steps),
        "extra_ctrl_insns": extra_ctrl_insns,
        "units_per_step": units_per_step,
        "e_run_log2": math.log2(e_run),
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
    toy = run_toy_dp_rho_experiment(seed)
    assert toy["recovered"] == toy["n_trials"], f"Toy DP rho failed: {toy}"
    led = compute_ledger()
    print(json.dumps({"ok": True, "invariants": inv, "toy_experiment": toy, "ledger": led}, indent=2))


if __name__ == "__main__":
    main()
