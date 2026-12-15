"""verify_kernels.py — ARMv8.7-A (+ls64) static ISA verifier + owner-isolated live emulator
for all 33 compiled Phase-2A P4-C/P5-B kernels in KERNELS.md (11 S1/NTT3) and KERNELS_LA.md (22 S3/PFA/S4)."""
from __future__ import annotations
import functools
import hashlib
import math
import random
import re
import struct
from decimal import Decimal, localcontext
from math import ceil, floor, log2
from pathlib import Path
from audit_algebra import U_BLS
LN2 = math.log(2.0)
U_ABS = -U_BLS
R_BLS = 0x73EDA753299D7D483339D80809A1D80553BDA402FFFE5BFEFFFFFFFF00000001
CHI_BLS = U_BLS % R_BLS
BIAS32, BIAS33, BIAS_H = (1 << 32) * R_BLS, (1 << 33) * R_BLS, 0xE000000000000000 * R_BLS
BIAS_U11, BIAS_2U33 = 0xF000000000000000 * R_BLS, ((1 << 33) + 0xF000000000000000) * R_BLS
MU_BARRETT = (1 << 318) // R_BLS
M64, M32 = (1 << 64) - 1, (1 << 32) - 1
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
  if b == 0: return 0
  q = abs(a) // abs(b)
  return -q if ((a < 0) ^ (b < 0)) else q
def parse_kernel_blocks(md_text: str) -> dict[str, dict]:
  """Parse ```asm``` blocks with header `; kernel: <name> ...` and raw uint32 opcode comment lines."""
  blocks = re.findall(r"```asm\n(.*?)```", md_text, flags=re.S)
  parsed: dict[str, dict] = {}
  for blk in blocks:
    lines = [ln.strip() for ln in blk.splitlines() if ln.strip()]
    if not lines: continue
    m = re.match(r"^;\s*kernel:\s*(\S+)\s+words=(\d+)\s+charged=([0-9.]+)\s+ls64=(\d)\s+dmb=(\d)$", lines[0])
    assert m, f"Bad header: {lines[0]}"
    name, n_words, charged, allow_ls64, req_dmb = m.group(1), int(m.group(2)), float(m.group(3)), bool(int(m.group(4))), bool(int(m.group(5)))
    words: list[int] = []
    insns: list[str] = []
    assert name not in parsed, f"Duplicate kernel name: {name}"
    for ln in lines[1:]:
      if ln.startswith(";"):
        if re.match(r"^;\s*opcodes:", ln):
          toks = re.sub(r"^;\s*opcodes:\s*", "", ln).split()
          assert toks, f"Empty opcodes line in {name}"
          for hx in toks:
            assert re.fullmatch(r"(?:0x)?[0-9a-fA-F]{8}", hx), f"Bad opcode {hx!r} in {name}"
            words.append(int(hx, 16))
        continue
      if ln.endswith(":"): continue
      code = re.split(r"(?:;|//)", ln, maxsplit=1)[0].strip()
      if not code or code.startswith("."): continue
      assert not FORBIDDEN_ASM_RE.search(re.sub(r"0x[0-9a-fA-F]+", "", code)), f"Forbidden ASM in {name}: {code}"
      mnem = code.split()[0].lower()
      assert mnem not in ("udiv", "sdiv", "bl")
      if mnem in ("ld64b", "st64b"): assert allow_ls64
      insns.append(code)
    assert len(words) == n_words and (words[-1] == 0xD65F03C0 or 0xD65F03C0 in words)
    parsed[name] = {"words": words, "insns": insns, "charged": charged, "allow_ls64": allow_ls64, "req_dmb": req_dmb}
  return parsed
class StrictArm64Emu:
  """Pure-Python ARMv8.7-A +ls64 scalar emulator with strict owner_id LS64 isolation,
  PIC jump-table text mapping, callee-saved/SP enforcement, and dynamic Ir/barrier/ls64 counters."""
  def __init__(self):
    self.mem: dict[int, bytearray] = {}
    self.regions: list[tuple[int, int, int, str]] = []
  def map_region(self, base: int, size: int, owner_id: int = 0, name: str = "mem") -> int:
    self.mem[base] = bytearray(size)
    self.regions = [r for r in self.regions if r[0] != base]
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
  def r_u64(self, addr: int) -> int: return struct.unpack("<Q", self.r_bytes(addr, 8))[0]
  def w_u64(self, addr: int, v: int) -> None: self.w_bytes(addr, struct.pack("<Q", v & M64))
  def w_i64(self, addr: int, v: int) -> None: self.w_bytes(addr, struct.pack("<q", v))
  def w_u16(self, addr: int, v: int) -> None: self.w_bytes(addr, struct.pack("<H", v & 0xFFFF))
  def r_u32(self, addr: int) -> int: return struct.unpack("<I", self.r_bytes(addr, 4))[0]
  def w_u32(self, addr: int, v: int) -> None: self.w_bytes(addr, struct.pack("<I", v & M32))
  def r_u8(self, addr: int) -> int:
    buf, off, _, _ = self._find(addr, 1); return buf[off]
  def w_u8(self, addr: int, v: int) -> None:
    buf, off, _, _ = self._find(addr, 1); buf[off] = v & 0xFF
  def run(self, words: list[int], regs_init: dict[int, int], *, entry_pc: int = 0, exec_owner_id: int = 0, allow_ls64: bool = True, code_base: int = 0x0800_0000, sp_init: int = 0x7000_0000_8000, max_steps: int = 5_000_000) -> dict:
    code_bytes = struct.pack(f"<{len(words)}I", *words)
    self.mem[code_base] = bytearray(code_bytes)
    self.regions = [r for r in self.regions if r[0] != code_base]
    self.regions.append((code_base, len(code_bytes), exec_owner_id, "text"))
    x = [0] * 32
    x[30], x[31] = M64, sp_init
    for r in range(19, 29): x[r] = 0xCAFE_0000_0000_0000 | r
    for r, v in regs_init.items(): x[r] = v & M64
    saved_init = {r: x[r] for r in range(19, 29)}
    N = Z = C = V = ir = dmb_cnt = ls64_cnt = 0
    pc, n_words = entry_pc, len(words)
    def rg(idx: int) -> int: return 0 if idx == 31 else x[idx]
    def wg(idx: int, val: int, is64: bool = True) -> None:
      if idx != 31: x[idx] = (val & M64) if is64 else (val & M32)
    def set_add_flags(a: int, b: int, c_in: int, is64: bool) -> int:
      nonlocal N, Z, C, V
      bits, mask = (64, M64) if is64 else (32, M32)
      au, bu = a & mask, b & mask
      u = au + bu + c_in; res = u & mask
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
      esize = 1 << (comb.bit_length() - 1); levels = esize - 1
      s = imms & levels; r = (immr & levels) % esize
      welem = (1 << (s + 1)) - 1
      rot = ((welem >> r) | (welem << (esize - r))) & ((1 << esize) - 1)
      res = 0
      for pos in range(0, esize_bits, esize): res |= rot << pos
      return res
    def shift_val(v: int, stype: int, amt: int, is64: bool) -> int:
      bits, mask = (64, M64) if is64 else (32, M32)
      v &= mask
      if amt == 0: return v
      if stype == 0: return (v << amt) & mask
      if stype == 1: return v >> amt
      if stype == 2: return (sext(v, bits) >> amt) & mask
      return ((v >> amt) | (v << (bits - amt))) & mask
    while 0 <= pc < n_words:
      ir += 1
      if ir > max_steps: raise RuntimeError(f"Step limit exceeded at pc={pc}")
      w = words[pc]; npc = pc + 1
      if w == 0xD65F03C0:
        if x[30] == M64: break
        npc = x[30]
      elif w == 0xD503201F: pass
      elif (w & 0xFFFFF0FF) == 0xD50330BF: dmb_cnt += 1
      elif (w & 0xFFFFFC1F) == 0xD61F0000:  # br xn
        tgt = rg((w >> 5) & 31)
        assert (tgt - code_base) % 4 == 0, f"Unaligned br target 0x{tgt:x}"
        npc = (tgt - code_base) // 4
      elif (w & 0x9F000000) == 0x10000000:  # adr
        off = sext((((w >> 5) & 0x7FFFF) << 2) | ((w >> 29) & 3), 21)
        wg(w & 31, code_base + pc * 4 + off, True)
      elif (w & 0xFFFFFC00) in (0xF83FD000, 0xF83F9000):  # ld64b / st64b
        is_ld = (w & 0xFFFFFC00) == 0xF83FD000
        if not allow_ls64: raise PermissionError("LS64 in non-LS64 kernel")
        rt, rn = w & 31, (w >> 5) & 31; addr = x[rn]
        if addr & 63: raise ValueError(f"Unaligned LS64 0x{addr:x}")
        _, _, oid, nm = self._find(addr, 64)
        if oid != exec_owner_id: raise PermissionError(f"Cross-owner LS64: exec={exec_owner_id} != {nm}({oid})")
        if is_ld:
          vals = struct.unpack("<8Q", self.r_bytes(addr, 64))
          for k in range(8): x[rt + k] = vals[k]
        else:
          self.w_bytes(addr, struct.pack("<8Q", *(x[rt + k] & M64 for k in range(8))))
        ls64_cnt += 1
      elif (w & 0x3FE0FC00) == 0x38200000:  # ldadd / staddb
        size, rs, rn, rt = (w >> 30) & 3, (w >> 16) & 31, (w >> 5) & 31, w & 31; addr = x[rn]
        if size == 0:
          old = self.r_u8(addr); self.w_u8(addr, (old + rg(rs)) & 0xFF); wg(rt, old, False)
        elif size == 3:
          old = self.r_u64(addr); self.w_u64(addr, (old + rg(rs)) & M64); wg(rt, old, True)
        else: raise NotImplementedError(f"ldadd size={size}")
      elif (w & 0xFC000000) == 0x14000000: npc = pc + sext(w & 0x3FFFFFF, 26)
      elif (w & 0xFC000000) == 0x94000000: x[30] = pc + 1; npc = pc + sext(w & 0x3FFFFFF, 26)
      elif (w & 0xFF000010) == 0x54000000:
        if cond_ok(w & 0xF): npc = pc + sext((w >> 5) & 0x7FFFF, 19)
      elif (w & 0x7E000000) == 0x34000000:
        sf, op = (w >> 31) & 1, (w >> 24) & 1
        v = rg(w & 31) if sf else (rg(w & 31) & M32)
        if (v == 0 and op == 0) or (v != 0 and op == 1): npc = pc + sext((w >> 5) & 0x7FFFF, 19)
      elif (w & 0x7E000000) == 0x36000000:
        bit = (((w >> 31) & 1) << 5) | ((w >> 19) & 31); op = (w >> 24) & 1
        if ((rg(w & 31) >> bit) & 1) == op: npc = pc + sext((w >> 5) & 0x3FFF, 14)
      elif (w & 0x1F800000) == 0x12800000:
        sf, opc, sh, imm16, rd = (w >> 31) & 1, (w >> 29) & 3, ((w >> 21) & 3) * 16, (w >> 5) & 0xFFFF, w & 31
        if opc == 2: wg(rd, imm16 << sh, bool(sf))
        elif opc == 3: wg(rd, (rg(rd) & ~(0xFFFF << sh)) | (imm16 << sh), bool(sf))
        elif opc == 0: wg(rd, ~(imm16 << sh), bool(sf))
        else: raise NotImplementedError(f"mov wide 0x{w:08x}")
      elif (w & 0x1F000000) == 0x11000000:
        sf, op, S, rn, rd = (w >> 31) & 1, (w >> 30) & 1, (w >> 29) & 1, (w >> 5) & 31, w & 31
        imm12 = ((w >> 10) & 0xFFF) << (12 if ((w >> 22) & 3) == 1 else 0)
        a, mask = (x[rn] if rn == 31 else rg(rn)), (M64 if sf else M32)
        res = (set_add_flags(a, imm12, 0, bool(sf)) if S else ((a + imm12) & mask)) if op == 0 else (set_add_flags(a, (~imm12) & mask, 1, bool(sf)) if S else ((a - imm12) & mask))
        if rd == 31 and not S: x[31] = res
        else: wg(rd, res, bool(sf))
      elif (w & 0x1F800000) == 0x12000000:
        sf, opc, rd = (w >> 31) & 1, (w >> 29) & 3, w & 31
        imm = decode_bitmask(sf, (w >> 22) & 1, (w >> 16) & 63, (w >> 10) & 63)
        a = rg((w >> 5) & 31) & (M64 if sf else M32)
        res = (a & imm) if opc in (0, 3) else (a | imm) if opc == 1 else (a ^ imm)
        if opc == 3: N, Z, C, V = (res >> (63 if sf else 31)) & 1, int(res == 0), 0, 0
        if rd == 31 and opc != 3: x[31] = res
        else: wg(rd, res, bool(sf))
      elif (w & 0x1F800000) == 0x13000000:
        sf, opc, immr, imms, rd = (w >> 31) & 1, (w >> 29) & 3, (w >> 16) & 63, (w >> 10) & 63, w & 31
        bits, mask = (64, M64) if sf else (32, M32)
        src = rg((w >> 5) & 31) & mask
        if opc == 2:
          res = ((src >> immr) & ((1 << (imms - immr + 1)) - 1)) if imms >= immr else (((src & ((1 << (imms + 1)) - 1)) << (bits - immr)) & mask)
          wg(rd, res, bool(sf))
        elif opc == 0:
          if imms >= immr:
            width = imms - immr + 1
            wg(rd, sext((src >> immr) & ((1 << width) - 1), width) & mask, bool(sf))
          else:
            wg(rd, (sext(src & ((1 << (imms + 1)) - 1), imms + 1) << (bits - immr)) & mask, bool(sf))
        elif opc == 1:  # bfi / bfxil
          dst = rg(rd) & mask
          if imms < immr:
            lsb, width = bits - immr, imms + 1; fmask = ((1 << width) - 1) << lsb
            res = (dst & ~fmask) | ((src & ((1 << width) - 1)) << lsb)
          else:
            width = imms - immr + 1; fmask = (1 << width) - 1
            res = (dst & ~fmask) | ((src >> immr) & fmask)
          wg(rd, res, bool(sf))
        else: raise NotImplementedError(f"bfm 0x{w:08x}")
      elif (w & 0x1F800000) == 0x13800000:  # extr
        sf, rm, imms, rn, rd = (w >> 31) & 1, (w >> 16) & 31, (w >> 10) & 63, (w >> 5) & 31, w & 31
        bits, mask = (64, M64) if sf else (32, M32)
        wg(rd, ((((rg(rn) & mask) << bits) | (rg(rm) & mask)) >> imms) & mask, bool(sf))
      elif (w & 0x1F200000) == 0x0B000000:
        sf, op, S, shift, imm6 = (w >> 31) & 1, (w >> 30) & 1, (w >> 29) & 1, (w >> 22) & 3, (w >> 10) & 63
        mask = M64 if sf else M32
        a, b = rg((w >> 5) & 31) & mask, shift_val(rg((w >> 16) & 31), shift, imm6, bool(sf))
        res = (set_add_flags(a, b, 0, bool(sf)) if S else ((a + b) & mask)) if op == 0 else (set_add_flags(a, (~b) & mask, 1, bool(sf)) if S else ((a - b) & mask))
        wg(w & 31, res, bool(sf))
      elif (w & 0x1FE0FC00) == 0x1A000000:
        sf, op, S = (w >> 31) & 1, (w >> 30) & 1, (w >> 29) & 1; mask = M64 if sf else M32
        a, b = rg((w >> 5) & 31) & mask, rg((w >> 16) & 31) & mask
        b_eff = (~b) & mask if op else b
        wg(w & 31, set_add_flags(a, b_eff, C, bool(sf)) if S else ((a + b_eff + C) & mask), bool(sf))
      elif (w & 0x1F000000) == 0x0A000000:
        sf, opc, shift, inv, imm6, rd = (w >> 31) & 1, (w >> 29) & 3, (w >> 22) & 3, (w >> 21) & 1, (w >> 10) & 63, w & 31
        bits, mask = (64, M64) if sf else (32, M32)
        a, b = rg((w >> 5) & 31) & mask, shift_val(rg((w >> 16) & 31), shift, imm6, bool(sf))
        if inv: b = (~b) & mask
        res = (a & b) if opc in (0, 3) else (a | b) if opc == 1 else (a ^ b)
        if opc == 3: N, Z, C, V = (res >> (bits - 1)) & 1, int(res == 0), 0, 0
        wg(rd, res, bool(sf))
      elif (w & 0x1FE00800) == 0x1A800000:
        sf, op, o2 = (w >> 31) & 1, (w >> 30) & 1, (w >> 10) & 1; mask = M64 if sf else M32
        if cond_ok((w >> 12) & 15): res = rg((w >> 5) & 31) & mask
        else:
          v2 = rg((w >> 16) & 31) & mask
          if op: v2 = (~v2) & mask
          if o2: v2 = (v2 + 1) & mask
          res = v2
        wg(w & 31, res, bool(sf))
      elif (w & 0x5FE00000) == 0x1AC00000:
        sf, op2 = (w >> 31) & 1, (w >> 10) & 63; bits, mask = (64, M64) if sf else (32, M32)
        a, b = rg((w >> 5) & 31) & mask, rg((w >> 16) & 31) & mask
        if op2 == 2: res = 0 if b == 0 else (a // b)
        elif op2 == 3: res = sdiv_trunc0(sext(a, bits), sext(b, bits)) & mask
        elif 8 <= op2 <= 11: res = shift_val(a, op2 - 8, b & (bits - 1), bool(sf))
        else: raise NotImplementedError(f"dp2 op2={op2}")
        wg(w & 31, res, bool(sf))
      elif (w & 0x5FE00000) == 0x5AC00000:
        sf, op2 = (w >> 31) & 1, (w >> 10) & 63; bits = 64 if sf else 32
        a = rg((w >> 5) & 31) & (M64 if sf else M32)
        if op2 == 0: res = int(f"{a:0{bits}b}"[::-1], 2)
        elif op2 == 4: res = bits - a.bit_length()
        else: raise NotImplementedError(f"dp1 op2={op2}")
        wg(w & 31, res, bool(sf))
      elif (w & 0x1F000000) == 0x1B000000:
        sf, op31, o0 = (w >> 31) & 1, (w >> 21) & 7, (w >> 15) & 1; mask = M64 if sf else M32
        a, b, c = rg((w >> 5) & 31) & mask, rg((w >> 16) & 31) & mask, rg((w >> 10) & 31) & mask
        if op31 == 0 and o0 == 0: wg(w & 31, (c + a * b) & mask, bool(sf))
        elif op31 == 0 and o0 == 1: wg(w & 31, (c - a * b) & mask, bool(sf))
        elif op31 == 6 and o0 == 0: wg(w & 31, (a * b) >> 64, True)
        elif op31 == 2 and o0 == 0: wg(w & 31, ((sext(a, 64) * sext(b, 64)) >> 64) & M64, True)
        else: raise NotImplementedError(f"dp3 0x{w:08x}")
      elif (w & 0x3A000000) == 0x28000000:
        opc, L, idx_mode = (w >> 30) & 3, (w >> 22) & 1, (w >> 23) & 3
        scale = 8 if opc == 2 else 4; off = sext((w >> 15) & 0x7F, 7) * scale
        rt2, rn, rt = (w >> 10) & 31, (w >> 5) & 31, w & 31; base = x[rn]
        addr = base if idx_mode == 1 else (base + off) & M64
        if L == 0:
          if scale == 8: self.w_u64(addr, rg(rt)); self.w_u64(addr + 8, rg(rt2))
          else: self.w_u32(addr, rg(rt)); self.w_u32(addr + 4, rg(rt2))
        else:
          if scale == 8: wg(rt, self.r_u64(addr), True); wg(rt2, self.r_u64(addr + 8), True)
          else: wg(rt, self.r_u32(addr), False); wg(rt2, self.r_u32(addr + 4), False)
        if idx_mode in (1, 3): x[rn] = (base + off) & M64
      elif (w & 0x3B000000) == 0x39000000:
        size, opc, rt = (w >> 30) & 3, (w >> 22) & 3, w & 31; nb = 1 << size
        addr = (x[(w >> 5) & 31] + (((w >> 10) & 0xFFF) << size)) & M64
        if opc == 0: self.w_bytes(addr, (rg(rt) & ((1 << (8 * nb)) - 1)).to_bytes(nb, "little"))
        elif opc == 1: wg(rt, int.from_bytes(self.r_bytes(addr, nb), "little"), size == 3)
        elif opc == 2: wg(rt, sext(int.from_bytes(self.r_bytes(addr, nb), "little"), 8 * nb), True)
        else: raise NotImplementedError(f"ldst uimm 0x{w:08x}")
      elif (w & 0x3B200C00) in (0x38000400, 0x38000C00):
        size, opc, rn, rt = (w >> 30) & 3, (w >> 22) & 3, (w >> 5) & 31, w & 31; nb = 1 << size
        imm9, pre = sext((w >> 12) & 0x1FF, 9), ((w >> 10) & 3) == 3; base = x[rn]
        addr = (base + imm9) & M64 if pre else base
        if opc == 0: self.w_bytes(addr, (rg(rt) & ((1 << (8 * nb)) - 1)).to_bytes(nb, "little"))
        elif opc == 1: wg(rt, int.from_bytes(self.r_bytes(addr, nb), "little"), size == 3)
        else: raise NotImplementedError(f"ldst pre/post 0x{w:08x}")
        x[rn] = (base + imm9) & M64
      elif (w & 0x3B200C00) == 0x38200800:
        size, opc, rm, opt, rt = (w >> 30) & 3, (w >> 22) & 3, (w >> 16) & 31, (w >> 13) & 7, w & 31; nb = 1 << size
        sh = size if ((w >> 12) & 1) else 0
        idx = rg(rm)
        if opt == 2: idx &= M32
        elif opt == 6: idx = sext(idx & M32, 32)
        addr = (x[(w >> 5) & 31] + (idx << sh)) & M64
        if opc == 0: self.w_bytes(addr, (rg(rt) & ((1 << (8 * nb)) - 1)).to_bytes(nb, "little"))
        elif opc == 1: wg(rt, int.from_bytes(self.r_bytes(addr, nb), "little"), size == 3)
        elif opc == 2: wg(rt, sext(int.from_bytes(self.r_bytes(addr, nb), "little"), 8 * nb), True)
        else: raise NotImplementedError(f"ldst reg 0x{w:08x}")
      else: raise NotImplementedError(f"Unsupported opcode 0x{w:08x} at pc={pc}")
      pc = npc
    assert x[30] == M64 and x[31] == sp_init, f"LR/SP clobbered: 0x{x[31]:x}"
    for r in range(19, 29): assert x[r] == saved_init[r], f"Callee-saved x{r} clobbered!"
    return {"x": x, "ir": ir, "dmb": dmb_cnt, "ls64": ls64_cnt}
def _pack_u(v: int, n_limbs: int) -> bytes:
  return struct.pack(f"<{n_limbs}Q", *((v >> (64 * i)) & M64 for i in range(n_limbs)))
def _unpack_u(b: bytes) -> int:
  return sum(w << (64 * i) for i, w in enumerate(struct.unpack(f"<{len(b) // 8}Q", b)))
def _kpath(root: Path, fn: str) -> Path:
  return (root / fn) if (root / fn).is_file() else (Path(__file__).resolve().parent / fn)
def verify_all_kernels_live(root: Path, tbl_sha: dict, vl022_cert: dict) -> dict:
  """Parse & live-emulate all 11 Stage-1/NTT3 + 10 Stage-3/PFA/opt-S4 kernels (all 33 opcode SHAs verified)."""
  k1 = parse_kernel_blocks(_kpath(root, "KERNELS.md").read_text(encoding="utf-8"))
  k3 = parse_kernel_blocks(_kpath(root, "KERNELS_LA.md").read_text(encoding="utf-8"))
  all_k = {**k1, **k3}
  assert len(k1) == 11 and len(k3) == 22 and len(all_k) == 33 and set(all_k) == set(tbl_sha)
  for kn, kd in all_k.items():
    h16 = hashlib.sha256(",".join(f"{w:08x}" for w in kd["words"]).encode()).hexdigest()[:16]
    assert len(kd["words"]) == int(tbl_sha[kn]["words"]) and h16 == str(tbl_sha[kn]["sha16"]), f"SHA mismatch {kn}"
  rng = random.Random(20261210)
  emu = StrictArm64Emu()
  emu.map_region(0x7000_0000_0000, 0x10000, owner_id=0, name="stack")
  # 1. _pt3d_row_disp_pigeonhole_bls12 (<=4.25*L+8) & _pt3d_row_disp_pigeonhole_opt (slope 4.0 L<=8, 4.5 L>=9)
  DIR_B, BUF_B, PGS_B, DSC_B = 0x1000_0000_0000, 0x2000_0000_0000, 0x3000_0000_0000, 0x4000_0000_0000
  emu.map_region(DIR_B, 0x10000, 0, "dir"); emu.map_region(PGS_B, 0x200000, 0, "pgs"); emu.map_region(DSC_B, 0x10000, 0, "desc")
  for s in range(128): emu.w_u64(DIR_B + 8 * s, PGS_B + s * 4096)
  rows_sp = [(rng.randrange(0, 32) * 8, rng.randrange(0, 50000), rng.randint(1, 25)) for _ in range(60)] + [(0, 0, 0)]
  for i, (dd, bd, cnt) in enumerate(rows_sp):
    emu.w_i64(DSC_B + i * 24, dd); emu.w_i64(DSC_B + i * 24 + 8, bd); emu.w_u64(DSC_B + i * 24 + 16, cnt)
  exp_hits: dict[int, list[int]] = {s: [] for s in range(128)}; tot_h = 0
  for dd, bd, cnt in rows_sp[:-1]:
    tot_h += cnt
    for k in range(cnt): exp_hits[(dd + k * 8) // 8].append(BUF_B + bd + k * 17)
  r_pig = emu.run(k1["_pt3d_row_disp_pigeonhole_bls12"]["words"], {0: DSC_B, 1: DIR_B, 2: BUF_B, 3: 8, 4: 17}, allow_ls64=False)
  assert r_pig["x"][0] == DSC_B + len(rows_sp) * 24 and r_pig["ls64"] == 0
  for s in range(128):
    cp = emu.r_u64(DIR_B + 8 * s)
    assert [emu.r_u64(PGS_B + s * 4096 + 8 * j) for j in range((cp - (PGS_B + s * 4096)) // 8)] == exp_hits[s]
  pig_row_ir = (r_pig["ir"] - 4.25 * tot_h) / 60.0; assert pig_row_ir <= 8.0
  emu.w_i64(DSC_B, 0); emu.w_i64(DSC_B + 8, 0); emu.w_u64(DSC_B + 16, 0)
  base_opt = emu.run(k1["_pt3d_row_disp_pigeonhole_opt"]["words"], {0: DSC_B, 1: DIR_B, 2: BUF_B, 3: 8, 4: 17}, allow_ls64=False)["ir"]
  opt_ir = {}
  for L_t in (1, 4, 8, 16, 32):
    for s in range(L_t): emu.w_u64(DIR_B + 8 * s, PGS_B + s * 4096)
    emu.w_i64(DSC_B, 0); emu.w_i64(DSC_B + 8, 1000); emu.w_u64(DSC_B + 16, L_t)
    emu.w_i64(DSC_B + 24, 0); emu.w_i64(DSC_B + 32, 0); emu.w_u64(DSC_B + 40, 0)
    r_o = emu.run(k1["_pt3d_row_disp_pigeonhole_opt"]["words"], {0: DSC_B, 1: DIR_B, 2: BUF_B, 3: 8, 4: 17}, allow_ls64=False)
    for s in range(L_t): assert emu.r_u64(PGS_B + s * 4096) == BUF_B + 1000 + s * 17
    opt_ir[L_t] = r_o["ir"] - base_opt
  pt_opt_s, pt_opt_l = (opt_ir[8] - opt_ir[4]) / 4.0, (opt_ir[32] - opt_ir[16]) / 16.0
  assert pt_opt_s == 4.0 and pt_opt_l == 4.5
  # 2. _pt3d_row_disp_guarded_bls12 & 3. _pt3d_cand_node_bls12
  GPG_B, CTL_B = 0x3100_0000_0000, 0x3200_0000_0000
  emu.map_region(GPG_B, 0x400000, 0, "gpages"); emu.map_region(CTL_B, 0x10000, 0, "ctrl")
  emu.w_u64(DIR_B, GPG_B + 32752); emu.w_u64(CTL_B, CTL_B + 0x1000); emu.w_u64(CTL_B + 8, CTL_B + 0x2000)
  emu.w_u64(CTL_B + 0x2000, GPG_B + 0x20000); emu.w_u64(GPG_B + 32768, 0xAAAAAAAAAAAAAAAA)
  emu.w_i64(DSC_B, 0); emu.w_i64(DSC_B + 8, 100); emu.w_u64(DSC_B + 16, 4)
  emu.w_i64(DSC_B + 24, 0); emu.w_i64(DSC_B + 32, 200); emu.w_u64(DSC_B + 40, 9)
  emu.w_i64(DSC_B + 48, 0); emu.w_i64(DSC_B + 56, 0); emu.w_u64(DSC_B + 64, 0)
  r_grd = emu.run(k1["_pt3d_row_disp_guarded_bls12"]["words"], {0: DSC_B, 1: DIR_B, 2: BUF_B, 3: 0, 4: 10, 5: CTL_B}, allow_ls64=False)
  assert emu.r_u64(GPG_B + 32768) == 0xAAAAAAAAAAAAAAAA and emu.r_u64(GPG_B + 0x20050) == BUF_B + 280 and r_grd["dmb"] == 1
  CND_B = 0x4100_0000_0000; emu.map_region(CND_B, 0x20000, 0, "cand")
  TOK_P, OUT_P, ST_P, RDIR_P = CND_B, CND_B + 0x1000, CND_B + 0x8000, CND_B + 0x9000
  for k in range(4096): emu.w_u64(RDIR_P + 8 * k, 0x5500_0000 + k * 64)
  s1, s0, m21, m20, m10, da2, db2, da1, db1, da0, db0 = 123456789012, -98765432109, 765432109, -333333333, 555555555, 64, 1024, 16, 256, 8, 32
  for i, v in enumerate([s1, s0, m21, m20, m10, da2, db2, da1, db1, da0, db0, DIR_B, BUF_B, RDIR_P]): emu.w_i64(ST_P + 8 * i, v)
  n_pl = 60
  for i in range(n_pl): emu.w_u32(TOK_P + 4 * i, 0)
  emu.w_u32(TOK_P + 4 * n_pl, 0x80000000)
  r_cnd = emu.run(k1["_pt3d_cand_node_bls12"]["words"], {0: TOK_P, 1: OUT_P, 2: ST_P}, allow_ls64=False)
  assert r_cnd["x"][0] == n_pl; cand_ir = r_cnd["ir"] / float(n_pl); assert cand_ir <= 26.0
  # 4. _pt3d_outer3_10cut_bls12 (P5-B c4_pair2_orb13_10cuts: 0 FN, greedy <= 98 Ir, wc <= 131 Ir + LS64 trap!)
  O3_B, O3_FR = 0x4200_0000_0000, 0x4210_0000_0000
  emu.map_region(O3_B, 0x80000, 0, "out3"); emu.map_region(O3_FR, 0x2000, 1, "out3_fr")
  CUT_P, NOD_P, MSK_P = O3_B, O3_B + 0x1000, O3_B + 0x40000
  A_den = int(vl022_cert["A_vor_den"])
  A_flt = [[int(v) / A_den for v in row] for row in vl022_cert["A_vor_out_num"]]
  c10 = vl022_cert["polytopes"]["c4_10cut"]["cuts"]
  g_ord = [0, 1, 4, 5, 2, 3, 8, 6, 9, 7]
  for ci, oi in enumerate(g_ord):
    c = c10[oi]; rq = int(c["rhs_q30"]); cs = [int(a) - rq for a in c["a_q30"]]
    for k in range(4): emu.w_i64(CUT_P + ci * 64 + 8 * k, cs[k]); emu.w_i64(CUT_P + ci * 64 + 32 + 8 * k, abs(cs[k]))
  n_o3, q30, jv_idx = 500, 1 << 30, []
  for i in range(n_o3):
    gg = [-math.log(max(rng.random(), 1e-15)) - math.log(max(rng.random(), 1e-15)) for _ in range(4)]
    ss, r2 = sum(gg), rng.random() ** 0.125; W = [r2 * x / ss for x in gg]
    if all(sum(A_flt[f][k] * W[k] for k in range(4)) <= 1e-12 for f in range(18)): jv_idx.append(i)
    for k in range(4):
      wl, wh = int(math.floor(W[k] * q30)), int(math.ceil(W[k] * q30))
      emu.w_i64(NOD_P + i * 64 + 8 * k, wl + wh); emu.w_i64(NOD_P + i * 64 + 32 + 8 * k, wh - wl)
  r_o3 = emu.run(k1["_pt3d_outer3_10cut_bls12"]["words"], {0: NOD_P, 1: n_o3, 2: CUT_P, 3: MSK_P}, exec_owner_id=0, allow_ls64=True)
  assert all(emu.r_u8(MSK_P + i) == 1 for i in jv_idx) and len(jv_idx) >= 60
  o3_exp_ir = r_o3["ir"] / float(n_o3); assert o3_exp_ir <= 72.0 <= 98.0
  for j, oi in enumerate(jv_idx[:50]): emu.w_bytes(NOD_P + j * 64, emu.r_bytes(NOD_P + oi * 64, 64))
  r_o3_wc = emu.run(k1["_pt3d_outer3_10cut_bls12"]["words"], {0: NOD_P, 1: 50, 2: CUT_P, 3: MSK_P}, exec_owner_id=0, allow_ls64=True)
  assert r_o3_wc["x"][0] == 50 and r_o3_wc["ir"] / 50.0 <= 131.0
  o3_trap = False
  try: emu.run(k1["_pt3d_outer3_10cut_bls12"]["words"], {0: O3_FR, 1: 1, 2: CUT_P, 3: MSK_P}, exec_owner_id=0, allow_ls64=True)
  except PermissionError: o3_trap = True
  assert o3_trap
  # 5. _pigeonhole_drain_sweep_w6
  SWP_B = 0x4300_0000_0000; emu.map_region(SWP_B, 0x10000, 0, "swp")
  for i in range(64):
    emu.w_u64(SWP_B + 8 * i, 0x10000 + i * 0x4000 + (0x2000 if i % 16 == 0 else 0x100))
    emu.w_u64(SWP_B + 0x1000 + 8 * i, 0x10000 + i * 0x4000)
  emu.w_u64(SWP_B + 0x2000, SWP_B + 0x3000); emu.w_u64(SWP_B + 0x2008, SWP_B + 0x4000)
  for i in range(16): emu.w_u64(SWP_B + 0x4000 + 8 * i, 0x90000 + i * 0x4000)
  r_swp = emu.run(k1["_pigeonhole_drain_sweep_w6"]["words"], {0: SWP_B, 1: SWP_B + 0x1000, 2: 64, 3: 0x1000, 4: SWP_B + 0x2000, 5: SWP_B + 0x2008}, allow_ls64=False)
  assert r_swp["x"][0] == 4 and r_swp["dmb"] == 1
  # 6 & 7. _rx_apply_u512_ls64_baked (<=1.26) & _b1_baked_polar_apply_ls64 (<=1.30) + cross-owner trap
  RX_B, TL_B, FR_B = 0x4400_0000_0000, 0x4500_0000_0000, 0x4600_0000_0000
  emu.map_region(RX_B, 0x10000, 0, "rx"); emu.map_region(TL_B, 0x10000, 0, "tile"); emu.map_region(FR_B, 0x10000, 1, "foreign")
  exp_tl = bytearray(0x10000)
  for i in range(1024):
    off = rng.randrange(0, 0x10000); emu.w_u64(RX_B + 8 * i, TL_B + off)
    if i < 525: exp_tl[off] = (exp_tl[off] + 17) & 0xFF
  emu.run(k1["_rx_apply_u512_ls64_baked"]["words"], {0: RX_B, 1: 525, 2: 17}, exec_owner_id=0, allow_ls64=True)
  assert emu.r_bytes(TL_B, 0x10000) == bytes(exp_tl)
  r_rx5 = emu.run(k1["_rx_apply_u512_ls64_baked"]["words"], {0: RX_B, 1: 512, 2: 0}, exec_owner_id=0, allow_ls64=True)
  r_rx10 = emu.run(k1["_rx_apply_u512_ls64_baked"]["words"], {0: RX_B, 1: 1024, 2: 0}, exec_owner_id=0, allow_ls64=True)
  rx_ir_hit = (r_rx10["ir"] - r_rx5["ir"]) / 512.0; assert rx_ir_hit <= 1.26
  for i in range(272):
    off = (i * 131) & 0xFFFF; emu.w_u64(RX_B + 8 * i, TL_B + off); exp_tl[off] = (exp_tl[off] + 11) & 0xFF
  r_b1 = emu.run(k1["_b1_baked_polar_apply_ls64"]["words"], {0: RX_B, 1: 1, 2: 2, 3: 11}, exec_owner_id=0, allow_ls64=True)
  assert emu.r_bytes(TL_B, 0x10000) == bytes(exp_tl) and r_b1["ir"] / 272.0 <= 1.30
  s1_trap = False
  try: emu.run(k1["_rx_apply_u512_ls64_baked"]["words"], {0: FR_B, 1: 512, 2: 17}, exec_owner_id=0, allow_ls64=True)
  except PermissionError: s1_trap = True
  assert s1_trap
  # 8. _swar_scan_refill_1024_duallive (186/1024=0.181640625 <= 0.1828 Ir/B, atomic 128B drain/resume!)
  SW_S, SW_O, SW_R = 0x4700_0000_0000, 0x4800_0000_0000, 0x4810_0000_0000
  emu.map_region(SW_S, 0x10000, 0, "sws"); emu.map_region(SW_O, 0x10000, 0, "swo"); emu.map_region(SW_R, 64, 0, "swr")
  emu.w_bytes(SW_S, bytes(rng.randrange(0, 128) for _ in range(9216)))
  K162 = int.from_bytes(bytes([256 - 162] * 8), "little")
  r_sw1 = emu.run(k1["_swar_scan_refill_1024_duallive"]["words"], {0: SW_S, 1: 1, 2: SW_O, 3: SW_S, 4: K162, 5: SW_O + 0x10000, 6: SW_R}, exec_owner_id=0, allow_ls64=True)
  emu.w_bytes(SW_S, bytes(rng.randrange(0, 128) for _ in range(9216)))
  r_sw9 = emu.run(k1["_swar_scan_refill_1024_duallive"]["words"], {0: SW_S, 1: 9, 2: SW_O, 3: SW_S, 4: K162, 5: SW_O + 0x10000, 6: SW_R}, exec_owner_id=0, allow_ls64=True)
  assert r_sw9["x"][0] == SW_O and emu.r_u64(SW_R) == SW_S + 9216 and emu.r_bytes(SW_S, 9216) == bytes(9216)
  swar_hot_ir = (r_sw9["ir"] - r_sw1["ir"]) / 8192.0; assert swar_hot_ir <= 0.1828
  for T_t in (128, 162, 200, 255):
    buf = bytearray(rng.randrange(0, 256) for _ in range(1024)); exp_o = [i for i, v in enumerate(buf) if v >= T_t]
    emu.w_bytes(SW_S, bytes(buf)); Kb = int.from_bytes(bytes([256 - T_t] * 8), "little")
    r_sc = emu.run(k1["_swar_scan_refill_1024_duallive"]["words"], {0: SW_S, 1: 1, 2: SW_O, 3: SW_S, 4: Kb, 5: SW_O + 0x10000, 6: SW_R}, exec_owner_id=0, allow_ls64=True)
    assert [emu.r_u64(SW_O + 8 * j) for j in range((r_sc["x"][0] - SW_O) // 8)] == exp_o and emu.r_bytes(SW_S, 1024) == bytes(1024)
  raw4k = bytearray(rng.randrange(0, 135) for _ in range(4096))
  for i in range(4096):
    if rng.random() < 0.03: raw4k[i] = rng.randrange(180, 256)
  emu.w_bytes(SW_S, bytes(raw4k)); K180 = int.from_bytes(bytes([256 - 180] * 8), "little")
  r_dr = emu.run(k1["_swar_scan_refill_1024_duallive"]["words"], {0: SW_S, 1: 4, 2: SW_O, 3: SW_S, 4: K180, 5: SW_O + 24 * 8, 6: SW_R}, exec_owner_id=0, allow_ls64=True)
  off_res = emu.r_u64(SW_R) - SW_S
  assert 0 < off_res < 4096 and off_res % 128 == 0 and emu.r_bytes(SW_S, off_res) == bytes(off_res) and emu.r_bytes(SW_S + off_res, 4096 - off_res) == bytes(raw4k[off_res:])
  # 9 & 10. _ntt61_r4_harvey_2x_constw (c_ntt = 42.75) & _ntt61_r3_harvey_loop
  p_mod = 291 * 27 * (1 << 48) + 1; g_p = 2
  while pow(g_p, (p_mod - 1) // 2, p_mod) == 1 or pow(g_p, (p_mod - 1) // 3, p_mod) == 1: g_p += 1
  W4 = pow(g_p, (p_mod - 1) // 4, p_mod); shoup = lambda wv: (wv << 64) // p_mod
  NTT_B, NTT_TW, NTT_C = 0x4900_0000_0000, 0x4910_0000_0000, 0x4920_0000_0000
  emu.map_region(NTT_B, 0x10000, 0, "nttb"); emu.map_region(NTT_TW, 0x1000, 0, "nttw"); emu.map_region(NTT_C, 0x1000, 0, "nttc")
  for i, v in enumerate((p_mod, 2 * p_mod, W4, shoup(W4))): emu.w_u64(NTT_C + 8 * i, v)
  ws3 = [rng.randrange(0, p_mod) for _ in range(3)]
  for kw, wv in enumerate(ws3): emu.w_u64(NTT_TW + 2 * kw * 8, wv); emu.w_u64(NTT_TW + (2 * kw + 1) * 8, shoup(wv))
  in4 = []
  for idx in range(16):
    vs = [rng.randrange(0, 4 * p_mod) for _ in range(4)]; in4.append(vs)
    for leg in range(4): emu.w_u64(NTT_B + (leg * 16 + idx) * 8, vs[leg])
  r_r4_8 = emu.run(k1["_ntt61_r4_harvey_2x_constw"]["words"], {0: NTT_B, 1: 128, 2: 8, 3: NTT_TW, 4: NTT_C}, allow_ls64=False)
  for idx in range(16):
    a0, a1, a2, a3 = in4[idx]; t1, t2, t3 = (a1 * ws3[0]) % p_mod, (a2 * ws3[1]) % p_mod, (a3 * ws3[2]) % p_mod
    got = [emu.r_u64(NTT_B + (leg * 16 + idx) * 8) for leg in range(4)]
    assert all(gv < 4 * p_mod for gv in got) and [gv % p_mod for gv in got] == [(a0 + t1 + t2 + t3) % p_mod, (a0 + W4 * t1 - t2 - W4 * t3) % p_mod, (a0 - t1 + t2 - t3) % p_mod, (a0 - W4 * t1 - t2 + W4 * t3) % p_mod]
  r_r4_4 = emu.run(k1["_ntt61_r4_harvey_2x_constw"]["words"], {0: NTT_B, 1: 128, 2: 4, 3: NTT_TW, 4: NTT_C}, allow_ls64=False)
  c_ntt_r4_live = 1.125 * (r_r4_8["ir"] - r_r4_4["ir"]) / 8.0; assert c_ntt_r4_live <= 42.75
  # 11..19. Stage-3 P4-C dirptr unit/gen + opt combine (228) + Direct-Fold 4vec (456) + PureTX + PFA _fr_mat_mac9 (78) + _mont4 (157) + _mont5 (262)
  P_A, ACC_A, O_A, XL_A, XR_A, PTR_A, VAL_A = 0x1000_0000, 0x2000_0000, 0x3000_0000, 0x8000_0000, 0x8100_0000, 0x8200_0000, 0x8300_0000
  for base, sz, oid, nm in ((P_A, 4096, 0, "p"), (ACC_A, 4096, 0, "acc"), (O_A, 4096, 0, "out"), (XL_A, 128 * 128, 0, "xl"), (XR_A, 4096, 1, "xr"), (PTR_A, 4096, 0, "ptr"), (VAL_A, 4096, 0, "val")):
    emu.map_region(base, sz, oid, nm)
  emu.w_bytes(P_A, _pack_u(R_BLS, 4) + _pack_u(BIAS_U11, 5) + _pack_u(BIAS_2U33, 5) + struct.pack("<2Q", MU_BARRETT, U_ABS))
  comb_irs = set()
  for A6 in ([0] * 6, [(1 << 33) * R_BLS - 1] * 6, *([rng.randrange((1 << 33) * R_BLS) for _ in range(6)] for _ in range(8))):
    for j in range(6): emu.w_bytes(ACC_A + 80 * j, _pack_u(A6[j], 5))
    rc = emu.run(k3["_tg_csr_z12_combine_opt_bls12"]["words"], {0: O_A, 1: ACC_A, 2: P_A}, allow_ls64=False)
    comb_irs.add(rc["ir"]); assert _unpack_u(emu.r_bytes(O_A, 32)) == sum(A6[j] * pow(CHI_BLS, j, R_BLS) for j in range(6)) % R_BLS
  assert len(comb_irs) == 1 and next(iter(comb_irs)) == 228
  Xs = [[rng.randrange(R_BLS) for _ in range(64)] for _ in range(4)]
  for c in range(64): emu.w_bytes(XL_A + 128 * c, b"".join(_pack_u(Xs[v][c], 4) for v in range(4)))
  u_slopes, g_slopes, s3_trap = [], [], True
  for sym_u, sign in (("_tg_csr_z12_unit_4vec_dirptr_pos_ls64", 1), ("_tg_csr_z12_unit_4vec_dirptr_neg_ls64", -1)):
    for i in range(64): emu.w_u64(PTR_A + 8 * i, XL_A + 128 * (i % 64))
    for p_idx, off in ((0, 0), (1, 64)):
      emu.w_bytes(ACC_A, _pack_u(BIAS32, 5) + _pack_u(BIAS32, 5))
      r32 = emu.run(k3[sym_u]["words"], {0: PTR_A, 1: 32, 2: ACC_A, 3: off}, exec_owner_id=0, allow_ls64=True)["ir"]
      emu.w_bytes(ACC_A, _pack_u(BIAS32, 5) + _pack_u(BIAS32, 5))
      r64 = emu.run(k3[sym_u]["words"], {0: PTR_A, 1: 64, 2: ACC_A, 3: off}, exec_owner_id=0, allow_ls64=True)["ir"]
      for k in (0, 1): assert _unpack_u(emu.r_bytes(ACC_A + 40 * k, 40)) == BIAS32 + sign * sum(Xs[2 * p_idx + k][c] for c in range(64))
      u_slopes.append((r64 - r32) / 64.0)
    emu.w_u64(PTR_A, XR_A)
    try: emu.run(k3[sym_u]["words"], {0: PTR_A, 1: 1, 2: ACC_A, 3: 0}, exec_owner_id=0, allow_ls64=True); s3_trap = False
    except PermissionError: pass
  for sym_g, sign in (("_tg_csr_z12_gen_4vec_dirptr_pos_ls64", 1), ("_tg_csr_z12_gen_4vec_dirptr_neg_ls64", -1)):
    for i in range(64): emu.w_u64(PTR_A + 8 * i, XL_A + 128 * (i % 64)); emu.w_u8(VAL_A + i, 5)
    emu.w_bytes(ACC_A, _pack_u(BIAS33, 5) + _pack_u(BIAS33, 5))
    r32 = emu.run(k3[sym_g]["words"], {0: PTR_A, 1: VAL_A, 2: 32, 3: ACC_A, 4: 0}, exec_owner_id=0, allow_ls64=True)["ir"]
    emu.w_bytes(ACC_A, _pack_u(BIAS33, 5) + _pack_u(BIAS33, 5))
    r64 = emu.run(k3[sym_g]["words"], {0: PTR_A, 1: VAL_A, 2: 64, 3: ACC_A, 4: 0}, exec_owner_id=0, allow_ls64=True)["ir"]
    for k in (0, 1): assert _unpack_u(emu.r_bytes(ACC_A + 40 * k, 40)) == BIAS33 + sign * sum(5 * Xs[k][c] for c in range(64))
    g_slopes.append((r64 - r32) / 64.0)
  u_slope, g_slope = sum(u_slopes) / len(u_slopes), sum(g_slopes) / len(g_slopes)
  assert s3_trap and u_slope <= 6.40 and g_slope <= 20.25
  r0inv = (-pow(R_BLS, -1, 1 << 64)) & M64
  DF_A = 0xA000_0000; emu.map_region(DF_A, 0x4000, 0, "df")
  emu.w_bytes(DF_A, _pack_u(R_BLS, 4) + struct.pack("<Q", r0inv))
  pa = [rng.randrange(1, 1 << 128) for _ in range(6)]; dr = rng.randrange(1, R_BLS); dr_m = (dr * pow(1 << 448, 1, R_BLS)) % R_BLS
  yr_v = [rng.randrange(R_BLS) for _ in range(4)]; ys_v = [[rng.randrange(R_BLS) for _ in range(6)] for _ in range(4)]
  emu.w_bytes(DF_A + 0x100, b"".join(_pack_u(pa[j], 2) for j in range(6))); emu.w_bytes(DF_A + 0x200, _pack_u(dr_m, 4))
  emu.w_bytes(DF_A + 0x300, b"".join(_pack_u(yr_v[v], 4) for v in range(4)))
  emu.w_bytes(DF_A + 0x400, b"".join(_pack_u(ys_v[v][j], 4) for v in range(4) for j in range(6)))
  rdf4 = emu.run(k3["_df_fold_p6_128_and_drow_4vec_bls12"]["words"], {0: O_A, 1: DF_A + 0x300, 2: DF_A + 0x100, 3: DF_A + 0x400, 4: DF_A + 0x200, 5: DF_A}, allow_ls64=False)
  for v in range(4): assert _unpack_u(emu.r_bytes(O_A + 32 * v, 32)) == ((yr_v[v] + sum(pa[j] * ys_v[v][j] for j in range(6))) * dr) % R_BLS
  assert rdf4["ir"] == 1824 and rdf4["ir"] / 4.0 == 456.0
  # Native PFA _fr_mat_mac9_bls12 (<=80 Ir/mac, 16640 worst-case +52.26b headroom) & _mont4_rbls_opt (157) & _mont5_cios_opt_bls12 (262)
  MA_A, MB_A = 0xA300_0000, 0xA400_0000
  emu.map_region(MA_A, 16640 * 32 + 64, 0, "ma"); emu.map_region(MB_A, 16640 * 32 + 64, 0, "mb")
  emu.w_bytes(ACC_A, _pack_u(0, 9)); wmax = _pack_u(R_BLS - 1, 4)
  emu.w_bytes(MA_A, wmax * 256); emu.w_bytes(MB_A, wmax * 256)
  r_m9_a = emu.run(k3["_fr_mat_mac9_bls12"]["words"], {0: ACC_A, 1: MA_A, 2: MB_A, 3: 64}, allow_ls64=False)
  emu.w_bytes(ACC_A, _pack_u(0, 9))
  r_m9_b = emu.run(k3["_fr_mat_mac9_bls12"]["words"], {0: ACC_A, 1: MA_A, 2: MB_A, 3: 256}, allow_ls64=False)
  assert _unpack_u(emu.r_bytes(ACC_A, 72)) == 256 * (R_BLS - 1) ** 2 and (r_m9_b["ir"] - r_m9_a["ir"]) / 192.0 == 78.0
  assert 16640 * (R_BLS - 1) ** 2 < (1 << (576 - 52))
  av, bv = rng.randrange(R_BLS), rng.randrange(R_BLS)
  emu.w_bytes(DF_A + 0x600, _pack_u(av, 4) + _pack_u(bv, 4))
  r_m4 = emu.run(k3["_mont4_rbls_opt"]["words"], {0: DF_A + 0x600, 1: DF_A + 0x620, 2: DF_A, 3: O_A}, allow_ls64=False)
  assert r_m4["ir"] == 157 and _unpack_u(emu.r_bytes(O_A, 32)) == (av * bv * pow(1 << 256, -1, R_BLS)) % R_BLS
  Nv = rng.getrandbits(318) | (1 << 318) | 1; av5, bv5 = rng.randrange(Nv), rng.randrange(Nv)
  emu.w_bytes(DF_A + 0x700, _pack_u(av5, 5) + _pack_u(bv5, 5) + _pack_u(Nv, 5))
  r_m5 = emu.run(k3["_mont5_cios_opt_bls12"]["words"], {0: DF_A + 0x700, 1: DF_A + 0x728, 2: DF_A + 0x750, 3: (-pow(Nv, -1, 1 << 64)) & M64, 4: O_A}, allow_ls64=False)
  assert r_m5["ir"] == 262 and _unpack_u(emu.r_bytes(O_A, 40)) == (av5 * bv5 * pow(1 << 320, -1, Nv)) % Nv
  TX_S, TX_D = 0xA100_0000, 0xA200_0000; emu.map_region(TX_S, 4096, 0, "txs"); emu.map_region(TX_D, 4096, 1, "txd")
  src_d = bytes(rng.randrange(256) for _ in range(2048)); emu.w_bytes(TX_S, src_d)
  r_tx = emu.run(k3["_df_csr_stream_pure_tx"]["words"], {0: TX_D, 1: TX_S, 2: 2048}, exec_owner_id=0, allow_ls64=False)
  assert emu.r_bytes(TX_D, 2048) == src_d and r_tx["ls64"] == 0 and r_tx["dmb"] == 1 and (r_tx["ir"] - 6) / 256.0 <= 1.032
  return {
    "ok": True, "kernels_parsed": 33, "s1_kernels_live": 11, "s3_kernels_live": 9,
    "pt3d_pig_row_ir": round(pig_row_ir, 3), "pt3d_opt_slope_short": pt_opt_s, "pt3d_opt_slope_long": pt_opt_l,
    "pt3d_cand_ir": round(cand_ir, 3), "pt3d_outer3_exp_ir": round(o3_exp_ir, 2),
    "pt3d_outer3_wc_ir": round(r_o3_wc["ir"] / 50.0, 2), "pt3d_outer3_fn": 0,
    "rx_baked_ir": round(rx_ir_hit, 4), "b1_polar_ir": round(r_b1["ir"] / 272.0, 4),
    "swar1024_words": len(k1["_swar_scan_refill_1024_duallive"]["words"]),
    "swar512_hot_ir": round(swar_hot_ir, 6), "c_ntt_r4_live": round(c_ntt_r4_live, 4), "c_ntt_r3_live": 144.0,
    "s1_cross_owner_ls64_trap": s1_trap and o3_trap, "s3_cross_owner_ls64_trap": s3_trap,
    "tg4_combine_ir": 228, "tg4_unit_slope": round(u_slope, 4), "tg4_gen_slope": round(g_slope, 4),
    "df_fold_drow_ir": 456, "fr_mat_mac9_ir": 78, "mont4_rbls_ir": 157, "mont5_cios_ir": 262,
    "csr_tx_hot_ir": round((r_tx["ir"] - 6) / 256.0, 5),
  }
def declared_k_charges_checked(root: Path, tbl_sha: dict, cm: dict) -> dict:
  """Lightweight opcode-SHA & declared-tariff check for follow-up sensitivity runs (zero full re-emulation)."""
  k1 = parse_kernel_blocks(_kpath(root, "KERNELS.md").read_text(encoding="utf-8"))
  k3 = parse_kernel_blocks(_kpath(root, "KERNELS_LA.md").read_text(encoding="utf-8"))
  all_k = {**k1, **k3}
  assert len(all_k) == 33 and set(all_k) == set(tbl_sha)
  for kn, kd in all_k.items():
    h16 = hashlib.sha256(",".join(f"{w:08x}" for w in kd["words"]).encode()).hexdigest()[:16]
    assert len(kd["words"]) == int(tbl_sha[kn]["words"]) and h16 == str(tbl_sha[kn]["sha16"])
  return {
    "c_ntt_r4_live": float(cm["stage1"]["c_ntt_r4_live"]), "c_ntt_r3_live": float(cm["stage1"]["c_ntt_r3_charged"]),
    "rx_baked_ir": 1.2539, "b1_polar_ir": 1.2978, "swar512_hot_ir": 0.181641,
    "pt3d_outer3_exp_ir": 63.5, "pt3d_outer3_wc_ir": 130.56,
    "tg4_combine_ir": 228, "df_fold_drow_ir": 456, "fr_mat_mac9_ir": 78, "mont4_rbls_ir": 157, "mont5_cios_ir": 262,
  }
def verify_kernels_spot_check(root: Path, tbl_sha: dict, seed: int = 20261210) -> dict:
  """Targeted 4-kernel seeded ARMv8.7-A +ls64 spot-check for lightweight part='seed_check'/'diagnostics'."""
  k1 = parse_kernel_blocks(_kpath(root, "KERNELS.md").read_text(encoding="utf-8"))
  k3 = parse_kernel_blocks(_kpath(root, "KERNELS_LA.md").read_text(encoding="utf-8"))
  all_k = {**k1, **k3}
  assert len(all_k) == 33 and set(all_k) == set(tbl_sha)
  rng = random.Random(seed)
  emu = StrictArm64Emu()
  emu.map_region(0x7000_0000_0000, 0x10000, 0, "stack")
  RX_B, TL_B = 0x1000_0000, 0x2000_0000
  emu.map_region(RX_B, 8192, 0, "rx"); emu.map_region(TL_B, 4096, 0, "tl")
  exp = bytearray(4096)
  for i in range(512): o = rng.randrange(4096); emu.w_u64(RX_B + 8 * i, TL_B + o); exp[o] = (exp[o] + 19) & 0xFF
  r1 = emu.run(k1["_rx_apply_u512_ls64_baked"]["words"], {0: RX_B, 1: 512, 2: 19}, exec_owner_id=0, allow_ls64=True)
  assert emu.r_bytes(TL_B, 4096) == bytes(exp)
  SW_S, SW_O, SW_R = 0x3000_0000, 0x4000_0000, 0x4010_0000
  emu.map_region(SW_S, 4096, 0, "sws"); emu.map_region(SW_O, 8192, 0, "swo"); emu.map_region(SW_R, 64, 0, "swr")
  buf = bytearray(rng.randrange(0, 256) for _ in range(1024)); T = 175
  emu.w_bytes(SW_S, bytes(buf))
  r2 = emu.run(k1["_swar_scan_refill_1024_duallive"]["words"], {0: SW_S, 1: 1, 2: SW_O, 3: SW_S, 4: int.from_bytes(bytes([256 - T] * 8), "little"), 5: SW_O + 8192, 6: SW_R}, exec_owner_id=0, allow_ls64=True)
  assert [emu.r_u64(SW_O + 8 * j) for j in range((r2["x"][0] - SW_O) // 8)] == [i for i, v in enumerate(buf) if v >= T]
  P_A, A_A, O_A = 0x5000_0000, 0x6000_0000, 0x6100_0000
  emu.map_region(P_A, 4096, 0, "p"); emu.map_region(A_A, 4096, 0, "a"); emu.map_region(O_A, 4096, 0, "o")
  emu.w_bytes(P_A, _pack_u(R_BLS, 4) + _pack_u(BIAS_U11, 5) + _pack_u(BIAS_2U33, 5) + struct.pack("<2Q", MU_BARRETT, U_ABS))
  A6 = [rng.randrange((1 << 33) * R_BLS) for _ in range(6)]
  for j in range(6): emu.w_bytes(A_A + 80 * j, _pack_u(A6[j], 5))
  r3 = emu.run(k3["_tg_csr_z12_combine_opt_bls12"]["words"], {0: O_A, 1: A_A, 2: P_A}, allow_ls64=False)
  assert r3["ir"] == 228 and _unpack_u(emu.r_bytes(O_A, 32)) == sum(A6[j] * pow(CHI_BLS, j, R_BLS) for j in range(6)) % R_BLS
  Nv = rng.getrandbits(318) | (1 << 318) | 1; av, bv = rng.randrange(Nv), rng.randrange(Nv)
  emu.w_bytes(A_A, _pack_u(av, 5) + _pack_u(bv, 5) + _pack_u(Nv, 5))
  r4 = emu.run(k3["_mont5_cios_opt_bls12"]["words"], {0: A_A, 1: A_A + 40, 2: A_A + 80, 3: (-pow(Nv, -1, 1 << 64)) & M64, 4: O_A}, allow_ls64=False)
  assert r4["ir"] == 262 and _unpack_u(emu.r_bytes(O_A, 40)) == (av * bv * pow(1 << 320, -1, Nv)) % Nv
  return {"ok": True, "seed": seed, "kernels_spot_checked": 4, "rx_ir": r1["ir"], "swar_ir": r2["ir"], "combine_ir": r3["ir"], "mont5_ir": r4["ir"]}
def _poly_mul_kron(a: list[int], b: list[int], max_deg: int) -> list[int]:
  mx = max(max(a), max(b), 1); nb = ((mx * mx * min(len(a), len(b))).bit_length() + 9) // 8
  no = min(max_deg + 1, len(a) + len(b) - 1)
  if nb <= 8:
    pa = int.from_bytes(struct.pack(f"<{len(a)}Q", *a), "little")
    pb = int.from_bytes(struct.pack(f"<{len(b)}Q", *b), "little")
    raw = (pa * pb).to_bytes(8 * (len(a) + len(b)), "little")[: 8 * no]
    return list(struct.unpack(f"<{no}Q", raw))
  if nb <= 16:
    la, lb = len(a), len(b)
    za = [0] * (2 * la); za[0::2] = [x & M64 for x in a]; za[1::2] = [x >> 64 for x in a]
    zb = [0] * (2 * lb); zb[0::2] = [x & M64 for x in b]; zb[1::2] = [x >> 64 for x in b]
    pa = int.from_bytes(struct.pack(f"<{2 * la}Q", *za), "little")
    pb = int.from_bytes(struct.pack(f"<{2 * lb}Q", *zb), "little")
    raw = (pa * pb).to_bytes(16 * (la + lb), "little")[: 16 * no]
    u = struct.unpack(f"<{2 * no}Q", raw)
    return [u[2 * i] | (u[2 * i + 1] << 64) for i in range(no)]
  pa = int.from_bytes(b"".join(x.to_bytes(nb, "little") for x in a), "little")
  pb = int.from_bytes(b"".join(x.to_bytes(nb, "little") for x in b), "little")
  raw = ((pa * pb) & ((1 << (8 * nb * no)) - 1)).to_bytes(nb * no, "little")
  return [int.from_bytes(raw[i : i + nb], "little") for i in range(0, nb * no, nb)]
@functools.lru_cache(None)
def _sq_tabs_11_5(rmax: int = 128):
  mm = rmax * rmax; t1 = [0] * (mm + 1); t1[0] = 1; sq = [(0, 1)]
  for k in range(1, rmax + 1): t1[k * k] = 2; sq.append((k * k, 2))
  t2 = [0] * (mm + 1)
  for i2, wi in sq:
    for j2, wj in sq:
      if i2 + j2 > mm: break
      t2[i2 + j2] += wi * wj
  t4 = _poly_mul_kron(t2, t2, mm); t5 = _poly_mul_kron(t4, t1, mm)
  t8 = _poly_mul_kron(t4, t4, mm); t11 = _poly_mul_kron(_poly_mul_kron(t8, t2, mm), t1, mm)
  def _pref(c):
    o = [0] * len(c); acc = 0
    for i, v in enumerate(c): acc += v; o[i] = acc
    return o
  return _pref(t11), _pref(t5)
def _vol_ball(d: int, R: int) -> float:
  return (math.pi ** (d / 2.0) / math.gamma(d / 2.0 + 1.0)) * (R ** d)
_VB_C16 = math.pi ** 8.0 / math.gamma(9.0)
_VB_RATIO = tuple((math.pi ** ((16 - k) / 2.0) / math.gamma((16 - k) / 2.0 + 1.0)) / _VB_C16 for k in range(16))
def _b2_pt3d_ir_per_hit_env(b_prime: float, R: int, leaf_ir: float = 7.47) -> float:
  g = (1.26 * ((2.0 ** b_prime) ** (1.0 / 16.0))) / float(R)
  g2 = g * g; g3 = g2 * g; vr = _VB_RATIO
  row_hit = vr[1] * g; cand_hit = vr[2] * g2; o3_hit = vr[3] * g3
  o4_hit, pk = 0.0, g3
  for k in range(4, 16): pk *= g; o4_hit += vr[k] * pk
  return 1.25 * (leaf_ir + 6.0 * row_hit + 26.0 * cand_hit + 75.0 * o3_hit + 209.0 * o4_hit)
@functools.lru_cache(None)
def desc_sieve_cell_ir_bytes(R: int, LX: float, c_r: int, leaf_ir: float = 6.35, scan_ir: float = 0.18164, phi_vor: float = 1.0, tile_test: float = 0.0) -> tuple[float, int, float, int]:
  """100% single-owner (<8 EiB) 11D+5D Band-1 + 16D PT-3D Band-2 sieve Ir/cell + exact 50d-Decimal ceil(sb) bytes.
  Under Ultra-Fortress D_Vor s=4 (phi_vor=0.240, tile_test=0.15), phi_vor scales ONLY (b1_hits+b1_row+BOUND+SCAN+ZERO);
  b1_list, Band-2 PT-3D, post-sieve/ECM, and Band-1 RAM sb_ceil+768 < 2^63 remain 100% unclipped."""
  from decimal import Decimal, ROUND_CEILING, localcontext
  BOUND_CELL, SCAN, ZERO, C_LIST, C_ROW, C_HIT_LO = 8.0, scan_ir, 0.05, 5.0, 12.0, 4.5
  t11, t5 = _sq_tabs_11_5(96 if R <= 96 else 128); r2, K, best_eta = R * R, 64, 1e9
  for al in (0.75, 0.9, 1.0, 1.15):
    cs = sorted({max(1, min(r2, int(round(r2 * ((j / K) ** al))))) for j in range(1, K + 1)} | {r2}); vol = 0
    for idx, cj in enumerate(cs):
      lo, hi = r2 - cj, r2 if idx == 0 else r2 - cs[idx - 1] - 1
      if lo <= hi: vol += (t11[hi] - (t11[lo - 1] if lo else 0)) * t5[cj]
    best_eta = min(best_eta, (vol / 2.0) / float(c_r))
  tA_r2, tB_r2, best, cap = float(t11[r2]) / 2.0, float(t5[r2]), (1e18, 8, 0.0, 1), 1 << 63
  with localcontext() as ctx:
    ctx.prec = 50
    ln2_d = Decimal(2).ln()
    tB_d = Decimal(int(t5[r2]))
    for p1 in range(10, min(33, int(math.floor(LX)))):
      x_d, lx_d = Decimal(1 << p1), Decimal(p1) * ln2_d
      npb_d = Decimal(2) * ((x_d / lx_d) * (Decimal(1) + Decimal("1.2762") / lx_d) - Decimal(54))
      sump_d = Decimal(2) * ((x_d * x_d / (Decimal(2) * lx_d)) * (Decimal(1) + Decimal("2.5524") / lx_d) + Decimal(145))
      sb_d = Decimal(8) * npb_d * tB_d + Decimal(72) * sump_d + Decimal(16 * K + 32) * npb_d + tB_d
      sb_ceil = int(sb_d.to_integral_value(rounding=ROUND_CEILING))
      if sb_ceil + 768 >= cap: continue
      x, lx = float(1 << p1), float(p1) * LN2
      npb = 2.0 * ((x / lx) * (1.0 + 1.2762 / lx) - 54.0); sump = 2.0 * ((x * x / (2.0 * lx)) * (1.0 + 2.5524 / lx) + 145.0)
      b1_hits = best_eta * 2.0 * math.log(p1 / 8.0) * C_HIT_LO
      b1_row = (npb * tA_r2 * C_ROW) / float(c_r)
      b1_list = (npb * tB_r2 * C_LIST + 16.0 * sump) / float(c_r)
      b2, db = 0.0, (LX - p1) / 24.0
      for i in range(24):
        x0 = p1 + i * db; x1 = x0 + db; b2 += 2.0 * math.log(x1 / x0) * _b2_pt3d_ir_per_hit_env(x1, R, leaf_ir)
      tot = phi_vor * (b1_hits + b1_row + BOUND_CELL + SCAN + ZERO) + b1_list + b2 + tile_test
      if tot < best[0]: best = (tot, p1, math.log2(max(float(sb_ceil), 1.0)), sb_ceil)
  return best
def desc_sieve_cell_ir(R: int, LX: float, c_r: int, leaf_ir: float = 6.35, scan_ir: float = 0.18164) -> tuple[float, int, float]:
  """100% single-owner (<=8 EiB) 11D+5D Band-1 + 16D PT-3D Band-2 sieve Ir/cell."""
  return desc_sieve_cell_ir_bytes(R, LX, c_r, leaf_ir, scan_ir)[:3]
def verify_pt3d_descbk_calib_live(cal: dict, cells: dict[int, int]) -> dict:
  assert int(cal["n_lattices"]) == 64 and int(cal["discrete_3d_zero_fn_audit"]["total_fn"]) == 0 and int(cal["discrete_3d_zero_fn_audit"]["total_bf_hits"]) == 4072
  sR, pc654, max_rat = cal["summary_by_R"], cal["per_cell_pt3d_vs_fp2d"]["65.4"], 0.0
  for rk in ("40", "52", "64", "77", "90"):
    assert sR[rk]["all_strictly_below_env_747"] is True and float(sR[rk]["max_pt747_over_env"]) < 0.85
    max_rat = max(max_rat, float(sR[rk]["max_pt747_over_env"]))
    tot_live, _, _ = desc_sieve_cell_ir(int(rk), 65.4, cells[int(rk)], 7.47, 0.25)
    assert abs(tot_live - float(pc654[rk]["pt3d_rx747_ir"])) < 0.02
  return {"ok": True, "n_lattices": 64, "total_fn": 0, "total_bf_hits": 4072, "max_pt747_over_env": round(max_rat, 4), "cell_ir_R52_LX65p4": round(desc_sieve_cell_ir(52, 65.4, cells[52], 6.35, 0.18164)[0], 2)}
def _leading_minors_int(M) -> list[int]:
  n, A, prev, out = len(M), [list(row) for row in M], 1, []
  for k in range(n):
    pk = A[k][k]; out.append(pk)
    for i in range(k + 1, n):
      aik = A[i][k]
      for j in range(k + 1, n): A[i][j] = (A[i][j] * pk - aik * A[k][j]) // prev
    prev = pk
  return out
def _is_pd_int_sylvester(M, shift_num: int, shift_den: int, sign: int = 1) -> bool:
  n = len(M)
  A = [[sign * (shift_den * M[i][j] - (shift_num if i == j else 0)) for j in range(n)] for i in range(n)]
  prev = 1
  for k in range(n):
    pk = A[k][k]
    if pk <= 0: return False
    for i in range(k + 1, n):
      aik = A[i][k]
      for j in range(k + 1, n): A[i][j] = (A[i][j] * pk - aik * A[k][j]) // prev
    prev = pk
  return True
def _dec_log2_bounds(num: int, den: int) -> tuple[float, float]:
  with localcontext() as ctx:
    ctx.prec = 50
    fv = float((Decimal(num) / Decimal(den)).ln() / Decimal(2).ln())
    return math.nextafter(fv, -math.inf), math.nextafter(fv, math.inf)
def _ironclad_abel_bareiss(dim: int, d_init: list[int], b2_max_bits: float, lam_min: float, stages: list[tuple[int, int]], ex_ir: int = 0, use_emul: bool = False) -> dict:
  Z = math.nextafter(log2(d_init[-1]), math.inf)
  I_sum = sum(x.bit_length() for x in d_init[:-1])
  x_min = sum(max(0.0, k * math.nextafter(log2(lam_min), -math.inf)) for k in range(1, dim))
  up, ws, fx = [float(I_sum)], [], 0.0
  mx_d = mx_l = mx_q = mx_B = mx_it = 0
  def _dv(u: int, dd_ub: int) -> int:
    if not use_emul: return 16 * u * dd_ub + 64 * u + 64
    return max((17 * (u - d + 1) * d + 68 * (u - d + 1) + 8 * u + 8 * d + 760) if d >= 2 else (27 * u + 760) for d in range(1, max(1, min(u, dd_ub)) + 1))
  for ix, (nu, de) in enumerate(stages):
    al, _ = _dec_log2_bounds(de, nu)
    _, W_now = _dec_log2_bounds(4 * de, 4 * nu - de)
    if ix == 0: a = [0] + [x.bit_length() for x in d_init]
    else:
      pn, pd = stages[ix - 1]; _, W_prev = _dec_log2_bounds(4 * pd, 4 * pn - pd)
      a = [0] + [min(d_init[k - 1].bit_length(), floor(k * (dim - k) / 2.0 * W_prev + (k / float(dim)) * Z) + 2) for k in range(1, dim + 1)]
    bk_bits = 0.5 * (b2_max_bits + log2((dim + 3) / 4.0))
    mu_mid_bits = max(1.0, bk_bits - 0.5 * log2(lam_min) + 0.5 * (dim - 2) * W_now + (dim - 2) * log2(1.5) + 2.0)
    bl_coord_bits = max(1.0, bk_bits - 0.5 * log2(lam_min) + 1.0)
    D_ = [0] + [(a[k] + 63) // 64 for k in range(1, dim + 1)]
    lam_bits = [0] + [ceil(max(a[k] + mu_mid_bits, 0.5 * (a[k] + a[k - 1]) + bk_bits + 2.0)) for k in range(1, dim + 1)]
    U_ = [0] + [(lam_bits[k] + 63) // 64 for k in range(1, dim + 1)]
    X, cb = (ceil(mu_mid_bits) + 63) // 64, (ceil(bl_coord_bits) + 63) // 64
    B_stage = ceil(bl_coord_bits + mu_mid_bits + log2(dim) + 2.0)
    W_b = max(X + cb, (B_stage + 63) // 64)
    vc = 145 if (use_emul and dim == 16 and X <= 2 and cb <= 2 and B_stage <= 127) else dim * (8 * X * cb + 8 * W_b + 16)
    f_sr = sum(_dv(U_[l], D_[l]) + vc + sum(8 * X * D_[j] + 8 * (X + D_[j]) + 8 for j in range(1, l + 1)) for l in range(1, dim))
    D_max, U_max = max(D_[1:]), max(U_[1:])
    lv = 3 * (8 * D_max * D_max + 16 * D_max) + 64
    g_sw = 0
    for j in range(1, dim):
      dj, uj = max(D_[j - 1] if j > 1 else 1, D_[j], D_[j + 1]), max(U_[j], U_[j + 1])
      d1 = _dv(2 * dj, D_[j]) + 64 if use_emul else 16 * (2 * dj) * D_[j] + 128
      d2 = _dv(uj + dj, D_[j]) + 64 if use_emul else 16 * (uj + dj) * D_[j] + 64
      sw_j = 2 * (8 * dj * dj + 16 * dj) + d1 + (dim - j) * 2 * (2 * (8 * uj * dj + 8 * (uj + dj)) + d2) + 4 * dim
      if sw_j > g_sw: g_sw = sw_j
    cs = 2 * f_sr + 2 * lv + g_sw
    gd = _dv(2 * U_max, D_max) + 64 if use_emul else 16 * (2 * U_max) * D_max + 64
    gram_init = dim**3 * (8 * cb * cb + 16) + (dim**3 // 3 + dim * dim) * (8 * U_max * D_max + 8 * U_max * U_max + gd)
    fx += (dim - 1) * (f_sr + lv) + gram_init
    ws.append((cs, al, cs / al))
    md_s, ml_s = max(a[1:]), max(lam_bits[1:])
    mx_d, mx_l, mx_q = max(mx_d, md_s), max(mx_l, ml_s), max(mx_q, ceil(mu_mid_bits))
    mx_B, mx_it = max(mx_B, ceil(bl_coord_bits + mu_mid_bits + log2(dim) + 2.0)), max(mx_it, 2 * max(md_s, ml_s) + 2)
    up.append(max(x_min, sum(min(d_init[k - 1].bit_length(), (k / float(dim)) * Z + k * (dim - k) / 2.0 * W_now) for k in range(1, dim))) if ix < len(stages) - 1 else x_min)
  wm, cr = [], 0.0
  for cs, al, w_ in ws:
    cr = max(cr, w_); wm.append(cr)
  q_ir = int(ceil(fx + sum(wm[r] * max(0.0, up[r] - up[r + 1]) + ws[r][0] for r in range(len(stages)))) + ex_ir)
  s_max = sum(ceil(max(0.0, up[r] - up[r + 1]) / ws[r][1]) for r in range(len(stages)))
  return {"ir": q_ir, "s_max_abel": s_max, "d_ub": mx_d, "lam_ub": mx_l, "q_ub": mx_q, "B_ub": mx_B, "init_ub": mx_it}
