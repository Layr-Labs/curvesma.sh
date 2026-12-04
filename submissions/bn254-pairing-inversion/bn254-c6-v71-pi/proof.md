# bn254-pairing-inversion (v71): `(63.25,63.25)` `exc=0.105` `W=48` `p_cut=36.0`, 4-Limb `mont4` + Lazy `S_sw`/`C_X` Normal-Eq LA, Unconditional `_desc_bound_q2_line8` & 2-Stage `48D O_48` `mu>=2007.54` Boot: E[W] <= 2^77.649275887 u

Track `bn254-pairing-inversion`. Input `z` uniform in `G_T`; recover `x in [0,r-1]` via (6,2) STNFS, output `(P_0,[x]Q_0)` (`<=5,422,256` Ir `<<2^{11.761903}` u in `output`), verify optimal Ate `e(P_0,[x]Q_0)==z` (`<=40,297,005` Ir `<2^{11.000001}` u in `verify`, `wrapper<=2^{53.712288}` u). Unit: `C=20,000` scalar ARMv8.7-A `+ls64` int ops (`simd=0`, `1`-Ir `STADDB/LDADD/LD64B/ST64B`, no NEON/SVE/DC ZVA/fp64/C/`x18`, `p_num=0`). Self-contained (`audit_bn_cm.py`, `39/39` default + 11 parts; `bn254-c6-v71-pi`, `2^{77.649275887}`). No prior verdict or score is a premise.

## 1. Tower, Algebra, Hensel-CRT SM & Geometry

BN254: `u=4965661367192848881`, `p=36u^4+36u^3+24u^2+6u+1`, `r=36u^4+36u^3+18u^2+6u+1` (`chi_setup<=2^{65.712288}` u). `C_6` `K_h=Q[y]/(h)` (`h=y^6-2y^5+y^4+2y^3-4y+3`), `w=-y^5+y^4-y^2-2y`, `tau=Frob^{10}`. `MONIC_M1`: `f_{M1}(x)=x^8+(8+5w)x^6+(30+6w)x^4+(-4-7w)x^2+(-5-2w)` (deg 48, `eps_f=r^2-1`), `g_{M1}(a,b)=((u+1)w+2)a^2+b^2` (deg 12, `eps_g=r-1`). Hensel-CRT SM mod `r^2` (`sm_hensel_crt_r2_ok=True`, `80M` Ir/rel -> `sm<=2^{64.966869534}` u). Live-verified (`verify_tower_algebra_and_crt`, `verify_exhaustive_fd` `unit_index1_proved=True`, `stor_bound.py`).

## 2. Stage-1 & Stage-2: C47 Sieve, `{2,3,7,19}` Jensen, `EMIT8`+`b4->b3`, Ellipsoid-DP & `NTT2`

- `E_{12,trunc} cap JointVor` (2M HNF): `log2_V=90.488707<=90.5000`, `(B_f,B_g)=(2^{63.25},2^{63.25})`, `P_min=19, sl=94.5, U'=2^{56.244815}`, target `0.105*U'`, `+0.005` b `>3.78*SE` (`SE=0.001249`), `R_a=441.14, R_{b,GA}=585.90, L_b=203.93, sup log2|N_f|=404.32<448, sup log2|N_g|=472.78<=512`. Exact `{2,3,7,19}` Passive Jensen (`excl=(7,19)`) + `ExactScore2D` (`scale=1/3, u8_max=173<=255, r_g=0.991480, sf=1.8572e-6, s0=2.5267e-7`).
- **C47 (`N_sc=52,318,164,377,909, N_L=2^{30}, P_B1_SPLIT=32.0, P_cut=36.0, P_lat=43.00`):** B1 (`rep_lo=1.1375, occ_sb=hi_ap=0`): B1a `0.711/624`, B1b `0.810/42.2`, B1c `2.4955<=2.50, 7.3696<=7.37`, exact `b1_apply`/`b1c_apply` `1.250977<=1.251=C_HIT_LO` (billed directly), `50,034,830<=2^{30}` shards (`lists<=2^{73.510957760}, canon<=2^{54.718925394}, misc<=2^{69.113867613}`). B2 (`lat_b2=3.3775, lat_lll=0.1978`): 64/64 `256 KiB` `EMIT8`/`EMIT9` (`E_0<=2^{63.785963}` B, `emit8_lazy_flush_ls64<=1.75`), `b4->b3` (`FP_CL[2]=70, PT_OLD_HAND=39`), Sturm Bareiss LLL (`<=2^{30.83}`), ellipsoid-DP (`Ra>=440.0, min(k<=2)>=+1.884>0, 165,315,951<=2^{27.31}`), `PT_BUILD=2^{30.80}`, `ht_pool.b94` (`4,096` orbs = `16` runs x `256`, `79.8%` `EMIT8`, `pooled_R=5.5843+-0.0202`, `pooled_bound=5.7061<=5.717=C_LAT_LEAF` at `ht_run=5` [`<=5.7120` over all 16 live replay `ht_run` choices; `per_run_R in [5.408,5.749]`], `0/4,096` fb at `0.50%`, `PT_FB_EXC=0.047>=0.04652`).
- **Scan, `L_g=8` SRT & `NTT2`:** `C_SCAN_G8=773/4096, C_SCAN_ZERO=0.375, SCAN_OV=1.02>=1.0179` (`scan_zero=0.2145`); S1 `14,327<=14,330`, S2 `L_g=8` `34,223<=34,250`, `L_f=51` `F_0` (`<=2^{63.8456}` B, Hybrid `NTT3` `N<=2^{55}` + `NTT2`) -> `cof=0.5447`, **`5.4718` Ir/cell** (`collection<=2^{78.652991507}`).

## 3. Stage-3 Filtering (Zero-`w_mid` Surplus-Trimmed H3, `W=48`, Zero Schur) & 4-Limb `mont4` Normal-Eq BW LA

DZ `exc_crit=0.071230<0.105, surplus_u=9.8038e-5>10*TEXC_REL`. Stage-3 (`2^{u+30.4}` Ir in `misc`): exact purge, pre-merge trim (`TEXC_REL=5.0e-6`), `_dc`-guarded merge (`W=48, W_ROW=48.5, AE=24`). Heuristic `H3` supported by synthetic-incidence `verify_live_filtsim_z6` (`w_mid===0.0`, 6 supercritical scales `2^{23}..2^{28}`, `28/28` zero-loss, `min_ncols_27=162, min_ncols_28=301`), miniature filter check, small-prime row-weight (`<=3.3`/side), wheel col ceiling (`5.3918e-8<=5.420e-8`). Zero post-merge `L-LA` (`LLA_ON=False`) & zero Schur: `M_sw` (`R<=7.30e-6 U'<=2^{39.1812}, N_cols<=1.5042e-6 U'<=2^{36.9023}, D=N_cols+5`) + `S_sw` directly enter `G=D_R A^T D_L A` (`RANK-BRIDGE.md` Thms 1–4, `bw=(64,8)`, `z6_spmv_ls64_2vec` `5.5058<=5.51`, tail `<=471.0`, `Ai_fwd=863.85`, live-emulated 4-limb `R_BN254<2^{254}` kernels in `kernels_v58.s`: `LA_MONT4_IR=167, LA_DENSE_ROW_IR=1,266=558+167+541, LA_CX_IR=24`, overflow proofs `5*R<2^{256}, R_n*(R-1)^2<2^{576}, D_n*(2^{64}-1)*(R-1)<2^{384}`). LA fail `<=1.39250e-8` (**`la<=2^{73.853773579}`**, `gen<=2^{61.012424637}`, `mem_1own<=2^{59.1319}` B, `split<=2^{69.883795804}`).

## 4. Stage-4: 2-Stage Rouché `48D O_48` Boot (`mu_min>=2007.54`), Unconditional `_desc_bound_q2_line8` & DP `plan59`

Pure-int hard-capped `48D O_48` `L^2` (`l2_int_48d`, `wc_ir=162,597,555,778<=165e9=FIX_LLL`, `boot_dp_fix_ir=174,948,889,152` Ir, `ALPHA_F_BOOT=3.05`) + exact `Fraction` Rouché 48-disk + Bareiss Sylvester `48/48` PD (`min_piv>=85.42`) + AM-GM (`+79` b CRT). Combined w/`BA=2.0, D2=2.0, p0_floor=0.001` (**`mu_min>=2007.54>=2000, p0_max<=0.0010`**), unconditional self-contained `_desc_bound_q2_line8` (`ops+4<=4.5L+30`, max overhead `29.5<=30` over `L=1..128` + exact `theta_3^{11}/theta_3^{12}` `N12/(N11*R)>=0.7087>=0.70` across `R=9..117` => `bound_cell_ir(R)=4.5+30/(0.70*R)`: `9.262` at `R=9`, `5.087` at `R=73`, `4.866` at `R=117`; zero fast-path/fallback/rounding), `desc_sieve_hit` (`5.467<=5.47`), `PAIR_SETUP` (`24,237,444`), `[30.0,54.4) U [54.4,59.0)` partition (`Aw=2^{59}`), `64`-node `plan59` (`R_bot=73`), `DESCBK` 6/6, exact 2-stage post-ECM cofactor knapsack (`b_mid=127.75, tau2=640.0`, charging Stage-2 ECM on 100% of Gate-1 survivors, brute-force verified in `fd_bounds.py`): **`Phi_tree<=0.374853<=0.38`**, **`E[runs/log]<=1.599623<=1.60`**, **`two_logs<=2^{76.403512728}` u** (`two_dag<=76.141381, two_boot_exp<=73.814032`).

## 5. Itemized 16-Row Ledger (`bn254-pairing-inversion`), FIX-U & Gate

|Row|Comp.|Decl.|Row|Comp.|Decl.|
|---|---:|---:|---|---:|---:|
|collection|78.652991507|78.652991507|misc|69.113867613|69.113867613|
|chi_setup|65.712288000|65.712288000|fb|67.235816755|67.235816755|
|la|73.853773578|73.853773579|split|69.883795803|69.883795804|
|gen|61.012424637|61.012424637|gtree|61.013277799|61.013277800|
|lists|73.510957759|73.510957760|cert|50.000001000|50.000001000|
|two_logs|76.403512727|76.403512728|verify|11.000001000|11.000001000|
|canon|54.718925393|54.718925394|wrapper|53.712288000|53.712288000|
|sm|64.966869533|64.966869534|output|11.761902223|11.761902224|
|exp_run|79.007726971|79.007726972|claim|77.649275886|77.649275887|

FIX-U: LA `<=1.39250e-8` + split `<=2.09778e-13` + meter `t_run=2^{112}` `<=1.17041e-10` + MR `<=1.73473e-18` + group/boot/SM `<=3.83171e-62` + descent/storage/num `0.0` `=>` total fail `<=1.40422e-8`, `success>=0.99999998>=0.999998`. Gate `K=7,194,244,577,235,879,602`; `E[W]<=1+(K/2^{64})*2^{79.007726972}<=2^{77.649275887}` u.

## 6. Declared Exploratory Heuristics & Ablation (`part="ablation"`)

- **H1/H2/H-PT:** Standard `exploratory-v1` STNFS smoothness (`rho_dB`, alpha `-0.995/-0.946`, `{2,3,7,19}` CRT, `ExactScore2D`, `E_{12} cap JointVor`, 4,096-orb `ht_pool` `C_LAT_LEAF=5.717`, `PT_FB_EXC=0.047`, Chebotarev `0.30/0.080/0.17/0.20`).
- **H3/H-SM/H-R:** Surplus-trimmed `W=48` filtering (`TEXC_REL=5.0e-6`, `LLA_ON=False`, zero Schur, `w_mid===0.0` 6-scale `2^{23}..2^{28}` ladder + wheel col bound `<=5.420e-8` + row-weight `<=3.3`/side); Thms 1–4 prove normal-eq LA recovery from `H-R` alone.
- **H5/H-ECM/H-EB0..3 (`ADAPTIVE.md` §1):** Unproved declared `exploratory-v1` conditional heuristic `P(M=0|slot)<=max(0.001,(1+0.5*mu)^{-1})` at **`mu_min>=2007.54>=2000, p0_max<=0.0010`** (**`Phi_tree<=0.374853`**; finite-scale consistency checks: `0/18` zeros, `0/100` matched-`q`, Fano `<=1.318`; not proved from LLL or fixed local splitting); single-gate `D2=2.0` (`At2===At`, zero extra survivor heuristic) + deterministic `b_mid=127.75, tau2=640` cofactor cap; `H-SEP>=0.60`; `BA=2.0, ALPHA_F_BOOT=3.05` (`F-3se>=1.0058, nl-3se>=1.0095, boot_mini CI95>=0.5431>=0.50, boot_evidence ea=0.6114>=0.50, surv=0.7924<=2.0`).
- **Ablation (`15/15` strictly lower claim, `all_on=77.649275886`):** `v61=79.563642906, v60=79.753869423, v59=80.180846898, v58=78.305237054, v55=80.859123536, v54=77.904341973, v53=81.401336989, v52=81.592884710, v51=81.594054122, v50=78.121251195, C47_RPN=77.995232193, SECTORS=77.708589044, LISTS_LS64=77.868445801, EMIT7=77.902386292, PT=78.122271100`.
