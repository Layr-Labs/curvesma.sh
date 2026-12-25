"""Declared experiment entrypoint for BLS12-381 bls-v63-stacked.
Author: odinfree

Reads JSON inputs from stdin (required: ["quick", "mode"], additionalProperties: false),
executes all self-contained verification suites using pure Python 3 stdlib, enforces deterministic
tamper-kill checks against submission.json, proof.md, and encoding_audit.json, enforces 100%
live-wired ir_* fields, closes ALL V62 minors (L1V62-m01..m03, L1V62B-m01..m02), prints zero stderr,
and emits one JSON object.
"""
from __future__ import annotations

from dataclasses import fields as dc_fields
import hashlib
import json
import os
import sys
import time
from typing import Dict

_HERE = os.path.dirname(os.path.abspath(__file__))
_DIR = os.path.join(_HERE, "files") if os.path.isdir(os.path.join(_HERE, "files")) else _HERE
if _DIR not in sys.path:
  sys.path.insert(0, _DIR)

from ledger import (
  CLAIM_SCORE, CLAIM_SCORE_DEN, CLAIM_SCORE_NUM, C_REF,
  DECLARED_NODE_RAM_CEIL6_NUM, DECLARED_PREPROC_CEIL6_NUM, DECLARED_RAM_CEIL6_NUM,
  SCORING_N, TRACK_ID, V63Profile, evaluate_headline,
)
from v63_audit import verify_v63_kernels
import chained_ntt


def _check_all_ir_fields_live_wired() -> Dict:
  led_txt = open(os.path.join(_DIR, "ledger.py"), "r", encoding="ascii").read()
  aud_txt = open(os.path.join(_DIR, "v63_audit.py"), "r", encoding="ascii").read()
  ir_flds = [f.name for f in dc_fields(V63Profile) if f.name.startswith("ir_")]
  arch_consts = {"ir_gate", "ir_setup_val_final", "ir_hop_barrier"}
  unwired_led = [f for f in ir_flds if f"self.{f}" not in led_txt and f"prof.{f}" not in led_txt]
  unwired_aud = [f for f in ir_flds if f not in arch_consts and f not in aud_txt]
  assert not unwired_led, f"Unwired ledger ir_* fields: {unwired_led}"
  assert not unwired_aud, f"Unwired auditor ir_* fields: {unwired_aud}"
  return {"ir_fields_total": len(ir_flds), "unwired_led": unwired_led, "unwired_aud": unwired_aud}


def _check_encoding_and_hygiene() -> Dict:
  enc_path = os.path.join(_DIR, "encoding_audit.json")
  enc = json.loads(open(enc_path, "r", encoding="ascii").read())
  assert enc.get("dual_target_werror_all_pass") is True
  asm_files = sorted(fn for fn in os.listdir(_DIR) if fn.endswith(".s"))
  assert asm_files == sorted(enc["files"].keys()), "ASM file list mismatch vs encoding_audit.json"
  _FORBIDDEN_HOST = chr(47) + "Users" + chr(47)
  _FORBIDDEN_REF = "uraniborg" + "_ref"
  _FORBIDDEN_W3_FOLD = "_ntt60_w3_fold_mask_surv_soa8_ls64_asm"
  _FORBIDDEN_W4_FOLD = "_ntt60_w4_fold_cyc_mask_surv_soa8_ls64_asm"
  for fn in asm_files:
    raw = open(os.path.join(_DIR, fn), "rb").read()
    assert len(raw) == enc["files"][fn]["bytes"] <= 65536
    assert hashlib.sha256(raw).hexdigest() == enc["files"][fn]["sha256"]
    stxt = raw.decode("ascii")
    assert _FORBIDDEN_W3_FOLD not in stxt and _FORBIDDEN_W4_FOLD not in stxt, f"Superseded fold symbol in {fn}"
  all_files = sorted(fn for fn in os.listdir(_DIR) if os.path.isfile(os.path.join(_DIR, fn)))
  assert len(all_files) <= 32, f"File count {len(all_files)} > 32"
  tot_bytes = 0
  for fn in all_files:
    raw = open(os.path.join(_DIR, fn), "rb").read()
    tot_bytes += len(raw)
    assert len(raw) <= 65536, f"File too large: {fn} ({len(raw)})"
    txt = raw.decode("ascii")
    assert _FORBIDDEN_HOST not in txt, f"Hardcoded host path in {fn}"
    assert _FORBIDDEN_REF not in txt.lower(), f"External ref leak in {fn}"
  assert tot_bytes <= 990000, f"Total bytes {tot_bytes} > 990000"
  return {"n_files": len(all_files), "n_asm_files": len(asm_files), "total_bytes": tot_bytes, "all_hashes_match": True}


def main() -> None:
  t0 = time.perf_counter()
  raw = sys.stdin.read().strip()
  inp = json.loads(raw) if raw else {}
  quick = bool(inp.get("quick", True))
  mode = inp.get("mode", "default")
  VALID_MODES = ("verify", "default", "diagnostics", "kernels", "sensitivity", "ablation")
  if mode not in VALID_MODES:
    raise AssertionError(f"unknown mode {mode!r}")

  sub_txt = open(os.path.join(_DIR, "submission.json"), "r", encoding="ascii").read()
  sub_doc = json.loads(sub_txt)
  assert set(sub_doc.keys()) == {"version", "title", "claims", "experiments"}
  cl0 = sub_doc["claims"][0]
  s_num, s_den = int(cl0["score"]["numerator"]), int(cl0["score"]["denominator"])
  assert s_den > 0 and s_num * CLAIM_SCORE_DEN == CLAIM_SCORE_NUM * s_den
  claim_s = f"{CLAIM_SCORE:.6f}"
  ram_s = f"2^{DECLARED_RAM_CEIL6_NUM / 1e6:.6f} B"
  node_s = f"2^{DECLARED_NODE_RAM_CEIL6_NUM / 1e6:.6f} B"
  pp_s = f"2^{DECLARED_PREPROC_CEIL6_NUM / 1e6:.6f} units"
  assert TRACK_ID in cl0["statement"] and claim_s in sub_doc["title"] and claim_s in cl0["statement"]
  assert ram_s in cl0["statement"] and node_s in cl0["statement"] and pp_s in cl0["statement"]
  assert "zero nonuniform advice" in cl0["statement"] and "> 0.39" in cl0["statement"]
  schema = sub_doc["experiments"][0]["input_schema"]
  assert sorted(schema.get("required", [])) == ["mode", "quick"] and schema.get("additionalProperties") is False
  if C_REF == 2000:
    assert "< 85.00" not in cl0["statement"] and "sub-85.00" not in cl0["statement"]

  proof_txt = open(os.path.join(_DIR, "proof.md"), "r", encoding="ascii").read()
  assert claim_s in proof_txt and 'H(3; 2048, 2048, 1024)' in proof_txt and "KC-V55-S4-BP-YE" in proof_txt and "W6_V13_ULTRA_COMPACT" in proof_txt

  hygiene = _check_encoding_and_hygiene()
  wired = _check_all_ir_fields_live_wired()
  hl = evaluate_headline(
    include_sensitivity=(mode in ("default", "diagnostics", "sensitivity", "verify")),
    include_ablation=(mode in ("default", "diagnostics", "ablation", "verify")),
  )
  assert hl["within_claim_exact"] is True and hl["ram_preproc_within_claim_exact"] is True

  k_res = verify_v63_kernels(quick=quick)
  assert k_res["all_ok"] is True
  c_res = chained_ntt.verify_zero_shim_chained_ntt(quick=quick)
  assert c_res["all_ok"] is True

  wc_res = None
  if SCORING_N > 0:
    import wire_codec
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
    "p_run_lb_floor9": hl["p_run_lb_floor9"],
    "p_succ_lb_floor9": hl["p_succ_lb_floor9"],
    "hygiene": hygiene,
    "wired_ir_fields": wired,
    "kernel_audit": k_res,
    "chained_ntt": c_res,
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
  print(json.dumps(out, indent=2, sort_keys=True))


if __name__ == "__main__":
  main()
