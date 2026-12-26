"""Self-contained evidence harness for BLS12-381 bls-v88-hinge-q2-eta0994 (Author: odinfree)."""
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
 DECLARED_PROB_FLOOR6_NUM, DECLARED_PRUN_FLOOR6_NUM, DECLARED_RAM_CEIL6_NUM, RELEASE_NAME,
 SCORING_N, TRACK_ID,
)
from v76_audit import verify_v76_kernels
def _check_all_ir_fields_live_wired() -> Dict:
 led_txt = open(os.path.join(_DIR, "ledger.py"), "r", encoding="ascii").read()
 aud1 = open(os.path.join(_DIR, "v76_audit.py"), "r", encoding="ascii").read()
 aud2 = open(os.path.join(_DIR, "v76_audit_ntt.py"), "r", encoding="ascii").read()
 for name, txt in (("v76_audit.py", aud1), ("v76_audit_ntt.py", aud2)):
  assert not re.search(r"^\s*_\s*=\s*[\(\[]", txt, re.M), f"Forbidden dummy tuple stub in {name}!"
 aud_all = aud1 + "\n" + aud2
 ir_flds = [f.name for f in dc_fields(V76Profile) if f.name.startswith("ir_")]
 arch_consts = {"ir_gate", "ir_setup_val_final", "ir_tb_extra_hash_rec"}
 v80_unused_tb_only = {"ir_fp12_mul_red12", "ir_cyclo_sqr_red12", "ir_kummer_cmq10_32b"}
 v80_only_legacy_gs = {"ir_r8_gs_untw_bar_128e", "ir_gs_tr8_64e", "ir_gs_twl_32e"}
 unwired_led = [f for f in ir_flds if f"self.{f}" not in led_txt and f"prof.{f}" not in led_txt]
 unwired_aud_prim = [f for f in ir_flds if f not in arch_consts and f not in v80_only_legacy_gs and f"prof.{f}" not in aud_all]
 v80_diff_flds = [
  f for f in ir_flds
  if f not in arch_consts and f not in v80_unused_tb_only and getattr(PRIMARY_PROF, f) != getattr(V80_PROF, f)
 ]
 unwired_aud_v80 = [f for f in v80_diff_flds if f"v80p.{f}" not in aud_all]
 assert not unwired_led, f"Unwired ledger ir_* fields: {unwired_led}"
 assert not unwired_aud_prim, f"Unwired PRIMARY_PROF auditor ir_* fields: {unwired_aud_prim}"
 assert not unwired_aud_v80, f"Unwired V80_PROF auditor ir_* fields: {unwired_aud_v80}"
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
  "live_audited_primary_fields": len(ir_flds) - len(arch_consts),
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
 assert "E[(sum_x Z_x - mu)^4] = E[X_c^4] <= mu + 3^c * mu^2" in proof_txt, "Missing 4-line 4th-moment theorem in proof.md"
 pct_rows = re.findall(r"^\| `([a-z0-9_]+)` \| `([0-9]+\.[0-9]+)%` \|", proof_txt, re.M)
 assert len(pct_rows) == 10 and abs(sum(float(v) for _, v in pct_rows) - 100.0) <= 0.01, f"Breakdown sum mismatch: {pct_rows}"
 hl = evaluate_headline(
  include_sensitivity=(mode in ("default", "diagnostics", "sensitivity", "verify")),
  include_ablation=(mode in ("default", "diagnostics", "ablation", "verify")),
 )
 assert hl["within_claim_exact"] is True and hl["ram_preproc_within_claim_exact"] is True
 # Closed M5_drop_tab5_from_priv guard: verify priv_bytes_node AND peak_node_bytes explicitly include tab3!
 from ledger import L2C_V65_BYTES_NODE, L5_V65_BYTES_NODE, RED384_V65_BYTES_NODE, TAB3_B157_BYTES_NODE
 _min_priv = L2C_V65_BYTES_NODE + L5_V65_BYTES_NODE + RED384_V65_BYTES_NODE + TAB3_B157_BYTES_NODE
 assert hl["tab5_gib"] >= 4456448.0, f"M5 guard: tab5_gib={hl['tab5_gib']} < 4456448.0 GiB"
 assert hl["priv_bytes_node"] >= _min_priv, f"M5 guard: priv_bytes_node={hl['priv_bytes_node']} < {_min_priv}"
 assert hl["peak_node_bytes"] >= hl["priv_bytes_node"], "M5 guard: peak_node_bytes < priv_bytes_node"
 assert hl["peak_node_bytes"] >= ((11 << 60) + TAB3_B157_BYTES_NODE), f"M5 guard: peak_node_bytes too low"
 assert abs(sum(hl["breakdown_pct"].values()) - 100.0) <= 0.01
 for _bn, _bv in pct_rows:
  assert _bn in hl["breakdown_pct"] and abs(float(_bv) - hl["breakdown_pct"][_bn]) <= 0.001, f"Stale proof.md row {_bn}: {_bv}% vs {hl['breakdown_pct'].get(_bn)}"
 _tb157_s = f"{TAB3_B157_BYTES_NODE:,} B"
 assert _tb157_s in proof_txt, f"Missing {_tb157_s} in proof.md"
 assert _tb157_s in open(os.path.join(_DIR, "submission.json"), encoding="ascii").read(), f"Missing {_tb157_s} in submission.json"
 _sub_raw = open(os.path.join(_DIR, "submission.json"), encoding="ascii").read()
 _ea_doc = json.loads(open(os.path.join(_DIR, "encoding_audit.json"), encoding="ascii").read())
 for _bad in ("4,785,074,604,605,440", "4785074604605440", "4,785,075"):
  assert _bad not in proof_txt and _bad not in _sub_raw, f"Stale TAB3 literal {_bad}"
 assert RELEASE_NAME in proof_txt, f"Missing RELEASE_NAME {RELEASE_NAME} in proof.md"
 assert RELEASE_NAME in _sub_raw, f"Missing RELEASE_NAME {RELEASE_NAME} in submission.json"
 assert _ea_doc.get("release_name") == RELEASE_NAME and _ea_doc.get("release") == RELEASE_NAME, "encoding_audit.json release mismatch"
 assert int(round(hl["p_run_lb_floor9"] * 1_000_000_000)) == DECLARED_PRUN_FLOOR6_NUM, f"p_run_lb mismatch: {hl['p_run_lb_floor9']} vs {DECLARED_PRUN_FLOOR6_NUM}"
 assert int(hl["p_succ_lb_floor9"] * 1_000_000) == DECLARED_PROB_FLOOR6_NUM, f"p_succ_lb mismatch: {hl['p_succ_lb_floor9']} vs {DECLARED_PROB_FLOOR6_NUM}"
 k_res = verify_v76_kernels(quick=quick)
 _ivp = k_res["interval_proof_26stage_18x"]
 assert _ivp["bug_a_idft6_odd_bar_verified"] is True, "Bug A guard missing"
 assert _ivp["bug_b_gs_b0_y0_bar_verified"] is True, "Bug B guard missing"
 _wp_s = f"{_ivp['worst_peak_q_ceil4']:.4f}q"
 _mm_s = f"{_ivp['min_margin_q_floor4']:.4f}q"
 assert _wp_s in proof_txt, f"Missing {_wp_s} in proof.md"
 assert _mm_s in proof_txt, f"Missing {_mm_s} in proof.md"
 _pw_s = f"{_ivp['pw_mont_peak_q_ceil4']:.4f}q"
 assert _pw_s in proof_txt, f"Missing {_pw_s} in proof.md"
 assert "23.2365" not in proof_txt, "Stale worst_peak_q 23.2365 in proof.md"
 assert "Hinge-Q2" in proof_txt and "TV <= 2^-156" in proof_txt and "G_eff = G - 18" in proof_txt and "2x sig2" in proof_txt, "Missing Hinge-Q2 theorem in proof.md"
 _dc = k_res["wsd6_dc_shift_cert"]
 assert _dc["all_pass"] is True and _dc["mismatches"] == 0 and _dc["unique_shifts"] == 1 and _dc["max_d_ulp"] <= 18 and _dc["max_tau_ulp"] <= 18, f"DC shift cert failed: {_dc}"
 for _cfn in ("crt10_tab5_v76_ls64.s", "crt10_tab5_v76_v80.s"):
  _ct = open(os.path.join(_DIR, _cfn), "r", encoding="ascii").read()
  assert len(re.findall(r"^ubfx x16,x\d+,#30,#5$", _ct, re.M)) == 4, f"Bad gd32 ubfx count in {_cfn}"
  assert len(re.findall(r"^ubfx x16,x\d+,#31,#4$", _ct, re.M)) == 0, f"Stale gd16 ubfx in {_cfn}"
  assert len(re.findall(r"^cmp x16,#31$", _ct, re.M)) == 4, f"Bad gd32 cmp count in {_cfn}"
 assert f"Track:** `{TRACK_ID}`" in proof_txt, f"Wrong track header in proof.md (expected {TRACK_ID})"
 assert f"`C_ref = {C_REF}`" in proof_txt, f"Wrong C_ref in proof.md (expected {C_REF})"
 assert f"`scoring_n = {SCORING_N}`" in proof_txt, f"Wrong scoring_n in proof.md (expected {SCORING_N})"
 _no_ls64_s = f"{hl['sensitivity']['v80_no_ls64_armv80_0ls64']['claim']:.6f}" if hl.get("sensitivity") else None
 if _no_ls64_s is not None: assert _no_ls64_s in proof_txt, f"Stale no_ls64 sensitivity {_no_ls64_s} in proof.md"
 _zhsc_s = f"{hl['sensitivity']['v80_zero_hsc_uncond']['claim']:.6f}" if hl.get("sensitivity") else None
 if _zhsc_s is not None: assert _zhsc_s in proof_txt, f"Stale zero_hsc_uncond sensitivity {_zhsc_s} in proof.md"
 if TRACK_ID == "bls12-381-g1-ecdlp-plain":
  assert "G1-to-GT" in proof_txt and "x = 0" in proof_txt and "FAPI-1" not in proof_txt.split("## 2.")[0]
 if TRACK_ID == "bls12-381-g1-ecdlp":
  assert "W(n)" in proof_txt and "1 <= s < r" in proof_txt and "aux_stream" in proof_txt and "FAPI-1" not in proof_txt.split("## 2.")[0]
 assert k_res["all_ok"] is True
 wc_res = None
 if SCORING_N > 0 and mode != "kernels":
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
 print(json.dumps(out, indent=2, sort_keys=True))
if __name__ == "__main__":
 main()
