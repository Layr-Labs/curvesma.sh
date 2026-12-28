"""18x W48 NEW12BF + R8_12BF + R8x8_bot NTT/DFT live emulator, zero-r8_ex seams & smulh-floor prover for bls-v106-w48 (Author: odinfree)."""
from __future__ import annotations
from fractions import Fraction
import math
import random
from typing import Dict, List, Tuple
from arm64_emu import ScalarArm64Emu
from ledger import PRIMARY_PROF, V80_PROF
from ledger_prob import BLS_P, HEADLINE_CRT_STEP, HEADLINE_D, V76_CRT10_18X_C_LIST
from v106_audit_fuse import (
 FWD12_SIGNS, S_R8_12BF,
 _center_mod as center_mod, _exact_round_div as exact_round_div,
 _find_g, _pack_inv12_r4fuse_tw, _pack_new12bf_spec, _pack_r8x8_tile_tw,
 _pack_r8_12bf_tw_grp, _py_r8_ct_ref, _py_r8_gs_ref, _py_r8x8_ref, _shoup_pair,
 add_iv, bar_pos, mul2_iv, mx_iv, neg_iv, shoup_iv, sub_iv, union_iv,
 verify_v105_fused_corners,
 verify_w48_hybrid_18x_intervals, verify_w48_r8_12bf_and_r8x8_ir_and_pro, verify_w48_seam_d_4096pt,
)
MASK64 = (1 << 64) - 1
MASK192 = (1 << 192) - 1
MASK256 = (1 << 256) - 1
def _verify_wsd6_dc_shift_toy(qs: List[int]) -> Dict:
 p = BLS_P
 PI_10 = 1
 for q in qs:
  PI_10 *= q
 assert math.gcd(PI_10, p) == 1
 m_inv = [pow(PI_10 // q, -1, q) for q in qs]
 inv8 = [pow(8, -1, q) for q in qs]
 pi10_inv_p = pow(PI_10, -1, p)
 alphas = [exact_round_div((1 << 256) * pow(q, -1, p), p) & MASK256 for q in qs]
 def crt_a(rv):
  a = 0
  for s in range(10):
   u = rv[s] & MASK64
   c0, c1a, c2a, c3a = [(alphas[s] >> (64 * k)) & MASK64 for k in range(4)]
   a = (a + ((u * c0) >> 64) + (u * c1a) + ((u * c2a) << 64) + ((u * c3a) << 128)) & MASK192
  return a
 def sdist(x, y):
  d = (x - y) & MASK192
  return d - (1 << 192) if d >= (1 << 191) else d
 N1, N2, Pl = 8, 13, 24
 Wov = 2 * N2 - 1 - Pl
 q0 = qs[0]
 rng = random.Random(2026094)
 pf = sorted({2, 3} | {df for df in range(2, 550) if (q0 // HEADLINE_CRT_STEP) % df == 0})
 g0 = next(x for x in range(2, 500) if all(pow(x, (q0 - 1) // f, q0) != 1 for f in pf))
 z12 = pow(g0, (q0 - 1) // 12, q0)
 r_ev = (q0 - pow(z12, 4, q0)) % q0
 z_od = (pow(z12, 8, q0) * pow(z12, 9, q0)) % q0
 wN, wNi = pow(g0, (q0 - 1) // N1, q0), pow(g0, -(q0 - 1) // N1, q0)
 wP, wPi = pow(g0, (q0 - 1) // Pl, q0), pow(g0, -(q0 - 1) // Pl, q0)
 def dft1(arr, w):
  n = len(arr)
  wp = [pow(w, i, q0) for i in range(n)]
  return [sum(arr[j] * wp[(i * j) % n] for j in range(n)) % q0 for i in range(n)]
 va = [[rng.randint(-p // 2, p // 2) for _ in range(12)] for _ in range(N1 * N2)]
 vb = [[rng.randint(-p // 2, p // 2) for _ in range(12)] for _ in range(N1 * N2)]
 def run3(dc_d):
  def fwd(arr, is_B):
   F = [[[0] * Pl for _ in range(N1)] for _ in range(12)]
   for n1 in range(N1):
    for n2 in range(N2):
     src = arr[n1 * N2 + n2]
     nn1 = (-n1) % N1 if is_B else n1
     nn2 = (N2 - 1 - n2) if is_B else n2
     pi = -1 if is_B else 1
     for k6 in range(6):
      rv = pow(r_ev, k6, q0)
      rd = (z_od * rv) % q0
      F[2 * k6][nn1][nn2] = (2 * sum(src[j] * pow(rv, pi * j, q0) for j in range(6))) % q0
      F[2 * k6 + 1][nn1][nn2] = (2 * sum(src[6 + j] * pow(rd, pi * j, q0) for j in range(6))) % q0
   for r in range(12):
    for n1 in range(N1):
     F[r][n1] = dft1(F[r][n1], wP)
    for p2 in range(Pl):
     col = dft1([F[r][n1][p2] for n1 in range(N1)], wN)
     for n1 in range(N1):
      F[r][n1][p2] = col[n1]
   return F
  FA, FB = fwd(va, False), fwd(vb, True)
  Fc = [
   [[(FA[r][n1][p2] * FB[r][n1][p2] * ((1 if (r // 2) % 2 == 0 else q0 - 1) if r % 2 == 0 else 1)) % q0 for p2 in range(Pl)] for n1 in range(N1)]
   for r in range(12)
  ]
  Fc[0][0][0] = (Fc[0][0][0] + dc_d) % q0
  G = [[[0] * Pl for _ in range(N1)] for _ in range(12)]
  for r in range(12):
   for n1 in range(N1):
    G[r][n1] = dft1(Fc[r][n1], wPi)
   for p2 in range(Pl):
    col = dft1([G[r][n1][p2] for n1 in range(N1)], wNi)
    for n1 in range(N1):
     G[r][n1][p2] = col[n1]
  out = {}
  for n1 in range(N1):
   for j2 in range(Wov + 1, N2 - Wov):
    m1, m2 = (N2 - 1 - j2) % Pl, (2 * N2 - 1 - j2) % Pl
    fv = [(2 * (G[r][n1][m1] + G[r][n1][m2])) % q0 for r in range(12)]
    for s in range(12):
     v = 0
     for k6 in range(6):
      rv = pow(r_ev, k6, q0)
      rd = (z_od * rv) % q0
      v = (v + fv[2 * k6] * pow(rv, -s, q0) + fv[2 * k6 + 1] * pow(rd, -s, q0)) % q0
     out[(s, n1, j2)] = (2 * v) % q0
  return out
 b0, s0 = run3(0), run3(123456789)
 invK = pow(96 * N1 * Pl, -1, q0)
 mism = 0
 for n1 in range(N1):
  for j2 in range(Wov + 1, N2 - Wov):
   for s in range(12):
    cp = cm = 0
    for o1 in range(N1):
     for o2 in range(N2):
      A, B = va[o1 * N2 + o2], vb[((o1 - n1) % N1) * N2 + ((o2 + j2) % N2)]
      for j in range(6):
       cp += A[j] * B[(j - s + 3) % 6]
       ix = (j - s) % 12
       cm += A[6 + j] * (B[6 + ix] if ix < 6 else -B[6 + ix - 6])
    if (b0[(s, n1, j2)] * invK) % q0 != (cp + cm) % q0:
     mism += 1
 diffs = {(s0[k] - b0[k]) % q0 for k in b0}
 assert mism == 0 and diffs == {(8 * 123456789) % q0}
 c0 = rng.randrange(p)
 tau_e = (((c0 * pi10_inv_p) % p) << 192) // p
 lsq = 0.5 * math.log2(HEADLINE_D) + math.log2(p) - math.log2(12.0)
 def gbig():
  return int(round(rng.gauss(0.0, 1.0) * (2.0 ** (lsq - int(lsq))) * (2.0 ** 40))) << (int(lsq) - 40)
 md = mt = 0
 for ti in range(200):
  rt = 0 if ti < 20 else (p - 1 if ti < 40 else rng.randrange(p))
  c1, c2 = rt + p * gbig(), rt + p * gbig()
  def rc(ci, cv):
   return [((ci * m_inv[s]) % q + 8 * ((cv * m_inv[s] * inv8[s]) % q)) % q + rng.randint(4, 32) * q for s, q in enumerate(qs)]
  a1, a2, a1p, a2p = crt_a(rc(c1, 0)), crt_a(rc(c2, 0)), crt_a(rc(c1, c0)), crt_a(rc(c2, c0))
  md = max(md, abs(sdist((a2p - a1p) & MASK192, (a2 - a1) & MASK192)))
  mt = max(mt, abs(sdist((a1p - a1) & MASK192, tau_e)))
 assert md <= 18 and mt <= 18
 return {
  "toy_outputs": len(b0), "mismatches": mism, "unique_shifts": len(diffs),
  "max_d_ulp": md, "max_tau_ulp": mt, "gcd_pi10_p": 1,
  "tv_ub_log2": -156, "dc_pad_q": 0.5, "all_pass": True,
 }
def _verify_ct_inv_3d_and_tab3_moment(q: int, g: int) -> Dict:
 def br8(x: int, nd: int) -> int:
  r = 0
  for _ in range(nd):
   r = (r << 3) | (x & 7)
   x >>= 3
  return r
 def ct_inv(Xb: List[int], M: int, wMi: int, a_in: int, chk_u: bool = False) -> List[int]:
  nd = (M.bit_length() - 1) // 3
  w8i = pow(wMi, M // 8, q)
  arr = list(Xb)
  for s in range(nd):
   m = 1 << (3 * s)
   ast = pow(a_in, 1 << (3 * (nd - 1 - s)), q)
   ws = pow(wMi, M // (8 * m), q)
   if s == 0 and chk_u:
    assert ast == 1
   out = list(arr)
   step = 8 * m
   for blk in range(0, M, step):
    for j in range(m):
     base = (ast * pow(ws, j, q)) % q
     r = [(arr[blk + j + k * m] * pow(base, k, q)) % q for k in range(8)]
     for u in range(8):
      out[blk + j + u * m] = sum(r[k] * pow(w8i, (u * k) % 8, q) for k in range(8)) % q
   arr = out
  return arr
 rng = random.Random(7676)
 Ld = 768
 Wd = pow(g, (q - 1) // Ld, q)
 Wid = pow(Wd, -1, q)
 W3i = pow(Wid, 256, q)
 W256i = pow(Wid, 3, q)
 W4i = pow(W256i, 64, q)
 a = [rng.randrange(q) for _ in range(Ld)]
 b = [rng.randrange(q) for _ in range(Ld)]
 def dft768(x: List[int]) -> List[int]:
  W3 = pow(Wd, 256, q)
  W256 = pow(Wd, 3, q)
  T = [[sum(x[(256 * n3 + 513 * n256) % Ld] * pow(W3, (n3 * k3) % 3, q) for n3 in range(3)) % q for n256 in range(256)] for k3 in range(3)]
  Y = [0] * Ld
  for k3 in range(3):
   R = [[sum(T[k3][16 * r + c] * pow(W256, (16 * r * kr) % 256, q) for r in range(16)) % q for c in range(16)] for kr in range(16)]
   for kr in range(16):
    for kc in range(16):
     k256 = kr + 16 * kc
     Y[(256 * k3 + 513 * k256) % Ld] = sum(R[kr][c] * pow(W256, (c * k256) % 256, q) for c in range(16)) % q
  return Y
 YA, YB = dft768(a), dft768(b)
 C = [(YA[k] * YB[k]) % q for k in range(Ld)]
 Ca = [[[[C[(256 * k3 + 513 * (k4 + 4 * ko1 + 32 * ko2)) % Ld] for ko2 in range(8)] for ko1 in range(8)] for k4 in range(4)] for k3 in range(3)]
 T2 = [[[ct_inv(Ca[k3][k4][ko1], 8, pow(W256i, 32, q), 1, True) for ko1 in range(8)] for k4 in range(4)] for k3 in range(3)]
 T1 = [[[[0] * 8 for _ in range(8)] for _ in range(4)] for _ in range(3)]
 for o2 in range(8):
  ai = pow(W256i, 4 * o2, q)
  for k3 in range(3):
   for k4 in range(4):
    res = ct_inv([T2[k3][k4][ko1][o2] for ko1 in range(8)], 8, pow(W256i, 32, q), ai)
    for o1 in range(8):
     T1[k3][k4][o1][o2] = res[o1]
 Vd = [0] * Ld
 inv2Ld = pow(2 * Ld, -1, q)
 for o1 in range(8):
  for o2 in range(8):
   twb = pow(W256i, o2 + 8 * o1, q)
   M12 = [[(T1[k3][k4][o1][o2] * pow(twb, k4, q)) % q for k4 in range(4)] for k3 in range(3)]
   A4 = [[sum(M12[k3][k4] * pow(W4i, (c4 * k4) % 4, q) for k4 in range(4)) % q for c4 in range(4)] for k3 in range(3)]
   for c3 in range(3):
    for c4 in range(4):
     Vd[(256 * c3 + 513 * (o2 + 8 * o1 + 64 * c4)) % Ld] = (2 * sum(A4[k3][c4] * pow(W3i, (c3 * k3) % 3, q) for k3 in range(3)) * inv2Ld) % q
 for idx in range(0, Ld, 37):
  assert Vd[idx] == sum(a[j] * b[(idx - j) % Ld] for j in range(Ld)) % q
 L3 = 3072
 W3k = pow(g, (q - 1) // L3, q)
 W3ki = pow(W3k, -1, q)
 W1024i = pow(W3ki, 3, q)
 a3 = [rng.randrange(q) for _ in range(L3)]
 b3 = [rng.randrange(q) for _ in range(L3)]
 def dft3072(x: List[int]) -> List[int]:
  W3f = pow(W3k, 1024, q)
  W1024 = pow(W3k, 3, q)
  W64 = pow(W1024, 16, q)
  T = [[sum(x[(1024 * n3 + 2049 * n1024) % L3] * pow(W3f, (n3 * k3) % 3, q) for n3 in range(3)) % q for n1024 in range(1024)] for k3 in range(3)]
  Y = [0] * L3
  for k3 in range(3):
   R = [[sum(T[k3][16 * r + c] * pow(W64, (r * kr) % 64, q) for r in range(64)) % q for c in range(16)] for kr in range(64)]
   for kr in range(64):
    for kc in range(16):
     k1024 = kr + 64 * kc
     Y[(1024 * k3 + 2049 * k1024) % L3] = sum(R[kr][c] * pow(W1024, (c * k1024) % 1024, q) for c in range(16)) % q
  return Y
 Y3A, Y3B = dft3072(a3), dft3072(b3)
 C3 = [(Y3A[k] * Y3B[k]) % q for k in range(L3)]
 W512i = pow(W1024i, 2, q)
 W8i = pow(W512i, 64, q)
 Z6 = [[[[[0] * 8 for _ in range(8)] for _ in range(8)] for _ in range(2)] for _ in range(3)]
 for k3 in range(3):
  for k2 in range(2):
   U2b = [[[0] * 8 for _ in range(8)] for _ in range(8)]
   for p1 in range(8):
    for p2a in range(8):
     vec = [C3[(1024 * k3 + 2049 * (k2 + 2 * (p1 + 8 * p2a + 64 * p2b))) % L3] for p2b in range(8)]
     for n1 in range(8):
      U2b[n1][p2a][p1] = sum(vec[p2b] * pow(W8i, (n1 * p2b) % 8, q) for p2b in range(8)) % q
   for n1 in range(8):
    for p1 in range(8):
     res2a = ct_inv([U2b[n1][p2a][p1] for p2a in range(8)], 8, W8i, pow(W512i, 8 * n1, q))
     for n2a in range(8):
      U2b[n1][n2a][p1] = res2a[n2a]
    for n2a in range(8):
     res1 = ct_inv([U2b[n1][n2a][p1] for p1 in range(8)], 8, W8i, pow(W512i, n1 + 8 * n2a, q))
     for n2b in range(8):
      Z6[k3][k2][n2b][n2a][n1] = res1[n2b]
 V3 = [0] * L3
 inv2L3 = pow(2 * L3, -1, q)
 W3p = pow(W3i, -1, q)
 D3_v81 = (W3i - W3p) % q
 for n2b in range(8):
  for n2a in range(8):
   for n1 in range(8):
    n512 = n1 + 8 * n2a + 64 * n2b
    w_n = pow(W1024i, n512, q)
    xe0, xe1, xe2 = Z6[0][0][n2b][n2a][n1], Z6[1][0][n2b][n2a][n1], Z6[2][0][n2b][n2a][n1]
    se, de = (xe1 + xe2) % q, (xe1 - xe2) % q
    dwe = (de * D3_v81) % q
    e0, t0e = (2 * (xe0 + se)) % q, (2 * xe0 - se) % q
    ev = [e0, (t0e + dwe) % q, (t0e - dwe) % q]
    xo0, xo1, xo2 = Z6[0][1][n2b][n2a][n1], Z6[1][1][n2b][n2a][n1], Z6[2][1][n2b][n2a][n1]
    x0w, sow, dwo = (xo0 * w_n) % q, ((xo1 + xo2) * w_n) % q, ((xo1 - xo2) * ((D3_v81 * w_n) % q)) % q
    o0, t0o = (2 * (x0w + sow)) % q, (2 * x0w - sow) % q
    od = [o0, (t0o + dwo) % q, (t0o - dwo) % q]
    for c3 in range(3):
     V3[(1024 * c3 + 2049 * n512) % L3] = ((ev[c3] + od[c3]) * inv2L3) % q
     V3[(1024 * c3 + 2049 * (n512 + 512)) % L3] = ((ev[c3] - od[c3]) * inv2L3) % q
 for idx in range(0, L3, 193):
  assert V3[idx] == sum(a3[j] * b3[(idx - j) % L3] for j in range(L3)) % q
 for t_i in range(8):
  qv = {(x, y, z): (0.5 if t_i == 0 else rng.random()) for x in range(3) for y in range(3) for z in range(3)}
  mu = sum(qv.values())
  ks = list(qv.keys())
  lhs = 0.0
  q75 = {k: v ** 0.75 for k, v in qv.items()}
  for r1 in ks:
   a0, a1, a2 = r1
   qa = q75[r1]
   for r2 in ks:
    if r2 == r1:
     continue
    b0, b1, b2 = r2
    qab = qa * q75[r2]
    for r3 in ks:
     if r3 == r1 or r3 == r2:
      continue
     c0, c1, c2 = r3
     d0 = c0 if a0 == b0 else (b0 if a0 == c0 else (a0 if b0 == c0 else -1))
     if d0 < 0:
      continue
     d1 = c1 if a1 == b1 else (b1 if a1 == c1 else (a1 if b1 == c1 else -1))
     if d1 < 0:
      continue
     d2 = c2 if a2 == b2 else (b2 if a2 == c2 else (a2 if b2 == c2 else -1))
     if d2 < 0:
      continue
     r4 = (d0, d1, d2)
     if r4 != r1 and r4 != r2 and r4 != r3:
      lhs += qab * q75[r3] * q75[r4]
  assert lhs <= (3 ** 3 - 3) * mu * mu + 1e-9
 _q512 = 272 * HEADLINE_CRT_STEP + 1
 _g512 = next(gg for gg in range(2, 200) if all(pow(gg, (_q512 - 1) // pf, _q512) != 1 for pf in (2, 3, 17)))
 _w512 = pow(_g512, (_q512 - 1) // 512, _q512)
 _wi512 = pow(_w512, -1, _q512)
 _w8f = pow(_w512, 64, _q512)
 _w8i = pow(_wi512, 64, _q512)
 _wf = [[pow(_w8f, r * cc, _q512) for cc in range(8)] for r in range(8)]
 _wi = [[pow(_w8i, r * cc, _q512) for cc in range(8)] for r in range(8)]
 _br = [br8(i, 3) for i in range(512)]
 _u5 = [rng.randrange(_q512) for _ in range(512)]
 _t5 = [rng.randrange(_q512) for _ in range(512)]
 _U5 = [_u5[_br[i]] for i in range(512)]
 _T5 = [_t5[_br[i]] for i in range(512)]
 for _k in range(3):
  _st = 1 << (3 * _k)
  _m = _st * 8
  _wm = pow(_w512, 512 // _m, _q512)
  _tws = [[pow(_wm, _j * r, _q512) for r in range(8)] for _j in range(_st)]
  for _arr in (_U5, _T5):
   for _i in range(0, 512, _m):
    for _j in range(_st):
     _tw = _tws[_j]
     _v = [(_arr[_i + _j + r * _st] * _tw[r]) % _q512 for r in range(8)]
     for r in range(8):
      _row = _wf[r]
      _arr[_i + _j + r * _st] = sum(_v[cc] * _row[cc] for cc in range(8)) % _q512
 _P5 = [(_U5[i] * _T5[i]) % _q512 for i in range(512)]
 for _k in range(3):
  _st = 1 << (3 * _k)
  _m = _st * 8
  _wm = pow(_wi512, 512 // _m, _q512)
  _tws = [[pow(_wm, _j * r, _q512) for r in range(8)] for _j in range(_st)]
  for _i in range(0, 512, _m):
   for _j in range(_st):
    _tw = _tws[_j]
    _ix = [_br[_i + _j + r * _st] for r in range(8)]
    _v = [(_P5[_ix[r]] * _tw[r]) % _q512 for r in range(8)]
    for r in range(8):
     _row = _wi[r]
     _P5[_ix[r]] = sum(_v[cc] * _row[cc] for cc in range(8)) % _q512
 _inv512 = pow(512, -1, _q512)
 for _idx in range(0, 512, 32):
  _ref = sum(_u5[j] * _t5[(_idx - j) % 512] for j in range(512)) % _q512
  assert (_P5[_br[_idx]] * _inv512) % _q512 == _ref, "ALL-CT ip2b 512-pt cyclic conv mismatch!"
 return {
  "ct_inv_768_bitexact": True,
  "allct_3072_bitexact": True,
  "allct_ip2b_512pt_conv_ok": True,
  "tab3_boxnorm_4th_moment_ok": True,
 }
_AUDIT_IDFT6_ODD_UNREDUCED = False
_AUDIT_GS_Y0_NOBAR_B0 = False
_AUDIT_DC_PAD_Q = 0.5
def step_dft6_3in_bar024(qv, H, a_iv):
 s02, d02 = add_iv(a_iv, a_iv), sub_iv(a_iv, a_iv)
 t2 = shoup_iv(a_iv, H, False)
 e2, e1 = sub_iv(d02, t2), add_iv(a_iv, t2)
 y0_raw = add_iv(s02, a_iv)
 y0 = bar_pos(y0_raw, qv)
 y1 = sub_iv(y0, mul2_iv(a_iv))
 neg_a1 = neg_iv(a_iv)
 t1 = shoup_iv(a_iv, H, False)
 o1 = sub_iv(neg_a1, t1)
 u4, u5 = add_iv(e1, o1), sub_iv(e1, o1)
 y4, y5 = bar_pos(u4, qv), u5
 u2, u3 = add_iv(e2, t1), sub_iv(e2, t1)
 y2, y3 = bar_pos(u2, qv), u3
 tw_c2 = shoup_iv(d02, H, False)
 e1_c2 = sub_iv(tw_c2, a_iv)
 e2_tmp = add_iv(a_iv, tw_c2)
 e2_c2 = neg_iv(e2_tmp)
 u2_c2 = add_iv(e1_c2, a_iv)
 y2_c2 = bar_pos(u2_c2, qv)
 y3_c2 = sub_iv(y2_c2, mul2_iv(a_iv))
 u4_c2 = add_iv(e2_c2, a_iv)
 y4_c2 = bar_pos(u4_c2, qv)
 y5_c2 = sub_iv(y4_c2, mul2_iv(a_iv))
 pk = mx_iv(
  a_iv, mul2_iv(a_iv), s02, d02, t2, e2, e1, y0_raw, y0, y1, neg_a1, t1, mul2_iv(t1),
  o1, mul2_iv(o1), u4, u5, y4, y5, u2, u3, y2, y3, tw_c2, e1_c2, e2_tmp, e2_c2,
  u2_c2, y2_c2, y3_c2, u4_c2, y4_c2, y5_c2,
 )
 return pk, union_iv(y0, y2, y4, y2_c2, y4_c2), union_iv(y1, y3, y5, y3_c2, y5_c2)
def step_dft6_4in_bar0(qv, H, a_iv):
 s02, d02 = add_iv(a_iv, a_iv), sub_iv(a_iv, a_iv)
 t2 = shoup_iv(a_iv, H, False)
 e2, e1 = sub_iv(d02, t2), add_iv(a_iv, t2)
 s13, d31 = add_iv(a_iv, a_iv), sub_iv(a_iv, a_iv)
 t1 = shoup_iv(a_iv, H, False)
 o1 = sub_iv(d31, t1)
 u4, u5 = add_iv(e1, o1), sub_iv(e1, o1)
 y4, y5 = shoup_iv(u4, H, False), shoup_iv(u5, H, False)
 o2 = add_iv(a_iv, t1)
 u2, u3 = add_iv(e2, o2), sub_iv(e2, o2)
 y2, y3 = shoup_iv(u2, H, False), shoup_iv(u3, H, False)
 u0, y1 = add_iv(s02, s13), sub_iv(s02, s13)
 y0 = bar_pos(u0, qv)
 pk = mx_iv(a_iv, mul2_iv(a_iv), s02, d02, t2, e2, e1, s13, d31, t1, o1, u4, u5, y4, y5, o2, u2, u3, y2, y3, u0, y1, y0)
 return pk, union_iv(y0, y2, y4), union_iv(y1, y3, y5)
def _verify_v94_crt10_3alpha() -> int:
 _p = BLS_P
 _qs = [c * HEADLINE_CRT_STEP + 1 for c in V76_CRT10_18X_C_LIST]
 _pi = 1
 for _q in _qs:
  _pi *= _q
 _m256 = (1 << 256) - 1
 _m192 = (1 << 192) - 1
 _mi = [pow(_pi // _q, -1, _q) for _q in _qs]
 _a1 = [exact_round_div((1 << 256) * pow(_q, -1, _p), _p) & _m256 for _q in _qs]
 _a4 = [exact_round_div((1 << 256) * ((4 * pow(_q, -1, _p)) % _p), _p) & _m256 for _q in _qs]
 _am2 = [exact_round_div((1 << 256) * ((-2 * pow(_q, -1, _p)) % _p), _p) & _m256 for _q in _qs]
 def _ca(_u, _al):
  _ac = 0
  for _s in range(10):
   _cs = [(_al[_s] >> (64 * _k)) & 0xFFFFFFFFFFFFFFFF for _k in range(4)]
   _ac = (_ac + ((_u[_s] * _cs[0]) >> 64) + _u[_s] * _cs[1] + (_u[_s] * _cs[2] << 64) + (_u[_s] * _cs[3] << 128)) & _m192
  return _ac
 def _sd(_x, _y):
  _d = (_x - _y) & _m192
  return _d - (1 << 192) if _d >= (1 << 191) else _d
 _rg = random.Random(20269810)
 _mx = 0
 for _ in range(32):
  _c1 = _rg.randrange(_pi)
  _c2 = _rg.randrange(_pi // _p) * _p + (_c1 % _p)
  _t1 = [_rg.randint(2, 34) for _ in _qs]
  _t2 = [_rg.randint(2, 34) for _ in _qs]
  _r = _ca([((4 * _c1 * _m) % _q) + _t * _q for _q, _m, _t in zip(_qs, _mi, _t1)], _a1)
  _q4 = _ca([((_c2 * _m) % _q) + _t * _q for _q, _m, _t in zip(_qs, _mi, _t2)], _a4)
  _q2 = _ca([((-2 * _c2 * _m) % _q) + _t * _q for _q, _m, _t in zip(_qs, _mi, _t2)], _am2)
  _mx = max(_mx, abs(_sd(_q4, _r)), abs(_sd(_q2, _r)))
 assert _mx <= 18, f"v98 3alpha CRT10 err={_mx} > 18"
 return _mx
def _verify_live_zero_f2_seams(emu: ScalarArm64Emu, run, q: int, g: int, qs: List[int], quick: bool = True) -> Dict:
 rng = random.Random(20269405)
 mu = exact_round_div(1 << 64, q)
 Ld = 768
 Wd = pow(g, (q - 1) // Ld, q)
 Wid = pow(Wd, -1, q)
 W3i = pow(Wid, 256, q)
 W3p = pow(W3i, -1, q)
 W256i = pow(Wid, 3, q)
 W4i = pow(W256i, 64, q)
 w8i = pow(W256i, 32, q)
 w4i_8 = pow(w8i, 2, q)
 seam_spec, seam_tw, seam_buf, seam_out, s12_a, tw12_a = 0xA0000, 0xA0400, 0xA4000, 0xB4000, 0xA0200, 0xA0300
 # Seam A (W48 ZERO r8_ex!): io2 (r8_12bf_r8bf) -> io1 (r8_12bf_pos/neg1, NO exit!) -> inv12_r4fuse_u32 (o1<4) & inv12_r4fuse_neg_u32 (o1>=4)!
 for i, sv in enumerate([q, mu]):
  emu.write_s64(seam_spec + 8 * i, sv)
 for i, sv in enumerate([q, mu, *_shoup_pair((-W4i) % q, q, False), *_shoup_pair((W3i - W3p) % q, q, False)]):
  emu.write_s64(s12_a + 8 * i, sv)
 inp = [[[[rng.randint(-q, q) for _ in range(8)] for _ in range(12)] for _ in range(8)] for _ in range(8)]
 for ko1 in range(8):
  _sg_in = S_R8_12BF[ko1]
  for ko2 in range(8):
   bc = seam_buf + (ko1 * 8 + ko2) * 768
   for k12 in range(12):
    for ln in range(8):
     emu.write_s64(bc + 64 * k12 + 8 * ln, _sg_in * inp[ko1][ko2][k12][ln])
 for gi in range(8):
  _pack_r8_12bf_tw_grp(emu, seam_tw + gi * 128, 1, w8i, w4i_8, q, gi >= 4)
 run("_ntt60_v106_18x_r8_12bf_nobar_r8bf_ls64_asm", [seam_buf, 12, 768, seam_tw, seam_spec, 8])
 for o2 in range(8):
  _is_n = o2 >= 4
  ai = pow(W256i, 4 * o2, q)
  _pack_r8_12bf_tw_grp(emu, seam_tw, ai, w8i, w4i_8, q, _is_n)
  _io1_s = "_ntt60_v106_18x_r8_12bf_nobar_neg1_ls64_asm" if _is_n else "_ntt60_v106_18x_r8_12bf_nobar_pos_ls64_asm"
  run(_io1_s, [seam_buf + o2 * 768, 12, 6144, seam_tw, seam_spec, 1])
 for o1 in range(8):
  # io1 outputs S_R8_12BF: o1 in 0..3 are +1 rows (-> inv12_r4fuse), o1 in 4..7 are -1 rows (-> inv12_r4fuse_neg)!
  _i12_s = "_ntt60_v106_18x_inv12_r4fuse_neg_crt10_aosoa8_640_u32_ls64_asm" if o1 >= 4 else "_ntt60_v106_18x_inv12_r4fuse_crt10_aosoa8_640_u32_ls64_asm"
  for o2 in range(8):
   twb = pow(W256i, o2 + 8 * o1, q)
   _pack_inv12_r4fuse_tw(emu, tw12_a, twb, W4i, q)
   run(_i12_s, [seam_buf + (o1 * 8 + o2) * 768, 1, s12_a, seam_out + (o1 * 8 + o2) * 12 * 640, tw12_a])
 for ln in range(8):
  T2 = [[[sum((inp[ko1][ko2][k12][ln] % q) * pow(w8i, (o2 * ko2) % 8, q) for ko2 in range(8)) % q for o2 in range(8)] for ko1 in range(8)] for k12 in range(12)]
  for o1 in range(8):
   for o2 in range(8):
    ai = pow(W256i, 4 * o2, q)
    T1_c = [sum(((T2[k12][ko1][o2] * pow(ai, ko1, q)) % q) * pow(w8i, (o1 * ko1) % 8, q) for ko1 in range(8)) % q for k12 in range(12)]
    twb = pow(W256i, o2 + 8 * o1, q)
    M12 = [[(T1_c[(4 * k3 + 3 * k4) % 12] * pow(twb, k4, q)) % q for k4 in range(4)] for k3 in range(3)]
    A4 = [[sum(M12[k3][k4] * pow(W4i, (c4 * k4) % 4, q) for k4 in range(4)) % q for c4 in range(4)] for k3 in range(3)]
    co = seam_out + (o1 * 8 + o2) * 12 * 640
    for c3 in range(3):
     for c4 in range(4):
      got = emu.read_u64(co + 640 * ((8 * c3 + 9 * c4) % 12) + 8 * ln)
      exp = (2 * sum(A4[k3][c4] * pow(W3i, (c3 * k3) % 3, q) for k3 in range(3))) % q
      assert 0.8 * q < got < 35.5 * q and (((2 * got) % q == exp) if c3 == 0 else ((-got) % q == exp)), f"Seam A mismatch o1={o1} o2={o2}"
 # Seam B (W48): r8x8_bot_pb_pos_u32 -> idft6_u32 (bar2 & nobar_x0)
 s3_a, tw8_a, bp_tw, b_buf = 0xA0500, 0xA0600, 0xA1000, 0xA2000
 w6 = pow(g, (q - 1) // 6, q)
 w6i = pow(w6, -1, q)
 w8f = pow(g, (q - 1) // 8, q)
 w4f = pow(w8f, 2, q)
 d3_id6 = (W3i - W3p) % q
 for i, sv in enumerate([q, mu, *_shoup_pair((-d3_id6) % q, q, False)]):
  emu.write_s64(s3_a + 8 * i, sv)
 w_lanes = [pow(g, (q - 1) // 1024 * (17 + 13 * l), q) for l in range(64)]
 for v_i in range(8):
  for l in range(8):
   wl = w_lanes[8 * v_i + l]
   wd3l = (wl * d3_id6) % q
   wc_w, sh_w = _shoup_pair(wl, q, False)
   wc_d, sh_d = _shoup_pair(wd3l, q, False)
   emu.write_s64(tw8_a + v_i * 256 + 16 * l, wc_w)
   emu.write_s64(tw8_a + v_i * 256 + 16 * l + 8, sh_w)
   emu.write_s64(tw8_a + v_i * 256 + 128 + 16 * l, wc_d)
   emu.write_s64(tw8_a + v_i * 256 + 128 + 16 * l + 8, sh_d)
 sw_up = pow(g, (q - 1) // 64 * 5, q)
 sw_lo = [pow(g, (q - 1) // 64 * (k * 3 + 7), q) for k in range(8)]
 _pack_r8x8_tile_tw(emu, bp_tw, sw_up, sw_lo, w8f, w4f, q, False)
 in_perm, out_perm = [0, 3, 4, 1, 2, 5], [0, 3, 2, 5, 4, 1]
 for id6_sym in ("_ntt60_v106_idft6_nolsl_fold_bar2_u32_ls64_asm", "_ntt60_v106_idft6_nolsl_fold_nobar_x0_u32_ls64_asm"):
  raw_in = [[rng.randint(-2 * q, 2 * q) for _ in range(64)] for _ in range(6)]
  for sl in range(6):
   for k in range(64):
    emu.write_s64(b_buf + sl * 512 + 8 * k, raw_in[sl][k])
   run("_ntt60_v106_18x_r8x8_bot_pb_pos_u32_ls64_asm", [b_buf + sl * 512, 1, seam_spec, bp_tw])
  run(id6_sym, [b_buf, 8, 512, s3_a, tw8_a, 0, 12])
  post_ip1 = [_py_r8x8_ref(raw_in[sl], sw_up, sw_lo, w8f, q) for sl in range(6)]
  for l in range(64):
   X_nat = [0] * 6
   for sl, k_nat in enumerate(in_perm):
    v_s = post_ip1[sl][l]
    X_nat[k_nat] = (v_s * w_lanes[l]) % q if (k_nat & 1) else v_s
   y_exp = [(2 * sum(X_nat[k] * pow(w6i, (j * k) % 6, q) for k in range(6))) % q for j in range(6)]
   for sl, j_nat in enumerate(out_perm):
    if j_nat == 3:
     continue
    got = emu.read_s64(b_buf + sl * 512 + 8 * l)
    assert (((2 * got) % q == y_exp[j_nat]) if j_nat == 0 else ((-got) % q == y_exp[j_nat]))
 # Seam C (W48): Live 512-element zero-shim 3-stage pipeline:
 # r8x8_bot_pb_u32 (8 tiles each A,B -> S_R8_12BF) -> NEW12BF_pw_mont_tr8_u128 (n_pairs=32, row_str=512 -> S_R8_12BF)
 # -> r8_12bf_nobar_r8bf (nv=1, st_b=64, ng=8, #0xF0F0 -> S_R8_12BF)!
 c_buf_a, c_buf_b, c_out = 0x260000, 0x262000, 0x264000
 c_tw88, c_tw8, c_sp = 0x7A000, 0x7E000, 0x70200
 c_A = [[rng.randint(-2 * q, 2 * q) for _ in range(64)] for _ in range(8)]
 c_B = [[rng.randint(-2 * q, 2 * q) for _ in range(64)] for _ in range(8)]
 c_wup = [pow(g, (q - 1) // 64 * ((t * 5 + 3) % 63 + 1), q) for t in range(8)]
 c_wlo = [[pow(g, (q - 1) // 64 * ((t * 7 + k * 3 + 5) % 63 + 1), q) for k in range(8)] for t in range(8)]
 emu.write_s64(c_sp, q)
 emu.write_s64(c_sp + 8, mu)
 for t in range(8):
  isn_t = (t & 7) >= 4
  _pack_r8x8_tile_tw(emu, c_tw88 + t * 1024, c_wup[t], c_wlo[t], w8f, w4f, q, isn_t)
  for k in range(64):
   emu.write_s64(c_buf_a + t * 512 + 8 * k, -c_A[t][k] if isn_t else c_A[t][k])
   emu.write_s64(c_buf_b + t * 512 + 8 * k, -c_B[t][k] if isn_t else c_B[t][k])
 run("_ntt60_v106_18x_r8x8_bot_pb_u32_ls64_asm", [c_buf_a, 8, c_sp, c_tw88], sp_mod=16)
 run("_ntt60_v106_18x_r8x8_bot_pb_u32_ls64_asm", [c_buf_b, 8, c_sp, c_tw88], sp_mod=32)
 w8i_s = pow(w8f, -1, q)
 w4i_s = pow(w4f, -1, q)
 for i, sv in enumerate(_pack_new12bf_spec(q, mu, w8i_s, w4i_s, is_neg=False)):
  emu.write_s64(c_sp + 8 * i, sv)
 q_inv_c = pow(q, -1, 1 << 64)
 r_inv_c = pow(1 << 64, -1, q)
 run("_ntt60_v106_18x_pw_mont_12bf_tr8_u128_ls64_asm", [c_out, c_buf_a, c_buf_b, 32, c_sp, q_inv_c, 512], sp_mod=48)
 c_bts = [pow(g, (q - 1) // 64 * (gi * 3 + 1), q) for gi in range(8)]
 emu.write_s64(c_sp, q)
 emu.write_s64(c_sp + 8, mu)
 for gi in range(8):
  _pack_r8_12bf_tw_grp(emu, c_tw8 + gi * 128, c_bts[gi], w8i_s, w4i_s, q, gi >= 4)
 run("_ntt60_v106_18x_r8_12bf_nobar_r8bf_ls64_asm", [c_out, 1, 64, c_tw8, c_sp, 8], sp_mod=0)
 fA_c = [v for t in range(8) for v in _py_r8x8_ref(c_A[t], c_wup[t], c_wlo[t], w8f, q)]
 fB_c = [v for t in range(8) for v in _py_r8x8_ref(c_B[t], c_wup[t], c_wlo[t], w8f, q)]
 pw_ref_c = [[0] * 64 for _ in range(8)]
 for rp in range(64):
  vr = [(fA_c[8 * rp + k] * fB_c[8 * rp + k] * r_inv_c) % q for k in range(8)]
  er = _py_r8_gs_ref(vr, [1] * 7, w8i_s, q)
  for gi in range(8):
   pw_ref_c[gi][rp] = er[gi]
 c_tw_exp = (4, 2, 6, 1, 5, 3, 7)
 H_c = ((1 << 63) - 1) / q
 seam_c_checked = 0
 for gi in range(8):
  tr = [pow(c_bts[gi], e, q) for e in c_tw_exp]
  for l in range(8):
   e8 = _py_r8_ct_ref([pw_ref_c[gi][l + 8 * k] for k in range(8)], tr, w8i_s, q)
   for k in range(8):
    gv = emu.read_s64(c_out + 8 * (gi * 64 + l + 8 * k))
    assert (S_R8_12BF[k] * gv) % q == e8[k] and abs(gv) < H_c * q, f"Seam C mismatch gi={gi} l={l} k={k}"
    seam_c_checked += 1
 seam_c_ok = (seam_c_checked == 512)
 assert seam_c_ok
 # Seam D (W48): 4096-pt NEW12BF_untw_u64 -> r8_12bf_r8bf (nv8) -> r8x8_bot_bp_pos_u32 (ALL 10 primes in full mode!)
 seam_d_res = verify_w48_seam_d_4096pt(emu, run, V76_CRT10_18X_C_LIST, qs, seam_spec, quick=quick)
 return {
  "seam_a_io2_io1_zero_r8ex_inv12_neg_6144e_ok": True,
  "seam_b_ip1_r8x8_pos_idft6_u32_zero_shim_384e_ok": True,
  "seam_c_r8x8_pw_12bf_ip2b_ok": seam_c_ok,
  "seam_c_elements_verified": seam_c_checked,
  "seam_d_w48_hybrid_4096pt_new12bf_r8_r8x8_bitexact": seam_d_res["ok"],
  "seam_d_w48_detail": seam_d_res,
  "v98_crt10_3alpha_max_da_ulp": _verify_v94_crt10_3alpha(),
 }
def verify_v105_ntt_suite(emu: ScalarArm64Emu, syms: Dict[str, Tuple], qs: List[int], quick: bool = True) -> Dict:
 prof = PRIMARY_PROF
 v80p = V80_PROF
 rng = random.Random(20269445)
 def run(sym: str, args: List[int], sp_mod: int = 48) -> int:
  ins, lbl = syms[sym]
  init_sp = (len(emu.mem) - 4096) + sp_mod
  emu.sp = init_sp
  ir = emu.run(ins, lbl, sym, args)
  assert emu.sp == init_sp, f"SP mismatch after {sym}"
  return ir
 spec_a, tw_a, buf_a, out_a = 0x70000, 0x71000, 0x140000, 0x200000
 max_ct_bar_q = max_ct_nb_p_q = max_ub4_q = max_ub5_q = 0.0
 ir_r8_ct_bar = ir_r8_ct_nb_p = ir_r8_ct_bar_nv8 = ir_r8_ct_nb_p_nv8 = 0.0
 ir_ct_untw = ir_ub4 = ir_ub5 = ir_ub4n = ir_ub5n = 0.0
 ir_pw_ct = ir_idft6 = ir_idft6_nb = ir_fold_sub2 = ir_d6_3 = ir_d6_4 = ir_fwd12 = ir_inv12 = ir_inv12_n = 0.0
 ir_fold_surv = id6_max_q = 0.0
 i12_min_q = 1e9
 i12_max_q = 0.0
 ctinv_cert = seam_cert = w45_r8_r444_ir = None
 for p_idx, (c, q) in enumerate(zip(V76_CRT10_18X_C_LIST, qs)):
  mu = exact_round_div(1 << 64, q)
  g = _find_g(c, q)
  w8 = pow(g, (q - 1) // 8, q)
  w8i = pow(w8, -1, q)
  inv2 = (q + 1) // 2
  w4 = pow(w8, 2, q)
  w4i = pow(w8i, 2, q)
  w6 = pow(g, (q - 1) // 6, q)
  w6i = pow(w6, -1, q)
  w3p = pow(g, (q - 1) // 3, q)
  w3i_p = pow(w3p, -1, q)
  w4p = pow(g, (q - 1) // 4, q)
  w4i_p = pow(w4p, -1, q)
  _tw_exp = [4, 2, 6, 1, 5, 3, 7]
  def _load_sp(sp):
   for i, sv in enumerate(sp):
    emu.write_s64(spec_a + 8 * i, sv)
  # 1. Live 10-prime R8_12BF v106 check (bar & nobar, r8bf & nr8bf)
  _load_sp([q, mu])
  in256 = [rng.randint(-3 * q, 3 * q) for _ in range(256)]
  bts_12 = [pow(g, (q - 1) // 64 * (gi + 1), q) for gi in range(8)]
  for sym_12, is_b12, is_nr in (
   ("_ntt60_v106_18x_r8_12bf_bar_r8bf_ls64_asm", True, False),
   ("_ntt60_v106_18x_r8_12bf_nobar_r8bf_ls64_asm", False, False),
   ("_ntt60_v106_18x_r8_12bf_nobar_nr8bf_ls64_asm", False, True),
  ):
   _nv_t = 2 if (not quick or p_idx in (0, 9)) else 1
   _ge = _nv_t * 64
   _nb = _nv_t * 8
   for gi in range(8):
    isn = (gi < 4) if is_nr else (gi >= 4)
    _pack_r8_12bf_tw_grp(emu, tw_a + gi * 128, bts_12[gi], w8, w4, q, isn)
    _sg = -1 if isn else 1
    for i in range(_ge):
     emu.write_s64(buf_a + 8 * (gi * _ge + i), _sg * in256[(i + gi * 17) & 255])
   run(sym_12, [buf_a, _nv_t, _ge, tw_a, spec_a, 8], sp_mod=(p_idx % 4) * 16)
   mq = 0.0
   for gi in range(8):
    tr = [pow(bts_12[gi], e, q) for e in _tw_exp]
    for blk in range(_nb):
     g8 = [emu.read_s64(buf_a + 8 * (gi * _ge + blk + _nb * l)) for l in range(8)]
     e8 = _py_r8_ct_ref([in256[(blk + _nb * l + gi * 17) & 255] for l in range(8)], tr, w8, q)
     for l, (gv, ev) in enumerate(zip(g8, e8)):
      assert (S_R8_12BF[l] * gv) % q == ev
      mq = max(mq, abs(gv) / q)
   if is_b12:
    max_ct_bar_q = max(max_ct_bar_q, mq)
   else:
    max_ct_nb_p_q = max(max_ct_nb_p_q, mq)
  # 2. Live 10-prime NEW12BF_B4 / B5 / B4_neg / B5_neg u64 functional + Ir/pro check
  in_ub = [rng.randint(-4 * q, 4 * q) for _ in range(512)]
  u64_in = [rng.randint(-4 * q, 4 * q) for _ in range(4096)] if p_idx == 0 else []
  for sym_ub, lim_ub, b_kind, is_neg in (
   ("_ntt60_v106_18x_r8_ct_untw_12bf_b4_u64_ls64_asm", prof.ir_r8_ct_untw_b4_256e, 4, False),
   ("_ntt60_v106_18x_r8_ct_untw_12bf_b5_u64_ls64_asm", prof.ir_r8_ct_untw_b5_256e, 5, False),
   ("_ntt60_v106_18x_r8_ct_untw_12bf_b4_neg_u64_ls64_asm", prof.ir_r8_ct_untw_b4_neg_256e, 4, True),
   ("_ntt60_v106_18x_r8_ct_untw_12bf_b5_neg_u64_ls64_asm", prof.ir_r8_ct_untw_b5_neg_256e, 5, True),
  ):
   _load_sp(_pack_new12bf_spec(q, mu, w8, w4, is_neg=is_neg))
   for i, v in enumerate(in_ub):
    emu.write_s64(buf_a + 8 * i, (-v) if is_neg else v)
   run(sym_ub, [buf_a, 4, 512, tw_a, spec_a, 1], sp_mod=(p_idx % 4) * 16)
   mq_u = 0.0
   for blk in range(32):
    got8 = [emu.read_s64(buf_a + 8 * (blk + 64 * l)) for l in range(8)]
    exp8 = _py_r8_ct_ref([in_ub[blk + 64 * l] for l in range(8)], [1] * 7, w8, q)
    for l, (g_v, e_v) in enumerate(zip(got8, exp8)):
     assert (S_R8_12BF[l] * g_v) % q == e_v
     mq_u = max(mq_u, abs(g_v) / q)
   if b_kind == 4:
    max_ub4_q = max(max_ub4_q, mq_u)
   else:
    max_ub5_q = max(max_ub5_q, mq_u)
   if p_idx == 0:
    for i, v in enumerate(u64_in):
     emu.write_s64(buf_a + 8 * i, (-v) if is_neg else v)
    _u1 = run(sym_ub, [buf_a, 64, 4096, tw_a, spec_a, 1])
    for blk in (0, 63, 255, 504, 511):
     got8 = [emu.read_s64(buf_a + 8 * (blk + 512 * l)) for l in range(8)]
     exp8 = _py_r8_ct_ref([u64_in[blk + 512 * l] for l in range(8)], [1] * 7, w8, q)
     for l, (g_v, e_v) in enumerate(zip(got8, exp8)):
      assert (S_R8_12BF[l] * g_v) % q == e_v and abs(g_v) < 6.5 * q
    _u2 = run(sym_ub, [buf_a, 128, 8192, tw_a, spec_a, 1])
    _ru = Fraction(_u2 - _u1, 16)
    _pro_u = _u1 - (_u2 - _u1)
    assert _pro_u <= prof.pro_r8_ct_untw_bar and _ru <= lim_ub, f"{sym_ub}: pro={_pro_u} ru={_ru} > {lim_ub}"
    if b_kind == 4 and not is_neg:
     ir_ub4 = float(_ru)
    elif b_kind == 5 and not is_neg:
     ir_ub5 = float(_ru)
    elif b_kind == 4 and is_neg:
     ir_ub4n = float(_ru)
    else:
     ir_ub5n = float(_ru)
  # 3. Live 10-prime idft6 u32 (bar2 & nobar_x0) + ALL 5 edge modes (0, 2, 4, 5, 13) + fold_sub2
  s3_a, tw8_a = 0x7E000, 0x80000
  d3_id6 = (w3i_p - w3p) % q
  for i, sv in enumerate([q, mu, *_shoup_pair((-d3_id6) % q, q, False)]):
   emu.write_s64(s3_a + 8 * i, sv)
  n_id6_v = 5
  w_id6_lanes = [pow(g, rng.randrange(1, q - 1), q) for _ in range(n_id6_v * 8)]
  for v_i in range(n_id6_v):
   for l in range(8):
    wl = w_id6_lanes[8 * v_i + l]
    wd3l = (wl * d3_id6) % q
    wc_w, sh_w = _shoup_pair(wl, q, False)
    wc_d, sh_d = _shoup_pair(wd3l, q, False)
    emu.write_s64(tw8_a + v_i * 256 + 16 * l, wc_w)
    emu.write_s64(tw8_a + v_i * 256 + 16 * l + 8, sh_w)
    emu.write_s64(tw8_a + v_i * 256 + 128 + 16 * l, wc_d)
    emu.write_s64(tw8_a + v_i * 256 + 128 + 16 * l + 8, sh_d)
  in_perm, out_perm = [0, 3, 4, 1, 2, 5], [0, 3, 2, 5, 4, 1]
  for sym_id6, is_nb in (
   ("_ntt60_v106_idft6_nolsl_fold_bar2_u32_ls64_asm", False),
   ("_ntt60_v106_idft6_nolsl_fold_nobar_x0_u32_ls64_asm", True),
  ):
   b_lim = 4 if is_nb else 5
   id6_in = [[b_lim * q - 1 - slot if l == 0 else (-b_lim * q + 1 + slot if l == 1 else rng.randint(-b_lim * q, b_lim * q)) for l in range(n_id6_v * 8)] for slot in range(6)]
   row_str = n_id6_v * 64
   for lane in range(6):
    for l in range(n_id6_v * 8):
     emu.write_s64(buf_a + lane * row_str + 8 * l, id6_in[lane][l])
   run(sym_id6, [buf_a, n_id6_v, row_str, s3_a, tw8_a, 0, 12], sp_mod=(p_idx % 4) * 16)
   for l in range(n_id6_v * 8):
    X_nat = [0] * 6
    for slot, k_nat in enumerate(in_perm):
     v_s = id6_in[slot][l] % q
     X_nat[k_nat] = (v_s * w_id6_lanes[l]) % q if (k_nat & 1) else v_s
    y_exp = [(2 * sum(X_nat[k] * pow(w6i, (j * k) % 6, q) for k in range(6))) % q for j in range(6)]
    for slot, j_nat in enumerate(out_perm):
     if j_nat == 3:
      continue
     gv = emu.read_s64(buf_a + slot * row_str + 8 * l)
     assert (((2 * gv) % q == y_exp[j_nat]) if j_nat == 0 else ((-gv) % q == y_exp[j_nat]))
     if not is_nb:
      id6_max_q = max(id6_max_q, abs(gv) / q)
   if p_idx == 0:
    _bf = 0x280000
    _off_f = 128
    _rs_f = 0x1000
    _pre = [[rng.randint(-4 * q, 4 * q) for _ in range(7 * 8)] for _ in range(6)]
    for _sl in range(6):
     for _l in range(7 * 8):
      emu.write_s64(_bf + _sl * _rs_f + 8 * _l, _pre[_sl][_l])
    run(sym_id6, [_bf + _off_f, 5, _rs_f, s3_a, tw8_a, _off_f, 0], sp_mod=32 if is_nb else 16)
    _sim = [list(_r) for _r in _pre]
    for _vi in range(5):
     for _l in range(8):
      _ix = 16 + 8 * _vi + _l
      _Xn = [0] * 6
      for _sl, _kn in enumerate(in_perm):
       _vs = _sim[_sl][_ix] % q
       _Xn[_kn] = (_vs * w_id6_lanes[8 * _vi + _l]) % q if (_kn & 1) else _vs
      _ye = [(2 * sum(_Xn[k] * pow(w6i, (j * k) % 6, q) for k in range(6))) % q for j in range(6)]
      _yv = [(_ye[j] * inv2) % q if j in (0, 3) else (-_ye[j]) % q for j in range(6)]
      for _sl, _jw, _jf in ((5, 1, 4), (2, 2, 5), (0, 0, 3)):
       _sim[_sl][_ix] = _yv[_jw]
       _sim[_sl][_ix - 16] = (_sim[_sl][_ix - 16] + _yv[_jf]) % q
    for _sl in (0, 2, 5):
     for _l in range(7 * 8):
      _gv = emu.read_s64(_bf + _sl * _rs_f + 8 * _l)
      assert _gv % q == _sim[_sl][_l] % q
      if _l < 5 * 8:
       assert abs(_gv) < 1.25 * q
    _can = 0x13579BDF2468ACE0
    _ep = [[(_can if (_l < 8 or _l >= 88) else rng.randint(-4 * q, 4 * q)) for _l in range(96)] for _ in range(6)]
    _ev_yv = []
    for _l in range(40):
     _Xn = [0] * 6
     for _sl, _kn in enumerate(in_perm):
      _vs = _ep[_sl][48 + _l] % q
      _Xn[_kn] = (_vs * w_id6_lanes[_l]) % q if (_kn & 1) else _vs
     _ye = [(2 * sum(_Xn[k] * pow(w6i, (j * k) % 6, q) for k in range(6))) % q for j in range(6)]
     _ev_yv.append([(_ye[j] * inv2) % q if j in (0, 3) else (-_ye[j]) % q for j in range(6)])
    for _md in (13, 5, 4, 2):
     for _sp_m in (0, 16, 32, 48):
      for _sl in range(6):
       for _l in range(96):
        emu.write_s64(_bf + _sl * _rs_f + 8 * _l, _ep[_sl][_l])
      run(sym_id6, [_bf + 384, 5, _rs_f, s3_a, tw8_a, 320, _md], sp_mod=_sp_m)
      for _sl in range(6):
       for _l in (*range(8), *range(88, 96)):
        assert emu.read_s64(_bf + _sl * _rs_f + 8 * _l) == _can
      for _l in range(40):
       _yv = _ev_yv[_l]
       assert emu.read_s64(_bf + 5 * _rs_f + 8 * (48 + _l)) % q == _yv[1]
       if _md & 8:
        assert emu.read_s64(_bf + 4 * _rs_f + 8 * (48 + _l)) % q == _yv[4]
        assert emu.read_s64(_bf + 3 * _rs_f + 8 * (48 + _l)) % q == _yv[5]
       else:
        _g5 = emu.read_s64(_bf + 5 * _rs_f + 8 * (8 + _l))
        _g2 = emu.read_s64(_bf + 2 * _rs_f + 8 * (8 + _l))
        assert _g5 % q == (_ep[5][8 + _l] + _yv[4]) % q and abs(_g5) < 1.25 * q
        assert _g2 % q == (_ep[2][8 + _l] + _yv[5]) % q and abs(_g2) < 1.25 * q
       if not (_md & 2):
        assert emu.read_s64(_bf + 2 * _rs_f + 8 * (48 + _l)) % q == _yv[2]
       if not (_md & 1):
        assert emu.read_s64(_bf + 8 * (48 + _l)) % q == _yv[0]
       if not (_md & 4):
        _g0 = emu.read_s64(_bf + 8 * (8 + _l))
        assert _g0 % q == (_ep[0][8 + _l] + _yv[3]) % q and abs(_g0) < 1.25 * q
    tw8_m = tw8_a + 0x4000
    for v_i in range(64):
     for l in range(8):
      wl = w_id6_lanes[l]
      wd3l = (wl * d3_id6) % q
      wc_w, sh_w = _shoup_pair(wl, q, False)
      wc_d, sh_d = _shoup_pair(wd3l, q, False)
      emu.write_s64(tw8_m + v_i * 256 + 16 * l, wc_w)
      emu.write_s64(tw8_m + v_i * 256 + 16 * l + 8, sh_w)
      emu.write_s64(tw8_m + v_i * 256 + 128 + 16 * l, wc_d)
      emu.write_s64(tw8_m + v_i * 256 + 128 + 16 * l + 8, sh_d)
    _bm = 0x2B0000
    _offm = 0x2000
    _rsm = 0x10000
    # Functional check of u32 loop (nv=32) across non-lane-0 lanes (non-overlapping fold_off=_offm)!
    _u32_pre = [[rng.randint(-4 * q, 4 * q) for _ in range(32 * 8)] for _ in range(6)]
    for _sl in range(6):
     for _l in range(32 * 8):
      emu.write_s64(_bm + _offm + _sl * _rsm + 8 * _l, _u32_pre[_sl][_l])
      emu.write_s64(_bm + _sl * _rsm + 8 * _l, 0)
    _m1 = run(sym_id6, [_bm + _offm, 32, _rsm, s3_a, tw8_m, _offm, 0])
    for _vi in (0, 15, 31):
     for _l in (0, 7):
      _ix = 8 * _vi + _l
      _Xn = [0] * 6
      for _sl, _kn in enumerate(in_perm):
       _vs = _u32_pre[_sl][_ix] % q
       _Xn[_kn] = (_vs * w_id6_lanes[_l]) % q if (_kn & 1) else _vs
      _ye = [(2 * sum(_Xn[k] * pow(w6i, (j * k) % 6, q) for k in range(6))) % q for j in range(6)]
      _yv = [(_ye[j] * inv2) % q if j in (0, 3) else (-_ye[j]) % q for j in range(6)]
      for _sl, _jw, _jf in ((5, 1, 4), (2, 2, 5), (0, 0, 3)):
       assert emu.read_s64(_bm + _offm + _sl * _rsm + 8 * _ix) % q == _yv[_jw]
       assert emu.read_s64(_bm + _sl * _rsm + 8 * _ix) % q == _yv[_jf]
    _m2 = run(sym_id6, [_bm + _offm, 64, _rsm, s3_a, tw8_m, _offm, 0])
    _ir_s4 = Fraction(_m2 - _m1, 16)
    _pro_s4 = _m1 - (_m2 - _m1)
    _lim_s4 = prof.ir_idft6_v95_nb_s4_96e if is_nb else prof.ir_idft6_v95_s4_96e
    assert _ir_s4 <= _lim_s4 and _pro_s4 <= prof.pro_idft6, f"{sym_id6}: s4={_ir_s4}>{_lim_s4} pro={_pro_s4}"
    _elims = (
     ((13, prof.ir_idft6_v95_nb_s1_48e), (5, prof.ir_idft6_v95_nb_s2_48e), (4, prof.ir_idft6_v95_nb_s3_48e), (2, prof.ir_idft6_v95_nb_s5_48e))
     if is_nb
     else ((13, prof.ir_idft6_v95_s1_48e), (5, prof.ir_idft6_v95_s2_48e), (4, prof.ir_idft6_v95_s3_48e), (2, prof.ir_idft6_v95_s5_48e))
    )
    for _md, _lim in _elims:
     for _sl in range(6):
      for _l in range(8 * 8):
       emu.write_s64(_bm + _offm + _sl * _rsm + 8 * _l, _u32_pre[_sl][_l])
       emu.write_s64(_bm + _sl * _rsm + 8 * _l, 0)
     _e1 = run(sym_id6, [_bm + _offm, 8, _rsm, s3_a, tw8_m, _offm, _md])
     for _vi in (0, 7):
      _ix = 8 * _vi + 7
      _Xn = [0] * 6
      for _sl, _kn in enumerate(in_perm):
       _vs = _u32_pre[_sl][_ix] % q
       _Xn[_kn] = (_vs * w_id6_lanes[7]) % q if (_kn & 1) else _vs
      _ye = [(2 * sum(_Xn[k] * pow(w6i, (j * k) % 6, q) for k in range(6))) % q for j in range(6)]
      _yv = [(_ye[j] * inv2) % q if j in (0, 3) else (-_ye[j]) % q for j in range(6)]
      assert emu.read_s64(_bm + _offm + 5 * _rsm + 8 * _ix) % q == _yv[1]
     _e2 = run(sym_id6, [_bm + _offm, 16, _rsm, s3_a, tw8_m, _offm, _md])
     _re = Fraction(_e2 - _e1, 8)
     assert _re <= _lim and (_e1 - (_e2 - _e1)) <= prof.pro_idft6, f"{sym_id6} mode={_md}: {_re}>{_lim}"
    if is_nb:
     ir_idft6_nb = float(_ir_s4)
    else:
     ir_idft6 = float(_ir_s4)
     _f1 = [rng.randint(-int(3.5 * q), int(3.5 * q)) for _ in range(40)]
     _f2 = [rng.randint(-int(5.5 * q), int(5.5 * q)) for _ in range(40)]
     for _l in range(40):
      emu.write_s64(_bm + 8 * _l, _f1[_l])
      emu.write_s64(_bm + 0x1000 + 8 * _l, _f2[_l])
     emu.write_s64(_bm + 320, 0x123456789ABCDEF)
     run("_ntt60_v95_fold_sub2_surv_u4_ls64_asm", [_bm, _bm + 0x1000, 5, s3_a], sp_mod=32)
     assert emu.read_s64(_bm + 320) == 0x123456789ABCDEF
     for _l in range(40):
      _gv = emu.read_s64(_bm + 8 * _l)
      assert _gv % q == (_f2[_l] - 2 * _f1[_l]) % q and abs(_gv) < 1.25 * q
     _fs1 = run("_ntt60_v95_fold_sub2_surv_u4_ls64_asm", [_bm, _bm + 0x1000, 4, s3_a])
     _fs2 = run("_ntt60_v95_fold_sub2_surv_u4_ls64_asm", [_bm, _bm + 0x1000, 8, s3_a])
     ir_fold_sub2 = (_fs2 - _fs1) / 4.0
     assert ir_fold_sub2 <= prof.ir_fold_sub2_8e and (_fs1 - 4 * ir_fold_sub2) <= prof.pro_fold_sub2
  # 4. Live 10-prime inv12_r4fuse u32 (+ and - variants!)
  tw12_a, s12_a = 0x7EA00, 0x7E800
  tw_b12 = pow(g, rng.randrange(1, q - 1), q)
  _pack_inv12_r4fuse_tw(emu, tw12_a, tw_b12, w4i_p, q)
  for i, sv in enumerate([q, mu, *_shoup_pair((-w4i_p) % q, q, False), *_shoup_pair((w3i_p - w3p) % q, q, False)]):
   emu.write_s64(s12_a + 8 * i, sv)
  i12_in = [[int(14.5 * q) if l == 0 else (-int(14.5 * q) if l == 1 else rng.randint(-int(14.5 * q), int(14.5 * q))) for l in range(8)] for _ in range(12)]
  for sym_i12, is_neg_i12 in (
   ("_ntt60_v106_18x_inv12_r4fuse_crt10_aosoa8_640_u32_ls64_asm", False),
   ("_ntt60_v106_18x_inv12_r4fuse_neg_crt10_aosoa8_640_u32_ls64_asm", True),
  ):
   for k in range(12):
    for l in range(8):
     emu.write_s64(buf_a + 64 * k + 8 * l, (-i12_in[k][l]) if is_neg_i12 else i12_in[k][l])
   run(sym_i12, [buf_a, 1, s12_a, out_a, tw12_a], sp_mod=(p_idx % 4) * 16)
   for l in range(8):
    M12 = [[(i12_in[(4 * k3 + 3 * k4) % 12][l] * pow(tw_b12, k4, q)) % q for k4 in range(4)] for k3 in range(3)]
    A4 = [[sum(M12[k3][k4] * pow(w4i_p, (c4 * k4) % 4, q) for k4 in range(4)) % q for c4 in range(4)] for k3 in range(3)]
    got12 = [emu.read_u64(out_a + 640 * k + 8 * l) for k in range(12)]
    for uv in got12:
     i12_min_q = min(i12_min_q, uv / q)
     i12_max_q = max(i12_max_q, uv / q)
     assert 0.8 * q < uv < 35.5 * q
    for c3 in range(3):
     for c4 in range(4):
      _gv = got12[(8 * c3 + 9 * c4) % 12]
      _ev = (2 * sum(A4[k3][c4] * pow(w3i_p, (c3 * k3) % 3, q) for k3 in range(3))) % q
      assert (((2 * _gv) % q == _ev) if c3 == 0 else ((-_gv) % q == _ev))
  if p_idx == 0:
   i12_u32_in = [[rng.randint(-6 * q, 6 * q) for _ in range(8)] for _ in range(32 * 12)]
   for sym_i12_u, is_neg_u in (
    ("_ntt60_v106_18x_inv12_r4fuse_crt10_aosoa8_640_u32_ls64_asm", False),
    ("_ntt60_v106_18x_inv12_r4fuse_neg_crt10_aosoa8_640_u32_ls64_asm", True),
   ):
    for v in range(32):
     for k in range(12):
      for l in range(8):
       val = i12_u32_in[v * 12 + k][l]
       emu.write_s64(buf_a + v * 768 + 64 * k + 8 * l, (-val) if is_neg_u else val)
    _t1 = run(sym_i12_u, [buf_a, 32, s12_a, out_a, tw12_a])
    for v in (0, 15, 31):
     for l in range(8):
      M12 = [[(i12_u32_in[v * 12 + (4 * k3 + 3 * k4) % 12][l] * pow(tw_b12, k4, q)) % q for k4 in range(4)] for k3 in range(3)]
      A4 = [[sum(M12[k3][k4] * pow(w4i_p, (c4 * k4) % 4, q) for k4 in range(4)) % q for c4 in range(4)] for k3 in range(3)]
      got12 = [emu.read_u64(out_a + v * 7680 + 640 * k + 8 * l) for k in range(12)]
      for uv in got12:
       assert 0.8 * q < uv < 35.5 * q
      for c3 in range(3):
       for c4 in range(4):
        _gv = got12[(8 * c3 + 9 * c4) % 12]
        _ev = (2 * sum(A4[k3][c4] * pow(w3i_p, (c3 * k3) % 3, q) for k3 in range(3))) % q
        assert (((2 * _gv) % q == _ev) if c3 == 0 else ((-_gv) % q == _ev))
    _t2 = run(sym_i12_u, [buf_a, 64, s12_a, out_a, tw12_a])
    _ri12 = Fraction(_t2 - _t1, 32)
    assert _ri12 <= prof.ir_inv12_crt10_96e and (_t1 - (_t2 - _t1)) <= prof.pro_inv12
    if is_neg_u:
     ir_inv12_n = _ri12
    else:
     ir_inv12 = _ri12
   for k in range(12):
    for l in range(8):
     emu.write_s64(buf_a + 64 * k + 8 * l, 0)
   for sym_z in (
    "_ntt60_v106_18x_inv12_r4fuse_crt10_aosoa8_640_u32_ls64_asm",
    "_ntt60_v106_18x_inv12_r4fuse_neg_crt10_aosoa8_640_u32_ls64_asm",
   ):
    run(sym_z, [buf_a, 1, s12_a, out_a, tw12_a])
    for c3 in range(3):
     for c4 in range(4):
      for l in range(8):
       assert emu.read_u64(out_a + 640 * ((8 * c3 + 9 * c4) % 12) + 8 * l) == 16 * q
  # 5. Live 10-prime fwd12 u32
  for i, sv in enumerate([q, mu, *_shoup_pair(w4p, q, False), *_shoup_pair((w3i_p - w3p) % q, q, False)]):
   emu.write_s64(s12_a + 8 * i, sv)
  f12_in = [4 * q - 1 if (k & 7) == 0 else (-4 * q + 1 if (k & 7) == 1 else rng.randint(-4 * q, 4 * q)) for k in range(192)]
  for k, v in enumerate(f12_in):
   emu.write_s64(buf_a + 8 * k, v)
  run("_ntt60_v106_18x_fwd12_1mul_bar4_bar048_soa8_u32_ls64_asm", [buf_a, 1, s12_a], sp_mod=(p_idx % 4) * 16)
  for sl in (0, 4, 8):
   assert max(abs(emu.read_s64(buf_a + 64 * sl + 8 * l)) / q for l in range(8)) < 1.25
  for l in range(8):
   xe = [f12_in[8 * j + l] % q for j in range(6)]
   xo = [f12_in[8 * (6 + j) + l] % q for j in range(6)]
   for k6 in range(6):
    r_ev = pow((q - w3p) % q, k6, q)
    assert (FWD12_SIGNS[2 * k6] * emu.read_s64(buf_a + 64 * (2 * k6) + 8 * l)) % q == (2 * sum(xe[j] * pow(r_ev, j, q) for j in range(6))) % q
    r_od = (w3i_p * w4i_p * r_ev) % q
    assert (FWD12_SIGNS[2 * k6 + 1] * emu.read_s64(buf_a + 64 * (2 * k6 + 1) + 8 * l)) % q == (2 * sum(xo[j] * pow(r_od, j, q) for j in range(6))) % q
  if p_idx == 0:
   f12_u32_in = [rng.randint(-4 * q, 4 * q) for _ in range(32 * 96)]
   for k, v in enumerate(f12_u32_in):
    emu.write_s64(buf_a + 8 * k, v)
   _f12_1 = run("_ntt60_v106_18x_fwd12_1mul_bar4_bar048_soa8_u32_ls64_asm", [buf_a, 32, s12_a])
   for ch in (0, 15, 31):
    base_c = buf_a + ch * 768
    for sl in (0, 4, 8):
     assert max(abs(emu.read_s64(base_c + 64 * sl + 8 * l)) / q for l in range(8)) < 1.25
    for l in range(8):
     xe = [f12_u32_in[ch * 96 + 8 * j + l] % q for j in range(6)]
     xo = [f12_u32_in[ch * 96 + 8 * (6 + j) + l] % q for j in range(6)]
     for k6 in range(6):
      r_ev = pow((q - w3p) % q, k6, q)
      assert (FWD12_SIGNS[2 * k6] * emu.read_s64(base_c + 64 * (2 * k6) + 8 * l)) % q == (2 * sum(xe[j] * pow(r_ev, j, q) for j in range(6))) % q
      r_od = (w3i_p * w4i_p * r_ev) % q
      assert (FWD12_SIGNS[2 * k6 + 1] * emu.read_s64(base_c + 64 * (2 * k6 + 1) + 8 * l)) % q == (2 * sum(xo[j] * pow(r_od, j, q) for j in range(6))) % q
   _f12_2 = run("_ntt60_v106_18x_fwd12_1mul_bar4_bar048_soa8_u32_ls64_asm", [buf_a, 64, s12_a])
   ir_fwd12 = Fraction(_f12_2 - _f12_1, 32)
   assert ir_fwd12 <= prof.ir_fwd12_96e and (_f12_1 - (_f12_2 - _f12_1)) <= prof.pro_fwd12
   assert prof.bo1_t_stage0_neg_frac >= Fraction(sum(1 for _sl in range(12) if _sl not in (0, 4, 8) and FWD12_SIGNS[_sl] < 0), 9)
   assert prof.bp1_t_stage0_neg_frac >= Fraction(sum(1 for _sg in S_R8_12BF if _sg < 0), 8)
   assert prof.ip2a_ct_stage0_neg_frac >= Fraction(sum(1 for _sg in S_R8_12BF if _sg < 0), 8)
  # 6. Primes p0 (and p9 in full mode): NEW12BF_untw u64, NEW12BF_pw_mont u128, fold_mask_surv, dft6_3in_u16, dft6_4in, R8_12BF+R8x8 Ir/pro, V80 checks!
  if p_idx == 0 or (not quick and p_idx == 9):
   _load_sp(_pack_new12bf_spec(q, mu, w8, w4, is_neg=False))
   in_u4 = [rng.randint(-q, q) for _ in range(512)]
   for _spm in (0, 16, 32, 48):
    for i, v in enumerate(in_u4):
     emu.write_s64(buf_a + 8 * i, v)
    run("_ntt60_v106_18x_r8_ct_untw_12bf_u64_ls64_asm", [buf_a, 5, 512, tw_a, spec_a, 1], sp_mod=_spm)
    for blk in range(40):
     got8 = [emu.read_s64(buf_a + 8 * (blk + 64 * l)) for l in range(8)]
     assert [(S_R8_12BF[l] * v) % q for l, v in enumerate(got8)] == _py_r8_ct_ref([in_u4[blk + 64 * l] for l in range(8)], [1] * 7, w8, q)
   u64_nb_in = [rng.randint(-q, q) for _ in range(4096)]
   for i, v in enumerate(u64_nb_in):
    emu.write_s64(buf_a + 8 * i, v)
   _u4_1 = run("_ntt60_v106_18x_r8_ct_untw_12bf_u64_ls64_asm", [buf_a, 64, 4096, tw_a, spec_a, 1])
   for blk in (0, 63, 255, 504, 511):
    got8 = [emu.read_s64(buf_a + 8 * (blk + 512 * l)) for l in range(8)]
    assert [(S_R8_12BF[l] * v) % q for l, v in enumerate(got8)] == _py_r8_ct_ref([u64_nb_in[blk + 512 * l] for l in range(8)], [1] * 7, w8, q)
   _u4_2 = run("_ntt60_v106_18x_r8_ct_untw_12bf_u64_ls64_asm", [buf_a, 128, 8192, tw_a, spec_a, 1])
   ir_ct_untw = Fraction(_u4_2 - _u4_1, 32)
   assert ir_ct_untw <= prof.ir_r8_ct_untw_128e and (_u4_1 - (_u4_2 - _u4_1)) <= prof.pro_r8_ct_untw
   # NEW12BF_pw_mont_tr8 u128
   out_b = 0x240000
   _load_sp(_pack_new12bf_spec(q, mu, w8i, w4i, is_neg=False))
   q_inv_pos = pow(q, -1, 1 << 64)
   r_inv_q = pow(1 << 64, -1, q)
   pw_a_buf, pw_b_buf = buf_a, buf_a + 65536
   pw_A = [rng.randint(-4 * q, 4 * q) for _ in range(4096)]
   pw_B = [rng.randint(-4 * q, 4 * q) for _ in range(4096)]
   for idx_pw in range(4096):
    emu.write_s64(pw_a_buf + 8 * idx_pw, pw_A[idx_pw])
    emu.write_s64(pw_b_buf + 8 * idx_pw, pw_B[idx_pw])
   _pw1 = run("_ntt60_v106_18x_pw_mont_12bf_tr8_u128_ls64_asm", [out_a, pw_a_buf, pw_b_buf, 128, spec_a, q_inv_pos, 64])
   for t_pw in (0, 15, 31):
    for r_loc in range(8):
     r_pw = 8 * t_pw + r_loc
     vec_r = [(pw_A[8 * r_pw + k] * pw_B[8 * r_pw + k] * r_inv_q) % q for k in range(8)]
     exp_r = _py_r8_gs_ref(vec_r, [1] * 7, w8i, q)
     for k in range(8):
      v64 = emu.read_s64(out_a + t_pw * 512 + k * 64 + r_loc * 8)
      assert (S_R8_12BF[k] * v64) % q == exp_r[k] and abs(v64) < 4.0 * q
   _pw2 = run("_ntt60_v106_18x_pw_mont_12bf_tr8_u128_ls64_asm", [out_a, pw_a_buf, pw_b_buf, 256, spec_a, q_inv_pos, 64])
   ir_pw_ct = Fraction(_pw2 - _pw1, 32)
   assert ir_pw_ct <= prof.ir_pw_mont_tr8_64e and (_pw1 - (_pw2 - _pw1)) <= prof.pro_pw_mont
   for sgn_pw in (1, -1):
    for idx_pw in range(192):
     emu.write_s64(pw_b_buf + 8 * idx_pw, sgn_pw * pw_B[idx_pw])
    run("_ntt60_v106_18x_pw_mont_12bf_tr8_u128_ls64_asm", [out_a, pw_a_buf, pw_b_buf, 12, spec_a, q_inv_pos, 64], sp_mod=16)
    run("_ntt60_v106_18x_pw_mont_12bf_tr8_u128_ls64_asm", [out_b, pw_a_buf, pw_b_buf, 12, spec_a, q_inv_pos, 256], sp_mod=32)
    for t_pw in range(3):
     for r_loc in range(8):
      r_pw = 8 * t_pw + r_loc
      vec_r = [(sgn_pw * pw_A[8 * r_pw + k] * pw_B[8 * r_pw + k] * r_inv_q) % q for k in range(8)]
      exp_r = _py_r8_gs_ref(vec_r, [1] * 7, w8i, q)
      for k in range(8):
       v64 = emu.read_s64(out_a + t_pw * 512 + k * 64 + r_loc * 8)
       assert v64 == emu.read_s64(out_b + k * 256 + r_pw * 8) and (S_R8_12BF[k] * v64) % q == exp_r[k] and abs(v64) < 4.0 * q
   # fold_mask_surv
   meta_f = 0x7E400
   emu.write_u64(meta_f, q)
   emu.write_u64(meta_f + 8, mu)
   va = [rng.randint(-7 * q, 7 * q) for _ in range(160)]
   vb = [rng.randint(-7 * q, 7 * q) for _ in range(160)]
   for k in range(160):
    emu.write_s64(buf_a + 8 * k, va[k])
    emu.write_s64(buf_a + 16384 + 8 * k, vb[k])
   run("_ntt60_v94_18x_fold_mask_surv_cyc_u16_soa8_ls64_asm", [out_a, buf_a, buf_a + 16384, 19, meta_f], sp_mod=16)
   for k in range(152):
    gv = emu.read_s64(out_a + 8 * k)
    assert gv % q == (va[k] + vb[k]) % q and abs(gv) < 1.25 * q
   _fl1 = run("_ntt60_v94_18x_fold_mask_surv_cyc_u16_soa8_ls64_asm", [buf_a, buf_a, buf_a + 16384, 32, meta_f])
   _fl2 = run("_ntt60_v94_18x_fold_mask_surv_cyc_u16_soa8_ls64_asm", [buf_a, buf_a, buf_a + 16384, 96, meta_f])
   ir_fold_32e = (_fl2 - _fl1) / 16.0
   ir_fold_surv = ir_fold_32e / 4.0
   assert ir_fold_32e <= prof.ir_fold_surv_32e and (_fl1 - 8 * ir_fold_32e) <= prof.pro_fold_surv
   assert run("_ntt60_v94_18x_fold_mask_surv_cyc_u16_soa8_ls64_asm", [out_a, buf_a, buf_a + 16384, 0, meta_f]) == 2 and prof.ir_fold_skip_8e == 0
   # dft6_3in u16 & dft6_4in
   s6_a = 0x7E100
   w3_d6 = pow(w6, 2, q)
   tw2_d6, tw4_d6 = pow(w6, 2, q), pow(w6, 4, q)
   for i, sv in enumerate([q, mu, *_shoup_pair(w3_d6, q, False), *_shoup_pair(tw2_d6, q, False), *_shoup_pair(tw4_d6, q, False)]):
    emu.write_s64(s6_a + 8 * i, sv)
   d6_perm = [0, 3, 2, 5, 4, 1]
   d3_jmaps = ((0, 1, 2), (4, 5, 0), (2, 3, 4))
   d3_in = [4 * q - (k + 1) if (k & 7) == 0 else (-4 * q + (k + 1) if (k & 7) == 1 else rng.randint(-4 * q, 4 * q)) for k in range(3 * 48)]
   for k, v in enumerate(d3_in):
    emu.write_s64(buf_a + 8 * k, v)
   run("_ntt60_v106_dft6_pruned_3in_bar024_soa8_u16_ls64_asm", [out_a, buf_a, 192, 1, s6_a])
   for sl in (0, 2, 4):
    assert max(abs(emu.read_s64(out_a + sl * 192 + 8 * k)) / q for k in range(24)) < 1.18
   for sl in (1, 3, 5):
    assert max(abs(emu.read_s64(out_a + sl * 192 + 8 * k)) / q for k in range(24)) < 11.25
   for k in range(24):
    x3 = [d3_in[s * 24 + k] % q for s in range(3)]
    j0, j1, j2 = d3_jmaps[k >> 3]
    for sl, kk in enumerate(d6_perm):
     exp_d3 = (x3[0] * pow(w6, (kk * j0) % 6, q) + x3[1] * pow(w6, (kk * j1) % 6, q) + x3[2] * pow(w6, (kk * j2) % 6, q)) % q
     assert emu.read_s64(out_a + sl * 192 + 8 * k) % q == exp_d3
   d3_u16_in = [rng.randint(-4 * q, 4 * q) for _ in range(16 * 3 * 24)]
   for k, v in enumerate(d3_u16_in):
    emu.write_s64(buf_a + 8 * k, v)
   _d31 = run("_ntt60_v106_dft6_pruned_3in_bar024_soa8_u16_ls64_asm", [out_a, buf_a, 192 * 16, 16, s6_a])
   for ch in (0, 7, 15):
    for sl in (0, 2, 4):
     assert max(abs(emu.read_s64(out_a + sl * 3072 + ch * 192 + 8 * k)) / q for k in range(24)) < 1.18
    for k in range(24):
     x3 = [d3_u16_in[s * 384 + ch * 24 + k] % q for s in range(3)]
     j0, j1, j2 = d3_jmaps[k >> 3]
     for sl, kk in enumerate(d6_perm):
      exp_d3 = (x3[0] * pow(w6, (kk * j0) % 6, q) + x3[1] * pow(w6, (kk * j1) % 6, q) + x3[2] * pow(w6, (kk * j2) % 6, q)) % q
      assert emu.read_s64(out_a + sl * 3072 + ch * 192 + 8 * k) % q == exp_d3
   _d32 = run("_ntt60_v106_dft6_pruned_3in_bar024_soa8_u16_ls64_asm", [out_a, buf_a, 192 * 32, 32, s6_a])
   ir_d6_3 = Fraction(_d32 - _d31, 16)
   assert ir_d6_3 <= prof.ir_dft6_3in_144e and (_d31 - (_d32 - _d31)) <= prof.pro_dft6_3in
   d4_in = [3 * q - (k + 1) if (k & 7) == 0 else (-3 * q + (k + 1) if (k & 7) == 1 else rng.randint(-3 * q, 3 * q)) for k in range(4 * 16)]
   for k, v in enumerate(d4_in):
    emu.write_s64(buf_a + 8 * k, v)
   run("_ntt60_v94_dft6_pruned_4in_bar0_fused_soa8_ls64_asm", [out_a, buf_a, 64, 1, s6_a], sp_mod=32)
   for sl in (0, 2, 4):
    assert max(abs(emu.read_s64(out_a + sl * 64 + 8 * k)) / q for k in range(8)) < 1.25
   for sl in (1, 3, 5):
    assert max(abs(emu.read_s64(out_a + sl * 64 + 8 * k)) / q for k in range(8)) < 13.20
   d4_scales = [1, 1, tw2_d6, tw2_d6, tw4_d6, tw4_d6]
   for k in range(8):
    x4 = [d4_in[s * 8 + k] % q for s in range(4)]
    for sl, kk in enumerate(d6_perm):
     exp_d4 = (d4_scales[sl] * sum(x4[j] * pow(w6, (kk * j) % 6, q) for j in range(4))) % q
     assert emu.read_s64(out_a + sl * 64 + 8 * k) % q == exp_d4
   _d41 = run("_ntt60_v94_dft6_pruned_4in_bar0_fused_soa8_ls64_asm", [out_a, buf_a, 64, 1, s6_a])
   _d42 = run("_ntt60_v94_dft6_pruned_4in_bar0_fused_soa8_ls64_asm", [out_a, buf_a, 64 * 17, 17, s6_a])
   ir_d6_4 = (_d42 - _d41) / 16.0
   assert ir_d6_4 <= prof.ir_dft6_4in_48e and (_d41 - ir_d6_4) <= prof.pro_dft6_4in
   if p_idx == 0:
    w48_r8_r8x8_ir = verify_w48_r8_12bf_and_r8x8_ir_and_pro(emu, run, prof, q, mu, buf_a, tw_a, spec_a)
    ir_r8_ct_bar = w48_r8_r8x8_ir["r8_12bf_bar_nv128_256e"]
    ir_r8_ct_bar_nv8 = w48_r8_r8x8_ir["r8_12bf_bar_nv8_256e"]
    ir_r8_ct_nb_p = w48_r8_r8x8_ir["r8_12bf_nobar_nv128_256e"]
    ir_r8_ct_nb_p_nv8 = w48_r8_r8x8_ir["r8_12bf_nobar_nv8_256e"]
    ctinv_cert = _verify_ct_inv_3d_and_tab3_moment(q, g)
    seam_cert = _verify_live_zero_f2_seams(emu, run, q, g, qs, quick=quick)
    # Honest ARMv8.0 (0-ls64) V80_PROF live verification across all 19 NTT v80 symbols!
    w8p = ((w8 + pow(w8, 3, q)) * inv2) % q
    w8m = ((w8 - pow(w8, 3, q)) * inv2) % q
    _load_sp([q, mu, *_shoup_pair(w4, q, False), *_shoup_pair((-w8p) % q, q, False), *_shoup_pair((-w8m) % q, q, False)])
    tw_ct_raw = [pow(g, (q - 1) // 64 * e, q) for e in _tw_exp]
    for r_i in range(256):
     for k in range(7):
      wc, sh = _shoup_pair(tw_ct_raw[k], q, neg_sh=False)
      emu.write_s64(tw_a + r_i * 128 + 16 * k, wc)
      emu.write_s64(tw_a + r_i * 128 + 16 * k + 8, sh)
    def _v80ci(sym: str, args: List[int], div: float) -> float:
     r = run(sym, args)
     assert emu.last_ls64_ops == 0
     return r / div
    v80_checks = [
     ("_ntt60_w14_16x_r8_ct_nobar_madd_v80_asm", [buf_a, 64, tw_a, spec_a, 128], 8.0, (v80p.ir_r8_ct_nobar_p_256e, v80p.ir_r8_ct_nobar_m_256e, v80p.ir_r8_ct_nobar_p_nv8_256e, v80p.ir_r8_ct_nobar_m_nv8_256e)),
     ("_ntt60_w13_6x_r8_ct_madd_v80_asm", [buf_a, 64, tw_a, spec_a, 128], 8.0, (v80p.ir_r8_ct_bar_256e, v80p.ir_r8_ct_bar_nv8_256e)),
     ("_ntt60_w13_6x_r8_gs_madd_v80_asm", [buf_a, 64, tw_a, spec_a, 128, 0], 8.0, (v80p.ir_r8_gs_256e, v80p.ir_r8_gs_nv8_256e)),
     ("_ntt60_w14_16x_r8_ct_untw_nosub4_v80_asm", [buf_a, 64, tw_a, spec_a, 64], 8.0, (v80p.ir_r8_ct_untw_128e,)),
     ("_ntt60_w14_16x_r8_gs_untw_bar_madd_v80_asm", [buf_a, 64, tw_a, spec_a, 64], 8.0, (v80p.ir_r8_gs_untw_bar_128e,)),
     ("_ntt60_w14_16x_r8_ct_twl_tr8_nobar_madd_v80_asm", [out_a, buf_a, 32, spec_a, tw_a, 64], 8.0, (v80p.ir_ct_tr8_nobar_64e,)),
     ("_ntt60_w13_6x_r8_ct_twl_tr8_madd_v80_asm", [out_a, buf_a, 32, spec_a, tw_a, 64], 8.0, (v80p.ir_bo2_3in_tr8_64e,)),
     ("_ntt60_w13_6x_bo2_bar_madd_v80_asm", [out_a, buf_a, 32, spec_a, tw_a, 64], 8.0, (v80p.ir_bo2_3in_tr8_64e, v80p.ir_bo2_4in_tr8_64e)),
     ("_ntt60_w13_6x_r8_gs_twl_tr8_sub4q_v80_asm", [out_a, buf_a, 32, spec_a, tw_a, 64], 8.0, (v80p.ir_gs_tr8_64e,)),
     ("_ntt60_w11_pw_mont_gs_twl_tr8_v80_asm", [out_a, pw_a_buf, pw_b_buf, 32, spec_a, tw_a, q_inv_pos, 64], 8.0, (v80p.ir_pw_mont_tr8_64e,)),
     ("_ntt60_w9_r8_gs_twl_sub4q_v80_asm", [buf_a, 32, spec_a, tw_a], 8.0, (v80p.ir_gs_twl_32e,)),
     ("_ntt60_w14_16x_bp2b_0bar_madd_v80_asm", [buf_a, 64, spec_a, tw_a], 8.0, (v80p.ir_bp2b_bar_64e, v80p.ir_bp2b_sa_bar_64e, v80p.ir_bp2b_nobar_64e, v80p.ir_bp2b_nobar_m_64e)),
     ("_ntt60_w14_16x_idft6_cyc_0bar_sub2q_v80_asm", [buf_a, 32, 256, spec_a], 8.0, (v80p.ir_idft6_48e, v80p.ir_idft6_nobar_x0_48e)),
     ("_ntt60_w5_dft6_pruned_3in_v80_asm", [out_a, buf_a, 192 * 32, 32, s6_a], 8.0, (v80p.ir_dft6_3in_144e,)),
     ("_ntt60_w5_dft6_pruned_4in_v80_asm", [out_a, buf_a, 64 * 32, 32, s6_a], 8.0, (v80p.ir_dft6_4in_48e,)),
    ]
    for sym, args, div, lims in v80_checks:
     ci_ir = _v80ci(sym, args, div)
     for lim in lims:
      assert ci_ir <= lim, f"{sym}: CI {ci_ir:.2f} > {lim}"
    for i, mv in enumerate([q, mu, 64, 0, 1000, 2000]):
     emu.write_u64(meta_f + 8 * i, mv)
    assert _v80ci("_ntt60_w11_fold_cyc_mask_surv_8e_v80_asm", [out_a, buf_a, buf_a + 16384, 32, meta_f], 8.0) <= v80p.ir_fold_surv_32e
    for i, mv in enumerate([q, mu, 0, 100, 1000, 2000]):
     emu.write_u64(meta_f + 8 * i, mv)
    assert _v80ci("_ntt60_w11_fold_cyc_mask_surv_8e_v80_asm", [out_a, buf_a, buf_a + 16384, 32, meta_f], 32.0) <= v80p.ir_fold_skip_8e
    mhalf = (q - 1) // 2
    for i, sv in enumerate([q, mu, *_shoup_pair(w4p, q, False), *_shoup_pair(mhalf, q, True), *_shoup_pair((w3p - w3i_p) * mhalf, q, False)]):
     emu.write_s64(s12_a + 8 * i, sv)
    assert _v80ci("_ntt60_w10_fwd12_sd_out0bar_7x_v80_asm", [buf_a, 64, s12_a], 8.0) <= v80p.ir_fwd12_96e
    for i, sv in enumerate([q, mu, *_shoup_pair(w4i_p, q, False), *_shoup_pair(mhalf, q, True), *_shoup_pair((w3i_p - w3p) * mhalf, q, False)]):
     emu.write_s64(s12_a + 8 * i, sv)
    assert _v80ci("_ntt60_w15_16x_inv12_gt_crt10_aos80_v80_asm", [buf_a, 64, s12_a, out_a], 8.0) <= v80p.ir_inv12_crt10_96e
 assert max_ct_bar_q < 5.5 and max_ct_nb_p_q < 9.5 and max_ub4_q < 4.6 and max_ub5_q < 4.6 and id6_max_q < 7.0
 fuse_cert = verify_v105_fused_corners(emu, run, V76_CRT10_18X_C_LIST, qs)
 w48_iv_cert = verify_w48_hybrid_18x_intervals(
  qs, step_dft6_3in_bar024, step_dft6_4in_bar0,
  _AUDIT_IDFT6_ODD_UNREDUCED, _AUDIT_GS_Y0_NOBAR_B0, _AUDIT_DC_PAD_Q,
 )
 return {
  "fused_shoup_bf_proof": fuse_cert,
  "w48_r8_12bf_and_r8x8_ir": w48_r8_r8x8_ir,
  "pw_mont_new12bf_u128_64e_ir": float(ir_pw_ct),
  "idft6_v106_bar2_s4_96e_ir": round(ir_idft6, 4),
  "idft6_v106_nobar_x0_s4_96e_ir": round(ir_idft6_nb, 4),
  "fold_sub2_surv_u4_8e_ir": round(ir_fold_sub2, 2),
  "idft6_tw8_live_max_q": round(id6_max_q, 3),
  "dft6_3in_bar024_u16_144e_ir": float(ir_d6_3),
  "dft6_4in_bar0_48e_ir": round(ir_d6_4, 2),
  "fold_mask_surv_8e_ir": round(ir_fold_surv, 2),
  "fwd12_1mul_bar4_u32_96e_ir": float(ir_fwd12),
  "inv12_1mul_tw_u32_96e_ir": float(ir_inv12),
  "inv12_1mul_tw_neg_u32_96e_ir": float(ir_inv12_n),
  "inv12_1mul_live_u64_q": [round(i12_min_q, 2), round(i12_max_q, 2)],
  "ct_inv_and_tab3_proof": ctinv_cert,
  "zero_f2_live_seams": seam_cert,
  "r8_ct_bar_64e_ir": round(ir_r8_ct_bar / 4.0, 4),
  "r8_ct_bar_nv8_64e_ir": round(ir_r8_ct_bar_nv8 / 4.0, 4),
  "r8_ct_nobar_p_64e_ir": round(ir_r8_ct_nb_p / 4.0, 4),
  "r8_ct_nobar_p_nv8_64e_ir": round(ir_r8_ct_nb_p_nv8 / 4.0, 4),
  "r8_ct_untw_128e_ir": float(ir_ct_untw),
  "r8_ct_untw_b4_256e_ir": ir_ub4,
  "r8_ct_untw_b5_256e_ir": ir_ub5,
  "r8_ct_untw_b4_neg_256e_ir": ir_ub4n,
  "r8_ct_untw_b5_neg_256e_ir": ir_ub5n,
  "r8_max_q": {
   "ct_bar": round(max_ct_bar_q, 3),
   "ct_nobar_p": round(max_ct_nb_p_q, 3),
   "ct_untw_b4": round(max_ub4_q, 3),
   "ct_untw_b5": round(max_ub5_q, 3),
  },
  "interval_proof_w48_hybrid_18x": w48_iv_cert,
 }
verify_v106_ntt_suite = verify_v105_ntt_suite
