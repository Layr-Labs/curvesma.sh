# BN254 bn254-v5300 Scalar AArch64 Kernels

All 9 `.s` translation units compile cleanly (`27/27 PASS`) under `-mgeneral-regs-only -ffixed-x18 -Werror` across `aarch64-linux-gnu` (`+ls64`, `+ls64+lse`) and `arm64-apple-darwin` (`+ls64`), with 0 SIMD/FP/x18/ADRP/libc instructions and full `SB.Em` live verification in `pt_pop.py::Fl()`, `boot_dp.py::verify_w5170_kernels()`, and `audit_bn_cm.py`.

## Active Certified 7-Pillar Kernel Stack (Zero W32-COF612, Zero p_mid=35)
- **`kernels_w23.s` (`W33` + `L4-W22` 9-Word Chord Setup & `tbnz` `dl3_s4`):**
  - `_w23_cof_gap_filter_asm`: `BP = 202 <= 3*lf = 202.5` (`cmp x3, #1024`), live-verified at `1<<202 -> 3` and `(1<<202)+1 -> 1`.
  - `v5050_dl3_s4_ls64` / `v5050_dl3_s4_nols64` (plus 19 `w5_dl3_*` shapes): `tbnz x3, #63, .L_\a_u` cuts `-1` insn in `.L_\a_p` (`HT = 20.5971`, `Gl = 23.7471`).
  - `w5220_h3_chord_setup_ls64_asm` / `w5220_h3_chord_setup_nols64_asm`: real 9-word 88B-stride chord setup (`ld64b` 64B input, `4 stp + 1 str` 88B output incl. 9th word `A = v0 - x0*c3` at `[x1,#56]`, `M5 = 19.60`, `KV = 21.80`), zero-shim end-to-end chained into `v5050_dl3_s4_*` inside `pt_pop.py::df()`.
  - `_w32_crt10_priv47_u256_ls64_asm`, `_w32_pack_priv40_u256_g10_ls64_asm`, `v4300_k3_s4_ls64`.
- **`kernels_w11_dmr.s` (`W22_PO` `tbnz`/`bfi` + `W42` Fast-Push):**
  - `W22_DL3_FAST` (20 shapes matching aligned `IM6` / `FD`) with `W22_PO` `tbnz x3,#63` + `bfi x28,x8,#32,#32` (`HT_W9 = 21.0368`, `Gl_W9 = 24.1868`, exact 8-branch static guard `_cw9`).
  - `_w29_o4_fastpush_asm`, `_w42_slab_npk1_off_ls64_asm` (7-to-1 packet fast-push, `ds8`).
- **`kernels_pt.s` (`W21` + `W48-PT16-V5` 4096-Bucket Fused Kernel):**
  - `w21_b15_build_batch_fwd_ls64` / `rev_ls64` (`W21_T8F`, honest `W21_B15_BLD = 1.5173`, `HA = 2.36`, `a2 <= PP.W21_B15_BLD` enforced).
  - `w49_pt16_fused_ls64_asm`: 4x64b coarse-bitmap regs covering all `4096` buckets (`1.42e3 / 0.38`), live-verified in `Fl()` across ALL 5 bucket sizes `sb = 8, 9, 10, 11, 12` (`nb = 256..4096`) including forced high-bucket items at `1536`, `3072`, and `4095`.
- **`kernels_w27.s` (`W48-B15-UNFOLD-HI` + `L4-W20` `W52-B15-REAL` + `priv52 CRT14`):**
  - `w32_crt14_p51_priv52_u384_ls64_asm` (unsigned `priv52 CRT14`, 14/14 true `3*2^51+1` primes, `di[13] = 187*3*2^51+1`, safe NTT `u = 2.78125`; `W32_COF612_ON = False`).
  - `w32_b15_unfold_full8_ls64_asm` + `w48_b15_unfold_hi_ls64_asm` (`W32_U_F8 = 0.8200` strictly on `[27.75, 35.75]` 2-ring MC-certified angular tiers).
  - `w52_b15_unfold_z12_1span_dir_asm`, `w52_b15_unfold_z12_2span_dir_asm`, `w52_b15_unfold_z3_all1_dir_asm`, `w52_b15_unfold_z3_r0_2s_dir_asm`, `w52_b15_unfold_z3_r2_2s_dir_asm`: single-table-per-prime CF-reduced stride + `udiv` Band-1.5 unfold on `[35.75, 39.50]` (`dp = 1.7800`, `dm = 1.7600`, live multi-stride `ni = 2048` `SB.Em` verified at `1.7430 <= 1.7800` and `1.7209 <= 1.7600`).
  - `w30_polx_7d_get_stub_ptr`, `w27_scanzero_12x8_ls64_asm`, `w27_scanzero_64l_nols64_asm`.
- **`kernels_w11_cof_b15.s` (`L2+L4-W21` Fused 3-Tier `R64` NTT + Zero-`smulh` `umulh` + `W48-HNF-LLL12-V3`):**
  - 6 fused 3-tier `R64` (`8x8`) outer NTT kernels: `w52_ntt_r64_lo_ls64_asm`, `w52_ntt_r64_lo_out_ls64_asm`, `w52_ntt_r64_di_ls64_asm`, `w52_ntt_r64_di_out_ls64_asm`, `w52_ntt_r64_hi_ls64_asm`, `w52_ntt_r64_hi_out_ls64_asm`, plus 4 `R8` (`w52_ntt_r8_*`), 2 `Leaf8` (`w52_ntt_leaf8_*`), and 5 zero-`smulh` `umulh` kernels (`_w11_4step_tr8x8_fast_ls64_asm`, `_w15_r3_dit_x8_ls64_asm`, `_w10_4ary_zpad_dif2_ls64_asm`, `_w10_4ary_oprun_dit2_ls64_asm`, `w52_pw_mul_shoup_fan4_ls64_asm`), all live-verified in `v25_verify.py::w52_cof_emu()` at extremal `+B_in/-B_in` inputs.
  - `w48_hnf_lll12_ls64_asm` + `w48_dq_p6_copy_ls64_asm`: 128-bit overflow-guarded 12D HNF-LLL + warm DQ (`KZ = 184,000 Ir`), live-verified in `DR()` across 13 primes including the adversarial `0x37c3a05d09b` overflow prime (`|det| == b`, `mod_ok = True`, `lov_bad = 0`).
- **`kernels_desc.s` (`L3` `v5170` Non-Collection 7-Kernel Suite):**
  - `w5170_la_unit4_ls64_asm`, `w5170_la_tgcsr_ext32_ls64_asm`, `w5170_la_row_tail_z6_ls64_asm` (`c_tail_z6 = 210.0`), `w5170_sm_mont8_ls64_asm`, `w5170_fb_roots_p68_ls64_asm`, `w5170_desc_direct_hit8_ls64_asm` (`_aj = 1.50`), `w5170_desc_norm_td_ls64_asm`, all live-verified in `boot_dp.py::verify_w5170_kernels()`.
- **`kernels_v32.s`, `kernels_w11_boot_ecm.s`, `kernels_w11_s4.s`:**
  - `seg_desc_sieve_hit8`, `W20_CA`/`W20_CB`, 6-gate `boot_dp`, `w18_b1_row_sec_2sided_reg`.
