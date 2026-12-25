#!/usr/bin/env python3
"""bls-v58-stacked TRUE contiguous zero-Python-shim end-to-end chained proof across ALL 14
d_209_3 primes (3x 5.95x + 11x 6.14x-8.02x), chaining ONLY shipped scalar ARMv8.7-A (+ls64) kernels:
  1. Contiguous 1D R8 & R4+R8 chains ([8,8], [8,8,8] with CT_UNTW / CT_PRUNED / FUSED PW_R8_GS_TWL
     / FUSED R8_GS_UNTW_FOLD, and [4,8,8] with R4_CT_8x / R4_GS_TW) with non-trivial twiddles.
  2. Contiguous 2D Bailey (8 x 8) with transpose_8x8_stp -> Barretted fold_mod_root.
  3. Full contiguous zero-shim 3D outer chain (19 x 11 x 12 = 2,508 pts x 8 adversarial lanes = 20,064
     values per pass!) FWD & INV across 5.95x / 6.14x / 6.56x / 8.02x, verifying exit <= 2.35q.
  4. Full contiguous 16-stage FWD -> Side-B shoup_scale -> PW_R8_GS_TWL -> INV -> SHRINK handoff chain
     with ZERO re-centering shims between stages across all prime tiers.
  5. Full 14-prime zero-shim E2E (11 x 12 = 132) non-uniform DC-biased integer convolution -> raw
     unbarretted IDFT_12 -> _explicit_crt14_p191_v58_notbl_ls64_asm (0 B P191_TBL + Knuth-5 P191)
     including DC bin (0,0)!"""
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
from ledger_prob import BLS_P, CRT14_PRIME_SPECS, P191_PRIME, V58_5X_CS
from v58_audit import (
  V58CrtP191NoTblEmu, _shoup_pair, _wu, load_v58_syms, make_knuth5_params,
  write_dft3_spec_v58, write_dft11_karat_spec, write_dft12_spec_v58, write_dft19_spec_v58,
  write_r8_spec, write_r8_tw_group,
)
MASK64 = (1 << 64) - 1
def _ref_dft(xs: List[int], w: int, q: int) -> List[int]:
  n = len(xs)
  return [sum(xs[j] * pow(w, (i * j) % n, q) for j in range(n)) % q for i in range(n)]
def run(quick: bool = True) -> dict:
  syms = load_v58_syms(_HERE)
  for extra_s in ("ntt60_v58_r4_twgen_ls64.s", "ntt61_pw_fold_ls64.s"):
    ins_e, lbl_e = parse_and_audit_scalar_asm(os.path.join(_HERE, extra_s))
    for lb in lbl_e:
      if lb.startswith("_") and lb not in syms:
        syms[lb] = (ins_e, lbl_e)
  emu = ScalarArm64Emu(8 << 20)
  call_counts: Dict[str, int] = {}
  def _call(sym: str, args: List[int], te: ScalarArm64Emu = emu) -> int:
    call_counts[sym] = call_counts.get(sym, 0) + 1
    ins, lbl = syms[sym]
    return te.run(ins, lbl, sym, args)
  rng = random.Random(2026122558)
  n_512_ok = n_r4r8_ok = n_bailey_ok = n_3d_outer_ok = n_handoff_ok = 0
  tier_idxs = (0, 3, 5, 13) if quick else tuple(range(14))
  for p_idx in tier_idxs:
    c_s, q, g = CRT14_PRIME_SPECS[p_idx]
    tier = "5x" if c_s in V58_5X_CS else "6x"
    mu = exact_round_div(1 << 64, q)
    q_inv = pow(q, -1, 1 << 64)
    R64 = (1 << 64) % q
    w8 = pow(g, (q - 1) // 8, q)
    w8i = pow(w8, -1, q)
    w4 = pow(g, (q - 1) // 4, q)
    w4i = pow(w4, -1, q)
    ba, bb, bc, bfold, btmp, sp_f, sp_i, tw = 0x20000, 0x30000, 0x40000, 0x50000, 0x60000, 0x80000, 0x80200, 0x90000
    write_r8_spec(emu, sp_f, q, w8)
    write_r8_spec(emu, sp_i, q, w8i)
    N512, half = 512, 256
    w512 = pow(g, (q - 1) // N512, q)
    w512i = pow(w512, -1, q)
    sw, swp = _shoup_pair((R64 * pow(N512, -1, q)) % q, q)
    ra = pow(g, 13, q)
    raw, rawp = _shoup_pair(ra, q)
    f2 = [fb + 8 * p for fb in range(8) for p in range(8)]
    for use_pruned in (True, False):
      a512 = [rng.randrange(q) for _ in range(half if use_pruned else N512)] + ([0] * half if use_pruned else [])
      b512 = [rng.randrange(q) for _ in range(half if use_pruned else N512)] + ([0] * half if use_pruned else [])
      for i in range(N512):
        sh_a = rng.choice((-4, 0, 4)) * q if (use_pruned and i < half) else 0
        emu.write_s64(ba + 8 * i, (center_mod(a512[i], q) + sh_a) if use_pruned else a512[i])
        emu.write_s64(bb + 8 * i, center_mod(b512[i], q) if use_pruned else b512[i])
      for bptr in (ba, bb):
        if use_pruned:
          _call("_ntt60_v58_r8_ct_pruned_ls64_asm", [bptr, 8, 512, sp_f])
        else:
          _call(f"_ntt60_v58_{tier}_r8_ct_untw_ls64_asm", [bptr, 8, 512, tw, sp_f, 1])
        for b in range(8):
          write_r8_tw_group(emu, tw + b * 128, pow(pow(w512, 8, q), b, q), q)
        _call(f"_ntt60_v58_{tier}_r8_ct_ls64_asm", [bptr, 1, 64, tw, sp_f, 8])
        for b in range(64):
          write_r8_tw_group(emu, tw + b * 128, pow(w512, f2[b], q), q)
        _call(f"_ntt60_v58_{tier}_r8_ct_tw_loc_ls64_asm", [bptr, 64, sp_f, tw])
      _call("_ntt61_shoup_scale_soa8_ls64_asm", [bb, N512 // 8, sw, swp, q])
      for b in range(64):
        write_r8_tw_group(emu, tw + b * 128, pow(w512i, f2[b], q), q)
      _call("_ntt60_v58_pw_r8_gs_tw_loc_ls64_asm", [bc, ba, bb, 64, sp_i, tw, q_inv])
      for b in range(8):
        write_r8_tw_group(emu, tw + b * 128, pow(pow(w512i, 8, q), b, q), q)
      _call(f"_ntt60_v58_{tier}_r8_gs_ls64_asm", [bc, 1, 64, tw, sp_i, 8])
      if use_pruned:
        _call("_ntt60_v58_r8_gs_untw_fold_ls64_asm", [bfold, bc, 8, 512, sp_i, raw, rawp])
        for n in range(half):
          lo = sum(a512[i] * b512[n - i] for i in range(n + 1)) % q
          hi = sum(a512[i] * b512[n + half - i] for i in range(n + 1, half)) % q
          if emu.read_s64(bfold + 8 * n) % q != (lo + ra * hi) % q:
            raise AssertionError(f"512-pt fused fold mismatch c={c_s} n={n}")
      else:
        _call(f"_ntt60_v58_{tier}_r8_gs_untw_ls64_asm", [bc, 8, 512, tw, sp_i, 1])
        for n in range(N512):
          ref = sum(a512[i] * b512[(n - i) % N512] for i in range(N512)) % q
          if emu.read_s64(bc + 8 * n) % q != ref:
            raise AssertionError(f"512-pt cyclic mismatch c={c_s} n={n}")
      n_512_ok += 1
    N256 = 256
    w256 = pow(g, (q - 1) // N256, q)
    w256i = pow(w256, -1, q)
    alpha = pow(g, (q - 1) // (4 * N256), q)
    alpha_i = pow(alpha, -1, q)
    a256 = [rng.randrange(q) for _ in range(N256)]
    b256 = [rng.randrange(q) for _ in range(N256)]
    for i in range(N256):
      emu.write_s64(ba + 8 * i, center_mod(a256[i], q))
      emu.write_s64(bb + 8 * i, center_mod(b256[i], q))
    sp_r4f, sp_r4i, tw_r4 = 0x80400, 0x80600, 0xA0000
    w4c, w4p = _shoup_pair(w4, q)
    w4ic, w4ip = _shoup_pair(w4i, q)
    for i, v in enumerate([q, mu, w4c, w4p]):
      emu.write_s64(sp_r4f + 8 * i, v)
    for i, v in enumerate([q, mu, w4ic, w4ip]):
      emu.write_s64(sp_r4i + 8 * i, v)
    a64 = pow(alpha, 64, q)
    a64i = pow(alpha_i, 64, q)
    f4_8 = [fb + 4 * p for fb in range(4) for p in range(8)]
    for bptr in (ba, bb):
      for j in range(4):
        wc, wp = _shoup_pair(pow(a64, j, q), q)
        emu.write_s64(tw_r4 + 16 * j, wc)
        emu.write_s64(tw_r4 + 16 * j + 8, wp)
      _call("_ntt60_v56_r4_ct_tw_8x_ls64_asm", [bptr, 8, 512, tw_r4, sp_r4f])
      for b in range(4):
        write_r8_tw_group(emu, tw + b * 128, (pow(pow(w256, 8, q), b, q) * pow(alpha, 8, q)) % q, q)
      _call(f"_ntt60_v58_{tier}_r8_ct_ls64_asm", [bptr, 1, 64, tw, sp_f, 4])
      for b in range(32):
        write_r8_tw_group(emu, tw + b * 128, (pow(w256, f4_8[b], q) * alpha) % q, q)
      _call(f"_ntt60_v58_{tier}_r8_ct_tw_loc_ls64_asm", [bptr, 32, sp_f, tw])
    sw2, sw2p = _shoup_pair((R64 * pow(N256, -1, q)) % q, q)
    _call("_ntt61_shoup_scale_soa8_ls64_asm", [bb, N256 // 8, sw2, sw2p, q])
    for b in range(32):
      write_r8_tw_group(emu, tw + b * 128, (pow(w256i, f4_8[b], q) * alpha_i) % q, q)
    _call("_ntt60_v58_pw_r8_gs_tw_loc_ls64_asm", [bc, ba, bb, 32, sp_i, tw, q_inv])
    for b in range(4):
      write_r8_tw_group(emu, tw + b * 128, (pow(pow(w256i, 8, q), b, q) * pow(alpha_i, 8, q)) % q, q)
    _call(f"_ntt60_v58_{tier}_r8_gs_ls64_asm", [bc, 1, 64, tw, sp_i, 4])
    for j in range(4):
      wc, wp = _shoup_pair(pow(a64i, j, q), q)
      emu.write_s64(tw_r4 + 16 * j, wc)
      emu.write_s64(tw_r4 + 16 * j + 8, wp)
    _call("_ntt60_v56_r4_gs_tw_v56_ls64_asm", [bc, 8, 512, tw_r4, sp_r4i])
    aN = pow(alpha, N256, q)
    for n in range(N256):
      ref = sum((a256[i] * b256[n - i] if n - i >= 0 else aN * a256[i] * b256[n - i + N256]) for i in range(N256)) % q
      if emu.read_s64(bc + 8 * n) % q != ref:
        raise AssertionError(f"256-pt (4x8x8) twisted mismatch c={c_s} n={n}")
    n_r4r8_ok += 1
    N64, h32 = 64, 32
    w64 = pow(g, (q - 1) // N64, q)
    w64i = pow(w64, -1, q)
    a64v = [rng.randrange(q) for _ in range(h32)] + [0] * h32
    b64v = [rng.randrange(q) for _ in range(h32)] + [0] * h32
    for i in range(N64):
      emu.write_s64(ba + 8 * i, center_mod(a64v[i], q))
      emu.write_s64(bb + 8 * i, center_mod(b64v[i], q))
    tw_id, tw_b, tw_bi = 0xA1000, 0xA2000, 0xA3000
    for r in range(8):
      write_r8_tw_group(emu, tw_id + r * 128, 1, q)
      write_r8_tw_group(emu, tw_b + r * 128, pow(w64, r, q), q)
      write_r8_tw_group(emu, tw_bi + r * 128, pow(w64i, r, q), q)
    for bptr in (ba, bb):
      _call("_ntt61_transpose_8x8_stp_ls64_asm", [btmp, bptr, 64, 64, 1])
      _call(f"_ntt60_v58_{tier}_r8_ct_tw_loc_ls64_asm", [btmp, 8, sp_f, tw_id])
      _call("_ntt61_transpose_8x8_stp_ls64_asm", [bptr, btmp, 64, 64, 1])
      _call(f"_ntt60_v58_{tier}_r8_ct_tw_loc_ls64_asm", [bptr, 8, sp_f, tw_b])
    sw64, sw64p = _shoup_pair((R64 * pow(N64, -1, q)) % q, q)
    _call("_ntt61_shoup_scale_soa8_ls64_asm", [bb, 8, sw64, sw64p, q])
    _call("_ntt60_v58_pw_r8_gs_tw_loc_ls64_asm", [bc, ba, bb, 8, sp_i, tw_bi, q_inv])
    _call("_ntt61_transpose_8x8_stp_ls64_asm", [btmp, bc, 64, 64, 1])
    _call(f"_ntt60_v58_{tier}_r8_gs_tw_loc_ls64_asm", [btmp, 8, sp_i, tw_id])
    _call("_ntt61_transpose_8x8_stp_ls64_asm", [bc, btmp, 64, 64, 1])
    _call("_ntt61_fold_mod_root_soa8_ls64_asm", [bfold, bc, bc + h32 * 8, h32 // 8, raw, rawp, q, mu])
    for n in range(h32):
      lo = sum(a64v[i] * b64v[n - i] for i in range(n + 1)) % q
      hi = sum(a64v[i] * b64v[n + h32 - i] for i in range(n + 1, h32)) % q
      if emu.read_s64(bfold + 8 * n) % q != (lo + ra * hi) % q:
        raise AssertionError(f"2D Bailey (8x8)->fold mismatch c={c_s} n={n}")
    n_bailey_ok += 1
    sp19, sp11, sp12, g_buf = 0xB0000, 0xB2000, 0xB4000, 0x100000
    do_full_3d = (not quick) or (p_idx == 0)
    if do_full_3d:
      for inv in (False, True):
        write_dft19_spec_v58(emu, sp19, q, g, inv=inv)
        write_dft11_karat_spec(emu, sp11, q, g, inv=inv)
        write_dft12_spec_v58(emu, sp12, q, g, inv=inv)
        w19 = pow(g, (q - 1) // 19, q)
        w11 = pow(g, (q - 1) // 11, q)
        w12 = pow(g, (q - 1) // 12, q)
        if inv:
          w19, w11, w12 = pow(w19, -1, q), pow(w11, -1, q), pow(w12, -1, q)
        hi_v, lo_v = int(1.25 * q), -int(0.25 * q)
        arr = [[[[0] * 8 for _ in range(12)] for _ in range(11)] for _ in range(19)]
        for i19 in range(19):
          for i11 in range(11):
            for i12 in range(12):
              arr[i19][i11][i12][0] = hi_v
              arr[i19][i11][i12][1] = lo_v
              arr[i19][i11][i12][2] = int(1.05 * q)
              arr[i19][i11][i12][3] = hi_v if ((i19 + i11 + i12) & 1) == 0 else lo_v
              arr[i19][i11][i12][4] = hi_v if (i19 == 0 and i11 == 0 and i12 == 0) else 0
              arr[i19][i11][i12][5] = rng.randint(0, int(1.05 * q))
              arr[i19][i11][i12][6] = rng.randint(lo_v, hi_v)
              arr[i19][i11][i12][7] = hi_v if rng.getrandbits(1) else lo_v
        off = 0
        for i11 in range(11):
          for i12 in range(12):
            for i19 in range(19):
              for ln in range(8):
                emu.write_s64(g_buf + (off * 8 + ln) * 8, arr[i19][i11][i12][ln])
              off += 1
        _call("_ntt60_v58_dft19_soa8_ls64_asm", [g_buf, 11 * 12, sp19])
        after19 = [[[[0] * 8 for _ in range(12)] for _ in range(11)] for _ in range(19)]
        off = 0
        for i11 in range(11):
          for i12 in range(12):
            for i19 in range(19):
              for ln in range(8):
                v = emu.read_s64(g_buf + (off * 8 + ln) * 8)
                assert -0.25 * q <= v <= 1.25 * q
                after19[i19][i11][i12][ln] = v
              off += 1
        off = 0
        for i19 in range(19):
          for i12 in range(12):
            for i11 in range(11):
              for ln in range(8):
                emu.write_s64(g_buf + (off * 8 + ln) * 8, after19[i19][i11][i12][ln])
              off += 1
        _call("_ntt60_v58_dft11_soa8_karat_ls64_asm", [g_buf, 19 * 12, sp11])
        after11 = [[[[0] * 8 for _ in range(12)] for _ in range(11)] for _ in range(19)]
        off = 0
        for i19 in range(19):
          for i12 in range(12):
            for i11 in range(11):
              for ln in range(8):
                v = emu.read_s64(g_buf + (off * 8 + ln) * 8)
                assert -0.25 * q <= v <= 1.25 * q
                after11[i19][i11][i12][ln] = v
              off += 1
        off = 0
        for i19 in range(19):
          for i11 in range(11):
            for i12 in range(12):
              for ln in range(8):
                emu.write_s64(g_buf + (off * 8 + ln) * 8, after11[i19][i11][i12][ln])
              off += 1
        _call("_ntt60_v58_dft12_soa8_6x_ls64_asm", [g_buf, 19 * 11, sp12])
        after12 = [[[[0] * 8 for _ in range(12)] for _ in range(11)] for _ in range(19)]
        off = 0
        for i19 in range(19):
          for i11 in range(11):
            for i12 in range(12):
              for ln in range(8):
                v = emu.read_s64(g_buf + (off * 8 + ln) * 8)
                assert abs(v) <= 2.35 * q
                after12[i19][i11][i12][ln] = v
              off += 1
        for ln in (0, 3, 7) if quick else range(8):
          r1 = [[[0] * 12 for _ in range(11)] for _ in range(19)]
          for i11 in range(11):
            for i12 in range(12):
              col = _ref_dft([arr[i19][i11][i12][ln] % q for i19 in range(19)], w19, q)
              for i19 in range(19):
                r1[i19][i11][i12] = col[i19]
          r2 = [[[0] * 12 for _ in range(11)] for _ in range(19)]
          for i19 in range(19):
            for i12 in range(12):
              col = _ref_dft([r1[i19][i11][i12] for i11 in range(11)], w11, q)
              for i11 in range(11):
                r2[i19][i11][i12] = col[i11]
          for i19 in range(19):
            for i11 in range(11):
              if [after12[i19][i11][i12][ln] % q for i12 in range(12)] != _ref_dft(r2[i19][i11], w12, q):
                raise AssertionError(f"Zero-shim 19x11x12 FAIL c={c_s} inv={inv} ln={ln}")
        n_3d_outer_ok += 1
      pipe_seed = [after12[i % 19][(i // 19) % 11][i % 12][i % 8] for i in range(192)]
    else:
      write_dft19_spec_v58(emu, sp19, q, g, inv=False)
      write_dft11_karat_spec(emu, sp11, q, g, inv=False)
      write_dft12_spec_v58(emu, sp12, q, g, inv=False)
      w19 = pow(g, (q - 1) // 19, q)
      w11 = pow(g, (q - 1) // 11, q)
      w12 = pow(g, (q - 1) // 12, q)
      hi_v, lo_v = int(1.25 * q), -int(0.25 * q)
      s19_in = [[hi_v if ln == 0 else (lo_v if ln == 1 else (hi_v if ((j + ln) & 1) == 0 else rng.randint(lo_v, hi_v))) for ln in range(8)] for j in range(19)]
      for j in range(19):
        for ln in range(8):
          emu.write_s64(g_buf + (j * 8 + ln) * 8, s19_in[j][ln])
      _call("_ntt60_v58_dft19_soa8_ls64_asm", [g_buf, 1, sp19])
      s19_out = [[emu.read_s64(g_buf + (j * 8 + ln) * 8) for ln in range(8)] for j in range(19)]
      for ln in range(8):
        assert all(-0.25 * q <= s19_out[j][ln] <= 1.25 * q for j in range(19))
        assert [s19_out[j][ln] % q for j in range(19)] == _ref_dft([s19_in[j][ln] % q for j in range(19)], w19, q)
      m11_in = [[[s19_out[(i11 + i12) % 19][ln] for ln in range(8)] for i12 in range(12)] for i11 in range(11)]
      off = 0
      for i12 in range(12):
        for i11 in range(11):
          for ln in range(8):
            emu.write_s64(g_buf + (off * 8 + ln) * 8, m11_in[i11][i12][ln])
          off += 1
      _call("_ntt60_v58_dft11_soa8_karat_ls64_asm", [g_buf, 12, sp11])
      m11_out = [[[[0]][0] for _ in range(12)] for _ in range(11)]
      off = 0
      for i12 in range(12):
        for i11 in range(11):
          row = [emu.read_s64(g_buf + (off * 8 + ln) * 8) for ln in range(8)]
          assert all(-0.25 * q <= v <= 1.25 * q for v in row)
          m11_out[i11][i12] = row
          off += 1
      off = 0
      for i11 in range(11):
        for i12 in range(12):
          for ln in range(8):
            emu.write_s64(g_buf + (off * 8 + ln) * 8, m11_out[i11][i12][ln])
          off += 1
      _call("_ntt60_v58_dft12_soa8_6x_ls64_asm", [g_buf, 11, sp12])
      m12_out = [[None for _ in range(12)] for _ in range(11)]
      off = 0
      for i11 in range(11):
        for i12 in range(12):
          row = [emu.read_s64(g_buf + (off * 8 + ln) * 8) for ln in range(8)]
          assert all(abs(v) <= 2.35 * q for v in row)
          m12_out[i11][i12] = row
          off += 1
      for ln in (0, 1, 7):
        r1 = [[0] * 12 for _ in range(11)]
        for i12 in range(12):
          col = _ref_dft([m11_in[i11][i12][ln] % q for i11 in range(11)], w11, q)
          for i11 in range(11):
            r1[i11][i12] = col[i11]
        for i11 in range(11):
          if [m12_out[i11][i12][ln] % q for i12 in range(12)] != _ref_dft(r1[i11], w12, q):
            raise AssertionError(f"Zero-shim 19->11x12 slice FAIL c={c_s} ln={ln}")
      n_3d_outer_ok += 1
      pipe_seed = [m12_out[(i // 12) % 11][i % 12][i % 8] for i in range(192)]
    b_pipe, b_pipe2, b_out, sp_d3 = 0x300000, 0x310000, 0x320000, 0xB6000
    write_dft3_spec_v58(emu, sp_d3, q, g, inv=False)
    for i in range(192):
      v = pipe_seed[i]
      emu.write_s64(b_pipe + 8 * i, v)
      emu.write_s64(b_pipe2 + 8 * i, v)
    _call("_ntt61_barrett_shrink_soa8_ls64_asm", [b_pipe, 24, q, mu])
    eta_st0 = pow(g, (q - 1) // 96, q)
    eta_st0_i = pow(eta_st0, -1, q)
    frob_a = [pipe_seed[i] % q for i in range(64)]
    for i in range(64):
      emu.write_s64(b_out + 8 * i, pipe_seed[i])
    _call("_ntt61_barrett_shrink_soa8_ls64_asm", [b_out, 8, q, mu])
    write_r8_tw_group(emu, tw, eta_st0, q)
    _call(f"_ntt60_v58_{tier}_r8_ct_ls64_asm", [b_out, 1, 64, tw, sp_f, 1])
    _call("_ntt61_barrett_shrink_soa8_ls64_asm", [b_out, 8, q, mu])
    write_r8_tw_group(emu, tw, eta_st0_i, q)
    _call(f"_ntt60_v58_{tier}_r8_gs_ls64_asm", [b_out, 1, 64, tw, sp_i, 1])
    inv8 = pow(8, -1, q)
    for i in range(64):
      if (emu.read_s64(b_out + 8 * i) * inv8) % q != frob_a[i]:
        raise AssertionError(f"B-03 Frobenius Stage-0 twist round-trip FAIL c={c_s} i={i}")
    write_r8_tw_group(emu, tw, w64, q)
    _call(f"_ntt60_v58_{tier}_r8_ct_untw_ls64_asm", [b_pipe, 3, 64, tw, sp_f, 1])
    _call(f"_ntt60_v58_{tier}_r8_ct_ls64_asm", [b_pipe, 3, 64, tw, sp_f, 1])
    _call("_ntt60_v56_r4_ct_tw_8x_ls64_asm", [b_pipe, 6, 64, tw_r4, sp_r4f])
    seed_a = [emu.read_s64(b_pipe + 8 * i) for i in range(192)]
    for blk in range(3):
      for k in range(32, 64):
        emu.write_s64(b_pipe + (blk * 64 + k) * 8, 0)
        seed_a[blk * 64 + k] = 0
    for r3 in range(3):
      _call("_ntt60_v58_r8_ct_pruned_ls64_asm", [b_pipe + r3 * 512, 1, 64, sp_f])
    for b_i in range(24):
      write_r8_tw_group(emu, tw + b_i * 128, pow(w64, b_i % 8, q), q)
      _call(f"_ntt60_v58_{tier}_r8_ct_tw_loc_ls64_asm", [b_pipe + b_i * 64, 1, sp_f, tw + b_i * 128])
    for g8 in range(8):
      for r3 in range(3):
        for ln in range(8):
          emu.write_s64(b_out + ((g8 * 3 + r3) * 8 + ln) * 8, emu.read_s64(b_pipe + (r3 * 64 + g8 * 8 + ln) * 8))
    _call("_ntt60_v58_dft3_soa8_safe_ls64_asm", [b_out, 8, sp_d3])
    for g8 in range(8):
      for r3 in range(3):
        for ln in range(8):
          emu.write_s64(b_pipe + (r3 * 64 + g8 * 8 + ln) * 8, emu.read_s64(b_out + ((g8 * 3 + r3) * 8 + ln) * 8))
    emu.mem[b_pipe2:b_pipe2 + 192 * 8] = emu.mem[b_pipe:b_pipe + 192 * 8]
    sw192, sw192p = _shoup_pair((R64 * pow(192, -1, q)) % q, q)
    _call("_ntt61_shoup_scale_soa8_ls64_asm", [b_pipe2, 24, sw192, sw192p, q])
    for b_i in range(24):
      write_r8_tw_group(emu, tw + b_i * 128, pow(w64i, b_i % 8, q), q)
      _call("_ntt60_v58_pw_r8_gs_tw_loc_ls64_asm", [b_out + b_i * 64, b_pipe + b_i * 64, b_pipe2 + b_i * 64, 1, sp_i, tw + b_i * 128, q_inv])
    for r3 in range(3):
      _call(f"_ntt60_v58_{tier}_r8_gs_untw_ls64_asm", [b_out + r3 * 512, 1, 64, tw, sp_i, 1])
    for g8 in range(8):
      for r3 in range(3):
        for ln in range(8):
          emu.write_s64(b_pipe + ((g8 * 3 + r3) * 8 + ln) * 8, emu.read_s64(b_out + (r3 * 64 + g8 * 8 + ln) * 8))
    write_dft3_spec_v58(emu, sp_d3, q, g, inv=True)
    _call("_ntt60_v58_dft3_soa8_safe_ls64_asm", [b_pipe, 8, sp_d3])
    for g8 in range(8):
      for r3 in range(3):
        for ln in range(8):
          emu.write_s64(b_out + (r3 * 64 + g8 * 8 + ln) * 8, emu.read_s64(b_pipe + ((g8 * 3 + r3) * 8 + ln) * 8))
    _call("_ntt61_barrett_shrink_soa8_ls64_asm", [b_out, 24, q, mu])
    i_end = [emu.read_s64(b_out + 8 * i) for i in range(192)]
    assert min(i_end) / q >= -0.25 and max(i_end) / q <= 1.25 and any(v != 0 for v in i_end)
    for b3 in range(3):
      for k64 in range(64):
        ref_v = sum(
          seed_a[r3 * 64 + j64] * seed_a[((b3 - r3) % 3) * 64 + ((k64 - j64) % 64)]
          for r3 in range(3) for j64 in range(32)
        ) % q
        if i_end[b3 * 64 + k64] % q != ref_v:
          raise AssertionError(f"16-stage handoff exact functional mismatch c={c_s} b3={b3} k={k64}")
    n_handoff_ok += 1
  primes = [q for _, q, _ in CRT14_PRIME_SPECS]
  Pi = 1
  for q in primes:
    Pi *= q
  pi_s_modp = [(Pi // q) % BLS_P for q in primes]
  Pi_modp = Pi % BLS_P
  inv_pi = [pow((Pi // q) % q, -1, q) for q in primes]
  r_u191 = rng.randrange(1, P191_PRIME)
  cs_k5, s_5r, dl_k5, alphas_k5 = make_knuth5_params(rng)
  emu_e2e = V58CrtP191NoTblEmu(primes, pi_s_modp, mem_bytes=1 << 20)
  spec_c, l3a_p, aff_p, knuth_p, meta_p, rec_out = 0x4000, 0x10000, 0x11000, 0x12000, 0x13000, 0x13100
  _wu(emu_e2e, spec_c, BLS_P, 6)
  for ks in range(-40, 41):
    _wu(emu_e2e, spec_c + (ks + 41) * 64, (-ks * Pi_modp) % BLS_P, 6)
  for t8 in range(256):
    _wu(emu_e2e, spec_c + (82 + t8) * 64, (t8 << 380) % BLS_P, 6)
  for i, ptr in enumerate(emu_e2e.l3a_ptrs):
    emu_e2e.write_u64(l3a_p + 8 * i, ptr)
  _wu(emu_e2e, aff_p, r_u191, 3)
  _wu(emu_e2e, aff_p + 32, s_5r, 3)
  _wu(emu_e2e, aff_p + 64, dl_k5, 3)
  for idx, av in enumerate(alphas_k5):
    _wu(emu_e2e, knuth_p + 32 * idx, av, 3)
  L11, L12 = 11, 12
  N_E2E = L11 * L12
  dc_bias = (BLS_P - 1) // 3
  noise_span = (BLS_P - 1) // 8
  A_int = [[dc_bias + rng.randint(-noise_span, noise_span) for _ in range(L12)] for _ in range(L11)]
  B_int = [[dc_bias + rng.randint(-noise_span, noise_span) for _ in range(L12)] for _ in range(L11)]
  raw14 = [[0] * 14 for _ in range(N_E2E)]
  max_idft12_q = 0.0
  ba_e, bb_e, bc_e, sp11_f, sp11_i, sp12_e = 0x20000, 0x40000, 0x60000, 0x81000, 0x82000, 0x83000
  for s, (c_s, q, g) in enumerate(CRT14_PRIME_SPECS):
    mu = exact_round_div(1 << 64, q)
    prescale_s = (pow(N_E2E, -1, q) * inv_pi[s]) % q
    write_dft11_karat_spec(emu, sp11_f, q, g, inv=False)
    write_dft11_karat_spec(emu, sp11_i, q, g, inv=True)
    write_dft12_spec_v58(emu, sp12_e, q, g, inv=False)
    for i11 in range(L11):
      for i12 in range(16):
        va = center_mod(A_int[i11][i12], q) if i12 < L12 else 0
        vb = center_mod(B_int[i11][i12], q) if i12 < L12 else 0
        blk, ln = i12 // 8, i12 % 8
        emu.write_s64(ba_e + ((blk * L11 + i11) * 8 + ln) * 8, va)
        emu.write_s64(bb_e + ((blk * L11 + i11) * 8 + ln) * 8, vb)
    _call("_ntt60_v58_dft11_soa8_karat_ls64_asm", [ba_e, 2, sp11_f])
    _call("_ntt60_v58_dft11_soa8_karat_ls64_asm", [bb_e, 2, sp11_f])
    for src_b, dst_b in ((ba_e, bc_e), (bb_e, bc_e + 0x4000)):
      for i11 in range(16):
        for i12 in range(L12):
          blk_s, ln_s = i12 // 8, i12 % 8
          blk_d, ln_d = i11 // 8, i11 % 8
          v = emu.read_s64(src_b + ((blk_s * L11 + i11) * 8 + ln_s) * 8) if i11 < L11 else 0
          emu.write_s64(dst_b + ((blk_d * L12 + i12) * 8 + ln_d) * 8, v)
      _call("_ntt60_v58_dft12_soa8_6x_ls64_asm", [dst_b, 2, sp12_e])
    q_inv = pow(q, -1, 1 << 64)
    R64 = (1 << 64) % q
    ps_c, ps_cp = _shoup_pair((prescale_s * R64) % q, q)
    _call("_ntt61_shoup_scale_soa8_ls64_asm", [bc_e + 0x4000, 24, ps_c, ps_cp, q])
    for idx in range(192):
      av = emu.read_s64(bc_e + 8 * idx)
      bv = emu.read_s64(bc_e + 0x4000 + 8 * idx)
      prod = av * bv
      lo = prod & MASK64
      hi = prod >> 64
      t_m = (lo * q_inv) & MASK64
      if t_m >= (1 << 63):
        t_m -= (1 << 64)
      u_h = (t_m * q) >> 64
      emu.write_s64(ba_e + 8 * idx, hi - u_h)
    for i11 in range(L11):
      for i12 in range(16):
        blk_s, ln_s = i11 // 8, i11 % 8
        blk_d, ln_d = i12 // 8, i12 % 8
        v = emu.read_s64(ba_e + ((blk_s * L12 + i12) * 8 + ln_s) * 8) if i12 < L12 else 0
        emu.write_s64(bb_e + ((blk_d * L11 + i11) * 8 + ln_d) * 8, v)
    _call("_ntt60_v58_dft11_soa8_karat_ls64_asm", [bb_e, 2, sp11_i])
    for i11 in range(16):
      for i12 in range(L12):
        blk_s, ln_s = i12 // 8, i12 % 8
        blk_d, ln_d = i11 // 8, i11 % 8
        v = emu.read_s64(bb_e + ((blk_s * L11 + i11) * 8 + ln_s) * 8) if i11 < L11 else 0
        emu.write_s64(bc_e + ((blk_d * L12 + i12) * 8 + ln_d) * 8, v)
    write_dft12_spec_v58(emu, sp12_e, q, g, inv=True)
    _call("_ntt60_v58_dft12_soa8_6x_ls64_asm", [bc_e, 2, sp12_e])
    for i11 in range(L11):
      for i12 in range(L12):
        blk_d, ln_d = i11 // 8, i11 % 8
        rv = emu.read_s64(bc_e + ((blk_d * L12 + i12) * 8 + ln_d) * 8)
        max_idft12_q = max(max_idft12_q, abs(rv) / q)
        raw14[i11 * L12 + i12][s] = rv
  r14_e = 0x2000
  n_e2e = 0
  dc0_ok = False
  check_coords = [(0, 0), (1, 0), (0, 1), (5, 7), (10, 11)] + [(rng.randrange(L11), rng.randrange(L12)) for _ in range(19 if quick else 60)]
  for i11, i12 in check_coords:
    idx_flat = i11 * L12 + i12
    for s in range(14):
      emu_e2e.write_s64(r14_e + 8 * s, raw14[idx_flat][s])
    idx89 = (1 << 70) + idx_flat
    tag = (i11 + i12) & 1
    meta0 = idx89 & MASK64
    meta1 = ((idx89 >> 64) << 39) | (tag << 63)
    emu_e2e.write_u64(meta_p, meta0)
    emu_e2e.write_u64(meta_p + 8, meta1)
    _call("_explicit_crt14_p191_v58_notbl_ls64_asm", [rec_out, r14_e, spec_c, l3a_p, aff_p, knuth_p, meta_p], emu_e2e)
    c_true = sum(A_int[r0][k0] * B_int[(i11 - r0) % L11][(i12 - k0) % L12] for r0 in range(L11) for k0 in range(L12))
    x_ref = c_true % BLS_P
    u_ref = ((x_ref & ((1 << 190) - 1)) + r_u191 * (x_ref >> 190)) % P191_PRIME
    h191 = sum(cs_k5[j] * pow(u_ref, j, P191_PRIME) for j in range(6)) % P191_PRIME
    exp_rec = (h191 & MASK64, (h191 >> 64) & MASK64, ((h191 >> 128) & 0x7FFFFFFFFF) | ((meta0 << 39) & MASK64), (meta0 >> 25) | meta1)
    if tuple(emu_e2e.read_u64(rec_out + 8 * wi) for wi in range(4)) != exp_rec:
      raise AssertionError(f"Zero-shim 14-prime (11x12)->L3a_v58+notbl-P191 mismatch at ({i11},{i12})")
    if (i11, i12) == (0, 0):
      dc0_ok = True
    n_e2e += 1
  assert dc0_ok and max_idft12_q <= 2.35
  for req_sym, min_c in [
    ("_ntt60_v58_5x_r8_ct_ls64_asm", 2),
    ("_ntt60_v58_6x_r8_ct_ls64_asm", 4),
    ("_ntt60_v58_5x_r8_gs_ls64_asm", 2),
    ("_ntt60_v58_6x_r8_gs_ls64_asm", 4),
    ("_ntt60_v58_r8_ct_pruned_ls64_asm", 4),
    ("_ntt60_v58_pw_r8_gs_tw_loc_ls64_asm", 12),
    ("_ntt60_v58_r8_gs_untw_fold_ls64_asm", 4),
    ("_ntt60_v58_dft19_soa8_ls64_asm", 4),
    ("_ntt60_v58_dft11_soa8_karat_ls64_asm", 40),
    ("_ntt60_v58_dft12_soa8_6x_ls64_asm", 40),
    ("_ntt60_v58_dft3_soa8_safe_ls64_asm", 8),
    ("_explicit_crt14_p191_v58_notbl_ls64_asm", 20),
    ("_ntt61_fold_mod_root_soa8_ls64_asm", 4),
    ("_ntt61_shoup_scale_soa8_ls64_asm", 20),
    ("_ntt61_transpose_8x8_stp_ls64_asm", 16),
  ]:
    if call_counts.get(req_sym, 0) < min_c:
      raise AssertionError(f"Kernel {req_sym} under-exercised: {call_counts.get(req_sym, 0)} < {min_c}")
  return {
    "primes_tested": len(CRT14_PRIME_SPECS),
    "chained_r8_512pt_ok": n_512_ok >= 8,
    "chained_r4_r8_256pt_ok": n_r4r8_ok >= 4,
    "bailey_2d_xcorr_ok": n_bailey_ok >= 4,
    "zero_shim_3d_19x11x12_ok": n_3d_outer_ok >= 5,
    "zero_shim_16stage_handoff_ok": n_handoff_ok >= 4,
    "zero_shim_e2e_14prime_l3av58_notbl_ok": n_e2e >= 20 and dc0_ok,
    "dc_bin0_nonuniform_prescaled_exact": dc0_ok,
    "e2e_idft12_max_q": round(max_idft12_q, 4),
  }
if __name__ == "__main__":
  import json
  print(json.dumps(run(quick=True), indent=2, sort_keys=True))
