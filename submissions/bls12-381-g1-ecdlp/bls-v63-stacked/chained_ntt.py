"""Contiguous zero-shim V63 P=3*2^49 NTT pipeline audit across ALL 3 dispatch tiers:
  - 5x (c=1010, c=961): sub4q EXCLUDED, idft6_7x EXCLUDED, safe split-tier bo1_0 & io_0 6x
  - 6x_mid (c=885): W6 sub4q ENABLED, idft6_7x EXCLUDED
  - 7x_hi (c=748, c=647): W6 sub4q ENABLED AND W6 idft6_7x ENABLED
for bls-v63-stacked.
Author: odinfree
"""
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
from ledger_prob import HEADLINE_CRT_STEP, RELEASE_MODE, dispatch_w6_idft6_7x, dispatch_w6_sub4q

TEST_PRIMES = [
  ("5.41x_c1010", 1010, [2, 3, 5, 101]),
  ("5.68x_c961",  961,  [2, 3, 31]),
  ("6.17x_c885",  885,  [2, 3, 5, 59]),
  ("7.30x_c748",  748,  [2, 3, 11, 17]),
  ("8.44x_c647",  647,  [2, 3, 647]),
]


def _sh_pair(w: int, q: int):
  wc = center_mod(w, q)
  return wc, exact_round_div(wc << 64, q)


def _find_g(q: int, facs: List[int]) -> int:
  for g in range(2, 500):
    if all(pow(g, (q - 1) // pf, q) != 1 for pf in facs):
      return g
  raise RuntimeError(q)


def _write_r8_spec(emu: ScalarArm64Emu, addr: int, q: int, w8: int) -> None:
  w4 = pow(w8, 2, q)
  cp = (pow(2, -1, q) * (w8 + pow(w8, 3, q))) % q
  cm = (pow(2, -1, q) * (w8 - pow(w8, 3, q))) % q
  emu.write_s64(addr + 0, q); emu.write_s64(addr + 8, exact_round_div(1 << 64, q))
  for off, val in [(16, w4), (32, cp), (48, cm)]:
    wc, wp = _sh_pair(val, q)
    emu.write_s64(addr + off, wc); emu.write_s64(addr + off + 8, wp)


def _write_r8_tw(emu: ScalarArm64Emu, addr: int, W: int, q: int) -> None:
  for i, ex in enumerate((4, 2, 6, 1, 5, 3, 7)):
    wc, wp = _sh_pair(pow(W, ex, q), q)
    emu.write_s64(addr + 16 * i, wc); emu.write_s64(addr + 16 * i + 8, wp)


def _write_dft12_specs(emu: ScalarArm64Emu, sp_f12: int, sp_i12: int, q: int, g: int) -> None:
  mu = exact_round_div(1 << 64, q)
  w12 = pow(g, (q - 1) // 12, q); w4 = pow(w12, 3, q); w3 = pow(w12, 4, q)
  w4i = pow(w4, -1, q); w3i = pow(w3, -1, q); inv2 = (q + 1) // 2
  vals_f = [q, mu]
  for c in [w4, (-3 * inv2) % q, ((w3 - w3i) * inv2) % q, w4i, ((w3i - w3) * inv2) % q]:
    wc, wp = _sh_pair(c, q); vals_f.extend([wc, wp])
  for i, v in enumerate(vals_f): emu.write_s64(sp_f12 + 8 * i, v)
  vals_i = [q, mu]
  for c in [w4i, (-inv2) % q, ((w3i - w3) * inv2) % q]:
    wc, wp = _sh_pair(c, q); vals_i.extend([wc, wp])
  for i, v in enumerate(vals_i): emu.write_s64(sp_i12 + 8 * i, v)


def verify_zero_shim_chained_ntt(quick: bool = True) -> Dict:
  is_track_a = (RELEASE_MODE == "track_a")
  asm_list = [
    "dft6_fold36_w6_v63_ls64.s", "ntt60_v60_fused_ls64.s",
    "ntt60_v59_r8_main_ls64.s", "ntt60_v59_r8_fused_ls64.s",
    "ntt60_v59_r8_clean_ls64.s", "dft12_v59_selfdual_ls64.s",
  ]
  if is_track_a:
    asm_list.append("v62_flat64_crt_aosoa8_ls64.s")
  syms = {}
  for fn in asm_list:
    ins, lbl = parse_and_audit_scalar_asm(os.path.join(_HERE, fn))
    for k in lbl:
      if k.startswith("_"): syms[k] = (ins, lbl)
  emu = ScalarArm64Emu(8 << 20)
  rng = random.Random(20266377)
  def run(sym: str, args: List[int]) -> int:
    ins, lbl = syms[sym]
    return emu.run(ins, lbl, sym, args)

  rep = {}
  modes = ("dc_pos_1050", "alt_asym") if quick else ("dc_pos_1050", "dc_neg_020", "alt_asym", "rand")
  primes = TEST_PRIMES if not quick else [TEST_PRIMES[0], TEST_PRIMES[2], TEST_PRIMES[3]]
  for pname, c_val, facs in primes:
    q = c_val * HEADLINE_CRT_STEP + 1
    use_s4q = dispatch_w6_sub4q(c_val)
    use_i7x = dispatch_w6_idft6_7x(c_val)
    tier = "6x" if use_s4q else "5x"
    # Explicit runtime dispatch guard checks!
    if c_val > 885: assert (not use_s4q) and (not use_i7x)
    if c_val > 748: assert not use_i7x
    g = _find_g(q, facs)
    mu = exact_round_div(1 << 64, q); q_inv = pow(q, -1, 1 << 64)
    w8 = pow(g, (q - 1) // 8, q); w8i = pow(w8, -1, q)
    w3 = pow(g, (q - 1) // 3, q); w3i = pow(w3, -1, q); inv2 = (q + 1) // 2
    W = pow(g, rng.randrange(1, q - 1), q); Wi = pow(W, -1, q)

    buf_a, buf_b, buf_c, buf_tr, buf_d6, buf_ao = 0x10000, 0x50000, 0x90000, 0xD0000, 0xE8000, 0x180000
    sp_r8f, sp_r8i, sp_d6, sp_d3i, sp_f12, sp_i12, tw_f, tw_i, meta_f = (
      0x110000, 0x110400, 0x110800, 0x110C00, 0x111000, 0x111400, 0x112000, 0x120000, 0x130000
    )
    _write_r8_spec(emu, sp_r8f, q, w8); _write_r8_spec(emu, sp_r8i, q, w8i)
    _write_dft12_specs(emu, sp_f12, sp_i12, q, g)
    w3c, w3p = _sh_pair(w3, q)
    for idx, v in enumerate([q, mu, w3c, w3p]): emu.write_s64(sp_d6 + 8 * idx, v)
    wc1, wp1 = _sh_pair(((w3i - pow(w3i, 2, q)) * inv2) % q, q)
    wc2, wp2 = _sh_pair((-3 * inv2) % q, q)
    for idx, v in enumerate([q, mu, wc1, wp1, wc2, wp2]): emu.write_s64(sp_d3i + 8 * idx, v)
    for idx, v in enumerate([q, mu, 0, 0, 1000, 2000]): emu.write_s64(meta_f + 8 * idx, v)
    for bi in range(32):
      _write_r8_tw(emu, tw_f + bi * 128, pow(W, bi + 1, q), q)
      _write_r8_tw(emu, tw_i + bi * 128, pow(Wi, bi + 1, q), q)

    max_q = {}
    def rec(k: str, addr: int, n_e: int, stride_w: int = 1) -> float:
      mx = max(abs(emu.read_s64(addr + 8 * i * stride_w)) for i in range(n_e)) / q
      max_q[k] = max(max_q.get(k, 0.0), mx)
      return mx

    stride = 512
    twl_sym = "_ntt60_w6_r8_gs_twl_sub4q_ls64_asm" if use_s4q else "_ntt60_v59_5x_r8_gs_tw_loc_ls64_asm"
    idft_sym = "_ntt60_w6_idft6_cyc_7x_soa8_ls64_asm" if use_i7x else "_ntt60_w4_idft6_cyc_soa8_ls64_asm"

    for mode in modes:
      for which, dst_f in ((0, buf_a), (1, buf_b)):
        for blk in range(4):
          bt = buf_tr + blk * 96 * 8
          for i in range(96):
            if mode == "dc_pos_1050": v = int(1.050 * q)
            elif mode == "dc_neg_020": v = -int(0.020 * q)
            elif mode == "alt_asym": v = int(1.050 * q) if ((i + which + blk) & 1) else -int(0.020 * q)
            else: v = rng.randrange(-q // 50, int(1.050 * q))
            emu.write_s64(bt + 8 * i, v)
          run("_ntt60_v59_fwd12_sd_bar_soa8_ls64_asm", [bt, 1, sp_f12])
          assert rec("fwd12_sd_bar", bt, 96) <= 1.15
          run("_ntt60_v59_6x_r8_ct_clean_ls64_asm", [bt, 1, 64, tw_f, sp_r8f, 1])
          run(f"_ntt60_v59_{tier}_r8_ct_ls64_asm", [bt, 1, 64, tw_f, sp_r8f, 1])
          run(f"_ntt60_v60_{tier}_r8_ct_twl_tr8_bar_ls64_asm", [buf_c + blk * 64 * 8, bt, 4, sp_r8f, tw_f, 64])
          assert rec("bo2_bar", buf_c + blk * 64 * 8, 64) <= 1.10
        for km in range(3):
          for m in range(3):
            for ln in range(8):
              emu.write_s64(buf_d6 + m * stride + km * 64 + 8 * ln, emu.read_s64(buf_c + ((km * 3 + m) % 32) * 64 + 8 * ln))
        run("_ntt60_w4_dft6_pruned_3in_soa8_ls64_asm", [dst_f, buf_d6, stride, 1, sp_d6])
        assert rec("dft6_pruned_3in", dst_f, 48) <= 4.30
        for sl in range(8):
          for ln in range(8):
            emu.write_s64(buf_d6 + sl * 64 + 8 * ln, emu.read_s64(dst_f + (sl % 6) * stride + (sl % 3) * 64 + 8 * ln))
        run(f"_ntt60_v59_{tier}_r8_ct_ls64_asm", [buf_d6, 1, 64, tw_f, sp_r8f, 1])
        run(f"_ntt60_v60_{tier}_r8_ct_twl_bar_ls64_asm", [buf_d6, 8, sp_r8f, tw_f])
        assert rec("bp2b_bar", buf_d6, 64) <= 1.25
        for i in range(64): emu.write_s64(dst_f + 8 * i, emu.read_s64(buf_d6 + 8 * i))

      for pw_sym in ("_ntt60_v60_pw_mont_gs_twl_tr8_ls64_asm", "_ntt60_v60_pw_mont_neg_gs_twl_tr8_ls64_asm"):
        run(pw_sym, [buf_c, buf_a, buf_b, 4, sp_r8i, tw_i, q_inv, 64])
        assert rec("pw_mont_tr8", buf_c, 64) <= 1.15
        run(f"_ntt60_v59_{tier}_r8_gs_ls64_asm", [buf_c, 1, 64, tw_i, sp_r8i, 1])
        # Dispatched L3 W6 sub4q (c<=885) vs V59 5x twl_gs (c>885)!
        run(twl_sym, [buf_c, 8, sp_r8i, tw_i])
        for s in range(6):
          for ln in range(8): emu.write_s64(buf_d6 + s * stride + 8 * ln, emu.read_s64(buf_c + (s * 8 + ln) * 8))
        # Dispatched L3 W6 idft6_7x (c<=748) vs W4 idft6_cyc (c>748)!
        run(idft_sym, [buf_d6, 1, stride, sp_d3i])
        assert rec("idft6_dispatched", buf_d6, 48) <= (3.60 if use_i7x else 2.30)
        emu.write_s64(meta_f + 16, 0); emu.write_s64(meta_f + 24, 0); emu.write_s64(meta_f + 32, 64)
        for j in range(12):
          for ln in range(8):
            emu.write_s64(buf_tr + j * 64 + 8 * ln, emu.read_s64(buf_d6 + ((2 * j) % 6) * stride + 8 * ln))
            emu.write_s64(buf_tr + 0x1000 + j * 64 + 8 * ln, emu.read_s64(buf_d6 + ((2 * j + 1) % 6) * stride + 8 * ln))
        run("_ntt60_v62_fold_mask_surv_cyc_soa8_ls64_asm", [buf_c, buf_tr, buf_tr + 0x1000, 12, meta_f])
        assert rec("fold_mask_surv_v62", buf_c, 96) <= 1.15
        run("_ntt60_v59_6x_r8_gs_ls64_asm", [buf_c, 1, 64, tw_i, sp_r8i, 1])
        run(f"_ntt60_v59_{tier}_r8_gs_ls64_asm", [buf_c, 1, 64, tw_i, sp_r8i, 1])
        assert rec("io1_b03_exit", buf_c, 64) < 2.15
        if is_track_a:
          run("_ntt60_v61_inv12_gt_aosoa8_ls64_asm", [buf_c, 1, sp_i12, buf_ao])
          assert rec("inv12_aosoa8_exit", buf_ao, 12, stride_w=112) < 2.15
        else:
          run("_ntt60_v59_inv12_gt_soa8_ls64_asm", [buf_c, 1, sp_i12])
          assert rec("inv12_soa8_exit", buf_c, 96) < 2.15
    rep[pname] = {"dispatch_sub4q": use_s4q, "dispatch_idft6_7x": use_i7x, "max_q": {k: round(v, 4) for k, v in max_q.items()}}
  return {"all_ok": True, "primes": rep, "b03_strict_lt_2p15q": True}
