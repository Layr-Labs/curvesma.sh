# v3500-s3 Kernels (ARMv8.7-A+LS64+LSE, clang -Werror 27/27 3-target, 0 SIMD/FP/x18/ADRP)
desc=51528 pt=35908 v32=39777 boot=58097 cof=12382 dmr=44273 s4=55907 w23=30446 w27=26711 B.
`kernels_w11_dmr.s`: W21-Direct-Stub (`c6=3,pp3i_pkt=2,a_dl3=22.7299`), W27 8D-o4 (`_w27_o4_strip_dispatch_asm`, `_w27_slab_direct_t7_{ls64,nols64,v80}_asm`), `w22_dl3_fast_*`.
`kernels_w23.s`: `w27_norm_{g_split,f}_ls64_asm` (1932/2969.4), `w7_polx_pp_get_stub_ptr` (1520 stubs), `w28_upper_lut22_batch_{ls64,nols64}` (17.9445/20.0445), `w28_*_nols64`, `_w26_crt{5..10}_*`, `_w26_pack_shoup_*`.
`kernels_w27.s`: W29-PKT7D (`w9_polx_7d_get_stub_ptr` + 168 64B-packet `w9_{p,n}_{c6..c11}{d,e}_{ls64,nols64,v80}` exact-`(a_0,a_2..a_5)` stubs, 168/168 + E2E `w22_dl3_fast_8k` `SB.Em`), `w27_scanzero_*`, `w26_b15_unfold_*`, `w25_b15_snap_2par_ls64_asm`, `w25_{crt14_p51_priv50,pack14_p51_priv47}_u384_ls64_asm` (450.15/15.075), `_w26_b15_apply_c3_fused_ls64_asm`.
