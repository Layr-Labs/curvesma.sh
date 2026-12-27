#!/usr/bin/env python3
"""Standalone verification script for the slim17 clean-room payload package.

Checks package limits/schema/evidence hygiene, payload manifest and symbols,
x18 freedom, canonical <p guard behavior, exact NTT17-aware ledger arithmetic
and negative mutations. Prints JSON and exits nonzero on any failure.
"""
import hashlib
import json
import math
import re
import sys
from fractions import Fraction
from pathlib import Path

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
if (HERE / "submission.json").exists():
    PKG = HERE
elif (HERE / "files" / "submission.json").exists():
    PKG = HERE / "files"
else:
    PKG = HERE
if str(PKG) not in sys.path:
    sys.path.insert(0, str(PKG))
import canon_guard
import ledger
import ledger_prob
import audit_derivations

CHECKS = []


def check(name, cond, detail=""):
    ok = bool(cond)
    CHECKS.append({"name": name, "ok": ok, "detail": str(detail)[:200]})
    return ok


def package_files():
    return sorted(p for p in PKG.iterdir() if p.is_file())


def validate_limits(names_sizes):
    files = list(names_sizes)
    total = sum(s for _, s in files)
    maxf = max((s for _, s in files), default=0)
    errs = []
    if len(files) > 32:
        errs.append("files>32")
    if maxf > 65536:
        errs.append("file>65536")
    if total > 1048576:
        errs.append("total>1048576")
    for n, _ in files:
        if n.endswith((".pyc", ".o")) or n == "__pycache__":
            errs.append("forbidden_artifact")
    return errs


def validate_submission_doc(sub, available_files, claim_c6, claim_num, claim_den):
    errs = []
    if set(sub.keys()) != {"version", "title", "claims", "experiments"}:
        errs.append("top_keys")
    if sub.get("version") != 1:
        errs.append("version")
    claims = sub.get("claims")
    if not isinstance(claims, list) or not claims:
        return errs + ["claims_empty"]
    cl = claims[0]
    if set(cl.keys()) != {"statement", "score", "evidence"}:
        errs.append("claim_keys")
    sc = cl.get("score", {})
    if set(sc.keys()) != {"numerator", "denominator"}:
        errs.append("score_keys")
    else:
        try:
            n, d = int(sc["numerator"]), int(sc["denominator"])
        except Exception:
            return errs + ["score_not_int"]
        if d <= 0 or n <= 0 or math.gcd(n, d) != 1:
            errs.append("score_not_positive_reduced")
        if n != claim_num or d != claim_den:
            errs.append("score_fraction")
    ev = cl.get("evidence")
    if not isinstance(ev, list) or not ev or len(ev) > 32 or len(ev) != len(set(ev)):
        errs.append("evidence_list")
    else:
        for e in ev:
            if e == "submission.json":
                errs.append("submission_json_in_evidence")
            if e not in available_files:
                errs.append("missing_evidence_file")
    st = cl.get("statement", "")
    low = st.lower()
    if "bls12-381-g1-ecdlp-plain" not in st or "C_ref=2000" not in st:
        errs.append("statement_track_or_cref")
    if "resubmission candidate v2" not in low or "pending final independent audit" not in low:
        errs.append("statement_status_marker")
    for req in ("proof.md", "proof_algo.md", "proof_ledger.md", "audit_derivations.py", "kernel_audit.json"):
        if req not in st:
            errs.append("statement_self_contained_refs")
            break
    for bad in ("reports/cr-", "8cc25940", "pass-with-defects", "submission-ready: yes"):
        if bad in low:
            errs.append("statement_external_evidence")
            break
    claim_s = f"{claim_c6 / 1e6:.6f}"
    if claim_s not in st or claim_s not in sub.get("title", ""):
        errs.append("claim_string")
    if len(str(sub.get("title", ""))) < 8:
        errs.append("title")
    exps = sub.get("experiments")
    if not isinstance(exps, list) or not exps:
        errs.append("experiments")
    else:
        ex = exps[0]
        if set(ex.keys()) != {"id", "source", "purpose", "input_schema", "initial_inputs"}:
            errs.append("experiment_keys")
        if ex.get("source") != "evidence.py":
            errs.append("experiment_source")
        sch = ex.get("input_schema", {})
        if set(sch.keys()) != {"type", "required", "additionalProperties", "properties"}:
            errs.append("schema_keys")
        if sch.get("additionalProperties") is not False:
            errs.append("schema_additional_properties")
        if sorted(sch.get("required", [])) != ["mode", "quick"]:
            errs.append("schema_required")
        if set(sch.get("properties", {}).keys()) != {"quick", "mode"}:
            errs.append("schema_properties")
        if ex.get("initial_inputs") != [{"quick": True, "mode": "default"}]:
            errs.append("initial_inputs")
    return errs


def main():
    files = package_files()
    names = [p.name for p in files]
    sizes = [(p.name, p.stat().st_size) for p in files]
    total = sum(s for _, s in sizes)
    led = ledger.CleanLedger()
    suite = led.suite()
    rows = suite["rows"]
    prim = rows["candidate_max_api_guard_eta994"]
    pub = rows["public_best_anchor"]
    claim_c6 = prim["claim_c6"]
    fr = Fraction(claim_c6, 1000000)
    claim_num, claim_den = fr.numerator, fr.denominator

    check("limits/hard_max_files_32", len(files) <= 32, len(files))
    check("limits/hard_max_file_65536", max(s for _, s in sizes) <= 65536, max(s for _, s in sizes))
    check("limits/hard_max_total_1048576", total <= 1048576, total)
    check("limits/exact_32_files", len(files) == 32, len(files))
    check("limits/neg_33_files", "files>32" in validate_limits([(f"f{i}", 1) for i in range(33)] + sizes))
    check("limits/neg_65537_file", "file>65536" in validate_limits(sizes + [("big", 65537)]))
    check("limits/neg_over_1mib", "total>1048576" in validate_limits(sizes + [("x", 1048576)]))

    bad_enc = []
    bad_host = []
    for p in files:
        raw = p.read_bytes()
        if raw.startswith(b"\xef\xbb\xbf") or b"\x00" in raw:
            bad_enc.append(p.name)
        try:
            txt = raw.decode("ascii")
        except UnicodeDecodeError:
            bad_enc.append(p.name)
            continue
        if ("/" + "Users" + "/") in txt:
            bad_host.append(p.name)
        if p.name.endswith((".pyc", ".o")):
            bad_enc.append(p.name)
    check("hygiene/ascii_no_nul_bom", not bad_enc, bad_enc)
    check("hygiene/no_host_paths", not bad_host, bad_host)
    check("hygiene/no_pyc_or_o", not any(n.endswith((".pyc", ".o")) for n in names))

    listed = [x.strip() for x in (PKG / "files.txt").read_text(encoding="ascii").splitlines() if x.strip()]
    check("manifest/files_txt_exact", set(names) - {"files.txt"} == set(listed) and len(listed) == len(set(listed)), len(listed))
    enc = json.loads((PKG / "encoding_audit.json").read_text(encoding="ascii"))
    enc_ok = sorted(k for k in enc["files"].keys()) == sorted(set(names) - {"encoding_audit.json"})
    for fn, info in enc["files"].items():
        if fn in names:
            raw = (PKG / fn).read_bytes()
            enc_ok = enc_ok and info["bytes"] == len(raw) and info["sha256"] == hashlib.sha256(raw).hexdigest()
            enc_ok = enc_ok and info.get("encoding") == "ascii"
    check("manifest/encoding_audit_hashes", enc_ok, len(enc["files"]))

    sub = json.loads((PKG / "submission.json").read_text(encoding="ascii"))
    sub_errs = validate_submission_doc(sub, names, claim_c6, claim_num, claim_den)
    check("schema/submission_valid", not sub_errs, sub_errs)
    check("schema/submission_json_not_in_evidence", "submission.json" not in sub["claims"][0]["evidence"])
    mut = json.loads(json.dumps(sub)); mut["claims"][0]["evidence"] = ["submission.json"]
    check("schema/neg_submission_json_evidence_rejected",
          "submission_json_in_evidence" in validate_submission_doc(mut, names, claim_c6, claim_num, claim_den))
    mut = json.loads(json.dumps(sub)); mut["claims"][0]["score"] = {"numerator": str(claim_c6), "denominator": "1000000"}
    check("schema/neg_unreduced_score_rejected",
          ("score_not_positive_reduced" in validate_submission_doc(mut, names, claim_c6, claim_num, claim_den)) if math.gcd(claim_c6, 1000000) != 1 else True)
    mut = json.loads(json.dumps(sub)); mut["claims"][0]["evidence"] = ["missing.md"]
    check("schema/neg_missing_evidence_rejected",
          "missing_evidence_file" in validate_submission_doc(mut, names, claim_c6, claim_num, claim_den))
    mut = json.loads(json.dumps(sub)); mut["claims"][0]["extra"] = 1
    check("schema/neg_extra_claim_key_rejected",
          "claim_keys" in validate_submission_doc(mut, names, claim_c6, claim_num, claim_den))
    mut = json.loads(json.dumps(sub)); mut["experiments"][0]["input_schema"]["properties"]["bad"] = {"type": "string"}
    check("schema/neg_extra_schema_property_rejected",
          "schema_properties" in validate_submission_doc(mut, names, claim_c6, claim_num, claim_den))
    mut = json.loads(json.dumps(sub)); mut["claims"][0]["statement"] = mut["claims"][0]["statement"].replace("RESUBMISSION CANDIDATE v2", "DRAFT")
    check("schema/neg_missing_status_marker_rejected",
          "statement_status_marker" in validate_submission_doc(mut, names, claim_c6, claim_num, claim_den))

    g = canon_guard.self_test()
    check("guard/self_test", all(ok for _, ok in g), f"{sum(ok for _, ok in g)}/{len(g)}")
    vec = canon_guard.boundary_vectors()
    check("guard/accept_zero_one_halfp_pminus1",
          all(canon_guard.canon_check_ints([vec[n]]) == 0 for n in ("zero", "one", "half_p", "p_minus_1")))
    check("guard/reject_noncanonical",
          all(canon_guard.canon_check_ints([vec[n]]) == 1 for n in ("p", "p_plus_1", "two_p_minus_1", "seven_p", "max_384")))
    mixed = [0] * 11 + [canon_guard.P]
    check("guard/mixed_last_rejected",
          canon_guard.canon_check_limbs([l for v in mixed for l in canon_guard.limbs_of(v)], 12) == 1)
    called = {"n": 0}
    def inner(_):
        called["n"] += 1
        return ["changed"]
    st, out = canon_guard.guarded_call_ints([canon_guard.P], inner, ["sentinel"])
    check("guard/reject_uncalled_untouched", st == 1 and called["n"] == 0 and out == ["sentinel"])
    check("guard/cost_leaf_255", canon_guard.guard_cost_accepted(24) == 255)
    check("guard/cost_12_133", canon_guard.guard_cost_accepted(12) == 133)
    check("guard/standalone_13n9", canon_guard.guard_standalone_cost(12) == 165 and canon_guard.guard_standalone_cost(24) == 321)

    check("ledger/suite_integrity", all(suite["integrity"].values()), suite["integrity"])
    check("ledger/public_anchor_total", pub["total_ir"] == 330709886756219094292969048097, pub["total_ir"])
    check("ledger/public_anchor_claim", pub["claim_c6"] == 87095697 and pub["certify_claim_c6"] and not pub["certify_claim_c6_minus_1"], pub["claim_c6"])
    check("ledger/candidate_certificate", prim["certify_claim_c6"] and not prim["certify_claim_c6_minus_1"], prim["claim_c6"])
    check("ledger/candidate_score_matches_submission",
          int(sub["claims"][0]["score"]["numerator"]) == claim_num
          and int(sub["claims"][0]["score"]["denominator"]) == claim_den
          and int(sub["claims"][0]["score"]["numerator"]) * 1000000 == claim_c6 * int(sub["claims"][0]["score"]["denominator"]))
    cr = led.core["candidate_rates"]
    cmax = cr["candidate_max"]
    check("ledger/candidate_rates_match_core",
          prim["leaf_ir"] == cmax["leaf"] and prim["cyclo_ir"] == cmax["cyclo"] and prim["kcm_ir"] == cmax["kcm"])
    check("ledger/api_guard_charged",
          prim["extra_root_ir"] == cr["api_guard_ir"]["typical_root_24coord"] == 108
          and rows["candidate_max_boundary_guard_eta994"]["extra_root_ir"] == cr["api_guard_ir"]["boundary_root_24coord"] == 326)
    check("ledger/ntt17_mode_applied", prim["ntt_mode"] == "ntt17" and prim["field_mul_mont"] == 394)
    check("ledger/avg_pin_matches_integrate18_final",
          cr["candidate_avg"]["kcm"] == 4368
          and rows["candidate_avg_api_guard_eta994"]["total_ir"] == 330255765637901878836468861792
          and rows["candidate_avg_api_guard_eta994"]["claim_c6"] == 87093715,
          [cr["candidate_avg"], rows["candidate_avg_api_guard_eta994"]["claim_c6"]])
    check("ledger/eta_ladder_monotone",
          prim["claim_c6"] <= rows["candidate_eta990"]["claim_c6"]
          <= rows["candidate_eta985"]["claim_c6"] <= rows["candidate_zero_hsc"]["claim_c6"])
    r_extra0 = led.evaluate_rates(cmax["leaf"], cmax["cyclo"], cmax["kcm"], extra_root_ir=0)
    check("ledger/api_guard_changes_total_and_claim",
          r_extra0["total_ir"] == prim["total_ir"] - 108 and r_extra0["claim_c6"] <= prim["claim_c6"])
    # Independent refined-preproc anchor from own cr-integrate17 max row (L=15152, field=394)
    p_anchor = led.resource.preproc_refined(15152, 394)
    check("preproc/refined_integrate17_anchor",
          p_anchor["preproc_run_ir"] == 1133454339861474379959401788
          and p_anchor["bsgs_step"] == 122750
          and p_anchor["preproc_total_ir"] == 1713124825638877290495785788)
    p = suite["probability"]
    check("prob/p_run_floor9", abs(p["p_run_floor9"] - 0.999468508) < 1e-12)
    check("prob/p_gate_floor9", abs(p["p_gate_floor9"] - 0.390207393) < 1e-12)
    check("prob/p_succ_floor9_ge_039", abs(p["p_succ_floor9"] - 0.390000001) < 1e-12 and p["p_succ_floor9"] >= 0.39)
    check("prob/K_minimal_and_margin", p["K_minimal"] and p["p_succ_margin_positive"] and p["residual_closure_positive"])
    check("prob/K_gate_hex", p["K_gate_hex"] == "0x63e4a1b7ee7f6dc23dfc3ab4b1bf95c9", p["K_gate_hex"])
    mem = prim["memory"]
    check("ram/peak_node_2p63_515011", round(mem["peak_node_log2_ceil6"] * 1e6) == 63515011 and mem["fits_node_cap_2p64"])
    check("ram/peak_global_2p95_515011", round(mem["peak_global_log2_ceil6"] * 1e6) == 95515011 and mem["fits_global_cap_2p100"])
    check("preproc/refined_ceil6_present",
          abs(prim["preproc"]["preproc_run_log2_over_2000"] - 78.893303) < 1e-6
          and abs(prim["preproc"]["preproc_total_log2_over_2000"] - 79.475078) < 1e-6)

    km = json.loads((PKG / "kernels.json").read_text(encoding="ascii"))
    km_dump = json.dumps(km)
    check("payload/status_resubmission_v2_pending_audit",
          km["status"] == "RESUBMISSION_CANDIDATE_V2_PENDING_FINAL_AUDIT"
          and "resubmission candidate v2" in km["payload_status"].lower()
          and "pending final independent audit" in km["payload_status"].lower()
          and all(b not in km_dump for b in ("FINAL CLEAN-ROOM CANDIDATE", "SUBMISSION-READY: YES", "PASS-with-defects", "8cc25940", "reports/cr-", "agents/cr-")))
    check("payload/rates_manifest_match_ledger",
          km["candidate_rates"]["candidate_max"] == cmax
          and km["candidate_rates"]["candidate_avg"] == cr["candidate_avg"])
    man = km["payload_manifest"]
    check("payload/files_present", all(fn in names for fn in man["files"]) and len(man["files"]) >= 10, len(man["files"]))
    check("payload/chunks_le_64kib",
          all((PKG / rec["file"]).stat().st_size <= 65536
              for g in ("leaf_chunks", "kcm_chunks", "cyclo_chunks") for rec in man[g]))
    check("payload/chunk_hashes",
          all(hashlib.sha256((PKG / rec["file"]).read_bytes()).hexdigest() == rec["sha256"]
              for g in ("leaf_chunks", "kcm_chunks", "cyclo_chunks") for rec in man[g]))
    check("payload/ntt_hash",
          hashlib.sha256((PKG / "ntt_e6.s").read_bytes()).hexdigest() == man["ntt_e6"]["_file"]["sha256"])
    check("payload/guard_hash",
          hashlib.sha256((PKG / "canon_guard_wrap.s").read_bytes()).hexdigest() == man["guard"]["sha256"])
    check("payload/rodata_gen_hash",
          hashlib.sha256((PKG / "rodata_gen.py").read_bytes()).hexdigest() == man["rodata_gen"]["sha256"])
    all_s = "\n".join((PKG / fn).read_text(encoding="ascii") for fn in man["files"] if fn.endswith(".s"))
    req_syms = ["leaf16_eval5_red384_w48", "cyclo16_sqr_w48", "wsd16_kummer_w48", "kcm16_wsd6_cmq_w48",
                "lz_l6_mul12_c17", "lz_l6_mul12_c17_ls64", "lz_l6_mul12_c17_sa", "lz_l6_mul12_c17_sa_ls64",
                "radix8_e6_fwd", "radix8_e6_inv", "radix8_e6_untw_fwd", "radix8_e6_untw_inv",
                "canon_check_w8", "leaf16_eval5_red384_w48_g", "cyclo16_sqr_w48_g",
                "wsd16_kummer_w48_g", "kcm16_wsd6_cmq_w48_g"]
    check("payload/all_production_symbols", all(s in all_s for s in req_syms),
          [s for s in req_syms if s not in all_s])
    check("payload/no_alternate_w8_symbols",
          ".global leaf16_eval5_red384_w8" not in all_s
          and ".global kcm16_wsd6_cmq_w48z" not in all_s
          and ".global wsd16_kummer_w8" not in all_s)
    ntt_txt = (PKG / "ntt_e6.s").read_text(encoding="ascii")
    ntt_lines = ntt_txt.splitlines()
    check("payload/ntt_macro_compacted",
          len([l for l in ntt_lines if l.strip().startswith(".rept ")]) == 4
          and not any(re.match(r"^\s*// group \d+\s*$", l) for l in ntt_lines))
    code_lines = []
    for line in all_s.splitlines():
        code = line.split("//")[0]
        if ".quad" in code:
            continue
        code_lines.append(code)
    x18_lines = sum(1 for line in code_lines if re.search(r"\bx18\b", line))
    ls64_bad = 0
    for line in code_lines:
        for m in re.finditer(r"\b(ld64b|st64b)\s+x(\d+)\s*,\s*\[x(\d+)", line):
            op, dst, base = m.group(1), int(m.group(2)), int(m.group(3))
            width = 8 if op == "ld64b" else 4
            if base == 18 or (dst <= 18 < dst + width):
                ls64_bad += 1
    check("payload/zero_x18_instructions", x18_lines == 0, x18_lines)
    check("payload/zero_x18_ls64_blocks", ls64_bad == 0, ls64_bad)
    check("payload/x18_free_manifest", km["canonical_guard"].get("no_x18") is True and ".Llz_negH" in (PKG / "rodata_gen.py").read_text(encoding="ascii"))
    check("payload/guard_wrappers_manifest",
          set(km["canonical_guard"]["native_wrappers"]) <= set(req_syms))
    proof_txt = (PKG / "proof.md").read_text(encoding="ascii")
    km_txt = json.dumps(km)
    check("docs/kcm_bound_and_ntt_64b_abi",
          "KCM worst-case branch bound UNPROVEN" in proof_txt
          and "4688" in proof_txt and "64-byte" in proof_txt and "twiddle" in proof_txt
          and "UNPROVEN" in km_txt and "4688" in km_txt and "64-byte" in km_txt
          and "twiddle" in km_txt)
    pa_txt = (PKG / "proof_algo.md").read_text(encoding="ascii")
    pl_txt = (PKG / "proof_ledger.md").read_text(encoding="ascii")
    ka = json.loads((PKG / "kernel_audit.json").read_text(encoding="ascii"))
    audit = audit_derivations.run_checks()
    check("docs/self_contained_proofs_and_audit_replay",
          "RESUBMISSION CANDIDATE v2" in proof_txt
          and "pending final independent audit" in proof_txt.lower()
          and "proof_algo.md" in proof_txt and "proof_ledger.md" in proof_txt
          and "audit_derivations.py" in proof_txt and "kernel_audit.json" in proof_txt
          and all(len((PKG / fn).read_bytes()) <= 65536 for fn in ("proof.md", "proof_algo.md", "proof_ledger.md"))
          and all(b not in t for t in (proof_txt, pa_txt, pl_txt, json.dumps(ka))
                  for b in ("PASS-with-defects", "SUBMISSION-READY: YES", "8cc25940", "reports/cr-final", "agents/cr-"))
          and ka.get("status") == "RESUBMISSION_CANDIDATE_V2_PENDING_FINAL_AUDIT"
          and audit.get("all_ok") is True)

    bad = [c for c in CHECKS if not c["ok"]]
    out = {
        "schema": "cr-slim17-payload/verify-v2",
        "all_pass": not bad,
        "passed": len(CHECKS) - len(bad),
        "total": len(CHECKS),
        "package": {"files": len(files), "total_bytes": total, "max_file_bytes": max(s for _, s in sizes)},
        "claim": {"claim_c6": claim_c6, "fraction": f"{claim_num}/{claim_den}", "total_ir": prim["total_ir"]},
        "failed": bad,
        "checks": CHECKS,
    }
    print(json.dumps(out, indent=2, sort_keys=True))
    raise SystemExit(1 if bad else 0)


if __name__ == "__main__":
    main()
