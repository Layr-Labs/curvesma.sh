"""Pure-Python strict scalar ARMv8.0-A static ISA auditor and dynamic functional emulator
for the bundled native assembly kernels:
  - r8_kernels.s:        _r8_dif_asm, _r8_dit_asm, _r8_dit_m1_skip_asm, _shoup_twid_build_loop_asm
  - fwd_modq7_asm.s:     fwd_modq7_asm
  - explicit_crt7_asm.s: explicit_crt7_fast_asm

Enforces:
  1. Strict scalar ARMv8.0-A opcode allowlist (ZERO SIMD/NEON/SVE/SME/custom opcodes).
  2. Strict GPR-only register audit (x0..x30, w0..w30, sp, xzr/wzr; zero vector regs).
  3. Bit-exact dynamic execution of all six bundled kernels on extremal inputs against
     crt7_proth122.py (including (4q-3, 4q-5)/(4q-1, 4q-1) lazy products, u_j = 6*q_j at
     k_est = 42, extremal X_48 at k_est = 48, X_max - 1 at +6*q_j, and Barrett-129
     iterative (w, w') twiddle construction across all 7 certified CRT primes).
  4. Dynamic retired instruction counts strictly <= the exact charged Ir bounds in PROF_H6.
"""
from __future__ import annotations

import os
import random
import re
from typing import Dict, List, Tuple

from crt7_proth122 import (
    EXPLICIT_CRT7_INV_M_J,
    P_INV_NEG_BLS,
    P_LIMBS_BLS,
    _EXPLICIT_CRT7,
    _dj_of,
    _shoup_pair,
    explicit_crt7_preweighted_mod_p,
    fwd_modq7_normal_limbs,
    mont122_proth_mul_lazy,
    ntt_1d_shoup_r8_lazy_dif,
    ntt_1d_shoup_r8_lazy_dit,
    poly_mul_shoup_r8_modq,
    red6_pm_proth122,
    reduce_4q_to_q,
    shoup15_proth122,
    shoup_wp_barrett129,
)
from ledger import (
    BLS_P,
    CERTIFIED_CRT7_PRIMES,
    PROF_H6,
    _bpc_pass_stages,
    pass_twid_entries_and_layers,
)

_MASK64 = (1 << 64) - 1
_MASK32 = (1 << 32) - 1

ALLOWED_SCALAR_ARMV8 = frozenset({
    "adc", "adcs", "add", "adds", "and", "b.ne", "cbz", "cmn", "cmp", "csel",
    "extr", "ldp", "ldr", "lsl", "lsr", "madd", "mov", "mul", "neg", "ret",
    "sbc", "sbcs", "stp", "str", "sub", "subs", "umaddl", "umulh",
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
    and zero mid-function alignment directives (zero executed alignment NOPs)."""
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
            cur: List[str] = []
            depth = 0
            for ch in parts[1]:
                if ch == "[":
                    depth += 1
                    cur.append(ch)
                elif ch == "]":
                    depth -= 1
                    cur.append(ch)
                elif ch == "," and depth == 0:
                    ops.append("".join(cur).strip())
                    cur = []
                else:
                    cur.append(ch)
            if cur:
                ops.append("".join(cur).strip())
        insns.append((mnem, ops, raw.strip()))
    for _, ops, _ in insns:
        for op in ops:
            _check_operand_scalar_only(op, labels)
    return insns, labels


def count_loop_body_insns(
    insns: List[Tuple[str, List[str], str]], labels: Dict[str, int], start_label: str
) -> int:
    """Count exact static scalar instructions from `start_label` through its closing `b.ne start_label`."""
    idx = labels[start_label]
    cnt = 0
    while idx < len(insns):
        mnem, ops, _ = insns[idx]
        cnt += 1
        if mnem == "b.ne" and ops and ops[0] == start_label:
            return cnt
        idx += 1
    raise ValueError(f"Closing branch for {start_label!r} not found")


class Arm64ScalarEmulator:
    """Exact 64-bit little-endian scalar ARMv8.0-A instruction-set emulator."""

    def __init__(self) -> None:
        self.regs: Dict[str, int] = {f"x{i}": 0 for i in range(31)}
        self.regs["sp"] = 0x100000
        self.mem: Dict[int, int] = {}
        self.C = 0
        self.Z = 0
        self.dyn_insns = 0

    def get_r(self, name: str) -> int:
        if name in ("xzr", "wzr"):
            return 0
        if name.startswith("w"):
            return self.regs["x" + name[1:]] & _MASK32
        return self.regs[name] & _MASK64

    def set_r(self, name: str, val: int) -> None:
        if name in ("xzr", "wzr"):
            return
        if name.startswith("w"):
            self.regs["x" + name[1:]] = val & _MASK32
        else:
            self.regs[name] = val & _MASK64

    @staticmethod
    def _imm(s: str) -> int:
        s = s.strip()
        if s.startswith("#"):
            s = s[1:]
        return int(s, 0)

    def load64(self, addr: int) -> int:
        if addr & 7:
            raise ValueError(f"Unaligned 64-bit load at {addr:#x}")
        return self.mem.get(addr, 0)

    def store64(self, addr: int, val: int) -> None:
        if addr & 7:
            raise ValueError(f"Unaligned 64-bit store at {addr:#x}")
        self.mem[addr] = val & _MASK64

    def _eval_mem(self, ops: List[str], start_idx: int) -> int:
        s = ops[start_idx]
        pre = s.endswith("!")
        if pre:
            s = s[:-1]
        inner = [p.strip() for p in s[1:-1].split(",")]
        base_reg = inner[0]
        base = self.get_r(base_reg)
        off = 0
        if len(inner) == 2:
            off = self._imm(inner[1]) if inner[1].startswith("#") else self.get_r(inner[1])
        elif len(inner) == 3:
            idx_v = self.get_r(inner[1])
            sh = inner[2].lower()
            if not sh.startswith("lsl "):
                raise ValueError(f"Unsupported address shift {sh!r}")
            off = idx_v << self._imm(sh[4:])
        addr = (base + off) & _MASK64
        if pre:
            self.set_r(base_reg, addr)
        elif start_idx + 1 < len(ops):
            post = self._imm(ops[start_idx + 1])
            self.set_r(base_reg, (base + post) & _MASK64)
        return addr

    def _eval_op2(self, ops: List[str], idx: int) -> int:
        s = ops[idx]
        v = (self._imm(s) & _MASK64) if s.startswith("#") else self.get_r(s)
        if idx + 1 < len(ops):
            sh = ops[idx + 1].lower()
            if sh.startswith("lsl "):
                v = (v << self._imm(sh[4:])) & _MASK64
            elif sh.startswith("lsr "):
                v = (v >> self._imm(sh[4:])) & _MASK64
        return v

    def run(
        self,
        insns: List[Tuple[str, List[str], str]],
        labels: Dict[str, int],
        entry_label: str,
        max_steps: int = 500000,
    ) -> int:
        pc = labels[entry_label]
        self.dyn_insns = 0
        while self.dyn_insns < max_steps:
            mnem, ops, raw = insns[pc]
            self.dyn_insns += 1
            if mnem == "ret":
                return self.dyn_insns
            if mnem == "mov":
                v = self._imm(ops[1]) if ops[1].startswith("#") else self.get_r(ops[1])
                self.set_r(ops[0], v)
            elif mnem in ("add", "adds"):
                s = self.get_r(ops[1]) + self._eval_op2(ops, 2)
                self.set_r(ops[0], s)
                if mnem == "adds":
                    self.C = 1 if s > _MASK64 else 0
                    self.Z = 1 if (s & _MASK64) == 0 else 0
            elif mnem == "cmn":
                s = self.get_r(ops[0]) + self._eval_op2(ops, 1)
                self.C = 1 if s > _MASK64 else 0
                self.Z = 1 if (s & _MASK64) == 0 else 0
            elif mnem in ("adc", "adcs"):
                s = self.get_r(ops[1]) + self.get_r(ops[2]) + self.C
                self.set_r(ops[0], s)
                if mnem == "adcs":
                    self.C = 1 if s > _MASK64 else 0
                    self.Z = 1 if (s & _MASK64) == 0 else 0
            elif mnem in ("sub", "subs"):
                s = self.get_r(ops[1]) + (self._eval_op2(ops, 2) ^ _MASK64) + 1
                self.set_r(ops[0], s)
                if mnem == "subs":
                    self.C = 1 if s > _MASK64 else 0
                    self.Z = 1 if (s & _MASK64) == 0 else 0
            elif mnem == "cmp":
                s = self.get_r(ops[0]) + (self._eval_op2(ops, 1) ^ _MASK64) + 1
                self.C = 1 if s > _MASK64 else 0
                self.Z = 1 if (s & _MASK64) == 0 else 0
            elif mnem in ("sbc", "sbcs"):
                s = self.get_r(ops[1]) + (self.get_r(ops[2]) ^ _MASK64) + self.C
                self.set_r(ops[0], s)
                if mnem == "sbcs":
                    self.C = 1 if s > _MASK64 else 0
                    self.Z = 1 if (s & _MASK64) == 0 else 0
            elif mnem == "neg":
                self.set_r(ops[0], (-self.get_r(ops[1])) & _MASK64)
            elif mnem == "mul":
                self.set_r(ops[0], (self.get_r(ops[1]) * self.get_r(ops[2])) & _MASK64)
            elif mnem == "umulh":
                self.set_r(ops[0], (self.get_r(ops[1]) * self.get_r(ops[2])) >> 64)
            elif mnem in ("madd", "umaddl"):
                self.set_r(ops[0], (self.get_r(ops[1]) * self.get_r(ops[2]) + self.get_r(ops[3])) & _MASK64)
            elif mnem == "and":
                b = self._imm(ops[2]) if ops[2].startswith("#") else self.get_r(ops[2])
                self.set_r(ops[0], self.get_r(ops[1]) & b)
            elif mnem == "lsl":
                self.set_r(ops[0], (self.get_r(ops[1]) << self._imm(ops[2])) & _MASK64)
            elif mnem == "lsr":
                self.set_r(ops[0], self.get_r(ops[1]) >> self._imm(ops[2]))
            elif mnem == "extr":
                hi, lo, lsb = self.get_r(ops[1]), self.get_r(ops[2]), self._imm(ops[3])
                self.set_r(ops[0], (((hi << 64) | lo) >> lsb) & _MASK64)
            elif mnem == "csel":
                cond = ops[3].lower()
                take = (
                    (self.C == 1) if cond == "hs"
                    else (self.C == 0) if cond == "lo"
                    else (self.Z == 1) if cond == "eq"
                    else (self.Z == 0)
                )
                self.set_r(ops[0], self.get_r(ops[1]) if take else self.get_r(ops[2]))
            elif mnem == "ldr":
                self.set_r(ops[0], self.load64(self._eval_mem(ops, 1)))
            elif mnem == "str":
                self.store64(self._eval_mem(ops, 1), self.get_r(ops[0]))
            elif mnem == "ldp":
                addr = self._eval_mem(ops, 2)
                self.set_r(ops[0], self.load64(addr))
                self.set_r(ops[1], self.load64(addr + 8))
            elif mnem == "stp":
                addr = self._eval_mem(ops, 2)
                self.store64(addr, self.get_r(ops[0]))
                self.store64(addr + 8, self.get_r(ops[1]))
            elif mnem == "cbz":
                if self.get_r(ops[0]) == 0:
                    pc = labels[ops[1]]
                    continue
            elif mnem == "b.ne":
                if self.Z == 0:
                    pc = labels[ops[0]]
                    continue
            else:
                raise ValueError(f"Unhandled instruction: {mnem} ({raw})")
            pc += 1
        raise RuntimeError(f"Emulation exceeded {max_steps} steps in {entry_label}")


_R8_ASM_CACHE: Tuple[List[Tuple[str, List[str], str]], Dict[str, int]] | None = None


def _load_r8_asm() -> Tuple[List[Tuple[str, List[str], str]], Dict[str, int]]:
    global _R8_ASM_CACHE
    if _R8_ASM_CACHE is None:
        here = os.path.dirname(os.path.abspath(__file__))
        _R8_ASM_CACHE = parse_and_audit_scalar_asm(os.path.join(here, "r8_kernels.s"))
    return _R8_ASM_CACHE


def run_twid_build_loop_asm(
    w_init: int,
    step_pair: Tuple[int, int],
    count: int,
    stride_bytes: int,
    q_p: int,
) -> Tuple[List[Tuple[int, int]], int]:
    """Execute bundled native scalar ARMv8.0-A _shoup_twid_build_loop_asm to emit `count`
    (w, w'=floor(w*2^128/q)) entries at byte spacing `stride_bytes` using Barrett-129 R_lo."""
    ins_r8, lbl_r8 = _load_r8_asm()
    R_lo = ((1 << 250) // q_p) - (1 << 128)
    cpu = Arm64ScalarEmulator()
    p_out, p_w, p_step, p_rlo = 0x10000, 0x40000, 0x41000, 0x42000
    cpu.store64(p_w, w_init & _MASK64)
    cpu.store64(p_w + 8, w_init >> 64)
    cpu.store64(p_step, step_pair[0] & _MASK64)
    cpu.store64(p_step + 8, step_pair[0] >> 64)
    cpu.store64(p_step + 16, step_pair[1] & _MASK64)
    cpu.store64(p_step + 24, step_pair[1] >> 64)
    cpu.store64(p_rlo, R_lo & _MASK64)
    cpu.store64(p_rlo + 8, R_lo >> 64)
    cpu.regs["x0"], cpu.regs["x1"], cpu.regs["x2"] = p_out, count, stride_bytes
    cpu.regs["x3"], cpu.regs["x4"], cpu.regs["x5"], cpu.regs["x6"] = p_w, p_step, p_rlo, q_p >> 64
    dyn = cpu.run(ins_r8, lbl_r8, "_shoup_twid_build_loop_asm")
    out: List[Tuple[int, int]] = []
    for i in range(count):
        off = p_out + i * stride_bytes
        w_v = cpu.load64(off) | (cpu.load64(off + 8) << 64)
        wp_v = cpu.load64(off + 16) | (cpu.load64(off + 24) << 64)
        out.append((w_v, wp_v))
    return out, dyn


def run_r8_layer_asm(
    vec: List[int],
    s8: int,
    flat_tw: List[List[Tuple[int, int]]],
    w8_consts: Tuple[Tuple[int, int], Tuple[int, int], Tuple[int, int]],
    mode: str,
    q_p: int,
) -> Tuple[List[int], int]:
    """Execute bundled native scalar ARMv8.0-A _r8_dif_asm / _r8_dit_asm / _r8_dit_m1_skip_asm
    directly on a precomputed flat per-node twiddle table `flat_tw[k][0..6]` (zero pow() inside)."""
    ins_r8, lbl_r8 = _load_r8_asm()
    n_len = len(vec)
    step = s8 << 3
    n_blocks = n_len // step
    d_p = _dj_of(q_p)
    cpu = Arm64ScalarEmulator()
    p_arr, p_tw, p_w8 = 0x10000, 0x20000, 0x30000
    for idx, v in enumerate(vec):
        cpu.store64(p_arr + 16 * idx, v & _MASK64)
        cpu.store64(p_arr + 16 * idx + 8, v >> 64)
    for t_i, (w, wp) in enumerate(w8_consts):
        cpu.store64(p_w8 + 32 * t_i, w & _MASK64)
        cpu.store64(p_w8 + 32 * t_i + 8, w >> 64)
        cpu.store64(p_w8 + 32 * t_i + 16, wp & _MASK64)
        cpu.store64(p_w8 + 32 * t_i + 24, wp >> 64)
    if mode == "m1_skip":
        cpu.regs["x0"], cpu.regs["x1"], cpu.regs["x2"], cpu.regs["x3"] = p_arr, n_blocks, p_w8, q_p >> 64
        n_dyn = cpu.run(ins_r8, lbl_r8, "_r8_dit_m1_skip_asm")
    else:
        for k in range(s8):
            row = flat_tw[k]
            for e in range(7):
                w, wp = row[e]
                off = p_tw + (k * 7 + e) * 32
                cpu.store64(off, w & _MASK64)
                cpu.store64(off + 8, w >> 64)
                cpu.store64(off + 16, wp & _MASK64)
                cpu.store64(off + 24, wp >> 64)
        cpu.regs["x0"], cpu.regs["x1"], cpu.regs["x2"], cpu.regs["x3"] = p_arr, s8, n_blocks, step * 16
        cpu.regs["x4"], cpu.regs["x5"], cpu.regs["x6"], cpu.regs["x7"] = p_tw, p_w8, q_p >> 64, d_p
        n_dyn = cpu.run(ins_r8, lbl_r8, "_r8_dif_asm" if mode == "dif" else "_r8_dit_asm")
    out = [cpu.load64(p_arr + 16 * idx) | (cpu.load64(p_arr + 16 * idx + 8) << 64) for idx in range(n_len)]
    return out, n_dyn


def verify_arm64_scalar_kernels() -> Dict:
    """Audit and dynamically execute all bundled scalar ARMv8.0-A .s kernels against PROF_H6 bounds
    across all 7 certified CRT primes and extremal lazy-limb / carry-wrap input domains."""
    here = os.path.dirname(os.path.abspath(__file__))
    qs, inv_M_j, _, C_limbs, Mk_limbs, fwd_w_fast = _EXPLICIT_CRT7
    rng = random.Random(20261217)

    # 1. fwd_modq7_asm.s (121/128/128/4b normal-domain split -> 7x [0, 3.501*q_j))
    ins_fwd, lbl_fwd = parse_and_audit_scalar_asm(os.path.join(here, "fwd_modq7_asm.s"))
    fwd_inputs = [
        0, 1, BLS_P - 1, (1 << 121) - 1, (1 << 249) - 1, (1 << 377) - 1, (1 << 380) - 1,
    ] + [rng.randrange(BLS_P) for _ in range(16)]
    fwd_dyn = 0
    for x in fwd_inputs:
        cpu = Arm64ScalarEmulator()
        px, pp, po = 0x1000, 0x2000, 0x3000
        for i in range(6):
            cpu.store64(px + 8 * i, (x >> (64 * i)) & _MASK64)
        for j, (q, (w1, w2, w3)) in enumerate(zip(qs, fwd_w_fast)):
            base = pp + 64 * j
            for k, v in enumerate((w1 & _MASK64, w1 >> 64, w2 & _MASK64, w2 >> 64, w3 & _MASK64, w3 >> 64, q >> 64, 0)):
                cpu.store64(base + 8 * k, v)
        cpu.regs["x0"], cpu.regs["x1"], cpu.regs["x2"] = px, pp, po
        fwd_dyn = cpu.run(ins_fwd, lbl_fwd, "fwd_modq7_asm")
        got = [cpu.load64(po + 16 * j) | (cpu.load64(po + 16 * j + 8) << 64) for j in range(7)]
        if got != fwd_modq7_normal_limbs(x):
            raise ValueError(f"fwd_modq7_asm.s output mismatch at x={x}")
        for j, (val_j, q_j) in enumerate(zip(got, qs)):
            if not (0 <= val_j < 4 * q_j and (val_j - x) % q_j == 0):
                raise ValueError(f"fwd_modq7_asm.s bound/residue mismatch at j={j}")
    if fwd_dyn != 433 or fwd_dyn > PROF_H6.ir_fwd_modq7:
        raise ValueError(f"fwd_modq7_asm dyn_insns={fwd_dyn} > charged {PROF_H6.ir_fwd_modq7}")

    # 2. explicit_crt7_asm.s (direct preweighted [0, 7*q_j)^7 + limb-6->limb-7 carry-wrap fuzz across j=1..6)
    ins_crt, lbl_crt = parse_and_audit_scalar_asm(os.path.join(here, "explicit_crt7_asm.s"))
    Q_all = 1
    for q in qs:
        Q_all *= q
    M_j = [Q_all // q for q in qs]
    C_ints = [sum(C_limbs[j][i] << (64 * i) for i in range(6)) for j in range(7)]
    P6 = 1
    for q in qs[:6]:
        P6 *= q
    X_48 = sum(((-M_j[j]) % qs[j]) * (P6 // qs[j]) * pow(P6 // qs[j], -1, qs[j]) for j in range(6)) % P6
    X_max = 2 * (1 << 79) * (BLS_P - 1) ** 2

    # Construct limb-6 carry-wrap tests forcing accumulator limb 6 == 2^64 - 1 before EACH prime j = 1..6!
    crt_cases = [
        ([0] * 7, 0),
        ([6 * q for q in qs], 0),
        ([((X_48 * EXPLICIT_CRT7_INV_M_J[j]) % qs[j]) + 6 * qs[j] for j in range(7)], X_48 % BLS_P),
        ([(((X_max - 1) * EXPLICIT_CRT7_INV_M_J[j]) % qs[j]) + 6 * qs[j] for j in range(7)], (X_max - 1) % BLS_P),
        ([((BLS_P - 1) * EXPLICIT_CRT7_INV_M_J[j]) % qs[j] for j in range(7)], BLS_P - 1),
        ([4082348707754950076009, 1, 0, 0, 0, 0, 0], (4082348707754950076009 * M_j[0] + M_j[1]) % BLS_P),
    ]
    # Force limb 6 == 2^64 - 1 right before u_j_lo * C_j for every j in 1..6!
    for j_tgt in range(1, 7):
        # Choose u_0 so (u_0 * C_0) has limb 6 == 2^64 - 1, then add u_{j_tgt} = (1<<64) - 1 (or 1..7)
        target_lo = (1 << 448) - (1 << 384)
        u0_c = (target_lo + C_ints[0] - 1) // C_ints[0]
        while ((u0_c * C_ints[0]) >> 384) & _MASK64 != _MASK64:
            u0_c += 1
        u_vec = [0] * 7
        u_vec[0] = u0_c
        u_vec[j_tgt] = 1
        X_v = sum(u_vec[j] * M_j[j] for j in range(7))
        assert X_v < X_max
        crt_cases.append((u_vec, X_v % BLS_P))
    # Plus 20 seeded extremal randomized vectors across full preweighted [0, 7*q_j)^7 domain
    for _ in range(20):
        X_r = rng.randrange(X_max)
        u_vec = [((X_r * EXPLICIT_CRT7_INV_M_J[j]) % qs[j]) + rng.randrange(7) * qs[j] for j in range(7)]
        crt_cases.append((u_vec, X_r % BLS_P))

    # Pre-populate constant memory image once for fast emulation across all CRT7 cases
    pu, pC, pMk, pp, pout = 0x1000, 0x2000, 0x4000, 0x8000, 0x9000
    crt_base_mem = {}
    for j in range(7):
        for i in range(6):
            crt_base_mem[pC + 48 * j + 8 * i] = C_limbs[j][i]
    for k in range(56):
        for i in range(6):
            crt_base_mem[pMk + 48 * k + 8 * i] = Mk_limbs[k][i]
    for i in range(6):
        crt_base_mem[pp + 8 * i] = P_LIMBS_BLS[i]

    crt_dyn = 0
    for u7, exp_p in crt_cases:
        cpu = Arm64ScalarEmulator()
        cpu.mem.update(crt_base_mem)
        for j in range(7):
            cpu.store64(pu + 16 * j, u7[j] & _MASK64)
            cpu.store64(pu + 16 * j + 8, u7[j] >> 64)
        cpu.regs["x0"], cpu.regs["x1"], cpu.regs["x2"] = pu, pC, pMk
        cpu.regs["x3"], cpu.regs["x4"], cpu.regs["x5"] = pp, P_INV_NEG_BLS, pout
        crt_dyn = cpu.run(ins_crt, lbl_crt, "explicit_crt7_fast_asm")
        got_p = sum(cpu.load64(pout + 8 * i) << (64 * i) for i in range(6))
        if got_p != exp_p or got_p != explicit_crt7_preweighted_mod_p(u7):
            raise ValueError(f"explicit_crt7_asm.s output mismatch: {got_p} != {exp_p} on u7={u7}")
    if crt_dyn != 514 or crt_dyn > PROF_H6.ir_crt7_modp:
        raise ValueError(f"explicit_crt7_asm dyn_insns={crt_dyn} > charged {PROF_H6.ir_crt7_modp}")

    # 3. r8_kernels.s: _r8_dif_asm, _r8_dit_asm, _r8_dit_m1_skip_asm, and _shoup_twid_build_loop_asm
    #    across ALL 7 CERTIFIED CRT PRIMES on extremal lazy-limb domains and Barrett-129 twiddle loops!
    ins_r8, lbl_r8 = _load_r8_asm()
    dif_inner = count_loop_body_insns(ins_r8, lbl_r8, "L_dif_blk_loop")
    dit_inner = count_loop_body_insns(ins_r8, lbl_r8, "L_dit_blk_loop")
    m1_inner = count_loop_body_insns(ins_r8, lbl_r8, "L_m1_blk_loop")
    twid_inner = count_loop_body_insns(ins_r8, lbl_r8, "L_twid_loop")

    def _run_r8(vec: List[int], s8: int, mode: str, q_p: int, g_p: int) -> Tuple[List[int], int]:
        n_len = len(vec)
        step = s8 << 3
        n_blocks = n_len // step
        d_p = _dj_of(q_p)
        inv2_p = (q_p + 1) >> 1
        root_loc = pow(g_p, (q_p - 1) // n_len, q_p)
        inv_root_loc = pow(root_loc, -1, q_p)
        r_base = root_loc if mode == "dif" else inv_root_loc
        w8_1 = pow(r_base, n_len // 8, q_p)
        w8_2 = pow(r_base, n_len // 4, q_p)
        w8_3 = pow(r_base, (3 * n_len) // 8, q_p)
        w4_p = _shoup_pair(w8_2, q_p)
        cp_p = _shoup_pair(((w8_1 + w8_3) * inv2_p) % q_p, q_p)
        cm_p = _shoup_pair(((w8_1 - w8_3) * inv2_p) % q_p, q_p)
        cpu = Arm64ScalarEmulator()
        p_arr, p_tw, p_w8 = 0x10000, 0x20000, 0x30000
        for idx, v in enumerate(vec):
            cpu.store64(p_arr + 16 * idx, v & _MASK64)
            cpu.store64(p_arr + 16 * idx + 8, v >> 64)
        for t_i, (w, wp) in enumerate((w4_p, cp_p, cm_p)):
            cpu.store64(p_w8 + 32 * t_i, w & _MASK64)
            cpu.store64(p_w8 + 32 * t_i + 8, w >> 64)
            cpu.store64(p_w8 + 32 * t_i + 16, wp & _MASK64)
            cpu.store64(p_w8 + 32 * t_i + 24, wp >> 64)
        if mode == "m1_skip":
            cpu.regs["x0"], cpu.regs["x1"], cpu.regs["x2"], cpu.regs["x3"] = p_arr, n_blocks, p_w8, q_p >> 64
            n_dyn = cpu.run(ins_r8, lbl_r8, "_r8_dit_m1_skip_asm")
        else:
            w_step = pow(r_base, n_len // step, q_p)
            for k in range(s8):
                for e in range(1, 8):
                    w, wp = _shoup_pair(pow(w_step, e * k, q_p), q_p)
                    off = p_tw + (k * 7 + (e - 1)) * 32
                    cpu.store64(off, w & _MASK64)
                    cpu.store64(off + 8, w >> 64)
                    cpu.store64(off + 16, wp & _MASK64)
                    cpu.store64(off + 24, wp >> 64)
            cpu.regs["x0"], cpu.regs["x1"], cpu.regs["x2"], cpu.regs["x3"] = p_arr, s8, n_blocks, step * 16
            cpu.regs["x4"], cpu.regs["x5"], cpu.regs["x6"], cpu.regs["x7"] = p_tw, p_w8, q_p >> 64, d_p
            n_dyn = cpu.run(ins_r8, lbl_r8, "_r8_dif_asm" if mode == "dif" else "_r8_dit_asm")
        out = [cpu.load64(p_arr + 16 * idx) | (cpu.load64(p_arr + 16 * idx + 8) << 64) for idx in range(n_len)]
        return out, n_dyn

    dif_n8_dyn = dit_n8_dyn = m1_n8_dyn = 0
    dif_nblk1_dyn = dif_nblk8_dyn = dit_nblk8_dyn = dit_nblk1_dyn = m1_n64_dyn = 0
    n_r8_extremal_vectors = 0

    for p_idx, (_, q_p, g_p) in enumerate(CERTIFIED_CRT7_PRIMES):
        max_lazy = 4 * q_p - 1
        max_mont = mont122_proth_mul_lazy(max_lazy, max_lazy, q_p)
        assert max_mont < (5 * q_p) // 4

        # (3a) N = 8 extremal lazy-limb fuzz across ALL 7 primes: all-max, alternating max/0, and random [0, 4*q_p)
        root8 = pow(g_p, (q_p - 1) // 8, q_p)
        inv8 = pow(8, -1, q_p)
        sc8_r = (inv8 * (1 << 128)) % q_p
        n8_cases = [
            [max_lazy] * 8,
            [max_lazy if (i % 2 == 0) else 0 for i in range(8)],
            [0 if (i % 2 == 0) else max_lazy for i in range(8)],
            [rng.randrange(4 * q_p) for _ in range(8)],
            [rng.randrange(4 * q_p) for _ in range(8)],
        ]
        max_dit = 32 * q_p - 1
        for v_a in n8_cases:
            fa8, dif_n8_dyn = _run_r8(v_a, 1, "dif", q_p, g_p)
            if fa8 != ntt_1d_shoup_r8_lazy_dif(v_a, q_p, root8) or any(v >= 4 * q_p for v in fa8):
                raise ValueError(f"_r8_dif_asm N=8 extremal mismatch on prime {p_idx}")
            dit8, dit_n8_dyn = _run_r8(fa8, 1, "dit", q_p, g_p)
            if [(v * inv8) % q_p for v in dit8] != [v % q_p for v in v_a] or any(v >= 32 * q_p for v in dit8):
                raise ValueError(f"_r8_dit_asm N=8 roundtrip mismatch on prime {p_idx}")
            n_r8_extremal_vectors += 1

        # Extremal [0, 32*q_p) direct inputs to _r8_dit_asm across ALL 7 primes (exact DIT input/output domain!)
        for v_d in ([max_dit] * 8, [max_dit if (i % 2 == 0) else 0 for i in range(8)], [0 if (i % 2 == 0) else max_dit for i in range(8)]):
            dit_ext, _ = _run_r8(v_d, 1, "dit", q_p, g_p)
            py_dit_ext = ntt_1d_shoup_r8_lazy_dit(v_d, q_p, root8, final_cond_sub=True)
            if [(v * inv8) % q_p for v in dit_ext] != py_dit_ext or any(v >= 32 * q_p for v in dit_ext):
                raise ValueError(f"_r8_dit_asm N=8 extremal [0,32q) mismatch on prime {p_idx}")
            n_r8_extremal_vectors += 1

        # Extremal [0, 1.25*q_p) direct inputs to _r8_dit_m1_skip_asm across ALL 7 primes
        for v_m1 in ([max_mont] * 8, [max_mont if (i % 2 == 0) else 0 for i in range(8)]):
            skip_ext, m1_n8_dyn = _run_r8(v_m1, 1, "m1_skip", q_p, g_p)
            dit_ref, _ = _run_r8(v_m1, 1, "dit", q_p, g_p)
            if [v % q_p for v in skip_ext] != [v % q_p for v in dit_ref] or any(v >= 32 * q_p for v in skip_ext):
                raise ValueError(f"_r8_dit_m1_skip_asm N=8 extremal mismatch on prime {p_idx}")
            n_r8_extremal_vectors += 1
        v8_a = [max_lazy if (i % 2 == 0) else rng.randrange(4 * q_p) for i in range(8)]
        v8_b = [max_lazy if (i % 3 == 0) else rng.randrange(4 * q_p) for i in range(8)]
        fa8, _ = _run_r8(v8_a, 1, "dif", q_p, g_p)
        fb8, _ = _run_r8(v8_b, 1, "dif", q_p, g_p)
        fc8 = [mont122_proth_mul_lazy(fa8[i], fb8[i], q_p) for i in range(8)]
        skip8, m1_n8_dyn = _run_r8(fc8, 1, "m1_skip", q_p, g_p)
        if [(v * sc8_r) % q_p for v in skip8] != poly_mul_shoup_r8_modq(v8_a, v8_b, 8, q_p, g_p, final_cond_sub=True):
            raise ValueError(f"_r8_dit_m1_skip_asm N=8 conv mismatch on prime {p_idx}")

        # (3b) Full two-stage N = 64 ((s8=8, n_blocks=1) and (s8=1, n_blocks=8)) on extremal lazy inputs across ALL 7 primes!
        N = 64
        root_N = pow(g_p, (q_p - 1) // N, q_p)
        vec_a = [max_lazy if (i % 4 == 0) else (0 if i % 4 == 1 else rng.randrange(4 * q_p)) for i in range(N)]
        vec_b = [max_lazy if (i % 3 == 0) else (0 if i % 5 == 0 else rng.randrange(4 * q_p)) for i in range(N)]
        fa1, dif_nblk1_dyn = _run_r8(vec_a, 8, "dif", q_p, g_p)
        fa2, dif_nblk8_dyn = _run_r8(fa1, 1, "dif", q_p, g_p)
        if fa2 != ntt_1d_shoup_r8_lazy_dif(vec_a, q_p, root_N) or any(v >= 4 * q_p for v in fa2):
            raise ValueError(f"_r8_dif_asm N=64 mismatch on prime {p_idx}")
        fb1, _ = _run_r8(vec_b, 8, "dif", q_p, g_p)
        fb2, _ = _run_r8(fb1, 1, "dif", q_p, g_p)

        dit1, dit_nblk8_dyn = _run_r8(fa2, 1, "dit", q_p, g_p)
        dit2, dit_nblk1_dyn = _run_r8(dit1, 8, "dit", q_p, g_p)
        inv_N = pow(N, -1, q_p)
        if [(v * inv_N) % q_p for v in dit2] != [v % q_p for v in vec_a] or any(v >= 32 * q_p for v in dit2):
            raise ValueError(f"_r8_dit_asm N=64 roundtrip mismatch on prime {p_idx}")

        fc = [mont122_proth_mul_lazy(fa2[i], fb2[i], q_p) for i in range(N)]
        skip1, m1_n64_dyn = _run_r8(fc, 1, "m1_skip", q_p, g_p)
        skip2, _ = _run_r8(skip1, 8, "dit", q_p, g_p)
        sc_r = (inv_N * (1 << 128)) % q_p
        got_conv = [(v * sc_r) % q_p for v in skip2]
        exp_conv = poly_mul_shoup_r8_modq(vec_a, vec_b, N, q_p, g_p, final_cond_sub=True)
        if got_conv != exp_conv or any(v >= 32 * q_p for v in skip2):
            raise ValueError(f"_r8_dit_m1_skip_asm N=64 conv mismatch on prime {p_idx}")

    # 4. Dynamically audit _shoup_twid_build_loop_asm across ALL 7 CRT primes (extremal w=0, 1, q-1, random; count=1, 4, 8)
    twid_cnt1_dyn = 0
    twid_cnt8_dyn = 0
    twid_entries_verified = 0
    for p_idx, (_, q_p, g_p) in enumerate(CERTIFIED_CRT7_PRIMES):
        step_root = pow(g_p, (q_p - 1) // 64, q_p)
        for w0_init, step_w, cnt, stride in (
            (0, q_p - 1, 1, 32),
            (1, q_p - 1, 4, 224),
            (q_p - 1, q_p - 1, 8, 32),
            (rng.randrange(q_p), step_root, 8, 224),
        ):
            got_pairs, dyn_t = run_twid_build_loop_asm(w0_init, _shoup_pair(step_w, q_p), cnt, stride, q_p)
            if dyn_t != 19 + twid_inner * cnt:
                raise ValueError(f"_shoup_twid_build_loop_asm dyn={dyn_t} != {19 + twid_inner * cnt}")
            if cnt == 1:
                twid_cnt1_dyn = dyn_t
            if cnt == 8:
                twid_cnt8_dyn = dyn_t
            cur_w = w0_init
            for got_w, got_wp in got_pairs:
                if got_w != cur_w or got_wp != ((cur_w << 128) // q_p):
                    raise ValueError(f"_shoup_twid_build_loop_asm mismatch on prime {p_idx}")
                cur_w = (cur_w * step_w) % q_p
                twid_entries_verified += 1
    if twid_inner != 57 or twid_cnt1_dyn != 76 or twid_cnt1_dyn > PROF_H6.ir_shoup_twid_build:
        raise ValueError(f"Twiddle builder kernel bound violated: inner={twid_inner}, cnt1={twid_cnt1_dyn}")

    # Verify exact closed-form dynamic counts and universal geometric-sum pass bound for ALL (s8, n_blocks) >= (1, 1):
    # Across k_r8 >= 1 R8 stages in a local pass, sum_j (14 * s8_j) <= 14 * (8/7) * (N_loc/8) = 16 * (N_loc/8) exactly.
    proepi = PROF_H6.ir_r8_call_proepi
    r8_inner_ub = PROF_H6.ir_r8_inner_per8
    r8_geom_ub = PROF_H6.ir_r8_s8_geom_per8
    m1_inner_ub = r8_inner_ub - PROF_H6.ir_intt_s1_save_per8

    if dif_n8_dyn != 25 + 14 * 1 + dif_inner * 1 or dif_nblk1_dyn != 25 + 14 * 8 + dif_inner * 8 or dif_nblk8_dyn != 25 + 14 * 1 + dif_inner * 8:
        raise ValueError("DIF exact closed-form dynamic instruction formula mismatch")
    if dit_n8_dyn != 25 + 14 * 1 + dit_inner * 1 or dit_nblk1_dyn != 25 + 14 * 8 + dit_inner * 8 or dit_nblk8_dyn != 25 + 14 * 1 + dit_inner * 8:
        raise ValueError("DIT exact closed-form dynamic instruction formula mismatch")
    if m1_n8_dyn != 18 + m1_inner * 1 or m1_n64_dyn != 18 + m1_inner * 8:
        raise ValueError("DIT m=1 skip exact closed-form dynamic instruction formula mismatch")

    if not (
        25 <= proepi
        and 18 <= proepi
        and dif_inner <= r8_inner_ub
        and dit_inner <= r8_inner_ub
        and 14 * 8 <= 7 * r8_geom_ub
        and m1_inner <= m1_inner_ub
        and dif_n8_dyn <= proepi + r8_inner_ub + r8_geom_ub
        and dit_n8_dyn <= proepi + r8_inner_ub + r8_geom_ub
        and m1_n8_dyn <= proepi + m1_inner_ub + r8_geom_ub
        and (dif_nblk1_dyn + dif_nblk8_dyn) <= 2 * proepi + 8 * (2 * r8_inner_ub + r8_geom_ub)
        and (dit_nblk1_dyn + dit_nblk8_dyn) <= 2 * proepi + 8 * (2 * r8_inner_ub + r8_geom_ub)
        and (m1_n64_dyn + dit_nblk1_dyn) <= 2 * proepi + 8 * (2 * r8_inner_ub + r8_geom_ub - PROF_H6.ir_intt_s1_save_per8)
    ):
        raise ValueError("Universal R8 geometric-sum pass instruction upper bound violated")

    return {
        "scalar_armv8_only_audited": True,
        "fwd_modq7_asm_dyn_insns": fwd_dyn,
        "fwd_modq7_asm_charged_ir": PROF_H6.ir_fwd_modq7,
        "fwd_modq7_cases_tested": len(fwd_inputs),
        "explicit_crt7_asm_dyn_insns": crt_dyn,
        "explicit_crt7_asm_charged_ir": PROF_H6.ir_crt7_modp,
        "explicit_crt7_cases_tested": len(crt_cases),
        "r8_primes_fuzzed": len(CERTIFIED_CRT7_PRIMES),
        "r8_extremal_vectors_tested": n_r8_extremal_vectors,
        "r8_call_proepi_charged_ir": proepi,
        "r8_dif_inner_insns": dif_inner,
        "r8_dit_inner_insns": dit_inner,
        "r8_dit_m1_skip_inner_insns": m1_inner,
        "twid_build_loop_inner_insns": twid_inner,
        "twid_build_cnt1_dyn_insns": twid_cnt1_dyn,
        "twid_build_cnt8_dyn_insns": twid_cnt8_dyn,
        "twid_build_charged_ir": PROF_H6.ir_shoup_twid_build,
        "twid_build_entries_verified": twid_entries_verified,
        "r8_dif_n8_dyn_insns": dif_n8_dyn,
        "r8_dit_n8_dyn_insns": dit_n8_dyn,
        "r8_m1_n8_dyn_insns": m1_n8_dyn,
        "r8_n8_charged_ir": proepi + r8_inner_ub + r8_geom_ub,
        "r8_m1_n8_charged_ir": proepi + m1_inner_ub + r8_geom_ub,
        "r8_dif_n64_s8_8_dyn_insns": dif_nblk1_dyn,
        "r8_dit_n64_s8_8_dyn_insns": dit_nblk1_dyn,
        "r8_dif_n64_s8_1_dyn_insns": dif_nblk8_dyn,
        "r8_dit_n64_s8_1_dyn_insns": dit_nblk8_dyn,
        "r8_m1_n64_dyn_insns": m1_n64_dyn,
        "r8_dif_n64_2stage_dyn_insns": dif_nblk1_dyn + dif_nblk8_dyn,
        "r8_dif_n64_2stage_charged_ir": 2 * proepi + 8 * (2 * r8_inner_ub + r8_geom_ub),
        "r8_charged_inner_per8": r8_inner_ub,
        "r8_charged_geom_s8_per8": r8_geom_ub,
        "r8_m1_skip_charged_per8": m1_inner_ub,
        "universal_r8_bound_exact": True,
        "all_native_kernels_exact_and_within_budget": True,
    }


def _tw_pair(w: int, q: int, R_lo: int) -> Tuple[int, int]:
    return (w, shoup_wp_barrett129(w, q, R_lo))


def _tw_mul(a: int, bp: Tuple[int, int], q: int) -> int:
    return reduce_4q_to_q(shoup15_proth122(a, bp[0], bp[1], q), q)


def _build_pass_twiddles_dif(
    log_N: int, s_lo: int, st: int, u_lo: int, q: int, root_N: int, R_lo: int,
    prune_top: int = 0, use_asm_builder: bool = False,
) -> Tuple[List, int]:
    """Iterative Barrett-129 DIF twiddle builder for ONE BPC pass (ZERO pow() in inner k-loop)."""
    layers: List = []
    cnt = 0
    rem_st, jb_top = st, st - 1

    def _emit_lanes(w_layer: int, s_cnt: int, n_lanes: int) -> List[List[Tuple[int, int]]]:
        w_base = pow(w_layer, u_lo, q)
        w_step = pow(w_layer, 1 << s_lo, q)
        wb_p, ws_p = _tw_pair(w_base, q, R_lo), _tw_pair(w_step, q, R_lo)
        cur = [w_base]
        step_p = [ws_p]
        for _ in range(1, n_lanes):
            cur.append(_tw_mul(cur[-1], wb_p, q))
            step_p.append(_tw_pair(_tw_mul(step_p[-1][0], ws_p, q), q, R_lo))
        if use_asm_builder and n_lanes == 7:
            cols = [run_twid_build_loop_asm(cur[e], step_p[e], s_cnt, 224, q)[0] for e in range(7)]
            return [[cols[e][k] for e in range(7)] for k in range(s_cnt)]
        flat: List[List[Tuple[int, int]]] = []
        for _k in range(s_cnt):
            flat.append([_tw_pair(cur[e], q, R_lo) for e in range(n_lanes)])
            for e in range(n_lanes):
                cur[e] = _tw_mul(cur[e], step_p[e], q)
        return flat

    if prune_top > 0:
        s_t = 1 << (st - prune_top)
        w_layer = pow(root_N, 1 << (log_N - (s_lo + jb_top + 1)), q)
        n_lanes = (1 << prune_top) - 1
        layers.append(("pruned", prune_top, s_t, _emit_lanes(w_layer, s_t, n_lanes)))
        cnt += n_lanes * s_t
        rem_st -= prune_top
        jb_top -= prune_top
    while rem_st >= 3:
        s8 = 1 << (rem_st - 3)
        w_layer = pow(root_N, 1 << (log_N - (s_lo + jb_top + 1)), q)
        layers.append(("r8", s8, _emit_lanes(w_layer, s8, 7)))
        cnt += 7 * s8
        rem_st -= 3
        jb_top -= 3
    if rem_st == 2:
        w_layer = pow(root_N, 1 << (log_N - (s_lo + jb_top + 1)), q)
        wb = pow(w_layer, u_lo, q)
        wb_p = _tw_pair(wb, q, R_lo)
        w2 = _tw_mul(wb, wb_p, q)
        w3 = _tw_mul(w2, wb_p, q)
        layers.append(("r4", 1, [_tw_pair(wb, q, R_lo), _tw_pair(w2, q, R_lo), _tw_pair(w3, q, R_lo)]))
        cnt += 3
    elif rem_st == 1:
        w_layer = pow(root_N, 1 << (log_N - (s_lo + jb_top + 1)), q)
        layers.append(("r2", 1, [_tw_pair(pow(w_layer, u_lo, q), q, R_lo)]))
        cnt += 1
    if cnt != (1 << st) - 1:
        raise ValueError(f"DIF pass twiddle count {cnt} != {(1 << st) - 1}")
    return layers, cnt


def _build_pass_twiddles_dit(
    log_N: int, s_lo: int, st: int, u_lo: int, q: int, inv_root_N: int, R_lo: int,
    use_asm_builder: bool = False,
) -> Tuple[List, int]:
    """Iterative Barrett-129 DIT twiddle builder for ONE BPC pass (exact count == 2^st - 1)."""
    layers: List = []
    cnt = 0
    rem = st % 3
    jb_cur = 0
    if rem == 1:
        w_layer = pow(inv_root_N, 1 << (log_N - (s_lo + 1)), q)
        layers.append(("r2", 1, [_tw_pair(pow(w_layer, u_lo, q), q, R_lo)]))
        cnt += 1
        jb_cur = 1
    elif rem == 2:
        w_layer = pow(inv_root_N, 1 << (log_N - (s_lo + 2)), q)
        wb = pow(w_layer, u_lo, q)
        wb_p = _tw_pair(wb, q, R_lo)
        w2 = _tw_mul(wb, wb_p, q)
        w3 = _tw_mul(w2, wb_p, q)
        layers.append(("r4", 1, [_tw_pair(wb, q, R_lo), _tw_pair(w2, q, R_lo), _tw_pair(w3, q, R_lo)]))
        cnt += 3
        jb_cur = 2
    while jb_cur < st:
        s8 = 1 << jb_cur
        w_layer = pow(inv_root_N, 1 << (log_N - (s_lo + jb_cur + 3)), q)
        w_base = pow(w_layer, u_lo, q)
        w_step = pow(w_layer, 1 << s_lo, q)
        wb_p, ws_p = _tw_pair(w_base, q, R_lo), _tw_pair(w_step, q, R_lo)
        cur = [w_base]
        step_p = [ws_p]
        for _ in range(1, 7):
            cur.append(_tw_mul(cur[-1], wb_p, q))
            step_p.append(_tw_pair(_tw_mul(step_p[-1][0], ws_p, q), q, R_lo))
        if use_asm_builder:
            cols = [run_twid_build_loop_asm(cur[e], step_p[e], s8, 224, q)[0] for e in range(7)]
            flat = [[cols[e][k] for e in range(7)] for k in range(s8)]
        else:
            flat = []
            for _k in range(s8):
                flat.append([_tw_pair(cur[e], q, R_lo) for e in range(7)])
                for e in range(7):
                    cur[e] = _tw_mul(cur[e], step_p[e], q)
        layers.append(("r8", s8, flat))
        cnt += 7 * s8
        jb_cur += 3
    if cnt != (1 << st) - 1:
        raise ValueError(f"DIT pass twiddle count {cnt} != {(1 << st) - 1}")
    return layers, cnt


def _build_xshift_table_iter(
    log_N: int, k_loc: int, u: int, loc_of: List[Tuple[str, int]], q: int, root_N: int, R_lo: int
) -> List[Tuple[int, int]]:
    """Iterative doubling X-shift twiddle builder (exact N_loc entries, ZERO pow() in j-loop)."""
    ku = 0
    for b in range(log_N):
        if loc_of[b][0] == "u" and ((u >> loc_of[b][1]) & 1):
            ku |= 1 << (log_N - 1 - b)
    u_sh = pow(root_N, ku, q)
    bit_pows = [_tw_pair(1, q, R_lo)] * k_loc
    for b in range(log_N):
        if loc_of[b][0] == "j":
            bit_pows[loc_of[b][1]] = _tw_pair(pow(root_N, 1 << (log_N - 1 - b), q), q, R_lo)
    vals = [u_sh]
    for jb in range(k_loc):
        bp = bit_pows[jb]
        vals.extend([_tw_mul(v, bp, q) for v in vals])
    return [_tw_pair(v, q, R_lo) for v in vals]


def _run_dif_pass_flat(arr: List[int], layers: List, q: int, dj: int, w8_consts: Tuple, use_asm: bool = False) -> List[int]:
    out = list(arr)
    n_loc = len(out)
    q4, q8, q12, q16 = 4 * q, 8 * q, 12 * q, 16 * q
    w8_2, c_plus, c_minus = w8_consts
    for layer in layers:
        kind = layer[0]
        if kind == "pruned":
            _, pt, s_t, flat = layer
            lane_map = ((4, 1), (2, 2), (6, 3), (1, 4), (5, 5), (3, 6), (7, 7)) if pt == 3 else (
                ((2, 1), (1, 2), (3, 3)) if pt == 2 else ((1, 1),)
            )
            for k in range(s_t):
                x0, row = out[k], flat[k]
                out[k] = x0
                for e_idx, lane in lane_map:
                    out[k + lane * s_t] = shoup15_proth122(x0, row[e_idx - 1][0], row[e_idx - 1][1], q)
        elif kind == "r8":
            _, s8, flat = layer
            if use_asm:
                out, _ = run_r8_layer_asm(out, s8, flat, w8_consts, "dif", q)
            else:
                m = s8 << 3
                for start in range(0, n_loc, m):
                    for k in range(s8):
                        row = flat[k]
                        x0, x1, x2, x3 = out[start+k], out[start+k+s8], out[start+k+2*s8], out[start+k+3*s8]
                        x4, x5, x6, x7 = out[start+k+4*s8], out[start+k+5*s8], out[start+k+6*s8], out[start+k+7*s8]
                        u0, u1, u2, u3 = x0 + x4, x1 + x5, x2 + x6, x3 + x7
                        v4 = x0 + q12 - x4
                        v6 = shoup15_proth122(x2 + q4 - x6, w8_2[0], w8_2[1], q)
                        d1, d3 = x1 + q4 - x5, x3 + q4 - x7
                        s = shoup15_proth122(d1 + d3, c_plus[0], c_plus[1], q)
                        t = shoup15_proth122(d1 + q8 - d3, c_minus[0], c_minus[1], q)
                        a0, a1, a2 = u0 + u2, u1 + u3, u0 + q12 - u2
                        a3 = shoup15_proth122(u1 + q8 - u3, w8_2[0], w8_2[1], q)
                        b0, b2, b1, b3 = v4 + v6, v4 + q4 - v6, s + t, s + q4 - t
                        out[start+k]      = red6_pm_proth122(a0 + a1, dj, q)
                        out[start+k+s8]   = shoup15_proth122(a0 + q16 - a1, row[3][0], row[3][1], q)
                        out[start+k+2*s8] = shoup15_proth122(a2 + a3,       row[1][0], row[1][1], q)
                        out[start+k+3*s8] = shoup15_proth122(a2 - a3,       row[5][0], row[5][1], q)
                        out[start+k+4*s8] = shoup15_proth122(b0 + b1,       row[0][0], row[0][1], q)
                        out[start+k+5*s8] = shoup15_proth122(b0 - b1,       row[4][0], row[4][1], q)
                        out[start+k+6*s8] = shoup15_proth122(b2 + b3,       row[2][0], row[2][1], q)
                        out[start+k+7*s8] = shoup15_proth122(b2 - b3,       row[6][0], row[6][1], q)
        elif kind == "r4":
            tw4 = layer[2]
            for start in range(0, n_loc, 4):
                x0, x1, x2, x3 = out[start], out[start+1], out[start+2], out[start+3]
                t0, t1, t2 = x0 + x2, x1 + x3, x0 + q8 - x2
                t3 = shoup15_proth122(x1 + q4 - x3, w8_2[0], w8_2[1], q)
                out[start]   = red6_pm_proth122(t0 + t1, dj, q)
                out[start+1] = shoup15_proth122(t0 + q8 - t1, tw4[1][0], tw4[1][1], q)
                out[start+2] = shoup15_proth122(t2 + t3,      tw4[0][0], tw4[0][1], q)
                out[start+3] = shoup15_proth122(t2 - t3,      tw4[2][0], tw4[2][1], q)
        elif kind == "r2":
            tw2 = layer[2]
            for start in range(0, n_loc, 2):
                a, b = out[start], out[start+1]
                out[start]   = red6_pm_proth122(a + b, dj, q)
                out[start+1] = shoup15_proth122(a + q4 - b, tw2[0][0], tw2[0][1], q)
    return out


def _run_dit_pass_flat(
    arr: List[int], layers: List, q: int, dj: int, iw8_consts: Tuple, skip_m1: bool = False, use_asm: bool = False
) -> List[int]:
    out = list(arr)
    n_loc = len(out)
    q4, q8, q12, q16 = 4 * q, 8 * q, 12 * q, 16 * q
    iw8_2, ic_plus, ic_minus = iw8_consts
    for layer in layers:
        kind = layer[0]
        if kind == "r2":
            tw2 = layer[2]
            for start in range(0, n_loc, 2):
                a = red6_pm_proth122(out[start], dj, q)
                b = shoup15_proth122(out[start+1], tw2[0][0], tw2[0][1], q)
                out[start], out[start+1] = a + b, a + q4 - b
        elif kind == "r4":
            tw4 = layer[2]
            for start in range(0, n_loc, 4):
                y0 = red6_pm_proth122(out[start], dj, q)
                y1 = shoup15_proth122(out[start+1], tw4[1][0], tw4[1][1], q)
                y2 = shoup15_proth122(out[start+2], tw4[0][0], tw4[0][1], q)
                y3 = shoup15_proth122(out[start+3], tw4[2][0], tw4[2][1], q)
                t0, t1, t2 = y0 + y1, y0 + q4 - y1, y2 + y3
                t3 = shoup15_proth122(y2 + q4 - y3, iw8_2[0], iw8_2[1], q)
                out[start], out[start+1] = t0 + t2, t1 + t3
                out[start+2], out[start+3] = t0 + q8 - t2, t1 + q8 - t3
        elif kind == "r8":
            _, s8, flat = layer
            if use_asm:
                out, _ = run_r8_layer_asm(out, s8, flat, iw8_consts, "m1_skip" if (s8 == 1 and skip_m1) else "dit", q)
            else:
                step = s8 << 3
                for start in range(0, n_loc, step):
                    for k in range(s8):
                        if s8 == 1 and skip_m1:
                            y0, y1, y2, y3 = out[start], out[start+1], out[start+2], out[start+3]
                            y4, y5, y6, y7 = out[start+4], out[start+5], out[start+6], out[start+7]
                        else:
                            row = flat[k]
                            y0 = red6_pm_proth122(out[start+k], dj, q)
                            y1 = shoup15_proth122(out[start+k+s8],   row[3][0], row[3][1], q)
                            y2 = shoup15_proth122(out[start+k+2*s8], row[1][0], row[1][1], q)
                            y3 = shoup15_proth122(out[start+k+3*s8], row[5][0], row[5][1], q)
                            y4 = shoup15_proth122(out[start+k+4*s8], row[0][0], row[0][1], q)
                            y5 = shoup15_proth122(out[start+k+5*s8], row[4][0], row[4][1], q)
                            y6 = shoup15_proth122(out[start+k+6*s8], row[2][0], row[2][1], q)
                            y7 = shoup15_proth122(out[start+k+7*s8], row[6][0], row[6][1], q)
                        a0, a1, a2 = y0 + y1, y0 + q16 - y1, y2 + y3
                        a3 = shoup15_proth122(y2 + q4 - y3, iw8_2[0], iw8_2[1], q)
                        b0, b1, b2, d6 = y4 + y5, y4 + q4 - y5, y6 + y7, y6 + q4 - y7
                        u0, u2, u1, u3 = a0 + a2, a0 + q12 - a2, a1 + a3, a1 - a3
                        v4 = b0 + b2
                        v6 = shoup15_proth122(b0 + q8 - b2, iw8_2[0], iw8_2[1], q)
                        s = shoup15_proth122(b1 + d6, ic_plus[0], ic_plus[1], q)
                        t = shoup15_proth122(b1 + q8 - d6, ic_minus[0], ic_minus[1], q)
                        v5, v7 = s + t, s + q4 - t
                        out[start+k], out[start+k+s8] = u0 + v4, u1 + v5
                        out[start+k+2*s8], out[start+k+3*s8] = u2 + v6, u3 + v7
                        out[start+k+4*s8], out[start+k+5*s8] = u0 + q16 - v4, u1 - v5
                        out[start+k+6*s8], out[start+k+7*s8] = u2 - v6, u3 - v7
    return out


def verify_production_twiddle_schedule() -> Dict:
    """End-to-end verification of the production distributed NTT twiddle schedule across changing
    lengths and subcube dimensions using iterative Barrett-129 builders and native ARMv8.0-A kernels."""
    from hypercube_verify import HypercubeNetwork, _hcube_bpc_swap

    rng = random.Random(20261217)
    _, q, g = CERTIFIED_CRT7_PRIMES[0]
    dj = _dj_of(q)
    R_lo = ((1 << 250) // q) - (1 << 128)
    inv2 = (q + 1) >> 1

    # 1. Confirm length-transition non-reuse at u=1, e=5 (N=256 vs N/2=128 on dim=4)
    r256 = pow(g, (q - 1) // 256, q)
    r128 = pow(g, (q - 1) // 128, q)
    l256, _ = _build_pass_twiddles_dif(8, 4, 4, 1, q, r256, R_lo, prune_top=0)
    l128, _ = _build_pass_twiddles_dif(7, 4, 3, 1, q, r128, R_lo, prune_top=0)
    ws_256 = {pair[0] for layer in l256 for row in (layer[2] if layer[0] == "r8" else [layer[2]]) for pair in row}
    if l128[0][2][0][4][0] in ws_256:
        raise ValueError("Expected N/2 u=1, e=5 twiddle to be absent from N=256 Pass-1 table")

    # 2. Verify prune_top=3 slices prune_top=0 bit-for-bit across st in (3,4,5,6) and u_lo in (0,1,7,13)
    r1024 = pow(g, (q - 1) // 1024, q)
    for st in (3, 4, 5, 6):
        for u_lo in (0, 1, 7, 13):
            l0, c0 = _build_pass_twiddles_dif(10, 4, st, u_lo, q, r1024, R_lo, prune_top=0)
            l3, c3 = _build_pass_twiddles_dif(10, 4, st, u_lo, q, r1024, R_lo, prune_top=3)
            if not (c0 == c3 and l0[0][2] == l3[0][3] and l0[1:] == l3[1:]):
                raise ValueError(f"prune_top=3 failed exact slice of prune_top=0 at st={st}, u_lo={u_lo}")

    # 3. Full distributed flat-table BPC multiplications across 10 regimes (2 via native ARMv8.0-A asm!)
    cases = [
        (2, 5, 2, 0, False, False, False),
        (2, 6, 2, 1, False, True,  False),
        (2, 7, 2, 2, False, False, False),
        (3, 6, 3, 0, True,  False, True),
        (3, 7, 3, 3, True,  False, False),
        (4, 7, 2, 0, False, False, True),
        (4, 7, 2, 1, False, True,  False),
        (4, 8, 2, 0, False, False, False),
        (6, 9, 3, 0, True,  False, False),
        (6, 10, 3, 3, True, False, False),
    ]
    R_mont = pow(1 << 128, 1, q)
    native_asm_cases = 0
    for dim, log_N, hb, pt, skip_m1, x_sh, use_asm in cases:
        N, P = 1 << log_N, 1 << dim
        k_loc = log_N - dim
        N_loc = 1 << k_loc
        stages = _bpc_pass_stages(log_N, dim, hb)
        exp_e_dif, _ = pass_twid_entries_and_layers(log_N, dim, hb, pt)
        exp_e_dit, _ = pass_twid_entries_and_layers(log_N, dim, hb, 0)
        root_N = pow(g, (q - 1) // N, q)
        inv_root_N = pow(root_N, -1, q)
        w8_1, w8_2v, w8_3 = pow(root_N, N // 8, q), pow(root_N, N // 4, q), pow(root_N, 3 * N // 8, q)
        w8_c = (_tw_pair(w8_2v, q, R_lo), _tw_pair(((w8_1 + w8_3) * inv2) % q, q, R_lo), _tw_pair(((w8_1 - w8_3) * inv2) % q, q, R_lo))
        iw8_1, iw8_2v, iw8_3 = pow(inv_root_N, N // 8, q), pow(inv_root_N, N // 4, q), pow(inv_root_N, 3 * N // 8, q)
        iw8_c = (_tw_pair(iw8_2v, q, R_lo), _tw_pair(((iw8_1 + iw8_3) * inv2) % q, q, R_lo), _tw_pair(((iw8_1 - iw8_3) * inv2) % q, q, R_lo))

        dif_tbls, dit_tbls = [], []
        for u in range(P):
            if len(stages) == 2:
                l1, c1 = _build_pass_twiddles_dif(log_N, dim, k_loc, u, q, root_N, R_lo, pt, use_asm_builder=use_asm)
                l2, c2 = _build_pass_twiddles_dif(log_N, 0, dim, 0, q, root_N, R_lo, 0, use_asm_builder=use_asm)
                i2, ic2 = _build_pass_twiddles_dit(log_N, 0, dim, 0, q, inv_root_N, R_lo, use_asm_builder=use_asm)
                i1, ic1 = _build_pass_twiddles_dit(log_N, dim, k_loc, u, q, inv_root_N, R_lo, use_asm_builder=use_asm)
                if c1 + c2 != exp_e_dif or ic1 + ic2 != exp_e_dit:
                    raise ValueError("1-Swap twiddle entry count mismatch vs ledger")
                dif_tbls.append((l1, l2))
                dit_tbls.append((i2, i1))
            else:
                p2, p3 = stages[1], stages[2]
                u_p3 = u & ((1 << p3) - 1)
                l1, c1 = _build_pass_twiddles_dif(log_N, dim, k_loc, u, q, root_N, R_lo, pt, use_asm_builder=use_asm)
                l2, c2 = _build_pass_twiddles_dif(log_N, p3, p2, u_p3, q, root_N, R_lo, 0)
                l3, c3 = _build_pass_twiddles_dif(log_N, 0, p3, 0, q, root_N, R_lo, 0)
                i3, ic3 = _build_pass_twiddles_dit(log_N, 0, p3, 0, q, inv_root_N, R_lo)
                i2, ic2 = _build_pass_twiddles_dit(log_N, p3, p2, u_p3, q, inv_root_N, R_lo)
                i1, ic1 = _build_pass_twiddles_dit(log_N, dim, k_loc, u, q, inv_root_N, R_lo, use_asm_builder=use_asm)
                if c1 + c2 + c3 != exp_e_dif or ic1 + ic2 + ic3 != exp_e_dit:
                    raise ValueError("2-Swap twiddle entry count mismatch vs ledger")
                dif_tbls.append((l1, l2, l3))
                dit_tbls.append((i3, i2, i1))

        nz_a = N >> pt if pt > 0 else N // 2
        nz_b = min(N - nz_a - (1 if x_sh else 0), nz_a)
        A = [rng.randrange(q) for _ in range(nz_a)] + [0] * (N - nz_a)
        B_poly = [rng.randrange(q) for _ in range(nz_b)] + [0] * (N - nz_b)
        nA = [[A[(j << dim) | u] for j in range(N_loc)] for u in range(P)]
        nB = [[B_poly[(j << dim) | u] for j in range(N_loc)] for u in range(P)]
        net = HypercubeNetwork(dim=dim)

        def _fwd(nodes: List[List[int]]) -> List[List[int]]:
            cur = [_run_dif_pass_flat(nodes[u], dif_tbls[u][0], q, dj, w8_c, use_asm=use_asm) for u in range(P)]
            if len(stages) == 2:
                cur, _ = _hcube_bpc_swap(net, cur, 0, 0, dim)
                cur = [_run_dif_pass_flat(cur[u], dif_tbls[u][1], q, dj, w8_c, use_asm=use_asm) for u in range(P)]
            else:
                p2, p3 = stages[1], stages[2]
                cur, _ = _hcube_bpc_swap(net, cur, p3, 0, p2)
                cur = [_run_dif_pass_flat(cur[u], dif_tbls[u][1], q, dj, w8_c) for u in range(P)]
                cur, _ = _hcube_bpc_swap(net, cur, 0, 0, p3)
                cur = [_run_dif_pass_flat(cur[u], dif_tbls[u][2], q, dj, w8_c) for u in range(P)]
            return cur

        fA, fB = _fwd(nA), _fwd(nB)
        fC = [[mont122_proth_mul_lazy(fA[u][j], fB[u][j], q) for j in range(N_loc)] for u in range(P)]
        if x_sh:
            loc_of = [("u", b) for b in range(dim)] + [("j", b - dim) for b in range(dim, log_N)]
            def _sw_loc(u0: int, j0: int, w: int) -> None:
                for kk in range(w):
                    la, lb = ("u", u0 + kk), ("j", j0 + kk)
                    ia, ib = loc_of.index(la), loc_of.index(lb)
                    loc_of[ia], loc_of[ib] = lb, la
            if len(stages) == 2:
                _sw_loc(0, 0, dim)
            else:
                _sw_loc(stages[2], 0, stages[1])
                _sw_loc(0, 0, stages[2])
            for u in range(P):
                xtab = _build_xshift_table_iter(log_N, k_loc, u, loc_of, q, root_N, R_lo)
                if len(xtab) != N_loc:
                    raise ValueError("x_shift table length != N_loc")
                fC[u] = [shoup15_proth122(fC[u][j], xtab[j][0], xtab[j][1], q) for j in range(N_loc)]

        if len(stages) == 2:
            cur = [_run_dit_pass_flat(fC[u], dit_tbls[u][0], q, dj, iw8_c, skip_m1=skip_m1, use_asm=use_asm) for u in range(P)]
            cur, _ = _hcube_bpc_swap(net, cur, 0, 0, dim)
            cur = [_run_dit_pass_flat(cur[u], dit_tbls[u][1], q, dj, iw8_c, use_asm=use_asm) for u in range(P)]
        else:
            p2, p3 = stages[1], stages[2]
            cur = [_run_dit_pass_flat(fC[u], dit_tbls[u][0], q, dj, iw8_c, skip_m1=skip_m1) for u in range(P)]
            cur, _ = _hcube_bpc_swap(net, cur, 0, 0, p3)
            cur = [_run_dit_pass_flat(cur[u], dit_tbls[u][1], q, dj, iw8_c) for u in range(P)]
            cur, _ = _hcube_bpc_swap(net, cur, p3, 0, p2)
            cur = [_run_dit_pass_flat(cur[u], dit_tbls[u][2], q, dj, iw8_c, use_asm=use_asm) for u in range(P)]

        sc_p = _tw_pair((pow(N, -1, q) * R_mont) % q, q, R_lo)
        got = [0] * N
        for u in range(P):
            for j in range(N_loc):
                val = shoup15_proth122(cur[u][j], sc_p[0], sc_p[1], q)
                if not (0 <= 2 * val < 7 * q):
                    raise ValueError("Inverse BPC flat-table output >= 3.5*q")
                got[(j << dim) | u] = val % q
        want = [0] * N
        for i in range(nz_a):
            ai = A[i]
            for j in range(nz_b):
                want[(i + j + (1 if x_sh else 0)) % N] = (want[(i + j + (1 if x_sh else 0)) % N] + ai * B_poly[j]) % q
        if got != want:
            raise ValueError(f"Flat-table BPC mismatch for {(dim, log_N, hb, pt, skip_m1, x_sh, use_asm)}")
        if use_asm:
            native_asm_cases += 1

    return {
        "production_twiddle_schedule_exact": True,
        "regimes_verified": len(cases),
        "native_asm_bpc_verified": native_asm_cases == 2,
        "len_nonreuse_confirmed": True,
        "prune3_slice_exact": True,
    }
