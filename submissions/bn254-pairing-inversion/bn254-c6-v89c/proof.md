# bn254-pairing-inversion: Scaled-Gram Bareiss LLL, Pinned-L3 PT, 2-Stage `f`-SRT & Pure `k=1` Descent (`<=2^{75.882412145}` u)

Track `bn254-pairing-inversion`. Input: uniform `z in G_T` (`g=e(P_0,Q_0)`, prime order `r`); recover `x in [0,r-1]` (`g^x=z`) via (6,2) STNFS, output `(P_0,[x]Q_0)` (`<=5,422,256` Ir `<2^{11.761903}` u in `output`, Ate `<=40,297,005` Ir `<2^{11.000001}` u in `verify`, `KERNELS.md` §3). Unit: `C=20,000` scalar AArch64 int insns (`armv8.7-a+ls64, simd=0`; 1-Ir `FEAT_LSE`/`FEAT_LS64`, no SIMD/fp64/TABM/`x18`; `STORAGE.md`, `p_num=0`). Self-contained (`45/45` default + follow-ups). No prior verdict/score is a premise.

## 1. Tower, `{2,3,7,19}` Jensen & CRT SM

BN254: `u=4965661367192848881`, `p=36u^4+36u^3+24u^2+6u+1`, `r=36u^4+36u^3+18u^2+6u+1` (`6|r-1, ord_r(p)=12`). `K_h=Q[y]/(h)` (`h=y^6-2y^5+y^4+2y^3-4y+3, disc=-184,832, ZK_NUM/3, Aut=<sigma>~=C_3, w=-y^5+y^4-y^2-2y, C_6`). `MONIC_M1`: `f_{M1}(x)=x^8+(8+5w)x^6+(30+6w)x^4+(-4-7w)x^2+(-5-2w)`, `g_{M1}=((u+1)w+2)a^2+b^2`. Verified: `verify_tower_algebra_and_crt` (`NTT3_R3_51/R5_51/R3_54`), `verify_exhaustive_fd` (`min_lo=+0.449890, eps_G_hi=2.588e-5, max_order_dedekind_ok=unit_index1_proved=True, reg=2.374`), `stor_bound.py`. `{2,3,7,19}` Jensen: `2,979` classes (`trunc_f=8.00153<=8.03358, trunc_g=5.37781<=5.41069`). CRT SM (`verify_crt_sm_r2`): `Bv(508)=1,685` -> **`sm<=2^{66.703928964}` u**.

## 2. Stage-1/2: C47 Sieve, Bareiss LLL, Pinned-L3 PT, 2-Stage `f`-SRT & `canon`

- `E_{12,trunc} cap JointVor` (2M-active HNF pool, `log2_V<=88.089203, B_f=B_g=2^{65.0}, P_min=19, sl=88, U'=2^{57.954497}`, target `0.0320*U', R_a=384.04, R_{b,GA}=510.07, nf_rel=364.25, ng_rel=459.99, V_b<=2^{47.8244}, N_a<=2^{43.7828}, sup|N_f|<=394.72<448, sup|N_g|<=470.38<512`; `b_init`: `u8_thr_max=127, wp_errs=0`).
- **C47 (`N_sc=26,140,998,331,717, N_L=2^{27}, P_lat=41, P_top=65.0`):** Band-1 `[2^{19},2^{41})` (`rep_lo<=1.0619, 256x b1_apply=1.251, lists_node_max<=2^{59.6421}` B, `C_LIST_B1=6.33`) -> **`lists<=2^{71.680432854}` u**. Band-2 `[2^{41},2^{65.0}]` (`lat_b2<=4.6021, lat_lll<=0.2970, C_LAT_LEAF=6.505`): unified `BC=(391,364,341,260,260,260)` & `BD=(520,484,452,345,345,345)`; 64 shells share one `512 KiB` (`65,527`-slot) node (`E_0<=2^{63.9186}` B, `P_APPLY_ACTIVE=1.0, C_LAT_APPLY=1.268>=1.267116` in `lat_apply_e2e`); `fd_bounds.py` proves `det_2=813,515,789,252,000,000` & Sylvester `>=0.99690` for `G_tilde=round(G_6/768), w=(30,17)` -> 7-stage Bareiss LLL (`208`-Ir swap) + exact `G_6` SR (`2,803,634` Ir) -> `P_eff>=7177/10000, lemma_e min=+0.297>0, C_LAT_LLL=2^{27.49}>=187.88M, C_LAT_EXC=2^{27.02}>=135.31M`; emulated PT (`CW=26,PB=30,CW3=24,EB=28, DELTA=1/50, 2.00%, PRICE_HAND=32, FP_CL[3]=77`): `PT_BUILD_IR=2^{25.25}>=36.57M` (`0` dev, `38/38+11/11`); 4,096-orb `ht_pool.b94` (`cap=21,843, 0` errs/16 seeds, `ht_run=5` `6.4673`, max `6.4965<=6.505`, `0/4,096` fail `2.00%`, `O=220` -> `PT_FB_EXC=0.072`).
- **Scan, 2-Stage `f`-SRT (`P1=56.0, T=256.0`) & `canon`:** `scan_zero<=0.2244`, `g`-SRT `L_g=8`; Stage-1 `f`-SRT (`L=45, <=2^{58.0435}` B) -> Stage-2 (`L=51, <=2^{63.6347}` B, `verify_chunked_barrett_exact` 32/32); `get_fsrt2_exact` (`i*st<=m, max_rho_err=7.8e-5`) -> `cof<=0.8866`, total `<=7.0718` -> **`collection<=2^{76.623558997}` u**, **`canon<=2^{51.260869424}` u**.

## 3. Stage-3 (`H3`, `bw=(384,24)`) & Stage-4 Pure `k=1` Descent

- **Stage-3:** 9-scale `2^{20}..2^{28}` `W=14` `H3` ladder (`(65.0,65.0), exc=0.0320, TEXC_REL=2.0e-6`, **50/50** zero-loss, `min_ncols_28=78>=50, max N_sw_U_28=2.3320e-6<2.70e-6, max k5_exp_28=9.4637<10.80, tab_r<=0.733<0.80, w_mid_prod=0.852683<1.0, c_M/U'<=3.80e-7`; `u17/u18` monotonicity-only). Gram `M_gram=M_prod^T D_alpha M_prod` (`RANK-BRIDGE.md` §1; `bw=(384,24)`, 24-vec `LD64B` `5.8917<=5.90=C_UNIT_5`, `c_tail_z6=364, _seg_mont4_cios=162<=167`) -> **`gen<=2^{65.964692015}`**, **`la<=2^{71.980188200}`**, `mem_1own<=2^{59.4181}` B, **`split<=2^{69.835743592}`** (`2^{48}`-rel, `ram_log2=62.70<64.0`).
- **Stage-4 (`ADAPTIVE.md`):** Pure `k=1` Boole: 248-row `plan59` + `2` `R=72` bottom nodes (`250` nodes, `p0_floor=0.001, mu_min>=504.33, p0_max<=0.003950, G_HI_ONE_ON=True`, `SIEVE_HIT=6.58`, `PAIR_SETUP=9.25M`, `FIX_LLL=41B`, 3-gate boot `[174,87,13,1], ea=[2,1340], BOOT_KM1=23, BOOT_TAU15=1075, KNAP-3G`) -> **`two_logs<=2^{75.434117930}` u** (`Phi_tree<=0.495567, E[runs/log]<=1.982423, boot_prob>=5.8770e-15`).

## 4. 16-Row Ledger, FIX-U & Gate

|Row|Comp.|Decl.|Row|Comp.|Decl.|
|---|---:|---:|---|---:|---:|
|collection|76.623558997|76.623558997|misc|69.428946576|69.428946577|
|chi_setup|65.712288000|65.712288000|fb|68.946442516|68.946442517|
|la|71.980188199|71.980188200|split|69.835743591|69.835743592|
|gen|65.964692014|65.964692015|gtree|63.013327274|63.013327274|
|lists|71.680432854|71.680432854|cert|50.000001000|50.000001000|
|two_logs|75.434117929|75.434117930|verify|11.000001000|11.000001000|
|canon|51.260869423|51.260869424|wrapper|53.712288000|53.712288000|
|sm|66.703928964|66.703928964|output|11.761902223|11.761902224|
|exp_run|77.240863229|77.240863230|E[W] claim|75.882412144|75.882412145|

FIX-U: `2.8766e-8` (CB+SZ) + `3.9781e-10` (repeat) + `3.4392e-11` (`t_run=2^{112}`) + `2.0291e-13` (split) + `1.7348e-18` (MR) + `3.0822e-62` (grp/SM) `=>` `success>=0.99999997>=0.999998`. `K=7,194,244,577,235,879,602` (`K/2^{64}*0.999998>=0.39`); **`E[W]<=1+(K/2^{64})*2^{77.240863230}<=2^{75.882412145}` u**.

## 5. Declared Exploratory-v1 Heuristics & Sensitivity

- **H1/H2/H3/H-SM/H-R/H-X:** `rho_dB`, Murphy (`-0.995/-0.946`), `{2,3,7,19}` CRT, `ExactScore2D`, 2-stage `f`-SRT, uniform `JointVor` (`SE=0.001204`), 12D B2 HT (`C_LAT_LEAF=6.505, C_LAT_APPLY=1.268`), `KH=0.08/0.16/0.20`; 9-scale `H3` caps `2.70e-6/2.70e-6/10.80/0.80` & `c_M/U'<=3.80e-7`; trivial `Cl[r]`, `H-R`, BW `H-X` (`FIX-U<=2.8766e-8`).
- **H5/H5-W/H5-C/H-ECM/H-SEP/H-EB0..3G/H-PT (`ADAPTIVE.md` §1, `KERNELS.md` §4):** Pure `k=1` Boole (`p0_floor=0.001`; `H5` heuristic scaling bridge via `{M_raw=0}==={M_unit=0}` & `F_eff=m_u*F_unit/(E[M_raw]/mu_mod)<=2.0` -> Cauchy-Schwarz `(1+0.5*mu)^{-1}`; live Cholesky-guided full-ball uniform `fano=0.889` & reach-weighted first-usable-relation `max_reached_fano=0.791`, `0/35` zeros, `non_unit_dups=0`), `2.0*psurv512_hi`, `G===1.0` on `[54.4,59.0]`, 1-rung T2 ECM (`SEPARATION>=0.60`), 3-gate boot (`KNAP-3G`; `H-EB1/H-EB2` smoothness heuristics w/ `BA=2.0, 2^{30}` pair allowance `C_a=7.7027e-5`; `H-EB3` `+-3SE` = MC error only), `kernels_pt.s` (`PT_FB_EXC=0.072, PT_BUILD_IR=2^{25.25}`).
- **Sensitivity:** `plain_dickman=75.776936, lat_b2+10=76.600510, srt_030=75.884813, flat_arena=75.933628, dB_tight=75.869219, BA=4.0=75.938602, 4x-surv=76.000510, Phi=0.60=75.986248, F=3.0=76.229479` (`mu_x1p70_scenario`: `F=3.0->75.864000, F=5.0->76.195457`).
- **Verification:** `audit_bn_cm.py` (`45/45` default + `7/7` diagnostics + `pt` + `kernels` + `boot_evidence` + `descbk`) PASS; `clang -arch arm64 -march=armv8.7-a+ls64 -mgeneral-regs-only -Wall -Wextra -Werror -c` `0/0`.
