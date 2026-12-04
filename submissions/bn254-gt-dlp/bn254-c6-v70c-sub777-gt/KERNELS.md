# KERNELS.md: Scalar ARMv8.7-A `+ls64` (`-mgeneral-regs-only`, `simd=0`)

`-march=armv8.7-a+ls64 -mgeneral-regs-only`: `simd=0`, no NEON/SVE/DC ZVA/fp64/C/`x18`. Disclosed `exploratory-v1` `1`-Ir atomics: `STADDB`/`LDADD` (FEAT_LSE), `LD64B`/`ST64B` (FEAT_LS64, 8 even GPRs `t<=22`, `Xn%64==0`, NC). All 3 `.s` (`kernels_v32.s`, `kernels_v58.s`, `kernels_pt.s`) compile w/0 Clang warnings & are live-emulated (0 errs; default + `kernels`/`pt`/`hx`).

## 1. Band-1, Band-2 (`b4->b3`), `64x256 KiB` `EMIT8`/`EMIT9` & Scan (`kernels_v32.s`)

- **Lists & `bcast_ls64`:** `list_b1_p1_emit` `4.2656<=4.266`, `list_b1_apply_s2` `1.251` (`5.517<=6.79`); `list_b2_p2_emit` `32.45<=33.6` (`41.91<=43.25`); `bcast_ls64` `1.03125<=1.035` Ir/16B; `b1_row_sec_emit` `30.89<=31.0`.
- **B1 `[2^{19},2^{43.00})`:** `b1_apply_256x` `1.251<=1.28`; `b1c_chord_emit` `[36.0,43.00)` `2.4955<=2.50` Ir/pt, `7.3696<=7.37` Ir/res (`C_B1C_ROW=25.7`).
- **64/64 `256 KiB` `EMIT8`/`EMIT9` + `b4->b3` (`[2^{43.00},2^{63.25}]`):** `R_A_MAX=465`, `cp=32,759, T_m=8,184, 0x30000/~0x3FFFF, p_overflow=0`, `79.8%` `EMIT8`; `emit8_lazy_flush_ls64` `1.6719<=1.75`; `body_4->body_3` (`FP_CL[2]=70, FP_CL[3]=104, b43_inc_ok=True, PT_OLD_HAND=39, l3_counted=69`); `EMIT9` `<=0.008` + `lat_apply_128x` `<=1.268`; `C_LAT_LEAF=5.717` (`4.460+1.257`).
- **Scan (`scale=1/3, SCAN_OV=1.00`):** `scan8_u8_zero16_ls64` (`773/4096=C_SCAN_G8`, `u8_max=173<=255`).

## 2. `g`-SRT (`sos8_sqr_v2`), Hybrid `NTT3` (`<=2^{55}`), `NTT2` & Hensel-CRT SM

- **S1 (`SRT_G_KREJ=60.0`):** `14,327<=14,330=C_SRT_G_S1`. **S2 (`L_g=8, 497,392` B):** `sos8_sqr_v2_body` (`627` ops) + `reg_bingcd8` -> `34,223<=34,250=C_SRT_G_LEAF`.
- **Hybrid `NTT3` (`kernels_v58.s`) & `NTT2`:** `N<=2^{53}` Barrett-Shoup (`30.5`); `2^{53}<N<=2^{55}` Lazy-Harvey `7p/8p` (`35.1`: `l8=122, l7=130, ls0=21, lr3=32, lq1=37, lr2=17`, `m>2^{55}` recurses via Karatsuba to `<=2^{55}`, CRT product `p_1 p_2 p_3 > 2^{54}(2^{64}-1)^2`); `NTT2` (`b in {54..44}`, `L_f=51` `F_0<=2^{63.8456}` B).
- **Hensel-CRT SM (`sm_hensel_crt_r2_ok=True`):** 8-limb mod `r^2` on 24 quad + 12 lin factors (`~70.1M` Ir), billed `80M` Ir/rel -> `sm<=2^{64.966870}`.

## 3. 4-Limb `mont4` Normal-Eq BW LA (`G=D_R A^T D_L A`) & Lossless `BOUND_CELL=4.5`

- **`z6_spmv_ls64_2vec` (`bw=(64,8), TAB_R<=1.0`):** `5.5058<=5.51=C_UNIT_5`, tail `470.26<=471.0=c_tail_z6` on CSR `M_sw` + CSC `M_sw^T` (zero Schur).
- **4-Limb `mont4` + Lazy `S_sw`/`S_sw^T` + `C_X=25` (`kernels_v58.s`, `v70_mont4_and_bound_ok=True`):** `r<2^{254}` fits in 4 `uint64` limbs (`5*r/2^{256}=0.945153<1, R_n*(r-1)^2<2^{547.19}<2^{576}, D_n*2^{64}*(r-1)<2^{355.60}<2^{384}`): `_seg_mont4_cios` (`167<=176`), `_seg_s_sw_dot5_lazy` (`558`), `_seg_s_sw_t_acc5_row` (`541`; dense row `1,266<=1,280`), `_seg_cx_muladd_u64` (`24.0<=25.0=C_X`). `G_T` verify `<=1.5e7` Ir `<2^{11.000001}` u.
- **Descent & Boot:** `desc_zero16` (`18/256`), `desc_scan8_u8` (`22/64`), `desc_sieve_hit` (`5.467<=5.47=SIEVE_HIT`), **100% lossless 2nd-diff** `_desc_bound_q2_bitmask64` (`kernels_v58.s`, `Q(x+1)=Q(x)+d1; d1+=d2`, `4.0469<=4.50=BOUND_CELL` Ir/cell, `BOUND_KEEP===1.0`, zero convexity assumption), `seg_mont2_cios` (`47`), `seg_mont5_cios` (`286`). Pure-int `48D O_48` `L^2`: `162,597,555,778<=165e9=FIX_LLL` (`boot_dp_fix_ir=174,948,889,152` billed). ECM: `243` targets, `tdiv20`, `<=573.84 MiB`.

## 4. `kernels_pt.s`: Patch-Stencil (Levels 2..0), Theorems A & B

55 `//@seg`, live E2E (`pt_l3_next, lat_sync_apply, level3_pt/level3_fallback`). Prices: row `6`, cand `27`, hand-off `38`, empty `33`, `PT_OLD_HAND=39` (`l3_counted=69`), `verify_in_place_atab_flush` (`4088/4089/4090`).
**Thm A:** C1 `|x_k|<=CV[k]-1, |C_k-2^32 c_k|<=K_k-1`; `en_k<=2^38 E_k/T` => `rem3>=2^38(T-sum_{j>=3}E_j)/T`; `dm(j)<=l_2` & C3 => `j in J3`; `rem1<=top`; `en_1(dmin(y))<=rem1<=top` => row `y` covers `x_0-t_0` (`>=1` margin). []
**Thm B:** C1 `|x_j|<=CV'[j], |C_k-2^32 c_k|<=G_k`. `sum_{k>=2}E_k` bounded by IH (`fd_bounds.py` `KAPPA=0.71`: `D1<=3.8938e-5`, Lemma E `min(k<=2)>=+1.884>0` for `p<2^{64}, 440.0<=R_a`, `_edp` `gb=2048` -> `exact_nodes<=17,722, fp_above<=20,101, I=9,216>=2*4,352, exact_level_work_ir=165,315,951<=2^{27.31}=C_LAT_EXC`) & `eta2<=1.00113<1.003`; `(top-rem1)/2^38<=sigma3`; `(E_1+E_0)/T<=top/2^38+ex` => `Q/T<=1+D1+eta2+sigma3+ex`. []
