"""Exact scalar AArch64 (ARMv8.7-A +ls64 +lse +rng) flat 64-bit simulator.

Models standard flat 64-bit byte-addressed local RAM in [0, 2^64) per node,
plus optional blocking peer-to-peer FIFO ports mapped at a standard 4 KiB
MMIO window [PORT_BASE, PORT_BASE + 0x1000). No custom address-translation
bridge, no multiword bank latching, and no remote atomic memory accesses exist.
"""

from __future__ import annotations
import re
from collections import deque
from typing import Callable, Dict, List, Optional, Tuple

MASK64 = (1 << 64) - 1
PORT_BASE = 0xF000_0000_0000_0000
PORT_END = PORT_BASE + 0x1000
# Standard blocking port register offsets within [PORT_BASE, PORT_BASE + 0x1000):
#   +0x000: TX_PEER (64b write selects peer id along row/col for the next block)
#   +0x040: TX_DATA (64B st64b writes one 64-byte line into the blocking TX FIFO)
#   +0x080: RX_PEER (64b read returns sender peer id for the current incoming block)
#   +0x0C0: RX_DATA (64B ld64b reads one 64-byte line from the blocking RX FIFO)
PORT_TX_PEER = PORT_BASE + 0x000
PORT_TX_DATA = PORT_BASE + 0x040
PORT_RX_PEER = PORT_BASE + 0x080
PORT_RX_DATA = PORT_BASE + 0x0C0


class BlockingPort:
    """Blocking point-to-point 64B-line FIFO channel with explicit peer headers."""

    def __init__(self) -> None:
        self.tx_peer: int = 0
        self.tx_packets: List[Tuple[int, List[Tuple[int, ...]]]] = []
        self._cur_tx: Optional[List[Tuple[int, ...]]] = None
        self.rx_queue: deque[Tuple[int, List[Tuple[int, ...]]]] = deque()
        self._cur_rx_peer: int = 0
        self._cur_rx_lines: deque[Tuple[int, ...]] = deque()

    def set_tx_peer(self, peer: int) -> None:
        self.tx_peer = peer & MASK64
        buf: List[Tuple[int, ...]] = []
        self._cur_tx = buf
        self.tx_packets.append((self.tx_peer, buf))

    def push_tx_64b(self, words: Tuple[int, ...]) -> None:
        assert len(words) == 8
        if self._cur_tx is None:
            self.set_tx_peer(0)
        assert self._cur_tx is not None
        self._cur_tx.append(tuple(w & MASK64 for w in words))

    def enqueue_rx_packet(self, src_peer: int, lines: List[Tuple[int, ...]]) -> None:
        self.rx_queue.append((src_peer & MASK64, [tuple(w & MASK64 for w in ln) for ln in lines]))

    def read_rx_peer(self) -> int:
        if not self._cur_rx_lines:
            assert self.rx_queue, "BlockingPort RX underflow"
            peer, lines = self.rx_queue.popleft()
            self._cur_rx_peer = peer
            self._cur_rx_lines = deque(lines)
        return self._cur_rx_peer

    def pop_rx_64b(self) -> Tuple[int, ...]:
        if not self._cur_rx_lines:
            assert self.rx_queue, "BlockingPort RX data underflow"
            peer, lines = self.rx_queue.popleft()
            self._cur_rx_peer = peer
            self._cur_rx_lines = deque(lines)
        return self._cur_rx_lines.popleft()


class FlatMemory:
    """Standard flat 64-bit byte-addressed local memory in [0, 2^64)."""

    def __init__(self, port: Optional[BlockingPort] = None) -> None:
        self.words: Dict[int, int] = {}  # 8-byte aligned addr -> uint64
        self.port = port
        self.zva_count = 0
        self.ld64b_count = 0
        self.st64b_count = 0
        self.ldadd_count = 0

    def _check_addr(self, addr: int, align: int) -> int:
        addr &= MASK64
        assert addr % align == 0, f"Unaligned access {hex(addr)} (align {align})"
        return addr

    def load64(self, addr: int) -> int:
        a = self._check_addr(addr, 8)
        if PORT_BASE <= a < PORT_END:
            assert self.port is not None and a == PORT_RX_PEER, f"Bad port load64 {hex(a)}"
            return self.port.read_rx_peer()
        return self.words.get(a, 0)

    def store64(self, addr: int, val: int) -> None:
        a = self._check_addr(addr, 8)
        v = val & MASK64
        if PORT_BASE <= a < PORT_END:
            assert self.port is not None and a == PORT_TX_PEER, f"Bad port store64 {hex(a)}"
            self.port.set_tx_peer(v)
            return
        if v == 0:
            self.words.pop(a, None)
        else:
            self.words[a] = v

    def load64b(self, addr: int) -> Tuple[int, ...]:
        a = self._check_addr(addr, 64)
        self.ld64b_count += 1
        if PORT_BASE <= a < PORT_END:
            assert self.port is not None and a == PORT_RX_DATA, f"Bad port ld64b {hex(a)}"
            return self.port.pop_rx_64b()
        return tuple(self.words.get((a + 8 * i) & MASK64, 0) for i in range(8))

    def store64b(self, addr: int, vals: Tuple[int, ...]) -> None:
        a = self._check_addr(addr, 64)
        assert len(vals) == 8
        self.st64b_count += 1
        if PORT_BASE <= a < PORT_END:
            assert self.port is not None and a == PORT_TX_DATA, f"Bad port st64b {hex(a)}"
            self.port.push_tx_64b(vals)
            return
        for i, v in enumerate(vals):
            self.store64((a + 8 * i) & MASK64, v)

    def ldadd64(self, addr: int, delta: int) -> int:
        a = self._check_addr(addr, 8)
        assert not (PORT_BASE <= a < PORT_END), "ldadd forbidden on MMIO port"
        self.ldadd_count += 1
        old = self.words.get(a, 0)
        new = (old + delta) & MASK64
        if new == 0:
            self.words.pop(a, None)
        else:
            self.words[a] = new
        return old

    def dc_zva_256(self, addr: int) -> None:
        a = (addr & MASK64) & ~255
        assert not (PORT_BASE <= a < PORT_END), "dc zva forbidden on MMIO port"
        self.zva_count += 1
        for off in range(0, 256, 8):
            self.words.pop((a + off) & MASK64, None)

    def write_u256(self, addr: int, val: int) -> None:
        for i in range(4):
            self.store64(addr + 8 * i, (val >> (64 * i)) & MASK64)

    def read_u256(self, addr: int) -> int:
        out = 0
        for i in range(4):
            out |= self.load64(addr + 8 * i) << (64 * i)
        return out


def _parse_reg(tok: str) -> int:
    t = tok.strip().lower()
    if t in ("xzr", "wzr"):
        return 31
    if t == "sp":
        return 32
    if t == "lr":
        return 30
    assert t[0] in ("x", "w") and t[1:].isdigit(), f"Bad reg: {tok!r}"
    n = int(t[1:])
    assert 0 <= n <= 30, f"Reg out of range: {tok!r}"
    return n


def _parse_imm(tok: str) -> int:
    t = tok.strip()
    if t.startswith("#"):
        t = t[1:].strip()
    return int(t, 0)


def _split_ops(s: str) -> List[str]:
    out: List[str] = []
    depth = 0
    cur: List[str] = []
    for ch in s:
        if ch == "[":
            depth += 1
        elif ch == "]":
            depth -= 1
        if ch == "," and depth == 0:
            out.append("".join(cur).strip())
            cur = []
        else:
            cur.append(ch)
    if cur:
        out.append("".join(cur).strip())
    return out


class AArch64Sim:
    """Instruction-exact scalar AArch64 interpreter over FlatMemory."""

    def __init__(self, asm_text: str) -> None:
        self.insns: List[Tuple[str, List[str], str]] = []
        self.labels: Dict[str, int] = {}
        self._parse(asm_text)

    def _parse(self, asm_text: str) -> None:
        for raw_line in asm_text.splitlines():
            line = raw_line.split("//", 1)[0].split(";", 1)[0].strip()
            if not line:
                continue
            if line.startswith("."):
                continue
            while ":" in line:
                m = re.match(r"^([A-Za-z_.$][A-Za-z0-9_.$]*)\s*:\s*(.*)$", line)
                if not m:
                    break
                lbl, line = m.group(1), m.group(2).strip()
                self.labels[lbl] = len(self.insns)
                if not line:
                    break
            if not line:
                continue
            parts = line.split(None, 1)
            mnem = parts[0].lower()
            ops = _split_ops(parts[1]) if len(parts) > 1 else []
            self.insns.append((mnem, ops, line))

    @staticmethod
    def _add64(a: int, b: int, c_in: int = 0) -> Tuple[int, int, int, int, int]:
        a &= MASK64
        b &= MASK64
        full = a + b + c_in
        res = full & MASK64
        n = (res >> 63) & 1
        z = 1 if res == 0 else 0
        c = 1 if full > MASK64 else 0
        sa = a >> 63
        sb = b >> 63
        sr = res >> 63
        v = 1 if (sa == sb and sr != sa) else 0
        return res, n, z, c, v

    @staticmethod
    def _cond_holds(cc: str, n: int, z: int, c: int, v: int) -> bool:
        if cc == "eq":
            return z == 1
        if cc == "ne":
            return z == 0
        if cc in ("cs", "hs"):
            return c == 1
        if cc in ("cc", "lo"):
            return c == 0
        if cc == "mi":
            return n == 1
        if cc == "pl":
            return n == 0
        if cc == "hi":
            return c == 1 and z == 0
        if cc == "ls":
            return c == 0 or z == 1
        if cc == "ge":
            return n == v
        if cc == "lt":
            return n != v
        if cc == "gt":
            return z == 0 and n == v
        if cc == "le":
            return z == 1 or n != v
        raise AssertionError(f"Unsupported cond: {cc}")

    @staticmethod
    def _parse_mem(op: str, regs: List[int]) -> Tuple[int, Optional[int], int]:
        """Parse [Xn], [Xn, #imm], [Xn, #imm]!, or [Xn], #imm. Returns (addr, wb_reg, wb_val)."""
        s = op.strip()
        if s.endswith("!"):
            inner = s[1:-2].strip()
            parts = _split_ops(inner)
            rn = _parse_reg(parts[0])
            off = _parse_imm(parts[1]) if len(parts) > 1 else 0
            addr = (regs[rn] + off) & MASK64
            return addr, rn, addr
        assert s.startswith("[") and s.endswith("]"), f"Bad mem op: {op!r}"
        parts = _split_ops(s[1:-1])
        rn = _parse_reg(parts[0])
        base = regs[rn]
        if len(parts) == 1:
            return base, None, 0
        if len(parts) == 2:
            if parts[1].startswith("#") or parts[1][0] in "-0123456789":
                return (base + _parse_imm(parts[1])) & MASK64, None, 0
            rm = _parse_reg(parts[1])
            return (base + regs[rm]) & MASK64, None, 0
        rm = _parse_reg(parts[1])
        sh_tok = parts[2].lower().split()
        assert sh_tok[0] == "lsl"
        sh = _parse_imm(sh_tok[1])
        return (base + ((regs[rm] << sh) & MASK64)) & MASK64, None, 0

    def run(
        self,
        entry: str,
        init_regs: Dict[str, int],
        mem: FlatMemory,
        rndr_fn: Optional[Callable[[], Tuple[int, bool]]] = None,
        max_steps: int = 5_000_000,
    ) -> Tuple[Dict[str, int], int]:
        regs = [0] * 33  # 0..30 = x0..x30, 31 = xzr, 32 = sp
        regs[32] = 0x8313_001F_FFFF_0000  # default flat stack pointer inside [0, 2^64)
        regs[30] = MASK64  # sentinel return PC (survives 64-bit stp/ldp!)
        for k, v in init_regs.items():
            idx = _parse_reg(k)
            if idx != 31:
                regs[idx] = v & MASK64
        pc = self.labels[entry]
        N = Z = C = V = 0
        steps = 0

        def rget(idx: int) -> int:
            return 0 if idx == 31 else regs[idx]

        def rset(idx: int, val: int) -> None:
            if idx != 31:
                regs[idx] = val & MASK64

        while pc != MASK64:
            assert 0 <= pc < len(self.insns), f"PC out of bounds: {pc}"
            assert steps < max_steps, f"Step cap {max_steps} exceeded at PC={pc}: {self.insns[pc][2]}"
            mnem, ops, raw = self.insns[pc]
            steps += 1
            next_pc = pc + 1

            if mnem == "nop":
                pass
            elif mnem == "ret":
                next_pc = regs[30]
            elif mnem == "bl":
                regs[30] = pc + 1
                next_pc = self.labels[ops[0]]
            elif mnem == "b":
                next_pc = self.labels[ops[0]]
            elif mnem.startswith("b."):
                if self._cond_holds(mnem[2:], N, Z, C, V):
                    next_pc = self.labels[ops[0]]
            elif mnem == "cbz":
                if rget(_parse_reg(ops[0])) == 0:
                    next_pc = self.labels[ops[1]]
            elif mnem == "cbnz":
                if rget(_parse_reg(ops[0])) != 0:
                    next_pc = self.labels[ops[1]]
            elif mnem == "tbz":
                if ((rget(_parse_reg(ops[0])) >> _parse_imm(ops[1])) & 1) == 0:
                    next_pc = self.labels[ops[2]]
            elif mnem == "tbnz":
                if ((rget(_parse_reg(ops[0])) >> _parse_imm(ops[1])) & 1) == 1:
                    next_pc = self.labels[ops[2]]
            elif mnem == "mov":
                rd = _parse_reg(ops[0])
                if ops[1].startswith("#") or ops[1][0] in "-0123456789":
                    rset(rd, _parse_imm(ops[1]))
                else:
                    rset(rd, rget(_parse_reg(ops[1])))
            elif mnem == "movz":
                rd = _parse_reg(ops[0])
                imm = _parse_imm(ops[1])
                sh = _parse_imm(ops[2].split()[1]) if len(ops) > 2 else 0
                rset(rd, imm << sh)
            elif mnem == "movk":
                rd = _parse_reg(ops[0])
                imm = _parse_imm(ops[1]) & 0xFFFF
                sh = _parse_imm(ops[2].split()[1]) if len(ops) > 2 else 0
                cur = rget(rd) & ~(0xFFFF << sh)
                rset(rd, cur | (imm << sh))
            elif mnem == "movn":
                rd = _parse_reg(ops[0])
                imm = _parse_imm(ops[1])
                sh = _parse_imm(ops[2].split()[1]) if len(ops) > 2 else 0
                rset(rd, (~(imm << sh)) & MASK64)
            elif mnem in ("add", "adds", "sub", "subs"):
                rd = _parse_reg(ops[0])
                rn = rget(_parse_reg(ops[1]))
                if ops[2].startswith("#") or ops[2][0] in "-0123456789":
                    op2 = _parse_imm(ops[2])
                    if len(ops) > 3:
                        st = ops[3].lower().split()
                        assert st[0] == "lsl"
                        op2 = (op2 << _parse_imm(st[1])) & MASK64
                else:
                    op2 = rget(_parse_reg(ops[2]))
                    if len(ops) > 3:
                        st = ops[3].lower().split()
                        sh = _parse_imm(st[1])
                        if st[0] == "lsl":
                            op2 = (op2 << sh) & MASK64
                        elif st[0] == "lsr":
                            op2 = op2 >> sh
                        else:
                            raise AssertionError(f"Unsupported shift in {raw}")
                if mnem in ("sub", "subs"):
                    res, n, z, c, v = self._add64(rn, (~op2) & MASK64, 1)
                else:
                    res, n, z, c, v = self._add64(rn, op2, 0)
                rset(rd, res)
                if mnem.endswith("s"):
                    N, Z, C, V = n, z, c, v
            elif mnem in ("adc", "adcs", "sbc", "sbcs"):
                rd = _parse_reg(ops[0])
                rn = rget(_parse_reg(ops[1]))
                rm = rget(_parse_reg(ops[2]))
                if mnem in ("sbc", "sbcs"):
                    res, n, z, c, v = self._add64(rn, (~rm) & MASK64, C)
                else:
                    res, n, z, c, v = self._add64(rn, rm, C)
                rset(rd, res)
                if mnem.endswith("s"):
                    N, Z, C, V = n, z, c, v
            elif mnem in ("neg", "negs"):
                rd = _parse_reg(ops[0])
                rm = rget(_parse_reg(ops[1]))
                res, n, z, c, v = self._add64(0, (~rm) & MASK64, 1)
                rset(rd, res)
                if mnem == "negs":
                    N, Z, C, V = n, z, c, v
            elif mnem in ("cmp", "cmn"):
                rn = rget(_parse_reg(ops[0]))
                op2 = _parse_imm(ops[1]) if (ops[1].startswith("#") or ops[1][0] in "-0123456789") else rget(_parse_reg(ops[1]))
                if mnem == "cmp":
                    _, N, Z, C, V = self._add64(rn, (~op2) & MASK64, 1)
                else:
                    _, N, Z, C, V = self._add64(rn, op2, 0)
            elif mnem in ("and", "ands", "orr", "eor", "bic", "tst"):
                if mnem == "tst":
                    rd = 31
                    rn = rget(_parse_reg(ops[0]))
                    op_src = ops[1]
                    rest = ops[2:]
                else:
                    rd = _parse_reg(ops[0])
                    rn = rget(_parse_reg(ops[1]))
                    op_src = ops[2]
                    rest = ops[3:]
                op2 = _parse_imm(op_src) if (op_src.startswith("#") or op_src[0] in "-0123456789") else rget(_parse_reg(op_src))
                if rest:
                    st = rest[0].lower().split()
                    sh = _parse_imm(st[1])
                    if st[0] == "lsl":
                        op2 = (op2 << sh) & MASK64
                    elif st[0] == "lsr":
                        op2 = op2 >> sh
                    else:
                        raise AssertionError(f"Unsupported shift in {raw}")
                if mnem in ("and", "ands", "tst"):
                    res = (rn & op2) & MASK64
                elif mnem == "orr":
                    res = (rn | op2) & MASK64
                elif mnem == "eor":
                    res = (rn ^ op2) & MASK64
                else:
                    res = (rn & (~op2)) & MASK64
                rset(rd, res)
                if mnem in ("ands", "tst"):
                    N, Z, C, V = (res >> 63) & 1, 1 if res == 0 else 0, 0, 0
            elif mnem in ("lsl", "lsr", "asr"):
                rd = _parse_reg(ops[0])
                rn = rget(_parse_reg(ops[1]))
                sh = (_parse_imm(ops[2]) if ops[2].startswith("#") else rget(_parse_reg(ops[2]))) & 63
                if mnem == "lsl":
                    rset(rd, (rn << sh) & MASK64)
                elif mnem == "lsr":
                    rset(rd, rn >> sh)
                else:
                    sval = rn - (1 << 64) if (rn >> 63) else rn
                    rset(rd, (sval >> sh) & MASK64)
            elif mnem == "extr":
                rd = _parse_reg(ops[0])
                rn = rget(_parse_reg(ops[1]))
                rm = rget(_parse_reg(ops[2]))
                lsb = _parse_imm(ops[3])
                assert 0 <= lsb < 64
                comb = (rn << 64) | rm
                rset(rd, (comb >> lsb) & MASK64)
            elif mnem == "ubfx":
                rd = _parse_reg(ops[0])
                rn = rget(_parse_reg(ops[1]))
                lsb = _parse_imm(ops[2])
                width = _parse_imm(ops[3])
                rset(rd, (rn >> lsb) & ((1 << width) - 1))
            elif mnem == "bfi":
                rd = _parse_reg(ops[0])
                rn = rget(_parse_reg(ops[1]))
                lsb = _parse_imm(ops[2])
                width = _parse_imm(ops[3])
                mask = ((1 << width) - 1) << lsb
                cur = rget(rd) & ~mask
                rset(rd, cur | ((rn & ((1 << width) - 1)) << lsb))
            elif mnem == "bfxil":
                rd = _parse_reg(ops[0])
                rn = rget(_parse_reg(ops[1]))
                lsb = _parse_imm(ops[2])
                width = _parse_imm(ops[3])
                mask = (1 << width) - 1
                cur = rget(rd) & ~mask
                rset(rd, cur | ((rn >> lsb) & mask))
            elif mnem == "mul":
                rset(_parse_reg(ops[0]), (rget(_parse_reg(ops[1])) * rget(_parse_reg(ops[2]))) & MASK64)
            elif mnem == "umulh":
                rset(_parse_reg(ops[0]), (rget(_parse_reg(ops[1])) * rget(_parse_reg(ops[2]))) >> 64)
            elif mnem == "csel":
                rd = _parse_reg(ops[0])
                v = rget(_parse_reg(ops[1])) if self._cond_holds(ops[3].lower(), N, Z, C, V) else rget(_parse_reg(ops[2]))
                rset(rd, v)
            elif mnem == "cinc":
                rd = _parse_reg(ops[0])
                rn = rget(_parse_reg(ops[1]))
                rset(rd, rn + (1 if self._cond_holds(ops[2].lower(), N, Z, C, V) else 0))
            elif mnem == "cset":
                rset(_parse_reg(ops[0]), 1 if self._cond_holds(ops[1].lower(), N, Z, C, V) else 0)
            elif mnem == "ldr":
                rt = _parse_reg(ops[0])
                if len(ops) == 3 and ops[1].startswith("[") and ops[1].endswith("]"):
                    rn = _parse_reg(ops[1][1:-1])
                    addr = regs[rn]
                    rset(rt, mem.load64(addr))
                    regs[rn] = (addr + _parse_imm(ops[2])) & MASK64
                else:
                    addr, wb_r, wb_v = self._parse_mem(ops[1], regs)
                    rset(rt, mem.load64(addr))
                    if wb_r is not None:
                        regs[wb_r] = wb_v
            elif mnem == "str":
                rt = _parse_reg(ops[0])
                if len(ops) == 3 and ops[1].startswith("[") and ops[1].endswith("]"):
                    rn = _parse_reg(ops[1][1:-1])
                    addr = regs[rn]
                    mem.store64(addr, rget(rt))
                    regs[rn] = (addr + _parse_imm(ops[2])) & MASK64
                else:
                    addr, wb_r, wb_v = self._parse_mem(ops[1], regs)
                    mem.store64(addr, rget(rt))
                    if wb_r is not None:
                        regs[wb_r] = wb_v
            elif mnem == "ldp":
                rt1, rt2 = _parse_reg(ops[0]), _parse_reg(ops[1])
                if len(ops) == 4 and ops[2].startswith("[") and ops[2].endswith("]"):
                    rn = _parse_reg(ops[2][1:-1])
                    addr = regs[rn]
                    v1, v2 = mem.load64(addr), mem.load64((addr + 8) & MASK64)
                    rset(rt1, v1)
                    rset(rt2, v2)
                    regs[rn] = (addr + _parse_imm(ops[3])) & MASK64
                else:
                    addr, wb_r, wb_v = self._parse_mem(ops[2], regs)
                    v1, v2 = mem.load64(addr), mem.load64((addr + 8) & MASK64)
                    rset(rt1, v1)
                    rset(rt2, v2)
                    if wb_r is not None:
                        regs[wb_r] = wb_v
            elif mnem == "stp":
                rt1, rt2 = _parse_reg(ops[0]), _parse_reg(ops[1])
                if len(ops) == 4 and ops[2].startswith("[") and ops[2].endswith("]"):
                    rn = _parse_reg(ops[2][1:-1])
                    addr = regs[rn]
                    mem.store64(addr, rget(rt1))
                    mem.store64((addr + 8) & MASK64, rget(rt2))
                    regs[rn] = (addr + _parse_imm(ops[3])) & MASK64
                else:
                    addr, wb_r, wb_v = self._parse_mem(ops[2], regs)
                    mem.store64(addr, rget(rt1))
                    mem.store64((addr + 8) & MASK64, rget(rt2))
                    if wb_r is not None:
                        regs[wb_r] = wb_v
            elif mnem == "ld64b":
                rt = _parse_reg(ops[0])
                assert ops[1].startswith("[") and ops[1].endswith("]") and "," not in ops[1], f"Bad ld64b addr: {raw}"
                rn = _parse_reg(ops[1][1:-1])
                assert 0 <= rt <= 22 and (rt % 2 == 0), f"Invalid LD64B Xt: {raw}"
                assert not (rt <= rn <= rt + 7), f"ARMv8.7-A LD64B overlap forbidden: {raw}"
                vals = mem.load64b(rget(rn))
                for i in range(8):
                    rset(rt + i, vals[i])
            elif mnem == "st64b":
                rt = _parse_reg(ops[0])
                assert ops[1].startswith("[") and ops[1].endswith("]") and "," not in ops[1], f"Bad st64b addr: {raw}"
                rn = _parse_reg(ops[1][1:-1])
                assert 0 <= rt <= 22 and (rt % 2 == 0), f"Invalid ST64B Xt: {raw}"
                vals = tuple(rget(rt + i) for i in range(8))
                mem.store64b(rget(rn), vals)
            elif mnem == "ldadd":
                rs, rt = _parse_reg(ops[0]), _parse_reg(ops[1])
                assert ops[2].startswith("[") and ops[2].endswith("]") and "," not in ops[2], f"Bad ldadd addr: {raw}"
                rn = _parse_reg(ops[2][1:-1])
                old = mem.ldadd64(rget(rn), rget(rs))
                rset(rt, old)
            elif mnem == "dc":
                assert ops[0].lower() == "zva", f"Unsupported dc: {raw}"
                mem.dc_zva_256(rget(_parse_reg(ops[1])))
            elif mnem == "mrs":
                rd = _parse_reg(ops[0])
                assert ops[1].lower() == "rndr", f"Unsupported mrs: {raw}"
                assert rndr_fn is not None, "rndr_fn required for mrs Xd, rndr"
                val, ok = rndr_fn()
                if ok:
                    rset(rd, val)
                    N, Z, C, V = 0, 0, 0, 0
                else:
                    rset(rd, 0)
                    N, Z, C, V = 0, 1, 0, 0
            else:
                raise AssertionError(f"Unsupported instruction: {raw}")

            pc = next_pc

        out = {f"x{i}": regs[i] for i in range(31)}
        out["sp"] = regs[32]
        return out, steps
