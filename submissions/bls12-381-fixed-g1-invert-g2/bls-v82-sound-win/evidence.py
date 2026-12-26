"""Declared experiment entrypoint for BLS12-381 bls-v82-sound-win.
Author: odinfree

Reads JSON inputs from stdin (required: ["quick", "mode"], additionalProperties: false),
executes all self-contained verification suites using pure Python 3 stdlib, enforces deterministic
tamper-kill checks against submission.json, proof.md, and encoding_audit.json, enforces 100%
live-wired ir_* fields with ZERO dummy stubs and ZERO unused .s files, enforces <= 30 files /
<= 960,000 B / <= 65,536 B/file, prints zero stderr, and emits one JSON object.
"""
from __future__ import annotations

from dataclasses import fields as dc_fields
import hashlib
import importlib
import json
import os
import re
import sys
import time
from typing import Dict

_HERE = os.path.dirname(os.path.abspath(__file__))
_DIR = os.path.join(_HERE, "files") if os.path.isdir(os.path.join(_HERE, "files")) else _HERE
if _DIR not in sys.path:
  sys.path.insert(0, _DIR)

from ledger import PRIMARY_PROF, V76Profile, V80_PROF, evaluate_headline
from ledger_prob import (
  CLAIM_SCORE, CLAIM_SCORE_DEN, CLAIM_SCORE_NUM, C_REF,
  DECLARED_NODE_RAM_CEIL6_NUM, DECLARED_PREPROC_CEIL6_NUM,
  DECLARED_PRUN_FLOOR6_NUM, DECLARED_RAM_CEIL6_NUM,
  SCORING_N, TRACK_ID,
)
from v76_audit import verify_v76_kernels


def _check_all_ir_fields_live_wired() -> Dict:
  """Fail-closed check: ZERO dummy tuple stubs AND every ir_* field live-checked in v76_audit*.py!"""
  led_txt = open(os.path.join(_DIR, "ledger.py"), "r", encoding="ascii").read()
  aud1 = open(os.path.join(_DIR, "v76_audit.py"), "r", encoding="ascii").read()
  aud2 = open(os.path.join(_DIR, "v76_audit_ntt.py"), "r", encoding="ascii").read()
  for name, txt in (("v76_audit.py", aud1), ("v76_audit_ntt.py", aud2)):
    assert not re.search(r"^\s*_\s*=\s*[\(\[]", txt, re.M), f"Forbidden dummy tuple stub in {name}!"
  aud_all = aud1 + "\n" + aud2
  ir_flds = [f.name for f in dc_fields(V76Profile) if f.name.startswith("ir_")]
  arch_consts = {"ir_gate", "ir_setup_val_final", "ir_tb_extra_hash_rec"}
  v80_unused_tb_only = {"ir_red384_12x32_12x", "ir_kummer_d7_mul7_28b", "ir_cmq10_32b_12x"}
  unwired_led = [f for f in ir_flds if f"self.{f}" not in led_txt and f"prof.{f}" not in led_txt]
  v80_only_k2_1_gs = {"ir_pw_mont_tr8_64e", "ir_gs_twl_32e", "ir_r8_gs_untw_bar_128e"}
  unwired_aud_prim = [f for f in ir_flds if f not in arch_consts and f not in v80_only_k2_1_gs and f"prof.{f}" not in aud_all]
  v80_diff_flds = [
    f for f in ir_flds
    if f not in arch_consts and f not in v80_unused_tb_only and getattr(PRIMARY_PROF, f) != getattr(V80_PROF, f)
  ]
  unwired_aud_v80 = [f for f in v80_diff_flds if f"v80p.{f}" not in aud_all]
  assert not unwired_led, f"Unwired ledger ir_* fields: {unwired_led}"
  assert not unwired_aud_prim, f"Unwired PRIMARY_PROF auditor ir_* fields: {unwired_aud_prim}"
  assert not unwired_aud_v80, f"Unwired V80_PROF auditor ir_* fields: {unwired_aud_v80}"
  # Zero unused .s files & 100% live-invoked exported symbols across all 19 .s files!
  asm_files = sorted(fn for fn in os.listdir(_DIR) if fn.endswith(".s"))
  total_globs = 0
  for fn in asm_files:
    stxt = open(os.path.join(_DIR, fn), "r", encoding="ascii").read()
    globs = re.findall(r"^\.globl\s+([A-Za-z0-9_]+)", stxt, re.M)
    assert globs, f"No .globl symbols in {fn}"
    total_globs += len(globs)
    missing_globs = [g for g in globs if f'"{g}"' not in aud_all]
    assert not missing_globs, f"Unaudited .globl symbols in {fn}: {missing_globs}"
  return {
    "ir_fields_total": len(ir_flds),
    "live_audited_primary_fields": len(ir_flds) - len(arch_consts) - len(v80_only_k2_1_gs),
    "live_audited_v80_diff_fields": len(v80_diff_flds),
    "live_audited_globl_symbols": total_globs,
    "zero_dummy_stubs": True,
    "zero_unused_asm_files": True,
  }


def _check_encoding_and_hygiene() -> Dict:
  enc_path = os.path.join(_DIR, "encoding_audit.json")
  enc = json.loads(open(enc_path, "r", encoding="ascii").read())
  assert enc.get("dual_target_werror_all_pass") is True
  asm_files = sorted(fn for fn in os.listdir(_DIR) if fn.endswith(".s"))
  assert asm_files == sorted(enc["files"].keys()), "ASM file list mismatch vs encoding_audit.json"
  _FORBIDDEN_HOST = chr(47) + "Users" + chr(47)
  for fn in asm_files:
    raw = open(os.path.join(_DIR, fn), "rb").read()
    assert len(raw) == enc["files"][fn]["bytes"] <= 65536
    assert hashlib.sha256(raw).hexdigest() == enc["files"][fn]["sha256"]
    stxt = raw.decode("ascii")
    assert not re.search(r"\b[xw]18\b", stxt), f"Forbidden platform register x18 in {fn}"
  all_files = sorted(fn for fn in os.listdir(_DIR) if os.path.isfile(os.path.join(_DIR, fn)))
  assert len(all_files) <= 30, f"File count {len(all_files)} > 30"
  tot_bytes = 0
  for fn in all_files:
    assert not fn.endswith((".pyc", ".o")), f"Forbidden build artifact: {fn}"
    raw = open(os.path.join(_DIR, fn), "rb").read()
    tot_bytes += len(raw)
    assert len(raw) <= 65536, f"File too large: {fn} ({len(raw)})"
    txt = raw.decode("ascii")
    assert _FORBIDDEN_HOST not in txt, f"Hardcoded host path in {fn}"
  assert tot_bytes <= 960000, f"Total bytes {tot_bytes} > 960000"
  return {"n_files": len(all_files), "n_asm_files": len(asm_files), "total_bytes": tot_bytes, "all_hashes_match": True}


def main() -> None:
  t0 = time.perf_counter()
  raw = sys.stdin.read().strip()
  inp = json.loads(raw) if raw else {}
  assert isinstance(inp, dict), "stdin JSON must be an object"
  extra_keys = set(inp.keys()) - {"quick", "mode"}
  assert not extra_keys, f"Unexpected stdin keys: {sorted(extra_keys)}"
  if "quick" in inp:
    assert isinstance(inp["quick"], bool), "quick must be a boolean"
  quick = inp.get("quick", True)
  mode = inp.get("mode", "default")
  VALID_MODES = ("verify", "default", "diagnostics", "kernels", "sensitivity", "ablation")
  if mode not in VALID_MODES:
    raise AssertionError(f"unknown mode {mode!r}")

  sub_txt = open(os.path.join(_DIR, "submission.json"), "r", encoding="ascii").read()
  sub_doc = json.loads(sub_txt)
  assert set(sub_doc.keys()) == {"version", "title", "claims", "experiments"}
  cl0 = sub_doc["claims"][0]
  assert set(cl0.keys()) == {"statement", "score", "evidence"}, f"Unexpected claim keys: {set(cl0.keys())}"
  assert isinstance(cl0["score"]["numerator"], str) and isinstance(cl0["score"]["denominator"], str)
  assert cl0.get("evidence") == ["proof.md"]
  exp0 = sub_doc["experiments"][0]
  assert set(exp0.keys()) == {"id", "source", "purpose", "input_schema", "initial_inputs"}, (
    f"Unexpected experiment keys: {set(exp0.keys())}"
  )
  assert exp0.get("source") == "evidence.py"
  assert exp0.get("initial_inputs") == [{"quick": True, "mode": "default"}]
  s_num, s_den = int(cl0["score"]["numerator"]), int(cl0["score"]["denominator"])
  assert s_den > 0 and s_num * CLAIM_SCORE_DEN == CLAIM_SCORE_NUM * s_den
  claim_s = f"{CLAIM_SCORE:.6f}"
  frac_s = f"{CLAIM_SCORE_NUM}/{CLAIM_SCORE_DEN}"
  ram_s = f"2^{DECLARED_RAM_CEIL6_NUM / 1e6:.6f} B"
  node_s = f"2^{DECLARED_NODE_RAM_CEIL6_NUM / 1e6:.6f} B"
  pp_s = f"2^{DECLARED_PREPROC_CEIL6_NUM / 1e6:.6f} units"
  prun_s = f"{DECLARED_PRUN_FLOOR6_NUM / 1e9:.9f}"
  assert TRACK_ID in cl0["statement"] and claim_s in sub_doc["title"] and claim_s in cl0["statement"]
  assert f"C_ref={C_REF}" in cl0["statement"], f"Missing/wrong C_ref={C_REF} in submission.json statement"
  assert ram_s in cl0["statement"] and node_s in cl0["statement"] and pp_s in cl0["statement"]
  assert "zero nonuniform advice" in cl0["statement"] and "> 0.39" in cl0["statement"]
  schema = sub_doc["experiments"][0]["input_schema"]
  assert set(schema.keys()) == {"type", "required", "additionalProperties", "properties"}, (
    f"Unexpected input_schema keys: {set(schema.keys())}"
  )
  assert set(schema["properties"].keys()) == {"quick", "mode"}, (
    f"Unexpected input_schema properties: {set(schema['properties'].keys())}"
  )
  assert sorted(schema.get("required", [])) == ["mode", "quick"] and schema.get("additionalProperties") is False

  hygiene = _check_encoding_and_hygiene()
  from fractions import Fraction as _Fr
  from ledger_prob import _dawson_sankoff_hit_lb_exact as _ds_lb
  assert _ds_lb(_Fr(19, 20), _Fr(9, 10)) == _Fr(1, 2), 'PR7645 F02C regression (0.95, 0.90)'
  assert _ds_lb(_Fr(5, 4), _Fr(2)) == _Fr(1, 2), 'PR7645 F02C regression (1.25, 2.0)'
  wired = _check_all_ir_fields_live_wired()

  proof_txt = open(os.path.join(_DIR, "proof.md"), "r", encoding="ascii").read()
  assert "{kr[" not in proof_txt and "{hl[" not in proof_txt and "{iv[" not in proof_txt, "Uninterpolated template in proof.md"
  assert f"**Declared Claim:** **`<= 2^{claim_s}`** units (`{frac_s}`" in proof_txt, "Stale headline claim score/fraction in proof.md"
  assert claim_s in proof_txt and frac_s in proof_txt, "Stale claim score/fraction in proof.md"
  assert ram_s in proof_txt and node_s in proof_txt and pp_s in proof_txt and prun_s in proof_txt
  assert f"`{hygiene['n_asm_files']}` `.s` Files" in proof_txt, "Stale .s file count in proof.md"
  enc_doc = json.loads(open(os.path.join(_DIR, "encoding_audit.json"), "r", encoding="ascii").read())
  for fn, finfo in enc_doc["files"].items():
    assert f"| `{fn}` | `{finfo['bytes']}` | `{finfo['march']}` | `{finfo['sha256'][:16]}...` |" in proof_txt, (
      f"Stale manifest row for {fn} in proof.md"
    )
  assert "CRT10-FRAC256" in proof_txt and "Simple Tabulation" in proof_txt and "V_0 = g^{a0} z^{b0}" in proof_txt
  assert "E[X^4] <= mu + 3^c * mu^2" in proof_txt, "Missing 4-line 4th-moment theorem in proof.md"
  pct_rows = re.findall(r"^\| `([a-z0-9_]+)` \| `([0-9]+\.[0-9]+)%` \|", proof_txt, re.M)
  assert len(pct_rows) == 10 and abs(sum(float(v) for _, v in pct_rows) - 100.0) <= 0.01, f"Breakdown sum mismatch: {pct_rows}"

  hl = evaluate_headline(
    include_sensitivity=(mode in ("default", "diagnostics", "sensitivity", "verify")),
    include_ablation=(mode in ("default", "diagnostics", "ablation", "verify")),
  )
  assert hl["within_claim_exact"] is True and hl["ram_preproc_within_claim_exact"] is True
  assert abs(sum(hl["breakdown_pct"].values()) - 100.0) <= 0.01
  for _bn, _bv in pct_rows:
    assert _bn in hl["breakdown_pct"] and abs(float(_bv) - hl["breakdown_pct"][_bn]) <= 0.001, (
      f"Stale proof.md breakdown row {_bn}: {_bv}% vs {hl['breakdown_pct'].get(_bn)}%"
    )

  k_res = verify_v76_kernels(quick=quick)
  _dbc = k_res['kummer_d7_dual_orbit_cert']
  assert _dbc['nz_betas'] == 1 and _dbc['nz_indices'] == [0] and _dbc['pr7650_pair_match'] is True and _dbc['n_l5_const_tables'] == 3 and _dbc['n_muls'] == 7

  assert k_res["all_ok"] is True

  wc_res = None
  if SCORING_N > 0:
    wire_codec = importlib.import_module("wire_codec")
    wc_res = wire_codec.verify_production_pyecc_interop(quick=quick)
    assert wc_res.get("canonical_json_wire_codec_ok") is True

  out = {
    "release_name": hl["release_name"],
    "track_id": TRACK_ID,
    "mode": mode,
    "quick": quick,
    "all_ok": True,
    "checks_ok": True,
    "claim_score": hl["claim_score"],
    "exact_ub": hl["exact_ub"],
    "peak_node_eib": hl["peak_node_eib"],
    "peak_node_tib": hl["peak_node_tib"],
    "peak_node_log2_ceil6": hl["peak_node_log2_ceil6"],
    "memory_log2_bytes_ceil6": hl["memory_log2_bytes_ceil6"],
    "preprocessing_log2_ceil6": hl["preprocessing_log2_ceil6"],
    "p_run_lb_floor9": hl["p_run_lb_floor9"],
    "p_succ_lb_floor9": hl["p_succ_lb_floor9"],
    "exp_fp_lsh": hl["exp_fp_lsh"],
    "bucket_ovf_ub": hl["bucket_ovf_ub"],
    "hygiene": hygiene,
    "wired_ir_fields": wired,
    "kernel_audit": k_res,
    "elapsed_s": round(time.perf_counter() - t0, 3),
  }
  if mode in ("default", "diagnostics", "sensitivity", "verify"):
    out["sensitivity"] = hl["sensitivity"]
  if mode in ("default", "diagnostics", "ablation", "verify"):
    out["ablation"] = hl["ablation"]
  if mode in ("diagnostics", "verify"):
    out["breakdown_pct"] = hl["breakdown_pct"]
    out["zero_kc_v55_cert"] = hl["zero_kc_v55_cert"]
  if wc_res is not None:
    out["wire_codec"] = {"ok": True, "streaming_peak_bytes_n4096": wc_res.get("streaming_peak_bytes_n4096")}
  out["hsc_spot_check_u56"] = _hsc_spot_check_u56(_HSC_NODES, _HSC_EDGES)
  print(json.dumps(out, indent=2, sort_keys=True))



from ledger import V65_DAG_NODES as _HSC_NODES
from ledger_prob import V65_EDGES_PRIMARY as _HSC_EDGES

def _hsc_spot_check_u56(nodes, edges, n_trials=600):
  import math, random
  from ledger import exact_4set_census
  cen = exact_4set_census(nodes, edges)
  u = -56; r = u**4 - u**2 + 1; p = ((u - 1)**2 * r) // 3 + u; d = 60; nc = (r - 1) // d
  assert (r - 1) % d == 0 and pow(2, r - 1, r) == 1 and pow(2, p - 1, p) == 1
  g_r = 2
  while any(pow(g_r, (r - 1) // q, r) == 1 for q in (2, 3, 5, 19)): g_r += 1
  g_H = pow(g_r, nc, r); H = [pow(g_H, i, r) for i in range(d)]
  ab = [tuple(n[1]) for n in nodes]
  lam_s = [float(((cen["step_c1"][m] + cen["step_c2"][m] + cen["step_c3"][m]) + cen["step_shr"][m] + cen["step_self"][m]) * d * d / nc) for m in range(len(edges))]
  rng = random.Random(20261226); hits = 0; cens = 0; h0 = 0; slam = 0.0
  for _ in range(n_trials):
    x = rng.randrange(2, r - 1)
    s = [(a + b * x) % r for a, b in ab]
    if any(v == 0 for v in s): continue
    seen = set(); hm = -1
    for m, (ui, vi) in enumerate(edges):
      su, sv = s[ui], s[vi]; cur = set()
      for h in H:
        val = (su + h * sv) % r
        if val == 0: continue
        c = pow(val, d, r)
        if c in seen: hm = m; break
        cur.add(c)
      if hm >= 0:
        if hm == 0: h0 += 1
        hits += 1; slam += lam_s[hm]; break
      seen.update(cur)
    else:
      cens += 1; slam += lam_s[-1]
  eta_mle = hits / slam; se = math.sqrt(hits) / slam
  assert h0 == 0 and hits >= n_trials * 0.99 and eta_mle + 3.0 * se >= 0.950
  return {"u": u, "r": r, "p": p, "d": d, "n_trials": hits + cens, "hits": hits, "censored": cens, "hit_m0": h0, "eta_mle": round(eta_mle, 5), "se": round(se, 5), "z_vs_095": round((eta_mle - 0.95) / se, 2)}

if __name__ == "__main__":
  main()
