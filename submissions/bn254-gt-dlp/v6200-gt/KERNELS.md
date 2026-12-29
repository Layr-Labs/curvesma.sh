# BN254 v6200 Scalar AArch64 Kernels

9 `.s` (`18/18` `-mgeneral-regs-only -ffixed-x18 -Werror` macOS+Linux `+ls64+lse`, `ld -r`, 0 SIMD/FP/x18/ADRP/libc):
- `kernels_pt.s`: `w49_pt16_fused_ls64_asm` (`26.60*nc+1.10*nb`), `w21_b15_build_batch_{fwd,rev}_ls64`.
- `kernels_w11_dmr.s`: `_w43_slab_t8_ls64_asm` (U=32 branchless fallthrough), `_w29_o4_fastpush_asm`, `_w42_slab_npk1_off_ls64_asm`, `_w20_srt_leaf_198_asm`, `_w20_srt_leaf_383_asm`, `_w20_srt_leaf_472_asm` (`1255/3985/5850`).
- `kernels_w23.s`: `v5050_dl3_s4_ls64` (`ld64b`-framed `w5_dl3`, `20.2355`), `w5220_h3_chord_setup_ls64_asm` (0 callee-save U=32, `17.23`), `_w23_mr{3,4}_base2_asm` (`14833/34626`), `w23_d5_strip68_u472_asm` (`2449/2301`), `_w32_crt10_priv47_u256_ls64_asm`, `_w32_pack_priv40_u256_g10_ls64_asm`.
- `kernels_w27.s`: `w32_crt14_p51_priv52_u384_ls64_asm`, `w32_b15_unfold_full8_ls64_asm`, `w52_b15_unfold_z12_1span_dir_asm`, `w30_polx_7d_get_stub_ptr`, `w27_scanzero_12x8_ls64_asm` (`0.1826`), `_w26_b15_apply_c3_fused_ls64_asm` (`1.8468`).
- `kernels_w11_cof_b15.s`: `w52_ntt_r64_lo_ls64_asm`, `w58_ntt_leaf64_lo_ls64_asm` (`2.174/2.185`), `_w15_r3_dit_x8_ls64_asm`, `w48_hnf_lll12_ls64_asm` (Pass-3, `KZ=136.5k`, `DF=105/113/124k`).
- `kernels_desc.s`, `kernels_v32.s`, `kernels_w11_boot_ecm.s`, `kernels_w11_s4.s`: `w5170_la_unit4_ls64_asm` (`5.434`), `w5170_la_row_tail_z6_ls64_asm` (`IH=164.1`), `seg_desc_sieve_hit8` (`1.313`).
