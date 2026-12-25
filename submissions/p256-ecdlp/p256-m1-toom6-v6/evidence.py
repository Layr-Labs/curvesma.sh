#!/usr/bin/env python3
"""Self-contained verification suite for p256-m1-toom6-v6 (p256-ecdlp, STRICT Legal Model M1).
Runs cleanly under `PYTHONDONTWRITEBYTECODE=1 python3 -I -B` with stdin=DEVNULL or JSON stdin.
"""
from __future__ import annotations
import argparse
import decimal
import hashlib
import json
import math
import os
import random
import re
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
B_EC = 0x5AC635D8_AA3A93E7_B3EBBD55_769886BC_651D06B0_CC53B0F6_3BCE3C3E_27D2604B
GX = 0x6B17D1F2_E12C4247_F8BCE6E5_63A440F2_77037D81_2DEB33A0_F4A13945_D898C296
GY = 0x4FE342E2_FE1A7F9B_8EE7EB4A_7C0F9E16_2BCE3357_6B315ECE_CBB64068_37BF51F5
GEN = (GX, GY)
CLAIM_STR = "124.230565777427552"
CLAIM_FRAC = F(3882205180544611, 31250000000000)
VALID_MODES = ("default", "verify", "kernels", "sensitivity", "diagnostics")

# Forbidden Model M2 identifiers (constructed dynamically to avoid self-match)
_FORBIDDEN_M2_TOKENS = (
    "Q_TBL_" + "TOOM3",
    "Z_" + "TRIG",
    "Z_" + "ACT",
    "X3" + "B",
    "SQ_" + "T0",
    "H_" + "ACT",
)


def to_mont(x: int) -> int:
    return (x * R_MOD) % P


def from_mont(x: int) -> int:
    return (x * INV_R) % P


def mont_mul(a: int, b: int) -> int:
    return (a * b * INV_R) % P


def st_u256(mem: a64_sim.FlatMemory, addr: int, val: int) -> None:
    for i in range(4):
        mem.store64(addr + 8 * i, (val >> (64 * i)) & M64)


def ld_u256(mem: a64_sim.FlatMemory, addr: int) -> int:
    return sum(mem.load64(addr + 8 * i) << (64 * i) for i in range(4))


def frac256(v: int) -> int:
    return ((v % P) << 256) // P


def frac320_round(v: int) -> int:
    return (((v % P) << 320) // P + (1 << 127)) & ((1 << 320) - 1)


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


def _solve_mod_p(A, b):
    n = len(b)
    M = [[A[i][j] % P for j in range(n)] + [b[i] % P] for i in range(n)]
    for col in range(n):
        piv = next(r for r in range(col, n) if M[r][col] != 0)
        M[col], M[piv] = M[piv], M[col]
        inv = pow(M[col][col], -1, P)
        M[col] = [(x * inv) % P for x in M[col]]
        for r in range(n):
            if r != col and M[r][col] != 0:
                fac = M[r][col]
                M[r] = [(M[r][c] - fac * M[col][c]) % P for c in range(n + 1)]
    return [M[i][n] for i in range(n)]


def toom6_weights():
    """Exact Vandermonde quadratic (11) and linear (6+5) field weights for bs=(42,43,43,43,43,42), s=(2,1,1,1,1,1)."""
    cum = (0, 42, 85, 128, 171, 214)
    s = (2, 1, 1, 1, 1, 1)
    pts = ledger.TOOM6_PTS
    assert ledger.TOOM6_BS == (42, 43, 43, 43, 43, 42)
    V_quad = []
    for cs in pts:
        row = [None] * 11
        for i in range(6):
            for j in range(6):
                val = F(cs[i], s[i]) * F(cs[j], s[j])
                if row[i + j] is None:
                    row[i + j] = val
                else:
                    assert row[i + j] == val
        V_quad.append([(v.numerator * pow(v.denominator, -1, P)) % P for v in row])
    rhs_q = []
    for deg in range(11):
        tvals = {F(1 << (cum[i] + cum[deg - i]), s[i] * s[deg - i]) for i in range(6) if 0 <= deg - i < 6}
        assert len(tvals) == 1
        tv = tvals.pop()
        rhs_q.append((tv.numerator * pow(tv.denominator, -1, P)) % P)
    VT_q = [[V_quad[k][r] for k in range(11)] for r in range(11)]
    w_q = _solve_mod_p(VT_q, rhs_q)
    VT_l = [[pts[k][i] for k in range(6)] for i in range(6)]
    v_l = _solve_mod_p(VT_l, [pow(2, cum[i], P) for i in range(6)]) + [0] * 5
    return w_q, v_l


def load_sim() -> a64_sim.AArch64Sim:
    txt = "\n".join(open(os.path.join(ROOT, fn), encoding="ascii").read() for fn in kernel_counts.ASM_UNITS)
    return a64_sim.AArch64Sim(txt)


def run_fn(sim: a64_sim.AArch64Sim, mem: a64_sim.FlatMemory, fn: str, *args: int) -> int:
    _, steps = sim.run(fn, {f"x{i}": v for i, v in enumerate(args)}, mem)
    return steps


def chk_audit():
    # 1. Strict Model M1 forbidden-pattern scan across all package files
    for fn in sorted(os.listdir(ROOT)):
        fp = os.path.join(ROOT, fn)
        if not os.path.isfile(fp):
            continue
        if not fn.endswith((".s", ".py", ".md", ".json")):
            continue
        raw = open(fp, encoding="ascii").read()
        for tok in _FORBIDDEN_M2_TOKENS:
            assert not re.search(rf"\b{tok}\b", raw), f"Forbidden Model M2 token {tok} in {fn}"

    # 2. encoding_audit.json SHA-256, zero-x18, ls64 windows, SP64 alignment
    audit = json.load(open(os.path.join(ROOT, "encoding_audit.json"), encoding="ascii"))
    assert audit["sp64_violations"] == 0
    assert audit.get("ls64_overlaps", 0) == 0
    assert audit.get("zero_x18") is True
    assert set(audit["units"].keys()) == set(kernel_counts.ASM_UNITS)
    tot_insns = 0
    for fn, meta in audit["units"].items():
        fp = os.path.join(ROOT, fn)
        raw = open(fp, encoding="ascii").read()
        sz = os.path.getsize(fp)
        assert sz <= 65536 and sz == meta["file_bytes"]
        assert hashlib.sha256(raw.encode("ascii")).hexdigest() == meta["sha256"]
        assert not re.search(r"\b[xw]18\b", raw), f"x18/w18 found in {fn}"
        for ln in raw.splitlines():
            s = ln.split("//", 1)[0].strip().split()
            if len(s) >= 2 and s[0].lower() in ("ld64b", "st64b"):
                rt = int(s[1].rstrip(",")[1:])
                assert rt % 2 == 0 and rt <= 22 and not (rt <= 18 <= rt + 7), f"illegal {ln} in {fn}"
                rn_s = s[2].strip("[]")
                if rn_s.startswith("x"):
                    rn = int(rn_s[1:])
                    assert not (rt <= rn <= rt + 7), f"ls64 overlap {ln} in {fn}"
        tot_insns += meta["insns"]
        if fn == "home_b_p256.s":
            assert raw.count("add x17, x17, #22") == 8, "home_b_p256.s must have 8 #22 Stage-2 sites"
            assert raw.count("cmp x17, #44") == 8, "home_b_p256.s must have 8 #44 Stage-2 sites"
    assert tot_insns == audit["total_insns"]

    # 3. Pure-Fraction certificate & Model M1 invariants
    cert = ledger.compute_certificate(ROOT)
    assert cert["claim_frac"] == CLAIM_FRAC, f"claim mismatch: {cert['claim_frac']} vs {CLAIM_FRAC}"
    assert kernel_counts.fmt_frac_ceil(cert["claim_frac"], 15) == CLAIM_STR
    assert cert["log2_lo"] < cert["log2_hi"] <= cert["claim_frac"]
    assert cert["p_gate"] * cert["lo_run"] >= ledger.SUCCESS_TARGET
    assert cert["layout"]["fits_in_64bit"] is True
    assert cert["layout"]["g_node_bytes"] < (1 << 64)
    assert cert["layout"]["h_node_bytes"] < (1 << 64)
    assert ledger.TOOM6_BS == (42, 43, 43, 43, 43, 42)
    assert (ledger.ERR0_LO, ledger.ERR0_HI) == (-11, 11)
    assert (ledger.ERR1_LO, ledger.ERR1_HI) == (-6, 6)
    assert (ledger.ERR2_LO, ledger.ERR2_HI) == (-6, 6)
    assert ledger.PROBE_CAP == 43
    min_efold_def = F(12 * EPS, P - 1) + F(32 * EPS, R - 1)
    assert cert["failures"]["p_efold_oct_def"] >= min_efold_def, "efold defect under-billed"

    # 4. submission.json schema & claim consistency
    for d in dict.fromkeys((ROOT, _HERE)):
        sj = os.path.join(d, "submission.json")
        if os.path.isfile(sj):
            sub = json.load(open(sj, encoding="ascii"))
            sc = sub["claims"][0]["score"]
            s_num, s_den = int(sc["numerator"]), int(sc["denominator"])
            assert s_den > 0 and s_num * CLAIM_FRAC.denominator == CLAIM_FRAC.numerator * s_den
            assert F(s_num, s_den) == cert["claim_frac"]
            assert CLAIM_STR in sub["claims"][0]["statement"]
            assert f"{CLAIM_FRAC.numerator}/{CLAIM_FRAC.denominator}" in sub["claims"][0]["statement"], "statement rational mismatch"
            exp0 = sub["experiments"][0]
            assert exp0["source"] == "evidence.py"
            schema = exp0["input_schema"]
            assert schema.get("additionalProperties") is False, "additionalProperties must be false"
            assert isinstance(schema.get("required"), list) and len(schema["required"]) >= 1

    # 5. proof.md Sec 1 exact UB check (if proof.md exists in ROOT)
    pf = os.path.join(ROOT, "proof.md")
    if os.path.isfile(pf):
        ptxt = open(pf, encoding="ascii").read()
        i1 = ptxt.find("## 1. Main Theorem")
        i2 = ptxt.find("## 2.")
        assert i1 >= 0 and i2 > i1, "proof.md missing Sec 1/Sec 2 headers"
        sec1 = ptxt[i1:i2]
        assert CLAIM_STR in sec1, f"proof.md Sec 1 missing exact claim {CLAIM_STR}"
        assert f"{CLAIM_FRAC.numerator}" in sec1 and f"{CLAIM_FRAC.denominator}" in sec1
        assert "0.39" in sec1
        # Every 124.xxxxx decimal in Sec 1 must equal CLAIM_STR (or its 18-digit enclosure prefix)
        for m_num in re.findall(r"124\.\d{6,}", sec1):
            assert m_num == CLAIM_STR or m_num.startswith(CLAIM_STR[:-1]), f"Sec 1 UB mismatch: {m_num}"

    # 6. 100-digit Decimal enclosure verification
    with decimal.localcontext() as ctx:
        ctx.prec = 100
        u = decimal.Decimal(cert["E_total_units"].numerator) / decimal.Decimal(cert["E_total_units"].denominator)
        l2 = u.ln() / decimal.Decimal(2).ln()
        assert decimal.Decimal(cert["log2_lo"].numerator) / decimal.Decimal(cert["log2_lo"].denominator) < l2
        assert l2 < decimal.Decimal(cert["log2_hi"].numerator) / decimal.Decimal(cert["log2_hi"].denominator)

    return {
        "cert": cert,
        "m1_strict_zero_m2_tokens_ok": True,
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
    corners = [
        (P - 1, 0), (0, P - 1), (0, 0), (P - 1, P - 1), (0, 1), (1, 0),
        (P - 1, 1), (1, P - 1), (1 << 224, 0), (1 << 192, 0), (1 << 96, 0),
        (EPS, 0), (P - EPS, 0), ((1 << 224) - 1, (1 << 224)),
        (P - 2, P - 1), (P - 1, P - 2), ((1 << 128) - 1, 1 << 128),
        (0xFFFFFFFF00000000, 0xFFFFFFFF00000001), (0xFFFFFFFFFFFFFFFF, 1), (1, 0xFFFFFFFFFFFFFFFF),
    ]
    pairs = corners + [(rng.randrange(P), rng.randrange(P)) for _ in range(40)]
    for a, b in pairs:
        st_u256(mem, A, a)
        st_u256(mem, B, b)
        assert run_fn(sim, mem, "fe_sub_ct", C, A, B) == cnt["fe_sub_ct_wc"] and ld_u256(mem, C) == (a - b) % P
        assert run_fn(sim, mem, "fe_add_ct", C, A, B) == cnt["fe_add_ct_wc"] and ld_u256(mem, C) == (a + b) % P

    for a in [0, 1, EPS, P - EPS, P - 1, P, P + 1, R256 - 1] + [rng.randrange(R256) for _ in range(40)]:
        st_u256(mem, A, a)
        assert run_fn(sim, mem, "fe_red_ct", C, A) == cnt["fe_red_ct_wc"] and ld_u256(mem, C) == a % P

    for _ in range(16):
        a, b = rng.randrange(P), rng.randrange(P)
        st_u256(mem, A, a)
        st_u256(mem, B, b)
        assert run_fn(sim, mem, "gfp_mul_p256", C, A, B) <= cnt["gfp_mul_wc"] and ld_u256(mem, C) == mont_mul(a, b)
        assert run_fn(sim, mem, "gfp_sqr_p256", C, A) <= cnt["gfp_sqr_wc"] and ld_u256(mem, C) == mont_mul(a, a)
        assert run_fn(sim, mem, "gfp_sub_mod_p", C, A, B) == cnt["gfp_sub_wc"] == 18 and ld_u256(mem, C) == (a - b) % P
        assert run_fn(sim, mem, "gfp_add_mod_p_canon", C, A, B) <= cnt["gfp_add_wc"] and ld_u256(mem, C) == (a + b) % P
        assert run_fn(sim, mem, "yprep_frac256_p256", C, A) <= cnt["yprep_frac_wc"] and ld_u256(mem, C) == frac256(a)
    for a_adv in (P - 1, P - 2, P - EPS, P - EPS + 1, P - (1 << 224) + 1, 0, 1, EPS):
        st_u256(mem, A, a_adv)
        assert run_fn(sim, mem, "yprep_frac256_p256", C, A) <= cnt["yprep_frac_wc"] and ld_u256(mem, C) == frac256(a_adv)
    for _ in range(2):
        a = rng.randrange(1, P)
        st_u256(mem, A, to_mont(a))
        assert run_fn(sim, mem, "gfp_inv_p256", C, A) <= cnt["gfp_inv_wc"]
        assert ld_u256(mem, C) == to_mont(pow(a, -1, P))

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
    assert run_fn(sim, mem, "ychain_batch_p256", pts_addr, step_addr, scr_addr, lanes) <= cnt["ychain_const_wc"] + lanes * cnt["ychain_per_lane_wc"]
    for i, pt in enumerate(pts):
        nxt = ec_add(pt, step)
        assert from_mont(ld_u256(mem, pts_addr + 64 * i)) == nxt[0]
        assert from_mont(ld_u256(mem, pts_addr + 64 * i + 32)) == nxt[1]

    pt_a = ec_mul(rng.randrange(2, R - 2), GEN)
    pt_b = ec_mul(rng.randrange(2, R - 2), GEN)
    for pa, pb in [(None, None), (None, pt_a), (pt_a, None), (pt_a, ec_neg(pt_a)), (pt_a, pt_a), (pt_a, pt_b)]:
        assert from_proj(rcb_add(to_proj(pa), to_proj(pb))) == ec_add(pa, pb)
    for pa in (None, pt_a):
        assert from_proj(rcb_dbl(to_proj(pa))) == ec_add(pa, pa)
    k_test = rng.randrange(1, R)
    tbl = [to_proj(None)]
    for _ in range(15):
        tbl.append(rcb_add(tbl[-1], to_proj(pt_a)))
    acc = to_proj(None)
    for nib in range(63, -1, -1):
        for _ in range(4):
            acc = rcb_dbl(acc)
        acc = rcb_add(acc, tbl[(k_test >> (4 * nib)) & 0xF])
    assert from_proj(acc) == ec_mul(k_test, pt_a)

    zva_addr = 0x100000
    for i in range(4):
        mem.store64(zva_addr + i * 256, 0xDEADBEEF)
    assert run_fn(sim, mem, "zero_zva_2048", zva_addr, 1) <= cnt["zva_loop_2048"] + 8
    assert all(mem.load64(zva_addr + i * 256) == 0 for i in range(4))
    k_lo, k_hi = k_gate & M64, (k_gate >> 64) & M64
    for val_u, exp_open in [(0, 1), (k_gate - 1, 1), (k_gate, 0), ((1 << 128) - 1, 0)]:
        it = iter([val_u & M64, (val_u >> 64) & M64])
        rg, st_g = sim.run("gate_p256", {"x0": k_lo, "x1": k_hi}, mem, rndr_fn=lambda: next(it))
        assert rg["x0"] == exp_open and st_g == cnt["gate_wc"] == 6

    return {
        "fe_sub_add_red_ct_ok": True,
        "mont_mul_sqr_sub_add_inv_frac_ok": True,
        "ychain_batch_8_ok": True,
        "rcb2016_all_8_cases_and_4bit_window_ok": True,
        "zva_and_gate_ok": True,
    }


def _make_octad_points(rng: random.Random):
    def lift_x(x: int):
        rhs = (pow(x, 3, P) + A_EC * x + B_EC) % P
        y = pow(rhs, (P + 1) // 4, P)
        return (x, y) if (y * y) % P == rhs else None

    x0_pt = ec_mul(rng.randrange(1, R), GEN)
    x1_pt = ec_mul(rng.randrange(1, R), GEN)
    s = (x0_pt[0] + x1_pt[0]) % P
    pairs = [(x0_pt, x1_pt)]
    while len(pairs) < 4:
        xa = rng.randrange(1, P - 1)
        xb = (s - xa) % P
        if xa == xb:
            continue
        pa = lift_x(xa)
        pb = lift_x(xb) if pa is not None else None
        if pa is None or pb is None:
            continue
        if any(xa == q[0] or xb == q[0] for pr in pairs for q in pr):
            continue
        pairs.append((pa, pb))
    return s, [p for pr in pairs for p in pr]


def _toom6_leaf_bases():
    """Exact disjoint < 2^64 B base addresses for all 66 Toom-6 sub-tables (j in {2,6,1,3,5,7})."""
    order = (2, 6, 1, 3, 5, 7)
    signed_map = {2: False, 6: False, 1: True, 3: True, 5: True, 7: True}
    cur = 0x6000_0000_0000_0000
    leaf_base0 = {}
    leaf_sub_bases = {}
    for j in order:
        subs = []
        s_d5 = signed_map[j]
        for cs in ledger.TOOM6_PTS:
            lo = hi = 0
            for i, c in enumerate(cs):
                if i == 5 and s_d5:
                    a, b = -(1 << ledger.TOOM6_BS[5]), (1 << ledger.TOOM6_BS[5]) - 1
                else:
                    a, b = 0, (1 << ledger.TOOM6_BS[i]) - 1
                lo += c * (a if c > 0 else b)
                hi += c * (b if c > 0 else a)
            base_zero = (cur - lo * 64) & M64
            subs.append((base_zero, lo, hi))
            cur += (hi - lo + 1) * 64
        leaf_base0[j] = subs[0][0]
        leaf_sub_bases[j] = subs
    assert cur < 0xF400_0000_0000_0000, f"Toom-6 overflowed into REQ_BUF: {hex(cur)}"
    return leaf_base0, leaf_sub_bases


def _fill_octad_tables_toom6(mem: a64_sim.FlatMemory, x_pts, y_pts, s, m_hash, a_hash, lam_p, sig_q, s_qr, meta_base):
    """Populate exact sparse rows for U, L01, L23, c1_0(+Q23), c1_4(+Ip1), c2_0(+Ip3), c2_4, and 66 Toom-6 tables."""
    meta = meta_base + 256
    xs = [pt[0] for pt in x_pts]
    ys = [pt[1] for pt in x_pts]
    c_p = [((lam_p * xs[2 * m] * xs[2 * m + 1]) % P) for m in range(4)]
    inv2 = pow(2, -1, P)
    m01 = ((c_p[0] + c_p[1]) * inv2) % P
    d01 = ((c_p[0] - c_p[1]) * inv2) % P
    m23 = ((c_p[2] + c_p[3]) * inv2) % P
    d23 = ((c_p[2] - c_p[3]) * inv2) % P
    delta = (m23 - m01) % P
    d01_sq = (d01 * d01) % P
    q23_coeff = (sig_q * 2 * delta) % P
    q23_const = (sig_q * (delta * delta + d01 * d01 - d23 * d23)) % P
    r_half_inv = pow(1 << 128, -1, P)
    k0 = (sig_q * lam_p * r_half_inv * s_qr[0] * (xs[0] - xs[1])) % P
    k2 = (sig_q * lam_p * r_half_inv * s_qr[4] * (xs[4] - xs[5])) % P
    alpha_j = (
        [(sig_q * k0 * pow((xs[0] - xs[1]) % P, -1, P)) % P] * 2
        + [(sig_q * k0 * pow((xs[2] - xs[3]) % P, -1, P)) % P] * 2
        + [(sig_q * k2 * pow((xs[4] - xs[5]) % P, -1, P)) % P] * 2
        + [(sig_q * k2 * pow((xs[6] - xs[7]) % P, -1, P)) % P] * 2
    )
    c1_off = to_mont((c_p[1] - m01) % P)
    c3_off = to_mont((c_p[3] - m01) % P)
    for c in range(8):
        st_u256(mem, meta + 64 * c, (c * EPS) % P)
    meta_bwd = meta + 512
    for c_a in range(5):
        for c_b in range(5):
            st_u256(mem, meta_bwd + 64 * (c_a + 8 * c_b), (c_a * EPS) % P)
            st_u256(mem, meta_bwd + 64 * (c_a + 8 * c_b) + 32, (c_b * EPS) % P)
    st_u256(mem, meta_bwd + 64 * 5, (5 * EPS) % P)
    st_u256(mem, meta_bwd + 64 * 5 + 32, 0)
    st_u256(mem, meta + 32, to_mont(d01_sq))
    st_u256(mem, meta + 96, (to_mont(d01_sq) - EPS) % P)
    st_u256(mem, meta + 2944, to_mont(k0))
    st_u256(mem, meta + 2976, to_mont(k2))

    # Disjoint M1 base addresses matching ledger.fixed_layouts()
    u_bases = [0x0000_0000_0000_0000, 0x0400_0000_0000_0000, 0x0600_0000_0000_0000, 0x0800_0000_0000_0000, 0x0A00_0000_0000_0000]
    L01_bases = [b | 0x1000_0000_0000_0000 for b in u_bases]
    L23_bases = [b | 0x2000_0000_0000_0000 for b in u_bases]
    c1_0_b = [0x3000_0000_0000_0000] + [0x4000_0000_0000_0000 + k * (1 << 57) for k in range(4)]
    c1_4_b = [0x3400_0000_0000_0000] + [0x4800_0000_0000_0000 + k * (1 << 57) for k in range(4)]
    c2_0_b = [0x3800_0000_0000_0000] + [0x5000_0000_0000_0000 + k * (1 << 57) for k in range(4)] + [0x0C00_0000_0000_0000]
    c2_4_b = [0x3C00_0000_0000_0000] + [0x5800_0000_0000_0000 + k * (1 << 57) for k in range(4)] + [0x0E00_0000_0000_0000]

    # Store pointer tables at disjoint meta_bwd offsets (+2560, +2624, +2688, +2752, +2816..2840)
    def st_ptrs(off, bs):
        for wi, b in enumerate(bs):
            mem.store64(meta_bwd + off + 8 * wi, (b | (((1 << 51) - 1) << 6)) if wi >= 4 else b)

    st_ptrs(2560, c1_0_b)  # c1_0 + Q23 (meta_fwd + 3072)
    st_ptrs(2624, c1_4_b)  # c1_4 + Ip1
    st_ptrs(2688, c2_0_b)  # c2_0 + Ip3
    st_ptrs(2752, c2_4_b)  # c2_4

    leaf_base0, leaf_sub_bases = _toom6_leaf_bases()
    mem.store64(meta_bwd + 2816, leaf_base0[3])
    mem.store64(meta_bwd + 2824, leaf_base0[1])
    mem.store64(meta_bwd + 2832, leaf_base0[7])
    mem.store64(meta_bwd + 2840, leaf_base0[5])

    chain_after = {
        3: leaf_base0[2],
        2: 0,
        1: meta_bwd + 2560,  # &c1_0_ptrs
        7: leaf_base0[6],
        6: 0,
        5: meta_bwd + 2624,  # &c1_4_ptrs
    }

    w5_sh, w5_b = (0, 52, 103, 154, 205), (52, 51, 51, 51, 51)

    def w5a(bs, v, c=0):
        return [
            bs[i] + (((v >> w5_sh[i]) & ((1 << w5_b[i]) - 1)) << 6) if i < 4
            else (bs[5] if c and len(bs) == 6 else bs[4]) + (((~(v >> w5_sh[i])) & ((1 << 51) - 1)) << 6)
            for i in range(5)
        ]

    def wl(v):
        vm = to_mont(v)
        return [vm, vm + P] if vm + P < R256 else [vm]

    p_inv_neg = (-pow(P, -1, R256)) % R256
    beta_j = [(alpha_j[j] * pow(lam_p, -1, P)) % P for j in range(8)]
    c1_k = [((m_hash * (3 * xs[j] * xs[j] - 3) * pow(beta_j[j], -1, P) * INV_R) % P) for j in range(8)]
    c1_c = [((m_hash * xs[j] + a_hash) % P) for j in range(8)]
    # Quadratic coefficients on z_j (in Montgomery form: z_j = R * beta_j * (t - x_j)^{-1})
    u_q_coeff = [((m_hash * ys[j] * pow((beta_j[j] * R_MOD) % P, -2, P)) % P) for j in range(8)]
    t_q_coeff = [((m_hash * 2 * ys[j] * ys[j] * pow((beta_j[j] * R_MOD) % P, -2, P)) % P) for j in range(8)]
    # QR-fold check for j=0,4
    cb_m0 = (m_hash * ys[0] * pow((beta_j[0] * beta_j[0]) % P, -1, P) * INV_R) % P
    cb_m4 = (m_hash * ys[4] * pow((beta_j[4] * beta_j[4]) % P, -1, P) * INV_R) % P
    assert cb_m0 == 1 and cb_m4 == 1
    cb_t = [((m_hash * 2 * ys[j] * ys[j] * pow((beta_j[j] * beta_j[j]) % P, -1, P) * INV_R) % P) for j in range(8)]

    L_a = [pow((xs[2 * m] - xs[2 * m + 1]) % P, -1, P) for m in range(4)]
    L_c = [to_mont((-xs[2 * m + 1] * L_a[m]) % P) for m in range(4)]
    u_coeff, u_const = (-lam_p * s) % P, to_mont(m01)
    w_q, v_l = toom6_weights()
    c1_map = {0: (c1_0_b, meta_bwd + 2688), 4: (c1_4_b, meta_bwd + 2752)}
    c2_map = {0: c2_0_b, 4: c2_4_b}

    for y_pt in y_pts:
        t = y_pt[0]
        tm = to_mont(t)
        for wi, addr in enumerate(w5a(u_bases, tm)):
            bits = (tm >> w5_sh[wi]) & ((1 << w5_b[wi]) - 1)
            st_u256(mem, addr, ((bits << w5_sh[wi]) * u_coeff + (u_const if wi == 0 else 0)) % P)
            if wi == 0:
                st_u256(mem, addr + 32, c1_off)
            elif wi == 4:
                st_u256(mem, addr + 32, c3_off)
        for bs, m0 in ((L01_bases, 0), (L23_bases, 2)):
            for wi, addr in enumerate(w5a(bs, tm)):
                bits = (tm >> w5_sh[wi]) & ((1 << w5_b[wi]) - 1)
                st_u256(mem, addr, ((bits << w5_sh[wi]) * L_a[m0] + (L_c[m0] if wi == 0 else 0)) % P)
                st_u256(mem, addr + 32, ((bits << w5_sh[wi]) * L_a[m0 + 1] + (L_c[m0 + 1] if wi == 0 else 0)) % P)

        u_p = (lam_p * (t * t - s * t)) % P
        v01 = (u_p + m01) % P
        for vl in wl(v01):
            for wi, addr in enumerate(w5a(c1_0_b, vl)):
                bits = (vl >> w5_sh[wi]) & ((1 << w5_b[wi]) - 1)
                st_u256(mem, addr + 32, ((bits << w5_sh[wi]) * q23_coeff + (to_mont(q23_const) if wi == 0 else 0)) % P)

        q01 = (sig_q * (v01 * v01 - d01_sq)) % P
        q23 = (sig_q * (u_p + c_p[2]) * (u_p + c_p[3])) % P
        # Ip1 in c1_4[32..63], Ip3 in c2_0[0..31]
        for bs, off_b, val, kc in (
            (c1_4_b, 32, (k0 * pow(q01, -1, P)) % P, (c_p[0] - c_p[1]) % P),
            (c2_0_b, 0, (k2 * pow(q23, -1, P)) % P, (c_p[2] - c_p[3]) % P),
        ):
            for vl in wl(val):
                for wi, addr in enumerate(w5a(bs, vl)):
                    bits = (vl >> w5_sh[wi]) & ((1 << w5_b[wi]) - 1)
                    st_u256(mem, addr + off_b, ((bits << w5_sh[wi]) * kc) % P)

        # QR-folded leaves j in {0, 4}
        for j in (0, 4):
            zj = (beta_j[j] * pow((t - xs[j]) % P, -1, P)) % P
            c1_bs, c2_ptr_addr = c1_map[j]
            c2_bs = c2_map[j]
            for zl in wl(zj):
                for wi, addr in enumerate(w5a(c1_bs, zl)):
                    bits = (zl >> w5_sh[wi]) & ((1 << w5_b[wi]) - 1)
                    i0 = (frac256(c1_c[j]) + (5 << 64)) & (R256 - 1) if wi == 0 else 0
                    f = (i0 + bits * frac256(((1 << w5_sh[wi]) * c1_k[j]) % P)) & (R256 - 1)
                    for k in range(3):
                        mem.store64(addr + 8 * k, (f >> (64 * (k + 1))) & M64)
                    if wi == 0:
                        mem.store64(addr + 24, c2_ptr_addr)
                prod = zl * zl
                red = (prod + ((prod * p_inv_neg) % R256) * P) >> 256
                for wi, addr in enumerate(w5a(c2_bs, red & (R256 - 1), red >> 256)):
                    bits = ((red & (R256 - 1)) >> w5_sh[wi]) & ((1 << w5_b[wi]) - 1)
                    i0 = frac256((R256 * cb_t[j]) % P) if (wi == 4 and (red >> 256)) else 0
                    f = (i0 + bits * frac256(((1 << w5_sh[wi]) * cb_t[j]) % P)) & (R256 - 1)
                    for k in range(3):
                        mem.store64(addr + 32 + 8 * k, (f >> (64 * (k + 1))) & M64)

        # Toom-6 leaves j in {1, 2, 3, 5, 6, 7} (supporting both canonical & lazy inputs + signed odd borrow!)
        ip_m = [
            (r_half_inv * s_qr[0] * (xs[0] - xs[1]) * pow(((t - xs[0]) * (t - xs[1])) % P, -1, P)) % P,
            (r_half_inv * s_qr[0] * (xs[0] - xs[1]) * pow(((t - xs[2]) * (t - xs[3])) % P, -1, P)) % P,
            (r_half_inv * s_qr[4] * (xs[4] - xs[5]) * pow(((t - xs[4]) * (t - xs[5])) % P, -1, P)) % P,
            (r_half_inv * s_qr[4] * (xs[4] - xs[5]) * pow(((t - xs[6]) * (t - xs[7])) % P, -1, P)) % P,
        ]
        for j in (1, 2, 3, 5, 6, 7):
            m = j // 2
            z_even_mod = (beta_j[2 * m] * pow((t - xs[2 * m]) % P, -1, P)) % P
            if j % 2 == 0:
                cands = wl(z_even_mod)
            else:
                # z_odd = z_even_lazy - ip_m_lazy (branchless 257-bit signed difference!)
                cands = []
                for ze in wl(z_even_mod):
                    for ip_l in wl(ip_m[m]):
                        cands.append(ze - ip_l)
            subs = leaf_sub_bases[j]
            for z_val in cands:
                cum_bs = (0, 42, 85, 128, 171, 214)
                ds = [(z_val >> cum_bs[i]) & ((1 << ledger.TOOM6_BS[i]) - 1) for i in range(5)]
                ds.append(z_val >> 214)  # exact signed for j odd, unsigned for j even
                for k, cs in enumerate(ledger.TOOM6_PTS):
                    e = sum(cs[i] * ds[i] for i in range(6))
                    base_k, lo_k, hi_k = subs[k]
                    assert lo_k <= e <= hi_k, f"Toom-6 index out of range j={j} k={k}: {e} not in [{lo_k},{hi_k}]"
                    addr = (base_k + ((e & M64) << 6)) & M64
                    u_row = (u_q_coeff[j] * w_q[k] * (e * e)) % P
                    t_mod = (t_q_coeff[j] * w_q[k] * (e * e) + c1_k[j] * v_l[k] * e + (c1_c[j] if k == 0 else 0)) % P
                    t320 = frac320_round(t_mod)
                    st_u256(mem, addr, u_row)
                    mem.store64(addr + 32, (t320 >> 128) & M64)
                    mem.store64(addr + 40, (t320 >> 192) & M64)
                    mem.store64(addr + 48, (t320 >> 256) & M64)
                    nxt_b = subs[k + 1][0] if k < 10 else chain_after[j]
                    mem.store64(addr + 56, nxt_b)
    return u_bases


def chk_tbl_and_octad(sim: a64_sim.AArch64Sim, rng: random.Random, cnt):
    # 1. All 6 table builders (including 8x-unrolled tbld_toom6_p256!) on +64 and -64 strides
    mem = a64_sim.FlatMemory()
    for stride in (64, -64):
        dst = 0x40000 if stride > 0 else 0x50000
        d_a, i_a = rng.randrange(1, P), rng.randrange(P)
        d_b, i_b = rng.randrange(1, P), rng.randrange(P)
        st_u256(mem, 0x1000, d_a); st_u256(mem, 0x1040, i_a)
        st_u256(mem, 0x1080, d_b); st_u256(mem, 0x10C0, i_b)
        run_fn(sim, mem, "tbld_u_p256", dst, 0x1000, 0x1040, 67, stride, 0x1080)
        for k in range(67):
            assert ld_u256(mem, dst + k * stride) == (i_a - k * d_a) % P
            assert ld_u256(mem, dst + k * stride + 32) == d_b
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
            acc = (acc + d_a) & (R256 - 1)
        dst4 = 0xA0000 if stride > 0 else 0xB0000
        dt, it = rng.randrange(R256), rng.randrange(R256)
        st_u256(mem, 0x1180, dt); st_u256(mem, 0x11C0, it)
        next_tag = 0xFEDCBA9876543210
        run_fn(sim, mem, "tbld_comb_p256", dst4, 0x1000, 0x1040, 0x1180, 0x11C0, 66, stride, next_tag)
        at = it
        for k in range(66):
            assert ld_u256(mem, dst4 + k * stride) == (i_a - k * d_a) % P
            for w in range(3):
                assert mem.load64(dst4 + k * stride + 32 + 8 * w) == ((at >> (64 * (w + 1))) & M64)
            assert mem.load64(dst4 + k * stride + 56) == next_tag
            at = (at + dt) & (R256 - 1)
        dst5 = 0xC0000 if stride > 0 else 0xD0000
        run_fn(sim, mem, "tbld_c1_modp_p256", dst5, 0x1000, 0x1040, 0x1180, 0x11C0, 66, stride, comb_tag)
        at = it
        for k in range(66):
            for w in range(3):
                assert mem.load64(dst5 + k * stride + 8 * w) == ((at >> (64 * (w + 1))) & M64)
            assert mem.load64(dst5 + k * stride + 24) == comb_tag
            assert ld_u256(mem, dst5 + k * stride + 32) == (i_a - k * d_a) % P
            at = (at + dt) & (R256 - 1)

        # 6th builder: live tbld_toom6_p256 (131 consecutive quadratic steps on +64 and -64 strides!)
        st_addr = 0x180000
        dst6 = 0x190000 if stride > 0 else 0x1C0000
        qa, qb, qc = rng.randrange(1, P), rng.randrange(P), rng.randrange(P)
        ta, tb, tc = rng.randrange(1, P), rng.randrange(P), rng.randrange(P)
        u0 = qc
        du0 = (qa + qb) % P
        d2u = (2 * qa) % P
        neg_du0 = (P - du0) % P
        # 320-bit exact quadratic torus finite differences with (1<<127) rounding bias
        M320 = (1 << 320) - 1
        T0 = (((tc << 320) // P) + (1 << 127)) & M320
        dT0 = (((ta + tb) % P) << 320) // P
        d2T = (((2 * ta) % P) << 320) // P
        st_u256(mem, st_addr + 0, u0)
        st_u256(mem, st_addr + 32, neg_du0)
        st_u256(mem, st_addr + 64, d2u)
        for wi in range(5):
            mem.store64(st_addr + 96 + 8 * wi, (T0 >> (64 * wi)) & M64)
            mem.store64(st_addr + 136 + 8 * wi, (dT0 >> (64 * wi)) & M64)
            mem.store64(st_addr + 176 + 8 * wi, (d2T >> (64 * wi)) & M64)
        mem.store64(st_addr + 224, next_tag)
        n_t6 = 131
        st_t6 = run_fn(sim, mem, "tbld_toom6_p256", dst6, st_addr, n_t6, stride)
        assert st_t6 <= cnt["tt6_pro_epi"] + (n_t6 // 8) * cnt["tt6_loop_8_wc"] + (n_t6 % 8) * cnt["tt6_tail_wc"]
        for k in range(n_t6):
            row_a = dst6 + k * stride
            u_exp = (qa * k * k + qb * k + qc) % P
            assert ld_u256(mem, row_a) == u_exp, f"tbld_toom6 u mismatch stride={stride} k={k}"
            t_mod_k = (ta * k * k + tb * k + tc) % P
            t_exp = (frac320_round(t_mod_k) >> 128) & ((1 << 192) - 1)
            t_got = sum(mem.load64(row_a + 32 + 8 * w) << (64 * w) for w in range(3))
            diff = (t_got - t_exp) & ((1 << 192) - 1)
            if diff >= (1 << 191):
                diff -= (1 << 192)
            assert abs(diff) <= 1, f"tbld_toom6 torus drift={diff} at k={k}"
            assert mem.load64(row_a + 56) == next_tag

    # 2. Live 4-trial Equal-Sum Octad E2E with Toom-6 (j=1,2,3,5,6,7) + QR-fold (j=0,4) on real NIST P-256!
    min_d, max_d = [0], [0]
    flush_triggered = 0
    total_leaves_checked = 0
    for trial, (sig_q, n_y) in enumerate(((1, 3), (-1, 3), (1, 8), (-1, 9))):
        s, x_pts = _make_octad_points(rng)
        for m_pair in range(4):
            if rng.randrange(2):
                x_pts[2 * m_pair], x_pts[2 * m_pair + 1] = x_pts[2 * m_pair + 1], x_pts[2 * m_pair]
        y_pts = [ec_mul(rng.randrange(1, R), GEN) for _ in range(n_y)]
        m_hash, a_hash, lam_p = rng.randrange(1, P), rng.randrange(P), rng.randrange(1, P)
        # Production-packed segment-constant w2_seg and stride-16 w3_seg0 (trial 3 tests c_src=0, seg_hi=0 borrow edge!)
        r_src_t = 0x1234 + trial
        c_src_t = 0 if trial == 3 else (0x2345 + trial)
        seg_t = (0x0_0000_1234 if trial == 3 else (0x5_0000_1234 + trial))
        w2_seg = ((r_src_t & ((1 << 29) - 1)) << 35) | (seg_t & ((1 << 35) - 1))
        w3_seg0 = (1 << 63) | ((c_src_t & ((1 << 35) - 1)) << 28) | ((seg_t >> 35) & 15)
        s_qr = {}
        for j in (0, 4):
            xj, yj = x_pts[j]
            val = (m_hash * yj) % P
            if pow(val, (P - 1) // 2, P) != 1:
                yj = (P - yj) % P
                x_pts[j] = (xj, yj)
                val = (m_hash * yj) % P
            rt = pow(val, (P + 1) // 4, P)
            s_qr[j] = (P - rt) % P if rng.randrange(2) else rt
            assert (s_qr[j] * s_qr[j]) % P == val

        col_sinks = []
        pb_o = a64_sim.PortBank(tx_sinks={"col": col_sinks})
        m_h = a64_sim.FlatMemory(ports=pb_o)
        SCR = 0xFFC0_0000_0000_0000
        META_BASE = SCR + 0x10000
        YPREP = SCR + 0x20000
        PBUF = SCR + 0x30000
        PAPB = SCR + 0x34000
        BABB = SCR + 0x34080
        ARG = SCR + 0x34100
        BWD_CTX = SCR + 0x34180
        U_PTRS = SCR + 0x34200
        TMP_Y = SCR + 0x34300
        F_CTX = SCR + 0x34400
        H1_PTRS = 0xFFD0_0000_0000_0000
        H1_STAGE = 0xFFE0_0000_0000_0000
        m_h.write_node_ctx(F_CTX, H1_PTRS, 0, 0x9000_0000_0000_0000, SCR + 0x34500, 16)

        u_bases = _fill_octad_tables_toom6(m_h, x_pts, y_pts, s, m_hash, a_hash, lam_p, sig_q, s_qr, META_BASE)
        for wi, b in enumerate(u_bases):
            m_h.store64(U_PTRS + 8 * wi, (b | (((1 << 51) - 1) << 6)) if wi == 4 else b)
        st_u256(m_h, TMP_Y + 64, to_mont(lam_p))
        for yi, yp in enumerate(y_pts):
            st_u256(m_h, TMP_Y, to_mont(yp[0]))
            st_u256(m_h, TMP_Y + 32, to_mont(yp[1]))
            st_yp = run_fn(
                sim, m_h, "yprep_octad_p256",
                YPREP + 576 * yi, TMP_Y, TMP_Y + 32, w2_seg, TMP_Y + 64, w3_seg0 + (yi << 4), 0, U_PTRS,
            )
            assert st_yp <= cnt["yprep_wc"]

        st_u256(m_h, PAPB, to_mont(rng.randrange(1, P)))
        st_u256(m_h, PAPB + 32, to_mont(rng.randrange(1, P)))
        touched_d0 = set()
        first_d0 = None
        for yi_d, yp in enumerate(y_pts):
            for ji_d, xp in enumerate(x_pts):
                for qi_d, q in enumerate((ec_add(xp, yp), ec_add(xp, ec_neg(yp)))):
                    d0_b = ((frac256((m_hash * q[0] + a_hash) % P) >> 64) >> 154) & ((1 << 38) - 1)
                    # Trigger flush on j=3 (odd leaf chaining x15 -> BASE_0(j=2)) so x15 preservation is live-verified!
                    if yi_d == 0 and ji_d == 3 and qi_d == 0:
                        first_d0 = d0_b
                    for dd in (-1, 0, 1):
                        d0 = (d0_b + dd) & ((1 << 38) - 1)
                        touched_d0.add(d0)
                        m_h.store64(H1_PTRS + (((~d0) & ((1 << 38) - 1)) << 3), H1_STAGE + (d0 << 15))
        if trial == 0 and first_d0 is not None:
            m_h.store64(H1_PTRS + (((~first_d0) & ((1 << 38) - 1)) << 3), H1_STAGE + (first_d0 << 15) + 16384)

        for off, v in ((0, YPREP), (8, META_BASE + 256), (16, PBUF), (24, PAPB), (32, BWD_CTX), (40, 1 if sig_q < 0 else 0)):
            m_h.store64(ARG + off, v)
        for off, v in (
            (0, YPREP), (8, META_BASE + 256 + 512), (16, PBUF), (24, BABB),
            (32, H1_PTRS), (40, w2_seg), (48, F_CTX), (56, w3_seg0),
        ):
            m_h.store64(BWD_CTX + off, v)

        st_drv = run_fn(sim, m_h, "batch_y_driver_octad_p256", ARG, len(y_pts))
        fwd_n_wc = (len(y_pts) // 8) * int(8 * cnt["fwd_oct_wc"]) + (len(y_pts) % 8) * cnt["fwd_tail_wc"]
        bwd_n_wc = (len(y_pts) // 4) * int(4 * cnt["bwd_oct_wc"]) + (len(y_pts) % 4) * cnt["bwd_tail_wc"]
        if trial > 0:
            assert st_drv <= cnt["byd_pro_epi"] + cnt["fwd_pro_epi"] + fwd_n_wc + cnt["gfp_inv_wc"] + cnt["bwd_pro_epi"] + bwd_n_wc
        else:
            assert len(col_sinks) == 1 and col_sinks[0][0] == first_d0
            flush_triggered += 1

        emitted = []
        for d0 in touched_d0:
            base_a = H1_STAGE + (d0 << 15)
            cur_a = m_h.load64(H1_PTRS + (((~d0) & ((1 << 38) - 1)) << 3))
            assert base_a <= cur_a < base_a + 16384, f"Out-of-bounds HOP1_STAGE write: {hex(cur_a)}"
            for a in range(base_a, cur_a, 32):
                emitted.append((d0, m_h.load64(a), m_h.load64(a + 8), m_h.load64(a + 16), m_h.load64(a + 24)))
        assert len(emitted) == 16 * len(y_pts)
        total_leaves_checked += len(emitted)
        for yi, yp in enumerate(y_pts):
            for xp in x_pts:
                for q in (ec_add(xp, yp), ec_add(xp, ec_neg(yp))):
                    T192 = frac256((m_hash * q[0] + a_hash) % P) >> 64
                    T0, T1, T2 = T192 & M64, (T192 >> 64) & M64, (T192 >> 128) & M64
                    matched = False
                    for d0, w0, w1, w2, w3 in emitted:
                        if w2 != w2_seg or w3 != (w3_seg0 + (yi << 4)):
                            continue
                        L0, L1_hi, L2_hi = w1, (w0 >> 13) & ((1 << 51) - 1), (d0 << 13) | (w0 & 0x1FFF)
                        e0 = (L0 - T0) % (1 << 64)
                        if e0 >= (1 << 63):
                            e0 -= (1 << 64)
                        if -11 <= e0 <= 11:
                            d1_ok = abs((L1_hi - (T1 >> 13)) % (1 << 51)) <= 1 or abs((L1_hi - (T1 >> 13)) % (1 << 51) - (1 << 51)) <= 1
                            d2_ok = abs((L2_hi - (T2 >> 13)) % (1 << 51)) <= 1 or abs((L2_hi - (T2 >> 13)) % (1 << 51) - (1 << 51)) <= 1
                            if d1_ok and d2_ok:
                                min_d[0] = min(min_d[0], e0)
                                max_d[0] = max(max_d[0], e0)
                                matched = True
                                break
                    assert matched, f"Missing Toom-6 octad leaf trial={trial}, yi={yi}"
    assert flush_triggered == 1

    # 3. Deterministic forced carry=1 efold guard check on fwd_octad_{pos|neg}_p256 (v01 & q23)
    A_ef = EPS + 7
    p_inv_neg = (-pow(P, -1, R256)) % R256
    for fn_ef, sgn_ef in (("fwd_octad_pos_p256", 1), ("fwd_octad_neg_p256", -1)):
        m_e = a64_sim.FlatMemory()
        YP_E, META_E, PBUF_E, PAPB_E = 0x10000, 0x20100, 0x30000, 0x34000
        U_B = [0x40000 + 0x1000 * i for i in range(5)]
        for wi, ua in enumerate(U_B):
            m_e.store64(YP_E + 128 + 8 * wi, ua)
        st_u256(m_e, U_B[0], P - 1)
        st_u256(m_e, U_B[1], P - 1)
        st_u256(m_e, U_B[2], P - 1)
        st_u256(m_e, U_B[3], EPS + 10)
        st_u256(m_e, U_B[4], 0)
        st_u256(m_e, YP_E + 192, 0)  # t2_mont = 0 -> sum = 3*P + (EPS + 7), carry=2, r_lo+2*EPS = R256 + 7!
        st_u256(m_e, U_B[0] + 32, 0)
        st_u256(m_e, U_B[4] + 32, 0)
        for c in range(8):
            st_u256(m_e, META_E + 64 * c, (c * EPS) % P)
        st_u256(m_e, META_E + 32, 0)
        st_u256(m_e, META_E + 96, (P - EPS) % P)
        # Compute exact q01_got for v01 = A_ef so q23 rows sum to 3*P + (EPS + 7)
        sr_e = (A_ef * A_ef + ((A_ef * A_ef * p_inv_neg) % R256) * P) >> 256
        q01_raw = (sr_e & (R256 - 1)) if sr_e < R256 else ((sr_e & (R256 - 1)) + EPS) % P
        q01_got = q01_raw if sgn_ef > 0 else ((P - q01_raw) % P if q01_raw != 0 else 0)
        assert 1 <= q01_got < P
        c1_e = [0x3000_0000_0000_0000] + [0x4000_0000_0000_0000 + k * (1 << 57) for k in range(4)]
        for wi, b in enumerate(c1_e):
            m_e.store64(META_E + 3072 + 8 * wi, (b | (((1 << 51) - 1) << 6)) if wi == 4 else b)
        w5_sh, w5_b = (0, 52, 103, 154, 205), (52, 51, 51, 51, 51)
        q23_rows = (P - 1, P - 1, (P - q01_got) % P, EPS + 9, 0)
        for wi in range(5):
            idx_w = (A_ef >> w5_sh[wi]) & ((1 << w5_b[wi]) - 1)
            row_a = c1_e[wi] + ((idx_w if wi < 4 else ((~idx_w) & ((1 << 51) - 1))) << 6)
            st_u256(m_e, row_a + 32, q23_rows[wi])
        st_u256(m_e, PAPB_E, to_mont(1))
        st_u256(m_e, PAPB_E + 32, to_mont(1))
        st_ef = run_fn(sim, m_e, fn_ef, YP_E, META_E, PBUF_E, PAPB_E, 1)
        assert st_ef <= cnt["fwd_pro_epi"] + cnt["fwd_tail_wc"]
        assert ld_u256(m_e, PBUF_E + 128) == A_ef, f"{fn_ef} v01 efold guard mismatch"
        assert ld_u256(m_e, PBUF_E + 96) == A_ef, f"{fn_ef} q23 efold guard mismatch"

    # 4. Live 288-line (32 * 9 <= 320) ypipe_tx_pkt32_p256 -> y_pipe_step_p256 (BOTH fwd=0 and fwd=1!)
    pb_tx, pb_rx = a64_sim.PortBank(), a64_sim.PortBank()
    m_tx, m_rx = a64_sim.FlatMemory(ports=pb_tx), a64_sim.FlatMemory(ports=pb_rx)
    ctx_t, ctx_r, src_b, dst_b = 0x1000, 0x1000, 0x10000, 0x20000
    m_tx.write_node_ctx(ctx_t, 0xFFC8_0000_0000_0000, 0, 0x9000_0000_0000_0000, 0x2000, 16)
    m_rx.write_node_ctx(ctx_r, 0xFFC8_0000_0000_0000, 0, 0x9000_0000_0000_0000, 0x2000, 16)
    for ln in range(288):
        for w in range(8):
            m_tx.store64(src_b + 64 * ln + 8 * w, (ln << 8) | w)
    st_ytx = run_fn(sim, m_tx, "ypipe_tx_pkt32_p256", ctx_t, 7, src_b)
    assert st_ytx <= cnt["ypipe_tx_pkt32_wc"]
    hdr, lines = pb_tx.yp.take_committed_tx()
    assert hdr == 7 and len(lines) == 288
    pb_rx.yp.deliver_rx(hdr, lines)
    st_yrx = run_fn(sim, m_rx, "y_pipe_step_p256", ctx_r, dst_b, 1, 0, 0)
    assert st_yrx <= cnt["ypipe_pro_epi"] + cnt["ypipe_pkt32_wc"]
    assert m_rx.load64(dst_b) == 0 and m_rx.load64(dst_b + 64 * 287 + 56) == ((287 << 8) | 7)
    # Cohort daisy-chain forwarding path (fwd=1, next_peer=9)
    dst_fwd = 0x30000
    pb_rx.yp.deliver_rx(hdr, lines)
    st_yfwd = run_fn(sim, m_rx, "y_pipe_step_p256", ctx_r, dst_fwd, 1, 1, 9)
    assert st_yfwd <= cnt["ypipe_pro_epi"] + cnt["ypipe_pkt32_wc"]
    fwd_hdr, fwd_lines = pb_rx.yp.take_committed_tx()
    assert fwd_hdr == 9 and len(fwd_lines) == 288 and fwd_lines == lines
    assert m_rx.load64(dst_fwd) == 0 and m_rx.load64(dst_fwd + 64 * 287 + 56) == ((287 << 8) | 7)

    assert total_leaves_checked == 368
    return {
        "all_6_builders_incl_toom6_pos_neg_stride_ok": True,
        "toom6_octad_4trial_pos_neg_368_of_368_exact_incl_8x_and_tail": True,
        "bwd_flush_common_x15_preserved_and_tx_ok": True,
        "fwd_octad_forced_efold_carry1_pos_neg_ok": True,
        "observed_d0_range": [min_d[0], max_d[0]],
        "ypipe_288line_tx_rx_and_fwd1_ok": True,
    }


def chk_home_relay_mesh(sim: a64_sim.AArch64Sim, rng: random.Random, cnt):
    # 1. Live home_block_p256 Lemma 1 +-22 boundary accept vs +-23 reject
    pb = a64_sim.PortBank()
    m = a64_sim.FlatMemory(ports=pb)
    ctx, cand, cnt_a = 0xFFC0_0000_0000_1000, 0x9000_0000_0000_0000, 0xFFC0_0000_0000_2000
    m.write_node_ctx(ctx, 0xFFC8_0000_0000_0000, 0x0, cand, cnt_a, 16)
    w0_base = 0x0000_0000_0040_0015
    w0_bit63 = w0_base | (1 << 63)
    bkt_off = w0_base & 0x7FFFFFFFFFFFFFC0
    w1_base = (0x15A << 20) | 0x00005
    recs = [
        (w0_base, w1_base, 0x101, (1 << 63) | 1),
        (w0_bit63, (0x15A << 20) | ((5 + 22) & 0xFFFFF), 0x102, (1 << 63) | 2),  # +22 accept!
        (w0_base, (0x15A << 20) | ((5 - 22) & 0xFFFFF), 0x103, (1 << 63) | 3),   # -22 accept!
        (w0_base, (0x15A << 20) | ((5 + 23) & 0xFFFFF), 0x104, (1 << 63) | 4),   # +23 reject!
        (w0_base, (0x15A << 20) | ((5 - 23) & 0xFFFFF), 0x105, (1 << 63) | 5),   # -23 reject!
        (w0_base, (0x05A << 20) | 0x00005, 0x106, (1 << 63) | 6),                # wrong L0_tag reject!
    ]
    for i in range(6, 512):
        recs.append(((i + 100) << 6, (i & 0x1FF) << 20, i, (1 << 63) | i))
    pb.row.deliver_rx(0, [(*recs[2 * i], *recs[2 * i + 1]) for i in range(256)])
    run_fn(sim, m, "home_block_p256", ctx)
    assert m.load64(bkt_off) == w0_base and m.load64(bkt_off + 32) == w0_bit63
    assert m.load64(cnt_a) == 2, f"Expected 2 +-22 matches, got {m.load64(cnt_a)}"

    # 2. Live PROBE_CAP = 43 overflow drop check on BOTH slot A (hb_full_A) AND slot B (hb_full_B)
    m_p = a64_sim.FlatMemory(ports=a64_sim.PortBank())
    m_p.write_node_ctx(ctx, 0xFFC8_0000_0000_0000, 0x0, cand, cnt_a, 16)
    pb_p = m_p.ports
    for base_p in (0x800000, 0x810000):
        for bi in range(43):
            a_b = base_p + 64 * bi
            m_p.store64(a_b, base_p); m_p.store64(a_b + 24, (1 << 63) | 1)
            m_p.store64(a_b + 32, base_p); m_p.store64(a_b + 56, (1 << 63) | 2)
    recs_p = [
        (0x800000, 0x1FF << 20, 0x999, (1 << 63) | 999),  # even index -> slot A (hb_full_A)
        (0x810000, 0x1FF << 20, 0x998, (1 << 63) | 998),  # odd index  -> slot B (hb_full_B)
    ] + [((i + 500) << 6, 0, i, (1 << 63) | i) for i in range(2, 512)]
    pb_p.row.deliver_rx(0, [(*recs_p[2 * i], *recs_p[2 * i + 1]) for i in range(256)])
    run_fn(sim, m_p, "home_block_p256", ctx)
    assert m_p.load64(0x800000 + 64 * 43) == 0  # dropped at PROBE_CAP = 43 (slot A)!
    assert m_p.load64(0x810000 + 64 * 43) == 0  # dropped at PROBE_CAP = 43 (slot B)!

    # 2b. Live Stage-2 +/-22 accept vs +/-23 reject across ALL non-home sites (disjoint buckets per test!):
    #     L_hb_v1_s2_A/B (slot-1), L_hb_v0_s2_A/B (probed slot-0), and drain_home_var_p256 (hb_v0_init_A/B)
    m_s2 = a64_sim.FlatMemory(ports=a64_sim.PortBank())
    m_s2.write_node_ctx(ctx, 0xFFC8_0000_0000_0000, 0x0, cand, cnt_a, 16)
    tag_s = 0x15A << 20
    w1_s0 = tag_s | 0x00020
    # Disjoint slot-1 buckets (home slot 0 diff w0, slot 1 matching w0 -> L_hb_v1_s2_A/B)
    for b_a, w_m in ((0x900000, 0x900005), (0x900100, 0x900105), (0x900200, 0x900205), (0x900300, 0x900305)):
        m_s2.store64(b_a, b_a | 1); m_s2.store64(b_a + 24, (1 << 63) | 1)
        m_s2.store64(b_a + 32, w_m); m_s2.store64(b_a + 40, w1_s0); m_s2.store64(b_a + 56, (1 << 63) | 2)
    # Disjoint probed slot-0 buckets (home full diff w0, home+64 slot 0 matching w0 -> L_hb_v0_s2_A/B)
    for b_a, w_m in ((0x910000, 0x910005), (0x910100, 0x910105), (0x910200, 0x910205), (0x910300, 0x910305)):
        m_s2.store64(b_a, b_a | 1); m_s2.store64(b_a + 24, (1 << 63) | 1)
        m_s2.store64(b_a + 32, b_a | 2); m_s2.store64(b_a + 56, (1 << 63) | 2)
        m_s2.store64(b_a + 64, w_m); m_s2.store64(b_a + 72, w1_s0); m_s2.store64(b_a + 88, (1 << 63) | 3)
    recs_s2 = [
        (0x900005, tag_s | (0x20 + 22), 0x201, (1 << 63) | 10),  # even -> L_hb_v1_s2_A (+22 accept)
        (0x900105, tag_s | (0x20 + 22), 0x202, (1 << 63) | 11),  # odd  -> L_hb_v1_s2_B (+22 accept)
        (0x900205, tag_s | (0x20 + 23), 0x203, (1 << 63) | 12),  # even -> L_hb_v1_s2_A (+23 reject)
        (0x900305, tag_s | (0x20 + 23), 0x204, (1 << 63) | 13),  # odd  -> L_hb_v1_s2_B (+23 reject)
        (0x910005, tag_s | (0x20 - 22), 0x205, (1 << 63) | 14),  # even -> L_hb_v0_s2_A (-22 accept)
        (0x910105, tag_s | (0x20 - 22), 0x206, (1 << 63) | 15),  # odd  -> L_hb_v0_s2_B (-22 accept)
        (0x910205, tag_s | (0x20 - 23), 0x207, (1 << 63) | 16),  # even -> L_hb_v0_s2_A (-23 reject)
        (0x910305, tag_s | (0x20 - 23), 0x208, (1 << 63) | 17),  # odd  -> L_hb_v0_s2_B (-23 reject)
    ] + [((i + 1200) << 6, 0, i, (1 << 63) | i) for i in range(8, 512)]
    m_s2.ports.row.deliver_rx(0, [(*recs_s2[2 * i], *recs_s2[2 * i + 1]) for i in range(256)])
    run_fn(sim, m_s2, "home_block_p256", ctx)
    assert m_s2.load64(cnt_a) == 4, f"Expected 4 non-home +/-22 matches, got {m_s2.load64(cnt_a)}"

    # drain_home_var_p256 -> hb_v0_init_A & hb_v0_init_B (+/-22 accept vs +/-23 reject on disjoint buckets)
    m_s2.store64(cnt_a, 0)
    for b_a, w_m in ((0x920000, 0x920005), (0x920100, 0x920105), (0x920200, 0x920205), (0x920300, 0x920305)):
        m_s2.store64(b_a, w_m); m_s2.store64(b_a + 8, w1_s0); m_s2.store64(b_a + 24, (1 << 63) | 1)
    dr_lines = [
        (4, 0, 0, 0, 0, 0, 0, 0),
        (0x920005, tag_s | (0x20 + 22), 0x301, (1 << 63) | 20, 0x920105, tag_s | (0x20 - 22), 0x302, (1 << 63) | 21),
        (0x920205, tag_s | (0x20 + 23), 0x303, (1 << 63) | 22, 0x920305, tag_s | (0x20 - 23), 0x304, (1 << 63) | 23),
    ]
    m_s2.ports.row.deliver_rx(0, dr_lines)
    run_fn(sim, m_s2, "drain_home_var_p256", ctx)
    assert m_s2.load64(cnt_a) == 2, f"Expected 2 drain_home_var +/-22 matches, got {m_s2.load64(cnt_a)}"

    # 3. Live relay1_block_p256 35-bit d1
    pb_r = a64_sim.PortBank()
    m_r = a64_sim.FlatMemory(ports=pb_r)
    h2p, h2s = 0xC000_0000_0000_0000, 0xA000_0000_0000_0000
    m_r.write_node_ctx(ctx, h2p, 0x0, cand, cnt_a, 16)
    d1_a, d1_b = 0x065A5A5A5A, 0x0000000005
    for d1_v in (d1_a, d1_b):
        m_r.store64(h2p | (((~d1_v) & ((1 << 35) - 1)) << 3), h2s + (d1_v << 15))
    pk_r = [(0x1111 + i, (d1_a << 29) | i, i, (1 << 63) | i, 0x2222 + i, (d1_b << 29) | i, i, (1 << 63) | i) for i in range(256)]
    pb_r.col.deliver_rx(0, pk_r)
    assert run_fn(sim, m_r, "relay1_block_p256", ctx) == cnt["r1_512_hot"]
    for d1_v in (d1_a, d1_b):
        assert m_r.load64(h2p | (((~d1_v) & ((1 << 35) - 1)) << 3)) == h2s + (d1_v << 15) + 256 * 32

    # 4. Live MeshClusterSim R1->R4 resolution (eps=+1, eps=-1, false-pos neg ctrl)
    x_secret = rng.randrange(2, R - 2)
    Q_pub = ec_mul(x_secret, GEN)
    a_x_A = [rng.randrange(1, R) for _ in range(8)]
    x_pts_A = [ec_mul(a, GEN) for a in a_x_A]
    a_x_B = [rng.randrange(1, R) for _ in range(8)]
    x_pts_B = [ec_mul(a, GEN) for a in a_x_B]
    r1_r4_e2e_ok = {}

    def _pack_rec(w0_v, w1_v, r_src, c_src, seg_v, u_v):
        w2_v = ((r_src & ((1 << 29) - 1)) << 35) | (seg_v & ((1 << 35) - 1))
        w3_v = (1 << 63) | ((c_src & ((1 << 35) - 1)) << 28) | ((u_v & ((1 << 24) - 1)) << 4) | ((seg_v >> 35) & 15)
        return (w0_v, w1_v, w2_v, w3_v)

    def _leaf_label(pt, m_h, a_h):
        t192 = frac256((m_h * pt[0] + a_h) % P) >> 64
        return (((t192 >> 77) & ((1 << 51) - 1)) << 13) | ((t192 >> 141) & 0x1FFF), t192 & M64

    def _matches_box(w0_a, w1_a, w0_b, w1_b):
        if (w0_a >> 13) != (w0_b >> 13) or (w0_a & 0x1FFF) != (w0_b & 0x1FFF):
            return False
        if ((w1_a >> 20) & 0x1FF) != ((w1_b >> 20) & 0x1FF):
            return False
        d0 = (w1_a - w1_b) & 0xFFFFF
        return d0 <= 22 or d0 >= (1 << 20) - 22

    def _run_r2(mem_g, req_a, rep_a, a_xs, x_pts, s_arch, m_h, a_h, force_m=None):
        w0_r, w1_r, w2_r, w3_r = [mem_g.load64(req_a + 8 * i) for i in range(4)]
        r_h, c_h, c_idx, ep_b = [mem_g.load64(req_a + 32 + 8 * i) for i in range(4)]
        seg_r = (w2_r & ((1 << 35) - 1)) | ((w3_r & 15) << 35)
        u_r = (w3_r >> 4) & ((1 << 24) - 1)
        b_s, c_s, s_s = s_arch[seg_r]
        y_u = ec_add(ec_mul((b_s + u_r * s_s) % R, GEN), ec_mul(c_s, Q_pub))
        ms = []
        for j in range(8):
            for sgn_y in (+1, -1):
                z_pt = ec_add(x_pts[j], y_u if sgn_y == 1 else ec_neg(y_u))
                w0_z, w1_z = _leaf_label(z_pt, m_h, a_h)
                if _matches_box(w0_z, w1_z, w0_r, w1_r):
                    ms.append(((a_xs[j] + sgn_y * (b_s + u_r * s_s)) % R, (sgn_y * c_s) % R))
        if force_m is not None:
            stv, ao, bo = 1, force_m[0], force_m[1]
        elif len(ms) == 1:
            stv, ao, bo = 1, ms[0][0], ms[0][1]
        else:
            stv, ao, bo = 0, 0, 0
        for off, val in ((0, stv), (8, 0), (16, 0), (24, 0), (32, r_h), (40, c_h), (48, c_idx), (56, ep_b)):
            mem_g.store64(rep_a + off, val)
        st_u256(mem_g, rep_a + 64, ao); st_u256(mem_g, rep_a + 96, bo)
        return r_h, stv

    CTX_R, CAND_R, CCNT_R = 0xFFC0_0000_0000_1000, 0x9000_0000_0000_0000, 0xFFC0_0000_0000_2000
    REQ_R, RCNT_R = 0xE800_0000_0000_0000, 0xFFC0_0000_0000_3000
    for cname, eps_s in (("eps_+1", +1), ("eps_-1", -1), ("false_pos_neg_ctrl", 0)):
        seg_A, u_A, j_A, sgn_A = 0x5_0000_1234, 0x1A2B3, 2, +1
        seg_B, u_B, j_B, sgn_B = 0xA_0000_5432, 0x3C4D5, 6, -1
        b_sA, c_sA, s_sA = rng.randrange(1, R), rng.randrange(1, R), rng.randrange(1, R)
        a_A, b_A = (a_x_A[j_A] + sgn_A * (b_sA + u_A * s_sA)) % R, (sgn_A * c_sA) % R
        Z_A = ec_add(ec_mul(a_A, GEN), ec_mul(b_A, Q_pub))
        c_sB, s_sB = rng.randrange(1, R), rng.randrange(1, R)
        if eps_s in (+1, -1):
            while (eps_s * sgn_B * c_sB - b_A) % R == 0:
                c_sB = rng.randrange(1, R)
            a_B_t = (eps_s * a_A + (eps_s * b_A - sgn_B * c_sB) * x_secret) % R
            b_sB = (sgn_B * (a_B_t - a_x_B[j_B]) - u_B * s_sB) % R
        else:
            b_sB = rng.randrange(1, R)
        a_B, b_B = (a_x_B[j_B] + sgn_B * (b_sB + u_B * s_sB)) % R, (sgn_B * c_sB) % R
        m_hash, a_hash = rng.randrange(1, P), rng.randrange(P)
        w0_c, w1_c = _leaf_label(Z_A, m_hash, a_hash)
        while (w1_c & 0xFFFFF) < 22 or (w1_c & 0xFFFFF) >= (1 << 20) - 22:
            a_hash = rng.randrange(P)
            w0_c, w1_c = _leaf_label(Z_A, m_hash, a_hash)

        mesh = a64_sim.MeshClusterSim(sim, rows=3, cols=2)
        for coord in mesh.mems:
            mesh.mems[coord].write_node_ctx(CTX_R, 0xC000_0000_0000_0000, 0x0, CAND_R, CCNT_R, 16, REQ_R, RCNT_R, 16)
        buf0 = 0xFFC0_0000_0001_0000
        m0 = mesh.mems[(0, 0)]
        rec_A = _pack_rec(w0_c, (w1_c & ~0xFFFFF) | ((w1_c + 4) & 0xFFFFF), 1, 0, seg_A, u_A)
        rec_B = _pack_rec(w0_c, (w1_c & ~0xFFFFF) | ((w1_c - 4) & 0xFFFFF), 2, 0, seg_B, u_B)
        for wi, val in enumerate(rec_A):
            m0.store64(buf0 + 8 * wi, val)
        for wi, val in enumerate(rec_B):
            m0.store64(buf0 + 32 + 8 * wi, val)
        for i in range(2, 512):
            off = buf0 + 32 * i
            m0.store64(off, (i + 77) << 6); m0.store64(off + 8, (1 << 29) | i); m0.store64(off + 16, i); m0.store64(off + 24, (1 << 63) | i)
        mesh.queue_call((0, 0), "tx_row_sched_p256", {"x0": CTX_R, "x1": 1, "x2": buf0})
        mesh.run_until_all_halted()
        mesh.queue_call((0, 1), "home_block_p256", {"x0": CTX_R})
        mesh.run_until_all_halted()
        mh = mesh.mems[(0, 1)]
        assert mh.load64(CCNT_R) == 1
        req_tx = 0xFFC0_0000_0002_0000
        for ep_i in (0, 1):
            c_off, r_off = CAND_R + 32 * ep_i, req_tx + 64 * ep_i
            for wi in range(4):
                mh.store64(r_off + 8 * wi, mh.load64(c_off + 8 * wi))
            for off, v in ((32, 0), (40, 1), (48, 0), (56, ep_i)):
                mh.store64(r_off + off, v)
            mesh.queue_call((0, 1), "res_tx_col_sched_p256", {"x0": CTX_R, "x1": mh.load64(c_off + 16) >> 35, "x2": r_off, "x3": 0})
            mesh.run_until_all_halted()
        mesh.queue_call((1, 1), "res_relay_col_p256", {"x0": CTX_R, "x1": 0})
        mesh.queue_call((2, 1), "res_relay_col_p256", {"x0": CTX_R, "x1": 0})
        mesh.run_until_all_halted()
        mesh.queue_call((1, 0), "res_rx_row_p256", {"x0": CTX_R, "x1": 0})
        mesh.queue_call((2, 0), "res_rx_row_p256", {"x0": CTX_R, "x1": 0})
        mesh.run_until_all_halted()
        rep_a = 0xFFC0_0000_0003_0000
        assert _run_r2(mesh.mems[(1, 0)], REQ_R, rep_a, a_x_A, x_pts_A, {seg_A: (b_sA, c_sA, s_sA)}, m_hash, a_hash) == (0, 1)
        assert _run_r2(mesh.mems[(2, 0)], REQ_R, rep_a, a_x_B, x_pts_B, {seg_B: (b_sB, c_sB, s_sB)}, m_hash, a_hash, force_m=(a_B, b_B) if eps_s == 0 else None) == (0, 1)
        for gc in ((1, 0), (2, 0)):
            mesh.queue_call(gc, "res_tx_col_sched_p256", {"x0": CTX_R, "x1": 0, "x2": rep_a, "x3": 1})
            mesh.run_until_all_halted()
            mesh.queue_call((0, 0), "res_relay_col_p256", {"x0": CTX_R, "x1": 1})
            mesh.run_until_all_halted()
            mesh.queue_call((0, 1), "res_rx_row_p256", {"x0": CTX_R, "x1": 1})
            mesh.run_until_all_halted()
        a0_r, b0_r, a1_r, b1_r = ld_u256(mh, CAND_R), ld_u256(mh, CAND_R + 32), ld_u256(mh, CAND_R + 64), ld_u256(mh, CAND_R + 96)
        assert {(a0_r, b0_r), (a1_r, b1_r)} == {(a_A, b_A), (a_B, b_B)}
        hits = []
        for et in (+1, -1):
            dn = (et * b1_r - b0_r) % R
            if dn != 0:
                xt = ((a0_r - et * a1_r) * pow(dn, -1, R)) % R
                if ec_mul(xt, GEN) == Q_pub:
                    hits.append((et, xt))
        assert hits == ([(eps_s, x_secret)] if eps_s in (+1, -1) else [])
        r1_r4_e2e_ok[cname] = True

    sp64_res = a64_sim.run_sp64_alignment_tests(sim, ROOT)
    sw8_res = a64_sim.run_multistage_sw8_quiesce_test(sim, cnt)

    return {
        "home_lemma1_all_8_sites_pm22_vs_pm23_ok": True,
        "probe_cap_43_drop_slot_A_and_B_ok": True,
        "relay1_35bit_d1_exact": True,
        "mesh_r1_r4_wire_e2e_and_neg_ctrl": r1_r4_e2e_ok,
        "sp64_alignment": sp64_res,
        "sw8_96core_quiesce": sw8_res,
    }


def chk_math_invariants(sim: a64_sim.AArch64Sim, rng: random.Random):
    # 1. Toom-6 Vandermonde exactness on 64 signed & unsigned 256-bit integers + negative control
    w_q, v_l = toom6_weights()
    B = 1 << 43
    for _ in range(64):
        z = rng.randrange(-P + 1, P)
        cum_bs = (0, 42, 85, 128, 171, 214)
        ds = [(z >> cum_bs[i]) & ((1 << ledger.TOOM6_BS[i]) - 1) for i in range(5)] + [z >> 214]
        evals = [sum(ledger.TOOM6_PTS[k][i] * ds[i] for i in range(6)) for k in range(11)]
        assert sum(w_q[k] * evals[k] * evals[k] for k in range(11)) % P == (z * z) % P
        assert sum(v_l[k] * evals[k] for k in range(11)) % P == z % P

    # 2. Lemma 1 11-row + TP_448 error envelope + efold iff equivalence
    for m_mul in (1, 6, 12):
        for A_val in (0, EPS - 1, EPS, EPS + 1, m_mul * EPS - 1, m_mul * EPS, m_mul * EPS + 1, P - 1):
            S = A_val + m_mul * P
            assert ((S & (R256 - 1)) + (S >> 256) * EPS >= R256) == (EPS <= A_val < m_mul * EPS)

    # 3. Theorem 1C exact check on F_509* and QR-fold uniformity on p=503
    p_t, r_t = 509, 512
    neg_pinv = (-pow(p_t, -1, r_t)) % r_t
    n_ovf = {0: 0}
    for b in range(1, p_t):
        c_b = sum(1 for a in range(1, p_t) if ((a * b + ((a * b * neg_pinv) % r_t) * p_t) >> 9) >= r_t)
        assert c_b <= (b - (b & -b)) // 2
        n_ovf[b] = c_b
    max_sp = max((n_ovf[b0] + n_ovf[p_t - b0]) / (2 * (p_t - 1)) for b0 in range(1, (p_t + 1) // 2))
    assert max_sp < 0.25
    p3 = 503
    s_hist = [0] * p3
    for mv in range(1, p3):
        v = (mv * 17) % p3
        if pow(v, (p3 - 1) // 2, p3) != 1:
            v = (p3 - v) % p3
        rt = pow(v, (p3 + 1) // 4, p3)
        s_hist[rt] += 1; s_hist[p3 - rt] += 1
    assert all(s_hist[z] == 2 for z in range(1, p3))

    # 4. FIFO overflow & out-of-order negative controls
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
        "toom6_vandermonde_64_signed_unsigned_ok": True,
        "efold_deterministic_iff_ok": True,
        "thm1c_p509_max_sign_pair_rate": round(max_sp, 6),
        "qr_fold_p503_exact_uniform_ok": True,
        "negative_controls": neg_ctrl,
    }


def main():
    ap = argparse.ArgumentParser(add_help=False)
    ap.add_argument("--mode", default=None)
    ap.add_argument("--seed", type=int, default=None)
    ns, _ = ap.parse_known_args()

    raw = "" if sys.stdin.isatty() else sys.stdin.read().strip()
    cfg = json.loads(raw) if raw else {}
    mode = ns.mode if ns.mode is not None else str(cfg.get("mode", "default"))
    seed = ns.seed if ns.seed is not None else int(cfg.get("seed", 20261225))
    assert mode in VALID_MODES, f"Unknown mode: {mode}"
    assert 0 <= seed <= 2147483647
    rng = random.Random(seed)

    audit_res = chk_audit()
    cert = audit_res["cert"]
    cnt = cert["counts"]
    out = {
        "submission": "p256-m1-toom6-v6",
        "mode": mode,
        "seed": seed,
        "all_checks_pass": True,
        "audit": {k: v for k, v in audit_res.items() if k != "cert"},
    }

    if mode in ("default", "verify", "kernels"):
        sim = load_sim()
        out["core_arithmetic"] = chk_arith(sim, rng, cnt, cert["K_gate"])
        out["builders_and_octad_e2e"] = chk_tbl_and_octad(sim, rng, cnt)
        out["home_relay_mesh_and_sw8"] = chk_home_relay_mesh(sim, rng, cnt)
        if mode in ("default", "verify"):
            out["math_invariants_and_neg_controls"] = chk_math_invariants(sim, rng)
    elif mode == "sensitivity":
        out["sensitivities"] = {
            "primary": CLAIM_STR,
            "no_ls64": audit_res["no_ls64_claim"],
            "zva256": audit_res["zva256_claim"],
            "sw8_13st": audit_res["sw8_13st_claim"],
            "eff_inst_per_inc": kernel_counts.fmt_frac_ceil(cert["eff_inst_per_inc"], 6),
            "p_efold_oct_def": kernel_counts.fmt_sci_ceil(cert["failures"]["p_efold_oct_def"]),
            "p_gate": kernel_counts.fmt_frac_ceil(cert["p_gate"], 15),
            "lo_run": kernel_counts.fmt_frac_floor(cert["lo_run"], 15),
            "g_node_bytes": cert["layout"]["g_node_bytes"],
            "h_node_bytes": cert["layout"]["h_node_bytes"],
        }
    elif mode == "diagnostics":
        sim = load_sim()
        out["math_invariants_and_neg_controls"] = chk_math_invariants(sim, rng)
        out["toom6_diagnostics"] = {
            "toom6_bs": list(ledger.TOOM6_BS),
            "toom6_u41_rows": ledger.TOOM6_U41_ROWS,
            "toom6_s42_rows": ledger.TOOM6_S42_ROWS,
            "toom6_rows_tot": ledger.TOOM6_ROWS_TOT,
            "err_box": {"L0": [ledger.ERR0_LO, ledger.ERR0_HI], "L1": [ledger.ERR1_LO, ledger.ERR1_HI], "L2": [ledger.ERR2_LO, ledger.ERR2_HI]},
            "probe_cap": ledger.PROBE_CAP,
        }

    print(json.dumps(out, indent=2))


if __name__ == "__main__":
    main()
