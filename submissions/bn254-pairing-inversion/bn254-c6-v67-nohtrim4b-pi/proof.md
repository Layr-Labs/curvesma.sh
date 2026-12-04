# bn254-pairing-inversion (v67-nohtrim4): `E[W] <= 2^78.610822292` u

Track `bn254-pairing-inversion`. Input `z` uniform in `G_T` (`g=e(P_0,Q_0)`, prime `r`); recover `x in [0,r-1]` via (6,2) STNFS, output `(P_0,[x]Q_0) in G_1 x G_2` (`<=5,422,256` Ir `<<2^{11.761903}` u in `output`, optimal Ate `e(P_0,[x]Q_0)==z` `<=40,297,005` Ir `<2^{11.000001}` u in `verify`, `wrapper<=2^{53.712288}` u). Unit: `C=20,000` scalar AArch64 integer ops (`armv8.7-a+ls64`, `simd=0`, `1`-Ir `STADDB/LDADD/LD64B/ST64B`, no NEON/SVE/DC ZVA/fp64/C/`x18`, `p_num=0`). Self-contained (`audit_bn_cm.py`, `37/37` + 11 parts; `bn254-c6-v67-nohtrim4b-pi`, `2^{78.610822292}`). No prior verdict or score is a premise.

## 1. Tower, Algebra & Hensel-CRT SM

BN254: `u=4965661367192848881`, `p=36u^4+36u^3+24u^2+6u+1`, `r=36u^4+36u^3+18u^2+6u+1` (`6|r-1, ord_r(p)=12, gcd(r,p^6-1)=1`), `chi_setup<=2^{65.712288}` u. `C_6` `h=y^6-2y^5+y^4+2y^3-4y+3`, `w=-y^5+y^4-y^2-2y`, `tau=Frob^{10}`. `MONIC_M1`: `f_{M1}(x)=x^8+(8+5w)x^6+(30+6w)x^4+(-4-7w)x^2+(-5-2w)` (deg 48, `r_2=24`, `[2,2,2,2]` mod `r`, `eps_f=r^2-1, norm_f_const=729`), `g_{M1}(a,b)=((u+1)w+2)a^2+b^2` (deg 12, `r_2=6`, `[1,1]` mod `r`, `eps_g=r-1`).
- **Hensel-Split CRT SM (`sm_hensel_crt_r2_ok=True`):** 6 linear roots of `h(y)` mod `r^2`; each `f(x,y_i)=F_4(x^2)` lifts into 4 monic quadratics `x^2+-a_{ij}x+b_{ij}` mod `r^2` (24 quadratic `f` + 12 linear `g`, bit-for-bit matched vs deg-8 exp mod `f(x,y_0)`), billed `SM_HENSEL_CRT_IR=80,000,000` Ir/rel -> **`sm<=2^{65.403674895}` u**.

## 2. Stage-1/2: C47, `{2,3,7,19}` Jensen, `64x256 KiB` `EMIT8` + `b4->b3`, Ellipsoid-DP & `NTT2`

- `E_{12,trunc} cap JointVor` (2M HNF): `log2_V=90.797466<=90.9000`, `(B_f,B_g)=(2^{63.50},2^{63.50})`, `P_min=19, sl=94.0, U'=2^{56.488985}`, `exc=0.120` (`SE=0.001244`), `R_a=449.07, R_{b,GA}=596.44, sup log2|N_f|=405.55<448, sup log2|N_g|=473.09<=512`.
- **Exact `{2,3,7,19}` Passive Jensen (`get_exact_23719_classes`):** Exact `Fraction` convolution of `{2,3,7,19}` (zero flooring, tail `<1e-5` -> `(0,0)`), excluding `{2,3,7,19}` from `Retention` (`excl=(7,19)`). `ExactScore2D` (`scale=1/3, u8_max=173<=255`): `r_g=0.991346, sf=1.9374e-6, s0=2.7287e-7`.
- **B1 `[19,43.50)`:** `N_sc=52,318,164,377,909, P_B1_SPLIT=32.0, P_cut=37.0, P_lat=43.50`; B1a `0.711/624`, B1b `0.810/42.2`, B1c `2.3975/7.3696`, `83,974,228<=2^{30}` shards (`lists<=2^{74.234711}`, `canon<=2^{55.154746}`, `misc<=2^{69.550549}`).
- **B2 `[43.50,63.50]` (`lat_b2=3.3315, lat_lll=0.1892, C_LAT_LEAF=5.760`):** `R_A_MAX=465, 64x256 KiB EMIT8` (`E_0<=2^{63.785963}` B, `emit8_lazy_flush_ls64<=1.75`), `EMIT9<=1.268`, `b4->b3` (`FP_CL[2]=70, PT_OLD_HAND=39, b43_inc_ok=True`). Bareiss LLL (`KAPPA=0.71`): `<=2^{30.83}`. Ellipsoid-DP (Lemma E `p<=2^{64}, 448.0<=R_a, I=9,216`): `exact_nodes<=17,722, fp_above<=20,101, 165,315,951<=2^{27.31}=C_LAT_EXC`; `PT_BUILD_IR=2^{30.80}`. `ht_pool.b85` (`4,096` orbs, `80.1% EMIT8`): `R=5.6108+-0.0199, pooled_bound<=5.7539<=5.760` (16/16 seeds, `0` errs, `0/4,096` fb at `0.50%`, `PT_FB_EXC=0.040>=0.03821`).
- **Scan/SRT/NTT2:** `C_SCAN_G8=773/4096` (`scan_zero=0.2217`), S1 `14,327<=15,000`, S2 `L_g=8` (`497,392` B, `34,223<=34,250`), `L_f=51` `F_0` (`<=2^{63.8689}` B, Hybrid NTT + `NTT2`) -> `cof=0.5873`, `5.5664` Ir/cell (`collection<=2^{78.986490898}`).

## 3. Stage-3 (`H3` Surplus-Trimming, No Post-Merge `L-LA`, Zero Schur) & Stage-4 `12D-2G` Boot

- **Stage-3:** DZ `exc_crit=0.078598<0.120` (`surplus_u=0.0001282>10*TEXC_REL`). Executes 3-step `verify_live_filtsim_z6` pipeline (billed in `misc` at `2^{u+30.4}` Ir): **(a)** exact singleton purge, **(b)** standard CADO-NFS heaviest-row **pre-merge surplus-trimming** (`while rows-cols>texc`, `TEXC_REL=6.0e-6`, reducing post-purge surplus `0.0001282 U'` to `<=6.0e-6 U'`, + re-purge), **(c)** `_dc`-guarded merge (`W=22, W_ROW=22.5`), 9-scale `2^{20}..2^{28}` (`42/42` zero-loss, monotone). **`LLA_ON=False` disables ONLY post-merge `L-LA` trimming** and applies **zero `L_rec` Schur complement**: ALL `R=N_sw<=7.20e-6 U'<=2^{39.4055}` rows & `N_cols<=R` cols of `M_sw` directly enter `A=[M_sw|S_sw]` and `G=D_R A^T D_L A` (`RANK-BRIDGE.md` Thms 1–4, `bw=(24,4)`, dense 64b `X,Z` `C_X=48`, CSR `M_sw` + CSC `M_sw^T`, `pm_horner_e2e_ok=True`, `la<=2^{77.696042}, gen<=2^{60.379563}, mem_1own<=2^{59.1463}` B, `main_matrix<=7.89445e-8`), `split<=2^{70.315542}`.
- **Stage-4 (`12D-2G`):** Exact-integer 12D `g`-side Bareiss LLL (`FIX_LLL=960,960,331,872` Ir, `boot_dp_fix_ir=970,909,221,024` Ir, `ALPHA_G=-0.946`, `BA=2.0, D2=2.0`, `p0_floor=0.001, mu_min>=1001.12, p0_max<=0.001994`) + 4-op `EMIT8` `desc_sieve_hit` (`5.467<=5.60`) + Bareiss `PAIR_SETUP` (`24,237,444<=2^{24.54}`) + non-overlapping `[30.0,54.4) U [54.4,59.0)` `BP(544)/_Eb` (Step-B `2^{59}` once/win) + 64-node DP `plan59` (`R_bot=74, DESCBK` 6/6, `boot=[185,80,12,1], ea=[3,1220], b_mid=132.5, tau2=740.0, x_EA=62.9375, 246` targets, `KNAP-2G`: `Phi_tree<=0.549061<=0.55, E[runs/log]<=2.217595<=2.50, two_logs<=2^{78.059355063}`, `BA=4->2^{78.705579}`, `4x` surv `->2^{78.618079}`).

## 4. 16-Row Ledger, FIX-U, Heuristics & Ablation

|Row|Comp.|Decl.|Row|Comp.|Decl.|
|---|---:|---:|---|---:|---:|
|collection|78.986490898|78.986490898|misc|69.550548142|69.550548143|
|chi_setup|65.712288|65.712288|fb|67.480125643|67.480125643|
|la|77.696041657|77.696041658|split|70.315541626|70.315541626|
|gen|60.379562267|60.379562268|gtree|61.458740291|61.458740291|
|lists|74.234710610|74.234710611|cert|50.000001|50.000001|
|two_logs|78.059355062|78.059355063|verify|11.000001|11.000001|
|canon|55.154745117|55.154745118|wrapper|53.712288|53.712288|
|sm|65.403674894|65.403674895|output|11.761902223|11.761902224|
|exp_run|79.969273376|79.969273377|claim|78.610822290|78.610822292|

FIX-U (conditional on exploratory premises): normal-eq LA `<=7.89445e-8` + split `<=2.82962e-13` + meter `t_run=2^{112}` `<=2.27925e-10` + MR `<=1.73473e-18` + group/boot/SM `<=5.90051e-62` `=>` `success>=0.99999992>=0.999998`. Gate `K=7,194,244,577,235,879,602`; `E[W]<=1+(K/2^{64})*2^{79.969273377}<=2^{78.610822292}` u.
- **Heuristics:** `H1/H2` (`rho_dB`, alpha `-0.995/-0.946`, `{2,3,7,19}` CRT `excl=(7,19)`, `ExactScore2D`, `E_{12} cap JointVor`, HT `5.760`, Chebotarev); `H3` (3-step `TEXC_REL=6.0e-6` surplus-trimmed `M_sw`, `LLA_ON=False`, zero post-merge row deletion, zero Schur); `H-SM/H-R` (on surplus-trimmed post-merge `A=[M_sw|S_sw]`, Thms 1–4); `H5/H-ECM/H-EB0-2G..3` (`P(M=0|slot)<=max(0.001,(1+0.5*mu)^{-1})`, `mu_min>=1001.12, Phi_tree<=0.549061`, `MONIC_M1` `0/18`, `D2=2, BA=2, ALPHA_G=-0.946`, `boot_evidence` `u=-3 g2=0.7333, u=5 g2=0.6546`, `boot_mini` CI95 `>=0.5732`); `H-PT` (`6/27/38, PT_FB_EXC=0.040, c_lat_use=5.800`).
- **Ablation (`all_on=78.610822290`, `each_switch_lowers=True`):** `v61=79.735616997, v60=79.884733659, v59=80.326859501, v58=79.095765527, v55=80.891428219, v54=78.656106623, v53=81.459790782, v52=81.653487220, v51=81.659982210, v50=78.919223531, RPN=78.836210057, SEC=78.650551670, LS64=78.790084740, E7=78.770871426, PT=78.921435414`.
