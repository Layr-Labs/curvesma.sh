#!/usr/bin/env python3
"""Self-contained verification harness for flat64-cohort-v10 (p256-ecdlp).
Runs in direct repo or Docker snapshot (/snapshot/entrypoint.py + files/), stdlib only.
Reads optional JSON on stdin: {"seed": int, "small_trials": int}.
"""

from __future__ import annotations
from fractions import Fraction
import hashlib
import json
import os
import random
import sys
from typing import Dict, List, Optional, Tuple

_HERE = os.path.dirname(os.path.abspath(__file__))
BASE_DIR = os.path.join(_HERE, "files") if os.path.isdir(os.path.join(_HERE, "files")) else _HERE
if BASE_DIR not in sys.path:
    sys.path.insert(0, BASE_DIR)

import a64_sim
import ledger

P, R, R256, EPS = ledger.P, ledger.R, ledger.R256, ledger.EPS
MASK64 = (1 << 64) - 1
A_CURVE = P - 3
B_CURVE = 0x5AC635D8AA3A93E7B3EBBD55769886BC651D06B0CC53B0F63BCE3C3E27D2604B
GX = 0x6B17D1F2E12C4247F8BCE6E563A440F277037D812DEB33A0F4A13945D898C296
GY = 0x4FE342E2FE1A7F9B8EE7EB4A7C0F9E162BCE33576B315ECECBB6406837BF51F5
G_PT = (GX, GY)
WIN_SHIFTS = (0, 43, 86, 128, 171, 214)

# P-256 reference arithmetic & complete RCB formulas (Alg 4 & 6)
def to_mont(x: int) -> int:
    return (x * R256) % P

def from_mont(x: int) -> int:
    return (x * pow(R256, -1, P)) % P

def mont_mul_ref(a: int, b: int) -> int:
    return (a * b * pow(R256, -1, P)) % P

def frac256_ref(v: int) -> int:
    return ((v % P) * R256) // P

def ec_add(p1: Optional[Tuple[int, int]], p2: Optional[Tuple[int, int]]) -> Optional[Tuple[int, int]]:
    if p1 is None: return p2
    if p2 is None: return p1
    x1, y1 = p1; x2, y2 = p2
    if x1 == x2:
        if (y1 + y2) % P == 0: return None
        lam = ((3 * x1 * x1 + A_CURVE) * pow((2 * y1) % P, -1, P)) % P
    else:
        lam = ((y2 - y1) * pow((x2 - x1) % P, -1, P)) % P
    x3 = (lam * lam - x1 - x2) % P
    return (x3, (lam * (x1 - x3) - y1) % P)

def ec_neg(pt: Optional[Tuple[int, int]]) -> Optional[Tuple[int, int]]:
    return None if pt is None else (pt[0], (-pt[1]) % P)

def ec_mul(k: int, pt: Optional[Tuple[int, int]]) -> Optional[Tuple[int, int]]:
    k %= R; acc, cur = None, pt
    while k > 0:
        if k & 1: acc = ec_add(acc, cur)
        cur = ec_add(cur, cur); k >>= 1
    return acc

def rcb_add_proj(p1: Tuple[int, int, int], p2: Tuple[int, int, int]) -> Tuple[int, int, int]:
    X1, Y1, Z1 = p1; X2, Y2, Z2 = p2
    t0 = (X1 * X2) % P; t1 = (Y1 * Y2) % P; t2 = (Z1 * Z2) % P
    t3 = (((X1 + Y1) % P) * ((X2 + Y2) % P) - (t0 + t1)) % P
    t4 = (((Y1 + Z1) % P) * ((Y2 + Z2) % P) - (t1 + t2)) % P
    Y3 = (((X1 + Z1) % P) * ((X2 + Z2) % P) - (t0 + t2)) % P
    X3 = (Y3 - (B_CURVE * t2) % P) % P; X3 = (3 * X3) % P
    Z3 = (t1 - X3) % P; X3 = (t1 + X3) % P
    Y3 = (3 * ((B_CURVE * Y3) % P - 3 * t2 - t0)) % P
    t0 = (3 * t0 - 3 * t2) % P
    return ((t3 * X3 - t4 * Y3) % P, (X3 * Z3 + t0 * Y3) % P, (t4 * Z3 + t3 * t0) % P)

def rcb_dbl_proj(p1: Tuple[int, int, int]) -> Tuple[int, int, int]:
    X, Y, Z = p1
    t0 = (X * X) % P; t1 = (Y * Y) % P; t2 = (Z * Z) % P
    t3 = (2 * X * Y) % P; Z3 = (2 * X * Z) % P
    Y3 = (3 * ((B_CURVE * t2) % P - Z3)) % P
    X3 = (t1 - Y3) % P; Y3 = (t1 + Y3) % P
    Y3 = (X3 * Y3) % P; X3 = (X3 * t3) % P
    Z3 = (3 * ((B_CURVE * Z3) % P - 3 * t2 - t0)) % P
    t0 = ((3 * t0 - 3 * t2) * Z3) % P; Y3 = (Y3 + t0) % P
    t0 = (2 * Y * Z) % P
    return ((X3 - t0 * Z3) % P, Y3, (4 * t0 * t1) % P)

def to_proj(pt: Optional[Tuple[int, int]]) -> Tuple[int, int, int]:
    return (0, 1, 0) if pt is None else (pt[0], pt[1], 1)

def from_proj(p: Tuple[int, int, int]) -> Optional[Tuple[int, int]]:
    X, Y, Z = p
    if Z % P == 0: return None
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

def put_rec(m: a64_sim.FlatMemory, a: int, w0: int, w1: int, w2: int, w3: int) -> None:
    m.store64(a, w0); m.store64(a + 8, w1); m.store64(a + 16, w2); m.store64(a + 24, w3)

def write_tree_cfg(m: a64_sim.FlatMemory, addr: int, bar_port: int, idx: int, size: int) -> None:
    ch = [k for k in (2 * idx + 1, 2 * idx + 2) if k < size]
    parent = ((idx - 1) // 2) if idx > 0 else MASK64
    m.store64(addr, bar_port); m.store64(addr + 8, len(ch)); m.store64(addr + 16, parent)
    m.store64(addr + 24, ch[0] if len(ch) > 0 else 0); m.store64(addr + 32, ch[1] if len(ch) > 1 else 0)

def extract_6win(val: int, carry: int = 0) -> List[int]:
    return [
        val & ((1 << 43) - 1), (val >> 43) & ((1 << 43) - 1),
        (val >> 86) & ((1 << 42) - 1), (val >> 128) & ((1 << 43) - 1),
        (val >> 171) & ((1 << 43) - 1), ((val >> 214) & ((1 << 42) - 1)) | (carry << 42),
    ]

def load_sim() -> a64_sim.AArch64Sim:
    txt = "\n".join(
        open(os.path.join(BASE_DIR, fn), encoding="utf-8").read()
        for fn in ("field_fwd_p256.s", "bwd_emit_p256.s", "route_home_p256.s")
    )
    return a64_sim.AArch64Sim(txt)

def _run_pair_batch(
    sim: a64_sim.AArch64Sim, mem: a64_sim.FlatMemory, scr: int, tbl_base: int,
    h1_ptrs: int, node_ctx: int, x1_pt: Tuple[int, int], x2_pt: Tuple[int, int],
    y_pt: Tuple[int, int], d_star: int, m_hash: int, a_hash: int, sigma_neg: int,
    r_blind: int, u_tot: int, tag_w3: int,
) -> Tuple[int, int]:
    y_entry = scr + 0x1000
    u256_store(mem, scr + 0x100, to_mont(y_pt[0])); u256_store(mem, scr + 0x120, to_mont(y_pt[1]))
    sim.run("yprep_p256", {"x0": y_entry, "x1": scr + 0x100, "x2": scr + 0x120, "x3": u_tot, "x4": sigma_neg}, mem)
    tau_b, c1_1, cb_1, c1_2, cb_2 = _populate_sparse_pair_tables(mem, tbl_base, x1_pt, x2_pt, y_pt, m_hash, a_hash, sigma_neg)
    for k in range(6): mem.store64(scr + 0x2000 + 8 * k, tau_b[k])
    for c in range(7): u256_store(mem, scr + 0x2100 + 32 * c, (c * EPS) % R256)
    u256_store(mem, scr + 0x2200, to_mont(r_blind))
    _, fwd_st = sim.run("fwd_pair_p256", {"x0": y_entry, "x1": scr + 0x2000, "x2": scr + 0x3000, "x3": scr + 0x2200, "x4": 1, "x5": scr + 0x2100}, mem)
    sim.run("gfp_inv_p256", {"x0": scr + 0x2300, "x1": scr + 0x2200}, mem)
    pmeta = scr + 0x4000
    for k in range(6):
        mem.store64(pmeta + 8 * k, c1_1[k]); mem.store64(pmeta + 64 + 8 * k, cb_1[k])
        mem.store64(pmeta + 128 + 8 * k, c1_2[k]); mem.store64(pmeta + 192 + 8 * k, cb_2[k])
    u256_store(mem, pmeta + 256, (-to_mont(x2_pt[0])) % P); mem.store64(pmeta + 288, d_star)
    for j in range(4): mem.store64(pmeta + 296 + 8 * j, j)
    bctx = scr + 0x4200
    for i, v in enumerate((y_entry, pmeta, scr + 0x3000, scr + 0x2300, h1_ptrs, node_ctx, tag_w3)):
        mem.store64(bctx + 8 * i, v)
    _, bwd_st = sim.run("bwd_pair_p256", {"x0": bctx, "x1": 1}, mem)
    return fwd_st, bwd_st

def check_audit_and_manifest() -> Dict[str, object]:
    audit = json.load(open(os.path.join(BASE_DIR, "encoding_audit.json"), encoding="utf-8"))
    tot = 0
    for u in audit["units"]:
        raw = open(os.path.join(BASE_DIR, u["file"]), "rb").read()
        assert len(raw) == u["bytes"] and hashlib.sha256(raw).hexdigest() == u["sha256"]
        assert u["clang_rc"] == 0 and u["text_bytes"] == 4 * u["static_insns"]
        tot += u["static_insns"]
    assert tot == audit["total_static_insns"]
    cert = ledger.compute_certificate(BASE_DIR)
    sub_path = os.path.join(BASE_DIR, "submission.json")
    sub_ok = False
    if os.path.exists(sub_path):
        sc = json.load(open(sub_path, encoding="utf-8"))["claims"][0]["score"]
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
        "hw_fifo_bytes_per_node": a64_sim.PortBank().total_fifo_bytes(),
        "submission_json_checked": sub_ok,
        "cert": cert,
    }


def check_core_arithmetic(sim: a64_sim.AArch64Sim, rng: random.Random, cnt: Dict[str, int]) -> Dict[str, object]:
    mem, base = a64_sim.FlatMemory(), 0xE880_0000_0000_0000
    mul_steps, sqr_steps = [], []
    adv_vals = [0, 1, P - (1 << 128), P - (1 << 192), P - (1 << 224), P - 1, (1 << 96) - 1, P - (1 << 64),
                0xFFFFFFFF00000000FFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFF]
    for a in adv_vals + [rng.randrange(1, P) for _ in range(8)]:
        b = P - (1 << 64) if a == (1 << 96) - 1 else rng.randrange(1, P)
        u256_store(mem, base, a); u256_store(mem, base + 32, b)
        _, st = sim.run("gfp_mul_p256", {"x0": base + 64, "x1": base, "x2": base + 32}, mem)
        mul_steps.append(st); got_m = u256_load(mem, base + 64)
        assert st == cnt["gfp_mul_wc"] and got_m < P and got_m == mont_mul_ref(a, b)
        _, st = sim.run("gfp_sqr_p256", {"x0": base + 96, "x1": base}, mem)
        sqr_steps.append(st); got_s = u256_load(mem, base + 96)
        assert st == cnt["gfp_sqr_wc"] and got_s < P and got_s == mont_mul_ref(a, a)
        sim.run("gfp_shl64_mod_p", {"x0": base + 128, "x1": base}, mem)
        assert u256_load(mem, base + 128) == (a << 64) % P
        sim.run("yprep_frac256_p256", {"x0": base + 160, "x1": base}, mem)
        assert u256_load(mem, base + 160) == frac256_ref(a)
    u256_store(mem, base, P - (1 << 128)); sim.run("gfp_sqr_p256", {"x0": base + 96, "x1": base}, mem)
    assert u256_load(mem, base + 96) == 1
    u256_store(mem, base, 5); u256_store(mem, base + 32, 12)
    _, sub_wc_st = sim.run("gfp_sub_mod_p", {"x0": base + 64, "x1": base, "x2": base + 32}, mem)
    assert u256_load(mem, base + 64) == (5 - 12) % P and sub_wc_st == cnt["gfp_sub_wc"]
    a_inv, inv_st = rng.randrange(1, P), 0
    for iv in [to_mont(a_inv), 0, P, P + 1, R256 - 1]:
        u256_store(mem, base, iv); _, st_i = sim.run("gfp_inv_p256", {"x0": base + 64, "x1": base}, mem)
        assert st_i <= cnt["gfp_inv_wc"] and u256_load(mem, base) == iv
        got_raw = u256_load(mem, base + 64)
        exp_raw = 0 if (iv % P == 0) else (pow(iv % P, -1, P) * (R256 * R256 % P)) % P
        assert got_raw < P and got_raw == exp_raw
        if iv == to_mont(a_inv): inv_st = st_i
        else: assert st_i == inv_st
    u256_store(mem, base, R256 - 1); sim.run("gfp_inv_p256", {"x0": base, "x1": base}, mem)
    assert u256_load(mem, base) == (pow((R256 - 1) % P, -1, P) * (R256 * R256 % P)) % P

    pts_addr, step_addr, scr_addr = base + 0x1000, base + 0x4000, base + 0x8000
    yc_steps = {}
    for B_lanes in (1, 4, 64):
        lanes, steps_pts = [], []
        for i in range(B_lanes):
            pt, sp = ec_mul(rng.randrange(1, R), G_PT), ec_mul(rng.randrange(1, R), G_PT)
            assert pt is not None and sp is not None and pt[0] != sp[0]
            lanes.append(pt); steps_pts.append(sp)
            u256_store(mem, pts_addr + 64 * i, to_mont(pt[0]))
            u256_store(mem, pts_addr + 64 * i + 32, to_mont(pt[1]))
            u256_store(mem, step_addr + 64 * i, to_mont(sp[0]))
            u256_store(mem, step_addr + 64 * i + 32, to_mont(sp[1]))
        _, st_b = sim.run("ychain_batch_p256", {"x0": pts_addr, "x1": step_addr, "x2": scr_addr, "x3": B_lanes}, mem)
        assert st_b <= cnt["ychain_const_wc"] + B_lanes * cnt["ychain_per_lane_wc"]
        yc_steps[B_lanes] = st_b
        for i, (pt, sp) in enumerate(zip(lanes, steps_pts)):
            exp = ec_add(pt, sp); assert exp is not None
            ux_m, uy_m = u256_load(mem, pts_addr + 64 * i), u256_load(mem, pts_addr + 64 * i + 32)
            assert ux_m < P and uy_m < P and (from_mont(ux_m), from_mont(uy_m)) == exp
    slope_60 = (yc_steps[64] - yc_steps[4]) / 60.0
    assert 770.0 <= slope_60 <= float(cnt["ychain_per_lane_wc"])

    # Live single-segment strided-lane binary-doubling Y-chain schedule (B=16 lanes, 48 consecutive Y_c(u)):
    bc, cc, sc_s = rng.randrange(1, R), rng.randrange(1, R), rng.randrange(1, R)
    Q_seg = ec_mul(rng.randrange(1, R), G_PT)
    y0_seg = ec_add(ec_mul(bc, G_PT), ec_mul(cc, Q_seg))
    s_ch = [ec_mul(sc_s, G_PT)]
    for _ in range(4): s_ch.append(from_proj(rcb_dbl_proj(to_proj(s_ch[-1]))))
    u256_store(mem, pts_addr, to_mont(y0_seg[0])); u256_store(mem, pts_addr + 32, to_mont(y0_seg[1]))
    for k_r in range(4):
        mk = 1 << k_r
        for j in range(mk):
            for w in range(8): mem.store64(pts_addr + 64 * (mk + j) + 8 * w, mem.load64(pts_addr + 64 * j + 8 * w))
            u256_store(mem, step_addr + 64 * j, to_mont(s_ch[k_r][0]))
            u256_store(mem, step_addr + 64 * j + 32, to_mont(s_ch[k_r][1]))
        _, st_r = sim.run("ychain_batch_p256", {"x0": pts_addr + 64 * mk, "x1": step_addr, "x2": scr_addr, "x3": mk}, mem)
        assert st_r <= cnt["ychain_const_wc"] + mk * cnt["ychain_per_lane_wc"]
    for j in range(16):
        u256_store(mem, step_addr + 64 * j, to_mont(s_ch[4][0])); u256_store(mem, step_addr + 64 * j + 32, to_mont(s_ch[4][1]))
    for b_idx in range(3):
        if b_idx > 0:
            _, st_sb = sim.run("ychain_batch_p256", {"x0": pts_addr, "x1": step_addr, "x2": scr_addr, "x3": 16}, mem)
            assert st_sb <= cnt["ychain_const_wc"] + 16 * cnt["ychain_per_lane_wc"]
        for j in range(16):
            exp_u = ec_add(ec_mul((bc + (16 * b_idx + j) * sc_s) % R, G_PT), ec_mul(cc, Q_seg))
            assert (from_mont(u256_load(mem, pts_addr + 64 * j)), from_mont(u256_load(mem, pts_addr + 64 * j + 32))) == exp_u

    y_pt = ec_mul(rng.randrange(1, R), G_PT); assert y_pt is not None
    yprep_steps = {}
    for case_i, (tx_m, ty_std) in enumerate([(to_mont(y_pt[0]), y_pt[1]), (P - (1 << 128), y_pt[1])]):
        u256_store(mem, base + 0x400, tx_m); u256_store(mem, base + 0x420, to_mont(ty_std))
        for sig_neg in (0, 1):
            yp_addr = base + 0x18000 + sig_neg * 0x400
            _, yp_st = sim.run("yprep_p256", {"x0": yp_addr, "x1": base + 0x400, "x2": base + 0x420, "x3": 0x12345, "x4": sig_neg}, mem)
            assert yp_st <= cnt["yprep_wc"]
            if case_i == 0: yprep_steps[sig_neg] = yp_st
            t2_exp = mont_mul_ref(tx_m, tx_m)
            if sig_neg: t2_exp = (-t2_exp) % P
            t2_got = u256_load(mem, yp_addr + 160)
            assert t2_got < P and t2_got == t2_exp
            if case_i == 1 and sig_neg == 1: assert t2_got == P - 1
            for k in range(4):
                assert u256_load(mem, yp_addr + 32 * k) == frac256_ref((2 * ty_std * (1 << (64 * k))) % P)
            for c in range(6):
                cf_got = (
                    mem.load64(yp_addr + 256 + 64 * c)
                    | (mem.load64(yp_addr + 256 + 64 * c + 8) << 64)
                    | (mem.load64(yp_addr + 256 + 64 * c + 16) << 128)
                )
                assert cf_got == (frac256_ref((c * 2 * ty_std * R256) % P) >> 64)

    m1_cases = [(rng.randrange(1, P), rng.randrange(1, P), rng.randrange(1, 1 << 58)) for _ in range(8)] + [
        (P - 1, P - 1, (1 << 58) - 1), (R256 - 1, R256 - 1, (1 << 58) - 1),
        (P + 1, R256 - 1, (1 << 58) - 1), (P - 1, (1 << 255) | ((1 << 64) - 1), (1 << 58) - 1),
    ]
    for i1, i12, ds in m1_cases:
        u256_store(mem, base + 0, i1); u256_store(mem, base + 32, i12)
        sim.run("mont1_delta_add_p256", {"x0": base + 64, "x1": base + 0, "x2": base + 32, "x3": ds}, mem)
        got = u256_load(mem, base + 64)
        assert got < R256 and got % P == (i1 + i12 * ds * pow(1 << 64, -1, P)) % P

    zva_addr = base + 0x20000
    mem.store64(zva_addr, 0xDEADBEEF); mem.store64(zva_addr + 16376, 0xCAFEBABE)
    _, zva_st = sim.run("zero_zva_256", {"x0": zva_addr, "x1": 1}, mem)
    assert mem.load64(zva_addr) == 0 and mem.load64(zva_addr + 16376) == 0

    return {
        "gfp_mul_exact_steps": max(mul_steps), "gfp_sqr_exact_steps": max(sqr_steps),
        "gfp_sub_borrow_wc_steps": sub_wc_st, "gfp_inv_exact_steps": inv_st,
        "canonical_p_minus_2p128_yprep_neg_ok": True, "lazy_gfp_inv_p_p1_r1_ok": True,
        "ychain_steps_B1": yc_steps[1], "ychain_steps_B4": yc_steps[4], "ychain_steps_B64": yc_steps[64],
        "ychain_emp_slope_per_lane": round(slope_60, 2), "strided_lane_48_consecutive_ok": True,
        "yprep_max_steps": max(yprep_steps.values()), "zva_16kib_steps": zva_st,
    }


# 2. Table builders + concurrent 3-node cohort Y-pipeline (1-pkt FIFOs)
def check_table_builders_and_concurrent_ypipe(sim: a64_sim.AArch64Sim, rng: random.Random, cnt: Dict[str, int]) -> Dict[str, object]:
    mem, base = a64_sim.FlatMemory(), 0xE880_0000_0000_0000
    for s_t, b_t in [(P - 1 - rng.randrange(1, 1000), P - 1 - rng.randrange(1, 1000)), (rng.randrange(1, P), rng.randrange(0, P))]:
        u256_store(mem, base, s_t); u256_store(mem, base + 32, b_t)
        sim.run("tbld_tau0_p256", {"x0": base + 0x1000, "x1": base, "x2": base + 32, "x3": 8}, mem)
        for k in range(8): assert u256_load(mem, base + 0x1000 + 64 * k) == (b_t + k * s_t) % P
    s_c1, b_c1 = rng.randrange(0, R256), rng.randrange(0, R256)
    u256_store(mem, base, s_c1); u256_store(mem, base + 32, b_c1)
    sim.run("tbld_c1_p256", {"x0": base + 0x2000, "x1": base, "x2": base + 32, "x3": 8}, mem)
    for k in range(8):
        g = mem.load64(base + 0x2000 + 64 * k) | (mem.load64(base + 0x2000 + 64 * k + 8) << 64) | (mem.load64(base + 0x2000 + 64 * k + 16) << 128)
        assert g == (((b_c1 + k * s_c1) & (R256 - 1)) >> 64)
    for s_u, s_f in [(P - 1 - rng.randrange(1, 1000), R256 - 1 - rng.randrange(1, 1000)), (rng.randrange(1, P), rng.randrange(0, R256))]:
        u256_store(mem, base, s_u); u256_store(mem, base + 32, s_f)
        sim.run("tbld_comb_p256", {"x0": base + 0x3000, "x1": base, "x2": base + 32, "x3": 8}, mem)
        for k in range(8):
            assert u256_load(mem, base + 0x3000 + 64 * k) == (k * s_u) % P
            g = mem.load64(base + 0x3000 + 64 * k + 32) | (mem.load64(base + 0x3000 + 64 * k + 40) << 64) | (mem.load64(base + 0x3000 + 64 * k + 48) << 128)
            assert g == (((k * s_f) & (R256 - 1)) >> 64)

    # Concurrent 1x3 cohort Y-pipeline + cross-traffic + distributed binary-tree quiescence (n_children=2!):
    mesh = a64_sim.MeshClusterSim(sim, rows=1, cols=3)
    HH_BASE, H2_STAGE, H2_PTRS = 0x0, 0xE808_0000_0000_0000, 0xE810_0080_0000_0000
    CAND_BASE, CNT_ADDR, CTX_ADDR, RTREE = 0xE870_0000_0000_0000, base + 0x100, base + 0x200, base + 0x280
    for c in range(3):
        m = mesh.mems[(0, c)]
        m.write_node_ctx(CTX_ADDR, H2_PTRS, HH_BASE, CAND_BASE, CNT_ADDR, 64)
        write_tree_cfg(m, RTREE, a64_sim.PORT_BAR_ROW_BASE, c, 3)
        for d1 in range(3): m.store64(H2_PTRS + 8 * d1, H2_STAGE + (d1 << 13))

    m0 = mesh.mems[(0, 0)]
    for i in range(3):
        pt = ec_mul(rng.randrange(1, R), G_PT); assert pt is not None
        u256_store(m0, base + 0x400, to_mont(pt[0])); u256_store(m0, base + 0x420, to_mont(pt[1]))
        sim.run("yprep_p256", {"x0": base + 0x5000 + 640 * i, "x1": base + 0x400, "x2": base + 0x420, "x3": 100 + i, "x4": 0}, m0)
        mesh.queue_call((0, 0), "ypipe_tx_entry_p256", {"x0": CTX_ADDR, "x1": base + 0x5000 + 640 * i, "x2": 1})
    mesh.queue_call((0, 1), "y_pipe_step_p256", {"x0": CTX_ADDR, "x1": base + 0x6000, "x2": 3, "x3": 1, "x4": 2})
    mesh.queue_call((0, 2), "y_pipe_step_p256", {"x0": CTX_ADDR, "x1": base + 0x7000, "x2": 3, "x3": 0, "x4": 0})
    # All 3 nodes finish with distributed bar_quiesce_axis_p256 (n_children=2 at root (0,0), zero host quiescence!):
    for c in range(3):
        mesh.queue_call((0, c), "bar_quiesce_axis_p256", {"x0": CTX_ADDR, "x1": 2, "x2": RTREE})

    cross_l1_row, cross_l1_col = 0x2222_3333_4444_5555, 0x6666_7777_8888_9999
    mesh.ports[(0, 1)].row.deliver_rx(2, [
        (cross_l1_row if i == 0 else (0x3000_0000_0000_0000 + 2 * i), 0, 0, 1 << 63,
         0x3000_0000_0000_0000 + 2 * i + 1, 0, 0, 1 << 63) for i in range(64)
    ])
    mesh.cores[(0, 1)].signal_event()
    mesh.ports[(0, 1)].col.deliver_rx(0, [
        (cross_l1_col if i == 0 else (0x4000_0000_0000_0000 + 2 * i), 2 << 28, 0, 1 << 63,
         0x4000_0000_0000_0000 + 2 * i + 1, 2 << 28, 0, 1 << 63) for i in range(64)
    ])
    mesh.cores[(0, 1)].signal_event()

    tot_st = mesh.run_until_all_halted(quantum=11)
    assert not mesh.has_pending_packets()
    wfe_stats = mesh.verify_wfe_wakeup_bound()
    for off in range(0, 1920, 8):
        v0 = m0.load64(base + 0x5000 + off)
        assert mesh.mems[(0, 1)].load64(base + 0x6000 + off) == v0 and mesh.mems[(0, 2)].load64(base + 0x7000 + off) == v0
    assert mesh.mems[(0, 1)].load64(HH_BASE + (((cross_l1_row * ledger.HH_BKTS) >> 64) << 6)) == cross_l1_row
    assert mesh.mems[(0, 1)].load64(H2_PTRS + 16) == H2_STAGE + (2 << 13) + 4096

    return {
        "concurrent_3node_ypipe_entries": 3, "ypipe_cross_traffic_preempted_ok": True,
        "ypipe_nchildren2_quiesce_ok": True, "ypipe_mesh_total_steps": tot_st,
        "ypipe_wfe_vs_transitions": {f"{k}": list(v) for k, v in wfe_stats.items()},
    }


# 3. Distributed 2x2 quiescence, no-LS64 FIFO, Phase-0 scan, Lemma 3, seg-local
def check_concurrent_mesh_and_v10_proofs(
    sim: a64_sim.AArch64Sim, rng: random.Random, cnt: Dict[str, int]
) -> Dict[str, object]:
    HH_BASE, H1_STAGE, H2_STAGE = 0x0, 0xE800_0000_0000_0000, 0xE808_0000_0000_0000
    H1_PTRS, H2_PTRS = 0xE810_0000_0000_0000, 0xE810_0080_0000_0000
    CAND_BASE, SCR = 0xE870_0000_0000_0000, 0xE880_0000_0000_0000
    CTX_ADDR, CNT_ADDR, CTREE, RTREE = SCR + 0x100, SCR + 0x180, SCR + 0x200, SCR + 0x280
    p_L1, p_w2, p_w3 = 0xDEAD_BEEF_CAFE_BABE, 0x0123_4567, (1 << 63) | 0x5555
    coll_L1, coll_w1_lo, coll_w2 = 0x7777_8888_9999_AAAA, (0x155 << 18) | 0x42, 0x0ABCDEF1

    # (A) Distributed 2x2 end-of-group protocol (zero host quiescence):
    quantum_reports = {}
    for quantum in (7, 23):
        mesh = a64_sim.MeshClusterSim(sim, rows=2, cols=2)
        drain_l1_check = []
        for r in range(2):
            for c in range(2):
                m = mesh.mems[(r, c)]
                assert mesh.ports[(r, c)].total_fifo_bytes() == 18_176
                m.write_node_ctx(CTX_ADDR, H2_PTRS, HH_BASE, CAND_BASE, CNT_ADDR, 128)
                write_tree_cfg(m, CTREE, a64_sim.PORT_BAR_COL_BASE, r, 2)
                write_tree_cfg(m, RTREE, a64_sim.PORT_BAR_ROW_BASE, c, 2)
                m.store64(CNT_ADDR, 0)
                for d in range(2): m.store64(H2_PTRS + 8 * d, H2_STAGE + (d << 13))
                # Stage 1: 3 Hop-1 blocks (loopback + planted collision (0,0)/(1,1) -> (0,1)):
                for blk in range(3):
                    dst_r = (r + blk) % 2; src_buf = SCR + 0x10000 + blk * 0x2000
                    for s in range(128):
                        dst_c = (c + s) % 2
                        if (r, c, blk, s) == (0, 0, 0, 5):
                            l1, w1, w2, w3 = coll_L1, (1 << 28) | coll_w1_lo, coll_w2, (1 << 63) | (c << 27) | 1
                        elif (r, c, blk, s) == (1, 1, 1, 7):
                            l1, w1, w2, w3 = coll_L1, (1 << 28) | coll_w1_lo, coll_w2, (1 << 63) | (c << 27) | 2
                        else:
                            tag = (r << 12) | (c << 10) | (blk << 8) | s
                            l1 = ((tag + 1) * 0x0013_579B_DF24_68AC) & MASK64
                            w1 = (dst_c << 28) | ((tag & 0x3FF) << 18) | (tag & 0x3FFFF)
                            w2, w3 = (tag * 31) & 0x0FFFFFFF, (1 << 63) | (c << 27) | tag
                        put_rec(m, src_buf + 32 * s, l1, w1, w2, w3)
                    mesh.queue_call((r, c), "tx_col_sched_p256", {"x0": CTX_ADDR, "x1": dst_r, "x2": src_buf})
                # Stage 2: Sub-barrier 1 col quiescence (mode=0); Stage 3: Hop-1 drain (poisoned tails):
                mesh.queue_call((r, c), "bar_quiesce_axis_p256", {"x0": CTX_ADDR, "x1": 0, "x2": CTREE})
                # Stage 3: Hop-1 variable drain (k in {0, 1, 3}):
                for dst_r in range(2):
                    buf1 = H1_STAGE + (dst_r << 13)
                    for s in range(128): put_rec(m, buf1 + 32 * s, p_L1, (1 << 28) | 0x123, p_w2, p_w3)
                    k_v = (r + 2 * c + dst_r) % 4
                    if k_v == 2: k_v = 3
                    for s in range(k_v):
                        dst_c = (dst_r + s) % 2
                        l1 = 0x5500_0000_0000_0000 | (r << 40) | (c << 32) | (dst_r << 24) | (s << 8) | 1
                        put_rec(m, buf1 + 32 * s, l1, (dst_c << 28) | s, 7, (1 << 63) | (c << 27) | s)
                        drain_l1_check.append(((dst_r, dst_c), l1))
                    m.store64(H1_PTRS + 8 * dst_r, buf1 + 32 * k_v)
                    mesh.queue_call((r, c), "drain_tx_col_sched_p256", {"x0": CTX_ADDR, "x1": dst_r, "x2": H1_PTRS + 8 * dst_r})
                # Stage 4/5: Sub-barriers 2A/2B; Stage 6/7: Hop-2 drain + Sub-barrier 3A:
                mesh.queue_call((r, c), "bar_quiesce_axis_p256", {"x0": CTX_ADDR, "x1": 1, "x2": CTREE})
                mesh.queue_call((r, c), "bar_quiesce_axis_p256", {"x0": CTX_ADDR, "x1": 2, "x2": RTREE})
                # Stage 6/7: Hop-2 variable drain + row quiescence:
                for dst_c in range(2):
                    mesh.queue_call((r, c), "drain_tx_row_sched_p256", {"x0": CTX_ADDR, "x1": dst_c, "x2": H2_PTRS + 8 * dst_c})
                mesh.queue_call((r, c), "bar_quiesce_axis_p256", {"x0": CTX_ADDR, "x1": 3, "x2": RTREE})

        st_grp = mesh.run_until_all_halted(quantum=quantum)
        assert not mesh.has_pending_packets()
        assert mesh.mems[(0, 1)].load64(CNT_ADDR) >= 1

        # Stage 8 (Sub-barrier 3B): 2D global-stop OR-reduce+broadcast:
        for r in range(2):
            for c in range(2):
                loc = 1 if mesh.mems[(r, c)].load64(CNT_ADDR) >= 1 else 0
                mesh.queue_call((r, c), "bar_tree_pass_p256", {"x0": CTX_ADDR, "x1": 4, "x2": RTREE, "x3": loc})
        st_3b1 = mesh.run_until_all_halted(quantum=quantum)
        for r in range(2):
            for c in range(2):
                rf = mesh.cores[(r, c)].regs[0]
                assert rf == (1 if r == 0 else 0)
                mesh.queue_call((r, c), "bar_tree_pass_p256", {"x0": CTX_ADDR, "x1": 4, "x2": CTREE, "x3": rf})
        st_3b2 = mesh.run_until_all_halted(quantum=quantum)
        assert not mesh.has_pending_packets()
        assert all(mesh.cores[coord].regs[0] == 1 for coord in mesh.cores)
        mesh.verify_wfe_wakeup_bound()

        p_bkt = (p_L1 * ledger.HH_BKTS) >> 64
        for coord in mesh.mems:
            assert mesh.mems[coord].load64(HH_BASE + (p_bkt << 6)) != p_L1
            assert mesh.mems[coord].load64(HH_BASE + (p_bkt << 6) + 32) != p_L1
        for home_c, l1 in drain_l1_check:
            b = (l1 * ledger.HH_BKTS) >> 64; hm = mesh.mems[home_c]
            assert any(hm.load64(HH_BASE + (((b + off) % ledger.HH_BKTS) << 6) + sl) == l1 for off in range(4) for sl in (0, 32))
        tot_wfe_sleeps = sum(c.wfe_sleeps for c in mesh.cores.values())
        assert tot_wfe_sleeps > 0
        quantum_reports[f"q{quantum}"] = {
            "steps": st_grp + st_3b1 + st_3b2, "wfe_sleeps": tot_wfe_sleeps,
            "packets_delivered": dict(mesh.delivered_counts), "global_stop_all_1": True,
        }

    # (B) no-LS64 sequential 4-stp/4-ldp scalar FIFO subaccess on all 5 ports:
    nols64_sim = a64_sim.AArch64Sim(
        "tx1:\n str x1, [x0, #0x00]\n add x2, x0, #0x40\n stp x8, x9, [x2, #0]\n stp x10, x11, [x2, #16]\n"
        " stp x12, x13, [x2, #32]\n stp x14, x15, [x2, #48]\n ret\n"
        "rx1:\n ldr x1, [x0, #0x80]\n add x2, x0, #0xC0\n ldp x8, x9, [x2, #0]\n ldp x10, x11, [x2, #16]\n"
        " ldp x12, x13, [x2, #32]\n ldp x14, x15, [x2, #48]\n ret\n"
    )
    for pname, pbase in (
        ("col", a64_sim.PORT_COL_BASE), ("row", a64_sim.PORT_ROW_BASE), ("yp", a64_sim.PORT_YPIPE_BASE),
        ("bar_col", a64_sim.PORT_BAR_COL_BASE), ("bar_row", a64_sim.PORT_BAR_ROW_BASE),
    ):
        sink_s: List[Tuple[int, List[Tuple[int, ...]]]] = []
        pb_s = a64_sim.PortBank(tx_sinks={pname: sink_s}); m_s = a64_sim.FlatMemory(ports=pb_s)
        words = tuple(rng.getrandbits(64) for _ in range(8))
        init_r = {"x0": pbase, "x1": (1 << 48) | 0x123456789}
        for wi, wv in enumerate(words): init_r[f"x{8 + wi}"] = wv
        _, st_txs = nols64_sim.run("tx1", init_r, m_s)
        assert st_txs == 7 and len(sink_s) == 1 and sink_s[0] == (0x123456789, [words])
        getattr(pb_s, pname).deliver_rx(0x987654321, [words])
        rg_rxs, st_rxs = nols64_sim.run("rx1", {"x0": pbase}, m_s)
        assert st_rxs == 7 and rg_rxs["x1"] == 0x987654321
        assert tuple(rg_rxs[f"x{8 + wi}"] for wi in range(8)) == words and not getattr(pb_s, pname).rx_ready

    # (C) Heavy-bin-safe bin-ID-only sort + linear exact-size-2 local-swap scan (asc, desc, equal-x, heavy):
    p0_recs = [(100, 1000 + (499 - i), i, 5000 + i) for i in range(500)]
    p0_recs += [(200, 20, 11, 2), (200, 10, 10, 1)]   # descending arrival in same bin -> must swap & emit!
    p0_recs += [(300, 30, 12, 3), (300, 40, 12, 4)]   # same chain -> skip
    p0_recs += [(400, 50, 13, 5), (400, 60, 14, 6)]   # ascending arrival -> emit
    p0_recs += [(450, 55, 17, 9), (450, 55, 18, 9)]   # equal z[57:0] (x0 == x1) -> skip
    p0_recs += [(500, 95, 16, 8), (500, 70, 15, 7)]   # descending arrival -> must swap & emit!
    p0_recs.sort(key=lambda r: r[0])                  # radix-sort on bin_id ONLY (preserves descending order!)
    assert p0_recs[500][1] == 20 and p0_recs[501][1] == 10  # verify descending order survived bin-ID-only sort
    emitted_p0, scan_steps, i_p0, n_p0 = [], 0, 0, len(p0_recs)
    while i_p0 < n_p0:
        j_p0 = i_p0 + 1; scan_steps += 1
        while j_p0 < n_p0 and p0_recs[j_p0][0] == p0_recs[i_p0][0]:
            j_p0 += 1; scan_steps += 1
        if j_p0 - i_p0 == 2:
            r0, r1 = p0_recs[i_p0], p0_recs[i_p0 + 1]
            if r0[1] != r1[1]:
                r_lo, r_hi = (r0, r1) if r0[1] < r1[1] else (r1, r0)
                if r_lo[2] != r_hi[2] and r_lo[3] != r_hi[3] and 0 < r_hi[1] - r_lo[1] < (1 << 58):
                    emitted_p0.append((r_lo, r_hi))
        i_p0 = j_p0
    assert scan_steps == n_p0 and len(emitted_p0) == 3 and [e[0][0] for e in emitted_p0] == [200, 400, 500]
    assert all(0 < e[1][1] - e[0][1] < (1 << 58) for e in emitted_p0)

    # (D) Lemma 3 Rank-1 & Rank-2 same-step-pair collisions over Z_67:
    r_small, sid = 67, [1, 3, 9, 24]
    for c0 in (-1, 0, 1):
        for c1 in (-1, 0, 1):
            for c2 in (-1, 0, 1):
                for c3 in (-1, 0, 1):
                    if (c0, c1, c2, c3) != (0, 0, 0, 0):
                        assert (c0 * sid[0] + c1 * sid[1] + c2 * sid[2] + c3 * sid[3]) % r_small != 0
    X1, X1p, X2, X2p = sid
    l3_cases = [(X1, X1p, X2, X2p, 1, 1, 1, -1), (X1, X1, X2, X2p, 1, 1, 1, 1), (X1, X1, X2, X2, 1, 1, 1, -1)]
    for a1, a1p, a2, a2p, s1, s2, s1p, s2p in l3_cases:
        rank1_tot, rank2_tot = 0, 0
        for tau in (1, -1):
            for taup in (1, -1):
                det = -s1 * taup * s2p + s1p * tau * s2
                sols = 0
                for y1 in range(r_small):
                    for y2 in range(r_small):
                        if (a1 + s1 * y1 - tau * (a2 + s2 * y2)) % r_small == 0 and (
                            a1p + s1p * y1 - taup * (a2p + s2p * y2)
                        ) % r_small == 0:
                            sols += 1
                if det == 0:
                    assert sols == 0, f"Rank-1 must have 0 solns on Sidon, got {sols}"
                    rank1_tot += sols
                else:
                    assert abs(det) == 2 and sols == 1, f"Rank-2 must have 1 soln, got {sols}"
                    rank2_tot += sols
        assert rank1_tot == 0 and rank2_tot == 2

    # (E) Sec 5.4 segment-local batching invariance:
    assert ledger.L_SEG == ledger.BATCHES_PER_SEG * ledger.B_Y
    m_h, a_h = rng.randrange(1, P), rng.randrange(0, P)
    X1_p = ec_mul(rng.randrange(1, R), G_PT); assert X1_p is not None
    d_p = rng.randrange(1, 1 << 58)
    while True:
        x2c = (X1_p[0] + d_p * pow(1 << 64, -1, P)) % P
        rhs = (pow(x2c, 3, P) - 3 * x2c + B_CURVE) % P
        if pow(rhs, (P - 1) // 2, P) == 1:
            X2_p = (x2c, pow(rhs, (P + 1) // 4, P)); break
        d_p = rng.randrange(1, 1 << 58)
    Y_seg1 = ec_mul(rng.randrange(1, R), G_PT); assert Y_seg1 is not None
    r1_seg1 = rng.randrange(1, P)

    def run_single_seg_batch(y_pt, r_blind):
        pb = a64_sim.PortBank(tx_sinks={"col": []}); m = a64_sim.FlatMemory(ports=pb)
        m.write_node_ctx(CTX_ADDR, H2_PTRS, HH_BASE, CAND_BASE, CNT_ADDR, 16)
        d0s = {
            ((frac256_ref((m_h * ec_add(xpt, y_pt if sgn == 1 else ec_neg(y_pt))[0] + a_h) % P) >> 64) >> 156) & ((1 << 36) - 1)
            for xpt in (X1_p, X2_p) for sgn in (1, -1)
        }
        for d0v in d0s: m.store64(H1_PTRS + (d0v << 3), H1_STAGE + (d0v << 13))
        _run_pair_batch(sim, m, SCR, 0xE000_0000_0000_0000, H1_PTRS, CTX_ADDR, X1_p, X2_p, y_pt, d_p, m_h, a_h, 0, r_blind, 42, 1 << 63)
        return sorted((d0v, tuple(m.load64(H1_STAGE + (d0v << 13) + 8 * w) for w in range(4))) for d0v in d0s)

    # Run seg0(A) then seg1, vs seg0(B) then seg1: seg1 emitted bits MUST be 100% identical!
    _ = run_single_seg_batch(ec_mul(rng.randrange(1, R), G_PT), rng.randrange(1, P))
    out_seg1_A = run_single_seg_batch(Y_seg1, r1_seg1)
    _ = run_single_seg_batch(ec_mul(rng.randrange(1, R), G_PT), rng.randrange(1, P))
    out_seg1_B = run_single_seg_batch(Y_seg1, r1_seg1)
    assert out_seg1_A == out_seg1_B

    return {
        "distributed_2x2_full_protocol_runs": quantum_reports,
        "nols64_scalar_fifo_all_5_ports_ok": True,
        "phase0_heavy_bin_linear_scan_steps_eq_n": True,
        "lemma3_rank1_zero_rank2_exact_2_on_Z67": True,
        "segment_local_batching_invariant": True,
    }


# 4. Zero-synthesis 2-hop P-256 ECDLP wiring (sigma_1 = +-1)
def _populate_sparse_pair_tables(
    mem: a64_sim.FlatMemory, tbl_base: int, x1_pt: Tuple[int, int], x2_pt: Tuple[int, int],
    y_pt: Tuple[int, int], m_hash: int, a_hash: int, sigma_neg: int,
) -> Tuple[List[int], List[int], List[int], List[int], List[int]]:
    sig = -1 if sigma_neg else 1
    t_mont = to_mont(y_pt[0])
    x1_m, x2_m = to_mont(x1_pt[0]), to_mont(x2_pt[0])
    e_sum = (sig * (x1_m + x2_m)) % P
    e_prod = (sig * mont_mul_ref(x1_m, x2_m)) % P
    tau_bases = [tbl_base + k * (1 << 50) for k in range(6)]
    for k, wv in enumerate(extract_6win(t_mont)):
        term = ((-e_sum) * (wv << WIN_SHIFTS[k]) * pow(R256, -1, P)) % P
        if k == 0: term = (term + e_prod) % P
        u256_store(mem, tau_bases[k] + (wv << 6), term)

    c1_bases_pair, cb_bases_pair = [], []
    for idx_x, (xx, yx) in enumerate((x1_pt, x2_pt)):
        i_mont = to_mont((sig * pow((y_pt[0] - xx) % P, -1, P)) % P)
        w_raw_sq = i_mont * i_mont
        m_red = (w_raw_sq * pow(-P, -1, R256)) & (R256 - 1)
        w_full = (w_raw_sq + m_red * P) >> 256
        w_lo, w_carry = w_full & (R256 - 1), w_full >> 256
        assert w_carry in (0, 1)
        c1_b = [tbl_base + (12 + 12 * idx_x + k) * (1 << 50) for k in range(6)]
        cb_b = [tbl_base + (18 + 12 * idx_x + k) * (1 << 50) for k in range(6)]
        c1_bases_pair.append(c1_b); cb_bases_pair.append(cb_b)

        c1_coef = (sig * m_hash * (3 * xx * xx + A_CURVE) * pow(R256, -1, P)) % P
        c1_const_f = frac256_ref((m_hash * xx + a_hash) % P)
        c1_steps_f = [frac256_ref((c1_coef << WIN_SHIFTS[k]) % P) for k in range(6)]
        for i_cand in ((i_mont, i_mont + P) if i_mont < EPS else (i_mont,)):
            for k, wv in enumerate(extract_6win(i_cand)):
                f192 = (((c1_const_f if k == 0 else 0) + wv * c1_steps_f[k]) & (R256 - 1)) >> 64
                addr = c1_b[k] + (wv << 6)
                mem.store64(addr, f192 & MASK64); mem.store64(addr + 8, (f192 >> 64) & MASK64); mem.store64(addr + 16, (f192 >> 128) & MASK64)

        u_coef = (m_hash * yx * pow(R256, -1, P)) % P
        f_coef = (m_hash * 2 * yx * yx * pow(R256, -1, P)) % P
        cb_steps_f = [frac256_ref((f_coef << WIN_SHIFTS[k]) % P) for k in range(6)]
        for (wc_lo, wc_c) in ((w_lo, w_carry), (w_lo, 1 - w_carry)):
            for k, wv in enumerate(extract_6win(wc_lo, wc_c)):
                u_val = (u_coef * (wv << WIN_SHIFTS[k])) % P
                f192 = ((wv * cb_steps_f[k]) & (R256 - 1)) >> 64
                addr = cb_b[k] + (wv << 6)
                u256_store(mem, addr, u_val)
                mem.store64(addr + 32, f192 & MASK64); mem.store64(addr + 40, (f192 >> 64) & MASK64); mem.store64(addr + 48, (f192 >> 128) & MASK64)
    return tau_bases, c1_bases_pair[0], cb_bases_pair[0], c1_bases_pair[1], cb_bases_pair[1]


def check_e2e_zero_synthesis(sim: a64_sim.AArch64Sim, rng: random.Random) -> Dict[str, object]:
    results = {}
    HH_BASE, TBL_BASE = 0x0, 0xE000_0000_0000_0000
    H1_STAGE, H2_STAGE = 0xE800_0000_0000_0000, 0xE808_0000_0000_0000
    H1_PTRS, H2_PTRS = 0xE810_0000_0000_0000, 0xE810_0080_0000_0000
    CAND_BASE, SCR = 0xE870_0000_0000_0000, 0xE880_0000_0000_0000
    NODE_CTX = SCR + 0x5100

    for sigma_neg in (0, 1):
        secret_x = rng.randrange(1, R)
        Q_pt = ec_mul(secret_x, G_PT); assert Q_pt is not None
        m_hash, a_hash = rng.randrange(1, P), rng.randrange(0, P)
        while True:
            a1, b1 = rng.randrange(1, R), rng.randrange(1, R)
            X1_A, X1_B = ec_mul(a1, G_PT), ec_mul(b1, G_PT)
            d_A = rng.randrange(1, 1 << 58)
            x2A = (X1_A[0] + d_A * pow(1 << 64, -1, P)) % P
            rhsA = (pow(x2A, 3, P) - 3 * x2A + B_CURVE) % P
            if pow(rhsA, (P - 1) // 2, P) != 1: continue
            X2_A = (x2A, pow(rhsA, (P + 1) // 4, P))
            d_B = rng.randrange(1, 1 << 58)
            x2B = (X1_B[0] + d_B * pow(1 << 64, -1, P)) % P
            rhsB = (pow(x2B, 3, P) - 3 * x2B + B_CURVE) % P
            if pow(rhsB, (P - 1) // 2, P) != 1: continue
            X2_B = (x2B, pow(rhsB, (P + 1) // 4, P))
            yA_p, yA_q = rng.randrange(1, R), rng.randrange(1, R)
            Y_A = ec_add(ec_mul(yA_p, G_PT), ec_mul(yA_q, Q_pt))
            Z_star = ec_add(X1_A, Y_A)
            if Z_star is None or Y_A is None: continue
            k_diff = rng.randrange(1, R)
            yB_q = (k_diff - yA_q) % R
            yB_p = (b1 - a1 - yA_p - k_diff * secret_x) % R
            Y_B = ec_add(ec_mul(yB_p, G_PT), ec_mul(yB_q, Q_pt))
            if Y_B is None: continue
            assert ec_add(X1_B, ec_neg(Y_B)) == Z_star
            L_star = frac256_ref((m_hash * Z_star[0] + a_hash) % P) >> 64
            g_res = L_star & ((1 << 18) - 1)
            if 128 <= g_res < (1 << 18) - 128: break

        d0_star = (L_star >> 156) & ((1 << 36) - 1)
        d1_star = (L_star >> 28) & ((1 << 36) - 1)
        bkt_star = (((L_star >> 64) & MASK64) * ledger.HH_BKTS) >> 64
        r_A, c_A, u_A = 0x123456789, 0x23456789A, 0x0000_5555_1234_5678
        r_B, c_B, u_B = 0x3456789AB, 0x456789ABC, 0x0000_AAAA_8765_4321

        def run_source(x1_pt, x2_pt, y_pt, d_star, c_src, u_tot, prefill_count):
            col_sink: List[Tuple[int, List[Tuple[int, ...]]]] = []
            pb = a64_sim.PortBank(tx_sinks={"col": col_sink}); mem = a64_sim.FlatMemory(ports=pb)
            mem.write_node_ctx(NODE_CTX, H2_PTRS, HH_BASE, CAND_BASE, SCR + 0x5000, 1024)
            d0s = {
                ((frac256_ref((m_hash * ec_add(xpt, y_pt if sgn == 1 else ec_neg(y_pt))[0] + a_hash) % P) >> 64) >> 156) & ((1 << 36) - 1)
                for xpt in (x1_pt, x2_pt) for sgn in (1, -1)
            }
            for d0_v in d0s:
                mem.store64(H1_PTRS + (d0_v << 3), H1_STAGE + (d0_v << 13) + ((prefill_count * 32) if d0_v == d0_star else 0))
            fwd_st, bwd_st = _run_pair_batch(
                sim, mem, SCR, TBL_BASE, H1_PTRS, NODE_CTX, x1_pt, x2_pt, y_pt, d_star,
                m_hash, a_hash, sigma_neg, rng.randrange(1, P), u_tot, (1 << 63) | (c_src << 27),
            )
            if prefill_count == 128: assert len(col_sink) == 1
            _, tx_st = sim.run("block_tx_128_p256", {"x0": a64_sim.PORT_COL_BASE, "x1": d0_star, "x2": H1_STAGE + (d0_star << 13)}, mem)
            dst, lines = col_sink[-1]; assert dst == d0_star and len(lines) == 64
            return lines, fwd_st, bwd_st, tx_st

        lines_A, fwd_stA, bwd_stA, tx_stA = run_source(X1_A, X2_A, Y_A, d_A, c_A, u_A, 128)
        lines_B, fwd_stB, bwd_stB, tx_stB = run_source(X1_B, X2_B, Y_B, d_B, c_B, u_B, 0)

        def run_relay(lines_in, r_src):
            row_sink: List[Tuple[int, List[Tuple[int, ...]]]] = []
            pb = a64_sim.PortBank(tx_sinks={"row": row_sink})
            pb.col.deliver_rx(r_src, lines_in)
            mem = a64_sim.FlatMemory(ports=pb)
            mem.write_node_ctx(NODE_CTX, H2_PTRS, HH_BASE, CAND_BASE, SCR + 0x5000, 1024)
            mem.store64(H2_PTRS, H2_STAGE); mem.store64(H2_PTRS + (d1_star << 3), H2_STAGE + (d1_star << 13))
            _, r1_st = sim.run("relay1_block_p256", {"x0": NODE_CTX}, mem)
            sim.run("block_tx_128_p256", {"x0": a64_sim.PORT_ROW_BASE, "x1": d1_star, "x2": H2_STAGE + (d1_star << 13)}, mem)
            dst, lines_out = row_sink[-1]
            assert dst == d1_star and len(lines_out) == 64
            return lines_out, r1_st

        h2_lines_A, r1_stA = run_relay(lines_A, r_A)
        h2_lines_B, r1_stB = run_relay(lines_B, r_B)

        pb_H = a64_sim.PortBank(); mem_H = a64_sim.FlatMemory(ports=pb_H)
        cand_cnt_addr = SCR + 0x5000; mem_H.store64(cand_cnt_addr, 0)
        mem_H.write_node_ctx(NODE_CTX, H2_PTRS, HH_BASE, CAND_BASE, cand_cnt_addr, 1024)
        pb_H.row.deliver_rx(c_A, h2_lines_A)
        regs_H1, hb_st1 = sim.run("home_block_p256", {"x0": NODE_CTX}, mem_H)
        assert regs_H1["x0"] == 0
        pb_H.row.deliver_rx(c_B, h2_lines_B)
        regs_H2, hb_st2 = sim.run("home_block_p256", {"x0": NODE_CTX}, mem_H)
        assert regs_H2["x0"] == 0
        n_cands = mem_H.load64(cand_cnt_addr); assert n_cands >= 1

        recovered = None
        for ci in range(n_cands):
            def dec(off):
                w0, w1, w2, w3 = [mem_H.load64(CAND_BASE + 64 * ci + off + 8 * k) for k in range(4)]
                meta = w1 & ((1 << 18) - 1)
                return w1 >> 28, (w3 >> 27) & ((1 << 36) - 1), (w2 >> 28) | ((w3 & 0xFFFF) << 36), meta >> 1, meta & 1
            if {dec(0), dec(32)} == {(r_A, c_A, u_A, 0, 0), (r_B, c_B, u_B, 0, 1)}:
                for es in (1, -1):
                    lhs_p = (a1 + yA_p - es * (b1 - yB_p)) % R
                    rhs_q = (es * (-yB_q) - yA_q) % R
                    if rhs_q != 0:
                        xc = (lhs_p * pow(rhs_q, -1, R)) % R
                        if ec_mul(xc, G_PT) == Q_pt:
                            recovered = xc; break
        assert recovered == secret_x
        results[f"sigma_{'neg' if sigma_neg else 'pos'}"] = {
            "recovered_exact_256bit_secret": True, "bkt_star_in_14EiB": bkt_star < ledger.HH_BKTS,
            "fwd_pair_steps": fwd_stB, "bwd_pair_steps": bwd_stB, "btx_steps": tx_stB,
            "relay1_steps": r1_stB, "home_steps_block1": hb_st1, "home_steps_block2": hb_st2,
        }
    return results


# 5. Probing cap, gate, partial drain, E_bad cells, Sidon, small curve
def check_home_probing_cap_and_gate(sim: a64_sim.AArch64Sim) -> Dict[str, object]:
    HH_BASE, CAND_BASE, CNT_ADDR, NODE_CTX = 0x0, 0xE870_0000_0000_0000, 0xE880_0000_0000_0000, 0xE880_0000_0000_0100
    bkt_0 = ledger.HH_BKTS - 5
    w0_t = ((bkt_0 << 64) + ledger.HH_BKTS - 1) // ledger.HH_BKTS
    assert ((w0_t * ledger.HH_BKTS) >> 64) == bkt_0
    rec_t = [w0_t, (0x123 << 28) | (0x155 << 18), (0x456 << 28) | 0x0ABCDEF1, (1 << 63) | (0x789 << 27) | 1]
    lines = [
        (rec_t if i == 0 else [0x1000_0000_0000_0000 + 2 * i, 0, 0, 1 << 63])
        + [0x1000_0000_0000_0000 + 2 * i + 1, 0, 0, 1 << 63]
        for i in range(64)
    ]
    for fill_n, exp_drops in ((127, 0), (128, 1)):
        pb = a64_sim.PortBank(); pb.row.deliver_rx(1, lines); mem = a64_sim.FlatMemory(ports=pb)
        mem.store64(CNT_ADDR, 0); mem.write_node_ctx(NODE_CTX, 0, HH_BASE, CAND_BASE, CNT_ADDR, 16)
        for k in range(fill_n):
            b = (bkt_0 + k) % ledger.HH_BKTS
            mem.store64(HH_BASE + (b << 6), 0xAAAA_0000 + k); mem.store64(HH_BASE + (b << 6) + 24, 1 << 63)
            mem.store64(HH_BASE + (b << 6) + 32, 0xBBBB_0000 + k); mem.store64(HH_BASE + (b << 6) + 56, 1 << 63)
        rg, _ = sim.run("home_block_p256", {"x0": NODE_CTX}, mem)
        assert rg["x0"] == exp_drops
        if fill_n == 127:
            assert mem.load64(HH_BASE + (((bkt_0 + 127) % ledger.HH_BKTS) << 6)) == w0_t

    K_gate = ledger.compute_certificate(BASE_DIR)["K_gate"]
    k_lo, k_hi = K_gate & MASK64, (K_gate >> 64) & MASK64
    mem_g = a64_sim.FlatMemory()
    for val_u, exp_open in [(0, 1), (K_gate - 1, 1), (K_gate, 0), ((1 << 128) - 1, 0)]:
        it = iter([val_u & MASK64, (val_u >> 64) & MASK64])
        rg, st = sim.run("gate_p256", {"x0": k_lo, "x1": k_hi}, mem_g, rndr_fn=lambda: next(it))
        assert rg["x0"] == exp_open and st == 6
    return {"probe_127_wrap_succeeds": True, "probe_128_cap_drops_cleanly": True, "gate_exact_constant_steps": 6}


def ldec_eval_ref(X: Tuple[int, int], Y: Tuple[int, int], m_h: int, a_h: int, sig: int) -> Tuple[int, int]:
    i_m = to_mont((sig * pow((Y[0] - X[0]) % P, -1, P)) % P)
    w_sq = i_m * i_m; m_r = (w_sq * pow(-P, -1, R256)) & (R256 - 1)
    w_f = (w_sq + m_r * P) >> 256; w_lo, w_c = w_f & (R256 - 1), w_f >> 256
    c1_coef = (sig * m_h * (3 * X[0] * X[0] + A_CURVE) * pow(R256, -1, P)) % P
    c1_const_f = frac256_ref((m_h * X[0] + a_h) % P)
    c1_sum = 0
    for k, wv in enumerate(extract_6win(i_m)):
        step_f = frac256_ref((c1_coef << WIN_SHIFTS[k]) % P)
        c1_sum = (c1_sum + ((((c1_const_f if k == 0 else 0) + wv * step_f) & (R256 - 1)) >> 64)) & ((1 << 192) - 1)
    u_coef = (m_h * X[1] * pow(R256, -1, P)) % P
    f_coef = (m_h * 2 * X[1] * X[1] * pow(R256, -1, P)) % P
    u_sum, c2_sum = 0, 0
    for k, wv in enumerate(extract_6win(w_lo, w_c)):
        u_sum += (u_coef * (wv << WIN_SHIFTS[k])) % P
        step_f = frac256_ref((f_coef << WIN_SHIFTS[k]) % P)
        c2_sum = (c2_sum + (((wv * step_f) & (R256 - 1)) >> 64)) & ((1 << 192) - 1)
    u_lo, u_carry = u_sum & (R256 - 1), u_sum >> 256; assert u_carry <= 5
    tp_sum = frac256_ref((u_carry * 2 * Y[1] * R256) % P) >> 64
    for k in range(4):
        uk = (u_lo >> (64 * k)) & MASK64
        ak = frac256_ref((2 * Y[1] * (1 << (64 * k))) % P)
        a0, a1, a2, a3 = ak & MASK64, (ak >> 64) & MASK64, (ak >> 128) & MASK64, (ak >> 192) & MASK64
        tp_sum = (tp_sum + ((uk * a0) >> 64) + uk * a1 + ((uk * a2) << 64) + (((uk * a3) & MASK64) << 128)) & ((1 << 192) - 1)
    return (c1_sum + c2_sum - tp_sum) & ((1 << 192) - 1), (c1_sum + c2_sum + tp_sum) & ((1 << 192) - 1)


def check_partial_drain_and_ebad_expanded(
    sim: a64_sim.AArch64Sim, rng: random.Random, cnt: Dict[str, int]
) -> Dict[str, object]:
    HH_BASE, H1_STAGE, H2_STAGE = 0x0, 0xE800_0000_0000_0000, 0xE808_0000_0000_0000
    H1_PTRS, H2_PTRS = 0xE810_0000_0000_0000, 0xE810_0080_0000_0000
    CAND_BASE, CNT_ADDR, NODE_CTX = 0xE870_0000_0000_0000, 0xE880_0000_0000_0000, 0xE880_0000_0000_0100
    d0_t, d1_t, r_src_t = 0x12345, 0x23456, 0x34567
    buf1, buf2 = H1_STAGE + (d0_t << 13), H2_STAGE + (d1_t << 13)
    ptr1_slot, ptr2_slot = H1_PTRS + (d0_t << 3), H2_PTRS + (d1_t << 3)
    p_L1, p_w1 = 0xDEAD_BEEF_1234_5678, (d1_t << 28) | (0x2AA << 18) | 0x12345
    p_w2, p_w3 = 0x0555_AAAA | (0x1234 << 28), (1 << 63) | 0x7777
    p_w1_r, p_bkt = (r_src_t << 28) | (p_w1 & 0x0FFFFFFF), (p_L1 * ledger.HH_BKTS) >> 64

    max_dtx_st, max_dr1_st, max_dhb_st = 0, 0, 0
    for k_val in (0, 1, 5, 6, 128):
        col_sink: List[Tuple[int, List[Tuple[int, ...]]]] = []
        pb1 = a64_sim.PortBank(tx_sinks={"col": col_sink}); sm1 = a64_sim.FlatMemory(ports=pb1)
        for s in range(128): put_rec(sm1, buf1 + 32 * s, p_L1, p_w1, p_w2, p_w3)
        valid_L1s = []
        for s in range(k_val):
            l1_v = ((s + 1) * 0x0123_4567_89AB_CDEF + k_val * 0x1000_0001) & MASK64
            valid_L1s.append(l1_v)
            put_rec(sm1, buf1 + 32 * s, l1_v, (d1_t << 28) | ((s & 0x3FF) << 18) | s, (s * 17) & 0x0FFFFFFF, (1 << 63) | s)
        sm1.store64(ptr1_slot, buf1 + 32 * k_val)
        r_tx1, st_tx1 = sim.run("drain_tx_var_p256", {"x0": a64_sim.PORT_COL_BASE, "x1": d0_t, "x2": ptr1_slot}, sm1)
        assert r_tx1["x0"] == k_val and sm1.load64(ptr1_slot) == buf1 and st_tx1 <= cnt["dtx_var_wc"]
        max_dtx_st = max(max_dtx_st, st_tx1)
        peer1, pkt1 = col_sink[0]
        assert peer1 == d0_t and len(pkt1) == 1 + (k_val + 1) // 2 and pkt1[0][0] == k_val
        assert k_val % 2 == 0 or pkt1[-1][4:] == (0, 0, 0, 0)

        row_sink: List[Tuple[int, List[Tuple[int, ...]]]] = []
        pb2 = a64_sim.PortBank(tx_sinks={"row": row_sink}); pb2.col.deliver_rx(r_src_t, pkt1)
        rm = a64_sim.FlatMemory(ports=pb2); rm.write_node_ctx(NODE_CTX, H2_PTRS, HH_BASE, CAND_BASE, CNT_ADDR, 16)
        for s in range(128): put_rec(rm, buf2 + 32 * s, p_L1, p_w1_r, p_w2, p_w3)
        rm.store64(ptr2_slot, buf2)
        r_r1, st_r1 = sim.run("drain_relay1_var_p256", {"x0": NODE_CTX}, rm)
        assert r_r1["x0"] == k_val and st_r1 <= cnt["dr1_var_wc"] and rm.load64(ptr2_slot) == buf2 + 32 * k_val
        max_dr1_st = max(max_dr1_st, st_r1)
        r_tx2, st_tx2 = sim.run("drain_tx_var_p256", {"x0": a64_sim.PORT_ROW_BASE, "x1": d1_t, "x2": ptr2_slot}, rm)
        assert r_tx2["x0"] == k_val and rm.load64(ptr2_slot) == buf2 and st_tx2 <= cnt["dtx_var_wc"]
        peer2, pkt2 = row_sink[0]
        assert peer2 == d1_t and len(pkt2) == 1 + (k_val + 1) // 2 and (k_val % 2 == 0 or pkt2[-1][4:] == (0, 0, 0, 0))

        pb3 = a64_sim.PortBank(); pb3.row.deliver_rx(0, pkt2); hm = a64_sim.FlatMemory(ports=pb3)
        hm.write_node_ctx(NODE_CTX, H2_PTRS, HH_BASE, CAND_BASE, CNT_ADDR, 16)
        put_rec(hm, HH_BASE + (p_bkt << 6), p_L1, p_w1_r, p_w2, p_w3); hm.store64(CNT_ADDR, 0)
        r_h, st_h = sim.run("drain_home_var_p256", {"x0": NODE_CTX}, hm)
        assert r_h["x0"] == 0 and hm.load64(CNT_ADDR) == 0 and (hm.load64(HH_BASE + (p_bkt << 6) + 56) >> 63) == 0
        for l1_v in valid_L1s:
            assert hm.load64(HH_BASE + (((l1_v * ledger.HH_BKTS) >> 64) << 6)) == l1_v
        assert st_h <= cnt["dhb_var_hot_wc"] + 16
        max_dhb_st = max(max_dhb_st, st_h)

    # Odd k = 3 partial-drain true collision in index 2 (final odd half-line):
    c_s3, r_s3 = [], []
    pb_s3 = a64_sim.PortBank(tx_sinks={"col": c_s3}); sm3 = a64_sim.FlatMemory(ports=pb_s3)
    for s in range(128): put_rec(sm3, buf1 + 32 * s, 0xAAAA_0000 + s, d1_t << 28, 0, (1 << 63) | s)
    for s in range(2): put_rec(sm3, buf1 + 32 * s, 0x1111_2222_3333_4444 + s * 0x1000_0000_0000, d1_t << 28, 1, (1 << 63) | s)
    put_rec(sm3, buf1 + 64, p_L1, p_w1, p_w2, (1 << 63) | 0x999); sm3.store64(ptr1_slot, buf1 + 96)
    sim.run("drain_tx_var_p256", {"x0": a64_sim.PORT_COL_BASE, "x1": d0_t, "x2": ptr1_slot}, sm3)
    pb_r3 = a64_sim.PortBank(tx_sinks={"row": r_s3}); pb_r3.col.deliver_rx(r_src_t, c_s3[0][1])
    rm3 = a64_sim.FlatMemory(ports=pb_r3); rm3.write_node_ctx(NODE_CTX, H2_PTRS, HH_BASE, CAND_BASE, CNT_ADDR, 16)
    rm3.store64(ptr2_slot, buf2)
    sim.run("drain_relay1_var_p256", {"x0": NODE_CTX}, rm3)
    sim.run("drain_tx_var_p256", {"x0": a64_sim.PORT_ROW_BASE, "x1": d1_t, "x2": ptr2_slot}, rm3)
    pb_h3 = a64_sim.PortBank(); pb_h3.row.deliver_rx(0, r_s3[0][1]); hm3 = a64_sim.FlatMemory(ports=pb_h3)
    hm3.write_node_ctx(NODE_CTX, H2_PTRS, HH_BASE, CAND_BASE, CNT_ADDR, 16)
    put_rec(hm3, HH_BASE + (p_bkt << 6), p_L1, p_w1_r, p_w2, p_w3); hm3.store64(CNT_ADDR, 0)
    sim.run("drain_home_var_p256", {"x0": NODE_CTX}, hm3)
    assert hm3.load64(CNT_ADDR) == 1

    # Lemma 4A Expanded-Cell Containment on REAL P-256 E_bad Boundary-Crossing Points:
    boundary_crosses, ebad_checked = 0, 0
    for target_res in (0, 1, 2, 5, (1 << 18) - 1, (1 << 28) - 1):
        for _ in range(8):
            X, Y = ec_mul(rng.randrange(1, R), G_PT), ec_mul(rng.randrange(1, R), G_PT)
            if X is None or Y is None or X[0] == Y[0]: continue
            Zp, Zm = ec_add(X, Y), ec_add(X, ec_neg(Y))
            if Zp is None or Zm is None: continue
            m_h = rng.randrange(1, P)
            L_goal = (rng.randrange(1, (1 << 164) - 1) << 28) | target_res
            v_goal = (L_goal * P + (1 << 192) - 1) // (1 << 192)
            if (v_goal * (1 << 192)) // P != L_goal: continue
            a_h = (v_goal - m_h * Zp[0]) % P
            Lp, Lm = ldec_eval_ref(X, Y, m_h, a_h, 1)
            for Zpt, L_hat in [(Zp, Lp), (Zm, Lm)]:
                L_ex = (((m_h * Zpt[0] + a_h) % P) * (1 << 192)) // P
                diff = (L_hat - L_ex) & ((1 << 192) - 1)
                if diff >= (1 << 191): diff -= (1 << 192)
                assert -21 <= diff <= 9
                if (L_hat >> 18) != (L_ex >> 18): boundary_crosses += 1
                assert ((L_ex - ((L_hat >> 18) << 18) + 9) & ((1 << 192) - 1)) < (1 << 18) + 30
                assert ((L_ex - ((L_hat >> 28) << 28) + 9) & ((1 << 192) - 1)) < (1 << 28) + 30
                ebad_checked += 1
    assert boundary_crosses >= 1
    return {
        "poisoned_stale_tail_k_0_1_5_6_128_clean": True, "odd_k3_true_collision_detected": True,
        "max_dtx_steps": max_dtx_st, "max_dr1_steps": max_dr1_st, "max_dhb_steps": max_dhb_st,
        "ebad_points_checked": ebad_checked, "ebad_genuine_key_boundary_crossings": boundary_crosses,
    }


def check_sidon_filter_and_lp_invariants(rng: random.Random) -> Dict[str, object]:
    pairs = [[rng.randrange(1, R), rng.randrange(1, R)] for _ in range(29)]
    pairs[8][0] = 0
    pairs[9][1] = (2 * pairs[9][0]) % R
    pairs[11][0] = (-pairs[10][0]) % R
    pairs[13][0] = ((pairs[12][0] + pairs[12][1]) * pow(2, -1, R)) % R
    pairs[16][0] = ((pairs[14][0] + pairs[15][0]) * pow(2, -1, R)) % R
    pairs[18][1] = (pairs[17][0] + pairs[17][1] - pairs[18][0]) % R
    pairs[21][0] = (pairs[19][0] + pairs[19][1] + pairs[20][0]) % R
    pairs[25][0] = (pairs[22][0] + pairs[23][0] - pairs[24][0]) % R
    pairs[26][1] = (-3 * pairs[26][0]) % R         # Case 2b: 2a_u == -(a_u + a_v)
    pairs[28][0] = (3 * pairs[27][0]) % R          # Case 2a: 2a_u == -(a_u - a_v)
    scalars = [v for pr in pairs for v in pr]; M = len(scalars)
    canon = lambda val: min(val % R, (R - (val % R)) % R)
    bad = [False] * len(pairs)
    p1 = sorted((canon(scalars[u]), u) for u in range(M))
    for idx, (k, u) in enumerate(p1):
        if k == 0: bad[u // 2] = True
        if idx > 0 and p1[idx - 1][0] == k: bad[u // 2] = bad[p1[idx - 1][1] // 2] = True
    active_u = [u for u in range(M) if not bad[u // 2]]
    recs = []
    for i_idx, u in enumerate(active_u):
        recs.append((canon(scalars[u]), u, u)); recs.append((canon(2 * scalars[u]), u, u))
        for v in active_u[i_idx + 1:]:
            recs.append((canon(scalars[u] + scalars[v]), u, v))
            recs.append((canon(scalars[u] - scalars[v]), u, v))
    recs.sort(key=lambda t: t[0])
    for idx, (k, u, v) in enumerate(recs):
        if k == 0: bad[u // 2] = bad[v // 2] = True
        if idx > 0 and recs[idx - 1][0] == k:
            _, pu, pv = recs[idx - 1]
            bad[u // 2] = bad[v // 2] = bad[pu // 2] = bad[pv // 2] = True
    assert [pid for pid in range(len(pairs)) if not bad[pid]] == list(range(8))

    H = 32; items = [rng.randrange(0, H) for _ in range(45)]
    def lp_uncapped(seq: List[int]) -> List[int]:
        occ = [0] * H
        for b0 in seq:
            b = b0
            for _ in range(H):
                if occ[b] < 2: occ[b] += 1; break
                b = (b + 1) % H
        return occ
    ref_occ = lp_uncapped(items)
    for _ in range(20):
        perm = list(items); rng.shuffle(perm); assert lp_uncapped(perm) == ref_occ
        occ_c, occ_u = [0] * H, [0] * H
        for b0 in perm:
            b = b0
            for _ in range(H):
                if occ_u[b] < 2: occ_u[b] += 1; break
                b = (b + 1) % H
            b = b0
            for _ in range(4):
                if occ_c[b] < 2: occ_c[b] += 1; break
                b = (b + 1) % H
            assert all(occ_c[j] <= occ_u[j] for j in range(H))
    mod_items = list(items); mod_items[0] = (mod_items[0] + 7) % H
    l1_diff = sum(abs(a - b) for a, b in zip(ref_occ, lp_uncapped(mod_items)))
    assert l1_diff <= 2
    return {"sidon_all_8_topologies_caught": True, "lp_2slot_order_invariant_20_perms": True, "lp_1item_l1_diff_le_2": True}


def check_ldec_rcb_thm1_small_and_neg(sim: a64_sim.AArch64Sim, rng: random.Random, small_trials: int) -> Dict[str, object]:
    min_err, max_err = 0, 0
    for _ in range(64):
        X, Y = ec_mul(rng.randrange(1, R), G_PT), ec_mul(rng.randrange(1, R), G_PT)
        m_h, a_h, sig = rng.randrange(1, P), rng.randrange(0, P), rng.choice((-1, 1))
        assert X is not None and Y is not None and X[0] != Y[0]
        Lp, Lm = ldec_eval_ref(X, Y, m_h, a_h, sig)
        for is_plus, L_approx, pt_ref in [(True, Lp, ec_add(X, Y)), (False, Lm, ec_add(X, ec_neg(Y)))]:
            assert pt_ref is not None
            L_exact = frac256_ref((m_h * pt_ref[0] + a_h) % P) >> 64
            diff = (L_approx - L_exact) & ((1 << 192) - 1)
            if diff >= (1 << 191): diff -= (1 << 192)
            assert (-12 <= diff <= 9) if is_plus else (-21 <= diff <= 0)
            min_err, max_err = min(min_err, diff), max(max_err, diff)

    inv_neg_p = pow(-P, -1, R256)
    thm1_pairs = [(rng.randrange(1, P), 1), (rng.randrange(1, P), P - 1)] + [
        (rng.randrange(1, P), rng.randrange(1, P)) for _ in range(126)
    ]
    for a, b in thm1_pairs:
        m1 = ((a * b) * inv_neg_p) & (R256 - 1)
        m2 = (((P - a) * b) * inv_neg_p) & (R256 - 1)
        assert (m1 + m2) in (R256 - b, 2 * R256 - b) and (b != 1 or m1 + m2 == R256 - 1)
        s1 = (a * b + m1 * P) >> 256
        s2 = ((P - a) * b + m2 * P) >> 256
        assert (s1 + s2) in (P, 2 * P) and (1 if s1 >= R256 else 0) + (1 if s2 >= R256 else 0) <= 1

    P1, P2 = ec_mul(rng.randrange(1, R), G_PT), ec_mul(rng.randrange(1, R), G_PT)
    for a_pt, b_pt in [(None, None), (None, P1), (P1, None), (P1, ec_neg(P1)), (P1, P1), (P1, P2)]:
        assert from_proj(rcb_add_proj(to_proj(a_pt), to_proj(b_pt))) == ec_add(a_pt, b_pt)
    assert from_proj(rcb_dbl_proj(to_proj(None))) is None
    assert from_proj(rcb_dbl_proj(to_proj(P1))) == ec_add(P1, P1)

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
            cur = s_add(cur, cur); k >>= 1
        return acc
    pts_s = []
    for x in range(ps):
        rhs = (x * x * x + as_ * x + bs_) % ps
        if rhs == 0: pts_s.append((x, 0))
        elif pow(rhs, (ps - 1) // 2, ps) == 1:
            y = pow(rhs, (ps + 1) // 4, ps); pts_s.extend([(x, y), (x, ps - y)])
    ord_s = len(pts_s) + 1; assert ord_s == 2039
    Gs = pts_s[0]; assert s_mul(ord_s, Gs) is None
    solved_small = 0
    for _ in range(small_trials):
        xs = rng.randrange(1, ord_s); Qs = s_mul(xs, Gs)
        mh, ah = rng.randrange(1, ps), rng.randrange(0, ps)
        XA = [(a, s_mul(a, Gs)) for a in (rng.randrange(1, ord_s) for _ in range(4))]
        XB = [(b, s_mul(b, Gs)) for b in (rng.randrange(1, ord_s) for _ in range(4))]
        tbl: Dict[int, Tuple[int, int, int]] = {}; found = False
        for _step in range(ord_s):
            for pool_id, Xlist in ((0, XA), (1, XB)):
                yp, yq = rng.randrange(1, ord_s), rng.randrange(1, ord_s)
                Y = s_add(s_mul(yp, Gs), s_mul(yq, Qs))
                for a_sc, Xpt in Xlist:
                    for sgn in (1, -1):
                        Z = s_add(Xpt, Y if sgn == 1 else (None if Y is None else (Y[0], (-Y[1]) % ps)))
                        if Z is None: continue
                        key = (mh * Z[0] + ah) % ps
                        pc, qc = (a_sc + sgn * yp) % ord_s, (sgn * yq) % ord_s
                        if key in tbl:
                            op_id, op_c, oq_c = tbl[key]
                            if op_id != pool_id:
                                for es in (1, -1):
                                    den = (qc - es * oq_c) % ord_s
                                    if den != 0:
                                        xc = ((es * op_c - pc) * pow(den, -1, ord_s)) % ord_s
                                        if s_mul(xc, Gs) == Qs:
                                            assert xc == xs; found = True; break
                        else:
                            tbl[key] = (pool_id, pc, qc)
                    if found: break
                if found: break
            if found: break
        assert found; solved_small += 1

    # 7 Negative Controls:
    neg_controls = {}
    for code, reg_k, reg_v, kw, name in [
        ("bad:\n ld64b x8, [x15]\n ret\n", "x15", 0xE880_0000_0000_0000, "overlap", "ld64b_overlap_rejected"),
        ("bad:\n ld64b x8, [x0]\n ret\n", "x0", 0xE880_0000_0000_0008, "aligned", "ld64b_unaligned_rejected"),
    ]:
        try:
            a64_sim.AArch64Sim(code).run("bad", {reg_k: reg_v}, a64_sim.FlatMemory()); raise AssertionError("missed")
        except AssertionError as e:
            assert kw in str(e).lower(); neg_controls[name] = True
    cert = ledger.compute_certificate(BASE_DIR)
    assert Fraction(cert["K_gate"] - 1, 1 << 128) * cert["lo_run"] < ledger.SUCCESS_TARGET
    neg_controls["k_gate_minus_1_fails_039"] = True
    assert cert["claim_frac"] - Fraction(1, 10**15) < cert["log2_hi"]
    neg_controls["claim_minus_1e15_below_log2_hi"] = True
    x_true = rng.randrange(1, R); assert ec_mul((x_true + 1) % R, G_PT) != ec_mul(x_true, G_PT)
    neg_controls["wrong_scalar_rejected"] = True
    try:
        bad_mesh = a64_sim.MeshClusterSim(sim, rows=1, cols=2)
        for c in range(2):
            for _ in range(2): bad_mesh.queue_call((0, c), "block_tx_128_p256", {"x0": a64_sim.PORT_ROW_BASE, "x1": 1 - c, "x2": 0xE880_0000_0000_0000})
        bad_mesh.run_until_all_halted(quantum=10); raise AssertionError("missed overflow")
    except (AssertionError, RuntimeError) as e:
        assert "overflow" in str(e).lower() or "deadlock" in str(e).lower()
        neg_controls["unscheduled_1pkt_fifo_overflow_rejected"] = True
    try:
        pb_oo = a64_sim.PortBank(); m_oo = a64_sim.FlatMemory(ports=pb_oo)
        m_oo.store64(a64_sim.PORT_COL_BASE, (1 << 48) | 1); m_oo.store64(a64_sim.PORT_COL_BASE + 0x50, 0x1234)
        raise AssertionError("missed ooo")
    except AssertionError as e:
        assert "out-of-order" in str(e).lower(); neg_controls["out_of_order_scalar_fifo_rejected"] = True

    return {
        "ldec_observed_err_range": [min_err, max_err], "theorem1_128_pairs_ok": True,
        "rcb_all_8_cases_ok": True, "small_curve_f2003_solved": solved_small, "negative_controls": neg_controls,
    }


def main() -> None:
    raw = "" if sys.stdin.isatty() else sys.stdin.read().strip()
    cfg = json.loads(raw) if raw else {}
    seed = int(cfg.get("seed", 20261202))
    small_trials = int(cfg.get("small_trials", 6))
    assert 0 <= seed <= 2147483647 and 1 <= small_trials <= 50
    rng = random.Random(seed)

    audit_res = check_audit_and_manifest()
    cnt = audit_res["cert"]["counts"]
    sim = load_sim()
    arith_res = check_core_arithmetic(sim, rng, cnt)
    tbl_res = check_table_builders_and_concurrent_ypipe(sim, rng, cnt)
    mesh_v10_res = check_concurrent_mesh_and_v10_proofs(sim, rng, cnt)
    sidon_lp_res = check_sidon_filter_and_lp_invariants(rng)
    drain_ebad_res = check_partial_drain_and_ebad_expanded(sim, rng, cnt)
    e2e_res = check_e2e_zero_synthesis(sim, rng)
    probe_res = check_home_probing_cap_and_gate(sim)
    misc_res = check_ldec_rcb_thm1_small_and_neg(sim, rng, small_trials)

    out = {
        "submission": "flat64-cohort-v10",
        "seed": seed,
        "small_trials": small_trials,
        "all_checks_pass": True,
        "audit": {k: v for k, v in audit_res.items() if k != "cert"},
        "core_arithmetic": arith_res,
        "builders_and_concurrent_ypipe": tbl_res,
        "concurrent_mesh_and_v10_proofs": mesh_v10_res,
        "sidon_and_lp_invariants": sidon_lp_res,
        "partial_drain_and_ebad": drain_ebad_res,
        "e2e_zero_synthesis_dlog": e2e_res,
        "home_probing_and_gate": probe_res,
        "ldec_rcb_thm1_small_neg": misc_res,
    }
    print(json.dumps(out, indent=2))


if __name__ == "__main__":
    main()
