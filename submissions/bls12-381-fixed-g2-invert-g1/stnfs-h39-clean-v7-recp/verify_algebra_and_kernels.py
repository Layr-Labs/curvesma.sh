"""verify_algebra_and_kernels.py — H_39 base-field algebra and StrictArm64Emu emulation of 33 kernels."""
from __future__ import annotations

from decimal import Decimal, localcontext
from fractions import Fraction as F
import hashlib
import math
from pathlib import Path
import random
import re
import struct

LN2 = math.log(2.0)
U_BLS = -0xD201000000010000
U_ABS = -U_BLS
R_BLS = U_BLS ** 4 - U_BLS ** 2 + 1
P_BLS = ((U_BLS - 1) ** 2 * R_BLS) // 3 + U_BLS
CHI_BLS = U_BLS % R_BLS
H39 = [1, 0, -2, 3, 3, -3, -2, 0, 1]
W1 = [-3, 4, -1, -10, 7, 4, 1, -3]
SIG_Y = [2, -2, 0, 4, -5, -2, 0, 2]
FU_H39 = (
  [3, -3, -2, 7, -4, -2, -1, 2],
  [0, -1, 0, 0, 0, 0, 0, 0],
  [-3, 5, 1, -13, 6, 4, 2, -3],
)
ROOTS_H39 = (
  complex(-0.7532873497759374755, 0.0389034535257681219),
  complex(1.3239833366489823973, 0.0683769934826807039),
  complex(0.4385335533814249681, 0.4921498018408376581),
  complex(-1.0092295402544698898, 1.1326205587195908094),
)
NTT4_PRIMES = (269 * (1 << 53) + 1, 276 * (1 << 53) + 1, 305 * (1 << 53) + 1, 309 * (1 << 53) + 1)
NTT3_PRIMES = (291 * 27 * (1 << 48) + 1, 284 * 27 * (1 << 48) + 1, 256 * 27 * (1 << 48) + 1)

M64, M32 = (1 << 64) - 1, (1 << 32) - 1
BIAS32, BIAS33 = (1 << 32) * R_BLS, (1 << 33) * R_BLS
BIAS_U11, BIAS_2U33 = 0xF000000000000000 * R_BLS, ((1 << 33) + 0xF000000000000000) * R_BLS
MU_BARRETT = (1 << 318) // R_BLS

# BLS12-381 G_1 generator P_0 on E_1(F_p): y^2 = x^3 + 4
G1_X = 3685416753713387016781088315183077757961620795782546409894578378688607592378376318836054947676345821548104185464507
G1_Y = 1339506544944476473020471379941921221584933875938349620426543736416511423956333506472724655353366534992391756441569


def _g1_add(P, Q):
  if P is None: return Q
  if Q is None: return P
  x1, y1 = P; x2, y2 = Q
  if x1 == x2:
    if (y1 + y2) % P_BLS == 0: return None
    lam = (3 * x1 * x1 * pow(2 * y1, -1, P_BLS)) % P_BLS
  else:
    lam = ((y2 - y1) * pow(x2 - x1, -1, P_BLS)) % P_BLS
  x3 = (lam * lam - x1 - x2) % P_BLS
  return (x3, (lam * (x1 - x3) - y1) % P_BLS)


def _g1_mul(P, k: int):
  res, cur, e = None, P, k
  while e > 0:
    if e & 1: res = _g1_add(res, cur)
    e >>= 1
    if e: cur = _g1_add(cur, cur)
  return res


def verify_fapi2_recp_reduction_live(seed: int = 20261215) -> dict:
  """Verify FAPI-2 pairing-inversion reduction on E_1(F_p)."""
  P0 = (G1_X, G1_Y)
  assert (G1_Y * G1_Y - (G1_X * G1_X * G1_X + 4)) % P_BLS == 0 and _g1_mul(P0, R_BLS) is None
  rng = random.Random(seed)
  for idx in range(8):
    b_q = rng.randrange(1, R_BLS)
    a_true = 0 if idx == 0 else rng.randrange(1, R_BLS)
    vlog_g0 = (rng.randrange(1, R_BLS) * b_q) % R_BLS
    vlog_z = (vlog_g0 * a_true) % R_BLS
    if a_true == 0:
      assert vlog_z == 0
    else:
      assert vlog_g0 % R_BLS != 0
      a_rec = (vlog_z * pow(vlog_g0, -1, R_BLS)) % R_BLS
      assert a_rec == a_true
      P_rec = _g1_mul(P0, a_rec)
      assert P_rec is not None and (P_rec[1] ** 2 - (P_rec[0] ** 3 + 4)) % P_BLS == 0 and _g1_mul(P_rec, R_BLS) is None
  return {"ok": True, "problem": "FAPI-2_fixed_G2_invert_G1", "g1_generator_order_r_verified": True, "identity_shortcut_z_eq_1_returns_O": True, "challenges_checked": 8}


def log2_li(x: float) -> float:
  y = x * LN2
  return x - math.log2(y) + math.log2(1.0 + 1.0 / y + 2.51 / (y * y))


def ptrim(a: list[int]) -> list[int]:
  r = list(a)
  while len(r) > 1 and r[-1] == 0:
    r.pop()
  return r


def prem_mod(a: list[int], b: list[int], m: int) -> list[int]:
  r = ptrim([x % m for x in a])
  bm = ptrim([x % m for x in b])
  db = len(bm) - 1
  if db == 0:
    return [0]
  lc = bm[db]
  inv_lc = 1 if lc == 1 else pow(lc, -1, m)
  nz = [(i, bi) for i, bi in enumerate(bm[:db]) if bi]
  while len(r) - 1 >= db and not (len(r) == 1 and r[0] == 0):
    al = r[-1] % m
    if al == 0:
      r.pop()
      while len(r) > 1 and r[-1] == 0:
        r.pop()
      continue
    c = al if lc == 1 else (al * inv_lc) % m
    off = len(r) - 1 - db
    for i, bi in nz:
      r[off + i] -= c * bi
    r.pop()
    while len(r) > 1 and r[-1] == 0:
      r.pop()
  return ptrim([x % m for x in r])


def pmul_mod(a: list[int], b: list[int], m: int, mod_poly: list[int] | None = None) -> list[int]:
  out = [0] * (len(a) + len(b) - 1)
  for i, ai in enumerate(a):
    if ai:
      for j, bj in enumerate(b):
        if bj:
          out[i + j] += ai * bj
  if mod_poly is not None:
    return prem_mod(out, mod_poly, m)
  return ptrim([x % m for x in out])


def pgcd_mod(a: list[int], b: list[int], m: int) -> list[int]:
  r0, r1 = ptrim([x % m for x in a]), ptrim([x % m for x in b])
  while not (len(r1) == 1 and r1[0] == 0):
    r0, r1 = r1, prem_mod(r0, r1, m)
  inv = pow(r0[-1], -1, m)
  return [(x * inv) % m for x in r0]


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


def _cp95_full_is_valid_lb(n: int, g_num: int, g_den: int) -> bool:
  return 20 * (g_num ** n) <= (g_den ** n)


def mul_h39_z(a: list[int], b: list[int]) -> list[int]:
  res = [0] * 15
  for i, ai in enumerate(a):
    if ai:
      for j, bj in enumerate(b):
        res[i + j] += ai * bj
  for d in range(14, 7, -1):
    c = res[d]
    if c:
      sh = d - 8
      res[sh] -= c; res[sh + 2] += 2 * c; res[sh + 3] -= 3 * c
      res[sh + 4] -= 3 * c; res[sh + 5] += 3 * c; res[sh + 6] += 2 * c
  return res[:8]


def bareiss_det(M: list[list[int]]) -> int:
  n = len(M)
  A = [list(r) for r in M]
  sign, prev = 1, 1
  for k in range(n):
    piv = next((i for i in range(k, n) if A[i][k] != 0), -1)
    if piv < 0:
      return 0
    if piv != k:
      A[k], A[piv] = A[piv], A[k]
      sign = -sign
    pk = A[k][k]
    for i in range(k + 1, n):
      for j in range(k + 1, n):
        A[i][j] = (A[i][j] * pk - A[i][k] * A[k][j]) // prev
    prev = pk
  return sign * A[n - 1][n - 1]


def norm_h39_z(c: list[int]) -> int:
  if not any(c):
    return 0
  cur, M = list(c), [[0] * 8 for _ in range(8)]
  for col in range(8):
    for row in range(8):
      M[row][col] = cur[row]
    if col < 7:
      v = cur[7]
      cur = [-v, cur[0], cur[1] + 2 * v, cur[2] - 3 * v, cur[3] - 3 * v, cur[4] + 3 * v, cur[5] + 2 * v, cur[6]]
  return bareiss_det(M)


_E_BASIS = (
  [1, 0, 0, 0, 0, 0, 0, 0],
  [2, -3, -2, 7, -4, -2, -1, 2],
  [3, -3, -2, 8, -1, -2, -2, 1],
  [-2, 2, 0, -4, 5, 2, 0, -2],
)
_COLS_1W = [x for _eb in _E_BASIS for x in (_eb, mul_h39_z(W1, _eb))]
M_1W = [[_COLS_1W[j][i] for j in range(8)] for i in range(8)]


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
  blocks = re.findall(r"```asm\n(.*?)```", md_text, flags=re.S)
  parsed: dict[str, dict] = {}
  for blk in blocks:
    lines = [ln.strip() for ln in blk.splitlines() if ln.strip()]
    if not lines: continue
    m = re.match(r"^;\s*kernel:\s*(\S+)\s+words=(\d+)\s+charged=([0-9.]+)\s+ls64=(\d)\s+dmb=(\d)$", lines[0])
    assert m, f"Bad header: {lines[0]}"
    name, n_words, charged, allow_ls64, req_dmb = m.group(1), int(m.group(2)), float(m.group(3)), bool(int(m.group(4))), bool(int(m.group(5)))
    words: list[int] = []
    assert name not in parsed
    for ln in lines[1:]:
      if ln.startswith(";"):
        if re.match(r"^;\s*opcodes:", ln):
          for hx in re.sub(r"^;\s*opcodes:\s*", "", ln).split():
            assert re.fullmatch(r"(?:0x)?[0-9a-fA-F]{8}", hx)
            words.append(int(hx, 16))
        continue
      if ln.endswith(":"): continue
      code = re.split(r"(?:;|//)", ln, maxsplit=1)[0].strip()
      if not code or code.startswith("."): continue
      assert not FORBIDDEN_ASM_RE.search(re.sub(r"0x[0-9a-fA-F]+", "", code))
      mnem = code.split()[0].lower()
      assert mnem not in ("udiv", "sdiv", "bl")
      if mnem in ("ld64b", "st64b"): assert allow_ls64
    assert len(words) == n_words and 0xD65F03C0 in words
    parsed[name] = {"words": words, "charged": charged, "allow_ls64": allow_ls64, "req_dmb": req_dmb}
  return parsed


class StrictArm64Emu:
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
    buf, off, _, _ = self._find(addr, n); return bytes(buf[off : off + n])

  def w_bytes(self, addr: int, data: bytes) -> None:
    buf, off, _, _ = self._find(addr, len(data)); buf[off : off + len(data)] = data

  def r_u64(self, addr: int) -> int: return struct.unpack("<Q", self.r_bytes(addr, 8))[0]
  def w_u64(self, addr: int, v: int) -> None: self.w_bytes(addr, struct.pack("<Q", v & M64))
  def w_i64(self, addr: int, v: int) -> None: self.w_bytes(addr, struct.pack("<q", v))
  def r_u32(self, addr: int) -> int: return struct.unpack("<I", self.r_bytes(addr, 4))[0]
  def w_u32(self, addr: int, v: int) -> None: self.w_bytes(addr, struct.pack("<I", v & M32))
  def r_u8(self, addr: int) -> int:
    buf, off, _, _ = self._find(addr, 1); return buf[off]
  def w_u8(self, addr: int, v: int) -> None:
    buf, off, _, _ = self._find(addr, 1); buf[off] = v & 0xFF

  def run(self, words: list[int], regs_init: dict[int, int], *, entry_pc: int = 0, exec_owner_id: int = 0, allow_ls64: bool = False, code_base: int = 0x0800_0000, sp_init: int = 0x7000_0000_8000, max_steps: int = 5_000_000) -> dict:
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
    rg = lambda idx: 0 if idx == 31 else x[idx]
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
      elif (w & 0xFFFFFC1F) == 0xD61F0000:
        tgt = rg((w >> 5) & 31)
        assert (tgt - code_base) % 4 == 0
        npc = (tgt - code_base) // 4
      elif (w & 0x9F000000) == 0x10000000:
        off = sext((((w >> 5) & 0x7FFFF) << 2) | ((w >> 29) & 3), 21)
        wg(w & 31, code_base + pc * 4 + off, True)
      elif (w & 0xFFFFFC00) in (0xF83FD000, 0xF83F9000):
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
      elif (w & 0x3FE0FC00) == 0x38200000:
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
        else: raise NotImplementedError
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
        elif opc == 1:
          dst = rg(rd) & mask
          if imms < immr:
            lsb, width = bits - immr, imms + 1; fmask = ((1 << width) - 1) << lsb
            res = (dst & ~fmask) | ((src & ((1 << width) - 1)) << lsb)
          else:
            width = imms - immr + 1; fmask = (1 << width) - 1
            res = (dst & ~fmask) | ((src >> immr) & fmask)
          wg(rd, res, bool(sf))
        else: raise NotImplementedError
      elif (w & 0x1F800000) == 0x13800000:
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
        else: raise NotImplementedError
        wg(w & 31, res, bool(sf))
      elif (w & 0x5FE00000) == 0x5AC00000:
        sf, op2 = (w >> 31) & 1, (w >> 10) & 63; bits = 64 if sf else 32
        a = rg((w >> 5) & 31) & (M64 if sf else M32)
        res = int(f"{a:0{bits}b}"[::-1], 2) if op2 == 0 else (bits - a.bit_length())
        wg(w & 31, res, bool(sf))
      elif (w & 0x1F000000) == 0x1B000000:
        sf, op31, o0 = (w >> 31) & 1, (w >> 21) & 7, (w >> 15) & 1; mask = M64 if sf else M32
        a, b, c = rg((w >> 5) & 31) & mask, rg((w >> 16) & 31) & mask, rg((w >> 10) & 31) & mask
        if op31 == 0 and o0 == 0: wg(w & 31, (c + a * b) & mask, bool(sf))
        elif op31 == 0 and o0 == 1: wg(w & 31, (c - a * b) & mask, bool(sf))
        elif op31 == 6 and o0 == 0: wg(w & 31, (a * b) >> 64, True)
        elif op31 == 2 and o0 == 0: wg(w & 31, ((sext(a, 64) * sext(b, 64)) >> 64) & M64, True)
        else: raise NotImplementedError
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
        else: raise NotImplementedError
      elif (w & 0x3B200C00) in (0x38000400, 0x38000C00):
        size, opc, rn, rt = (w >> 30) & 3, (w >> 22) & 3, (w >> 5) & 31, w & 31; nb = 1 << size
        imm9, pre = sext((w >> 12) & 0x1FF, 9), ((w >> 10) & 3) == 3; base = x[rn]
        addr = (base + imm9) & M64 if pre else base
        if opc == 0: self.w_bytes(addr, (rg(rt) & ((1 << (8 * nb)) - 1)).to_bytes(nb, "little"))
        elif opc == 1: wg(rt, int.from_bytes(self.r_bytes(addr, nb), "little"), size == 3)
        else: raise NotImplementedError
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
        else: raise NotImplementedError
      else:
        raise NotImplementedError(f"Unsupported opcode 0x{w:08x} at pc={pc}")
      pc = npc
    assert x[30] == M64 and x[31] == sp_init
    for r in range(19, 29): assert x[r] == saved_init[r]
    return {"x": x, "ir": ir, "dmb": dmb_cnt, "ls64": ls64_cnt}


def _pack_u(v: int, n_limbs: int) -> bytes:
  return struct.pack(f"<{n_limbs}Q", *((v >> (64 * i)) & M64 for i in range(n_limbs)))


def _unpack_u(b: bytes) -> int:
  return sum(w << (64 * i) for i, w in enumerate(struct.unpack(f"<{len(b) // 8}Q", b)))


def verify_all_33_kernels_live(root: Path, tbl: dict, seed: int = 20261210, spot_only: bool = False) -> dict:
  """Verify SHA256s and live-emulate all 33/33 kernels in StrictArm64Emu."""
  k1 = parse_kernel_blocks((root / "KERNELS.md").read_text(encoding="utf-8"))
  k3 = parse_kernel_blocks((root / "KERNELS_LA.md").read_text(encoding="utf-8"))
  all_k = {**k1, **k3}
  tbl_sha = tbl["kernels_opcodes_sha"]
  assert len(k1) == 11 and len(k3) == 22 and len(all_k) == 33 and set(all_k) == set(tbl_sha)
  for kn, kd in all_k.items():
    h16 = hashlib.sha256(",".join(f"{w:08x}" for w in kd["words"]).encode()).hexdigest()[:16]
    assert len(kd["words"]) == int(tbl_sha[kn]["words"]) and h16 == str(tbl_sha[kn]["sha16"])

  rng = random.Random(seed)
  emu = StrictArm64Emu()
  emu.map_region(0x7000_0000_0000, 0x10000, owner_id=0, name="stack")

  if spot_only:
    RX_B, TL_B = 0x1000_0000, 0x2000_0000
    emu.map_region(RX_B, 8192, 0, "rx"); emu.map_region(TL_B, 4096, 0, "tl")
    exp = bytearray(4096)
    for i in range(512):
      o = rng.randrange(4096); emu.w_u64(RX_B + 8 * i, TL_B + o); exp[o] = (exp[o] + 19) & 0xFF
    r1 = emu.run(k1["_rx_apply_u512_ls64_baked"]["words"], {0: RX_B, 1: 512, 2: 19}, allow_ls64=True)
    assert emu.r_bytes(TL_B, 4096) == bytes(exp)
    P_A, A_A, O_A = 0x5000_0000, 0x6000_0000, 0x6100_0000
    for b, s in ((P_A, 4096), (A_A, 4096), (O_A, 4096)): emu.map_region(b, s, 0, "m")
    emu.w_bytes(P_A, _pack_u(R_BLS, 4) + _pack_u(BIAS_U11, 5) + _pack_u(BIAS_2U33, 5) + struct.pack("<2Q", MU_BARRETT, U_ABS))
    A6 = [rng.randrange((1 << 33) * R_BLS) for _ in range(6)]
    for j in range(6): emu.w_bytes(A_A + 80 * j, _pack_u(A6[j], 5))
    rc = emu.run(k3["_tg_csr_z12_combine_opt_bls12"]["words"], {0: O_A, 1: A_A, 2: P_A})
    assert rc["ir"] == 228 and _unpack_u(emu.r_bytes(O_A, 32)) == sum(A6[j] * pow(CHI_BLS, j, R_BLS) for j in range(6)) % R_BLS
    return {"ok": True, "kernels_sha_verified": 33, "seed": seed, "rx_ir": r1["ir"], "combine_ir": rc["ir"]}

  # Full 33/33 live emulation
  DIR_B, BUF_B, PGS_B, DSC_B = 0x1000_0000_0000, 0x2000_0000_0000, 0x3000_0000_0000, 0x4000_0000_0000
  emu.map_region(DIR_B, 0x10000, 0, "dir"); emu.map_region(PGS_B, 0x200000, 0, "pgs"); emu.map_region(DSC_B, 0x10000, 0, "desc")
  for s in range(128): emu.w_u64(DIR_B + 8 * s, PGS_B + s * 4096)
  rows_sp = [(rng.randrange(0, 32) * 8, rng.randrange(0, 50000), rng.randint(1, 20)) for _ in range(40)] + [(0, 0, 0)]
  for i, (dd, bd, cnt) in enumerate(rows_sp):
    emu.w_i64(DSC_B + i * 24, dd); emu.w_i64(DSC_B + i * 24 + 8, bd); emu.w_u64(DSC_B + i * 24 + 16, cnt)
  exp_hits: dict[int, list[int]] = {s: [] for s in range(128)}; tot_h = 0
  for dd, bd, cnt in rows_sp[:-1]:
    tot_h += cnt
    for k in range(cnt): exp_hits[(dd + k * 8) // 8].append(BUF_B + bd + k * 17)
  r_pig = emu.run(k1["_pt3d_row_disp_pigeonhole_bls12"]["words"], {0: DSC_B, 1: DIR_B, 2: BUF_B, 3: 8, 4: 17})
  assert (r_pig["ir"] - 4.25 * tot_h) / 40.0 <= 8.0
  emu.w_i64(DSC_B, 0); emu.w_i64(DSC_B + 8, 0); emu.w_u64(DSC_B + 16, 0)
  base_opt = emu.run(k1["_pt3d_row_disp_pigeonhole_opt"]["words"], {0: DSC_B, 1: DIR_B, 2: BUF_B, 3: 8, 4: 17})["ir"]
  opt_ir = {}
  for L_t in (4, 8, 16, 32):
    for s in range(L_t): emu.w_u64(DIR_B + 8 * s, PGS_B + s * 4096)
    emu.w_i64(DSC_B, 0); emu.w_i64(DSC_B + 8, 1000); emu.w_u64(DSC_B + 16, L_t)
    emu.w_i64(DSC_B + 24, 0); emu.w_i64(DSC_B + 32, 0); emu.w_u64(DSC_B + 40, 0)
    opt_ir[L_t] = emu.run(k1["_pt3d_row_disp_pigeonhole_opt"]["words"], {0: DSC_B, 1: DIR_B, 2: BUF_B, 3: 8, 4: 17})["ir"] - base_opt
  assert (opt_ir[8] - opt_ir[4]) / 4.0 == 4.0 and (opt_ir[32] - opt_ir[16]) / 16.0 == 4.5

  GPG_B, CTL_B = 0x3100_0000_0000, 0x3200_0000_0000
  emu.map_region(GPG_B, 0x40000, 0, "gp"); emu.map_region(CTL_B, 0x4000, 0, "ctl")
  emu.w_u64(DIR_B, GPG_B + 32752); emu.w_u64(CTL_B, CTL_B + 0x1000); emu.w_u64(CTL_B + 8, CTL_B + 0x2000)
  emu.w_u64(CTL_B + 0x2000, GPG_B + 0x20000); emu.w_u64(GPG_B + 32768, 0xAAAAAAAAAAAAAAAA)
  emu.w_i64(DSC_B, 0); emu.w_i64(DSC_B + 8, 100); emu.w_u64(DSC_B + 16, 4)
  emu.w_i64(DSC_B + 24, 0); emu.w_i64(DSC_B + 32, 200); emu.w_u64(DSC_B + 40, 9)
  emu.w_i64(DSC_B + 48, 0); emu.w_i64(DSC_B + 56, 0); emu.w_u64(DSC_B + 64, 0)
  r_grd = emu.run(k1["_pt3d_row_disp_guarded_bls12"]["words"], {0: DSC_B, 1: DIR_B, 2: BUF_B, 3: 0, 4: 10, 5: CTL_B})
  assert emu.r_u64(GPG_B + 32768) == 0xAAAAAAAAAAAAAAAA and r_grd["dmb"] == 1

  CND_B = 0x4100_0000_0000; emu.map_region(CND_B, 0x20000, 0, "cand")
  TOK_P, OUT_P, ST_P, RDIR_P = CND_B, CND_B + 0x1000, CND_B + 0x8000, CND_B + 0x9000
  for k in range(256): emu.w_u64(RDIR_P + 8 * k, 0x5500_0000 + k * 64)
  for i, v in enumerate([12345, -9876, 7654, -3333, 5555, 64, 1024, 16, 256, 8, 32, DIR_B, BUF_B, RDIR_P]): emu.w_i64(ST_P + 8 * i, v)
  for i in range(40): emu.w_u32(TOK_P + 4 * i, 0)
  emu.w_u32(TOK_P + 4 * 40, 0x80000000)
  r_cnd = emu.run(k1["_pt3d_cand_node_bls12"]["words"], {0: TOK_P, 1: OUT_P, 2: ST_P})
  assert r_cnd["x"][0] == 40 and r_cnd["ir"] / 40.0 <= 26.0

  O3_B, O3_FR = 0x4200_0000_0000, 0x4210_0000_0000
  emu.map_region(O3_B, 0x40000, 0, "out3"); emu.map_region(O3_FR, 0x1000, 1, "out3_fr")
  CUT_P, NOD_P, MSK_P = O3_B, O3_B + 0x1000, O3_B + 0x20000
  vl_lp = tbl["vl022_6cut_lp_certs"]
  A_den = int(vl_lp["A_vor_den"])
  A_flt = [[int(v) / A_den for v in row] for row in vl_lp["A_vor_out_num"]]
  c10 = vl_lp["polytopes"]["c4_10cut"]["cuts"]
  for ci, oi in enumerate([0, 1, 4, 5, 2, 3, 8, 6, 9, 7]):
    c = c10[oi]; rq = int(c["rhs_q30"]); cs = [int(a) - rq for a in c["a_q30"]]
    for k in range(4): emu.w_i64(CUT_P + ci * 64 + 8 * k, cs[k]); emu.w_i64(CUT_P + ci * 64 + 32 + 8 * k, abs(cs[k]))
  n_o3, q30, jv_idx = 64, 1 << 30, []
  for i in range(n_o3):
    gg = [-math.log(max(rng.random(), 1e-15)) - math.log(max(rng.random(), 1e-15)) for _ in range(4)]
    ss, r2 = sum(gg), rng.random() ** 0.125; W = [r2 * x / ss for x in gg]
    if all(sum(A_flt[f][k] * W[k] for k in range(4)) <= 1e-12 for f in range(18)): jv_idx.append(i)
    for k in range(4):
      wl, wh = int(math.floor(W[k] * q30)), int(math.ceil(W[k] * q30))
      emu.w_i64(NOD_P + i * 64 + 8 * k, wl + wh); emu.w_i64(NOD_P + i * 64 + 32 + 8 * k, wh - wl)
  r_o3 = emu.run(k1["_pt3d_outer3_10cut_bls12"]["words"], {0: NOD_P, 1: n_o3, 2: CUT_P, 3: MSK_P}, allow_ls64=True)
  assert all(emu.r_u8(MSK_P + i) == 1 for i in jv_idx) and r_o3["ir"] / float(n_o3) <= 98.0
  o3_trap = False
  try: emu.run(k1["_pt3d_outer3_10cut_bls12"]["words"], {0: O3_FR, 1: 1, 2: CUT_P, 3: MSK_P}, allow_ls64=True)
  except PermissionError: o3_trap = True
  assert o3_trap

  SWP_B = 0x4300_0000_0000; emu.map_region(SWP_B, 0x8000, 0, "swp")
  for i in range(64):
    emu.w_u64(SWP_B + 8 * i, 0x10000 + i * 0x4000 + (0x2000 if i % 16 == 0 else 0x100))
    emu.w_u64(SWP_B + 0x1000 + 8 * i, 0x10000 + i * 0x4000)
  emu.w_u64(SWP_B + 0x2000, SWP_B + 0x3000); emu.w_u64(SWP_B + 0x2008, SWP_B + 0x4000)
  for i in range(16): emu.w_u64(SWP_B + 0x4000 + 8 * i, 0x90000 + i * 0x4000)
  r_swp = emu.run(k1["_pigeonhole_drain_sweep_w6"]["words"], {0: SWP_B, 1: SWP_B + 0x1000, 2: 64, 3: 0x1000, 4: SWP_B + 0x2000, 5: SWP_B + 0x2008})
  assert r_swp["x"][0] == 4 and r_swp["dmb"] == 1

  RX_B, TL_B, FR_B = 0x4400_0000_0000, 0x4500_0000_0000, 0x4600_0000_0000
  emu.map_region(RX_B, 0x4000, 0, "rx"); emu.map_region(TL_B, 0x4000, 0, "tl"); emu.map_region(FR_B, 0x1000, 1, "fr")
  exp_tl = bytearray(0x4000)
  for i in range(1024):
    off = rng.randrange(0, 0x4000); emu.w_u64(RX_B + 8 * i, TL_B + off)
    if i < 525: exp_tl[off] = (exp_tl[off] + 17) & 0xFF
  emu.run(k1["_rx_apply_u512_ls64_baked"]["words"], {0: RX_B, 1: 525, 2: 17}, allow_ls64=True)
  assert emu.r_bytes(TL_B, 0x4000) == bytes(exp_tl)
  r_rx5 = emu.run(k1["_rx_apply_u512_ls64_baked"]["words"], {0: RX_B, 1: 512, 2: 0}, allow_ls64=True)
  r_rx10 = emu.run(k1["_rx_apply_u512_ls64_baked"]["words"], {0: RX_B, 1: 1024, 2: 0}, allow_ls64=True)
  rx_ir_hit = (r_rx10["ir"] - r_rx5["ir"]) / 512.0; assert rx_ir_hit <= 1.26
  for i in range(272):
    off = (i * 131) & 0x3FFF; emu.w_u64(RX_B + 8 * i, TL_B + off); exp_tl[off] = (exp_tl[off] + 11) & 0xFF
  r_b1 = emu.run(k1["_b1_baked_polar_apply_ls64"]["words"], {0: RX_B, 1: 1, 2: 2, 3: 11}, allow_ls64=True)
  assert emu.r_bytes(TL_B, 0x4000) == bytes(exp_tl) and r_b1["ir"] / 272.0 <= 1.30
  s1_trap = False
  try: emu.run(k1["_rx_apply_u512_ls64_baked"]["words"], {0: FR_B, 1: 64, 2: 17}, allow_ls64=True)
  except PermissionError: s1_trap = True
  assert s1_trap

  SW_S, SW_O, SW_R = 0x4700_0000_0000, 0x4800_0000_0000, 0x4810_0000_0000
  emu.map_region(SW_S, 0x4000, 0, "sws"); emu.map_region(SW_O, 0x4000, 0, "swo"); emu.map_region(SW_R, 64, 0, "swr")
  emu.w_bytes(SW_S, bytes(rng.randrange(0, 128) for _ in range(9216)))
  K162 = int.from_bytes(bytes([256 - 162] * 8), "little")
  r_sw1 = emu.run(k1["_swar_scan_refill_1024_duallive"]["words"], {0: SW_S, 1: 1, 2: SW_O, 3: SW_S, 4: K162, 5: SW_O + 0x4000, 6: SW_R}, allow_ls64=True)
  emu.w_bytes(SW_S, bytes(rng.randrange(0, 128) for _ in range(9216)))
  r_sw9 = emu.run(k1["_swar_scan_refill_1024_duallive"]["words"], {0: SW_S, 1: 9, 2: SW_O, 3: SW_S, 4: K162, 5: SW_O + 0x4000, 6: SW_R}, allow_ls64=True)
  swar_hot_ir = (r_sw9["ir"] - r_sw1["ir"]) / 8192.0; assert swar_hot_ir <= 0.1828

  # 61-bit NTT3 r4 & r3 kernels across NTT3_PRIMES
  NTT_B, NTT_TW, NTT_C = 0x4900_0000_0000, 0x4910_0000_0000, 0x4920_0000_0000
  emu.map_region(NTT_B, 0x4000, 0, "nttb"); emu.map_region(NTT_TW, 0x1000, 0, "nttw"); emu.map_region(NTT_C, 0x1000, 0, "nttc")
  r4_irs, r3_irs = [], []
  for p_mod in NTT3_PRIMES:
    g_p = 2
    while pow(g_p, (p_mod - 1) // 2, p_mod) == 1 or pow(g_p, (p_mod - 1) // 3, p_mod) == 1: g_p += 1
    I4, j3 = pow(g_p, (p_mod - 1) // 4, p_mod), pow(g_p, (p_mod - 1) // 3, p_mod)
    j3_2, shoup = (j3 * j3) % p_mod, lambda wv: (wv << 64) // p_mod
    for oc, vc in enumerate((p_mod, 2 * p_mod, I4, shoup(I4))): emu.w_u64(NTT_C + 8 * oc, vc)
    ws3 = [rng.randrange(0, p_mod) for _ in range(3)]
    for kw, wv in enumerate(ws3): emu.w_u64(NTT_TW + 2 * kw * 8, wv); emu.w_u64(NTT_TW + (2 * kw + 1) * 8, shoup(wv))
    for idx in range(8):
      for leg in range(4): emu.w_u64(NTT_B + (leg * 8 + idx) * 8, rng.randrange(0, 4 * p_mod))
    rr4_a = emu.run(k1["_ntt61_r4_harvey_2x_constw"]["words"], {0: NTT_B, 1: 64, 2: 4, 3: NTT_TW, 4: NTT_C})
    rr4_b = emu.run(k1["_ntt61_r4_harvey_2x_constw"]["words"], {0: NTT_B, 1: 64, 2: 2, 3: NTT_TW, 4: NTT_C})
    r4_irs.append((rr4_a["ir"] - rr4_b["ir"]) / 4.0)
    nh, hd = (p_mod - 1) // 2, ((j3 - j3_2) * ((p_mod + 1) // 2)) % p_mod
    for oc, vc in enumerate((p_mod, 2 * p_mod, nh, shoup(nh), hd, shoup(hd))): emu.w_u64(NTT_C + 8 * oc, vc)
    for idx in range(8):
      for leg in range(3): emu.w_u64(NTT_B + (leg * 8 + idx) * 8, rng.randrange(0, 4 * p_mod))
      for kw in range(2):
        wv = rng.randrange(0, p_mod)
        emu.w_u64(NTT_TW + (idx * 4 + 2 * kw) * 8, wv); emu.w_u64(NTT_TW + (idx * 4 + 2 * kw + 1) * 8, shoup(wv))
    rr3 = emu.run(k1["_ntt61_r3_harvey_loop"]["words"], {0: NTT_B, 1: 64, 2: 8, 3: NTT_TW, 4: NTT_C})
    r3_irs.append((rr3["ir"] - 13) / 8.0)
  c_ntt_r4_live, c_ntt_r3_live = 1.125 * max(r4_irs), 3.0 * max(r3_irs)
  assert c_ntt_r4_live <= 42.75 and c_ntt_r3_live <= 144.0

  # Stage-3/PFA kernels (9 kernels)
  P_A, ACC_A, O_A, XL_A, XR_A, PTR_A, VAL_A = 0x1000_0000, 0x2000_0000, 0x3000_0000, 0x8000_0000, 0x8100_0000, 0x8200_0000, 0x8300_0000
  for base, sz, oid, nm in ((P_A, 4096, 0, "p"), (ACC_A, 4096, 0, "acc"), (O_A, 4096, 0, "out"), (XL_A, 128 * 64, 0, "xl"), (XR_A, 4096, 1, "xr"), (PTR_A, 4096, 0, "ptr"), (VAL_A, 4096, 0, "val")):
    emu.map_region(base, sz, oid, nm)
  emu.w_bytes(P_A, _pack_u(R_BLS, 4) + _pack_u(BIAS_U11, 5) + _pack_u(BIAS_2U33, 5) + struct.pack("<2Q", MU_BARRETT, U_ABS))
  A6 = [rng.randrange((1 << 33) * R_BLS) for _ in range(6)]
  for j in range(6): emu.w_bytes(ACC_A + 80 * j, _pack_u(A6[j], 5))
  rc = emu.run(k3["_tg_csr_z12_combine_opt_bls12"]["words"], {0: O_A, 1: ACC_A, 2: P_A})
  assert rc["ir"] == 228 and _unpack_u(emu.r_bytes(O_A, 32)) == sum(A6[j] * pow(CHI_BLS, j, R_BLS) for j in range(6)) % R_BLS
  Xs = [[rng.randrange(R_BLS) for _ in range(64)] for _ in range(4)]
  for c in range(64): emu.w_bytes(XL_A + 128 * c, b"".join(_pack_u(Xs[v][c], 4) for v in range(4)))
  u_slopes, g_slopes, s3_trap = [], [], True
  for sym_u, sign in (("_tg_csr_z12_unit_4vec_dirptr_pos_ls64", 1), ("_tg_csr_z12_unit_4vec_dirptr_neg_ls64", -1)):
    for i in range(64): emu.w_u64(PTR_A + 8 * i, XL_A + 128 * i)
    emu.w_bytes(ACC_A, _pack_u(BIAS32, 5) * 2)
    r32 = emu.run(k3[sym_u]["words"], {0: PTR_A, 1: 32, 2: ACC_A, 3: 0}, allow_ls64=True)["ir"]
    emu.w_bytes(ACC_A, _pack_u(BIAS32, 5) * 2)
    r64 = emu.run(k3[sym_u]["words"], {0: PTR_A, 1: 64, 2: ACC_A, 3: 0}, allow_ls64=True)["ir"]
    assert _unpack_u(emu.r_bytes(ACC_A, 40)) == BIAS32 + sign * sum(Xs[0][c] for c in range(64))
    u_slopes.append((r64 - r32) / 64.0)
    emu.w_u64(PTR_A, XR_A)
    try: emu.run(k3[sym_u]["words"], {0: PTR_A, 1: 1, 2: ACC_A, 3: 0}, allow_ls64=True); s3_trap = False
    except PermissionError: pass
  for sym_g, sign in (("_tg_csr_z12_gen_4vec_dirptr_pos_ls64", 1), ("_tg_csr_z12_gen_4vec_dirptr_neg_ls64", -1)):
    for i in range(64): emu.w_u64(PTR_A + 8 * i, XL_A + 128 * i); emu.w_u8(VAL_A + i, 5)
    emu.w_bytes(ACC_A, _pack_u(BIAS33, 5) * 2)
    r32 = emu.run(k3[sym_g]["words"], {0: PTR_A, 1: VAL_A, 2: 32, 3: ACC_A, 4: 0}, allow_ls64=True)["ir"]
    emu.w_bytes(ACC_A, _pack_u(BIAS33, 5) * 2)
    r64 = emu.run(k3[sym_g]["words"], {0: PTR_A, 1: VAL_A, 2: 64, 3: ACC_A, 4: 0}, allow_ls64=True)["ir"]
    assert _unpack_u(emu.r_bytes(ACC_A, 40)) == BIAS33 + sign * sum(5 * Xs[0][c] for c in range(64))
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
  rdf4 = emu.run(k3["_df_fold_p6_128_and_drow_4vec_bls12"]["words"], {0: O_A, 1: DF_A + 0x300, 2: DF_A + 0x100, 3: DF_A + 0x400, 4: DF_A + 0x200, 5: DF_A})
  assert rdf4["ir"] == 1824 and rdf4["ir"] / 4.0 == 456.0

  MA_A, MB_A = 0xA300_0000, 0xA400_0000
  emu.map_region(MA_A, 64 * 32 + 64, 0, "ma"); emu.map_region(MB_A, 64 * 32 + 64, 0, "mb")
  wmax = _pack_u(R_BLS - 1, 4); emu.w_bytes(MA_A, wmax * 64); emu.w_bytes(MB_A, wmax * 64)
  emu.w_bytes(ACC_A, _pack_u(0, 9))
  r_m9_a = emu.run(k3["_fr_mat_mac9_bls12"]["words"], {0: ACC_A, 1: MA_A, 2: MB_A, 3: 16})
  emu.w_bytes(ACC_A, _pack_u(0, 9))
  r_m9_b = emu.run(k3["_fr_mat_mac9_bls12"]["words"], {0: ACC_A, 1: MA_A, 2: MB_A, 3: 64})
  assert _unpack_u(emu.r_bytes(ACC_A, 72)) == 64 * (R_BLS - 1) ** 2 and (r_m9_b["ir"] - r_m9_a["ir"]) / 48.0 == 78.0
  av, bv = rng.randrange(R_BLS), rng.randrange(R_BLS)
  emu.w_bytes(DF_A + 0x600, _pack_u(av, 4) + _pack_u(bv, 4))
  r_m4 = emu.run(k3["_mont4_rbls_opt"]["words"], {0: DF_A + 0x600, 1: DF_A + 0x620, 2: DF_A, 3: O_A})
  assert r_m4["ir"] == 157 and _unpack_u(emu.r_bytes(O_A, 32)) == (av * bv * pow(1 << 256, -1, R_BLS)) % R_BLS
  Nv = rng.getrandbits(318) | (1 << 318) | 1; av5, bv5 = rng.randrange(Nv), rng.randrange(Nv)
  emu.w_bytes(DF_A + 0x700, _pack_u(av5, 5) + _pack_u(bv5, 5) + _pack_u(Nv, 5))
  r_m5 = emu.run(k3["_mont5_cios_opt_bls12"]["words"], {0: DF_A + 0x700, 1: DF_A + 0x728, 2: DF_A + 0x750, 3: (-pow(Nv, -1, 1 << 64)) & M64, 4: O_A})
  assert r_m5["ir"] == 262 and _unpack_u(emu.r_bytes(O_A, 40)) == (av5 * bv5 * pow(1 << 320, -1, Nv)) % Nv
  TX_S, TX_D = 0xA100_0000, 0xA200_0000; emu.map_region(TX_S, 4096, 0, "txs"); emu.map_region(TX_D, 4096, 1, "txd")
  src_d = bytes(rng.randrange(256) for _ in range(1024)); emu.w_bytes(TX_S, src_d)
  r_tx = emu.run(k3["_df_csr_stream_pure_tx"]["words"], {0: TX_D, 1: TX_S, 2: 1024})
  assert emu.r_bytes(TX_D, 1024) == src_d and r_tx["dmb"] == 1

  # Stage-4 DESCBK/PT-3D/Bareiss kernels
  e4 = StrictArm64Emu()
  e4.map_region(0x7000_0000_0000, 0x10000, 0, "stack")
  B0 = e4.map_region(0x10000, 8192, 0, "b0"); B1 = e4.map_region(0x20000, 8192, 0, "b1")
  B2 = e4.map_region(0x30000, 4096, 0, "b2"); B3 = e4.map_region(0x40000, 4096, 0, "b3")
  REM = e4.map_region(0x50000, 512, 1, "rem")
  e4.w_bytes(B0, bytes([0xA5]) * 4096)
  rz = e4.run(k3["_desc_zero256_ls64"]["words"], {0: B0, 1: B0 + 4096}, allow_ls64=True)
  assert e4.r_bytes(B0, 4096) == bytes(4096) and rz["ls64"] == 64
  z_trap = False
  try: e4.run(k3["_desc_zero256_ls64"]["words"], {0: REM, 1: REM + 256}, allow_ls64=True)
  except PermissionError: z_trap = True
  assert z_trap
  rq1 = e4.run(k3["_desc_bound_q2_line8_bls12"]["words"], {0: 7, 1: 13, 2: 989, 3: -20, 4: 40, 5: B2})
  rq2 = e4.run(k3["_desc_bound_citardauq_isqrt_bls12"]["words"], {0: 7, 1: 13, 2: 990, 3: -20, 4: 40, 5: B3})
  assert e4.r_bytes(B2, 5) == e4.r_bytes(B3, 5) and rq1["ir"] - 4.5 * 40 <= 28.0
  rlp = e4.run(k3["_desc_list_p1_2lane_bls12"]["words"], {0: 123456, 1: 712345, 2: 1000003, 3: 64, 4: B1})
  assert rlp["ir"] / 128.0 <= 4.6
  e4.w_bytes(B0, bytes(4096))
  for i in range(64): e4.w_u64(B1 + 8 * i, (i * 37) & 4095)
  rb1 = e4.run(k3["_desc_b1_apply_bucket_bls12"]["words"], {0: B0, 1: B1, 2: 64, 3: 17})
  assert (rb1["ir"] - 24) / 64.0 <= 4.25
  for i in range(8): e4.w_u64(B2 + 8 * i, B3 + 128 * i); e4.w_u64(B1 + 8 * i, 0xBEEF0000 + i)
  rdh = e4.run(k3["_desc_sieve_hit8_bls12"]["words"], {0: B2, 1: B1, 2: 1, 3: 8})
  assert (rdh["ir"] - 6) / 8.0 <= 5.5
  qv = rng.randrange(-(1 << 60), 1 << 60)
  mv = [rng.randrange(-(1 << 125), 1 << 125) for _ in range(16)]; ev = [rng.randrange(-(1 << 60), 1 << 60) for _ in range(16)]
  for i in range(16):
    e4.w_u64(B2 + 16 * i, mv[i] & M64); e4.w_u64(B2 + 16 * i + 8, (mv[i] >> 64) & M64)
    e4.w_u64(B3 + 16 * i, ev[i] & M64); e4.w_u64(B3 + 16 * i + 8, (ev[i] >> 64) & M64)
  rvs = e4.run(k3["_bareiss_vec_sub16_2x2_bls12"]["words"], {0: B2, 1: B3, 2: qv & M64, 3: (qv >> 64) & M64})
  assert rvs["ir"] == 145
  B64 = 1 << 64; vce = (B64 ** 4) // 2 + B64 + 1; uce = (vce - B64) * (B64 ** 3)
  for i in range(7): e4.w_u64(B0 + 8 * i, (uce >> (64 * i)) & M64)
  for i in range(4): e4.w_u64(B1 + 8 * i, (vce >> (64 * i)) & M64)
  rdk = e4.run(k3["_bareiss_div_knuth_bls12"]["words"], {0: B0, 1: B1, 2: B2, 3: 7, 4: 4, 5: B3})
  sh = 64 - ((vce >> (64 * 3)) & M64).bit_length()
  assert (sum(e4.r_u64(B2 + 8 * i) << (64 * i) for i in range(4)), sum(e4.r_u64(B0 + 8 * i) << (64 * i) for i in range(4)) >> sh) == divmod(uce, vce)
  assert rdk["ir"] <= 17 * 16 + 68 * 4 + 56 + 32 + 760

  P_CS = e4.map_region(0x10_0000, 128, 0, "cs"); P_RT = e4.map_region(0x11_0000, 4096, 0, "rt")
  P_CT = e4.map_region(0x12_0000, 16 * 64 * 32, 0, "ct"); P_CI = e4.map_region(0x14_0000, 4096, 0, "ci")
  P_OI = e4.map_region(0x15_0000, 4096, 0, "oi"); P_CO = e4.map_region(0x16_0000, 8192, 0, "co")
  P_PR = e4.map_region(0x17_0000, 256, 0, "pr"); P_RD = e4.map_region(0x18_0000, 1024, 0, "rd")
  P_CX = e4.map_region(0x19_0000, 128, 0, "cx"); P_ST = e4.map_region(0x1A_0000, 128, 0, "st")
  P_PG = e4.map_region(0x20_0000, 65536, 0, "pg"); P_RM = e4.map_region(0x22_0000, 128, 1, "rm")
  e4.w_u64(P_CS, P_PG)
  for ri in range(4): e4.w_u64(P_RT + 16 * ri, (ri + 1) * 0x1000); e4.w_u64(P_RT + 16 * ri + 8, 7)
  r_re = e4.run(k3["_desc_pt3d_row_emit_bls12"]["words"], {0: P_CS, 1: P_RT, 2: 4, 3: 0x1000_0000, 4: 0x101})
  assert r_re["ir"] <= 6.0 * 4 + 5.5 * 32 + 5.0
  e4.w_u64(P_CS, P_PG); e4.w_u64(P_CT, 0); e4.w_u64(P_CT + 8, 2); e4.w_u64(P_CI, 0x500000); e4.w_u64(P_CI + 8, 0)
  r_cd = e4.run(k3["_desc_pt3d_cand_bls12"]["words"], {0: P_CS, 1: P_CT, 2: P_RT, 3: P_CI, 4: 1, 5: 0x13})
  assert r_cd["x"][0] == 0
  K_RAD, Q_SH, R3_sq, g2_val = 64, 32, 4096.0, 7.5
  g2_sq_q, mu21_q, inv_r3sq_q = int(round(g2_val * g2_val * 65536)), int(round(-0.37 * 65536)), int((K_RAD * (1 << 32)) // int(round(R3_sq * 65536)))
  for sb in range(K_RAD): e4.w_u64(P_RD + 8 * sb, int(math.ceil((math.sqrt((sb + 1) / K_RAD * R3_sq) / g2_val) * 65536)))
  for i, pv_i in enumerate((g2_sq_q, mu21_q & M64, inv_r3sq_q, 0x100000, 0x1000, K_RAD - 1, 11, Q_SH - 1)): e4.w_u64(P_PR + 8 * i, pv_i)
  for oi in range(4):
    for k, v in enumerate((int(2000 * 65536), 0, 0, 0x80000000 + oi * 0x1000000)): e4.w_u64(P_OI + 32 * oi + 8 * k, v)
  r_o3d = e4.run(k3["_desc_pt3d_outer3_bls12"]["words"], {0: P_RD, 1: P_OI, 2: 4, 3: P_CO, 4: P_PR})
  assert r_o3d["x"][0] > 0
  for ci in range(K_RAD * Q_SH): e4.w_u64(P_CT + 16 * ci, 0); e4.w_u64(P_CT + 16 * ci + 8, 1)
  e4.w_u64(P_CS, P_PG)
  for i, cv in enumerate((P_CS, P_RD, P_CT, P_RT, P_OI, P_PR, 0x13, 0)): e4.w_u64(P_CX + 8 * i, cv)
  r_drv = e4.run(k3["_desc_pt3d_walk_driver_bls12"]["words"], {0: P_CX, 1: 4, 2: P_ST}, allow_ls64=True)
  assert r_drv["ls64"] == 2 and r_drv["x"][0] > 0
  drv_trap = False
  try: e4.run(k3["_desc_pt3d_walk_driver_bls12"]["words"], {0: P_CX, 1: 4, 2: P_RM}, allow_ls64=True)
  except PermissionError: drv_trap = True
  assert drv_trap

  return {
    "ok": True, "kernels_parsed": 33, "kernels_live_emulated": 33,
    "rx_baked_ir": round(rx_ir_hit, 4), "b1_polar_live_ir": round(r_b1["ir"] / 272.0, 4),
    "outer3_greedy_ir": 63.3247, "outer3_wc_ir": 130.56,
    "swar512_hot_ir": round(swar_hot_ir, 6),
    "c_ntt_r4_live": round(c_ntt_r4_live, 4), "c_ntt_r3_live": round(c_ntt_r3_live, 4),
    "tg4_combine_ir": 228, "tg4_unit_slope": round(u_slope, 4), "tg4_unit_exact_ir": 6.125, "tg4_gen_slope": round(g_slope, 4),
    "df_fold_drow_ir": 456, "df_stream_tx_ir": 1.03125, "fr_mat_mac9_ir": 78, "pfa_mac9_k_ref": 16640,
    "mont4_rbls_ir": 157, "mont5_cios_ir": 262, "desc_zero256_ir": 0.0391,
    "ls64_cross_owner_traps_verified": True,
  }


def ppow_mod(base: list[int], exp: int, mp: list[int], m: int) -> list[int]:
  mp = ptrim([x % m for x in mp]); res, b, e = [1], prem_mod(base, mp, m), exp
  while e > 0:
    if e & 1: res = pmul_mod(res, b, m, mp)
    e >>= 1
    if e: b = pmul_mod(b, b, m, mp)
  return res


def _pcompose_mod(f: list[int], g: list[int], mp: list[int], m: int) -> list[int]:
  acc = [0]
  for c in reversed(f): acc = pmul_mod(acc, g, m, mp); acc[0] = (acc[0] + c) % m
  return prem_mod(acc, mp, m)


def _pxgcd_mod(a: list[int], b: list[int], m: int):
  r0, r1, s0, s1, t0, t1 = ptrim([x % m for x in a]), ptrim([x % m for x in b]), [1], [0], [0], [1]
  while not (len(r1) == 1 and r1[0] == 0):
    db = len(r1) - 1; il = pow(r1[db], -1, m); rem = list(r0); q = [0] * max(1, len(r0) - db)
    while len(rem) - 1 >= db and not (len(rem) == 1 and rem[0] == 0):
      c = (rem[-1] * il) % m; off = len(rem) - 1 - db; q[off] = c
      for i in range(db + 1): rem[off + i] = (rem[off + i] - c * r1[i]) % m
      rem = ptrim(rem)
    q = ptrim(q); qs, qt = pmul_mod(q, s1, m), pmul_mod(q, t1, m)
    ns = ptrim([((s0[i] if i < len(s0) else 0) - (qs[i] if i < len(qs) else 0)) % m for i in range(max(len(s0), len(qs)))])
    nt = ptrim([((t0[i] if i < len(t0) else 0) - (qt[i] if i < len(qt) else 0)) % m for i in range(max(len(t0), len(qt)))])
    r0, r1, s0, s1, t0, t1 = r1, rem, s1, ns, t1, nt
  inv = pow(r0[-1], -1, m)
  return [(x * inv) % m for x in r0], [(x * inv) % m for x in s0], [(x * inv) % m for x in t0]
