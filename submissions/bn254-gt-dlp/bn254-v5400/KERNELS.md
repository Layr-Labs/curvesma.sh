# BN254 bn254-v5400 Scalar AArch64 Kernels

All 9 `.s` translation units compile cleanly (`27/27 PASS`) under `-mgeneral-regs-only -ffixed-x18 -Werror` across `aarch64-linux-gnu` (`+ls64`, `+ls64+lse`) and `arm64-apple-darwin` (`+ls64`), with 0 SIMD/FP/x18/ADRP/libc instructions and full `SB.Em` live verification in `pt_pop.py::Fl()`, `pt_pop.py::_Zb()`, `v25_verify.py`, `boot_dp.py::verify_w5170_kernels()`, and `audit_bn_cm.py`.

## Active Certified Kernel Stack (Zero BLK-1, Zero W32-COF612, Zero p_mid=35)
- `kernels_w11_dmr.s` (`W54_W43_T8` + `W42` + `W22_PO`):
  - `_w43_slab_t8_ls64_asm` / `_w43_slab_t8_nols64_asm` / `_w43_slab_t8_v80_asm`: descending-label 8-hit/packet slab emitter (`.if \c!=16`, 5-insn loop header billed in `6.37*fi`, zero overflow), live-emulated in `v25_verify.py::w43_t8_emu()` across all 16 hit counts `be in {1,3,7,8,9,14,15,16,17,23,128,135,136,137,143,271}` with exact byte-output & cycle parity `cy[1]-cy[0]-5 == _t8c(be, mi)`.
  - `_w29_o4_fastpush_asm`, `_w42_slab_npk1_off_ls64_asm`, `W22_DL3_FAST` (20 shapes, `HT_W9=21.0368`, `Gl_W9=24.1868`).
- `kernels_w23.s` (`W33` + `L4-W22` 9-Word Chord Setup & `tbnz` `dl3_s4`):
  - `_w23_cof_gap_filter_asm` (`BP=202`), `v5050_dl3_s4_ls64` / `nols64` (`HT=20.5971`, `Gl=23.7471`), `w5220_h3_chord_setup_ls64_asm` / `nols64_asm` (9-word 88B stride, `M5=19.60`, `KV=21.80`, zero-shim chained in `pt_pop.py::df()`), `_w32_crt10_priv47_u256_ls64_asm`, `_w32_pack_priv40_u256_g10_ls64_asm`, `v4300_k3_s4_ls64`.
- `kernels_pt.s` (`W21` + `W48-PT16-V5`):
  - `w21_b15_build_batch_fwd_ls64` / `rev_ls64` (`W21_T8F`, honest `W21_B15_BLD=1.5173`, `HA=2.36`), `w49_pt16_fused_ls64_asm` (4096 buckets, `1.42e3/0.38`, `sb=8..12`).
- `kernels_w27.s` (`W48-B15-UNFOLD-HI` + `W52-B15-REAL` + `priv52 CRT14` + `scanzero`):
  - `w32_crt14_p51_priv52_u384_ls64_asm` (14/14 true `3*2^51+1` primes, `di[13]=187*3*2^51+1`, `W32_COF612_ON=False`), `w32_b15_unfold_full8_ls64_asm`, `w48_b15_unfold_hi_ls64_asm` (`W32_U_F8=0.8200`), `w52_b15_unfold_z12_1span_dir_asm` (and 4 sibling `z12/z3` kernels, `dp=1.7800`, `dm=1.7600`), `w30_polx_7d_get_stub_ptr`, `w27_scanzero_12x8_ls64_asm` / `64l_nols64_asm` (honest `W24_SZ_LT=0.1838`).
- `kernels_w11_cof_b15.s` (`W52_COF_NTT` + `W48-HNF-LLL12-V3`):
  - 6 fused 3-tier `R64` NTT kernels (`w52_ntt_r64_lo_ls64_asm` etc.), `w52_ntt_r8_*`, `w52_ntt_leaf8_*`, 5 zero-`smulh` `umulh` kernels, `w52_pw_mul_shoup_fan4_ls64_asm`; `w48_hnf_lll12_ls64_asm` (`KZ=184,000 Ir`, 128-bit overflow-guarded, live-verified across 13 primes incl. `0x37c3a05d09b`).
- `kernels_desc.s` (`v5170` Non-Collection 7-Kernel Suite):
  - `w5170_la_unit4_ls64_asm`, `w5170_la_tgcsr_ext32_ls64_asm`, `w5170_la_row_tail_z6_ls64_asm` (`c_tail_z6=210.0`), `w5170_sm_mont8_ls64_asm`, `w5170_fb_roots_p68_ls64_asm`, `w5170_desc_direct_hit8_ls64_asm` (`_aj=1.50`), `w5170_desc_norm_td_ls64_asm`.
- `kernels_v32.s`, `kernels_w11_boot_ecm.s`, `kernels_w11_s4.s`: `seg_desc_sieve_hit8`, `W20_CA`/`W20_CB`, 6-gate `boot_dp`, `w18_b1_row_sec_2sided_reg`.
