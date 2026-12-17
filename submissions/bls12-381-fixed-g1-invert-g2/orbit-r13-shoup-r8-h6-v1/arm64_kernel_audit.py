"""Pure-Python strict scalar ARMv8.0-A static ISA auditor and dynamic functional emulator
for the bundled native assembly kernels:
  - r8_kernels.s:        _r8_dif_asm, _r8_dit_asm, _r8_dit_m1_skip_asm
  - fwd_modq7_asm.s:     fwd_modq7_asm
  - explicit_crt7_asm.s: explicit_crt7_fast_asm

Enforces:
  1. Strict scalar ARMv8.0-A opcode allowlist (ZERO SIMD/NEON/SVE/SME/custom opcodes).
  2. Strict GPR-only register audit (x0..x30, w0..w30, sp, xzr/wzr; zero vector regs).
  3. Bit-exact dynamic execution of all five bundled kernels on extremal inputs against
     crt7_proth122.py (including (4q-3, 4q-5)/(4q-1, 4q-1) lazy products, u_j = 6*q_j at
     k_est = 42, extremal X_48 at k_est = 48, and X_max - 1 at +6*q_j).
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
)
from ledger import BLS_P, CERTIFIED_CRT7_PRIMES, PROF_H6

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

    # 3. r8_kernels.s: _r8_dif_asm, _r8_dit_asm, and _r8_dit_m1_skip_asm across ALL 7 CERTIFIED CRT PRIMES
    #    on extremal lazy-limb domains [0, 4*q_j) and extremal mont122_lazy([0,4q)^2) inputs at N = 8 and N = 64!
    ins_r8, lbl_r8 = parse_and_audit_scalar_asm(os.path.join(here, "r8_kernels.s"))
    dif_inner = count_loop_body_insns(ins_r8, lbl_r8, "L_dif_blk_loop")
    dit_inner = count_loop_body_insns(ins_r8, lbl_r8, "L_dit_blk_loop")
    m1_inner = count_loop_body_insns(ins_r8, lbl_r8, "L_m1_blk_loop")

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

    # Verify exact closed-form dynamic counts and universal ledger upper bound for ALL (s8, n_blocks) >= (1, 1):
    proepi = PROF_H6.ir_r8_call_proepi
    r8_budget_per8 = 12 * PROF_H6.ir_bfly_r8_equiv_122
    m1_budget_per8 = r8_budget_per8 - PROF_H6.ir_intt_s1_save_per8

    if dif_n8_dyn != 25 + 14 * 1 + dif_inner * 1 or dif_nblk1_dyn != 25 + 14 * 8 + dif_inner * 8 or dif_nblk8_dyn != 25 + 14 * 1 + dif_inner * 8:
        raise ValueError("DIF exact closed-form dynamic instruction formula mismatch")
    if dit_n8_dyn != 25 + 14 * 1 + dit_inner * 1 or dit_nblk1_dyn != 25 + 14 * 8 + dit_inner * 8 or dit_nblk8_dyn != 25 + 14 * 1 + dit_inner * 8:
        raise ValueError("DIT exact closed-form dynamic instruction formula mismatch")
    if m1_n8_dyn != 18 + m1_inner * 1 or m1_n64_dyn != 18 + m1_inner * 8:
        raise ValueError("DIT m=1 skip exact closed-form dynamic instruction formula mismatch")

    if not (
        25 <= proepi
        and 18 <= proepi
        and dif_inner + 14 <= r8_budget_per8
        and dit_inner + 14 <= r8_budget_per8
        and m1_inner <= m1_budget_per8
        and dif_n8_dyn <= proepi + r8_budget_per8
        and dit_n8_dyn <= proepi + r8_budget_per8
        and m1_n8_dyn <= proepi + m1_budget_per8
    ):
        raise ValueError("Universal R8 per-call instruction upper bound violated")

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
        "r8_dif_n8_dyn_insns": dif_n8_dyn,
        "r8_dit_n8_dyn_insns": dit_n8_dyn,
        "r8_m1_n8_dyn_insns": m1_n8_dyn,
        "r8_n8_charged_ir": proepi + r8_budget_per8,
        "r8_m1_n8_charged_ir": proepi + m1_budget_per8,
        "r8_dif_n64_s8_8_dyn_insns": dif_nblk1_dyn,
        "r8_dit_n64_s8_8_dyn_insns": dit_nblk1_dyn,
        "r8_dif_n64_s8_1_dyn_insns": dif_nblk8_dyn,
        "r8_dit_n64_s8_1_dyn_insns": dit_nblk8_dyn,
        "r8_m1_n64_dyn_insns": m1_n64_dyn,
        "r8_charged_ir_per_r2": PROF_H6.ir_bfly_r8_equiv_122,
        "r8_m1_skip_charged_per8": m1_budget_per8,
        "universal_r8_bound_exact": True,
        "all_native_kernels_exact_and_within_budget": True,
    }
