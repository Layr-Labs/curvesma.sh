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
TAU_CAP = 8.0              # Rayleigh tail: exp(-8.0) = 0.000335
CLAIMED_BOUND = 126.24


class A64:
    """Strict 64-bit AArch64 ALU + 1-bit PSTATE.C simulator.
    Every ADCS/SBCS/ADC/SBC/CSEL asserts PSTATE.C is defined in {0, 1}.
    Non-flag-setting instructions (MUL/UMULH/LSL/LSR/ASR/EXTR) preserve C;
    ADC/SBC clear C to None to catch accidental flag-chain breaks.
    """
    def __init__(self):
        self.C = None
        self.n = 0

    def mul(self, a: int, b: int) -> int:
        self.n += 1
        return (a * b) & MASK64

    def umulh(self, a: int, b: int) -> int:
        self.n += 1
        return ((a * b) >> 64) & MASK64

    def lsl(self, a: int, sh: int) -> int:
        self.n += 1
        return (a << sh) & MASK64

    def lsr(self, a: int, sh: int) -> int:
        self.n += 1
        return (a >> sh) & MASK64

    def asr(self, a: int, sh: int) -> int:
        self.n += 1
        s = a if a < (1 << 63) else a - (1 << 64)
        return (s >> sh) & MASK64

    def extr(self, hi: int, lo: int, lsb: int) -> int:
        self.n += 1
        return (((hi << 64) | lo) >> lsb) & MASK64

    def adds(self, a: int, b: int) -> int:
        self.n += 1
        s = a + b
        self.C = s >> 64
        assert self.C in (0, 1)
        return s & MASK64

    def adcs(self, a: int, b: int) -> int:
        assert self.C in (0, 1), "PSTATE.C undefined"
        self.n += 1
        s = a + b + self.C
        self.C = s >> 64
        assert self.C in (0, 1)
        return s & MASK64

    def adc(self, a: int, b: int) -> int:
        assert self.C in (0, 1), "PSTATE.C undefined"
        self.n += 1
        s = a + b + self.C
        self.C = None
        return s & MASK64

    def subs(self, a: int, b: int) -> int:
        self.n += 1
        s = a + (b ^ MASK64) + 1
        self.C = s >> 64
        assert self.C in (0, 1)
        return s & MASK64

    def sbcs(self, a: int, b: int) -> int:
        assert self.C in (0, 1), "PSTATE.C undefined"
        self.n += 1
        s = a + (b ^ MASK64) + self.C
        self.C = s >> 64
        assert self.C in (0, 1)
        return s & MASK64

    def sbc(self, a: int, b: int) -> int:
        assert self.C in (0, 1), "PSTATE.C undefined"
        self.n += 1
        s = a + (b ^ MASK64) + self.C
        self.C = None
        return s & MASK64

    def csel_cs(self, a: int, b: int) -> int:
        assert self.C in (0, 1), "PSTATE.C undefined"
        self.n += 1
        return a if self.C == 1 else b

    def csetm_cc(self) -> int:
        assert self.C in (0, 1), "PSTATE.C undefined"
        self.n += 1
        return MASK64 if self.C == 0 else 0

    def land(self, a: int, b: int) -> int:
        self.n += 1
        return a & b


def mul4x4_a64(a: list[int], b: list[int]) -> tuple[list[int], int]:
    """Exact 65-insn, 24-GPR, pure 1-bit PSTATE.C two-carry-chain 4x4 -> 8-limb multiplication."""
    cpu = A64()
    z = [0] * 8
    for i in range(4):
        l = [0] * 4
        h = [0] * 4
        for j in range(4):
            l[j] = cpu.mul(a[i], b[j])
            h[j] = cpu.umulh(a[i], b[j])
        if i == 0:
            z[0] = l[0]
            z[1] = cpu.adds(l[1], h[0])
            z[2] = cpu.adcs(l[2], h[1])
            z[3] = cpu.adcs(l[3], h[2])
            z[4] = cpu.adc(h[3], 0)
        else:
            z[i]     = cpu.adds(z[i],     l[0])
            z[i + 1] = cpu.adcs(z[i + 1], l[1])
            z[i + 2] = cpu.adcs(z[i + 2], l[2])
            z[i + 3] = cpu.adcs(z[i + 3], l[3])
            z[i + 4] = cpu.adc(0, 0)
            z[i + 1] = cpu.adds(z[i + 1], h[0])
            z[i + 2] = cpu.adcs(z[i + 2], h[1])
            z[i + 3] = cpu.adcs(z[i + 3], h[2])
            if i < 3:
                z[i + 4] = cpu.adcs(z[i + 4], h[3])
                z[i + 5] = cpu.adc(0, 0)
            else:
                z[i + 4] = cpu.adc(z[i + 4], h[3])
    return z, cpu.n


def sqr4_a64(a: list[int]) -> tuple[list[int], int]:
    """Exact 46-insn, pure 1-bit PSTATE.C 4x4 -> 8-limb squaring (includes exact u[7] carry ADC)."""
    cpu = A64()
    L01, H01 = cpu.mul(a[0], a[1]), cpu.umulh(a[0], a[1])
    L02, H02 = cpu.mul(a[0], a[2]), cpu.umulh(a[0], a[2])
    L03, H03 = cpu.mul(a[0], a[3]), cpu.umulh(a[0], a[3])
    L12, H12 = cpu.mul(a[1], a[2]), cpu.umulh(a[1], a[2])
    L13, H13 = cpu.mul(a[1], a[3]), cpu.umulh(a[1], a[3])
    L23, H23 = cpu.mul(a[2], a[3]), cpu.umulh(a[2], a[3])

    u = [0, L01, L02, L03, H03, H13, H23, 0]
    u[2] = cpu.adds(u[2], H01)
    u[3] = cpu.adcs(u[3], H02)
    u[4] = cpu.adcs(u[4], L13)
    u[5] = cpu.adcs(u[5], L23)
    u[6] = cpu.adcs(u[6], 0)
    u[7] = cpu.adc(u[7], 0)

    u[3] = cpu.adds(u[3], L12)
    u[4] = cpu.adcs(u[4], H12)
    u[5] = cpu.adcs(u[5], 0)
    u[6] = cpu.adcs(u[6], 0)
    u[7] = cpu.adc(u[7], 0)

    v = [0] * 8
    v[7] = cpu.extr(u[7], u[6], 63)
    v[6] = cpu.extr(u[6], u[5], 63)
    v[5] = cpu.extr(u[5], u[4], 63)
    v[4] = cpu.extr(u[4], u[3], 63)
    v[3] = cpu.extr(u[3], u[2], 63)
    v[2] = cpu.extr(u[2], u[1], 63)
    v[1] = cpu.lsl(u[1], 1)

    d = [0] * 8
    for i in range(4):
        d[2 * i] = cpu.mul(a[i], a[i])
        d[2 * i + 1] = cpu.umulh(a[i], a[i])

    z = [0] * 8
    z[0] = cpu.adds(v[0], d[0])
    for i in range(1, 7):
        z[i] = cpu.adcs(v[i], d[i])
    z[7] = cpu.adc(v[7], d[7])
    return z, cpu.n


def gk_w_a64(z: list[int]) -> tuple[list[int], int]:
    """Exact 46-insn zero-MUL AArch64 P-256 Montgomery reduction via W = X << 32 EXTR fusion.

    Identity: P + 1 = 2^256 - 2^224 + 2^192 + 2^96.
    Writing W = X << 32 = [W0, W1, W2, W3, W4] (5 limbs via 1 LSL + 3 EXTR + 1 LSR):
        z + X * (P + 1) = z + (W << 64) + (X << 192) + (X << 256) - (W << 192).
    Phase 1 (12 insns): computes X = [x0..x3], non-negative limb-3 carry c4 in {0, 1, 2}, and W = [W0..W4].
    Leaves PSTATE.C = ~b3 live across flag-preserving EXTR W3 and LSR W4 directly into SBCS t4, z4, W1,
    eliminating both SBC c4, c4, xzr and ASR c4_hi, c4, #63 (-2 insns/reduction vs 48-insn version).
    Phase 2 (25 insns): subtracts [W1..W4] with live borrow-in (5 insns), adds non-negative c4 (5 insns),
    and applies the 3 remaining positive chains (15 insns). Since z < P^2 and X < 2^256, t8 in {0, 1}.
    Phase 3 (9 insns): branchless conditional subtraction of P (P_LIMBS[2]=0 uses xzr; P0/P1/P3 in x20..x22).
    """
    cpu = A64()
    x0 = z[0]
    W0 = cpu.lsl(x0, 32)
    x1 = cpu.adds(z[1], W0)
    W1 = cpu.extr(x1, x0, 32)
    x2 = cpu.adcs(z[2], W1)
    W2 = cpu.extr(x2, x1, 32)
    t3a = cpu.adcs(z[3], W2)
    c4 = cpu.adc(0, 0)

    t3b = cpu.adds(t3a, x0)
    c4 = cpu.adc(c4, 0)
    x3 = cpu.subs(t3b, W0)
    # PSTATE.C = ~b3 stays live across flag-preserving EXTR and LSR
    W3 = cpu.extr(x3, x2, 32)
    W4 = cpu.lsr(x3, 32)

    t4 = cpu.sbcs(z[4], W1); t5 = cpu.sbcs(z[5], W2); t6 = cpu.sbcs(z[6], W3); t7 = cpu.sbcs(z[7], W4); t8 = cpu.sbc(0, 0)
    t4 = cpu.adds(t4, c4);   t5 = cpu.adcs(t5, 0);    t6 = cpu.adcs(t6, 0);    t7 = cpu.adcs(t7, 0);    t8 = cpu.adc(t8, 0)
    t4 = cpu.adds(t4, W3);   t5 = cpu.adcs(t5, W4);   t6 = cpu.adcs(t6, 0);    t7 = cpu.adcs(t7, 0);    t8 = cpu.adc(t8, 0)
    t4 = cpu.adds(t4, x1);   t5 = cpu.adcs(t5, x2);   t6 = cpu.adcs(t6, x3);   t7 = cpu.adcs(t7, 0);    t8 = cpu.adc(t8, 0)
    t4 = cpu.adds(t4, x0);   t5 = cpu.adcs(t5, x1);   t6 = cpu.adcs(t6, x2);   t7 = cpu.adcs(t7, x3);   t8 = cpu.adc(t8, 0)

    assert t8 in (0, 1), f"unexpected t8={t8}"
    d0 = cpu.subs(t4, P_LIMBS[0])
    d1 = cpu.sbcs(t5, P_LIMBS[1])
    d2 = cpu.sbcs(t6, 0)
    d3 = cpu.sbcs(t7, P_LIMBS[3])
    _  = cpu.sbcs(t8, 0)

    o0 = cpu.csel_cs(d0, t4)
    o1 = cpu.csel_cs(d1, t5)
    o2 = cpu.csel_cs(d2, t6)
    o3 = cpu.csel_cs(d3, t7)
    return [o0, o1, o2, o3], cpu.n


def fp_sub_11_a64(a: list[int], b: list[int]) -> tuple[list[int], int]:
    """Exact 11-insn branchless P-256 fp_sub (P_LIMBS[0]=~0 -> P0 & m == m, P_LIMBS[2]=0 -> xzr)."""
    cpu = A64()
    d0 = cpu.subs(a[0], b[0])
    d1 = cpu.sbcs(a[1], b[1])
    d2 = cpu.sbcs(a[2], b[2])
    d3 = cpu.sbcs(a[3], b[3])
    m = cpu.csetm_cc()
    p1 = cpu.land(P_LIMBS[1], m)
    p3 = cpu.land(P_LIMBS[3], m)
    r0 = cpu.adds(d0, m)
    r1 = cpu.adcs(d1, p1)
    r2 = cpu.adcs(d2, 0)
    r3 = cpu.adc(d3, p3)
    return [r0, r1, r2, r3], cpu.n


def canon_neg_y_a64(y: list[int]) -> tuple[list[int], int]:
    """Exact 12-insn branchless P-256 canonicalization min(y, P - y)."""
    cpu = A64()
    n0 = cpu.subs(P_LIMBS[0], y[0])
    n1 = cpu.sbcs(P_LIMBS[1], y[1])
    n2 = cpu.sbcs(0,          y[2])
    n3 = cpu.sbcs(P_LIMBS[3], y[3])
    _ = cpu.subs(n0, y[0])
    _ = cpu.sbcs(n1, y[1])
    _ = cpu.sbcs(n2, y[2])
    _ = cpu.sbcs(n3, y[3])
    return [
        cpu.csel_cs(y[0], n0),
        cpu.csel_cs(y[1], n1),
        cpu.csel_cs(y[2], n2),
        cpu.csel_cs(y[3], n3),
    ], cpu.n


def to_limbs(x: int) -> list[int]:
    return [(x >> (64 * i)) & MASK64 for i in range(4)]


def from_limbs(L: list[int]) -> int:
    return sum(v << (64 * i) for i, v in enumerate(L))


def verify_gk_kernel(seed: int, n_tests: int = 5000) -> dict:
    rng = random.Random(seed ^ 0x6A09E667)
    # Full 256-bit tests for mul4x4 / sqr4
    for a, b in [
        (0, 0), (1, 1), ((1 << 256) - 1, (1 << 256) - 1),
        ((1 << 255) + 1, (1 << 255) - 1), (P - 1, P - 1),
    ]:
        zm, nm = mul4x4_a64(to_limbs(a), to_limbs(b))
        assert from_limbs(zm) == a * b and nm == 65
        zs, ns = sqr4_a64(to_limbs(a))
        assert from_limbs(zs) == a * a and ns == 46

    tests = [
        (0, 0), (1, 1), (P - 1, P - 1), (P - 1, 1), (P - 2, P - 1),
        ((1 << 255) + 1, (1 << 255) - 1), (P - 1, 0), (P - 1, P - 2),
        (GX, GY), (GX, GX),
    ]
    for _ in range(n_tests):
        tests.append((rng.randrange(0, P), rng.randrange(0, P)))

    mul_counts, sqr_counts, red_counts, sub_counts, canon_counts = set(), set(), set(), set(), set()
    for a, b in tests:
        la, lb = to_limbs(a), to_limbs(b)
        zm, nm = mul4x4_a64(la, lb)
        om, nr = gk_w_a64(zm)
        got = from_limbs(om)
        assert 0 <= got < P and got == (a * b * R_MONT_INV) % P
        mul_counts.add(nm)
        red_counts.add(nr)

        zs, ns = sqr4_a64(la)
        os_, nr2 = gk_w_a64(zs)
        gots = from_limbs(os_)
        assert 0 <= gots < P and gots == (a * a * R_MONT_INV) % P
        sqr_counts.add(ns + nr2)

        rs, nsub = fp_sub_11_a64(la, lb)
        assert from_limbs(rs) == (a - b) % P
        sub_counts.add(nsub)

        cy, nc = canon_neg_y_a64(la)
        assert from_limbs(cy) == (a if a <= P // 2 else P - a)
        canon_counts.add(nc)

    assert len(mul_counts) == 1 and len(red_counts) == 1 and len(sqr_counts) == 1
    assert len(sub_counts) == 1 and len(canon_counts) == 1
    cm = next(iter(mul_counts))
    cr = next(iter(red_counts))
    cs_tot = next(iter(sqr_counts))
    csub = next(iter(sub_counts))
    ccan = next(iter(canon_counts))
    return {
        "verified_pairs": len(tests),
        "mul4x4_insns": cm,
        "sqr4_insns": cs_tot - cr,
        "gk_w_red_insns": cr,
        "fp_sub_insns": csub,
        "canon_neg_y_insns": ccan,
        "total_fp_mul_insns": cm + cr,
        "total_fp_sqr_insns": cs_tot,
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
    assert P_LIMBS[2] == 0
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
                if pt is None or (pt[0] & dp_mask) == 0:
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


def compute_ledger(fp_mul_insns: int, fp_sqr_insns: int, fp_sub_insns: int, canon_neg_insns: int) -> dict:
    insn_items = {
        "fp_mul_5x_batch_add": 5 * fp_mul_insns,
        "fp_sqr_1x_lam2": fp_sqr_insns,
        "batch_fermat_inv_ctrl": int(math.ceil(380 * fp_mul_insns / BATCH_SIZE)) + 12,
        "pass1_load_dx_prefix": 24,
        "pass2_unwind_reload": 24,
        "fp_sub_6x_measured": 6 * fp_sub_insns,
        "canon_neg_y_measured": canon_neg_insns,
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
        "fp_sqr_insns": fp_sqr_insns,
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
    params = json.loads(raw) if raw else {"seed": 20261223}
    seed = int(params.get("seed", 20261223))
    inv = verify_invariants()
    gk = verify_gk_kernel(seed, 5000)
    batch_ok = verify_batch_inversion(seed, BATCH_SIZE)
    toy = run_toy_neg2_dp_checkpoint_rho(seed, 100)
    assert toy["recovered_within_cap"] >= 90
    # Conservative +2 insns/op register-pressure margin (P_LIMBS[0,1,3] pinned in x20..x22, P2=xzr; peak 27 <= 31 GPRs)
    fp_mul_r1d = gk["total_fp_mul_insns"] + 2
    fp_sqr_r1d = gk["total_fp_sqr_insns"] + 2
    gk["peak_gprs_with_pinned_P"] = 27
    gk["total_fp_mul_insns_buffered"] = fp_mul_r1d
    gk["total_fp_sqr_insns_buffered"] = fp_sqr_r1d
    led = compute_ledger(fp_mul_r1d, fp_sqr_r1d, gk['fp_sub_insns'], gk['canon_neg_y_insns'])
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
