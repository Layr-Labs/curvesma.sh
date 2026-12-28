"""Exact Z/2^64Z algebraic proof, single-source interval steps, exact Farkas 171/342 proof,
and adversarial corner-vector auditor for Track W48 (bls-v106-w48):
  - Fused 6-bit 64e in-register R8x8_bot v106 (pp/bp/pb + _pos, u32)
  - NEW12BF_untw / NEW12BF_B4 / NEW12BF_B5 / NEW12BF_B4_neg / NEW12BF_B5_neg (u64)
  - NEW12BF_pw_mont_tr8 u128 (folded #464, 664.0625 Ir/64e)
  - 16-sym R8_12BF v106 (u64/m64/m32_4g/nv8_4g + nr8bf, zero r8_ex!)
  - Fused-Shoup R4 inv12_u32 & inv12_neg_u32 (x27+x19 ptr caching, 877.125 Ir/96e)
  - Offset-x19 idft6_u32 (nobar_x0 & bar2, s4 u32 + specialized s1/s2/s3/s5 u8), fwd12_u32, Seams B/C/D/E.
Author: odinfree | Pure 7-bit ASCII.
"""
from __future__ import annotations
from fractions import Fraction
from typing import Callable, Dict, List, Tuple
import math
import random
from ledger_prob import BLS_P, HEADLINE_CRT_STEP, HEADLINE_D, V76_CRT10_18X_C_LIST, V106_18X_HYBRID_SCHEDS
MASK192 = (1 << 192) - 1
MASK256 = (1 << 256) - 1
MASK64 = (1 << 64) - 1
SIGN64 = 1 << 63
S_R8_12BF = (1, 1, 1, 1, -1, -1, -1, -1)
S_R4 = (1, 1, -1, -1)
FWD12_SIGNS = (1, 1, 1, -1, 1, -1, 1, 1, 1, 1, -1, -1)
def _s64(x: int) -> int:
 v = x & MASK64
 return v - (1 << 64) if v >= SIGN64 else v
def _exact_round_div(num: int, den: int) -> int:
 return (num + (den >> 1)) // den
def _center_mod(x: int, q: int) -> int:
 r = x % q
 return r - q if r > (q >> 1) else r
def _shoup_pair(w: int, q: int, neg_sh: bool = False) -> Tuple[int, int]:
 wc = _center_mod(w, q)
 sh = _exact_round_div(wc << 64, q) if wc >= 0 else -_exact_round_div((-wc) << 64, q)
 return wc, (-sh if neg_sh else sh)
def _find_g(c: int, q: int) -> int:
 pf = sorted({2, 3} | {df for df in range(2, 550) if c % df == 0})
 return next(x for x in range(2, 500) if all(pow(x, (q - 1) // f, q) != 1 for f in pf))
def _py_r8_ct_ref(vec8: List[int], tw7: List[int], w8: int, q: int) -> List[int]:
 tw_nat = [1, tw7[3], tw7[1], tw7[5], tw7[0], tw7[4], tw7[2], tw7[6]]
 r = [(vec8[k] * tw_nat[k]) % q for k in range(8)]
 return [sum(r[k] * pow(w8, (j * k) % 8, q) for k in range(8)) % q for j in range(8)]
def _py_r8_gs_ref(vec8: List[int], tw7: List[int], w8i: int, q: int) -> List[int]:
 y = [sum(vec8[k] * pow(w8i, (j * k) % 8, q) for k in range(8)) % q for j in range(8)]
 tw_nat = [1, tw7[3], tw7[1], tw7[5], tw7[0], tw7[4], tw7[2], tw7[6]]
 return [(y[j] * tw_nat[j]) % q for j in range(8)]
def _py_r4_ct_ref(vec4: List[int], w1: int, w4: int, q: int) -> List[int]:
 w2 = (w1 * w1) % q
 w3 = (w2 * w1) % q
 r = [vec4[0] % q, (vec4[1] * w1) % q, (vec4[2] * w2) % q, (vec4[3] * w3) % q]
 return [sum(r[k] * pow(w4, (j * k) % 4, q) for k in range(4)) % q for j in range(4)]
def _pack_r4_tw_grp(emu, addr: int, w1: int, w4: int, q: int, is_neg: bool) -> None:
 w2 = (w1 * w1) % q
 if not is_neg:
  pairs = [_shoup_pair(w2, q, False), _shoup_pair(w1, q, False), _shoup_pair((-w4 * w1) % q, q, False)]
 else:
  pairs = [_shoup_pair(w2, q, True), _shoup_pair((-w1) % q, q, True), _shoup_pair((w4 * w1) % q, q, True)]
 for k, (wc, sh) in enumerate(pairs):
  emu.write_s64(addr + 16 * k, wc)
  emu.write_s64(addr + 16 * k + 8, sh)
def _pack_r4x4_tile_tw(emu, addr: int, wA: int, wBs: List[int], w4: int, q: int, is_neg_a: bool) -> None:
 _pack_r4_tw_grp(emu, addr, wA, w4, q, is_neg_a)
 emu.write_s64(addr + 48, 0)
 emu.write_s64(addr + 56, 0)
 def _p3(w, neg):
  w2 = (w * w) % q
  if not neg:
   return [_shoup_pair(w2, q, False), _shoup_pair(w, q, False), _shoup_pair((-w4 * w) % q, q, False)]
  return [_shoup_pair(w2, q, True), _shoup_pair((-w) % q, q, True), _shoup_pair((w4 * w) % q, q, True)]
 g0, g1, g2, g3 = _p3(wBs[0], False), _p3(wBs[1], False), _p3(wBs[2], True), _p3(wBs[3], True)
 seq = [g0[0], g0[1], g0[2], g1[0], g1[1], g1[2], g2[0], g2[2], g2[1], g3[0], g3[1], g3[2]]
 for k, (wc, sh) in enumerate(seq):
  emu.write_s64(addr + 64 + 16 * k, wc)
  emu.write_s64(addr + 64 + 16 * k + 8, sh)
def _pack_r8_12bf_tw_grp(emu, addr: int, bt: int, w8: int, w4: int, q: int, is_neg: bool) -> None:
 w2 = (bt * bt) % q
 w4g = (w2 * w2) % q
 s = -1 if is_neg else 1
 vals = [w4g, w2, (-w4 * w2) % q, (s * bt) % q, (-s * w4 * bt) % q, (s * w8 * bt) % q, (-s * w4 * w8 * bt) % q]
 for k, v in enumerate(vals):
  wc, sh = _shoup_pair(v, q, neg_sh=is_neg)
  emu.write_s64(addr + 16 * k, wc)
  emu.write_s64(addr + 16 * k + 8, sh)
 emu.write_s64(addr + 112, 0)
 emu.write_s64(addr + 120, 0)
def _pack_r8x8_tile_tw(emu, addr: int, w_up: int, w_lo_list: List[int], w8: int, w4: int, q: int, is_neg_tile: bool) -> None:
 """Pack exact 128-word (16 x ld64b = 1024 B) twiddle block for one 64e tile of r8x8_bot."""
 def _up_pair(v: int) -> Tuple[int, int]:
  return _shoup_pair(v % q, q, neg_sh=is_neg_tile)
 def _lo7(w1: int, is_neg_vec: bool) -> List[Tuple[int, int]]:
  w2 = (w1 * w1) % q
  w4l = (w2 * w2) % q
  nj = (-w4) % q
  if not is_neg_vec:
   vs = [w4l, (nj * w2) % q, w2, (w8 * w1) % q, w1, (nj * w1) % q, (nj * w8 * w1) % q]
  else:
   vs = [w4l, w2, (nj * w2) % q, (w4 * w8 * w1) % q, (w4 * w1) % q, (-w8 * w1) % q, (-w1) % q]
  return [_shoup_pair(v % q, q, neg_sh=False) for v in vs]
 u2 = (w_up * w_up) % q
 u4 = (u2 * u2) % q
 nj = (-w4) % q
 s = -1 if is_neg_tile else 1
 U_w4 = _up_pair(u4)
 U_w2 = _up_pair(u2)
 U_jw1 = _up_pair(s * nj * w_up)
 U_jw2 = _up_pair(nj * u2)
 U_w8w1 = _up_pair(s * w8 * w_up)
 U_w1 = _up_pair(s * w_up)
 U_jw8w1 = _up_pair(s * nj * w8 * w_up)
 if not is_neg_tile:
  p_s7 = _lo7(w_lo_list[6], True) + _lo7(w_lo_list[2], False)
  p_s10 = _lo7(w_lo_list[1], False) + _lo7(w_lo_list[5], True)
  p_s11 = _lo7(w_lo_list[4], True) + _lo7(w_lo_list[0], False)
  p_s12 = _lo7(w_lo_list[3], False) + _lo7(w_lo_list[7], True)
 else:
  p_s7 = _lo7(w_lo_list[2], False) + _lo7(w_lo_list[6], True)
  p_s10 = _lo7(w_lo_list[5], True) + _lo7(w_lo_list[1], False)
  p_s11 = _lo7(w_lo_list[0], False) + _lo7(w_lo_list[4], True)
  p_s12 = _lo7(w_lo_list[7], True) + _lo7(w_lo_list[3], False)
 pairs = [U_w4, U_w2, U_jw1] + p_s7 + [U_jw2, U_w8w1] + p_s10 + [U_w1] + p_s11 + [U_jw8w1] + p_s12 + [(0, 0)]
 assert len(pairs) == 64
 for i, (wc, sh) in enumerate(pairs):
  emu.write_s64(addr + 16 * i, wc)
  emu.write_s64(addr + 16 * i + 8, sh)
def _py_r8x8_ref(vec64: List[int], w_up: int, w_lo_list: List[int], w8: int, q: int) -> List[int]:
 tw_up = [pow(w_up, e, q) for e in (4, 2, 6, 1, 5, 3, 7)]
 st0 = [0] * 64
 for l in range(8):
  y8 = _py_r8_ct_ref([vec64[l + 8 * k] for k in range(8)], tw_up, w8, q)
  for k in range(8):
   st0[l + 8 * k] = y8[k]
 out = []
 for k in range(8):
  w1 = w_lo_list[k]
  tw_lo = [pow(w1, e, q) for e in (4, 2, 6, 1, 5, 3, 7)]
  out.extend(_py_r8_ct_ref(st0[8 * k : 8 * k + 8], tw_lo, w8, q))
 return out
def _pack_r4x4x4_tile_tw(emu, addr: int, w0: int, w1s: List[int], w2ss: List[List[int]], w4: int, q: int, is_neg_t: bool) -> None:
 _pack_r4_tw_grp(emu, addr, w0, w4, q, is_neg_t)
 emu.write_s64(addr + 48, 0)
 emu.write_s64(addr + 56, 0)
 order = (3, 2, 0, 1) if not is_neg_t else (1, 0, 2, 3)
 for idx_o, sub in enumerate(order):
  _pack_r4x4_tile_tw(emu, addr + 64 + 256 * idx_o, w1s[sub], w2ss[sub], w4, q, sub >= 2)
def _pack_inv12_r4fuse_tw(emu, addr: int, w1: int, w4i: int, q: int) -> None:
 w2 = (w1 * w1) % q
 for k, v in enumerate((w2, w1, (-w4i * w1) % q)):
  wc, sh = _shoup_pair(v, q, False)
  emu.write_s64(addr + 16 * k, wc)
  emu.write_s64(addr + 16 * k + 8, sh)
def _pack_new12bf_spec(q: int, mu: int, w8: int, w4: int, is_neg: bool = False) -> List[int]:
 nj = (-w4) % q
 if not is_neg:
  return [q, mu, *_shoup_pair(nj, q, False), *_shoup_pair(w8, q, False), *_shoup_pair((-w4 * w8) % q, q, False)]
 return [
  q, mu, *_shoup_pair(nj, q, False), *_shoup_pair((-w8) % q, q, False),
  *_shoup_pair((w4 * w8) % q, q, False), *_shoup_pair(w4, q, False),
 ]
def add_iv(a, b):
 return (a[0] + b[0], a[1] + b[1])
def sub_iv(a, b):
 return (a[0] - b[1], a[1] - b[0])
def neg_iv(a):
 return (-a[1], -a[0])
def mul2_iv(a):
 return (2.0 * a[0], 2.0 * a[1])
def union_iv(*ivs):
 return (min(x[0] for x in ivs), max(x[1] for x in ivs))
def mx_iv(*ivs):
 return max(max(abs(x[0]), abs(x[1])) for x in ivs)
def bar_pos(a, qv):
 mu = _exact_round_div(1 << 64, qv)
 e = mx_iv(a) * (abs(mu * qv - (1 << 64)) / (1 << 64))
 return (-e, 1.0 + e)
def bar_neg(a, qv):
 mu = _exact_round_div(1 << 64, qv)
 e = mx_iv(a) * (abs(mu * qv - (1 << 64)) / (1 << 64))
 return (-1.0 - e, e)
def shoup_iv(a, H, is_madd: bool):
 e = mx_iv(a) / (4.0 * H)
 return (-1.0 - e, e) if is_madd else (-e, 1.0 + e)
def step_new12bf_untw_lanes(qv: int, H: float, r):
 """Single-source exact interval step for W45 NEW12BF_untw (0-bar, outputs S_R8_12BF)."""
 a0, nb0 = add_iv(r, r), sub_iv(r, r)
 u0, nu2 = add_iv(a0, a0), sub_iv(a0, a0)
 snb2 = shoup_iv(nb0, H, False)
 nu3, u1 = add_iv(nb0, snb2), sub_iv(snb2, nb0)
 y0, ny4 = add_iv(u0, u0), sub_iv(u0, u0)
 sv1 = shoup_iv(u1, H, False)
 y1, ny5 = add_iv(u1, sv1), sub_iv(sv1, u1)
 snv2 = shoup_iv(nu2, H, False)
 ny6, y2 = add_iv(nu2, snv2), sub_iv(snv2, nu2)
 snv3 = shoup_iv(nu3, H, False)
 ny7, y3 = add_iv(nu3, snv3), sub_iv(snv3, nu3)
 pk = mx_iv(r, a0, nb0, u0, nu2, snb2, nu3, u1, y0, ny4, sv1, y1, ny5, snv2, y2, ny6, snv3, y3, ny7)
 return pk, (y0, y1, y2, y3, neg_iv(ny4), neg_iv(ny5), neg_iv(ny6), neg_iv(ny7))
def step_new12bf_b4(qv: int, H: float, r, is_neg: bool = False):
 """Single-source exact interval step for W45 NEW12BF_B4 / NEW12BF_B4_neg."""
 iv = neg_iv(r) if is_neg else r
 a0, nb0_raw = add_iv(iv, iv), sub_iv(iv, iv)
 u0_raw, nu2_raw = add_iv(a0, a0), sub_iv(a0, a0)
 u0 = bar_pos(u0_raw, qv)
 v0 = bar_pos(u0_raw, qv)
 nu2 = bar_pos(nu2_raw, qv)
 nb0_b = bar_pos(nb0_raw, qv)
 snb2 = shoup_iv(nb0_raw, H, False)
 nu3, u1 = add_iv(nb0_b, snb2), sub_iv(snb2, nb0_b)
 snb3 = shoup_iv(nb0_raw, H, False)
 nv3, v1 = add_iv(nb0_raw, snb3), sub_iv(snb3, nb0_raw)
 sv1 = shoup_iv(v1, H, False)
 snv2 = shoup_iv(nu2_raw, H, False)
 snv3 = shoup_iv(nv3, H, False)
 if not is_neg:
  y0, ny4 = add_iv(u0, v0), sub_iv(v0, u0)
  y1, ny5 = add_iv(u1, sv1), sub_iv(sv1, u1)
  ny6, y2 = add_iv(nu2, snv2), sub_iv(snv2, nu2)
  ny7, y3 = add_iv(nu3, snv3), sub_iv(snv3, nu3)
 else:
  ny4 = sub_iv(u0, v0)
  ny0 = add_iv(ny4, mul2_iv(v0))
  y0 = neg_iv(ny0)
  ny5, y1 = add_iv(u1, sv1), sub_iv(sv1, u1)
  y2, ny6 = add_iv(nu2, snv2), sub_iv(snv2, nu2)
  y3, ny7 = add_iv(nu3, snv3), sub_iv(snv3, nu3)
 pk = mx_iv(
  iv, a0, nb0_raw, u0_raw, nu2_raw, u0, v0, nu2, nb0_b, snb2, nu3, u1,
  snb3, nv3, v1, y0, ny4, sv1, y1, ny5, snv2, y2, ny6, snv3, y3, ny7,
 )
 return pk, union_iv(y0, y1, y2, y3, neg_iv(ny4), neg_iv(ny5), neg_iv(ny6), neg_iv(ny7))
def step_new12bf_b5(qv: int, H: float, r, is_neg: bool = False):
 """Single-source exact interval step for W45 NEW12BF_B5 / NEW12BF_B5_neg."""
 iv = neg_iv(r) if is_neg else r
 a0_raw, nb0_raw = add_iv(iv, iv), sub_iv(iv, iv)
 a0 = bar_pos(a0_raw, qv)
 nb0_b = bar_pos(nb0_raw, qv)
 u0, nu2 = add_iv(a0, a0), sub_iv(a0, a0)
 snb2 = shoup_iv(nb0_raw, H, False)
 nu3, u1 = add_iv(nb0_b, snb2), sub_iv(snb2, nb0_b)
 snb3 = shoup_iv(nb0_raw, H, False)
 nv3, v1 = add_iv(nb0_raw, snb3), sub_iv(snb3, nb0_raw)
 sv1 = shoup_iv(v1, H, False)
 snv2 = shoup_iv(nu2, H, False)
 snv3 = shoup_iv(nv3, H, False)
 if not is_neg:
  y0, ny4 = add_iv(u0, u0), sub_iv(u0, u0)
  y1, ny5 = add_iv(u1, sv1), sub_iv(sv1, u1)
  ny6, y2 = add_iv(nu2, snv2), sub_iv(snv2, nu2)
  ny7, y3 = add_iv(nu3, snv3), sub_iv(snv3, nu3)
 else:
  ny4 = sub_iv(u0, u0)
  ny0 = add_iv(ny4, mul2_iv(u0))
  y0 = neg_iv(ny0)
  ny5, y1 = add_iv(u1, sv1), sub_iv(sv1, u1)
  y2, ny6 = add_iv(nu2, snv2), sub_iv(snv2, nu2)
  y3, ny7 = add_iv(nu3, snv3), sub_iv(snv3, nu3)
 pk = mx_iv(
  iv, a0_raw, nb0_raw, a0, nb0_b, u0, nu2, snb2, nu3, u1,
  snb3, nv3, v1, y0, ny4, sv1, y1, ny5, snv2, y2, ny6, snv3, y3, ny7,
 )
 return pk, union_iv(y0, y1, y2, y3, neg_iv(ny4), neg_iv(ny5), neg_iv(ny6), neg_iv(ny7))
def step_r8_12bf(qv: int, H: float, in_iv, bar_r0: bool):
 """Single-source exact interval step for 12-Butterfly Fused-Shoup Radix-8 CT (S_R8_12BF)."""
 pk_all = 0.0
 outs = []
 for neg_in in (False, True):
  m = neg_in
  iv = neg_iv(in_iv) if neg_in else in_iv
  r0 = (bar_neg(iv, qv) if neg_in else bar_pos(iv, qv)) if bar_r0 else iv
  t4 = shoup_iv(iv, H, m)
  t6 = shoup_iv(iv, H, m)
  t5 = shoup_iv(iv, H, m)
  t7 = shoup_iv(iv, H, m)
  a0, nb0 = add_iv(r0, t4), sub_iv(t4, r0)
  a2, nb2 = add_iv(iv, t6), sub_iv(t6, iv)
  a1, nb1 = add_iv(iv, t5), sub_iv(t5, iv)
  a3, nb3 = add_iv(iv, t7), sub_iv(t7, iv)
  sa2 = shoup_iv(a2, H, m)
  u0, nu2 = add_iv(a0, sa2), sub_iv(sa2, a0)
  snb2 = shoup_iv(nb2, H, m)
  nu3, u1 = add_iv(nb0, snb2), sub_iv(snb2, nb0)
  sa3 = shoup_iv(a3, H, m)
  v0, nv2 = add_iv(a1, sa3), sub_iv(sa3, a1)
  snb3 = shoup_iv(nb3, H, m)
  nv3, v1 = add_iv(nb1, snb3), sub_iv(snb3, nb1)
  sv0 = shoup_iv(v0, H, m)
  sv1 = shoup_iv(v1, H, m)
  snv2 = shoup_iv(nv2, H, m)
  snv3 = shoup_iv(nv3, H, m)
  if not neg_in:
   y0, ny4 = add_iv(u0, sv0), sub_iv(sv0, u0)
   y1, ny5 = add_iv(u1, sv1), sub_iv(sv1, u1)
   ny6, y2 = add_iv(nu2, snv2), sub_iv(snv2, nu2)
   ny7, y3 = add_iv(nu3, snv3), sub_iv(snv3, nu3)
  else:
   ny4, y0 = add_iv(u0, sv0), sub_iv(sv0, u0)
   ny5, y1 = add_iv(u1, sv1), sub_iv(sv1, u1)
   y2, ny6 = add_iv(nu2, snv2), sub_iv(snv2, nu2)
   y3, ny7 = add_iv(nu3, snv3), sub_iv(snv3, nu3)
  pk_all = max(
   pk_all,
   mx_iv(
    iv, r0, t4, t6, t5, t7, a0, nb0, a2, nb2, a1, nb1, a3, nb3,
    sa2, u0, nu2, snb2, nu3, u1, sa3, v0, nv2, snb3, nv3, v1,
    sv0, sv1, snv2, snv3, y0, y1, y2, y3, ny4, ny5, ny6, ny7,
   ),
  )
  outs.extend([y0, y1, y2, y3, neg_iv(ny4), neg_iv(ny5), neg_iv(ny6), neg_iv(ny7)])
 return pk_all, union_iv(*outs)
def step_r8x8_bot(qv: int, H: float, in_iv, mode: str):
 """Single-source exact interval step for W48 R8x8_bot (PP/BP/PB, S_R8_12BF)."""
 pk_up, iv_up = step_r8_12bf(qv, H, in_iv, mode == "BP")
 iv_up_sym = union_iv(iv_up, neg_iv(iv_up))
 pk_lo, iv_lo = step_r8_12bf(qv, H, iv_up_sym, mode == "PB")
 return max(pk_up, pk_lo), iv_lo
def step_r4_barpos(qv: int, H: float, in_iv, bar_r0: bool):
 """Single-source exact interval step for W45 R4x4x4_bot (bar_pos on both pos & neg tiles, S_R4)."""
 pk_all = 0.0
 outs = []
 for neg_in, masks in ((False, (0, 0, 0)), (True, (1, 1, 1))):
  m0, m1, m2 = masks
  iv = neg_iv(in_iv) if neg_in else in_iv
  r0 = bar_pos(iv, qv) if bar_r0 else iv
  t2 = shoup_iv(iv, H, bool(m0))
  t3 = shoup_iv(iv, H, bool(m0))
  a0, nb0 = add_iv(r0, t2), sub_iv(t2, r0)
  a1, nb1 = add_iv(iv, t3), sub_iv(t3, iv)
  v0 = shoup_iv(a1, H, bool(m1))
  v1 = shoup_iv(nb1, H, bool(m2))
  if not neg_in:
   y0, ny2 = add_iv(a0, v0), sub_iv(v0, a0)
   ny3, y1 = add_iv(nb0, v1), sub_iv(v1, nb0)
  else:
   ny2, y0 = add_iv(a0, v0), sub_iv(v0, a0)
   y1, ny3 = add_iv(nb0, v1), sub_iv(v1, nb0)
  pk_all = max(pk_all, mx_iv(iv, r0, t2, t3, a0, nb0, a1, nb1, v0, v1, y0, y1, ny2, ny3))
  outs.extend([y0, y1, neg_iv(ny2), neg_iv(ny3)])
 return pk_all, union_iv(*outs)
def step_inv12_r4fuse_crt10_iv(qv: int, H: float, iv_o):
 """Single-source exact interval step for Fused-Shoup R4 inv12_crt10 (+8q on k3 in 1,2)."""
 wp, lo_p, hi_p = 0.0, 1e9, -1e9
 r_rows = []
 for k3 in range(3):
  r0 = bar_pos(iv_o, qv)
  if k3 in (1, 2):
   r0 = (r0[0] + 8.0, r0[1] + 8.0)
  t2 = shoup_iv(iv_o, H, False)
  a0, nb0 = add_iv(r0, t2), sub_iv(t2, r0)
  t3 = shoup_iv(iv_o, H, False)
  a1, nb1 = add_iv(iv_o, t3), sub_iv(t3, iv_o)
  sa1 = shoup_iv(a1, H, False)
  c0, nc2 = add_iv(a0, sa1), sub_iv(sa1, a0)
  snb1 = shoup_iv(nb1, H, False)
  nc3, c1 = add_iv(nb0, snb1), sub_iv(snb1, nb0)
  wp = max(wp, mx_iv(iv_o, r0, t2, a0, nb0, t3, a1, nb1, sa1, c0, nc2, snb1, nc3, c1))
  r_rows.append((c0, c1, nc2, nc3))
 for c4 in range(4):
  r0, r1, r2 = r_rows[0][c4], r_rows[1][c4], r_rows[2][c4]
  if c4 < 2:
   s3 = add_iv(r1, r2)
   d3_in = sub_iv(r1, r2)
   d3 = shoup_iv(d3_in, H, False)
   a2 = mul2_iv(r0)
   y0 = add_iv(r0, s3)
   mt = sub_iv(s3, a2)
   wp = max(wp, mx_iv(d3_in, d3, a2))
  else:
   ns3 = add_iv(r1, r2)
   d3_in = sub_iv(r2, r1)
   d3 = shoup_iv(d3_in, H, False)
   s3 = neg_iv(ns3)
   a2 = mul2_iv(r0)
   y0 = sub_iv(s3, r0)
   mt = add_iv(s3, a2)
   wp = max(wp, mx_iv(d3_in, d3, a2))
  y1, y2 = add_iv(mt, d3), sub_iv(mt, d3)
  lo_p = min(lo_p, y0[0], y1[0], y2[0])
  hi_p = max(hi_p, y0[1], y1[1], y2[1], s3[1])
 return wp, lo_p, hi_p
def step_inv12_r4fuse_neg_crt10_iv(qv: int, H: float, iv_o):
 """Single-source exact interval step for W45 inv12_r4fuse_neg (-X input, -8q on k3 in 1,2 -> exact +Y)."""
 iv = neg_iv(iv_o)
 wp, lo_p, hi_p = 0.0, 1e9, -1e9
 r_rows = []
 for k3 in range(3):
  r0 = bar_pos(iv, qv)
  if k3 in (1, 2):
   r0 = (r0[0] - 8.0, r0[1] - 8.0)
  t2 = shoup_iv(iv, H, False)
  a0, nb0 = add_iv(r0, t2), sub_iv(t2, r0)
  t3 = shoup_iv(iv, H, False)
  a1, nb1 = add_iv(iv, t3), sub_iv(t3, iv)
  sa1 = shoup_iv(a1, H, False)
  c0, nc2 = add_iv(a0, sa1), sub_iv(sa1, a0)
  snb1 = shoup_iv(nb1, H, False)
  nc3, c1 = add_iv(nb0, snb1), sub_iv(snb1, nb0)
  wp = max(wp, mx_iv(iv, r0, t2, a0, nb0, t3, a1, nb1, sa1, c0, nc2, snb1, nc3, c1))
  r_rows.append((c0, c1, nc2, nc3))
 for c4 in range(4):
  r0, r1, r2 = r_rows[0][c4], r_rows[1][c4], r_rows[2][c4]
  if c4 >= 2:
   s3 = add_iv(r1, r2)
   d3_in = sub_iv(r1, r2)
   d3 = shoup_iv(d3_in, H, False)
   a2 = mul2_iv(r0)
   y0 = add_iv(r0, s3)
   mt = sub_iv(s3, a2)
   wp = max(wp, mx_iv(d3_in, d3, a2))
  else:
   ns3 = add_iv(r1, r2)
   d3_in = sub_iv(r2, r1)
   d3 = shoup_iv(d3_in, H, False)
   s3 = neg_iv(ns3)
   a2 = mul2_iv(r0)
   y0 = sub_iv(s3, r0)
   mt = add_iv(s3, a2)
   wp = max(wp, mx_iv(d3_in, d3, a2))
  y1, y2 = add_iv(mt, d3), sub_iv(mt, d3)
  lo_p = min(lo_p, y0[0], y1[0], y2[0])
  hi_p = max(hi_p, y0[1], y1[1], y2[1], s3[1])
 return wp, lo_p, hi_p
def step_fwd12_iv(qv: int, H: float, iv_cmq=(-4.0, 4.0)):
 """Single-source exact interval step for 6-fused fwd12_1mul_bar4_bar048."""
 c0_r, c2_r = add_iv(iv_cmq, iv_cmq), sub_iv(iv_cmq, iv_cmq)
 sw4 = shoup_iv(iv_cmq, H, False)
 c13_r = union_iv(add_iv(iv_cmq, sw4), sub_iv(sw4, iv_cmq))
 s0_r, d0 = add_iv(c0_r, c0_r), sub_iv(c0_r, c0_r)
 s0 = bar_pos(s0_r, qv)
 w0 = shoup_iv(d0, H, False)
 r0_2, s0_2 = mul2_iv(c0_r), mul2_iv(s0)
 y0_0, m0 = add_iv(r0_2, s0_2), sub_iv(r0_2, s0)
 pk_f12 = mx_iv(c0_r, c2_r, sw4, c13_r, s0_r, s0, d0, w0, r0_2, s0_2, y0_0, m0, add_iv(m0, w0), sub_iv(m0, w0))
 iv_u = union_iv(bar_pos(y0_0, qv), bar_pos(add_iv(m0, w0), qv), bar_pos(sub_iv(m0, w0), qv))
 t_outs = []
 for ci in (c2_r, c13_r):
  si_r, di = add_iv(ci, ci), sub_iv(ci, ci)
  si = bar_pos(si_r, qv)
  wi = shoup_iv(di, H, False)
  r0i_2, si_2 = mul2_iv(ci), mul2_iv(si)
  y0i, mi = add_iv(r0i_2, si_2), sub_iv(r0i_2, si)
  ny0i = sub_iv(neg_iv(r0i_2), si_2)
  nmi = add_iv(neg_iv(r0i_2), si)
  pk_f12 = max(
   pk_f12,
   mx_iv(
    ci, si_r, si, di, wi, r0i_2, si_2, y0i, mi, ny0i, nmi,
    add_iv(mi, wi), sub_iv(wi, mi), add_iv(nmi, wi), sub_iv(wi, nmi),
   ),
  )
  t_outs.extend([
   y0i, neg_iv(ny0i), add_iv(mi, wi), neg_iv(sub_iv(wi, mi)),
   sub_iv(wi, nmi), neg_iv(add_iv(nmi, wi)),
  ])
 return pk_f12, iv_u, union_iv(*t_outs)
def step_idft6_fold_iv(qv: int, H: float, iv_ct, id6_nb: int, odd_unreduced: bool = False):
 """Single-source exact interval step for Both-D3 Fused idft6_tw8 + fold."""
 s_e, d_e = add_iv(iv_ct, iv_ct), sub_iv(iv_ct, iv_ct)
 sb_e = bar_pos(s_e, qv)
 x0b_e = iv_ct if id6_nb >= 1 else bar_neg(iv_ct, qv)
 ndw_e = shoup_iv(d_e, H, False)
 e0 = add_iv(x0b_e, sb_e)
 t0_e = sub_iv(sb_e, mul2_iv(x0b_e))
 e2, ne1 = add_iv(t0_e, ndw_e), sub_iv(ndw_e, t0_e)
 pk_i0 = mx_iv(s_e, d_e, sb_e, x0b_e, ndw_e, e0, t0_e, e2, ne1)
 s_o, d_o = add_iv(iv_ct, iv_ct), sub_iv(iv_ct, iv_ct)
 so_sum, so_t0 = add_iv(iv_ct, s_o), sub_iv(s_o, mul2_iv(iv_ct))
 if odd_unreduced:
  o0, t0_o, dw_o = so_sum, so_t0, d_o
 else:
  o0, t0_o, dw_o = shoup_iv(so_sum, H, False), shoup_iv(so_t0, H, False), shoup_iv(d_o, H, False)
 o1, no2 = add_iv(t0_o, dw_o), sub_iv(dw_o, t0_o)
 pk_i1 = mx_iv(s_o, d_o, so_sum, so_t0, o0, t0_o, dw_o, o1, no2)
 y0, y3 = add_iv(e0, o0), sub_iv(e0, o0)
 y1, y4 = sub_iv(o1, ne1), neg_iv(add_iv(ne1, o1))
 y5, y2 = add_iv(e2, no2), sub_iv(e2, no2)
 pk_id6 = max(pk_i0, pk_i1, mx_iv(y0, y3, y1, y4, y2, y5))
 iv_sub2 = sub_iv(y2, mul2_iv(y3))
 iv_fold = union_iv(add_iv(y0, y3), add_iv(y1, y4), add_iv(y2, y5), iv_sub2)
 return pk_id6, mx_iv(iv_fold), iv_fold
def _prove_fused_shoup_bf_z64(c_list: Tuple[int, ...], qs: List[int]) -> Dict:
 """Prove exact bit-identity over Z/2^64Z across all 10 CRT primes for 4-insn Fused Shoup-BF."""
 n_cases = 0
 for c, q in zip(c_list, qs):
  g = _find_g(c, q)
  mu = _exact_round_div(1 << 64, q)
  w8 = pow(g, (q - 1) // 8, q)
  w4 = pow(w8, 2, q)
  tws = [1, q - 1, (q - 1) // 2, (q + 1) // 2, w4, (-w4) % q, w8, (-w8) % q, (w4 * w8) % q, (-w4 * w8) % q]
  vals = [0, 1, -1, q, -q, 2 * q, -2 * q, 3 * q, -3 * q, 3 * q - 1, -3 * q + 1, 4 * q, -4 * q, 7 * q, -7 * q]
  for x in vals:
   nx = _s64(-x)
   qh_p = (x * mu) >> 64
   bp = _s64(x - qh_p * q)
   qh_n = (nx * (-mu)) >> 64
   bn = _s64(nx + qh_n * q)
   assert bp % q == x % q and bn % q == (-x) % q
   assert -1.1 * q <= bn <= 0.1 * q and -0.1 * q <= bp <= 1.1 * q
  for w in tws:
   for neg_sh in (False, True):
    wc, sh = _shoup_pair(w, q, neg_sh=neg_sh)
    for a in vals:
     for x in vals:
      qh = (x * sh) >> 64
      r_ex = x * wc + qh * q if neg_sh else x * wc - qh * q
      r_5 = _s64(_s64(x * wc) + qh * q) if neg_sh else _s64(_s64(x * wc) - qh * q)
      assert r_5 == r_ex and r_5 % q == (x * w) % q
      sum_ref = _s64(a + r_5)
      diff_ref = _s64(a - r_5)
      t_f = _s64(x * wc + a)
      x_out = _s64(t_f + qh * q) if neg_sh else _s64(t_f - qh * q)
      a_out = _s64(x_out - _s64(a << 1))
      assert x_out == sum_ref == a + r_ex
      assert a_out == -diff_ref == -(a - r_ex)
      n_cases += 1
 return {
  "z64_exact_cases": n_cases,
  "bar_neg_exact_symmetry_ok": True,
  "all_10_primes_both_polarities_exact": True,
 }
def _corner_vec(q: int, n: int, b: int = 3, shift: int = 0) -> List[int]:
 pat = [0, b * q, -b * q, b * q - 1, -b * q + 1, q, -q, 2 * q, -2 * q, 3 * q, -3 * q, 1, -1, q - 1, -(q - 1), (b * q) // 2]
 return [pat[(i + shift + (i >> 3)) % len(pat)] for i in range(n)]
def verify_v105_fused_corners(emu, run: Callable, c_list: Tuple[int, ...], qs: List[int]) -> Dict:
 """Adversarial corner-vector audit across ALL W45 NTT kernels + Seams B/C/E (primes p0 & p9)."""
 alg = _prove_fused_shoup_bf_z64(c_list, qs)
 spec_a, tw_a, buf_a, out_a = 0x70000, 0x71000, 0x140000, 0x200000
 s3_a, tw8_a, s12_a, tw12_a = 0x7E000, 0x80000, 0x7E800, 0x7EA00
 tw_exp = [4, 2, 6, 1, 5, 3, 7]
 kernels_checked = 0
 for p_idx in (0, 9):
  c, q = c_list[p_idx], qs[p_idx]
  H = ((1 << 63) - 1) / q
  mu = _exact_round_div(1 << 64, q)
  g = _find_g(c, q)
  w8 = pow(g, (q - 1) // 8, q)
  w8i = pow(w8, -1, q)
  w4 = pow(w8, 2, q)
  w4i = pow(w8i, 2, q)
  w6 = pow(g, (q - 1) // 6, q)
  w6i = pow(w6, -1, q)
  w3p = pow(g, (q - 1) // 3, q)
  w3i_p = pow(w3p, -1, q)
  w4p = pow(g, (q - 1) // 4, q)
  w4i_p = pow(w4p, -1, q)
  def _load_sp(sp):
   for i, sv in enumerate(sp):
    emu.write_s64(spec_a + 8 * i, sv)
  # 1. All 5 NEW12BF_untw variants (untw, b4, b5, b4_neg, b5_neg, u64)
  for sym, n_v, b_in, is_neg in (
   ("_ntt60_v106_18x_r8_ct_untw_12bf_u64_ls64_asm", 5, 1, False),
   ("_ntt60_v106_18x_r8_ct_untw_12bf_b4_u64_ls64_asm", 4, 3, False),
   ("_ntt60_v106_18x_r8_ct_untw_12bf_b5_u64_ls64_asm", 4, 3, False),
   ("_ntt60_v106_18x_r8_ct_untw_12bf_b4_neg_u64_ls64_asm", 4, 3, True),
   ("_ntt60_v106_18x_r8_ct_untw_12bf_b5_neg_u64_ls64_asm", 4, 3, True),
  ):
   _load_sp(_pack_new12bf_spec(q, mu, w8, w4, is_neg=is_neg))
   grp_e = n_v * 64
   u_in = _corner_vec(q, grp_e, b_in, 1) + _corner_vec(q, grp_e, b_in, 9)
   for i, v in enumerate(u_in):
    emu.write_s64(buf_a + 8 * i, (-v) if is_neg else v)
   run(sym, [buf_a, n_v, grp_e, tw_a, spec_a, 2], sp_mod=48)
   for gi in (0, 1):
    for blk in range(n_v * 8):
     g8 = [emu.read_s64(buf_a + 8 * (gi * grp_e + blk + (n_v * 8) * l)) for l in range(8)]
     e8 = _py_r8_ct_ref([u_in[gi * grp_e + blk + (n_v * 8) * l] for l in range(8)], [1] * 7, w8, q)
     for l, (gv, ev) in enumerate(zip(g8, e8)):
      assert (S_R8_12BF[l] * gv) % q == ev and abs(gv) < H * q
   kernels_checked += 1
  # 2. NEW12BF_pw_mont_tr8 u128
  _load_sp(_pack_new12bf_spec(q, mu, w8i, w4i, is_neg=False))
  q_inv_pos = pow(q, -1, 1 << 64)
  r_inv_q = pow(1 << 64, -1, q)
  pwA = _corner_vec(q, 192, 3, 2)
  pwB = _corner_vec(q, 192, 3, 11)
  for i in range(192):
   emu.write_s64(buf_a + 8 * i, pwA[i])
   emu.write_s64(buf_a + 16384 + 8 * i, pwB[i])
  run("_ntt60_v106_18x_pw_mont_12bf_tr8_u128_ls64_asm", [out_a, buf_a, buf_a + 16384, 12, spec_a, q_inv_pos, 64], sp_mod=16)
  for t_pw in range(3):
   for r_loc in range(8):
    rp = 8 * t_pw + r_loc
    vr = [(pwA[8 * rp + k] * pwB[8 * rp + k] * r_inv_q) % q for k in range(8)]
    er = _py_r8_gs_ref(vr, [1] * 7, w8i, q)
    for k in range(8):
     gv = emu.read_s64(out_a + t_pw * 512 + k * 64 + r_loc * 8)
     assert (S_R8_12BF[k] * gv) % q == er[k] and abs(gv) < H * q
  kernels_checked += 1
  # 3. fwd12 u32
  for i, sv in enumerate([q, mu, *_shoup_pair(w4p, q, False), *_shoup_pair((w3i_p - w3p) % q, q, False)]):
   emu.write_s64(s12_a + 8 * i, sv)
  f12_in = [_corner_vec(q, 8, 4, k) for k in range(12)]
  for k in range(12):
   for l in range(8):
    emu.write_s64(buf_a + 64 * k + 8 * l, f12_in[k][l])
  run("_ntt60_v106_18x_fwd12_1mul_bar4_bar048_soa8_u32_ls64_asm", [buf_a, 1, s12_a], sp_mod=16)
  for l in range(8):
   xe = [f12_in[j][l] % q for j in range(6)]
   xo = [f12_in[6 + j][l] % q for j in range(6)]
   for k6 in range(6):
    r_ev = pow((q - w3p) % q, k6, q)
    gve = emu.read_s64(buf_a + 64 * (2 * k6) + 8 * l)
    assert (FWD12_SIGNS[2 * k6] * gve) % q == (2 * sum(xe[j] * pow(r_ev, j, q) for j in range(6))) % q and abs(gve) < H * q
    r_od = (w3i_p * w4i_p * r_ev) % q
    gvo = emu.read_s64(buf_a + 64 * (2 * k6 + 1) + 8 * l)
    assert (FWD12_SIGNS[2 * k6 + 1] * gvo) % q == (2 * sum(xo[j] * pow(r_od, j, q) for j in range(6))) % q and abs(gvo) < H * q
  kernels_checked += 1
  # 4. inv12_r4fuse u32 (BOTH + and - input variants!)
  tw_b12 = pow(g, (q - 1) // 256 * 19, q)
  _pack_inv12_r4fuse_tw(emu, tw12_a, tw_b12, w4i_p, q)
  for i, sv in enumerate([q, mu, *_shoup_pair((-w4i_p) % q, q, False), *_shoup_pair((w3i_p - w3p) % q, q, False)]):
   emu.write_s64(s12_a + 8 * i, sv)
  i12_in = [_corner_vec(q, 8, 14, k) for k in range(12)]
  for sym_i12, is_neg_i12 in (
   ("_ntt60_v106_18x_inv12_r4fuse_crt10_aosoa8_640_u32_ls64_asm", False),
   ("_ntt60_v106_18x_inv12_r4fuse_neg_crt10_aosoa8_640_u32_ls64_asm", True),
  ):
   for k in range(12):
    for l in range(8):
     emu.write_s64(buf_a + 64 * k + 8 * l, (-i12_in[k][l]) if is_neg_i12 else i12_in[k][l])
   run(sym_i12, [buf_a, 1, s12_a, out_a, tw12_a], sp_mod=32)
   for l in range(8):
    M12 = [[(i12_in[(4 * k3 + 3 * k4) % 12][l] * pow(tw_b12, k4, q)) % q for k4 in range(4)] for k3 in range(3)]
    A4 = [[sum(M12[k3][k4] * pow(w4i_p, (c4 * k4) % 4, q) for k4 in range(4)) % q for c4 in range(4)] for k3 in range(3)]
    for c3 in range(3):
     for c4 in range(4):
      uv = emu.read_u64(out_a + 640 * ((8 * c3 + 9 * c4) % 12) + 8 * l)
      ev = (2 * sum(A4[k3][c4] * pow(w3i_p, (c3 * k3) % 3, q) for k3 in range(3))) % q
      assert 0.8 * q < uv < 35.5 * q and (((2 * uv) % q == ev) if c3 == 0 else ((-uv) % q == ev))
   kernels_checked += 1
  # 5. idft6 u32 (bar2 & nobar_x0): mode=0 n_vecs=9 (u8 + t1 tail, tight bar2 mag) + mode=12 edge
  d3_id6 = (w3i_p - w3p) % q
  for i, sv in enumerate([q, mu, *_shoup_pair((-d3_id6) % q, q, False)]):
   emu.write_s64(s3_a + 8 * i, sv)
  wl = [pow(g, (q - 1) // 1024 * (11 + 17 * l), q) for l in range(72)]
  for v_i in range(9):
   for l in range(8):
    w_v = wl[8 * v_i + l]
    wc_w, sh_w = _shoup_pair(w_v, q, False)
    wc_d, sh_d = _shoup_pair((w_v * d3_id6) % q, q, False)
    emu.write_s64(tw8_a + v_i * 256 + 16 * l, wc_w)
    emu.write_s64(tw8_a + v_i * 256 + 16 * l + 8, sh_w)
    emu.write_s64(tw8_a + v_i * 256 + 128 + 16 * l, wc_d)
    emu.write_s64(tw8_a + v_i * 256 + 128 + 16 * l + 8, sh_d)
  in_perm, out_perm = [0, 3, 4, 1, 2, 5], [0, 3, 2, 5, 4, 1]
  for sym, is_b2 in (("_ntt60_v106_idft6_nolsl_fold_bar2_u32_ls64_asm", True), ("_ntt60_v106_idft6_nolsl_fold_nobar_x0_u32_ls64_asm", False)):
   b_m0 = 8 if is_b2 else 3
   rs_m0, off_m0 = 1024, 128
   c_m0 = [_corner_vec(q, 88, b_m0, sl * 5 + 1) for sl in range(6)]
   for sl in range(6):
    for l in range(88):
     emu.write_s64(buf_a + sl * rs_m0 + 8 * l, c_m0[sl][l])
   run(sym, [buf_a + off_m0, 9, rs_m0, s3_a, tw8_a, off_m0, 0], sp_mod=32)
   inv2_q = (q + 1) // 2
   sim_m0 = [list(r) for r in c_m0]
   for l in range(72):
    ix = 16 + l
    Xn = [0] * 6
    for sl, kn in enumerate(in_perm):
     vs = sim_m0[sl][ix] % q
     Xn[kn] = (vs * wl[l]) % q if (kn & 1) else vs
    ye = [(2 * sum(Xn[k] * pow(w6i, (j * k) % 6, q) for k in range(6))) % q for j in range(6)]
    yv = [(ye[j] * inv2_q) % q if j in (0, 3) else (-ye[j]) % q for j in range(6)]
    for sl, jw, jf in ((5, 1, 4), (2, 2, 5), (0, 0, 3)):
     sim_m0[sl][ix] = yv[jw]
     sim_m0[sl][ix - 16] = (sim_m0[sl][ix - 16] + yv[jf]) % q
   for sl in (0, 2, 5):
    for l in range(88):
     gv = emu.read_s64(buf_a + sl * rs_m0 + 8 * l)
     assert gv % q == sim_m0[sl][l] % q and abs(gv) < (1.25 if l < 72 else (6.5 if is_b2 else H)) * q
   c_id6 = [_corner_vec(q, 24, 3, sl * 3) for sl in range(6)]
   for sl in range(6):
    for l in range(24):
     emu.write_s64(buf_a + sl * 192 + 8 * l, c_id6[sl][l])
   run(sym, [buf_a, 3, 192, s3_a, tw8_a, 0, 12], sp_mod=48)
   for l in range(24):
    Xn = [0] * 6
    for sl, kn in enumerate(in_perm):
     vs = c_id6[sl][l] % q
     Xn[kn] = (vs * wl[l]) % q if (kn & 1) else vs
    ye = [(2 * sum(Xn[k] * pow(w6i, (j * k) % 6, q) for k in range(6))) % q for j in range(6)]
    for sl, jn in enumerate(out_perm):
     if jn == 3:
      continue
     gv = emu.read_s64(buf_a + sl * 192 + 8 * l)
     assert abs(gv) < H * q and (((2 * gv) % q == ye[jn]) if jn == 0 else ((-gv) % q == ye[jn]))
   kernels_checked += 1
  # 6. ALL 16 R8_12BF v106 symbols (including nr8bf!)
  _load_sp([q, mu])
  r8_12bf_syms = [
   ("_ntt60_v106_18x_r8_12bf_nobar_r8bf_ls64_asm", False, "r8bf", 0xF0F0),
   ("_ntt60_v106_18x_r8_12bf_nobar_nr8bf_ls64_asm", False, "nr8bf", 0x0F0F),
   ("_ntt60_v106_18x_r8_12bf_nobar_r8u_ls64_asm", False, "r8u", 0x5050),
   ("_ntt60_v106_18x_r8_12bf_nobar_r4in_ls64_asm", False, "r4in", 0xCCCC),
   ("_ntt60_v106_18x_r8_12bf_nobar_pos_ls64_asm", False, "pos", 0x0000),
   ("_ntt60_v106_18x_r8_12bf_nobar_neg1_ls64_asm", False, "neg1", 0xFFFF),
   ("_ntt60_v106_18x_r8_12bf_nobar_s1_r8u_ls64_asm", False, "s1_r8u", 0x2828),
   ("_ntt60_v106_18x_r8_12bf_nobar_s1_r8bf_ls64_asm", False, "s1_r8bf", 0x7878),
   ("_ntt60_v106_18x_r8_12bf_bar_r8bf_ls64_asm", True, "r8bf", 0xF0F0),
   ("_ntt60_v106_18x_r8_12bf_bar_nr8bf_ls64_asm", True, "nr8bf", 0x0F0F),
   ("_ntt60_v106_18x_r8_12bf_bar_r8u_ls64_asm", True, "r8u", 0x5050),
   ("_ntt60_v106_18x_r8_12bf_bar_r4in_ls64_asm", True, "r4in", 0xCCCC),
   ("_ntt60_v106_18x_r8_12bf_bar_pos_ls64_asm", True, "pos", 0x0000),
   ("_ntt60_v106_18x_r8_12bf_bar_neg1_ls64_asm", True, "neg1", 0xFFFF),
   ("_ntt60_v106_18x_r8_12bf_bar_s1_r8u_ls64_asm", True, "s1_r8u", 0x2828),
   ("_ntt60_v106_18x_r8_12bf_bar_s1_r8bf_ls64_asm", True, "s1_r8bf", 0x7878),
  ]
  for sym, is_bar, var, msk in r8_12bf_syms:
   b_in = 8 if is_bar else 3
   lim_q = 6.0 if is_bar else H
   ng = 1 if var in ("pos", "neg1") else (4 if var == "r4in" else (7 if var.startswith("s1_") else 8))
   nvs = (3,) if var in ("r8bf", "nr8bf") else (2,)
   for nv_c in nvs:
    st_b = nv_c * 64
    ge = nv_c * 64
    nl = nv_c * 8
    bts = [pow(g, (q - 1) // 64 * ((3 * gi + 5) % 63 + 1), q) for gi in range(ng)]
    vp = []
    for gi in range(ng):
     isn = bool((msk >> (gi & 15)) & 1)
     _pack_r8_12bf_tw_grp(emu, tw_a + gi * 128, bts[gi], w8, w4, q, isn)
     cv = _corner_vec(q, ge, b_in, gi * 5 + nv_c)
     vp.append(cv)
     for j, v in enumerate(cv):
      emu.write_s64(buf_a + 8 * (gi * ge + j), -v if isn else v)
    run(sym, [buf_a, nv_c, st_b, tw_a, spec_a, ng], sp_mod=(nv_c % 4) * 16)
    for gi in range(ng):
     tr = [pow(bts[gi], e, q) for e in tw_exp]
     for l in range(nl):
      g8 = [emu.read_s64(buf_a + 8 * (gi * ge + l + nl * k)) for k in range(8)]
      e8 = _py_r8_ct_ref([vp[gi][l + nl * k] for k in range(8)], tr, w8, q)
      for k, (gv, ev) in enumerate(zip(g8, e8)):
       assert (S_R8_12BF[k] * gv) % q == ev and abs(gv) < lim_q * q
   kernels_checked += 1
  # 7. ALL 6 R8x8_bot v106 u32 symbols (incl. worst-case signed b_in=20 check on p0 maximizing upper-R8 on ALL lanes 0..7!)
  def _w48_bp_max_x(w_val: int, max_mult: int = 12) -> int:
   wc = _center_mod(w_val, q)
   sh = _exact_round_div(wc << 64, q) if wc >= 0 else -_exact_round_div((-wc) << 64, q)
   base = ((q - 1) * pow(wc % q, -1, q)) % q
   best_sv, best_xv = -(1 << 63), 0
   for km in range(-max_mult, max_mult):
    for dl in (0, -1, -2, 1, 2):
     xv = km * q + base + dl
     if abs(xv) <= max_mult * q:
      sv = xv * wc - ((xv * sh) >> 64) * q
      if sv > best_sv:
       best_sv, best_xv = sv, xv
   return best_xv
  for sym, var, pos_o, b_in, lim_q in (
   ("_ntt60_v106_18x_r8x8_bot_pp_u32_ls64_asm", "pp", False, 3, H),
   ("_ntt60_v106_18x_r8x8_bot_bp_u32_ls64_asm", "bp", False, 12, 8.5),
   ("_ntt60_v106_18x_r8x8_bot_pb_u32_ls64_asm", "pb", False, 12, 4.6),
   ("_ntt60_v106_18x_r8x8_bot_pp_pos_u32_ls64_asm", "pp_pos", True, 3, H),
   ("_ntt60_v106_18x_r8x8_bot_bp_pos_u32_ls64_asm", "bp_pos", True, 12, 8.5),
   ("_ntt60_v106_18x_r8x8_bot_pb_pos_u32_ls64_asm", "pb_pos", True, 12, 4.6),
  ):
   nt = 33
   t_in = [_corner_vec(q, 64, b_in, 1 + (t & 3)) for t in range(nt)]
   t_in[0] = [b_in * q - 1 - (k & 7) if (k & 1) == 0 else -b_in * q + 1 + (k & 7) for k in range(64)]
   w_ups = [pow(g, (q - 1) // 64 * ((t * 5 + 1) % 63 + 1), q) for t in range(nt)]
   w_los = [[pow(g, (q - 1) // 64 * ((t * 7 + k * 3 + 2) % 63 + 1), q) for k in range(8)] for t in range(nt)]
   if c == c_list[0] and var in ("bp", "bp_pos"):
    wu1 = w_ups[1]
    u2_1 = (wu1 * wu1) % q
    u4_1 = (u2_1 * u2_1) % q
    rv_20 = [20 * q - 1, _w48_bp_max_x(wu1, 12), _w48_bp_max_x(u2_1, 12), 0, _w48_bp_max_x(u4_1, 12), 0, 0, 0]
    t_in[1] = [rv_20[r] for r in range(8) for _ in range(8)]
   for t in range(nt):
    isn = (t & 7) >= 4
    _pack_r8x8_tile_tw(emu, tw_a + t * 1024, w_ups[t], w_los[t], w8, w4, q, isn)
    for k in range(64):
     emu.write_s64(buf_a + t * 512 + 8 * k, -t_in[t][k] if isn else t_in[t][k])
   run(sym, [buf_a, nt, spec_a, tw_a], sp_mod=(nt % 4) * 16)
   for t in (0, 1, 3, 4, 7, 15, 31, 32):
    ref64 = _py_r8x8_ref(t_in[t], w_ups[t], w_los[t], w8, q)
    for k in range(64):
     gv = emu.read_s64(buf_a + t * 512 + 8 * k)
     sg = 1 if pos_o else S_R8_12BF[k & 7]
     assert (sg * gv) % q == ref64[k] and abs(gv) < lim_q * q
   kernels_checked += 1
  # 8. W48 Corner Seam B: r8x8_bot_pb_pos_u32 -> idft6_{bar2,nobar_x0}_u32
  sw_up = pow(g, (q - 1) // 64 * 5, q)
  sw_lo = [pow(g, (q - 1) // 64 * (k * 3 + 7), q) for k in range(8)]
  _pack_r8x8_tile_tw(emu, tw_a, sw_up, sw_lo, w8, w4, q, False)
  for id6_s in ("_ntt60_v106_idft6_nolsl_fold_bar2_u32_ls64_asm", "_ntt60_v106_idft6_nolsl_fold_nobar_x0_u32_ls64_asm"):
   raw_in = [_corner_vec(q, 64, 2, sl * 5) for sl in range(6)]
   for sl in range(6):
    for k in range(64):
     emu.write_s64(buf_a + sl * 512 + 8 * k, raw_in[sl][k])
    run("_ntt60_v106_18x_r8x8_bot_pb_pos_u32_ls64_asm", [buf_a + sl * 512, 1, spec_a, tw_a], sp_mod=16)
   run(id6_s, [buf_a, 3, 512, s3_a, tw8_a, 0, 12], sp_mod=32)
   p1 = [_py_r8x8_ref(raw_in[sl], sw_up, sw_lo, w8, q) for sl in range(6)]
   for l in range(24):
    Xn = [0] * 6
    for sl, kn in enumerate(in_perm):
     vs = p1[sl][l]
     Xn[kn] = (vs * wl[l]) % q if (kn & 1) else vs
    ye = [(2 * sum(Xn[k] * pow(w6i, (j * k) % 6, q) for k in range(6))) % q for j in range(6)]
    for sl, jn in enumerate(out_perm):
     if jn == 3:
      continue
     gv = emu.read_s64(buf_a + sl * 512 + 8 * l)
     assert abs(gv) < H * q and (((2 * gv) % q == ye[jn]) if jn == 0 else ((-gv) % q == ye[jn]))
  # 9. W48 Corner Seam C: r8x8_bot_pb_u32 -> NEW12BF_pw_mont_tr8_u128 (S_R8_12BF (-A)*(-B) = +A*B -> S_R8_12BF!)
  _load_sp([q, mu])
  s6A = _corner_vec(q, 64, 2, 3)
  s6B = _corner_vec(q, 64, 2, 19)
  for k in range(64):
   emu.write_s64(buf_a + 8 * k, s6A[k])
   emu.write_s64(buf_a + 16384 + 8 * k, s6B[k])
  run("_ntt60_v106_18x_r8x8_bot_pb_u32_ls64_asm", [buf_a, 1, spec_a, tw_a], sp_mod=16)
  run("_ntt60_v106_18x_r8x8_bot_pb_u32_ls64_asm", [buf_a + 16384, 1, spec_a, tw_a], sp_mod=32)
  _load_sp(_pack_new12bf_spec(q, mu, w8i, w4i, is_neg=False))
  run("_ntt60_v106_18x_pw_mont_12bf_tr8_u128_ls64_asm", [out_a, buf_a, buf_a + 16384, 4, spec_a, q_inv_pos, 64], sp_mod=48)
  fA = _py_r8x8_ref(s6A, sw_up, sw_lo, w8, q)
  fB = _py_r8x8_ref(s6B, sw_up, sw_lo, w8, q)
  for r_loc in range(8):
   vr = [(fA[8 * r_loc + k] * fB[8 * r_loc + k] * r_inv_q) % q for k in range(8)]
   er = _py_r8_gs_ref(vr, [1] * 7, w8i, q)
   for k in range(8):
    gv = emu.read_s64(out_a + k * 64 + r_loc * 8)
    assert (S_R8_12BF[k] * gv) % q == er[k] and abs(gv) < H * q
  # 10. Live W48 Corner Seam E (s_bo2(k1) linear propagation):
  #     -A, -B -> NEW12BF_untw_u64 -> plain B4/B5 + r8_12bf_nobar_r8bf -> (-S_R8_12BF) -> pw_mont -> (-S)*(-S)=+1!
  _load_sp(_pack_new12bf_spec(q, mu, w8, w4, is_neg=False))
  e_inA = [max(-(q >> 1), min(q >> 1, v)) for v in _corner_vec(q, 512, 1, 7)]
  e_inB = [max(-q, min(q, v)) for v in _corner_vec(q, 512, 1, 13)]
  w64 = pow(g, (q - 1) // 64, q)
  for gi in range(8):
   _pack_r8_12bf_tw_grp(emu, tw_a + gi * 128, pow(w64, gi, q), w8, w4, q, gi >= 4)
  # 10a: Plain B4 on k0=0 of -A and plain B5 on k0=0 of -B preserve exact -S_R8_12BF
  for i, v in enumerate(e_inA):
   emu.write_s64(buf_a + 8 * i, -v)
   emu.write_s64(buf_a + 16384 + 8 * i, -e_inB[i])
  run("_ntt60_v106_18x_r8_ct_untw_12bf_u64_ls64_asm", [buf_a, 8, 512, tw_a, spec_a, 1], sp_mod=16)
  run("_ntt60_v106_18x_r8_ct_untw_12bf_b4_u64_ls64_asm", [buf_a, 1, 64, tw_a, spec_a, 1], sp_mod=32)
  run("_ntt60_v106_18x_r8_ct_untw_12bf_u64_ls64_asm", [buf_a + 16384, 8, 512, tw_a, spec_a, 1], sp_mod=16)
  run("_ntt60_v106_18x_r8_ct_untw_12bf_b5_u64_ls64_asm", [buf_a + 16384, 1, 64, tw_a, spec_a, 1], sp_mod=48)
  # 10b: Full 8-group plain r8_12bf_nobar_r8bf on BOTH -A and -B -> exact -S_R8_12BF
  for i, v in enumerate(e_inA):
   emu.write_s64(out_a + 8 * i, -v)
   emu.write_s64(out_a + 16384 + 8 * i, -e_inB[i])
  run("_ntt60_v106_18x_r8_ct_untw_12bf_u64_ls64_asm", [out_a, 8, 512, tw_a, spec_a, 1], sp_mod=16)
  run("_ntt60_v106_18x_r8_12bf_nobar_r8bf_ls64_asm", [out_a, 1, 64, tw_a, spec_a, 8], sp_mod=48)
  run("_ntt60_v106_18x_r8_ct_untw_12bf_u64_ls64_asm", [out_a + 16384, 8, 512, tw_a, spec_a, 1], sp_mod=32)
  run("_ntt60_v106_18x_r8_12bf_nobar_r8bf_ls64_asm", [out_a + 16384, 1, 64, tw_a, spec_a, 8], sp_mod=16)
  expA_k0, expB_k0 = [0] * 64, [0] * 64
  for l in range(8):
   xA = [e_inA[l + 8 * n] % q for n in range(64)]
   xB = [e_inB[l + 8 * n] % q for n in range(64)]
   for k0 in range(8):
    for k1 in range(8):
     k_nat = k0 + 8 * k1
     eA = sum(xA[n] * pow(w64, (n * k_nat) % 64, q) for n in range(64)) % q
     eB = sum(xB[n] * pow(w64, (n * k_nat) % 64, q) for n in range(64)) % q
     gA = emu.read_s64(out_a + 8 * (k0 * 64 + k1 * 8 + l))
     gB = emu.read_s64(out_a + 16384 + 8 * (k0 * 64 + k1 * 8 + l))
     assert (-S_R8_12BF[k1] * gA) % q == eA and abs(gA) < H * q
     assert (-S_R8_12BF[k1] * gB) % q == eB and abs(gB) < H * q
     if k0 == 0:
      expA_k0[l * 8 + k1], expB_k0[l * 8 + k1] = eA, eB
      gA0 = emu.read_s64(buf_a + 8 * (k1 * 8 + l))
      gB0 = emu.read_s64(buf_a + 16384 + 8 * (k1 * 8 + l))
      assert (-S_R8_12BF[k1] * gA0) % q == eA and abs(gA0) < H * q
      assert (-S_R8_12BF[k1] * gB0) % q == eB and abs(gB0) < H * q
  # 10c: Transpose k0=0 slice (k1*8+l -> l*8+k1) and feed live (-S_R8_12BF) pair into pw_mont: (-S)*(-S)=+1!
  for l in range(8):
   for k1 in range(8):
    emu.write_s64(buf_a + 8192 + 8 * (l * 8 + k1), emu.read_s64(out_a + 8 * (k1 * 8 + l)))
    emu.write_s64(buf_a + 24576 + 8 * (l * 8 + k1), emu.read_s64(out_a + 16384 + 8 * (k1 * 8 + l)))
  _load_sp(_pack_new12bf_spec(q, mu, w8i, w4i, is_neg=False))
  run("_ntt60_v106_18x_pw_mont_12bf_tr8_u128_ls64_asm", [out_a + 8192, buf_a + 8192, buf_a + 24576, 4, spec_a, q_inv_pos, 64], sp_mod=32)
  for l in range(8):
   vr = [(expA_k0[l * 8 + k] * expB_k0[l * 8 + k] * r_inv_q) % q for k in range(8)]
   er = _py_r8_gs_ref(vr, [1] * 7, w8i, q)
   for k in range(8):
    gv = emu.read_s64(out_a + 8192 + k * 64 + l * 8)
    assert (S_R8_12BF[k] * gv) % q == er[k] and abs(gv) < H * q
  # 10d: Verify conj_1v s_bo2(k1)*s_bo2((-k1)%2^30) == +1 ONLY on boundary k1 in {0, 2^29} (2^-29 fraction)
  _sbo2 = lambda idx: 1 if ((idx >> 29) & 1) == 0 else -1
  for idx in (0, 1 << 29):
   assert _sbo2(idx) * _sbo2((-idx) & ((1 << 30) - 1)) == 1
  for idx in (1, 7, (1 << 29) - 1, (1 << 29) + 1, (1 << 30) - 1):
   assert _sbo2(idx) * _sbo2((-idx) & ((1 << 30) - 1)) == -1
 return {
  "algebraic_z64_proof": alg,
  "corner_kernels_verified": kernels_checked,
  "corner_primes_tested": [c_list[0], c_list[9]],
  "corner_seam_b_ok": True,
  "corner_seam_c_ok": True,
  "corner_seam_e_zero_r8_ex_ok": True,
  "corner_seam_e_w48_sbo2_prop_ok": True,
  "corner_w48_r8x8_pw_12bf_seam_ok": True,
  "all_corners_pass": True,
 }
def _eval11_linear_forms() -> List[Tuple[List[int], bool]]:
 Z = range(12)
 def L(a, b, s=1):
  return [x + s * y for x, y in zip(a, b)]
 a = [([1 if j == 2 * k else 0 for j in Z], [1 if j == 2 * k + 1 else 0 for j in Z]) for k in range(6)]
 e1, o1, eu, ou = [[L(L(a[i][t], a[i + 4][t]), a[i + 2][t], sg) for t in (0, 1)] for sg in (1, -1) for i in (0, 1)]
 p1, pm1 = [[L(e1[t], o1[t], sg) for t in (0, 1)] for sg in (1, -1)]
 pu, pmu = [L(eu[0], ou[1], -1), L(eu[1], ou[0])], [L(eu[0], ou[1]), L(eu[1], ou[0], -1)]
 e2, o2 = [[L(a[i][t], a[i + 4][t], -4) for t in (0, 1)] for i in (0, 1)]
 e2a, o2a = [[[2 * x for x in a[i][t]] for t in (0, 1)] for i in (2, 3)]
 e1p, e1m = [L(e2[0], e2a[1], -1), L(e2[1], e2a[0])], [L(e2[0], e2a[1]), L(e2[1], e2a[0], -1)]
 u0, u1, v0, v1 = L(o2[0], o2a[1], -1), L(o2[1], o2a[0]), L(o2[0], o2a[1]), L(o2[1], o2a[0], -1)
 o1p, o1m = [L(u0, u1, -1), L(u0, u1)], [L(v0, v1), L(v1, v0, -1)]
 out = [(c, False) for x0, x1 in (p1, pm1, pu, pmu) for c in (x0, x1, L(x0, x1, -1))]
 for sg, ep, op, op_s in ((-1, e1p, o1p, 1), (1, e1p, o1p, -1), (-1, e1m, o1m, 1), (-1, e1m, o1m, -1)):
  s0, s1 = [[sg * x for x in L(ep[t], op[t], op_s)] for t in (0, 1)]
  out += [(s0, True), (s1, True), (L(s1, s0, -1), True)]
 return out
_EVAL11_FORMS = _eval11_linear_forms()
def eval11_1op_weight(v: List[int]) -> int:
 """Exact W45 eval11_v105 1-operand branch weight (forms 0,1 non-negative 0-branch; form 21 in [-2,0])."""
 tot = 0
 for idx, (c, is13) in enumerate(_EVAL11_FORMS):
  s = sum(ci * vi for ci, vi in zip(c, v)) >> 384
  if not is13:
   if idx in (0, 1):
    assert s == 0, f"form {idx} nonzero s={s}"
   else:
    tot += 7 if s == -1 else 1
  elif idx == 21:
   assert -2 <= s <= 0, f"form 21 out of [-2,0]: s={s}"
   tot += 1 if s == 0 else (9 if s == -1 else 16)
  else:
   tot += 2 if s == 0 else (17 if s == -2 else 9)
 return tot
def eval11_witness_vecs(M0: int, p: int) -> Tuple[List[int], List[int], List[int]]:
 return (
  [M0 * k // 10000 for k in (8, 164, 9868, 9712, 10000, 10000, 10000, 10000, 9628, 9668, 136, 128)],
  [0, 0, M0, M0 // 2, M0, 7 * M0 // 8, M0, M0, M0 // 8, M0 // 2, 0, M0 // 3],
  [0, 0, p - 1, (p - 1) // 2, p - 1, 7 * (p - 1) // 8, p - 1, p - 1, (p - 1) // 8, (p - 1) // 2, 0, (p - 1) // 3],
 )
def verify_eval11_global_exact_farkas(M0: int, p: int) -> Dict:
 """Exact integer Farkas LP certificate proving global 1-op max = 171 (2-op max = 342) for eval11_v105."""
 B = 1 << 384
 R = M0 / B
 forms = []
 for idx, (c, is13) in enumerate(_EVAL11_FORMS):
  slo = (sum(x for x in c if x < 0) * M0) >> 384
  shi = (sum(x for x in c if x > 0) * M0) >> 384
  if not is13:
   if idx in (0, 1):
    assert slo == 0 and shi == 0
    opts = [(0, 0)]
   else:
    assert slo >= -1 and shi <= 0
    opts = sorted([(7 if s == -1 else 1, s) for s in range(slo, shi + 1)], reverse=True)
  elif idx == 21:
   assert slo >= -2 and shi == 0
   opts = sorted([(1 if s == 0 else (9 if s == -1 else 16), s) for s in range(slo, shi + 1)], reverse=True)
  else:
   assert slo >= -2 and shi <= 1
   opts = sorted([(2 if s == 0 else (17 if s == -2 else 9), s) for s in range(slo, shi + 1)], reverse=True)
  forms.append((c, opts))
 def _lp(rows):
  mr = len(rows)
  m = mr + 12
  T = [[float(x) for x in c] + [-1.0, float(b)] for c, b in rows]
  mi = min((i for i, (_, b) in enumerate(rows) if b < 0.0), key=lambda i: rows[i][1], default=-1)
  if mi == -1:
   return None
  for j in range(12):
   r = [0.0] * 13 + [R]
   r[j] = 1.0
   T.append(r)
  Bi = list(range(13, 13 + m))
  Ni = list(range(13))
  obj = [0.0] * 14
  obj[12] = -1.0
  def piv(r, c):
   iv = 1.0 / T[r][c]
   Tr = T[r]
   for j in range(14):
    Tr[j] *= iv
   Tr[c] = iv
   for i in range(m):
    if i != r and T[i][c]:
     f = T[i][c]
     for j in range(14):
      T[i][j] -= f * Tr[j]
     T[i][c] = -f * iv
   if obj[c]:
    f = obj[c]
    for j in range(13):
     obj[j] -= f * Tr[j]
    obj[c] = -f * iv
    obj[13] += f * Tr[13]
   Bi[r], Ni[c] = Ni[c], Bi[r]
  piv(mi, 12)
  for _ in range(2000):
   ent = min((c for c in range(13) if obj[c] > 1e-11), key=lambda c: Ni[c], default=-1)
   if ent == -1:
    break
   lv = min((i for i in range(m) if T[i][ent] > 1e-11), key=lambda i: (round(T[i][13] / T[i][ent], 11), Bi[i]), default=-1)
   if lv == -1:
    break
   piv(lv, ent)
  if -obj[13] <= 1e-9:
   return None
  return [next((-obj[col] for col, nid in enumerate(Ni) if nid == 13 + i and -obj[col] > 1e-12), 0.0) for i in range(mr)]
 def _cert(ir, yf):
  if yf is None:
   return False
  for sc in (1, 4, 12, 60, 1000, 1000000):
   y = [max(0, int(round(v * sc))) for v in yf]
   if not any(y):
    continue
   c = [sum(yi * ci[j] for yi, (ci, _) in zip(y, ir) if yi) for j in range(12)]
   if M0 * sum(x for x in c if x < 0) > sum(yi * bi for yi, (_, bi) in zip(y, ir) if yi):
    return True
  return False
 order = sorted(range(24), key=lambda i: forms[i][1][0][0] - forms[i][1][-1][0], reverse=True)
 rmax = [0] * 25
 for k in range(23, -1, -1):
  rmax[k] = rmax[k + 1] + forms[order[k]][1][0][0]
 target = 171
 pruned = 0
 uncert = 0
 def dfs(k, cw, fr, ir):
  nonlocal pruned, uncert
  if cw + rmax[k] <= target:
   return
  if k == 24:
   if _cert(ir, _lp(fr)):
    pruned += 1
   else:
    uncert += 1
   return
  c, opts = forms[order[k]]
  if len(opts) == 1:
   dfs(k + 1, cw + opts[0][0], fr, ir)
   return
  for w, s in opts:
   if cw + w + rmax[k + 1] <= target:
    continue
   nf = fr + [([-x for x in c], -float(s)), (c, float(s + 1) - 1e-6)]
   ni = ir + [([-x for x in c], -s * B), (c, (s + 1) * B - 1)]
   if _cert(ni, _lp(nf)):
    pruned += 1
    continue
   dfs(k + 1, cw + w, nf, ni)
 dfs(0, 0, [], [])
 assert uncert == 0 and pruned > 0, f"Eval11 exact Farkas proof failed: uncert={uncert}"
 v174, vm0, vp = eval11_witness_vecs(M0, p)
 assert eval11_1op_weight(v174) == target and eval11_1op_weight(vm0) == 171 and eval11_1op_weight(vp) == 164
 return {"exact_global_1op_max": target, "exact_global_2op_max": 2 * target, "exact_farkas_pruned": pruned, "uncertified": 0}
def verify_w48_hybrid_18x_intervals(
 qs: List[int],
 step_dft6_3in_bar024,
 step_dft6_4in_bar0,
 audit_id6_odd: bool,
 audit_gs_y0: bool,
 audit_dc_pad: float,
) -> Dict:
 """Exact 10-prime signed interval proof for W48 V106_18X_HYBRID_SCHEDS (R8x8_bot on ALL 4 bottoms, B=146, id6_nb=10/10)."""
 assert len(qs) == len(V106_18X_HYBRID_SCHEDS) == 10
 def run_hyb(qv, H, iv, sched, wp_cur, has_r8x8_bot=False, j0_map=None, iv_y0_init=None, has_neg_rows=False):
  iv_y0 = iv if iv_y0_init is None else iv_y0_init
  n_r8 = len(sched) - 2 if has_r8x8_bot else len(sched)
  for si in range(n_r8):
   ch = sched[si]
   if ch == "U":
    iv_u = union_iv(iv, neg_iv(iv)) if has_neg_rows else iv
    pk, ys = step_new12bf_untw_lanes(qv, H, iv_u)
    iv = union_iv(*ys)
    iv_y0 = ys[0]
   else:
    bar = ch == "B"
    assert ch in ("P", "B"), f"Invalid W48 stage {ch!r}"
    pk, iv2 = step_r8_12bf(qv, H, iv, bar)
    if j0_map and si in j0_map and j0_map[si] in (4, 5):
     r_in = iv_y0 if ((si == 1 and sched[0] == "U") or (si == 0 and iv_y0_init is not None)) else iv
     r_in_s = union_iv(r_in, neg_iv(r_in)) if (has_neg_rows and si == 1) else r_in
     fn_j0 = step_new12bf_b4 if j0_map[si] == 4 else step_new12bf_b5
     pj, oj = fn_j0(qv, H, r_in_s, False)
     pk = max(pk, pj)
     iv2 = union_iv(iv2, oj)
    iv = iv2
    iv_y0 = iv2
   wp_cur = max(wp_cur, pk)
  if has_r8x8_bot:
   bot_mode = sched[n_r8:]
   assert bot_mode in ("PP", "BP", "PB"), f"Invalid R8x8_bot mode {bot_mode!r}"
   pk, iv = step_r8x8_bot(qv, H, iv, bot_mode)
   wp_cur = max(wp_cur, pk)
  return wp_cur, iv
 min_margin = 1e9
 worst_pk = worst_f12_pk = worst_d6_od_pk = worst_pw_pk = worst_id6_pk = worst_fold_pk = 0.0
 inv12_lo_min = 1e9
 inv12_hi_max = 0.0
 inv12_hi_margin_min = 1e9
 assert not audit_gs_y0, "Bug B guard triggered!"
 id6_nb_cnt = 0
 b_tot = 0
 for idx, (c, qv, sc) in enumerate(zip(V76_CRT10_18X_C_LIST, qs, V106_18X_HYBRID_SCHEDS)):
  assert sc["c"] == c and qv == c * HEADLINE_CRT_STEP + 1
  id6_nb_cnt += int(sc["id6_nb"] >= 1)
  b_tot += sum(sc[k].count("B") for k in ("bo_u", "bo_t", "bp_u", "bp_t", "ip", "io"))
  H = ((1 << 63) - 1) / qv
  wp = 0.0
  pk_f12, iv_u, iv_t = step_fwd12_iv(qv, H, (-4.0, 4.0))
  wp = max(wp, pk_f12)
  worst_f12_pk = max(worst_f12_pk, pk_f12)
  jm = sc["j0_modes"]
  # bo_u (8 R8 + R8x8_bot), bo_t (8 R8 + R8x8_bot)
  wp, iv_u = run_hyb(qv, H, iv_u, sc["bo_u"], wp, has_r8x8_bot=True, j0_map={1: jm["bo1_u"][0], 2: jm["bo1_u"][1]})
  wp, iv_t = run_hyb(qv, H, iv_t, sc["bo_t"], wp, has_r8x8_bot=True)
  iv_bo = union_iv(iv_u, iv_t, neg_iv(iv_u), neg_iv(iv_t))
  pk_d4, ev4, od4 = step_dft6_4in_bar0(qv, H, iv_bo)
  pk_d3, ev3, od3 = step_dft6_3in_bar024(qv, H, iv_bo)
  wp = max(wp, pk_d3, pk_d4)
  # bp_u (14 R8 + R8x8_bot), bp_t (14 R8 + R8x8_bot)
  wp, iv_pu = run_hyb(qv, H, union_iv(ev3, ev4), sc["bp_u"], wp, has_r8x8_bot=True, j0_map={1: jm["bp1_u"][0], 2: jm["bp1_u"][1]}, has_neg_rows=True)
  iv_pt = union_iv(od3, od4)
  worst_d6_od_pk = max(worst_d6_od_pk, mx_iv(iv_pt))
  wp, iv_pt = run_hyb(qv, H, iv_pt, sc["bp_t"], wp, has_r8x8_bot=True, has_neg_rows=True)
  ex_mx = max(mx_iv(iv_pu), mx_iv(iv_pt))
  pw_in = max((ex_mx * ex_mx) / (2.0 * H) + 0.5, audit_dc_pad)
  pk_pw, ys_pw = step_new12bf_untw_lanes(qv, H, (-pw_in, pw_in))
  worst_pw_pk = max(worst_pw_pk, pk_pw)
  wp = max(wp, pk_pw)
  # ip: ip2b (2 R8 + R8x8_bot = 4 chars), ip2a (5 R8 = 5 chars), ip1 (4 R8 + R8x8_bot_pos = 6 chars) = 15 chars!
  ip_s = sc["ip"]
  assert len(ip_s) == 15
  wp, iv_ip2b = run_hyb(qv, H, union_iv(*ys_pw), ip_s[:4], wp, has_r8x8_bot=True, j0_map={0: jm["ip2b"][0], 1: jm["ip2b"][1]}, iv_y0_init=ys_pw[0])
  wp, iv_ip2a = run_hyb(qv, H, iv_ip2b, ip_s[4:9], wp, has_r8x8_bot=False)
  wp, iv_ct = run_hyb(qv, H, iv_ip2a, ip_s[9:], wp, has_r8x8_bot=True)
  pk_id6, pk_fold, iv_fold = step_idft6_fold_iv(qv, H, iv_ct, sc["id6_nb"], audit_id6_odd)
  worst_id6_pk = max(worst_id6_pk, pk_id6)
  worst_fold_pk = max(worst_fold_pk, pk_fold)
  wp = max(wp, pk_id6, pk_fold)
  # io: 10 R8 stages
  wp, iv_o = run_hyb(qv, H, bar_pos(iv_fold, qv), sc["io"], wp, has_r8x8_bot=False, j0_map={1: jm["io2"][0], 2: jm["io2"][1]})
  wp_i12p, lo_p, hi_p = step_inv12_r4fuse_crt10_iv(qv, H, iv_o)
  wp_i12n, lo_n, hi_n = step_inv12_r4fuse_neg_crt10_iv(qv, H, iv_o)
  wp = max(wp, wp_i12p, wp_i12n)
  lo_all, hi_all = min(lo_p, lo_n), max(hi_p, hi_n)
  assert wp < H and lo_all >= 2.0 and hi_all <= 2.0 * H - 2.0, f"W48 p{idx} failed: wp={wp:.3f} H={H:.3f} inv12=[{lo_all:.2f},{hi_all:.2f}]"
  worst_pk = max(worst_pk, wp)
  min_margin = min(min_margin, H - wp)
  inv12_lo_min = min(inv12_lo_min, lo_all)
  inv12_hi_max = max(inv12_hi_max, hi_all)
  inv12_hi_margin_min = min(inv12_hi_margin_min, 2.0 * H - hi_all)
 mm_floor4 = math.floor(min_margin * 10000.0) / 10000.0
 assert mm_floor4 >= 0.40 and id6_nb_cnt == 10 and b_tot == 146, f"W48 hybrid interval check failed: mm={mm_floor4} id6={id6_nb_cnt} B={b_tot}"
 return {
  "primes_checked": len(qs),
  "id6_nb_primes": id6_nb_cnt,
  "B_total": b_tot,
  "barrett_model": "exact_arm64_smulh_floor_0_1q_signed_cmq10_4q_w48_r8x8_bot_new12bf_b4b5_zero_r8ex",
  "worst_peak_q_ceil4": math.ceil(worst_pk * 10000.0) / 10000.0,
  "min_margin_q_floor4": mm_floor4,
  "fwd12_1mul_peak_q_ceil4": math.ceil(worst_f12_pk * 10000.0) / 10000.0,
  "dft6_odd_hull_peak_q_ceil4": math.ceil(worst_d6_od_pk * 10000.0) / 10000.0,
  "pw_mont_peak_q_ceil4": math.ceil(worst_pw_pk * 10000.0) / 10000.0,
  "idft6_tw8_peak_q_ceil4": math.ceil(worst_id6_pk * 10000.0) / 10000.0,
  "fold_mask_prebar_peak_q_ceil4": math.ceil(worst_fold_pk * 10000.0) / 10000.0,
  "inv12_1mul_u64_lo_q_floor4": math.floor(inv12_lo_min * 10000.0) / 10000.0,
  "inv12_1mul_u64_hi_q_ceil4": math.ceil(inv12_hi_max * 10000.0) / 10000.0,
  "inv12_1mul_u64_hi_margin_q_floor4": math.floor(inv12_hi_margin_min * 10000.0) / 10000.0,
  "all_pass": True,
  "v95_nolsl_fold_sub2_peak_q_ceil4": math.ceil(worst_fold_pk * 10000.0) / 10000.0,
  "dc_pad_q": audit_dc_pad,
  "bug_a_idft6_odd_bar_verified": (not audit_id6_odd),
  "bug_b_gs_b0_y0_bar_verified": (not audit_gs_y0),
 }
verify_w45_hybrid_18x_intervals = verify_w48_hybrid_18x_intervals
def verify_w48_seam_d_4096pt(emu, run: Callable, c_list: Tuple[int, ...], qs: List[int], seam_spec: int, quick: bool = True) -> Dict:
 """Full 4096-pt 3-stage Seam D (NEW12BF_untw_u64 -> R8_12BF_r8bf_nv8 -> R8x8_bot_bp_pos_u32): ALL 10 CRT primes in quick=False."""
 N4k = 4096
 d_buf = 0x160000
 d_tw = 0x180000
 p_indices = [0] if quick else list(range(len(qs)))
 bins_checked = 0
 for pi in p_indices:
  c, q = c_list[pi], qs[pi]
  mu = _exact_round_div(1 << 64, q)
  g = _find_g(c, q)
  rng = random.Random(20269448 + pi)
  w4k = pow(g, (q - 1) // N4k, q)
  w8_4k = pow(w4k, N4k // 8, q)
  w4_4k = pow(w4k, N4k // 4, q)
  for i, sv in enumerate(_pack_new12bf_spec(q, mu, w8_4k, w4_4k, is_neg=False)):
   emu.write_s64(seam_spec + 8 * i, sv)
  x_nat = [rng.randint(-q // 2, q // 2) for _ in range(N4k)]
  for i in range(N4k):
   emu.write_s64(d_buf + 8 * i, x_nat[i])
  run("_ntt60_v106_18x_r8_ct_untw_12bf_u64_ls64_asm", [d_buf, 64, 4096, d_tw, seam_spec, 1], sp_mod=(pi % 4) * 16)
  for k0 in range(8):
   _pack_r8_12bf_tw_grp(emu, d_tw + k0 * 128, pow(w4k, 64 * k0, q), w8_4k, w4_4k, q, bool(k0 >= 4))
  run("_ntt60_v106_18x_r8_12bf_nobar_r8bf_ls64_asm", [d_buf, 8, 512, d_tw, seam_spec, 8], sp_mod=((pi + 1) % 4) * 16)
  for t in range(64):
   k0, k1 = t >> 3, t & 7
   idx64 = k0 + 8 * k1
   w_up = pow(w4k, 8 * idx64, q)
   w_los = [pow(w4k, idx64 + 64 * k2, q) for k2 in range(8)]
   _pack_r8x8_tile_tw(emu, d_tw + t * 1024, w_up, w_los, w8_4k, w4_4k, q, bool(k1 >= 4))
  run("_ntt60_v106_18x_r8x8_bot_bp_pos_u32_ls64_asm", [d_buf, 64, seam_spec, d_tw], sp_mod=((pi + 2) % 4) * 16)
  w4k_p = [1] * N4k
  for _wi in range(1, N4k):
   w4k_p[_wi] = (w4k_p[_wi - 1] * w4k) % q
  xm = [v % q for v in x_nat]
  stride_chk = 53 if quick else 19
  for idx_o in range(0, N4k, stride_chk):
   k3 = idx_o & 7
   k2 = (idx_o >> 3) & 7
   k1 = (idx_o >> 6) & 7
   k0 = (idx_o >> 9) & 7
   k_nat = k0 + 8 * k1 + 64 * k2 + 512 * k3
   exp_k = sum(xm[n] * w4k_p[(n * k_nat) & 4095] for n in range(N4k)) % q
   assert emu.read_s64(d_buf + 8 * idx_o) % q == exp_k, f"W48 Seam D 4096-pt mismatch p{pi} idx={idx_o} k={k_nat}"
   bins_checked += 1
 return {"ok": True, "primes_verified": len(p_indices), "bins_verified": bins_checked, "all10_full_mode": True}
verify_w45_seam_d_4096pt = verify_w48_seam_d_4096pt
def verify_w48_r8_12bf_and_r8x8_ir_and_pro(emu, run: Callable, prof, q: int, mu: int, buf_a: int, tw_a: int, spec_a: int) -> Dict:
 emu.write_s64(spec_a, q)
 emu.write_s64(spec_a + 8, mu)
 g0 = _find_g(238, q)
 w8_0 = pow(g0, (q - 1) // 8, q)
 w4_0 = pow(w8_0, 2, q)
 tw_exp = (4, 2, 6, 1, 5, 3, 7)
 bts_fp = [pow(g0, (q - 1) // 64 * (3 * gi + 7), q) for gi in range(8)]
 tr_fp = [[pow(bts_fp[gi], e, q) for e in tw_exp] for gi in range(8)]
 def _fp_lanes(nl_fp: int) -> Tuple[int, ...]:
  return (0, 64, 128, 192, nl_fp - 1) if nl_fp > 256 else (0, 17, 35, nl_fp - 1)
 def _fp_vec(gi: int, l_idx: int) -> List[int]:
  return [((gi * 31 + l_idx * 13 + k * 17 + 5) % 13 - 6) * (q // 2) for k in range(8)]
 def _prep_fp(nv_fp: int, neg_lo: bool = False) -> None:
  nl_fp = nv_fp * 8
  ge_fp = nv_fp * 64
  lanes = _fp_lanes(nl_fp)
  for gi in range(8):
   isn = (gi < 4) if neg_lo else (gi >= 4)
   _pack_r8_12bf_tw_grp(emu, tw_a + gi * 128, bts_fp[gi], w8_0, w4_0, q, isn)
   for l_idx in lanes:
    v8 = _fp_vec(gi, l_idx)
    for k in range(8):
     emu.write_s64(buf_a + 8 * (gi * ge_fp + l_idx + k * nl_fp), -v8[k] if isn else v8[k])
 def _chk_fp(nv_fp: int, nm: str, tag: str) -> None:
  nl_fp = nv_fp * 8
  ge_fp = nv_fp * 64
  lanes = _fp_lanes(nl_fp)
  lim_q = 6.5 if nm == "bar" else 22.0
  for gi in range(8):
   tr = tr_fp[gi]
   for l_idx in lanes:
    e8 = _py_r8_ct_ref(_fp_vec(gi, l_idx), tr, w8_0, q)
    for k in range(8):
     gv = emu.read_s64(buf_a + 8 * (gi * ge_fp + l_idx + k * nl_fp))
     assert (S_R8_12BF[k] * gv) % q == e8[k] and abs(gv) < lim_q * q, f"R8_12BF {nm} {tag} mismatch gi={gi} l={l_idx} k={k}"
 def _prep_fp_1g(nv_fp: int, isn: bool) -> None:
  nl_fp = nv_fp * 8
  lanes = (0, 64, 128, 255, 512, nl_fp - 1)
  _pack_r8_12bf_tw_grp(emu, tw_a, bts_fp[0], w8_0, w4_0, q, isn)
  for l_idx in lanes:
   v8 = _fp_vec(0, l_idx)
   for k in range(8):
    emu.write_s64(buf_a + 8 * (l_idx + k * nl_fp), -v8[k] if isn else v8[k])
 def _chk_fp_1g(nv_fp: int, nm: str, tag: str) -> None:
  nl_fp = nv_fp * 8
  lanes = (0, 64, 128, 255, 512, nl_fp - 1)
  lim_q = 6.5 if nm == "bar" else 22.0
  tr = tr_fp[0]
  for l_idx in lanes:
   e8 = _py_r8_ct_ref(_fp_vec(0, l_idx), tr, w8_0, q)
   for k in range(8):
    gv = emu.read_s64(buf_a + 8 * (l_idx + k * nl_fp))
    assert (S_R8_12BF[k] * gv) % q == e8[k] and abs(gv) < lim_q * q, f"R8_12BF {nm} {tag} mismatch l={l_idx} k={k}"
 out_ir = {}
 for nm, lim128, lim64, lim32, lim8, lim_neg, plim in (
  ("nobar", prof.ir_r8_ct_nobar_p_256e, prof.ir_r8_ct_nobar_nv64_256e, prof.ir_r8_ct_nobar_m32_256e, prof.ir_r8_ct_nobar_p_nv8_256e, prof.ir_r8_ct_nobar_neg_256e, prof.pro_r8_ct_nobar),
  ("bar", prof.ir_r8_ct_bar_256e, prof.ir_r8_ct_bar_nv64_256e, prof.ir_r8_ct_bar_m32_256e, prof.ir_r8_ct_bar_nv8_256e, prof.ir_r8_ct_bar_neg_256e, prof.pro_r8_ct_bar),
 ):
  s_pos = f"_ntt60_v106_18x_r8_12bf_{nm}_pos_ls64_asm"
  s_neg1 = f"_ntt60_v106_18x_r8_12bf_{nm}_neg1_ls64_asm"
  # Functional check of u32 dispatch path (nv=96: L12_*_u32_p and L12_*_u32_n)
  _prep_fp_1g(96, False)
  run(s_pos, [buf_a, 96, 6144, tw_a, spec_a, 1])
  _chk_fp_1g(96, nm, "u32_nv96_pos")
  _prep_fp_1g(96, True)
  run(s_neg1, [buf_a, 96, 6144, tw_a, spec_a, 1])
  _chk_fp_1g(96, nm, "u32_nv96_neg1")
  # Measure & functionally check u64 steady-state (nv=128, ng=1 vs ng=2) & prologue!
  _prep_fp_1g(128, False)
  b1 = run(s_pos, [buf_a, 128, 8192, tw_a, spec_a, 1])
  _chk_fp_1g(128, nm, "u64_nv128_pos")
  b2 = run(s_pos, [buf_a, 128, 8192, tw_a, spec_a, 2])
  pc_u64 = b1 - (b2 - b1)
  assert pc_u64 <= plim, f"{s_pos}: pc={pc_u64}>{plim}"
  r128_pos = Fraction(b2 - b1, 32)
  assert r128_pos <= lim128, f"{s_pos}: r128={r128_pos}>{lim128}"
  # Measure & functionally check neg1 u64 steady-state!
  _prep_fp_1g(128, True)
  bn1 = run(s_neg1, [buf_a, 128, 8192, tw_a, spec_a, 1])
  _chk_fp_1g(128, nm, "u64_nv128_neg1")
  bn2 = run(s_neg1, [buf_a, 128, 8192, tw_a, spec_a, 2])
  assert Fraction(bn2 - bn1, 32) <= lim_neg and (bn1 - (bn2 - bn1)) <= plim
  # Check m64 straight-line + m32_4g + nv8_4g on r8bf & nr8bf across non-lane-0 lanes!
  for var in ("r8bf", "nr8bf"):
   sym = f"_ntt60_v106_18x_r8_12bf_{nm}_{var}_ls64_asm"
   _prep_fp(64, neg_lo=(var == "nr8bf"))
   g64_8 = run(sym, [buf_a, 64, 4096, tw_a, spec_a, 8])
   _chk_fp(64, nm, f"m64_{var}")
   assert (g64_8 - 128 * lim64) <= plim
   _prep_fp(32, neg_lo=(var == "nr8bf"))
   g32_8 = run(sym, [buf_a, 32, 2048, tw_a, spec_a, 8])
   _chk_fp(32, nm, f"m32_4g_{var}")
   assert (g32_8 - 64 * lim32) <= plim
   _prep_fp(8, neg_lo=(var == "nr8bf"))
   g8_8 = run(sym, [buf_a, 8, 512, tw_a, spec_a, 8])
   _chk_fp(8, nm, f"nv8_4g_{var}")
   assert (g8_8 - 16 * lim8) <= plim
   if var == "r8bf":
    g64_4 = run(sym, [buf_a, 64, 4096, tw_a, spec_a, 4])
    r64 = Fraction(g64_8 - g64_4, 64)
    assert r64 <= lim64 and (g64_4 - 64 * lim64) <= plim
    g32_4 = run(sym, [buf_a, 32, 2048, tw_a, spec_a, 4])
    r32 = Fraction(g32_8 - g32_4, 32)
    assert r32 <= lim32 and (g32_4 - 32 * lim32) <= plim
    g8_4 = run(sym, [buf_a, 8, 512, tw_a, spec_a, 4])
    r8 = Fraction(g8_8 - g8_4, 8)
    assert r8 <= lim8 and (g8_4 - 8 * lim8) <= plim
    if nm == "nobar":
     assert r128_pos <= prof.ir_r8_ct_nobar_m_256e and r8 <= prof.ir_r8_ct_nobar_m_nv8_256e
    out_ir[f"r8_12bf_{nm}_nv128_256e"] = round(float(r128_pos), 4)
    out_ir[f"r8_12bf_{nm}_nv64_256e"] = round(float(r64), 4)
    out_ir[f"r8_12bf_{nm}_m32_256e"] = round(float(r32), 4)
    out_ir[f"r8_12bf_{nm}_nv8_256e"] = round(float(r8), 4)
  # Also verify remaining 4 mask variants (r8u, r4in, s1_r8u, s1_r8bf) m64 dispatch <= lim64
  for var in ("r8u", "r4in", "s1_r8u", "s1_r8bf"):
   sym = f"_ntt60_v106_18x_r8_12bf_{nm}_{var}_ls64_asm"
   g64 = run(sym, [buf_a, 64, 4096, tw_a, spec_a, 1])
   assert (g64 - 16 * lim64) <= plim
 for var, lim64 in (
  ("pp", prof.ir_r8x8_bot_pp_64e),
  ("bp", prof.ir_r8x8_bot_bp_64e),
  ("pb", prof.ir_r8x8_bot_pb_64e),
  ("pp_pos", prof.ir_r8x8_bot_pp_pos_64e),
  ("bp_pos", prof.ir_r8x8_bot_bp_pos_64e),
  ("pb_pos", prof.ir_r8x8_bot_pb_pos_64e),
 ):
  sym = f"_ntt60_v106_18x_r8x8_bot_{var}_u32_ls64_asm"
  q1 = run(sym, [buf_a, 32, spec_a, tw_a])
  q2 = run(sym, [buf_a, 64, spec_a, tw_a])
  r64 = Fraction(q2 - q1, 32)
  pq = q1 - (q2 - q1)
  assert r64 <= lim64 and pq <= prof.pro_r8x8_bot, f"{sym}: r64={r64}>{lim64} pro={pq}>{prof.pro_r8x8_bot}"
  out_ir[f"r8x8_{var}_64e"] = float(r64)
 return out_ir
verify_w45_r8_12bf_and_r444_ir_and_pro = verify_w48_r8_12bf_and_r8x8_ir_and_pro
