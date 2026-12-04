# bn254-pairing-inversion (v73): `(63.75,63.75)` `exc=0.075` `TEXC_REL=2.5e-6` `W=48`, 4-Limb `mont4` Normal-Eq LA, 64-Bit-Safe `_desc_bound_q2_line8` & 2-Stage `48D O_48` Boot (`mu_min>=2007.54`): E[W] <= 2^77.225576301 u

Track `bn254-pairing-inversion`. Input `z` uniform in `G_T` (`g=e(P_0,Q_0)` gen, prime `r`); recover `x in [0,r-1]` via (6,2) STNFS, output `(P_0,[x]Q_0) in G_1 x G_2` (`<=5,422,256` Ir `<=2^{11.761902224}` u in `output`), verify optimal Ate `e(P_0,[x]Q_0)==z` (`<=40,297,005` Ir `<2^{11.000001}` u in `verify`, `wrapper<=2^{53.712288}` u). Unit: `C=20,000` scalar ARMv8.7-A `+ls64` int ops (`-mgeneral-regs-only`, `simd=0`, `1`-Ir `STADDB/LDADD/LD64B/ST64B`, no NEON/SVE/DC ZVA/fp64/C/`x18`, `p_num=0`). Self-contained (`audit_bn_cm.py`, `39/39` default + 11 parts; `bn254-c6-v73-pi`, `2^{77.225576301}`). No prior verdict or score is a premise.

## 1. Tower, Algebra & Hensel-CRT SM

BN254: `u=4965661367192848881`, `p=36u^4+36u^3+24u^2+6u+1`, `r=36u^4+36u^3+18u^2+6u+1` (`6|r-1, ord_r(p)=12, gcd(r,p^6-1)=1`). CZ `<=2^{30}` Ir (`chi_setup<=2^{65.712288}` u). `C_6` `K_h=Q[y]/(h)` (`h=y^6-2y^5+y^4+2y^3-4y+3`), `w=-y^5+y^4-y^2-2y` (`norm_w=216, sigma(w)==w`), `tau=Frob^{10}`. `MONIC_M1`: `f_{M1}(x)=x^8+(8+5w)x^6+(30+6w)x^4+(-4-7w)x^2+(-5-2w)` (`deg 48, [2,2,2,2]` mod `r`, `eps_f=r^2-1`), `g_{M1}(a,b)=((u+1)w+2)a^2+b^2` (`deg 12, [1,1]` mod `r`, `eps_g=r-1`). Hensel-CRT SM (`sm_hensel_crt_r2_ok=True`): `80M` Ir/rel -> **`sm<=2^{64.969774401}` u**. Live: `verify_tower_algebra_and_crt`, `verify_exhaustive_fd` (`min_lo=+0.449890, unit_index1_proved=True, stor_bound.py`).

## 2. Stage-1/2: C47 Sieve, `{2,3,7,19}` Passive Jensen, `EMIT8`+`b4->b3`, Ellipsoid-DP & Hybrid `NTT3`/`NTT2`

- `E_{12,trunc} cap JointVor` (2M HNF): `log2_V=89.782073<=89.79`, `(B_f,B_g)=(2^{63.75},2^{63.75})`, `P_min=19, sl=94.5, U'=2^{56.733180}`, target `0.075*U'`, `+0.005` b `>4.05*SE` (`SE=0.001234`), `R_a=423.49, R_{b,GA}=562.47, sup log2|N_f|=401.49<448, sup log2|N_g|=472.07<=512`. `{2,3,7,19}` Passive Jensen + `ExactScore2D` (`scale=1/3, u8_max=173<=255`).
- **C47 (`N_sc=52,318,164,377,909, P_cut=36.0, P_lat=42.50`):** B1 `[2^{19},2^{42.50})` exact `b1_e2e`/`b1c_e2e` (`1.250977<=1.251=C_HIT_LO`, `rep_lo=1.1101`, `occ_sb=hi_ap=0`), B1c (`2.4955<=2.50, 7.3696<=7.37`), `28,924,449<=2^{30}` shards (`lists<=2^{72.785032}, canon<=2^{54.720618}, misc<=2^{69.116796}`). B2 `[2^{42.50},2^{63.75}]` (`lat_b2=3.7138, lat_lll=0.4251, C_LAT_LEAF=5.970`): 64/64 `256 KiB` `EMIT8` (`E_0<=2^{63.785963}` B, `emit8_lazy_flush_ls64<=1.75`), `EMIT9<=1.268`, `b4->b3` (`FP_CL[2]=70, PT_OLD_HAND=39`), Sturm Bareiss 12D LLL (`<=2^{30.83}`), Ellipsoid-DP (`fd_bounds.py`: `<=2^{27.31}=C_LAT_EXC`), `PT_BUILD<=2^{30.60}` (`build_bound=2^{30.592}`), strictly conservative `Ra_sim=423.0<=423.49` `ht_pool.b94` (`4,096` orbs, `pooled_R=5.8128+-0.0239`, `pooled_bound=5.9652<=5.970=C_LAT_LEAF` at `ht_run=5` [`<=5.9696` over all 16 live replay `ht_run` choices; `per_run_R in [5.560,5.975]`], `PT_FB_EXC=0.062>=0.06153`, `PT_ROWS=1.012, PT_CANDS=1.041, PT_EXTRA=0.006`).
- **Scan, SRT & Hybrid `NTT3`/`NTT2`:** `C_SCAN_G8=773/4096, C_SCAN_ZERO=0.375, SCAN_OV=1.02>=1.0179` (`scan_zero=0.2153`); S1 `14,327<=14,330`, S2 `L_g=8` (`34,223<=34,250`), `L_f=51` `F_0<=2^{63.8962}` B, Hybrid `NTT3` (`<=2^{55}`) + Karatsuba (`>2^{55}`) + `NTT2` -> `cof=0.7054`, **`6.1693` Ir/cell** (`collection<=2^{78.119447864}`).

## 3. Stage-3 Zero-`w_mid` `H3` (`W=48`, Zero Schur) & 4-Limb `mont4` Normal-Eq BW LA

DZ `exc_crit<=0.050001<0.075` (`surplus_u=6.1636e-5>24.6*TEXC_REL`). Stage-3 (`2^{u+30.4}` Ir): purge, trim (`TEXC_REL=2.5e-6`), `_dc`-guarded merge (`W=48, W_ROW=48.5, AE=24`). Exploratory-v1 `H3`: `verify_live_filtsim_z6` (`w_mid===0.0`, 5 supercritical scales `2^{24}..2^{28}`, `22/22` zero-loss, `min_s0>=41`, strictly monotone, `min_ncols_27=116, min_ncols_28=205`, `u=28` `1.15x..6.06x` below caps), `avgw<=41.88<=48.5, k5<=7.660<=8.10`, wheel `3.8435e-8<=3.90e-8`. **Zero Schur (`LLA_ON=False`):** `A=[M_sw|S_sw]` (`R<=2^{38.7835}, N_cols<=2^{36.9639}, D=N_cols+5`) in `G=D_R A^T D_L A` (`RANK-BRIDGE.md` Thms 1–4, `bw=(64,8)`). `kernels_v58.s` (`v70_la_and_bound_kernels_ok=True`) certifies 4-limb `_seg_mont4_cios` (`167`), `_seg_s_sw_dot5_lazy` (`558`), `_seg_s_sw_t_acc5_row` (`541`; dense `1,266`), `_seg_cx_muladd_u64` (`24.0`) + `z6_spmv_ls64_2vec` (`5.5058<=5.51`, tail `470.26<=471.0`) -> `la<=2^{73.577079715}, gen<=2^{61.013247710}, mem_1own<=2^{59.1324}` B, LA fail `<=1.45322e-8`, `split<=2^{70.026769}`.

## 4. Stage-4: 64-Bit-Safe `_desc_bound_q2_line8`, Rouché `48D O_48` 2-Stage Boot (`mu_min>=2007.54`) & `plan59`

Pure-int `48D O_48` `L^2` (`wc_ir=162,597,555,778<=165e9=FIX_LLL`, `boot_dp_fix_ir=174,948,889,152` billed, `ALPHA_F_BOOT=3.05`), exact `Fraction` Rouché + Bareiss Sylvester `48/48` PD (`min_piv>=85.42`) + AM-GM (`+79` b CRT). Self-contained 64-bit-safe `_desc_bound_q2_line8` (non-wrap precondition: `plan59` `|x|<=117, A=1, B=0, 0<=C,T<=117^2 => 0<=Q<=27,378<<2^{63}`; general `1<=A<=2^{45}, |B|<=2^{53}, 0<=C<=2^{62}, |x|<=117, Q>=0 => 0<=Q<2^{63}<2^{64}`; `ops+4<=4.5L+30.0`, max overhead `29.5`, `BOUND_KEEP===1.0`, zero fast-path/fallback) + exact `theta_3^{11}/theta_3^{12}` (`min N12/(N11*R)=0.7087>=0.70`) certifies `bound_cell_ir(R)=4.5+30/(0.70*R)` (`9.262/5.087/4.866` at `R=9/73/117`). Exact 2-stage post-ECM knapsack (`BOOT_KM=60, b_mid=127.75, tau2=640.0`, `At2(m)===At(m)`, zero extra survivor heuristic) + `BA=2, D2=2, p0_floor=0.001` (`mu_min>=2007.54>=2000, p0_max<=0.0010`), `DESCBK` 6/6, `64`-node `plan59` (`R_bot=73, 243` targets), DF `<=2^{59.9663}` B: **`Phi_tree<=0.376784<=0.38, E[runs/log]<=1.604580<=1.61, two_logs<=2^{76.408914769}`**.

## 5. Itemized 16-Row Ledger (`bn254-pairing-inversion`), FIX-U & Gate

|Row|Comp.|Decl.|Row|Comp.|Decl.|
|---|---:|---:|---|---:|---:|
|collection|78.119447864|78.119447864|misc|69.116795137|69.116795137|
|chi_setup|65.712288000|65.712288000|fb|67.724456893|67.724456893|
|la|73.577079714|73.577079715|split|70.026768152|70.026768153|
|gen|61.013247710|61.013247710|gtree|61.708740291|61.708740291|
|lists|72.785031454|72.785031455|cert|50.000001000|50.000001000|
|two_logs|76.408914768|76.408914769|verify|11.000001000|11.000001000|
|canon|54.720617237|54.720617237|wrapper|53.712288000|53.712288000|
|sm|64.969774400|64.969774401|output|11.761902223|11.761902224|
|exp_run|78.584027385|78.584027386|claim|77.225576300|77.225576301|

FIX-U (cond. on exploratory premises): LA `<=1.45322e-8` + split `<=2.31632e-13` + meter `t_run=2^{112}` `<=8.72550e-11` + MR `<=1.73473e-18` + group/boot/SM `<=3.84358e-62` + descent/storage/num `0.0` `=>` `success>=0.99999998>=0.999998`. Gate `K=7,194,244,577,235,879,602`; `E[W]<=1+(K/2^{64})*2^{78.584027386}<=2^{77.225576301}` u.

## 6. Declared Exploratory Heuristics & Ablation (`part="ablation"`)

- **H1/H2:** `rho_dB` + alpha (`-0.995,-0.946`), `{2,3,7,19}` CRT, `ExactScore2D`, `E_{12} cap JointVor` (`SE=0.001234`), sectors (`0.711/624/0.711/0.810/42.2`), 4,096-orb HT (`C_LAT_LEAF=5.970`), Chebotarev `0.30/0.080/0.17/0.20`.
- **H3/H-SM/H-R:** Zero-`w_mid` `verify_live_filtsim_z6` (`W=48, TEXC_REL=2.5e-6`, wheel `<=3.90e-8`, 5 scales `2^{24}..2^{28}`, caps `3.95e-6/3.40e-6/1.08e-6/8.10/1.00`, zero Schur); Thms 1–4 prove `main_matrix<=1.45322e-8` from `H-R`.
- **H5/H-ECM/H-EB0..3 (`ADAPTIVE.md` §1):** Declared `exploratory-v1` conditional heuristic `P(M=0|slot reached)<=max(0.001,(1+0.5*mu)^{-1})` (`mu_min>=2007.54>=2000, p0_max<=0.0010, Phi_tree<=0.376784`, Boole zero-independence + fresh-`e` renewal/Wald); 12D LLL (`orth_defect_12th_max=1.2917<2.0`, `0/24`) & §2 diagnostics (`0/18`, `0/100` Fano `<=1.318`, `0/224`, `min>=2.27x, med>=5.50x`). `D2=2` (`At2===At`, `0.7924<=2.0`); `H-SEP>=0.60`; `BA=2` (`F-3se>=1.0057, nl-3se>=1.0093, boot_mini>=0.5431, boot_evidence ea=0.6114>=0.50`); pairs `<=2^{30}`; `3-SE` MC.
- **H-PT:** `kernels_pt.s` (`6/27/38`), `PT_ROWS=1.012, CANDS=1.041, EXTRA=0.006, PT_FB_EXC=0.062, c_lat_use=6.032`.
- **Ablation (15/15 strictly lower claim, `all_on=77.225576300`):** `v61=79.4969, v60=79.6589, v59=80.2477, v58=78.0312, v55=80.8735, v54=77.4175, v53=81.4676, v52=81.6535, v51=81.6546, v50=77.6739, C47=77.4957, SEC=77.2733, LS64=77.3949, EM7=77.4238, PT=77.6100`.
