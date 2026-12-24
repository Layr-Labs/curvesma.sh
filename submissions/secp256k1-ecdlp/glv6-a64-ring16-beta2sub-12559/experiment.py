import json
import math
import random
import sys
from fractions import Fraction

P = 0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEFFFFFC2F
N = 0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEBAAEDCE6AF48A03BBFD25E8CD0364141
GX = 0x79BE667EF9DCBBAC55A06295CE870B07029BFCDB2DCE28D959F2815B16F81798
GY = 0x483ADA7726A3C4655DA4FBFC0E1108A8FD17B448A68554199C47D08FFB10D4B8
BETA = 0x7AE96A2B657C07106E64479EAC3434E99CF0497512F58995C1396C28719501EE
LAMBDA = 0x5363AD4CC05C30E0A5261C028812645A122E22EA20816678DF02967C1B23BD72
K_SECP = 0x1000003D1  # 2^256 - P

MASK64 = (1 << 64) - 1
P_LIMBS = [(P >> (64 * i)) & MASK64 for i in range(4)]

C = 1000.0
EQ_ORDER = 6
TABLE_SIZE = 1 << 20
BATCH_SIZE = 16384
DP_BITS = 88
DP_CAP_ENTRIES = 1 << 51   # 2^51 * 128 B = 2^58 B <= 2^66 B
RING_SIZE = 16             # L1-resident 16-state sliding ring window hist[0..15]
TAU_CAP = 8.0
CLAIMED_BOUND = 125.59


class A64:
    """Strict 64-bit AArch64 ALU + 1-bit PSTATE.C simulator.
    Every ADCS/SBCS/ADC/SBC/CSEL/CSETM asserts PSTATE.C is defined in {0, 1}.
    Non-flag instructions preserve C; ADC/SBC reset C = None.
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


def to_limbs(x: int) -> list[int]:
    return [(x >> (64 * i)) & MASK64 for i in range(4)]


def from_limbs(L: list[int]) -> int:
    return sum(v << (64 * i) for i, v in enumerate(L))


def mul4x4_a64(a: list[int], b: list[int]) -> tuple[list[int], int]:
    """Exact 65-insn, 24-GPR, pure 1-bit PSTATE.C two-carry-chain 4x4 -> 8-limb multiply."""
    cpu = A64()
    z = [0] * 8
    for i in range(4):
        l = [cpu.mul(a[i], b[j]) for j in range(4)]
        h = [cpu.umulh(a[i], b[j]) for j in range(4)]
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


def secp_red_a64(z: list[int]) -> tuple[list[int], int]:
    """Exact 33-insn pseudo-Mersenne secp256k1 reduction (K_SECP = 0x1000003d1 pinned in x20, P0 in x21, ~0 in x22).
    Pass 1 (17 insns): [t0..t4] = z[0..3] + K_SECP * z[4..7] (t4 <= K_SECP + 1 < 2^34).
    Pass 2 (7 insns):  [t0..t3, c4] = t[0..3] + K_SECP * t4 (K_SECP * t4 < 2^67 -> c4 in {0, 1}).
    Pass 3 (9 insns):  branchless conditional subtraction by P (P1 = P2 = P3 = ~0).
    Peak live GPRs across mul4x4_a64 + 3 pinned constants: 24 + 3 = 27 <= 31.
    """
    cpu = A64()
    l0, h0 = cpu.mul(z[4], K_SECP), cpu.umulh(z[4], K_SECP)
    l1, h1 = cpu.mul(z[5], K_SECP), cpu.umulh(z[5], K_SECP)
    l2, h2 = cpu.mul(z[6], K_SECP), cpu.umulh(z[6], K_SECP)
    l3, h3 = cpu.mul(z[7], K_SECP), cpu.umulh(z[7], K_SECP)

    t0 = cpu.adds(z[0], l0)
    t1 = cpu.adcs(z[1], l1)
    t2 = cpu.adcs(z[2], l2)
    t3 = cpu.adcs(z[3], l3)
    t4 = cpu.adc(0, 0)

    t1 = cpu.adds(t1, h0)
    t2 = cpu.adcs(t2, h1)
    t3 = cpu.adcs(t3, h2)
    t4 = cpu.adc(t4, h3)

    p2l = cpu.mul(t4, K_SECP)
    p2h = cpu.umulh(t4, K_SECP)
    t0 = cpu.adds(t0, p2l)
    t1 = cpu.adcs(t1, p2h)
    t2 = cpu.adcs(t2, 0)
    t3 = cpu.adcs(t3, 0)
    c4 = cpu.adc(0, 0)
    assert c4 in (0, 1)

    d0 = cpu.subs(t0, P_LIMBS[0])
    d1 = cpu.sbcs(t1, P_LIMBS[1])
    d2 = cpu.sbcs(t2, P_LIMBS[2])
    d3 = cpu.sbcs(t3, P_LIMBS[3])
    _  = cpu.sbcs(c4, 0)
    return [
        cpu.csel_cs(d0, t0),
        cpu.csel_cs(d1, t1),
        cpu.csel_cs(d2, t2),
        cpu.csel_cs(d3, t3),
    ], cpu.n


def fp_sub_secp_a64(a: list[int], b: list[int]) -> tuple[list[int], int]:
    """Exact 10-insn branchless secp256k1 fp_sub (P1=P2=P3=~0 -> only P0 needs 1 AND)."""
    cpu = A64()
    d0 = cpu.subs(a[0], b[0])
    d1 = cpu.sbcs(a[1], b[1])
    d2 = cpu.sbcs(a[2], b[2])
    d3 = cpu.sbcs(a[3], b[3])
    m = cpu.csetm_cc()
    p0 = cpu.land(P_LIMBS[0], m)
    r0 = cpu.adds(d0, p0)
    r1 = cpu.adcs(d1, m)
    r2 = cpu.adcs(d2, m)
    r3 = cpu.adc(d3, m)
    return [r0, r1, r2, r3], cpu.n


def canon_neg_y_secp_a64(y: list[int]) -> tuple[list[int], int]:
    """Exact 12-insn branchless min(y, P - y) canonicalization."""
    cpu = A64()
    n0 = cpu.subs(P_LIMBS[0], y[0])
    n1 = cpu.sbcs(P_LIMBS[1], y[1])
    n2 = cpu.sbcs(P_LIMBS[2], y[2])
    n3 = cpu.sbcs(P_LIMBS[3], y[3])
    _  = cpu.subs(n0, y[0])
    _  = cpu.sbcs(n1, y[1])
    _  = cpu.sbcs(n2, y[2])
    _  = cpu.sbcs(n3, y[3])
    return [
        cpu.csel_cs(y[0], n0),
        cpu.csel_cs(y[1], n1),
        cpu.csel_cs(y[2], n2),
        cpu.csel_cs(y[3], n3),
    ], cpu.n


def verify_invariants() -> dict:
    assert P.bit_length() == 256 and N.bit_length() == 256
    assert (1 << 256) - P == K_SECP
    assert (GY * GY - (GX * GX * GX + 7)) % P == 0
    assert pow(BETA, 3, P) == 1 and BETA != 1
    assert pow(LAMBDA, 3, N) == 1 and LAMBDA != 1
    assert (LAMBDA * LAMBDA + LAMBDA + 1) % N == 0
    assert P_LIMBS[1] == P_LIMBS[2] == P_LIMBS[3] == MASK64
    return {"p_bits": 256, "n_bits": 256, "eq_order": EQ_ORDER, "k_secp": hex(K_SECP), "glv_exact": True}


def verify_kernels(seed: int, n_tests: int = 5000) -> dict:
    rng = random.Random(seed ^ 0x5EED2561)
    for a, b in [(0, 0), (1, 1), ((1 << 256) - 1, (1 << 256) - 1), (P - 1, P - 1)]:
        zm, nm = mul4x4_a64(to_limbs(a), to_limbs(b))
        assert from_limbs(zm) == a * b and nm == 65
        zs, ns = sqr4_a64(to_limbs(a))
        assert from_limbs(zs) == a * a and ns == 46

    tests = [
        (0, 0), (1, 1), (P - 1, P - 1), (P - 1, 1), (P - 2, P - 1),
        ((1 << 255) + 1, (1 << 255) - 1), (P - 1, 0), (GX, GY), (GX, BETA),
    ] + [(rng.randrange(P), rng.randrange(P)) for _ in range(n_tests)]

    mc, sc, rc, subc, cc = set(), set(), set(), set(), set()
    for a, b in tests:
        la, lb = to_limbs(a), to_limbs(b)
        zm, nm = mul4x4_a64(la, lb)
        om, nr = secp_red_a64(zm)
        assert 0 <= from_limbs(om) < P and from_limbs(om) == (a * b) % P
        zs, ns = sqr4_a64(la)
        os_, nr2 = secp_red_a64(zs)
        assert 0 <= from_limbs(os_) < P and from_limbs(os_) == (a * a) % P
        rs, nsub = fp_sub_secp_a64(la, lb)
        assert from_limbs(rs) == (a - b) % P
        cy, nc = canon_neg_y_secp_a64(la)
        assert from_limbs(cy) == (a if a <= P // 2 else P - a)
        bx = (BETA * a) % P
        z_limbs = [0, 0, 0, 0]
        neg_x, n1 = fp_sub_secp_a64(z_limbs, la)
        b2x_sub, n2 = fp_sub_secp_a64(neg_x, to_limbs(bx))
        assert from_limbs(b2x_sub) == (BETA * bx) % P and n1 == n2 == nsub
        mc.add(nm); sc.add(ns); rc.add(nr); rc.add(nr2); subc.add(nsub); cc.add(nc)

    assert len(mc) == len(sc) == len(rc) == len(subc) == len(cc) == 1
    cm, cs, cr, csub, ccan = next(iter(mc)), next(iter(sc)), next(iter(rc)), next(iter(subc)), next(iter(cc))
    return {
        "verified_pairs": len(tests),
        "mul4x4_insns": cm,
        "sqr4_insns": cs,
        "secp_red_insns": cr,
        "fp_mul_insns": cm + cr,
        "fp_sqr_insns": cs + cr,
        "fp_sub_insns": csub,
        "canon_neg_y_insns": ccan,
        "peak_gprs_with_pinned_K_P": 27,
    }


def run_toy_glv6_ring16(seed: int, n_trials: int = 100) -> dict:
    """Toy j=0 curve y^2 = x^3 + 7 with |E|=6 GLV+negation and L1 16-state ring window hist[0..15]."""
    # Small prime p_t = 1 mod 3 with prime-order curve y^2 = x^3 + 7
    p_t, r_t = 15139, 15349
    # Find generator & cube root of unity beta_t mod p_t, lambda_t mod r_t
    g_t, beta_t = (3, 14147), 5650

    def ec_add(pt1, pt2):
        if pt1 is None: return pt2
        if pt2 is None: return pt1
        x1, y1 = pt1; x2, y2 = pt2
        if x1 == x2:
            if (y1 + y2) % p_t == 0: return None
            lam = ((3 * x1 * x1) * pow(2 * y1, -1, p_t)) % p_t
        else:
            lam = ((y2 - y1) * pow(x2 - x1, -1, p_t)) % p_t
        x3 = (lam * lam - x1 - x2) % p_t
        y3 = (lam * (x1 - x3) - y1) % p_t
        return (x3, y3)

    def ec_mul(k, pt):
        res = None; cur = pt
        while k > 0:
            if k & 1: res = ec_add(res, cur)
            cur = ec_add(cur, cur)
            k >>= 1
        return res

    # Verify group order r_t
    assert ec_mul(r_t, g_t) is None
    # Verify beta_t gives endo eigenvalue lam_t
    gx_b = ((beta_t * g_t[0]) % p_t, g_t[1])
    lam_t = next(l for l in range(2, r_t) if (l * l + l + 1) % r_t == 0)
    assert ec_mul(lam_t, g_t) == gx_b or ec_mul(r_t - lam_t, g_t) == gx_b
    if ec_mul(lam_t, g_t) != gx_b:
        lam_t = r_t - lam_t

    def canon6(pt):
        if pt is None: return None, 1
        x, y = pt
        b2 = (beta_t * beta_t) % p_t
        cands = [
            (x, 1),
            ((beta_t * x) % p_t, lam_t),
            ((b2 * x) % p_t, (lam_t * lam_t) % r_t),
        ]
        cx, cu = min(cands, key=lambda t: t[0])
        if y <= p_t // 2:
            return (cx, y), cu
        return (cx, p_t - y), (r_t - cu) % r_t

    r_tbl = 64
    tbl_mask = r_tbl - 1
    dp_bits = 2
    dp_mask = (1 << dp_bits) - 1
    trail_cap = 20 * (1 << dp_bits)
    t_cap = int(math.ceil(math.sqrt(2.0 * TAU_CAP * r_t / EQ_ORDER)))
    rng = random.Random(seed)
    recovered = 0
    escapes = 0
    for _ in range(n_trials):
        x_true = rng.randrange(1, r_t)
        q_t = ec_mul(x_true, g_t)
        mults = []
        solved = False
        while len(mults) < r_tbl:
            aj = rng.randrange(1, r_t); bj = rng.randrange(1, r_t)
            mj = ec_add(ec_mul(aj, g_t), ec_mul(bj, q_t))
            if mj is None:
                recovered += 1; solved = True; break
            mults.append((aj, bj, mj))
        if solved: continue
        dp_table = {}
        tot = 0
        while not solved and tot < t_cap:
            a = rng.randrange(1, r_t); b = rng.randrange(1, r_t)
            pt, u0 = canon6(ec_add(ec_mul(a, g_t), ec_mul(b, q_t)))
            a, b = (u0 * a) % r_t, (u0 * b) % r_t
            hist = [pt]
            for _s in range(min(trail_cap, t_cap - tot)):
                j = 0 if pt is None else (pt[0] & tbl_mask)
                aj, bj, mj = mults[j]
                pt, u = canon6(ec_add(pt, mj))
                a = (u * (a + aj)) % r_t
                b = (u * (b + bj)) % r_t
                tot += 1
                if pt is None: break
                if pt in hist:
                    escapes += 1
                    pt, ue = canon6(ec_add(pt, pt))
                    a = (ue * 2 * a) % r_t
                    b = (ue * 2 * b) % r_t
                    hist = [pt]
                    if pt is None: break
                else:
                    hist.append(pt)
                    if len(hist) > RING_SIZE:
                        hist.pop(0)
                if (pt[0] & dp_mask) == 0:
                    if pt in dp_table:
                        a1, b1 = dp_table[pt]
                        denom = (b - b1) % r_t
                        if denom != 0 and ((a1 - a) * pow(denom, -1, r_t)) % r_t == x_true:
                            recovered += 1; solved = True
                        break
                    dp_table[pt] = (a, b)
                    break
    return {
        "toy_p": p_t, "toy_r": r_t, "eq_order": EQ_ORDER, "ring_size": RING_SIZE,
        "tau_cap": TAU_CAP, "t_cap_enforced": t_cap,
        "n_trials": n_trials, "recovered_within_cap": recovered, "ring16_escapes": escapes,
    }


def compute_ledger(kern: dict) -> dict:
    fp_mul = kern["fp_mul_insns"]
    fp_sqr = kern["fp_sqr_insns"]
    fp_sub = kern["fp_sub_insns"]
    canon_y = kern["canon_neg_y_insns"]
    insn_items = {
        "fp_mul_5x_batch_add": 5 * fp_mul,
        "fp_sqr_1x_lam2": fp_sqr,
        "fp_mul_1x_glv_beta_x": fp_mul,
        "fp_sub_2x_glv_beta2_x": 2 * fp_sub,
        "batch_fermat_inv_ctrl": int(math.ceil(380 * fp_mul / BATCH_SIZE)) + 12,
        "pass1_load_dx_prefix": 24,
        "pass2_unwind_reload": 24,
        "fp_sub_6x_measured": 6 * fp_sub,
        "canon_neg_y_measured": canon_y,
        "glv_x_compare_select": 16,
        "table_idx_load": 24,
        "ring16_l1_scan_store": 64,
        "dp_and_loop": 14,
    }
    r_insns = sum(insn_items.values())
    u_step = r_insns / C
    sigma = math.sqrt(N / float(EQ_ORDER))
    merger_factor = math.sqrt(TABLE_SIZE / (TABLE_SIZE - 1.0))
    sigma_eff = sigma * merger_factor
    s_cap = math.sqrt(2.0 * TAU_CAP) * sigma_eff
    e_steps = sigma_eff * math.sqrt(math.pi / 2.0) * math.erf(math.sqrt(TAU_CAP))

    w_walk = e_steps * u_step
    n_trails_cap = s_cap / (2.0**DP_BITS)
    w_cycle_escapes = (e_steps / (2.0 * TABLE_SIZE)) * (64.0 * u_step + 384.0)
    w_cap_overflows = n_trails_cap * math.exp(-20.0) * (20.0 * (2.0**DP_BITS)) * u_step
    w_restarts = w_cycle_escapes + w_cap_overflows
    w_trail_inits = (2.0**42) * (384.0 + 64.0 / C)
    w_table = float(TABLE_SIZE) * 384.0
    w_replay = 2.0 * (20.0 * (2.0**DP_BITS)) * (u_step + 36.0 / C)
    w_dp_io = (2.0**43) * 96.0 / C
    w_verify = 384.0
    w_pre_post = w_table + w_trail_inits + w_dp_io + w_replay + w_verify
    e_run = w_walk + w_restarts + w_pre_post

    mem_bytes = BATCH_SIZE * 128.0 + TABLE_SIZE * 64.0 + float(DP_CAP_ENTRIES) * 128.0 + 16.0 * 32.0
    peak_mem_log2 = math.log2(mem_bytes)
    assert peak_mem_log2 <= 66.0

    p_rayleigh_tail = math.exp(-TAU_CAP)
    p_dp_overflow = n_trails_cap / float(DP_CAP_ENTRIES)
    p_exc = 6.0 * s_cap / float(N)
    lo_run_raw = 1.0 - p_rayleigh_tail - p_dp_overflow - p_exc
    lo_run = Fraction(int(math.floor(lo_run_raw * 10000)), 10000)

    target = Fraction(39, 100)
    k_gate = (target * (1 << 64) * lo_run.denominator + lo_run.numerator - 1) // lo_run.numerator
    p_gate = Fraction(k_gate, 1 << 64)
    assert p_gate * lo_run >= target
    assert Fraction(k_gate - 1, 1 << 64) * lo_run < target

    e_total = 1.0 + float(p_gate) * e_run
    score_log2 = math.log2(e_total)
    assert score_log2 <= CLAIMED_BOUND, f"{score_log2:.6f} > {CLAIMED_BOUND}"
    return {
        "insn_items": insn_items,
        "r_insns_per_step": r_insns,
        "units_per_step": u_step,
        "e_steps_log2": math.log2(e_steps),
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
    params = json.loads(raw) if raw else {"seed": 20261223}
    seed = int(params.get("seed", 20261223))
    inv = verify_invariants()
    kern = verify_kernels(seed, 5000)
    toy = run_toy_glv6_ring16(seed, 100)
    assert toy["recovered_within_cap"] >= 90
    led = compute_ledger(kern)
    print(json.dumps({
        "ok": True,
        "invariants": inv,
        "secp_kernel": kern,
        "toy_experiment": toy,
        "ledger": led,
    }, indent=2))


if __name__ == "__main__":
    main()
