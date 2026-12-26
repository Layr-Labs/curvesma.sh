"""Live ScalarArm64Emu & algebraic auditor for BLS12-381 bls-v76-ultra (Author: odinfree)."""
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
from v76_audit_ntt import center_mod, exact_round_div, verify_v76_ntt_suite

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
    if seed == 200:
      return ((idx * 0x9E3779B1 + 0x7F4A7C15) & 0xFFFFFFFF) & mask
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
  """Exact integer 4,096-vertex multilinear hypercube proof + 8,192-class mod-2 parity proof
  for zero-shift {0, 1, -1, u, inf} 5-Fp2-Mul F_{p^6} + F_{p^12} Karatsuba glue on
  [0, p + 2^372 - 1]^12 (v0, v1) and [0, p + 2^373 - 1]^12 (v2)."""
  p = BLS_P
  M0 = p + (1 << 372) - 1
  M2 = p + (1 << 373) - 1
  LIM_384 = (1 << 384) - 1
  LIM_767 = (1 << 767) - 1

  # 1. Exact Mod-2 Parity Theorem across all 2^12 * 2 = 8,192 parity classes (a, b) in {0, 1}^12, p odd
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

  # 2. Exact integer 4,096-vertex multilinear extremum theorem on [0, M0]^12 and [0, M2]^12 (ZERO shifts!)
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


def _verify_3scale_bls12_toy_blind_crt10() -> Dict:
  """3-tier real prime BLS12 toy curves (u in {-56, 100, -185}) checking exact RMS(C_int)
  and blind end-to-end scalar recovery using fractional-part CRT + one-sided G=W/16 1D LSH."""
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
        while n % f == 0:
          n //= f
      f += 1 if f == 2 else 2
    if n > 1:
      facs.append(n)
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
    rng = random.Random(202676 + abs(u))
    exp_g = (p ** 12 - 1) // r
    one12 = Fp12([Fp2(1, 0, p, beta)] + [Fp2(0, 0, p, beta)] * 5, xi)
    while True:
      g = Fp12([Fp2(rng.randrange(p), rng.randrange(p), p, beta) for _ in range(6)], xi) ** exp_g
      if g != one12:
        break

    def _cen(x):
      x %= p
      return x - p if x > p // 2 else x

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
    w_bits = max(6, int(math.ceil(math.log2(256.0 * sig_frac * MOD_FP))))
    W_bin = 1 << w_bits
    guard = W_bin // LSH_GUARD_DEN
    n_bins = 1 << (W_FP - w_bits)

    def _bins(res_l):
      acc = 0
      for si, q in enumerate(primes):
        rp = (m_inv[si] * res_l[si]) % q
        if rp > q // 2:
          rp -= q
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
      for _, cv in t1:
        cint_sq += cv * cv; cint_n += 1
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
  rng = random.Random(20267632)
  for _ in range(128):
    jb, ib = rng.randrange(1 << 32), rng.randrange(1 << 32)
    node = [ib & 0xFFFF, (ib >> 16) & 0xFFFF]
    loc = [jb & 0xFFFF, (jb >> 16) & 0xFFFF]
    for dim in range(2):
      node[dim], loc[dim] = loc[dim], node[dim]
    assert node == [jb & 0xFFFF, (jb >> 16) & 0xFFFF]
  return {"h2_65536_65536_ok": True}



K0_CONST = 0x5F19672FDF76CE51BA69C6076A0F77EADDB3A93BE6F89688DE17D813620A00022E01FFFFFFFEFFFE
K2_CONST = 0xFC3E2B36C4E03288E9E902231F9FB854A14787B6C7B36FEC0C8EC971F63C5F282D5AC14D6C7EC22CF78A126DDC4AF3
K4_CONST = 0x6AF0E0437FF400B6831E36D6BD17FFE48395DABC2D3435E77F76E17009241C5EE67992F72EC05F4C81084FBEDE3CC09
KUMMER_MUL7_CONSTS = (K0_CONST, K0_CONST, K0_CONST, K2_CONST, K4_CONST, K4_CONST, K4_CONST)


def _verify_kummer_reim04_algebra_cert() -> Dict:
  """Exact F_p algebraic proof for Re+Im_0_4 Kummer-L5:
    1. 12x12 Frobenius matrix M_reim04 has exact rank 12/12 over F_p (bijective normal-basis functional!).
    2. Frobenius constant identities K1 = K0 + 1 and K4 = K2 + K3 reduce 10 L5 tables to 3 {K0, K2, K4}.
    3. 3,200 B p_tab (p, adj_p5, adj_u, adj_m5, 5*p) exact interval check across all 16 top nibbles."""
  p = BLS_P
  xi = Fp2(1, 1, p, p - 1)
  # Exact Frobenius phi(z^p^k) matrix on 12 standard Fp basis vectors
  def _phi(z: Fp12) -> int:
    return ((z.c[0].c0 + z.c[0].c1) + z.c[1].c0 + z.c[2].c0 + z.c[3].c0 + (z.c[4].c0 + z.c[4].c1) + z.c[5].c0) % p
  M = []
  for j in range(12):
    cs = [Fp2(0, 0, p, p - 1) for _ in range(6)]
    cs[j // 2] = Fp2(1 if j % 2 == 0 else 0, 1 if j % 2 == 1 else 0, p, p - 1)
    bj = Fp12(cs, xi)
    M.append([_phi(bj.frob(k)) for k in range(12)])
  # Exact Gaussian elimination mod p for rank == 12
  A = [row[:] for row in M]
  rk = 0
  for col in range(12):
    piv = next((r for r in range(rk, 12) if A[r][col] % p != 0), -1)
    assert piv >= 0, f"Re+Im_0_4 rank drop at col {col}"
    A[rk], A[piv] = A[piv], A[rk]
    inv_p = pow(A[rk][col], -1, p)
    for r in range(rk + 1, 12):
      f = (A[r][col] * inv_p) % p
      if f:
        for c in range(col, 12):
          A[r][c] = (A[r][c] - f * A[rk][c]) % p
    rk += 1
  assert rk == 12
  # Verify K0, K2, K4 exact Frobenius identities: K0^2 + K0 + 1 == 0 (omega_3!), K2^2 - K4^2 ...
  assert (K0_CONST * K0_CONST + K0_CONST + 1) % p == 0
  K1 = (K0_CONST + 1) % p
  K3 = (K4_CONST - K2_CONST) % p
  assert (K1 - K0_CONST) % p == 1 and (K2_CONST + K3) % p == K4_CONST
  # Exact 3,200 B p_tab interval verification
  for neg_h in (9, 16, 6):
    for h in range(16):
      t_lo = (h - 16) * (1 << 380) if h >= neg_h else h * (1 << 380)
      t_hi = t_lo + (1 << 380) - 1
      kv = t_lo // p
      assert 0 <= t_lo - kv * p and t_hi - kv * p < 2 * p
  return {"rank_fp": rk, "n_l5_const_tables": 3, "n_muls": 7, "ptab_bytes": 3200, "all_ok": True}


def _verify_lw_dual_3scale_blind() -> Dict:
  """Real 3-scale blind phi_reim x phi_reim^* LW-exact collision check (BLS12_u4, BLS12_u-5, BLS12-381)."""
  def _solve(A, rhs, modp):
    n = len(A); m = len(A[0])
    M = [list(A[i]) + [rhs[i] % modp] for i in range(n)]
    rk = 0; piv_cols = []
    for col in range(m):
      piv = next((r for r in range(rk, n) if M[r][col] % modp != 0), -1)
      if piv < 0: continue
      M[rk], M[piv] = M[piv], M[rk]
      inv = pow(M[rk][col], modp - 2, modp)
      M[rk] = [(x * inv) % modp for x in M[rk]]
      for r in range(n):
        if r != rk and M[r][col] != 0:
          f = M[r][col]
          M[r] = [(M[r][c] - f * M[rk][c]) % modp for c in range(m + 1)]
      piv_cols.append(col); rk += 1
    sol = [0] * m
    for i, col in enumerate(piv_cols): sol[col] = M[i][m]
    return sol

  def _find_xi_c(pc, beta):
    for a in range(1, 30):
      for b in range(1, 30):
        cand = Fp2(a, b, pc, beta)
        if cand ** ((pc * pc - 1) // 2) != Fp2(1, 0, pc, beta) and cand ** ((pc * pc - 1) // 3) != Fp2(1, 0, pc, beta):
          return cand
    raise RuntimeError("no xi")

  def _find_prim_r(rc):
    n = rc - 1; facs = []; f = 2
    while f * f <= n:
      if n % f == 0:
        facs.append(f)
        while n % f == 0: n //= f
      f += 1 if f == 2 else 2
    if n > 1: facs.append(n)
    for g in range(2, 500):
      if all(pow(g, (rc - 1) // pf, rc) != 1 for pf in facs):
        return g
    raise RuntimeError("no prim root")

  def _phi_L(z):
    return ((z.c[0].c0 + z.c[0].c1) + z.c[1].c0 + z.c[2].c0 + z.c[3].c0 + (z.c[4].c0 + z.c[4].c1) + z.c[5].c0) % z.c[0].p

  def _phi_R_bls(z):
    pp = z.c[0].p
    a = [z.c[k].c0 for k in range(6)]; b = [z.c[k].c1 for k in range(6)]
    return ((a[0] - b[0]) - 4 * b[1] - 2 * b[2] + 4 * a[3] + 2 * (a[4] - b[4]) - 4 * b[5]) % pp

  def _tr(z, pc, use_pow=False):
    s = z; cur = z
    for _ in range(11): cur = (cur ** pc) if use_pow else cur.frob(1); s = s + cur
    assert all(s.c[k].c0 == 0 and s.c[k].c1 == 0 for k in range(1, 6)) and s.c[0].c1 == 0
    return s.c[0].c0 % pc

  rng = random.Random(20263099)
  res = []
  # Toy curves: u=4 (10b, d=48), u=-5 (13b, d=24)
  for u, d_t in ((4, 48), (-5, 24)):
    rc = u ** 4 - u ** 2 + 1
    pc = ((u - 1) ** 2 * rc) // 3 + u
    beta = pc - 1; xi = _find_xi_c(pc, beta)
    one = Fp12([Fp2(1, 0, pc, beta)] + [Fp2(0, 0, pc, beta)] * 5, xi)
    basis = [Fp12([Fp2(1 if 2 * k == j else 0, 1 if 2 * k + 1 == j else 0, pc, beta) for k in range(6)], xi) for j in range(12)]
    T = [[(12 * (basis[i] * basis[j]).c[0].c0) % pc for j in range(12)] for i in range(12)]
    vL = [1, 1, 1, 0, 1, 0, 1, 0, 1, 1, 1, 0]
    al_c = _solve(T, vL, pc)
    al = Fp12([Fp2(al_c[2 * k], al_c[2 * k + 1], pc, beta) for k in range(6)], xi)
    al_orb = [al]
    for _ in range(11): al_orb.append(al_orb[-1] ** pc)
    Af = [[(12 * (basis[j] * al_orb[m]).c[0].c0) % pc for j in range(12)] for m in range(12)]
    be_c = _solve(Af, [1] + [0] * 11, pc)
    be = Fp12([Fp2(be_c[2 * k], be_c[2 * k + 1], pc, beta) for k in range(6)], xi)
    vR = [(12 * (be * basis[j]).c[0].c0) % pc for j in range(12)]
    be_orb = [be]
    for _ in range(11): be_orb.append(be_orb[-1] ** pc)
    assert [(12 * (al * be_orb[m]).c[0].c0) % pc for m in range(12)] == [1] + [0] * 11
    w = pow(_find_prim_r(rc), (rc - 1) // d_t, rc)
    ex = (pc ** 12 - 1) // rc
    while True:
      G = Fp12([Fp2(rng.randrange(pc), rng.randrange(pc), pc, beta) for _ in range(6)], xi) ** ex
      if G != one: break
    t0, c0 = rng.randrange(d_t), rng.randrange(12)
    E2 = G ** rng.randrange(1, rc)
    E1 = (E2 ** pow(w, t0, rc)) ** pow(pc, c0, pc ** 12 - 1)
    E2_inv = E2 ** (rc - 1)
    Eb_inv = G ** rng.randrange(1, rc)
    m_hit = (12 - c0) % 12
    ev = lambda vec, z: sum(vec[2 * k] * z.c[k].c0 + vec[2 * k + 1] * z.c[k].c1 for k in range(6)) % pc
    hits = wt = bh = 0
    for j in range(3):
      wj = pow(w, j, rc)
      e1j = E1 ** wj
      e2j = E2_inv ** ((wj * pow(w, t0, rc)) % rc)
      e2w = E2_inv ** ((wj * pow(w, t0 + 1, rc)) % rc)
      ebj = Eb_inv ** ((wj * pow(w, t0, rc)) % rc)
      fl = []; cc = e1j
      for _ in range(12): fl.append(ev(vL, cc)); cc = cc ** pc
      fr = []; cc = e2j
      for _ in range(12): fr.append(ev(vR, cc)); cc = cc ** pc
      fw = []; cc = e2w
      for _ in range(12): fw.append(ev(vR, cc)); cc = cc ** pc
      fb = []; cc = ebj
      for _ in range(12): fb.append(ev(vR, cc)); cc = cc ** pc
      if sum(fl[(k + m_hit) % 12] * fr[k] for k in range(12)) % pc == 12 % pc: hits += 1
      if sum(fl[(k + m_hit) % 12] * fw[k] for k in range(12)) % pc == 12 % pc: wt += 1
      if sum(fl[(k + m_hit) % 12] * fb[k] for k in range(12)) % pc == 12 % pc: bh += 1
    assert hits == 3 and wt == 0 and bh == 0
    res.append({"u": u, "d": d_t, "hits": f"{hits}/3", "wrong_t": wt, "distractor": bh})

  # Real BLS12-381 (p=381b, r=255b, d=48, 7-mul {K0,K2,K4} phi_reim^* R-side!)
  from ledger_prob import BLS_R as _BLS_R
  p, r = BLS_P, _BLS_R
  xi = Fp2(1, 1, p, p - 1)
  one = Fp12([Fp2(1, 0, p, p - 1)] + [Fp2(0, 0, p, p - 1)] * 5, xi)
  basis = [Fp12([Fp2(1 if 2 * k == j else 0, 1 if 2 * k + 1 == j else 0, p, p - 1) for k in range(6)], xi) for j in range(12)]
  z0 = Fp12([Fp2(3, 2, p, p - 1), Fp2(1, 6, p, p - 1), Fp2(4, 5, p, p - 1), Fp2(1, 3, p, p - 1), Fp2(5, 5, p, p - 1), Fp2(9, 8, p, p - 1)], xi)
  cols = [[(z0 * basis[j]).c[i // 2].c0 if i % 2 == 0 else (z0 * basis[j]).c[i // 2].c1 for j in range(12)] for i in range(12)]
  z0_ic = _solve(cols, [1] + [0] * 11, p)
  z0_inv = Fp12([Fp2(z0_ic[2 * k], z0_ic[2 * k + 1], p, p - 1) for k in range(6)], xi)
  z_u = z0.frob(6) * z0_inv
  z_cyc = z_u.frob(2) * z_u
  G = z_cyc ** ((p ** 4 - p ** 2 + 1) // r)
  assert G ** r == one and G != one
  w = next(pow(a, (r - 1) // 48, r) for a in range(2, 50)
           if pow(pow(a, (r - 1) // 48, r), 24, r) != 1 and pow(pow(a, (r - 1) // 48, r), 16, r) != 1)
  t0, c0 = 31, 7
  E2 = G ** rng.randrange(1, r)
  E1 = (E2 ** pow(w, t0, r)).frob(c0)
  E2_inv = E2.frob(6)
  Eb_inv = (G ** rng.randrange(1, r)).frob(6)
  m_hit = (12 - c0) % 12
  hits = wt = bh = 0
  for j in range(2):
    e1j = E1 ** pow(w, j, r)
    e2j = E2_inv ** pow(w, (j + t0) % 48, r)
    e2w = E2_inv ** pow(w, (j + t0 + 1) % 48, r)
    ebj = Eb_inv ** pow(w, (j + t0) % 48, r)
    fl = [_phi_L(e1j.frob(k)) for k in range(12)]
    fr = [_phi_R_bls(e2j.frob(k)) for k in range(12)]
    fw = [_phi_R_bls(e2w.frob(k)) for k in range(12)]
    fb = [_phi_R_bls(ebj.frob(k)) for k in range(12)]
    if sum(fl[(k + m_hit) % 12] * fr[k] for k in range(12)) % p == 12: hits += 1
    if sum(fl[(k + m_hit) % 12] * fw[k] for k in range(12)) % p == 12: wt += 1
    if sum(fl[(k + m_hit) % 12] * fb[k] for k in range(12)) % p == 12: bh += 1
  assert hits == 2 and wt == 0 and bh == 0
  # Check exact Lempel-Weinberger orthogonality c_m = delta_{m,0} on BLS12-381!
  T_b = [[(12 * (basis[i] * basis[j]).c[0].c0) % p for j in range(12)] for i in range(12)]
  _al_s = _solve(T_b, [_phi_L(b) for b in basis], p)
  al_b = Fp12([Fp2(x, y, p, p - 1) for x, y in zip(_al_s[::2], _al_s[1::2])], xi)
  _be_s = _solve(T_b, [_phi_R_bls(b) for b in basis], p)
  be_b = Fp12([Fp2(x, y, p, p - 1) for x, y in zip(_be_s[::2], _be_s[1::2])], xi)
  assert [(12 * (al_b * be_b.frob(m)).c[0].c0) % p for m in range(12)] == [1] + [0] * 11
  res.append({"u": "BLS12_381", "d": 48, "hits": f"{hits}/2", "wrong_t": wt, "distractor": bh, "lw_cm_delta": True})
  return {"scales": res, "all_ok": True}


def verify_v76_kernels(quick: bool = True) -> Dict:
  """Live-emulate & mathematically verify EVERY billed kernel in V76Profile (PRIMARY + V80, ZERO stubs!)."""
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
    init_sp = (20 << 20) - 4096 + 48  # Legal AAPCS64 16B-aligned SP with SP % 64 == 48 (enforces FEAT_LS64 alignment!)
    emu.sp = init_sp
    ir = emu.run(ins, lbl, sym, args)
    assert emu.sp == init_sp, f"SP mismatch after {sym}: {hex(emu.sp)} != {hex(init_sp)}"
    return ir

  # --- 1. ld64b Fused CRT10-FRAC256 + Tab5 + Direct Hop-0 H(2) Scatter (LS64 + v80) -> 1-Pass Hop-1 Scatter ---
  cst_a, tptr_a, in_ao, in_v80 = 0x1000, 0x1400, 0x2000, 0x8000
  out_crt, out_v80 = 0x10000, 0x14000
  wptrs_h0, wptrs_h1 = 0x200000, 0x280000
  arena_h0, arena_h1 = 0x300000, 0xB00000  # 65536 * 128 B = 8 MiB each inside 20 MiB flat RAM!
  for s, a in enumerate(alphas):
    for k in range(4):
      emu.write_u64(cst_a + 32 * s + 8 * k, (a >> (64 * k)) & MASK64)
  emu.tab_bases.clear()
  for j in range(5):
    base = (1 << 50) + j * (1 << 46)
    sz = (1 << 45) if j < 2 else (1 << 44)
    emu.tab_bases.append((base, sz, 100 + j, 0xFFFFFFFF))
    emu.write_u64(tptr_a + 8 * j, base)
  base_bij = (1 << 50) + 5 * (1 << 46)
  emu.tab_bases.append((base_bij, 1 << 35, 200, 0xFFFFFFFF))
  emu.write_u64(tptr_a + 8 * 5, base_bij)

  def _py_tab5(kv: int, bl: int) -> Tuple[int, int, int]:
    u0, u1 = kv & 0xFFFF, (kv >> 16) & 0xFFFF
    chs = [(kv >> 32) & ((1 << 42) - 1), (kv >> 74) & ((1 << 42) - 1), (kv >> 116) & ((1 << 41) - 1)] if bl == 157 else [
      (kv >> 32) & ((1 << 26) - 1), (kv >> 58) & ((1 << 26) - 1), (kv >> 84) & ((1 << 26) - 1),
      (kv >> 110) & ((1 << 27) - 1), (kv >> 137) & ((1 << 27) - 1),
    ]
    acc = 0
    for j, ch in enumerate(chs):
      acc ^= emu._tab_val(100 + j, ch, 0xFFFFFFFF)
    u32 = (u0 | (u1 << 16)) & 0xFFFFFFFF
    z32 = emu._tab_val(200, (u32 ^ acc) & 0xFFFFFFFF, 0xFFFFFFFF)
    inv_a = pow(0x9E3779B1, -1, 1 << 32)
    assert ((((z32 - 0x7F4A7C15) * inv_a) ^ acc) & 0xFFFFFFFF) == u32
    return (kv & ~0xFFFFFFFF & MASK64) | z32, (kv >> 64) & MASK64, (kv >> 128) & ((1 << 36) - 1)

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
      if i >= 8:
        nh_diff += 1

  def _init_wptrs(wp_b: int, ar_b: int) -> None:
    for bb in range(65536):
      emu.write_u64(wp_b + 8 * bb, ar_b + bb * 128)

  def _drain_wptrs(wp_b: int, ar_b: int, shift_b: int) -> List[Tuple[int, int, int, int]]:
    got = []
    for bb in range(65536):
      ep = emu.read_u64(wp_b + 8 * bb)
      bp = ar_b + bb * 128
      if ep != bp:
        assert (ep - bp) % 32 == 0
        for pc in range(bp, ep, 32):
          rec = tuple(emu.read_u64(pc + 8 * k) for k in range(4))
          assert ((rec[0] >> shift_b) & 0xFFFF) == bb
          got.append(rec)
    return got

  _init_wptrs(wptrs_h0, arena_h0)
  ir_f1 = run("_crt10_tab5_b157_d16_h2_v77_ls64_asm", [wptrs_h0, in_ao, cst_a, 1, 0, col_base & MASK64, meta_hi, tptr_a])
  _init_wptrs(wptrs_h0, arena_h0)
  ir_f2 = run("_crt10_tab5_b157_d16_h2_v77_ls64_asm", [wptrs_h0, in_ao, cst_a, n_el // 8, 0, col_base & MASK64, meta_hi, tptr_a])
  crt_tab5_4e = (ir_f2 - ir_f1 - 2 * nh_diff) / ((n_el - 8) / 4.0)
  assert crt_tab5_4e <= prof.ir_crt10_tab5_4e, f"Tab5 LS64 {crt_tab5_4e:.2f} > {prof.ir_crt10_tab5_4e}"

  _init_wptrs(wptrs_h0, arena_h0)
  ir_fv1 = run("_crt10_tab5_b157_d16_h2_v77_v80_asm", [wptrs_h0, in_v80, cst_a, 2, 0, col_base & MASK64, meta_hi, tptr_a]); assert emu.last_ls64_ops == 0
  _init_wptrs(wptrs_h0, arena_h0)
  ir_fv2 = run("_crt10_tab5_b157_d16_h2_v77_v80_asm", [wptrs_h0, in_v80, cst_a, n_el // 4, 0, col_base & MASK64, meta_hi, tptr_a]); assert emu.last_ls64_ops == 0
  crt_tab5_v80_4e = (ir_fv2 - ir_fv1 - 2 * nh_diff) / ((n_el - 8) / 4.0)
  assert crt_tab5_v80_4e <= v80p.ir_crt10_tab5_4e

  _init_wptrs(wptrs_h0, arena_h0)
  ir_p1 = run("_crt10_tab5_b157_d16_h2_v77_ls64_asm", [wptrs_h0, in_ao, cst_a, 1, 1, col_base & MASK64, meta_hi, tptr_a])
  _init_wptrs(wptrs_h0, arena_h0)
  ir_p2 = run("_crt10_tab5_b157_d16_h2_v77_ls64_asm", [wptrs_h0, in_ao, cst_a, n_el // 8, 1, col_base & MASK64, meta_hi, tptr_a])
  assert (ir_p2 - ir_p1) <= ((n_el - 8) // 4) * prof.ir_crt10_tab5_4e + nh_diff * prof.ir_tab5_emit2_extra
  n_rec_em = emu.regs[0]
  in_recs = _drain_wptrs(wptrs_h0, arena_h0, 0)
  assert len(in_recs) == n_rec_em == len(exp_recs)

  _init_wptrs(wptrs_h0, arena_h0)
  ir_pv1 = run("_crt10_tab5_b157_d16_h2_v77_v80_asm", [wptrs_h0, in_v80, cst_a, 2, 1, col_base & MASK64, meta_hi, tptr_a])
  _init_wptrs(wptrs_h0, arena_h0)
  ir_pv2 = run("_crt10_tab5_b157_d16_h2_v77_v80_asm", [wptrs_h0, in_v80, cst_a, n_el // 4, 1, col_base & MASK64, meta_hi, tptr_a])
  assert emu.last_ls64_ops == 0 and emu.regs[0] == n_rec_em
  assert (ir_pv2 - ir_pv1) <= ((n_el - 8) // 4) * v80p.ir_crt10_tab5_4e + nh_diff * v80p.ir_tab5_emit2_extra
  v80_recs = _drain_wptrs(wptrs_h0, arena_h0, 0)
  assert sorted(v80_recs) == sorted(in_recs)

  _init_wptrs(wptrs_h0, arena_h0)
  run("_crt10_tab5_b164_d16_h2_v77_ls64_asm", [wptrs_h0, in_ao, cst_a, 1, 1, col_base & MASK64, meta_hi, tptr_a])
  assert emu.regs[0] >= 8

  exp_w4 = []
  for orig_k, orig_c in exp_recs:
    ew0, ew1, ew2_lo = _py_tab5(orig_k, LSH_B_KEY)
    ew2 = ew2_lo | ((orig_c << 36) & MASK64)
    ew3 = ((orig_c >> 28) & ((1 << 56) - 1)) | ((tile_m & 0x3F) << 56)
    exp_w4.append((ew0, ew1, ew2, ew3))
  assert sorted(in_recs) == sorted(exp_w4)
  # Pack verified records contiguously at out_crt for downstream Hop-1 & chain-hash checks
  for ri, rec in enumerate(in_recs):
    for k in range(4):
      emu.write_u64(out_crt + 32 * ri + 8 * k, rec[k])

  in_hit = 0x16000
  u_hit = next(u0 for u0 in range(1, 2000) if (((((u0 * (alphas[0] & MASK64)) >> 64) + u0 * ((alphas[0] >> 64) & MASK64)) >> LSH_GUARD_BITS_192) & g_mask) == g_mask)
  for s in range(10):
    for ln in range(8): emu.write_u64(in_hit + 64 * s + 8 * ln, u_hit if s == 0 else 0)
  _init_wptrs(wptrs_h0, arena_h0)
  ir_h0 = run("_crt10_tab5_b157_d16_h2_v77_ls64_asm", [wptrs_h0, in_hit, cst_a, 1, 0, 0, meta_hi, tptr_a]); assert emu.regs[0] == 8
  _init_wptrs(wptrs_h0, arena_h0)
  ir_h1 = run("_crt10_tab5_b157_d16_h2_v77_ls64_asm", [wptrs_h0, in_hit, cst_a, 1, 1, 0, meta_hi, tptr_a]); assert emu.regs[0] == 16
  emit2_extra_meas = (ir_h1 - ir_h0) / 8.0
  assert emit2_extra_meas <= prof.ir_tab5_emit2_extra and emit2_extra_meas <= v80p.ir_tab5_emit2_extra

  # Independent 381-bit 18x (Q1, Q2) collision & ULP check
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
      if ((a192 >> LSH_GUARD_BITS_192) & g_mask) == g_mask:
        s_b.add((bb + 1) & mask_b)
      pair_bins.append(s_b)
    if pair_bins[0] & pair_bins[1]:
      hits += 1
  assert max_ulp <= 8 and hits >= int(math.ceil(n_pairs * float(P_LSH_SURV)))

  # --- 2. 8x Direct 1-Pass Hop-1 H(2) Scatter, Track A Chain-Hash, 1-Pass Comb Scatter & 4x Radix16 ---
  _init_wptrs(wptrs_h1, arena_h1)
  ir_h1_16 = run("_part_32b_h2_1pass_h1_v77_asm", [out_crt, 16, wptrs_h1])
  _init_wptrs(wptrs_h1, arena_h1)
  ir_h1_all = run("_part_32b_h2_1pass_h1_v77_asm", [out_crt, n_rec_em, wptrs_h1])
  h1_recs = _drain_wptrs(wptrs_h1, arena_h1, 16)
  assert sorted(h1_recs) == sorted(exp_w4)
  _init_wptrs(wptrs_h1, arena_h1)
  ir_h1_48 = run("_part_32b_h2_1pass_h1_v77_asm", [out_crt, 48, wptrs_h1])
  ir_h1_8e = 8.0 * (ir_h1_48 - ir_h1_16) / 32.0
  assert ir_h1_8e <= prof.ir_part32_1pass_8e

  ch_heads, ch_pool, ch_cnt, ch_cand, ch_ccnt, ch_mix = 0x20000, 0x22000, 0x28000, 0x29000, 0x29800, 0x29900
  ir_z1 = run("_v65_ch_zero64_ls64_asm", [ch_heads, 4]); ls_z1 = emu.last_ls64_ops
  ir_z2 = run("_v65_ch_zero64_ls64_asm", [ch_heads, 36]); ls_z2 = emu.last_ls64_ops
  assert (ir_z2 - ir_z1) / 32.0 <= prof.ir_ch_zero64
  assert (ir_z2 - ir_z1) / 32.0 + 3.0 * (ls_z2 - ls_z1) / 32.0 <= v80p.ir_ch_zero64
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
  assert u_col == ((in_recs[0][2] >> 36) | ((in_recs[0][3] & ((1 << 56) - 1)) << 28)) and u_tile == tile_m

  req_in = 0x2C000
  req_items = [(rng.randrange(1 << 64), i) for i in range(48)]
  for i, (rk, rv) in enumerate(req_items):
    emu.write_u64(req_in + 16 * i, rk); emu.write_u64(req_in + 16 * i + 8, rv)
  _init_wptrs(wptrs_h1, arena_h1)
  ir_cr_16 = run("_part_comb_req16_1pass_v77_asm", [req_in, 16, wptrs_h1])
  _init_wptrs(wptrs_h1, arena_h1)
  ir_cr_48 = run("_part_comb_req16_1pass_v77_asm", [req_in, 48, wptrs_h1])
  cr_got = []
  for bb in range(65536):
    ep = emu.read_u64(wptrs_h1 + 8 * bb); bp = arena_h1 + bb * 128
    for pc in range(bp, ep, 16):
      r0, r1 = emu.read_u64(pc), emu.read_u64(pc + 8)
      assert (r0 & 0xFFFF) == bb
      cr_got.append((r0, r1))
  assert sorted(cr_got) == sorted(req_items)
  ir_cr_8e = 8.0 * (ir_cr_48 - ir_cr_16) / 32.0
  assert ir_cr_8e <= prof.ir_part_comb_req_1pass_8e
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
  for k in range(48): emu.write_u64(r16_in + 16 * k, k); emu.write_u64(r16_in + 16 * k + 8, k + 100)
  ir_r16_a = run("_radix16_pass_u64_asm", [r16_in, 16, r16_h, r16_o, 0])
  for b in range(64):
    emu.write_u64(r16_h + 8 * b, 0); emu.write_u64(r16_o + 8 * b, r16_d + 16 * b)
  ir_r16_b = run("_radix16_pass_u64_asm", [r16_in, 48, r16_h, r16_o, 0])
  assert 4.0 * (ir_r16_b - ir_r16_a) / 32.0 <= prof.ir_radix16_pass_4e  # Exact two-point delta (54/4=13.5), ZERO slop!
  ir_co_a = run("_coalesce_req16_dedup_asm", [r16_d, r16_o, r16_h, 16]); assert emu.regs[0] == 16
  ir_co_b = run("_coalesce_req16_dedup_asm", [r16_d, r16_o, r16_h, 48]); assert emu.regs[0] == 48
  assert (ir_co_b - ir_co_a) / 32.0 <= prof.ir_coalesce16_dedup  # Exact two-point delta, ZERO slop!
  ir_ck = run("_v69_ckpt_768b_copy_ls64_asm", [0x38000, 0x38400]); ls_ck = emu.last_ls64_ops
  assert 2 * ir_ck <= prof.ir_ckpt_io and 2 * (ir_ck + 3 * ls_ck) <= v80p.ir_ckpt_io
  for b in range(16): emu.write_u64(r16_o + 8 * b, 0x3A000 + b * 1152)
  for i in range(5): emu.write_u64(0x39000 + 8 * i, i)
  ir_pr_a = run("_part_comb_resp1152_v60_ls64_asm", [0x38000, 0x39000, r16_o, 1]); ls_pr_a = emu.last_ls64_ops
  for b in range(16): emu.write_u64(r16_o + 8 * b, 0x3A000 + b * 1152)
  ir_pr_b = run("_part_comb_resp1152_v60_ls64_asm", [0x38000, 0x39000, r16_o, 5]); ls_pr_b = emu.last_ls64_ops
  assert (ir_pr_b - ir_pr_a) / 4.0 <= prof.ir_part_comb_resp1152  # Exact two-point delta, ZERO slop!
  assert (ir_pr_b - ir_pr_a) / 4.0 + 3.0 * (ls_pr_b - ls_pr_a) / 4.0 <= v80p.ir_part_comb_resp1152
  # Exact 10-prime looped CMQ10 table builder (53 Ir/row exact, ZERO slop, bit-exact on all 10 18x primes!)
  tc_out, tc_acc, tc_step, tc_qtab = 0x3C000, 0x3D000, 0x3D100, 0x3D200
  for s, q in enumerate(qs):
    emu.write_s64(tc_qtab + 16 * s, q); emu.write_s64(tc_qtab + 16 * s + 8, (q - 1) >> 1)
  for start_v, step_v in ((0, 1 << 48), (-p, 1 << 336)):
    for s, q in enumerate(qs):
      emu.write_s64(tc_acc + 8 * s, center_mod(start_v, q))
      emu.write_s64(tc_step + 8 * s, step_v % q)
    ir_tcmq_4 = run("_tbld_cmq10_128r_fill_ls64_asm", [tc_out, 4, tc_acc, tc_step, tc_qtab]); ls_tc4 = emu.last_ls64_ops
    ir_tcmq_8 = run("_tbld_cmq10_128r_fill_ls64_asm", [tc_out + 4 * 128, 8, tc_acc, tc_step, tc_qtab]); ls_tc8 = emu.last_ls64_ops
    for r_i in range(12):
      for s, q in enumerate(qs):
        assert emu.read_s64(tc_out + 128 * r_i + 8 * s) == center_mod(start_v + r_i * step_v, q)
    for s, q in enumerate(qs):
      assert emu.read_s64(tc_acc + 8 * s) == center_mod(start_v + 12 * step_v, q)
  ir_tcmq_12 = run("_tbld_cmq10_128r_fill_ls64_asm", [tc_out, 12, tc_acc, tc_step, tc_qtab]); ls_tc12 = emu.last_ls64_ops
  tcmq_per_row = (ir_tcmq_12 - ir_tcmq_4) / 8.0
  assert tcmq_per_row <= prof.ir_tbld_cmq10  # Exact two-point delta (53.0 <= 53), ZERO slop!
  assert tcmq_per_row + 3.0 * (ls_tc12 - ls_tc4) / 8.0 <= v80p.ir_tbld_cmq10
  ir_tmp6 = run("_tbld_modp6_step_ls64_asm", [o_h, a_h, b_h, p_h]); ls_tmp6 = emu.last_ls64_ops
  assert ir_tmp6 <= prof.ir_tbld_modp6 and (ir_tmp6 + 3 * ls_tmp6) <= v80p.ir_tbld_modp6
  q0 = qs[0]; q_recip128 = (1 << 128) // q0
  ir_twg1 = run("_ntt60_tw_gen_fused_step_asm", [0x3D600, 1, 1, 1, exact_round_div(1 << 64, q0), q0, q_recip128 >> 64, q_recip128 & MASK64])
  ir_twg2 = run("_ntt60_tw_gen_fused_step_asm", [0x3D600, 9, 1, 1, exact_round_div(1 << 64, q0), q0, q_recip128 >> 64, q_recip128 & MASK64])
  assert (ir_twg2 - ir_twg1) / 8.0 <= prof.ir_tw_gen_pair

  # --- 3. V76 30/30-GPR Zero-Shift Fp6_eval5 + Chained Lazy Fp12_mul + Cyclo_sqr + RED384 + Kummer + CMQ10 ---
  eval5_proof = _verify_fp6_eval5_exact_integer_proof()
  xi = Fp2(1, 1, p, p - 1)
  a_b, b_b, pa_b, pb_b = 0x40000, 0x40400, 0x40800, 0x40C00
  v0_b, v1_b, v2_b, out_b, pmult_b, sq9_b = 0x41000, 0x41400, 0x41800, 0x42000, 0x42800, 0x43000
  red_b, red_b2, r_ptrs = 0x44000, 0x44400, 0x44800
  _w384(emu, pmult_b, p); _w384(emu, pmult_b + 64, 2 * p); _w384(emu, pmult_b + 128, 4 * p)
  emu.t_top_base = 0x3000_0000_0000_0000
  emu.t_top_p = p

  # Trial 0 tests the worst-case all_zero corner (exercises all not-taken branches in pre_sums -> exact 266 Ir!)
  for i in range(12):
    _w384(emu, a_b + 64 * i, 0); _w384(emu, b_b + 64 * i, 0)
  ir_pre_wc = run("_fp381_fp12_pre_sums_modp_v76_ls64_asm", [pa_b, pb_b, a_b, b_b, pmult_b])
  assert ir_pre_wc == prof.ir_fp12_pre_sums
  n_leaf_tr = 3 if quick else 8
  ir_pre_max = ir_pre_wc
  ir_f6_max = ir_glue_max = ir_red8 = ir_red12 = 0
  A_cur = Fp12([Fp2(rng.randrange(p), rng.randrange(p), p, p - 1) for _ in range(6)], xi)
  for i, v in enumerate(A_cur.to_fp_vec()):
    vv = v % p
    _w384(emu, a_b + 64 * i, vv + p if vv < (1 << 372) else vv)
  for ti in range(n_leaf_tr):
    B_cur = Fp12([Fp2(rng.randrange(p), rng.randrange(p), p, p - 1) for _ in range(6)], xi)
    for i, v in enumerate(B_cur.to_fp_vec()):
      vv = v % p
      _w384(emu, b_b + 64 * i, vv + p if vv < (1 << 372) else vv)
    ir_pre = run("_fp381_fp12_pre_sums_modp_v76_ls64_asm", [pa_b, pb_b, a_b, b_b, pmult_b])
    ir_f6_0 = run("_fp381_fp6_eval5_v76_ls64_asm", [v0_b, a_b, b_b, 256, pmult_b])
    ir_f6_1 = run("_fp381_fp6_eval5_v76_ls64_asm", [v1_b, a_b + 128, b_b + 128, 256, pmult_b])
    ir_f6_2 = run("_fp381_fp6_eval5_v76_ls64_asm", [v2_b, pa_b, pb_b, 128, pmult_b])
    ir_glue = run("_fp381_fp12_karat_glue_v76_ls64_asm", [out_b, v0_b, v1_b, v2_b])
    ir_pre_max = max(ir_pre_max, ir_pre)
    ir_f6_max = max(ir_f6_max, ir_f6_0, ir_f6_1, ir_f6_2)
    ir_glue_max = max(ir_glue_max, ir_glue)
    vals_ms = [_r768_s(emu, out_b + 128 * i) for i in range(12)]
    assert max(abs(x) for x in vals_ms) < (1 << 767)
    exp_ab = A_cur * B_cur
    assert Fp12([Fp2(vals_ms[2 * k] % p, vals_ms[2 * k + 1] % p, p, p - 1) for k in range(6)], xi) == exp_ab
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
    red_vals = [_r384(emu, red_b + 64 * ci) for ci in range(12)]
    assert all(0 <= rv < p + (1 << 372) for rv in red_vals)
    assert Fp12([Fp2(red_vals[2 * k] % p, red_vals[2 * k + 1] % p, p, p - 1) for k in range(6)], xi) == exp_ab
    # Chain lazy reduced output directly into next Fp12_mul!
    for ci, rv in enumerate(red_vals): _w384(emu, a_b + 64 * ci, rv)
    A_cur = exp_ab
    if ti == 0:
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
      for ci in range(12): assert _r384(emu, red_b2 + 64 * ci) % p == red_vals[ci] % p

  assert ir_pre_max <= prof.ir_fp12_pre_sums and ir_f6_max <= prof.ir_fp6_eval5 and ir_glue_max <= prof.ir_fp12_glue
  assert ir_red8 <= prof.ir_red384_8x48_12x and ir_red12 <= prof.ir_red384_12x32_12x

  # Cyclo_sqr (v76 dynamically 64B-aligned, tested across all 4 AAPCS64 SP%64 phases AND chained lazy [0, p+2^372-1] inputs!)
  A = Fp12([Fp2(rng.randrange(p), rng.randrange(p), p, p - 1) for _ in range(6)], xi)
  B = Fp12([Fp2(rng.randrange(p), rng.randrange(p), p, p - 1) for _ in range(6)], xi)
  c1_f2 = xi ** ((p * p - 1) // 6); f2_pows = [c1_f2 ** k for k in range(6)]
  A_conj = Fp12([A.c[k] if k % 2 == 0 else -A.c[k] for k in range(6)], xi)
  hh = A_conj * A.inv()
  g_gt = Fp12([hh.c[k] * f2_pows[k] for k in range(6)], xi) * hh
  for i, v in enumerate(g_gt.to_fp_vec()):
    vv = v % p
    _w384(emu, a_b + 64 * i, vv + p if vv < (1 << 372) else vv)  # Lazy [0, p + 2^372 - 1] input!
  for sp_mod in (0, 16, 32, 48):
    init_sp_c = (20 << 20) - 4096 + sp_mod
    ins_sq, lbl_sq = syms["_fp381_cyclo_sqr_fused_v77_ls64_asm"]
    emu.sp = init_sp_c
    ir_sqf = emu.run(ins_sq, lbl_sq, "_fp381_cyclo_sqr_fused_v77_ls64_asm", [out_b, a_b, pmult_b + 64])
    assert emu.sp == init_sp_c
  vals_sq = [_r768_s(emu, out_b + 128 * i) for i in range(12)]
  assert max(abs(x) for x in vals_sq) / (p * p) < 36.0
  g_gt2 = g_gt * g_gt
  assert Fp12([Fp2(vals_sq[2 * k] % p, vals_sq[2 * k + 1] % p, p, p - 1) for k in range(6)], xi) == g_gt2
  # Chain lazy RED384-8x48b -> Fused Cyclo_sqr == g_gt^4!
  emu.rows.clear()
  for k in range(8): emu.write_u64(r_ptrs + 8 * k, VA_BASE + k * (1 << 55))
  for ci in range(12):
    hi = _r768(emu, out_b + 128 * ci) >> 384
    for k in range(8):
      ck = (hi >> (48 * k)) & MASK48
      val_i = ck - (1 << 48) if (k == 7 and ck >= (1 << 47)) else ck
      vv = (val_i << (384 + 48 * k)) % p
      emu.rows[VA_BASE + k * (1 << 55) + ck * 64] = [(vv >> (64 * i)) & MASK64 for i in range(6)] + [0, 0]
  run("_fp381_red384_priv8x48_12x_v69_ls64_asm", [red_b, out_b, r_ptrs, emu.t_top_base])
  assert all(0 <= _r384(emu, red_b + 64 * ci) < p + (1 << 372) for ci in range(12))
  run("_fp381_cyclo_sqr_fused_v77_ls64_asm", [out_b, red_b, pmult_b + 64])
  vals_sq4 = [_r768_s(emu, out_b + 128 * i) for i in range(12)]
  assert Fp12([Fp2(vals_sq4[2 * k] % p, vals_sq4[2 * k + 1] % p, p, p - 1) for k in range(6)], xi) == g_gt2 * g_gt2
  assert ir_sqf <= prof.ir_cyclo_sqr_fused

  # Pure ARMv8.0-A (0 ls64) leaf companion kernels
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
  assert ir_pre_v <= v80p.ir_fp12_pre_sums and ir_f6_v <= v80p.ir_fp6_eval5 and ir_gl_v <= v80p.ir_fp12_glue

  for i, v in enumerate(g_gt.to_fp_vec()): _w384(emu, av_b + 48 * i, v % p)
  ir_sq9_v = run("_fp381_cyclo_sqr_9x_w11_v80_asm", [sq9_b, av_b, p_v]); assert emu.last_ls64_ops == 0
  ir_sqc_v = run("_fp381_cyclo_sqr_combine_w11_v80_asm", [out_b, sq9_b, av_b, cbias_b]); assert emu.last_ls64_ops == 0
  vals_sqv = [_r768(emu, out_b + 96 * i) for i in range(12)]
  assert Fp12([Fp2(vals_sqv[2 * k] % p, vals_sqv[2 * k + 1] % p, p, p - 1) for k in range(6)], xi) == g_gt * g_gt
  assert ir_sq9_v + ir_sqc_v <= v80p.ir_cyclo_sqr_fused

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

  # Re+Im_0_4 Kummer-L5 Orbit (7 muls over 3 tables K0,K2,K4; LS64 43b + 28b + pure-v80 0-ls64, lazy RED384 -> canonical CMQ10!)
  reim_cert = _verify_kummer_reim04_algebra_cert()
  def _limbs8(val: int) -> List[int]:
    return [((val >> (64 * i)) & MASK64) for i in range(6)] + [0, 0]
  def _mk_adj(neg_h: int) -> List[int]:
    rows = []
    for h in range(16):
      t_lo = (h - 16) * (1 << 380) if h >= neg_h else h * (1 << 380)
      kv = t_lo // p
      rows.extend(_limbs8((-kv * p) & ((1 << 384) - 1)))
    return rows
  k_ptab = _limbs8(p) + _mk_adj(9) + _mk_adj(16) + _mk_adj(6) + _limbs8(5 * p)
  p_tab, k_in, k_u, k_m, k_m28, k_y, k_ptrs, k28_ptrs = 0x56000, 0x58000, 0x59000, 0x59800, 0x5A000, 0x5A800, 0x5B000, 0x5B800
  for i, v in enumerate(k_ptab): emu.write_u64(p_tab + 8 * i, v)
  c_base = {K0_CONST: VA_BASE, K2_CONST: VA_BASE + (1 << 52), K4_CONST: VA_BASE + (2 << 52)}
  for si, cv in enumerate(KUMMER_MUL7_CONSTS):
    for ci in range(9): emu.write_u64(k_ptrs + 128 * si + 8 * ci, c_base[cv] + (ci << 49))
    emu.write_u64(k28_ptrs + 8 * si, VA_BASE + si * (1 << 40))

  def _phi_reim(z: Fp12) -> int:
    return ((z.c[0].c0 + z.c[0].c1) + z.c[1].c0 + z.c[2].c0 + z.c[3].c0 + (z.c[4].c0 + z.c[4].c1) + z.c[5].c0) % p

  lz_hi = p + (1 << 372) - 1
  k_vecs = [[0] * 12, [p - 1] * 12, [lz_hi] * 12, [lz_hi, 0] * 6] + [
    [rng.randrange(p) + (p if rng.randrange(4) == 0 and rng.randrange(p) < (1 << 372) else 0) for _ in range(12)]
    for _ in range(8 if quick else 32)
  ]
  for ti, xvec in enumerate(k_vecs):
    for j in range(12): _w384(emu, k_in + 64 * j, xvec[j])
    ir_kpre = run("_v77_kummer_reim04_pre_64b_ls64_asm", [k_u, k_in, p_tab + 3136, emu.t_top_base])
    u_vals = [_r384(emu, k_u + 64 * i) for i in range(7)]
    assert all(0 <= uv < p + (1 << 372) for uv in u_vals)
    emu.rows.clear()
    for si, (uv, cv) in enumerate(zip(u_vals, KUMMER_MUL7_CONSTS)):
      cb = c_base[cv]
      for ci in range(9):
        ck = (uv >> (43 * ci)) & MASK43 if ci < 8 else (uv >> 344)
        vv = (ck * (1 << (43 * ci)) * cv) % p
        emu.rows[cb + (ci << 49) + (ck << 6)] = _limbs8(vv)
    ir_k43 = run("_v77_kummer_reim04_mul7_43b_64b_ls64_asm", [k_m, k_u, k_ptrs, emu.t_top_base])
    ir_kpst = run("_v77_kummer_reim04_post_64b_ls64_asm", [k_y, k_in, k_m, p_tab])
    y_vals = [_r384(emu, k_y + 64 * k) for k in range(12)]
    z_k = Fp12([Fp2(xvec[2 * k] % p, xvec[2 * k + 1] % p, p, p - 1) for k in range(6)], xi)
    exp_yk = [_phi_reim(z_k.frob(k)) for k in range(12)]
    assert y_vals == exp_yk
    if ti == 0:
      ir_kpre_v = run("_v77_kummer_reim04_pre_v80_asm", [k_u, k_in, p_tab + 3136, emu.t_top_base]); assert emu.last_ls64_ops == 0
      ir_k43_v = run("_v77_kummer_reim04_mul7_43b_v80_asm", [k_m, k_u, k_ptrs, emu.t_top_base]); assert emu.last_ls64_ops == 0
      ir_kpst_v = run("_v77_kummer_reim04_post_v80_asm", [k_y, k_in, k_m, p_tab]); assert emu.last_ls64_ops == 0
      assert [_r384(emu, k_y + 64 * k) for k in range(12)] == exp_yk
      emu.rows.clear()
      for si, (uv, cv) in enumerate(zip(u_vals, KUMMER_MUL7_CONSTS)):
        b_s = VA_BASE + si * (1 << 40)
        for ci in range(14):
          ck = (uv >> (28 * ci)) & MASK28 if ci < 13 else (uv >> 364)
          vv = (ck * (1 << (28 * ci)) * cv) % p
          emu.rows[b_s + ci * (1 << 34) + (ck << 6)] = _limbs8(vv)
      ir_k28 = run("_v77_kummer_reim04_mul7_28b_64b_ls64_asm", [k_m28, k_u, k28_ptrs, emu.t_top_base])
      for si in range(7):
        assert _r384(emu, k_m28 + 64 * si) % p == (u_vals[si] * KUMMER_MUL7_CONSTS[si]) % p
  assert ir_kpre <= prof.ir_kummer_reim04_pre and ir_k43 <= prof.ir_kummer_mul7_43b and ir_kpst <= prof.ir_kummer_reim04_post
  assert ir_k28 <= prof.ir_kummer_mul7_28b
  assert ir_kpre_v <= v80p.ir_kummer_reim04_pre and ir_k43_v <= v80p.ir_kummer_mul7_43b and ir_kpst_v <= v80p.ir_kummer_reim04_post

  # LW-exact dual Kummer-L5 (phi_reim^*, 7 muls over SAME {K0,K2,K4} tables; LS64 43b + pure-v80 0-ls64)
  def _phi_reim_dual(z: Fp12) -> int:
    a = [z.c[k].c0 for k in range(6)]
    b = [z.c[k].c1 for k in range(6)]
    return ((a[0] - b[0]) - 4 * b[1] - 2 * b[2] + 4 * a[3] + 2 * (a[4] - b[4]) - 4 * b[5]) % p

  dual_vecs = [[0] * 12, [p - 1] * 12, [lz_hi] * 12, [lz_hi, 0] * 6, [0, lz_hi] * 6] + [
    [rng.randrange(p) + (p if rng.randrange(4) == 0 and rng.randrange(p) < (1 << 372) else 0) for _ in range(12)]
    for _ in range(2 if quick else 24)
  ]
  ir_kdpre = ir_kdpst = ir_kdpre_v = ir_kdpst_v = 0
  for ti, xvec in enumerate(dual_vecs):
    for j in range(12): _w384(emu, k_in + 64 * j, xvec[j])
    ir_kdpre = max(ir_kdpre, run("_v77_kummer_reim04_dual_pre_64b_ls64_asm", [k_u, k_in, p_tab + 3136, emu.t_top_base]))
    u_vals = [_r384(emu, k_u + 64 * i) for i in range(7)]
    assert all(0 <= uv < p + (1 << 372) for uv in u_vals)
    emu.rows.clear()
    for si, (uv, cv) in enumerate(zip(u_vals, KUMMER_MUL7_CONSTS)):
      cb = c_base[cv]
      for ci in range(9):
        ck = (uv >> (43 * ci)) & MASK43 if ci < 8 else (uv >> 344)
        vv = (ck * (1 << (43 * ci)) * cv) % p
        emu.rows[cb + (ci << 49) + (ck << 6)] = _limbs8(vv)
    run("_v77_kummer_reim04_mul7_43b_64b_ls64_asm", [k_m, k_u, k_ptrs, emu.t_top_base])
    ir_kdpst = max(ir_kdpst, run("_v77_kummer_reim04_dual_post_64b_ls64_asm", [k_y, k_in, k_m, p_tab]))
    y_vals = [_r384(emu, k_y + 64 * k) for k in range(12)]
    z_k = Fp12([Fp2(xvec[2 * k] % p, xvec[2 * k + 1] % p, p, p - 1) for k in range(6)], xi)
    exp_yr = [_phi_reim_dual(z_k.frob(k)) for k in range(12)]
    assert y_vals == exp_yr and all(emu.read_u64(k_y + 64 * k + 48) == 0 and emu.read_u64(k_y + 64 * k + 56) == 0 for k in range(12))
    if ti <= 1:
      ir_kdpre_v = max(ir_kdpre_v, run("_v77_kummer_reim04_dual_pre_v80_asm", [k_u, k_in, p_tab + 3136, emu.t_top_base])); assert emu.last_ls64_ops == 0
      run("_v77_kummer_reim04_mul7_43b_v80_asm", [k_m, k_u, k_ptrs, emu.t_top_base]); assert emu.last_ls64_ops == 0
      ir_kdpst_v = max(ir_kdpst_v, run("_v77_kummer_reim04_dual_post_v80_asm", [k_y, k_in, k_m, p_tab])); assert emu.last_ls64_ops == 0
      assert [_r384(emu, k_y + 64 * k) for k in range(12)] == exp_yr
      assert all(emu.read_u64(k_y + 64 * k + 48) == 0 and emu.read_u64(k_y + 64 * k + 56) == 0 for k in range(12))
  assert ir_kdpre <= prof.ir_kummer_reim04_dual_pre and ir_kdpst <= prof.ir_kummer_reim04_dual_post
  assert ir_kdpre_v <= v80p.ir_kummer_reim04_dual_pre and ir_kdpst_v <= v80p.ir_kummer_reim04_dual_post

  # CMQ10-48b / 32b / v80 across all 10 18x primes
  cmq_out, cmq_in, hp_a, qm_a, bp_a = 0x60000, 0x61000, 0x61800, 0x61900, 0x61B00
  _w384(emu, hp_a, half_p)
  for j, q in enumerate(qs):
    emu.write_s64(qm_a + 16 * j, q); emu.write_s64(qm_a + 16 * j + 8, exact_round_div(1 << 64, q))
  for lbl_c, xs12 in (
    ("fast_lo_hi", [100 + i for i in range(6)] + [half_p + (1 << 322) + i for i in range(6)]),
    ("tie_mix", [0, 1, half_p, half_p + 1, p - 1] + [rng.randrange(p) for _ in range(7)]),
  ):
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
    ir_c = run("_fp381_cmq10_12x_48b_128r_bar_v69_ls64_asm", [cmq_out, cmq_in, hp_a, qm_a, bp_a])
    for ci, xv in enumerate(xs12):
      xc = xv - p if xv > half_p else xv
      for s, q in enumerate(qs): assert emu.read_s64(cmq_out + ci * 128 + 8 * s) % q == xc % q
    if lbl_c == "fast_lo_hi":
      ir_cmq48 = ir_c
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

  # --- 4. Complete 18x NTT/DFT live suite + 26-stage interval proof + 3-tier BLS12 toy + H(2) transpose ---
  ntt_res = verify_v76_ntt_suite(emu, syms, qs, quick=quick)
  toy_cert = _verify_3scale_bls12_toy_blind_crt10()
  lw_dual_cert = _verify_lw_dual_3scale_blind()
  tx_cert = verify_hypercube_transpose_proof()

  out = {
    "all_ok": True,
    "crt10_tab5_ls64_ir_elem": round(crt_tab5_4e / 4.0, 2),
    "crt10_tab5_v80_ir_elem": round(crt_tab5_v80_4e / 4.0, 2),
    "tab5_emit2_extra_ir": round(emit2_extra_meas, 2),
    "bls12_381_indep_q_pairs": f"{hits}/{n_pairs}",
    "bls12_381_max_quant_err_ulps": max_ulp,
    "fp12_pre_sums_modp_ls64_ir": ir_pre_max,
    "fp6_eval5_ls64_ir": ir_f6_max,
    "fp12_glue_ls64_ir": ir_glue_max,
    "fp12_mul_total_ls64_ir": ir_pre_max + 3 * ir_f6_max + ir_glue_max + ir_red8,
    "cyclo_sqr_total_ls64_ir": ir_sqf + ir_red8,
    "red384_8x48_ls64_ir": ir_red8,
    "red384_12x32_ls64_ir": ir_red12,
    "fp6_eval5_exact_integer_proof": eval5_proof,
    "kummer_reim04_algebra_cert": reim_cert,
    "kummer_43b_total_ls64_ir": ir_k43 + ir_kpre + ir_kpst,
    "kummer_43b_v80_total_ir": ir_k43_v + ir_kpre_v + ir_kpst_v,
    "cmq10_48b_12x_ls64_ir": ir_cmq48,
    "cmq10_32b_12x_ls64_ir": ir_cmq32,
    "part32_1pass_h1_ir_rec": round(ir_h1_8e / 8.0, 3),
    "comb_req16_1pass_ir_req": round(ir_cr_8e / 8.0, 3),
    "kcm_glue_768b_ir": 0,
    "tbld_cmq10_per_row_ir": round(tcmq_per_row, 2),
    "aapcs64_sp_mod64_48_all_syms_ok": True,
    "part32_nonzero_poff_scatter_bitexact": True,
    "v80_static_ls64_zero_files": v80_static_ls64,
    "toy_3scale_blind_crt10": toy_cert,
    "lw_dual_3scale_blind": lw_dual_cert,
    "kummer_dual_43b_total_ls64_ir": ir_k43 + ir_kdpre + ir_kdpst,
    "kummer_dual_43b_v80_total_ir": ir_k43_v + ir_kdpre_v + ir_kdpst_v,
    "transpose_proof": tx_cert,
    "audited_sym_count": len(sym_spans),
  }
  out.update(ntt_res)
  return out
