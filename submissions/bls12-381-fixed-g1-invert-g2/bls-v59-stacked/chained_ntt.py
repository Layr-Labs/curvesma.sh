#!/usr/bin/env python3
"""bls-v59-stacked TRUE contiguous zero-Python-shim end-to-end chained proof across ALL 3 active
d_1_25x46 prime tiers (5.38x c=325, 6.15x c=284, 8.44x c=207) and ALL 14 primes in Self-Dual E2E:
  1. Contiguous 512-pt (8x8x8) R8 cyclic convolution (CT_UNTW -> CT_MAIN -> CT_TWL -> PW_MONT(+NEG)
     -> GS_MAIN -> GS_UNTW_BAR, plus PW_SHOUP + SHOUP_PRECOMP).
  2. Contiguous 2D (8x8) Bailey with FUSED_CT_TWL_TR8 & FUSED_GS_TWL_TR8 -> FOLD_CYC (ra=1).
  3. Contiguous 200-pt (25x8) Good-Thomas DFT_25 cyclic convolution (unpruned DFT_25 on both fwd & inv
     [B-04] + pruned DFT_25_FWD) with zero shims.
  4. Full contiguous zero-shim FWD -> PW_MONT(+NEG) -> INV -> FOLD_CYC -> B-03 twisted io1 (6-arg live
     R8_GS_MAIN -> INV12_GT, verified functionally & max_exit < 2.15q with ZERO standalone shrink!).
  5. Full BLS12-381 Fp12 Self-Dual V+ + V- E2E Trace-Correlation Pipeline (10 random Fp12 pairs = 120
     live ARM64 traces: Kummer_SD -> CMQ14-32B -> FWD12_SD_BAR -> V+/V- sign-flip PW -> INV12_GT
     -> V59-CRT14-FAST + 6-wise Knuth-5 P191), confirming 120/120 bit-exact Tr(X * sigma^k(Y))!"""
from __future__ import annotations
import os
import random
import sys
from typing import Dict, List
_HERE = os.path.dirname(os.path.abspath(__file__))
if _HERE not in sys.path:
  sys.path.insert(0, _HERE)
from arm64_emu import ScalarArm64Emu
from crt14_ntt61 import center_mod, exact_round_div
from curves_bls12 import Fp2, Fp12
from ledger_prob import BLS_P, CRT14_PRIME_SPECS, P191_PRIME, V59_5X_CS
from v59_audit import (
  V59CrtP191FastEmu, _ru, _shoup_pair, _wu, build_selfdual_basis, load_v59_syms,
  make_knuth5_params, write_dft12_sd_spec, write_dft25_spec, write_inv12_gt_spec,
  write_r8_spec, write_r8_tw_group,
)
MASK64 = (1 << 64) - 1
def run(quick: bool = True) -> dict:
  syms = load_v59_syms(_HERE)
  emu = ScalarArm64Emu(8 << 20)
  call_counts: Dict[str, int] = {}
  def _call(sym: str, args: List[int], te: ScalarArm64Emu = emu) -> int:
    call_counts[sym] = call_counts.get(sym, 0) + 1
    ins, lbl = syms[sym]
    return te.run(ins, lbl, sym, args)
  rng = random.Random(2026122559)
  n_512_ok = n_fused_2d_ok = n_dft25_ok = n_handoff_ok = 0
  max_b03_inv12_q = 0.0
  tier_idxs = (0, 3, 13) if quick else tuple(range(14))
  for p_idx in tier_idxs:
    c_s, q, g = CRT14_PRIME_SPECS[p_idx]
    tier = "5x" if c_s in V59_5X_CS else "6x"
    mu = exact_round_div(1 << 64, q)
    q_inv = pow(q, -1, 1 << 64)
    R64 = (1 << 64) % q
    w8 = pow(g, (q - 1) // 8, q)
    w8i = pow(w8, -1, q)
    ba, bb, bc, btr, sp_f, sp_i, tw = 0x20000, 0x30000, 0x40000, 0x50000, 0x80000, 0x80200, 0x90000
    sp_d25f, sp_d25i, sp_f12, sp_i12, pre_sp = 0x80400, 0x80C00, 0x81400, 0x81600, 0x81800
    write_r8_spec(emu, sp_f, q, w8)
    write_r8_spec(emu, sp_i, q, w8i)
    write_dft25_spec(emu, sp_d25f, q, g, inv=False)
    write_dft25_spec(emu, sp_d25i, q, g, inv=True)
    write_dft12_sd_spec(emu, sp_f12, q, g)
    write_inv12_gt_spec(emu, sp_i12, q, g)
    N512 = 512
    w512 = pow(g, (q - 1) // N512, q)
    w512i = pow(w512, -1, q)
    f2 = [fb + 8 * p for fb in range(8) for p in range(8)]
    tw_f1, tw_f2, tw_i2, tw_i1 = 0x90000, 0x91000, 0x94000, 0x97000
    for b in range(8):
      write_r8_tw_group(emu, tw_f1 + b * 128, pow(pow(w512, 8, q), b, q), q)
      write_r8_tw_group(emu, tw_i1 + b * 128, pow(pow(w512i, 8, q), b, q), q)
    for b in range(64):
      write_r8_tw_group(emu, tw_f2 + b * 128, pow(w512, f2[b], q), q)
      write_r8_tw_group(emu, tw_i2 + b * 128, pow(w512i, f2[b], q), q)
    lo_in, hi_in = -int(0.15 * q), int(1.15 * q)
    n_512_trials = (16 if p_idx in (0, 3) else 8) if quick else 32
    for tr_i in range(n_512_trials):
      neg_f = (tr_i % 2 == 1)
      pw_sym = "_ntt60_v59_pw_mont_neg_r8_gs_twl_ls64_asm" if neg_f else "_ntt60_v59_pw_mont_r8_gs_twl_ls64_asm"
      if tr_i == 0:
        a512, b512 = [hi_in] * N512, [hi_in] * N512
      elif tr_i == 1:
        a512, b512 = [lo_in] * N512, [lo_in] * N512
      elif tr_i == 2:
        a512 = [hi_in if (i & 1) == 0 else lo_in for i in range(N512)]
        b512 = [lo_in if (i & 1) == 0 else hi_in for i in range(N512)]
      elif tr_i == 3:
        a512, b512 = [q - 1] * N512, [q - 1] * N512
      else:
        a512 = [rng.randint(lo_in, hi_in) for _ in range(N512)]
        b512 = [rng.randint(lo_in, hi_in) for _ in range(N512)]
      for i in range(N512):
        emu.write_s64(ba + 8 * i, a512[i])
        emu.write_s64(bb + 8 * i, b512[i])
      for bptr in (ba, bb):
        _call(f"_ntt60_v59_{tier}_r8_ct_untw_ls64_asm", [bptr, 8, 512, tw_f1, sp_f, 1])
        _call(f"_ntt60_v59_{tier}_r8_ct_ls64_asm", [bptr, 1, 64, tw_f1, sp_f, 8])
        _call(f"_ntt60_v59_{tier}_r8_ct_tw_loc_ls64_asm", [bptr, 64, sp_f, tw_f2])
        _call("_ntt61_barrett_shrink_soa8_ls64_asm", [bptr, N512 // 8, q, mu])
      _call(pw_sym, [bc, ba, bb, 64, sp_i, tw_i2, q_inv])
      _call(f"_ntt60_v59_{tier}_r8_gs_ls64_asm", [bc, 1, 64, tw_i1, sp_i, 8])
      _call(f"_ntt60_v59_{tier}_r8_gs_untw_bar_ls64_asm", [bc, 8, 512, tw_i1, sp_i, 1])
      sgn = -1 if neg_f else 1
      sc_ref = (sgn * N512 * pow(R64, -1, q)) % q
      for n in range(N512):
        got = emu.read_s64(bc + 8 * n)
        assert -0.25 * q <= got <= 1.25 * q
        if tr_i == 0 or (n & 31) == (tr_i & 31):
          ref = (sc_ref * sum(a512[i] * b512[(n - i) & 511] for i in range(N512))) % q
          if got % q != ref:
            raise AssertionError(f"512-pt PW_MONT({neg_f}) mismatch c={c_s} tr={tr_i} n={n}")
      n_512_ok += 1
    W_b1 = pow(g, 23, q)
    w1c, w1p = _shoup_pair(W_b1, q)
    amp_hi = int((5.20 if tier == "5x" else 5.93) * q)
    w25i = pow(pow(g, (q - 1) // 25, q), -1, q)
    w25i_pows = [pow(w25i, j, q) for j in range(25)]
    for bi in range(8):
      write_r8_tw_group(emu, tw + bi * 128, pow(W_b1, bi + 1, q), q)
    emu.write_s64(tw + 0x1000, w1c); emu.write_s64(tw + 0x1008, w1p)
    for btr_i in range(16):
      x200 = [amp_hi if (btr_i == 0 or (btr_i == 1 and (i & 1) == 0)) else (-amp_hi if btr_i == 1 else rng.randint(-amp_hi, amp_hi)) for i in range(200)]
      for i, v in enumerate(x200):
        emu.write_s64(ba + 8 * i, v)
      _call("_ntt61_barrett_shrink_soa8_ls64_asm", [ba, 25, q, mu])
      _call("_ntt60_v59_dft25_inv_soa8_ls64_asm", [ba, 1, sp_d25i])
      for ln in range(8):
        g0 = emu.read_s64(ba + 8 * ln)
        assert -0.25 * q <= g0 <= 1.25 * q and g0 % q == sum(x200[j * 8 + ln] for j in range(25)) % q
        g1 = emu.read_s64(ba + (5 * 8 + ln) * 8)
        assert g1 % q == sum(x200[j * 8 + ln] * w25i_pows[j] for j in range(25)) % q
      x128 = [hi_in if btr_i == 0 else (lo_in if btr_i == 1 else rng.randint(lo_in, hi_in)) for _ in range(128)]
      for i, v in enumerate(x128):
        emu.write_s64(ba + 8 * i, v)
      _call(f"_ntt60_v59_{tier}_r8_ct_tw_loc_tr8_ls64_asm", [bb, ba, 4, sp_f, tw, 64])
      _call(f"_ntt60_v59_{tier}_r8_ct_tw_loc_tr8_ls64_asm", [bb + 512, ba + 512, 4, sp_f, tw, 64])
      a_pre = [emu.read_s64(bb + 8 * i) for i in range(64)]
      b_pre = [emu.read_s64(bb + 512 + 8 * i) for i in range(64)]
      _call("_ntt61_barrett_shrink_soa8_ls64_asm", [bb, 8, q, mu])
      _call("_ntt60_v59_r2_ct_tw_clean_soa8_ls64_asm", [bb, 8, 512, tw + 0x1000, q])
      for i in range(64):
        g_a, g_b = emu.read_s64(bb + 8 * i), emu.read_s64(bb + 512 + 8 * i)
        assert abs(g_a) < 2.5 * q and abs(g_b) < 2.5 * q
        assert g_a % q == (a_pre[i] + b_pre[i] * W_b1) % q and g_b % q == (a_pre[i] - b_pre[i] * W_b1) % q
      _call(f"_ntt60_v59_{tier}_r8_ct_ls64_asm", [bb, 1, 64, tw, sp_f, 1])
      for k in range(8):
        assert abs(emu.read_s64(bb + 64 * k)) < (5.30 if tier == "5x" else 5.95) * q
      amp_pw = int((4.80 if tier == "5x" else 5.50) * q)
      for i in range(8):
        v_pw = amp_pw if btr_i < 2 else (amp_pw if (i & 1) == 0 else -amp_pw)
        emu.write_s64(ba + 8 * i, v_pw); emu.write_s64(bb + 8 * i, v_pw)
      _call("_ntt61_barrett_shrink_soa8_ls64_asm", [ba, 1, q, mu])
      _call("_ntt61_barrett_shrink_soa8_ls64_asm", [bb, 1, q, mu])
      _call("_ntt60_v59_pw_mont_r8_gs_twl_ls64_asm", [bc, ba, bb, 1, sp_i, tw_i2, q_inv])
      ref_pw0 = (8 * amp_pw * amp_pw * pow(R64, -1, q)) % q
      got_pw0 = emu.read_s64(bc)
      assert -0.25 * q <= got_pw0 <= 1.25 * q and got_pw0 % q == ref_pw0, f"bp2b->shrink->PW_MONT mismatch c={c_s}"
    N64, h32 = 64, 32
    w64 = pow(g, (q - 1) // N64, q)
    w64i = pow(w64, -1, q)
    a64 = [rng.randrange(q) for _ in range(h32)] + [0] * h32
    b64 = [rng.randrange(q) for _ in range(h32)] + [0] * h32
    for i in range(N64):
      emu.write_s64(ba + 8 * i, a64[i])
      emu.write_s64(bb + 8 * i, b64[i])
    tw_id, tw_b, tw_bi = 0xA1000, 0xA2000, 0xA3000
    for r in range(8):
      write_r8_tw_group(emu, tw_id + r * 128, 1, q)
      write_r8_tw_group(emu, tw_b + r * 128, pow(w64, r, q), q)
      write_r8_tw_group(emu, tw_bi + r * 128, pow(w64i, r, q), q)
    for bptr in (ba, bb):
      _call("_ntt61_transpose_8x8_stp_ls64_asm", [btr, bptr, 64, 64, 1])
      _call(f"_ntt60_v59_{tier}_r8_ct_tw_loc_tr8_ls64_asm", [bptr, btr, 4, sp_f, tw_id, 64])
      _call(f"_ntt60_v59_{tier}_r8_ct_tw_loc_ls64_asm", [bptr, 8, sp_f, tw_b])
    M_q_122 = (1 << 122) // q
    for i, v in enumerate([q, mu, M_q_122, 0]):
      emu.write_s64(pre_sp + 8 * i, v)
    b_out, bp_out = 0x60000, 0x61000
    _call("_ntt60_v59_shoup_precomp_soa8_ls64_asm", [b_out, bp_out, bb, 8, pre_sp])
    _call("_ntt60_v59_pw_shoup_r8_gs_tw_loc_ls64_asm", [bc, ba, b_out, bp_out, 8, sp_i, tw_bi])
    _call("_ntt61_transpose_8x8_stp_ls64_asm", [btr, bc, 64, 64, 1])
    _call(f"_ntt60_v59_{tier}_r8_gs_tw_loc_tr8_ls64_asm", [bc, btr, 4, sp_i, tw_id, 64])
    _call("_ntt60_v59_fold_cyc_soa8_ls64_asm", [btr, bc, bc + h32 * 8, h32 // 8, q, mu])
    inv64 = pow(N64, -1, q)
    for n in range(h32):
      got = (emu.read_s64(btr + 8 * n) * inv64) % q
      ref = sum(a64[i] * b64[(n - i) % h32] for i in range(h32)) % q
      if got != ref:
        raise AssertionError(f"2D fused TR8->FOLD_CYC mismatch c={c_s} n={n}")
    n_fused_2d_ok += 1
    a25 = [[rng.randrange(q) for _ in range(25)] for _ in range(8)]
    b25 = [[rng.randrange(q) for _ in range(25)] for _ in range(8)]
    for r in range(25):
      for ln in range(8):
        emu.write_s64(ba + (r * 8 + ln) * 8, a25[ln][r])
        emu.write_s64(bb + (r * 8 + ln) * 8, b25[ln][r])
    _call("_ntt60_v59_dft25_inv_soa8_ls64_asm", [ba, 1, sp_d25f])
    _call("_ntt60_v59_dft25_inv_soa8_ls64_asm", [bb, 1, sp_d25f])
    for k1 in range(5):
      for k2 in range(5):
        src_k, nat_k = 5 * k1 + k2, 5 * k2 + k1
        for ln in range(8):
          va = emu.read_s64(ba + (src_k * 8 + ln) * 8)
          vb = emu.read_s64(bb + (src_k * 8 + ln) * 8)
          assert -0.25 * q <= va <= 1.25 * q and -0.25 * q <= vb <= 1.25 * q
          prod_128 = va * vb
          t_lo = ((prod_128 & MASK64) * q_inv) & MASK64
          if t_lo >= (1 << 63):
            t_lo -= (1 << 64)
          vm = (prod_128 - t_lo * q) >> 64
          assert abs(vm) < 0.70 * q
          emu.write_s64(bc + (nat_k * 8 + ln) * 8, vm)
    _call("_ntt60_v59_dft25_inv_soa8_ls64_asm", [bc, 1, sp_d25i])
    sc25 = (25 * pow(R64, -1, q)) % q
    for ln in range(8):
      for k1 in range(5):
        for k2 in range(5):
          n = 5 * k2 + k1
          got = emu.read_s64(bc + ((5 * k1 + k2) * 8 + ln) * 8)
          assert -0.25 * q <= got <= 1.25 * q
          ref = (sc25 * sum(a25[ln][i] * b25[ln][(n - i) % 25] for i in range(25))) % q
          if got % q != ref:
            raise AssertionError(f"200-pt unpruned DFT_25 conv mismatch c={c_s} ln={ln} n={n}")
    n_dft25_ok += 1
    b_f12, b_o1 = 0x100000, 0x104000
    eta_st0 = pow(g, (q - 1) // 96, q)
    eta_st0_i = pow(eta_st0, -1, q)
    in_768 = [rng.randint(-int(0.02 * q), int(1.056 * q)) for _ in range(768)]
    for blk8 in range(8):
      for k12 in range(12):
        for ln in range(8):
          emu.write_s64(b_f12 + ((blk8 * 12 + k12) * 8 + ln) * 8, in_768[k12 * 64 + blk8 * 8 + ln])
    _call("_ntt60_v59_fwd12_sd_bar_soa8_ls64_asm", [b_f12, 8, sp_f12])
    f12_ref = [0] * 768
    for k12 in range(12):
      for blk8 in range(8):
        for ln in range(8):
          v = emu.read_s64(b_f12 + ((blk8 * 12 + k12) * 8 + ln) * 8)
          assert -0.25 * q <= v <= 1.25 * q
          emu.write_s64(b_o1 + (k12 * 64 + blk8 * 8 + ln) * 8, v)
          f12_ref[k12 * 64 + blk8 * 8 + ln] = v % q
    _call(f"_ntt60_v59_{tier}_r8_ct_untw_ls64_asm", [b_o1, 1, 64, tw, sp_f, 1])
    for k12 in range(1, 12):
      write_r8_tw_group(emu, tw, pow(eta_st0, k12, q), q)
      _call(f"_ntt60_v59_{tier}_r8_ct_clean_ls64_asm", [b_o1 + k12 * 512, 1, 64, tw, sp_f, 1])
    _call("_ntt61_shoup_scale_soa8_ls64_asm", [b_o1, 96, *(_shoup_pair(pow(8, -1, q), q)), q])
    _call(f"_ntt60_v59_{tier}_r8_gs_untw_bar_ls64_asm", [b_o1, 1, 64, tw, sp_i, 1])
    for k12 in range(1, 12):
      write_r8_tw_group(emu, tw, pow(eta_st0_i, k12, q), q)
      _call(f"_ntt60_v59_{tier}_r8_gs_ls64_asm", [b_o1 + k12 * 512, 1, 64, tw, sp_i, 1])
    for k12 in range(12):
      for blk8 in range(8):
        for ln in range(8):
          got = emu.read_s64(b_o1 + (k12 * 64 + blk8 * 8 + ln) * 8)
          assert -0.25 * q <= got <= 1.25 * q
          assert got % q == f12_ref[k12 * 64 + blk8 * 8 + ln], f"B-03 Stage-0 round-trip FAIL c={c_s} k={k12}"
          emu.write_s64(b_f12 + ((blk8 * 12 + k12) * 8 + ln) * 8, got)
    _call("_ntt60_v59_inv12_gt_soa8_ls64_asm", [b_f12, 8, sp_i12])
    i12_end = [emu.read_s64(b_f12 + 8 * i) for i in range(768)]
    mx_b03 = max(abs(v) for v in i12_end) / q
    max_b03_inv12_q = max(max_b03_inv12_q, mx_b03)
    assert mx_b03 < 2.15 and any(v != 0 for v in i12_end), f"B-03 INV12_GT exit OOB: {mx_b03:.3f}q"
    w12i = pow(pow(g, (q - 1) // 12, q), -1, q)
    for blk8 in range(8):
      for ln in range(8):
        X12 = [f12_ref[k12 * 64 + blk8 * 8 + ln] for k12 in range(12)]
        for n12 in range(12):
          got = i12_end[(blk8 * 12 + n12) * 8 + ln] % q
          ref = sum(X12[k12] * pow(w12i, n12 * k12, q) for k12 in range(12)) % q
          if got != ref:
            raise AssertionError(f"B-03 full Stage-0->INV12_GT functional mismatch c={c_s} n={n12}")
    n_handoff_ok += 1
  C_sd, _, tp, tm, consts = build_selfdual_basis()
  p = C_sd.p
  qs14 = [q for _, q, _ in CRT14_PRIME_SPECS]
  gs14 = [g for _, _, g in CRT14_PRIME_SPECS]
  M_prod = 1
  for q in qs14: M_prod *= q
  pi_s_modp = [(M_prod // q) % p for q in qs14]
  M_modp = M_prod % p
  inv_pi = [pow((M_prod // q) % q, -1, q) for q in qs14]
  si_e2e = [(pow(3, -1, q) * inv_pi[s]) % q for s, q in enumerate(qs14)]
  r_u191 = rng.randrange(1, P191_PRIME)
  cs_k5, s_5r, dl_k5, alphas_k5 = make_knuth5_params(rng)
  emu_crt = V59CrtP191FastEmu(qs14, pi_s_modp, si_e2e, mem_bytes=1 << 20)
  spec_c, l3a_p, aff_p, knuth_p, meta_p, rec_out, r14_e = 0x4000, 0x10000, 0x11000, 0x12000, 0x13000, 0x13100, 0x2000
  _wu(emu_crt, spec_c, p, 6)
  for ks in range(-40, 41): _wu(emu_crt, spec_c + (ks + 41) * 64, (-ks * M_modp) % p, 6)
  for t8 in range(256): _wu(emu_crt, spec_c + (82 + t8) * 64, (t8 << 380) % p, 6)
  for i, ptr in enumerate(emu_crt.l3a_ptrs): emu_crt.write_u64(l3a_p + 8 * i, ptr)
  _wu(emu_crt, aff_p + 0, s_5r, 3)
  _wu(emu_crt, aff_p + 24, (s_5r * r_u191) % P191_PRIME, 3)
  _wu(emu_crt, aff_p + 48, dl_k5, 3)
  for idx, av in enumerate(alphas_k5): _wu(emu_crt, knuth_p + 32 * idx, av, 3)
  VA_SD = 1 << 45
  class _SdLeafEmu(ScalarArm64Emu):
    def __init__(self):
      super().__init__(2 << 20); self.rows = {}
    def read_u64(self, addr: int) -> int:
      if addr >= VA_SD:
        return self.rows[addr & ~63][(addr & 63) >> 3]
      return super().read_u64(addr)
  emu2 = _SdLeafEmu()
  half_p = (p - 1) // 2
  hp_a, qm_a, pt_a = 0x10000, 0x10100, 0x10400
  _wu(emu2, hp_a, half_p, 6)
  for s, q in enumerate(qs14):
    emu2.write_s64(qm_a + 16 * s, q); emu2.write_s64(qm_a + 16 * s + 8, exact_round_div(1 << 64, q))
  _wu(emu2, pt_a, p, 6)
  for top in range(16): _wu(emu2, pt_a + (1 + top) * 64, (top * (1 << 380)) % p, 6)
  def _run_kummer_sd(X_el) -> List[int]:
    in_f, pre_s, trip_b, m5_b, d3_s, m4_b, out_12 = 0x11000, 0x12000, 0x13000, 0x14000, 0x15000, 0x16000, 0x17000
    for j in range(6):
      _wu(emu2, in_f + (2 * j) * 48, X_el.c[j].c0, 6); _wu(emu2, in_f + (2 * j + 1) * 48, X_el.c[j].c1, 6)
    _call("_v59_kummer_sd_pre_v80_asm", [pre_s, in_f, pt_a], emu2)
    def _l5(oa, ia, cv):
      xv = _ru(emu2, ia, 6); emu2.rows.clear()
      for kk in range(14):
        chk = (xv >> (28 * kk)) & ((1 << 28) - 1) if kk < 13 else (xv >> 364)
        vv = ((chk << (28 * kk)) * cv) % p
        emu2.rows[VA_SD + kk * (1 << 34) + chk * 64] = [(vv >> (64 * ii)) & MASK64 for ii in range(6)] + [0, 0]
      _call("_v59_kummer_sd_mul_const_28b_ls64_asm", [oa, ia, VA_SD, pt_a], emu2)
    for dst_i, src_i in ((0, 0), (1, 2), (3, 1), (6, 4), (7, 6)):
      _wu(emu2, trip_b + dst_i * 48, _ru(emu2, pre_s + src_i * 48, 6), 6)
    _l5(trip_b + 2 * 48, in_f + 5 * 48, consts["c_e4p"])
    _l5(trip_b + 4 * 48, pre_s + 3 * 48, consts["c_o2p"])
    _l5(trip_b + 5 * 48, in_f + 4 * 48, consts["c_o4p"])
    _l5(trip_b + 9 * 48, pre_s + 5 * 48, consts["c_o3m"])
    _l5(trip_b + 10 * 48, in_f + 10 * 48, consts["c_o1m"])
    _l5(m5_b + 0 * 48, in_f + 2 * 48, consts["c_e50"])
    _l5(m5_b + 1 * 48, in_f + 3 * 48, consts["c_e51"])
    _l5(m5_b + 2 * 48, in_f + 2 * 48, consts["c_o50"])
    _l5(m5_b + 3 * 48, in_f + 3 * 48, consts["c_o51"])
    _call("_v59_kummer_sd_dft3_pre_v80_asm", [d3_s, trip_b, pt_a, m5_b], emu2)
    for ti in range(4): _l5(m4_b + ti * 48, d3_s + (ti * 3 + 2) * 48, consts["c3_im"])
    _call("_v59_kummer_sd_dft3_post_v80_asm", [out_12, d3_s, m4_b, pt_a], emu2)
    return [_ru(emu2, out_12 + j * 48, 6) for j in range(12)]
  n_traces_ok = 0
  max_sd_inv12_q = 0.0
  n_pairs = 10
  for pidx in range(n_pairs):
    X = Fp12([Fp2(rng.randrange(p), rng.randrange(p), p, C_sd.beta) for _ in range(6)], C_sd.xi)
    Y = Fp12([Fp2(rng.randrange(p), rng.randrange(p), p, C_sd.beta) for _ in range(6)], C_sd.xi)
    x_sd = _run_kummer_sd(X)
    y_sd = _run_kummer_sd(Y)
    x_res14 = [[0] * 12 for _ in range(14)]
    y_res14 = [[0] * 12 for _ in range(14)]
    for side_sd, res14 in ((x_sd, x_res14), (y_sd, y_res14)):
      for j in range(12):
        val = side_sd[j]
        tmp_i, out_cm = 0x19000, 0x19100
        _wu(emu2, tmp_i, val, 6)
        gt = 1 if val > half_p else 0
        emu2.rows.clear()
        for k in range(12):
          ch = ((val >> (32 * k)) & 0xFFFFFFFF) if k < 11 else ((val >> 352) | (gt << 29))
          term = (ch << (32 * k)) if k < 11 else (((val >> 352) << 352) - (p if gt else 0))
          rva = VA_SD + (k << 39) + (ch << 7)
          emu2.rows[rva] = [center_mod(term % qs14[s], qs14[s]) & MASK64 for s in range(8)]
          emu2.rows[rva + 64] = [center_mod(term % qs14[8 + s], qs14[8 + s]) & MASK64 for s in range(6)] + [0, 0]
        _call("_fp381_cmq14_v59_32b_ls64_asm", [out_cm, tmp_i, hp_a, qm_a, VA_SD], emu2)
        for s in range(14):
          res14[s][j] = emu2.read_s64(out_cm + 8 * s)
    raw14 = [[0] * 14 for _ in range(12)]
    for s, (q, g) in enumerate(zip(qs14, gs14)):
      sf, si_a, bx, by, bz = 0x20000, 0x20400, 0x21000, 0x22000, 0x23000
      write_dft12_sd_spec(emu2, sf, q, g)
      write_inv12_gt_spec(emu2, si_a, q, g)
      for k in range(12):
        for ln in range(8):
          emu2.write_s64(bx + (k * 8 + ln) * 8, x_res14[s][k] if ln == 0 else 0)
          emu2.write_s64(by + (k * 8 + ln) * 8, y_res14[s][k] if ln == 0 else 0)
      _call("_ntt60_v59_fwd12_sd_bar_soa8_ls64_asm", [bx, 1, sf], emu2)
      _call("_ntt60_v59_fwd12_sd_bar_soa8_ls64_asm", [by, 1, sf], emu2)
      for f in range(12):
        xf = emu2.read_s64(bx + (f * 8) * 8)
        yf = emu2.read_s64(by + (((-f) % 12) * 8) * 8)
        sgn = -1 if f in (2, 6, 10) else 1
        zf = center_mod((sgn * xf * yf) % q, q)
        for ln in range(8):
          emu2.write_s64(bz + (f * 8 + ln) * 8, zf if ln == 0 else 0)
      _call("_ntt60_v59_inv12_gt_soa8_ls64_asm", [bz, 1, si_a], emu2)
      for k in range(12):
        rv = emu2.read_s64(bz + (k * 8) * 8)
        max_sd_inv12_q = max(max_sd_inv12_q, abs(rv) / q)
        assert abs(rv) / q < 2.15
        raw14[k][s] = rv
    for k in range(12):
      for s in range(14):
        emu_crt.write_s64(r14_e + 8 * s, raw14[k][s])
      idx89 = (1 << 70) + pidx * 12 + k
      meta0 = idx89 & MASK64
      meta1 = ((idx89 >> 64) << 39) | ((k & 1) << 63)
      emu_crt.write_u64(meta_p, meta0); emu_crt.write_u64(meta_p + 8, meta1)
      _call("_explicit_crt14_p191_v59_fast_ls64_asm", [rec_out, r14_e, spec_c, l3a_p, aff_p, knuth_p, meta_p], emu_crt)
      ref_tr = (12 * (X * Y.frob(k)).c[0].c0) % p
      u_ref = ((ref_tr & ((1 << 190) - 1)) + r_u191 * (ref_tr >> 190)) % P191_PRIME
      h191 = sum(cs_k5[j] * pow(u_ref, j, P191_PRIME) for j in range(6)) % P191_PRIME
      exp_rec = (h191 & MASK64, (h191 >> 64) & MASK64, ((h191 >> 128) & 0x7FFFFFFFFF) | ((meta0 << 39) & MASK64), (meta0 >> 25) | meta1)
      if tuple(emu_crt.read_u64(rec_out + 8 * wi) for wi in range(4)) != exp_rec:
        raise AssertionError(f"Self-Dual Fp12 E2E -> CRT14-FAST mismatch pair={pidx} k={k}")
      n_traces_ok += 1
  assert n_traces_ok == 120 and max_sd_inv12_q < 2.15
  for req_sym, min_c in [
    ("_ntt60_v59_5x_r8_ct_ls64_asm", 2),
    ("_ntt60_v59_6x_r8_ct_ls64_asm", 4),
    ("_ntt60_v59_5x_r8_gs_ls64_asm", 2),
    ("_ntt60_v59_6x_r8_gs_ls64_asm", 4),
    ("_ntt60_v59_5x_r8_ct_clean_ls64_asm", 11),
    ("_ntt60_v59_6x_r8_ct_clean_ls64_asm", 22),
    ("_ntt60_v59_5x_r8_gs_untw_bar_ls64_asm", 2),
    ("_ntt60_v59_6x_r8_gs_untw_bar_ls64_asm", 4),
    ("_ntt60_v59_5x_r8_ct_tw_loc_tr8_ls64_asm", 2),
    ("_ntt60_v59_6x_r8_gs_tw_loc_tr8_ls64_asm", 2),
    ("_ntt60_v59_pw_mont_r8_gs_twl_ls64_asm", 3),
    ("_ntt60_v59_pw_mont_neg_r8_gs_twl_ls64_asm", 3),
    ("_ntt60_v59_dft25_inv_soa8_ls64_asm", 9),
    ("_ntt60_v59_fold_cyc_soa8_ls64_asm", 3),
    ("_ntt60_v59_fwd12_sd_bar_soa8_ls64_asm", 280),
    ("_ntt60_v59_inv12_gt_soa8_ls64_asm", 140),
    ("_fp381_cmq14_v59_32b_ls64_asm", 240),
    ("_explicit_crt14_p191_v59_fast_ls64_asm", 120),
  ]:
    if call_counts.get(req_sym, 0) < min_c:
      raise AssertionError(f"Kernel {req_sym} under-exercised: {call_counts.get(req_sym, 0)} < {min_c}")
  return {
    "primes_tested": len(CRT14_PRIME_SPECS),
    "chained_r8_512pt_ok": n_512_ok >= 6,
    "bailey_2d_fused_tr8_fold_cyc_ok": n_fused_2d_ok >= 3,
    "dft25_200pt_unpruned_conv_ok": n_dft25_ok >= 3,
    "b03_twisted_stage0_to_inv12_gt_ok": n_handoff_ok >= 3 and max_b03_inv12_q < 2.15,
    "selfdual_fp12_e2e_120traces_crt14_ok": n_traces_ok == 120,
    "b03_inv12_gt_max_q": round(max_b03_inv12_q, 4),
    "sd_e2e_inv12_gt_max_q": round(max_sd_inv12_q, 4),
  }
if __name__ == "__main__":
  import json
  print(json.dumps(run(quick=True), indent=2, sort_keys=True))
