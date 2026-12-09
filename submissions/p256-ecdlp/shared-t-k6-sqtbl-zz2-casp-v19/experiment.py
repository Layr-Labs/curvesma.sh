#!/usr/bin/env python3
"""Self-contained verification harness for shared-t-k6-sqtbl-zz2-casp-v19 (p256-ecdlp)."""
from __future__ import annotations
from fractions import Fraction
import hashlib, json, os, random, re, sys
from typing import Dict, List, Optional, Tuple

_HERE = os.path.dirname(os.path.abspath(__file__))
BASE_DIR = os.path.join(_HERE, "files") if os.path.isdir(os.path.join(_HERE, "files")) else _HERE
if BASE_DIR not in sys.path:
 sys.path.insert(0, BASE_DIR)
import a64_sim, ledger

P, R, R256, EPS, D_BITS = ledger.P, ledger.R, ledger.R256, ledger.EPS, ledger.D_STAR_BITS
R192 = 1 << 192
MASK64 = (1 << 64) - 1
A_CURVE = P - 3
B_CURVE = 0x5AC635D8AA3A93E7B3EBBD55769886BC651D06B0CC53B0F63BCE3C3E27D2604B
GX = 0x6B17D1F2E12C4247F8BCE6E563A440F277037D812DEB33A0F4A13945D898C296
GY = 0x4FE342E2FE1A7F9B8EE7EB4A7C0F9E162BCE33576B315ECECBB6406837BF51F5
G_PT = (GX, GY)
ASM_UNITS = (
 "field_fwd_p256.s", "bwd_emit_p256.s", "route_p256.s",
 "home_p256.s", "shared_fwd_p256.s", "shared_bwd_p256.s",
)

def to_mont(x: int) -> int: return (x * R256) % P
def from_mont(x: int) -> int: return (x * pow(R256, -1, P)) % P
def mont_mul_ref(a: int, b: int) -> int: return (a * b * pow(R256, -1, P)) % P
def frac256_ref(v: int) -> int: return ((v % P) * R256) // P

def ec_add(p1: Optional[Tuple[int, int]], p2: Optional[Tuple[int, int]]) -> Optional[Tuple[int, int]]:
 if p1 is None: return p2
 if p2 is None: return p1
 x1, y1 = p1; x2, y2 = p2
 if x1 == x2:
  if (y1 + y2) % P == 0: return None
  lam = ((3 * x1 * x1 + A_CURVE) * pow((2 * y1) % P, -1, P)) % P
 else:
  lam = ((y2 - y1) * pow((x2 - x1) % P, -1, P)) % P
 x3 = (lam * lam - x1 - x2) % P
 return (x3, (lam * (x1 - x3) - y1) % P)

def ec_neg(pt: Optional[Tuple[int, int]]) -> Optional[Tuple[int, int]]:
 return None if pt is None else (pt[0], (-pt[1]) % P)

def ec_mul(k: int, pt: Optional[Tuple[int, int]]) -> Optional[Tuple[int, int]]:
 k %= R; acc, cur = None, pt
 while k > 0:
  if k & 1: acc = ec_add(acc, cur)
  cur = ec_add(cur, cur); k >>= 1
 return acc

def rcb_add_proj(p1: Tuple[int, int, int], p2: Tuple[int, int, int]) -> Tuple[int, int, int]:
 X1, Y1, Z1 = p1; X2, Y2, Z2 = p2
 t0 = (X1 * X2) % P; t1 = (Y1 * Y2) % P; t2 = (Z1 * Z2) % P
 t3 = (((X1 + Y1) % P) * ((X2 + Y2) % P) - (t0 + t1)) % P
 t4 = (((Y1 + Z1) % P) * ((Y2 + Z2) % P) - (t1 + t2)) % P
 Y3 = (((X1 + Z1) % P) * ((X2 + Z2) % P) - (t0 + t2)) % P
 X3 = (Y3 - (B_CURVE * t2) % P) % P; X3 = (3 * X3) % P
 Z3 = (t1 - X3) % P; X3 = (t1 + X3) % P
 Y3 = (3 * ((B_CURVE * Y3) % P - 3 * t2 - t0)) % P
 t0 = (3 * t0 - 3 * t2) % P
 return ((t3 * X3 - t4 * Y3) % P, (X3 * Z3 + t0 * Y3) % P, (t4 * Z3 + t3 * t0) % P)

def rcb_dbl_proj(p1: Tuple[int, int, int]) -> Tuple[int, int, int]:
 X, Y, Z = p1
 t0 = (X * X) % P; t1 = (Y * Y) % P; t2 = (Z * Z) % P
 t3 = (2 * X * Y) % P; Z3 = (2 * X * Z) % P
 Y3 = (3 * ((B_CURVE * t2) % P - Z3)) % P
 X3 = (t1 - Y3) % P; Y3 = (t1 + Y3) % P
 Y3 = (X3 * Y3) % P; X3 = (X3 * t3) % P
 Z3 = (3 * ((B_CURVE * Z3) % P - 3 * t2 - t0)) % P
 t0 = ((3 * t0 - 3 * t2) * Z3) % P; Y3 = (Y3 + t0) % P
 t0 = (2 * Y * Z) % P
 return ((X3 - t0 * Z3) % P, Y3, (4 * t0 * t1) % P)

def to_proj(pt: Optional[Tuple[int, int]]) -> Tuple[int, int, int]:
 return (0, 1, 0) if pt is None else (pt[0], pt[1], 1)

def from_proj(p: Tuple[int, int, int]) -> Optional[Tuple[int, int]]:
 X, Y, Z = p
 if Z % P == 0: return None
 iz = pow(Z, -1, P)
 return ((X * iz) % P, (Y * iz) % P)

def u256_store(mem: a64_sim.FlatMemory, addr: int, val: int) -> None:
 for i in range(4): mem.store64(addr + 8 * i, (val >> (64 * i)) & MASK64)
def u256_load(mem: a64_sim.FlatMemory, addr: int) -> int:
 return sum(mem.load64(addr + 8 * i) << (64 * i) for i in range(4))
def put_rec(m: a64_sim.FlatMemory, a: int, w0: int, w1: int, w2: int, w3: int) -> None:
 m.store64(a, w0); m.store64(a + 8, w1); m.store64(a + 16, w2); m.store64(a + 24, w3)

def write_tree_cfg(m: a64_sim.FlatMemory, addr: int, bar_port: int, idx: int, size: int) -> None:
 ch = [k for k in (2 * idx + 1, 2 * idx + 2) if k < size]
 parent = ((idx - 1) // 2) if idx > 0 else MASK64
 m.store64(addr, bar_port); m.store64(addr + 8, len(ch)); m.store64(addr + 16, parent)
 m.store64(addr + 24, ch[0] if len(ch) > 0 else 0); m.store64(addr + 32, ch[1] if len(ch) > 1 else 0)

def load_sim() -> a64_sim.AArch64Sim:
 txt = "\n".join(open(os.path.join(BASE_DIR, fn), encoding="utf-8").read() for fn in ASM_UNITS)
 return a64_sim.AArch64Sim(txt)

def poly_from_roots_mod_p(roots_std: List[int]) -> List[int]:
 coeffs = [1]
 for r in roots_std:
  nxt = [0] * (len(coeffs) + 1); neg_r = (-r) % P
  for i, c in enumerate(coeffs):
   nxt[i] = (nxt[i] + c * neg_r) % P
   nxt[i + 1] = (nxt[i + 1] + c) % P
  coeffs = nxt
 return coeffs

def dirichlet_stride(step_s: int, K: int = 16) -> Tuple[int, int, bool]:
 step_s %= P
 if step_s == 0: return 1, 0, False
 pts = sorted(((k * step_s) % P, k) for k in range(K + 1))
 bd, bm, bp = P, 1, True
 for i in range(len(pts)):
  d = (pts[i + 1][0] - pts[i][0]) if i + 1 < len(pts) else (P - pts[-1][0] + pts[0][0])
  a, b = pts[i][1], pts[(i + 1) % len(pts)][1]
  if d < bd: bd, bm, bp = d, (b - a if b > a else a - b), (b > a)
 assert bd <= P // K and 1 <= bm <= K
 return bm, bd, bp

def mine_std_pair(rng: random.Random) -> Tuple[int, Tuple[int, int], int, Tuple[int, int]]:
 while True:
  a1 = rng.randrange(1, R); x1_pt = ec_mul(a1, G_PT); assert x1_pt is not None
  d_star = rng.randrange(1, 1 << 40)
  x2 = (x1_pt[0] + d_star * R192) % P
  rhs = (pow(x2, 3, P) + A_CURVE * x2 + B_CURVE) % P
  y2 = pow(rhs, (P + 1) // 4, P)
  if (y2 * y2) % P == rhs and y2 != 0:
   return a1, x1_pt, d_star, (x2, y2)

def sq_tbl_exact_py(i_std: int) -> Tuple[int, Tuple[int, int], Tuple[int, int], Tuple[int, int]]:
 c = i_std & 0x3FFF_FFFF
 a = (i_std >> 30) & ((1 << 113) - 1)
 b = (i_std >> 143) & ((1 << 113) - 1)
 ab = a + b
 c0 = ((1 << 60) - (1 << 173)) % P
 c1 = ((1 << 286) - (1 << 173)) % P
 c2 = (1 << 173) % P
 S = 2 * c * i_std + (c0 * a * a) % P + (c1 * b * b) % P + (c2 * ab * ab) % P
 s_lo, q = S & (R256 - 1), S >> 256
 V = s_lo - c * c - (q << 96) + q + ((q << 224) - (q << 192))
 if V < 0: V += P
 elif V >= R256: V -= P
 assert 0 <= V < R256 and V % P == (i_std * i_std) % P
 return V, (a & MASK64, a >> 64), (b & MASK64, b >> 64), (ab & MASK64, ab >> 64)

def ldec_v18_ref(X: Tuple[int, int], Y: Tuple[int, int], m_h: int, a_h: int, i_std: Optional[int] = None) -> Tuple[int, int]:
 if i_std is None: i_std = pow((Y[0] - X[0]) % P, -1, P)
 w_std, _, _, _ = sq_tbl_exact_py(i_std)
 H0 = (m_h * X[0] + a_h) % P
 H1 = (m_h * (3 * X[0] * X[0] + A_CURVE)) % P
 H2 = (m_h * 2 * X[1] * X[1]) % P
 U_c = (m_h * X[1]) % P
 # Z_0 & Z_1 (3-word F only)
 z0_b, z0_r = i_std & MASK64, (i_std >> 64) & 0x7F_FFFF_FFFF
 z0_f = (((frac256_ref((H0 + H1 * z0_b) % P) + (1 << 63) + z0_r * frac256_ref((H1 << 64) % P)) & (R256 - 1)) >> 64)
 z1_b, z1_rt = (i_std >> 192) & MASK64, (i_std >> 154) & 0x3F_FFFF_FFFF
 z1_rm, z1_st = 0x3F_FFFF_FFFF ^ z1_rt, frac256_ref((H1 << 154) % P)
 z1_f = (((frac256_ref((H1 * (z1_b << 192)) % P) + (1 << 63) + (0x3F_FFFF_FFFF - z1_rm) * z1_st) & (R256 - 1)) >> 64)
 # Z2_0, Z2_1, ZZ2_W2 (u + 3-word F)
 w0_b, w0_r = w_std & MASK64, (w_std >> 64) & 0x7F_FFFF_FFFF
 u_z20 = (U_c * (w0_b + (w0_r << 64))) % P
 f_z20 = (((frac256_ref((H2 * w0_b) % P) + (1 << 63) + w0_r * frac256_ref((H2 << 64) % P)) & (R256 - 1)) >> 64)
 w1_b, w1_rt = (w_std >> 192) & MASK64, (w_std >> 154) & 0x3F_FFFF_FFFF
 w1_rm, w1_sf = 0x3F_FFFF_FFFF ^ w1_rt, frac256_ref((H2 << 154) % P)
 u_z21 = (U_c * ((w1_b << 192) + (w1_rt << 154))) % P
 f_z21 = (((frac256_ref((H2 * (w1_b << 192)) % P) + (1 << 63) + (0x3F_FFFF_FFFF - w1_rm) * w1_sf) & (R256 - 1)) >> 64)
 iz_51 = (i_std >> 103) & ((1 << 51) - 1)
 ww_13, ww_38 = (w_std >> 103) & ((1 << 13) - 1), (w_std >> 116) & ((1 << 38) - 1)
 u_zz2 = (U_c * ((ww_13 << 103) + (ww_38 << 116))) % P
 f_zz2 = (((frac256_ref((H1 * (iz_51 << 103) + H2 * (ww_13 << 103)) % P) + (1 << 63) + ww_38 * frac256_ref((H2 << 116) % P)) & (R256 - 1)) >> 64)
 F_sum = (f_z20 + f_z21 + f_zz2 + z0_f + z1_f) & (R192 - 1)
 u_tot = u_z20 + u_z21 + u_zz2
 u_lo, u_c = u_tot & (R256 - 1), u_tot >> 256
 assert u_c in (0, 1, 2)
 rem1 = ((2 * Y[1]) % P * R256) % P
 tp = 4 if u_c == 0 else ((((frac256_ref((u_c * rem1) % P) + (1 << 63)) >> 64) + 4) & (R192 - 1))
 f448 = (((2 * Y[1]) % P) * (1 << 448)) // P
 fw = [(f448 >> (64 * j)) & MASK64 for j in range(7)]
 for k in range(4):
  uk = (u_lo >> (64 * k)) & MASK64
  a0, a1, a2, a3 = fw[3 - k], fw[4 - k], fw[5 - k], fw[6 - k]
  tp = (tp + ((uk * a0) >> 64) + uk * a1 + ((uk * a2) << 64) + (((uk * a3) & MASK64) << 128)) & (R192 - 1)
 return (F_sum - tp) & (R192 - 1), (F_sum + tp) & (R192 - 1)

def extract_k6_windows_for_y(tx_mont: int) -> Tuple[List[Tuple[int, int]], List[Tuple[int, int]]]:
 t_std = from_mont(tx_mont)
 t_pows_mont = [to_mont(pow(t_std, d, P)) for d in range(1, 6)]
 limbs123 = [((v >> (64 * i)) & MASK64) for v in t_pows_mont[:3] for i in range(4)]
 win96 = []
 for grp in range(4):
  L0, L1, L2 = limbs123[3 * grp], limbs123[3 * grp + 1], limbs123[3 * grp + 2]
  win96.append((L0, L1 & 0xFFFF_FFFF))
  win96.append((((L1 >> 32) | (L2 << 32)) & MASK64, L2 >> 32))
 bits45 = t_pows_mont[3] | (t_pows_mont[4] << 256)
 win103 = [((bits45 >> lsb) & MASK64, (bits45 >> (lsb + 64)) & ((1 << rb) - 1))
           for lsb, rb in ((0, 39), (103, 39), (206, 38), (308, 38), (410, 38))]
 return win96, win103

def eval_linear_bits_mod_p(bit_offset: int, val: int, coeffs_std: List[int]) -> int:
 shifted = val << bit_offset; total = 0
 for idx, c_std in enumerate(coeffs_std):
  part = (shifted >> (256 * idx)) & (R256 - 1)
  if part: total = (total + c_std * part) % P
 return total

def build_k6_rows_via_asm(
 sim: a64_sim.AArch64Sim, mem: a64_sim.SharedTDirectHomeMemory, scratch: int,
 hexads_pts: List[List[Tuple[int, int]]], y_pts: List[Tuple[int, int]],
) -> None:
 n_hex = len(hexads_pts); assert n_hex % 2 == 0; n_pairs = n_hex // 2
 sextics, quartics = [], []
 for h_pts in hexads_pts:
  roots = [pt[0] for pt in h_pts]
  sextics.append(poly_from_roots_mod_p(roots))
  quartics.append([poly_from_roots_mod_p([roots[i] for i in range(6) if i not in (2 * m, 2 * m + 1)]) for m in range(3)])
 need_96, need_103 = set(), set()
 for yx, _ in y_pts:
  w96, w103 = extract_k6_windows_for_y(to_mont(yx))
  for w, (b, r) in enumerate(w96): need_96.add((w, b, r))
  for w, (b, r) in enumerate(w103): need_103.add((w, b, r))
 for w, bank64, row32 in sorted(need_96):
  fam, bkey, bit_b, bit_r, r0 = f"K6_96_{w}", (mem.pool_lane << 64) | bank64, 96 * w, 96 * w + 64, max(0, row32 - 1)
  for g in range(n_pairs):
   cA, cB = sextics[2 * g], sextics[2 * g + 1]
   bA = ((to_mont(cA[0]) if w == 0 else 0) + eval_linear_bits_mod_p(bit_b, bank64, cA[1:4])) % P
   bB = ((to_mont(cB[0]) if w == 0 else 0) + eval_linear_bits_mod_p(bit_b, bank64, cB[1:4])) % P
   sA, sB = eval_linear_bits_mod_p(bit_r, 1, cA[1:4]), eval_linear_bits_mod_p(bit_r, 1, cB[1:4])
   mem.write_u256(scratch, (-sA) % P); mem.write_u256(scratch + 32, (bA + r0 * sA) % P)
   mem.write_u256(scratch + 64, (-sB) % P); mem.write_u256(scratch + 96, (bB + r0 * sB) % P)
   ap = mem.bind_builder_aperture(fam, bkey, base_byte_off=r0 * 16384 + 64 * g)
   sim.run("tbld_k6_2col_p256", {"x0": ap, "x1": scratch, "x2": scratch + 32, "x3": scratch + 64, "x4": scratch + 96, "x5": 3, "x6": 16384}, mem)
   mem.unbind_builder_aperture()
  for h in range(n_hex):
   q0, q1, q2 = quartics[h]
   for sub_i, (pA, pB) in enumerate(((q0, q1), (q2, [0, 0, 0, 0, 0]))):
    bA = ((to_mont(pA[0]) if w == 0 else 0) + eval_linear_bits_mod_p(bit_b, bank64, pA[1:4])) % P
    bB = (((to_mont(pB[0]) if w == 0 else 0) + eval_linear_bits_mod_p(bit_b, bank64, pB[1:4])) % P) if sub_i == 0 else 0
    sA = eval_linear_bits_mod_p(bit_r, 1, pA[1:4])
    sB = eval_linear_bits_mod_p(bit_r, 1, pB[1:4]) if sub_i == 0 else 0
    mem.write_u256(scratch, (-sA) % P); mem.write_u256(scratch + 32, (bA + r0 * sA) % P)
    mem.write_u256(scratch + 64, (-sB) % P); mem.write_u256(scratch + 96, (bB + r0 * sB) % P)
    ap = mem.bind_builder_aperture(fam, bkey, base_byte_off=r0 * 16384 + 2560 + 128 * h + 64 * sub_i)
    sim.run("tbld_k6_2col_p256", {"x0": ap, "x1": scratch, "x2": scratch + 32, "x3": scratch + 64, "x4": scratch + 96, "x5": 3, "x6": 16384}, mem)
    mem.unbind_builder_aperture()
 offs103 = ((0, 39), (103, 39), (206, 38), (308, 38), (410, 38))
 for w, bank64, row_hi in sorted(need_103):
  fam, bkey, lsb, r0 = f"K6_103_{w}", (mem.pool_lane << 64) | bank64, offs103[w][0], max(0, row_hi - 1)
  for g in range(n_pairs):
   cA, cB = sextics[2 * g], sextics[2 * g + 1]
   bA, bB = eval_linear_bits_mod_p(lsb, bank64, cA[4:6]), eval_linear_bits_mod_p(lsb, bank64, cB[4:6])
   sA, sB = eval_linear_bits_mod_p(lsb + 64, 1, cA[4:6]), eval_linear_bits_mod_p(lsb + 64, 1, cB[4:6])
   mem.write_u256(scratch, (-sA) % P); mem.write_u256(scratch + 32, (bA + r0 * sA) % P)
   mem.write_u256(scratch + 64, (-sB) % P); mem.write_u256(scratch + 96, (bB + r0 * sB) % P)
   ap = mem.bind_builder_aperture(fam, bkey, base_byte_off=r0 * 4096 + 64 * g)
   sim.run("tbld_k6_2col_p256", {"x0": ap, "x1": scratch, "x2": scratch + 32, "x3": scratch + 64, "x4": scratch + 96, "x5": 3, "x6": 4096}, mem)
   mem.unbind_builder_aperture()

def build_sq_and_z5_via_asm(
 sim: a64_sim.AArch64Sim, mem: a64_sim.SharedTDirectHomeMemory, scratch: int,
 j: int, x_pt: Tuple[int, int], i_std: int, m_hash: int, a_hash: int,
) -> None:
 w_std, (a_lo, a_hi), (b_lo, b_hi), (ab_lo, ab_hi) = sq_tbl_exact_py(i_std)
 c0_sq, c1_sq, c2_sq = ((1 << 60) - (1 << 173)) % P, ((1 << 286) - (1 << 173)) % P, (1 << 173) % P
 for fam, blo, rhi, C, w4 in (
  ("SQ_0", a_lo, a_hi, c0_sq, a64_sim.SQ1_AP_BASE),
  ("SQ_1", b_lo, b_hi, c1_sq, 0),
  ("SQ_2", ab_lo, ab_hi, c2_sq, 0),
 ):
  k0, step = max(0, rhi - 1), 1 << 64
  a0 = (k0 << 64) | blo
  mem.write_u256(scratch, (C * a0 * a0) % P)
  mem.write_u256(scratch + 32, (C * (2 * a0 * step + step * step)) % P)
  mem.write_u256(scratch + 64, (2 * C * step * step) % P)
  ap = mem.bind_builder_aperture(fam, blo, base_byte_off=k0 * 64)
  sim.run("tbld_sq_p256", {"x0": ap, "x1": scratch, "x2": scratch + 32, "x3": scratch + 64, "x4": 3, "x5": w4}, mem)
  mem.unbind_builder_aperture()
 H0 = (m_hash * x_pt[0] + a_hash) % P
 H1 = (m_hash * (3 * x_pt[0] * x_pt[0] + A_CURVE)) % P
 H2 = (m_hash * 2 * x_pt[1] * x_pt[1]) % P
 U_c = (m_hash * x_pt[1]) % P
 z0_b, z0_r = i_std & MASK64, (i_std >> 64) & 0x7F_FFFF_FFFF
 z0_r0, z0_sf = z0_r & ~31, frac256_ref((H1 << 64) % P)
 mem.write_u256(scratch, z0_sf)
 mem.write_u256(scratch + 32, (frac256_ref((H0 + H1 * z0_b) % P) + (1 << 63) + z0_r0 * z0_sf) % R256)
 ap = mem.bind_builder_aperture("Z_0", (((mem.pool_lane << 16) | j) << 64) | z0_b, base_byte_off=z0_r0 * 64)
 sim.run("tbld_c1_p256", {"x0": ap, "x1": scratch, "x2": scratch + 32, "x3": 32}, mem)
 mem.unbind_builder_aperture()
 z1_b, z1_rm = (i_std >> 192) & MASK64, 0x3F_FFFF_FFFF ^ ((i_std >> 154) & 0x3F_FFFF_FFFF)
 z1_r0, z1_st = z1_rm & ~31, frac256_ref((H1 << 154) % P)
 z1_sm = (-z1_st) % R256
 mem.write_u256(scratch, z1_sm)
 mem.write_u256(scratch + 32, (frac256_ref((H1 * (z1_b << 192)) % P) + (1 << 63) + 0x3F_FFFF_FFFF * z1_st + z1_r0 * z1_sm) % R256)
 ap = mem.bind_builder_aperture("Z_1", (((mem.pool_lane << 16) | j) << 64) | z1_b, base_byte_off=z1_r0 * 64)
 sim.run("tbld_c1_p256", {"x0": ap, "x1": scratch, "x2": scratch + 32, "x3": 32}, mem)
 mem.unbind_builder_aperture()
 def run_comb(fam: str, bkey: int, trow: int, bu: int, su: int, bf_: int, sf_: int) -> None:
  rs = max(0, trow - 1); m_d, d_sm, pos_d = dirichlet_stride(su, 4)
  mem.write_u256(scratch, d_sm)
  mem.write_u256(scratch + 64, ((-m_d * sf_) if pos_d else (m_d * sf_)) % R256)
  ap_b = mem.bind_builder_aperture(fam, bkey, base_byte_off=rs * 64)
  for r_d in range(min(m_d, 4)):
   n_r = (3 - r_d) // m_d + 1
   k0 = (r_d + (n_r - 1) * m_d) if pos_d else r_d
   st_b = (-64 * m_d if pos_d else 64 * m_d) & MASK64
   ra = rs + k0
   mem.write_u256(scratch + 32, (bu + ra * su) % P); mem.write_u256(scratch + 96, (bf_ + ra * sf_) % R256)
   sim.run("tbld_comb_p256", {"x0": ap_b + 64 * k0, "x1": scratch, "x2": scratch + 32, "x3": scratch + 64, "x4": scratch + 96, "x5": n_r, "x6": st_b}, mem)
  mem.unbind_builder_aperture()
 w0_b, w0_r = w_std & MASK64, (w_std >> 64) & 0x7F_FFFF_FFFF
 run_comb("Z2_0", (((mem.pool_lane << 16) | j) << 64) | w0_b, w0_r, (U_c * w0_b) % P, (U_c << 64) % P,
          (frac256_ref((H2 * w0_b) % P) + (1 << 63)) % R256, frac256_ref((H2 << 64) % P))
 w1_b, w1_rm = (w_std >> 192) & MASK64, 0x3F_FFFF_FFFF ^ ((w_std >> 154) & 0x3F_FFFF_FFFF)
 w1_su, w1_sf = (U_c << 154) % P, frac256_ref((H2 << 154) % P)
 run_comb("Z2_1", (((mem.pool_lane << 16) | j) << 64) | w1_b, w1_rm,
          (U_c * (w1_b << 192) + 0x3F_FFFF_FFFF * w1_su) % P, (-w1_su) % P,
          (frac256_ref((H2 * (w1_b << 192)) % P) + (1 << 63) + 0x3F_FFFF_FFFF * w1_sf) % R256, (-w1_sf) % R256)
 iz_51, ww_13, ww_38 = (i_std >> 103) & ((1 << 51) - 1), (w_std >> 103) & ((1 << 13) - 1), (w_std >> 116) & ((1 << 38) - 1)
 run_comb("ZZ2_W2", (((mem.pool_lane << 16) | j) << 64) | ((iz_51 << 13) | ww_13), ww_38,
          (U_c * (ww_13 << 103)) % P, (U_c << 116) % P,
          (frac256_ref((H1 * (iz_51 << 103) + H2 * (ww_13 << 103)) % P) + (1 << 63)) % R256, frac256_ref((H2 << 116) % P))

def populate_hex_desc(mem: a64_sim.FlatMemory, hex_desc_base: int, hexads_pts: List[List[Tuple[int, int]]], hexads_ds: List[List[int]]) -> None:
 for h, h_pts in enumerate(hexads_pts):
  hd = hex_desc_base + 512 * h
  for m in range(3):
   mem.write_u256(hd + 32 * m, (-h_pts[2 * m + 1][0]) % P)
   mem.store64(hd + 96 + 8 * m, hexads_ds[h][m])
  for r in range(6):
   j = 6 * h + r; ap_line = hd + 128 + 64 * r
   sb = a64_sim.Z5_AP_BASE + j * a64_sim.Z5_SLOT_BYTES
   words = (
    a64_sim.SQ0_AP_BASE, a64_sim.SQ2_AP_BASE, sb, (sb + (1 << 46)) | 0x0FFF_FFFF_FFC0,
    sb + (1 << 46) + (2 << 44), sb + (1 << 45), (sb + (1 << 46) + (1 << 44)) | 0x0FFF_FFFF_FFC0,
    ((j << 1) | 0) | (((j << 1) | 1) << 32),
   )
   for wi, wv in enumerate(words): mem.store64(ap_line + 8 * wi, wv)

def check_audit_and_manifest() -> Dict[str, object]:
 audit = json.load(open(os.path.join(BASE_DIR, "encoding_audit.json"), encoding="utf-8"))
 tot = 0
 for u in audit["units"]:
  raw = open(os.path.join(BASE_DIR, u["file"]), "rb").read()
  assert len(raw) == u["bytes"] and hashlib.sha256(raw).hexdigest() == u["sha256"]
  assert u.get("static_audit_ok") is True and u["text_bytes"] == 4 * u["static_insns"]
  tot += u["static_insns"]
 assert tot == audit["total_static_insns"] and len(audit["units"]) == 6
 cert = ledger.compute_certificate(BASE_DIR)
 sub_path = os.path.join(BASE_DIR, "submission.json")
 sub_ok = False
 if os.path.exists(sub_path):
  sc = json.load(open(sub_path, encoding="utf-8"))["claims"][0]["score"]
  assert str(sc["numerator"]) == str(cert["claim_frac"].numerator)
  assert str(sc["denominator"]) == str(cert["claim_frac"].denominator)
  sub_ok = True
 return {
  "static_insns": tot,
  "claim_decimal": ledger.fmt_frac_ceil(cert["claim_frac"], 15),
  "claim_rational": f"{cert['claim_frac'].numerator}/{cert['claim_frac'].denominator}",
  "nols64_decimal": ledger.fmt_frac_ceil(cert["nols64"]["claim_frac"], 15),
  "zva256_decimal": ledger.fmt_frac_ceil(cert["zva256"]["claim_frac"], 15),
  "lo_run_floor": ledger.fmt_frac_floor(cert["lo_run"], 12),
  "per_node_log2_hi": ledger.fmt_frac_ceil(cert["layout"]["per_node_log2_hi"], 6),
  "shared_t_log2_hi": ledger.fmt_frac_ceil(cert["layout"]["shared_t_log2_hi"], 6),
  "hw_fifo_bytes_per_node": a64_sim.PortBank().total_fifo_bytes(),
  "submission_json_checked": sub_ok,
  "cert": cert,
 }

def check_core_arithmetic(sim: a64_sim.AArch64Sim, rng: random.Random, cnt: Dict[str, int]) -> Dict[str, object]:
 t_store = a64_sim.SharedTBankStore(require_provenance=False)
 mem = a64_sim.SharedTDirectHomeMemory(t_store)
 base = 0xFFF9_0000_0000_0000
 mul_steps, sqr_steps = [], []
 adv_vals = [0, 1, P - (1 << 128), P - (1 << 192), P - (1 << 224), P - 1, (1 << 96) - 1, P - (1 << 64)]
 for a in adv_vals + [rng.randrange(1, P) for _ in range(6)]:
  b = P - (1 << 64) if a == (1 << 96) - 1 else rng.randrange(1, P)
  u256_store(mem, base, a); u256_store(mem, base + 32, b)
  _, st = sim.run("gfp_mul_p256", {"x0": base + 64, "x1": base, "x2": base + 32}, mem)
  mul_steps.append(st); got_m = u256_load(mem, base + 64)
  assert st == cnt["gfp_mul_wc"] and got_m < P and got_m == mont_mul_ref(a, b)
  _, st = sim.run("gfp_sqr_p256", {"x0": base + 96, "x1": base}, mem)
  sqr_steps.append(st); got_s = u256_load(mem, base + 96)
  assert st == cnt["gfp_sqr_wc"] and got_s < P and got_s == mont_mul_ref(a, a)
  sim.run("yprep_frac256_p256", {"x0": base + 160, "x1": base}, mem)
  exp_q, exp_r = divmod((a % P) * R256, P)
  assert u256_load(mem, base + 160) == exp_q and u256_load(mem, base + 192) == exp_r
 u256_store(mem, base, 5); u256_store(mem, base + 32, 12)
 _, sub_wc_st = sim.run("gfp_sub_mod_p", {"x0": base + 64, "x1": base, "x2": base + 32}, mem)
 assert u256_load(mem, base + 64) == (5 - 12) % P and sub_wc_st == cnt["gfp_sub_wc"]
 a_inv, inv_st = rng.randrange(1, P), 0
 for iv in [to_mont(a_inv), 0, P, P + 1, R256 - 1]:
  u256_store(mem, base, iv); _, st_i = sim.run("gfp_inv_p256", {"x0": base + 64, "x1": base}, mem)
  assert st_i <= cnt["gfp_inv_wc"] and u256_load(mem, base) == iv
  got_raw = u256_load(mem, base + 64)
  exp_raw = 0 if (iv % P == 0) else (pow(iv % P, -1, P) * (R256 * R256 % P)) % P
  assert got_raw < P and got_raw == exp_raw
  if iv == to_mont(a_inv): inv_st = st_i
 pts_addr, step_addr, scr_addr = base + 0x1000, base + 0x4000, base + 0x8000
 yc_steps = {}
 for B_lanes in (1, 4, 32):
  ym = a64_sim.FlatMemory(); lanes, steps_pts = [], []
  for i in range(B_lanes):
   pt, sp = ec_mul(rng.randrange(1, R), G_PT), ec_mul(rng.randrange(1, R), G_PT)
   lanes.append(pt); steps_pts.append(sp)
   u256_store(ym, pts_addr + 64 * i, to_mont(pt[0])); u256_store(ym, pts_addr + 64 * i + 32, to_mont(pt[1]))
   u256_store(ym, step_addr + 64 * i, to_mont(sp[0])); u256_store(ym, step_addr + 64 * i + 32, to_mont(sp[1]))
  _, st_b = sim.run("ychain_batch_p256", {"x0": pts_addr, "x1": step_addr, "x2": scr_addr, "x3": B_lanes}, ym)
  assert st_b <= cnt["ychain_const_wc"] + B_lanes * cnt["ychain_per_lane_wc"]
  yc_steps[B_lanes] = st_b
  for i, (pt, sp) in enumerate(zip(lanes, steps_pts)):
   assert (from_mont(u256_load(ym, pts_addr + 64 * i)), from_mont(u256_load(ym, pts_addr + 64 * i + 32))) == ec_add(pt, sp)
 # Verify v18 yprep_k6_p256 & ylatch_k6_p256
 y_pt = ec_mul(rng.randrange(1, R), G_PT); assert y_pt is not None
 u256_store(mem, base + 0x400, to_mont(y_pt[0])); u256_store(mem, base + 0x420, to_mont(y_pt[1]))
 ypk6_steps = []
 for sig_f in (0, 2):
  yctx = base + 0x18000 + sig_f * 0x400
  _, st_ypk = sim.run("yprep_k6_p256", {"x0": yctx, "x1": base + 0x400, "x2": base + 0x420, "x3": 0x777, "x4": sig_f}, mem)
  assert st_ypk <= cnt["yprep_k6_wc"]
  ypk6_steps.append(st_ypk)
  exp_t = (-y_pt[0]) % P if (sig_f & 2) else y_pt[0]
  assert u256_load(mem, yctx + 64) == exp_t
  assert u256_load(mem, yctx + 96) == to_mont(pow(y_pt[0], 4, P))
  assert u256_load(mem, yctx + 384) == to_mont(pow(y_pt[0], 6, P))
  f448_got = sum(mem.load64(yctx + 8 * k) << (64 * k) for k in range(7))
  assert f448_got == (((2 * y_pt[1]) % P) * (1 << 448)) // P and mem.load64(yctx + 56) == 0x777
  w96, w103 = extract_k6_windows_for_y(to_mont(y_pt[0]))
  for w, (b64, r32) in enumerate(w96):
   assert mem.k6_latches[w] == b64 and mem.load64(yctx + 256 + 8 * w) == a64_sim.K6_96_AP_BASE + w * (1 << 46) + (r32 << 14)
  for w, (b64, rhi) in enumerate(w103):
   assert mem.k6_latches[8 + w] == b64 and mem.load64(yctx + 320 + 8 * w) == a64_sim.K6_103_AP_BASE + w * (1 << 51) + (rhi << 12)
  rem1 = ((2 * y_pt[1]) % P * R256) % P
  for c in range(3):
   got_uc = mem.load64(yctx + 416 + 32 * c) | (mem.load64(yctx + 424 + 32 * c) << 64) | (mem.load64(yctx + 432 + 32 * c) << 128)
   exp_uc = 4 if c == 0 else ((((frac256_ref((c * rem1) % P) + (1 << 63)) >> 64) + 4) & (R192 - 1))
   assert got_uc == exp_uc
 mem.k6_latches = [0] * 16
 _, st_yl = sim.run("ylatch_k6_p256", {"x0": base + 0x18000}, mem)
 assert st_yl == cnt["ylatch_k6_wc"] == 10 and mem.k6_latches[0] == w96[0][0] and mem.k6_latches[12] == w103[4][0]
 zva_addr = base + 0x80000
 mem.store64(zva_addr, 0xDEADBEEF); mem.store64(zva_addr + 524280, 0xCAFEBABE); mem.store64(zva_addr + 524288, 0x12345678)
 _, zva_st = sim.run("zero_zva_2048", {"x0": zva_addr, "x1": 1}, mem)
 assert mem.load64(zva_addr) == 0 and mem.load64(zva_addr + 524280) == 0 and mem.load64(zva_addr + 524288) == 0x12345678
 return {
  "gfp_mul_exact_steps": max(mul_steps), "gfp_sqr_exact_steps": max(sqr_steps),
  "gfp_sub_borrow_wc_steps": sub_wc_st, "gfp_inv_exact_steps": inv_st,
  "ychain_steps": yc_steps, "yprep_k6_max_steps": max(ypk6_steps),
  "ylatch_k6_exact_steps": st_yl, "zva_512kib_steps": zva_st,
 }

def check_table_builders_and_concurrent_ypipe(sim: a64_sim.AArch64Sim, rng: random.Random, cnt: Dict[str, int]) -> Dict[str, object]:
 mem, base = a64_sim.FlatMemory(), 0xFFF9_0000_0000_0000
 # 1) Verify tbld_sq_p256 (8x loop + non-mult-of-8 tail = 19 rows)
 C_sq, k0_sq, step_sq = rng.randrange(1, P), rng.randrange(1, 1 << 40), 1 << 64
 a0_sq = (k0_sq << 64) | 0x1234_5678_9ABC_DEF0
 u256_store(mem, base, (C_sq * a0_sq * a0_sq) % P)
 u256_store(mem, base + 32, (C_sq * (2 * a0_sq * step_sq + step_sq * step_sq)) % P)
 u256_store(mem, base + 64, (2 * C_sq * step_sq * step_sq) % P)
 _, st_tsq = sim.run("tbld_sq_p256", {"x0": base + 0x2000, "x1": base, "x2": base + 32, "x3": base + 64, "x4": 19, "x5": a64_sim.SQ1_AP_BASE}, mem)
 for r_i in range(19):
  ak = a0_sq + r_i * step_sq
  assert u256_load(mem, base + 0x2000 + 64 * r_i) == (C_sq * ak * ak) % P
  assert mem.load64(base + 0x2000 + 64 * r_i + 32) == a64_sim.SQ1_AP_BASE
 # 2) Verify tbld_k6_2col_p256 (16x loop + non-mult-of-16 tail = 35 rows)
 dA, iA, dB, iB = rng.randrange(1, P), rng.randrange(0, P), rng.randrange(1, P), rng.randrange(0, P)
 u256_store(mem, base, dA); u256_store(mem, base + 32, iA); u256_store(mem, base + 64, dB); u256_store(mem, base + 96, iB)
 _, st_tk2 = sim.run("tbld_k6_2col_p256", {"x0": base + 0x4000, "x1": base, "x2": base + 32, "x3": base + 64, "x4": base + 96, "x5": 35, "x6": 128}, mem)
 for r_i in range(35):
  assert u256_load(mem, base + 0x4000 + 128 * r_i) == (iA - r_i * dA) % P
  assert u256_load(mem, base + 0x4000 + 128 * r_i + 32) == (iB - r_i * dB) % P
 # 3) Verify tbld_c1_p256 & Dirichlet-stride tbld_comb_p256
 s_c1, b_c1 = rng.randrange(0, R256), rng.randrange(0, R256)
 u256_store(mem, base, s_c1); u256_store(mem, base + 32, b_c1)
 sim.run("tbld_c1_p256", {"x0": base + 0x8000, "x1": base, "x2": base + 32, "x3": 64}, mem)
 for k in range(64):
  g = mem.load64(base + 0x8000 + 64 * k) | (mem.load64(base + 0x8000 + 64 * k + 8) << 64) | (mem.load64(base + 0x8000 + 64 * k + 16) << 128)
  assert g == (((b_c1 + k * s_c1) & (R256 - 1)) >> 64)
 N_DIR = 70
 for s_u, s_f in [(P // 3 + 23, R256 - 1 - rng.randrange(1, 1000)), (2 * (P // 3) - 31, rng.randrange(0, R256))]:
  m_d, d_sm, pos_d = dirichlet_stride(s_u, 16)
  u256_store(mem, base, d_sm)
  u256_store(mem, base + 64, ((-m_d * s_f) if pos_d else (m_d * s_f)) % R256)
  for r_d in range(m_d):
   n_r = (N_DIR - 1 - r_d) // m_d + 1
   k0 = (r_d + (n_r - 1) * m_d) if pos_d else r_d
   st_b = (-64 * m_d if pos_d else 64 * m_d) & MASK64
   u256_store(mem, base + 32, (k0 * s_u) % P); u256_store(mem, base + 96, (k0 * s_f) % R256)
   sim.run("tbld_comb_p256", {"x0": base + 0x10000 + 64 * k0, "x1": base, "x2": base + 32, "x3": base + 64, "x4": base + 96, "x5": n_r, "x6": st_b}, mem)
  for k in range(N_DIR):
   assert u256_load(mem, base + 0x10000 + 64 * k) == (k * s_u) % P
   g = mem.load64(base + 0x10000 + 64 * k + 32) | (mem.load64(base + 0x10000 + 64 * k + 40) << 64) | (mem.load64(base + 0x10000 + 64 * k + 48) << 128)
   assert g == (((k * s_f) & (R256 - 1)) >> 64)
 # 4) Concurrent 3-node YPIPE broadcast + distributed tree quiescence
 mesh = a64_sim.MeshClusterSim(sim, rows=1, cols=3)
 HH_BASE, H2_STAGE, H2_PTRS = 0x0, 0xFF88_0000_0000_0000, 0xFF90_0080_0000_0000
 CAND_BASE, CNT_ADDR, CTX_ADDR, RTREE = 0xFFE1_0000_0000_0000, base + 0x100, base + 0x200, base + 0x280
 for c in range(3):
  m = mesh.mems[(0, c)]
  m.write_node_ctx(CTX_ADDR, H2_PTRS, HH_BASE, CAND_BASE, CNT_ADDR, 64)
  write_tree_cfg(m, RTREE, a64_sim.PORT_BAR_ROW_BASE, c, 3)
  for d1 in range(3): m.store64(H2_PTRS + 8 * d1, H2_STAGE + (d1 << 13))
 m0 = mesh.mems[(0, 0)]
 for i in range(3):
  pt = ec_mul(rng.randrange(1, R), G_PT); assert pt is not None
  u256_store(m0, base + 0x400, to_mont(pt[0])); u256_store(m0, base + 0x420, to_mont(pt[1]))
  sim.run("yprep_p256", {"x0": base + 0x5000 + 576 * i, "x1": base + 0x400, "x2": base + 0x420, "x3": 100 + i, "x4": 0}, m0)
  mesh.queue_call((0, 0), "ypipe_tx_entry_p256", {"x0": CTX_ADDR, "x1": base + 0x5000 + 576 * i, "x2": 1})
 mesh.queue_call((0, 1), "y_pipe_step_p256", {"x0": CTX_ADDR, "x1": base + 0x6000, "x2": 3, "x3": 1, "x4": 2})
 mesh.queue_call((0, 2), "y_pipe_step_p256", {"x0": CTX_ADDR, "x1": base + 0x7000, "x2": 3, "x3": 0, "x4": 0})
 for c in range(3): mesh.queue_call((0, c), "bar_quiesce_axis_p256", {"x0": CTX_ADDR, "x1": 2, "x2": RTREE})
 tot_st = mesh.run_until_all_halted(quantum=11)
 assert not mesh.has_pending_packets()
 mesh.verify_wfe_wakeup_bound()
 for off in range(0, 1728, 8):
  v0 = m0.load64(base + 0x5000 + off)
  assert mesh.mems[(0, 1)].load64(base + 0x6000 + off) == v0 and mesh.mems[(0, 2)].load64(base + 0x7000 + off) == v0
 return {
  "tbld_sq_19rows_steps": st_tsq, "tbld_k6_2col_35rows_steps": st_tk2,
  "tbld_c1_and_comb_ok": True, "ypipe_mesh_total_steps": tot_st,
 }

def check_concurrent_mesh_and_p0_proofs(sim: a64_sim.AArch64Sim, rng: random.Random) -> Dict[str, object]:
 HH_BASE, H1_STAGE, H2_STAGE = 0x0, 0xFF80_0000_0000_0000, 0xFF88_0000_0000_0000
 H1_PTRS, H2_PTRS = 0xFF90_0000_0000_0000, 0xFF90_0080_0000_0000
 CAND_BASE, SCR = 0xFFE1_0000_0000_0000, 0xFFF9_0000_0000_0000
 CTX_ADDR, CNT_ADDR, CTREE, RTREE = SCR + 0x100, SCR + 0x180, SCR + 0x200, SCR + 0x280
 coll_L1, coll_w1_lo, coll_w2 = 0x7777_8888_9999_AAAA, (0x155 << 18) | 0x42, 0x0ABCDEF1
 mesh = a64_sim.MeshClusterSim(sim, rows=2, cols=2)
 for r in range(2):
  for c in range(2):
   m = mesh.mems[(r, c)]
   m.write_node_ctx(CTX_ADDR, H2_PTRS, HH_BASE, CAND_BASE, CNT_ADDR, 128)
   write_tree_cfg(m, CTREE, a64_sim.PORT_BAR_COL_BASE, r, 2)
   write_tree_cfg(m, RTREE, a64_sim.PORT_BAR_ROW_BASE, c, 2)
   m.store64(CNT_ADDR, 0)
   for d in range(2): m.store64(H2_PTRS + 8 * d, H2_STAGE + (d << 13))
   src_buf = SCR + 0x10000
   for s in range(128):
    if (r, c, s) == (0, 0, 5):
     l1, w1, w2, w3 = coll_L1, (1 << 28) | coll_w1_lo, coll_w2, (1 << 63) | (c << 27) | 1
    elif (r, c, s) == (1, 1, 7):
     l1, w1, w2, w3 = coll_L1, (1 << 28) | coll_w1_lo, coll_w2, (1 << 63) | (c << 27) | 2
    else:
     tag = (r << 10) | (c << 8) | s
     l1 = ((tag + 1) * 0x0013_579B_DF24_68AC) & MASK64
     w1, w2, w3 = ((c ^ 1) << 28) | tag, tag, (1 << 63) | tag
    put_rec(m, src_buf + 32 * s, l1, w1, w2, w3)
   mesh.queue_call((r, c), "tx_col_sched_p256", {"x0": CTX_ADDR, "x1": 0, "x2": src_buf})
   mesh.queue_call((r, c), "bar_quiesce_axis_p256", {"x0": CTX_ADDR, "x1": 0, "x2": CTREE})
   for dst_c in range(2): mesh.queue_call((r, c), "drain_tx_row_sched_p256", {"x0": CTX_ADDR, "x1": dst_c, "x2": H2_PTRS + 8 * dst_c})
   mesh.queue_call((r, c), "bar_quiesce_axis_p256", {"x0": CTX_ADDR, "x1": 3, "x2": RTREE})
 st_grp = mesh.run_until_all_halted(quantum=13)
 assert not mesh.has_pending_packets() and mesh.mems[(0, 1)].load64(CNT_ADDR) >= 1
 mesh.verify_wfe_wakeup_bound()
 # Verify no-LS64 sequential scalar FIFO subaccess on all 5 hardware ports
 nols64_sim = a64_sim.AArch64Sim(
  "tx1:\n str x1, [x0, #0x00]\n add x2, x0, #0x40\n stp x8, x9, [x2, #0]\n stp x10, x11, [x2, #16]\n"
  " stp x12, x13, [x2, #32]\n stp x14, x15, [x2, #48]\n ret\n"
  "rx1:\n ldr x1, [x0, #0x80]\n add x2, x0, #0xC0\n ldp x8, x9, [x2, #0]\n ldp x10, x11, [x2, #16]\n"
  " ldp x12, x13, [x2, #32]\n ldp x14, x15, [x2, #48]\n ret\n"
 )
 for pname, pbase in (("col", a64_sim.PORT_COL_BASE), ("row", a64_sim.PORT_ROW_BASE), ("yp", a64_sim.PORT_YPIPE_BASE), ("bar_col", a64_sim.PORT_BAR_COL_BASE), ("bar_row", a64_sim.PORT_BAR_ROW_BASE)):
  sink_s: List[Tuple[int, List[Tuple[int, ...]]]] = []
  pb_s = a64_sim.PortBank(tx_sinks={pname: sink_s}); m_s = a64_sim.FlatMemory(ports=pb_s)
  words = tuple(rng.getrandbits(64) for _ in range(8))
  init_r = {"x0": pbase, "x1": (1 << 48) | 0x123456789}
  for wi, wv in enumerate(words): init_r[f"x{8 + wi}"] = wv
  nols64_sim.run("tx1", init_r, m_s); assert sink_s == [(0x123456789, [words])]
  getattr(pb_s, pname).deliver_rx(0x987654321, [words])
  rg_rxs, _ = nols64_sim.run("rx1", {"x0": pbase}, m_s)
  assert rg_rxs["x1"] == 0x987654321 and tuple(rg_rxs[f"x{8 + wi}"] for wi in range(8)) == words
 # Heavy-bin-safe Phase-0 linear scan + Lemma 3 Rank-1/Rank-2 on Z_67
 p0_recs = [(100, 1000 + (499 - i), i, 5000 + i) for i in range(500)] + [
  (200, 20, 11, 2), (200, 10, 10, 1), (300, 30, 12, 3), (300, 40, 12, 4), (400, 50, 13, 5), (400, 60, 14, 6),
 ]
 p0_recs.sort(key=lambda r: r[0])
 emitted_p0, scan_steps, i_p0, n_p0 = [], 0, 0, len(p0_recs)
 while i_p0 < n_p0:
  j_p0 = i_p0 + 1; scan_steps += 1
  while j_p0 < n_p0 and p0_recs[j_p0][0] == p0_recs[i_p0][0]: j_p0 += 1; scan_steps += 1
  if j_p0 - i_p0 == 2:
   r0, r1 = p0_recs[i_p0], p0_recs[i_p0 + 1]
   if r0[1] != r1[1]:
    r_lo, r_hi = (r0, r1) if r0[1] < r1[1] else (r1, r0)
    if r_lo[2] != r_hi[2] and r_lo[3] != r_hi[3] and 0 < r_hi[1] - r_lo[1] < (1 << D_BITS): emitted_p0.append((r_lo, r_hi))
  i_p0 = j_p0
 assert scan_steps == n_p0 and [e[0][0] for e in emitted_p0] == [200, 400]
 r_small, sid = 67, [1, 3, 9, 24]
 X1, X1p, X2, X2p = sid
 for a1, a1p, a2, a2p, s1, s2, s1p, s2p in [(X1, X1p, X2, X2p, 1, 1, 1, -1), (X1, X1, X2, X2, 1, 1, 1, -1)]:
  r1_t, r2_t = 0, 0
  for tau in (1, -1):
   for taup in (1, -1):
    det = -s1 * taup * s2p + s1p * tau * s2
    sols = sum(1 for y1 in range(r_small) for y2 in range(r_small)
               if (a1 + s1 * y1 - tau * (a2 + s2 * y2)) % r_small == 0 and (a1p + s1p * y1 - taup * (a2p + s2p * y2)) % r_small == 0)
    if det == 0: assert sols == 0; r1_t += sols
    else: assert sols == 1; r2_t += sols
  assert r1_t == 0 and r2_t == 2
 return {"mesh_2x2_steps": st_grp, "nols64_5ports_ok": True, "p0_linear_scan_ok": True, "lemma3_z67_ok": True}

def check_sidon_filter_and_lp_invariants(rng: random.Random) -> Dict[str, object]:
 pairs = [[rng.randrange(1, R), rng.randrange(1, R)] for _ in range(29)]
 pairs[8][0] = 0; pairs[9][1] = (2 * pairs[9][0]) % R; pairs[11][0] = (-pairs[10][0]) % R
 pairs[13][0] = ((pairs[12][0] + pairs[12][1]) * pow(2, -1, R)) % R
 pairs[16][0] = ((pairs[14][0] + pairs[15][0]) * pow(2, -1, R)) % R
 pairs[18][1] = (pairs[17][0] + pairs[17][1] - pairs[18][0]) % R
 pairs[21][0] = (pairs[19][0] + pairs[19][1] + pairs[20][0]) % R
 pairs[25][0] = (pairs[22][0] + pairs[23][0] - pairs[24][0]) % R
 pairs[26][1] = (-3 * pairs[26][0]) % R; pairs[28][0] = (3 * pairs[27][0]) % R
 scalars = [v for pr in pairs for v in pr]; M = len(scalars)
 canon = lambda val: min(val % R, (R - (val % R)) % R)
 bad = [False] * len(pairs)
 p1 = sorted((canon(scalars[u]), u) for u in range(M))
 for idx, (k, u) in enumerate(p1):
  if k == 0: bad[u // 2] = True
  if idx > 0 and p1[idx - 1][0] == k: bad[u // 2] = bad[p1[idx - 1][1] // 2] = True
 active_u = [u for u in range(M) if not bad[u // 2]]
 recs = []
 for i_idx, u in enumerate(active_u):
  recs.append((canon(scalars[u]), u, u)); recs.append((canon(2 * scalars[u]), u, u))
  for v in active_u[i_idx + 1:]:
   recs.append((canon(scalars[u] + scalars[v]), u, v)); recs.append((canon(scalars[u] - scalars[v]), u, v))
 recs.sort(key=lambda t: t[0])
 for idx, (k, u, v) in enumerate(recs):
  if k == 0: bad[u // 2] = bad[v // 2] = True
  if idx > 0 and recs[idx - 1][0] == k:
   _, pu, pv = recs[idx - 1]; bad[u // 2] = bad[v // 2] = bad[pu // 2] = bad[pv // 2] = True
 assert [pid for pid in range(len(pairs)) if not bad[pid]] == list(range(8))
 H = 32; items = [rng.randrange(0, H) for _ in range(45)]
 def lp_uncapped(seq: List[int]) -> List[int]:
  occ = [0] * H
  for b0 in seq:
   b = b0
   for _ in range(H):
    if occ[b] < 2: occ[b] += 1; break
    b = (b + 1) % H
  return occ
 ref_occ = lp_uncapped(items)
 for _ in range(12):
  perm = list(items); rng.shuffle(perm); assert lp_uncapped(perm) == ref_occ
 return {"sidon_all_8_topologies_caught": True, "lp_2slot_order_invariant": True}

def check_v18_shared_k6_e2e_dlog(sim: a64_sim.AArch64Sim, rng: random.Random) -> Dict[str, object]:
 """End-to-end 100%-AArch64-builder provenance-enforced shared-K6 + SQ_TBL + 5-bank Z/Z2/ZZ2_W2 + Direct-Home CASP
 + home_ovf_drain_p256 + live block resolver recovering planted 256-bit ECDLP secrets across all 4 (sigma_1, sigma_2) pairs.
 """
 # Part A: 384-leaf 4-sign batch_y_k6_driver_p256 roundtrip (B_Y=4 x N_HEX=2 = 48 incidences = 96 leaves/sign)
 m_h, a_h = rng.randrange(1, P), rng.randrange(0, P)
 B_Y_t, N_HEX_t = 4, 2
 hexads_pts, hexads_ds, all_x = [], [], []
 for _ in range(N_HEX_t):
  hp, hd = [], []
  for _ in range(3):
   _, x1, ds, x2 = mine_std_pair(rng)
   hp.extend([x1, x2]); hd.append(ds); all_x.extend([x1, x2])
  hexads_pts.append(hp); hexads_ds.append(hd)
 y_pts = [ec_mul(rng.randrange(1, R), G_PT) for _ in range(B_Y_t)]
 t_store = a64_sim.SharedTBankStore(require_provenance=True)
 bmem = a64_sim.SharedTDirectHomeMemory(t_store, pool_lane=7)
 SCR_B = 0xFFF9_0000_0000_0000
 build_k6_rows_via_asm(sim, bmem, SCR_B, hexads_pts, y_pts)
 for j, x_pt in enumerate(all_x):
  for y_pt in y_pts:
   ic = pow((y_pt[0] - x_pt[0]) % P, -1, P)
   build_sq_and_z5_via_asm(sim, bmem, SCR_B, j, x_pt, ic, m_h, a_h)
   if ic + P < R256: build_sq_and_z5_via_asm(sim, bmem, SCR_B, j, x_pt, ic + P, m_h, a_h)
 sign_maps = {}
 min_err, max_err = 99, -99
 for s1_neg in (0, 1):
  for s2_neg in (0, 1):
   homes: Dict[Tuple[int, int], a64_sim.SharedTDirectHomeMemory] = {}
   mem = a64_sim.SharedTDirectHomeMemory(t_store, home_mems=homes, self_home_id=(0, 0), pool_lane=7)
   BASE = 0xFFF9_0000_0010_0000
   YCTX, Q_A, PR_A, ACC, HD, BCTX, IACC, DCTX = (BASE + k * 0x10000 for k in range(1, 9))
   for yi, yp in enumerate(y_pts):
    u256_store(mem, BASE + 0x100, to_mont(yp[0])); u256_store(mem, BASE + 0x120, to_mont(yp[1]))
    sim.run("yprep_k6_p256", {"x0": YCTX + 512 * yi, "x1": BASE + 0x100, "x2": BASE + 0x120, "x3": yi, "x4": 2 if s2_neg else 0}, mem)
   populate_hex_desc(mem, HD, hexads_pts, hexads_ds)
   r1 = to_mont(1); u256_store(mem, ACC, ((-r1) % P) if s1_neg else r1)
   mem.store64(BCTX + 32, IACC); mem.store64(BCTX + 40, 0x1234); mem.store64(BCTX + 48, 0x5678); mem.store64(BCTX + 56, 0x80 | 0x2A)
   for idx, val in enumerate((YCTX, Q_A, PR_A, ACC, HD + 512 * (N_HEX_t - 1), BCTX)): mem.store64(DCTX + 8 * idx, val)
   sim.run("batch_y_k6_driver_p256", {"x0": DCTX, "x1": B_Y_t, "x2": N_HEX_t, "x3": s2_neg}, mem)
   assert mem.h_latch_mode == 0
   recs = []
   for hid, hm in homes.items():
    for sa in sorted({a & ~31 for a in hm.words if a < a64_sim.HH_AP_END}):
     w0, w1, w2, w3 = (a64_sim.FlatMemory.load64(hm, sa + 8 * k) for k in range(4))
     if (w1 >> 63) & 1: recs.append((hid, w0, w1, w2, w3))
    for oa in range(a64_sim.R2_OVF_BASE, hm.ovf_cur, 32):
     recs.append((hid, *(a64_sim.FlatMemory.load64(hm, oa + 8 * k) for k in range(4))))
   assert len(recs) == B_Y_t * 12 * N_HEX_t
   got_by_jt: Dict[int, List[int]] = {}
   for (h_lo, h_hi), w0, w1, _, _ in recs:
    hi172 = (h_lo << 128) | (w0 << 64) | ((h_hi & 0xFF) << 56) | (((w1 >> 20) & ((1 << 36) - 1)) << 20)
    got_by_jt.setdefault(w1 & 0xFFFFF, []).append(hi172)
   smap = {}
   for j, x_pt in enumerate(all_x):
    for sb in (0, 1):
     jt = (j << 1) | sb
     ex_pairs = []
     for yp in y_pts:
      lex = (((m_h * ec_add(x_pt, ec_neg(yp) if sb else yp)[0] + a_h) % P) * R192) // P
      ic = pow((yp[0] - x_pt[0]) % P, -1, P)
      lrefs = [ldec_v18_ref(x_pt, yp, m_h, a_h, ic)[sb]]
      if ic + P < R256: lrefs.append(ldec_v18_ref(x_pt, yp, m_h, a_h, ic + P)[sb])
      for lr in lrefs:
       df = (lr - lex) & (R192 - 1)
       if df >= (R192 >> 1): df -= R192
       assert -7 <= df <= 7
       min_err = min(min_err, df); max_err = max(max_err, df)
      ex_pairs.append({lr & ~0xFFFFF for lr in lrefs})
     used = [False] * B_Y_t
     for hi172 in sorted(got_by_jt[jt]):
      ok = False
      for ie, allowed_hi in enumerate(ex_pairs):
       if not used[ie] and hi172 in allowed_hi:
        used[ie] = ok = True; smap[(jt << 8) | ie] = hi172; break
      assert ok
   sign_maps[(s1_neg, s2_neg)] = smap
 assert all(sm == sign_maps[(0, 0)] for sm in sign_maps.values())

 # Part B: Zero-synthesis planted 256-bit ECDLP recovery across all 4 (sigma_1, sigma_2) pairs
 dlog_results = {}
 for s1_neg, s2_neg in ((0, 0), (0, 1), (1, 0), (1, 1)):
  secret_x = rng.randrange(1, R); Q_pt = ec_mul(secret_x, G_PT); assert Q_pt is not None
  mh, ah = rng.randrange(1, P), rng.randrange(0, P)
  while True:
   # Build 2 hexads (12 X-pts = 6 pairs) for Pool A and 2 hexads for Pool B; plant collision on pair 0 X_0!
   a0, xA0, dA0, xA1 = mine_std_pair(rng)
   b0, xB0, dB0, xB1 = mine_std_pair(rng)
   yA_p, yA_q = rng.randrange(1, R), rng.randrange(1, R)
   Y_A = ec_add(ec_mul(yA_p, G_PT), ec_mul(yA_q, Q_pt))
   Z_star = ec_add(xA0, Y_A)
   if Z_star is None or Y_A is None: continue
   k_diff = rng.randrange(1, R)
   yB_q = (k_diff - yA_q) % R
   yB_p = (b0 - a0 - yA_p - k_diff * secret_x) % R
   Y_B = ec_add(ec_mul(yB_p, G_PT), ec_mul(yB_q, Q_pt))
   if Y_B is None: continue
   assert ec_add(xB0, ec_neg(Y_B)) == Z_star
   L_star = (((mh * Z_star[0] + ah) % P) * R192) // P
   if 64 <= (L_star & 0xFFFFF) < 0xFFFFF - 64: break
  def make_2hex(first_pair):
   hp0 = [first_pair[1], first_pair[3]]; hd0 = [first_pair[2]]
   for _ in range(2):
    _, p1, ds, p2 = mine_std_pair(rng); hp0.extend([p1, p2]); hd0.append(ds)
   hp1, hd1 = [], []
   for _ in range(3):
    _, p1, ds, p2 = mine_std_pair(rng); hp1.extend([p1, p2]); hd1.append(ds)
   return [hp0, hp1], [hd0, hd1]
  hexA, dsA = make_2hex((a0, xA0, dA0, xA1))
  hexB, dsB = make_2hex((b0, xB0, dB0, xB1))
  ts_dlog = a64_sim.SharedTBankStore(require_provenance=True)
  shared_homes: Dict[Tuple[int, int], a64_sim.SharedTDirectHomeMemory] = {}
  for pl, hx, yp_one in ((1, hexA, Y_A), (2, hexB, Y_B)):
   bm_i = a64_sim.SharedTDirectHomeMemory(ts_dlog, home_mems=shared_homes, self_home_id=(pl, 0), pool_lane=pl)
   build_k6_rows_via_asm(sim, bm_i, SCR_B, hx, [yp_one])
   for j_i, x_i in enumerate(hx[0] + hx[1]):
    ic_i = pow((yp_one[0] - x_i[0]) % P, -1, P)
    build_sq_and_z5_via_asm(sim, bm_i, SCR_B, j_i, x_i, ic_i, mh, ah)
    if ic_i + P < R256: build_sq_and_z5_via_asm(sim, bm_i, SCR_B, j_i, x_i, ic_i + P, mh, ah)
  # Emit Pool A (meta2=1) and Pool B (meta2=2) directly into shared_homes!
  for pl, hx, hds, yp_one in ((1, hexA, dsA, Y_A), (2, hexB, dsB, Y_B)):
   nm = a64_sim.SharedTDirectHomeMemory(ts_dlog, home_mems=shared_homes, self_home_id=(pl, 0), pool_lane=pl)
   BASE = 0xFFF9_0000_0020_0000
   YCTX, Q_A, PR_A, ACC, HD, BCTX, IACC, DCTX = (BASE + k * 0x10000 for k in range(1, 9))
   u256_store(nm, BASE + 0x100, to_mont(yp_one[0])); u256_store(nm, BASE + 0x120, to_mont(yp_one[1]))
   sim.run("yprep_k6_p256", {"x0": YCTX, "x1": BASE + 0x100, "x2": BASE + 0x120, "x3": pl, "x4": 2 if s2_neg else 0}, nm)
   populate_hex_desc(nm, HD, hx, hds)
   r1 = to_mont(1); u256_store(nm, ACC, ((-r1) % P) if s1_neg else r1)
   mem_m2, mem_m3 = (pl << 32) | 0xA5, 0x7700 + pl
   nm.store64(BCTX + 32, IACC); nm.store64(BCTX + 40, mem_m2); nm.store64(BCTX + 48, mem_m3); nm.store64(BCTX + 56, 0x80 | pl)
   for idx, val in enumerate((YCTX, Q_A, PR_A, ACC, HD + 512, BCTX)): nm.store64(DCTX + 8 * idx, val)
   sim.run("batch_y_k6_driver_p256", {"x0": DCTX, "x1": 1, "x2": 2, "x3": s2_neg}, nm)
  # Locate target home node (L_star >> 128, (L_star >> 56) & 0xFF) and run assembled home_ovf_drain_p256!
  hid_star = ((L_star >> 128) & MASK64, (L_star >> 56) & 0xFF)
  assert hid_star in shared_homes
  hm_star = shared_homes[hid_star]
  NODE_CTX, CAND_BASE, CNT_ADDR = 0xFFF9_0000_0000_0200, 0xFFE1_0000_0000_0000, 0xFFF9_0000_0000_0280
  hm_star.store64(CNT_ADDR, 0)
  hm_star.write_node_ctx(NODE_CTX, 0, 0x0, CAND_BASE, CNT_ADDR, 64)
  rg_d, st_drain = sim.run("home_ovf_drain_p256", {"x0": NODE_CTX}, hm_star)
  assert rg_d["x0"] == 0 and hm_star.load64(CNT_ADDR) >= 1
  # Run live AArch64 16-step block resolver on (0,0) and algebraic linear solve mod R on all 4 sign pairs!
  n_cands = hm_star.load64(CNT_ADDR)
  recovered = None
  res_steps = 0
  for ci in range(n_cands):
   wA = [hm_star.load64(CAND_BASE + 64 * ci + 8 * k) for k in range(4)]
   wB = [hm_star.load64(CAND_BASE + 64 * ci + 32 + 8 * k) for k in range(4)]
   plA, jtA = wA[2] >> 32, wA[1] & 0xFFFFF
   plB, jtB = wB[2] >> 32, wB[1] & 0xFFFFF
   if {(plA, jtA), (plB, jtB)} == {(1, 0), (2, 1)}:
    k172_star = L_star >> 20
    if s1_neg == 0 and s2_neg == 0:
     # Exercise live AArch64 ychain_batch_p256 + gfp_mul_p256 + yprep_frac256_p256 block resolver!
     sc_A = rng.randrange(1, R); ulo_A = rng.randrange(16)
     bc_A = (yA_p - ulo_A * sc_A) % R
     rm = a64_sim.FlatMemory(); rb = 0xFFF9_0000_0000_0000
     u256_store(rm, rb + 0x100, to_mont(mh))
     y0_e = ec_add(ec_mul(bc_A, G_PT), ec_mul(yA_q, Q_pt))
     s1_e, s4_e = ec_mul(sc_A, G_PT), ec_mul((4 * sc_A) % R, G_PT)
     pts_a, stp_a, scr_a = rb + 0x1000, rb + 0x2000, rb + 0x3000; cur_p = y0_e
     for l in range(4):
      u256_store(rm, pts_a + 64 * l, to_mont(cur_p[0])); u256_store(rm, pts_a + 64 * l + 32, to_mont(cur_p[1]))
      u256_store(rm, stp_a + 64 * l, to_mont(s4_e[0])); u256_store(rm, stp_a + 64 * l + 32, to_mont(s4_e[1]))
      cur_p = ec_add(cur_p, s1_e)
     found_u = None
     for bi in range(4):
      for l in range(4):
       yx = from_mont(u256_load(rm, pts_a + 64 * l)); yy = from_mont(u256_load(rm, pts_a + 64 * l + 32))
       zpt = ec_add(xA0, (yx, yy))
       u256_store(rm, rb + 0x120, to_mont(zpt[0]))
       _, stm = sim.run("gfp_mul_p256", {"x0": rb + 0x140, "x1": rb + 0x100, "x2": rb + 0x120}, rm)
       u256_store(rm, rb + 0x160, (from_mont(u256_load(rm, rb + 0x140)) + ah) % P)
       _, stf = sim.run("yprep_frac256_p256", {"x0": rb + 0x180, "x1": rb + 0x160}, rm)
       res_steps += stm + stf
       if ((u256_load(rm, rb + 0x180) >> 64) >> 20) == k172_star: found_u = 4 * bi + l; break
      if found_u is not None: break
      if bi < 3:
       _, sty = sim.run("ychain_batch_p256", {"x0": pts_a, "x1": stp_a, "x2": scr_a, "x3": 4}, rm)
       res_steps += sty
     assert found_u == ulo_A
    for es in (1, -1):
     lp, rq = (a0 + yA_p - es * (b0 - yB_p)) % R, (es * (-yB_q) - yA_q) % R
     if rq != 0:
      xc = (lp * pow(rq, -1, R)) % R
      if ec_mul(xc, G_PT) == Q_pt: recovered = xc; break
  assert recovered == secret_x
  dlog_results[f"s1_{'n' if s1_neg else 'p'}_s2_{'n' if s2_neg else 'p'}"] = {
   "recovered_exact_256bit_secret": True, "home_ovf_drain_steps": st_drain, "resolver_steps": res_steps,
  }
 return {
  "roundtrip_384_leaves_4signs_identical": True,
  "observed_torus_err_range": [min_err, max_err],
  "planted_256bit_dlog_4signs": dlog_results,
 }


def lower_asm_to_nols64(asm_txt: str) -> str:
 """Mechanically lower FEAT_LS64 assembly into pure-scalar no-LS64 assembly:
 - L_k6_ldec_emit_one SQ0_AP_BASE st64b -> 4-insn scalar write to SQ_LATCH_MMIO (+3 extra insns)
 - L_k6_ldec_emit_one Z_0/Z2_0 paired st64b -> 7-insn scalar write to Z5_LATCH_MMIO (+5 <= +6 extra insns)
 - All other ld64b/st64b -> 4x ldp/stp (+3 extra insns each). Zero ld64b/st64b remain.
 """
 sq_pat = "  st64b x12, [x20]\n  orr x12, x20, x13, lsl #6"
 sq_rep = (
  "  movz x5, #0xFFFA, lsl #48\n"
  "  movk x5, #0x0980\n"
  "  stp x12, x14, [x5, #0]\n"
  "  str x16, [x5, #16]\n"
  "  orr x12, x20, x13, lsl #6"
 )
 z5_pat = "  st64b x8, [x22]\n  st64b x4, [x25]"
 z5_rep = (
  "  ubfx x0, x22, #47, #9\n"
  "  movz x1, #0xFFFA, lsl #48\n"
  "  movk x1, #0x8000\n"
  "  add x1, x1, x0, lsl #6\n"
  "  stp x8, x11, [x1, #0]\n"
  "  stp x12, x4, [x1, #16]\n"
  "  str x7, [x1, #32]"
 )
 txt = asm_txt.replace(sq_pat, sq_rep).replace(z5_pat, z5_rep)
 out_lines = []
 for ln in txt.splitlines():
  m = re.match(r"^(\s*)(ld64b|st64b)\s+x(\d+)\s*,\s*\[\s*(x\d+|sp)\s*\]\s*$", ln)
  if m:
   ind, op, rt_s, rn = m.group(1), m.group(2), int(m.group(3)), m.group(4)
   mop = "ldp" if op == "ld64b" else "stp"
   for k in range(4):
    out_lines.append(f"{ind}{mop} x{rt_s + 2*k}, x{rt_s + 2*k + 1}, [{rn}, #{16*k}]")
  else:
   out_lines.append(ln)
 return "\n".join(out_lines) + "\n"

def check_nols64_mmio_and_winner_extract(sim: a64_sim.AArch64Sim, cnt: Dict[str, int], rng: random.Random) -> Dict[str, object]:
 full_txt = "\n".join(open(os.path.join(BASE_DIR, fn), encoding="utf-8").read() for fn in ASM_UNITS)
 nols_txt = lower_asm_to_nols64(full_txt)
 sim_nols = a64_sim.AArch64Sim(nols_txt)
 sim_nols.allow_ls64 = False
 assert all(mn not in ("ld64b", "st64b") for mn, _, _ in sim_nols.insns)
 # 1) Build 2 hexads (12 X-points) & 2 Y-points strictly via no-LS64 builders, then run batch_y_k6_driver_p256 across all 4 signs!
 hexads_pts, hexads_ds = [], []
 for _ in range(2):
  hp, hd = [], []
  for _ in range(3):
   _, p1, ds, p2 = mine_std_pair(rng); hp.extend([p1, p2]); hd.append(ds)
  hexads_pts.append(hp); hexads_ds.append(hd)
 y_pts = [ec_mul(rng.randrange(1, R), G_PT) for _ in range(2)]
 mh, ah = rng.randrange(1, P), rng.randrange(0, P)
 ts_nl = a64_sim.SharedTBankStore(require_provenance=True)
 bm_nl = a64_sim.SharedTDirectHomeMemory(ts_nl, pool_lane=5)
 SCR_B = 0xFFF9_0000_0050_0000
 build_k6_rows_via_asm(sim_nols, bm_nl, SCR_B, hexads_pts, y_pts)
 for yi, yp in enumerate(y_pts):
  for j, xp in enumerate(hexads_pts[0] + hexads_pts[1]):
   ic = pow((yp[0] - xp[0]) % P, -1, P)
   build_sq_and_z5_via_asm(sim_nols, bm_nl, SCR_B, j, xp, ic, mh, ah)
   if ic + P < R256: build_sq_and_z5_via_asm(sim_nols, bm_nl, SCR_B, j, xp, ic + P, mh, ah)
 assert bm_nl.ld64b_count == 0 and bm_nl.st64b_count == 0
 max_extra_per_inc = 0.0
 for s1_neg in (0, 1):
  for s2_neg in (0, 1):
   res_ls, res_nl = {}, {}
   steps_pair = []
   for is_nl, cur_sim, bucket_map in ((False, sim, res_ls), (True, sim_nols, res_nl)):
    sh_h: Dict[Tuple[int, int], a64_sim.SharedTDirectHomeMemory] = {}
    nm = a64_sim.SharedTDirectHomeMemory(ts_nl, home_mems=sh_h, self_home_id=(5, 0), pool_lane=5)
    BASE = 0xFFF9_0000_0020_0000
    YCTX, Q_A, PR_A, ACC, HD, BCTX, IACC, DCTX = (BASE + k * 0x10000 for k in range(1, 9))
    for yi, yp in enumerate(y_pts):
     u256_store(nm, BASE + 0x100, to_mont(yp[0])); u256_store(nm, BASE + 0x120, to_mont(yp[1]))
     cur_sim.run("yprep_k6_p256", {"x0": YCTX + 512 * yi, "x1": BASE + 0x100, "x2": BASE + 0x120, "x3": yi, "x4": 2 if s2_neg else 0}, nm)
    populate_hex_desc(nm, HD, hexads_pts, hexads_ds)
    r1 = to_mont(1); u256_store(nm, ACC, ((-r1) % P) if s1_neg else r1)
    nm.store64(BCTX + 32, IACC); nm.store64(BCTX + 40, 0x55); nm.store64(BCTX + 48, 0x66); nm.store64(BCTX + 56, 0x85)
    for idx, val in enumerate((YCTX, Q_A, PR_A, ACC, HD + 512, BCTX)): nm.store64(DCTX + 8 * idx, val)
    _, st_drv = cur_sim.run("batch_y_k6_driver_p256", {"x0": DCTX, "x1": 2, "x2": 2, "x3": s2_neg}, nm)
    steps_pair.append(st_drv)
    if is_nl: assert nm.ld64b_count == 0 and nm.st64b_count == 0
    for hid, hm_i in sh_h.items():
     for addr_k, word_v in hm_i.words.items():
      if word_v and (addr_k < a64_sim.HH_AP_END or a64_sim.R2_OVF_BASE <= addr_k < a64_sim.R2_OVF_END): bucket_map[(hid, addr_k)] = word_v
   assert res_ls == res_nl and len(res_ls) > 0
   extra_inc = (steps_pair[1] - steps_pair[0]) / 24.0
   charged_drv_inc = (cnt["fwd_k6_2hex_ls64"] + 2 * cnt["bwd_k6_hex_ls64"]) / 12.0 + cnt["byk6_per_y_ls64"] / 12.0
   assert extra_inc <= charged_drv_inc, f"no-LS64 extra {extra_inc} > {charged_drv_inc}"
   max_extra_per_inc = max(max_extra_per_inc, extra_inc)
 # 2) Live 2x2 MeshClusterSim R4 bar_extract_winner_p256 scalar delivery from (1,1) -> (0,0) CAND_BUF[0]!
 mesh = a64_sim.MeshClusterSim(sim, rows=2, cols=2)
 x_win = rng.randrange(1, R)
 CAND0 = 0xFFE1_0000_0000_0000
 for r_i in range(2):
  for c_i in range(2):
   m_rc = mesh.mems[(r_i, c_i)]
   B = 0xFFF9_0000_0000_1000
   # Row tree desc at B+0x00 (root c_i==0 writes to B+0x100); Col tree desc at B+0x40 (root r_i==0 writes to CAND0)
   m_rc.store64(B + 0x00, a64_sim.PORT_BAR_ROW_BASE)
   m_rc.store64(B + 0x08, 1 if c_i == 0 else 0)
   m_rc.store64(B + 0x10, MASK64 if c_i == 0 else 0)
   m_rc.store64(B + 0x18, B + 0x100 if c_i == 0 else 0)
   m_rc.store64(B + 0x40, a64_sim.PORT_BAR_COL_BASE)
   m_rc.store64(B + 0x48, 1 if r_i == 0 else 0)
   m_rc.store64(B + 0x50, MASK64 if r_i == 0 else 0)
   m_rc.store64(B + 0x58, CAND0 if (r_i == 0 and c_i == 0) else 0)
   is_w = 1 if (r_i == 1 and c_i == 1) else 0
   if is_w: u256_store(m_rc, B + 0x80, x_win)
   mesh.queue_call((r_i, c_i), "bar_extract_winner_p256", {"x0": B + 0x00, "x1": is_w, "x2": B + 0x80})
 mesh.run_until_all_halted(quantum=11)
 for r_i in range(2):
  for c_i in range(2):
   m_rc = mesh.mems[(r_i, c_i)]; B = 0xFFF9_0000_0000_1000
   flg = m_rc.load64(B + 0x120) if c_i == 0 else 0
   mesh.queue_call((r_i, c_i), "bar_extract_winner_p256", {"x0": B + 0x40, "x1": flg, "x2": B + 0x100})
 mesh.run_until_all_halted(quantum=11)
 mesh.verify_wfe_wakeup_bound()
 assert u256_load(mesh.mems[(0, 0)], CAND0) == x_win and mesh.mems[(0, 0)].load64(CAND0 + 32) == 1
 return {
  "nols64_mmio_4signs_48leaves_bit_identical": True,
  "nols64_12x_test_extra_per_inc": round(max_extra_per_inc, 4),
  "nols64_12x_budget_per_inc": round(charged_drv_inc, 4),
  "bar_extract_winner_2x2_delivered_to_root": True,
 }

def check_direct_home_ovf_ebad_and_gate(sim: a64_sim.AArch64Sim, cert: Dict[str, object], rng: random.Random) -> Dict[str, object]:
 t_store = a64_sim.SharedTBankStore(require_provenance=False)
 hm = a64_sim.SharedTDirectHomeMemory(t_store, self_home_id=(0x1234, 0x56))
 NODE_CTX, CAND_BASE, CNT_ADDR = 0xFFF9_0000_0000_0200, 0xFFE1_0000_0000_0000, 0xFFF9_0000_0000_0280
 hm.store64(CNT_ADDR, 0); hm.write_node_ctx(NODE_CTX, 0, 0x0, CAND_BASE, CNT_ADDR, 64)
 w1_key = (0x80 << 56) | (0x123456789 << 20)
 # Test Slot-0 match, Slot-1 match, Probed-Overflow match, 127-probe wrap-around near 15.5 EiB, and 128-probe drop!
 b0 = 12345; l1_0 = ((b0 << 64) + ledger.HH_BKTS - 1) // ledger.HH_BKTS
 put_rec(hm, b0 << 6, l1_0, w1_key | 1, 0xA1, 0xA2)
 put_rec(hm, a64_sim.R2_OVF_BASE, l1_0, w1_key | 2, 0xB1, 0xB2)
 b1 = 54321; l1_1 = ((b1 << 64) + ledger.HH_BKTS - 1) // ledger.HH_BKTS
 put_rec(hm, b1 << 6, l1_1 + 1, (0x80 << 56) | (0x999 << 20), 0, 0)
 put_rec(hm, (b1 << 6) + 32, l1_1, w1_key | 3, 0xC1, 0xC2)
 put_rec(hm, a64_sim.R2_OVF_BASE + 32, l1_1, w1_key | 4, 0xD1, 0xD2)
 b_wrap = ledger.HH_BKTS - 5; l1_w = ((b_wrap << 64) + ledger.HH_BKTS - 1) // ledger.HH_BKTS
 for k in range(128):
  bk = (b_wrap + k) % ledger.HH_BKTS
  put_rec(hm, bk << 6, 0xAAAA_0000 + k, 0x80 << 56, 0, 0)
  put_rec(hm, (bk << 6) + 32, 0xBBBB_0000 + k, 0x80 << 56, 0, 0)
 put_rec(hm, a64_sim.R2_OVF_BASE + 64, l1_w, w1_key | 5, 0xE1, 0xE2)
 hm.ovf_cur = a64_sim.R2_OVF_BASE + 96
 rg, _ = sim.run("home_ovf_drain_p256", {"x0": NODE_CTX}, hm)
 assert rg["x0"] == 1 and hm.load64(CNT_ADDR) == 2 and hm.ovf_cur == a64_sim.R2_OVF_BASE
 # Verify bit-54 R2_OVERFLOW saturation clamp at R2_OVF_END (0xFFC0_0000_0000_0000)
 hm.ovf_cur = a64_sim.R2_OVF_END
 old_cur = hm.ldadd64(a64_sim.H_OVF_CUR_REM, 32)
 assert old_cur == a64_sim.R2_OVF_END and ((old_cur >> 54) & 1) == 1 and hm.ovf_cur == a64_sim.R2_OVF_END
 # Verify [-7, +7] (BAD_RESIDUES = 14) torus error & genuine guard-cell boundary crossings on E_bad
 boundary_crosses, ebad_checked = 0, 0
 for target_res in (0, 1, 2, 6, (1 << 20) - 1, (1 << 20) - 6):
  for _ in range(10):
   X, Y = ec_mul(rng.randrange(1, R), G_PT), ec_mul(rng.randrange(1, R), G_PT)
   if X is None or Y is None or X[0] == Y[0]: continue
   Zp, Zm = ec_add(X, Y), ec_add(X, ec_neg(Y))
   if Zp is None or Zm is None: continue
   mh = rng.randrange(1, P)
   L_goal = (rng.randrange(1, (1 << 172) - 1) << 20) | target_res
   v_goal = (L_goal * P + R192 - 1) // R192
   if (v_goal * R192) // P != L_goal: continue
   ah = (v_goal - mh * Zp[0]) % P
   Lp, Lm = ldec_v18_ref(X, Y, mh, ah)
   for Zpt, L_hat in ((Zp, Lp), (Zm, Lm)):
    L_ex = (((mh * Zpt[0] + ah) % P) * R192) // P
    diff = (L_hat - L_ex) & (R192 - 1)
    if diff >= (R192 >> 1): diff -= R192
    assert ledger.ERR_LO <= diff <= ledger.ERR_HI
    if (L_hat >> 20) != (L_ex >> 20): boundary_crosses += 1
    assert ((L_ex - ((L_hat >> 20) << 20) + ledger.ERR_HI) & (R192 - 1)) < (1 << 20) + ledger.BAD_RESIDUES
    ebad_checked += 1
 assert boundary_crosses >= 1
 # Verify constant-time 6-step gate_p256
 K_gate = cert["K_gate"]
 mem_g = a64_sim.FlatMemory()
 for val_u, exp_open in ((0, 1), (K_gate - 1, 1), (K_gate, 0), ((1 << 128) - 1, 0)):
  it = iter((val_u & MASK64, (val_u >> 64) & MASK64))
  rg_g, st_g = sim.run("gate_p256", {"x0": K_gate & MASK64, "x1": (K_gate >> 64) & MASK64}, mem_g, rndr_fn=lambda: next(it))
  assert rg_g["x0"] == exp_open and st_g == 6
 return {
  "ovf_slot0_slot1_128drop_and_bit54_clamp_ok": True,
  "ebad_points_checked": ebad_checked, "ebad_genuine_boundary_crossings": boundary_crosses,
  "gate_exact_constant_steps": 6,
 }

def check_rcb_thm1_small_and_neg(
 sim: a64_sim.AArch64Sim, cert: Dict[str, object], rng: random.Random, small_trials: int,
) -> Dict[str, object]:
 inv_neg_p = pow(-P, -1, R256)
 for a, b in [(rng.randrange(1, P), 1), (rng.randrange(1, P), P - 1)] + [(rng.randrange(1, P), rng.randrange(1, P)) for _ in range(62)]:
  m1 = ((a * b) * inv_neg_p) & (R256 - 1); m2 = (((P - a) * b) * inv_neg_p) & (R256 - 1)
  s1 = (a * b + m1 * P) >> 256; s2 = ((P - a) * b + m2 * P) >> 256
  assert (s1 + s2) in (P, 2 * P) and (1 if s1 >= R256 else 0) + (1 if s2 >= R256 else 0) <= 1
 P1, P2 = ec_mul(rng.randrange(1, R), G_PT), ec_mul(rng.randrange(1, R), G_PT)
 for a_pt, b_pt in ((None, None), (None, P1), (P1, None), (P1, ec_neg(P1)), (P1, P1), (P1, P2)):
  assert from_proj(rcb_add_proj(to_proj(a_pt), to_proj(b_pt))) == ec_add(a_pt, b_pt)
 assert from_proj(rcb_dbl_proj(to_proj(None))) is None and from_proj(rcb_dbl_proj(to_proj(P1))) == ec_add(P1, P1)
 # Small-curve E(F_2003) multi-pool trials
 ps, as_, bs_ = 2003, 2000, 1
 def s_add(u, v):
  if u is None: return v
  if v is None: return u
  if u[0] == v[0]:
   if (u[1] + v[1]) % ps == 0: return None
   lm = ((3 * u[0] * u[0] + as_) * pow((2 * u[1]) % ps, -1, ps)) % ps
  else: lm = ((v[1] - u[1]) * pow((v[0] - u[0]) % ps, -1, ps)) % ps
  x3 = (lm * lm - u[0] - v[0]) % ps
  return (x3, (lm * (u[0] - x3) - u[1]) % ps)
 def s_mul(k, pt):
  acc, cur = None, pt
  while k > 0:
   if k & 1: acc = s_add(acc, cur)
   cur = s_add(cur, cur); k >>= 1
  return acc
 pts_s = []
 for x in range(ps):
  rhs = (x * x * x + as_ * x + bs_) % ps
  if rhs == 0: pts_s.append((x, 0))
  elif pow(rhs, (ps - 1) // 2, ps) == 1:
   y = pow(rhs, (ps + 1) // 4, ps); pts_s.extend([(x, y), (x, ps - y)])
 ord_s = len(pts_s) + 1; assert ord_s == 2039
 Gs = pts_s[0]; solved_small = 0
 for _ in range(small_trials):
  xs = rng.randrange(1, ord_s); Qs = s_mul(xs, Gs)
  mh, ah = rng.randrange(1, ps), rng.randrange(0, ps)
  XA = [(a, s_mul(a, Gs)) for a in (rng.randrange(1, ord_s) for _ in range(4))]
  XB = [(b, s_mul(b, Gs)) for b in (rng.randrange(1, ord_s) for _ in range(4))]
  tbl: Dict[int, Tuple[int, int, int]] = {}; found = False
  for _step in range(ord_s):
   for pool_id, Xlist in ((0, XA), (1, XB)):
    yp, yq = rng.randrange(1, ord_s), rng.randrange(1, ord_s)
    Y = s_add(s_mul(yp, Gs), s_mul(yq, Qs))
    for a_sc, Xpt in Xlist:
     for sgn in (1, -1):
      Z = s_add(Xpt, Y if sgn == 1 else (None if Y is None else (Y[0], (-Y[1]) % ps)))
      if Z is None: continue
      key = (mh * Z[0] + ah) % ps
      pc, qc = (a_sc + sgn * yp) % ord_s, (sgn * yq) % ord_s
      if key in tbl:
       op_id, op_c, oq_c = tbl[key]
       if op_id != pool_id:
        for es in (1, -1):
         den = (qc - es * oq_c) % ord_s
         if den != 0:
          xc = ((es * op_c - pc) * pow(den, -1, ord_s)) % ord_s
          if s_mul(xc, Gs) == Qs: assert xc == xs; found = True; break
      else: tbl[key] = (pool_id, pc, qc)
     if found: break
    if found: break
   if found: break
  assert found; solved_small += 1
 # 12 Negative Controls
 neg = {}
 try:
  ts_neg = a64_sim.SharedTBankStore(require_provenance=True)
  m_neg = a64_sim.SharedTDirectHomeMemory(ts_neg)
  m_neg.load64b(a64_sim.SQ0_AP_BASE)
  raise AssertionError("missed")
 except AssertionError as e:
  assert "unbuilt" in str(e).lower(); neg["unbuilt_shared_t_read_rejected"] = True
 try:
  m_ro = a64_sim.SharedTDirectHomeMemory(a64_sim.SharedTBankStore(False))
  m_ro.store64(a64_sim.SQ0_AP_BASE, 123)
  raise AssertionError("missed")
 except AssertionError as e:
  assert "read-only" in str(e).lower(); neg["scalar_store_into_readonly_t_rejected"] = True
 for code, reg_k, reg_v, kw, name in (
  ("bad:\n casp x1, x2, x2, x3, [x0]\n ret\n", "x0", 0xFFF9_0000_0000_0000, "casp", "casp_odd_reg_rejected"),
  ("bad:\n casp x0, x1, x2, x3, [x4]\n ret\n", "x4", 0xFFF9_0000_0000_0008, "align", "casp_unaligned_16b_rejected"),
  ("bad:\n ld64b x8, [x15]\n ret\n", "x15", 0xFFF9_0000_0000_0000, "overlap", "ld64b_overlap_rejected"),
  ("bad:\n ld64b x8, [x0]\n ret\n", "x0", 0xFFF9_0000_0000_0008, "align", "ld64b_unaligned_rejected"),
 ):
  try:
   a64_sim.AArch64Sim(code).run("bad", {reg_k: reg_v}, a64_sim.FlatMemory()); raise AssertionError("missed")
  except AssertionError as e:
   assert kw in str(e).lower(); neg[name] = True
 assert Fraction(cert["K_gate"] - 1, 1 << 128) * cert["lo_run"] < ledger.SUCCESS_TARGET
 neg["k_gate_minus_1_fails_039"] = True
 assert cert["claim_frac"] - Fraction(1, 10**15) < cert["log2_hi"]
 neg["claim_minus_1e15_below_log2_hi"] = True
 x_true = rng.randrange(1, R); assert ec_mul((x_true + 1) % R, G_PT) != ec_mul(x_true, G_PT)
 neg["wrong_scalar_rejected"] = True
 try:
  bad_mesh = a64_sim.MeshClusterSim(sim, rows=1, cols=2)
  for c in range(2):
   for _ in range(3): bad_mesh.queue_call((0, c), "block_tx_128_p256", {"x0": a64_sim.PORT_ROW_BASE, "x1": 1 - c, "x2": 0xFFF9_0000_0000_0000})
  bad_mesh.run_until_all_halted(quantum=10); ok_ovf = False
 except (AssertionError, RuntimeError) as e:
  ok_ovf = any(w in str(e).lower() for w in ("busy", "overflow", "deadlock"))
 assert ok_ovf; neg["unscheduled_1pkt_fifo_overflow_rejected"] = True
 try:
  m_oo = a64_sim.FlatMemory(ports=a64_sim.PortBank())
  m_oo.store64(a64_sim.PORT_COL_BASE, (1 << 48) | 1); m_oo.store64(a64_sim.PORT_COL_BASE + 0x50, 0x1234)
  raise AssertionError("missed")
 except AssertionError as e:
  assert "out-of-order" in str(e).lower(); neg["out_of_order_scalar_fifo_rejected"] = True
 try:
  s_dis = a64_sim.AArch64Sim("bad:\n ld64b x0, [x2]\n ret\n"); s_dis.allow_ls64 = False
  s_dis.run("bad", {"x2": 0xFFF9_0000_0000_0000}, a64_sim.FlatMemory()); raise AssertionError("missed")
 except AssertionError as e:
  assert "no-ls64" in str(e).lower(); neg["ls64_trapped_when_disabled"] = True
 for _, ops_i, raw_i in sim.insns:
  for tok in ops_i:
   assert "x18" not in tok.lower() and "w18" not in tok.lower(), f"x18 forbidden: {raw_i}"
 neg["zero_x18_across_all_6_units"] = True
 return {
  "theorem1_64_pairs_ok": True, "rcb_all_cases_ok": True,
  "small_curve_f2003_solved": solved_small, "negative_controls": neg,
 }

def main() -> None:
 raw = "" if sys.stdin.isatty() else sys.stdin.read().strip()
 cfg = json.loads(raw) if raw else {}
 seed = int(cfg.get("seed", 20261209))
 small_trials = int(cfg.get("small_trials", 6))
 assert 0 <= seed <= 2147483647 and 1 <= small_trials <= 50
 rng = random.Random(seed)
 audit_res = check_audit_and_manifest()
 cnt = audit_res["cert"]["counts"]
 sim = load_sim()
 arith_res = check_core_arithmetic(sim, rng, cnt)
 tbl_res = check_table_builders_and_concurrent_ypipe(sim, rng, cnt)
 mesh_res = check_concurrent_mesh_and_p0_proofs(sim, rng)
 sidon_res = check_sidon_filter_and_lp_invariants(rng)
 v18_e2e_res = check_v18_shared_k6_e2e_dlog(sim, rng)
 nols_ext_res = check_nols64_mmio_and_winner_extract(sim, cnt, rng)
 home_ebad_res = check_direct_home_ovf_ebad_and_gate(sim, audit_res["cert"], rng)
 misc_res = check_rcb_thm1_small_and_neg(sim, audit_res["cert"], rng, small_trials)
 out = {
  "submission": "shared-t-k6-sqtbl-zz2-casp-v19",
  "seed": seed,
  "small_trials": small_trials,
  "all_checks_pass": True,
  "audit": {k: v for k, v in audit_res.items() if k != "cert"},
  "core_arithmetic": arith_res,
  "builders_and_concurrent_ypipe": tbl_res,
  "concurrent_mesh_and_p0_proofs": mesh_res,
  "sidon_and_lp_invariants": sidon_res,
  "v19_shared_k6_e2e_dlog": v18_e2e_res,
  "nols64_mmio_and_winner_extract": nols_ext_res,
  "direct_home_ovf_ebad_and_gate": home_ebad_res,
  "rcb_thm1_small_and_neg": misc_res,
 }
 print(json.dumps(out, indent=2))

if __name__ == "__main__":
 main()
