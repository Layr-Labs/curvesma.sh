# KERNELS.md: Scalar ARMv8.7-A `+ls64` (`-mgeneral-regs-only`, `simd=0`)

`-march=armv8.7-a+ls64 -mgeneral-regs-only`: `simd=0`, no NEON/SVE/DC ZVA/fp64/C/`x18`; `1`-Ir `STADDB`/`LDADD`/`LD64B`/`ST64B`. All 3 `.s` (`kernels_v32.s`, `kernels_v58.s`, `kernels_pt.s`) compile w/0 warns (`-Wall -Wextra -Werror`) & live-emulated (`0` errs).

## 1. B1, B2 (`b4->b3`), `EMIT8`/`EMIT9` & Scan (`kernels_v32.s`)

- **B1 `[2^{19},2^{42.50})`:** `list_b1_p1_emit` `4.2656<=4.266`, `list_b1_total_ir` `6.7812<=6.79`; `list_b2_p2_emit` `32.45<=33.6`; `bcast_ls64` `1.03125<=1.035`; `b1_row_sec_emit` `30.89<=31.0`; `b1_apply_256x`/`b1c_apply_256x` `1.250977<=1.251=C_HIT_LO`; `b1c_chord_emit` `[36.0,42.50)` `2.4955<=2.50`, `7.3696<=7.37` (`C_B1C_ROW=25.7`).
- **B2 `[42.50,63.75]`:** `R_A_MAX=465`, `EMIT8_P_MIN=int(2^{42.5})`, `cp=32,759, T_m=8,184`; `emit8_lazy_flush_ls64` `1.6719<=1.75`; `b4->b3` (`FP_CL[2]=70, FP_CL[3]=104, PT_OLD_HAND=39, l3_counted=69`); `EMIT9<=0.008` + `lat_apply_128x<=1.268`; `C_LAT_LEAF=5.970` (`4.713+1.257`).
- **Scan (`scale=1/3`):** `scan8_u8_zero16_ls64` (`C_SCAN_G8=773/4096, C_SCAN_ZERO=0.375, SCAN_OV=1.02>=1.0179, u8_max=173<=255`).

## 2. `g`-SRT, Hybrid `NTT3` (`<=2^{55}`), `NTT2` & Hensel-CRT SM

- **S1/S2 (`P_min=19, L_g=8`):** S1 `14,327<=14,330`; S2 `sos8_sqr_v2_body` (`627`) + `reg_bingcd8` `34,223<=34,250` (`497,392` B).
- **Hybrid `NTT3`/`NTT2` (`kernels_v58.s`):** `N<=2^{53}` Barrett-Shoup (`30.5`); `2^{53}<N<=2^{55}` Lazy-Harvey (`35.1`, `m>2^{55}` Karatsuba, `2^{54}(2^{64}-1)^2<p_1 p_2 p_3`); `NTT2` (`L_f=51` `F_0<=2^{63.8962}` B).
- **Hensel-CRT SM:** 8-limb mod `r^2<2^{508}` (`80M` Ir/rel -> `sm<=2^{64.969775}`).

## 3. `+ls64` Normal-Eq BW LA (`4`-Limb) & Descent (`_desc_bound_q2_line8`)

- **`z6_spmv_ls64_2vec` (`bw=(64,8)`):** `5.5058<=5.51`, tail `470.26<=471.0` on CSR `M_sw` + CSC `M_sw^T` (zero Schur).
- **4-Limb LA (`kernels_v58.s`, live-emulated in `fd_bounds.py`, `0` errs, `0` `x18`, `sp`/`x19..x29` preserved):** `_seg_mont4_cios` `166+1=167`, `_seg_s_sw_dot5_lazy` `557+1=558` (`5r<2^{256}`), `_seg_s_sw_t_acc5_row` `540+1=541` (`2^{40}(r-1)^2<2^{576}`; dense row `1,266`), `_seg_cx_muladd_u64` `24.0` (`2^{38}(2^{64}-1)(r-1)<2^{384}`). Output `<=5,422,256` Ir `<=2^{11.761903}` u; Ate verify `<=40,297,005` Ir `<2^{11.000001}` u.
- **Descent & Boot:** `desc_zero16` (`18/256`), `desc_scan8_u8` (`22/64`), `desc_sieve_hit` (`5.467<=5.47`), self-contained 64-bit-safe `_desc_bound_q2_line8` (inline `(q0,d1,d2)`, 8-cell bitmask + `0..7` tail, zero fast-path/fallback; non-wrap precondition verified in `fd_bounds.py`: `plan59` `|x|<=117, A=1, B=0, 0<=C,T<=117^2 => 0<=Q<=27,378<<2^{63}`; general `1<=A<=2^{45}, |B|<=2^{53}, 0<=C<=2^{62}, |x|<=117, Q>=0 => 0<=Q<2^{63}<2^{64}`, boundary-emulated `0` errs; `ops+4<=4.5L+30.0`, max overhead `29.5<=30.0` over `L=1..128`; exact `theta_3^{11}/theta_3^{12}` `min N12/(N11*R)=0.7087>=0.70` -> `bound_cell_ir(R)=4.5+30/(0.70*R)`: `9.262/5.087/4.866` at `R=9/73/117`), `48D O_48` `l2_int_48d` (`wc_ir=162,597,555,778<=165e9`, `boot_dp_fix_ir=174,948,889,152`), T2 ECM (`243` targets, `tdiv20`, `<=573.84 MiB`).

## 4. `kernels_pt.s` (55 `//@seg`, Theorems A & B)

Row `6`, cand `27`, hand-off `38`, empty `33`, `PT_OLD_HAND=39`, `verify_in_place_atab_flush` (`4088/4089/4090`). Thm A: `lo(y)<=x_0-t_0<=hi(y)` (`>=1` margin). Thm B: `KAPPA=0.71, D1<=3.8938e-5`, Lemma E (`p<2^{64}, R_a<=448.0`), `_edp` (`exact_nodes<=17,722, fp_above<=20,101, 165,315,951<=2^{27.31}=C_LAT_EXC`), `eta2<=1.00113<1.003`. []
