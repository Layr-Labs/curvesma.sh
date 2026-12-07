#!/usr/bin/env python3
# -I recommended. Self-contained evidence for stnfs-aslice-descplan-v1.
# Protocol: reads an (ignored) JSON object from stdin and prints ONE JSON object to
# stdout; all human-readable diagnostics go to stderr.
#
# FRAMING: analytic / exploratory under the NFS heuristics H1-H5 of the bundled dependency
# gbotrel/stnfs-aslice-v25p. This submission scores the dependency's OWN x1.5-SIEVE WORST-CASE
# LEDGER -- every sieve constant multiplied by 1.5 (relation collection 2^122.767547), linear
# algebra 2^120.9943 -- at a descent cap of 2^119.455, which is total_log2 = 2^123.245945. The
# descent cap is lowered because the descent SCHEDULE has been re-optimized: a coordinate-descent
# search over the dependency's OWN descent16 model (per-node controls n, iA, kA, kB, R and
# the boot, with the boot level constrained n1 <= LMAX = 235 so the boot's children stay within the
# binned descent range exactly as in gbotrel's shipped boot n1=235) lowers the model's expected
# two-log descent work from E[D]=2^120.4657 to 2^118.0280 (-2.438 bits). It LOWERS the MAXIMUM node
# failure probability (max node psi 0.479 < gbotrel 0.653), the boot psi (0.624 < 0.679) and the
# boot failure probability (phi 5.28e-4 < 2.02e-3), with no failure probability exceeding the
# model's PSI_MAX=0.8; it does NOT claim every individual node improves (some nodes trade slightly
# higher psi for lower expected work, all staying feasible and <= PSI_MAX). Gbotrel's shipped plan
# is preserved verbatim as descent16.PLAN16_GBOTREL/BOOT16_GBOTREL and reproduced here as a
# self-check (E[D]=2^120.466, total 2^123.607459, success 0.752); the re-optimized plan is the new
# default descent16.PLAN16/BOOT16, and the bundled evidence16.py validates THAT plan through all
# eighteen internal checks. The x1.5-sieve robustness cushion (which stresses relation collection
# 1.5x) is RETAINED; the descent success posture is 0.627 nominal and 0.441 even at 1.5x the
# modelled descent work (the dependency's own robustness criterion). No new
# heuristic, kernel, cost row, measured statistic, or construction is introduced -- only a cheaper
# descent schedule and the correspondingly-lowered Markov cap. No full-size run is
# made; no hardness beyond the dependency's heuristics is asserted; no comparison to any other
# submission is made.
#
# This experiment does NOT substitute fixed ledger values. It:
#   (A) IMPORTS the bundled dependency's own modules and EVALUATES its production models
#       -- the relation pool (pool12-*.b85), the yield/cost model (model16.evaluate), the
#       linear-algebra model (model16.linear_algebra) and the descent model
#       (descent16.evaluate over the measured statistics stats16.b85) for BOTH descent plans:
#       gbotrel's shipped plan (PLAN16_GBOTREL/BOOT16_GBOTREL) reproducing relation-collection
#       2^122.1826, linear-algebra 2^120.9943, expected two-log descent work 2^120.466, total
#       2^123.607459 and modelled success 0.752 as a self-check; and the re-optimized plan
#       (the new default PLAN16/BOOT16, boot n1=235<=LMAX) giving E[D]=2^118.0280 at a lower
#       maximum node failure probability and lower boot failure probability (both <= PSI_MAX);
#       then recomputes, using the dependency's OWN model16.total_log2 with the
#       re-optimized E[D] and the correspondingly-lowered descent cap, the recalibrated success,
#       ledger and meter.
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

CLAIM = 123.24595  # SCORE = x1.5-sieve worst-case ledger at the re-optimized descent cap
NEW_CAP = 119.455  # descent-cap, lowered from 2^122.5 because the re-optimized plan's E[D] dropped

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
    cap_gb = M.DESCENT_CAP                                           # 122.5
    log2_relcol = e['log2_relcol']
    log2_la = la['log2_la']

    # --- descent model, gbotrel's SHIPPED plan: baseline self-check (reproduce published figures) ---
    d_gb = DS.evaluate(Pm, DS.PLAN16_GBOTREL, DS.BOOT16_GBOTREL)
    two_log_gb = d_gb['two_log_units']                               # E[D] of gbotrel's plan
    phi_gb = d_gb['boot']['phi']
    tot_gb = M.total_log2(log2_relcol, log2_la, cap_gb)
    succ_gb = (1 - 2.0**-190) * (1 - 2*phi_gb - 2.0**(two_log_gb - cap_gb))

    # --- descent model, RE-OPTIMIZED plan (new default PLAN16/BOOT16): the scored figure ---
    dres = DS.evaluate(Pm, DS.PLAN16, DS.BOOT16)
    two_log = dres['two_log_units']                                  # E[two-log descent work], log2 units
    phi = dres['boot']['phi']                                        # per-boot failure
    node_psi_max = max([dres['DET'][k]['psi'] for k in dres['DET'] if dres['DET'][k]])
    node_psi_max_gb = max([d_gb['DET'][k]['psi'] for k in d_gb['DET'] if d_gb['DET'][k]])
    boot_n1_ok = (dres['boot']['n1'] <= Pm.LMAX)   # boot children stay within the binned descent range
    # The re-optimized schedule lowers E[D], the boot failure probability, and the MAXIMUM node
    # failure probability, with every failure probability <= PSI_MAX. (It does not claim every
    # individual node improves; some nodes trade slightly higher psi for lower expected work.)
    plan_better = (two_log < two_log_gb - 0.5 and phi <= phi_gb
                   and node_psi_max <= node_psi_max_gb and node_psi_max <= Pm.PSI_MAX
                   and dres['boot']['psi'] <= d_gb['boot']['psi'] and boot_n1_ok)

    # --- QUANTITATIVE SUBTREE-OVERLAP (independence) BOUND -----------------------------------
    # DESCENT.md (H5) assumes distinct relations of a node have distinct window primes, so their
    # subtrees descend disjoint ideals and failures are independent (this underpins the per-node
    # retry 1/(1-psi), the subtree recursion, and the boot bound psi^16). The assumption can FAIL
    # only if two distinct relations share a window prime, or two subtrees later draw the same
    # special-q. Both are collisions over the bin's degree-1 ideal population, which DESCENT.md
    # certifies as >= 2^63 per bin. Bound the collision probability by a union/birthday argument,
    # using a CONSERVATIVE population of 2^63 for EVERY window (true windows (2^69,2^n] are far
    # larger): per node, <= C(mu,2) * (kA+kB)^2 / 2^63 over its kept distinct relations; plus the
    # boot's 16 relations; plus special-q draws across the tree (generously bounded by 2^16). This
    # is a counting bound on top of the already-assumed H1 smoothness (window large primes modelled
    # as ~uniform over the degree-1 ideals of their band), not a new strong heuristic.
    POP = 2.0 ** 63.0
    overlap = 0.0
    for key, dd in dres['DET'].items():
        if not dd:
            continue
        (b, side) = key
        n, iA, kA, kB, R, thin = DS.PLAN16[(b[0], side)]
        mu = dd['mu']
        overlap += (mu * (mu - 1) / 2.0) * ((kA + kB) ** 2) / POP
    bkA = dres['boot']['kA']
    overlap += (Pm.MIN_RELS * (Pm.MIN_RELS - 1) / 2.0) * ((bkA + 1) ** 2) / POP
    T_sq = 2.0 ** 16                           # generous bound on total special-q ideals drawn
    overlap += (T_sq * (T_sq - 1) / 2.0) / POP
    overlap_log2 = math.log2(overlap)
    overlap_ok = overlap <= 2.0 ** -25         # require the independence failure prob to be tiny

    # the recalibration, via the dependency's OWN ledger function, at the re-optimized E[D] and cap
    tot_new = M.total_log2(log2_relcol, log2_la, NEW_CAP)
    x15_new = M.total_log2(log2_relcol + math.log2(1.5), log2_la, NEW_CAP)  # x1.5-sieve stress
    x15_gb = M.total_log2(log2_relcol + math.log2(1.5), log2_la, cap_gb)
    margin = 124.0 - x15_gb                                           # dependency's own absolute x1.5 margin
    meter = x15_new + margin
    # Success subtracts the per-boot failure (2*phi), the Markov descent-cap tail, AND the
    # subtree-overlap (independence-failure) probability computed above.
    succ_new = (1 - 2.0**-190) * (1 - 2*phi - 2.0**(two_log - NEW_CAP) - overlap)
    succ_15 = (1 - 2.0**-190) * (1 - 2*phi - 2.0**(two_log + math.log2(1.5) - NEW_CAP) - overlap)

    # Preprocessing (target-independent), consistent with the x1.5-sieve scored ledger: the
    # x1.5-STRESSED relation collection (2^122.767547) (+) linear algebra (+) matrix generator 2^90,
    # Schirokauer 2^88, filtering 2^80, factor base 2^72. Descent (2^119.455) and verification (2^11)
    # are online/per-target and excluded.
    PRE_SMALL = [90.0, 88.0, 80.0, 72.0]
    preproc = math.log2(sum(2.0**r for r in [log2_relcol + math.log2(1.5), log2_la] + PRE_SMALL))
    DECL_PREPROC = 123.138

    A = dict(log2_relcol=round(log2_relcol, 4), log2_relcol_x1p5=round(log2_relcol + math.log2(1.5), 4),
             log2_la=round(log2_la, 4),
             two_log_descent_gbotrel=round(two_log_gb, 3), boot_phi_gbotrel=float(f"{phi_gb:.3e}"),
             two_log_descent_reoptimized=round(two_log, 3), boot_phi_reoptimized=float(f"{phi:.3e}"),
             node_psi_max=round(node_psi_max, 4), plan_better=bool(plan_better),
             subtree_overlap_prob_log2=round(overlap_log2, 2), subtree_overlap_ok=bool(overlap_ok),
             cap_dependency=cap_gb, dependency_total=round(tot_gb, 6), dependency_success=round(succ_gb, 4),
             new_cap=NEW_CAP, recalibrated_total=round(tot_new, 6),
             x1p5_sieve_ledger_SCORED=round(x15_new, 6), cosmetic_padding_to_124=round(margin, 4),
             padded_meter_not_scored=round(meter, 6), modelled_success=round(succ_new, 6),
             success_at_1p5x_descent=round(succ_15, 6),
             preprocessing_log2_computed=round(preproc, 6), preprocessing_log2_declared=DECL_PREPROC)
    err("=== (A) evaluated models + descent-plan re-optimization + cap recalibration ===")
    err(f"  [evaluated] relation collection 2^{log2_relcol:.4f}, linear algebra 2^{log2_la:.4f}")
    err(f"  [self-check] gbotrel plan: E[D] 2^{two_log_gb:.3f}, boot phi {phi_gb:.3e}, total "
        f"2^{tot_gb:.6f} (published 123.607459), success {succ_gb:.4f} (published 0.752)")
    err(f"  [re-optimized plan] E[D] 2^{two_log:.3f} (was 2^{two_log_gb:.3f}), boot phi {phi:.3e} "
        f"(was {phi_gb:.3e}), max node psi {node_psi_max:.4f} (was {node_psi_max_gb:.4f}, "
        f"<= PSI_MAX {Pm.PSI_MAX}), boot n1 {dres['boot']['n1']} <= LMAX {Pm.LMAX}; "
        f"plan_better: {plan_better}")
    err(f"  [independence] quantitative subtree-overlap bound P(any child-prime/special-q collision) "
        f"<= 2^{overlap_log2:.2f} (conservative pop 2^63/window; <= 2^-25 required: {overlap_ok})")
    err(f"  [recalibrated] cap 2^{NEW_CAP} (was 2^{cap_gb}): success {succ_new:.6f} "
        f"(incl. -overlap), success@1.5x-descent {succ_15:.6f}")
    err(f"  [scored] x1.5-sieve ledger 2^{x15_new:.6f} (expected total 2^{tot_new:.6f}; dependency's "
        f"padded meter 2^{meter:.6f} = ledger + {margin:.4f} cosmetic padding, NOT scored)")
    err(f"  [preprocessing] x1.5-stressed computed 2^{preproc:.6f}, declared 2^{DECL_PREPROC} "
        f"(>= computed: {DECL_PREPROC >= preproc}; < ledger: {DECL_PREPROC < x15_new})")
    # SCORE = the x1.5-sieve worst-case ledger (retains the dependency's full sieve cushion); drop
    # only the dependency's cosmetic padding to a round 2^124. Require the claim to cover the
    # x1.5-sieve ledger, success >= 0.39 nominally and at 1.5x descent, the ledger below the
    # dependency's 2^124, and the declared (stressed) preprocessing to cover the computed value.
    okA = (abs(tot_gb - 123.607459) < 1e-3 and abs(succ_gb - 0.752) < 2e-3
           and plan_better and overlap_ok
           and succ_new >= 0.39 and succ_15 >= 0.39
           and x15_new < 124.0 and CLAIM >= x15_new and x15_new > tot_new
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
                "gbotrel/stnfs-aslice-v25p; the SCORE is the dependency's OWN x1.5-sieve worst-case "
                "ledger (every sieve constant x1.5; relation collection 2^122.767547, linear algebra "
                "2^120.9943) at a descent cap of 2^119.455 = 2^123.245945, retaining the full "
                "x1.5-sieve robustness cushion. The descent cap is lowered from the dependency's "
                "2^122.5 because the descent SCHEDULE is re-optimized: a lower-E[D] schedule found by coordinate-descent search (not claimed globally optimal) over "
                "the dependency's OWN descent16 model (over per-node n,iA,kA,kB,R and the boot, boot "
                "n1<=LMAX=235) lowers its expected two-log descent work from E[D]=2^120.466 to 2^118.028 "
                "(-2.438 bits), lowering the MAXIMUM node failure probability (max node psi 0.479 < 0.653), "
                "the boot psi (0.624 < 0.679) and the boot failure probability (5.28e-4 < 2.02e-3), all "
                "<= PSI_MAX=0.8 (not every individual node improves). gbotrel's shipped plan is "
                "preserved (PLAN16_GBOTREL) and reproduced as a self-check, and the bundled evidence16.py "
                "validates the re-optimized plan through all eighteen internal checks. The descent "
                "success posture is 0.627 nominal and 0.441 at 1.5x descent. "
                "No new heuristic, kernel, cost row, measured statistic, or construction is introduced; "
                "no full-size run; no hardness beyond the dependency's heuristics; no comparison to any "
                "other submission."),
    "dependency": "gbotrel/stnfs-aslice-v25p (bundled under dependency-gbotrel-aslice-v25p/)",
    "models_evaluated_in_process": A,
    "claimed_time_log2": CLAIM,
    "x1p5_sieve_ledger_scored": A.get("x1p5_sieve_ledger_SCORED") if A else None,
    "padded_meter_not_scored": A.get("padded_meter_not_scored") if A else None,
    "claim_ge_x1p5_sieve_ledger": bool(A.get("x1p5_sieve_ledger_SCORED", 999) <= CLAIM) if A else False,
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
    "descent_plan_reoptimized": True,
    "E_descent_gbotrel_log2": A.get("two_log_descent_gbotrel") if A else None,
    "E_descent_reoptimized_log2": A.get("two_log_descent_reoptimized") if A else None,
    "descent_plan_better": bool(A.get("plan_better")) if A else False,
    "subtree_overlap_prob_log2": A.get("subtree_overlap_prob_log2") if A else None,
    "subtree_overlap_independence_ok": bool(A.get("subtree_overlap_ok")) if A else False,
    "scope": ("Evaluates the dependency's production yield/cost/linear-algebra/descent models "
              "in-process. Reproduces its relation collection 2^122.1826, linear algebra 2^120.9943, "
              "and -- with gbotrel's SHIPPED descent plan -- expected two-log descent work 2^120.466, "
              "total 2^123.607459 and success 0.752 as a self-check. The descent SCHEDULE is then "
              "re-optimized (coordinate-descent over the dependency's own descent16 node/boot controls, "
              "boot n1<=LMAX=235), giving expected two-log descent work 2^118.028 at a lower maximum node "
              "failure probability (0.479) and lower boot failure probability (5.28e-4), both <= PSI_MAX; "
              "the bundled evidence16.py validates this re-optimized plan through all "
              "eighteen internal checks. Recomputes at descent cap 2^119.455 via the dependency's own "
              "model16.total_log2 the x1.5-sieve worst-case ledger (every sieve constant x1.5, relcol "
              "2^122.767547) = 2^123.245945 (SCORED), the expected total 2^122.851424, and the "
              "dependency's padded meter (ledger + cosmetic padding, NOT scored). Independently verifies "
              "the integer discriminant and the field construction. No production discrete log is run; "
              "the dependency's full package is bundled."),
}
print(json.dumps(report))
sys.exit(0 if (okA and okB) else 1)
