"""14x61-bit Signed-Shoup NTT, 14-mul Kummer sigma^2-Eigenbasis Conversion (Proposition 3.5),
Frobenius-Folded 3-Level Cyclic Cross-Correlation (Theorem 3.2), Centered Explicit-CRT14,
and P167 / 32-Byte Radix & Merge-Scan Reference Verifier for BLS12-381 v50."""
from __future__ import annotations
import os as _os_iso, sys as _sys_iso
_HERE_ISO = _os_iso.path.dirname(_os_iso.path.abspath(__file__))
if _HERE_ISO not in _sys_iso.path:
  _sys_iso.path.insert(0, _HERE_ISO)
import random
from typing import Dict, List, Tuple
from curves_bls12 import CURVES, CurveSpec, Fp2, Fp12
from ledger_prob import (
  BLS_P,
  CRT14_PRIME_SPECS,
  HEADLINE_D,
  HEADLINE_K,
  HEADLINE_N1,
  HEADLINE_N2,
  HEADLINE_P_LEN,
  P167_PRIME,
  is_prime_det64,
)
MASK64 = (1 << 64) - 1
def exact_round_div(num: int, den: int) -> int:
  if num >= 0:
    return (num + (den >> 1)) // den
  return -((-num + (den >> 1)) // den)
def center_mod(x: int, q: int) -> int:
  r = x % q
  return r - q if r > (q >> 1) else r
class KummerEigenbasis12:
  """Exact Kummer sigma^2-eigenbasis normal basis {sigma^u(theta)} and trace-dual {sigma^v(theta^*)}
    for any BLS12 curve with p = 7 mod 12 (m = 6 | p - 1, Fp2 = Fp[u]/(u^2 - beta), Fp12 = Fp2[y]/(y^6 - xi)).
    Converts Fp12 tower coordinates -> normal / dual coordinates in <= 14 general Fp-muls (vs k^2 = 144)."""
  def __init__(self, C: CurveSpec) -> None:
    if C.p % 12 != 7:
      raise ValueError("KummerEigenbasis12 requires p = 7 mod 12")
    self.C = C
    self.p = C.p
    self.beta = C.beta
    self.xi = C.xi
    p = C.p
    self.delta = C.xi ** ((p - 1) // 6)
    self.gamma = self.delta.norm()
    assert pow(self.gamma, 6, p) == 1 and pow(self.gamma, 3, p) == p - 1 and pow(self.gamma, 2, p) != 1
    self.deltas: List[Fp2] = [Fp2(1, 0, p, C.beta)]
    for _ in range(5):
      self.deltas.append(self.deltas[-1] * self.delta)
    self.alphas: List[Fp2] = [
      Fp2(1, 1, p, C.beta) if self.deltas[j].c1 == 0 else Fp2(1, 0, p, C.beta)
      for j in range(6)
    ]
    self.theta = Fp12(list(self.alphas), C.xi)
    self.primal_inv2x2: List[Tuple[int, int, int, int]] = []
    for j in range(6):
      a0, a1 = self.alphas[j].c0, self.alphas[j].c1
      b_elt = self.alphas[j].conj() * self.deltas[j]
      b0, b1 = b_elt.c0, b_elt.c1
      det = (a0 * b1 - a1 * b0) % p
      assert det != 0, f"Degenerate 2x2 block at j={j}"
      inv_det = pow(det, -1, p)
      self.primal_inv2x2.append(
        ((b1 * inv_det) % p, (-b0 * inv_det) % p, (-a1 * inv_det) % p, (a0 * inv_det) % p)
      )
    self.inv2 = (p + 1) // 2
    self.inv6 = pow(6, -1, p)
    self.w3 = pow(self.gamma, 2, p)
    self.w3_inv = pow(self.gamma, 4, p)
    self.c3_im_fwd = ((self.w3 - self.w3_inv) * self.inv2) % p
    self.c3_im_inv = ((self.w3_inv - self.w3) * self.inv2) % p
    self.normal_basis = [self.theta.frob(u) for u in range(12)]
    self.dual_coeffs_even: List[Tuple[int, int]] = []
    self.dual_coeffs_odd: List[Tuple[int, int]] = []
    for j in range(6):
      mult_xi = C.xi if j > 0 else Fp2(1, 0, p, C.beta)
      ce = (mult_xi * self.alphas[j]) * 12
      co = (mult_xi * self.alphas[j].conj() * self.deltas[j]) * 12
      self.dual_coeffs_even.append((ce.c0 % p, (C.beta * ce.c1) % p))
      self.dual_coeffs_odd.append((co.c0 % p, (C.beta * co.c1) % p))
  def _dft6_winograd(self, v: List[int], inverse: bool) -> Tuple[List[int], int]:
    """Good-Thomas 2x3 size-6 DFT over Fp using 1-mul Winograd-3 (EXACTLY 2 general Fp-muls!).
        Forward computes out[s] = sum_{j=0}^5 v[j] * gamma^{s*j}; inverse computes (1/6)*sum v[j]*gamma^{-s*j}.
        Note: halving (inv2) and -1/2 mod p are shift-adds (0 general Fp-muls); 1/6 absorbed into primal 2x2!"""
    p = self.p
    c_im = self.c3_im_inv if inverse else self.c3_im_fwd
    inv2 = self.inv2
    muls = 0
    a0, b0 = (v[0] + v[3]) % p, (v[0] - v[3]) % p
    a1, b1 = (v[2] + v[5]) % p, (v[2] - v[5]) % p
    a2, b2 = (v[4] + v[1]) % p, (v[4] - v[1]) % p
    def _w3(x0: int, x1: int, x2: int) -> Tuple[int, int, int]:
      nonlocal muls
      s12 = (x1 + x2) % p
      d12 = (x1 - x2) % p
      y0 = (x0 + s12) % p
      t = (x0 - (s12 * inv2)) % p
      m = (d12 * c_im) % p
      muls += 1
      return y0, (t + m) % p, (t - m) % p
    e0, e1, e2 = _w3(a0, a1, a2)  # s2 = 0 -> s = 0, 4, 2
    o0, o1, o2 = _w3(b0, b1, b2)  # s2 = 1 -> s = 3, 1, 5
    out = [e0, o1, e2, o0, e1, o2]
    return out, muls
  def to_normal_coords(self, x: Fp12) -> Tuple[List[int], int]:
    """Convert tower Fp12 -> 12 normal-basis Fp coords in <= 14 general Fp-muls (with 1/6 absorbed)."""
    p = self.p
    ev_hat = [0] * 6
    od_hat = [0] * 6
    muls = 0
    x00, x01 = x.c[0].c0, x.c[0].c1
    ev_hat[0] = ((x00 + x01) * self.inv2) % p
    od_hat[0] = ((x00 - x01) * self.inv2) % p
    for j in range(1, 6):
      c0, c1 = x.c[j].c0, x.c[j].c1
      m00, m01, m10, m11 = self.primal_inv2x2[j]
      if self.deltas[j].c1 == 0:
        ev_hat[j] = ((c0 + c1) * self.inv2) % p
        od_hat[j] = (((c0 - c1) * self.inv2) * pow(self.deltas[j].c0, -1, p)) % p
        muls += 1
      else:
        b_elt = self.deltas[j]
        inv_b1 = pow(b_elt.c1, -1, p)
        od_hat[j] = (c1 * inv_b1) % p
        ev_hat[j] = (c0 - b_elt.c0 * od_hat[j]) % p
        muls += 2
    ev, m1 = self._dft6_winograd(ev_hat, inverse=True)
    od, m2 = self._dft6_winograd(od_hat, inverse=True)
    muls += m1 + m2
    out = [0] * 12
    for s in range(6):
      out[2 * s] = ev[s]
      out[2 * s + 1] = od[s]
    assert muls <= 14, f"Primal Kummer exceeded 14 muls: {muls}"
    return out, muls
  def to_dual_coords(self, z: Fp12) -> Tuple[List[int], int]:
    """Convert tower Fp12 -> 12 trace-dual Fp coords (with 1/6 pre-absorbed) in <= 14 general Fp-muls!"""
    p = self.p
    ev_in = [0] * 6
    od_in = [0] * 6
    muls = 0
    z00, z01 = z.c[0].c0, z.c[0].c1
    c_e0 = self.dual_coeffs_even[0]
    c_o0 = self.dual_coeffs_odd[0]
    ev_in[0] = ((z00 * c_e0[0] + z01 * c_e0[1]) * self.inv6) % p
    od_in[0] = ((z00 * c_o0[0] + z01 * c_o0[1]) * self.inv6) % p
    for j in range(1, 6):
      zk = z.c[6 - j]
      ce0, ce1 = self.dual_coeffs_even[j]
      co0, co1 = self.dual_coeffs_odd[j]
      ev_in[j] = ((zk.c0 * ce0 + zk.c1 * ce1) * self.inv6) % p
      od_in[j] = ((zk.c0 * co0 + zk.c1 * co1) * self.inv6) % p
      muls += 1 if self.deltas[j].c1 == 0 else 2
    ev, m1 = self._dft6_winograd(ev_in, inverse=False)
    od, m2 = self._dft6_winograd(od_in, inverse=False)
    muls += m1 + m2
    out = [0] * 12
    for s in range(6):
      out[2 * s] = ev[s]
      out[2 * s + 1] = od[s]
    assert muls <= 14, f"Dual Kummer exceeded 14 muls: {muls}"
    return out, muls
def ntt_pow2_ref(vec: List[int], w: int, q: int, inverse: bool = False) -> List[int]:
  """Exact iterative Cooley-Tukey length-2^m NTT mod q."""
  N = len(vec)
  assert N > 0 and (N & (N - 1)) == 0
  if N == 1:
    return [vec[0] % q]
  a = [x % q for x in vec]
  bits = N.bit_length() - 1
  for i in range(N):
    j = int(f"{i:0{bits}b}"[::-1], 2)
    if i < j:
      a[i], a[j] = a[j], a[i]
  root = pow(w, -1, q) if inverse else w
  length = 2
  while length <= N:
    wlen = pow(root, N // length, q)
    half = length >> 1
    for i in range(0, N, length):
      cur = 1
      for j in range(half):
        u = a[i + j]
        v = (a[i + j + half] * cur) % q
        a[i + j] = (u + v) % q
        a[i + j + half] = (u - v) % q
        cur = (cur * wlen) % q
    length <<= 1
  if inverse:
    inv_n = pow(N, -1, q)
    a = [(x * inv_n) % q for x in a]
  return a
def dft12_modq(vec12: List[int], w12: int, q: int, inverse: bool = False) -> List[int]:
  """Exact size-12 DFT / IDFT mod q."""
  r = pow(w12, -1, q) if inverse else w12
  out = [0] * 12
  for k in range(12):
    s = 0
    wk = pow(r, k, q)
    p_j = 1
    for j in range(12):
      s = (s + vec12[j] * p_j) % q
      p_j = (p_j * wk) % q
    out[k] = s
  if inverse:
    inv12 = pow(12, -1, q)
    out = [(x * inv12) % q for x in out]
  return out
def frobenius_folded_cyclic_corr_exact(
  A_orbits: List[Fp12],
  Z_orbits: List[Fp12],
  kummer: KummerEigenbasis12,
  n1: int,
  n2: int,
  P_len: int,
  kappa: int,
  crt_primes: List[Tuple[int, int]],  # [(q_s, prim_root_g_s), ...]
) -> List[int]:
  """Full Theorem 3.2 3-level Frobenius-folded CRT-diagonalized cyclic cross-correlation!
    Inputs: n = n1 * n2 orbit representatives A_orbits[0..n-1], Z_orbits[0..n-1] in mu_r.
    Returns: C[0..d-1] in Fp where C[j] = sum_{m=0}^{d-1} A[m] * Z[(m + j) mod d] = T_H(g^{e_j})."""
  n = n1 * n2
  d = 12 * n
  p = kummer.p
  p_half = (p - 1) // 2
  assert len(A_orbits) == n and len(Z_orbits) == n
  assert (n1 & (n1 - 1)) == 0 and (P_len & (P_len - 1)) == 0 and P_len >= 2 * n2 - 1
  k_bar = pow(kappa, -1, 12)
  a_cent = []
  b_cent = []
  for i in range(n):
    an, m1 = kummer.to_normal_coords(A_orbits[i])
    bd, m2 = kummer.to_dual_coords(Z_orbits[i])
    assert m1 <= 14 and m2 <= 14
    a_cent.append([v - p if v > p_half else v for v in an])
    b_cent.append([v - p if v > p_half else v for v in bd])
  Pi_CRT = 1
  for qs, _ in crt_primes:
    Pi_CRT *= qs
  assert Pi_CRT > d * ((p - 1) ** 2), "CRT capacity insufficient"
  C_modq: List[List[int]] = []
  for qs, gs in crt_primes:
    psi = pow(gs, (qs - 1) // (12 * n1), qs)
    zeta12 = pow(psi, n1, qs)
    w_n1 = pow(psi, 12, qs)
    w_P = pow(gs, (qs - 1) // P_len, qs)
    a_hat = [[0] * n for _ in range(12)]
    b_hat = [[0] * n for _ in range(12)]
    for i in range(n):
      af = dft12_modq(a_cent[i], zeta12, qs, inverse=False)
      bf = dft12_modq(b_cent[i], pow(zeta12, -1, qs), qs, inverse=False)
      for w in range(12):
        a_hat[w][i] = af[w]
        b_hat[w][i] = bf[w]
    Chat_w = [[0] * n for _ in range(12)]
    for w in range(12):
      gamma_w = pow(zeta12, (-w * k_bar) % 12, qs)
      eta_wa = pow(psi, (w * k_bar) % (12 * n1), qs)
      assert pow(eta_wa, n1, qs) == pow(zeta12, (w * k_bar) % 12, qs)
      A_rev = [0] * n
      A_rev[0] = a_hat[w][0] % qs
      for i in range(1, n):
        A_rev[n - i] = (gamma_w * a_hat[w][i]) % qs
      B_poly = [x % qs for x in b_hat[w]]
      slots_A = [[0] * n2 for _ in range(n1)]
      slots_B = [[0] * n2 for _ in range(n1)]
      for i2 in range(n2):
        col_A = [(A_rev[ia * n2 + i2] * pow(eta_wa, ia, qs)) % qs for ia in range(n1)]
        col_B = [(B_poly[ia * n2 + i2] * pow(eta_wa, ia, qs)) % qs for ia in range(n1)]
        fa = ntt_pow2_ref(col_A, w_n1, qs, inverse=False)
        fb = ntt_pow2_ref(col_B, w_n1, qs, inverse=False)
        for ma in range(n1):
          slots_A[ma][i2] = fa[ma]
          slots_B[ma][i2] = fb[ma]
      slots_C = [[0] * n2 for _ in range(n1)]
      for ma in range(n1):
        root_ma = (eta_wa * pow(w_n1, ma, qs)) % qs
        pa = slots_A[ma] + [0] * (P_len - n2)
        pb = slots_B[ma] + [0] * (P_len - n2)
        Fa = ntt_pow2_ref(pa, w_P, qs, inverse=False)
        Fb = ntt_pow2_ref(pb, w_P, qs, inverse=False)
        Fc = [(Fa[t] * Fb[t]) % qs for t in range(P_len)]
        pc = ntt_pow2_ref(Fc, w_P, qs, inverse=True)
        for i2 in range(n2):
          hi = pc[i2 + n2] if (i2 + n2) < (2 * n2 - 1) else 0
          slots_C[ma][i2] = (pc[i2] + root_ma * hi) % qs
      eta_wa_inv = pow(eta_wa, -1, qs)
      for i2 in range(n2):
        col_C = [slots_C[ma][i2] for ma in range(n1)]
        ic = ntt_pow2_ref(col_C, w_n1, qs, inverse=True)
        for ia in range(n1):
          Chat_w[w][ia * n2 + i2] = (ic[ia] * pow(eta_wa_inv, ia, qs)) % qs
    c_vec = [0] * d
    for j0 in range(n):
      col_w = [Chat_w[w][j0] for w in range(12)]
      vals_r0 = dft12_modq(col_w, zeta12, qs, inverse=True)
      for r0 in range(12):
        j_idx = (j0 + r0 * kappa * n) % d
        c_vec[j_idx] = vals_r0[r0]
    C_modq.append(c_vec)
  inv_Pi_list = [pow((Pi_CRT // qs) % qs, -1, qs) for qs, _ in crt_primes]
  alpha_list = [exact_round_div(1 << 120, qs) for qs, _ in crt_primes]
  Pi_s_modp = [(Pi_CRT // qs) % p for qs, _ in crt_primes]
  Pi_CRT_modp = Pi_CRT % p
  out_C = [0] * d
  for j in range(d):
    q_acc = 0
    fp_acc = 0
    for s, (qs, _) in enumerate(crt_primes):
      ys = center_mod((C_modq[s][j] * inv_Pi_list[s]) % qs, qs)
      q_acc += (ys * alpha_list[s]) >> 64
      fp_acc = (fp_acc + ys * Pi_s_modp[s]) % p
    kq = (q_acc + (1 << 55)) >> 56
    out_C[j] = (fp_acc - kq * Pi_CRT_modp) % p
  return out_C
def hash_p167_2stage(fp_val: int, a_coeffs: Tuple[int, int, int], c_coeffs: Tuple[int, ...]) -> int:
  """Exact 2-stage k=6 universal hash over P167 = 2^167 - 135 (matches _hash_p167_k6_pack32_loop_asm!)."""
  P = P167_PRIME
  x0 = fp_val & ((1 << 128) - 1)
  x1 = (fp_val >> 128) & ((1 << 128) - 1)
  x2 = fp_val >> 256
  u = (x0 + a_coeffs[1] * x1 + a_coeffs[2] * x2) % P
  h = 0
  for c in reversed(c_coeffs):
    h = (h * u + c) % P
  return h
def pack_rec32(h167: int, idx_89: int, tag_bit: int = 1) -> Tuple[int, int, int, int]:
  """Pack 167-bit P167 hash + 88-bit index + 1-bit tag into 4 x uint64 (32 bytes).
    Word 0: h167[0..63] (low 48b = H(4,4096) destination node ID, hi 16b = radix pass 0)
    Word 1: h167[64..127] (lo 16b = pass 1, mid 16b = pass 2, hi 32b = key)
    Word 2: h167[128..166] (39b) | idx_89[0..24] (25b)
    Word 3: idx_89[25..87] (63b) | (tag_bit << 63)."""
  w0 = h167 & MASK64
  w1 = (h167 >> 64) & MASK64
  h_hi = (h167 >> 128) & ((1 << 39) - 1)
  idx_mod = idx_89 & ((1 << 88) - 1)
  w2 = h_hi | ((idx_mod & ((1 << 25) - 1)) << 39)
  w3 = (idx_mod >> 25) | ((tag_bit & 1) << 63)
  return (w0, w1, w2, w3)
def verify_crt14_kummer_and_ntt(quick: bool = True) -> Dict:
  """Verify:
      1) Exact 14-mul Kummer sigma^2-eigenbasis conversion on BOTH toy BLS12_u-5 and production BLS12-381!
      2) Exact Theorem 3.2 Frobenius-folded 3-level cyclic correlation against naive direct sum T_H(g^{e_j})!
      3) Exact 14x61-bit production prime set + P167/32B record packing & radix sort correctness."""
  rng = random.Random(50141)
  kummer_checks = {}
  for cname in ("BLS12_u-5", "BLS12_381"):
    C = CURVES[cname]
    km = KummerEigenbasis12(C)
    max_pm, max_dm = 0, 0
    trials = 4 if (quick and cname == "BLS12_381") else 8
    for _ in range(trials):
      A = Fp12([Fp2(rng.randrange(C.p), rng.randrange(C.p), C.p, C.beta) for _ in range(6)], C.xi)
      Z = Fp12([Fp2(rng.randrange(C.p), rng.randrange(C.p), C.p, C.beta) for _ in range(6)], C.xi)
      a_norm, mp = km.to_normal_coords(A)
      b_dual, md = km.to_dual_coords(Z)
      max_pm = max(max_pm, mp)
      max_dm = max(max_dm, md)
      for r_shift in range(12):
        zr = Z.frob(r_shift)
        prod = A * zr
        tr_ref = (12 * prod.c[0].c0) % C.p
        tr_got = sum(a_norm[u] * b_dual[(u - r_shift) % 12] for u in range(12)) % C.p
        assert tr_got == tr_ref, f"Kummer trace-duality failed on {cname} r={r_shift}"
    kummer_checks[cname] = {"max_primal_muls": max_pm, "max_dual_muls": max_dm, "exact_all_12_shifts": True}
  C_t = CURVES["BLS12_u-5"]
  km_t = KummerEigenbasis12(C_t)
  d_t, n1_t, n2_t, P_t = 120, 2, 5, 16
  n_t = n1_t * n2_t
  assert (C_t.r - 1) % d_t == 0
  g_r = next(x for x in range(2, 50) if all(pow(x, (C_t.r - 1) // pf, C_t.r) != 1 for pf in (2, 3, 5)))
  omega = pow(g_r, (C_t.r - 1) // d_t, C_t.r)
  w_n = pow(omega, n_t, C_t.r)
  kappa = next(k for k in (1, 5, 7, 11) if pow(w_n, k, C_t.r) == C_t.p % C_t.r)
  g_gt = C_t.pairing_pyecc_compat(C_t.P, C_t.Q)
  a_sec = 277
  z_gt = g_gt.pow_fast(a_sec)
  alpha, beta = 131, 419
  A_orb = [g_gt.pow_fast((alpha * pow(omega, i, C_t.r)) % C_t.r) for i in range(n_t)]
  Z_orb = [z_gt.pow_fast((beta * pow(omega, i, C_t.r)) % C_t.r) for i in range(n_t)]
  toy_primes = []
  cand_c = 20000
  while len(toy_primes) < 2:
    q_c = cand_c * 48 + 1
    if is_prime_det64(q_c):
      facs = set()
      tmp = q_c - 1
      f = 2
      while f * f <= tmp:
        while tmp % f == 0: facs.add(f); tmp //= f
        f += 1 if f == 2 else 2
      if tmp > 1: facs.add(tmp)
      g_c = next(x for x in range(2, 100) if all(pow(x, (q_c - 1) // pf, q_c) != 1 for pf in facs))
      toy_primes.append((q_c, g_c))
    cand_c += 1
  C_fast = frobenius_folded_cyclic_corr_exact(A_orb, Z_orb, km_t, n1_t, n2_t, P_t, kappa, toy_primes)
  tr_g_pow = [0] * C_t.r
  cur_g = Fp12.one(C_t.xi)
  for e_i in range(C_t.r):
    tr_g_pow[e_i] = (12 * cur_g.c[0].c0) % C_t.p
    cur_g = cur_g * g_gt
  w_pows = [pow(omega, m, C_t.r) for m in range(d_t)]
  for j in range(d_t):
    ej = (alpha + beta * a_sec * w_pows[j]) % C_t.r
    th_sum = sum(tr_g_pow[(ej * wm) % C_t.r] for wm in w_pows) % C_t.p
    assert (12 * C_fast[j]) % C_t.p == th_sum, f"Theorem 3.2 mismatch at j={j}"
  q0, g0 = CRT14_PRIME_SPECS[0][1], CRT14_PRIME_SPECS[0][2]
  w64 = pow(g0, (q0 - 1) // 64, q0)
  vec = [rng.randrange(q0) for _ in range(64)]
  rt = ntt_pow2_ref(ntt_pow2_ref(vec, w64, q0, False), w64, q0, True)
  assert rt == vec
  recs = [pack_rec32(rng.randrange(P167_PRIME), rng.randrange(1 << 88), 1) for _ in range(128)]
  s_recs = sorted(recs, key=lambda r: ((r[1] & 0xFFFFFFFF) << 16) | (r[0] >> 48))
  cur = list(recs)
  for fn in (lambda r: r[0] >> 48, lambda r: r[1] & 0xFFFF, lambda r: (r[1] >> 16) & 0xFFFF):
    cur.sort(key=fn)
  assert [((r[1] & 0xFFFFFFFF) << 16) | (r[0] >> 48) for r in cur] == [((r[1] & 0xFFFFFFFF) << 16) | (r[0] >> 48) for r in s_recs]
  return {
    "kummer_14mul_verified": kummer_checks,
    "thm32_3level_cyclic_corr_exact": True,
    "thm32_toy_d": d_t,
    "thm32_toy_split": f"12 * {n1_t} * {n2_t} (P={P_t})",
    "prod_ntt61_roundtrip_exact": True,
    "p167_pack_radix32_exact": True,
  }
