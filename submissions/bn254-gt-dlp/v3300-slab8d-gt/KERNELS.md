# v3300-slab8d-w27v2-r2 Kernels (ARMv8.7-A+LS64+LSE, C_ref=20000, 0 SIMD/FP/x18/ADRP)
desc=52054/2df892ce548218cb pt=42930/72174ce76d8a821f v32=48108/05391d890ff1a30d w11_boot_ecm=58243/04136895aa728241 w11_cof_b15=49356/4a2e5facb7c3df29 w11_dmr=46756/af046c945ced24bf w11_s4=56592/598628331c9b890f w23=19243/f195e328f28f5f74 w27=22126/00eeea4cf3556078
`kernels_w11_dmr.s`: W27v2-5pat affine 8D-o4 slab (`_w27s_o4_strip_dispatch_asm` w/ B>=-64*W_s crp fix fc=22.05, `_w27s_slab_direct_t7_{ls64,nols64,v80}_asm`, `t6d..t1d`, `t0e`, `p1_/p2_/p11_/p12_/p21_`).
`kernels_w23.s`: `w27_norm_{g_split,f}_ls64_asm` 1932.0/2969.4 Ir.
`kernels_w27.s`: `crt14_p51` 456.75<=457.0, `pack14_p51` 15.225<=15.25, `la_u192` 273.05<=274.0, `mont4_r254` 158.55<=159.0.