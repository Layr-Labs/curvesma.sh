# v3300-slab8d Kernels (ARMv8.7-A+LS64+LSE, clang -Werror 18/18, 0 SIMD/FP/x18/ADRP)
desc=52054 pt=42930 v32=48108 boot=58697 cof=51310 dmr=46057 s4=56592 w23=19310 w27=18911 B.
`kernels_w11_dmr.s`: W27 8D-o4 slab (`_w27_o4_strip_dispatch_asm`, `_w27_slab_direct_t7_{ls64,nols64,v80}_asm`, 9862 hits, 0 OOB) + W20/W22 DMR/DL3.
`kernels_w23.s`: `w27_norm_g_split_ls64_asm` 1932.0 Ir, `w27_norm_f_ls64_asm` 2969.4 Ir, W23/W24/W25-DL3/UP14/PKT.
`kernels_w27.s`: `w26_scanzero_12x` 0.1849/`postidx` 0.2675, `w26_b15_unfold` 2.1988<=2.445/2.0352<=2.263, `w25_snap` 2.1328, `w25_crt14` 476.70, `w25_pack14` 16.95, `w26_b15_apply_c3` 1.873.
