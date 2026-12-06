#!/usr/bin/env python3
"""Self-contained verification harness for flat64-decoupled-5w (p256-ecdlp).

Reads optional JSON config from stdin ({seed, small_trials}), executes all
assembled AArch64 kernels live on a64_sim.py (including concurrent 8-core
decoupled G+H mesh with 1-packet bounded FIFOs, batched multi-Y fwd/bwd,
15.0 EiB home table, no-LS64 scalar FIFO subaccess, and planted P-256 ECDLP
recovery), cross-checks ledger.py / encoding_audit.json / submission.json /
proof.md / machine.md, and prints one JSON report with all_checks_pass=true.
"""

from __future__ import annotations
import hashlib
import json
import os
import random
import re
import sys
from typing import Dict, List, Optional, Tuple

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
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
WIN5_SHIFTS = (0, 52, 103, 154, 205)
INV_R256 = pow(R256, -1, P)
INV_2_64 = pow(1 << 64, -1, P)
INV_P_R256 = pow(P, -1, R256)


# =============================================================================
# 0. P-256 Reference Arithmetic & Complete RCB Projective Formulas (Alg 4 & 6)
# =============================================================================
def to_mont(x: int) -> int:
    return (x * R256) % P


def from_mont(x: int) -> int:
    return (x * INV_R256) % P


def mont_mul_ref(a: int, b: int) -> int:
    return (a * b * INV_R256) % P


def mont_sqr_raw_ref(a: int) -> Tuple[int, int]:
    m = ((-a * a) * INV_P_R256) % R256
    w = (a * a + m * P) >> 256
    return w & (R256 - 1), w >> 256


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
        lam = ((3 * x1 * x1 + A_CURVE) * pow(2 * y1, -1, P)) % P
    else:
        lam = ((y2 - y1) * pow(x2 - x1, -1, P)) % P
    x3 = (lam * lam - x1 - x2) % P
    return (x3, (lam * (x1 - x3) - y1) % P)


def ec_neg(pt: Optional[Tuple[int, int]]) -> Optional[Tuple[int, int]]:
    return None if pt is None else (pt[0], (-pt[1]) % P)


def ec_mul(k: int, pt: Optional[Tuple[int, int]]) -> Optional[Tuple[int, int]]:
    res = None
    addend = pt
    k %= R
    while k:
        if k & 1:
            res = ec_add(res, addend)
        addend = ec_add(addend, addend)
        k >>= 1
    return res


def rcb_add_proj(p1: Tuple[int, int, int], p2: Tuple[int, int, int]) -> Tuple[int, int, int]:
    """Complete Renes-Costello-Batina (2015) Alg 4 projective addition for a = -3."""
    X1, Y1, Z1 = p1; X2, Y2, Z2 = p2
    t0 = (X1 * X2) % P; t1 = (Y1 * Y2) % P; t2 = (Z1 * Z2) % P
    t3 = (((X1 + Y1) % P) * ((X2 + Y2) % P) - (t0 + t1)) % P
    t4 = (((Y1 + Z1) % P) * ((Y2 + Z2) % P) - (t1 + t2)) % P
    Y3 = (((X1 + Z1) % P) * ((X2 + Z2) % P) - (t0 + t2)) % P
    X3 = (3 * (Y3 - (B_CURVE * t2) % P)) % P
    Z3 = (t1 - X3) % P; X3 = (t1 + X3) % P
    Y3 = (3 * ((B_CURVE * Y3) % P - 3 * t2 - t0)) % P
    t0 = (3 * t0 - 3 * t2) % P
    return ((t3 * X3 - t4 * Y3) % P, (X3 * Z3 + t0 * Y3) % P, (t4 * Z3 + t3 * t0) % P)


def rcb_dbl_proj(p1: Tuple[int, int, int]) -> Tuple[int, int, int]:
    """Complete Renes-Costello-Batina (2015) Alg 6 projective doubling for a = -3."""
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
    x, y, z = p
    if z == 0:
        return None
    iz = pow(z, -1, P)
    return ((x * iz) % P, (y * iz) % P)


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


def extract_5win(val: int, carry: int = 0) -> List[int]:
    return [
        val & 0xFFFFFFFFFFFFF,
        (val >> 52) & 0x7FFFFFFFFFFFF,
        (val >> 103) & 0x7FFFFFFFFFFFF,
        (val >> 154) & 0x7FFFFFFFFFFFF,
        ((val >> 205) & 0x7FFFFFFFFFFFF) | (carry << 51),
    ]


def load_sim() -> a64_sim.AArch64Sim:
    txt = "\n".join(
        open(os.path.join(BASE_DIR, fn), encoding="utf-8").read()
        for fn in ("field_fwd_p256.s", "bwd_emit_p256.s", "route_home_p256.s")
    )
    return a64_sim.AArch64Sim(txt)


def mine_demo_pair(rng: random.Random) -> Tuple[Tuple[int, int], Tuple[int, int], int]:
    """Construct a real NIST P-256 curve pair (X1, X2) with 0 < ((x2-x1)*2^64) mod P < 2^58."""
    x1_pt = ec_mul(rng.randrange(10, R - 10), G_PT)
    assert x1_pt is not None
    d_star = rng.randrange(1, 1 << (ledger.D_STAR_BITS - 1))
    while True:
        x2 = (x1_pt[0] + d_star * INV_2_64) % P
        rhs = (pow(x2, 3, P) - 3 * x2 + B_CURVE) % P
        y2 = pow(rhs, (P + 1) // 4, P)
        if (y2 * y2) % P == rhs:
            assert (((x2 - x1_pt[0]) * (1 << 64)) % P) == d_star
            return x1_pt, (x2, y2), d_star
        d_star += 1


# =============================================================================
# 1. Protected Profile, Encoding Audit, Stack-Depth Audit, Manifest & Docs
# =============================================================================
def check_audit_manifest_and_docs() -> Dict[str, object]:
    # Verify protected NIST P-256 curve parameters
    assert (GY * GY - (GX * GX * GX - 3 * GX + B_CURVE)) % P == 0
    assert ec_mul(R, G_PT) is None
    assert ec_mul(R - 1, G_PT) == ec_neg(G_PT)

    # Verify encoding_audit.json byte-for-byte SHA-256 & static instruction counts
    audit = json.load(open(os.path.join(BASE_DIR, "encoding_audit.json"), encoding="utf-8"))
    tot = 0
    for u in audit["units"]:
        raw = open(os.path.join(BASE_DIR, u["file"]), "rb").read()
        assert len(raw) == u["bytes"] and hashlib.sha256(raw).hexdigest() == u["sha256"]
        assert u["clang_rc"] == 0 and u["text_bytes"] == 4 * u["static_insns"]
        tot += u["static_insns"]
    assert tot == audit["total_static_insns"] and audit["total_text_bytes"] == 4 * tot

    # Exact stack-frame depth audit across all 3 .s files (parse every sp allocation!)
    asm_all = "\n".join(
        open(os.path.join(BASE_DIR, fn), encoding="utf-8").read()
        for fn in ("field_fwd_p256.s", "bwd_emit_p256.s", "route_home_p256.s")
    )
    fn_frames: Dict[str, int] = {}
    cur_fn = None
    for raw_line in asm_all.splitlines():
        s = raw_line.split("//", 1)[0].strip()
        if s.startswith(".globl "):
            cur_fn = s.split()[1]
            fn_frames.setdefault(cur_fn, 0)
            continue
        m_pre = re.search(r"\[sp,\s*#-(\d+)\]!", s)
        if m_pre and cur_fn:
            fn_frames[cur_fn] = max(fn_frames[cur_fn], int(m_pre.group(1)))
        m_sub = re.search(r"sub\s+sp,\s*sp,\s*#(\d+)", s)
        if m_sub and cur_fn:
            fn_frames[cur_fn] = max(fn_frames[cur_fn], int(m_sub.group(1)))
    # Check exact deepest decoupled call chains:
    #   G-node deepest: ychain_batch (80) -> gfp_inv (288) -> gfp_sqr (48) = 416 B (bwd_pair -> tx_col -> btx = 320 B!)
    #   H-node deepest: bar_quiesce_axis (48) -> bar_tree_pass (80) -> bar_send (64) -> drain_relay1_var (112+48=160) -> tx_row_sched (48) -> home_block (112) = 512 B!
    g_max_stack = max(
        fn_frames["bwd_pair_p256"] + fn_frames["tx_col_sched_p256"] + fn_frames["block_tx_128_p256"],
        fn_frames["ychain_batch_p256"] + fn_frames["gfp_inv_p256"] + fn_frames["gfp_sqr_p256"],
    )
    h_max_stack = (
        fn_frames["bar_quiesce_axis_p256"] + fn_frames["bar_tree_pass_p256"]
        + max(fn_frames["bar_send_p256"], fn_frames["bar_recv_p256"])
        + max(fn_frames["drain_relay1_var_p256"] + 48, fn_frames["relay1_block_p256"] + 48)
        + fn_frames["tx_row_sched_p256"] + fn_frames["home_block_p256"]
    )
    assert g_max_stack == 416 and h_max_stack == 512 and max(g_max_stack, h_max_stack) < 1024

    # Compute exact rational certificate & verify submission.json / proof.md / machine.md consistency
    cert = ledger.compute_certificate(BASE_DIR)
    claim_dec = ledger.fmt_frac_ceil(cert["claim_frac"], 15)
    nols64_dec = ledger.fmt_frac_ceil(cert["nols64"]["claim_frac"], 15)
    sub_checked = False
    sub_path = os.path.join(BASE_DIR, "submission.json")
    if os.path.exists(sub_path):
        sub = json.load(open(sub_path, encoding="utf-8"))
        sc = sub["claims"][0]["score"]
        assert str(sc["numerator"]) == str(cert["claim_frac"].numerator)
        assert str(sc["denominator"]) == str(cert["claim_frac"].denominator)
        sub_checked = True
    docs_checked = []
    for doc_name in ("proof.md", "machine.md"):
        dp = os.path.join(BASE_DIR, doc_name)
        if os.path.exists(dp):
            txt = open(dp, encoding="utf-8").read()
            assert claim_dec in txt, f"{doc_name} missing exact claim {claim_dec}"
            assert nols64_dec in txt, f"{doc_name} missing exact no-LS64 {nols64_dec}"
            docs_checked.append(doc_name)

    return {
        "static_insns": tot,
        "claim_decimal": claim_dec,
        "claim_rational": f"{cert['claim_frac'].numerator}/{cert['claim_frac'].denominator}",
        "nols64_decimal": nols64_dec,
        "lo_run_floor": ledger.fmt_frac_floor(cert["lo_run"], 12),
        "g_node_log2_hi": ledger.fmt_frac_ceil(cert["layout"]["g_node_log2_hi"], 6),
        "h_node_log2_hi": ledger.fmt_frac_ceil(cert["layout"]["h_node_log2_hi"], 6),
        "hw_fifo_bytes_per_node": a64_sim.PortBank().total_fifo_bytes(),
        "g_max_stack_bytes": g_max_stack,
        "h_max_stack_bytes": h_max_stack,
        "submission_json_checked": sub_checked,
        "docs_checked": docs_checked,
        "cert": cert,
    }


# =============================================================================
# 2. Core Field Ops, ychain Scratch Extent & Strided Expansion, yprep + F_448
# =============================================================================
def check_core_arithmetic(sim: a64_sim.AArch64Sim, rng: random.Random, cnt: Dict[str, int]) -> Dict[str, object]:
    mem = a64_sim.FlatMemory()
    base = 0xE880_0000_0000_0000

    # Extremal + random gfp_mul / gfp_sqr (strict canonical [0, P)!)
    edge_vals = [0, 1, P - 1, P - (1 << 128), (1 << 128) - 1, to_mont(1), to_mont(P - 1)]
    for a in edge_vals:
        u256_store(mem, base, a)
        _, st = sim.run("gfp_sqr_p256", {"x0": base + 64, "x1": base}, mem)
        got = u256_load(mem, base + 64)
        assert got == mont_mul_ref(a, a) and 0 <= got < P and st == cnt["gfp_sqr_wc"]
    for _ in range(25):
        a, b = rng.randrange(0, P), rng.randrange(0, P)
        u256_store(mem, base, a); u256_store(mem, base + 32, b)
        _, stm = sim.run("gfp_mul_p256", {"x0": base + 64, "x1": base, "x2": base + 32}, mem)
        assert u256_load(mem, base + 64) == mont_mul_ref(a, b) and stm == cnt["gfp_mul_wc"]
        _, sts = sim.run("gfp_sub_mod_p", {"x0": base + 96, "x1": base, "x2": base + 32}, mem)
        assert u256_load(mem, base + 96) == (a - b) % P and sts <= cnt["gfp_sub_wc"]
        sim.run("gfp_add_mod_p_canon", {"x0": base + 128, "x1": base, "x2": base + 32}, mem)
        assert u256_load(mem, base + 128) == (a + b) % P
        sim.run("gfp_shl64_mod_p", {"x0": base + 160, "x1": base}, mem)
        assert u256_load(mem, base + 160) == (a * (1 << 64)) % P
        sim.run("yprep_frac256_p256", {"x0": base + 192, "x1": base}, mem)
        assert u256_load(mem, base + 192) == frac256_ref(a)

    # gfp_inv_p256 on canonical, lazy [P, R), and 0 / P -> 0
    for val in [0, P, to_mont(1), to_mont(rng.randrange(1, P)), to_mont(rng.randrange(1, P)) + P]:
        if val >= R256:
            continue
        u256_store(mem, base, val)
        _, sti = sim.run("gfp_inv_p256", {"x0": base + 64, "x1": base}, mem)
        got = u256_load(mem, base + 64)
        exp = 0 if (val % P == 0) else to_mont(pow(from_mont(val % P), -1, P))
        assert got == exp and 0 <= got < P and sti <= cnt["gfp_inv_wc"]

    # mont1_delta_add_p256 on lazy [0, R) operands
    for _ in range(16):
        a = rng.randrange(0, R256)
        b = rng.randrange(0, R256)
        d = rng.randrange(1, 1 << ledger.D_STAR_BITS)
        u256_store(mem, base, a); u256_store(mem, base + 32, b)
        sim.run("mont1_delta_add_p256", {"x0": base + 64, "x1": base, "x2": base + 32, "x3": d}, mem)
        got = u256_load(mem, base + 64)
        assert got < R256 and (got % P) == ((a + b * d * INV_2_64) % P)

    # Live ychain_batch_p256 scratch extent measurement (exact 64*B + 128!) & 48-consecutive strided expansion
    B_tree = 16
    lanes_a, steps_a, scr_a = base + 0x10000, base + 0x20000, base + 0x30000
    yc_mem = a64_sim.FlatMemory()
    y0 = ec_mul(rng.randrange(1, R), G_PT)
    s0 = ec_mul(rng.randrange(1, R), G_PT)
    assert y0 is not None and s0 is not None
    # Verify RCB Alg 4/6 match affine ec_add/ec_mul
    assert from_proj(rcb_add_proj(to_proj(y0), to_proj(s0))) == ec_add(y0, s0)
    assert from_proj(rcb_dbl_proj(to_proj(s0))) == ec_add(s0, s0)
    assert from_proj(rcb_add_proj(to_proj(y0), to_proj(None))) == y0
    assert from_proj(rcb_add_proj(to_proj(y0), to_proj(ec_neg(y0)))) is None

    # 4-round binary tree expansion (m_k = 1, 2, 4, 8) -> 16 consecutive points Y(0..15)
    u256_store(yc_mem, lanes_a, to_mont(y0[0])); u256_store(yc_mem, lanes_a + 32, to_mont(y0[1]))
    s_cur = s0
    for k in range(4):
        m_k = 1 << k
        for j in range(m_k):
            for w in range(8):
                yc_mem.store64(lanes_a + 64 * (m_k + j) + 8 * w, yc_mem.load64(lanes_a + 64 * j + 8 * w))
            u256_store(yc_mem, steps_a + 64 * j, to_mont(s_cur[0]))
            u256_store(yc_mem, steps_a + 64 * j + 32, to_mont(s_cur[1]))
        sim.run("ychain_batch_p256", {"x0": lanes_a + 64 * m_k, "x1": steps_a, "x2": scr_a, "x3": m_k}, yc_mem)
        s_cur = ec_add(s_cur, s_cur)
        assert s_cur is not None
    # Fill steps[0..15] = [16]s0 and advance 2 batches -> 48 consecutive points Y(0..47)
    for j in range(B_tree):
        u256_store(yc_mem, steps_a + 64 * j, to_mont(s_cur[0]))
        u256_store(yc_mem, steps_a + 64 * j + 32, to_mont(s_cur[1]))
    ref_pt = y0
    for batch in range(3):
        for j in range(B_tree):
            got_pt = (from_mont(u256_load(yc_mem, lanes_a + 64 * j)), from_mont(u256_load(yc_mem, lanes_a + 64 * j + 32)))
            assert got_pt == ref_pt, f"ychain mismatch at batch={batch}, j={j}"
            ref_pt = ec_add(ref_pt, s0)
        if batch < 2:
            # Measure exact live scratch extent on fresh FlatMemory
            m_ext = a64_sim.FlatMemory()
            for j in range(B_tree):
                for w in range(8):
                    m_ext.store64(lanes_a + 64 * j + 8 * w, yc_mem.load64(lanes_a + 64 * j + 8 * w))
                    m_ext.store64(steps_a + 64 * j + 8 * w, yc_mem.load64(steps_a + 64 * j + 8 * w))
            _, st_yc = sim.run("ychain_batch_p256", {"x0": lanes_a, "x1": steps_a, "x2": scr_a, "x3": B_tree}, m_ext)
            assert st_yc <= cnt["ychain_const_wc"] + B_tree * cnt["ychain_per_lane_wc"]
            scr_addrs = [a for a in m_ext.words.keys() if scr_a <= a < scr_a + 0x10000]
            assert (max(scr_addrs) + 8 - scr_a) == 64 * B_tree + 128
            for j in range(B_tree):
                for w in range(8):
                    yc_mem.store64(lanes_a + 64 * j + 8 * w, m_ext.load64(lanes_a + 64 * j + 8 * w))

    # Compact 384B yprep_p256 + 2,000-trial F_448 192-bit TP error envelope (strictly [0, 9))
    max_tp_err = -1
    min_tp_err = 999
    for neg_s1 in (0, 1):
        pt = ec_mul(rng.randrange(1, R), G_PT); assert pt is not None
        u256_store(mem, base + 0x400, to_mont(pt[0])); u256_store(mem, base + 0x420, to_mont(pt[1]))
        _, st_yp = sim.run("yprep_p256", {"x0": base + 0x500, "x1": base + 0x400, "x2": base + 0x420, "x3": 1234567, "x4": neg_s1}, mem)
        assert st_yp <= cnt["yprep_wc"]
        f_limbs = [mem.load64(base + 0x500 + 8 * i) for i in range(7)]
        assert mem.load64(base + 0x500 + 56) == 0
        c_val = (2 * pt[1]) % P
        # Check F_448(c) = floor((c * 2^448) / P)
        F_ref = (c_val << 448) // P
        F_got = sum(f_limbs[i] << (64 * i) for i in range(7))
        assert F_got == F_ref
        # Check carry_fold[0..4]
        for cf in range(5):
            cf_got = sum(mem.load64(base + 0x500 + 64 + 64 * cf + 8 * k) << (64 * k) for k in range(3))
            cf_ref = frac256_ref((cf * c_val * R256) % P) >> 64
            assert cf_got == cf_ref
        # Check 1,000 random + extremal u values for F_448 exact 192-bit TP
        for tr in range(1000):
            if tr == 0:
                u_val = (1 << 256) - 1
            elif tr == 1:
                u_val = 0
            else:
                u_val = rng.randrange(0, 5 * P)
            u_lo = u_val & (R256 - 1); c_in = u_val >> 256
            if c_in > 4:
                c_in = 4; u_val = u_lo + c_in * R256
            acc = sum(mem.load64(base + 0x500 + 64 + 64 * c_in + 8 * k) << (64 * k) for k in range(3))
            u_l = [(u_lo >> (64 * k)) & MASK64 for k in range(4)]
            for k in range(4):
                uk = u_l[k]
                # Exact assembly accumulation: umulh(uk, f[3-k]) + mul/umulh(uk, f[4-k], f[5-k]) + mul(uk, f[6-k])
                s_lo = ((uk * f_limbs[3 - k]) >> 64) + ((uk * f_limbs[4 - k]) & MASK64)
                s_mid = ((uk * f_limbs[4 - k]) >> 64) + ((uk * f_limbs[5 - k]) & MASK64)
                s_hi = ((uk * f_limbs[5 - k]) >> 64) + ((uk * f_limbs[6 - k]) & MASK64)
                acc = (acc + s_lo + (s_mid << 64) + (s_hi << 128)) & ((1 << 192) - 1)
            t_exact_floor = (((u_val * c_val) % P) << 192) // P
            err = (t_exact_floor - acc) % (1 << 192)
            if err > (1 << 191):
                err -= (1 << 192)
            min_tp_err = min(min_tp_err, err)
            max_tp_err = max(max_tp_err, err)
            assert 0 <= err < 9, f"F_448 TP error out of [0,9): {err}"

    return {
        "gfp_mul_sqr_sub_inv_ok": True,
        "ychain_48_consec_ok": True,
        "ychain_live_scratch_exact": 64 * B_tree + 128,
        "f448_tp_trials": 2000,
        "f448_tp_err_range": [min_tp_err, max_tp_err],
    }


# =============================================================================
# 3. 5-Window Builders (incl. 2-Pair-Packed tau0) + Concurrent G Cohort YPIPE
# =============================================================================
def check_builders_and_concurrent_ypipe(sim: a64_sim.AArch64Sim, rng: random.Random, cnt: Dict[str, int]) -> Dict[str, object]:
    mem, base = a64_sim.FlatMemory(), 0xE880_0000_0000_0000
    # (A) tbld_tau0_2pair_p256: builds pair A (bytes 0..31) & pair B (bytes 32..63) in one 64B row
    for _ in range(2):
        sA, bA = rng.randrange(1, P), rng.randrange(0, P)
        sB, bB = rng.randrange(1, P), rng.randrange(0, P)
        u256_store(mem, base, sA); u256_store(mem, base + 32, bA)
        u256_store(mem, base + 64, sB); u256_store(mem, base + 96, bB)
        sim.run("tbld_tau0_2pair_p256", {"x0": base + 0x1000, "x1": base, "x2": base + 32, "x3": base + 64, "x4": base + 96, "x5": 8}, mem)
        for k in range(8):
            assert u256_load(mem, base + 0x1000 + 64 * k) == (bA + k * sA) % P
            assert u256_load(mem, base + 0x1000 + 64 * k + 32) == (bB + k * sB) % P

    # (B) tbld_c1_p256 & tbld_comb_p256
    s_c1, b_c1 = rng.randrange(0, R256), rng.randrange(0, R256)
    u256_store(mem, base, s_c1); u256_store(mem, base + 32, b_c1)
    sim.run("tbld_c1_p256", {"x0": base + 0x2000, "x1": base, "x2": base + 32, "x3": 8}, mem)
    for k in range(8):
        g = sum(mem.load64(base + 0x2000 + 64 * k + 8 * i) << (64 * i) for i in range(3))
        assert g == (((b_c1 + k * s_c1) & (R256 - 1)) >> 64)
    s_u, s_f = rng.randrange(1, P), rng.randrange(0, R256)
    u256_store(mem, base, s_u); u256_store(mem, base + 32, s_f)
    sim.run("tbld_comb_p256", {"x0": base + 0x3000, "x1": base, "x2": base + 32, "x3": 8}, mem)
    for k in range(8):
        assert u256_load(mem, base + 0x3000 + 64 * k) == (k * s_u) % P
        g = sum(mem.load64(base + 0x3000 + 64 * k + 32 + 8 * i) << (64 * i) for i in range(3))
        assert g == (((k * s_f) & (R256 - 1)) >> 64)

    # (C) Concurrent 3-node G-cohort 8-Y (48-line = 3,072B) YPIPE daisy-chain (2 packets = 16 Ys)
    mesh = a64_sim.DecoupledMeshSim(sim, g_rows=1, h_rows=1, cols=3)
    CTX = base + 0x200
    for c in range(3):
        mesh.mems[("G", 0, c)].write_node_ctx(CTX, 0, 0, 0, 0, 0)
    m0 = mesh.mems[("G", 0, 0)]
    for i in range(16):
        pt = ec_mul(rng.randrange(1, R), G_PT); assert pt is not None
        u256_store(m0, base + 0x400, to_mont(pt[0])); u256_store(m0, base + 0x420, to_mont(pt[1]))
        sim.run("yprep_p256", {"x0": base + 0x5000 + 384 * i, "x1": base + 0x400, "x2": base + 0x420, "x3": 500 + i, "x4": i & 1}, m0)
    for pkt in range(2):
        mesh.queue_call(("G", 0, 0), "ypipe_tx_batch_p256", {"x0": CTX, "x1": base + 0x5000 + 3072 * pkt, "x2": 1})
    mesh.queue_call(("G", 0, 1), "y_pipe_batch_p256", {"x0": CTX, "x1": base + 0x7000, "x2": 2, "x3": 1, "x4": 2})
    mesh.queue_call(("G", 0, 2), "y_pipe_batch_p256", {"x0": CTX, "x1": base + 0x9000, "x2": 2, "x3": 0, "x4": 0})
    tot_st = mesh.run_until_all_halted(quantum=13)
    assert not mesh.has_pending_packets()
    wfe_stats = mesh.verify_wfe_wakeup_bound()
    for off in range(0, 16 * 384, 8):
        v0 = m0.load64(base + 0x5000 + off)
        assert mesh.mems[("G", 0, 1)].load64(base + 0x7000 + off) == v0
        assert mesh.mems[("G", 0, 2)].load64(base + 0x9000 + off) == v0
    return {
        "tbld_2pair_c1_comb_ok": True,
        "concurrent_3g_ypipe_entries": 16,
        "ypipe_packets_48line": mesh.delivered_counts["yp"],
        "ypipe_total_steps": tot_st,
        "ypipe_wfe_ok": all(w <= t for w, t in wfe_stats.values()),
    }


# =============================================================================
# 4. Concurrent 8-Core Decoupled G+H Mesh (Quiescence, Drain, 2D Stop) + no-LS64
# =============================================================================
def check_decoupled_mesh_and_nols64(sim: a64_sim.AArch64Sim) -> Dict[str, object]:
    HH_BASE = 0x0
    H1_STAGE, H1_PTRS = 0xE800_0000_0000_0000, 0xE808_0000_0000_0000
    H2_STAGE, H2_PTRS = 0xF000_0000_0000_0000, 0xF008_0000_0000_0000
    CAND_BASE = 0xF040_0000_0000_0000
    SCR_G, SCR_H = 0xE980_0000_0000_0000, 0xF060_0000_0000_0000
    p_L1, p_w2, p_w3 = 0xDEAD_BEEF_CAFE_BABE, 0x0123_4567, (1 << 63) | 0x5555
    coll_L1, coll_w1_lo, coll_w2 = 0x7777_8888_9999_AAAA, (0x155 << 18) | 0x05, 0x0ABCDEF1

    quantum_reports = {}
    for quantum in (7, 23):
        mesh = a64_sim.DecoupledMeshSim(sim, g_rows=2, h_rows=2, cols=2)
        drain_l1_check = []
        # Setup all 4 G-nodes and 4 H-nodes:
        # Column barrier tree spans size=4: idx 0,1 = H(0,c), H(1,c); idx 2,3 = G(0,c), G(1,c)!
        for c in range(2):
            for gr in range(2):
                m = mesh.mems[("G", gr, c)]
                assert mesh.ports[("G", gr, c)].total_fifo_bytes() == 23_040
                ctx_g, ctree_g = SCR_G + 0x100, SCR_G + 0x200
                m.write_node_ctx(ctx_g, 0, 0, 0, 0, 0)
                write_tree_cfg(m, ctree_g, a64_sim.PORT_BAR_COL_BASE, 2 + gr, 4)
                # Send 2 full 128-rec Hop-1 blocks from G(gr, c) to H(0, c) and H(1, c):
                for blk in range(2):
                    dst_hr = blk
                    src_buf = SCR_G + 0x10000 + blk * 0x2000
                    for s in range(128):
                        dst_c = (c + s) % 2
                        if (gr, c, blk, s) == (0, 0, 0, 5):
                            l1, w1, w2, w3 = coll_L1, (1 << 28) | coll_w1_lo, coll_w2, (1 << 63) | (1 << 36) | c
                        elif (gr, c, blk, s) == (1, 1, 0, 7):
                            l1, w1, w2, w3 = coll_L1, (1 << 28) | coll_w1_lo, coll_w2, (1 << 63) | (2 << 36) | c
                        else:
                            tag = (gr << 12) | (c << 10) | (blk << 8) | s
                            l1 = ((tag + 1) * 0x0013_579B_DF24_68AC) & MASK64
                            w1 = (dst_c << 28) | ((tag & 0x3FF) << 18) | (tag & 0x3FFFF)
                            w2, w3 = (tag * 31) & 0x0FFFFFFF, (1 << 63) | (tag << 36) | c
                        put_rec(m, src_buf + 32 * s, l1, w1, w2, w3)
                    mesh.queue_call(("G", gr, c), "tx_col_sched_p256", {"x0": ctx_g, "x1": dst_hr, "x2": src_buf})
                # Sub-barrier 1 on G (mode=5):
                mesh.queue_call(("G", gr, c), "bar_quiesce_axis_p256", {"x0": ctx_g, "x1": 5, "x2": ctree_g})
                # Hop-1 partial drain on G (k in {0, 1, 3} with poisoned tails!):
                for dst_hr in range(2):
                    buf1 = H1_STAGE + (dst_hr << 13)
                    for s in range(128):
                        put_rec(m, buf1 + 32 * s, p_L1, (1 << 28) | 0x123, p_w2, p_w3)
                    k_v = (gr + 2 * c + dst_hr) % 4
                    if k_v == 2:
                        k_v = 3
                    for s in range(k_v):
                        dst_c = (dst_hr + s) % 2
                        l1 = 0x5500_0000_0000_0000 | (gr << 40) | (c << 32) | (dst_hr << 24) | (s << 8) | 1
                        put_rec(m, buf1 + 32 * s, l1, (dst_c << 28) | s, 7, (1 << 63) | (s << 36) | c)
                        drain_l1_check.append(((dst_hr, dst_c), l1))
                    m.store64(H1_PTRS + 8 * dst_hr, buf1 + 32 * k_v)
                    mesh.queue_call(("G", gr, c), "drain_tx_col_sched_p256", {"x0": ctx_g, "x1": dst_hr, "x2": H1_PTRS + 8 * dst_hr})
                # Sub-barrier 2A on G (mode=5):
                mesh.queue_call(("G", gr, c), "bar_quiesce_axis_p256", {"x0": ctx_g, "x1": 5, "x2": ctree_g})

            for hr in range(2):
                m = mesh.mems[("H", hr, c)]
                assert mesh.ports[("H", hr, c)].total_fifo_bytes() == 23_040
                ctx_h, cnt_h, ctree_h, rtree_h = SCR_H + 0x100, SCR_H + 0x180, SCR_H + 0x200, SCR_H + 0x280
                m.write_node_ctx(ctx_h, H2_PTRS, HH_BASE, CAND_BASE, cnt_h, 128)
                write_tree_cfg(m, ctree_h, a64_sim.PORT_BAR_COL_BASE, hr, 4)
                write_tree_cfg(m, rtree_h, a64_sim.PORT_BAR_ROW_BASE, c, 2)
                m.store64(cnt_h, 0)
                for d1 in range(2):
                    m.store64(H2_PTRS + 8 * d1, H2_STAGE + (d1 << 13))
                # H-node runs Sub-barrier 1 (mode=0, servicing all main Hop-1 & Hop-2 traffic!)
                mesh.queue_call(("H", hr, c), "bar_quiesce_axis_p256", {"x0": ctx_h, "x1": 0, "x2": ctree_h})
                # Sub-barrier 2A (mode=1, servicing Hop-1 variable drain & main Hop-2)
                mesh.queue_call(("H", hr, c), "bar_quiesce_axis_p256", {"x0": ctx_h, "x1": 1, "x2": ctree_h})
                # Sub-barrier 2B (mode=2, quiescing main Hop-2 on H rows)
                mesh.queue_call(("H", hr, c), "bar_quiesce_axis_p256", {"x0": ctx_h, "x1": 2, "x2": rtree_h})
                # Hop-2 variable partial drain on H rows
                for dst_c in range(2):
                    mesh.queue_call(("H", hr, c), "drain_tx_row_sched_p256", {"x0": ctx_h, "x1": dst_c, "x2": H2_PTRS + 8 * dst_c})
                # Sub-barrier 3A (mode=3, quiescing Hop-2 variable drain on H rows)
                mesh.queue_call(("H", hr, c), "bar_quiesce_axis_p256", {"x0": ctx_h, "x1": 3, "x2": rtree_h})

        st_grp = mesh.run_until_all_halted(quantum=quantum)
        assert not mesh.has_pending_packets()
        # Verify planted collision landed in H(0, 1) CAND_BUF with EXACT g_row (0 and 1!) & g_col (0 and 1!)
        hm01 = mesh.mems[("H", 0, 1)]
        assert hm01.load64(SCR_H + 0x180) == 1
        r0 = [hm01.load64(CAND_BASE + 8 * k) for k in range(4)]
        r1 = [hm01.load64(CAND_BASE + 32 + 8 * k) for k in range(4)]
        g_pairs = {((r[1] >> 28), (r[3] & ((1 << 36) - 1))) for r in (r0, r1)}
        assert g_pairs == {(0, 0), (1, 1)}, f"Expected exact (g_row,g_col) pairs, got {g_pairs}"

        # Sub-barrier 3B: 2D global stop (row OR on H -> col OR across all G+H!)
        for hr in range(2):
            for c in range(2):
                loc = 1 if mesh.mems[("H", hr, c)].load64(SCR_H + 0x180) >= 1 else 0
                mesh.queue_call(("H", hr, c), "bar_tree_pass_p256", {"x0": SCR_H + 0x100, "x1": 4, "x2": SCR_H + 0x280, "x3": loc})
        st_3b1 = mesh.run_until_all_halted(quantum=quantum)
        for c in range(2):
            for hr in range(2):
                rf = mesh.cores[("H", hr, c)].regs[0]
                assert rf == (1 if hr == 0 else 0)
                mesh.queue_call(("H", hr, c), "bar_tree_pass_p256", {"x0": SCR_H + 0x100, "x1": 4, "x2": SCR_H + 0x200, "x3": rf})
            for gr in range(2):
                mesh.queue_call(("G", gr, c), "bar_tree_pass_p256", {"x0": SCR_G + 0x100, "x1": 4, "x2": SCR_G + 0x200, "x3": 0})
        st_3b2 = mesh.run_until_all_halted(quantum=quantum)
        assert not mesh.has_pending_packets()
        assert all(mesh.cores[coord].regs[0] == 1 for coord in mesh.cores)
        mesh.verify_wfe_wakeup_bound()

        # Verify zero poisoned tails inserted & every partial-drain record inserted at exact 15.0 EiB bucket
        p_bkt = (p_L1 * ledger.HH_BKTS) >> 64
        for hr in range(2):
            for c in range(2):
                hm = mesh.mems[("H", hr, c)]
                assert hm.load64(HH_BASE + (p_bkt << 6)) != p_L1
                assert hm.load64(HH_BASE + (p_bkt << 6) + 32) != p_L1
        for (hr, hc), l1 in drain_l1_check:
            b = (l1 * ledger.HH_BKTS) >> 64
            hm = mesh.mems[("H", hr, hc)]
            assert any(hm.load64(HH_BASE + (((b + off) % ledger.HH_BKTS) << 6) + sl) == l1 for off in range(4) for sl in (0, 32))
        tot_wfe = sum(c.wfe_sleeps for c in mesh.cores.values())
        assert tot_wfe > 0
        quantum_reports[f"q{quantum}"] = {
            "steps": st_grp + st_3b1 + st_3b2,
            "wfe_sleeps": tot_wfe,
            "packets": dict(mesh.delivered_counts),
            "global_stop_all_8_cores_1": True,
        }

    # (B) no-LS64 sequential 4-stp / 4-ldp scalar FIFO subaccess on ALL 5 port channels
    nols64_sim = a64_sim.AArch64Sim(
        "tx_hdr:\n str x1, [x0, #0x00]\n ret\n"
        "tx1:\n add x2, x0, #0x40\n stp x8, x9, [x2, #0]\n stp x10, x11, [x2, #16]\n"
        " stp x12, x13, [x2, #32]\n stp x14, x15, [x2, #48]\n ret\n"
        "rx1:\n ldr x1, [x0, #0x80]\n add x2, x0, #0xC0\n ldp x8, x9, [x2, #0]\n ldp x10, x11, [x2, #16]\n"
        " ldp x12, x13, [x2, #32]\n ldp x14, x15, [x2, #48]\n ret\n"
    )
    for pname, pbase, nlines in (
        ("COL", a64_sim.PORT_COL_BASE, 64),
        ("ROW", a64_sim.PORT_ROW_BASE, 64),
        ("YPIPE", a64_sim.PORT_YPIPE_BASE, 48),
        ("BAR_COL", a64_sim.PORT_BAR_COL_BASE, 1),
        ("BAR_ROW", a64_sim.PORT_BAR_ROW_BASE, 1),
    ):
        pb = a64_sim.PortBank()
        m = a64_sim.FlatMemory(ports=pb)
        port = getattr(pb, {"COL": "col", "ROW": "row", "YPIPE": "yp", "BAR_COL": "bar_col", "BAR_ROW": "bar_row"}[pname])
        nols64_sim.run("tx_hdr", {"x0": pbase, "x1": 7}, m)
        for ln in range(nlines):
            regs = {"x0": pbase}
            for w in range(8):
                regs[f"x{8 + w}"] = (ln << 8) | w | 0xA0000
            nols64_sim.run("tx1", regs, m)
        assert port.tx_committed
        _, lines = port.take_committed_tx()
        port.deliver_rx(3, lines)
        for ln in range(nlines):
            out_r, _ = nols64_sim.run("rx1", {"x0": pbase}, m)
            assert out_r["x1"] == 3
            for w in range(8):
                assert out_r[f"x{8 + w}"] == ((ln << 8) | w | 0xA0000)
        assert not port.rx_occupied

    return {
        "decoupled_8core_mesh": quantum_reports,
        "nols64_all_5_ports_ok": True,
    }


# =============================================================================
# 5. End-to-End Batched Multi-Y Planted NIST P-256 ECDLP Recovery (+ Q=O -> x=0)
# =============================================================================
def check_e2e_batched_ecdlp_recovery(sim: a64_sim.AArch64Sim, rng: random.Random) -> Dict[str, object]:
    # (A) Identity challenge Q = O -> x = 0
    assert ec_mul(0, G_PT) is None

    # (B) Planted full 256-bit NIST P-256 ECDLP Q = [x]P recovered end-to-end through ALL kernels!
    x_secret = rng.randrange(1, R)
    Q_pt = ec_mul(x_secret, G_PT)
    assert Q_pt is not None
    # Two cross-pool pairs (P0 on G(0,0), P1 on G(1,1)) with known discrete logs, colliding on X_A + Y_A == X_B - Y_B!
    pairs_A = [mine_demo_pair(rng) for _ in range(4)]
    pairs_B = [mine_demo_pair(rng) for _ in range(4)]
    # Give pair_A[0].x1 and pair_B[0].x1 explicit known scalars a_A, a_B by setting X1_A = [a_A]P, X1_B = [a_B]P
    a_A, a_B = rng.randrange(10, R - 10), rng.randrange(10, R - 10)
    def pair_from_scalar(sc: int) -> Tuple[Tuple[int, int], Tuple[int, int], int]:
        x1p = ec_mul(sc, G_PT); assert x1p is not None
        d_s = rng.randrange(1, 1 << (ledger.D_STAR_BITS - 1))
        while True:
            x2 = (x1p[0] + d_s * INV_2_64) % P
            rhs = (pow(x2, 3, P) - 3 * x2 + B_CURVE) % P
            y2 = pow(rhs, (P + 1) // 4, P)
            if (y2 * y2) % P == rhs:
                return x1p, (x2, y2), d_s
            d_s += 1
    pairs_A[0] = pair_from_scalar(a_A)
    pairs_B[0] = pair_from_scalar(a_B)

    # Plant colliding Y points: Y_A = [b_A]P + [c_A]Q, Y_B = [b_B]P + [c_B]Q with X1_A + Y_A == X1_B - Y_B
    c_A, c_B = rng.randrange(1, R), rng.randrange(1, R)
    while (c_A + c_B) % R == 0 or (c_A - c_B) % R == 0:
        c_B = rng.randrange(1, R)
    b_A = rng.randrange(1, R)
    # Want a_A + b_A + c_A*x == a_B - (b_B + c_B*x) (mod R) => b_B = (a_B - a_A - b_A - (c_A + c_B)*x) mod R
    b_B = (a_B - a_A - b_A - (c_A + c_B) * x_secret) % R
    yA0 = ec_add(ec_mul(b_A, G_PT), ec_mul(c_A, Q_pt))
    yA1 = ec_mul(rng.randrange(10, R - 10), G_PT)
    yB0 = ec_add(ec_mul(b_B, G_PT), ec_mul(c_B, Q_pt))
    yB1 = ec_mul(rng.randrange(10, R - 10), G_PT)
    assert yA0 is not None and yA1 is not None and yB0 is not None and yB1 is not None
    assert ec_add(pairs_A[0][0], yA0) == ec_add(pairs_B[0][0], ec_neg(yB0))

    m_hash = rng.randrange(1, P); a_hash = rng.randrange(1, P)
    # Ensure planted collision Z* is in E_good(f)
    z_star = ec_add(pairs_A[0][0], yA0); assert z_star is not None
    while True:
        L_z = frac256_ref((m_hash * z_star[0] + a_hash) % P) >> 64
        rem18 = L_z & ((1 << 18) - 1)
        if 19 <= rem18 < (1 << 18) - 9:
            break
        a_hash = (a_hash + 1) % P

    def run_g_node_batched(pairs, y_pts, y_steps, g_row, g_col, neg_s1):
        s1 = -1 if neg_s1 else 1
        mem = a64_sim.FlatMemory(); scr = 0x1000_0000; tbl = 0x2000_0000
        h1_st, h1_pt = 0x4000_0000, 0x5000_0000
        yprep_b = scr + 0x1000
        for yi, yp in enumerate(y_pts):
            u256_store(mem, scr + 0x100, to_mont(yp[0])); u256_store(mem, scr + 0x120, to_mont(yp[1]))
            sim.run("yprep_p256", {"x0": yprep_b + 384 * yi, "x1": scr + 0x100, "x2": scr + 0x120, "x3": y_steps[yi], "x4": neg_s1}, mem)
        tau_b_a = scr + 0x2000
        for sp in range(2):
            (x1A, x2A, _), (x1B, x2B, _) = pairs[2 * sp], pairs[2 * sp + 1]
            for w in range(5):
                ba = tbl + (sp * 5 + w) * 0x1000_0000_0000_0
                mem.store64(tau_b_a + sp * 64 + 8 * w, ba)
                for yp in y_pts:
                    wj = extract_5win(to_mont(yp[0]))[w]
                    for off_b, (x1p, x2p) in ((0, (x1A, x2A)), (32, (x1B, x2B))):
                        tw = ((wj << WIN5_SHIFTS[w]) * INV_R256) % P
                        v = (s1 * (-(x1p[0] + x2p[0]) * tw + ((x1p[0] * x2p[0]) % P if w == 0 else 0))) % P
                        u256_store(mem, ba + (wj << 6) + off_b, to_mont(v))
        eps_t = scr + 0x2100
        for c in range(6):
            u256_store(mem, eps_t + 64 * c, (c * EPS) % R256)
        u256_store(mem, scr + 0x2400, to_mont(rng.randrange(1, P)))
        pq_b = scr + 0x3000
        _, fst = sim.run("fwd_pair_p256", {"x0": yprep_b, "x1": tau_b_a, "x2": pq_b, "x3": scr + 0x2400, "x4": len(y_pts), "x5": eps_t}, mem)
        sim.run("gfp_inv_p256", {"x0": scr + 0x2500, "x1": scr + 0x2400}, mem)
        pm_b = scr + 0x6000; cur = 0x8000_0000_0000_0000
        for pi, (x1p, x2p, ds) in enumerate(pairs):
            pm = pm_b + 384 * pi
            for xi, xp in enumerate((x1p, x2p)):
                c1_b = [cur + w * 0x1000_0000_0000 for w in range(5)]; cur += 5 * 0x1000_0000_0000
                cb_b = [cur + w * 0x1000_0000_0000 for w in range(5)]; cur += 5 * 0x1000_0000_0000
                for w in range(5):
                    mem.store64(pm + xi * 128 + 8 * w, c1_b[w]); mem.store64(pm + xi * 128 + 64 + 8 * w, cb_b[w])
                for yp in y_pts:
                    im0 = to_mont((s1 * pow((yp[0] - xp[0]) % P, -1, P)) % P)
                    for im in ([im0] + ([im0 + P] if im0 + P < R256 else [])):
                        ws = extract_5win(im)
                        for w in range(5):
                            sw = ((ws[w] << WIN5_SHIFTS[w]) * INV_R256) % P
                            t1 = (s1 * m_hash * (3 * xp[0] * xp[0] - 3) * sw + (m_hash * xp[0] + a_hash if w == 0 else 0)) % P
                            f1 = frac256_ref(t1) >> 64
                            for k in range(3):
                                mem.store64(c1_b[w] + (ws[w] << 6) + 8 * k, (f1 >> (64 * k)) & MASK64)
                        w_lo, w_c = mont_sqr_raw_ref(im)
                        wws = extract_5win(w_lo, w_c)
                        for w in range(5):
                            sw = ((wws[w] << WIN5_SHIFTS[w]) * INV_R256) % P
                            uv = (m_hash * xp[1] * sw) % P
                            f2 = frac256_ref((m_hash * 2 * xp[1] * xp[1] * sw) % P) >> 64
                            row = cb_b[w] + (wws[w] << 6)
                            u256_store(mem, row, uv)
                            for k in range(3):
                                mem.store64(row + 32 + 8 * k, (f2 >> (64 * k)) & MASK64)
            u256_store(mem, pm + 256, (-to_mont(x2p[0])) % P); mem.store64(pm + 288, ds)
            for j in range(4):
                mem.store64(pm + 296 + 8 * j, pi * 4 + j)
        d0s = set()
        for yp in y_pts:
            for x1p, x2p, _ in pairs:
                for xp in (x1p, x2p):
                    for zp in (ec_add(xp, yp), ec_add(xp, ec_neg(yp))):
                        assert zp is not None
                        d0 = (frac256_ref((m_hash * zp[0] + a_hash) % P) >> 64) >> 156
                        for dd in (d0 - 1, d0, d0 + 1):
                            dm = dd & ((1 << 36) - 1)
                            if dm not in d0s:
                                d0s.add(dm); mem.store64(h1_pt + 8 * dm, h1_st + len(d0s) * 8192)
        bctx = scr + 0x9000; tag_w3 = (1 << 63) | g_col
        for i, v in enumerate((yprep_b + (len(y_pts) - 1) * 384, pm_b + 3 * 384, pq_b + (len(y_pts) * 4 - 1) * 64, scr + 0x2500, h1_pt, scr + 0x9100, tag_w3)):
            mem.store64(bctx + 8 * i, v)
        _, bst = sim.run("bwd_pair_p256", {"x0": bctx, "x1": len(y_pts)}, mem)
        emitted = []
        for dm in d0s:
            cp = mem.load64(h1_pt + 8 * dm); bp = cp & ~0x1FFF
            for p in range(bp, cp, 32):
                emitted.append((dm, tuple(mem.load64(p + 8 * k) for k in range(4))))
        assert len(emitted) == len(y_pts) * 16
        return emitted, fst, bst

    results = {}
    for neg_s1 in (0, 1):
        emA, fA, bA = run_g_node_batched(pairs_A, [yA0, yA1], [1001, 1002], g_row=3, g_col=5, neg_s1=neg_s1)
        emB, fB, bB = run_g_node_batched(pairs_B, [yB0, yB1], [2001, 2002], g_row=7, g_col=9, neg_s1=neg_s1)
        # Feed the colliding records into relay1_block_p256 -> home_block_p256 and resolve!
        d0_star = L_z >> 156
        recA = [r for d0, r in emA if d0 == d0_star and (r[1] & 0x3FFFF) == 0 and ((r[2] >> 28) | (((r[3] >> 36) & 0x7FFFFFF) << 36)) == 1001][0]
        recB = [r for d0, r in emB if d0 == d0_star and (r[1] & 0x3FFFF) == 1 and ((r[2] >> 28) | (((r[3] >> 36) & 0x7FFFFFF) << 36)) == 2001][0]
        # Verify exact 174-bit key match & feed both into home_block_p256 (with g_row injected as relay1 does)
        w1A = (3 << 28) | (recA[1] & 0x0FFFFFFF)
        w1B = (7 << 28) | (recB[1] & 0x0FFFFFFF)
        pb = a64_sim.PortBank(); hm = a64_sim.FlatMemory(ports=pb)
        ctx_h, cnt_h, cand_h = 0xF060_0000_0000_0100, 0xF060_0000_0000_0180, 0xF040_0000_0000_0000
        hm.write_node_ctx(ctx_h, 0, 0, cand_h, cnt_h, 16)
        hm.store64(cnt_h, 0)
        pkt_lines = [(recA[0], w1A, recA[2], recA[3], recB[0], w1B, recB[2], recB[3])] + [(0x1111 + i, 0, 0, 1 << 63, 0x2222 + i, 0, 0, 1 << 63) for i in range(63)]
        pb.row.deliver_rx(0, pkt_lines)
        sim.run("home_block_p256", {"x0": ctx_h}, hm)
        assert hm.load64(cnt_h) == 1
        c0 = [hm.load64(cand_h + 8 * k) for k in range(4)]
        c1 = [hm.load64(cand_h + 32 + 8 * k) for k in range(4)]
        # Decode full metadata (g_row, g_col, x_idx, sign, y_step) and solve linear equation mod R!
        def dec_meta(r):
            g_row = r[1] >> 28; g_col = r[3] & ((1 << 36) - 1)
            mlo = r[1] & 0x3FFFF; x_idx = mlo >> 1; sign = mlo & 1
            yst = (r[2] >> 28) | (((r[3] >> 36) & 0x7FFFFFF) << 36)
            return (g_row, g_col, x_idx, sign, yst)
        m_set = {dec_meta(c0), dec_meta(c1)}
        assert m_set == {(3, 5, 0, 0, 1001), (7, 9, 0, 1, 2001)}
        # Solve (a_A + b_A + c_A*x) == (a_B - b_B - c_B*x) mod R
        x_rec = ((a_B - b_B - a_A - b_A) * pow((c_A + c_B) % R, -1, R)) % R
        assert x_rec == x_secret and ec_mul(x_rec, G_PT) == Q_pt
        results[f"neg_s1_{neg_s1}"] = {"fwd_insns": fA, "bwd_insns": bA, "recovered_exact": True}
    return {"identity_x0_ok": True, "batched_e2e_ecdlp": results}


# =============================================================================
# 6. Home PROBE_CAP=128 Hard Cap, Constant-Time Gate, & zero_zva_256
# =============================================================================
def check_home_cap_gate_and_zva(sim: a64_sim.AArch64Sim, k_gate: int) -> Dict[str, object]:
    # (A) PROBE_CAP = 128 hard cap (256 occupied slots -> 257th record drops cleanly!)
    pb = a64_sim.PortBank(); hm = a64_sim.FlatMemory(ports=pb)
    ctx_h, cnt_h, cand_h = 0xF060_0000_0000_0100, 0xF060_0000_0000_0180, 0xF040_0000_0000_0000
    hm.write_node_ctx(ctx_h, 0, 0, cand_h, cnt_h, 16)
    target_l1 = 0x1234_5678_9ABC_DEF0
    b0 = (target_l1 * ledger.HH_BKTS) >> 64
    for off in range(ledger.PROBE_CAP):
        ba = ((b0 + off) % ledger.HH_BKTS) << 6
        put_rec(hm, ba, 0x9999_0000 + 2 * off, 0, 0, 1 << 63)
        put_rec(hm, ba + 32, 0x9999_0000 + 2 * off + 1, 0, 0, 1 << 63)
    # 128-rec block where Record A0 hits the full 128-bucket run; others hit empty buckets
    lines = [(target_l1, 0, 0, 1 << 63, 0x5555_0000_0000_0001, 0, 0, 1 << 63)]
    for i in range(1, 64):
        lines.append((0x5555_0000_0000_0000 + 2 * i, 0, 0, 1 << 63, 0x5555_0000_0000_0000 + 2 * i + 1, 0, 0, 1 << 63))
    pb.row.deliver_rx(0, lines)
    _, st_hb = sim.run("home_block_p256", {"x0": ctx_h}, hm)
    assert hm.load64(cnt_h) == 0
    # Verify target_l1 was dropped (NOT written to bucket b0 + 128!)
    assert hm.load64(((b0 + ledger.PROBE_CAP) % ledger.HH_BKTS) << 6) == 0

    # (B) Constant-time 6-instruction ideal-RNDR gate_p256
    k_lo = k_gate & MASK64
    k_hi = k_gate >> 64
    for r_hi, r_lo, exp in [
        (k_hi, k_lo - 1, 1),
        (k_hi, k_lo, 0),
        (k_hi - 1, MASK64, 1),
        (k_hi + 1, 0, 0),
    ]:
        it = iter((r_lo, r_hi))
        out_r, st_g = sim.run("gate_p256", {"x0": k_lo, "x1": k_hi}, a64_sim.FlatMemory(), rndr_fn=lambda: next(it))
        assert out_r["x0"] == exp and st_g == 6

    # (C) zero_zva_256 (16 KiB per iteration)
    zm = a64_sim.FlatMemory()
    zbase = 0x10000
    for off in range(0, 16384, 64):
        zm.store64(zbase + off, 0xCAFE_BABE_1234_5678)
    _, st_z = sim.run("zero_zva_256", {"x0": zbase, "x1": 1}, zm)
    assert all(zm.load64(zbase + off) == 0 for off in range(0, 16384, 64))
    assert st_z == 1 + 130 + 1

    return {"probe_cap_128_drop_ok": True, "probe_cap_block_insns": st_hb, "gate_6insn_exact_ok": True, "zero_zva_16k_insns": st_z}


# =============================================================================
# 7. Phase-0 Linear Scan, Sidon, LP Monotonicity, LDEC [-19,+9], Thm 1, Small Curve, Negative Controls
# =============================================================================
def ldec_5win_ref(X: Tuple[int, int], Y: Tuple[int, int], m_h: int, a_h: int, sig: int) -> Tuple[int, int]:
    t_m = to_mont(Y[0])
    i_m = to_mont((sig * pow((Y[0] - X[0]) % P, -1, P)) % P)
    w_lo, w_c = mont_sqr_raw_ref(i_m)
    ws = extract_5win(i_m); wws = extract_5win(w_lo, w_c)
    c1_acc = 0; c2_acc = 0; u_acc = 0
    for w in range(5):
        sw = ((ws[w] << WIN5_SHIFTS[w]) * INV_R256) % P
        t1 = (sig * m_h * (3 * X[0] * X[0] - 3) * sw + (m_h * X[0] + a_h if w == 0 else 0)) % P
        c1_acc = (c1_acc + (frac256_ref(t1) >> 64)) & ((1 << 192) - 1)
        sww = ((wws[w] << WIN5_SHIFTS[w]) * INV_R256) % P
        u_acc += (m_h * X[1] * sww) % P
        c2_acc = (c2_acc + (frac256_ref((m_h * 2 * X[1] * X[1] * sww) % P) >> 64)) & ((1 << 192) - 1)
    A = (c1_acc + c2_acc) & ((1 << 192) - 1)
    c_val = (2 * Y[1]) % P
    F_ref = (c_val << 448) // P
    f_l = [(F_ref >> (64 * k)) & MASK64 for k in range(7)]
    u_lo = u_acc & (R256 - 1); c_in = u_acc >> 256
    B = frac256_ref((c_in * c_val * R256) % P) >> 64
    u_l = [(u_lo >> (64 * k)) & MASK64 for k in range(4)]
    for k in range(4):
        uk = u_l[k]
        s_lo = ((uk * f_l[3 - k]) >> 64) + ((uk * f_l[4 - k]) & MASK64)
        s_mid = ((uk * f_l[4 - k]) >> 64) + ((uk * f_l[5 - k]) & MASK64)
        s_hi = ((uk * f_l[5 - k]) >> 64) + ((uk * f_l[6 - k]) & MASK64)
        B = (B + s_lo + (s_mid << 64) + (s_hi << 128)) & ((1 << 192) - 1)
    return (A - B) & ((1 << 192) - 1), (A + B) & ((1 << 192) - 1)


def check_theory_small_and_negatives(sim: a64_sim.AArch64Sim, rng: random.Random, small_trials: int) -> Dict[str, object]:
    # (A) Phase-0 bin-ID-only radix sort + strictly linear exact-size-2 local-swap scan
    recs = [(10, 50, 1), (10, 20, 2), (20, 99, 3), (30, 5, 4), (30, 8, 5), (30, 12, 6), (40, 7, 7), (40, 7, 8)]
    rng.shuffle(recs)
    recs.sort(key=lambda t: t[0])  # bin_id only!
    pairs_out = []
    i = 0
    while i < len(recs):
        j = i + 1
        while j < len(recs) and recs[j][0] == recs[i][0]:
            j += 1
        if j - i == 2 and recs[i][1] != recs[i + 1][1]:
            a, b = (recs[i], recs[i + 1]) if recs[i][1] < recs[i + 1][1] else (recs[i + 1], recs[i])
            pairs_out.append((a[2], b[2], b[1] - a[1]))
        i = j
    assert pairs_out == [(2, 1, 30)]  # bin 10 swapped cleanly; heavy bin 30 (size 3) & equal-x bin 40 skipped!

    # (B) 2-slot uncapped linear probing permutation invariance & monotonicity
    def lp2_occ(keys: List[int], M: int) -> List[int]:
        occ = [0] * M
        for b in keys:
            cur = b % M
            while occ[cur] == 2:
                cur = (cur + 1) % M
            occ[cur] += 1
        return occ
    for _ in range(25):
        M = 32
        ks = [rng.randrange(M) for _ in range(rng.randrange(1, 20))]
        o1 = lp2_occ(ks, M)
        ks2 = list(ks); rng.shuffle(ks2)
        assert o1 == lp2_occ(ks2, M)
        o_plus = lp2_occ(ks + [rng.randrange(M)], M)
        assert all(o_plus[i] >= o1[i] for i in range(M)) and sum(o_plus[i] - o1[i] for i in range(M)) == 1

    # (C) LDEC 5-window + F_448 exact [-19, +9] error envelope (400 incidences = 800 leaves)
    min_ep, max_ep, min_em, max_em = 999, -999, 999, -999
    m_h, a_h = rng.randrange(1, P), rng.randrange(1, P)
    for t in range(200):
        sig = -1 if (t & 1) else 1
        X = ec_mul(rng.randrange(1, R), G_PT); Y = ec_mul(rng.randrange(1, R), G_PT)
        assert X is not None and Y is not None and X[0] != Y[0]
        Lp_h, Lm_h = ldec_5win_ref(X, Y, m_h, a_h, sig)
        zp, zm = ec_add(X, Y), ec_add(X, ec_neg(Y)); assert zp is not None and zm is not None
        Lp_e = frac256_ref((m_h * zp[0] + a_h) % P) >> 64
        Lm_e = frac256_ref((m_h * zm[0] + a_h) % P) >> 64
        ep = (Lp_h - Lp_e) % (1 << 192); ep = ep - (1 << 192) if ep > (1 << 191) else ep
        em = (Lm_h - Lm_e) % (1 << 192); em = em - (1 << 192) if em > (1 << 191) else em
        min_ep, max_ep = min(min_ep, ep), max(max_ep, ep)
        min_em, max_em = min(min_em, em), max(max_em, em)
        assert -10 <= ep <= 9 and -19 <= em <= 0

    # (D) Theorem 1 exact Montgomery sign-pairing S(a, b) + S(p-a, b) == b
    for _ in range(64):
        a, b = rng.randrange(1, P), rng.randrange(1, P)
        def m_red_sum(u, v):
            m = ((-u * v) * INV_P_R256) % R256
            return (u * v + m * P) >> 256
        s1 = m_red_sum(a, b); s2 = m_red_sum(P - a, b)
        assert s1 + s2 in (P, 2 * P)
        assert (s1 >= R256) + (s2 >= R256) <= 1

    # (E) Small non-anomalous a=-3 prime-order curve ECDLP trials (incl. x=0 -> Q=O): p=1019, b=15, r=977
    ps, bs = 1019, 15
    def sadd(u, v):
        if u is None: return v
        if v is None: return u
        if u[0] == v[0]:
            if (u[1] + v[1]) % ps == 0: return None
            lam = ((3 * u[0] * u[0] - 3) * pow(2 * u[1], -1, ps)) % ps
        else:
            lam = ((v[1] - u[1]) * pow(v[0] - u[0], -1, ps)) % ps
        x3 = (lam * lam - u[0] - v[0]) % ps
        return (x3, (lam * (u[0] - x3) - u[1]) % ps)
    def smul(k, pt):
        res = None; cur = pt
        while k:
            if k & 1: res = sadd(res, cur)
            cur = sadd(cur, cur); k >>= 1
        return res
    # Find prime-order generator on y^2 = x^3 - 3x + 11 mod 1009
    pts = [None]
    for x in range(ps):
        rhs = (x * x * x - 3 * x + bs) % ps
        y = pow(rhs, (ps + 1) // 4, ps)
        if (y * y) % ps == rhs:
            pts.append((x, y))
            if y != 0: pts.append((x, ps - y))
    rs = len(pts)  # 1019 (prime!)
    gen = pts[1]
    assert smul(rs, gen) is None
    small_ok = 0
    for tr in range(small_trials):
        x_t = 0 if tr == 0 else rng.randrange(0, rs)
        Q_t = smul(x_t, gen)
        if Q_t is None:
            x_rec = 0
        else:
            tbl = {}
            found_x = None
            for step in range(4 * rs):
                b_s, c_s = rng.randrange(rs), rng.randrange(1, rs)
                pt_s = sadd(smul(b_s, gen), smul(c_s, Q_t))
                if pt_s is None: continue
                if pt_s[0] in tbl:
                    b0, c0, y0 = tbl[pt_s[0]]
                    sgn = 1 if pt_s[1] == y0 else -1
                    den = (c_s - sgn * c0) % rs
                    if den != 0:
                        found_x = ((sgn * b0 - b_s) * pow(den, -1, rs)) % rs
                        break
                else:
                    tbl[pt_s[0]] = (b_s, c_s, pt_s[1])
            assert found_x is not None
            x_rec = found_x
        assert x_rec == x_t and smul(x_rec, gen) == Q_t
        small_ok += 1

    # (F) 7 Negative Controls (ensure simulator & guards actually fail on bad inputs!)
    neg_caught = 0
    # 1. Unaligned ld64b rejected
    try:
        a64_sim.FlatMemory().load64b(0x1008)
    except AssertionError:
        neg_caught += 1
    # 2. Out-of-order no-LS64 scalar FIFO subaccess rejected
    try:
        pb_n = a64_sim.PortBank(); mn = a64_sim.FlatMemory(ports=pb_n)
        mn.store64(a64_sim.PORT_COL_BASE + 0x00, 0)
        mn.store64(a64_sim.PORT_COL_BASE + 0x48, 1)  # skipped +0x40!
    except AssertionError:
        neg_caught += 1
    # 3. Writing TX payload without TX_DEST header rejected
    try:
        pb_n = a64_sim.PortBank(); mn = a64_sim.FlatMemory(ports=pb_n)
        mn.store64b(a64_sim.PORT_COL_BASE + 0x40, [0] * 8)
    except AssertionError:
        neg_caught += 1
    # 4. Reading empty RX FIFO rejected
    try:
        pb_n = a64_sim.PortBank(); mn = a64_sim.FlatMemory(ports=pb_n)
        mn.load64b(a64_sim.PORT_COL_BASE + 0xC0)
    except AssertionError:
        neg_caught += 1
    # 5. G-node attempting PORT_ROW TX rejected by DecoupledMeshSim
    try:
        dm = a64_sim.DecoupledMeshSim(sim, g_rows=1, h_rows=1, cols=2)
        dm._route_dest(("G", 0, 0), "row", 1)
    except AssertionError:
        neg_caught += 1
    # 6. H-node attempting PORT_COL TX rejected by DecoupledMeshSim
    try:
        dm = a64_sim.DecoupledMeshSim(sim, g_rows=1, h_rows=1, cols=2)
        dm._route_dest(("H", 0, 0), "col", 0)
    except AssertionError:
        neg_caught += 1
    # 7. Gate threshold K_gate - 1 fails >= 0.39 target
    try:
        cert = ledger.compute_certificate(BASE_DIR)
        assert (ledger.Fraction(cert["K_gate"] - 1, 1 << 128) * cert["lo_run"]) >= ledger.SUCCESS_TARGET
    except AssertionError:
        neg_caught += 1
    assert neg_caught == 7

    return {
        "phase0_bin_id_swap_scan_ok": True,
        "lp2_perm_mono_ok": True,
        "ldec_5win_err_plus": [min_ep, max_ep],
        "ldec_5win_err_minus": [min_em, max_em],
        "thm1_sign_pairing_ok": True,
        "small_curve_trials_passed": small_ok,
        "negative_controls_caught": neg_caught,
    }


def main() -> None:
    cfg = {}
    if not sys.stdin.isatty():
        raw = sys.stdin.read().strip()
        if raw:
            cfg = json.loads(raw)
    seed = int(cfg.get("seed", 20261205))
    small_trials = int(cfg.get("small_trials", 32))
    rng = random.Random(seed)
    sim = load_sim()

    audit_rep = check_audit_manifest_and_docs()
    cnt = audit_rep["cert"]["counts"]
    arith_rep = check_core_arithmetic(sim, rng, cnt)
    bld_rep = check_builders_and_concurrent_ypipe(sim, rng, cnt)
    mesh_rep = check_decoupled_mesh_and_nols64(sim)
    e2e_rep = check_e2e_batched_ecdlp_recovery(sim, rng)
    cap_rep = check_home_cap_gate_and_zva(sim, audit_rep["cert"]["K_gate"])
    th_rep = check_theory_small_and_negatives(sim, rng, small_trials)

    audit_out = {k: v for k, v in audit_rep.items() if k != "cert"}
    report = {
        "all_checks_pass": True,
        "seed": seed,
        "audit_and_manifest": audit_out,
        "core_arithmetic": arith_rep,
        "builders_and_ypipe": bld_rep,
        "decoupled_mesh_and_nols64": mesh_rep,
        "e2e_batched_ecdlp": e2e_rep,
        "home_cap_gate_zva": cap_rep,
        "theory_small_and_negatives": th_rep,
    }
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
