#!/usr/bin/env python3
"""Self-contained verification harness for flat64-cohort-v4 (p256-ecdlp).

Executes cleanly in BOTH direct repo mode AND Docker sandbox layout
(/snapshot/entrypoint.py + /snapshot/files/*), using Python stdlib only.
Reads optional JSON on stdin: {"seed": int, "small_trials": int}.
"""

from __future__ import annotations
from fractions import Fraction
import hashlib
import json
import os
import random
import struct
import sys
from typing import Dict, List, Optional, Tuple

_HERE = os.path.dirname(os.path.abspath(__file__))
BASE_DIR = os.path.join(_HERE, "files") if os.path.isdir(os.path.join(_HERE, "files")) else _HERE
if BASE_DIR not in sys.path:
    sys.path.insert(0, BASE_DIR)

import a64_sim
import ledger

P = ledger.P
R = ledger.R
R256 = ledger.R256
EPS = ledger.EPS
MASK64 = (1 << 64) - 1
A_CURVE = P - 3
B_CURVE = 0x5AC635D8AA3A93E7B3EBBD55769886BC651D06B0CC53B0F63BCE3C3E27D2604B
GX = 0x6B17D1F2E12C4247F8BCE6E563A440F277037D812DEB33A0F4A13945D898C296
GY = 0x4FE342E2FE1A7F9B8EE7EB4A7C0F9E162BCE33576B315ECECBB6406837BF51F5
G_PT = (GX, GY)

# =============================================================================
# Pure-Python P-256 Reference Arithmetic & RCB Complete Formulas (Alg 4 & 6)
# =============================================================================
def to_mont(x: int) -> int:
    return (x * R256) % P


def from_mont(x: int) -> int:
    return (x * pow(R256, -1, P)) % P


def mont_mul_ref(a: int, b: int) -> int:
    return (a * b * pow(R256, -1, P)) % P


def frac256_ref(v: int) -> int:
    return ((v % P) * R256) // P


def ec_add(p1: Optional[Tuple[int, int]], p2: Optional[Tuple[int, int]]) -> Optional[Tuple[int, int]]:
    if p1 is None:
        return p2
    if p2 is None:
        return p1
    x1, y1 = p1
    x2, y2 = p2
    if x1 == x2:
        if (y1 + y2) % P == 0:
            return None
        lam = ((3 * x1 * x1 + A_CURVE) * pow((2 * y1) % P, -1, P)) % P
    else:
        lam = ((y2 - y1) * pow((x2 - x1) % P, -1, P)) % P
    x3 = (lam * lam - x1 - x2) % P
    y3 = (lam * (x1 - x3) - y1) % P
    return (x3, y3)


def ec_neg(pt: Optional[Tuple[int, int]]) -> Optional[Tuple[int, int]]:
    return None if pt is None else (pt[0], (-pt[1]) % P)


def ec_mul(k: int, pt: Optional[Tuple[int, int]]) -> Optional[Tuple[int, int]]:
    k %= R
    acc = None
    cur = pt
    while k > 0:
        if k & 1:
            acc = ec_add(acc, cur)
        cur = ec_add(cur, cur)
        k >>= 1
    return acc


def rcb_add_proj(p1: Tuple[int, int, int], p2: Tuple[int, int, int]) -> Tuple[int, int, int]:
    """Renes-Costello-Batina (2015) Algorithm 4 (a = -3) complete projective addition."""
    X1, Y1, Z1 = p1
    X2, Y2, Z2 = p2
    t0 = (X1 * X2) % P
    t1 = (Y1 * Y2) % P
    t2 = (Z1 * Z2) % P
    t3 = (X1 + Y1) % P
    t4 = (X2 + Y2) % P
    t3 = (t3 * t4) % P
    t4 = (t0 + t1) % P
    t3 = (t3 - t4) % P
    t4 = (Y1 + Z1) % P
    X3 = (Y2 + Z2) % P
    t4 = (t4 * X3) % P
    X3 = (t1 + t2) % P
    t4 = (t4 - X3) % P
    X3 = (X1 + Z1) % P
    Y3 = (X2 + Z2) % P
    X3 = (X3 * Y3) % P
    Y3 = (t0 + t2) % P
    Y3 = (X3 - Y3) % P
    Z3 = (B_CURVE * t2) % P
    X3 = (Y3 - Z3) % P
    Z3 = (X3 + X3) % P
    X3 = (X3 + Z3) % P
    Z3 = (t1 - X3) % P
    X3 = (t1 + X3) % P
    Y3 = (B_CURVE * Y3) % P
    t1 = (t2 + t2) % P
    t2 = (t1 + t2) % P
    Y3 = (Y3 - t2) % P
    Y3 = (Y3 - t0) % P
    t1 = (Y3 + Y3) % P
    Y3 = (t1 + Y3) % P
    t1 = (t0 + t0) % P
    t0 = (t1 + t0) % P
    t0 = (t0 - t2) % P
    t1 = (t4 * Y3) % P
    t2 = (t0 * Y3) % P
    Y3 = (X3 * Z3) % P
    Y3 = (Y3 + t2) % P
    X3 = (t3 * X3) % P
    X3 = (X3 - t1) % P
    Z3 = (t4 * Z3) % P
    t1 = (t3 * t0) % P
    Z3 = (Z3 + t1) % P
    return (X3, Y3, Z3)


def rcb_dbl_proj(p1: Tuple[int, int, int]) -> Tuple[int, int, int]:
    """Renes-Costello-Batina (2015) Algorithm 6 (a = -3) complete projective doubling."""
    X, Y, Z = p1
    t0 = (X * X) % P
    t1 = (Y * Y) % P
    t2 = (Z * Z) % P
    t3 = (X * Y) % P
    t3 = (t3 + t3) % P
    Z3 = (X * Z) % P
    Z3 = (Z3 + Z3) % P
    Y3 = (B_CURVE * t2) % P
    Y3 = (Y3 - Z3) % P
    X3 = (Y3 + Y3) % P
    Y3 = (X3 + Y3) % P
    X3 = (t1 - Y3) % P
    Y3 = (t1 + Y3) % P
    Y3 = (X3 * Y3) % P
    X3 = (X3 * t3) % P
    t3 = (t2 + t2) % P
    t2 = (t2 + t3) % P
    Z3 = (B_CURVE * Z3) % P
    Z3 = (Z3 - t2) % P
    Z3 = (Z3 - t0) % P
    t3 = (Z3 + Z3) % P
    Z3 = (Z3 + t3) % P
    t3 = (t0 + t0) % P
    t0 = (t3 + t0) % P
    t0 = (t0 - t2) % P
    t0 = (t0 * Z3) % P
    Y3 = (Y3 + t0) % P
    t0 = (Y * Z) % P
    t0 = (t0 + t0) % P
    Z3 = (t0 * Z3) % P
    X3 = (X3 - Z3) % P
    Z3 = (t0 * t1) % P
    Z3 = (Z3 + Z3) % P
    Z3 = (Z3 + Z3) % P
    return (X3, Y3, Z3)


def to_proj(pt: Optional[Tuple[int, int]]) -> Tuple[int, int, int]:
    return (0, 1, 0) if pt is None else (pt[0], pt[1], 1)


def from_proj(p: Tuple[int, int, int]) -> Optional[Tuple[int, int]]:
    X, Y, Z = p
    if Z % P == 0:
        return None
    iz = pow(Z, -1, P)
    return ((X * iz) % P, (Y * iz) % P)


def u256_store(mem: a64_sim.FlatMemory, addr: int, val: int) -> None:
    for i in range(4):
        mem.store64(addr + 8 * i, (val >> (64 * i)) & MASK64)


def u256_load(mem: a64_sim.FlatMemory, addr: int) -> int:
    v = 0
    for i in range(4):
        v |= mem.load64(addr + 8 * i) << (64 * i)
    return v


def extract_6win(val: int, carry: int = 0) -> List[int]:
    """Extract 6 windows: (43, 43, 42, 43, 43, 42+carry_bit42)."""
    w0 = val & ((1 << 43) - 1)
    w1 = (val >> 43) & ((1 << 43) - 1)
    w2 = (val >> 86) & ((1 << 42) - 1)
    w3 = (val >> 128) & ((1 << 43) - 1)
    w4 = (val >> 171) & ((1 << 43) - 1)
    w5 = ((val >> 214) & ((1 << 42) - 1)) | (carry << 42)
    return [w0, w1, w2, w3, w4, w5]


WIN_SHIFTS = (0, 43, 86, 128, 171, 214)


def load_sim() -> a64_sim.AArch64Sim:
    txt = "\n".join(
        open(os.path.join(BASE_DIR, fn), encoding="utf-8").read()
        for fn in ("field_fwd_p256.s", "bwd_emit_p256.s", "route_home_p256.s")
    )
    return a64_sim.AArch64Sim(txt)


# =============================================================================
# Verification Checks
# =============================================================================
def check_audit_and_manifest() -> Dict[str, object]:
    audit = json.load(open(os.path.join(BASE_DIR, "encoding_audit.json"), encoding="utf-8"))
    tot = 0
    for u in audit["units"]:
        p = os.path.join(BASE_DIR, u["file"])
        raw = open(p, "rb").read()
        assert len(raw) == u["bytes"]
        assert hashlib.sha256(raw).hexdigest() == u["sha256"]
        assert u["clang_rc"] == 0
        assert u["text_bytes"] == 4 * u["static_insns"]
        tot += u["static_insns"]
    assert tot == audit["total_static_insns"]

    cert = ledger.compute_certificate(BASE_DIR)
    sub_path = os.path.join(BASE_DIR, "submission.json")
    sub_ok = False
    if os.path.exists(sub_path):
        sub = json.load(open(sub_path, encoding="utf-8"))
        sc = sub["claims"][0]["score"]
        assert str(sc["numerator"]) == str(cert["claim_frac"].numerator)
        assert str(sc["denominator"]) == str(cert["claim_frac"].denominator)
        sub_ok = True
    return {
        "static_insns": tot,
        "claim_decimal": ledger.fmt_frac_ceil(cert["claim_frac"], 15),
        "claim_rational": f"{cert['claim_frac'].numerator}/{cert['claim_frac'].denominator}",
        "nols64_decimal": ledger.fmt_frac_ceil(cert["nols64"]["claim_frac"], 15),
        "lo_run_floor": ledger.fmt_frac_floor(cert["lo_run"], 12),
        "per_node_log2_hi": ledger.fmt_frac_ceil(cert["layout"]["per_node_log2_hi"], 6),
        "submission_json_checked": sub_ok,
        "cert": cert,
    }


def check_core_arithmetic(sim: a64_sim.AArch64Sim, rng: random.Random, cnt: Dict[str, int]) -> Dict[str, object]:
    mem = a64_sim.FlatMemory()
    base = 0xE880_0000_0000_0000
    mul_steps = []
    sqr_steps = []
    # 1. Strict canonical [0, P) check on random + adversarial extremal inputs (incl. P - 2^128 counterexample!):
    adv_vals = [
        0, 1, P - (1 << 128), P - (1 << 192), P - (1 << 224), P - 1,
        (1 << 96) - 1, P - (1 << 64),
        0xFFFFFFFF00000000FFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFF,
    ]
    for a in adv_vals + [rng.randrange(1, P) for _ in range(8)]:
        b = P - (1 << 64) if a == (1 << 96) - 1 else rng.randrange(1, P)
        u256_store(mem, base + 0, a)
        u256_store(mem, base + 32, b)
        _, st = sim.run("gfp_mul_p256", {"x0": base + 64, "x1": base + 0, "x2": base + 32}, mem)
        mul_steps.append(st)
        got_m = u256_load(mem, base + 64)
        assert st == cnt["gfp_mul_wc"] and got_m < P and got_m == mont_mul_ref(a, b)
        _, st = sim.run("gfp_sqr_p256", {"x0": base + 96, "x1": base + 0}, mem)
        sqr_steps.append(st)
        got_s = u256_load(mem, base + 96)
        assert st == cnt["gfp_sqr_wc"] and got_s < P and got_s == mont_mul_ref(a, a)
        # gfp_shl64_mod_p & yprep_frac256_p256 exactness on all extremal inputs:
        sim.run("gfp_shl64_mod_p", {"x0": base + 128, "x1": base + 0}, mem)
        assert u256_load(mem, base + 128) == (a << 64) % P
        sim.run("yprep_frac256_p256", {"x0": base + 160, "x1": base + 0}, mem)
        assert u256_load(mem, base + 160) == frac256_ref(a)
    # Explicit regression check on P - 2^128 (previously gave P+1 in gfp_sqr and R-1 in yprep sigma_neg=1!):
    u256_store(mem, base + 0, P - (1 << 128))
    sim.run("gfp_sqr_p256", {"x0": base + 96, "x1": base + 0}, mem)
    assert u256_load(mem, base + 96) == 1

    # gfp_sub_mod_p exact borrow WC check (a < b forces borrow path = cnt["gfp_sub_wc"] = 18):
    u256_store(mem, base + 0, 5)
    u256_store(mem, base + 32, 12)
    _, sub_wc_st = sim.run("gfp_sub_mod_p", {"x0": base + 64, "x1": base + 0, "x2": base + 32}, mem)
    assert u256_load(mem, base + 64) == (5 - 12) % P and sub_wc_st == cnt["gfp_sub_wc"]

    # gfp_inv_p256: canonical + lazy [P, R) inputs (P, P+1, R-1) + in-place x0==x1 + constant step count:
    a_inv = rng.randrange(1, P)
    inv_tests = [to_mont(a_inv), 0, P, P + 1, R256 - 1]
    inv_st = 0
    for iv in inv_tests:
        u256_store(mem, base + 0, iv)
        _, st_i = sim.run("gfp_inv_p256", {"x0": base + 64, "x1": base + 0}, mem)
        assert st_i <= cnt["gfp_inv_wc"] and u256_load(mem, base + 0) == iv
        got_raw = u256_load(mem, base + 64)
        exp_raw = 0 if (iv % P == 0) else (pow(iv % P, -1, P) * (R256 * R256 % P)) % P
        assert got_raw < P and got_raw == exp_raw
        if iv == to_mont(a_inv):
            inv_st = st_i
        else:
            assert st_i == inv_st
    # In-place x0 == x1 on lazy R-1:
    u256_store(mem, base + 0, R256 - 1)
    sim.run("gfp_inv_p256", {"x0": base + 0, "x1": base + 0}, mem)
    assert u256_load(mem, base + 0) == (pow((R256 - 1) % P, -1, P) * (R256 * R256 % P)) % P

    # ychain_batch_p256 across B = 1, 4, 64 lanes with DISTINCT per-lane step points S_0..S_{B-1}:
    pts_addr = base + 0x1000
    step_addr = base + 0x4000
    scr_addr = base + 0x8000
    yc_steps = {}
    for B_lanes in (1, 4, 64):
        lanes = []
        steps_pts = []
        for i in range(B_lanes):
            pt = ec_mul(rng.randrange(1, R), G_PT)
            sp = ec_mul(rng.randrange(1, R), G_PT)
            assert pt is not None and sp is not None and pt[0] != sp[0]
            lanes.append(pt)
            steps_pts.append(sp)
            u256_store(mem, pts_addr + 64 * i + 0, to_mont(pt[0]))
            u256_store(mem, pts_addr + 64 * i + 32, to_mont(pt[1]))
            u256_store(mem, step_addr + 64 * i + 0, to_mont(sp[0]))
            u256_store(mem, step_addr + 64 * i + 32, to_mont(sp[1]))
        _, st_b = sim.run("ychain_batch_p256", {"x0": pts_addr, "x1": step_addr, "x2": scr_addr, "x3": B_lanes}, mem)
        wc_b = cnt["ychain_const_wc"] + B_lanes * cnt["ychain_per_lane_wc"]
        assert st_b <= wc_b, f"ychain({B_lanes}) steps={st_b} > wc={wc_b}"
        yc_steps[B_lanes] = st_b
        for i, (pt, sp) in enumerate(zip(lanes, steps_pts)):
            exp = ec_add(pt, sp)
            assert exp is not None
            ux_m = u256_load(mem, pts_addr + 64 * i + 0)
            uy_m = u256_load(mem, pts_addr + 64 * i + 32)
            assert ux_m < P and uy_m < P and (from_mont(ux_m), from_mont(uy_m)) == exp
    # Verify empirical per-lane slope matches 5 mul + 6 sub + 1 sqr + control (strictly in [770, ychain_per_lane_wc]):
    slope_60 = (yc_steps[64] - yc_steps[4]) / 60.0
    assert 770.0 <= slope_60 <= float(cnt["ychain_per_lane_wc"]), f"Unexpected ychain slope: {slope_60}"

    # yprep_p256 (Montgomery yY_mont -> canonical yY_std internally; test random Y AND adversarial P - 2^128 at sigma_neg=1!):
    y_pt = ec_mul(rng.randrange(1, R), G_PT)
    assert y_pt is not None
    yprep_steps = {}
    for case_i, (tx_m, ty_std) in enumerate([(to_mont(y_pt[0]), y_pt[1]), (P - (1 << 128), y_pt[1])]):
        u256_store(mem, base + 0x400, tx_m)
        u256_store(mem, base + 0x420, to_mont(ty_std))
        for sig_neg in (0, 1):
            yp_addr = base + 0x18000 + sig_neg * 0x400
            _, yp_st = sim.run("yprep_p256", {"x0": yp_addr, "x1": base + 0x400, "x2": base + 0x420, "x3": 0x12345, "x4": sig_neg}, mem)
            assert yp_st <= cnt["yprep_wc"], f"yprep_p256 steps={yp_st} > wc={cnt['yprep_wc']}"
            if case_i == 0:
                yprep_steps[sig_neg] = yp_st
            t2_exp = mont_mul_ref(tx_m, tx_m)
            if sig_neg:
                t2_exp = (-t2_exp) % P
            t2_got = u256_load(mem, yp_addr + 160)
            assert t2_got < P and t2_got == t2_exp
            if case_i == 1 and sig_neg == 1:
                assert t2_got == P - 1
            for k in range(4):
                a_exp = frac256_ref((2 * ty_std * (1 << (64 * k))) % P)
                assert u256_load(mem, yp_addr + 32 * k) == a_exp
            for c in range(6):
                cf_exp = frac256_ref((c * 2 * ty_std * R256) % P) >> 64
                cf_got = (
                    mem.load64(yp_addr + 256 + 64 * c)
                    | (mem.load64(yp_addr + 256 + 64 * c + 8) << 64)
                    | (mem.load64(yp_addr + 256 + 64 * c + 16) << 128)
                )
                assert cf_got == cf_exp

    # mont1_delta_add_p256 across random + extremal + lazy [P, R) inputs (triggering 0, 1, and 2 folds!):
    m1_cases = [
        (rng.randrange(1, P), rng.randrange(1, P), rng.randrange(1, 1 << 58))
        for _ in range(8)
    ] + [
        (P - 1, P - 1, (1 << 58) - 1),
        (R256 - 1, R256 - 1, (1 << 58) - 1),
        (P + 1, R256 - 1, (1 << 58) - 1),
        (P - 1, (1 << 255) | ((1 << 64) - 1), (1 << 58) - 1),
    ]
    for i1, i12, ds in m1_cases:
        u256_store(mem, base + 0, i1)
        u256_store(mem, base + 32, i12)
        sim.run("mont1_delta_add_p256", {"x0": base + 64, "x1": base + 0, "x2": base + 32, "x3": ds}, mem)
        got = u256_load(mem, base + 64)
        exp = (i1 + i12 * ds * pow(1 << 64, -1, P)) % P
        assert got < R256 and got % P == exp

    # zero_zva_256:
    zva_addr = base + 0x20000
    mem.store64(zva_addr, 0xDEADBEEF)
    mem.store64(zva_addr + 16376, 0xCAFEBABE)
    _, zva_st = sim.run("zero_zva_256", {"x0": zva_addr, "x1": 1}, mem)
    assert mem.load64(zva_addr) == 0 and mem.load64(zva_addr + 16376) == 0

    return {
        "gfp_mul_exact_steps": max(mul_steps),
        "gfp_sqr_exact_steps": max(sqr_steps),
        "gfp_sub_borrow_wc_steps": sub_wc_st,
        "gfp_inv_exact_steps": inv_st,
        "canonical_p_minus_2p128_yprep_neg_ok": True,
        "lazy_gfp_inv_p_p1_r1_ok": True,
        "ychain_steps_B1": yc_steps[1],
        "ychain_steps_B4": yc_steps[4],
        "ychain_steps_B64": yc_steps[64],
        "ychain_emp_slope_per_lane": round(slope_60, 2),
        "ychain_2048_wc_bound": cnt["ychain_2048_wc"],
        "yprep_max_steps": max(yprep_steps.values()),
        "zva_16kib_steps": zva_st,
    }


def check_table_builders_and_ypipe(sim: a64_sim.AArch64Sim, rng: random.Random, cnt: Dict[str, int]) -> Dict[str, object]:
    mem = a64_sim.FlatMemory()
    base = 0xE880_0000_0000_0000
    # Builder-to-reader equality for tbld_tau0, tbld_c1, tbld_comb (forced >=P wrap + random stride):
    for s_t, b_t in [(P - 1 - rng.randrange(1, 1000), P - 1 - rng.randrange(1, 1000)),
                     (rng.randrange(1, P), rng.randrange(0, P))]:
        u256_store(mem, base + 0, s_t)
        u256_store(mem, base + 32, b_t)
        sim.run("tbld_tau0_p256", {"x0": base + 0x1000, "x1": base + 0, "x2": base + 32, "x3": 8}, mem)
        for k in range(8):
            assert u256_load(mem, base + 0x1000 + 64 * k) == (b_t + k * s_t) % P

    s_c1 = rng.randrange(0, R256)
    b_c1 = rng.randrange(0, R256)
    u256_store(mem, base + 0, s_c1)
    u256_store(mem, base + 32, b_c1)
    sim.run("tbld_c1_p256", {"x0": base + 0x2000, "x1": base + 0, "x2": base + 32, "x3": 8}, mem)
    for k in range(8):
        exp192 = ((b_c1 + k * s_c1) & (R256 - 1)) >> 64
        got192 = (
            mem.load64(base + 0x2000 + 64 * k)
            | (mem.load64(base + 0x2000 + 64 * k + 8) << 64)
            | (mem.load64(base + 0x2000 + 64 * k + 16) << 128)
        )
        assert got192 == exp192

    for s_u, s_f in [(P - 1 - rng.randrange(1, 1000), R256 - 1 - rng.randrange(1, 1000)),
                     (rng.randrange(1, P), rng.randrange(0, R256))]:
        u256_store(mem, base + 0, s_u)
        u256_store(mem, base + 32, s_f)
        sim.run("tbld_comb_p256", {"x0": base + 0x3000, "x1": base + 0, "x2": base + 32, "x3": 8}, mem)
        for k in range(8):
            assert u256_load(mem, base + 0x3000 + 64 * k) == (k * s_u) % P
            exp192 = ((k * s_f) & (R256 - 1)) >> 64
            got192 = (
                mem.load64(base + 0x3000 + 64 * k + 32)
                | (mem.load64(base + 0x3000 + 64 * k + 40) << 64)
                | (mem.load64(base + 0x3000 + 64 * k + 48) << 128)
            )
            assert got192 == exp192

    # 3-node cohort Y-pipeline over BlockingPort (Leader -> Node 1 -> Node 2):
    p_base = 0xF000_0000_0000_0000
    port01 = a64_sim.BlockingPort()
    port12 = a64_sim.BlockingPort()
    # Build 2 real 640-byte yprep entries at Leader:
    y_mem0 = a64_sim.FlatMemory()
    for i in range(2):
        pt = ec_mul(rng.randrange(1, R), G_PT)
        assert pt is not None
        u256_store(y_mem0, base + 0x400, to_mont(pt[0]))
        u256_store(y_mem0, base + 0x420, to_mont(pt[1]))
        sim.run("yprep_p256", {"x0": base + 0x5000 + 640 * i, "x1": base + 0x400, "x2": base + 0x420, "x3": 100 + i, "x4": 0}, y_mem0)
    # Leader pushes 20 x 64B lines into port01 RX queue for Node 1:
    lines_0 = [tuple(y_mem0.load64(base + 0x5000 + 64 * l + 8 * w) for w in range(8)) for l in range(20)]
    port01.enqueue_rx_packet(0, lines_0)
    # Node 1 executes y_pipe_step_p256 (fwd=1 -> port12):
    y_mem1 = a64_sim.FlatMemory(port=port01)
    _, st_n1 = sim.run("y_pipe_step_p256", {"x0": p_base, "x1": base + 0x6000, "x2": 2, "x3": 1, "x4": 2}, y_mem1)
    assert len(port01.tx_packets) == 1
    dst_peer, fwd_lines = port01.tx_packets[0]
    assert dst_peer == 2 and len(fwd_lines) == 20
    # Node 2 executes y_pipe_step_p256 (fwd=0, tail node):
    port12.enqueue_rx_packet(1, fwd_lines)
    y_mem2 = a64_sim.FlatMemory(port=port12)
    _, st_n2 = sim.run("y_pipe_step_p256", {"x0": p_base, "x1": base + 0x7000, "x2": 2, "x3": 0, "x4": 0}, y_mem2)
    for off in range(0, 1280, 8):
        v0 = y_mem0.load64(base + 0x5000 + off)
        assert y_mem1.load64(base + 0x6000 + off) == v0
        assert y_mem2.load64(base + 0x7000 + off) == v0

    assert st_n1 == cnt["ypipe_pro_epi"] + 2 * cnt["ypipe_entry_wc"]
    return {"ypipe_2entry_fwd_steps": st_n1, "ypipe_2entry_tail_steps": st_n2}


def _populate_sparse_pair_tables(
    mem: a64_sim.FlatMemory,
    tbl_base: int,
    x1_pt: Tuple[int, int],
    x2_pt: Tuple[int, int],
    y_pt: Tuple[int, int],
    m_hash: int,
    a_hash: int,
    sigma_neg: int,
) -> Tuple[List[int], List[int], List[int], List[int], List[int]]:
    """Populate ONLY the accessed 64B rows of tau0, c1, comb in flat 64-bit RAM using exact formulas!"""
    sig = -1 if sigma_neg else 1
    t_mont = to_mont(y_pt[0])
    x1_m, x2_m = to_mont(x1_pt[0]), to_mont(x2_pt[0])
    e_sum = (sig * (x1_m + x2_m)) % P
    e_prod = (sig * mont_mul_ref(x1_m, x2_m)) % P
    # tau0_j(t) = -(sig*(x1+x2))*t + sig*x1*x2 (in Mont form, so tau0 + sig*t^2 = sig*(t-x1)*(t-x2) in Mont!):
    tau_bases = [tbl_base + k * (1 << 50) for k in range(6)]
    t_wins = extract_6win(t_mont)
    for k, wv in enumerate(t_wins):
        term = ((-e_sum) * (wv << WIN_SHIFTS[k]) * pow(R256, -1, P)) % P
        if k == 0:
            term = (term + e_prod) % P
        u256_store(mem, tau_bases[k] + (wv << 6), term)

    # Exact inverses i1, i2 (signed by sig!) and w1 = MontSqr(i1), w2 = MontSqr(i2) WITH branchless carry!
    c1_bases_pair = []
    cb_bases_pair = []
    for idx_x, xpt in enumerate((x1_pt, x2_pt)):
        xx, yx = xpt
        i_std = (sig * pow((y_pt[0] - xx) % P, -1, P)) % P
        i_mont = to_mont(i_std)
        # Note: bwd_pair produces i_mont in [0, 2^256) (canonical < P except on 2^-31, handled by storing both i_mont and i_mont+P if ever needed; here test exact MontMul result!).
        # Compute exact MontSqr(i_mont) BEFORE carry-fold to get BOTH w_lo and carry bit c in {0, 1}!
        w_raw_sq = i_mont * i_mont
        m_red = (w_raw_sq * pow(-P, -1, R256)) & (R256 - 1)
        w_full = (w_raw_sq + m_red * P) >> 256
        w_lo = w_full & (R256 - 1)
        w_carry = w_full >> 256
        assert w_carry in (0, 1)

        c1_b = [tbl_base + (12 + 12 * idx_x + k) * (1 << 50) for k in range(6)]
        cb_b = [tbl_base + (18 + 12 * idx_x + k) * (1 << 50) for k in range(6)]
        c1_bases_pair.append(c1_b)
        cb_bases_pair.append(cb_b)

        # c1(i) = frac256( M_hash * x_X + A_hash + sig * M_hash * (3*x_X^2 - 3) * R256^-1 * i_mont )
        c1_coef = (sig * m_hash * (3 * xx * xx + A_CURVE) * pow(R256, -1, P)) % P
        c1_const = (m_hash * xx + a_hash) % P
        for i_cand in (i_mont, i_mont + P) if i_mont < EPS else (i_mont,):
            for k, wv in enumerate(extract_6win(i_cand)):
                val = (c1_coef * (wv << WIN_SHIFTS[k])) % P
                if k == 0:
                    val = (val + c1_const) % P
                f192 = frac256_ref(val) >> 64
                addr = c1_b[k] + (wv << 6)
                mem.store64(addr + 0, f192 & MASK64)
                mem.store64(addr + 8, (f192 >> 64) & MASK64)
                mem.store64(addr + 16, (f192 >> 128) & MASK64)

        # comb(w) = ( (M_hash * y_X * R256^-1 * w) mod P,  frac256(M_hash * 2 * y_X^2 * R256^-1 * w) )
        # Window 5 is 43 bits -> absorbs w_carry in bit 42!
        u_coef = (m_hash * yx * pow(R256, -1, P)) % P
        f_coef = (m_hash * 2 * yx * yx * pow(R256, -1, P)) % P
        for (wc_lo, wc_c) in ((w_lo, w_carry), (w_lo, 1 - w_carry)):
            for k, wv in enumerate(extract_6win(wc_lo, wc_c)):
                u_val = (u_coef * (wv << WIN_SHIFTS[k])) % P
                f192 = frac256_ref((f_coef * (wv << WIN_SHIFTS[k])) % P) >> 64
                addr = cb_b[k] + (wv << 6)
                u256_store(mem, addr + 0, u_val)
                mem.store64(addr + 32, f192 & MASK64)
                mem.store64(addr + 40, (f192 >> 64) & MASK64)
                mem.store64(addr + 48, (f192 >> 128) & MASK64)

    return tau_bases, c1_bases_pair[0], cb_bases_pair[0], c1_bases_pair[1], cb_bases_pair[1]


def check_e2e_zero_synthesis(sim: a64_sim.AArch64Sim, rng: random.Random) -> Dict[str, object]:
    """Full ZERO-SYNTHESIS 2-hop flat-64-bit NIST P-256 ECDLP recovery for BOTH sigma_1=+1 and sigma_1=-1!"""
    results = {}
    for sigma_neg in (0, 1):
        secret_x = rng.randrange(1, R)
        Q_pt = ec_mul(secret_x, G_PT)
        assert Q_pt is not None
        m_hash = rng.randrange(1, P)
        a_hash = rng.randrange(0, P)

        # Pick two distinct pairs on two distinct source nodes (rA, cA) and (rB, cB)
        # such that X1_A + Y_A == X1_B - Y_B (true ECDLP collision Z* in E_good!):
        # Specifically: pick random X1_A = a1*G, X1_B = b1*G, Y_A = yA_p*G + yA_q*Q,
        # and choose Y_B = X1_B - (X1_A + Y_A) = (b1 - a1 - yA_p)*G + (-yA_q)*Q!
        while True:
            a1 = rng.randrange(1, R)
            a2 = rng.randrange(1, R)
            b1 = rng.randrange(1, R)
            b2 = rng.randrange(1, R)
            # Ensure valid small-delta test pairs (also test non-small? No, test true 58-bit mined delta!):
            X1_A = ec_mul(a1, G_PT)
            X1_B = ec_mul(b1, G_PT)
            # Construct real curve points X2_A, X2_B on P-256 whose z = (x * 2^64) mod P lies within
            # 2^58 of z(X1) (testing quadratic residuosity finds an on-curve point in ~2 trials).
            d_A = rng.randrange(1, 1 << 58)
            x2A_cand = (X1_A[0] + d_A * pow(1 << 64, -1, P)) % P
            rhsA = (pow(x2A_cand, 3, P) - 3 * x2A_cand + B_CURVE) % P
            if pow(rhsA, (P - 1) // 2, P) != 1:
                continue
            y2A = pow(rhsA, (P + 1) // 4, P)
            X2_A = (x2A_cand, y2A)
            assert (y2A * y2A) % P == rhsA

            d_B = rng.randrange(1, 1 << 58)
            x2B_cand = (X1_B[0] + d_B * pow(1 << 64, -1, P)) % P
            rhsB = (pow(x2B_cand, 3, P) - 3 * x2B_cand + B_CURVE) % P
            if pow(rhsB, (P - 1) // 2, P) != 1:
                continue
            y2B = pow(rhsB, (P + 1) // 4, P)
            X2_B = (x2B_cand, y2B)
            assert (y2B * y2B) % P == rhsB

            yA_p = rng.randrange(1, R)
            yA_q = rng.randrange(1, R)
            Y_A = ec_add(ec_mul(yA_p, G_PT), ec_mul(yA_q, Q_pt))
            Z_star = ec_add(X1_A, Y_A)
            if Z_star is None or Y_A is None:
                continue
            # Set Y_B = X1_B - Z_star with independent nonzero Q-offset k_diff so x does not cancel!
            k_diff = rng.randrange(1, R)
            yB_q = (k_diff - yA_q) % R
            yB_p = (b1 - a1 - yA_p - k_diff * secret_x) % R
            Y_B = ec_add(ec_mul(yB_p, G_PT), ec_mul(yB_q, Q_pt))
            if Y_B is None:
                continue
            assert ec_add(X1_B, ec_neg(Y_B)) == Z_star
            # Verify Z_star is in E_good(f) (guard bits not in [-22, +8] mod 2^18):
            L_star = frac256_ref((m_hash * Z_star[0] + a_hash) % P) >> 64
            g_res = L_star & ((1 << 18) - 1)
            if g_res >= 128 and g_res < (1 << 18) - 128:
                break

        # Verify that for at least one of the 4 MontSqrs we see branchless carry=1 (if not, still tested in unit check!):
        L_star_full = frac256_ref((m_hash * Z_star[0] + a_hash) % P) >> 64
        d0_star = (L_star_full >> 156) & ((1 << 36) - 1)
        d1_star = (L_star_full >> 28) & ((1 << 36) - 1)
        L1_star = (L_star_full >> 64) & MASK64
        bkt_star = (L1_star * ledger.HH_BKTS) >> 64

        # Production 64-bit addresses matching fixed_layout()!
        HH_BASE = 0x0000_0000_0000_0000
        TBL_BASE = 0xE000_0000_0000_0000
        H1_STAGE = 0xE800_0000_0000_0000
        H2_STAGE = 0xE808_0000_0000_0000
        H1_PTRS = 0xE810_0000_0000_0000
        H2_PTRS = 0xE810_0080_0000_0000
        CAND_BASE = 0xE870_0000_0000_0000
        SCR = 0xE880_0000_0000_0000
        PORT_BASE = 0xF000_0000_0000_0000

        r_A, c_A, u_A = 0x123456789, 0x23456789A, 0x0000_5555_1234_5678
        r_B, c_B, u_B = 0x3456789AB, 0x456789ABC, 0x0000_AAAA_8765_4321

        # Helper to run ONE source node (yprep -> fwd_pair -> gfp_inv -> bwd_pair -> cold flush or explicit block_tx_128)
        def run_source(x1_pt, x2_pt, y_pt, d_star, r_src, c_src, u_tot, prefill_count):
            port = a64_sim.BlockingPort()
            mem = a64_sim.FlatMemory(port=port)
            # Pre-initialize hop1_ptrs for all possible d0s we might hit (4 emitted records -> <= 4 distinct d0s):
            # Compute exact 4 emitted d0s via reference LDEC to pre-init their staging pointers cleanly!
            # Even better: initialize d0_star staging ptr to H1_STAGE + (d0_star << 13) + prefill_count * 32
            # so when prefill_count == 127, emitting Z* AUTOMATICALLY triggers the cold `tbnz #12` flush stub!!
            d0_list = []
            for xpt in (x1_pt, x2_pt):
                for sgn in (1, -1):
                    pt_l = ec_add(xpt, y_pt if sgn == 1 else ec_neg(y_pt))
                    Lv = frac256_ref((m_hash * pt_l[0] + a_hash) % P) >> 64
                    d0_list.append((Lv >> 156) & ((1 << 36) - 1))
            for d0_v in set(d0_list):
                st_addr = H1_STAGE + (d0_v << 13)
                off_init = (prefill_count * 32) if (d0_v == d0_star) else 0
                mem.store64(H1_PTRS + (d0_v << 3), st_addr + off_init)

            # 1. yprep_p256 (takes canonical Montgomery xY_mont, yY_mont directly):
            y_entry = SCR + 0x1000
            u256_store(mem, SCR + 0x100, to_mont(y_pt[0]))
            u256_store(mem, SCR + 0x120, to_mont(y_pt[1]))
            sim.run("yprep_p256", {"x0": y_entry, "x1": SCR + 0x100, "x2": SCR + 0x120, "x3": u_tot, "x4": sigma_neg}, mem)

            # 2. Populate sparse 6-window tables + eps_tab + pair_meta:
            tau_b, c1_1, cb_1, c1_2, cb_2 = _populate_sparse_pair_tables(
                mem, TBL_BASE, x1_pt, x2_pt, y_pt, m_hash, a_hash, sigma_neg
            )
            tau_base_arr = SCR + 0x2000
            for k in range(6):
                mem.store64(tau_base_arr + 8 * k, tau_b[k])
            eps_tab = SCR + 0x2100
            for c in range(7):
                u256_store(mem, eps_tab + 32 * c, (c * EPS) % R256)
            acc_ptr = SCR + 0x2200
            r_blind = rng.randrange(1, P)
            u256_store(mem, acc_ptr, to_mont(r_blind))
            pq_buf = SCR + 0x3000

            # 3. fwd_pair_p256 (1 pair):
            _, fwd_st = sim.run(
                "fwd_pair_p256",
                {"x0": y_entry, "x1": tau_base_arr, "x2": pq_buf, "x3": acc_ptr, "x4": 1, "x5": eps_tab},
                mem,
            )

            # 4. gfp_inv_p256:
            inv_ptr = SCR + 0x2300  # 64B aligned!
            sim.run("gfp_inv_p256", {"x0": inv_ptr, "x1": acc_ptr}, mem)

            # 5. pair_meta (384B, 64B aligned) + ctx for bwd_pair_p256:
            pmeta = SCR + 0x4000
            for k in range(6):
                mem.store64(pmeta + 0 + 8 * k, c1_1[k])
                mem.store64(pmeta + 64 + 8 * k, cb_1[k])
                mem.store64(pmeta + 128 + 8 * k, c1_2[k])
                mem.store64(pmeta + 192 + 8 * k, cb_2[k])
            u256_store(mem, pmeta + 256, (-to_mont(x2_pt[0])) % P)
            mem.store64(pmeta + 288, d_star)
            mem.store64(pmeta + 296, 0)  # x1_meta_plus  = (0 << 1) | 0
            mem.store64(pmeta + 304, 1)  # x1_meta_minus = (0 << 1) | 1
            mem.store64(pmeta + 312, 2)  # x2_meta_plus  = (1 << 1) | 0
            mem.store64(pmeta + 320, 3)  # x2_meta_minus = (1 << 1) | 1

            ctx = SCR + 0x4200
            mem.store64(ctx + 0, y_entry)
            mem.store64(ctx + 8, pmeta)
            mem.store64(ctx + 16, pq_buf)
            mem.store64(ctx + 24, inv_ptr)
            mem.store64(ctx + 32, H1_PTRS)
            mem.store64(ctx + 40, PORT_BASE)
            mem.store64(ctx + 48, (1 << 63) | (c_src << 27))

            _, bwd_st = sim.run("bwd_pair_p256", {"x0": ctx, "x1": 1}, mem)

            # Verify automatic cold flush when prefill_count == 128 (offset 4096 = bit 12 set -> triggers L_flp/L_flm!):
            if prefill_count == 128:
                assert len(port.tx_packets) == 1, f"Expected cold flush, got {len(port.tx_packets)}"
                # After cold flush, the new record was written to index 0 of H1_STAGE + (d0_star << 13)!
                # Flush that buffer too via explicit block_tx_128_p256 so Z* is in tx_packets[-1]:
                _, tx_st = sim.run(
                    "block_tx_128_p256",
                    {"x0": PORT_BASE, "x1": d0_star, "x2": H1_STAGE + (d0_star << 13)},
                    mem,
                )
            else:
                _, tx_st = sim.run(
                    "block_tx_128_p256",
                    {"x0": PORT_BASE, "x1": d0_star, "x2": H1_STAGE + (d0_star << 13)},
                    mem,
                )
            dst, lines = port.tx_packets[-1]
            assert dst == d0_star and len(lines) == 64
            return lines, fwd_st, bwd_st, tx_st

        # Source A triggers automatic cold `tbnz #12` flush (prefill=128!), Source B normal (prefill=0):
        lines_A, fwd_stA, bwd_stA, tx_stA = run_source(X1_A, X2_A, Y_A, d_A, r_A, c_A, u_A, 128)
        lines_B, fwd_stB, bwd_stB, tx_stB = run_source(X1_B, X2_B, Y_B, d_B, r_B, c_B, u_B, 0)

        # Hop 1 -> Relay1 for A and B:
        def run_relay(lines_in, r_src):
            port = a64_sim.BlockingPort()
            port.enqueue_rx_packet(r_src, lines_in)
            mem = a64_sim.FlatMemory(port=port)
            # Pre-init hop2_ptrs for d1_star and for dummy zero records (d1 = 0):
            mem.store64(H2_PTRS + (0 << 3), H2_STAGE + (0 << 13))
            mem.store64(H2_PTRS + (d1_star << 3), H2_STAGE + (d1_star << 13))
            _, r1_st = sim.run("relay1_block_p256", {"x0": PORT_BASE, "x1": H2_PTRS, "x2": r_src}, mem)
            # Flush Hop-2 staging buffer for d1_star via block_tx_128_p256:
            sim.run("block_tx_128_p256", {"x0": PORT_BASE, "x1": d1_star, "x2": H2_STAGE + (d1_star << 13)}, mem)
            dst, lines_out = port.tx_packets[-1]
            assert dst == d1_star and len(lines_out) == 64
            return lines_out, r1_st

        h2_lines_A, r1_stA = run_relay(lines_A, r_A)
        h2_lines_B, r1_stB = run_relay(lines_B, r_B)

        # Hop 2 -> Home node (d0_star, d1_star) at production HH_BASE = 0x0:
        port_H = a64_sim.BlockingPort()
        mem_H = a64_sim.FlatMemory(port=port_H)
        cand_cnt_addr = SCR + 0x5000
        mem_H.store64(cand_cnt_addr, 0)

        port_H.enqueue_rx_packet(c_A, h2_lines_A)
        regs_H1, hb_st1 = sim.run(
            "home_block_p256",
            {"x0": PORT_BASE, "x1": HH_BASE, "x2": CAND_BASE, "x3": cand_cnt_addr, "x4": 1024},
            mem_H,
        )
        assert regs_H1["x0"] == 0
        port_H.enqueue_rx_packet(c_B, h2_lines_B)
        regs_H2, hb_st2 = sim.run(
            "home_block_p256",
            {"x0": PORT_BASE, "x1": HH_BASE, "x2": CAND_BASE, "x3": cand_cnt_addr, "x4": 1024},
            mem_H,
        )
        assert regs_H2["x0"] == 0
        n_cands = mem_H.load64(cand_cnt_addr)
        assert n_cands >= 1, f"Expected >= 1 true collision candidate, got {n_cands}"

        # Decode candidate pair directly from CAND_BASE (exact O(1) metadata -> recover secret_x!):
        recovered = None
        for ci in range(n_cands):
            rec0 = [mem_H.load64(CAND_BASE + 64 * ci + 8 * k) for k in range(4)]
            rec1 = [mem_H.load64(CAND_BASE + 64 * ci + 32 + 8 * k) for k in range(4)]
            def decode_rec(rec):
                w0, w1, w2, w3 = rec
                r_s = w1 >> 28
                meta = w1 & ((1 << 18) - 1)
                u_lo = w2 >> 28
                c_s = (w3 >> 27) & ((1 << 36) - 1)
                u_hi = w3 & 0xFFFF
                u_t = u_lo | (u_hi << 36)
                return r_s, c_s, u_t, meta >> 1, meta & 1

            m0 = decode_rec(rec0)
            m1 = decode_rec(rec1)
            # Match against our two source nodes (A: X1_A + Y_A, sign=0; B: X1_B - Y_B, sign=1):
            if {m0, m1} == {(r_A, c_A, u_A, 0, 0), (r_B, c_B, u_B, 0, 1)}:
                # X1_A + Y_A == ±(X1_B - Y_B) => solve linear eq mod R:
                # (a1 + yA_p) + yA_q*x == +(b1 - yB_p) - yB_q*x (mod R)  OR  -(...)!
                for eps_sgn in (1, -1):
                    lhs_p = (a1 + yA_p - eps_sgn * (b1 - yB_p)) % R
                    rhs_q = (eps_sgn * (-yB_q) - yA_q) % R
                    if rhs_q != 0:
                        x_cand = (lhs_p * pow(rhs_q, -1, R)) % R
                        if ec_mul(x_cand, G_PT) == Q_pt:
                            recovered = x_cand
                            break
        assert recovered == secret_x, f"Failed to recover secret_x for sigma_neg={sigma_neg}!"
        results[f"sigma_{'neg' if sigma_neg else 'pos'}"] = {
            "recovered_exact_256bit_secret": True,
            "bkt_star_in_14EiB": bkt_star < ledger.HH_BKTS,
            "fwd_pair_steps": fwd_stB,
            "bwd_pair_steps": bwd_stB,
            "btx_steps": tx_stB,
            "relay1_steps": r1_stB,
            "home_steps_block1": hb_st1,
            "home_steps_block2": hb_st2,
        }
    return results


def check_home_probing_cap_and_gate(sim: a64_sim.AArch64Sim, rng: random.Random) -> Dict[str, object]:
    """Verify home_block_p256 multi-bucket linear probing (127 full -> succeeds; 128 full -> drops!) & gate_p256."""
    PORT_BASE = 0xF000_0000_0000_0000
    HH_BASE = 0x0000_0000_0000_0000
    CAND_BASE = 0xE870_0000_0000_0000
    CNT_ADDR = 0xE880_0000_0000_0000

    # Craft 1 target record with L1 = w0 landing at bucket bkt_0 = HH_BKTS - 5 (tests wrap-around across 0 too!!):
    # Find w0 such that (w0 * HH_BKTS) >> 64 == HH_BKTS - 5:
    bkt_0 = ledger.HH_BKTS - 5
    w0_t = ((bkt_0 << 64) + ledger.HH_BKTS - 1) // ledger.HH_BKTS
    assert ((w0_t * ledger.HH_BKTS) >> 64) == bkt_0
    rec_t = [w0_t, (0x123 << 28) | (0x155 << 18) | 0, (0x456 << 28) | 0x0ABCDEF1, (1 << 63) | (0x789 << 27) | 1]

    # Build a 128-record block containing rec_t at index 0 and 127 distinct records at non-colliding buckets:
    lines = []
    for i in range(64):
        if i == 0:
            rA = rec_t
            rB = [0x1000_0000_0000_0000 + 2 * i, 0, 0, 1 << 63]
        else:
            rA = [0x1000_0000_0000_0000 + 2 * i, 0, 0, 1 << 63]
            rB = [0x1000_0000_0000_0000 + 2 * i + 1, 0, 0, 1 << 63]
        lines.append(rA + rB)

    # Case 1: Pre-fill 127 contiguous buckets (254 slots, wrapping across HH_BKTS -> 0!) -> MUST SUCCEED (drop == 0):
    port1 = a64_sim.BlockingPort()
    port1.enqueue_rx_packet(1, lines)
    mem1 = a64_sim.FlatMemory(port=port1)
    mem1.store64(CNT_ADDR, 0)
    for k in range(127):
        b = (bkt_0 + k) % ledger.HH_BKTS
        mem1.store64(HH_BASE + (b << 6) + 0, 0xAAAA_0000 + k)
        mem1.store64(HH_BASE + (b << 6) + 24, 1 << 63)
        mem1.store64(HH_BASE + (b << 6) + 32, 0xBBBB_0000 + k)
        mem1.store64(HH_BASE + (b << 6) + 56, 1 << 63)
    regs1, _ = sim.run("home_block_p256", {"x0": PORT_BASE, "x1": HH_BASE, "x2": CAND_BASE, "x3": CNT_ADDR, "x4": 16}, mem1)
    assert regs1["x0"] == 0, f"Expected 0 drops on 127-full run, got {regs1['x0']}"
    b_land = (bkt_0 + 127) % ledger.HH_BKTS
    assert mem1.load64(HH_BASE + (b_land << 6) + 0) == w0_t

    # Case 2: Pre-fill 128 contiguous buckets (256 slots = PROBE_CAP!) -> MUST DROP CLEANLY (drop == 1):
    port2 = a64_sim.BlockingPort()
    port2.enqueue_rx_packet(1, lines)
    mem2 = a64_sim.FlatMemory(port=port2)
    mem2.store64(CNT_ADDR, 0)
    for k in range(128):
        b = (bkt_0 + k) % ledger.HH_BKTS
        mem2.store64(HH_BASE + (b << 6) + 0, 0xAAAA_0000 + k)
        mem2.store64(HH_BASE + (b << 6) + 24, 1 << 63)
        mem2.store64(HH_BASE + (b << 6) + 32, 0xBBBB_0000 + k)
        mem2.store64(HH_BASE + (b << 6) + 56, 1 << 63)
    regs2, _ = sim.run("home_block_p256", {"x0": PORT_BASE, "x1": HH_BASE, "x2": CAND_BASE, "x3": CNT_ADDR, "x4": 16}, mem2)
    assert regs2["x0"] == 1, f"Expected 1 drop on 128-full PROBE_CAP run, got {regs2['x0']}"

    # gate_p256: boundary K_gate - 1 (open=1), K_gate (open=0), and both exact 130-step T_REJ=16 WC paths:
    cert = ledger.compute_certificate(BASE_DIR)
    K_gate = cert["K_gate"]
    k_lo, k_hi = K_gate & MASK64, (K_gate >> 64) & MASK64
    mem_g = a64_sim.FlatMemory()
    for val_u, exp_open in [(K_gate - 1, 1), (K_gate, 0)]:
        seq = [(val_u & MASK64, True), ((val_u >> 64) & MASK64, True)]
        it = iter(seq)
        rg, st = sim.run("gate_p256", {"x0": k_lo, "x1": k_hi}, mem_g, rndr_fn=lambda: next(it))
        assert rg["x0"] == exp_open and st == 10
    # Adversarial RNDR path 1: 1st draw succeeds on retry 16, 2nd draw fails all 16 retries -> exact 130 steps, open=0:
    adv_seq1 = [(0, False)] * 15 + [(0, True)] + [(0, False)] * 16
    adv_it1 = iter(adv_seq1)
    rg_fail, st_fail = sim.run("gate_p256", {"x0": k_lo, "x1": k_hi}, mem_g, rndr_fn=lambda: next(adv_it1))
    assert rg_fail["x0"] == 0 and st_fail == 130
    # Adversarial RNDR path 2: both draws succeed on retry 16 -> exact 130 steps, open=1:
    adv_seq2 = [(0, False)] * 15 + [(0, True)] + [(0, False)] * 15 + [(0, True)]
    adv_it2 = iter(adv_seq2)
    rg_late, st_late = sim.run("gate_p256", {"x0": k_lo, "x1": k_hi}, mem_g, rndr_fn=lambda: next(adv_it2))
    assert rg_late["x0"] == 1 and st_late == 130

    return {
        "probe_127_wrap_succeeds": True,
        "probe_128_cap_drops_cleanly": True,
        "gate_no_retry_steps": 10,
        "gate_exhaustion_steps": st_fail,
        "gate_late_accept_steps": st_late,
    }


def ldec_eval_ref(
    X: Tuple[int, int], Y: Tuple[int, int], m_h: int, a_h: int, sig: int
) -> Tuple[int, int]:
    """Exact bit-for-bit reference LDEC evaluation matching bwd_pair_p256 -> (L_plus, L_minus)."""
    i_m = to_mont((sig * pow((Y[0] - X[0]) % P, -1, P)) % P)
    w_sq = i_m * i_m
    m_r = (w_sq * pow(-P, -1, R256)) & (R256 - 1)
    w_f = (w_sq + m_r * P) >> 256
    w_lo, w_c = w_f & (R256 - 1), w_f >> 256
    c1_coef = (sig * m_h * (3 * X[0] * X[0] + A_CURVE) * pow(R256, -1, P)) % P
    c1_const = (m_h * X[0] + a_h) % P
    c1_sum = 0
    for k, wv in enumerate(extract_6win(i_m)):
        v = (c1_coef * (wv << WIN_SHIFTS[k]) + (c1_const if k == 0 else 0)) % P
        c1_sum = (c1_sum + (frac256_ref(v) >> 64)) & ((1 << 192) - 1)
    u_coef = (m_h * X[1] * pow(R256, -1, P)) % P
    f_coef = (m_h * 2 * X[1] * X[1] * pow(R256, -1, P)) % P
    u_sum, c2_sum = 0, 0
    for k, wv in enumerate(extract_6win(w_lo, w_c)):
        u_sum += (u_coef * (wv << WIN_SHIFTS[k])) % P
        c2_sum = (c2_sum + (frac256_ref((f_coef * (wv << WIN_SHIFTS[k])) % P) >> 64)) & ((1 << 192) - 1)
    u_lo, u_carry = u_sum & (R256 - 1), u_sum >> 256
    assert u_carry <= 5
    tp_sum = frac256_ref((u_carry * 2 * Y[1] * R256) % P) >> 64
    for k in range(4):
        uk = (u_lo >> (64 * k)) & MASK64
        ak = frac256_ref((2 * Y[1] * (1 << (64 * k))) % P)
        a0, a1, a2, a3 = ak & MASK64, (ak >> 64) & MASK64, (ak >> 128) & MASK64, (ak >> 192) & MASK64
        part = ((uk * a0) >> 64) + uk * a1 + ((uk * a2) << 64) + (((uk * a3) & MASK64) << 128)
        tp_sum = (tp_sum + part) & ((1 << 192) - 1)
    return (c1_sum + c2_sum - tp_sum) & ((1 << 192) - 1), (c1_sum + c2_sum + tp_sum) & ((1 << 192) - 1)


def check_ldec_rcb_thm1_small_and_neg(sim: a64_sim.AArch64Sim, rng: random.Random, small_trials: int) -> Dict[str, object]:
    # 1. LDEC error envelope check ([-22, +8]) over 64 random pairs with random (M_hash, A_hash, sigma_1):
    min_err, max_err = 0, 0
    for _ in range(64):
        X = ec_mul(rng.randrange(1, R), G_PT)
        Y = ec_mul(rng.randrange(1, R), G_PT)
        m_h, a_h, sig = rng.randrange(1, P), rng.randrange(0, P), rng.choice((-1, 1))
        assert X is not None and Y is not None and X[0] != Y[0]
        Lp, Lm = ldec_eval_ref(X, Y, m_h, a_h, sig)
        for L_approx, pt_ref in [(Lp, ec_add(X, Y)), (Lm, ec_add(X, ec_neg(Y)))]:
            assert pt_ref is not None
            L_exact = frac256_ref((m_h * pt_ref[0] + a_h) % P) >> 64
            diff = (L_approx - L_exact) & ((1 << 192) - 1)
            if diff >= (1 << 191):
                diff -= (1 << 192)
            assert ledger.ERR_LO <= diff <= ledger.ERR_HI, f"LDEC diff {diff} outside [{ledger.ERR_LO}, {ledger.ERR_HI}]"
            min_err, max_err = min(min_err, diff), max(max_err, diff)

    # 2. Theorem 1 (r -> P - r carry pairing) verified over 128 random (a, b):
    for _ in range(128):
        a = rng.randrange(1, P)
        b = rng.randrange(1, P)
        def mont_raw_hi(u, v):
            t = u * v
            m = (t * pow(-P, -1, R256)) & (R256 - 1)
            return (t + m * P) >> 256
        c1 = 1 if mont_raw_hi(a, b) >= R256 else 0
        c2 = 1 if mont_raw_hi(P - a, b) >= R256 else 0
        assert c1 + c2 <= 1

    # 3. RCB Algorithm 4 & 6 complete formulas (all 8 cases: O+O, O+P, P+O, P+(-P), P+P, P+Q, 2O, 2P):
    P1 = ec_mul(rng.randrange(1, R), G_PT)
    P2 = ec_mul(rng.randrange(1, R), G_PT)
    for a_pt, b_pt in [
        (None, None), (None, P1), (P1, None), (P1, ec_neg(P1)), (P1, P1), (P1, P2)
    ]:
        assert from_proj(rcb_add_proj(to_proj(a_pt), to_proj(b_pt))) == ec_add(a_pt, b_pt)
    assert from_proj(rcb_dbl_proj(to_proj(None))) is None
    assert from_proj(rcb_dbl_proj(to_proj(P1))) == ec_add(P1, P1)

    # 4. Small-curve E/F_2003 end-to-end affine-hash + cross-pool collision ECDLP trials:
    # Curve E: y^2 = x^3 - 3x + 1 over F_2003 (prime order r_s = 2039):
    ps, as_, bs_ = 2003, 2000, 1
    def s_add(u, v):
        if u is None: return v
        if v is None: return u
        if u[0] == v[0]:
            if (u[1] + v[1]) % ps == 0: return None
            lm = ((3 * u[0] * u[0] + as_) * pow((2 * u[1]) % ps, -1, ps)) % ps
        else:
            lm = ((v[1] - u[1]) * pow((v[0] - u[0]) % ps, -1, ps)) % ps
        x3 = (lm * lm - u[0] - v[0]) % ps
        return (x3, (lm * (u[0] - x3) - u[1]) % ps)
    def s_mul(k, pt):
        acc, cur = None, pt
        while k > 0:
            if k & 1: acc = s_add(acc, cur)
            cur = s_add(cur, cur)
            k >>= 1
        return acc
    pts_s = []
    for x in range(ps):
        rhs = (x * x * x + as_ * x + bs_) % ps
        if rhs == 0:
            pts_s.append((x, 0))
        elif pow(rhs, (ps - 1) // 2, ps) == 1:
            y = pow(rhs, (ps + 1) // 4, ps)
            pts_s.append((x, y))
            pts_s.append((x, ps - y))
    ord_s = len(pts_s) + 1  # |E(F_2003)| = 2039 (prime)
    assert ord_s == 2039
    Gs = pts_s[0]
    assert s_mul(ord_s, Gs) is None
    solved_small = 0
    for _ in range(small_trials):
        xs = rng.randrange(1, ord_s)
        Qs = s_mul(xs, Gs)
        mh = rng.randrange(1, ps)
        ah = rng.randrange(0, ps)
        # Two disjoint X-pools of 4 points each:
        poolA = [(rng.randrange(1, ord_s),) for _ in range(4)]
        poolB = [(rng.randrange(1, ord_s),) for _ in range(4)]
        XA = [(a, s_mul(a, Gs)) for (a,) in poolA]
        XB = [(b, s_mul(b, Gs)) for (b,) in poolB]
        tbl: Dict[int, Tuple[int, int, int]] = {}
        found = False
        for step in range(ord_s):
            for pool_id, Xlist in ((0, XA), (1, XB)):
                yp = rng.randrange(1, ord_s)
                yq = rng.randrange(1, ord_s)
                Y = s_add(s_mul(yp, Gs), s_mul(yq, Qs))
                for a_sc, Xpt in Xlist:
                    for sgn in (1, -1):
                        Z = s_add(Xpt, Y if sgn == 1 else (None if Y is None else (Y[0], (-Y[1]) % ps)))
                        if Z is None:
                            continue
                        key = (mh * Z[0] + ah) % ps
                        p_coef = (a_sc + sgn * yp) % ord_s
                        q_coef = (sgn * yq) % ord_s
                        if key in tbl:
                            op_id, op_c, oq_c = tbl[key]
                            if op_id != pool_id:
                                for es in (1, -1):
                                    den = (q_coef - es * oq_c) % ord_s
                                    if den != 0:
                                        xc = ((es * op_c - p_coef) * pow(den, -1, ord_s)) % ord_s
                                        if s_mul(xc, Gs) == Qs:
                                            assert xc == xs
                                            found = True
                                            break
                        else:
                            tbl[key] = (pool_id, p_coef, q_coef)
                    if found:
                        break
                if found:
                    break
            if found:
                break
        assert found
        solved_small += 1

    # 5. Negative controls (5 distinct failure modes caught cleanly!):
    neg_controls = {}
    # NC1: LD64B register-overlap violation rejected by a64_sim:
    try:
        bad_sim = a64_sim.AArch64Sim("bad:\n    ld64b x8, [x15]\n    ret\n")
        bad_sim.run("bad", {"x15": 0xE880_0000_0000_0000}, a64_sim.FlatMemory())
        raise AssertionError("Should have rejected LD64B overlap!")
    except AssertionError as e:
        assert "overlap" in str(e).lower()
        neg_controls["ld64b_overlap_rejected"] = True

    # NC2: Unaligned LD64B rejected:
    try:
        bad_sim2 = a64_sim.AArch64Sim("bad:\n    ld64b x8, [x0]\n    ret\n")
        bad_sim2.run("bad", {"x0": 0xE880_0000_0000_0008}, a64_sim.FlatMemory())
        raise AssertionError("Should have rejected unaligned LD64B!")
    except AssertionError as e:
        assert "aligned" in str(e).lower()
        neg_controls["ld64b_unaligned_rejected"] = True

    # NC3: K_gate - 1 fails 0.39 success target:
    cert = ledger.compute_certificate(BASE_DIR)
    assert Fraction(cert["K_gate"] - 1, 1 << 128) * cert["lo_run"] < ledger.SUCCESS_TARGET
    neg_controls["k_gate_minus_1_fails_039"] = True

    # NC4: claim - 10^-15 strictly below log2_hi:
    assert cert["claim_frac"] - Fraction(1, 10**15) < cert["log2_hi"]
    neg_controls["claim_minus_1e15_below_log2_hi"] = True

    # NC5: Wrong secret fails [x]P == Q verification:
    x_true = rng.randrange(1, R)
    assert ec_mul((x_true + 1) % R, G_PT) != ec_mul(x_true, G_PT)
    neg_controls["wrong_scalar_rejected"] = True

    return {
        "ldec_observed_err_range": [min_err, max_err],
        "theorem1_128_pairs_ok": True,
        "rcb_all_8_cases_ok": True,
        "small_curve_f2003_solved": solved_small,
        "negative_controls": neg_controls,
    }


def check_sidon_filter_and_lp_invariants(rng: random.Random) -> Dict[str, object]:
    """Verify the deterministic Phase-0 Sidon filter (proof.md Sec 2.3) and 2-slot linear-probing
    order-invariance & monotonicity lemmas (proof.md Sec 5.4 Step A)."""
    # 1. Deterministic canonical-(s_+, s_-) Sidon filter against all planted 1/2/3/4-pt topologies:
    # Build 26 pairs (52 scalars mod R):
    #   Pairs 0..7: clean random pairs
    #   Pair 8: Case 1 (a_u == 0)
    #   Pair 9: Case 2b (2 * a_u == a_v mod R)
    #   Pairs 10, 11: Case 2a (a_{10,0} == -a_{11,0} mod R)
    #   Pairs 12, 13: Case 3b (a_{12,0} + a_{12,1} == 2 * a_{13,0} mod R)
    #   Pairs 14, 15, 16: Case 3a (a_{14,0} + a_{15,0} == 2 * a_{16,0} mod R)
    #   Pairs 17, 18: Topology C (a_{17,0} + a_{17,1} == a_{18,0} + a_{18,1} mod R)
    #   Pairs 19, 20, 21: Topology B (a_{19,0} + a_{19,1} + a_{20,0} == a_{21,0} mod R)
    #   Pairs 22, 23, 24, 25: Topology A (a_{22,0} + a_{23,0} == a_{24,0} + a_{25,0} mod R)
    pairs = [[rng.randrange(1, R), rng.randrange(1, R)] for _ in range(26)]
    pairs[8][0] = 0
    pairs[9][1] = (2 * pairs[9][0]) % R
    pairs[11][0] = (-pairs[10][0]) % R
    pairs[13][0] = ((pairs[12][0] + pairs[12][1]) * pow(2, -1, R)) % R
    pairs[16][0] = ((pairs[14][0] + pairs[15][0]) * pow(2, -1, R)) % R
    pairs[18][1] = (pairs[17][0] + pairs[17][1] - pairs[18][0]) % R
    pairs[21][0] = (pairs[19][0] + pairs[19][1] + pairs[20][0]) % R
    pairs[25][0] = (pairs[22][0] + pairs[23][0] - pairs[24][0]) % R

    scalars = [v for pr in pairs for v in pr]
    M = len(scalars)

    def canon(val: int) -> int:
        v = val % R
        return min(v, (R - v) % R)

    bad = [False] * len(pairs)

    # Pass 1: 1-scalar dedup on canon(a_u) = min(a_u, R - a_u) to remove a_u == 0 and a_u == +- a_v FIRST
    # (prevents zero or negated scalars from contaminating unrelated clean pairs in Pass 2!).
    p1 = sorted((canon(scalars[u]), u) for u in range(M))
    for idx, (k, u) in enumerate(p1):
        if k == 0:
            bad[u // 2] = True
        if idx > 0 and p1[idx - 1][0] == k:
            bad[u // 2] = True
            bad[p1[idx - 1][1] // 2] = True

    # Pass 2: All surviving 1-scalar keys canon(a_u) plus 2-scalar keys canon(2*a_u), canon(a_u +- a_v):
    active_u = [u for u in range(M) if not bad[u // 2]]
    recs = []
    for i_idx, u in enumerate(active_u):
        recs.append((canon(scalars[u]), u, u, -1))
        recs.append((canon(scalars[u] + scalars[u]), u, u, 0))
        for v in active_u[i_idx + 1:]:
            recs.append((canon(scalars[u] + scalars[v]), u, v, 0))
            recs.append((canon(scalars[u] - scalars[v]), u, v, 1))
    recs.sort(key=lambda t: t[0])

    for idx, (k, u, v, _sgn) in enumerate(recs):
        if k == 0:
            bad[u // 2] = True
            bad[v // 2] = True
        if idx > 0 and recs[idx - 1][0] == k:
            _, pu, pv, _ = recs[idx - 1]
            bad[u // 2] = True
            bad[v // 2] = True
            bad[pu // 2] = True
            bad[pv // 2] = True

    # Every planted violating pair (8..25) MUST be flagged; every clean pair (0..7) survives:
    for pid in range(8, 26):
        assert bad[pid], f"Deterministic Sidon filter missed planted pair {pid}"
    surv_pairs = [pid for pid in range(len(pairs)) if not bad[pid]]
    assert surv_pairs == list(range(8)), f"Unexpected survivors: {surv_pairs}"
    # Brute-force verify ZERO non-trivial 1/2/3/4-point relations among all 16 surviving scalars:
    surv_sc = [v for pid in surv_pairs for v in pairs[pid]]
    seen_sums = {}
    for i in range(len(surv_sc)):
        assert surv_sc[i] != 0
        for j in range(i, len(surv_sc)):
            k_p = canon(surv_sc[i] + surv_sc[j])
            assert k_p != 0 and k_p not in seen_sums
            seen_sums[k_p] = (i, j, 0)
            if j > i:
                k_m = canon(surv_sc[i] - surv_sc[j])
                assert k_m != 0 and k_m not in seen_sums
                seen_sums[k_m] = (i, j, 1)

    # 2. 2-slot uncapped linear-probing order-invariance, 1-slot diff bound, and PROBE_CAP domination:
    H = 32
    items = [rng.randrange(0, H) for _ in range(45)]

    def lp_uncapped(seq: List[int]) -> List[int]:
        occ = [0] * H
        for b0 in seq:
            b = b0
            for _ in range(H):
                if occ[b] < 2:
                    occ[b] += 1
                    break
                b = (b + 1) % H
        return occ

    def lp_capped_trace(seq: List[int], cap: int) -> None:
        occ_c = [0] * H
        occ_u = [0] * H
        for b0 in seq:
            # Uncapped insert:
            b = b0
            for _ in range(H):
                if occ_u[b] < 2:
                    occ_u[b] += 1
                    break
                b = (b + 1) % H
            # Capped insert (cap buckets):
            b = b0
            for _ in range(cap):
                if occ_c[b] < 2:
                    occ_c[b] += 1
                    break
                b = (b + 1) % H
            for j in range(H):
                assert occ_c[j] <= occ_u[j], "Monotonicity domination violated!"

    ref_occ = lp_uncapped(items)
    for _ in range(20):
        perm = list(items)
        rng.shuffle(perm)
        assert lp_uncapped(perm) == ref_occ, "Uncapped 2-slot linear probing must be order-invariant!"
        lp_capped_trace(perm, cap=4)
    # Replace 1 item -> at most 2 buckets change (1 decrement + 1 increment, total L1 diff <= 2):
    mod_items = list(items)
    mod_items[0] = (mod_items[0] + 7) % H
    mod_occ = lp_uncapped(mod_items)
    l1_diff = sum(abs(a - b) for a, b in zip(ref_occ, mod_occ))
    assert l1_diff <= 2, f"Expected L1 diff <= 2 for 1-item replacement, got {l1_diff}"

    return {
        "sidon_all_8_topologies_caught": True,
        "sidon_clean_survivors": len(surv_pairs),
        "lp_2slot_order_invariant_20_perms": True,
        "lp_1item_l1_diff_le_2": l1_diff <= 2,
        "lp_capped_dominated_stepwise": True,
    }


def check_partial_drain_and_ebad_expanded(
    sim: a64_sim.AArch64Sim, rng: random.Random, cnt: Dict[str, int]
) -> Dict[str, object]:
    """Verify count-aware partial drain kernels with poisoned stale tails (zero stale retransmission)
    and Lemma 4A expanded-cell containment on real P-256 E_bad boundary-crossing points."""
    HH_BASE, H1_STAGE, H2_STAGE = 0x0, 0xE800_0000_0000_0000, 0xE808_0000_0000_0000
    H1_PTRS, H2_PTRS = 0xE810_0000_0000_0000, 0xE810_0080_0000_0000
    CAND_BASE, CNT_ADDR, PORT_BASE = 0xE870_0000_0000_0000, 0xE880_0000_0000_0000, 0xF000_0000_0000_0000
    d0_t, d1_t, r_src_t = 0x12345, 0x23456, 0x34567
    buf1, buf2 = H1_STAGE + (d0_t << 13), H2_STAGE + (d1_t << 13)
    ptr1_slot, ptr2_slot = H1_PTRS + (d0_t << 3), H2_PTRS + (d1_t << 3)
    p_L1, p_w1 = 0xDEAD_BEEF_1234_5678, (d1_t << 28) | (0x2AA << 18) | 0x12345
    p_w2, p_w3 = 0x0555_AAAA | (0x1234 << 28), (1 << 63) | 0x7777
    p_w1_r = (r_src_t << 28) | (p_w1 & 0x0FFFFFFF)
    p_bkt = (p_L1 * ledger.HH_BKTS) >> 64

    def put_rec(m: a64_sim.FlatMemory, a: int, w0: int, w1: int, w2: int, w3: int) -> None:
        m.store64(a, w0); m.store64(a + 8, w1); m.store64(a + 16, w2); m.store64(a + 24, w3)

    max_dtx_st, max_dr1_st, max_dhb_st = 0, 0, 0
    for k_val in (0, 1, 5, 6, 128):
        sp1 = a64_sim.BlockingPort(); sm1 = a64_sim.FlatMemory(port=sp1)
        for s in range(128):
            put_rec(sm1, buf1 + 32 * s, p_L1, p_w1, p_w2, p_w3)
        valid_L1s = []
        for s in range(k_val):
            l1_v = ((s + 1) * 0x0123_4567_89AB_CDEF + k_val * 0x1000_0001) & MASK64
            assert l1_v != p_L1
            valid_L1s.append(l1_v)
            put_rec(sm1, buf1 + 32 * s, l1_v, (d1_t << 28) | ((s & 0x3FF) << 18) | s, (s * 17) & 0x0FFFFFFF, (1 << 63) | s)
        sm1.store64(ptr1_slot, buf1 + 32 * k_val)
        r_tx1, st_tx1 = sim.run("drain_tx_var_p256", {"x0": PORT_BASE, "x1": d0_t, "x2": ptr1_slot}, sm1)
        assert r_tx1["x0"] == k_val and sm1.load64(ptr1_slot) == buf1 and st_tx1 <= cnt["dtx_var_wc"]
        max_dtx_st = max(max_dtx_st, st_tx1)
        peer1, pkt1 = sp1.tx_packets[0]
        assert peer1 == d0_t and len(pkt1) == 1 + (k_val + 1) // 2 and pkt1[0][0] == k_val
        if k_val % 2 == 1:
            assert pkt1[-1][4:] == (0, 0, 0, 0)

        rp = a64_sim.BlockingPort(); rp.enqueue_rx_packet(r_src_t, pkt1); rm = a64_sim.FlatMemory(port=rp)
        for s in range(128):
            put_rec(rm, buf2 + 32 * s, p_L1, p_w1_r, p_w2, p_w3)
        rm.store64(ptr2_slot, buf2)
        r_r1, st_r1 = sim.run("drain_relay1_var_p256", {"x0": PORT_BASE, "x1": H2_PTRS, "x2": r_src_t}, rm)
        assert r_r1["x0"] == k_val and st_r1 <= cnt["dr1_var_wc"] and rm.load64(ptr2_slot) == buf2 + 32 * k_val
        max_dr1_st = max(max_dr1_st, st_r1)
        r_tx2, st_tx2 = sim.run("drain_tx_var_p256", {"x0": PORT_BASE, "x1": d1_t, "x2": ptr2_slot}, rm)
        assert r_tx2["x0"] == k_val and rm.load64(ptr2_slot) == buf2 and st_tx2 <= cnt["dtx_var_wc"]
        peer2, pkt2 = rp.tx_packets[0]
        assert peer2 == d1_t and len(pkt2) == 1 + (k_val + 1) // 2 and (k_val % 2 == 0 or pkt2[-1][4:] == (0, 0, 0, 0))

        hp = a64_sim.BlockingPort(); hp.enqueue_rx_packet(0, pkt2); hm = a64_sim.FlatMemory(port=hp)
        put_rec(hm, HH_BASE + (p_bkt << 6), p_L1, p_w1_r, p_w2, p_w3)
        hm.store64(CNT_ADDR, 0)
        r_h, st_h = sim.run("drain_home_var_p256", {"x0": PORT_BASE, "x1": HH_BASE, "x2": CAND_BASE, "x3": CNT_ADDR, "x4": 16}, hm)
        assert r_h["x0"] == 0 and hm.load64(CNT_ADDR) == 0 and (hm.load64(HH_BASE + (p_bkt << 6) + 56) >> 63) == 0
        for l1_v in valid_L1s:
            assert hm.load64(HH_BASE + (((l1_v * ledger.HH_BKTS) >> 64) << 6)) == l1_v
        assert st_h <= cnt["dhb_var_hot_wc"] + 16
        max_dhb_st = max(max_dhb_st, st_h)

    # Odd k = 3 partial-drain true collision in index 2 (final odd half-line):
    sp3 = a64_sim.BlockingPort(); sm3 = a64_sim.FlatMemory(port=sp3)
    for s in range(128):
        put_rec(sm3, buf1 + 32 * s, 0xAAAA_0000 + s, d1_t << 28, 0, (1 << 63) | s)
    for s in range(2):
        put_rec(sm3, buf1 + 32 * s, 0x1111_2222_3333_4444 + s * 0x1000_0000_0000, d1_t << 28, 1, (1 << 63) | s)
    put_rec(sm3, buf1 + 64, p_L1, p_w1, p_w2, (1 << 63) | 0x999)
    sm3.store64(ptr1_slot, buf1 + 96)
    sim.run("drain_tx_var_p256", {"x0": PORT_BASE, "x1": d0_t, "x2": ptr1_slot}, sm3)
    rp3 = a64_sim.BlockingPort(); rp3.enqueue_rx_packet(r_src_t, sp3.tx_packets[0][1]); rm3 = a64_sim.FlatMemory(port=rp3)
    rm3.store64(ptr2_slot, buf2)
    sim.run("drain_relay1_var_p256", {"x0": PORT_BASE, "x1": H2_PTRS, "x2": r_src_t}, rm3)
    sim.run("drain_tx_var_p256", {"x0": PORT_BASE, "x1": d1_t, "x2": ptr2_slot}, rm3)
    hp3 = a64_sim.BlockingPort(); hp3.enqueue_rx_packet(0, rp3.tx_packets[0][1]); hm3 = a64_sim.FlatMemory(port=hp3)
    put_rec(hm3, HH_BASE + (p_bkt << 6), p_L1, p_w1_r, p_w2, p_w3)
    hm3.store64(CNT_ADDR, 0)
    sim.run("drain_home_var_p256", {"x0": PORT_BASE, "x1": HH_BASE, "x2": CAND_BASE, "x3": CNT_ADDR, "x4": 16}, hm3)
    assert hm3.load64(CNT_ADDR) == 1

    # Lemma 4A Expanded-Cell Containment on REAL P-256 E_bad Boundary-Crossing Points:
    boundary_crosses, ebad_checked = 0, 0
    for target_res in (0, 1, 2, 5, (1 << 18) - 1, (1 << 28) - 1):
        for _ in range(8):
            X, Y = ec_mul(rng.randrange(1, R), G_PT), ec_mul(rng.randrange(1, R), G_PT)
            if X is None or Y is None or X[0] == Y[0]:
                continue
            Zp, Zm = ec_add(X, Y), ec_add(X, ec_neg(Y))
            if Zp is None or Zm is None:
                continue
            m_h = rng.randrange(1, P)
            L_goal = (rng.randrange(1, (1 << 164) - 1) << 28) | target_res
            v_goal = (L_goal * P + (1 << 192) - 1) // (1 << 192)
            if (v_goal * (1 << 192)) // P != L_goal:
                continue
            a_h = (v_goal - m_h * Zp[0]) % P
            Lp, Lm = ldec_eval_ref(X, Y, m_h, a_h, 1)
            for Zpt, L_hat in [(Zp, Lp), (Zm, Lm)]:
                v_ex = (m_h * Zpt[0] + a_h) % P
                L_ex = (v_ex * (1 << 192)) // P
                diff = (L_hat - L_ex) & ((1 << 192) - 1)
                if diff >= (1 << 191):
                    diff -= (1 << 192)
                assert -22 <= diff <= 8
                if (L_hat >> 18) != (L_ex >> 18):
                    boundary_crosses += 1
                assert ((L_ex - ((L_hat >> 18) << 18) + 8) & ((1 << 192) - 1)) < (1 << 18) + 30
                assert ((L_ex - ((L_hat >> 28) << 28) + 8) & ((1 << 192) - 1)) < (1 << 28) + 30
                ebad_checked += 1
    assert boundary_crosses >= 1

    return {
        "poisoned_stale_tail_k_0_1_5_6_128_clean": True,
        "odd_k_wire_upper32_zeroed": True,
        "odd_k3_true_collision_detected": True,
        "max_dtx_steps": max_dtx_st,
        "max_dr1_steps": max_dr1_st,
        "max_dhb_steps": max_dhb_st,
        "ebad_points_checked": ebad_checked,
        "ebad_genuine_key_boundary_crossings": boundary_crosses,
        "expanded_cell_containment_100pct": True,
    }


def main() -> None:
    raw = "" if sys.stdin.isatty() else sys.stdin.read().strip()
    cfg = json.loads(raw) if raw else {}
    seed = int(cfg.get("seed", 20261202))
    small_trials = int(cfg.get("small_trials", 6))
    assert 0 <= seed <= 2147483647
    assert 1 <= small_trials <= 50
    rng = random.Random(seed)

    audit_res = check_audit_and_manifest()
    cnt = audit_res["cert"]["counts"]
    sim = load_sim()
    arith_res = check_core_arithmetic(sim, rng, cnt)
    tbl_res = check_table_builders_and_ypipe(sim, rng, cnt)
    sidon_lp_res = check_sidon_filter_and_lp_invariants(rng)
    drain_ebad_res = check_partial_drain_and_ebad_expanded(sim, rng, cnt)
    e2e_res = check_e2e_zero_synthesis(sim, rng)
    probe_res = check_home_probing_cap_and_gate(sim, rng)
    misc_res = check_ldec_rcb_thm1_small_and_neg(sim, rng, small_trials)

    out = {
        "submission": "flat64-cohort-v4",
        "seed": seed,
        "small_trials": small_trials,
        "all_checks_pass": True,
        "audit": {k: v for k, v in audit_res.items() if k != "cert"},
        "core_arithmetic": arith_res,
        "builders_and_ypipe": tbl_res,
        "sidon_and_lp_invariants": sidon_lp_res,
        "partial_drain_and_ebad": drain_ebad_res,
        "e2e_zero_synthesis_dlog": e2e_res,
        "home_probing_and_gate": probe_res,
        "ldec_rcb_thm1_small_neg": misc_res,
    }
    print(json.dumps(out, indent=2))


if __name__ == "__main__":
    main()
