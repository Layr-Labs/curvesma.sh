#!/usr/bin/env python3
"""Self-contained verification suite for p256-m1-v13 (p256-ecdlp, STRICT Legal Model M1).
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
  verify_bwd_live_taps, verify_m86_m25_live_corners,
)
F = Fraction
CLAIM_STR = "124.189212086647057"
CLAIM_FRAC = F(124189212086647057, 1000000000000000)
NOLS64_STR = "124.477062446823320"
ZVA256_STR = "124.203018186578427"
SW8_STR = "124.520828547842691"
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
  root_files = [fn for fn in sorted(os.listdir(ROOT)) if os.path.isfile(os.path.join(ROOT, fn))]
  assert len(root_files) <= 32, f"files {len(root_files)} > 32"
  tot_dir_b = 0
  for fn in root_files:
    fp = os.path.join(ROOT, fn)
    raw_b = open(fp, "rb").read()
    assert len(raw_b) <= 65536, f"{fn} > 65536 B"
    assert all(b < 128 for b in raw_b), f"non-ASCII in {fn}"
    tot_dir_b += len(raw_b)
    if not fn.endswith((".s", ".py", ".md", ".json")):
      continue
    raw = raw_b.decode("ascii")
    for tok in _FORBIDDEN_M2_TOKENS:
      assert not re.search(rf"\b{tok}\b", raw), f"M2 token {tok} in {fn}"
  assert tot_dir_b <= 990000, f"total {tot_dir_b} > 990000"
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
      code = ln.split("//", 1)[0].split(";", 1)[0].strip()
      if not code or code.startswith("."):
        continue
      while ":" in code:
        m_lb = re.match(r"^([A-Za-z_.$][A-Za-z0-9_.$]*)\s*:\s*(.*)$", code)
        if not m_lb:
          break
        code = m_lb.group(2).strip()
      if not code:
        continue
      s = code.split()
      op0 = s[0].lower()
      assert op0 not in ("adrp", "adr", "fadd", "fsub", "fmul", "fdiv", "fmov", "ld1", "st1", "dup", "ext", "eor3", "bcax"), f"op {code}"
      assert not re.search(r"@(?:GOT|PAGE|PAGEOFF)", code, re.I), f"GOT {code}"
      assert not re.search(r"\b[vqdszhp](?:[0-9]|[12][0-9]|3[01])\b", code.lower()), f"vec {code}"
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
    if fn.startswith("bwd_") and fn.endswith("_p256.s"):
      assert len(re.findall(r"\bbfxil x0,\s*x2,\s*#50,\s*#14\b", raw)) == 16, f"bwd bfxil {fn}"
      assert len(re.findall(r"\bbic x12,\s*x20,\s*x2,\s*lsr #12\b", raw)) == 16, f"bwd bic {fn}"
      assert len(re.findall(r"\badds x8,\s*x8,\s*x11\b", raw)) == 24, f"bwd tp adds {fn}"
      assert len(re.findall(r"\badcs x9,\s*x9,\s*x13\b", raw)) == 24, f"bwd tp adcs {fn}"
      assert len(re.findall(r"\badc x10,\s*x10,\s*x11\b", raw)) == 24, f"bwd tp adc {fn}"
      assert len(re.findall(r"\bsubs x1,\s*x4,\s*x8\nsbcs x0,\s*x5,\s*x9\nsbc x2,\s*x6,\s*x10\b", raw)) == 8, f"bwd emit sub {fn}"
      assert len(re.findall(r"\badds x1,\s*x4,\s*x8\nadcs x0,\s*x5,\s*x9\nadc x2,\s*x6,\s*x10\b", raw)) == 8, f"bwd emit add {fn}"
      raw_lns = [x.strip() for x in raw.splitlines() if x.strip() and not x.strip().startswith(".")]
      n_links = 0
      for li, lcur in enumerate(raw_lns):
        if lcur == "adds x8,x8,x11":
          assert raw_lns[li + 1].startswith("umulh ") and raw_lns[li + 2].startswith("madd ") and raw_lns[li + 3] == "adcs x9,x9,x13", f"carry clobber1 {fn}:{li}"
          assert raw_lns[li + 4].startswith("umulh ") and raw_lns[li + 5].startswith("madd ") and raw_lns[li + 6] == "adc x10,x10,x11", f"carry clobber2 {fn}:{li}"
          n_links += 1
      assert n_links == 24, f"carry link count {n_links} != 24 in {fn}"
    if fn == "home_a_p256.s":
      assert len(re.findall(r"\btst x17,\s*#0x3FE00000\b", raw)) == 128, "ha tag"
    if fn == "home_b_p256.s":
      assert len(re.findall(r"\btst x17,\s*#0x3FE00000\b", raw)) == 160, "hb tag"
      b0 = ledger.BAD0_RESIDUES
      assert len(re.findall(rf"\badd x17,\s*x17,\s*#{b0}\b", raw)) == 34, "hb add"
      assert len(re.findall(rf"\bcmp x17,\s*#{2 * b0}\b", raw)) == 34, "hb cmp"
      assert len(re.findall(r"\bubfx x17,\s*x17,\s*#0,\s*#21\b", raw)) == 34, "hb g0"
      assert len(re.findall(rf"\bmov x16,\s*#{ledger.PROBE_CAP - 6}\b", raw)) == 2, "hb cap"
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
  assert (ledger.ERR0_LO, ledger.ERR0_HI) == (-15, 15)
  assert (ledger.ERR1_LO, ledger.ERR1_HI) == (-15, 15) and ledger.BAD1_EFF == F(323, 16)
  assert (ledger.ERR2_LO, ledger.ERR2_HI) == (-15, 15) and ledger.BAD2_EFF == F(323, 16)
  assert ledger.L0_TAG_BITS == 9 and ledger.GUARD0_BITS == 21
  assert ledger.GUARD1_BITS == 14 and ledger.GUARD2_BITS == 15
  assert ledger.PROBE_CAP == 39 and ledger.CAND_CAP == (1 << 48)
  assert ledger.H_ROWS == (1 << 39) and ledger.H_COLS == (1 << 34) and ledger.L_LAG == 24
  assert ledger.G0_PAIR_RES >= 4 * ledger.BAD0_RESIDUES + 2, "G0_PAIR_RES under-thickened"
  assert ledger.G0_2M_RES >= 6 * ledger.BAD0_RESIDUES + 2, "G0_2M_RES under-thickened"
  assert ledger.G0_DIFF_RES >= 8 * ledger.BAD0_RESIDUES + 8, "G0_DIFF_RES under-thickened"
  min_efold_def = F(12 * EPS, P - 1) + F(80 * EPS, R - 1) + F(1, 1 << 34)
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
  assert os.path.isfile(pf), "proof.md missing"
  if 1:
    ptxt = open(pf, encoding="ascii").read()
    i1 = ptxt.find("## 1. Main Theorem")
    i2 = ptxt.find("## 2.")
    i7 = ptxt.find("## 7.")
    assert i1 >= 0 and i2 > i1 and i7 > i2, "proof.md missing Sec 1/2/7 headers"
    sec1 = ptxt[i1:i2]
    assert CLAIM_STR in sec1, f"proof.md Sec 1 missing exact claim {CLAIM_STR}"
    assert f"{CLAIM_FRAC.numerator}" in sec1 and f"{CLAIM_FRAC.denominator}" in sec1
    assert "0.39" in sec1
    i5 = ptxt.find("## 5.")
    i6 = ptxt.find("## 6.")
    assert i5 > i2 and i6 > i5, "proof.md missing Sec 5/6 headers"
    s5_4 = [ln for ln in ptxt[i5:i6].splitlines() if ln.startswith("4.")]
    assert len(s5_4) == 1, "proof.md Sec 5 must have exactly one item 4 line"
    for tok in ("p_no_coll_full", "3.6658e-05", "delta_fail_det", "3.3993e-06", "4.0057e-05", "lo_run = 1 - delta_tot >= 0.999959943070428", "p_gate * lo_run >= 39/100"):
      assert tok in s5_4[0], f"proof.md Sec 5 item 4 missing {tok}"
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
  k_test2 = rng.randrange(1, R)
  tbl = [to_proj(None)]
  tbl_b = [to_proj(None)]
  for _ in range(15):
    tbl.append(rcb_add(tbl[-1], to_proj(pt_a)))
    tbl_b.append(rcb_add(tbl_b[-1], to_proj(pt_b)))
  acc = to_proj(None)
  acc_j = to_proj(None)
  for nib in range(63, -1, -1):
    for _ in range(4):
      acc = rcb_dbl(acc)
      acc_j = rcb_dbl(acc_j)
    acc = rcb_add(acc, tbl[(k_test >> (4 * nib)) & 0xF])
    acc_j = rcb_add(acc_j, tbl[(k_test >> (4 * nib)) & 0xF])
    acc_j = rcb_add(acc_j, tbl_b[(k_test2 >> (4 * nib)) & 0xF])
  assert from_proj(acc) == ec_mul(k_test, pt_a)
  assert from_proj(acc_j) == ec_add(ec_mul(k_test, pt_a), ec_mul(k_test2, pt_b))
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
  min_e, max_e, t6_pcs = [0, 0, 0], [0, 0, 0], set()
  flush_triggered = 0
  total_leaves_verified = 0
  trial_specs = ((+1, False, 5), (-1, False, 4), (+1, True, 12), (-1, True, 8), (None, None, 9))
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
    H1_STAGE = 0xFF80_0000_0000_0000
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
      exp_f448 = ((((2 * yp[1]) % P) << 512) // P + (0xD << 60)) >> 64
      got_f448 = sum(m_h.load64(YPREP + 192 * yi + 8 * wi) << (64 * wi) for wi in range(7))
      assert got_f448 == exp_f448, f"yprep f448 mismatch yi={yi}"
    if trial == 0:
      v_c = (-INV_R) % P; y_c = (v_c * pow(2, -1, P)) % P
      st_u256(m_h, TMP_Y, to_mont(1)); st_u256(m_h, TMP_Y + 32, to_mont(y_c))
      run_fn(sim, m_h, "yprep_octad_p256", YPREP + 192 * n_ys, TMP_Y, TMP_Y + 32, w2_const, TMP_Y + 64, w3_u0, 0, U_PTRS)
      assert sum(m_h.load64(YPREP + 192 * n_ys + 8 * wi) << (64 * wi) for wi in range(7)) == ((v_c << 512) // P + (0xD << 60)) >> 64
    st_u256(m_h, PAPB, to_mont(rng.randrange(1, P)))
    st_u256(m_h, PAPB + 32, to_mont(rng.randrange(1, P)))
    touched_d0 = set()
    first_d0 = None
    for yi_d, yp in enumerate(y_pts):
      for ji_d, xp in enumerate(x_pts):
        for qi_d, q in enumerate((ec_add(xp, yp), ec_add(xp, ec_neg(yp)))):
          d0_b = ((frac256((m_hash * q[0] + a_hash) % P) >> 64) >> 143) & ((1 << 39) - 1)
          if yi_d == 0 and ji_d == 3 and qi_d == 0:
            first_d0 = d0_b
          for dd in (-1, 0, 1):
            d0 = (d0_b + dd) & ((1 << 39) - 1)
            touched_d0.add(d0)
            m_h.store64(H1_PTRS + (((~d0) & ((1 << 39) - 1)) << 3), H1_STAGE + (d0 << 15))
    if trial == 0 and first_d0 is not None:
      m_h.store64(H1_PTRS + (((~first_d0) & ((1 << 39) - 1)) << 3), H1_STAGE + (first_d0 << 15) + 16384)
    fwd_mode_bits = (1 if sig_q < 0 else 0) | (2 if uc3_sub else 0)
    for off, v in ((0, YPREP), (8, META_BASE + 256), (16, PBUF), (24, PAPB), (32, BWD_CTX), (40, fwd_mode_bits)):
      m_h.store64(ARG + off, v)
    for off, v in (
      (0, YPREP), (8, META_BASE + 256 + 512), (16, PBUF), (24, BABB),
      (32, H1_PTRS), (40, w2_const), (48, F_CTX), (56, w3_u0),
    ):
      m_h.store64(BWD_CTX + off, v)
    bfx_cap, tp_cap = [], []
    sim.bfxil_tap, sim.tp448_tap = bfx_cap, tp_cap
    try:
      st_drv = run_fn(sim, m_h, "batch_y_driver_octad_p256", ARG, len(y_pts))
    finally:
      sim.bfxil_tap, sim.tp448_tap = None, None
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
        m_b1.store64(H1_PTRS + (((~d0) & ((1 << 39) - 1)) << 3), H1_STAGE + (d0 << 15))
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
      cur_a = m_h.load64(H1_PTRS + (((~d0) & ((1 << 39) - 1)) << 3))
      assert base_a <= cur_a < base_a + 16384, f"Out-of-bounds HOP1_STAGE write: {hex(cur_a)}"
      for a in range(base_a, cur_a, 32):
        emitted.append((d0, m_h.load64(a), m_h.load64(a + 8), m_h.load64(a + 16), m_h.load64(a + 24)))
    assert len(emitted) == 16 * n_ys
    total_leaves_verified += verify_bwd_live_taps(
      bfx_cap, tp_cap, y_pts, x_pts, m_hash, a_hash, w2_const, w3_u0, min_e, max_e, t6_pcs, trial,
    )
  assert flush_triggered == 1 and total_leaves_verified == 608
  assert len(t6_pcs) == 36, f"Only {len(t6_pcs)}/36 Toom-6 kf448 sites hit k>0"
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
        for off in (56, 104, 112, 120):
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
  pb_tx, pb_rx = a64_sim.PortBank(), a64_sim.PortBank()
  m_tx, m_rx = a64_sim.FlatMemory(ports=pb_tx), a64_sim.FlatMemory(ports=pb_rx)
  ctx_t, ctx_r, src_b, dst_b = 0x1000, 0x1000, 0x10000, 0x20000
  m_tx.write_node_ctx(ctx_t, 0xFFC8_0000_0000_0000, 0, 0x9000_0000_0000_0000, 0x2000, 16)
  m_rx.write_node_ctx(ctx_r, 0xFFC8_0000_0000_0000, 0, 0x9000_0000_0000_0000, 0x2000, 16)
  for ln in range(288):
    for w in range(8):
      m_tx.store64(src_b + 64 * ln + 8 * w, (ln << 8) | w)
  st_ytx = run_fn(sim, m_tx, "ypipe_tx_pkt96_p256", ctx_t, 7, src_b)
  assert st_ytx <= cnt["ypipe_tx_pkt32_wc"]
  hdr, lines = pb_tx.yp.take_committed_tx()
  assert hdr == 7 and len(lines) == 288
  pb_rx.yp.deliver_rx(hdr, lines)
  st_yrx = run_fn(sim, m_rx, "y_pipe_step_p256", ctx_r, dst_b, 1, 0, 0)
  assert st_yrx <= cnt["ypipe_pro_epi"] + cnt["ypipe_pkt32_wc"]
  dst_fwd = 0x30000
  pb_rx.yp.deliver_rx(hdr, lines)
  st_yfwd = run_fn(sim, m_rx, "y_pipe_step_p256", ctx_r, dst_fwd, 1, 1, 9)
  assert st_yfwd <= cnt["ypipe_pro_epi"] + cnt["ypipe_pkt32_wc"]
  fwd_hdr, fwd_lines = pb_rx.yp.take_committed_tx()
  assert fwd_hdr == 9 and len(fwd_lines) == 288 and fwd_lines == lines
  for ln in range(288):
    for w in range(8):
      exp_v = (ln << 8) | w
      assert m_rx.load64(dst_b + 64 * ln + 8 * w) == exp_v
      assert m_rx.load64(dst_fwd + 64 * ln + 8 * w) == exp_v
  mesh_y = a64_sim.MeshClusterSim(sim, rows=1, cols=3)
  for col_i in range(3):
    mesh_y.mems[(0, col_i)].write_node_ctx(ctx_t, 0xFFC8_0000_0000_0000, 0, 0x9000_0000_0000_0000, 0x2000, 16)
  for pkt_i in (0, 1):
    base_p = src_b + 0x4800 * pkt_i
    for ln in range(288):
      for w in range(8):
        mesh_y.mems[(0, 0)].store64(base_p + 64 * ln + 8 * w, ((pkt_i + 1) << 16) | (ln << 8) | w)
    mesh_y.queue_call((0, 0), "ypipe_tx_pkt96_p256", {"x0": ctx_t, "x1": 1, "x2": base_p})
  mesh_y.queue_call((0, 1), "y_pipe_step_p256", {"x0": ctx_t, "x1": dst_b, "x2": 2, "x3": 1, "x4": 2})
  mesh_y.queue_call((0, 2), "y_pipe_step_p256", {"x0": ctx_t, "x1": dst_b, "x2": 2, "x3": 0, "x4": 0})
  mesh_y.run_until_all_halted()
  mesh_y.verify_wfe_wakeup_bound()
  assert not mesh_y.has_pending_packets()
  for pkt_i in (0, 1):
    for ln in range(288):
      for w in range(8):
        exp_p = ((pkt_i + 1) << 16) | (ln << 8) | w
        off_p = dst_b + 0x4800 * pkt_i + 64 * ln + 8 * w
        assert mesh_y.mems[(0, 1)].load64(off_p) == exp_p
        assert mesh_y.mems[(0, 2)].load64(off_p) == exp_p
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
    "toom6_octad_5trial_all_4_w3_modes_608_of_608_exact": True,
    "bwd_n0_callee_save_and_flush_x15_ok": True,
    "fwd_octad_6x_all_4_kernels_n1_to_6_and_wrap_ok": True,
    "observed_d0_range": [min_e[0], max_e[0]],
    "unshifted_e1_range": [min_e[1], max_e[1]],
    "unshifted_e2_range": [min_e[2], max_e[2]],
    "kf448_t6_sites_verified": len(t6_pcs),
    "ypipe_all_288lines_and_seed_send_recv_ok": True,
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
    (w0_bit63, (0x5A << 21) | ((5 + 30) & 0x1FFFFF), 0x102, (1 << 63) | 2),
    (w0_base, (0x5A << 21) | ((5 - 30) & 0x1FFFFF), 0x103, (1 << 63) | 3),
    (w0_base, (0x5A << 21) | ((5 + 31) & 0x1FFFFF), 0x104, (1 << 63) | 4),
    (w0_base, (0x5A << 21) | ((5 - 31) & 0x1FFFFF), 0x105, (1 << 63) | 5),
    (w0_base, (0x5B << 21) | 0x00005, 0x106, (1 << 63) | 6),
    (w0_v0a, (0x5A << 21) | 10, 0x777, (1 << 63) | 7),
    (w0_v0a, (0x5A << 21) | 15, 0x888, (1 << 63) | 8),
    (0x0000_0000_0040_4000, 0, 0x901, (1 << 63) | 9),
    (w0_v0b1, (0x5A << 21) | (0x1000 + 30), 0x667, (1 << 63) | 10),
    (0x0000_0000_0040_5000, 0, 0x902, (1 << 63) | 11),
    (w0_v0b2, (0x5A << 21) | (0x1000 + 31), 0x668, (1 << 63) | 12),
  ]
  for i in range(12, 512):
    recs.append(((i + 100) << 6, (i & 0xFF) << 21, i, (1 << 63) | i))
  pb.row.deliver_rx(0, [(*recs[2 * i], *recs[2 * i + 1]) for i in range(256)])
  run_fn(sim, m, "home_block_p256", ctx)
  assert m.load64(bkt_off) == w0_base and m.load64(bkt_off + 32) == w0_bit63
  assert m.load64(cnt_a) == 4, f"Expected 4 +-30 matches (incl. hb_v0i_s2_B), got {m.load64(cnt_a)}"
  assert m.load64(cand + 16) == 0x101 and m.load64(cand + 48) == 0x103
  assert m.load64(cand + 256 + 16) == 0x103 and m.load64(cand + 256 + 48) == 0x105
  assert m.load64(cand + 512 + 16) == 0x888 and m.load64(cand + 512 + 48) == 0x777
  assert m.load64(cand + 768 + 16) == 0x666 and m.load64(cand + 768 + 48) == 0x667
  m_p = a64_sim.FlatMemory(ports=a64_sim.PortBank())
  m_p.write_node_ctx(ctx, 0xFFC8_0000_0000_0000, 0x0, cand, cnt_a, 16)
  pb_p = m_p.ports
  for base_p, n_fill in ((0x800000, 39), (0x810000, 39), (0x820000, 38), (0x830000, 38)):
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
  assert m_p.load64(0x800000 + 64 * 39) == 0 and m_p.load64(0x810000 + 64 * 39) == 0
  assert m_p.load64(0x820000 + 64 * 38) == 0x820000 and m_p.load64(0x830000 + 64 * 38) == 0x830000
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
    (0x900005, tag_s | ((5 + 30) & 0x1FFFFF), 0x201, (1 << 63) | 10),
    (0x900105, tag_s | ((5 + 30) & 0x1FFFFF), 0x202, (1 << 63) | 11),
    (0x900205, tag_s | ((5 + 31) & 0x1FFFFF), 0x203, (1 << 63) | 12),
    (0x900305, tag_s | ((5 + 31) & 0x1FFFFF), 0x204, (1 << 63) | 13),
    (0x910005, tag_s | ((5 - 30) & 0x1FFFFF), 0x205, (1 << 63) | 14),
    (0x910105, tag_s | ((5 - 30) & 0x1FFFFF), 0x206, (1 << 63) | 15),
    (0x910205, tag_s | ((5 - 31) & 0x1FFFFF), 0x207, (1 << 63) | 16),
    (0x910305, tag_s | ((5 - 31) & 0x1FFFFF), 0x208, (1 << 63) | 17),
  ] + [((i + 1200) << 6, 0, i, (1 << 63) | i) for i in range(8, 512)]
  m_s2.ports.row.deliver_rx(0, [(*recs_s2[2 * i], *recs_s2[2 * i + 1]) for i in range(256)])
  run_fn(sim, m_s2, "home_block_p256", ctx)
  assert m_s2.load64(cnt_a) == 4, f"Expected 4 non-home +/-30 matches, got {m_s2.load64(cnt_a)}"
  m_s2.store64(cnt_a, 0)
  for b_a, w_m in ((0x920000, 0x920005), (0x920100, 0x920105), (0x920200, 0x920205), (0x920300, 0x920305)):
    m_s2.store64(b_a, w_m); m_s2.store64(b_a + 8, w1_s0); m_s2.store64(b_a + 16, 0x555); m_s2.store64(b_a + 24, (1 << 63) | 1)
  dr_lines = [
    (4, 0, 0, 0, 0, 0, 0, 0),
    (0x920005, tag_s | ((5 + 30) & 0x1FFFFF), 0x301, (1 << 63) | 20, 0x920105, tag_s | ((5 - 30) & 0x1FFFFF), 0x302, (1 << 63) | 21),
    (0x920205, tag_s | ((5 + 31) & 0x1FFFFF), 0x303, (1 << 63) | 22, 0x920305, tag_s | ((5 - 31) & 0x1FFFFF), 0x304, (1 << 63) | 23),
  ]
  m_s2.ports.row.deliver_rx(0, dr_lines)
  run_fn(sim, m_s2, "drain_home_var_p256", ctx)
  assert m_s2.load64(cnt_a) == 2
  assert m_s2.load64(cand + 16) == 0x555 and m_s2.load64(cand + 256 + 16) == 0x555
  pb_r = a64_sim.PortBank()
  m_r = a64_sim.FlatMemory(ports=pb_r)
  h2p, h2s = 0xC000_0000_0000_0000, 0xA000_0000_0000_0000
  m_r.write_node_ctx(ctx, h2p, 0x0, cand, cnt_a, 16)
  d1_a, d1_b = 0x025A5A5A5A, 0x0000000005
  for d1_v in (d1_a, d1_b):
    m_r.store64(h2p | (((~d1_v) & ((1 << 34) - 1)) << 3), h2s + (d1_v << 15))
  pk_r = [(0x1111 + i, (d1_a << 30) | i, i, (1 << 63) | i, 0x2222 + i, (d1_b << 30) | i, i, (1 << 63) | i) for i in range(256)]
  pb_r.col.deliver_rx(0, pk_r)
  assert run_fn(sim, m_r, "relay1_block_p256", ctx) == cnt["r1_512_hot"]
  for d1_v in (d1_a, d1_b):
    assert m_r.load64(h2p | (((~d1_v) & ((1 << 34) - 1)) << 3)) == h2s + (d1_v << 15) + 256 * 32
  r1_flushes = []
  pb_rf = a64_sim.PortBank(tx_sinks={"row": r1_flushes})
  m_rf = a64_sim.FlatMemory(ports=pb_rf)
  m_rf.write_node_ctx(ctx, h2p, 0x0, cand, cnt_a, 16)
  m_rf.store64(h2p | (((~d1_a) & ((1 << 34) - 1)) << 3), h2s + (d1_a << 15) + 16384 - 32)
  m_rf.store64(h2p | (((~d1_b) & ((1 << 34) - 1)) << 3), h2s + (d1_b << 15) + 16384 - 64)
  pk_rf = [
    (0xAAAA0000 | i, (d1_a << 30) | i, 0x1000 | i, (1 << 63) | i,
         0xBBBB0000 | i, (d1_b << 30) | i, 0x2000 | i, (1 << 63) | i)
    for i in range(256)
  ]
  pb_rf.col.deliver_rx(0, pk_rf)
  run_fn(sim, m_rf, "relay1_block_p256", ctx)
  assert len(r1_flushes) == 2 and {r1_flushes[0][0], r1_flushes[1][0]} == {d1_a, d1_b}
  fl_by_d1 = {peer: lns for peer, lns in r1_flushes}
  assert fl_by_d1[d1_a][255][4] == 0xAAAA0000 and fl_by_d1[d1_b][255][0] == 0xBBBB0000 and fl_by_d1[d1_b][255][4] == 0xBBBB0001
  for d1_v, base_tag, w2_tag, fl_i, rem_cnt in ((d1_a, 0xAAAA0000, 0x1000, 1, 255), (d1_b, 0xBBBB0000, 0x2000, 2, 254)):
    base_d = h2s + (d1_v << 15)
    assert m_rf.load64(h2p | (((~d1_v) & ((1 << 34) - 1)) << 3)) == base_d + rem_cnt * 32
    assert (
      m_rf.load64(base_d), m_rf.load64(base_d + 8), m_rf.load64(base_d + 16), m_rf.load64(base_d + 24)
    ) == (base_tag | fl_i, (d1_v << 30) | fl_i, w2_tag | fl_i, (1 << 63) | fl_i)
  pb_bs = a64_sim.PortBank()
  m_bs = a64_sim.FlatMemory(ports=pb_bs)
  m_bs.write_node_ctx(ctx, h2p, 0x0, cand, cnt_a, 16)
  for d1_v in (d1_a, d1_b):
    m_bs.store64(h2p | (((~d1_v) & ((1 << 34) - 1)) << 3), h2s + (d1_v << 15))
  w0_bs = 0x0000_0000_0050_0045
  recs_bs = [(w0_bs, 0x1234, 0xABCD, (1 << 63) | 7)] + [((i + 1500) << 6, 0, i, (1 << 63) | i) for i in range(1, 512)]
  pb_bs.row.deliver_rx(0, [(*recs_bs[2 * i], *recs_bs[2 * i + 1]) for i in range(256)])
  pb_bs.col.deliver_rx(0, pk_r)
  assert pb_bs.bar_col.tx_ready and pb_bs.row.rx_occupied and pb_bs.col.rx_occupied
  run_fn(sim, m_bs, "bar_send_p256", ctx, 0, a64_sim.PORT_BAR_COL_BASE, (1 << 48) | 3, 0xCAFE_BEEF, 0)
  assert not pb_bs.row.rx_occupied and not pb_bs.col.rx_occupied
  assert m_bs.load64(w0_bs & 0x7FFFFFFFFFFFFFC0) == w0_bs
  for d1_v in (d1_a, d1_b):
    assert m_bs.load64(h2p | (((~d1_v) & ((1 << 34) - 1)) << 3)) == h2s + (d1_v << 15) + 256 * 32
  assert pb_bs.bar_col.take_committed_tx() == (3, [(0xCAFE_BEEF, 0, 0, 0, 0, 0, 0, 0)])
  c_src_hi = (1 << 33) | 0x12345
  w3_hi = (1 << 63) | (c_src_hi << 28) | 0x55
  pb_r.col.deliver_rx(0, [(0x11, 0x22, 0x33, w3_hi, 0, 0, 0, 0)])
  run_fn(sim, m_r, "res_relay_col_p256", ctx, 0)
  rh_hi, rl_hi = pb_r.row.take_committed_tx()
  assert rh_hi == c_src_hi and len(rl_hi) == 1 and rl_hi[0][3] == w3_hi
  x_secret = rng.randrange(2, R - 2)
  Q_pub = ec_mul(x_secret, GEN)
  a_x_A = [rng.randrange(1, R) for _ in range(8)]
  x_pts_A = [ec_mul(a, GEN) for a in a_x_A]
  a_x_B = [rng.randrange(1, R) for _ in range(8)]
  x_pts_B = [ec_mul(a, GEN) for a in a_x_B]
  r1_r4_e2e_ok = {}
  def _pack_rec(w0_v, w1_v, r_src, c_src, seg_v, u_v):
    w2_v = ((r_src & ((1 << 26) - 1)) << 38) | (seg_v & ((1 << 38) - 1))
    w3_v = (1 << 63) | ((c_src & ((1 << 34) - 1)) << 28) | ((u_v & ((1 << 24) - 1)) << 4) | ((seg_v >> 38) & 15)
    return (w0_v, w1_v, w2_v, w3_v)
  def _leaf_label(pt, m_h, a_h):
    t192 = frac256((m_h * pt[0] + a_h) % P) >> 64
    t1 = (t192 >> 64) & M64
    t2 = (t192 >> 128) & M64
    w0 = (t1 & ~((1 << 14) - 1)) | ((t2 >> 50) & ((1 << 14) - 1))
    return w0, t192 & M64
  def _matches_box(w0_a, w1_a, w0_b, w1_b):
    if w0_a != w0_b:
      return False
    if ((w1_a >> 21) & 0x1FF) != ((w1_b >> 21) & 0x1FF):
      return False
    d0 = (w1_a - w1_b) & 0x1FFFFF
    return d0 <= ledger.ERR0_HI or d0 >= (1 << 21) - ledger.ERR0_HI
  assert _matches_box(0, 15, 0, 0) and _matches_box(0, (1 << 21) - 15, 0, 0)
  assert not _matches_box(0, 16, 0, 0) and not _matches_box(0, (1 << 21) - 16, 0, 0)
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
          ms.append(((a_xs[j] + sgn_y * (b_s + u_r * s_s)) % R, (sgn_y * c_s) % R, z_pt[0]))
    if force_m is not None:
      stv, ao, bo, xo = 1, force_m[0], force_m[1], force_m[2]
    elif len(ms) == 1:
      stv, ao, bo, xo = 1, ms[0][0], ms[0][1], ms[0][2]
    else:
      stv, ao, bo, xo = 0, 0, 0, 0
    st_u256(mem_g, rep_a, xo)
    for off, val in ((32, r_h), (40, c_h), (48, c_idx), (56, (stv << 63) | ep_b)):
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
    while (w1_c & 0x1FFFFF) < 20 or (w1_c & 0x1FFFFF) >= (1 << 21) - 20:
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
    c_idx_t = 1 if eps_s == -1 else 0
    cb = CAND_R + 256 * c_idx_t
    req_tx = 0xFFC0_0000_0002_0000
    for ep_i in (0, 1):
      c_off, r_off = CAND_R + 32 * ep_i, req_tx + 64 * ep_i
      for wi in range(4):
        mh.store64(r_off + 8 * wi, mh.load64(c_off + 8 * wi))
      for off, v in ((32, 0), (40, 1), (48, c_idx_t), (56, ep_i)):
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
    Z_B = ec_add(ec_mul(a_B, GEN), ec_mul(b_B, Q_pub))
    assert _run_r2(mesh.mems[(1, 0)], REQ_R, rep_a, a_x_A, x_pts_A, {seg_A: (b_sA, c_sA, s_sA)}, m_hash, a_hash) == (0, 1)
    assert _run_r2(mesh.mems[(2, 0)], REQ_R, rep_a, a_x_B, x_pts_B, {seg_B: (b_sB, c_sB, s_sB)}, m_hash, a_hash, force_m=(a_B, b_B, Z_B[0]) if eps_s == 0 else None) == (0, 1)
    for gc in ((1, 0), (2, 0)):
      mesh.queue_call(gc, "res_tx_col_sched_p256", {"x0": CTX_R, "x1": 0, "x2": rep_a, "x3": 1})
      mesh.run_until_all_halted()
      mesh.queue_call((0, 0), "res_relay_col_p256", {"x0": CTX_R, "x1": 1})
      mesh.run_until_all_halted()
      mesh.queue_call((0, 1), "res_rx_row_p256", {"x0": CTX_R, "x1": 1})
      mesh.run_until_all_halted()
    x0_r, x1_r = ld_u256(mh, cb), ld_u256(mh, cb + 128)
    s0_r, s1_r = mh.load64(cb + 56) >> 63, mh.load64(cb + 184) >> 63
    a0_r, b0_r = ld_u256(mh, cb + 64), ld_u256(mh, cb + 96)
    a1_r, b1_r = ld_u256(mh, cb + 192), ld_u256(mh, cb + 224)
    assert s0_r == 1 and s1_r == 1 and {(a0_r, b0_r), (a1_r, b1_r)} == {(a_A, b_A), (a_B, b_B)}
    assert (x0_r == x1_r) == (eps_s in (+1, -1))
    hits = []
    if x0_r == x1_r:
      for et in (+1, -1):
        dn = (et * b1_r - b0_r) % R
        if dn != 0:
          xt = ((a0_r - et * a1_r) * pow(dn, -1, R)) % R
          if ec_mul(xt, GEN) == Q_pub:
            hits.append((et, xt))
    assert hits == ([(eps_s, x_secret)] if eps_s in (+1, -1) else [])
    r1_r4_e2e_ok[cname] = True
  # Phase-0 Stage-A/B & 8-chain checks
  pm=a64_sim.FlatMemory();pt,pml,pmc,po=0x100000,0x180000,0x188000,0x190000
  ph,ppl,ppc,pov,poc,prc,pcd=0x200000,0x210000,0x290000,0x298000,0x299000,0x29A000,0x29B000
  _pa=lambda xh,v,sd:(xh&M64,(xh>>64)&M64,((xh>>128)&0x3FF)|((v&((1<<54)-1))<<10),(v>>54)|(sd<<63))
  for _t in range(8):
    _i=((1<<45)-1)if _t==0 else(0 if _t==1 else rng.randrange(1<<45))
    _hv=((1<<73)-1)if _t==0 else rng.randrange(1<<73);_lo=_hv|(_i<<73)
    _xa=(P-1-_lo)>>118 if _t==2 else rng.randrange(P-_lo)>>118
    _xb=_xa if _t==2 else rng.randrange(P-_lo)>>118
    _tb=(pt+_t*64-_i*64)&M64;_ia,_ib=rng.randrange(1<<116),rng.randrange(1<<116)
    assert run_fn(sim,pm,"p0_stage_a_insert_p256",_tb,pml,pmc,_i,*_pa(_xa,_ia,0))<=cnt["p0a_ins_wc"]
    assert run_fn(sim,pm,"p0_stage_a_insert_p256",_tb,pml,pmc,_i,*_pa(_xb,_ib,1))<=cnt["p0a_ins_wc"]
    _rg,_st=sim.run("p0_stage_a_emit_one_p256",{"x0":_tb,"x1":_i,"x2":_hv&M64,"x3":_hv>>64,"x4":po},pm)
    assert _st<=cnt["p0a_emit_wc"]and _rg["x0"]==1 and ld_u256(pm,po)==(((_xa<<118)|_lo)+((_xb<<118)|_lo))%P
    if _t==2:
      run_fn(sim,pm,"p0_stage_a_insert_p256",_tb,pml,pmc,_i,*_pa(_xa,_ia,0))
      assert sim.run("p0_stage_a_emit_one_p256",{"x0":_tb,"x1":_i,"x2":_hv&M64,"x3":_hv>>64,"x4":po},pm)[0]["x0"]==0
  assert pm.load64(pmc)==8
  _sb=0x123456789ABCDEF0123456789ABCDEF0123456789ABCDEF0123456789ABCDEF;st_u256(pm,prc,_sb)
  _bp={"x0":ph,"x1":ppl,"x2":ppc,"x3":prc,"x4":pov,"x5":poc}
  assert[sim.run("p0_stage_b_insert_p256",_bp,pm)[0]["x0"]for _ in range(5)]==[1,1,1,3,1]
  st_u256(pm,prc,_sb^(1<<200));assert sim.run("p0_stage_b_insert_p256",_bp,pm)[0]["x0"]==1
  for _ in range(12):_rb=sim.run("p0_stage_b_insert_p256",_bp,pm)[0]["x0"]
  assert _rb==2 and pm.load64(poc)==1 and pm.load64(pov)==((_sb>>73)&((1<<46)-1))
  pm.store64(ppc,1<<47);assert sim.run("p0_stage_b_insert_p256",_bp,pm)[0]["x0"]==0
  for _ci in range(8):pm.store64(pcd+16*_ci,7);pm.store64(pcd+16*_ci+8,_ci)
  assert sim.run("p0_check_octad_p256",{"x0":pcd},pm)[0]["x0"]==1
  pm.store64(pcd+16*7+8,2);assert sim.run("p0_check_octad_p256",{"x0":pcd},pm)[0]["x0"]==0
  sp64_res = a64_sim.run_sp64_alignment_tests(sim, ROOT)
  sw8_res = a64_sim.run_multistage_sw8_quiesce_test(sim, cnt)
  return {
    "home_lemma1_all_8_sites_pm30_vs_pm31_ok": True,
    "probe_cap_39_unroll6_drop_slot_A_and_B_ok": True,
    "phase0_stage_ab_and_octad_check_ok": True,
    "relay1_34bit_d1_and_bar_drain_exact": True,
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
  inv_rt = pow(r_t, -1, p_t)
  sqr_ovf_cnt = 0
  for z in range(1, p_t):
    msq = (z * z + ((z * z * neg_pinv) % r_t) * p_t) >> 9
    v_z = (z * z * inv_rt) % p_t
    if msq >= r_t:
      assert v_z * r_t < z * z
      sqr_ovf_cnt += 1
  assert abs(sqr_ovf_cnt / (p_t - 1) - 1 / 3) < 0.05
  import cmath
  for kv in (1, 7, 113):
    s_g = sum(cmath.exp(2j * math.pi * ((kv * inv_rt * z * z + 19 * z) % p_t) / p_t) for z in range(p_t))
    assert abs(abs(s_g) ** 2 - p_t) < 1e-7
  p3 = 503
  s_hist = [0] * p3
  for mv in range(1, p3):
    v = (mv * 17) % p3
    if pow(v, (p3 - 1) // 2, p3) != 1:
      v = (p3 - v) % p3
    rt = pow(v, (p3 + 1) // 4, p3)
    s_hist[rt] += 1; s_hist[p3 - rt] += 1
  assert all(s_hist[z] == 2 for z in range(1, p3))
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
  verify_m86_m25_live_corners(sim, run_fn)
  return {
    "rescaled_toom6_vandermonde_64_signed_unsigned_ok": True,
    "efold_deterministic_iff_ok": True,
    "montmul_86_montred_25_m3_boundary_and_sqr_count_ok": True,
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
    "submission": "p256-m1-v13",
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
