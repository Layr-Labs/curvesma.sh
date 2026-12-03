#!/usr/bin/env python3
"""
Strict scalar ARMv8.0-A (-mgeneral-regs-only) emitter, instruction-by-instruction
NZCV emulator, GAS renderer, and BLS12-381 Fp12/Eisenstein primitives for all
seven verified kernels in kernels.py (< 4 TB RAM, v7):
  1. root_key_kernel       (2,377 Ir fast / 2,673 Ir slow_min)
  2. lazy_step_kernel      (3,330 Ir fast / 3,626 Ir slow_min)
  3. flush_toom6_kernel    (16,144 Ir constant-time, 33-mul Toom-6)
  4. cyclotomic_sqr_kernel (7,656 Ir constant-time, 18-mul Granger-Scott)
  5. hex_step_glue_kernel  (<= 583 Ir hot worst-case charged 590 Ir; <= 1,058 Ir deterministic all-20-FP worst-case charged 1,100 Ir; disjoint DP/K_ord, in-kernel rollback, in-kernel pre-overwrite 381-bit ring16_full/tier_full verification, global ShellByteOff[L] out_byte_off)
  6. exp_update_kernel     (<= 970 Ir worst-case, charged 1,060 Ir)
  7. fp12_conj_kernel      (194 Ir constant-time, pi^6 conjugation at flip=1 flush)
"""

# Exact BLS12-381 parameters (verified against target-profile.json)
U_BLS = -0xd201000000010000
P = 0x1a0111ea397fe69a4b1ba7b6434bacd764774b84f38512bf6730d2a0f6b0f6241eabfffeb153ffffb9feffffffffaaab
R_ORD = 0x73eda753299d7d483339d80809a1d80553bda402fffe5bfeffffffff00000001
P_INV = (-pow(P, -1, 1 << 64)) & ((1 << 64) - 1)  # 0x89f3fffcfffcfffd
R_MONT = (1 << 384) % P
MASK64 = (1 << 64) - 1

# Exact 1-limb / 3-limb Hilbert-90 + (u_BLS + 1) / C3 key constants
X1 = -(U_BLS + 1)  # 0xd20100000000ffff (64-bit)
C3 = -U_BLS**3 + U_BLS**2 + U_BLS  # 192-bit
A0_H90 = 0x4d7e5826ee540414482401c6e21bea1bd0e39c337c08c327  # 191-bit
A1_H90 = 0x762d7bf6d43a9ec5fabd5fed89bde724c71825d73806e340  # 191-bit

def to_limbs(val, n=6):
    return [(val >> (64 * i)) & MASK64 for i in range(n)]

def from_limbs(limbs):
    v = 0
    for i, w in enumerate(limbs):
        v |= (w & MASK64) << (64 * i)
    return v

P_LIMBS = to_limbs(P, 6)

# ---------------------------------------------------------------------------
# Exact BLS12-381 Fp2 / Fp12 Tower Arithmetic: Fp2=Fp[u]/(u^2+1), Fp12=Fp2[w]/(w^6-(1+u))
# ---------------------------------------------------------------------------
def fp2_add(a, b): return ((a[0] + b[0]) % P, (a[1] + b[1]) % P)
def fp2_sub(a, b): return ((a[0] - b[0]) % P, (a[1] - b[1]) % P)
def fp2_neg(a): return ((-a[0]) % P, (-a[1]) % P)
def fp2_conj(a): return (a[0] % P, (-a[1]) % P)

def fp2_mul(a, b):
    return ((a[0]*b[0] - a[1]*b[1]) % P, (a[0]*b[1] + a[1]*b[0]) % P)

def fp2_mul_xi(a):
    return ((a[0] - a[1]) % P, (a[0] + a[1]) % P)

def fp2_inv(a):
    inv_n = pow((a[0]*a[0] + a[1]*a[1]) % P, P - 2, P)
    return ((a[0]*inv_n) % P, ((-a[1])*inv_n) % P)

def fp2_pow(a, e):
    res = (1, 0); cur = a
    while e:
        if e & 1: res = fp2_mul(res, cur)
        cur = fp2_mul(cur, cur); e >>= 1
    return res

def fp12_one():
    return [(1, 0)] + [(0, 0)] * 5

def fp12_conj(a):
    return [a[0], fp2_neg(a[1]), a[2], fp2_neg(a[3]), a[4], fp2_neg(a[5])]

def fp12_mul(a, b):
    c = [(0, 0)] * 11
    for i in range(6):
        ai = a[i]
        if ai == (0, 0): continue
        for j in range(6):
            bj = b[j]
            if bj == (0, 0): continue
            c[i + j] = fp2_add(c[i + j], fp2_mul(ai, bj))
    return [fp2_add(c[i], fp2_mul_xi(c[i + 6])) for i in range(5)] + [c[5]]

def fp12_pow(a, e):
    res = fp12_one(); cur = a
    while e:
        if e & 1: res = fp12_mul(res, cur)
        cur = fp12_mul(cur, cur); e >>= 1
    return res

GAMMA = [fp2_pow((1, 1), k * (P - 1) // 6) for k in range(6)]
Z6 = (GAMMA[1][0]**2 + GAMMA[1][1]**2) % P
INV4 = pow(4, P - 2, P)
LAM_H90 = ((A0_H90 * INV4) % P, (A1_H90 * INV4) % P)
THETA_H90 = fp2_add((1, 0), fp2_mul(LAM_H90, fp2_inv(GAMMA[1])))
TOOM6_PTS = [(0, 0), (1, 0), (-1, 0), (0, 1), (0, -1), (1, 1), (-1, -1), (1, -1), (-1, 1), (2, 0), None]

def fp12_frob(a):
    return [fp2_mul(GAMMA[k], fp2_conj(a[k])) for k in range(6)]

def ref_min_key(elem):
    s_ex = (4 * (U_BLS + 1)) % P
    cur = elem; ks = []
    for _ in range(12):
        zc = fp2_mul(THETA_H90, cur[1])
        ks.append((s_ex * zc[0]) % P)
        cur = fp12_frob(cur)
    mk = min(ks)
    return mk, ks.index(mk)

# ---------------------------------------------------------------------------
# Strict Scalar ARMv8.0-A Emitter + Exact NZCV Emulator
# ---------------------------------------------------------------------------
LEGAL_REGS = {f"x{i}" for i in range(31)} | {"xzr", "sp"}
CALLEE_SAVED = [f"x{i}" for i in range(19, 30)]

class AsmBuilder:
    def __init__(self, name):
        self.name = name
        self.ops = []
        self.labels = {}

    def label(self, lbl):
        assert lbl not in self.labels, f"Duplicate label {lbl}"
        self.labels[lbl] = len(self.ops)

    def emit(self, op, *args):
        self.ops.append((op, args))

    def count(self):
        return len(self.ops)

    def to_gas(self):
        idx_to_lbls = {}
        for lbl, idx in self.labels.items():
            idx_to_lbls.setdefault(idx, []).append(lbl)
        lines = [f".globl _{self.name}", ".p2align 2", f"_{self.name}:"]
        for i, (op, args) in enumerate(self.ops):
            for lbl in idx_to_lbls.get(i, []):
                lines.append(f"{lbl}:")
            if op in ("LDR", "STR"):
                rt, base, off = args
                lines.append(f"  {op.lower()} {rt}, [{base}, #{off}]")
            elif op in ("LDP", "STP"):
                r1, r2, base, off = args
                lines.append(f"  {op.lower()} {r1}, {r2}, [{base}, #{off}]")
            elif op in ("MOVZ", "MOVK"):
                rd, imm, shift = args
                lines.append(f"  {op.lower()} {rd}, #{imm}, lsl #{shift}")
            elif op in ("ADD_I", "SUB_I", "ADDS_I", "SUBS_I"):
                mn = op.split("_")[0].lower()
                rd, rn, imm = args
                lines.append(f"  {mn} {rd}, {rn}, #{imm}")
            elif op in ("LSL_I", "LSR_I"):
                mn = op.split("_")[0].lower()
                rd, rn, sh = args
                lines.append(f"  {mn} {rd}, {rn}, #{sh}")
            elif op == "EXTR":
                rd, rn, rm, lsb = args
                lines.append(f"  extr {rd}, {rn}, {rm}, #{lsb}")
            elif op == "CMP_I":
                rn, imm = args
                lines.append(f"  cmp {rn}, #{imm}")
            elif op == "CSEL":
                rd, rn, rm, cond = args
                lines.append(f"  csel {rd}, {rn}, {rm}, {cond.lower()}")
            elif op in ("B", "B.EQ", "B.NE", "B.LO", "B.HS", "B.HI", "B.LS"):
                lines.append(f"  {op.lower()} {args[0]}")
            elif op in ("CBZ", "CBNZ"):
                lines.append(f"  {op.lower()} {args[0]}, {args[1]}")
            elif op == "RET":
                lines.append("  ret")
            else:
                lines.append(f"  {op.lower()} " + ", ".join(str(a) for a in args))
        for lbl in idx_to_lbls.get(len(self.ops), []):
            lines.append(f"{lbl}:")
        return "\n".join(lines) + "\n"

def emulate(prog, init_regs, mem, max_steps=100000):
    regs = {f"x{i}": 0 for i in range(31)}
    regs["sp"] = init_regs.get("sp", 0x10000000)
    for k, v in init_regs.items():
        assert k in LEGAL_REGS and k != "xzr"
        regs[k] = v & MASK64
    saved_callee = {r: regs[r] for r in CALLEE_SAVED}
    init_sp = regs["sp"]

    N = Z = C = V = 0
    pc = 0; steps = 0
    ops = prog.ops; labels = prog.labels

    def rd(r): return 0 if r == "xzr" else regs[r]
    def wr(r, val):
        if r != "xzr": regs[r] = val & MASK64

    def flags_add(a, b, cin):
        nonlocal N, Z, C, V
        res = a + b + cin
        out = res & MASK64
        C = 1 if res > MASK64 else 0
        Z = 1 if out == 0 else 0
        N = (out >> 63) & 1
        sa, sb, sr = (a >> 63) & 1, (b >> 63) & 1, N
        V = 1 if (sa == sb and sr != sa) else 0
        return out

    def flags_sub(a, b, cin):
        return flags_add(a, (~b) & MASK64, cin)

    def cond_ok(c):
        if c == "EQ": return Z == 1
        if c == "NE": return Z == 0
        if c in ("HS", "CS"): return C == 1
        if c in ("LO", "CC"): return C == 0
        if c == "HI": return C == 1 and Z == 0
        if c == "LS": return C == 0 or Z == 1
        raise ValueError(c)

    while pc < len(ops):
        assert steps < max_steps, f"Exceeded max_steps in {prog.name}"
        op, args = ops[pc]; steps += 1; pc += 1
        if op == "ADD": wr(args[0], rd(args[1]) + rd(args[2]))
        elif op == "ADD_I":
            assert 0 <= args[2] < 4096
            wr(args[0], rd(args[1]) + args[2])
        elif op == "SUB": wr(args[0], rd(args[1]) - rd(args[2]))
        elif op == "SUB_I":
            assert 0 <= args[2] < 4096
            wr(args[0], rd(args[1]) - args[2])
        elif op == "ADDS": wr(args[0], flags_add(rd(args[1]), rd(args[2]), 0))
        elif op == "ADDS_I":
            assert 0 <= args[2] < 4096
            wr(args[0], flags_add(rd(args[1]), args[2], 0))
        elif op == "ADC": wr(args[0], rd(args[1]) + rd(args[2]) + C)
        elif op == "ADCS": wr(args[0], flags_add(rd(args[1]), rd(args[2]), C))
        elif op == "SUBS": wr(args[0], flags_sub(rd(args[1]), rd(args[2]), 1))
        elif op == "SUBS_I":
            assert 0 <= args[2] < 4096
            wr(args[0], flags_sub(rd(args[1]), args[2], 1))
        elif op == "SBC": wr(args[0], rd(args[1]) + ((~rd(args[2])) & MASK64) + C)
        elif op == "SBCS": wr(args[0], flags_sub(rd(args[1]), rd(args[2]), C))
        elif op == "CMP": flags_sub(rd(args[0]), rd(args[1]), 1)
        elif op == "CMP_I":
            assert 0 <= args[1] < 4096
            flags_sub(rd(args[0]), args[1], 1)
        elif op == "MUL": wr(args[0], rd(args[1]) * rd(args[2]))
        elif op == "UMULH": wr(args[0], (rd(args[1]) * rd(args[2])) >> 64)
        elif op == "AND": wr(args[0], rd(args[1]) & rd(args[2]))
        elif op == "ORR": wr(args[0], rd(args[1]) | rd(args[2]))
        elif op == "EOR": wr(args[0], rd(args[1]) ^ rd(args[2]))
        elif op == "LSL_I":
            assert 0 <= args[2] < 64
            wr(args[0], rd(args[1]) << args[2])
        elif op == "LSR_I":
            assert 0 <= args[2] < 64
            wr(args[0], rd(args[1]) >> args[2])
        elif op == "EXTR":
            assert 0 <= args[3] < 64
            wr(args[0], ((rd(args[1]) << 64) | rd(args[2])) >> args[3])
        elif op == "MOV": wr(args[0], rd(args[1]))
        elif op == "MOVZ":
            assert 0 <= args[1] < 65536 and args[2] in (0, 16, 32, 48)
            wr(args[0], args[1] << args[2])
        elif op == "MOVK":
            assert 0 <= args[1] < 65536 and args[2] in (0, 16, 32, 48)
            wr(args[0], (rd(args[0]) & ~(0xffff << args[2])) | (args[1] << args[2]))
        elif op == "CSEL": wr(args[0], rd(args[1]) if cond_ok(args[3]) else rd(args[2]))
        elif op == "LDR":
            rt, base, off = args
            assert 0 <= off <= 32760 and off % 8 == 0
            addr = rd(base) + off; assert addr % 8 == 0
            wr(rt, mem.get(addr, 0))
        elif op == "STR":
            rt, base, off = args
            assert 0 <= off <= 32760 and off % 8 == 0
            addr = rd(base) + off; assert addr % 8 == 0
            mem[addr] = rd(rt)
        elif op == "LDP":
            r1, r2, base, off = args
            assert -512 <= off <= 504 and off % 8 == 0 and r1 != r2
            addr = rd(base) + off; assert addr % 8 == 0
            wr(r1, mem.get(addr, 0)); wr(r2, mem.get(addr + 8, 0))
        elif op == "STP":
            r1, r2, base, off = args
            assert -512 <= off <= 504 and off % 8 == 0
            addr = rd(base) + off; assert addr % 8 == 0
            mem[addr] = rd(r1); mem[addr + 8] = rd(r2)
        elif op == "B": pc = labels[args[0]]
        elif op.startswith("B."):
            if cond_ok(op[2:]): pc = labels[args[0]]
        elif op == "CBZ":
            if rd(args[0]) == 0: pc = labels[args[1]]
        elif op == "CBNZ":
            if rd(args[0]) != 0: pc = labels[args[1]]
        elif op == "RET": break
        else: raise ValueError(f"Unknown op {op}")

    assert regs["sp"] == init_sp, f"sp clobbered in {prog.name}"
    for r in CALLEE_SAVED:
        assert regs[r] == saved_callee[r], f"callee-saved {r} clobbered in {prog.name}"
    return regs, steps

# ---------------------------------------------------------------------------
# Reusable 6-Limb & Montgomery Building Blocks
# ---------------------------------------------------------------------------
def emit_load6(b, dst, base, off):
    b.emit("LDP", dst[0], dst[1], base, off)
    b.emit("LDP", dst[2], dst[3], base, off + 16)
    b.emit("LDP", dst[4], dst[5], base, off + 32)

def emit_store6(b, src, base, off):
    b.emit("STP", src[0], src[1], base, off)
    b.emit("STP", src[2], src[3], base, off + 16)
    b.emit("STP", src[4], src[5], base, off + 32)

def emit_add6_unred(b, dst, a, c):
    b.emit("ADDS", dst[0], a[0], c[0])
    for i in range(1, 5): b.emit("ADCS", dst[i], a[i], c[i])
    b.emit("ADC", dst[5], a[5], c[5])

def emit_add6_modp(b, dst, a, c, p_r, tmp):
    b.emit("ADDS", dst[0], a[0], c[0])
    for i in range(1, 5): b.emit("ADCS", dst[i], a[i], c[i])
    b.emit("ADC", dst[5], a[5], c[5])
    b.emit("SUBS", tmp[0], dst[0], p_r[0])
    for i in range(1, 6): b.emit("SBCS", tmp[i], dst[i], p_r[i])
    for i in range(6): b.emit("CSEL", dst[i], tmp[i], dst[i], "HS")

def emit_sub6_modp(b, dst, a, c, p_r, tmp):
    b.emit("SUBS", dst[0], a[0], c[0])
    for i in range(1, 6): b.emit("SBCS", dst[i], a[i], c[i])
    for i in range(6): b.emit("CSEL", tmp[i], "xzr", p_r[i], "HS")
    b.emit("ADDS", dst[0], dst[0], tmp[0])
    for i in range(1, 5): b.emit("ADCS", dst[i], dst[i], tmp[i])
    b.emit("ADC", dst[5], dst[5], tmp[5])

def emit_mul6xN_reg(b, a_r, b_r, acc, t0):
    N = len(b_r)
    bi = b_r[0]
    for j in range(6): b.emit("MUL", acc[j], bi, a_r[j])
    for j in range(6):
        b.emit("UMULH", t0, bi, a_r[j])
        if j == 0: b.emit("ADDS", acc[1], acc[1], t0)
        elif j < 5: b.emit("ADCS", acc[j+1], acc[j+1], t0)
        else: b.emit("ADC", acc[6], t0, "xzr")
    for i in range(1, N):
        bi = b_r[i]
        for j in range(6):
            b.emit("MUL", t0, bi, a_r[j])
            b.emit("ADDS" if j == 0 else "ADCS", acc[i+j], acc[i+j], t0)
        b.emit("ADC", acc[i+6], "xzr", "xzr")
        for j in range(6):
            b.emit("UMULH", t0, bi, a_r[j])
            if j == 0: b.emit("ADDS", acc[i+1], acc[i+1], t0)
            elif j < 5: b.emit("ADCS", acc[i+j+1], acc[i+j+1], t0)
            else: b.emit("ADC", acc[i+6], acc[i+6], t0)

def emit_macc6xN_reg(b, a_r, b_r, acc, t0, t1, c_hi):
    N = len(b_r)
    for i in range(N):
        bi = b_r[i]
        for j in range(6):
            b.emit("MUL", t0, bi, a_r[j])
            b.emit("ADDS" if j == 0 else "ADCS", acc[i+j], acc[i+j], t0)
        if i == 0:
            if N > 1:
                b.emit("ADCS", acc[6], acc[6], "xzr")
                b.emit("ADC", t1, "xzr", "xzr")
            else:
                b.emit("ADC", acc[6], acc[6], "xzr")
        elif i < N - 1:
            b.emit("ADCS", acc[i+6], acc[i+6], c_hi)
            b.emit("ADC", t1, "xzr", "xzr")
        else:
            b.emit("ADC", acc[i+6], acc[i+6], c_hi)
        for j in range(6):
            b.emit("UMULH", t0, bi, a_r[j])
            if j == 0: b.emit("ADDS", acc[i+1], acc[i+1], t0)
            elif j < 5 or i < N - 1: b.emit("ADCS", acc[i+j+1], acc[i+j+1], t0)
            else: b.emit("ADC", acc[i+6], acc[i+6], t0)
        if i < N - 1: b.emit("ADC", c_hi, t1, "xzr")

def emit_redc_k_reg(b, k_steps, acc, p_r, p_inv, q_r, t0, c_hi,
                    extra_sub_2p=False, p2_r=None, skip_final_sub=False, zero_from=None):
    for i in range(k_steps):
        b.emit("MUL", q_r, acc[i], p_inv)
        b.emit("MUL", t0, q_r, p_r[0])
        b.emit("ADDS", "xzr", acc[i], t0)
        for j in range(1, 6):
            b.emit("MUL", t0, q_r, p_r[j])
            b.emit("ADCS", acc[i+j], acc[i+j], t0)
        is_zt = (zero_from is not None) and (i + 6 >= zero_from)
        if i == 0:
            if is_zt:
                b.emit("ADC", acc[6], "xzr", "xzr")
                for j in range(6):
                    b.emit("UMULH", t0, q_r, p_r[j])
                    b.emit("ADDS" if j == 0 else "ADCS", acc[j+1], acc[j+1], t0)
                if k_steps > 1: b.emit("ADC", c_hi, "xzr", "xzr")
            else:
                b.emit("ADCS", acc[6], acc[6], "xzr")
                b.emit("ADC", c_hi, "xzr", "xzr")
                for j in range(6):
                    b.emit("UMULH", t0, q_r, p_r[j])
                    b.emit("ADDS" if j == 0 else "ADCS", acc[j+1], acc[j+1], t0)
                b.emit("ADC", c_hi, c_hi, "xzr")
        else:
            if is_zt:
                b.emit("ADC", acc[i+6], c_hi, "xzr")
                for j in range(6):
                    b.emit("UMULH", t0, q_r, p_r[j])
                    if j == 0: b.emit("ADDS", acc[i+1], acc[i+1], t0)
                    elif j < 5 or i < k_steps - 1: b.emit("ADCS", acc[i+j+1], acc[i+j+1], t0)
                    else: b.emit("ADC", acc[i+6], acc[i+6], t0)
                if i < k_steps - 1: b.emit("ADC", c_hi, "xzr", "xzr")
            else:
                b.emit("ADCS", acc[i+6], acc[i+6], c_hi)
                b.emit("ADC", c_hi, "xzr", "xzr")
                for j in range(6):
                    b.emit("UMULH", t0, q_r, p_r[j])
                    b.emit("ADDS" if j == 0 else "ADCS", acc[i+j+1], acc[i+j+1], t0)
                b.emit("ADC", c_hi, c_hi, "xzr")
    res = acc[k_steps:k_steps+6]
    if skip_final_sub: return res
    tmp = acc[:6] if k_steps >= 6 else (acc[:k_steps] + [q_r, t0, c_hi])[:6]
    if extra_sub_2p:
        b.emit("SUBS", tmp[0], res[0], p2_r[0])
        for j in range(1, 6): b.emit("SBCS", tmp[j], res[j], p2_r[j])
        for j in range(6): b.emit("CSEL", res[j], tmp[j], res[j], "HS")
    b.emit("SUBS", tmp[0], res[0], p_r[0])
    for j in range(1, 6): b.emit("SBCS", tmp[j], res[j], p_r[j])
    for j in range(6): b.emit("CSEL", res[j], tmp[j], res[j], "HS")
    return res

def emit_12key_and_min_reg(b, ab_sp_off, consts_reg, out_reg, p_inv_reg, k_sp_off, lbl_prefix, p_loaded=False):
    p_r  = [f"x{i}" for i in range(2, 8)]
    acc9 = [f"x{i}" for i in range(8, 17)]
    t0   = "x17"
    a_r  = [f"x{i}" for i in range(19, 25)]
    b3   = [f"x{i}" for i in range(25, 28)]
    if not p_loaded: emit_load6(b, p_r, consts_reg, 0)

    # E = (4*A)*2^-192 mod p (unreduced < p + 3p/2^192 => C3*E < 0.56*2^192*p)
    emit_load6(b, a_r, "sp", ab_sp_off)
    for i in range(5, 0, -1): b.emit("EXTR", acc9[i], a_r[i], a_r[i-1], 62)
    b.emit("LSL_I", acc9[0], a_r[0], 2)
    res_e = emit_redc_k_reg(b, 3, acc9, p_r, p_inv_reg, b3[0], t0, b3[1], skip_final_sub=True, zero_from=6)
    for i in range(6): b.emit("MOV", a_r[i], res_e[i])

    # K6 = (X1*E)*2^-192
    b.emit("LDR", b3[0], consts_reg, 200)
    emit_mul6xN_reg(b, a_r, [b3[0]], acc9, t0)
    res_k6 = emit_redc_k_reg(b, 3, acc9, p_r, p_inv_reg, b3[0], t0, b3[1], zero_from=7)
    emit_store6(b, res_k6, "sp", k_sp_off + 0)

    # K2 = (C3*E)*2^-192
    b.emit("LDP", b3[0], b3[1], consts_reg, 208)
    b.emit("LDR", b3[2], consts_reg, 224)
    emit_mul6xN_reg(b, a_r, b3, acc9, t0)
    res_k2 = emit_redc_k_reg(b, 3, acc9, p_r, p_inv_reg, b3[0], t0, b3[1])
    emit_store6(b, res_k2, "sp", k_sp_off + 48)

    # K4 = K2 + K6
    emit_load6(b, a_r, "sp", k_sp_off + 0)
    tmp6 = [acc9[0], acc9[1], acc9[2], b3[0], b3[1], b3[2]]
    emit_add6_modp(b, res_k2, res_k2, a_r, p_r, tmp6)
    emit_store6(b, res_k2, "sp", k_sp_off + 96)

    # D = (a0*A + a1*B)*2^-192 (unreduced < 1.765*p => C3*D < 0.976*2^192*p)
    emit_load6(b, a_r, "sp", ab_sp_off)
    b.emit("LDP", b3[0], b3[1], consts_reg, 232); b.emit("LDR", b3[2], consts_reg, 248)
    emit_mul6xN_reg(b, a_r, b3, acc9, t0)
    emit_load6(b, a_r, "sp", ab_sp_off + 48)
    b.emit("LDP", b3[0], b3[1], consts_reg, 256); b.emit("LDR", b3[2], consts_reg, 272)
    emit_macc6xN_reg(b, a_r, b3, acc9, t0, p_r[0], p_r[1])
    b.emit("LDP", p_r[0], p_r[1], consts_reg, 0)
    res_d = emit_redc_k_reg(b, 3, acc9, p_r, p_inv_reg, b3[0], t0, b3[1], skip_final_sub=True)
    for i in range(6): b.emit("MOV", a_r[i], res_d[i])

    # K7 = (X1*D)*2^-192
    b.emit("LDR", b3[0], consts_reg, 200)
    emit_mul6xN_reg(b, a_r, [b3[0]], acc9, t0)
    res_k7 = emit_redc_k_reg(b, 3, acc9, p_r, p_inv_reg, b3[0], t0, b3[1], zero_from=7)
    emit_store6(b, res_k7, "sp", k_sp_off + 144)

    # K3 = (C3*D)*2^-192
    b.emit("LDP", b3[0], b3[1], consts_reg, 208); b.emit("LDR", b3[2], consts_reg, 224)
    emit_mul6xN_reg(b, a_r, b3, acc9, t0)
    res_k3 = emit_redc_k_reg(b, 3, acc9, p_r, p_inv_reg, b3[0], t0, b3[1])
    emit_store6(b, res_k3, "sp", k_sp_off + 192)

    # K5 = K3 + K7
    emit_load6(b, a_r, "sp", k_sp_off + 144)
    emit_add6_modp(b, res_k3, res_k3, a_r, p_r, tmp6)
    emit_store6(b, res_k3, "sp", k_sp_off + 240)

    # Folded top-limb 12-way minimum + exact 6-limb fallback
    slot_raw_j = [6, 2, 4, 7, 3, 5]
    slot_neg_j = [0, 8, 10, 1, 9, 11]
    b.emit("LDR", "x8", consts_reg, 280)
    b.emit("LDR", "x9", consts_reg, 288)
    b.emit("MOVZ", "x10", 0xffff, 48)
    b.emit("MOV", "x12", "x10")
    b.emit("MOV", "x26", "xzr")

    slow_lbl = f"{lbl_prefix}_slow_min"
    done_lbl = f"{lbl_prefix}_done_min"
    for s in range(6):
        b.emit("LDR", "x13", "sp", k_sp_off + 48*s + 40)
        b.emit("CBZ", "x13", slow_lbl)
        b.emit("CMP", "x13", "x9")
        b.emit("B.EQ", slow_lbl)
        b.emit("SUB", "x14", "x8", "x13")
        b.emit("CSEL", "x15", "x13", "x14", "LO")
        b.emit("MOVZ", "x16", 2*s, 0)
        b.emit("MOVZ", "x17", 2*s + 1, 0)
        b.emit("CSEL", "x16", "x16", "x17", "LO")
        if s == 0:
            b.emit("MOV", "x10", "x15"); b.emit("MOV", "x26", "x16")
        else:
            b.emit("CMP", "x15", "x12"); b.emit("CSEL", "x12", "x15", "x12", "LO")
            b.emit("CMP", "x15", "x10")
            b.emit("CSEL", "x12", "x10", "x12", "LO")
            b.emit("CSEL", "x26", "x16", "x26", "LO")
            b.emit("CSEL", "x10", "x15", "x10", "LO")
    b.emit("SUB", "x13", "x12", "x10")
    b.emit("CMP_I", "x13", 2)
    b.emit("B.LO", slow_lbl)

    b.emit("LSR_I", "x13", "x26", 1)
    b.emit("MOVZ", "x14", 48, 0)
    b.emit("MUL", "x14", "x13", "x14")
    if k_sp_off > 0:
        b.emit("ADD_I", "x15", "sp", k_sp_off); b.emit("ADD", "x15", "x15", "x14")
    else:
        b.emit("ADD", "x15", "sp", "x14")
    emit_load6(b, a_r, "x15", 0)
    r_neg = [f"x{i}" for i in range(11, 17)]
    b.emit("SUBS", r_neg[0], p_r[0], a_r[0])
    for j in range(1, 6): b.emit("SBCS", r_neg[j], p_r[j], a_r[j])
    b.emit("LSL_I", "x27", "x26", 63)
    b.emit("CMP_I", "x27", 0)
    for j in range(6): b.emit("CSEL", a_r[j], a_r[j], r_neg[j], "EQ")
    emit_store6(b, a_r, out_reg, 0)
    b.emit("LSL_I", "x14", "x26", 3)
    b.emit("ADD_I", "x15", consts_reg, 296)
    b.emit("ADD", "x15", "x15", "x14")
    b.emit("LDR", "x14", "x15", 0)
    b.emit("STR", "x14", out_reg, 48)
    b.emit("B", done_lbl)

    b.label(slow_lbl)
    emit_store6(b, p_r, out_reg, 0)
    b.emit("MOVZ", "x14", 12, 0); b.emit("STR", "x14", out_reg, 48)
    j_map = {}
    for s in range(6):
        j_map[slot_raw_j[s]] = (s, 0); j_map[slot_neg_j[s]] = (s, 1)
    for j in range(12):
        s, is_neg = j_map[j]
        emit_load6(b, a_r, "sp", k_sp_off + 48*s)
        if is_neg:
            b.emit("ORR", "x26", a_r[0], a_r[1])
            b.emit("ORR", "x27", a_r[2], a_r[3])
            b.emit("ORR", "x17", a_r[4], a_r[5])
            b.emit("ORR", "x26", "x26", "x27"); b.emit("ORR", "x26", "x26", "x17")
            b.emit("SUBS", r_neg[0], p_r[0], a_r[0])
            for k in range(1, 6): b.emit("SBCS", r_neg[k], p_r[k], a_r[k])
            b.emit("CMP_I", "x26", 0)
            for k in range(6): b.emit("CSEL", a_r[k], "xzr", r_neg[k], "EQ")
        emit_load6(b, r_neg, out_reg, 0)
        b.emit("SUBS", "xzr", a_r[0], r_neg[0])
        for k in range(1, 6): b.emit("SBCS", "xzr", a_r[k], r_neg[k])
        for k in range(6): b.emit("CSEL", r_neg[k], a_r[k], r_neg[k], "LO")
        emit_store6(b, r_neg, out_reg, 0)
        b.emit("LDR", "x14", out_reg, 48)
        b.emit("MOVZ", "x15", j, 0)
        b.emit("CSEL", "x14", "x15", "x14", "LO")
        b.emit("STR", "x14", out_reg, 48)
    b.label(done_lbl)


# ---------------------------------------------------------------------------
# Eisenstein-Hexagonal Z[zeta_6]^6 Bijective Ranking & Depth-13 Spanning Tree
# ---------------------------------------------------------------------------
HEX_DIRS = [(1, 0), (0, 1), (-1, 1), (-1, 0), (0, -1), (1, -1)]

def hex_norm(a, b):
    return max(abs(a), abs(b), abs(a + b))

def hex_local_idx(a, b):
    k = hex_norm(a, b)
    if k == 0: return 0, 0
    if a > 0 and b >= 0 and a + b == k: return k, b
    if a <= 0 and b == k and a + b > 0: return k, k - a
    if a == -k and b > 0 and a + b <= 0: return k, 3*k - b
    if a < 0 and b <= 0 and a + b == -k: return k, 3*k - b
    if a >= 0 and b == -k and a + b < 0: return k, 4*k + a
    if a == k and b < 0 and a + b >= 0: return k, 6*k + b
    raise AssertionError((a, b))

def build_hex_rank_tables(H_cnt=6, d_max=13):
    shell_sz = lambda j: 1 if j == 0 else 6 * j
    W = [[0] * (d_max + 1) for _ in range(H_cnt + 1)]
    W[0][0] = 1
    for h in range(1, H_cnt + 1):
        for L in range(d_max + 1):
            W[h][L] = sum(shell_sz(j) * W[h - 1][L - j] for j in range(L + 1))
    Pref = [[[0] * (d_max + 1) for _ in range(d_max + 1)] for _ in range(H_cnt + 1)]
    FirstOff = [[[0] * (d_max + 1) for _ in range(d_max + 1)] for _ in range(H_cnt + 1)]
    for h in range(1, H_cnt + 1):
        for L in range(d_max + 1):
            acc = 0
            for k in range(d_max + 1):
                Pref[h][L][k] = acc
                if k <= L: acc += shell_sz(k) * W[h - 1][L - k]
            acc_f = W[h - 1][L] // 2 if L > 0 else 0
            for k in range(1, d_max + 1):
                FirstOff[h][L][k] = acc_f
                if k <= L: acc_f += (3 * k) * W[h - 1][L - k]
    hex_tbl = [0] * ((2 * d_max + 1) * 32)
    for a in range(-d_max, d_max + 1):
        for b in range(-d_max, d_max + 1):
            k, idx = hex_local_idx(a, b)
            if k <= d_max:
                hex_tbl[(a + d_max) * 32 + (b + d_max)] = (idx << 8) | k
    return hex_tbl, W, Pref, FirstOff

def py_hex_rank(coords, W, Pref, FirstOff):
    H_cnt = len(coords)
    ks, idxs = zip(*(hex_local_idx(a, b) for a, b in coords))
    ks = list(ks); idxs = list(idxs)
    L_tot = sum(ks)
    if L_tot == 0: return 0, 0, 0
    fh = next(h for h in range(H_cnt) if ks[h] > 0)
    flip = 1 if idxs[fh] >= 3 * ks[fh] else 0
    if flip:
        idxs = [(idxs[h] + 3*ks[h]) % (6*ks[h]) if ks[h] > 0 else 0 for h in range(H_cnt)]
    rank = 0; L_rem = L_tot; seen = False
    for h in range(H_cnt):
        h_rem = H_cnt - h; k = ks[h]; idx = idxs[h]
        if not seen:
            if k == 0: continue
            seen = True
            rank += FirstOff[h_rem][L_rem][k] + idx * W[h_rem - 1][L_rem - k]
            L_rem -= k
        else:
            rank += Pref[h_rem][L_rem][k] + idx * W[h_rem - 1][L_rem - k]
            L_rem -= k
    return L_tot, flip, rank

def hex_tree_children(a, b, half_only=False):
    """Unique spanning-tree children on shell k+1 from (a, b) on shell k (1 step in HEX_DIRS)."""
    k, idx = hex_local_idx(a, b)
    if k == 0:
        dirs = (0, 1, 2) if half_only else (0, 1, 2, 3, 4, 5)
        return [(HEX_DIRS[d], d) for d in dirs]
    sec = idx // k; t = idx % k
    d_next = (sec + 1) % 6
    out = [((a + HEX_DIRS[d_next][0], b + HEX_DIRS[d_next][1]), d_next)]
    if t == 0:
        out.append(((a + HEX_DIRS[sec][0], b + HEX_DIRS[sec][1]), sec))
    return out

def _hex_peel_one(a, b):
    n0 = hex_norm(a, b)
    for da, db in HEX_DIRS:
        if hex_norm(a - da, b - db) == n0 - 1:
            return a - da, b - db, (da, db)
    raise AssertionError("Zero vector in _hex_peel_one")

def _hex_outward_dir(a, b):
    n0 = hex_norm(a, b)
    for da, db in HEX_DIRS:
        if hex_norm(a + da, b + db) == n0 + 1:
            return da, db
    raise AssertionError("No outward direction")

def decompose_to_norm13(vec, d_flush=13):
    """Exact constructive decomposition of any vec in Z[zeta_6]^6 with 1 <= ||vec||_hex <= d_flush - 1
    into 2 shell-d_flush vectors (even norm) or 2 shell-d_flush + 1 unit vector (odd norm).
    Used to materialize any intermediate lazy state in <= 3 calls to flush_toom6_kernel."""
    L = sum(hex_norm(a, b) for a, b in vec)
    assert 1 <= L < d_flush
    cur = [[int(a), int(b)] for a, b in vec]
    e_vec = None
    if L & 1:
        e_vec = [[0, 0] for _ in range(6)]
        for i in range(6):
            if cur[i] != [0, 0]:
                na, nb, (da, db) = _hex_peel_one(cur[i][0], cur[i][1])
                cur[i] = [na, nb]; e_vec[i] = [da, db]; break
        L -= 1
    k = L // 2
    h1 = [[0, 0] for _ in range(6)]
    h2 = [x[:] for x in cur]
    rem = k
    for i in range(6):
        while rem > 0 and h2[i] != [0, 0]:
            na, nb, (da, db) = _hex_peel_one(h2[i][0], h2[i][1])
            h2[i] = [na, nb]; h1[i][0] += da; h1[i][1] += db; rem -= 1
    t = d_flush - k
    placed = False
    for j in range(6):
        if h2[j] == [0, 0]:
            da, db = _hex_outward_dir(h1[j][0], h1[j][1])
            h1[j][0] += t * da; h1[j][1] += t * db
            h2[j][0] -= t * da; h2[j][1] -= t * db
            placed = True; break
    if not placed:
        for j in range(6):
            if h1[j] == [0, 0]:
                da, db = _hex_outward_dir(h2[j][0], h2[j][1])
                h2[j][0] += t * da; h2[j][1] += t * db
                h1[j][0] -= t * da; h1[j][1] -= t * db
                placed = True; break
    assert placed
    return h1, h2, e_vec


# ---------------------------------------------------------------------------
# Helpers for Packing Constants & Entries
# ---------------------------------------------------------------------------
def init_consts_mem(mem, consts_ptr):
    def wl(addr, val, n=6):
        for i, w in enumerate(to_limbs(val, n)): mem[addr + 8*i] = w
    wl(consts_ptr + 0, P, 6)
    wl(consts_ptr + 48, 2 * P, 6)
    wl(consts_ptr + 96, 12 * P * P, 12)
    mem[consts_ptr + 192] = P_INV
    mem[consts_ptr + 200] = X1
    wl(consts_ptr + 208, C3, 3)
    wl(consts_ptr + 232, A0_H90, 3)
    wl(consts_ptr + 256, A1_H90, 3)
    mem[consts_ptr + 280] = P_LIMBS[5] - 1
    mem[consts_ptr + 288] = P_LIMBS[5] // 2
    for idx, jv in enumerate([6, 0, 2, 8, 4, 10, 7, 1, 3, 9, 5, 11]):
        mem[consts_ptr + 296 + 8*idx] = jv
    wl(consts_ptr + 392, (THETA_H90[0] * R_MONT) % P, 6)
    wl(consts_ptr + 440, (THETA_H90[1] * R_MONT) % P, 6)

def pack_lazy_entry(Pi):
    inv2 = (P + 1) // 2; inv_xi = fp2_inv((1, 1))
    gam = [Pi[1], Pi[0], fp2_mul_xi(Pi[5]), fp2_mul_xi(Pi[4]), fp2_mul_xi(Pi[3]), fp2_mul_xi(Pi[2])]
    g = [fp2_mul(THETA_H90, gk) for gk in gam]
    g0_hn = fp2_neg(((g[0][0]*inv2) % P, (g[0][1]*inv2) % P))
    g4_ix = fp2_mul(inv_xi, g[4])
    T_st = fp2_sub(fp2_sub(fp2_neg(fp2_mul(g[3], g0_hn)), fp2_mul(g[2], g[1])), fp2_mul(g[5], g4_ix))
    return [((x[0]*R_MONT) % P, (x[1]*R_MONT) % P) for x in (g[3], g0_hn, g[2], g[1], g[5], g4_ix, T_st)]

def pack_flush_entry(Pi):
    scale_B = (pow(48000, P - 2, P) * (1 << 64)) % P
    Pim = [((x[0]*R_MONT) % P, (x[1]*R_MONT) % P) for x in Pi]
    out = []
    for pt in TOOM6_PTS:
        if pt is None:
            bv = Pim[5]
        else:
            pm = (pt[0] % P, pt[1] % P); bv = Pim[5]
            for i in range(4, -1, -1): bv = fp2_add(fp2_mul(bv, pm), Pim[i])
        b0 = (bv[0] * scale_B) % P; b1 = (bv[1] * scale_B) % P
        out.append((b0, b1, b0 + b1))
    return out
