# KERNELS.md: Scalar ARMv8.7-A `+ls64` (`-mgeneral-regs-only`, `simd=0`)

`-march=armv8.7-a+ls64 -mgeneral-regs-only`: `simd=0`, no NEON/SVE/DC ZVA/fp64/C/`x18`. Disclosed `1`-Ir atomics: `STADDB`/`LDADD`, `LD64B`/`ST64B` (even GPR `t<=22`, `Xn%64==0`, NC). All 3 `.s` files (`kernels_v32.s`, `kernels_v58.s`, `kernels_pt.s`) compile w/0 warnings (`-Wall -Wextra -Werror`) & live-emulated (`0` errs; `default` + `kernels`/`pt`/`hx`).

## 1. B1, B2 (`b4->b3`), `64x256 KiB` `EMIT8`/`EMIT9` & Scan (`kernels_v32.s`)

- **Lists & B1 `[2^{19},2^{43.50})`:** `list_b1_p1_emit` `4.2656<=4.266`, `list_b1_total_ir` `6.7812<=6.79`; `list_b2_p2_emit` `32.45<=33.6`; `bcast_ls64` `1.03125<=1.035`; `b1_row_sec_emit` `30.89<=31.0`; `b1_apply_256x`/`b1c_apply_256x` exact `1.250977<=1.251=C_HIT_LO` (billed directly); `b1c_chord_emit` `2.4955<=2.50=C_LIST_B1C`, `7.3696<=7.45` (`C_B1C_ROW=25.7`).
- **64/64 `256 KiB` `EMIT8`/`EMIT9` + `b4->b3` (`[43.50,63.50]`):** `R_A_MAX=465`, `cp=32,759, T_m=8,184, 0x30000/~0x3FFFF, p_overflow=0, 80.1% EMIT8`; `emit8_lazy_flush_ls64` `1.6719<=1.75`; `body_4->body_3` inc (`FP_CL[2]=70, FP_CL[3]=104, PT_OLD_HAND=39`); `EMIT9` `<=0.008` + `lat_apply_128x` `<=1.268`; `C_LAT_LEAF=5.755` (`4.498+1.257>=5.7539` max over all 16 `ht_run` seeds; `PT_FB_EXC=0.0383>=0.03821`).
- **Scan (`scale=1/3`):** `scan8_u8_zero16_ls64` (`C_SCAN_G8=773/4096, C_SCAN_ZERO=0.375, SCAN_OV=1.02>=1.0179, u8_max=173<=255`).

## 2. `g`-SRT, Hybrid NTT (`N<=2^{55}`), `NTT2` & Hensel-CRT SM

- **S1/S2 (`P_min=19, L_g=8`):** S1 `14,327<=15,000`; S2 `sos8_sqr_v2_body` (`627` ops) + `reg_bingcd8` `34,223<=34,250=C_SRT_G_LEAF` (`497,392` B).
- **Hybrid NTT (`kernels_v58.s`) & `NTT2`:** `N<=2^{53}` Barrett-Shoup (`30.5`, handoff `5`); `N<=2^{55}` Lazy-Harvey `7p/8p` (`35.1`: `l8=122, l7=130, ls0=21, lr3=32, lq1=37, lr2=17`, `2^{54}(2^{64}-1)^2<p_1 p_2 p_3`); `NTT2` (`b in {54..44}`, `+512*N` for `N>2^{26}`), `L_f=51` `F_0` (`<=2^{63.8689}` B).
- **Hensel-CRT SM:** 8-limb Mont mod `r^2<2^{508}` (`~70.1M` Ir, billed `80M` Ir/rel -> `sm<=2^{65.403675}` u).

## 3. `+ls64` Normal-Eq BW LA (`4`-Limb `R_BN254<2^{254}`) & Output/Verify

- **`z6_spmv_ls64_2vec` (`bw=(64,8)`):** `5.5058<=5.51=C_UNIT_5`, tail `470.26<=480.0=c_tail_z6`, applied directly to CSR `M_sw` & CSC `M_sw^T` (zero Schur).
- **4-Limb `mont4` & Lazy `S_sw`/`S_sw^T`/`C_X` (`kernels_v58.s`, live-emulated in `fd_bounds.py::verify_v70_la_and_bound_kernels`, `0` errs, `0` `x18`, `sp`/`x19..x29` preserved):** `R_BN254<2^{254}` fits in 4 limbs:
  - `_seg_mont4_cios`: `166+1=167` Ir (`LA_MONT4_IR`, carry-free `T<2*R<2^{255}`).
  - `_seg_s_sw_dot5_lazy`: `557+1=558` Ir (8-limb 5-term dot, `5*R<2^{256}` -> 1 red + 1 cond sub).
  - `_seg_s_sw_t_acc5_row`: `540+1=541` Ir/row (9-limb unreduced acc, `R_n*(R-1)^2<2^{548}<2^{576}`). Combined dense row: **`1,266` Ir = `LA_DENSE_ROW_IR`**.
  - `_seg_cx_muladd_u64`: **`24.0` Ir/entry = `LA_CX_IR`** (6-limb acc, `D_n*(2^{64}-1)*(R-1)<2^{356}<2^{384}`).
- **Output/Verify:** `[x]Q_0` (`<=5,422,256` Ir `<<2^{11.761903}` u); Ate pairing (`<=40,297,005` Ir `<2^{11.000001}` u).

## 4. Descent (Unconditional `_desc_bound_q2_line8`), `48D O_48` `L^2` & `kernels_pt.s`

- **Descent (`c6_adaptive.py`, `fd_bounds.py`):** `desc_zero16` (`18/256`), `desc_scan8_u8` (`22/64`), `desc_sieve_hit` (`5.467<=5.47=SIEVE_HIT`), self-contained unconditional `_desc_bound_q2_line8` (computes `(q0,d1,d2)` directly from `(A,B,C,x0)` inside ASM + 8-cell bitmask loop + exact `0..7` tail, ZERO fast-path/fallback/rounding, `ops(L)+1(ret)+3(outer B,C)<=4.5*L+30.0`, measured max overhead `29.5<=30.0` across `L=1..128`; exact `theta_3^{11}/theta_3^{12}` certifies `N12(R)/(N11(R)*R)>=0.7087>=0.70` for all 41 radii `R=9..117` in `plan59` => `bound_cell_ir(R)=4.5+30/(0.70*R)`: `9.262` at `R=9`, `5.079` at `R=74`, `4.866` at `R=117`), `48D O_48` `l2_int_48d` (`wc_ir=162,597,555,778<=165e9=FIX_LLL`, `boot_dp_fix_ir=174,948,889,152` Ir), 1-rung T2 ECM (`232` targets, `tdiv20`, RAM `<=573.84 MiB`).
- **`kernels_pt.s` (55 `//@seg`, Thms A & B):** Row `6`, cand `27`, hand-off `38`, empty `33`, `PT_OLD_HAND=39` (`l3_counted=69`), `node_L2` (`27`), `pt_handoff3` (`38`), `verify_in_place_atab_flush` (`4,088/4,089/4,090`). Thm A: C1–C3 + `en_k<=2^{38}E_k/T` => `lo(y)<=x_0-t_0<=hi(y)` (`>=1` margin). Thm B: `KAPPA=0.71, D1<=3.8938e-5<PT_D1/2^{64}`, Lemma E (`p<2^{64},448<=R_a`), ellipsoid DP `_edp` (`exact_nodes<=17,722, fp_above<=20,101, 165,315,951<=2^{27.31}=C_LAT_EXC`), `eta2<=1.00113<1.003` => `Q/T<=1+D1+eta2+sigma3+ex`. []
