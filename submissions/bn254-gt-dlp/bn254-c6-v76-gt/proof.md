# BN254 G_T DLP (`bn254-c6-v76-gt`): `E[W] <= 2^75.827986387` Units

Track `bn254-gt-dlp`. Input `z` uniform in `G_T` (order-`r`, generator `g`); recover `x in [0,r-1]` via `(6,2)` STNFS, verify `g^x==z` (`<=1.5e7` Ir `<2^{11.000001}` u, `wrapper<=2^{53.712288}` u). Unit: `C=20,000` scalar ARMv8.7-A `+ls64` int ops (`-mgeneral-regs-only`, `simd=0`, `1`-Ir `STADDB/LDADD/LD64B/ST64B`, no NEON/SVE/DC ZVA/fp64/C/`x18`, `p_num=0`). Self-contained (`audit_bn_cm.py`, `39/39` default + `13` follow-up parts; `2^{75.827986387}`). No prior verdict or score is a premise.

## 1. Tower, Algebra & Hensel-CRT SM

BN254: `u=4965661367192848881`, `p=36u^4+36u^3+24u^2+6u+1`, `r=36u^4+36u^3+18u^2+6u+1` (`6|r-1, ord_r(p)=12, gcd(r,p^6-1)=1`). CZ `<=2^{30}` Ir (`chi_setup<=2^{65.712288}` u). `C_6` `K_h=Q[y]/(h)` (`h=y^6-2y^5+y^4+2y^3-4y+3`), `w=-y^5+y^4-y^2-2y` (`norm_w=216, sigma(w)==w`), `tau=Frob^{10}`. `MONIC_M1`: `f_{M1}(x)=x^8+(8+5w)x^6+(30+6w)x^4+(-4-7w)x^2+(-5-2w)` (`deg 48, [2,2,2,2]` mod `r`, `eps_f=r^2-1`), `g_{M1}(a,b)=((u+1)w+2)a^2+b^2` (`deg 12, [1,1]` mod `r`, `eps_g=r-1`). Hensel-CRT SM (`80M` Ir/rel -> **`sm<=2^{62.201029410}` u**). Live: `verify_tower_algebra_and_crt`, `verify_exhaustive_fd` (`min_lo=+0.449890, unit_index1_proved=True, stor_bound.py`).

## 2. Stage-1/2: C47 Sieve `(62.0,61.5)`, Shell-Free Deterministic `EMIT8` & Hybrid `NTT3`/`NTT2`

- `E_{12,trunc} cap JointVor` (2M HNF): `log2_V=88.514738<=88.52`, `(B_f,B_g)=(2^{62.0},2^{61.5})`, `P_min=19, sl=99.0, U'=2^{54.800844}`, target `0.042*U'`, `+0.005` b `>3.92*SE` (`SE=0.001275`), `R_a=393.60, R_{b,GA}=522.76, sup log2|N_f|=396.42<448, sup log2|N_g|=470.80<=512`. `{2,3,7,19}` Passive Jensen + `ExactScore2D` (`scale=1/3, u8_max=173<=255`).
- **C47 (`N_sc=26,676,192,731,343, P_cut=35.0, P_lat=41.5, R_A_MAX=415`):** B1 `[2^{19},2^{41.5})` (`1.250977<=1.251=C_HIT_LO`, `rep_lo=1.0644`), B1c (`2.4955<=2.50, 7.3696<=7.37`), `9,496,068<=2^{30}` shards (`lists<=2^{71.259939128}, canon<=2^{51.966497958}, misc<=2^{66.350514633}`). B2 `[2^{41.5},2^{61.5}]` (`lat_b2=3.5006, lat_lll=0.2458, C_LAT_LEAF=5.815`): 64/64 `256 KiB` `EMIT8` (`E_0<=2^{62.9914}` B) with **shell-free deterministic flush accounting** (`v20_lat_b2.py::e8_orbit_flush_ir`, `C_flush(O)<=J_fix(O,G)+(98/G)*N_emit(O)` for any `N_emit(O,s)>=0`, global `E8_LOG2_V_LO=88.35<=88.514738`, `e8_denom_le_current_pop_ok=True`, zero per-ideal volume lower bound), `EMIT9<=1.268`, `b4->b3` (`FP_CL[2]=70, PT_OLD_HAND=39`), Sturm Bareiss 12D LLL (`<=2^{30.83}`), Ellipsoid-DP (`<=2^{27.31}`), `PT_BUILD<=2^{30.90}`, conservative `Ra_sim=393.0<=393.60` (smaller `R_a` yields fewer leaves/orbit, raising amortized ops/leaf) `4,096`-orb `ht_pool.b94` (`pooled_R=5.6712+-0.0203`, max `pooled_bound=5.8112<=5.815` across all 16 `ht_run` choices [`ht_run=5`: `5.7994`]; `per_run_R in [5.529,5.818]`, `0/4,096` fb, `PT_FB_EXC=0.046>=0.04490` at `O=194`).
- **Scan/SRT/NTT:** `C_SCAN_G8=773/4096, C_SCAN_ZERO=0.375, SCAN_OV=1.02` (`scan_zero=0.2150`); S1 `14,327<=14,330`, S2 `L_g=8` (`34,223<=34,250`), `L_f=51` `F_0<=2^{63.8962}` B, Hybrid `NTT3`/`NTT2` -> `cof=0.2973`, **`5.3231` Ir/cell** (`collection<=2^{76.639282548}`).

## 3. Stage-3 Supercritical `H3` (`W=12`, Zero Schur) & 4-Limb `mont4` Normal-Eq BW LA

DZ `exc_crit=0.026033<0.042` (`surplus_u=1.5629e-5>22.3*TEXC_REL`). Stage-3 (`2^{u+30.4}` Ir): purge, trim (`TEXC_REL=7.0e-7`), `_dc`-guarded merge (`W=12`, `W_ROW=48.5`, `AE=24`). Exploratory-v1 `H3`: synthetic-incidence `verify_live_filtsim_z6` (`1/6` `tau`-orbit small-prime reps, `AI=0.765`, `Av(u)=min(0.765*max(Lf,Lg),max(8,log2(3d(u)/20)))`: production `u=54.8008` has `47.4300<47.4904` -> `w_mid_prod===0.000000` identically on both sides; finite-scale `htot(u)` rises monotonically `0.3160->0.3604` across `u=24..28` and reaches `1.0` for `u>=54.74`; `22/22` zero-loss, strictly monotone `N_sw/U, N_l/U, ncols/U`, `min_ncols_27=45, min_ncols_28=67`, `u=28` below caps `1.25e-6/1.25e-6/3.80e-7/9.50/1.00`: `N_sw/U=9.8628e-7 [max 1.0245e-6], ncols/U=2.8592e-7 [max 3.2410e-7], k5_exp=8.0361 [max 8.2068], tab_r_max=0.6717`), wheel `1.46694e-7<=1.50e-7`. **Zero Schur (`LLA_ON=False`):** `A=[M_sw|S_sw]` (`R<=1.25e-6 U'<=2^{35.1912}, N_cols<=(NC27+SMALL_PRIME_UB)*U'=5.30e-7 U'<=2^{33.9533}, D=N_cols+5`) in `G=D_R A^T D_L A` (`RANK-BRIDGE.md` Thms 1–4, `bw=(48,6)`). 4-limb `kernels_v58.s` (`_seg_mont4_cios 166<=167`, `_seg_s_sw_dot5_lazy 557`, `_seg_s_sw_t_acc5_row 540` [dense `1,263<=1,266`], `_seg_cx_muladd_u64 24.0`) + `z6_spmv_ls64_2vec` (`5.5058<=5.51`, tail `470.26<=471.0`) -> `la<=2^{68.259825517}, gen<=2^{56.837472396}, mem_1own<=2^{59.1129}` B, LA fail `<=1.80337e-9`, `split<=2^{66.699238451}`.

## 4. Stage-4: 1-Bit `250`-Node `plan59`, 4-Stage `48D O_48` Boot (`FIX_LLL<=77B`) & `_desc_bound_q2_line8`

Pure-int `48D O_48` `L^2` w/caps `(26000,220000,52000)` & limbs `[6,10,10,7,5]` (`0/256` hits, `wc_ir=76,860,773,573<=77e9=FIX_LLL`, `boot_dp_fix_ir=86,948,889,152`, `ALPHA_F_BOOT=3.05`), exact `Fraction` Rouché + Bareiss Sylvester `48/48` PD + AM-GM (`+79` b CRT). `3/4`-Bareiss `PAIR_SETUP<=24,237,444` (`2^{24.53}`), `SIEVE_HIT=5.47` (`desc_sieve_hit` `5.467`), 64-bit-safe `_desc_bound_q2_line8` (`R<=117, q(x)<=2*117^2=27,378<<2^{63}, 0<=Q<2^{63}`, `ops+4<=4.5L+30.0`, `BOUND_KEEP===1.0`) + exact `theta_3^{11}/theta_3^{12}` (`min=0.7087>=0.70`) -> `bound_cell_ir(R)=4.5+30/(0.70*R)`. Exact 4-stage post-ECM knapsack (`BOOT_KM=48/720, 62/600, 70/320`, `At4===At`, zero extra survivor heuristic, brute-force verified) + `BA=2, D2=2, p0_floor=0.001` (`mu_min>=2007.87>=2000, p0_max<=0.0010`), `DESCBK` 6/6, 1-bit `250`-node `plan59` (`R_bot=74, 223` targets), DF `<=2^{58.8413}` B: **`Phi_tree<=0.361985<=0.48, E[runs/log]<=1.567360<=2.0, two_logs<=2^{75.425563077}`**.

## 5. Itemized 15-Row Ledger (`bn254-gt-dlp`), FIX-U & Gate

|Row|Comp.|Decl.|Row|Comp.|Decl.|
|---|---:|---:|---|---:|---:|
|collection|76.639282547|76.639282548|misc|66.350514633|66.350514633|
|chi_setup|65.712288000|65.712288000|fb|66.014614019|66.014614020|
|la|68.259825517|68.259825517|split|66.699238451|66.699238451|
|gen|56.837472396|56.837472396|gtree|59.616720511|59.616720512|
|lists|71.259939128|71.259939128|cert|50.000001000|50.000001000|
|two_logs|75.425563076|75.425563077|verify|11.000001000|11.000001000|
|canon|51.966497957|51.966497958|wrapper|53.712288000|53.712288000|
|sm|62.201029410|62.201029410|exp_run|77.186437471|77.186437472|
|claim|75.827986386|75.827986387|gate_K|7194244577235879602|0.999998|

FIX-U (cond. on exploratory premises): LA `<=1.80337e-9` + split `<=2.30735e-14` + meter `t_run=2^{112}` `<=3.31197e-11` + MR `<=1.73473e-18` + group/boot/SM `<=3.57900e-62` + descent/storage/num `0.0` `=>` `success>=0.99999999>=0.999998` (`DP=0.999998`). Gate `K=7,194,244,577,235,879,602`; `E[W]<=1+(K/2^{64})*2^{77.186437472}<=2^{75.827986387}` u.

## 6. Declared Exploratory Heuristics & Ablation (`part="ablation"`)

- **H1/H2:** `rho_dB` + alpha (`-0.995,-0.946`), `{2,3,7,19}` CRT, `ExactScore2D`, `E_{12} cap JointVor` (`SE=0.001275`), sectors (`0.711/624/0.711/0.810/42.2`), 4,096-orb HT (`C_LAT_LEAF=5.815`), Chebotarev `0.30/0.080/0.17/0.20`.
- **H3/H-SM/H-R:** Synthetic-incidence `verify_live_filtsim_z6` (`W=12, W_ROW=48.5, TEXC_REL=7.0e-7, AI=0.765, w_mid_prod===0.000000`, wheel `<=1.50e-7`, 5 scales `2^{24}..2^{28}`, caps `1.25e-6/1.25e-6/3.80e-7/9.50/1.00`, zero Schur); Thms 1–4 prove `main_matrix<=1.80337e-9` from `H-R`.
- **H5/H-ECM/H-EB0..3 (`ADAPTIVE.md` §1):** Declared `exploratory-v1` conditional heuristic `P(M=0|slot reached)<=max(0.001,(1+0.5*mu)^{-1})` (`mu_min>=2007.87>=2000, p0_max<=0.0010, Phi_tree<=0.361985`, Boole zero-independence + fresh-`e` renewal/Wald); 198-slot actual `MONIC_M1` `u=-3` diagnostic (`f_sel 42.17, f_d2 52.89, g_sel 20.0, 0/198` zeros vs `13.03` Boole sum, `pgf_ok=True`), 12D LLL (`orth_defect_12th_max=1.2917<2.0`) & §2 diagnostics. `D2=2` (`At4===At`, `0.7924<=2.0`); `H-SEP>=0.60`; `BA=2` (`F-3se>=1.0046, nl-3se>=1.0086, boot_mini>=0.5431, boot_evidence ea=0.6114>=0.50`); pairs `<=2^{30}`; `3-SE` MC.
- **H-PT:** `kernels_pt.s` (`6/27/38`), `PT_ROWS=1.012, CANDS=1.041, EXTRA=0.006, PT_FB_EXC=0.046, c_lat_use=5.861`. Ablation (`part="ablation"`, `ok=True`): every switch strictly lowers claim.
