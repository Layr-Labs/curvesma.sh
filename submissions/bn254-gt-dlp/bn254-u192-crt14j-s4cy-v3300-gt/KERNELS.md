# v3300 Scalar ARMv8.7-A+LS64+LSE Kernels (`clang -Werror` 18/18, 0 SIMD/FP/x18/ADRP)
desc=52054 pt=42930 v32=48108 w11_boot_ecm=58243 w11_cof_b15=49356 w11_dmr=42448 w11_s4=56592 w23=19243 w27=22126 B.
`kernels_w23.s`: `w27_norm_{g_split,f}_ls64_asm` 1932.0/2969.4 Ir, W23 gap/MR3/MR4, W24 D5, W25 DL3/UP14/PKT.
`kernels_w27.s`: `w26_scanzero` 0.1849/0.2675, `w26_b15_unfold` <=2.445/2.263, `w25_snap` <=2.1329, `_w26_b15_apply_c3` <=1.874, `w25_crt14_p51` 435->456.75<=457.0, `w25_pack14_p51` 203->15.225<=15.25, `_w23_la_row_tail_u192` 223->273.05<=274.0, `_w23_mont4_r254` 151->158.55<=159.0.
