# Generate AArch64 .s for inlined sparse-CIOS P-256 Montgomery mul, M=134.
# Register allocation (inlined form): a=x0-x3, b=x4-x7, t=x8-x12 (rotating),
# scratch lo=x13 hi=x14 carry=x15 extra=x16, consts p0=x17 p1=x18 p3=x19
# (hoisted by caller/walk). Output limbs left in rotated t regs (consumer
# accepts any regs; standalone stp can store them directly).
# Distinct regs touched: 20. No stack, no spills inside the mul itself.
lines=[]
def e(s): lines.append("\t"+s)
A=[f"x{i}" for i in range(4)]; B=[f"x{i}" for i in range(4,8)]
t=[f"x{i}" for i in range(8,13)]
lo,hi,carry,extra="x13","x14","x15","x16"
p0,p1,p3="x17","x18","x19"
lines.append("// P-256 Montgomery mul a*b*R^-1 mod p, R=2^256, sparse CIOS, inlined")
lines.append("// a=x0-x3 b=x4-x7 p0=x17 p1=x18 p3=x19 (hoisted consts); out in t regs below")
lines.append("\t.text")
lines.append("\t.globl mont_mul_inlined")
lines.append("mont_mul_inlined:")
for i in range(4):
    if i==0:
        e(f"mul {t[0]}, {A[0]}, {B[0]}"); e(f"umulh {t[1]}, {A[0]}, {B[0]}")
        for j in range(1,4):
            e(f"mul {lo}, {A[j]}, {B[0]}"); e(f"umulh {hi}, {A[j]}, {B[0]}")
            e(f"adds {t[j]}, {t[j]}, {lo}"); e(f"adc {t[j+1]}, {hi}, xzr")
    else:
        cin="xzr"
        for j in range(4):
            e(f"mul {lo}, {A[j]}, {B[i]}"); e(f"umulh {hi}, {A[j]}, {B[i]}")
            e(f"adds {lo}, {lo}, {cin}"); e(f"adcs {hi}, {hi}, xzr")
            e(f"adds {t[j]}, {t[j]}, {lo}"); e(f"adc {carry}, {hi}, xzr")
            cin=carry
        e(f"adds {t[4]}, {t[4]}, {carry}")  # no overflow: see REPORT bound
    # reduction row: m=t[0]; add m*p >> 64 (p limbs p0,p1,0,p3; m*p0 = m<<64-m
    # handled as: limb1 += m<<32 low part... see verify: tmp=(m<<32)&mask -> t1,
    # hi32=m>>32 -> t2, m*p3 -> t3,t4). Wait: m*p = m*(2^256-2^224+2^192+2^96-1);
    # (m*p)>>64 low limbs: -m>>64=0 ... derivation in REPORT/verify script:
    # t1 += (m<<32)&mask, t2 += m>>32, t3 += lo(m*p3), t4 += hi(m*p3).
    m=t[0]
    e(f"lsl {lo}, {m}, #32")      # tmp
    e(f"lsr {hi}, {m}, #32")      # hi32
    e(f"mul {carry}, {m}, {p3}")  # lo3
    e(f"umulh {extra}, {m}, {p3}")# hi3
    e(f"adds {t[1]}, {t[1]}, {lo}")
    e(f"adcs {t[2]}, {t[2]}, {hi}")
    e(f"adcs {t[3]}, {t[3]}, {carry}")
    e(f"adcs {t[4]}, {t[4]}, {extra}")
    e(f"adc {t[0]}, xzr, xzr")    # o2, reuses old m reg; becomes new t4
    t=[t[1],t[2],t[3],t[4],t[0]]
# condsub: d=T-p (low 4 limbs); select d iff t4=1 or no borrow.
d=[lo,hi,carry,extra]
e(f"subs {d[0]}, {t[0]}, {p0}")
e(f"sbcs {d[1]}, {t[1]}, {p1}")
e(f"sbcs {d[2]}, {t[2]}, xzr")
e(f"sbcs {d[3]}, {t[3]}, {p3}")
# C=1 iff T_low>=p. ccmp only under cc (borrow): cmp t4,#1 -> Z=1 iff t4=1.
# Under cs (no borrow) flags:=nzcv #4 (Z=1). So eq <=> select d.
e(f"ccmp {t[4]}, #1, #4, cc")
for j in range(4):
    e(f"csel {t[j]}, {d[j]}, {t[j]}, eq")
lines.append(f"// output limbs: {t[0]} {t[1]} {t[2]} {t[3]} (canonical, in [0,p))")
open("mont_mul.s","w").write("\n".join(lines)+"\n")
n=sum(1 for l in lines if l.startswith("\t") and not l.startswith("\t."))
print(f"instructions={n} output={t[:4]}")
