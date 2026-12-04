# KERNELS.md: Scalar ARMv8.7-A `+ls64` (`-mgeneral-regs-only`, `simd=0`)

`-march=armv8.7-a+ls64 -mgeneral-regs-only`: `simd=0`, no NEON/SVE/DC ZVA/fp64/C/`x18`. Disclosed `1`-Ir atomics: `STADDB`/`LDADD`, `LD64B`/`ST64B` (even GPR `t<=22`, `Xn%64==0`, NC). All 3 `.s` (`kernels_v32.s`, `kernels_v58.s`, `kernels_pt.s`) compile w/0 warnings (`-Wall -Wextra -Werror`) & live-emulated (`0` errs; default + `kernels`/`pt`/`hx`).

## 1. B1, B2 (`b4->b3`), `64x256 KiB` `EMIT8`/`EMIT9` & Scan (`kernels_v32.s`)

- **Lists & B1 `[2^{19},2^{42.50})`:** `list_b1_p1_emit` `4.2656<=4.266`, `list_b1_total_ir` `6.7812<=6.79`; `list_b2_p2_emit` `32.45<=33.6`; `bcast_ls64` `1.03125<=1.035`; `b1_row_sec_emit` `30.89<=31.0`; `b1_apply_256x`/`b1c_apply_256x` exact `1.250977<=1.251=C_HIT_LO` (billed directly); `b1c_chord_emit` `[36.0,42.50)` `2.4955<=2.50`, `7.3696<=7.37` (`C_B1C_ROW=25.7`).
- **64/64 `256 KiB` `EMIT8`/`EMIT9` + `b4->b3` (`[42.50,63.25]`):** `R_A_MAX=465`, `EMIT8_P_MIN=int(2^{42.5})`, `cp=32,759, T_m=8,184, 0x30000/~0x3FFFF, p_overflow=0`; `emit8_lazy_flush_ls64` `1.6719<=1.75`; `body_4->body_3` (`FP_CL[2]=70, FP_CL[3]=104, PT_OLD_HAND=39, l3_counted=69`); `EMIT9<=0.008` + `lat_apply_128x<=1.268`; `C_LAT_LEAF=5.765` (`4.508+1.257`).
- **Scan (`scale=1/3`):** `scan8_u8_zero16_ls64` (`C_SCAN_G8=773/4096, C_SCAN_ZERO=0.375, SCAN_OV=1.02>=1.0179, u8_max=173<=255`).

## 2. `g`-SRT, Hybrid `NTT3` (`<=2^{55}`), `NTT2` & Hensel-CRT SM

- **S1/S2 (`P_min=19, L_g=8`):** S1 `14,327<=14,330`; S2 `sos8_sqr_v2_body` (`627` ops) + `reg_bingcd8` `34,223<=34,250` (`497,392` B).
- **Hybrid `NTT3` (`kernels_v58.s`) & `NTT2`:** `N<=2^{53}` Barrett-Shoup (`30.5`); `2^{53}<N<=2^{55}` Lazy-Harvey `7p/8p` (`35.1`: `l8=122, l7=130, ls0=21, lr3=32, lq1=37, lr2=17`, `m>2^{55}` Karatsuba split, `2^{54}(2^{64}-1)^2<p_1 p_2 p_3`); `NTT2` (`b in {54..44}`, `L_f=51` `F_0<=2^{63.8456}` B).
- **Hensel-CRT SM:** 8-limb mod `r^2<2^{508}` (`~70.1M` Ir, billed `80M` Ir/rel -> `sm<=2^{64.744474}`).

## 3. `+ls64` Normal-Eq BW LA (`4`-Limb `R_BN254<2^{254}`) & Descent (`_desc_bound_q2_line8`)

- **`z6_spmv_ls64_2vec` (`bw=(64,8)`):** `5.5058<=5.51=C_UNIT_5`, tail `470.26<=471.0=c_tail_z6` on CSR `M_sw` + CSC `M_sw^T` (zero Schur).
- **4-Limb `mont4` & Lazy `S_sw`/`S_sw^T`/`C_X` (`kernels_v58.s`, live-emulated in `fd_bounds.py::verify_v70_la_and_bound_kernels`, `0` errs, `0` `x18`, `sp`/`x19..x29` preserved):**
  - `_seg_mont4_cios`: `166+1=167=LA_MONT4_IR` (carry-free `T<2r<2^{255}`).
  - `_seg_s_sw_dot5_lazy`: `557+1=558` Ir (8-limb 5-term dot, `5r<2^{256}`).
  - `_seg_s_sw_t_acc5_row`: `540+1=541` Ir/row (9-limb acc, `2^{40}(r-1)^2<2^{576}`; combined dense row **`1,266=LA_DENSE_ROW_IR`**).
  - `_seg_cx_muladd_u64`: **`24.0=LA_CX_IR`** Ir/entry (6-limb acc, `2^{38}(2^{64}-1)(r-1)<2^{384}`). `G_T` verify `<=1.5e7` Ir `<2^{11.000001}` u.
- **Descent & Boot:** `desc_zero16` (`18/256`), `desc_scan8_u8` (`22/64`), `desc_sieve_hit` (`5.467<=5.47=SIEVE_HIT`), self-contained range-proved `_desc_bound_q2_line8` (computes `(q0,d1,d2)` from `(A,B,C,x0)` inside ASM + 8-cell bitmask loop + exact `0..7` tail, ZERO fallback on the certified descent-chord domain `R<=117, |x|<=117, L<=235`: Euclidean `A=1, B=0, 0<=C,T<=117^2 => 0<=Q(x)<=27,378<<2^{63}` and general positive-definite `1<=A<=2^{45}, |B|<=2^{53}, 0<=C<=2^{62}, T<2^{63}, B^2<=4AC => 0<=Q(x)<2^{63}<2^{64}` [zero `u64` wrap proved in `fd_bounds.py` `overflow_proofs_ok` + boundary emulation at `nc=235`], `ops(L)+1(ret)+3(outer)<=4.5L+30.0`, max overhead `29.5<=30.0`; exact `theta_3^{11}/theta_3^{12}` certifies `min N12/(N11*R)=0.7087>=0.70` -> `bound_cell_ir(R)=4.5+30/(0.70*R)`: `9.262` at `R=9`, `5.087` at `R=73`, `4.866` at `R=117`), `48D O_48` `l2_int_48d` (`wc_ir=162,597,555,778<=165e9=FIX_LLL`, `boot_dp_fix_ir=174,948,889,152` billed), T2 ECM (`243` targets, `tdiv20`, `<=573.84 MiB`).

## 4. `kernels_pt.s` (55 `//@seg`, Theorems A & B)

Row `6`, cand `27`, hand-off `38`, empty `33`, `PT_OLD_HAND=39` (`l3_counted=69`), `verify_in_place_atab_flush` (`4088/4089/4090`). Thm A: C1–C3 + `en_k<=2^{38}E_k/T` => `lo(y)<=x_0-t_0<=hi(y)` (`>=1` margin). Thm B: `KAPPA=0.71, D1<=3.8938e-5`, Lemma E (`p<2^{64}, R_a<=448.0`), `_edp` (`exact_nodes<=17,722, fp_above<=20,101, 165,315,951<=2^{27.31}=C_LAT_EXC`), `eta2<=1.00113<1.003` => `Q/T<=1+D1+eta2+sigma3+ex`. []
