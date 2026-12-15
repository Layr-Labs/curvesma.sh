import json
import math
import random
import sys
from fractions import Fraction

PURE_ADDITIVE = True
P = int("1a0111ea397fe69a4b1ba7b6434bacd764774b84f38512bf6730d2a0f6b0f6241eabfffeb153ffffb9feffffffffaaab", 16)
R = int("73eda753299d7d483339d80809a1d80553bda402fffe5bfeffffffff00000001", 16)
C = 20000.0
PAIRING_COST = 256.0
SLOT_BYTES = 768
LDP_WORDS = 36
CLAIMED_BOUND = 126.8


def run_toy_gt_dp_rho(seed: int, n_trials: int = 100) -> dict:
    # Safe-prime subgroup of order r_t = 15101 mod p_t = 30203, generator g_t = 3
    p_t, r_t, g_t = 30203, 15101, 3
    assert pow(g_t, r_t, p_t) == 1 and g_t != 1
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
        z_t = pow(g_t, x_true, p_t)
        mults = []
        instant_solve = False
        while len(mults) < 64:
            aj = rng.randrange(1, r_t)
            bj = rng.randrange(1, r_t)
            mj = (pow(g_t, aj, p_t) * pow(z_t, bj, p_t)) % p_t
            if mj == 1:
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

        dp_table = {}
        total_trans = 0
        solved = False
        while not solved and total_trans < 20 * r_t:
            a_cur = rng.randrange(1, r_t)
            b_cur = rng.randrange(1, r_t)
            r_cur = (pow(g_t, a_cur, p_t) * pow(z_t, b_cur, p_t)) % p_t
            for _ in range(trail_cap):
                aj, bj, mj = mults[r_cur & 63]
                r_cur = (r_cur * mj) % p_t
                a_cur = (a_cur + aj) % r_t
                b_cur = (b_cur + bj) % r_t
                total_trans += 1
                if (r_cur & dp_mask) == 0:
                    if r_cur in dp_table:
                        a_old, b_old = dp_table[r_cur]
                        if (b_cur - b_old) % r_t != 0:
                            x_rec = ((a_old - a_cur) * pow((b_cur - b_old) % r_t, -1, r_t)) % r_t
                            if x_rec == x_true:
                                recovered += 1
                                if total_trans <= t_cap:
                                    recovered_within_tcap += 1
                                solved = True
                        dp_table[r_cur] = (a_cur, b_cur)
                        break
                    dp_table[r_cur] = (a_cur, b_cur)
                    break
        transitions_list.append(total_trans)

    return {
        "toy_p": p_t,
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


def compute_ledger() -> dict:
    e_steps = math.sqrt(math.pi * R / 2.0)
    # Itemized scalar overhead per tower/Montgomery F_p12 step:
    # 12 (index+addr) + LDP_WORDS (load M_j) + 4 (load a_j,b_j) + 36 (a,b mod r) + 8 (DP mask) + LDP_WORDS (store lane) + 8 (loop)
    r_step = 12 + LDP_WORDS + 4 + 36 + 8 + LDP_WORDS + 8
    units_per_step = 1.0 + (r_step / C)
    w_walk = e_steps * units_per_step
    w_restarts = (2.0**13) * (20.0 * (2.0**88)) * units_per_step
    # Fresh trail init (E[DP] ~ 2^40 trails * 384 G_T muls + 64 PRNG insns), DP writes/probes (2^42 * (SLOT_BYTES/8 + 32)/C), final verify (384 ops)
    w_trail_inits = (2.0**40) * (384.0 + 64.0 / C)
    w_dp_io = (2.0**42) * ((SLOT_BYTES / 8.0) + 32.0) / C
    w_pre_post = PAIRING_COST + 64.0 * 384.0 + w_trail_inits + w_dp_io + 384.0
    e_run = w_walk + w_restarts + w_pre_post

    mem_bytes = 64.0 * SLOT_BYTES + (2.0**43) * SLOT_BYTES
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
        "r_step_insns": r_step,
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
    assert P > 3 and R > 3
    toy = run_toy_gt_dp_rho(seed)
    assert toy["recovered"] == toy["n_trials"] and toy["recovered_within_tcap"] == toy["n_trials"]
    led = compute_ledger()
    print(json.dumps({"ok": True, "toy_experiment": toy, "ledger": led}, indent=2))


if __name__ == "__main__":
    main()
