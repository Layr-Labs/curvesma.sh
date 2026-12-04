# KERNELS.md: Scalar ARMv8.7-A `+ls64` (`-mgeneral-regs-only`, `simd=0`)
`-march=armv8.7-a+ls64 -mgeneral-regs-only`: `simd=0`, no NEON/SVE/DC ZVA/fp64/C/`x18`; `1`-Ir `STADDB/LDADD/LD64B/ST64B`. All 3 `.s` (`kernels_v32.s`, `kernels_v58.s`, `kernels_pt.s`) compile w/0 warns (`-Wall -Wextra -Werror`) & live-emulated (`0` errs).

## 1. B1, B2 (`b4->b3`), Deterministic Bareiss 12D LLL, Shell-Free `EMIT8`/`EMIT9` & Scan (`kernels_v32.s`)
- **B1 `[2^{19},2^{41.0})`:** `list_b1_p1_emit` `4.2656<=4.266`, `list_b1_total_ir` `6.7812<=6.79`; `list_b2_p2_emit` `32.45<=33.6`; `bcast_ls64` `1.03125<=1.035`; `b1_row_sec_emit` `30.89<=31.0`; `b1_apply_256x`/`b1c_apply_256x` `1.250977<=1.251`; `b1c_chord_emit` `[35.0,41.0)` `2.4955/7.3696` (`C_B1C_ROW=25.7`).
- **B2 `[41.0,63.25]`:** `R_A_MAX=385`, `EMIT8_P_MIN=int(2^{41.0})`, `cp=32,759, T_m=8,184`; `emit8_lazy_flush_ls64` `1.6719<=1.75`; shell-free `EMIT8` (`E8_LOG2_V_LO=87.35<=87.727634`, 4,096-orb `ht_pool.b94` at `Ra_sim=369.0<=376.11`); `b4->b3` (`70/104/39, l3=69`); deterministic 2-stage Bareiss 12D LLL (`bareiss_lll_12d` in `ht_orbit`, Stage-1 `<=2^{28.42}` + Stage-2 `<=2^{30.53}` -> `univ_lat_b2_p61_ir_int=1,900,857,152<=2^{30.83}=C_LAT_LLL`, `s_max=19,052`, limbs `[8,12,8,4]`, zero fallback); `EMIT9<=0.008`+`lat_apply_128x<=1.268`; `C_LAT_LEAF=6.327` (`5.067+1.260`).
- **Scan (`scale=1/3`):** `scan8_u8_zero16_ls64` (`773/4096, 0.375, SCAN_OV=1.02, u8_max=174<=174`, explicitly asserted in `verify_exact_w2d_default`).

## 2. `g`-SRT, Hybrid `NTT3`/`NTT2` & Hensel-CRT SM
- **S1/S2 (`P_min=19, L_g=8`):** S1 `14,327<=14,330`; S2 `sos8_sqr_v2_body` (`627`)+`reg_bingcd8` `34,223<=34,250` (`497,392` B).
- **Hybrid `NTT3`/`NTT2` (`kernels_v58.s`):** `<=2^{53}` Barrett-Shoup (`30.5`); `2^{53}..2^{55}` Lazy-Harvey (`35.1`, `>2^{55}` Karatsuba); `NTT2` (`L_f=51, F_0<=2^{63.8962}` B).
- **Hensel-CRT SM:** 8-limb mod `r^2<2^{508}` (`80M` Ir/rel -> `sm<=2^{63.159488}`).

## 3. `+ls64` 4-Limb LA & Descent (`kernels_v58.s`)
- **LA (`bw=(32,6)`):** `z6_spmv_ls64_2vec` `5.5058<=5.51`, tail `470.26<=471.0`; `_seg_mont4_cios` `167`, `_seg_s_sw_dot5_lazy` `558`, `_seg_s_sw_t_acc5_row` `541` (dense `1,266`), `_seg_cx_muladd_u64` `24.0`. Output `<=2^{11.761903}` u; Ate verify `<2^{11.000001}` u.
- **Descent & Boot:** `desc_zero16` (`18/256`), `desc_scan8_u8` (`22/64`), `desc_sieve_hit` (`5.470<=5.47`); 64b `_desc_bound_q2_line8` (`R<=114<=117, ov 29.5`, `theta_3^{11}/theta_3^{12}>=0.7087`); `48D O_48` `l2_int_48d` (`76,860,773,573<=77e9=FIX_LLL`, `86,948,889,152` billed w/setup), T2 ECM (`342` one-rung ECM targets / `346` omega targets checked, `tdiv20`).

## 4. `kernels_pt.s` (55 `//@seg`, Theorems A & B)
Row `6`, cand `27`, hand-off `38`, empty `33`, `PT_OLD_HAND=39`, `verify_in_place_atab_flush` (`4088/4089/4090`). Thm A (`>=1`), Thm B (`KAPPA=0.71, D1<=3.8938e-5`), Lemma E (`p<2^{64}, R_a<=448.0`), `_edp` (`<=2^{27.31}`), `PT_BUILD_IR=2^{30.65}`, `eta2<=1.00113<1.003`. []
