# Generate AArch64 .s for inlined secp256k1 field mul, normal form.
# p = 2^256 - 2^32 - 977, c = 2^32 + 977 = 0x1000003d1, 2^256 = c (mod p).
# Comba (column) 4x4 product, fold high limbs times c (two rounds),
# branch-priced conditional subtraction. Register allocation (inlined):
#   a=x0-x3, b=x4-x7, t=x8-x15, lo=x16, hi=x17, carry=x18,
#   hoisted const c=x19 only (condsub uses t-p = t+c-2^256).
# Inputs a/b never written. Output canonical limbs in t0-t3 = x8-x11.
# Squaring is the same text with b renamed onto a (S = M, priced as such).
# Charged M = 108 expected (product 76 + fold1 22 + fold2 7 + condsub
# charged 3, the common path); condsub paths 3/6/8/12, worst executed
# M = 117, static text 122. Branch prediction is not priced.
#
# Comba product (76): pair (0,0) writes t0/t1 directly (2); each of the
# 14 remaining non-final pairs (i,j), k=i+j<=5, adds its 128-bit partial
# product at limb k: mul/umulh/adds t_k/adcs t_{k+1}/adc t_{k+2} (5);
# final pair (3,3) omits the adc (4). First-touch limbs are written
# with an xzr source operand (no zeroing instruction): t2/t3 at k=1,
# t_{k+2} at each later column. The represented partial sum
# sum(t_i 2^(64i)) is exact after every pair and <= a*b < 2^512.
# The adc into t_{k+2} cannot wrap: t_{k+2} is first touched in
# column k and only receives adc carry increments (<=4) during that
# column, so it stays <=4 there; the final adcs into t7 cannot carry
# out, since the completed sum is a*b < 2^512.
#
# Folds: after fold 1 the value is low256 + carry*2^256 with
# carry < 2^34; fold 2 gives V = t + ovf*2^256 = low256 + carry*c
# < 2^256 + 2^67 < 2p, and V = a*b (mod p). Select V-p iff ovf=1 or
# t >= p. ovf=1 (rate ~2^-194 heuristic): V-p = t+c in place
# (path 6). ovf=0: t >= p needs t3 = 2^64-1 (p1=p2=p3=2^64-1), tested
# by cmn x11,#1 (common path 3; handler rate ~2^-64/op heuristic);
# handler forms d=t+c, carry out iff t >= p (path 8 keep, 12 select).
# Local labels are renamed per inlined instance; mul_cond_done is the
# next instruction after the instance, and the handler block cannot
# fall through into the ovf block (layout below).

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
    # Comba product: columns k=0..6, pairs (i,j) with i+j=k.
    e(f"mul {T[0]}, {A[0]}, {B[0]}")
    e(f"umulh {T[1]}, {A[0]}, {B[0]}")
    init = {0, 1}
    for k in range(1, 7):
        for i in range(max(0, k - 3), min(3, k) + 1):
            j = k - i
            e(f"mul {lo}, {A[i]}, {B[j]}")
            e(f"umulh {hi}, {A[i]}, {B[j]}")
            e(f"adds {T[k]}, {T[k]}, {lo}")
            e(f"adcs {T[k+1]}, {T[k+1] if k+1 in init else 'xzr'}, {hi}")
            init.add(k + 1)
            if k < 6:
                e(f"adc {T[k+2]}, {T[k+2] if k+2 in init else 'xzr'}, xzr")
                init.add(k + 2)
    assert init == set(range(8))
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
    # Fold 2: t += carry * c; ovf (0/1) left in T[4] = x12.
    e(f"mul {lo}, {carry}, {c}")
    e(f"umulh {hi}, {carry}, {c}")
    e(f"adds {T[0]}, {T[0]}, {lo}")
    e(f"adcs {T[1]}, {T[1]}, {hi}")
    e(f"adcs {T[2]}, {T[2]}, xzr")
    e(f"adcs {T[3]}, {T[3]}, xzr")
    e(f"adc {T[4]}, xzr, xzr")
    # Branch-priced conditional subtraction (charged 3; paths
    # 3 common / 6 ovf / 8 handler-keep / 12 handler-select).
    e(f"cbz {T[4]}, mul_cond_top")
    e(f"adds {T[0]}, {T[0]}, {c}")
    e(f"adcs {T[1]}, {T[1]}, xzr")
    e(f"adcs {T[2]}, {T[2]}, xzr")
    e(f"adcs {T[3]}, {T[3]}, xzr")
    e("b mul_cond_done")
    lines.append("mul_cond_top:")
    e(f"cmn {T[3]}, #1")
    e("b.ne mul_cond_done")
    d = [T[5], T[6], T[7], lo]
    e(f"adds {d[0]}, {T[0]}, {c}")
    e(f"adcs {d[1]}, {T[1]}, xzr")
    e(f"adcs {d[2]}, {T[2]}, xzr")
    e(f"adcs {d[3]}, {T[3]}, xzr")
    e("b.cc mul_cond_done")
    for j in range(4):
        e(f"mov {T[j]}, {d[j]}")
    lines.append("mul_cond_done:")
    lines.append("// output limbs: x8 x9 x10 x11 (canonical, in [0,p))")
    return lines


for kind in ("mul", "sqr"):
    lines = build(kind)
    open(f"fe_{kind}.s", "w").write("\n".join(lines) + "\n")
    n = sum(1 for l in lines if l.startswith("\t") and not l.startswith("\t."))
    print(f"fe_{kind}.s static={n} charged=108 worst=117")
    assert n == 122
