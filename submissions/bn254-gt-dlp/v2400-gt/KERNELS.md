# BN254 v2400 Scalar ARMv8.7-A+LS64+LSE Kernel Inventory
Dual-target `clang -Werror` (`arm64-apple-macos14` & `aarch64-unknown-linux-gnu`, `-march=armv8.7-a+ls64+lse -mgeneral-regs-only -ffixed-x18`): 0 SIMD/FP/SVE, 0 `x18`, 0 `ADRP`/GOT/PLT, strict C6.2.155 non-overlap.

|File|Src B|`.text` B|`.text` SHA256|Rela|Role|
|---|---:|---:|---|---:|---|
|`kernels_desc.s`|52957|18892|`79ec0584d81c0bd2`|0|S4 FP/PT, E8, S2 LLL|
|`kernels_pt.s`|56674|33184|`24cc3c5f53270cf6`|5|W24 COF-GAP-MR + CRT6-varT + CRT7/9/10/14, W22 CRT14, W19-W21|
|`kernels_v32.s`|50856|586200|`e64669fd4e6463ac`|3|S2 upper, W18 2-sided B1, W19 LA/SM|
|`kernels_w11_boot_ecm.s`|60119|24868|`056a043cec83b8ac`|77|S4 boot LLL/SVP, Suyama-12 ECM|
|`kernels_w11_cof_b15.s`|54197|1279496|`91440d4847c1029b`|0|W10-W17 NTT/COF, W20 B1.5|
|`kernels_w11_dmr.s`|45657|871912|`55d7f2ceec922735`|0|W22 14T DL3, T6/T11/T3, drain_r256, SRT|
|`kernels_w11_s4.s`|58819|134884|`0f1d259c64317537`|0|S4 Q2 ellipse, W20 S4 PP3/P2|

W24 `stor_bound.Em` (`pc=0..ret` +5%): gap `12.60<=13.0`, 132b MR `39986.1<=40000`, 198b MR `56268.5<=56300` (`0 FN/0 FP`); CRT6-varT `T=128..176` `202.49<=203.0` (`no_ls64` `231.0`), CRT7@192 `205.60<=206.0` (`252.85<=253.0`), CRT9@256 `319.07<=320.0` (`378.92<=379.0`), CRT10@256 `374.75<=375.0` (`440.90<=441.0`), CRT14@384 `668.85<=669.0` (`851.55<=852.0`). All 6 untouched `.s` match `v2200b` `.text` bit-identically.
