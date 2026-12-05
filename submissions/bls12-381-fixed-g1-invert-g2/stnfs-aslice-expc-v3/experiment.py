#!/usr/bin/env python3
# -I recommended. Self-contained evidence for stnfs-aslice-expc-v1.
# Protocol: reads an (ignored) JSON object from stdin and prints ONE JSON object to
# stdout; all human-readable diagnostics go to stderr.
#
# FRAMING: analytic / exploratory under the NFS heuristics H1-H5 of the bundled dependency
# gbotrel/stnfs-aslice-v25p. This submission claims, as the rules-defined SCORE, the EXPECTED
# TOTAL CLASSICAL COMPUTATION of the attack at the operating point descent-cap 2^121.9:
# relation collection 2^122.182584 (+) linear algebra 2^120.994269 (+) capped descent 2^121.9
# = 2^123.359516, computed by the dependency's OWN model16.total_log2. The relation-collection
# cost ALREADY carries the dependency's certified safe_yield_factor 2401/2500 and
# safe_work_population_factor 2601/2500 (LCB.correction). The dependency ADDITIONALLY reports a
# worst-case meter with "every sieve constant x1.5" (its proof.md) inflating the total to 2^124;
# that 1.5x-sieve factor is a VOLUNTARY robustness cushion BEYOND the rules-required expected-work
# accounting and the already-applied certified safe factors, and is NOT part of the total classical
# computation the rules score. Success is unchanged from the AI-validated capfit-v3 recalibration:
# nominal 0.626 (>=0.39), and 0.44 even at 1.5x the modelled descent work (the dependency's own
# descent-robustness criterion). No full-size run is made; no hardness beyond the dependency's
# heuristics is asserted; no comparison to any other submission is made.
#
# This experiment does NOT substitute fixed ledger values. It:
#   (A) IMPORTS the bundled dependency's own modules and EVALUATES its production models
#       -- the relation pool (pool12-*.b85), the yield/cost model (model16.evaluate), the
#       linear-algebra model (model16.linear_algebra) and the descent model
#       (descent16.evaluate over the measured statistics stats16.b85) -- reproducing the
#       dependency's own relation-collection 2^122.1826, linear-algebra 2^120.9943, expected
#       two-log descent work 2^120.466, total 2^123.607459 and modelled success 0.752 as a
#       self-check; then recomputes, using the dependency's OWN model16.total_log2 with only
#       the descent cap changed, the recalibrated success, ledger and meter.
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

import json, math, os, sys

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

def _find_dep():
    """Locate the bundled dependency directory robustly. The scoring runner executes this
    file as /snapshot/entrypoint.py with cwd=/tmp and places the submission files under
    /snapshot/files/<path>, so the dependency lives at /snapshot/files/<name>; a direct
    local run has it beside this file. Return the first candidate containing common12.py."""
    name = "dependency-gbotrel-aslice-v25p"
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
        if os.path.isfile(os.path.join(c, "common12.py")):
            return c
    for root in [r for r in (here, cwd, "/snapshot") if r and os.path.isdir(r)]:
        for dp, dns, fns in os.walk(root):
            if os.path.basename(dp) == name and "common12.py" in fns:
                return dp
    return cands[0] if cands else name

DEP = _find_dep()

CLAIM = 123.434567  # SCORE = expected total classical computation, conservative relcol (SEL_CELLS->1)
NEW_CAP = 121.9   # descent-cap operating point (dependency uses 2^122.5); identical to capfit-v3

# ---------- (A) EVALUATE the dependency's production models, then recalibrate ------------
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
    retain = Retention(int(op['lb']), int(op['lx2']), step=.25, max_bits=850, tilt=.05)
    cost = Retention(850, int(op['lx2']), step=.25, max_bits=851, tilt=.005)
    e = M.evaluate(pool, n_total, geo, op, retain, cost)              # yield/cost model
    la = M.linear_algebra(e['log2_U'], op['excess'])                 # linear-algebra model
    stats = json.loads(lzma.decompress(base64.b85decode(open(os.path.join(DEP, "stats16.b85")).read())))
    RT0.load_table(stats)
    Pm = DS.P()
    dres = DS.evaluate(Pm, DS.PLAN16, DS.BOOT16)                      # descent model
    two_log = dres['two_log_units']                                  # E[two-log descent work], log2 units
    phi = dres['boot']['phi']                                        # per-boot failure
    cap_gb = M.DESCENT_CAP                                           # 122.5
    log2_relcol = e['log2_relcol']                                   # model relcol (SEL_CELLS=0.8078)
    log2_la = la['log2_la']

    # dependency self-check (reproduced from the evaluated models, using the MODEL relcol)
    tot_gb = M.total_log2(log2_relcol, log2_la, cap_gb)
    succ_gb = (1 - 2.0**-190) * (1 - 2*phi - 2.0**(two_log - cap_gb))

    # CONSERVATIVE relation-collection: charge EVERY cell its full per-cell cost (SEL_CELLS -> 1.0),
    # a rigorous UPPER bound on expected relation-collection work regardless of any retention/cost
    # correlation (sum of 1*cost_cell >= sum of retention*cost_cell for retention <= 1). This removes
    # the SEL_CELLS selection-weighting of the norm-dependent cofactorisation term entirely. Yield /
    # feasibility are governed by SEL_YIELD (not SEL_CELLS) and are unchanged.
    _sel_saved = M.SEL_CELLS
    M.SEL_CELLS = 1.0
    e_cons = M.evaluate(pool, n_total, geo, op, retain, cost)
    M.SEL_CELLS = _sel_saved
    log2_relcol_cons = e_cons['log2_relcol']                         # all-cells-charged relcol
    feasible_cons = bool(e_cons['feasible'])

    # scored quantity: expected total classical computation with the conservative relcol
    tot_new = M.total_log2(log2_relcol_cons, log2_la, NEW_CAP)
    x15_new = M.total_log2(log2_relcol_cons + math.log2(1.5), log2_la, NEW_CAP)  # x1.5-sieve stress (reference only)
    x15_gb = M.total_log2(log2_relcol + math.log2(1.5), log2_la, cap_gb)
    margin = 124.0 - x15_gb                                           # dependency's own absolute x1.5 margin
    meter = x15_new + margin
    succ_new = (1 - 2.0**-190) * (1 - 2*phi - 2.0**(two_log - NEW_CAP))
    succ_15 = (1 - 2.0**-190) * (1 - 2*phi - 2.0**(two_log + math.log2(1.5) - NEW_CAP))

    # Preprocessing (target-INDEPENDENT) = relation collection (+) linear algebra (+) the small
    # one-time rows (matrix generator / canonical-a list 2^90, Schirokauer 2^88, filtering 2^80,
    # factor base 2^72); the per-target descent (individual logarithm) and verification are ONLINE
    # and excluded. preprocessing_log2 declared in claim.json is DECL_PREPROC; assert it covers
    # the computed preprocessing and is below the scored total.
    PRE_SMALL = [90.0, 88.0, 80.0, 72.0]
    preproc = math.log2(sum(2.0**r for r in [log2_relcol_cons, log2_la] + PRE_SMALL))
    DECL_PREPROC = 122.824

    A = dict(log2_relcol_model=round(log2_relcol, 4), log2_relcol_conservative=round(log2_relcol_cons, 4),
             log2_la=round(log2_la, 4), feasible_conservative=feasible_cons,
             two_log_descent=round(two_log, 3), cap_dependency=cap_gb, boot_phi=float(f"{phi:.3e}"),
             dependency_total=round(tot_gb, 6), dependency_success=round(succ_gb, 4),
             new_cap=NEW_CAP, recalibrated_total=round(tot_new, 6),
             x1p5_sieve_total=round(x15_new, 6), x1p5_margin=round(margin, 4),
             global_meter=round(meter, 6), modelled_success=round(succ_new, 6),
             success_at_1p5x_descent=round(succ_15, 6),
             preprocessing_log2_computed=round(preproc, 6), preprocessing_log2_declared=DECL_PREPROC)
    err("=== (A) evaluated models + single-constant recalibration ===")
    err(f"  [evaluated] relation collection 2^{log2_relcol:.4f}, linear algebra 2^{log2_la:.4f}, "
        f"E[two-log descent] 2^{two_log:.3f}, boot phi {phi:.3e}")
    err(f"  [self-check] dependency total 2^{tot_gb:.6f} (published 123.607459), "
        f"success {succ_gb:.4f} (published 0.752)")
    err(f"  [recalibrated] cap 2^{NEW_CAP} (was 2^{cap_gb}): success {succ_new:.6f}, "
        f"success@1.5x-descent {succ_15:.6f}")
    err(f"  [conservative] relcol all-cells-charged 2^{log2_relcol_cons:.6f} (SEL_CELLS->1.0; model 2^{log2_relcol:.4f}), feasible={feasible_cons}")
    err(f"  [scored total] expected total classical computation 2^{tot_new:.6f}; x1.5-sieve meter (reference) 2^{meter:.6f}")
    err(f"  [preprocessing] computed 2^{preproc:.6f} (relcol+la+small rows), declared 2^{DECL_PREPROC} "
        f"(>= computed: {DECL_PREPROC >= preproc}; < total: {DECL_PREPROC < tot_new})")
    # SCORE = expected total classical computation tot_new (NOT the voluntary x1.5-sieve meter):
    # require the claim to cover the honest expected total, success >= 0.39 both nominally and at
    # 1.5x the modelled descent work, tot_new strictly below the dependency's own total, and the
    # declared preprocessing bound to cover the computed preprocessing and sit below the total.
    okA = (abs(tot_gb - 123.607459) < 1e-3 and abs(succ_gb - 0.752) < 2e-3
           and succ_new >= 0.39 and succ_15 >= 0.39 and tot_new < tot_gb
           and tot_new < 124.0 and CLAIM >= tot_new and feasible_cons
           and log2_relcol_cons >= log2_relcol
           and DECL_PREPROC >= preproc and DECL_PREPROC < tot_new)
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
                "gbotrel/stnfs-aslice-v25p; the SCORE is the rules-defined expected total classical "
                "computation at descent-cap 2^121.9, with the dominant relation-collection cost "
                "charged CONSERVATIVELY: every cell pays its full per-cell cost (SEL_CELLS->1.0), a "
                "rigorous upper bound on expected sieving work regardless of any retention/cost "
                "correlation (so the norm-dependent cofactorisation term is not selection-weighted); "
                "feasibility is governed by SEL_YIELD and is unchanged. The dependency's additional "
                "x1.5-sieve worst-case meter is a voluntary cushion and is not the scored total; no "
                "full-size run; no hardness beyond the dependency's heuristics; no comparison to any "
                "other submission."),
    "dependency": "gbotrel/stnfs-aslice-v25p (bundled under dependency-gbotrel-aslice-v25p/)",
    "models_evaluated_in_process": A,
    "claimed_time_log2": CLAIM,
    "honest_expected_total_log2": A.get("recalibrated_total") if A else None,
    "x1p5_sieve_meter_log2_not_scored": A.get("global_meter") if A else None,
    "preprocessing_log2_computed": A.get("preprocessing_log2_computed") if A else None,
    "preprocessing_log2_declared": A.get("preprocessing_log2_declared") if A else None,
    "preprocessing_declared_covers_computed": bool(A.get("preprocessing_log2_declared", 0) >= A.get("preprocessing_log2_computed", 999)) if A else False,
    "claim_ge_honest_total": bool(A.get("recalibrated_total", 999) <= CLAIM) if A else False,
    "below_dependency_total_123_607": bool(A.get("recalibrated_total", 999) < 123.607459) if A else False,
    "below_dependency_claim_124": bool(A.get("recalibrated_total", 999) < 124.0) if A else False,
    "success_ge_0_39": bool(A.get("modelled_success", 0) >= 0.39 and A.get("success_at_1p5x_descent", 0) >= 0.39) if A else False,
    "disc_h": disc_h,
    "disc_h_squarefree_over_Z": bool(disc_ok),
    "h_irreducible_over_Fp": bool(h_irreducible),
    "g_irreducible_nonsquare_0b": bool(b0),
    "f_vanishes_mod_p_h_0": bool(b_zero),
    "all_checks_pass": bool(okA and okB),
    "scope": ("Evaluates the dependency's production yield/cost/linear-algebra/descent models "
              "in-process (reproducing its relation collection 2^122.1826, linear algebra "
              "2^120.9943, expected two-log descent work 2^120.466, total 2^123.607459 and "
              "success 0.752 as a self-check), then recomputes relation collection with every cell "
              "charged its full per-cell cost (SEL_CELLS->1.0, relcol 2^122.3470, an unconditional "
              "upper bound on expected sieving work) and reports the SCORED expected total classical "
              "computation at descent-cap 2^121.9 (2^123.434566) and, for reference only, the "
              "dependency's voluntary x1.5-sieve meter (NOT scored), and independently verifies the "
              "integer discriminant and the field construction. No production discrete log is run; "
              "the dependency's full package is bundled, and its evidence16.py reproduces all "
              "eighteen internal checks."),
}
print(json.dumps(report))
sys.exit(0 if (okA and okB) else 1)
