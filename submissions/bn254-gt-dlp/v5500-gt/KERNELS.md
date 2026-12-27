# BN254 bn254-v5500 Scalar AArch64 Kernels

9 `.s` files (`18/18` `-mgeneral-regs-only -ffixed-x18 -Werror` macOS+Linux `+ls64+lse`, `ld -r`, 0 SIMD/FP/x18/ADRP/libc, live `SB.Em` verified):

- `kernels_pt.s`: `w49_pt16_fused_ls64_asm` (Design N6B zero-bitmap `ld64b` 4-bkt skip, 0 stack buf, `30.0*nc+1.52*nb`, `W22_PT16_IR=(1.55e3,1.52)`), `w21_b15_build_batch_{fwd,rev}_ls64` (`1.5173`).
- `kernels_w11_dmr.s`: `_w43_slab_t8_ls64_asm`, `_w29_o4_fastpush_asm`, `_w42_slab_npk1_off_ls64_asm`, `W22_DL3_FAST`.
- `kernels_w23.s`: `v5050_dl3_s4_ls64` (`K3L=20.5971`), `w5220_h3_chord_setup_ls64_asm`, `_w23_cof_gap_filter_asm` (`BP=202`), `_w32_crt10_priv47_u256_ls64_asm`, `_w32_pack_priv40_u256_g10_ls64_asm`.
- `kernels_w27.s`: `w32_crt14_p51_priv52_u384_ls64_asm`, `w32_b15_unfold_full8_ls64_asm`, `w48_b15_unfold_hi_ls64_asm`, `w52_b15_unfold_z12_1span_dir_asm`, `w30_polx_7d_get_stub_ptr`, `w27_scanzero_12x8_ls64_asm`.
- `kernels_w11_cof_b15.s`: `w52_ntt_r64_lo_ls64_asm`, `w48_hnf_lll12_ls64_asm` (`KZ=184k`).
- `kernels_desc.s`, `kernels_v32.s`, `kernels_w11_boot_ecm.s`, `kernels_w11_s4.s`: `w5170_la_unit4_ls64_asm` (+6 `w5170_*`), `seg_desc_sieve_hit8`, `W20_CA/CB`, 6-gate `boot_dp`.
