# BN254 v2600-stacked Scalar ARMv8.7-A+LS64+LSE Kernel Inventory
Dual-target `clang -Werror` clean (`aarch64-linux-gnu` and `arm64-apple-macos14` `-march=armv8.7-a+ls64+lse`): 0 SIMD/FP/SVE, 0 `x18`, 0 `ADRP`/libc, strict C6.2.155 non-overlap, bit-identical `.text` SHA-256 across lossless comment/macro compaction.

|File|Src B|`.text` B|`.text` SHA256|Rela|Role|
|---|---:|---:|---|---:|---|
|`kernels_desc.s`|52806|18892|`c7ae296e0cc9886a`|0|S4 FP/PT descent, E8 sweep, S2 LLL|
|`kernels_pt.s`|44795|23164|`44a1e0e8ce81d1bc`|0|W22 CRT14, W19 FB/pack, W20 norm, W21 tile8/rem3|
|`kernels_v32.s`|50382|586200|`3d37ea7875e1a798`|3|S2 upper, W18 B1, W19 LA/SM|
|`kernels_w11_boot_ecm.s`|58697|24868|`a8c69376c596f502`|77|S4 boot LLL/SVP, Suyama-12 ECM|
|`kernels_w11_cof_b15.s`|52542|1279496|`de1576d2d6b20e6b`|0|W10-W17 NTT/COF, W20 B1.5 unfold/scanzero|
|`kernels_w11_dmr.s`|42448|871912|`0ee04572e9c25f5e`|0|W22 14T DL3, T6/T11/T3, drain_r256, W20 SRT|
|`kernels_w11_s4.s`|56592|134884|`1518a1b9350fb725`|0|S4 Q2 ellipse, W20 S4 PP3/P2 wheel|
|`kernels_w23.s`|24404|55584|`60d33594f989c928`|6|W23+W24+W25 83 symbols (14 W23/W24 + 69 W25)|

## Emulated Wave-23/24/25 Constants (`w23_verify_all_kernels`)
- W23 (4): `_w23_cof_gap_filter_asm` (`<=14<=16`), `_w23_mont_inv64_asm`, `_w23_mr3_base2_asm` (`26250<=27000`), `_w23_mr4_base2_asm` (`59174.9<=60000`).
- W24 (10): `w23_d5_strip68_u472_asm` (`1290`), `w23_scanzero_fast_ls64_asm` (`0.1880`/`0.2865`), `w23_b15_snap_pack8_ls64_asm` (`2.2641<=2.2645`), 5x `w24_b15_unfold_*_pack8_asm` (`2.5073<=2.5150`, `2.4679<=2.4750`), `_w23_mont_mul{3,4}_asm`.
- W25 (69): `w24_crt14_priv50x10_u384_ls64_asm` (`484.05`/`597.45`), `w24_pack14_priv47_u384_ls64_asm` (`16.95`/`20.10`), 28x `w5_dl3_*_{ls64,nols64}` + `w5_dummy_stub` (`a_dl3=23.4819`/`26.6319`, `b_dl3=27.30`/`30.45`), 2x `w5_upper_lut14_batch_{ls64,nols64}` (`LUT15` 32768-entry `1.0005x`, `18.9945`/`22.1445`, `17.3250`), 36x `w5_polx_{p,n}_{t7e..t27d}_{ls64,nols64}` + `w5_polx_pp_get_stub_ptr`.
