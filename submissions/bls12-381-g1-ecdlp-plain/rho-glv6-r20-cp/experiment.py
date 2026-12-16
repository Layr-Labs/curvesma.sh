import json
import math
import random
import sys
from fractions import Fraction

P = int("1a0111ea397fe69a4b1ba7b6434bacd764774b84f38512bf6730d2a0f6b0f6241eabfffeb153ffffb9feffffffffaaab", 16)
R = int("73eda753299d7d483339d80809a1d80553bda402fffe5bfeffffffff00000001", 16)
C = 2000.0
EQ_ORDER = 6
BETA = int("5f19672fdf76ce51ba69c6076a0f77eaddb3a93be6f89688de17d813620a00022e01fffffffefffe", 16)
LAM = int("73eda753299d7d483339d80809a1d804a7780001fffcb7fcfffffffe00000001", 16)

R_TABLE = 1 << 20
CP_PERIOD = 64
FP_MUL_INSNS = 383
H_PER_STEP = 1.0
EXTRA_FP_MULS = 2.3  # 2.0 for beta*x, beta^2*x + 0.3 amortized Fermat inversion (B=2048)
CTRL_BREAKDOWN = [24, 16, 5, 24, 3, 10, 4, 108, 32]
CLAIMED_BOUND = 126.60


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


def run_toy_dp_rho_experiment(seed: int, n_trials: int = 100) -> dict:
    p_t, a_t, r_t, g_t, beta_t, lam_t = 15139, 0, 15349, (3, 14147), 5650, 6547
    assert (beta_t**2 + beta_t + 1) % p_t == 0 and (lam_t**2 + lam_t + 1) % r_t == 0
    assert ec_mul(lam_t, g_t, a_t, p_t) == ((beta_t * g_t[0]) % p_t, g_t[1])

    dp_bits = 2
    dp_mask = (1 << dp_bits) - 1
    trail_cap = 40 * (1 << dp_bits)
    r_toy = 256
    cp_toy = 16
    # Toy Rayleigh cutoff matching production tau = ln(1 / (1 - 0.715)) = 1.255266, plus expected 1-DP tail
    tau = -math.log(1.0 - 0.715)
    t_cap_toy = int(math.ceil(math.sqrt(2.0 * tau * (r_t / float(EQ_ORDER))))) + (1 << dp_bits)

    u_list = [
        1,
        lam_t,
        (lam_t * lam_t) % r_t,
        r_t - 1,
        (r_t - lam_t) % r_t,
        (r_t - lam_t * lam_t) % r_t,
    ]
    u_inv = [pow(u, -1, r_t) for u in u_list]

    def class_key_and_coset(pt):
        if pt is None:
            return None, 0
        x, y = pt
        ny = (p_t - y) % p_t
        s = 1 if ny < y else 0
        k_val = ny if s else y
        xs = [x, (beta_t * x) % p_t, (beta_t * beta_t * x) % p_t]
        j = min(range(3), key=lambda idx: xs[idx])
        return k_val, 3 * s + j

    rng = random.Random(seed)
    transitions_list = []
    recovered_total = 0
    recovered_within_cutoff = 0
    gated_in = 0
    gated_recovered = 0
    total_escapes = 0
    p_gate = 10075952645303536597 / float(1 << 64)

    for _ in range(n_trials):
        x_true = rng.randrange(1, r_t)
        q_t = ec_mul(x_true, g_t, a_t, p_t)
        u_gate = rng.random()
        passed_gate = u_gate < p_gate
        if passed_gate:
            gated_in += 1

        tab = []
        while len(tab) < r_toy:
            ah = rng.randrange(1, r_t)
            bh = rng.randrange(1, r_t)
            mh = ec_add(ec_mul(ah, g_t, a_t, p_t), ec_mul(bh, q_t, a_t, p_t), a_t, p_t)
            if mh is not None:
                row = []
                for ui in u_inv:
                    row.append(((ah * ui) % r_t, (bh * ui) % r_t, ec_mul(ui, mh, a_t, p_t)))
                tab.append(row)

        def step_F(pt, a, b):
            k_val, t = class_key_and_coset(pt)
            h = k_val & (r_toy - 1)
            at, bt, mt = tab[h][t]
            nxt = ec_add(pt, mt, a_t, p_t)
            return nxt, (a + at) % r_t, (b + bt) % r_t

        dp_table = {}
        total_trans = 0
        solved = False
        while not solved and total_trans < t_cap_toy:
            while True:
                a_cur = rng.randrange(1, r_t)
                b_cur = rng.randrange(1, r_t)
                r_cur = ec_add(ec_mul(a_cur, g_t, a_t, p_t), ec_mul(b_cur, q_t, a_t, p_t), a_t, p_t)
                if r_cur is not None:
                    break
            k_cp = -1
            length = 0
            while length < trail_cap and total_trans < t_cap_toy:
                k_val, _ = class_key_and_coset(r_cur)
                if k_val is None:
                    break
                if (k_val & dp_mask) == 0:
                    if k_val in dp_table:
                        a_old, b_old, u_old_pt = dp_table[k_val]
                        _, t_cur = class_key_and_coset(r_cur)
                        _, t_old = class_key_and_coset(u_old_pt)
                        a1 = (a_cur * u_list[t_cur]) % r_t
                        b1 = (b_cur * u_list[t_cur]) % r_t
                        a0 = (a_old * u_list[t_old]) % r_t
                        b0 = (b_old * u_list[t_old]) % r_t
                        if (b1 - b0) % r_t != 0:
                            x_rec = ((a0 - a1) * pow((b1 - b0) % r_t, -1, r_t)) % r_t
                            if x_rec == x_true:
                                solved = True
                        dp_table[k_val] = (a_cur, b_cur, r_cur)
                        break
                    dp_table[k_val] = (a_cur, b_cur, r_cur)
                    break
                if k_val == k_cp:
                    best_k, best_pt, best_a, best_b = k_val, r_cur, a_cur, b_cur
                    p_scan, a_scan, b_scan = r_cur, a_cur, b_cur
                    escaped = False
                    for _ in range(cp_toy):
                        if total_trans >= t_cap_toy:
                            break
                        p_scan, a_scan, b_scan = step_F(p_scan, a_scan, b_scan)
                        total_trans += 1
                        length += 1
                        if p_scan is None:
                            break
                        ks, _ = class_key_and_coset(p_scan)
                        if ks < best_k:
                            best_k, best_pt, best_a, best_b = ks, p_scan, a_scan, b_scan
                        if ks == k_val:
                            r_cur = ec_add(best_pt, best_pt, a_t, p_t)
                            a_cur = (2 * best_a) % r_t
                            b_cur = (2 * best_b) % r_t
                            k_cp = -1
                            total_escapes += 1
                            escaped = True
                            break
                    if not escaped or r_cur is None:
                        break
                    continue
                if length % cp_toy == 0:
                    k_cp = k_val
                r_cur, a_cur, b_cur = step_F(r_cur, a_cur, b_cur)
                total_trans += 1
                length += 1
                if r_cur is None:
                    break
        if solved:
            recovered_total += 1
            recovered_within_cutoff += 1
            if passed_gate:
                gated_recovered += 1
        transitions_list.append(total_trans)

    return {
        "toy_p": p_t,
        "toy_r": r_t,
        "eq_order": EQ_ORDER,
        "dp_bits": dp_bits,
        "r_toy": r_toy,
        "cp_toy": cp_toy,
        "t_cap_toy": t_cap_toy,
        "n_trials": n_trials,
        "recovered_within_cutoff": recovered_within_cutoff,
        "conditional_success_rate": recovered_within_cutoff / float(n_trials),
        "gated_in": gated_in,
        "gated_recovered": gated_recovered,
        "unconditional_gated_rate": gated_recovered / float(n_trials),
        "total_escapes": total_escapes,
        "mean_transitions_at_cutoff": sum(transitions_list) / len(transitions_list),
    }


def verify_invariants() -> dict:
    assert P > 3 and R > 3
    assert (BETA**2 + BETA + 1) % P == 0
    assert (LAM**2 + LAM + 1) % R == 0
    return {"p_bits": P.bit_length(), "r_bits": R.bit_length(), "eq_order": EQ_ORDER}


def compute_ledger() -> dict:
    n_classes = R / float(EQ_ORDER)
    p0_target = 0.715
    tau = -math.log(1.0 - p0_target)
    t_cap = math.sqrt(2.0 * tau * n_classes)

    extra_ctrl_insns = sum(CTRL_BREAKDOWN)
    r_insns_per_step = EXTRA_FP_MULS * FP_MUL_INSNS + extra_ctrl_insns
    units_per_step = H_PER_STEP + (r_insns_per_step / C)

    w_pre = (6.0 * R_TABLE) * 384.0
    w_escape = (t_cap / (2.0 * R_TABLE)) * 65.0 * units_per_step
    w_dp_post = (t_cap / (2.0**88)) * 32.0 / C + 384.0
    w_cap_walk = t_cap * units_per_step + w_pre + w_escape + w_dp_post

    # Itemized failure terms for L_max = 40 * 2^88:
    # 1) Long cycle / trail-cap overflow: (t_cap / 2^88) * exp(-40)
    # 2) Checkpoint 192-bit fp false match: t_cap * 2^-192
    # 3) Zero-denom / trivial collision / DP overflow: < 2^-100
    fail_overflow = (t_cap / (2.0**88)) * math.exp(-40.0)
    fail_fp = t_cap * (2.0**-192)
    fail_other = 2.0**-100
    assert fail_overflow + fail_fp + fail_other < 2.0**-18

    lo_run = Fraction(714, 1000)
    target = Fraction(39, 100)
    k_gate = (target * (1 << 64) * lo_run.denominator + lo_run.numerator - 1) // lo_run.numerator
    p_gate = Fraction(k_gate, 1 << 64)
    assert p_gate * lo_run >= target
    assert Fraction(k_gate - 1, 1 << 64) * lo_run < target

    w_abort = float(1 << 24)
    e_total = (1.0 - float(p_gate)) * w_abort + float(p_gate) * w_cap_walk
    score_log2 = math.log2(e_total)
    assert score_log2 <= CLAIMED_BOUND, f"{score_log2:.4f} > {CLAIMED_BOUND}"
    return {
        "t_cap_log2": math.log2(t_cap),
        "w_pre_log2": math.log2(w_pre),
        "extra_ctrl_insns": extra_ctrl_insns,
        "units_per_step": units_per_step,
        "w_cap_walk_log2": math.log2(w_cap_walk),
        "fail_overflow": fail_overflow,
        "k_gate": str(k_gate),
        "p_gate": float(p_gate),
        "lo_run": float(lo_run),
        "e_total_log2": score_log2,
        "claimed_bound": CLAIMED_BOUND,
    }


def main() -> None:
    raw = sys.stdin.read().strip()
    params = json.loads(raw) if raw else {"seed": 20261216}
    seed = int(params.get("seed", 20261216))
    inv = verify_invariants()
    toy = run_toy_dp_rho_experiment(seed)
    assert toy["conditional_success_rate"] >= 0.55, f"Low toy cutoff success: {toy}"
    led = compute_ledger()
    print(json.dumps({"ok": True, "invariants": inv, "toy_experiment": toy, "ledger": led}, indent=2))


if __name__ == "__main__":
    main()
