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
FP12_MUL_INSNS = 20000
FP12_MUL_UNITS = FP12_MUL_INSNS / C
SLOT_BYTES = 768
LDP_WORDS = 36
CLAIMED_BOUND = 127.25



def fp12_mul(a: list[int], b: list[int]) -> list[int]:
    t = [0] * 23
    for i in range(12):
        ai = a[i]
        if ai:
            for j in range(12):
                t[i + j] += ai * b[j]
    c6, c0 = (18, 82) if P.bit_length() <= 256 else (2, 2)
    for k in range(22, 11, -1):
        tk = t[k] % P
        if tk:
            t[k - 6] += c6 * tk
            t[k - 12] -= c0 * tk
    return [t[i] % P for i in range(12)]


def fp12_pow(a: list[int], e: int) -> list[int]:
    res = [1] + [0] * 11
    cur = a[:]
    while e > 0:
        if e & 1:
            res = fp12_mul(res, cur)
        cur = fp12_mul(cur, cur)
        e >>= 1
    return res


def test_prod_gt_walk(seed: int, n_steps: int = 512) -> dict:
    # Construct real production G_T elements in F_p12 and run the 64-multiplier Teske walk
    g_gt = [2643223616049279080105164515629412907830496233134022091885564290421604702262867094535484771644769166883707778813194, 2796015490197113183344953829522869738765737505065628084190053576390264697662294729630133113160864633498909589833833, 3857525275620011877374260392527226221068092357610931324057845315061599759035842696395399905500246843025540966544088, 308871322356264241491346504667673311515351553919649225095200073090884876585692767591835121271765452196142911754229, 1355379645506981934650160861960059772508344306958303731714666973056545837486937319954969656710507597699800224539154, 1858497773590477159311431131993628844636363622270959267715564360999743663560953461672995988364864642066674759334806, 934533939629526369565472637763108746457636905525987601362461614382173034367546216569711936524129203396038218701076, 3628652253408004977206730075789685146382229666704313050137005393854467992227641029419297758744780025528889393091647, 2110686676513385357355569881759570255367110892534229883910083697631097543512010131373550441025725239629683959851626, 3320830246231369841947725069450359343136741429988385148901909747000506146372699240436498430033206128657060388491352, 287661054655963523577643953345676092367936981790535058116838861039922745527286993830066996692627983840101421939246, 718993280396972092764959173406601841351051659934921623533299048675316331967105975533004005983204623163405843093197]
    assert g_gt != [1] + [0] * 11 and fp12_pow(g_gt, R) == [1] + [0] * 11
    rng = random.Random(seed ^ 0xA5A5A5A5)
    # Build 64 real G_T multipliers g^a_j (fast small powers for walk test)
    mults = [fp12_pow(g_gt, rng.randrange(1, R)) for _ in range(64)]
    r_mont = (1 << (64 * ((P.bit_length() + 63) // 64))) % P
    cur = fp12_pow(g_gt, rng.randrange(1, R))
    buckets = [0] * 64
    dp2 = dp4 = dp6 = 0
    for _ in range(n_steps):
        r0 = (cur[0] * r_mont) % P
        j = r0 & 63
        buckets[j] += 1
        if (r0 & 3) == 0:
            dp2 += 1
        if (r0 & 15) == 0:
            dp4 += 1
        if (r0 & 63) == 0:
            dp6 += 1
        cur = fp12_mul(cur, mults[j])
    chi2 = sum(((c - n_steps / 64.0) ** 2) / (n_steps / 64.0) for c in buckets)
    return {
        "gt_subgroup_verified": True,
        "n_gt_walk_steps": n_steps,
        "buckets_nonempty": sum(1 for c in buckets if c > 0),
        "chi2_64": round(chi2, 2),
        "dp2_freq": dp2 / n_steps,
        "dp4_freq": dp4 / n_steps,
        "dp6_freq": dp6 / n_steps,
    }


def run_toy_gt_dp_rho(seed: int, n_trials: int = 100) -> dict:
    # Safe-prime subgroup of order r_t = 15101 mod p_t = 30203, generator g_t = 3
    p_t, r_t, g_t = 30203, 15101, 3
    assert pow(g_t, r_t, p_t) == 1 and g_t != 1
    dp_bits = 2
    dp_mask = (1 << dp_bits) - 1
    trail_cap = 20 * (1 << dp_bits)
    t_cap = int(math.ceil(1.008 * math.sqrt(r_t)))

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
        "t_cap_1_008sqrt_r": t_cap,
        "n_trials": n_trials,
        "recovered": recovered,
        "recovered_within_tcap": recovered_within_tcap,
        "mean_transitions": sum(transitions_list) / len(transitions_list),
        "theory_sqrt_pi_r_2_plus_dp": math.sqrt(math.pi * r_t / 2.0) + (1 << dp_bits),
    }


def compute_ledger() -> dict:
    # Gate-free truncated Teske 64-offset walk with finite-partition (63/64) collision coefficient:
    # Stop at T_cap = 1.008 * sqrt(R).
    # P(T <= T_cap) = 1 - exp(-(63/64) * 1.008^2 / 2) = 0.393506
    # E[min(T, T_cap)] = int_0^{1.008} exp(-(63/64) * u^2 / 2) du * sqrt(R) = 0.8632 * sqrt(R)
    c_teske = 63.0 / 64.0
    u_cap = 1.008
    n_quad = 2000
    h_q = u_cap / n_quad
    c_int = sum((0.5 if i in (0, n_quad) else 1.0) * math.exp(-0.5 * c_teske * ((i * h_q) ** 2)) for i in range(n_quad + 1)) * h_q
    e_steps = c_int * math.sqrt(float(R))
    r_step = 12 + LDP_WORDS + 4 + 36 + 8 + LDP_WORDS + 8
    units_per_step = FP12_MUL_UNITS + (r_step / C)
    w_walk = e_steps * units_per_step
    w_restarts = (2.0**12) * (20.0 * (2.0**88)) * units_per_step
    w_trail_inits = (2.0**40) * (384.0 * FP12_MUL_UNITS + 64.0 / C)
    w_dp_io = (2.0**42) * ((SLOT_BYTES / 8.0) + 32.0) / C
    w_verify = (384.0 + 256.0) * FP12_MUL_UNITS
    w_pre_post = PAIRING_COST + 64.0 * 384.0 * FP12_MUL_UNITS + w_trail_inits + w_dp_io + w_verify
    e_run = w_walk + w_restarts + w_pre_post

    mem_bytes = 64.0 * SLOT_BYTES + (2.0**43) * SLOT_BYTES
    peak_mem_log2 = math.log2(mem_bytes)
    assert peak_mem_log2 <= 66.0

    p_coll = 1.0 - math.exp(-0.5 * c_teske * (u_cap ** 2))
    lo_run = p_coll - 1e-4  # subtract DP/degenerate/restart allowance
    assert lo_run >= 0.3909 > 0.39
    k_gate = 1 << 64
    p_gate = Fraction(1, 1)
    e_total = e_run
    score_log2 = math.log2(e_total)
    assert score_log2 <= CLAIMED_BOUND, f"{score_log2:.4f} > {CLAIMED_BOUND}"
    return {
        "e_steps_log2": math.log2(e_steps),
        "fp12_mul_insns": FP12_MUL_INSNS,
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
    prod_bits = test_prod_gt_walk(seed)
    toy = run_toy_gt_dp_rho(seed)
    assert toy["recovered"] == toy["n_trials"] and toy["recovered_within_tcap"] >= int(0.25 * toy["n_trials"])
    led = compute_ledger()
    print(json.dumps({"ok": True, "prod_low_bits": prod_bits, "toy_experiment": toy, "ledger": led}, indent=2))


if __name__ == "__main__":
    main()
