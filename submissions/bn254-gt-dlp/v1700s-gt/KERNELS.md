# KERNELS.md (`v1700`, 7/7 `.s`, 0 Extra Files)

7/7 `.s`: `armv8.7-a+ls64`, GPRs excl. `x18`, `simd=0`, `ext_u=0` (W11..17), Clang 21 `-Werror` BIT-EXACT `.text`, `0` GOT/ADRP, `SP 16B`, 7-bit ASCII.
- **`kernels_w11_dmr.s` (`46` gF, `.text=15,162,036 B`):** 16-tier 1b `2z_BR-3` `DL3` (`8K..256M`, `W17_CLAT=4.59616`) + `T3_SORT(12)` (`53,248` stubs) + 4D`(8,8,6,6)` `w17_jv_cont_vertex_q16` + Clean-`Z_64` `w17_scanzero_b1run_batch` (`0.2020`) + `b15_c3_build_b0row_ls64` (`2.695`), `e8_owner_drain`.
- **`kernels_w11_cof_b15.s` (`33` gF, `.text=71,712 B`):** Garner `h2g54` (`87..343`/`115..400`), Shoup `mu>>56` Barrett bitpack (`[0,1.53q)<2q`), 8x-`ld64b` PW/LOO (`Z=3.95`), `g1g79` (`5.70/6.00/1.9323`), `tr8x8` (`5.0`), Winograd R3 (`20.0`), `w14_wrap_*`, `_w9_bingcd8_pornin_asm`.
- **`kernels_w11_s4.s` (`12` gF, `.text=6,733,300 B`, `0` rels/tb63):** `PolX3-S4(6)` `<5/3` + `W17S4_TC` + `.Ll2_fd` abelian jump + `UPPER_V6_H1_FF` (`32/32` `desc_b2` `7.73<=7.75,AA=5.95`), `w17_s4_pt_build_2z16`, `s4_prered_lll_w17` (`PAIR_SETUP_PT=(335K,290K,280K)`), `w15_s4_q2_ellipse_scan` (`33.5`), B1 LS64 (`1.27`/`2.63`).
- **`kernels_w11_boot_ecm.s` (`32` gF, `.text=25,472 B`, `0` GOT/ADRP, unchanged vs `v1600`):** W16 `ecm_s2_*_w16` + W15 `ecm_*_w15` (`9.5L+35` add/sub) + `boot_prered_lll_w10`/`svp` (`<=25.0M`).
- **`kernels_{v32,pt,desc}.s`:** Audited `v700..v1600` (`s2_prered_lll_w13`, `w13_fb_roots_p66`, `16K HT2`, `NTT3_54`, `TG-CSR`).
