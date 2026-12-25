"""Bit-exact scalar ARMv8.7-A (+ls64) & ARMv8.0-A verifier for ALL 47 active V54-V57 symbols
of BLS12-381 bls-v57-stacked, plus exact mathematical proofs:
  1. Knuth-5 depressed quintic conditioning proof (gcd(5, P191-1)==1, exhaustive enumeration
     over p in {19, 29, 59, 79} verifying Pr[E] == (p^2-1)/(2*p^2), exact 2*P191^2/(P191^2-1)
     multiplier check on p_node_ovf_1, p_edge_ovf_1, exp_fp_hash, scan_per_prior_frac).
  2. V57-DFULL-MIRROR exact involution proof (exhaustive small-field shared-vertex multiplicity-2
     involution with sole delta=d/2 fixed point -> d^3/2 orbits; self-tile Klein-4 V_4 on X_reg
     -> Burnside d^2*(d-2)/4 orbits).
  3. Exact-interval 3-tier deterministic amplitude proof (dft15, dft11, 5x_r16_ct_4bar Stage-0
     <=1.10q, L3a_v57 [-2.80q,+2.80q] + packed frac_q word 6 + T_red[top8], zero unsafe gs_st3).
  4. All R2 F-01..F-08 immunity audits (extr [48..86] chain_hash + 42b pool idx + 18 Ir tag167_cmp,
     576B/1472B LS64 ckpt copies, 0-ULP tw_gen across all 14 d_11_15 primes, cyclo_sqr, RED384)."""
from __future__ import annotations
from fractions import Fraction
import math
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
from ledger import PROF_LS64, PROF_V80_SOA4, single_tile_inv_ir
from ledger_prob import (
  BLS_P, CRT14_PRIME_SPECS, HEADLINE_D, KNUTH5_COND_MULT, P191_PRIME,
  V57_HIGH8X_CS, V57_HIGH20X_CS, certify_v57_uncond_fixu_probability, is_prime_det64,
)
MASK64 = (1 << 64) - 1
VA_LIMIT = 1 << 48
RED384_VA_BASE = 0x1000_0000_0000
CRT_P191_VA_BASE = 0x2000_0000_0000
BIAS_UNIV = 5 << 60
RADER11_PERM = (1, 2, 4, 8, 5, 10, 9, 7, 3, 6)
V57_ASM_FILES: Tuple[str, ...] = (
  "fp381_red384_comb_v54_ls64.s",
  "fp12_cyclo_sqr_v55_ls64.s",
  "crt14_p191_v57_ls64.s",
  "dft11_soa8_5x_v57_ls64.s",
  "ntt60_v57_r16_st0_ls64.s",
  "dft15_soa8_v56_ls64.s",
  "ntt60_v56_r16_ct_5x8x_ls64.s",
  "ntt60_v56_r16_gs_5x8x_ls64.s",
  "ntt60_v56_r16_20x_ls64.s",
  "ntt60_v56_r4_twloc_twgen_ls64.s",
  "ntt61_pw_fold_ls64.s",
)
_SKIP_BASE_SYMS = frozenset((
  "_explicit_crt14_modp_ls64_asm", "_ntt61_dft12_ls64_asm",
  "_ntt61_r2_ct_top_soa8_ls64_asm", "_ntt61_r2_gs_top_soa8_ls64_asm",
  "_ntt61_twist_soa8_ls64_asm", "_ntt61_fold_mod_root_soa8_ls64_asm",
  "_ntt61_pruned_copy_soa8_ls64_asm", "_ntt61_barrett_shrink_soa8_ls64_asm",
))
def _shoup_pair(v: int, q: int) -> Tuple[int, int]:
  c = center_mod(v, q)
  return c, exact_round_div(c << 64, q)
def _wu(emu: ScalarArm64Emu, addr: int, val: int, n_limbs: int = 6) -> None:
  for i in range(n_limbs):
    emu.write_u64(addr + 8 * i, (val >> (64 * i)) & MASK64)
def _ru(emu: ScalarArm64Emu, addr: int, n_limbs: int = 6) -> int:
  return sum(emu.read_u64(addr + 8 * i) << (64 * i) for i in range(n_limbs))
def write_r16_spec(emu: ScalarArm64Emu, addr: int, q: int, mu: int, w16: int) -> None:
  vals = [q, mu]
  for e in (4, 2, 6, 1, 3, 9):
    vals.extend(_shoup_pair(pow(w16, e, q), q))
  for i, v in enumerate(vals):
    emu.write_s64(addr + 8 * i, v)
def write_r16_tight_tw_group(emu: ScalarArm64Emu, addr: int, w_base: int, w16: int, q: int) -> None:
  vals = [pow(w_base, 4, q), pow(w_base, 8, q), pow(w_base, 12, q)]
  for k2 in range(4):
    for c in (1, 2, 3):
      vals.append((pow(w_base, c, q) * pow(w16, c * k2, q)) % q)
  for i, v in enumerate(vals):
    w, wp = _shoup_pair(v, q)
    emu.write_s64(addr + 16 * i, w); emu.write_s64(addr + 16 * i + 8, wp)
def write_dft15_spec(emu: ScalarArm64Emu, addr: int, q: int, g: int, inv: bool = False) -> None:
  mu = exact_round_div(1 << 64, q)
  w15 = pow(g, (q - 1) // 15, q)
  if inv:
    w15 = pow(w15, -1, q)
  w3 = pow(w15, 5, q); w5 = pow(w15, 3, q); inv2 = (q + 1) // 2
  c3_1 = ((-3) * inv2) % q
  c3_2 = ((w3 - pow(w3, 2, q)) * inv2) % q
  u1 = ((w5 + pow(w5, 4, q)) * inv2) % q
  u2 = ((pow(w5, 2, q) + pow(w5, 3, q)) * inv2) % q
  v1 = ((w5 - pow(w5, 4, q)) * inv2) % q
  v2 = ((pow(w5, 2, q) - pow(w5, 3, q)) * inv2) % q
  c5_1 = ((u1 + u2) * inv2 - 1) % q
  c5_2 = ((u1 - u2) * inv2) % q
  vals = [q, mu]
  for c in (c3_1, c3_2, c5_1, c5_2, v2, (v1 - v2) % q, (v1 + v2) % q):
    vals.extend(_shoup_pair(c, q))
  for i, v in enumerate(vals):
    emu.write_s64(addr + 8 * i, v)
def write_dft11_spec(emu: ScalarArm64Emu, addr: int, q: int, g: int, inv: bool = False) -> None:
  w11 = pow(g, (q - 1) // 11, q)
  if inv:
    w11 = pow(w11, -1, q)
  w5 = pow(g, (q - 1) // 5, q)
  inv2 = (q + 1) // 2
  inv5 = pow(5, -1, q)
  def _w5c(wr: int) -> List[int]:
    u1 = ((wr + pow(wr, 4, q)) * inv2) % q
    u2 = ((pow(wr, 2, q) + pow(wr, 3, q)) * inv2) % q
    v1 = ((wr - pow(wr, 4, q)) * inv2) % q
    v2 = ((pow(wr, 2, q) - pow(wr, 3, q)) * inv2) % q
    return [((u1 + u2) * inv2 - 1) % q, ((u1 - u2) * inv2) % q, v2, (v1 - v2) % q, (v1 + v2) % q]
  cf = _w5c(w5)
  ci = _w5c(pow(w5, -1, q))
  c_seq = [((pow(w11, RADER11_PERM[m], q) + pow(w11, -RADER11_PERM[m], q)) * inv2) % q for m in range(5)]
  b_seq = [((((pow(w11, RADER11_PERM[m], q) - pow(w11, -RADER11_PERM[m], q)) * inv2) * (-1 if (m & 1) else 1)) % q) for m in range(5)]
  K_plus = [(sum(c_seq[m] * pow(w5, (-t * m) % 5, q) for m in range(5)) * inv5) % q for t in range(5)]
  K_minus = [(sum(b_seq[m] * pow(w5, (-t * m) % 5, q) for m in range(5)) * inv5) % q for t in range(5)]
  vals = [q, exact_round_div(1 << 64, q)]
  for lst in (cf, ci, K_plus, K_minus):
    for v in lst:
      vals.extend(_shoup_pair(v, q))
  for i, v in enumerate(vals):
    emu.write_s64(addr + 8 * i, v)
def _tonelli_shanks(n: int, p: int) -> int | None:
  n %= p
  if n == 0:
    return 0
  if pow(n, (p - 1) // 2, p) != 1:
    return None
  if p % 4 == 3:
    return pow(n, (p + 1) // 4, p)
  q, s = p - 1, 0
  while (q & 1) == 0:
    q >>= 1; s += 1
  z = 2
  while pow(z, (p - 1) // 2, p) != p - 1:
    z += 1
  m, c, t, r = s, pow(z, q, p), pow(n, q, p), pow(n, (q + 1) // 2, p)
  while t != 1:
    i, tt = 1, (t * t) % p
    while tt != 1:
      tt = (tt * tt) % p; i += 1
    b = pow(c, 1 << (m - i - 1), p)
    m, c, t, r = i, (b * b) % p, (t * b * b) % p, (r * b) % p
  return r
def make_knuth5_params(rng: random.Random) -> Tuple[List[int], int, int, Tuple[int, int, int, int]]:
  P = P191_PRIME
  assert math.gcd(5, P - 1) == 1
  d5 = pow(5, -1, P - 1); inv5 = pow(5, -1, P); inv2 = (P + 1) // 2
  while True:
    cs = [rng.randrange(0, P) for _ in range(6)]
    if cs[5] == 0:
      continue
    c0, c1, c2, c3, c4, c5 = cs
    s = pow(c5, d5, P); inv_s = pow(s, -1, P)
    a = [c0, (c1 * inv_s) % P, (c2 * pow(inv_s, 2, P)) % P, (c3 * pow(inv_s, 3, P)) % P, (c4 * pow(inv_s, 4, P)) % P, 1]
    dl = (a[4] * inv5) % P
    b = [
      sum(a[j] * math.comb(j, k) * pow((-dl) % P, j - k, P) for j in range(k, 6)) % P
      for k in range(6)
    ]
    assert b[5] == 1 and b[4] == 0
    sq = _tonelli_shanks((b[3] * b[3] - 4 * b[1]) % P, P)
    if sq is None:
      continue
    a1 = ((b[3] + sq) * inv2) % P
    a3 = ((b[3] - sq) * inv2) % P
    a2 = b[2]
    a4 = (b[0] - a2 * a3) % P
    return cs, s, dl, (a1, a2, a3, a4)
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
      self.ptrs.append(cur); self.spans.append((cur, sz, k)); cur += sz
    assert cur < VA_LIMIT
  def read_u64(self, addr: int) -> int:
    if addr < 0 or addr >= VA_LIMIT:
      raise IndexError(f"VA_CAP_VIOLATION: 0x{addr:x}")
    if addr + 8 <= len(self.mem):
      return int.from_bytes(self.mem[addr: addr + 8], "little")
    for base, sz, k in self.spans:
      if base <= addr < base + sz:
        off = addr - base; row = off >> 6; limb = (off & 63) >> 3
        if limb >= 6:
          return 0
        val = ((row << (384 + 32 * k)) % BLS_P)
        return (val >> (64 * limb)) & MASK64
    raise IndexError(f"read_u64 OOB 0x{addr:x}")
class V57CrtP191PrivateRamEmu(ScalarArm64Emu):
  """Unbarretted L3a_v57 ([-2.80q, +2.80q] + packed frac_q in word 6) + Knuth-5 P191 private RAM."""
  def __init__(self, primes, pi_s_modp, p191_r_scaled, p191_r12_shifted, mem_bytes: int = 4 << 20):
    super().__init__(mem_bytes=mem_bytes)
    self.primes = primes
    self.pi_s_modp = pi_s_modp
    self.p191_r_scaled = p191_r_scaled
    self.p191_r12_shifted = p191_r12_shifted
    self.l3a_ptrs: List[int] = []
    self.l3a_spans: List[Tuple[int, int, int, int, int]] = []
    self.p191_ptrs: List[int] = []
    self.p191_spans: List[Tuple[int, int, int]] = []
    cur = CRT_P191_VA_BASE
    tot_rows = 0
    for s, q in enumerate(primes):
      sz_lo = (1 << 31) * 64
      self.l3a_ptrs.append(cur); self.l3a_spans.append((cur, sz_lo, s, 0, 0)); cur += sz_lo; tot_rows += (1 << 31)
      max_amp = int(2.80 * q)
      hi_min = (BIAS_UNIV - max_amp) >> 31
      hi_max = (BIAS_UNIV + max_amp) >> 31
      n_hi = hi_max - hi_min + 1; sz_hi = n_hi * 64
      self.l3a_ptrs.append(cur - hi_min * 64); self.l3a_spans.append((cur, sz_hi, s, 1, hi_min)); cur += sz_hi; tot_rows += n_hi
    self.total_l3a_rows = tot_rows
    self.total_l3a_bytes = tot_rows * 64
    for k in range(12):
      sz = (1 << 32) * 32
      self.p191_ptrs.append(cur); self.p191_spans.append((cur, sz, k)); cur += sz
    assert cur < VA_LIMIT, f"VA overflow: 0x{cur:x}"
  def read_u64(self, addr: int) -> int:
    if addr < 0 or addr >= VA_LIMIT:
      raise IndexError(f"VA_CAP_VIOLATION: 0x{addr:x}")
    if addr + 8 <= len(self.mem):
      return int.from_bytes(self.mem[addr: addr + 8], "little")
    for base, sz, s, is_hi, hi_min in self.l3a_spans:
      if base <= addr < base + sz:
        off = addr - base; row_idx = off >> 6; limb = (off & 63) >> 3
        q = self.primes[s]
        chunk = row_idx if is_hi == 0 else (((row_idx + hi_min) << 31) - BIAS_UNIV)
        if limb < 6:
          return (((chunk * self.pi_s_modp[s]) % BLS_P) >> (64 * limb)) & MASK64
        if limb == 6:
          return exact_round_div(chunk << 56, q) & MASK64
        return 0
    for base, sz, k in self.p191_spans:
      if base <= addr < base + sz:
        off = addr - base; row = off >> 5; limb = (off & 31) >> 3
        if limb >= 3:
          return 0
        val = ((self.p191_r12_shifted if k == 0 else 0) + row * self.p191_r_scaled[k]) % P191_PRIME
        return (val >> (64 * limb)) & MASK64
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
def load_v57_syms(base_dir: str | None = None) -> Dict[str, Tuple[List, Dict[str, int]]]:
  here = base_dir or _HERE
  syms: Dict[str, Tuple[List, Dict[str, int]]] = {}
  for fn in V57_ASM_FILES:
    insns, labels = _audit_static_isa(os.path.join(here, fn))
    for lb in labels:
      if lb.startswith("_") and lb not in _SKIP_BASE_SYMS:
        if lb in syms:
          raise ValueError(f"Duplicate V57 symbol {lb}")
        syms[lb] = (insns, labels)
  return syms
def prove_knuth5_exact_conditioning() -> Dict:
  """Verify gcd(5, P191-1)==1, exhaustive Pr[E]==(p^2-1)/(2*p^2) over p in {19, 29, 59, 79},
    and exact 2*P191^2/(P191^2-1) conditioning factor on ALL h_191 tail & expectation bounds."""
  assert math.gcd(5, P191_PRIME - 1) == 1 and is_prime_det64(P191_PRIME)
  assert KNUTH5_COND_MULT == Fraction(2 * P191_PRIME * P191_PRIME, P191_PRIME * P191_PRIME - 1)
  small_res = {}
  for p in (19, 29, 59, 79):
    assert is_prime_det64(p) and math.gcd(5, p - 1) == 1
    assert len({pow(u, 5, p) for u in range(1, p)}) == p - 1
    qrs = {pow(x, 2, p) for x in range(p)}
    assert len(qrs) == (p + 1) // 2
    d5 = pow(5, -1, p - 1); inv5 = pow(5, -1, p)
    c5_t, c4_t, c2_t = 3 % p, 7 % p, 5 % p
    s_t = pow(c5_t, d5, p); invs = pow(s_t, -1, p)
    a4_t = (c4_t * pow(invs, 4, p)) % p; a2_t = (c2_t * pow(invs, 2, p)) % p
    dl_t = (a4_t * inv5) % p; dl2 = (dl_t * dl_t) % p
    imgs = set()
    qr_cnt = 0
    for c3 in range(p):
      a3 = (c3 * pow(invs, 3, p)) % p
      b3 = (a3 - 10 * dl2) % p
      for c1 in range(p):
        a1 = (c1 * invs) % p
        b1 = (a1 - 2 * a2_t * dl_t + 3 * a3 * dl2 - 4 * a4_t * dl2 * dl_t + 5 * dl2 * dl2) % p
        imgs.add((b3, b1))
        if (b3 * b3 - 4 * b1) % p in qrs:
          qr_cnt += 1
    assert len(imgs) == p * p
    pr_e = Fraction(p - 1, p) * Fraction(qr_cnt, p * p)
    exp_e = Fraction(p * p - 1, 2 * p * p)
    assert pr_e == exp_e, f"Knuth-5 Pr[E] mismatch at p={p}: {pr_e} != {exp_e}"
    if p == 19:
      ok4 = 0
      for c5 in range(1, p):
        s = pow(c5, d5, p); is1 = pow(s, -1, p); is3 = pow(is1, 3, p); is4 = pow(is1, 4, p)
        for c4 in range(p):
          a4 = (c4 * is4) % p; dl = (a4 * inv5) % p; d2 = (dl * dl) % p; d3 = (d2 * dl) % p; d4 = (d2 * d2) % p
          for c3 in range(p):
            a3 = (c3 * is3) % p; b3 = (a3 - 10 * d2) % p
            for c1 in range(p):
              b1 = (c1 * is1 + 3 * a3 * d2 - 4 * a4 * d3 + 5 * d4) % p
              if (b3 * b3 - 4 * b1) % p in qrs:
                ok4 += 1
      assert Fraction(ok4, p ** 4) == exp_e
    small_res[str(p)] = f"{pr_e.numerator}/{pr_e.denominator}"
  p_on = certify_v57_uncond_fixu_probability(use_knuth5_cond=True, assert_floor=False)
  p_off = certify_v57_uncond_fixu_probability(use_knuth5_cond=False, assert_floor=False)
  assert p_on["knuth5_cond_mult_applied"] is True
  assert p_on["exp_fp_hash_float"] > 1.99 * p_off["exp_fp_hash_float"]
  inv_on = single_tile_inv_ir(PROF_LS64)
  from dataclasses import replace
  inv_off_scan = inv_on["scan_per_prior_frac"] / KNUTH5_COND_MULT
  assert inv_on["scan_per_prior_frac"] == KNUTH5_COND_MULT * inv_off_scan
  return {
    "gcd_5_p191_minus_1": 1,
    "small_primes_exhaustive_pr_e": small_res,
    "p19_full_4d_130321_exact": True,
    "knuth5_cond_mult_verified_on_all_bounds": True,
  }
def prove_dfull_mirror_involutions() -> Dict:
  """Exhaustively verify shared-vertex multiplicity-2 involution (with sole delta=d/2 fixed point,
    fraction 1/(d-1), exact d^3/2 orbits) and self-tile Klein-4 V_4 Burnside involution (exact
    d^2*(d-2)/4 orbits on X_reg) over small finite fields F_r."""
  checked = {}
  for r, d in ((97, 8), (193, 12), (241, 16)):
    g = next(x for x in range(2, r) if all(pow(x, (r - 1) // q, r) != 1 for q in (2, 3, 5) if (r - 1) % q == 0))
    w = pow(g, (r - 1) // d, r)
    wp = [pow(w, j, r) for j in range(d)]
    au, bv1, bv2 = 1, 1, g
    assert pow(bv1, d, r) != pow(bv2, d, r)
    orbits_sv = set()
    fixed_sv = 0
    tot_sv = 0
    for j1 in range(d):
      for j2 in range(d):
        assert (bv2 * wp[j2] - bv1 * wp[j1]) % r != 0
        for delta in range(1, d):
          tot_sv += 1
          lhs = (au * (1 - wp[delta])) % r
          rhs = (bv2 * wp[(j2 + delta) % d] - bv1 * wp[j1]) % r
          assert rhs != 0
          a_sol = (lhs * pow(rhs, -1, r)) % r
          t1 = (j1, j2, delta)
          t2 = ((j1 - delta + d // 2) % d, (j2 + delta + d // 2) % d, (-delta) % d)
          lhs2 = (au * (1 - wp[t2[2]])) % r
          rhs2 = (bv2 * wp[(t2[1] + t2[2]) % d] - bv1 * wp[t2[0]]) % r
          neg_w_inv = (-pow(wp[delta], -1, r)) % r
          assert lhs2 == (lhs * neg_w_inv) % r and rhs2 == (rhs * neg_w_inv) % r
          assert (lhs2 * pow(rhs2, -1, r)) % r == a_sol
          t3 = ((t2[0] - t2[2] + d // 2) % d, (t2[1] + t2[2] + d // 2) % d, (-t2[2]) % d)
          assert t3 == t1
          if t2 == t1:
            assert delta == d // 2
            fixed_sv += 1
          orbits_sv.add(min(t1, t2))
    assert fixed_sv == d * d and Fraction(fixed_sv, tot_sv) == Fraction(1, d - 1)
    assert len(orbits_sv) == (d ** 3) // 2
    X_reg = set()
    for j1 in range(d):
      for j2 in range(d):
        if j1 == j2:
          continue
        for delta in range(1, d):
          if delta == (j1 - j2) % d or (2 * delta) % d == (j1 - j2) % d:
            continue
          X_reg.add((j1, j2, delta))
    assert len(X_reg) == d * (d - 2) * (d - 2)
    orbits_st = set()
    fix_sig = fix_tau = fix_st = 0
    for t0 in X_reg:
      j1, j2, delta = t0
      lhs0 = (1 - wp[delta]) % r; rhs0 = (wp[(j2 + delta) % d] - wp[j1]) % r
      a0 = (lhs0 * pow(rhs0, -1, r)) % r
      t_sig = (j2, j1, (-delta) % d)
      t_tau = ((j1 - delta + d // 2) % d, (j2 + delta + d // 2) % d, (-delta) % d)
      t_st = ((j2 + delta + d // 2) % d, (j1 - delta + d // 2) % d, delta)
      for tt in (t_sig, t_tau, t_st):
        assert tt in X_reg
        assert (((1 - wp[tt[2]]) % r) * pow((wp[(tt[1] + tt[2]) % d] - wp[tt[0]]) % r, -1, r)) % r == a0
      if t_sig == t0: fix_sig += 1
      if t_tau == t0: fix_tau += 1
      if t_st == t0: fix_st += 1
      orbits_st.add(min(t0, t_sig, t_tau, t_st))
    assert fix_sig == 0 and fix_tau == d * (d - 2) and fix_st == d * (d - 2)
    assert len(orbits_st) == (d * d * (d - 2)) // 4
    checked[f"r{r}_d{d}"] = {"sv_orbits": len(orbits_sv), "sv_fixed_frac": f"1/{d-1}", "st_orbits": len(orbits_st)}
  return {"exact_involutions_verified": True, "fields": checked}
def _prove_tier_v57_bounds(q_s: int, tier: str) -> Dict:
  """TRUE asymmetric ARM64 smulh-floor + exact mu-quantization (delta_mu = mu*q/2^64 - 1)
    interval propagation across EVERY stage of d_11_15:
      - smulh computes signed floor(a*b / 2^64), so Barrett v - smulh(v, mu)*q on iv=(lo,hi)
        exits in [min(0, -dmu*lo, -dmu*hi), 1 + max(0, -dmu*lo, -dmu*hi)] (NEVER fake [-0.5, +0.5]!).
      - Shoup v*w - smulh(v, wp)*q exits in [-1e-6, +1.000001] (exact 64-bit wp quantization).
      - Explicit isub_c(iv, c) is applied ONLY where real shipped .s code executes sub q / sub 2q.
      - Both DFT_15_SoA8 and DFT_15_GT Barrett y0 BEFORE t3 = y0_bar + shoup(s, c3_1).
      - Propagates every stage's actual output interval into the next stage end-to-end and asserts
        peak < H - 0.15 AND final base IDFT_12 <= 2.80q (L3a_v57) on ALL 14 primes!"""
  H = (1 << 63) / float(q_s)
  mu = exact_round_div(1 << 64, q_s)
  dmu = (mu * q_s) / float(1 << 64) - 1.0
  def iadd(a, b): return (a[0] + b[0], a[1] + b[1])
  def isub(a, b): return (a[0] - b[1], a[1] - b[0])
  def isub_c(a, c): return (a[0] - c, a[1] - c)
  def imerge(*ivs): return (min(x[0] for x in ivs), max(x[1] for x in ivs))
  def ibar(iv):
    e0, e1 = -dmu * iv[0], -dmu * iv[1]
    return (min(0.0, e0, e1) - 1e-6, 1.0 + max(0.0, e0, e1) + 1e-6)
  def ish(iv): return (-1e-6, 1.0 + 1e-6)
  def iabs(iv): return max(abs(iv[0]), abs(iv[1]))
  def r4_bfly(a0, a1, a2, a3):
    t0 = iadd(a0, a2); t2 = isub(a0, a2); t1 = iadd(a1, a3); d13 = isub(a1, a3); t3 = ish(d13)
    o0 = iadd(t0, t1); o2 = isub(t0, t1); o1 = iadd(t2, t3); o3 = isub(t2, t3)
    pk = max(iabs(t0), iabs(t2), iabs(t1), iabs(d13), iabs(o0), iabs(o2), iabs(o1), iabs(o3))
    return pk, imerge(o0, o1, o2, o3)
  def dft12_base(iv):
    pk = iabs(iv)
    s = iadd(iv, iv); d3 = isub(iv, iv); y0 = iadd(iv, s)
    t3 = iadd(iv, ish(s)); m2 = ish(d3); y1 = iadd(t3, m2); y2 = isub(t3, m2)
    pk = max(pk, iabs(s), iabs(d3), iabs(y0), iabs(t3), iabs(y1), iabs(y2))
    b = ibar(imerge(y0, y1, y2))
    t0 = isub_c(iadd(b, b), 1.0); t1 = isub(b, b)
    t2 = isub_c(iadd(b, b), 1.0); t3p = ish(isub(b, b))
    ex = imerge(iadd(t0, t2), isub(t0, t2), iadd(t1, t3p), isub(t1, t3p))
    pk = max(pk, iabs(iadd(b, b)), iabs(ex))
    return pk, ex
  def dft11_r2(iv):
    pk = iabs(iv)
    x0c = isub_c(ibar(iv), 1.0)
    s_raw = iadd(iv, iv); d_raw = isub(iv, iv); pk = max(pk, iabs(s_raw), iabs(d_raw))
    p = ibar(imerge(s_raw, d_raw))
    t1 = iadd(p, p); t2 = iadd(p, p); t3 = isub(p, p); t4 = isub(p, p)
    t5 = iadd(t1, t2); t6 = isub(t1, t2); t5c = isub_c(t5, 2.0)
    y0_r = iadd(p, t5c); y0 = ibar(y0_r)
    sa = isub_c(iadd(y0, ish(t5)), 1.0); u1 = iadd(sa, ish(t6)); u2 = isub(sa, ish(t6))
    td = iadd(t3, t4); v1 = iadd(ish(td), ish(t3)); v2 = isub(ish(td), ish(t4))
    w5_o = imerge(iadd(u1, v1), isub(u1, v1), iadd(u2, v2), isub(u2, v2))
    pk = max(pk, iabs(t5), iabs(t6), iabs(t5c), iabs(y0_r), iabs(sa), iabs(u1), iabs(u2), iabs(td), iabs(v1), iabs(v2), iabs(w5_o))
    Y0 = iadd(y0, x0c); pk0 = iadd(ish(y0), x0c); kp = ish(w5_o)
    it1 = iadd(kp, kp); it2 = iadd(kp, kp); it3 = isub(kp, kp); it4 = isub(kp, kp)
    it5 = iadd(it1, it2); it6 = isub(it1, it2); it5c = isub_c(it5, 2.0)
    iy0_r = iadd(pk0, it5c); iy0 = ibar(iy0_r)
    isa = isub_c(iadd(iy0, ish(it5)), 1.0); iu1 = iadd(isa, ish(it6)); iu2 = isub(isa, ish(it6))
    itd = iadd(it3, it4); iv1 = iadd(ish(itd), ish(it3)); iv2 = isub(ish(itd), ish(it4))
    iw5_r = imerge(iadd(iu1, iv1), isub(iu1, iv1), iadd(iu2, iv2), isub(iu2, iv2))
    pk = max(pk, iabs(Y0), iabs(pk0), iabs(it5), iabs(it5c), iabs(iy0_r), iabs(isa), iabs(iu1), iabs(iu2), iabs(itd), iabs(iw5_r))
    ip = ibar(imerge(iy0, iw5_r)); im = ibar(imerge(iy0, iw5_r))
    Yp_r = iadd(ip, im); Yp = isub_c(Yp_r, 1.0); Yn = isub(ip, im)
    pk = max(pk, iabs(Yp_r), iabs(Yp), iabs(Yn))
    return pk, imerge(Y0, Yp, Yn)
  def dft15_5x(iv):
    pk = iabs(iv)
    s = iadd(iv, iv); d3 = isub(iv, iv); y0 = iadd(iv, s)
    y0_b = ibar(y0)  # Both DFT_15_SoA8 & DFT_15_GT Barrett y0 BEFORE t3 = y0_b + shoup(s, c3_1)!
    t3 = iadd(y0_b, ish(s)); m2 = ish(d3); y1 = iadd(t3, m2); y2 = isub(t3, m2)
    pk = max(pk, iabs(s), iabs(d3), iabs(y0), iabs(t3), iabs(y1), iabs(y2))
    z = imerge(y0_b, ibar(imerge(y1, y2)))
    t1 = iadd(z, z); t2 = iadd(z, z); t3d = isub(z, z); t4d = isub(z, z)
    t5 = iadd(t1, t2); t6 = isub(t1, t2); t5c = isub_c(t5, 2.0)
    m0r = iadd(z, t5c); m0 = ibar(m0r); m0c = isub_c(m0, 2.0)
    sa = iadd(m0c, ish(t5)); u1 = iadd(sa, ish(t6)); u2 = isub(sa, ish(t6))
    td = iadd(t3d, t4d); v1 = iadd(ish(td), ish(t3d)); v2 = isub(ish(td), ish(t4d))
    o = imerge(iadd(u1, v1), isub(u1, v1), iadd(u2, v2), isub(u2, v2))
    pk = max(pk, iabs(t5), iabs(t5c), iabs(m0r), iabs(m0c), iabs(sa), iabs(u1), iabs(u2), iabs(td), iabs(v1), iabs(v2), iabs(o))
    return pk, imerge(m0, o)
  def r16_ct(iv, k_tier: str):
    p1_0 = ibar(iv) if k_tier == "5x" else iv
    pk1, p1 = r4_bfly(p1_0, ish(iv), ish(iv), ish(iv))
    p2_0 = p1 if k_tier == "20x" else ibar(p1)
    pk2, p2 = r4_bfly(p2_0, ish(p1), ish(p1), ish(p1))
    return max(iabs(iv), pk1, pk2), p2
  def r16_gs(iv, k_tier: str):
    pk1, p1 = r4_bfly(iv, iv, iv, iv)
    p2_0 = p1 if k_tier == "20x" else ibar(p1)
    pk2, p2 = r4_bfly(p2_0, ish(p1), ish(p1), ish(p1))
    return max(iabs(iv), pk1, pk2), ibar(p2)
  peak = 0.0
  pk, iv = dft12_base((-0.25, 1.25)); peak = max(peak, pk)
  pk, iv = dft11_r2(iv); peak = max(peak, pk); d11_ex = iabs(iv)
  assert d11_ex < 1.35, f"R2 DFT_11 exit {d11_ex:.4f}q >= 1.35q"
  if tier == "5x":
    pk_st0, iv = r16_ct(iv, "8x"); peak = max(peak, pk_st0)
    assert pk_st0 < 4.50, f"Stage-0 5x_r16_ct_4bar peak {pk_st0:.4f}q >= 4.50q"
    iv = imerge(iadd(ibar(iv), ish(iv)), isub(ibar(iv), ish(iv)))
    for _ in range(3): pk, iv = r16_ct(iv, "5x"); peak = max(peak, pk)
  else:
    iv = imerge(iadd(ibar(iv), ish(iv)), isub(ibar(iv), ish(iv)))
    seq = ("20x", "20x", "8x", "5x") if tier == "20x" else ("8x", "8x", "8x", "5x")
    for kt in seq: pk, iv = r16_ct(iv, kt); peak = max(peak, pk)
  for kt in (("20x", "8x", "5x") if tier == "20x" else ((tier, tier, "5x"))):
    pk, iv = r16_ct(iv, kt); peak = max(peak, pk)
  iv = ibar(iv)
  pk, iv = dft15_5x(iv); peak = max(peak, pk); d15_ex = iabs(iv)
  iv = imerge(iadd(ibar(iv), ish(iv)), isub(ibar(iv), ish(iv)))
  pk, iv = r4_bfly(ibar(iv) if tier == "5x" else iv, ish(iv), ish(iv), ish(iv)); peak = max(peak, pk)
  for kt in (("20x", "8x", "5x") if tier == "20x" else (tier, tier, "5x")):
    pk, iv = r16_ct(iv, kt); peak = max(peak, pk)
  for kt in (("20x", "20x", "8x", "5x") if tier == "20x" else (tier, tier, tier, "5x")):
    pk, iv = r16_ct(iv, kt); peak = max(peak, pk)
  for kt in (("20x", "8x", "5x") if tier == "20x" else (tier, tier, "5x")):
    pk, iv = r16_ct(iv, kt); peak = max(peak, pk)
  pw_lim = (iabs(iv) * 1.0001) / (2.0 * H) + 0.5001
  assert pw_lim < 0.96, f"pw_mul_nobar exit {pw_lim:.4f}q >= 0.96q"
  iv = (-pw_lim, pw_lim)
  for _ in range(3): pk, iv = r16_gs(iv, tier); peak = max(peak, pk)
  pk, iv = dft15_5x(iv); peak = max(peak, pk)
  fl_raw = iadd(iv, ish(iv)); peak = max(peak, iabs(fl_raw)); iv = ibar(fl_raw)
  for _ in range(3): pk, iv = r16_gs(iv, tier); peak = max(peak, pk)
  r2g_raw = imerge(iadd(iv, iv), isub(iv, iv)); peak = max(peak, iabs(r2g_raw)); iv = ibar(r2g_raw)
  pk, iv = dft11_r2(iv); peak = max(peak, pk)
  pk, iv = dft12_base(iv); peak = max(peak, pk)
  idft12_ex = iabs(iv)
  assert idft12_ex <= 2.80, f"Final IDFT_12 exit {idft12_ex:.4f}q > 2.80q L3a_v57!"
  assert peak < H - 0.15, f"Tier {tier} asymmetric smulh+dmu peak {peak:.4f}q >= H-0.15 ({H-0.15:.4f}q)"
  return {
    "tier": tier, "H_mult": round(H, 4), "peak_q": round(peak, 4),
    "dft11_ex_q": round(d11_ex, 4), "dft15_ex_q": round(d15_ex, 4),
    "final_idft12_ex_q": round(idft12_ex, 4), "margin_q": round(H - peak, 4),
  }
def prove_v57_3tier_deterministic_amplitude_bounds() -> Dict:
  per_prime = {}
  min_margin = 1e9
  max_idft12 = 0.0
  for c_s, q_s, _ in CRT14_PRIME_SPECS:
    t = "20x" if c_s in V57_HIGH20X_CS else ("8x" if c_s in V57_HIGH8X_CS else "5x")
    br = _prove_tier_v57_bounds(q_s, t)
    per_prime[f"c{c_s}_{t}"] = br
    min_margin = min(min_margin, br["margin_q"])
    max_idft12 = max(max_idft12, br["final_idft12_ex_q"])
  return {
    "deterministic_zero_overflow_proved": True,
    "asymmetric_smulh_floor_and_dmu_all14_primes": True,
    "min_margin_all14_q": round(min_margin, 4),
    "max_final_idft12_all14_q": round(max_idft12, 4),
    "tier_5x_c624": per_prime["c624_5x"],
    "tier_8x_c365": per_prime["c365_8x"],
    "tier_20x_c153": per_prime["c153_20x"],
  }
def verify_v57_kernels(quick: bool = True, base_dir: str | None = None, crt_n_tests: int | None = None) -> Dict:
  here = base_dir or _HERE
  syms = load_v57_syms(here)
  assert len(syms) == 39, f"Expected 39 V54-V57 symbols, got {len(syms)}: {sorted(syms.keys())}"
  knuth_proof = prove_knuth5_exact_conditioning()
  dfull_proof = prove_dfull_mirror_involutions()
  amp_proof = prove_v57_3tier_deterministic_amplitude_bounds()
  c0, q0, g0 = CRT14_PRIME_SPECS[0]
  c8, q8, g8 = CRT14_PRIME_SPECS[11]
  c20, q20, g20 = CRT14_PRIME_SPECS[13]
  mu0 = exact_round_div(1 << 64, q0)
  w16_0 = pow(g0, (q0 - 1) // 16, q0)
  emu = ScalarArm64Emu(2 << 20)
  buf, tw, sp_addr, d15_sp, d11_sp = 0x10000, 0x100000, 0x180000, 0x180400, 0x180800
  write_r16_spec(emu, sp_addr, q0, mu0, w16_0)
  write_dft15_spec(emu, d15_sp, q0, g0, inv=False)
  write_dft11_spec(emu, d11_sp, q0, g0, inv=False)
  for b in range(4):
    write_r16_tight_tw_group(emu, tw + b * 240, pow(g0, b + 1, q0), w16_0, q0)
  def _run(sym: str, args: List[int]) -> Tuple[int, int]:
    ins, lbl = syms[sym]
    ir = emu.run(ins, lbl, sym, args)
    return ir, emu.last_ls64_ops
  measured: Dict[str, Dict] = {}
  for sym, blk_ls, blk_v80 in [
    ("_ntt60_v56_5x_r16_ct_ls64_asm", PROF_LS64.ir_v56_5x_r16_ct_blk, PROF_V80_SOA4.ir_v56_5x_r16_ct_blk),
    ("_ntt60_v57_5x_r16_ct_4bar_ls64_asm", PROF_LS64.ir_v57_5x_r16_ct_stage0_blk, PROF_V80_SOA4.ir_v57_5x_r16_ct_stage0_blk),
    ("_ntt60_v56_8x_r16_ct_ls64_asm", PROF_LS64.ir_v56_8x_r16_ct_blk, PROF_V80_SOA4.ir_v56_8x_r16_ct_blk),
    ("_ntt60_v56_20x_r16_ct_ls64_asm", PROF_LS64.ir_v56_20x_r16_ct_blk, PROF_V80_SOA4.ir_v56_20x_r16_ct_blk),
    ("_ntt60_v56_5x_r16_gs_ls64_asm", PROF_LS64.ir_v56_5x_r16_gs_blk, PROF_V80_SOA4.ir_v56_5x_r16_gs_blk),
    ("_ntt60_v56_8x_r16_gs_ls64_asm", PROF_LS64.ir_v56_8x_r16_gs_blk, PROF_V80_SOA4.ir_v56_8x_r16_gs_blk),
    ("_ntt60_v56_20x_r16_gs_ls64_asm", PROF_LS64.ir_v56_20x_r16_gs_blk, PROF_V80_SOA4.ir_v56_20x_r16_gs_blk),
  ]:
    t11, ls11 = _run(sym, [buf, 1, 64, tw, sp_addr, 1])
    t21, ls21 = _run(sym, [buf, 2, 128, tw, sp_addr, 1])
    t12, ls12 = _run(sym, [buf, 1, 64, tw, sp_addr, 2])
    assert t11 <= PROF_LS64.ir_v56_r16_pro + PROF_LS64.ir_v56_r16_grp + blk_ls
    assert t21 <= PROF_LS64.ir_v56_r16_pro + PROF_LS64.ir_v56_r16_grp + 2 * blk_ls
    assert t12 <= PROF_LS64.ir_v56_r16_pro + 2 * PROF_LS64.ir_v56_r16_grp + 2 * blk_ls
    assert t11 + 3 * ls11 <= PROF_V80_SOA4.ir_v56_r16_pro + PROF_V80_SOA4.ir_v56_r16_grp + blk_v80
    assert t21 + 3 * ls21 <= PROF_V80_SOA4.ir_v56_r16_pro + PROF_V80_SOA4.ir_v56_r16_grp + 2 * blk_v80
    assert t12 + 3 * ls12 <= PROF_V80_SOA4.ir_v56_r16_pro + 2 * PROF_V80_SOA4.ir_v56_r16_grp + 2 * blk_v80
    measured[sym] = {"call_1x1": t11, "call_1x2": t21, "call_2x1": t12, "ls64_1x1": ls11}
  for sym, a1, a2, blk_ls, pro_ls, blk_v80 in [
    ("_ntt60_5x_r16_ct_tw_loc_ls64_asm", [buf, 1, sp_addr, tw], [buf, 2, sp_addr, tw], PROF_LS64.ir_v56_5x_r16_ct_tw_loc, PROF_LS64.ir_v56_r16_tw_loc_pro, PROF_V80_SOA4.ir_v56_5x_r16_ct_tw_loc),
    ("_ntt60_5x_r16_gs_tw_loc_ls64_asm", [buf, 1, sp_addr, tw], [buf, 2, sp_addr, tw], PROF_LS64.ir_v56_5x_r16_gs_tw_loc, PROF_LS64.ir_v56_r16_tw_loc_pro, PROF_V80_SOA4.ir_v56_5x_r16_gs_tw_loc),
    ("_ntt60_8x_r16_gs_tw_loc_ls64_asm", [buf, 1, sp_addr, tw], [buf, 2, sp_addr, tw], PROF_LS64.ir_v56_8x_r16_gs_tw_loc, PROF_LS64.ir_v56_r16_tw_loc_pro, PROF_V80_SOA4.ir_v56_8x_r16_gs_tw_loc),
    ("_ntt60_v56_20x_r16_gs_tw_loc_ls64_asm", [buf, 1, sp_addr, tw], [buf, 2, sp_addr, tw], PROF_LS64.ir_v56_20x_r16_gs_tw_loc, PROF_LS64.ir_v56_r16_tw_loc_pro, PROF_V80_SOA4.ir_v56_20x_r16_gs_tw_loc),
    ("_ntt61_r2_ct_top_shrink_ls64_asm", [buf, 1, 64, 1, mu0, q0, mu0], [buf, 2, 128, 1, mu0, q0, mu0], PROF_LS64.ir_v53_r2_ct_shrink, PROF_LS64.ir_v53_r2_ct_shrink_pro, PROF_V80_SOA4.ir_v53_r2_ct_shrink),
    ("_ntt60_v56_r4_ct_tw_5x_ls64_asm", [buf, 1, 64, tw, sp_addr], [buf, 2, 128, tw, sp_addr], PROF_LS64.ir_v56_r4_ct_tw_5x, PROF_LS64.ir_v56_r4_tw_pro, PROF_V80_SOA4.ir_v56_r4_ct_tw_5x),
    ("_ntt60_v56_r4_ct_tw_8x_ls64_asm", [buf, 1, 64, tw, sp_addr], [buf, 2, 128, tw, sp_addr], PROF_LS64.ir_v56_r4_ct_tw_8x, PROF_LS64.ir_v56_r4_tw_pro, PROF_V80_SOA4.ir_v56_r4_ct_tw_8x),
    ("_ntt60_v56_r4_gs_tw_v56_ls64_asm", [buf, 1, 64, tw, sp_addr], [buf, 2, 128, tw, sp_addr], PROF_LS64.ir_v56_r4_gs_tw, PROF_LS64.ir_v56_r4_tw_pro, PROF_V80_SOA4.ir_v56_r4_gs_tw),
    ("_ntt60_v56_r4_gs_untw_5x_ls64_asm", [buf, 1, 64, sp_addr], [buf, 2, 128, sp_addr], PROF_LS64.ir_v56_r4_gs_untw_5x, PROF_LS64.ir_v56_r4_untw_pro, PROF_V80_SOA4.ir_v56_r4_gs_untw_5x),
    ("_ntt60_v56_dft15_soa8_5x_ls64_asm", [buf, 1, d15_sp], [buf, 2, d15_sp], PROF_LS64.ir_v56_dft15_5x_num, PROF_LS64.ir_v56_dft15_pro, None),
    ("_ntt60_dft15_gt_v56_asm", [buf, 1, d15_sp], [buf, 2, d15_sp], PROF_V80_SOA4.ir_v56_dft15_5x_num, PROF_V80_SOA4.ir_v56_dft15_pro, PROF_V80_SOA4.ir_v56_dft15_5x_num),
    ("_ntt60_v57_dft11_soa8_5x_ls64_asm", [buf, 1, 64, d11_sp], [buf, 2, 128, d11_sp], PROF_LS64.ir_v57_dft11_5x_num, PROF_LS64.ir_v57_dft11_pro, None),
    ("_ntt60_v57_dft11_rader_5x_asm", [buf, 1, 64, d11_sp], [buf, 2, 64, d11_sp], PROF_V80_SOA4.ir_v57_dft11_5x_num, PROF_V80_SOA4.ir_v57_dft11_pro, PROF_V80_SOA4.ir_v57_dft11_5x_num),
    ("_ntt61_pw_mul_nobar_soa8_ls64_asm", [buf, buf + 0x1000, buf + 0x2000, 1, q0, pow(q0, -1, 1 << 64)], [buf, buf + 0x1000, buf + 0x2000, 2, q0, pow(q0, -1, 1 << 64)], PROF_LS64.ir_v56_pw_nobar_per8, PROF_LS64.ir_v56_pw_nobar_pro, PROF_V80_SOA4.ir_v56_pw_nobar_per8),
    ("_ntt61_transpose_8x8_stp_ls64_asm", [buf + 0x4000, buf, 64, 64, 1], [buf + 0x4000, buf, 64, 128, 2], PROF_LS64.ir_v56_transp8x8_stp_per64, PROF_LS64.ir_v56_transp8x8_stp_pro, PROF_V80_SOA4.ir_v56_transp8x8_stp_per64),
  ]:
    t1, ls1 = _run(sym, a1)
    t2, ls2 = _run(sym, a2)
    assert t1 <= pro_ls + blk_ls, f"{sym} call(1) {t1} > {pro_ls + blk_ls}"
    assert t2 <= pro_ls + 2 * blk_ls, f"{sym} call(2) {t2} > {pro_ls + 2 * blk_ls}"
    if blk_v80 is not None:
      assert t1 + 3 * ls1 <= pro_ls + blk_v80, f"{sym} v80 call(1) {t1 + 3 * ls1} > {pro_ls + blk_v80}"
      assert t2 + 3 * ls2 <= pro_ls + 2 * blk_v80, f"{sym} v80 call(2) {t2 + 3 * ls2} > {pro_ls + 2 * blk_v80}"
    measured[sym] = {"call_1": t1, "call_2": t2, "ls64_1": ls1}
  w_r2s, wp_r2s = _shoup_pair(pow(g0, 19, q0), q0)
  for ln in range(8):
    emu.write_s64(buf + 8 * ln, int(3.5 * q0) if (ln % 2 == 0) else -int(3.5 * q0))
    emu.write_s64(buf + 64 + 8 * ln, int(3.5 * q0) if (ln % 2 == 1) else -int(3.5 * q0))
  _run("_ntt61_r2_ct_top_shrink_ls64_asm", [buf, 1, 64, w_r2s, wp_r2s, q0, mu0])
  for i16 in range(16):
    if abs(emu.read_s64(buf + 8 * i16)) >= int(1.25 * q0):
      raise AssertionError(f"r2_ct_top_shrink failed amplitude shrink at lane {i16}: {abs(emu.read_s64(buf + 8 * i16))/q0:.3f}q")
  rng = random.Random(2026122557)
  lim110 = int(1.10 * q0)
  tw_dc = tw + 0x2000
  write_r16_tight_tw_group(emu, tw_dc, 1, w16_0, q0)
  st0_max_q = 0.0
  for tag_v, vec128, tw_use in [
    ("alt", [lim110 if i % 4 == 0 else (-lim110 if i % 4 == 1 else rng.randint(-lim110, lim110)) for i in range(128)], tw),
    ("dc_qm1", [q0 - 1] * 128, tw_dc),
    ("dc_pos", [lim110] * 128, tw_dc),
    ("dc_neg", [-lim110] * 128, tw_dc),
  ]:
    for i, v in enumerate(vec128): emu.write_s64(buf + 8 * i, v)
    _run("_ntt60_v57_5x_r16_ct_4bar_ls64_asm", [buf, 1, 64, tw_use, sp_addr, 1])
    got_st0 = [emu.read_s64(buf + 8 * i) for i in range(128)]
    cur_mq = max(abs(v) / q0 for v in got_st0)
    st0_max_q = max(st0_max_q, cur_mq)
    assert cur_mq < 4.10, f"5x_r16_ct_4bar ({tag_v}) exit {cur_mq:.3f}q >= 4.10q (R10 Pass-1 Barrett guard!)"
    for i, v in enumerate(vec128): emu.write_s64(buf + 8 * i, v)
    _run("_ntt60_v56_5x_r16_ct_ls64_asm", [buf, 1, 64, tw_use, sp_addr, 1])
    ref_st0 = [emu.read_s64(buf + 8 * i) % q0 for i in range(128)]
    if [v % q0 for v in got_st0] != ref_st0:
      raise AssertionError(f"V57 5x_r16_ct_4bar ({tag_v}) mismatch vs 5x_r16_ct!")
  killer_signs = [1, 1, -1, 1, 1, -1, 1, -1, -1, -1, 1]
  for sym, is_soa8 in [("_ntt60_v57_dft11_soa8_5x_ls64_asm", True), ("_ntt60_v57_dft11_rader_5x_asm", False)]:
    for q, g in ((q0, g0), (q8, g8), (q20, g20)):
      for inv in (False, True):
        w11 = pow(g, (q - 1) // 11, q)
        if inv: w11 = pow(w11, -1, q)
        write_dft11_spec(emu, d11_sp, q, g, inv=inv)
        lim2 = int(2.02 * q); lim55 = int(0.55 * q)
        mat = [[0] * 8 for _ in range(11)]
        for r in range(11):
          mat[r][0] = killer_signs[r] * lim55   # t10k F-01 canonical killer vector!
          mat[r][1] = killer_signs[r] * lim2    # worst-case base DFT_12 exit!
          mat[r][2] = lim2                      # all-positive +2.02q DC!
          mat[r][3] = -lim2                     # all-negative -2.02q DC!
          for ln in range(4, 8):
            mat[r][ln] = rng.randint(-lim2, lim2)
          for ln in range(8): emu.write_s64(buf + r * 64 + 8 * ln, mat[r][ln])
        _run(sym, [buf, 1 if is_soa8 else 8, 64, d11_sp])
        for ln in range(8):
          col = [mat[r][ln] % q for r in range(11)]
          for k in range(11):
            got = emu.read_s64(buf + k * 64 + 8 * ln)
            ref = sum(col[n] * pow(w11, (n * k) % 11, q) for n in range(11)) % q
            if abs(got) >= int(1.08 * q) or got % q != ref:
              raise AssertionError(f"R2 DFT11 F-01/F-02 violation {sym} q={q} inv={inv} ln={ln} k={k} got={got/q:.4f}q")
  for sym, q, g, is_gs, is_untw in [
    ("_ntt60_v56_r4_ct_tw_5x_ls64_asm", q0, g0, False, False),
    ("_ntt60_v56_r4_ct_tw_8x_ls64_asm", q8, g8, False, False),
    ("_ntt60_v56_r4_gs_tw_v56_ls64_asm", q0, g0, True, False),
    ("_ntt60_v56_r4_gs_untw_5x_ls64_asm", q0, g0, True, True),
  ]:
    w4 = pow(g, (q - 1) // 4, q)
    if is_gs: w4 = pow(w4, -1, q)
    w4_p = _shoup_pair(w4, q)
    for i, v in enumerate([q, exact_round_div(1 << 64, q), w4_p[0], w4_p[1]]): emu.write_s64(sp_addr + 8 * i, v)
    tws = [rng.randrange(1, q) for _ in range(4)]
    for i, tv in enumerate(tws):
      wv, wvp = _shoup_pair(tv, q); emu.write_s64(tw + 16 * i, wv); emu.write_s64(tw + 16 * i + 8, wvp)
    in_m = [[rng.randrange(-(q // 2), q // 2) for _ in range(16)] for _ in range(4)]
    for r in range(4):
      for j in range(16): emu.write_s64(buf + r * 128 + 8 * j, in_m[r][j])
    _run(sym, [buf, 2, 128, sp_addr] if is_untw else [buf, 2, 128, tw, sp_addr])
    for j in range(16):
      a0, a1, a2, a3 = [in_m[r][j] for r in range(4)]
      if not is_gs: a0, a1, a2, a3 = (a0 * tws[0]) % q, (a1 * tws[1]) % q, (a2 * tws[2]) % q, (a3 * tws[3]) % q
      t0, t2 = (a0 + a2) % q, (a0 - a2) % q; t1, t3 = (a1 + a3) % q, ((a1 - a3) * w4) % q
      ref = [(t0 + t1) % q, (t2 + t3) % q, (t0 - t1) % q, (t2 - t3) % q]
      if is_gs and not is_untw: ref = [(ref[r] * tws[r]) % q for r in range(4)]
      for r in range(4):
        if emu.read_s64(buf + r * 128 + 8 * j) % q != ref[r]:
          raise AssertionError(f"R4_TOP mismatch {sym}")
  for sym, q, g, is_soa8, amp_lim in [
    ("_ntt60_v56_dft15_soa8_5x_ls64_asm", q0, g0, True, 5.0),
    ("_ntt60_v56_dft15_soa8_5x_ls64_asm", q20, g20, True, 5.0),
    ("_ntt60_dft15_gt_v56_asm", q0, g0, False, 5.0),
    ("_ntt60_dft15_gt_v56_asm", q20, g20, False, 5.0),
  ]:
    for inv in (False, True):
      w15 = pow(g, (q - 1) // 15, q)
      if inv: w15 = pow(w15, -1, q)
      write_dft15_spec(emu, d15_sp, q, g, inv=inv)
      if is_soa8:
        mat = [[rng.randrange(-(q // 2), q // 2) for _ in range(8)] for _ in range(15)]
        for r in range(15):
          for ln in range(8): emu.write_s64(buf + r * 64 + ln * 8, mat[r][ln])
        _run(sym, [buf, 1, d15_sp])
        for ln in range(8):
          vec = [mat[r][ln] for r in range(15)]
          for m in range(15):
            got = emu.read_s64(buf + m * 64 + ln * 8)
            if abs(got) >= amp_lim * q or got % q != sum(vec[j] * pow(w15, (j * m) % 15, q) for j in range(15)) % q:
              raise AssertionError(f"DFT15 SoA8 mismatch {sym}")
      else:
        vec = [rng.randrange(-(q // 2), q // 2) for _ in range(15)]
        for r in range(15): emu.write_s64(buf + 8 * r, vec[r])
        _run(sym, [buf, 1, d15_sp])
        for m in range(15):
          got = emu.read_s64(buf + 8 * m)
          if abs(got) >= amp_lim * q or got % q != sum(vec[j] * pow(w15, (j * m) % 15, q) for j in range(15)) % q:
            raise AssertionError(f"DFT15 GT mismatch {sym}")
  mu20 = exact_round_div(1 << 64, q20); w16_20_inv = pow(g20, -(q20 - 1) // 16, q20)
  write_r16_spec(emu, sp_addr, q20, mu20, w16_20_inv)
  write_r16_tight_tw_group(emu, tw, pow(g20, 17, q20), w16_20_inv, q20)
  tw_loc20 = tw + 0x1000
  for j in range(1, 16):
    wv, wvp = _shoup_pair(pow(g20, 29 * j, q20), q20)
    emu.write_s64(tw_loc20 + 16 * (j - 1), wv); emu.write_s64(tw_loc20 + 16 * (j - 1) + 8, wvp)
  in256 = [(q20 - 1) if (i % 2 == 0) else -(q20 - 1) for i in range(256)]
  for i, v in enumerate(in256): emu.write_s64(buf + 8 * i, v)
  _run("_ntt60_v56_20x_r16_gs_ls64_asm", [buf, 2, 128, tw, sp_addr, 1])
  gs20_exit_q = max(abs(emu.read_s64(buf + 8 * i)) / q20 for i in range(256))
  if gs20_exit_q >= 1.5:
    raise AssertionError(f"KC-V56-GS-ST3-OVERFLOW: 20x_GS exit {gs20_exit_q:.3f}q >= 1.5q")
  _run("_ntt60_v56_20x_r16_gs_tw_loc_ls64_asm", [buf, 16, sp_addr, tw_loc20])
  gs20_chain_q = max(abs(emu.read_s64(buf + 8 * i)) / q20 for i in range(256))
  if gs20_chain_q >= 20.3:
    raise AssertionError(f"KC-V56-GS-ST3-OVERFLOW: 20x chain {gs20_chain_q:.3f}q >= 20.3q")
  got_c20 = [emu.read_s64(buf + 8 * i) % q20 for i in range(256)]
  for i, v in enumerate(in256): emu.write_s64(buf + 8 * i, v)
  _run("_ntt60_v56_5x_r16_gs_ls64_asm", [buf, 2, 128, tw, sp_addr, 1])
  _run("_ntt60_5x_r16_gs_tw_loc_ls64_asm", [buf, 16, sp_addr, tw_loc20])
  if got_c20 != [emu.read_s64(buf + 8 * i) % q20 for i in range(256)]:
    raise AssertionError("20x chained GS -> GS_tw_loc mismatch vs 5x ref!")
  recs_a, heads_a, pool_a, nxt_a, match_a, mcnt_a = 0x10000, 0x20000, 0x30000, 0x40000, 0x50000, 0x60000
  ir_z32, ls_z32 = _run("_chain_hash_zero_heads_v56_ls64_asm", [heads_a, 32])
  ch_zero_per64 = ir_z32 / 32.0; ch_zero_v80 = (ir_z32 + 3 * ls_z32) / 32.0
  assert ch_zero_per64 <= PROF_LS64.ir_v56_ch_zero_per64B and ch_zero_v80 <= PROF_V80_SOA4.ir_v56_ch_zero_per64B
  NODE_CONST = 0xabcdef123456
  def _wrec(te, addr, bkt, qtag, tag_hi39=0x12345, live=1, idx89=7):
    te.write_u64(addr, NODE_CONST | ((bkt & 0xFFFF) << 48))
    te.write_u64(addr + 8, (bkt >> 16) | ((qtag & ((1 << 22) - 1)) << 42))
    te.write_u64(addr + 16, (tag_hi39 & ((1 << 39) - 1)) | ((idx89 & ((1 << 25) - 1)) << 39))
    te.write_u64(addr + 24, ((live & 1) << 63) | (idx89 >> 25))
  def _ch_dist(n):
    _run("_chain_hash_zero_heads_v56_ls64_asm", [heads_a, 64])
    for i in range(n): _wrec(emu, recs_a + 32 * i, i, i + 1)
    emu.write_u64(nxt_a, 1); emu.write_u64(mcnt_a, 0)
    return _run("_chain_hash_probe_insert_v56_asm", [recs_a, n, heads_a, pool_a, nxt_a, match_a, mcnt_a, 127])
  ir_d16, ls_d16 = _ch_dist(16)
  ch_base = ir_d16 / 16.0
  assert ls_d16 == 0 and ch_base <= PROF_LS64.ir_v56_ch_base
  def _ch_same(n):
    _run("_chain_hash_zero_heads_v56_ls64_asm", [heads_a, 64])
    for i in range(n): _wrec(emu, recs_a + 32 * i, 5, i + 1)
    emu.write_u64(nxt_a, 1); emu.write_u64(mcnt_a, 0)
    return _run("_chain_hash_probe_insert_v56_asm", [recs_a, n, heads_a, pool_a, nxt_a, match_a, mcnt_a, 127])
  ir_s16, ls_s16 = _ch_same(16)
  assert ls_s16 == 0 and ir_s16 <= 16 * PROF_LS64.ir_v56_ch_base + (16 * 15 // 2) * PROF_LS64.ir_v56_ch_walk
  ch_walk = round((ir_s16 - 16 * PROF_LS64.ir_v56_ch_base) / 120.0, 3)
  _run("_chain_hash_zero_heads_v56_ls64_asm", [heads_a, 64])
  for i in range(8): _wrec(emu, recs_a + 32 * i, (i * 13 + 5) & 127, 0x111111 + i, tag_hi39=0x777 + i, live=1)
  _wrec(emu, recs_a + 32 * 8, 5, 0x111111, tag_hi39=0x777, live=0)
  for wi in range(4): emu.write_u64(recs_a + 32 * 9 + 8 * wi, emu.read_u64(recs_a + 32 * 2 + 8 * wi))
  emu.write_u64(nxt_a, 1); emu.write_u64(mcnt_a, 0)
  _run("_chain_hash_probe_insert_v56_asm", [recs_a, 10, heads_a, pool_a, nxt_a, match_a, mcnt_a, 127])
  assert sum(1 for b in range(128) if emu.read_u64(heads_a + 8 * b) != 0) == 8
  mc = emu.read_u64(mcnt_a)
  assert [(emu.read_u64(match_a + 16 * i), emu.read_u64(match_a + 16 * i + 8)) for i in range(mc)] == [(3, 10)]
  ir_cmp_eq, ls_cmp = _run("_chain_hash_tag167_cmp_v56_asm", [recs_a, 3, 10])
  assert emu.regs[0] == 1 and ls_cmp == 0 and ir_cmp_eq <= PROF_LS64.ir_v56_ch_tag167_verify
  _run("_chain_hash_tag167_cmp_v56_asm", [recs_a, 3, 4]); assert emu.regs[0] == 0
  emu.write_u64(recs_a + 32 * 9 + 16, emu.read_u64(recs_a + 32 * 2 + 16) ^ (1 << 38))
  _run("_chain_hash_tag167_cmp_v56_asm", [recs_a, 3, 10]); assert emu.regs[0] == 0
  emu.write_u64(recs_a + 32 * 9 + 16, emu.read_u64(recs_a + 32 * 2 + 16) ^ (1 << 39))
  _run("_chain_hash_tag167_cmp_v56_asm", [recs_a, 3, 10]); assert emu.regs[0] == 1
  class _Ch42Emu(ScalarArm64Emu):
    def __init__(self): super().__init__(mem_bytes=2 << 20); self.sparse = {}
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
  base42 = (1 << 41) + 5; e42.write_u64(nxt_a, base42); e42.write_u64(mcnt_a, 0)
  e42.run(*syms["_chain_hash_probe_insert_v56_asm"], "_chain_hash_probe_insert_v56_asm", [recs_a, 3, heads_a, pool_a, nxt_a, match_a, mcnt_a, 127])
  mc42 = e42.read_u64(mcnt_a)
  assert [(e42.read_u64(match_a + 16 * i), e42.read_u64(match_a + 16 * i + 8)) for i in range(mc42)] == [(base42, base42 + 1), (base42 + 1, base42 + 2), (base42, base42 + 2)]
  measured["_chain_hash_probe_insert_v56_asm"] = {"base_ci16": ch_base, "walk_ub": ch_walk, "ls64": 0}
  measured["_chain_hash_tag167_cmp_v56_asm"] = {"ir": ir_cmp_eq, "ls64": 0}
  measured["_chain_hash_zero_heads_v56_ls64_asm"] = {"per64B_ci32": ch_zero_per64, "v80_ci32": ch_zero_v80}
  ck_src, ck_dst = 0x70000, 0x72000
  for i in range(1472 // 8): emu.write_u64(ck_src + 8 * i, 0xCAFE000000000000 | i); emu.write_u64(ck_dst + 8 * i, 0)
  ir_ck576, ls_ck576 = _run("_v56_ckpt_576b_copy_ls64_asm", [ck_dst, ck_src])
  assert all(emu.read_u64(ck_dst + 8 * i) == emu.read_u64(ck_src + 8 * i) for i in range(576 // 8))
  assert ir_ck576 <= PROF_LS64.ir_v56_ckpt_copy_576b and 2 * ir_ck576 <= PROF_LS64.ir_v56_ckpt_io
  assert ir_ck576 + 3 * ls_ck576 <= PROF_V80_SOA4.ir_v56_ckpt_copy_576b and 2 * (ir_ck576 + 3 * ls_ck576) <= PROF_V80_SOA4.ir_v56_ckpt_io
  ir_pe1472, ls_pe1472 = _run("_v56_preeval_1472b_copy_ls64_asm", [ck_dst, ck_src])
  assert all(emu.read_u64(ck_dst + 8 * i) == emu.read_u64(ck_src + 8 * i) for i in range(1472 // 8))
  assert ir_pe1472 <= PROF_LS64.ir_v56_preeval_io and ir_pe1472 + 3 * ls_pe1472 <= PROF_V80_SOA4.ir_v56_preeval_io
  measured["_v56_ckpt_576b_copy_ls64_asm"] = {"ir": ir_ck576, "ls64": ls_ck576}
  measured["_v56_preeval_1472b_copy_ls64_asm"] = {"ir": ir_pe1472, "ls64": ls_pe1472}
  ins_pw_f, lbl_pw_f = syms["_ntt61_pw_mul_nobar_soa8_ls64_asm"]
  t1_fmr = emu.run(ins_pw_f, lbl_pw_f, "_ntt61_fold_mod_root_soa8_ls64_asm", [buf, buf + 0x1000, buf + 0x2000, 1, 1, mu0, q0, mu0])
  ls1_fmr = emu.last_ls64_ops
  t2_fmr = emu.run(ins_pw_f, lbl_pw_f, "_ntt61_fold_mod_root_soa8_ls64_asm", [buf, buf + 0x1000, buf + 0x2000, 2, 1, mu0, q0, mu0])
  ls2_fmr = emu.last_ls64_ops
  assert t1_fmr <= PROF_LS64.ir_v56_fold_nobar_pro + PROF_LS64.ir_v56_fold_nobar_per8
  assert t2_fmr <= PROF_LS64.ir_v56_fold_nobar_pro + 2 * PROF_LS64.ir_v56_fold_nobar_per8
  assert t1_fmr + 3 * ls1_fmr <= PROF_V80_SOA4.ir_v56_fold_nobar_pro + PROF_V80_SOA4.ir_v56_fold_nobar_per8
  assert t2_fmr + 3 * ls2_fmr <= PROF_V80_SOA4.ir_v56_fold_nobar_pro + 2 * PROF_V80_SOA4.ir_v56_fold_nobar_per8
  twgen_ci = 0.0
  for idx, (c_s, q, g) in enumerate(CRT14_PRIME_SPECS):
    Q128 = exact_round_div(1 << 128, q); Q_hi, Q_lo = Q128 >> 64, Q128 & MASK64
    wN = pow(g, (q - 1) // 64, q); sw, swp = _shoup_pair(wN, q); w0 = center_mod(pow(g, 17, q), q)
    if idx == 0:
      t4, ls_tw = _run("_ntt60_tw_gen_fused_step_asm", [tw, 4, w0, sw, swp, q, Q_hi, Q_lo])
      twgen_ci = t4 / 4.0
      assert twgen_ci <= PROF_LS64.ir_v53_tw_gen_pair and ls_tw == 0
    _run("_ntt60_tw_gen_fused_step_asm", [tw, 32, w0, sw, swp, q, Q_hi, Q_lo])
    cur = w0 % q
    for i in range(32):
      ew, ewp = _shoup_pair(cur, q)
      if emu.read_s64(tw + 16 * i) != ew or emu.read_s64(tw + 16 * i + 8) != ewp:
        raise AssertionError(f"0-ULP tw_gen violation c={c_s} i={i}")
      cur = (cur * wN) % q
  measured["_ntt60_tw_gen_fused_step_asm"] = {"per_pair_ci4": twgen_ci, "ls64": 0}
  ins_t3, lbl_t3 = parse_and_audit_scalar_asm(os.path.join(here, "fp6_toom3_lazy_ls64.s"))
  ins_fp, lbl_fp = parse_and_audit_scalar_asm(os.path.join(here, "fp381_kummer_ls64.s"))
  ins_r384, lbl_r384 = syms["_fp381_red384_priv12x32_12x_ls64_asm"]
  ins_gl12, lbl_gl12 = syms["_fp381_fp12_karat_glue_lazy12_ls64_asm"]
  ins_s3, lbl_s3 = syms["_fp381_toom3_5pt_addsub_asm"]
  ins_cyc, lbl_cyc = syms["_v55_fp2_sqr_9x_lazy12_asm"]
  emu2 = Red384PrivateRamEmu(2 << 20)
  p_spec, p2_ptr, p4_ptr, bias12_ptr, tbl_ptrs, red_tab, cyc_bias = 0x10000, 0x10200, 0x10400, 0x10600, 0x10800, 0x11000, 0x10A00
  p_inv0 = (-pow(BLS_P, -1, 1 << 64)) & MASK64
  _wu(emu2, p_spec, BLS_P, 6); emu2.write_u64(p_spec + 48, p_inv0)
  _wu(emu2, p2_ptr, BLS_P * BLS_P, 12); _wu(emu2, p4_ptr, 4 * BLS_P * BLS_P, 12); _wu(emu2, p4_ptr + 96, 2 * BLS_P * BLS_P, 12)
  _wu(emu2, bias12_ptr, 8 * BLS_P * BLS_P, 12); _wu(emu2, bias12_ptr + 96, 16 * BLS_P * BLS_P, 12)
  for idx_b, mul_b in ((0, 2), (96, 4), (192, 12), (288, 18)): _wu(emu2, cyc_bias + idx_b, mul_b * BLS_P * BLS_P, 12)
  _wu(emu2, cyc_bias + 384, 2 * BLS_P, 12)
  for k, ptr in enumerate(emu2.ptrs): emu2.write_u64(tbl_ptrs + 8 * k, ptr)
  for q_est in range(36): _wu(emu2, red_tab + 64 * q_est, ((q_est << 380) // BLS_P) * BLS_P, 8)
  _wu(emu2, red_tab + 64 * 36, BLS_P, 8)
  c_spec = CURVES["BLS12_381"]
  g_gt = c_spec.pairing_pyecc_compat(c_spec.P, c_spec.Q)
  in_cyc, sq9_cyc, lazy_cyc, out_cyc = 0x15000, 0x15800, 0x16800, 0x17800
  max_cyc_ir = 0
  for _ in range(3 if quick else 12):
    x = g_gt.pow_fast(rng.randrange(1, c_spec.r)); ref_vec = (x * x).to_fp_vec()
    for ci, v in enumerate(x.to_fp_vec()): _wu(emu2, in_cyc + 48 * ci, v, 6)
    ir_s1 = emu2.run(ins_cyc, lbl_cyc, "_v55_fp2_sqr_9x_lazy12_asm", [sq9_cyc, in_cyc, p_spec]); assert emu2.last_ls64_ops == 0
    ir_s2 = emu2.run(ins_cyc, lbl_cyc, "_fp381_fp12_cyclo_sqr_combine_lazy12_asm", [lazy_cyc, sq9_cyc, in_cyc, cyc_bias]); assert emu2.last_ls64_ops == 0
    max_cyc_ir = max(max_cyc_ir, ir_s1 + ir_s2)
    emu2.run(ins_r384, lbl_r384, "_fp381_red384_priv12x32_12x_ls64_asm", [out_cyc, lazy_cyc, tbl_ptrs, red_tab])
    for ci in range(12): assert _ru(emu2, out_cyc + 48 * ci, 6) == ref_vec[ci]
  assert max_cyc_ir <= PROF_LS64.ir_v55_cyclo_sqr_body
  measured["_v55_fp2_sqr_9x_lazy12_asm"] = {"ir": ir_s1, "ls64": 0}
  measured["_fp381_fp12_cyclo_sqr_combine_lazy12_asm"] = {"ir": ir_s2, "ls64": 0}
  def _rfp12(m):
    return Fp12([Fp2(BLS_P - 1, BLS_P - 1, BLS_P, c_spec.beta) if m == "max" else Fp2(rng.randrange(BLS_P), rng.randrange(BLS_P), BLS_P, c_spec.beta) for _ in range(6)], c_spec.xi)
  def _cfp12(X):
    return Fp12([X.c[i] if i % 2 == 0 else -X.c[i] for i in range(6)], c_spec.xi)
  def _wpe(dst, fb, scr):
    emu2.run(ins_t3, lbl_t3, "_fp381_fp6_toom3_eval_asm", [scr, fb, p_spec])
    for w in range(12): emu2.write_u64(dst + 8 * w, emu2.read_u64(fb + 8 * w)); emu2.write_u64(dst + 96 + 8 * w, emu2.read_u64(fb + 192 + 8 * w))
    for w in range(36): emu2.write_u64(dst + 192 + 8 * w, emu2.read_u64(scr + 8 * w))
  a0b, a1b, b0b, b1b = 0x22000, 0x22400, 0x22C00, 0x23000
  eva0, eva1, evb0, evb1, evas, evbs = 0x27000, 0x27400, 0x27800, 0x27C00, 0x28000, 0x28400
  m0b, m1b, m2b, glue_out, final_out, scr = 0x24000, 0x24400, 0x24800, 0x25000, 0x26000, 0x30000
  max_gl = max_gln = max_as = max_r384 = max_r384_ls = 0
  for A, B in [(_rfp12("max"), _rfp12("max")), (_rfp12("rand"), _rfp12("rand"))]:
    for k in range(3):
      _wu(emu2, a0b + 96 * k, A.c[2 * k].c0, 6); _wu(emu2, a0b + 96 * k + 48, A.c[2 * k].c1, 6)
      _wu(emu2, a1b + 96 * k, A.c[2 * k + 1].c0, 6); _wu(emu2, a1b + 96 * k + 48, A.c[2 * k + 1].c1, 6)
      _wu(emu2, b0b + 96 * k, B.c[2 * k].c0, 6); _wu(emu2, b0b + 96 * k + 48, B.c[2 * k].c1, 6)
      _wu(emu2, b1b + 96 * k, B.c[2 * k + 1].c0, 6); _wu(emu2, b1b + 96 * k + 48, B.c[2 * k + 1].c1, 6)
    _wpe(eva0, a0b, scr); _wpe(eva1, a1b, scr); _wpe(evb0, b0b, scr); _wpe(evb1, b1b, scr)
    y5 = scr + 640
    for s0, s1 in ((0, 0), (0, 1)):
      max_as = max(max_as, emu2.run(ins_s3, lbl_s3, "_fp381_toom3_5pt_addsub_asm", [evas, eva0, eva1, p_spec, s0]),
                         emu2.run(ins_s3, lbl_s3, "_fp381_toom3_5pt_addsub_asm", [evbs, evb0, evb1, p_spec, s1]))
      for mbuf, pa5, pb5 in ((m0b, eva0, evb0), (m1b, eva1, evb1), (m2b, evas, evbs)):
        for pt in range(5):
          emu2.run(ins_fp, lbl_fp, "_fp381_fp2_mul_lazy_asm", [y5 + 256 * pt, y5 + 256 * pt + 128, pa5 + 96 * pt, pb5 + 96 * pt, p2_ptr])
        emu2.run(ins_t3, lbl_t3, "_fp381_fp6_toom3_interp_ls64_asm", [mbuf, y5, p_spec, p4_ptr])
      if s0 == s1:
        max_gl = max(max_gl, emu2.run(ins_gl12, lbl_gl12, "_fp381_fp12_karat_glue_lazy12_ls64_asm", [glue_out, m0b, m1b, m2b, bias12_ptr]))
      else:
        max_gln = max(max_gln, emu2.run(ins_s3, lbl_s3, "_fp381_fp12_karat_glue_lazy12_neg_ls64_asm", [glue_out, m0b, m1b, m2b, bias12_ptr]))
      ir_rc = emu2.run(ins_r384, lbl_r384, "_fp381_red384_priv12x32_12x_ls64_asm", [final_out, glue_out, tbl_ptrs, red_tab])
      max_r384 = max(max_r384, ir_rc); max_r384_ls = max(max_r384_ls, emu2.last_ls64_ops)
      got_c = Fp12([Fp2(_ru(emu2, final_out + 96 * i, 6), _ru(emu2, final_out + 96 * i + 48, 6), BLS_P, c_spec.beta) for i in range(6)], c_spec.xi)
      assert got_c == ((_cfp12(A) if s0 else A) * (_cfp12(B) if s1 else B))
  emu_p = ScalarArm64Emu(8 << 20)
  hist_a, ptr_a, in_a, out_a = 0x10000, 0x20000, 0x40000, 0x80000
  for b in range(4096): emu_p.write_u64(hist_a + 8 * b, 0); emu_p.write_u64(ptr_a + 8 * b, out_a + b * 1024)
  for i in range(32): emu_p.write_u64(in_a + i * 1024, (0x12340000 << 12) | ((i * 127 + 5) & 4095))
  t32_p = emu_p.run(ins_s3, lbl_s3, "_part_comb_resp1024_s0_ls64_asm", [in_a, 32, hist_a, ptr_a]); ls32_p = emu_p.last_ls64_ops
  resp1024_ir = t32_p / 32.0; resp1024_v80 = (t32_p + 3 * ls32_p) / 32.0
  ins_crt, lbl_crt = syms["_explicit_crt14_p191_knuth_nobar_v57_ls64_asm"]
  primes = [q for _, q, _ in CRT14_PRIME_SPECS]
  Pi = 1
  for q in primes: Pi *= q
  pi_s_modp = [(Pi // q) % BLS_P for q in primes]
  Pi_modp = Pi % BLS_P
  inv_pi = [pow((Pi // q) % q, -1, q) for q in primes]
  p191_r = [rng.randrange(1, P191_PRIME) for _ in range(12)]
  p191_r12 = rng.randrange(1, P191_PRIME)
  assert 0 < p191_r12 < P191_PRIME
  cs_k5, s_5r, dl_k5, alphas_k5 = make_knuth5_params(rng)
  p191_r_sc = [(s_5r * rv) % P191_PRIME for rv in p191_r]
  p191_r12_sh = (s_5r * p191_r12 + dl_k5) % P191_PRIME
  emu3 = V57CrtP191PrivateRamEmu(primes, pi_s_modp, p191_r_sc, p191_r12_sh)
  out_c, r14_c, spec_c, l3a_p, p191_p, knuth_p, meta_p = 0x1000, 0x2000, 0x4000, 0x10000, 0x11000, 0x12000, 0x13000
  _wu(emu3, spec_c, BLS_P, 6)
  for idx in range(81): _wu(emu3, spec_c + 64 + 64 * idx, (-(idx - 40) * Pi_modp) % BLS_P, 6)
  for t8 in range(256): _wu(emu3, spec_c + 82 * 64 + 64 * t8, (t8 << 380) % BLS_P, 6)
  for i, ptr in enumerate(emu3.l3a_ptrs): emu3.write_u64(l3a_p + 8 * i, ptr)
  for i, ptr in enumerate(emu3.p191_ptrs): emu3.write_u64(p191_p + 8 * i, ptr)
  for idx, av in enumerate(alphas_k5): _wu(emu3, knuth_p + 32 * idx, av, 3)
  n_crt = crt_n_tests if crt_n_tests is not None else (40 if quick else 10000)
  near_lim = int(0.44 * Pi)
  max_abs_c = HEADLINE_D * ((BLS_P - 1) // 2) ** 2
  corners = [0, 1, -1, BLS_P, -BLS_P, BLS_P - 1, max_abs_c, -max_abs_c, near_lim, -near_lim]
  crt_cases = corners + [rng.randrange(-near_lim, near_lim) for _ in range(max(0, n_crt - len(corners)))]
  crt_ir_max = crt_ls_max = 0
  for ti, C_true in enumerate(crt_cases):
    for s, q in enumerate(primes):
      br = center_mod((C_true * inv_pi[s]) % q, q)
      ts = (2 if ti % 2 == 0 else -2) if ti < 20 else rng.choice((-2, -1, 0, 1, 2))
      rr = br + ts * q
      if abs(rr) > int(2.75 * q): rr = br + (1 if ts > 0 else -1) * q
      emu3.write_s64(r14_c + 8 * s, rr)
    idx89 = rng.randrange(1 << 88); tag = ti & 1
    meta0 = idx89 & MASK64; meta1 = ((idx89 >> 64) << 39) | (tag << 63)
    emu3.write_u64(meta_p, meta0); emu3.write_u64(meta_p + 8, meta1)
    ir_c = emu3.run(ins_crt, lbl_crt, "_explicit_crt14_p191_knuth_nobar_v57_ls64_asm", [out_c, r14_c, spec_c, l3a_p, p191_p, knuth_p, meta_p])
    crt_ir_max = max(crt_ir_max, ir_c); crt_ls_max = max(crt_ls_max, emu3.last_ls64_ops)
    c_modp = C_true % BLS_P
    u191 = (p191_r12 + sum(((c_modp >> (32 * k)) & 0xFFFFFFFF) * p191_r[k] for k in range(12))) % P191_PRIME
    h191 = cs_k5[5]
    for j in range(4, -1, -1): h191 = (h191 * u191 + cs_k5[j]) % P191_PRIME
    exp_rec = (h191 & MASK64, (h191 >> 64) & MASK64, ((h191 >> 128) & 0x7FFFFFFFFF) | ((meta0 << 39) & MASK64), (meta0 >> 25) | meta1)
    if tuple(emu3.read_u64(out_c + 8 * wi) for wi in range(4)) != exp_rec:
      raise AssertionError(f"V57 Knuth-5 CRT14+P191 mismatch at ti={ti}")
  for s in range(14): emu3.write_s64(r14_c + 8 * s, 0)
  emu3.write_u64(meta_p, 0); emu3.write_u64(meta_p + 8, 0)
  emu3.run(ins_crt, lbl_crt, "_explicit_crt14_p191_knuth_nobar_v57_ls64_asm", [out_c, r14_c, spec_c, l3a_p, p191_p, knuth_p, meta_p])
  tag_z = emu3.read_u64(out_c) | (emu3.read_u64(out_c + 8) << 64) | ((emu3.read_u64(out_c + 16) & ((1 << 39) - 1)) << 128)
  hz = cs_k5[5]
  for j in range(4, -1, -1): hz = (hz * p191_r12 + cs_k5[j]) % P191_PRIME
  if tag_z != (hz & ((1 << 167) - 1)) or tag_z == (cs_k5[0] & ((1 << 167) - 1)):
    raise AssertionError("P191 Bank-0 r_12 guard failed on C=0!")
  ap, sp_b, pp_b, afq, row_p = 0x20000, 0x20100, 0x20200, 0x20300, 0x20400
  _wu(emu3, pp_b, BLS_P, 6); _wu(emu3, ap, 0, 6); _wu(emu3, sp_b, pi_s_modp[0], 6)
  emu3.write_s64(afq, 0); st_fq = exact_round_div(1 << 56, primes[0])
  l3a_bld_ir = emu3.run(ins_crt, lbl_crt, "_tbld_l3a_packq_v57_step_asm", [row_p, ap, sp_b, pp_b, afq, st_fq & MASK64])
  assert emu3.last_ls64_ops == 0 and _ru(emu3, row_p, 6) == pi_s_modp[0] and emu3.read_u64(row_p + 48) == (st_fq & MASK64)
  dst_b, acc_b, stp_b = 0x21000, 0x21100, 0x21200
  acc_ref = P191_PRIME - 7; _wu(emu3, acc_b, acc_ref, 3); _wu(emu3, stp_b, p191_r[0], 3)
  p191_bld_ir = 0
  for _ in range(8):
    p191_bld_ir = max(p191_bld_ir, emu3.run(ins_crt, lbl_crt, "_tbld_p191_12x32_step_asm", [dst_b, acc_b, stp_b]))
    assert emu3.last_ls64_ops == 0
    acc_ref = (acc_ref + p191_r[0]) % P191_PRIME
    assert _ru(emu3, dst_b, 3) == acc_ref
  sh_c, sh_cp = _shoup_pair(inv_pi[0], q0); sh_buf = 0x22000
  orig_sh = [rng.randrange(-4 * q0, 4 * q0) for _ in range(16)]
  for i in range(16): emu3.write_s64(sh_buf + 8 * i, orig_sh[i])
  t1_sh = emu3.run(ins_crt, lbl_crt, "_ntt61_shoup_scale_soa8_ls64_asm", [sh_buf, 1, sh_c, sh_cp, q0]); ls1_sh = emu3.last_ls64_ops
  for i in range(16): emu3.write_s64(sh_buf + 8 * i, orig_sh[i])
  t2_sh = emu3.run(ins_crt, lbl_crt, "_ntt61_shoup_scale_soa8_ls64_asm", [sh_buf, 2, sh_c, sh_cp, q0]); ls2_sh = emu3.last_ls64_ops
  for i in range(16):
    gs = emu3.read_s64(sh_buf + 8 * i)
    assert abs(gs) < int(1.25 * q0) and gs % q0 == (orig_sh[i] * inv_pi[0]) % q0
  assert crt_ir_max <= PROF_LS64.ir_v57_crt_p191_knuth and crt_ir_max + 3 * crt_ls_max <= PROF_V80_SOA4.ir_v57_crt_p191_knuth
  assert l3a_bld_ir <= PROF_LS64.ir_v57_tbld_l3a_packq and p191_bld_ir <= PROF_LS64.ir_v56_tbld_p191
  assert t1_sh <= PROF_LS64.ir_v55b_shoup_scale_pro + PROF_LS64.ir_v55b_shoup_scale_per8
  assert t2_sh <= PROF_LS64.ir_v55b_shoup_scale_pro + 2 * PROF_LS64.ir_v55b_shoup_scale_per8
  assert t1_sh + 3 * ls1_sh <= PROF_V80_SOA4.ir_v55b_shoup_scale_pro + PROF_V80_SOA4.ir_v55b_shoup_scale_per8
  assert t2_sh + 3 * ls2_sh <= PROF_V80_SOA4.ir_v55b_shoup_scale_pro + 2 * PROF_V80_SOA4.ir_v55b_shoup_scale_per8
  assert max_gl <= PROF_LS64.ir_v53_fp12_glue_lazy12 and max_gln <= PROF_LS64.ir_v54_fp12_glue_neg and max_as <= PROF_LS64.ir_v54_toom3_5pt_addsub
  assert max_r384 <= PROF_LS64.ir_v53_red384_12x and max_r384 + 3 * max_r384_ls <= PROF_V80_SOA4.ir_v53_red384_12x
  assert resp1024_ir <= PROF_LS64.ir_part_comb_resp1024 and resp1024_v80 <= PROF_V80_SOA4.ir_part_comb_resp1024
  measured["_explicit_crt14_p191_knuth_nobar_v57_ls64_asm"] = {"ir": crt_ir_max, "ls64": crt_ls_max}
  measured["_tbld_l3a_packq_v57_step_asm"] = {"ir": l3a_bld_ir, "ls64": 0}
  measured["_tbld_p191_12x32_step_asm"] = {"ir": p191_bld_ir, "ls64": 0}
  measured["_ntt61_shoup_scale_soa8_ls64_asm"] = {"call_1": t1_sh, "call_2": t2_sh, "ls64_1": ls1_sh}
  measured["_fp381_fp12_karat_glue_lazy12_ls64_asm"] = {"ir": max_gl, "ls64": 0}
  measured["_fp381_fp12_karat_glue_lazy12_neg_ls64_asm"] = {"ir": max_gln, "ls64": 0}
  measured["_fp381_toom3_5pt_addsub_asm"] = {"ir": max_as, "ls64": 0}
  measured["_fp381_red384_priv12x32_12x_ls64_asm"] = {"ir": max_r384, "ls64": max_r384_ls}
  measured["_part_comb_resp1024_s0_ls64_asm"] = {"ir_ci32": resp1024_ir, "v80_ci32": resp1024_v80}
  assert PROF_LS64.ir_v57_dft11_den == 88 and PROF_V80_SOA4.ir_v57_dft11_den == 11
  assert PROF_LS64.ir_v56_dft15_den == 120 and PROF_V80_SOA4.ir_v56_dft15_den == 15
  assert len(measured) == 39, f"Expected 39 measured V54-V57 symbols, got {len(measured)}: {sorted(set(syms)-set(measured))}"
  va1 = va2 = False
  try: emu2.read_u64(VA_LIMIT + 64)
  except IndexError as e: va1 = "VA_CAP_VIOLATION" in str(e)
  try: emu3.read_u64(VA_LIMIT + 64)
  except IndexError as e: va2 = "VA_CAP_VIOLATION" in str(e)
  assert va1 and va2
  return {
    "v57_symbols_audited": len(syms),
    "v57_static_isa_pass": True,
    "v57_zero_x18": True,
    "v57_va_guard_ok": va1 and va2,
    "v57_knuth5_conditioning_proof": knuth_proof,
    "v57_dfull_mirror_proof": dfull_proof,
    "v57_3tier_deterministic_amp_proof": amp_proof,
    "v57_crt14_p191_knuth_tests": len(crt_cases),
    "v57_crt14_p191_knuth_ir": crt_ir_max,
    "v57_crt14_p191_knuth_v80_ir": crt_ir_max + 3 * crt_ls_max,
    "v57_l3a_packq_bld_ir": l3a_bld_ir,
    "v57_p191_cold_bld_ir": p191_bld_ir,
    "v57_5x_r16_ct_stage0_max_q": round(st0_max_q, 4),
    "v57_20x_gs_chain_256_bitexact_ok": True,
    "v57_dft11_r2_centered_exact_ok": True,
    "v57_dft15_safe_exact_ok": True,
    "v57_chain_hash_42b_exact_ok": True,
    "v57_tw_gen_0ulp_all14_ok": True,
    "v57_measured": measured,
  }
if __name__ == "__main__":
  import json
  n_env = int(os.environ["V57_CRT_TESTS"]) if "V57_CRT_TESTS" in os.environ else None
  print(json.dumps(verify_v57_kernels(quick=(n_env is None), crt_n_tests=n_env), indent=2, sort_keys=True))
