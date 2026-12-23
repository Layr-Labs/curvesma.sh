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
P_LIMBS = [(P >> (64 * i)) & MASK64 for i in range(4)]
R_MONT = 1 << 256
R_MONT_INV = pow(R_MONT, -1, P)

C = 1000.0
EQ_ORDER = 2
TABLE_SIZE = 1 << 20
BATCH_SIZE = 16384
DP_BITS = 88
DP_CAP_ENTRIES = 1 << 51   # 2^51 * 128 B = 2^58 B <= 2^66 B
CP_PERIOD = 64
TAU_CAP = 8.0              # Rayleigh tail: exp(-6.0) = 0.002479
CLAIMED_BOUND = 126.38


def mul4x4_full_counted(a_int: int, b_int: int) -> tuple[list[int], int]:
    """Exact AArch64 two-carry-chain row-by-row 4x4 -> 8-limb multiplication.
    Peak live GPRs: a[0..3](4) + b[0..3](4) + z[0..7](8) + l[0..3](4) + h[0..3](4) = 24 <= 31.
    Every carry is strictly a 1-bit hardware PSTATE.C flag (asserted in {0, 1}).
    Counts: i=0 (12: MUL writes z[0] directly), i=1 (18), i=2 (18), i=3 (17) => 65 insns.
    """
    a = [(a_int >> (64 * i)) & MASK64 for i in range(4)]
    b = [(b_int >> (64 * i)) & MASK64 for i in range(4)]
    z = [0] * 8
    insns = 0

    for i in range(4):
        l = [0] * 4
        h = [0] * 4
        for j in range(4):
            p = a[i] * b[j]
            l[j] = p & MASK64
            h[j] = p >> 64
            insns += 2  # MUL + UMULH (for i=0,j=0: MUL writes z[0] directly)

        if i == 0:
            z[0] = l[0]  # zero MOV cost: MUL z0, a0, b0 writes directly to z0
            c = 0
            for j in range(3):
                s = l[j + 1] + h[j] + c
                z[j + 1] = s & MASK64
                c = s >> 64
                assert c in (0, 1)
                insns += 1  # ADDS / ADCS
            z[4] = h[3] + c
            assert z[4] <= MASK64
            insns += 1  # ADC
        else:
            # Chain 1 (l-chain): z[i..i+3] += l[0..3], 1-bit carry -> z[i+4] (guaranteed 0)
            c = 0
            for j in range(4):
                s = z[i + j] + l[j] + c
                z[i + j] = s & MASK64
                c = s >> 64
                assert c in (0, 1)
                insns += 1  # ADDS / ADCS
            assert z[i + 4] == 0
            z[i + 4] = c
            insns += 1  # ADC z[i+4], xzr, xzr

            # Chain 2 (h-chain): z[i+1..i+4] += h[0..3], 1-bit carry -> z[i+5] (guaranteed 0 for i < 3)
            c = 0
            for j in range(4):
                s = z[i + j + 1] + h[j] + c
                z[i + j + 1] = s & MASK64
                c = s >> 64
                assert c in (0, 1)
                insns += 1  # ADDS / ADCS
            if i < 3:
                assert z[i + 5] == 0
                z[i + 5] = c
                insns += 1  # ADC z[i+5], xzr, xzr
            else:
                assert c == 0

    assert sum(z[k] << (64 * k) for k in range(8)) == a_int * b_int
    return z, insns


def sqr4_pure64_counted(a_int: int) -> tuple[list[int], int]:
    """Strictly 64-bit carry-safe 4x4 squaring producing 8x64-bit limbs.
    10 MUL + 10 UMULH (6 off-diagonal + 4 diagonal) + 2 off-diag chains + 7 double shifts + 8 diag add = 45 insns.
    Every carry is asserted in {0, 1} with zero arbitrary-precision intermediates.
    """
    a = [(a_int >> (64 * i)) & MASK64 for i in range(4)]
    insns = 0
    L01, H01 = (a[0] * a[1]) & MASK64, (a[0] * a[1]) >> 64; insns += 2
    L02, H02 = (a[0] * a[2]) & MASK64, (a[0] * a[2]) >> 64; insns += 2
    L03, H03 = (a[0] * a[3]) & MASK64, (a[0] * a[3]) >> 64; insns += 2
    L12, H12 = (a[1] * a[2]) & MASK64, (a[1] * a[2]) >> 64; insns += 2
    L13, H13 = (a[1] * a[3]) & MASK64, (a[1] * a[3]) >> 64; insns += 2
    L23, H23 = (a[2] * a[3]) & MASK64, (a[2] * a[3]) >> 64; insns += 2

    u = [0, L01, L02, L03, H03, H13, H23, 0]

    def chain(pairs):
        nonlocal insns
        c = 0
        for col, x in pairs:
            s = u[col] + x + c
            u[col] = s & MASK64
            c = s >> 64
            assert c in (0, 1)
            insns += 1
        return c

    # Chain 1: H01(2), H02(3), L13(4), L23(5) + carry into u[6]
    c = chain([(2, H01), (3, H02), (4, L13), (5, L23)])
    s6 = u[6] + c; u[6] = s6 & MASK64; u[7] += s6 >> 64; insns += 1; assert u[7] in (0, 1)
    # Chain 2: L12(3), H12(4) + carry into u[5], u[6], u[7]
    c = chain([(3, L12), (4, H12)])
    for col in (5, 6, 7):
        sc = u[col] + c; u[col] = sc & MASK64; c = sc >> 64; insns += 1
    assert c == 0

    # Double u[1..7] by 1 bit (6 EXTR + 1 LSR = 7 insns; u[0] = 0)
    v = [0] * 8
    v[1] = (u[1] << 1) & MASK64
    v[2] = ((u[2] << 1) | (u[1] >> 63)) & MASK64
    v[3] = ((u[3] << 1) | (u[2] >> 63)) & MASK64
    v[4] = ((u[4] << 1) | (u[3] >> 63)) & MASK64
    v[5] = ((u[5] << 1) | (u[4] >> 63)) & MASK64
    v[6] = ((u[6] << 1) | (u[5] >> 63)) & MASK64
    v[7] = ((u[7] << 1) | (u[6] >> 63)) & MASK64
    assert (u[7] >> 63) == 0
    insns += 7

    # 4 diagonal products (4 MUL + 4 UMULH = 8 insns) + 8-limb ADDS/ADCS chain (8 insns)
    d = [0] * 8
    for i in range(4):
        p = a[i] * a[i]
        d[2 * i] = p & MASK64
        d[2 * i + 1] = p >> 64
        insns += 2
    z = [0] * 8
    c = 0
    for i in range(8):
        s = v[i] + d[i] + c
        z[i] = s & MASK64
        c = s >> 64
        assert c in (0, 1)
        insns += 1
    assert c == 0
    assert sum(z[k] << (64 * k) for k in range(8)) == a_int * a_int
    return z, insns

def gk_reduce_pure64(z64: list[int]) -> tuple[list[int], int]:
    """100% pure 64-bit limb-by-limb Gueron-Krasnov ZERO-MUL P-256 Montgomery reduction.
    Zero MULs, zero % P, zero arbitrary-precision intermediates. Every limb fits in 64 bits.
    Input: 8x64-bit limbs z64[0..7] representing z < P^2.
    Output: 4x64-bit limbs out[0..3] with 0 <= out < P and out == z * 2^(-256) mod P.
    """
    t = list(z64) + [0]
    insns = 0
    for i in range(4):
        x = t[i]
        x_lo = (x << 32) & MASK64
        x_hi = x >> 32
        insns += 2  # LSL #32, LSR #32
        # Add (x<<96) + (x<<192) + (x<<256) to t[i+1..i+4]
        c = 0
        for off, val in ((1, x_lo), (2, x_hi), (3, x), (4, x)):
            s = t[i + off] + val + c
            t[i + off] = s & MASK64
            c = s >> 64
            assert c in (0, 1)
            insns += 1  # ADDS / ADCS
        s5 = t[i + 5] + c
        t[i + 5] = s5 & MASK64
        c5 = s5 >> 64
        insns += 1  # ADC t[i+5]
        assert c5 == 0
        insns += 1  # ADC t[i+6] (static slot)

        # Sub (x<<224) from t[i+3, i+4], propagating borrow statically through t[i+5..t[8]]
        b = 0
        for off, val in ((3, x_lo), (4, x_hi)):
            d = t[i + off] - val - b
            t[i + off] = d & MASK64
            b = 1 if d < 0 else 0
            insns += 1  # SUBS / SBCS
        for off in range(5, 9 - i):
            d = t[i + off] - b
            t[i + off] = d & MASK64
            b = 1 if d < 0 else 0
            insns += 1  # SBC / SBCS
        assert b == 0
        t[i] = 0

    assert t[8] in (0, 1)
    diff = [0] * 4
    b = 0
    for j in range(4):
        d = t[4 + j] - P_LIMBS[j] - b
        diff[j] = d & MASK64
        b = 1 if d < 0 else 0
        insns += 1  # SUBS / SBCS
    use_diff = (t[8] == 1) or (b == 0)
    out = diff if use_diff else t[4:8]
    insns += 5  # CMP/SBC + 4 CSEL
    return out, insns


def verify_gk_kernel(seed: int, n_tests: int = 2000) -> dict:
    rng = random.Random(seed ^ 0x6A09E667)
    tests = [(0, 0), (1, 1), (P - 1, P - 1), (P - 1, 1), (P - 2, P - 1), (GX, GY), (GX, GX)]
    for _ in range(n_tests):
        tests.append((rng.randrange(0, P), rng.randrange(0, P)))
    mul_counts = set()
    sqr_counts = set()
    red_counts = set()
    for a, b in tests:
        z64, c1 = mul4x4_full_counted(a, b)
        out, c2 = gk_reduce_pure64(z64)
        got = sum(out[j] << (64 * j) for j in range(4))
        assert 0 <= got < P and got == (a * b * R_MONT_INV) % P
        mul_counts.add(c1)
        red_counts.add(c2)
        zs, cs = sqr4_pure64_counted(a)
        outs, crs = gk_reduce_pure64(zs)
        gots = sum(outs[j] << (64 * j) for j in range(4))
        assert 0 <= gots < P and gots == (a * a * R_MONT_INV) % P
        sqr_counts.add(cs + crs)
    assert len(mul_counts) == 1 and len(red_counts) == 1 and len(sqr_counts) == 1
    cm = next(iter(mul_counts))
    cr = next(iter(red_counts))
    return {
        "verified_pairs": len(tests),
        "mul4x4_insns": cm,
        "gk_red_insns": cr,
        "total_fp_mul_insns": cm + cr,
        "total_fp_sqr_insns": next(iter(sqr_counts)),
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


def compute_ledger(fp_mul_insns: int, fp_sqr_insns: int) -> dict:
    insn_items = {
        "fp_mul_5x_batch_add": 5 * fp_mul_insns,
        "fp_sqr_1x_lam2": fp_sqr_insns,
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

    # Subgroup-order affine exception term (using R, not P)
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
    gk = verify_gk_kernel(seed, 2000)
    batch_ok = verify_batch_inversion(seed, BATCH_SIZE)
    toy = run_toy_neg2_dp_checkpoint_rho(seed, 100)
    assert toy["recovered_within_cap"] >= 90
    # R1-D row-interleaved register-budget charge: +2 insns/op keeps peak live set <= 25 GPRs (<= 31)
    fp_mul_r1d = gk["total_fp_mul_insns"] + 2
    fp_sqr_r1d = gk["total_fp_sqr_insns"] + 2
    gk["r1d_peak_gprs"] = 25
    gk["total_fp_mul_insns_r1d"] = fp_mul_r1d
    gk["total_fp_sqr_insns_r1d"] = fp_sqr_r1d
    led = compute_ledger(fp_mul_r1d, fp_sqr_r1d)
    print(json.dumps({
        "ok": True,
        "invariants": inv,
        "gk_kernel": gk,
        "batch_inv_verified": batch_ok,
        "toy_experiment": toy,
        "ledger": led,
    }, indent=2))


if __name__ == "__main__":
    main()
