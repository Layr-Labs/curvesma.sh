"""Declared experiment entrypoint for BLS12-381 bls-v61-stacked (TRACK_B_V61_LINF_PRIMARY).
Reads JSON inputs from stdin, executes all verification suites using pure Python 3 stdlib,
enforces deterministic tamper-kill cross-checks against submission.json, proof.md, and
encoding_audit.json (14 .s files / 115 symbols), enforces 100% live-wired ir_* fields,
prints zero stderr, and emits one JSON object."""
from __future__ import annotations
from dataclasses import fields as dc_fields, replace
import hashlib
import importlib
import json
import math
import os
import re
import sys
import time
_HERE = os.path.dirname(os.path.abspath(__file__))
_DIR = os.path.join(_HERE, "files") if os.path.isdir(os.path.join(_HERE, "files")) else _HERE
if _DIR not in sys.path:
  sys.path.insert(0, _DIR)
from arm64_kernel_audit import verify_arm64_scalar_kernels
from crt14_ntt61 import verify_crt14_kummer_and_ntt
from hypercube_verify import verify_hypercube_subcube_and_schedule
from ledger import (
  BLS_P, BLS_R, BLS_R_MINUS_1_FACS, BLS_U, C_REF, CHAIN_HASH_B, CLAIM_SCORE,
  CLAIM_SCORE_DEN, CLAIM_SCORE_NUM, CRT14_PRIME_SPECS, DECLARED_PREPROC_CEIL6_NUM,
  DECLARED_RAM_CEIL6_NUM, HEADLINE_CRT_STEP, HEADLINE_D, HEADLINE_K, HEADLINE_N1,
  HEADLINE_N2, HEADLINE_P_LEN, HEADLINE_T_CRT, L2C_BYTES_NODE, L2C_ROWS_NODE,
  L3A_V61_BYTES_NODE, L3A_V61_ROWS_NODE, L5_BYTES_NODE, L5_ROWS_NODE, P191_C,
  P191_PRIME, PROF_LS64, PROF_V80_SOA4, RED384_TOTAL_ROWS, SCORING_N, TRACK_ID,
  V56_CKPT_A_BYTES_ORBIT, V56_CKPT_B_BYTES_ORBIT, V61_2M_DAG_NODES, V61_2M_EDGES,
  V61_FUSED_TW_PAIRS_NODE, V61_P191_TBL64_BYTES_NODE, V61_P191_TBL64_ROWS_NODE,
  V61_PRIV_TBL_BYTES_NODE, CyclicCorrH4Profile, evaluate_headline, is_prime_det64,
)
from ledger_prob import (
  _factor_small, certify_aux_power_negative_bounds, certify_v61_dag_mod_H,
  certify_v61_uncond_fixu_probability, verify_odd_prime_chain,
)
from legal_stack_v52_audit import verify_legal_stack_v52_kernels
from solver_e2e import verify_e2e_suite, verify_production_pyecc_interop
from v61_audit import verify_v61_kernels
import chained_ntt
def construct_online_parameters_from_pr(p: int, r: int, u_bls: int) -> dict:
  """Zero-nonuniform-advice online construction reproducing HEADLINE_D (d_1_25x46),
    all 14 optimal L_inf primes for 75*2^46, and P191 = 2^191-19."""
  u_abs = abs(u_bls)
  assert r == (u_bls ** 4 - u_bls ** 2 + 1) and r - 1 == (u_abs * u_abs) * (u_abs - 1) * (u_abs + 1)
  def _tf(n: int):
    facs = {}; st = 0
    while (n & 1) == 0: facs[2] = facs.get(2, 0) + 1; n >>= 1; st += 1
    f = 3
    while f * f <= n:
      st += 1
      if n % f == 0:
        c = 0
        while n % f == 0: n //= f; c += 1
        facs[f] = facs.get(f, 0) + c
      f += 2
    if n > 1: facs[n] = facs.get(n, 0) + 1
    return facs, st
  facs_r1: dict = {}; trial_steps = 0
  for val, mult in ((u_abs, 2), (u_abs - 1, 1), (u_abs + 1, 1)):
    sf, st = _tf(val); trial_steps += st
    for pr, ex in sf.items(): facs_r1[pr] = facs_r1.get(pr, 0) + ex * mult
  assert facs_r1 == BLS_R_MINUS_1_FACS
  divs = [1]
  for pr, ex in facs_r1.items():
    nxt, pe = [], 1
    for _ in range(ex + 1):
      for v in divs: nxt.append(v * pe)
      pe *= pr
    divs = nxt
  base_d = HEADLINE_K * HEADLINE_N1
  adm = [dv for dv in divs if dv % base_d == 0 and math.gcd(base_d, dv // base_d) == 1 and 2 * (dv // base_d) - 1 <= HEADLINE_P_LEN]
  d_best = max(adm)
  assert d_best == HEADLINE_D
  need = (d_best * ((p - 1) ** 2)) // 2 + 1
  t5, t6 = [], []
  small_ps = (3, 5, 7, 11, 13, 17, 19, 23, 29, 31)
  c_max_5 = ((1 << 63) * 1000 // 5370 - 1) // HEADLINE_CRT_STEP
  cands = mexp = 0
  for c_val in range(c_max_5, 195, -1):
    cands += 1
    qv = c_val * HEADLINE_CRT_STEP + 1
    if 5370 * qv < 1000 * (1 << 63) and all(qv % sp != 0 for sp in small_ps):
      mexp += 1
      if pow(2, qv - 1, qv) == 1:
        mexp += 25
        if is_prime_det64(qv):
          pfacs = sorted(set(_factor_small(c_val)) | {2, 3, 5})
          gs = next(cg for cg in range(2, 500) if all(pow(cg, (qv - 1) // pf, qv) != 1 for pf in pfacs))
          if 6135 * qv < 1000 * (1 << 63): t6.append((c_val, qv, gs))
          else: t5.append((c_val, qv, gs))
  best = None
  for n6 in range(min(HEADLINE_T_CRT, len(t6)), -1, -1):
    n5 = HEADLINE_T_CRT - n6
    if n5 > len(t5): continue
    cand = (t5[-n5:] if n5 > 0 else []) + t6[:n6]
    pr = 1
    for _, qv, _ in cand: pr *= qv
    if pr > need: best = cand; break
  assert best is not None and best == list(CRT14_PRIME_SPECS)
  c_p = 1
  while True:
    cand_p = (1 << 191) - c_p
    if all(cand_p % sp != 0 for sp in small_ps) and pow(2, cand_p - 1, cand_p) == 1 and is_prime_det64(cand_p):
      break
    c_p += 2
  assert (c_p, cand_p) == (P191_C, P191_PRIME) and math.gcd(5, cand_p - 1) == 1
  ir_b = trial_steps * 20 + len(divs) * 50 + cands * 100 + mexp * 4000 + 2_000_000
  assert ir_b <= 100_000_000
  return {"matches_ledger_constants_exact": True, "online_construct_ir_bound": ir_b, "within_100m_budget": True}
def _check_all_ir_fields_live_wired() -> dict:
  """t10g fail-closed check: 100% of ir_* fields in CyclicCorrH4Profile must be live-referenced
    in BOTH ledger.py (beyond field definition) AND the kernel auditors."""
  led_txt = open(os.path.join(_DIR, "ledger.py"), "r", encoding="ascii").read()
  aud_txt = "\n".join(
    open(os.path.join(_DIR, fn), "r", encoding="ascii").read()
    for fn in ("arm64_kernel_audit.py", "legal_stack_v52_audit.py", "v61_audit.py")
  )
  ir_flds = [f.name for f in dc_fields(CyclicCorrH4Profile) if f.name.startswith("ir_")]
  arch_consts = {"ir_gate", "ir_setup_val_final", "ir_hop_barrier"}
  unwired_led = [f for f in ir_flds if f"self.{f}" not in led_txt and f"prof.{f}" not in led_txt]
  unwired_aud = [f for f in ir_flds if f not in arch_consts and f not in aud_txt]
  assert not unwired_led, f"t10g unwired ledger ir_* fields: {unwired_led}"
  assert not unwired_aud, f"t10g unwired auditor ir_* fields: {unwired_aud}"
  return {"ir_fields_total": len(ir_flds), "unwired_led": unwired_led, "unwired_aud": unwired_aud}
def main() -> None:
  t0 = time.perf_counter()
  raw = sys.stdin.read().strip()
  inp = json.loads(raw) if raw else {}
  quick = bool(inp.get("quick", True))
  mode = inp.get("mode", "default")
  VALID_MODES = ("verify", "default", "diagnostics", "kernels", "sensitivity", "ablation")
  if mode not in VALID_MODES:
    raise AssertionError(f"unknown mode {mode!r}")
  sub_path = os.path.join(_DIR, "submission.json")
  sub_txt = open(sub_path, "r", encoding="ascii").read()
  sub_doc = json.loads(sub_txt)
  if set(sub_doc.keys()) != {"version", "title", "claims", "experiments"}:
    raise AssertionError(f"submission.json keys mismatch: {sorted(sub_doc.keys())}")
  cl0 = sub_doc["claims"][0]
  s_num, s_den = int(cl0["score"]["numerator"]), int(cl0["score"]["denominator"])
  if s_den <= 0 or s_num * CLAIM_SCORE_DEN != CLAIM_SCORE_NUM * s_den:
    raise AssertionError(f"submission.json score {s_num}/{s_den} != {CLAIM_SCORE_NUM}/{CLAIM_SCORE_DEN}")
  claim_s = f"{CLAIM_SCORE:.6f}"
  ram_s = f"2^{DECLARED_RAM_CEIL6_NUM / 1e6:.6f} B"
  pp_s = f"2^{DECLARED_PREPROC_CEIL6_NUM / 1e6:.6f} units"
  if (
    TRACK_ID not in cl0["statement"] or claim_s not in sub_doc["title"]
    or claim_s not in cl0["statement"] or ram_s not in cl0["statement"]
    or pp_s not in cl0["statement"] or "zero nonuniform advice" not in cl0["statement"]
    or "> 0.39" not in cl0["statement"] or f"C = {C_REF:,}" not in cl0["statement"]
    or "16,000" in sub_txt or "fold_nobar" in sub_txt
  ):
    raise AssertionError("submission.json title/statement/C_REF drift vs v61 ledger")
  if sorted(sub_doc["experiments"][0]["input_schema"].get("required", [])) != ["mode", "quick"]:
    raise AssertionError("input_schema.required must be [quick, mode]")
  if sub_doc["experiments"][0]["input_schema"].get("additionalProperties") is not False:
    raise AssertionError("R14 guard: input_schema.additionalProperties must be False")
  stmt_lo = cl0["statement"].lower()
  if C_REF == 2000 and any(tok in stmt_lo or tok in sub_doc["title"].lower() for tok in ("< 85.00", "sub-85.00", "sub-`85.00`", "< 84.56", "< 84.60", "sub-84.")):
    raise AssertionError("F-05 guard: G1-ECDLP submission.json falsely claims FAPI threshold")
  if C_REF == 20000 and any(tok in stmt_lo or tok in sub_doc["title"].lower() for tok in ("< 87.88", "sub-87.88", "sub-`87.88`", "< 87.89", "sub-87.89", "sub-`87.89`", "sub-87.90", "sub-`87.90`", "sub-87.91", "sub-`87.91`")):
    raise AssertionError("F-05 guard: FAPI submission.json falsely claims G1 threshold")
  for req_sub in ("12*2^30*19*859267*52437899", "25*2^46 = 25*2^15*2^15*2^15*2^1", "c_s*75*2^46+1"):
    if req_sub not in cl0["statement"]:
      raise AssertionError(f"B-04 guard: submission.json missing exact formula {req_sub!r}")
  for bad_tok in ("125527", "1180541", "7472053", "627*2^42", "2^44", "C_ref = 16,000"):
    if bad_tok in sub_txt:
      raise AssertionError(f"B-04 guard: stale/false token {bad_tok!r} in submission.json")
  pkg_bytes = pkg_files = 0
  for fn in os.listdir(_DIR):
    fp = os.path.join(_DIR, fn)
    if os.path.isfile(fp):
      pkg_files += 1
      sz = os.path.getsize(fp)
      if sz > 65536:
        raise AssertionError(f"Oversize file {fn}: {sz}")
      pkg_bytes += sz
  if pkg_files > 32 or pkg_bytes > 990000:
    raise AssertionError(f"Envelope violation: files={pkg_files}, bytes={pkg_bytes}")
  bp4_rej = False
  try:
    certify_v61_uncond_fixu_probability(use_m4_bp=True, assert_floor=False)
  except ValueError:
    bp4_rej = True
  if not bp4_rej:
    raise AssertionError("Zero-BP4 guard failed")
  wired_res = _check_all_ir_fields_live_wired()
  online_res = construct_online_parameters_from_pr(BLS_P, BLS_R, BLS_U)
  odd_res = verify_odd_prime_chain()
  dag_res = certify_v61_dag_mod_H(V61_2M_DAG_NODES, V61_2M_EDGES, HEADLINE_D)
  ledger_res = evaluate_headline()
  proof_txt = open(os.path.join(_DIR, "proof.md"), "r", encoding="ascii").read()
  for c_s, q_s, _ in CRT14_PRIME_SPECS:
    if f"{q_s:,}" not in proof_txt:
      raise AssertionError(f"proof.md missing prime c={c_s}")
  if f"{int(ledger_res['total_ir_str']):,}" not in proof_txt or f"{int(ledger_res['core_ir_without_stream_str']):,}" not in proof_txt:
    raise AssertionError("proof.md E[W]/T_exp drift vs live ledger")
  if "p_cov_uncond >= 1.000000000" in proof_txt or "16,000" in proof_txt or "H-FP" not in proof_txt:
    raise AssertionError("proof.md F-04/C_REF/H-FP guard failed")
  proof_lo = proof_txt.lower()
  if C_REF == 2000 and any(tok in proof_lo for tok in ("< 85.00", "sub-`85.00`", "sub-85.00", "sub-`84.", "sub-84.")):
    raise AssertionError("F-05 guard: G1-ECDLP proof.md falsely claims sub-85.00")
  if C_REF == 20000 and any(tok in proof_lo for tok in ("< 87.88", "sub-87.88", "sub-`87.88`", "< 87.89", "sub-87.89", "sub-`87.89`", "sub-87.90", "sub-`87.90`", "sub-87.91", "sub-`87.91`")):
    raise AssertionError("F-05 guard: FAPI proof.md falsely claims G1 threshold")
  for req_pm in ("12 * 2^30 * 19 * 859267 * 52437899", "25 * 2^46 = 25 * 2^15 * 2^15 * 2^15 * 2^1", "c_s * 75 * 2^46 + 1", f"C = {C_REF:,}"):
    if req_pm not in proof_txt:
      raise AssertionError(f"B-04 guard: proof.md missing exact formula {req_pm!r}")
  for bad_tok in ("125527", "1180541", "7472053", "627 * 2^42", "2^44"):
    if bad_tok in proof_txt:
      raise AssertionError(f"B-04 guard: stale/false token {bad_tok!r} in proof.md")
  m_sec1 = re.search(r"## 1\. Executive Summary.*?\n## 2\.", proof_txt, re.S)
  assert m_sec1 is not None, "proof.md Sec 1 not found"
  sec1_txt = m_sec1.group(0)
  ub_s = f"{ledger_res['exact_ceil6_num'] / 1e6:.6f}"
  p_run_s = f"{ledger_res['probability']['p_run_lb_floor9']:.9f}"
  p_succ_s = f"{ledger_res['probability']['p_succ_lb_floor9']:.9f}"
  headroom_s = f"{256.0 - ledger_res['per_node_peak_tib_ceil3']:.3f}"
  for req_tok in (
    f"**`{claim_s}`**",
    f"Exact UB `{ub_s}`",
    f"{ledger_res['per_node_peak_tib_ceil3']:.3f} TiB/node",
    f"`{headroom_s} TiB/node` headroom",
    f"2^{ledger_res['memory_log2_bytes_ceil6']:.6f} B",
    f"2^{ledger_res['preprocessing_log2_ceil6']:.6f}",
    p_run_s,
    p_succ_s,
    f"`{PROF_V80_SOA4.ir_v61_crt_p191_fast} Ir` v8.0-A",
    f"`{PROF_LS64.ir_v61_crt_p191_fast} Ir` LS64",
  ):
    if req_tok not in sec1_txt:
      raise AssertionError(f"V05/m-01 guard: proof.md Sec 1 drift (missing {req_tok!r})")
  prun_hits = re.findall(r"(?<!\*\s)p_run(?:_lb)?\s*>=\s*([0-9]+\.[0-9]+)", proof_txt)
  prun_tbl = re.findall(r"Ungated run success probability[^|]*\|\s*`>=\s*([0-9]+\.[0-9]+)`", proof_txt)
  assert len(prun_hits) >= 3 and len(prun_tbl) == 1 and all(v == p_run_s for v in prun_hits + prun_tbl), f"M-01 guard: proof.md p_run drift {prun_hits + prun_tbl} != {p_run_s}"
  psucc_hits = re.findall(r"p_succ(?:_lb)?\s*(?:=\s*p_gate\s*\*\s*p_run\s*)?>=\s*([0-9]+\.[0-9]+)", proof_txt)
  psucc_tbl = re.findall(r"End-to-end success probability[^|]*\|\s*`>=\s*([0-9]+\.[0-9]+)\s*>\s*0\.39`", proof_txt)
  assert len(psucc_hits) >= 2 and len(psucc_tbl) == 1 and all(v == p_succ_s for v in psucc_hits + psucc_tbl), f"M-01 guard: proof.md p_succ drift {psucc_hits + psucc_tbl} != {p_succ_s}"
  hr_hits = re.findall(r"`(?:>\s*)?([0-9]+\.[0-9]+)\s*TiB/node`\s*headroom", proof_txt)
  assert len(hr_hits) == 2 and all(v == headroom_s for v in hr_hits) and proof_txt.count(f"`{headroom_s} TiB/node` headroom") == 2, f"B-01/M-01 guard: proof.md RAM headroom drift {hr_hits} != {headroom_s}"
  m51 = re.search(r"### 5\.1.*?\|\s*\*\*Total Gated Expected", proof_txt, re.S)
  assert m51 is not None, "proof.md Sec 5.1 not found"
  rows51 = re.findall(r"^\|[^|]*\|\s*`([0-9,]+)`\s*\|\s*`([0-9.]+)%`\s*\|\s*$", m51.group(0), re.M)
  tot = int(ledger_res["total_ir_str"])
  assert rows51 and sum(int(x.replace(",", "")) for x, _ in rows51) == tot
  for ir_s, pct_s in rows51:
    assert abs(int(ir_s.replace(",", "")) / tot * 100.0 - float(pct_s)) <= 0.01
  sens = ledger_res["sensitivity"]
  prim_led = sens["primary_ls64_v61_d25x46_linf_eta095"]["time_log2"]
  m6 = re.search(r"## 6\. Complete Sensitivity Matrix.*?\n\n(?=#|\Z)", proof_txt, re.S)
  assert m6 is not None, "proof.md Sec 6 not found"
  rows6 = re.findall(r"\|[^|]*\|\s*\*{0,2}`([0-9.]+)`\*{0,2}\s*\|\s*\*{0,2}`([+-]?[0-9.]+)`\*{0,2}\s*\|\s*`[0-9.]+`\s*\|", m6.group(0))
  assert len(rows6) >= 16
  led_deltas = [v["delta_vs_primary"] for v in sens.values()]
  for a_s, d_s in rows6:
    a, d = float(a_s), float(d_s)
    assert abs(a - (prim_led + d)) <= 2e-6 and min(abs(d - ld) for ld in led_deltas) <= 2e-6
  if f"`{PROF_V80_SOA4.ir_v61_crt_p191_fast} Ir` CRT14-V61" not in m6.group(0):
    raise AssertionError("m-01 guard: proof.md Sec 6 CRT14-V61 v8.0-A Ir drift vs PROF_V80_SOA4")
  enc_doc = json.loads(open(os.path.join(_DIR, "encoding_audit.json"), "r", encoding="ascii").read())
  assert len(enc_doc["files"]) == 14
  tot_syms = 0
  for sname, sinfo in enc_doc["files"].items():
    raw_s = open(os.path.join(_DIR, sname), "rb").read()
    assert len(raw_s) <= 65536 and hashlib.sha256(raw_s).hexdigest() == sinfo["sha256"]
    for tres in sinfo["clang_targets"].values():
      assert tres["exit_code"] == 0 and tres["stderr_bytes"] == 0
    tot_syms += len(sinfo["symbols"])
  assert tot_syms == 115
  crt14_res = verify_crt14_kummer_and_ntt(quick=quick)
  hyp_res = verify_hypercube_subcube_and_schedule(quick=quick)
  arm64_res = verify_arm64_scalar_kernels()
  v52_res = verify_legal_stack_v52_kernels(quick=quick, base_dir=_DIR)
  v61_res = verify_v61_kernels(quick=quick, base_dir=_DIR)
  P48 = 1 << 48
  m_v52 = v52_res["v52_measured_ir"]
  exp_l2l5 = P48 * (L2C_ROWS_NODE * m_v52["_tbld_cmq14_13x30_step_ls64_asm"] + L5_ROWS_NODE * m_v52["_tbld_modp6_step_ls64_asm"])
  exp_l3a = P48 * L3A_V61_ROWS_NODE * PROF_LS64.ir_v61_tbld_l3a_packq
  exp_r384 = P48 * RED384_TOTAL_ROWS * m_v52["_tbld_modp6_step_ls64_asm"]
  exp_ftw = P48 * V61_FUSED_TW_PAIRS_NODE * PROF_LS64.ir_v53_tw_gen_pair
  exp_p191 = P48 * V61_P191_TBL64_ROWS_NODE * PROF_LS64.ir_v61_tbld_p191_64b
  exp_chz = P48 * (CHAIN_HASH_B // 8) * PROF_LS64.ir_v56_ch_zero_per64B
  assert int(ledger_res["l2c_l5_build_ir_str"]) == exp_l2l5
  assert int(ledger_res["l3a_v61_build_ir_str"]) == exp_l3a >= P48 * L3A_V61_ROWS_NODE * v61_res["v61_l3a_packq_bld_ir"] > 0
  assert int(ledger_res["v53_red384_build_ir_str"]) == exp_r384
  assert int(ledger_res["v61_fused_tw_build_ir_str"]) == exp_ftw > 0
  assert int(ledger_res["v61_p191_tbl_build_ir_str"]) == exp_p191 >= P48 * V61_P191_TBL64_ROWS_NODE * v61_res["v61_p191_64b_bld_ir"] > 0
  assert int(ledger_res["v61_p191_bytes_node"]) == V61_P191_TBL64_BYTES_NODE
  assert int(ledger_res["v56_ch_zero_build_ir_str"]) == exp_chz > 0
  assert int(ledger_res["priv_tbl_build_ir_str"]) == exp_l2l5 + exp_l3a + exp_r384 + exp_ftw + exp_p191
  assert int(ledger_res["v61_all_priv_bytes_node"]) == V61_PRIV_TBL_BYTES_NODE
  assert int(ledger_res["l2c_bytes_node"]) == L2C_BYTES_NODE and int(ledger_res["l5_bytes_node"]) == L5_BYTES_NODE and int(ledger_res["l3a_v61_bytes_node"]) == L3A_V61_BYTES_NODE
  assert int(ledger_res["peak_ckpt_bytes_node"]) > 0 and V56_CKPT_A_BYTES_ORBIT == 576 and V56_CKPT_B_BYTES_ORBIT >= 4096
  assert PROF_LS64.ir_v56_ckpt_io >= 2 * v61_res["v61_measured"]["_v56_ckpt_576b_copy_ls64_asm"]["ir"]
  assert PROF_LS64.ir_v56_preeval_io >= v61_res["v61_measured"]["_v58_preeval_1728b_copy_ls64_asm"]["ir"]
  assert PROF_LS64.ir_v56_ch_tag167_verify >= v61_res["v61_measured"]["_chain_hash_tag167_cmp_v56_asm"]["ir"]
  assert PROF_LS64.comb_joint_elem_bytes >= 1216 and PROF_V80_SOA4.comb_joint_elem_bytes >= 1216
  assert PROF_LS64.ir_v61_l2_norm_cert >= v61_res["v61_l2_norm_cert_ir"]
  assert 0.99999999 <= ledger_res["probability"]["p_cov_uncond_lb_float"] < 1.0
  assert ledger_res["probability"]["q_v127_coll"] == 0 and ledger_res["probability"]["knuth5_cond_mult_applied"] is True
  assert ledger_res["probability"]["p_cu191_markov_le_2e6"] is True and ledger_res["probability"]["p_cu191_markov_float"] > 0.0
  assert ledger_res["probability"]["p_run_lb_floor9"] >= 0.999821 and ledger_res["probability"]["p_succ_lb_floor9"] >= 0.390000001
  assert ledger_res["per_node_peak_tib_ceil3"] <= 207.000
  chained_res = chained_ntt.run(quick=quick)
  pyecc_res = verify_production_pyecc_interop(quick=quick)
  e2e_res = verify_e2e_suite(quick=quick)
  out = {
    "track_id": TRACK_ID, "candidate": "bls-v61-stacked", "quick": quick, "mode": mode,
    "envelope_file_count": pkg_files, "envelope_total_bytes": pkg_bytes,
    "t10g_live_wired_ir": wired_res,
    "zero_bp4_positive_guard_ok": bp4_rej, "odd_prime_chain": odd_res,
    "v61_2m_dag": dag_res, "online_parameter_construction": online_res,
    "ledger": ledger_res, "crt14_kummer_ntt": crt14_res,
    "hypercube_and_schedule": hyp_res, "arm64_scalar_kernels": arm64_res,
    "legal_stack_v52_kernels": v52_res, "v61_stacked_kernels": v61_res,
    "chained_v61_zero_shim_proof": chained_res, "production_pyecc_interop": pyecc_res,
    "e2e_blind_recovery": e2e_res,
  }
  if SCORING_N > 0:
    verify_wire_codec = importlib.import_module("wire_codec").verify_production_pyecc_interop
    codec_res = verify_wire_codec(quick=quick)
    ledger_128 = evaluate_headline(n_aux=1 << 128, include_sensitivity=False)
    cheon_res = certify_aux_power_negative_bounds(n_aux=SCORING_N, claim_score=CLAIM_SCORE)
    assert codec_res.get("canonical_json_wire_codec_ok") and codec_res.get("streaming_decoder_o1_heap_verified")
    assert int(ledger_128["ir_stream_scan_str"]) == (1 << 128) * 20000
    out["wire_codec_streaming"] = codec_res
    out["cheon_negative_bounds"] = cheon_res
  if mode == "sensitivity":
    assert sens["primary_ls64_v61_d25x46_linf_eta095"]["delta_vs_primary"] == 0.0
    assert sens["track_a_v61_strict_linf_eta095"]["delta_vs_primary"] > 0.0
    assert sens["abl_v60_dag_on_v61_stack"]["delta_vs_primary"] > 0.0
    assert sens["abl_no_v61_dft25_gt"]["delta_vs_primary"] > 0.0
    assert sens["abl_no_v61_crt_fast"]["delta_vs_primary"] > 0.0
    assert sens["abl_no_v61_dft25_inv6x"]["delta_vs_primary"] > 0.0
    assert sens["abl_no_v61_split_c295"]["delta_vs_primary"] > 0.0
    assert sens["abl_no_v61_cmq_fast"]["delta_vs_primary"] > 0.0
    assert sens["abl_no_joint_comb"]["delta_vs_primary"] > 0.0
    assert sens["abl_no_v60_ntt_fused"]["delta_vs_primary"] > 0.0
    assert sens["no_ls64_armv80_v61_d25x46_eta095"]["delta_vs_primary"] > 0.0
    assert sens["v61_d25x46_l2cs_det_eta095"]["delta_vs_primary"] < 0.0
    out["sensitivity_mode_rows"] = {k: v["time_log2"] for k, v in sens.items()}
  elif mode == "ablation":
    r_no_ch = evaluate_headline(prof=replace(PROF_LS64, use_v56_chain_hash=False), include_sensitivity=False, assert_floor=False)
    out["ablation_v61"] = {
      "full_v61_ub": ledger_res["exact_ceil6_num"] / 1e6,
      "abl_v60_dag_ub": sens["abl_v60_dag_on_v61_stack"]["time_log2"],
      "abl_no_v61_dft25_gt_ub": sens["abl_no_v61_dft25_gt"]["time_log2"],
      "abl_no_v61_crt_fast_ub": sens["abl_no_v61_crt_fast"]["time_log2"],
      "abl_no_v61_dft25_inv6x_ub": sens["abl_no_v61_dft25_inv6x"]["time_log2"],
      "abl_no_v61_split_c295_ub": sens["abl_no_v61_split_c295"]["time_log2"],
      "abl_no_v61_cmq_fast_ub": sens["abl_no_v61_cmq_fast"]["time_log2"],
      "abl_no_joint_comb_ub": sens["abl_no_joint_comb"]["time_log2"],
      "abl_no_v60_ntt_fused_ub": sens["abl_no_v60_ntt_fused"]["time_log2"],
      "abl_no_nonbipartite_ub": sens["abl_no_nonbipartite_k8x6_d25x46"]["time_log2"],
      "without_chain_hash_ub": r_no_ch["exact_ceil6_num"] / 1e6,
      "track_a_v61_strict_ub": sens["track_a_v61_strict_linf_eta095"]["time_log2"],
      "l2cs_det_ub": sens["v61_d25x46_l2cs_det_eta095"]["time_log2"],
    }
  elif mode == "kernels":
    out["kernels_mode_measured"] = {
      "base_35_audited": arm64_res["kernels_audited_count"],
      "v52_3_audited": v52_res["v52_symbols_audited"],
      "v61_78_audited": v61_res["v61_symbols_audited"],
      "crt14_p191_fast_ir": v61_res["v61_crt14_p191_fast_ir"],
      "dft25_fwd_gt_6x_gt12": v61_res["v61_measured"]["_ntt60_v61_dft25_fwd_gt_6x_soa8_ls64_asm"]["gt12_per200"],
      "dft25_fwd_gt_5x_gt12": v61_res["v61_measured"]["_ntt60_v61_dft25_fwd_gt_5x_soa8_ls64_asm"]["gt12_per200"],
      "dft25_inv_6x_call1": v61_res["v61_measured"]["_ntt60_v61_dft25_inv_6x_soa8_ls64_asm"]["call_1"],
      "cmq14_v61_linf_ir": v61_res["v61_measured"]["_fp381_cmq14_v61_linf_ls64_asm"]["ir"],
      "cmq14_v61_l2cs_ir": v61_res["v61_measured"]["_fp381_cmq14_v61_l2cs_ls64_asm"]["ir"],
      "l2_norm_cert_ir": v61_res["v61_l2_norm_cert_ir"],
      "part_comb_resp1216_ci16": v61_res["v61_measured"]["_part_comb_resp1216_v61_ls64_asm"]["per_rec_ci16"],
    }
  elif mode == "diagnostics":
    out["diagnostics_breakdown_pct"] = ledger_res["breakdown_pct"]
    out["diagnostics_ram_phases"] = ledger_res["per_node_phases_log2_ceil4"]
  checks_ok = bool(
    bp4_rej and odd_res["zero_4ratio_collisions_mod_H"]
    and odd_res["side_a_8_cosets_distinct"] and odd_res["all_2c_over_pe_distinct"]
    and dag_res["zero_cyclotomic_v12_collisions_bls_r"] and dag_res["zero_duplicate_edges"]
    and dag_res["n_fp12_muls_g1"] == 2
    and online_res["matches_ledger_constants_exact"] and ledger_res["within_claim_exact"]
    and ledger_res["per_node_fits_48bit_va"] and ledger_res["ram_preproc_within_claim_exact"]
    and ledger_res["probability"]["p_run_is_unconditional_zero_hsc"]
    and ledger_res["probability"]["p_run_is_zero_dfull"]
    and ledger_res["probability"]["p_run_is_zero_sidon_credit"]
    and ledger_res["probability"]["p_run_is_zero_joint_comb_credit"]
    and crt14_res["thm32_3level_cyclic_corr_exact"]
    and hyp_res["good_thomas_d25x46_coprime_exact"] and hyp_res["gt_dft25_12_13_split_exact"]
    and hyp_res["pure_r8_r2_split_exact"]
    and arm64_res["all_native_kernels_exact_and_within_budget"]
    and v52_res["v52_static_isa_pass"] and v61_res["v61_static_isa_pass"]
    and v61_res["v61_knuth5_tbl64_proof"]["knuth5_cond_mult_verified_on_all_bounds"]
    and v61_res["v61_knuth5_tbl64_proof"]["chunk12x32b_exact_affine_match"]
    and v61_res["v61_dfull_2m_joint_comb_proof"]["exact_involutions_verified"]
    and v61_res["v61_dfull_2m_joint_comb_proof"]["zero_leakage_into_prun_kgate_psucc"]
    and v61_res["v61_dfull_2m_joint_comb_proof"]["joint_comb_rsr_r1_eq_r0_verified"]
    and v61_res["v61_24stage_interval_all16_proof"]["deterministic_zero_overflow_proved"]
    and v61_res["v61_24stage_interval_all16_proof"]["vp06abcdef_self_falsifiers_proved"]
    and v61_res["v61_24stage_interval_all16_proof"]["vp06g_l3a_amp_215_falsifier_proved"]
    and v61_res["v61_l3a_guard_gaps_ok"] and v61_res["v61_dft25_5x_peak_mon_ok"]
    and chained_res["chained_r8_512pt_ok"] and chained_res["v61_zero_shim_boundaries_ok"]
    and chained_res["dft25_200pt_gt_pruned_conv_ok"] and chained_res["b03_twisted_stage0_to_inv12_gt_ok"]
    and chained_res["selfdual_fp12_e2e_120traces_crt14_ok"]
    and pyecc_res["g0_matches_pyecc_v8_exact"] and e2e_res["all_e2e_blind_recoveries_exact"]
  )
  out["checks_ok"] = checks_ok
  out["all_ok"] = checks_ok
  out["elapsed_sec"] = round(time.perf_counter() - t0, 4)
  if not checks_ok:
    raise AssertionError("One or more bls-v61-stacked checks failed")
  sys.stdout.write(json.dumps(out, sort_keys=True) + "\n")
if __name__ == "__main__":
  main()
