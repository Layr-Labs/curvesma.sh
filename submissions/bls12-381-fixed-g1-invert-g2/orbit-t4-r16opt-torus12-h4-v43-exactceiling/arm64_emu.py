"""Pure-Python strict scalar ARMv8.0-A static ISA auditor and dynamic functional emulator.
Enforces GPR-only scalar ARMv8.0-A opcodes, zero NEON/SIMD/FP/SVE, zero mid-function
alignment directives, and 16-byte SP alignment on every stack allocation."""
from __future__ import annotations

import re
from typing import Dict, List, Tuple

_MASK64 = (1 << 64) - 1
_MASK32 = (1 << 32) - 1

ALLOWED_SCALAR_ARMV8 = frozenset({
    "adc", "adcs", "add", "adds", "and", "b", "b.hs", "b.lo", "b.ne", "cbz",
    "cmn", "cmp", "csel", "eor", "extr", "ldp", "ldr", "lsl", "lsr", "madd",
    "mov", "mul", "neg", "orr", "ret", "sbc", "sbcs", "stp", "str", "sub",
    "subs", "umaddl", "umulh",
})

_VALID_GPR_RE = re.compile(r"^(?:[xw](?:[0-9]|[12][0-9]|30)|sp|xzr|wzr)$")
_COND_TOKENS = frozenset({"hs", "lo", "eq", "ne"})


def _check_operand_scalar_only(op: str, labels: Dict[str, int]) -> None:
    s = op.strip()
    if s.startswith("#") or s in _COND_TOKENS or s in labels:
        return
    if s.lower().startswith(("lsl ", "lsr ")):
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
    """Parse an AArch64 .s file and enforce strict scalar ARMv8.0-A opcodes, GPRs only,
    16-byte SP alignment, and zero mid-function alignment directives."""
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
        if mnem not in ALLOWED_SCALAR_ARMV8:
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
        insns.append((mnem, ops, raw.strip()))
    for _mnem, ops, _raw in insns:
        for op in ops:
            _check_operand_scalar_only(op, labels)
    return insns, labels


class ScalarArm64Emu:
    """Exact 64-bit little-endian scalar ARMv8.0-A GPR emulator with retired Ir counter."""

    def __init__(self, mem_bytes: int = 1 << 20) -> None:
        self.mem = bytearray(mem_bytes)
        self.regs = [0] * 31
        self.sp = mem_bytes - 4096
        self.flag_c = 0
        self.flag_z = 0
        self.flag_n = 0

    def write_u64(self, addr: int, val: int) -> None:
        self.mem[addr: addr + 8] = (val & _MASK64).to_bytes(8, "little")

    def read_u64(self, addr: int) -> int:
        return int.from_bytes(self.mem[addr: addr + 8], "little")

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
            return int(op[1:], 0)
        idx = int(op[1:])
        return (self.regs[idx] & _MASK32) if op[0] == "w" else self.regs[idx]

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
        if kind.lower() == "lsl":
            return (val << amt) & _MASK64
        if kind.lower() == "lsr":
            return (val & _MASK64) >> amt
        raise ValueError(f"Unsupported shift {sh_op!r}")

    def _ea(self, ops: List[str], mem_idx: int) -> Tuple[int, str, int]:
        """Parse [base], [base, #off], [base, idx, lsl #s], or post-indexed [base], #off."""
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
        max_steps: int = 5_000_000,
    ) -> int:
        for i in range(31):
            self.regs[i] = 0
        for i, v in enumerate(args):
            self.regs[i] = v & _MASK64
        sp0 = self.sp
        pc = labels[entry]
        steps = 0
        n_insns = len(insns)
        while 0 <= pc < n_insns:
            if steps >= max_steps:
                raise RuntimeError(f"Emulator step limit exceeded in {entry}")
            mnem, ops, _raw = insns[pc]
            steps += 1
            if mnem == "ret":
                if self.sp != sp0:
                    raise RuntimeError(f"SP unbalanced on ret in {entry}: {self.sp} != {sp0}")
                return steps
            elif mnem == "mov":
                self._set(ops[0], self._get(ops[1]))
            elif mnem == "add":
                v2 = self._get(ops[2])
                if len(ops) == 4:
                    v2 = self._apply_shift(v2, ops[3])
                self._set(ops[0], self._get(ops[1]) + v2)
            elif mnem == "adds":
                v2 = self._get(ops[2])
                if len(ops) == 4:
                    v2 = self._apply_shift(v2, ops[3])
                s = self._get(ops[1]) + v2
                self.flag_c = 1 if s > _MASK64 else 0
                r = s & _MASK64
                self.flag_z = 1 if r == 0 else 0
                self.flag_n = (r >> 63) & 1
                self._set(ops[0], r)
            elif mnem == "adc":
                self._set(ops[0], self._get(ops[1]) + self._get(ops[2]) + self.flag_c)
            elif mnem == "adcs":
                s = self._get(ops[1]) + self._get(ops[2]) + self.flag_c
                self.flag_c = 1 if s > _MASK64 else 0
                r = s & _MASK64
                self.flag_z = 1 if r == 0 else 0
                self.flag_n = (r >> 63) & 1
                self._set(ops[0], r)
            elif mnem == "sub":
                v2 = self._get(ops[2])
                if len(ops) == 4:
                    v2 = self._apply_shift(v2, ops[3])
                self._set(ops[0], self._get(ops[1]) - v2)
            elif mnem == "subs":
                v1 = self._get(ops[1])
                v2 = self._get(ops[2])
                if len(ops) == 4:
                    v2 = self._apply_shift(v2, ops[3])
                self.flag_c = 1 if v1 >= v2 else 0
                r = (v1 - v2) & _MASK64
                self.flag_z = 1 if r == 0 else 0
                self.flag_n = (r >> 63) & 1
                self._set(ops[0], r)
            elif mnem == "sbc":
                v1, v2 = self._get(ops[1]), self._get(ops[2])
                self._set(ops[0], v1 - v2 - (1 - self.flag_c))
            elif mnem == "sbcs":
                v1, v2 = self._get(ops[1]), self._get(ops[2])
                borrow = 1 - self.flag_c
                self.flag_c = 1 if v1 >= (v2 + borrow) else 0
                r = (v1 - v2 - borrow) & _MASK64
                self.flag_z = 1 if r == 0 else 0
                self.flag_n = (r >> 63) & 1
                self._set(ops[0], r)
            elif mnem == "cmp":
                v1, v2 = self._get(ops[0]), self._get(ops[1])
                self.flag_c = 1 if v1 >= v2 else 0
                r = (v1 - v2) & _MASK64
                self.flag_z = 1 if r == 0 else 0
                self.flag_n = (r >> 63) & 1
            elif mnem == "cmn":
                s = self._get(ops[0]) + self._get(ops[1])
                self.flag_c = 1 if s > _MASK64 else 0
                r = s & _MASK64
                self.flag_z = 1 if r == 0 else 0
                self.flag_n = (r >> 63) & 1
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
            elif mnem == "extr":
                hi, lo, sh = self._get(ops[1]), self._get(ops[2]), self._get(ops[3])
                self._set(ops[0], (((hi << 64) | lo) >> sh) & _MASK64)
            elif mnem == "mul":
                self._set(ops[0], (self._get(ops[1]) * self._get(ops[2])) & _MASK64)
            elif mnem == "umulh":
                self._set(ops[0], (self._get(ops[1]) * self._get(ops[2])) >> 64)
            elif mnem == "madd":
                self._set(ops[0], (self._get(ops[1]) * self._get(ops[2]) + self._get(ops[3])) & _MASK64)
            elif mnem == "umaddl":
                v1 = self._get(ops[1]) & _MASK32
                v2 = self._get(ops[2]) & _MASK32
                self._set(ops[0], (v1 * v2 + self._get(ops[3])) & _MASK64)
            elif mnem == "csel":
                cond = ops[3].lower()
                take = (
                    (cond == "hs" and self.flag_c == 1)
                    or (cond == "lo" and self.flag_c == 0)
                    or (cond == "eq" and self.flag_z == 1)
                    or (cond == "ne" and self.flag_z == 0)
                )
                self._set(ops[0], self._get(ops[1]) if take else self._get(ops[2]))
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
            elif mnem == "cbz":
                if self._get(ops[0]) == 0:
                    pc = labels[ops[1]]
                    continue
            elif mnem == "b":
                pc = labels[ops[0]]
                continue
            elif mnem == "b.ne":
                if self.flag_z == 0:
                    pc = labels[ops[0]]
                    continue
            elif mnem == "b.hs":
                if self.flag_c == 1:
                    pc = labels[ops[0]]
                    continue
            elif mnem == "b.lo":
                if self.flag_c == 0:
                    pc = labels[ops[0]]
                    continue
            else:
                raise ValueError(f"Unhandled opcode {mnem!r}")
            pc += 1
        raise RuntimeError(f"Fell off end of function {entry}")
