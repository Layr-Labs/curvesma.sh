# Generate AArch64 .s for secp256k1 6-class canonicalisation, normal form.
# Contract (inlined instance inside phase C, no call/ret):
#   in:  x = x0-x3 (canonical, reloaded from walker record; the 2 ldp
#        reload is priced in phase-C loads, not counted here),
#        y = x8-x11 (canonical Y3, in the Y-mul output registers),
#        c = x19 (hoisted const 2^32+977), x24 = step-table base
#        (beta constant limbs stored at [x24-32, x24)), x25 = walker
#        record base (X at +0, Y at +32, offset at +64).
#   out: xc = min(x, beta*x, beta^2*x) in x0-x3;
#        yc = min(y, p-y) stored to record Y slot [x25+32, x25+64).
#        (xc, yc) is the canonical orbit representative: xc^3+7 =
#        x^3+7 since beta^3 = 1, yc^2 = y^2.
# Count: y-sign 16 + yc store 2 + beta load 2 + mul 121 (exact
# fe_mul.s text spliced in) + beta^2 x 19 + min-of-three 16 = 176
# = M + 55 with M = 121. Fully branchless; no threshold register.
#
# beta^2 x derivation: beta^2 = -1-beta, so beta^2 x = -S (mod p)
# with S = x + beta*x in [0, 2p). Write s = S mod 2^256, cf the
# carry out of the limb chain. d = s + c (mod 2^256) carries out
# iff s >= p; S >= p iff cf = 1 or that carry is set (folded into
# one adcs Z test, as in the mul condsub). Then with kc = c if
# S >= p else 0, e = d + kc and b2x' = -e (mod 2^256) equals
# beta^2 x, except S = 0 (x = 0) where b2x' = p; min(x, bx, p) = 0
# is still correct, and b2x' is used only inside the min.
# Check: S < p, S > 0: -e = -(S+c) = p-S (mod 2^256) = beta^2 x.
# S >= p: e = s+2c (mod 2^256), -e = 2p-S in [1, p] (mod 2^256),
# using s = S or S-2^256 in the two sub-cases. Adding c into limb 0
# before the chain would lose its overflow, hence s first, then d.
#
# y-sign: p-y = -(y+c) (mod 2^256) for y > 0, and = p for y = 0;
# min(y, p) = 0 keeps y = 0 correct. Compare-select branchless.
#
# Register peak: mul instance 20 distinct (x0-x19) + 6 phase-C
# pointers x20-x25 + inv_acc x26-x29 + offset x30 live across = 31.
# y is stored before the mul overwrites x8-x11; x survives the
# y-sign part (writes x8-x15 only) and the mul (inputs preserved).

lines = []
def e(s): lines.append("\t" + s)
def note(s): lines.append("// " + s)

note("secp256k1 6-class canonicalisation, normal form, inlined instance")
note("in x=x0-x3 y=x8-x11 c=x19 x24=step base (beta at -32) x25=record")
note("out xc=x0-x3, yc stored [x25+32]; branchless, 176 instructions")
lines.append("\t.text")
lines.append("\t.globl fe_canon_inlined")
lines.append("fe_canon_inlined:")

note("y-sign (16): ny = -(y+c) in x12-x15, yc = min(y, ny) into x8-x11")
e("adds x12, x8, x19")
e("adcs x13, x9, xzr")
e("adcs x14, x10, xzr")
e("adcs x15, x11, xzr")
e("subs x12, xzr, x12")
e("sbcs x13, xzr, x13")
e("sbcs x14, xzr, x14")
e("sbcs x15, xzr, x15")
e("subs xzr, x12, x8")
e("sbcs xzr, x13, x9")
e("sbcs xzr, x14, x10")
e("sbcs xzr, x15, x11")
for i in range(4):
    e(f"csel x{8+i}, x{12+i}, x{8+i}, cc")

note("yc store (2) to walker record Y slot")
e("stp x8, x9, [x25, #32]")
e("stp x10, x11, [x25, #48]")

note("beta load (2) into mul b registers x4-x7")
e("ldp x4, x5, [x24, #-32]")
e("ldp x6, x7, [x24, #-16]")

note("beta*x (121): exact fe_mul.s instruction text, bx -> x8-x11")
mul = []
for line in open("fe_mul.s"):
    s = line.split("//")[0].strip()
    if s and not s.startswith(".") and not s.endswith(":"):
        mul.append(s)
assert len(mul) == 121, len(mul)
for s in mul:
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
print(f"fe_canon.s instructions={n}")
assert n == 176
