# Generate AArch64 .s for inlined SOS/Comba P-256 Montgomery squaring, S=113.
# Same skeleton as
# gen_mont_asm.py; off-diagonal limb products are computed once
# (mul/umulh) and accumulated twice, so no retained pairs are needed
# (no retained off-diagonal pairs).
#
# Register contract (input/output as below):
#   a=x0-x3, consts p0=x17 p1=x18 p3=x19 (hoisted by caller);
#   output limbs x12 x8 x9 x10 (canonical, in [0,p)); input and consts
#   never written, x4-x7 untouched. Internal only: t0..t8 = x13 x14 x15
#   x16 x12 x8 x9 x10 x11, product scratch lo=x20 hi=x21. Distinct regs
#   touched: 18 (a4 + t9 + scratch2 + consts3). No stack, no spills.
#
# Product: column k accumulators (acc_lo, acc_hi, ovf) = (t_k, t_{k+1},
# t_{k+2}) as in the mul. Diagonal product: mul/umulh + one accumulate
# (adds/adcs/adc) = 5; off-diagonal: mul/umulh + two accumulates = 8;
# column 0 diagonal writes acc directly = 2. Column 1 acc_hi (t2) is
# the unmaterialised 0 from column 0, so its first accumulate uses
# `adcs t2, hi, xzr`. Fresh ovf per column via first `adc ovf, xzr, xzr`.
# Count: 2 + 3 diag x5 + 6 off-diag x8 = 65.
# Reduction 39 and condsel 9 identical to gen_mont_asm.py (sparse
# rows, deferred-overflow fold into next row's hi3, o rotating into
# dead t_i regs, final o in x16, d3 in x20). Total 65+39+9 = 113.
import os

lines = []
def e(s): lines.append("\t" + s)

A = [f"x{i}" for i in range(4)]
t = ["x13", "x14", "x15", "x16", "x12", "x8", "x9", "x10", "x11"]  # t0..t8
lo, hi = "x20", "x21"
p0, p1, p3 = "x17", "x18", "x19"

lines.append("// P-256 Montgomery squaring a^2*R^-1 mod p, R=2^256, SOS/Comba, inlined")
lines.append("// a=x0-x3 p0=x17 p1=x18 p3=x19 (hoisted consts); out x12 x8 x9 x10")
lines.append("\t.text")
lines.append("\t.globl mont_sqr_inlined")
lines.append("mont_sqr_inlined:")

# --- product phase: Comba columns, 65 instructions ---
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
            e(f"adc {ovf}, {'xzr' if first else ovf}, xzr")
            first = False

# --- reduction phase: sparse rows + deferred-overflow fold, 39 ---
o = None
for i in range(4):
    m = t[i]
    e(f"lsl {lo}, {m}, #32")        # tmp = (m<<32) low
    e(f"lsr {hi}, {m}, #32")        # hi32
    e(f"mul {t[8]}, {m}, {p3}")     # lo3, in dead t8 reg
    e(f"umulh {m}, {m}, {p3}")      # hi3, reuses m reg (m now dead)
    if o is not None:
        e(f"adds {m}, {m}, {o}")    # fold previous row carry into hi3
    e(f"adds {t[i+1]}, {t[i+1]}, {lo}")
    e(f"adcs {t[i+2]}, {t[i+2]}, {hi}")
    e(f"adcs {t[i+3]}, {t[i+3]}, {t[8]}")
    e(f"adcs {t[i+4]}, {t[i+4]}, {m}")
    e(f"adc {m}, xzr, xzr")         # o for next row / final t8 limb
    o = m

# --- condsel: d=T-p (low 4 limbs); select d iff o=1 or no borrow, 9 ---
d = [t[0], t[1], t[2], lo]           # dead t regs + scratch; o in t[3]
e(f"subs {d[0]}, {t[4]}, {p0}")
e(f"sbcs {d[1]}, {t[5]}, {p1}")
e(f"sbcs {d[2]}, {t[6]}, xzr")
e(f"sbcs {d[3]}, {t[7]}, {p3}")
# C=1 iff T_low>=p. ccmp only under cc (borrow): cmp o,#1 -> Z=1 iff o=1.
# Under cs (no borrow) flags:=nzcv #4 (Z=1). So eq <=> select d.
e(f"ccmp {o}, #1, #4, cc")
for j in range(4):
    e(f"csel {t[4+j]}, {d[j]}, {t[4+j]}, eq")
lines.append(f"// output limbs: {t[4]} {t[5]} {t[6]} {t[7]} (canonical, in [0,p))")

out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "mont_sqr.s")
open(out, "w").write("\n".join(lines) + "\n")
n = sum(1 for l in lines if l.startswith("\t") and not l.startswith("\t."))
print(f"instructions={n} output={t[4:8]}")
