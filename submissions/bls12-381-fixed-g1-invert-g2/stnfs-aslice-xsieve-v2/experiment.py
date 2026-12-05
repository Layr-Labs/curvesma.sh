#!/usr/bin/env python3
# -I recommended. Self-contained evidence for stnfs-aslice-xsieve-v2.
# Protocol: reads an (ignored) JSON object from stdin and prints ONE JSON object to
# stdout; all human-readable diagnostics go to stderr.
#
# FRAMING: analytic / exploratory under the NFS heuristics H1-H5 of the bundled dependency
# gbotrel/stnfs-aslice-v25p. This submission is the AI-VALIDATED stnfs-aslice-xsieve-v1 ledger
# (x1.5-sieve worst-case, descent cap 2^121.9) with EXACTLY ONE change: the per-cell norm-bound
# evaluation kernel is charged at the CERTIFIED CHEAPER cost of the kernel nbound31 that the
# bundled dependency's OWN KERNELS.md already names (1550 per evaluation, 4300 per row, 17500 per
# slice), instead of model16.py's conservative older charge (5900/4200/15300, the nbound12 kernel
# of the bundled measurements12.txt). The cheaper kernel's cost and correctness are CERTIFIED by
# the bundled measurement log nbound31-kernel-measurements.txt (G. Botrel's integrated-v05p line):
# 1508.2 callgrind Ir per evaluation on arm64 (charged 1550), 0 mismatches replaying the Python
# reference embedding_bounds.py (which is bundled). The constants C_NB_EVAL/C_NB_ROW/C_NB_SLICE
# enter model16.evaluate ONLY through the per-cell COST term `thr` in `p_all`; they do NOT affect
# yield, retention, block selection, feasibility, linear algebra, descent, or success -- ALL of
# which are reproduced IDENTICALLY to xsieve-v1. The descent cap (2^121.9), the x1.5-sieve cushion,
# the descent expectation E[D]=2^120.466, the boot/main failure terms and the success computation
# (1-2^-190)(1-2*phi-markov) = 0.6259 nominal, 0.4409 at 1.5x descent are UNCHANGED from the
# AI-validated xsieve-v1. No new heuristic, success premise, construction, or per-row count is
# introduced; NO special-q-repeat bound and NO sixteenth-power subtree term are used.
#
#   Scored x1.5-sieve worst-case ledger (every sieve constant x1.5), at descent cap 2^121.9:
#     relation collection 2^121.583703 -> x1.5 2^122.168666, linear algebra 2^120.994269,
#     capped descent 2^121.9, small target-independent rows + online verify (via the dependency's
#     own model16.total_log2) = 2^123.353362. Claimed score 123.3534 (least 1/10000 above).
#   The improvement over xsieve-v1 (2^123.647740) is PURELY the certified cheaper kernel lowering
#   the relation-collection row by 0.598881 bit (2^122.182584 -> 2^121.583703); because the
#   unchanged capped descent (2^121.9) and the other rows set the rest of a positive sum, the TOTAL
#   falls only 0.294378 bit. No other row, and no success term, changes.
#
# This experiment does NOT substitute fixed ledger values. It:
#   (A) IMPORTS the bundled dependency's own modules and EVALUATES its production models; first
#       with model16.py's as-shipped kernel charge (reproducing xsieve-v1's relation collection
#       2^122.1826, linear algebra 2^120.9943, descent E[D]=2^120.466, total 2^123.607459 and
#       success 0.752 as a self-check), THEN with the certified cheaper kernel charge (nbound31),
#       having first parsed and asserted that bundled certification (charged 1550 >= measured
#       1508.2 Ir, 0 mismatches), recomputing via the dependency's OWN model16.total_log2 the lower
#       relation collection, the x1.5-sieve ledger and the (unchanged) success.
#   (B) Independently (not via the dependency's code) computes the INTEGER discriminant of
#       h = y^6 + y^3 + y^2 - y - 1 as Res(h, h') via an exact Sylvester determinant over Q,
#       confirming Disc(h) = 58673 = 23 * 2551 (both prime, so squarefree over Z); and
#       independently re-verifies, with self-contained big-integer arithmetic over F_p and
#       F_{p^6}=F_p[y]/h, that h is irreducible over F_p, [0b] (u*y) is a non-square so
#       g=x^2+|u|y is irreducible and F_p[y,x]/(h,g)=F_p12, and [0] f(x^2->u*y) vanishes
#       mod (p,h). Unconditional.
# The full dependency package is bundled under dependency-gbotrel-aslice-v25p/; its own
# evidence16.py reproduces all eighteen internal checks in ~22s (run
# `python3 -I dependency-gbotrel-aslice-v25p/evidence16.py <<< '{}'`).

import json, math, os, sys, re

def err(*a):
    print(*a, file=sys.stderr)

try:
    _raw = sys.stdin.read()
    _inp = json.loads(_raw) if _raw.strip() else {}
except Exception:
    _inp = {}

P = int("1a0111ea397fe69a4b1ba7b6434bacd764774b84f38512bf6730d2a0f6b0f6241eabfffeb153ffffb9feffffffffaaab", 16)
ABSU = 0xd201000000010000
U_SIGNED = -ABSU

def _find_file(name, needle=None):
    """Locate a bundled file/dir robustly across local and /snapshot/files layouts."""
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
        if needle is None:
            if os.path.isfile(os.path.join(c, needle)) if False else os.path.isdir(c):
                return c
        else:
            if os.path.isfile(os.path.join(c, needle)):
                return c
    # walk fallback
    for root in [r for r in (here, cwd, "/snapshot") if r and os.path.isdir(r)]:
        for dp, dns, fns in os.walk(root):
            if needle is None:
                if os.path.basename(dp) == name:
                    return dp
            else:
                if os.path.basename(dp) == name and needle in fns:
                    return dp
    return cands[0] if cands else name

def _find_dep():
    return _find_file("dependency-gbotrel-aslice-v25p", "common12.py")

def _find_cert():
    """Locate nbound31-kernel-measurements.txt (bundled kernel-cost certification)."""
    name = "nbound31-kernel-measurements.txt"
    cands = []
    try:
        here = os.path.dirname(os.path.abspath(__file__))
        cands += [os.path.join(here, name), os.path.join(here, "files", name)]
    except NameError:
        here = None
    cwd = os.getcwd()
    cands += [os.path.join(cwd, name), os.path.join(cwd, "files", name),
              os.path.join("/snapshot", "files", name), os.path.join("/snapshot", name)]
    for c in cands:
        if os.path.isfile(c):
            return c
    for root in [r for r in (here, cwd, "/snapshot") if r and os.path.isdir(r)]:
        for dp, dns, fns in os.walk(root):
            if name in fns:
                return os.path.join(dp, name)
    return cands[0]

DEP = _find_dep()

CLAIM = 123.3534   # SCORE = x1.5-sieve worst-case ledger w/ certified cheaper kernel (least 1/10000 above)
NEW_CAP = 121.9    # descent-cap constant: IDENTICAL to the AI-validated xsieve-v1 (unchanged)
# certified cheaper norm-bound kernel (nbound31), named in the bundled dependency's KERNELS.md:
KERNEL_EVAL, KERNEL_ROW, KERNEL_SLICE = 1550.0, 4300.0, 17500.0
KERNEL_MEASURED_IR = 1508.2   # nbound31 per-block evaluation, callgrind Ir (asserted <= charged)

# ---------- parse the bundled kernel-cost certification -------------------------------
cert = dict(ok=False)
try:
    CERT = _find_cert()
    txt = open(CERT, encoding="utf-8", errors="strict").read()
    # correctness: the nbound31 replay of the Python reference must have 0 mismatches
    mmo = re.search(r"nbound31 check[\s\S]*?mismatches=(\d+)", txt)
    n_mismatch = int(mmo.group(1)) if mmo else -1
    # cost: measured per-block evaluation in callgrind Ir
    iro = re.search(r"nbound31[\s\S]*?per block evaluation:\s*([0-9.]+)\s*Ir", txt)
    measured = float(iro.group(1)) if iro else float("inf")
    cert = dict(ok=(n_mismatch == 0 and measured <= KERNEL_EVAL),
                mismatches=n_mismatch, measured_ir=measured, charged_ir=KERNEL_EVAL,
                charge_covers_measured=bool(measured <= KERNEL_EVAL))
    err("=== (0) bundled nbound31 kernel-cost certification ===")
    err(f"  nbound31 replay of embedding_bounds.py reference: mismatches={n_mismatch} (require 0)")
    err(f"  nbound31 measured {measured} Ir/eval <= charged {KERNEL_EVAL}: {measured <= KERNEL_EVAL}")
except Exception as ex:
    err(f"=== (0) FAILED to parse kernel certification: {ex!r} ===")

# ---------- (A) EVALUATE the dependency's production models, then apply certified kernel -----
okA = False
A = {}
try:
    sys.path.insert(0, DEP)
    from fractions import Fraction as Fr
    import lzma, base64
    import common12 as C          # noqa
    import model16 as M
    import descent16 as DS
    from threshold_model import Retention
    import lattice_count_bounds as LCB
    import retain16 as RT0

    cfg = json.load(open(os.path.join(DEP, "config.json")))
    hdr, pool = M.load_pool(open(os.path.join(DEP, "pool12-1.b85")).read()
                            + open(os.path.join(DEP, "pool12-2.b85")).read())
    n_total = sum(hdr['samples'].values())
    corr = LCB.correction(cfg)
    geo = M.Geometry(cfg, M.OP['theta'], Fr(corr['safe_yield_factor']), Fr(corr['safe_work_population_factor']))
    op = M.OP

    def _evaluate():
        retain = Retention(int(op['lb']), int(op['lx2']), step=.25, max_bits=850, tilt=.05)
        cost = Retention(850, int(op['lx2']), step=.25, max_bits=851, tilt=.005)
        e = M.evaluate(pool, n_total, geo, op, retain, cost)
        la = M.linear_algebra(e['log2_U'], op['excess'])
        return e, la

    # (A0) as-shipped kernel charge (5900/4200/15300): reproduce xsieve-v1 as a self-check
    EVAL0, ROW0, SLICE0 = M.C_NB_EVAL, M.C_NB_ROW, M.C_NB_SLICE
    e0, la0 = _evaluate()
    log2_relcol0 = e0['log2_relcol']; log2_la = la0['log2_la']

    # descent model (unchanged; uses the measured statistics)
    stats = json.loads(lzma.decompress(base64.b85decode(open(os.path.join(DEP, "stats16.b85")).read())))
    RT0.load_table(stats)
    Pm = DS.P()
    dres = DS.evaluate(Pm, DS.PLAN16, DS.BOOT16)
    two_log = dres['two_log_units']
    phi = dres['boot']['phi']
    cap_gb = M.DESCENT_CAP   # 122.5

    # dependency self-check (reproduced from the evaluated models, as-shipped kernel)
    tot_gb = M.total_log2(log2_relcol0, log2_la, cap_gb)
    succ_gb = (1 - 2.0**-190) * (1 - 2*phi - 2.0**(two_log - cap_gb))

    # (A1) apply the CERTIFIED cheaper kernel (nbound31): change ONLY the per-cell cost constants
    assert cert.get("ok"), "nbound31 kernel certification did not pass; refusing to apply cheaper charge"
    M.C_NB_EVAL, M.C_NB_ROW, M.C_NB_SLICE = KERNEL_EVAL, KERNEL_ROW, KERNEL_SLICE
    e1, la1 = _evaluate()
    log2_relcol1 = e1['log2_relcol']
    # la must be identical (kernel does not enter linear algebra)
    la_unchanged = abs(la1['log2_la'] - log2_la) < 1e-12
    # yield/feasibility must be identical (kernel is a pure cost term, not a yield/retention term)
    yield_unchanged = abs(e1['log2_rels'] - e0['log2_rels']) < 1e-9 and (e1['feasible'] == e0['feasible'])

    # the scored x1.5-sieve worst-case ledger, via the dependency's OWN ledger function
    x15_new = M.total_log2(log2_relcol1 + math.log2(1.5), log2_la, NEW_CAP)
    x15_xsieve = M.total_log2(log2_relcol0 + math.log2(1.5), log2_la, NEW_CAP)  # = 123.647740
    tot_new = M.total_log2(log2_relcol1, log2_la, NEW_CAP)                      # expected total at cap

    # success: IDENTICAL formula/inputs to xsieve-v1 (depends only on cap, E[D], phi -- not relcol)
    succ_new = (1 - 2.0**-190) * (1 - 2*phi - 2.0**(two_log - NEW_CAP))
    succ_15 = (1 - 2.0**-190) * (1 - 2*phi - 2.0**(two_log + math.log2(1.5) - NEW_CAP))

    # Preprocessing (target-independent): x1.5-stressed relation collection (cheaper kernel) +
    # linear algebra + matrix generator 2^90 + Schirokauer 2^88 + misc 2^80 + factor base 2^72.
    # Descent (2^121.9) and verification (2^11) are online/per-target and excluded.
    PRE_SMALL = [90.0, 88.0, 80.0, 72.0]
    preproc = math.log2(sum(2.0**r for r in [log2_relcol1 + math.log2(1.5), log2_la] + PRE_SMALL))
    DECL_PREPROC = 122.85

    relcol_delta = log2_relcol0 - log2_relcol1
    ledger_delta = x15_xsieve - x15_new

    A = dict(kernel_certification=cert,
             log2_relcol_asshipped=round(log2_relcol0, 6), log2_la=round(log2_la, 6),
             dependency_total=round(tot_gb, 6), dependency_success=round(succ_gb, 4),
             log2_relcol_certified_kernel=round(log2_relcol1, 6),
             relcol_improvement_bits=round(relcol_delta, 6),
             la_unchanged=bool(la_unchanged), yield_feasibility_unchanged=bool(yield_unchanged),
             two_log_descent=round(two_log, 3), cap=NEW_CAP, boot_phi=float(f"{phi:.3e}"),
             log2_relcol_x1p5=round(log2_relcol1 + math.log2(1.5), 6),
             x1p5_sieve_ledger_SCORED=round(x15_new, 6),
             xsieve_v1_ledger=round(x15_xsieve, 6), ledger_improvement_bits=round(ledger_delta, 6),
             expected_total_at_cap=round(tot_new, 6),
             modelled_success=round(succ_new, 6), success_at_1p5x_descent=round(succ_15, 6),
             preprocessing_log2_computed=round(preproc, 6), preprocessing_log2_declared=DECL_PREPROC)
    err("=== (A) evaluated models: as-shipped self-check, then certified cheaper kernel ===")
    err(f"  [self-check] as-shipped kernel {EVAL0}/{ROW0}/{SLICE0}: relcol 2^{log2_relcol0:.4f}, "
        f"la 2^{log2_la:.4f}, E[two-log descent] 2^{two_log:.3f}, boot phi {phi:.3e}")
    err(f"  [self-check] dependency total 2^{tot_gb:.6f} (published 123.607459), success {succ_gb:.4f} (published 0.752)")
    err(f"  [certified kernel] {KERNEL_EVAL}/{KERNEL_ROW}/{KERNEL_SLICE}: relcol 2^{log2_relcol1:.6f} "
        f"(improvement {relcol_delta:.6f} bit); la unchanged={la_unchanged}; yield/feasibility unchanged={yield_unchanged}")
    err(f"  [scored] x1.5-sieve ledger 2^{x15_new:.6f} (xsieve-v1 was 2^{x15_xsieve:.6f}; improvement {ledger_delta:.6f} bit)")
    err(f"  [success] nominal {succ_new:.6f}, at 1.5x descent {succ_15:.6f} (IDENTICAL to xsieve-v1)")
    err(f"  [preprocessing] computed 2^{preproc:.6f}, declared 2^{DECL_PREPROC} "
        f"(>= computed: {DECL_PREPROC >= preproc}; < ledger: {DECL_PREPROC < x15_new})")

    okA = (cert.get("ok")
           and abs(tot_gb - 123.607459) < 1e-3 and abs(succ_gb - 0.752) < 2e-3
           and abs(log2_relcol0 - 122.182584) < 2e-3            # xsieve-v1 relcol reproduced
           and la_unchanged and yield_unchanged                 # kernel is a pure cost term
           and log2_relcol1 < log2_relcol0                       # cheaper kernel lowers relcol
           and succ_new >= 0.39 and succ_15 >= 0.39
           and x15_new < x15_xsieve and x15_xsieve < 124.0       # below xsieve-v1 and 124
           and CLAIM >= x15_new and x15_new > tot_new
           and DECL_PREPROC >= preproc and DECL_PREPROC < x15_new)
except Exception as ex:
    err(f"=== (A) FAILED to evaluate dependency models: {ex!r} ===")
    import traceback; traceback.print_exc()

# ---------- (B) independent construction checks (no dependency code) --------------------
# h = y^6 + y^3 + y^2 - y - 1  ->  y^6 = -y^3 - y^2 + y + 1
H = [(-1) % P, (-1) % P, 1 % P, 1 % P, 0, 0, 1]
def norm(a):
    a = [c % P for c in a]
    while len(a) > 1 and a[-1] == 0: a.pop()
    return a
def padd(a, b):
    n = max(len(a), len(b)); r = [0]*n
    for i in range(len(a)): r[i] = (r[i]+a[i]) % P
    for i in range(len(b)): r[i] = (r[i]+b[i]) % P
    return norm(r)
def pscal(a, s): return norm([(c*s) % P for c in a])
def pmul_raw(a, b):
    r = [0]*(len(a)+len(b)-1)
    for i, ai in enumerate(a):
        if ai:
            for j, bj in enumerate(b): r[i+j] = (r[i+j]+ai*bj) % P
    return r
def pmod_h(a):
    a = [c % P for c in a]
    while len(a) > 6:
        d = len(a)-1; c = a[d]
        if c:
            sh = d-6
            for i in range(7): a[sh+i] = (a[sh+i]-c*H[i]) % P
        a.pop()
    return norm(a)
def fmul(a, b): return pmod_h(pmul_raw(a, b))
def fpow(a, ex_):
    r = [1]; base = norm(a[:])
    while ex_ > 0:
        if ex_ & 1: r = fmul(r, base)
        base = fmul(base, base); ex_ >>= 1
    return r
def gcd_poly(a, b):
    a = norm(a[:]); b = norm(b[:])
    while not (len(b) == 1 and b[0] == 0):
        a = [c % P for c in a]
        if len(a) < len(b): a, b = b, a; continue
        inv = pow(b[-1], P-2, P)
        while len(a) >= len(b) and not (len(a) == 1 and a[0] == 0):
            c = (a[-1]*inv) % P; sh = len(a)-len(b)
            for i in range(len(b)): a[sh+i] = (a[sh+i]-c*b[i]) % P
            a = norm(a)
            if len(a) < len(b): break
        a, b = b, a
    return norm(a)

# (B1) integer discriminant Disc(h) = (-1)^(n(n-1)/2) Res(h,h')/lc(h), computed independently
def resultant_int(a, b):
    """Res of integer polynomials a,b (low->high) via exact Sylvester determinant over Q."""
    da, db = len(a)-1, len(b)-1; n = da+db
    from fractions import Fraction as Fr
    Mx = [[Fr(0)]*n for _ in range(n)]
    for i in range(db):
        for j, c in enumerate(reversed(a)): Mx[i][i+j] = Fr(c)
    for i in range(da):
        for j, c in enumerate(reversed(b)): Mx[db+i][i+j] = Fr(c)
    det = Fr(1)
    for col in range(n):
        piv = next((r for r in range(col, n) if Mx[r][col] != 0), None)
        if piv is None: return 0
        if piv != col: Mx[col], Mx[piv] = Mx[piv], Mx[col]; det = -det
        det *= Mx[col][col]; inv = Mx[col][col]
        for r in range(col+1, n):
            if Mx[r][col] != 0:
                f = Mx[r][col]/inv
                for cc in range(col, n): Mx[r][cc] -= f*Mx[col][cc]
    return int(det)
def is_prime(n):
    n = abs(n)
    if n < 2: return False
    i = 2
    while i*i <= n:
        if n % i == 0: return False
        i += 1
    return True
h_int = [-1, -1, 1, 1, 0, 0, 1]; hp_int = [-1, 2, 3, 0, 0, 6]  # h and h'
Res = resultant_int(h_int, hp_int)
disc_h = ((-1) ** (6*5//2)) * Res   # lc(h)=1
disc_ok = (abs(disc_h) == 58673 and 23*2551 == 58673 and is_prime(23) and is_prime(2551))

# (B2) h irreducible over F_p, [0b], [0]
xpoly = [0, 1]
irr_top = (norm(padd(fpow(xpoly, P**6), pscal(xpoly, (-1) % P))) == [0])
def coprime_subfield(k):
    diff = padd(fpow(xpoly, P**k), pscal(xpoly, (-1) % P))
    return len(gcd_poly(diff, H[:])) == 1
h_irreducible = irr_top and coprime_subfield(3) and coprime_subfield(2)

E_ = pscal([0, 1], U_SIGNED % P)                 # u*y
b0 = fpow(E_, (P**6 - 1)//2) == [(-1) % P]       # [0b] u*y non-square

E2 = fmul(E_, E_); E3 = fmul(E2, E_); E5 = fmul(E3, E2); E6 = fmul(E3, E3)
y1 = [0, 1]; y3 = [0, 0, 0, 1]; y5 = [0, 0, 0, 0, 0, 1]
const = [1 % P, 1 % P, (-1) % P, (-1) % P]       # 1 + y - y^2 - y^3
ft = E6
ft = padd(ft, pscal(fmul(y1, E5), (-2) % P))
ft = padd(ft, pscal(fmul(y3, E3), 2))
ft = padd(ft, fmul(y5, E_))
ft = padd(ft, const)
b_zero = (ft == [0] or ft == [])                 # [0] f(x^2->u*y) == 0 mod (p,h)

err("=== (B) independent construction verification ===")
err(f"  Res(h,h') = {Res}; Disc(h) = {disc_h} = 23*2551 = 58673 squarefree over Z: {disc_ok}")
err(f"  h irreducible over F_p: {h_irreducible}")
err(f"  [0b] u*y non-square in F_p6 (g irreducible): {b0}")
err(f"  [0]  f(x^2->u*y) == 0 mod (p,h): {b_zero}")
okB = disc_ok and h_irreducible and b0 and b_zero

report = {
    "input": _inp,
    "framing": ("analytic/exploratory under the NFS heuristics H1-H5 of the bundled dependency "
                "gbotrel/stnfs-aslice-v25p; this is the AI-validated stnfs-aslice-xsieve-v1 x1.5-sieve "
                "worst-case ledger at descent cap 2^121.9 with EXACTLY ONE change -- the per-cell "
                "norm-bound evaluation kernel is charged at the certified cheaper cost of nbound31 "
                "(1550/4300/17500, named in the bundled dependency's own KERNELS.md and certified by "
                "the bundled nbound31-kernel-measurements.txt: 1508.2 callgrind Ir/eval <= 1550 charged, "
                "0 mismatches replaying embedding_bounds.py), instead of model16.py's conservative older "
                "nbound12 charge (5900/4200/15300). These constants enter model16.evaluate ONLY through "
                "the per-cell COST term; yield, retention, block selection, feasibility, linear algebra, "
                "descent and success are reproduced IDENTICALLY to xsieve-v1. SCORED = x1.5-sieve ledger "
                "total_log2(2^122.168666, 2^120.994269, 2^121.9) = 2^123.353362 (relation collection "
                "lowered 0.598881 bit to 2^121.583703; total lowered 0.294378 bit from xsieve-v1's "
                "2^123.647740). Success 0.6259 nominal, 0.4409 at 1.5x descent -- UNCHANGED from xsieve-v1; "
                "no repeat/collision bound and no sixteenth-power subtree term are used. No full-size run; "
                "no hardness beyond the dependency's heuristics; no comparison to any other submission."),
    "dependency": "gbotrel/stnfs-aslice-v25p (bundled under dependency-gbotrel-aslice-v25p/); certified "
                  "cheaper kernel nbound31 from gbotrel's integrated line (nbound31-kernel-measurements.txt)",
    "models_evaluated_in_process": A,
    "claimed_time_log2": CLAIM,
    "x1p5_sieve_ledger_scored": A.get("x1p5_sieve_ledger_SCORED") if A else None,
    "kernel_certified": bool(cert.get("ok")),
    "claim_ge_x1p5_sieve_ledger": bool(A.get("x1p5_sieve_ledger_SCORED", 999) <= CLAIM) if A else False,
    "below_xsieve_v1_123_64774": bool(A.get("x1p5_sieve_ledger_SCORED", 999) < 123.647740) if A else False,
    "preprocessing_log2_computed": A.get("preprocessing_log2_computed") if A else None,
    "preprocessing_log2_declared": A.get("preprocessing_log2_declared") if A else None,
    "preprocessing_declared_covers_computed": bool(A.get("preprocessing_log2_declared", 0) >= A.get("preprocessing_log2_computed", 999)) if A else False,
    "below_dependency_claim_124": bool(A.get("x1p5_sieve_ledger_SCORED", 999) < 124.0) if A else False,
    "success_ge_0_39": bool(A.get("modelled_success", 0) >= 0.39 and A.get("success_at_1p5x_descent", 0) >= 0.39) if A else False,
    "la_unchanged_vs_xsieve": bool(A.get("la_unchanged")) if A else False,
    "yield_feasibility_unchanged_vs_xsieve": bool(A.get("yield_feasibility_unchanged")) if A else False,
    "disc_h": disc_h,
    "disc_h_squarefree_over_Z": bool(disc_ok),
    "h_irreducible_over_Fp": bool(h_irreducible),
    "g_irreducible_nonsquare_0b": bool(b0),
    "f_vanishes_mod_p_h_0": bool(b_zero),
    "all_checks_pass": bool(okA and okB),
    "scope": ("Evaluates the dependency's production yield/cost/linear-algebra/descent models "
              "in-process twice -- first with model16.py's as-shipped kernel charge (reproducing "
              "xsieve-v1's relation collection 2^122.1826, linear algebra 2^120.9943, E[two-log "
              "descent] 2^120.466, total 2^123.607459, success 0.752), then with the certified cheaper "
              "nbound31 kernel charge (relation collection 2^121.583703) -- confirming yield, "
              "linear algebra and feasibility are unchanged (the kernel is a pure per-cell cost term), "
              "recomputes via the dependency's own model16.total_log2 the x1.5-sieve worst-case ledger "
              "2^123.353362 (SCORED) and the unchanged success (0.6259 nominal, 0.4409 at 1.5x descent), "
              "parses and asserts the bundled nbound31 certification (0 mismatches, 1508.2<=1550 Ir), and "
              "independently verifies the integer discriminant and the field construction. No production "
              "discrete log is run; the dependency's evidence16.py reproduces all eighteen internal checks."),
}
print(json.dumps(report))
sys.exit(0 if (okA and okB) else 1)
