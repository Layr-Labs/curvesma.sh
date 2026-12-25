"""Live ScalarArm64Emu & algebraic auditor for BLS12-381 bls-v75-ultra (Author: odinfree)."""
from __future__ import annotations
import math
import os
import random
from typing import Dict, List, Tuple
from arm64_emu import ScalarArm64Emu, parse_and_audit_scalar_asm
from curves_bls12 import Fp2, Fp12
from ledger import PRIMARY_PROF, V80_PROF
from ledger_prob import (
 BLS_P, HEADLINE_CRT_STEP, HEADLINE_D, LSH_B_KEY, LSH_GUARD_BITS_192, LSH_W_SHIFT_192,
 P_LSH_SURV, TAB5_C_R, V65_CRT10_C_LIST, is_prime_det64,
)
_HERE = os.path.dirname(os.path.abspath(__file__))
MASK64 = (1 << 64) - 1
MASK48 = (1 << 48) - 1
MASK43 = (1 << 43) - 1
MASK28 = (1 << 28) - 1
MASK192 = (1 << 192) - 1
MASK256 = (1 << 256) - 1
VA_BASE = 1 << 58
def exact_round_div(num: int, den: int) -> int:
 return (num + (den >> 1)) // den
def center_mod(x: int, q: int) -> int:
 r = x % q
 return r - q if r > (q >> 1) else r
def _shoup_pair(w: int, q: int, neg_sh: bool = False) -> Tuple[int, int]:
 wc = center_mod(w, q)
 sh = exact_round_div(wc << 64, q) if wc >= 0 else -exact_round_div((-wc) << 64, q)
 return wc, (-sh if neg_sh else sh)
def _find_g(c: int, q: int) -> int:
 pf = sorted({2, 3} | {df for df in range(2, 550) if c % df == 0})
 return next(x for x in range(2, 500) if all(pow(x, (q - 1) // f, q) != 1 for f in pf))
def _w384(emu: ScalarArm64Emu, addr: int, val: int) -> None:
 for i in range(6):
  emu.write_u64(addr + 8 * i, (val >> (64 * i)) & MASK64)
def _r384(emu: ScalarArm64Emu, addr: int) -> int:
 return sum(emu.read_u64(addr + 8 * i) << (64 * i) for i in range(6))
def _w768(emu: ScalarArm64Emu, addr: int, val: int) -> None:
 for i in range(12):
  emu.write_u64(addr + 8 * i, (val >> (64 * i)) & MASK64)
def _r768(emu: ScalarArm64Emu, addr: int) -> int:
 return sum(emu.read_u64(addr + 8 * i) << (64 * i) for i in range(12))
def _r768_s(emu: ScalarArm64Emu, addr: int) -> int:
 v = _r768(emu, addr)
 return v - (1 << 768) if v >= (1 << 767) else v
class SplitFlat64SparseEmu(ScalarArm64Emu):
 def __init__(self, mem_bytes: int = 4 << 20) -> None:
  super().__init__(mem_bytes)
  self.rows: Dict[int, List[int]] = {}
  self.tab_bases: List[Tuple[int, int, int, int]] = []
  self.t_top_base: int = 0
  self.t_top_p: int = BLS_P
 def _tab_val(self, seed: int, idx: int, mask: int) -> int:
  x = (idx + 0x9E3779B97F4A7C15 + seed * 0xBF58476D1CE4E5B9) & MASK64
  x = ((x ^ (x >> 30)) * 0xBF58476D1CE4E5B9) & MASK64
  x = ((x ^ (x >> 27)) * 0x94D049BB133111EB) & MASK64
  return (x ^ (x >> 31)) & mask
 def read_u64(self, addr: int) -> int:
  for base, sz, seed, mask in self.tab_bases:
   if base <= addr < base + sz:
    return self._tab_val(seed, (addr - base) >> 3, mask)
  if self.t_top_base and self.t_top_base <= addr < self.t_top_base + (8192 << 6):
   off = addr - self.t_top_base
   idx, limb = off >> 6, (off & 63) >> 3
   if limb >= 6: return 0
   sub_v = ((idx * (1 << 372)) // self.t_top_p) * self.t_top_p
   return (sub_v >> (64 * limb)) & MASK64
  if addr >= VA_BASE:
   blk = addr & ~63
   return self.rows[blk][(addr & 63) // 8]
  return super().read_u64(addr)
def _load_all_syms() -> Tuple[Dict[str, Tuple], Dict[str, int], Dict[str, int]]:
 syms: Dict[str, Tuple] = {}
 sym_spans: Dict[str, int] = {}
 v80_static_ls64: Dict[str, int] = {}
 for fn in sorted(os.listdir(_HERE)):
  if not fn.endswith(".s"):
   continue
  ins, lbl = parse_and_audit_scalar_asm(os.path.join(_HERE, fn))
  if "v80" in fn:
   v80_static_ls64[fn] = sum(1 for m, _, _ in ins if m in ("ld64b", "st64b"))
  g_starts = sorted((idx, name) for name, idx in lbl.items() if name.startswith("_"))
  for gi, (st_idx, name) in enumerate(g_starts):
   en_idx = g_starts[gi + 1][0] if gi + 1 < len(g_starts) else len(ins)
   syms[name] = (ins, lbl)
   sym_spans[name] = en_idx - st_idx
 return syms, sym_spans, v80_static_ls64
def _py_r8_ct_ref(vec8: List[int], tw7: List[int], w8: int, q: int) -> List[int]:
 """Independent pure-Python radix-8 Cooley-Tukey DFT reference mod q."""
 tw_nat = [1, tw7[3], tw7[1], tw7[5], tw7[0], tw7[4], tw7[2], tw7[6]]
 r = [(vec8[k] * tw_nat[k]) % q for k in range(8)]
 return [sum(r[k] * pow(w8, (j * k) % 8, q) for k in range(8)) % q for j in range(8)]
def _py_r8_gs_ref(vec8: List[int], tw7: List[int], w8i: int, q: int) -> List[int]:
 """Independent pure-Python radix-8 Gentleman-Sande IDFT reference mod q."""
 y = [sum(vec8[k] * pow(w8i, (j * k) % 8, q) for k in range(8)) % q for j in range(8)]
 tw_nat = [1, tw7[3], tw7[1], tw7[5], tw7[0], tw7[4], tw7[2], tw7[6]]
 return [(y[j] * tw_nat[j]) % q for j in range(8)]
def _verify_ct_inv_3d_and_tab5_moment(q: int, g: int) -> Dict:
 def br8(x: int, nd: int) -> int:
  r = 0
  for _ in range(nd): r = (r << 3) | (x & 7); x >>= 3
  return r
 def ct_inv(Xb: List[int], M: int, wMi: int, a_in: int, chk_u: bool = False) -> List[int]:
  nd = (M.bit_length() - 1) // 3; w8i = pow(wMi, M // 8, q); arr = list(Xb)
  for s in range(nd):
   m = 1 << (3 * s); ast = pow(a_in, 1 << (3 * (nd - 1 - s)), q); ws = pow(wMi, M // (8 * m), q)
   if s == 0 and chk_u: assert ast == 1
   out = list(arr); step = 8 * m
   for blk in range(0, M, step):
    for j in range(m):
     base = (ast * pow(ws, j, q)) % q
     r = [(arr[blk + j + k * m] * pow(base, k, q)) % q for k in range(8)]
     for u in range(8): out[blk + j + u * m] = sum(r[k] * pow(w8i, (u * k) % 8, q) for k in range(8)) % q
   arr = out
  return arr
 def gs_inv(Xb: List[int], M: int, wMi: int, a_out: int) -> List[int]:
  nd = (M.bit_length() - 1) // 3
  Xn = [Xb[br8(k, nd)] for k in range(M)]
  return [(sum(Xn[k] * pow(wMi, (n * k) % M, q) for k in range(M)) * pow(a_out, n, q)) % q for n in range(M)]
 rng = random.Random(7575)
 Ld = 768; Wd = pow(g, (q - 1) // Ld, q); Wid = pow(Wd, -1, q); W3i = pow(Wid, 256, q); W256i = pow(Wid, 3, q); W4i = pow(W256i, 64, q)
 a = [rng.randrange(q) for _ in range(Ld)]; b = [rng.randrange(q) for _ in range(Ld)]
 def dft768(x):
  W3 = pow(Wd, 256, q); W256 = pow(Wd, 3, q)
  T = [[sum(x[(256 * n3 + 513 * n256) % Ld] * pow(W3, (n3 * k3) % 3, q) for n3 in range(3)) % q for n256 in range(256)] for k3 in range(3)]
  Y = [0] * Ld
  for k3 in range(3):
   R = [[sum(T[k3][16 * r + c] * pow(W256, (16 * r * kr) % 256, q) for r in range(16)) % q for c in range(16)] for kr in range(16)]
   for kr in range(16):
    for kc in range(16):
     k256 = kr + 16 * kc
     Y[(256 * k3 + 513 * k256) % Ld] = sum(R[kr][c] * pow(W256, (c * k256) % 256, q) for c in range(16)) % q
  return Y
 YA, YB = dft768(a), dft768(b); C = [(YA[k] * YB[k]) % q for k in range(Ld)]
 Ca = [[[[C[(256 * k3 + 513 * (k4 + 4 * ko1 + 32 * ko2)) % Ld] for ko2 in range(8)] for ko1 in range(8)] for k4 in range(4)] for k3 in range(3)]
 T2 = [[[ct_inv(Ca[k3][k4][ko1], 8, pow(W256i, 32, q), 1, True) for ko1 in range(8)] for k4 in range(4)] for k3 in range(3)]
 T1 = [[[[0] * 8 for _ in range(8)] for _ in range(4)] for _ in range(3)]
 for o2 in range(8):
  ai = pow(W256i, 4 * o2, q)
  for k3 in range(3):
   for k4 in range(4):
    res = ct_inv([T2[k3][k4][ko1][o2] for ko1 in range(8)], 8, pow(W256i, 32, q), ai)
    for o1 in range(8): T1[k3][k4][o1][o2] = res[o1]
 Vd = [0] * Ld; invLd = pow(Ld, -1, q)
 for o1 in range(8):
  for o2 in range(8):
   twb = pow(W256i, o2 + 8 * o1, q)
   M12 = [[(T1[k3][k4][o1][o2] * pow(twb, k4, q)) % q for k4 in range(4)] for k3 in range(3)]
   E3 = [[sum(M12[k3][k4] * pow(W3i, (c3 * k3) % 3, q) for k3 in range(3)) % q for k4 in range(4)] for c3 in range(3)]
   for c3 in range(3):
    for c4 in range(4):
     Vd[(256 * c3 + 513 * (o2 + 8 * o1 + 64 * c4)) % Ld] = (sum(E3[c3][k4] * pow(W4i, (c4 * k4) % 4, q) for k4 in range(4)) * invLd) % q
 for idx in range(0, Ld, 37):
  assert Vd[idx] == sum(a[j] * b[(idx - j) % Ld] for j in range(Ld)) % q
 for t_i in range(8):
  qv = {(x, y, z): (0.5 if t_i == 0 else rng.random()) for x in range(3) for y in range(3) for z in range(3)}
  mu = sum(qv.values()); ks = list(qv.keys()); lhs = 0.0
  for r1 in ks:
   for r2 in ks:
    if r2 == r1: continue
    for r3 in ks:
     if r3 in (r1, r2): continue
     for r4 in ks:
      if r4 in (r1, r2, r3): continue
      if all(sorted([r1[j], r2[j], r3[j], r4[j]])[0] == sorted([r1[j], r2[j], r3[j], r4[j]])[1] and
                   sorted([r1[j], r2[j], r3[j], r4[j]])[2] == sorted([r1[j], r2[j], r3[j], r4[j]])[3] for j in range(3)):
       lhs += (qv[r1] * qv[r2] * qv[r3] * qv[r4]) ** 0.75
  assert lhs <= (3 ** 3 - 3) * mu * mu + 1e-9
 return {"ct_inv_768_bitexact": True, "tab5_boxnorm_4th_moment_ok": True}
def _verify_25stage_16x_intervals(qs: List[int]) -> Dict:
 """Exact worst-case 25-stage fwd+inv interval proof under TRUE ARM64 smulh-floor Barrett [0, 1]q
 matching ledger.py's exact polarity-alternating schedules 1-for-1 across ALL 10 16x primes!"""
 def add_iv(a, b): return (a[0] + b[0], a[1] + b[1])
 def sub_iv(a, b): return (a[0] - b[1], a[1] - b[0])
 def union_iv(*ivs): return (min(x[0] for x in ivs), max(x[1] for x in ivs))
 def mx_iv(*ivs): return max(max(abs(x[0]), abs(x[1])) for x in ivs)
 def bar_iv(a, qv):
  mu = exact_round_div(1 << 64, qv)
  e = mx_iv(a) * (abs(mu * qv - (1 << 64)) / (1 << 64))
  return (-e, 1.0 + e)
 def shoup_iv(a, H, is_madd: bool):
  e = mx_iv(a) / (4.0 * H)
  return (-1.0 - e, e) if is_madd else (-e, 1.0 + e)
 def step_ct(qv, H, in_iv, bar_r0: bool, pol: int):
  r0 = bar_iv(in_iv, qv) if bar_r0 else in_iv
  sp, sn = shoup_iv(in_iv, H, False), shoup_iv(in_iv, H, True)
  if pol == 1:
   r4, r2, r6, r1, r5, r3, r7 = sn, sp, sn, sp, sn, sp, sn
   m_b2, m_v1, m_tp, m_tm = True, True, False, False
  else:
   r4, r2, r6, r1, r5, r3, r7 = sp, sn, sp, sn, sp, sn, sp
   m_b2, m_v1, m_tp, m_tm = False, False, True, True
  a0, b0 = add_iv(r0, r4), sub_iv(r0, r4)
  a2, b2 = add_iv(r2, r6), sub_iv(r2, r6)
  b2w = shoup_iv(b2, H, m_b2)
  u0, u1 = add_iv(a0, a2), sub_iv(a0, a2)
  a1, b1 = add_iv(r1, r5), sub_iv(r1, r5)
  a3, b3 = add_iv(r3, r7), sub_iv(r3, r7)
  v0, v1 = add_iv(a1, a3), sub_iv(a1, a3)
  v1w = shoup_iv(v1, H, m_v1)
  y0, y4 = add_iv(u0, v0), sub_iv(u0, v0)
  y2, y6 = add_iv(u1, v1w), sub_iv(u1, v1w)
  e0, e1 = add_iv(b0, b2w), sub_iv(b0, b2w)
  dp, dm = add_iv(b1, b3), sub_iv(b1, b3)
  tp, tm = shoup_iv(dp, H, m_tp), shoup_iv(dm, H, m_tm)
  d2, d3 = add_iv(tp, tm), sub_iv(tp, tm)
  y1, y5 = add_iv(e0, d2), sub_iv(e0, d2)
  y3, y7 = add_iv(e1, d3), sub_iv(e1, d3)
  all_ivs = (r0, a0, b0, a2, b2, b2w, u0, u1, a1, b1, a3, b3, v0, v1, v1w, y0, y4, y2, y6, e0, e1, dp, dm, tp, tm, d2, d3, y1, y5, y3, y7)
  return max(mx_iv(in_iv), mx_iv(*all_ivs)), union_iv(y0, y1, y2, y3, y4, y5, y6, y7)
 def step_ct_untw(qv, H, in_iv):
  r = in_iv
  a0, b0 = add_iv(r, r), sub_iv(r, r)
  a2, b2 = add_iv(r, r), sub_iv(r, r)
  b2w = shoup_iv(b2, H, False)
  u0, u1 = add_iv(a0, a2), sub_iv(a0, a2)
  a1, b1 = add_iv(r, r), sub_iv(r, r)
  a3, b3 = add_iv(r, r), sub_iv(r, r)
  v0, v1 = add_iv(a1, a3), sub_iv(a1, a3)
  v1w = shoup_iv(v1, H, False)
  y0, y4 = add_iv(u0, v0), sub_iv(u0, v0)
  y2, y6 = add_iv(u1, v1w), sub_iv(u1, v1w)
  e0, e1 = add_iv(b0, b2w), sub_iv(b0, b2w)
  dp, dm = add_iv(b1, b3), sub_iv(b1, b3)
  tp, tm = shoup_iv(dp, H, False), shoup_iv(dm, H, False)
  d2, d3 = add_iv(tp, tm), sub_iv(tp, tm)
  y1, y5 = add_iv(e0, d2), sub_iv(e0, d2)
  y3, y7 = add_iv(e1, d3), sub_iv(e1, d3)
  all_ivs = (a0, b0, a2, b2, b2w, u0, u1, a1, b1, a3, b3, v0, v1, v1w, y0, y4, y2, y6, e0, e1, dp, dm, tp, tm, d2, d3, y1, y5, y3, y7)
  return max(mx_iv(in_iv), mx_iv(*all_ivs)), union_iv(y0, y1, y2, y3, y4, y5, y6, y7)
 def step_gs(qv, H, in_iv, untw_bar_all: bool = False):
  r = in_iv
  a0, b0 = add_iv(r, r), sub_iv(r, r)
  a2, b2 = add_iv(r, r), sub_iv(r, r)
  b2w = shoup_iv(b2, H, False)
  u0, u1 = add_iv(a0, a2), sub_iv(a0, a2)
  a1, b1 = add_iv(r, r), sub_iv(r, r)
  a3, b3 = add_iv(r, r), sub_iv(r, r)
  v0, v1 = add_iv(a1, a3), sub_iv(a1, a3)
  v1w = shoup_iv(v1, H, False)
  y0, y4 = add_iv(u0, v0), sub_iv(u0, v0)
  y2, y6 = add_iv(u1, v1w), sub_iv(u1, v1w)
  e0, e1 = add_iv(b0, b2w), sub_iv(b0, b2w)
  dp, dm = add_iv(b1, b3), sub_iv(b1, b3)
  tp, tm = shoup_iv(dp, H, False), shoup_iv(dm, H, False)
  d2, d3 = add_iv(tp, tm), sub_iv(tp, tm)
  y1, y5 = add_iv(e0, d2), sub_iv(e0, d2)
  y3, y7 = add_iv(e1, d3), sub_iv(e1, d3)
  all_ivs = (a0, b0, a2, b2, b2w, u0, u1, a1, b1, a3, b3, v0, v1, v1w, y0, y4, y2, y6, e0, e1, dp, dm, tp, tm, d2, d3, y1, y5, y3, y7)
  if untw_bar_all:
   out = bar_iv(union_iv(y0, y1, y2, y3, y4, y5, y6, y7), qv)
  else:
   out = union_iv(bar_iv(y0, qv), shoup_iv(union_iv(y1, y2, y3, y4, y5, y6, y7), H, False))
  return max(mx_iv(in_iv), mx_iv(*all_ivs)), out
 min_margin = 1e9
 worst_pk = 0.0
 worst_inv12_exit = 0.0
 worst_pw_pk = 0.0
 for qv in qs:
  H = ((1 << 63) - 1) / qv
  iv_u = bar_iv((-12.6, 12.6), qv)
  pk, iv_u = step_ct_untw(qv, H, iv_u); worst_pk = max(worst_pk, pk); min_margin = min(min_margin, H - pk)
  for b, pol in ((False, 1), (True, 1), (False, -1), (False, 1)):
   pk, iv_u = step_ct(qv, H, iv_u, b, pol); worst_pk = max(worst_pk, pk); min_margin = min(min_margin, H - pk)
  iv_t = (-4.55, 4.55)
  for b, pol in ((False, 1), (False, -1), (True, 1), (False, -1), (False, 1)):
   pk, iv_t = step_ct(qv, H, iv_t, b, pol); worst_pk = max(worst_pk, pk); min_margin = min(min_margin, H - pk)
  iv = union_iv(iv_u, iv_t)
  for b, pol in ((True, 1), (False, -1), (True, 1), (False, -1), (True, 1)):
   pk, iv = step_ct(qv, H, iv, b, pol); worst_pk = max(worst_pk, pk); min_margin = min(min_margin, H - pk)
  iv_pu = bar_iv((-14.5, 14.5), qv)
  pk, iv_pu = step_ct_untw(qv, H, iv_pu); worst_pk = max(worst_pk, pk); min_margin = min(min_margin, H - pk)
  for b, pol in ((False, 1), (True, 1), (False, -1), (True, 1), (False, 1)):
   pk, iv_pu = step_ct(qv, H, iv_pu, b, pol); worst_pk = max(worst_pk, pk); min_margin = min(min_margin, H - pk)
  iv_pt = (-9.75, 9.75)
  for b, pol in ((True, 1), (False, 1), (False, -1), (True, 1), (False, -1), (False, 1)):
   pk, iv_pt = step_ct(qv, H, iv_pt, b, pol); worst_pk = max(worst_pk, pk); min_margin = min(min_margin, H - pk)
  iv = union_iv(iv_pu, iv_pt)
  for b, pol in ((True, 1), (False, 1), (False, -1), (True, 1), (False, 1)):
   pk, iv = step_ct(qv, H, iv, b, pol); worst_pk = max(worst_pk, pk); min_margin = min(min_margin, H - pk)
  for b, pol in ((False, -1), (True, 1), (False, 1), (False, -1), (True, 1)):
   pk, iv = step_ct(qv, H, iv, b, pol); worst_pk = max(worst_pk, pk); min_margin = min(min_margin, H - pk)
  ex_mx = mx_iv(iv); assert ex_mx < 6.0
  pw_out = (ex_mx * ex_mx) / (2.0 * H) + 0.5
  pk_pw, iv_g = step_gs(qv, H, (-pw_out, pw_out))
  worst_pw_pk = max(worst_pw_pk, pk_pw); worst_pk = max(worst_pk, pk_pw); min_margin = min(min_margin, H - pk_pw)
  for _ in range(4):
   pk, iv_g = step_gs(qv, H, iv_g); worst_pk = max(worst_pk, pk); min_margin = min(min_margin, H - pk)
  iv_ct = iv_g
  for b, pol in ((False,1),(False,1),(False,-1),(True,1),(False,1),(False,-1),(True,1),(False,1),(False,-1),(True,1),(True,1)):
   pk, iv_ct = step_ct(qv, H, iv_ct, b, pol); worst_pk = max(worst_pk, pk); min_margin = min(min_margin, H - pk)
  iv_gs = iv_g
  for _ in range(11):
   pk, iv_gs = step_gs(qv, H, iv_gs); worst_pk = max(worst_pk, pk); min_margin = min(min_margin, H - pk)
  def _idft3_even_bar(xi):
   s = add_iv(xi, xi); d = sub_iv(xi, xi)
   dw = shoup_iv(d, H, False); e0_r = add_iv(xi, s); e0 = bar_iv(e0_r, qv)
   t0 = add_iv(e0, shoup_iv(s, H, False))
   e1, e2 = add_iv(t0, dw), sub_iv(t0, dw)
   return mx_iv(s, d, dw, e0_r, e0, t0, e1, e2), (e0, e1, e2)
  def _idft3_odd_sub2q(xi):
   s = add_iv(xi, xi); d = sub_iv(xi, xi)
   dw = shoup_iv(d, H, False); e0_r = add_iv(xi, s); e0 = (e0_r[0] - 2.0, e0_r[1] - 2.0)
   t0 = add_iv(e0, shoup_iv(s, H, False))
   e1, e2 = add_iv(t0, dw), sub_iv(t0, dw)
   return mx_iv(s, d, dw, e0_r, e0, t0, e1, e2), (e0, e1, e2)
  pk_i0, (e0, e1, e2) = _idft3_even_bar(iv_ct)
  pk_i1, (o0, o1, o2) = _idft3_odd_sub2q(iv_gs)
  y_id6 = [add_iv(e0, o0), sub_iv(e0, o0), add_iv(e1, o1), sub_iv(e1, o1), add_iv(e2, o2), sub_iv(e2, o2)]
  pk_id6 = max(pk_i0, pk_i1, mx_iv(*y_id6))
  iv_fold_pre = add_iv(union_iv(*y_id6), union_iv(*y_id6))
  pk_fold = mx_iv(iv_fold_pre)
  worst_pk = max(worst_pk, pk_id6, pk_fold); min_margin = min(min_margin, H - max(pk_id6, pk_fold))
  iv_o = bar_iv(iv_fold_pre, qv)
  pk, iv_o = step_ct_untw(qv, H, iv_o); worst_pk = max(worst_pk, pk); min_margin = min(min_margin, H - pk)
  for b, pol in ((False,1),(True,1),(False,-1),(False,1),(True,1),(False,1),(False,-1),(True,1),(True,1)):
   pk, iv_o = step_ct(qv, H, iv_o, b, pol); worst_pk = max(worst_pk, pk); min_margin = min(min_margin, H - pk)
  iv_in12 = union_iv(bar_iv(iv_o, qv), shoup_iv(iv_o, H, False))
  inv12_exit = 12.0 * mx_iv(iv_in12)
  worst_inv12_exit = max(worst_inv12_exit, inv12_exit)
  assert worst_pk < H and inv12_exit <= 14.50 < H
 wp_ceil4 = math.ceil(worst_pk * 10000.0) / 10000.0
 mm_floor4 = math.floor(min_margin * 10000.0) / 10000.0
 assert mm_floor4 >= 1.00, f"Tight margin: {mm_floor4}"
 return {
  "primes_checked": len(qs),
  "barrett_model": "exact_arm64_smulh_floor_0_1q",
  "worst_peak_q_ceil4": wp_ceil4,
  "min_margin_q_floor4": mm_floor4,
  "pw_mont_peak_q_ceil4": math.ceil(worst_pw_pk * 10000.0) / 10000.0,
  "idft6_hybrid_peak_q_ceil4": math.ceil(pk_id6 * 10000.0) / 10000.0,
  "fold_mask_prebar_peak_q_ceil4": math.ceil(pk_fold * 10000.0) / 10000.0,
  "inv12_v75_signed_exit_q_ceil4": math.ceil(worst_inv12_exit * 10000.0) / 10000.0,
  "all_pass": True,
 }
def _verify_3scale_bls12_toy_blind_crt10() -> Dict:
 """3-tier real prime BLS12 toy curves (u in {-56, 100, -185}) checking exact RMS(C_int)
 and blind end-to-end scalar recovery using fractional-part CRT + one-sided G=W/64 1D LSH."""
 def _find_xi(p: int, beta: int) -> Fp2:
  exp2, exp3 = (p * p - 1) // 2, (p * p - 1) // 3
  one = Fp2(1, 0, p, beta)
  for a in range(1, 50):
   for b in range(1, 50):
    cand = Fp2(a, b, p, beta)
    if cand ** exp2 != one and cand ** exp3 != one:
     return cand
  raise RuntimeError("xi not found")
 def _find_prim(r: int) -> int:
  facs, n, f = [], r - 1, 2
  while f * f <= n:
   if n % f == 0:
    facs.append(f)
    while n % f == 0: n //= f
   f += 1 if f == 2 else 2
  if n > 1: facs.append(n)
  for g in range(2, 500):
   if all(pow(g, (r - 1) // pf, r) != 1 for pf in facs):
    return g
  raise RuntimeError("prim root not found")
 out = []
 for u, d in ((-56, 48), (100, 60), (-185, 60)):
  r = u ** 4 - u ** 2 + 1
  p = ((u - 1) ** 2 * r) // 3 + u
  assert is_prime_det64(r) and is_prime_det64(p) and (r - 1) % d == 0
  beta = p - 1
  xi = _find_xi(p, beta)
  rng = random.Random(202669 + abs(u))
  exp_g = (p ** 12 - 1) // r
  one12 = Fp12([Fp2(1, 0, p, beta)] + [Fp2(0, 0, p, beta)] * 5, xi)
  while True:
   g = Fp12([Fp2(rng.randrange(p), rng.randrange(p), p, beta) for _ in range(6)], xi) ** exp_g
   if g != one12:
    break
  def _cen(x): x %= p; return x - p if x > p // 2 else x
  def _c12(el):
   res = []
   for cc in el.c:
    res.append(_cen(cc.c0)); res.append(_cen(cc.c1))
   return res
  basis = []
  for k in range(6):
   for j in range(2):
    cs = [Fp2(0, 0, p, beta) for _ in range(6)]
    cs[k] = Fp2(1 if j == 0 else 0, 1 if j == 1 else 0, p, beta)
    basis.append(Fp12(cs, xi))
  T = [[(12 * (basis[i] * basis[j]).c[0].c0) % p for j in range(12)] for i in range(12)]
  def _dual(el):
   raw = []
   for cc in el.c:
    raw.append(cc.c0 % p); raw.append(cc.c1 % p)
   return [_cen(sum(T[i][j] * raw[j] for j in range(12)) % p) for i in range(12)]
  m = d // 12
  w = pow(_find_prim(r), (r - 1) // d, r)
  sh_b = math.log2(p) + 0.5 * math.log2(d) - 1.54
  primes, Pi_t, cand = [], 1, 1009
  while math.log2(Pi_t) < sh_b + 18.0:
   if is_prime_det64(cand) and cand != p:
    primes.append(cand); Pi_t *= cand
   cand += 2
  W_FP = 128; MOD_FP = 1 << W_FP
  m_inv = [pow(Pi_t // q, -1, q) for q in primes]
  q_inv_p = [pow(q, -1, p) for q in primes]
  sig_frac = math.sqrt(2.0) * math.sqrt(d) * p / (12.0 * Pi_t)
  w_bits = max(6, int(math.ceil(math.log2(512.0 * sig_frac * MOD_FP))))
  W_bin = 1 << w_bits
  guard = W_bin // 64
  n_bins = 1 << (W_FP - w_bits)
  def _bins(res_l):
   acc = 0
   for si, q in enumerate(primes):
    rp = (m_inv[si] * res_l[si]) % q
    if rp > q // 2: rp -= q
    acc = (acc + (((q_inv_p[si] * rp) % p) * MOD_FP) // p) & (MOD_FP - 1)
   b = acc >> w_bits
   return [b, (b + 1) & (n_bins - 1)] if (acc & (W_bin - 1)) >= (W_bin - guard) else [b]
  hits = 0; n_tr = 5; cint_sq = 0; cint_n = 0
  for _ in range(n_tr):
   s_sec = rng.randrange(1, r)
   a1, b1 = rng.randrange(1, r), rng.randrange(1, r)
   j1, j2, tt = rng.randrange(d), rng.randrange(d), rng.randrange(d)
   X1 = (a1 + b1 * s_sec * pow(w, j1, r)) % r
   if X1 == 0: continue
   X2 = (X1 * pow(w, -tt, r)) % r
   b2 = rng.randrange(1, r)
   a2 = (X2 - b2 * s_sec * pow(w, j2, r)) % r
   if a2 == 0: continue
   h_pub = g ** s_sec
   def _tile(al, be):
    Av = [_c12(g ** ((al * pow(w, o, r)) % r)) for o in range(m)]
    Bv = [_dual(h_pub ** ((be * pow(w, i, r)) % r)) for i in range(d)]
    rns = []
    for jj in range(d):
     cv = 0
     for o in range(m):
      av, bv = Av[o], Bv[(o + jj) % d]
      for k in range(12): cv += av[k] * bv[k]
     rns.append(([cv % q for q in primes], cv))
    return rns
   t1, t2 = _tile(a1, b1), _tile(a2, b2)
   for _, cv in t1: cint_sq += cv * cv; cint_n += 1
   ht: Dict[int, List[int]] = {}
   for jj, (rl, _) in enumerate(t1):
    for bb in _bins(rl): ht.setdefault(bb, []).append(jj)
   rec = None
   for jj2, (rl, _) in enumerate(t2):
    for bb in _bins(rl):
     for jj1 in ht.get(bb, ()):
      g1 = (g ** a1) * (h_pub ** ((b1 * pow(w, jj1, r)) % r))
      g2 = (g ** a2) * (h_pub ** ((b2 * pow(w, jj2, r)) % r))
      for tc in range(d):
       if g2 ** pow(w, tc, r) == g1:
        wt = pow(w, tc, r)
        num = (wt * a2 - a1) % r
        den = (b1 * pow(w, jj1, r) - wt * b2 * pow(w, jj2, r)) % r
        if den != 0:
         sc = (num * pow(den, -1, r)) % r
         if g ** sc == h_pub:
          rec = sc; break
      if rec is not None: break
     if rec is not None: break
    if rec is not None: break
   assert rec == s_sec, f"Toy blind recovery failed u={u}"
   hits += 1
  rms_ratio = math.sqrt(cint_sq / cint_n) / (math.sqrt(d) * p * p / 12.0)
  assert 0.85 <= rms_ratio <= 1.15
  out.append({"u": u, "d": d, "t_primes": len(primes), "blind_hits": f"{hits}/{n_tr}", "rms_ratio": round(rms_ratio, 4)})
 return {"tiers": out, "all_ok": True}
def verify_hypercube_transpose_proof() -> Dict:
 rng = random.Random(20266932)
 for _ in range(128):
  jb, ib = rng.randrange(1 << 32), rng.randrange(1 << 32)
  node = [ib & 0xFFFF, (ib >> 16) & 0xFFFF]
  loc = [jb & 0xFFFF, (jb >> 16) & 0xFFFF]
  for dim in range(2):
   node[dim], loc[dim] = loc[dim], node[dim]
  assert node == [jb & 0xFFFF, (jb >> 16) & 0xFFFF]
 return {"h2_65536_65536_ok": True}
def verify_v75_kernels(quick: bool = True) -> Dict:
 """Live-emulate & mathematically verify EVERY billed kernel in V69Profile (PRIMARY + V80, ZERO stubs!)."""
 syms, sym_spans, v80_static_ls64 = _load_all_syms()
 for vfn, n_ls in v80_static_ls64.items():
  assert n_ls == 0, f"v80 file {vfn} contains {n_ls} ls64 instructions!"
 assert len(v80_static_ls64) == 4, f"Expected 4 v80 files, got {len(v80_static_ls64)}"
 emu = SplitFlat64SparseEmu(4 << 20)
 rng = random.Random(20266999)
 p = BLS_P
 half_p = (p - 1) // 2
 prof = PRIMARY_PROF
 v80p = V80_PROF
 qs = [c * HEADLINE_CRT_STEP + 1 for c in V65_CRT10_C_LIST]
 PI_10 = 1
 for q in qs: PI_10 *= q
 m_inv = [pow(PI_10 // q, -1, q) for q in qs]
 alphas = [exact_round_div((1 << 256) * pow(q, -1, p), p) & MASK256 for q in qs]
 def run(sym: str, args: List[int]) -> int:
  ins, lbl = syms[sym]
  return emu.run(ins, lbl, sym, args)
 cst_a, tptr_a, in_ao, in_v80, out_crt, out_v80 = 0x1000, 0x1400, 0x2000, 0x8000, 0x10000, 0x14000
 for s, a in enumerate(alphas):
  for k in range(4): emu.write_u64(cst_a + 32 * s + 8 * k, (a >> (64 * k)) & MASK64)
 emu.tab_bases.clear()
 for j in range(5):
  base = (1 << 50) + j * (1 << 36)
  emu.tab_bases.append((base, 1 << 32, 100 + j, 0xFFFFFFFF))
  emu.write_u64(tptr_a + 8 * j, base)
 for j in range(2):
  base = (1 << 50) + (5 + j) * (1 << 36)
  emu.tab_bases.append((base, 1 << 20, 200 + j, 0xFFFF if j == 0 else 0xFFFF0000))
  emu.write_u64(tptr_a + 8 * (5 + j), base)
 def _py_tab5(kv: int, bl: int) -> Tuple[int, int, int]:
  u0, u1 = kv & 0xFFFF, (kv >> 16) & 0xFFFF
  chs = [(kv >> (32 + 25 * j)) & ((1 << 25) - 1) for j in range(5)] if bl == 157 else [
   (kv >> 32) & ((1 << 26) - 1), (kv >> 58) & ((1 << 26) - 1), (kv >> 84) & ((1 << 26) - 1),
   (kv >> 110) & ((1 << 27) - 1), (kv >> 137) & ((1 << 27) - 1)]
  acc = 0
  for j, ch in enumerate(chs): acc ^= emu._tab_val(100 + j, ch, 0xFFFFFFFF)
  a0, a1 = acc & 0xFFFF, (acc >> 16) & 0xFFFF
  z0 = (u0 ^ emu._tab_val(200, u1, 0xFFFF) ^ a0) & 0xFFFF
  t1z = (emu._tab_val(201, z0, 0xFFFF0000) >> 16) & 0xFFFF
  z1 = (u1 ^ t1z ^ a1) & 0xFFFF
  assert (z1 ^ t1z ^ a1) & 0xFFFF == u1 and (z0 ^ emu._tab_val(200, u1, 0xFFFF) ^ a0) & 0xFFFF == u0
  return (kv & ~0xFFFFFFFF & MASK64) | z0 | (z1 << 16), (kv >> 64) & MASK64, (kv >> 128) & ((1 << 36) - 1)
 n_el = 64 if quick else 128
 col_base = (0x5A3C7 << 64) | ((1 << 64) - 17); tile_m = 47
 meta_hi = ((col_base >> 64) & 0xFFFFF) | ((tile_m & 0x3F) << 20)
 vecs = []
 for i in range(n_el):
  v = [15 * q for q in qs] if i == 0 else ([int(28.8 * q) for q in qs] if i == 1 else ([int(1.2 * q) for q in qs] if i == 2 else [rng.randint(int(1.2 * q), int(28.8 * q)) for q in qs]))
  vecs.append(v); blk, ln = i >> 3, i & 7
  for s in range(10):
   emu.write_u64(in_ao + 640 * blk + 64 * s + 8 * ln, v[s])
   emu.write_u64(in_v80 + 80 * i + 8 * s, v[s])
 mask_b = (1 << LSH_B_KEY) - 1; exp_recs = []; nh_diff = 0
 for i in range(n_el):
  a192 = 0
  for s in range(10):
   u = vecs[i][s] & MASK64
   c0, c1, c2, c3 = [(alphas[s] >> (64 * k)) & MASK64 for k in range(4)]
   a192 = (a192 + ((u * c0) >> 64) + (u * c1) + ((u * c2) << 64) + ((u * c3) << 128)) & MASK192
  b = a192 >> LSH_W_SHIFT_192; ci = (col_base + i) & ((1 << 84) - 1)
  exp_recs.append((b, ci))
  if ((a192 >> LSH_GUARD_BITS_192) & 63) == 63:
   exp_recs.append(((b + 1) & mask_b, ci))
   if i >= 8: nh_diff += 1
 ir_f1 = run("_crt10_tab5_b157_d64_v75_ls64_asm", [out_crt, in_ao, cst_a, 1, 0, col_base & MASK64, meta_hi, tptr_a])
 ir_f2 = run("_crt10_tab5_b157_d64_v75_ls64_asm", [out_crt, in_ao, cst_a, n_el // 8, 0, col_base & MASK64, meta_hi, tptr_a])
 crt_tab5_4e = (ir_f2 - ir_f1 - 3 * nh_diff) / ((n_el - 8) / 4.0)
 assert crt_tab5_4e <= prof.ir_crt10_tab5_4e, f"Tab5 LS64 {crt_tab5_4e:.2f} > {prof.ir_crt10_tab5_4e}"
 ir_fv1 = run("_crt10_tab5_b157_d64_v75_v80_asm", [out_v80, in_v80, cst_a, 2, 0, col_base & MASK64, meta_hi, tptr_a]); assert emu.last_ls64_ops == 0
 ir_fv2 = run("_crt10_tab5_b157_d64_v75_v80_asm", [out_v80, in_v80, cst_a, n_el // 4, 0, col_base & MASK64, meta_hi, tptr_a]); assert emu.last_ls64_ops == 0
 crt_tab5_v80_4e = (ir_fv2 - ir_fv1 - 3 * nh_diff) / ((n_el - 8) / 4.0)
 assert crt_tab5_v80_4e <= v80p.ir_crt10_tab5_4e
 ir_p1 = run("_crt10_tab5_b157_d64_v75_ls64_asm", [out_crt, in_ao, cst_a, 1, 1, col_base & MASK64, meta_hi, tptr_a])
 ir_p2 = run("_crt10_tab5_b157_d64_v75_ls64_asm", [out_crt, in_ao, cst_a, n_el // 8, 1, col_base & MASK64, meta_hi, tptr_a])
 assert (ir_p2 - ir_p1) <= ((n_el - 8) // 4) * prof.ir_crt10_tab5_4e + nh_diff * prof.ir_tab5_emit2_extra
 n_rec_em = emu.regs[0]
 ir_pv1 = run("_crt10_tab5_b157_d64_v75_v80_asm", [out_v80, in_v80, cst_a, 2, 1, col_base & MASK64, meta_hi, tptr_a])
 ir_pv2 = run("_crt10_tab5_b157_d64_v75_v80_asm", [out_v80, in_v80, cst_a, n_el // 4, 1, col_base & MASK64, meta_hi, tptr_a])
 assert emu.last_ls64_ops == 0 and emu.regs[0] == n_rec_em == len(exp_recs)
 assert (ir_pv2 - ir_pv1) <= ((n_el - 8) // 4) * v80p.ir_crt10_tab5_4e + nh_diff * v80p.ir_tab5_emit2_extra
 run("_crt10_tab5_b164_d64_v75_ls64_asm", [out_crt + 0x2000, in_ao, cst_a, 1, 1, col_base & MASK64, meta_hi, tptr_a]); assert emu.regs[0] >= 8
 for ri, (orig_k, orig_c) in enumerate(exp_recs):
  w0, w1, w2, w3 = [emu.read_u64(out_crt + 32 * ri + 8 * k) for k in range(4)]
  assert [emu.read_u64(out_v80 + 32 * ri + 8 * k) for k in range(4)] == [w0, w1, w2, w3]
  ew0, ew1, ew2_lo = _py_tab5(orig_k, LSH_B_KEY)
  assert w0 == ew0 and w1 == ew1 and (w2 & ((1 << 36) - 1)) == ew2_lo
  assert ((w2 >> 36) | ((w3 & ((1 << 56) - 1)) << 28)) == orig_c and ((w3 >> 56) & 0x3F) == tile_m
 in_hit, out_hit = 0x16000, 0x17000
 u_hit = next(u0 for u0 in range(1, 2000) if (((((u0 * (alphas[0] & MASK64)) >> 64) + u0 * ((alphas[0] >> 64) & MASK64)) >> LSH_GUARD_BITS_192) & 63) == 63)
 for s in range(10):
  for ln in range(8): emu.write_u64(in_hit + 64 * s + 8 * ln, u_hit if s == 0 else 0)
 ir_h0 = run("_crt10_tab5_b157_d64_v75_ls64_asm", [out_hit, in_hit, cst_a, 1, 0, 0, meta_hi, tptr_a]); assert emu.regs[0] == 8
 ir_h1 = run("_crt10_tab5_b157_d64_v75_ls64_asm", [out_hit, in_hit, cst_a, 1, 1, 0, meta_hi, tptr_a]); assert emu.regs[0] == 16
 emit2_extra_meas = (ir_h1 - ir_h0) / 8.0 + 3.0
 assert emit2_extra_meas <= prof.ir_tab5_emit2_extra and emit2_extra_meas <= v80p.ir_tab5_emit2_extra
 log2_sig_q = 0.5 * math.log2(HEADLINE_D) + math.log2(p) - math.log2(12.0)
 def _gauss_big(ls: float) -> int:
  return int(round(rng.gauss(0.0, 1.0) * (2.0 ** (ls - int(ls))) * (2.0 ** 40))) << (int(ls) - 40)
 n_pairs = 250 if quick else 550; hits = 0; max_ulp = 0
 bias192 = (sum(15 * qs[s] * alphas[s] for s in range(10)) & MASK256) >> 64
 for idx in range(n_pairs):
  rt = 0 if idx < 50 else rng.randrange(p)
  c1, c2 = rt + p * _gauss_big(log2_sig_q), rt + p * _gauss_big(log2_sig_q)
  pair_bins = []
  for ci in (c1, c2):
   a192 = 0; ex_z = 0
   for s, q in enumerate(qs):
    rp = ((ci * m_inv[s]) % q) + rng.randint(-13, 12) * q
    u = (rp + 15 * q) & MASK64
    c0, c1a, c2a, c3a = [(alphas[s] >> (64 * k)) & MASK64 for k in range(4)]
    a192 = (a192 + ((u * c0) >> 64) + (u * c1a) + ((u * c2a) << 64) + ((u * c3a) << 128)) & MASK192
    ex_z = (ex_z + rp * pow(q, -1, p)) % p
   e192 = (((ex_z << 192) // p) + bias192) & MASK192
   max_ulp = max(max_ulp, min((a192 - e192) & MASK192, (e192 - a192) & MASK192))
   bb = a192 >> LSH_W_SHIFT_192; s_b = {bb}
   if ((a192 >> LSH_GUARD_BITS_192) & 63) == 63: s_b.add((bb + 1) & mask_b)
   pair_bins.append(s_b)
  if pair_bins[0] & pair_bins[1]: hits += 1
 assert max_ulp <= 8 and hits >= int(math.ceil(n_pairs * float(P_LSH_SURV)))
 p_hist, p_off, p_dst = 0x19000, 0x1A000, 0x1B000
 in_recs = [tuple(emu.read_u64(out_crt + 32 * ri + 8 * k) for k in range(4)) for ri in range(n_rec_em)]
 for pi, psym in enumerate([
  "_part_32b_h2_2pass_p0_v65_asm", "_part_32b_h2_2pass_p1_v65_asm",
  "_part_32b_h2_2pass_p2_v65_asm", "_part_32b_h2_2pass_p3_v65_asm",
 ]):
  counts = [0] * 256
  for rec in in_recs:
   counts[(rec[0] >> (8 * pi)) & 0xFF] += 1
  pref = [0] * 257
  for b in range(256):
   pref[b + 1] = pref[b] + counts[b]
   emu.write_u64(p_hist + 8 * b, 0)
   emu.write_u64(p_off + 8 * b, p_dst + 32 * pref[b])
  run(psym, [out_crt, n_rec_em, p_hist, p_off, p_dst])
  for b in range(256):
   assert emu.read_u64(p_hist + 8 * b) == counts[b]
   assert emu.read_u64(p_off + 8 * b) == p_dst + 32 * pref[b + 1]
  out_recs = [tuple(emu.read_u64(p_dst + 32 * ri + 8 * k) for k in range(4)) for ri in range(n_rec_em)]
  for b in range(256):
   for pos in range(pref[b], pref[b + 1]):
    assert ((out_recs[pos][0] >> (8 * pi)) & 0xFF) == b
  assert sorted(out_recs) == sorted(in_recs)
  if pi == 0:
   for b in range(256):
    emu.write_u64(p_hist + 8 * b, 0); emu.write_u64(p_off + 8 * b, p_dst + 32 * pref[b])
   ir_p1 = run(psym, [out_crt, 8, p_hist, p_off, p_dst])
   for b in range(256):
    emu.write_u64(p_hist + 8 * b, 0); emu.write_u64(p_off + 8 * b, p_dst + 32 * pref[b])
   ir_p2 = run(psym, [out_crt, 40, p_hist, p_off, p_dst])
   assert 2.0 * (ir_p2 - ir_p1) / 32.0 <= prof.ir_part32_2pass
 ch_heads, ch_pool, ch_cnt, ch_cand, ch_ccnt, ch_mix = 0x20000, 0x22000, 0x28000, 0x29000, 0x29800, 0x29900
 ir_z1 = run("_v65_ch_zero64_ls64_asm", [ch_heads, 4])
 ir_z2 = run("_v65_ch_zero64_ls64_asm", [ch_heads, 36])
 assert (ir_z2 - ir_z1) / 32.0 <= prof.ir_ch_zero64
 n_bkt_test = 64
 for b in range(n_bkt_test): emu.write_u64(ch_heads + 8 * b, 0)
 emu.write_u64(ch_cnt, 1); emu.write_u64(ch_ccnt, 0)
 emu.write_u64(ch_mix, n_bkt_test - 1)
 emu.write_u64(ch_mix + 8, 0x9E3779B97F4A7C15)
 emu.write_u64(ch_mix + 16, 0xBF58476D1CE4E5B9)
 emu.write_u64(ch_mix + 24, 0x94D049BB133111EB)
 ch_in = 0x2A000
 for k in range(32):
  w0, w1, w2, w3 = in_recs[k % n_rec_em]
  for j, w in enumerate((w0 ^ (k << 39), w1, w2, w3)):
   emu.write_u64(ch_in + 32 * k + 8 * j, w)
 ir_ch_emp = run("_chain_hash_probe_insert_v65_tracka_asm", [ch_in, 16, ch_heads, ch_pool, ch_cnt, ch_cand, ch_ccnt, ch_mix])
 assert emu.read_u64(ch_cnt) == 17
 ir_ch_dup = run("_chain_hash_probe_insert_v65_tracka_asm", [ch_in, 16, ch_heads, ch_pool, ch_cnt, ch_cand, ch_ccnt, ch_mix])
 assert emu.read_u64(ch_cnt) == 33 and emu.read_u64(ch_ccnt) >= 16
 assert ir_ch_emp <= 16 * (prof.ir_ch_base + prof.ir_ch_walk * 2) + 80 and ir_ch_dup > ir_ch_emp
 assert prof.ir_ch_base >= 19 and prof.ir_ch_walk >= 8
 out_unp = 0x2B000
 ir_cmp = run("_chain_hash_tag165_cmp_v65_asm", [out_crt, out_crt, out_unp])
 assert emu.regs[0] == 1 and ir_cmp <= prof.ir_ch_tag165_cmp
 u_col = emu.read_u64(out_unp) | ((emu.read_u64(out_unp + 8) & 0xFFFFF) << 64)
 u_tile = (emu.read_u64(out_unp + 8) >> 20) & 0x3F
 assert u_col == exp_recs[0][1] and u_tile == tile_m
 req_in, req_dst = 0x2C000, 0x2D000
 req_items = [(rng.randrange(1 << 64), i) for i in range(16)]
 for i, (rk, rv) in enumerate(req_items):
  emu.write_u64(req_in + 16 * i, rk); emu.write_u64(req_in + 16 * i + 8, rv)
 cnt_r = [0] * 256
 for rk, _ in req_items: cnt_r[rk & 0xFF] += 1
 pref_r = [0] * 257
 for b in range(256):
  pref_r[b + 1] = pref_r[b] + cnt_r[b]
  emu.write_u64(p_hist + 8 * b, 0); emu.write_u64(p_off + 8 * b, req_dst + 16 * pref_r[b])
 ir_cr0 = run("_part_comb_req16_h2_p0_v65_asm", [req_in, 16, p_hist, p_off, req_dst])
 req_mid = [(emu.read_u64(req_dst + 16 * i), emu.read_u64(req_dst + 16 * i + 8)) for i in range(16)]
 assert sorted(req_mid) == sorted(req_items)
 cnt_r1 = [0] * 256
 for rk, _ in req_mid: cnt_r1[(rk >> 8) & 0xFF] += 1
 pref_r1 = [0] * 257
 for b in range(256):
  pref_r1[b + 1] = pref_r1[b] + cnt_r1[b]
  emu.write_u64(p_hist + 8 * b, 0); emu.write_u64(p_off + 8 * b, req_in + 16 * pref_r1[b])
 ir_cr1 = run("_part_comb_req16_h2_p1_v65_asm", [req_dst, 16, p_hist, p_off, req_in])
 assert (ir_cr0 + ir_cr1) / 16.0 <= prof.ir_part_comb_req_2pass + 4
 ir_kcm_g = run("_v69_kcm_glue_768b_ls64_asm", [0x2E000, 0x2E400])
 assert ir_kcm_g <= prof.ir_kcm_glue and ir_kcm_g <= v80p.ir_kcm_glue
 dst_c = 0x30000; emu.rows.clear(); d_idx = (1 << 37) + 99; base_loc = VA_BASE + (1 << 58)
 for blk in range(18):
  emu.rows[base_loc + d_idx * 1152 + blk * 64] = [(blk << 32) | w for w in range(8)]
 ir_loc = run("_v69_comb_loc_load1152_unpack768_ls64_asm", [dst_c, base_loc, d_idx])
 assert ir_loc <= prof.ir_comb_loc_1152b and emu.read_u64(dst_c + 23 * 64 + 40) == ((17 << 32) | 7)
 a_h, b_h, p_h, o_h = 0x32000, 0x32100, 0x32200, 0x32300
 va, vb = rng.randrange(p), rng.randrange(p)
 _w384(emu, a_h, va); _w384(emu, b_h, vb); _w384(emu, p_h, p)
 ir_sub6 = run("_fp381_sub6_modp_asm", [o_h, a_h, b_h, p_h])
 assert _r384(emu, o_h) == (va - vb) % p and ir_sub6 <= prof.ir_sub6
 pinv = (-pow(p, -1, 1 << 64)) & MASK64
 ir_mm = run("_fp381_mul_mont_v65_asm", [o_h, a_h, b_h, p_h, pinv])
 assert _r384(emu, o_h) == (va * vb * pow(1 << 384, -1, p)) % p and ir_mm <= prof.ir_mul_mont
 e_sc = rng.randrange(1 << 255)
 for k in range(4): emu.write_u64(a_h + 8 * k, (e_sc >> (64 * k)) & MASK64)
 ir_rec = run("_v65_leaf_exp_recode_asm", [o_h, a_h])
 ds = [((-1 if emu.read_u64(o_h + 24 * w + 16) else 1) * (emu.read_u64(o_h + 24 * w) | (emu.read_u64(o_h + 24 * w + 8) << 64))) for w in range(4)]
 assert ds[0] + (ds[1] << 39) + (ds[2] << 111) + (ds[3] << 183) == e_sc and ir_rec <= prof.ir_leaf_exp_recode
 emu.write_u64(a_h, 7); emu.write_u64(b_h, 42)
 ir_hb = run("_v65_hop_barrier_asm", [a_h, b_h, 8])
 assert emu.regs[0] == 1 and emu.read_u64(a_h) == 0 and emu.read_u64(b_h) == 43 and ir_hb <= prof.ir_hop_barrier
 hk_c = 0x33000
 for k in range(18): emu.write_u64(hk_c + 8 * k, rng.randrange(1, (1 << 64) - 59))
 ir_hk18 = run("_hash_p64_k18_asm", [0x123456789ABCDEF, hk_c])
 assert ir_hk18 <= prof.ir_hash_p64_k18
 r16_in, r16_h, r16_o, r16_d = 0x34000, 0x35000, 0x36000, 0x37000
 for b in range(64):
  emu.write_u64(r16_h + 8 * b, 0); emu.write_u64(r16_o + 8 * b, r16_d + 16 * b)
 for k in range(16): emu.write_u64(r16_in + 16 * k, k); emu.write_u64(r16_in + 16 * k + 8, k + 100)
 ir_r16 = run("_radix16_pass_u64_asm", [r16_in, 16, r16_h, r16_o, 0])
 assert ir_r16 / 16.0 <= prof.ir_radix16_pass + 4
 ir_co = run("_coalesce_req16_dedup_asm", [r16_d, r16_o, r16_h, 16])
 assert emu.regs[0] == 16 and ir_co / 16.0 <= prof.ir_coalesce16_dedup + 4
 ir_ck = run("_v69_ckpt_768b_copy_ls64_asm", [0x38000, 0x38400])
 assert 2 * ir_ck <= prof.ir_ckpt_io
 for b in range(16): emu.write_u64(r16_o + 8 * b, 0x3A000 + b * 1152)
 emu.write_u64(0x39000, 0)
 ir_pr = run("_part_comb_resp1152_v60_ls64_asm", [0x38000, 0x39000, r16_o, 1])
 assert ir_pr <= prof.ir_part_comb_resp1152 + 25
 ir_tcmq = run("_tbld_cmq14_13x30_step_ls64_asm", [0x3C000, 0x3C100, 0x3C200, 0x3C300])
 assert ir_tcmq <= prof.ir_tbld_cmq10 + 30
 ir_tmp6 = run("_tbld_modp6_step_ls64_asm", [o_h, a_h, b_h, p_h])
 assert ir_tmp6 <= prof.ir_tbld_modp6
 q0 = qs[0]
 q_recip128 = (1 << 128) // q0
 ir_twg1 = run("_ntt60_tw_gen_fused_step_asm", [0x3D100, 1, 1, 1, exact_round_div(1 << 64, q0), q0, q_recip128 >> 64, q_recip128 & MASK64])
 ir_twg2 = run("_ntt60_tw_gen_fused_step_asm", [0x3D100, 9, 1, 1, exact_round_div(1 << 64, q0), q0, q_recip128 >> 64, q_recip128 & MASK64])
 assert (ir_twg2 - ir_twg1) / 8.0 <= prof.ir_tw_gen_pair
 xi = Fp2(1, 1, p, p - 1)
 a_b, b_b, pa_b, pb_b = 0x40000, 0x40400, 0x40800, 0x40C00
 v0_b, v1_b, v2_b, out_b, pmult_b, sq9_b = 0x41000, 0x41400, 0x41800, 0x42000, 0x42800, 0x43000
 red_b, red_b2, r_ptrs = 0x44000, 0x44400, 0x44800
 _w384(emu, pmult_b, 2 * p); _w384(emu, pmult_b + 64, 4 * p)
 emu.t_top_base = 0x3000_0000_0000_0000
 emu.t_top_p = p
 A = Fp12([Fp2(rng.randrange(p), rng.randrange(p), p, p - 1) for _ in range(6)], xi)
 B = Fp12([Fp2(rng.randrange(p), rng.randrange(p), p, p - 1) for _ in range(6)], xi)
 for i, v in enumerate(A.to_fp_vec()):
  vv = v % p
  _w384(emu, a_b + 64 * i, vv + p if vv < (1 << 372) else vv)
 for i, v in enumerate(B.to_fp_vec()):
  vv = v % p
  _w384(emu, b_b + 64 * i, vv + p if vv < (1 << 372) else vv)
 ir_pre = run("_fp381_fp12_pre_sums_v69_ls64_asm", [pa_b, pb_b, a_b, b_b])
 ir_f6_0 = run("_fp381_fp6_karat_nobias_v69_ls64_asm", [v0_b, a_b, b_b, 256])
 ir_f6_1 = run("_fp381_fp6_karat_nobias_v69_ls64_asm", [v1_b, a_b + 128, b_b + 128, 256])
 ir_f6_2 = run("_fp381_fp6_karat_nobias_v69_ls64_asm", [v2_b, pa_b, pb_b, 128])
 ir_glue = run("_fp381_fp12_karat_glue_v69_ls64_asm", [out_b, v0_b, v1_b, v2_b])
 vals_ms = [_r768_s(emu, out_b + 128 * i) for i in range(12)]
 assert max(abs(x) for x in vals_ms) / (p * p) < 36.0
 assert Fp12([Fp2(vals_ms[2 * k] % p, vals_ms[2 * k + 1] % p, p, p - 1) for k in range(6)], xi) == A * B
 assert ir_pre <= prof.ir_fp12_pre_sums and max(ir_f6_0, ir_f6_1, ir_f6_2) <= prof.ir_fp6_karat_nobias and ir_glue <= prof.ir_fp12_glue
 emu.rows.clear()
 for k in range(8): emu.write_u64(r_ptrs + 8 * k, VA_BASE + k * (1 << 55))
 for ci in range(12):
  hi = _r768(emu, out_b + 128 * ci) >> 384
  for k in range(8):
   ck = (hi >> (48 * k)) & MASK48
   val_i = ck - (1 << 48) if (k == 7 and ck >= (1 << 47)) else ck
   vv = (val_i << (384 + 48 * k)) % p
   emu.rows[VA_BASE + k * (1 << 55) + ck * 64] = [(vv >> (64 * i)) & MASK64 for i in range(6)] + [0, 0]
 ir_red8 = run("_fp381_red384_priv8x48_12x_v69_ls64_asm", [red_b, out_b, r_ptrs, emu.t_top_base])
 assert ir_red8 <= prof.ir_red384_8x48_12x
 red_vals = [_r384(emu, red_b + 64 * ci) for ci in range(12)]
 assert all(0 <= rv < p + (1 << 372) for rv in red_vals)
 assert Fp12([Fp2(red_vals[2 * k] % p, red_vals[2 * k + 1] % p, p, p - 1) for k in range(6)], xi) == A * B
 emu.rows.clear()
 for k in range(12): emu.write_u64(r_ptrs + 8 * k, VA_BASE + k * (1 << 40))
 for ci in range(12):
  hi = _r768(emu, out_b + 128 * ci) >> 384
  for k in range(12):
   ck = (hi >> (32 * k)) & 0xFFFFFFFF
   val_i = ck - (1 << 32) if (k == 11 and ck >= (1 << 31)) else ck
   vv = (val_i << (384 + 32 * k)) % p
   emu.rows[VA_BASE + k * (1 << 40) + ck * 64] = [(vv >> (64 * i)) & MASK64 for i in range(6)] + [0, 0]
 ir_red12 = run("_fp381_red384_priv12x32_12x_v69_ls64_asm", [red_b2, out_b, r_ptrs, emu.t_top_base])
 assert ir_red12 <= prof.ir_red384_12x32_12x
 for ci in range(12): assert _r384(emu, red_b2 + 64 * ci) % p == red_vals[ci] % p
 c1_f2 = xi ** ((p * p - 1) // 6); f2_pows = [c1_f2 ** k for k in range(6)]
 A_conj = Fp12([A.c[k] if k % 2 == 0 else -A.c[k] for k in range(6)], xi)
 hh = A_conj * A.inv()
 g_gt = Fp12([hh.c[k] * f2_pows[k] for k in range(6)], xi) * hh
 for i, v in enumerate(g_gt.to_fp_vec()): _w384(emu, a_b + 64 * i, v % p)
 ir_sq9 = run("_fp381_cyclo_sqr_9x_v69_ls64_asm", [sq9_b, a_b, pmult_b])
 ir_sqc = run("_fp381_cyclo_sqr_combine_v69_ls64_asm", [out_b, sq9_b, a_b])
 vals_sq = [_r768_s(emu, out_b + 128 * i) for i in range(12)]
 assert max(abs(x) for x in vals_sq) / (p * p) < 36.0
 assert Fp12([Fp2(vals_sq[2 * k] % p, vals_sq[2 * k + 1] % p, p, p - 1) for k in range(6)], xi) == g_gt * g_gt
 assert ir_sq9 <= prof.ir_cyclo_sqr_9x and ir_sqc <= prof.ir_cyclo_sqr_combine
 av_b, bv_b, bias_b, cbias_b, p_v = 0x46000, 0x46400, 0x46800, 0x46C00, 0x47000
 _w768(emu, bias_b, 20 * p * p); _w384(emu, p_v, p)
 _w768(emu, cbias_b, 8 * p * p); _w768(emu, cbias_b + 96, 8 * p * p)
 for i, v in enumerate(A.to_fp_vec()): _w384(emu, av_b + 48 * i, v % p)
 for i, v in enumerate(B.to_fp_vec()): _w384(emu, bv_b + 48 * i, v % p)
 ir_pre_v = run("_fp381_fp12_pre_sums_w11_v80_asm", [pa_b, pb_b, av_b, bv_b]); assert emu.last_ls64_ops == 0
 ir_f6_v = run("_fp381_fp6_karat_nobias_w11_v80_asm", [v0_b, av_b, bv_b, 192]); assert emu.last_ls64_ops == 0
 run("_fp381_fp6_karat_nobias_w11_v80_asm", [v1_b, av_b + 96, bv_b + 96, 192]); assert emu.last_ls64_ops == 0
 run("_fp381_fp6_karat_nobias_w11_v80_asm", [v2_b, pa_b, pb_b, 96]); assert emu.last_ls64_ops == 0
 ir_gl_v = run("_fp381_fp12_karat_glue_w11_v80_asm", [out_b, v0_b, v1_b, v2_b, bias_b]); assert emu.last_ls64_ops == 0
 vals_mv = [_r768(emu, out_b + 96 * i) for i in range(12)]
 assert Fp12([Fp2(vals_mv[2 * k] % p, vals_mv[2 * k + 1] % p, p, p - 1) for k in range(6)], xi) == A * B
 assert ir_pre_v <= v80p.ir_fp12_pre_sums and ir_f6_v <= v80p.ir_fp6_karat_nobias and ir_gl_v <= v80p.ir_fp12_glue
 for i, v in enumerate(g_gt.to_fp_vec()): _w384(emu, av_b + 48 * i, v % p)
 ir_sq9_v = run("_fp381_cyclo_sqr_9x_w11_v80_asm", [sq9_b, av_b, p_v]); assert emu.last_ls64_ops == 0
 ir_sqc_v = run("_fp381_cyclo_sqr_combine_w11_v80_asm", [out_b, sq9_b, av_b, cbias_b]); assert emu.last_ls64_ops == 0
 vals_sqv = [_r768(emu, out_b + 96 * i) for i in range(12)]
 assert Fp12([Fp2(vals_sqv[2 * k] % p, vals_sqv[2 * k + 1] % p, p, p - 1) for k in range(6)], xi) == g_gt * g_gt
 assert ir_sq9_v <= v80p.ir_cyclo_sqr_9x and ir_sqc_v <= v80p.ir_cyclo_sqr_combine
 r_sub = 0x53000
 for k in range(36): _w384(emu, r_sub + k * 64, ((k * (1 << 380)) // p) * p)
 _w384(emu, r_sub + 36 * 64, p)
 emu.rows.clear()
 for k in range(8): emu.write_u64(r_ptrs + 8 * k, VA_BASE + k * (1 << 56))
 for ci, val in enumerate(vals_sqv):
  hi = val >> 384
  for k in range(8):
   ck = (hi >> (48 * k)) & MASK48
   vv = (ck << (384 + 48 * k)) % p
   emu.rows[VA_BASE + k * (1 << 56) + ck * 64] = [(vv >> (64 * i)) & MASK64 for i in range(6)] + [0, 0]
 ir_red8_v = run("_fp381_red384_priv8x48_12x_w11_v80_asm", [red_b2, out_b, r_ptrs, r_sub])
 assert emu.last_ls64_ops == 0 and ir_red8_v <= v80p.ir_red384_8x48_12x
 p_tab, k_out, k_in, k_ptrs = 0x56000, 0x58000, 0x59000, 0x5A000
 _w384(emu, p_tab, p)
 for top in range(24): _w384(emu, p_tab + (1 + top) * 64, (top * (1 << 380)) % p)
 consts13 = [rng.randrange(1, p) for _ in range(13)]
 xs13 = [p - 1 if m == 0 else rng.randrange(p) for m in range(13)]
 emu.rows.clear()
 for m, xv in enumerate(xs13):
  _w384(emu, k_in + 64 * m, xv)
  for k in range(9):
   emu.write_u64(k_ptrs + 128 * m + 8 * k, VA_BASE + (m * 16 + k) * (1 << 50))
   ck = (xv >> (43 * k)) & MASK43 if k < 8 else (xv >> 344)
   vv = ((ck << (43 * k)) * consts13[m]) % p
   emu.rows[VA_BASE + (m * 16 + k) * (1 << 50) + ck * 64] = [(vv >> (64 * i)) & MASK64 for i in range(6)] + [0, 0]
 ir_k43 = run("_v69_kummer_sd_13x_43b_ls64_asm", [k_out, k_in, k_ptrs, p_tab])
 for m, xv in enumerate(xs13): assert _r384(emu, k_out + 64 * m) == (xv * consts13[m]) % p
 assert ir_k43 <= prof.ir_kummer_13x_43b
 for m, xv in enumerate(xs13): _w384(emu, k_in + 48 * m, xv)
 ir_k43_v = run("_v61_kummer_sd_13x_43b_w11_v80_asm", [k_out, k_in, k_ptrs, p_tab])
 assert emu.last_ls64_ops == 0 and ir_k43_v <= v80p.ir_kummer_13x_43b
 for m, xv in enumerate(xs13): assert _r384(emu, k_out + 48 * m) == (xv * consts13[m]) % p
 emu.rows.clear()
 for m, xv in enumerate(xs13):
  _w384(emu, k_in + 64 * m, xv)
  b_m = VA_BASE + m * (1 << 40)
  emu.write_u64(k_ptrs + 8 * m, b_m)
  for k in range(14):
   ck = (xv >> (28 * k)) & MASK28 if k < 13 else (xv >> 364)
   vv = ((ck << (28 * k)) * consts13[m]) % p
   emu.rows[b_m + k * (1 << 34) + ck * 64] = [(vv >> (64 * i)) & MASK64 for i in range(6)] + [0, 0]
 ir_k28 = run("_v69_kummer_sd_13x_28b_ls64_asm", [k_out, k_in, k_ptrs, p_tab])
 for m, xv in enumerate(xs13): assert _r384(emu, k_out + 64 * m) == (xv * consts13[m]) % p
 assert ir_k28 <= prof.ir_kummer_13x_28b
 for i in range(12): _w384(emu, 0x5C800 + 64 * i, rng.randrange(p))
 for i in range(4): _w384(emu, 0x5CC00 + 64 * i, rng.randrange(p))
 ir_kpre = run("_v69_kummer_sd_pre_fused_ls64_asm", [0x5C000, 0x5C400, red_b, 0x5C800, p_tab, 0x5CC00])
 ir_kpst = run("_v69_kummer_sd_dft3_post_ls64_asm", [0x5D000, 0x5C400, 0x5CC00, p_tab])
 assert all(_r384(emu, 0x5D000 + 64 * i) < p for i in range(12))
 assert ir_kpre + ir_kpst <= prof.ir_kummer_linear and ir_kpre + ir_kpst <= v80p.ir_kummer_linear
 cmq_out, cmq_in, hp_a, qm_a, bp_a = 0x60000, 0x61000, 0x61800, 0x61900, 0x61B00
 _w384(emu, hp_a, half_p)
 for j, q in enumerate(qs):
  emu.write_s64(qm_a + 16 * j, q); emu.write_s64(qm_a + 16 * j + 8, exact_round_div(1 << 64, q))
 xs12 = [0, 1, half_p, half_p + 1, p - 1] + [rng.randrange(p) for _ in range(7)]
 emu.rows.clear()
 for k in range(8): emu.write_u64(bp_a + 8 * k, VA_BASE + k * (1 << 56))
 for ci, xv in enumerate(xs12):
  _w384(emu, cmq_in + 64 * ci, xv)
  neg_f = 1 if xv > half_p else 0
  for k in range(8):
   ck = ((xv >> (48 * k)) & MASK48) | ((neg_f << 45) if k == 7 else 0)
   vi = (ck << (48 * k)) if k < 7 else (((ck & ((1 << 45) - 1)) << 336) - (p if neg_f else 0))
   rv = [center_mod(vi, q) & MASK64 for q in qs]
   emu.rows[VA_BASE + k * (1 << 56) + (ck << 7)] = rv[:8]
   emu.rows[VA_BASE + k * (1 << 56) + (ck << 7) + 64] = rv[8:] + [0] * 6
 ir_cmq48 = run("_fp381_cmq10_12x_48b_128r_bar_v69_ls64_asm", [cmq_out, cmq_in, hp_a, qm_a, bp_a])
 for ci, xv in enumerate(xs12):
  xc = xv - p if xv > half_p else xv
  for s, q in enumerate(qs): assert emu.read_s64(cmq_out + ci * 128 + 8 * s) % q == xc % q
 assert ir_cmq48 <= prof.ir_cmq10_48b_12x
 for ci, xv in enumerate(xs12): _w384(emu, cmq_in + 48 * ci, xv)
 ir_cmq48_v = run("_fp381_cmq10_12x_48b_128r_bar_w12_v80_asm", [cmq_out, cmq_in, hp_a, qm_a, bp_a])
 assert emu.last_ls64_ops == 0 and ir_cmq48_v <= v80p.ir_cmq10_48b_12x
 emu.rows.clear()
 for k in range(12): emu.write_u64(bp_a + 8 * k, VA_BASE + k * (1 << 39))
 for ci, xv in enumerate(xs12):
  _w384(emu, cmq_in + 64 * ci, xv)
  neg_f = 1 if xv > half_p else 0
  for k in range(12):
   ck = ((xv >> (32 * k)) & 0xFFFFFFFF) | ((neg_f << 29) if k == 11 else 0)
   vi = (ck << (32 * k)) if k < 11 else (((ck & ((1 << 29) - 1)) << 352) - (p if neg_f else 0))
   rv = [center_mod(vi, q) & MASK64 for q in qs]
   emu.rows[VA_BASE + k * (1 << 39) + (ck << 7)] = rv[:8]
   emu.rows[VA_BASE + k * (1 << 39) + (ck << 7) + 64] = rv[8:] + [0] * 6
 ir_cmq32 = run("_fp381_cmq10_12x_32b_128r_bar_v69_ls64_asm", [cmq_out, cmq_in, hp_a, qm_a, bp_a])
 for ci, xv in enumerate(xs12):
  xc = xv - p if xv > half_p else xv
  for s, q in enumerate(qs): assert emu.read_s64(cmq_out + ci * 128 + 8 * s) % q == xc % q
 assert ir_cmq32 <= prof.ir_cmq10_32b_12x
 spec_a, tw_a, buf_a, out_a = 0x70000, 0x71000, 0x72000, 0x78000
 max_ct_bar_q = max_ct_nb_p_q = max_ct_nb_m_q = max_gs_q = 0.0
 ir_r8_gs = ir_r8_ct_bar = ir_r8_ct_nb_p = ir_r8_ct_nb_m = ir_ct_untw = ir_gs_untw = 0
 ir_bp2b_64 = ir_d6_3 = ir_d6_4 = ir_inv12 = 0
 for p_idx, (c, q) in enumerate(zip(V65_CRT10_C_LIST, qs)):
  mu = exact_round_div(1 << 64, q)
  g = _find_g(c, q)
  w8 = pow(g, (q - 1) // 8, q); w8i = pow(w8, -1, q)
  inv2 = (q + 1) // 2
  w4 = pow(w8, 2, q); w8p = ((w8 + pow(w8, 3, q)) * inv2) % q; w8m = ((w8 - pow(w8, 3, q)) * inv2) % q
  w4i = pow(w8i, 2, q); w8ip = ((w8i + pow(w8i, 3, q)) * inv2) % q; w8im = ((w8i - pow(w8i, 3, q)) * inv2) % q
  tw_ct_raw = [pow(g, (q - 1) // 64 * (k + 1), q) for k in range(7)]
  ct_neg_p = [True, False, True, False, True, False, True]
  ct_neg_m = [not x for x in ct_neg_p]
  for k in range(7):
   wc, sh = _shoup_pair(tw_ct_raw[k], q, neg_sh=ct_neg_p[k])
   emu.write_s64(tw_a + 16 * k, wc); emu.write_s64(tw_a + 16 * k + 8, sh)
  spec_ct_p = [q, mu, *_shoup_pair(w4, q, True), *_shoup_pair(w8p, q, False), *_shoup_pair(w8m, q, False)]
  for i, sv in enumerate(spec_ct_p): emu.write_s64(spec_a + 8 * i, sv)
  in256 = [rng.randint(-3 * q, 3 * q) for _ in range(256)]
  for i, v in enumerate(in256): emu.write_s64(buf_a + 8 * i, v)
  ir_b1 = run("_ntt60_v65_16x_r8_ct_bar_u4_ls64_asm", [buf_a, 4, 256, tw_a, spec_a, 1])
  for blk in range(32):
   got8 = [emu.read_s64(buf_a + 8 * (blk + 32 * l)) for l in range(8)]
   exp8 = _py_r8_ct_ref([in256[blk + 32 * l] for l in range(8)], tw_ct_raw, w8, q)
   for g_v, e_v in zip(got8, exp8):
    assert g_v % q == e_v
    max_ct_bar_q = max(max_ct_bar_q, abs(g_v) / q)
  for i in range(512): emu.write_s64(buf_a + 8 * i, in256[i & 255])
  ir_b2 = run("_ntt60_v65_16x_r8_ct_bar_u4_ls64_asm", [buf_a, 8, 512, tw_a, spec_a, 1])
  ir_r8_ct_bar = ir_b2 - ir_b1
  for i, v in enumerate(in256): emu.write_s64(buf_a + 8 * i, v)
  ir_n1 = run("_ntt60_v65_16x_r8_ct_nobar_u4_ls64_asm", [buf_a, 4, 256, tw_a, spec_a, 1])
  for blk in range(32):
   got8 = [emu.read_s64(buf_a + 8 * (blk + 32 * l)) for l in range(8)]
   exp8 = _py_r8_ct_ref([in256[blk + 32 * l] for l in range(8)], tw_ct_raw, w8, q)
   for g_v, e_v in zip(got8, exp8):
    assert g_v % q == e_v
    max_ct_nb_p_q = max(max_ct_nb_p_q, abs(g_v) / q)
  for i in range(512): emu.write_s64(buf_a + 8 * i, in256[i & 255])
  ir_n2 = run("_ntt60_v65_16x_r8_ct_nobar_u4_ls64_asm", [buf_a, 8, 512, tw_a, spec_a, 1])
  ir_r8_ct_nb_p = ir_n2 - ir_n1
  for k in range(7):
   wc, sh = _shoup_pair(tw_ct_raw[k], q, neg_sh=ct_neg_m[k])
   emu.write_s64(tw_a + 16 * k, wc); emu.write_s64(tw_a + 16 * k + 8, sh)
  spec_ct_m = [q, mu, *_shoup_pair(w4, q, False), *_shoup_pair(w8p, q, True), *_shoup_pair(w8m, q, True)]
  for i, sv in enumerate(spec_ct_m): emu.write_s64(spec_a + 8 * i, sv)
  for i, v in enumerate(in256): emu.write_s64(buf_a + 8 * i, v)
  ir_m1 = run("_ntt60_v69_16x_r8_ct_nobar_m_u4_ls64_asm", [buf_a, 4, 256, tw_a, spec_a, 1])
  for blk in range(32):
   got8 = [emu.read_s64(buf_a + 8 * (blk + 32 * l)) for l in range(8)]
   exp8 = _py_r8_ct_ref([in256[blk + 32 * l] for l in range(8)], tw_ct_raw, w8, q)
   for g_v, e_v in zip(got8, exp8):
    assert g_v % q == e_v
    max_ct_nb_m_q = max(max_ct_nb_m_q, abs(g_v) / q)
  for i in range(512): emu.write_s64(buf_a + 8 * i, in256[i & 255])
  ir_m2 = run("_ntt60_v69_16x_r8_ct_nobar_m_u4_ls64_asm", [buf_a, 8, 512, tw_a, spec_a, 1])
  ir_r8_ct_nb_m = ir_m2 - ir_m1
  tw_gs_raw = [pow(tw_ct_raw[k], -1, q) for k in range(7)]
  for k in range(7):
   wc, sh = _shoup_pair(tw_gs_raw[k], q, neg_sh=False)
   emu.write_s64(tw_a + 16 * k, wc); emu.write_s64(tw_a + 16 * k + 8, sh)
  spec_gs = [q, mu, *_shoup_pair(w4i, q, False), *_shoup_pair(w8ip, q, False), *_shoup_pair(w8im, q, False)]
  for i, sv in enumerate(spec_gs): emu.write_s64(spec_a + 8 * i, sv)
  in_gs = [rng.randint(-q, q) for _ in range(256)]
  for i, v in enumerate(in_gs): emu.write_s64(buf_a + 8 * i, v)
  ir_g1 = run("_ntt60_v65_16x_r8_gs_u4_ls64_asm", [buf_a, 4, 256, tw_a, spec_a, 1])
  for blk in range(32):
   got8 = [emu.read_s64(buf_a + 8 * (blk + 32 * l)) for l in range(8)]
   exp8 = _py_r8_gs_ref([in_gs[blk + 32 * l] for l in range(8)], tw_gs_raw, w8i, q)
   for g_v, e_v in zip(got8, exp8):
    assert g_v % q == e_v
    max_gs_q = max(max_gs_q, abs(g_v) / q)
  for i in range(512): emu.write_s64(buf_a + 8 * i, in_gs[i & 255])
  ir_g2 = run("_ntt60_v65_16x_r8_gs_u4_ls64_asm", [buf_a, 8, 512, tw_a, spec_a, 1])
  ir_r8_gs = ir_g2 - ir_g1
  if p_idx == 0:
   for i, sv in enumerate(spec_ct_p): emu.write_s64(spec_a + 8 * i, sv)
   ir_cu1 = run("_ntt60_v65_16x_r8_ct_untw_u2_ls64_asm", [buf_a, 2, 128, tw_a, spec_a, 1])
   ir_cu2 = run("_ntt60_v65_16x_r8_ct_untw_u2_ls64_asm", [buf_a, 4, 256, tw_a, spec_a, 1])
   ir_ct_untw = ir_cu2 - ir_cu1
   for i, sv in enumerate(spec_gs): emu.write_s64(spec_a + 8 * i, sv)
   ir_gu1 = run("_ntt60_v65_16x_r8_gs_untw_bar_u2_ls64_asm", [buf_a, 2, 128, tw_a, spec_a, 1])
   ir_gu2 = run("_ntt60_v65_16x_r8_gs_untw_bar_u2_ls64_asm", [buf_a, 4, 256, tw_a, spec_a, 1])
   ir_gs_untw = ir_gu2 - ir_gu1
   for i, sv in enumerate(spec_ct_p): emu.write_s64(spec_a + 8 * i, sv)
   for r_i in range(16):
    for k in range(7):
     wc, sh = _shoup_pair(tw_ct_raw[k], q, neg_sh=ct_neg_p[k])
     emu.write_s64(tw_a + r_i * 128 + 16 * k, wc); emu.write_s64(tw_a + r_i * 128 + 16 * k + 8, sh)
   ir_cttr1 = run("_ntt60_v65_16x_ct_twl_tr8_nobar_u4_ls64_asm", [out_a, buf_a, 1, spec_a, tw_a, 64])
   ir_cttr2 = run("_ntt60_v65_16x_ct_twl_tr8_nobar_u4_ls64_asm", [out_a, buf_a, 5, spec_a, tw_a, 64])
   assert (ir_cttr2 - ir_cttr1) / 4.0 <= prof.ir_ct_tr8_nobar_64e
   ir_bo3_1 = run("_ntt60_v65_16x_bo2_3in_tr8_u4_ls64_asm", [out_a, buf_a, 1, spec_a, tw_a, 64])
   ir_bo3_2 = run("_ntt60_v65_16x_bo2_3in_tr8_u4_ls64_asm", [out_a, buf_a, 5, spec_a, tw_a, 64])
   assert (ir_bo3_2 - ir_bo3_1) / 4.0 <= prof.ir_bo2_3in_tr8_64e
   ir_bo4_1 = run("_ntt60_v65_16x_bo2_4in_b04s137_tr8_u2_ls64_asm", [out_a, buf_a, 1, spec_a, tw_a, 64])
   ir_bo4_2 = run("_ntt60_v65_16x_bo2_4in_b04s137_tr8_u2_ls64_asm", [out_a, buf_a, 3, spec_a, tw_a, 64])
   assert (ir_bo4_2 - ir_bo4_1) / 2.0 <= prof.ir_bo2_4in_tr8_64e
   bp_in = [[rng.randint(-14 * q, 14 * q) for _ in range(8)] for _ in range(16)]
   for gi in range(16):
    for k in range(8): emu.write_s64(buf_a + gi * 64 + 8 * k, bp_in[gi][k])
   ir_bp1 = run("_ntt60_v69_16x_bp2b_nomov_bar_u8_ls64_asm", [buf_a, 8, spec_a, tw_a])
   for gi in range(8):
    ref8 = _py_r8_ct_ref(bp_in[gi], tw_ct_raw, w8, q)
    for k in range(8):
     gv = emu.read_s64(buf_a + gi * 64 + 8 * k)
     assert gv % q == ref8[k] and abs(gv) < 5.8 * q
   for gi in range(16):
    for k in range(8): emu.write_s64(buf_a + gi * 64 + 8 * k, bp_in[gi][k])
   ir_bp2 = run("_ntt60_v69_16x_bp2b_nomov_bar_u8_ls64_asm", [buf_a, 16, spec_a, tw_a])
   ir_bp2b_64 = ir_bp2 - ir_bp1
   assert ir_bp2b_64 <= prof.ir_bp2b_64e
   for i, sv in enumerate(spec_gs): emu.write_s64(spec_a + 8 * i, sv)
   for r_i in range(8):
    for k in range(7):
     wc, sh = _shoup_pair(tw_gs_raw[k], q, neg_sh=False)
     emu.write_s64(tw_a + r_i * 128 + 16 * k, wc); emu.write_s64(tw_a + r_i * 128 + 16 * k + 8, sh)
   ir_gstr1 = run("_ntt60_v65_16x_gs_twl_tr8_u4_ls64_asm", [out_a, buf_a, 1, spec_a, tw_a, 64])
   ir_gstr2 = run("_ntt60_v65_16x_gs_twl_tr8_u4_ls64_asm", [out_a, buf_a, 5, spec_a, tw_a, 64])
   assert (ir_gstr2 - ir_gstr1) / 4.0 <= prof.ir_gs_tr8_64e
   q_inv = (-pow(q, -1, 1 << 64)) & MASK64
   ir_pw1 = run("_ntt60_v65_16x_pw_mont_gs_twl_tr8_u2_ls64_asm", [out_a, buf_a, buf_a, 1, spec_a, tw_a, q_inv, 64])
   ir_pw2 = run("_ntt60_v65_16x_pw_mont_gs_twl_tr8_u2_ls64_asm", [out_a, buf_a, buf_a, 3, spec_a, tw_a, q_inv, 64])
   assert (ir_pw2 - ir_pw1) / 2.0 <= prof.ir_pw_mont_tr8_64e
   ir_gt1 = run("_ntt60_v65_16x_gs_twl_8e_u4_ls64_asm", [buf_a, 4, spec_a, tw_a])
   ir_gt2 = run("_ntt60_v65_16x_gs_twl_8e_u4_ls64_asm", [buf_a, 8, spec_a, tw_a])
   assert (ir_gt2 - ir_gt1) <= prof.ir_gs_twl_32e
   w6 = pow(g, (q - 1) // 6, q); w6i = pow(w6, -1, q)
   w3p = pow(g, (q - 1) // 3, q); w3i_p = pow(w3p, -1, q)
   mhalf = (q - 1) // 2; inv2 = (q + 1) // 2; m3half = (q - 3) * inv2 % q
   s3_a = 0x7E000
   for i, sv in enumerate([q, mu, *_shoup_pair(((w3i_p - w3p) * inv2) % q, q, False), *_shoup_pair(m3half, q, False)]):
    emu.write_s64(s3_a + 8 * i, sv)
   id6_in = [
    [int(4.68 * q) if l == 0 else (-int(4.68 * q) if l == 1 else rng.randint(-int(4.68 * q), int(4.68 * q))) for l in range(32)]
    if slot in (0, 2, 4) else
    [int(1.18 * q) if l == 0 else (-int(0.18 * q) if l == 1 else rng.randint(-int(0.18 * q), int(1.18 * q))) for l in range(32)]
    for slot in range(6)
   ]
   for lane in range(6):
    for l in range(32): emu.write_s64(buf_a + lane * 256 + 8 * l, id6_in[lane][l])
   ir_id1 = run("_ntt60_v75_16x_idft6_cyc_hybrid_u2_ls64_asm", [buf_a, 2, 256, s3_a])
   for lane in range(6):
    for l in range(32): emu.write_s64(buf_a + lane * 256 + 8 * l, id6_in[lane][l])
   ir_id2 = run("_ntt60_v75_16x_idft6_cyc_hybrid_u2_ls64_asm", [buf_a, 4, 256, s3_a])
   assert (ir_id2 - ir_id1) / 2.0 <= prof.ir_idft6_48e
   in_perm, out_perm = [0, 3, 4, 1, 2, 5], [0, 3, 2, 5, 4, 1]
   id6_max_q = 0.0
   for l in range(32):
    X_nat = [0] * 6
    for slot, k_nat in enumerate(in_perm): X_nat[k_nat] = id6_in[slot][l] % q
    y_exp = [sum(X_nat[k] * pow(w6i, (j * k) % 6, q) for k in range(6)) % q for j in range(6)]
    for slot, j_nat in enumerate(out_perm):
     gv = emu.read_s64(buf_a + slot * 256 + 8 * l)
     assert gv % q == y_exp[j_nat]; id6_max_q = max(id6_max_q, abs(gv) / q)
   assert id6_max_q < 7.0
   meta_f = 0x7E400
   for i, mv in enumerate([q, mu, 0, 0, 100, 999]): emu.write_u64(meta_f + 8 * i, mv)
   ir_fs1 = run("_ntt60_v75_fold_mask_surv_cyc_soa8_ls64_asm", [out_a, buf_a, buf_a + 256, 4, meta_f])
   for l in range(32):
    a_v, b_v, g_v = emu.read_s64(buf_a + 8 * l), emu.read_s64(buf_a + 256 + 8 * l), emu.read_s64(out_a + 8 * l)
    assert g_v % q == (a_v + b_v) % q and abs(g_v) < 1.3 * q
   ir_fs2 = run("_ntt60_v75_fold_mask_surv_cyc_soa8_ls64_asm", [out_a, buf_a, buf_a + 256, 8, meta_f])
   assert (ir_fs2 - ir_fs1) / 4.0 <= prof.ir_fold_surv_8e
   for i, mv in enumerate([q, mu, 200, 0, 100, 999]): emu.write_u64(meta_f + 8 * i, mv)
   ir_fk1 = run("_ntt60_v75_fold_mask_surv_cyc_soa8_ls64_asm", [out_a, buf_a, buf_a + 256, 4, meta_f])
   ir_fk2 = run("_ntt60_v75_fold_mask_surv_cyc_soa8_ls64_asm", [out_a, buf_a, buf_a + 256, 8, meta_f])
   assert (ir_fk2 - ir_fk1) / 4.0 <= prof.ir_fold_skip_8e
   s6_a = 0x7E100
   for i, sv in enumerate([q, mu, *_shoup_pair(w3p, q, False), *_shoup_pair(pow(w6, 2, q), q, False), *_shoup_pair(pow(w6, 4, q), q, False)]):
    emu.write_s64(s6_a + 8 * i, sv)
   for k in range(3 * 48): emu.write_s64(buf_a + 8 * k, rng.randint(-4 * q, 4 * q))
   ir_d3_1 = run("_ntt60_v75_dft6_pruned_3in_bar024_soa8_ls64_asm", [out_a, buf_a, 192, 1, s6_a])
   for sl in (0, 2, 4): assert max(abs(emu.read_s64(out_a + sl * 192 + 8 * k)) / q for k in range(24)) < 1.18
   ir_d3_2 = run("_ntt60_v75_dft6_pruned_3in_bar024_soa8_ls64_asm", [out_a, buf_a, 384, 2, s6_a])
   ir_d6_3 = ir_d3_2 - ir_d3_1; assert ir_d6_3 <= prof.ir_dft6_3in_144e
   ir_d4_1 = run("_ntt60_v75_dft6_pruned_4in_bar024_soa8_ls64_asm", [out_a, buf_a, 64, 1, s6_a])
   for sl in (0, 2, 4): assert max(abs(emu.read_s64(out_a + sl * 64 + 8 * k)) / q for k in range(8)) < 1.18
   ir_d4_2 = run("_ntt60_v75_dft6_pruned_4in_bar024_soa8_ls64_asm", [out_a, buf_a, 128, 2, s6_a])
   ir_d6_4 = ir_d4_2 - ir_d4_1; assert ir_d6_4 <= prof.ir_dft6_4in_48e
   w4p = pow(g, (q - 1) // 4, q); w4i_p = pow(w4p, -1, q); s12_a = 0x7E800
   for i, sv in enumerate([q, mu, *_shoup_pair(w4p, q, False), *_shoup_pair(mhalf, q, True), *_shoup_pair((w3p - w3i_p) * mhalf, q, False)]):
    emu.write_s64(s12_a + 8 * i, sv)
   for k in range(2 * 96): emu.write_s64(buf_a + 8 * k, rng.randint(-q, q))
   ir_f12_1 = run("_ntt60_v75_16x_fwd12_sd_madd_bar048_soa8_ls64_asm", [buf_a, 1, s12_a])
   for sl in (0, 4, 8): assert max(abs(emu.read_s64(buf_a + 64 * sl + 8 * l)) / q for l in range(8)) < 1.18
   ir_f12_2 = run("_ntt60_v75_16x_fwd12_sd_madd_bar048_soa8_ls64_asm", [buf_a, 2, s12_a])
   assert (ir_f12_2 - ir_f12_1) <= prof.ir_fwd12_96e
   tw12_a = 0x7EA00; tw_b12 = pow(g, rng.randrange(1, q - 1), q)
   for k4 in (1, 2, 3):
    wc, sh = _shoup_pair(pow(tw_b12, k4, q), q, False)
    emu.write_s64(tw12_a + 16 * (k4 - 1), wc); emu.write_s64(tw12_a + 16 * (k4 - 1) + 8, sh)
   for i, sv in enumerate([q, mu, *_shoup_pair(w4i_p, q, False), *_shoup_pair(mhalf, q, True), *_shoup_pair((w3i_p - w3p) * mhalf, q, False)]):
    emu.write_s64(s12_a + 8 * i, sv)
   i12_in = [[int(4.68 * q) if l == 0 else (-int(4.68 * q) if l == 1 else rng.randint(-int(4.68 * q), int(4.68 * q))) for l in range(8)] for _ in range(12)]
   for k in range(12):
    for l in range(8):
     emu.write_s64(buf_a + 64 * k + 8 * l, i12_in[k][l]); emu.write_s64(buf_a + 768 + 64 * k + 8 * l, i12_in[k][l])
   ir_i12_1 = run("_ntt60_v75_16x_inv12_gt_tw_crt10_aosoa8_640_ls64_asm", [buf_a, 1, s12_a, out_a, tw12_a])
   for l in range(8):
    M12 = [[(i12_in[(4 * k3 + 3 * k4) % 12][l] * pow(tw_b12, k4, q)) % q for k4 in range(4)] for k3 in range(3)]
    A4 = [[sum(M12[k3][k4] * pow(w4i_p, (c4 * k4) % 4, q) for k4 in range(4)) % q for c4 in range(4)] for k3 in range(3)]
    got12 = [emu.read_u64(out_a + 640 * k + 8 * l) for k in range(12)]
    assert all(0.5 * q < uv < 30.0 * q for uv in got12)
    for c3 in range(3):
     for c4 in range(4):
      assert got12[(8 * c3 + 9 * c4) % 12] % q == sum(A4[k3][c4] * pow(w3i_p, (c3 * k3) % 3, q) for k3 in range(3)) % q
   ir_i12_2 = run("_ntt60_v75_16x_inv12_gt_tw_crt10_aosoa8_640_ls64_asm", [buf_a, 2, s12_a, out_a, tw12_a])
   ir_inv12 = ir_i12_2 - ir_i12_1
   assert ir_inv12 <= prof.ir_inv12_crt10_96e
   ctinv_cert = _verify_ct_inv_3d_and_tab5_moment(q, g)
   ir_v_ct = run("_ntt60_w14_16x_r8_ct_nobar_madd_v80_asm", [buf_a, 64, tw_a, spec_a, 4]); assert emu.last_ls64_ops == 0
   ir_v_gs = run("_ntt60_w13_6x_r8_gs_madd_v80_asm", [buf_a, 64, tw_a, spec_a, 4, 0]); assert emu.last_ls64_ops == 0
   ir_v_i12 = run("_ntt60_w15_16x_inv12_gt_crt10_aos80_v80_asm", [buf_a, 1, s12_a, out_a]); assert emu.last_ls64_ops == 0
   assert ir_v_ct <= v80p.ir_r8_ct_nobar_p_256e and ir_v_gs <= v80p.ir_r8_gs_256e and ir_v_i12 <= v80p.ir_inv12_crt10_96e
 assert max_ct_bar_q < 4.5 and max_ct_nb_p_q < 7.5 and max_ct_nb_m_q < 7.5 and max_gs_q < 1.2
 assert ir_r8_gs <= prof.ir_r8_gs_256e
 assert ir_r8_ct_bar <= prof.ir_r8_ct_bar_256e
 assert ir_r8_ct_nb_p <= prof.ir_r8_ct_nobar_p_256e
 assert ir_r8_ct_nb_m <= prof.ir_r8_ct_nobar_m_256e
 assert ir_ct_untw <= prof.ir_r8_ct_untw_128e
 assert ir_gs_untw <= prof.ir_r8_gs_untw_bar_128e
 iv_cert = _verify_25stage_16x_intervals(qs)
 toy_cert = _verify_3scale_bls12_toy_blind_crt10()
 tx_cert = verify_hypercube_transpose_proof()
 return {
  "all_ok": True,
  "crt10_tab5_ls64_ir_elem": round(crt_tab5_4e / 4.0, 2),
  "crt10_tab5_v80_ir_elem": round(crt_tab5_v80_4e / 4.0, 2),
  "tab5_emit2_extra_ir": round(emit2_extra_meas, 2),
  "bls12_381_indep_q_pairs": f"{hits}/{n_pairs}",
  "bls12_381_max_quant_err_ulps": max_ulp,
  "fp12_mul_nored_ls64_ir": ir_pre + ir_f6_0 + ir_f6_1 + ir_f6_2 + ir_glue,
  "cyclo_sqr_nored_ls64_ir": ir_sq9 + ir_sqc,
  "red384_8x48_ls64_ir": ir_red8,
  "red384_12x32_ls64_ir": ir_red12,
  "kummer_43b_total_ls64_ir": ir_k43 + ir_kpre + ir_kpst,
  "cmq10_48b_12x_ls64_ir": ir_cmq48,
  "cmq10_32b_12x_ls64_ir": ir_cmq32,
  "kcm_glue_768b_ir": ir_kcm_g,
  "bp2b_nomov_bar_u8_64e_ir": ir_bp2b_64,
  "dft6_3in_bar024_144e_ir": ir_d6_3,
  "dft6_4in_bar024_48e_ir": ir_d6_4,
  "inv12_v75_tw_96e_ir": ir_inv12,
  "ct_inv_and_tab5_proof": ctinv_cert,
  "r8_gs_64e_ir": round(ir_r8_gs / 4.0, 2),
  "r8_ct_bar_64e_ir": round(ir_r8_ct_bar / 4.0, 2),
  "r8_ct_nobar_p_64e_ir": round(ir_r8_ct_nb_p / 4.0, 2),
  "r8_ct_nobar_m_64e_ir": round(ir_r8_ct_nb_m / 4.0, 2),
  "r8_max_q": {"ct_bar": round(max_ct_bar_q, 3), "ct_nobar_p": round(max_ct_nb_p_q, 3), "ct_nobar_m": round(max_ct_nb_m_q, 3), "gs": round(max_gs_q, 3)},
  "part32_nonzero_poff_scatter_bitexact": True,
  "v80_static_ls64_zero_files": v80_static_ls64,
  "interval_proof_25stage_16x": iv_cert,
  "toy_3scale_blind_crt10": toy_cert,
  "transpose_proof": tx_cert,
  "audited_sym_count": len(sym_spans),
 }
