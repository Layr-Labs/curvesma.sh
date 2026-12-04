# bn254-pairing-inversion (v74): `(62.0,62.0)` `exc=0.055` `W=18`, 4-Limb `mont4` LA, 64-Bit-Safe `_desc_bound_q2_line8` & 3-Stage `48D O_48` Boot: E[W] <= 2^76.282806429 u

Track `bn254-pairing-inversion`. Uniform `z in G_T` (`g=e(P_0,Q_0)`, prime `r`): (6,2) STNFS -> `(P_0,[x]Q_0)` (`<=5,422,256` Ir `<=2^{11.761902224}` u, `output`), Ate `e(P_0,[x]Q_0)==z` (`<=40,297,005` Ir `<2^{11.000001}` u, `verify`; `wrapper<=2^{53.712288}`). Unit `C=20,000` scalar ARMv8.7-A `+ls64` (`-mgeneral-regs-only, simd=0`, `1`-Ir `STADDB/LDADD/LD64B/ST64B`, no NEON/SVE/DC ZVA/fp64/C/`x18`, `p_num=0`). `audit_bn_cm.py` (`38/38`+11 parts; `bn254-c6-v74-pi`). No prior verdict or score is a premise.

## 1. Tower & SM

BN254: `u=4965661367192848881`, `p=36u^4+36u^3+24u^2+6u+1`, `r=36u^4+36u^3+18u^2+6u+1` (`6|r-1, ord_r(p)=12, gcd(r,p^6-1)=1`). CZ `<=2^{30}` Ir (`chi_setup<=2^{65.712288}`). `C_6` `K_h=Q[y]/(h)` (`h=y^6-2y^5+y^4+2y^3-4y+3`), `w=-y^5+y^4-y^2-2y` (`norm_w=216, sigma(w)==w`), `tau=Frob^{10}`. `MONIC_M1`: `f_{M1}(x)=x^8+(8+5w)x^6+(30+6w)x^4+(-4-7w)x^2+(-5-2w)` (`deg 48, [2,2,2,2]` mod `r`, `eps_f=r^2-1`), `g_{M1}(a,b)=((u+1)w+2)a^2+b^2` (`deg 12, [1,1]` mod `r`, `eps_g=r-1`). Hensel-CRT SM: `80M` Ir/rel -> `sm<=2^{62.813545802}` u. Live: `verify_tower_algebra_and_crt`, `verify_exhaustive_fd` (`min_lo=+0.449890, unit_index1_proved=True, stor_bound.py`).

## 2. Stage-1/2: C47, Jensen, `EMIT8` & Hybrid `NTT3`/`NTT2`

- `E_{12,trunc} cap JointVor` (2M HNF): `log2_V=89.020526<=89.03`, `(B_f,B_g)=(2^{62.0},2^{62.0})`, `P_min=19, sl=98.0, U'=2^{55.024319}`, target `0.055*U'`, `+0.005` b `>3.92*SE` (`SE=0.001274`), `R_a=405.27, R_{b,GA}=538.26, sup log2|N_f|=398.45<448, sup log2|N_g|=471.31<=512`. `{2,3,7,19}` Jensen+`ExactScore2D` (`scale=1/3, u8_max=173<=255`).
- **C47 (`N_sc=28,635,154,682,663, P_cut=35.0, P_lat=42.0`):** B1 `[2^{19},2^{42.0})` (`1.250977<=1.251=C_HIT_LO, rep_lo=1.0998, occ_sb=hi_ap=0`), B1c (`2.4955<=2.50, 7.3696<=7.37`), `15,305,257<=2^{30}` shards (`lists<=2^{71.868658}, canon<=2^{52.574852}, misc<=2^{66.962006}`). B2 `[2^{42.0},2^{62.0}]` (`lat_b2=3.4732, lat_lll=0.2205, C_LAT_LEAF=5.828`): 64/64 `256 KiB` `EMIT8` (`E_0<=2^{62.998521}` B, `emit8_lazy_flush_ls64<=1.75`, `e8_orbit_flush_ir` exp. denom at `2^{89.020}<=2^{89.020526}`), `EMIT9<=1.268`, `b4->b3` (`FP_CL[2]=70, PT_OLD_HAND=39`), Sturm LLL (`<=2^{30.83}`), Ellipsoid-DP (`<=2^{27.31}`), `PT_BUILD<=2^{30.60}`, `Ra_sim=405.0<=405.27` `ht_pool.b94` (`4,096` orbs, `pooled_R=5.6779+-0.0210`, `pooled_bound=5.8242<=5.828=C_LAT_LEAF` at `ht_run=5` [`max pooled_bound<=5.8242` over 16 `ht_run`; `per_run_R in [5.520,5.939]`], `0/4,096` fallbacks, `PT_FB_EXC=0.045>=0.04421` [`O=190`, `6` ev], `PT_ROWS=1.012>=1.01106, PT_CANDS=1.041>=1.0316, PT_EXTRA=0.006`).
- **Scan/SRT/NTT:** `C_SCAN_G8=773/4096, C_SCAN_ZERO=0.375, SCAN_OV=1.02>=1.0179` (`scan_zero=0.2149`); S1 `14,327<=14,330`, S2 `L_g=8` (`34,223<=34,250`), `L_f=51` `F_0<=2^{63.8962}` B, Hybrid `NTT3` (`<=2^{55}`)+Karatsuba+`NTT2` -> `cof=0.3487`, **`5.3570` Ir/cell** (`collection<=2^{77.154237854}`).

## 3. Stage-3 `H3` (`W=18`) & 4-Limb `mont4` LA

DZ `exc_crit<=0.048736<0.055` (`surplus_u=2.4610e-5>12.3*TEXC_REL`). Stage-3 (`2^{u+30.4}` Ir): purge, trim (`TEXC_REL=2.0e-6`), `_dc`-merge (`W=18, W_ROW=22.5, AE=24`). `H3`: `verify_live_filtsim_z6` (`AI=0.80`, `w_mid` monotone `13.3464->0.8341<1.0`, `2^{24}..2^{28}`, `22/22` zero-loss, `min_s0>=105`, strict monotone on `N_sw/U, N_l/U, ncols/U`, `max_nc_ratio=0.7976`, `min_ncols_27=18>=15, min_ncols_28=27>=25`, `u=28` below `2.50e-6/2.50e-6/1.90e-7/9.60/1.00`), `avgw<=18.50 [18.07 at u=28]<=22.5, k5<=9.1293<9.60`, wheel `1.25643e-7<=1.30e-7`. Zero Schur (`LLA_ON=False`): `A=[M_sw|S_sw]` (`R<=2^{36.4147}, N_cols<=2^{33.4489}, D=N_cols+5`) in `G=D_R A^T D_L A` (`RANK-BRIDGE.md` Thms 1–4, `bw=(96,8)`). 4-limb `kernels_v58.s` (`167/558/541 [dense 1,266]/24.0`)+`z6_spmv_ls64_2vec` (`5.5058<=5.51`, tail `470.26<=471.0`) -> `la<=2^{68.399009789}, gen<=2^{58.604883738}, mem_1own<=2^{59.1147}` B, LA fail `<=1.27125e-9`, `split<=2^{67.344097}`.

## 4. Stage-4: 64b `_desc_bound_q2_line8`, 3-Stage `48D O_48` Boot & `plan59`

Pure-int `48D O_48 L^2` (`162.60e9<=165e9`, billed `174.95e9`, `ALPHA_F_BOOT=3.05`), `Fraction` Rouché+Bareiss `48/48` PD (`min_piv>=85.42`)+AM-GM (`+79`b CRT). 64-bit-safe `_desc_bound_q2_line8` (`plan59`: `0<=Q<=27,378<<2^{63}`; gen `1<=A<=2^{45},|B|<=2^{53},0<=C<=2^{62},|x|<=117,Q>=0=>0<=Q<2^{63}<2^{64}`; `ops+4<=4.5L+30`, ov `29.5`, `BOUND_KEEP===1.0`)+`theta_3^{11}/theta_3^{12}` (`min=0.7087>=0.70`) -> `bound_cell_ir(R)=4.5+30/(0.70*R)` (`9.262/5.080/4.866` at `R=9/74/117`). 3-stage knapsack (`BOOT_KM=52/690, BOOT_KM2=61/455, b_mid=119.125, b_mid2=129.53125, At3===At2===At, knap_3gate=True`)+`BA=2, D2=2, p0_floor=0.001` (`mu_min>=2008.61>=2000, p0_max<=0.0010`), `DESCBK` 6/6, `plan59` (`R_bot=74, 221` targets), DF `<=2^{59.9976}` B: **`Phi_tree<=0.375077<=0.38, E[runs/log]<=1.600196<=1.61, two_logs<=2^{75.722822145}`**.

## 5. 16-Row Ledger, FIX-U & Gate

|Row|Comp.|Decl.|Row|Comp.|Decl.|
|---|---:|---:|---|---:|---:|
|collection|77.154237854|77.154237854|misc|66.962005916|66.962005917|
|chi_setup|65.712288000|65.712288000|fb|66.014614019|66.014614020|
|la|68.399009788|68.399009789|split|67.344096710|67.344096710|
|gen|58.604883737|58.604883738|gtree|59.616720511|59.616720512|
|lists|71.868657768|71.868657769|cert|50.000001000|50.000001000|
|two_logs|75.722822144|75.722822145|verify|11.000001000|11.000001000|
|canon|52.574851411|52.574851411|wrapper|53.712288000|53.712288000|
|sm|62.813545801|62.813545802|output|11.761902223|11.761902224|
|exp_run|77.641257514|77.641257514|claim|76.282806428|76.282806429|

FIX-U: LA `<=1.27125e-9`+split `<=3.60773e-14`+meter `<=4.53929e-11`+MR `<=1.73473e-18`+grp/boot/SM `<=2.54429e-62`+desc/stor/num `0.0` `=>` `success>=0.99999999>=0.999998`. Gate `K=7,194,244,577,235,879,602`; `E[W]<=1+(K/2^{64})*2^{77.641257514}<=2^{76.282806429}` u.

## 6. Heuristics & Ablation

- **H1/H2/H-PT:** `rho_dB`+alpha (`-0.995,-0.946`), `{2,3,7,19}` CRT, `ExactScore2D`, `E_{12} cap JointVor` (`SE=0.001274`), sectors (`0.711/624/0.711/0.810/42.2`), 4,096-orb HT (`C_LAT_LEAF=5.828`), Chebotarev `0.30/0.080/0.17/0.20`, `kernels_pt.s` (`6/27/38`), `PT_ROWS=1.012, CANDS=1.041, EXTRA=0.006, PT_FB_EXC=0.045, c_lat_use=5.873`.
- **H3/H-SM/H-R:** `verify_live_filtsim_z6` (`AI=0.80`, `w_mid` `13.3464->0.8341<1.0`, `W=18, W_ROW=22.5, TEXC_REL=2.0e-6`, wheel `<=1.30e-7`, `2^{24}..2^{28}`, caps `2.50e-6/2.50e-6/1.90e-7/9.60/1.00`, zero Schur); Thms 1–4 prove `main_matrix<=1.27125e-9` from `H-R`.
- **H5/H-ECM/H-EB0..3 (`ADAPTIVE.md` §1):** `P(M=0|slot reached)<=max(0.001,(1+0.5*mu)^{-1})` (`mu_min>=2008.61>=2000, p0_max<=0.0010, Phi_tree<=0.375077`, Boole zero-independence+fresh-`e` renewal/Wald); 12D LLL (`1.2917<2.0, 0/24`)+`7/7` §2 diagnostics (`u=5` `0/18`, `0/100` Fano `<=1.318`; `u=-3` `verify_monic_m1_himean_u3` `0/198` vs `13.03` Boole, `f_sel=42.17, f_d2=52.89, g_sel=20.00, pgf_ok=True`; `0/224`, `min>=2.70x, med>=5.50x`). `D2=2` (`At3===At2===At`, `0.7924<=2.0`); `H-SEP>=0.60`; `BA=2` (`F-3se>=1.0072, nl-3se>=1.0108, boot_mini>=0.5431, boot_evidence ea=0.6114>=0.50`); pairs `<=2^{30}`; `3-SE` MC.
- **Ablation (15/15, `all_on=76.282806428`):** `v61=79.8214, v60=80.0681, v59=80.0825, v58=77.0309, v55=80.8831, v54=76.3458, v53=81.3551, v52=81.5513, v51=81.5436, v50=76.9149, C47=76.5945, SEC=76.3355, LS64=76.4595, EM7=76.5113, PT=76.7222`.
