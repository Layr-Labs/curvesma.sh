# bn254-gt-dlp: Scalar ARMv8.7-A +ls64 `(64,64)` `exc=0.075` `W=20`, Zero-`H-EB0-3G` Full-ECM Boot, Deterministic Offspring Caps (`r<=5` `H-FM`, `g===1.0`, `mu_min>=2009`), Enforced 48D `O_48` L2-LLL (`170e9`) & 64b-Proved `_desc_bound_q2_line8`: E[W] <= 2^77.610459016

Track `bn254-gt-dlp`. Input: uniform `z in G_T` (`g=e(P_0,Q_0)` of prime order `r`); recover `x in [0,r-1]` with `g^x=z` via (6,2) STNFS and output `{"x":"<64 lowercase hex>"}` (`verify <= 14,394,100` Ir `< 2^{11.000001}` u, `KERNELS.md` §3). Score unit: `C=20,000` scalar AArch64 integer instructions (`-march=armv8.7-a+ls64 -mgeneral-regs-only`, `simd=0`; `FEAT_LSE` `STADDB`/`LDADD` & `FEAT_LS64` `LD64B`/`ST64B` `1`-Ir explicit exploratory-v1 ISA assumption; no NEON/SVE/DC ZVA/fp64/TABM/C/routers/`x18`; flat RAM `<2^{64}` B/node, total `<=2^{94.8701}` B `<2^{95}` B; `p_num=0`). Self-contained across `proof.md`, `RANK-BRIDGE.md`, `STORAGE.md`, `KERNELS.md`, `ADAPTIVE.md` and stdlib `audit_bn_cm.py` (`43/43` default checks + 12 parts). Built on `e011176f` (`77.649275888`), `053a432a` (`78.283319423`), `e36b5fd5` (`77.401879865`); no prior verdict/score is a premise.

**Delta (`bn254-c6-v73-gt`, `<= 2^{77.610459016}`, `-0.038816872` b vs live `#1` `e011176f`):**
1. **Zero-`H-EB0-3G` Full-ECM Boot & Enforced 48D `O_48` L2-LLL (`FIX_LLL=170e9`):** `BOOT_3GATE_ON=False`, `At2===At` (100% of Gate-1 survivors billed for full Stage-1+Stage-2 ECM, `ea=[3,1115]`, deterministic `KNAP-2G` at `b_mid=123.75/tau2=570.0`); enforced `(PC=160k, SRC=360k)` & `(5,9,12,7,4)` limbs in `boot_dp.py::l2_48d` (`165.79e9<=170e9=FIX_LLL`, `boot_o48_ok=True`).
2. **Hardened Zero-Fractional-Offspring Descent (`mu_min>=2009.29`, `p0=0.001`, `r<=5` `H-FM`, `g===1.0`):** 62-row 15-col `plan59` carries exact per-side integer caps `(kf,kg)` (`kf+kg in [6,19]`), boot carries `K_boot=22`, zero-child `(54.4,59.0)` bottom leaves (`R=73`) satisfy `bot_mu>=(2116.66, 2012.96)` (`bot_p0=0.001`). On `[2^{54.4},2^{59.0})`, `g===1.0` + factorial-moment Markov `Pr[omega>=k+1]<=min_{r<=5} E[C(omega,r)]/C(k+1,r)` under explicitly declared exploratory smoothness premise **`H-FM`** (**all `5/5` moments `r=1..5` exhaustively verified live** on `188,801` `64`-smooth integers in `(2^{27},2^{28}]`: `emp/ub={0.7901,0.6673,0.6083,0.6213,0.7146}<1.0`). On `[2^{30},2^{54.4})`, Stage-3 deterministically checks `O_lo<=EPS_LO_DET=2e-4` (Markov abort `<=2.10e-8` in `FIX-U`).
3. **Zero Unmodeled Yield Loss + 100-Lattice / 2,400-Point `QBINS` Diagnostic + 64b-Proved `_desc_bound_q2_line8`:** Full-ball scan of `W[R]` (`DAG_SURV_X=1.0`, no `S_cap`, no child-rejection gate; explicit `H5` & `H5-W` disclosure, `dag_survivors x2=77.631439`); uniform-random usable-relation selection; `verify_100_prod_sq_qbins` (`100` live production `g`-side special-$q$ 12D lattices, `xg^2=-1/lambda mod q`, `2,400` uniform ball points, `62..165` b: `exact_q_div_checks=3600`, `exact_q_div_errs=0`, `orth_defect_12th_max=1.3246<1.6`, `cf_sextiles_1_5<=QBINS[0..4]`, `cf_p99=41.49<=50.5`, `cf_max=52.26`, `cg_sextiles_1_6<=QBINS[0..5]`, `cf_lo_6`/`cg_lo_6` `6/6`, Dickman yield/`QBINS` `mean=2.51x, med=2.19x, min=1.08x>=1.00`); `_desc_bound_q2_line8` (`4.5+30/(0.70*sqrt(R))`, exact 64b proof `0<=q(x),thr<2^{63}`, prod max `q=238<<2^{63}`).
4. **4-Limb `_seg_mont4_cios` (`162<=167` Ir) & `6/7`-Limb `F_0` + `C_SCAN_ZERO=0.375`:** Preserves `la<=72.021648105`, `collection<=78.164815131`, `lists<=73.467063211`, `sm<=66.955702683`.

## 1. Tower, Exact Algebra, `{2,3,7,19}` Passive Jensen & CRT SM

BN254 (`u=4965661367192848881`, `p,r` 254b, `6|r-1`, `ord_r(p)=12`, `gcd(r,p^6-1)=1`). Totally complex `C_6` `K_h=Q[y]/(y^6-2y^5+y^4+2y^3-4y+3)`, `w=-y^5+y^4-y^2-2y`, `MONIC_M1`: `f_{M1}(x)=x^8+(8+5w)x^6+(30+6w)x^4+(-4-7w)x^2+(-5-2w)` (`r_2=24, epsilon_f=r^2-1`), `g_{M1}(a,b)=((u+1)w+2)a^2+b^2` (`r_2=6, epsilon_g=r-1`). Live-verified (`verify_tower_algebra_and_crt`, `verify_exhaustive_fd` `min_lo=+0.449890, unit_index1_proved=True`). Exact `{2,3,7,19}` Passive Jensen (`2,979` classes, zero double-counting, `ET() ok=True`). Exact CRT deg-2/1 SM mod `r^2` (`24` quadratics + `12` linears, `iso_errs=hom_errs=0`) -> **`sm<=2^{66.955702683}` u**.

## 2. Stage-1 & Stage-2: C47 Sieve, Constant `b_init(a)`, `6/7`-Limb `F_0`, `canon` & `B_coord`

`E_{12,trunc} cap JointVor` on 2M exact-HNF pool (`log2_V<=89.785648`, `B_f=B_g=2^{64}`, `P_min=19`, `sl=88`, `U'=2^{56.977397}`, target `0.075*U'`, `R_a=423.58`, `R_{b,GA}=562.58`, `sup log2|N_f|<=401.51<448`, `sup log2|N_g|<=472.07<512`, `r_g=0.990157, sf=1.4919e-6, s0=3.5558e-7`).
- **Band-1 `[2^{19},2^{42})` (`rep_lo<=1.0893`, `occ_sb=hi_ap=0`):** Disjoint VA, `256x b1_apply` (`1.251`), `C_B1_ROW=32.7`, `C_B1C_ROW=25.7`, `22,924,166<=2^{27}` shards, `C_LIST_B1=6.33`, **`lists<=2^{73.467063211}` u**.
- **All-64-Shell `EMIT8`/`EMIT9` B2 `[2^{42},2^{64}]` (`lat_b2<=3.8593, lat_lll<=0.4382, C_LAT_LEAF=5.986`):** `64/64` shells `128 KiB` (`E_0<=2^{63.0828}` B), `emit8_lazy_flush` (`2.75`), `3/4->24/25` Bareiss LLL (`C_LAT_LLL=2^{30.64}`), ellipsoid-DP `C_LAT_EXC=2^{27.30}`, `4,096`-orbit `ht_pool.b85` (`R_a=423.00<=423.58`, max 16-seed bound `5.9852<=5.986`, `0/4,096` PT fallbacks at `0.50%`, `PT_FB_EXC=0.048>=0.04781`, `PT_BUILD_IR=2^{30.57}`).
- **Scan & Cofactoring:** `init8_u8`/`scan8_u8` (`0.188721`, `C_SCAN_ZERO=0.375`, `scan_zero<=0.2228`), `g`-SRT `L_g=8` (`35,087<=35,100`), `6/7`-limb `f`-SRT `L_f=51` (`CW6+CW` tails in `misc`) -> **`cof<=0.7411`**, total **`<=6.3506`** Ir/cell (**`collection<=2^{78.164815131}` u**), **`canon<=2^{51.513366571}` u**.

## 3. Stage-3 Filtering (H3) & 40-Vec `LD64B` Cauchy-Binet Gram BW LA

50-run 9-scale `2^{20}..2^{28}` `W=20` `H3` ladder (`exc=0.075, TEXC_REL=6.0e-6`, 50/50 zero-loss, `min_ncols_28=67>=50`, `max avg_w<=20.00`, `max N_sw_U_28<=6.266e-6<8.0e-6`, `exc_crit=0.070328<0.075`, `h=0.997327`) feeds unmodified `M_gram = M_prod^T D_alpha M_prod` (`c_live<=2^{36.0459}`, `RANK-BRIDGE.md` §1; `_seg_mont4_cios=162<=167=LA_MONT4_IR`, `bw=(640,40)`, `C_UNIT_5=5.87`, `c_tail_z6=364.0`) -> **`gen<=2^{66.652564711}`, `la<=2^{72.021648105}`, `split<=2^{71.169442218}`**, `mem_1own<=2^{59.5664}` B.

## 4. Hardened Descent (`mu_min>=2009`, `p0=0.001`, Zero `H-EB0-3G`, `r<=5` `H-FM`)

62-row 15-col `plan59` + `2` zero-child `(54.4,59.0)` leaves (`R=73`, `mu_min>=2009.29`, `p0=0.001`), zero fractional offspring (`(kf,kg)`, `K_boot=22`, `g===1.0`, `r<=5` `H-FM`, Stage-3 `O_lo<=2e-4`), full-ball scan (`DAG_SURV_X=1.0`, explicit `H5` & `H5-W`), zero `H-EB0-3G` (`At2===At`, `ea=[3,1115]`, `KNAP-2G` `123.75/570`), enforced `l2_48d` (`FIX_LLL=170e9>=165.79e9`), 64b-proved `_desc_bound_q2_line8`: **`two_logs<=2^{77.608641968}` u** (`two_dag<=77.168478`, `two_boot_exp<=75.681497`, `Phi_tree<=0.5650`, `E[runs/log]<=2.298851`, `c_det_one=565.0`, `p_descent_fail=0.0`).

## 5. 15-Row Ledger, FIX-U & Exact Rational Gate

|Row|Comp.|Decl.|Row|Comp.|Decl.|
|---|---:|---:|---|---:|---:|
|collection|78.164815130|78.164815131|misc|70.054660291|70.054660292|
|chi_setup|65.712288000|65.712288000|fb|67.968810329|67.968810330|
|la|72.021648104|72.021648105|split|71.169442217|71.169442218|
|gen|66.652564710|66.652564711|gtree|61.789868276|61.789868277|
|lists|73.467063210|73.467063211|cert|50.000001000|50.000001000|
|two_logs|77.608641967|77.608641968|verify|11.000001000|11.000001000|
|canon|51.513366571|51.513366571|wrapper|53.712288000|53.712288000|
|sm|66.955702682|66.955702683|—|—|—|
|exp_run|78.968910100|78.968910101|E[W] claim|77.610459014|77.610459016|

FIX-U: LA `<=1.92276e-8` + Stage-3 `O_lo` `<=2.09984e-8` + split `<=5.114e-13` + descent `0.0` + meter `t_run=2^{112}` `<=1.139e-10` + storage `0.0` (`<=2^{94.8701}` B) + MR `<=1.735e-18` + group/SM `<=1.249e-61` `=>` `success>=0.99999996>=0.999998`. Exact `K=7,194,244,577,235,879,602` (`K/2^{64}*0.999998>=0.39`); **`E[W]<=1+(K/2^{64})*2^{78.968910101}<=2^{77.610459016}` u**.

## 6. Declared Exploratory Heuristics (Self-Contained)

- **H1 / H2:** `rho_dB` + coprime-to-6 Murphy alpha (`-0.995/-0.946`), `{2,3,7,19}` CRT split, `ExactScore2D`, `E_{12,trunc} cap JointVor` (`SE=0.001229`), 4,096-sample MC sectors, Lattice B2 HT (`C_LAT_LEAF=5.986`), Chebotarev caps.
- **H3 / H3-left (Zero `H-trim`):** 50-run 9-scale `(64,64), exc=0.075, W=20, TEXC_REL=6.0e-6` caps `8.0e-6/8.0e-6/11.20/1.00` & `c_M/U'<=5.0e-7`. Gram squaring `M_gram` is unconditional.
- **H-SM / H-R / H-X (`RANK-BRIDGE.md`):** Trivial `Cl[r]`, full `F_r`-ranks `4,1`, `H-R` on unmodified `A_rect`, Coppersmith BW `H-X` on `M_gram`.
- **H5 / H5-W / H-FM / H-ECM / H-SEP / H-EB0..H-EB3 (ZERO `H-EB0-3G`, ZERO conditional offspring law; `ADAPTIVE.md`):** `H5` (reached-node `Pr[M=0]<=0.001` at `mu_min>=2009.29`, exploratory Cantelli-motivated premise, not unconditional); `H5-W` (expected DAG survivors `<=2.0*psurv512_hi`, `DAG_SURV_X=1.0`, zero survivor discarding); `H-FM` (Dickman-ratio $r$-th factorial-moment upper bound on $C(\omega,r)$ for $r \le 5$, `g===1.0`, all `5/5` moments exhaustively verified on `188,801` smooth ints, exploratory smoothness premise, not premise-free); `H-EB0..H-EB3` (100% Gate-1 full ECM billing `At2===At`, `ea=[3,1115]`, `b_mid=123.75/tau2=570`, `ALPHA_BOOT=8.8`, enforced `FIX_LLL=170e9`; `2.0*psurv512_hi`, 1-rung T2 ECM `SEPARATION>=0.60`).
- **H-PT (§8):** `kernels_pt.s` pop factors `<=1.010/1.030/0.006`, `PT_FB_EXC=0.048`, `PT_BUILD_IR=2^{30.57}`. Deterministic caps `(kf,kg)`/`K_boot`, `g===1.0`, Stage-3 `O_lo` gate, `At2===At`, enforced `l2_48d`, 64b-proved `_desc_bound_q2_line8`, `_seg_mont4_cios`, `6/7`-limb `F_0`, `C_SCAN_ZERO=0.375`, `{2,3,7,19}` Passive Jensen, `canon`, `NTT2`/`NTT3`, ellipsoid-DP, Bareiss LLL, Cauchy-Binet Gram, CRT SM, and `KNAP-2G` add zero new premises.

## 7. Sensitivity & Ablation (`part="ablation"`, `part="sensitivity"`)

- **Sensitivity:** `plain_dickman_rho` `77.516930`, `conservative_lat_b2_plus10` `78.267465`, `conservative_srt_030_cap` `77.612091`, `flat_shared_arena_ref` `77.662021`, `de_bruijn_tighter_cap` `77.606324`; `dag_survivors x2` (`4x` true mean) `77.631439`; `boot_charge=4` `77.751085`, `boot_survivors x4` `77.802365`.
- **Ablation (`each_switch_lowers_the_claim_from_all_on=True`):** `shipped_all_on` `77.610459014`, `FACT_MARKOV_off (r=3)` `77.634283812`, `FIX_LLL_170_off (600e9)` `77.747189783`, `BOT_R73_off (R=76)` `77.729390484`, `BOUND_Q2_off` `77.712861191`, `LA_MONT4_off` `77.611740488`, `F0_67_SCAN_off` `77.612896737`, `PJ719_off` `77.620927800`, `CANON_off` `77.635674320`, `v69_exc_off` `78.056765560`, `CT544_off` `78.538314911`.

## 8. PT: Patch-Stencil Tables & Ellipsoid-DP

For `[2^{42},2^{64}]`, `kernels_pt.s` replaces levels `2..0` with per-orbit E3 candidate lists gated by `pt_cert` (`T=round(1764*423.00^2*196608)`, `EPS_OR_MAX=50/10000`). C1–C3 + IH (`lemma_e min=+3.126>0`, `exact_level_work_ir=162,651,294<=2^{27.30}=C_LAT_EXC`) guarantee zero missed points; `0/4,096` fail `0.50%`, stress `0.406%` gives `5/4,096` (`0.04781<=0.048`), max 16-seed bound `5.9852<=5.986`, `PT_BUILD_IR=2^{30.57}`, `E_0<=2^{63.0828}` B.
