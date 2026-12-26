# v3500-r12 Kernels (ARMv8.7-A+LS64+LSE, clang -Werror 27/27 3-target, 0 SIMD/FP/x18/ADRP)
desc=51237 pt=35862 v32=38989 boot=58017 cof=12262 dmr=43173 s4=55532 w23=30078 w27=25709 B.
dmr: W21DS + W27v2-o4 + w22_dl3_fast x12/x13 hoist (112/112 SB.Em).
v32: K_DH_17_NOTBNZ 3-op (DW._aj=4.6925, 128KiB slab, r_max=48, dead .L1:).
w23: w5_dl3 x13 hoist (22.2285) + w27_norm + LUT22 + _w26_crt/pack.
w27: W29-PKT7D (168 w9_* stubs, E2E w22_dl3_fast_8k) + CRT14/Pack14 + sz.
