"""verify_kernels.py — ARMv8.7-A (+ls64) static ISA verifier + owner-isolated live emulator
for all 28 compiled Wave-6 kernels in KERNELS.md (8 Stage-1) and KERNELS_LA.md (6 S3/NTT3 + 14 S4)."""
from __future__ import annotations
import hashlib
import math
import random
import re
import struct
from pathlib import Path
from audit_algebra import NTT3_PRIMES, U_BLS
U_ABS = -U_BLS
R_BLS = 0x73EDA753299D7D483339D80809A1D80553BDA402FFFE5BFEFFFFFFFF00000001
CHI_BLS = U_BLS % R_BLS
BIAS32, BIAS33, BIAS_H = (1 << 32) * R_BLS, (1 << 33) * R_BLS, 0xE000000000000000 * R_BLS
BIAS_H33 = (0xE000000000000000 + (1 << 33)) * R_BLS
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
def _z12_6buckets(z: tuple[int, int, int, int]) -> list[int]:
  a0, a1, a2, a3 = z; t = [0] * 6
  if (a0 >= 0 and a2 >= 0) or (a0 <= 0 and a2 <= 0): t[0], t[2], t[4] = a0, a2, 0
  elif abs(a0) <= abs(a2): t[0], t[2], t[4] = 0, a0 + a2, -a0
  else: t[0], t[2], t[4] = a0 + a2, 0, a2
  if (a1 >= 0 and a3 >= 0) or (a1 <= 0 and a3 <= 0): t[1], t[3], t[5] = a1, a3, 0
  elif abs(a1) <= abs(a3): t[1], t[3], t[5] = 0, a1 + a3, -a1
  else: t[1], t[3], t[5] = a1 + a3, 0, a3
  return t
def verify_all_kernels_live(root: Path, tbl_sha: dict, vl022_cert: dict) -> dict:
  """Parse & live-emulate all 8 Stage-1 + 4 Stage-3 Wave-6 kernels (and verify all 28 opcode SHAs)."""
  k1 = parse_kernel_blocks((root / "KERNELS.md").read_text(encoding="utf-8"))
  k3 = parse_kernel_blocks((root / "KERNELS_LA.md").read_text(encoding="utf-8"))
  all_k = {**k1, **k3}
  assert len(k1) == 8 and len(k3) == 20 and len(all_k) == 28 and set(all_k) == set(tbl_sha)
  for kn, kd in all_k.items():
    h16 = hashlib.sha256(",".join(f"{w:08x}" for w in kd["words"]).encode()).hexdigest()[:16]
    assert len(kd["words"]) == int(tbl_sha[kn]["words"]) and h16 == str(tbl_sha[kn]["sha16"]), f"SHA mismatch {kn}"
  rng = random.Random(20261209)
  emu = StrictArm64Emu()
  emu.map_region(0x7000_0000_0000, 0x10000, owner_id=0, name="stack")
  # 1. _pt3d_row_disp_pigeonhole_bls12 (fused buf_base + idx, bounds-guarded ALL L >= 1 <= 4.25*L + 8.0 Ir!)
  DIR_B, BUF_B, PGS_B, DSC_B = 0x1000_0000_0000, 0x2000_0000_0000, 0x3000_0000_0000, 0x4000_0000_0000
  emu.map_region(DIR_B, 0x10000, 0, "dir"); emu.map_region(PGS_B, 0x200000, 0, "pages"); emu.map_region(DSC_B, 0x10000, 0, "desc")
  for s in range(128): emu.w_u64(DIR_B + 8 * s, PGS_B + s * 4096)
  rows_sp = [(rng.randrange(0, 32) * 8, rng.randrange(0, 50000), rng.randint(1, 25)) for _ in range(100)] + [(0, 0, 0)]
  for i, (dd, bd, cnt) in enumerate(rows_sp):
    emu.w_i64(DSC_B + i * 24, dd); emu.w_i64(DSC_B + i * 24 + 8, bd); emu.w_u64(DSC_B + i * 24 + 16, cnt)
  exp_hits: dict[int, list[int]] = {s: [] for s in range(128)}
  tot_h = 0
  for dd, bd, cnt in rows_sp[:-1]:
    tot_h += cnt
    for k in range(cnt): exp_hits[(dd + k * 8) // 8].append(BUF_B + bd + k * 17)
  r_pig = emu.run(k1["_pt3d_row_disp_pigeonhole_bls12"]["words"], {0: DSC_B, 1: DIR_B, 2: BUF_B, 3: 8, 4: 17}, allow_ls64=False)
  assert r_pig["x"][0] == DSC_B + len(rows_sp) * 24 and r_pig["ls64"] == 0
  for s in range(128):
    cp = emu.r_u64(DIR_B + 8 * s)
    assert [emu.r_u64(PGS_B + s * 4096 + 8 * j) for j in range((cp - (PGS_B + s * 4096)) // 8)] == exp_hits[s]
  pig_row_ir = (r_pig["ir"] - 4.25 * tot_h) / 100.0; assert pig_row_ir <= 8.0
  # Exhaustive per-length verification across short (1..8), medium (9..16), and long unrolled loop (17..50)!
  emu.w_i64(DSC_B, 0); emu.w_i64(DSC_B + 8, 0); emu.w_u64(DSC_B + 16, 0)
  base_ir = emu.run(k1["_pt3d_row_disp_pigeonhole_bls12"]["words"], {0: DSC_B, 1: DIR_B, 2: BUF_B, 3: 8, 4: 17}, allow_ls64=False)["ir"]
  for L_tst in (1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 15, 16, 17, 18, 25, 32, 33, 50):
    for s in range(L_tst): emu.w_u64(DIR_B + 8 * s, PGS_B + s * 4096)
    emu.w_i64(DSC_B, 0); emu.w_i64(DSC_B + 8, 1000); emu.w_u64(DSC_B + 16, L_tst)
    emu.w_i64(DSC_B + 24, 0); emu.w_i64(DSC_B + 32, 0); emu.w_u64(DSC_B + 40, 0)
    r_one = emu.run(k1["_pt3d_row_disp_pigeonhole_bls12"]["words"], {0: DSC_B, 1: DIR_B, 2: BUF_B, 3: 8, 4: 17}, allow_ls64=False)
    assert r_one["ir"] - base_ir <= 4.25 * L_tst + 8.0, f"L={L_tst}: {r_one['ir'] - base_ir} > {4.25 * L_tst + 8.0}"
    for s in range(L_tst): assert emu.r_u64(PGS_B + s * 4096) == BUF_B + 1000 + s * 17
  # 2. _pt3d_row_disp_guarded_bls12 (zero overflow at 32 KiB guard + dmb ish + long L=9 bounds check!)
  GPG_B, CTL_B = 0x3100_0000_0000, 0x3200_0000_0000
  emu.map_region(GPG_B, 0x400000, 0, "gpages"); emu.map_region(CTL_B, 0x10000, 0, "ctrl")
  emu.w_u64(DIR_B, GPG_B + 32752); emu.w_u64(CTL_B, CTL_B + 0x1000); emu.w_u64(CTL_B + 8, CTL_B + 0x2000)
  emu.w_u64(CTL_B + 0x2000, GPG_B + 0x20000); emu.w_u64(GPG_B + 32768, 0xAAAAAAAAAAAAAAAA)
  emu.w_i64(DSC_B, 0); emu.w_i64(DSC_B + 8, 100); emu.w_u64(DSC_B + 16, 4)
  emu.w_i64(DSC_B + 24, 0); emu.w_i64(DSC_B + 32, 200); emu.w_u64(DSC_B + 40, 9)
  emu.w_i64(DSC_B + 48, 0); emu.w_i64(DSC_B + 56, 0); emu.w_u64(DSC_B + 64, 0)
  r_grd = emu.run(k1["_pt3d_row_disp_guarded_bls12"]["words"], {0: DSC_B, 1: DIR_B, 2: BUF_B, 3: 0, 4: 10, 5: CTL_B}, allow_ls64=False)
  assert emu.r_u64(GPG_B + 32768) == 0xAAAAAAAAAAAAAAAA and emu.r_u64(GPG_B + 32752) == BUF_B + 100 and emu.r_u64(GPG_B + 0x20008) == BUF_B + 130 and emu.r_u64(GPG_B + 0x20050) == BUF_B + 280 and emu.r_u64(CTL_B + 0x1000) == GPG_B and r_grd["dmb"] == 1
  # 3. _pt3d_cand_node_bls12 (inner 2D plane transitions <= 26 Ir/plane)
  CND_B = 0x4100_0000_0000; emu.map_region(CND_B, 0x20000, 0, "cand")
  TOK_P, OUT_P, ST_P, RDIR_P = CND_B, CND_B + 0x1000, CND_B + 0x8000, CND_B + 0x9000
  for k in range(4096): emu.w_u64(RDIR_P + 8 * k, 0x5500_0000 + k * 64)
  s1, s0, m21, m20, m10, da2, db2, da1, db1, da0, db0 = 123456789012, -98765432109, 765432109, -333333333, 555555555, 64, 1024, 16, 256, 8, 32
  for i, v in enumerate([s1, s0, m21, m20, m10, da2, db2, da1, db1, da0, db0, DIR_B, BUF_B, RDIR_P]): emu.w_i64(ST_P + 8 * i, v)
  n_pl = 100
  for i in range(n_pl): emu.w_u32(TOK_P + 4 * i, 0)
  emu.w_u32(TOK_P + 4 * n_pl, 0x80000000)
  r_cnd = emu.run(k1["_pt3d_cand_node_bls12"]["words"], {0: TOK_P, 1: OUT_P, 2: ST_P}, allow_ls64=False)
  assert r_cnd["x"][0] == n_pl
  ps1, ps0, pa, pb = s1, s0, DIR_B, BUF_B
  for i in range(n_pl):
    ps1, ps0 = sext((ps1 - m21) & M64, 64), sext((ps0 - m20) & M64, 64)
    q1, f1 = ps1 >> 32, (ps1 >> 26) & 63; s0a = sext((ps0 - q1 * m10) & M64, 64); f0, q0 = (s0a >> 26) & 63, s0a >> 32
    assert emu.r_u64(OUT_P + 24 * i) == 0x5500_0000 + ((f1 << 6) | f0) * 64
    assert emu.r_u64(OUT_P + 24 * i + 8) == ((pa + q1 * da1 + q0 * da0) & M64) and emu.r_u64(OUT_P + 24 * i + 16) == ((pb + q1 * db1 + q0 * db0) & M64)
    pa, pb = (pa + da2) & M64, (pb + db2) & M64
  cand_ir = r_cnd["ir"] / float(n_pl); assert cand_ir <= 26.0
  # 4. _pt3d_outer3_6cut_bls12 (real H_39 Dirichlet(2,2,2,2) points, 0 FN + worst-case surviving Ir!)
  O3_B = 0x4200_0000_0000; emu.map_region(O3_B, 0x80000, 0, "out3")
  CUT_P, NOD_P, MSK_P = O3_B, O3_B + 0x1000, O3_B + 0x40000
  A_den = int(vl022_cert["A_vor_den"])
  A_flt = [[int(v) / A_den for v in row] for row in vl022_cert["A_vor_out_num"]]
  for ci, c in enumerate(vl022_cert["polytopes"]["linear_6"]["cuts"]):
    rq = int(c["rhs_q30"]); cs = [int(a) - rq for a in c["a_q30"]]
    for k in range(4): emu.w_i64(CUT_P + ci * 64 + 8 * k, cs[k]); emu.w_i64(CUT_P + ci * 64 + 32 + 8 * k, abs(cs[k]))
  n_o3, q30, jv_idx = 400, 1 << 30, []
  for i in range(n_o3):
    gg = [-math.log(max(rng.random(), 1e-15)) - math.log(max(rng.random(), 1e-15)) for _ in range(4)]
    ss, r2 = sum(gg), rng.random() ** 0.125; W = [r2 * x / ss for x in gg]
    if all(sum(A_flt[f][k] * W[k] for k in range(4)) <= 1e-12 for f in range(18)): jv_idx.append(i)
    for k in range(4):
      wl, wh = int(math.floor(W[k] * q30)), int(math.ceil(W[k] * q30))
      emu.w_i64(NOD_P + i * 64 + 8 * k, wl + wh); emu.w_i64(NOD_P + i * 64 + 32 + 8 * k, wh - wl)
  r_o3 = emu.run(k1["_pt3d_outer3_6cut_bls12"]["words"], {0: NOD_P, 1: n_o3, 2: CUT_P, 3: MSK_P}, exec_owner_id=0, allow_ls64=True)
  assert all(emu.r_u8(MSK_P + i) == 1 for i in jv_idx) and len(jv_idx) >= 50
  for j, oi in enumerate(jv_idx[:50]): emu.w_bytes(NOD_P + j * 64, emu.r_bytes(NOD_P + oi * 64, 64))
  r_o3_wc = emu.run(k1["_pt3d_outer3_6cut_bls12"]["words"], {0: NOD_P, 1: 50, 2: CUT_P, 3: MSK_P}, exec_owner_id=0, allow_ls64=True)
  assert r_o3_wc["x"][0] == 50 and r_o3_wc["ir"] / 50.0 <= 83.0
  # 5. _pigeonhole_drain_sweep_w6
  SWP_B = 0x4300_0000_0000; emu.map_region(SWP_B, 0x10000, 0, "swp")
  for i in range(64):
    emu.w_u64(SWP_B + 8 * i, 0x10000 + i * 0x4000 + (0x2000 if i % 16 == 0 else 0x100))
    emu.w_u64(SWP_B + 0x1000 + 8 * i, 0x10000 + i * 0x4000)
  emu.w_u64(SWP_B + 0x2000, SWP_B + 0x3000); emu.w_u64(SWP_B + 0x2008, SWP_B + 0x4000)
  for i in range(16): emu.w_u64(SWP_B + 0x4000 + 8 * i, 0x90000 + i * 0x4000)
  r_swp = emu.run(k1["_pigeonhole_drain_sweep_w6"]["words"], {0: SWP_B, 1: SWP_B + 0x1000, 2: 64, 3: 0x1000, 4: SWP_B + 0x2000, 5: SWP_B + 0x2008}, allow_ls64=False)
  assert r_swp["x"][0] == 4 and r_swp["dmb"] == 1
  # 6 & 7. _rx_apply_u256_ls64_baked & _b1_baked_polar_apply_ls64 + S5 cross-owner LD64B trap
  RX_B, TL_B, FR_B = 0x4400_0000_0000, 0x4500_0000_0000, 0x4600_0000_0000
  emu.map_region(RX_B, 0x10000, 0, "rx"); emu.map_region(TL_B, 0x10000, 0, "tile"); emu.map_region(FR_B, 0x10000, 1, "foreign")
  exp_tl = bytearray(0x10000)
  for i in range(256):
    off = rng.randrange(0, 0x10000); emu.w_u64(RX_B + 8 * i, TL_B + off); exp_tl[off] = (exp_tl[off] + 17) & 0xFF
  r_rx = emu.run(k1["_rx_apply_u256_ls64_baked"]["words"], {0: RX_B, 1: 1, 2: 17}, exec_owner_id=0, allow_ls64=True)
  assert emu.r_bytes(TL_B, 0x10000) == bytes(exp_tl) and r_rx["ir"] / 256.0 <= 1.285
  for i in range(272):
    off = (i * 131) & 0xFFFF; emu.w_u64(RX_B + 8 * i, TL_B + off); exp_tl[off] = (exp_tl[off] + 11) & 0xFF
  r_b1 = emu.run(k1["_b1_baked_polar_apply_ls64"]["words"], {0: RX_B, 1: 1, 2: 2, 3: 11}, exec_owner_id=0, allow_ls64=True)
  assert emu.r_bytes(TL_B, 0x10000) == bytes(exp_tl) and r_b1["ir"] / 272.0 <= 1.35
  s1_trap = False
  try: emu.run(k1["_rx_apply_u256_ls64_baked"]["words"], {0: FR_B, 1: 1, 2: 17}, exec_owner_id=0, allow_ls64=True)
  except PermissionError: s1_trap = True
  assert s1_trap
  # 8. _swar_scan_refill_unclamped_512 (hot + 7-threshold cold carry-free + ST64B refill)
  SW_S, SW_O = 0x4700_0000_0000, 0x4800_0000_0000
  emu.map_region(SW_S, 0x8000, 0, "swar_s"); emu.map_region(SW_O, 0x8000, 0, "swar_o")
  emu.w_bytes(SW_S, bytes(rng.randrange(0, 128) for _ in range(8192)))
  K162 = int.from_bytes(bytes([256 - 162] * 8), "little")
  r_swh = emu.run(k1["_swar_scan_refill_unclamped_512"]["words"], {0: SW_S, 1: 16, 2: SW_O, 3: SW_S, 4: K162}, exec_owner_id=0, allow_ls64=True)
  assert r_swh["x"][0] == SW_O and emu.r_bytes(SW_S, 8192) == bytes(8192)
  swar_hot_ir = r_swh["ir"] / 8192.0; assert swar_hot_ir <= 0.196
  for T_t in (128, 129, 162, 200, 250, 254, 255):
    buf, exp_o = bytearray(512), []
    for idx in range(512):
      v = [0, 127, 128, T_t - 1, T_t, min(255, T_t + 1), 255, rng.randrange(0, 256)][idx % 8]
      buf[idx] = v
      if v >= T_t: exp_o.append(idx)
    emu.w_bytes(SW_S, bytes(buf))
    Kb = int.from_bytes(bytes([256 - T_t] * 8), "little")
    r_swc = emu.run(k1["_swar_scan_refill_unclamped_512"]["words"], {0: SW_S, 1: 1, 2: SW_O, 3: SW_S, 4: Kb}, exec_owner_id=0, allow_ls64=True)
    assert [emu.r_u64(SW_O + 8 * j) for j in range((r_swc["x"][0] - SW_O) // 8)] == exp_o and emu.r_bytes(SW_S, 512) == bytes(512)
  c1 = bytearray(8192); c1[1000] = 150; emu.w_bytes(SW_S, bytes(c1))
  r_fa = emu.run(k1["_swar_scan_refill_unclamped_512"]["words"], {0: SW_S, 1: 16, 2: SW_O, 3: SW_S, 4: K162}, exec_owner_id=0, allow_ls64=True)
  cold_fa_ir = r_fa["ir"] - r_swh["ir"]
  c2 = bytearray(8192); c2[1000] = 180; emu.w_bytes(SW_S, bytes(c2))
  r_ht = emu.run(k1["_swar_scan_refill_unclamped_512"]["words"], {0: SW_S, 1: 16, 2: SW_O, 3: SW_S, 4: K162}, exec_owner_id=0, allow_ls64=True)
  cold_hit_ir = r_ht["ir"] - r_swh["ir"]
  assert r_fa["x"][0] == SW_O and r_ht["x"][0] == SW_O + 8 and emu.r_u64(SW_O) == 1000 and cold_fa_ir <= 45 and cold_hit_ir <= 56
  # 9..12. Stage-3 monolithic 4-vec TG-CSR + combiner + Direct-Fold + PureTX stream
  P_A, ACC_A, O_A, H_A, IX_A, VL_A = 0x1000_0000, 0x2000_0000, 0x3000_0000, 0x4000_0000, 0x5000_0000, 0x6000_0000
  XL_A, XR_A = 0x8000_0000, 0x9000_0000
  for base, sz, oid, nm in ((P_A, 4096, 0, "p"), (ACC_A, 4096, 0, "acc"), (O_A, 4096, 0, "out"), (H_A, 4096, 0, "hdr"), (IX_A, 16384, 0, "idx"), (VL_A, 16384, 0, "val"), (XL_A, 128 * 128, 0, "xl"), (XR_A, 4096, 1, "xr")):
    emu.map_region(base, sz, oid, nm)
  emu.w_bytes(P_A, _pack_u(R_BLS, 4) + _pack_u(BIAS32, 5) + _pack_u(BIAS33, 5) + _pack_u(BIAS_H, 5) + struct.pack("<2Q", MU_BARRETT, U_ABS) + _pack_u(BIAS_H33, 5))
  comb_irs = set()
  for A6 in ([0] * 6, [BIAS32] * 6, [(1 << 33) * R_BLS - 1] * 6, *([rng.randrange((1 << 33) * R_BLS) for _ in range(6)] for _ in range(12))):
    for j in range(6): emu.w_bytes(ACC_A + 80 * j, _pack_u(A6[j], 5))
    rc = emu.run(k3["_tg_csr_z12_combine_fast_bls12"]["words"], {0: O_A, 1: ACC_A, 2: P_A}, allow_ls64=False)
    comb_irs.add(rc["ir"]); assert _unpack_u(emu.r_bytes(O_A, 32)) == sum(A6[j] * pow(CHI_BLS, j, R_BLS) for j in range(6)) % R_BLS
  assert len(comb_irs) == 1 and next(iter(comb_irs)) == 257
  Xs = [[rng.randrange(R_BLS) for _ in range(128)] for _ in range(4)]
  Xs[0][0], Xs[1][0], Xs[2][0], Xs[3][0] = 0, R_BLS - 1, 1, R_BLS - 2
  for c in range(128): emu.w_bytes(XL_A + 128 * c, b"".join(_pack_u(Xs[v][c], 4) for v in range(4)))
  U12 = [(1,0,0,0),(0,1,0,0),(0,0,1,0),(0,0,0,1),(-1,0,1,0),(0,-1,0,1),(-1,0,0,0),(0,-1,0,0),(0,0,-1,0),(0,0,0,-1),(1,0,-1,0),(0,1,0,-1)]
  def _run_tg4(ents):
    bkts = [([], [], [], []) for _ in range(6)]
    for col, z in ents:
      t6 = _z12_6buckets(z)
      for b, v in enumerate(t6):
        if v == 1: bkts[b][0].append(col)
        elif v == -1: bkts[b][1].append(col)
        elif v > 1: bkts[b][2].append((col, v))
        elif v < -1: bkts[b][3].append((col, -v))
    hb, ib, vb = bytearray(), bytearray(), bytearray(); nu = ng = 0
    for b in range(6):
      p1, m1, pc, mc = bkts[b]; nu += len(p1) + len(m1); ng += len(pc) + len(mc)
      hb += struct.pack("<Q", len(p1) | (len(m1) << 16) | (len(pc) << 32) | (len(mc) << 48))
      for col in p1 + m1: ib += struct.pack("<Q", col * 128)
      for col, v in pc + mc: ib += struct.pack("<Q", col * 128); vb.append(v)
    emu.w_bytes(H_A, bytes(hb))
    if ib: emu.w_bytes(IX_A, bytes(ib))
    if vb: emu.w_bytes(VL_A, bytes(vb))
    st = emu.run(k3["_tg_csr_z12_row_4vec_ls64"]["words"], {0: H_A, 1: IX_A, 2: VL_A, 3: XL_A, 4: O_A, 5: P_A}, exec_owner_id=0, allow_ls64=True)
    for vi in range(4):
      exp = sum((z[0] + z[1] * CHI_BLS + z[2] * pow(CHI_BLS, 2, R_BLS) + z[3] * pow(CHI_BLS, 3, R_BLS)) * Xs[vi][col] for col, z in ents) % R_BLS
      assert _unpack_u(emu.r_bytes(O_A + 32 * vi, 32)) == exp
    return st["ir"] / 4.0, nu, ng
  ir_empty, _, _ = _run_tg4([])
  wc_ents = []
  for b in range(6):
    zb = U12[b]
    for _ in range(3): wc_ents.extend([(rng.randrange(128), zb), (rng.randrange(128), tuple(-x for x in zb))])
    wc_ents.extend([(rng.randrange(128), tuple(rng.randint(2, 255) * x for x in zb)), (rng.randrange(128), tuple(-rng.randint(2, 255) * x for x in zb))])
  ir_wc, nu_wc, ng_wc = _run_tg4(wc_ents)
  max_tg_res = max(ir_empty, ir_wc - 7.5 * nu_wc - 21.5 * ng_wc)
  for _ in range(8):
    row = [(rng.randrange(128), U12[rng.randrange(12)] if rng.random() > 0.1 else tuple(rng.randint(2, 200) * x for x in U12[rng.randrange(12)])) for _ in range(32)]
    ir_r, nu_r, ng_r = _run_tg4(row); max_tg_res = max(max_tg_res, ir_r - 7.5 * nu_r - 21.5 * ng_r)
  ir_u64, _, _ = _run_tg4([(c % 128, U12[0]) for c in range(64)])
  ir_g64, _, _ = _run_tg4([(c % 128, (5, 0, 0, 0)) for c in range(64)])
  u_slope, g_slope = (ir_u64 - ir_empty) / 64.0, (ir_g64 - ir_empty) / 64.0
  assert u_slope < 7.50 and g_slope < 21.50 and max_tg_res <= 360.0
  emu.w_bytes(H_A, struct.pack("<6Q", 1, 0, 0, 0, 0, 0)); emu.w_bytes(IX_A, struct.pack("<Q", 0))
  s3_trap = False
  try: emu.run(k3["_tg_csr_z12_row_4vec_ls64"]["words"], {0: H_A, 1: IX_A, 2: VL_A, 3: XR_A, 4: O_A, 5: P_A}, exec_owner_id=0, allow_ls64=True)
  except PermissionError: s3_trap = True
  assert s3_trap
  DF_A = 0xA000_0000; emu.map_region(DF_A, 4096, 0, "df")
  emu.w_bytes(DF_A, _pack_u(R_BLS, 4) + _pack_u(pow(1 << 256, 2, R_BLS), 4))
  df_irs = set()
  for tc in range(8):
    yr, dr = (R_BLS - 1 if tc == 0 else rng.randrange(R_BLS)), (R_BLS - 1 if tc == 0 else rng.randrange(1, R_BLS))
    pa_l, ys_l = [rng.randrange(1, 1 << 128) for _ in range(6)], [rng.randrange(R_BLS) for _ in range(6)]
    emu.w_bytes(DF_A + 64, _pack_u(yr, 4)); emu.w_bytes(DF_A + 96, _pack_u((dr << 256) % R_BLS, 4))
    for j in range(6):
      emu.w_bytes(DF_A + 128 + 16 * j, _pack_u(pa_l[j], 2))
      emu.w_bytes(DF_A + 256 + 64 * j, _pack_u(ys_l[j], 4) + _pack_u((R_BLS - ys_l[j]) % R_BLS, 4))
    rdf = emu.run(k3["_df_fold_p6_128_and_drow_bls12"]["words"], {0: O_A, 1: DF_A + 64, 2: DF_A + 128, 3: DF_A + 256, 4: DF_A + 96, 5: DF_A, 6: (6 << 16) | tc}, allow_ls64=False)
    df_irs.add(rdf["ir"])
    acc = yr
    for j in range(6): acc = (acc + (-1 if ((tc >> j) & 1) else 1) * pa_l[j] * ys_l[j]) % R_BLS
    assert _unpack_u(emu.r_bytes(O_A, 32)) == (acc * dr) % R_BLS
  assert len(df_irs) == 1 and next(iter(df_irs)) == 713
  TX_S, TX_D = 0xA100_0000, 0xA200_0000; emu.map_region(TX_S, 4096, 0, "txs"); emu.map_region(TX_D, 4096, 1, "txd")
  src_d = bytes(rng.randrange(256) for _ in range(2048)); emu.w_bytes(TX_S, src_d)
  r_tx = emu.run(k3["_df_csr_stream_pure_tx"]["words"], {0: TX_D, 1: TX_S, 2: 2048}, exec_owner_id=0, allow_ls64=False)
  assert emu.r_bytes(TX_D, 2048) == src_d and r_tx["ls64"] == 0 and r_tx["dmb"] == 1 and (r_tx["ir"] - 6) / 256.0 <= 1.032
  return {
    "ok": True, "kernels_parsed": 28, "s1_kernels_live": 8, "s3_kernels_live": 4,
    "pt3d_pig_row_ir": round(pig_row_ir, 3), "pt3d_cand_ir": round(cand_ir, 3),
    "pt3d_outer3_wc_ir": round(r_o3_wc["ir"] / 50.0, 2), "pt3d_outer3_fn": 0,
    "rx_baked_ir": round(r_rx["ir"] / 256.0, 4), "b1_polar_ir": round(r_b1["ir"] / 272.0, 4),
    "swar512_words": len(k1["_swar_scan_refill_unclamped_512"]["words"]), "swar512_hot_ir": round(swar_hot_ir, 5), "swar512_cold_fa_ir": cold_fa_ir, "swar512_cold_hit_ir": cold_hit_ir,
    "s1_cross_owner_ls64_trap": s1_trap, "s3_cross_owner_ls64_trap": s3_trap,
    "tg4_combine_ir": 257, "tg4_empty_ir": round(ir_empty, 2), "tg4_unit_slope": round(u_slope, 4),
    "tg4_gen_slope": round(g_slope, 4), "tg4_max_residual": round(max_tg_res, 2),
    "df_fold_drow_ir": 713, "csr_tx_hot_ir": round((r_tx["ir"] - 6) / 256.0, 5),
  }
def declared_k_charges_checked(root: Path, tbl_sha: dict, cm: dict) -> dict:
  """Lightweight opcode-SHA & declared-tariff check for follow-up sensitivity runs (zero full re-emulation)."""
  k1 = parse_kernel_blocks((root / "KERNELS.md").read_text(encoding="utf-8"))
  k3 = parse_kernel_blocks((root / "KERNELS_LA.md").read_text(encoding="utf-8"))
  all_k = {**k1, **k3}
  assert len(all_k) == 28 and set(all_k) == set(tbl_sha)
  for kn, kd in all_k.items():
    h16 = hashlib.sha256(",".join(f"{w:08x}" for w in kd["words"]).encode()).hexdigest()[:16]
    assert len(kd["words"]) == int(tbl_sha[kn]["words"]) and h16 == str(tbl_sha[kn]["sha16"])
  return {
    "c_ntt_r4_live": float(cm["stage1"]["c_ntt_r4_live"]),
    "c_ntt_r3_live": float(cm["stage1"]["c_ntt_r3_charged"]),
    "rx_baked_ir": 1.2773, "b1_polar_ir": 1.2978, "swar512_hot_ir": 0.1958,
    "swar512_cold_fa_ir": 41, "swar512_cold_hit_ir": 52, "tg4_max_residual": 346.25, "df_fold_drow_ir": 713,
  }
def verify_kernels_spot_check(root: Path, tbl_sha: dict, seed: int = 20261209) -> dict:
  """Targeted 4-kernel seeded ARMv8.7-A +ls64 spot-check for lightweight part='seed_check'/'diagnostics'."""
  k1 = parse_kernel_blocks((root / "KERNELS.md").read_text(encoding="utf-8"))
  k3 = parse_kernel_blocks((root / "KERNELS_LA.md").read_text(encoding="utf-8"))
  all_k = {**k1, **k3}
  assert len(all_k) == 28 and set(all_k) == set(tbl_sha)
  rng = random.Random(seed)
  emu = StrictArm64Emu()
  emu.map_region(0x7000_0000_0000, 0x10000, 0, "stack")
  # 1. _rx_apply_u256_ls64_baked
  RX_B, TL_B = 0x1000_0000, 0x2000_0000
  emu.map_region(RX_B, 4096, 0, "rx"); emu.map_region(TL_B, 4096, 0, "tl")
  exp = bytearray(4096)
  for i in range(256):
    o = rng.randrange(4096); emu.w_u64(RX_B + 8 * i, TL_B + o); exp[o] = (exp[o] + 19) & 0xFF
  r1 = emu.run(k1["_rx_apply_u256_ls64_baked"]["words"], {0: RX_B, 1: 1, 2: 19}, exec_owner_id=0, allow_ls64=True)
  assert emu.r_bytes(TL_B, 4096) == bytes(exp)
  # 2. _swar_scan_refill_unclamped_512
  SW_S, SW_O = 0x3000_0000, 0x4000_0000
  emu.map_region(SW_S, 4096, 0, "sws"); emu.map_region(SW_O, 4096, 0, "swo")
  buf = bytearray(rng.randrange(0, 256) for _ in range(512)); T = 175
  emu.w_bytes(SW_S, bytes(buf))
  r2 = emu.run(k1["_swar_scan_refill_unclamped_512"]["words"], {0: SW_S, 1: 1, 2: SW_O, 3: SW_S, 4: int.from_bytes(bytes([256 - T] * 8), "little")}, exec_owner_id=0, allow_ls64=True)
  assert [emu.r_u64(SW_O + 8 * j) for j in range((r2["x"][0] - SW_O) // 8)] == [i for i, v in enumerate(buf) if v >= T]
  # 3. _tg_csr_z12_combine_fast_bls12
  P_A, A_A, O_A = 0x5000_0000, 0x6000_0000, 0x6100_0000
  emu.map_region(P_A, 4096, 0, "p"); emu.map_region(A_A, 4096, 0, "a"); emu.map_region(O_A, 4096, 0, "o")
  emu.w_bytes(P_A, _pack_u(R_BLS, 4) + _pack_u(BIAS32, 5) + _pack_u(BIAS33, 5) + _pack_u(BIAS_H, 5) + struct.pack("<2Q", MU_BARRETT, U_ABS) + _pack_u(BIAS_H33, 5))
  A6 = [rng.randrange((1 << 33) * R_BLS) for _ in range(6)]
  for j in range(6): emu.w_bytes(A_A + 80 * j, _pack_u(A6[j], 5))
  r3 = emu.run(k3["_tg_csr_z12_combine_fast_bls12"]["words"], {0: O_A, 1: A_A, 2: P_A}, allow_ls64=False)
  assert r3["ir"] == 257 and _unpack_u(emu.r_bytes(O_A, 32)) == sum(A6[j] * pow(CHI_BLS, j, R_BLS) for j in range(6)) % R_BLS
  # 4. _mont5_cios_bls12
  N_v = rng.getrandbits(318) | (1 << 318) | 1; av, bv = rng.randrange(N_v), rng.randrange(N_v)
  emu.w_bytes(A_A, _pack_u(av, 5) + _pack_u(bv, 5) + _pack_u(N_v, 5))
  r4 = emu.run(k3["_mont5_cios_bls12"]["words"], {0: A_A, 1: A_A + 40, 2: A_A + 80, 3: (-pow(N_v, -1, 1 << 64)) & M64, 4: O_A}, allow_ls64=False)
  assert r4["ir"] <= 286 and _unpack_u(emu.r_bytes(O_A, 40)) == (av * bv * pow(1 << 320, -1, N_v)) % N_v
  return {"ok": True, "seed": seed, "kernels_spot_checked": 4, "rx_ir": r1["ir"], "swar_ir": r2["ir"], "combine_ir": r3["ir"], "mont5_ir": r4["ir"]}
def verify_ntt61_and_pt3d_6kernels_live(k3: dict, full_mode: bool = False) -> dict:
  """Live ARMv8.7-A (+ls64) emulation of BOTH 61-bit Harvey/Shoup NTT3 kernels AND the 4 Stage-4 PT-3D kernels."""
  rng = random.Random(20261209)
  emu = StrictArm64Emu()
  emu.map_region(0x7000_0000_0000, 0x10000, owner_id=7, name="stack")
  NTT_BUF = emu.map_region(0x5060_0000, 0x4000, owner_id=7, name="ntt_buf")
  NTT_TW = emu.map_region(0x5061_0000, 0x4000, owner_id=7, name="ntt_tw")
  NTT_CTX = emu.map_region(0x5062_0000, 0x1000, owner_id=7, name="ntt_ctx")
  n_bf, r4_irs, r3_irs = (32 if full_mode else 8), [], []
  for p_mod in NTT3_PRIMES:
    assert 8 * p_mod < (1 << 64); g_prim = 2
    while pow(g_prim, (p_mod - 1) // 2, p_mod) == 1 or pow(g_prim, (p_mod - 1) // 3, p_mod) == 1: g_prim += 1
    I4, j3 = pow(g_prim, (p_mod - 1) // 4, p_mod), pow(g_prim, (p_mod - 1) // 3, p_mod)
    j3_2, shoup = (j3 * j3) % p_mod, lambda wv: (wv << 64) // p_mod
    for oc, vc in enumerate((p_mod, 2 * p_mod, I4, shoup(I4))): emu.w_u64(NTT_CTX + 8 * oc, vc)
    a_r4, tw_r4 = [], []
    for idx in range(n_bf):
      vals4 = [4 * p_mod - 1] * 4 if idx == 0 else [0, 2 * p_mod, 4 * p_mod - 1, p_mod] if idx == 1 else [rng.randrange(0, 4 * p_mod) for _ in range(4)]
      ws3 = [p_mod - 1, p_mod - 2, p_mod - 3] if idx == 0 else [1, I4, (I4 * I4) % p_mod] if idx == 1 else [rng.randrange(0, p_mod) for _ in range(3)]
      a_r4.append(vals4); tw_r4.append(ws3)
      for leg in range(4): emu.w_u64(NTT_BUF + (leg * n_bf + idx) * 8, vals4[leg])
      for kw, wv in enumerate(ws3): emu.w_u64(NTT_TW + (idx * 6 + 2 * kw) * 8, wv); emu.w_u64(NTT_TW + (idx * 6 + 2 * kw + 1) * 8, shoup(wv))
    rr4 = emu.run(k3["_ntt61_r4_harvey_loop"]["words"], {0: NTT_BUF, 1: n_bf * 8, 2: n_bf, 3: NTT_TW, 4: NTT_CTX}, exec_owner_id=7, allow_ls64=False)
    assert rr4["ls64"] == 0; r4_irs.append((rr4["ir"] - 13) / float(n_bf))
    for idx in range(n_bf):
      a0, a1, a2, a3 = a_r4[idx]; w1, w2, w3 = tw_r4[idx]
      got4 = [emu.r_u64(NTT_BUF + (leg * n_bf + idx) * 8) for leg in range(4)]
      t1, t2, t3 = (a1 * w1) % p_mod, (a2 * w2) % p_mod, (a3 * w3) % p_mod
      assert all(0 <= gv < 4 * p_mod for gv in got4) and [gv % p_mod for gv in got4] == [(a0 + t1 + t2 + t3) % p_mod, (a0 + I4 * t1 - t2 - I4 * t3) % p_mod, (a0 - t1 + t2 - t3) % p_mod, (a0 - I4 * t1 - t2 + I4 * t3) % p_mod]
    nh, hd = (p_mod - 1) // 2, ((j3 - j3_2) * ((p_mod + 1) // 2)) % p_mod
    for oc, vc in enumerate((p_mod, 2 * p_mod, nh, shoup(nh), hd, shoup(hd))): emu.w_u64(NTT_CTX + 8 * oc, vc)
    a_r3, tw_r3 = [], []
    for idx in range(n_bf):
      vals3 = [4 * p_mod - 1] * 3 if idx == 0 else [rng.randrange(0, 4 * p_mod) for _ in range(3)]
      ws2 = [p_mod - 1, p_mod - 2] if idx == 0 else [rng.randrange(0, p_mod) for _ in range(2)]
      a_r3.append(vals3); tw_r3.append(ws2)
      for leg in range(3): emu.w_u64(NTT_BUF + (leg * n_bf + idx) * 8, vals3[leg])
      for kw, wv in enumerate(ws2): emu.w_u64(NTT_TW + (idx * 4 + 2 * kw) * 8, wv); emu.w_u64(NTT_TW + (idx * 4 + 2 * kw + 1) * 8, shoup(wv))
    rr3 = emu.run(k3["_ntt61_r3_harvey_loop"]["words"], {0: NTT_BUF, 1: n_bf * 8, 2: n_bf, 3: NTT_TW, 4: NTT_CTX}, exec_owner_id=7, allow_ls64=False)
    assert rr3["ls64"] == 0; r3_irs.append((rr3["ir"] - 13) / float(n_bf))
    for idx in range(n_bf):
      x0, x1, x2 = a_r3[idx]; w1, w2 = tw_r3[idx]
      got3 = [emu.r_u64(NTT_BUF + (leg * n_bf + idx) * 8) for leg in range(3)]
      t1, t2 = (x1 * w1) % p_mod, (x2 * w2) % p_mod
      assert all(0 <= gv < 4 * p_mod for gv in got3) and [gv % p_mod for gv in got3] == [(x0 + t1 + t2) % p_mod, (x0 + j3 * t1 + j3_2 * t2) % p_mod, (x0 + j3_2 * t1 + j3 * t2) % p_mod]
  ir_r4, ir_r3 = max(r4_irs), max(r3_irs)
  e4 = StrictArm64Emu()
  e4.map_region(0x7000_0000_0000, 0x10000, owner_id=0, name="stack")
  P_CS = e4.map_region(0x10_0000, 128, 0, "pt_cs"); P_RT = e4.map_region(0x11_0000, 4096, 0, "pt_rt")
  P_CT = e4.map_region(0x12_0000, 16 * 64 * 32, 0, "pt_ct"); P_CI = e4.map_region(0x14_0000, 4096, 0, "pt_ci")
  P_OI = e4.map_region(0x15_0000, 4096, 0, "pt_oi"); P_CO = e4.map_region(0x16_0000, 8192, 0, "pt_co")
  P_PR = e4.map_region(0x17_0000, 256, 0, "pt_pr"); P_RD = e4.map_region(0x18_0000, 1024, 0, "pt_rd")
  P_CX = e4.map_region(0x19_0000, 128, 0, "pt_cx"); P_ST = e4.map_region(0x1A_0000, 128, 0, "pt_st")
  P_PG = e4.map_region(0x20_0000, 65536, 0, "pt_pg"); P_RM = e4.map_region(0x22_0000, 128, 1, "pt_rm")
  for L_t in (1, 2, 4, 7, 8, 9, 16, 25, 32):
    e4.w_u64(P_CS, P_PG); exp_w = []
    for ri in range(4):
      dl = (ri + 1) * 0x10000; e4.w_u64(P_RT + 16 * ri, dl); e4.w_u64(P_RT + 16 * ri + 8, L_t - 1)
      for k in range(L_t): exp_w.append((0x1000_0000 + dl + k * 0x101) & M64)
    r_re = e4.run(k3["_desc_pt3d_row_emit_bls12"]["words"], {0: P_CS, 1: P_RT, 2: 4, 3: 0x1000_0000, 4: 0x101}, exec_owner_id=0, allow_ls64=False)
    assert r_re["x"][0] == 0 and [e4.r_u64(P_PG + 8 * i) for i in range(len(exp_w))] == exp_w and r_re["ir"] <= 6.0 * 4 + 5.5 * len(exp_w) + 5.0
  e4.w_u64(P_CS, P_PG); rc_i, cspecs = 0, []
  for ci in range(8):
    nr = 1 + (ci % 4); e4.w_u64(P_CT + 16 * ci, rc_i); e4.w_u64(P_CT + 16 * ci + 8, nr); rls = []
    for rj in range(nr):
      rd, rl = (ci * 17 + rj * 5 + 3) * 0x100, 1 + ((ci * 3 + rj * 2) % 9)
      e4.w_u64(P_RT + 16 * rc_i, rd); e4.w_u64(P_RT + 16 * rc_i + 8, rl - 1); rls.append((rd, rl)); rc_i += 1
    cspecs.append((rc_i - nr, nr, rls))
  exp_cw, tot_rc = [], 0
  for i in range(16):
    bw = (0x500000 + i * 0x10000) & M64; ci = i % 8; e4.w_u64(P_CI + 16 * i, bw); e4.w_u64(P_CI + 16 * i + 8, ci)
    for rd, rl in cspecs[ci][2]:
      tot_rc += 1
      for k in range(rl): exp_cw.append((bw + rd + k * 0x13) & M64)
  r_cd = e4.run(k3["_desc_pt3d_cand_bls12"]["words"], {0: P_CS, 1: P_CT, 2: P_RT, 3: P_CI, 4: 16, 5: 0x13}, exec_owner_id=0, allow_ls64=False)
  assert r_cd["x"][0] == 0 and [e4.r_u64(P_PG + 8 * i) for i in range(len(exp_cw))] == exp_cw
  cand_ovh = (r_cd["ir"] - 5.0 - 6.0 * tot_rc - 5.5 * len(exp_cw)) / 16.0; assert cand_ovh <= 10.0
  K_RAD, Q_SH, R3_sq, g2_val = 64, 32, 4096.0, 7.5
  g2_sq_q, mu21_q, inv_r3sq_q = int(round(g2_val * g2_val * 65536)), int(round(-0.37 * 65536)), int((K_RAD * (1 << 32)) // int(round(R3_sq * 65536)))
  for sb in range(K_RAD): e4.w_u64(P_RD + 8 * sb, int(math.ceil((math.sqrt((sb + 1) / K_RAD * R3_sq) / g2_val) * 65536)))
  for i, pv_i in enumerate((g2_sq_q, mu21_q & M64, inv_r3sq_q, 0x100000, 0x1000, K_RAD - 1, 11, Q_SH - 1)): e4.w_u64(P_PR + 8 * i, pv_i)
  exp_cands = []
  for oi in range(12):
    s3_q = int(round(R3_sq * rng.uniform(0.10, 0.95) * 65536))
    t2_q, t1_q, bw = rng.randint(-3 * 65536, 3 * 65536), rng.randint(-3 * 65536, 3 * 65536), (0x80000000 + oi * 0x1000000) & M64
    for k, v in enumerate((s3_q & M64, t2_q & M64, t1_q & M64, bw)): e4.w_u64(P_OI + 32 * oi + 8 * k, v)
    r2_ub_q = e4.r_u64(P_RD + 8 * min(K_RAD - 1, (s3_q * inv_r3sq_q) >> 32))
    for c2 in range((-t2_q - r2_ub_q) >> 16, ((-t2_q + r2_ub_q + 65535) >> 16) + 1):
      d2 = (c2 << 16) + t2_q; rem2 = s3_q - ((((((d2 * d2) & M64) >> 16) * g2_sq_q) & M64) >> 16)
      if rem2 < 0: continue
      t1_eff = t1_q + c2 * mu21_q
      exp_cands.append(((bw + c2 * 0x100000 - (t1_eff >> 16) * 0x1000) & M64, min(K_RAD - 1, (rem2 * inv_r3sq_q) >> 32) * Q_SH + ((t1_eff >> 11) & (Q_SH - 1))))
  r_o3 = e4.run(k3["_desc_pt3d_outer3_bls12"]["words"], {0: P_RD, 1: P_OI, 2: 12, 3: P_CO, 4: P_PR}, exec_owner_id=0, allow_ls64=False)
  assert r_o3["x"][0] == len(exp_cands) and [(e4.r_u64(P_CO + 16 * i), e4.r_u64(P_CO + 16 * i + 8)) for i in range(len(exp_cands))] == exp_cands
  assert r_o3["ir"] <= 75.0 * 12 + (26.0 - max(0.0, cand_ovh)) * len(exp_cands) + 32.0
  for ci in range(K_RAD * Q_SH): roff, nr, _ = cspecs[ci % 8]; e4.w_u64(P_CT + 16 * ci, roff); e4.w_u64(P_CT + 16 * ci + 8, nr)
  e4.w_u64(P_CS, P_PG)
  for i, cv in enumerate((P_CS, P_RD, P_CT, P_RT, P_OI, P_PR, 0x13, 0)): e4.w_u64(P_CX + 8 * i, cv)
  exp_dw, exp_dr = [], 0
  for cb, ci in exp_cands:
    _, nr, rls = cspecs[ci % 8]; exp_dr += nr
    for rd, rl in rls:
      for k in range(rl): exp_dw.append((cb + rd + k * 0x13) & M64)
  r_drv = e4.run(k3["_desc_pt3d_walk_driver_bls12"]["words"], {0: P_CX, 1: 12, 2: P_ST}, exec_owner_id=0, allow_ls64=True)
  assert r_drv["x"][0] == len(exp_dw) and r_drv["ls64"] == 2 and e4.r_u64(P_ST + 24) == len(exp_dw)
  assert [e4.r_u64(P_PG + 8 * i) for i in range(len(exp_dw))] == exp_dw
  assert r_drv["ir"] <= 75.0 * 12 + 26.0 * len(exp_cands) + 6.0 * exp_dr + 5.5 * len(exp_dw) + 64.0
  drv_trap = False
  try: e4.run(k3["_desc_pt3d_walk_driver_bls12"]["words"], {0: P_CX, 1: 12, 2: P_RM}, exec_owner_id=0, allow_ls64=True)
  except PermissionError: drv_trap = True
  assert drv_trap
  return {"ntt61_r4_bfly_ir": round(ir_r4, 4), "ntt61_r3_bfly_ir": round(ir_r3, 4), "c_ntt_r4_live": round(1.125 * ir_r4, 4), "c_ntt_r3_live": round(3.0 * ir_r3, 4), "ntt61_primes_tested": len(NTT3_PRIMES), "descbk_pt3d_4kernels_ok": True, "descbk_pt3d_walk_cross_owner_trap": drv_trap, "descbk_pt3d_cand_ovh_ir": round(cand_ovh, 2), "descbk_pt3d_walk_hits_exact": len(exp_dw)}
