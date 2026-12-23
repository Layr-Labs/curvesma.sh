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
# + mul charged 108 (exact fe_mul.s text spliced in, incl. its local
# labels renamed for this instance) + beta^2 x 19 + min-of-three 16
# = 151 expected; worst 10+2+2+117+19+16 = 166; static text 171.
# Branch prediction is not priced in the scalar model.
#
# beta^2 x derivation: beta^2 = -1-beta, so beta^2 x = -S (mod p)
# with S = x + beta*x in [0, 2p). Write s = S mod 2^256, cf the
# carry out of the limb chain. d = s + c (mod 2^256) carries out
# iff s >= p; S >= p iff cf = 1 or that carry is set (folded into
# one adcs Z test). Then with kc = c if S >= p else 0, e = d + kc
# and b2x' = -e (mod 2^256) equals beta^2 x, except S = 0 (x = 0)
# where b2x' = p; min(x, bx, p) = 0 is still correct, and b2x' is
# used only inside the min. Adding c into limb 0 before the chain
# would lose its overflow, hence s first, then d.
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
# yc_neg, and the spliced mul_cond_top/mul_cond_done) are renamed
# per inlined instance; mul_cond_done is the beta^2 x first
# instruction, yc_store the yc store.
#
# Register peak: mul instance 20 distinct (x0-x19) + 6 phase-C
# pointers x20-x25 + inv_acc x26-x29 + offset x30 live across = 31.
# y is stored before the mul overwrites x8-x11; x survives the
# parity fold (writes x8-x11 only) and the mul (inputs preserved).

lines = []
def e(s): lines.append("\t" + s)
def note(s): lines.append("// " + s)

note("secp256k1 6-class canonicalisation, normal form, inlined instance")
note("in x=x0-x3 y=x8-x11 c=x19 x24=step base (beta at -32) x25=record")
note("out xc=x0-x3, yc even member of {y,p-y} stored [x25+32];")
note("151 instructions expected, 166 worst (branch-priced parity/mul)")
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

note("beta*x (charged 108, worst 117): exact fe_mul.s text, bx -> x8-x11")
mul = []
for line in open("fe_mul.s"):
    s = line.split("//")[0].strip()
    if s and not s.startswith("."):
        mul.append(s)
# mul body: instructions + local labels, minus the entry label.
assert mul[0] == "fe_mul_inlined:"
mul = mul[1:]
n_ins = sum(1 for s in mul if not s.endswith(":"))
assert n_ins == 122, n_ins
for s in mul:
    if s.endswith(":"):
        lines.append(s)
    else:
        e(s)

note("beta^2 x (19): s=x+bx -> x12-x15, d=s+c -> [x17,x18,x12,x13],")
note("kc=c iff S>=p, e=d+kc, b2x'=-e -> [x14,x15,x16,x17]")
e("adds x12, x0, x8")
e("adcs x13, x1, x9")
e("adcs x14, x2, x10")
e("adcs x15, x3, x11")
e("adc x16, xzr, xzr")
e("adds x17, x12, x19")
e("adcs x18, x13, xzr")
e("adcs x12, x14, xzr")
e("adcs x13, x15, xzr")
e("adcs x14, x16, xzr")
e("csel x16, x19, xzr, ne")
e("adds x17, x17, x16")
e("adcs x18, x18, xzr")
e("adcs x12, x12, xzr")
e("adcs x13, x13, xzr")
e("subs x14, xzr, x17")
e("sbcs x15, xzr, x18")
e("sbcs x16, xzr, x12")
e("sbcs x17, xzr, x13")

note("min-of-three (16): m=min(x,bx) -> x0-x3, then min(m,b2x')")
e("subs xzr, x8, x0")
e("sbcs xzr, x9, x1")
e("sbcs xzr, x10, x2")
e("sbcs xzr, x11, x3")
for i in range(4):
    e(f"csel x{i}, x{8+i}, x{i}, cc")
b2 = ["x14", "x15", "x16", "x17"]
e(f"subs xzr, {b2[0]}, x0")
e(f"sbcs xzr, {b2[1]}, x1")
e(f"sbcs xzr, {b2[2]}, x2")
e(f"sbcs xzr, {b2[3]}, x3")
for i in range(4):
    e(f"csel x{i}, {b2[i]}, x{i}, cc")

note("output: xc in x0 x1 x2 x3, yc in record Y slot")
open("fe_canon.s", "w").write("\n".join(lines) + "\n")
n = sum(1 for l in lines if l.startswith("\t") and not l.startswith("\t."))
print(f"fe_canon.s static={n} expected=151 worst=166")
assert n == 171
