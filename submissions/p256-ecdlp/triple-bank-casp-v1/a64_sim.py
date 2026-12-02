#!/usr/bin/env python3
"""Exact scalar AArch64 (ARMv8.7-A + FEAT_LS64 + FEAT_LSE + DC ZVA) simulator with
passive banked-aperture route latches and direct G->H CASP/LDADD home memory."""
from __future__ import annotations
import re
from typing import Callable

MASK64 = (1 << 64) - 1
MASK32 = (1 << 32) - 1
GP_REGS = {f"x{i}" for i in range(31)} | {"sp", "xzr"}
W_REGS = {f"w{i}" for i in range(31)} | {"wzr"}

def _reg_num(r: str) -> int:
    if r in ("xzr", "wzr"):
        return 31
    if r == "sp":
        return 31
    return int(r[1:])

def _parse_imm(tok: str) -> int:
    t = tok.strip()
    if t.startswith("#"):
        t = t[1:].strip()
    return int(t, 0)

def _split_ops(s: str) -> list[str]:
    out, cur, depth = [], [], 0
    for ch in s:
        if ch == "[":
            depth += 1
            cur.append(ch)
        elif ch == "]":
            depth -= 1
            cur.append(ch)
        elif ch == "," and depth == 0:
            out.append("".join(cur).strip())
            cur = []
        else:
            cur.append(ch)
    if cur:
        out.append("".join(cur).strip())
    return out

class BankedMemory:
    """Memory model supporting normal flat RAM, 256B DC ZVA, per-FAM 64-bit route latches,
    read-only passive table-bank apertures (64B lines via LD64B), and direct home apertures
    (128-bit home latch + HH_INLINE CASP + R2_OVERFLOW LDADD)."""
    def __init__(self):
        self.mem: dict[int, int] = {}
        self.latches: dict[int, int] = {}          # latch_addr -> 64-bit value
        self.bank_resolver: Callable[[int, dict[int, int]], list[int] | None] | None = None
        self.home_latch_addr: int = -1             # base of 16-byte home latch (L2, L1)
        self.home_inline_base: int = -1
        self.home_inline_end: int = -1
        self.home_ovf_cur_addr: int = -1
        self.home_ovf_base: int = -1
        self.home_ovf_end: int = -1
        self.home_resolver: Callable[[int, int, str, int, list[int]], list[int]] | None = None
        self.zva_bytes: int = 256
        self.zva_count: int = 0
        self.ls64_reads: int = 0
        self.ls64_writes: int = 0
        self.casp_count: int = 0
        self.casp_wins: int = 0
        self.ldadd_count: int = 0
        self.latch_writes: int = 0
        self.rndr_queue: list[int | None] = []
        self.rndr_calls: int = 0

    def load64(self, addr: int) -> int:
        assert 0 <= addr < (1 << 64) and (addr & 7) == 0, f"bad load64 addr {addr:#x}"
        if self.home_resolver is not None and self.home_inline_base <= addr < self.home_inline_end:
            return self.home_resolver(self.latches.get(self.home_latch_addr, 0),
                                      self.latches.get(self.home_latch_addr + 8, 0),
                                      "load64", addr, [])[0]
        if self.home_resolver is not None and (addr == self.home_ovf_cur_addr or self.home_ovf_base <= addr < self.home_ovf_end):
            return self.home_resolver(self.latches.get(self.home_latch_addr, 0),
                                      self.latches.get(self.home_latch_addr + 8, 0),
                                      "load64", addr, [])[0]
        return self.mem.get(addr, 0) & MASK64

    def store64(self, addr: int, val: int) -> None:
        assert 0 <= addr < (1 << 64) and (addr & 7) == 0, f"bad store64 addr {addr:#x}"
        val &= MASK64
        if addr in self.latches:
            self.latches[addr] = val
            self.latch_writes += 1
            return
        if self.home_latch_addr != -1 and addr in (self.home_latch_addr, self.home_latch_addr + 8):
            self.latches[addr] = val
            self.latch_writes += 1
            return
        if self.home_resolver is not None and (self.home_inline_base <= addr < self.home_inline_end or
                                               self.home_ovf_base <= addr < self.home_ovf_end or
                                               addr == self.home_ovf_cur_addr):
            self.home_resolver(self.latches.get(self.home_latch_addr, 0),
                               self.latches.get(self.home_latch_addr + 8, 0),
                               "store64", addr, [val])
            return
        self.mem[addr] = val

    def load64b(self, addr: int) -> list[int]:
        assert 0 <= addr < (1 << 64) and (addr & 63) == 0, f"unaligned ld64b addr {addr:#x}"
        self.ls64_reads += 1
        if self.bank_resolver is not None:
            res = self.bank_resolver(addr, self.latches)
            if res is not None:
                assert len(res) == 8
                return [w & MASK64 for w in res]
        return [self.load64(addr + 8 * k) for k in range(8)]

    def store64b(self, addr: int, words: list[int]) -> None:
        assert 0 <= addr < (1 << 64) and (addr & 63) == 0, f"unaligned st64b addr {addr:#x}"
        assert len(words) == 8
        self.ls64_writes += 1
        for k in range(8):
            self.store64(addr + 8 * k, words[k])

    def casp128(self, addr: int, exp0: int, exp1: int, new0: int, new1: int) -> tuple[int, int]:
        assert 0 <= addr < (1 << 64) and (addr & 15) == 0, f"unaligned casp addr {addr:#x}"
        self.casp_count += 1
        if self.home_resolver is not None and self.home_inline_base <= addr < self.home_inline_end:
            old0, old1 = self.home_resolver(self.latches.get(self.home_latch_addr, 0),
                                            self.latches.get(self.home_latch_addr + 8, 0),
                                            "casp", addr, [exp0 & MASK64, exp1 & MASK64, new0 & MASK64, new1 & MASK64])
            if old0 == (exp0 & MASK64) and old1 == (exp1 & MASK64):
                self.casp_wins += 1
            return old0, old1
        old0, old1 = self.load64(addr), self.load64(addr + 8)
        if old0 == (exp0 & MASK64) and old1 == (exp1 & MASK64):
            self.store64(addr, new0)
            self.store64(addr + 8, new1)
            self.casp_wins += 1
        return old0, old1

    def ldadd64(self, addr: int, delta: int) -> int:
        assert 0 <= addr < (1 << 64) and (addr & 7) == 0, f"unaligned ldadd addr {addr:#x}"
        self.ldadd_count += 1
        if self.home_resolver is not None and addr == self.home_ovf_cur_addr:
            return self.home_resolver(self.latches.get(self.home_latch_addr, 0),
                                      self.latches.get(self.home_latch_addr + 8, 0),
                                      "ldadd", addr, [delta & MASK64])[0]
        old = self.load64(addr)
        self.store64(addr, (old + delta) & MASK64)
        return old

    def dc_zva(self, addr: int) -> None:
        base = addr & ~(self.zva_bytes - 1)
        assert 0 <= base < (1 << 64)
        self.zva_count += 1
        for off in range(0, self.zva_bytes, 8):
            self.store64(base + off, 0)

class AArch64Sim:
    """Instruction-exact AArch64 simulator for scalar integer + LS64 + LSE + DC ZVA."""
    def __init__(self, asm_text: str):
        self.labels: dict[str, int] = {}
        self.insns: list[tuple[str, list[str], int]] = []
        self._parse(asm_text)

    def _parse(self, asm_text: str) -> None:
        for lineno, raw in enumerate(asm_text.splitlines(), 1):
            line = re.sub(r"//.*", "", raw).strip()
            if not line or line.startswith("."):
                continue
            while ":" in line:
                lbl, rest = line.split(":", 1)
                lbl = lbl.strip()
                if not lbl or any(c.isspace() for c in lbl):
                    break
                assert lbl not in self.labels, f"duplicate label {lbl} at line {lineno}"
                self.labels[lbl] = len(self.insns)
                line = rest.strip()
            if not line:
                continue
            parts = line.split(None, 1)
            mnem = parts[0].lower()
            ops = _split_ops(parts[1]) if len(parts) > 1 else []
            self.insns.append((mnem, ops, lineno))

    def run(self, entry: str, regs_init: dict[str, int], mem: BankedMemory,
            max_steps: int = 5_000_000) -> dict:
        regs = {f"x{i}": 0 for i in range(31)}
        regs["sp"] = 0x7FFF_0000_0000
        RET_SENTINEL = 0xFFFF_FFFF_FFFF_FFF0
        regs["x30"] = RET_SENTINEL
        for k, v in regs_init.items():
            assert k in regs, f"unknown reg {k}"
            regs[k] = v & MASK64

        N = Z = C = V = 0
        pc = self.labels[entry]
        steps = 0
        branch_counts: dict[str, int] = {}

        def getr(r: str) -> int:
            if r == "xzr":
                return 0
            if r == "wzr":
                return 0
            if r.startswith("w"):
                return regs["x" + r[1:]] & MASK32
            return regs[r] & MASK64

        def setr(r: str, val: int) -> None:
            if r in ("xzr", "wzr"):
                return
            if r.startswith("w"):
                regs["x" + r[1:]] = val & MASK32
            else:
                regs[r] = val & MASK64

        def parse_mem(op_list: list[str], idx: int):
            expr = op_list[idx]
            post_inc = 0
            pre_inc = False
            if expr.endswith("!"):
                pre_inc = True
                expr = expr[:-1]
            if idx + 1 < len(op_list):
                post_inc = _parse_imm(op_list[idx + 1])
            assert expr.startswith("[") and expr.endswith("]"), f"bad mem {expr}"
            inner = _split_ops(expr[1:-1])
            base_reg = inner[0]
            base_val = getr(base_reg)
            off = 0
            if len(inner) == 2:
                off = _parse_imm(inner[1]) if inner[1].startswith("#") else getr(inner[1])
            elif len(inner) == 3:
                sh_parts = inner[2].split()
                assert sh_parts[0].lower() == "lsl"
                off = (getr(inner[1]) << _parse_imm(sh_parts[1])) & MASK64
            if pre_inc:
                addr = (base_val + off) & MASK64
                setr(base_reg, addr)
                return addr
            addr = (base_val + off) & MASK64
            if post_inc != 0:
                setr(base_reg, (base_val + post_inc) & MASK64)
            return addr

        def rhs_val(ops: list[str], idx: int) -> int:
            tok = ops[idx]
            if tok.startswith("#"):
                v = _parse_imm(tok)
                if idx + 1 < len(ops):
                    sp = ops[idx + 1].split()
                    assert sp[0].lower() == "lsl"
                    v = (v << _parse_imm(sp[1])) & MASK64
                return v
            v = getr(tok)
            if idx + 1 < len(ops):
                sp = ops[idx + 1].split()
                sh_op = sp[0].lower()
                amt = _parse_imm(sp[1])
                if sh_op == "lsl":
                    v = (v << amt) & MASK64
                elif sh_op == "lsr":
                    v = (v >> amt) & MASK64
                else:
                    raise ValueError(f"unsupported shift {ops[idx+1]}")
            return v

        def set_add_flags(a: int, b: int, cin: int) -> int:
            nonlocal N, Z, C, V
            s = a + b + cin
            res = s & MASK64
            N = (res >> 63) & 1
            Z = 1 if res == 0 else 0
            C = 1 if s > MASK64 else 0
            sa, sb, sr = (a >> 63) & 1, (b >> 63) & 1, (res >> 63) & 1
            V = 1 if (sa == sb and sr != sa) else 0
            return res

        def set_sub_flags(a: int, b: int, cin: int) -> int:
            return set_add_flags(a, (~b) & MASK64, cin)

        def cond_ok(cc: str) -> bool:
            if cc == "eq": return Z == 1
            if cc == "ne": return Z == 0
            if cc in ("cs", "hs"): return C == 1
            if cc in ("cc", "lo"): return C == 0
            if cc == "hi": return C == 1 and Z == 0
            if cc == "ls": return C == 0 or Z == 1
            raise ValueError(f"unknown cond {cc}")

        n_insns = len(self.insns)
        while True:
            if pc == RET_SENTINEL:
                break
            assert 0 <= pc < n_insns, f"bad pc {pc}"
            steps += 1
            assert steps <= max_steps, f"exceeded max_steps {max_steps}"
            mnem, ops, lineno = self.insns[pc]
            npc = pc + 1

            if mnem == "add":
                setr(ops[0], (getr(ops[1]) + rhs_val(ops, 2)) & MASK64)
            elif mnem == "adds":
                setr(ops[0], set_add_flags(getr(ops[1]), rhs_val(ops, 2), 0))
            elif mnem == "adc":
                setr(ops[0], (getr(ops[1]) + getr(ops[2]) + C) & MASK64)
            elif mnem == "adcs":
                setr(ops[0], set_add_flags(getr(ops[1]), getr(ops[2]), C))
            elif mnem == "sub":
                setr(ops[0], (getr(ops[1]) - rhs_val(ops, 2)) & MASK64)
            elif mnem == "subs":
                setr(ops[0], set_sub_flags(getr(ops[1]), rhs_val(ops, 2), 1))
            elif mnem == "sbc":
                setr(ops[0], (getr(ops[1]) + ((~getr(ops[2])) & MASK64) + C) & MASK64)
            elif mnem == "sbcs":
                setr(ops[0], set_sub_flags(getr(ops[1]), getr(ops[2]), C))
            elif mnem == "cmp":
                set_sub_flags(getr(ops[0]), rhs_val(ops, 1), 1)
            elif mnem == "and":
                setr(ops[0], getr(ops[1]) & rhs_val(ops, 2))
            elif mnem == "ands":
                res = getr(ops[1]) & rhs_val(ops, 2)
                setr(ops[0], res)
                N, Z, C, V = (res >> 63) & 1, int(res == 0), 0, 0
            elif mnem == "tst":
                res = getr(ops[0]) & rhs_val(ops, 1)
                N, Z, C, V = (res >> 63) & 1, int(res == 0), 0, 0
            elif mnem == "orr":
                setr(ops[0], getr(ops[1]) | rhs_val(ops, 2))
            elif mnem == "eor":
                setr(ops[0], getr(ops[1]) ^ rhs_val(ops, 2))
            elif mnem == "bic":
                setr(ops[0], getr(ops[1]) & ((~rhs_val(ops, 2)) & MASK64))
            elif mnem == "lsl":
                setr(ops[0], (getr(ops[1]) << (_parse_imm(ops[2]) if ops[2].startswith("#") else (getr(ops[2]) & 63))) & MASK64)
            elif mnem == "lsr":
                setr(ops[0], (getr(ops[1]) >> (_parse_imm(ops[2]) if ops[2].startswith("#") else (getr(ops[2]) & 63))) & MASK64)
            elif mnem == "extr":
                lsb = _parse_imm(ops[3])
                assert 0 <= lsb < 64
                comb = (getr(ops[1]) << 64) | getr(ops[2])
                setr(ops[0], (comb >> lsb) & MASK64)
            elif mnem == "bfi":
                lsb, width = _parse_imm(ops[2]), _parse_imm(ops[3])
                assert 0 <= lsb < 64 and 1 <= width <= 64 - lsb
                mask = ((1 << width) - 1) << lsb
                src = (getr(ops[1]) & ((1 << width) - 1)) << lsb
                setr(ops[0], (getr(ops[0]) & (~mask & MASK64)) | src)
            elif mnem == "ubfx":
                lsb, width = _parse_imm(ops[2]), _parse_imm(ops[3])
                assert 0 <= lsb < 64 and 1 <= width <= 64 - lsb
                setr(ops[0], (getr(ops[1]) >> lsb) & ((1 << width) - 1))
            elif mnem == "ubfiz":
                lsb, width = _parse_imm(ops[2]), _parse_imm(ops[3])
                assert 0 <= lsb < 64 and 1 <= width <= 64 - lsb
                setr(ops[0], ((getr(ops[1]) & ((1 << width) - 1)) << lsb) & MASK64)
            elif mnem == "mov":
                setr(ops[0], _parse_imm(ops[1]) & MASK64 if ops[1].startswith("#") else getr(ops[1]))
            elif mnem == "movz":
                imm = _parse_imm(ops[1])
                sh = _parse_imm(ops[2].split()[1]) if len(ops) > 2 else 0
                setr(ops[0], (imm << sh) & MASK64)
            elif mnem == "movn":
                imm = _parse_imm(ops[1])
                sh = _parse_imm(ops[2].split()[1]) if len(ops) > 2 else 0
                setr(ops[0], (~(imm << sh)) & MASK64)
            elif mnem == "movk":
                imm = _parse_imm(ops[1])
                sh = _parse_imm(ops[2].split()[1]) if len(ops) > 2 else 0
                mask = ~(0xFFFF << sh) & MASK64
                setr(ops[0], (getr(ops[0]) & mask) | ((imm & 0xFFFF) << sh))
            elif mnem == "cset":
                setr(ops[0], 1 if cond_ok(ops[1].lower()) else 0)
            elif mnem == "cinc":
                setr(ops[0], (getr(ops[1]) + (1 if cond_ok(ops[2].lower()) else 0)) & MASK64)
            elif mnem == "csel":
                setr(ops[0], getr(ops[1]) if cond_ok(ops[3].lower()) else getr(ops[2]))
            elif mnem == "mul":
                setr(ops[0], (getr(ops[1]) * getr(ops[2])) & MASK64)
            elif mnem == "umulh":
                setr(ops[0], ((getr(ops[1]) * getr(ops[2])) >> 64) & MASK64)
            elif mnem == "ldr":
                setr(ops[0], mem.load64(parse_mem(ops, 1)))
            elif mnem == "str":
                mem.store64(parse_mem(ops, 1), getr(ops[0]))
            elif mnem == "ldp":
                addr = parse_mem(ops, 2)
                v0, v1 = mem.load64(addr), mem.load64((addr + 8) & MASK64)
                setr(ops[0], v0)
                setr(ops[1], v1)
            elif mnem == "stp":
                addr = parse_mem(ops, 2)
                mem.store64(addr, getr(ops[0]))
                mem.store64((addr + 8) & MASK64, getr(ops[1]))
            elif mnem == "ld64b":
                rt = _reg_num(ops[0])
                assert 0 <= rt <= 22 and (rt % 2 == 0), f"bad ld64b reg {ops[0]}"
                expr = ops[1].strip()
                assert expr.startswith("[") and expr.endswith("]")
                inner = _split_ops(expr[1:-1])
                assert len(inner) == 1, f"ld64b only allows [Xn], got {expr}"
                rn = _reg_num(inner[0])
                assert inner[0] == "sp" or not (rt <= rn <= rt + 7), f"ld64b overlap Rt={ops[0]} Rn={inner[0]}"
                addr = parse_mem(ops, 1)
                words = mem.load64b(addr)
                for k in range(8):
                    setr(f"x{rt + k}", words[k])
            elif mnem == "st64b":
                rt = _reg_num(ops[0])
                assert 0 <= rt <= 22 and (rt % 2 == 0), f"bad st64b reg {ops[0]}"
                expr = ops[1].strip()
                assert expr.startswith("[") and expr.endswith("]")
                inner = _split_ops(expr[1:-1])
                assert len(inner) == 1, f"st64b only allows [Xn], got {expr}"
                addr = parse_mem(ops, 1)
                words = [getr(f"x{rt + k}") for k in range(8)]
                mem.store64b(addr, words)
            elif mnem == "casp":
                rs0, rs1 = _reg_num(ops[0]), _reg_num(ops[1])
                rt0, rt1 = _reg_num(ops[2]), _reg_num(ops[3])
                assert rs0 % 2 == 0 and rs1 == rs0 + 1 and rt0 % 2 == 0 and rt1 == rt0 + 1
                addr = parse_mem(ops, 4)
                o0, o1 = mem.casp128(addr, getr(ops[0]), getr(ops[1]), getr(ops[2]), getr(ops[3]))
                setr(ops[0], o0)
                setr(ops[1], o1)
            elif mnem == "ldadd":
                addr = parse_mem(ops, 2)
                old = mem.ldadd64(addr, getr(ops[0]))
                setr(ops[1], old)
            elif mnem == "stadd":
                addr = parse_mem(ops, 1)
                mem.ldadd64(addr, getr(ops[0]))
            elif mnem == "swp":
                addr = parse_mem(ops, 2)
                old = mem.load64(addr)
                mem.store64(addr, getr(ops[0]))
                setr(ops[1], old)
            elif mnem == "dc":
                assert ops[0].lower() == "zva"
                mem.dc_zva(getr(ops[1]))
            elif mnem == "dsb":
                pass
            elif mnem == "mrs":
                assert ops[1].lower() == "rndr", f"unsupported sysreg {ops[1]}"
                mem.rndr_calls += 1
                val = mem.rndr_queue.pop(0) if mem.rndr_queue else 0
                if val is None:
                    setr(ops[0], 0)
                    N, Z, C, V = 0, 1, 0, 0
                else:
                    setr(ops[0], val & MASK64)
                    N, Z, C, V = 0, 0, 0, 0
            elif mnem == "b":
                npc = self.labels[ops[0]]
            elif mnem.startswith("b."):
                cc = mnem[2:]
                if cond_ok(cc):
                    branch_counts[ops[0]] = branch_counts.get(ops[0], 0) + 1
                    npc = self.labels[ops[0]]
            elif mnem == "cbz":
                if getr(ops[0]) == 0:
                    branch_counts[ops[1]] = branch_counts.get(ops[1], 0) + 1
                    npc = self.labels[ops[1]]
            elif mnem == "cbnz":
                if getr(ops[0]) != 0:
                    branch_counts[ops[1]] = branch_counts.get(ops[1], 0) + 1
                    npc = self.labels[ops[1]]
            elif mnem == "tbz":
                bit = _parse_imm(ops[1])
                if ((getr(ops[0]) >> bit) & 1) == 0:
                    branch_counts[ops[2]] = branch_counts.get(ops[2], 0) + 1
                    npc = self.labels[ops[2]]
            elif mnem == "tbnz":
                bit = _parse_imm(ops[1])
                if ((getr(ops[0]) >> bit) & 1) != 0:
                    branch_counts[ops[2]] = branch_counts.get(ops[2], 0) + 1
                    npc = self.labels[ops[2]]
            elif mnem == "bl":
                regs["x30"] = pc + 1
                npc = self.labels[ops[0]]
            elif mnem == "ret":
                npc = regs["x30"]
            else:
                raise ValueError(f"Unsupported instruction '{mnem}' at line {lineno}")
            pc = npc

        return {"steps": steps, "regs": regs, "branches": branch_counts}
