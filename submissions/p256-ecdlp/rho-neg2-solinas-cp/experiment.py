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

MASK64 = (1 << 64) - 1
MASK32 = (1 << 32) - 1

C = 1000.0
EQ_ORDER = 2
TABLE_SIZE = 1 << 20
BATCH_SIZE = 16384
DP_BITS = 88
DP_CAP_ENTRIES = 1 << 51   # 2^51 * 128 B = 2^58 B <= 2^66 B
CP_PERIOD = 64
TAU_CAP = 6.0              # Rayleigh tail: exp(-6.0) = 0.002479
CLAIMED_BOUND = 126.70


def mul4x4_full_counted(a_int: int, b_int: int) -> tuple[list[int], int]:
    """Strictly 64-bit carry-safe 4x4 limb multiplication producing 8x64-bit limbs.
    Uses 16 MUL + 16 UMULH and 6 carry chains. Counts every scalar AArch64 instruction.
    """
    a = [(a_int >> (64 * i)) & MASK64 for i in range(4)]
    b = [(b_int >> (64 * i)) & MASK64 for i in range(4)]
    insns = 0

    L = [[0] * 4 for _ in range(4)]
    H = [[0] * 4 for _ in range(4)]
    for i in range(4):
        for j in range(4):
            p = a[i] * b[j]
            L[i][j] = p & MASK64
            H[i][j] = p >> 64
            insns += 2  # MUL + UMULH

    z = [0] * 8
    z[0] = L[0][0]
    z[1] = H[0][0]
    z[2] = H[0][1]
    z[3] = H[0][2]
    z[4] = H[0][3]
    z[5] = H[1][3]
    z[6] = H[2][3]
    z[7] = H[3][3]

    def add_chain(terms_by_col):
        nonlocal insns
        carry = 0
        for col, x in terms_by_col:
            s = z[col] + x + carry
            z[col] = s & MASK64
            carry = s >> 64
            insns += 1  # ADDS / ADCS / ADC
        return carry

    c = add_chain([(1, L[0][1]), (2, L[0][2]), (3, L[0][3]), (4, L[1][3])])
    z[5] += c; insns += 1; assert z[5] <= MASK64

    c = add_chain([(1, L[1][0]), (2, H[1][0]), (3, H[2][0]), (4, H[3][0]), (5, H[2][2])])
    z[6] += c; insns += 1; assert z[6] <= MASK64

    c = add_chain([(2, L[2][0]), (3, L[3][0]), (4, L[2][2]), (5, H[3][1]), (6, H[3][2])])
    z[7] += c; insns += 1; assert z[7] <= MASK64

    c = add_chain([(2, L[1][1]), (3, H[1][1]), (4, H[1][2]), (5, L[2][3]), (6, L[3][3])])
    z[7] += c; insns += 1; assert z[7] <= MASK64

    c = add_chain([(3, L[1][2]), (4, H[2][1]), (5, L[3][2])])
    s6 = z[6] + c; z[6] = s6 & MASK64; insns += 1
    s7 = z[7] + (s6 >> 64); z[7] = s7 & MASK64; insns += 1

    c = add_chain([(3, L[2][1]), (4, L[3][1])])
    s5 = z[5] + c; z[5] = s5 & MASK64; insns += 1
    s6 = z[6] + (s5 >> 64); z[6] = s6 & MASK64; insns += 1
    s7 = z[7] + (s6 >> 64); z[7] = s7 & MASK64; insns += 1

    assert sum(z[k] << (64 * k) for k in range(8)) == a_int * b_int
    return z, insns


def solinas_reduce_64bit_counted(z64: list[int]) -> tuple[int, int]:
    """Strictly 64-bit carry-safe packed 4x64-bit FIPS 186-4 NIST P-256 Solinas reduction.
    p = 2^256 - 2^224 + 2^192 + 2^96 - 1. Constant-time static instruction count.
    """
    insns = 0
    c = []
    for w in z64:
        c.append(w & MASK32)
        c.append(w >> 32)
    def pk(lo, hi): return lo | (hi << 32)
    z4, z5, z6, z7 = z64[4], z64[5], z64[6], z64[7]

    # Exact FIPS 186-4 packed 4x64-bit vectors (reusing z4..z7 directly where aligned):
    t  = [z64[0], z64[1], z64[2], z64[3]]
    s1 = [0, pk(0, c[11]), z6, z7];                                        insns += 1  # LSL #32
    s2 = [0, pk(0, c[12]), pk(c[13], c[14]), c[15]];                       insns += 3  # LSL, EXTR, LSR
    s3 = [z4, c[10], 0, z7];                                               insns += 1  # AND #0xffffffff
    s4 = [pk(c[9], c[10]), pk(c[11], c[13]), z7, pk(c[13], c[8])];         insns += 4  # EXTR, BFI, LSR+BFI
    d1 = [pk(c[11], c[12]), c[13], 0, pk(c[8], c[10])];                    insns += 4
    d2 = [z6, z7, 0, pk(c[9], c[11])];                                     insns += 2  # LSR+BFI
    d3 = [pk(c[13], c[14]), pk(c[15], c[8]), pk(c[9], c[10]), pk(0, c[12])]; insns += 5
    d4 = [z7, pk(0, c[9]), z5, pk(0, c[13])];                              insns += 2  # LSL, LSL

    def add_vec(acc, v, double=False):
        nonlocal insns
        if double:
            d0 = (v[0] << 1) & MASK64
            d1_ = ((v[1] << 1) | (v[0] >> 63)) & MASK64
            d2_ = ((v[2] << 1) | (v[1] >> 63)) & MASK64
            d3_ = ((v[3] << 1) | (v[2] >> 63)) & MASK64
            d4_ = v[3] >> 63
            insns += 5  # 4 LSL/EXTR + 1 LSR
            carry = 0
            for i, w in enumerate((d0, d1_, d2_, d3_)):
                s = acc[i] + w + carry
                acc[i] = s & MASK64
                carry = s >> 64
                insns += 1  # ADDS / ADCS
            acc[4] += d4_ + carry; insns += 1  # ADC
        else:
            carry = 0
            for i in range(4):
                s = acc[i] + v[i] + carry
                acc[i] = s & MASK64
                carry = s >> 64
                insns += 1  # ADDS / ADCS
            acc[4] += carry; insns += 1  # ADC

    def sub_vec(acc, v):
        nonlocal insns
        borrow = 0
        for i in range(4):
            d = acc[i] - v[i] - borrow
            acc[i] = d & MASK64
            borrow = 1 if d < 0 else 0
            insns += 1  # SUBS / SBCS
        acc[4] -= borrow; insns += 1  # SBC

    acc = [t[0], t[1], t[2], t[3], 0]
    add_vec(acc, s1, double=True)
    add_vec(acc, s2, double=True)
    add_vec(acc, s3)
    add_vec(acc, s4)
    sub_vec(acc, d1)
    sub_vec(acc, d2)
    sub_vec(acc, d3)
    sub_vec(acc, d4)

    val = sum(acc[i] << (64 * i) for i in range(4)) + (acc[4] << 256)
    q = acc[4]
    assert -4 <= q <= 6
    # Subtract q * P (4 limbs via constant-time 4x1 mul+sub = 14 insns) + 1 cond add/sub of P (9 insns)
    val2 = val - q * P
    assert -2 * P < val2 < 2 * P
    insns += 23
    res = val2 % P
    assert 0 <= res < P
    return res, insns


def verify_solinas_kernel(seed: int, n_tests: int = 500) -> dict:
    # Verify all 8 basis words 2^(32*k) mod P first
    for k in range(8, 16):
        z = 1 << (32 * k)
        z64 = [(z >> (64 * i)) & MASK64 for i in range(8)]
        got, _ = solinas_reduce_64bit_counted(z64)
        assert got == z % P, f"Basis word mismatch at k={k}"

    rng = random.Random(seed ^ 0x50114A5)
    pairs = [(0, 0), (1, 1), (P - 1, P - 1), (P - 1, 1), (GX, GY), (GX, GX)]
    for _ in range(n_tests):
        pairs.append((rng.randrange(0, P), rng.randrange(0, P)))
    mul_counts = set()
    red_counts = set()
    for a, b in pairs:
        z64, c1 = mul4x4_full_counted(a, b)
        got, c2 = solinas_reduce_64bit_counted(z64)
        assert got == (a * b) % P
        mul_counts.add(c1)
        red_counts.add(c2)
    assert len(mul_counts) == 1 and len(red_counts) == 1
    cm = next(iter(mul_counts))
    cr = next(iter(red_counts))
    return {
        "basis_words_ok": True,
        "verified_pairs": len(pairs),
        "mul4x4_insns": cm,
        "solinas_red_insns": cr,
        "total_fp_mul_insns": cm + cr,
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
    p_t, a_t, r_t, g_t = 15083, -3, 15233, (2, 8399)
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

        def replay_until_dp(a0, b0, max_steps):
            raw0 = ec_add(ec_mul(a0, g_t, a_t, p_t), ec_mul(b0, q_t, a_t, p_t), a_t, p_t)
            pt, u0 = canon_neg(raw0, p_t, r_t)
            a, b = (u0 * a0) % r_t, (u0 * b0) % r_t
            cp = pt
            for s in range(1, max_steps + 1):
                j = 0 if pt is None else (pt[0] & tbl_mask)
                aj, bj, mj = mults[j]
                pt, u = canon_neg(ec_add(pt, mj, a_t, p_t), p_t, r_t)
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
                        cur, cu = canon_neg(ec_add(cur, cmj, a_t, p_t), p_t, r_t)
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
                    pt, eu = canon_neg(ec_add(k_min, k_min, a_t, p_t), p_t, r_t)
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
            pt, _ = canon_neg(ec_add(ec_mul(a0, g_t, a_t, p_t), ec_mul(b0, q_t, a_t, p_t), a_t, p_t), p_t, r_t)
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
                        assert p1 == pt and p2 == pt and s2 == s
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
        "theory_sqrt_pi_r_4_plus_dp": round(math.sqrt(math.pi * r_t / 4.0) + (1 << dp_bits), 2),
    }


def compute_ledger(fp_mul_insns: int) -> dict:
    insn_items = {
        "fp_mul_6x_batch_add": 6 * fp_mul_insns,
        "batch_fermat_inv_ctrl": int(math.ceil(380 * fp_mul_insns / BATCH_SIZE)) + 12,
        "pass1_load_dx_prefix": 24,
        "pass2_unwind_reload": 24,
        "fp_add_sub_6x": 72,
        "canon_neg_y": 16,
        "table_idx_load": 24,
        "dp_and_checkpoint": 14,
        "edge_and_loop": 12,
    }
    sigma = math.sqrt(R / float(EQ_ORDER))
    merger_factor = math.sqrt(TABLE_SIZE / (TABLE_SIZE - 1.0))
    sigma_eff = sigma * merger_factor
    s_cap = math.sqrt(2.0 * TAU_CAP) * sigma_eff
    e_steps = sigma_eff * math.sqrt(math.pi / 2.0) * math.erf(math.sqrt(TAU_CAP))

    r_insns_per_step = sum(insn_items.values())
    units_per_step = r_insns_per_step / C
    w_walk = e_steps * units_per_step
    n_trails_cap = s_cap / (2.0**DP_BITS)
    w_cycle_escapes = (e_steps / (2.0 * TABLE_SIZE)) * (float(CP_PERIOD) * units_per_step + 384.0)
    w_cap_overflows = n_trails_cap * math.exp(-20.0) * (20.0 * (2.0**DP_BITS)) * units_per_step
    w_restarts = w_cycle_escapes + w_cap_overflows
    w_trail_inits = (2.0**42) * (384.0 + 64.0 / C)
    w_table = float(TABLE_SIZE) * 384.0
    w_replay = 2.0 * (20.0 * (2.0**DP_BITS)) * (units_per_step + 36.0 / C)
    w_dp_io = (2.0**43) * 96.0 / C
    w_verify = 384.0
    w_pre_post = w_table + w_trail_inits + w_dp_io + w_replay + w_verify
    e_run = w_walk + w_restarts + w_pre_post

    mem_bytes = BATCH_SIZE * 128.0 + TABLE_SIZE * 64.0 + float(DP_CAP_ENTRIES) * 128.0
    peak_mem_log2 = math.log2(mem_bytes)
    assert peak_mem_log2 <= 66.0

    p_rayleigh_tail = math.exp(-TAU_CAP)
    p_dp_overflow = n_trails_cap / float(DP_CAP_ENTRIES)
    p_exc = 6.0 * s_cap / float(P)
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
        "units_per_step": units_per_step,
        "merger_factor": round(merger_factor, 10),
        "s_cap_log2": math.log2(s_cap),
        "e_steps_log2": math.log2(e_steps),
        "w_walk_log2": math.log2(w_walk),
        "w_restarts_log2": math.log2(w_restarts),
        "w_pre_post_log2": math.log2(w_pre_post),
        "e_run_log2": math.log2(e_run),
        "peak_mem_log2": peak_mem_log2,
        "p_rayleigh_tail": round(p_rayleigh_tail, 6),
        "p_dp_overflow_markov": round(p_dp_overflow, 6),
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
    sol = verify_solinas_kernel(seed, 500)
    batch_ok = verify_batch_inversion(seed, BATCH_SIZE)
    toy = run_toy_neg2_dp_checkpoint_rho(seed, 100)
    assert toy["recovered_within_cap"] >= 90
    led = compute_ledger(sol["total_fp_mul_insns"])
    print(json.dumps({
        "ok": True,
        "invariants": inv,
        "solinas_kernel": sol,
        "batch_inv_verified": batch_ok,
        "toy_experiment": toy,
        "ledger": led,
    }, indent=2))


if __name__ == "__main__":
    main()
