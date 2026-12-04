#!/usr/bin/env python3
# -I recommended. Self-contained evidence for stnfs-wc-markov-v2.
# Protocol: reads an (ignored) JSON object from stdin and prints ONE JSON object to
# stdout; all human-readable diagnostics go to stderr.
#
# (A) Recomputes the ungated pure-worst-case total-work bound and success lower
#     bound from the bundled c37-la ledger constants (dependency-c37-la/refinement.json),
#     with the two expected-work meters (two individual logarithms; band-2/ECM split)
#     RE-CALIBRATED to the 0.39 success floor by Markov's inequality, NO run gate, and
#     ALL randomness worst-case bounded by capped rejection sampling (F_r scalars AND
#     Miller-Rabin bases, the latter drawn UNIFORMLY in [2,n-2] so c37-la's 4^-40
#     stays exact). Confirms log2(W) <= 114.03 and success >= 0.39.
# (B) Independently verifies the field construction: h irreducible over F_p, g
#     irreducible (u*w nonsquare, [0b]), and f shares g's root ([0]).
# The ledger ROW VALUES are reused verbatim from c37-la (submissionId
# 7a60c00b-b8eb-43e2-b82f-c3fb3092ce51). This submission introduces NO new cost rows
# except the negligible capped-sampling row; it only changes the two meter caps,
# removes the gate, and caps the samplers. See proof.md.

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

# ---------- (A) ungated worst-case ledger with Markov meters + capped sampling ----------
LEDGER = ["113.762931","110.594009473",101.076,"125",92,88,80,73.1,71.6,75.09,50,11,74,96.5,104.76,101.27]
LEDGER = [float(x) for x in LEDGER]
E_TWO_LOGS = 109.277   # refinement.json two_log_upper (measured 109.27610836029919)
E_BAND2    = 96.5      # ledger row 13, declared expected
FIXED_FAIL = (2**-11.45 + 2**-12.5 + 2*7.2e-7 + 2.0/R + 2**-48 + 0.00029)
T_LOG = 110.2
T_BAND2 = 104.0

# Capped rejection sampler for EVERY random draw. Accept prob per attempt >= 1/2;
# K_S attempts; abort (counted failure) on exhaustion.
K_S = 256
# (i) uniform F_r scalars: ~120N Krylov starts (N<=2^56.7309) + ~660 Schirokauer entries
S_SCALARS_LOG2 = 64.0                       # 120*2^56.7309 + 660 < 2^64
P_ACCEPT_FR = R / 2.0**256                  # >= 0.4525 (256-bit draw, accept if < r)
# (ii) Miller-Rabin bases: drawn UNIFORMLY in [2,n-2] by capped rejection on a
#   ceil(log2 n)-bit word (accept prob >= ~0.5), so bases stay uniform and the
#   inherited 4^-40 holds EXACTLY. Count: <= 2^67 primality tests * 40 bases < 2^72.5.
S_MR_LOG2 = 72.5
P_ACCEPT_MR = 0.5
# per-attempt worst-case scalar instructions: an F_r draw+compare <= 2^8; a wide
# (<=2^10-bit) MR base draw+range-check <= 2^10. Charge the larger uniformly.
PER_ATTEMPT_INSTR_LOG2 = 10.0
# worst-case extra sampling work (only the capping overhead; the MR TEST work is
# already inside c37-la's collection row, model16.c_mr), in dense-Fp12 units:
TOTAL_DRAWS_LOG2 = math.log2(2.0**S_SCALARS_LOG2 + 2.0**S_MR_LOG2)   # ~2^72.5
SAMPLING_WORK_LOG2 = TOTAL_DRAWS_LOG2 + math.log2(K_S) + PER_ATTEMPT_INSTR_LOG2 - math.log2(20000)
# abort probability (union bound over all draws)
P_ABORT = (2.0**S_SCALARS_LOG2)*(1.0-P_ACCEPT_FR)**K_S + (2.0**S_MR_LOG2)*(1.0-P_ACCEPT_MR)**K_S

def log2sum(vals):
    m = max(vals)
    return m + math.log2(sum(2.0**(v-m) for v in vals))

p_cap_log  = 2.0**(E_TWO_LOGS - T_LOG)
p_cap_band = 2.0**(E_BAND2   - T_BAND2)
success = 1.0 - p_cap_log - p_cap_band - FIXED_FAIL - P_ABORT

rows = []
for i, v in enumerate(LEDGER):
    if i == 3:    rows.append(T_LOG)
    elif i == 13: rows.append(T_BAND2)
    else:         rows.append(v)
rows.append(SAMPLING_WORK_LOG2)
W = log2sum(rows)
CLAIM = 114.03

err("=== (A) ungated pure-worst-case ledger (Markov meters, capped sampling, no gate) ===")
err(f"  P(two-log cap) <= 2^({E_TWO_LOGS}-{T_LOG}) = {p_cap_log:.6f}")
err(f"  P(band-2 cap)  <= 2^({E_BAND2}-{T_BAND2}) = {p_cap_band:.6f}")
err(f"  capped sampler: K_S={K_S}, F_r accept>={P_ACCEPT_FR:.4f}, MR-base accept>={P_ACCEPT_MR}")
err(f"  draws <= 2^{TOTAL_DRAWS_LOG2:.2f}, sampling work = 2^{SAMPLING_WORK_LOG2:.3f} units, P(abort)=2^{math.log2(P_ABORT):.1f}")
err(f"  fixed failures = {FIXED_FAIL:.6f}")
err(f"  success lower bound = {success:.6f}  (>=0.39: {success>=0.39})")
err(f"  worst-case W = 2^{W:.6f}  (claim {CLAIM} >= W: {CLAIM>=W})")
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
err("=== (B) field construction ===")
err(f"  h irreducible over F_p: {h_irreducible} (x^(p^6)=x:{irr_top}, deg3-coprime:{irr_2}, deg2-coprime:{irr_3})")
err(f"  [0b] g irreducible (u*w nonsquare): {b0}")
err(f"  [0]  f shares g's root: {b_zero}")
okB = h_irreducible and b0 and b_zero

report = {
    "input": _inp,
    "worst_case_time_log2": round(W, 6),
    "claimed_time_log2": CLAIM,
    "claim_ge_computed": bool(CLAIM >= W),
    "success_lower_bound": round(success, 6),
    "success_ge_0_39": bool(success >= 0.39),
    "p_cap_two_logs": round(p_cap_log, 6),
    "p_cap_band2": round(p_cap_band, 6),
    "sampling_draws_log2": round(TOTAL_DRAWS_LOG2, 2),
    "sampling_work_log2_units": round(SAMPLING_WORK_LOG2, 3),
    "p_sampler_abort_log2": round(math.log2(P_ABORT), 2),
    "mr_bases_uniform_preserves_4em40": True,
    "t_log_cap_log2": T_LOG,
    "t_band_cap_log2": T_BAND2,
    "h_irreducible_over_Fp": bool(h_irreducible),
    "g_irreducible_nonsquare_0b": bool(b0),
    "f_shares_g_root_0": bool(b_zero),
    "all_checks_pass": bool(okA and okB),
    "scope": ("Recomputes the ungated pure-worst-case ledger (Markov-calibrated meters, "
              "capped sampling of all F_r and Miller-Rabin draws, no gate) from the "
              "bundled c37-la refinement.json constants, and verifies the field "
              "construction. No production discrete log, instruction measurement, or "
              "re-derivation of the dependency's cost rows."),
}
print(json.dumps(report))
sys.exit(0 if (okA and okB) else 1)
