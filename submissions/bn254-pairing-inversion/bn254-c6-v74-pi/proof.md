# bn254-pairing-inversion (v74): `(63.75,63.75)` `exc=0.075` `W=48`, 4-Limb `mont4` LA, 198-Slot `u=-3` `H5` & Polished 4-Stage `48D O_48` Boot: E[W] <= 2^77.083749699 u

Track `bn254-pairing-inversion`. Uniform `z in G_T` (`g=e(P_0,Q_0)`, prime `r`): (6,2) STNFS -> `(P_0,[x]Q_0)` (`<=5,422,256` Ir `<=2^{11.761902224}` u, `output`), Ate `e(P_0,[x]Q_0)==z` (`<=40.30M` Ir `<2^{11.000001}` u, `verify`; `wrapper<=2^{53.712288}`). Unit `C=20,000` scalar ARMv8.7-A `+ls64` (`-mgeneral-regs-only, simd=0`, `1`-Ir `STADDB/LDADD/LD64B/ST64B`, no NEON/SVE/DC ZVA/fp64/C/`x18`, `p_num=0`). `audit_bn_cm.py` (`38/38`+13 follow-up parts; `bn254-c6-v74-pi`). No prior verdict or score is a premise.

## 1. Tower & SM

BN254: `u=4965661367192848881`, `p=36u^4+36u^3+24u^2+6u+1`, `r=36u^4+36u^3+18u^2+6u+1` (`6|r-1, ord_r(p)=12, gcd(r,p^6-1)=1`). CZ `<=2^{30}` Ir (`chi_setup<=2^{65.712288}`). `C_6` `K_h=Q[y]/(h)` (`h=y^6-2y^5+y^4+2y^3-4y+3`), `w=-y^5+y^4-y^2-2y` (`norm_w=216, sigma(w)==w`), `tau=Frob^{10}`. `MONIC_M1`: `f_{M1}(x)=x^8+(8+5w)x^6+(30+6w)x^4+(-4-7w)x^2+(-5-2w)` (`deg 48, [2,2,2,2]` mod `r`, `eps_f=r^2-1`), `g_{M1}(a,b)=((u+1)w+2)a^2+b^2` (`deg 12, [1,1]` mod `r`, `eps_g=r-1`). Hensel-CRT SM: `80M` Ir/rel -> `sm<=2^{64.969774401}` u. Live: `verify_tower_algebra_and_crt`, `verify_exhaustive_fd` (`min_lo=+0.449890, unit_index1_proved=True, stor_bound.py`).

## 2. Stage-1/2: C47, Jensen, `EMIT8` & Hybrid `NTT3`/`NTT2`

- `E_{12,trunc} cap JointVor` (2M HNF): `log2_V=89.782073<=89.79`, `(B_f,B_g)=(2^{63.75},2^{63.75})`, `P_min=19, sl=94.5, U'=2^{56.733180}`, target `0.075*U'`, `+0.005` b `>4.05*SE` (`SE=0.001234`), `R_a=423.49, R_{b,GA}=562.47, sup log2|N_f|=401.49<448, sup log2|N_g|=472.07<=512`. `{2,3,7,19}` Jensen+`ExactScore2D` (`scale=1/3, u8_max=173<=255`).
- **C47 (`N_sc=52,318,164,377,909, P_cut=36.0, P_lat=42.50`):** B1 `[2^{19},2^{42.50})` (`1.250977<=1.251=C_HIT_LO, rep_lo=1.1101, occ_sb=hi_ap=0`), B1c (`2.4955<=2.50, 7.3696<=7.37`), `28,924,449<=2^{30}` shards (`lists<=2^{72.785032}, canon<=2^{54.720618}, misc<=2^{69.116796}`). B2 `[2^{42.50},2^{63.75}]` (`lat_b2=3.7230, lat_lll=0.4251, C_LAT_LEAF=5.985`): 64x`256 KiB` `EMIT8` (`E_0<=2^{63.785963}` B, `emit8_lazy_flush_ls64<=1.75`, `e8_orbit_flush_ir` exp. denom at `2^{89.78}<=2^{89.782073}`), `EMIT9<=1.268`, `b4->b3` (`70/39`), Sturm LLL (`<=2^{30.83}`), Ellipsoid-DP (`<=2^{27.31}`), `PT_BUILD<=2^{30.60}`, conservative `Ra_sim=423.0<=423.49` (smaller `R_a` yields fewer leaves/orbit -> higher amortized ops/leaf) `ht_pool.b94` (`4,096` orbs, `pooled_R=5.8245+-0.0239`, `pooled_bound=5.9772<=5.985` at `ht_run=5` [`max=5.9815<=5.985` over 16 runs; `per_run in [5.570,5.988]`], `0/4,096` fb, `PT_FB_EXC=0.062>=0.06153` [`O=202`, `5` ev], `PT_ROWS=1.012, CANDS=1.041, EXTRA=0.006`).
- **Scan/SRT/NTT:** `773/4096, 0.375, SCAN_OV=1.02>=1.0179` (`scan_zero=0.2153`); S1 `14,327<=14,330`, S2 `L_g=8` (`34,223<=34,250`), `L_f=51` `F_0<=2^{63.8962}` B, Hybrid `NTT3` (`<=2^{55}`)+Karatsuba+`NTT2` -> `cof=0.7054`, **`6.1785` Ir/cell** (`collection<=2^{78.121605906}`).

## 3. Stage-3 Zero-`w_mid` (`htot=1.0`) `H3` (`W=48`) & 4-Limb `mont4` LA

DZ `exc_crit<=0.050001<0.075` (`surplus_u=6.1636e-5>24.6*TEXC_REL`). Stage-3 (`2^{u+30.4}` Ir): purge, trim (`TEXC_REL=2.5e-6`), `_dc`-merge (`W=48, W_ROW=48.5, AE=24`). `H3`: `verify_live_filtsim_z6` (`w_mid===0.0, htot===1.0`, `2^{24}..2^{28}`, `22/22` zero-loss, strict monotone, `min_ncols_27=116, min_ncols_28=205`, `u=28` below `3.95e-6/3.40e-6/1.08e-6/8.10/1.00`), `trim_pair` (`N_sw>ncols`), `k5<=7.660<8.10`, wheel `3.8435e-8<=3.90e-8`. Zero Schur (`LLA_ON=False`): `A=[M_sw|S_sw]` (`R<=2^{38.7835}, N_cols<=2^{36.9639}, D=N_cols+5`) in `G=D_R A^T D_L A` (`RANK-BRIDGE.md` Thms 1–4, `bw=(64,8)`). 4-limb `kernels_v58.s` (`167/558/541 [dense 1,266]/24.0`)+`z6_spmv_ls64_2vec` (`5.5058<=5.51`, tail `470.26<=471.0`) -> `la<=2^{73.577079715}, gen<=2^{61.013247710}, mem_1own<=2^{59.1324}` B, LA fail `<=1.45322e-8`, `split<=2^{70.026769}`.

## 4. Stage-4: 64b `_desc_bound_q2_line8`, Polished 4-Stage `48D O_48` Boot (`77B`) & `plan59`

Pure-int `48D O_48 L^2` (caps `(26000,220000,52000)`, limbs `[6,10,10,7,5]`, `0/256` cap hits, `76,860,773,573<=77e9=FIX_LLL`, billed `86,948,889,152`, `ALPHA_F_BOOT=3.05`), `Fraction` Rouché+Bareiss `48/48` PD (`min_piv>=85.42`)+AM-GM (`+79`b CRT). `3/4` Bareiss `PAIR_SETUP=24,237,444`, `SIEVE_HIT=5.47` (`4+1.257+0.21=5.467`). 64b `_desc_bound_q2_line8` (`plan59`: `0<=Q<=27,378<<2^{63}`; gen `1<=A<=2^{45},|B|<=2^{53},0<=C<=2^{62},|x|<=117,Q>=0=>0<=Q<2^{63}<2^{64}`; `ops+4<=4.5L+30`, ov `29.5`, `BOUND_KEEP===1.0`)+`theta_3^{11}/theta_3^{12}` (`min=0.7087>=0.70`) -> `bound_cell_ir(R)=4.5+30/(0.70*R)`. Polished 4-stage knapsack (`boot=[170,78,11,1], ea=[2,1090], BOOT_KM=52/720, 57/600, 70/320, At4===At3===At2===At, knap_4gate=True`)+`BA=2, D2=2, p0_floor=0.001` (`mu_min>=2122.29>=2000, p0_max<=0.0010`), `DESCBK` 6/6, `plan59` (`R_bot=74, 223` targets), DF `<=2^{58.8413}` B: **`Phi_tree<=0.389376<<0.48, E[runs/log]<=1.637669<=1.64, two_logs<=2^{75.603636997}`**.

## 5. 16-Row Ledger, FIX-U & Gate

|Row|Comp.|Decl.|Row|Comp.|Decl.|
|---|---:|---:|---|---:|---:|
|collection|78.121605905|78.121605906|misc|69.116795137|69.116795137|
|chi_setup|65.712288000|65.712288000|fb|67.724456893|67.724456893|
|la|73.577079714|73.577079715|split|70.026768152|70.026768153|
|gen|61.013247710|61.013247710|gtree|61.708740291|61.708740291|
|lists|72.785031454|72.785031455|cert|50.000001000|50.000001000|
|two_logs|75.603636996|75.603636997|verify|11.000001000|11.000001000|
|canon|54.720617237|54.720617237|wrapper|53.712288000|53.712288000|
|sm|64.969774400|64.969774401|output|11.761902223|11.761902224|
|exp_run|78.442200783|78.442200784|claim|77.083749697|77.083749699|

FIX-U: LA `<=1.45322e-8`+split `<=2.31632e-13`+meter `<=7.90854e-11`+MR `<=1.73473e-18`+grp/boot/SM `<=3.68076e-62`+desc/stor/num `0.0` `=>` `success>=0.99999998>=0.999998=DP`. Gate `K=ceil(0.39*2^{64}/0.999998)=7,194,244,577,235,879,602`; `E[W]<=1+(K/2^{64})*2^{78.442200784}<=2^{77.083749699}` u.

## 6. Heuristics & Ablation

- **H1/H2/H-PT:** `rho_dB`+alpha (`-0.995,-0.946`), `{2,3,7,19}` CRT, `ExactScore2D`, `E_{12} cap JointVor` (`SE=0.001234`), sectors (`0.711/624/0.711/0.810/42.2`), 4,096-orb HT (`C_LAT_LEAF=5.985`), Chebotarev `0.30/0.080/0.17/0.20`, `kernels_pt.s` (`6/27/38`), `PT_ROWS=1.012, CANDS=1.041, EXTRA=0.006, PT_FB_EXC=0.062, c_lat_use=6.047`.
- **H3/H-SM/H-R:** `verify_live_filtsim_z6` (`w_mid===0.0, htot===1.0`, `W=48, W_ROW=48.5, TEXC_REL=2.5e-6`, wheel `<=3.90e-8`, `2^{24}..2^{28}`, caps `3.95e-6/3.40e-6/1.08e-6/8.10/1.00`, zero Schur); Thms 1–4 prove `main_matrix<=1.45322e-8` from `H-R`.
- **H5/H5-W/H5-C/H-ECM/H-EB0..3 (`ADAPTIVE.md` §1):** Exploratory-v1 `P(M=0|reached)<=max(0.001,(1+0.5*mu)^{-1})` (`mu_min>=2122.29>=2000, p0_max<=0.0010, Phi_tree<=0.389376`, Boole+Wald); 12D LLL (`1.2917<2.0, 0/24`)+`7/7` §2 diagnostics (`u=5` `0/18`, `0/100` Fano `<=1.318`; `u=-3` `verify_monic_m1_himean_u3` `0/198` vs `13.03`, `f_sel=42.17, f_d2=52.89, g_sel=20.00, pgf_ok=True`; `0/224`, `min>=2.27x`). `D2=2` (`At4===At`, `0.7924<=2.0`); `H-SEP>=0.60`; `BA=2` (`F-3se>=1.0047, nl-3se>=1.0086, boot_mini>=0.5431, ea=0.6114>=0.50`); pairs `<=2^{30}`; `3-SE` MC.
- **Ablation (15/15, `all_on=77.083749697`):** `v61=79.4693, v60=79.6354, v59=80.2320, v58=77.7763, v55=80.8634, v54=77.2941, v53=81.4614, v52=81.6488, v51=81.6498, v50=77.5701, C47=77.3777, SEC=77.1363, LS64=77.2695, EM7=77.2995, PT=77.5013`.
