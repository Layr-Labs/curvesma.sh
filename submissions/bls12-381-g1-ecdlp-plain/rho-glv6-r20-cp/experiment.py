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
BATCH_SIZE = 2048
CP_PERIOD = 64
FP_MUL_INSNS = 383
H_PER_STEP = 1.0
EXTRA_FP_MULS = 2.3  # 2.0 for beta*x, beta^2*x + 0.3 amortized Fermat inversion (B=2048)
# Explicit two-pass instruction breakdown (300 insns/slot):
# Pass 1: 24 (min(y,p-y)) + 16 (min(x,bx,b2x)) + 8 (Tab addr & dx load) + 24 (dx=xT-x, store dx, acc)
# Pass 2: 36 (load dx, acc, xT, yT, x, y; store x3, y3) + 108 (affine Fp adds/subs)
#       + 28 (a,b mod r add) + 12 (DP CBZ+TBNZ) + 16 (checkpoint cmp/write) + 12 (len/cap) + 16 (loop/misc)
CTRL_BREAKDOWN = [24, 16, 8, 24, 36, 108, 28, 12, 16, 12, 16]
CLAIMED_BOUND = 126.70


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


def run_toy_batched_dp_rho(seed: int, n_trials: int = 100) -> dict:
    p_t, a_t, r_t, g_t, beta_t, lam_t = 15139, 0, 15349, (3, 14147), 5650, 6547
    assert (beta_t**2 + beta_t + 1) % p_t == 0 and (lam_t**2 + lam_t + 1) % r_t == 0
    assert ec_mul(lam_t, g_t, a_t, p_t) == ((beta_t * g_t[0]) % p_t, g_t[1])

    dp_bits = 2
    dp_mask = (1 << dp_bits) - 1
    trail_cap = 40 * (1 << dp_bits)
    r_toy = 256
    cp_toy = 16
    b_toy = 16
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
    recovered_within_cutoff = 0
    gated_in = 0
    gated_recovered = 0
    total_escapes = 0
    total_batches = 0
    p_gate = 10075952645303536597 / float(1 << 64)

    for _ in range(n_trials):
        x_true = rng.randrange(1, r_t)
        q_t = ec_mul(x_true, g_t, a_t, p_t)
        if rng.random() < p_gate:
            gated_in += 1
            passed_gate = True
        else:
            passed_gate = False

        tab = []
        while len(tab) < r_toy:
            ah = rng.randrange(1, r_t)
            bh = rng.randrange(1, r_t)
            mh = ec_add(ec_mul(ah, g_t, a_t, p_t), ec_mul(bh, q_t, a_t, p_t), a_t, p_t)
            if mh is not None:
                tab.append([((ah * ui) % r_t, (bh * ui) % r_t, ec_mul(ui, mh, a_t, p_t)) for ui in u_inv])

        def fresh_slot():
            while True:
                ac = rng.randrange(1, r_t)
                bc = rng.randrange(1, r_t)
                pt = ec_add(ec_mul(ac, g_t, a_t, p_t), ec_mul(bc, q_t, a_t, p_t), a_t, p_t)
                if pt is not None:
                    return [pt, ac, bc, -1, 0]

        slots = [fresh_slot() for _ in range(b_toy)]
        dp_table = {}
        total_trans = 0
        solved = False

        while not solved and total_trans < t_cap_toy:
            # Two-pass Montgomery batch inversion across b_toy concurrent slots
            total_batches += 1
            batch_add_pts = []
            dxs = []
            accs = []
            acc = 1
            for s in slots:
                pt, ac, bc, k_cp, length = s
                k_val, t = class_key_and_coset(pt)
                h = k_val & (r_toy - 1)
                at, bt, mt = tab[h][t]
                batch_add_pts.append((at, bt, mt))
                dx = (mt[0] - pt[0]) % p_t
                dxs.append(dx if dx != 0 else 1)
                acc = (acc * (dx if dx != 0 else 1)) % p_t
                accs.append(acc)

            inv = pow(acc, -1, p_t)
            for idx in range(b_toy - 1, -1, -1):
                prev_acc = accs[idx - 1] if idx > 0 else 1
                dx_inv = (inv * prev_acc) % p_t
                inv = (inv * dxs[idx]) % p_t

                pt, ac, bc, k_cp, length = slots[idx]
                at, bt, mt = batch_add_pts[idx]
                if mt[0] == pt[0]:
                    nxt = ec_add(pt, mt, a_t, p_t)
                else:
                    lam = ((mt[1] - pt[1]) * dx_inv) % p_t
                    x3 = (lam * lam - pt[0] - mt[0]) % p_t
                    y3 = (lam * (pt[0] - x3) - pt[1]) % p_t
                    nxt = (x3, y3)

                total_trans += 1
                length += 1
                if nxt is None or length >= trail_cap:
                    slots[idx] = fresh_slot()
                    continue
                ac = (ac + at) % r_t
                bc = (bc + bt) % r_t
                k_val, t_cur = class_key_and_coset(nxt)
                if (k_val & dp_mask) == 0:
                    if k_val in dp_table:
                        a_old, b_old, t_old = dp_table[k_val]
                        a1 = (ac * u_list[t_cur]) % r_t
                        b1 = (bc * u_list[t_cur]) % r_t
                        a0 = (a_old * u_list[t_old]) % r_t
                        b0 = (b_old * u_list[t_old]) % r_t
                        if (b1 - b0) % r_t != 0:
                            x_rec = ((a0 - a1) * pow((b1 - b0) % r_t, -1, r_t)) % r_t
                            if x_rec == x_true:
                                solved = True
                                break
                    dp_table[k_val] = (ac, bc, t_cur)
                    slots[idx] = fresh_slot()
                    continue
                if k_val == k_cp:
                    # Traverse short cycle <= cp_toy steps, escape by doubling
                    best_k, best_pt, best_a, best_b = k_val, nxt, ac, bc
                    ps, as_, bs_ = nxt, ac, bc
                    escaped = False
                    for _ in range(cp_toy):
                        ks, ts = class_key_and_coset(ps)
                        at_s, bt_s, mt_s = tab[ks & (r_toy - 1)][ts]
                        ps = ec_add(ps, mt_s, a_t, p_t)
                        as_ = (as_ + at_s) % r_t
                        bs_ = (bs_ + bt_s) % r_t
                        total_trans += 1
                        if ps is None:
                            break
                        ks2, _ = class_key_and_coset(ps)
                        if ks2 < best_k:
                            best_k, best_pt, best_a, best_b = ks2, ps, as_, bs_
                        if ks2 == k_val:
                            esc_pt = ec_add(best_pt, best_pt, a_t, p_t)
                            if esc_pt is not None:
                                slots[idx] = [esc_pt, (2 * best_a) % r_t, (2 * best_b) % r_t, -1, length]
                                total_escapes += 1
                                escaped = True
                            break
                    if not escaped:
                        slots[idx] = fresh_slot()
                    continue
                if length % cp_toy == 0:
                    k_cp = k_val
                slots[idx] = [nxt, ac, bc, k_cp, length]

        if solved:
            recovered_within_cutoff += 1
            if passed_gate:
                gated_recovered += 1

    return {
        "toy_p": p_t,
        "toy_r": r_t,
        "eq_order": EQ_ORDER,
        "dp_bits": dp_bits,
        "b_toy": b_toy,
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
        "total_batches": total_batches,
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

    l_max = 40.0 * (2.0**88)
    n_trails = t_cap / (2.0**88)
    # 1) Non-cycling DP-free trail of L_max distinct steps: n_trails * exp(-40)
    fail_dp_free = n_trails * math.exp(-40.0)
    # 2) Deterministic cycle 65 <= L <= L_max via birthday self-collision: n_trails * (L_max^2 / (2*N))
    fail_det_cycle = n_trails * (l_max * l_max / (2.0 * n_classes))
    # 3) Escape landing on current trail: (t_cap / (2*R_TABLE)) * (L_max / N)
    fail_escape_self = (t_cap / (2.0 * R_TABLE)) * (l_max / n_classes)
    # 4) Checkpoint 192-bit fp false match + DP overflow + zero-denom + trivial collision
    fail_other = t_cap * (2.0**-192) + 2.0**-100
    assert fail_dp_free + fail_det_cycle + fail_escape_self + fail_other < 2.0**-18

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
        "fail_dp_free": fail_dp_free,
        "fail_det_cycle": fail_det_cycle,
        "fail_escape_self": fail_escape_self,
        "k_gate": str(k_gate),
        "p_gate": float(p_gate),
        "lo_run": float(lo_run),
        "e_total_log2": score_log2,
        "headroom_bits": CLAIMED_BOUND - score_log2,
        "claimed_bound": CLAIMED_BOUND,
    }


def main() -> None:
    raw = sys.stdin.read().strip()
    params = json.loads(raw) if raw else {"seed": 20261216}
    seed = int(params.get("seed", 20261216))
    inv = verify_invariants()
    toy = run_toy_batched_dp_rho(seed)
    assert toy["conditional_success_rate"] >= 0.55, f"Low toy cutoff success: {toy}"
    led = compute_ledger()
    print(json.dumps({"ok": True, "invariants": inv, "toy_experiment": toy, "ledger": led}, indent=2))


if __name__ == "__main__":
    main()
