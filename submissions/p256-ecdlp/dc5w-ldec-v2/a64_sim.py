#!/usr/bin/env python3
"""Bit-exact scalar ARMv8.7-A (+ls64+lse+rng) interpreter (Python stdlib only).

Parses real GAS/Clang .s files (.macro/.endm, .rept/.endr) with sparse flat
64-bit memory, checking 64B alignment and even-register rules for LD64B/ST64B,
256B alignment for DC ZVA, 8B alignment for LDR/LDP/STR/STP, and port FIFOs.
"""
import random
from pathlib import Path

MASK64 = (1 << 64) - 1
P = 0xffffffff00000001000000000000000000000000ffffffffffffffffffffffff
A_P256 = P - 3
B_P256 = 0x5ac635d8aa3a93e7b3ebbd55769886bc651d06b0cc53b0f63bce3c3e27d2604b
R_ORDER = 0xffffffff00000000ffffffffffffffffbce6faada7179e84f3b9cac2fc632551
G_P256 = (
    0x6b17d1f2e12c4247f8bce6e563a440f277037d812deb33a0f4a13945d898c296,
    0x4fe342e2fe1a7f9b8ee7eb4a7c0f9e162bce33576b315ececbb6406837bf51f5,
)
P1 = 0x00000000ffffffff
P3 = 0xffffffff00000001
R_MOD_P = (1 << 256) % P
R_INV = pow(1 << 256, -1, P)


def to_limbs(v, n=4):
    return [(v >> (64 * i)) & MASK64 for i in range(n)]


def from_limbs(ls):
    return sum(int(x) << (64 * i) for i, x in enumerate(ls))


def mem_put64(mem, addr, vals):
    assert (addr & 7) == 0, f'unaligned write {hex(addr)}'
    for i, v in enumerate(vals):
        mem[addr + 8 * i] = int(v) & MASK64


def mem_get64(mem, addr, n):
    assert (addr & 7) == 0, f'unaligned read {hex(addr)}'
    return [mem.get(addr + 8 * i, 0) for i in range(n)]


def ec_add(p1, p2):
    if p1 is None: return p2
    if p2 is None: return p1
    x1, y1 = p1; x2, y2 = p2
    if x1 == x2:
        if (y1 + y2) % P == 0: return None
        lam = ((3 * x1 * x1 + A_P256) * pow(2 * y1, -1, P)) % P
    else:
        lam = ((y2 - y1) * pow((x2 - x1) % P, -1, P)) % P
    x3 = (lam * lam - x1 - x2) % P
    return (x3, (lam * (x1 - x3) - y1) % P)


def ec_mul(pt, k):
    k %= R_ORDER; acc, cur = None, pt
    while k:
        if k & 1: acc = ec_add(acc, cur)
        cur = ec_add(cur, cur); k >>= 1
    return acc


def lab192_exact(x_val, m_hash, a_hash):
    return (((m_hash * x_val + a_hash) % P) << 192) // P


def split_args(s):
    out, cur, d = [], [], 0
    for ch in s:
        if ch == '[': d += 1; cur.append(ch)
        elif ch == ']': d -= 1; cur.append(ch)
        elif ch == ',' and d == 0: out.append(''.join(cur).strip()); cur = []
        else: cur.append(ch)
    if cur: out.append(''.join(cur).strip())
    return out


class A64Program:
    def __init__(self, paths):
        self.insns, self.labels, self.macros, self._uid = [], {}, {}, 0
        for p in paths:
            self._expand([ln.split('//', 1)[0].strip() for ln in Path(p).read_text().splitlines()])

    def _expand(self, lines):
        i, n = 0, len(lines)
        while i < n:
            line = lines[i]; i += 1
            if not line: continue
            low = line.lower()
            if low.startswith('.macro '):
                parts = line[7:].strip().split(None, 1)
                name = parts[0].lower()
                params = [p.strip() for p in parts[1].replace(',', ' ').split()] if len(parts) > 1 else []
                body = []
                while i < n and lines[i].lower() != '.endm':
                    body.append(lines[i]); i += 1
                assert i < n, f'unterminated .macro {name}'
                i += 1; self.macros[name] = (params, body); continue
            if low.startswith('.rept '):
                cnt = int(line[6:].strip(), 0); body, depth = [], 1
                while i < n:
                    ln = lines[i]; i += 1; ll = ln.lower()
                    if ll.startswith('.rept '): depth += 1
                    elif ll == '.endr':
                        depth -= 1
                        if depth == 0: break
                    body.append(ln)
                assert depth == 0, 'unterminated .rept'
                for _ in range(cnt): self._expand(body)
                continue
            if line.endswith(':'):
                self.labels[line[:-1].strip()] = len(self.insns); continue
            if line.startswith('.'): continue
            parts = line.split(None, 1); op = parts[0].lower()
            if op in self.macros:
                params, body = self.macros[op]
                margs = split_args(parts[1]) if len(parts) > 1 else []
                assert len(margs) == len(params), f'macro {op} arity mismatch'
                uid = str(self._uid); self._uid += 1
                subs = sorted(zip(params, margs), key=lambda kv: -len(kv[0]))
                exp = []
                for bl in body:
                    out = bl.replace('\\@', uid)
                    for pk, av in subs: out = out.replace('\\' + pk, av)
                    exp.append(out)
                self._expand(exp); continue
            self.insns.append((op, split_args(parts[1]) if len(parts) > 1 else [], line))

    def run(self, fn_name, regs=None, mem=None, ports=None, rng=None, max_steps=10_000_000, dc_zva_bytes=2048):
        r = [0] * 32
        if regs:
            for k, v in regs.items(): r[k] = int(v) & MASK64
        for k, v in ((20, P1), (21, P3), (27, 1 << 57)):
            if k not in (regs or {}): r[k] = v
        mem = {} if mem is None else mem
        ports = {} if ports is None else ports
        rng = random.Random(0) if rng is None else rng
        lr_sent = MASK64; r[30] = lr_sent; pc = self.labels[fn_name]
        cf = zf = nf = steps = 0

        def ridx(tok):
            t = tok.lower()
            if t in ('xzr', 'wzr'): return -1
            if t == 'sp': return 31
            if t[0] in 'xw' and t[1:].isdigit():
                idx = int(t[1:]); assert 0 <= idx <= 30, tok; return idx
            raise ValueError(f'bad reg {tok}')

        def rget(tok):
            idx = ridx(tok); return 0 if idx == -1 else r[idx]

        def rset(tok, val):
            idx = ridx(tok)
            if idx != -1: r[idx] = int(val) & MASK64

        def imm(tok):
            assert tok.startswith('#'), tok
            s = tok[1:].strip()
            return sum(int(p.strip(), 0) for p in s.split('+')) if '+' in s else int(s, 0)

        def src2(args, idx):
            if args[idx].startswith('#'):
                v = imm(args[idx])
                if idx + 1 < len(args):
                    sh = args[idx + 1].split(); assert sh[0].lower() == 'lsl'
                    v = (v << imm(sh[1])) & MASK64
                return v
            v = rget(args[idx])
            if idx + 1 >= len(args): return v
            kind, amt = args[idx + 1].split()[0].lower(), imm(args[idx + 1].split()[1])
            if kind == 'lsl': return (v << amt) & MASK64
            if kind == 'lsr': return v >> amt
            if kind == 'asr': return ((v - (1 << 64) if (v >> 63) else v) >> amt) & MASK64
            raise ValueError(f'bad shift {args[idx+1]}')

        def cond(cc):
            return {
                'cs': cf == 1, 'hs': cf == 1, 'cc': cf == 0, 'lo': cf == 0,
                'eq': zf == 1, 'ne': zf == 0, 'hi': cf == 1 and zf == 0,
                'ls': cf == 0 or zf == 1, 'pl': nf == 0, 'mi': nf == 1,
            }[cc.lower()]

        def paddr(args, idx):
            tok = args[idx].strip(); pre = tok.endswith(']!')
            assert tok[0] == '[' and (tok[-1] == ']' or pre), tok
            inner = [x.strip() for x in (tok[1:-2] if pre else tok[1:-1]).split(',')]
            breg, base = inner[0], rget(inner[0])
            if len(inner) == 1: off = 0
            elif inner[1].startswith('#'): off = imm(inner[1])
            else:
                off = rget(inner[1])
                if len(inner) > 2:
                    sh = inner[2].split(); assert sh[0].lower() == 'lsl'
                    off = (off << imm(sh[1])) & MASK64
            addr = (base + off) & MASK64
            if pre: rset(breg, addr)
            return breg, addr, (imm(args[idx + 1]) if idx + 1 < len(args) else None)

        while pc != lr_sent:
            steps += 1
            if steps > max_steps: raise RuntimeError('step limit exceeded')
            op, a, line = self.insns[pc]; pc += 1
            if op == 'mul': rset(a[0], (rget(a[1]) * rget(a[2])) & MASK64)
            elif op == 'madd': rset(a[0], (rget(a[1]) * rget(a[2]) + rget(a[3])) & MASK64)
            elif op == 'umulh': rset(a[0], (rget(a[1]) * rget(a[2])) >> 64)
            elif op in ('adds', 'adcs'):
                t = rget(a[1]) + src2(a, 2) + (cf if op == 'adcs' else 0)
                cf, res = (1 if t > MASK64 else 0), t & MASK64
                zf, nf = (1 if res == 0 else 0), (res >> 63) & 1; rset(a[0], res)
            elif op in ('add', 'adc'):
                rset(a[0], (rget(a[1]) + src2(a, 2) + (cf if op == 'adc' else 0)) & MASK64)
            elif op in ('subs', 'sbcs'):
                t = rget(a[1]) - src2(a, 2) - ((1 - cf) if op == 'sbcs' else 0)
                cf, res = (1 if t >= 0 else 0), t & MASK64
                zf, nf = (1 if res == 0 else 0), (res >> 63) & 1; rset(a[0], res)
            elif op in ('sub', 'sbc'):
                rset(a[0], (rget(a[1]) - src2(a, 2) - ((1 - cf) if op == 'sbc' else 0)) & MASK64)
            elif op == 'cmp':
                t = rget(a[0]) - src2(a, 1)
                cf, res = (1 if t >= 0 else 0), t & MASK64
                zf, nf = (1 if res == 0 else 0), (res >> 63) & 1
            elif op == 'tst':
                res = rget(a[0]) & src2(a, 1)
                cf, zf, nf = 0, (1 if res == 0 else 0), (res >> 63) & 1
            elif op == 'and': rset(a[0], rget(a[1]) & src2(a, 2))
            elif op == 'bic': rset(a[0], rget(a[1]) & (~src2(a, 2) & MASK64))
            elif op == 'orr': rset(a[0], rget(a[1]) | src2(a, 2))
            elif op == 'eor': rset(a[0], rget(a[1]) ^ src2(a, 2))
            elif op == 'lsr': rset(a[0], rget(a[1]) >> imm(a[2]))
            elif op == 'lsl': rset(a[0], (rget(a[1]) << imm(a[2])) & MASK64)
            elif op == 'extr': rset(a[0], (((rget(a[1]) << 64) | rget(a[2])) >> imm(a[3])) & MASK64)
            elif op == 'bfi':
                lsb, w = imm(a[2]), imm(a[3]); m = ((1 << w) - 1) << lsb
                rset(a[0], (rget(a[0]) & ~m) | ((rget(a[1]) << lsb) & m))
            elif op == 'ubfx': rset(a[0], (rget(a[1]) >> imm(a[2])) & ((1 << imm(a[3])) - 1))
            elif op == 'csel': rset(a[0], rget(a[1]) if cond(a[3]) else rget(a[2]))
            elif op == 'mov': rset(a[0], imm(a[1]) if a[1].startswith('#') else rget(a[1]))
            elif op == 'ldr':
                br, addr, post = paddr(a, 1); assert (addr & 7) == 0, line
                rset(a[0], mem.get(addr, 0))
                if post is not None: rset(br, (rget(br) + post) & MASK64)
            elif op == 'ldp':
                br, addr, post = paddr(a, 2); assert (addr & 7) == 0, line
                rset(a[0], mem.get(addr, 0)); rset(a[1], mem.get(addr + 8, 0))
                if post is not None: rset(br, (rget(br) + post) & MASK64)
            elif op == 'str':
                br, addr, post = paddr(a, 1); assert (addr & 7) == 0, line
                mem[addr] = rget(a[0])
                if post is not None: rset(br, (rget(br) + post) & MASK64)
            elif op == 'stp':
                br, addr, post = paddr(a, 2); assert (addr & 7) == 0, line
                mem[addr] = rget(a[0]); mem[addr + 8] = rget(a[1])
                if post is not None: rset(br, (rget(br) + post) & MASK64)
            elif op == 'ld64b':
                rt = ridx(a[0]); assert 0 <= rt <= 22 and (rt & 1) == 0, line
                _, addr, post = paddr(a, 1); assert post is None and (addr & 63) == 0, line
                pkt = ports[addr].pop(0) if addr in ports else [mem.get(addr + 8 * j, 0) for j in range(8)]
                for j in range(8): r[rt + j] = pkt[j] & MASK64
            elif op == 'st64b':
                rt = ridx(a[0]); assert 0 <= rt <= 22 and (rt & 1) == 0, line
                _, addr, post = paddr(a, 1); assert post is None and (addr & 63) == 0, line
                pkt = [r[rt + j] & MASK64 for j in range(8)]
                if addr in ports: ports[addr].append(pkt)
                else:
                    for j in range(8): mem[addr + 8 * j] = pkt[j]
            elif op == 'dc':
                assert a[0].lower() == 'zva', line
                addr = rget(a[1]); assert (addr & (dc_zva_bytes - 1)) == 0, line
                for j in range(dc_zva_bytes // 8): mem.pop(addr + 8 * j, None)
            elif op == 'cbz':
                if rget(a[0]) == 0: pc = self.labels[a[1]]
            elif op == 'cbnz':
                if rget(a[0]) != 0: pc = self.labels[a[1]]
            elif op in ('tbz', 'tbnz'):
                bit = (rget(a[0]) >> imm(a[1])) & 1
                if (bit == 0) if op == 'tbz' else (bit == 1): pc = self.labels[a[2]]
            elif op == 'b': pc = self.labels[a[0]]
            elif op.startswith('b.'):
                if cond(op[2:]): pc = self.labels[a[0]]
            elif op == 'bl': r[30] = pc; pc = self.labels[a[0]]
            elif op == 'ret': pc = r[30]
            elif op == 'mrs':
                assert a[1].lower() == 'rndr', line
                rset(a[0], rng.getrandbits(64)); cf = zf = nf = 0
            elif op == 'ldadd':
                _, addr, post = paddr(a, 2); assert post is None and (addr & 7) == 0, line
                old = mem.get(addr, 0); mem[addr] = (old + rget(a[0])) & MASK64; rset(a[1], old)
            elif op == 'nop': pass
            else: raise ValueError(f'unsupported insn: {line}')
        return r, cf, steps
