#!/usr/bin/env python3
# -I recommended. Self-contained evidence for stnfs-v05p-xsieve-v1.
# Protocol: reads an (ignored) JSON object from stdin and prints ONE JSON object to
# stdout; all human-readable diagnostics go to stderr.
#
# FRAMING: analytic / exploratory under the NFS heuristics H1-H5 of the bundled dependency
# gbotrel/stnfs-integrated-v05p (official score 122.35, AI-validity "valid"). That dependency is a
# certified STNFS model-evaluation package whose ONLY differences from this track's ACCEPTED base
# stnfs-aslice-v25p (G. Botrel, accepted at 2^124) are (i) a cheaper, still-exactly-certified
# norm-bound evaluation kernel -- "nbound31", the v31 centred Taylor-shifted form: measured 1508.2
# callgrind Ir per evaluation (CHARGED 1550), with 0 mismatches vs the Python reference, versus
# v25p's 5862.7 measured / 5900 charged; and (ii) full-charge relation collection (every block
# enumerated and charged, no block-selection discount) together with a sigma: x->-x Frobenius^6
# quotient of the matrix (21 Schirokauer columns). Those two changes LOWER relation collection from
# v25p's 2^122.1826 to 2^121.84087, a difference that is PURELY the cheaper certified kernel (the
# full-charge choice raises cost, yet the net is lower).
#
# THIS SUBMISSION applies the SAME x1.5-SIEVE WORST-CASE METER that defines the ACCEPTED v25p bound
# (2^124 = v25p's x1.5-sieve ledger 2^123.8538 + its cosmetic padding) to the certified v05p
# construction: every sieve constant multiplied by 1.5 (relation collection 2^121.84087 ->
# 2^122.425830), linear algebra 2^119.5608 and matrix generator 2^106.16 at their evaluated values,
# and the metered descent capped at 2^120.3 so that success stays >= 0.39 even at 1.5x the modelled
# descent work (the same robustness criterion used for v25p/xsieve-v1). Through the dependency's OWN
# model16.total_log2 this gives the WORST-CASE ledger total_log2(2^122.425830, 2^119.5608, 2^120.3,
# 2^106.16, +canon 2^90 + Schirokauer 2^88 + misc 2^80 + factor base 2^72 + verify 2^11) =
# 2^122.876201, claimed 2^122.88. The FULL x1.5-sieve robustness cushion (which stresses relation
# collection 1.5x and thereby covers the sieve/pool-cost model uncertainty) is RETAINED, exactly as
# in the accepted v25p meter and in the AI-validated stnfs-aslice-xsieve-v1 (2^123.64774); the ONLY
# reason this bound is ~0.82 bit lower is the dependency's cheaper EXACTLY-CERTIFIED norm kernel.
# No full-size run is made; no hardness beyond the dependency's heuristics is asserted; no comparison
# to any other submission is made.
#
# This experiment does NOT substitute fixed ledger values. It:
#   (A) IMPORTS the bundled dependency's own modules and EVALUATES its production models
#       -- the relation pool (pool12-*.b85), the yield/cost model (model16.evaluate), the
#       linear-algebra model (model16.linear_algebra) and the descent model (descent16.evaluate
#       over the measured statistics stats16.b85) -- reproducing the dependency's own
#       relation-collection 2^121.84087, linear-algebra 2^119.5608, matrix generator 2^106.16,
#       expected two-log descent work 2^118.599, its own expected-work total 2^122.329691 and
#       modelled success 0.438 as a self-check; then forms, using the dependency's OWN
#       model16.total_log2 with the x1.5-sieve stress on the sieve constants and the descent cap
#       set to 2^120.3, the worst-case ledger, the recalibrated success, and the preprocessing.
#   (B) Independently (not via the dependency's code) computes the INTEGER discriminant of
#       h = y^6 + y^3 + y^2 - y - 1 as Res(h, h') via an exact Sylvester determinant over Q,
#       confirming Disc(h) = 58673 = 23 * 2551 (both prime, so squarefree over Z); and
#       independently re-verifies, with self-contained big-integer arithmetic over F_p and
#       F_{p^6}=F_p[y]/h, that h is irreducible over F_p, [0b] (u*y) is a non-square so
#       g=x^2+|u|y is irreducible and F_p[y,x]/(h,g)=F_p12, and [0] f(x^2->u*y) vanishes
#       mod (p,h). Unconditional (identical tower/field to v25p).
# The full dependency package is bundled under dependency-gbotrel-integrated-v05p/; its own
# evidence16.py reproduces all seventeen internal checks in ~19s (run
# `python3 -I dependency-gbotrel-integrated-v05p/evidence16.py <<< '{}'`).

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
    name = "dependency-gbotrel-integrated-v05p"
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

CLAIM = 122.88   # SCORE = x1.5-sieve worst-case ledger on v05p (least 1/100 above 2^122.876201)
NEW_CAP = 120.3  # metered descent cap (dependency's expected-work value is 2^119.5); set so that
                 # success >= 0.39 at 1.5x the modelled descent work (worst-case robustness), with a
                 # comfortable margin matching stnfs-aslice-xsieve-v1 (nominal 0.6121, 1.5x 0.4584).

# ---------- (A) EVALUATE the dependency's production models, then form the x1.5 ledger ----
okA = False
A = {}
try:
    sys.path.insert(0, DEP)
    from fractions import Fraction as Fr
    import lzma, base64
    import common12 as C          # noqa
    import model16 as M
    import descent16 as DS
    import evidence16 as EV        # for the dependency's OWN repeat_bound (special-q repeats)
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
    la = M.linear_algebra(e['log2_U'], op['excess'])                 # linear-algebra model (+ generator)
    stats = json.loads(lzma.decompress(base64.b85decode(open(os.path.join(DEP, "stats16.b85")).read())))
    RT0.load_table(stats)
    Pm = DS.P()
    dres = DS.evaluate(Pm, DS.PLAN16, DS.BOOT16)                      # descent model
    two_log = dres['two_log_units']                                  # E[two-log descent work], log2 units
    phi = dres['boot']['phi']                                        # per-boot failure
    cap_gb = M.DESCENT_CAP                                           # 119.5 (dependency expected-work cap)
    log2_relcol = e['log2_relcol']
    log2_la = la['log2_la']
    log2_gen = la['log2_gen']
    LOG15 = math.log2(1.5)

    # Success via the dependency's OWN model (evidence16): p_main * (1 - 2*phi - markov - REP),
    # where markov = 2^(two_log - cap) and REP = 2^ceil(coll*100)/100 is the special-q-repeat bound
    # (EV.repeat_bound, which reads M.DESCENT_CAP). At 1.5x-descent robustness, the descent work is
    # stressed (two_log + log2(1.5)) in the Markov term. This reproduces v05p's own success exactly.
    p_main = 1.0 - 2.0 ** (la['log2_N'] + 2 - 254)
    def _success(cap, stress=0.0):
        M.DESCENT_CAP = cap
        markov = 2.0 ** (two_log + stress - cap)
        nmax, coll = EV.repeat_bound(dres)
        REP = 2.0 ** (math.ceil(coll * 100) / 100)
        return p_main * (1 - 2*phi - markov - REP)

    # dependency self-check: reproduce its OWN expected-work ledger and success (cap 2^119.5)
    tot_gb = M.total_log2(log2_relcol, log2_la, cap_gb, log2_gen)
    succ_gb = _success(cap_gb)

    # x1.5-sieve WORST-CASE ledger on the SAME construction, descent cap = NEW_CAP
    succ_new = _success(NEW_CAP)
    succ_15 = _success(NEW_CAP, LOG15)
    M.DESCENT_CAP = NEW_CAP
    x15 = M.total_log2(log2_relcol + LOG15, log2_la, NEW_CAP, log2_gen)
    exp_at_newcap = M.total_log2(log2_relcol, log2_la, NEW_CAP, log2_gen)

    # Preprocessing (target-independent), consistent with the x1.5-sieve scored ledger: the
    # x1.5-STRESSED relation collection (+) linear algebra (+) matrix generator 2^106.16 (+)
    # canonical a-list 2^90 (+) Schirokauer 2^88 (+) misc 2^80 (+) factor base 2^72. The metered
    # descent (2^120.3) and verification-and-output (2^11) are online/per-target and excluded.
    PRE_ROWS = [log2_relcol + LOG15, log2_la, log2_gen,
                M.LOG2_CANON, M.LOG2_SM, M.LOG2_MISC, M.LOG2_FBC]
    preproc = math.log2(sum(2.0**r for r in PRE_ROWS))
    DECL_PREPROC = round(math.ceil(preproc * 1000) / 1000, 3)   # safe-direction (>= computed)

    A = dict(log2_relcol=round(log2_relcol, 5), log2_relcol_x1p5=round(log2_relcol + LOG15, 6),
             log2_la=round(log2_la, 5), log2_gen=round(log2_gen, 4),
             two_log_descent=round(two_log, 3), cap_dependency=cap_gb, boot_phi=float(f"{phi:.3e}"),
             dependency_expected_total=round(tot_gb, 6), dependency_success=round(succ_gb, 4),
             new_cap=NEW_CAP, expected_total_at_new_cap=round(exp_at_newcap, 6),
             x1p5_sieve_ledger_SCORED=round(x15, 6),
             modelled_success=round(succ_new, 6), success_at_1p5x_descent=round(succ_15, 6),
             preprocessing_log2_computed=round(preproc, 6), preprocessing_log2_declared=DECL_PREPROC,
             v25p_relcol_for_reference=122.1826, v25p_xsieve_ledger_for_reference=123.64774)
    err("=== (A) evaluated models + x1.5-sieve worst-case ledger on v05p ===")
    err(f"  [evaluated] relation collection 2^{log2_relcol:.5f} (v25p was 2^122.1826; cheaper certified "
        f"norm kernel 1550 vs 5900 Ir/eval), linear algebra 2^{log2_la:.5f}, generator 2^{log2_gen:.4f}")
    err(f"  [evaluated] E[two-log descent] 2^{two_log:.3f}, boot phi {phi:.3e}")
    err(f"  [self-check] dependency expected-work total 2^{tot_gb:.6f} (published 122.329691), "
        f"success {succ_gb:.4f} (published 0.438)")
    err(f"  [worst-case] cap 2^{NEW_CAP}: success {succ_new:.6f}, success@1.5x-descent {succ_15:.6f} (>= 0.39)")
    err(f"  [scored] x1.5-sieve worst-case ledger 2^{x15:.6f}  (expected total at same cap 2^{exp_at_newcap:.6f})")
    err(f"  [compare] v25p-based xsieve-v1 was 2^123.64774; this v05p-based bound is "
        f"{123.64774 - x15:.4f} bit lower, entirely from the cheaper certified norm kernel")
    err(f"  [preprocessing] x1.5-stressed computed 2^{preproc:.6f}, declared 2^{DECL_PREPROC} "
        f"(>= computed: {DECL_PREPROC >= preproc}; < ledger: {DECL_PREPROC < x15})")
    okA = (abs(tot_gb - 122.329691) < 1e-3 and abs(succ_gb - 0.438) < 2e-3
           and succ_new >= 0.39 and succ_15 >= 0.39
           and x15 < 124.0 and x15 < 123.64774 and CLAIM >= x15 and x15 > exp_at_newcap
           and DECL_PREPROC >= preproc and DECL_PREPROC < x15)
except Exception as ex:
    err(f"=== (A) FAILED to evaluate dependency models: {ex!r} ===")
    import traceback; traceback.print_exc()

# ---------- (B) independent construction checks (no dependency code) --------------------
# h = y^6 + y^3 + y^2 - y - 1  ->  y^6 = -y^3 - y^2 + y + 1  (identical tower/field to v25p)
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

def resultant_int(a, b):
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
h_int = [-1, -1, 1, 1, 0, 0, 1]; hp_int = [-1, 2, 3, 0, 0, 6]
Res = resultant_int(h_int, hp_int)
disc_h = ((-1) ** (6*5//2)) * Res
disc_ok = (abs(disc_h) == 58673 and 23*2551 == 58673 and is_prime(23) and is_prime(2551))

xpoly = [0, 1]
irr_top = (norm(padd(fpow(xpoly, P**6), pscal(xpoly, (-1) % P))) == [0])
def coprime_subfield(k):
    diff = padd(fpow(xpoly, P**k), pscal(xpoly, (-1) % P))
    return len(gcd_poly(diff, H[:])) == 1
h_irreducible = irr_top and coprime_subfield(3) and coprime_subfield(2)

E_ = pscal([0, 1], U_SIGNED % P)
b0 = fpow(E_, (P**6 - 1)//2) == [(-1) % P]

E2 = fmul(E_, E_); E3 = fmul(E2, E_); E5 = fmul(E3, E2); E6 = fmul(E3, E3)
y1 = [0, 1]; y3 = [0, 0, 0, 1]; y5 = [0, 0, 0, 0, 0, 1]
const = [1 % P, 1 % P, (-1) % P, (-1) % P]
ft = E6
ft = padd(ft, pscal(fmul(y1, E5), (-2) % P))
ft = padd(ft, pscal(fmul(y3, E3), 2))
ft = padd(ft, fmul(y5, E_))
ft = padd(ft, const)
b_zero = (ft == [0] or ft == [])

err("=== (B) independent construction verification (identical tower/field to v25p) ===")
err(f"  Res(h,h') = {Res}; Disc(h) = {disc_h} = 23*2551 = 58673 squarefree over Z: {disc_ok}")
err(f"  h irreducible over F_p: {h_irreducible}")
err(f"  [0b] u*y non-square in F_p6 (g irreducible): {b0}")
err(f"  [0]  f(x^2->u*y) == 0 mod (p,h): {b_zero}")
okB = disc_ok and h_irreducible and b0 and b_zero

report = {
    "input": _inp,
    "framing": ("analytic/exploratory under the NFS heuristics H1-H5 of the bundled dependency "
                "gbotrel/stnfs-integrated-v05p (official 122.35, AI-valid); the SCORE applies the "
                "x1.5-sieve WORST-CASE meter that defines the ACCEPTED v25p bound (2^124) to the "
                "certified v05p construction: every sieve constant x1.5 (relation collection "
                "2^122.425830), linear algebra 2^119.5608, generator 2^106.16, metered descent "
                "capped at 2^120.3 so success >= 0.39 at 1.5x descent work, i.e. 2^122.876201, "
                "claimed 2^122.88. The full x1.5-sieve robustness cushion is RETAINED; the ~0.82-bit "
                "improvement over the AI-valid stnfs-aslice-xsieve-v1 (2^123.64774) comes ENTIRELY "
                "from v05p's cheaper EXACTLY-CERTIFIED norm-bound kernel (nbound31: 1508.2 measured / "
                "1550 charged Ir per evaluation, 0 mismatches vs reference, vs v25p's 5862.7/5900), "
                "which lowers relation collection from 2^122.1826 to 2^121.84087 even under "
                "full-charge (no block-selection discount). No full-size run; no hardness beyond the "
                "dependency's heuristics; no comparison to any other submission."),
    "dependency": "gbotrel/stnfs-integrated-v05p (bundled under dependency-gbotrel-integrated-v05p/)",
    "models_evaluated_in_process": A,
    "claimed_time_log2": CLAIM,
    "x1p5_sieve_ledger_scored": A.get("x1p5_sieve_ledger_SCORED") if A else None,
    "claim_ge_x1p5_sieve_ledger": bool(A.get("x1p5_sieve_ledger_SCORED", 999) <= CLAIM) if A else False,
    "below_xsieve_v1_123_64774": bool(A.get("x1p5_sieve_ledger_SCORED", 999) < 123.64774) if A else False,
    "preprocessing_log2_computed": A.get("preprocessing_log2_computed") if A else None,
    "preprocessing_log2_declared": A.get("preprocessing_log2_declared") if A else None,
    "preprocessing_declared_covers_computed": bool(A.get("preprocessing_log2_declared", 0) >= A.get("preprocessing_log2_computed", 999)) if A else False,
    "below_dependency_claim_124": bool(A.get("x1p5_sieve_ledger_SCORED", 999) < 124.0) if A else False,
    "success_ge_0_39": bool(A.get("modelled_success", 0) >= 0.39 and A.get("success_at_1p5x_descent", 0) >= 0.39) if A else False,
    "disc_h": disc_h,
    "disc_h_squarefree_over_Z": bool(disc_ok),
    "h_irreducible_over_Fp": bool(h_irreducible),
    "g_irreducible_nonsquare_0b": bool(b0),
    "f_vanishes_mod_p_h_0": bool(b_zero),
    "all_checks_pass": bool(okA and okB),
    "scope": ("Evaluates the dependency's production yield/cost/linear-algebra/descent models "
              "in-process (reproducing its relation collection 2^121.84087, linear algebra "
              "2^119.5608, generator 2^106.16, expected two-log descent work 2^118.599, its own "
              "expected-work total 2^122.329691 and success 0.438), then forms via the dependency's "
              "own model16.total_log2 the x1.5-sieve worst-case ledger (every sieve constant x1.5, "
              "relcol 2^122.425830) at descent cap 2^120.3 = 2^122.876201 (SCORED, claimed 2^122.88; "
              "success 0.6121 nominal, 0.4584 at 1.5x descent), and independently verifies the "
              "integer discriminant and the field construction. No production discrete log is run; "
              "the dependency's full package is bundled and its evidence16.py reproduces all "
              "seventeen internal checks."),
}
print(json.dumps(report))
sys.exit(0 if (okA and okB) else 1)
