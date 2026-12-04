# bn254-gt-dlp (v72-sub775): `(63.25,63.25)` `exc=0.090` `W=48` `p_lat=42.5`, 4-Limb `mont4` Normal-Eq LA, Unconditional `_desc_bound_q2_line8` & 2-Stage `48D O_48` Boot (`mu_min>=2007.54`): E[W] <= 2^77.428447654 u

Track `bn254-gt-dlp`. Input `z` uniform in `G_T` (`g` gen, prime `r`); recover `x in [0,r-1]` via (6,2) STNFS, verify `g^x==z` in `F_{p^{12}}` (`<=1.5e7` Ir `<2^{11.000001}` u, `wrapper<=2^{53.712288}` u). Unit: `C=20,000` scalar AArch64 int ops (`armv8.7-a+ls64`, `simd=0`, `1`-Ir `STADDB/LDADD/LD64B/ST64B`, no NEON/SVE/DC ZVA/fp64/C/`x18`, `p_num=0`). Self-contained (`audit_bn_cm.py`, `38/38` default + 11 parts; `bn254-c6-v72b-sub775-gt`, `2^{77.428447654}`). No prior verdict or score is a premise.

## 1. Tower, Algebra & Hensel-CRT SM

BN254: `u=4965661367192848881`, `p=36u^4+36u^3+24u^2+6u+1`, `r=36u^4+36u^3+18u^2+6u+1` (`6|r-1, ord_r(p)=12, gcd(r,p^6-1)=1`). CZ `<=2^{30}` Ir (`chi_setup<=2^{65.712288}` u). `C_6` `K_h=Q[y]/(h)` (`h=y^6-2y^5+y^4+2y^3-4y+3`), `w=-y^5+y^4-y^2-2y` (`norm_w=216, sigma(w)==w`), `tau=Frob^{10}`. `MONIC_M1`: `f_{M1}(x)=x^8+(8+5w)x^6+(30+6w)x^4+(-4-7w)x^2+(-5-2w)` (`deg 48, [2,2,2,2]` mod `r`, `eps_f=r^2-1`), `g_{M1}(a,b)=((u+1)w+2)a^2+b^2` (`deg 12, [1,1]` mod `r`, `eps_g=r-1`). Hensel-CRT SM (`sm_hensel_crt_r2_ok=True`): 24 quad `f` + 12 lin `g` mod `r^2`, billed `80M` Ir/rel -> **`sm<=2^{64.744473738}` u**. Live: `verify_tower_algebra_and_crt`, `verify_exhaustive_fd` (`min_lo=+0.449890, unit_index1_proved=True, stor_bound.py`).

## 2. Stage-1/2: C47 Sieve, `{2,3,7,19}` Passive Jensen, `EMIT8`+`b4->b3`, Ellipsoid-DP & Hybrid `NTT3`/`NTT2`

- `E_{12,trunc} cap JointVor` (2M HNF): `log2_V=90.148381<=90.5000`, `(B_f,B_g)=(2^{63.25},2^{63.25})`, `P_min=19, sl=94.5, U'=2^{56.244815}`, target `0.090*U'`, `+0.005` b `>3.78*SE` (`SE=0.001248`), `R_a=432.55, R_{b,GA}=574.49, sup log2|N_f|=402.96<448, sup log2|N_g|=472.44<=512`. Exact `{2,3,7,19}` Passive Jensen (`excl=(7,19)`) + `ExactScore2D` (`scale=1/3, u8_max=173<=255`).
- **C47 (`N_sc=52,318,164,377,909, P_cut=36.0, P_lat=42.50`):** B1 `[2^{19},2^{42.50})` billed directly at exact `b1_e2e`/`b1c_e2e` (`1.250977<=1.251=C_HIT_LO`, `rep_lo=1.0881`, `occ_sb=hi_ap=0`), B1c (`2.4955<=2.50, 7.3696<=7.37`), `32,279,095<=2^{30}` shards (`lists<=2^{72.946015}, canon<=2^{54.496734}, misc<=2^{68.891552}`). B2 `[2^{42.50},2^{63.25}]` (`lat_b2=3.5167, lat_lll=0.2504, C_LAT_LEAF=5.765`): 64/64 `256 KiB` `EMIT8` (`EMIT8_P_MIN=int(2^{42.5})`, `E_0<=2^{63.785963}` B, `emit8_lazy_flush_ls64<=1.75`), `EMIT9<=1.268`, `b4->b3` (`FP_CL[2]=70, PT_OLD_HAND=39`), Sturm Bareiss 12D LLL (`<=2^{30.83}`), Ellipsoid-DP (`fd_bounds.py`: `Ra<=448.0, <=2^{27.31}=C_LAT_EXC`), `ht_pool.b94` (`4,096` orbs at `Ra_sim=433.0, log2_V=90.148`, `pooled_R=5.6213+-0.0209`, `pooled_bound=5.7395<=5.765` at `ht_run=5` [`<=5.7630` over all 16 live replay `ht_run` choices; `per_run_R in [5.462,5.822]`], `0/4,096` fb at `0.50%`, `PT_FB_EXC=0.060>=0.05933`).
- **Scan, `L_g=8` SRT & Hybrid `NTT3`/`NTT2`:** `C_SCAN_G8=773/4096, C_SCAN_ZERO=0.375, SCAN_OV=1.02>=1.0179` (`scan_zero=0.2147`); S1 `14,327<=14,330`, S2 `L_g=8` (`34,223<=34,250`), `L_f=51` `F_0` (`<=2^{63.8456}` B, Hybrid `NTT3` `<=2^{55}` + Karatsuba `>2^{55}` + `NTT2`) -> `cof=0.5558`, **`5.6256` Ir/cell** (`collection<=2^{78.352651562}`).

## 3. Stage-3 Zero-`w_mid` `H3` (`W=48`, Zero Schur) & 4-Limb `mont4` Normal-Eq BW LA

DZ `exc_crit=0.069812<0.090` (`+28.9%` margin; `surplus_u=7.7687e-5>10*TEXC_REL`). Stage-3 (`2^{u+30.4}` Ir): exact purge, pre-merge surplus-trim (`TEXC_REL=5.0e-6`), `_dc`-guarded merge (`W=48, W_ROW=48.5, AE=24`). Exploratory-v1 `H3` supported by synthetic-incidence `verify_live_filtsim_z6` (`w_mid===0.0`, `1/6` `tau`-orbit reps, zero col exclusions) across 6 scales `2^{23}..2^{28}` (`28/28` zero-loss, strictly monotone on all 4 metrics, `min_ncols_27=232, min_ncols_28=375`, `u=28` all below caps: `N_sw/U, N_l/U, ncols/U` each with `>=15%` cap/mean-1 margin, `k5_exp=7.2919 [max 7.3476]<7.80`, `tab_r_max=0.6512<1.00`), small-prime row-weight (`avgw<=43.28<=48.5`), and wheel bound `5.3918e-8<=5.420e-8`. **Zero Schur (`LLA_ON=False`):** `A=[M_sw|S_sw]` (`R<=2^{39.2582}, N_cols<=2^{37.3163}, D=N_cols+5`) in `G=D_R A^T D_L A` (`RANK-BRIDGE.md` Thms 1–4, `bw=(64,8)`). Since `r<2^{254}` fits in 4 limbs (`5r<2^{256}, 2^{40}(r-1)^2<2^{576}, 2^{38}(2^{64}-1)(r-1)<2^{384}`), `kernels_v58.s` (`v70_la_and_bound_kernels_ok=True`) certifies `_seg_mont4_cios` (`167=LA_MONT4_IR`), `_seg_s_sw_dot5_lazy` (`558`), `_seg_s_sw_t_acc5_row` (`541`; dense row `1,266=LA_DENSE_ROW_IR`), `_seg_cx_muladd_u64` (`24.0=LA_CX_IR`) + `z6_spmv_ls64_2vec` (`5.5058<=5.51`, tail `470.26<=471.0`, `Ai_fwd=863.85`) -> `la<=2^{74.366925987}, gen<=2^{61.280407118}, mem_1own<=2^{59.1384}` B, LA fail `<=1.85536e-8` from `H-R` alone, `split<=2^{69.654233}`.

## 4. Stage-4: Unconditional `_desc_bound_q2_line8`, Rouché `48D O_48` 2-Stage Boot (`mu_min>=2007.54`) & `plan59`

Pure-int `48D O_48` `L^2` (`wc_ir=162,597,555,778<=165e9=FIX_LLL`, `boot_dp_fix_ir=174,948,889,152` billed, `ALPHA_F_BOOT=3.05` vs `1.9717`), exact `Fraction` Rouché 48-disk + Bareiss Sylvester `48/48` PD (`min_piv>=85.42`) + AM-GM (`+79` b CRT headroom). Self-contained unconditional `_desc_bound_q2_line8` (`ops+4<=4.5L+30.0`, max overhead `29.5<=30.0`, `BOUND_KEEP===1.0`, zero fast-path/fallback) + exact `theta_3^{11}/theta_3^{12}` (`min N12/(N11*R)=0.7087>=0.70`) certifies `bound_cell_ir(R)=4.5+30/(0.70*R)` (`9.262` at `R=9`, `5.087` at `R=73`, `4.866` at `R=117`). Exact 2-stage post-ECM knapsack (`BOOT_KM=60, b_mid=127.75, tau2=640.0`, full Stage-2 ECM billed on 100% of Gate-1 survivors `At2(m)===At(m)`, zero extra survivor heuristic, brute-force verified) + `BA=2, D2=2, p0_floor=0.001` (`mu_min>=2007.54>=2000, p0_max<=0.0010`), `DESCBK` 6/6, `64`-node `plan59` (`R_bot=73, 243` targets), DF `<=2^{59.9663}` B: **`Phi_tree<=0.376865<=0.38, E[runs/log]<=1.604789<=1.61, two_logs<=2^{76.409142451}`** (`BA=4->2^{77.473781}`, `4x` surv `->2^{77.473935}`).

## 5. Itemized 15-Row Ledger (`bn254-gt-dlp`), FIX-U & Gate

|Row|Comp.|Decl.|Row|Comp.|Decl.|
|---|---:|---:|---|---:|---:|
|collection|78.352651562|78.352651562|misc|68.891551480|68.891551480|
|chi_setup|65.712288000|65.712288000|fb|67.235816755|67.235816755|
|la|74.366925986|74.366925987|split|69.654232453|69.654232454|
|gen|61.280407117|61.280407118|gtree|61.013277799|61.013277800|
|lists|72.946014601|72.946014601|cert|50.000001000|50.000001000|
|two_logs|76.409142451|76.409142451|verify|11.000001000|11.000001000|
|canon|54.496733902|54.496733902|wrapper|53.712288000|53.712288000|
|sm|64.744473738|64.744473738|exp_run|78.786898738|78.786898739|
||||claim|77.428447653|77.428447654|

FIX-U (cond. on exploratory premises): LA `<=1.85536e-8` + split `<=1.78918e-13` + meter `t_run=2^{112}` `<=1.00430e-10` + MR `<=1.73473e-18` + group/boot/SM `<=3.84408e-62` + descent/storage/num `0.0` `=>` `success>=0.99999998>=0.999998`. Gate `K=7,194,244,577,235,879,602`; `E[W]<=1+(K/2^{64})*2^{78.786898739}<=2^{77.428447654}` u.

## 6. Declared Exploratory Heuristics & Ablation (`part="ablation"`)

- **H1/H2:** `rho_dB` + alpha (`-0.995,-0.946`), `{2,3,7,19}` CRT, `ExactScore2D`, `E_{12} cap JointVor` (`SE=0.001248`), sectors (`0.711/624/0.711/0.810/42.2`), 4,096-orbit HT (`C_LAT_LEAF=5.765`), Chebotarev `0.30/0.080/0.17/0.20`.
- **H3/H-SM/H-R:** Zero-`w_mid` synthetic-incidence `verify_live_filtsim_z6` (`W=48, TEXC_REL=5.0e-6`, wheel `<=5.420e-8`, 6 scales `2^{23}..2^{28}`, caps `7.70e-6/6.70e-6/1.95e-6/7.80/1.00`, `LLA_ON=False`, zero Schur); Thms 1–4 prove `main_matrix<=1.85536e-8` from `H-R` alone.
- **H5/H-ECM/H-EB0..3 (`ADAPTIVE.md` §1):** Declared unproved `exploratory-v1` conditional STNFS heuristic `P(M=0|slot)<=max(0.001,(1+0.5*mu)^{-1})` (`mu_min>=2007.54>=2000, p0_max<=0.0010, Phi_tree<=0.376865`); 12D LLL (`orth_defect_12th_max=1.2917<2.0`, `0/24` outliers) & §2 diagnostics (`0/18`, `0/100` Fano `<=1.318`, `0/224`) are consistency checks only. `D2=2` (`At2===At`, `0.7924<=2.0`); `H-SEP>=0.60`; `BA=2` (`F-3se>=1.0057, nl-3se>=1.0094, boot_mini>=0.5431, boot_evidence ea=0.6114>=0.50`); pairs `<=2^{30}`; `3-SE` MC.
- **H-PT:** `kernels_pt.s` (`6/27/38`), `PT_ROWS=1.009, CANDS=1.031, EXTRA=0.006, PT_FB_EXC=0.060, c_lat_use=5.825`.
- **Ablation (15/15 strictly lower claim, `all_on=77.428447653`):** `v61_off=79.584322457, v60_off=79.768517625, v59_off=80.195092053, v58_off=78.134785057, v55_off=80.878052458, v54_off=77.713217773, v53_off=81.418894183, v52_off=81.606708369, v51_off=81.607866634, v50_off=77.884786140, C47_RPN_off=77.744797589, SECTORS_off=77.482498394, LISTS_LS64_off=77.595591997, EMIT7_off=77.664869673, PT_off=77.872286516`.
