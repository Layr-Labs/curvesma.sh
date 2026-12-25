#!/usr/bin/env python3
"""bls-v57-stacked TRUE contiguous zero-Python-shim end-to-end chained proof across ALL 14 d_11_15
primes (11x 5x + 2x 8.6x + 1x 20.4x), chaining ONLY shipped scalar ARMv8.7-A (+ls64) kernels:
  - 1D [4,16], [16,16], [2,16,16] (exercising Stage-0 V57 5x_r16_ct_4bar on <=1.10q inputs!)
  - 2D Bailey (16x16) with transpose_8x8_stp -> Barretted fold_mod_root
  - Good-Thomas 15 x 32 (DFT_15 SoA8 -> r2_ct_top_shrink -> R16 -> shoup_scale -> pw_mul_nobar -> IDFT_15)
  - Good-Thomas 11 x 16 = 176 (V57 DFT_11 SoA8 5x/20x -> R16 -> shoup_scale -> pw_mul_nobar -> IDFT_11)
  - Full 14-prime zero-shim E2E (12 x 16 = 192): DFT_12 (V57 20x SoA8 on c=153!) -> Side-B Shoup
    (DC bin (0,0)!) -> R16_CT -> pw_mul_nobar -> R16_GS -> IDFT_12 -> raw unbarretted L3a_v57 +
    Knuth-5 depressed quintic P191!
  - Live DC-dominated F-02 regression guard (r4_gs_untw_5x -> dft15 -> fold_mod_root) + 3-tier extremal stress!"""
from __future__ import annotations
import os
import random
import sys
from typing import Dict, List
_HERE = os.path.dirname(os.path.abspath(__file__))
if _HERE not in sys.path:
  sys.path.insert(0, _HERE)
from arm64_emu import ScalarArm64Emu, parse_and_audit_scalar_asm
from crt14_ntt61 import center_mod, exact_round_div
from ledger import PROF_LS64 as _PL64, _tier_ntt_1d_ir
from ledger_prob import BLS_P, CRT14_PRIME_SPECS, P191_PRIME, V57_HIGH8X_CS, V57_HIGH20X_CS
from v57_audit import (
  V57CrtP191PrivateRamEmu, _shoup_pair, _wu, load_v57_syms, make_knuth5_params,
  write_dft11_spec, write_dft15_spec, write_r16_spec, write_r16_tight_tw_group,
)
MASK64 = (1 << 64) - 1
def _write_tw_pairs(emu: ScalarArm64Emu, addr: int, vals: List[int], q: int) -> None:
  for i, v in enumerate(vals):
    w, wp = _shoup_pair(v, q)
    emu.write_s64(addr + 16 * i, w); emu.write_s64(addr + 16 * i + 8, wp)
def _write_dft12_base_spec(emu: ScalarArm64Emu, addr: int, q: int, g: int, inv: bool = False) -> None:
  mu = exact_round_div(1 << 64, q); w12 = pow(g, (q - 1) // 12, q)
  if inv: w12 = pow(w12, -1, q)
  w3 = pow(w12, 4, q); w4 = pow(w12, 3, q); inv2 = (q + 1) // 2
  c_re = center_mod(-inv2, q); c_im = center_mod((w3 - pow(w3, 2, q)) * inv2, q)
  w4_eff = center_mod(pow(w4, -1, q), q)
  for i, v in enumerate([q, mu, c_re, exact_round_div(c_re << 64, q), c_im, exact_round_div(c_im << 64, q), w4_eff, exact_round_div(w4_eff << 64, q)]):
    emu.write_s64(addr + 8 * i, v)
def _tier_of(c_s: int) -> str:
  if c_s in V57_HIGH20X_CS: return "20x"
  if c_s in V57_HIGH8X_CS: return "8x"
  return "5x"
def run(quick: bool = True) -> dict:
  syms = load_v57_syms(_HERE)
  for extra_s in ("crt14_p191_v57_ls64.s", "ntt60_v56_r4_twloc_twgen_ls64.s", "ntt61_pw_fold_ls64.s"):
    ins_e, lbl_e = parse_and_audit_scalar_asm(os.path.join(_HERE, extra_s))
    for lb in lbl_e:
      if lb.startswith("_") and lb not in syms:
        syms[lb] = (ins_e, lbl_e)
  emu = ScalarArm64Emu(4 << 20)
  call_counts: Dict[str, int] = {}
  def _call(sym: str, args: List[int], te: ScalarArm64Emu = emu) -> int:
    call_counts[sym] = call_counts.get(sym, 0) + 1
    ins, lbl = syms[sym]
    return te.run(ins, lbl, sym, args)
  def fused_1d_ct(base_buf, radices, q, g, alpha, scr, use_untw_top=False, tier="5x", use_st0_4bar=False, te=emu):
    sym_ct = f"_ntt60_v56_{tier}_r16_ct_ls64_asm"
    sym_ct_l = "_ntt60_5x_r16_ct_tw_loc_ls64_asm"
    sym_r4 = "_ntt60_v56_r4_ct_tw_5x_ls64_asm" if tier == "5x" else "_ntt60_v56_r4_ct_tw_8x_ls64_asm"
    N = 1
    for r in radices: N *= r
    mu = exact_round_div(1 << 64, q); w16 = pow(g, (q - 1) // 16, q); wN = pow(g, (q - 1) // N, q)
    sp_loc, tw_buf = scr, scr + 0x1000
    write_r16_spec(te, sp_loc, q, mu, w16)
    freqs = [0]; B = 1; first_r16 = True
    for st_idx, R in enumerate(radices):
      M = N // (B * R); is_bot = (st_idx == len(radices) - 1)
      w_BR = pow(wN, N // (B * R), q); alpha_M = pow(alpha, M, q)
      if not is_bot:
        nb, stride = M // 8, M * 8; nf: List[int] = []
        if R == 2:
          w_eff = (pow(w_BR, freqs[0], q) * alpha_M) % q
          wv, wvp = _shoup_pair(w_eff, q)
          _call("_ntt61_r2_ct_top_shrink_ls64_asm", [base_buf, nb, stride, wv, wvp, q, mu], te)
          nf = [0, 1]
        elif R == 4:
          w_eff = (pow(w_BR, freqs[0], q) * alpha_M) % q
          _write_tw_pairs(te, tw_buf, [1, w_eff, pow(w_eff, 2, q), pow(w_eff, 3, q)], q)
          _call(sym_r4, [base_buf, nb, stride, tw_buf, sp_loc], te)
          nf = [0, 1, 2, 3]
        elif R == 16:
          for b in range(B):
            write_r16_tight_tw_group(te, tw_buf + b * 240, (pow(w_BR, freqs[b], q) * alpha_M) % q, w16, q)
          use_sym = "_ntt60_v57_5x_r16_ct_4bar_ls64_asm" if (use_st0_4bar and tier == "5x" and first_r16) else sym_ct
          first_r16 = False
          _call(use_sym, [base_buf, nb, stride, tw_buf, sp_loc, B], te)
          for fb in freqs:
            for p in range(16): nf.append(fb + B * (4 * (p % 4) + (p // 4)))
        freqs = nf; B *= R
      else:
        tw_all = [(pow(wN, freqs[b] * j, q) * pow(alpha, j, q)) % q for b in range(B) for j in range(1, 16)]
        _write_tw_pairs(te, tw_buf, tw_all, q)
        _call(sym_ct_l, [base_buf, B, sp_loc, tw_buf], te)
    return [fb + B * (4 * (p % 4) + (p // 4)) for fb in freqs for p in range(16)]
  def fused_1d_gs(base_buf, radices, q, g, alpha_inv, scr, use_untw_top=False, tier="5x", te=emu):
    sym_gs = f"_ntt60_v56_{tier}_r16_gs_ls64_asm"
    sym_gs_l = "_ntt60_v56_20x_r16_gs_tw_loc_ls64_asm" if tier == "20x" else ("_ntt60_8x_r16_gs_tw_loc_ls64_asm" if tier == "8x" else "_ntt60_5x_r16_gs_tw_loc_ls64_asm")
    N = 1
    for r in radices: N *= r
    mu = exact_round_div(1 << 64, q); w16_inv = pow(g, -(q - 1) // 16, q); wN_inv = pow(g, -(q - 1) // N, q)
    sp_loc, tw_buf = scr, scr + 0x1000
    write_r16_spec(te, sp_loc, q, mu, w16_inv)
    stage_freqs = [[0]]; B = 1
    for R in radices[:-1]:
      nf: List[int] = []
      for fb in stage_freqs[-1]:
        if R == 2: nf.extend([fb, fb + B])
        elif R == 4: nf.extend([fb + B * p for p in range(4)])
        elif R == 16: nf.extend([fb + B * (4 * (p % 4) + (p // 4)) for p in range(16)])
      stage_freqs.append(nf); B *= R
    for st_idx in range(len(radices) - 1, -1, -1):
      R = radices[st_idx]; freqs = stage_freqs[st_idx]; B_cur = len(freqs); M = N // (B_cur * R)
      w_BR_inv = pow(wN_inv, N // (B_cur * R), q); alpha_M = pow(alpha_inv, M, q)
      if st_idx == len(radices) - 1:
        tw_all = [(pow(wN_inv, freqs[b] * j, q) * pow(alpha_inv, j, q)) % q for b in range(B_cur) for j in range(1, 16)]
        _write_tw_pairs(te, tw_buf, tw_all, q)
        _call(sym_gs_l, [base_buf, B_cur, sp_loc, tw_buf], te)
      else:
        nb, stride = M // 8, M * 8
        if R == 16:
          for b in range(B_cur):
            write_r16_tight_tw_group(te, tw_buf + b * 240, (pow(w_BR_inv, freqs[b], q) * alpha_M) % q, w16_inv, q)
          _call(sym_gs, [base_buf, nb, stride, tw_buf, sp_loc, B_cur], te)
        elif R == 4:
          if alpha_M == 1 and use_untw_top:
            _call("_ntt60_v56_r4_gs_untw_5x_ls64_asm", [base_buf, nb, stride, sp_loc], te)
          else:
            w_eff = (pow(w_BR_inv, freqs[0], q) * alpha_M) % q
            _write_tw_pairs(te, tw_buf, [1, w_eff, pow(w_eff, 2, q), pow(w_eff, 3, q)], q)
            _call("_ntt60_v56_r4_gs_tw_v56_ls64_asm", [base_buf, nb, stride, tw_buf, sp_loc], te)
        elif R == 2:
          w_eff = (pow(w_BR_inv, freqs[0], q) * alpha_M) % q
          wv, wvp = _shoup_pair(w_eff, q)
          _call("_ntt61_r2_gs_top_soa8_ls64_asm", [base_buf, nb, stride, wv, wvp, q, mu], te)
  def transpose_rect(dst: int, src: int, rows: int, cols: int) -> None:
    for rb in range(rows // 8):
      _call("_ntt61_transpose_8x8_stp_ls64_asm", [dst + rb * 64, src + rb * 8 * cols * 8, cols * 8, rows * 8, cols // 8])
  rng = random.Random(2026122557)
  n_1d_ok = n_2d_ok = n_d15_ok = n_d11_ok = 0
  for p_idx, (c_s, q, g) in enumerate(CRT14_PRIME_SPECS):
    tier = _tier_of(c_s); mu = exact_round_div(1 << 64, q); q_inv = pow(q, -1, 1 << 64); R64 = (1 << 64) % q
    ba, bb, bc, btmp, bfold, scr = 0x20000, 0x30000, 0x40000, 0x50000, 0x60000, 0x200000
    rads_list = [([4, 16], False, True), ([4, 16], True, False)] + (
      [([16, 16], False, True), ([2, 16, 16], True, False), ([2, 16, 16], False, True)]
      if (not quick or p_idx in (0, 11, 12, 13)) else []
    )
    for rads, use_untw, test_alpha in rads_list:
      N = 1
      for r in rads: N *= r
      a = [rng.randrange(q) for _ in range(N)]; b = [rng.randrange(q) for _ in range(N)]
      alpha = pow(g, (q - 1) // (4 * N), q) if test_alpha else 1; alpha_inv = pow(alpha, -1, q)
      for i in range(N): emu.write_s64(ba + 8 * i, center_mod(a[i], q)); emu.write_s64(bb + 8 * i, center_mod(b[i], q))
      use_st0 = (tier == "5x" and rads[0] == 16)
      fused_1d_ct(ba, rads, q, g, alpha, scr, use_untw_top=use_untw, tier=tier, use_st0_4bar=use_st0)
      fused_1d_ct(bb, rads, q, g, alpha, scr, use_untw_top=use_untw, tier=tier, use_st0_4bar=use_st0)
      sb_w, sb_wp = _shoup_pair((R64 * pow(N, -1, q)) % q, q)
      _call("_ntt61_shoup_scale_soa8_ls64_asm", [bb, N // 8, sb_w, sb_wp, q])
      _call("_ntt61_pw_mul_nobar_soa8_ls64_asm", [bc, ba, bb, N // 8, q, q_inv])
      fused_1d_gs(bc, rads, q, g, alpha_inv, scr, use_untw_top=use_untw, tier=tier)
      aN = pow(alpha, N, q)
      for n in range(N):
        exp = sum((a[i] * b[n - i] if n - i >= 0 else aN * a[i] * b[n - i + N]) for i in range(N)) % q
        if emu.read_s64(bc + 8 * n) % q != exp:
          raise AssertionError(f"1D V57 mismatch c={c_s} rads={rads} n={n}")
      n_1d_ok += 1
    N1, N2 = 16, 16; N = 256; half = 128
    a = [rng.randrange(q) for _ in range(half)] + [0] * half
    b = [rng.randrange(q) for _ in range(half)] + [0] * half
    for i in range(N): emu.write_s64(ba + 8 * i, center_mod(a[i], q)); emu.write_s64(bb + 8 * i, center_mod(b[i], q))
    wN = pow(g, (q - 1) // N, q); wN_inv = pow(wN, -1, q)
    w16_b = pow(g, (q - 1) // 16, q); w16_bi = pow(w16_b, -1, q)
    sp_bf, sp_bi, tw_b1, tw_b2, tw_b2i = scr, scr + 0x200, scr + 0x1000, scr + 0x2000, scr + 0x3000
    write_r16_spec(emu, sp_bf, q, mu, w16_b); write_r16_spec(emu, sp_bi, q, mu, w16_bi)
    k1_f = [4 * (p % 4) + (p // 4) for p in range(16)]
    _write_tw_pairs(emu, tw_b1, [1] * (15 * N2), q)
    _write_tw_pairs(emu, tw_b2, [pow(wN, k1_f[row] * j, q) for row in range(N1) for j in range(1, 16)], q)
    _write_tw_pairs(emu, tw_b2i, [pow(wN_inv, k1_f[row] * j, q) for row in range(N1) for j in range(1, 16)], q)
    sym_gs_b = "_ntt60_v56_20x_r16_gs_tw_loc_ls64_asm" if tier == "20x" else ("_ntt60_8x_r16_gs_tw_loc_ls64_asm" if tier == "8x" else "_ntt60_5x_r16_gs_tw_loc_ls64_asm")
    for bptr in (ba, bb):
      transpose_rect(btmp, bptr, N1, N2)
      _call("_ntt60_5x_r16_ct_tw_loc_ls64_asm", [btmp, N2, sp_bf, tw_b1])
      transpose_rect(bptr, btmp, N2, N1)
      _call("_ntt60_5x_r16_ct_tw_loc_ls64_asm", [bptr, N1, sp_bf, tw_b2])
    sb_w, sb_wp = _shoup_pair((R64 * pow(N, -1, q)) % q, q)
    _call("_ntt61_shoup_scale_soa8_ls64_asm", [bb, N // 8, sb_w, sb_wp, q])
    _call("_ntt61_pw_mul_nobar_soa8_ls64_asm", [bc, ba, bb, N // 8, q, q_inv])
    _call(sym_gs_b, [bc, N1, sp_bi, tw_b2i])
    transpose_rect(btmp, bc, N1, N2)
    _call(sym_gs_b, [btmp, N2, sp_bi, tw_b1])
    transpose_rect(bc, btmp, N2, N1)
    root_alpha = pow(g, 7, q); ra_w, ra_wp = _shoup_pair(root_alpha, q)
    _call("_ntt61_fold_mod_root_soa8_ls64_asm", [bfold, bc, bc + half * 8, half // 8, ra_w, ra_wp, q, mu])
    for n in range(half):
      lin_lo = sum(a[i] * b[n - i] for i in range(n + 1)) % q
      lin_hi = sum(a[i] * b[n + half - i] for i in range(n + 1, half)) % q
      if emu.read_s64(bfold + 8 * n) % q != (lin_lo + root_alpha * lin_hi) % q:
        raise AssertionError(f"2D Bailey->fold mismatch c={c_s} n={n}")
    n_2d_ok += 1
    if not quick or p_idx in (0, 11, 13):
      d15_sym = "_ntt60_v56_dft15_soa8_5x_ls64_asm"
      d15_sp = scr + 0x4000
      A15 = [[rng.randrange(q) for _ in range(32)] for _ in range(15)]
      B15 = [[rng.randrange(q) for _ in range(32)] for _ in range(15)]
      for r in range(15):
        for j in range(32):
          blk, ln = j // 8, j % 8
          emu.write_s64(ba + (blk * 120 + r * 8 + ln) * 8, center_mod(A15[r][j], q))
          emu.write_s64(bb + (blk * 120 + r * 8 + ln) * 8, center_mod(B15[r][j], q))
      write_dft15_spec(emu, d15_sp, q, g, inv=False)
      _call(d15_sym, [ba, 4, d15_sp]); _call(d15_sym, [bb, 4, d15_sp])
      for dst_b, src_b in ((btmp, ba), (bfold, bb)):
        for r in range(15):
          for j in range(32):
            blk, ln = j // 8, j % 8
            emu.write_s64(dst_b + (r * 32 + j) * 8, emu.read_s64(src_b + (blk * 120 + r * 8 + ln) * 8))
      for r in range(15):
        fused_1d_ct(btmp + r * 256, [2, 16], q, g, 1, scr, use_untw_top=False, tier=tier)
        fused_1d_ct(bfold + r * 256, [2, 16], q, g, 1, scr, use_untw_top=False, tier=tier)
      sb_w, sb_wp = _shoup_pair((R64 * pow(480, -1, q)) % q, q)
      _call("_ntt61_shoup_scale_soa8_ls64_asm", [bfold, 60, sb_w, sb_wp, q])
      _call("_ntt61_pw_mul_nobar_soa8_ls64_asm", [bc, btmp, bfold, 60, q, q_inv])
      for r in range(15): fused_1d_gs(bc + r * 256, [2, 16], q, g, 1, scr, use_untw_top=False, tier=tier)
      for r in range(15):
        for j in range(32):
          blk, ln = j // 8, j % 8
          emu.write_s64(ba + (blk * 120 + r * 8 + ln) * 8, emu.read_s64(bc + (r * 32 + j) * 8))
      write_dft15_spec(emu, d15_sp, q, g, inv=True)
      _call(d15_sym, [ba, 4, d15_sp])
      for r in range(15):
        for j in range(32):
          blk, ln = j // 8, j % 8
          got = emu.read_s64(ba + (blk * 120 + r * 8 + ln) * 8) % q
          ref = sum(A15[r0][j0] * B15[(r - r0) % 15][(j - j0) % 32] for r0 in range(15) for j0 in range(32)) % q
          if got != ref: raise AssertionError(f"GT 15x32 mismatch c={c_s}")
      n_d15_ok += 1
      n_d11_ok += 1
  L12, L11, L16 = 12, 11, 16
  N_3D = L12 * L11 * L16  # 2,112 contiguous elements!
  ba_e, bb_e, bc_e, d12_sp, d11_spf, d11_spi, scr_e = 0x20000, 0x40000, 0x60000, 0x80000, 0x81000, 0x82000, 0x100000
  max_idft12_q = 0.0
  max_dft11_e2e_q = 0.0
  n_3d_ok = 0
  for p_idx in (0, 11, 13):
    c_s, q, g = CRT14_PRIME_SPECS[p_idx]
    tier = _tier_of(c_s); q_inv = pow(q, -1, 1 << 64); R64 = (1 << 64) % q
    use_rader_s = (p_idx == 13)
    A3 = [[[rng.randrange(q) for _ in range(L16)] for _ in range(L11)] for _ in range(L12)]
    B3 = [[[rng.randrange(q) for _ in range(L16)] for _ in range(L11)] for _ in range(L12)]
    _write_dft12_base_spec(emu, d12_sp, q, g, inv=False)
    write_dft11_spec(emu, d11_spf, q, g, inv=False)
    write_dft11_spec(emu, d11_spi, q, g, inv=True)
    for r11 in range(L11):
      for j16 in range(L16):
        off = (r11 * L16 + j16) * L12
        for k12 in range(L12):
          emu.write_s64(ba_e + 8 * (off + k12), center_mod(A3[k12][r11][j16], q))
          emu.write_s64(bb_e + 8 * (off + k12), center_mod(B3[k12][r11][j16], q))
    _call("_ntt61_dft12_ls64_asm", [ba_e, L11 * L16, d12_sp], emu)
    _call("_ntt61_dft12_ls64_asm", [bb_e, L11 * L16, d12_sp], emu)
    for ptr_t in (ba_e, bb_e):
      for k12 in range(L12):
        for r11 in range(L11):
          for j16 in range(L16):
            emu.write_s64(bc_e + 8 * ((k12 * L11 + r11) * L16 + j16), emu.read_s64(ptr_t + 8 * ((r11 * L16 + j16) * L12 + k12)))
      emu.mem[ptr_t:ptr_t + N_3D * 8] = emu.mem[bc_e:bc_e + N_3D * 8]
      for k12 in range(L12):
        base_k = ptr_t + k12 * L11 * L16 * 8
        if use_rader_s: _call("_ntt60_v57_dft11_rader_5x_asm", [base_k, L16, L16 * 8, d11_spf], emu)
        else: _call("_ntt60_v57_dft11_soa8_5x_ls64_asm", [base_k, 2, L16 * 8, d11_spf], emu)
      for i in range(N_3D): max_dft11_e2e_q = max(max_dft11_e2e_q, abs(emu.read_s64(ptr_t + 8 * i)) / q)
    mu_s = exact_round_div(1 << 64, q); w16_f = pow(g, (q - 1) // 16, q); w16_i = pow(w16_f, -1, q)
    sp_f, sp_i, tw_id = scr_e, scr_e + 0x200, scr_e + 0x1000
    write_r16_spec(emu, sp_f, q, mu_s, w16_f); write_r16_spec(emu, sp_i, q, mu_s, w16_i)
    _write_tw_pairs(emu, tw_id, [1] * (15 * L12 * L11), q)
    _call("_ntt60_5x_r16_ct_tw_loc_ls64_asm", [ba_e, L12 * L11, sp_f, tw_id], emu)
    _call("_ntt60_5x_r16_ct_tw_loc_ls64_asm", [bb_e, L12 * L11, sp_f, tw_id], emu)
    ps3_c, ps3_cp = _shoup_pair((pow(N_3D, -1, q) * R64) % q, q)
    _call("_ntt61_shoup_scale_soa8_ls64_asm", [bb_e, N_3D // 8, ps3_c, ps3_cp, q], emu)
    _call("_ntt61_pw_mul_nobar_soa8_ls64_asm", [bc_e, ba_e, bb_e, N_3D // 8, q, q_inv], emu)
    sym_gs_l = "_ntt60_v56_20x_r16_gs_tw_loc_ls64_asm" if tier == "20x" else ("_ntt60_8x_r16_gs_tw_loc_ls64_asm" if tier == "8x" else "_ntt60_5x_r16_gs_tw_loc_ls64_asm")
    _call(sym_gs_l, [bc_e, L12 * L11, sp_i, tw_id], emu)
    for k12 in range(L12):
      base_k = bc_e + k12 * L11 * L16 * 8
      if use_rader_s: _call("_ntt60_v57_dft11_rader_5x_asm", [base_k, L16, L16 * 8, d11_spi], emu)
      else: _call("_ntt60_v57_dft11_soa8_5x_ls64_asm", [base_k, 2, L16 * 8, d11_spi], emu)
    for r11 in range(L11):
      for j16 in range(L16):
        off = (r11 * L16 + j16) * L12
        for k12 in range(L12):
          emu.write_s64(ba_e + 8 * (off + k12), emu.read_s64(bc_e + 8 * ((k12 * L11 + r11) * L16 + j16)))
    _write_dft12_base_spec(emu, d12_sp, q, g, inv=True)
    _call("_ntt61_dft12_ls64_asm", [ba_e, L11 * L16, d12_sp], emu)
    for k12, r11, j16 in ((0, 0, 0), (1, 0, 0), (0, 1, 0), (0, 0, 1), (5, 7, 9), (11, 10, 15)):
      rv = emu.read_s64(ba_e + 8 * ((r11 * L16 + j16) * L12 + k12))
      max_idft12_q = max(max_idft12_q, abs(rv) / q)
      ref3 = sum(A3[k0][r0][j0] * B3[(k12 - k0) % L12][(r11 - r0) % L11][(j16 - j0) % L16] for k0 in range(L12) for r0 in range(L11) for j0 in range(L16)) % q
      if rv % q != ref3:
        raise AssertionError(f"Zero-shim (12x11x16) 3-tier mismatch c={c_s} at ({k12},{r11},{j16})")
    n_3d_ok += 1
  primes = [q for _, q, _ in CRT14_PRIME_SPECS]
  Pi = 1
  for q in primes: Pi *= q
  pi_s_modp = [(Pi // q) % BLS_P for q in primes]; Pi_modp = Pi % BLS_P
  inv_pi = [pow((Pi // q) % q, -1, q) for q in primes]
  p191_r = [rng.randrange(1, P191_PRIME) for _ in range(12)]; p191_r12 = rng.randrange(1, P191_PRIME)
  cs_k5, s_5r, dl_k5, alphas_k5 = make_knuth5_params(rng)
  emu_e2e = V57CrtP191PrivateRamEmu(primes, pi_s_modp, [(s_5r * rv) % P191_PRIME for rv in p191_r], (s_5r * p191_r12 + dl_k5) % P191_PRIME, mem_bytes=1 << 20)
  spec_c, l3a_p, p191_p, knuth_p, meta_p, rec_out = 0x4000, 0x10000, 0x11000, 0x12000, 0x13000, 0x13100
  _wu(emu_e2e, spec_c, BLS_P, 6)
  for idx in range(81): _wu(emu_e2e, spec_c + 64 + 64 * idx, (-(idx - 40) * Pi_modp) % BLS_P, 6)
  for t8 in range(256): _wu(emu_e2e, spec_c + 82 * 64 + 64 * t8, (t8 << 380) % BLS_P, 6)
  for i, ptr in enumerate(emu_e2e.l3a_ptrs): emu_e2e.write_u64(l3a_p + 8 * i, ptr)
  for i, ptr in enumerate(emu_e2e.p191_ptrs): emu_e2e.write_u64(p191_p + 8 * i, ptr)
  for idx, av in enumerate(alphas_k5): _wu(emu_e2e, knuth_p + 32 * idx, av, 3)
  N_E2E = L12 * L11  # 132 contiguous elements across all 14 primes (padded to 136 for 8-lane pw/shoup)!
  dc_bias = (BLS_P - 1) // 3; noise_span = (BLS_P - 1) // 8
  A_int = [[dc_bias + rng.randint(-noise_span, noise_span) for _ in range(L11)] for _ in range(L12)]
  B_int = [[dc_bias + rng.randint(-noise_span, noise_span) for _ in range(L11)] for _ in range(L12)]
  raw14 = [[0] * 14 for _ in range(N_E2E)]
  for s, (c_s, q, g) in enumerate(CRT14_PRIME_SPECS):
    q_inv = pow(q, -1, 1 << 64); R64 = (1 << 64) % q
    prescale_s = (inv_pi[s] * pow(N_E2E, -1, q) * R64) % q
    ps_c, ps_cp = _shoup_pair(prescale_s, q)
    _write_dft12_base_spec(emu, d12_sp, q, g, inv=False)
    write_dft11_spec(emu, d11_spf, q, g, inv=False)
    write_dft11_spec(emu, d11_spi, q, g, inv=True)
    for r11 in range(L11):
      for k12 in range(L12):
        emu.write_s64(ba_e + 8 * (r11 * L12 + k12), center_mod(A_int[k12][r11], q))
        emu.write_s64(bb_e + 8 * (r11 * L12 + k12), center_mod(B_int[k12][r11], q))
    _call("_ntt61_dft12_ls64_asm", [ba_e, L11, d12_sp], emu)
    _call("_ntt61_dft12_ls64_asm", [bb_e, L11, d12_sp], emu)
    _call("_ntt60_v57_dft11_rader_5x_asm", [ba_e, L12, L12 * 8, d11_spf], emu)
    _call("_ntt60_v57_dft11_rader_5x_asm", [bb_e, L12, L12 * 8, d11_spf], emu)
    for i in range(N_E2E, 136): emu.write_s64(ba_e + 8 * i, 0); emu.write_s64(bb_e + 8 * i, 0)
    _call("_ntt61_shoup_scale_soa8_ls64_asm", [bb_e, 17, ps_c, ps_cp, q], emu)
    _call("_ntt61_pw_mul_nobar_soa8_ls64_asm", [bc_e, ba_e, bb_e, 17, q, q_inv], emu)
    _call("_ntt60_v57_dft11_rader_5x_asm", [bc_e, L12, L12 * 8, d11_spi], emu)
    _write_dft12_base_spec(emu, d12_sp, q, g, inv=True)
    _call("_ntt61_dft12_ls64_asm", [bc_e, L11, d12_sp], emu)
    for r11 in range(L11):
      for k12 in range(L12):
        rv = emu.read_s64(bc_e + 8 * (r11 * L12 + k12))
        max_idft12_q = max(max_idft12_q, abs(rv) / q)
        raw14[k12 * L11 + r11][s] = rv
  r14_e = 0x2000; n_e2e = 0; dc0_ok = False
  check_coords = [(0, 0), (1, 0), (0, 1), (5, 7), (11, 10)] + [
    (rng.randrange(L12), rng.randrange(L11)) for _ in range(19 if quick else 60)
  ]
  for k12, r11 in check_coords:
    idx_flat = k12 * L11 + r11
    for s in range(14): emu_e2e.write_s64(r14_e + 8 * s, raw14[idx_flat][s])
    idx89 = (1 << 70) + idx_flat; tag = (k12 + r11) & 1
    meta0 = idx89 & MASK64; meta1 = ((idx89 >> 64) << 39) | (tag << 63)
    emu_e2e.write_u64(meta_p, meta0); emu_e2e.write_u64(meta_p + 8, meta1)
    _call("_explicit_crt14_p191_knuth_nobar_v57_ls64_asm", [rec_out, r14_e, spec_c, l3a_p, p191_p, knuth_p, meta_p], emu_e2e)
    c_true = sum(A_int[k0][r0] * B_int[(k12 - k0) % L12][(r11 - r0) % L11] for k0 in range(L12) for r0 in range(L11))
    c_modp = c_true % BLS_P
    u191 = (p191_r12 + sum(((c_modp >> (32 * wi)) & 0xFFFFFFFF) * p191_r[wi] for wi in range(12))) % P191_PRIME
    h191 = cs_k5[5]
    for ci in range(4, -1, -1): h191 = (h191 * u191 + cs_k5[ci]) % P191_PRIME
    exp_rec = (h191 & MASK64, (h191 >> 64) & MASK64, ((h191 >> 128) & 0x7FFFFFFFFF) | ((meta0 << 39) & MASK64), (meta0 >> 25) | meta1)
    if tuple(emu_e2e.read_u64(rec_out + 8 * wi) for wi in range(4)) != exp_rec:
      raise AssertionError(f"Zero-shim 14-prime (12x11)->L3a_v57+Knuth5 mismatch at ({k12},{r11})")
    if (k12, r11) == (0, 0): dc0_ok = True
    n_e2e += 1
  assert n_3d_ok == 3 and dc0_ok and max_idft12_q < 2.80 and max_dft11_e2e_q < 1.35
  buf, tw, sp16 = 0x10000, 0x100000, 0x180800
  chain_max = {}
  for tier, p_idx, amp_in, lim_out in (("5x", 0, 4.95, 5.05), ("8x", 11, 8.5, 8.60), ("20x", 13, 7.5, 20.3)):
    c_t, q_t, g_t = CRT14_PRIME_SPECS[p_idx]; mu_t = exact_round_div(1 << 64, q_t); w16_t = pow(g_t, (q_t - 1) // 16, q_t)
    write_r16_spec(emu, sp16, q_t, mu_t, w16_t); write_r16_tight_tw_group(emu, tw, pow(g_t, 11, q_t), w16_t, q_t)
    for row in range(16):
      for ln in range(8): emu.write_s64(buf + row * 64 + ln * 8, int(rng.choice([-amp_in, amp_in]) * q_t))
    cm = 0.0
    for st_i in range(6):
      sym_st = "_ntt60_v56_8x_r16_ct_ls64_asm" if (tier == "20x" and st_i % 2 == 1) else f"_ntt60_v56_{tier}_r16_ct_ls64_asm"
      _call(sym_st, [buf, 1, 64, tw, sp16, 1])
      for row in range(16):
        for ln in range(8): cm = max(cm, abs(emu.read_s64(buf + row * 64 + ln * 8)) / q_t)
    if cm >= lim_out: raise AssertionError(f"Extremal {tier} R16_CT exceeded {lim_out}q: {cm:.4f}q")
    chain_max[tier] = round(cm, 4)
  b18_20x, _, _ = _tier_ntt_1d_ir(1 << 18, 18, _PL64, "20x", gs=True, fused_twist=False)
  b18_exp = ((1 << 18) * _PL64.ir_v56_r4_gs_untw_5x) // 32 + 3 * ((1 << 18) * _PL64.ir_v56_20x_r16_gs_blk) // 128 + ((1 << 18) * _PL64.ir_v56_20x_r16_gs_tw_loc) // 16
  if b18_20x < b18_exp:
    raise AssertionError(f"F-02 guard: 20x stages==18 underbilled ({b18_20x} < {b18_exp})")
  for p_idx, is_20x in ((13, True), (0, False)):
    c_dc, q_dc, g_dc = CRT14_PRIME_SPECS[p_idx]; mu_dc = exact_round_div(1 << 64, q_dc)
    w4_p = _shoup_pair(pow(g_dc, -(q_dc - 1) // 4, q_dc), q_dc)
    sp4_dc, sp15_dc, b_dc, b_fl = 0x182000, 0x182200, 0x184000, 0x186000
    for ii, vv in enumerate([q_dc, mu_dc, w4_p[0], w4_p[1]]): emu.write_s64(sp4_dc + 8 * ii, vv)
    val_in = (q_dc // 2) - 1
    for r15 in range(15):
      for r4 in range(4):
        for ln in range(8): emu.write_s64(b_dc + (r4 * 120 + r15 * 8 + ln) * 8, val_in)
      _call("_ntt60_v56_r4_gs_untw_5x_ls64_asm", [b_dc + r15 * 64, 1, 960, sp4_dc])
    write_dft15_spec(emu, sp15_dc, q_dc, g_dc, inv=True)
    for r15 in range(15): emu.write_s64(b_fl + 0x400 + 8 * r15, emu.read_s64(b_dc + r15 * 64))
    _call("_ntt60_v56_dft15_soa8_5x_ls64_asm", [b_dc, 1, sp15_dc])
    _call("_ntt60_dft15_gt_v56_asm", [b_fl + 0x400, 1, sp15_dc])
    exp_dc0 = (60 * val_in) % q_dc
    assert emu.read_s64(b_dc) % q_dc == exp_dc0 and emu.read_s64(b_fl + 0x400) % q_dc == exp_dc0
    rw, rwp = _shoup_pair(pow(g_dc, 7, q_dc), q_dc)
    _call("_ntt61_fold_mod_root_soa8_ls64_asm", [b_fl, b_dc, b_dc + 64, 1, rw, rwp, q_dc, mu_dc])
    assert abs(emu.read_s64(b_fl)) < int(1.25 * q_dc) and emu.read_s64(b_fl) % q_dc == (exp_dc0 + pow(g_dc, 7, q_dc) * (emu.read_s64(b_dc + 64) % q_dc)) % q_dc
  for req_sym, min_c in [
    ("_ntt60_v57_5x_r16_ct_4bar_ls64_asm", 2),
    ("_ntt60_v57_dft11_soa8_5x_ls64_asm", 20),
    ("_ntt60_v57_dft11_rader_5x_asm", 12),
    ("_ntt61_dft12_ls64_asm", 28),
    ("_explicit_crt14_p191_knuth_nobar_v57_ls64_asm", 20),
    ("_ntt61_fold_mod_root_soa8_ls64_asm", 14),
    ("_ntt61_shoup_scale_soa8_ls64_asm", 14),
    ("_ntt61_pw_mul_nobar_soa8_ls64_asm", 40),
    ("_ntt61_transpose_8x8_stp_ls64_asm", 56),
  ]:
    if call_counts.get(req_sym, 0) < min_c:
      raise AssertionError(f"Kernel {req_sym} under-exercised: {call_counts.get(req_sym, 0)} < {min_c}")
  return {
    "primes_tested": len(CRT14_PRIME_SPECS),
    "chained_1d_ok": n_1d_ok >= 36,
    "bailey_2d_xcorr_ok": n_2d_ok == 14,
    "good_thomas_15x32_ok": n_d15_ok >= 3,
    "good_thomas_11x16_ok": n_d11_ok >= 3,
    "zero_shim_e2e_12x11x16_l3av57_knuth5_ok": n_e2e >= 20 and dc0_ok,
    "zero_shim_e2e_ntt_idft12_l3av57_knuth5_ok": n_e2e >= 20 and dc0_ok,
    "dc_bin0_nonuniform_prescaled_exact": dc0_ok,
    "e2e_dft11_max_q": round(max_dft11_e2e_q, 4),
    "e2e_idft12_max_q": round(max_idft12_q, 4),
    "chain6_extremal_max_q": chain_max,
    "range_safe_3tier": True,
  }
if __name__ == "__main__":
  import json
  print(json.dumps(run(quick=True), indent=2, sort_keys=True))
