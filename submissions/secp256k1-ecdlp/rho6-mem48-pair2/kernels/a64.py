"""Clean, self-contained AArch64 scalar interpreter for rho6-mem48-pair2 kernels.

Executes assembled AArch64 assembly source directly (including +ls64 ld64b/st64b
and +cmpbr cbeq/cbne/cblo/cbhs/cbhi/cbls/cbgt/cblt) with exact dynamic instruction
counting, NZCV condition flag tracking, and flat 64-bit byte-addressed RAM.
"""
from __future__ import annotations
import re
from dataclasses import dataclass, field
from typing import Dict, List, Optional, Tuple

MASK64 = (1 << 64) - 1
SIGN64 = 1 << 63

REG_MAP: Dict[str, int] = {f"x{i}": i for i in range(31)}
REG_MAP["xzr"] = 31
REG_MAP["sp"] = 32
REG_MAP["lr"] = 30
REG_MAP["fp"] = 29
WREG_MAP: Dict[str, int] = {f"w{i}": i for i in range(31)}
WREG_MAP["wzr"] = 31


def parse_imm(tok: str) -> int:
    s = tok.strip()
    if s.startswith("#"):
        s = s[1:]
    return int(s, 0)


def parse_reg(tok: str) -> Tuple[int, bool]:
    s = tok.strip().lower()
    if s in REG_MAP:
        return REG_MAP[s], False
    if s in WREG_MAP:
        return WREG_MAP[s], True
    raise ValueError(f"Unknown register: {tok!r}")


@dataclass
class Insn:
    op: str
    args: List[str]
    raw: str
    line_no: int
    addr: int


class Program:
    def __init__(self, insns: List[Insn], labels: Dict[str, int], num_labels: Dict[int, List[int]]):
        self.insns = insns
        self.labels = labels
        self.num_labels = num_labels  # local numeric label n -> sorted list of pc indices

    def resolve_target(self, tok: str, pc: int) -> int:
        s = tok.strip()
        if s in self.labels:
            return self.labels[s]
        m = re.fullmatch(r"(\d+)([fb])", s)
        if m:
            num, direction = int(m.group(1)), m.group(2)
            locs = self.num_labels.get(num, [])
            if direction == "f":
                for loc in locs:
                    if loc > pc:
                        return loc
            else:
                for loc in reversed(locs):
                    if loc <= pc:
                        return loc
        raise KeyError(f"Unresolved branch target {tok!r} at pc={pc}")


def _strip_comment(line: str) -> str:
    idx = line.find("//")
    if idx != -1:
        line = line[:idx]
    return line.strip()


def _split_operands(rest: str) -> List[str]:
    out: List[str] = []
    cur: List[str] = []
    depth = 0
    for ch in rest:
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
    return [x for x in out if x]


def _expand_macros_and_repts(text: str) -> List[Tuple[int, str]]:
    """Expand GNU-as .macro/.endm and .rept/.endr blocks while preserving line info."""
    raw_lines = [(i + 1, _strip_comment(l)) for i, l in enumerate(text.splitlines())]
    macros: Dict[str, Tuple[List[str], List[Tuple[int, str]]]] = {}
    body: List[Tuple[int, str]] = []
    i = 0
    n = len(raw_lines)
    while i < n:
        ln, s = raw_lines[i]
        if not s:
            i += 1
            continue
        if s.startswith(".macro "):
            parts = s[len(".macro "):].strip().split(None, 1)
            mname = parts[0]
            params = [p.strip().split("=")[0].strip() for p in parts[1].split(",")] if len(parts) > 1 else []
            mlines: List[Tuple[int, str]] = []
            i += 1
            while i < n and not raw_lines[i][1].startswith(".endm"):
                if raw_lines[i][1]:
                    mlines.append(raw_lines[i])
                i += 1
            macros[mname] = (params, mlines)
            i += 1
            continue
        body.append((ln, s))
        i += 1

    alt_counter = [0]

    def expand_seq(seq: List[Tuple[int, str]]) -> List[Tuple[int, str]]:
        out: List[Tuple[int, str]] = []
        j = 0
        m = len(seq)
        while j < m:
            ln, s = seq[j]
            if s.startswith(".rept "):
                cnt = int(s[len(".rept "):].strip(), 0)
                depth = 1
                inner: List[Tuple[int, str]] = []
                j += 1
                while j < m and depth > 0:
                    if seq[j][1].startswith(".rept "):
                        depth += 1
                        inner.append(seq[j])
                    elif seq[j][1].startswith(".endr"):
                        depth -= 1
                        if depth > 0:
                            inner.append(seq[j])
                    else:
                        inner.append(seq[j])
                    j += 1
                for _ in range(cnt):
                    out.extend(expand_seq(inner))
                continue
            # Check macro invocation
            toks = s.split(None, 1)
            head = toks[0] if toks else ""
            if head in macros:
                params, mlines = macros[head]
                arg_vals = _split_operands(toks[1]) if len(toks) > 1 else []
                if len(arg_vals) != len(params):
                    raise ValueError(f"Macro {head} line {ln}: expected {len(params)} args, got {len(arg_vals)}")
                alt_counter[0] += 1
                uid = str(alt_counter[0])
                expanded_macro: List[Tuple[int, str]] = []
                for mln, ms in mlines:
                    ns = ms.replace(r"\@", uid)
                    for p, v in zip(params, arg_vals):
                        ns = ns.replace("\\" + p, v)
                    expanded_macro.append((mln, ns))
                out.extend(expand_seq(expanded_macro))
                j += 1
                continue
            out.append((ln, s))
            j += 1
        return out

    return expand_seq(body)


def parse_assembly(text: str) -> Program:
    lines = _expand_macros_and_repts(text)
    # Respect .subsection N ordering (matching GNU as / LLVM -cc1as)
    buckets: Dict[int, List[Tuple[int, str]]] = {}
    cur_sub = 0
    for ln, s in lines:
        if s.startswith(".subsection "):
            cur_sub = int(s[len(".subsection "):].strip(), 0)
            continue
        if s in (".text", ".section .text"):
            cur_sub = 0
            continue
        buckets.setdefault(cur_sub, []).append((ln, s))
    ordered: List[Tuple[int, str]] = []
    for k in sorted(buckets):
        ordered.extend(buckets[k])

    insns: List[Insn] = []
    labels: Dict[str, int] = {}
    num_labels: Dict[int, List[int]] = {}
    for ln, s in ordered:
        for stmt in s.split(";"):
            stmt = stmt.strip()
            while True:
                m = re.match(r"^([A-Za-z0-9_.]+):(.*)$", stmt)
                if not m:
                    break
                lbl = m.group(1)
                pc = len(insns)
                if lbl.isdigit():
                    num_labels.setdefault(int(lbl), []).append(pc)
                else:
                    labels[lbl] = pc
                stmt = m.group(2).strip()
            if not stmt or stmt.startswith("."):
                continue
            parts = stmt.split(None, 1)
            op = parts[0].lower()
            args = _split_operands(parts[1]) if len(parts) > 1 else []
            insns.append(Insn(op=op, args=args, raw=stmt, line_no=ln, addr=len(insns) * 4))
    return Program(insns=insns, labels=labels, num_labels=num_labels)


@dataclass
class Machine:
    regs: List[int] = field(default_factory=lambda: [0] * 33)  # 0..30=x0..x30, 31=xzr, 32=sp
    N: int = 0
    Z: int = 0
    C: int = 0
    V: int = 0
    mem: Dict[int, int] = field(default_factory=dict)  # 8-byte aligned word address -> uint64
    insn_count: int = 0
    branch_hits: Dict[str, int] = field(default_factory=dict)

    def get(self, idx: int, is_w: bool = False) -> int:
        if idx == 31:
            return 0
        v = self.regs[idx] & MASK64
        return (v & 0xFFFFFFFF) if is_w else v

    def set(self, idx: int, val: int, is_w: bool = False) -> None:
        if idx == 31:
            return
        v = val & (0xFFFFFFFF if is_w else MASK64)
        self.regs[idx] = v

    def load64(self, addr: int) -> int:
        if addr & 7:
            raise ValueError(f"Unaligned 64-bit load at {hex(addr)}")
        return self.mem.get(addr, 0) & MASK64

    def store64(self, addr: int, val: int) -> None:
        if addr & 7:
            raise ValueError(f"Unaligned 64-bit store at {hex(addr)}")
        self.mem[addr] = val & MASK64

    def write_u256(self, addr: int, x: int) -> None:
        for i in range(4):
            self.store64(addr + 8 * i, (x >> (64 * i)) & MASK64)

    def read_u256(self, addr: int) -> int:
        res = 0
        for i in range(4):
            res |= self.load64(addr + 8 * i) << (64 * i)
        return res

    def _set_flags_add(self, a: int, b: int, cin: int) -> int:
        full = a + b + cin
        res = full & MASK64
        self.N = (res >> 63) & 1
        self.Z = 1 if res == 0 else 0
        self.C = 1 if full >= (1 << 64) else 0
        sa, sb, sr = (a >> 63) & 1, (b >> 63) & 1, (res >> 63) & 1
        self.V = 1 if (sa == sb and sr != sa) else 0
        return res

    def _set_flags_sub(self, a: int, b: int, cin: int) -> int:
        return self._set_flags_add(a, (~b) & MASK64, cin)

    def _cond(self, cc: str) -> bool:
        cc = cc.lower()
        if cc == "eq": return self.Z == 1
        if cc == "ne": return self.Z == 0
        if cc in ("hs", "cs"): return self.C == 1
        if cc in ("lo", "cc"): return self.C == 0
        if cc == "mi": return self.N == 1
        if cc == "pl": return self.N == 0
        if cc == "vs": return self.V == 1
        if cc == "vc": return self.V == 0
        if cc == "hi": return self.C == 1 and self.Z == 0
        if cc == "ls": return not (self.C == 1 and self.Z == 0)
        if cc == "ge": return self.N == self.V
        if cc == "lt": return self.N != self.V
        if cc == "gt": return self.Z == 0 and self.N == self.V
        if cc == "le": return self.Z == 1 or self.N != self.V
        if cc == "al": return True
        raise ValueError(f"Unknown condition code: {cc!r}")

    def _set_nzcv(self, imm4: int) -> None:
        self.N = (imm4 >> 3) & 1
        self.Z = (imm4 >> 2) & 1
        self.C = (imm4 >> 1) & 1
        self.V = imm4 & 1

    def _eval_operand2(self, args: List[str], start: int) -> int:
        tok = args[start]
        if tok.startswith("#") or re.fullmatch(r"-?(0x)?[0-9a-fA-F]+", tok):
            val = parse_imm(tok)
            if start + 1 < len(args):
                sh = args[start + 1].lower()
                if sh.startswith("lsl "):
                    val = (val << parse_imm(sh[4:])) & MASK64
            return val & MASK64
        r, iw = parse_reg(tok)
        val = self.get(r, iw)
        if start + 1 < len(args):
            sh = args[start + 1].lower()
            if sh.startswith("lsl "):
                val = (val << parse_imm(sh[4:])) & MASK64
            elif sh.startswith("lsr "):
                val = (val >> parse_imm(sh[4:])) & MASK64
            elif sh.startswith("asr "):
                amt = parse_imm(sh[4:])
                sval = val - (1 << 64) if (val & SIGN64) else val
                val = (sval >> amt) & MASK64
            else:
                raise ValueError(f"Unsupported shift: {sh!r}")
        return val

    def _parse_addr(self, expr: str) -> Tuple[int, Optional[int], bool, bool]:
        """Parse [Xn], [Xn, #off], [Xn, #off]! -> (base_reg, offset, pre_index, has_off)."""
        s = expr.strip()
        pre = s.endswith("!")
        if pre:
            s = s[:-1].strip()
        assert s.startswith("[") and s.endswith("]"), f"Bad addr: {expr!r}"
        inner = [p.strip() for p in s[1:-1].split(",")]
        rb, _ = parse_reg(inner[0])
        if len(inner) == 1:
            return rb, 0, pre, False
        return rb, parse_imm(inner[1]), pre, True

    def run(self, prog: Program, entry: str, max_steps: int = 10_000_000) -> int:
        pc = prog.labels[entry]
        RET_SENTINEL = MASK64
        self.regs[30] = RET_SENTINEL
        start_insns = self.insn_count
        steps = 0
        while pc != RET_SENTINEL:
            if steps >= max_steps:
                raise RuntimeError(f"Exceeded max_steps={max_steps} at pc={pc} ({prog.insns[pc].raw})")
            ins = prog.insns[pc]
            op, args = ins.op, ins.args
            self.insn_count += 1
            steps += 1
            next_pc = pc + 1

            if op == "mul":
                rd, _ = parse_reg(args[0]); rn, _ = parse_reg(args[1]); rm, _ = parse_reg(args[2])
                self.set(rd, (self.get(rn) * self.get(rm)) & MASK64)
            elif op == "umulh":
                rd, _ = parse_reg(args[0]); rn, _ = parse_reg(args[1]); rm, _ = parse_reg(args[2])
                self.set(rd, (self.get(rn) * self.get(rm)) >> 64)
            elif op == "madd":
                rd, _ = parse_reg(args[0]); rn, _ = parse_reg(args[1]); rm, _ = parse_reg(args[2]); ra, _ = parse_reg(args[3])
                self.set(rd, (self.get(rn) * self.get(rm) + self.get(ra)) & MASK64)
            elif op == "add":
                rd, _ = parse_reg(args[0]); rn, _ = parse_reg(args[1])
                self.set(rd, (self.get(rn) + self._eval_operand2(args, 2)) & MASK64)
            elif op == "adds":
                rd, _ = parse_reg(args[0]); rn, _ = parse_reg(args[1])
                self.set(rd, self._set_flags_add(self.get(rn), self._eval_operand2(args, 2), 0))
            elif op == "adc":
                rd, _ = parse_reg(args[0]); rn, _ = parse_reg(args[1]); rm, _ = parse_reg(args[2])
                self.set(rd, (self.get(rn) + self.get(rm) + self.C) & MASK64)
            elif op == "adcs":
                rd, _ = parse_reg(args[0]); rn, _ = parse_reg(args[1]); rm, _ = parse_reg(args[2])
                self.set(rd, self._set_flags_add(self.get(rn), self.get(rm), self.C))
            elif op == "sub":
                rd, _ = parse_reg(args[0]); rn, _ = parse_reg(args[1])
                self.set(rd, (self.get(rn) - self._eval_operand2(args, 2)) & MASK64)
            elif op == "subs":
                rd, _ = parse_reg(args[0]); rn, _ = parse_reg(args[1])
                self.set(rd, self._set_flags_sub(self.get(rn), self._eval_operand2(args, 2), 1))
            elif op == "sbc":
                rd, _ = parse_reg(args[0]); rn, _ = parse_reg(args[1]); rm, _ = parse_reg(args[2])
                self.set(rd, (self.get(rn) + ((~self.get(rm)) & MASK64) + self.C) & MASK64)
            elif op == "sbcs":
                rd, _ = parse_reg(args[0]); rn, _ = parse_reg(args[1]); rm, _ = parse_reg(args[2])
                self.set(rd, self._set_flags_sub(self.get(rn), self.get(rm), self.C))
            elif op == "neg":
                rd, _ = parse_reg(args[0]); rm, _ = parse_reg(args[1])
                self.set(rd, (-self.get(rm)) & MASK64)
            elif op == "negs":
                rd, _ = parse_reg(args[0]); rm, _ = parse_reg(args[1])
                self.set(rd, self._set_flags_sub(0, self.get(rm), 1))
            elif op == "cmp":
                rn, _ = parse_reg(args[0])
                self._set_flags_sub(self.get(rn), self._eval_operand2(args, 1), 1)
            elif op == "cmn":
                rn, _ = parse_reg(args[0])
                self._set_flags_add(self.get(rn), self._eval_operand2(args, 1), 0)
            elif op == "ccmp":
                rn, _ = parse_reg(args[0])
                op2 = parse_imm(args[1]) if args[1].startswith("#") else self.get(parse_reg(args[1])[0])
                nzcv = parse_imm(args[2])
                if self._cond(args[3]):
                    self._set_flags_sub(self.get(rn), op2 & MASK64, 1)
                else:
                    self._set_nzcv(nzcv)
            elif op == "ccmn":
                rn, _ = parse_reg(args[0])
                op2 = parse_imm(args[1]) if args[1].startswith("#") else self.get(parse_reg(args[1])[0])
                nzcv = parse_imm(args[2])
                if self._cond(args[3]):
                    self._set_flags_add(self.get(rn), op2 & MASK64, 0)
                else:
                    self._set_nzcv(nzcv)
            elif op == "csel":
                rd, _ = parse_reg(args[0]); rn, _ = parse_reg(args[1]); rm, _ = parse_reg(args[2])
                self.set(rd, self.get(rn) if self._cond(args[3]) else self.get(rm))
            elif op == "cset":
                rd, _ = parse_reg(args[0])
                self.set(rd, 1 if self._cond(args[1]) else 0)
            elif op == "cinc":
                rd, _ = parse_reg(args[0]); rn, _ = parse_reg(args[1])
                self.set(rd, (self.get(rn) + (1 if self._cond(args[2]) else 0)) & MASK64)
            elif op == "mov":
                rd, _ = parse_reg(args[0])
                if args[1].startswith("#"):
                    self.set(rd, parse_imm(args[1]) & MASK64)
                else:
                    rm, _ = parse_reg(args[1])
                    self.set(rd, self.get(rm))
            elif op == "movz":
                rd, _ = parse_reg(args[0])
                imm = parse_imm(args[1])
                sh = parse_imm(args[2][4:]) if len(args) > 2 else 0
                self.set(rd, (imm << sh) & MASK64)
            elif op == "movk":
                rd, _ = parse_reg(args[0])
                imm = parse_imm(args[1]) & 0xFFFF
                sh = parse_imm(args[2][4:]) if len(args) > 2 else 0
                cur = self.get(rd) & ~(0xFFFF << sh)
                self.set(rd, (cur | (imm << sh)) & MASK64)
            elif op == "bfi":
                rd, _ = parse_reg(args[0]); rn, _ = parse_reg(args[1])
                lsb = parse_imm(args[2]); width = parse_imm(args[3])
                wmask = (1 << width) - 1
                src = self.get(rn) & wmask
                dst = self.get(rd) & ~(wmask << lsb)
                self.set(rd, (dst | (src << lsb)) & MASK64)
            elif op == "ubfx":
                rd, _ = parse_reg(args[0]); rn, _ = parse_reg(args[1])
                lsb = parse_imm(args[2]); width = parse_imm(args[3])
                self.set(rd, (self.get(rn) >> lsb) & ((1 << width) - 1))
            elif op == "and":
                rd, _ = parse_reg(args[0]); rn, _ = parse_reg(args[1])
                self.set(rd, self.get(rn) & self._eval_operand2(args, 2))
            elif op == "orr":
                rd, _ = parse_reg(args[0]); rn, _ = parse_reg(args[1])
                self.set(rd, self.get(rn) | self._eval_operand2(args, 2))
            elif op == "eor":
                rd, _ = parse_reg(args[0]); rn, _ = parse_reg(args[1])
                self.set(rd, self.get(rn) ^ self._eval_operand2(args, 2))
            elif op == "lsl":
                rd, _ = parse_reg(args[0]); rn, _ = parse_reg(args[1])
                sh = parse_imm(args[2]) if args[2].startswith("#") else (self.get(parse_reg(args[2])[0]) & 63)
                self.set(rd, (self.get(rn) << sh) & MASK64)
            elif op == "lsr":
                rd, _ = parse_reg(args[0]); rn, _ = parse_reg(args[1])
                sh = parse_imm(args[2]) if args[2].startswith("#") else (self.get(parse_reg(args[2])[0]) & 63)
                self.set(rd, (self.get(rn) >> sh) & MASK64)
            elif op == "ld64b":
                rt, _ = parse_reg(args[0])
                assert (rt % 2 == 0) and (rt <= 22), f"Illegal ld64b rt=x{rt}"
                rb, off, pre, has_off = self._parse_addr(args[1])
                assert not pre and not has_off, "ld64b only accepts [Xn]"
                base = self.get(rb)
                assert (base & 63) == 0, f"Unaligned 64-byte ld64b at {hex(base)}"
                for k in range(8):
                    self.set(rt + k, self.load64(base + 8 * k))
            elif op == "st64b":
                rt, _ = parse_reg(args[0])
                assert (rt % 2 == 0) and (rt <= 22), f"Illegal st64b rt=x{rt}"
                rb, off, pre, has_off = self._parse_addr(args[1])
                assert not pre and not has_off, "st64b only accepts [Xn]"
                base = self.get(rb)
                assert (base & 63) == 0, f"Unaligned 64-byte st64b at {hex(base)}"
                for k in range(8):
                    self.store64(base + 8 * k, self.get(rt + k))
            elif op == "ldr":
                rt, _ = parse_reg(args[0])
                rb, off, pre, _ = self._parse_addr(args[1])
                addr = (self.get(rb) + off) & MASK64
                if pre:
                    self.set(rb, addr)
                self.set(rt, self.load64(addr))
                if len(args) > 2:
                    self.set(rb, (self.get(rb) + parse_imm(args[2])) & MASK64)
            elif op == "str":
                rt, _ = parse_reg(args[0])
                rb, off, pre, _ = self._parse_addr(args[1])
                addr = (self.get(rb) + off) & MASK64
                if pre:
                    self.set(rb, addr)
                self.store64(addr, self.get(rt))
                if len(args) > 2:
                    self.set(rb, (self.get(rb) + parse_imm(args[2])) & MASK64)
            elif op == "ldp":
                r1, _ = parse_reg(args[0]); r2, _ = parse_reg(args[1])
                rb, off, pre, _ = self._parse_addr(args[2])
                addr = (self.get(rb) + off) & MASK64
                if pre:
                    self.set(rb, addr)
                v1 = self.load64(addr)
                v2 = self.load64(addr + 8)
                self.set(r1, v1); self.set(r2, v2)
                if len(args) > 3:
                    self.set(rb, (self.get(rb) + parse_imm(args[3])) & MASK64)
            elif op == "stp":
                r1, _ = parse_reg(args[0]); r2, _ = parse_reg(args[1])
                rb, off, pre, _ = self._parse_addr(args[2])
                addr = (self.get(rb) + off) & MASK64
                if pre:
                    self.set(rb, addr)
                self.store64(addr, self.get(r1))
                self.store64(addr + 8, self.get(r2))
                if len(args) > 3:
                    self.set(rb, (self.get(rb) + parse_imm(args[3])) & MASK64)
            elif op == "b":
                next_pc = prog.resolve_target(args[0], pc)
            elif op.startswith("b."):
                cc = op[2:]
                if self._cond(cc):
                    self.branch_hits[args[0]] = self.branch_hits.get(args[0], 0) + 1
                    next_pc = prog.resolve_target(args[0], pc)
            elif op == "cbz":
                rt, _ = parse_reg(args[0])
                if self.get(rt) == 0:
                    self.branch_hits[args[1]] = self.branch_hits.get(args[1], 0) + 1
                    next_pc = prog.resolve_target(args[1], pc)
            elif op == "cbnz":
                rt, _ = parse_reg(args[0])
                if self.get(rt) != 0:
                    self.branch_hits[args[1]] = self.branch_hits.get(args[1], 0) + 1
                    next_pc = prog.resolve_target(args[1], pc)
            elif op == "tbz":
                rt, _ = parse_reg(args[0]); bit = parse_imm(args[1])
                if ((self.get(rt) >> bit) & 1) == 0:
                    self.branch_hits[args[2]] = self.branch_hits.get(args[2], 0) + 1
                    next_pc = prog.resolve_target(args[2], pc)
            elif op == "tbnz":
                rt, _ = parse_reg(args[0]); bit = parse_imm(args[1])
                if ((self.get(rt) >> bit) & 1) == 1:
                    self.branch_hits[args[2]] = self.branch_hits.get(args[2], 0) + 1
                    next_pc = prog.resolve_target(args[2], pc)
            elif op in ("cbeq", "cbne", "cblo", "cbhs", "cbhi", "cbls"):
                rn, _ = parse_reg(args[0])
                lhs = self.get(rn)
                rhs = parse_imm(args[1]) if args[1].startswith("#") else self.get(parse_reg(args[1])[0])
                taken = (
                    (op == "cbeq" and lhs == rhs) or
                    (op == "cbne" and lhs != rhs) or
                    (op == "cblo" and lhs < rhs) or
                    (op == "cbhs" and lhs >= rhs) or
                    (op == "cbhi" and lhs > rhs) or
                    (op == "cbls" and lhs <= rhs)
                )
                if taken:
                    self.branch_hits[args[2]] = self.branch_hits.get(args[2], 0) + 1
                    next_pc = prog.resolve_target(args[2], pc)
            elif op == "bl":
                self.regs[30] = pc + 1
                next_pc = prog.resolve_target(args[0], pc)
            elif op == "ret":
                next_pc = self.regs[30]
            else:
                raise NotImplementedError(f"Unsupported op {op!r} at line {ins.line_no}: {ins.raw}")

            pc = next_pc
        return self.insn_count - start_insns
