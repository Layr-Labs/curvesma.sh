# Generate AArch64 .s for inlined secp256k1 field mul, normal form.
# p = 2^256 - 2^32 - 977, c = 2^32 + 977 = 0x1000003d1, 2^256 = c (mod p).
# Schoolbook 4x4 product, fold high limbs times c (two rounds), one
# conditional subtraction. Register allocation (inlined form):
#   a=x0-x3, b=x4-x7, t=x8-x15, lo=x16, hi=x17, carry=x18,
#   hoisted const c=x19 only (condsub uses t-p = t+c-2^256).
# Inputs a/b never written. Output canonical limbs in t0-t3 = x8-x11.
# Squaring is the same text with b renamed onto a (S = M, priced as such).
# Bound for one condsub: after fold 1 the value is low256 + carry*2^256
# with carry < 2^34; fold 2 gives V = t + ovf*2^256 = low256 + carry*c
# < 2^256 + 2^67 < 2p, and V = a*b (mod p), so select t-p iff ovf=1 or
# t >= p.

A = [f"x{i}" for i in range(4)]
B = [f"x{i}" for i in range(4, 8)]
T = [f"x{i}" for i in range(8, 16)]
lo, hi, carry = "x16", "x17", "x18"
c = "x19"


def build(kind):
    lines = []
    def e(s): lines.append("\t" + s)
    lines.append(f"// secp256k1 field {kind}, normal form, inlined instance")
    lines.append("// a=x0-x3 b=x4-x7 c=x19 (hoisted const); out x8-x11")
    lines.append("\t.text")
    lines.append(f"\t.globl fe_{kind}_inlined")
    lines.append(f"fe_{kind}_inlined:")
    # Product row 0: t0/t1 direct, then accumulate.
    e(f"mul {T[0]}, {A[0]}, {B[0]}")
    e(f"umulh {T[1]}, {A[0]}, {B[0]}")
    for j in range(1, 4):
        e(f"mul {lo}, {A[j]}, {B[0]}")
        e(f"umulh {hi}, {A[j]}, {B[0]}")
        e(f"adds {T[j]}, {T[j]}, {lo}")
        e(f"adc {T[j+1]}, {hi}, xzr")
    # Product rows 1..3.
    for i in range(1, 4):
        cin = None
        for j in range(4):
            e(f"mul {lo}, {A[j]}, {B[i]}")
            e(f"umulh {hi}, {A[j]}, {B[i]}")
            if cin is not None:
                e(f"adds {lo}, {lo}, {cin}")
                e(f"adcs {hi}, {hi}, xzr")
            e(f"adds {T[i+j]}, {T[i+j]}, {lo}")
            e(f"adc {carry}, {hi}, xzr")
            cin = carry
        e(f"mov {T[i+4]}, {carry}")
    # Fold 1: t[i-4] += t[i] * c for i=4..7, carry out is < 2^34.
    cin = None
    for i in range(4, 8):
        e(f"mul {lo}, {T[i]}, {c}")
        e(f"umulh {hi}, {T[i]}, {c}")
        if cin is not None:
            e(f"adds {lo}, {lo}, {cin}")
            e(f"adcs {hi}, {hi}, xzr")
        e(f"adds {T[i-4]}, {T[i-4]}, {lo}")
        e(f"adc {carry}, {hi}, xzr")
        cin = carry
    # Fold 2: t += carry * c; ovf (0/1) left in T[4].
    e(f"mul {lo}, {carry}, {c}")
    e(f"umulh {hi}, {carry}, {c}")
    e(f"adds {T[0]}, {T[0]}, {lo}")
    e(f"adcs {T[1]}, {T[1]}, {hi}")
    e(f"adcs {T[2]}, {T[2]}, xzr")
    e(f"adcs {T[3]}, {T[3]}, xzr")
    e(f"adc {T[4]}, xzr, xzr")
    # Conditional subtraction: d = t + c (mod 2^256) equals t - p when
    # V = t + ovf*2^256 >= p, i.e. iff ovf=1 or t+c carries out.
    # adcs tmp, ovf, xzr folds the carry-out flag into ovf: Z=1 iff
    # ovf=0 and no carry-out, so csel ne selects d exactly then.
    d = [T[5], T[6], T[7], lo]
    e(f"adds {d[0]}, {T[0]}, {c}")
    e(f"adcs {d[1]}, {T[1]}, xzr")
    e(f"adcs {d[2]}, {T[2]}, xzr")
    e(f"adcs {d[3]}, {T[3]}, xzr")
    e(f"adcs {hi}, {T[4]}, xzr")
    for j in range(4):
        e(f"csel {T[j]}, {d[j]}, {T[j]}, ne")
    lines.append("// output limbs: x8 x9 x10 x11 (canonical, in [0,p))")
    return lines


for kind in ("mul", "sqr"):
    lines = build(kind)
    open(f"fe_{kind}.s", "w").write("\n".join(lines) + "\n")
    n = sum(1 for l in lines if l.startswith("\t") and not l.startswith("\t."))
    print(f"fe_{kind}.s instructions={n}")
