"""Live ScalarArm64Emu & exact algebraic auditor for BLS12-381 bls-v88-hinge-q2-eta0994 (Author: odinfree)."""
from __future__ import annotations
import math
import os
import random
from typing import Dict, List, Tuple
from arm64_emu import ScalarArm64Emu, parse_and_audit_scalar_asm
from curves_bls12 import Fp2, Fp12
from ledger import PRIMARY_PROF, V80_PROF
from ledger_prob import (
 BLS_P, HEADLINE_CRT_STEP, HEADLINE_D, LSH_B_KEY, LSH_GUARD_BITS_192,
 LSH_GUARD_DEN, LSH_W_SHIFT_192, P_LSH_SURV, V76_CRT10_18X_C_LIST, is_prime_det64,
)
from v76_audit_ntt import _verify_wsd6_dc_shift_toy, center_mod, exact_round_div, verify_v76_ntt_suite
_HERE = os.path.dirname(os.path.abspath(__file__))
MASK64 = (1 << 64) - 1
MASK48 = (1 << 48) - 1
MASK43 = (1 << 43) - 1
MASK28 = (1 << 28) - 1
MASK192 = (1 << 192) - 1
MASK256 = (1 << 256) - 1
VA_BASE = 1 << 58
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
    idx = (addr - base) >> 3
    if seed == 1000:
     u1 = idx & 0xFFFF
     r0 = (idx >> 16) & 0xFFFFFFFF
     return self._tab_val(100, r0, 0xFFFFFFFF) ^ self._tab_val(200, u1, 0xFFFF)
    return self._tab_val(seed, idx, mask)
  if self.t_top_base and self.t_top_base <= addr < self.t_top_base + (8192 << 6):
   off = addr - self.t_top_base
   idx, limb = off >> 6, (off & 63) >> 3
   if limb >= 6:
    return 0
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
def _verify_fp6_eval5_exact_integer_proof() -> Dict:
 p = BLS_P
 M0 = p + (1 << 372) - 1
 M2 = p + (1 << 373) - 1
 LIM_384 = (1 << 384) - 1
 LIM_767 = (1 << 767) - 1
 for p_m4 in (1, 3):
  for ma in range(64):
   a00, a01, a10, a11, a20, a21 = [(ma >> k) & 1 for k in range(6)]
   eA = [
    (a00, a01),
    (a00 + a10 + a20, a01 + a11 + a21),
    (a00 - a10 + a20 + 2 * p_m4, a01 - a11 + a21 + 2 * p_m4),
    (a00 - a20 - a11 + 4 * p_m4, a01 - a21 + a10 + 2 * p_m4),
    (a20, a21),
   ]
   for mb in range(64):
    b00, b01, b10, b11, b20, b21 = [(mb >> k) & 1 for k in range(6)]
    eB = [
     (b00, b01),
     (b00 + b10 + b20, b01 + b11 + b21),
     (b00 - b10 + b20 + 2 * p_m4, b01 - b11 + b21 + 2 * p_m4),
     (b00 - b20 - b11 + 4 * p_m4, b01 - b21 + b10 + 2 * p_m4),
     (b20, b21),
    ]
    Ps = [(x0 * y0 - x1 * y1, (x0 + x1) * (y0 + y1) - x0 * y0 - x1 * y1) for (x0, x1), (y0, y1) in zip(eA, eB)]
    c0v, P1v, Pm1v, Puv, c4v = Ps
    assert ((P1v[0] + Pm1v[0]) & 1) == 0 and ((P1v[1] + Pm1v[1]) & 1) == 0
    S0, S1 = (P1v[0] + Pm1v[0]) >> 1, (P1v[1] + Pm1v[1]) >> 1
    D0, D1 = S0 - Pm1v[0], S1 - Pm1v[1]
    U0, U1 = c0v[0] + c4v[0], c0v[1] + c4v[1]
    c20, c21 = S0 - U0, S1 - U1
    T0, T1 = c20 - U0 + Puv[0], c21 - U1 + Puv[1]
    assert ((D0 + T1) & 1) == 0 and ((D1 + T0) & 1) == 0
 def box_bounds(M: int) -> Tuple[int, int, int, List[Tuple[int, int]]]:
  verts = [
   [(M * ((m >> 0) & 1), M * ((m >> 1) & 1)),
   (M * ((m >> 2) & 1), M * ((m >> 3) & 1)),
   (M * ((m >> 4) & 1), M * ((m >> 5) & 1))]
   for m in range(64)
  ]
  evs = [
   [
    (a00, a01),
    (a00 + a10 + a20, a01 + a11 + a21),
    (a00 - a10 + a20 + 2 * p, a01 - a11 + a21 + 2 * p),
    (a00 - a20 - a11 + 4 * p, a01 - a21 + a10 + 2 * p),
    (a20, a21),
   ]
   for (a00, a01), (a10, a11), (a20, a21) in verts
  ]
  assert min(min(x0, x1) for e in evs for x0, x1 in e) >= 0
  max_s = max(x0 + x1 for e in evs for x0, x1 in e)
  mn = [10 ** 300] * 6
  mx = [-10 ** 300] * 6
  max_inter = 0
  max_m2 = 0
  for eA in evs:
   for eB in evs:
    Ps = []
    for i in range(5):
     x0, x1 = eA[i]; y0, y1 = eB[i]
     m0, m1, m2 = x0 * y0, x1 * y1, (x0 + x1) * (y0 + y1)
     if m2 > max_m2: max_m2 = m2
     Ps.append((m0 - m1, m2 - m0 - m1))
    c0v, P1v, Pm1v, Puv, c4v = Ps
    S0, S1 = (P1v[0] + Pm1v[0]) >> 1, (P1v[1] + Pm1v[1]) >> 1
    D0, D1 = S0 - Pm1v[0], S1 - Pm1v[1]
    U0, U1 = c0v[0] + c4v[0], c0v[1] + c4v[1]
    c20, c21 = S0 - U0, S1 - U1
    T0, T1 = c20 - U0 + Puv[0], c21 - U1 + Puv[1]
    c10, c30 = (D0 + T1) >> 1, (D0 - T1) >> 1
    c11, c31 = (D1 - T0) >> 1, (D1 + T0) >> 1
    rs = [c0v[0] + c30 - c31, c0v[1] + c30 + c31, c10 + c4v[0] - c4v[1], c11 + c4v[0] + c4v[1], c20, c21]
    for v in (
     P1v[0], P1v[1], Pm1v[0], Pm1v[1], Puv[0], Puv[1],
     P1v[0] + Pm1v[0], P1v[1] + Pm1v[1], U0, U1, S0, S1, D0, D1,
     c20, c21, c20 - U0, c21 - U1, T0, T1, D0 + T1, D1 + T0,
     c10, c11, c30, c31,
    ) + tuple(rs):
     av = -v if v < 0 else v
     if av > max_inter: max_inter = av
    for k in range(6):
     if rs[k] < mn[k]: mn[k] = rs[k]
     if rs[k] > mx[k]: mx[k] = rs[k]
  return max_s, max_m2, max_inter, list(zip(mn, mx))
 s_l, m_l, i_l, iv_l = box_bounds(M0)
 s_s, m_s, i_s, iv_s = box_bounds(M2)
 max_s = max(s_l, s_s)
 max_m = max(m_l, m_s)
 max_inter = max(i_l, i_s)
 glue_max = 0
 for k in range(6):
  lo_o = iv_s[k][0] - iv_l[k][1] - iv_l[k][1]
  hi_o = iv_s[k][1] - iv_l[k][0] - iv_l[k][0]
  glue_max = max(glue_max, abs(lo_o), abs(hi_o))
 lo_e0 = iv_l[0][0] + iv_l[4][0] - iv_l[5][1]
 hi_e0 = iv_l[0][1] + iv_l[4][1] - iv_l[5][0]
 lo_e1 = iv_l[1][0] + iv_l[4][0] + iv_l[5][0]
 hi_e1 = iv_l[1][1] + iv_l[4][1] + iv_l[5][1]
 glue_max = max(glue_max, abs(lo_e0), abs(hi_e0), abs(lo_e1), abs(hi_e1))
 for k in range(2, 6):
  glue_max = max(glue_max, abs(iv_l[k][0] + iv_l[k - 2][0]), abs(iv_l[k][1] + iv_l[k - 2][1]))
 assert max_s <= LIM_384 and max_m <= (1 << 768) - 1 and max_inter <= LIM_767 and glue_max <= LIM_767
 p2 = p * p
 return {
  "vertices_checked": 4096,
  "parity_classes_checked": 8192,
  "zero_interp_shifts": True,
  "max_sum_over_p_ceil4": math.ceil((max_s / p) * 10000.0) / 10000.0,
  "max_inter_over_p2_ceil4": math.ceil((max_inter / p2) * 10000.0) / 10000.0,
  "max_glue_over_p2_ceil4": math.ceil((glue_max / p2) * 10000.0) / 10000.0,
  "limit_2p767_over_p2_floor4": math.floor((LIM_767 / p2) * 10000.0) / 10000.0,
  "all_pass": True,
 }
W3_CONST = 0x5F19672FDF76CE51BA69C6076A0F77EADDB3A93BE6F89688DE17D813620A00022E01FFFFFFFEFFFE
C_SUM_CONST = 0x135203E60180A68EE2E9C448D77A2CD91C3DEDD930B1CF60EF396489F61EB45E304466CF3E67FA0AF1EE7B04121BDEA2
C_DIFF_CONST = 0x4B691ADCA757FA6565E11692592408D9EF6CE9C5543DC7E9FDE50841CA5C9079E0CE3ACD81308706E2170D7122B3623
WSD6_CONSTS3 = (W3_CONST, C_SUM_CONST, C_DIFF_CONST)
WSD6_SLOT_TO_C = (0, 0, 0, 1, 1, 2)
def _solve_vpm_basis(p: int, xi: Fp2) -> Tuple[Fp12, Fp12, Fp2, int]:
 beta = p - 1
 c_w = xi ** ((p - 1) // 6)
 def _frob(z: Fp12, m: int = 1) -> Fp12:
  res = z
  for _ in range(m % 12):
   cs, cw_k = [], Fp2(1, 0, p, beta)
   for k in range(6):
    cs.append(Fp2(res.c[k].c0 % p, (-res.c[k].c1) % p, p, beta) * cw_k)
    cw_k = cw_k * c_w
   res = Fp12(cs, xi)
  return res
 def _tr12(z: Fp12) -> int:
  return (12 * z.c[0].c0) % p
 if xi.c0 == 1 and xi.c1 == 1:
  tp = Fp12([Fp2(1, 1, p, beta), Fp2(0, 0, p, beta), Fp2(1, 0, p, beta), Fp2(0, 0, p, beta), Fp2(p - 1, p - 1, p, beta), Fp2(0, 0, p, beta)], xi)
  tm = Fp12([Fp2(0, 0, p, beta), Fp2(1, p - 1, p, beta), Fp2(0, 0, p, beta), Fp2(1, p - 1, p, beta), Fp2(0, 0, p, beta), Fp2(1, 1, p, beta)], xi)
  return tp, tm, c_w, 72
 a0, a2 = Fp2(1, 1, p, beta), Fp2(1, 0, p, beta)
 u_div_xi = Fp2(0, 1, p, beta) * xi.inv()
 def _c2(z: Fp2) -> Fp2: return Fp2(z.c0 % p, (-z.c1) % p, p, beta)
 ck = (xi * (a2 * _c2(u_div_xi) * (c_w ** 4) + u_div_xi * _c2(a2) * (c_w ** 2))).c0 % p
 k_v = (-(a0 * _c2(a0)).c0 * pow(ck, -1, p)) % p
 tp = Fp12([a0, Fp2(0, 0, p, beta), a2, Fp2(0, 0, p, beta), Fp2(k_v, 0, p, beta) * u_div_xi, Fp2(0, 0, p, beta)], xi)
 C = _tr12(tp * _frob(tp, 3))
 assert [_tr12(tp * _frob(tp, m)) for m in range(12)] == [0, 0, 0, C, 0, 0, 0, 0, 0, C, 0, 0] and C != 0
 z0 = Fp2(0, 0, p, beta)
 e1 = Fp12([z0, Fp2(1, 0, p, beta), z0, z0, z0, z0], xi)
 e50 = Fp12([z0, z0, z0, z0, z0, Fp2(1, 0, p, beta)], xi)
 e51 = Fp12([z0, z0, z0, z0, z0, Fp2(0, 1, p, beta)], xi)
 for ti in range(1, 50):
  b3 = Fp2(ti, 1, p, beta)
  e3 = Fp12([z0, z0, z0, b3, z0, z0], xi)
  M2, rhs = [], []
  for m in (1, 2):
   c0 = _tr12((e3 + e1) * _frob(e3 + e1, m))
   cx = (_tr12(e1 * _frob(e50, m)) + _tr12(e50 * _frob(e1, m))) % p
   cy = (_tr12(e1 * _frob(e51, m)) + _tr12(e51 * _frob(e1, m))) % p
   M2.append((cx, cy)); rhs.append((-c0) % p)
  det = (M2[0][0] * M2[1][1] - M2[0][1] * M2[1][0]) % p
  if det == 0: continue
  idet = pow(det, -1, p)
  xv = ((rhs[0] * M2[1][1] - rhs[1] * M2[0][1]) * idet) % p
  yv = ((M2[0][0] * rhs[1] - M2[1][0] * rhs[0]) * idet) % p
  tm = Fp12([z0, Fp2(1, 0, p, beta), z0, b3, z0, Fp2(xv, yv, p, beta)], xi)
  C2 = _tr12(tm * tm)
  if C2 == 0: continue
  rat = (C * pow(C2, -1, p)) % p
  if pow(rat, (p - 1) // 2, p) == 1:
   sc = pow(rat, (p + 1) // 4, p)
   tm = Fp12([c * Fp2(sc, 0, p, beta) for c in tm.c], xi)
   assert [_tr12(tm * _frob(tm, m)) for m in range(12)] == [C, 0, 0, 0, 0, 0, (-C) % p, 0, 0, 0, 0, 0]
   assert [_tr12(tp * _frob(tm, m)) for m in range(12)] == [0] * 12
   return tp, tm, c_w, C
 raise RuntimeError("V+ (+) V- self-dual basis not found")
def _verify_kummer_wsd6_algebra_cert(qs: List[int]) -> Dict:
 p = BLS_P
 xi = Fp2(1, 1, p, p - 1)
 tp, tm, c_w, C = _solve_vpm_basis(p, xi)
 def _frob(z: Fp12, m: int = 1) -> Fp12:
  res = z
  for _ in range(m % 12):
   cs, cw_k = [], Fp2(1, 0, p, p - 1)
   for k in range(6):
    cs.append(Fp2(res.c[k].c0 % p, (-res.c[k].c1) % p, p, p - 1) * cw_k)
    cw_k = cw_k * c_w
   res = Fp12(cs, xi)
  return res
 def _tr12(z: Fp12) -> int:
  return (12 * z.c[0].c0) % p
 gp = [_tr12(tp * _frob(tp, m)) for m in range(12)]
 gm = [_tr12(tm * _frob(tm, m)) for m in range(12)]
 gpm = [_tr12(tp * _frob(tm, m)) for m in range(12)]
 assert gp == [0, 0, 0, 72, 0, 0, 0, 0, 0, 72, 0, 0]
 assert sum(1 for b in gp[:6] if b != 0) == 1
 assert gm == [72, 0, 0, 0, 0, 0, p - 72, 0, 0, 0, 0, 0]
 assert sum(1 for b in gm[:6] if b != 0) == 1
 assert gpm == [0] * 12
 tp_fr = [_frob(tp, (u + 3) % 6) for u in range(6)]
 tm_fr = [_frob(tm, u) for u in range(6)]
 def _eval_vpm(X: Fp12) -> Tuple[List[int], List[int]]:
  return [(X * tp_fr[u]).c[0].c0 % p for u in range(6)], [(X * tm_fr[u]).c[0].c0 % p for u in range(6)]
 def _oip_vpm(A: Fp12, B: Fp12, s: int = 0) -> int:
  apA, amA = _eval_vpm(A)
  apB, amB = _eval_vpm(B)
  cp = sum(apA[j] * apB[(j - s + 3) % 6] for j in range(6)) % p
  cm = 0
  for j in range(6):
   idx = (j - s) % 12
   bv = amB[idx] if idx < 6 else (p - amB[idx - 6]) % p
   cm = (cm + amA[j] * bv) % p
  return (2 * (cp + cm)) % p
 z0 = Fp2(0, 0, p, p - 1)
 one12 = Fp12([Fp2(1, 0, p, p - 1), z0, z0, z0, z0, z0], xi)
 w3_el = Fp12([z0, z0, z0, Fp2(1, 0, p, p - 1), z0, z0], xi)
 w3_inv = w3_el.inv()
 assert _oip_vpm(one12, one12, 0) == _oip_vpm(w3_el, w3_inv, 0) == 12 == _tr12(one12)
 rng = random.Random(20267899)
 for _ in range(50):
  xv = [rng.randrange(p) for _ in range(12)]
  yv = [rng.randrange(p) for _ in range(12)]
  X = Fp12([Fp2(xv[2 * k], xv[2 * k + 1], p, p - 1) for k in range(6)], xi)
  Y = Fp12([Fp2(yv[2 * k], yv[2 * k + 1], p, p - 1) for k in range(6)], xi)
  assert _oip_vpm(X, X.inv(), 0) == 12
  apX, amX = _eval_vpm(X)
  apY, amY = _eval_vpm(Y)
  Yc = Y
  for s in range(12):
   cp = sum(apX[j] * apY[(j - s + 3) % 6] for j in range(6)) % p
   cm = 0
   for j in range(6):
    idx = (j - s) % 12
    bv = amY[idx] if idx < 6 else (p - amY[idx - 6]) % p
    cm = (cm + amX[j] * bv) % p
   assert (2 * (cp + cm)) % p == _tr12(X * Yc)
   Yc = _frob(Yc, 1)
  x00, x01, x10, x11, x20, x21, x30, x31, x40, x41, x50, x51 = xv
  s0, d0 = (x00 + x01) % p, (x00 - x01) % p
  s4, d4 = (x40 + x41) % p, (x40 - x41) % p
  p1, p3, p5 = (x10 + x11) % p, (x30 + x31) % p, (x51 - x50) % p
  m0 = (W3_CONST * (2 * x20 + s4)) % p
  m1 = (W3_CONST * (2 * x21 - d4)) % p
  m2 = (W3_CONST * (x11 + x50)) % p
  m3 = (C_SUM_CONST * (2 * p3 - p1 - p5)) % p
  m4 = (C_SUM_CONST * (p1 + p3 + p5)) % p
  m5 = (C_DIFF_CONST * (p1 - p5)) % p
  ap6 = [(s0 + 2 * x20 - s4) % p, (d0 - d4 + m1) % p, (s0 - 2 * x20 - m0) % p, (d0 + 2 * x21 + d4) % p, (s0 + s4 + m0) % p, (d0 - 2 * x21 - m1) % p]
  am6 = [(2 * (x30 + x50 - x11)) % p, (m3 + m5) % p, (2 * (x50 - x30 + m2)) % p, (-2 * m4) % p, (2 * (x11 + x30 + m2)) % p, (m3 - m5) % p]
  assert ap6 == apX and am6 == amX
 q0 = qs[0]
 g0 = 2
 while pow(g0, (q0 - 1) // 2, q0) == 1 or pow(g0, (q0 - 1) // 3, q0) == 1:
  g0 += 1
 z12 = pow(g0, (q0 - 1) // 12, q0)
 r_ev_b = (q0 - pow(z12, 4, q0)) % q0
 z_od = (pow(z12, 8, q0) * pow(z12, 9, q0)) % q0
 va = [rng.randrange(q0) for _ in range(12)]
 vb = [rng.randrange(q0) for _ in range(12)]
 Fa, Fb = [0] * 12, [0] * 12
 for k6 in range(6):
  rev = pow(r_ev_b, k6, q0); rod = (z_od * rev) % q0
  Fa[2 * k6] = sum(va[j] * pow(rev, j, q0) for j in range(6)) % q0
  Fa[2 * k6 + 1] = sum(va[6 + j] * pow(rod, j, q0) for j in range(6)) % q0
  Fb[2 * k6] = sum(vb[j] * pow(rev, -j, q0) for j in range(6)) % q0
  Fb[2 * k6 + 1] = sum(vb[6 + j] * pow(rod, -j, q0) for j in range(6)) % q0
 Fc = [(Fa[2 * k6] * Fb[2 * k6] * (1 if k6 % 2 == 0 else q0 - 1)) % q0 if r % 2 == 0 else (Fa[r] * Fb[r]) % q0 for r in range(12) for k6 in (r // 2,)]
 inv12 = pow(12, -1, q0)
 for s in range(12):
  got = 0
  for k6 in range(6):
   rev = pow(r_ev_b, k6, q0); rod = (z_od * rev) % q0
   got = (got + Fc[2 * k6] * pow(rev, -s, q0) + Fc[2 * k6 + 1] * pow(rod, -s, q0)) % q0
  got = (2 * got * inv12) % q0
  cp = sum(va[j] * vb[(j - s + 3) % 6] for j in range(6)) % q0
  cm = 0
  for j in range(6):
   idx = (j - s) % 12
   bv = vb[6 + idx] if idx < 6 else (q0 - vb[6 + idx - 6]) % q0
   cm = (cm + va[6 + j] * bv) % q0
  assert got == (cp + cm) % q0
 return {
  "wsd_vpm_basis": "tp=(1+u)+w^2-(1+u)w^4, tm=(1-u)w+(1-u)w^3+(1+u)w^5",
  "vp_nonzero_beta_mod6": 1,
  "vm_nonzero_beta_mod6": 1,
  "vp_vm_orthogonal": True,
  "witness_oip_1_1_eq_w3_w3inv": 12,
  "random_inv_pairs_50": "50/50",
  "random_12shift_pairs_50": "50/50",
  "mul6_3table_exact_50": "50/50",
  "fwd12_diag_inv12_12shift_ok": True,
  "distinct_const_tables": 3,
  "scalar_muls": 6,
  "all_pass": True,
 }
def _verify_3scale_bls12_toy_blind_crt10(quick: bool = True) -> Dict:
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
   if all(pow(g, (r - 1) // pf, r) != 1 for pf in facs): return g
  raise RuntimeError("prim root not found")
 out = []
 n_tr = 3 if quick else 5
 for u, d in ((-56, 48), (100, 60), (-185, 60)):
  r = u ** 4 - u ** 2 + 1
  p = ((u - 1) ** 2 * r) // 3 + u
  assert is_prime_det64(r) and is_prime_det64(p) and (r - 1) % d == 0
  beta = p - 1
  xi = _find_xi(p, beta)
  tp, tm, c_w, C_gram = _solve_vpm_basis(p, xi)
  def _frob(z: Fp12, mm: int = 1) -> Fp12:
   res = z
   for _ in range(mm % 12):
    cs, cw_k = [], Fp2(1, 0, p, beta)
    for k in range(6):
     cs.append(Fp2(res.c[k].c0 % p, (-res.c[k].c1) % p, p, beta) * cw_k)
     cw_k = cw_k * c_w
    res = Fp12(cs, xi)
   return res
  tp_fr = [_frob(tp, (k + 3) % 6) for k in range(6)]
  tm_fr = [_frob(tm, k) for k in range(6)]
  def _to_v12(el: Fp12) -> List[int]:
   v = []
   for cc in el.c: v.append(cc.c0 % p); v.append(cc.c1 % p)
   return v
  def _cen(x: int) -> int:
   x %= p
   return x - p if x > p // 2 else x
  M_L = []
  M_R = []
  for k in range(6):
   for row_dst, y_el in ((M_L, tp_fr[k]), (M_R, tp_fr[(k + 3) % 6])):
    row = []
    for j in range(12):
     cs = [Fp2(0, 0, p, beta) for _ in range(6)]
     cs[j // 2] = Fp2(1 if j % 2 == 0 else 0, 1 if j % 2 == 1 else 0, p, beta)
     row.append((Fp12(cs, xi) * y_el).c[0].c0 % p)
    row_dst.append(row)
  for k in range(6):
   row = []
   for j in range(12):
    cs = [Fp2(0, 0, p, beta) for _ in range(6)]
    cs[j // 2] = Fp2(1 if j % 2 == 0 else 0, 1 if j % 2 == 1 else 0, p, beta)
    row.append((Fp12(cs, xi) * tm_fr[k]).c[0].c0 % p)
   M_L.append(row); M_R.append(row)
  def _eval_L(el: Fp12) -> List[int]:
   vv = _to_v12(el)
   return [_cen(sum(M_L[i][j] * vv[j] for j in range(12))) for i in range(12)]
  def _eval_R(el: Fp12) -> List[int]:
   vv = _to_v12(el)
   return [_cen(sum(M_R[i][j] * vv[j] for j in range(12))) for i in range(12)]
  z0 = Fp2(0, 0, p, beta)
  one12 = Fp12([Fp2(1, 0, p, beta), z0, z0, z0, z0, z0], xi)
  w3_t = Fp12([z0, z0, z0, Fp2(1, 0, p, beta), z0, z0], xi)
  l1, r1 = _eval_L(one12), _eval_R(one12)
  lw, rw = _eval_L(w3_t), _eval_R(w3_t.inv())
  assert (2 * sum(l1[k] * r1[k] for k in range(12))) % p == (2 * sum(lw[k] * rw[k] for k in range(12))) % p == 12
  rng = random.Random(202678 + abs(u))
  exp_g = (p ** 12 - 1) // r
  while True:
   g = Fp12([Fp2(rng.randrange(p), rng.randrange(p), p, beta) for _ in range(6)], xi) ** exp_g
   if g != one12: break
  m = d // 12
  w = pow(_find_prim(r), (r - 1) // d, r)
  w_pows = [pow(w, i, r) for i in range(d)]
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
  w_bits = max(6, int(math.ceil(math.log2(256.0 * sig_frac * MOD_FP))))
  W_bin = 1 << w_bits; guard = W_bin // LSH_GUARD_DEN; n_bins = 1 << (W_FP - w_bits)
  def _bins(res_l):
   acc = 0
   for si, q in enumerate(primes):
    rp = (m_inv[si] * res_l[si]) % q
    if rp > q // 2: rp -= q
    acc = (acc + (((q_inv_p[si] * rp) % p) * MOD_FP) // p) & (MOD_FP - 1)
   b = acc >> w_bits
   return [b, (b + 1) & (n_bins - 1)] if (acc & (W_bin - 1)) >= (W_bin - guard) else [b]
  hits = 0; cint_sq = 0; cint_n = 0
  for _ in range(n_tr):
   s_sec = rng.randrange(1, r)
   a1, b1 = rng.randrange(1, r), rng.randrange(1, r)
   j1, j2, tt = rng.randrange(d), rng.randrange(d), rng.randrange(d)
   X1 = (a1 + b1 * s_sec * w_pows[j1]) % r
   if X1 == 0: continue
   X2 = (X1 * pow(w, -tt, r)) % r
   b2 = rng.randrange(1, r)
   a2 = (X2 - b2 * s_sec * w_pows[j2]) % r
   if a2 == 0: continue
   h_pub = g ** s_sec
   def _tile(al, be):
    Av = [_eval_L(g ** ((al * w_pows[o]) % r)) for o in range(m)]
    Bv = [_eval_R(h_pub ** ((be * w_pows[i]) % r)) for i in range(d)]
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
      g1 = (g ** a1) * (h_pub ** ((b1 * w_pows[jj1]) % r))
      g2 = (g ** a2) * (h_pub ** ((b2 * w_pows[jj2]) % r))
      for tc in range(d):
       if g2 ** w_pows[tc] == g1:
        wt = w_pows[tc]
        num = (wt * a2 - a1) % r
        den = (b1 * w_pows[jj1] - wt * b2 * w_pows[jj2]) % r
        if den != 0:
         sc = (num * pow(den, -1, r)) % r
         if g ** sc == h_pub:
          rec = sc; break
      if rec is not None: break
     if rec is not None: break
    if rec is not None: break
   assert rec == s_sec, f"Toy V+ (+) V- blind recovery failed u={u}"
   hits += 1
  rms_ratio = math.sqrt(cint_sq / cint_n) / (math.sqrt(d) * p * p / 12.0)
  assert 0.85 <= rms_ratio <= 1.15
  out.append({"u": u, "d": d, "t_primes": len(primes), "wsd_C": C_gram, "blind_hits": f"{hits}/{n_tr}", "rms_ratio": round(rms_ratio, 4)})
 return {"tiers": out, "uses_deployed_vpm_wsd": True, "all_ok": True}
def _verify_v65_frstar_uniformity_spot(quick: bool = True) -> Dict:
 from ledger_prob import V65_DAG_NODES, V65_EDGES_PRIMARY
 u, d = -56, 960
 r = u ** 4 - u ** 2 + 1
 assert is_prime_det64(r) and (r - 1) % d == 0
 exps = [tuple(n[1]) for n in V65_DAG_NODES]
 edges = [(exps[u_i], exps[v_i]) for u_i, v_i in V65_EDGES_PRIMARY]
 assert len(edges) == 42
 n_trials = 256 if quick else 1024
 rng = random.Random(20268356)
 n_bins = (r - 1) // d
 assert n_bins == 10241
 hist16 = [0] * 16
 pair_cnt: Dict[Tuple[int, int], int] = {}
 emp_hits = 0
 for _ in range(n_trials):
  x0 = rng.randrange(1, r)
  x1 = rng.randrange(1, r)
  d1 = (2 * x0 + x1) % r
  if d1 != 0:
   c1 = pow((x1 * pow(d1, -1, r)) % r, d, r)
   hh = ((c1 ^ (c1 >> 13)) * 0x9E3779B97F4A7C15) & 0xFFFFFFFF
   hist16[(hh >> 28) & 15] += 1
  seen: Dict[int, int] = {}
  hit_any = False
  for ei, ((aL, bL), (aR, bR)) in enumerate(edges):
   den = (aR * x0 + bR * x1) % r
   num = (aL * x0 + bL * x1) % r
   if den == 0 or num == 0: continue
   coset = pow((num * pow(den, -1, r)) % r, d, r)
   if coset in seen:
    hit_any = True
    pk = (seen[coset], ei)
    pair_cnt[pk] = pair_cnt.get(pk, 0) + 1
   else:
    seen[coset] = ei
  if hit_any: emp_hits += 1
 max_pair = max(pair_cnt.values()) if pair_cnt else 0
 assert max_pair < n_trials // 16, f"V65 trivial mu_960 collision detected: max_pair={max_pair}/{n_trials}!"
 assert emp_hits < n_trials // 4, f"V65 excessive pair collisions: {emp_hits}/{n_trials}!"
 exp_b = sum(hist16) / 16.0
 chi2_df = sum((c - exp_b) ** 2 / exp_b for c in hist16) / 15.0
 assert chi2_df < 2.8, f"V65 F_r^*/H marginal chi2/df={chi2_df:.3f}!"
 return {"u": u, "d": d, "n_bins": n_bins, "n_trials": n_trials, "edges": len(edges), "emp_hit_trials": emp_hits, "max_pair_hits": max_pair, "chi2_df_mod16": round(chi2_df, 3), "all_ok": True}
def verify_hypercube_transpose_proof() -> Dict:
 rng = random.Random(20267632)
 for _ in range(128):
  jb, ib = rng.randrange(1 << 32), rng.randrange(1 << 32)
  node = [ib & 0xFFFF, (ib >> 16) & 0xFFFF]
  loc = [jb & 0xFFFF, (jb >> 16) & 0xFFFF]
  for dim in range(2):
   node[dim], loc[dim] = loc[dim], node[dim]
  assert node == [jb & 0xFFFF, (jb >> 16) & 0xFFFF]
 return {"h2_65536_65536_ok": True}
def verify_v76_kernels(quick: bool = True) -> Dict:
 syms, sym_spans, v80_static_ls64 = _load_all_syms()
 for vfn, n_ls in v80_static_ls64.items():
  assert n_ls == 0, f"v80 file {vfn} contains {n_ls} ls64 instructions!"
 assert len(v80_static_ls64) == 4, f"Expected 4 v80 files, got {len(v80_static_ls64)}"
 emu = SplitFlat64SparseEmu(20 << 20)
 rng = random.Random(20267699)
 p = BLS_P
 half_p = (p - 1) // 2
 prof = PRIMARY_PROF
 v80p = V80_PROF
 qs = [c * HEADLINE_CRT_STEP + 1 for c in V76_CRT10_18X_C_LIST]
 PI_10 = 1
 for q in qs:
  PI_10 *= q
 m_inv = [pow(PI_10 // q, -1, q) for q in qs]
 alphas = [exact_round_div((1 << 256) * pow(q, -1, p), p) & MASK256 for q in qs]
 def run(sym: str, args: List[int]) -> int:
  ins, lbl = syms[sym]
  init_sp = (20 << 20) - 4096 + 48
  emu.sp = init_sp
  ir = emu.run(ins, lbl, sym, args)
  assert emu.sp == init_sp, f"SP mismatch after {sym}: {hex(emu.sp)} != {hex(init_sp)}"
  return ir
 cst_a, tptr_a, in_ao, in_v80 = 0x1000, 0x1400, 0x2000, 0x8000
 out_crt = 0x10000
 wptrs_h0, wptrs_h1 = 0x100000, 0x220000
 arena_h0, arena_h1 = 0x300000, 0xB00000
 for s, a in enumerate(alphas):
  for k in range(4):
   emu.write_u64(cst_a + 32 * s + 8 * k, (a >> (64 * k)) & MASK64)
 emu.tab_bases.clear()
 tab3_specs = [
  (1 << 56, 1 << 51, 1000, 0xFFFFFFFF),
  (2 << 56, 1 << 51, 101, 0xFFFFFFFF),
  (4 << 56, 1 << 55, 102, 0xFFFFFFFF),
 ]
 for j, (base, sz, sd, msk) in enumerate(tab3_specs):
  emu.tab_bases.append((base, sz, sd, msk))
  emu.write_u64(tptr_a + 8 * j, base)
 def _py_tab3(kv: int) -> Tuple[int, int, int]:
  u0, u1 = kv & 0xFFFF, (kv >> 16) & 0xFFFF
  c0 = (kv >> 16) & MASK48
  c1 = (kv >> 64) & MASK48
  c2 = kv >> 112
  r0 = (c0 >> 16) & 0xFFFFFFFF
  t0 = emu._tab_val(100, r0, 0xFFFFFFFF) ^ emu._tab_val(200, u1, 0xFFFF)
  t1 = emu._tab_val(101, c1, 0xFFFFFFFF)
  t2 = emu._tab_val(102, c2, 0xFFFFFFFF)
  m = (t0 ^ t1 ^ t2 ^ u0 ^ (u1 << 16)) & 0xFFFFFFFF
  z0 = m & 0xFFFF
  p1z = emu._tab_val(201, z0, 0xFFFF0000)
  z1 = ((p1z ^ m) >> 16) & 0xFFFF
  a01 = emu._tab_val(100, r0, 0xFFFFFFFF) ^ t1 ^ t2
  rec_u1 = (z1 ^ ((p1z >> 16) & 0xFFFF) ^ ((a01 >> 16) & 0xFFFF)) & 0xFFFF
  rec_u0 = (z0 ^ emu._tab_val(200, rec_u1, 0xFFFF) ^ (a01 & 0xFFFF)) & 0xFFFF
  assert rec_u1 == u1 and rec_u0 == u0
  return (kv & ~0xFFFFFFFF & MASK64) | z0 | (z1 << 16), (kv >> 64) & MASK64, (kv >> 128) & ((1 << 36) - 1)
 n_el = 64 if quick else 128
 col_base = (0x5A3C7 << 64) | ((1 << 64) - 17); tile_m = 47
 meta_hi = ((col_base >> 64) & 0xFFFFF) | ((tile_m & 0x3F) << 20)
 vecs = []
 for i in range(n_el):
  v = (
   [18 * q for q in qs] if i == 0 else
   ([int(34.5 * q) for q in qs] if i == 1 else
   ([int(1.2 * q) for q in qs] if i == 2 else [rng.randint(int(1.2 * q), int(34.5 * q)) for q in qs]))
  )
  vecs.append(v); blk, ln = i >> 3, i & 7
  for s in range(10):
   emu.write_u64(in_ao + 640 * blk + 64 * s + 8 * ln, v[s])
   emu.write_u64(in_v80 + 80 * i + 8 * s, v[s])
 mask_b = (1 << LSH_B_KEY) - 1; g_mask = LSH_GUARD_DEN - 1; exp_recs = []; nh_diff = 0
 for i in range(n_el):
  a192 = 0
  for s in range(10):
   u = vecs[i][s] & MASK64
   c0, c1a, c2a, c3a = [(alphas[s] >> (64 * k)) & MASK64 for k in range(4)]
   a192 = (a192 + ((u * c0) >> 64) + (u * c1a) + ((u * c2a) << 64) + ((u * c3a) << 128)) & MASK192
  b = a192 >> LSH_W_SHIFT_192; ci = (col_base + i) & ((1 << 84) - 1)
  exp_recs.append((b, ci))
  if ((a192 >> LSH_GUARD_BITS_192) & g_mask) == g_mask:
   exp_recs.append(((b + 1) & mask_b, ci))
   if i >= 8: nh_diff += 1
 def _init_wptrs_p1(wp_b: int, ar_b: int) -> None:
  for bb in range(65536):
   emu.write_u64(wp_b + 16 * bb, ar_b + bb * 128)
   emu.write_u64(wp_b + 16 * bb + 8, emu._tab_val(201, bb, 0xFFFF0000))
 def _init_wptrs(wp_b: int, ar_b: int) -> None:
  for bb in range(65536):
   emu.write_u64(wp_b + 8 * bb, ar_b + bb * 128)
 def _drain_wptrs(wp_b: int, ar_b: int, shift_b: int, stride_w: int = 8) -> List[Tuple[int, int, int, int]]:
  got = []
  for bb in range(65536):
   ep = emu.read_u64(wp_b + stride_w * bb)
   bp = ar_b + bb * 128
   if ep != bp:
    assert (ep - bp) % 32 == 0
    for pc in range(bp, ep, 32):
     rec = tuple(emu.read_u64(pc + 8 * k) for k in range(4))
     assert ((rec[0] >> shift_b) & 0xFFFF) == bb
     got.append(rec)
  return got
 _init_wptrs_p1(wptrs_h0, arena_h0)
 ir_f1 = run("_crt10_tab3_b157_d16_h2_v78_ls64_asm", [wptrs_h0, in_ao, cst_a, 1, 0, col_base & MASK64, meta_hi, tptr_a])
 _init_wptrs_p1(wptrs_h0, arena_h0)
 ir_f2 = run("_crt10_tab3_b157_d16_h2_v78_ls64_asm", [wptrs_h0, in_ao, cst_a, n_el // 8, 0, col_base & MASK64, meta_hi, tptr_a])
 crt_tab3_4e = (ir_f2 - ir_f1 - 2 * nh_diff) / ((n_el - 8) / 4.0)
 assert crt_tab3_4e <= prof.ir_crt10_tab3_4e, f"Tab3 LS64 {crt_tab3_4e:.2f} > {prof.ir_crt10_tab3_4e}"
 _init_wptrs_p1(wptrs_h0, arena_h0)
 ir_fv1 = run("_crt10_tab3_b157_d16_h2_v78_v80_asm", [wptrs_h0, in_v80, cst_a, 2, 0, col_base & MASK64, meta_hi, tptr_a]); assert emu.last_ls64_ops == 0
 _init_wptrs_p1(wptrs_h0, arena_h0)
 ir_fv2 = run("_crt10_tab3_b157_d16_h2_v78_v80_asm", [wptrs_h0, in_v80, cst_a, n_el // 4, 0, col_base & MASK64, meta_hi, tptr_a]); assert emu.last_ls64_ops == 0
 crt_tab3_v80_4e = (ir_fv2 - ir_fv1 - 2 * nh_diff) / ((n_el - 8) / 4.0)
 assert crt_tab3_v80_4e <= v80p.ir_crt10_tab3_4e
 _init_wptrs_p1(wptrs_h0, arena_h0)
 ir_p1 = run("_crt10_tab3_b157_d16_h2_v78_ls64_asm", [wptrs_h0, in_ao, cst_a, 1, 1, col_base & MASK64, meta_hi, tptr_a])
 _init_wptrs_p1(wptrs_h0, arena_h0)
 ir_p2 = run("_crt10_tab3_b157_d16_h2_v78_ls64_asm", [wptrs_h0, in_ao, cst_a, n_el // 8, 1, col_base & MASK64, meta_hi, tptr_a])
 assert (ir_p2 - ir_p1) <= ((n_el - 8) // 4) * prof.ir_crt10_tab3_4e + nh_diff * prof.ir_tab3_emit2_extra
 n_rec_em = emu.regs[0]
 in_recs = _drain_wptrs(wptrs_h0, arena_h0, 0, stride_w=16)
 assert len(in_recs) == n_rec_em == len(exp_recs)
 _init_wptrs_p1(wptrs_h0, arena_h0)
 ir_pv1 = run("_crt10_tab3_b157_d16_h2_v78_v80_asm", [wptrs_h0, in_v80, cst_a, 2, 1, col_base & MASK64, meta_hi, tptr_a])
 _init_wptrs_p1(wptrs_h0, arena_h0)
 ir_pv2 = run("_crt10_tab3_b157_d16_h2_v78_v80_asm", [wptrs_h0, in_v80, cst_a, n_el // 4, 1, col_base & MASK64, meta_hi, tptr_a])
 assert emu.last_ls64_ops == 0 and emu.regs[0] == n_rec_em
 assert (ir_pv2 - ir_pv1) <= ((n_el - 8) // 4) * v80p.ir_crt10_tab3_4e + nh_diff * v80p.ir_tab3_emit2_extra
 v80_recs = _drain_wptrs(wptrs_h0, arena_h0, 0, stride_w=16)
 assert sorted(v80_recs) == sorted(in_recs)
 _init_wptrs_p1(wptrs_h0, arena_h0)
 run("_crt10_tab3_b164_d16_h2_v78_ls64_asm", [wptrs_h0, in_ao, cst_a, 1, 1, col_base & MASK64, meta_hi, tptr_a])
 assert emu.regs[0] >= 8
 exp_w4 = []
 for orig_k, orig_c in exp_recs:
  ew0, ew1, ew2_lo = _py_tab3(orig_k)
  ew2 = ew2_lo | ((orig_c << 36) & MASK64)
  ew3 = ((orig_c >> 28) & ((1 << 56) - 1)) | ((tile_m & 0x3F) << 56)
  exp_w4.append((ew0, ew1, ew2, ew3))
 assert sorted(in_recs) == sorted(exp_w4)
 for ri, rec in enumerate(in_recs):
  for k in range(4): emu.write_u64(out_crt + 32 * ri + 8 * k, rec[k])
 in_hit = 0x16000
 u_hit = next(u0 for u0 in range(1, 2000) if (((((u0 * (alphas[0] & MASK64)) >> 64) + u0 * ((alphas[0] >> 64) & MASK64)) >> LSH_GUARD_BITS_192) & g_mask) == g_mask)
 for s in range(10):
  for ln in range(8): emu.write_u64(in_hit + 64 * s + 8 * ln, u_hit if s == 0 else 0)
 _init_wptrs_p1(wptrs_h0, arena_h0)
 ir_h0 = run("_crt10_tab3_b157_d16_h2_v78_ls64_asm", [wptrs_h0, in_hit, cst_a, 1, 0, 0, meta_hi, tptr_a]); assert emu.regs[0] == 8
 _init_wptrs_p1(wptrs_h0, arena_h0)
 ir_h1 = run("_crt10_tab3_b157_d16_h2_v78_ls64_asm", [wptrs_h0, in_hit, cst_a, 1, 1, 0, meta_hi, tptr_a]); assert emu.regs[0] == 16
 emit2_extra_meas = (ir_h1 - ir_h0) / 8.0
 assert emit2_extra_meas <= prof.ir_tab3_emit2_extra and emit2_extra_meas <= v80p.ir_tab3_emit2_extra
 log2_sig_q = 0.5 * math.log2(HEADLINE_D) + math.log2(p) - math.log2(12.0)
 def _gauss_big(ls: float) -> int:
  return int(round(rng.gauss(0.0, 1.0) * (2.0 ** (ls - int(ls))) * (2.0 ** 40))) << (int(ls) - 40)
 n_pairs = 250 if quick else 550; hits = 0; max_ulp = 0
 bias192 = (sum(18 * qs[s] * alphas[s] for s in range(10)) & MASK256) >> 64
 for idx in range(n_pairs):
  rt = 0 if idx < 50 else rng.randrange(p)
  c1, c2 = rt + p * _gauss_big(log2_sig_q), rt + p * _gauss_big(log2_sig_q)
  pair_bins = []
  for ci in (c1, c2):
   a192 = 0; ex_z = 0
   for s, q in enumerate(qs):
    rp = ((ci * m_inv[s]) % q) + rng.randint(-15, 14) * q
    u = (rp + 18 * q) & MASK64
    c0, c1a, c2a, c3a = [(alphas[s] >> (64 * k)) & MASK64 for k in range(4)]
    a192 = (a192 + ((u * c0) >> 64) + (u * c1a) + ((u * c2a) << 64) + ((u * c3a) << 128)) & MASK192
    ex_z = (ex_z + rp * pow(q, -1, p)) % p
   e192 = (((ex_z << 192) // p) + bias192) & MASK192
   max_ulp = max(max_ulp, min((a192 - e192) & MASK192, (e192 - a192) & MASK192))
   bb = a192 >> LSH_W_SHIFT_192; s_b = {bb}
   if ((a192 >> LSH_GUARD_BITS_192) & g_mask) == g_mask: s_b.add((bb + 1) & mask_b)
   pair_bins.append(s_b)
  if pair_bins[0] & pair_bins[1]: hits += 1
 assert max_ulp <= 8 and hits >= int(math.ceil(n_pairs * float(P_LSH_SURV)))
 emu.tab_bases.clear()
 _init_wptrs(wptrs_h1, arena_h1)
 ir_h1_16 = run("_part_32b_h2_1pass_h1_v77_asm", [out_crt, 16, wptrs_h1]); ls_h1_16 = emu.last_ls64_ops
 _init_wptrs(wptrs_h1, arena_h1)
 ir_h1_all = run("_part_32b_h2_1pass_h1_v77_asm", [out_crt, n_rec_em, wptrs_h1])
 h1_recs = _drain_wptrs(wptrs_h1, arena_h1, 16)
 assert sorted(h1_recs) == sorted(exp_w4)
 _init_wptrs(wptrs_h1, arena_h1)
 ir_h1_48 = run("_part_32b_h2_1pass_h1_v77_asm", [out_crt, 48, wptrs_h1]); ls_h1_48 = emu.last_ls64_ops
 ir_h1_8e = 8.0 * (ir_h1_48 - ir_h1_16) / 32.0
 assert ir_h1_8e <= prof.ir_part32_1pass_8e and ir_h1_8e + 3.0 * 8.0 * (ls_h1_48 - ls_h1_16) / 32.0 <= v80p.ir_part32_1pass_8e
 ch_heads, ch_pool, ch_cnt, ch_cand, ch_ccnt, ch_mix = 0x20000, 0x22000, 0x28000, 0x29000, 0x29800, 0x29900
 ir_z1 = run("_v65_ch_zero64_ls64_asm", [ch_heads, 8]); ls_z1 = emu.last_ls64_ops
 ir_z2 = run("_v65_ch_zero64_ls64_asm", [ch_heads, 40]); ls_z2 = emu.last_ls64_ops
 assert (ir_z2 - ir_z1) / 4.0 <= prof.ir_ch_zero64_8b
 assert (ir_z2 - ir_z1) / 4.0 + 3.0 * (ls_z2 - ls_z1) / 4.0 <= v80p.ir_ch_zero64_8b
 n_bkt_test = 1024; ch_sh_r = 54
 ch_a0, ch_a1 = 0x9E3779B97F4A7C15, 0xBF58476D1CE4E5B9
 emu.write_u64(ch_mix, ch_sh_r); emu.write_u64(ch_mix + 8, ch_a0); emu.write_u64(ch_mix + 16, ch_a1)
 ch_in = 0x2A000; used_h = set(); ch_recs = []
 for k in range(16):
  while True:
   kv = rng.randrange(1 << 157)
   w0, w1, w2, w3 = kv & MASK64, (kv >> 64) & MASK64, (kv >> 128) | ((0x1234 + k) << 36), k
   u28 = (((w1 << 64) | w0) >> 32) & MASK64
   u29 = (((w2 << 64) | w1) >> 32) & MASK64
   hv = (((u28 * ch_a0 + u29 * ch_a1) & MASK64) >> ch_sh_r)
   if hv not in used_h:
    used_h.add(hv); ch_recs.append((w0, w1, w2, w3)); break
 for k, rc in enumerate(ch_recs):
  for j in range(4): emu.write_u64(ch_in + 32 * k + 8 * j, rc[j])
 for b in range(n_bkt_test): emu.write_u64(ch_heads + 8 * b, 0)
 emu.write_u64(ch_cnt, 1); emu.write_u64(ch_ccnt, 0)
 ir_ch8 = run("_chain_hash_probe_insert_v65_tracka_asm", [ch_in, 8, ch_heads, ch_pool, ch_cnt, ch_cand, ch_ccnt, ch_mix]); ls_ch8 = emu.last_ls64_ops
 assert emu.read_u64(ch_cnt) == 9 and emu.read_u64(ch_ccnt) == 0
 for b in range(n_bkt_test): emu.write_u64(ch_heads + 8 * b, 0)
 emu.write_u64(ch_cnt, 1); emu.write_u64(ch_ccnt, 0)
 ir_ch16 = run("_chain_hash_probe_insert_v65_tracka_asm", [ch_in, 16, ch_heads, ch_pool, ch_cnt, ch_cand, ch_ccnt, ch_mix]); ls_ch16 = emu.last_ls64_ops
 assert emu.read_u64(ch_cnt) == 17 and emu.read_u64(ch_ccnt) == 0
 ch_4e_meas = (ir_ch16 - ir_ch8) / 2.0
 assert ch_4e_meas <= prof.ir_ch_base_4e and ch_4e_meas + 3.0 * (ls_ch16 - ls_ch8) / 2.0 <= v80p.ir_ch_base_4e
 emu.write_u64(ch_mix, 64)
 for b in range(n_bkt_test): emu.write_u64(ch_heads + 8 * b, 0)
 emu.write_u64(ch_cnt, 1); emu.write_u64(ch_ccnt, 0)
 ir_ch_w4 = run("_chain_hash_probe_insert_v65_tracka_asm", [ch_in, 4, ch_heads, ch_pool, ch_cnt, ch_cand, ch_ccnt, ch_mix])
 for b in range(n_bkt_test): emu.write_u64(ch_heads + 8 * b, 0)
 emu.write_u64(ch_cnt, 1); emu.write_u64(ch_ccnt, 0)
 ir_ch_w8 = run("_chain_hash_probe_insert_v65_tracka_asm", [ch_in, 8, ch_heads, ch_pool, ch_cnt, ch_cand, ch_ccnt, ch_mix])
 # Honest collision-entry + walk bound (no -4*12 over-subtraction!):
 # w4->w8 adds 22 chain-node walks + 4 non-empty bucket entries (+4/+6/+8/+10 = 28 Ir).
 walk_and_entry_diff = ir_ch_w8 - ir_ch_w4 - prof.ir_ch_base_4e
 walk_step_meas = (walk_and_entry_diff - 28) / 22.0
 entry_avg_meas = 28.0 / 4.0
 assert walk_step_meas <= prof.ir_ch_walk and (walk_step_meas + entry_avg_meas) <= prof.ir_ch_walk
 assert (walk_and_entry_diff / 22.0) <= prof.ir_ch_walk
 emu.write_u64(ch_mix, ch_sh_r)
 for b in range(n_bkt_test): emu.write_u64(ch_heads + 8 * b, 0)
 emu.write_u64(ch_cnt, 1); emu.write_u64(ch_ccnt, 0)
 run("_chain_hash_probe_insert_v65_tracka_asm", [ch_in, 16, ch_heads, ch_pool, ch_cnt, ch_cand, ch_ccnt, ch_mix])
 run("_chain_hash_probe_insert_v65_tracka_asm", [ch_in, 16, ch_heads, ch_pool, ch_cnt, ch_cand, ch_ccnt, ch_mix])
 assert emu.read_u64(ch_cnt) == 33 and emu.read_u64(ch_ccnt) == 16
 out_unp = 0x2B000
 ir_cmp = run("_chain_hash_tag165_cmp_v65_asm", [out_crt, out_crt, out_unp])
 assert emu.regs[0] == 1 and ir_cmp <= prof.ir_ch_tag165_cmp
 u_col = emu.read_u64(out_unp) | ((emu.read_u64(out_unp + 8) & 0xFFFFF) << 64)
 u_tile = (emu.read_u64(out_unp + 8) >> 20) & 0x3F
 assert u_col == ((in_recs[0][2] >> 36) | ((in_recs[0][3] & ((1 << 56) - 1)) << 28)) and u_tile == tile_m
 req_in = 0x2C000
 req_items = [(rng.randrange(1 << 64), i) for i in range(48)]
 for i, (rk, rv) in enumerate(req_items):
  emu.write_u64(req_in + 16 * i, rk); emu.write_u64(req_in + 16 * i + 8, rv)
 _init_wptrs(wptrs_h1, arena_h1)
 ir_cr_16 = run("_part_comb_req16_1pass_v77_asm", [req_in, 16, wptrs_h1]); ls_cr16 = emu.last_ls64_ops
 _init_wptrs(wptrs_h1, arena_h1)
 ir_cr_48 = run("_part_comb_req16_1pass_v77_asm", [req_in, 48, wptrs_h1]); ls_cr48 = emu.last_ls64_ops
 cr_got = []
 for bb in range(65536):
  ep = emu.read_u64(wptrs_h1 + 8 * bb); bp = arena_h1 + bb * 128
  for pc in range(bp, ep, 16):
   r0, r1 = emu.read_u64(pc), emu.read_u64(pc + 8)
   assert (r0 & 0xFFFF) == bb; cr_got.append((r0, r1))
 assert sorted(cr_got) == sorted(req_items)
 ir_cr_8e = 8.0 * (ir_cr_48 - ir_cr_16) / 32.0
 assert ir_cr_8e <= prof.ir_part_comb_req_1pass_8e and ir_cr_8e + 3.0 * 8.0 * (ls_cr48 - ls_cr16) / 32.0 <= v80p.ir_part_comb_req_1pass_8e
 dst_c = 0x30000; emu.rows.clear(); d_idx = (1 << 37) + 99; base_loc = VA_BASE + (1 << 58)
 for blk in range(18):
  emu.rows[base_loc + d_idx * 1152 + blk * 64] = [(blk << 32) | w for w in range(8)]
 ir_loc = run("_v69_comb_loc_load1152_unpack768_ls64_asm", [dst_c, base_loc, d_idx]); ls_loc = emu.last_ls64_ops
 assert ir_loc <= prof.ir_comb_loc_1152b and (ir_loc + 3 * ls_loc) <= v80p.ir_comb_loc_1152b
 assert emu.read_u64(dst_c + 23 * 64 + 40) == ((17 << 32) | 7)
 a_h, b_h, p_h, o_h = 0x32000, 0x32100, 0x32200, 0x32300
 va, vb = rng.randrange(p), rng.randrange(p)
 _w384(emu, a_h, va); _w384(emu, b_h, vb); _w384(emu, p_h, p)
 ir_sub6 = run("_fp381_sub6_modp_asm", [o_h, a_h, b_h, p_h])
 assert _r384(emu, o_h) == (va - vb) % p and 6 * ir_sub6 <= v80p.ir_fp12_conj
 cj_a = 0x32400
 cj_vals = [0 if i == 2 else rng.randrange(p) for i in range(12)]
 for i, v in enumerate(cj_vals):
  _w384(emu, cj_a + 64 * i, v); emu.write_u64(cj_a + 64 * i + 48, 0); emu.write_u64(cj_a + 64 * i + 56, 0)
 ir_conj = run("_fp381_fp12_conj_v78_ls64_asm", [cj_a, p_h])
 for i, v in enumerate(cj_vals):
  gv = _r384(emu, cj_a + 64 * i)
  if i in (2, 3, 6, 7, 10, 11): assert 0 <= gv <= p and (gv + v) % p == 0
  else: assert gv == v
 assert ir_conj <= prof.ir_fp12_conj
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
 hk_c = 0x33000; p64_m = (1 << 64) - 59
 hk_vals = [rng.randrange(1, p64_m) for _ in range(18)]
 for k, v in enumerate(hk_vals): emu.write_u64(hk_c + 8 * k, v)
 ir_hk18 = run("_hash_p64_k18_asm", [0x123456789ABCDEF, hk_c]); ls_hk18 = emu.last_ls64_ops
 exp_hk = 0
 for v in hk_vals: exp_hk = (exp_hk * 0x123456789ABCDEF + v) % p64_m
 assert emu.regs[0] == exp_hk and ir_hk18 <= prof.ir_hash_p64_k18 and (ir_hk18 + 3 * ls_hk18) <= v80p.ir_hash_p64_k18
 r16_in, r16_h, r16_o, r16_d = 0x34000, 0x35000, 0x36000, 0x37000
 for b in range(64): emu.write_u64(r16_h + 8 * b, 0); emu.write_u64(r16_o + 8 * b, r16_d + 16 * b)
 for k in range(48): emu.write_u64(r16_in + 16 * k, k); emu.write_u64(r16_in + 16 * k + 8, k + 100)
 ir_r16_a = run("_radix16_pass_u64_asm", [r16_in, 16, r16_h, r16_o, 0]); ls_r16_a = emu.last_ls64_ops
 for b in range(64): emu.write_u64(r16_h + 8 * b, 0); emu.write_u64(r16_o + 8 * b, r16_d + 16 * b)
 ir_r16_b = run("_radix16_pass_u64_asm", [r16_in, 48, r16_h, r16_o, 0]); ls_r16_b = emu.last_ls64_ops
 r16_4e = 4.0 * (ir_r16_b - ir_r16_a) / 32.0
 assert r16_4e <= prof.ir_radix16_pass_4e and r16_4e + 3.0 * 4.0 * (ls_r16_b - ls_r16_a) / 32.0 <= v80p.ir_radix16_pass_4e
 ir_co_a = run("_coalesce_req16_dedup_asm", [r16_d, r16_o, r16_h, 16]); assert emu.regs[0] == 16
 ir_co_b = run("_coalesce_req16_dedup_asm", [r16_d, r16_o, r16_h, 48]); assert emu.regs[0] == 48
 assert (ir_co_b - ir_co_a) / 32.0 <= prof.ir_coalesce16_dedup
 ir_ck = run("_v69_ckpt_768b_copy_ls64_asm", [0x38000, 0x38400]); ls_ck = emu.last_ls64_ops
 assert 2 * ir_ck <= prof.ir_ckpt_io and 2 * (ir_ck + 3 * ls_ck) <= v80p.ir_ckpt_io
 for b in range(16): emu.write_u64(r16_o + 8 * b, 0x3A000 + b * 1152)
 for i in range(5): emu.write_u64(0x39000 + 8 * i, i)
 ir_pr_a = run("_part_comb_resp1152_v60_ls64_asm", [0x38000, 0x39000, r16_o, 1]); ls_pr_a = emu.last_ls64_ops
 for b in range(16): emu.write_u64(r16_o + 8 * b, 0x3A000 + b * 1152)
 ir_pr_b = run("_part_comb_resp1152_v60_ls64_asm", [0x38000, 0x39000, r16_o, 5]); ls_pr_b = emu.last_ls64_ops
 assert (ir_pr_b - ir_pr_a) / 4.0 <= prof.ir_part_comb_resp1152
 assert (ir_pr_b - ir_pr_a) / 4.0 + 3.0 * (ls_pr_b - ls_pr_a) / 4.0 <= v80p.ir_part_comb_resp1152
 tc_out, tc_acc, tc_step, tc_qtab = 0x3C000, 0x3D000, 0x3D100, 0x3D200
 for s, q in enumerate(qs):
  emu.write_s64(tc_qtab + 16 * s, q); emu.write_s64(tc_qtab + 16 * s + 8, (q - 1) >> 1)
 for start_v, step_v in ((0, 1 << 48), (-p, 1 << 336)):
  for s, q in enumerate(qs):
   emu.write_s64(tc_acc + 8 * s, center_mod(start_v, q))
   emu.write_s64(tc_step + 8 * s, step_v % q)
  ir_tcmq_4 = run("_tbld_cmq10_128r_fill_ls64_asm", [tc_out, 4, tc_acc, tc_step, tc_qtab]); ls_tc4 = emu.last_ls64_ops
  ir_tcmq_8 = run("_tbld_cmq10_128r_fill_ls64_asm", [tc_out + 4 * 128, 8, tc_acc, tc_step, tc_qtab])
  for r_i in range(12):
   for s, q in enumerate(qs):
    assert emu.read_s64(tc_out + 128 * r_i + 8 * s) == center_mod(start_v + r_i * step_v, q)
  for s, q in enumerate(qs):
   assert emu.read_s64(tc_acc + 8 * s) == center_mod(start_v + 12 * step_v, q)
 ir_tcmq_12 = run("_tbld_cmq10_128r_fill_ls64_asm", [tc_out, 12, tc_acc, tc_step, tc_qtab]); ls_tc12 = emu.last_ls64_ops
 tcmq_per_row = (ir_tcmq_12 - ir_tcmq_4) / 8.0
 assert tcmq_per_row <= prof.ir_tbld_cmq10 and tcmq_per_row + 3.0 * (ls_tc12 - ls_tc4) / 8.0 <= v80p.ir_tbld_cmq10
 mp_out, mp_acc, mp_step = 0x3E000, 0x3D400, 0x3D440
 _w384(emu, mp_acc, va); emu.write_u64(mp_acc + 48, 0); emu.write_u64(mp_acc + 56, 0)
 _w384(emu, mp_step, vb); emu.write_u64(mp_step + 48, 0); emu.write_u64(mp_step + 56, 0)
 ir_mp8 = run("_tbld_modp6_fill_ls64_asm", [mp_out, 8, mp_acc, mp_step, p_h]); ls_mp8 = emu.last_ls64_ops
 cur_mp = va
 for ri in range(8): assert _r384(emu, mp_out + 64 * ri) == cur_mp; cur_mp = (cur_mp + vb) % p
 assert _r384(emu, mp_acc) == cur_mp
 ir_mp24 = run("_tbld_modp6_fill_ls64_asm", [mp_out, 24, mp_acc, mp_step, p_h]); ls_mp24 = emu.last_ls64_ops
 tmp6_row = (ir_mp24 - ir_mp8) / 16.0
 assert tmp6_row <= prof.ir_tbld_modp6 and tmp6_row + 3.0 * (ls_mp24 - ls_mp8) / 16.0 <= v80p.ir_tbld_modp6
 t3_dst, t3_src = 0x3F000, 0x3F800
 for i in range(128): emu.write_u64(t3_src + 8 * i, (i * 0x1234567) & 0xFFFFFFFF)
 ir_t3_8 = run("_tbld_tab3_fill_ls64_asm", [t3_dst, t3_src, 8, 0xA5A5]); ls_t3_8 = emu.last_ls64_ops
 ir_t3_16 = run("_tbld_tab3_fill_ls64_asm", [t3_dst, t3_src, 16, 0xA5A5]); ls_t3_16 = emu.last_ls64_ops
 for i in range(128): assert emu.read_u64(t3_dst + 8 * i) == (((i * 0x1234567) & 0xFFFFFFFF) ^ 0xA5A5)
 t3_8e = (ir_t3_16 - ir_t3_8) / 8.0
 assert t3_8e <= prof.ir_tbld_tab3_8e and t3_8e + 3.0 * (ls_t3_16 - ls_t3_8) / 8.0 <= v80p.ir_tbld_tab3_8e
 q0 = qs[0]; q_recip128 = (1 << 128) // q0
 ir_twg1 = run("_ntt60_tw_gen_fused_step_asm", [0x3D600, 1, 1, 1, exact_round_div(1 << 64, q0), q0, q_recip128 >> 64, q_recip128 & MASK64])
 ir_twg2 = run("_ntt60_tw_gen_fused_step_asm", [0x3D600, 9, 1, 1, exact_round_div(1 << 64, q0), q0, q_recip128 >> 64, q_recip128 & MASK64])
 assert (ir_twg2 - ir_twg1) / 8.0 <= prof.ir_tw_gen_pair
 eval5_proof = _verify_fp6_eval5_exact_integer_proof()
 xi = Fp2(1, 1, p, p - 1)
 a_b, b_b, pa_b, pb_b = 0x40000, 0x40400, 0x40800, 0x40C00
 v0_b, v1_b, v2_b, out_b, pmult_b, sq9_b = 0x41000, 0x41400, 0x41800, 0x42000, 0x42800, 0x43000
 red_b, red_b2, r_ptrs, e5_ctx = 0x44000, 0x44400, 0x44800, 0x44C00
 _w384(emu, pmult_b, p); _w384(emu, pmult_b + 64, 2 * p); _w384(emu, pmult_b + 128, 4 * p)
 emu.t_top_base = 0x3000_0000_0000_0000
 emu.t_top_p = p
 emu.write_u64(e5_ctx, pmult_b); emu.write_u64(e5_ctx + 8, emu.t_top_base)
 VA_R8, STR_R8 = 1 << 52, 1 << 55
 VA_R12, STR_R12 = 1 << 50, 1 << 40
 orig_read_u64 = emu.read_u64
 def _red_read_u64(addr: int) -> int:
  if VA_R8 <= addr < VA_R8 + 8 * STR_R8:
   off = addr - VA_R8; k = off // STR_R8; rem = off - k * STR_R8
   ck, limb = rem >> 6, (rem & 63) >> 3
   if limb >= 6: return 0
   vi = ck - (1 << 48) if (k == 7 and ck >= (1 << 47)) else ck
   return (((vi << (384 + 48 * k)) % p) >> (64 * limb)) & MASK64
  if VA_R12 <= addr < VA_R12 + 12 * STR_R12:
   off = addr - VA_R12; k = off // STR_R12; rem = off - k * STR_R12
   ck, limb = rem >> 6, (rem & 63) >> 3
   if limb >= 6: return 0
   vi = ck - (1 << 32) if (k == 11 and ck >= (1 << 31)) else ck
   return (((vi << (384 + 32 * k)) % p) >> (64 * limb)) & MASK64
  return orig_read_u64(addr)
 emu.read_u64 = _red_read_u64
 r12_ptrs = 0x44A00
 for k in range(8): emu.write_u64(r_ptrs + 8 * k, VA_R8 + k * STR_R8)
 for k in range(12): emu.write_u64(r12_ptrs + 8 * k, VA_R12 + k * STR_R12)
 n_leaf_tr = 5 if quick else 12
 ir_mul_r8_max = ir_mul_r12_max = 0
 lz_hi = p + (1 << 372) - 1
 A_cur = Fp12([Fp2(0, 0, p, p - 1) for _ in range(6)], xi)
 a_vec = [0] * 12
 for ti in range(n_leaf_tr):
  if ti == 0:
   B_cur = A_cur; b_vec = [0] * 12
  elif ti == 1:
   a_vec = [lz_hi] * 12; b_vec = [lz_hi] * 12
   A_cur = Fp12([Fp2(lz_hi % p, lz_hi % p, p, p - 1) for _ in range(6)], xi); B_cur = A_cur
  else:
   B_cur = Fp12([Fp2(rng.randrange(p), rng.randrange(p), p, p - 1) for _ in range(6)], xi)
   b_vec = [(v % p) + (p if (v % p) < (1 << 372) else 0) for v in B_cur.to_fp_vec()]
  for ci in range(12):
   _w384(emu, a_b + 64 * ci, a_vec[ci]); _w384(emu, b_b + 64 * ci, b_vec[ci])
  ins_e5, lbl_e5 = syms["_fp381_fp12_eval5x3_red8_v78_ls64_asm"]
  init_sp_e = (20 << 20) - 4096 + (ti % 4) * 16
  emu.sp = init_sp_e
  ir_m8 = emu.run(ins_e5, lbl_e5, "_fp381_fp12_eval5x3_red8_v78_ls64_asm", [red_b, a_b, b_b, r_ptrs, e5_ctx])
  assert emu.sp == init_sp_e
  ir_mul_r8_max = max(ir_mul_r8_max, ir_m8)
  red_vals = [_r384(emu, red_b + 64 * ci) for ci in range(12)]
  assert all(0 <= rv <= lz_hi for rv in red_vals)
  exp_ab = A_cur * B_cur
  assert Fp12([Fp2(red_vals[2 * k] % p, red_vals[2 * k + 1] % p, p, p - 1) for k in range(6)], xi) == exp_ab
  if ti < 2:
   emu.sp = init_sp_e
   ir_m12 = emu.run(ins_e5, lbl_e5, "_fp381_fp12_eval5x3_red12_v78_ls64_asm", [red_b2, a_b, b_b, r12_ptrs, e5_ctx])
   assert emu.sp == init_sp_e
   ir_mul_r12_max = max(ir_mul_r12_max, ir_m12)
   for ci in range(12): assert _r384(emu, red_b2 + 64 * ci) % p == red_vals[ci] % p
  a_vec = red_vals; A_cur = exp_ab
 assert ir_mul_r8_max <= prof.ir_fp12_mul_red8 and ir_mul_r12_max <= prof.ir_fp12_mul_red12
 A = Fp12([Fp2(rng.randrange(p), rng.randrange(p), p, p - 1) for _ in range(6)], xi)
 B = Fp12([Fp2(rng.randrange(p), rng.randrange(p), p, p - 1) for _ in range(6)], xi)
 c1_f2 = xi ** ((p * p - 1) // 6); f2_pows = [c1_f2 ** k for k in range(6)]
 A_conj = Fp12([A.c[k] if k % 2 == 0 else -A.c[k] for k in range(6)], xi)
 hh = A_conj * A.inv()
 g_gt = Fp12([hh.c[k] * f2_pows[k] for k in range(6)], xi) * hh
 for i, v in enumerate(g_gt.to_fp_vec()):
  vv = v % p; _w384(emu, a_b + 64 * i, vv + p if vv < (1 << 372) else vv)
 ins_sq, lbl_sq = syms["_fp381_cyclo_sqr_red8_v78_ls64_asm"]
 for sp_mod in (0, 16, 32, 48):
  init_sp_c = (20 << 20) - 4096 + sp_mod
  emu.sp = init_sp_c
  ir_sq8 = emu.run(ins_sq, lbl_sq, "_fp381_cyclo_sqr_red8_v78_ls64_asm", [red_b, a_b, pmult_b + 64, r_ptrs, emu.t_top_base])
  assert emu.sp == init_sp_c
 vals_sq2 = [_r384(emu, red_b + 64 * ci) for ci in range(12)]
 g_gt2 = g_gt * g_gt
 assert all(0 <= rv <= lz_hi for rv in vals_sq2)
 assert Fp12([Fp2(vals_sq2[2 * k] % p, vals_sq2[2 * k + 1] % p, p, p - 1) for k in range(6)], xi) == g_gt2
 ir_sq12 = run("_fp381_cyclo_sqr_red12_v78_ls64_asm", [red_b2, a_b, pmult_b + 64, r12_ptrs, emu.t_top_base])
 for ci in range(12): assert _r384(emu, red_b2 + 64 * ci) % p == vals_sq2[ci] % p
 run("_fp381_cyclo_sqr_red8_v78_ls64_asm", [red_b2, red_b, pmult_b + 64, r_ptrs, emu.t_top_base])
 vals_sq4 = [_r384(emu, red_b2 + 64 * ci) for ci in range(12)]
 assert Fp12([Fp2(vals_sq4[2 * k] % p, vals_sq4[2 * k + 1] % p, p, p - 1) for k in range(6)], xi) == g_gt2 * g_gt2
 assert ir_sq8 <= prof.ir_cyclo_sqr_red8 and ir_sq12 <= prof.ir_cyclo_sqr_red12
 emu.read_u64 = orig_read_u64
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
 for i, v in enumerate(g_gt.to_fp_vec()): _w384(emu, av_b + 48 * i, v % p)
 ir_sq9_v = run("_fp381_cyclo_sqr_9x_w11_v80_asm", [sq9_b, av_b, p_v]); assert emu.last_ls64_ops == 0
 ir_sqc_v = run("_fp381_cyclo_sqr_combine_w11_v80_asm", [out_b, sq9_b, av_b, cbias_b]); assert emu.last_ls64_ops == 0
 vals_sqv = [_r768(emu, out_b + 96 * i) for i in range(12)]
 assert Fp12([Fp2(vals_sqv[2 * k] % p, vals_sqv[2 * k + 1] % p, p, p - 1) for k in range(6)], xi) == g_gt * g_gt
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
 assert emu.last_ls64_ops == 0
 assert (ir_pre_v + 3 * ir_f6_v + ir_gl_v + ir_red8_v) <= v80p.ir_fp12_mul_red8
 assert (ir_sq9_v + ir_sqc_v + ir_red8_v) <= v80p.ir_cyclo_sqr_red8
 wsd_cert = _verify_kummer_wsd6_algebra_cert(qs)
 tp_b, tm_b, c_wb, _ = _solve_vpm_basis(p, xi)
 def _frob_b(z: Fp12, mm: int = 1) -> Fp12:
  res = z
  for _ in range(mm % 12):
   cs, cw_k = [], Fp2(1, 0, p, p - 1)
   for k in range(6):
    cs.append(Fp2(res.c[k].c0 % p, (-res.c[k].c1) % p, p, p - 1) * cw_k)
    cw_k = cw_k * c_wb
   res = Fp12(cs, xi)
  return res
 tp_fr_b = [_frob_b(tp_b, (u + 3) % 6) for u in range(6)]
 tm_fr_b = [_frob_b(tm_b, u) for u in range(6)]
 p_tab, k_in, k_u, k_m, k_m28, k_y, k_ptrs, k28_ptrs = 0x56000, 0x58000, 0x59000, 0x59800, 0x5A000, 0x5A800, 0x5B000, 0x5B800
 cmq_out, cmq_fus_out, cmq_in, hp_a, qm_a, bp_a, fk_ctx = 0x60000, 0x60800, 0x61000, 0x61800, 0x61900, 0x61B00, 0x61D00
 for kk in range(1, 7):
  _w384(emu, p_tab + (kk - 1) * 64, kk * p)
  emu.write_u64(p_tab + (kk - 1) * 64 + 48, 0); emu.write_u64(p_tab + (kk - 1) * 64 + 56, 0)
 _w384(emu, hp_a, half_p)
 for j, q in enumerate(qs):
  emu.write_s64(qm_a + 16 * j, q); emu.write_s64(qm_a + 16 * j + 8, exact_round_div(1 << 64, q))
 MUL6_VA, MUL28_VA, CMQ_VA = 1 << 52, 1 << 46, 1 << 57
 for m_i, c_i in enumerate(WSD6_SLOT_TO_C):
  for ch_i in range(9):
   emu.write_u64(k_ptrs + 128 * m_i + 8 * ch_i, MUL6_VA + (c_i * 9 + ch_i) * (1 << 50))
  emu.write_u64(k28_ptrs + 8 * m_i, MUL28_VA + c_i * (1 << 40))
 for k in range(8): emu.write_u64(bp_a + 8 * k, CMQ_VA + k * (1 << 55))
 for i, v in enumerate([p_tab, emu.t_top_base, k_ptrs, hp_a, qm_a, bp_a]):
  emu.write_u64(fk_ctx + 8 * i, v)
 def _wsd_read_u64(addr: int) -> int:
  if CMQ_VA <= addr < CMQ_VA + 8 * (1 << 55):
   off = addr - CMQ_VA; k = off // (1 << 55); rem = off - k * (1 << 55)
   row, word = rem >> 7, (rem & 127) >> 3
   if word >= 10: return 0
   q = qs[word]
   if k < 7:
    val = (row << (48 * k)) % q
   else:
    sign = (row >> 45) & 1; chunk = row & ((1 << 45) - 1)
    val = ((chunk << 336) - (p if sign else 0)) % q
   if val > (q - 1) // 2: val -= q
   return val & MASK64
  if MUL6_VA <= addr < MUL6_VA + 27 * (1 << 50):
   off = addr - MUL6_VA; slot = off // (1 << 50); rem = off - slot * (1 << 50)
   c_i, ch_i = slot // 9, slot % 9; ck = rem >> 6; limb = (rem & 63) >> 3
   if limb >= 6: return 0
   return ((((ck << (43 * ch_i)) * WSD6_CONSTS3[c_i]) % p) >> (64 * limb)) & MASK64
  if MUL28_VA <= addr < MUL28_VA + 3 * (1 << 40):
   off = addr - MUL28_VA; c_i = off // (1 << 40); rem = off - c_i * (1 << 40)
   ch_i = rem // (1 << 34); ck = (rem - ch_i * (1 << 34)) >> 6; limb = (rem & 63) >> 3
   if limb >= 6: return 0
   return ((((ck << (28 * ch_i)) * WSD6_CONSTS3[c_i]) % p) >> (64 * limb)) & MASK64
  return orig_read_u64(addr)
 emu.read_u64 = _wsd_read_u64
 k_vecs = [[0] * 12, [p - 1] * 12, [lz_hi] * 12, [lz_hi, 0] * 6, [1] + [0] * 11, [0] * 6 + [1] + [0] * 5] + [
  [rng.randrange(lz_hi + 1) for _ in range(12)] for _ in range(4 if quick else 16)
 ]
 ir_kcm_fus_max = 0
 ir_kpre_max = ir_k28_max = ir_kpst_max = 0
 ir_kpre_v = ir_k43_v = ir_kpst_v = ir_cmq48_v = 0
 for ti, xvec in enumerate(k_vecs):
  z_k = Fp12([Fp2(xvec[2 * k] % p, xvec[2 * k + 1] % p, p, p - 1) for k in range(6)], xi)
  exp_yk = [(z_k * tp_fr_b[u]).c[0].c0 % p for u in range(6)] + [(z_k * tm_fr_b[u]).c[0].c0 % p for u in range(6)]
  for j in range(12):
   _w384(emu, k_in + 64 * j, xvec[j]); emu.write_u64(k_in + 64 * j + 48, 0); emu.write_u64(k_in + 64 * j + 56, 0)
  ins_fk, lbl_fk = syms["_v78_kummer_wsd6_cmq10_48b_ls64_asm"]
  init_sp_k = (20 << 20) - 4096 + (ti % 4) * 16
  emu.sp = init_sp_k
  ir_fk = emu.run(ins_fk, lbl_fk, "_v78_kummer_wsd6_cmq10_48b_ls64_asm", [cmq_fus_out, k_in, fk_ctx])
  assert emu.sp == init_sp_k
  ir_kcm_fus_max = max(ir_kcm_fus_max, ir_fk)
  for ci, xv in enumerate(exp_yk):
   xc = xv - p if xv > half_p else xv
   for s, q in enumerate(qs):
    v_fk = emu.read_s64(cmq_fus_out + ci * 128 + 8 * s)
    assert v_fk % q == xc % q and abs(v_fk) * 2 < 3 * q
  if ti < 2:
   ir_kp = run("_v78_kummer_wsd6_pre_64b_ls64_asm", [k_u, k_in, p_tab])
   ir_km = run("_v78_kummer_wsd6_mul6_28b_64b_ls64_asm", [k_m28, k_u, k28_ptrs, emu.t_top_base])
   ir_ko = run("_v78_kummer_wsd6_post_64b_ls64_asm", [k_y, k_in, k_m28, p_tab, emu.t_top_base])
   assert [_r384(emu, k_y + 64 * k) for k in range(12)] == exp_yk
   ir_kpre_max = max(ir_kpre_max, ir_kp); ir_k28_max = max(ir_k28_max, ir_km); ir_kpst_max = max(ir_kpst_max, ir_ko)
  if ti == 0:
   for j in range(12): _w384(emu, k_in + 48 * j, xvec[j])
   ir_kpre_v = run("_v78_kummer_wsd6_pre_v80_asm", [k_u, k_in, p_tab]); assert emu.last_ls64_ops == 0
   ir_k43_v = run("_v78_kummer_wsd6_mul6_43b_v80_asm", [k_m, k_u, k_ptrs, emu.t_top_base]); assert emu.last_ls64_ops == 0
   ir_kpst_v = run("_v78_kummer_wsd6_post_v80_asm", [k_y, k_in, k_m, p_tab, emu.t_top_base]); assert emu.last_ls64_ops == 0
   assert [_r384(emu, k_y + 48 * k) for k in range(12)] == exp_yk
   ir_cmq48_v = run("_fp381_cmq10_12x_48b_128r_bar_w12_v80_asm", [cmq_out, k_y, hp_a, qm_a, bp_a]); assert emu.last_ls64_ops == 0
 emu.read_u64 = orig_read_u64
 assert ir_kcm_fus_max <= prof.ir_kummer_cmq10_48b
 assert (ir_kpre_v + ir_k43_v + ir_kpst_v + ir_cmq48_v) <= v80p.ir_kummer_cmq10_48b
 xs12 = [0, 1, half_p - 1, half_p, half_p + 1, p - 1] + [rng.randrange(p) for _ in range(6)]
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
 assert (ir_kpre_max + ir_k28_max + ir_kpst_max + ir_cmq32) <= prof.ir_kummer_cmq10_32b
 dc_cert = _verify_wsd6_dc_shift_toy(qs)
 ntt_res = verify_v76_ntt_suite(emu, syms, qs, quick=quick)
 toy_cert = _verify_3scale_bls12_toy_blind_crt10(quick=quick)
 frstar_spot = _verify_v65_frstar_uniformity_spot(quick=quick)
 tx_cert = verify_hypercube_transpose_proof()
 out = {
  "all_ok": True,
  "crt10_tab3_ls64_ir_4e": round(crt_tab3_4e, 2),
  "crt10_tab3_v80_ir_4e": round(crt_tab3_v80_4e, 2),
  "tab3_emit2_extra_ir": round(emit2_extra_meas, 2),
  "chain_hash_2w_ld64b_ir_rec": round(ch_4e_meas / 4.0, 2),
  "bls12_381_indep_q_pairs": f"{hits}/{n_pairs}",
  "bls12_381_max_quant_err_ulps": max_ulp,
  "fp12_mul_eval5x3_red8_ls64_ir": ir_mul_r8_max,
  "fp12_mul_eval5x3_red12_ls64_ir": ir_mul_r12_max,
  "cyclo_sqr_red8_ls64_ir": ir_sq8,
  "cyclo_sqr_red12_ls64_ir": ir_sq12,
  "fp12_conj_v78_ls64_ir": ir_conj,
  "fp6_eval5_exact_integer_proof": eval5_proof,
  "kummer_wsd6_selfdual_cert": wsd_cert,
  "kummer_wsd6_cmq10_48b_fused_ls64_ir": ir_kcm_fus_max,
  "kummer_wsd6_cmq10_48b_v80_total_ir": ir_kpre_v + ir_k43_v + ir_kpst_v + ir_cmq48_v,
  "kummer_wsd6_cmq10_32b_ls64_ir": ir_kpre_max + ir_k28_max + ir_kpst_max + ir_cmq32,
  "part32_1pass_h1_ir_8e": round(ir_h1_8e, 2),
  "comb_req16_1pass_ir_8e": round(ir_cr_8e, 2),
  "radix16_pass_ir_4e": round(r16_4e, 2),
  "hash_p64_k18_ir": ir_hk18,
  "tbld_cmq10_per_row_ir": round(tcmq_per_row, 2),
  "tbld_modp6_per_row_ir": round(tmp6_row, 2),
  "tbld_tab3_per_8e_ir": round(t3_8e, 2),
  "aapcs64_sp_mod64_48_all_syms_ok": True,
  "part32_nonzero_poff_scatter_bitexact": True,
  "v80_static_ls64_zero_files": v80_static_ls64,
  "toy_3scale_blind_crt10": toy_cert,
  "v65_frstar_uniformity_spot": frstar_spot,
  "transpose_proof": tx_cert,
  "audited_sym_count": len(sym_spans),
  "wsd6_dc_shift_cert": dc_cert,
 }
 out.update(ntt_res)
 return out
