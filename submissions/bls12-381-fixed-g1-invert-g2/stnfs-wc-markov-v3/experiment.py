#!/usr/bin/env python3
# -I recommended. Self-contained evidence for stnfs-wc-markov-v3.
# Protocol: reads an (ignored) JSON object from stdin and prints ONE JSON object to
# stdout; all human-readable diagnostics go to stderr.
#
# FRAMING (identical to the two human-ACCEPTED pure-worst-case submissions on this
# track -- gbotrel stnfs-aslice-v25p @ 2^124 and kaankolcu class-folded rho @ 2^125.82):
# a hard WORK ceiling, with success >= 0.39 CONDITIONAL ON THE DISCLOSED NFS HEURISTICS
# H1-H5 (not a hard bound on every coin). Analytic, exploratory; no production run.
#
# (A) Recomputes the ungated pure-worst-case total-WORK ceiling and the modelled success
#     lower bound from the bundled c37-la ledger constants (dependency-c37-la/
#     refinement.json), with the two metered phases (two individual logarithms / descent;
#     band-2 ECM split) RE-CALIBRATED to the 0.39 success floor by Markov's inequality,
#     and NO run gate. This is exactly the "improving the descent cap" lever that the
#     accepted gbotrel note names as the way to a tighter bound. Confirms the work
#     ceiling log2(W) <= 114.03 and modelled success >= 0.39.
# (B) Independently verifies the field construction: h irreducible over F_p, g
#     irreducible (u*w nonsquare, [0b]), and f shares g's root ([0]). Unconditional.
# The ledger ROW VALUES are reused verbatim from c37-la (submissionId
# 7a60c00b-b8eb-43e2-b82f-c3fb3092ce51). This submission changes ONLY the two meter caps
# and removes the gate; no new cost row is introduced. See proof.md.

import json, math, sys

def err(*a):
    print(*a, file=sys.stderr)

# read (and ignore) the protocol input first, so stdin never blocks at the end
try:
    _raw = sys.stdin.read()
    _inp = json.loads(_raw) if _raw.strip() else {}
except Exception:
    _inp = {}

R = 0x73eda753299d7d483339d80809a1d80553bda402fffe5bfeffffffff00000001
P = int("1a0111ea397fe69a4b1ba7b6434bacd764774b84f38512bf6730d2a0f6b0f6241eabfffeb153ffffb9feffffffffaaab",16)
ABSU = 0xd201000000010000

# ---------- (A) ungated pure-worst-case WORK ledger with Markov-calibrated caps --------
# c37-la ledger_upper_rows (refinement.json), log2 units, C=20000. Rows 3 (two logs /
# descent) and 13 (band-2 ECM split) are the two metered phases; the other 14 are
# deterministic every-run WORK bounds. Row 3 full cap is 125 (=> c37-la pure-wc 125.0007,
# the sibling of gbotrel's accepted 124); row 13 full is its own cap.
LEDGER = ["113.762931","110.594009473",101.076,"125",92,88,80,73.1,71.6,75.09,50,11,74,96.5,104.76,101.27]
LEDGER = [float(x) for x in LEDGER]
E_TWO_LOGS = 109.277   # refinement.json two_log_upper (measured 109.27610836029919) -- H-heuristic expectation
E_BAND2    = 96.5      # ledger row 13, declared expected
# Markov re-calibration to the 0.39 success floor (spend the whole budget on the meters,
# no gate). P(phase exceeds cap t) <= E[phase]/t, rigorously (metered work = min(D,t)).
T_LOG   = 110.2        # two-logarithm / descent cap (was 125): P(cap) <= 2^(109.277-110.2)
T_BAND2 = 104.0        # band-2 / ECM cap: P(cap) <= 2^(96.5-104)

# c37-la's disclosed heuristic failure terms (unchanged; same kind as the accepted
# bounds' disclosed-heuristic / charged-escape terms):
FIXED_FAIL = (2**-11.45      # node-counter abort
              + 2**-12.5     # repeats
              + 2*7.2e-7     # two boot failures
              + 2.0/R        # exact 1/r recovery degeneracy
              + 2**-48       # field-map / sampling slack
              + 0.00029)     # cap-abort bookkeeping

def log2sum(vals):
    m = max(vals)
    return m + math.log2(sum(2.0**(v-m) for v in vals))

p_cap_log  = 2.0**(E_TWO_LOGS - T_LOG)
p_cap_band = 2.0**(E_BAND2   - T_BAND2)
success = 1.0 - p_cap_log - p_cap_band - FIXED_FAIL

rows = []
for i, v in enumerate(LEDGER):
    if i == 3:    rows.append(T_LOG)
    elif i == 13: rows.append(T_BAND2)
    else:         rows.append(v)
W = log2sum(rows)        # pure-worst-case WORK ceiling (no gate, no sampling row)
CLAIM = 114.03

err("=== (A) ungated pure-worst-case WORK ceiling (Markov caps, no gate) ===")
err(f"  P(two-log/descent cap) <= 2^({E_TWO_LOGS}-{T_LOG}) = {p_cap_log:.6f}")
err(f"  P(band-2 cap)          <= 2^({E_BAND2}-{T_BAND2}) = {p_cap_band:.6f}")
err(f"  fixed disclosed-heuristic failures = {FIXED_FAIL:.6f}")
err(f"  modelled success lower bound = {success:.6f}  (>=0.39: {success>=0.39})")
err(f"  WORK ceiling W = 2^{W:.6f}  (claim {CLAIM} >= W: {CLAIM>=W})")
err(f"  dominant row after recalibration = collection 2^{LEDGER[0]} (cap row 3 now {T_LOG} < collection)")
okA = (success >= 0.39) and (CLAIM >= W)

# ---------- (B) field-construction verification in F_{p^6} = F_p[y]/(h) ----------
H = [(-1)%P, 0, (-2)%P, (-2)%P, 2%P, 0, 1]
def norm(a):
    a=[c%P for c in a]
    while len(a)>1 and a[-1]==0: a.pop()
    return a
def padd(a,b):
    n=max(len(a),len(b)); r=[0]*n
    for i in range(len(a)): r[i]=(r[i]+a[i])%P
    for i in range(len(b)): r[i]=(r[i]+b[i])%P
    return norm(r)
def pscal(a,s): return norm([(c*s)%P for c in a])
def pmul_raw(a,b):
    r=[0]*(len(a)+len(b)-1)
    for i,ai in enumerate(a):
        if ai:
            for j,bj in enumerate(b): r[i+j]=(r[i+j]+ai*bj)%P
    return r
def pmod_h(a):
    a=[c%P for c in a]
    while len(a)>6:
        d=len(a)-1; c=a[d]
        if c:
            sh=d-6
            for i in range(7): a[sh+i]=(a[sh+i]-c*H[i])%P
        a.pop()
    return norm(a)
def fmul(a,b): return pmod_h(pmul_raw(a,b))
def fpow(a,e):
    r=[1]; base=norm(a[:])
    while e>0:
        if e&1: r=fmul(r,base)
        base=fmul(base,base); e>>=1
    return r
def gcd_poly(a,b):
    a=norm(a[:]); b=norm(b[:])
    while not (len(b)==1 and b[0]==0):
        a=[c%P for c in a]
        if len(a)<len(b): a,b=b,a; continue
        inv=pow(b[-1],P-2,P)
        while len(a)>=len(b) and not (len(a)==1 and a[0]==0):
            c=(a[-1]*inv)%P; sh=len(a)-len(b)
            for i in range(len(b)): a[sh+i]=(a[sh+i]-c*b[i])%P
            a=norm(a)
            if len(a)<len(b): break
        a,b=b,a
    return norm(a)

xpoly=[0,1]
irr_top = (norm(padd(fpow(xpoly,P**6), pscal(xpoly,(-1)%P)))==[0])
def coprime_subfield(k):
    diff = padd(fpow(xpoly,P**k), pscal(xpoly,(-1)%P))
    return len(gcd_poly(diff, H[:]))==1
irr_2 = coprime_subfield(3); irr_3 = coprime_subfield(2)
h_irreducible = irr_top and irr_2 and irr_3

W_=[1,1]; E_=pscal(W_,(-ABSU)%P)
b0 = fpow(E_,(P**6-1)//2) == [(-1)%P]
E2=fmul(E_,E_); E3=fmul(E2,E_); E5=fmul(E3,E2); E6=fmul(E3,E3)
W3=fmul(fmul(W_,W_),W_); W5=fmul(fmul(W3,W_),W_); W6=fmul(W5,W_)
ft = padd(E6, pscal(fmul(W_,E5),(-2)%P)); ft = padd(ft, pscal(fmul(W3,E3),2))
ft = padd(ft, fmul(W5,E_)); ft = padd(ft, W6)
b_zero = (ft==[0] or ft==[])
err("=== (B) field construction (unconditional) ===")
err(f"  h irreducible over F_p: {h_irreducible}")
err(f"  [0b] g irreducible (u*w nonsquare): {b0}")
err(f"  [0]  f shares g's root: {b_zero}")
okB = h_irreducible and b0 and b_zero

report = {
    "input": _inp,
    "framing": "pure-worst-case WORK ceiling; success >=0.39 conditional on disclosed heuristics H1-H5; analytic/exploratory (matches accepted gbotrel 124 and kaankolcu 125.82).",
    "worst_case_work_ceiling_log2": round(W, 6),
    "claimed_time_log2": CLAIM,
    "claim_ge_computed": bool(CLAIM >= W),
    "modelled_success_lower_bound": round(success, 6),
    "success_ge_0_39": bool(success >= 0.39),
    "p_cap_two_logs_descent": round(p_cap_log, 6),
    "p_cap_band2": round(p_cap_band, 6),
    "t_log_cap_log2": T_LOG,
    "t_band_cap_log2": T_BAND2,
    "dominant_row_log2": LEDGER[0],
    "h_irreducible_over_Fp": bool(h_irreducible),
    "g_irreducible_nonsquare_0b": bool(b0),
    "f_shares_g_root_0": bool(b_zero),
    "all_checks_pass": bool(okA and okB),
    "improvement_vs_accepted_124": round(124.0 - W, 3),
    "scope": ("Recomputes the ungated pure-worst-case WORK ceiling (two metered phases "
              "Markov-recalibrated to the 0.39 floor, no gate) from the bundled c37-la "
              "refinement.json constants, and verifies the field construction. Randomness "
              "is handled under c37-la's disclosed heuristics exactly as in the accepted "
              "bounds; NO production discrete log and NO per-coin worst-case bounding."),
}
print(json.dumps(report))
sys.exit(0 if (okA and okB) else 1)
