# bn254-pairing-inversion (v103-7g): Zero-Abort `B[0]`-Only 7-Gate Boot (`KNAP-7G`, `ea=[2,1350]`), Exact-Node (`2^{25.15}`), `reg_bingcd8` (`26,400`), `init4_u8` (`0.208`) & 7-Stage Bareiss LLL (`<=2^{75.630372876}` u)

Track `bn254-pairing-inversion`. Input: `z` uniform in `G_T` (`g=e(P_0,Q_0)`, order `r`); recover `x in [0,r-1]` with `g^x=z` via (6,2) STNFS and output `(P_0,[x]Q_0)` (`<=5,422,256` Ir in `output`, optimal Ate `<=40,297,005` Ir in `verify`, `KERNELS.md` §3). Unit: `C=20,000` scalar AArch64 insns (`-march=armv8.7-a+ls64 -mgeneral-regs-only`, `simd=0`); disclosed `1`-Ir atomics: `FEAT_LSE` `STADDB`/`LDADD` & `FEAT_LS64` `LD64B`/`ST64B` (`64`B atomic across 8 aligned GPRs, explicit exploratory-v1 ISA assumption). No SIMD/DC ZVA/fp64/TABM/C/routers/`x18`; all movement & 2-phase `E_0`/`C[a]` drain live-assembled & charged (`STORAGE.md` §2); `p_num=0`. Self-contained (`audit_bn_cm.py`: `46/46` default `<10s` + 14 parts). Builds on accepted live `#1` `0bf3245c` (`75.682333041`, **`-0.051960` b**) with **zero new heuristic families**: (a) Stage-4 zero-abort `B[0]`-only 7-gate boot (`BOOT_SG_ON=True`, `ea=[2,1350]`, 6 T2 ECM gates, `sc=2` `KNAP-7G`, `BA=4.0`, `BOOT_ALPHA_G=0.0`, `P(Abort)===0`, zero `H-EB2`), cutting `two_logs: 74.945->74.748581`, `Phi_tree: 0.5326->0.5185` (`E[runs/log]: 2.1396->2.0770`), raising `boot_prob` `1.41x` (`8.624e-17->1.2140e-16`), corroborated across `u=-3`, `u=+5`, and `#B=1`-active `u=+5` (`6/20` `#B=1`, `obs/mod=0.6881`); (b) exact 2-cand exact-node + `+ls64` `_exact_*` (`C_LAT_EXC: 2^{27.23}->2^{25.15}`); (c) `u'+v'=(u+v)/2` (`N_odd<=512`) + `+ls64` `reg_bingcd8` (`C_SRT_G_LEAF: 35,100->26,400`); (d) `+ls64` `init4_u8`+`desc_scan8_u8` (`C_SCAN_ZERO: 0.375->0.208`); (e) `_bareiss_swap_u3d2f1`/`chk_sr_d1/d2`, matching 8-stage `PAIR_SETUP=8.417M>=8,416,539`, matching 7-stage `C_LAT_LLL=2^{27.88}>=246,045,166` (same schedule as `ht_orbit`). No prior verdict is a premise.

## 1. Tower, Exact Algebra, `{2,3,7,19}` Passive Jensen & CRT Schirokauer Maps

BN254: `u=4965661367192848881`, `p=36u^4+36u^3+24u^2+6u+1` (254b), `r=36u^4+36u^3+18u^2+6u+1` (254b, `6|r-1`, `ord_r(p)=12`, `gcd(r,p^6-1)=1`). Totally complex `C_6` tower `K_h=Q[y]/(h(y))` (`h(y)=y^6-2y^5+y^4+2y^3-4y+3`, `w=-y^5+y^4-y^2-2y`, `norm_w=216`, `sigma(w)==w`, `tau=Frob^{10}`; maximal order `O_h` has integral basis `ZK_NUM/3`, `disc(O_h)=-184,832`, certified via Dedekind's criterion). `MONIC_M1`: `f_{M1}(x)=x^8+(8+5w)x^6+(30+6w)x^4+(-4-7w)x^2+(-5-2w)` (`CONTENT_BITS=0.0`, `norm_f_lead=1`, `norm_f_const=729`, `r_2=24`, `epsilon_f=r^2-1`) and `g_{M1}(a,b)=((u+1)w+2)a^2+b^2` (`r_2=6`, `epsilon_g=r-1`). Writing `A:=(u+1)w+2 in O_h`, the affine root `eta=a/b` of `g_{M1}(X,1)=A X^2+1=0` satisfies `eta^2=-1/A`, the exact quadratic generator implemented in `boot_dp.ctx`, `model_bn254_v6.py`, and `verify_tower_algebra_and_crt` (preserving norms, ideal-primitivity, `O_h^*` action, and Schirokauer maps identically). Verified live in `verify_tower_algebra_and_crt`, `verify_exhaustive_fd` (`min_lo=+0.449890`, `eps_G_hi=2.588e-5`, `max_order_dedekind_ok=True`, `unit_index1_proved=True`), and `stor_bound.py`.
- **`{2,3,7,19}` Passive Jensen (`get_exact_23_classes`, `ET()`):** `h` splits over `F_7` into 3 quadratics (`q_0=49`, `r_f=4, r_g=2, shared=0`) and over `F_19` has `P_19=(19,y-13)` (`e=3, q_0=19, r_f=4, r_g=2, shared=0`). Exact `Fraction` convolution -> `2,979` classes (`trunc_f_bits=8.00153<=8.03358=ex_f_bits`, `trunc_g_bits=5.37781<=5.41069=ex_g_bits`; exact means added back to `AU`, zero double-counting, `ET() ok=True`).
- **CRT Deg-2/1 Schirokauer Map (`verify_crt_sm_r2`):** Hensel-lifting the 6 roots of `h mod r^2` splits `O_{K_f}/r^2` into `24` monic quadratics (`epsilon_f=r^2-1`, 508b) and `O_{K_g}/r^2` into `12` linears (`epsilon_g=r-1`, 254b), `iso_errs=hom_errs=0`; `DESC.Bv(508)[0]=1,685` Ir -> **`sm<=2^{65.538607633}` u**.

## 2. Stage-1/2: C47 Sieve, `448 KiB` `EMIT8`, Bareiss LLL, PT Geometry & 2-Phase Drain

- `E_{12,trunc} cap JointVor` on 2M `MONIC_M1` pool (`log2_V<=88.291537`, `B_f=B_g=2^{63.5}`, `P_min=19`, `sl=88`, `U'=2^{56.488986}`, `exc=0.0387`, `+0.005` b `>4.05*SE`, `R_a=388.56`, `R_{b,GA}=516.07`, `sup|N_f|<=395.53`, `sup|N_g|<=470.58`, `wp_errs=0`).
- **C47 (`N_sc=25,699,085,723,765`, `N_L=2^{27}`, `P_B1_SPLIT=31, P_cut=36, P_lat=41, DELTA=1.50%`; `KERNELS.md` §1, `STORAGE.md`):**
  1. **Band-1 `[2^{19},2^{41})` (`rep_lo<=1.0305`):** Disjoint VA, `256x b1_apply`, 2-row `ld64b` `b1c_row` (`21.13<=21.15`), `16x b1_row_sec` (`4.125<=4.13`), 2-lane `list_p1` (`3.2695`) + `32x list_b1_p2` (`2.5078`) -> `C_LIST_B1=5.78` -> **`lists<=2^{71.626598781}` u**.
  2. **Band-2 `[2^{41},2^{63.5}]` (`lat_b2<=3.9743`, `lat_lll<=0.1122`, `C_LAT_EMIT=4.673`, `C_LAT_LEAF=5.933`, `(CW=26,PB=28,CW3=24,EB=26)`):** 64-shell `448 KiB` `EMIT8` (`57,335` slots/owner, `E_0<=2^{63.9505}` B, §8), matching 7-stage `C_LAT_LLL=2^{27.88}` (`246,045,166`), exact-node `C_LAT_EXC=2^{25.15}` (`36,994,784`). 2-phase drain (`STORAGE.md` §2, `verify_dist_handoff`, `0` hooks): `EMIT8` `4.0`/`25.25<=26.0`, `EMIT9` `e9_spill_push` (`17`) + `e9_owner_drain` (`1.27150<=1.272`/hit). `+ls64`/`bfxil` PT+FP (`node_L2=22`, `PRICE_HAND=32`, `body_3=17`, `body_4=75`, `PT_BUILD_IR=2^{27.19}`). `ht_pool.b85`: 16-seed max `5.9325<=5.933`, `0/4,096` fail `1.50%`, stress `1.28%` `0.04981<=0.050`, `38/38` `t5` + `11/11` `pop` PASS.
- **Scan/Stage-B/`canon`:** `C_SCAN_ZERO=0.208` (`scan_zero<=0.2160`), `C_SRT_G_LEAF=26,400>=26,374`, `F0_67_ON`, signed-Shoup `NTT3`/`NTT2` (`28.27`, `pwise=6.0`, Garner `48/91`, r3/r5 `30/67` -> `cof<=0.5609`), total `<=5.8938<=7.05` -> **`collection<=2^{76.563006760}`**, **`canon<=2^{50.071732417}`**, **`sm<=2^{65.512745118}`** u.

## 3. Stage-3 Filtering (H3) & 24-Vec `LD64B` Cauchy-Binet Gram BW LA

9-scale `2^{20}..2^{28}` `W=14` `H3` ladder (`(63.5,63.5), exc=0.0387, TEXC_REL=2.0e-6`, 50 canonical seeds `201..206`/`201..204`, `50/50` zero-loss, `min_ncols_all50=4`, `min_ncols_28=76`, `max_rel_fit_err=0.1300<0.15`, `beta=4.809>1.4`, `N_sw_U_28<=2.3321e-6`, `k5_exp_28<=9.1687`, `tab_r<=0.7242`, peel `exc_crit=0.037352<0.0387`, `h=0.998490`) feeds unmodified `M` (`0` drops) to `M_gram=M_prod^T D_alpha M_prod` (`RANK-BRIDGE.md` §1; `_seg_mont4_cios=162<=167`, `bw=(384,24)`, `C_UNIT_5=5.87`, `c_tail_z6=364`) -> **`gen<=2^{64.774749589}`**, **`la<=2^{70.139794078}`**, `mem_1own<=2^{59.3440}` B, **`split<=2^{69.503401010}`**.

## 4. Stage-4: `plan59` + 46-Bin Bottom Band & Zero-Abort `B[0]`-Only 7-Gate Boot

944-row `0.25`-bit `L_top=175` `plan59` + 92 `0.1`-bit bottom leaves `[54.4,59.0]->54.4` (`1,036` nodes, `0.00` err, `mu_min>=500.51`, `p0_max<=0.003981`), `desc_zero16` (`34/1024`), `desc_scan8_u8` (`43/256`), `+ls64` `desc_sieve_hit8` (`5.51<=5.99`), `PAIR_SETUP=8.417M>=8,416,539`, uncapped `FIX_LLL=41B>=40,692,920,651`, `G_HI_ONE_ON`, and **zero-abort `B[0]`-only 7-gate boot (`BOOT_1CAND_CAP_ON=BOOT_SG_ON=True, BA=4.0, BOOT_ALPHA_G=0.0`)**:
- **Zero Abort (`P(Abort)===0`), Empirical Mean Premise (`C_LLL_EB=1.56B`, `H-EB3`) & Zero `H-EB2` (`v=B[0]`):** Uncapped `11/40->9/10` Bareiss LLL runs to completion per i.i.d. uniform `e` (`WC<=41B`). By Wald's identity, only `E[W_1]` is needed; we declare `E[lll_ir]<=1.56B` inside `H-EB3` (`4,096` MT19937 runs: `mean=1.0561B, std=14.24M, max=1.1087B`; `[0,41B]` i.i.d.-surrogate diagnostic envelope `1.5579B<=1.56B`). Inspecting only `v=B[0]` (`4,028/4,096` prim) eliminates `H-EB2` (`pair_loss===0.0`), `CS<=1.763B` (`E[W_trial]<=2^{32.08}` Ir).
- **Declared 7-Gate Premise (`H-EB1` on `E_use(N)`, `BA=4.0`, `BOOT_ALPHA_G=0.0`, `[175,91,13,1]`, `ea=[2,1350]`):** `E_use(N):={P_1<=2^{175}, N_{>61.42}<=2^{1350}, N_{>73.5}<=2^{1290}, N_{>80.75}<=2^{1215}, N_{>95.25}<=2^{1085}, N_{>114.58}<=2^{880}, N_{>133.92}<=2^{630}, N_{>148.42}<=2^{500}, #A<=13, #B<=1}`. Declared `P(E_use)>=(1/BA)*P_df_sg(E_use;m)` (Stage-4 extension of `H1`; `~8.2x` combined cushion vs continuous MC; exploratory premise, not a production-transfer proof). `4,096` `B[0]` lats: `mean_s16=16.4681+-0.1817`, `fm_lb=nl_lb=1.0273>=1.0`, `surv_margin=2.7454`. Gate-1 + 6 T2 ECM gates `((12,1290),(18,1215),(30,1085),(46,880),(62,630),(74,500))` + `sc=2` `KNAP-7G` + deferred Step B (`2^{59}` Ir). `part="boot_evidence"`: `prod_lll_eb_replay` (`0` errs), `prod_s20_512_audit` (`s(16,20]` `0.9783`, tail `1.017..1.667x`, `p<=2^{20}` scope), matched 7-gate miniature (`u=-3`: `17/16.31=1.0425`, CI `[0.595,1.541]`; `u=+5`: `13/18.21=0.7137`, CI `[0.384,1.147]`; `#B=1`-active `u=+5`: `20` obs incl. `6` `#B=1` vs `25` ctrl incl. `4` `#B=1`, `obs/mod=0.6881`, CI `[0.416,0.999]`; 21 gates `obs/ctrl<=1.217`), `dp_quadrature_check` (`df96/df192=0.698..0.719`, `cont_mc/df96=1.883..2.008`, quadrature only) -> **`two_logs<=2^{74.748580757}`** u (`Phi_tree<=0.518546`, `E[runs/log]<=2.077041`, `boot_prob>=1.2140e-16`, `p_descent_fail=0.0`).

## 5. Itemized 16-Row Ledger, FIX-U & Exact Rational Gate

|Row|Comp.|Decl.|Row|Comp.|Decl.|
|---|---:|---:|---|---:|---:|
|collection|76.563006760|76.563006760|misc|68.613342199|68.613342199|
|chi_setup|65.712288000|65.712288000|fb|67.480125643|67.480125643|
|la|70.139794077|70.139794078|split|69.503401009|69.503401010|
|gen|64.774749588|64.774749589|gtree|61.202924210|61.202924211|
|lists|71.626598781|71.626598781|cert|50.000001000|50.000001000|
|two_logs|74.748580757|74.748580757|verify|11.000001000|11.000001000|
|canon|50.071732417|50.071732417|wrapper|53.712288000|53.712288000|
|sm|65.512745118|65.512745118|output|11.761902223|11.761902224|
|exp_run|76.988823961|76.988823961|E[W] claim|75.630372875|75.630372876|

FIX-U: CB+SZ `<=1.37057e-8` + split `<=1.673e-13` + meter `t_run=2^{112}` `<=2.976e-11` + MR `<=1.735e-18` + group/SM `<=2.267e-60` -> `success>=0.999998`. `K=7,194,244,577,235,879,602`; **`E[W]<=1+(K/2^{64})*2^{76.988823961}<=2^{75.630372876}` u**.

## 6. Declared Exploratory Heuristics

- **H1/H2:** `rho_dB`, Murphy alpha (`-0.995/-0.946`, `+0.08` pad), 2,979-class `{2,3,7,19}` CRT, `ExactScore2D`, `E_{12,trunc} cap JointVor`, 4,096 MC sectors, 12D B2 HT (`C_LAT_LEAF=5.933`), Chebotarev `0.30/0.08/0.16/0.20`.
- **H3/H3-left:** 9-scale `2^{20}..2^{28}` `(63.5,63.5), exc=0.0387, W=14, TEXC_REL=2.0e-6` caps `3.5e-6/3.5e-6/11.20/1.00` (50/50 seeds) & `c_M/U'<=5.0e-7`. Gram squaring unconditional.
- **H-SM/H-R/H-X (`RANK-BRIDGE.md` §1):** Trivial `chi`-isotypic `Cl[r]`, ranks `4,1`; `H-R` on unmodified `A_rect`; Coppersmith BW `H-X` on `M_gram`.
- **H5/H5-W/H5-C/H-ECM/H-SEP/H-EB0/H-EB1/H-EB3 (`ADAPTIVE.md` §§1–2; `H-EB2` eliminated, `P(Abort)===0`):** `p0_floor=0.001`, `2.0*psurv512_hi`, `G===1.0` + 46-bin bottom band, 1-rung T2 ECM (`SEPARATION>=0.60`), `v=B[0]` only (`pair_loss===0.0`), uncapped `FIX_LLL=41B`, declared `E[lll_ir]<=1.56B` (`H-EB3`), `BOOT_ALPHA_G=0.0`, declared `H-EB0/H-EB1` on 7-gate `E_use(N)` at `BA=4.0` (`boot_evidence` + `boot_mini5a/5b` `14,784` lats `0` errs).
- **H-PT (§8):** `(CW=26,PB=28,CW3=24,EB=26)`, `DELTA=1.50%`, `PT_ROWS<=1.014`, `PT_CANDS<=1.032`, `PT_EXTRA<=0.011`, `PT_FB_EXC=0.050`, `PT_BUILD_IR=2^{27.19}`. Zero new heuristic families vs `0bf3245c`.

## 7. Sensitivity & Ablation (`part="sensitivity"`, `part="ablation"`)

- **Sensitivity:** `plain_dickman_rho` `75.499285`, `lat_b2+10` `76.509302`, `srt_030` `75.632137`, `flat_shared_arena` `75.700583`, `dB_tighter` `75.626466`; `dag_survivors` `x2` `75.651955`; `BA=8.0` `75.703399`, `4x`-surv `75.750520`.
- **Ablation (`40` states, all 39 raise claim):** `shipped_all_on` `75.630372875`, `BOOT_7G_off` `75.672507`, `BOOT_3G_off` `77.244122`, `BOOT_1CAND_CAP_off` `76.274139`, `EMIT8_448K_off` `75.655470`, `LLL_MS_off` `75.649478`, `KNAP_S4_off` `75.632670`, `PT_GEO26_off` `75.677334`, `BOT_SUBBINS_off` `75.794554`, `BOUND_CELL_Q2_off` `75.740222`, `v75_all_off` `75.934650`; `descbk`: `PAIR_off` `75.897727`, `FIXB_off` `79.391025`, `HIT_off` `75.954951`, `all_off` `79.435172`.

## 8. PT & Shell-Free `448 KiB` `EMIT8` Flush (Band 2)

`T=round(1764*388.56^2*196608)`, `(CW=26,PB=28,CW3=24,EB=26)`, C1–C3 + IH (`lemma_e>=+1.961`, `C_LAT_EXC=2^{25.15}`). Shell-free `EMIT8`: `G in {64..16376}`, 64 shells (`57,335` slots/owner), `C_flush<=J_fix+(26/G)*N_emit`, `D(O)=p*J_fix/V_lo+26/G` (`V_lo=2^{88.20}`, `D>1.02` -> `EMIT9`). Calibration: `0/4,096` fail `1.50%`, stress `1.28%` (`0.04981<=0.050`), 16-seed max `5.9325<=5.933`, `PT_BUILD_IR=2^{27.19}`, `C_LAT_LLL=2^{27.88}`, `E_0<=2^{63.9505}` B.

## 9. Plan-Dependent Summary & Audit

`1,036` nodes, `BA=4.0`, `BOOT_1CAND_CAP_ON=BOOT_SG_ON=True`, `C_LLL_EB=1.56B`, `P(Abort)===0`, 7 gates `ea=[2,1350]`, `BOOT_ALPHA_G=0.0`, `Phi_tree<=0.518546`, `E[runs/log]<=2.077041`, `two_logs<=2^{74.748580757}` (`ADAPTIVE.md` §4). `audit_bn_cm.py`: `46/46` default + 14 parts PASS; `clang -Werror` `0/0`.
