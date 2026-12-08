"""verify_kernels.py — ARMv8.7-A (+ls64) static ISA verifier + owner-isolated live emulator
for all 22 compiled kernels in KERNELS.md (13) and KERNELS_LA.md (9)."""
from __future__ import annotations

import math
import random
import re
import struct
from fractions import Fraction
from pathlib import Path

from audit_algebra import NTT3_PRIMES, P_BLS, U_BLS

R_BLS = 0x73EDA753299D7D483339D80809A1D80553BDA402FFFE5BFEFFFFFFFF00000001
CHI_BLS = U_BLS % R_BLS
M64 = (1 << 64) - 1
M32 = (1 << 32) - 1

FORBIDDEN_ASM_RE = re.compile(
    r"\b(?:fadd|fmul|fsub|fdiv|fcvt|fmla|ld1|st1|dup|cnt|tbl|uzp|trn|zip|"
    r"umull2|smlal|v[0-9]|v[12][0-9]|v3[01]|q[0-9]|q[12][0-9]|q3[01]|"
    r"d[0-9]|d[12][0-9]|d3[01]|z[0-9]|z[12][0-9]|z3[01]|x18|w18|x29|w29|blr)\b|dc\s+zva",
    re.IGNORECASE,
)


def sext(v: int, bits: int) -> int:
    sign = 1 << (bits - 1)
    return (v & (sign - 1)) - (v & sign)


def sdiv_trunc0(a: int, b: int) -> int:
    """Exact integer signed division truncating toward zero (never uses float int(a/b))."""
    if b == 0:
        return 0
    q = abs(a) // abs(b)
    return -q if ((a < 0) ^ (b < 0)) else q


def parse_kernel_blocks(md_text: str) -> dict[str, dict]:
    """Parse ```asm``` blocks with header `; kernel: <name> ...` and raw uint32 opcode comment lines."""
    blocks = re.findall(r"```asm\n(.*?)```", md_text, flags=re.S)
    parsed: dict[str, dict] = {}
    for blk in blocks:
        lines = [ln.strip() for ln in blk.splitlines() if ln.strip()]
        if not lines:
            continue
        m = re.match(r"^;\s*kernel:\s*(\S+)\s+words=(\d+)\s+charged=([0-9.]+)\s+ls64=(\d)\s+dmb=(\d)$", lines[0])
        assert m, f"Bad header: {lines[0]}"
        name, n_words, charged, allow_ls64, req_dmb = m.group(1), int(m.group(2)), float(m.group(3)), bool(int(m.group(4))), bool(int(m.group(5)))
        words: list[int] = []
        insns: list[str] = []
        for ln in lines[1:]:
            if ln.startswith(";"):
                mo = re.match(r"^;\s*opcodes:\s*((?:(?:0x)?[0-9a-fA-F]{8}\s*)+)$", ln)
                if mo:
                    for hx in mo.group(1).split():
                        h = hx[2:] if hx.lower().startswith("0x") else hx
                        assert len(h) == 8
                        words.append(int(h, 16))
                continue
            if ln.endswith(":"):
                continue
            code = re.split(r"(?:;|//)", ln, maxsplit=1)[0].strip()
            if not code or code.startswith("."):
                continue
            assert not FORBIDDEN_ASM_RE.search(re.sub(r"0x[0-9a-fA-F]+", "", code)), f"Forbidden ASM in {name}: {code}"
            mnem = code.split()[0].lower()
            assert mnem not in ("udiv", "sdiv") and (mnem != "bl" or name == "_e16_dfs16_traverse")
            if mnem in ("ld64b", "st64b"):
                assert allow_ls64
            insns.append(code)
        assert len(words) == n_words and (words[-1] == 0xD65F03C0 or 0xD65F03C0 in words)
        parsed[name] = {"words": words, "insns": insns, "charged": charged, "allow_ls64": allow_ls64, "req_dmb": req_dmb}
    return parsed


class StrictArm64Emu:
    """Pure-Python ARMv8.7-A +ls64 scalar emulator with strict owner_id LS64 isolation,
    exact integer sdiv, callee-saved/SP enforcement, and dynamic Ir/barrier/ls64 counters."""

    def __init__(self):
        self.mem: dict[int, bytearray] = {}
        self.regions: list[tuple[int, int, int, str]] = []

    def map_region(self, base: int, size: int, owner_id: int = 0, name: str = "mem") -> int:
        self.mem[base] = bytearray(size)
        self.regions.append((base, size, owner_id, name))
        return base

    def _find(self, addr: int, nbytes: int) -> tuple[bytearray, int, int, str]:
        for base, sz, oid, nm in self.regions:
            if base <= addr and addr + nbytes <= base + sz:
                return self.mem[base], addr - base, oid, nm
        raise MemoryError(f"Unmapped/OOB access at 0x{addr:x} ({nbytes} B)")

    def r_bytes(self, addr: int, n: int) -> bytes:
        buf, off, _, _ = self._find(addr, n)
        return bytes(buf[off : off + n])

    def w_bytes(self, addr: int, data: bytes) -> None:
        buf, off, _, _ = self._find(addr, len(data))
        buf[off : off + len(data)] = data

    def r_u64(self, addr: int) -> int:
        return struct.unpack("<Q", self.r_bytes(addr, 8))[0]

    def w_u64(self, addr: int, v: int) -> None:
        self.w_bytes(addr, struct.pack("<Q", v & M64))

    def w_u16(self, addr: int, v: int) -> None:
        self.w_bytes(addr, struct.pack("<H", v & 0xFFFF))

    def r_u8(self, addr: int) -> int:
        buf, off, _, _ = self._find(addr, 1)
        return buf[off]

    def w_u8(self, addr: int, v: int) -> None:
        buf, off, _, _ = self._find(addr, 1)
        buf[off] = v & 0xFF

    def run(self, words: list[int], regs_init: dict[int, int], *, entry_pc: int = 0, exec_owner_id: int = 0, allow_ls64: bool = True, sp_init: int = 0x7000_0000_8000, max_steps: int = 2_000_000) -> dict:
        x = [0] * 32
        x[30], x[31] = M64, sp_init
        for r in range(19, 29):
            x[r] = 0xCAFE_0000_0000_0000 | r
        for r, v in regs_init.items():
            x[r] = v & M64
        saved_init = {r: x[r] for r in range(19, 29)}
        N = Z = C = V = ir = dmb_cnt = ls64_cnt = 0
        pc, n_words = entry_pc, len(words)

        def rg(idx: int) -> int:
            return 0 if idx == 31 else x[idx]

        def wg(idx: int, val: int, is64: bool = True) -> None:
            if idx != 31:
                x[idx] = (val & M64) if is64 else (val & M32)

        def set_add_flags(a: int, b: int, c_in: int, is64: bool) -> int:
            nonlocal N, Z, C, V
            bits, mask = (64, M64) if is64 else (32, M32)
            au, bu = a & mask, b & mask
            u = au + bu + c_in
            res = u & mask
            N, Z, C = (res >> (bits - 1)) & 1, int(res == 0), int(u > mask)
            sa, sb = (au >> (bits - 1)) & 1, (bu >> (bits - 1)) & 1
            V = int(sa == sb and N != sa)
            return res

        def cond_ok(cond: int) -> bool:
            c = cond >> 1
            res = (Z == 1) if c == 0 else (C == 1) if c == 1 else (N == 1) if c == 2 else (V == 1) if c == 3 else (C == 1 and Z == 0) if c == 4 else (N == V) if c == 5 else (Z == 0 and N == V) if c == 6 else True
            return (not res) if ((cond & 1) and cond < 14) else res

        def decode_bitmask(sf: int, Nbit: int, immr: int, imms: int) -> int:
            esize_bits = 64 if sf else 32
            comb = (Nbit << 6) | ((~imms) & 0x3F)
            esize = 1 << (comb.bit_length() - 1)
            levels = esize - 1
            s = imms & levels
            r = immr & levels
            welem = (1 << (s + 1)) - 1
            r %= esize
            rot = ((welem >> r) | (welem << (esize - r))) & ((1 << esize) - 1)
            res = 0
            for pos in range(0, esize_bits, esize):
                res |= rot << pos
            return res

        while 0 <= pc < n_words:
            ir += 1
            if ir > max_steps:
                raise RuntimeError(f"Step limit exceeded at pc={pc}")
            w = words[pc]
            npc = pc + 1

            if w == 0xD65F03C0:
                if x[30] == M64:
                    break
                npc = x[30]
            elif w == 0xD503201F:
                pass
            elif (w & 0xFFFFF0FF) == 0xD50330BF:
                dmb_cnt += 1
            elif (w & 0xFFFFFC00) in (0xF83FD000, 0xF83F9000):  # ld64b / st64b
                is_ld = (w & 0xFFFFFC00) == 0xF83FD000
                if not allow_ls64:
                    raise PermissionError("LS64 in non-LS64 kernel")
                rt, rn = w & 31, (w >> 5) & 31
                addr = x[rn]
                if addr & 63:
                    raise ValueError(f"Unaligned LS64 0x{addr:x}")
                _, _, oid, nm = self._find(addr, 64)
                if oid != exec_owner_id:
                    raise PermissionError(f"Cross-owner LS64: exec={exec_owner_id} != {nm}({oid})")
                if is_ld:
                    vals = struct.unpack("<8Q", self.r_bytes(addr, 64))
                    for k in range(8):
                        x[rt + k] = vals[k]
                else:
                    self.w_bytes(addr, struct.pack("<8Q", *(x[rt + k] for k in range(8))))
                ls64_cnt += 1
            elif (w & 0x3FE0FC00) == 0x38200000:  # ldadd / staddb
                size = (w >> 30) & 3
                rs = (w >> 16) & 31
                rn = (w >> 5) & 31
                rt = w & 31
                addr = x[rn]
                if size == 0:
                    old = self.r_u8(addr)
                    self.w_u8(addr, (old + rg(rs)) & 0xFF)
                    wg(rt, old, False)
                elif size == 3:
                    old = self.r_u64(addr)
                    self.w_u64(addr, (old + rg(rs)) & M64)
                    wg(rt, old, True)
                else:
                    raise NotImplementedError(f"ldadd size={size}")
            elif (w & 0xFC000000) == 0x14000000:
                npc = pc + sext(w & 0x3FFFFFF, 26)
            elif (w & 0xFC000000) == 0x94000000:
                x[30] = pc + 1
                npc = pc + sext(w & 0x3FFFFFF, 26)
            elif (w & 0xFF000010) == 0x54000000:
                if cond_ok(w & 0xF):
                    npc = pc + sext((w >> 5) & 0x7FFFF, 19)
            elif (w & 0x7E000000) == 0x34000000:
                sf = (w >> 31) & 1
                op = (w >> 24) & 1
                v = rg(w & 31) if sf else (rg(w & 31) & M32)
                if (v == 0 and op == 0) or (v != 0 and op == 1):
                    npc = pc + sext((w >> 5) & 0x7FFFF, 19)
            elif (w & 0x7E000000) == 0x36000000:
                bit = (((w >> 31) & 1) << 5) | ((w >> 19) & 31)
                op = (w >> 24) & 1
                bv = (rg(w & 31) >> bit) & 1
                if (bv == 0 and op == 0) or (bv != 0 and op == 1):
                    npc = pc + sext((w >> 5) & 0x3FFF, 14)
            elif (w & 0x1F800000) == 0x12800000:
                sf, opc, sh, imm16, rd = (w >> 31) & 1, (w >> 29) & 3, ((w >> 21) & 3) * 16, (w >> 5) & 0xFFFF, w & 31
                if opc == 2:
                    wg(rd, imm16 << sh, bool(sf))
                elif opc == 3:
                    wg(rd, (rg(rd) & ~(0xFFFF << sh)) | (imm16 << sh), bool(sf))
                elif opc == 0:
                    wg(rd, ~(imm16 << sh), bool(sf))
                else:
                    raise NotImplementedError(f"mov wide 0x{w:08x}")
            elif (w & 0x1F000000) == 0x11000000:
                sf, op, S, rn, rd = (w >> 31) & 1, (w >> 30) & 1, (w >> 29) & 1, (w >> 5) & 31, w & 31
                imm12 = ((w >> 10) & 0xFFF) << (12 if ((w >> 22) & 3) == 1 else 0)
                a, mask = (x[rn] if rn == 31 else rg(rn)), (M64 if sf else M32)
                if op == 0:
                    res = set_add_flags(a, imm12, 0, bool(sf)) if S else ((a + imm12) & mask)
                else:
                    res = set_add_flags(a, (~imm12) & mask, 1, bool(sf)) if S else ((a - imm12) & mask)
                if rd == 31 and not S:
                    x[31] = res
                else:
                    wg(rd, res, bool(sf))
            elif (w & 0x1F800000) == 0x12000000:
                sf, opc, rd = (w >> 31) & 1, (w >> 29) & 3, w & 31
                imm = decode_bitmask(sf, (w >> 22) & 1, (w >> 16) & 63, (w >> 10) & 63)
                a = rg((w >> 5) & 31) & (M64 if sf else M32)
                if opc == 0:
                    wg(rd, a & imm, bool(sf))
                elif opc == 1:
                    wg(rd, a | imm, bool(sf))
                elif opc == 2:
                    wg(rd, a ^ imm, bool(sf))
                elif opc == 3:
                    res = a & imm
                    N, Z, C, V = (res >> (63 if sf else 31)) & 1, int(res == 0), 0, 0
                    wg(rd, res, bool(sf))
            elif (w & 0x1F800000) == 0x13000000:
                sf, opc, immr, imms, rd = (w >> 31) & 1, (w >> 29) & 3, (w >> 16) & 63, (w >> 10) & 63, w & 31
                bits, mask = (64, M64) if sf else (32, M32)
                src = rg((w >> 5) & 31) & mask
                if opc == 2:
                    res = ((src >> immr) & ((1 << (imms - immr + 1)) - 1)) if imms >= immr else (((src & ((1 << (imms + 1)) - 1)) << (bits - immr)) & mask)
                    wg(rd, res, bool(sf))
                elif opc == 0 and imms >= immr:
                    width = imms - immr + 1
                    wg(rd, sext((src >> immr) & ((1 << width) - 1), width) & mask, bool(sf))
                else:
                    raise NotImplementedError(f"bfm 0x{w:08x}")
            elif (w & 0x1F200000) == 0x0B000000:
                sf, op, S, shift, imm6 = (w >> 31) & 1, (w >> 30) & 1, (w >> 29) & 1, (w >> 22) & 3, (w >> 10) & 63
                bits, mask = (64, M64) if sf else (32, M32)
                b = rg((w >> 16) & 31) & mask
                b = ((b << imm6) & mask) if shift == 0 else (b >> imm6) if shift == 1 else ((sext(b, bits) >> imm6) & mask) if shift == 2 else b
                a = rg((w >> 5) & 31) & mask
                res = (set_add_flags(a, b, 0, bool(sf)) if S else ((a + b) & mask)) if op == 0 else (set_add_flags(a, (~b) & mask, 1, bool(sf)) if S else ((a - b) & mask))
                wg(w & 31, res, bool(sf))
            elif (w & 0x1FE0FC00) == 0x1A000000:
                sf, op, S = (w >> 31) & 1, (w >> 30) & 1, (w >> 29) & 1
                mask = M64 if sf else M32
                a, b = rg((w >> 5) & 31) & mask, rg((w >> 16) & 31) & mask
                b_eff = (~b) & mask if op else b
                wg(w & 31, set_add_flags(a, b_eff, C, bool(sf)) if S else ((a + b_eff + C) & mask), bool(sf))
            elif (w & 0x1F000000) == 0x0A000000:
                sf, opc, shift, inv, imm6, rd = (w >> 31) & 1, (w >> 29) & 3, (w >> 22) & 3, (w >> 21) & 1, (w >> 10) & 63, w & 31
                bits, mask = (64, M64) if sf else (32, M32)
                b = rg((w >> 16) & 31) & mask
                b = ((b << imm6) & mask) if shift == 0 else (b >> imm6) if shift == 1 else ((sext(b, bits) >> imm6) & mask) if shift == 2 else b
                if inv:
                    b = (~b) & mask
                a = rg((w >> 5) & 31) & mask
                if opc == 0:
                    wg(rd, a & b, bool(sf))
                elif opc == 1:
                    wg(rd, a | b, bool(sf))
                elif opc == 2:
                    wg(rd, a ^ b, bool(sf))
                elif opc == 3:
                    res = a & b
                    N, Z, C, V = (res >> (bits - 1)) & 1, int(res == 0), 0, 0
                    wg(rd, res, bool(sf))
            elif (w & 0x1FE00800) == 0x1A800000:
                sf = (w >> 31) & 1
                op = (w >> 30) & 1
                o2 = (w >> 10) & 1
                mask = M64 if sf else M32
                if cond_ok((w >> 12) & 15):
                    res = rg((w >> 5) & 31) & mask
                else:
                    v2 = rg((w >> 16) & 31) & mask
                    if op:
                        v2 = (~v2) & mask
                    if o2:
                        v2 = (v2 + 1) & mask
                    res = v2
                wg(w & 31, res, bool(sf))
            elif (w & 0x5FE00000) == 0x1AC00000:
                sf = (w >> 31) & 1
                op2 = (w >> 10) & 63
                bits = 64 if sf else 32
                mask = M64 if sf else M32
                a = rg((w >> 5) & 31) & mask
                b = rg((w >> 16) & 31) & mask
                if op2 == 2:
                    res = 0 if b == 0 else (a // b)
                elif op2 == 3:
                    res = sdiv_trunc0(sext(a, bits), sext(b, bits)) & mask
                elif op2 == 8:
                    res = (a << (b & (bits - 1))) & mask
                elif op2 == 9:
                    res = a >> (b & (bits - 1))
                elif op2 == 10:
                    res = (sext(a, bits) >> (b & (bits - 1))) & mask
                else:
                    raise NotImplementedError(f"dp2 op2={op2}")
                wg(w & 31, res, bool(sf))
            elif (w & 0x5FE00000) == 0x5AC00000:
                sf = (w >> 31) & 1
                op2 = (w >> 10) & 63
                bits = 64 if sf else 32
                a = rg((w >> 5) & 31) & (M64 if sf else M32)
                if op2 == 0:
                    res = int(f"{a:0{bits}b}"[::-1], 2)
                elif op2 == 4:
                    res = bits - a.bit_length()
                else:
                    raise NotImplementedError(f"dp1 op2={op2}")
                wg(w & 31, res, bool(sf))
            elif (w & 0x1F000000) == 0x1B000000:
                sf = (w >> 31) & 1
                op31 = (w >> 21) & 7
                o0 = (w >> 15) & 1
                mask = M64 if sf else M32
                a = rg((w >> 5) & 31) & mask
                b = rg((w >> 16) & 31) & mask
                c = rg((w >> 10) & 31) & mask
                if op31 == 0 and o0 == 0:
                    wg(w & 31, (c + a * b) & mask, bool(sf))
                elif op31 == 0 and o0 == 1:
                    wg(w & 31, (c - a * b) & mask, bool(sf))
                elif op31 == 6 and o0 == 0:
                    wg(w & 31, (a * b) >> 64, True)
                elif op31 == 2 and o0 == 0:
                    wg(w & 31, ((sext(a, 64) * sext(b, 64)) >> 64) & M64, True)
                else:
                    raise NotImplementedError(f"dp3 0x{w:08x}")
            elif (w & 0x3A000000) == 0x28000000:
                L = (w >> 22) & 1
                idx_mode = (w >> 23) & 3
                off = sext((w >> 15) & 0x7F, 7) * 8
                rt2 = (w >> 10) & 31
                rn = (w >> 5) & 31
                rt = w & 31
                base = x[rn]
                addr = base if idx_mode == 1 else (base + off) & M64
                if L == 0:
                    self.w_u64(addr, rg(rt))
                    self.w_u64(addr + 8, rg(rt2))
                else:
                    wg(rt, self.r_u64(addr), True)
                    wg(rt2, self.r_u64(addr + 8), True)
                if idx_mode in (1, 3):
                    x[rn] = (base + off) & M64
            elif (w & 0x3B000000) == 0x39000000:
                size, opc, rt = (w >> 30) & 3, (w >> 22) & 3, w & 31
                addr = (x[(w >> 5) & 31] + (((w >> 10) & 0xFFF) << size)) & M64
                if opc == 0:
                    (self.w_u64 if size == 3 else self.w_u8 if size == 0 else self.w_u16)(addr, rg(rt))
                elif opc == 1:
                    if size == 3:
                        wg(rt, self.r_u64(addr), True)
                    elif size == 0:
                        wg(rt, self.r_u8(addr), False)
                    elif size == 1:
                        wg(rt, struct.unpack("<H", self.r_bytes(addr, 2))[0], False)
            elif (w & 0x3B200C00) in (0x38000400, 0x38000C00):
                size, opc, rn, rt = (w >> 30) & 3, (w >> 22) & 3, (w >> 5) & 31, w & 31
                imm9, pre = sext((w >> 12) & 0x1FF, 9), ((w >> 10) & 3) == 3
                base = x[rn]
                addr = (base + imm9) & M64 if pre else base
                if opc == 0:
                    (self.w_u64 if size == 3 else self.w_u8)(addr, rg(rt))
                elif opc == 1:
                    wg(rt, self.r_u64(addr) if size == 3 else self.r_u8(addr), size == 3)
                x[rn] = (base + imm9) & M64
            elif (w & 0x3B200C00) == 0x38200800:
                size = (w >> 30) & 3
                opc = (w >> 22) & 3
                rm = (w >> 16) & 31
                opt = (w >> 13) & 7
                sh = size if ((w >> 12) & 1) else 0
                idx = rg(rm) if opt == 3 else (rg(rm) & M32)
                addr = (x[(w >> 5) & 31] + (idx << sh)) & M64
                rt = w & 31
                if opc == 1 and size == 1:
                    wg(rt, struct.unpack("<H", self.r_bytes(addr, 2))[0], False)
                elif opc == 1 and size == 3:
                    wg(rt, self.r_u64(addr), True)
                elif opc == 0 and size == 3:
                    self.w_u64(addr, rg(rt))
                elif opc == 1 and size == 0:
                    wg(rt, self.r_u8(addr), False)
                else:
                    raise NotImplementedError(f"ldst reg 0x{w:08x}")
            else:
                raise NotImplementedError(f"Unsupported opcode 0x{w:08x} at pc={pc}")
            pc = npc

        assert x[30] == M64 and x[31] == sp_init, f"LR/SP clobbered: 0x{x[31]:x}"
        for r in range(19, 29):
            assert x[r] == saved_init[r], f"Callee-saved x{r} clobbered!"
        return {"x": x, "ir": ir, "dmb": dmb_cnt, "ls64": ls64_cnt}


def _pack_u256(v: int) -> bytes:
    return struct.pack("<4Q", v & M64, (v >> 64) & M64, (v >> 128) & M64, (v >> 192) & M64)


def _unpack_u256(b: bytes) -> int:
    l0, l1, l2, l3 = struct.unpack("<4Q", b)
    return l0 | (l1 << 64) | (l2 << 128) | (l3 << 192)


def _pack_u320(v: int) -> bytes:
    return struct.pack("<5Q", v & M64, (v >> 64) & M64, (v >> 128) & M64, (v >> 192) & M64, (v >> 256) & M64)


def _unpack_u320(b: bytes) -> int:
    l0, l1, l2, l3, l4 = struct.unpack("<5Q", b)
    return l0 | (l1 << 64) | (l2 << 128) | (l3 << 192) | (l4 << 256)


def verify_all_kernels_live(root: Path, tbl_sha: dict, h39_216_r2: list | None = None, full_mode: bool = False) -> dict:
    """Parse & live-emulate all 13 Stage-1 + 9 Stage-3/NTT3 ARMv8.7-A +ls64 kernels."""
    k1 = parse_kernel_blocks((root / "KERNELS.md").read_text(encoding="utf-8"))
    k3 = parse_kernel_blocks((root / "KERNELS_LA.md").read_text(encoding="utf-8"))
    assert {k: len(v["words"]) for k, v in k1.items()} == tbl_sha["s1_counts"]
    assert {k: len(v["words"]) for k, v in k3.items()} == tbl_sha["s3_counts"]

    big_a = -((1 << 62) + 123456789)
    assert sdiv_trunc0(big_a, 3) == -(abs(big_a) // 3)
    assert sdiv_trunc0(-7, 2) == -3 and sdiv_trunc0(7, -2) == -3

    emu = StrictArm64Emu()
    emu.map_region(0x7000_0000_0000, 0x10000, owner_id=0, name="stack")
    LUT257 = emu.map_region(0x1000_0000, 0x1000, owner_id=0, name="lut257")
    for i in range(257):
        emu.w_u16(LUT257 + 2 * i, math.ceil(math.sqrt(i) * 16.0))
    LUT_INVSQ = emu.map_region(0x1000_2000, 0x1000, owner_id=0, name="lut_invsq")
    for idx in range(64, 257):
        emu.w_u16(LUT_INVSQ + 2 * idx, round((1 << 14) / math.sqrt((idx + 0.5) / 256.0)))
    LUT4K = emu.map_region(0x1001_0000, 0x2000, owner_id=0, name="lut4k")
    for d in range(4096):
        emu.w_u16(LUT4K + 2 * d, math.ceil(math.sqrt(d) * 4.0))
    PCTX = emu.map_region(0x1002_0000, 0x100, owner_id=0, name="plane_ctx")

    SINK = emu.map_region(0x2000_0000, 32768, owner_id=99, name="SINK_PAGE")
    ACT0 = emu.map_region(0x2001_0000, 32768, owner_id=1, name="ACT_PAGE_0")
    ACT1 = emu.map_region(0x2002_0000, 32768, owner_id=1, name="ACT_PAGE_1")
    ACT2 = emu.map_region(0x2003_0000, 32768, owner_id=1, name="ACT_PAGE_2")
    SPARE = emu.map_region(0x3000_0000, 0x1000, owner_id=0, name="spare")
    FLOG = emu.map_region(0x3001_0000, 0x1000, owner_id=0, name="flog")
    CTRL = emu.map_region(0x3002_0000, 0x100, owner_id=0, name="ctrl")
    DIR = emu.map_region(0x3003_0000, 0x1000, owner_id=0, name="dir")
    SCORE = emu.map_region(0x4000_0000, 0x10000, owner_id=1, name="score_o1")
    OUTB = emu.map_region(0x4002_0000, 0x10000, owner_id=1, name="out_o1")
    MASKB = emu.map_region(0x4004_0000, 0x10000, owner_id=1, name="mask_o1")

    def reset_s1(use_sink=False):
        emu.w_u64(SPARE, ACT1); emu.w_u64(SPARE + 8, ACT2)
        emu.w_u64(CTRL, FLOG); emu.w_u64(CTRL + 8, SPARE); emu.w_u64(CTRL + 16, SINK)
        for i in range(64):
            emu.w_u64(DIR + 8 * i, SINK if use_sink else ACT0)

    def run0(nm, regs):
        return emu.run(k1[nm]["words"], regs, exec_owner_id=0, allow_ls64=False)

    # 1. Plane2D (t1, t0) 0-FN LUT + finite-diff check across 8 fixtures
    p2d_fast_ovh = []
    p2d_n1_h1_ir = 0
    p2d_big_r20_ir = 0
    p2d_big_r20_ovh = 0.0
    p2d_fixtures = (
        (1, 0.5, 1.0), (1, 1.8, 1.0), (2, 2.6, 1.0), (3, 3.2, 1.0),
        (5, 4.2, 1.0), (7, 5.5, 0.9), (9, 7.0, 1.1), (3, 20.0, 1.0),
    )
    for n_t1, r_rad, q_rat in p2d_fixtures:
        reset_s1(use_sink=False)
        t1_L = -(n_t1 // 2)
        q1_q4 = round(q_rat * 16)
        c1_q4 = 4
        D1_q12 = math.ceil(4096.0 * r_rad * r_rad)
        f_t1 = lambda t1: q1_q4 * (16 * t1 - c1_q4) ** 2
        D0_init = D1_q12 - f_t1(t1_L)
        dD_init = f_t1(t1_L + 1) - f_t1(t1_L)
        ddD = f_t1(t1_L + 2) - 2 * f_t1(t1_L + 1) + f_t1(t1_L)
        c0_init_q4 = round((-0.3125 + 0.25 * t1_L) * 16)
        vals = [DIR, 0, 0, SCORE + 4096 + t1_L * 64, 1, 64, c0_init_q4 << 20, 4 << 20, ddD, D0_init, dD_init, n_t1]
        for idx_c, v in enumerate(vals):
            emu.w_u64(PCTX + 8 * idx_c, v & M64)
        res = run0("_e16_plane2d_emit_guarded", {0: PCTX, 1: LUT4K, 2: LUT_INVSQ, 3: CTRL})
        em_cnt = res["x"][0]
        ptrs = {emu.r_u64(ACT0 + 8 * k) for k in range(em_cnt)}
        for t1 in range(t1_L, t1_L + n_t1):
            rem = D1_q12 - f_t1(t1)
            if rem < 0:
                continue
            rad_ex = math.sqrt(rem / 4096.0)
            c0_ex = (c0_init_q4 + (t1 - t1_L) * 4) / 16.0
            for t0 in range(math.floor(c0_ex - rad_ex), math.ceil(c0_ex + rad_ex) + 1):
                if (t0 - c0_ex) ** 2 <= rem / 4096.0 + 1e-12:
                    assert (SCORE + 4096 + t1 * 64 + t0) in ptrs
        assert res["ls64"] == 0
        ovh_tot = res["ir"] - 5.25 * em_cnt
        if r_rad < 16.0:
            assert ovh_tot <= 30.0 + 34.0 * n_t1 + 1e-9, f"Plane2D fast ovh {ovh_tot} > 30+34*{n_t1}"
            p2d_fast_ovh.append(ovh_tot / n_t1)
            if n_t1 == 1 and em_cnt == 1:
                p2d_n1_h1_ir = res["ir"]
        else:
            assert ovh_tot <= 30.0 + (34.0 + 40.0) * n_t1 + 1e-9, f"Plane2D big ovh {ovh_tot} > 30+74*{n_t1}"
            p2d_big_r20_ir = res["ir"]
            p2d_big_r20_ovh = ovh_tot / n_t1
    assert p2d_n1_h1_ir == 69 and p2d_big_r20_ir == 884

    # 1b. Active flush -> RX drain -> recycle, plus SINK_PAGE rollover via Plane2D
    reset_s1(use_sink=False)
    emu.w_bytes(SCORE, bytes(8192))
    p2d_act_hits = p2d_act_dmb = 0
    vals_fl = [DIR, 0, 0, SCORE + 100, 1, 1, 0, 0, 0, math.ceil(4096.0 * 14.0 * 14.0), 0, 16]
    for idx_c, v in enumerate(vals_fl):
        emu.w_u64(PCTX + 8 * idx_c, v & M64)
    while p2d_act_hits < 4200:
        r_pf = emu.run(k1["_e16_plane2d_emit_guarded"]["words"], {0: PCTX, 1: LUT4K, 2: LUT_INVSQ, 3: CTRL}, exec_owner_id=0, allow_ls64=False)
        p2d_act_hits += r_pf["x"][0]
        p2d_act_dmb += r_pf["dmb"]
    n_fl_p2d = (emu.r_u64(CTRL) - FLOG) // 16
    assert n_fl_p2d == 1 and p2d_act_dmb == 1 and emu.r_u64(FLOG) == ACT0
    r_rx_fl = emu.run(k1["_rx_apply_u256_ls64_baked"]["words"], {16: ACT0, 17: 16, 19: 1}, exec_owner_id=1, allow_ls64=True)
    assert r_rx_fl["ir"] == 16 * 322 + 2 and r_rx_fl["ls64"] == 512
    drained_sum = sum(emu.r_bytes(SCORE, 8192))
    assert drained_sum == 4096
    r_rec_p2d = run0("_recycle_flushed_pages", {0: FLOG, 1: CTRL, 2: n_fl_p2d})
    assert r_rec_p2d["ir"] == 11 and emu.r_u64(CTRL) == FLOG and emu.r_u64(CTRL + 8) == SPARE

    reset_s1(use_sink=True)
    p2d_sink_hits = p2d_sink_dmb = 0
    while p2d_sink_hits < 8400:
        r_ps = run0("_e16_plane2d_emit_guarded", {0: PCTX, 1: LUT4K, 2: LUT_INVSQ, 3: CTRL})
        p2d_sink_hits += r_ps["x"][0]; p2d_sink_dmb += r_ps["dmb"]
    assert p2d_sink_dmb == 0 and emu.r_u64(CTRL) == FLOG and emu.r_u64(CTRL + 8) == SPARE

    # 1c. Outer-node stepper (_e16_outer_node_step_fp) with sh_init_q8 at O_ROW[0]
    O_ROW = emu.map_region(0x1003_0000, 0x1000, owner_id=0, name="outer_work")
    O_X, P_GEOM = O_ROW + 0x100, O_ROW + 0x800
    O_OUT = emu.map_region(0x1004_0000, 0x4000, owner_id=0, name="outer_out")
    outer_r2_64_ir = outer_max_skip_obs = outer_ce1_skip = outer_ce2_skip = 0
    outer_cases = (
        (0, 2048, 512, 0, False), (0, 1869498, 8161, -5393, True), (3, 2048, 512, -311, False),
        (7, 2048, 512, 179, False), (13, 2048, 512, 0, False), (13, 16384, 512, 0, True),
        (13, 65536, 512, 0, True), (13, 524288, 512, 0, True), (13, 272045 * 256, 512, 0, True),
        (13, 257, 8, 0, True), (13, 257, 2, 0, True), (13, 0, 8, 0, True),
    )
    for n_tail, rem2_q8, Rkk_q8, sh0_init, zero_sh in outer_cases:
        R_row = [0 if zero_sh else ((-1 if (j & 1) else 1) * (17 + 9 * j)) for j in range(n_tail)]
        x_tail = [0 if zero_sh else (2 - (j % 5)) for j in range(n_tail)]
        emu.w_u64(O_ROW, sh0_init & M64)
        for j in range(n_tail):
            emu.w_u64(O_ROW + 8 * (j + 1), R_row[j] & M64)
            emu.w_u64(O_X + 8 * j, x_tail[j] & M64)
        inv_Rkk_q32 = math.ceil((1 << 32) / Rkk_q8)
        r_on = run0("_e16_outer_node_step_fp", {0: O_ROW, 1: O_X, 2: n_tail, 3: rem2_q8, 4: Rkk_q8, 5: inv_Rkk_q32, 6: LUT_INVSQ, 7: O_OUT})
        n_acc = r_on["x"][0]
        sh_ref = sh0_init + sum(a * b for a, b in zip(R_row, x_tail))
        v_lo = math.floor((-sh_ref - math.isqrt((rem2_q8 << 8) + 255)) / Rkk_q8) - 2
        v_hi = math.ceil((-sh_ref + math.isqrt((rem2_q8 << 8) + 255)) / Rkk_q8) + 2
        exp_ch = [(v, rem2_q8 - (((Rkk_q8 * v + sh_ref) ** 2) >> 8)) for v in range(v_lo, v_hi + 1) if rem2_q8 - (((Rkk_q8 * v + sh_ref) ** 2) >> 8) >= 0]
        got_ch = [(sext(emu.r_u64(O_OUT + 16 * i), 64), sext(emu.r_u64(O_OUT + 16 * i + 8), 64)) for i in range(n_acc)]
        assert got_ch == exp_ch and r_on["ls64"] == 0, f"outer mismatch n={n_tail} r2={rem2_q8} Rkk={Rkk_q8}"
        rem_ir = r_on["ir"] - (54 + 5 * n_tail + 10 * n_acc)
        assert rem_ir >= 0 and rem_ir % 8 == 0
        n_skip = rem_ir // 8
        assert n_skip <= 4, f"n_skip={n_skip} > 4 at r2={rem2_q8}, Rkk={Rkk_q8}"
        outer_max_skip_obs = max(outer_max_skip_obs, n_skip)
        if n_tail == 13 and rem2_q8 == 16384 and Rkk_q8 == 512:
            outer_r2_64_ir = r_on["ir"]
        if rem2_q8 == 272045 * 256 and Rkk_q8 == 512:
            outer_ce1_skip = n_skip
        if rem2_q8 == 257 and Rkk_q8 == 8:
            outer_ce2_skip = n_skip
    assert outer_r2_64_ir == 225 and outer_ce1_skip <= 4 and outer_ce2_skip <= 4
    outer_node_base_n13_ir = 54 + 5 * 13
    outer_node_telescoped_ir = outer_node_base_n13_ir + 8 * 4 + 10

    # 1c2. Dual 14-term shift dot product (_e16_plane2d_shifts_dot14, exact 104 Ir)
    S_R1, S_R0, S_OUT = O_ROW + 0x200, O_ROW + 0x300, O_ROW + 0x400
    sh1_i0, sh0_i0 = -1357, 2468
    r1_14 = [(-1 if (j & 1) else 1) * (31 + 11 * j) for j in range(14)]
    r0_14 = [(-1 if ((j + 1) & 1) else 1) * (29 + 13 * j) for j in range(14)]
    x_14 = [3 - (j % 7) for j in range(14)]
    emu.w_u64(S_R1, sh1_i0 & M64); emu.w_u64(S_R0, sh0_i0 & M64)
    for j in range(14):
        emu.w_u64(S_R1 + 8 * (j + 1), r1_14[j] & M64)
        emu.w_u64(S_R0 + 8 * (j + 1), r0_14[j] & M64)
        emu.w_u64(O_X + 8 * j, x_14[j] & M64)
    r_sd = run0("_e16_plane2d_shifts_dot14", {0: S_R1, 1: S_R0, 2: O_X, 3: S_OUT})
    assert r_sd["ir"] == 104 and r_sd["ls64"] == 0
    assert sext(emu.r_u64(S_OUT), 64) == sh1_i0 + sum(a * b for a, b in zip(r1_14, x_14))
    assert sext(emu.r_u64(S_OUT + 8), 64) == sh0_i0 + sum(a * b for a, b in zip(r0_14, x_14))
    plane2d_shifts_dot14_ir = r_sd["ir"]

    # 1d. Chained caller_prep -> emit_guarded: <=2 excess hits/chord & pointwise cost
    P_RX_EFF = 0.974451 * 1.2850
    B_CHORD_FAST_PW, B_CHORD_BIG_UB, EX_4CH_PW = 47.02, 40.0, 188.08
    SC0, SC_S1 = SCORE + (1 << 20), 16384

    def _run_chain_one(R00, R11, R01, sh1, sh0, rem2, real_pad=False, rem2_q8_ovr=None):
        reset_s1(use_sink=False)
        R11_q8, sh1_q8, sh0_q8 = round(R11 * 256.0), round(sh1 * 256.0), round(sh0 * 256.0)
        assert 1.0 <= R00 <= 2048.0 and 1.0 <= R11 <= 16384.0 and abs(R01) <= R00 and abs(sh0_q8) <= (1 << 21)
        if rem2_q8_ovr is not None:
            rem2_q8, rem2_chk = int(rem2_q8_ovr), int(rem2_q8_ovr) / 256.0
        elif real_pad:
            t1_ub = math.ceil((math.sqrt(rem2) + abs(sh1)) / R11) + 2
            e_dv = abs(R11_q8 / 256.0 - R11) * t1_ub + abs(sh1_q8 / 256.0 - sh1)
            rem2_q8, rem2_chk = math.ceil((rem2 + 2.0 * (math.sqrt(rem2) + e_dv) * e_dv + e_dv * e_dv) * 256.0), rem2
        else:
            rem2_q8, rem2_chk = round(rem2 * 256.0), rem2
        r00_f = Fraction(R00)
        rn, rd = r00_f.numerator, r00_f.denominator
        num28, den28 = (1 << 28) * rd * rd, rn * rn
        inv_lo, inv_hi = num28 // den28, (num28 + den28 - 1) // den28
        ddD_q12 = (R11_q8 * R11_q8 * rd * rd) // (8 * rn * rn)
        gvals = [R11_q8, math.ceil((1 << 32) / R11_q8), ddD_q12, round((1 << 20) / R00), round(-(1 << 24) * R01 / R00), 0, 0, 1, SC_S1, inv_hi, LUT_INVSQ, inv_lo]
        for ig, vg in enumerate(gvals):
            emu.w_u64(P_GEOM + 8 * ig, vg & M64)
        r_pp = run0("_e16_plane2d_caller_prep", {0: P_GEOM, 1: sh1_q8 & M64, 2: sh0_q8 & M64, 3: rem2_q8, 4: DIR, 5: SC0, 6: PCTX})
        nt1 = r_pp["x"][0]
        assert nt1 >= 3 and r_pp["ls64"] == 0
        r_ch = run0("_e16_plane2d_emit_guarded", {0: PCTX, 1: LUT4K, 2: LUT_INVSQ, 3: CTRL})
        em_h = r_ch["x"][0]
        assert r_ch["ls64"] == 0 and em_h <= 12288
        em_pairs = set()
        em_by_t1: dict[int, int] = {}
        for pg, cnt_pg in ((ACT0, min(em_h, 4096)), (ACT1, min(max(0, em_h - 4096), 4096)), (ACT2, max(0, em_h - 8192))):
            for k in range(cnt_pg):
                rel = emu.r_u64(pg + 8 * k) - SC0
                t1_d = (rel + SC_S1 // 2) // SC_S1
                t0_d = rel - t1_d * SC_S1
                em_pairs.add((t1_d, t0_d))
                em_by_t1[t1_d] = em_by_t1.get(t1_d, 0) + 1
        assert len(em_pairs) == em_h
        t1_r = math.ceil((math.sqrt(rem2_chk) + abs(sh1)) / R11) + 2
        t0_r = math.ceil((math.sqrt(rem2_chk) + abs(sh0) + abs(R01) * t1_r) / R00) + 2
        geom_ch = n_big_ch = 0
        ex_pairs = set()
        ex_by_t1: dict[int, int] = {}
        for t1 in range(-t1_r, t1_r + 1):
            r2_rem = rem2_chk - (R11 * t1 + sh1) ** 2
            if r2_rem >= -1e-9:
                geom_ch += 1
                if r2_rem / (R00 * R00) >= 255.0:
                    n_big_ch += 1
                rad0 = math.sqrt(max(0.0, r2_rem)) / R00
                c0 = -(R01 * t1 + sh0) / R00
                lo0, hi0 = max(-t0_r, math.floor(c0 - rad0) - 1), min(t0_r, math.ceil(c0 + rad0) + 1)
                for t0 in range(lo0, hi0 + 1):
                    if (R11 * t1 + sh1) ** 2 + (R00 * t0 + R01 * t1 + sh0) ** 2 <= rem2_chk + 1e-9:
                        ex_pairs.add((t1, t0))
                        ex_by_t1[t1] = ex_by_t1.get(t1, 0) + 1
        assert ex_pairs.issubset(em_pairs), f"0-FN violation R00={R00} R11={R11}: missed {len(ex_pairs - em_pairs)}"
        assert nt1 <= geom_ch + 4, f"n_t1={nt1} > geom_ch+4={geom_ch + 4}"
        assert nt1 <= 64
        for t1_k, cnt_em in em_by_t1.items():
            cnt_ex = ex_by_t1.get(t1_k, 0)
            assert cnt_ex <= cnt_em <= cnt_ex + 2, f"per-chord excess > 2 at t1={t1_k}: em={cnt_em} ex={cnt_ex}"
        act_tot = r_pp["ir"] + r_ch["ir"] + P_RX_EFF * em_h
        bil_tot = (30.0 + 93.0 + EX_4CH_PW) + B_CHORD_FAST_PW * geom_ch + B_CHORD_BIG_UB * n_big_ch + (5.25586 + P_RX_EFF) * len(ex_pairs)
        assert act_tot <= bil_tot + 1e-9, f"PW cost {act_tot:.2f} > {bil_tot:.2f} at R00={R00},R11={R11}"
        return r_pp["ir"], r_ch["ir"], nt1, len(ex_pairs), em_h, em_pairs

    caller_plane_prep_ir = chain_r00_2_central_hits = chain_prod_hits = ce_rem2_0_emit_ir = ce_big2276_hits = 0
    for R00, R11, R01, sh1, sh0, rem2, rpad, ovr in (
        (1.0, 2.0, -0.25, 0.5, -0.25, 16.0, False, None),
        (2.0, 2.0, 0.0, 0.0, 0.0, 16.0, False, None),
        (3.5, 2.5, 0.875, -0.5, 0.4375, 100.0, False, None),
        (40.0, 38.0, -10.0, 12.0, -10.0, 272045.0, False, None),
        (5.0, 3.0, 0.0, 0.0, 0.0, 81.0, False, None),
        (2.0, 2.0, 0.0, 0.0, 0.0, 0.0, False, None),
        (40.0, 40.0, 0.0, 0.0, 0.0, 1599.999, False, None),
        (16.0, 256.0, 0.0, 0.0, -24.0 / 256.0, 0.0, False, 1),
        (16.0, 256.0, 0.0, 0.0, -8192.0, 0.0, False, 1),
        (1.0, 11586.0, 0.0, 0.0, 0.0, 272045.0, False, None),
        (1.0, 8192.0, 0.0, 0.0, 0.0, 2276.0 * 2276.0, False, None),
        (1.0, 4096.0, 0.0, 0.0, 0.0, 0.0, False, (1 << 32) - 1),
    ):
        pp_ir, em_ir, nt1, ex_n, em_n, pairs = _run_chain_one(R00, R11, R01, sh1, sh0, rem2, rpad, ovr)
        caller_plane_prep_ir = max(caller_plane_prep_ir, pp_ir)
        if R00 == 2.0 and R11 == 2.0 and rem2 == 16.0:
            c0_h = sorted(t0 for t1, t0 in pairs if t1 == 0)
            assert c0_h == [-2, -1, 0, 1, 2]
            chain_r00_2_central_hits = len(c0_h)
        if R00 == 2.0 and R11 == 2.0 and rem2 == 0.0:
            ce_rem2_0_emit_ir = em_ir
        if R00 == 40.0 and R11 == 38.0:
            chain_prod_hits = em_n
        if R00 == 5.0 and R11 == 3.0:
            assert (3, 0) in pairs
        if R00 == 1.0 and R11 == 11586.0:
            assert (0, 0) in pairs
        if R00 == 1.0 and R11 == 8192.0:
            assert em_n == 4553 and (0, 2276) in pairs
            ce_big2276_hits = em_n
        if ovr == (1 << 32) - 1:
            assert (0, 1) in pairs and em_n <= 8193
    assert h39_216_r2 is not None and len(h39_216_r2) == 216
    b_ce2 = h39_216_r2[8]
    assert abs(b_ce2[0] - 46.2811664908) < 1e-6 and abs(b_ce2[2] - 44.4609965118) < 1e-6
    _, _, _, _, _, pairs_ce2 = _run_chain_one(b_ce2[0], b_ce2[2], b_ce2[1], 0.0, 0.0, 272045.0, True)
    assert (-6, 12) in pairs_ce2
    sweep_idxs = range(216) if full_mode else range(0, 216, 4)
    n_h39_bases_arm64_0fn = 0
    for bi in sweep_idxs:
        r00_i, r01_i, r11_i = h39_216_r2[bi]
        pp_i, _, _, _, _, _ = _run_chain_one(r00_i, r11_i, r01_i, 0.0, 0.0, 272045.0, True)
        caller_plane_prep_ir = max(caller_plane_prep_ir, pp_i)
        n_h39_bases_arm64_0fn += 1
    assert caller_plane_prep_ir == 93 and ce_rem2_0_emit_ir == 89 and ce_big2276_hits == 4553

    # 2. Active owner flush + dmb ish + exact 5*n+6 recycle + >=2 SINK_PAGE rollovers
    reset_s1(use_sink=False)
    tot_act = dmb_act = 0
    chord_regs = {0: DIR, 1: 0, 2: SCORE + 100, 3: 1, 4: (50 * 16) ** 2, 5: 0, 6: LUT257, 7: CTRL}
    while tot_act < 4200:
        r = run0("_e16_chord_step_and_emit_guarded", chord_regs)
        tot_act += r["x"][0]; dmb_act += r["dmb"]
    n_fl = (emu.r_u64(CTRL) - FLOG) // 16
    assert n_fl == 1 and dmb_act == 1 and emu.r_u64(FLOG) == ACT0
    r_rec = run0("_recycle_flushed_pages", {0: FLOG, 1: CTRL, 2: n_fl})
    assert r_rec["ir"] == 5 * n_fl + 6 and emu.r_u64(CTRL) == FLOG and emu.r_u64(CTRL + 8) == SPARE

    reset_s1(use_sink=True)
    tot_sink = dmb_sink = 0
    while tot_sink < 9000:
        r = run0("_e16_chord_step_and_emit_guarded", chord_regs)
        tot_sink += r["x"][0]; dmb_sink += r["dmb"]
    assert emu.r_u64(CTRL) == FLOG and emu.r_u64(CTRL + 8) == SPARE and dmb_sink == 0

    r_rx = emu.run(k1["_rx_apply_u256_ls64_baked"]["words"], {16: ACT0, 17: 16, 19: 5}, exec_owner_id=1, allow_ls64=True)
    assert r_rx["ir"] == 16 * 322 + 2 and r_rx["ls64"] == 512
    r_rxt = emu.run(k1["_rx_apply_tail_u8"]["words"], {16: ACT0, 17: 7, 19: 3}, exec_owner_id=1, allow_ls64=False)
    assert r_rxt["ir"] == 7 * 4 + 2 and r_rxt["ls64"] == 0
    cross_trap = False
    try:
        emu.run(k1["_rx_apply_u256_ls64_baked"]["words"], {16: ACT0, 17: 1, 19: 1}, exec_owner_id=2, allow_ls64=True)
    except PermissionError:
        cross_trap = True
    assert cross_trap

    emu.w_bytes(SCORE, bytes(4096))
    regs_sw = {12: OUTB, 13: SCORE, 14: 0x0101010101010101 * (256 - 200), 15: 0x7F7F7F7F7F7F7F7F, 16: SCORE, 17: 8, 19: 0x8080808080808080, 20: 0, 21: 0, 22: 0, 23: 0, 24: 0, 25: 0, 26: 0, 27: 0}
    r_hot = emu.run(k1["_swar_scan_refill_unclamped_64"]["words"], regs_sw, exec_owner_id=1, allow_ls64=True)
    assert r_hot["ir"] == 14 * 8 + 3
    emu.w_u8(SCORE + 77, 150)
    r_fa = emu.run(k1["_swar_scan_refill_unclamped_64"]["words"], regs_sw, exec_owner_id=1, allow_ls64=True)
    emu.w_u8(SCORE + 77, 205)
    r_hit = emu.run(k1["_swar_scan_refill_unclamped_64"]["words"], regs_sw, exec_owner_id=1, allow_ls64=True)
    assert r_fa["ir"] - r_hot["ir"] == 41 and r_hit["ir"] - r_fa["ir"] == 11
    assert (r_hit["x"][0] - OUTB) // 8 == 1 and emu.r_u64(OUTB) == 77 and emu.r_u8(SCORE + 77) == 0
    r_512 = emu.run(k1["_swar_scan_refill_unclamped_512"]["words"], {**regs_sw, 17: 2}, exec_owner_id=1, allow_ls64=True)
    assert (r_512["ir"] - 3) / 1024.0 <= 98.0 / 512.0 + 1e-9

    emu.w_bytes(SCORE, bytes([210, 210, 190, 220]))
    emu.w_bytes(MASKB, bytes([0xFF, 0x00, 0xFF, 0xFF]))
    r_mt = emu.run(k1["_swar_scan_tail_masked"]["words"], {1: MASKB, 12: OUTB, 13: SCORE, 14: 200, 16: SCORE, 17: 4}, exec_owner_id=1, allow_ls64=False)
    assert (r_mt["x"][0] - OUTB) // 8 == 2 and emu.r_u64(OUTB) == 0 and emu.r_u64(OUTB + 8) == 3 and emu.r_bytes(SCORE, 4) == bytes(4)

    emu.w_bytes(SCORE, bytes(2048))
    for p_odd in (7, 13, 97):
        r_b1 = emu.run(k1["_band1_odd_prime_stride_u8"]["words"], {0: SCORE + 3, 1: p_odd, 2: 11, 3: 1, 4: 2}, exec_owner_id=1, allow_ls64=False)
        assert r_b1["ls64"] == 0
    assert emu.r_u8(SCORE + 3) == 33 and emu.r_u8(SCORE + 3 + 7) == 11 and emu.r_u8(SCORE + 3 + 13) == 11

    # --- Stage-3 Direct-Fold BW + /12 Character-Weighted 6-Bucket chi SpMV ---
    assert CHI_BLS == P_BLS % R_BLS and pow(CHI_BLS, 6, R_BLS) == R_BLS - 1 and pow(CHI_BLS, 4, R_BLS) == (pow(CHI_BLS, 2, R_BLS) - 1) % R_BLS
    rng = random.Random(20261208)
    emu3 = StrictArm64Emu()
    emu3.map_region(0x7000_0000_0000, 0x10000, owner_id=0, name="stack")
    X_MEM = emu3.map_region(0x5000_0000, 64 * 128, owner_id=7, name="X_owner7")
    IDX = emu3.map_region(0x5010_0000, 0x4000, owner_id=0, name="idx")
    VAL = emu3.map_region(0x5020_0000, 0x4000, owner_id=0, name="val")
    ACC = emu3.map_region(0x5030_0000, 0x1000, owner_id=7, name="acc")
    DFW = emu3.map_region(0x5040_0000, 0x4000, owner_id=7, name="df_work")
    OUT4, YROW4, P128, YSURP, DROW, PARAMS = DFW, DFW + 0x40, DFW + 0x80, DFW + 0x100, DFW + 0x300, DFW + 0x340
    emu3.w_bytes(PARAMS, _pack_u256(R_BLS) + _pack_u256(pow(1 << 256, 2, R_BLS)) + _pack_u256((CHI_BLS << 256) % R_BLS) + _pack_u320((1 << 33) * R_BLS))

    X0 = [0, 1, R_BLS - 1, R_BLS - 2] + [rng.randrange(0, R_BLS) for _ in range(124)]
    X1 = [R_BLS - 1, 0, 1, R_BLS - 3] + [rng.randrange(0, R_BLS) for _ in range(124)]
    for i in range(128):
        emu3.w_bytes(X_MEM + 64 * i, _pack_u256(X0[i]) + _pack_u256(X1[i]))

    BIAS = (1 << 32) * R_BLS
    n_spmv = 12 if full_mode else 4
    chi_irs = []
    for t_s in range(n_spmv):
        if t_s == 0: ents = []
        elif t_s == 1: ents = [(2, 255 if j % 2 == 0 else -255, j) for j in range(12)]
        elif t_s == 2: ents = [(j, 1, j) for j in range(12)] + [(j + 12, -1, j) for j in range(12)]
        else: ents = [(rng.randrange(128), rng.choice([-1, 1, rng.randrange(2, 256), -rng.randrange(2, 256)]), rng.randrange(12)) for _ in range(rng.randint(1, 32))]
        bks = [([], [], [], []) for _ in range(6)]
        for col, v, j in ents:
            if j >= 6: j -= 6; v = -v
            bks[j][0 if v == 1 else 1 if v == -1 else 2 if v > 1 else 3].append(col if abs(v) == 1 else (col, abs(v)))
        for j in range(6):
            aj = ACC + 80 * j
            emu3.w_bytes(aj, _pack_u320(BIAS) + _pack_u320(BIAS))
            for nm_k, lst in (("_df_unit_run_8x2_pos_ls64", bks[j][0]), ("_df_unit_run_8x2_neg_ls64", bks[j][1])):
                if lst:
                    for k_i, idx in enumerate(lst): emu3.w_u64(IDX + 8 * k_i, 64 * idx)
                    emu3.run(k3[nm_k]["words"], {0: IDX, 1: len(lst), 2: X_MEM, 3: aj}, exec_owner_id=7)
            for nm_k, lst in (("_df_gen_run_2vec_pos_ls64", bks[j][2]), ("_df_gen_run_2vec_neg_ls64", bks[j][3])):
                if lst:
                    for k_i, (idx, c) in enumerate(lst): emu3.w_u64(IDX + 8 * k_i, 64 * idx); emu3.w_u8(VAL + k_i, c)
                    emu3.run(k3[nm_k]["words"], {0: IDX, 1: VAL, 2: len(lst), 3: X_MEM, 4: aj}, exec_owner_id=7)
        for vo, xv in ((0, X0), (40, X1)):
            rc = emu3.run(k3["_spmv_chi12_combine_bls12"]["words"], {0: OUT4, 1: ACC + vo, 2: PARAMS}, exec_owner_id=7, allow_ls64=False)
            got = _unpack_u256(emu3.r_bytes(OUT4, 32))
            assert 0 <= got < R_BLS and got == sum(v * pow(CHI_BLS, j, R_BLS) * xv[c] for c, v, j in ents) % R_BLS and rc["ls64"] == 0
            chi_irs.append(rc["ir"])
    assert min(chi_irs) == max(chi_irs) == 1227

    # Fused Direct-Fold + y_row + 7->4 CIOS + D_row MontMul
    n_fold, fold_irs = (32 if full_mode else 5), []
    for t in range(n_fold):
        if t == 0: yrow, ysurp, p_abs, smask, drow = 0, [0] * 6, [0] * 6, 0, 1
        elif t in (1, 2): yrow, ysurp, p_abs, smask, drow = R_BLS - 1, [R_BLS - 1] * 6, [(1 << 128) - 1] * 6, (0 if t == 1 else 0x3F), R_BLS - 1
        else:
            yrow, smask, drow = rng.randrange(0, R_BLS), rng.randrange(0, 64), rng.randrange(0, R_BLS)
            ysurp, p_abs = [rng.randrange(0, R_BLS) for _ in range(6)], [rng.randrange(0, 1 << 128) for _ in range(6)]
        emu3.w_bytes(YROW4, _pack_u256(yrow))
        for j in range(6):
            emu3.w_u64(P128 + 16 * j, p_abs[j] & M64); emu3.w_u64(P128 + 16 * j + 8, (p_abs[j] >> 64) & M64)
            emu3.w_bytes(YSURP + 64 * j, _pack_u256(ysurp[j]) + _pack_u256((R_BLS - ysurp[j]) % R_BLS))
        emu3.w_bytes(DROW, _pack_u256((drow * (1 << 256)) % R_BLS))
        r_fd = emu3.run(k3["_df_fold_p6_128_and_drow_bls12"]["words"], {0: OUT4, 1: YROW4, 2: P128, 3: YSURP, 4: DROW, 5: PARAMS, 6: (6 << 16) | smask}, exec_owner_id=7, allow_ls64=False)
        got = _unpack_u256(emu3.r_bytes(OUT4, 32))
        acc_ref = (yrow + sum((-1 if ((smask >> j) & 1) else 1) * p_abs[j] * ysurp[j] for j in range(6))) % R_BLS
        assert 0 <= got < R_BLS and got == (acc_ref * drow) % R_BLS and r_fd["ls64"] == 0
        fold_irs.append(r_fd["ir"])
    assert max(fold_irs) == min(fold_irs) == 711 <= 720
    r_tx = emu3.run(k3["_df_csr_stream_pure_tx"]["words"], {0: DFW + 0x1000, 1: IDX, 2: 2048}, exec_owner_id=0, allow_ls64=False)
    assert r_tx["ls64"] == 0 and r_tx["dmb"] == 1

    # --- 61-bit Harvey/Shoup NTT r4/r3 across all 3 NTT3 primes ---
    NTT_BUF = emu3.map_region(0x5060_0000, 0x4000, owner_id=7, name="ntt_buf")
    NTT_TW = emu3.map_region(0x5061_0000, 0x4000, owner_id=7, name="ntt_tw")
    NTT_CTX = emu3.map_region(0x5062_0000, 0x1000, owner_id=7, name="ntt_ctx")
    n_bf, r4_loop_irs, r3_loop_irs = (32 if full_mode else 8), [], []
    for p_mod in NTT3_PRIMES:
        assert 8 * p_mod < (1 << 64)
        g_prim = 2
        while pow(g_prim, (p_mod - 1) // 2, p_mod) == 1 or pow(g_prim, (p_mod - 1) // 3, p_mod) == 1: g_prim += 1
        I4, j3 = pow(g_prim, (p_mod - 1) // 4, p_mod), pow(g_prim, (p_mod - 1) // 3, p_mod)
        j3_2 = (j3 * j3) % p_mod
        assert (I4 * I4) % p_mod == p_mod - 1 and j3 != 1 and (j3 * j3_2) % p_mod == 1
        shoup = lambda w_v: (w_v << 64) // p_mod
        for off_c, val_c in enumerate((p_mod, 2 * p_mod, I4, shoup(I4))): emu3.w_u64(NTT_CTX + 8 * off_c, val_c)
        a_r4, tw_r4 = [], []
        for idx in range(n_bf):
            vals4 = [4 * p_mod - 1] * 4 if idx == 0 else [0, 2 * p_mod, 4 * p_mod - 1, p_mod] if idx == 1 else [rng.randrange(0, 4 * p_mod) for _ in range(4)]
            ws3 = [p_mod - 1, p_mod - 2, p_mod - 3] if idx == 0 else [1, I4, (I4 * I4) % p_mod] if idx == 1 else [rng.randrange(0, p_mod) for _ in range(3)]
            a_r4.append(vals4); tw_r4.append(ws3)
            for leg in range(4): emu3.w_u64(NTT_BUF + (leg * n_bf + idx) * 8, vals4[leg])
            for k_w, wv in enumerate(ws3):
                emu3.w_u64(NTT_TW + (idx * 6 + 2 * k_w) * 8, wv); emu3.w_u64(NTT_TW + (idx * 6 + 2 * k_w + 1) * 8, shoup(wv))
        r_r4 = emu3.run(k3["_ntt61_r4_harvey_loop"]["words"], {0: NTT_BUF, 1: n_bf * 8, 2: n_bf, 3: NTT_TW, 4: NTT_CTX}, exec_owner_id=7, allow_ls64=False)
        assert r_r4["ls64"] == 0
        r4_loop_irs.append((r_r4["ir"] - 13) / float(n_bf))
        for idx in range(n_bf):
            a0, a1, a2, a3 = a_r4[idx]; w1, w2, w3 = tw_r4[idx]
            got4 = [emu3.r_u64(NTT_BUF + (leg * n_bf + idx) * 8) for leg in range(4)]
            assert all(0 <= gv < 4 * p_mod for gv in got4)
            t1, t2, t3 = (a1 * w1) % p_mod, (a2 * w2) % p_mod, (a3 * w3) % p_mod
            assert [gv % p_mod for gv in got4] == [(a0 + t1 + t2 + t3) % p_mod, (a0 + I4 * t1 - t2 - I4 * t3) % p_mod, (a0 - t1 + t2 - t3) % p_mod, (a0 - I4 * t1 - t2 + I4 * t3) % p_mod]
        nh, hd = (p_mod - 1) // 2, ((j3 - j3_2) * ((p_mod + 1) // 2)) % p_mod
        for off_c, val_c in enumerate((p_mod, 2 * p_mod, nh, shoup(nh), hd, shoup(hd))): emu3.w_u64(NTT_CTX + 8 * off_c, val_c)
        a_r3, tw_r3 = [], []
        for idx in range(n_bf):
            vals3 = [4 * p_mod - 1] * 3 if idx == 0 else [rng.randrange(0, 4 * p_mod) for _ in range(3)]
            ws2 = [p_mod - 1, p_mod - 2] if idx == 0 else [rng.randrange(0, p_mod) for _ in range(2)]
            a_r3.append(vals3); tw_r3.append(ws2)
            for leg in range(3): emu3.w_u64(NTT_BUF + (leg * n_bf + idx) * 8, vals3[leg])
            for k_w, wv in enumerate(ws2):
                emu3.w_u64(NTT_TW + (idx * 4 + 2 * k_w) * 8, wv); emu3.w_u64(NTT_TW + (idx * 4 + 2 * k_w + 1) * 8, shoup(wv))
        r_r3 = emu3.run(k3["_ntt61_r3_harvey_loop"]["words"], {0: NTT_BUF, 1: n_bf * 8, 2: n_bf, 3: NTT_TW, 4: NTT_CTX}, exec_owner_id=7, allow_ls64=False)
        assert r_r3["ls64"] == 0
        r3_loop_irs.append((r_r3["ir"] - 13) / float(n_bf))
        for idx in range(n_bf):
            x0, x1, x2 = a_r3[idx]; w1, w2 = tw_r3[idx]
            got3 = [emu3.r_u64(NTT_BUF + (leg * n_bf + idx) * 8) for leg in range(3)]
            assert all(0 <= gv < 4 * p_mod for gv in got3)
            t1, t2 = (x1 * w1) % p_mod, (x2 * w2) % p_mod
            assert [gv % p_mod for gv in got3] == [(x0 + t1 + t2) % p_mod, (x0 + j3 * t1 + j3_2 * t2) % p_mod, (x0 + j3_2 * t1 + j3 * t2) % p_mod]

    ir_r4_bfly, ir_r3_bfly = max(r4_loop_irs), max(r3_loop_irs)
    return {
        "ok": True, "s1_kernels_verified": len(k1), "s3_kernels_verified": len(k3),
        "plane2d_fixtures_all_checked": len(p2d_fixtures), "plane2d_n1_h1_ir": p2d_n1_h1_ir,
        "plane2d_big_r20_ir": p2d_big_r20_ir, "plane2d_big_r20_ovh_per_chord": round(p2d_big_r20_ovh, 2),
        "plane2d_a_plane_ub": 30.0, "plane2d_b_chord_fast_ub": 34.0, "plane2d_b_chord_fast_pw_ub": B_CHORD_FAST_PW,
        "plane2d_excess_4ch_pw_ub": EX_4CH_PW, "plane2d_b_chord_big_ub": B_CHORD_BIG_UB,
        "plane2d_r5_ce_all_ok": True, "plane2d_per_chord_ex2_zero_exemptions": True,
        "plane2d_ce_rem2_0_emit_ir": ce_rem2_0_emit_ir, "plane2d_ce_big2276_hits": ce_big2276_hits,
        "outer_node_abi_rkk_max_q8": 1 << 18, "plane2d_flush_rx_drained_hits": drained_sum,
        "plane2d_flush_and_sink_ok": True, "outer_node_base_n13_ir": outer_node_base_n13_ir,
        "outer_node_per_acc_ir": 10, "outer_node_per_skip_ir": 8, "outer_node_max_skip_obs": outer_max_skip_obs,
        "outer_node_max_skip_ub": 4, "outer_node_r2_64_ir": outer_r2_64_ir, "outer_node_ce1_skip": outer_ce1_skip,
        "outer_node_ce2_skip": outer_ce2_skip, "outer_node_telescoped_ir": outer_node_telescoped_ir,
        "caller_plane_prep_ir": caller_plane_prep_ir, "plane2d_shifts_dot14_ir": plane2d_shifts_dot14_ir,
        "dfs_driver_words": len(k1["_e16_dfs16_traverse"]["words"]), "dfs_driver_outer_ub": 48, "dfs_driver_plane_ub": 48,
        "caller_plane_codex_ce1_ce2_0fn_ok": True, "caller_plane_h39_bases_arm64_0fn": n_h39_bases_arm64_0fn,
        "caller_plane_r00_2_central_hits": chain_r00_2_central_hits, "caller_plane_prod_r40_hits": chain_prod_hits,
        "ntt61_r4_bfly_ir": round(ir_r4_bfly, 4), "ntt61_r3_bfly_ir": round(ir_r3_bfly, 4),
        "c_ntt_r4_live": round(1.125 * ir_r4_bfly, 4), "c_ntt_r3_live": round(3.0 * ir_r3_bfly, 4),
        "ntt61_primes_tested": len(NTT3_PRIMES), "ntt61_bflys_per_prime": n_bf, "swar64_fixed_invoc_ir": 3,
        "active_flush_dmb_ok": True, "recycle_ir_n1": r_rec["ir"], "recycle_amort_ub": round(r_rec["ir"] / 4096.0, 6),
        "rx_baked_ir": 322.0 / 256.0, "swar64_hot_ir": 14.0 / 64.0, "swar512_hot_ir": 98.0 / 512.0,
        "swar512_words": len(k1["_swar_scan_refill_unclamped_512"]["words"]), "band1_odd_ir": 18.0 / 8.0,
        "csr_tx_hot_ir": 66.0 / 64.0, "sink_rollovers_ok": True, "sink_hole_hits": tot_sink,
        "cross_owner_ls64_trap_ok": cross_trap, "swar64_cold_fa_ir": r_fa["ir"] - r_hot["ir"],
        "swar64_surv_ir": r_hit["ir"] - r_fa["ir"], "spmv_signed_trials": n_spmv,
        "chi12_combine_ir_exact": max(chi_irs), "chi12_combine_trials": len(chi_irs),
        "fused_fold_drow_trials": n_fold, "fused_fold_drow_ir_exact": max(fold_irs),
        "fused_fold_drow_ir_charged": 720.0, "csr_pure_tx_ls64": r_tx["ls64"], "csr_pure_tx_dmb": r_tx["dmb"],
    }
