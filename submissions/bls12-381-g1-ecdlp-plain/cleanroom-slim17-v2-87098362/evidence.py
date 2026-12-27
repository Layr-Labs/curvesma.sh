"""Self-contained evidence harness for the slim17 clean-room payload package.

Reads a JSON object {"quick": bool, "mode": enum} on stdin and prints a JSON
report. Performs schema, package-limit, hygiene, payload-manifest, x18,
canonical guard and exact NTT17-aware ledger/probability/RAM checks.
No external imports.
"""
import hashlib
import json
import math
import re
import sys
import time
from fractions import Fraction
from pathlib import Path

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
# In the execution snapshot, entrypoint.py sits at /snapshot/entrypoint.py
# while the original package files (including submission.json) are under
# /snapshot/files/. Support both that layout and an in-place package run.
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

TRACK_ID = "bls12-381-g1-ecdlp-plain"
VALID_MODES = ("verify", "default", "diagnostics", "kernels", "sensitivity", "ablation")
TOP_EXACT_UB = "87.100177332802"


def _fail(msg):
    raise AssertionError(msg)


def hygiene_snapshot():
    entries = sorted(p for p in PKG.iterdir() if p.is_file())
    files = [p.name for p in entries]
    if "submission.json" not in files:
        _fail("submission.json missing")
    if len(files) > 32:
        _fail(f"file count {len(files)} > limit 32")
    total = 0
    sha = {}
    for p in entries:
        raw = p.read_bytes()
        total += len(raw)
        if len(raw) > 65536:
            _fail(f"file too large: {p.name} {len(raw)}")
        if raw.startswith(b"\xef\xbb\xbf") or b"\x00" in raw:
            _fail(f"NUL/BOM in {p.name}")
        try:
            txt = raw.decode("ascii")
        except UnicodeDecodeError:
            _fail(f"non-ASCII in {p.name}")
        if p.name.endswith((".pyc", ".o")) or "__pycache__" in str(p):
            _fail(f"forbidden artifact {p.name}")
        if ("/" + "Users" + "/") in txt:
            _fail(f"hardcoded host path in {p.name}")
        sha[p.name] = hashlib.sha256(raw).hexdigest()
    if total > 1048576:
        _fail(f"total bytes {total} > hard 1048576")
    return {"n_files": len(files), "total_bytes": total, "sha256": sha,
            "files": files, "max_file_bytes": max(len(p.read_bytes()) for p in entries)}


def check_inventory(hyg):
    names = set(hyg["files"])
    listed = [ln.strip() for ln in (PKG / "files.txt").read_text(encoding="ascii").splitlines() if ln.strip()]
    if len(listed) != len(set(listed)):
        _fail("duplicate line in files.txt")
    if names - {"files.txt"} != set(listed):
        _fail(f"files.txt mismatch: diff={sorted((names - {'files.txt'}) ^ set(listed))}")
    enc = json.loads((PKG / "encoding_audit.json").read_text(encoding="ascii"))
    want_files = sorted(names - {"encoding_audit.json"})
    if sorted(enc["files"].keys()) != want_files:
        _fail("encoding_audit.json file list mismatch")
    for fn, info in enc["files"].items():
        raw = (PKG / fn).read_bytes()
        if info["bytes"] != len(raw) or info["sha256"] != hyg["sha256"][fn]:
            _fail(f"encoding_audit hash mismatch for {fn}")
        if info.get("encoding") != "ascii":
            _fail(f"encoding_audit encoding for {fn}")
    return {"files_txt_entries": len(listed), "encoding_audit_entries": len(enc["files"]), "hashes_match": True}


def check_submission(hyg, claim_c6, claim_num, claim_den, exact_ub):
    sub = json.loads((PKG / "submission.json").read_text(encoding="ascii"))
    if set(sub.keys()) != {"version", "title", "claims", "experiments"}:
        _fail("submission.json top-level keys")
    if sub["version"] != 1:
        _fail("submission version")
    claims = sub["claims"]
    if not isinstance(claims, list) or not claims:
        _fail("claims must be non-empty list")
    cl = claims[0]
    if set(cl.keys()) != {"statement", "score", "evidence"}:
        _fail("claim keys")
    if set(cl["score"].keys()) != {"numerator", "denominator"}:
        _fail("score keys")
    num, den = cl["score"]["numerator"], cl["score"]["denominator"]
    if not (isinstance(num, str) and isinstance(den, str)):
        _fail("score numerator/denominator must be strings")
    num_i, den_i = int(num), int(den)
    if den_i <= 0 or num_i <= 0 or math.gcd(num_i, den_i) != 1:
        _fail("score must be positive reduced rational")
    if num_i != claim_num or den_i != claim_den:
        _fail("claim fraction mismatch")
    if num_i * 1000000 != claim_c6 * den_i:
        _fail("claim fraction does not match claim_c6")
    ev = cl["evidence"]
    if not isinstance(ev, list) or not ev or len(ev) > 32 or len(ev) != len(set(ev)):
        _fail("bad evidence list")
    for e in ev:
        if e == "submission.json":
            _fail("submission.json forbidden in claim.evidence")
        if e not in hyg["files"]:
            _fail(f"missing evidence file {e}")
    for req in ("proof.md", "proof_algo.md", "proof_ledger.md", "audit_derivations.py", "kernel_audit.json", "data_core.json", "data_survival.json", "kernels.json", "ledger.py", "ledger_prob.py", "evidence.py", "verify_package.py"):
        if req not in ev:
            _fail(f"evidence list missing {req}")
    stmt = cl["statement"]
    title = sub["title"]
    cs = f"{claim_c6 / 1e6:.6f}"
    low = stmt.lower()
    if TRACK_ID not in stmt or "C_ref=2000" not in stmt:
        _fail("statement missing track/C_ref")
    if cs not in title or cs not in stmt:
        _fail("claim score missing in title/statement")
    if "resubmission candidate v2" not in stmt.lower() or "pending final independent audit" not in stmt.lower():
        _fail("statement must mark resubmission candidate v2 pending final independent audit")
    if "proof_algo.md" not in stmt or "proof_ledger.md" not in stmt or "audit_derivations.py" not in stmt or "kernel_audit.json" not in stmt:
        _fail("statement must reference included self-contained proof/audit files")
    for bad in ("reports/cr-", "8cc25940", "pass-with-defects", "submission-ready: yes"):
        if bad in low:
            _fail(f"statement contains stale/external audit evidence token: {bad}")
    if "0.39" not in stmt:
        _fail("statement missing success probability")
    if exact_ub not in stmt:
        _fail("statement missing exact_ub")
    exp = sub["experiments"]
    if not isinstance(exp, list) or not exp:
        _fail("experiments must be non-empty")
    ex = exp[0]
    if set(ex.keys()) != {"id", "source", "purpose", "input_schema", "initial_inputs"}:
        _fail("experiment keys")
    if ex["source"] != "evidence.py":
        _fail("experiment source")
    schema = ex["input_schema"]
    if set(schema.keys()) != {"type", "required", "additionalProperties", "properties"}:
        _fail("input_schema keys")
    if schema.get("type") != "object" or schema.get("additionalProperties") is not False:
        _fail("input_schema type/additionalProperties")
    if sorted(schema.get("required", [])) != ["mode", "quick"]:
        _fail("input_schema required")
    if set(schema["properties"].keys()) != {"quick", "mode"}:
        _fail("input_schema properties")
    if set(schema["properties"]["mode"]["enum"]) != set(VALID_MODES):
        _fail("input_schema mode enum")
    if schema["properties"]["quick"]["type"] != "boolean" or schema["properties"]["mode"]["type"] != "string":
        _fail("input_schema property types")
    if ex["initial_inputs"] != [{"quick": True, "mode": "default"}]:
        _fail("initial_inputs")
    return sub, claim_c6


def check_guard():
    checks = canon_guard.self_test()
    bad = [n for n, ok in checks if not ok]
    if bad:
        _fail(f"guard self-test failures: {bad}")
    return {"checks": len(checks), "all_pass": True,
            "costs": {"leaf_24": canon_guard.guard_cost_accepted(24),
                      "cyclo_kcm_12": canon_guard.guard_cost_accepted(12)}}


def check_proof(hyg, claim_c6, exact_ub):
    txt = (PKG / "proof.md").read_text(encoding="ascii")
    cs = f"{claim_c6 / 1e6:.6f}"
    need = [TRACK_ID, "C_ref=2000", cs, exact_ub, "RESUBMISSION CANDIDATE v2",
            "pending final independent audit", "proof_algo.md", "proof_ledger.md",
            "audit_derivations.py", "kernel_audit.json", "43549181/500000",
            "UNPROVEN", "4688", "64-byte", "twiddle-table", "canonical",
            "0.39", "p_succ", "2^63.515011", "2^95.515011", "Apache-2.0", "MIT",
            "leaf16_eval5_red384_w48", "kcm16_wsd6_cmq_w48", "rodata_gen.py",
            "NTT17", "H-SC", "x18", "no external"]
    missing = [s for s in need if s not in txt]
    if missing:
        _fail(f"proof.md missing strings: {missing}")
    if "{kr[" in txt or "{hl[" in txt:
        _fail("uninterpolated template token in proof.md")
    for fn in ("proof.md", "proof_algo.md", "proof_ledger.md"):
        raw = (PKG / fn).read_bytes()
        if len(raw) > 65536:
            _fail(f"{fn} >64KiB")
        t = raw.decode("ascii")
        for bad in ("FINAL CLEAN-ROOM CANDIDATE", "SUBMISSION-READY: YES", "PASS-with-defects", "8cc25940", "reports/cr-final", "agents/cr-"):
            if bad in t:
                _fail(f"{fn} contains stale/external audit citation: {bad}")
    pa = (PKG / "proof_algo.md").read_text(encoding="ascii")
    pl = (PKG / "proof_ledger.md").read_text(encoding="ascii")
    for tok in ("H-SC", "eta=497/500", "Dawson", "p_run", "KCM", "V65","success"):
        if tok.lower() not in pa.lower():
            _fail(f"proof_algo.md missing token {tok}")
    for tok in ("cost", "Tab3", "64-byte", "twiddle", "preproc", "memory", "UNPROVEN", "KCM"):
        if tok.lower() not in pl.lower():
            _fail(f"proof_ledger.md missing token {tok}")
    ka = json.loads((PKG / "kernel_audit.json").read_text(encoding="ascii"))
    if ka.get("status") != "RESUBMISSION_CANDIDATE_V2_PENDING_FINAL_AUDIT":
        _fail("kernel_audit.json status")
    if "no_external_audit_evidence" not in ka.get("disclosures", []):
        _fail("kernel_audit.json disclosure")
    return {"proof_bytes": len(txt.encode("ascii")), "required_tokens_present": True,
            "proof_algo_bytes": len(pa.encode("ascii")),
            "proof_ledger_bytes": len(pl.encode("ascii"))}


def check_ledger(suite, claim_c6):
    if not all(suite["integrity"].values()):
        _fail(f"ledger integrity: {suite['integrity']}")
    row = suite["rows"]["candidate_max_api_guard_eta994"]
    if row["claim_c6"] != claim_c6:
        _fail("candidate claim mismatch")
    if not row["certify_claim_c6"] or row["certify_claim_c6_minus_1"]:
        _fail("claim ceiling certificate")
    prob = suite["probability"]
    if not (prob["K_minimal"] and prob["p_succ_margin_positive"] and
            prob["residual_closure_positive"]):
        _fail("probability checks")
    if abs(prob["p_run_floor9"] - 0.999468508) > 1e-12:
        _fail("p_run floor9")
    if abs(prob["p_gate_floor9"] - 0.390207393) > 1e-12:
        _fail("p_gate floor9")
    if abs(prob["p_succ_floor9"] - 0.390000001) > 1e-12:
        _fail("p_succ floor9")
    if not (prob["p_succ_floor9"] >= 0.39):
        _fail("p_succ below 0.39")
    mem = row["memory"]
    if not (mem["fits_node_cap_2p64"] and mem["fits_global_cap_2p100"]):
        _fail("memory caps")
    if round(mem["peak_node_log2_ceil6"] * 1e6) != 63515011:
        _fail("peak node log2")
    if round(mem["peak_global_log2_ceil6"] * 1e6) != 95515011:
        _fail("peak global log2")
    if abs(row["preproc"]["preproc_run_log2_over_2000"] - 78.893303) > 1e-6:
        _fail("refined preproc run log2")
    return suite


def check_payload_manifest(hyg, suite):
    km = json.loads((PKG / "kernels.json").read_text(encoding="ascii"))
    if km["status"] != "RESUBMISSION_CANDIDATE_V2_PENDING_FINAL_AUDIT":
        _fail("kernels.json status must be RESUBMISSION_CANDIDATE_V2_PENDING_FINAL_AUDIT")
    if ("resubmission candidate v2" not in km["payload_status"].lower()
            or "pending final independent audit" not in km["payload_status"].lower()):
        _fail("kernels.json payload_status must state v2 pending final independent audit")
    km_txt = json.dumps(km)
    if ("UNPROVEN" not in km_txt or "4688" not in km_txt or "64-byte" not in km_txt
            or "twiddle" not in km_txt):
        _fail("kernels.json missing KCM bound / 64-byte ABI disclosure")
    for bad in ("FINAL CLEAN-ROOM CANDIDATE", "SUBMISSION-READY: YES", "PASS-with-defects", "8cc25940", "reports/cr-", "agents/cr-"):
        if bad in km_txt:
            _fail(f"kernels.json contains stale/external audit citation: {bad}")
    if km["canonical_guard"]["contract"] != "0 <= x < P, 6 little-endian u64 limbs":
        _fail("guard contract")
    if km["canonical_guard"].get("no_x18") is not True:
        _fail("x18_free_manifest")
    cr = suite["rows"]["candidate_max_api_guard_eta994"]
    core_cr = json.loads((PKG / "data_core.json").read_text(encoding="ascii"))["candidate_rates"]
    cmax = core_cr["candidate_max"]
    if core_cr["candidate_avg"].get("kcm") != 4368:
        _fail("candidate avg KCM pin must be 4368")
    if suite["rows"]["candidate_avg_api_guard_eta994"]["claim_c6"] != 87093715:
        _fail("avg claim must match integrate18 final 87093715")
    if km["candidate_rates"]["candidate_max"] != cmax:
        _fail("manifest candidate max rates")
    if (cr["leaf_ir"], cr["cyclo_ir"], cr["kcm_ir"]) != (cmax["leaf"], cmax["cyclo"], cmax["kcm"]):
        _fail("ledger rates mismatch manifest")
    rm = km["raw_measured"]
    if rm["leaf_w48_max"] != cmax["leaf"] or rm["cyclo_w48_max"] != cmax["cyclo"]:
        _fail("raw leaf/cyclo max mismatch")
    if rm["kcm_w48_max"] != cmax["kcm"]:
        _fail("raw kcm max mismatch")
    man = km["payload_manifest"]
    for fn in man["files"]:
        if fn not in hyg["files"]:
            _fail(f"payload file missing: {fn}")
        if len((PKG / fn).read_bytes()) > 65536:
            _fail(f"payload file >64KiB: {fn}")
    for group in ("leaf_chunks", "kcm_chunks", "cyclo_chunks"):
        for rec in man[group]:
            raw = (PKG / rec["file"]).read_bytes()
            if hashlib.sha256(raw).hexdigest() != rec["sha256"]:
                _fail(f"payload chunk hash mismatch {rec['file']}")
    if hashlib.sha256((PKG / man["ntt_e6"]["_file"]["file"]).read_bytes()).hexdigest() != man["ntt_e6"]["_file"]["sha256"]:
        _fail("ntt hash mismatch")
    if hashlib.sha256((PKG / man["guard"]["file"]).read_bytes()).hexdigest() != man["guard"]["sha256"]:
        _fail("guard hash mismatch")
    if hashlib.sha256((PKG / man["rodata_gen"]["file"]).read_bytes()).hexdigest() != man["rodata_gen"]["sha256"]:
        _fail("rodata_gen hash mismatch")
    all_s = "\n".join((PKG / fn).read_text(encoding="ascii") for fn in man["files"] if fn.endswith(".s"))
    for sym in ("leaf16_eval5_red384_w48", "cyclo16_sqr_w48", "wsd16_kummer_w48",
                "kcm16_wsd6_cmq_w48", "lz_l6_mul12_c17", "lz_l6_mul12_c17_ls64",
                "lz_l6_mul12_c17_sa", "lz_l6_mul12_c17_sa_ls64",
                "radix8_e6_fwd", "radix8_e6_inv", "radix8_e6_untw_fwd",
                "radix8_e6_untw_inv", "canon_check_w8",
                "leaf16_eval5_red384_w48_g", "cyclo16_sqr_w48_g",
                "wsd16_kummer_w48_g", "kcm16_wsd6_cmq_w48_g"):
        if sym not in all_s:
            _fail(f"missing production symbol {sym}")
    if ".global leaf16_eval5_red384_w8" in all_s or ".global leaf16_eval5_red384_w48z" in all_s:
        _fail("unwanted alternate symbol in payload")
    ntt_lines = (PKG / "ntt_e6.s").read_text(encoding="ascii").splitlines()
    if len([l for l in ntt_lines if l.strip().startswith(".rept ")]) != 4:
        _fail("NTT compaction macro missing")
    code_lines = []
    for line in all_s.splitlines():
        code = line.split("//")[0]
        if ".quad" in code:
            continue
        code_lines.append(code)
    x18 = sum(1 for line in code_lines if re.search(r"\bx18\b", line))
    if x18 != 0:
        _fail(f"x18 usage in payload: {x18}")
    ls64_bad = 0
    for line in code_lines:
        for m in re.finditer(r"\b(ld64b|st64b)\s+x(\d+)\s*,\s*\[x(\d+)", line):
            op, dst, base = m.group(1), int(m.group(2)), int(m.group(3))
            width = 8 if op == "ld64b" else 4
            if base == 18 or (dst <= 18 < dst + width):
                ls64_bad += 1
    if ls64_bad:
        _fail(f"unsafe LS64 x18 blocks: {ls64_bad}")
    if ".Llz_negH" not in (PKG / "rodata_gen.py").read_text(encoding="ascii"):
        _fail("rodata_gen missing negH")
    return {"families_required": len(km["production_symbols"]),
            "payload_status": km["payload_status"],
            "payload_files": len(man["files"]),
            "x18_instruction_lines": x18,
            "x18_ls64_bad_blocks": ls64_bad}


def main():
    t0 = time.perf_counter()
    raw = sys.stdin.read().strip()
    inp = json.loads(raw) if raw else {}
    if not isinstance(inp, dict):
        _fail("stdin JSON must be object")
    extra = set(inp.keys()) - {"quick", "mode"}
    if extra:
        _fail(f"unexpected keys {sorted(extra)}")
    if "quick" in inp and not isinstance(inp["quick"], bool):
        _fail("quick must be boolean")
    quick = inp.get("quick", True)
    mode = inp.get("mode", "default")
    if mode not in VALID_MODES:
        _fail(f"unknown mode {mode!r}")

    hyg = hygiene_snapshot()
    inv = check_inventory(hyg)
    guard = check_guard()
    led = ledger.CleanLedger()
    suite = led.suite()
    row = suite["rows"]["candidate_max_api_guard_eta994"]
    claim_c6 = row["claim_c6"]
    fr = Fraction(claim_c6, 1000000)
    sub, _ = check_submission(hyg, claim_c6, fr.numerator, fr.denominator, row["exact_ub"])
    suite = check_ledger(suite, claim_c6)
    km = check_payload_manifest(hyg, suite)
    proof = check_proof(hyg, claim_c6, row["exact_ub"])
    audit = audit_derivations.run_checks()
    if not audit.get("all_ok"):
        bad = [k for k, v in audit.get("checks", {}).items() if not v]
        _fail(f"audit_derivations failed: {bad}")
    out = {
        "release_name": "cleanroom-pkg-slim17-candidate-v2-" + str(claim_c6),
        "track_id": TRACK_ID,
        "mode": mode,
        "quick": quick,
        "all_ok": True,
        "checks_ok": True,
        "status": "RESUBMISSION CANDIDATE v2 (PENDING FINAL INDEPENDENT AUDIT)",
        "claim_score": claim_c6 / 1e6,
        "claim_c6": claim_c6,
        "exact_ub": row["exact_ub"],
        "candidate_rates_primary_raw": {"leaf": row["leaf_ir"], "cyclo": row["cyclo_ir"], "kcm": row["kcm_ir"]},
        "api_root_guard_ir": row["extra_root_ir"],
        "hygiene": {"n_files": hyg["n_files"], "total_bytes": hyg["total_bytes"],
                    "max_file_bytes": hyg["max_file_bytes"]},
        "inventory": inv,
        "guard": guard,
        "kernels": km,
        "proof": proof,
        "audit_derivations": {"all_ok": audit["all_ok"], "checks": audit["checks"],
                              "summary": audit["summary"]},
        "ledger_integrity": suite["integrity"],
        "probability": {k: suite["probability"][k] for k in (
            "p_run_floor9", "p_gate_floor9", "p_succ_floor9", "K_gate_hex",
            "K_minimal", "fp_cap_float", "residual_closure_float", "p_bad_formula")},
        "memory": row["memory"],
        "preproc": row["preproc"],
        "elapsed_s": 0.0,
    }
    if mode in ("default", "diagnostics", "sensitivity", "verify"):
        out["sensitivity"] = {
            name: {"total_ir": r["total_ir"], "exact_ub": r["exact_ub"],
                   "claim_c6": r["claim_c6"], "eta": r["eta"],
                   "survival_origin": r["survival_origin"]}
            for name, r in suite["rows"].items()}
    if mode in ("default", "diagnostics", "ablation", "verify"):
        pubbest = suite["rows"]["public_best_anchor"]
        out["ablation"] = {
            "public_best_anchor_claim": pubbest["claim_c6"],
            "candidate_primary_claim": row["claim_c6"],
            "candidate_avg_claim": suite["rows"]["candidate_avg_api_guard_eta994"]["claim_c6"],
            "delta_mbit_vs_public": float(
                (ledger_prob.Decimal(row["exact_ub"]) - ledger_prob.Decimal(pubbest["exact_ub"])) * 1000),
            "delta_mbit_vs_top_exact_ub": float(
                (ledger_prob.Decimal(row["exact_ub"]) - ledger_prob.Decimal(TOP_EXACT_UB)) * 1000),
        }
    if mode in ("diagnostics", "verify"):
        total = row["total_ir"]
        out["breakdown_pct"] = {k: round(100.0 * v / total, 4)
                                for k, v in row["components"].items()}
        out["buckets"] = row["buckets"]
    out["elapsed_s"] = round(time.perf_counter() - t0, 4)
    print(json.dumps(out, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
