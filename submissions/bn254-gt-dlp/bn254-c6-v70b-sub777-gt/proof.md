# bn254-gt-dlp (v70b-sub777): `(63.25,63.25)` `exc=0.105` `W=48` `p_cut=36.0`, 4-Limb `mont4` Normal-Eq LA, Lossless `BOUND_CELL=4.5` & `48D O_48` Boot (`mu_min>=2007.54`): E[W] <= 2^77.685543996 u

Track `bn254-gt-dlp`. Input `z` uniform in `G_T` (`g` gen, prime `r`); recover `x in [0,r-1]` via (6,2) STNFS, verify `g^x==z` in `F_{p^{12}}` (`<=1.5e7` Ir `<2^{11.000001}` u, `wrapper<=2^{53.712288}` u). Unit: `C=20,000` scalar AArch64 int ops (`armv8.7-a+ls64`, `simd=0`, `1`-Ir `STADDB/LDADD/LD64B/ST64B`, no NEON/SVE/DC ZVA/fp64/C/`x18`, `p_num=0`). Self-contained (`audit_bn_cm.py`, `38/38` default + 11 parts; `bn254-c6-v70b-sub777-gt`, `2^{77.685543996}`). No prior verdict or score is a premise.

## 1. Tower, Algebra & Hensel-CRT SM

BN254: `u=4965661367192848881`, `p=36u^4+36u^3+24u^2+6u+1`, `r=36u^4+36u^3+18u^2+6u+1` (`6|r-1, ord_r(p)=12, gcd(r,p^6-1)=1`). CZ `<=2^{30}` Ir (`chi_setup<=2^{65.712288}` u). `C_6` `K_h=Q[y]/(h)` (`h=y^6-2y^5+y^4+2y^3-4y+3`), `w=-y^5+y^4-y^2-2y` (`norm_w=216, sigma(w)==w`), `tau=Frob^{10}`. `MONIC_M1`: `f_{M1}(x)=x^8+(8+5w)x^6+(30+6w)x^4+(-4-7w)x^2+(-5-2w)` (deg 48, `r_2=24`, `[2,2,2,2]` mod `r`, `eps_f=r^2-1, norm_f_const=729`), `g_{M1}(a,b)=((u+1)w+2)a^2+b^2` (deg 12, `r_2=6`, `[1,1]` mod `r`, `eps_g=r-1`). Hensel-CRT SM (`sm_hensel_crt_r2_ok=True`): 24 quad `f`-factors + 12 lin `g`-factors mod `r^2`, billed `80M` Ir/rel -> **`sm<=2^{64.966869534}` u**. Live-verified: `verify_tower_algebra_and_crt`, `verify_exhaustive_fd` (`min_lo=+0.449890, eps_G_hi=2.588e-5, unit_index1_proved=True, stor_bound.py`).

## 2. Stage-1 & Stage-2: C47 Sieve, `{2,3,7,19}` Passive Jensen, `EMIT8`+`b4->b3`, Ellipsoid-DP & Hybrid `NTT3`/`NTT2`

- `E_{12,trunc}={Q(a)+Q(b)<=1,Q(a),Q(b)<=17/20} cap JointVor` (2M HNF): `log2_V=90.488707<=90.5000`, `(B_f,B_g)=(2^{63.25},2^{63.25})`, `P_min=19, sl=94.5, U'=2^{56.244815}`, target `0.105*U'`, `+0.005` b `>3.78*SE` (`SE=0.001249`), `R_a=441.14, R_{b,GA}=585.90, V_b=2^{49.0240}, N_a=2^{44.9825}, N_5=2^{37.3106}, L_b=203.93, L_max=415.44, sup log2|N_f|=404.32<448, sup log2|N_g|=472.78<=512`.
- Exact `{2,3,7,19}` Passive Jensen (`excl=(7,19)`) + `ExactScore2D` (`scale=1/3, u8_max=173<=255, bstep=0.5`): `r_g=0.991480, sf=1.8572e-6, s0=2.5267e-7`.
- **C47 (`N_sc=52,318,164,377,909, N_L=2^{30}, P_B1_SPLIT=32.0, P_cut=36.0, P_lat=43.00`):** B1 `[2^{19},2^{43.00})` (`rep_lo=1.1867, occ_sb=hi_ap=0`), B1c `[36.0,43.00)` (`2.4955<=2.50, 7.3696<=7.37`), `50,034,830<=2^{30}` shards (`lists_node_max_log2<=59.5721, lists<=2^{73.510958}, canon<=2^{54.718926}, misc<=2^{69.113868}`). B2 `[2^{43.00},2^{63.25}]` (`lat_b2=3.3775, lat_lll=0.1978, C_LAT_LEAF=5.717`): 64/64 `256 KiB` `EMIT8` (`E_0<=2^{63.785963}` B, `emit8_lazy_flush_ls64<=1.75`), `EMIT9<=1.268`, `b4->b3` (`FP_CL[2]=70, PT_OLD_HAND=39, b43_inc_ok=True`), Sturm Bareiss 12D LLL (`<=2^{30.83}=C_LAT_LLL`), Ellipsoid-DP (`fd_bounds.py`: Lemma E `440.0<=R_a, min(k<=2)>=+1.884>0`, `exact_nodes<=17,722, fp_above<=20,101, 165,315,951<=2^{27.31}=C_LAT_EXC`), `PT_BUILD_IR=2^{30.80}`, `ht_pool.b94` (`4,096` orbs, `79.8%` `EMIT8`, `R=5.5843+-0.0202`, all `16/16` seeds `<=5.7120<=5.717`, `0/4,096` fb at `0.50%`, stress `0.378%` `9` ev Poisson `0.04652<=0.047=PT_FB_EXC`).
- **Scan, `L_g=8` SRT & Hybrid `NTT3`/`NTT2`:** `C_SCAN_G8=773/4096, SCAN_OV=1.00` (`scan_zero=0.2112`); S1 (`14,327<=14,330`), S2 `L_g=8` (`497,392` B, `34,223<=34,250`), `L_f=51` `F_0` (`<=2^{63.8456}` B, Hybrid `NTT3` `<=2^{55}` + Karatsuba split `>2^{55}` + `NTT2`) -> `cof=0.5447`, **`5.5178` Ir/cell** (`collection<=2^{78.665064231}`).

## 3. Stage-3 Zero-`w_mid` `H3` (`W=48`, Zero Schur) & 4-Limb `mont4` Normal-Eq BW LA

DZ: `exc_crit=0.071230<0.105`, `surplus_u=9.8038e-5>5.0e-5=10*TEXC_REL`. Stage-3 (`2^{u+30.4}` Ir): exact purge, pre-merge heaviest-row surplus-trim (`TEXC_REL=5.0e-6` + re-purge), `_dc`-guarded merge (`W=48, W_ROW=48.5, AE=24`). Exploratory-v1 `H3` supported by synthetic-incidence simulator `verify_live_filtsim_z6` (`w_mid===0.0`, `1/6` `tau`-orbit small-prime reps, zero col exclusions) on 6 supercritical scales `2^{23}..2^{28}` (`28/28` zero-loss, strictly monotone, `min_ncols_27=162, min_ncols_28=301`), miniature filter check, small-prime row-weight ceiling (`avgw<=33.89<=48.5, k5<=7.537<=8.10`), and exact wheel col ceiling `ideals_ub/U'=5.3918e-8<=5.420e-8=SMALL_PRIME_UB`. **No `L-LA` (`LLA_ON=False`) & zero Schur:** `M_sw` (`R<=7.30e-6 U'<=2^{39.1812}, N_cols<=1.5042e-6 U'<=2^{36.9023}, D=N_cols+5`) + `S_sw` directly form `A=[M_sw|S_sw]` in `G=D_R A^T D_L A` (`RANK-BRIDGE.md` Thms 1–4, `bw=(64,8)`). Since `r<2^{254}` fits in 4 `uint64` limbs (`5*r/2^{256}=0.945153<1, R_n*(r-1)^2<2^{547.19}<2^{576}, D_n*2^{64}*(r-1)<2^{355.60}<2^{384}`), live-emulated `kernels_v58.s` (`v70_mont4_and_bound_ok=True`) gives `_seg_mont4_cios` (`167<=176`), `_seg_s_sw_dot5_lazy` (`558`), `_seg_s_sw_t_acc5_row` (`541`; dense row `1,266<=1,280`), `_seg_cx_muladd_u64` (`24.0<=25.0=C_X`) + `z6_spmv_ls64_2vec` (`5.5058<=5.51`, tail `470.26<=471.0`, `Ai_fwd=863.85`) -> `mv_ir=R*(2*Ai_fwd+1280)+D*176`. Thms 1–4 unconditionally prove LA fail `<=1.39250e-8` from `H-R` alone, live E2E 3 scales + `D=9` ctrl (`la<=2^{73.866168161}, gen<=2^{61.012424638}, mem_1own<=2^{59.1319}` B, `split<=2^{69.883796}`).

## 4. Stage-4: Lossless `BOUND_CELL=4.5`, Rouché `48D O_48` Boot (`mu_min>=2007.54, p0_max=0.0010`) & `plan59`

Pure-int 3-stage `48D L^2` (`l2_int_48d`, `prec=96`, caps `(40000,320000,85000)`, limbs `[8,12,12,8,6]`, `8/8` guards, `0/256` aborts, `wc_ir=162,597,555,778<=165e9=FIX_LLL`, `boot_dp_fix_ir=174,948,889,152` billed) on certified full-rank integral order `O_48 subset O_{K_f}` (`[O_48:Z[y,x]/(h,f)]=2^{12} 3^{35}`, `disc(O_48)=2^{144} 3^{36} 19^{16}`, `ALPHA_F_BOOT=3.05` vs `1.9717`). Exact `Fraction` Rouché 48-disk + Bareiss Sylvester `48/48` PD (`min_piv>=85.42`) + AM-GM proves `|N_{K_f}(alpha)|<2^{1691}<<2^{1770}=crt_half` (`+79` b, zero fp trust). Combined w/100% lossless 2nd-diff `_desc_bound_q2_bitmask64` (`4.0469<=4.50=BOUND_CELL`, `BOUND_KEEP===1.0`, zero convexity assumption, `v70_mont4_and_bound_ok=True`), `BA=2, D2=2, p0_floor=0.001` (`mu_min>=2007.54>=2000, p0_max<=0.0010`), `desc_sieve_hit` (`5.467<=5.47`), `PAIR_SETUP` (`24,237,444`), `[30.0,54.4) U [54.4,59.0)` partition (`BP(544)` + `_Eb`, Step-B `2^{59}` once/win), `64`-node `plan59` (`R_bot=73, b_main=63.25`), `DESCBK` 6/6, T2 ECM (`boot=[169,74,11,1], ea=[3,1080], 243` targets), DF `<=2^{59.9663}` B, single-gate `KNAP-1G`: `Phi_tree<=0.439657<=0.44, E[runs/log]<=1.784620<=1.79, two_logs<=2^{76.558441384}` (`BA=4->2^{77.730347}`, `4x` surv `->2^{77.748190}`).

## 5. Itemized 15-Row Ledger (`bn254-gt-dlp`), FIX-U & Gate

|Row|Comp.|Decl.|Row|Comp.|Decl.|
|---|---:|---:|---|---:|---:|
|collection|78.665064230|78.665064231|misc|69.113867613|69.113867613|
|chi_setup|65.712288000|65.712288000|fb|67.235816755|67.235816755|
|la|73.866168161|73.866168161|split|69.883795803|69.883795804|
|gen|61.012424637|61.012424638|gtree|61.013277799|61.013277800|
|lists|73.510957759|73.510957760|cert|50.000001000|50.000001000|
|two_logs|76.558441383|76.558441384|verify|11.000001000|11.000001000|
|canon|54.718925393|54.718925394|wrapper|53.712288000|53.712288000|
|sm|64.966869533|64.966869534|exp_run|79.043995079|79.043995081|
||||claim|77.685543994|77.685543996|

FIX-U (conditional on exploratory premises): LA `<=1.39250e-8` + split `<=2.09778e-13` + meter `t_run=2^{112}` `<=1.20021e-10` + MR `<=1.73473e-18` + group/boot/SM `<=3.62375e-62` + descent/storage/num `0.0` `=>` `success>=0.99999998>=0.999998`. Gate `K=7,194,244,577,235,879,602` (`K/2^{64}*0.999998>=0.39, (K-1)/2^{64}*0.999998<0.39`); `E[W]<=1+(K/2^{64})*2^{79.043995081}<=2^{77.685543996}` u.

## 6. Declared Exploratory Heuristics & Ablation (`part="ablation"`)

- **H1/H2:** `rho_dB` + alpha (`-0.995,-0.946`), `{2,3,7,19}` CRT (`excl=(7,19)`), `ExactScore2D`, `E_{12} cap JointVor` (`SE=0.001249`), sectors (`0.711/624/0.711/0.810/42.2`), 4,096-orbit HT (`C_LAT_LEAF=5.717`), Chebotarev `0.30/0.080/0.17/0.20`.
- **H3:** Zero-`w_mid` synthetic-incidence `verify_live_filtsim_z6` (1/6 `tau`-orbit reps, `W=48, TEXC_REL=5.0e-6`, wheel `<=5.420e-8 U'`, 6 supercritical scales `2^{23}..2^{28}`, caps `7.30e-6/6.60e-6/1.45e-6/8.10/1.00`, `min_ncols_28=301`, `LLA_ON=False`, zero Schur).
- **H-SM/H-R:** Thms 1–4 prove `main_matrix<=1.39250e-8` from `H-R` alone.
- **H5/H-ECM/H-EB0..3:** `P(M=0|slot)<=max(0.001,(1+0.5*mu)^{-1})` (`mu_min>=2007.54, p0_max<=0.0010, Phi_tree<=0.439657`, `0/18` zeros); `D2=2` (`boot_evidence` `0.7924<=2.0`); `H-SEP>=0.60` (`243` targets); `BA=2` (`F-3se>=1.0058, nl-3se>=1.0095, boot_mini CI95>=0.5431, boot_evidence ea=0.6114>=0.50, bad_hi_16=0/20`); pairs `<=2^{30}`; `3-SE` MC.
- **H-PT:** `kernels_pt.s` (`6/27/38`), `PT_ROWS=1.009, CANDS=1.031, EXTRA=0.006, PT_FB_EXC=0.047, c_lat_use=5.764`.
- **Ablation (15/15 strictly lower claim, `all_on=77.685543994`):** `v61_off=79.580907580, v60_off=79.768671504, v59_off=80.195836836, v58_off=78.355511058, v55_off=80.874597000, v54_off=77.938101071, v53_off=81.415145194, v52_off=81.605145965, v51_off=81.605136368, v50_off=78.147077263, C47_RPN_off=78.024578947, SECTORS_off=77.745511959, LISTS_LS64_off=77.899657130, EMIT7_off=77.932879536, PT_off=78.148492555`.
