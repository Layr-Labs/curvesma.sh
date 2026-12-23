# Generate AArch64 .s for secp256k1 6-class canonicalisation, normal form.
# Contract (inlined instance inside phase C, no call/ret):
#   in:  x = x0-x3 (canonical, reloaded from walker record; the 2 ldp
#        reload is priced in phase-C loads, not counted here),
#        y = x8-x11 (canonical Y3, in the Y-mul output registers),
#        c = x19 (hoisted const 2^32+977), x24 = step-table base
#        (beta constant limbs stored at [x24-32, x24)), x25 = walker
#        record base (X at +0, Y at +32, offset at +64).
#   out: xc = min(x, beta*x, beta^2*x) in x0-x3;
#        yc = even member of {y, p-y} (y=0 -> 0) stored to record
#        Y slot [x25+32, x25+64). (xc, yc) is the canonical orbit
#        representative: xc^3+7 = x^3+7 since beta^3 = 1, yc^2 = y^2.
# Count: parity fold expected 4 (tbz 1 even; odd-common 7; odd-worst
# 10 with the carry handler; flip rate 1/2) + yc store 2 + beta load 2
# + mul charged 104 (exact fe_mul.s text spliced in, incl. its local
# labels renamed for this instance) + beta^2 x expected 13 / worst 18
# + min-of-three charged 9 (expected 8.167) / worst 24
# = 134 expected; worst 10+2+2+113+18+24 = 169; static text 183.
# Branch prediction is not priced in the scalar model.
#
# beta^2 x derivation: beta^2 = -1-beta, so beta^2 x = -S (mod p)
# with S = x + beta*x in [0, 2p). Form s = S mod 2^256 first (chain
# into x12-x15, cf = carry out in x16); adding c into limb 0 before
# the chain would lose its overflow (x0+c can wrap). Then d0 = s0+c:
# limb-0 wrap (s0 >= 2^64-c, rate ~2^-32) branches to b2_dcarry,
# which propagates into x13-x15; S >= p iff cf=1 or d=s+c carries
# out of limb 3, neither alone sufficient. Common paths keep e's
# upper limbs as s's upper limbs in place (e = [x17,x13,x14,x15]):
# cf=0 and no d-carry: S<p, e=d (path 12); cf=1: kc=c, e0=d0+c with
# carry handler into x13-x15 (14 common, 18 worst). In b2_dcarry,
# d0<c (s0 wrapped), so the kc add cannot carry and needs no
# handler (16/17). Negate e into the scattered bank
# b2x' = [x12,x16,x17,x18] (x12=s0 dead, x16=cf dead after the
# tests, x17=e0 consumed first). b2x' = -(d+kc) mod 2^256 equals
# beta^2 x except S=0 (x=0), where b2x'=p; used only inside the
# min, which p cannot win (min(0,0,p)=0). P(S<p) ~ 1/2 and
# P(cf=1) ~ 1/2 (x,beta*x near-uniform on [0,p); p<=S<2^256 has
# probability ~2^-224), so expected 13.0. Labels b2_dcarry/b2_kc/
# b2_neg renamed per instance; x0-x3 and bx x8-x11 preserved.
#
# Min-of-three: top limb decides the 256-bit order unless equal,
# so cmp/b.hi/b.lo first (paths 2 keep / 7 take incl. 4 mov), full
# subs/sbcs compare only on equal tops (rate ~2^-64 heuristic),
# ties keep the incumbent, so the min value is exact. Round 1:
# bx x8-x11 vs x x0-x3; round 2: b2x' [x12,x16,x17,x18] vs current
# min. Take probabilities from exchangeability of the triple under
# the cyclic GLV action: expected (2+7)/2 + (2*2+7)/3 = 8.167,
# charged 9; worst 24 (equal tops + take both rounds). x=0 triple
# (0,0,p): round 1 equal tops, full compare, keep; round 2 top hi,
# keep. Labels min1_take/min2/min2_take/min_done renamed per
# instance; min_done is the next instruction after canon.
#
# Parity fold: p is odd, so for y != 0 exactly one of y, p-y is
# even; yc is that even member, unique. y = 0 is even, yc = 0.
# tbz y0,#0,yc_store (y even, keep); else negate in place:
# p-y = -(y+c) (mod 2^256). Only limb 0 needs the +c unless it
# carries (y0 >= 2^64-c, rate ~2^-32 given odd): adds x8,x8,c;
# b.cc yc_neg skips the handler adds/adcs x3 that propagates the
# carry into x9-x11 (y+c < 2^256 since y < p, so the handler chain
# cannot carry out of x11); then subs/sbcs x4 from xzr into x8-x11.
# Sign s = +1 iff y even, -1 iff y odd. Local labels (yc_store,
# yc_neg, spliced mul_cond_top/mul_cond_done, b2_*, min*) are
# renamed per inlined instance; mul_cond_done is the beta^2 x first
# instruction, yc_store the yc store.
#
# Register peak: mul instance 20 distinct (x0-x19) + 6 phase-C
# pointers x20-x25 + inv_acc x26-x29 + offset x30 live across = 31.
# Canon writes x0-x18 only; the scattered b2x' bank is disjoint
# from x, bx and every live-across value. y is stored before the
# mul overwrites x8-x11; x survives the parity fold and the mul.

lines = []
def e(s): lines.append("\t" + s)
def note(s): lines.append("// " + s)

note("secp256k1 6-class canonicalisation, normal form, inlined instance")
note("in x=x0-x3 y=x8-x11 c=x19 x24=step base (beta at -32) x25=record")
note("out xc=x0-x3, yc even member of {y,p-y} stored [x25+32];")
note("134 instructions expected, 169 worst (branch-priced parity/mul/beta2/min)")
lines.append("\t.text")
lines.append("\t.globl fe_canon_inlined")
lines.append("fe_canon_inlined:")

note("parity fold (expected 4, worst 10): tbz keeps even y; odd y")
note("negates p-y = -(y+c) into x8-x11, carry handler if y0 wraps")
e("tbz x8, #0, yc_store")
e("adds x8, x8, x19")
e("b.cc yc_neg")
e("adds x9, x9, #1")
e("adcs x10, x10, xzr")
e("adcs x11, x11, xzr")
lines.append("yc_neg:")
e("subs x8, xzr, x8")
e("sbcs x9, xzr, x9")
e("sbcs x10, xzr, x10")
e("sbcs x11, xzr, x11")
lines.append("yc_store:")
note("yc store (2) to walker record Y slot")
e("stp x8, x9, [x25, #32]")
e("stp x10, x11, [x25, #48]")

note("beta load (2) into mul b registers x4-x7")
e("ldp x4, x5, [x24, #-32]")
e("ldp x6, x7, [x24, #-16]")

note("beta*x (charged 104, worst 113): exact fe_mul.s text, bx -> x8-x11")
mul = []
for line in open("fe_mul.s"):
    s = line.split("//")[0].strip()
    if s and not s.startswith("."):
        mul.append(s)
assert mul[0] == "fe_mul_inlined:"
mul = mul[1:]
n_ins = sum(1 for s in mul if not s.endswith(":"))
assert n_ins == 121, n_ins
for s in mul:
    if s.endswith(":"):
        lines.append(s)
    else:
        e(s)

note("beta^2 x (expected 13, worst 18): s=x+bx -> x12-x15, cf=x16;")
note("e=[x17,x13,x14,x15], b2x'=-e -> [x12,x16,x17,x18], kc=c iff S>=p")
for s in [
    "adds x12, x0, x8", "adcs x13, x1, x9", "adcs x14, x2, x10",
    "adcs x15, x3, x11", "adc x16, xzr, xzr",
    "adds x17, x12, x19", "b.cs b2_dcarry",
    "cbz x16, b2_neg",
    "adds x17, x17, x19", "b.cc b2_neg",
    "adds x13, x13, #1", "adcs x14, x14, xzr", "adcs x15, x15, xzr",
    "b b2_neg",
]:
    e(s)
lines.append("b2_dcarry:")
for s in [
    "adcs x13, x13, xzr", "adcs x14, x14, xzr", "adcs x15, x15, xzr",
    "cbnz x16, b2_kc", "b.cc b2_neg",
]:
    e(s)
lines.append("b2_kc:")
e("adds x17, x17, x19")
lines.append("b2_neg:")
for s in [
    "subs x12, xzr, x17", "sbcs x16, xzr, x13",
    "sbcs x17, xzr, x14", "sbcs x18, xzr, x15",
]:
    e(s)

note("min-of-three (charged 9, worst 24): top-limb branch, full")
note("compare only on equal tops; b2x' bank [x12,x16,x17,x18]")
for s in [
    "cmp x11, x3", "b.hi min2", "b.lo min1_take",
    "subs xzr, x8, x0", "sbcs xzr, x9, x1", "sbcs xzr, x10, x2",
    "sbcs xzr, x11, x3", "b.cs min2",
]:
    e(s)
lines.append("min1_take:")
for s in ["mov x0, x8", "mov x1, x9", "mov x2, x10", "mov x3, x11"]:
    e(s)
lines.append("min2:")
for s in [
    "cmp x18, x3", "b.hi min_done", "b.lo min2_take",
    "subs xzr, x12, x0", "sbcs xzr, x16, x1", "sbcs xzr, x17, x2",
    "sbcs xzr, x18, x3", "b.cs min_done",
]:
    e(s)
lines.append("min2_take:")
for s in ["mov x0, x12", "mov x1, x16", "mov x2, x17", "mov x3, x18"]:
    e(s)
lines.append("min_done:")

note("output: xc in x0 x1 x2 x3, yc in record Y slot")
open("fe_canon.s", "w").write("\n".join(lines) + "\n")
n = sum(1 for l in lines if l.startswith("\t") and not l.startswith("\t."))
print(f"fe_canon.s static={n} expected=134 worst=169")
assert n == 183
