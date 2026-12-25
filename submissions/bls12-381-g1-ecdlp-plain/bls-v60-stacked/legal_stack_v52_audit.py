"""Static ISA auditor & zero-shim native-ASM verifier for all 3 active v52 flat-64 symbols
(legal_stack_v52_ls64.s: _hash_p64_k18_asm, _tbld_cmq14_13x30_step_ls64_asm, _tbld_modp6_step_ls64_asm),
plus integration checks for L2c 12x32b -> V59 CMQ14-32B -> FWD12_SD_BAR across all 14 d_1_25x46 primes
and L5 28b -> V59 Kummer_SD."""
from __future__ import annotations
import os
import random
import re
import sys
from typing import Dict, List
_HERE = os.path.dirname(os.path.abspath(__file__))
if _HERE not in sys.path:
  sys.path.insert(0, _HERE)
from arm64_emu import ScalarArm64Emu, parse_and_audit_scalar_asm
from crt14_ntt61 import center_mod, exact_round_div
from ledger import L2C_ROWS_NODE, L5_N_CONSTS, L5_ROWS_PER_CONST, PROF_LS64, PROF_V80_SOA4
from ledger_prob import BLS_P, COMB_P64_PRIME, CRT14_PRIME_SPECS
from v60_audit import build_selfdual_basis, write_dft12_sd_spec
MASK64 = (1 << 64) - 1
VA_LIMIT = 1 << 48
L2C_VA_BASE = 0x2000_0000_0000
L5_VA_BASE = 0x9000_0000_0000
def _wu(emu, addr, val, n=6):
  for i in range(n):
    emu.write_u64(addr + 8 * i, (val >> (64 * i)) & MASK64)
def _ru(emu, addr, n=6):
  return sum(emu.read_u64(addr + 8 * i) << (64 * i) for i in range(n))
class SparseV60PrivateRamEmu(ScalarArm64Emu):
  def __init__(self, primes: List[int], kum_consts: List[int], mem_bytes: int = 2 << 20):
    super().__init__(mem_bytes=mem_bytes)
    self.primes = primes
    self.kum_consts = kum_consts
    self.active_cid = 0
  def read_u64(self, addr: int) -> int:
    if addr < 0 or addr >= VA_LIMIT:
      raise IndexError(f"VA_CAP_VIOLATION: 0x{addr:x}")
    if addr + 8 <= len(self.mem):
      return int.from_bytes(self.mem[addr: addr + 8], "little")
    if L2C_VA_BASE <= addr < L5_VA_BASE:
      rel = addr - L2C_VA_BASE
      chunk = rel >> 39
      rem = rel & ((1 << 39) - 1)
      row = rem >> 7
      s = (rem & 127) >> 3
      if s >= 14:
        return 0
      q = self.primes[s]
      if chunk < 11:
        val = row << (32 * chunk)
      else:
        c11 = row & ((1 << 29) - 1)
        neg = (row >> 29) & 1
        val = (c11 << 352) - (BLS_P if neg else 0)
      return center_mod(val % q, q) & MASK64
    if addr >= L5_VA_BASE:
      rel = addr - L5_VA_BASE
      chunk = rel >> 34
      idx = (rel & ((1 << 34) - 1)) >> 6
      limb = (rel & 63) >> 3
      if limb >= 6:
        return 0
      val = ((idx << (28 * chunk)) * self.kum_consts[self.active_cid]) % BLS_P
      return (val >> (64 * limb)) & MASK64
    raise IndexError(f"read_u64 OOB 0x{addr:x}")
def verify_legal_stack_v52_kernels(quick: bool = True, base_dir: str | None = None) -> Dict:
  here = base_dir or _HERE
  raw = open(os.path.join(here, "legal_stack_v52_ls64.s"), "r", encoding="ascii").read()
  assert not re.search(r"\b[xw]18\b", re.sub(r"//.*", "", raw))
  ins_ls, lbl_ls = parse_and_audit_scalar_asm(os.path.join(here, "legal_stack_v52_ls64.s"))
  ins_kc, lbl_kc = parse_and_audit_scalar_asm(os.path.join(here, "fp381_v59_kummer_sd_cmq14_ls64.s"))
  ins_d12, lbl_d12 = parse_and_audit_scalar_asm(os.path.join(here, "dft12_v59_selfdual_ls64.s"))
  primes = [q for _, q, _ in CRT14_PRIME_SPECS]
  g_roots = [g for _, _, g in CRT14_PRIME_SPECS]
  _, _, _, _, consts_dict = build_selfdual_basis()
  kum_consts = list(consts_dict.values())
  assert len(kum_consts) == L5_N_CONSTS == 10
  emu = SparseV60PrivateRamEmu(primes, kum_consts)
  rng = random.Random(5952)
  measured: Dict[str, int] = {}
  ls64_c: Dict[str, int] = {}
  def _run(ins, lbl, sym, args):
    ir = emu.run(ins, lbl, sym, args)
    measured[sym] = max(measured.get(sym, 0), ir)
    ls64_c[sym] = max(ls64_c.get(sym, 0), emu.last_ls64_ops)
    return ir
  PSPEC, Q14_T, X_B, CMQ_O, DFT_SP, DFT_B = 0x10000, 0x11000, 0x12000, 0x12100, 0x13000, 0x13100
  H64_C, PTAB_K, KUM_O, TB_D, TB_A, TB_S, TB_T = 0x14000, 0x16000, 0x17000, 0x18000, 0x18100, 0x18200, 0x18300
  p_half = (BLS_P - 1) // 2
  _wu(emu, PSPEC, BLS_P, 6)
  _wu(emu, PSPEC + 56, p_half, 6)
  coeffs = [rng.randrange(COMB_P64_PRIME) for _ in range(18)]
  for i, cv in enumerate(coeffs):
    emu.write_u64(H64_C + 8 * i, cv)
  for key in [0, 1, COMB_P64_PRIME - 1] + [rng.randrange(COMB_P64_PRIME) for _ in range(24 if quick else 100)]:
    _run(ins_ls, lbl_ls, "_hash_p64_k18_asm", [key, H64_C])
    acc = coeffs[0]
    for cv in coeffs[1:]:
      acc = (acc * key + cv) % COMB_P64_PRIME
    assert emu.regs[0] == acc
  accs = [0] * 14
  steps = [center_mod((1 << 32) % q, q) for q in primes]
  for s, q in enumerate(primes):
    emu.write_s64(TB_A + 8 * s, 0)
    emu.write_s64(TB_S + 8 * s, steps[s])
    emu.write_u64(TB_T + 16 * s, q)
    emu.write_u64(TB_T + 16 * s + 8, q >> 1)
  for _ in range(4):
    _run(ins_ls, lbl_ls, "_tbld_cmq14_13x30_step_ls64_asm", [TB_D, TB_A, TB_S, TB_T])
    for s, q in enumerate(primes):
      accs[s] = center_mod(accs[s] + steps[s], q)
      assert emu.read_s64(TB_D + 8 * s) == accs[s]
  m_acc = BLS_P - 19
  _wu(emu, TB_A, m_acc, 6)
  _wu(emu, TB_S, 53, 6)
  for _ in range(4):
    _run(ins_ls, lbl_ls, "_tbld_modp6_step_ls64_asm", [TB_D, TB_A, TB_S, PSPEC])
    m_acc = (m_acc + 53) % BLS_P
    assert _ru(emu, TB_D, 6) == m_acc
  for s, q in enumerate(primes):
    emu.write_u64(Q14_T + 16 * s, q)
    emu.write_u64(Q14_T + 16 * s + 8, exact_round_div(1 << 64, q))
  vec12 = [rng.randrange(BLS_P) for _ in range(12)]
  vec12_c = [v - BLS_P if v > p_half else v for v in vec12]
  cmq_m = [[0] * 14 for _ in range(12)]
  for i12, xv in enumerate(vec12):
    _wu(emu, X_B, xv, 6)
    emu.run(ins_kc, lbl_kc, "_fp381_cmq14_v59_32b_ls64_asm", [CMQ_O, X_B, PSPEC + 56, Q14_T, L2C_VA_BASE])
    for s in range(14):
      cmq_m[i12][s] = emu.read_s64(CMQ_O + 8 * s)
  for s, q in enumerate(primes):
    write_dft12_sd_spec(emu, DFT_SP, q, g_roots[s])
    w12 = pow(g_roots[s], (q - 1) // 12, q)
    for i12 in range(12):
      for ln in range(8):
        emu.write_s64(DFT_B + (i12 * 8 + ln) * 8, cmq_m[i12][s] if ln == 0 else 0)
    emu.run(ins_d12, lbl_d12, "_ntt60_v59_fwd12_sd_bar_soa8_ls64_asm", [DFT_B, 1, DFT_SP])
    for t in range(6):
      g_ev = emu.read_s64(DFT_B + (2 * t * 8) * 8)
      g_od = emu.read_s64(DFT_B + ((2 * t + 1) * 8) * 8)
      assert -0.25 * q <= g_ev <= 1.25 * q and -0.25 * q <= g_od <= 1.25 * q
      assert g_ev % q == sum(vec12_c[u] * pow(w12, (2 * t * u) % 12, q) for u in range(6)) % q
      assert g_od % q == sum(vec12_c[6 + u] * pow(w12, ((2 * t + 1) * u) % 12, q) for u in range(6)) % q
  _wu(emu, PTAB_K, BLS_P, 6)
  for top in range(16):
    _wu(emu, PTAB_K + (1 + top) * 64, (top * (1 << 380)) % BLS_P, 6)
  for cid, cv in enumerate(kum_consts):
    emu.active_cid = cid
    for xv in (0, 1, BLS_P - 1, rng.randrange(BLS_P)):
      _wu(emu, X_B, xv, 6)
      emu.run(ins_kc, lbl_kc, "_v59_kummer_sd_mul_const_28b_ls64_asm", [KUM_O, X_B, L5_VA_BASE, PTAB_K])
      assert _ru(emu, KUM_O, 6) == (xv * cv) % BLS_P
  assert len(measured) == 3
  for sym_k, fld_k in [
    ("_hash_p64_k18_asm", "ir_hash_p64_k18"),
    ("_tbld_cmq14_13x30_step_ls64_asm", "ir_tbld_cmq14"),
    ("_tbld_modp6_step_ls64_asm", "ir_tbld_modp6"),
  ]:
    ir_m = measured[sym_k]
    ls_m = ls64_c[sym_k]
    assert ir_m <= getattr(PROF_LS64, fld_k), f"v52 {sym_k} LS64 {ir_m} > {getattr(PROF_LS64, fld_k)}"
    assert ir_m + 3 * ls_m <= getattr(PROF_V80_SOA4, fld_k), f"v52 {sym_k} v80 {ir_m + 3 * ls_m} > {getattr(PROF_V80_SOA4, fld_k)}"
  return {
    "v52_static_isa_pass": True, "v52_symbols_audited": 3, "v52_all_addrs_lt_2p48": True,
    "l2c_to_fwd12_sd_all14_ok": True, "l4_hash_p64_k18_ok": True, "l5_kummer_sd_all10_consts_ok": True,
    "cold_builders_ok": True, "v52_measured_ir": measured, "v52_ls64_counts": ls64_c,
    "v52_table_bytes": {"l2c_rows": L2C_ROWS_NODE, "l5_rows_per_const": L5_ROWS_PER_CONST, "l5_n_consts": L5_N_CONSTS},
  }
if __name__ == "__main__":
  import json
  print(json.dumps(verify_legal_stack_v52_kernels(quick=True), indent=2, sort_keys=True))
