# Generate AArch64 .s for inlined SOS/Comba P-256 Montgomery mul, M=125.
# Product phase separated (SOS) and accumulated by columns (Comba);
# reduction rows sparse (sparse p limbs) plus a
# deferred-overflow fold (+1/row, rows 1-3).
#
# Register contract (inputs/outputs as below):
#   a=x0-x3, b=x4-x7, consts p0=x17 p1=x18 p3=x19 (hoisted by caller);
#   output limbs x12 x8 x9 x10 (canonical, in [0,p)); inputs and consts
#   never written. Internal only: t0..t8 = x13 x14 x15 x16 x12 x8 x9 x10
#   x11, product scratch lo=x20 hi=x21. Distinct regs touched: 22
#   (a4 + b4 + t9 + scratch2 + consts3). No stack, no spills.
#
# Product: column k accumulators (acc_lo, acc_hi, ovf) are the rotating
# t regs (t_k, t_{k+1}, t_{k+2}); end of column k leaves t_k final,
# acc_hi becomes next acc_lo, ovf becomes next acc_hi, fresh ovf is
# t_{k+2} initialised by the first product's `adc ovf, xzr, xzr`.
# Column 1 acc_hi (t2) is conceptually 0 (column 0 had no ovf), so its
# first product uses `adcs t2, hi, xzr` (= hi + 0 + carry) instead of
# materialising a zero. Count: col0 2 + 15 products x5 = 77.
# Reduction: row i, m=t_i; addends tmp=m<<32 low, hi32=m>>32, lo3/hi3 =
# m*p3 held in x20/x21/x11(t8, dead)/t_i itself (m dead once addends are
# formed), so scratch stays 2. Carry out of row i is captured in o
# (adc into dead t_i reg) and folded into row i+1's hi3 addend
# (`adds hi3, hi3, o`; hi3 <= 2^64-2^32, no overflow) because a bare
# adc into limb i+5 can itself overflow. Rows: 9 + 3x10 = 39.
# Condsel: 9 (d3 in x20; final o in x16). Total 77+39+9 = 125.
import os

lines = []
def e(s): lines.append("\t" + s)

A = [f"x{i}" for i in range(4)]
B = [f"x{i}" for i in range(4, 8)]
t = ["x13", "x14", "x15", "x16", "x12", "x8", "x9", "x10", "x11"]  # t0..t8
lo, hi = "x20", "x21"
p0, p1, p3 = "x17", "x18", "x19"

lines.append("// P-256 Montgomery mul a*b*R^-1 mod p, R=2^256, SOS/Comba, inlined")
lines.append("// a=x0-x3 b=x4-x7 p0=x17 p1=x18 p3=x19 (hoisted consts); out x12 x8 x9 x10")
lines.append("\t.text")
lines.append("\t.globl mont_mul_inlined")
lines.append("mont_mul_inlined:")

# --- product phase: Comba columns, 77 instructions ---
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

out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "mont_mul.s")
open(out, "w").write("\n".join(lines) + "\n")
n = sum(1 for l in lines if l.startswith("\t") and not l.startswith("\t."))
print(f"instructions={n} output={t[4:8]}")
