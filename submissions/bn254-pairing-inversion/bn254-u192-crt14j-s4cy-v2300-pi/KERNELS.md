# BN254 v2300 Scalar ARMv8.7-A+LS64+LSE Kernels
Dual-target `clang -Werror` clean (`arm64` & `aarch64-linux`, `-march=armv8.7-a+ls64+lse -mgeneral-regs-only`): 0 SIMD/FP/x18/ADRP/C6.2.155 overlap.

|File|Src B|`.text` B|`.text` SHA256|Rela|Role|
|---|---:|---:|---|---:|---|
|`kernels_desc.s`|52957|18892|`c7ae296e0cc9886a`|0|S4 FP/PT, E8, S2 LLL|
|`kernels_pt.s`|54226|25080|`02561ce75e02e202`|0|W23 JHi50 CRT14, W22 CRT14, FB/tile8|
|`kernels_v32.s`|56257|587892|`f32153143d69e85f`|3|W23 u192 LA + 4L Mont, S2, W18-19|
|`kernels_w11_boot_ecm.s`|60206|24868|`a8c69376c596f502`|77|S4 boot LLL, ECM|
|`kernels_w11_cof_b15.s`|59094|1279496|`de1576d2d6b20e6b`|0|NTT/COF, B1.5 unfold|
|`kernels_w11_dmr.s`|52972|871912|`0ee04572e9c25f5e`|0|W22 DL3_FAST, T6/11/3, SRT|
|`kernels_w11_s4.s`|59212|134884|`1518a1b9350fb725`|0|S4 Q2, PP3/P2 wheel|

- `_w23_crt14_jhi50_u384_ls64_asm`: `14+3` Joint-Hi10 CRT14 (`36 ld64b`/w, `32/32` `Em`-exact, `441.00`->`464.0`, `no_ls64=577.0`).
- `_w23_la_row_tail_u192_batch_asm`+`_w23_mont4_r254_batch_asm`: 192b `zeta_6` LA (`32/32`, `223.00`->`274.0`) + 254b 4L Mont (`32/32`, `151.00`->`159.0`).
