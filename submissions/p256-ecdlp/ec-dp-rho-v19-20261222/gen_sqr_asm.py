# Generate AArch64 .s for inlined sparse-CIOS P-256 Montgomery squaring.
# Same CIOS skeleton as gen_mont_asm.py (M=134), exploiting a_i*a_j symmetry:
# the 6 off-diagonal limb products are computed once (first use, j>i in
# row i), retained lo/hi in dedicated regs, and reused without mul/umulh
# in row j. Saving 6*2=12 instructions => S=122.
# Registers: a=x0-x3, t=x8-x12 rotating, scratch lo=x13 hi=x14 carry=x15
# extra=x16, consts p0=x17 p1=x18 p3=x19 (hoisted), retained product
# pairs from x20-x27 (peak 4 live pairs = 8 regs, after row 1; freed
# pairs are recycled). Distinct regs touched: 4+5+4+3+8=24. No stack.
# First use preserves retained lo/hi by accumulating through scratch
# copies; reuse is the last use, so it may clobber via the same sequence.
lines=[]
def e(s): lines.append("\t"+s)
A=[f"x{i}" for i in range(4)]
t=[f"x{i}" for i in range(8,13)]
lo,hi,carry,extra="x13","x14","x15","x16"
p0,p1,p3="x17","x18","x19"
# retained pair allocation (recycled after consumption)
ret={(0,1):("x20","x21"),(0,2):("x22","x23"),(0,3):("x24","x25"),
     (1,2):("x20","x21"),(1,3):("x26","x27"),(2,3):("x20","x21")}
lines.append("// P-256 Montgomery squaring a^2*R^-1 mod p, R=2^256, sparse CIOS, inlined")
lines.append("// a=x0-x3 p0=x17 p1=x18 p3=x19 (hoisted consts); out in t regs below")
lines.append("\t.text")
lines.append("\t.globl mont_sqr_inlined")
lines.append("mont_sqr_inlined:")
for i in range(4):
    if i==0:
        e(f"mul {t[0]}, {A[0]}, {A[0]}"); e(f"umulh {t[1]}, {A[0]}, {A[0]}")
        for j in range(1,4):
            rlo,rhi=ret[(0,j)]
            e(f"mul {rlo}, {A[j]}, {A[0]}"); e(f"umulh {rhi}, {A[j]}, {A[0]}")
            e(f"adds {t[j]}, {t[j]}, {rlo}"); e(f"adc {t[j+1]}, {rhi}, xzr")
    else:
        cin="xzr"
        for j in range(4):
            if j<i:      # reuse retained product a_j*a_i: no mul/umulh
                rlo,rhi=ret[(j,i)]
                e(f"adds {lo}, {rlo}, {cin}"); e(f"adcs {hi}, {rhi}, xzr")
            elif j==i:   # diagonal
                e(f"mul {lo}, {A[j]}, {A[i]}"); e(f"umulh {hi}, {A[j]}, {A[i]}")
                e(f"adds {lo}, {lo}, {cin}"); e(f"adcs {hi}, {hi}, xzr")
            else:        # first use j>i: compute into retained pair, preserve it
                rlo,rhi=ret[(i,j)]
                e(f"mul {rlo}, {A[j]}, {A[i]}"); e(f"umulh {rhi}, {A[j]}, {A[i]}")
                e(f"adds {lo}, {rlo}, {cin}"); e(f"adcs {hi}, {rhi}, xzr")
            e(f"adds {t[j]}, {t[j]}, {lo}"); e(f"adc {carry}, {hi}, xzr")
            cin=carry
        e(f"adds {t[4]}, {t[4]}, {carry}")  # no overflow: same bound as mul
    # reduction row, identical to mont_mul.s
    m=t[0]
    e(f"lsl {lo}, {m}, #32")
    e(f"lsr {hi}, {m}, #32")
    e(f"mul {carry}, {m}, {p3}")
    e(f"umulh {extra}, {m}, {p3}")
    e(f"adds {t[1]}, {t[1]}, {lo}")
    e(f"adcs {t[2]}, {t[2]}, {hi}")
    e(f"adcs {t[3]}, {t[3]}, {carry}")
    e(f"adcs {t[4]}, {t[4]}, {extra}")
    e(f"adc {t[0]}, xzr, xzr")
    t=[t[1],t[2],t[3],t[4],t[0]]
d=[lo,hi,carry,extra]
e(f"subs {d[0]}, {t[0]}, {p0}")
e(f"sbcs {d[1]}, {t[1]}, {p1}")
e(f"sbcs {d[2]}, {t[2]}, xzr")
e(f"sbcs {d[3]}, {t[3]}, {p3}")
e(f"ccmp {t[4]}, #1, #4, cc")
for j in range(4):
    e(f"csel {t[j]}, {d[j]}, {t[j]}, eq")
lines.append(f"// output limbs: {t[0]} {t[1]} {t[2]} {t[3]} (canonical, in [0,p))")
open("mont_sqr.s","w").write("\n".join(lines)+"\n")
n=sum(1 for l in lines if l.startswith("\t") and not l.startswith("\t."))
print(f"instructions={n} output={t[:4]}")
