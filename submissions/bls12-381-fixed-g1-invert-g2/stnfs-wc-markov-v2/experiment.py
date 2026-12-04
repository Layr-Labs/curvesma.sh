#!/usr/bin/env python3
# -I recommended. Self-contained evidence for stnfs-wc-markov-v1.
#
# Two independent checks, both cheap and exact:
#   (A) Recompute the pure-worst-case (every-run, ungated) total-work bound and the
#       success lower bound from the c37-la ledger rows, with the two expected-work
#       meters (two individual logarithms; band-2 / ECM split) RE-CALIBRATED to the
#       0.39 success floor by Markov's inequality, and NO run gate. Confirms the
#       claimed score 114.03 and success >= 0.39.
#   (B) Re-verify the special-STNFS polynomial selection used by the construction
#       (tower h, g = X^2+|u|w, f = x^12-2w x^10+2w^3 x^6+w^5 x^2+w^6) directly in
#       F_{p^6}=F_p[y]/(h): g irreducible ([0b]) and f shares g's root ([0]).
#
# The ledger ROW VALUES are reused verbatim from the declared dependency
# c37-la (submissionId 7a60c00b-b8eb-43e2-b82f-c3fb3092ce51), file refinement.json.
# This submission introduces NO new cost rows; it only changes the two meters'
# worst-case caps and removes the gate. See proof.md.

import json, math, sys

# ---- protected order r (for the 2/r degeneracy term only) ----
R = 0x73eda753299d7d483339d80809a1d80553bda402fffe5bfeffffffff00000001
# ---- protected field modulus p (BLS12-381) ----
P = int("1a0111ea397fe69a4b1ba7b6434bacd764774b84f38512bf6730d2a0f6b0f6241eabfffeb153ffffb9feffffffffaaab",16)
ABSU = 0xd201000000010000

# ========== (A) ungated worst-case ledger with Markov-recalibrated meters ==========
# c37-la refinement.json ledger_upper_rows (log2 units, C=20000), verbatim:
LEDGER = ["113.762931","110.594009473",101.076,"125",92,88,80,73.1,71.6,75.09,50,11,74,96.5,104.76,101.27]
LEDGER = [float(x) for x in LEDGER]
# Only two rows are expected-work (c37-la section 8): row 3 (two individual logs)
# and row 13 (band-2 / ECM split of kept relations). Their c37-la expected upper bounds:
E_TWO_LOGS = 109.277     # refinement.json two_log_upper (measured 109.27610836029919)
E_BAND2    = 96.5        # ledger row 13, declared expected
# All other 14 rows are every-run (deterministic) bounds, used unchanged.

# Fixed (non-meter) failure terms, from c37-la section 7 / refinement.json:
FIXED_FAIL = (2**-11.45      # node-counter abort (counter_abort_log2_upper)
              + 2**-12.5     # repeats (repeat_log2_upper)
              + 2*7.2e-7     # two boot-phase failures (boot_phi_upper)
              + 2.0/R        # exact 1/r recovery degeneracy (x2 logs)
              + 2**-48       # field-map / sampling slack
              + 0.00029)     # cap_abort bookkeeping (refinement.json)

# Our ungated meter caps (the ONLY change vs c37-la besides removing the gate):
T_LOG = 110.2    # worst-case charged for the two logs (min(D,t) <= t always)
T_BAND2 = 104.0  # worst-case charged for the band-2/ECM split

# THIRD modification: bounded sampling (NO change to c37-la's analysis or yield).
# Every RANDOM draw -- the uniform-F_r LA block-Krylov starting vectors (~120N,
# N<=2^56.7309), the ~660 Schirokauer entries, AND c37-la's Miller-Rabin bases --
# is produced by a CAPPED rejection sampler: draw a 256-bit word, accept if < r
# (for an MR base, reduce into [2,n-2]), at most K_S attempts per draw; on
# exhaustion the run aborts (a counted failure). This only removes the unbounded
# rejection TAIL; the draws stay uniform, so c37-la's Miller-Rabin is UNCHANGED
# (40 random bases per test, 4^-40 false-positive) and its relation-yield analysis
# and every failure term are inherited exactly. The MR base draws are already
# counted inside c37-la's deterministic collection row; capping adds no new charged
# work beyond the F_r-scalar row below.
# r > 2^254.857 so accept prob per attempt >= r/2^256 >= 2^-1.143 ~ 0.4525.
S_SCALARS_LOG2 = 64.0          # upper bound on #uniform-F_r scalars (120*2^56.7309 + 660 < 2^64)
K_S = 256                      # attempt cap per scalar
P_ACCEPT = (R / 2.0**256)      # >= 0.4525
# per-attempt worst-case scalar instructions: 256-bit draw + 4-limb compare <= 2^8
SAMPLING_WORK_LOG2 = S_SCALARS_LOG2 + math.log2(K_S) + 8.0 - math.log2(20000)  # in units
P_SAMPLER_ABORT = 2.0**S_SCALARS_LOG2 * (1.0 - P_ACCEPT)**K_S                   # union bound

def log2sum(vals):
    m = max(vals)
    return m + math.log2(sum(2.0**(v-m) for v in vals))

# Markov: P(work > t) <= E[work]/t  (rigorous, given the dependency's E-bounds)
p_cap_log  = 2.0**(E_TWO_LOGS - T_LOG)
p_cap_band = 2.0**(E_BAND2   - T_BAND2)
success = 1.0 - p_cap_log - p_cap_band - FIXED_FAIL - P_SAMPLER_ABORT

rows = []
for i, v in enumerate(LEDGER):
    if i == 3:   rows.append(T_LOG)
    elif i == 13: rows.append(T_BAND2)
    else:        rows.append(v)
rows.append(SAMPLING_WORK_LOG2)   # capped-sampling worst-case work (new, negligible)
W = log2sum(rows)

CLAIM = 114.03
print("=== (A) ungated pure-worst-case ledger (Markov-calibrated meters, no gate) ===")
print(f"  P(two-log cap)  <= E/t = 2^({E_TWO_LOGS}-{T_LOG}) = {p_cap_log:.6f}")
print(f"  P(band-2 cap)   <= E/t = 2^({E_BAND2}-{T_BAND2}) = {p_cap_band:.6f}")
print(f"  fixed failures  = {FIXED_FAIL:.6f}")
print(f"  capped-sampler: K_S={K_S}, P(accept)>={P_ACCEPT:.4f}, work=2^{SAMPLING_WORK_LOG2:.3f} units, P(abort)=2^{math.log2(P_SAMPLER_ABORT):.1f}")
print(f"  success lower bound = {success:.6f}   (required >= 0.39: {success>=0.39})")
print(f"  worst-case total W  = 2^{W:.6f}")
print(f"  claimed time_log2   = {CLAIM}   (claim >= computed: {CLAIM>=W})")
okA = (success >= 0.39) and (CLAIM >= W)

# ========== (B) re-verify the special polynomial selection in F_{p^6} ==========
H = [(-1)%P, 0, (-2)%P, (-2)%P, 2%P, 0, 1]   # h = y^6+2y^4-2y^3-2y^2-1 (monic deg 6)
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
        # a mod b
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

# h irreducible over F_p (degree 6): x^(p^6)==x mod h AND gcd(x^(p^(6/q))-x,h)=1 for q|6
xpoly=[0,1]
xp6 = fpow(xpoly, P**6)
irr_top = (norm(padd(xp6, pscal(xpoly,(-1)%P)))==[0])          # x^(p^6)-x == 0 mod h
def coprime_subfield(k):
    xpk = fpow(xpoly, P**k)
    diff = padd(xpk, pscal(xpoly,(-1)%P))                      # x^(p^k)-x mod h
    return len(gcd_poly(diff, H[:]))==1                        # gcd deg 0 (unit)
irr_2 = coprime_subfield(3)   # 6/2 = 3
irr_3 = coprime_subfield(2)   # 6/3 = 2
h_irreducible = irr_top and irr_2 and irr_3

W_=[1,1]                       # w = y+1
E_=pscal(W_,(-ABSU)%P)         # u*w = -|u|*(y+1)
b0 = fpow(E_,(P**6-1)//2) == [(-1)%P]       # [0b] g irreducible: u*w nonsquare
E2=fmul(E_,E_); E3=fmul(E2,E_); E5=fmul(E3,E2); E6=fmul(E3,E3)
W3=fmul(fmul(W_,W_),W_); W5=fmul(fmul(W3,W_),W_); W6=fmul(W5,W_)
ft = padd(E6, pscal(fmul(W_,E5),(-2)%P))
ft = padd(ft, pscal(fmul(W3,E3),2))
ft = padd(ft, fmul(W5,E_)); ft = padd(ft, W6)
b_zero = (ft==[0] or ft==[])                # [0] f shares g's root
print("\n=== (B) special polynomial-selection verification in F_{p^6} ===")
print(f"  h irreducible over F_p  (x^(p^6)=x; gcd(x^(p^3)-x,h)=1; gcd(x^(p^2)-x,h)=1): {h_irreducible}")
print(f"    x^(p^6)==x mod h: {irr_top}   coprime to deg-3 subfield: {irr_2}   deg-2 subfield: {irr_3}")
print(f"  [0b] g=X^2+|u|w irreducible (u*w nonsquare in F_p6): {b0}")
print(f"  [0]  f vanishes at g's root (ftil(u*w)=0 in F_p6):   {b_zero}")
okB = h_irreducible and b0 and b_zero

print("\nRESULT:", "PASS" if (okA and okB) else "FAIL")

# ---- machine-readable result (verifier protocol: JSON object on stdout) ----
try:
    _stdin = sys.stdin.read()
    _inp = json.loads(_stdin) if _stdin.strip() else {}
except Exception:
    _inp = {}
report = {
    "input": _inp,
    "worst_case_time_log2": round(W, 6),
    "claimed_time_log2": CLAIM,
    "claim_ge_computed": bool(CLAIM >= W),
    "success_lower_bound": round(success, 6),
    "success_ge_0_39": bool(success >= 0.39),
    "p_cap_two_logs": round(p_cap_log, 6),
    "p_cap_band2": round(p_cap_band, 6),
    "p_sampler_abort_log2": round(math.log2(P_SAMPLER_ABORT), 2),
    "sampling_work_log2_units": round(SAMPLING_WORK_LOG2, 3),
    "t_log_cap_log2": T_LOG,
    "t_band_cap_log2": T_BAND2,
    "h_irreducible_over_Fp": bool(h_irreducible),
    "g_irreducible_nonsquare_0b": bool(b0),
    "f_shares_g_root_0": bool(b_zero),
    "all_checks_pass": bool(okA and okB),
    "scope": ("Recomputes the ungated pure-worst-case ledger with Markov-calibrated "
              "meters and capped sampling from the bundled c37-la refinement.json "
              "constants, and verifies the field construction (h irreducible, [0b], "
              "[0]). It does not run a production discrete log, measure instructions, "
              "or re-derive the dependency's cost rows."),
}
print(json.dumps(report))
sys.exit(0 if (okA and okB) else 1)
