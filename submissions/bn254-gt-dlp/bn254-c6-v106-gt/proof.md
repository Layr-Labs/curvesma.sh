# bn254-gt-dlp (bn254-c6-v106-gt): `(66.50, 66.50)` FB, `exc=0.02280`, `W=19`, 2-Tier PT, 2-Stage `F_0`, 8-Stage Bareiss `99/100` EmpBern Band-2, 6D+6D Descent & 9-Gate Boot (`<= 2^75.565298840` u)

Track `bn254-gt-dlp`. Input: `z` uniform in `G_T` (`g=e(P_0,Q_0)`, prime order `r`); return `x in [0,r-1]` with `g^x=z` via (6,2) STNFS (`verify <= 2^{11.000001000}` u; no pairing preimage computed). Unit: `C=20,000` scalar AArch64 integer instructions (`-march=armv8.7-a+ls64 -mgeneral-regs-only`, `simd=0`; `1`-Ir `FEAT_LSE` `STADDB`/`LDADD` & `FEAT_LS64` `LD64B`/`ST64B` exploratory-v1 ISA assumption; no SIMD/DC ZVA/fp64/TABM/C/routers/`x18`; `p_num=0`). Self-contained (`proof/RANK-BRIDGE/STORAGE/KERNELS/ADAPTIVE.md` + `audit_bn_cm.py`: `48/48` default `<8s`, `<52 KiB` stdout + 14 other parts).

Wave 24 (`bn254-c6-v106-gt`) advances the `(6,2)` `MONIC_M1` STNFS operating point from `(63.5, 63.5), exc=0.0387, W=14` to **`(66.50, 66.50), exc=0.02280, W=19`** (`log2_V=87.659045`, `Ra=374.62`) via seven verified upgrades:
1. **2-Tier Patch-Stencil Geometry (`PT_SPLIT=2^{62}`):** Tier-A `(26,28,24,26)` gate `1.50%` (`PT_BUILD_IR=2^{27.35}`) for `p<2^{62}` and Tier-B `(26,30,24,28)` gate `2.50%` (`PT_BUILD_IR_B=2^{25.00}`) for `p in [2^{62},2^{66.50}]`. Live 4,096-orbit `ht_pool.b85`: `0/4,096` fallbacks (`maxA=1.244%`, `maxB=1.918%`), `0` replay errs/16 seeds, max `pooled_bound=6.3912<=6.405=C_LAT_LEAF` (`C_LAT_EMIT=5.145`), stress gates `119/189` (`0.04940<=0.050=PT_FB_EXC`), `E8_LOG2_V_LO=87.55`, `R_A_MAX=389`.
2. **8-Stage Bareiss `99/100` Band-2 LLL + Maurer-Pontil Empirical Bernstein (`H-EB3-B2`):** Exact integer 8-stage Bareiss `((5,16),(3,8),(1,2),(5,8),(3,4),(7,8),(24,25),(99,100))` runs to completion with zero abort (`P(Abort)===0`, deterministic universal worst-case `Q_wc=951,703,867<=2^{29.85}=C_LAT_LLL_WC`, `EXC_wc=82,529,597<=2^{26.32}=C_LAT_EXC_WC`). Over `N=4,096` i.i.d. uniform Band-2 orbits (`p in [2^{41},2^{66.50}]`), `0/4,096` errors, `0/4,096` exact-level hits, `mean=1,454,706.8, sd=81,472.3, max=1,745,264.9`; Maurer-Pontil (2009) Empirical Bernstein (`delta=10^{-6}`) bounds `E[lll_ir]<=11,857,529.7<=2^{23.55}=C_LAT_LLL` and `E[exc_ir]<=901,506.3<=2^{20.00}=C_LAT_EXC` (live-checked in `verify_band2_empbern_lll_exc`).
3. **2-Stage `f`-Cofactorization (`F2_STAGE_ON`):** Splits `[0, 66.50]` at `F2_B1=62.5` with `F2_KS2=16` chunks (`f_node_L=50`, `F_NODE_SP=8,316,803,598,542,081`, `F_NODE_SP_S2=23,523,472,752,378,516`), keeping `F_0<=2^{63.292365}` B `<2^{64}` B (`cof=1.590119`).
4. **4-Shard Coprime `split_ntt3_parts`:** Partitions `split` cleanly under `2^{64}` B/node (`split<=2^{72.029238037}` u).
5. **`W=19` Canonical 50-Run `2^{22}..2^{30}` H3 Ladder & `bw=(640,32)` Gram BW:** Strictly monotonic across all 9 rungs (`s=30`: `N_sw_max=2.03867e-6<2.35e-6`, `k5_max=10.949<11.50`, `tab_r_max=0.775<1.00`, `NC30=3.912e-8<5.0e-8`, peel `exc_crit=0.019729<0.02280`, `h=0.997978`); `la<=2^{71.760891478}`, `mem_1own<=2^{59.4540}` B.
6. **6D+6D `B_1` Descent Sieving (`DESC_B1_6D6D_ON`, `verify_desc_b1_6d6d`):** Exact 6D+6D split of 12D descent ball (`K=64` slices) reduces descent sieve cost by `-0.1386` bits (`ablation`).
7. **Honest Zero-`0.4` Full-DP Descent (`CT_CUT=47.0`, `1,184` Nodes) & 9-Gate Boot (`BOOT_SG_GATES`, `BA=4.0`):** Exact post-back-substitution omission law `exp(-M*(1-peel_h))` (zero `0.4` attenuation, `G===1.0` on `[54.4,59.0]`), `240` `0.1`-bit bottom leaves on `[47.0,59.0]` (`part_err=0.0`, per-bin `k_bot in {1,2,3}`, staged 1-sided `sl=64`, `tg>e` known-FB leaves) + `944`-row `0.25`-bit `L_top=175` `plan59` (`k_p59 in {1,3,5,7}`, `Phi_tree<=0.194448`, `E[runs/log]<=1.241385`, `p_repeat_loss=1.51e-11`) + 9-gate zero-abort `B[0]`-only boot (`BA=4.0`, `BOOT_ALPHA_G=0.0`, `H-EB2` eliminated) -> `two_logs<=2^{74.820388011}`. No prior verdict is a premise.

## 1. Tower, Exact Algebra, `{2,3,7,19}` Passive Jensen & CRT Schirokauer Maps

BN254: `u=4965661367192848881`, `p=36u^4+36u^3+24u^2+6u+1` (254b), `r=36u^4+36u^3+18u^2+6u+1` (254b, `6|r-1`, `ord_r(p)=12`). Totally complex `C_6` tower `K_h=Q[y]/(h(y))` (`h(y)=y^6-2y^5+y^4+2y^3-4y+3`, `w=-y^5+y^4-y^2-2y`, `norm_w=216`, `sigma(w)==w`, `O_h=ZK_NUM/3`, `disc(O_h)=-184,832`). `MONIC_M1`: `f_{M1}(x)=x^8+(8+5w)x^6+(30+6w)x^4+(-4-7w)x^2+(-5-2w)` (`norm_f_lead=1`, `norm_f_const=729`, `r_2=24`) and `g_{M1}(a,b)=((u+1)w+2)a^2+b^2` (`eta^2=-1/((u+1)w+2)`, `r_2=6`). Verified live in `verify_tower_algebra_and_crt`, `verify_exhaustive_fd`, and `stor_bound.py`.
- **`{2,3,7,19}` Passive Jensen (`ET()`):** Exact `Fraction` convolution -> `2,979` classes (`trunc_f<=8.03358`, `trunc_g<=5.41069`, zero double-counting).
- **CRT Deg-2/1 Schirokauer Map (`verify_crt_sm_r2`):** `24` monic quadratics (`508`b) + `12` linears (`254`b) mod `r^2` (`iso_errs=hom_errs=0`, `DESC.Bv(508)[0]=1,685` Ir) -> **`sm<=2^{67.681139440}` u**.

## 2. Stage-1 & Stage-2: `(66.50,66.50)` C47 Sieve, 2-Tier PT, 8-Stage Bareiss `99/100` EmpBern & 2-Stage `F_0`

- `E_{12,trunc} cap JointVor` on 2M-active HNF `MONIC_M1` pool (`log2_V<=87.659045`, `B_f=B_g=2^{66.50}`, `P_min=19`, `sl=88`, `U'=2^{59.420814}`, `exc=0.02280`, `R_a=374.62<389=R_A_MAX`, `R_{b,GA}=497.55`, `V_b<=2^{47.6091}`, `N_a<=2^{43.5676}`, `N_5<=2^{36.1315}`, `sup|N_f|<=393.0<448`, `sup|N_g|<=469.95<512`).
- **Band-1 `[2^{19},2^{41})` (`rep_lo<=1.052041<=1.15`, `occ_sb=hi_ap=0`):** `N_L=2^{27}`, `256x b1_apply`, `b1c_row=21.15`, `b1_row_sec=4.13`, `lists_node_max<=2^{59.4067}` B, `C_LIST_B1=5.78` -> **`lists<=2^{71.323828945}` u**.
- **Band-2 `[2^{41},2^{66.50}]` (`lat_b2<=4.740288<=4.75`, `lat_lll<=0.162344<=0.85`):** All-64-shell `448 KiB` `EMIT8` (`V_lo=2^{87.55}<V_reg`, `E_0<=2^{63.983130}` B) + `EMIT9` 2-phase distributed spill-list/owner-drain (`1.27150<=1.272` Ir/hit, `verify_dist_handoff` `hooks_used=0`). 2-tier PT (`PT_SPLIT=2^{62}`: Tier-A `(26,28,24,26)` `1.50%`, Tier-B `(26,30,24,28)` `2.50%`): `0/4,096` fallbacks, `PT_BUILD_IR=2^{27.35}`, `PT_BUILD_IR_B=2^{25.00}`, 16-seed max `6.3912<=6.405=C_LAT_LEAF` (`C_LAT_EMIT=5.145`), stress `119/189` `0.04940<=0.050=PT_FB_EXC`. 8-stage Bareiss `99/100` LLL (`Q_wc=951.70M<=2^{29.85}`, `EXC_wc=82.53M<=2^{26.32}`) + Maurer-Pontil Empirical Bernstein (`N=4,096, delta=10^{-6}`): `C_LAT_LLL=2^{23.55}`, `C_LAT_EXC=2^{20.00}`.
- **Scan, 2-Stage `F_0`, `canon` & `log_reconstruct`:** `C_SCAN_ZERO=0.208` (`scan_zero<=0.218107`), `C_SRT_G_LEAF=26,400`, `+ls64` 2-stage signed-Shoup NTT (`26.87`, `2^{55}/2^{56}` Harvey `39.70/44.20`, caps `150/250`), 2-stage `F_0` (`F2_B1=62.5, F2_KS2=16, F_0<=2^{63.292365}` B) -> `cof<=1.590119`, total `<=7.762899<=7.80` Ir/cell -> **`collection<=2^{76.327928437}` u**, **`gtree<=2^{65.075145885}`**, **`fb<=2^{70.413527894}`**, **`canon<=2^{52.237284836}`**, **`log_reconstruct<=2^{48.329775283}`**.

## 3. Stage-3 Filtering (`W=19` H3) & 32-Vec `LD64B` Cauchy-Binet Gram BW LA

Zero-skip 9-scale `2^{22}..2^{30}` `W=19` `H3` ladder at `(66.50,66.50), exc=0.02280, TEXC_REL=3.0e-7` (canonical 50-run seeds, strictly monotonic across all 9 rungs, `N_sw_max=2.03867e-6<2.35e-6`, `k5_max=10.949<11.50`, `tab_r_max=0.775<1.00`, `NC30=3.912e-8<5.0e-8`, peel `exc_crit=0.019729<0.02280`, `h=0.997978`) feeds unmodified `M` (`0` drops) to `M_gram=M_prod^T D_alpha M_prod` (`RANK-BRIDGE.md` §1; `LA_MONT4_IR=167>=162`, `bw=(640,32)`, `C_UNIT_5=5.87`, `c_tail_z6=364`) -> **`gen<=2^{66.082496542}`**, **`la<=2^{71.760891478}`**, `mem_1own<=2^{59.4540}` B, **`split<=2^{72.029238037}`** (4-shard coprime `split_ntt3_parts`).

## 4. Stage-4: Honest Zero-`0.4` Full-DP Descent (`1,184` Nodes), 6D+6D `B_1` Sieving & 9-Gate Zero-Abort Boot

944-row exact `0.25`-bit `L_top=175` `plan59` (`k_p59 in {1,3,5,7}`, staged 1-sided `sl=64`) + **240 exact `0.1`-bit bottom leaves** partitioning `[47.0,59.0]` (`1,184` nodes, `0.00e+00` partition error, per-bin `k_bot in {1,2,3}`, `tg>e` known-FB leaves, `bot_mu_min>=367.63`, `bot_p0_max<=0.008848`, global `mu_min>=119.77`, `p0_max<=0.053225`), Citardauq `_desc_bound_q2_line8` (`0.21875+148/(0.7087*R)`), 6D+6D `B_1` descent sieving (`DESC_B1_6D6D_ON`, `verify_desc_b1_6d6d`), `SIEVE_HIT=6.46>=6.455`, `PAIR_SETUP=8.417M`, uncapped `FIX_LLL=41B`, exact post-back-substitution omission law `exp(-M*(1-peel_h))` (`ZERO 0.4`, `G_HI_ONE_ON` on `[54.4,59.0]`), and **zero-abort `B[0]`-only 9-gate boot (`BOOT_SG_GATES` 8 intermediate 1-rung T2 ECM gates `[12,1278], [19,1215], [23,1138], [40,968], [46,862], [62,621], [73,486], [76,349]`, `BA=4.0`, `BOOT_ALPHA_G=0.0`, `H-EB2` eliminated, `H-EB3` `E[lll_ir]<=1.56B`)** + `sc=2` `KNAP-SG` -> **`two_logs<=2^{74.820388011}` u** (`two_dag<=74.382184`, `two_boot_exp<=72.887737`, `Phi_tree<=0.194448`, `E[runs/log]<=1.241385`, `p_repeat_loss=1.51e-11`).

## 5. Itemized 16-Row Ledger, FIX-U & Exact Rational Gate

|Row|Comp.|Decl.|Row|Comp.|Decl.|
|---|---:|---:|---|---:|---:|
|collection|76.327928437|76.327928437|misc|70.221672078|70.221672079|
|chi_setup|65.712288000|65.712288000|fb|70.413527894|70.413527894|
|la|71.760891477|71.760891478|split|72.029238037|72.029238037|
|gen|66.082496542|66.082496542|gtree|65.075145885|65.075145885|
|lists|71.323828944|71.323828945|log_reconstruct|48.329775282|48.329775283|
|two_logs|74.820388010|74.820388011|cert|50.000001000|50.000001000|
|canon|52.237284835|52.237284836|verify|11.000001000|11.000001000|
|sm|67.681139439|67.681139440|wrapper|53.712288000|53.712288000|
|exp_run|76.923749924|76.923749925|E[W] claim|75.565298838|75.565298840|

FIX-U: CB+SZ `<=1.04585e-8` + split `<=9.281e-13` + descent_repeat `<=1.511e-11` + meter `t_run=2^{112}` `<=2.761e-11` + MR `<=1.735e-18` + group/SM `<=2.942e-60` + storage/num `0` `=>` `success>=0.999999989>=0.999998`. `K=7,194,244,577,235,879,602`; **`E[W]<=1+(K/2^{64})*2^{76.923749925}<=2^{75.565298840}` units**.

## 6. Declared Exploratory Heuristics

- **H1/H2:** `rho_dB` + coprime-to-6 Murphy alpha (`-0.995/-0.946`, `+0.08` pad), 2,979-class `{2,3,7,19}` CRT (`ET()`), `ExactScore2D`, `E_{12,trunc} cap JointVor`, 4,096-sample MC sectors, 12D Lattice B2 HT (`C_LAT_LEAF=6.405`), Chebotarev caps `0.30/0.08/0.16/0.20`.
- **H3/H3-left:** Zero-skip 9-scale `2^{22}..2^{30}` `(66.50,66.50), exc=0.02280, W=19, TEXC_REL=3.0e-7` 4-cap envelope `2.35e-6/2.35e-6/11.50/1.00` & `c_M/U'<=5.0e-8`. Gram squaring is unconditional.
- **H-SM/H-R/H-X (`RANK-BRIDGE.md` §1):** Trivial `chi`-isotypic `Cl[r]` & full ranks `4,1`; `H-R` on unmodified `A_rect`; Coppersmith BW `H-X` on `M_gram`.
- **H5/H5-W/H5-C/H-ECM/H-SEP/H-EB0/H-EB1/H-EB3 (`ADAPTIVE.md` §§1–2; `H-EB2` ELIMINATED, ZERO LLL ABORT):** `p0_floor=0.001`, `2.0*psurv512_hi`, exact zero-`0.4` post-back-sub omission law `exp(-M*(1-peel_h))` with `G===1.0` on `[54.4,59.0]` + 240-bin `[47.0,59.0]` partition, 1-rung T2 ECM (`SEPARATION>=0.60`), `H-EB2` eliminated (`v=B[0]` only, `pair_loss===0.0`), zero LLL abort (`P(Abort)===0`, WC `40.69B<=41B`, `H-EB3` `E[lll_ir]<=1.56B`), `BOOT_ALPHA_G=0.0`, and `H-EB0/H-EB1` on count-restricted `E_use(N)` at `BA=4.0` (`part="boot_evidence"` PASS).
- **H-PT & H-EB3-B2 (§8):** 2-tier `kernels_pt.s` (`PT_SPLIT=2^{62}`, Tier-A `1.50%`, Tier-B `2.50%`, `0/4,096` fallbacks, `PT_BUILD_IR=2^{27.35}`, `PT_BUILD_IR_B=2^{25.00}`, `PT_FB_EXC=0.050`); 8-stage Bareiss `99/100` Band-2 LLL (`P(Abort)===0`, WC `Q_wc=951.70M<=2^{29.85}`, `EXC_wc=82.53M<=2^{26.32}`) + Maurer-Pontil Empirical Bernstein (`N=4,096` i.i.d. uniform Band-2 orbits, `delta=10^{-6}` -> `C_LAT_LLL=2^{23.55}`, `C_LAT_EXC=2^{20.00}`, live-checked in `verify_band2_empbern_lll_exc`).

## 7. Sensitivity & Ablation (`part="sensitivity"`, `part="ablation"`)

- **Ablation (`20` states, all 19 switches strictly raise claim from `75.565298838`):** `BOOT_1CAND_CAP_off` `+1.074148`, `L_LA_off` `+0.877723`, `BOOT_3G_off` `+0.655376`, `BOUND_CELL_Q2_off` `+0.383634`, `EMPBERN_LLL_EXC_off` `+0.342878`, `PT_off` `+0.317942`, `SM_CRT_off` `+0.224745`, `C47_RPN_off` `+0.218932`, `DESC_B1_6D6D_off` `+0.138625`, `EMIT7_off` `+0.138109`, `LISTS_LS64_off` `+0.092909`, `CANON_off` `+0.049383`, `BOT_SUBBINS_off` `+0.045612`, `SECTORS_off` `+0.033846`, `BOOT_SG_9G_off` `+0.023205`, `F0_67_off` `+0.015763`, `PJ719_off` `+0.006242`, `LA_MONT4_off` `+0.004565`, `KNAP_S4_off` `+0.000025`; `part="descbk"` (`a` & `b`) PASS.

## 8. 2-Tier PT, Shell-Free `EMIT8` & 8-Stage Bareiss `99/100` Band-2 LLL

- **2-Tier PT (`PT_SPLIT=2^{62}`):** `T=round(1764*389^2*196608)` (`R_a=374.62<389=R_A_MAX`). Tier-A `(26,28,24,26)` gate `1.50%` (`maxA=1.244%`, `PT_BUILD_IR=2^{27.35}`), Tier-B `(26,30,24,28)` gate `2.50%` (`maxB=1.918%`, `PT_BUILD_IR_B=2^{25.00}`). `0/4,096` fallbacks; stress gates `119/189` (`5/4,096`, `0.04940<=0.050=PT_FB_EXC`); 16-seed `k_live=4` max `6.3912<=6.405=C_LAT_LEAF` (`0` replay errs/16 seeds).
- **Shell-Free `448 KiB` `EMIT8` Flush:** `V_lo=2^{87.55}<V_reg=2^{87.6590}` (`e8_denom_le_current_pop_ok=True`), `E_0<=2^{63.983130}` B.
- **8-Stage Bareiss `99/100` & Empirical Bernstein:** Deterministic WC `Q_wc=951,703,867<=2^{29.85}` and `EXC_wc=82,529,597<=2^{26.32}` (`lemma_e` at `p^2<=2^{133}`, exact levels `2..11`, `39,554` max nodes); `0/4,096` live exact-level hits & `mean=1.4547M, sd=81.47K` over `4,096` i.i.d. uniform Band-2 orbits -> Maurer-Pontil `delta=10^{-6}` bounds `11.858M<=2^{23.55}=C_LAT_LLL` & `901.5K<=2^{20.00}=C_LAT_EXC` (`verify_band2_empbern_lll_exc`).

## 9. Plan-Dependent Summary & Audit

`1,184` nodes (`944` `plan59` + `240` `[47.0,59.0]` bottom leaves), `BA=4.0`, `BOOT_1CAND_CAP_ON=True`, `BOOT_SG_ON=True` (`9` gates), `DESC_B1_6D6D_ON=True`, `F2_STAGE_ON=True`, `Phi_tree<=0.194448`, `E[runs/log]<=1.241385`, `two_logs<=2^{74.820388011}`, claim **`<=2^{75.565298840}`**. `audit_bn_cm.py`: `48/48` default (`<8s`, `<52 KiB` stdout) + all 14 other parts PASS; `clang -target arm64-apple-macos -march=armv8.7-a+ls64 -c -Werror` `0/0`.
