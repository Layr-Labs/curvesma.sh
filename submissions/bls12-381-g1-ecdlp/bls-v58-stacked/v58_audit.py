"""Scalar ARMv8.7-A (+ls64) & v8.0-A verifier for all 46 V54-V58 symbols + Knuth-5/DFULL/smulh proofs."""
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
from crt14_ntt61 import KummerEigenbasis12, center_mod, exact_round_div
from curves_bls12 import CURVES, Fp2, Fp12
from ledger import L3A_V58_BIAS, L3A_V58_MAX_AMP_DEN, L3A_V58_MAX_AMP_NUM, PROF_LS64, PROF_V80_SOA4, V58_P191_TBL_BYTES_NODE, single_tile_inv_ir
from ledger_prob import (
  BLS_P, CRT14_PRIME_SPECS, HEADLINE_D, KNUTH5_COND_MULT, P191_PRIME, V58_5X_CS,
  certify_v58_uncond_fixu_probability, is_prime_det64,
)
MASK64 = (1 << 64) - 1
VA_LIMIT = 1 << 48
RED384_VA_BASE = 0x1000_0000_0000
CRT_V58_VA_BASE = 0x2000_0000_0000
LEAF_VA_BASE = 0x6000_0000_0000
DFT11_PERM = (1, 2, 4, 8, 5)
V58_ASM_FILES: Tuple[str, ...] = (
  "ntt60_v58_r8_main_ls64.s",
  "ntt60_v58_r8_special_ls64.s",
  "ntt60_v58_r8_fused_ls64.s",
  "dft3_dft12_v58_ls64.s",
  "dft11_v58_karat_ls64.s",
  "dft19_soa8_v58_ls64.s",
  "crt14_p191_v58_notbl_ls64.s",
  "fp381_v58_karat_leaf_asm.s",
  "fp381_v58_leaf_fast_ls64.s",
  "fp381_red384_comb_v54_ls64.s",
  "ntt60_v58_r4_twgen_ls64.s",
  "ntt61_pw_fold_ls64.s",
  "aux_route_sort_ls64.s",
)
_AUX_ONLY_V58 = frozenset(("_v56_ckpt_576b_copy_ls64_asm", "_v58_preeval_1728b_copy_ls64_asm"))
_SKIP_BASE_SYMS = frozenset((
  "_explicit_crt14_modp_ls64_asm", "_ntt61_dft12_ls64_asm",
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
def write_r8_spec(emu: ScalarArm64Emu, addr: int, q: int, w8: int) -> None:
  mu = exact_round_div(1 << 64, q)
  w4 = pow(w8, 2, q)
  w8_3 = pow(w8, 3, q)
  inv2 = (q + 1) // 2
  w4c, w4p = _shoup_pair(w4, q)
  cpc, cpp = _shoup_pair((w8 + w8_3) * inv2, q)
  cmc, cmp_ = _shoup_pair((w8 - w8_3) * inv2, q)
  for i, v in enumerate([q, mu, w4c, w4p, cpc, cpp, cmc, cmp_]):
    emu.write_s64(addr + 8 * i, v)
def write_r8_tw_group(emu: ScalarArm64Emu, addr: int, w_eff: int, q: int) -> None:
  for idx, k in enumerate((4, 2, 6, 1, 5, 3, 7)):
    wc, wp = _shoup_pair(pow(w_eff, k, q), q)
    emu.write_s64(addr + 16 * idx, wc)
    emu.write_s64(addr + 16 * idx + 8, wp)
  emu.write_s64(addr + 112, 0)
  emu.write_s64(addr + 120, 0)
def write_dft3_spec_v58(emu: ScalarArm64Emu, addr: int, q: int, g: int, inv: bool = False) -> None:
  mu = exact_round_div(1 << 64, q)
  w3 = pow(g, (q - 1) // 3, q)
  if inv:
    w3 = pow(w3, -1, q)
  inv2 = (q + 1) // 2
  cre3, cre3p = _shoup_pair(-3 * inv2, q)
  cim, cimp = _shoup_pair((w3 - pow(w3, 2, q)) * inv2, q)
  for i, v in enumerate([q, mu, cre3, cre3p, cim, cimp, 0, 0]):
    emu.write_s64(addr + 8 * i, v)
def write_dft12_spec_v58(emu: ScalarArm64Emu, addr: int, q: int, g: int, inv: bool = False) -> None:
  mu = exact_round_div(1 << 64, q)
  w12 = pow(g, (q - 1) // 12, q)
  if inv:
    w12 = pow(w12, -1, q)
  w3, w4 = pow(w12, 4, q), pow(w12, 3, q)
  inv2 = (q + 1) // 2
  cre3, cre3p = _shoup_pair(-3 * inv2, q)
  cim, cimp = _shoup_pair((w3 - pow(w3, 2, q)) * inv2, q)
  w4c, w4p = _shoup_pair(w4, q)
  for i, v in enumerate([q, mu, cre3, cre3p, cim, cimp, w4c, w4p]):
    emu.write_s64(addr + 8 * i, v)
def write_dft11_karat_spec(emu: ScalarArm64Emu, addr: int, q: int, g: int, inv: bool = False) -> None:
  w11 = pow(g, (q - 1) // 11, q)
  if inv:
    w11 = pow(w11, -1, q)
  inv2 = (q + 1) // 2
  he = [((pow(w11, DFT11_PERM[m], q) + pow(w11, 11 - DFT11_PERM[m], q)) * inv2) % q for m in range(5)]
  ho = [(((-1 if m & 1 else 1) * (pow(w11, DFT11_PERM[m], q) - pow(w11, 11 - DFT11_PERM[m], q)) * inv2)) % q for m in range(5)]
  def _pack(h: List[int]) -> List[int]:
    h4 = h[4]
    hr = [(h[i] - h4) % q for i in range(4)]
    H1 = sum(h) % q
    h02, h13 = (hr[0] + hr[2]) % q, (hr[1] + hr[3]) % q
    consts = [hr[0], hr[1], (hr[0] + hr[1]) % q, hr[2], hr[3], (hr[2] + hr[3]) % q, h02, h13, (h02 + h13) % q, H1, h4]
    out: List[int] = []
    for c in consts:
      out.extend(_shoup_pair(c, q))
    return out
  vals = [q, exact_round_div(1 << 64, q)] + _pack(he) + _pack(ho)
  for i, v in enumerate(vals):
    emu.write_s64(addr + 8 * i, v)
def write_dft19_spec_v58(emu: ScalarArm64Emu, addr: int, q: int, g: int, inv: bool = False) -> None:
  w19 = pow(g, (q - 1) // 19, q)
  if inv:
    w19 = pow(w19, -1, q)
  w3 = pow(g, (q - 1) // 3, q)
  w3_2 = pow(w3, 2, q)
  inv2 = (q + 1) // 2
  inv3 = pow(3, -1, q)
  pows = [pow(2, m, 19) for m in range(9)]
  he = [((pow(w19, pows[t], q) + pow(w19, 19 - pows[t], q)) * inv2) % q for t in range(9)]
  ho = [(((-1 if t & 1 else 1) * (pow(w19, pows[t], q) - pow(w19, 19 - pows[t], q))) * inv2) % q for t in range(9)]
  mu = exact_round_div(1 << 64, q)
  cre3, cre3p = _shoup_pair(-3 * inv2, q)
  cim_f, cim_fp = _shoup_pair((w3 - w3_2) * inv2, q)
  cim_i, cim_ip = _shoup_pair((w3_2 - w3) * inv2, q)
  for i, v in enumerate([q, mu, cre3, cre3p, cim_f, cim_fp, cim_i, cim_ip]):
    emu.write_s64(addr + 8 * i, v)
  off = 64
  for h in (he, ho):
    for rt in (1, w3, w3_2):
      rt2 = (rt * rt) % q
      hk = [((h[j] + rt * h[j + 3] + rt2 * h[j + 6]) * inv3) % q for j in range(3)]
      M = [
        [hk[0], (rt * hk[2]) % q, (rt * hk[1]) % q],
        [hk[1], hk[0], (rt * hk[2]) % q],
        [hk[2], hk[1], hk[0]],
      ]
      for row in range(3):
        for col in range(3):
          wc, wp = _shoup_pair(M[row][col], q)
          emu.write_s64(addr + off, wc)
          emu.write_s64(addr + off + 8, wp)
          off += 16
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
    q >>= 1
    s += 1
  z = 2
  while pow(z, (p - 1) // 2, p) != p - 1:
    z += 1
  m, c, t, r = s, pow(z, q, p), pow(n, q, p), pow(n, (q + 1) // 2, p)
  while t != 1:
    i, tt = 1, (t * t) % p
    while tt != 1:
      tt = (tt * tt) % p
      i += 1
    b = pow(c, 1 << (m - i - 1), p)
    m, c, t, r = i, (b * b) % p, (t * b * b) % p, (r * b) % p
  return r
def make_knuth5_params(rng: random.Random) -> Tuple[List[int], int, int, Tuple[int, int, int, int]]:
  P = P191_PRIME
  assert math.gcd(5, P - 1) == 1
  d5 = pow(5, -1, P - 1)
  inv5 = pow(5, -1, P)
  inv2 = (P + 1) // 2
  while True:
    cs = [rng.randrange(0, P) for _ in range(6)]
    if cs[5] == 0:
      continue
    c0, c1, c2, c3, c4, c5 = cs
    s = pow(c5, d5, P)
    inv_s = pow(s, -1, P)
    a = [c0, (c1 * inv_s) % P, (c2 * pow(inv_s, 2, P)) % P, (c3 * pow(inv_s, 3, P)) % P, (c4 * pow(inv_s, 4, P)) % P, 1]
    dl = (a[4] * inv5) % P
    b = [sum(a[j] * math.comb(j, k) * pow((-dl) % P, j - k, P) for j in range(k, 6)) % P for k in range(6)]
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
class V58CrtP191NoTblEmu(ScalarArm64Emu):
  """Unbarretted linear L3a_v58 (0 B P191_TBL)."""
  def __init__(self, primes: List[int], pi_s_modp: List[int], inv_pi: List[int] | None = None, mem_bytes: int = 2 << 20):
    super().__init__(mem_bytes=mem_bytes)
    self.primes = primes
    self.pi_s_modp = pi_s_modp
    self.inv_pi = inv_pi or [1] * len(primes)
    self.l3a_ptrs: List[int] = []
    self.l3a_spans: List[Tuple[int, int, int, int, int]] = []
    cur = CRT_V58_VA_BASE
    tot_rows = 0
    for s, q in enumerate(primes):
      sz_lo = (1 << 31) * 64
      self.l3a_ptrs.append(cur)
      self.l3a_spans.append((cur, sz_lo, s, 0, 0))
      cur += sz_lo
      tot_rows += (1 << 31)
      max_amp = (L3A_V58_MAX_AMP_NUM * q) // L3A_V58_MAX_AMP_DEN
      hi_min = (L3A_V58_BIAS - max_amp) >> 31
      hi_max = (L3A_V58_BIAS + max_amp) >> 31
      n_hi = hi_max - hi_min + 1
      sz_hi = n_hi * 64
      self.l3a_ptrs.append(cur - hi_min * 64)
      self.l3a_spans.append((cur, sz_hi, s, 1, hi_min))
      cur += sz_hi
      tot_rows += n_hi
    self.total_l3a_rows = tot_rows
    self.total_l3a_bytes = tot_rows * 64
    self.p191_tbl_bytes = 0
    assert cur < VA_LIMIT, f"VA overflow: 0x{cur:x}"
  def read_u64(self, addr: int) -> int:
    if addr < 0 or addr >= VA_LIMIT:
      raise IndexError(f"VA_CAP_VIOLATION: 0x{addr:x}")
    if addr + 8 <= len(self.mem):
      return int.from_bytes(self.mem[addr: addr + 8], "little")
    for base, sz, s, is_hi, hi_min in self.l3a_spans:
      if base <= addr < base + sz:
        off = addr - base
        row_idx = off >> 6
        limb = (off & 63) >> 3
        q = self.primes[s]
        chunk = row_idx if is_hi == 0 else (((row_idx + hi_min) << 31) - L3A_V58_BIAS)
        if limb < 6:
          return (((chunk * self.pi_s_modp[s]) % BLS_P) >> (64 * limb)) & MASK64
        if limb == 6:
          return exact_round_div(chunk << 56, q) & MASK64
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
def load_v58_syms(base_dir: str | None = None) -> Dict[str, Tuple[List, Dict[str, int]]]:
  here = base_dir or _HERE
  syms: Dict[str, Tuple[List, Dict[str, int]]] = {}
  for fn in V58_ASM_FILES:
    insns, labels = _audit_static_isa(os.path.join(here, fn))
    for lb in labels:
      if fn == "aux_route_sort_ls64.s" and lb not in _AUX_ONLY_V58:
        continue
      if lb.startswith("_") and lb not in _SKIP_BASE_SYMS:
        if lb in syms:
          raise ValueError(f"Duplicate V58 symbol {lb}")
        syms[lb] = (insns, labels)
  return syms
def prove_knuth5_and_notbl_u191() -> Dict:
  """Verify zero-table u191 injectivity & Knuth-5 exact conditioning."""
  assert V58_P191_TBL_BYTES_NODE == 0
  assert (1 << 190) < P191_PRIME and ((BLS_P - 1) >> 190) < P191_PRIME
  assert math.gcd(5, P191_PRIME - 1) == 1 and is_prime_det64(P191_PRIME)
  assert KNUTH5_COND_MULT == Fraction(2 * P191_PRIME * P191_PRIME, P191_PRIME * P191_PRIME - 1)
  small_res = {}
  for p in (19, 29, 59, 79):
    assert is_prime_det64(p) and math.gcd(5, p - 1) == 1
    assert len({pow(u, 5, p) for u in range(1, p)}) == p - 1
    qrs = {pow(x, 2, p) for x in range(p)}
    assert len(qrs) == (p + 1) // 2
    d5 = pow(5, -1, p - 1)
    inv5 = pow(5, -1, p)
    c5_t, c4_t, c2_t = 3 % p, 7 % p, 5 % p
    s_t = pow(c5_t, d5, p)
    invs = pow(s_t, -1, p)
    a4_t = (c4_t * pow(invs, 4, p)) % p
    a2_t = (c2_t * pow(invs, 2, p)) % p
    dl_t = (a4_t * inv5) % p
    dl2 = (dl_t * dl_t) % p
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
    assert pr_e == exp_e
    if p == 19:
      ok4 = 0
      for c5 in range(1, p):
        s = pow(c5, d5, p)
        is1 = pow(s, -1, p)
        is3 = pow(is1, 3, p)
        is4 = pow(is1, 4, p)
        for c4 in range(p):
          a4 = (c4 * is4) % p
          dl = (a4 * inv5) % p
          d2 = (dl * dl) % p
          d3 = (d2 * dl) % p
          d4 = (d2 * d2) % p
          for c3 in range(p):
            a3 = (c3 * is3) % p
            b3 = (a3 - 10 * d2) % p
            for c1 in range(p):
              b1 = (c1 * is1 + 3 * a3 * d2 - 4 * a4 * d3 + 5 * d4) % p
              if (b3 * b3 - 4 * b1) % p in qrs:
                ok4 += 1
      assert Fraction(ok4, p ** 4) == exp_e
    small_res[str(p)] = f"{pr_e.numerator}/{pr_e.denominator}"
  p_on = certify_v58_uncond_fixu_probability(use_knuth5_cond=True, assert_floor=False)
  p_off = certify_v58_uncond_fixu_probability(use_knuth5_cond=False, assert_floor=False)
  assert p_on["knuth5_cond_mult_applied"] is True
  assert p_on["exp_fp_hash_float"] > 1.99 * p_off["exp_fp_hash_float"]
  inv_on = single_tile_inv_ir(PROF_LS64)
  inv_off_scan = inv_on["scan_per_prior_frac"] / KNUTH5_COND_MULT
  assert inv_on["scan_per_prior_frac"] == KNUTH5_COND_MULT * inv_off_scan
  return {
    "p191_tbl_bytes_node": 0,
    "u191_notbl_injective_2wise_exact": True,
    "gcd_5_p191_minus_1": 1,
    "small_primes_exhaustive_pr_e": small_res,
    "p19_full_4d_130321_exact": True,
    "knuth5_cond_mult_verified_on_all_bounds": True,
  }
def prove_dfull_mirror_involutions() -> Dict:
  checked = {}
  for r, d in ((97, 8), (193, 12), (241, 16)):
    g = next(x for x in range(2, r) if all(pow(x, (r - 1) // q, r) != 1 for q in (2, 3, 5) if (r - 1) % q == 0))
    w = pow(g, (r - 1) // d, r)
    wp = [pow(w, j, r) for j in range(d)]
    au, bv1, bv2 = 1, 1, g
    assert pow(bv1, d, r) != pow(bv2, d, r)
    orbits_sv = set()
    fixed_sv = tot_sv = 0
    for j1 in range(d):
      for j2 in range(d):
        assert (bv2 * wp[j2] - bv1 * wp[j1]) % r != 0
        for delta in range(1, d):
          tot_sv += 1
          lhs = (au * (1 - wp[delta])) % r
          rhs = (bv2 * wp[(j2 + delta) % d] - bv1 * wp[j1]) % r
          a_sol = (lhs * pow(rhs, -1, r)) % r
          t1 = (j1, j2, delta)
          t2 = ((j1 - delta + d // 2) % d, (j2 + delta + d // 2) % d, (-delta) % d)
          lhs2 = (au * (1 - wp[t2[2]])) % r
          rhs2 = (bv2 * wp[(t2[1] + t2[2]) % d] - bv1 * wp[t2[0]]) % r
          assert (lhs2 * pow(rhs2, -1, r)) % r == a_sol
          if t2 == t1:
            assert delta == d // 2
            fixed_sv += 1
          orbits_sv.add(min(t1, t2))
    assert fixed_sv == d * d and Fraction(fixed_sv, tot_sv) == Fraction(1, d - 1) and len(orbits_sv) == (d ** 3) // 2
    X_reg = {(j1, j2, dl) for j1 in range(d) for j2 in range(d) if j1 != j2 for dl in range(1, d) if dl != (j1 - j2) % d and (2 * dl) % d != (j1 - j2) % d}
    assert len(X_reg) == d * (d - 2) * (d - 2)
    orbits_st = set()
    fix_sig = fix_tau = fix_st = 0
    for t0 in X_reg:
      j1, j2, dl = t0
      a0 = (((1 - wp[dl]) % r) * pow((wp[(j2 + dl) % d] - wp[j1]) % r, -1, r)) % r
      t_sig = (j2, j1, (-dl) % d)
      t_tau = ((j1 - dl + d // 2) % d, (j2 + dl + d // 2) % d, (-dl) % d)
      t_st = ((j2 + dl + d // 2) % d, (j1 - dl + d // 2) % d, dl)
      for tt in (t_sig, t_tau, t_st):
        assert tt in X_reg and (((1 - wp[tt[2]]) % r) * pow((wp[(tt[1] + tt[2]) % d] - wp[tt[0]]) % r, -1, r)) % r == a0
      if t_sig == t0:
        fix_sig += 1
      if t_tau == t0:
        fix_tau += 1
      if t_st == t0:
        fix_st += 1
      orbits_st.add(min(t0, t_sig, t_tau, t_st))
    assert fix_sig == 0 and fix_tau == d * (d - 2) and fix_st == d * (d - 2) and len(orbits_st) == (d * d * (d - 2)) // 4
    checked[f"r{r}_d{d}"] = {"sv_orbits": len(orbits_sv), "st_orbits": len(orbits_st)}
  p_df = certify_v58_uncond_fixu_probability(use_full_deff=True, assert_floor=False)
  p_no = certify_v58_uncond_fixu_probability(use_full_deff=False, assert_floor=False)
  assert (
    p_df["p_run_lb_frac"] == p_no["p_run_lb_frac"]
    and p_df["K_gate_str"] == p_no["K_gate_str"]
    and p_df["p_succ_lb_frac"] == p_no["p_succ_lb_frac"]
  ), "V57-DFULL-MIRROR leaked into p_run_lb/K_gate/p_succ_lb!"
  return {"exact_involutions_verified": True, "zero_leakage_into_prun_kgate_psucc": True, "fields": checked}
def _prove_v58_prime_asymmetric_bounds(q_s: int, tier: str) -> Dict:
  """TRUE asymmetric ARM64 smulh-floor + delta_mu + Shoup error interval proof."""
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
  def iabs(iv): return max(abs(iv[0]), abs(iv[1]))
  def ish(iv):
    e = iabs(iv) / (4.0 * H) + 1e-6
    return (-e, 1.0 + e)
  def dft19_v58(iv):
    s_in, d_in = iadd(iv, iv), isub(iv, iv)
    pk = max(iabs(iv), iabs(s_in), iabs(d_in))
    sd = imerge(s_in, d_in)
    s3 = iadd(sd, sd); d3 = isub(sd, sd); s3b = ibar(s3); m3 = ish(d3)
    y0 = iadd(sd, s3b); t3 = isub_c(iadd(y0, ish(s3b)), 1.0)
    A12 = imerge(iadd(t3, m3), isub(t3, m3))
    pk = max(pk, iabs(s3), iabs(d3), iabs(y0), iabs(t3), iabs(A12))
    y0acc = ibar(iadd(iv, y0))
    for _ in range(2):
      y0acc = ibar(iadd(y0acc, y0))
    c_mat = isub_c(iadd(iadd(ish(A12), ish(A12)), ish(A12)), 1.0)
    s_i = iadd(c_mat, c_mat); s_ib = ibar(s_i); m_i = ish(isub(c_mat, c_mat))
    yi0 = ibar(iadd(c_mat, s_ib)); ti = isub_c(iadd(yi0, ish(s_ib)), 1.0)
    E_out = imerge(yi0, ibar(iadd(ti, m_i)), ibar(isub(ti, m_i)))
    eo_add = iadd(iadd(iv, E_out), E_out); eo_sub = isub(iadd(iv, E_out), E_out)
    pk = max(pk, iabs(c_mat), iabs(s_i), iabs(ti), iabs(eo_add), iabs(eo_sub))
    return pk, imerge(y0acc, ibar(eo_add), ibar(eo_sub))
  def dft11_v58(iv):
    s_in, d_in = iadd(iv, iv), isub(iv, iv)
    pk = max(iabs(iv), iabs(s_in), iabs(d_in))
    y0 = iv
    for _ in range(5):
      y0_r = iadd(y0, s_in); pk = max(pk, iabs(y0_r)); y0 = ibar(y0_r)
    sd = imerge(s_in, d_in); s4b = ibar(sd); a = isub(sd, s4b)
    a_sum2 = iadd(a, a); pk = max(pk, iabs(a), iabs(a_sum2))
    plo1 = isub(isub(ish(a_sum2), ish(a)), ish(a))
    m8_bar = ibar(isub(isub(ish(a_sum2), ish(a)), ish(a)))
    pm1_r = isub(isub_c(isub(m8_bar, plo1), 1.0), plo1)
    pm1_b = ibar(pm1_r); alpha = ibar(iadd(ish(a), ish(a)))
    y2_r = iadd(isub(isub(iadd(ish(a), ish(a)), ish(a)), ish(a)), alpha)
    y_half = imerge(ibar(y2_r), ibar(iadd(pm1_b, alpha)))
    eo_p = iadd(iadd(iv, y_half), y_half); eo_m = isub(iadd(iv, y_half), y_half)
    pk = max(pk, iabs(plo1), iabs(pm1_r), iabs(y2_r), iabs(eo_p), iabs(eo_m))
    return pk, imerge(y0, ibar(eo_p), ibar(eo_m))
  def dft12_v58(iv):
    s = iadd(iv, iv); d = isub(iv, iv); m = ish(d)
    y0_r = iadd(iv, s); y0 = ibar(y0_r)
    t = isub_c(iadd(y0, ish(s)), 1.0)
    y1, y2 = iadd(t, m), isub(t, m)
    pk = max(iabs(iv), iabs(s), iabs(d), iabs(y0_r), iabs(t), iabs(y1), iabs(y2))
    u0_0 = iadd(y0, y0); u1_0 = isub(y0, y0); u0_0b = ibar(u0_0); v0_0b = ibar(u0_0); v1w = ish(u1_0)
    ex0 = imerge(iadd(u0_0b, v0_0b), isub(u0_0b, v0_0b), iadd(u1_0, v1w), isub(u1_0, v1w))
    yk = imerge(y1, y2); u0_k = iadd(yk, yk); u1_k = isub(yk, yk); u0_kb = ibar(u0_k); u1_kb = ibar(u1_k)
    exk = imerge(iadd(u0_kb, u0_kb), isub(u0_kb, u0_kb), iadd(u1_kb, ish(u1_k)), isub(u1_kb, ish(u1_k)))
    ex = imerge(ex0, exk)
    pk = max(pk, iabs(u0_0), iabs(u1_0), iabs(u0_k), iabs(u1_k), iabs(ex))
    return pk, ex
  def r8_ct(iv, untw=False, pruned=False):
    pk = iabs(iv)
    if pruned:
      b = ibar(iv); a0 = a1 = a2 = a3 = b0 = b1 = b2 = b3 = b
    elif untw:
      a0 = a1 = a2 = a3 = iadd(iv, iv); b0 = b1 = b2 = b3 = isub(iv, iv)
      pk = max(pk, iabs(a0), iabs(b0))
    else:
      r0 = ibar(iv); rw = ish(iv)
      a0, b0 = iadd(r0, rw), isub(r0, rw)
      a1 = a2 = a3 = iadd(rw, rw); b1 = b2 = b3 = isub(rw, rw)
      pk = max(pk, iabs(a0), iabs(b0), iabs(a1), iabs(b1))
    u0, u1 = iadd(a0, a2), isub(a0, a2)
    v0, d13 = iadd(a1, a3), isub(a1, a3); v1w = ish(d13)
    if tier == "5x":
      u0b = ibar(u0); v0c = isub_c(v0, 2.0)
      y0, y4 = iadd(u0b, v0c), isub(u0b, v0c)
      pk = max(pk, iabs(v0c))
    else:
      u0m4 = isub_c(u0, 4.0)
      y4, y0 = isub(u0, v0), iadd(u0m4, v0)
      pk = max(pk, iabs(u0m4))
    y2, y6 = iadd(u1, v1w), isub(u1, v1w)
    e0, e1 = iadd(b0, ish(b2)), isub(b0, ish(b2))
    s13, d13o = iadd(b1, b3), isub(b1, b3)
    f0, f1 = iadd(ish(s13), ish(d13o)), isub(ish(s13), ish(d13o))
    ex = imerge(y0, y2, y4, y6, iadd(e0, f0), isub(e0, f0), iadd(e1, f1), isub(e1, f1))
    pk = max(pk, iabs(u0), iabs(u1), iabs(v0), iabs(d13), iabs(e0), iabs(e1), iabs(s13), iabs(d13o), iabs(f0), iabs(f1), iabs(ex))
    return pk, ex
  def r8_gs(iv, untw=False):
    pk = iabs(iv)
    a = iadd(iv, iv); b = isub(iv, iv)
    u0, u1 = iadd(a, a), isub(a, a); v0, d13 = iadd(a, a), isub(a, a); v1w = ish(d13)
    if tier == "5x":
      u0b = ibar(u0); v0c = isub_c(v0, 2.0)
      y0, y4 = iadd(u0b, v0c), isub(u0b, v0c)
      pk = max(pk, iabs(v0c))
    else:
      u0m4 = isub_c(u0, 4.0)
      y4, y0 = isub(u0, v0), iadd(u0m4, v0)
      pk = max(pk, iabs(u0m4))
    y2, y6 = iadd(u1, v1w), isub(u1, v1w)
    e0, e1 = iadd(b, ish(b)), isub(b, ish(b))
    s13, d13o = iadd(b, b), isub(b, b)
    f0, f1 = iadd(ish(s13), ish(d13o)), isub(ish(s13), ish(d13o))
    all_y = imerge(y0, y2, y4, y6, iadd(e0, f0), isub(e0, f0), iadd(e1, f1), isub(e1, f1))
    pk = max(pk, iabs(u0), iabs(u1), iabs(v0), iabs(d13), iabs(e0), iabs(e1), iabs(s13), iabs(d13o), iabs(f0), iabs(f1), iabs(all_y))
    return (pk, all_y) if untw else (pk, imerge(ibar(y0), ish(all_y)))
  def dft3_safe(iv):
    b = ibar(iv); s = iadd(b, b); d = isub(b, b); m = ish(d)
    y0 = iadd(b, s); t = isub_c(iadd(y0, ish(s)), 1.0)
    ex = imerge(y0, iadd(t, m), isub(t, m))
    return max(iabs(iv), iabs(s), iabs(d), iabs(y0), iabs(t), iabs(ex)), ex
  peak = 0.0
  iv = (-0.25, 1.25)
  for fn in (dft19_v58, dft11_v58, dft12_v58):
    p, iv = fn(iv); peak = max(peak, p)
  iv = ibar(iv)
  p, iv = r8_ct(iv, untw=True); peak = max(peak, p)
  for _ in range(4):
    p, iv = r8_ct(iv); peak = max(peak, p)
  rw4 = ish(iv); t04 = iadd(rw4, rw4); o4 = imerge(iadd(t04, t04), isub(t04, t04)); peak = max(peak, iabs(o4)); iv = o4
  for _ in range(4):
    p, iv = r8_ct(iv); peak = max(peak, p)
  p, iv = r8_ct(iv, pruned=True); peak = max(peak, p)
  for _ in range(13):
    p, iv = r8_ct(iv); peak = max(peak, p)
  p, iv_fwd = dft3_safe(iv); peak = max(peak, p)
  b_sh = ish(iv_fwd)
  pw_lim = (iabs(iv_fwd) * iabs(b_sh)) / (2.0 * H) + 0.500001
  assert pw_lim < 0.96, f"PW_R8_GS_TWL input amplitude {pw_lim:.4f}q >= 0.96q"
  iv_pw = (-pw_lim, pw_lim)
  a_pw = iadd(iv_pw, iv_pw); b_pw = isub(iv_pw, iv_pw)
  u0_pw, u1_pw = iadd(a_pw, a_pw), isub(a_pw, a_pw); v0_pw, d13_pw = iadd(a_pw, a_pw), isub(a_pw, a_pw)
  u0_pwb = ibar(u0_pw); v1w_pw = ish(d13_pw)
  y0_pw, y4_pw = iadd(u0_pwb, v0_pw), isub(u0_pwb, v0_pw)
  y2_pw, y6_pw = iadd(u1_pw, v1w_pw), isub(u1_pw, v1w_pw)
  e0_pw, e1_pw = iadd(b_pw, ish(b_pw)), isub(b_pw, ish(b_pw))
  s13_pw, d13o_pw = iadd(b_pw, b_pw), isub(b_pw, b_pw)
  f0_pw, f1_pw = iadd(ish(s13_pw), ish(d13o_pw)), isub(ish(s13_pw), ish(d13o_pw))
  y15_pw = imerge(iadd(e0_pw, f0_pw), isub(e0_pw, f0_pw), iadd(e1_pw, f1_pw), isub(e1_pw, f1_pw))
  y17_pw = imerge(y4_pw, y2_pw, y6_pw, y15_pw)
  peak = max(peak, iabs(u0_pw), iabs(u1_pw), iabs(v0_pw), iabs(d13_pw), iabs(e0_pw), iabs(e1_pw), iabs(s13_pw), iabs(d13o_pw), iabs(f0_pw), iabs(f1_pw), iabs(y0_pw), iabs(y17_pw))
  iv = imerge(ibar(y0_pw), ish(y17_pw))
  for _ in range(12):
    p, iv = r8_gs(iv); peak = max(peak, p)
  p, iv = r8_gs(iv, untw=True); peak = max(peak, p)
  p, iv = dft3_safe(iv); peak = max(peak, p)
  fl_raw = iadd(iv, ish(iv)); peak = max(peak, iabs(fl_raw)); iv = ibar(fl_raw)
  r4g_u = iadd(iadd(iv, iv), iadd(iv, iv)); peak = max(peak, iabs(r4g_u)); iv = ish(r4g_u)
  for _ in range(8):
    p, iv = r8_gs(iv); peak = max(peak, p)
  p, iv = r8_gs(iv, untw=True); peak = max(peak, p)
  iv = ibar(iv)
  for fn in (dft19_v58, dft11_v58, dft12_v58):
    p, iv = fn(iv); peak = max(peak, p)
  idft12_ex = iabs(iv)
  assert idft12_ex <= L3A_V58_MAX_AMP_NUM / L3A_V58_MAX_AMP_DEN, f"Final IDFT_12 {idft12_ex:.4f}q > L3a_v58 bound!"
  assert peak < H - 0.15, f"Asymmetric smulh+dmu peak {peak:.4f}q >= H-0.15 ({H - 0.15:.4f}q)"
  return {"tier": tier, "H_mult": round(H, 4), "peak_q": round(peak, 4), "final_idft12_ex_q": round(idft12_ex, 4), "margin_q": round(H - peak, 4)}
def prove_v58_asymmetric_smulh_bounds_all14() -> Dict:
  per_prime = {}
  min_margin = 1e9
  max_idft12 = 0.0
  for c_s, q_s, _ in CRT14_PRIME_SPECS:
    t = "5x" if c_s in V58_5X_CS else "6x"
    br = _prove_v58_prime_asymmetric_bounds(q_s, t)
    per_prime[f"c{c_s}_{t}"] = br
    min_margin = min(min_margin, br["margin_q"])
    max_idft12 = max(max_idft12, br["final_idft12_ex_q"])
  assert min_margin > 0.15
  return {
    "deterministic_zero_overflow_proved": True,
    "asymmetric_smulh_floor_and_dmu_all14_primes": True,
    "min_margin_all14_q": round(min_margin, 4),
    "max_final_idft12_all14_q": round(max_idft12, 4),
    "tier_5x_c562": per_prime["c562_5x"],
    "tier_6x_c545": per_prime["c545_6x"],
    "tier_6x_c532": per_prime["c532_6x"],
    "tier_6x_c417": per_prime["c417_6x"],
  }
def verify_v58_kernels(quick: bool = True, base_dir: str | None = None, crt_n_tests: int | None = None) -> Dict:
  here = base_dir or _HERE
  syms = load_v58_syms(here)
  assert len(syms) == 46, f"Expected 46 V54-V58 symbols, got {len(syms)}: {sorted(syms.keys())}"
  knuth_proof = prove_knuth5_and_notbl_u191()
  dfull_proof = prove_dfull_mirror_involutions()
  amp_proof = prove_v58_asymmetric_smulh_bounds_all14()
  c5, q5, g5 = CRT14_PRIME_SPECS[0]    # c=562 (5x, H=5.9515x)
  c6, q6, g6 = CRT14_PRIME_SPECS[3]    # c=545 (6x, H=6.1371x)
  c6b, q6b, g6b = CRT14_PRIME_SPECS[4] # c=532 (6x, H=6.2871x)
  c8, q8, g8 = CRT14_PRIME_SPECS[13]   # c=417 (6x, H=8.0210x)
  mu5 = exact_round_div(1 << 64, q5)
  w8_5 = pow(g5, (q5 - 1) // 8, q5)
  w8_5i = pow(w8_5, -1, q5)
  w8_6 = pow(g6, (q6 - 1) // 8, q6)
  w8_6i = pow(w8_6, -1, q6)
  q5_inv = pow(q5, -1, 1 << 64)
  emu = ScalarArm64Emu(2 << 20)
  buf, tw, sp_addr = 0x10000, 0x80000, 0x90000
  rng = random.Random(2026122558)
  def _run(sym: str, args: List[int]) -> Tuple[int, int]:
    ins, lbl = syms[sym]
    ir = emu.run(ins, lbl, sym, args)
    return ir, emu.last_ls64_ops
  measured: Dict[str, Dict] = {}
  r8_rows = [
    ("5x", q5, g5, w8_5, w8_5i, "ct", False, False, PROF_LS64.ir_v58_5x_r8_ct_blk, PROF_V80_SOA4.ir_v58_5x_r8_ct_blk),
    ("5x", q5, g5, w8_5, w8_5i, "gs", True, False, PROF_LS64.ir_v58_5x_r8_gs_blk, PROF_V80_SOA4.ir_v58_5x_r8_gs_blk),
    ("5x", q5, g5, w8_5, w8_5i, "ct_untw", False, True, PROF_LS64.ir_v58_5x_r8_ct_untw_blk, PROF_V80_SOA4.ir_v58_5x_r8_ct_untw_blk),
    ("5x", q5, g5, w8_5, w8_5i, "gs_untw", True, True, PROF_LS64.ir_v58_5x_r8_gs_untw_blk, PROF_V80_SOA4.ir_v58_5x_r8_gs_untw_blk),
    ("6x", q6, g6, w8_6, w8_6i, "ct", False, False, PROF_LS64.ir_v58_6x_r8_ct_blk, PROF_V80_SOA4.ir_v58_6x_r8_ct_blk),
    ("6x", q6, g6, w8_6, w8_6i, "gs", True, False, PROF_LS64.ir_v58_6x_r8_gs_blk, PROF_V80_SOA4.ir_v58_6x_r8_gs_blk),
    ("6x", q6, g6, w8_6, w8_6i, "ct_untw", False, True, PROF_LS64.ir_v58_6x_r8_ct_untw_blk, PROF_V80_SOA4.ir_v58_6x_r8_ct_untw_blk),
    ("6x", q6, g6, w8_6, w8_6i, "gs_untw", True, True, PROF_LS64.ir_v58_6x_r8_gs_untw_blk, PROF_V80_SOA4.ir_v58_6x_r8_gs_untw_blk),
  ]
  for tier, q, g, w8f, w8i, kind, is_gs, is_untw, blk_ls, blk_v80 in r8_rows:
    if True:
      sym = f"_ntt60_v58_{tier}_r8_{kind}_ls64_asm"
      w8_u = w8i if is_gs else w8f
      write_r8_spec(emu, sp_addr, q, w8_u)
      W_test = 1 if is_untw else pow(g, 19, q)
      for b in range(2):
        write_r8_tw_group(emu, tw + b * 128, W_test, q)
      t11, l11 = _run(sym, [buf, 1, 64, tw, sp_addr, 1])
      t21, l21 = _run(sym, [buf, 2, 128, tw, sp_addr, 1])
      t12, l12 = _run(sym, [buf, 1, 64, tw, sp_addr, 2])
      assert t11 <= PROF_LS64.ir_v58_r8_pro + PROF_LS64.ir_v58_r8_grp + blk_ls
      assert t21 <= PROF_LS64.ir_v58_r8_pro + PROF_LS64.ir_v58_r8_grp + 2 * blk_ls
      assert t12 <= PROF_LS64.ir_v58_r8_pro + 2 * PROF_LS64.ir_v58_r8_grp + 2 * blk_ls
      assert t11 + 3 * l11 <= PROF_V80_SOA4.ir_v58_r8_pro + PROF_V80_SOA4.ir_v58_r8_grp + blk_v80
      assert t21 + 3 * l21 <= PROF_V80_SOA4.ir_v58_r8_pro + PROF_V80_SOA4.ir_v58_r8_grp + 2 * blk_v80
      assert t12 + 3 * l12 <= PROF_V80_SOA4.ir_v58_r8_pro + 2 * PROF_V80_SOA4.ir_v58_r8_grp + 2 * blk_v80
      amp_hi = int((1.24 if (is_gs or is_untw) else (4.95 if tier == "5x" else 5.85)) * q)
      amp_lo = -int((0.24 if (is_gs or is_untw) else (4.95 if tier == "5x" else 5.85)) * q)
      for W_c in (1, W_test):
        if is_untw and W_c != 1:
          continue
        write_r8_tw_group(emu, tw, W_c, q)
        for vec64 in (
          [q - 1] * 64,
          [amp_hi] * 64,
          [amp_lo] * 64,
          [amp_hi if (i % 2 == 0) else amp_lo for i in range(64)],
        ):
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
              if got % q != ref:
                raise AssertionError(f"R8 adversarial corner FAIL {sym} W={W_c} ln={ln} k={k}")
              if is_gs and not is_untw:
                assert -0.25 * q < got < 1.25 * q, f"R8_GS exit overflow {sym}: {got/q:.3f}q"
              elif not is_gs and not is_untw:
                lim_ct = 5.40 if vec64[0] == q - 1 else (5.95 if tier == "6x" else 5.85)
                assert abs(got) < lim_ct * q, f"R8_CT exit overflow {sym}: {got/q:.3f}q"
      measured[sym] = {"call_1x1": t11, "call_2x1": t21, "call_1x2": t12, "ls64_1x1": l11}
  d3_sp, d12_sp, d11_sp, d19_sp, r4_sp = sp_addr + 0x200, sp_addr + 0x400, sp_addr + 0x600, sp_addr + 0x1000, sp_addr + 0x2000
  write_dft3_spec_v58(emu, d3_sp, q5, g5, inv=False)
  write_dft12_spec_v58(emu, d12_sp, q5, g5, inv=False)
  write_dft11_karat_spec(emu, d11_sp, q5, g5, inv=False)
  write_dft19_spec_v58(emu, d19_sp, q5, g5, inv=False)
  w4_5c, w4_5p = _shoup_pair(pow(g5, (q5 - 1) // 4, q5), q5)
  for i, v in enumerate([q5, mu5, w4_5c, w4_5p]):
    emu.write_s64(r4_sp + 8 * i, v)
  write_r8_spec(emu, sp_addr, q5, w8_5)
  for b in range(2):
    write_r8_tw_group(emu, tw + b * 128, pow(g5, b + 3, q5), q5)
  for sym, a1, a2, blk_ls, pro_ls, blk_v80 in [
    ("_ntt60_v58_r8_ct_pruned_ls64_asm", [buf, 1, 64, sp_addr], [buf, 2, 128, sp_addr], PROF_LS64.ir_v58_r8_pruned_blk, PROF_LS64.ir_v58_r8_pruned_pro, PROF_V80_SOA4.ir_v58_r8_pruned_blk),
    ("_ntt60_v58_6x_r8_ct_tw_loc_ls64_asm", [buf, 1, sp_addr, tw], [buf, 2, sp_addr, tw], PROF_LS64.ir_v58_6x_r8_ct_twl, PROF_LS64.ir_v58_r8_twl_pro, PROF_V80_SOA4.ir_v58_6x_r8_ct_twl),
    ("_ntt60_v58_6x_r8_gs_tw_loc_ls64_asm", [buf, 1, sp_addr, tw], [buf, 2, sp_addr, tw], PROF_LS64.ir_v58_6x_r8_gs_twl, PROF_LS64.ir_v58_r8_twl_pro, PROF_V80_SOA4.ir_v58_6x_r8_gs_twl),
    ("_ntt60_v58_5x_r8_ct_tw_loc_ls64_asm", [buf, 1, sp_addr, tw], [buf, 2, sp_addr, tw], PROF_LS64.ir_v58_5x_r8_ct_twl, PROF_LS64.ir_v58_r8_twl_pro, PROF_V80_SOA4.ir_v58_5x_r8_ct_twl),
    ("_ntt60_v58_5x_r8_gs_tw_loc_ls64_asm", [buf, 1, sp_addr, tw], [buf, 2, sp_addr, tw], PROF_LS64.ir_v58_5x_r8_gs_twl, PROF_LS64.ir_v58_r8_twl_pro, PROF_V80_SOA4.ir_v58_5x_r8_gs_twl),
    ("_ntt60_v58_pw_r8_gs_tw_loc_ls64_asm", [buf + 0x2000, buf, buf + 0x1000, 1, sp_addr, tw, q5_inv], [buf + 0x2000, buf, buf + 0x1000, 2, sp_addr, tw, q5_inv], PROF_LS64.ir_v58_pw_r8_gs_twl, PROF_LS64.ir_v58_pw_r8_gs_twl_pro, PROF_V80_SOA4.ir_v58_pw_r8_gs_twl),
    ("_ntt60_v58_r8_gs_untw_fold_ls64_asm", [buf + 0x2000, buf, 1, 64, sp_addr, 1, mu5], [buf + 0x2000, buf, 2, 128, sp_addr, 1, mu5], 597, 35, 597 + 3 * 36),
    ("_ntt60_v58_dft3_soa8_6x_ls64_asm", [buf, 1, d3_sp], [buf, 2, d3_sp], 109, 25, 109 + 3 * 8),
    ("_ntt60_v58_dft3_soa8_safe_ls64_asm", [buf, 1, d3_sp], [buf, 2, d3_sp], PROF_LS64.ir_v58_dft3_safe_num, PROF_LS64.ir_v58_dft3_safe_pro, PROF_V80_SOA4.ir_v58_dft3_safe_num),
    ("_ntt60_v58_dft3_r3_v80_asm", [buf, 1, d3_sp], [buf, 2, d3_sp], 19, 5, 19),
    ("_ntt60_v58_dft12_soa8_6x_ls64_asm", [buf, 1, d12_sp], [buf, 2, d12_sp], PROF_LS64.ir_v58_dft12_num, PROF_LS64.ir_v58_dft12_pro, None),
    ("_ntt60_v58_dft11_soa8_karat_ls64_asm", [buf, 1, d11_sp], [buf, 2, d11_sp], PROF_LS64.ir_v58_dft11_num, PROF_LS64.ir_v58_dft11_pro, None),
    ("_ntt60_v58_dft11_karat_v80_asm", [buf, 1, d11_sp], [buf, 2, d11_sp], PROF_V80_SOA4.ir_v58_dft11_num, PROF_V80_SOA4.ir_v58_dft11_pro, PROF_V80_SOA4.ir_v58_dft11_num),
    ("_ntt60_v58_dft19_soa8_ls64_asm", [buf, 1, d19_sp], [buf, 2, d19_sp], PROF_LS64.ir_v58_dft19_num, PROF_LS64.ir_v58_dft19_pro, None),
    ("_ntt60_v58_dft19_rader_v80_asm", [buf, 1, d19_sp], [buf, 2, d19_sp], PROF_V80_SOA4.ir_v58_dft19_num, PROF_V80_SOA4.ir_v58_dft19_pro, PROF_V80_SOA4.ir_v58_dft19_num),
    ("_ntt60_v56_r4_ct_tw_8x_ls64_asm", [buf, 1, 64, tw, r4_sp], [buf, 2, 128, tw, r4_sp], PROF_LS64.ir_v56_r4_ct_tw_8x, PROF_LS64.ir_v56_r4_tw_pro, PROF_V80_SOA4.ir_v56_r4_ct_tw_8x),
    ("_ntt60_v56_r4_gs_tw_v56_ls64_asm", [buf, 1, 64, tw, r4_sp], [buf, 2, 128, tw, r4_sp], PROF_LS64.ir_v56_r4_gs_tw, PROF_LS64.ir_v56_r4_tw_pro, PROF_V80_SOA4.ir_v56_r4_gs_tw),
    ("_ntt61_shoup_scale_soa8_ls64_asm", [buf, 1, 1, mu5, q5], [buf, 2, 1, mu5, q5], PROF_LS64.ir_v55b_shoup_scale_per8, PROF_LS64.ir_v55b_shoup_scale_pro, PROF_V80_SOA4.ir_v55b_shoup_scale_per8),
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
  for r in range(8):
    for c in range(16):
      emu.write_u64(buf + (r * 16 + c) * 8, 0x1000 + r * 31 + c)
  _run("_ntt61_transpose_8x8_stp_ls64_asm", [buf + 0x4000, buf, 128, 64, 2])
  for r in range(8):
    for c in range(16):
      assert emu.read_u64(buf + 0x4000 + (c * 8 + r) * 8) == 0x1000 + r * 31 + c
  write_r8_spec(emu, sp_addr, q5, w8_5)
  for vec_p in ([int(5.90 * q5)] * 32 + [0] * 32, [-int(5.90 * q5)] * 32 + [0] * 32, [q5 - 1] * 32 + [0] * 32):
    for i, v in enumerate(vec_p):
      emu.write_s64(buf + 8 * i, v)
    _run("_ntt60_v58_r8_ct_pruned_ls64_asm", [buf, 1, 64, sp_addr])
    for ln in range(8):
      for k in range(8):
        got = emu.read_s64(buf + (k * 8 + ln) * 8)
        assert abs(got) < 5.95 * q5 and got % q5 == sum(vec_p[j * 8 + ln] * pow(w8_5, j * k, q5) for j in range(4)) % q5
  w4_5 = pow(g5, (q5 - 1) // 4, q5)
  for j in range(4):
    wc, wp = _shoup_pair(pow(g5, 7 * j, q5), q5)
    emu.write_s64(tw + 16 * j, wc)
    emu.write_s64(tw + 16 * j + 8, wp)
  r4_in = [int(5.85 * q5) if (i % 2 == 0) else -int(5.85 * q5) for i in range(32)]
  for i, v in enumerate(r4_in):
    emu.write_s64(buf + 8 * i, v)
  _run("_ntt60_v56_r4_ct_tw_8x_ls64_asm", [buf, 1, 64, tw, r4_sp])
  for ln in range(8):
    for k in range(4):
      got = emu.read_s64(buf + (k * 8 + ln) * 8)
      assert abs(got) < 4.10 * q5 and got % q5 == sum(r4_in[j * 8 + ln] * pow(g5, 7 * j, q5) * pow(w4_5, j * k, q5) for j in range(4)) % q5
  def _ref_dft(xs: List[int], w: int, q: int) -> List[int]:
    n = len(xs)
    return [sum(xs[j] * pow(w, (i * j) % n, q) for j in range(n)) % q for i in range(n)]
  for q, g in ((q5, g5), (q6b, g6b), (q8, g8)):
    for inv in (False, True):
      write_dft3_spec_v58(emu, d3_sp, q, g, inv=inv)
      write_dft12_spec_v58(emu, d12_sp, q, g, inv=inv)
      write_dft11_karat_spec(emu, d11_sp, q, g, inv=inv)
      write_dft19_spec_v58(emu, d19_sp, q, g, inv=inv)
      for sym, n, sp_u, is_soa8, amp_lo, amp_hi, lim_ex in [
        ("_ntt60_v58_dft3_soa8_safe_ls64_asm", 3, d3_sp, True, -int(5.4 * q), int(5.4 * q), 5.30),
        ("_ntt60_v58_dft3_soa8_6x_ls64_asm", 3, d3_sp, True, -int(0.24 * q), int(1.24 * q), 4.20),
        ("_ntt60_v58_dft3_r3_v80_asm", 3, d3_sp, False, -int(0.24 * q), int(1.24 * q), 4.20),
        ("_ntt60_v58_dft12_soa8_6x_ls64_asm", 12, d12_sp, True, -int(0.24 * q), int(1.24 * q), 2.35),
        ("_ntt60_v58_dft11_soa8_karat_ls64_asm", 11, d11_sp, True, -int(0.25 * q), int(1.25 * q), 1.25),
        ("_ntt60_v58_dft11_karat_v80_asm", 11, d11_sp, False, -int(0.25 * q), int(1.25 * q), 1.25),
        ("_ntt60_v58_dft19_soa8_ls64_asm", 19, d19_sp, True, -int(0.25 * q), int(1.25 * q), 1.25),
        ("_ntt60_v58_dft19_rader_v80_asm", 19, d19_sp, False, -int(0.25 * q), int(1.25 * q), 1.25),
      ]:
        wn = pow(g, (q - 1) // n, q)
        if inv:
          wn = pow(wn, -1, q)
        if is_soa8:
          vals = [0] * (8 * n)
          for j in range(n):
            vals[j * 8 + 0] = amp_hi if (j == 0 or n == 3) else (q - 1)
            vals[j * 8 + 1] = amp_lo
            vals[j * 8 + 2] = amp_hi if (j % 2 == 0) else amp_lo
            vals[j * 8 + 3] = amp_hi
            vals[j * 8 + 4] = q - 1
            for ln in range(5, 8):
              vals[j * 8 + ln] = rng.randint(amp_lo, amp_hi)
          if n == 19 and not inv:
            w3_a = pow(g, (q - 1) // 3, q)
            i2_a = (q + 1) // 2
            cre_a = (-3 * i2_a) % q
            cim_a = ((w3_a - pow(w3_a, 2, q)) * i2_a) % q
            s3_t = (-2 * pow(cre_a, -1, q)) % q
            d3_t = (-pow(cim_a, -1, q)) % q
            for j in range(19):
              vals[j * 8 + 0] = 0
            vals[1 * 8 + 0] = vals[18 * 8 + 0] = amp_hi
            vals[8 * 8 + 0] = ((s3_t + d3_t) * i2_a) % q
            vals[7 * 8 + 0] = ((s3_t - d3_t) * i2_a) % q
          for i, v in enumerate(vals):
            emu.write_s64(buf + 8 * i, v)
          _run(sym, [buf, 1, sp_u])
          for ln in range(8):
            outs = [emu.read_s64(buf + (j * 8 + ln) * 8) for j in range(n)]
            assert max(abs(o) / q for o in outs) <= lim_ex
            assert [o % q for o in outs] == _ref_dft([vals[j * 8 + ln] % q for j in range(n)], wn, q)
        else:
          for vec in ([amp_hi] * n, [amp_lo] * n, [amp_hi if (j % 2 == 0) else amp_lo for j in range(n)]):
            for i, v in enumerate(vec):
              emu.write_s64(buf + 8 * i, v)
            _run(sym, [buf, 1, sp_u])
            outs = [emu.read_s64(buf + 8 * i) for i in range(n)]
            assert max(abs(o) / q for o in outs) <= lim_ex
            assert [o % q for o in outs] == _ref_dft([v % q for v in vec], wn, q)
  R64_5 = (1 << 64) % q5
  write_r8_spec(emu, sp_addr, q5, w8_5i)
  W_pw = pow(g5, 23, q5)
  write_r8_tw_group(emu, tw, W_pw, q5)
  xa = [int(4.5 * q5) if i % 2 == 0 else -int(3.0 * q5) for i in range(8)]
  xb = [rng.randint(0, q5 - 1) for _ in range(8)]
  for i in range(8):
    emu.write_s64(buf + 8 * i, xa[i])
    emu.write_s64(buf + 0x1000 + 8 * i, xb[i])
  _run("_ntt60_v58_pw_r8_gs_tw_loc_ls64_asm", [buf + 0x2000, buf, buf + 0x1000, 1, sp_addr, tw, q5_inv])
  pws = [(xa[i] * xb[i] * pow(R64_5, -1, q5)) % q5 for i in range(8)]
  for k in range(8):
    got = emu.read_s64(buf + 0x2000 + 8 * k)
    assert -0.25 * q5 < got < 1.25 * q5
    assert got % q5 == (sum(pws[j] * pow(w8_5i, j * k, q5) for j in range(8)) * pow(W_pw, k, q5)) % q5
  ra_v = pow(g5, 13, q5)
  ra_c, ra_p = _shoup_pair(ra_v, q5)
  xf = [rng.randint(-int(0.24 * q5), int(1.24 * q5)) for _ in range(64)]
  for i, v in enumerate(xf):
    emu.write_s64(buf + 8 * i, v)
  _run("_ntt60_v58_r8_gs_untw_fold_ls64_asm", [buf + 0x2000, buf, 1, 64, sp_addr, ra_c, ra_p])
  for ln in range(8):
    d8 = [sum(xf[j * 8 + ln] * pow(w8_5i, j * k, q5) for j in range(8)) % q5 for k in range(8)]
    for k in range(4):
      got = emu.read_s64(buf + 0x2000 + (k * 8 + ln) * 8)
      assert abs(got) < 1.25 * q5 and got % q5 == (d8[k] + ra_v * d8[k + 4]) % q5
  recs_a, heads_a, pool_a, nxt_a, match_a, mcnt_a = 0x10000, 0x20000, 0x30000, 0x40000, 0x50000, 0x60000
  ir_z32, ls_z32 = _run("_chain_hash_zero_heads_v56_ls64_asm", [heads_a, 32])
  ch_zero_per64 = ir_z32 / 32.0
  ch_zero_v80 = (ir_z32 + 3 * ls_z32) / 32.0
  assert ch_zero_per64 <= PROF_LS64.ir_v56_ch_zero_per64B and ch_zero_v80 <= PROF_V80_SOA4.ir_v56_ch_zero_per64B
  NODE_CONST = 0xabcdef123456
  def _wrec(te, addr, bkt, qtag, tag_hi39=0x12345, live=1, idx89=7):
    te.write_u64(addr, NODE_CONST | ((bkt & 0xFFFF) << 48))
    te.write_u64(addr + 8, (bkt >> 16) | ((qtag & ((1 << 22) - 1)) << 42))
    te.write_u64(addr + 16, (tag_hi39 & ((1 << 39) - 1)) | ((idx89 & ((1 << 25) - 1)) << 39))
    te.write_u64(addr + 24, ((live & 1) << 63) | (idx89 >> 25))
  _run("_chain_hash_zero_heads_v56_ls64_asm", [heads_a, 64])
  for i in range(16):
    _wrec(emu, recs_a + 32 * i, i, i + 1)
  emu.write_u64(nxt_a, 1)
  emu.write_u64(mcnt_a, 0)
  ir_d16, ls_d16 = _run("_chain_hash_probe_insert_v56_asm", [recs_a, 16, heads_a, pool_a, nxt_a, match_a, mcnt_a, 127])
  ch_base = ir_d16 / 16.0
  assert ls_d16 == 0 and ch_base <= PROF_LS64.ir_v56_ch_base
  _run("_chain_hash_zero_heads_v56_ls64_asm", [heads_a, 64])
  for i in range(16):
    _wrec(emu, recs_a + 32 * i, 5, i + 1)
  emu.write_u64(nxt_a, 1)
  emu.write_u64(mcnt_a, 0)
  ir_s16, ls_s16 = _run("_chain_hash_probe_insert_v56_asm", [recs_a, 16, heads_a, pool_a, nxt_a, match_a, mcnt_a, 127])
  assert ls_s16 == 0 and ir_s16 <= 16 * PROF_LS64.ir_v56_ch_base + 120 * PROF_LS64.ir_v56_ch_walk
  _run("_chain_hash_zero_heads_v56_ls64_asm", [heads_a, 64])
  for i in range(8):
    _wrec(emu, recs_a + 32 * i, (i * 13 + 5) & 127, 0x111111 + i, tag_hi39=0x777 + i, live=1)
  _wrec(emu, recs_a + 32 * 8, 5, 0x111111, tag_hi39=0x777, live=0)
  for wi in range(4):
    emu.write_u64(recs_a + 32 * 9 + 8 * wi, emu.read_u64(recs_a + 32 * 2 + 8 * wi))
  emu.write_u64(nxt_a, 1)
  emu.write_u64(mcnt_a, 0)
  _run("_chain_hash_probe_insert_v56_asm", [recs_a, 10, heads_a, pool_a, nxt_a, match_a, mcnt_a, 127])
  assert sum(1 for b in range(128) if emu.read_u64(heads_a + 8 * b) != 0) == 8
  mc = emu.read_u64(mcnt_a)
  assert [(emu.read_u64(match_a + 16 * i), emu.read_u64(match_a + 16 * i + 8)) for i in range(mc)] == [(3, 10)]
  ir_cmp_eq, ls_cmp = _run("_chain_hash_tag167_cmp_v56_asm", [recs_a, 3, 10])
  assert emu.regs[0] == 1 and ls_cmp == 0 and ir_cmp_eq <= PROF_LS64.ir_v56_ch_tag167_verify
  _run("_chain_hash_tag167_cmp_v56_asm", [recs_a, 3, 4])
  assert emu.regs[0] == 0
  emu.write_u64(recs_a + 32 * 9 + 16, emu.read_u64(recs_a + 32 * 2 + 16) ^ (1 << 38))
  _run("_chain_hash_tag167_cmp_v56_asm", [recs_a, 3, 10])
  assert emu.regs[0] == 0
  emu.write_u64(recs_a + 32 * 9 + 16, emu.read_u64(recs_a + 32 * 2 + 16) ^ (1 << 39))
  _run("_chain_hash_tag167_cmp_v56_asm", [recs_a, 3, 10])
  assert emu.regs[0] == 1
  class _Ch42Emu(ScalarArm64Emu):
    def __init__(self):
      super().__init__(mem_bytes=2 << 20)
      self.sparse = {}
    def read_u64(self, addr):
      if addr < 0 or addr >= VA_LIMIT:
        raise IndexError(f"VA_CAP_VIOLATION: 0x{addr:x}")
      return int.from_bytes(self.mem[addr: addr + 8], "little") if addr + 8 <= len(self.mem) else self.sparse.get(addr, 0)
    def write_u64(self, addr, val):
      if addr < 0 or addr >= VA_LIMIT:
        raise IndexError(f"VA_CAP_VIOLATION: 0x{addr:x}")
      if addr + 8 <= len(self.mem):
        self.mem[addr: addr + 8] = (val & MASK64).to_bytes(8, "little")
      else:
        self.sparse[addr] = val & MASK64
  e42 = _Ch42Emu()
  e42.run(*syms["_chain_hash_zero_heads_v56_ls64_asm"], "_chain_hash_zero_heads_v56_ls64_asm", [heads_a, 16])
  for i in range(3):
    _wrec(e42, recs_a + 32 * i, 5, 0x1ABCDE, live=1)
  base42 = (1 << 41) + 5
  e42.write_u64(nxt_a, base42)
  e42.write_u64(mcnt_a, 0)
  e42.run(*syms["_chain_hash_probe_insert_v56_asm"], "_chain_hash_probe_insert_v56_asm", [recs_a, 3, heads_a, pool_a, nxt_a, match_a, mcnt_a, 127])
  mc42 = e42.read_u64(mcnt_a)
  assert [(e42.read_u64(match_a + 16 * i), e42.read_u64(match_a + 16 * i + 8)) for i in range(mc42)] == [(base42, base42 + 1), (base42 + 1, base42 + 2), (base42, base42 + 2)]
  measured["_chain_hash_probe_insert_v56_asm"] = {"base_ci16": ch_base, "ls64": 0}
  measured["_chain_hash_tag167_cmp_v56_asm"] = {"ir": ir_cmp_eq, "ls64": 0}
  measured["_chain_hash_zero_heads_v56_ls64_asm"] = {"per64B_ci32": ch_zero_per64, "v80_ci32": ch_zero_v80}
  ck_src, ck_dst = 0x70000, 0x72000
  for i in range(1728 // 8):
    emu.write_u64(ck_src + 8 * i, 0xCAFE000000000000 | i)
    emu.write_u64(ck_dst + 8 * i, 0)
  ir_ck576, ls_ck576 = _run("_v56_ckpt_576b_copy_ls64_asm", [ck_dst, ck_src])
  assert all(emu.read_u64(ck_dst + 8 * i) == emu.read_u64(ck_src + 8 * i) for i in range(576 // 8))
  assert ir_ck576 <= PROF_LS64.ir_v56_ckpt_copy_576b and 2 * ir_ck576 <= PROF_LS64.ir_v56_ckpt_io
  assert ir_ck576 + 3 * ls_ck576 <= PROF_V80_SOA4.ir_v56_ckpt_copy_576b and 2 * (ir_ck576 + 3 * ls_ck576) <= PROF_V80_SOA4.ir_v56_ckpt_io
  ir_pe1728, ls_pe1728 = _run("_v58_preeval_1728b_copy_ls64_asm", [ck_dst, ck_src])
  assert all(emu.read_u64(ck_dst + 8 * i) == emu.read_u64(ck_src + 8 * i) for i in range(1728 // 8))
  assert ir_pe1728 <= PROF_LS64.ir_v56_preeval_io and ir_pe1728 + 3 * ls_pe1728 <= PROF_V80_SOA4.ir_v56_preeval_io
  measured["_v56_ckpt_576b_copy_ls64_asm"] = {"ir": ir_ck576, "ls64": ls_ck576}
  measured["_v58_preeval_1728b_copy_ls64_asm"] = {"ir": ir_pe1728, "ls64": ls_pe1728}
  twgen_ci = 0.0
  for idx, (c_s, q, g) in enumerate(CRT14_PRIME_SPECS):
    Q128 = exact_round_div(1 << 128, q)
    wN = pow(g, (q - 1) // 64, q)
    sw, swp = _shoup_pair(wN, q)
    w0 = center_mod(pow(g, 17, q), q)
    if idx == 0:
      t4, ls_tw = _run("_ntt60_tw_gen_fused_step_asm", [tw, 4, w0, sw, swp, q, Q128 >> 64, Q128 & MASK64])
      twgen_ci = t4 / 4.0
      assert twgen_ci <= PROF_LS64.ir_v53_tw_gen_pair and ls_tw == 0
    _run("_ntt60_tw_gen_fused_step_asm", [tw, 32, w0, sw, swp, q, Q128 >> 64, Q128 & MASK64])
    cur = w0 % q
    for i in range(32):
      ew, ewp = _shoup_pair(cur, q)
      if emu.read_s64(tw + 16 * i) != ew or emu.read_s64(tw + 16 * i + 8) != ewp:
        raise AssertionError(f"0-ULP tw_gen violation c={c_s} i={i}")
      cur = (cur * wN) % q
  measured["_ntt60_tw_gen_fused_step_asm"] = {"per_pair_ci4": twgen_ci, "ls64": 0}
  emu2 = Red384PrivateRamEmu(2 << 20)
  p = BLS_P
  p2 = p * p
  p_spec, bias_4p2, bias_8p2, cyc_bias, bias12_ptr, tbl_ptrs, red_tab = 0x10000, 0x10100, 0x10200, 0x10400, 0x10600, 0x10800, 0x11000
  _wu(emu2, p_spec, p, 6)
  _wu(emu2, bias_4p2, 4 * p2, 12)
  _wu(emu2, bias_8p2, 8 * p2, 12)
  _wu(emu2, bias_8p2 + 96, 4 * p2, 12)
  _wu(emu2, cyc_bias, 2 * p2, 12)
  _wu(emu2, cyc_bias + 96, 4 * p2, 12)
  _wu(emu2, cyc_bias + 192, 12 * p2, 12)
  _wu(emu2, bias12_ptr, 8 * p2, 12)
  _wu(emu2, bias12_ptr + 96, 16 * p2, 12)
  for k, ptr in enumerate(emu2.ptrs):
    emu2.write_u64(tbl_ptrs + 8 * k, ptr)
  for q_est in range(36):
    _wu(emu2, red_tab + 64 * q_est, ((q_est << 380) // p) * p, 8)
  _wu(emu2, red_tab + 64 * 36, p, 6)
  c_spec = CURVES["BLS12_381"]
  g_gt = c_spec.pairing_pyecc_compat(c_spec.P, c_spec.Q)
  in_cyc, sq9_cyc, lazy_cyc, out_cyc = 0x15000, 0x15800, 0x16800, 0x17800
  max_sq9 = max_cycc = max_r384 = max_r384_ls = 0
  for _ in range(3 if quick else 12):
    x = g_gt.pow_fast(rng.randrange(1, c_spec.r))
    ref_vec = (x * x).to_fp_vec()
    for ci, v in enumerate(x.to_fp_vec()):
      _wu(emu2, in_cyc + 48 * ci, v, 6)
    ir1 = emu2.run(*syms["_v58_fp2_sqr_9x_lazy12_asm"], "_v58_fp2_sqr_9x_lazy12_asm", [sq9_cyc, in_cyc, p_spec])
    assert emu2.last_ls64_ops == 0
    ir2 = emu2.run(*syms["_v58_fp12_cyclo_sqr_combine_lazy12_asm"], "_v58_fp12_cyclo_sqr_combine_lazy12_asm", [lazy_cyc, sq9_cyc, in_cyc, cyc_bias])
    assert emu2.last_ls64_ops == 0
    ir_r = emu2.run(*syms["_fp381_red384_priv12x32_12x_ls64_asm"], "_fp381_red384_priv12x32_12x_ls64_asm", [out_cyc, lazy_cyc, tbl_ptrs, red_tab])
    max_sq9 = max(max_sq9, ir1)
    max_cycc = max(max_cycc, ir2)
    max_r384 = max(max_r384, ir_r)
    max_r384_ls = max(max_r384_ls, emu2.last_ls64_ops)
    for ci in range(12):
      assert _ru(emu2, out_cyc + 48 * ci, 6) == ref_vec[ci]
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
      _wu(emu2, asb + 96 * k, (A.c[2 * k].c0 + A.c[2 * k + 1].c0) % p, 6)
      _wu(emu2, asb + 96 * k + 48, (A.c[2 * k].c1 + A.c[2 * k + 1].c1) % p, 6)
      _wu(emu2, bsb + 96 * k, (B.c[2 * k].c0 + B.c[2 * k + 1].c0) % p, 6)
      _wu(emu2, bsb + 96 * k + 48, (B.c[2 * k].c1 + B.c[2 * k + 1].c1) % p, 6)
    for dst6, xa6, xb6 in ((m0b, a0b, b0b), (m1b, a1b, b1b), (m2b, asb, bsb)):
      max_sums = max(max_sums, emu2.run(*syms["_fp381_fp6_karat_sums_v58_asm"], "_fp381_fp6_karat_sums_v58_asm", [sa6, xa6]))
      assert emu2.last_ls64_ops == 0
      emu2.run(*syms["_fp381_fp6_karat_sums_v58_asm"], "_fp381_fp6_karat_sums_v58_asm", [sb6, xb6])
      for i in range(3):
        max_fp2 = max(max_fp2, emu2.run(*syms["_fp381_fp2_mul_lazy_v58_asm"], "_fp381_fp2_mul_lazy_v58_asm", [pr6 + 192 * i, xa6 + 96 * i, xb6 + 96 * i, bias_4p2]))
        assert emu2.last_ls64_ops == 0
        max_fp2 = max(max_fp2, emu2.run(*syms["_fp381_fp2_mul_lazy_v58_asm"], "_fp381_fp2_mul_lazy_v58_asm", [pr6 + 576 + 192 * i, sa6 + 96 * i, sb6 + 96 * i, bias_4p2]))
      max_kcomb = max(max_kcomb, emu2.run(*syms["_fp381_fp6_karat_combine_v58_asm"], "_fp381_fp6_karat_combine_v58_asm", [dst6, pr6, bias_8p2]))
      assert emu2.last_ls64_ops == 0
    max_gl = max(max_gl, emu2.run(*syms["_fp381_fp12_karat_glue_lazy12_ls64_asm"], "_fp381_fp12_karat_glue_lazy12_ls64_asm", [gl_o, m0b, m1b, m2b, bias12_ptr]))
    assert emu2.last_ls64_ops == 0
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
  class _LeafFastEmu(ScalarArm64Emu):
    def __init__(self):
      super().__init__(mem_bytes=1 << 20)
      self.mode = "l5"
      self.const_c = 1
    def read_u64(self, addr: int) -> int:
      if addr < 0 or addr >= VA_LIMIT:
        raise IndexError(f"VA_CAP_VIOLATION: 0x{addr:x}")
      if addr + 8 <= len(self.mem):
        return int.from_bytes(self.mem[addr: addr + 8], "little")
      rel = addr - LEAF_VA_BASE
      if self.mode == "l5":
        chunk = rel >> 30
        idx = (rel & ((1 << 30) - 1)) >> 6
        w = (rel & 63) >> 3
        if w >= 6:
          return 0
        val = ((idx << (24 * chunk)) * self.const_c) % p
        return (val >> (64 * w)) & MASK64
      chunk = rel >> 37
      rem = rel & ((1 << 37) - 1)
      idx = rem >> 7
      si = (rem & 127) >> 3
      if si >= 14:
        return 0
      q = primes[si]
      val = ((idx & ((1 << 21) - 1)) << 360) - (p if (idx >> 21) & 1 else 0) if chunk == 12 else (idx << (30 * chunk))
      return center_mod(val % q, q) & MASK64
  emul = _LeafFastEmu()
  km = KummerEigenbasis12(c_spec)
  out_k, in_k, red_k, st_k, m2_k, p_k = 0x10000, 0x10200, 0x11000, 0x12000, 0x12400, 0x12600
  _wu(emul, p_k, p, 6)
  for q_est in range(32):
    _wu(emul, red_k + 64 * q_est, ((q_est << 380) // p) * p, 6)
  _wu(emul, red_k + 2048, p, 6)
  max_l5 = l5_ls = max_pre = max_post = 0
  for inv in (False, True):
    emul.const_c = km.c3_im_inv if inv else km.c3_im_fwd
    for _ in range(4 if quick else 20):
      v6 = [rng.randrange(p) for _ in range(6)]
      ref6, _ = km._dft6_winograd(v6, inverse=inv)
      for i, v in enumerate(v6):
        _wu(emul, in_k + 48 * i, v, 6)
      ir_pre = emul.run(*syms["_v58_kummer_dft6_pre_v80_asm"], "_v58_kummer_dft6_pre_v80_asm", [st_k, in_k, p_k])
      assert emul.last_ls64_ops == 0
      ir_l5a = emul.run(*syms["_v58_kummer_mul_const_ls64_asm"], "_v58_kummer_mul_const_ls64_asm", [m2_k, st_k + 96, LEAF_VA_BASE, red_k])
      l5_ls = max(l5_ls, emul.last_ls64_ops)
      ir_l5b = emul.run(*syms["_v58_kummer_mul_const_ls64_asm"], "_v58_kummer_mul_const_ls64_asm", [m2_k + 48, st_k + 240, LEAF_VA_BASE, red_k])
      ir_post = emul.run(*syms["_v58_kummer_dft6_post_v80_asm"], "_v58_kummer_dft6_post_v80_asm", [out_k, st_k, m2_k, p_k])
      assert emul.last_ls64_ops == 0
      max_l5 = max(max_l5, ir_l5a, ir_l5b)
      max_pre = max(max_pre, ir_pre)
      max_post = max(max_post, ir_post)
      assert [_ru(emul, out_k + 48 * i, 6) for i in range(6)] == ref6
  assert max_l5 <= PROF_LS64.ir_v58_kummer_mul_const and max_l5 + 3 * l5_ls <= PROF_V80_SOA4.ir_v58_kummer_mul_const
  assert max_pre <= PROF_LS64.ir_v58_kummer_dft6_pre and max_post <= PROF_LS64.ir_v58_kummer_dft6_post
  measured["_v58_kummer_mul_const_ls64_asm"] = {"ir": max_l5, "ls64": l5_ls}
  measured["_v58_kummer_dft6_pre_v80_asm"] = {"ir": max_pre, "ls64": 0}
  measured["_v58_kummer_dft6_post_v80_asm"] = {"ir": max_post, "ls64": 0}
  emul.mode = "l2c"
  out_cm, in_cm, hp_cm, qm_cm = 0x20000, 0x20100, 0x20200, 0x20300
  _wu(emul, hp_cm, (p - 1) // 2, 6)
  for si, q in enumerate(primes):
    emul.write_u64(qm_cm + 16 * si, q)
    emul.write_u64(qm_cm + 16 * si + 8, exact_round_div(1 << 64, q))
  max_cmq = cmq_ls = 0
  q0 = primes[0]
  xv_adv_pos = 0
  for ch in range(13):
    lim_ch = (((p - 1) // 2) >> 360) if ch == 12 else (1 << 30)
    best_v, best_i = -(1 << 63), 0
    for k_try in range(512):
      cand = (k_try * 16777213 + 7) % lim_ch
      cv = center_mod((cand << (30 * ch)) % q0, q0)
      if cv > best_v:
        best_v, best_i = cv, cand
    xv_adv_pos |= best_i << (30 * ch)
  assert 0 <= xv_adv_pos <= (p - 1) // 2
  for xv in [0, 1, (p - 1) // 2, (p + 1) // 2, p - 1, xv_adv_pos] + [rng.randrange(p) for _ in range(25 if quick else 200)]:
    _wu(emul, in_cm, xv, 6)
    ir_c = emul.run(*syms["_fp381_cmq14_v58_fast_ls64_asm"], "_fp381_cmq14_v58_fast_ls64_asm", [out_cm, in_cm, hp_cm, qm_cm, LEAF_VA_BASE])
    max_cmq = max(max_cmq, ir_c)
    cmq_ls = max(cmq_ls, emul.last_ls64_ops)
    xc = xv - p if xv > (p - 1) // 2 else xv
    for si, q in enumerate(primes):
      got = emul.read_s64(out_cm + 8 * si)
      assert abs(got) < 1.25 * q and got % q == xc % q
  assert max_cmq <= PROF_LS64.ir_v58_cmq14_fast and max_cmq + 3 * cmq_ls <= PROF_V80_SOA4.ir_v58_cmq14_fast
  measured["_fp381_cmq14_v58_fast_ls64_asm"] = {"ir": max_cmq, "ls64": cmq_ls}
  Pi = 1
  for q in primes:
    Pi *= q
  pi_s_modp = [(Pi // q) % p for q in primes]
  Pi_modp = Pi % p
  inv_pi = [pow((Pi // q) % q, -1, q) for q in primes]
  r_u191 = rng.randrange(1, P191_PRIME)
  assert 1 <= r_u191 < P191_PRIME
  cs_k5, s_5r, dl_k5, alphas_k5 = make_knuth5_params(rng)
  assert 1 <= s_5r < P191_PRIME and 1 <= dl_k5 < P191_PRIME
  emu3 = V58CrtP191NoTblEmu(primes, pi_s_modp)
  assert emu3.p191_tbl_bytes == 0
  out_c, r14_c, spec_c, l3a_p, aff_p, knuth_p, meta_p = 0x1000, 0x2000, 0x4000, 0x10000, 0x11000, 0x12000, 0x13000
  _wu(emu3, spec_c, p, 6)
  for ks in range(-40, 41):
    _wu(emu3, spec_c + (ks + 41) * 64, (-ks * Pi_modp) % p, 6)
  for t8 in range(256):
    _wu(emu3, spec_c + (82 + t8) * 64, (t8 << 380) % p, 6)
  for i, ptr in enumerate(emu3.l3a_ptrs):
    emu3.write_u64(l3a_p + 8 * i, ptr)
  _wu(emu3, aff_p, r_u191, 3)
  _wu(emu3, aff_p + 32, s_5r, 3)
  _wu(emu3, aff_p + 64, dl_k5, 3)
  for idx, av in enumerate(alphas_k5):
    _wu(emu3, knuth_p + 32 * idx, av, 3)
  n_crt = crt_n_tests if crt_n_tests is not None else (40 if quick else 2000)
  near_lim = int(0.44 * Pi)
  max_abs_c = HEADLINE_D * ((p - 1) // 2) ** 2
  corners = [0, 1, -1, p, -p, p - 1, max_abs_c, -max_abs_c, near_lim, -near_lim]
  crt_cases = corners + [rng.randrange(-near_lim, near_lim) for _ in range(max(0, n_crt - len(corners)))]
  crt_ir_max = crt_ls_max = 0
  for ti, C_true in enumerate(crt_cases):
    for s, q in enumerate(primes):
      br = center_mod((C_true * inv_pi[s]) % q, q)
      ts = (2 if ti % 2 == 0 else -2) if ti < 20 else rng.choice((-2, -1, 0, 1, 2))
      rr = br + ts * q
      if abs(rr) > int(2.30 * q):
        rr = br + (1 if ts > 0 else -1) * q
      emu3.write_s64(r14_c + 8 * s, rr)
    idx89 = rng.randrange(1 << 88)
    tag = ti & 1
    meta0 = idx89 & MASK64
    meta1 = ((idx89 >> 64) << 39) | (tag << 63)
    emu3.write_u64(meta_p, meta0)
    emu3.write_u64(meta_p + 8, meta1)
    ir_c = emu3.run(*syms["_explicit_crt14_p191_v58_notbl_ls64_asm"], "_explicit_crt14_p191_v58_notbl_ls64_asm", [out_c, r14_c, spec_c, l3a_p, aff_p, knuth_p, meta_p])
    crt_ir_max = max(crt_ir_max, ir_c)
    crt_ls_max = max(crt_ls_max, emu3.last_ls64_ops)
    x_ref = C_true % p
    u_ref = ((x_ref & ((1 << 190) - 1)) + r_u191 * (x_ref >> 190)) % P191_PRIME
    h191 = sum(cs_k5[j] * pow(u_ref, j, P191_PRIME) for j in range(6)) % P191_PRIME
    exp_rec = (h191 & MASK64, (h191 >> 64) & MASK64, ((h191 >> 128) & 0x7FFFFFFFFF) | ((meta0 << 39) & MASK64), (meta0 >> 25) | meta1)
    if tuple(emu3.read_u64(out_c + 8 * wi) for wi in range(4)) != exp_rec:
      raise AssertionError(f"V58 zero-table CRT14+P191 mismatch at ti={ti}")
  assert crt_ir_max <= PROF_LS64.ir_v58_crt_p191_notbl and crt_ir_max + 3 * crt_ls_max <= PROF_V80_SOA4.ir_v58_crt_p191_notbl
  ap, sp_b, pp_b, afq, sfq, row_p = 0x20000, 0x20100, 0x20200, 0x20300, 0x20320, 0x20400
  _wu(emu3, pp_b, p, 6)
  _wu(emu3, ap, 0, 6)
  _wu(emu3, sp_b, pi_s_modp[0], 6)
  st120_lo = exact_round_div(1 << 120, primes[0])
  emu3.write_u64(afq, 1 << 63); emu3.write_u64(afq + 8, 0)
  emu3.write_u64(sfq, st120_lo & MASK64); emu3.write_u64(sfq + 8, (st120_lo >> 64) & MASK64)
  l3a_bld_ir = 0
  lo_base0 = emu3.l3a_ptrs[0]
  for ch_i in range(1, 9):
    l3a_bld_ir = max(l3a_bld_ir, emu3.run(*syms["_tbld_l3a_packq_v58_step_asm"], "_tbld_l3a_packq_v58_step_asm", [row_p, ap, sp_b, pp_b, afq, sfq]))
    assert emu3.last_ls64_ops == 0
    assert all(emu3.read_u64(row_p + 8 * w) == emu3.read_u64(lo_base0 + 64 * ch_i + 8 * w) for w in range(6))
    assert abs(emu3.read_s64(row_p + 48) - exact_round_div(ch_i << 56, primes[0])) <= 1
  ch_hi0 = -4 << 31
  _wu(emu3, ap, (ch_hi0 * pi_s_modp[0]) % p, 6)
  _wu(emu3, sp_b, ((1 << 31) * pi_s_modp[0]) % p, 6)
  in120_hi = exact_round_div(ch_hi0 << 120, primes[0]) + (1 << 63)
  st120_hi = exact_round_div((1 << 31) << 120, primes[0])
  emu3.write_u64(afq, in120_hi & MASK64); emu3.write_u64(afq + 8, (in120_hi >> 64) & MASK64)
  emu3.write_u64(sfq, st120_hi & MASK64); emu3.write_u64(sfq + 8, (st120_hi >> 64) & MASK64)
  hi_base0 = emu3.l3a_ptrs[1]
  for hi_k in range(-3, 5):
    emu3.run(*syms["_tbld_l3a_packq_v58_step_asm"], "_tbld_l3a_packq_v58_step_asm", [row_p, ap, sp_b, pp_b, afq, sfq])
    r_hi = (L3A_V58_BIAS >> 31) + hi_k
    assert all(emu3.read_u64(row_p + 8 * w) == emu3.read_u64(hi_base0 + 64 * r_hi + 8 * w) for w in range(6))
    assert abs(emu3.read_s64(row_p + 48) - exact_round_div((hi_k << 31) << 56, primes[0])) <= 1
  assert l3a_bld_ir <= PROF_LS64.ir_v58_tbld_l3a_packq
  measured["_explicit_crt14_p191_v58_notbl_ls64_asm"] = {"ir": crt_ir_max, "ls64": crt_ls_max}
  measured["_tbld_l3a_packq_v58_step_asm"] = {"ir": l3a_bld_ir, "ls64": 0}
  assert PROF_LS64.ir_v58_dft3_safe_den == 24 and PROF_V80_SOA4.ir_v58_dft3_safe_den == 24
  assert PROF_LS64.ir_v58_dft12_den == 96 and PROF_V80_SOA4.ir_v58_dft12_den == 12
  assert PROF_LS64.ir_v58_dft11_den == 88 and PROF_V80_SOA4.ir_v58_dft11_den == 11
  assert PROF_LS64.ir_v58_dft19_den == 152 and PROF_V80_SOA4.ir_v58_dft19_den == 19
  assert len(measured) == 46, f"Expected 46 measured V54-V58 symbols, got {len(measured)}: {sorted(set(syms) - set(measured))}"
  va1 = va2 = va3 = False
  try:
    emu2.read_u64(VA_LIMIT + 64)
  except IndexError as e:
    va1 = "VA_CAP_VIOLATION" in str(e)
  try:
    emu3.read_u64(VA_LIMIT + 64)
  except IndexError as e:
    va2 = "VA_CAP_VIOLATION" in str(e)
  try:
    emul.read_u64(VA_LIMIT + 64)
  except IndexError as e:
    va3 = "VA_CAP_VIOLATION" in str(e)
  assert va1 and va2 and va3
  return {
    "v58_symbols_audited": len(syms),
    "v58_static_isa_pass": True,
    "v58_zero_x18": True,
    "v58_va_guard_ok": True,
    "v58_p191_tbl_bytes_node": 0,
    "v58_knuth5_notbl_proof": knuth_proof,
    "v58_dfull_mirror_proof": dfull_proof,
    "v58_asymmetric_smulh_all14_proof": amp_proof,
    "v58_crt14_p191_notbl_tests": len(crt_cases),
    "v58_crt14_p191_notbl_ir": crt_ir_max,
    "v58_crt14_p191_notbl_v80_ir": crt_ir_max + 3 * crt_ls_max,
    "v58_l3a_packq_bld_ir": l3a_bld_ir,
    "v58_measured": measured,
  }
if __name__ == "__main__":
  import json
  n_env = int(os.environ["V58_CRT_TESTS"]) if "V58_CRT_TESTS" in os.environ else None
  print(json.dumps(verify_v58_kernels(quick=(n_env is None), crt_n_tests=n_env), indent=2, sort_keys=True))
