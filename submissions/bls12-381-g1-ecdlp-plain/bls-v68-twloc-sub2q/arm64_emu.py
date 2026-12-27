"""Pure-Python strict scalar ARMv8.7-A (+ls64) static ISA auditor and dynamic functional emulator.
Enforces GPR-only scalar ARMv8.7-A +ls64 opcodes, zero NEON/SIMD/FP/SVE, zero mid-function
alignment directives, 16-byte SP alignment on every stack allocation, strict 64-byte alignment
and even-Rt<=22 / non-overlapping-base rules on ld64b/st64b, and tracks exact retired Ir
alongside exact no-LS64 ARMv8.0-A equivalent Ir (+3 insns per ld64b/st64b)."""
from __future__ import annotations

import re
from typing import Dict, List, Tuple

_MASK64 = (1 << 64) - 1
_MASK32 = (1 << 32) - 1
_SIGN64 = 1 << 63

ALLOWED_SCALAR_ARMV87_LS64 = frozenset({
    "adc", "adcs", "add", "adds", "and", "asr", "b", "b.eq", "b.ge", "b.gt",
    "b.hi", "b.hs", "b.le", "b.lo", "b.ls", "b.lt", "b.ne", "cbnz", "cbz", "cmn", "cmp",
    "csel", "csneg", "eor", "extr", "ld64b", "ldp", "ldr", "lsl", "lsr",
    "madd", "mov", "movk", "movz", "msub", "mul", "neg", "orr", "ret", "sbc", "sbcs",
    "smulh", "st64b", "stp", "str", "sub", "subs", "tbnz", "tbz", "ubfx", "umaddl", "umulh",
})

# Backwards-compatible alias
ALLOWED_SCALAR_ARMV8 = ALLOWED_SCALAR_ARMV87_LS64

_VALID_GPR_RE = re.compile(r"^(?:[xw](?:[0-9]|[12][0-9]|30)|sp|xzr|wzr)$")
_COND_TOKENS = frozenset({"hi", "hs", "lo", "ls", "eq", "ne", "lt", "ge", "gt", "le"})


def _s64(v: int) -> int:
    v &= _MASK64
    return v - (1 << 64) if (v & _SIGN64) else v


def _check_operand_scalar_only(op: str, labels: Dict[str, int]) -> None:
    s = op.strip()
    if s.startswith("#") or s in _COND_TOKENS or s in labels:
        return
    if s.lower().startswith(("lsl ", "lsr ", "asr ")):
        imm = s.split(None, 1)[1].strip()
        if not imm.startswith("#"):
            raise ValueError(f"Non-immediate shift operand: {op!r}")
        return
    if s.startswith("["):
        inner = s[:-1] if s.endswith("!") else s
        if not inner.endswith("]"):
            raise ValueError(f"Malformed memory operand: {op!r}")
        for tok in inner[1:-1].split(","):
            _check_operand_scalar_only(tok.strip(), labels)
        return
    if not _VALID_GPR_RE.match(s):
        raise ValueError(f"Disallowed or non-scalar register/operand: {op!r}")


def parse_and_audit_scalar_asm(path: str) -> Tuple[List[Tuple[str, List[str], str]], Dict[str, int]]:
    """Parse an AArch64 .s file and enforce strict scalar ARMv8.7-A +ls64 opcodes, GPRs only,
    16-byte SP alignment, valid ld64b/st64b register constraints, and zero mid-function alignment."""
    insns: List[Tuple[str, List[str], str]] = []
    labels: Dict[str, int] = {}
    with open(path, "r", encoding="utf-8") as fh:
        lines = fh.read().splitlines()
    in_func = False
    for raw in lines:
        line = re.sub(r"(//|;).*", "", raw).strip()
        if not line:
            continue
        if line.startswith("."):
            dir_tok = line.split()[0].lower()
            if in_func and dir_tok in (".align", ".p2align", ".balign"):
                raise ValueError(f"Disallowed mid-function alignment directive {line!r} in {path}")
            continue
        if line.endswith(":"):
            labels[line[:-1].strip()] = len(insns)
            in_func = True
            continue
        parts = line.split(None, 1)
        mnem = parts[0].lower()
        if mnem not in ALLOWED_SCALAR_ARMV87_LS64:
            raise ValueError(f"Disallowed non-scalar opcode {mnem!r} in {path}: {raw!r}")
        if mnem == "ret":
            in_func = False
        ops: List[str] = []
        if len(parts) > 1:
            buf = ""
            depth = 0
            for ch in parts[1]:
                if ch == "[":
                    depth += 1
                elif ch == "]":
                    depth -= 1
                if ch == "," and depth == 0:
                    ops.append(buf.strip())
                    buf = ""
                else:
                    buf += ch
            if buf.strip():
                ops.append(buf.strip())
        if mnem in ("add", "sub") and ops and ops[0] == "sp" and len(ops) >= 3 and ops[2].startswith("#"):
            imm_val = int(ops[2][1:], 0)
            if imm_val % 16 != 0:
                raise ValueError(f"SP misaligned ({imm_val}) in {path}: {raw!r}")
        if mnem in ("ld64b", "st64b"):
            if len(ops) != 2 or not ops[0].startswith("x") or not ops[1].startswith("[") or not ops[1].endswith("]"):
                raise ValueError(f"Malformed {mnem} operand in {path}: {raw!r}")
            rt = int(ops[0][1:])
            if rt % 2 != 0 or rt > 22:
                raise ValueError(f"{mnem} requires even Rt <= 22, got {ops[0]} in {path}: {raw!r}")
            base_tok = ops[1][1:-1].strip()
            if "," in base_tok:
                raise ValueError(f"{mnem} does not allow offset in {path}: {raw!r}")
            if mnem == "ld64b" and base_tok.startswith("x"):
                rn = int(base_tok[1:])
                if rt <= rn <= rt + 7:
                    raise ValueError(f"ld64b base {base_tok} overlaps Rt..Rt+7 ({rt}..{rt+7}) in {path}: {raw!r}")
        if mnem == "ubfx":
            if len(ops) != 4 or not ops[2].startswith("#") or not ops[3].startswith("#"):
                raise ValueError(f"Malformed ubfx operand in {path}: {raw!r}")
            lsb = int(ops[2][1:], 0)
            width = int(ops[3][1:], 0)
            if not (0 <= lsb < 64 and 1 <= width <= 64 - lsb):
                raise ValueError(f"Invalid ubfx bitfield ({lsb}, {width}) in {path}: {raw!r}")
        if mnem in ("ldp", "stp") and len(ops) >= 3 and ops[2].startswith("["):
            inner = ops[2][1:-1].split(",")
            if len(inner) == 2 and inner[1].strip().startswith("#"):
                off = int(inner[1].strip()[1:], 0)
                if off % 8 != 0 or not (-512 <= off <= 504):
                    raise ValueError(f"{mnem} offset {off} out of [-512, 504] or unaligned in {path}: {raw!r}")
        insns.append((mnem, ops, raw.strip()))
    for _mnem, ops, _raw in insns:
        for op in ops:
            _check_operand_scalar_only(op, labels)
    return insns, labels


class ScalarArm64Emu:
    """Exact 64-bit little-endian scalar ARMv8.7-A (+ls64) GPR emulator with retired Ir & ls64 counters."""

    def __init__(self, mem_bytes: int = 2 << 20) -> None:
        self.mem = bytearray(mem_bytes)
        self.regs = [0] * 31
        self.sp = mem_bytes - 4096
        self.flag_c = 0
        self.flag_z = 0
        self.flag_n = 0
        self.flag_v = 0
        self.last_ls64_ops = 0

    def write_u64(self, addr: int, val: int) -> None:
        if addr < 0 or addr + 8 > len(self.mem):
            raise IndexError(f"write_u64 OOB addr={addr:#x} mem={len(self.mem):#x}")
        self.mem[addr: addr + 8] = (val & _MASK64).to_bytes(8, "little")

    def read_u64(self, addr: int) -> int:
        if addr < 0 or addr + 8 > len(self.mem):
            raise IndexError(f"read_u64 OOB addr={addr:#x} mem={len(self.mem):#x}")
        return int.from_bytes(self.mem[addr: addr + 8], "little")

    def write_s64(self, addr: int, val: int) -> None:
        self.write_u64(addr, val & _MASK64)

    def read_s64(self, addr: int) -> int:
        return _s64(self.read_u64(addr))

    def write_u128(self, addr: int, val: int) -> None:
        self.write_u64(addr, val & _MASK64)
        self.write_u64(addr + 8, (val >> 64) & _MASK64)

    def read_u128(self, addr: int) -> int:
        return self.read_u64(addr) | (self.read_u64(addr + 8) << 64)

    def _get(self, op: str) -> int:
        if op in ("xzr", "wzr"):
            return 0
        if op == "sp":
            return self.sp
        if op.startswith("#"):
            return int(op[1:], 0) & _MASK64
        idx = int(op[1:])
        return (self.regs[idx] & _MASK32) if op[0] == "w" else self.regs[idx]

    def _get_imm_signed(self, op: str) -> int:
        return int(op[1:], 0)

    def _set(self, op: str, val: int) -> None:
        if op in ("xzr", "wzr"):
            return
        if op == "sp":
            self.sp = val & _MASK64
            return
        idx = int(op[1:])
        self.regs[idx] = (val & _MASK32) if op[0] == "w" else (val & _MASK64)

    def _apply_shift(self, val: int, sh_op: str) -> int:
        kind, imm = sh_op.split(None, 1)
        amt = int(imm.strip()[1:], 0)
        k = kind.lower()
        if k == "lsl":
            return (val << amt) & _MASK64
        if k == "lsr":
            return (val & _MASK64) >> amt
        if k == "asr":
            return (_s64(val) >> amt) & _MASK64
        raise ValueError(f"Unsupported shift {sh_op!r}")

    def _set_add_flags(self, a: int, b: int, c_in: int = 0) -> int:
        a &= _MASK64
        b &= _MASK64
        s = a + b + c_in
        r = s & _MASK64
        self.flag_c = 1 if s > _MASK64 else 0
        self.flag_z = 1 if r == 0 else 0
        self.flag_n = (r >> 63) & 1
        sa, sb, sr = (a >> 63) & 1, (b >> 63) & 1, (r >> 63) & 1
        self.flag_v = 1 if (sa == sb and sr != sa) else 0
        return r

    def _set_sub_flags(self, a: int, b: int, borrow: int = 0) -> int:
        a &= _MASK64
        b &= _MASK64
        inv_b = (~b) & _MASK64
        c_in = 1 - borrow
        s = a + inv_b + c_in
        r = s & _MASK64
        self.flag_c = 1 if s > _MASK64 else 0
        self.flag_z = 1 if r == 0 else 0
        self.flag_n = (r >> 63) & 1
        sa, sb, sr = (a >> 63) & 1, (b >> 63) & 1, (r >> 63) & 1
        self.flag_v = 1 if (sa != sb and sr != sa) else 0
        return r

    def _cond_holds(self, cond: str) -> bool:
        c = cond.lower()
        if c == "eq":
            return self.flag_z == 1
        if c == "ne":
            return self.flag_z == 0
        if c == "hs":
            return self.flag_c == 1
        if c == "lo":
            return self.flag_c == 0
        if c == "hi":
            return self.flag_c == 1 and self.flag_z == 0
        if c == "ls":
            return self.flag_c == 0 or self.flag_z == 1
        if c == "lt":
            return self.flag_n != self.flag_v
        if c == "ge":
            return self.flag_n == self.flag_v
        if c == "gt":
            return self.flag_z == 0 and (self.flag_n == self.flag_v)
        if c == "le":
            return self.flag_z == 1 or (self.flag_n != self.flag_v)
        raise ValueError(f"Unsupported condition {cond!r}")

    def _ea(self, ops: List[str], mem_idx: int) -> Tuple[int, str, int]:
        m = ops[mem_idx]
        inner = m[1:-1]
        parts = [p.strip() for p in inner.split(",")]
        base_reg = parts[0]
        base = self._get(base_reg)
        off = 0
        post_inc = 0
        if len(parts) == 2:
            off = int(parts[1][1:], 0) if parts[1].startswith("#") else self._get(parts[1])
        elif len(parts) == 3:
            idx_v = self._get(parts[1])
            off = self._apply_shift(idx_v, parts[2])
        if mem_idx + 1 < len(ops):
            post_inc = int(ops[mem_idx + 1][1:], 0)
        return (base + off) & _MASK64, base_reg, post_inc

    def run(
        self,
        insns: List[Tuple[str, List[str], str]],
        labels: Dict[str, int],
        entry: str,
        args: List[int],
        max_steps: int = 8_000_000,
    ) -> int:
        for i in range(31):
            self.regs[i] = 0
        for i, v in enumerate(args):
            self.regs[i] = v & _MASK64
        sp0 = self.sp
        pc = labels[entry]
        steps = 0
        ls64_ops = 0
        n_insns = len(insns)
        while 0 <= pc < n_insns:
            if steps >= max_steps:
                raise RuntimeError(f"Emulator step limit exceeded in {entry}")
            mnem, ops, _raw = insns[pc]
            steps += 1
            if mnem == "ret":
                if self.sp != sp0:
                    raise RuntimeError(f"SP unbalanced on ret in {entry}: {self.sp} != {sp0}")
                self.last_ls64_ops = ls64_ops
                return steps
            elif mnem == "mov":
                self._set(ops[0], self._get(ops[1]))
            elif mnem == "movz":
                val = self._get(ops[1])
                if len(ops) == 3:
                    val = self._apply_shift(val, ops[2])
                self._set(ops[0], val)
            elif mnem == "movk":
                cur = self._get(ops[0])
                imm16 = self._get(ops[1]) & 0xFFFF
                sh = int(ops[2].split(None, 1)[1].strip()[1:], 0) if len(ops) == 3 else 0
                self._set(ops[0], (cur & ~(0xFFFF << sh)) | (imm16 << sh))
            elif mnem == "add":
                v2 = self._get(ops[2])
                if len(ops) == 4:
                    v2 = self._apply_shift(v2, ops[3])
                self._set(ops[0], self._get(ops[1]) + v2)
            elif mnem == "adds":
                v2 = self._get(ops[2])
                if len(ops) == 4:
                    v2 = self._apply_shift(v2, ops[3])
                self._set(ops[0], self._set_add_flags(self._get(ops[1]), v2, 0))
            elif mnem == "adc":
                self._set(ops[0], self._get(ops[1]) + self._get(ops[2]) + self.flag_c)
            elif mnem == "adcs":
                self._set(ops[0], self._set_add_flags(self._get(ops[1]), self._get(ops[2]), self.flag_c))
            elif mnem == "sub":
                v2 = self._get(ops[2])
                if len(ops) == 4:
                    v2 = self._apply_shift(v2, ops[3])
                self._set(ops[0], self._get(ops[1]) - v2)
            elif mnem == "subs":
                v2 = self._get(ops[2])
                if len(ops) == 4:
                    v2 = self._apply_shift(v2, ops[3])
                self._set(ops[0], self._set_sub_flags(self._get(ops[1]), v2, 0))
            elif mnem == "sbc":
                self._set(ops[0], self._get(ops[1]) - self._get(ops[2]) - (1 - self.flag_c))
            elif mnem == "sbcs":
                self._set(ops[0], self._set_sub_flags(self._get(ops[1]), self._get(ops[2]), 1 - self.flag_c))
            elif mnem == "cmp":
                v2 = self._get(ops[1])
                if len(ops) == 3:
                    v2 = self._apply_shift(v2, ops[2])
                self._set_sub_flags(self._get(ops[0]), v2, 0)
            elif mnem == "cmn":
                self._set_add_flags(self._get(ops[0]), self._get(ops[1]), 0)
            elif mnem == "neg":
                self._set(ops[0], (-self._get(ops[1])) & _MASK64)
            elif mnem == "and":
                self._set(ops[0], self._get(ops[1]) & self._get(ops[2]))
            elif mnem == "orr":
                v2 = self._get(ops[2])
                if len(ops) == 4:
                    v2 = self._apply_shift(v2, ops[3])
                self._set(ops[0], self._get(ops[1]) | v2)
            elif mnem == "eor":
                self._set(ops[0], self._get(ops[1]) ^ self._get(ops[2]))
            elif mnem == "lsl":
                self._set(ops[0], (self._get(ops[1]) << self._get(ops[2])) & _MASK64)
            elif mnem == "lsr":
                self._set(ops[0], self._get(ops[1]) >> self._get(ops[2]))
            elif mnem == "asr":
                self._set(ops[0], (_s64(self._get(ops[1])) >> self._get(ops[2])) & _MASK64)
            elif mnem == "extr":
                hi, lo, sh = self._get(ops[1]), self._get(ops[2]), self._get(ops[3])
                self._set(ops[0], (((hi << 64) | lo) >> sh) & _MASK64)
            elif mnem == "ubfx":
                lsb = int(ops[2][1:], 0)
                width = int(ops[3][1:], 0)
                self._set(ops[0], (self._get(ops[1]) >> lsb) & ((1 << width) - 1))
            elif mnem == "mul":
                self._set(ops[0], (self._get(ops[1]) * self._get(ops[2])) & _MASK64)
            elif mnem == "umulh":
                self._set(ops[0], (self._get(ops[1]) * self._get(ops[2])) >> 64)
            elif mnem == "smulh":
                self._set(ops[0], ((_s64(self._get(ops[1])) * _s64(self._get(ops[2]))) >> 64) & _MASK64)
            elif mnem == "madd":
                self._set(ops[0], (self._get(ops[1]) * self._get(ops[2]) + self._get(ops[3])) & _MASK64)
            elif mnem == "msub":
                self._set(ops[0], (self._get(ops[3]) - self._get(ops[1]) * self._get(ops[2])) & _MASK64)
            elif mnem == "umaddl":
                v1 = self._get(ops[1]) & _MASK32
                v2 = self._get(ops[2]) & _MASK32
                self._set(ops[0], (v1 * v2 + self._get(ops[3])) & _MASK64)
            elif mnem == "csel":
                self._set(ops[0], self._get(ops[1]) if self._cond_holds(ops[3]) else self._get(ops[2]))
            elif mnem == "csneg":
                self._set(ops[0], self._get(ops[1]) if self._cond_holds(ops[3]) else ((-self._get(ops[2])) & _MASK64))
            elif mnem == "ldr":
                addr, base_reg, pinc = self._ea(ops, 1)
                self._set(ops[0], self.read_u64(addr))
                if pinc:
                    self._set(base_reg, self._get(base_reg) + pinc)
            elif mnem == "str":
                addr, base_reg, pinc = self._ea(ops, 1)
                self.write_u64(addr, self._get(ops[0]))
                if pinc:
                    self._set(base_reg, self._get(base_reg) + pinc)
            elif mnem == "ldp":
                addr, base_reg, pinc = self._ea(ops, 2)
                self._set(ops[0], self.read_u64(addr))
                self._set(ops[1], self.read_u64(addr + 8))
                if pinc:
                    self._set(base_reg, self._get(base_reg) + pinc)
            elif mnem == "stp":
                addr, base_reg, pinc = self._ea(ops, 2)
                self.write_u64(addr, self._get(ops[0]))
                self.write_u64(addr + 8, self._get(ops[1]))
                if pinc:
                    self._set(base_reg, self._get(base_reg) + pinc)
            elif mnem == "ld64b":
                rt = int(ops[0][1:])
                addr, _base, _pinc = self._ea(ops, 1)
                if addr & 63:
                    raise RuntimeError(f"Unaligned ld64b address 0x{addr:x} in {entry}")
                for k in range(8):
                    self.regs[rt + k] = self.read_u64(addr + 8 * k)
                ls64_ops += 1
            elif mnem == "st64b":
                rt = int(ops[0][1:])
                addr, _base, _pinc = self._ea(ops, 1)
                if addr & 63:
                    raise RuntimeError(f"Unaligned st64b address 0x{addr:x} in {entry}")
                for k in range(8):
                    self.write_u64(addr + 8 * k, self.regs[rt + k])
                ls64_ops += 1
            elif mnem == "cbz":
                if self._get(ops[0]) == 0:
                    pc = labels[ops[1]]
                    continue
            elif mnem == "cbnz":
                if self._get(ops[0]) != 0:
                    pc = labels[ops[1]]
                    continue
            elif mnem == "tbz":
                bit = int(ops[1][1:], 0)
                if ((self._get(ops[0]) >> bit) & 1) == 0:
                    pc = labels[ops[2]]
                    continue
            elif mnem == "tbnz":
                bit = int(ops[1][1:], 0)
                if ((self._get(ops[0]) >> bit) & 1) != 0:
                    pc = labels[ops[2]]
                    continue
            elif mnem == "b":
                pc = labels[ops[0]]
                continue
            elif mnem.startswith("b."):
                if self._cond_holds(mnem[2:]):
                    pc = labels[ops[0]]
                    continue
            else:
                raise ValueError(f"Unhandled opcode {mnem!r}")
            pc += 1
        raise RuntimeError(f"Fell off end of function {entry}")
