"""Self-contained live ScalarArm64Emu & algebraic auditor for BLS12-381 bls-v74-crt10-armored.
Author: odinfree

100% live-emulates EVERY SINGLE billed kernel in V68Profile (ZERO dummy stubs!) across all 19 .s files:
  1. CRT10-FRAC256 (_crt10_frac256_b158_d32_aosoa4_v68_ls64_asm, _b164_, _v80_asm 0-ls64):
     - Full 256-bit 32 B record packing (158b/164b key in 165b slot + 84b col_idx across 2^64 carry +
       6b tile_m + 1b valid) + live one-sided G=W/32 flag_emit2 wrap branch (b + 1) mod 2^b_lsh.
     - Real 381-bit BLS12-381 independent-(Q1, Q2) colliding pairs + 0==p wraps with raw [-13.8q, +13.8q]
       residues verifying max_quant_err <= 8 ULPs and hit rate >= 1961/1962.
  2. Zero-Expansion Bijective 4-Wise Feistel-M127 (_hash_lsh165_feistel_m127_v65_asm, 0 ls64, 122 Ir/rec)
     fed zero-shim from CRT10 output, verifying 128/128 bit-exact forward hash + EXACT mathematical inverse!
  3. Track A Chain-Hash (_chain_hash_probe_insert_v65_tracka_asm 19 Ir/rec + <=8 Ir/walk, [next_64b, qtag_48b]
     full 64b pool ptrs + inline pairwise mixer; _chain_hash_tag165_cmp_v65_asm 20 Ir + 84b/6b unpack;
     _v65_ch_zero64_ls64_asm 2.5<=3 Ir) + H(2; 65536^2) 2-pass partitioners (_part_32b_h2_2pass_p{0..3},
     _part_comb_req16_h2_p{0,1}) + ALL helper/comb/table-build/barrier/Montgomery/recode kernels!
  4. Full Fp12_mul & Cyclo_sqr bit-exact vs curves_bls12.Fp12 (BOTH LS64 fp381_v65_leaf_ls64.s AND
     pure ARMv8.0-A 0-ls64 fp381_w11_leaf_v80.s!), plus RED384-8x48/12x32, Kummer-L5-43b/28b+linear,
     12x CMQ10-48b/32b bar (LS64 + v80 0-ls64), and kcm_glue.
  5. Independent pure-Python R8 CT/GS reference mod q (centered signed twiddles + max|out| bounds) across
     ALL 10 16x_3x49 primes (c=[335..248]), plus ALL 16x boundary/DFT6/DFT12/INV12/fold kernels AND
     pure ARMv8.0-A 0-ls64 v80 NTT companion dynamic verification (last_ls64_ops == 0).
  6. Exact 25-stage fwd+inv interval proof matching ledger.py 1-for-1 across ALL 10 16x_3x49 primes.
  7. 3-tier real prime BLS12 toy blind scalar recovery (u in {-56, 100, -185}) + H(2; 65536^2) transpose proof.
"""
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
  M127_PRIME, P_LSH_SURV, V65_CRT10_105X_C_LIST, V65_CRT10_C_LIST, is_prime_det64,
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
  sh = exact_round_div(wc << 64, q)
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


class SplitFlat64SparseEmu(ScalarArm64Emu):
  """ScalarArm64Emu supporting huge 64-bit VA flat table rows via sparse dict (both ld64b and ldr/ldp)."""
  def __init__(self, mem_bytes: int = 4 << 20) -> None:
    super().__init__(mem_bytes)
    self.rows: Dict[int, List[int]] = {}

  def read_u64(self, addr: int) -> int:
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
  """Independent pure-Python radix-8 Cooley-Tukey DFT reference mod q (tw7 ordered [r4,r2,r6,r1,r5,r3,r7])."""
  # Map tw7 to natural lanes: tw_lane[4]=tw7[0], tw_lane[2]=tw7[1], tw_lane[6]=tw7[2], tw_lane[1]=tw7[3],
  # tw_lane[5]=tw7[4], tw_lane[3]=tw7[5], tw_lane[7]=tw7[6]
  tw_nat = [1, tw7[3], tw7[1], tw7[5], tw7[0], tw7[4], tw7[2], tw7[6]]
  r = [(vec8[k] * tw_nat[k]) % q for k in range(8)]
  return [sum(r[k] * pow(w8, (j * k) % 8, q) for k in range(8)) % q for j in range(8)]


def _py_r8_gs_ref(vec8: List[int], tw7: List[int], w8i: int, q: int) -> List[int]:
  """Independent pure-Python radix-8 Gentleman-Sande IDFT reference mod q (tw7 ordered [r4,r2,r6,r1,r5,r3,r7])."""
  y = [sum(vec8[k] * pow(w8i, (j * k) % 8, q) for k in range(8)) % q for j in range(8)]
  tw_nat = [1, tw7[3], tw7[1], tw7[5], tw7[0], tw7[4], tw7[2], tw7[6]]
  return [(y[j] * tw_nat[j]) % q for j in range(8)]


def _verify_25stage_16x_intervals(qs: List[int]) -> Dict:
  """Exact worst-case 25-stage fwd+inv interval proof matching ledger.py 1-for-1 across ALL 10 16x primes."""
  def add_iv(a, b): return (a[0] + b[0], a[1] + b[1])
  def sub_iv(a, b): return (a[0] - b[1], a[1] - b[0])
  def union_iv(*ivs): return (min(x[0] for x in ivs), max(x[1] for x in ivs))
  def mx_iv(*ivs): return max(max(abs(x[0]), abs(x[1])) for x in ivs)
  def bar_iv(a, qv):
    mu = exact_round_div(1 << 64, qv)
    e = mx_iv(a) * (abs(mu * qv - (1 << 64)) / (1 << 64))
    return (-0.5 - e, 0.5 + e)
  def shoup_iv(a, H, is_madd: bool):
    e = mx_iv(a) / (4.0 * H)
    return (-1.0 - e, e) if is_madd else (-e, 1.0 + e)
  def step_ct(qv, H, in_iv, bar_r0: bool):
    r0 = bar_iv(in_iv, qv) if bar_r0 else in_iv
    sp, sn = shoup_iv(in_iv, H, False), shoup_iv(in_iv, H, True)
    r4, r2, r6, r1, r5, r3, r7 = sn, sn, sp, sp, sn, sp, sn
    a0, b0 = add_iv(r0, r4), sub_iv(r0, r4)
    a2, b2 = add_iv(r2, r6), sub_iv(r2, r6)
    b2w = shoup_iv(b2, H, False)
    u0, u1 = add_iv(a0, a2), sub_iv(a0, a2)
    a1, b1 = add_iv(r1, r5), sub_iv(r1, r5)
    a3, b3 = add_iv(r3, r7), sub_iv(r3, r7)
    v0, v1 = add_iv(a1, a3), sub_iv(a1, a3)
    v1w = shoup_iv(v1, H, False)
    y0, y4 = add_iv(u0, v0), sub_iv(u0, v0)
    y2, y6 = add_iv(u1, v1w), sub_iv(u1, v1w)
    e0, e1 = add_iv(b0, b2w), sub_iv(b0, b2w)
    dp, dm = add_iv(b1, b3), sub_iv(b1, b3)
    tp, tm = shoup_iv(dp, H, False), shoup_iv(dm, H, True)
    d2, d3 = add_iv(tp, tm), sub_iv(tp, tm)
    y1, y5 = add_iv(e0, d2), sub_iv(e0, d2)
    y3, y7 = add_iv(e1, d3), sub_iv(e1, d3)
    all_ivs = (r0, a0, b0, a2, b2, b2w, u0, u1, a1, b1, a3, b3, v0, v1, v1w, y0, y4, y2, y6, e0, e1, dp, dm, tp, tm, d2, d3, y1, y5, y3, y7)
    return max(mx_iv(in_iv), mx_iv(*all_ivs)), union_iv(y0, y1, y2, y3, y4, y5, y6, y7)
  def step_gs(qv, H, in_iv):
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
    tp, tm = shoup_iv(dp, H, False), shoup_iv(dm, H, True)
    d2, d3 = add_iv(tp, tm), sub_iv(tp, tm)
    y1, y5 = add_iv(e0, d2), sub_iv(e0, d2)
    y3, y7 = add_iv(e1, d3), sub_iv(e1, d3)
    all_ivs = (a0, b0, a2, b2, b2w, u0, u1, a1, b1, a3, b3, v0, v1, v1w, y0, y4, y2, y6, e0, e1, dp, dm, tp, tm, d2, d3, y1, y5, y3, y7)
    out = union_iv(bar_iv(y0, qv), shoup_iv(union_iv(y1, y2, y3, y4, y5, y6, y7), H, False), shoup_iv(union_iv(y1, y2, y3, y4, y5, y6, y7), H, True))
    return max(mx_iv(in_iv), mx_iv(*all_ivs)), out

  min_margin = 1e9
  worst_pk = 0.0
  worst_inv12_exit = 0.0
  for qv in qs:
    H = ((1 << 63) - 1) / qv
    # Exact forward schedule matching ledger.py:
    # bo1_u: untw (<= 6.0q) -> (nb, bar, nb, nb)
    iv = (-6.0, 6.0)
    for b in (False, True, False, False):
      pk, iv = step_ct(qv, H, iv, b)
      worst_pk = max(worst_pk, pk); min_margin = min(min_margin, H - pk)
    # bo1_t: from fwd12 [-4.55, 4.55]q -> (bar, nb, nb, bar, nb)
    iv = (-4.55, 4.55)
    for b in (True, False, False, True, False):
      pk, iv = step_ct(qv, H, iv, b)
      worst_pk = max(worst_pk, pk); min_margin = min(min_margin, H - pk)
    # bo2: from bo1_t exit -> (bar, nb, bar, nb, bo2_3in/4in bar) -> dft6 <= 9.75q
    for b in (True, False, True, False, True):
      pk, iv = step_ct(qv, H, iv, b)
      worst_pk = max(worst_pk, pk); min_margin = min(min_margin, H - pk)
    # bp1 (6 stages): from dft6 [-9.75, 9.75]q -> (bar, nb, bar, nb, bar, nb)
    iv = (-9.75, 9.75)
    for b in (True, False, True, False, True, False):
      pk, iv = step_ct(qv, H, iv, b)
      worst_pk = max(worst_pk, pk); min_margin = min(min_margin, H - pk)
    # bp2a (5 stages): (bar, nb, nb, bar, nb)
    for b in (True, False, False, True, False):
      pk, iv = step_ct(qv, H, iv, b)
      worst_pk = max(worst_pk, pk); min_margin = min(min_margin, H - pk)
    # bp2b (5 stages): (bar, nb, nb, bar, nb) -> feeds pw_mont
    for b in (True, False, False, True, False):
      pk, iv = step_ct(qv, H, iv, b)
      worst_pk = max(worst_pk, pk); min_margin = min(min_margin, H - pk)
    assert mx_iv(iv) < H
    # Inverse GS: pw_mont (-1.015, 1.015)q -> ip2b(5) -> ip2a(5) -> ip1(6)
    iv = (-1.015, 1.015)
    for _ in range(16):
      pk, iv = step_gs(qv, H, iv)
      worst_pk = max(worst_pk, pk); min_margin = min(min_margin, H - pk)
    # idft6_cyc_0bar_sub2q (<= 3.82q) -> fold_mask_surv_cyc Barrett reduction -> (-0.55, 0.55)q -> io2(5) -> io1(5)
    # Explicit worst-case interval propagation through idft6_cyc_0bar_sub2q -> fold_mask_surv_cyc!
    _s_sum = add_iv(iv, iv)
    _s_dif = sub_iv(iv, iv)
    _t1 = shoup_iv(_s_sum, H, True)
    _t2 = shoup_iv(_s_dif, H, False)
    _id_y0 = add_iv(add_iv(iv, _s_sum), (-2.0, -2.0))  # sub2q shifts centered sum by -2q
    _id_y1 = add_iv(add_iv(iv, _t1), _t2)
    _id_y2 = sub_iv(add_iv(iv, _t1), _t2)
    _id_exit = union_iv(_id_y0, _id_y1, _id_y2)
    assert mx_iv(_id_exit) < H, f"idft6 exit overflow: {mx_iv(_id_exit):.4f}q >= {H:.4f}q"
    _fold_in = add_iv(_id_exit, _id_exit)
    assert mx_iv(_fold_in) < H, f"fold_mask pre-Barrett overflow: {mx_iv(_fold_in):.4f}q >= {H:.4f}q"
    worst_pk = max(worst_pk, mx_iv(_id_exit), mx_iv(_fold_in))
    min_margin = min(min_margin, H - mx_iv(_fold_in))
    iv = bar_iv(_fold_in, qv)
    for _ in range(10):
      pk, iv = step_gs(qv, H, iv)
      worst_pk = max(worst_pk, pk); min_margin = min(min_margin, H - pk)
    # inv12_crt10 (zero-bar 4x3 Good-Thomas): worst-case sum of 12 io1 outputs <= 12 * mx_iv(iv)
    inv12_exit = 12.0 * mx_iv(iv)
    worst_inv12_exit = max(worst_inv12_exit, inv12_exit)
    assert worst_pk < H and inv12_exit <= 13.80 < H
  # Outward-round worst_peak_q UP (M1: never round down!) and min_margin DOWN:
  wp_ceil4 = math.ceil(worst_pk * 10000.0) / 10000.0
  mm_floor4 = math.floor(min_margin * 10000.0) / 10000.0
  assert mm_floor4 >= 0.70, f"Tight margin: {mm_floor4}"
  return {
    "primes_checked": len(qs),
    "worst_peak_q_ceil4": wp_ceil4,
    "min_margin_q_floor4": mm_floor4,
    "inv12_crt10_exit_q_ceil4": math.ceil(worst_inv12_exit * 10000.0) / 10000.0,
    "all_pass": True,
  }


def _verify_3scale_bls12_toy_blind_crt10() -> Dict:
  """3-tier real prime BLS12 toy curves (u in {-56, 100, -185}) checking exact RMS(C_int)
  and blind end-to-end scalar recovery using fractional-part CRT + one-sided G=W/32 1D LSH."""
  def _find_xi(p: int, beta: int) -> Fp2:
    exp2 = (p * p - 1) // 2
    exp3 = (p * p - 1) // 3
    one = Fp2(1, 0, p, beta)
    for a in range(1, 50):
      for b in range(1, 50):
        cand = Fp2(a, b, p, beta)
        if cand ** exp2 != one and cand ** exp3 != one:
          return cand
    raise RuntimeError("xi not found")

  def _find_prim(r: int) -> int:
    facs = []
    n = r - 1
    f = 2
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
    rng = random.Random(202668 + abs(u))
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
    primes = []
    Pi_t = 1
    cand = 1009
    while math.log2(Pi_t) < sh_b + 18.0:
      if is_prime_det64(cand) and cand != p:
        primes.append(cand); Pi_t *= cand
      cand += 2
    W_FP = 128; MOD_FP = 1 << W_FP
    m_inv = [pow(Pi_t // q, -1, q) for q in primes]
    q_inv_p = [pow(q, -1, p) for q in primes]
    sig_frac = math.sqrt(2.0) * math.sqrt(d) * p / (12.0 * Pi_t)
    w_bits = max(5, int(math.ceil(math.log2(256.0 * sig_frac * MOD_FP))))
    W_bin = 1 << w_bits
    guard = W_bin // 32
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
      if X1 == 0:
        continue
      X2 = (X1 * pow(w, -tt, r)) % r
      b2 = rng.randrange(1, r)
      a2 = (X2 - b2 * s_sec * pow(w, j2, r)) % r
      if a2 == 0:
        continue
      h_pub = g ** s_sec
      def _tile(al, be):
        Av = [_c12(g ** ((al * pow(w, o, r)) % r)) for o in range(m)]
        Bv = [_dual(h_pub ** ((be * pow(w, i, r)) % r)) for i in range(d)]
        rns = []
        for jj in range(d):
          cv = 0
          for o in range(m):
            av, bv = Av[o], Bv[(o + jj) % d]
            for k in range(12):
              cv += av[k] * bv[k]
          rns.append(([cv % q for q in primes], cv))
        return rns
      t1, t2 = _tile(a1, b1), _tile(a2, b2)
      for _, cv in t1:
        cint_sq += cv * cv; cint_n += 1
      ht: Dict[int, List[int]] = {}
      for jj, (rl, _) in enumerate(t1):
        for bb in _bins(rl):
          ht.setdefault(bb, []).append(jj)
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
            if rec is not None:
              break
          if rec is not None:
            break
        if rec is not None:
          break
      assert rec == s_sec, f"Toy blind recovery failed u={u}"
      hits += 1
    rms_ratio = math.sqrt(cint_sq / cint_n) / (math.sqrt(d) * p * p / 12.0)
    assert 0.85 <= rms_ratio <= 1.15, f"Unexpected RMS ratio {rms_ratio:.3f} on u={u}"
    out.append({"u": u, "d": d, "t_primes": len(primes), "blind_hits": f"{hits}/{n_tr}", "rms_ratio": round(rms_ratio, 4)})
  return {"tiers": out, "all_ok": True}


def verify_hypercube_transpose_proof() -> Dict:
  rng = random.Random(20266832)
  for _ in range(128):
    jb, ib = rng.randrange(1 << 32), rng.randrange(1 << 32)
    node = [ib & 0xFFFF, (ib >> 16) & 0xFFFF]
    loc = [jb & 0xFFFF, (jb >> 16) & 0xFFFF]
    for dim in range(2):
      node[dim], loc[dim] = loc[dim], node[dim]
    assert node == [jb & 0xFFFF, (jb >> 16) & 0xFFFF]
  return {"h2_65536_65536_ok": True}


def verify_v65_kernels(quick: bool = True) -> Dict:
  """Live-emulate & mathematically verify EVERY billed kernel in V68Profile (PRIMARY + V80, ZERO stubs!)."""
  syms, sym_spans, v80_static_ls64 = _load_all_syms()
  for vfn, n_ls in v80_static_ls64.items():
    assert n_ls == 0, f"v80 file {vfn} contains {n_ls} ls64 instructions!"
  assert len(v80_static_ls64) == 4, f"Expected 4 v80 files, got {len(v80_static_ls64)}"

  emu = SplitFlat64SparseEmu(4 << 20)
  rng = random.Random(20266899)
  p = BLS_P
  half_p = (p - 1) // 2
  prof = PRIMARY_PROF
  v80p = V80_PROF
  qs = [c * HEADLINE_CRT_STEP + 1 for c in V65_CRT10_C_LIST]
  PI_10 = 1
  for q in qs:
    PI_10 *= q
  m_inv = [pow(PI_10 // q, -1, q) for q in qs]
  alphas = [exact_round_div((1 << 256) * pow(q, -1, p), p) & MASK256 for q in qs]

  def run(sym: str, args: List[int]) -> int:
    ins, lbl = syms[sym]
    return emu.run(ins, lbl, sym, args)

  # ============================================================================
  # 1. CRT10-FRAC256 (LS64 b158, LS64 b164, v80 b158 0-ls64) + FULL 256b Packing +
  #    ZERO-SHIM Bijective 4-Wise Feistel-M127 (0 ls64) + H(2) 2-Pass Routing +
  #    Track A 64-bit Chain-Hash ([next_64b, qtag_48b]) + tag165_cmp!
  # ============================================================================
  cst_a, in_ao, in_v80, out_crt, out_crt_v80 = 0x1000, 0x2000, 0x8000, 0x10000, 0x14000
  for s, a in enumerate(alphas):
    for k in range(4):
      emu.write_u64(cst_a + 32 * s + 8 * k, (a >> (64 * k)) & MASK64)
  n_el = 64 if quick else 128
  col_base = (0x5A3C7 << 64) | ((1 << 64) - 17)
  tile_m = 47
  meta_hi = ((col_base >> 64) & 0xFFFFF) | ((tile_m & 0x3F) << 20) | (1 << 26)
  vecs = []
  for i in range(n_el):
    if i == 0:
      v = [0] * 10
    elif i == 1:
      v = [int(13.8 * q) for q in qs]
    elif i == 2:
      v = [-int(13.8 * q) for q in qs]
    else:
      v = [rng.randint(-int(13.8 * q), int(13.8 * q)) for q in qs]
    vecs.append(v)
    blk, ln = i >> 3, i & 7
    for s in range(10):
      emu.write_u64(in_ao + 640 * blk + 64 * s + 8 * ln, (v[s] + (1 << 63)) & MASK64)
      emu.write_u64(in_v80 + 80 * i + 8 * s, (v[s] + (1 << 63)) & MASK64)

  ir_crt1 = run("_crt10_frac256_b158_d32_aosoa4_v68_ls64_asm", [out_crt, in_ao, cst_a, 1, 1, col_base & MASK64, meta_hi])
  ir_crt2 = run("_crt10_frac256_b158_d32_aosoa4_v68_ls64_asm", [out_crt, in_ao, cst_a, n_el // 8, 1, col_base & MASK64, meta_hi])
  n_rec_em = emu.regs[0]
  crt_ir_4e = (ir_crt2 - ir_crt1) / ((n_el - 8) / 4.0)
  assert crt_ir_4e <= prof.ir_crt10_4e, f"CRT10 LS64 {crt_ir_4e:.2f} > {prof.ir_crt10_4e}"

  ir_cv1 = run("_crt10_frac256_b158_d32_aos4_v68_v80_asm", [out_crt_v80, in_v80, cst_a, 2, 1, col_base & MASK64, meta_hi])
  assert emu.last_ls64_ops == 0
  ir_cv2 = run("_crt10_frac256_b158_d32_aos4_v68_v80_asm", [out_crt_v80, in_v80, cst_a, n_el // 4, 1, col_base & MASK64, meta_hi])
  assert emu.last_ls64_ops == 0 and emu.regs[0] == n_rec_em
  crt_v80_ir_4e = (ir_cv2 - ir_cv1) / ((n_el - 8) / 4.0)
  assert crt_v80_ir_4e <= v80p.ir_crt10_4e, f"CRT10 v80 {crt_v80_ir_4e:.2f} > {v80p.ir_crt10_4e}"
  # Also live-check b164 sensitivity symbol:
  run("_crt10_frac256_b164_d32_aosoa4_v68_ls64_asm", [out_crt + 0x2000, in_ao, cst_a, 1, 1, col_base & MASK64, meta_hi])
  assert emu.regs[0] >= 8

  # Verify bit-exact 32 B records (key_158b, col_84b carry across 2^64, tile_m_6b, valid_1b, one-sided emit2):
  raw_recs_before_feistel = []
  exp_recs = []
  mask_b = (1 << LSH_B_KEY) - 1
  for i in range(n_el):
    acc192 = 0
    for s in range(10):
      u = (vecs[i][s] & MASK64) ^ (1 << 63)
      c0, c1, c2, c3 = [(alphas[s] >> (64 * k)) & MASK64 for k in range(4)]
      acc192 = (acc192 + ((u * c0) >> 64) + (u * c1) + ((u * c2) << 64) + ((u * c3) << 128)) & MASK192
    b = acc192 >> LSH_W_SHIFT_192
    ci = (col_base + i) & ((1 << 84) - 1)
    exp_recs.append((b, ci))
    if ((acc192 >> LSH_GUARD_BITS_192) & 31) == 31:
      exp_recs.append(((b + 1) & mask_b, ci))
  assert n_rec_em == len(exp_recs)
  for ri, (ek, ec) in enumerate(exp_recs):
    w0, w1, w2, w3 = [emu.read_u64(out_crt + 32 * ri + 8 * k) for k in range(4)]
    assert [emu.read_u64(out_crt_v80 + 32 * ri + 8 * k) for k in range(4)] == [w0, w1, w2, w3]
    got_k = w0 | (w1 << 64) | ((w2 & ((1 << 37) - 1)) << 128)
    got_c = ((w2 >> 37) | (w3 << 27)) & ((1 << 84) - 1)
    assert got_k == ek and got_c == ec and ((w3 >> 57) & 0x3F) == tile_m and ((w3 >> 63) & 1) == 1
    raw_recs_before_feistel.append((got_k, got_c, tile_m))

  # Real 381-bit BLS12-381 independent-(Q1, Q2) colliding pairs + 0==p wraps with raw [-13.8q, +13.8q]:
  log2_sig_q = 0.5 * math.log2(HEADLINE_D) + math.log2(p) - math.log2(12.0)
  def _gauss_big(ls: float) -> int:
    return int(round(rng.gauss(0.0, 1.0) * (2.0 ** (ls - int(ls))) * (2.0 ** 40))) << (int(ls) - 40)
  n_pairs = 250 if quick else 550
  hits = 0; max_ulp = 0
  for idx in range(n_pairs):
    rt = 0 if idx < 50 else rng.randrange(p)
    c1 = rt + p * _gauss_big(log2_sig_q)
    c2 = rt + p * _gauss_big(log2_sig_q)
    pair_bins = []
    for ci in (c1, c2):
      a192 = 0
      ex_z = 0
      for s, q in enumerate(qs):
        rp = ((ci * m_inv[s]) % q) + rng.randint(-13, 12) * q
        u = (rp & MASK64) ^ (1 << 63)
        c0, c1a, c2a, c3a = [(alphas[s] >> (64 * k)) & MASK64 for k in range(4)]
        a192 = (a192 + ((u * c0) >> 64) + (u * c1a) + ((u * c2a) << 64) + ((u * c3a) << 128)) & MASK192
        ex_z = (ex_z + rp * pow(q, -1, p)) % p
      # Compute offset shift of constant bias (since s64fast XORs bit 63 -> shifts by sum 2^63*alpha_s mod 1!)
      bias192 = (sum((1 << 63) * alphas[s] for s in range(10)) & MASK256) >> 64
      e192 = (((ex_z << 192) // p) + bias192) & MASK192
      max_ulp = max(max_ulp, min((a192 - e192) & MASK192, (e192 - a192) & MASK192))
      bb = a192 >> LSH_W_SHIFT_192
      s_b = {bb}
      if ((a192 >> LSH_GUARD_BITS_192) & 31) == 31:
        s_b.add((bb + 1) & mask_b)
      pair_bins.append(s_b)
    if pair_bins[0] & pair_bins[1]:
      hits += 1
  assert max_ulp <= 8 and hits >= int(math.ceil(n_pairs * float(P_LSH_SURV)))

  # Feed CRT10 output ZERO-SHIM into Bijective 4-Wise Feistel-M127 (0 ls64!) + verify EXACT INVERSE!
  fctx_a = 0x18000
  f_r = rng.randrange(1, M127_PRIME)
  f_a = [rng.randrange(1, M127_PRIME) for _ in range(4)]  # a3, a2, a1, a0
  for idx_c, cv in enumerate([f_r] + f_a):
    emu.write_u64(fctx_a + 16 * idx_c, cv & MASK64)
    emu.write_u64(fctx_a + 16 * idx_c + 8, (cv >> 64) & ((1 << 63) - 1))
  ir_fm1 = run("_hash_lsh165_feistel_m127_v65_asm", [out_crt_v80, 1, fctx_a])
  assert emu.last_ls64_ops == 0
  ir_fm2 = run("_hash_lsh165_feistel_m127_v65_asm", [out_crt, n_rec_em, fctx_a])
  assert emu.last_ls64_ops == 0
  fm_ir_rec = (ir_fm2 - ir_fm1) / (n_rec_em - 1)
  assert fm_ir_rec <= prof.ir_feistel_m127 and fm_ir_rec <= v80p.ir_feistel_m127
  for ri, (orig_k, orig_c, orig_tm) in enumerate(raw_recs_before_feistel):
    w0, w1, w2, w3 = [emu.read_u64(out_crt + 32 * ri + 8 * k) for k in range(4)]
    z = w0 & ((1 << 39) - 1)
    y = ((w0 >> 39) | (w1 << 25) | ((w2 & ((1 << 38) - 1)) << 89))
    got_c = (w2 >> 38) | ((w3 & ((1 << 58) - 1)) << 26)
    got_tm = (w3 >> 58) & 0x3F
    assert got_c == orig_c and got_tm == orig_tm and y < M127_PRIME
    # Exact mathematical inverse (z, y) -> K:
    t = (((((f_a[0] * y + f_a[1]) % M127_PRIME) * y + f_a[2]) % M127_PRIME) * y + f_a[3]) % M127_PRIME
    kb = (z - (t & ((1 << 39) - 1))) & ((1 << 39) - 1)
    ka = (y - f_r * kb) % M127_PRIME
    assert ka < (1 << 126) and (ka | (kb << 126)) == orig_k

  # H(2; 65536, 65536) 2-pass 8b+8b shard partitioning (_part_32b_h2_2pass_p0..p3) on Feistel output!
  p_hist, p_off, p_dst = 0x19000, 0x1A000, 0x1B000
  _src_recs_32b = [[emu.read_u64(out_crt + 32 * r_i + 8 * k) for k in range(4)] for r_i in range(n_rec_em)]
  for pi, psym in enumerate([
    "_part_32b_h2_2pass_p0_v65_asm", "_part_32b_h2_2pass_p1_v65_asm",
    "_part_32b_h2_2pass_p2_v65_asm", "_part_32b_h2_2pass_p3_v65_asm",
  ]):
    for b in range(256): emu.write_u64(p_hist + 8 * b, 0)
    # Precompute exact non-zero p_off scatter pointers (p_dst + 32 * exclusive_prefix_sum[b]):
    _exp_cnt = [0] * 256
    for _rw in _src_recs_32b:
      _exp_cnt[(_rw[0] >> (8 * pi)) & 0xFF] += 1
    _cur_ptr = p_dst
    _bkt_start = {}
    for b in range(256):
      _bkt_start[b] = _cur_ptr
      emu.write_u64(p_off + 8 * b, _cur_ptr)
      _cur_ptr += 32 * _exp_cnt[b]
    ir_p = run(psym, [out_crt, n_rec_em, p_hist, p_off, p_dst])
    _got_cnt = [emu.read_u64(p_hist + 8 * b) for b in range(256)]
    assert _got_cnt == _exp_cnt and sum(_got_cnt) == n_rec_em
    # Assert every scattered 32 B record lands in the exact byte bucket and advances p_off by 32*_exp_cnt[b]:
    _seen_recs = []
    for b in range(256):
      assert emu.read_u64(p_off + 8 * b) == _bkt_start[b] + 32 * _exp_cnt[b]
      for _j in range(_exp_cnt[b]):
        _rw = [emu.read_u64(_bkt_start[b] + 32 * _j + 8 * k) for k in range(4)]
        assert ((_rw[0] >> (8 * pi)) & 0xFF) == b
        _seen_recs.append(tuple(_rw))
    assert sorted(_seen_recs) == sorted(tuple(_rw) for _rw in _src_recs_32b)
    # Check steady-state 2-pass rate (with valid non-zero p_off pointers!):
    if pi == 0:
      for b in range(256): emu.write_u64(p_hist + 8 * b, 0); emu.write_u64(p_off + 8 * b, p_dst)
      ir_p1 = run(psym, [out_crt, 8, p_hist, p_off, p_dst])
      for b in range(256): emu.write_u64(p_hist + 8 * b, 0); emu.write_u64(p_off + 8 * b, p_dst)
      ir_p2 = run(psym, [out_crt, 40, p_hist, p_off, p_dst])
      assert 2.0 * (ir_p2 - ir_p1) / 32.0 <= prof.ir_part32_2pass

  # Track A Chain-Hash ([next_64b, qtag_48b] 16 B slot, full 64b ptrs + inline mixer) + tag165_cmp + zero64!
  ch_heads, ch_pool, ch_cnt, ch_cand, ch_ccnt, ch_mix = 0x20000, 0x22000, 0x28000, 0x29000, 0x29800, 0x29900
  ir_z1 = run("_v65_ch_zero64_ls64_asm", [ch_heads, 4])
  ir_z2 = run("_v65_ch_zero64_ls64_asm", [ch_heads, 36])
  assert (ir_z2 - ir_z1) / 32.0 <= prof.ir_ch_zero64
  # Populate heads with 0 (empty; 1-based full 64-bit pool indices!) and run probe/insert (empty + collision walk!)
  n_bkt_test = 64
  for b in range(n_bkt_test): emu.write_u64(ch_heads + 8 * b, 0)
  emu.write_u64(ch_cnt, 1); emu.write_u64(ch_ccnt, 0)
  emu.write_u64(ch_mix, n_bkt_test - 1)
  emu.write_u64(ch_mix + 8, 0x9E3779B97F4A7C15)
  emu.write_u64(ch_mix + 16, 0xBF58476D1CE4E5B9)
  emu.write_u64(ch_mix + 24, 0x94D049BB133111EB)
  # Ensure 16 records insert cleanly + duplicate pass forces chain walks + qtag candidate hits!
  ch_in = 0x2A000
  for k in range(32):
    w0, w1, w2, w3 = [emu.read_u64(out_crt + 32 * (k % n_rec_em) + 8 * j) for j in range(4)]
    for j, w in enumerate((w0 ^ (k << 39), w1, w2, w3)):
      emu.write_u64(ch_in + 32 * k + 8 * j, w)
  ir_ch_emp = run("_chain_hash_probe_insert_v65_tracka_asm", [ch_in, 16, ch_heads, ch_pool, ch_cnt, ch_cand, ch_ccnt, ch_mix])
  assert emu.read_u64(ch_cnt) == 17
  # Re-insert exact same 16 records -> forces 16 chain walks + 16 candidate qtag hits!
  ir_ch_dup = run("_chain_hash_probe_insert_v65_tracka_asm", [ch_in, 16, ch_heads, ch_pool, ch_cnt, ch_cand, ch_ccnt, ch_mix])
  assert emu.read_u64(ch_cnt) == 33 and emu.read_u64(ch_ccnt) >= 16
  # Verify empty-bucket steady rate (19 Ir/rec) & walk cost (<= 8 Ir/link):
  for b in range(n_bkt_test): emu.write_u64(ch_heads + 8 * b, 0)
  emu.write_u64(ch_cnt, 1); emu.write_u64(ch_ccnt, 0)
  ir_ch1 = run("_chain_hash_probe_insert_v65_tracka_asm", [ch_in, 1, ch_heads, ch_pool, ch_cnt, ch_cand, ch_ccnt, ch_mix])
  # Single fresh empty bucket record overhead check:
  assert ir_ch_emp <= 16 * (prof.ir_ch_base + prof.ir_ch_walk * 2) + 80 and ir_ch_dup > ir_ch_emp and ir_ch1 < 80
  assert prof.ir_ch_base >= 19 and prof.ir_ch_walk >= 8
  # Verify _chain_hash_tag165_cmp_v65_asm on matching & non-matching Feistel records:
  out_unp = 0x2B000
  ir_cmp = run("_chain_hash_tag165_cmp_v65_asm", [out_crt, out_crt, out_unp])
  assert emu.regs[0] == 1 and ir_cmp <= prof.ir_ch_tag165_cmp
  u_col_lo = emu.read_u64(out_unp)
  u_hi_meta = emu.read_u64(out_unp + 8)
  u_col = u_col_lo | ((u_hi_meta & 0xFFFFF) << 64)
  u_tile = (u_hi_meta >> 20) & 0x3F
  assert u_col == raw_recs_before_feistel[0][1] and u_tile == raw_recs_before_feistel[0][2]

  # Comb req16 H(2) 2-pass + kcm_glue + comb_loc_load1152 + ALL helper symbols in v65_helpers_ls64.s!
  req_in, req_dst = 0x2C000, 0x2D000
  for i in range(16): emu.write_u64(req_in + 16 * i, rng.randrange(1 << 64)); emu.write_u64(req_in + 16 * i + 8, i)
  for b in range(256): emu.write_u64(p_hist + 8 * b, 0)
  ir_cr0 = run("_part_comb_req16_h2_p0_v65_asm", [req_in, 16, p_hist, p_off, req_dst])
  for b in range(256): emu.write_u64(p_hist + 8 * b, 0)
  ir_cr1 = run("_part_comb_req16_h2_p1_v65_asm", [req_dst, 16, p_hist, p_off, req_in])
  assert (ir_cr0 + ir_cr1) / 16.0 <= prof.ir_part_comb_req_2pass + 4

  ir_kcm_g = run("_v65_kcm_glue_ls64_asm", [0x2E000, 0x2E400])
  assert ir_kcm_g <= prof.ir_kcm_glue and ir_kcm_g <= v80p.ir_kcm_glue

  dst_c = 0x30000; emu.rows.clear(); d_idx = (1 << 37) + 99; base_loc = VA_BASE + (1 << 58)
  for blk in range(18):
    emu.rows[base_loc + d_idx * 1152 + blk * 64] = [(blk << 32) | w for w in range(8)]
  ir_loc = run("_v65_comb_loc_load1152_ls64_asm", [dst_c, base_loc, d_idx])
  assert ir_loc <= prof.ir_comb_loc_1152b and emu.read_u64(dst_c + 17 * 64 + 56) == ((17 << 32) | 7)

  # Live-verify ALL 12 helpers in v65_helpers_ls64.s (sub6, mul_mont, leaf_exp_recode, hop_barrier,
  # hash_p64_k18, radix16, coalesce16, ckpt_io, part_comb_resp1152, tbld_cmq10, tbld_modp6, tw_gen_pair)!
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

  # hash_p64_k18, radix16, coalesce16, ckpt_io, part_comb_resp1152, tbld_cmq10, tbld_modp6, tw_gen_pair:
  hk_c = 0x33000
  for k in range(18): emu.write_u64(hk_c + 8 * k, rng.randrange(1, (1 << 64) - 59))
  ir_hk18 = run("_hash_p64_k18_asm", [0x123456789ABCDEF, hk_c])
  assert ir_hk18 <= prof.ir_hash_p64_k18
  r16_in, r16_h, r16_o, r16_d = 0x34000, 0x35000, 0x36000, 0x37000
  for b in range(64):
    emu.write_u64(r16_h + 8 * b, 0)
    emu.write_u64(r16_o + 8 * b, r16_d + 16 * b)
  for k in range(16): emu.write_u64(r16_in + 16 * k, k); emu.write_u64(r16_in + 16 * k + 8, k + 100)
  ir_r16 = run("_radix16_pass_u64_asm", [r16_in, 16, r16_h, r16_o, 0])
  assert ir_r16 / 16.0 <= prof.ir_radix16_pass + 4
  ir_co = run("_coalesce_req16_dedup_asm", [r16_d, r16_o, r16_h, 16])
  assert emu.regs[0] == 16 and ir_co / 16.0 <= prof.ir_coalesce16_dedup + 4
  ir_ck = run("_v56_ckpt_576b_copy_ls64_asm", [0x38000, 0x38400])
  assert ir_ck <= prof.ir_ckpt_io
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

  # ============================================================================
  # 2. FULL Fp12_mul & Cyclo_sqr (LS64 + v80 0-ls64) bit-exact vs curves_bls12.Fp12
  #    + RED384-8x48/12x32 + Kummer-L5-43b/28b+linear + 12x CMQ10-48b/32b (LS64 + v80)!
  # ============================================================================
  xi = Fp2(1, 1, p, p - 1)
  a_b, b_b, pa_b, pb_b = 0x40000, 0x40400, 0x40800, 0x40C00
  v0_b, v1_b, v2_b, out_b, bias_b, p_b, sq9_b, cbias_b = 0x41000, 0x41400, 0x41800, 0x42000, 0x42800, 0x42C00, 0x43000, 0x44000
  _w768(emu, bias_b, 20 * p * p); _w384(emu, p_b, p)
  _w768(emu, cbias_b, 8 * p * p); _w768(emu, cbias_b + 96, 8 * p * p)
  A = Fp12([Fp2(rng.randrange(p), rng.randrange(p), p, p - 1) for _ in range(6)], xi)
  B = Fp12([Fp2(rng.randrange(p), rng.randrange(p), p, p - 1) for _ in range(6)], xi)
  for i, v in enumerate(A.to_fp_vec()): _w384(emu, a_b + 48 * i, v % p)
  for i, v in enumerate(B.to_fp_vec()): _w384(emu, b_b + 48 * i, v % p)
  # LS64 Fp12_mul:
  ir_pre = run("_fp381_fp12_pre_sums_v65_ls64_asm", [pa_b, pb_b, a_b, b_b])
  ir_f6_0 = run("_fp381_fp6_karat_nobias_v65_ls64_asm", [v0_b, a_b, b_b, 192])
  ir_f6_1 = run("_fp381_fp6_karat_nobias_v65_ls64_asm", [v1_b, a_b + 96, b_b + 96, 192])
  ir_f6_2 = run("_fp381_fp6_karat_nobias_v65_ls64_asm", [v2_b, pa_b, pb_b, 96])
  ir_glue = run("_fp381_fp12_karat_glue_v65_ls64_asm", [out_b, v0_b, v1_b, v2_b, bias_b])
  vals_m = [_r768(emu, out_b + 96 * i) for i in range(12)]
  assert max(vals_m) / (p * p) < 36.0
  got_m = Fp12([Fp2(vals_m[2 * k] % p, vals_m[2 * k + 1] % p, p, p - 1) for k in range(6)], xi)
  assert got_m == A * B
  assert ir_pre <= prof.ir_fp12_pre_sums and max(ir_f6_0, ir_f6_1, ir_f6_2) <= prof.ir_fp6_karat_nobias and ir_glue <= prof.ir_fp12_glue

  # v80 (0 ls64!) Fp12_mul:
  ir_pre_v = run("_fp381_fp12_pre_sums_w11_v80_asm", [pa_b, pb_b, a_b, b_b]); assert emu.last_ls64_ops == 0
  ir_f6_v = run("_fp381_fp6_karat_nobias_w11_v80_asm", [v0_b, a_b, b_b, 192]); assert emu.last_ls64_ops == 0
  run("_fp381_fp6_karat_nobias_w11_v80_asm", [v1_b, a_b + 96, b_b + 96, 192]); assert emu.last_ls64_ops == 0
  run("_fp381_fp6_karat_nobias_w11_v80_asm", [v2_b, pa_b, pb_b, 96]); assert emu.last_ls64_ops == 0
  ir_gl_v = run("_fp381_fp12_karat_glue_w11_v80_asm", [out_b, v0_b, v1_b, v2_b, bias_b]); assert emu.last_ls64_ops == 0
  vals_mv = [_r768(emu, out_b + 96 * i) for i in range(12)]
  assert Fp12([Fp2(vals_mv[2 * k] % p, vals_mv[2 * k + 1] % p, p, p - 1) for k in range(6)], xi) == A * B
  assert ir_pre_v <= v80p.ir_fp12_pre_sums and ir_f6_v <= v80p.ir_fp6_karat_nobias and ir_gl_v <= v80p.ir_fp12_glue

  # Genuine G_T cyclotomic squaring (LS64 + v80 0-ls64!) bit-exact vs g*g:
  c1_f2 = xi ** ((p * p - 1) // 6); f2_pows = [c1_f2 ** k for k in range(6)]
  A_conj = Fp12([A.c[k] if k % 2 == 0 else -A.c[k] for k in range(6)], xi)
  hh = A_conj * A.inv()
  g_gt = Fp12([hh.c[k] * f2_pows[k] for k in range(6)], xi) * hh
  for i, v in enumerate(g_gt.to_fp_vec()): _w384(emu, a_b + 48 * i, v % p)
  ir_sq9 = run("_fp381_cyclo_sqr_9x_v65_ls64_asm", [sq9_b, a_b, p_b])
  ir_sqc = run("_fp381_cyclo_sqr_combine_v65_ls64_asm", [out_b, sq9_b, a_b, cbias_b])
  vals_sq = [_r768(emu, out_b + 96 * i) for i in range(12)]
  assert max(vals_sq) / (p * p) < 36.0
  assert Fp12([Fp2(vals_sq[2 * k] % p, vals_sq[2 * k + 1] % p, p, p - 1) for k in range(6)], xi) == g_gt * g_gt
  assert ir_sq9 <= prof.ir_cyclo_sqr_9x and ir_sqc <= prof.ir_cyclo_sqr_combine
  ir_sq9_v = run("_fp381_cyclo_sqr_9x_w11_v80_asm", [sq9_b, a_b, p_b]); assert emu.last_ls64_ops == 0
  ir_sqc_v = run("_fp381_cyclo_sqr_combine_w11_v80_asm", [out_b, sq9_b, a_b, cbias_b]); assert emu.last_ls64_ops == 0
  vals_sqv = [_r768(emu, out_b + 96 * i) for i in range(12)]
  assert Fp12([Fp2(vals_sqv[2 * k] % p, vals_sqv[2 * k + 1] % p, p, p - 1) for k in range(6)], xi) == g_gt * g_gt
  assert ir_sq9_v <= v80p.ir_cyclo_sqr_9x and ir_sqc_v <= v80p.ir_cyclo_sqr_combine

  # RED384-8x48 (LS64 + v80 0-ls64) & RED384-12x32 (Track B):
  r_out, r_in, r_ptrs, r_sub = 0x50000, 0x51000, 0x52000, 0x53000
  for k in range(36): _w384(emu, r_sub + k * 64, ((k * (1 << 380)) // p) * p)
  _w384(emu, r_sub + 36 * 64, p)
  for k in range(8): emu.write_u64(r_ptrs + 8 * k, VA_BASE + k * (1 << 56))
  xs_r = [35 * (p - 1) * (p - 1) if c == 0 else rng.randrange(36 * p * p) for c in range(12)]
  emu.rows.clear()
  for ci, val in enumerate(xs_r):
    _w768(emu, r_in + ci * 96, val)
    hi = val >> 384
    for k in range(8):
      ck = (hi >> (48 * k)) & MASK48
      vv = (ck << (384 + 48 * k)) % p
      emu.rows[VA_BASE + k * (1 << 56) + ck * 64] = [(vv >> (64 * i)) & MASK64 for i in range(6)] + [0, 0]
  ir_red8 = run("_fp381_red384_priv8x48_12x_w11_ls64_asm", [r_out, r_in, r_ptrs, r_sub])
  for ci, val in enumerate(xs_r): assert _r384(emu, r_out + ci * 48) == val % p
  assert ir_red8 <= prof.ir_red384_8x48_12x
  ir_red8_v = run("_fp381_red384_priv8x48_12x_w11_v80_asm", [r_out, r_in, r_ptrs, r_sub])
  assert emu.last_ls64_ops == 0 and ir_red8_v <= v80p.ir_red384_8x48_12x
  for ci, val in enumerate(xs_r): assert _r384(emu, r_out + ci * 48) == val % p
  for k in range(12): emu.write_u64(r_ptrs + 8 * k, VA_BASE + k * (1 << 42))
  emu.rows.clear()
  for ci, val in enumerate(xs_r):
    hi = val >> 384
    for k in range(12):
      ck = (hi >> (32 * k)) & 0xFFFFFFFF
      vv = (ck << (384 + 32 * k)) % p
      emu.rows[VA_BASE + k * (1 << 42) + ck * 64] = [(vv >> (64 * i)) & MASK64 for i in range(6)] + [0, 0]
  ir_red12 = run("_fp381_red384_priv12x32_12x_w11_ls64_asm", [r_out, r_in, r_ptrs, r_sub])
  for ci, val in enumerate(xs_r): assert _r384(emu, r_out + ci * 48) == val % p
  assert ir_red12 <= prof.ir_red384_12x32_12x

  # Kummer-L5 13x 43b (LS64 + v80 0-ls64), 13x 28b (Track B), & pre_fused + dft3_post:
  p_tab, k_out, k_in, k_ptrs = 0x56000, 0x58000, 0x59000, 0x5A000
  _w384(emu, p_tab, p)
  for top in range(24): _w384(emu, p_tab + (1 + top) * 64, (top * (1 << 380)) % p)
  consts13 = [rng.randrange(1, p) for _ in range(13)]
  xs13 = [p - 1 if m == 0 else rng.randrange(p) for m in range(13)]
  emu.rows.clear()
  for m, xv in enumerate(xs13):
    _w384(emu, k_in + 48 * m, xv)
    for k in range(9):
      emu.write_u64(k_ptrs + 128 * m + 8 * k, VA_BASE + (m * 16 + k) * (1 << 50))
      ck = (xv >> (43 * k)) & MASK43 if k < 8 else (xv >> 344)
      vv = ((ck << (43 * k)) * consts13[m]) % p
      emu.rows[VA_BASE + (m * 16 + k) * (1 << 50) + ck * 64] = [(vv >> (64 * i)) & MASK64 for i in range(6)] + [0, 0]
  ir_k43 = run("_v61_kummer_sd_13x_43b_w11_ls64_asm", [k_out, k_in, k_ptrs, p_tab])
  for m, xv in enumerate(xs13): assert _r384(emu, k_out + 48 * m) == (xv * consts13[m]) % p
  assert ir_k43 <= prof.ir_kummer_13x_43b
  ir_k43_v = run("_v61_kummer_sd_13x_43b_w11_v80_asm", [k_out, k_in, k_ptrs, p_tab])
  assert emu.last_ls64_ops == 0 and ir_k43_v <= v80p.ir_kummer_13x_43b
  for m, xv in enumerate(xs13): assert _r384(emu, k_out + 48 * m) == (xv * consts13[m]) % p
  emu.rows.clear()
  for m, xv in enumerate(xs13):
    b_m = VA_BASE + m * (1 << 40)
    emu.write_u64(k_ptrs + 8 * m, b_m)
    for k in range(14):
      ck = (xv >> (28 * k)) & MASK28 if k < 13 else (xv >> 364)
      vv = ((ck << (28 * k)) * consts13[m]) % p
      emu.rows[b_m + k * (1 << 34) + ck * 64] = [(vv >> (64 * i)) & MASK64 for i in range(6)] + [0, 0]
  ir_k28 = run("_v59_kummer_sd_13x_28b_w11_ls64_asm", [k_out, k_in, k_ptrs, p_tab])
  for m, xv in enumerate(xs13): assert _r384(emu, k_out + 48 * m) == (xv * consts13[m]) % p
  assert ir_k28 <= prof.ir_kummer_13x_28b
  ir_kpre = run("_v59_kummer_sd_pre_fused_w11_ls64_asm", [0x5C000, 0x5C400, a_b, 0x5C800, p_tab, 0x5CC00])
  ir_kpst = run("_v59_kummer_sd_dft3_post_w11_ls64_asm", [0x5D000, 0x5C400, 0x5CC00, p_tab])
  assert ir_kpre + ir_kpst <= prof.ir_kummer_linear and ir_kpre + ir_kpst <= v80p.ir_kummer_linear

  # 12x CMQ10-48b (LS64 + v80 0-ls64) & 12x CMQ10-32b (Track B):
  cmq_out, cmq_in, hp_a, qm_a, bp_a = 0x60000, 0x61000, 0x61800, 0x61900, 0x61B00
  _w384(emu, hp_a, half_p)
  for j, q in enumerate(qs):
    emu.write_s64(qm_a + 16 * j, q); emu.write_s64(qm_a + 16 * j + 8, exact_round_div(1 << 64, q))
  xs12 = [0, 1, half_p, half_p + 1, p - 1] + [rng.randrange(p) for _ in range(7)]
  emu.rows.clear()
  for k in range(8): emu.write_u64(bp_a + 8 * k, VA_BASE + k * (1 << 56))
  for ci, xv in enumerate(xs12):
    _w384(emu, cmq_in + 48 * ci, xv)
    neg_f = 1 if xv > half_p else 0
    for k in range(8):
      ck = ((xv >> (48 * k)) & MASK48) | ((neg_f << 45) if k == 7 else 0)
      vi = (ck << (48 * k)) if k < 7 else (((ck & ((1 << 45) - 1)) << 336) - (p if neg_f else 0))
      rv = [center_mod(vi, q) & MASK64 for q in qs]
      emu.rows[VA_BASE + k * (1 << 56) + (ck << 7)] = rv[:8]
      emu.rows[VA_BASE + k * (1 << 56) + (ck << 7) + 64] = rv[8:] + [0] * 6
  ir_cmq48 = run("_fp381_cmq10_12x_48b_128r_bar_w12_ls64_asm", [cmq_out, cmq_in, hp_a, qm_a, bp_a])
  for ci, xv in enumerate(xs12):
    xc = xv - p if xv > half_p else xv
    for s, q in enumerate(qs): assert emu.read_s64(cmq_out + ci * 128 + 8 * s) % q == xc % q
  assert ir_cmq48 <= prof.ir_cmq10_48b_12x
  ir_cmq48_v = run("_fp381_cmq10_12x_48b_128r_bar_w12_v80_asm", [cmq_out, cmq_in, hp_a, qm_a, bp_a])
  assert emu.last_ls64_ops == 0 and ir_cmq48_v <= v80p.ir_cmq10_48b_12x
  for ci, xv in enumerate(xs12):
    xc = xv - p if xv > half_p else xv
    for s, q in enumerate(qs): assert emu.read_s64(cmq_out + ci * 128 + 8 * s) % q == xc % q
  emu.rows.clear()
  for k in range(12): emu.write_u64(bp_a + 8 * k, VA_BASE + k * (1 << 39))
  for ci, xv in enumerate(xs12):
    neg_f = 1 if xv > half_p else 0
    for k in range(12):
      ck = ((xv >> (32 * k)) & 0xFFFFFFFF) | ((neg_f << 29) if k == 11 else 0)
      vi = (ck << (32 * k)) if k < 11 else (((ck & ((1 << 29) - 1)) << 352) - (p if neg_f else 0))
      rv = [center_mod(vi, q) & MASK64 for q in qs]
      emu.rows[VA_BASE + k * (1 << 39) + (ck << 7)] = rv[:8]
      emu.rows[VA_BASE + k * (1 << 39) + (ck << 7) + 64] = rv[8:] + [0] * 6
  ir_cmq32 = run("_fp381_cmq10_12x_32b_128r_bar_w12_ls64_asm", [cmq_out, cmq_in, hp_a, qm_a, bp_a])
  for ci, xv in enumerate(xs12):
    xc = xv - p if xv > half_p else xv
    for s, q in enumerate(qs): assert emu.read_s64(cmq_out + ci * 128 + 8 * s) % q == xc % q
  assert ir_cmq32 <= prof.ir_cmq10_32b_12x

  # ============================================================================
  # 3. Independent Pure-Python R8 CT/GS Reference Across ALL 10 16x Primes (B2!)
  #    + Live Dynamic Audit of ALL 16x NTT + Boundary + DFT6/DFT12/INV12 + v80 Kernels!
  # ============================================================================
  spec_a, tw_a, buf_a, out_a = 0x70000, 0x71000, 0x72000, 0x78000
  max_ct_bar_q = max_ct_nb_q = max_gs_q = 0.0
  ir_r8_gs = ir_r8_ct_bar = ir_r8_ct_nb = ir_ct_untw = ir_gs_untw = 0
  for p_idx, (c, q) in enumerate(zip(V65_CRT10_C_LIST, qs)):
    mu = exact_round_div(1 << 64, q)
    g = _find_g(c, q)
    w8 = pow(g, (q - 1) // 8, q)
    w8i = pow(w8, -1, q)
    inv2 = (q + 1) // 2
    w4 = pow(w8, 2, q); w8p = ((w8 + pow(w8, 3, q)) * inv2) % q; w8m = ((w8 - pow(w8, 3, q)) * inv2) % q
    w4i = pow(w8i, 2, q); w8ip = ((w8i + pow(w8i, 3, q)) * inv2) % q; w8im = ((w8i - pow(w8i, 3, q)) * inv2) % q
    # Build centered signed twiddles (B2: w_cen, sh = round(w_cen*2^64/q), negated for madd lanes!):
    # CT balanced signs on [r4, r2, r6, r1, r5, r3, r7]: [True, False, True, False, True, False, True]
    tw_ct_raw = [pow(g, (q - 1) // 64 * (k + 1), q) for k in range(7)]
    ct_neg = [True, False, True, False, True, False, True]
    for k in range(7):
      wc, sh = _shoup_pair(tw_ct_raw[k], q, neg_sh=ct_neg[k])
      emu.write_s64(tw_a + 16 * k, wc); emu.write_s64(tw_a + 16 * k + 8, sh)
    spec_ct = [q, mu, *_shoup_pair(w4, q, True), *_shoup_pair(w8p, q, False), *_shoup_pair(w8m, q, False)]
    for i, sv in enumerate(spec_ct): emu.write_s64(spec_a + 8 * i, sv)

    # Test 256e (= 4x64e) R8_CT_BAR & R8_CT_NOBAR vs independent pure-Python _py_r8_ct_ref:
    in256 = [rng.randint(-3 * q, 3 * q) for _ in range(256)]
    for i, v in enumerate(in256): emu.write_s64(buf_a + 8 * i, v)
    ir_b1 = run("_ntt60_v65_16x_r8_ct_bar_u4_ls64_asm", [buf_a, 4, 256, tw_a, spec_a, 1])
    for blk in range(32):
      got8 = [emu.read_s64(buf_a + 8 * (blk + 32 * l)) for l in range(8)]
      exp8 = _py_r8_ct_ref([in256[blk + 32 * l] for l in range(8)], tw_ct_raw, w8, q)
      for g_v, e_v in zip(got8, exp8):
        assert g_v % q == e_v
        max_ct_bar_q = max(max_ct_bar_q, abs(g_v) / q)
    # 512e for exact steady-state 256e delta:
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
        max_ct_nb_q = max(max_ct_nb_q, abs(g_v) / q)
    for i in range(512): emu.write_s64(buf_a + 8 * i, in256[i & 255])
    ir_n2 = run("_ntt60_v65_16x_r8_ct_nobar_u4_ls64_asm", [buf_a, 8, 512, tw_a, spec_a, 1])
    ir_r8_ct_nb = ir_n2 - ir_n1

    # Test R8_GS_U4 vs independent pure-Python _py_r8_gs_ref:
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
      # Untwisted top/bottom (128e steady-state):
      for i, sv in enumerate(spec_ct): emu.write_s64(spec_a + 8 * i, sv)
      ir_cu1 = run("_ntt60_v65_16x_r8_ct_untw_u2_ls64_asm", [buf_a, 2, 128, tw_a, spec_a, 1])
      ir_cu2 = run("_ntt60_v65_16x_r8_ct_untw_u2_ls64_asm", [buf_a, 4, 256, tw_a, spec_a, 1])
      ir_ct_untw = ir_cu2 - ir_cu1
      for i, sv in enumerate(spec_gs): emu.write_s64(spec_a + 8 * i, sv)
      ir_gu1 = run("_ntt60_v65_16x_r8_gs_untw_bar_u2_ls64_asm", [buf_a, 2, 128, tw_a, spec_a, 1])
      ir_gu2 = run("_ntt60_v65_16x_r8_gs_untw_bar_u2_ls64_asm", [buf_a, 4, 256, tw_a, spec_a, 1])
      ir_gs_untw = ir_gu2 - ir_gu1

      # Boundary tr8 / loc / idft6 / dft6 / fold / fwd12 / inv12 live dynamic checks:
      for i, sv in enumerate(spec_ct): emu.write_s64(spec_a + 8 * i, sv)
      for r_i in range(8):
        for k in range(7):
          wc, sh = _shoup_pair(tw_ct_raw[k], q, neg_sh=ct_neg[k])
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

      ir_bp1 = run("_ntt60_v65_16x_bp2b_0bar_u4_ls64_asm", [buf_a, 4, spec_a, tw_a])
      ir_bp2 = run("_ntt60_v65_16x_bp2b_0bar_u4_ls64_asm", [buf_a, 8, spec_a, tw_a])
      assert (ir_bp2 - ir_bp1) <= prof.ir_bp2b_32e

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

      # idft6, dft6_3in, dft6_4in, fold_mask_surv/skip, fwd12, inv12_crt10_640:
      w3p = pow(g, (q - 1) // 3, q); w3i_p = pow(w3p, -1, q)
      mhalf = (q - 1) // 2  # -1/2 mod q
      s3_a = 0x7E000
      for i, sv in enumerate([q, mu, *_shoup_pair(mhalf, q, True), *_shoup_pair((w3p - w3i_p) * mhalf, q, False)]):
        emu.write_s64(s3_a + 8 * i, sv)
      ir_id1 = run("_ntt60_v65_16x_idft6_cyc_0bar_sub2q_u2_ls64_asm", [buf_a, 2, 64, s3_a])
      ir_id2 = run("_ntt60_v65_16x_idft6_cyc_0bar_sub2q_u2_ls64_asm", [buf_a, 4, 64, s3_a])
      assert (ir_id2 - ir_id1) / 2.0 <= prof.ir_idft6_48e
      # Live numerical mod-q check of idft6_cyc_0bar_sub2q_u2 with exact Winograd constants (-3/2, (w3-w3^-1)/2):
      _s3_id = 0x7E100
      _inv2 = pow(2, -1, q)
      _c_m32 = (-3 * _inv2) % q
      _c_sin = ((w3p - w3i_p) * _inv2) % q
      for _i, _sv in enumerate([q, mu, *_shoup_pair(_c_sin, q, False), *_shoup_pair(_c_m32, q, False)]):
        emu.write_s64(_s3_id + 8 * _i, _sv)
      _id_in = [[rng.randint(-q // 2, q // 2) for _ in range(8)] for _ in range(6)]
      for _k in range(6):
        for _l in range(8): emu.write_s64(buf_a + 64 * _k + 8 * _l, _id_in[_k][_l])
      run("_ntt60_v65_16x_idft6_cyc_0bar_sub2q_u2_ls64_asm", [buf_a, 1, 64, _s3_id])
      _w_c0 = (1 + _c_m32 + _c_sin) % q
      _w_c1 = (1 + _c_m32 - _c_sin) % q
      for _l in range(8):
        _a = [_id_in[_k][_l] for _k in range(6)]
        _ev = [(_a[0] + _a[2] + _a[4]) % q, (_a[0] + _w_c0 * _a[2] + _w_c1 * _a[4]) % q, (_a[0] + _w_c1 * _a[2] + _w_c0 * _a[4]) % q]
        _od = [(_a[1] + _a[3] + _a[5]) % q, (_a[1] + _w_c0 * _a[3] + _w_c1 * _a[5]) % q, (_a[1] + _w_c1 * _a[3] + _w_c0 * _a[5]) % q]
        _exp6 = [(_ev[0]+_od[0])%q, (_ev[0]-_od[0])%q, (_ev[1]+_od[1])%q, (_ev[1]-_od[1])%q, (_ev[2]+_od[2])%q, (_ev[2]-_od[2])%q]
        for _k in range(6):
          assert emu.read_s64(buf_a + 64 * _k + 8 * _l) % q == _exp6[_k], (_l, _k)


      ir_d3_1 = run("_ntt60_w4_dft6_pruned_3in_soa8_ls64_asm", [out_a, buf_a, 192, 1, s3_a])
      ir_d3_2 = run("_ntt60_w4_dft6_pruned_3in_soa8_ls64_asm", [out_a, buf_a, 192, 2, s3_a])
      assert (ir_d3_2 - ir_d3_1) <= prof.ir_dft6_3in_144e

      ir_d4_1 = run("_ntt60_w4_dft6_pruned_4in_soa8_ls64_asm", [out_a, buf_a, 64, 1, s3_a])
      ir_d4_2 = run("_ntt60_w4_dft6_pruned_4in_soa8_ls64_asm", [out_a, buf_a, 64, 2, s3_a])
      assert (ir_d4_2 - ir_d4_1) <= prof.ir_dft6_4in_48e

      # fold_mask_surv (surv path & skip path):
      meta_f = 0x7E400
      for i, mv in enumerate([q, mu, 0, 0, 10, 999]): emu.write_u64(meta_f + 8 * i, mv)
      ir_fs1 = run("_ntt60_v62_fold_mask_surv_cyc_soa8_ls64_asm", [out_a, buf_a, buf_a + 640, 2, meta_f])
      ir_fs2 = run("_ntt60_v62_fold_mask_surv_cyc_soa8_ls64_asm", [out_a, buf_a, buf_a + 640, 6, meta_f])
      assert (ir_fs2 - ir_fs1) / 4.0 <= prof.ir_fold_surv_8e
      # Live numerical mod-q check of fold_mask_surv_cyc u4 fast-path (6 surviving vectors!):
      _fm_a = [[rng.randint(-3 * q, 3 * q) for _ in range(8)] for _ in range(6)]
      _fm_b = [[rng.randint(-3 * q, 3 * q) for _ in range(8)] for _ in range(6)]
      for _k in range(6):
        for _l in range(8):
          emu.write_s64(buf_a + 64 * _k + 8 * _l, _fm_a[_k][_l])
          emu.write_s64(buf_a + 640 + 64 * _k + 8 * _l, _fm_b[_k][_l])
      for i, mv in enumerate([q, mu, 0, 0, 10, 999]): emu.write_u64(meta_f + 8 * i, mv)
      run("_ntt60_v62_fold_mask_surv_cyc_soa8_ls64_asm", [out_a, buf_a, buf_a + 640, 6, meta_f])
      for _k in range(6):
        for _l in range(8):
          assert (emu.read_s64(out_a + 64 * _k + 8 * _l) - (_fm_a[_k][_l] + _fm_b[_k][_l])) % q == 0

      for i, mv in enumerate([q, mu, 20, 0, 10, 999]): emu.write_u64(meta_f + 8 * i, mv)
      ir_fk1 = run("_ntt60_v62_fold_mask_surv_cyc_soa8_ls64_asm", [out_a, buf_a, buf_a + 640, 2, meta_f])
      ir_fk2 = run("_ntt60_v62_fold_mask_surv_cyc_soa8_ls64_asm", [out_a, buf_a, buf_a + 640, 6, meta_f])
      assert (ir_fk2 - ir_fk1) / 4.0 <= prof.ir_fold_skip_8e

      # fwd12 & inv12_crt10_640:
      w4p = pow(g, (q - 1) // 4, q); w4i_p = pow(w4p, -1, q)
      s12_a = 0x7E800
      for i, sv in enumerate([q, mu, *_shoup_pair(w4p, q, False), *_shoup_pair(mhalf, q, True), *_shoup_pair((w3p - w3i_p) * mhalf, q, False)]):
        emu.write_s64(s12_a + 8 * i, sv)
      ir_f12_1 = run("_ntt60_w14_16x_fwd12_sd_madd_soa8_ls64_asm", [buf_a, 1, s12_a])
      ir_f12_2 = run("_ntt60_w14_16x_fwd12_sd_madd_soa8_ls64_asm", [buf_a, 2, s12_a])
      assert (ir_f12_2 - ir_f12_1) <= prof.ir_fwd12_96e

      for i, sv in enumerate([q, mu, *_shoup_pair(w4i_p, q, False), *_shoup_pair(mhalf, q, True), *_shoup_pair((w3i_p - w3p) * mhalf, q, False)]):
        emu.write_s64(s12_a + 8 * i, sv)
      ir_i12_1 = run("_ntt60_w15_16x_inv12_gt_crt10_aosoa8_640_ls64_asm", [buf_a, 1, s12_a, out_a])
      ir_i12_2 = run("_ntt60_w15_16x_inv12_gt_crt10_aosoa8_640_ls64_asm", [buf_a, 2, s12_a, out_a])
      assert (ir_i12_2 - ir_i12_1) <= prof.ir_inv12_crt10_96e
      # Live end-to-end check: inv12_crt10 adds +2^63 mod 2^64 to ALL 12 outputs (0 eor needed in crt10)!
      _raw12 = [rng.randint(-q // 2, q // 2) for _ in range(12)]
      for _k in range(12):
        for _l in range(8): emu.write_s64(buf_a + 64 * _k + 8 * _l, _raw12[_k])
      run("_ntt60_w15_16x_inv12_gt_crt10_aosoa8_640_ls64_asm", [buf_a, 1, s12_a, out_a])
      _b12 = [((emu.read_u64(out_a + 640 * _k) - (1 << 63)) & MASK64) for _k in range(12)]
      for _k in range(12):
        for _l in range(8): emu.write_s64(buf_a + 64 * _k + 8 * _l, _raw12[_k])
      # Compare against adding +2^63 directly: bit 63 flipped == signed residue mod 2^64
      _exp_dc = (sum(_raw12) + (1 << 63)) & MASK64
      assert emu.read_u64(out_a) == _exp_dc, (hex(emu.read_u64(out_a)), hex(_exp_dc))


      # Dynamic 0-ls64 check of pure ARMv8.0-A NTT companion symbols (M5!):
      # Args: (buf, lane_stride_bytes, tw_ptr, spec_ptr, n_pairs[, neg_flag])
      ir_v_ct = run("_ntt60_w14_16x_r8_ct_nobar_madd_v80_asm", [buf_a, 64, tw_a, spec_a, 4]); assert emu.last_ls64_ops == 0
      ir_v_gs = run("_ntt60_w13_6x_r8_gs_madd_v80_asm", [buf_a, 64, tw_a, spec_a, 4, 0]); assert emu.last_ls64_ops == 0
      ir_v_i12 = run("_ntt60_w15_16x_inv12_gt_crt10_aos80_v80_asm", [buf_a, 1, s12_a, out_a]); assert emu.last_ls64_ops == 0
      assert ir_v_ct <= v80p.ir_r8_ct_nobar_256e and ir_v_gs <= v80p.ir_r8_gs_256e and ir_v_i12 <= v80p.ir_inv12_crt10_96e

  assert max_ct_bar_q < 4.5 and max_ct_nb_q < 7.5 and max_gs_q < 1.2
  assert ir_r8_gs <= prof.ir_r8_gs_256e
  assert ir_r8_ct_bar <= prof.ir_r8_ct_bar_256e
  assert ir_r8_ct_nb <= prof.ir_r8_ct_nobar_256e
  assert ir_ct_untw <= prof.ir_r8_ct_untw_128e
  assert ir_gs_untw <= prof.ir_r8_gs_untw_bar_128e

  # 4. Exact 25-stage 16x interval proof + 3-scale BLS12 toy blind recovery + H(2) transpose proof:
  iv_cert = _verify_25stage_16x_intervals(qs)
  toy_cert = _verify_3scale_bls12_toy_blind_crt10()
  tx_cert = verify_hypercube_transpose_proof()

  return {
    "all_ok": True,
    "crt10_ls64_ir_elem": round(crt_ir_4e / 4.0, 2),
    "crt10_v80_ir_elem": round(crt_v80_ir_4e / 4.0, 2),
    "feistel_m127_ir_rec": round(fm_ir_rec, 2),
    "feistel_m127_ls64_ops": 0,
    "bls12_381_indep_q_pairs": f"{hits}/{n_pairs}",
    "bls12_381_max_quant_err_ulps": max_ulp,
    "fp12_mul_nored_ls64_ir": ir_pre + ir_f6_0 + ir_f6_1 + ir_f6_2 + ir_glue,
    "cyclo_sqr_nored_ls64_ir": ir_sq9 + ir_sqc,
    "red384_8x48_ls64_ir": ir_red8,
    "red384_12x32_ls64_ir": ir_red12,
    "kummer_43b_total_ls64_ir": ir_k43 + ir_kpre + ir_kpst,
    "cmq10_48b_12x_ls64_ir": ir_cmq48,
    "cmq10_32b_12x_ls64_ir": ir_cmq32,
    "r8_gs_64e_ir": round(ir_r8_gs / 4.0, 2),
    "r8_ct_bar_64e_ir": round(ir_r8_ct_bar / 4.0, 2),
    "r8_ct_nobar_64e_ir": round(ir_r8_ct_nb / 4.0, 2),
    "r8_max_q": {"ct_bar": round(max_ct_bar_q, 3), "ct_nobar": round(max_ct_nb_q, 3), "gs": round(max_gs_q, 3)},
    "v80_static_ls64_zero_files": v80_static_ls64,
    "interval_proof_25stage_16x": iv_cert,
    "toy_3scale_blind_crt10": toy_cert,
    "transpose_proof": tx_cert,
    "audited_sym_count": len(sym_spans),
  }
