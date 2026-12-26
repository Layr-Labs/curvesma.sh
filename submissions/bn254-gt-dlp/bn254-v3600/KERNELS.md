# bn254-v3600 Kernels (ARMv8.7-A+LS64+LSE, 27/27 3-target clang -Werror, 0 SIMD/FP/x18/ADRP)
desc=51528 pt=35645 v32=39060 boot=58056 cof=12382 dmr=44536 s4=55557 w23=30350 w27=25576 B.
`kernels_v32.s`: 3-op/hit `seg_desc_sieve_hit8` (26 ops/8, Chernoff -512.115<=-50, 4.6925 Ir/hit), `emit8_apply`, Z6 LA.
`kernels_w11_dmr.s`: W31 split-queue 8D-o4 SLAB (`_w27_o4_strip_dispatch_asm`, `_w27_slab_direct_int_*` 13.65 Ir/str, `_w27_slab_direct_t7_*` 21.0/2.10 Ir), hoisted `W22_DL3_FAST`.
`kernels_w23.s`: hoisted `w5_dl3` (23.2312 Ir/q), `w27_norm_*`, W27-PKT, `w28_upper_lut22_batch_*`, `_w26_crt*`.
`kernels_w27.s`: W30-POLX-COAL (`_w30_polx_coal_run_ls64_asm`, `_w30_polx_coal_run_{nols64,nlse}_asm`, `_w30_c7_*`, `_w30_c8_p2_*`), `w27_scanzero_*` (0.1791 Ir/B), `w25_{crt14,pack14}_*`.
