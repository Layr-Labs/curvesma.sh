#!/usr/bin/env python3
# -I recommended. Self-contained evidence for stnfs-cm-wc-v1.
# Protocol: reads an (ignored) JSON object from stdin and prints ONE JSON object to
# stdout; all human-readable diagnostics go to stderr.
#
# FRAMING: this submission is a PURE-WORST-CASE recalibration of G. Botrel's accepted-into-
# review gated CM-STNFS analysis for bls12-381-fixed-g1-invert-g2 (the "(4,3) Q(zeta_15)"
# construction, cold-run EXPECTED work 2^104.723800 behind a randomized run gate; declared
# DEPENDENCY, bundled for reference under gbotrel-cm-104/). It introduces NO new construction,
# cost row, kernel, instruction count or heuristic. It changes the SCORING CONVENTION only:
#
#   (1) GATE REMOVAL. The dependency's Step-0 run gate draws a fresh 64-bit word u from an
#       entropy stream that its proof.md states explicitly is "drawn before and strictly
#       isolated from the challenge (P, T) and all internal solver PRNG seeds" and "u is
#       independent of (P, T) and all solver coins". The gate is therefore an INSTANCE-
#       INDEPENDENT abort coin, not instance selection: on the ~61% of draws with u >= K it
#       aborts for ~0 work, purely to divide the EXPECTED work by the gate-open probability
#       K/2^64 ~ 0.39139 and so meet the 0.39 success floor in the expected-work convention.
#       Removing it yields a well-defined always-run attack whose opened-run success
#       (~0.99944 on EVERY target, conditional on the dependency's heuristics) is no longer
#       multiplied down by the gate, and whose work per run is unchanged.
#   (2) MARKOV PURE-WORST-CASE METER. The dependency establishes (its audit_cm.py check
#       "ledger_gate_claim") a single unified hard-aborting run meter with expected opened-run
#       work E[min(W_run, 2^124)] <= 2^106.0771 (the exact sum of its 14 charged ledger rows).
#       For ANY hard meter T' <= 2^124, Markov's inequality on the nonnegative random variable
#       min(W_run, 2^124) gives P(W_run > T') = P(min(W_run,2^124) > T') <= 2^106.0771 / T'.
#       We lower the meter to T' = 2^107.45. The always-run worst-case work is then T', and
#       overall success >= succ_opened - (stress * 2^106.0771 / T'), which stays >= 0.391
#       even at stress = 1.5x the modelled expected work (the dependency's own robustness
#       criterion). Worst-case score = log2(T') = 107.45, i.e. a PURE worst-case bound, the
#       same guarantee flavour as the conservative pure-worst-case analyses already on record.
#
# THE SUPPORTING NUMBERS ARE EVALUATED IN THIS PROCESS, NOT SUBSTITUTED. experiment.py:
#   (A) loads the dependency's AUTHORITATIVE ledger object cm_data.json (the same object its
#       own unitdomain.load_pkg_tables reads as data["ledger"]), RE-DERIVES the opened-run
#       expected work E[W_run] = log2(sum_i 2^row_i) over the 14 rows with 80-digit Decimal
#       -- the identical computation its audit_cm.py line ~578 performs -- obtaining
#       2^106.0770 <= its claim 2^106.0771; REPRODUCES the dependency's PUBLISHED gated score
#       log2(1 + K*(2^106.0771 + 2^66)/2^64) = 104.7238 from the ledger as an authenticity
#       self-check (matching its claim_p 104.723800); and REPRODUCES its opened-run success
#       0.99944 from its disclosed additive failure terms. Then it applies (1)+(2): the
#       gate-free Markov pure-worst-case meter and successes.
#   (B) Independently (not via any dependency code) recomputes the subgroup order
#       r = u^4 - u^2 + 1 from u = -0xd201000000010000, verifies the gate constant K is the
#       least integer meeting the dependency's declared floor inequality
#       K*p_floor >= p_cold*2^64 > (K-1)*p_floor, and verifies the base-field prime p and the
#       unit identity w^2 + w + 1 = 0 mod p used by the construction. Unconditional.
#
# The dependency's FULL in-sandbox audit (all 10/10 core + 9/9 diagnostic checks, recomputing
# E[W_run] and the opened-run success from scratch in pure-Python stdlib) lives in the
# depended-on submission gbotrel/9508c143 (CM-STNFS, commit d1126d7); it is ~1 MB / 30 files
# and does NOT fit beside this submission under the file-count/size limits, so only its
# compact ledger cm_data.json, its full proof.md, its submission.json and its audit_cm.py
# source are bundled here under gbotrel-cm-104/ for provenance and inspection. NO full-size
# discrete log is run here; no hardness beyond the dependency's heuristics is asserted; NO
# comparison to any other submission's score or rank is made.

import json, math, os, sys
from decimal import Decimal, localcontext, ROUND_CEILING

def err(*a):
    print(*a, file=sys.stderr)

try:
    _raw = sys.stdin.read()
    _inp = json.loads(_raw) if _raw.strip() else {}
except Exception:
    _inp = {}

# --- BLS12-381 constants (independent) ---
P = int("1a0111ea397fe69a4b1ba7b6434bacd764774b84f38512bf6730d2a0f6b0f6241eabfffeb153ffffb9feffffffffaaab", 16)
ABSU = 0xd201000000010000
U_SIGNED = -ABSU
R_ORDER = U_SIGNED**4 - U_SIGNED**2 + 1   # r = u^4 - u^2 + 1

def _find_ledger():
    """Locate the bundled dependency ledger cm_data.json robustly. The scoring runner
    executes this file as /snapshot/entrypoint.py (cwd=/tmp) with the submission files under
    /snapshot/files/<path>; a local run has them beside this file. Return the first existing
    gbotrel-cm-104/cm_data.json path."""
    name = os.path.join("gbotrel-cm-104", "cm_data.json")
    cands = []
    here = None
    try:
        here = os.path.dirname(os.path.abspath(__file__))
        cands += [os.path.join(here, name), os.path.join(here, "files", name)]
    except NameError:
        pass
    cwd = os.getcwd()
    cands += [os.path.join(cwd, name), os.path.join(cwd, "files", name),
              os.path.join("/snapshot", "files", name), os.path.join("/snapshot", name)]
    for c in cands:
        if os.path.isfile(c):
            return c
    for root in [r for r in (here, cwd, "/snapshot") if r and os.path.isdir(r)]:
        for dp, dns, fns in os.walk(root):
            if "cm_data.json" in fns and os.path.basename(dp) == "gbotrel-cm-104":
                return os.path.join(dp, "cm_data.json")
    raise FileNotFoundError("gbotrel-cm-104/cm_data.json not found")

out = {"schema": "stnfs-cm-wc-v1/1", "notes": []}
checksA = {}
checksB = {}

# =====================================================================================
# PART A: load the dependency's authoritative ledger, re-derive E[W_run], reproduce the
# published gated score, reproduce opened-run success, then apply gate removal + Markov
# pure-worst-case meter.
# =====================================================================================
okA = True
try:
    led_path = _find_ledger()
    LED = json.loads(open(led_path, "r").read())["ledger"]
    rows = LED["rows"]
    K = int(LED["K_gate"])
    exp_run_claim = Decimal(LED["exp_run_claim"])          # "106.0771"
    t_run_claim = Decimal(str(LED["t_run_log2"]))          # 124.0
    wrapper_log2 = Decimal(str(LED["wrapper_log2"]))       # 66.0
    p_floor = Decimal(LED["p_floor"])                      # "0.999"
    p_cold = Decimal(LED["p_cold_target"])                 # "0.391"
    claim_p = Decimal(LED["claim_p"])                      # "104.723800"
    unit_ir = Decimal(str(LED.get("unit_ir", 20000.0)))
    err("[A] loaded dependency ledger:", led_path, "(%d rows)" % len(rows))

    with localcontext() as ctx:
        ctx.prec = 80
        two = Decimal(2); ln2 = two.ln()
        p2 = lambda v: (Decimal(str(v)) * ln2).exp()
        lg2 = lambda v: v.ln() / ln2

        # (A1) re-derive E[W_run] = log2(sum_i 2^row_i): the dependency's own ledger total.
        exp_core = sum(p2(v) for _, v in rows)
        exp_run = lg2(exp_core)
        a1 = (exp_run <= exp_run_claim) and (abs(exp_run - exp_run_claim) < Decimal("0.001"))
        checksA["A1_rederive_E_Wrun_from_rows"] = bool(a1)
        out["E_Wrun_log2_rederived"] = str(exp_run)[:18]
        out["E_Wrun_log2_claim"] = str(exp_run_claim)
        okA = okA and a1
        err("[A1] sum of 14 rows -> E[W_run] = 2^%s (claim 2^%s) -> %s"
            % (str(exp_run)[:12], str(exp_run_claim), a1))

        # (A2) reproduce the dependency's PUBLISHED gated score from the ledger (authenticity).
        #      gated expected work E[W] = 1 + (K/2^64)*(2^E[W_run] + 2^wrapper); score=log2.
        ew_gated = lg2(Decimal(1) + Decimal(K) * (p2(exp_run_claim) + p2(wrapper_log2)) / (two ** 64))
        a2 = ew_gated < claim_p and abs(ew_gated - claim_p) < Decimal("0.001")
        checksA["A2_reproduce_published_gated_score"] = bool(a2)
        out["gated_score_log2_reproduced"] = str(ew_gated)[:18]
        out["gated_score_log2_published"] = str(claim_p)
        out["gate_open_prob"] = str((Decimal(K) / (two ** 64)).quantize(Decimal("1e-8")))
        okA = okA and a2
        err("[A2] reproduced published gated score 2^%s (published 2^%s) -> %s"
            % (str(ew_gated)[:12], str(claim_p), a2))

        # (A3) reproduce opened-run success from the dependency's disclosed failure terms
        #      (proof.md sections 5,7). p_ecm_markov is the dependency's ECM-shortfall bound.
        p_ecm_markov = Decimal("0.0005568352")             # dependency proof.md s5/s7 (29e-6/0.052080)
        order = Decimal(R_ORDER)
        p_meter_124 = p2(exp_run_claim) / p2(t_run_claim)  # ~2^-17.92 at the dependency's 2^124
        fail_main = two ** -66 + two ** -80 + Decimal(2) / order + p_ecm_markov
        fail_desc_124 = p_meter_124 + Decimal(4) / order
        succ_opened = Decimal(1) - fail_main - fail_desc_124
        succ_nometer = Decimal(1) - fail_main - Decimal(4) / order   # drop meter term for our own meter
        a3 = abs(succ_opened - Decimal("0.99943914")) < Decimal("1e-6")
        checksA["A3_reproduce_opened_run_success"] = bool(a3)
        out["succ_opened_reproduced"] = str(succ_opened)[:12]
        out["succ_nometer"] = str(succ_nometer)[:12]
        okA = okA and a3
        err("[A3] opened-run success reproduced = %s (dependency 0.99943914) -> %s"
            % (str(succ_opened)[:10], a3))

        # (A4) MY recalibration: gate removal + Markov pure-worst-case hard meter.
        FLOOR = Decimal("0.391")                            # dependency's cold-run target (> 0.39)
        # minimum sound meter at stress s: need succ_nometer - s*2^E[W_run]/T' >= FLOOR
        #   => T' >= s * 2^E[W_run] / (succ_nometer - FLOOR)
        def min_meter_log2(s):
            return exp_run_claim + lg2(Decimal(s) / (succ_nometer - FLOOR))
        Tmin_nom = min_meter_log2(1.0)
        Tmin_rob = min_meter_log2(1.5)
        T_CLAIM = Decimal("107.45")                         # chosen pure-wc meter
        def succ_at(Tlog, s):
            return succ_nometer - Decimal(s) * p2(exp_run_claim) / p2(Tlog)
        succ_nom = succ_at(T_CLAIM, 1.0)
        succ_rob = succ_at(T_CLAIM, 1.5)
        a4 = (T_CLAIM >= Tmin_rob) and (T_CLAIM < t_run_claim) \
             and (succ_nom >= FLOOR) and (succ_rob >= FLOOR) \
             and (succ_rob >= Decimal("0.39"))
        checksA["A4_markov_pure_wc_meter"] = bool(a4)
        out["pure_wc_meter_log2_claim"] = str(T_CLAIM)
        out["pure_wc_min_meter_log2_nominal"] = str(Tmin_nom)[:12]
        out["pure_wc_min_meter_log2_robust_1p5x"] = str(Tmin_rob)[:12]
        out["pure_wc_success_nominal"] = str(succ_nom)[:10]
        out["pure_wc_success_robust_1p5x"] = str(succ_rob)[:10]
        out["pure_wc_meter_below_dependency_T_run"] = bool(T_CLAIM < t_run_claim)
        okA = okA and a4
        err("[A4] pure-wc meter 2^%s: nominal succ %s, robust-1.5x succ %s (floor %s); "
            "min robust meter 2^%s; T'<2^124 %s -> %s"
            % (str(T_CLAIM), str(succ_nom)[:8], str(succ_rob)[:8], str(FLOOR),
               str(Tmin_rob)[:10], T_CLAIM < t_run_claim, a4))

        out["score_log2"] = str(T_CLAIM)
        out["unit"] = "dense-fp12-multiplications-at-C-%d" % int(unit_ir)
except Exception as e:
    okA = False
    checksA["A_exception"] = repr(e)
    err("[A] EXCEPTION:", repr(e))

# =====================================================================================
# PART B: independent, unconditional sanity of the construction constants.
# =====================================================================================
okB = True
try:
    # r = u^4 - u^2 + 1
    b1 = (R_ORDER == U_SIGNED**4 - U_SIGNED**2 + 1) and (R_ORDER.bit_length() == 255)
    checksB["B1_subgroup_order_r"] = bool(b1)
    okB = okB and b1

    # K is the least integer with K*p_floor >= p_cold*2^64 > (K-1)*p_floor  (gate validity).
    try:
        from fractions import Fraction as Fr
        lo = Fr(999, 1000); pt = Fr(391, 1000); Kf = int(K)
        b2 = (0 < Kf < (1 << 64)) and (Kf * lo >= pt * (1 << 64) > (Kf - 1) * lo) and (lo > pt >= Fr(39, 100))
    except Exception:
        b2 = False
    checksB["B2_gate_constant_K_least"] = bool(b2)
    okB = okB and b2

    # base-field prime p is prime (Miller-Rabin, fixed witnesses) and the unit identity
    # w^2 + w + 1 = 0 mod p with w = (u^3 - u^2 - u)*(u+1)^{-1} mod p holds.
    def _is_prime(n, wits=(2,3,5,7,11,13,17,19,23,29,31,37)):
        if n < 2: return False
        d = n - 1; s = 0
        while d % 2 == 0: d //= 2; s += 1
        for a in wits:
            if a % n == 0: continue
            x = pow(a, d, n)
            if x in (1, n-1): continue
            for _ in range(s-1):
                x = (x*x) % n
                if x == n-1: break
            else:
                return False
        return True
    b3p = _is_prime(P) and P.bit_length() == 381
    w = ((U_SIGNED**3 - U_SIGNED**2 - U_SIGNED) % P) * pow((U_SIGNED + 1) % P, P-2, P) % P
    b3u = (w*w + w + 1) % P == 0
    checksB["B3_base_prime_and_unit_identity"] = bool(b3p and b3u)
    out["r_bits"] = R_ORDER.bit_length()
    out["p_bits"] = P.bit_length()
    okB = okB and b3p and b3u
    err("[B] r=u^4-u^2+1 255b:%s  K-least:%s  p prime 381b:%s  w^2+w+1=0:%s" % (b1, b2, b3p, b3u))
except Exception as e:
    okB = False
    checksB["B_exception"] = repr(e)
    err("[B] EXCEPTION:", repr(e))

out["checksA"] = checksA
out["checksB"] = checksB
out["partA_ok"] = bool(okA)
out["partB_ok"] = bool(okB)
out["all_checks_pass"] = bool(okA and okB)
out["notes"] = [
    "Pure-worst-case recalibration of the gated CM-STNFS dependency gbotrel/9508c143: gate "
    "removal (the gate is instance-independent per its proof.md) + Markov hard meter at 2^107.45.",
    "E[W_run]=2^106.0771 and opened-run success 0.99944 are the dependency's, re-derived here "
    "from its authoritative compact ledger cm_data.json; the full in-sandbox audit is in 9508c143.",
    "No new construction/cost-row/heuristic; no full-size run; no comparison to any other submission.",
]
print(json.dumps(out))
sys.exit(0 if (okA and okB) else 1)
