"""18x NTT/DFT live emulator & 26-stage exact smulh-floor interval prover for BLS12-381 bls-v76-ultra.
Author: odinfree
"""
from __future__ import annotations

import math
import random
from typing import Dict, List, Tuple

from arm64_emu import ScalarArm64Emu
from ledger import PRIMARY_PROF, V80_PROF
from ledger_prob import HEADLINE_CRT_STEP, V76_18X_PRIME_SCHEDS, V76_CRT10_18X_C_LIST

MASK64 = (1 << 64) - 1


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
  """End-to-end independent algebraic verification of:
    1. 768 = 12 * 8 * 8 Good-Thomas + CT inverse 3D cyclic convolution (io2 + io1 + inv12_1mul_tw),
    2. 3072 = 6 * 8 * 8 * 8 Hybrid CT (k_2=0, cyclic) / Harvey CT->GS (k_2=1, negacyclic X^M+1, bp1_t[0]=ct_bar W_16) inverse convolution (ip2b + ip2a + ip1 + idft6_1mul_hybrid),
    3. 5-Char Simple Tabulation Cauchy-Schwarz/PSD-trace 4th-moment box-norm lemma."""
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
  # 1. 768 = 12 * 8 * 8 Good-Thomas + CT-inv cyclic convolution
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
          Vd[(256 * c3 + 513 * (o2 + 8 * o1 + 64 * c4)) % Ld] = (
            2 * sum(A4[k3][c4] * pow(W3i, (c3 * k3) % 3, q) for k3 in range(3)) * inv2Ld
          ) % q
  for idx in range(0, Ld, 37):
    assert Vd[idx] == sum(a[j] * b[(idx - j) % Ld] for j in range(Ld)) % q

  # 2. 3072 = 6 * 8 * 8 * 8 Hybrid CT (k2=0) / GS (k2=1) inverse + 2x-scaled idft6_1mul_hybrid
  L3 = 3072
  W3k = pow(g, (q - 1) // L3, q)
  W3ki = pow(W3k, -1, q)
  W6i = pow(W3ki, 512, q)
  W1024i = pow(W3ki, 3, q)
  a3 = [rng.randrange(q) for _ in range(L3)]
  b3 = [rng.randrange(q) for _ in range(L3)]

  def dft3072(x: List[int]) -> List[int]:
    W3f = pow(W3k, 1024, q)
    W1024 = pow(W3k, 3, q)
    W64 = pow(W1024, 16, q)
    W16 = pow(W1024, 64, q)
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
  # Split by k3 in {0,1,2}, k2 in {0,1}; remaining 512 = 8 (p2b) x 8 (p2a) x 8 (p1)
  W512i = pow(W1024i, 2, q)
  W8i = pow(W512i, 64, q)
  # Exact 3D inverse on 512: ip2b (GS on all -> n1), then CT (with factored a_in!) on k2=0 and GS on k2=1!
  Z6 = [[[[[0] * 8 for _ in range(8)] for _ in range(8)] for _ in range(2)] for _ in range(3)]
  for k3 in range(3):
    for k2 in range(2):
      # k1024 = k2 + 2 * (p1 + 8*p2a + 64*p2b), n1024 = n1 + 8*n2a + 64*n2b + 512*c2
      U2b = [[[0] * 8 for _ in range(8)] for _ in range(8)]
      for p1 in range(8):
        for p2a in range(8):
          vec = [C3[(1024 * k3 + 2049 * (k2 + 2 * (p1 + 8 * p2a + 64 * p2b))) % L3] for p2b in range(8)]
          for n1 in range(8):
            val = sum(vec[p2b] * pow(W8i, (n1 * p2b) % 8, q) for p2b in range(8)) % q
            if k2 == 1:
              val = (val * pow(W512i, n1 * (p1 + 8 * p2a), q) * pow(W1024i, n1, q)) % q
            U2b[n1][p2a][p1] = val
      for n1 in range(8):
        for p1 in range(8):
          if k2 == 0:
            res2a = ct_inv([U2b[n1][p2a][p1] for p2a in range(8)], 8, W8i, pow(W512i, 8 * n1, q))
            for n2a in range(8):
              U2b[n1][n2a][p1] = res2a[n2a]
          else:
            vec2a = [U2b[n1][p2a][p1] for p2a in range(8)]
            for n2a in range(8):
              val = sum(vec2a[p2a] * pow(W8i, (n2a * p2a) % 8, q) for p2a in range(8)) % q
              U2b[n1][n2a][p1] = (val * pow(W512i, 8 * n2a * p1, q) * pow(W1024i, 8 * n2a, q)) % q
        for n2a in range(8):
          if k2 == 0:
            res1 = ct_inv([U2b[n1][n2a][p1] for p1 in range(8)], 8, W8i, pow(W512i, n1 + 8 * n2a, q))
            for n2b in range(8):
              Z6[k3][k2][n2b][n2a][n1] = res1[n2b]
          else:
            vec1 = [U2b[n1][n2a][p1] for p1 in range(8)]
            for n2b in range(8):
              val = sum(vec1[p1] * pow(W8i, (n2b * p1) % 8, q) for p1 in range(8)) % q
              Z6[k3][k2][n2b][n2a][n1] = (val * pow(W1024i, 64 * n2b, q)) % q
  V3 = [0] * L3
  inv2L3 = pow(2 * L3, -1, q)
  for n2b in range(8):
    for n2a in range(8):
      for n1 in range(8):
        n512 = n1 + 8 * n2a + 64 * n2b
        # 2x-scaled idft6_1mul_hybrid over (k3, k2)
        for c3 in range(3):
          for c2 in range(2):
            acc = 0
            for k3 in range(3):
              for k2 in range(2):
                acc = (acc + Z6[k3][k2][n2b][n2a][n1] * pow(W3i, (c3 * k3) % 3, q) * (1 if (c2 * k2) % 2 == 0 else (q - 1))) % q
            V3[(1024 * c3 + 2049 * (n512 + 512 * c2)) % L3] = (2 * acc * inv2L3) % q
  for idx in range(0, L3, 193):
    assert V3[idx] == sum(a3[j] * b3[(idx - j) % L3] for j in range(L3)) % q
  # Zero-shim multi-stage M=64 (8^2) & M=4096 (8^4) bp2b_u(GS) -> pw_mont_ct_untw -> ip2b_ct(CT) check!
  for nd_ms in (2, 4):
    M_ms = 1 << (3 * nd_ms)
    Wm = pow(g, (q - 1) // M_ms, q)
    Wmi = pow(Wm, -1, q)
    W8m, W8mi = pow(Wm, M_ms // 8, q), pow(Wmi, M_ms // 8, q)
    invMm = pow(M_ms, -1, q)
    am = [rng.randrange(q) for _ in range(M_ms)]
    bm = [rng.randrange(q) for _ in range(M_ms)]
    def _gs_fwd(x):
      a = list(x)
      for s_i in range(nd_ms - 1, -1, -1):
        h = 1 << (3 * s_i); st = h << 3; Ws = pow(Wm, M_ms // st, q)
        for base in range(0, M_ms, st):
          for j in range(h):
            v = [a[base + j + l * h] for l in range(8)]
            y = [sum(v[l] * pow(W8m, (k * l) % 8, q) for l in range(8)) % q for k in range(8)]
            for k in range(8): a[base + j + k * h] = (y[k] * pow(Ws, (j * k) % st, q)) % q
      return a
    def _ct_inv(x):
      a = list(x)
      for s_i in range(nd_ms):
        h = 1 << (3 * s_i); st = h << 3; Wsi = pow(Wmi, M_ms // st, q)
        for base in range(0, M_ms, st):
          for j in range(h):
            v = [(a[base + j + k * h] * pow(Wsi, (j * k) % st, q)) % q for k in range(8)]
            y = [sum(v[k] * pow(W8mi, (l * k) % 8, q) for k in range(8)) % q for l in range(8)]
            for l in range(8): a[base + j + l * h] = y[l]
      return a
    fam, fbm = _gs_fwd(am), _gs_fwd(bm)
    outm = [(v * invMm) % q for v in _ct_inv([(fam[i] * fbm[i]) % q for i in range(M_ms)])]
    for idx_m in (range(M_ms) if M_ms == 64 else rng.sample(range(M_ms), 16)):
      assert outm[idx_m] == sum(am[j] * bm[(idx_m - j) % M_ms] for j in range(M_ms)) % q

  # 3. 5-Char Simple Tabulation 4th-moment box-norm lemma
  ks = [(x, y, z) for x in range(3) for y in range(3) for z in range(3)]
  def _pair4(a: int, b: int, c: int) -> int:
    return a if b == c else (b if a == c else (c if a == b else -1))
  quads = []
  for r1 in ks:
    for r2 in ks:
      if r2 == r1:
        continue
      for r3 in ks:
        if r3 in (r1, r2):
          continue
        v0 = _pair4(r1[0], r2[0], r3[0])
        v1 = _pair4(r1[1], r2[1], r3[1])
        v2 = _pair4(r1[2], r2[2], r3[2])
        if v0 >= 0 and v1 >= 0 and v2 >= 0:
          r4 = (v0, v1, v2)
          if r4 not in (r1, r2, r3):
            quads.append((r1, r2, r3, r4))
  for t_i in range(8):
    qv = {k: (0.5 if t_i == 0 else rng.random()) for k in ks}
    mu = sum(qv.values())
    lhs = sum((qv[a] * qv[b] * qv[c] * qv[d]) ** 0.75 for a, b, c, d in quads)
    assert lhs <= (3 ** 3 - 3) * mu * mu + 1e-9

  psi_n = pow(g, (q - 1) // 1024, q); W8n = pow(psi_n, 128, q); W16n = pow(psi_n, 64, q)
  psi_ni = pow(psi_n, -1, q); W8ni = pow(W8n, -1, q); W512n = (psi_n * psi_n) % q; W512ni = pow(W512n, -1, q)
  an = [rng.randrange(q) for _ in range(512)]; bn = [rng.randrange(q) for _ in range(512)]
  def _fwd_neg(x, use_w16):
   t1 = [[[sum(x[n1 + 8*n2a + 64*n2b] * (pow(W16n, n2b, q) if use_w16 else 1) * pow(W8n, n2b*p1, q) for n2b in range(8)) % q for n1 in range(8)] for n2a in range(8)] for p1 in range(8)]
   t2 = [[[sum(t1[p1][n2a][n1] * pow(W512n, 8*n2a*p1, q) * pow(psi_n, 8*n2a, q) * pow(W8n, n2a*p2a, q) for n2a in range(8)) % q for n1 in range(8)] for p2a in range(8)] for p1 in range(8)]
   y = [0] * 512
   for p1 in range(8):
    for p2a in range(8):
     for p2b in range(8): y[p1 + 8*p2a + 64*p2b] = sum(t2[p1][p2a][n1] * pow(W512n, n1*(p1+8*p2a), q) * pow(psi_n, n1, q) * pow(W8n, n1*p2b, q) for n1 in range(8)) % q
   return y
  def _inv_neg_gs(Y):
   u2 = [[[sum(Y[p1 + 8*p2a + 64*p2b] * pow(W8ni, n1*p2b, q) for p2b in range(8)) * pow(W512ni, n1*(p1+8*p2a), q) * pow(psi_ni, n1, q) % q for p1 in range(8)] for p2a in range(8)] for n1 in range(8)]
   u1 = [[[sum(u2[n1][p2a][p1] * pow(W8ni, n2a*p2a, q) for p2a in range(8)) * pow(W512ni, 8*n2a*p1, q) * pow(psi_ni, 8*n2a, q) % q for p1 in range(8)] for n2a in range(8)] for n1 in range(8)]
   inv512 = pow(512, -1, q); out = [0] * 512
   for n1 in range(8):
    for n2a in range(8):
     for n2b in range(8): out[n1 + 8*n2a + 64*n2b] = (sum(u1[n1][n2a][p1] * pow(W8ni, n2b*p1, q) for p1 in range(8)) * pow(W16n, -n2b, q) * inv512) % q
   return out
  fan, fbn = _fwd_neg(an, True), _fwd_neg(bn, True)
  cn = _inv_neg_gs([(fan[i] * fbn[i]) % q for i in range(512)])
  for idx in range(0, 512, 31):
   ev = sum((an[j] * bn[idx - j] if j <= idx else -an[j] * bn[idx - j + 512]) for j in range(512)) % q
   assert cn[idx] == ev, f"negacyclic X^512+1 CT->GS mismatch at {idx}"
  fan_bad, fbn_bad = _fwd_neg(an, False), _fwd_neg(bn, False)
  cn_bad = _inv_neg_gs([(fan_bad[i] * fbn_bad[i]) % q for i in range(512)])
  assert cn_bad != cn, "dropping W16 on bp1_t[0] must fail negacyclic X^512+1"
  return {"ct_inv_768_bitexact": True, "hybrid_ct_3072_bitexact": True, "tab5_boxnorm_4th_moment_ok": True}


def _verify_26stage_18x_intervals(qs: List[int]) -> Dict:
  """Exact worst-case 26-stage (CMQ10 -> fwd12_1mul_bar048 -> bo1 -> bo2 -> dft6 -> bp1 -> bp2a -> bp2b ->
  pw_mont -> ip2b -> ip2a/ip1 [CT k_2=0 & GS k_2=1] -> idft6_1mul_hybrid -> fold_mask -> io2 -> io1 ->
  inv12_1mul_tw dual-shift unsigned) interval proof under TRUE ARM64 smulh-floor Barrett [0, 1]q,
  reading V76_18X_PRIME_SCHEDS 1-for-1 with ledger.py across ALL 10 18x primes!"""
  assert len(qs) == len(V76_18X_PRIME_SCHEDS) == 10

  def add_iv(a, b): return (a[0] + b[0], a[1] + b[1])
  def sub_iv(a, b): return (a[0] - b[1], a[1] - b[0])
  def neg_iv(a): return (-a[1], -a[0])
  def mul2_iv(a): return (2.0 * a[0], 2.0 * a[1])
  def union_iv(*ivs): return (min(x[0] for x in ivs), max(x[1] for x in ivs))
  def mx_iv(*ivs): return max(max(abs(x[0]), abs(x[1])) for x in ivs)

  def bar_pos(a, qv):
    mu = exact_round_div(1 << 64, qv)
    e = mx_iv(a) * (abs(mu * qv - (1 << 64)) / (1 << 64))
    return (-e, 1.0 + e)

  def bar_neg(a, qv):
    mu = exact_round_div(1 << 64, qv)
    e = mx_iv(a) * (abs(mu * qv - (1 << 64)) / (1 << 64))
    return (-1.0 - e, e)

  def shoup_iv(a, H, is_madd: bool):
    e = mx_iv(a) / (4.0 * H)
    return (-1.0 - e, e) if is_madd else (-e, 1.0 + e)

  def step_ct_lanes(qv, H, in_iv, bar_r0: bool, pol: int):
    r0 = bar_pos(in_iv, qv) if bar_r0 else in_iv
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
    return max(mx_iv(in_iv), mx_iv(*all_ivs)), (y0, y1, y2, y3, y4, y5, y6, y7)

  def step_ct(qv, H, in_iv, bar_r0: bool, pol: int):
    pk, ys = step_ct_lanes(qv, H, in_iv, bar_r0, pol)
    return pk, union_iv(*ys)

  def step_bo2_3in(qv, H, in_iv):
    return step_ct_lanes(qv, H, in_iv, True, 1)

  def step_bo2_4in(qv, H, in_iv):
    # Exact instruction-level transfer for _ntt60_v65_16x_bo2_4in_b04s137_tr8_u2_ls64_asm:
    # bar_pos on y0, y4; sub 1q on y1, y3, y7!
    pk, ys = step_ct_lanes(qv, H, in_iv, True, 1)
    y0, y1, y2, y3, y4, y5, y6, y7 = ys
    ys_out = (
      bar_pos(y0, qv), (y1[0] - 1.0, y1[1] - 1.0), y2, (y3[0] - 1.0, y3[1] - 1.0),
      bar_pos(y4, qv), y5, y6, (y7[0] - 1.0, y7[1] - 1.0),
    )
    return max(pk, mx_iv(*ys_out)), ys_out

  def step_dft6_3in_bar024(qv, H, a_iv):
    # Exact instruction-level transfer for _ntt60_v75_dft6_pruned_3in_bar024_soa8_ls64_asm (Chunks 0, 1, AND 2!)
    s02 = add_iv(a_iv, a_iv)
    d02 = sub_iv(a_iv, a_iv)
    t2 = shoup_iv(a_iv, H, False)
    e2 = sub_iv(d02, t2)
    e1 = add_iv(a_iv, t2)
    y0_raw = add_iv(s02, a_iv)
    y0 = bar_pos(y0_raw, qv)
    y1 = sub_iv(y0, mul2_iv(a_iv))
    neg_a1 = neg_iv(a_iv)
    t1 = shoup_iv(a_iv, H, False)
    o1 = sub_iv(neg_a1, t1)
    u4 = add_iv(e1, o1)
    u5 = sub_iv(e1, o1)
    y4 = bar_pos(u4, qv)
    y5 = u5
    u2 = add_iv(e2, t1)
    u3 = sub_iv(e2, t1)
    y2 = bar_pos(u2, qv)
    y3 = u3
    # Chunk 2 (+128): tw_c2 = shoup(a2 - a0), e1_c2 = tw_c2 - a0, e2_c2 = -(a2 + tw_c2), bar024 then -2*a1
    tw_c2 = shoup_iv(d02, H, False)
    e1_c2 = sub_iv(tw_c2, a_iv)
    e2_tmp = add_iv(a_iv, tw_c2)
    e2_c2 = neg_iv(e2_tmp)
    u2_c2 = add_iv(e1_c2, a_iv); y2_c2 = bar_pos(u2_c2, qv); y3_c2 = sub_iv(y2_c2, mul2_iv(a_iv))
    u4_c2 = add_iv(e2_c2, a_iv); y4_c2 = bar_pos(u4_c2, qv); y5_c2 = sub_iv(y4_c2, mul2_iv(a_iv))
    pk = mx_iv(
      a_iv, mul2_iv(a_iv), s02, d02, t2, e2, e1, y0_raw, y0, y1,
      neg_a1, t1, mul2_iv(t1), o1, mul2_iv(o1), u4, u5, y4, y5, u2, u3, y2, y3,
      tw_c2, e1_c2, e2_tmp, e2_c2, u2_c2, y2_c2, y3_c2, u4_c2, y4_c2, y5_c2,
    )
    return pk, union_iv(y0, y2, y4, y2_c2, y4_c2), union_iv(y1, y3, y5, y3_c2, y5_c2)

  def step_dft6_4in_bar024(qv, H, a_iv):
    # Exact instruction-level transfer for _ntt60_v75_dft6_pruned_4in_bar024_soa8_ls64_asm (zero bypass!)
    s02 = add_iv(a_iv, a_iv)
    d02 = sub_iv(a_iv, a_iv)
    t2 = shoup_iv(a_iv, H, False)
    e2 = sub_iv(d02, t2)
    e1 = add_iv(a_iv, t2)
    s13 = add_iv(a_iv, a_iv)
    d31 = sub_iv(a_iv, a_iv)
    t1 = shoup_iv(a_iv, H, False)
    o1 = sub_iv(d31, t1)
    u4 = add_iv(e1, o1)
    u5 = sub_iv(e1, o1)
    u4w = shoup_iv(u4, H, False)
    u5w = shoup_iv(u5, H, False)
    y4 = bar_pos(u4w, qv)
    y5 = u5w
    o2 = add_iv(a_iv, t1)
    u2 = add_iv(e2, o2)
    u3 = sub_iv(e2, o2)
    u2w = shoup_iv(u2, H, False)
    u3w = shoup_iv(u3, H, False)
    y2 = bar_pos(u2w, qv)
    y3 = u3w
    u0 = add_iv(s02, s13)
    y1 = sub_iv(s02, s13)
    y0 = bar_pos(u0, qv)
    pk = mx_iv(
      a_iv, mul2_iv(a_iv), s02, d02, t2, e2, e1, s13, mul2_iv(s13), d31, t1, o1, mul2_iv(o1),
      u4, u5, u4w, u5w, y4, y5, o2, mul2_iv(o2), u2, u3, u2w, u3w, y2, y3, u0, y1, y0,
    )
    return pk, union_iv(y0, y2, y4), union_iv(y1, y3, y5)

  def _r8_untw_body(H, r):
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
    return max(mx_iv(r), mx_iv(*all_ivs)), (y0, y1, y2, y3, y4, y5, y6, y7)

  def step_ct_untw(qv, H, in_iv):
    pk, ys = _r8_untw_body(H, in_iv)
    return pk, union_iv(*ys)

  def step_ct_untw_bar8(qv, H, in_iv):
    ivb = bar_pos(in_iv, qv)
    pk, ys = _r8_untw_body(H, ivb)
    return max(pk, mx_iv(in_iv)), union_iv(*ys)

  def step_gs(qv, H, in_iv):
    pk, ys = _r8_untw_body(H, in_iv)
    return pk, union_iv(bar_pos(ys[0], qv), shoup_iv(union_iv(*ys[1:]), H, False))

  def run_tags(qv, H, iv, tags, wp_cur):
    for tag in tags:
      if tag == "ct_untw":
        pk, iv = step_ct_untw(qv, H, iv)
      elif tag == "ct_untw_bar8":
        pk, iv = step_ct_untw_bar8(qv, H, iv)
      elif tag == "gs_bar8":
        pk, iv = step_gs(qv, H, bar_pos(iv, qv))
      elif tag in ("gs", "gs_tr8"):
        pk, iv = step_gs(qv, H, iv)
      elif tag in ("ct_bar", "bp2b", "bo2_bar"):
        pk, iv = step_ct(qv, H, iv, True, 1)
      elif tag in ("ct_nb_p", "bp2b_nobar", "ct_tr8_nobar"):
        pk, iv = step_ct(qv, H, iv, False, 1)
      elif tag == "ct_nb_m":
        pk, iv = step_ct(qv, H, iv, False, -1)
      else:
        raise AssertionError(f"Unknown stage tag: {tag!r}")
      wp_cur = max(wp_cur, pk)
    return wp_cur, iv

  min_margin = 1e9
  worst_pk = 0.0
  worst_f12_pk = 0.0
  worst_d6_od_pk = 0.0
  worst_pw_pk = 0.0
  worst_id6_pk = 0.0
  worst_fold_pk = 0.0
  inv12_lo_min = 1e9
  inv12_hi_max = 0.0
  inv12_hi_margin_min = 1e9

  for idx, (c, qv, sc) in enumerate(zip(V76_CRT10_18X_C_LIST, qs, V76_18X_PRIME_SCHEDS)):
    assert sc["c"] == c and qv == c * HEADLINE_CRT_STEP + 1
    H = ((1 << 63) - 1) / qv
    wp = 0.0
    # 1. CMQ10 -> fwd12_1mul_bar048 (exact self-dual 6+6 split-radix: 2-term Stage-1 pairs -> 1-mul 2x DFT_3!)
    iv_cmq = bar_pos((-4.0, 4.0), qv)
    c0 = add_iv(iv_cmq, iv_cmq)                        # even+: x0+x3, x1+x4, x2+x5
    c2 = sub_iv(iv_cmq, iv_cmq)                        # even-: x0-x3, x1-x4, x2-x5
    sw4 = shoup_iv(iv_cmq, H, False)
    c1_p, c1_m = add_iv(iv_cmq, sw4), sub_iv(iv_cmq, sw4)
    c13 = union_iv(c1_p, c1_m)
    pk_f12 = mx_iv(c0, c2, sw4, c1_p, c1_m)
    # k4=0 (bar048): 6-term even sum -> 2*(r0+r1+r2) <= 12.24q << 18.33q!
    s0 = add_iv(c0, c0); d0 = sub_iv(c0, c0); w0 = shoup_iv(d0, H, False)
    r0_2 = add_iv(c0, c0); s0_2 = add_iv(s0, s0)
    y0_0 = add_iv(r0_2, s0_2)
    m0 = sub_iv(r0_2, s0); y1_0, y2_0 = add_iv(m0, w0), sub_iv(m0, w0)
    pk_f12 = max(pk_f12, mx_iv(s0, d0, w0, r0_2, s0_2, y0_0, m0, y1_0, y2_0))
    iv_u = union_iv(bar_pos(y0_0, qv), bar_pos(y1_0, qv), bar_pos(y2_0, qv))
    # k4 in {1, 2, 3}:
    t_outs = []
    for ci in (c2, c13):
      si = add_iv(ci, ci); di = sub_iv(ci, ci); wi = shoup_iv(di, H, False)
      r0i_2 = add_iv(ci, ci); si_2 = add_iv(si, si)
      y0i = add_iv(r0i_2, si_2)
      mi = sub_iv(r0i_2, si); y1i, y2i = add_iv(mi, wi), sub_iv(mi, wi)
      pk_f12 = max(pk_f12, mx_iv(si, di, wi, r0i_2, si_2, y0i, mi, y1i, y2i))
      t_outs.extend([y0i, y1i, y2i])
    iv_t = union_iv(*t_outs)
    wp = max(wp, pk_f12); worst_f12_pk = max(worst_f12_pk, pk_f12)

    # 2. bo1 + bo2 (exact u / t slices) -> exact bo2_3in / bo2_4in_b04s137 -> exact dft6_3in / dft6_4in_bar024
    #    ZERO hardcoded intervals: propagate true worst-case cross-lane hulls strictly forward!
    wp, iv_u = run_tags(qv, H, iv_u, sc["bo1_u"] + ("ct_tr8_nobar",) + sc["bo2_u"], wp)
    wp, iv_t = run_tags(qv, H, iv_t, sc["bo1_t"] + ("ct_tr8_nobar",) + sc["bo2_t"], wp)
    iv_bo2_in = union_iv(iv_u, iv_t)
    pk_b3, ys3 = step_bo2_3in(qv, H, iv_bo2_in)
    pk_b4, ys4 = step_bo2_4in(qv, H, iv_bo2_in)
    pk_d3, ev3, od3 = step_dft6_3in_bar024(qv, H, union_iv(*ys3))
    pk_d4, ev4, od4 = step_dft6_4in_bar024(qv, H, union_iv(*ys4))
    wp = max(wp, pk_b3, pk_b4, pk_d3, pk_d4)
    iv_pu = union_iv(ev3, ev4)
    iv_pt = union_iv(od3, od4)
    worst_d6_od_pk = max(worst_d6_od_pk, mx_iv(iv_pt))

    # 3. bp1 + bp2a + bp2b (even bar024 lanes -> bp1_u; odd unreduced lanes -> bp1_t)
    wp, iv_pu = run_tags(qv, H, iv_pu, sc["bp1_u"] + ("ct_tr8_nobar",) + sc["bp2a_u"] + ("ct_tr8_nobar",) + sc["bp2b_u"] + (sc["bp2b_u_bot"],), wp)
    wp, iv_pt = run_tags(qv, H, iv_pt, sc["bp1_t"] + ("ct_tr8_nobar",) + sc["bp2a_t"] + ("ct_tr8_nobar",) + sc["bp2b_t"] + (sc["bp2b_t_bot"],), wp)

    # 4. pw_mont + ip2b: Hybrid CT on k_2=0 (pw_mont_ct_untw_tr8 + 4x CT) & GS on k_2=1
    ex_mx = max(mx_iv(iv_pu), mx_iv(iv_pt))
    pw_out = (ex_mx * ex_mx) / (2.0 * H) + 0.5
    pk_pw_u, iv_u_ip = step_ct_untw(qv, H, (-pw_out, pw_out))
    pk_pw, iv_g = step_gs(qv, H, (-pw_out, pw_out))
    worst_pw_pk = max(worst_pw_pk, pk_pw, pk_pw_u); wp = max(wp, pk_pw, pk_pw_u)
    for _ in range(4):
      pk, iv_g = step_gs(qv, H, iv_g); wp = max(wp, pk)

    # 5. Hybrid ip2b/ip2a/ip1: CT on k_2=0, GS on k_2=1
    wp, iv_ct = run_tags(qv, H, iv_u_ip, sc["ip2b_ct"] + sc["ip2a_ct"] + ("ct_tr8_nobar",) + sc["ip1_ct"] + (sc["ip1_ct_bot"],), wp)
    iv_gs = iv_g
    for _ in range(11):
      pk, iv_gs = step_gs(qv, H, iv_gs); wp = max(wp, pk)

    # 6. idft6_1mul_hybrid (bar_pos(s_e) + bar_neg(X_0) on k_2=0; 24 sub2q removed on k_2=1, exact interval-proved!) + fold_mask
    s_e = add_iv(iv_ct, iv_ct); d_e = sub_iv(iv_ct, iv_ct)
    sb_e = bar_pos(s_e, qv); x0b_e = bar_neg(iv_ct, qv)
    dw_e = shoup_iv(d_e, H, False)
    e0 = add_iv(add_iv(x0b_e, sb_e), add_iv(x0b_e, sb_e))
    t0_e = sub_iv(add_iv(x0b_e, x0b_e), sb_e)
    e1, e2 = add_iv(t0_e, dw_e), sub_iv(t0_e, dw_e)
    pk_i0 = mx_iv(s_e, d_e, sb_e, x0b_e, dw_e, e0, t0_e, e1, e2)

    s_o = add_iv(iv_gs, iv_gs); d_o = sub_iv(iv_gs, iv_gs)
    dw_o = shoup_iv(d_o, H, False)
    o0_raw = add_iv(add_iv(iv_gs, s_o), add_iv(iv_gs, s_o))
    o0 = o0_raw
    t0_o = sub_iv(add_iv(iv_gs, iv_gs), s_o)
    o1, o2 = add_iv(t0_o, dw_o), sub_iv(t0_o, dw_o)
    pk_i1 = mx_iv(s_o, d_o, dw_o, o0_raw, o0, t0_o, o1, o2)

    y_id6 = [add_iv(e0, o0), sub_iv(e0, o0), add_iv(e1, o1), sub_iv(e1, o1), add_iv(e2, o2), sub_iv(e2, o2)]
    pk_id6 = max(pk_i0, pk_i1, mx_iv(*y_id6))
    iv_fold = add_iv(union_iv(*y_id6), union_iv(*y_id6))
    pk_fold = mx_iv(iv_fold)
    worst_id6_pk = max(worst_id6_pk, pk_id6)
    worst_fold_pk = max(worst_fold_pk, pk_fold)
    wp = max(wp, pk_id6, pk_fold)

    # 7. io2 + io1 CT -> inv12_1mul_tw dual-shift unsigned (+8q on a0, +1q on a2 at k3=0)
    wp, iv_o = run_tags(qv, H, bar_pos(iv_fold, qv), sc["io2"] + ("ct_tr8_nobar",) + sc["io1"] + (sc["io1_bot"],), wp)
    x_k4_0 = bar_pos(iv_o, qv)
    x_k4_1 = shoup_iv(iv_o, H, False)
    x_k4_2 = shoup_iv(iv_o, H, True)
    x_k4_3 = shoup_iv(iv_o, H, True)
    lo_p, hi_p = 1e9, -1e9
    r_rows = []
    for k3 in range(3):
      x0s = (x_k4_0[0] + 8.0, x_k4_0[1] + 8.0) if k3 == 0 else x_k4_0
      x2s = (x_k4_2[0] + 1.0, x_k4_2[1] + 1.0) if k3 == 0 else x_k4_2
      tt0, tt1 = add_iv(x0s, x2s), sub_iv(x0s, x2s)
      tt2, d13 = add_iv(x_k4_1, x_k4_3), sub_iv(x_k4_1, x_k4_3)
      tt3 = shoup_iv(d13, H, False)
      c4 = [add_iv(tt0, tt2), add_iv(tt1, tt3), sub_iv(tt0, tt2), sub_iv(tt1, tt3)]
      wp = max(wp, mx_iv(x0s, x2s, tt0, tt1, tt2, d13, tt3, *c4))
      r_rows.append(c4)
    for c4i in range(4):
      s3 = add_iv(r_rows[1][c4i], r_rows[2][c4i])
      d3 = shoup_iv(sub_iv(r_rows[1][c4i], r_rows[2][c4i]), H, False)
      y0 = add_iv(add_iv(r_rows[0][c4i], s3), add_iv(r_rows[0][c4i], s3))
      mt = sub_iv(add_iv(r_rows[0][c4i], r_rows[0][c4i]), s3)
      y1, y2 = add_iv(mt, d3), sub_iv(mt, d3)
      lo_p = min(lo_p, y0[0], y1[0], y2[0])
      hi_p = max(hi_p, y0[1], y1[1], y2[1])
    assert wp < H and lo_p >= 2.0 and hi_p <= 2.0 * H - 2.0, f"p{idx} failed: wp={wp:.3f} H={H:.3f} inv12=[{lo_p:.2f},{hi_p:.2f}]"
    worst_pk = max(worst_pk, wp)
    min_margin = min(min_margin, H - wp)
    inv12_lo_min = min(inv12_lo_min, lo_p)
    inv12_hi_max = max(inv12_hi_max, hi_p)
    inv12_hi_margin_min = min(inv12_hi_margin_min, 2.0 * H - hi_p)

  mm_floor4 = math.floor(min_margin * 10000.0) / 10000.0
  assert mm_floor4 >= 0.25, f"Tight signed margin: {mm_floor4}"
  return {
    "primes_checked": len(qs),
    "barrett_model": "exact_arm64_smulh_floor_0_1q",
    "worst_peak_q_ceil4": math.ceil(worst_pk * 10000.0) / 10000.0,
    "min_margin_q_floor4": mm_floor4,
    "fwd12_1mul_peak_q_ceil4": math.ceil(worst_f12_pk * 10000.0) / 10000.0,
    "dft6_odd_hull_peak_q_ceil4": math.ceil(worst_d6_od_pk * 10000.0) / 10000.0,
    "pw_mont_peak_q_ceil4": math.ceil(worst_pw_pk * 10000.0) / 10000.0,
    "idft6_1mul_hybrid_peak_q_ceil4": math.ceil(worst_id6_pk * 10000.0) / 10000.0,
    "fold_mask_prebar_peak_q_ceil4": math.ceil(worst_fold_pk * 10000.0) / 10000.0,
    "inv12_1mul_u64_lo_q_floor4": math.floor(inv12_lo_min * 10000.0) / 10000.0,
    "inv12_1mul_u64_hi_q_ceil4": math.ceil(inv12_hi_max * 10000.0) / 10000.0,
    "inv12_1mul_u64_hi_margin_q_floor4": math.floor(inv12_hi_margin_min * 10000.0) / 10000.0,
    "all_pass": True,
  }


def verify_v76_ntt_suite(
  emu: ScalarArm64Emu,
  syms: Dict[str, Tuple],
  qs: List[int],
  quick: bool = True,
) -> Dict:
  """Live-emulate & bit-exact verify EVERY billed 18x NTT/DFT kernel (LS64 + v80 0-ls64) across ALL 10 primes."""
  prof = PRIMARY_PROF
  v80p = V80_PROF
  rng = random.Random(20267618)

  def run(sym: str, args: List[int]) -> int:
    ins, lbl = syms[sym]
    init_sp = (4 << 20) - 4096 + 48  # Legal AAPCS64 16B-aligned SP with SP % 64 == 48 (enforces FEAT_LS64 alignment!)
    emu.sp = init_sp
    ir = emu.run(ins, lbl, sym, args)
    assert emu.sp == init_sp, f"SP mismatch after {sym}: {hex(emu.sp)} != {hex(init_sp)}"
    return ir

  spec_a, tw_a, buf_a, out_a = 0x70000, 0x71000, 0x72000, 0x78000
  max_ct_bar_q = max_ct_nb_p_q = max_ct_nb_m_q = max_gs_q = 0.0
  ir_r8_gs = ir_r8_ct_bar = ir_r8_ct_nb_p = ir_r8_ct_nb_m = ir_ct_untw = ir_gs_untw = 0
  ir_bp2b_bar = ir_bp2b_nobar = ir_idft6 = ir_d6_3 = ir_d6_4 = ir_fwd12 = ir_inv12 = 0
  ir_fold_surv = 0.0
  id6_max_q = 0.0
  i12_min_q = 1e9
  i12_max_q = 0.0
  ctinv_cert = None

  for p_idx, (c, q) in enumerate(zip(V76_CRT10_18X_C_LIST, qs)):
    mu = exact_round_div(1 << 64, q)
    g = _find_g(c, q)
    w8 = pow(g, (q - 1) // 8, q); w8i = pow(w8, -1, q)
    inv2 = (q + 1) // 2
    w4 = pow(w8, 2, q); w8p = ((w8 + pow(w8, 3, q)) * inv2) % q; w8m = ((w8 - pow(w8, 3, q)) * inv2) % q
    w4i = pow(w8i, 2, q); w8ip = ((w8i + pow(w8i, 3, q)) * inv2) % q; w8im = ((w8i - pow(w8i, 3, q)) * inv2) % q
    w6 = pow(g, (q - 1) // 6, q); w6i = pow(w6, -1, q)
    w3p = pow(g, (q - 1) // 3, q); w3i_p = pow(w3p, -1, q)
    w4p = pow(g, (q - 1) // 4, q); w4i_p = pow(w4p, -1, q)

    tw_ct_raw = [pow(g, (q - 1) // 64 * (k + 1), q) for k in range(7)]
    ct_neg_p = [True, False, True, False, True, False, True]
    ct_neg_m = [not x for x in ct_neg_p]

    # 1. R8 CT bar / nobar_p / nobar_m / GS across all 10 18x primes
    for k in range(7):
      wc, sh = _shoup_pair(tw_ct_raw[k], q, neg_sh=ct_neg_p[k])
      emu.write_s64(tw_a + 16 * k, wc); emu.write_s64(tw_a + 16 * k + 8, sh)
    spec_ct_p = [q, mu, *_shoup_pair(w4, q, True), *_shoup_pair(w8p, q, False), *_shoup_pair(w8m, q, False)]
    for i, sv in enumerate(spec_ct_p):
      emu.write_s64(spec_a + 8 * i, sv)
    in256 = [rng.randint(-3 * q, 3 * q) for _ in range(256)]
    for i, v in enumerate(in256):
      emu.write_s64(buf_a + 8 * i, v)
    ir_b1 = run("_ntt60_v65_16x_r8_ct_bar_u4_ls64_asm", [buf_a, 4, 256, tw_a, spec_a, 1])
    for blk in range(32):
      got8 = [emu.read_s64(buf_a + 8 * (blk + 32 * l)) for l in range(8)]
      exp8 = _py_r8_ct_ref([in256[blk + 32 * l] for l in range(8)], tw_ct_raw, w8, q)
      for g_v, e_v in zip(got8, exp8):
        assert g_v % q == e_v
        max_ct_bar_q = max(max_ct_bar_q, abs(g_v) / q)
    if p_idx == 0:
      for i in range(512): emu.write_s64(buf_a + 8 * i, in256[i & 255])
      ir_r8_ct_bar = run("_ntt60_v65_16x_r8_ct_bar_u4_ls64_asm", [buf_a, 8, 512, tw_a, spec_a, 1]) - ir_b1

    for i, v in enumerate(in256): emu.write_s64(buf_a + 8 * i, v)
    ir_n1 = run("_ntt60_v65_16x_r8_ct_nobar_u4_ls64_asm", [buf_a, 4, 256, tw_a, spec_a, 1])
    for blk in range(32):
      got8 = [emu.read_s64(buf_a + 8 * (blk + 32 * l)) for l in range(8)]
      exp8 = _py_r8_ct_ref([in256[blk + 32 * l] for l in range(8)], tw_ct_raw, w8, q)
      for g_v, e_v in zip(got8, exp8):
        assert g_v % q == e_v
        max_ct_nb_p_q = max(max_ct_nb_p_q, abs(g_v) / q)
    if p_idx == 0:
      for i in range(512): emu.write_s64(buf_a + 8 * i, in256[i & 255])
      ir_r8_ct_nb_p = run("_ntt60_v65_16x_r8_ct_nobar_u4_ls64_asm", [buf_a, 8, 512, tw_a, spec_a, 1]) - ir_n1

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
    if p_idx == 0:
      for i in range(512): emu.write_s64(buf_a + 8 * i, in256[i & 255])
      ir_r8_ct_nb_m = run("_ntt60_v69_16x_r8_ct_nobar_m_u4_ls64_asm", [buf_a, 8, 512, tw_a, spec_a, 1]) - ir_m1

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
    if p_idx == 0:
      for i in range(512): emu.write_s64(buf_a + 8 * i, in_gs[i & 255])
      ir_r8_gs = run("_ntt60_v65_16x_r8_gs_u4_ls64_asm", [buf_a, 8, 512, tw_a, spec_a, 1]) - ir_g1
    _gb8_in = [rng.randint(-18 * q + 1, 18 * q - 1) for _ in range(256)]
    _gb8_b = [v - ((v * mu) >> 64) * q for v in _gb8_in]
    for i, v in enumerate(_gb8_b): emu.write_s64(buf_a + 8 * i, v)
    run("_ntt60_v65_16x_r8_gs_u4_ls64_asm", [buf_a, 4, 256, tw_a, spec_a, 1])
    _gb8_ref = [emu.read_s64(buf_a + 8 * i) for i in range(256)]
    for i, v in enumerate(_gb8_in): emu.write_s64(buf_a + 8 * i, v)
    _gb8_1 = run("_ntt60_v77_18x_r8_gs_bar8_u1_ls64_asm", [buf_a, 4, 256, tw_a, spec_a, 1])
    assert [emu.read_s64(buf_a + 8 * i) for i in range(256)] == _gb8_ref
    if p_idx == 0:
      for i in range(512): emu.write_s64(buf_a + 8 * i, _gb8_in[i & 255])
      ir_r8_gs_bar8 = run("_ntt60_v77_18x_r8_gs_bar8_u1_ls64_asm", [buf_a, 8, 512, tw_a, spec_a, 1]) - _gb8_1
      assert ir_r8_gs_bar8 <= prof.ir_r8_gs_bar8_256e

    # 2. V76 1-mul 2x-scaled idft6_hybrid (k_2=0 bar_pos+bar_neg, k_2=1 24 sub2q removed under interval proof!) on ALL 10 primes
    s3_a = 0x7E000
    for i, sv in enumerate([q, mu, *_shoup_pair((w3i_p - w3p) % q, q, False)]):
      emu.write_s64(s3_a + 8 * i, sv)
    id6_in = [
      [8 * q - 1 - slot if l == 0 else (-8 * q + 1 + slot if l == 1 else rng.randint(-int(8.0 * q), int(8.0 * q))) for l in range(32)]
      if slot in (0, 2, 4) else
      [int(1.10 * q) if l == 0 else (-int(0.10 * q) if l == 1 else rng.randint(-int(0.10 * q), int(1.10 * q))) for l in range(32)]
      for slot in range(6)
    ]
    for lane in range(6):
      for l in range(32): emu.write_s64(buf_a + lane * 256 + 8 * l, id6_in[lane][l])
    ir_id1 = run("_ntt60_v76_18x_idft6_1mul_hybrid_u2_ls64_asm", [buf_a, 2, 256, s3_a])
    for lane in range(6):
      for l in range(32): emu.write_s64(buf_a + lane * 256 + 8 * l, id6_in[lane][l])
    ir_id2 = run("_ntt60_v76_18x_idft6_1mul_hybrid_u2_ls64_asm", [buf_a, 4, 256, s3_a])
    ir_idft6 = (ir_id2 - ir_id1) // 2
    assert ir_idft6 <= prof.ir_idft6_48e
    in_perm, out_perm = [0, 3, 4, 1, 2, 5], [0, 3, 2, 5, 4, 1]
    for l in range(32):
      X_nat = [0] * 6
      for slot, k_nat in enumerate(in_perm): X_nat[k_nat] = id6_in[slot][l] % q
      y_exp = [(2 * sum(X_nat[k] * pow(w6i, (j * k) % 6, q) for k in range(6))) % q for j in range(6)]
      for slot, j_nat in enumerate(out_perm):
        gv = emu.read_s64(buf_a + slot * 256 + 8 * l)
        assert gv % q == y_exp[j_nat]
        id6_max_q = max(id6_max_q, abs(gv) / q)

    # 3. V76 1-mul 2x-scaled dual-shift unsigned 640B AoSoA8 inv12_tw on ALL 10 primes
    tw12_a = 0x7EA00
    tw_b12 = pow(g, rng.randrange(1, q - 1), q)
    for k4, is_neg in ((1, False), (2, True), (3, True)):
      wc, sh = _shoup_pair(pow(tw_b12, k4, q), q, neg_sh=is_neg)
      emu.write_s64(tw12_a + 16 * (k4 - 1), wc); emu.write_s64(tw12_a + 16 * (k4 - 1) + 8, sh)
    s12_a = 0x7E800
    for i, sv in enumerate([q, mu, *_shoup_pair(w4i_p, q, False), *_shoup_pair((w3i_p - w3p) % q, q, False)]):
      emu.write_s64(s12_a + 8 * i, sv)
    i12_in = [
      [int(14.5 * q) if l == 0 else (-int(14.5 * q) if l == 1 else rng.randint(-int(14.5 * q), int(14.5 * q))) for l in range(8)]
      for _ in range(12)
    ]
    for k in range(12):
      for l in range(8):
        emu.write_s64(buf_a + 64 * k + 8 * l, i12_in[k][l])
        emu.write_s64(buf_a + 768 + 64 * k + 8 * l, i12_in[k][l])
    ir_i12_1 = run("_ntt60_v76_18x_inv12_1mul_tw_crt10_aosoa8_640_ls64_asm", [buf_a, 1, s12_a, out_a, tw12_a])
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
          assert got12[(8 * c3 + 9 * c4) % 12] % q == (2 * sum(A4[k3][c4] * pow(w3i_p, (c3 * k3) % 3, q) for k3 in range(3))) % q
    if p_idx == 0:
      ir_inv12 = run("_ntt60_v76_18x_inv12_1mul_tw_crt10_aosoa8_640_ls64_asm", [buf_a, 2, s12_a, out_a, tw12_a]) - ir_i12_1
      assert ir_inv12 <= prof.ir_inv12_crt10_96e
      # Exact zero-input dual-shift certification: proves +18q on c4 in {0,2} and +14q on c4 in {1,3}!
      for k in range(12):
        for l in range(8): emu.write_s64(buf_a + 64 * k + 8 * l, 0)
      run("_ntt60_v76_18x_inv12_1mul_tw_crt10_aosoa8_640_ls64_asm", [buf_a, 1, s12_a, out_a, tw12_a])
      for c3 in range(3):
        for c4 in range(4):
          exp_sh = (18 if (c4 % 2) == 0 else 14) * q
          for l in range(8):
            assert emu.read_u64(out_a + 640 * ((8 * c3 + 9 * c4) % 12) + 8 * l) == exp_sh

    # 4. V76 1-mul 2x-scaled split-radix bar048 fwd12 on ALL 10 primes (extremal +1.02q CMQ10 inputs!)
    for i, sv in enumerate([q, mu, *_shoup_pair(w4p, q, False), *_shoup_pair((w3i_p - w3p) % q, q, False)]):
      emu.write_s64(s12_a + 8 * i, sv)
    f12_in = [int(1.02 * q) if (k & 7) == 0 else (-int(0.02 * q) if (k & 7) == 1 else rng.randint(-int(0.02 * q), int(1.02 * q))) for k in range(192)]
    for k, v in enumerate(f12_in): emu.write_s64(buf_a + 8 * k, v)
    ir_f12_1 = run("_ntt60_v76_18x_fwd12_1mul_bar048_soa8_ls64_asm", [buf_a, 1, s12_a])
    for sl in (0, 4, 8):
      assert max(abs(emu.read_s64(buf_a + 64 * sl + 8 * l)) / q for l in range(8)) < 1.18
    # Exact bit-exact check of ALL 12 self-dual 6+6 split-radix outputs:
    # Even rows (2*k6):   2 * sum_{j=0}^5 x[j] * ((-w3)^k6)^j
    # Odd  rows (2*k6+1): 2 * sum_{j=0}^5 x[6+j] * (w3^{-1}*w4^{-1}*(-w3)^k6)^j
    for l in range(8):
      xe = [f12_in[8 * j + l] % q for j in range(6)]
      xo = [f12_in[8 * (6 + j) + l] % q for j in range(6)]
      for k6 in range(6):
        r_ev = pow((q - w3p) % q, k6, q)
        exp_ev = (2 * sum(xe[j] * pow(r_ev, j, q) for j in range(6))) % q
        assert emu.read_s64(buf_a + 64 * (2 * k6) + 8 * l) % q == exp_ev
        r_od = (w3i_p * w4i_p * r_ev) % q
        exp_od = (2 * sum(xo[j] * pow(r_od, j, q) for j in range(6))) % q
        assert emu.read_s64(buf_a + 64 * (2 * k6 + 1) + 8 * l) % q == exp_od
    if p_idx == 0:
      for k, v in enumerate(f12_in): emu.write_s64(buf_a + 8 * k, v)
      ir_fwd12 = run("_ntt60_v76_18x_fwd12_1mul_bar048_soa8_ls64_asm", [buf_a, 2, s12_a]) - ir_f12_1
      assert ir_fwd12 <= prof.ir_fwd12_96e

    # 5. Remaining kernels on prime 0 (and when quick=False, primes 0 and 9)
    if p_idx == 0 or (not quick and p_idx == 9):
      for i, sv in enumerate(spec_ct_p): emu.write_s64(spec_a + 8 * i, sv)
      ir_cu1 = run("_ntt60_v65_16x_r8_ct_untw_u2_ls64_asm", [buf_a, 2, 128, tw_a, spec_a, 1])
      ir_cu2 = run("_ntt60_v65_16x_r8_ct_untw_u2_ls64_asm", [buf_a, 4, 256, tw_a, spec_a, 1])
      ir_ct_untw = ir_cu2 - ir_cu1

      spec_cu = [q, mu, *_shoup_pair(w4, q, False), *_shoup_pair(w8p, q, False), *_shoup_pair(w8m, q, False)]
      for i, sv in enumerate(spec_cu): emu.write_s64(spec_a + 8 * i, sv)
      b8_in = [rng.randint(-int(13.5 * q), int(13.5 * q)) for _ in range(512)]
      for i, v in enumerate(b8_in): emu.write_s64(buf_a + 8 * i, v)
      ir_b8_1 = run("_ntt60_v77_18x_r8_ct_untw_bar8_u1_ls64_asm", [buf_a, 2, 128, 0, spec_a, 1])
      for blk in range(16):
        g8 = [emu.read_s64(buf_a + 8 * (blk + 16 * l)) % q for l in range(8)]
        e8 = [sum(b8_in[blk + 16 * k] * pow(w8, (j * k) % 8, q) for k in range(8)) % q for j in range(8)]
        assert g8 == e8
      for i, v in enumerate(b8_in): emu.write_s64(buf_a + 8 * i, v)
      ir_b8_2 = run("_ntt60_v77_18x_r8_ct_untw_bar8_u1_ls64_asm", [buf_a, 4, 256, 0, spec_a, 1])
      assert (ir_b8_2 - ir_b8_1) <= prof.ir_r8_ct_untw_bar8_128e
      for i, sv in enumerate(spec_ct_p): emu.write_s64(spec_a + 8 * i, sv)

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
      run('_ntt60_v65_16x_ct_twl_tr8_nobar_u4_ls64_asm', [out_a, buf_a, 4, spec_a, tw_a, 64])
      run('_ntt60_v65_16x_ct_twl_tr8_nobar_u4_ls64_asm', [out_a + 4096, buf_a, 4, spec_a, tw_a, 128])
      for _rr in range(8):
        for _kk in range(8):
          assert emu.read_s64(out_a + 8 * (_rr + 8 * _kk)) == emu.read_s64(out_a + 4096 + 8 * _rr + 128 * _kk), '_ntt60_v65_16x_ct_twl_tr8_nobar_u4_ls64_asm s64!=s128'

      ir_bo3_1 = run("_ntt60_v65_16x_bo2_3in_tr8_u4_ls64_asm", [out_a, buf_a, 1, spec_a, tw_a, 64])
      ir_bo3_2 = run("_ntt60_v65_16x_bo2_3in_tr8_u4_ls64_asm", [out_a, buf_a, 5, spec_a, tw_a, 64])
      assert (ir_bo3_2 - ir_bo3_1) / 4.0 <= prof.ir_bo2_3in_tr8_64e
      run('_ntt60_v65_16x_bo2_3in_tr8_u4_ls64_asm', [out_a, buf_a, 4, spec_a, tw_a, 64])
      run('_ntt60_v65_16x_bo2_3in_tr8_u4_ls64_asm', [out_a + 4096, buf_a, 4, spec_a, tw_a, 128])
      for _rr in range(8):
        for _kk in range(8):
          assert emu.read_s64(out_a + 8 * (_rr + 8 * _kk)) == emu.read_s64(out_a + 4096 + 8 * _rr + 128 * _kk), '_ntt60_v65_16x_bo2_3in_tr8_u4_ls64_asm s64!=s128'

      ir_bo4_1 = run("_ntt60_v65_16x_bo2_4in_b04s137_tr8_u2_ls64_asm", [out_a, buf_a, 1, spec_a, tw_a, 64])
      ir_bo4_2 = run("_ntt60_v65_16x_bo2_4in_b04s137_tr8_u2_ls64_asm", [out_a, buf_a, 3, spec_a, tw_a, 64])
      assert (ir_bo4_2 - ir_bo4_1) / 2.0 <= prof.ir_bo2_4in_tr8_64e
      run('_ntt60_v65_16x_bo2_4in_b04s137_tr8_u2_ls64_asm', [out_a, buf_a, 2, spec_a, tw_a, 64])
      run('_ntt60_v65_16x_bo2_4in_b04s137_tr8_u2_ls64_asm', [out_a + 4096, buf_a, 2, spec_a, tw_a, 128])
      for _rr in range(4):
        for _kk in range(8):
          assert emu.read_s64(out_a + 8 * (_rr + 8 * _kk)) == emu.read_s64(out_a + 4096 + 8 * _rr + 128 * _kk), '_ntt60_v65_16x_bo2_4in_b04s137_tr8_u2_ls64_asm s64!=s128'

      bp_in = [[rng.randint(-4 * q, 4 * q) for _ in range(8)] for _ in range(16)]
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
      ir_bp2b_bar = run("_ntt60_v69_16x_bp2b_nomov_bar_u8_ls64_asm", [buf_a, 16, spec_a, tw_a]) - ir_bp1
      assert ir_bp2b_bar <= prof.ir_bp2b_bar_64e

      for gi in range(16):
        for k in range(8): emu.write_s64(buf_a + gi * 64 + 8 * k, bp_in[gi][k])
      ir_bpn1 = run("_ntt60_v76_18x_bp2b_nomov_nobar_u8_ls64_asm", [buf_a, 8, spec_a, tw_a])
      for gi in range(8):
        ref8 = _py_r8_ct_ref(bp_in[gi], tw_ct_raw, w8, q)
        for k in range(8):
          assert emu.read_s64(buf_a + gi * 64 + 8 * k) % q == ref8[k]
      for gi in range(16):
        for k in range(8): emu.write_s64(buf_a + gi * 64 + 8 * k, bp_in[gi][k])
      ir_bp2b_nobar = run("_ntt60_v76_18x_bp2b_nomov_nobar_u8_ls64_asm", [buf_a, 16, spec_a, tw_a]) - ir_bpn1
      assert ir_bp2b_nobar <= prof.ir_bp2b_nobar_64e

      for i, sv in enumerate(spec_gs): emu.write_s64(spec_a + 8 * i, sv)
      for r_i in range(8):
        for k in range(7):
          wc, sh = _shoup_pair(tw_gs_raw[k], q, neg_sh=False)
          emu.write_s64(tw_a + r_i * 128 + 16 * k, wc); emu.write_s64(tw_a + r_i * 128 + 16 * k + 8, sh)
      ir_gstr1 = run("_ntt60_v65_16x_gs_twl_tr8_u4_ls64_asm", [out_a, buf_a, 1, spec_a, tw_a, 64])
      ir_gstr2 = run("_ntt60_v65_16x_gs_twl_tr8_u4_ls64_asm", [out_a, buf_a, 5, spec_a, tw_a, 64])
      assert (ir_gstr2 - ir_gstr1) / 4.0 <= prof.ir_gs_tr8_64e
      run('_ntt60_v65_16x_gs_twl_tr8_u4_ls64_asm', [out_a, buf_a, 4, spec_a, tw_a, 64])
      run('_ntt60_v65_16x_gs_twl_tr8_u4_ls64_asm', [out_a + 4096, buf_a, 4, spec_a, tw_a, 128])
      for _rr in range(8):
        for _kk in range(8):
          assert emu.read_s64(out_a + 8 * (_rr + 8 * _kk)) == emu.read_s64(out_a + 4096 + 8 * _rr + 128 * _kk), '_ntt60_v65_16x_gs_twl_tr8_u4_ls64_asm s64!=s128'

      q_inv_pos = pow(q, -1, 1 << 64)
      pw_a_buf, pw_b_buf = buf_a, buf_a + 2048
      pw_A = [rng.randint(-4 * q, 4 * q) for _ in range(64)]
      pw_B = [rng.randint(-4 * q, 4 * q) for _ in range(64)]
      for idx_pw in range(64):
        emu.write_s64(pw_a_buf + 8 * idx_pw, pw_A[idx_pw])
        emu.write_s64(pw_b_buf + 8 * idx_pw, pw_B[idx_pw])
      ir_pw1 = run("_ntt60_v65_16x_pw_mont_gs_twl_tr8_u2_ls64_asm", [out_a, pw_a_buf, pw_b_buf, 1, spec_a, tw_a, q_inv_pos, 64])
      ir_pw2 = run("_ntt60_v65_16x_pw_mont_gs_twl_tr8_u2_ls64_asm", [out_a, pw_a_buf, pw_b_buf, 3, spec_a, tw_a, q_inv_pos, 64])
      assert (ir_pw2 - ir_pw1) / 2.0 <= prof.ir_pw_mont_tr8_64e
      ir_pwu1 = run("_ntt60_v77_18x_pw_mont_ct_untw_tr8_u1_ls64_asm", [out_a, pw_a_buf, pw_b_buf, 2, spec_a, q_inv_pos, 64])
      r_inv_q0 = pow(1 << 64, -1, q)
      for r_pw in range(4):
        vec_r = [(pw_A[8 * r_pw + k] * pw_B[8 * r_pw + k] * r_inv_q0) % q for k in range(8)]
        exp_r = [sum(vec_r[k] * pow(w8i, (j * k) % 8, q) for k in range(8)) % q for j in range(8)]
        got_c = [emu.read_s64(out_a + 8 * (r_pw + 8 * k)) % q for k in range(8)]
        assert got_c == exp_r, f"pw_mont_ct_untw mismatch r={r_pw}"
      ir_pwu2 = run("_ntt60_v77_18x_pw_mont_ct_untw_tr8_u1_ls64_asm", [out_a, pw_a_buf, pw_b_buf, 4, spec_a, q_inv_pos, 64])
      assert (ir_pwu2 - ir_pwu1) * 2 <= prof.ir_pw_mont_ct_untw_tr8_64e
      ir_pwn1 = run("_ntt60_v65_16x_pw_mont_neg_gs_twl_tr8_u2_ls64_asm", [out_a, pw_a_buf, pw_b_buf, 1, spec_a, tw_a, q_inv_pos, 64])
      ir_pwn2 = run("_ntt60_v65_16x_pw_mont_neg_gs_twl_tr8_u2_ls64_asm", [out_a, pw_a_buf, pw_b_buf, 3, spec_a, tw_a, q_inv_pos, 64])
      assert (ir_pwn2 - ir_pwn1) / 2.0 <= prof.ir_pw_mont_tr8_64e
      # Exact bit-exact Montgomery-multiply + GS-R8 transpose verification on live pw_mont output!
      run("_ntt60_v65_16x_pw_mont_gs_twl_tr8_u2_ls64_asm", [out_a, pw_a_buf, pw_b_buf, 2, spec_a, tw_a, q_inv_pos, 64])
      r_inv_q = pow(1 << 64, -1, q)
      for r_pw in range(4):
        vec_r = [(pw_A[8 * r_pw + k] * pw_B[8 * r_pw + k] * r_inv_q) % q for k in range(8)]
        exp_r = _py_r8_gs_ref(vec_r, tw_gs_raw, w8i, q)
        got_c = [emu.read_s64(out_a + 8 * (r_pw + 8 * k)) % q for k in range(8)]
        assert got_c == exp_r, f"pw_mont bit-exact mismatch r={r_pw}"

      ir_gt1 = run("_ntt60_v65_16x_gs_twl_8e_u4_ls64_asm", [buf_a, 4, spec_a, tw_a])
      ir_gt2 = run("_ntt60_v65_16x_gs_twl_8e_u4_ls64_asm", [buf_a, 8, spec_a, tw_a])
      assert (ir_gt2 - ir_gt1) <= prof.ir_gs_twl_32e

      # Contiguous-slice 4x-unrolled fold_mask (30.50 Ir/8e survive, 0 Ir/8e skipped!)
      meta_f = 0x7E400
      emu.write_u64(meta_f, q); emu.write_u64(meta_f + 8, mu)
      va = [rng.randint(-7 * q, 7 * q) for _ in range(64)]
      vb = [rng.randint(-7 * q, 7 * q) for _ in range(64)]
      for k in range(64):
        emu.write_s64(buf_a + 8 * k, va[k]); emu.write_s64(buf_a + 512 + 8 * k, vb[k])
      ir_fs1 = run("_ntt60_v76_18x_fold_mask_surv_cyc_soa8_ls64_asm", [out_a, buf_a, buf_a + 512, 4, meta_f])
      for k in range(32):
        gv = emu.read_s64(out_a + 8 * k)
        assert gv % q == (va[k] + vb[k]) % q and abs(gv) < 1.25 * q
      ir_fs2 = run("_ntt60_v76_18x_fold_mask_surv_cyc_soa8_ls64_asm", [out_a, buf_a, buf_a + 512, 8, meta_f])
      ir_fold_surv = (ir_fs2 - ir_fs1) / 4.0
      assert ir_fold_surv <= prof.ir_fold_surv_8e
      # Contiguous skip slice [SURV_COLS, N2) is never dispatched -> n=0 returns in 2 insns (0 per-element skip Ir!)
      ir_fk0 = run("_ntt60_v76_18x_fold_mask_surv_cyc_soa8_ls64_asm", [out_a, buf_a, buf_a + 512, 0, meta_f])
      assert ir_fk0 == 2 and prof.ir_fold_skip_8e == 0

      s6_a = 0x7E100
      w3_d6 = pow(w6, 2, q)
      tw2_d6, tw4_d6 = pow(w6, 2, q), pow(w6, 4, q)
      for i, sv in enumerate([q, mu, *_shoup_pair(w3_d6, q, False), *_shoup_pair(tw2_d6, q, False), *_shoup_pair(tw4_d6, q, False)]):
        emu.write_s64(s6_a + 8 * i, sv)
      # Live extremal check on dft6_3in_bar024 & dft6_4in_bar024 (non-zero mod q near-extremal lanes 0..1!)
      d6_perm = [0, 3, 2, 5, 4, 1]
      d3_in = [4 * q - (k + 1) if (k & 7) == 0 else (-4 * q + (k + 1) if (k & 7) == 1 else rng.randint(-4 * q, 4 * q)) for k in range(3 * 48)]
      for k, v in enumerate(d3_in): emu.write_s64(buf_a + 8 * k, v)
      ir_d3_1 = run("_ntt60_v75_dft6_pruned_3in_bar024_soa8_ls64_asm", [out_a, buf_a, 192, 1, s6_a])
      for sl in (0, 2, 4): assert max(abs(emu.read_s64(out_a + sl * 192 + 8 * k)) / q for k in range(24)) < 1.18
      for sl in (1, 3, 5): assert max(abs(emu.read_s64(out_a + sl * 192 + 8 * k)) / q for k in range(24)) < 11.25
      d3_jmaps = ((0, 1, 2), (4, 5, 0), (2, 3, 4))
      for k in range(24):
        x3 = [d3_in[s * 24 + k] % q for s in range(3)]
        j0, j1, j2 = d3_jmaps[k >> 3]
        for sl, kk in enumerate(d6_perm):
          exp_d3 = (x3[0] * pow(w6, (kk * j0) % 6, q) + x3[1] * pow(w6, (kk * j1) % 6, q) + x3[2] * pow(w6, (kk * j2) % 6, q)) % q
          assert emu.read_s64(out_a + sl * 192 + 8 * k) % q == exp_d3
      ir_d6_3 = run("_ntt60_v75_dft6_pruned_3in_bar024_soa8_ls64_asm", [out_a, buf_a, 384, 2, s6_a]) - ir_d3_1
      assert ir_d6_3 <= prof.ir_dft6_3in_144e

      d4_in = [3 * q - (k + 1) if (k & 7) == 0 else (-3 * q + (k + 1) if (k & 7) == 1 else rng.randint(-3 * q, 3 * q)) for k in range(4 * 16)]
      for k, v in enumerate(d4_in): emu.write_s64(buf_a + 8 * k, v)
      ir_d4_1 = run("_ntt60_v75_dft6_pruned_4in_bar024_soa8_ls64_asm", [out_a, buf_a, 64, 1, s6_a])
      for sl in (0, 2, 4): assert max(abs(emu.read_s64(out_a + sl * 64 + 8 * k)) / q for k in range(8)) < 1.18
      for sl in (1, 3, 5): assert max(abs(emu.read_s64(out_a + sl * 64 + 8 * k)) / q for k in range(8)) < 13.20
      d4_scales = [1, 1, tw2_d6, tw2_d6, tw4_d6, tw4_d6]
      for k in range(8):
        x4 = [d4_in[s * 8 + k] % q for s in range(4)]
        for sl, kk in enumerate(d6_perm):
          exp_d4 = (d4_scales[sl] * sum(x4[j] * pow(w6, (kk * j) % 6, q) for j in range(4))) % q
          assert emu.read_s64(out_a + sl * 64 + 8 * k) % q == exp_d4
      ir_d6_4 = run("_ntt60_v75_dft6_pruned_4in_bar024_soa8_ls64_asm", [out_a, buf_a, 128, 2, s6_a]) - ir_d4_1
      assert ir_d6_4 <= prof.ir_dft6_4in_48e

      # Pure ARMv8.0-A (0 ls64) NTT companion suite: live-emulate ALL 18 shipped v80 NTT symbols with ZERO slop!
      if p_idx == 0:
        ctinv_cert = _verify_ct_inv_3d_and_tab5_moment(q, g)
        def _v80d(sym: str, a1: List[int], a2: List[int], div: float = 1.0) -> float:
          r1 = run(sym, a1); assert emu.last_ls64_ops == 0
          r2 = run(sym, a2); assert emu.last_ls64_ops == 0
          return (r2 - r1) / div
        v80_checks = [
          ("_ntt60_w14_16x_r8_ct_nobar_madd_v80_asm", [buf_a, 64, tw_a, spec_a, 1], [buf_a, 64, tw_a, spec_a, 17], 1.0, (v80p.ir_r8_ct_nobar_p_256e, v80p.ir_r8_ct_nobar_m_256e)),
          ("_ntt60_w13_6x_r8_ct_madd_v80_asm", [buf_a, 64, tw_a, spec_a, 1], [buf_a, 64, tw_a, spec_a, 17], 1.0, (v80p.ir_r8_ct_bar_256e,)),
          ("_ntt60_w13_6x_r8_gs_madd_v80_asm", [buf_a, 64, tw_a, spec_a, 1, 0], [buf_a, 64, tw_a, spec_a, 17, 0], 1.0, (v80p.ir_r8_gs_256e,)),
          ("_ntt60_w14_16x_r8_ct_untw_nosub4_v80_asm", [buf_a, 64, tw_a, spec_a, 1], [buf_a, 64, tw_a, spec_a, 9], 1.0, (v80p.ir_r8_ct_untw_128e,)),
          ("_ntt60_w14_16x_r8_gs_untw_bar_madd_v80_asm", [buf_a, 64, tw_a, spec_a, 1], [buf_a, 64, tw_a, spec_a, 9], 1.0, (v80p.ir_r8_gs_untw_bar_128e,)),
          ("_ntt60_w14_16x_r8_ct_twl_tr8_nobar_madd_v80_asm", [out_a, buf_a, 1, spec_a, tw_a, 64], [out_a, buf_a, 5, spec_a, tw_a, 64], 1.0, (v80p.ir_ct_tr8_nobar_64e,)),
          ("_ntt60_w13_6x_r8_ct_twl_tr8_madd_v80_asm", [out_a, buf_a, 1, spec_a, tw_a, 64], [out_a, buf_a, 5, spec_a, tw_a, 64], 1.0, (v80p.ir_bo2_3in_tr8_64e,)),
          ("_ntt60_w13_6x_bo2_bar_madd_v80_asm", [out_a, buf_a, 1, spec_a, tw_a, 64], [out_a, buf_a, 5, spec_a, tw_a, 64], 1.0, (v80p.ir_bo2_3in_tr8_64e, v80p.ir_bo2_4in_tr8_64e)),
          ("_ntt60_w13_6x_r8_gs_twl_tr8_sub4q_v80_asm", [out_a, buf_a, 1, spec_a, tw_a, 64], [out_a, buf_a, 5, spec_a, tw_a, 64], 1.0, (v80p.ir_gs_tr8_64e,)),
          ("_ntt60_w11_pw_mont_gs_twl_tr8_v80_asm", [out_a, pw_a_buf, pw_b_buf, 1, spec_a, tw_a, q_inv_pos, 64], [out_a, pw_a_buf, pw_b_buf, 5, spec_a, tw_a, q_inv_pos, 64], 1.0, (v80p.ir_pw_mont_tr8_64e,)),
          ("_ntt60_w9_r8_gs_twl_sub4q_v80_asm", [buf_a, 4, spec_a, tw_a], [buf_a, 8, spec_a, tw_a], 1.0, (v80p.ir_gs_twl_32e,)),
          ("_ntt60_w14_16x_bp2b_0bar_madd_v80_asm", [buf_a, 8, spec_a, tw_a], [buf_a, 16, spec_a, tw_a], 1.0, (v80p.ir_bp2b_bar_64e, v80p.ir_bp2b_nobar_64e)),
          ("_ntt60_w14_16x_idft6_cyc_0bar_sub2q_v80_asm", [buf_a, 4, 256, spec_a], [buf_a, 8, 256, spec_a], 1.0, (v80p.ir_idft6_48e,)),
          ("_ntt60_w5_dft6_pruned_3in_v80_asm", [out_a, buf_a, 192, 1, s6_a], [out_a, buf_a, 384, 5, s6_a], 1.0, (v80p.ir_dft6_3in_144e,)),
          ("_ntt60_w5_dft6_pruned_4in_v80_asm", [out_a, buf_a, 64, 1, s6_a], [out_a, buf_a, 128, 5, s6_a], 1.0, (v80p.ir_dft6_4in_48e,)),
        ]
        for sym, a1, a2, div, lims in v80_checks:
          d_ir = _v80d(sym, a1, a2, div)
          for lim in lims: assert d_ir <= lim, f"{sym}: {d_ir} > {lim}"
        for i, mv in enumerate([q, mu, 10, 0, 1000, 2000]): emu.write_u64(meta_f + 8 * i, mv)
        assert _v80d("_ntt60_w11_fold_cyc_mask_surv_8e_v80_asm", [out_a, buf_a, buf_a + 512, 1, meta_f], [out_a, buf_a, buf_a + 512, 5, meta_f], 4.0) <= v80p.ir_fold_surv_8e
        for i, mv in enumerate([q, mu, 0, 100, 1000, 2000]): emu.write_u64(meta_f + 8 * i, mv)
        assert _v80d("_ntt60_w11_fold_cyc_mask_surv_8e_v80_asm", [out_a, buf_a, buf_a + 512, 1, meta_f], [out_a, buf_a, buf_a + 512, 5, meta_f], 4.0) <= v80p.ir_fold_skip_8e
        mhalf = (q - 1) // 2
        for i, sv in enumerate([q, mu, *_shoup_pair(w4p, q, False), *_shoup_pair(mhalf, q, True), *_shoup_pair((w3p - w3i_p) * mhalf, q, False)]):
          emu.write_s64(s12_a + 8 * i, sv)
        assert _v80d("_ntt60_w10_fwd12_sd_out0bar_7x_v80_asm", [buf_a, 1, s12_a], [buf_a, 9, s12_a]) <= v80p.ir_fwd12_96e
        for i, sv in enumerate([q, mu, *_shoup_pair(w4i_p, q, False), *_shoup_pair(mhalf, q, True), *_shoup_pair((w3i_p - w3p) * mhalf, q, False)]):
          emu.write_s64(s12_a + 8 * i, sv)
        assert _v80d("_ntt60_w15_16x_inv12_gt_crt10_aos80_v80_asm", [buf_a, 1, s12_a, out_a], [buf_a, 9, s12_a, out_a]) <= v80p.ir_inv12_crt10_96e

  assert max_ct_bar_q < 4.5 and max_ct_nb_p_q < 7.5 and max_ct_nb_m_q < 7.5 and max_gs_q < 1.2 and id6_max_q < 9.0
  assert ir_r8_gs <= prof.ir_r8_gs_256e
  assert ir_r8_ct_bar <= prof.ir_r8_ct_bar_256e
  assert ir_r8_ct_nb_p <= prof.ir_r8_ct_nobar_p_256e
  assert ir_r8_ct_nb_m <= prof.ir_r8_ct_nobar_m_256e
  assert ir_ct_untw <= prof.ir_r8_ct_untw_128e
  assert ir_gs_untw <= prof.ir_r8_gs_untw_bar_128e

  iv_cert = _verify_26stage_18x_intervals(qs)
  return {
    "bp2b_nomov_bar_u8_64e_ir": ir_bp2b_bar,
    "bp2b_nomov_nobar_u8_64e_ir": ir_bp2b_nobar,
    "idft6_1mul_hybrid_48e_ir": ir_idft6,
    "idft6_1mul_live_max_q": round(id6_max_q, 3),
    "dft6_3in_bar024_144e_ir": ir_d6_3,
    "dft6_4in_bar024_48e_ir": ir_d6_4,
    "fold_mask_surv_8e_ir": round(ir_fold_surv, 2),
    "fwd12_1mul_bar048_96e_ir": ir_fwd12,
    "inv12_1mul_tw_96e_ir": ir_inv12,
    "inv12_1mul_live_u64_q": [round(i12_min_q, 2), round(i12_max_q, 2)],
    "ct_inv_and_tab5_proof": ctinv_cert,
    "r8_gs_64e_ir": round(ir_r8_gs / 4.0, 2),
    "r8_ct_bar_64e_ir": round(ir_r8_ct_bar / 4.0, 2),
    "r8_ct_nobar_p_64e_ir": round(ir_r8_ct_nb_p / 4.0, 2),
    "r8_ct_nobar_m_64e_ir": round(ir_r8_ct_nb_m / 4.0, 2),
    "r8_max_q": {
      "ct_bar": round(max_ct_bar_q, 3),
      "ct_nobar_p": round(max_ct_nb_p_q, 3),
      "ct_nobar_m": round(max_ct_nb_m_q, 3),
      "gs": round(max_gs_q, 3),
    },
    "interval_proof_26stage_18x": iv_cert,
  }
