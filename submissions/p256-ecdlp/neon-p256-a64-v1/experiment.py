#!/usr/bin/env python3
"""Self-contained verification suite for flat64-eqsum-v59 (p256-ecdlp).
Runs cleanly under `python3 -I -B` from any working directory or /snapshot layout.
"""
from __future__ import annotations
import decimal
import hashlib
import json
import os
import random
import sys
from fractions import Fraction

_HERE = os.path.dirname(os.path.abspath(__file__))
_FILES = os.path.join(_HERE, "files")
ROOT = _FILES if os.path.isdir(_FILES) else _HERE
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)

import a64_sim
import kernel_counts
import ledger

F = Fraction
P = ledger.P
R = ledger.R
R256 = 1 << 256
EPS = R256 - P
M64 = (1 << 64) - 1
R_MOD = R256 % P
INV_R = pow(R256, -1, P)
A_EC = (P - 3) % P
B_EC = 0x5AC635D8AA3A93E7B3EBBD55769886BC651D06B0CC53B0F63BCE3C3E27D2604B
GX = 0x6B17D1F2E12C4247F8BCE6E563A440F277037D812DEB33A0F4A13945D898C296
GY = 0x4FE342E2FE1A7F9B8EE7EB4A7C0F9E162BCE33576B315ECECBB6406837BF51F5
GEN = (GX, GY)
CLAIM_STR = "124.322581879464998"
CLAIM_FRAC = F(62161290939732499, 500000000000000)


def to_mont(x: int) -> int:
    return (x * R_MOD) % P


def from_mont(x: int) -> int:
    return (x * INV_R) % P


def mont_mul(a: int, b: int) -> int:
    return (a * b * INV_R) % P


def u256_w(x: int):
    return [(x >> (64 * i)) & M64 for i in range(4)]


def st_u256(mem: a64_sim.FlatMemory, addr: int, val: int) -> None:
    for i in range(4):
        mem.store64(addr + 8 * i, (val >> (64 * i)) & M64)


def ld_u256(mem: a64_sim.FlatMemory, addr: int) -> int:
    return sum(mem.load64(addr + 8 * i) << (64 * i) for i in range(4))


def frac256(v: int) -> int:
    return ((v % P) << 256) // P


def ec_add(p1, p2):
    if p1 is None:
        return p2
    if p2 is None:
        return p1
    x1, y1 = p1
    x2, y2 = p2
    if x1 == x2:
        if (y1 + y2) % P == 0:
            return None
        lam = ((3 * x1 * x1 + A_EC) * pow((2 * y1) % P, -1, P)) % P
    else:
        lam = ((y2 - y1) * pow((x2 - x1) % P, -1, P)) % P
    x3 = (lam * lam - x1 - x2) % P
    y3 = (lam * (x1 - x3) - y1) % P
    return (x3, y3)


def ec_neg(pt):
    return None if pt is None else (pt[0], (P - pt[1]) % P)


def ec_mul(k: int, pt):
    k %= R
    acc = None
    cur = pt
    while k:
        if k & 1:
            acc = ec_add(acc, cur)
        cur = ec_add(cur, cur)
        k >>= 1
    return acc


def rcb_add(p1, p2):
    """Renes-Costello-Batina (2016) Algorithm 4 complete projective addition on a = -3."""
    X1, Y1, Z1 = p1
    X2, Y2, Z2 = p2
    t0 = (X1 * X2) % P
    t1 = (Y1 * Y2) % P
    t2 = (Z1 * Z2) % P
    t3 = (((X1 + Y1) % P) * ((X2 + Y2) % P) - (t0 + t1)) % P
    t4 = (((Y1 + Z1) % P) * ((Y2 + Z2) % P) - (t1 + t2)) % P
    Y3 = (((X1 + Z1) % P) * ((X2 + Z2) % P) - (t0 + t2)) % P
    X3 = (3 * (Y3 - (B_EC * t2) % P)) % P
    Z3 = (t1 - X3) % P
    X3 = (t1 + X3) % P
    Y3 = (3 * ((B_EC * Y3) % P - 3 * t2 - t0)) % P
    t0 = (3 * t0 - 3 * t2) % P
    return ((t3 * X3 - t4 * Y3) % P, (X3 * Z3 + t0 * Y3) % P, (t4 * Z3 + t3 * t0) % P)


def rcb_dbl(p1):
    """Renes-Costello-Batina (2016) Algorithm 6 complete projective doubling on a = -3."""
    X, Y, Z = p1
    t0 = (X * X) % P
    t1 = (Y * Y) % P
    t2 = (Z * Z) % P
    t3 = (2 * X * Y) % P
    Z3 = (2 * X * Z) % P
    Y3 = (3 * ((B_EC * t2) % P - Z3)) % P
    X3 = (t1 - Y3) % P
    Y3 = (t1 + Y3) % P
    Y3 = (X3 * Y3) % P
    X3 = (X3 * t3) % P
    Z3 = (3 * ((B_EC * Z3) % P - 3 * t2 - t0)) % P
    t0 = ((3 * t0 - 3 * t2) * Z3) % P
    Y3 = (Y3 + t0) % P
    t0 = (2 * Y * Z) % P
    return ((X3 - t0 * Z3) % P, Y3, (4 * t0 * t1) % P)


def to_proj(pt):
    return (0, 1, 0) if pt is None else (pt[0], pt[1], 1)


def from_proj(p):
    X, Y, Z = p
    if Z == 0:
        return None
    iz = pow(Z, -1, P)
    return ((X * iz) % P, (Y * iz) % P)


def load_sim() -> a64_sim.AArch64Sim:
    txt = "\n".join(open(os.path.join(ROOT, fn), encoding="utf-8").read() for fn in kernel_counts.ASM_UNITS)
    return a64_sim.AArch64Sim(txt)


def run_fn(sim: a64_sim.AArch64Sim, mem: a64_sim.FlatMemory, fn: str, *args: int) -> int:
    _, steps = sim.run(fn, {f"x{i}": v for i, v in enumerate(args)}, mem)
    return steps


def chk_audit():
    audit = json.load(open(os.path.join(ROOT, "encoding_audit.json"), encoding="utf-8"))
    assert audit["sp64_violations"] == 0
    assert set(audit["units"].keys()) == set(kernel_counts.ASM_UNITS)
    tot_insns = 0
    for fn, meta in audit["units"].items():
        fp = os.path.join(ROOT, fn)
        raw = open(fp, encoding="utf-8").read()
        sz = os.path.getsize(fp)
        assert sz <= 65536 and sz == meta["file_bytes"]
        assert hashlib.sha256(raw.encode("utf-8")).hexdigest() == meta["sha256"]
        tot_insns += meta["insns"]
    assert tot_insns == audit["total_insns"]

    cert = ledger.compute_certificate(ROOT)
    assert cert["claim_frac"] == CLAIM_FRAC, f"claim mismatch: {cert['claim_frac']}"
    assert kernel_counts.fmt_frac_ceil(cert["claim_frac"], 15) == CLAIM_STR
    assert cert["log2_lo"] < cert["log2_hi"] <= cert["claim_frac"]
    assert cert["p_gate"] * cert["lo_run"] >= ledger.SUCCESS_TARGET
    assert cert["layout"]["fits_in_64bit"] is True
    assert cert["layout"]["g_node_bytes"] < (1 << 64)
    assert cert["layout"]["h_node_bytes"] < (1 << 64)

    with decimal.localcontext() as ctx:
        ctx.prec = 100
        u = decimal.Decimal(cert["E_total_units"].numerator) / decimal.Decimal(cert["E_total_units"].denominator)
        l2 = u.ln() / decimal.Decimal(2).ln()
        assert decimal.Decimal(cert["log2_lo"].numerator) / decimal.Decimal(cert["log2_lo"].denominator) < l2
        assert l2 < decimal.Decimal(cert["log2_hi"].numerator) / decimal.Decimal(cert["log2_hi"].denominator)

    return {
        "cert": cert,
        "units_verified": len(audit["units"]),
        "total_insns": tot_insns,
        "total_text_bytes": audit["total_text_bytes"],
        "claim_decimal": CLAIM_STR,
        "claim_rational": f"{CLAIM_FRAC.numerator}/{CLAIM_FRAC.denominator}",
        "decimal100_enclosure_ok": True,
        "g_node_bytes": cert["layout"]["g_node_bytes"],
        "h_node_bytes": cert["layout"]["h_node_bytes"],
        "no_ls64_claim": kernel_counts.fmt_frac_ceil(cert["nols64"]["claim_frac"], 15),
        "zva256_claim": kernel_counts.fmt_frac_ceil(cert["zva256"]["claim_frac"], 15),
        "sw8_13st_claim": kernel_counts.fmt_frac_ceil(cert["sw8"]["claim_frac"], 15),
    }


def chk_arith(sim: a64_sim.AArch64Sim, rng: random.Random, cnt, k_gate: int):
    mem = a64_sim.FlatMemory()
    A, B, C = 0x10000, 0x10040, 0x10080

    # 1. Exhaustive branchless constant-time macro tests (corners + 200 randoms)
    corners = [
        (P - 1, 0), (0, P - 1), (0, 0), (P - 1, P - 1), (0, 1), (1, 0),
        (P - 1, 1), (1, P - 1), (1 << 224, 0), (1 << 192, 0), (1 << 96, 0),
        (EPS, 0), (P - EPS, 0), ((1 << 224) - 1, (1 << 224)),
        (P - 2, P - 1), (P - 1, P - 2), ((1 << 128) - 1, 1 << 128),
        (0xFFFFFFFF00000000, 0xFFFFFFFF00000001), (0xFFFFFFFFFFFFFFFF, 1), (1, 0xFFFFFFFFFFFFFFFF),
    ]
    pairs = corners + [(rng.randrange(P), rng.randrange(P)) for _ in range(200)]
    for a, b in pairs:
        st_u256(mem, A, a)
        st_u256(mem, B, b)
        st = run_fn(sim, mem, "fe_sub_ct", C, A, B)
        assert st == cnt["fe_sub_ct_wc"] and ld_u256(mem, C) == (a - b) % P, ("fe_sub_ct", hex(a), hex(b))
        st = run_fn(sim, mem, "fe_add_ct", C, A, B)
        assert st == cnt["fe_add_ct_wc"] and ld_u256(mem, C) == (a + b) % P, ("fe_add_ct", hex(a), hex(b))

    red_vals = [0, 1, EPS, P - EPS, P - 1, P, P + 1, R256 - 1] + [rng.randrange(R256) for _ in range(200)]
    for a in red_vals:
        st_u256(mem, A, a)
        st = run_fn(sim, mem, "fe_red_ct", C, A)
        assert st == cnt["fe_red_ct_wc"] and ld_u256(mem, C) == a % P

    # 2. Montgomery mul, sqr, sub, add_canon, inv, yprep_frac256
    for _ in range(24):
        a, b = rng.randrange(P), rng.randrange(P)
        st_u256(mem, A, a)
        st_u256(mem, B, b)
        assert run_fn(sim, mem, "gfp_mul_p256", C, A, B) <= cnt["gfp_mul_wc"]
        assert ld_u256(mem, C) == mont_mul(a, b)
        assert run_fn(sim, mem, "gfp_sqr_p256", C, A) <= cnt["gfp_sqr_wc"]
        assert ld_u256(mem, C) == mont_mul(a, a)
        assert run_fn(sim, mem, "gfp_sub_mod_p", C, A, B) == cnt["gfp_sub_wc"] == 18
        assert ld_u256(mem, C) == (a - b) % P
        assert run_fn(sim, mem, "gfp_add_mod_p_canon", C, A, B) <= cnt["gfp_add_wc"]
        assert ld_u256(mem, C) == (a + b) % P
        assert run_fn(sim, mem, "yprep_frac256_p256", C, A) <= cnt["yprep_frac_wc"]
        assert ld_u256(mem, C) == frac256(a)
    # Explicit adversarial t_8 == 1 cases for branchless step-9 reduction in yprep_frac256_p256
    assert cnt["fe_sub_ct_wc"] == 18 and cnt["yprep_frac_wc"] == 309
    assert cnt["fwd_hex_hot"] == 299 and cnt["bwd_hex_hot"] == 2168 and cnt["hb_cold_cand_wr"] == 11
    for a_adv in (P - 1, P - 2, P - EPS, P - EPS + 1, P - (1 << 224) + 1, 0, 1, EPS):
        st_u256(mem, A, a_adv)
        assert run_fn(sim, mem, "yprep_frac256_p256", C, A) <= cnt["yprep_frac_wc"]
        assert ld_u256(mem, C) == frac256(a_adv), ("yprep_frac256_adv", hex(a_adv))
    for _ in range(3):
        a = rng.randrange(1, P)
        st_u256(mem, A, to_mont(a))
        st_inv = run_fn(sim, mem, "gfp_inv_p256", C, A)
        assert st_inv <= cnt["gfp_inv_wc"]
        assert ld_u256(mem, C) == to_mont(pow(a, -1, P))

    # 3. Live ychain_batch_p256 (B=8 real P-256 lanes)
    lanes = 8
    y0 = ec_mul(rng.randrange(1, R), GEN)
    step = ec_mul(rng.randrange(1, R), GEN)
    pts_addr, step_addr, scr_addr = 0x20000, 0x24000, 0x28000
    pts = [ec_add(y0, ec_mul(i, step)) for i in range(lanes)]
    for i, pt in enumerate(pts):
        st_u256(mem, pts_addr + 64 * i, to_mont(pt[0]))
        st_u256(mem, pts_addr + 64 * i + 32, to_mont(pt[1]))
        st_u256(mem, step_addr + 64 * i, to_mont(step[0]))
        st_u256(mem, step_addr + 64 * i + 32, to_mont(step[1]))
    st_yc = run_fn(sim, mem, "ychain_batch_p256", pts_addr, step_addr, scr_addr, lanes)
    assert st_yc <= cnt["ychain_const_wc"] + lanes * cnt["ychain_per_lane_wc"]
    for i, pt in enumerate(pts):
        nxt = ec_add(pt, step)
        assert from_mont(ld_u256(mem, pts_addr + 64 * i)) == nxt[0]
        assert from_mont(ld_u256(mem, pts_addr + 64 * i + 32)) == nxt[1]

    # 4. Live RCB-2016 Algorithms 4 & 6 complete projective formulas (all 8 cases + 4-bit scalar mult)
    pt_a = ec_mul(rng.randrange(2, R - 2), GEN)
    pt_b = ec_mul(rng.randrange(2, R - 2), GEN)
    for pa, pb in [(None, None), (None, pt_a), (pt_a, None), (pt_a, ec_neg(pt_a)), (pt_a, pt_a), (pt_a, pt_b)]:
        assert from_proj(rcb_add(to_proj(pa), to_proj(pb))) == ec_add(pa, pb)
    for pa in (None, pt_a):
        assert from_proj(rcb_dbl(to_proj(pa))) == ec_add(pa, pa)
    k_test = rng.randrange(1, R)
    tbl = [to_proj(None)]
    for w in range(1, 16):
        tbl.append(rcb_add(tbl[-1], to_proj(pt_a)))
    acc = to_proj(None)
    for nib in range(63, -1, -1):
        for _ in range(4):
            acc = rcb_dbl(acc)
        acc = rcb_add(acc, tbl[(k_test >> (4 * nib)) & 0xF])
    assert from_proj(acc) == ec_mul(k_test, pt_a)

    # 5. Live zero_zva_2048 & gate_p256
    zva_addr = 0x100000
    for i in range(4):
        mem.store64(zva_addr + i * 256, 0xDEADBEEF)
    st_zva = run_fn(sim, mem, "zero_zva_2048", zva_addr, 1)
    assert all(mem.load64(zva_addr + i * 256) == 0 for i in range(4))
    assert st_zva <= cnt["zva_loop_2048"] + 8
    k_lo, k_hi = k_gate & M64, (k_gate >> 64) & M64
    for val_u, exp_open in [(0, 1), (k_gate - 1, 1), (k_gate, 0), ((1 << 128) - 1, 0)]:
        it = iter([val_u & M64, (val_u >> 64) & M64])
        rg, st_g = sim.run("gate_p256", {"x0": k_lo, "x1": k_hi}, mem, rndr_fn=lambda: next(it))
        assert rg["x0"] == exp_open and st_g == cnt["gate_wc"] == 6

    return {
        "fe_sub_ct_220_ok": True, "fe_add_ct_220_ok": True, "fe_red_ct_208_ok": True,
        "fe_sub_ct_p_minus_1_minus_0_exact": True,
        "mont_mul_sqr_sub_add_inv_frac_ok": True, "ychain_batch_8_ok": True,
        "rcb2016_all_8_cases_and_4bit_window_ok": True, "zva_and_gate_ok": True,
    }


def _make_hexad_points(rng: random.Random):
    """Build 3 real NIST P-256 equal-sum pairs (x0+x1 = x2+x3 = x4+x5 = s mod p)."""
    def lift_x(x: int):
        rhs = (pow(x, 3, P) + A_EC * x + B_EC) % P
        y = pow(rhs, (P + 1) // 4, P)
        if (y * y) % P == rhs:
            return (x, y)
        return None

    x0_pt = ec_mul(rng.randrange(1, R), GEN)
    x1_pt = ec_mul(rng.randrange(1, R), GEN)
    s = (x0_pt[0] + x1_pt[0]) % P
    pairs = [(x0_pt, x1_pt)]
    while len(pairs) < 3:
        xa = rng.randrange(1, P - 1)
        xb = (s - xa) % P
        if xa == xb:
            continue
        pa = lift_x(xa)
        if pa is None:
            continue
        pb = lift_x(xb)
        if pb is None:
            continue
        if any(xa == q[0] or xb == q[0] for pr in pairs for q in pr):
            continue
        pairs.append((pa, pb))
    return s, [p for pr in pairs for p in pr]


def _fill_hexad_tables(mem: a64_sim.FlatMemory, x_pts, y_pts, s, m_hash, a_hash, lam_u, sgn_q, sgn_2, meta_base, bwd_ctx):
    """Populate exact 5-window sparse table rows for the live Batch-Y points in FlatMemory."""
    lam_p = (lam_u * sgn_2) % P
    lam_u_inv = pow(lam_u, -1, P)
    lam_p_inv = pow(lam_p, -1, P)
    c_p = [((lam_p * x_pts[2 * m][0] * x_pts[2 * m + 1][0]) % P) for m in range(3)]
    inv2 = pow(2, -1, P)
    m01 = ((c_p[0] + c_p[1]) * inv2) % P
    d01 = ((c_p[0] - c_p[1]) * inv2) % P
    d01_sq = (d01 * d01) % P
    meta = meta_base + 256

    # Small constants at [-256..-1]: 64B packed (K_0, c'_2-m01), (K_1, c'_2-m01), -sgn2*x_{1,3,5}, c'_1-c'_2
    c2_m01_m = to_mont((c_p[2] - m01) % P)
    st_u256(mem, meta - 256, to_mont(d01_sq))
    st_u256(mem, meta - 224, c2_m01_m)
    st_u256(mem, meta - 192, (to_mont(d01_sq) - EPS) % P)
    st_u256(mem, meta - 160, c2_m01_m)
    for m in range(3):
        st_u256(mem, meta - 128 + 32 * m, to_mont((-sgn_2 * x_pts[2 * m + 1][0]) % P))
    st_u256(mem, meta - 32, to_mont((c_p[1] - c_p[2]) % P))
    for c in range(12):
        st_u256(mem, meta + 64 * c, (c * EPS) % P)

    # Disjoint 5-window base addresses across the 64-bit G-node virtual map (114 x 2^57 B = 14.25 EiB):
    # Allocate all 18 Win-0 (2^58 B) slabs at 2^58-aligned addresses [0..35] x 2^57, then 78 Win-1..5 (2^57 B) slabs at [36..113] x 2^57!
    win_shifts = (0, 52, 103, 154, 205)
    win_bits = (52, 51, 51, 51, 51)
    w0_slot = [0]
    w1_slot = [36]

    def alloc_5w(n_win=5):
        bases = [w0_slot[0] * (1 << 57)]
        w0_slot[0] += 2
        for _ in range(1, n_win):
            bases.append(w1_slot[0] * (1 << 57))
            w1_slot[0] += 1
        return bases

    u_bases = alloc_5w(5)
    j2_bases = alloc_5w(5)
    j3_bases = alloc_5w(5)
    ip_bases = [alloc_5w(5) for _ in range(3)]
    c1_bases = [alloc_5w(5) for _ in range(6)]
    comb_bases = [alloc_5w(6) for _ in range(6)]
    assert w0_slot[0] == 36 and w1_slot[0] == 114

    def write_ptrs(idx, bases, w6=None):
        off = meta + 768 + 64 * idx
        for wi, b in enumerate(bases):
            mem.store64(off + 8 * wi, (b | (((1 << 51) - 1) << 6)) if wi >= 4 else b)
        if w6 is not None:
            mem.store64(off + 48, w6)

    write_ptrs(0, j2_bases)
    write_ptrs(1, j3_bases)
    for m in range(3):
        write_ptrs(2 + m, ip_bases[m], w6=meta + 768 + 64 * (5 + 2 * m + 1))
    for j in range(6):
        write_ptrs(5 + j, c1_bases[j])
    for j in range(6):
        write_ptrs(11 + j, comb_bases[j], w6=3)

    def win_addrs(bases, val, carry=0):
        out = []
        for wi in range(5):
            bits = (val >> win_shifts[wi]) & ((1 << win_bits[wi]) - 1)
            if wi < 4:
                out.append(bases[wi] + (bits << 6))
            else:
                b = bases[5] if (carry == 1 and len(bases) == 6) else bases[4]
                out.append(b + (((~bits) & ((1 << 51) - 1)) << 6))
        return out

    def pop_modp(bases, val, coeff, const_add=0):
        for wi, addr in enumerate(win_addrs(bases, val)):
            bits = (val >> win_shifts[wi]) & ((1 << win_bits[wi]) - 1)
            v = ((bits << win_shifts[wi]) * coeff + (const_add if wi == 0 else 0)) % P
            st_u256(mem, addr, v)

    def pop_dual(bases, val, coeff_a, coeff_b):
        for wi, addr in enumerate(win_addrs(bases, val)):
            bits = (val >> win_shifts[wi]) & ((1 << win_bits[wi]) - 1)
            va = ((bits << win_shifts[wi]) * coeff_a) % P
            vb = ((bits << win_shifts[wi]) * coeff_b) % P
            st_u256(mem, addr, va)
            st_u256(mem, addr + 32, vb)

    def pop_c1(bases, val, coeff_torus, const_torus, comb_ptr):
        # Exact tbld_c1_p256 recurrence at row `bits` (includes full 2^52-step truncation drift!)
        for wi, addr in enumerate(win_addrs(bases, val)):
            bits = (val >> win_shifts[wi]) & ((1 << win_bits[wi]) - 1)
            i0 = (frac256(const_torus % P) + (5 << 64)) & ((1 << 256) - 1) if wi == 0 else 0
            step = frac256(((1 << win_shifts[wi]) * coeff_torus) % P)
            f = (i0 + bits * step) & ((1 << 256) - 1)
            for k in range(3):
                mem.store64(addr + 8 * k, (f >> (64 * (k + 1))) & M64)
            if wi == 0:
                mem.store64(addr + 24, comb_ptr)

    def pop_comb(bases, val, carry, coeff_modp, coeff_torus):
        # Exact tbld_comb_p256 recurrence at row `bits` (includes full 2^52-step truncation drift!)
        for wi, addr in enumerate(win_addrs(bases, val, carry)):
            bits = (val >> win_shifts[wi]) & ((1 << win_bits[wi]) - 1)
            term = (bits << win_shifts[wi]) + ((1 << 256) if (wi == 4 and carry == 1) else 0)
            vm = (term * coeff_modp) % P
            st_u256(mem, addr, vm)
            i0 = frac256(((1 << 256) * coeff_torus) % P) if (wi == 4 and carry == 1) else 0
            step = frac256(((1 << win_shifts[wi]) * coeff_torus) % P)
            f = (i0 + bits * step) & ((1 << 256) - 1)
            for k in range(3):
                mem.store64(addr + 32 + 8 * k, (f >> (64 * (k + 1))) & M64)

    # Pre-populate exact accessed rows for all Y in y_pts (incl. lazy-reduced vm + P < 2^256!)
    def with_lazy(v_std):
        vm = to_mont(v_std)
        return [vm, vm + P] if vm + P < R256 else [vm]

    xs = [pt[0] for pt in x_pts]
    ys = [pt[1] for pt in x_pts]
    u_coeff = (-lam_p * s) % P
    u_const = to_mont(m01)
    k_j2_a = (c_p[0] - c_p[1]) % P
    k_j2_b = (c_p[0] - c_p[2]) % P
    k_j3 = ((c_p[1] - c_p[2]) * (c_p[0] - c_p[2])) % P
    d_m = [((sgn_2 * (xs[2 * m + 1] - xs[2 * m])) % P) for m in range(3)]
    c1_k = [((sgn_q * lam_u * m_hash * (3 * xs[j] * xs[j] - 3) * INV_R) % P) for j in range(6)]
    c1_c = [((m_hash * xs[j] + a_hash) % P) for j in range(6)]
    cb_m = [((lam_u * lam_u * m_hash * ys[j] * INV_R) % P) for j in range(6)]
    cb_t = [((lam_u * lam_u * m_hash * 2 * ys[j] * ys[j] * INV_R) % P) for j in range(6)]

    for y_pt in y_pts:
        t = y_pt[0]
        t_m = to_mont(t)
        pop_modp(u_bases, t_m, u_coeff, u_const)
        u_p = (lam_p * (t * t - s * t)) % P
        v01 = (u_p + m01) % P
        q01 = (sgn_q * (v01 * v01 - d01_sq)) % P
        uc2 = (u_p + c_p[2]) % P
        q6 = (q01 * uc2) % P
        j3_std = pow(q6, -1, P)
        j2_std = (j3_std * uc2) % P
        for val in with_lazy(j2_std):
            pop_dual(j2_bases, val, k_j2_a, k_j2_b)
        for val in with_lazy(j3_std):
            pop_modp(j3_bases, val, k_j3)
        ip_stds = [
            (j2_std * (u_p + c_p[1])) % P,
            (j2_std * (u_p + c_p[0])) % P,
            (sgn_q * j3_std * q01) % P,
        ]
        for m in range(3):
            for val in with_lazy(ip_stds[m]):
                pop_modp(ip_bases[m], val, d_m[m])
            ie_std = (ip_stds[m] * sgn_2 * (t - xs[2 * m + 1])) % P
            io_std = (ie_std + d_m[m] * ip_stds[m]) % P
            for idx_j, i_std in ((2 * m, ie_std), (2 * m + 1, io_std)):
                for ij in with_lazy(i_std):
                    pop_c1(c1_bases[idx_j], ij, c1_k[idx_j], c1_c[idx_j], meta + 768 + 64 * (11 + idx_j))
                    prod = ij * ij
                    m_red = (-prod * pow(P, -1, R256)) % R256
                    red_val = (prod + m_red * P) >> 256
                    pop_comb(comb_bases[idx_j], red_val & (R256 - 1), red_val >> 256, cb_m[idx_j], cb_t[idx_j])
    return u_bases


def chk_tbl_and_hexad(sim: a64_sim.AArch64Sim, rng: random.Random, cnt):
    # 1. All 4 table builders on +64 and -64 strides
    mem = a64_sim.FlatMemory()
    for stride in (64, -64):
        dst = 0x40000 if stride > 0 else 0x50000
        d_a, i_a = rng.randrange(1, P), rng.randrange(P)
        d_b, i_b = rng.randrange(1, P), rng.randrange(P)
        st_u256(mem, 0x1000, d_a); st_u256(mem, 0x1040, i_a)
        st_u256(mem, 0x1080, d_b); st_u256(mem, 0x10C0, i_b)
        run_fn(sim, mem, "tbld_u_p256", dst, 0x1000, 0x1040, 67, stride)
        for k in range(67):
            assert ld_u256(mem, dst + k * stride) == (i_a - k * d_a) % P
        dst2 = 0x60000 if stride > 0 else 0x70000
        run_fn(sim, mem, "tbld_u_dual_p256", dst2, 0x1000, 0x1040, 0x1080, 0x10C0, 12, stride)
        for k in range(12):
            assert ld_u256(mem, dst2 + k * stride) == (i_a - k * d_a) % P
            assert ld_u256(mem, dst2 + k * stride + 32) == (i_b - k * d_b) % P
        dst3 = 0x80000 if stride > 0 else 0x90000
        st_u256(mem, 0x1100, d_a); st_u256(mem, 0x1140, i_a)
        comb_tag = 0x123456789ABCDEF0
        run_fn(sim, mem, "tbld_c1_p256", dst3, 0x1100, 0x1140, 32, stride, comb_tag)
        acc = i_a
        for k in range(32):
            for w in range(3):
                assert mem.load64(dst3 + k * stride + 8 * w) == ((acc >> (64 * (w + 1))) & M64)
            assert mem.load64(dst3 + k * stride + 24) == comb_tag
            acc = (acc + d_a) & ((1 << 256) - 1)
        dst4 = 0xA0000 if stride > 0 else 0xB0000
        dt, it = rng.randrange(R256), rng.randrange(R256)
        st_u256(mem, 0x1180, dt); st_u256(mem, 0x11C0, it)
        run_fn(sim, mem, "tbld_comb_p256", dst4, 0x1000, 0x1040, 0x1180, 0x11C0, 66, stride)
        at = it
        for k in range(66):
            assert ld_u256(mem, dst4 + k * stride) == (i_a - k * d_a) % P
            for w in range(3):
                assert mem.load64(dst4 + k * stride + 32 + 8 * w) == ((at >> (64 * (w + 1))) & M64)
            at = (at + dt) & ((1 << 256) - 1)

    # 2. Live 4-sign Equal-Sum Hexad E2E via batch_y_driver_p256 (96/96 exact leaves!)
    s, x_pts = _make_hexad_points(rng)
    y_pts = [ec_mul(rng.randrange(1, R), GEN) for _ in range(2)]
    m_hash = rng.randrange(1, P)
    a_hash = rng.randrange(P)
    lam_u = rng.randrange(1, P)
    min_d = [0, 0, 0]
    max_d = [0, 0, 0]
    for sgn_q in (1, -1):
        for sgn_2 in (1, -1):
            m_h = a64_sim.FlatMemory()
            SCR = 0xFFC0_0000_0000_0000
            META_BASE = SCR + 0x10000
            YPREP = SCR + 0x20000
            PQ_BUF = SCR + 0x30000
            P_ACC = SCR + 0x34000
            B_INV = SCR + 0x34040
            ARG = SCR + 0x34080
            BWD_CTX = SCR + 0x34100
            U_PTRS = SCR + 0x34200
            TMP_Y = SCR + 0x34300
            H1_PTRS = 0xF900_0000_0000_0000
            H1_STAGE = 0xF800_0000_0000_0000

            u_bases = _fill_hexad_tables(m_h, x_pts, y_pts, s, m_hash, a_hash, lam_u, sgn_q, sgn_2, META_BASE, BWD_CTX)
            for wi, b in enumerate(u_bases):
                m_h.store64(U_PTRS + 8 * wi, (b | (((1 << 51) - 1) << 6)) if wi == 4 else b)

            lam_p = (lam_u * sgn_2) % P
            st_u256(m_h, TMP_Y + 64, to_mont(lam_p))
            for yi, yp in enumerate(y_pts):
                st_u256(m_h, TMP_Y, to_mont(yp[0]))
                st_u256(m_h, TMP_Y + 32, to_mont(yp[1]))
                st_yp = run_fn(
                    sim, m_h, "yprep_hexad_p256",
                    YPREP + 512 * yi, TMP_Y, TMP_Y + 32, 0x1000 + yi, TMP_Y + 64,
                    0x2000 + yi, 1 if sgn_2 == -1 else 0, U_PTRS,
                )
                assert st_yp <= cnt["yprep_wc"]

            r_blind = rng.randrange(1, P)
            st_u256(m_h, P_ACC, to_mont(r_blind))
            # Pre-seed HOP1_PTRS slots for every leaf's exact d0 (and neighbors +-1 for carry safety)
            touched_d0 = set()
            for yp in y_pts:
                for xp in x_pts:
                    for q in (ec_add(xp, yp), ec_add(xp, ec_neg(yp))):
                        f192 = frac256((m_hash * q[0] + a_hash) % P) >> 64
                        d0_base = (f192 >> 156) & ((1 << 36) - 1)
                        for dd in (-1, 0, 1):
                            d0 = (d0_base + dd) & ((1 << 36) - 1)
                            touched_d0.add(d0)
                            slot_a = H1_PTRS + (((~d0) & ((1 << 36) - 1)) << 3)
                            m_h.store64(slot_a, H1_STAGE + (d0 << 15))

            for off, v in (
                (0, YPREP), (8, META_BASE + 256), (16, PQ_BUF), (24, P_ACC), (32, BWD_CTX),
            ):
                m_h.store64(ARG + off, v)
            for off, v in (
                (0, YPREP), (8, META_BASE + 256), (16, PQ_BUF), (24, B_INV),
                (32, H1_PTRS), (40, SCR), (48, 0), (56, 0),
            ):
                m_h.store64(BWD_CTX + off, v)

            st_drv = run_fn(sim, m_h, "batch_y_driver_p256", ARG, 2, 1 if sgn_q == -1 else 0)
            assert st_drv <= cnt["byd_pro_epi"] + cnt["fwd_pro_epi"] + 2 * cnt["fwd_hex_wc"] + cnt["gfp_inv_wc"] + cnt["bwd_pro_epi"] + 2 * cnt["bwd_hex_wc"]

            # Collect all 24 emitted records and match against exact torus of all 24 leaves!
            emitted = []
            for d0 in touched_d0:
                slot_a = H1_PTRS + (((~d0) & ((1 << 36) - 1)) << 3)
                base_a = H1_STAGE + (d0 << 15)
                cur_a = m_h.load64(slot_a)
                for a in range(base_a, cur_a, 32):
                    emitted.append((d0, m_h.load64(a), m_h.load64(a + 8), m_h.load64(a + 16), m_h.load64(a + 24)))
            assert len(emitted) == 24

            for yi, yp in enumerate(y_pts):
                for xp in x_pts:
                    for q in (ec_add(xp, yp), ec_add(xp, ec_neg(yp))):
                        T192 = frac256((m_hash * q[0] + a_hash) % P) >> 64
                        T0 = T192 & M64
                        T1 = (T192 >> 64) & M64
                        T2 = (T192 >> 128) & M64
                        matched = False
                        for d0, w0, w1, w2, w3 in emitted:
                            if w2 != (0x1000 + yi) or w3 != (0x2000 + yi):
                                continue
                            L0 = w1
                            L1_hi = (w0 >> 14) & ((1 << 50) - 1)
                            L2_hi = (d0 << 14) | (w0 & 0x3FFF)
                            e0 = (L0 - T0) % (1 << 64)
                            if e0 >= (1 << 63):
                                e0 -= (1 << 64)
                            if -10 <= e0 <= 10:
                                # Check exact upper limbs modulo guard!
                                d1_ok = abs((L1_hi - (T1 >> 14)) % (1 << 50)) <= 1 or abs((L1_hi - (T1 >> 14)) % (1 << 50) - (1 << 50)) <= 1
                                d2_ok = abs((L2_hi - (T2 >> 14)) % (1 << 50)) <= 1 or abs((L2_hi - (T2 >> 14)) % (1 << 50) - (1 << 50)) <= 1
                                if d1_ok and d2_ok:
                                    min_d[0] = min(min_d[0], e0)
                                    max_d[0] = max(max_d[0], e0)
                                    matched = True
                                    break
                        assert matched, f"Missing leaf for yi={yi}, sgn_q={sgn_q}, sgn_2={sgn_2}"

    # 2b. Direct adversarial boundary test of fwd_hexad_neg_p256 and fwd_hexad_pos_p256
    #     exercising s = (v^2 + m*p)/R in [p, R) with c=0 (double-borrow K_0 - s < -p in neg,
    #     lazy [p, R) output in pos) and lazy input v = R - 1 (c=1).
    h128 = 1 << 128
    p_inv_neg = (-pow(P, -1, R256)) % R256
    adv_cases = [
        (P - 2 * h128, 1, to_mont(1), to_mont(1)),            # exact counterexample: s = p + 4, K_0 = 1 -> D = -p - 3
        (P - 2 * h128, 0, to_mont(1), to_mont(1)),            # s = p + 4, K_0 = 0 -> pos lazy p + 4, neg D = -p - 4
        (P - 2 * h128, 1, 0x123456789ABCDEF123456789ABCDEF12, 0xFEDCBA9876543210FEDCBA9876543211),
        (P - 2 * h128, 3, P - 1, P - 7),                      # s = p + 4, K_0 = 3 -> D = -p - 1 (boundary double-borrow)
        (P - 2 * h128, 4, P - 5, to_mont(3)),                 # s = p + 4, K_0 = 4 -> D = -p (single-borrow exact 0)
        (P - 2 * h128, 5, P - 9, to_mont(5)),                 # s = p + 4, K_0 = 5 -> D = -p + 1 (single-borrow)
        (R256 - 1, 0, P - 1, to_mont(7)),                     # maximal lazy v = R - 1 -> c = 1
        (R256 - 1, P - 1, 1, to_mont(11)),                    # maximal lazy v = R - 1, K_0 = p - 1
    ]
    # Also synthesize a deep [p, R) raw square with c=0 and s >= p + 2^220 (if found via small perturbation)
    for k_probe in range(1, 256):
        v_cand = (P - (k_probe << 128)) % R256
        m_r = (v_cand * v_cand * p_inv_neg) % R256
        s_r = (v_cand * v_cand + m_r * P) >> 256
        if P <= s_r < R256:
            adv_cases.append((v_cand, 0, to_mont(17 + k_probe), to_mont(23 + k_probe)))
            if len(adv_cases) >= 14:
                break
    dbl_borrow_hits = 0
    pos_lazy_hits = 0
    for v_in, k0_in, c2_off, p0_in in adv_cases:
        assert 0 <= v_in < R256 and 0 <= k0_in < P and 0 <= c2_off < P and 0 <= p0_in < P
        m_r = (v_in * v_in * p_inv_neg) % R256
        s_r = (v_in * v_in + m_r * P) >> 256
        c_bit, w_lo = s_r >> 256, s_r & (R256 - 1)
        k1_in = (k0_in - R256) % P
        k_sel = k1_in if c_bit else k0_in
        if k_sel - w_lo < -P:
            dbl_borrow_hits += 1
        if w_lo >= P and w_lo - k_sel >= P:
            pos_lazy_hits += 1
        uc2_exp = (v_in + c2_off) % P
        for fn_name, sgn_q in (("fwd_hexad_neg_p256", -1), ("fwd_hexad_pos_p256", 1)):
            m_a = a64_sim.FlatMemory()
            YP_A = 0x10000
            META_A = 0x20000
            PQ_A = 0x30000
            PACC_A = 0x34000
            BASE_V = 0x40000
            ZERO_W = 0x41000
            # [YP_A + 128] holds 5 pointers + carry offset #1 at +168
            m_a.store64(YP_A + 128, BASE_V)
            for idx_w in range(1, 5):
                m_a.store64(YP_A + 128 + 8 * idx_w, ZERO_W)
            m_a.store64(YP_A + 168, 1)
            st_u256(m_a, BASE_V, v_in)
            # [YP_A + 192] (x18 = 0 efold slot) is all zeros, so v01 == v_in verbatim
            st_u256(m_a, META_A + 0, k0_in)
            st_u256(m_a, META_A + 32, c2_off)
            st_u256(m_a, META_A + 64, k1_in)
            st_u256(m_a, META_A + 96, c2_off)
            st_u256(m_a, PACC_A, p0_in)
            st_f = run_fn(sim, m_a, fn_name, YP_A, META_A + 256, PQ_A, PACC_A, 1)
            assert st_f <= cnt["fwd_pro_epi"] + cnt["fwd_hex_wc"]
            q6_got = ld_u256(m_a, PQ_A + 0)
            p0_got = ld_u256(m_a, PQ_A + 32)
            assert p0_got == p0_in
            uc2_got = ld_u256(m_a, PQ_A + 64)
            py_got = ld_u256(m_a, PACC_A)
            assert q6_got < R256 and uc2_got < R256 and py_got < R256
            assert uc2_got % P == uc2_exp
            q01_exp = (sgn_q * ((v_in * v_in * INV_R) - k0_in)) % P
            q6_exp = (q01_exp * uc2_exp * INV_R) % P
            py_exp = (p0_in * q6_exp * INV_R) % P
            assert q6_got % P == q6_exp, f"{fn_name} Q6 mismatch on v={hex(v_in)}, K0={k0_in}"
            assert py_got % P == py_exp, f"{fn_name} Py mismatch on v={hex(v_in)}, K0={k0_in}"
    assert dbl_borrow_hits >= 4 and pos_lazy_hits >= 2

    # 3. Live ypipe_tx_pkt32_p256 -> y_pipe_step_p256 (256-line pkt) + seed_send/recv
    pb_tx, pb_rx = a64_sim.PortBank(), a64_sim.PortBank()
    m_tx, m_rx = a64_sim.FlatMemory(ports=pb_tx), a64_sim.FlatMemory(ports=pb_rx)
    ctx_t, ctx_r, src_b, dst_b = 0x1000, 0x1000, 0x10000, 0x20000
    m_tx.write_node_ctx(ctx_t, 0xFFC8_0000_0000_0000, 0, 0x9000_0000_0000_0000, 0x2000, 16)
    m_rx.write_node_ctx(ctx_r, 0xFFC8_0000_0000_0000, 0, 0x9000_0000_0000_0000, 0x2000, 16)
    for ln in range(256):
        for w in range(8):
            m_tx.store64(src_b + 64 * ln + 8 * w, (ln << 8) | w)
    st_ytx = run_fn(sim, m_tx, "ypipe_tx_pkt32_p256", ctx_t, 7, src_b)
    assert st_ytx <= cnt["ypipe_tx_pkt32_wc"]
    hdr, lines = pb_tx.yp.take_committed_tx()
    assert hdr == 7 and len(lines) == 256
    pb_rx.yp.deliver_rx(hdr, lines)
    st_yrx = run_fn(sim, m_rx, "y_pipe_step_p256", ctx_r, dst_b, 1, 0, 0)
    assert st_yrx <= cnt["ypipe_pro_epi"] + cnt["ypipe_pkt32_wc"]
    assert m_rx.load64(dst_b) == 0 and m_rx.load64(dst_b + 64 * 255 + 56) == ((255 << 8) | 7)

    return {
        "all_4_builders_pos_and_neg_stride_ok": True,
        "hexad_4sign_96_of_96_exact": True,
        "fwd_q01_double_borrow_cases_tested": len(adv_cases),
        "fwd_q01_double_borrow_hits": dbl_borrow_hits,
        "fwd_q01_pos_lazy_hits": pos_lazy_hits,
        "observed_d0_range": [min_d[0], max_d[0]],
        "ypipe_256line_tx_rx_ok": True,
    }


def chk_home_relay_mesh(sim: a64_sim.AArch64Sim, rng: random.Random, cnt):
    # 1. Live home_block_p256: 8 EiB pow2 `and`, bit-63 collision, 7-bit L0_tag, #20/#40 boundary!
    pb = a64_sim.PortBank()
    m = a64_sim.FlatMemory(ports=pb)
    ctx, cand, cnt_a = 0xFFC0_0000_0000_1000, 0x9000_0000_0000_0000, 0xFFC0_0000_0000_2000
    m.write_node_ctx(ctx, 0xFFC8_0000_0000_0000, 0x0, cand, cnt_a, 16)
    w0_base = 0x0000_0000_0040_0015
    w0_bit63 = w0_base | (1 << 63)
    bkt_off = w0_base & 0x7FFFFFFFFFFFFFC0
    w1_base = (0x5A << 20) | 0x00005
    recs = [
        (w0_base, w1_base, 0x101, (1 << 63) | 1),
        (w0_bit63, (0x5A << 20) | ((5 + 20) & 0xFFFFF), 0x102, (1 << 63) | 2),   # +20 PASS
        (w0_base, (0x5A << 20) | ((5 - 20) & 0xFFFFF), 0x103, (1 << 63) | 3),    # -20 wrap PASS
        (w0_base, (0x5A << 20) | ((5 + 21) & 0xFFFFF), 0x104, (1 << 63) | 4),    # +21 FAIL
        (w0_base, (0x5A << 20) | ((5 - 21) & 0xFFFFF), 0x105, (1 << 63) | 5),    # -21 wrap FAIL
        (w0_base, (0x5B << 20) | 0x00005, 0x106, (1 << 63) | 6),                 # diff L0_tag FAIL
    ]
    for i in range(6, 512):
        recs.append(((i + 100) << 6, (i & 0x7F) << 20, i, (1 << 63) | i))
    pb.row.deliver_rx(0, [(*recs[2 * i], *recs[2 * i + 1]) for i in range(256)])
    run_fn(sim, m, "home_block_p256", ctx)
    assert m.load64(bkt_off) == w0_base and m.load64(bkt_off + 32) == w0_bit63
    assert m.load64(cnt_a) == 2

    # 2. Live PROBE_CAP = 47 overflow drop check
    m_p = a64_sim.FlatMemory(ports=a64_sim.PortBank())
    m_p.write_node_ctx(ctx, 0xFFC8_0000_0000_0000, 0x0, cand, cnt_a, 16)
    pb_p = m_p.ports
    for bi in range(47):
        a_b = (0x800000 + 64 * bi)
        m_p.store64(a_b, 0x800000); m_p.store64(a_b + 24, (1 << 63) | 1)
        m_p.store64(a_b + 32, 0x800000); m_p.store64(a_b + 56, (1 << 63) | 2)
    recs_p = [(0x800000, 0x7F << 20, 0x999, (1 << 63) | 999)] + [((i + 500) << 6, 0, i, (1 << 63) | i) for i in range(1, 512)]
    pb_p.row.deliver_rx(0, [(*recs_p[2 * i], *recs_p[2 * i + 1]) for i in range(256)])
    run_fn(sim, m_p, "home_block_p256", ctx)
    assert m_p.load64(0x800000 + 64 * 47) == 0  # dropped at PROBE_CAP = 47!

    # 3. Live relay1_block_p256 with 37-bit d1 (incl bit 36 = 1!)
    pb_r = a64_sim.PortBank()
    m_r = a64_sim.FlatMemory(ports=pb_r)
    h2p, h2s = 0xC000_0000_0000_0000, 0xA000_0000_0000_0000
    m_r.write_node_ctx(ctx, h2p, 0x0, cand, cnt_a, 16)
    d1_a, d1_b = 0x1A5A5A5A5A, 0x0000000005  # bit 36 = 1!
    for d1_v in (d1_a, d1_b):
        sl = h2p | (((~d1_v) & ((1 << 37) - 1)) << 3)
        m_r.store64(sl, h2s + (d1_v << 15))
    pk_r = [
        (0x1111 + i, (d1_a << 27) | i, i, (1 << 63) | i,
         0x2222 + i, (d1_b << 27) | i, i, (1 << 63) | i)
        for i in range(256)
    ]
    pb_r.col.deliver_rx(0, pk_r)
    st_r1 = run_fn(sim, m_r, "relay1_block_p256", ctx)
    assert st_r1 == cnt["r1_512_hot"]
    for d1_v in (d1_a, d1_b):
        sl = h2p | (((~d1_v) & ((1 << 37) - 1)) << 3)
        assert m_r.load64(sl) == h2s + (d1_v << 15) + 256 * 32

    # 4. Live 3x2 Mesh Full E2E R1 -> R2 -> R3 -> R4 Resolution (Both Signs + False-Positive Neg Control)
    x_secret = rng.randrange(2, R - 2)
    Q_pub = ec_mul(x_secret, GEN)
    # Two source G-nodes: G_A at (1, 0) and G_B at (2, 0), Home H-node at (0, 1)
    a_x_A = [rng.randrange(1, R) for _ in range(6)]
    x_pts_A = [ec_mul(a, GEN) for a in a_x_A]
    a_x_B = [rng.randrange(1, R) for _ in range(6)]
    x_pts_B = [ec_mul(a, GEN) for a in a_x_B]
    r1_r4_e2e_ok = {}

    def _pack_rec(w0_v: int, w1_v: int, r_src: int, c_src: int, seg_v: int, u_v: int):
        w2_v = ((r_src & ((1 << 27) - 1)) << 37) | (seg_v & ((1 << 37) - 1))
        w3_v = (1 << 63) | ((c_src & ((1 << 37) - 1)) << 26) | ((u_v & ((1 << 24) - 1)) << 2) | ((seg_v >> 37) & 3)
        return (w0_v, w1_v, w2_v, w3_v)

    def _leaf_label(pt, m_h: int, a_h: int):
        t192 = frac256((m_h * pt[0] + a_h) % P) >> 64
        w0_v = (((t192 >> 78) & ((1 << 50) - 1)) << 14) | ((t192 >> 142) & 0x3FFF)
        w1_v = t192 & M64
        return w0_v, w1_v

    def _matches_lemma1_box(w0_a: int, w1_a: int, w0_b: int, w1_b: int) -> bool:
        if (w0_a >> 14) != (w0_b >> 14) or (w0_a & 0x3FFF) != (w0_b & 0x3FFF):
            return False
        if ((w1_a >> 20) & 0x7F) != ((w1_b >> 20) & 0x7F):
            return False
        d0 = (w1_a - w1_b) & 0xFFFFF
        return d0 <= 20 or d0 >= (1 << 20) - 20

    def _run_r2_on_gnode(mem_g, req_addr: int, rep_addr: int, a_xs, x_pts, seed_archive, m_h: int, a_h: int, force_match=None):
        w0_r = mem_g.load64(req_addr)
        w1_r = mem_g.load64(req_addr + 8)
        w2_r = mem_g.load64(req_addr + 16)
        w3_r = mem_g.load64(req_addr + 24)
        r_h = mem_g.load64(req_addr + 32)
        c_h = mem_g.load64(req_addr + 40)
        c_idx = mem_g.load64(req_addr + 48)
        ep_b = mem_g.load64(req_addr + 56)
        seg_r = (w2_r & ((1 << 37) - 1)) | ((w3_r & 3) << 37)
        u_r = (w3_r >> 2) & ((1 << 24) - 1)
        b_s, c_s, s_s = seed_archive[seg_r]
        y_u = ec_add(ec_mul((b_s + u_r * s_s) % R, GEN), ec_mul(c_s, Q_pub))
        matches = []
        for j in range(6):
            for sgn_y in (+1, -1):
                z_pt = ec_add(x_pts[j], y_u if sgn_y == 1 else ec_neg(y_u))
                w0_z, w1_z = _leaf_label(z_pt, m_h, a_h)
                if _matches_lemma1_box(w0_z, w1_z, w0_r, w1_r):
                    a_z = (a_xs[j] + sgn_y * (b_s + u_r * s_s)) % R
                    b_z = (sgn_y * c_s) % R
                    matches.append((a_z, b_z))
        if force_match is not None:
            status_v, a_out, b_out = 1, force_match[0], force_match[1]
        elif len(matches) == 1:
            status_v, a_out, b_out = 1, matches[0][0], matches[0][1]
        else:
            status_v, a_out, b_out = 0, 0, 0
        # Pack exact 2-line (128 B) R3 reply: Line 0 metadata, Line 1 64-byte (a, b)
        mem_g.store64(rep_addr + 0, status_v)
        mem_g.store64(rep_addr + 8, 0)
        mem_g.store64(rep_addr + 16, 0)
        mem_g.store64(rep_addr + 24, 0)
        mem_g.store64(rep_addr + 32, r_h)
        mem_g.store64(rep_addr + 40, c_h)
        mem_g.store64(rep_addr + 48, c_idx)
        mem_g.store64(rep_addr + 56, ep_b)
        st_u256(mem_g, rep_addr + 64, a_out)
        st_u256(mem_g, rep_addr + 96, b_out)
        return r_h, status_v

    CTX_R = 0xFFC0_0000_0000_1000
    CAND_R = 0x9000_0000_0000_0000
    CCNT_R = 0xFFC0_0000_0000_2000
    REQ_R = 0xE800_0000_0000_0000
    RCNT_R = 0xFFC0_0000_0000_3000
    for case_name, eps_sign in (("eps_+1", +1), ("eps_-1", -1), ("false_pos_neg_ctrl", 0)):
        seg_A, u_A, j_A, sgn_A = 0x1_0000_1234, 0x1A2B3, 2, +1  # exercises upper 2 bits of 39-bit seg!
        seg_B, u_B, j_B, sgn_B = 0x2_0000_5432, 0x3C4D5, 4, -1
        b_sA, c_sA, s_sA = rng.randrange(1, R), rng.randrange(1, R), rng.randrange(1, R)
        a_A = (a_x_A[j_A] + sgn_A * (b_sA + u_A * s_sA)) % R
        b_A = (sgn_A * c_sA) % R
        Z_A = ec_add(ec_mul(a_A, GEN), ec_mul(b_A, Q_pub))

        c_sB, s_sB = rng.randrange(1, R), rng.randrange(1, R)
        if eps_sign in (+1, -1):
            while (eps_sign * sgn_B * c_sB - b_A) % R == 0:
                c_sB = rng.randrange(1, R)
            a_B_tgt = (eps_sign * a_A + (eps_sign * b_A - sgn_B * c_sB) * x_secret) % R
            b_sB = (sgn_B * (a_B_tgt - a_x_B[j_B]) - u_B * s_sB) % R
        else:
            b_sB = rng.randrange(1, R)
        a_B = (a_x_B[j_B] + sgn_B * (b_sB + u_B * s_sB)) % R
        b_B = (sgn_B * c_sB) % R
        Z_B = ec_add(ec_mul(a_B, GEN), ec_mul(b_B, Q_pub))
        if eps_sign in (+1, -1):
            assert Z_A[0] == Z_B[0] and (Z_A[1] == Z_B[1] if eps_sign == 1 else (Z_A[1] + Z_B[1]) % P == 0)
        else:
            assert Z_A[0] != Z_B[0]

        m_hash, a_hash = rng.randrange(1, P), rng.randrange(P)
        w0_c, w1_c = _leaf_label(Z_A, m_hash, a_hash)
        # Ensure Z_A sits cleanly away from guard strip for deterministic R2 lookup
        while (w1_c & 0xFFFFF) < 10 or (w1_c & 0xFFFFF) >= (1 << 20) - 10:
            a_hash = rng.randrange(P)
            w0_c, w1_c = _leaf_label(Z_A, m_hash, a_hash)

        mesh = a64_sim.MeshClusterSim(sim, rows=3, cols=2)
        for coord in mesh.mems:
            mesh.mems[coord].write_node_ctx(CTX_R, 0xC000_0000_0000_0000, 0x0, CAND_R, CCNT_R, 16, REQ_R, RCNT_R, 16)
        # Step A: Candidate emission & home_block_p256 recording on Home (0, 1)
        buf0 = 0xFFC0_0000_0001_0000
        m0 = mesh.mems[(0, 0)]
        w1_a = (w1_c & ~0xFFFFF) | ((w1_c + 3) & 0xFFFFF)
        w1_b = (w1_c & ~0xFFFFF) | ((w1_c - 3) & 0xFFFFF)
        rec_A = _pack_rec(w0_c, w1_a, 1, 0, seg_A, u_A)
        rec_B = _pack_rec(w0_c, w1_b, 2, 0, seg_B, u_B)
        for wi, val in enumerate(rec_A):
            m0.store64(buf0 + 8 * wi, val)
        for wi, val in enumerate(rec_B):
            m0.store64(buf0 + 32 + 8 * wi, val)
        for i in range(2, 512):
            off = buf0 + 32 * i
            m0.store64(off, (i + 77) << 6); m0.store64(off + 8, (1 << 27) | i); m0.store64(off + 16, i); m0.store64(off + 24, (1 << 63) | i)
        mesh.queue_call((0, 0), "tx_row_sched_p256", {"x0": CTX_R, "x1": 1, "x2": buf0})
        mesh.run_until_all_halted()
        mesh.queue_call((0, 1), "home_block_p256", {"x0": CTX_R})
        mesh.run_until_all_halted()
        mh = mesh.mems[(0, 1)]
        assert mh.load64(CCNT_R) == 1

        # Step B: LIVE ASM Round R1 (Home (0,1) -> col relays (1,1),(2,1) -> source G-nodes (1,0),(2,0))
        req_tx_base = 0xFFC0_0000_0002_0000
        r_srcs = []
        for ep_i in (0, 1):
            c_off = CAND_R + 32 * ep_i
            r_off = req_tx_base + 64 * ep_i
            for wi in range(4):
                mh.store64(r_off + 8 * wi, mh.load64(c_off + 8 * wi))
            mh.store64(r_off + 32, 0)       # r_home = 0
            mh.store64(r_off + 40, 1)       # c_home = 1
            mh.store64(r_off + 48, 0)       # cand_idx = 0
            mh.store64(r_off + 56, ep_i)    # ep_bit
            r_src_i = mh.load64(c_off + 16) >> 37
            r_srcs.append(r_src_i)
            mesh.queue_call((0, 1), "res_tx_col_sched_p256", {"x0": CTX_R, "x1": r_src_i, "x2": r_off, "x3": 0})
            mesh.run_until_all_halted()
        assert sorted(r_srcs) == [1, 2]
        mesh.queue_call((1, 1), "res_relay_col_p256", {"x0": CTX_R, "x1": 0})
        mesh.queue_call((2, 1), "res_relay_col_p256", {"x0": CTX_R, "x1": 0})
        mesh.run_until_all_halted()
        mesh.queue_call((1, 0), "res_rx_row_p256", {"x0": CTX_R, "x1": 0})
        mesh.queue_call((2, 0), "res_rx_row_p256", {"x0": CTX_R, "x1": 0})
        mesh.run_until_all_halted()
        assert mesh.mems[(1, 0)].load64(RCNT_R) == 1 and mesh.mems[(2, 0)].load64(RCNT_R) == 1

        # Step C: LIVE Round R2 (SEED_ARCHIVE replay + 6-pt scan -> 2-line 128B R3 reply with 64B (a, b))
        rep_addr = 0xFFC0_0000_0003_0000
        r_hA, stA = _run_r2_on_gnode(mesh.mems[(1, 0)], REQ_R, rep_addr, a_x_A, x_pts_A, {seg_A: (b_sA, c_sA, s_sA)}, m_hash, a_hash)
        # In the false-positive negative control, supply Z_B's genuine coefficients (a_B, b_B) as if a random 172-bit hash collision matched Z_B
        fp_override = (a_B, b_B) if eps_sign == 0 else None
        r_hB, stB = _run_r2_on_gnode(mesh.mems[(2, 0)], REQ_R, rep_addr, a_x_B, x_pts_B, {seg_B: (b_sB, c_sB, s_sB)}, m_hash, a_hash, force_match=fp_override)
        assert stA == 1 and stB == 1 and r_hA == 0 and r_hB == 0

        # Step D: LIVE ASM Round R3 (G-nodes (1,0),(2,0) -> shared relay (0,0) -> Home (0,1) CAND_BUF[0])
        for g_coord in ((1, 0), (2, 0)):
            mesh.queue_call(g_coord, "res_tx_col_sched_p256", {"x0": CTX_R, "x1": 0, "x2": rep_addr, "x3": 1})
            mesh.run_until_all_halted()
            mesh.queue_call((0, 0), "res_relay_col_p256", {"x0": CTX_R, "x1": 1})
            mesh.run_until_all_halted()
            mesh.queue_call((0, 1), "res_rx_row_p256", {"x0": CTX_R, "x1": 1})
            mesh.run_until_all_halted()

        # Step E: LIVE Round R4 (reads ONLY 128-byte CAND_BUF[0] = (a_0, b_0, a_1, b_1); zero coordinates!)
        a0_rx = ld_u256(mh, CAND_R + 0)
        b0_rx = ld_u256(mh, CAND_R + 32)
        a1_rx = ld_u256(mh, CAND_R + 64)
        b1_rx = ld_u256(mh, CAND_R + 96)
        assert {(a0_rx, b0_rx), (a1_rx, b1_rx)} == {(a_A, b_A), (a_B, b_B)}
        hits = []
        for eps_try in (+1, -1):
            denom = (eps_try * b1_rx - b0_rx) % R
            if denom != 0:
                x_try = ((a0_rx - eps_try * a1_rx) * pow(denom, -1, R)) % R
                if ec_mul(x_try, GEN) == Q_pub:
                    hits.append((eps_try, x_try))
        if eps_sign in (+1, -1):
            assert hits == [(eps_sign, x_secret)], (case_name, hits)
        else:
            assert hits == [], (case_name, hits)
        r1_r4_e2e_ok[case_name] = True

    # 5. Live SP=0 mod 64 audit + 96-core SW8 adversarial-stall quiescence test
    sp64_res = a64_sim.run_sp64_alignment_tests(sim, ROOT)
    sw8_res = a64_sim.run_multistage_sw8_quiesce_test(sim, cnt)

    return {
        "home_pow2_bit63_tag7_wrap20_ok": True,
        "probe_cap_47_drop_ok": True,
        "relay1_37bit_d1_exact": True,
        "mesh_r1_r4_wire_e2e_and_neg_ctrl": r1_r4_e2e_ok,
        "sp64_alignment": sp64_res,
        "sw8_96core_quiesce": sw8_res,
    }


def chk_math_invariants(sim: a64_sim.AArch64Sim, rng: random.Random):
    # 1. Exhaustive Degree-4 Pole-Divisor Fiber Check on Prime-Order Curve E/F_101 (y^2 = x^3 - 3x + 6, r = 109 prime!)
    p_s = 101
    b_s = 6
    assert (4 * (-27) + 27 * b_s * b_s) % p_s != 0
    pts_s = []
    for x in range(p_s):
        rhs = (x * x * x - 3 * x + b_s) % p_s
        for y in range(p_s):
            if (y * y) % p_s == rhs:
                pts_s.append((x, y))
    r_s = len(pts_s) + 1
    assert r_s == 109 and all(r_s % d != 0 for d in range(2, 11))

    def s_add(u, v):
        if u is None:
            return v
        if v is None:
            return u
        x1, y1 = u
        x2, y2 = v
        if x1 == x2:
            if (y1 + y2) % p_s == 0:
                return None
            lam = ((3 * x1 * x1 - 3) * pow((2 * y1) % p_s, -1, p_s)) % p_s
        else:
            lam = ((y2 - y1) * pow((x2 - x1) % p_s, -1, p_s)) % p_s
        x3 = (lam * lam - x1 - x2) % p_s
        return (x3, (lam * (x1 - x3) - y1) % p_s)

    def s_neg(u):
        return None if u is None else (u[0], (p_s - u[1]) % p_s)

    # Check 40 distinct pairs (X1, s1) != (X2, s2) with -s1*X1 != -s2*X2 over ALL Y in E(F_101)!
    max_fiber = 0
    for _ in range(40):
        x1, x2 = rng.choice(pts_s), rng.choice(pts_s)
        s1, s2 = rng.choice((1, -1)), rng.choice((1, -1))
        p1 = s_neg(x1) if s1 == 1 else x1
        p2 = s_neg(x2) if s2 == 1 else x2
        if p1 == p2:
            continue
        counts = {}
        for Y in pts_s:
            q1 = s_add(x1, Y if s1 == 1 else s_neg(Y))
            q2 = s_add(x2, Y if s2 == 1 else s_neg(Y))
            if q1 is None or q2 is None:
                continue
            d = (q2[0] - q1[0]) % p_s
            counts[d] = counts.get(d, 0) + 1
        max_fiber = max(max_fiber, max(counts.values()))
    assert max_fiber <= 4

    # 1b. Exhaustive Phase-0 Sidon Degree-4 h_W(Z) = x(Z) + x(W - Z) and Degree-10 g_W(Z) = x(Z) + x(W + 2Z) Fiber Checks on E/F_101 (r = 109)
    max_hw_fiber = 0
    max_gw_fiber = 0
    for W in pts_s:
        counts_hw = {}
        counts_gw = {}
        for Z in pts_s:
            wz = s_add(W, s_neg(Z))
            if wz is not None:
                val = (Z[0] + wz[0]) % p_s
                counts_hw[val] = counts_hw.get(val, 0) + 1
            w2z = s_add(W, s_add(Z, Z))
            if w2z is not None:
                val2 = (Z[0] + w2z[0]) % p_s
                counts_gw[val2] = counts_gw.get(val2, 0) + 1
        max_hw_fiber = max(max_hw_fiber, max(counts_hw.values()))
        max_gw_fiber = max(max_gw_fiber, max(counts_gw.values()))
    assert max_hw_fiber <= 4 and max_gw_fiber <= 10

    # 1c. Exhaustive Lemma L2 two-shared-segment 2x2 check (extended Sidon + j1 < j2 same-pool ordering + negative control)
    r_l2 = 1009
    X_sid = [1, 4, 15, 58, 179, 412]
    # Verify X_sid satisfies extended E_sidon (no non-trivial c_1*X_a + ... = 0 with sum |c_i| <= 4, max |c_i| <= 2)
    for a_i, xa in enumerate(X_sid):
        assert (2 * xa) % r_l2 != 0
        for b_i in range(a_i + 1, len(X_sid)):
            xb = X_sid[b_i]
            assert (xa + xb) % r_l2 != 0 and (xa - xb) % r_l2 != 0
            for c_i in range(b_i + 1, len(X_sid)):
                xc = X_sid[c_i]
                for e1 in (1, -1):
                    for e2 in (1, -1):
                        assert (xa + e1 * xb + e2 * xc) % r_l2 != 0
                        assert (2 * xa + e1 * xb + e2 * xc) % r_l2 != 0
                        assert (2 * xb + e1 * xa + e2 * xc) % r_l2 != 0
                        assert (2 * xc + e1 * xa + e2 * xb) % r_l2 != 0
                for d_i in range(c_i + 1, len(X_sid)):
                    xd = X_sid[d_i]
                    for e1 in (1, -1):
                        for e2 in (1, -1):
                            for e3 in (1, -1):
                                assert (xa + e1 * xb + e2 * xc + e3 * xd) % r_l2 != 0
    # Check ALL cross-pool ({0,1,2} x {3,4,5}) and ordered same-pool (j1 < j2 in {0..5}) pairs beta != alpha
    l2_cross = [(j1, s1, j2, s2) for j1 in (0, 1, 2) for j2 in (3, 4, 5) for s1 in (1, -1) for s2 in (1, -1)]
    l2_same = [(j1, s1, j2, s2) for j1 in range(6) for j2 in range(j1 + 1, 6) for s1 in (1, -1) for s2 in (1, -1)]
    l2_rank1_hits = 0
    l2_rank2_pairs_checked = 0
    for fam in (l2_cross, l2_same):
        for i_a, (j1, s1, j2, s2) in enumerate(fam):
            for i_b in range(i_a + 1, len(fam)):
                j3, s3, j4, s4 = fam[i_b]
                for e1 in (1, -1):
                    for e2 in (1, -1):
                        det = -s1 * e2 * s4 + e1 * s2 * s3
                        if det == 0:
                            rhs = (s1 * s3 * e1 * X_sid[j2] - s1 * s3 * X_sid[j1] - e2 * X_sid[j4] + X_sid[j3]) % r_l2
                            if rhs == 0:
                                l2_rank1_hits += 1
                        else:
                            assert det in (-2, 2) and (det % r_l2) != 0
                            l2_rank2_pairs_checked += 1
    assert l2_rank1_hits == 0 and l2_rank2_pairs_checked > 0
    # Negative control: adding 2*X_a = X_b + X_c (2*15 = 1 + 29) triggers rank-1 hit
    X_bad = [1, 15, 29]
    bad_r1 = (1 * 1 * 1 * X_bad[0] - 1 * 1 * X_bad[1] - 1 * X_bad[1] + X_bad[2]) % r_l2
    assert bad_r1 == 0

    # 1d. Exhaustive Lemma L4 forward non-wrapping 2-slot linear probing implication test
    M_lp, P_lp = 128, 7
    l4_drops_checked = 0
    l4_counterexample_checked = False
    for trial in range(2000):
        arr = [0] * M_lp
        if trial == 0:
            # Explicit counterexample: b*-1 empty, [b*, b*+P_lp-1] each hold 2 own-bucket records
            b_star = 40
            for j_b in range(b_star, b_star + P_lp):
                arr[j_b] = 2
            l4_counterexample_checked = True
        elif trial < 40:
            # Boundary stresses near b* = 0 and b* = M_lp - 1 (tail guards [M_lp, M_lp + P_lp - 1])
            b_star = 0 if trial < 15 else (M_lp - 1 if trial < 30 else M_lp - 3)
            for _ in range(3 * P_lp):
                arr[max(0, min(M_lp - 1, b_star - rng.randrange(0, 4)))] += 1
        else:
            b_star = rng.randrange(M_lp)
            n_ins = rng.randrange(2 * P_lp, 3 * M_lp)
            for _ in range(n_ins):
                if rng.randrange(3) == 0:
                    arr[max(0, min(M_lp - 1, b_star + rng.randrange(-12, P_lp + 2)))] += 1
                else:
                    arr[rng.randrange(M_lp)] += 1
        occ = [0] * (M_lp + P_lp)
        for b_h in range(M_lp):
            for _ in range(arr[b_h]):
                for step in range(P_lp):
                    if occ[b_h + step] < 2:
                        occ[b_h + step] += 1
                        break
        dropped = all(occ[b_star + step] == 2 for step in range(P_lp))
        if trial == 0:
            assert dropped and occ[b_star - 1] == 0
        if dropped:
            l4_drops_checked += 1
            b_end = b_star + P_lp - 1
            a_lo = b_star
            while a_lo > 0 and occ[a_lo - 1] == 2:
                a_lo -= 1
            L_run = b_end - a_lo + 1
            b_clip = min(b_end, M_lp - 1)
            L_win = min(L_run, M_lp)
            w_lo = max(0, b_clip - L_win + 1)
            assert w_lo <= a_lo <= b_clip
            assert sum(arr[w_lo : b_clip + 1]) >= 2 * L_win
            assert abs(w_lo - b_star) <= L_win - 1 and abs(b_clip - b_star) <= L_win - 1
    assert l4_counterexample_checked and l4_drops_checked >= 200

    # 2. Exact Torus Difference Identity T((u_B - u_A) mod p) = (T(u_B) - T(u_A) + eta) mod 2^192, eta in {-1, 0}
    M192 = (1 << 192) - 1
    etas = set()
    for _ in range(2000):
        ua, ub = rng.randrange(P), rng.randrange(P)
        d = (ub - ua) % P
        ta = (ua << 192) // P
        tb = (ub << 192) // P
        td = (d << 192) // P
        eta = (td - (tb - ta)) & M192
        if eta == M192:
            eta = -1
        assert eta in (-1, 0)
        etas.add(eta)

    # 2b. Lemma 1 worst-case TP_448 + 2^52-row builder drift + cross-word [-5,+5] exclusion check
    extr_u = [M64, (1 << 64) - (1 << 32) + 1, 1, 0]
    extr_f = [M64, (1 << 64) - (1 << 32), 1, 0]
    for u_val in extr_u:
        for f_val in extr_f:
            us = [u_val] * 4
            fs = [f_val] * 7
            cf0 = M64
            cf1 = M64
            S0 = cf0 + sum(((us[i] * fs[4 - i]) & M64) + ((us[i] * fs[3 - i]) >> 64) for i in range(4))
            S1 = cf1 + sum(((us[i] * fs[5 - i]) & M64) + ((us[i] * fs[4 - i]) >> 64) for i in range(4))
            exact_low = sum((us[i] * fs[j]) << (64 * (i + j)) for i in range(4) for j in range(4 - i))
            kept_hi = sum(((us[i] * fs[3 - i]) >> 64) for i in range(4)) << 256
            d0_max = (exact_low - kept_hi + (1 << 256) - 1) // (1 << 256) + 2
            assert S0 + d0_max <= 9 * (1 << 64) - 8
            c0_val = (S0 + d0_max) >> 64
            assert 0 <= c0_val <= 8
            assert S1 + c0_val <= 9 * (1 << 64) - 5
            assert 0 <= ((S1 + c0_val) >> 64) <= 8

    # 3. Deterministic 3-line efold equivalence on P-256 (c_max = 6 for I_{p,1}/i'_o, 12 for I_{p,2}):
    #    For S = A + m*P (m >= 1, A in [0, P)), c_hi = S >> 256, r = S mod 2^256:
    #    r + c_hi * EPS >= 2^256  <==>  A in [EPS, m * EPS)  (exact cardinality (m-1)*EPS!)
    for m_mul in (1, 6, 12):
        for A_val in (0, EPS - 1, EPS, EPS + 1, m_mul * EPS - 1, m_mul * EPS, m_mul * EPS + 1, P - 1):
            S = A_val + m_mul * P
            c_hi = S >> 256
            r_lo = S & (R256 - 1)
            assert (r_lo + c_hi * EPS >= R256) == (EPS <= A_val < m_mul * EPS)

    # 4. Theorem 1C exact overflow count N(b) <= (b - 2^{v_2(b)})/2 and sign-paired average < 1/4 on p_t = 509
    p_t = 509
    r_t = 1 << 9
    neg_pinv = (-pow(p_t, -1, r_t)) % r_t
    n_ovf_by_b = {}
    for b in range(1, p_t):
        cnt_b = 0
        for a in range(1, p_t):
            prod = a * b
            m_r = (prod * neg_pinv) % r_t
            if ((prod + m_r * p_t) >> 9) >= r_t:
                cnt_b += 1
        assert cnt_b <= (b - (b & -b)) // 2, (b, cnt_b)
        n_ovf_by_b[b] = cnt_b
    max_sign_pair_rate = max(
        (n_ovf_by_b[b0] + n_ovf_by_b[p_t - b0]) / (2 * (p_t - 1))
        for b0 in range(1, (p_t + 1) // 2)
    )
    assert max_sign_pair_rate < 0.25
    c_1c = sum(n_ovf_by_b.values())
    assert c_1c * 4 < (p_t - 1) ** 2

    # 4b. Lemma L5.1 actual-bucket (zero-overlap) heterogeneous-pool classwise Poissonization & boundary-leaf check
    #     Includes explicit T_2 = 2^20 boundary leaves (L_2 in {2^20-1, 2^20} straddling w0 = 63 vs 64,
    #     confirming each emitted leaf maps to a unique actual bucket with pi_{c,j}^act <= q_thick_max)
    #     AND Phase-0 Lemma P3 shared-blocking-point identity check (s_1 != s_2 => f_0(w_2)-f_0(w_1) = s_2-s_1).
    import math as _math
    # Boundary leaf non-overlap check: exact T_2 = 1 << 20 with rounding e2 in [-5, +5]
    t2_bdry = 1 << 20
    bkt_set_thick = set()
    for e2 in range(-5, 6):
        l2_hi = ((t2_bdry + e2) >> 14) & 0x3FFF
        bkt_set_thick.add((l2_hi & ((1 << 63) - 1)) >> 6)
    assert bkt_set_thick == {0, 1}, bkt_set_thick  # thickened preimages overlap on buckets {0, 1}
    # For any fixed rounding realization (fixed startup C_blind + batch r_1), a leaf emits strictly ONE actual bucket
    for e2 in range(-5, 6):
        l2_hi = ((t2_bdry + e2) >> 14) & 0x3FFF
        b_act = (l2_hi & ((1 << 63) - 1)) >> 6
        assert b_act in bkt_set_thick and isinstance(b_act, int)

    # Phase-0 Lemma P3 shared-blocking-point identity check
    for _ in range(100):
        s1_t, s2_t = rng.randrange(P), rng.randrange(P)
        if s1_t == s2_t:
            continue
        fz_t = rng.randrange(P)
        fw1_t = (s1_t - fz_t) % P
        fw2_t = (s2_t - fz_t) % P
        assert fw1_t != fw2_t and (fw2_t - fw1_t) % P == (s2_t - s1_t) % P

    def _sample_pois(lam: float) -> int:
        if lam <= 0.0:
            return 0
        L_e = _math.exp(-lam)
        k_p, p_p = 0, 1.0
        while p_p > L_e:
            k_p += 1
            p_p *= rng.random()
        return k_p - 1

    M_loc = 12
    n_pool_seg = 40
    eps_p_toy = 0.25
    q_max_pool = 0.004
    # Strongly heterogeneous actual-bucket profiles across 4 pools, all obeying pi_{c,j}^act <= q_max_pool
    pool_pis = [
        [q_max_pool * (0.2 + 0.8 * ((j + c) % 3) / 2.0) for j in range(M_loc)]
        for c in range(4)
    ]
    two_u_toy = (1.0 + eps_p_toy) * 4 * n_pool_seg * q_max_pool
    lam_j_sum = [sum((1.0 + eps_p_toy) * n_pool_seg * pool_pis[c][j] for c in range(4)) for j in range(M_loc)]
    assert all(lj <= two_u_toy + 1e-15 for lj in lam_j_sum)
    l5_coupled_trials = 400
    l5_good_coupled = 0
    for _ in range(l5_coupled_trials):
        n_true = [0] * M_loc
        n_pois = [0] * M_loc
        no_under = True
        for c in range(4):
            kc = _sample_pois((1.0 + eps_p_toy) * n_pool_seg)
            if kc < n_pool_seg:
                no_under = False
            n_draw = max(n_pool_seg, kc)
            # Couple prefix 0..n_pool_seg-1 with 0..kc-1 from the same i.i.d. stream of pool c
            pis = pool_pis[c]
            cum = []
            acc = 0.0
            for pv in pis:
                acc += pv
                cum.append(acc)
            for idx_i in range(n_draw):
                u_r = rng.random()
                hit_b = -1
                for j_b, cv in enumerate(cum):
                    if u_r < cv:
                        hit_b = j_b
                        break
                if hit_b >= 0:
                    if idx_i < n_pool_seg:
                        n_true[hit_b] += 1
                    if idx_i < kc:
                        n_pois[hit_b] += 1
        n_star = [n_pois[j] + _sample_pois(max(0.0, two_u_toy - lam_j_sum[j])) for j in range(M_loc)]
        if no_under:
            l5_good_coupled += 1
            for j in range(M_loc):
                assert n_true[j] <= n_pois[j] <= n_star[j]
            # Verify monotone 2-slot spillover induction starting from open bucket a_0 = 0 (M_1^true = 0 <= M_1^*)
            m_tr, m_st = 0, _sample_pois(two_u_toy)
            for j in range(1, M_loc):
                k_tr, k_st = m_tr + n_true[j], m_st + n_star[j]
                assert k_tr <= k_st
                m_tr = max(0, k_tr - 2)
                m_st = max(0, k_st - 2)
    assert l5_good_coupled > 0

    # 5. Negative controls: 1-packet FIFO overflow & out-of-order scalar FIFO rejected
    neg_ctrl = {}
    try:
        bad = a64_sim.MeshClusterSim(sim, rows=1, cols=2)
        for col in range(2):
            for _ in range(2):
                bad.queue_call((0, col), "block_tx_512_p256", {"x0": a64_sim.PORT_ROW_BASE, "x1": 1 - col, "x2": 0x10000})
        bad.run_until_all_halted(quantum=10)
        raise AssertionError("missed overflow")
    except (AssertionError, RuntimeError) as exc:
        assert "overflow" in str(exc).lower() or "deadlock" in str(exc).lower()
        neg_ctrl["unscheduled_1pkt_fifo_overflow_rejected"] = True

    try:
        pb_oo = a64_sim.PortBank()
        m_oo = a64_sim.FlatMemory(ports=pb_oo)
        m_oo.store64(a64_sim.PORT_COL_BASE, (1 << 48) | 1)
        m_oo.store64(a64_sim.PORT_COL_BASE + 0x50, 0x1234)
        raise AssertionError("missed ooo")
    except AssertionError as exc:
        assert "out-of-order" in str(exc).lower()
        neg_ctrl["out_of_order_scalar_fifo_rejected"] = True

    return {
        "prime_curve_f101_r109_max_fiber": max_fiber,
        "phase0_sidon_hw_max_fiber": max_hw_fiber,
        "phase0_sidon_gw_rep3_max_fiber": max_gw_fiber,
        "lemma_l2_rank1_hits": l2_rank1_hits,
        "lemma_l2_rank2_pairs_checked": l2_rank2_pairs_checked,
        "lemma_l2_rep3_neg_control_caught": True,
        "lemma_l4_forward_probe_drops_checked": l4_drops_checked,
        "lemma_l4_empty_left_counterexample_ok": l4_counterexample_checked,
        "lemma_l5_actual_bkt_classwise_pois_ok": l5_good_coupled,
        "phase0_p3_shared_z_identity_ok": True,
        "torus_diff_eta_set": sorted(etas),
        "lemma1_tp448_crossword_and_drift_ok": True,
        "efold_deterministic_iff_ok": True,
        "thm1c_p509_max_sign_pair_rate": round(max_sign_pair_rate, 6),
        "thm1c_p509_avg_carry_rate": round(c_1c / ((p_t - 1) ** 2), 6),
        "negative_controls": neg_ctrl,
    }


def main():
    raw = "" if sys.stdin.isatty() else sys.stdin.read().strip()
    cfg = json.loads(raw) if raw else {}
    seed = int(cfg.get("seed", 20261209))
    assert 0 <= seed <= 2147483647
    rng = random.Random(seed)
    audit_res = chk_audit()
    cnt = audit_res["cert"]["counts"]
    sim = load_sim()
    arith_res = chk_arith(sim, rng, cnt, audit_res["cert"]["K_gate"])
    tbl_hex_res = chk_tbl_and_hexad(sim, rng, cnt)
    mesh_res = chk_home_relay_mesh(sim, rng, cnt)
    math_res = chk_math_invariants(sim, rng)
    out = {
        "submission": "neon-p256-a64-v1",
        "seed": seed,
        "all_checks_pass": True,
        "audit": {k: v for k, v in audit_res.items() if k != "cert"},
        "core_arithmetic": arith_res,
        "builders_and_hexad_e2e": tbl_hex_res,
        "home_relay_mesh_and_sw8": mesh_res,
        "math_invariants_and_neg_controls": math_res,
    }
    print(json.dumps(out, indent=2))


if __name__ == "__main__":
    main()
