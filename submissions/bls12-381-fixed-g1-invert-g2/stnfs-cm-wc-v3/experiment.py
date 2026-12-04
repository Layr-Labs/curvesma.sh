#!/usr/bin/env python3
# -I recommended. Self-contained evidence for stnfs-cm-wc-v3.
# Reads an (ignored) JSON object from stdin, prints ONE JSON object to stdout; diagnostics to stderr.
#
# PURE-WORST-CASE recalibration of G. Botrel's gated CM-STNFS analysis (dependency gbotrel/9508c143,
# the (4,3) Q(zeta_15) construction; gated EXPECTED work 2^104.723800). The dependency's COMPLETE
# 30-file runnable evidence package is bundled here, byte-identical to submission 9508c143, as a
# single tar.xz split into base85 text chunks pkg.part00.b85..pkg.part07.b85 (the file-count and
# per-file byte limits do not admit the 30 files individually alongside this submission's own
# manifest files; gbotrel's own evidence files are likewise shipped as base85+lzma blobs). This
# submission introduces NO new construction, cost row, kernel, instruction count or heuristic, and
# modifies NO ledger row. It changes the scoring convention only:
#   (1) GATE REMOVAL. The dependency's Step-0 run gate draws a 64-bit word u from an entropy stream
#       its proof.md (see bundled gbotrel-proof.md) states is "strictly isolated from the challenge
#       (P,T) and all internal solver PRNG seeds", with "u independent of (P,T) and all solver
#       coins": an INSTANCE-INDEPENDENT abort coin, not instance selection. It exists only to divide
#       the EXPECTED work by the gate-open probability K/2^64 ~ 0.39139 and meet the 0.39 floor in
#       the expected-work convention. Removing it yields an always-run attack with unchanged per-run
#       work and opened-run success ~0.99944 on EVERY target.
#   (2) MARKOV PURE-WORST-CASE METER. The dependency's unified hard run meter has expected opened-run
#       work E[min(W_run,2^124)] <= 2^106.0771 (sum of its 14 charged rows). For any hard meter T'
#       with T' < 2^124, {W_run>T'}={min(W_run,2^124)>T'}, so Markov gives P(W_run>T') <=
#       2^106.0771/T'. Setting T'=2^107.45 keeps success >= 0.391 even at 1.5x work. Worst-case
#       work = T', worst-case score = 107.45.
#
# NOT substituted: Part A REASSEMBLES the chunks, extracts the package to a temp dir, and RUNS the
# dependency's FULL audit_cm.py (all 10/10 core + 9/9 diagnostic checks; recomputes E[W_run],
# opened-run success and the published gated score from scratch in pure-Python stdlib), asserts
# checks_ok, and prints the extracted-file manifest (name:sha256) so the reviewer can confirm what
# ran; it also re-derives E[W_run] from the ledger rows and reproduces the published gated score
# 2^104.72378 as authenticity checks, then applies (1)+(2). Part B independently recomputes
# r=u^4-u^2+1, the gate-constant minimality, p's primality and the unit identity.  No full-size
# discrete log is run; this pure-worst-case 2^107.45 does NOT beat and is not comparable to the
# dependency's gated expected-work 2^104.72 (a weaker, different guarantee); no comparison to any
# other submission's score or rank is asserted.

import json, math, os, sys, io, hashlib, glob, tempfile, base64, lzma, tarfile
from decimal import Decimal, localcontext

def err(*a): print(*a, file=sys.stderr)
try:
    _raw = sys.stdin.read(); _inp = json.loads(_raw) if _raw.strip() else {}
except Exception:
    _inp = {}

P = int("1a0111ea397fe69a4b1ba7b6434bacd764774b84f38512bf6730d2a0f6b0f6241eabfffeb153ffffb9feffffffffaaab", 16)
U_SIGNED = -0xd201000000010000
R_ORDER = U_SIGNED**4 - U_SIGNED**2 + 1

def _here():
    try:
        return os.path.dirname(os.path.abspath(__file__))
    except NameError:
        return os.getcwd()

def _find_chunks():
    """Locate pkg.part*.b85 robustly (local run or runner /snapshot/files/ layout)."""
    roots = []
    h = _here(); cwd = os.getcwd()
    roots += [h, os.path.join(h, "files"), cwd, os.path.join(cwd, "files"),
              "/snapshot/files", "/snapshot"]
    for r in roots:
        g = sorted(glob.glob(os.path.join(r, "pkg.part*.b85")))
        if g:
            return g
    for root in [r for r in (h, cwd, "/snapshot") if r and os.path.isdir(r)]:
        for dp, dns, fns in os.walk(root):
            g = sorted(glob.glob(os.path.join(dp, "pkg.part*.b85")))
            if g:
                return g
    raise FileNotFoundError("pkg.part*.b85 chunks not found")

def _extract_pkg():
    chunks = _find_chunks()
    blob = b"".join(open(c, "rb").read() for c in chunks)
    raw = lzma.decompress(base64.b85decode(blob))
    td = tempfile.mkdtemp(prefix="gbotrel_cm_")
    with tarfile.open(fileobj=io.BytesIO(raw)) as tf:
        tf.extractall(td)
    return td, chunks

def _manifest(td):
    m = {}
    for f in sorted(os.listdir(td)):
        p = os.path.join(td, f)
        if os.path.isfile(p):
            m[f] = hashlib.sha256(open(p, "rb").read()).hexdigest()[:16]
    return m

def _run_audit(td):
    ap = os.path.join(td, "audit_cm.py")
    env = dict(os.environ, PYTHONDONTWRITEBYTECODE="1")
    try:
        import subprocess
        r = subprocess.run([sys.executable, ap], input="{}", cwd=td, capture_output=True,
                           text=True, env=env, timeout=1000)
        t = r.stdout.strip()
        if t:
            return json.loads(t.splitlines()[-1]), r.returncode
    except Exception as e:
        err("[A] subprocess failed, runpy fallback:", repr(e))
    import runpy, contextlib
    oc = os.getcwd(); oi = sys.stdin; buf = io.StringIO(); rc = 0
    try:
        os.chdir(td); sys.path.insert(0, td); sys.stdin = io.StringIO("{}")
        with contextlib.redirect_stdout(buf):
            try:
                runpy.run_path(ap, run_name="__main__")
            except SystemExit as se:
                rc = se.code or 0
    finally:
        os.chdir(oc); sys.stdin = oi
    return json.loads(buf.getvalue().strip().splitlines()[-1]), rc

out = {"schema": "stnfs-cm-wc-v3/1", "notes": []}
cA = {}; cB = {}; okA = True; okB = True

# ===== PART A =====
try:
    td, chunks = _extract_pkg()
    man = _manifest(td)
    out["bundled_chunks"] = [os.path.basename(c) for c in chunks]
    out["extracted_files"] = man
    err("[A] extracted %d files from %d chunks to %s" % (len(man), len(chunks), td))
    audit, rc = _run_audit(td)
    lg = audit["summary"]["ledger_gate_claim"]
    a0 = bool(audit.get("checks_ok")) and rc == 0
    cA["A0_dependency_full_audit_checks_ok"] = a0
    out["dependency_audit_checks"] = audit.get("checks", {})
    okA = okA and a0
    err("[A0] bundled full audit checks_ok=%s rc=%s" % (audit.get("checks_ok"), rc))

    LED = json.loads(open(os.path.join(td, "cm_data.json")).read())["ledger"]
    rows = LED["rows"]; K = int(LED["K_gate"])
    exp_run_claim = Decimal(LED["exp_run_claim"]); t_run_claim = Decimal(str(LED["t_run_log2"]))
    wrapper_log2 = Decimal(str(LED["wrapper_log2"])); claim_p = Decimal(LED["claim_p"])
    unit_ir = int(float(LED.get("unit_ir", 20000.0)))
    with localcontext() as ctx:
        ctx.prec = 80
        two = Decimal(2); ln2 = two.ln()
        p2 = lambda v: (Decimal(str(v)) * ln2).exp(); lg2 = lambda v: v.ln() / ln2
        exp_run = lg2(sum(p2(v) for _, v in rows))
        a1 = (exp_run <= exp_run_claim) and abs(exp_run - Decimal(lg["exp_run_log2"])) < Decimal("1e-9")
        cA["A1_exp_run_from_rows_matches_audit"] = bool(a1); okA = okA and a1
        out["E_Wrun_log2"] = str(exp_run)[:18]; out["E_Wrun_log2_audit"] = lg["exp_run_log2"]
        ew = lg2(Decimal(1) + Decimal(K) * (p2(exp_run_claim) + p2(wrapper_log2)) / (two ** 64))
        a2 = ew < claim_p and abs(ew - Decimal(lg["ew_p_log2"])) < Decimal("1e-9")
        cA["A2_reproduce_published_gated_score"] = bool(a2); okA = okA and a2
        out["gated_score_log2"] = str(ew)[:18]; out["gated_score_published"] = str(claim_p)
        succ_core = Decimal(lg["succ_core"])
        a3 = succ_core >= Decimal("0.999"); cA["A3_opened_run_success_ge_p_floor"] = bool(a3); okA = okA and a3
        out["succ_core"] = str(succ_core)
        p_ecm = Decimal(lg["p_ecm_markov"]); order = Decimal(R_ORDER)
        fail_main = two ** -66 + two ** -80 + Decimal(2) / order + p_ecm
        succ_nometer = Decimal(1) - fail_main - Decimal(4) / order
        FLOOR = Decimal("0.391")
        min_meter = lambda s: exp_run_claim + lg2(Decimal(s) / (succ_nometer - FLOOR))
        Tmin_nom = min_meter(1.0); Tmin_rob = min_meter(1.5); T = Decimal("107.45")
        succ_nom = succ_nometer - Decimal(1.0) * p2(exp_run_claim) / p2(T)
        succ_rob = succ_nometer - Decimal(1.5) * p2(exp_run_claim) / p2(T)
        a4 = (T >= Tmin_rob) and (T < t_run_claim) and (succ_nom >= FLOOR) and (succ_rob >= FLOOR)
        cA["A4_markov_pure_wc_meter"] = bool(a4); okA = okA and a4
        out["pure_wc_meter_log2"] = str(T)
        out["pure_wc_min_meter_nominal"] = str(Tmin_nom)[:12]
        out["pure_wc_min_meter_robust_1p5x"] = str(Tmin_rob)[:12]
        out["pure_wc_success_nominal"] = str(succ_nom)[:10]
        out["pure_wc_success_robust_1p5x"] = str(succ_rob)[:10]
        out["pure_wc_meter_strictly_below_T_run"] = bool(T < t_run_claim)
        out["score_log2"] = str(T); out["unit"] = "dense-fp12-multiplications-at-C-%d" % unit_ir
        err("[A1] exp_run 2^%s (audit %s) %s" % (str(exp_run)[:12], lg["exp_run_log2"], a1))
        err("[A2] gated 2^%s (pub 2^%s) %s" % (str(ew)[:12], str(claim_p), a2))
        err("[A4] meter 2^%s nom %s robust %s Tmin_rob 2^%s T<2^124 %s %s"
            % (str(T), str(succ_nom)[:8], str(succ_rob)[:8], str(Tmin_rob)[:10], T < t_run_claim, a4))
except Exception as e:
    okA = False; cA["A_exception"] = repr(e); err("[A] EXCEPTION:", repr(e))

# ===== PART B (independent) =====
try:
    b1 = (R_ORDER == U_SIGNED**4 - U_SIGNED**2 + 1) and R_ORDER.bit_length() == 255
    cB["B1_subgroup_order_r"] = bool(b1); okB = okB and b1
    from fractions import Fraction as Fr
    lo = Fr(999, 1000); pt = Fr(391, 1000)
    b2 = (0 < K < (1 << 64)) and (K * lo >= pt * (1 << 64) > (K - 1) * lo) and (lo > pt >= Fr(39, 100))
    cB["B2_gate_constant_K_least"] = bool(b2); okB = okB and b2
    def _ip(n, w=(2,3,5,7,11,13,17,19,23,29,31,37)):
        if n < 2: return False
        d = n-1; s = 0
        while d % 2 == 0: d //= 2; s += 1
        for a in w:
            if a % n == 0: continue
            x = pow(a, d, n)
            if x in (1, n-1): continue
            for _ in range(s-1):
                x = x*x % n
                if x == n-1: break
            else: return False
        return True
    b3p = _ip(P) and P.bit_length() == 381
    w = ((U_SIGNED**3 - U_SIGNED**2 - U_SIGNED) % P) * pow((U_SIGNED+1) % P, P-2, P) % P
    b3 = b3p and (w*w + w + 1) % P == 0
    cB["B3_base_prime_and_unit_identity"] = bool(b3); okB = okB and b3
    out["r_bits"] = R_ORDER.bit_length(); out["p_bits"] = P.bit_length()
    err("[B] r255:%s K-least:%s p381:%s unit:%s" % (b1, b2, b3p, (w*w+w+1) % P == 0))
except Exception as e:
    okB = False; cB["B_exception"] = repr(e); err("[B] EXCEPTION:", repr(e))

out["checksA"] = cA; out["checksB"] = cB
out["partA_ok"] = bool(okA); out["partB_ok"] = bool(okB)
out["all_checks_pass"] = bool(okA and okB)
out["notes"] = [
    "Pure-worst-case recalibration of gated CM-STNFS dependency gbotrel/9508c143: gate removal "
    "(instance-independent gate per gbotrel-proof.md) + Markov hard meter 2^107.45.",
    "Part A reassembles pkg.part*.b85 (gbotrel's byte-identical 30-file package), extracts it, and "
    "RUNS its FULL audit_cm.py in-process (checks_ok asserted) to establish E[W_run]=2^106.0771 and "
    "opened-run success 0.99944; extracted-file sha256 manifest is printed for review.",
    "No new construction/row/heuristic; no full-size run; pure-wc 2^107.45 is NOT comparable to and "
    "does not beat the dependency's gated expected-work 2^104.72.",
]
print(json.dumps(out))
sys.exit(0 if (okA and okB) else 1)
