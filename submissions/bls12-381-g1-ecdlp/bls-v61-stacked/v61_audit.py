"""Scalar ARMv8.7-A (+ls64) & v8.0-A verifier for all 78 V54-V61 symbols
(11 Wave-9 V61 symbols incl. self-contained 2-pass 1,216 B joint-comb + 9 V60 + 58 V54-V59)."""
from __future__ import annotations
import os
import random
import re
import sys
from typing import Dict, List, Tuple
_HERE = os.path.dirname(os.path.abspath(__file__))
if _HERE not in sys.path:
  sys.path.insert(0, _HERE)
from arm64_emu import ScalarArm64Emu, parse_and_audit_scalar_asm
from crt14_ntt61 import center_mod, exact_round_div
from curves_bls12 import CURVES, Fp2, Fp12
from ledger import (
  L3A_V60_BIAS, L3A_V61_MAX_AMP_DEN, L3A_V61_MAX_AMP_NUM, PROF_LS64, PROF_V80_SOA4,
  V61_P191_TBL64_BYTES_NODE,
)
from ledger_prob import (
  BLS_P, CRT14_L2CS_PRIME_SPECS, CRT14_PRIME_SPECS, HEADLINE_D, HEADLINE_K,
  HEADLINE_N1, HEADLINE_P_LEN, P191_PRIME,
)
from v61_bounds import (
  MASK64, _ru, _shoup_pair, _wu, build_selfdual_basis, make_knuth5_params,
  prove_dfull_and_v61_2m_joint_comb_zero_leakage, prove_knuth5_and_v61_p191_tbl64,
  prove_v61_24stage_interval_all16, verify_dft25_5x_peak_shifts, write_dft12_sd_spec,
  write_dft25_spec, write_gt_dft25_fwd_spec, write_inv12_gt_spec, write_r8_spec, write_r8_tw_group,
)
VA_LIMIT = 1 << 48
RED384_VA_BASE = 0x1000_0000_0000
CRT_V61_VA_BASE = 0x2000_0000_0000
P191_V61_VA_BASE = 0x5000_0000_0000
LEAF_VA_BASE = 0x6000_0000_0000
V61_ASM_FILES: Tuple[str, ...] = (
  "dft25_v61_gt_pruned_ls64.s",
  "dft25_v61_inv_6x_ls64.s",
  "crt14_p191_v61_fast_ls64.s",
  "comb_cmq_v61_ls64.s",
  "ntt60_v60_fused_ls64.s",
  "dft25_v60_fused_ls64.s",
  "ntt60_v59_r8_main_ls64.s",
  "ntt60_v59_r8_fused_ls64.s",
  "ntt60_v59_r8_clean_ls64.s",
  "dft12_v59_selfdual_ls64.s",
  "fp381_v54_v59_red_kummer_ls64.s",
  "fp381_kummer_v58_karat_ls64.s",
  "aux_pw_v80_crt59_ls64.s",
)
_V58_KARAT_ONLY = frozenset((
  "_fp381_fp2_mul_lazy_v58_asm", "_fp381_fp6_karat_sums_v58_asm",
  "_fp381_fp6_karat_combine_v58_asm", "_v58_fp2_sqr_9x_lazy12_asm",
))
_CONSOL_ONLY_V61 = frozenset((
  "_v56_ckpt_576b_copy_ls64_asm", "_v58_preeval_1728b_copy_ls64_asm", "_v59_conj_rev_copy_v80_asm",
  "_ntt61_barrett_shrink_soa8_ls64_asm", "_ntt61_shoup_scale_soa8_ls64_asm",
  "_ntt61_transpose_8x8_stp_ls64_asm",
  "_chain_hash_probe_insert_v56_asm", "_chain_hash_tag167_cmp_v56_asm", "_chain_hash_zero_heads_v56_ls64_asm",
  "_ntt60_tw_gen_fused_step_asm",
  "_ntt60_v59_dft25_inv_v80_asm", "_ntt60_v59_dft25_fwd_pruned_v80_asm",
  "_explicit_crt14_p191_v59_fast_ls64_asm", "_tbld_l3a_packq_v59_step_asm",
  "_part_comb_resp1216_v61_ls64_asm",
))
class Red384PrivateRamEmu(ScalarArm64Emu):
  def __init__(self, mem_bytes: int = 2 << 20):
    super().__init__(mem_bytes=mem_bytes)
    top_rows = ((24 * BLS_P * BLS_P) >> (384 + 352)) + 16
    self.bank_rows = [1 << 32] * 11 + [top_rows]
    self.ptrs: List[int] = []
    self.spans: List[Tuple[int, int, int]] = []
    cur = RED384_VA_BASE
    for k, n_rows in enumerate(self.bank_rows):
      sz = n_rows * 64
      self.ptrs.append(cur)
      self.spans.append((cur, sz, k))
      cur += sz
    assert cur < VA_LIMIT
  def read_u64(self, addr: int) -> int:
    if addr < 0 or addr >= VA_LIMIT:
      raise IndexError(f"VA_CAP_VIOLATION: 0x{addr:x}")
    if addr + 8 <= len(self.mem):
      return int.from_bytes(self.mem[addr: addr + 8], "little")
    for base, sz, k in self.spans:
      if base <= addr < base + sz:
        off = addr - base
        row = off >> 6
        limb = (off & 63) >> 3
        if limb >= 6:
          return 0
        val = ((row << (384 + 32 * k)) % BLS_P)
        return (val >> (64 * limb)) & MASK64
    raise IndexError(f"read_u64 OOB 0x{addr:x}")
class V61CrtP191FastEmu(ScalarArm64Emu):
  """Zero-bias signed asr L3a_v61 + biased L3a_v59 + 12x32b 64B-row Private P191-TBL64 (VA < 2^48)."""
  def __init__(self, primes: List[int], pi_s_modp: List[int], si_modq: List[int],
                 s0: int, s1: int, delta: int, mem_bytes: int = 2 << 20):
    super().__init__(mem_bytes=mem_bytes)
    self.primes = primes
    self.pi_s_modp = pi_s_modp
    self.si_modq = si_modq
    self.s0, self.s1, self.delta = s0, s1, delta
    self.l3a_ptrs_v61: List[int] = []
    self.l3a_ptrs_v59: List[int] = []
    self.l3a_spans: List[Tuple[int, int, int, int, int]] = []
    cur = CRT_V61_VA_BASE
    tot_rows = 0
    for s, q in enumerate(primes):
      cur += (1 << 34)  # t130 B-01: 16 GiB unmapped guard gap before lo span
      sz_lo = (1 << 31) * 64
      self.l3a_ptrs_v61.append(cur)
      self.l3a_ptrs_v59.append(cur)
      self.l3a_spans.append((cur, sz_lo, s, 0, 0))
      cur += sz_lo + (1 << 34)  # t130 B-01: 16 GiB unmapped guard gap between lo and hi
      tot_rows += (1 << 31)
      max_amp = (L3A_V61_MAX_AMP_NUM * q) // L3A_V61_MAX_AMP_DEN
      hi_min_s = (-max_amp) >> 31
      hi_max_s = max_amp >> 31
      n_hi = hi_max_s - hi_min_s + 1
      sz_hi = n_hi * 64
      hi_zero_ptr = cur - hi_min_s * 64
      self.l3a_ptrs_v61.append(hi_zero_ptr)
      self.l3a_ptrs_v59.append(hi_zero_ptr - (L3A_V60_BIAS >> 31) * 64)
      self.l3a_spans.append((cur, sz_hi, s, 1, hi_min_s))
      cur += sz_hi + (1 << 34)  # t130 B-01: 16 GiB unmapped guard gap after hi span
      tot_rows += n_hi
    self.total_l3a_rows = tot_rows
    self.total_l3a_bytes = tot_rows * 64
    self.p191_base = P191_V61_VA_BASE
    assert cur < self.p191_base and self.p191_base + 12 * (1 << 38) < VA_LIMIT
  def read_u64(self, addr: int) -> int:
    if addr < 0 or addr >= VA_LIMIT:
      raise IndexError(f"VA_CAP_VIOLATION: 0x{addr:x}")
    if addr + 8 <= len(self.mem):
      return int.from_bytes(self.mem[addr: addr + 8], "little")
    if self.p191_base <= addr < self.p191_base + 12 * (1 << 38):
      rel = addr - self.p191_base
      k = rel >> 38
      rem = rel & ((1 << 38) - 1)
      ck = rem >> 6
      limb = (rem & 63) >> 3
      if k == 11 and ck >= (1 << 29):
        raise IndexError(f"P191 top chunk OOB: {ck}")
      if limb >= 3:
        return 0
      if k == 0:
        tv = (self.s0 * ck + self.delta) % P191_PRIME
      elif k < 5:
        tv = (self.s0 * (ck << (32 * k))) % P191_PRIME
      elif k == 5:
        tv = (self.s0 * ((ck & ((1 << 30) - 1)) << 160) + self.s1 * (ck >> 30)) % P191_PRIME
      else:
        tv = (self.s1 * (ck << (32 * k - 190))) % P191_PRIME
      return (tv >> (64 * limb)) & MASK64
    for base, sz, s, is_hi, hi_min_s in self.l3a_spans:
      if base <= addr < base + sz:
        off = addr - base
        row_idx = off >> 6
        limb = (off & 63) >> 3
        q = self.primes[s]
        chunk = row_idx if is_hi == 0 else ((row_idx + hi_min_s) << 31)
        vq = (chunk * self.si_modq[s]) % q
        if limb < 6:
          return (((vq * self.pi_s_modp[s]) % BLS_P) >> (64 * limb)) & MASK64
        if limb == 6:
          return ((vq * (1 << 56) + q // 2) // q) & MASK64
        return 0
    raise IndexError(f"read_u64 OOB 0x{addr:x}")
def _audit_static_isa(path: str) -> Tuple[List, Dict[str, int]]:
  raw = open(path, "r", encoding="ascii").read()
  for ln in raw.splitlines():
    code = re.sub(r"(//|;).*", "", ln).strip()
    if re.search(r"\b[xw]18\b", code):
      raise AssertionError(f"Forbidden x18/w18 in {os.path.basename(path)}: {ln}")
    if code.startswith("ld64b ") or code.startswith("st64b "):
      m = re.match(r"^(?:ld64b|st64b)\s+x(\d+),\s*\[(x\d+|sp)\]$", code)
      if not m or int(m.group(1)) not in (0, 8):
        raise AssertionError(f"Illegal ls64 op/offset in {os.path.basename(path)}: {code}")
  return parse_and_audit_scalar_asm(path)
def load_v61_syms(base_dir: str | None = None) -> Dict[str, Tuple[List, Dict[str, int]]]:
  here = base_dir or _HERE
  syms: Dict[str, Tuple[List, Dict[str, int]]] = {}
  for fn in V61_ASM_FILES:
    insns, labels = _audit_static_isa(os.path.join(here, fn))
    for lb in labels:
      if fn == "aux_pw_v80_crt59_ls64.s" and lb not in _CONSOL_ONLY_V61:
        continue
      if fn == "fp381_kummer_v58_karat_ls64.s" and lb not in _V58_KARAT_ONLY:
        continue
      if lb.startswith("_"):
        if lb in syms:
          raise ValueError(f"Duplicate V61 symbol {lb}")
        syms[lb] = (insns, labels)
  return syms
def verify_v61_kernels(quick: bool = True, base_dir: str | None = None, crt_n_tests: int | None = None, mc_trials: int | None = None) -> Dict:
  here = base_dir or _HERE
  syms = load_v61_syms(here)
  assert len(syms) == 78, f"Expected 78 V54-V61 symbols, got {len(syms)}: {sorted(syms.keys())}"
  knuth_proof = prove_knuth5_and_v61_p191_tbl64()
  n_mc = mc_trials if mc_trials is not None else (400 if quick else 4000)
  dfull_v61_proof = prove_dfull_and_v61_2m_joint_comb_zero_leakage(n_mc_trials=n_mc)
  amp_proof = prove_v61_24stage_interval_all16()
  c5, q5, g5 = CRT14_PRIME_SPECS[0]   # c=325 (5x, H=5.3773x)
  c295, q295, g295 = CRT14_PRIME_SPECS[2]  # c=295 (split 6x FWD / 5x INV, H=5.9242x)
  c6, q6, g6 = CRT14_PRIME_SPECS[3]   # c=284 (6x, H=6.1536x -> dft25_5x)
  c7, q7, g7 = CRT14_PRIME_SPECS[4]   # c=279 (6x_hi, H=6.2639x -> dft25_6x)
  c8, q8, g8 = CRT14_PRIME_SPECS[13]  # c=207 (6x_hi, H=8.4426x -> dft25_6x)
  mu5 = exact_round_div(1 << 64, q5)
  w8_5, w8_5i = pow(g5, (q5 - 1) // 8, q5), pow(pow(g5, (q5 - 1) // 8, q5), -1, q5)
  w8_6, w8_6i = pow(g6, (q6 - 1) // 8, q6), pow(pow(g6, (q6 - 1) // 8, q6), -1, q6)
  q5_inv = pow(q5, -1, 1 << 64)
  emu = ScalarArm64Emu(2 << 20)
  buf, dst_b, tw, sp_addr = 0x10000, 0x30000, 0x80000, 0x90000
  rng = random.Random(2026122561)
  def _run(sym: str, args: List[int]) -> Tuple[int, int]:
    ins, lbl = syms[sym]
    ir = emu.run(ins, lbl, sym, args)
    return ir, emu.last_ls64_ops
  measured: Dict[str, Dict] = {}
  r8_rows = [
    ("5x", q5, g5, w8_5, w8_5i, "ct", False, False, False, False, PROF_LS64.ir_v59_5x_r8_ct_blk, PROF_V80_SOA4.ir_v59_5x_r8_ct_blk),
    ("5x", q5, g5, w8_5, w8_5i, "gs", True, False, False, False, PROF_LS64.ir_v59_5x_r8_gs_blk, PROF_V80_SOA4.ir_v59_5x_r8_gs_blk),
    ("5x", q5, g5, w8_5, w8_5i, "ct_untw", False, True, False, False, PROF_LS64.ir_v59_5x_r8_ct_untw_blk, PROF_V80_SOA4.ir_v59_5x_r8_ct_untw_blk),
    ("5x", q5, g5, w8_5, w8_5i, "gs_untw", True, True, False, False, PROF_LS64.ir_v59_5x_r8_gs_untw_blk, PROF_V80_SOA4.ir_v59_5x_r8_gs_untw_blk),
    ("5x", q5, g5, w8_5, w8_5i, "ct_clean", False, False, True, False, PROF_LS64.ir_v59_5x_r8_ct_clean_blk, PROF_V80_SOA4.ir_v59_5x_r8_ct_clean_blk),
    ("5x", q5, g5, w8_5, w8_5i, "gs_untw_bar", True, True, False, True, PROF_LS64.ir_v59_5x_r8_gs_untw_bar_blk, PROF_V80_SOA4.ir_v59_5x_r8_gs_untw_bar_blk),
    ("6x", q6, g6, w8_6, w8_6i, "ct", False, False, False, False, PROF_LS64.ir_v59_6x_r8_ct_blk, PROF_V80_SOA4.ir_v59_6x_r8_ct_blk),
    ("6x", q6, g6, w8_6, w8_6i, "gs", True, False, False, False, PROF_LS64.ir_v59_6x_r8_gs_blk, PROF_V80_SOA4.ir_v59_6x_r8_gs_blk),
    ("6x", q6, g6, w8_6, w8_6i, "ct_untw", False, True, False, False, PROF_LS64.ir_v59_6x_r8_ct_untw_blk, PROF_V80_SOA4.ir_v59_6x_r8_ct_untw_blk),
    ("6x", q6, g6, w8_6, w8_6i, "gs_untw", True, True, False, False, PROF_LS64.ir_v59_6x_r8_gs_untw_blk, PROF_V80_SOA4.ir_v59_6x_r8_gs_untw_blk),
    ("6x", q6, g6, w8_6, w8_6i, "ct_clean", False, False, True, False, PROF_LS64.ir_v59_6x_r8_ct_clean_blk, PROF_V80_SOA4.ir_v59_6x_r8_ct_clean_blk),
    ("6x", q6, g6, w8_6, w8_6i, "gs_untw_bar", True, True, False, True, PROF_LS64.ir_v59_6x_r8_gs_untw_bar_blk, PROF_V80_SOA4.ir_v59_6x_r8_gs_untw_bar_blk),
  ]
  for tier, q, g, w8f, w8i, kind, is_gs, is_untw, is_clean, is_bar, blk_ls, blk_v80 in r8_rows:
    sym = f"_ntt60_v59_{tier}_r8_{kind}_ls64_asm"
    write_r8_spec(emu, sp_addr, q, w8i if is_gs else w8f)
    W_test = 1 if is_untw else pow(g, 19, q)
    for b in range(2):
      write_r8_tw_group(emu, tw + b * 128, W_test, q)
    t11, l11 = _run(sym, [buf, 1, 64, tw, sp_addr, 1])
    t21, l21 = _run(sym, [buf, 2, 128, tw, sp_addr, 1])
    t12, l12 = _run(sym, [buf, 1, 64, tw, sp_addr, 2])
    assert t11 <= PROF_LS64.ir_v59_r8_pro + PROF_LS64.ir_v59_r8_grp + blk_ls
    assert t21 <= PROF_LS64.ir_v59_r8_pro + PROF_LS64.ir_v59_r8_grp + 2 * blk_ls
    assert t12 <= PROF_LS64.ir_v59_r8_pro + 2 * PROF_LS64.ir_v59_r8_grp + 2 * blk_ls
    assert t11 + 3 * l11 <= PROF_V80_SOA4.ir_v59_r8_pro + PROF_V80_SOA4.ir_v59_r8_grp + blk_v80
    assert t21 + 3 * l21 <= PROF_V80_SOA4.ir_v59_r8_pro + PROF_V80_SOA4.ir_v59_r8_grp + 2 * blk_v80
    assert t12 + 3 * l12 <= PROF_V80_SOA4.ir_v59_r8_pro + 2 * PROF_V80_SOA4.ir_v59_r8_grp + 2 * blk_v80
    amp_hi = int((1.24 if (is_gs or is_untw or is_clean) else (5.05 if tier == "5x" else 5.85)) * q)
    amp_lo = -int((0.24 if (is_gs or is_untw or is_clean) else (5.05 if tier == "5x" else 5.85)) * q)
    for W_c in (1, W_test):
      if is_untw and W_c != 1:
        continue
      write_r8_tw_group(emu, tw, W_c, q)
      for vec64 in ([q - 1] * 64, [amp_hi] * 64, [amp_lo] * 64, [amp_hi if (i & 1) == 0 else amp_lo for i in range(64)]):
        for i, v in enumerate(vec64):
          emu.write_s64(buf + 8 * i, v)
        _run(sym, [buf, 1, 64, tw, sp_addr, 1])
        for ln in range(8):
          for k in range(8):
            got = emu.read_s64(buf + (k * 8 + ln) * 8)
            if not is_gs:
              ref = sum(vec64[j * 8 + ln] * pow(W_c, j, q) * pow(w8f, j * k, q) for j in range(8)) % q
            else:
              ref = (sum(vec64[j * 8 + ln] * pow(w8i, j * k, q) for j in range(8)) * pow(W_c, k, q)) % q
            assert got % q == ref, f"R8 corner FAIL {sym}"
            if (is_gs and not is_untw) or is_bar:
              assert -0.25 * q <= got <= 1.25 * q, f"R8_GS exit OOB {sym}: {got/q:.3f}q"
            elif not is_gs and not is_untw:
              lim_ct = 5.40 if vec64[0] == q - 1 else (5.95 if tier == "6x" else 5.30)
              assert abs(got) < lim_ct * q, f"R8_CT amplitude FAIL {sym}: {got/q:.3f}q"
    measured[sym] = {"call_1x1": t11, "call_2x1": t21, "call_1x2": t12, "ls64_1x1": l11}
  d25_sp, d25gt_sp, d12_sp, i12_sp, pre_sp = sp_addr + 0x200, sp_addr + 0x1000, sp_addr + 0x800, sp_addr + 0xA00, sp_addr + 0xC00
  write_dft25_spec(emu, d25_sp, q5, g5, inv=True)
  write_gt_dft25_fwd_spec(emu, d25gt_sp, q8, g8)
  write_dft12_sd_spec(emu, d12_sp, q5, g5)
  write_inv12_gt_spec(emu, i12_sp, q5, g5)
  M_q_122 = (1 << 122) // q5
  for i, v in enumerate([q5, mu5, M_q_122, 0]):
    emu.write_s64(pre_sp + 8 * i, v)
  write_r8_spec(emu, sp_addr, q5, w8_5)
  for b in range(8):
    write_r8_tw_group(emu, tw + b * 128, pow(g5, b + 3, q5), q5)
  for sym, a1, a2, mult2, blk_ls, pro_ls, blk_v80 in [
    ("_ntt60_v61_dft25_inv_6x_soa8_ls64_asm", [buf, 1, d25_sp], [buf, 2, d25_sp], 1, PROF_LS64.ir_v61_dft25_inv_6x, PROF_LS64.ir_v61_dft25_inv_6x_pro, PROF_V80_SOA4.ir_v61_dft25_inv_6x),
    ("_ntt60_v60_pw_mont_gs_twl_tr8_ls64_asm", [dst_b, buf, buf + 0x1000, 4, sp_addr, tw, q5_inv, 64], [dst_b, buf, buf + 0x1000, 8, sp_addr, tw, q5_inv, 128], 1, PROF_LS64.ir_v60_pw_mont_gs_twl_tr8_64e, PROF_LS64.ir_v60_pw_mont_gs_twl_tr8_pro, PROF_V80_SOA4.ir_v60_pw_mont_gs_twl_tr8_64e),
    ("_ntt60_v60_pw_mont_neg_gs_twl_tr8_ls64_asm", [dst_b, buf, buf + 0x1000, 4, sp_addr, tw, q5_inv, 64], [dst_b, buf, buf + 0x1000, 8, sp_addr, tw, q5_inv, 128], 1, PROF_LS64.ir_v60_pw_mont_gs_twl_tr8_64e, PROF_LS64.ir_v60_pw_mont_gs_twl_tr8_pro, PROF_V80_SOA4.ir_v60_pw_mont_gs_twl_tr8_64e),
    ("_ntt60_v60_6x_r8_ct_twl_bar_ls64_asm", [buf, 1, sp_addr, tw], [buf, 2, sp_addr, tw], 1, PROF_LS64.ir_v60_6x_r8_ct_twl_bar_8e, PROF_LS64.ir_v59_r8_twl_pro, PROF_V80_SOA4.ir_v60_6x_r8_ct_twl_bar_8e),
    ("_ntt60_v60_5x_r8_ct_twl_bar_ls64_asm", [buf, 1, sp_addr, tw], [buf, 2, sp_addr, tw], 1, PROF_LS64.ir_v60_5x_r8_ct_twl_bar_8e, PROF_LS64.ir_v59_r8_twl_pro, PROF_V80_SOA4.ir_v60_5x_r8_ct_twl_bar_8e),
    ("_ntt60_v60_6x_r8_ct_twl_tr8_bar_ls64_asm", [dst_b, buf, 4, sp_addr, tw, 64], [dst_b, buf, 8, sp_addr, tw, 128], 1, PROF_LS64.ir_v60_6x_r8_ct_twl_tr8_bar_64e, PROF_LS64.ir_v59_r8_tr8_pro, PROF_V80_SOA4.ir_v60_6x_r8_ct_twl_tr8_bar_64e),
    ("_ntt60_v60_5x_r8_ct_twl_tr8_bar_ls64_asm", [dst_b, buf, 4, sp_addr, tw, 64], [dst_b, buf, 8, sp_addr, tw, 128], 1, PROF_LS64.ir_v60_5x_r8_ct_twl_tr8_bar_64e, PROF_LS64.ir_v59_r8_tr8_pro, PROF_V80_SOA4.ir_v60_5x_r8_ct_twl_tr8_bar_64e),
    ("_ntt60_v60_r2_ct_tw_bar_soa8_ls64_asm", [buf, 1, 64, tw, q5, mu5], [buf, 2, 128, tw, q5, mu5], 1, PROF_LS64.ir_v60_r2_ct_tw_bar_16e, PROF_LS64.ir_v60_r2_ct_tw_bar_pro, PROF_V80_SOA4.ir_v60_r2_ct_tw_bar_16e),
    ("_ntt60_v60_dft25_6x_soa8_ls64_asm", [buf, 1, d25_sp], [buf, 2, d25_sp], 1, PROF_LS64.ir_v60_dft25_6x_num, PROF_LS64.ir_v60_dft25_pro, None),
    ("_ntt60_v60_dft25_5x_soa8_ls64_asm", [buf, 1, d25_sp], [buf, 2, d25_sp], 1, PROF_LS64.ir_v60_dft25_5x_num, PROF_LS64.ir_v60_dft25_pro, None),
    ("_ntt60_v59_6x_r8_ct_tw_loc_ls64_asm", [buf, 1, sp_addr, tw], [buf, 2, sp_addr, tw], 1, PROF_LS64.ir_v59_6x_r8_ct_twl, PROF_LS64.ir_v59_r8_twl_pro, PROF_V80_SOA4.ir_v59_6x_r8_ct_twl),
    ("_ntt60_v59_6x_r8_gs_tw_loc_ls64_asm", [buf, 1, sp_addr, tw], [buf, 2, sp_addr, tw], 1, PROF_LS64.ir_v59_6x_r8_gs_twl, PROF_LS64.ir_v59_r8_twl_pro, PROF_V80_SOA4.ir_v59_6x_r8_gs_twl),
    ("_ntt60_v59_5x_r8_ct_tw_loc_ls64_asm", [buf, 1, sp_addr, tw], [buf, 2, sp_addr, tw], 1, PROF_LS64.ir_v59_5x_r8_ct_twl, PROF_LS64.ir_v59_r8_twl_pro, PROF_V80_SOA4.ir_v59_5x_r8_ct_twl),
    ("_ntt60_v59_5x_r8_gs_tw_loc_ls64_asm", [buf, 1, sp_addr, tw], [buf, 2, sp_addr, tw], 1, PROF_LS64.ir_v59_5x_r8_gs_twl, PROF_LS64.ir_v59_r8_twl_pro, PROF_V80_SOA4.ir_v59_5x_r8_gs_twl),
    ("_ntt60_v59_6x_r8_ct_tw_loc_tr8_ls64_asm", [dst_b, buf, 1, sp_addr, tw, 64], [dst_b, buf, 4, sp_addr, tw, 64], 4, PROF_LS64.ir_v59_6x_r8_ct_twl_tr8 // 4, PROF_LS64.ir_v59_r8_tr8_pro, PROF_V80_SOA4.ir_v59_6x_r8_ct_twl_tr8 // 4),
    ("_ntt60_v59_5x_r8_ct_tw_loc_tr8_ls64_asm", [dst_b, buf, 1, sp_addr, tw, 64], [dst_b, buf, 4, sp_addr, tw, 64], 4, PROF_LS64.ir_v59_5x_r8_ct_twl_tr8 // 4, PROF_LS64.ir_v59_r8_tr8_pro, PROF_V80_SOA4.ir_v59_5x_r8_ct_twl_tr8 // 4),
    ("_ntt60_v59_6x_r8_gs_tw_loc_tr8_ls64_asm", [dst_b, buf, 1, sp_addr, tw, 64], [dst_b, buf, 4, sp_addr, tw, 64], 4, PROF_LS64.ir_v59_6x_r8_gs_twl_tr8 // 4, PROF_LS64.ir_v59_r8_tr8_pro, PROF_V80_SOA4.ir_v59_6x_r8_gs_twl_tr8 // 4),
    ("_ntt60_v59_5x_r8_gs_tw_loc_tr8_ls64_asm", [dst_b, buf, 1, sp_addr, tw, 64], [dst_b, buf, 4, sp_addr, tw, 64], 4, PROF_LS64.ir_v59_5x_r8_gs_twl_tr8 // 4, PROF_LS64.ir_v59_r8_tr8_pro, PROF_V80_SOA4.ir_v59_5x_r8_gs_twl_tr8 // 4),
    ("_ntt60_v59_pw_mont_r8_gs_twl_ls64_asm", [dst_b, buf, buf + 0x1000, 1, sp_addr, tw, q5_inv], [dst_b, buf, buf + 0x1000, 2, sp_addr, tw, q5_inv], 1, PROF_LS64.ir_v59_pw_mont_r8_gs_twl, PROF_LS64.ir_v59_pw_mont_pro, PROF_V80_SOA4.ir_v59_pw_mont_r8_gs_twl),
    ("_ntt60_v59_pw_mont_neg_r8_gs_twl_ls64_asm", [dst_b, buf, buf + 0x1000, 1, sp_addr, tw, q5_inv], [dst_b, buf, buf + 0x1000, 2, sp_addr, tw, q5_inv], 1, PROF_LS64.ir_v59_pw_mont_r8_gs_twl, PROF_LS64.ir_v59_pw_mont_pro, PROF_V80_SOA4.ir_v59_pw_mont_r8_gs_twl),
    ("_ntt60_v59_pw_shoup_r8_gs_tw_loc_ls64_asm", [dst_b, buf, buf + 0x1000, buf + 0x2000, 1, sp_addr, tw], [dst_b, buf, buf + 0x1000, buf + 0x2000, 2, sp_addr, tw], 1, 108, 29, 132),
    ("_ntt60_v59_shoup_precomp_soa8_ls64_asm", [dst_b, dst_b + 0x1000, buf, 1, pre_sp], [dst_b, dst_b + 0x1000, buf, 2, pre_sp], 1, 81, 21, 90),
    ("_ntt60_v59_r2_ct_tw_clean_soa8_ls64_asm", [buf, 1, 64, tw, q5], [buf, 2, 128, tw, q5], 1, 48, 17, 60),
    ("_ntt60_v59_r2_untw_soa8_ls64_asm", [buf, 1, 64], [buf, 2, 128], 1, PROF_LS64.ir_v59_r2_untw_16e, PROF_LS64.ir_v59_r2_untw_pro, PROF_V80_SOA4.ir_v59_r2_untw_16e),
    ("_ntt60_v59_fold_cyc_soa8_ls64_asm", [dst_b, buf, buf + 0x1000, 1, q5, mu5], [dst_b, buf, buf + 0x1000, 2, q5, mu5], 1, PROF_LS64.ir_v59_fold_cyc_8e, PROF_LS64.ir_v59_fold_cyc_pro, PROF_V80_SOA4.ir_v59_fold_cyc_8e),
    ("_ntt60_v59_dft25_inv_v80_asm", [buf, 1, d25_sp], [buf, 2, d25_sp], 1, PROF_V80_SOA4.ir_v60_dft25_6x_num, PROF_V80_SOA4.ir_v60_dft25_pro, PROF_V80_SOA4.ir_v60_dft25_5x_num),
    ("_ntt60_v59_dft25_fwd_pruned_v80_asm", [buf, 1, d25_sp], [buf, 2, d25_sp], 1, 703, PROF_V80_SOA4.ir_v60_dft25_pro, 703),
    ("_ntt60_v59_fwd12_sd_soa8_ls64_asm", [buf, 1, d12_sp], [buf, 2, d12_sp], 1, 772, PROF_LS64.ir_v59_fwd12_sd_bar_pro, None),
    ("_ntt60_v59_fwd12_sd_bar_soa8_ls64_asm", [buf, 1, d12_sp], [buf, 2, d12_sp], 1, PROF_LS64.ir_v59_fwd12_sd_bar_num, PROF_LS64.ir_v59_fwd12_sd_bar_pro, None),
    ("_ntt60_v59_inv12_gt_soa8_ls64_asm", [buf, 1, i12_sp], [buf, 2, i12_sp], 1, PROF_LS64.ir_v59_inv12_gt_num, PROF_LS64.ir_v59_inv12_gt_pro, None),
    ("_ntt60_v59_fwd12_sd_v80_asm", [buf, 1, d12_sp], [buf, 2, d12_sp], 1, PROF_V80_SOA4.ir_v59_fwd12_sd_bar_num, PROF_V80_SOA4.ir_v59_fwd12_sd_bar_pro, PROF_V80_SOA4.ir_v59_fwd12_sd_bar_num),
    ("_ntt60_v59_inv12_gt_v80_asm", [buf, 1, i12_sp], [buf, 2, i12_sp], 1, PROF_V80_SOA4.ir_v59_inv12_gt_num, PROF_V80_SOA4.ir_v59_inv12_gt_pro, PROF_V80_SOA4.ir_v59_inv12_gt_num),
    ("_ntt61_shoup_scale_soa8_ls64_asm", [buf, 1, 1, mu5, q5], [buf, 2, 1, mu5, q5], 1, 29, 7, 35),
    ("_ntt61_transpose_8x8_stp_ls64_asm", [dst_b, buf, 64, 64, 1], [dst_b, buf, 64, 128, 2], 1, PROF_LS64.ir_v56_transp8x8_stp_per64, PROF_LS64.ir_v56_transp8x8_stp_pro, PROF_V80_SOA4.ir_v56_transp8x8_stp_per64),
  ]:
    t1, ls1 = _run(sym, a1)
    t2, ls2 = _run(sym, a2)
    n2 = 4 if mult2 == 4 else 2
    assert t1 <= pro_ls + blk_ls, f"{sym} call(1) {t1} > {pro_ls + blk_ls}"
    assert t2 <= pro_ls + n2 * blk_ls, f"{sym} call({n2}) {t2} > {pro_ls + n2 * blk_ls}"
    if blk_v80 is not None:
      assert t1 + 3 * ls1 <= pro_ls + blk_v80, f"{sym} v80 call(1) {t1 + 3 * ls1} > {pro_ls + blk_v80}"
      assert t2 + 3 * ls2 <= pro_ls + n2 * blk_v80, f"{sym} v80 call({n2}) {t2 + 3 * ls2} > {pro_ls + n2 * blk_v80}"
    measured[sym] = {"call_1": t1, "call_n": t2, "ls64_1": ls1}
  for sym_gt, b12_ls, b13_ls, b12_v80, b13_v80 in (
    ("_ntt60_v61_dft25_fwd_gt_6x_soa8_ls64_asm", PROF_LS64.ir_v61_dft25_gt12_6x, PROF_LS64.ir_v61_dft25_gt13_6x, PROF_V80_SOA4.ir_v61_dft25_gt12_6x, PROF_V80_SOA4.ir_v61_dft25_gt13_6x),
    ("_ntt60_v61_dft25_fwd_gt_5x_soa8_ls64_asm", PROF_LS64.ir_v61_dft25_gt12_5x, PROF_LS64.ir_v61_dft25_gt13_5x, PROF_V80_SOA4.ir_v61_dft25_gt12_5x, PROF_V80_SOA4.ir_v61_dft25_gt13_5x),
  ):
    t12_1, l12_1 = _run(sym_gt, [dst_b, buf, 1, d25gt_sp, 7, 2, 2])
    t12_2, l12_2 = _run(sym_gt, [dst_b, buf, 2, d25gt_sp, 7, 2, 2])
    t13_1, l13_1 = _run(sym_gt, [dst_b, buf, 1, d25gt_sp, 7, 2, 3])
    t13_2, l13_2 = _run(sym_gt, [dst_b, buf, 2, d25gt_sp, 7, 2, 3])
    pro_gt = PROF_LS64.ir_v61_dft25_gt_pro
    assert t12_1 <= pro_gt + b12_ls and t12_2 <= pro_gt + 2 * b12_ls
    assert t13_1 <= pro_gt + b13_ls and t13_2 <= pro_gt + 2 * b13_ls
    assert t12_1 + 3 * l12_1 <= pro_gt + b12_v80 and t12_2 + 3 * l12_2 <= pro_gt + 2 * b12_v80
    assert t13_1 + 3 * l13_1 <= pro_gt + b13_v80 and t13_2 + 3 * l13_2 <= pro_gt + 2 * b13_v80
    measured[sym_gt] = {"gt12_call1": t12_1, "gt12_per200": t12_2 - t12_1, "gt13_per200": t13_2 - t13_1, "ls64_12": l12_1, "ls64_13": l13_1}
  rj_test_list = (0, 1, 2, 3, 4, 19) if quick else tuple(range(25))
  gt_primes = ((q5, g5, "5x"), (q6, g6, "5x"), (q7, g7, "6x")) if quick else ((q5, g5, "5x"), (q295, g295, "5x"), (q6, g6, "5x"), (q7, g7, "6x"), (q8, g8, "6x"))
  for q, g, d25_t in gt_primes:
    write_gt_dft25_fwd_spec(emu, d25gt_sp, q, g)
    w25 = pow(g, (q - 1) // 25, q)
    w25t = pow(w25, 14, q)
    sym_gt = f"_ntt60_v61_dft25_fwd_gt_{d25_t}_soa8_ls64_asm"
    for k_lim, n3 in ((12, 2), (13, 3)):
      for rj in rj_test_list:
        if rj == 0: xs = [int(1.12 * q) if (i // 8) < k_lim else 0 for i in range(200)]
        elif rj == 1: xs = [-int(0.12 * q) if (i // 8) < k_lim else 0 for i in range(200)]
        elif rj == 2: xs = [(int(1.12 * q) if ((i // 8 + i) & 1) == 0 else -int(0.12 * q)) if (i // 8) < k_lim else 0 for i in range(200)]
        else: xs = [rng.randrange(-q // 8, (9 * q) // 8) if (i // 8) < k_lim else 0 for i in range(200)]
        for i in range(200): emu.write_s64(buf + 8 * i, xs[i]); emu.write_s64(dst_b + 8 * i, 0x1234567)
        _run(sym_gt, [dst_b, buf, 1, d25gt_sp, rj, rj % 5, n3])
        for ln in (0, 7) if quick and rj > 4 else range(8):
          for fr in range(5):
            for fq in range(5):
              f = 5 * fq + fr
              ref = (sum(xs[k * 8 + ln] * pow(w25t, k * f, q) for k in range(k_lim)) * pow(w25, (rj * f) % 25, q)) % q
              got = emu.read_s64(dst_b + ((5 * fr + fq) * 8 + ln) * 8)
              assert abs(got) <= 1.15 * q and got % q == ref, f"V61 GT-DFT25 FAIL d25={d25_t} rj={rj} n={k_lim}"
    if d25_t == "6x":
      write_dft25_spec(emu, d25_sp, q, g, inv=True)
      w25i = pow(w25, -1, q)
      for tr_i in range(4 if quick else 16):
        if tr_i == 0: xs = [int(1.15 * q)] * 200
        elif tr_i == 1: xs = [-int(0.15 * q)] * 200
        elif tr_i == 2: xs = [int((1.15 if ((i // 8 + i) & 1) == 0 else -0.15) * q) for i in range(200)]
        else: xs = [rng.randrange(-q // 6, (7 * q) // 6) for _ in range(200)]
        for i in range(200): emu.write_s64(dst_b + 8 * i, xs[i])
        _run("_ntt60_v61_dft25_inv_6x_soa8_ls64_asm", [dst_b, 1, d25_sp])
        for ln in range(8):
          for k1 in range(5):
            for k2 in range(5):
              kn = 5 * k2 + k1
              ref = sum(xs[j * 8 + ln] * pow(w25i, j * kn, q) for j in range(25)) % q
              got = emu.read_s64(dst_b + ((5 * k1 + k2) * 8 + ln) * 8)
              assert -0.25 * q <= got <= 1.25 * q and got % q == ref, f"V61 DFT25-INV-6X FAIL tr={tr_i}"
  for q, g, tier, d25_t in ((q5, g5, "5x", "5x"), (q6, g6, "6x", "5x"), (q8, g8, "6x", "6x")):
    mu = exact_round_div(1 << 64, q)
    q_inv = pow(q, -1, 1 << 64)
    inv2_64 = pow(1 << 64, -1, q)
    w8 = pow(g, (q - 1) // 8, q); w8i = pow(w8, -1, q)
    W = pow(g, 23, q); Wi = pow(W, -1, q)
    write_r8_spec(emu, sp_addr, q, w8)
    sp_i = sp_addr + 0x100
    write_r8_spec(emu, sp_i, q, w8i)
    for bi in range(8):
      write_r8_tw_group(emu, tw + bi * 128, pow(W, bi + 1, q), q)
      write_r8_tw_group(emu, tw + 0x800 + bi * 128, pow(Wi, bi + 1, q), q)
    in_bnd = 4.78 if tier == "5x" else 5.91
    for neg_f, pw_sym in [(False, "_ntt60_v60_pw_mont_gs_twl_tr8_ls64_asm"), (True, "_ntt60_v60_pw_mont_neg_gs_twl_tr8_ls64_asm")]:
      a_in = [int((in_bnd if (i & 1) == 0 else -in_bnd) * q) for i in range(64)]
      b_in = [rng.randint(-int(in_bnd * q), int(in_bnd * q)) for _ in range(64)]
      for i in range(64):
        emu.write_s64(buf + 8 * i, a_in[i]); emu.write_s64(buf + 0x1000 + 8 * i, b_in[i])
      _run(f"_ntt60_v60_{tier}_r8_ct_twl_bar_ls64_asm", [buf, 8, sp_addr, tw])
      _run(f"_ntt60_v60_{tier}_r8_ct_twl_bar_ls64_asm", [buf + 0x1000, 8, sp_addr, tw])
      a_raw = [emu.read_s64(buf + 8 * i) for i in range(64)]
      b_raw = [emu.read_s64(buf + 0x1000 + 8 * i) for i in range(64)]
      assert max(abs(v) for v in a_raw + b_raw) <= int(1.12 * q)
      _run(pw_sym, [dst_b, buf, buf + 0x1000, 4, sp_i, tw + 0x800, q_inv, 64])
      for r in range(8):
        prod = [((-a_raw[r * 8 + k] * b_raw[r * 8 + k] if neg_f else a_raw[r * 8 + k] * b_raw[r * 8 + k]) * inv2_64) % q for k in range(8)]
        Wi_r = pow(Wi, r + 1, q)
        for k in range(8):
          ref = (sum(prod[j] * pow(w8i, j * k, q) for j in range(8)) * pow(Wi_r, k, q)) % q
          got = emu.read_s64(dst_b + (k * 8 + r) * 8)
          assert -0.25 * q <= got <= 1.25 * q and got % q == ref
    a_in = [int((in_bnd if (i & 1) == 0 else -in_bnd) * q) for i in range(64)]
    for i in range(64): emu.write_s64(buf + 8 * i, a_in[i])
    _run(f"_ntt60_v60_{tier}_r8_ct_twl_tr8_bar_ls64_asm", [dst_b, buf, 4, sp_addr, tw, 64])
    for r in range(8):
      W_r = pow(W, r + 1, q)
      tw_in = [(a_in[r * 8 + j] * pow(W_r, j, q)) % q for j in range(8)]
      for k in range(8):
        got = emu.read_s64(dst_b + (k * 8 + r) * 8)
        assert -0.15 * q <= got <= 1.15 * q and got % q == sum(tw_in[j] * pow(w8, j * k, q) for j in range(8)) % q
    wc, wp = _shoup_pair(W, q)
    emu.write_s64(tw + 0x1000, wc); emu.write_s64(tw + 0x1008, wp)
    xs16 = [int((in_bnd if (i & 1) == 0 else -in_bnd) * q) for i in range(16)]
    for i, v in enumerate(xs16): emu.write_s64(buf + 8 * i, v)
    _run("_ntt60_v60_r2_ct_tw_bar_soa8_ls64_asm", [buf, 1, 64, tw + 0x1000, q, mu])
    for i in range(8):
      g0, g1 = emu.read_s64(buf + 8 * i), emu.read_s64(buf + 64 + 8 * i)
      assert abs(g0) <= 2.48 * q and abs(g1) <= 2.48 * q
      assert g0 % q == (xs16[i] + xs16[i + 8] * W) % q and g1 % q == (xs16[i] - xs16[i + 8] * W) % q
    lo_u, hi_u = -int(0.25 * q), int(1.25 * q)
    for is_inv in (True, False):
      write_dft25_spec(emu, d25_sp, q, g, inv=is_inv)
      w25 = pow(g, (q - 1) // 25, q)
      if is_inv: w25 = pow(w25, -1, q)
      vals = [[rng.randint(lo_u, hi_u) if ln == 0 else (hi_u if ln == 1 else (lo_u if ln == 2 else (hi_u if ((j + ln) & 1) == 0 else lo_u))) for ln in range(8)] for j in range(25)]
      for j in range(25):
        for ln in range(8): emu.write_s64(buf + (j * 8 + ln) * 8, vals[j][ln])
      _run(f"_ntt60_v60_dft25_{d25_t}_soa8_ls64_asm", [buf, 1, d25_sp])
      for ln in range(8):
        xs = [vals[j][ln] % q for j in range(25)]
        for k1 in range(5):
          for k2 in range(5):
            gs = emu.read_s64(buf + ((5 * k1 + k2) * 8 + ln) * 8)
            assert -0.25 * q <= gs <= 1.25 * q
            assert gs % q == sum(xs[j] * pow(w25, (j * (5 * k2 + k1)) % 25, q) for j in range(25)) % q
      xs_v8 = [0 if ((not is_inv) and j >= 13) else vals[j][0] for j in range(25)]
      for j, v in enumerate(xs_v8): emu.write_s64(buf + 8 * j, v)
      _run("_ntt60_v59_dft25_inv_v80_asm" if is_inv else "_ntt60_v59_dft25_fwd_pruned_v80_asm", [buf, 1, d25_sp])
      for k1 in range(5):
        for k2 in range(5):
          gs = emu.read_s64(buf + 8 * (5 * k1 + k2))
          assert -0.25 * q <= gs <= 1.25 * q and gs % q == sum(xs_v8[j] * pow(w25, (j * (5 * k2 + k1)) % 25, q) for j in range(25)) % q
    write_dft12_sd_spec(emu, d12_sp, q, g); write_inv12_gt_spec(emu, i12_sp, q, g)
    w12 = pow(g, (q - 1) // 12, q); w12i = pow(w12, -1, q)
    x96 = [hi_u if (i % 3 == 0) else (lo_u if (i % 3 == 1) else rng.randint(lo_u, hi_u)) for i in range(96)]
    for fn12, lim12 in (("_ntt60_v59_fwd12_sd_soa8_ls64_asm", 4.0), ("_ntt60_v59_fwd12_sd_bar_soa8_ls64_asm", 1.25)):
      for i, v in enumerate(x96): emu.write_s64(buf + 8 * i, v)
      _run(fn12, [buf, 1, d12_sp])
      for ln in range(8):
        ap = [x96[u * 8 + ln] for u in range(6)]; am = [x96[(6 + u) * 8 + ln] for u in range(6)]
        for t in range(6):
          ge, go = emu.read_s64(buf + (2 * t * 8 + ln) * 8), emu.read_s64(buf + ((2 * t + 1) * 8 + ln) * 8)
          assert abs(ge) <= lim12 * q and abs(go) <= lim12 * q
          assert ge % q == sum(ap[u] * pow(w12, (2 * t * u) % 12, q) for u in range(6)) % q
          assert go % q == sum(am[u] * pow(w12, ((2 * t + 1) * u) % 12, q) for u in range(6)) % q
    for i, v in enumerate(x96): emu.write_s64(buf + 8 * i, v)
    _run("_ntt60_v59_inv12_gt_soa8_ls64_asm", [buf, 1, i12_sp])
    l3a_lim_q = L3A_V61_MAX_AMP_NUM / float(L3A_V61_MAX_AMP_DEN)
    for ln in range(8):
      X12 = [x96[k * 8 + ln] for k in range(12)]
      for n in range(12):
        gs = emu.read_s64(buf + (n * 8 + ln) * 8)
        assert abs(gs) < l3a_lim_q * q and gs % q == sum(X12[k] * pow(w12i, n * k, q) for k in range(12)) % q
    x12 = [x96[u * 8] for u in range(12)]
    for i, v in enumerate(x12): emu.write_s64(buf + 8 * i, v)
    _run("_ntt60_v59_inv12_gt_v80_asm", [buf, 1, i12_sp])
    for n in range(12):
      gs = emu.read_s64(buf + 8 * n)
      assert abs(gs) < l3a_lim_q * q and gs % q == sum(x12[k] * pow(w12i, n * k, q) for k in range(12)) % q
  pk_mon = verify_dft25_5x_peak_shifts(syms, q5, g5)
  for r in range(8):
    for c in range(16): emu.write_u64(buf + (r * 16 + c) * 8, 0x1000 + r * 31 + c)
  _run("_ntt61_transpose_8x8_stp_ls64_asm", [dst_b, buf, 128, 64, 2])
  for r in range(8):
    for c in range(16): assert emu.read_u64(dst_b + (c * 8 + r) * 8) == 0x1000 + r * 31 + c
  sc_v = pow(g5, 17, q5); sc_c, sc_p = _shoup_pair(sc_v, q5)
  x8_s = [rng.randint(-int(1.2 * q5), int(1.2 * q5)) for _ in range(8)]
  for i, v in enumerate(x8_s): emu.write_s64(buf + 8 * i, v)
  _run("_ntt61_shoup_scale_soa8_ls64_asm", [buf, 1, sc_c, sc_p, q5])
  for i in range(8): assert emu.read_s64(buf + 8 * i) % q5 == (x8_s[i] * sc_v) % q5
  fa8 = [rng.randint(-int(1.8 * q5), int(1.8 * q5)) for _ in range(8)]
  fb8 = [rng.randint(-int(1.8 * q5), int(1.8 * q5)) for _ in range(8)]
  for i in range(8): emu.write_s64(buf + 8 * i, fa8[i]); emu.write_s64(buf + 0x1000 + 8 * i, fb8[i])
  _run("_ntt60_v59_fold_cyc_soa8_ls64_asm", [dst_b, buf, buf + 0x1000, 1, q5, mu5])
  for i in range(8):
    fg = emu.read_s64(dst_b + 8 * i)
    assert fg % q5 == (fa8[i] + fb8[i]) % q5 and abs(fg) <= int(1.06 * q5)
  src_r, dst_k, bin_p, out_b, hist_a = 0x100000, 0x120000, 0x121000, 0x140000, 0x130000
  test_bkts = (0, 1, 17, 511, 1024, 2047, 2048, 2049, 2500, 3071, 3500, 3840, 4092, 4093, 4094, 4095)
  for bi in range(4096):
    emu.write_u64(bin_p + 8 * bi, out_b + 16 * 4096)
    emu.write_u64(hist_a + 8 * bi, 0)
  bkt_list_1216 = (0, 1, 17, 511, 1024, 2047, 2048, 2049, 2500, 3071, 3500, 3840, 4092, 4093, 4094, 4095)
  for i, bk in enumerate(bkt_list_1216):
    emu.write_u64(bin_p + 8 * bk, out_b + i * 4096)
    emu.write_u64(src_r + i * 1216, bk | ((i + 1) << 12))  # 64 B header word 0 = routing key
    for w in range(1, 152):
      emu.write_u64(src_r + i * 1216 + 8 * w, (i << 32) | w)
  ir_p1216, ls_p1216 = _run("_part_comb_resp1216_v61_ls64_asm", [src_r, hist_a, bin_p, 16])
  for i, bk in enumerate(bkt_list_1216):
    assert emu.read_u64(hist_a + 8 * bk) == 1, f"t130 M-01 histogram mismatch on bucket {bk}"
    assert emu.read_u64(out_b + i * 4096) == (bk | ((i + 1) << 12))
    for w in range(1, 152):
      assert emu.read_u64(out_b + i * 4096 + 8 * w) == ((i << 32) | w)
  assert sum(emu.read_u64(hist_a + 8 * bi) for bi in range(4096)) == 16
  assert PROF_LS64.comb_joint_elem_bytes >= 1216
  assert ir_p1216 / 16.0 <= PROF_LS64.ir_v61_part_comb_resp1216, f"resp1216 LS64 {ir_p1216/16.0} > {PROF_LS64.ir_v61_part_comb_resp1216}"
  assert (ir_p1216 + 3 * ls_p1216) / 16.0 <= PROF_V80_SOA4.ir_v61_part_comb_resp1216, f"resp1216 v80 {(ir_p1216+3*ls_p1216)/16.0} > {PROF_V80_SOA4.ir_v61_part_comb_resp1216}"
  measured["_part_comb_resp1216_v61_ls64_asm"] = {"call_16": ir_p1216, "per_rec_ci16": round(ir_p1216 / 16.0, 3), "ls64_16": ls_p1216}
  for bi in range(4096): emu.write_u64(bin_p + 8 * bi, out_b + 16 * 4096)
  for i, bk in enumerate(test_bkts):
    emu.write_u64(bin_p + 8 * bk, out_b + i * 4096)
    emu.write_u64(dst_k + 8 * i, bk | ((i + 1) << 12))
    for w in range(144): emu.write_u64(src_r + i * 1152 + 8 * w, (i << 32) | w)
  ir_p16, ls_p16 = _run("_part_comb_resp1152_v61_ls64_asm", [src_r, dst_k, bin_p, 16])
  for i in range(16):
    for w in range(144): assert emu.read_u64(out_b + i * 4096 + 8 * w) == ((i << 32) | w)
  measured["_part_comb_resp1152_v61_ls64_asm"] = {"call_16": ir_p16, "per_rec_ci16": round(ir_p16 / 16.0, 3), "ls64_16": ls_p16}
  p = BLS_P
  l2_arr, l2_out = 0x160000, 0x170000
  n_l2 = 64 if quick else 256
  l2_vals = [0, 1, (p - 1) // 2, (p + 1) // 2, p - 1] + [rng.randrange(p) for _ in range(n_l2 - 5)]
  true_sq_sum = 0
  for i, xv in enumerate(l2_vals):
    _wu(emu, l2_arr + i * 48, xv, 6)
    xc = xv - p if xv > (p - 1) // 2 else xv
    true_sq_sum += xc * xc
  hp_top = ((p - 1) // 2) >> 352
  p_top = (p >> 352) + 1
  ir_l2_n, ls_l2_n = _run("_v61_l2_norm_cert_asm", [l2_arr, n_l2, hp_top, p_top, l2_out])
  ir_l2_16, ls_l2_16 = _run("_v61_l2_norm_cert_asm", [l2_arr, 16, hp_top, p_top, l2_out])
  assert ls_l2_n == 0 and ls_l2_16 == 0
  l2_per_e = (ir_l2_n - ir_l2_16) // (n_l2 - 16)
  assert l2_per_e <= PROF_LS64.ir_v61_l2_norm_cert and l2_per_e <= PROF_V80_SOA4.ir_v61_l2_norm_cert
  _run("_v61_l2_norm_cert_asm", [l2_arr, n_l2, hp_top, p_top, l2_out])
  got_acc = emu.read_u64(l2_out) | (emu.read_u64(l2_out + 8) << 64)
  ub_sq = got_acc << 704
  assert ub_sq >= true_sq_sum and (ub_sq / true_sq_sum) <= 1.0001, "L2 online cert UB violation!"
  pos_v = (p - 1) // 2
  for i in range(16):
    _wu(emu, l2_arr + i * 48, pos_v, 6)
  _run("_v61_l2_norm_cert_asm", [l2_arr, 16, hp_top, p_top, l2_out])
  pos_ub = (emu.read_u64(l2_out) | (emu.read_u64(l2_out + 8) << 64)) << 704
  assert pos_ub >= 16 * pos_v * pos_v, "L2 online cert positive-corner UB violation (missing +1)!"
  measured["_v61_l2_norm_cert_asm"] = {"per_elem": l2_per_e, "ls64": 0, "ub_ratio": round(ub_sq / true_sq_sum, 9)}
  recs_a, heads_a, pool_a, nxt_a, match_a, mcnt_a = 0x10000, 0x20000, 0x30000, 0x40000, 0x50000, 0x60000
  ir_z32, ls_z32 = _run("_chain_hash_zero_heads_v56_ls64_asm", [heads_a, 32])
  assert ir_z32 / 32.0 <= PROF_LS64.ir_v56_ch_zero_per64B and (ir_z32 + 3 * ls_z32) / 32.0 <= PROF_V80_SOA4.ir_v56_ch_zero_per64B
  NODE_CONST = 0xabcdef123456
  def _wrec(te, addr, bkt, qtag, tag_hi39=0x12345, live=1, idx89=7):
    te.write_u64(addr, NODE_CONST | ((bkt & 0xFFFF) << 48))
    te.write_u64(addr + 8, (bkt >> 16) | ((qtag & ((1 << 22) - 1)) << 42))
    te.write_u64(addr + 16, (tag_hi39 & ((1 << 39) - 1)) | ((idx89 & ((1 << 25) - 1)) << 39))
    te.write_u64(addr + 24, ((live & 1) << 63) | (idx89 >> 25))
  _run("_chain_hash_zero_heads_v56_ls64_asm", [heads_a, 64])
  for i in range(16): _wrec(emu, recs_a + 32 * i, i, i + 1)
  emu.write_u64(nxt_a, 1); emu.write_u64(mcnt_a, 0)
  ir_d16, ls_d16 = _run("_chain_hash_probe_insert_v56_asm", [recs_a, 16, heads_a, pool_a, nxt_a, match_a, mcnt_a, 127])
  assert ls_d16 == 0 and ir_d16 / 16.0 <= PROF_LS64.ir_v56_ch_base
  _run("_chain_hash_zero_heads_v56_ls64_asm", [heads_a, 64])
  for i in range(16): _wrec(emu, recs_a + 32 * i, 5, i + 1)
  emu.write_u64(nxt_a, 1); emu.write_u64(mcnt_a, 0)
  ir_s16, ls_s16 = _run("_chain_hash_probe_insert_v56_asm", [recs_a, 16, heads_a, pool_a, nxt_a, match_a, mcnt_a, 127])
  assert ls_s16 == 0 and ir_s16 <= 16 * PROF_LS64.ir_v56_ch_base + 120 * PROF_LS64.ir_v56_ch_walk
  _run("_chain_hash_zero_heads_v56_ls64_asm", [heads_a, 64])
  for i in range(8): _wrec(emu, recs_a + 32 * i, (i * 13 + 5) & 127, 0x111111 + i, tag_hi39=0x777 + i, live=1)
  _wrec(emu, recs_a + 32 * 8, 5, 0x111111, tag_hi39=0x777, live=0)
  for wi in range(4): emu.write_u64(recs_a + 32 * 9 + 8 * wi, emu.read_u64(recs_a + 32 * 2 + 8 * wi))
  emu.write_u64(nxt_a, 1); emu.write_u64(mcnt_a, 0)
  _run("_chain_hash_probe_insert_v56_asm", [recs_a, 10, heads_a, pool_a, nxt_a, match_a, mcnt_a, 127])
  assert sum(1 for b in range(128) if emu.read_u64(heads_a + 8 * b) != 0) == 8
  assert [(emu.read_u64(match_a + 16 * i), emu.read_u64(match_a + 16 * i + 8)) for i in range(emu.read_u64(mcnt_a))] == [(3, 10)]
  ir_cmp, ls_cmp = _run("_chain_hash_tag167_cmp_v56_asm", [recs_a, 3, 10])
  assert emu.regs[0] == 1 and ls_cmp == 0 and ir_cmp <= PROF_LS64.ir_v56_ch_tag167_verify
  emu.write_u64(recs_a + 32 * 9 + 16, emu.read_u64(recs_a + 32 * 2 + 16) ^ (1 << 38))
  _run("_chain_hash_tag167_cmp_v56_asm", [recs_a, 3, 10]); assert emu.regs[0] == 0
  emu.write_u64(recs_a + 32 * 9 + 16, emu.read_u64(recs_a + 32 * 2 + 16) ^ (1 << 39))
  _run("_chain_hash_tag167_cmp_v56_asm", [recs_a, 3, 10]); assert emu.regs[0] == 1
  class _Ch42Emu(ScalarArm64Emu):
    def __init__(self):
      super().__init__(mem_bytes=2 << 20); self.sparse = {}
    def read_u64(self, addr):
      if addr < 0 or addr >= VA_LIMIT: raise IndexError(f"VA_CAP_VIOLATION: 0x{addr:x}")
      return int.from_bytes(self.mem[addr: addr + 8], "little") if addr + 8 <= len(self.mem) else self.sparse.get(addr, 0)
    def write_u64(self, addr, val):
      if addr < 0 or addr >= VA_LIMIT: raise IndexError(f"VA_CAP_VIOLATION: 0x{addr:x}")
      if addr + 8 <= len(self.mem): self.mem[addr: addr + 8] = (val & MASK64).to_bytes(8, "little")
      else: self.sparse[addr] = val & MASK64
  e42 = _Ch42Emu()
  e42.run(*syms["_chain_hash_zero_heads_v56_ls64_asm"], "_chain_hash_zero_heads_v56_ls64_asm", [heads_a, 16])
  for i in range(3): _wrec(e42, recs_a + 32 * i, 5, 0x1ABCDE, live=1)
  base42 = (1 << 41) + 5
  e42.write_u64(nxt_a, base42); e42.write_u64(mcnt_a, 0)
  e42.run(*syms["_chain_hash_probe_insert_v56_asm"], "_chain_hash_probe_insert_v56_asm", [recs_a, 3, heads_a, pool_a, nxt_a, match_a, mcnt_a, 127])
  assert [(e42.read_u64(match_a + 16 * i), e42.read_u64(match_a + 16 * i + 8)) for i in range(e42.read_u64(mcnt_a))] == [(base42, base42 + 1), (base42 + 1, base42 + 2), (base42, base42 + 2)]
  measured["_chain_hash_probe_insert_v56_asm"] = {"base_ci16": ir_d16 / 16.0, "ls64": 0}
  measured["_chain_hash_tag167_cmp_v56_asm"] = {"ir": ir_cmp, "ls64": 0}
  measured["_chain_hash_zero_heads_v56_ls64_asm"] = {"per64B_ci32": ir_z32 / 32.0}
  ck_src, ck_dst = 0x70000, 0x72000
  for i in range(1728 // 8):
    emu.write_u64(ck_src + 8 * i, 0xCAFE000000000000 | i); emu.write_u64(ck_dst + 8 * i, 0)
  ir_ck576, ls_ck576 = _run("_v56_ckpt_576b_copy_ls64_asm", [ck_dst, ck_src])
  assert all(emu.read_u64(ck_dst + 8 * i) == emu.read_u64(ck_src + 8 * i) for i in range(576 // 8))
  assert ir_ck576 <= PROF_LS64.ir_v56_ckpt_copy_576b and 2 * ir_ck576 <= PROF_LS64.ir_v56_ckpt_io
  assert ir_ck576 + 3 * ls_ck576 <= PROF_V80_SOA4.ir_v56_ckpt_copy_576b and 2 * (ir_ck576 + 3 * ls_ck576) <= PROF_V80_SOA4.ir_v56_ckpt_io
  ir_pe1728, ls_pe1728 = _run("_v58_preeval_1728b_copy_ls64_asm", [ck_dst, ck_src])
  assert all(emu.read_u64(ck_dst + 8 * i) == emu.read_u64(ck_src + 8 * i) for i in range(1728 // 8))
  assert ir_pe1728 <= PROF_LS64.ir_v56_preeval_io and ir_pe1728 + 3 * ls_pe1728 <= PROF_V80_SOA4.ir_v56_preeval_io
  measured["_v56_ckpt_576b_copy_ls64_asm"] = {"ir": ir_ck576, "ls64": ls_ck576}
  measured["_v58_preeval_1728b_copy_ls64_asm"] = {"ir": ir_pe1728, "ls64": ls_pe1728}
  ir_cr1, ls_cr1 = _run("_v59_conj_rev_copy_v80_asm", [ck_dst, ck_src + 16, 1])
  ir_cr4, ls_cr4 = _run("_v59_conj_rev_copy_v80_asm", [ck_dst, ck_src + 64, 4])
  assert ls_cr1 == 0 and ls_cr4 == 0
  assert ir_cr1 <= PROF_LS64.ir_v59_conj_rev_pro + PROF_LS64.ir_v59_conj_rev_per2
  assert ir_cr4 <= PROF_LS64.ir_v59_conj_rev_pro + 4 * PROF_LS64.ir_v59_conj_rev_per2
  assert all(emu.read_u64(ck_dst + 8 * i) == emu.read_u64(ck_src + 8 * (7 - i)) for i in range(8))
  measured["_v59_conj_rev_copy_v80_asm"] = {"call_1": ir_cr1, "call_4": ir_cr4, "ls64": 0}
  ir_sh1, ls_sh1 = _run("_ntt61_barrett_shrink_soa8_ls64_asm", [buf, 1, q5, mu5])
  ir_sh2, ls_sh2 = _run("_ntt61_barrett_shrink_soa8_ls64_asm", [buf, 2, q5, mu5])
  assert ir_sh1 <= PROF_LS64.ir_shrink_pro + PROF_LS64.ir_shrink_per8 and ir_sh2 <= PROF_LS64.ir_shrink_pro + 2 * PROF_LS64.ir_shrink_per8
  assert ir_sh1 + 3 * ls_sh1 <= PROF_V80_SOA4.ir_shrink_pro + PROF_V80_SOA4.ir_shrink_per8
  measured["_ntt61_barrett_shrink_soa8_ls64_asm"] = {"call_1": ir_sh1, "call_2": ir_sh2, "ls64_1": ls_sh1}
  twgen_ci = 0.0
  for idx, (c_s, q, g) in enumerate(CRT14_PRIME_SPECS):
    Q128 = exact_round_div(1 << 128, q); wN = pow(g, (q - 1) // 64, q)
    sw, swp = _shoup_pair(wN, q); w0 = center_mod(pow(g, 17, q), q)
    if idx == 0:
      t4, ls_tw = _run("_ntt60_tw_gen_fused_step_asm", [tw, 4, w0, sw, swp, q, Q128 >> 64, Q128 & MASK64])
      twgen_ci = t4 / 4.0
      assert twgen_ci <= PROF_LS64.ir_v53_tw_gen_pair and ls_tw == 0
    _run("_ntt60_tw_gen_fused_step_asm", [tw, 32, w0, sw, swp, q, Q128 >> 64, Q128 & MASK64])
    cur = w0 % q
    for i in range(32):
      ew, ewp = _shoup_pair(cur, q)
      assert emu.read_s64(tw + 16 * i) == ew and emu.read_s64(tw + 16 * i + 8) == ewp
      cur = (cur * wN) % q
  measured["_ntt60_tw_gen_fused_step_asm"] = {"per_pair_ci4": twgen_ci, "ls64": 0}
  emu2 = Red384PrivateRamEmu(2 << 20)
  p2 = p * p
  p_spec, bias_4p2, bias_8p2, cyc_bias, bias12_ptr, tbl_ptrs, red_tab = 0x10000, 0x10100, 0x10200, 0x10400, 0x10600, 0x10800, 0x11000
  _wu(emu2, p_spec, p, 6); _wu(emu2, bias_4p2, 4 * p2, 12)
  _wu(emu2, bias_8p2, 8 * p2, 12); _wu(emu2, bias_8p2 + 96, 4 * p2, 12)
  _wu(emu2, cyc_bias, 2 * p2, 12); _wu(emu2, cyc_bias + 96, 4 * p2, 12); _wu(emu2, cyc_bias + 192, 12 * p2, 12)
  _wu(emu2, bias12_ptr, 8 * p2, 12); _wu(emu2, bias12_ptr + 96, 16 * p2, 12)
  for k, ptr in enumerate(emu2.ptrs): emu2.write_u64(tbl_ptrs + 8 * k, ptr)
  for q_est in range(36): _wu(emu2, red_tab + 64 * q_est, ((q_est << 380) // p) * p, 8)
  _wu(emu2, red_tab + 64 * 36, p, 6)
  c_spec = CURVES["BLS12_381"]
  g_gt = c_spec.pairing_pyecc_compat(c_spec.P, c_spec.Q)
  in_cyc, sq9_cyc, lazy_cyc, out_cyc = 0x15000, 0x15800, 0x16800, 0x17800
  max_sq9 = max_cycc = max_r384 = max_r384_ls = 0
  for _ in range(3 if quick else 10):
    x = g_gt.pow_fast(rng.randrange(1, c_spec.r))
    ref_vec = (x * x).to_fp_vec()
    for ci, v in enumerate(x.to_fp_vec()): _wu(emu2, in_cyc + 48 * ci, v, 6)
    ir1 = emu2.run(*syms["_v58_fp2_sqr_9x_lazy12_asm"], "_v58_fp2_sqr_9x_lazy12_asm", [sq9_cyc, in_cyc, p_spec])
    ir2 = emu2.run(*syms["_v58_fp12_cyclo_sqr_combine_lazy12_asm"], "_v58_fp12_cyclo_sqr_combine_lazy12_asm", [lazy_cyc, sq9_cyc, in_cyc, cyc_bias])
    ir_r = emu2.run(*syms["_fp381_red384_priv12x32_12x_ls64_asm"], "_fp381_red384_priv12x32_12x_ls64_asm", [out_cyc, lazy_cyc, tbl_ptrs, red_tab])
    max_sq9, max_cycc, max_r384, max_r384_ls = max(max_sq9, ir1), max(max_cycc, ir2), max(max_r384, ir_r), max(max_r384_ls, emu2.last_ls64_ops)
    for ci in range(12): assert _ru(emu2, out_cyc + 48 * ci, 6) == ref_vec[ci]
  assert max_sq9 <= PROF_LS64.ir_v58_cyclo_sqr_9x and max_cycc <= PROF_LS64.ir_v58_cyclo_sqr_combine
  assert max_r384 <= PROF_LS64.ir_v53_red384_12x and max_r384 + 3 * max_r384_ls <= PROF_V80_SOA4.ir_v53_red384_12x
  measured["_v58_fp2_sqr_9x_lazy12_asm"] = {"ir": max_sq9, "ls64": 0}
  measured["_v58_fp12_cyclo_sqr_combine_lazy12_asm"] = {"ir": max_cycc, "ls64": 0}
  measured["_fp381_red384_priv12x32_12x_ls64_asm"] = {"ir": max_r384, "ls64": max_r384_ls}
  a0b, a1b, b0b, b1b, asb, bsb = 0x20000, 0x20200, 0x20400, 0x20600, 0x20800, 0x20A00
  sa6, sb6, pr6, m0b, m1b, m2b, gl_o, fn_o = 0x21000, 0x21200, 0x22000, 0x23000, 0x23400, 0x23800, 0x24000, 0x25000
  max_fp2 = max_sums = max_kcomb = max_gl = 0
  for mode_t in ("max", "rand"):
    A = Fp12([Fp2(p - 1, p - 1, p, c_spec.beta) if mode_t == "max" else Fp2(rng.randrange(p), rng.randrange(p), p, c_spec.beta) for _ in range(6)], c_spec.xi)
    B = Fp12([Fp2(p - 1, p - 1, p, c_spec.beta) if mode_t == "max" else Fp2(rng.randrange(p), rng.randrange(p), p, c_spec.beta) for _ in range(6)], c_spec.xi)
    for k in range(3):
      _wu(emu2, a0b + 96 * k, A.c[2 * k].c0, 6); _wu(emu2, a0b + 96 * k + 48, A.c[2 * k].c1, 6)
      _wu(emu2, a1b + 96 * k, A.c[2 * k + 1].c0, 6); _wu(emu2, a1b + 96 * k + 48, A.c[2 * k + 1].c1, 6)
      _wu(emu2, b0b + 96 * k, B.c[2 * k].c0, 6); _wu(emu2, b0b + 96 * k + 48, B.c[2 * k].c1, 6)
      _wu(emu2, b1b + 96 * k, B.c[2 * k + 1].c0, 6); _wu(emu2, b1b + 96 * k + 48, B.c[2 * k + 1].c1, 6)
      _wu(emu2, asb + 96 * k, (A.c[2 * k].c0 + A.c[2 * k + 1].c0) % p, 6); _wu(emu2, asb + 96 * k + 48, (A.c[2 * k].c1 + A.c[2 * k + 1].c1) % p, 6)
      _wu(emu2, bsb + 96 * k, (B.c[2 * k].c0 + B.c[2 * k + 1].c0) % p, 6); _wu(emu2, bsb + 96 * k + 48, (B.c[2 * k].c1 + B.c[2 * k + 1].c1) % p, 6)
    for dst6, xa6, xb6 in ((m0b, a0b, b0b), (m1b, a1b, b1b), (m2b, asb, bsb)):
      max_sums = max(max_sums, emu2.run(*syms["_fp381_fp6_karat_sums_v58_asm"], "_fp381_fp6_karat_sums_v58_asm", [sa6, xa6]))
      emu2.run(*syms["_fp381_fp6_karat_sums_v58_asm"], "_fp381_fp6_karat_sums_v58_asm", [sb6, xb6])
      for i in range(3):
        max_fp2 = max(max_fp2, emu2.run(*syms["_fp381_fp2_mul_lazy_v58_asm"], "_fp381_fp2_mul_lazy_v58_asm", [pr6 + 192 * i, xa6 + 96 * i, xb6 + 96 * i, bias_4p2]))
        max_fp2 = max(max_fp2, emu2.run(*syms["_fp381_fp2_mul_lazy_v58_asm"], "_fp381_fp2_mul_lazy_v58_asm", [pr6 + 576 + 192 * i, sa6 + 96 * i, sb6 + 96 * i, bias_4p2]))
      max_kcomb = max(max_kcomb, emu2.run(*syms["_fp381_fp6_karat_combine_v58_asm"], "_fp381_fp6_karat_combine_v58_asm", [dst6, pr6, bias_8p2]))
    max_gl = max(max_gl, emu2.run(*syms["_fp381_fp12_karat_glue_lazy12_ls64_asm"], "_fp381_fp12_karat_glue_lazy12_ls64_asm", [gl_o, m0b, m1b, m2b, bias12_ptr]))
    emu2.run(*syms["_fp381_red384_priv12x32_12x_ls64_asm"], "_fp381_red384_priv12x32_12x_ls64_asm", [fn_o, gl_o, tbl_ptrs, red_tab])
    got12 = Fp12([Fp2(_ru(emu2, fn_o + 96 * i, 6), _ru(emu2, fn_o + 96 * i + 48, 6), p, c_spec.beta) for i in range(6)], c_spec.xi)
    assert got12 == A * B
  assert max_fp2 <= PROF_LS64.ir_v58_fp2_mul_lazy and max_sums <= PROF_LS64.ir_v58_fp6_karat_sums
  assert max_kcomb <= PROF_LS64.ir_v58_fp6_karat_combine and max_gl <= PROF_LS64.ir_v53_fp12_glue_lazy12
  measured["_fp381_fp2_mul_lazy_v58_asm"] = {"ir": max_fp2, "ls64": 0}
  measured["_fp381_fp6_karat_sums_v58_asm"] = {"ir": max_sums, "ls64": 0}
  measured["_fp381_fp6_karat_combine_v58_asm"] = {"ir": max_kcomb, "ls64": 0}
  measured["_fp381_fp12_karat_glue_lazy12_ls64_asm"] = {"ir": max_gl, "ls64": 0}
  primes = [q for _, q, _ in CRT14_PRIME_SPECS]
  primes_l2 = [q for _, q, _ in CRT14_L2CS_PRIME_SPECS]
  C_sd, _, tp, tm, consts = build_selfdual_basis()
  class _V61LeafEmu(ScalarArm64Emu):
    def __init__(self):
      super().__init__(mem_bytes=1 << 20)
      self.mode = "l5"
      self.const_c = 1
      self.active_primes = primes
    def read_u64(self, addr: int) -> int:
      if addr < 0 or addr >= VA_LIMIT:
        raise IndexError(f"VA_CAP_VIOLATION: 0x{addr:x}")
      if addr + 8 <= len(self.mem):
        return int.from_bytes(self.mem[addr: addr + 8], "little")
      rel = addr - LEAF_VA_BASE
      if self.mode == "l5":
        chunk = rel >> 34
        idx = (rel & ((1 << 34) - 1)) >> 6
        w = (rel & 63) >> 3
        if w >= 6: return 0
        val = ((idx << (28 * chunk)) * self.const_c) % p
        return (val >> (64 * w)) & MASK64
      chunk = rel >> 39
      rem = rel & ((1 << 39) - 1)
      idx = rem >> 7
      si = (rem & 127) >> 3
      if si >= 14: return 0
      q = self.active_primes[si]
      val = ((idx & ((1 << 29) - 1)) << 352) - (p if (idx >> 29) & 1 else 0) if chunk == 11 else (idx << (32 * chunk))
      return center_mod(val % q, q) & MASK64
  emul = _V61LeafEmu()
  p_tab_k = 0x10000
  _wu(emul, p_tab_k, p, 6)
  for top in range(24): _wu(emul, p_tab_k + (1 + top) * 64, (top * (1 << 380)) % p, 6)
  in_f12, pre_st, trip_b, m5_b, d3_st, m4_b, out_12 = 0x12000, 0x13000, 0x14000, 0x15000, 0x16000, 0x17000, 0x18000
  max_m28 = m28_ls = max_kpre = max_d3p = max_d3o = 0
  inv72 = pow(72, -1, p)
  def _run_l5(oa, ia, cv):
    nonlocal max_m28, m28_ls
    emul.const_c = cv
    ir = emul.run(*syms["_v59_kummer_sd_mul_const_28b_ls64_asm"], "_v59_kummer_sd_mul_const_28b_ls64_asm", [oa, ia, LEAF_VA_BASE, p_tab_k])
    max_m28, m28_ls = max(max_m28, ir), max(m28_ls, emul.last_ls64_ops)
    assert _ru(emul, oa, 6) == (_ru(emul, ia, 6) * cv) % p
  for _ in range(4 if quick else 20):
    X = Fp12([Fp2(rng.randrange(p), rng.randrange(p), p, C_sd.beta) for _ in range(6)], C_sd.xi)
    for j in range(6):
      _wu(emul, in_f12 + (2 * j) * 48, X.c[j].c0, 6); _wu(emul, in_f12 + (2 * j + 1) * 48, X.c[j].c1, 6)
    max_kpre = max(max_kpre, emul.run(*syms["_v59_kummer_sd_pre_v80_asm"], "_v59_kummer_sd_pre_v80_asm", [pre_st, in_f12, p_tab_k]))
    for dst_i, src_i in ((0, 0), (1, 2), (3, 1), (6, 4), (7, 6)): _wu(emul, trip_b + dst_i * 48, _ru(emul, pre_st + src_i * 48, 6), 6)
    _run_l5(trip_b + 2 * 48, in_f12 + 5 * 48, consts["c_e4p"])
    _run_l5(trip_b + 4 * 48, pre_st + 3 * 48, consts["c_o2p"])
    _run_l5(trip_b + 5 * 48, in_f12 + 4 * 48, consts["c_o4p"])
    _run_l5(trip_b + 9 * 48, pre_st + 5 * 48, consts["c_o3m"])
    _run_l5(trip_b + 10 * 48, in_f12 + 10 * 48, consts["c_o1m"])
    _run_l5(m5_b + 0 * 48, in_f12 + 2 * 48, consts["c_e50"])
    _run_l5(m5_b + 1 * 48, in_f12 + 3 * 48, consts["c_e51"])
    _run_l5(m5_b + 2 * 48, in_f12 + 2 * 48, consts["c_o50"])
    _run_l5(m5_b + 3 * 48, in_f12 + 3 * 48, consts["c_o51"])
    max_d3p = max(max_d3p, emul.run(*syms["_v59_kummer_sd_dft3_pre_v80_asm"], "_v59_kummer_sd_dft3_pre_v80_asm", [d3_st, trip_b, p_tab_k, m5_b]))
    for ti in range(4): _run_l5(m4_b + ti * 48, d3_st + (ti * 3 + 2) * 48, consts["c3_im"])
    max_d3o = max(max_d3o, emul.run(*syms["_v59_kummer_sd_dft3_post_v80_asm"], "_v59_kummer_sd_dft3_post_v80_asm", [out_12, d3_st, m4_b, p_tab_k]))
    for u in range(6):
      assert _ru(emul, out_12 + u * 48, 6) == (6 * 12 * (X * tp.frob((u + 3) % 6)).c[0].c0 * inv72) % p
      assert _ru(emul, out_12 + (6 + u) * 48, 6) == (6 * 12 * (X * tm.frob(u)).c[0].c0 * inv72) % p
  assert max_m28 <= PROF_LS64.ir_v59_kummer_mul_28b and max_m28 + 3 * m28_ls <= PROF_V80_SOA4.ir_v59_kummer_mul_28b
  assert max_kpre <= PROF_LS64.ir_v59_kummer_pre and max_d3p <= PROF_LS64.ir_v59_kummer_dft3_pre and max_d3o <= PROF_LS64.ir_v59_kummer_dft3_post
  measured["_v59_kummer_sd_mul_const_28b_ls64_asm"] = {"ir": max_m28, "ls64": m28_ls}
  measured["_v59_kummer_sd_pre_v80_asm"] = {"ir": max_kpre, "ls64": 0}
  measured["_v59_kummer_sd_dft3_pre_v80_asm"] = {"ir": max_d3p, "ls64": 0}
  measured["_v59_kummer_sd_dft3_post_v80_asm"] = {"ir": max_d3o, "ls64": 0}
  emul.mode = "l2c"
  half_p = (p - 1) // 2
  hp_a, qm_a, in_x, out_cm = 0x19000, 0x19100, 0x19400, 0x19500
  _wu(emul, hp_a, half_p, 6)
  for sym_cmq, p_list, bud_ls, bud_v80 in (
    ("_fp381_cmq14_v61_linf_ls64_asm", primes, PROF_LS64.ir_v61_cmq14_linf, PROF_V80_SOA4.ir_v61_cmq14_linf),
    ("_fp381_cmq14_v61_l2cs_ls64_asm", primes_l2, PROF_LS64.ir_v61_cmq14_l2cs, PROF_V80_SOA4.ir_v61_cmq14_l2cs),
    ("_fp381_cmq14_v59_32b_ls64_asm", primes, PROF_LS64.ir_v59_cmq14_32b, PROF_V80_SOA4.ir_v59_cmq14_32b),
  ):
    emul.active_primes = p_list
    for si, q in enumerate(p_list):
      emul.write_s64(qm_a + 16 * si, q); emul.write_s64(qm_a + 16 * si + 8, exact_round_div(1 << 64, q))
    q0 = p_list[0]; xv_adv = 0
    for ch in range(12):
      lim_ch = (half_p >> 352) if ch == 11 else (1 << 32)
      best_v, best_i = -(1 << 63), 0
      for k_try in range(512):
        cand = (k_try * 2654435761 + 7) % lim_ch
        cv = center_mod((cand << (32 * ch)) % q0, q0)
        if cv > best_v: best_v, best_i = cv, cand
      xv_adv |= best_i << (32 * ch)
    max_cmq = cmq_ls = 0
    for xv in [0, 1, half_p, half_p + 1, p - 1, xv_adv] + [rng.randrange(p) for _ in range(15 if quick else 80)]:
      _wu(emul, in_x, xv, 6)
      ir = emul.run(*syms[sym_cmq], sym_cmq, [out_cm, in_x, hp_a, qm_a, LEAF_VA_BASE])
      max_cmq, cmq_ls = max(max_cmq, ir), max(cmq_ls, emul.last_ls64_ops)
      xc = xv - p if xv > half_p else xv
      for si, q in enumerate(p_list):
        got = emul.read_s64(out_cm + 8 * si)
        assert -0.25 * q <= got <= 1.25 * q and got % q == xc % q
    assert max_cmq <= bud_ls and max_cmq + 3 * cmq_ls <= bud_v80
    measured[sym_cmq] = {"ir": max_cmq, "ls64": cmq_ls}
  Pi = 1
  for q in primes: Pi *= q
  pi_s_modp = [(Pi // q) % p for q in primes]
  Pi_modp = Pi % p
  inv_pi = [pow((Pi // q) % q, -1, q) for q in primes]
  N_25x46 = HEADLINE_K * HEADLINE_N1 * HEADLINE_P_LEN
  scale_s = [pow(N_25x46 // 2, -1, q) for q in primes]
  si_modq = [(scale_s[s] * inv_pi[s]) % primes[s] for s in range(14)]
  r_u191 = rng.randrange(1, P191_PRIME)
  cs_k5, s_5r, dl_k5, alphas_k5 = make_knuth5_params(rng)
  assert 1 <= r_u191 < P191_PRIME and 1 <= s_5r < P191_PRIME and 1 <= dl_k5 < P191_PRIME
  s0_aff = s_5r
  s1_aff = (s_5r * r_u191) % P191_PRIME
  emu3 = V61CrtP191FastEmu(primes, pi_s_modp, si_modq, s0_aff, s1_aff, dl_k5)
  out_c, r14_c, spec_c, l3a_p61, l3a_p59, aff_p, knuth_p, meta_p = 0x1000, 0x2000, 0x4000, 0x10000, 0x10400, 0x11000, 0x12000, 0x13000
  _wu(emu3, spec_c, p, 6)
  for ks in range(-40, 41): _wu(emu3, spec_c + (ks + 41) * 64, (-ks * Pi_modp) % p, 6)
  for t8 in range(256): _wu(emu3, spec_c + (82 + t8) * 64, (t8 << 380) % p, 6)
  for i, ptr in enumerate(emu3.l3a_ptrs_v61): emu3.write_u64(l3a_p61 + 8 * i, ptr)
  for i, ptr in enumerate(emu3.l3a_ptrs_v59): emu3.write_u64(l3a_p59 + 8 * i, ptr)
  _wu(emu3, aff_p + 0, s0_aff, 3); _wu(emu3, aff_p + 24, s1_aff, 3); _wu(emu3, aff_p + 48, dl_k5, 3)
  for idx, av in enumerate(alphas_k5): _wu(emu3, knuth_p + 32 * idx, av, 3)
  n_crt = crt_n_tests if crt_n_tests is not None else (40 if quick else 2000)
  near_lim = int(0.44 * Pi)
  max_abs_c = HEADLINE_D * ((p - 1) // 2) ** 2
  corners = [0, 1, -1, p, -p, p - 1, max_abs_c, -max_abs_c, near_lim, -near_lim]
  crt_cases = corners + [rng.randrange(-near_lim, near_lim) for _ in range(max(0, n_crt - len(corners)))]
  crt61_ir = crt61_ls = crt59_ir = crt59_ls = 0
  for ti, C_true in enumerate(crt_cases):
    for s, q in enumerate(primes):
      br = center_mod((C_true * (N_25x46 // 2)) % q, q)
      if ti == 0:
        rr = br + (2 * q if br <= int(0.35 * q) else q)
      elif ti == 1:
        rr = br - (2 * q if br >= -int(0.35 * q) else q)
      else:
        ts = (1 if ti % 2 == 0 else -1) if ti < 20 else rng.choice((-2, -1, 0, 1))
        rr = br + ts * q
        if abs(rr) > int(2.35 * q): rr = br + (1 if ts > 0 else -1) * q
      emu3.write_s64(r14_c + 8 * s, rr)
    idx89 = rng.randrange(1 << 88)
    meta0 = idx89 & MASK64
    meta1 = ((idx89 >> 64) << 39) | ((ti & 1) << 63)
    emu3.write_u64(meta_p, meta0); emu3.write_u64(meta_p + 8, meta1)
    x_ref = C_true % p
    u_ref = ((x_ref & ((1 << 190) - 1)) + r_u191 * (x_ref >> 190)) % P191_PRIME
    h191 = sum(cs_k5[j] * pow(u_ref, j, P191_PRIME) for j in range(6)) % P191_PRIME
    exp_rec = (h191 & MASK64, (h191 >> 64) & MASK64, ((h191 >> 128) & 0x7FFFFFFFFF) | ((meta0 << 39) & MASK64), (meta0 >> 25) | meta1)
    ir61 = emu3.run(*syms["_explicit_crt14_p191_v61_fast_ls64_asm"], "_explicit_crt14_p191_v61_fast_ls64_asm",
            [out_c, r14_c, spec_c, l3a_p61, emu3.p191_base, knuth_p, meta_p])
    crt61_ir, crt61_ls = max(crt61_ir, ir61), max(crt61_ls, emu3.last_ls64_ops)
    assert tuple(emu3.read_u64(out_c + 8 * wi) for wi in range(4)) == exp_rec, f"V61 CRT14-P191-FAST mismatch ti={ti}"
    if ti < 20 or not quick:
      ir59 = emu3.run(*syms["_explicit_crt14_p191_v59_fast_ls64_asm"], "_explicit_crt14_p191_v59_fast_ls64_asm",
              [out_c, r14_c, spec_c, l3a_p59, aff_p, knuth_p, meta_p])
      crt59_ir, crt59_ls = max(crt59_ir, ir59), max(crt59_ls, emu3.last_ls64_ops)
      assert tuple(emu3.read_u64(out_c + 8 * wi) for wi in range(4)) == exp_rec, f"V59 CRT14-FAST fallback mismatch ti={ti}"
  assert crt61_ir <= PROF_LS64.ir_v61_crt_p191_fast and crt61_ir + 3 * crt61_ls <= PROF_V80_SOA4.ir_v61_crt_p191_fast
  assert crt59_ir <= PROF_LS64.ir_v59_crt_p191_fast and crt59_ir + 3 * crt59_ls <= PROF_V80_SOA4.ir_v59_crt_p191_fast
  measured["_explicit_crt14_p191_v61_fast_ls64_asm"] = {"ir": crt61_ir, "ls64": crt61_ls}
  measured["_explicit_crt14_p191_v59_fast_ls64_asm"] = {"ir": crt59_ir, "ls64": crt59_ls}
  w_acc_a, w_step_a, vq_st_a, out_row_a = 0x20100, 0x20200, 0x20300, 0x20400
  for bld_sym in ("_tbld_l3a_packq_v61_step_asm", "_tbld_l3a_packq_v59_step_asm"):
    l3a_bld_ir = 0
    for s_t in (0, 3, 13):
      q = primes[s_t]; si = si_modq[s_t]; mu_q120 = ((1 << 120) + q // 2) // q
      step_q = si % q; w_st = (pi_s_modp[s_t] * step_q) % p; w_stw = (w_st - Pi_modp) % p
      _wu(emu3, w_acc_a, 0, 6); _wu(emu3, w_step_a, w_st, 6); _wu(emu3, w_step_a + 64, w_stw, 6)
      emu3.write_u64(vq_st_a, 0); emu3.write_u64(vq_st_a + 8, q); emu3.write_u64(vq_st_a + 16, step_q); emu3.write_u64(vq_st_a + 24, mu_q120)
      lo_base = emu3.l3a_ptrs_v61[2 * s_t]
      for ch_i in range(1, 65):
        l3a_bld_ir = max(l3a_bld_ir, emu3.run(*syms[bld_sym], bld_sym, [out_row_a, w_acc_a, w_step_a, spec_c, vq_st_a]))
        assert emu3.last_ls64_ops == 0
        assert all(emu3.read_u64(out_row_a + 8 * w) == emu3.read_u64(lo_base + 64 * ch_i + 8 * w) for w in range(6))
        assert abs(emu3.read_u64(out_row_a + 48) - emu3.read_u64(lo_base + 64 * ch_i + 48)) <= 1
      step_q_hi = ((1 << 31) * si) % q; w_st_hi = (pi_s_modp[s_t] * step_q_hi) % p; w_stw_hi = (w_st_hi - Pi_modp) % p
      vq_init = ((-4 << 31) * si) % q
      _wu(emu3, w_acc_a, (pi_s_modp[s_t] * vq_init) % p, 6); _wu(emu3, w_step_a, w_st_hi, 6); _wu(emu3, w_step_a + 64, w_stw_hi, 6)
      emu3.write_u64(vq_st_a, vq_init); emu3.write_u64(vq_st_a + 8, q); emu3.write_u64(vq_st_a + 16, step_q_hi); emu3.write_u64(vq_st_a + 24, mu_q120)
      hi_zero = emu3.l3a_ptrs_v61[2 * s_t + 1]
      for hi_k in range(-3, 5):
        l3a_bld_ir = max(l3a_bld_ir, emu3.run(*syms[bld_sym], bld_sym, [out_row_a, w_acc_a, w_step_a, spec_c, vq_st_a]))
        assert all(emu3.read_u64(out_row_a + 8 * w) == emu3.read_u64(hi_zero + 64 * hi_k + 8 * w) for w in range(6))
        assert abs(emu3.read_u64(out_row_a + 48) - emu3.read_u64(hi_zero + 64 * hi_k + 48)) <= 1
    assert l3a_bld_ir <= PROF_LS64.ir_v61_tbld_l3a_packq
    measured[bld_sym] = {"ir": l3a_bld_ir, "ls64": 0}
  p191_acc_a, p191_stp_a = 0x20600, 0x20700
  acc_p = P191_PRIME - 7
  stp_p = (P191_PRIME >> 1) + rng.randrange(1, P191_PRIME >> 1)
  _wu(emu3, p191_acc_a, acc_p, 3); _wu(emu3, p191_stp_a, stp_p, 3)
  p191_bld_ir = 0
  n_p191_wraps = 0
  for _ in range(64):
    p191_bld_ir = max(p191_bld_ir, emu3.run(*syms["_tbld_p191_v61_64b_step_asm"], "_tbld_p191_v61_64b_step_asm", [out_row_a, p191_acc_a, p191_stp_a]))
    assert emu3.last_ls64_ops == 0
    if acc_p + stp_p >= P191_PRIME:
      n_p191_wraps += 1
    acc_p = (acc_p + stp_p) % P191_PRIME
    assert _ru(emu3, out_row_a, 3) == acc_p and emu3.read_u64(out_row_a + 24) == 0 and emu3.read_u64(out_row_a + 56) == 0
  assert n_p191_wraps >= 32 and p191_bld_ir <= PROF_LS64.ir_v61_tbld_p191_64b
  measured["_tbld_p191_v61_64b_step_asm"] = {"ir": p191_bld_ir, "ls64": 0}
  assert PROF_LS64.ir_v60_dft25_den == 200 and PROF_V80_SOA4.ir_v60_dft25_den == 25
  assert PROF_LS64.ir_v59_fwd12_sd_bar_den == 96 and PROF_V80_SOA4.ir_v59_fwd12_sd_bar_den == 12
  assert PROF_LS64.ir_v59_inv12_gt_den == 96 and PROF_V80_SOA4.ir_v59_inv12_gt_den == 12
  assert len(measured) == 78, f"Expected 78 measured V54-V61 symbols, got {len(measured)}: {sorted(set(syms) - set(measured))}"
  va1 = va2 = va3 = False
  try: emu2.read_u64(VA_LIMIT + 64)
  except IndexError as e: va1 = "VA_CAP_VIOLATION" in str(e)
  try: emu3.read_u64(VA_LIMIT + 64)
  except IndexError as e: va2 = "VA_CAP_VIOLATION" in str(e)
  try: emul.read_u64(VA_LIMIT + 64)
  except IndexError as e: va3 = "VA_CAP_VIOLATION" in str(e)
  assert va1 and va2 and va3
  guard_ok = False
  try: emu3.read_u64(emu3.l3a_spans[0][0] + emu3.l3a_spans[0][1] + 64)
  except IndexError: guard_ok = True
  assert guard_ok, "t130 B-01 guard gap check failed!"
  return {
    "v61_symbols_audited": len(syms),
    "v61_static_isa_pass": True, "v61_zero_x18": True, "v61_va_guard_ok": True,
    "v61_l3a_guard_gaps_ok": guard_ok,
    "v61_dft25_5x_peak_mon_ok": True,
    "v61_dft25_5x_peak_q": pk_mon["dft25_5x_peak_q"],
    "v61_gt_5x_row_peak_q": pk_mon["gt_5x_row_peak_q"],
    "v61_gt_5x_c3_peak_q": pk_mon["gt_5x_c3_peak_q"],
    "v61_p191_tbl64_bytes_node": V61_P191_TBL64_BYTES_NODE,
    "v61_knuth5_tbl64_proof": knuth_proof,
    "v61_dfull_2m_joint_comb_proof": dfull_v61_proof,
    "v61_24stage_interval_all16_proof": amp_proof,
    "v61_crt14_p191_fast_tests": len(crt_cases),
    "v61_crt14_p191_fast_ir": crt61_ir,
    "v61_crt14_p191_fast_v80_ir": crt61_ir + 3 * crt61_ls,
    "v61_crt14_p191_v59_v80_ir": crt59_ir + 3 * crt59_ls,
    "v61_l3a_packq_bld_ir": measured["_tbld_l3a_packq_v61_step_asm"]["ir"],
    "v61_p191_64b_bld_ir": p191_bld_ir,
    "v61_l2_norm_cert_ir": l2_per_e,
    "v61_measured": measured,
  }
if __name__ == "__main__":
  import json
  n_crt = int(os.environ["V61_CRT_TESTS"]) if "V61_CRT_TESTS" in os.environ else None
  n_mc = int(os.environ["V61_MC_TRIALS"]) if "V61_MC_TRIALS" in os.environ else None
  print(json.dumps(verify_v61_kernels(quick=(n_crt is None and n_mc is None), crt_n_tests=n_crt, mc_trials=n_mc), indent=2, sort_keys=True))
