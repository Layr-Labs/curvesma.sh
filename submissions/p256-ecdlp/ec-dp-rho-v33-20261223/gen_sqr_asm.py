# Generate AArch64 .s for inlined SOS/Comba P-256 Montgomery squaring.
# Canonical inlined-text expected S_exp=99.667 (v33 charges lazy
# S_lazy=97.333 walk/batch, standalone canonical 108.67; product 64 + reduction 32 + condsel
# expected 11/3 banked); condsel executed 3/5 (worst-common S=101)/8/13
# (handler S=109) as in gen_mont_asm.py;
# static text 113 instructions. Off-diagonal products computed
# once (mul/umulh) and accumulated twice; no retained pairs.
# Input domain: canonical a in [0,p) for canonical output
# (callers supply exactly that); the wider 4-limb a < 2^256
# bound supports only dead-t8 deletion: t8 = floor(a^2/2^512) = 0.
#
# Register contract: a=x0-x3, consts p1=x18 p3=x19 hoisted (p0
# never materialised); output x12 x8 x9 x10 canonical on that domain; input and
# consts never written, x4-x7 untouched. Internal t0..t7 =
# x13 x14 x15 x16 x12 x8 x9 x10, lo3 x11, scratch hi3=x20 hi32=x21.
# Distinct regs: 17 (a4+t8+lo3+scratch2+consts2). No stack/spills.
#
# Product: 2 + 3 diag x5 + 6 off-diag x8 - 1 dead t8 adc = 64
# (column 1 acc_hi unmaterialised 0 as in the mul; a^2<2^512 so
# the t7 carry-out is 0 and x11 is overwritten by row 0 mul lo3
# before any read). Reduction 32 and branch-priced condsel
# (expected banked, worst-common 5) identical to gen_mont_asm.py: carry flag deferred
# across lsr/mul/umulh (non-S, NZCV preserved) into adc hi3,
# shifted-adds row addend, hi3 in x20, m preserved through its
# row, cbnz/cmp/handler layout with sub block last, local labels
# renamed per instance.
import os

lines = []
def e(s): lines.append("\t" + s)

A = [f"x{i}" for i in range(4)]
t = ["x13", "x14", "x15", "x16", "x12", "x8", "x9", "x10", "x11"]  # t0..t8
lo, hi = "x20", "x21"
p1, p3 = "x18", "x19"  # p0 never materialised

lines.append("// P-256 Montgomery squaring a^2*R^-1 mod p, R=2^256, SOS/Comba, inlined")
lines.append("// a=x0-x3 p1=x18 p3=x19 (hoisted consts; p0 not materialised); out x12 x8 x9 x10")
lines.append("\t.text")
lines.append("\t.globl mont_sqr_inlined")
lines.append("mont_sqr_inlined:")

# --- product phase: Comba columns, 64 instructions (dead t8 adc deleted) ---
for k in range(7):
    acc_lo, acc_hi, ovf = t[k], t[k + 1], t[k + 2]
    first = True  # first accumulate in this column initialises ovf
    for i in range(4):
        j = k - i
        if not 0 <= j < 4 or i > j:
            continue
        if k == 0:
            e(f"mul {acc_lo}, {A[i]}, {A[j]}")
            e(f"umulh {acc_hi}, {A[i]}, {A[j]}")
            first = False
            continue
        e(f"mul {lo}, {A[i]}, {A[j]}")
        e(f"umulh {hi}, {A[i]}, {A[j]}")
        for _ in range(1 if i == j else 2):
            e(f"adds {acc_lo}, {acc_lo}, {lo}")
            if k == 1 and first:
                # acc_hi is the unmaterialised 0 from column 0: hi+0+carry
                e(f"adcs {acc_hi}, {hi}, xzr")
            else:
                e(f"adcs {acc_hi}, {acc_hi}, {hi}")
            if k < 6:  # k=6 ovf is t8: carry out of a^2<2^512 is 0, dead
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

out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "mont_sqr.s")
open(out, "w").write("\n".join(lines) + "\n")
n = sum(1 for l in lines if l.startswith("\t") and not l.startswith("\t."))
print(f"static_instructions={n} worst_common={n-12} output={t[4:8]}")
