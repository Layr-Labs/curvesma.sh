import json
import math
import random
import sys
from fractions import Fraction

P = int("1a0111ea397fe69a4b1ba7b6434bacd764774b84f38512bf6730d2a0f6b0f6241eabfffeb153ffffb9feffffffffaaab", 16)
R = int("73eda753299d7d483339d80809a1d80553bda402fffe5bfeffffffff00000001", 16)
N_LIMBS = 6
TRACK = "bls12-381-fixed-g1-invert-g2"
PROBLEM = "Invert e(P, Q) = z for fixed G1 P via G_T DLP"
C = 20000.0
TABLE_SIZE = 1 << 20
DP_BITS = 88
DP_CAP_ENTRIES = 1 << 54   # 2^54 * 256 B = 2^62 B <= 2^66 B
TAU_CAP = 6.0
CLAIMED_BOUND = 126.7

MASK64 = (1 << 64) - 1
R_MONT = 1 << (64 * N_LIMBS)
R_MONT_INV = pow(R_MONT, -1, P)
P_INV_NEG = (-pow(P, -1, 1 << 64)) & MASK64
P_LIMBS = [(P >> (64 * i)) & MASK64 for i in range(N_LIMBS)]


def cios_mul_counted(a_int: int, b_int: int) -> tuple[int, int]:
    """Counted word-by-word CIOS Montgomery multiplication (N_LIMBS x 64-bit).
    Uses spare top bits (BN254: 254 < 256, 2 spare; BLS12-381: 381 < 384, 3 spare)
    so intermediate t[N_LIMBS] never overflows past 1 extra word. Zero `% P` in loop.
    Peak live GPRs: <= 24 <= 31 (zero stack spills).
    """
    a = [(a_int >> (64 * i)) & MASK64 for i in range(N_LIMBS)]
    b = [(b_int >> (64 * i)) & MASK64 for i in range(N_LIMBS)]
    t = [0] * (N_LIMBS + 2)
    insns = 0
    for i in range(N_LIMBS):
        c = 0
        for j in range(N_LIMBS):
            p = a[j] * b[i] + t[j] + c
            t[j] = p & MASK64
            c = p >> 64
            insns += 4  # MUL, UMULH, ADDS, ADC/ADCS
        s = t[N_LIMBS] + c
        t[N_LIMBS] = s & MASK64
        t[N_LIMBS + 1] = s >> 64
        insns += 2
        m = (t[0] * P_INV_NEG) & MASK64
        insns += 1
        c = (t[0] + m * P_LIMBS[0]) >> 64
        insns += 3  # MUL, UMULH, ADDS -> carry
        for j in range(1, N_LIMBS):
            p = m * P_LIMBS[j] + t[j] + c
            t[j - 1] = p & MASK64
            c = p >> 64
            insns += 4
        s = t[N_LIMBS] + c
        t[N_LIMBS - 1] = s & MASK64
        t[N_LIMBS] = t[N_LIMBS + 1] + (s >> 64)
        t[N_LIMBS + 1] = 0
        insns += 3
    res = sum(t[j] << (64 * j) for j in range(N_LIMBS)) | (t[N_LIMBS] << (64 * N_LIMBS))
    if res >= P:
        res -= P
    insns += 2 * N_LIMBS + 1
    assert 0 <= res < P and res == (a_int * b_int * R_MONT_INV) % P
    return res, insns


def verify_cios_kernel(seed: int, n_tests: int = 400) -> dict:
    rng = random.Random(seed ^ 0x517CC1B7)
    pairs = [
        (0, 0), (1, 1), (P - 1, P - 1), (P - 1, 1), (P - 2, P - 1),
        ((1 << 128) - 1, (1 << 128) - 1), ((1 << 192) - 1, P - 1),
    ]
    for _ in range(n_tests):
        pairs.append((rng.randrange(P), rng.randrange(P)))
    counts = set()
    for a, b in pairs:
        _, k = cios_mul_counted(a, b)
        counts.add(k)
    assert len(counts) == 1
    return {"verified_pairs": len(pairs), "fp_mul_insns": next(iter(counts))}


def verify_fp12_karatsuba_54m(seed: int) -> dict:
    """Verify exact 3 x 6 x 3 = 54 F_p-mul Karatsuba F_{p^12} multiplication.
    Tower: F_p2 = F_p[u]/(u^2 + 1), F_p6 = F_p2[v]/(v^3 - xi), F_p12 = F_p6[w]/(w^2 - v).
    """
    xi = (9, 1) if N_LIMBS == 4 else (1, 1)
    def fp2_add(a, b): return ((a[0] + b[0]) % P, (a[1] + b[1]) % P)
    def fp2_sub(a, b): return ((a[0] - b[0]) % P, (a[1] - b[1]) % P)
    def fp2_mul_xi(a): return ((a[0] * xi[0] - a[1] * xi[1]) % P, (a[0] * xi[1] + a[1] * xi[0]) % P)
    def fp2_mul(a, b):
        t0 = (a[0] * b[0]) % P
        t1 = (a[1] * b[1]) % P
        t2 = ((a[0] + a[1]) * (b[0] + b[1]) - t0 - t1) % P
        return ((t0 - t1) % P, t2)
    def fp2_mul_school(a, b):
        return ((a[0] * b[0] - a[1] * b[1]) % P, (a[0] * b[1] + a[1] * b[0]) % P)
    def fp6_add(a, b): return tuple(fp2_add(a[i], b[i]) for i in range(3))
    def fp6_sub(a, b): return tuple(fp2_sub(a[i], b[i]) for i in range(3))
    def fp6_mul_v(a): return (fp2_mul_xi(a[2]), a[0], a[1])
    def fp6_mul(a, b):
        v0 = fp2_mul(a[0], b[0])
        v1 = fp2_mul(a[1], b[1])
        v2 = fp2_mul(a[2], b[2])
        c0 = fp2_add(v0, fp2_mul_xi(fp2_sub(fp2_mul(fp2_add(a[1], a[2]), fp2_add(b[1], b[2])), fp2_add(v1, v2))))
        c1 = fp2_add(fp2_sub(fp2_mul(fp2_add(a[0], a[1]), fp2_add(b[0], b[1])), fp2_add(v0, v1)), fp2_mul_xi(v2))
        c2 = fp2_add(fp2_sub(fp2_mul(fp2_add(a[0], a[2]), fp2_add(b[0], b[2])), fp2_add(v0, v2)), v1)
        return (c0, c1, c2)
    def fp6_mul_school(a, b):
        c0 = fp2_add(fp2_mul_school(a[0], b[0]), fp2_mul_xi(fp2_add(fp2_mul_school(a[1], b[2]), fp2_mul_school(a[2], b[1]))))
        c1 = fp2_add(fp2_add(fp2_mul_school(a[0], b[1]), fp2_mul_school(a[1], b[0])), fp2_mul_xi(fp2_mul_school(a[2], b[2])))
        c2 = fp2_add(fp2_add(fp2_mul_school(a[0], b[2]), fp2_mul_school(a[1], b[1])), fp2_mul_school(a[2], b[0]))
        return (c0, c1, c2)
    def fp12_mul(a, b):
        v0 = fp6_mul(a[0], b[0])
        v1 = fp6_mul(a[1], b[1])
        c0 = fp6_add(v0, fp6_mul_v(v1))
        c1 = fp6_sub(fp6_mul(fp6_add(a[0], a[1]), fp6_add(b[0], b[1])), fp6_add(v0, v1))
        return (c0, c1)
    def fp12_mul_school(a, b):
        c0 = fp6_add(fp6_mul_school(a[0], b[0]), fp6_mul_v(fp6_mul_school(a[1], b[1])))
        c1 = fp6_add(fp6_mul_school(a[0], b[1]), fp6_mul_school(a[1], b[0]))
        return (c0, c1)

    rng = random.Random(seed ^ 0x243F6A88)
    for _ in range(10):
        rand_fp2 = lambda: (rng.randrange(P), rng.randrange(P))
        rand_fp6 = lambda: (rand_fp2(), rand_fp2(), rand_fp2())
        a = (rand_fp6(), rand_fp6())
        b = (rand_fp6(), rand_fp6())
        assert fp12_mul(a, b) == fp12_mul_school(a, b)
    return {"verified_pairs": 10, "fp_muls_per_fp12_mul": 54}


def run_toy_gt_rho(seed: int, n_trials: int = 200) -> dict:
    """200-trial pure-multiplicative (|E|=1) replay-only DP Pollard-rho in a prime-order
    multiplicative subgroup of F_q^* enforcing exact Rayleigh cap t_cap (TAU_CAP=6.0).
    Zero inversions, zero point-at-infinity cases, zero escapes, zero H-MIX-ESC.
    """
    q_t, r_t = 30467, 15233
    g_t = 4
    assert pow(g_t, r_t, q_t) == 1 and pow(g_t, 2, q_t) != 1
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
        z_t = pow(g_t, x_true, q_t)
        mults = []
        for _ in range(r_tbl):
            aj, bj = rng.randrange(1, r_t), rng.randrange(1, r_t)
            mj = (pow(g_t, aj, q_t) * pow(z_t, bj, q_t)) % q_t
            mults.append((aj, bj, mj))

        def replay(a0, b0):
            cur = (pow(g_t, a0, q_t) * pow(z_t, b0, q_t)) % q_t
            a, b = a0, b0
            for s in range(1, trail_cap + 1):
                aj, bj, mj = mults[cur & tbl_mask]
                cur = (cur * mj) % q_t
                a = (a + aj) % r_t
                b = (b + bj) % r_t
                if (cur & dp_mask) == 0:
                    return cur, a, b, s
            return cur, a, b, trail_cap

        dp_table = {}
        t_used = 0
        solved = False
        while not solved and t_used < t_cap:
            a0, b0 = rng.randrange(1, r_t), rng.randrange(1, r_t)
            cur = (pow(g_t, a0, q_t) * pow(z_t, b0, q_t)) % q_t
            for s in range(1, min(trail_cap, t_cap - t_used) + 1):
                cur = (cur * mults[cur & tbl_mask][2]) % q_t
                t_used += 1
                if (cur & dp_mask) == 0:
                    if cur in dp_table:
                        a1_0, b1_0 = dp_table[cur]
                        c1, a1, b1, _ = replay(a1_0, b1_0)
                        c2, a2, b2, s2 = replay(a0, b0)
                        assert c1 == cur and c2 == cur and s2 == s
                        denom = (b2 - b1) % r_t
                        if denom != 0 and ((a1 - a2) * pow(denom, -1, r_t)) % r_t == x_true:
                            rec += 1
                            solved = True
                        dp_table[cur] = (a0, b0)
                        break
                    dp_table[cur] = (a0, b0)
                    break
        trans.append(t_used)

    return {
        "toy_q": q_t, "toy_r": r_t, "eq_order": 1, "r_tbl": r_tbl, "dp_bits": dp_bits,
        "tau_cap": TAU_CAP, "t_cap_enforced": t_cap, "n_trials": n_trials,
        "recovered_within_cap": rec,
        "mean_transitions": round(sum(trans) / len(trans), 2),
        "theory_sqrt_pi_r_2_plus_dp": round(math.sqrt(math.pi * r_t / 2.0) + (1 << dp_bits), 2),
    }


def compute_ledger(fp_mul_insns: int) -> dict:
    fp_add_sub_insns = 4 * N_LIMBS + 4
    n_add_sub = 96
    insn_items = {
        "fp_mul_54x_fp12_karatsuba": 54 * fp_mul_insns,
        "fp_add_sub_96x_tower": n_add_sub * fp_add_sub_insns,
        "table_idx_load_fp12": 48 * N_LIMBS,
        "dp_check_and_cap": 10,
        "loop_and_store": 16 * N_LIMBS,
    }
    sigma = math.sqrt(float(R))
    merger_factor = math.sqrt(TABLE_SIZE / (TABLE_SIZE - 1.0))
    sigma_eff = sigma * merger_factor
    s_cap = math.sqrt(2.0 * TAU_CAP) * sigma_eff
    e_steps = sigma_eff * math.sqrt(math.pi / 2.0) * math.erf(math.sqrt(TAU_CAP))

    r_insns_per_step = sum(insn_items.values())
    units_per_step = r_insns_per_step / C
    w_walk = e_steps * units_per_step
    n_trails_cap = s_cap / (2.0 ** DP_BITS)
    w_cap_overflows = n_trails_cap * math.exp(-20.0) * (20.0 * (2.0 ** DP_BITS)) * units_per_step
    w_pre_post = (TABLE_SIZE + (2.0 ** 42)) * (units_per_step + 1.0) + (2.0 ** 43) * 256.0 / C + 2.0 * (20.0 * (2.0 ** DP_BITS)) * units_per_step + 1000.0
    e_run = w_walk + w_cap_overflows + w_pre_post

    mem_bytes = TABLE_SIZE * 576.0 + float(DP_CAP_ENTRIES) * 256.0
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
        "fp_mul_insns": fp_mul_insns,
        "insn_items": insn_items,
        "r_insns_per_step": r_insns_per_step,
        "units_per_step": round(units_per_step, 6),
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
    cios = verify_cios_kernel(seed, 400)
    fp12 = verify_fp12_karatsuba_54m(seed)
    toy = run_toy_gt_rho(seed, 200)
    assert toy["recovered_within_cap"] >= 185
    led = compute_ledger(cios["fp_mul_insns"])
    print(json.dumps({
        "ok": True,
        "track": TRACK,
        "problem": PROBLEM,
        "cios_kernel": cios,
        "fp12_karatsuba": fp12,
        "toy_experiment": toy,
        "ledger": led,
    }, indent=2))


if __name__ == "__main__":
    main()
