# Generate AArch64 .s for inlined secp256k1 field mul/sqr, normal form.
# p = 2^256 - 2^32 - 977, c = 2^32 + 977, 2^256 = c (mod p). Comba
# 4x4 product, fold high limbs times c (two rounds), branch-priced
# fold-2/conditional subtraction.
#   mul: a=x0-x3, b=x4-x7, t=x8-x15, lo=x16, hi=x17, carry=x18, c=x19.
#   sqr: a=x0-x3 only (x4-x7 unread), t/lo/hi/carry/c as mul.
# Inputs never written; canonical output in t0-t3 = x8-x11. Domain:
# any 4-limb a,b < 2^256 (product < 2^512, one-condsub bound in
# kernel.md); walk-loop callers pass canonical [0,p) inputs.
# Charged M = 104 (product 75 + fold1 22 + fold2/condsub charged 7
# common; paths 7/10 limb-1-carry/13 ovf/12 handler-keep/16
# handler-select, worst 113, static 121). Dedicated squaring
# S = 92 charged / 101 worst, static 109 (product 63). Branch
# prediction is not priced.
#
# Mul product (75): pair (0,0) direct (2); 14 non-final pairs add
# their 128-bit partial at limb k (mul/umulh/adds/adcs/adc, 5),
# except pair (0,1) omits its adc (4): adcs x10,xzr,hi there has
# hi <= 2^64-2 plus carry-in <= 1, so carry-out is provably 0 and
# pair (1,0)'s adc first-touches t3 (xzr source). No later column
# admits this (t_{k+1} already holds adc increments). Final pair
# (3,3) omits the adc (4). First-touch limbs use xzr sources (no
# zeroing). Partial sum exact after every pair, <= a*b < 2^512;
# adc into t_{k+2} cannot wrap (first touched in column k, <=4
# increments there); final adcs into t7 cannot carry out.
#
# Squaring product (63): 4 diagonal pairs as mul; each of 6
# off-diagonal pairs computes mul/umulh once, adds the same partial
# twice (8 vs 10), same k=1 adc omission on the first (0,1) add.
# Partial sum is a sub-sum of the a^2 expansion with multiplicity,
# exact after every add, <= a^2 < 2^512; same adc no-wrap bound.
#
# Folds: after fold 1, low256 + carry*2^256, carry < 2^34; fold 2
# adds carry*c (< 2^67, hi < 8) into t0/t1: V = t + ovf*2^256
# < 2^256 + 2^67 < 2p. Carry out of limb 1 needs t1+hi+carry
# >= 2^64 (rate ~2^-61 heuristic), so common path branches b.cc to
# the condsub top-limb test, x10/x11 unchanged, ovf=0 (path 7).
# Handler propagates x10/x11 (10 if no ovf); ovf fallthrough adds
# c in place (V-p = t+c, 13). mul_cond_top: cmn x11,#1; b.ne done
# (t>=p needs t3=2^64-1; handler rate ~2^-64/op); handler d=t+c
# into x13-x16, b.cc keeps t (12), else 4 mov select (16, worst
# reachable: limb-1-carry + select needs final t1=2^64-1 with
# hi<8, impossible). x12 is dead scratch, never read. Labels
# renamed per inlined instance (6 mul + 1 sqr texts/step);
# mul_cond_done is the next instruction; no handler falls through
# into another instance's block.

A = [f"x{i}" for i in range(4)]
B = [f"x{i}" for i in range(4, 8)]
T = [f"x{i}" for i in range(8, 16)]
lo, hi, carry = "x16", "x17", "x18"
c = "x19"


def fold_tail(e, lines):
    cin = None
    for i in range(4, 8):  # fold 1: t[i-4] += t[i]*c, carry < 2^34
        e(f"mul {lo}, {T[i]}, {c}")
        e(f"umulh {hi}, {T[i]}, {c}")
        if cin is not None:
            e(f"adds {lo}, {lo}, {cin}")
            e(f"adcs {hi}, {hi}, xzr")
        e(f"adds {T[i-4]}, {T[i-4]}, {lo}")
        e(f"adc {carry}, {hi}, xzr")
        cin = carry
    # Fold 2 + condsub: branch on carry out of limb 1.
    e(f"mul {lo}, {carry}, {c}")
    e(f"umulh {hi}, {carry}, {c}")
    e(f"adds {T[0]}, {T[0]}, {lo}")
    e(f"adcs {T[1]}, {T[1]}, {hi}")
    e("b.cc mul_cond_top")
    e(f"adcs {T[2]}, {T[2]}, xzr")
    e(f"adcs {T[3]}, {T[3]}, xzr")
    e("b.cc mul_cond_top")
    e(f"adds {T[0]}, {T[0]}, {c}")  # ovf: V-p = t+c in place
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


def build_mul():
    lines = []
    def e(s): lines.append("\t" + s)
    lines.append("// secp256k1 field mul, normal form, inlined instance")
    lines.append("// a=x0-x3 b=x4-x7 c=x19 (hoisted const); out x8-x11")
    lines.append("\t.text")
    lines.append("\t.globl fe_mul_inlined")
    lines.append("fe_mul_inlined:")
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
            if k < 6 and (k, i) != (1, 0):  # k=1 adc provably 0
                e(f"adc {T[k+2]}, {T[k+2] if k+2 in init else 'xzr'}, xzr")
                init.add(k + 2)
    assert init == set(range(8))
    fold_tail(e, lines)
    lines.append("// output limbs: x8 x9 x10 x11 (canonical, in [0,p))")
    return lines


def build_sqr():
    lines = []
    def e(s): lines.append("\t" + s)
    lines.append("// secp256k1 field sqr, normal form, inlined instance")
    lines.append("// a=x0-x3 only (x4-x7 unread) c=x19; out x8-x11")
    lines.append("\t.text")
    lines.append("\t.globl fe_sqr_inlined")
    lines.append("fe_sqr_inlined:")
    pairs = [(0, 0, 1), (0, 1, 2), (0, 2, 2), (1, 1, 1), (0, 3, 2),
             (1, 2, 2), (1, 3, 2), (2, 2, 1), (2, 3, 2), (3, 3, 1)]
    e(f"mul {T[0]}, {A[0]}, {A[0]}")
    e(f"umulh {T[1]}, {A[0]}, {A[0]}")
    init = {0, 1}
    for i, j, m in pairs[1:]:
        k = i + j
        e(f"mul {lo}, {A[i]}, {A[j]}")
        e(f"umulh {hi}, {A[i]}, {A[j]}")
        for rep in range(m):
            e(f"adds {T[k]}, {T[k]}, {lo}")
            e(f"adcs {T[k+1]}, {T[k+1] if k+1 in init else 'xzr'}, {hi}")
            init.add(k + 1)
            if k < 6 and (k, rep) != (1, 0):  # k=1 adc omitted
                e(f"adc {T[k+2]}, {T[k+2] if k+2 in init else 'xzr'}, xzr")
                init.add(k + 2)
    assert init == set(range(8))
    fold_tail(e, lines)
    lines.append("// output limbs: x8 x9 x10 x11 (canonical, in [0,p))")
    return lines


for kind, lines, charged, worst, static in (
        ("mul", build_mul(), 104, 113, 121),
        ("sqr", build_sqr(), 92, 101, 109)):
    open(f"fe_{kind}.s", "w").write("\n".join(lines) + "\n")
    n = sum(1 for l in lines if l.startswith("\t") and not l.startswith("\t."))
    print(f"fe_{kind}.s static={n} charged={charged} worst={worst}")
    assert n == static
