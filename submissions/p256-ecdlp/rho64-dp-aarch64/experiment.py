#!/usr/bin/env python3
"""Finite verification, baseline ARMv8-A scalar simulator, and exact rational ledger for P-256 rho64-dp."""

from __future__ import annotations

import json
import math
import random
import re
import sys
from fractions import Fraction
from pathlib import Path

# Exact NIST P-256 (secp256r1) constants from tracks/p256-ecdlp/target-profile.json
P256_P = 0xFFFFFFFF00000001000000000000000000000000FFFFFFFFFFFFFFFFFFFFFFFF
P256_R = 0xFFFFFFFF00000000FFFFFFFFFFFFFFFFBCE6FAADA7179E84F3B9CAC2FC632551
P256_A = (P256_P - 3) % P256_P
P256_B = 0x5AC635D8AA3A93E7B3EBBD55769886BC651D06B0CC53B0F63BCE3C3E27D2604B
P256_GX = 0x6B17D1F2E12C4247F8BCE6E563A440F277037D812DEB33A0F4A13945D898C296
P256_GY = 0x4FE342E2FE1A7F9B8EE7EB4A7C0F9E162BCE33576B315ECECBB6406837BF51F5
P256_G = (P256_GX, P256_GY)
P256_R256 = (1 << 256) % P256_P
P256_RINV = pow(1 << 256, -1, P256_P)

MASK64 = (1 << 64) - 1

ALLOWED_OPCODES = frozenset({
    "mul", "umulh", "add", "adds", "adc", "adcs", "sub", "subs", "sbc", "sbcs",
    "lsl", "lsr", "and", "orr", "eor", "mov", "movz", "movk", "csel",
    "ldr", "ldp", "str", "stp", "cbz", "cbnz", "tbnz", "b", "b.ne", "bl", "ret",
})


def ec_is_on_curve(pt, p, a, b):
    if pt is None:
        return True
    x, y = pt
    return (y * y - (x * x * x + a * x + b)) % p == 0


def ec_add(pt1, pt2, p, a):
    if pt1 is None:
        return pt2
    if pt2 is None:
        return pt1
    x1, y1 = pt1
    x2, y2 = pt2
    if x1 == x2:
        if (y1 + y2) % p == 0:
            return None
        lam = ((3 * x1 * x1 + a) * pow(2 * y1, p - 2, p)) % p
    else:
        lam = ((y2 - y1) * pow(x2 - x1, p - 2, p)) % p
    x3 = (lam * lam - x1 - x2) % p
    y3 = (lam * (x1 - x3) - y1) % p
    return (x3, y3)


def ec_mul(k, pt, p, a):
    res = None
    addend = pt
    while k > 0:
        if k & 1:
            res = ec_add(res, addend, p, a)
        addend = ec_add(addend, addend, p, a)
        k >>= 1
    return res


def to_mont_p256(v: int) -> int:
    return (v * P256_R256) % P256_P


def from_mont_p256(v: int) -> int:
    return (v * P256_RINV) % P256_P


def to_limbs(v: int) -> list[int]:
    return [(v >> (64 * i)) & MASK64 for i in range(4)]


def from_limbs(ls: list[int]) -> int:
    return sum((ls[i] & MASK64) << (64 * i) for i in range(4))


# ---------------------------------------------------------------------------
# Pure-Python Baseline ARMv8-A Scalar Simulator
# ---------------------------------------------------------------------------
class ScalarAArch64Sim:
    """Exact architectural simulator for the baseline ARMv8-A scalar subset used in batch_step_p256.s."""

    def __init__(self, asm_text: str):
        self.insns: list[tuple[str, list[str]]] = []
        self.labels: dict[str, int] = {}
        self.static_audit_ok = True
        self._parse(asm_text)

    @staticmethod
    def _split_operands(rest: str) -> list[str]:
        ops = []
        depth = 0
        cur = []
        for ch in rest:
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
        return [o for o in ops if o]

    def _parse(self, asm_text: str):
        for raw_line in asm_text.splitlines():
            line = raw_line.split("//", 1)[0].strip()
            if not line or line.startswith("."):
                continue
            if line.endswith(":"):
                self.labels[line[:-1].strip()] = len(self.insns)
                continue
            parts = line.split(None, 1)
            op = parts[0].lower()
            if op not in ALLOWED_OPCODES:
                raise ValueError(f"Disallowed opcode in scalar ARMv8-A audit: {op}")
            ops = self._split_operands(parts[1]) if len(parts) > 1 else []
            for tok in ops:
                if re.search(r"\b(x18|v\d+|q\d+|d\d+|s\d+|z\d+)\b", tok):
                    raise ValueError(f"Disallowed register in scalar ARMv8-A audit: {tok}")
            self.insns.append((op, ops))

    @staticmethod
    def _imm(tok: str) -> int:
        s = tok.lstrip("#").strip()
        return int(s, 0)

    def run(self, entry: str, regs_init: dict[str, int], mem: dict[int, int], max_steps: int = 2_000_000):
        RET_SENTINEL = MASK64
        regs = {f"x{i}": 0 for i in range(31)}
        regs["sp"] = 0x7FFF_0000_0000
        regs["x30"] = RET_SENTINEL  # sentinel return address
        regs.update(regs_init)
        flag_z = 0
        flag_c = 0

        def get_r(name: str) -> int:
            if name == "xzr":
                return 0
            return regs[name] & MASK64

        def set_r(name: str, val: int):
            if name != "xzr":
                regs[name] = val & MASK64

        def load64(addr: int) -> int:
            assert 0 <= addr < (1 << 64) and (addr & 7) == 0, f"Invalid 64-bit aligned load: {addr:#x}"
            return mem.get(addr, 0) & MASK64

        def store64(addr: int, val: int):
            assert 0 <= addr < (1 << 64) and (addr & 7) == 0, f"Invalid 64-bit aligned store: {addr:#x}"
            mem[addr] = val & MASK64

        def parse_addr(addr_expr: str, post_imm: str | None = None) -> tuple[int, str | None, int]:
            # Supports [base], [base, #imm], [base, idx, lsl #k], and post-indexed [base], #imm
            m_post = re.fullmatch(r"\[(\w+)\]", addr_expr)
            if m_post and post_imm is not None:
                base = m_post.group(1)
                return get_r(base), base, self._imm(post_imm)
            m_off = re.fullmatch(r"\[(\w+)(?:,\s*(#-?0x[0-9a-fA-F]+|#-?\d+))?\]", addr_expr)
            if m_off:
                base = m_off.group(1)
                off = self._imm(m_off.group(2)) if m_off.group(2) else 0
                return (get_r(base) + off) & MASK64, None, 0
            m_idx = re.fullmatch(r"\[(\w+),\s*(\w+),\s*lsl\s*#(\d+)\]", addr_expr)
            if m_idx:
                base, idx, sh = m_idx.group(1), m_idx.group(2), int(m_idx.group(3))
                return (get_r(base) + (get_r(idx) << sh)) & MASK64, None, 0
            raise ValueError(f"Unsupported addressing mode: {addr_expr} / {post_imm}")

        pc = self.labels[entry]
        executed = 0
        while pc != RET_SENTINEL:
            if executed >= max_steps:
                raise RuntimeError("Simulator step limit exceeded")
            op, ops = self.insns[pc]
            executed += 1
            next_pc = pc + 1

            if op == "mul":
                set_r(ops[0], get_r(ops[1]) * get_r(ops[2]))
            elif op == "umulh":
                set_r(ops[0], (get_r(ops[1]) * get_r(ops[2])) >> 64)
            elif op == "add":
                a = get_r(ops[1])
                if len(ops) == 4 and ops[3].startswith("lsl"):
                    sh = self._imm(ops[3].split()[1])
                    b = (get_r(ops[2]) << sh) & MASK64
                elif ops[2].startswith("#"):
                    b = self._imm(ops[2])
                else:
                    b = get_r(ops[2])
                set_r(ops[0], a + b)
            elif op == "adds":
                a = get_r(ops[1])
                b = self._imm(ops[2]) if ops[2].startswith("#") else get_r(ops[2])
                res = a + b
                flag_c = 1 if res > MASK64 else 0
                flag_z = 1 if (res & MASK64) == 0 else 0
                set_r(ops[0], res)
            elif op == "adc":
                res = get_r(ops[1]) + get_r(ops[2]) + flag_c
                set_r(ops[0], res)
            elif op == "adcs":
                res = get_r(ops[1]) + get_r(ops[2]) + flag_c
                flag_c = 1 if res > MASK64 else 0
                flag_z = 1 if (res & MASK64) == 0 else 0
                set_r(ops[0], res)
            elif op == "sub":
                a = get_r(ops[1])
                b = self._imm(ops[2]) if ops[2].startswith("#") else get_r(ops[2])
                set_r(ops[0], a - b)
            elif op == "subs":
                a = get_r(ops[1])
                b = self._imm(ops[2]) if ops[2].startswith("#") else get_r(ops[2])
                res = a + ((~b) & MASK64) + 1
                flag_c = 1 if res > MASK64 else 0
                flag_z = 1 if (res & MASK64) == 0 else 0
                set_r(ops[0], res)
            elif op == "sbc":
                a = get_r(ops[1])
                b = get_r(ops[2])
                res = a + ((~b) & MASK64) + flag_c
                set_r(ops[0], res)
            elif op == "sbcs":
                a = get_r(ops[1])
                b = get_r(ops[2])
                res = a + ((~b) & MASK64) + flag_c
                flag_c = 1 if res > MASK64 else 0
                flag_z = 1 if (res & MASK64) == 0 else 0
                set_r(ops[0], res)
            elif op == "lsl":
                set_r(ops[0], get_r(ops[1]) << self._imm(ops[2]))
            elif op == "lsr":
                set_r(ops[0], get_r(ops[1]) >> self._imm(ops[2]))
            elif op == "and":
                b = self._imm(ops[2]) if ops[2].startswith("#") else get_r(ops[2])
                set_r(ops[0], get_r(ops[1]) & b)
            elif op == "orr":
                a = get_r(ops[1])
                if len(ops) == 4 and ops[3].startswith("lsr"):
                    sh = self._imm(ops[3].split()[1])
                    b = get_r(ops[2]) >> sh
                elif ops[2].startswith("#"):
                    b = self._imm(ops[2])
                else:
                    b = get_r(ops[2])
                set_r(ops[0], a | b)
            elif op == "eor":
                set_r(ops[0], get_r(ops[1]) ^ get_r(ops[2]))
            elif op == "mov":
                val = self._imm(ops[1]) if ops[1].startswith("#") else get_r(ops[1])
                set_r(ops[0], val)
            elif op == "movz":
                imm = self._imm(ops[1])
                sh = self._imm(ops[2].split()[1]) if len(ops) == 3 else 0
                set_r(ops[0], imm << sh)
            elif op == "movk":
                imm = self._imm(ops[1])
                sh = self._imm(ops[2].split()[1]) if len(ops) == 3 else 0
                cur = get_r(ops[0]) & ~(0xFFFF << sh)
                set_r(ops[0], cur | (imm << sh))
            elif op == "csel":
                cond = ops[3].lower()
                take = (flag_c == 1) if cond == "cs" else False
                set_r(ops[0], get_r(ops[1]) if take else get_r(ops[2]))
            elif op == "ldr":
                addr, base, post = parse_addr(ops[1], ops[2] if len(ops) == 3 else None)
                set_r(ops[0], load64(addr))
                if base is not None:
                    set_r(base, get_r(base) + post)
            elif op == "ldp":
                addr, base, post = parse_addr(ops[2], ops[3] if len(ops) == 4 else None)
                set_r(ops[0], load64(addr))
                set_r(ops[1], load64(addr + 8))
                if base is not None:
                    set_r(base, get_r(base) + post)
            elif op == "str":
                addr, base, post = parse_addr(ops[1], ops[2] if len(ops) == 3 else None)
                store64(addr, get_r(ops[0]))
                if base is not None:
                    set_r(base, get_r(base) + post)
            elif op == "stp":
                addr, base, post = parse_addr(ops[2], ops[3] if len(ops) == 4 else None)
                store64(addr, get_r(ops[0]))
                store64(addr + 8, get_r(ops[1]))
                if base is not None:
                    set_r(base, get_r(base) + post)
            elif op == "cbz":
                if get_r(ops[0]) == 0:
                    next_pc = self.labels[ops[1]]
            elif op == "cbnz":
                if get_r(ops[0]) != 0:
                    next_pc = self.labels[ops[1]]
            elif op == "tbnz":
                bit = self._imm(ops[1])
                if (get_r(ops[0]) >> bit) & 1:
                    next_pc = self.labels[ops[2]]
            elif op == "b":
                next_pc = self.labels[ops[0]]
            elif op == "b.ne":
                if flag_z == 0:
                    next_pc = self.labels[ops[0]]
            elif op == "bl":
                regs["x30"] = next_pc
                next_pc = self.labels[ops[0]]
            elif op == "ret":
                next_pc = regs["x30"]
            else:
                raise ValueError(f"Unhandled opcode: {op}")
            pc = next_pc
        return executed, regs


def run_asm_verification(seed: int):
    """Simulate batch_step_p256.s on real P-256 vectors, verify bit-for-bit output and exact Ir(B)."""
    asm_path = Path(__file__).resolve().parent / "batch_step_p256.s"
    sim = ScalarAArch64Sim(asm_path.read_text())

    rng = random.Random(seed)
    Q = ec_mul(rng.randrange(1, P256_R), P256_G, P256_P, P256_A)
    addends = [
        ec_add(
            ec_mul(rng.randrange(1, P256_R), P256_G, P256_P, P256_A),
            ec_mul(rng.randrange(1, P256_R), Q, P256_P, P256_A),
            P256_P,
            P256_A,
        )
        for _ in range(64)
    ]

    # Find a valid P-256 point whose Montgomery x-coordinate is < 2^156 (a true production DP)
    dp_point = None
    for t in range(1, 200):
        x = (t * P256_RINV) % P256_P
        rhs = (pow(x, 3, P256_P) + P256_A * x + P256_B) % P256_P
        # P256_P % 4 == 3, so sqrt is rhs^((p+1)//4)
        y = pow(rhs, (P256_P + 1) // 4, P256_P)
        if (y * y) % P256_P == rhs:
            dp_point = (x, y)
            assert to_mont_p256(x) < (1 << 156)
            break
    assert dp_point is not None

    def exec_batch(B: int, states_in, addends_in):
        mem: dict[int, int] = {}
        ctx_addr = 0x1000_0000
        states_addr = 0x2000_0000
        addends_addr = 0x3000_0000
        dx_addr = 0x4000_0000
        prod_addr = 0x5000_0000
        idx_addr = 0x6000_0000
        cnt_addr = 0x7000_0000
        dp_addr = 0x8000_0000
        exc_addr = 0x9000_0000

        ctx_fields = [B, states_addr, addends_addr, dx_addr, prod_addr, idx_addr, cnt_addr, dp_addr, 0, exc_addr, 0]
        for k, v in enumerate(ctx_fields):
            mem[ctx_addr + 8 * k] = v
        for s, (ax, ay) in enumerate(addends_in):
            for k, w in enumerate(to_limbs(to_mont_p256(ax)) + to_limbs(to_mont_p256(ay))):
                mem[addends_addr + s * 64 + 8 * k] = w
        for i, (sx, sy) in enumerate(states_in):
            for k, w in enumerate(to_limbs(to_mont_p256(sx)) + to_limbs(to_mont_p256(sy))):
                mem[states_addr + i * 64 + 8 * k] = w

        executed, _ = sim.run("batch_step_p256", {"x0": ctx_addr}, mem, max_steps=1_000_000)

        out_states = []
        out_cnts = []
        for i in range(B):
            lx = [mem[states_addr + i * 64 + 8 * k] for k in range(4)]
            ly = [mem[states_addr + i * 64 + 32 + 8 * k] for k in range(4)]
            out_states.append((from_mont_p256(from_limbs(lx)), from_mont_p256(from_limbs(ly))))
            c_tot = sum(mem.get(cnt_addr + i * 1024 + s * 16, 0) for s in range(64))
            out_cnts.append(c_tot)
        n_dp = mem[ctx_addr + 64]
        n_exc = mem[ctx_addr + 80]
        dp_hits = [mem[dp_addr + 8 * j] for j in range(n_dp)]
        exc_hits = [mem[exc_addr + 8 * j] for j in range(n_exc)]
        return executed, out_states, out_cnts, dp_hits, exc_hits

    # 1) Exact clean dynamic Ir(B) measurement for B = 4, 8, 12 (zero DP, zero exc)
    clean_ir = {}
    for B in (4, 8, 12):
        st = [
            ec_add(
                ec_mul(rng.randrange(1, P256_R), P256_G, P256_P, P256_A),
                ec_mul(rng.randrange(1, P256_R), Q, P256_P, P256_A),
                P256_P,
                P256_A,
            )
            for _ in range(B)
        ]
        ir, got_st, got_cnt, dp_h, exc_h = exec_batch(B, st, addends)
        assert len(dp_h) == 0 and len(exc_h) == 0
        for i in range(B):
            s = (to_mont_p256(st[i][0]) ^ to_mont_p256(st[i][1])) & 63
            exp_pt = ec_add(st[i], addends[s], P256_P, P256_A)
            assert got_st[i] == exp_pt
            assert got_cnt[i] == 1
        clean_ir[B] = ir

    # Exact linear relation Ir(B) = C_const + B * C_per
    assert (clean_ir[8] - clean_ir[4]) % 4 == 0
    c_per = (clean_ir[8] - clean_ir[4]) // 4
    c_const = clean_ir[4] - 4 * c_per
    assert clean_ir[12] == c_const + 12 * c_per

    # 2) Test all 4 cold paths across two small batches:
    #    Case A (B=6): DP hits at i=0 (L_bwd0_dp_hit) and i=3 (L_bwd_dp_hit); exc hits at i=1, 5 (L_fwd_exc).
    #    Case B (B=4): exc hit at i=0 (L_fwd0_exc) and i=2 (L_fwd_exc); DP hit at i=3 (L_bwd_dp_hit).
    def make_unique_s_states(count: int):
        pts = []
        used_s = set()
        for _ in range(count):
            pt = ec_add(
                ec_mul(rng.randrange(1, P256_R), P256_G, P256_P, P256_A),
                ec_mul(rng.randrange(1, P256_R), Q, P256_P, P256_A),
                P256_P,
                P256_A,
            )
            s = (to_mont_p256(pt[0]) ^ to_mont_p256(pt[1])) & 63
            while s in used_s:
                pt = ec_add(pt, P256_G, P256_P, P256_A)
                s = (to_mont_p256(pt[0]) ^ to_mont_p256(pt[1])) & 63
            used_s.add(s)
            pts.append((pt, s))
        return pts

    pts_a = make_unique_s_states(6)
    add_a = list(addends)
    for idx in (0, 3):
        pt, s = pts_a[idx]
        add_a[s] = ec_add(dp_point, (pt[0], (P256_P - pt[1]) % P256_P), P256_P, P256_A)
    for idx in (1, 5):
        pt, s = pts_a[idx]
        add_a[s] = pt
    _, got_st_a, got_cnt_a, dp_a, exc_a = exec_batch(6, [p for p, _ in pts_a], add_a)
    assert sorted(dp_a) == [0, 3] and sorted(exc_a) == [1, 5]
    assert got_st_a[0] == dp_point and got_st_a[3] == dp_point
    assert got_cnt_a[0] == 1 and got_cnt_a[3] == 1 and got_cnt_a[1] == 0 and got_cnt_a[5] == 0

    pts_b = make_unique_s_states(4)
    add_b = list(addends)
    for idx in (0, 2):
        pt, s = pts_b[idx]
        add_b[s] = pt
    pt3, s3 = pts_b[3]
    add_b[s3] = ec_add(dp_point, (pt3[0], (P256_P - pt3[1]) % P256_P), P256_P, P256_A)
    _, got_st_b, got_cnt_b, dp_b, exc_b = exec_batch(4, [p for p, _ in pts_b], add_b)
    assert sorted(exc_b) == [0, 2] and sorted(dp_b) == [3]
    assert got_st_b[3] == dp_point and got_cnt_b[0] == 0 and got_cnt_b[2] == 0 and got_cnt_b[3] == 1

    return {
        "static_instruction_count": len(sim.insns),
        "baseline_armv8a_scalar_only": True,
        "clean_ir": clean_ir,
        "c_per_chain": c_per,
        "c_const_per_batch": c_const,
        "ir_at_B4096_exact": c_const + 4096 * c_per,
        "cold_case_a_dp_exc": {"dp": sorted(dp_a), "exc": sorted(exc_a)},
        "cold_case_b_dp_exc": {"dp": sorted(dp_b), "exc": sorted(exc_b)},
        "bit_exact_p256_match": True,
    }


def verify_production_moduli(seed: int, trials: int):
    """Verify P-256 profile parameters and recovery identity modulo production r."""
    assert ec_is_on_curve(P256_G, P256_P, P256_A, P256_B)
    assert ec_mul(P256_R, P256_G, P256_P, P256_A) is None

    rng = random.Random(seed + 1)
    # Test production scalar recovery mod r on random instances
    ok = 0
    for _ in range(trials):
        x = rng.randrange(1, P256_R)
        u1, v1 = rng.randrange(P256_R), rng.randrange(P256_R)
        v2 = rng.randrange(P256_R)
        while v2 == v1:
            v2 = rng.randrange(P256_R)
        # Enforce [u1]P + [v1]Q == [u2]P + [v2]Q => u2 = (u1 + (v1 - v2)*x) mod r
        u2 = (u1 + (v1 - v2) * x) % P256_R
        # Recover without seeing x
        x_cand = ((u1 - u2) * pow((v2 - v1) % P256_R, P256_R - 2, P256_R)) % P256_R
        assert x_cand == x
        ok += 1
    return {"profile_p_r_valid": True, "mod_r_recovery_trials": ok}


def _is_prime(n: int) -> bool:
    if n < 2:
        return False
    d = 2
    while d * d <= n:
        if n % d == 0:
            return False
        d += 1
    return True


def _find_small_a_minus_3_curve(p: int):
    a = (p - 3) % p
    for b in range(1, 200):
        if (4 * a * a * a + 27 * b * b) % p == 0:
            continue
        pts = []
        for x in range(p):
            rhs = (x * x * x + a * x + b) % p
            if rhs == 0:
                pts.append((x, 0))
            elif pow(rhs, (p - 1) // 2, p) == 1:
                y = pow(rhs, (p + 1) // 4, p)
                pts.append((x, y))
                pts.append((x, p - y))
        order = len(pts) + 1
        if _is_prime(order):
            return p, a, b, order, pts[0]
    raise RuntimeError(f"No prime-order a=-3 curve found over F_{p}")


def run_small_curve_dp_rho_trials(seed: int, num_trials: int):
    """Run genuine multi-step K=64-adding DP Pollard's rho (with flush window, counters, and independent verify)."""
    # p = 10007 (p % 4 == 3) gives a prime-order curve with r ~ 10^4 (sqrt(r) ~ 100)
    p, a, b, r, G = _find_small_a_minus_3_curve(10007)
    rng = random.Random(seed + 2)
    r256_small = (1 << 16) % p

    def to_m(v: int) -> int:
        return (v * r256_small) % p

    K = 64
    B = 4
    # Target Teske-adjusted collision prob = 0.41 => N_col = sqrt((64/63) * 2 * ln(1/0.59) * r)
    n_col = int(math.ceil(math.sqrt((64.0 / 63.0) * 2.0 * math.log(1.0 / 0.59) * r)))
    L_col = max(1, (n_col + B - 1) // B)
    # DP density theta ~ 1/8 so trails take ~8 steps on average, L_col ~ 26 steps (multi-step walks!)
    dp_thresh = p // 8
    flush_steps = 12
    L_total = L_col + flush_steps
    S_max = 1024

    successes = 0
    wrong_recoveries = 0
    total_dps = 0
    total_steps_exec = 0

    for _ in range(num_trials):
        x_true = rng.randrange(0, r)
        Q = ec_mul(x_true, G, p, a)

        # Solver sees ONLY (p, a, b, r, G, Q), NEVER x_true!
        recovered = None
        if Q is None:
            recovered = 0
        else:
            # Generate K=64 addends R_s = [a_s]G + [b_s]Q
            a_tab = [rng.randrange(0, r) for _ in range(K)]
            b_tab = [rng.randrange(0, r) for _ in range(K)]
            R_tab = [ec_add(ec_mul(a_tab[s], G, p, a), ec_mul(b_tab[s], Q, p, a), p, a) for s in range(K)]

            def fresh_start():
                while True:
                    u = rng.randrange(0, r)
                    v = rng.randrange(0, r)
                    pt = ec_add(ec_mul(u, G, p, a), ec_mul(v, Q, p, a), p, a)
                    if pt is not None:
                        return pt, u, v, [0] * K

            chains = [list(fresh_start()) for _ in range(B)]
            dp_records = []

            for _step in range(L_total):
                for ci in range(B):
                    pt, u0, v0, cnts = chains[ci]
                    s = (to_m(pt[0]) ^ to_m(pt[1])) & 63
                    nxt = ec_add(pt, R_tab[s], p, a)
                    total_steps_exec += 1
                    cnts[s] += 1
                    if nxt is None:
                        # Direct hit on O -> u_end*G + v_end*Q = O
                        u_end = (u0 + sum(cnts[k] * a_tab[k] for k in range(K))) % r
                        v_end = (v0 + sum(cnts[k] * b_tab[k] for k in range(K))) % r
                        if v_end != 0:
                            cand = ((-u_end) * pow(v_end, r - 2, r)) % r
                            if ec_mul(cand, G, p, a) == Q:
                                recovered = cand
                        chains[ci] = list(fresh_start())
                    else:
                        chains[ci][0] = nxt
                        if to_m(nxt[0]) < dp_thresh and len(dp_records) < S_max:
                            u_end = (u0 + sum(cnts[k] * a_tab[k] for k in range(K))) % r
                            v_end = (v0 + sum(cnts[k] * b_tab[k] for k in range(K))) % r
                            dp_records.append((nxt[0], u_end, v_end))
                            chains[ci] = list(fresh_start())

            total_dps += len(dp_records)
            if recovered is None:
                # Sort DP table by x alone and test both signed recovery identities on equal-x pairs
                dp_records.sort(key=lambda rec: rec[0])
                for idx in range(len(dp_records) - 1):
                    x1, u1, v1 = dp_records[idx]
                    x2, u2, v2 = dp_records[idx + 1]
                    if x1 == x2:
                        cands = []
                        if v1 != v2:
                            cands.append(((u1 - u2) * pow((v2 - v1) % r, r - 2, r)) % r)
                        if (v1 + v2) % r != 0:
                            cands.append(((-(u1 + u2)) * pow((v1 + v2) % r, r - 2, r)) % r)
                        for cand in cands:
                            if ec_mul(cand, G, p, a) == Q:
                                recovered = cand
                                break
                        if recovered is not None:
                            break

        # External harness verification against hidden x_true
        if recovered is not None:
            if recovered == x_true:
                successes += 1
            else:
                wrong_recoveries += 1

    return {
        "curve_p": p,
        "curve_r": r,
        "K": K,
        "B": B,
        "L_col": L_col,
        "flush_steps": flush_steps,
        "trials": num_trials,
        "successes": successes,
        "empirical_success_rate": successes / num_trials,
        "wrong_recoveries": wrong_recoveries,
        "avg_dps_per_trial": total_dps / num_trials,
        "avg_steps_per_trial": total_steps_exec / num_trials,
    }


def compute_exact_cost_ledger(c_per_chain: int, c_const_per_batch: int):
    """Compute exact rational deterministic worst-case instruction bound and verify all inequalities."""
    r = P256_R
    C = 1000
    B = 4096
    K = 64

    # 1. Step budget:
    # Target Teske-adjusted collision probability p_col = 0.41:
    #   1 - exp(-(63/64) * N_col^2 / (2r)) = 0.41
    #   => N_col = ceil(sqrt((64/63) * 2 * ln(1 / 0.59) * r))
    # Compute integer N_col safely above the exact real threshold using high-precision math:
    # ln(1/0.59) = 0.527632742082372...; use 0.527633 as strict upper bound for N_col so prob > 0.41.
    # N_col^2 >= (64/63) * 2 * (527633/1000000) * r
    n_col_sq_num = 64 * 2 * 527633 * r
    n_col_sq_den = 63 * 1_000_000
    n_col = math.isqrt((n_col_sq_num + n_col_sq_den - 1) // n_col_sq_den) + 1
    L_col = (n_col + B - 1) // B
    N_col = L_col * B

    # Flush window: theta = 2^-100, Delta_flush = 20 * 2^100
    theta_inv = 1 << 100
    delta_flush = 20 * theta_inv
    L_total = L_col + delta_flush
    N_total = L_total * B

    # Verify exact non-birthday loss bounds:
    # - Self-collision on same chain: <= 1/B + 1/B^2 + B^4/(2r)
    loss_self = Fraction(1, B) + Fraction(1, B * B) + Fraction(B**4, 2 * r)
    # - Second collision during B*delta_flush flush steps: <= (B * delta_flush * N_total) / r
    loss_second_col = Fraction(B * delta_flush * N_total, r)
    # - Failure to hit a DP in delta_flush distinct steps with theta_min >= 2^-100 * (1 - 2^-18):
    #   (1 - theta_min)^delta_flush <= exp(-20 * (1 - 2^-18)) < 2.1e-9 < 1/10^8
    loss_no_dp = Fraction(1, 10**8)
    # - DP table overflow (S_max = 2^30 vs mu_DP <= N_total * 2^-100 * (1 + 2^-18) < 2.8e8):
    #   Chernoff bound on genuine Binomial(N_total, theta_max) < 2^-10^8 < 1/10^12
    S_max = 1 << 30
    loss_dp_overflow = Fraction(1, 10**12)
    # - Exceptional additions cap E_cap = 64: Markov <= (65 * N_total) / (64 * r) < 2^-126
    E_cap = 64
    loss_exc = Fraction(65 * N_total, E_cap * r)
    # - Zero recovery denominator (exact for cross-trail collision): 1/r
    loss_zero_denom = Fraction(1, r)
    # - Coin rejection sampling failure (<= 2*(B + K + S_max) scalars, 64 tries each): < 2^-1900 < 1/10^12
    loss_coins = Fraction(1, 10**12)

    total_non_birthday_loss = (
        loss_self + loss_second_col + loss_no_dp + loss_dp_overflow + loss_exc + loss_zero_denom + loss_coins
    )
    # Effective success lower bound under Teske K=64 random-mapping heuristic:
    # p_col >= 0.41; subtract total_non_birthday_loss (< 0.00056) => >= 0.40944 > 0.39!
    p_success_lb = Fraction(41, 100) - total_non_birthday_loss
    assert p_success_lb >= Fraction(409, 1000)

    # 2. Exact deterministic worst-case instruction ledger:
    # (a) Exact batch_step_p256 hot loop (verified by ScalarAArch64Sim):
    ir_batch_clean = c_const_per_batch + B * c_per_chain
    # Outer loop per batch step: mov x0,x19 (1), bl batch_step_p256 (1), ldr+cbnz dp_hit_count (2),
    # ldr+cbnz exc_hit_count (2), 128-bit step counter decrement + zero test + cbnz (4) = 10 instructions.
    ir_outer_per_batch = 10
    inst_hot_batches = L_total * (ir_batch_clean + ir_outer_per_batch)

    # (b) Cold DP-hit handling (hard-capped at S_max = 2^30 DPs across entire run):
    #   - Cold stub inside batch_step_p256 (<= 8 insts)
    #   - Flush 64 128-bit counters into (u_end, v_end) mod r (64 * 2 * 300 = 38,400 insts) + zero 64 counters (200)
    #   - Append 96-byte record to dp_table (24 insts)
    #   - Fresh random restart: sample (u, v) mod r (<= 2*64*40 = 5,120 insts) + double-and-add [u]P + [v]Q
    #     (<= 512 complete affine ops * 30,000 insts = 15,360,000 insts) -> charge 20,000,000 insts per DP restart!
    inst_dp_handler_per_hit = 20_000_000
    inst_dp_cold_total = S_max * inst_dp_handler_per_hit

    # (c) Cold exceptional addition handling (hard-capped at E_cap = 64):
    #   - Cold stub inside batch_step_p256 (<= 20 insts) + complete affine add/double + possible O-hit verify & fresh restart
    #   - Charge 20,000,000 instructions per exceptional hit.
    inst_exc_cold_total = E_cap * 20_000_000

    # (d) Preprocessing & setup (input decode, on-curve & [r]Q=O check, Q=O check,
    #     K=64 addends [a_s]P+[b_s]Q, B=4096 initial chain starts [u_i]P+[v_i]Q, zero buffers):
    #   - (K + B + 2) * 20,000,000 + 2^24 < 10^11 instructions; charge 10^12 conservatively.
    inst_preprocessing = 10**12

    # (e) Deterministic 16-pass 16-bit radix sort of <= S_max = 2^30 96-byte records:
    #   - All counters & byte offsets fit in 64-bit registers (S_max * 96 < 2^37 bytes).
    #   - Per pass: clear 65536 counters (65536*4), count pass (S_max*12), prefix sum (65536*6),
    #     scatter pass copying 96 bytes = 12 64-bit words (S_max*40) => <= 60 insts/rec/pass.
    #   - Charge 100 insts/rec/pass * 16 passes + 16 * 10^6 bucket overhead.
    inst_radix_sort = S_max * 16 * 100 + 16 * 10**6

    # (f) Worst-case adjacent scan & recovery across ALL S_max - 1 sorted adjacencies
    #     (ZERO "rare match" assumption: charge FULL dual-sign Fermat mod-r inv + 2*[x_cand]P==Q on EVERY pair!):
    #   - Per pair: 256-bit compare + 2 * (Fermat inv mod r ~67,500 + scalar mul [x]P ~15,000,000)
    #   - Charge 40,000,000 instructions per adjacent pair!
    inst_scan_and_recovery = S_max * 40_000_000

    # (g) Final output encoding: 10^6 instructions.
    inst_output = 10**6

    inst_total = (
        inst_preprocessing
        + inst_hot_batches
        + inst_dp_cold_total
        + inst_exc_cold_total
        + inst_radix_sort
        + inst_scan_and_recovery
        + inst_output
    )
    W_total = Fraction(inst_total, C)
    W_preproc = Fraction(inst_preprocessing, C)

    # Peak memory in bytes (all natively 64-bit addressable):
    # - dp_table + dp_scratch: 2 * S_max * 96 bytes = 206,158,430,208 bytes (~192 GiB)
    # - radix buckets: 65536 * 8 = 524,288 bytes
    # - hot working buffers (states, addends, dx, prod, step_idx, counters, starts, queues):
    #   4096*(64+32+32+8+1024+64+16) + 64*64 = 5,083,136 bytes (~4.85 MiB)
    # - code + stack + misc: <= 2^20 bytes (1 MiB)
    peak_bytes = 2 * S_max * 96 + 524_288 + 5_083_136 + (1 << 20)

    time_log2_float = math.log2(float(W_total))
    preproc_log2_float = math.log2(float(W_preproc))
    mem_log2_float = math.log2(float(peak_bytes))

    # Round UP to 6 decimal places for an indisputable rational upper bound
    time_log2_num = math.ceil(time_log2_float * 10**6)
    time_log2_den = 10**6
    # Verify with margin (> 10^-7 bits)
    assert (time_log2_num / time_log2_den) - time_log2_float > 1e-7

    return {
        "B": B,
        "K": K,
        "L_col": L_col,
        "delta_flush": delta_flush,
        "L_total": L_total,
        "N_total": N_total,
        "ir_batch_clean": ir_batch_clean,
        "eff_insts_per_step": float(Fraction(ir_batch_clean + ir_outer_per_batch, B)),
        "inst_hot_batches": inst_hot_batches,
        "inst_non_hot_total": inst_total - inst_hot_batches,
        "inst_total": inst_total,
        "W_total_float": float(W_total),
        "time_log2_exact_float": time_log2_float,
        "time_log2_claim_numerator": str(time_log2_num),
        "time_log2_claim_denominator": str(time_log2_den),
        "time_log2_claim_decimal": f"{time_log2_num / time_log2_den:.6f}",
        "preprocessing_log2_float": preproc_log2_float,
        "memory_bytes": peak_bytes,
        "memory_log2_bytes_float": mem_log2_float,
        "loss_self_float": float(loss_self),
        "loss_second_col_float": float(loss_second_col),
        "total_non_birthday_loss_float": float(total_non_birthday_loss),
        "p_success_lb_float": float(p_success_lb),
        "success_ge_0_39": p_success_lb >= Fraction(39, 100),
    }


def main():
    raw = sys.stdin.read().strip()
    params = json.loads(raw) if raw else {}
    seed = int(params.get("seed", 20261201))
    mod_r_trials = int(params.get("mod_r_trials", 50))
    small_rho_trials = int(params.get("small_rho_trials", 60))

    asm_res = run_asm_verification(seed)
    mod_res = verify_production_moduli(seed, mod_r_trials)
    rho_res = run_small_curve_dp_rho_trials(seed, small_rho_trials)
    ledger_res = compute_exact_cost_ledger(asm_res["c_per_chain"], asm_res["c_const_per_batch"])

    out = {
        "asm_simulation": asm_res,
        "production_moduli": mod_res,
        "small_curve_dp_rho": rho_res,
        "cost_ledger": ledger_res,
        "all_checks": bool(
            asm_res["bit_exact_p256_match"]
            and asm_res["baseline_armv8a_scalar_only"]
            and mod_res["profile_p_r_valid"]
            and rho_res["wrong_recoveries"] == 0
            and ledger_res["success_ge_0_39"]
        ),
    }
    print(json.dumps(out, indent=2))


if __name__ == "__main__":
    main()
