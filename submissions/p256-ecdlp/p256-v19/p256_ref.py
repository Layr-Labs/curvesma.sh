"""Pure-Python NIST P-256 arithmetic, complete RCB-2016 formulas, and rescaled Toom-6 reference helpers.

Author: odinfree. Pure 7-bit ASCII.
"""
from __future__ import annotations
import random
import a64_sim
import ledger

P = ledger.P
R = ledger.R
R256 = 1 << 256
EPS = R256 - P
M64 = (1 << 64) - 1
R_MOD = R256 % P
INV_R = pow(R256, -1, P)
A_EC = (P - 3) % P
B_EC = 0x5AC635D8_AA3A93E7_B3EBBD55_769886BC_651D06B0_CC53B0F6_3BCE3C3E_27D2604B
GX = 0x6B17D1F2_E12C4247_F8BCE6E5_63A440F2_77037D81_2DEB33A0_F4A13945_D898C296
GY = 0x4FE342E2_FE1A7F9B_8EE7EB4A_7C0F9E16_2BCE3357_6B315ECE_CBB64068_37BF51F5
GEN = (GX, GY)


def to_mont(x: int) -> int:
  return (x * R_MOD) % P


def from_mont(x: int) -> int:
  return (x * INV_R) % P


def mont_mul(a: int, b: int) -> int:
  return (a * b * INV_R) % P


def st_u256(mem: a64_sim.FlatMemory, addr: int, val: int) -> None:
  for i in range(4):
    mem.store64(addr + 8 * i, (val >> (64 * i)) & M64)


def ld_u256(mem: a64_sim.FlatMemory, addr: int) -> int:
  return sum(mem.load64(addr + 8 * i) << (64 * i) for i in range(4))


def frac256(v: int) -> int:
  return ((v % P) << 256) // P


def frac320_round(v: int) -> int:
  return (((v % P) << 320) // P + (1 << 127)) & ((1 << 320) - 1)


def ec_add(p1, p2):
  if p1 is None:
    return p2
  if p2 is None:
    return p1
  x1, y1 = p1
  x2, y2 = p2
  if x1 == x2:
    if (y1 + y2) % P == 0:
      return None
    lam = ((3 * x1 * x1 + A_EC) * pow((2 * y1) % P, -1, P)) % P
  else:
    lam = ((y2 - y1) * pow((x2 - x1) % P, -1, P)) % P
  x3 = (lam * lam - x1 - x2) % P
  y3 = (lam * (x1 - x3) - y1) % P
  return (x3, y3)


def ec_neg(pt):
  return None if pt is None else (pt[0], (P - pt[1]) % P)


def ec_mul(k: int, pt):
  k %= R
  acc = None
  cur = pt
  while k:
    if k & 1:
      acc = ec_add(acc, cur)
    cur = ec_add(cur, cur)
    k >>= 1
  return acc


def rcb_add(p1, p2):
  X1, Y1, Z1 = p1
  X2, Y2, Z2 = p2
  t0 = (X1 * X2) % P
  t1 = (Y1 * Y2) % P
  t2 = (Z1 * Z2) % P
  t3 = (((X1 + Y1) % P) * ((X2 + Y2) % P) - (t0 + t1)) % P
  t4 = (((Y1 + Z1) % P) * ((Y2 + Z2) % P) - (t1 + t2)) % P
  Y3 = (((X1 + Z1) % P) * ((X2 + Z2) % P) - (t0 + t2)) % P
  X3 = (3 * (Y3 - (B_EC * t2) % P)) % P
  Z3 = (t1 - X3) % P
  X3 = (t1 + X3) % P
  Y3 = (3 * ((B_EC * Y3) % P - 3 * t2 - t0)) % P
  t0 = (3 * t0 - 3 * t2) % P
  return ((t3 * X3 - t4 * Y3) % P, (X3 * Z3 + t0 * Y3) % P, (t4 * Z3 + t3 * t0) % P)


def rcb_dbl(p1):
  X, Y, Z = p1
  t0 = (X * X) % P
  t1 = (Y * Y) % P
  t2 = (Z * Z) % P
  t3 = (2 * X * Y) % P
  Z3 = (2 * X * Z) % P
  Y3 = (3 * ((B_EC * t2) % P - Z3)) % P
  X3 = (t1 - Y3) % P
  Y3 = (t1 + Y3) % P
  Y3 = (X3 * Y3) % P
  X3 = (X3 * t3) % P
  Z3 = (3 * ((B_EC * Z3) % P - 3 * t2 - t0)) % P
  t0 = ((3 * t0 - 3 * t2) * Z3) % P
  Y3 = (Y3 + t0) % P
  t0 = (2 * Y * Z) % P
  return ((X3 - t0 * Z3) % P, Y3, (4 * t0 * t1) % P)


def to_proj(pt):
  return (0, 1, 0) if pt is None else (pt[0], pt[1], 1)


def from_proj(p):
  X, Y, Z = p
  if Z == 0:
    return None
  iz = pow(Z, -1, P)
  return ((X * iz) % P, (Y * iz) % P)


def _solve_mod_p(A, b):
  n = len(b)
  M = [[A[i][j] % P for j in range(n)] + [b[i] % P] for i in range(n)]
  for col in range(n):
    piv = next(r for r in range(col, n) if M[r][col] != 0)
    M[col], M[piv] = M[piv], M[col]
    inv = pow(M[col][col], -1, P)
    M[col] = [(x * inv) % P for x in M[col]]
    for r in range(n):
      if r != col and M[r][col] != 0:
        fac = M[r][col]
        M[r] = [(M[r][c] - fac * M[col][c]) % P for c in range(n + 1)]
  return [M[i][n] for i in range(n)]


def toom6_weights():
  """Exact Vandermonde quadratic (11) and linear (6+5) weights for rescaled 2*z = 2*d0 + sum_{i>=1} d_i B^i, B=2^43."""
  B = 1 << 43
  inv2 = pow(2, -1, P)
  inv4 = (inv2 * inv2) % P
  pts = ledger.TOOM6_PTS
  assert ledger.TOOM6_BS == (42, 43, 43, 43, 43, 42)
  u_pts = [[(cs[0] * inv2) % P] + [cs[i] % P for i in range(1, 6)] for cs in pts]
  V_quad = []
  for us in u_pts:
    row = [None] * 11
    for i in range(6):
      for j in range(6):
        val = (us[i] * us[j]) % P
        if row[i + j] is None:
          row[i + j] = val
        else:
          assert row[i + j] == val
    V_quad.append(row)
  VT_q = [[V_quad[k][r] for k in range(11)] for r in range(11)]
  w_q = _solve_mod_p(VT_q, [(pow(B, r, P) * inv4) % P for r in range(11)])
  VT_l = [[u_pts[k][i] for k in range(6)] for i in range(6)]
  v_l = _solve_mod_p(VT_l, [(pow(B, i, P) * inv2) % P for i in range(6)]) + [0] * 5
  return w_q, v_l


def _split_rescaled_toom6(z_val: int) -> list[int]:
  d0 = z_val & ((1 << 42) - 1)
  d1 = (z_val >> 42) & ((1 << 43) - 1)
  d2 = (z_val >> 85) & ((1 << 43) - 1)
  d3 = (z_val >> 128) & ((1 << 43) - 1)
  d4 = (z_val >> 171) & ((1 << 43) - 1)
  d5 = z_val >> 214
  return [d0, d1, d2, d3, d4, d5]


def _make_octad_points(rng: random.Random):
  def lift_x(x: int):
    rhs = (pow(x, 3, P) + A_EC * x + B_EC) % P
    y = pow(rhs, (P + 1) // 4, P)
    return (x, y) if (y * y) % P == rhs else None

  x0_pt = ec_mul(rng.randrange(1, R), GEN)
  x1_pt = ec_mul(rng.randrange(1, R), GEN)
  s = (x0_pt[0] + x1_pt[0]) % P
  pairs = [(x0_pt, x1_pt)]
  while len(pairs) < 4:
    xa = rng.randrange(1, P - 1)
    xb = (s - xa) % P
    if xa == xb:
      continue
    pa = lift_x(xa)
    pb = lift_x(xb) if pa is not None else None
    if pa is None or pb is None:
      continue
    if any(xa == q[0] or xb == q[0] for pr in pairs for q in pr):
      continue
    pairs.append((pa, pb))
  return s, [p for pr in pairs for p in pr]


def _toom6_leaf_bases():
  """Exact disjoint < 2^64 B base addresses for all 66 rescaled Toom-6 sub-tables (j in {2,6,1,3,5,7})."""
  order = (2, 6, 1, 3, 5, 7)
  signed_map = {2: False, 6: False, 1: True, 3: True, 5: True, 7: True}
  cur = 0x6000_0000_0000_0000
  leaf_base0 = {}
  leaf_sub_bases = {}
  for j in order:
    subs = []
    s_d5 = signed_map[j]
    for cs in ledger.TOOM6_PTS:
      lo = hi = 0
      for i, c in enumerate(cs):
        if i == 5 and s_d5:
          a, b = -(1 << ledger.TOOM6_BS[5]), (1 << ledger.TOOM6_BS[5]) - 1
        else:
          a, b = 0, (1 << ledger.TOOM6_BS[i]) - 1
        lo += c * (a if c > 0 else b)
        hi += c * (b if c > 0 else a)
      base_zero = (cur - lo * 64) & M64
      subs.append((base_zero, lo, hi))
      cur += (hi - lo + 1) * 64
    leaf_base0[j] = subs[0][0]
    leaf_sub_bases[j] = subs
  assert cur < 0xE130_0000_0000_0000, f"Toom-6 overflowed into REQ_BUF: {hex(cur)}"
  return leaf_base0, leaf_sub_bases


def select_octad_symmetry(x_pts, lam_p):
  """Deterministic W3-1 startup symmetry: non-degenerate pairing, swap(0,1) for c1_off <= (P-1)/2,
    sig_q for d01_sq_eff <= (P-1)/2, and swap(2,3)+uc3_sub for minimal uc3 magnitude <= (P-1)/2."""
  pairs = [(x_pts[2 * m], x_pts[2 * m + 1]) for m in range(4)]
  cp = [(lam_p * p0[0] * p1[0]) % P for p0, p1 in pairs]
  # Pick a non-degenerate partition (c_a + c_b != c_c + c_d): guaranteed for 4 distinct c_m.
  for pa, pb, pc, pd in ((0, 1, 2, 3), (0, 2, 1, 3), (0, 3, 1, 2)):
    if (cp[pa] + cp[pb] - cp[pc] - cp[pd]) % P != 0:
      order = [pa, pb, pc, pd]
      break
  else:
    raise ValueError('degenerate octad pair products')
  inv2 = (P + 1) // 2
  half = (P - 1) // 2
  m01 = ((cp[order[0]] + cp[order[1]]) * inv2) % P
  c1_off = to_mont((cp[order[1]] - m01) % P)
  if c1_off > half:
    order[0], order[1] = order[1], order[0]
    c1_off = to_mont((cp[order[1]] - m01) % P)
  d01 = ((cp[order[0]] - cp[order[1]]) * inv2) % P
  d01_sq_m = to_mont((d01 * d01) % P)
  sig_q = 1 if d01_sq_m <= half else -1
  c2_off = to_mont((cp[order[2]] - m01) % P)
  c3_off = to_mont((cp[order[3]] - m01) % P)
  mu2 = c2_off if c2_off <= half else P - c2_off
  mu3 = c3_off if c3_off <= half else P - c3_off
  if mu2 < mu3:
    order[2], order[3] = order[3], order[2]
    c3_off = c2_off
  uc3_sub = c3_off > half
  new_x = [pt for idx in order for pt in pairs[idx]]
  return new_x, sig_q, uc3_sub


def _fill_octad_tables_toom6(mem: a64_sim.FlatMemory, x_pts, y_pts, s, m_hash, a_hash, lam_p, sig_q, s_qr, meta_base, uc3_sub=False):
  """Populate exact sparse rows for U, L01, L23, c1_0(+Q23), c1_4(+Ip1), c2_0(+Ip3), c2_4, and 66 rescaled Toom-6 tables."""
  meta = meta_base + 256
  xs = [pt[0] for pt in x_pts]
  ys = [pt[1] for pt in x_pts]
  c_p = [((lam_p * xs[2 * m] * xs[2 * m + 1]) % P) for m in range(4)]
  inv2 = pow(2, -1, P)
  m01 = ((c_p[0] + c_p[1]) * inv2) % P
  d01 = ((c_p[0] - c_p[1]) * inv2) % P
  m23 = ((c_p[2] + c_p[3]) * inv2) % P
  d23 = ((c_p[2] - c_p[3]) * inv2) % P
  delta = (m23 - m01) % P
  d01_sq = (d01 * d01) % P
  q23_coeff = (sig_q * 2 * delta) % P
  q23_const = (sig_q * (delta * delta + d01 * d01 - d23 * d23)) % P
  r_half_inv = pow(1 << 128, -1, P)
  k0 = (sig_q * lam_p * r_half_inv * s_qr[0] * (xs[0] - xs[1])) % P
  k2 = (sig_q * lam_p * r_half_inv * s_qr[4] * (xs[4] - xs[5])) % P
  alpha_j = (
    [(sig_q * k0 * pow((xs[0] - xs[1]) % P, -1, P)) % P] * 2
    + [(sig_q * k0 * pow((xs[2] - xs[3]) % P, -1, P)) % P] * 2
    + [(sig_q * k2 * pow((xs[4] - xs[5]) % P, -1, P)) % P] * 2
    + [(sig_q * k2 * pow((xs[6] - xs[7]) % P, -1, P)) % P] * 2
  )
  st_u256(mem, meta - 128, to_mont((c_p[1] - m01) % P))
  c3_off_m = to_mont((c_p[3] - m01) % P)
  c3_store = ((P - c3_off_m) % P) if uc3_sub else c3_off_m
  st_u256(mem, meta - 96, c3_store)
  for c in range(8):
    st_u256(mem, meta + 64 * c, (c * EPS) % P)
  meta_bwd = meta + 512
  for c_a in range(5):
    for c_b in range(5):
      st_u256(mem, meta_bwd + 64 * (c_a + 8 * c_b), (c_a * EPS) % P)
      st_u256(mem, meta_bwd + 64 * (c_a + 8 * c_b) + 32, (c_b * EPS) % P)
  st_u256(mem, meta_bwd + 64 * 5, (5 * EPS) % P)
  st_u256(mem, meta_bwd + 64 * 5 + 32, 0)
  st_u256(mem, meta + 32, to_mont(d01_sq))
  st_u256(mem, meta + 96, (to_mont(d01_sq) - EPS) % P)
  st_u256(mem, meta + 2944, to_mont(k0))
  st_u256(mem, meta + 2976, to_mont(k2))

  u_bases = [0x0000_0000_0000_0000, 0x0400_0000_0000_0000, 0x0600_0000_0000_0000, 0x0800_0000_0000_0000, 0x0A00_0000_0000_0000]
  L01_bases = [b | 0x1000_0000_0000_0000 for b in u_bases]
  L23_bases = [b | 0x2000_0000_0000_0000 for b in u_bases]
  c1_0_b = [0x3000_0000_0000_0000] + [0x4000_0000_0000_0000 + k * (1 << 57) for k in range(4)]
  c1_4_b = [0x3400_0000_0000_0000] + [0x4800_0000_0000_0000 + k * (1 << 57) for k in range(4)]
  c2_0_b = [0x3800_0000_0000_0000] + [0x5000_0000_0000_0000 + k * (1 << 57) for k in range(4)]
  c2_4_b = [0x3C00_0000_0000_0000] + [0x5800_0000_0000_0000 + k * (1 << 57) for k in range(4)]

  def st_ptrs(off, bs):
    for wi, b in enumerate(bs):
      mem.store64(meta_bwd + off + 8 * wi, (b | (((1 << 51) - 1) << 6)) if wi >= 4 else b)

  st_ptrs(2560, c1_0_b)
  st_ptrs(2624, c1_4_b)
  st_ptrs(2688, c2_0_b)
  st_ptrs(2752, c2_4_b)

  leaf_base0, leaf_sub_bases = _toom6_leaf_bases()
  mem.store64(meta_bwd + 2816, leaf_base0[3])
  mem.store64(meta_bwd + 2832, leaf_base0[7])

  chain_after = {
    3: leaf_base0[2],
    2: leaf_base0[1],
    1: meta_bwd + 2560,
    7: leaf_base0[6],
    6: leaf_base0[5],
    5: meta_bwd + 2624,
  }

  w5_sh, w5_b = (0, 52, 103, 154, 205), (52, 51, 51, 51, 51)

  def w5a(bs, v, c=0):
    return [
      bs[i] + (((v >> w5_sh[i]) & ((1 << w5_b[i]) - 1)) << 6) if i < 4
      else (bs[5] if c and len(bs) == 6 else bs[4]) + (((~(v >> w5_sh[i])) & ((1 << 51) - 1)) << 6)
      for i in range(5)
    ]

  def wl(v):
    vm = to_mont(v)
    return [vm, vm + P] if vm + P < R256 else [vm]

  p_inv_neg = (-pow(P, -1, R256)) % R256
  beta_j = [(alpha_j[j] * pow(lam_p, -1, P)) % P for j in range(8)]
  c1_k = [((m_hash * (3 * xs[j] * xs[j] - 3) * pow(beta_j[j], -1, P) * INV_R) % P) for j in range(8)]
  c1_c = [((m_hash * xs[j] + a_hash) % P) for j in range(8)]
  u_q_coeff = [((m_hash * ys[j] * pow((beta_j[j] * R_MOD) % P, -2, P)) % P) for j in range(8)]
  t_q_coeff = [((m_hash * 2 * ys[j] * ys[j] * pow((beta_j[j] * R_MOD) % P, -2, P)) % P) for j in range(8)]
  cb_m0 = (m_hash * ys[0] * pow((beta_j[0] * beta_j[0]) % P, -1, P) * INV_R) % P
  cb_m4 = (m_hash * ys[4] * pow((beta_j[4] * beta_j[4]) % P, -1, P) * INV_R) % P
  assert cb_m0 == 1 and cb_m4 == 1
  cb_t = [((m_hash * 2 * ys[j] * ys[j] * pow((beta_j[j] * beta_j[j]) % P, -1, P) * INV_R) % P) for j in range(8)]

  L_a = [pow((xs[2 * m] - xs[2 * m + 1]) % P, -1, P) for m in range(4)]
  L_c = [to_mont((-xs[2 * m + 1] * L_a[m]) % P) for m in range(4)]
  u_coeff, u_const = (-lam_p * s) % P, to_mont(m01)
  w_q, v_l = toom6_weights()
  c1_map = {0: (c1_0_b, meta_bwd + 2688), 4: (c1_4_b, meta_bwd + 2752)}
  c2_map = {0: c2_0_b, 4: c2_4_b}

  for y_pt in y_pts:
    t = y_pt[0]
    tm = to_mont(t)
    for wi, addr in enumerate(w5a(u_bases, tm)):
      bits = (tm >> w5_sh[wi]) & ((1 << w5_b[wi]) - 1)
      st_u256(mem, addr, ((bits << w5_sh[wi]) * u_coeff + (u_const if wi == 0 else 0)) % P)
      if wi == 0:
        st_u256(mem, addr + 32, to_mont((c_p[1] - m01) % P))
      elif wi == 4:
        st_u256(mem, addr + 32, c3_store)
      else:
        st_u256(mem, addr + 32, 0)
    for bs, m0 in ((L01_bases, 0), (L23_bases, 2)):
      for wi, addr in enumerate(w5a(bs, tm)):
        bits = (tm >> w5_sh[wi]) & ((1 << w5_b[wi]) - 1)
        st_u256(mem, addr, ((bits << w5_sh[wi]) * L_a[m0] + (L_c[m0] if wi == 0 else 0)) % P)
        st_u256(mem, addr + 32, ((bits << w5_sh[wi]) * L_a[m0 + 1] + (L_c[m0 + 1] if wi == 0 else 0)) % P)

    u_p = (lam_p * (t * t - s * t)) % P
    v01 = (u_p + m01) % P
    for vl in wl(v01):
      for wi, addr in enumerate(w5a(c1_0_b, vl)):
        bits = (vl >> w5_sh[wi]) & ((1 << w5_b[wi]) - 1)
        st_u256(mem, addr + 32, ((bits << w5_sh[wi]) * q23_coeff + (to_mont(q23_const) if wi == 0 else 0)) % P)

    q01 = (sig_q * (v01 * v01 - d01_sq)) % P
    q23 = (sig_q * (u_p + c_p[2]) * (u_p + c_p[3])) % P
    for bs, off_b, val, kc in (
      (c1_4_b, 32, (k0 * pow(q01, -1, P)) % P, (c_p[0] - c_p[1]) % P),
      (c2_0_b, 0, (k2 * pow(q23, -1, P)) % P, (c_p[2] - c_p[3]) % P),
    ):
      for vl in wl(val):
        for wi, addr in enumerate(w5a(bs, vl)):
          bits = (vl >> w5_sh[wi]) & ((1 << w5_b[wi]) - 1)
          st_u256(mem, addr + off_b, ((bits << w5_sh[wi]) * kc) % P)

    for j in (0, 4):
      zj = (beta_j[j] * pow((t - xs[j]) % P, -1, P)) % P
      c1_bs, c2_ptr_addr = c1_map[j]
      c2_bs = c2_map[j]
      for zl in wl(zj):
        for wi, addr in enumerate(w5a(c1_bs, zl)):
          bits = (zl >> w5_sh[wi]) & ((1 << w5_b[wi]) - 1)
          i0 = (frac256(c1_c[j]) + (5 << 64)) & (R256 - 1) if wi == 0 else 0
          f = (i0 + bits * frac256(((1 << w5_sh[wi]) * c1_k[j]) % P)) & (R256 - 1)
          for k in range(3):
            mem.store64(addr + 8 * k, (f >> (64 * (k + 1))) & M64)
          if wi == 0:
            mem.store64(addr + 24, c2_ptr_addr)
        prod = zl * zl
        red = (prod + ((prod * p_inv_neg) % R256) * P) >> 256
        if red >= R256:
          red -= P
        for wi, addr in enumerate(w5a(c2_bs, red)):
          bits = (red >> w5_sh[wi]) & ((1 << w5_b[wi]) - 1)
          f = (bits * frac256(((1 << w5_sh[wi]) * cb_t[j]) % P)) & (R256 - 1)
          for k in range(3):
            mem.store64(addr + 32 + 8 * k, (f >> (64 * (k + 1))) & M64)

    ip_m = [
      (r_half_inv * s_qr[0] * (xs[0] - xs[1]) * pow(((t - xs[0]) * (t - xs[1])) % P, -1, P)) % P,
      (r_half_inv * s_qr[0] * (xs[0] - xs[1]) * pow(((t - xs[2]) * (t - xs[3])) % P, -1, P)) % P,
      (r_half_inv * s_qr[4] * (xs[4] - xs[5]) * pow(((t - xs[4]) * (t - xs[5])) % P, -1, P)) % P,
      (r_half_inv * s_qr[4] * (xs[4] - xs[5]) * pow(((t - xs[6]) * (t - xs[7])) % P, -1, P)) % P,
    ]
    for j in (1, 2, 3, 5, 6, 7):
      m = j // 2
      z_even_mod = (beta_j[2 * m] * pow((t - xs[2 * m]) % P, -1, P)) % P
      if j % 2 == 0:
        cands = wl(z_even_mod)
      else:
        cands = []
        for ze in wl(z_even_mod):
          for ip_l in wl(ip_m[m]):
            cands.append(ze - ip_l)
      subs = leaf_sub_bases[j]
      for z_val in cands:
        ds = _split_rescaled_toom6(z_val)
        for k, cs in enumerate(ledger.TOOM6_PTS):
          e = sum(cs[i] * ds[i] for i in range(6))
          base_k, lo_k, hi_k = subs[k]
          assert lo_k <= e <= hi_k, f"Toom-6 index out of range j={j} k={k}: {e} not in [{lo_k},{hi_k}]"
          addr = (base_k + ((e & M64) << 6)) & M64
          u_row = (u_q_coeff[j] * w_q[k] * (e * e)) % P
          t_mod = (t_q_coeff[j] * w_q[k] * (e * e) + c1_k[j] * v_l[k] * e + (c1_c[j] if k == 0 else 0)) % P
          t320 = ((t_mod << 320) // P) if k == 0 else frac320_round(t_mod)
          st_u256(mem, addr, u_row)
          mem.store64(addr + 32, (t320 >> 128) & M64)
          mem.store64(addr + 40, (t320 >> 192) & M64)
          mem.store64(addr + 48, (t320 >> 256) & M64)
          nxt_b = subs[k + 1][0] if k < 10 else chain_after[j]
          mem.store64(addr + 56, nxt_b)
  return u_bases


def verify_bwd_live_taps(
  bfxil_cap,
  tp448_cap,
  y_pts,
  x_pts,
  m_hash: int,
  a_hash: int,
  w2_const: int,
  w3_u0: int,
  min_e,
  max_e,
  t6_pcs_hi_gt0,
  trial: int,
) -> int:
  """Verify unshifted live (L0,L1,L2) before bfxil and live (k*f448+TP_448) registers."""
  assert len(bfxil_cap) == 16 * len(y_pts), (
    f"bfxil tap count {len(bfxil_cap)} != {16 * len(y_pts)}"
  )
  assert len(tp448_cap) == 8 * len(y_pts), (
    f"tp448 tap count {len(tp448_cap)} != {8 * len(y_pts)}"
  )
  # 1. Exact bit-for-bit check of every carried k*f448 + TP_448 block output (x8, x9, x10).
  #    V12-2: all 9 TP_448 add insns use adds/adcs/adc (capturing 3 L0->L1 and 3 L1->L2 carries);
  #    V10-1a (Toom-6): umulh-init + lo(k*f0..2); V10-1b (QR-fold): exact b.cc MontSqr => k==0.
  for pc, u, got, f, k, is_t6 in tp448_cap:
    if not is_t6:
      assert k == 0, f"QR-fold leaf must have k==0, got {k} at pc={pc}"
    e8 = (((u[0] * f[3]) >> 64) + ((k * f[0]) & M64) + ((u[0] * f[4]) & M64)) & M64
    e9 = (((u[0] * f[4]) >> 64) + ((k * f[1]) & M64) + ((u[0] * f[5]) & M64)) & M64
    e10 = (((u[0] * f[5]) >> 64) + ((k * f[2]) & M64) + ((u[0] * f[6]) & M64)) & M64
    for i in range(1, 4):
      s8 = ((e8 + ((u[i] * f[4 - i]) & M64)) & M64) + ((u[i] * f[3 - i]) >> 64)
      e8, c1 = s8 & M64, s8 >> 64
      s9 = ((e9 + ((u[i] * f[5 - i]) & M64)) & M64) + ((u[i] * f[4 - i]) >> 64) + c1
      e9, c2 = s9 & M64, s9 >> 64
      s10 = ((e10 + ((u[i] * f[6 - i]) & M64)) & M64) + ((u[i] * f[5 - i]) >> 64) + c2
      e10 = s10 & M64
    assert got == (e8, e9, e10), (
      f"TP448/kf448 mismatch at pc={pc} is_t6={is_t6} k={k}: "
      f"got={tuple(hex(x) for x in got)} exp={tuple(hex(x) for x in (e8, e9, e10))}"
    )
    if is_t6 and k > 0:
      t6_pcs_hi_gt0.add(pc)

  # 2. Exact sign-aware unshifted carried Lemma 1 check on all 16*n_ys live (L0, L1, L2) tuples.
  def _s64(v: int) -> int:
    v &= M64
    return v - (1 << 64) if v >= (1 << 63) else v

  verified = 0
  for yi, yp in enumerate(y_pts):
    exp_w3 = (w3_u0 + (yi << 4)) & M64
    for ji, xp in enumerate(x_pts):
      lim12 = 5 if ji in (0, 4) else 15
      for q in (ec_add(xp, yp), ec_add(xp, ec_neg(yp))):
        T192 = frac256((m_hash * q[0] + a_hash) % P) >> 64
        T0, T1, T2 = T192 & M64, (T192 >> 64) & M64, (T192 >> 128) & M64
        matched = False
        for L0, L1, L2, w2, w3, sgn in bfxil_cap:
          if w2 != w2_const or w3 != exp_w3:
            continue
          e0, e1, e2 = _s64(L0 - T0), _s64(L1 - T1), _s64(L2 - T2)
          if (
            (-14 <= e0 <= 15 and -1 <= e1 <= lim12 and -1 <= e2 <= lim12)
            if sgn == 1
            else (-15 <= e0 <= 14 and -lim12 <= e1 <= 1 and -lim12 <= e2 <= 1)
          ):
            for idx, ev in enumerate((e0, e1, e2)):
              min_e[idx] = min(min_e[idx], ev)
              max_e[idx] = max(max_e[idx], ev)
            matched = True
            break
        assert matched, f"Missing unshifted octad leaf trial={trial}, yi={yi}, ji={ji}"
        verified += 1
  return verified


def verify_m86_m25_live_corners(sim: a64_sim.AArch64Sim, run_fn) -> None:
  """Spell-02 live AArch64Sim boundary check for montmul_86_c3 and montred_24_v3:
    (1) Exact ov_c2=ov_f1=ov_c4=ov_c6=ov_fin=0 for all a < 2^256 - 2^193, b < 2^256 (and ov_c4=1 sharp at a=2^256-1);
    (2) Exact V2_hi >= V1_hi iff m3 >= 1 (and < for m3 == 0 whenever non-degenerate);
    (3) Exact closed-form MontSqr count #{z < 2^m : (c*z^2 mod 2^m) < 2^k} == 2^k + 2^(m/2) for c === 1 (mod 8);
    (4) Live execution on assembled fwd_octad_pa_p256 at forced m3==1 (bit-exact) vs forced m3==0 (exact borrow locus)."""
  B = 1 << 64
  pinv_neg = (-pow(P, -1, R256)) % R256
  assert pinv_neg % 8 == 1
  # 1. Exact algebraic intermediate overflow bounds (all < B^k for a <= 2^256-2^193-1, b <= 2^256-1):
  a_hi = R256 - (1 << 193) - 1
  b_hi = R256 - 1
  assert a_hi * (B**2 - 1) < B**6
  assert a_hi * (B**3 - 1) + (B - 1) * (B**5 + B**4 + B**3 + (1 << 32) * B) < B**7
  assert a_hi * b_hi + (B - 1) * (B**6 + 2 * B**5 + 2 * B**4 + 2 * B**3 + B**2 + (1 << 32) * B) < B**8
  z_hi = R256 - (1 << 192) - 1
  assert z_hi * z_hi + (B - 1) * (B**6 + 2 * B**5 + 2 * B**4 + 2 * B**3 + B**2 + (1 << 32) * B) < B**8
  # 2. Exact V2_hi vs V1_hi boundary for m3 in {0, 1, ...}:
  for m3_v in (0, 1, 2, (1 << 32) - 1, 1 << 32, M64):
    for m2h in (0, (1 << 32) - 1):
      for x17_v in (0, M64):
        for x16_v in (0, M64):
          for be_v in (0, 1):
            x30_v = ((m3_v << 32) | m2h) & M64
            x29_v = m3_v >> 32
            v2_h = (m3_v << 192) + (m3_v << 128) + (x29_v << 64) + x30_v
            v1_h = (x29_v << 192) + (x30_v << 128) + (x17_v << 64) + x16_v + be_v
            assert (v2_h >= v1_h) if m3_v >= 1 else (v2_h < v1_h or not (m2h or x17_v or x16_v or be_v))
  # 3. Exact MontSqr m3==0 closed-form equality 2^k + 2^(m/2) for c === 1 (mod 8):
  for m_b, k_b in ((10, 6), (12, 8), (14, 10)):
    mb_M, kb_K = 1 << m_b, 1 << k_b
    for c_1 in (1, 9, 17):
      assert sum(1 for z_t in range(mb_M) if ((z_t * z_t * c_1) & (mb_M - 1)) < kb_K) == kb_K + (1 << (m_b // 2))
  # 4. Live assembled fwd_octad_{pa,ps,na,ns}_p256 execution across ALL 6 unroll slots (i0..i5):
  #    - Carry-saturating A_carry triggers 13/14 carry/borrow bits in montred_24_v3 (incl. c_in==1 on adcs x6,x6,x0)
  #      in EVERY unroll slot i0..i5 of ALL 4 forward kernels, plus live montmul_86_c3 chains at extremal a=P-2;
  #    - Forced m3==1 (bit-exact) vs forced m3==0 (exact +EPS mod P single-borrow locus) in BOTH slot 0 (n=6) and slot 5 (n=1).
  m = a64_sim.FlatMemory()
  YP, META, PBUF, PAPB = 0x10000, 0x20100, 0x30000, 0x34000
  U_B = [0x40000 + 0x1000 * i for i in range(5)]
  c1_e = [0x3000_0000_0000_0000] + [0x4000_0000_0000_0000 + k * (1 << 57) for k in range(4)]
  w5_sh, w5_b = (0, 52, 103, 154, 205), (52, 51, 51, 51, 51)
  for k_slot in range(6):
    for wi, ua in enumerate(U_B):
      m.store64(YP + 192 * k_slot + 64 + 8 * wi, ua)
    for off in (56, 104, 112, 120):
      m.store64(YP + 192 * k_slot + off, 0)
  for c in range(8):
    st_u256(m, META + 64 * c, (c * EPS) % P)
  for wi, b in enumerate(c1_e):
    m.store64(META + 3072 + 8 * wi, (b | (((1 << 51) - 1) << 6)) if wi == 4 else b)
  A_carry = 0xCA1BB69AA601E5CF9884FA7C5AABA80535484D4C6AA0B7AA7ADC11501236771E
  m_v01 = (A_carry * A_carry * pinv_neg) % R256
  assert (m_v01 >> 192) >= 1 and (((A_carry * A_carry) & M64) << 32) + (((A_carry * A_carry) >> 64) & M64) >= (1 << 64)
  st_u256(m, U_B[0], A_carry)
  for wi in range(1, 5):
    st_u256(m, U_B[wi], 0)
  st_u256(m, U_B[0] + 32, 0)
  st_u256(m, U_B[4] + 32, 0)
  sr_v = (A_carry * A_carry + m_v01 * P) >> 256
  q01_raw = (sr_v & (R256 - 1)) if sr_v < R256 else ((sr_v & (R256 - 1)) + EPS) % P
  for wi in range(5):
    idx_w = (A_carry >> w5_sh[wi]) & ((1 << w5_b[wi]) - 1)
    row_a = c1_e[wi] + ((idx_w if wi < 4 else ((~idx_w) & ((1 << 51) - 1))) << 6)
    st_u256(m, row_a + 32, 0)
  q01_target = P - 2
  inv_q_pinv = pow((q01_target * pinv_neg) % R256, -1, R256)
  b_m3_1 = ((((1 << 192) | (1 << 160) | 7) * inv_q_pinv) % R256)
  b_m3_0 = (((1 << 160) | 7) * inv_q_pinv) % R256
  assert ((q01_target * b_m3_1 * pinv_neg) % R256) >> 192 == 1
  assert ((q01_target * b_m3_0 * pinv_neg) % R256) >> 192 == 0
  # All 4 forward kernels x all 6 unroll slots (n=6 -> i0..i5):
  for fn_f, sgn_f in (
    ("fwd_octad_pa_p256", 1), ("fwd_octad_ps_p256", 1),
    ("fwd_octad_na_p256", -1), ("fwd_octad_ns_p256", -1),
  ):
    d01_c = (q01_raw - q01_target) % P if sgn_f == 1 else (q01_raw + q01_target) % P
    st_u256(m, META + 32, d01_c)
    st_u256(m, META + 96, (d01_c - EPS) % P)
    st_u256(m, PAPB, b_m3_1); st_u256(m, PAPB + 32, b_m3_1)
    run_fn(sim, m, fn_f, YP, META, PBUF, PAPB, 6)
    exp_p = b_m3_1 % P
    for k_slot in range(6):
      assert ld_u256(m, PBUF + 192 * k_slot + 32) % P == q01_target, f"{fn_f} slot {k_slot} q01"
      assert ld_u256(m, PBUF + 192 * k_slot + 96) % P == q01_target, f"{fn_f} slot {k_slot} q23"
      exp_p = mont_mul(exp_p, q01_target)
    assert ld_u256(m, PAPB) % P == exp_p and ld_u256(m, PAPB + 32) % P == exp_p
  # Forced m3 == 1 (exact) vs forced m3 == 0 (exact +EPS mod P shift) in slot 5 (n=1) AND slot 0 (n=6):
  d01_pa = (q01_raw - q01_target) % P
  st_u256(m, META + 32, d01_pa); st_u256(m, META + 96, (d01_pa - EPS) % P)
  st_u256(m, PAPB, b_m3_1); st_u256(m, PAPB + 32, b_m3_1)
  run_fn(sim, m, "fwd_octad_pa_p256", YP, META, PBUF, PAPB, 1)
  assert ld_u256(m, PAPB) % P == mont_mul(q01_target, b_m3_1)
  assert ld_u256(m, PAPB + 32) % P == mont_mul(q01_target, b_m3_1)
  st_u256(m, PAPB, b_m3_0); st_u256(m, PAPB + 32, b_m3_1)
  run_fn(sim, m, "fwd_octad_pa_p256", YP, META, PBUF, PAPB, 1)
  got_m3_0 = ld_u256(m, PAPB) % P
  exp_m3_0 = mont_mul(q01_target, b_m3_0)
  assert got_m3_0 != exp_m3_0 and (got_m3_0 - exp_m3_0) % P == EPS % P
  assert ld_u256(m, PAPB + 32) % P == mont_mul(q01_target, b_m3_1)
  # Slot 0 (n=6): P_a after slot 0 is saved in PBUF[1*192 + 0..31] (= P_a after iter 0)!
  st_u256(m, PAPB, b_m3_0); st_u256(m, PAPB + 32, b_m3_1)
  run_fn(sim, m, "fwd_octad_pa_p256", YP, META, PBUF, PAPB, 6)
  got_s0_m3_0 = ld_u256(m, PBUF + 192) % P
  assert got_s0_m3_0 != exp_m3_0 and (got_s0_m3_0 - exp_m3_0) % P == EPS % P
  # 5. Live montred_24_v3 dropped-c55 corner check (slot 5, n=1):
  #    - z_c55 hits (x10==M64, c54==1, c55==1, m3>=1, cs_sub==1): shifts result by exact -2^192 mod P.
  #    - z_nox10 hits (x10==M64-1, c54==1, c55==0, m3>=1, cs_sub==1): bit-exact.
  st_u256(m, META + 32, 0); st_u256(m, META + 96, 0)
  st_u256(m, PAPB, b_m3_1); st_u256(m, PAPB + 32, b_m3_1)
  z_c55 = 0x14BC1FD53133FC271658CDA1495E60AF5724C60B3E51820BB
  z_nox10 = 0x165742A5D386992FC11E20B8F6B0D549BDE06CEB42C0146B5
  assert z_c55 < P and ((z_c55 * z_c55 * pinv_neg) % R256) >> 192 >= 1
  assert z_nox10 < P and ((z_nox10 * z_nox10 * pinv_neg) % R256) >> 192 >= 1
  st_u256(m, U_B[0], z_c55)
  run_fn(sim, m, "fwd_octad_pa_p256", YP, META, PBUF, PAPB, 1)
  got_c55 = ld_u256(m, PBUF + 32) % P
  exp_c55 = mont_mul(z_c55, z_c55)
  assert got_c55 != exp_c55 and (exp_c55 - got_c55) % P == (1 << 192) % P
  st_u256(m, U_B[0], z_nox10)
  run_fn(sim, m, "fwd_octad_pa_p256", YP, META, PBUF, PAPB, 1)
  got_nox10 = ld_u256(m, PBUF + 32) % P
  assert got_nox10 == mont_mul(z_nox10, z_nox10)
  # Restore A_carry / state not used after return.
  st_u256(m, U_B[0], A_carry)
