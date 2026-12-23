# Generate AArch64 .s for inlined SOS/Comba P-256 Montgomery mul.
# Canonical inlined-text expected M_exp=111.5 (v33 charges lazy
# M_lazy=109.0 walk/batch, standalone canonical 120.5; product 76 + reduction 32 + condsel
# expected 3.5 banked); condsel executed 3 (o=0) / 5 (o=1, worst-common,
# M=113) / 8 or 13 (rare handler, M=121); static text 125 instructions. Product phase
# separated (SOS) and accumulated by columns (Comba); reduction rows
# sparse (sparse p limbs) plus a deferred-overflow fold.
# Input domain: canonical a,b in [0,p) for canonical output
# (callers supply exactly that); the wider 4-limb a,b < 2^256
# bound supports only dead-t8 deletion: t8 = floor(ab/2^512) = 0.
#
# Register contract: a=x0-x3, b=x4-x7, consts p1=x18 p3=x19 hoisted
# by caller (p0=2^64-1 is never materialised: adds #1 / subs #1 /
# mvn forms replace it, see proof); output x12 x8 x9 x10 canonical
# in [0,p) on that domain; inputs and consts never written. Internal t0..t7 =
# x13 x14 x15 x16 x12 x8 x9 x10, lo3 x11, scratch hi3=x20 hi32=x21.
# Distinct regs: 21 (a4+b4+t8+lo3+scratch2+consts2). No stack/spills.
#
# Product: column k accumulators (acc_lo, acc_hi, ovf) are rotating
# t regs (t_k, t_{k+1}, t_{k+2}); column 1 acc_hi is the
# unmaterialised 0 (adcs acc_hi, hi, xzr). The final column-6 ovf
# adc (t8) is deleted: ab <= (2^256-1)^2 < 2^512 so the carry out
# of t7 is exactly 0, and x11 is overwritten by row 0 mul lo3
# before any read. Count 2+14x5+4=76.
# Reduction row i, m=t_i: lsr hi32=m>>32; mul lo3=m*p3 (x11);
# umulh hi3=m*p3 (x20, must not overwrite m: the shifted adds below
# still reads m); rows 1-3 adc hi3,hi3,xzr folds the previous row
# carry, which is still in C: lsr/mul/umulh are non-S forms and do
# not update NZCV on AArch64, so C from the previous row's final
# adcs survives them (hi3<=2^64-2^32 so hi3+C cannot overflow;
# adc sets no flags, the shifted adds overwrites them). Rows 0-2
# materialise no o register; row 3 ends adc o into dead t3 for the
# condsel cbnz. adds t_{i+1},t_{i+1},m,lsl #32 (shifted-register
# form folds tmp=m<<32 into the add; adcs has no shifted form, so
# hi32 stays materialised); adcs x3. Rows 7+8+8+9=32. m is never
# written by its own row (dests t_{i+1..i+4} disjoint from t_i;
# row 3 final adc o writes dead t3).
# Condsel (branch-priced, expected banked, worst-common 5): cbnz o,1f;
# o=0: cmp t3,p3; b.lo 2f (t<p: 3); handler (t3>=p3, ~2^-32):
# adds/sbcs t-p into dead x13,x14,x15,x20, b.cc 2f (borrow, t<p:
# 8), else mov x4 + b 2f (t>=p: 13); 1: o=1 adds out0,t0,#1
# (t0-p0, p0=2^64-1: carry iff t0=2^64-1, flag-equivalent to
# subs t0,p0) + sbcs x3 in place, falls through to 2: (5).
# No fallthrough into the o=1 block (mov block ends b 2f).
# Local labels 1:/2: are renamed per inlined instance.
import os

lines = []
def e(s): lines.append("\t" + s)

A = [f"x{i}" for i in range(4)]
B = [f"x{i}" for i in range(4, 8)]
t = ["x13", "x14", "x15", "x16", "x12", "x8", "x9", "x10", "x11"]  # t0..t8
lo, hi = "x20", "x21"
p1, p3 = "x18", "x19"  # p0 never materialised

lines.append("// P-256 Montgomery mul a*b*R^-1 mod p, R=2^256, SOS/Comba, inlined")
lines.append("// a=x0-x3 b=x4-x7 p1=x18 p3=x19 (hoisted consts; p0 not materialised); out x12 x8 x9 x10")
lines.append("\t.text")
lines.append("\t.globl mont_mul_inlined")
lines.append("mont_mul_inlined:")

# --- product phase: Comba columns, 76 instructions (dead t8 adc deleted) ---
for k in range(7):
    acc_lo, acc_hi, ovf = t[k], t[k + 1], t[k + 2]
    first = True
    for i in range(4):
        j = k - i
        if not 0 <= j < 4:
            continue
        if k == 0:
            e(f"mul {acc_lo}, {A[i]}, {B[j]}")
            e(f"umulh {acc_hi}, {A[i]}, {B[j]}")
        else:
            e(f"mul {lo}, {A[i]}, {B[j]}")
            e(f"umulh {hi}, {A[i]}, {B[j]}")
            e(f"adds {acc_lo}, {acc_lo}, {lo}")
            if k == 1 and first:
                # acc_hi is the unmaterialised 0 from column 0: hi+0+carry
                e(f"adcs {acc_hi}, {hi}, xzr")
            else:
                e(f"adcs {acc_hi}, {acc_hi}, {hi}")
            if k < 6:  # k=6 ovf is t8: carry out of ab<2^512 is 0, dead
                e(f"adc {ovf}, {'xzr' if first else ovf}, xzr")
        first = False

# --- reduction phase: sparse rows + carry-flag deferral, 32 ---
o = None
for i in range(4):
    m = t[i]
    e(f"lsr {hi}, {m}, #32")        # hi32 (adcs has no shifted form)
    e(f"mul {t[8]}, {m}, {p3}")     # lo3, in dead t8 reg
    e(f"umulh {lo}, {m}, {p3}")     # hi3 in x20: must not overwrite m
    if o is not None:
        # C still holds previous row carry: lsr/mul/umulh (non-S) keep NZCV
        e(f"adc {lo}, {lo}, xzr")  # hi3 += C (hi3<=2^64-2^32, no overflow)
    e(f"adds {t[i+1]}, {t[i+1]}, {m}, lsl #32")  # tmp=m<<32 folded in
    e(f"adcs {t[i+2]}, {t[i+2]}, {hi}")
    e(f"adcs {t[i+3]}, {t[i+3]}, {t[8]}")
    e(f"adcs {t[i+4]}, {t[i+4]}, {lo}")
    if i == 3:
        e(f"adc {m}, xzr, xzr")     # final o materialised for condsel cbnz
    # rows 0-2: row carry stays in C across next row lsr/mul/umulh
    o = m

# --- condsel: branch-priced, expected banked, worst-common 5; paths 3/5/8/13 ---
# t limbs in t[4..7]=x12,x8,x9,x10, o in t[3]=x16, handler e in dead regs.
e(f"cbnz {o}, 1f")                    # o=1: sub block last, falls into done
e(f"cmp {t[7]}, {p3}")
e("b.lo 2f")                          # o=0,t3<p3 => t<p, already in place (3)
d = [t[0], t[1], t[2], lo]            # handler e regs (dead)
e(f"adds {d[0]}, {t[4]}, #1")
e(f"sbcs {d[1]}, {t[5]}, {p1}")
e(f"sbcs {d[2]}, {t[6]}, xzr")
e(f"sbcs {d[3]}, {t[7]}, {p3}")
e("b.cc 2f")                          # borrow => t<p (handler 8)
for j in range(4):
    e(f"mov {t[4+j]}, {d[j]}")        # t>=p (handler 13 with b 2f)
e("b 2f")                             # no fallthrough into sub block
lines.append("1:")
e(f"adds {t[4]}, {t[4]}, #1")       # t0-p0 (p0=2^64-1), in place; o=1 path 5
e(f"sbcs {t[5]}, {t[5]}, {p1}")
e(f"sbcs {t[6]}, {t[6]}, xzr")
e(f"sbcs {t[7]}, {t[7]}, {p3}")
lines.append("2:")
lines.append(f"// output limbs: {t[4]} {t[5]} {t[6]} {t[7]} (canonical, in [0,p))")

out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "mont_mul.s")
open(out, "w").write("\n".join(lines) + "\n")
n = sum(1 for l in lines if l.startswith("\t") and not l.startswith("\t."))
print(f"static_instructions={n} worst_common={n-12} output={t[4:8]}")
