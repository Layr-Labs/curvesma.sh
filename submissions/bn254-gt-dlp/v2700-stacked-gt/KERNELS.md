# BN254 v2700-stacked Scalar ARMv8.7-A+LS64+LSE Kernels
Dual-target `clang -Werror` clean (`aarch64-linux-gnu` / `arm64-apple-macos14` `-march=armv8.7-a+ls64+lse -mgeneral-regs-only`): 0 SIMD/FP/x18/ADRP/LS64 overlap.
|File|B|
|---|---:|
|`kernels_desc.s`|52806|
|`kernels_pt.s`|44795|
|`kernels_v32.s`|49034|
|`kernels_w11_boot_ecm.s`|58697|
|`kernels_w11_cof_b15.s`|52542|
|`kernels_w11_dmr.s`|42448|
|`kernels_w11_s4.s`|56592|
|`kernels_w23.s`|14673|
|`kernels_w27.s`|19678|
Emulated in `w23_verify_all_kernels`: `kernels_w23.s` (W23 COF gap/MR3/MR4, W24 D5, W25-DL3/UP14/PKT) + `kernels_w27.s` (`w26_scanzero_12x_ls64_asm` `0.1849`, `w26_scanzero_postidx_nols64_asm` `0.2675`, 5x `w26_b15_unfold_*_dir_asm` `2.1988<=2.435` / `2.0352<=2.263`, `w25_b15_snap_2par_ls64_asm` `2.1328<=2.1329`, `w25_crt14_p51_priv50_u384_ls64_asm` `476.70`, `w25_pack14_p51_priv47_u384_ls64_asm` `16.95`, `_w26_b15_apply_c3_fused_ls64_asm` `1.873<=1.874`).
