# v3350-r10 Kernels (ARMv8.7-A+LS64+LSE, 0 SIMD/FP/x18/ADRP, clang -Werror 9/9)
desc=51528 pt=35908 v32=39772 boot=58097 cof=12382 dmr=45670 s4=55907 w23=30422 w27=22696 B.
`clang -target aarch64-linux-gnu -march=armv8.7-a+ls64+lse -c -Werror -mgeneral-regs-only -ffixed-x18`: 9/9 PASS.
`kernels_w11_dmr.s`: W21DS + W27v2-5pat+LDE (`_w27s_o4_strip_dispatch_asm`, `fi=15.75,fc=21.0,sc=10.5`, 7 shapes, 12263 hits, 0 OOB) + `w22_dl3_fast_*` x12/x13 hoist (14 funcs, `a_dl3=22.2285`, 112/112 SB.Em errs=0).
`kernels_v32.s`: `seg_desc_sieve_hit8` fused 3-op `K_DH` (`add x3,x2,\i,lsr #17; ldadd x1,x0,[x3]; str \i,[x0]`), `DW._aj=4.6925` (`x1=8`, `0<=off<2^17`, 128KiB slab, `mu<=2048`, `r_max=48`, `log2(p_ovf)=-512.1151`, dead `.L1:`, producer outside `.s`).
`kernels_w23.s`: W21DS + `w5_dl3_*` x13 hoist (28 funcs, `w25_a_dl3=22.2285`) + `w27_norm` + W27-PKT + LUT22 + `_w26_crt*`/`pack*`.
`kernels_w27.s`: `scanzero` 0.1837/0.2660, `unfold` 2.1988/2.0352, `snap_2par` 2.1328, `crt14_p51` 450.15, `pack14_p51` 15.075, `apply_c3_fused` 1.873.
