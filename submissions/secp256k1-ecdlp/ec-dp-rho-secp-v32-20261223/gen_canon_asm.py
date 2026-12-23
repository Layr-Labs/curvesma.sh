# Generate AArch64 .s for secp256k1 6-class canonicalisation, normal form.
# Contract (inlined instance inside phase C, no call/ret):
#   in:  x = x0-x3 (canonical, reloaded from walker record; the 2 ldp
#        reload is priced in phase-C loads, not counted here),
#        y = x8-x11 (canonical Y3, in the Y-mul output registers),
#        c = x19 (hoisted const 2^32+977), x24 = step-table base
#        (beta constant limbs stored at [x24-32, x24)), x25 = walker
#        record base (X at +0, Y at +32, stored j at +64).
#   out: xc = min(x, beta*x, beta^2*x) left in its winner bank
#        (x x0-x3, bx x8-x11, b2x' [x12,x16,x17,x18]); the min
#        branches to the external per-instance tail entry
#        final_x / final_bx / final_b2 (kernel.md tail text),
#        yc = even member of {y, p-y} (y=0 -> 0) stored to record
#        Y slot [x25+32, x25+64). (xc, yc) is the canonical orbit
#        representative: xc^3+7 = x^3+7 since beta^3 = 1, yc^2 = y^2.
# Count: parity fold expected 4 (tbz 1 even; odd-common 7; odd-worst
# 10 with the carry handler; flip rate 1/2) + yc store 2 + beta load 2
# + mul charged 104 (exact fe_mul.s text spliced in, incl. its local
# labels renamed for this instance) + beta^2 x expected 13 / worst 18
# + min-of-three winner-bank expected 4.833 / worst 17
# = 129.833 expected; worst 10+2+2+113+18+17 = 162; static 185.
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
# Min-of-three winner-bank: top limb decides the 256-bit order
# unless equal, so cmp/b.hi/b.lo rounds with the full subs/sbcs
# compare only on equal tops (rate ~2^-64 heuristic), ties keep
# the incumbent, min value exact. No take movs: the winner stays
# in its bank and the branch goes to that bank's phase-C tail
# copy (final_x/final_bx/final_b2, external targets resolved at
# the inline site; object assembly leaves them undefined).
# Round 1: bx x8-x11 vs x x0-x3 (b.hi -> min2_x, b.lo ->
# min2_bx, equal-top full compare, b.cs min2_x else fallthrough
# min2_bx). Round 2: b2x' [x12,x16,x17,x18] vs round-1 winner.
# Paths: hi 2 / lo 3 per round (the b.lo is executed whenever
# b.hi is not taken); round 2 hi 2/3 / lo 1/3 from cyclic
# exchangeability of the triple (each bank equally likely
# strict minimum); round 1 hi/lo 1/2 needs negation symmetry
# on top (cyclic alone leaves the two ordering orbits' masses
# free, P(lo) in [1/3,2/3]): for x != 0 the triple of -x is
# (p-x, p-beta x, p-beta^2 x) -- shipped b2x' of -x included,
# its p exception being only degenerate x=0 -- reversing
# strict order and swapping hi/lo, so P(hi)=P(lo)=1/2 up to
# equal tops ~2^-64 under the near-uniform-x heuristic, no
# independence assumed. Cyclic-only worst P(lo)=2/3 adds
# 1/6/step (min 5.0), inside headroom/lo-always sensitivity.
# expected (2+3)/2 + (2*2+3)/3 = 4.833 charged at expected;
# common paths 4/5/6, equal-top 8 either way (round 1) and
# 8/9 (round 2, explicit b final_b2), worst 17 (equal tops
# both rounds). Lo-always path 6 (+1.167 vs charged) and
# equal-top-always 17 (+12.167) sensitivities in proof.md.
# x=0 triple (0,0,p): round 1 equal tops, full compare, keep x;
# round 2 b2x' top hi, final_x, xc=0. Min writes nothing
# (compare-only into xzr). Labels min2_x/min2_bx and the
# final_*/tail_*/store_*/dp_* tail labels renamed per inlined
# instance (x8 unroll instances in phase C).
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
# pointers x20-x25 + inv_acc x26-x29 + j x30 live across = 31.
# Canon writes x8-x18 only (min compare-only); the scattered b2x' bank is disjoint
# from x, bx and every live-across value. y is stored before the
# mul overwrites x8-x11; x survives the parity fold and the mul.

lines = []
def e(s): lines.append("\t" + s)
def note(s): lines.append("// " + s)

note("secp256k1 6-class canon, inlined: in x=x0-x3 y=x8-x11 c=x19")
note("x24=step base (beta at -32) x25=record; out xc in winner")
note("bank (branch final_x/final_bx/final_b2), yc even {y,p-y}")
note("stored [x25+32]; 129.833 expected, 162 worst")
lines.append("\t.text")
lines.append("\t.globl fe_canon_inlined")
lines.append("fe_canon_inlined:")

note("parity fold (exp 4, worst 10): tbz keeps even y; odd negates")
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
note("yc store (2)")
e("stp x8, x9, [x25, #32]")
e("stp x10, x11, [x25, #48]")

note("beta load (2)")
e("ldp x4, x5, [x24, #-32]")
e("ldp x6, x7, [x24, #-16]")

note("beta*x (104/113): exact fe_mul.s text, bx -> x8-x11")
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

note("beta^2 x (13/18): s=x+bx, cf=x16, b2x'=[x12,x16,x17,x18]")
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

note("min winner-bank (4.833/17): top-limb branch, full compare")
note("on equal tops, no take movs, branch final_x/final_bx/final_b2")
for s in [
    "cmp x11, x3", "b.hi min2_x", "b.lo min2_bx",
    "subs xzr, x8, x0", "sbcs xzr, x9, x1", "sbcs xzr, x10, x2",
    "sbcs xzr, x11, x3", "b.cs min2_x",
]:
    e(s)
lines.append("min2_bx:")
for s in [
    "cmp x18, x11", "b.hi final_bx", "b.lo final_b2",
    "subs xzr, x12, x8", "sbcs xzr, x16, x9", "sbcs xzr, x17, x10",
    "sbcs xzr, x18, x11", "b.cs final_bx", "b final_b2",
]:
    e(s)
lines.append("min2_x:")
for s in [
    "cmp x18, x3", "b.hi final_x", "b.lo final_b2",
    "subs xzr, x12, x0", "sbcs xzr, x16, x1", "sbcs xzr, x17, x2",
    "sbcs xzr, x18, x3", "b.cs final_x", "b final_b2",
]:
    e(s)

note("out: xc winner bank, yc in record")
open("fe_canon.s", "w").write("\n".join(lines) + "\n")
n = sum(1 for l in lines if l.startswith("\t") and not l.startswith("\t."))
print(f"fe_canon.s static={n} expected=129.833 worst=162")
assert n == 185
