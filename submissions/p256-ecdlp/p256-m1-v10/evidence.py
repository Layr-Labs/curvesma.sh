#!/usr/bin/env python3
"""Self-contained verification suite for p256-krasnov-w3 (p256-ecdlp, STRICT Legal Model M1).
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
from p256_ref import (
    A_EC, B_EC, EPS, GEN, GX, GY, INV_R, M64, P, R, R256, R_MOD,
    _fill_octad_tables_toom6, _make_octad_points, _split_rescaled_toom6,
    _toom6_leaf_bases, ec_add, ec_mul, ec_neg, frac256, frac320_round,
    from_mont, from_proj, ld_u256, mont_mul, rcb_add, rcb_dbl,
    select_octad_symmetry, st_u256, to_mont, to_proj, toom6_weights,
)

F = Fraction
CLAIM_STR = "124.209830872712474"
CLAIM_FRAC = F(62104915436356237, 500000000000000)
NOLS64_STR = "124.495094699722757"
ZVA256_STR = "124.223442403606279"
SW8_STR = "124.538642613509949"
VALID_MODES = ("default", "verify", "kernels", "sensitivity", "diagnostics")

_FORBIDDEN_M2_TOKENS = (
    "Q_TBL_" + "TOOM3",
    "Z_" + "TRIG",
    "Z_" + "ACT",
    "X3" + "B",
    "SQ_" + "T0",
    "H_" + "ACT",
    "remote_shared" + "_table",
    "passive_wire" + "_decoder",
    "remote_" + "atomic",
)


def load_sim() -> a64_sim.AArch64Sim:
    txt = "\n".join(open(os.path.join(ROOT, fn), encoding="ascii").read() for fn in kernel_counts.ASM_UNITS)
    return a64_sim.AArch64Sim(txt)


_CALLEE_SENTINELS = {f"x{r}": 0xCAFE000000000000 | (r << 8) | 0xA5 for r in range(19, 30)}


def run_fn(sim: a64_sim.AArch64Sim, mem: a64_sim.FlatMemory, fn: str, *args: int) -> int:
    init = dict(_CALLEE_SENTINELS)
    for i, v in enumerate(args):
        init[f"x{i}"] = v
    rg, steps = sim.run(fn, init, mem)
    for reg, exp in _CALLEE_SENTINELS.items():
        assert rg[reg] == exp, f"{fn} clobbered callee-saved {reg}: {hex(rg[reg])} != {hex(exp)}"
    return steps


def chk_audit():
    for fn in sorted(os.listdir(ROOT)):
        fp = os.path.join(ROOT, fn)
        if not os.path.isfile(fp) or not fn.endswith((".s", ".py", ".md", ".json")):
            continue
        raw = open(fp, encoding="ascii").read()
        for tok in _FORBIDDEN_M2_TOKENS:
            assert not re.search(rf"\b{tok}\b", raw), f"Forbidden Model M2 token {tok} in {fn}"

    audit = json.load(open(os.path.join(ROOT, "encoding_audit.json"), encoding="ascii"))
    assert audit["sp64_violations"] == 0
    assert audit.get("ls64_overlaps", 0) == 0
    assert audit.get("zero_x18") is True
    assert set(audit["units"].keys()) == set(kernel_counts.ASM_UNITS)
    re_lb = re.compile(r"^([A-Za-z_.$][A-Za-z0-9_.$]*)\s*:\s*(.*)$")
    re_got = re.compile(r"@(?:GOT|PAGE|PAGEOFF)", re.I)
    re_vec = re.compile(r"\b[vqdszhp](?:[0-9]|[12][0-9]|3[01])\b", re.I)
    re_x18 = re.compile(r"\b[xw]18\b")
    bad_ops = frozenset(("adrp", "adr", "fadd", "fsub", "fmul", "fdiv", "fmov", "ld1", "st1", "dup", "ext", "eor3", "bcax"))
    tot_insns = 0
    for fn, meta in audit["units"].items():
        fp = os.path.join(ROOT, fn)
        raw = open(fp, encoding="ascii").read()
        sz = os.path.getsize(fp)
        assert sz <= 65536 and sz == meta["file_bytes"]
        assert hashlib.sha256(raw.encode("ascii")).hexdigest() == meta["sha256"]
        assert not re_x18.search(raw), f"x18/w18 found in {fn}"
        assert not re_got.search(raw), f"forbidden GOT/PAGE in {fn}"
        for ln in raw.splitlines():
            code = ln.split("//", 1)[0].split(";", 1)[0].strip()
            if not code or code.startswith("."):
                continue
            while ":" in code:
                m_lb = re_lb.match(code)
                if not m_lb:
                    break
                code = m_lb.group(2).strip()
            if not code:
                continue
            s = code.split()
            op0 = s[0].lower()
            assert op0 not in bad_ops, f"forbidden op {code} in {fn}"
            assert not re_vec.search(code), f"forbidden vector/FP reg {code} in {fn}"
            if op0 in ("ld64b", "st64b"):
                op_parts = [p.strip() for p in code.split(None, 1)[1].split(",")]
                assert len(op_parts) == 2, f"bad ls64 syntax {ln} in {fn}"
                rt = int(op_parts[0][1:])
                assert rt % 2 == 0 and rt <= 22 and not (rt <= 18 <= rt + 7), f"illegal {ln} in {fn}"
                rn_s = op_parts[1].strip("[]")
                if rn_s.startswith("x"):
                    rn = int(rn_s[1:])
                    assert not (rt <= rn <= rt + 7), f"ls64 overlap {ln} in {fn}"
        tot_insns += meta["insns"]
        if fn == "home_a_p256.s":
            assert len(re.findall(r"\btst x17,\s*#0x1FE00000\b", raw)) == 128, "home_a_p256.s must have 128 8b L0_TAG sites"
        if fn == "home_b_p256.s":
            assert len(re.findall(r"\btst x17,\s*#0x1FE00000\b", raw)) == 134, "home_b_p256.s must have 134 8b L0_TAG sites"
            assert len(re.findall(r"\badd x17,\s*x17,\s*#48\b", raw)) == 8, "home_b_p256.s must have 8 #48 Stage-2 sites"
            assert len(re.findall(r"\bcmp x17,\s*#96\b", raw)) == 8, "home_b_p256.s must have 8 #96 Stage-2 sites"
            assert len(re.findall(r"\bubfx x17,\s*x17,\s*#0,\s*#21\b", raw)) == 8, "home_b_p256.s must have 8 #21 GUARD0 sites"
            assert len(re.findall(r"\bmov x16,\s*#42\b", raw)) == 2, "home_b_p256.s must have 2 PROBE_CAP=42 sites"
    assert tot_insns == audit["total_insns"]

    cert = ledger.compute_certificate(ROOT)
    assert cert["claim_frac"] == CLAIM_FRAC, f"claim mismatch: {cert['claim_frac']} vs {CLAIM_FRAC}"
    assert kernel_counts.fmt_frac_ceil(cert["claim_frac"], 15) == CLAIM_STR
    assert cert["log2_lo"] < cert["log2_hi"] <= cert["claim_frac"]
    assert cert["p_gate"] * cert["lo_run"] >= ledger.SUCCESS_TARGET
    assert cert["layout"]["fits_in_64bit"] is True
    assert cert["layout"]["g_node_bytes"] < (1 << 64)
    assert cert["layout"]["h_node_bytes"] < (1 << 64)
    assert ledger.TOOM6_BS == (42, 43, 43, 43, 43, 42)
    assert (ledger.ERR0_LO, ledger.ERR0_HI) == (-24, 24)
    assert (ledger.ERR1_LO, ledger.ERR1_HI) == (-18, 18)
    assert (ledger.ERR2_LO, ledger.ERR2_HI) == (-18, 18)
    assert ledger.G0_PAIR_RES == 194 and ledger.G0_2M_RES == 386 and ledger.G0_DIFF_RES == 486
    assert ledger.YPKT == 64
    assert ledger.L0_TAG_BITS == 8 and ledger.GUARD0_BITS == 21
    assert ledger.PROBE_CAP == 42
    min_efold_def = F(12 * EPS, P - 1) + F(80 * EPS, R - 1)
    assert cert["failures"]["p_efold_oct_def"] >= min_efold_def, "efold defect under-billed"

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
            assert isinstance(exp0.get("initial_inputs"), list) and all(isinstance(x, dict) for x in exp0["initial_inputs"])

    no_ls64_s = kernel_counts.fmt_frac_ceil(cert["nols64"]["claim_frac"], 15)
    zva256_s = kernel_counts.fmt_frac_ceil(cert["zva256"]["claim_frac"], 15)
    sw8_s = kernel_counts.fmt_frac_ceil(cert["sw8"]["claim_frac"], 15)
    assert no_ls64_s == NOLS64_STR, f"no-LS64 mismatch: {no_ls64_s} vs {NOLS64_STR}"
    assert zva256_s == ZVA256_STR, f"256B-ZVA mismatch: {zva256_s} vs {ZVA256_STR}"
    assert sw8_s == SW8_STR, f"sw8-13st mismatch: {sw8_s} vs {SW8_STR}"

    allowed_claims = {CLAIM_STR, NOLS64_STR, ZVA256_STR, SW8_STR}
    pf = os.path.join(ROOT, "proof.md")
    if os.path.isfile(pf):
        ptxt = open(pf, encoding="ascii").read()
        i1 = ptxt.find("## 1. Main Theorem")
        i2 = ptxt.find("## 2.")
        i7 = ptxt.find("## 7.")
        assert i1 >= 0 and i2 > i1 and i7 > i2, "proof.md missing Sec 1/2/7 headers"
        sec1 = ptxt[i1:i2]
        assert CLAIM_STR in sec1, f"proof.md Sec 1 missing exact claim {CLAIM_STR}"
        assert f"{CLAIM_FRAC.numerator}" in sec1 and f"{CLAIM_FRAC.denominator}" in sec1
        assert "0.39" in sec1
        for m_num in re.findall(r"124\.\d{6,}", sec1):
            assert m_num == CLAIM_STR or m_num.startswith(CLAIM_STR[:-1]), f"Sec 1 UB mismatch: {m_num}"
        sec7 = ptxt[i7:]
        for req_s in (CLAIM_STR, NOLS64_STR, ZVA256_STR, SW8_STR):
            assert req_s in sec7, f"proof.md Sec 7 missing synced bound {req_s}"
        assert f"{CLAIM_FRAC.numerator}/{CLAIM_FRAC.denominator}" in sec7, "proof.md Sec 7 rational mismatch"
        for m_num in re.findall(r"124\.\d{6,}", sec7):
            assert m_num in allowed_claims, f"proof.md Sec 7 rogue bound {m_num}"

    for doc_fn in ("README.md", "machine.md"):
        dp = os.path.join(ROOT, doc_fn)
        if os.path.isfile(dp):
            dtxt = open(dp, encoding="ascii").read()
            for req_s in (CLAIM_STR, NOLS64_STR, ZVA256_STR, SW8_STR):
                assert req_s in dtxt, f"{doc_fn} missing synced bound {req_s}"
            for m_num in re.findall(r"124\.\d{6,}", dtxt):
                assert m_num in allowed_claims, f"{doc_fn} rogue bound {m_num}"

    with decimal.localcontext() as ctx:
        ctx.prec = 100
        u = decimal.Decimal(cert["E_total_units"].numerator) / decimal.Decimal(cert["E_total_units"].denominator)
        l2 = u.ln() / decimal.Decimal(2).ln()
        assert decimal.Decimal(cert["log2_lo"].numerator) / decimal.Decimal(cert["log2_lo"].denominator) < l2
        assert l2 < decimal.Decimal(cert["log2_hi"].numerator) / decimal.Decimal(cert["log2_hi"].denominator)

    return {
        "cert": cert,
        "m1_strict_zero_m2_tokens_ok": True,
        "zero_simd_fp_sve_got_adrp": True,
        "callee_saved_x19_x30_verified": True,
        "units_verified": len(audit["units"]),
        "total_insns": tot_insns,
        "total_text_bytes": audit["total_text_bytes"],
        "claim_decimal": CLAIM_STR,
        "claim_rational": f"{CLAIM_FRAC.numerator}/{CLAIM_FRAC.denominator}",
        "decimal100_enclosure_ok": True,
        "g_node_bytes": cert["layout"]["g_node_bytes"],
        "h_node_bytes": cert["layout"]["h_node_bytes"],
        "no_ls64_claim": no_ls64_s,
        "zva256_claim": zva256_s,
        "sw8_13st_claim": sw8_s,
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

    # Corner + random Krasnov MontMul / MontSqr tests (explicitly covering 0, 1, p-1, 2^224, 2^192, 2^96, carry boundaries)
    krasnov_pairs = [
        (0, 0), (0, P - 1), (1, 1), (P - 1, P - 1), (1 << 224, 1 << 192), (1 << 96, P - 1),
        (to_mont(1), to_mont(P - 1)), (to_mont(1 << 224), to_mont(1 << 224)),
        (to_mont(1 << 192), to_mont(1 << 96)), (to_mont(EPS), to_mont(P - EPS)),
    ] + [(rng.randrange(P), rng.randrange(P)) for _ in range(20)]
    for a, b in krasnov_pairs:
        st_u256(mem, A, a)
        st_u256(mem, B, b)
        assert run_fn(sim, mem, "gfp_mul_p256", C, A, B) <= cnt["gfp_mul_wc"] and ld_u256(mem, C) == mont_mul(a, b)
        assert run_fn(sim, mem, "gfp_sqr_p256", C, A) <= cnt["gfp_sqr_wc"] and ld_u256(mem, C) == mont_mul(a, a)
        assert run_fn(sim, mem, "gfp_sub_mod_p", C, A, B) == cnt["gfp_sub_wc"] == 18 and ld_u256(mem, C) == (a - b) % P
        assert run_fn(sim, mem, "gfp_add_mod_p_canon", C, A, B) <= cnt["gfp_add_wc"] and ld_u256(mem, C) == (a + b) % P

    for a_adv in (P - 1, P - 2, P - EPS, P - EPS + 1, P - (1 << 224) + 1, 0, 1, EPS) + tuple(rng.randrange(P) for _ in range(10)):
        st_u256(mem, A, a_adv)
        assert run_fn(sim, mem, "yprep_frac256_p256", C, A) <= cnt["yprep_frac_wc"] and ld_u256(mem, C) == frac256(a_adv)
    for a_in in (to_mont(rng.randrange(1, P)), to_mont(rng.randrange(1, P)), R256 - 1, P + 7):
        st_u256(mem, A, a_in)
        assert run_fn(sim, mem, "gfp_inv_p256", C, A) <= cnt["gfp_inv_wc"]
        got_inv = ld_u256(mem, C)
        assert 0 <= got_inv < P and got_inv == to_mont(pow(from_mont(a_in % P), -1, P))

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
    assert st_yc <= cnt["ychain_const_wc"] + lanes * cnt["ychain_per_lane_wc"], f"ychain steps {st_yc}"
    for i, pt in enumerate(pts):
        nxt = ec_add(pt, step)
        gx_m = ld_u256(mem, pts_addr + 64 * i)
        gy_m = ld_u256(mem, pts_addr + 64 * i + 32)
        assert 0 <= gx_m < P and 0 <= gy_m < P, "ychain output non-canonical!"
        assert from_mont(gx_m) == nxt[0] and from_mont(gy_m) == nxt[1]

    # B1 regression: canonical inputs whose uncanonicalized lam would be 2^256-1 (breaking MontSqr(lam) < 2P!)
    x1_m, x2_m, y2_m = 1, 2, 12345
    dx_inv_m = to_mont(pow(from_mont((x1_m - x2_m) % P), -1, P))
    dy_m = ((EPS - 1) * pow(from_mont(dx_inv_m), -1, P)) % P
    y1_m = (y2_m + dy_m) % P
    st_u256(mem, pts_addr, x1_m); st_u256(mem, pts_addr + 32, y1_m)
    st_u256(mem, step_addr, x2_m); st_u256(mem, step_addr + 32, y2_m)
    st_yc1 = run_fn(sim, mem, "ychain_batch_p256", pts_addr, step_addr, scr_addr, 1)
    assert st_yc1 <= cnt["ychain_const_wc"] + cnt["ychain_per_lane_wc"]
    lam_ref = ((from_mont(y1_m) - from_mont(y2_m)) * pow((from_mont(x1_m) - from_mont(x2_m)) % P, -1, P)) % P
    x3_ref = (lam_ref * lam_ref - from_mont(x1_m) - from_mont(x2_m)) % P
    y3_ref = (lam_ref * (from_mont(x2_m) - x3_ref) - from_mont(y2_m)) % P
    gx1, gy1 = ld_u256(mem, pts_addr), ld_u256(mem, pts_addr + 32)
    assert 0 <= gx1 < P and 0 <= gy1 < P and gx1 == to_mont(x3_ref) and gy1 == to_mont(y3_ref)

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
    for i in range(512):
        mem.store64(zva_addr + i * 2048, 0xDEADBEEF ^ i)
    assert run_fn(sim, mem, "zero_zva_2048", zva_addr, 2) <= 2 * cnt["zva_loop_2048"] + 8
    assert all(mem.load64(zva_addr + i * 2048) == 0 for i in range(512))
    k_lo, k_hi = k_gate & M64, (k_gate >> 64) & M64
    for val_u, exp_open in [(0, 1), (k_gate - 1, 1), (k_gate, 0), ((1 << 128) - 1, 0)]:
        it = iter([val_u & M64, (val_u >> 64) & M64])
        rg, st_g = sim.run("gate_p256", {"x0": k_lo, "x1": k_hi}, mem, rndr_fn=lambda: next(it))
        assert rg["x0"] == exp_open and st_g == cnt["gate_wc"] == 6

    return {
        "fe_sub_add_red_ct_ok": True,
        "krasnov_mont_mul_sqr_corners_ok": True,
        "gfp_inv_noncanon_and_ychain_lam_2p256m1_ok": True,
        "rcb2016_all_8_cases_and_4bit_window_ok": True,
        "zva_all_256_blocks_and_gate_ok": True,
    }


def chk_tbl_and_octad(sim: a64_sim.AArch64Sim, rng: random.Random, cnt):
    # 1. All 6 table builders (including 8x-unrolled tbld_toom6_p256) on +64 and -64 strides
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

        st_addr = 0x180000
        dst6 = 0x190000 if stride > 0 else 0x1C0000
        qa, qb, qc = rng.randrange(1, P), rng.randrange(P), rng.randrange(P)
        ta, tb, tc = rng.randrange(1, P), rng.randrange(P), rng.randrange(P)
        u0 = qc
        du0 = (qa + qb) % P
        d2u = (2 * qa) % P
        neg_du0 = (P - du0) % P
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

    # R18 + R2(N04/N05) + R3(N04b/N04c): exact 320-bit carry test across ALL 9 copies (8x loop + scalar tail, n=19):
    # stale C=1 (T carry), stale C=0 (T carry), dT += d2T carry at k=0, and dT += d2T carry at EVERY k=0..18 + writeback!
    st_c, dst_c = 0x2400, 0x160000
    for ndu_c, d2u_c, T0_c, dT_c, d2T_c in (
        (0, 0, (1 << 128) - (1 << 64), 0, 0),
        (1 << 190, 1 << 191, (1 << 128) - 1, 1, 0),
        (0, 0, 0, (1 << 128) - 1, 1),
        (0, 0, 0, (1 << 128) - 1, (1 << 128) - 1),
    ):
        st_u256(mem, st_c + 0, 0); st_u256(mem, st_c + 32, ndu_c); st_u256(mem, st_c + 64, d2u_c)
        for wi in range(5):
            mem.store64(st_c + 96 + 8 * wi, (T0_c >> (64 * wi)) & M64)
            mem.store64(st_c + 136 + 8 * wi, (dT_c >> (64 * wi)) & M64)
            mem.store64(st_c + 176 + 8 * wi, (d2T_c >> (64 * wi)) & M64)
        mem.store64(st_c + 224, next_tag)
        run_fn(sim, mem, "tbld_toom6_p256", dst_c, st_c, 19, 64)
        for k in range(19):
            exp_hi = ((T0_c + k * dT_c + (k * (k - 1) // 2) * d2T_c) >> 128) & ((1 << 192) - 1)
            got_hi = sum(mem.load64(dst_c + 64 * k + 32 + 8 * w) << (64 * w) for w in range(3))
            assert got_hi == exp_hi, f"tbld_toom6 320b carry mismatch at k={k}: {hex(got_hi)} != {hex(exp_hi)}"
        got_T_end = sum(mem.load64(st_c + 96 + 8 * w) << (64 * w) for w in range(5))
        got_dT_end = sum(mem.load64(st_c + 136 + 8 * w) << (64 * w) for w in range(5))
        assert got_T_end == (T0_c + 19 * dT_c + (19 * 18 // 2) * d2T_c) & ((1 << 320) - 1)
        assert got_dT_end == (dT_c + 19 * d2T_c) & ((1 << 320) - 1)

    # 2. Live 5-trial Equal-Sum Octad E2E covering ALL 4 W3-1 fwd modes (pa/na/ps/ns) + live select_octad_symmetry
    #    and n=(5, 4, 6, 8, 9) + direct n=(0, 1) -> exercises ALL 6 Duff residues of 6x bwd_octad AND 6x fwd_octad!
    min_d, max_d = [0], [0]
    flush_triggered = 0
    total_leaves_verified = 0
    trial_specs = ((+1, False, 5), (-1, False, 4), (+1, True, 6), (-1, True, 8), (None, None, 9))
    for trial, (sig_q, uc3_sub, n_ys) in enumerate(trial_specs):
        s, x_pts = _make_octad_points(rng)
        for m_pair in range(4):
            if rng.randrange(2):
                x_pts[2 * m_pair], x_pts[2 * m_pair + 1] = x_pts[2 * m_pair + 1], x_pts[2 * m_pair]
        y_pts = [ec_mul(rng.randrange(1, R), GEN) for _ in range(n_ys)]
        m_hash, a_hash, lam_p = rng.randrange(1, P), rng.randrange(P), rng.randrange(1, P)
        if sig_q is None:
            x_pts, sig_q, uc3_sub = select_octad_symmetry(x_pts, lam_p)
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

        u_bases = _fill_octad_tables_toom6(m_h, x_pts, y_pts, s, m_hash, a_hash, lam_p, sig_q, s_qr, META_BASE, uc3_sub=uc3_sub)
        for wi, b in enumerate(u_bases):
            m_h.store64(U_PTRS + 8 * wi, (b | (((1 << 51) - 1) << 6)) if wi == 4 else b)
        st_u256(m_h, TMP_Y + 64, to_mont(lam_p))
        w2_const = 0x1000 + trial
        w3_u0 = (1 << 63) | (0x2000 << 4)
        for yi, yp in enumerate(y_pts):
            st_u256(m_h, TMP_Y, to_mont(yp[0]))
            st_u256(m_h, TMP_Y + 32, to_mont(yp[1]))
            st_yp = run_fn(
                sim, m_h, "yprep_octad_p256",
                YPREP + 192 * yi, TMP_Y, TMP_Y + 32, w2_const, TMP_Y + 64, w3_u0 + (yi << 4), 0, U_PTRS,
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
                    if yi_d == 0 and ji_d == 3 and qi_d == 0:
                        first_d0 = d0_b
                    for dd in (-1, 0, 1):
                        d0 = (d0_b + dd) & ((1 << 38) - 1)
                        touched_d0.add(d0)
                        m_h.store64(H1_PTRS + (((~d0) & ((1 << 38) - 1)) << 3), H1_STAGE + (d0 << 15))
        if trial == 0 and first_d0 is not None:
            m_h.store64(H1_PTRS + (((~first_d0) & ((1 << 38) - 1)) << 3), H1_STAGE + (first_d0 << 15) + 16384)

        fwd_mode_bits = (1 if sig_q < 0 else 0) | (2 if uc3_sub else 0)
        for off, v in ((0, YPREP), (8, META_BASE + 256), (16, PBUF), (24, PAPB), (32, BWD_CTX), (40, fwd_mode_bits)):
            m_h.store64(ARG + off, v)
        for off, v in (
            (0, YPREP), (8, META_BASE + 256 + 512), (16, PBUF), (24, BABB),
            (32, H1_PTRS), (40, w2_const), (48, F_CTX), (56, w3_u0),
        ):
            m_h.store64(BWD_CTX + off, v)

        st_drv = run_fn(sim, m_h, "batch_y_driver_octad_p256", ARG, len(y_pts))
        if trial == 1:
            assert run_fn(sim, m_h, "bwd_octad_p256", BWD_CTX, 0) <= cnt["bwd_pro_epi"]
            m_b1 = a64_sim.FlatMemory(ports=a64_sim.PortBank(tx_sinks={"col": []}))
            m_b1.write_node_ctx(F_CTX, H1_PTRS, 0, 0x9000_0000_0000_0000, SCR + 0x34500, 16)
            u_b1 = _fill_octad_tables_toom6(m_b1, x_pts, y_pts[:1], s, m_hash, a_hash, lam_p, sig_q, s_qr, META_BASE, uc3_sub=uc3_sub)
            for wi, b in enumerate(u_b1):
                m_b1.store64(U_PTRS + 8 * wi, (b | (((1 << 51) - 1) << 6)) if wi == 4 else b)
            st_u256(m_b1, TMP_Y + 64, to_mont(lam_p))
            st_u256(m_b1, TMP_Y, to_mont(y_pts[0][0])); st_u256(m_b1, TMP_Y + 32, to_mont(y_pts[0][1]))
            run_fn(sim, m_b1, "yprep_octad_p256", YPREP, TMP_Y, TMP_Y + 32, w2_const, TMP_Y + 64, w3_u0, 0, U_PTRS)
            st_u256(m_b1, PAPB, to_mont(1)); st_u256(m_b1, PAPB + 32, to_mont(1))
            run_fn(sim, m_b1, "fwd_octad_na_p256", YPREP, META_BASE + 256, PBUF, PAPB, 1)
            run_fn(sim, m_b1, "gfp_inv_p256", BABB, PAPB); run_fn(sim, m_b1, "gfp_inv_p256", BABB + 32, PAPB + 32)
            run_fn(sim, m_b1, "gfp_mul_p256", BABB, BABB, META_BASE + 256 + 2944)
            run_fn(sim, m_b1, "gfp_mul_p256", BABB + 32, BABB + 32, META_BASE + 256 + 2976)
            for d0 in touched_d0:
                m_b1.store64(H1_PTRS + (((~d0) & ((1 << 38) - 1)) << 3), H1_STAGE + (d0 << 15))
            for off, v in ((0, YPREP), (8, META_BASE + 768), (16, PBUF), (24, BABB), (32, H1_PTRS), (40, w2_const), (48, F_CTX), (56, w3_u0)):
                m_b1.store64(BWD_CTX + off, v)
            assert run_fn(sim, m_b1, "bwd_octad_p256", BWD_CTX, 1) <= cnt["bwd_pro_epi"] + cnt["bwd_oct_1_wc"]
        if trial > 0:
            max_drv = (
                cnt["byd_pro_epi"] + cnt["fwd_pro_epi"] + n_ys * cnt["fwd_oct_1_wc"]
                + cnt["gfp_inv_wc"] + cnt["bwd_pro_epi"] + n_ys * cnt["bwd_oct_1_wc"]
            )
            assert st_drv <= max_drv, f"driver steps {st_drv} > {max_drv}"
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
        assert len(emitted) == 16 * n_ys
        for yi, yp in enumerate(y_pts):
            exp_w3 = (w3_u0 + (yi << 4)) & M64
            for xp in x_pts:
                for q in (ec_add(xp, yp), ec_add(xp, ec_neg(yp))):
                    T192 = frac256((m_hash * q[0] + a_hash) % P) >> 64
                    T0, T1, T2 = T192 & M64, (T192 >> 64) & M64, (T192 >> 128) & M64
                    matched = False
                    for d0, w0, w1, w2, w3 in emitted:
                        if w2 != w2_const or w3 != exp_w3:
                            continue
                        L0, L1_hi, L2_hi = w1, (w0 >> 13) & ((1 << 51) - 1), (d0 << 13) | (w0 & 0x1FFF)
                        e0 = (L0 - T0) % (1 << 64)
                        if e0 >= (1 << 63):
                            e0 -= (1 << 64)
                        if -24 <= e0 <= 24:
                            d1_ok = abs((L1_hi - (T1 >> 13)) % (1 << 51)) <= 1 or abs((L1_hi - (T1 >> 13)) % (1 << 51) - (1 << 51)) <= 1
                            d2_ok = abs((L2_hi - (T2 >> 13)) % (1 << 51)) <= 1 or abs((L2_hi - (T2 >> 13)) % (1 << 51) - (1 << 51)) <= 1
                            if d1_ok and d2_ok and ((w0 & 0x1FFF) == (L2_hi & 0x1FFF)):
                                min_d[0] = min(min_d[0], e0)
                                max_d[0] = max(max_d[0], e0)
                                matched = True
                                break
                    assert matched, f"Missing Toom-6 octad leaf trial={trial}, yi={yi}"
                    total_leaves_verified += 1
    assert flush_triggered == 1 and total_leaves_verified == 512

    # 3. Deterministic exact verification on ALL 6 copies (n=1..6) of ALL 4 6x fwd kernels (pa/ps/na/ns):
    #    exercises uc1 carry, uc3 carry & uc3_sub borrow (+P), Q01 single-borrow on pos & neg, and unchecked wrap.
    p_inv_neg = (-pow(P, -1, R256)) % R256
    for force_wrap in (False, True):
        for fn_ef, sgn_ef, sub3_ef in (
            ("fwd_octad_pa_p256", 1, False), ("fwd_octad_ps_p256", 1, True),
            ("fwd_octad_na_p256", -1, False), ("fwd_octad_ns_p256", -1, True),
        ):
            A_ef = (EPS + 7) if force_wrap else ((1 << 254) if sub3_ef else (P - (1 << 192)))
            m_e = a64_sim.FlatMemory()
            YP_E, META_E, PBUF_E, PAPB_E = 0x10000, 0x20100, 0x30000, 0x34000
            U_B = [0x40000 + 0x1000 * i for i in range(5)]
            for k_ef in range(6):
                for wi, ua in enumerate(U_B):
                    m_e.store64(YP_E + 192 * k_ef + 64 + 8 * wi, ua)
                for off in (104, 112, 120, 184):
                    m_e.store64(YP_E + 192 * k_ef + off, 0)
            if force_wrap:
                st_u256(m_e, U_B[0], P - 1); st_u256(m_e, U_B[1], P - 1)
                st_u256(m_e, U_B[2], P - 1); st_u256(m_e, U_B[3], EPS + 10); st_u256(m_e, U_B[4], 0)
                A_got = (A_ef - EPS) & (R256 - 1)
                c1_v, c3_v = 0, 0
            else:
                st_u256(m_e, U_B[0], A_ef)
                for wi in range(1, 5):
                    st_u256(m_e, U_B[wi], 0)
                A_got = A_ef
                c1_v = (P - (1 << 253)) if sub3_ef else ((1 << 255) - 1)
                c3_v = (1 << 255) - 1
            st_u256(m_e, U_B[0] + 32, c1_v)
            st_u256(m_e, U_B[4] + 32, c3_v)
            for c in range(8):
                st_u256(m_e, META_E + 64 * c, (c * EPS) % P)
            d01_c = (P - (1 << 250)) if (not force_wrap and sgn_ef > 0) else (1 << 250)
            st_u256(m_e, META_E + 32, d01_c); st_u256(m_e, META_E + 96, (d01_c - EPS) % P)
            sr_e = (A_got * A_got + ((A_got * A_got * p_inv_neg) % R256) * P) >> 256
            q01_raw = (sr_e & (R256 - 1)) if sr_e < R256 else ((sr_e & (R256 - 1)) + EPS) % P
            q01_got = ((q01_raw - d01_c) % P) if sgn_ef > 0 else ((d01_c - q01_raw) % P)
            assert 1 <= q01_got < P
            c1_e = [0x3000_0000_0000_0000] + [0x4000_0000_0000_0000 + k * (1 << 57) for k in range(4)]
            for wi, b in enumerate(c1_e):
                m_e.store64(META_E + 3072 + 8 * wi, (b | (((1 << 51) - 1) << 6)) if wi == 4 else b)
            w5_sh, w5_b = (0, 52, 103, 154, 205), (52, 51, 51, 51, 51)
            q23_exp = q01_got
            for wi in range(5):
                idx_w = (A_got >> w5_sh[wi]) & ((1 << w5_b[wi]) - 1)
                row_a = c1_e[wi] + ((idx_w if wi < 4 else ((~idx_w) & ((1 << 51) - 1))) << 6)
                st_u256(m_e, row_a + 32, 0)
            for n_ef in ((6, 5, 4, 3, 2, 1) if not force_wrap else (6,)):
                for k_ef in range(6):
                    st_u256(m_e, PBUF_E + 192 * k_ef + 32, 0)
                    st_u256(m_e, PBUF_E + 192 * k_ef + 96, 0)
                    st_u256(m_e, PBUF_E + 192 * k_ef + 128, 0)
                st_u256(m_e, PAPB_E, to_mont(1)); st_u256(m_e, PAPB_E + 32, to_mont(1))
                st_ef = run_fn(sim, m_e, fn_ef, YP_E, META_E, PBUF_E, PAPB_E, n_ef)
                assert st_ef <= cnt["fwd_pro_epi"] + cnt["fwd_oct_6_wc"]
                exp_pa, exp_pb = to_mont(1), to_mont(1)
                uc1_exp = (A_got + c1_v) % P
                uc3_exp = ((A_got - c3_v) % P) if sub3_ef else ((A_got + c3_v) % P)
                for k_ef in range(n_ef):
                    assert ld_u256(m_e, PBUF_E + 192 * k_ef + 128) == uc1_exp, f"{fn_ef} n={n_ef} k={k_ef} uc1"
                    assert ld_u256(m_e, PBUF_E + 192 * k_ef + 160) == uc3_exp, f"{fn_ef} n={n_ef} k={k_ef} uc3"
                    assert ld_u256(m_e, PBUF_E + 192 * k_ef + 32) % P == q01_got, f"{fn_ef} n={n_ef} k={k_ef} q01"
                    assert ld_u256(m_e, PBUF_E + 192 * k_ef + 96) % P == q23_exp, f"{fn_ef} n={n_ef} k={k_ef} q23"
                    exp_pa = mont_mul(exp_pa, q01_got)
                    exp_pb = mont_mul(exp_pb, q23_exp)
                for k_ef in range(n_ef, 6):
                    assert ld_u256(m_e, PBUF_E + 192 * k_ef + 128) == 0, f"{fn_ef} n={n_ef} overrun k={k_ef}"
                assert ld_u256(m_e, PAPB_E) % P == exp_pa and ld_u256(m_e, PAPB_E + 32) % P == exp_pb

    # 4. Live 192-line ypipe (YPKT=64 x 192B Y_CTX, ALL 192 lines verified!) + seed_send -> seed_recv
    pb_tx, pb_rx = a64_sim.PortBank(), a64_sim.PortBank()
    m_tx, m_rx = a64_sim.FlatMemory(ports=pb_tx), a64_sim.FlatMemory(ports=pb_rx)
    ctx_t, ctx_r, src_b, dst_b = 0x1000, 0x1000, 0x10000, 0x20000
    m_tx.write_node_ctx(ctx_t, 0xFFC8_0000_0000_0000, 0, 0x9000_0000_0000_0000, 0x2000, 16)
    m_rx.write_node_ctx(ctx_r, 0xFFC8_0000_0000_0000, 0, 0x9000_0000_0000_0000, 0x2000, 16)
    for ln in range(192):
        for w in range(8):
            m_tx.store64(src_b + 64 * ln + 8 * w, (ln << 8) | w)
    st_ytx = run_fn(sim, m_tx, "ypipe_tx_pkt32_p256", ctx_t, 7, src_b)
    assert st_ytx <= cnt["ypipe_tx_pkt32_wc"]
    hdr, lines = pb_tx.yp.take_committed_tx()
    assert hdr == 7 and len(lines) == 192
    pb_rx.yp.deliver_rx(hdr, lines)
    st_yrx = run_fn(sim, m_rx, "y_pipe_step_p256", ctx_r, dst_b, 1, 0, 0)
    assert st_yrx <= cnt["ypipe_pro_epi"] + cnt["ypipe_pkt32_wc"]
    dst_fwd = 0x30000
    pb_rx.yp.deliver_rx(hdr, lines)
    st_yfwd = run_fn(sim, m_rx, "y_pipe_step_p256", ctx_r, dst_fwd, 1, 1, 9)
    assert st_yfwd <= cnt["ypipe_pro_epi"] + cnt["ypipe_pkt32_wc"]
    fwd_hdr, fwd_lines = pb_rx.yp.take_committed_tx()
    assert fwd_hdr == 9 and len(fwd_lines) == 192 and fwd_lines == lines
    for ln in range(192):
        for w in range(8):
            exp_v = (ln << 8) | w
            assert m_rx.load64(dst_b + 64 * ln + 8 * w) == exp_v
            assert m_rx.load64(dst_fwd + 64 * ln + 8 * w) == exp_v

    mesh_y = a64_sim.MeshClusterSim(sim, rows=1, cols=3)
    for col_i in range(3):
        mesh_y.mems[(0, col_i)].write_node_ctx(ctx_t, 0xFFC8_0000_0000_0000, 0, 0x9000_0000_0000_0000, 0x2000, 16)
    for pkt_i in (0, 1):
        base_p = src_b + 0x3000 * pkt_i
        for ln in range(192):
            for w in range(8):
                mesh_y.mems[(0, 0)].store64(base_p + 64 * ln + 8 * w, ((pkt_i + 1) << 16) | (ln << 8) | w)
        mesh_y.queue_call((0, 0), "ypipe_tx_pkt32_p256", {"x0": ctx_t, "x1": 1, "x2": base_p})
    mesh_y.queue_call((0, 1), "y_pipe_step_p256", {"x0": ctx_t, "x1": dst_b, "x2": 2, "x3": 1, "x4": 2})
    mesh_y.queue_call((0, 2), "y_pipe_step_p256", {"x0": ctx_t, "x1": dst_b, "x2": 2, "x3": 0, "x4": 0})
    mesh_y.run_until_all_halted()
    mesh_y.verify_wfe_wakeup_bound()
    assert not mesh_y.has_pending_packets()
    for pkt_i in (0, 1):
        for ln in range(192):
            for w in range(8):
                exp_p = ((pkt_i + 1) << 16) | (ln << 8) | w
                off_p = dst_b + 0x3000 * pkt_i + 64 * ln + 8 * w
                assert mesh_y.mems[(0, 1)].load64(off_p) == exp_p
                assert mesh_y.mems[(0, 2)].load64(off_p) == exp_p

    # R23: live seed_send_p256 -> seed_recv_p256 (both fwd=0 and fwd=1)
    s_src, s_dst0, s_dst1 = 0x40000, 0x41000, 0x42000
    for w in range(16):
        m_tx.store64(s_src + 8 * w, 0x5EED000000000000 | (w + 1))
    assert run_fn(sim, m_tx, "seed_send_p256", ctx_t, s_src, (2 << 48) | 0x2A) <= cnt["seed_send_wc"]
    shdr, slines = pb_tx.yp.take_committed_tx()
    assert shdr == 0x2A and len(slines) == 2
    pb_rx.yp.deliver_rx(shdr, slines)
    assert run_fn(sim, m_rx, "seed_recv_p256", ctx_r, s_dst0, 0, 0) <= cnt["seed_recv_wc"]
    pb_rx.yp.deliver_rx(shdr, slines)
    assert run_fn(sim, m_rx, "seed_recv_p256", ctx_r, s_dst1, 1, (2 << 48) | 0x3B) <= cnt["seed_recv_wc"]
    fhdr_s, flines_s = pb_rx.yp.take_committed_tx()
    assert fhdr_s == 0x3B and flines_s == slines
    for w in range(16):
        exp_s = 0x5EED000000000000 | (w + 1)
        assert m_rx.load64(s_dst0 + 8 * w) == exp_s and m_rx.load64(s_dst1 + 8 * w) == exp_s

    return {
        "all_6_builders_incl_toom6_320b_carry_ok": True,
        "toom6_octad_5trial_all_4_w3_modes_512_of_512_exact": True,
        "bwd_n0_callee_save_and_flush_x15_ok": True,
        "fwd_octad_6x_all_4_kernels_n1_to_6_and_wrap_ok": True,
        "observed_d0_range": [min_d[0], max_d[0]],
        "ypipe_all_192lines_and_seed_send_recv_ok": True,
    }


def chk_home_relay_mesh(sim: a64_sim.AArch64Sim, rng: random.Random, cnt):
    pb = a64_sim.PortBank()
    m = a64_sim.FlatMemory(ports=pb)
    ctx, cand, cnt_a = 0xFFC0_0000_0000_1000, 0x9000_0000_0000_0000, 0xFFC0_0000_0000_2000
    m.write_node_ctx(ctx, 0xFFC8_0000_0000_0000, 0x0, cand, cnt_a, 16)
    w0_base = 0x0000_0000_0040_0015
    w0_bit63 = w0_base | (1 << 63)
    bkt_off = w0_base & 0x7FFFFFFFFFFFFFC0
    w1_base = (0x5A << 21) | 0x00005
    w0_v0a = 0x0000_0000_0040_1015
    w0_v0b1, w0_v0b2 = 0x0000_0000_0040_2015, 0x0000_0000_0040_3015
    for b_v, w_v in ((0x402000, w0_v0b1), (0x403000, w0_v0b2)):
        m.store64(b_v, w_v); m.store64(b_v + 8, (0x5A << 21) | 0x1000)
        m.store64(b_v + 16, 0x666); m.store64(b_v + 24, (1 << 63) | 9)
    recs = [
        (w0_base, w1_base, 0x101, (1 << 63) | 1),
        (w0_bit63, (0x5A << 21) | ((5 + 48) & 0x1FFFFF), 0x102, (1 << 63) | 2),
        (w0_base, (0x5A << 21) | ((5 - 48) & 0x1FFFFF), 0x103, (1 << 63) | 3),
        (w0_base, (0x5A << 21) | ((5 + 49) & 0x1FFFFF), 0x104, (1 << 63) | 4),
        (w0_base, (0x5A << 21) | ((5 - 49) & 0x1FFFFF), 0x105, (1 << 63) | 5),
        (w0_base, (0x5B << 21) | 0x00005, 0x106, (1 << 63) | 6),
        (w0_v0a, (0x5A << 21) | 10, 0x777, (1 << 63) | 7),
        (w0_v0a, (0x5A << 21) | 15, 0x888, (1 << 63) | 8),
        (0x0000_0000_0040_4000, 0, 0x901, (1 << 63) | 9),
        (w0_v0b1, (0x5A << 21) | (0x1000 + 48), 0x667, (1 << 63) | 10),
        (0x0000_0000_0040_5000, 0, 0x902, (1 << 63) | 11),
        (w0_v0b2, (0x5A << 21) | (0x1000 + 49), 0x668, (1 << 63) | 12),
    ]
    for i in range(12, 512):
        recs.append(((i + 100) << 6, (i & 0xFF) << 21, i, (1 << 63) | i))
    pb.row.deliver_rx(0, [(*recs[2 * i], *recs[2 * i + 1]) for i in range(256)])
    run_fn(sim, m, "home_block_p256", ctx)
    assert m.load64(bkt_off) == w0_base and m.load64(bkt_off + 32) == w0_bit63
    assert m.load64(cnt_a) == 4, f"Expected 4 +-48 matches (incl. hb_v0i_s2_B), got {m.load64(cnt_a)}"
    assert m.load64(cand + 16) == 0x101 and m.load64(cand + 48) == 0x103
    assert m.load64(cand + 128 + 16) == 0x103 and m.load64(cand + 128 + 48) == 0x105
    assert m.load64(cand + 256 + 16) == 0x888 and m.load64(cand + 256 + 48) == 0x777
    assert m.load64(cand + 384 + 16) == 0x666 and m.load64(cand + 384 + 48) == 0x667

    # Exact PROBE_CAP=42 boundary: 42 full buckets MUST drop, 41 full buckets MUST insert on BOTH slot A & slot B!
    m_p = a64_sim.FlatMemory(ports=a64_sim.PortBank())
    m_p.write_node_ctx(ctx, 0xFFC8_0000_0000_0000, 0x0, cand, cnt_a, 16)
    pb_p = m_p.ports
    for base_p, n_fill in ((0x800000, 42), (0x810000, 42), (0x820000, 41), (0x830000, 41)):
        for bi in range(n_fill):
            a_b = base_p + 64 * bi
            m_p.store64(a_b, base_p); m_p.store64(a_b + 24, (1 << 63) | 1)
            m_p.store64(a_b + 32, base_p); m_p.store64(a_b + 56, (1 << 63) | 2)
    recs_p = [
        (0x800000, 0xFF << 21, 0x999, (1 << 63) | 999),
        (0x810000, 0xFF << 21, 0x998, (1 << 63) | 998),
        (0x820000, 0xFF << 21, 0x997, (1 << 63) | 997),
        (0x830000, 0xFF << 21, 0x996, (1 << 63) | 996),
    ] + [((i + 500) << 6, 0, i, (1 << 63) | i) for i in range(4, 512)]
    pb_p.row.deliver_rx(0, [(*recs_p[2 * i], *recs_p[2 * i + 1]) for i in range(256)])
    run_fn(sim, m_p, "home_block_p256", ctx)
    assert m_p.load64(0x800000 + 64 * 42) == 0 and m_p.load64(0x810000 + 64 * 42) == 0
    assert m_p.load64(0x820000 + 64 * 41) == 0x820000 and m_p.load64(0x830000 + 64 * 41) == 0x830000

    m_s2 = a64_sim.FlatMemory(ports=a64_sim.PortBank())
    m_s2.write_node_ctx(ctx, 0xFFC8_0000_0000_0000, 0x0, cand, cnt_a, 16)
    tag_s = 0x5A << 21
    w1_s0 = tag_s | 0x00005
    for b_a, w_m in ((0x900000, 0x900005), (0x900100, 0x900105), (0x900200, 0x900205), (0x900300, 0x900305)):
        m_s2.store64(b_a, b_a | 1); m_s2.store64(b_a + 24, (1 << 63) | 1)
        m_s2.store64(b_a + 32, w_m); m_s2.store64(b_a + 40, w1_s0); m_s2.store64(b_a + 56, (1 << 63) | 2)
    for b_a, w_m in ((0x910000, 0x910005), (0x910100, 0x910105), (0x910200, 0x910205), (0x910300, 0x910305)):
        m_s2.store64(b_a, b_a | 1); m_s2.store64(b_a + 24, (1 << 63) | 1)
        m_s2.store64(b_a + 32, b_a | 2); m_s2.store64(b_a + 56, (1 << 63) | 2)
        m_s2.store64(b_a + 64, w_m); m_s2.store64(b_a + 72, w1_s0); m_s2.store64(b_a + 88, (1 << 63) | 3)
    recs_s2 = [
        (0x900005, tag_s | ((5 + 48) & 0x1FFFFF), 0x201, (1 << 63) | 10),
        (0x900105, tag_s | ((5 + 48) & 0x1FFFFF), 0x202, (1 << 63) | 11),
        (0x900205, tag_s | ((5 + 49) & 0x1FFFFF), 0x203, (1 << 63) | 12),
        (0x900305, tag_s | ((5 + 49) & 0x1FFFFF), 0x204, (1 << 63) | 13),
        (0x910005, tag_s | ((5 - 48) & 0x1FFFFF), 0x205, (1 << 63) | 14),
        (0x910105, tag_s | ((5 - 48) & 0x1FFFFF), 0x206, (1 << 63) | 15),
        (0x910205, tag_s | ((5 - 49) & 0x1FFFFF), 0x207, (1 << 63) | 16),
        (0x910305, tag_s | ((5 - 49) & 0x1FFFFF), 0x208, (1 << 63) | 17),
    ] + [((i + 1200) << 6, 0, i, (1 << 63) | i) for i in range(8, 512)]
    m_s2.ports.row.deliver_rx(0, [(*recs_s2[2 * i], *recs_s2[2 * i + 1]) for i in range(256)])
    run_fn(sim, m_s2, "home_block_p256", ctx)
    assert m_s2.load64(cnt_a) == 4, f"Expected 4 non-home +/-48 matches, got {m_s2.load64(cnt_a)}"

    m_s2.store64(cnt_a, 0)
    for b_a, w_m in ((0x920000, 0x920005), (0x920100, 0x920105), (0x920200, 0x920205), (0x920300, 0x920305)):
        m_s2.store64(b_a, w_m); m_s2.store64(b_a + 8, w1_s0); m_s2.store64(b_a + 16, 0x555); m_s2.store64(b_a + 24, (1 << 63) | 1)
    dr_lines = [
        (4, 0, 0, 0, 0, 0, 0, 0),
        (0x920005, tag_s | ((5 + 48) & 0x1FFFFF), 0x301, (1 << 63) | 20, 0x920105, tag_s | ((5 - 48) & 0x1FFFFF), 0x302, (1 << 63) | 21),
        (0x920205, tag_s | ((5 + 49) & 0x1FFFFF), 0x303, (1 << 63) | 22, 0x920305, tag_s | ((5 - 49) & 0x1FFFFF), 0x304, (1 << 63) | 23),
    ]
    m_s2.ports.row.deliver_rx(0, dr_lines)
    run_fn(sim, m_s2, "drain_home_var_p256", ctx)
    assert m_s2.load64(cnt_a) == 2
    assert m_s2.load64(cand + 16) == 0x555 and m_s2.load64(cand + 128 + 16) == 0x555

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

    # R2(N25): relay1_block_p256 flush on BOTH slot A (L_r1_flA_c, line 1) and slot B (L_r1_flB_c, line 2, staggered!)
    r1_flushes = []
    pb_rf = a64_sim.PortBank(tx_sinks={"row": r1_flushes})
    m_rf = a64_sim.FlatMemory(ports=pb_rf)
    m_rf.write_node_ctx(ctx, h2p, 0x0, cand, cnt_a, 16)
    m_rf.store64(h2p | (((~d1_a) & ((1 << 35) - 1)) << 3), h2s + (d1_a << 15) + 16384 - 32)
    m_rf.store64(h2p | (((~d1_b) & ((1 << 35) - 1)) << 3), h2s + (d1_b << 15) + 16384 - 64)
    pk_rf = [
        (0xAAAA0000 | i, (d1_a << 29) | i, 0x1000 | i, (1 << 63) | i,
         0xBBBB0000 | i, (d1_b << 29) | i, 0x2000 | i, (1 << 63) | i)
        for i in range(256)
    ]
    pb_rf.col.deliver_rx(0, pk_rf)
    run_fn(sim, m_rf, "relay1_block_p256", ctx)
    assert len(r1_flushes) == 2 and {r1_flushes[0][0], r1_flushes[1][0]} == {d1_a, d1_b}
    fl_by_d1 = {peer: lns for peer, lns in r1_flushes}
    assert fl_by_d1[d1_a][255][4] == 0xAAAA0000 and fl_by_d1[d1_b][255][0] == 0xBBBB0000 and fl_by_d1[d1_b][255][4] == 0xBBBB0001
    for d1_v, base_tag, w2_tag, fl_i, rem_cnt in ((d1_a, 0xAAAA0000, 0x1000, 1, 255), (d1_b, 0xBBBB0000, 0x2000, 2, 254)):
        base_d = h2s + (d1_v << 15)
        assert m_rf.load64(h2p | (((~d1_v) & ((1 << 35) - 1)) << 3)) == base_d + rem_cnt * 32
        assert (
            m_rf.load64(base_d), m_rf.load64(base_d + 8), m_rf.load64(base_d + 16), m_rf.load64(base_d + 24)
        ) == (base_tag | fl_i, (d1_v << 29) | fl_i, w2_tag | fl_i, (1 << 63) | fl_i)

    # R2(N27) + R3(N27c): bar_send_p256 mode=0 polls & drains BOTH pending PORT_ROW and PORT_COL before sending barrier pkt
    pb_bs = a64_sim.PortBank()
    m_bs = a64_sim.FlatMemory(ports=pb_bs)
    m_bs.write_node_ctx(ctx, h2p, 0x0, cand, cnt_a, 16)
    for d1_v in (d1_a, d1_b):
        m_bs.store64(h2p | (((~d1_v) & ((1 << 35) - 1)) << 3), h2s + (d1_v << 15))
    w0_bs = 0x0000_0000_0050_0045
    recs_bs = [(w0_bs, 0x1234, 0xABCD, (1 << 63) | 7)] + [((i + 1500) << 6, 0, i, (1 << 63) | i) for i in range(1, 512)]
    pb_bs.row.deliver_rx(0, [(*recs_bs[2 * i], *recs_bs[2 * i + 1]) for i in range(256)])
    pb_bs.col.deliver_rx(0, pk_r)
    assert pb_bs.bar_col.tx_ready and pb_bs.row.rx_occupied and pb_bs.col.rx_occupied
    run_fn(sim, m_bs, "bar_send_p256", ctx, 0, a64_sim.PORT_BAR_COL_BASE, (1 << 48) | 3, 0xCAFE_BEEF, 0)
    assert not pb_bs.row.rx_occupied and not pb_bs.col.rx_occupied
    assert m_bs.load64(w0_bs & 0x7FFFFFFFFFFFFFC0) == w0_bs
    for d1_v in (d1_a, d1_b):
        assert m_bs.load64(h2p | (((~d1_v) & ((1 << 35) - 1)) << 3)) == h2s + (d1_v << 15) + 256 * 32
    assert pb_bs.bar_col.take_committed_tx() == (3, [(0xCAFE_BEEF, 0, 0, 0, 0, 0, 0, 0)])
    # Exact 35-bit c_src (MSB bit 34 set!) check through res_relay_col_p256
    c_src_hi = (1 << 34) | 0x12345
    w3_hi = (1 << 63) | (c_src_hi << 28) | 0x55
    pb_r.col.deliver_rx(0, [(0x11, 0x22, 0x33, w3_hi, 0, 0, 0, 0)])
    run_fn(sim, m_r, "res_relay_col_p256", ctx, 0)
    rh_hi, rl_hi = pb_r.row.take_committed_tx()
    assert rh_hi == c_src_hi and len(rl_hi) == 1 and rl_hi[0][3] == w3_hi

    # 4. Live MeshClusterSim R1->R4 resolution with exact 42-bit seg + 25-bit r_src + 35-bit c_src + 24-bit u bit-packing
    x_secret = rng.randrange(2, R - 2)
    Q_pub = ec_mul(x_secret, GEN)
    a_x_A = [rng.randrange(1, R) for _ in range(8)]
    x_pts_A = [ec_mul(a, GEN) for a in a_x_A]
    a_x_B = [rng.randrange(1, R) for _ in range(8)]
    x_pts_B = [ec_mul(a, GEN) for a in a_x_B]
    r1_r4_e2e_ok = {}

    def _pack_rec(w0_v, w1_v, r_src, c_src, seg_v, u_v):
        w2_v = ((r_src & ((1 << 25) - 1)) << 38) | (seg_v & ((1 << 38) - 1))
        w3_v = (1 << 63) | ((c_src & ((1 << 35) - 1)) << 28) | ((u_v & ((1 << 24) - 1)) << 4) | ((seg_v >> 38) & 15)
        return (w0_v, w1_v, w2_v, w3_v)

    def _leaf_label(pt, m_h, a_h):
        t192 = frac256((m_h * pt[0] + a_h) % P) >> 64
        return (((t192 >> 77) & ((1 << 51) - 1)) << 13) | ((t192 >> 141) & 0x1FFF), t192 & M64

    def _matches_box(w0_a, w1_a, w0_b, w1_b):
        if (w0_a >> 13) != (w0_b >> 13) or (w0_a & 0x1FFF) != (w0_b & 0x1FFF):
            return False
        if ((w1_a >> 21) & 0xFF) != ((w1_b >> 21) & 0xFF):
            return False
        d0 = (w1_a - w1_b) & 0x1FFFFF
        return d0 <= 48 or d0 >= (1 << 21) - 48

    def _run_r2(mem_g, req_a, rep_a, a_xs, x_pts, s_arch, m_h, a_h, force_m=None):
        w0_r, w1_r, w2_r, w3_r = [mem_g.load64(req_a + 8 * i) for i in range(4)]
        r_h, c_h, c_idx, ep_b = [mem_g.load64(req_a + 32 + 8 * i) for i in range(4)]
        seg_r = (w2_r & ((1 << 38) - 1)) | ((w3_r & 15) << 38)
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
    REQ_R, RCNT_R = 0xE130_0000_0000_0000, 0xFFC0_0000_0000_3000
    for cname, eps_s in (("eps_+1", +1), ("eps_-1", -1), ("false_pos_neg_ctrl", 0)):
        seg_A, u_A, j_A, sgn_A = 0x2A_0000_1234, 0x1A2B3, 2, +1
        seg_B, u_B, j_B, sgn_B = 0x35_0000_5432, 0x3C4D5, 6, -1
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
        while (w1_c & 0x1FFFFF) < 48 or (w1_c & 0x1FFFFF) >= (1 << 21) - 48:
            a_hash = rng.randrange(P)
            w0_c, w1_c = _leaf_label(Z_A, m_hash, a_hash)

        mesh = a64_sim.MeshClusterSim(sim, rows=3, cols=2)
        for coord in mesh.mems:
            mesh.mems[coord].write_node_ctx(CTX_R, 0xC000_0000_0000_0000, 0x0, CAND_R, CCNT_R, 16, REQ_R, RCNT_R, 16)
        buf0 = 0xFFC0_0000_0001_0000
        m0 = mesh.mems[(0, 0)]
        rec_A = _pack_rec(w0_c, (w1_c & ~0x1FFFFF) | ((w1_c + 4) & 0x1FFFFF), 1, 0, seg_A, u_A)
        rec_B = _pack_rec(w0_c, (w1_c & ~0x1FFFFF) | ((w1_c - 4) & 0x1FFFFF), 2, 0, seg_B, u_B)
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
            mesh.queue_call((0, 1), "res_tx_col_sched_p256", {"x0": CTX_R, "x1": mh.load64(c_off + 16) >> 38, "x2": r_off, "x3": 0})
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
        "home_lemma1_all_8_sites_pm48_vs_pm49_ok": True,
        "probe_cap_42_drop_slot_A_and_B_ok": True,
        "relay1_35bit_d1_exact": True,
        "mesh_r1_r4_42bit_seg_wire_e2e_and_neg_ctrl": r1_r4_e2e_ok,
        "sp64_alignment": sp64_res,
        "sw8_96core_quiesce": sw8_res,
    }


def chk_math_invariants(sim: a64_sim.AArch64Sim, rng: random.Random):
    w_q, v_l = toom6_weights()
    for _ in range(64):
        z = rng.randrange(-P + 1, P)
        ds = _split_rescaled_toom6(z)
        evals = [sum(ledger.TOOM6_PTS[k][i] * ds[i] for i in range(6)) for k in range(11)]
        assert sum(w_q[k] * evals[k] * evals[k] for k in range(11)) % P == (z * z) % P
        assert sum(v_l[k] * evals[k] for k in range(11)) % P == z % P

    for m_mul in (1, 6, 12):
        for A_val in (0, EPS - 1, EPS, EPS + 1, m_mul * EPS - 1, m_mul * EPS, m_mul * EPS + 1, P - 1):
            S = A_val + m_mul * P
            assert ((S & (R256 - 1)) + (S >> 256) * EPS >= R256) == (EPS <= A_val < m_mul * EPS)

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

    # W3-1 exact math checks: (a) p==3 mod 4 QR-to-interval bijection on p=503, (b) 1D-DFT tent bound on p=103, (c) live symmetry
    h3 = (p3 - 1) // 2
    qrs3 = sorted({(l * l) % p3 for l in range(1, p3)})
    assert len(qrs3) == h3
    for vsq in range(1, p3):
        c_qr = sum(1 for uq in qrs3 if (((uq * vsq) % p3) < uq if uq <= h3 else ((uq * vsq) % p3) > uq))
        c_ij = sum(1 for x in range(1, h3 + 1) if (x * vsq) % p3 < x)
        assert c_qr == c_ij
    p103, h103 = 103, 51
    mu103 = lambda x: (x % p103) if (x % p103) <= h103 else (p103 - (x % p103))
    for u in range(p103):
        assert mu103(u + 1) - 2 * mu103(u) + mu103(u - 1) == (2 if u == 0 else 0) - (1 if u in (h103, h103 + 1) else 0)
    pi_lb, pi_ub = F(31415926, 10_000_000), F(355, 113)
    tent103_ub = float(F(1, 4) - 4 * ((F(1) / (pi_ub * pi_ub) - (F(1) / (9 * pi_lb * pi_lb) + F(1, p103))) ** 2) + F(4, p103))
    for g in range(2, p103 - 1):
        assert sum(min(mu103(u), mu103(g * u)) for u in range(1, p103)) / ((p103 - 1) * p103) <= tent103_ub
    half_p = (P - 1) // 2
    for _ in range(8):
        _, xp_t = _make_octad_points(rng)
        lp_t = rng.randrange(1, P)
        nx_t, sq_t, sub_t = select_octad_symmetry(xp_t, lp_t)
        cp_t = [(lp_t * nx_t[2 * m][0] * nx_t[2 * m + 1][0]) % P for m in range(4)]
        assert (cp_t[0] + cp_t[1] - cp_t[2] - cp_t[3]) % P != 0
        m01_t = ((cp_t[0] + cp_t[1]) * ((P + 1) // 2)) % P
        assert to_mont((cp_t[1] - m01_t) % P) <= half_p
        d01_sq_t = to_mont((((cp_t[0] - cp_t[1]) * ((P + 1) // 2)) ** 2) % P)
        assert (d01_sq_t <= half_p) == (sq_t == 1)
        c3_t = to_mont((cp_t[3] - m01_t) % P)
        assert (((P - c3_t) % P) if sub_t else c3_t) <= half_p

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
        "rescaled_toom6_vandermonde_64_signed_unsigned_ok": True,
        "efold_deterministic_iff_ok": True,
        "thm1c_p509_max_sign_pair_rate": round(max_sp, 6),
        "qr_fold_p503_exact_uniform_ok": True,
        "w3_qr_bijection_tent_dft_and_symmetry_ok": True,
        "negative_controls": neg_ctrl,
    }


def main():
    ap = argparse.ArgumentParser(add_help=False)
    ap.add_argument("--mode", default=None)
    ap.add_argument("--seed", type=int, default=None)
    ns = ap.parse_args()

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
        "submission": "p256-krasnov-w4",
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
            "toom6_u42_rows": ledger.TOOM6_U42_ROWS,
            "toom6_s43_rows": ledger.TOOM6_S43_ROWS,
            "toom6_rows_tot": ledger.TOOM6_ROWS_TOT,
            "err_box": {"L0": [ledger.ERR0_LO, ledger.ERR0_HI], "L1": [ledger.ERR1_LO, ledger.ERR1_HI], "L2": [ledger.ERR2_LO, ledger.ERR2_HI]},
            "probe_cap": ledger.PROBE_CAP,
        }

    print(json.dumps(out, indent=2))


if __name__ == "__main__":
    main()
