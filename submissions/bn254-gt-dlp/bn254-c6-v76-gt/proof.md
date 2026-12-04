# bn254-gt-dlp: Scalar ARMv8.7-A +ls64 `(65.5,65.5)` `exc=0.0592` `W=16`, 100% Zero-`0.6` Exact Stage-3 2-Core, Zero-Independence Adaptive-Radius Ladder, 4-Chunk `L_f=51` `F_0`, `seg_desc_sieve_hit8` & Zero-`H-EB0-3G` Boot: E[W] <= 2^77.645443773

Track `bn254-gt-dlp`. Input: uniform `z in G_T` (`g=e(P_0,Q_0)` of prime order `r`); recover `x in [0,r-1]` with `g^x=z` via (6,2) STNFS (`{"x":"<64 lowercase hex>"}`, `verify<=14,394,100` Ir `<2^{11.000001}` u). Unit: `C=20,000` scalar AArch64 int insns (`-march=armv8.7-a+ls64 -mgeneral-regs-only`, `simd=0`; `FEAT_LSE` `STADDB`/`LDADD` & `FEAT_LS64` `LD64B`/`ST64B` `1`-Ir exploratory-v1 ISA; no NEON/SVE/DC ZVA/fp64/TABM/C/routers/`x18`; flat RAM `<2^{64}` B/node, total `<=2^{94.8701}` B `<2^{95}` B; `p_num=0`). Self-contained across `proof.md`, `RANK-BRIDGE.md`, `STORAGE.md`, `KERNELS.md`, `ADAPTIVE.md`, `audit_bn_cm.py` (`43/43` default + 12 parts). Built on `e011176f`, `053a432a`, `e36b5fd5`; no prior verdict/score is a premise.

**Delta (`bn254-c6-v76-gt`, `<=2^{77.645443773}`, `-0.003832115` b vs live `#1` `e011176f`, FIRST-EVER 100% Zero-`0.6` Exact Stage-3 2-Core beating `#1`):**
1. **100% Zero-`0.6` Exact Stage-3 2-Core at `(65.5,65.5)` (`ZERO_0P6_2CORE_ON=True`, `b_coll=65.5`, `exc=0.0592, W=16`):** Eliminates the ad-hoc `0.6` multiplier completely. Uses exact 2-core arrival rate $\lambda(p)=2^{\log_2(\text{rels})-\log_2 p}E_0\kappa_\rho(u_{\text{main}},\log_2 p/65.5)(1-h_{\text{peel}})$ ($1-h_{\text{peel}}=0.003089$) and exact $p_{\text{in}}(p)=1-(1+\lambda(p))e^{-\lambda(p)}$ (`stage3_lo_markov_fail_ub=1.818e-10<=5e-8` on `[30,46.5)`). Lower-endpoint monotone-coupling `Aq2` (`exact_levels.py::mk_2core_base`, `STEP=0.125`, `bf_f(m)[-1]<=EH(m/59)`) cuts missing-FB caps to `K_boot=6` and DAG `k_f+k_g in [2,9]`.
2. **Zero-Independence Adaptive-Radius Ladder (`ADAPT_LAD_ON=True`, `R=2..150`):** Every DAG row and 2-band bottom leaf (`Bot L [46.5,54.0)` `m=0`, `Bot H [54.0,59.0)` `m<=1 (<54.0)`) runs an increasing ball ladder $r_0<\dots<r_s=R_{\max}$, stopping at the first usable relation. Because empty-ball events nest ($A_0\supseteq\dots\supseteq A_s$) and every rung bills full-ball work $W(r_i)$, $\mathbb{E}[W]\le\text{setup}+W(r_0)+\sum_{i=1}^s p_0(r_{i-1})W(r_i)$ with NB `p_0(r)=max(0.001,(1+0.5*mu(r))^{-1})` and **zero shell-independence** (`ADAPT_LAD_off`: `82.307958`, `+4.66` b; `mu_min>=2001.51`, `p0=0.001`, `Phi_tree<=0.5060`, `E[runs/log]<=2.0243`).
3. **Honest 66-bit `q<=floor(2^{65.5})` Band-2 Proofs, 4-Chunk `F_0` (`L_f=51`) & `seg_desc_sieve_hit8`:** `verify_live_bareiss_12d_lll` (`A8=isqrt(1<<131)`, limbs `[8,12,8,4]`, 2-stage `(3/4,24/25)` `30.7318<=30.74=log2(C_LAT_LLL)`), `fd_bounds.e()` (`1<<131, Ra=416.5, delta=24/25`, `min(J[:3])=+0.230>0`, `EXC=2^{27.277}<=2^{27.30}`), 4-chunk root $P=P_1P_2P_3P_4\bmod Q$ (`F_NODE_CHUNKS=4`, `F_0<=2^{63.8689}` B `<2^{64}` B, `machine_total<=2^{94.8701}` B, `2.21x` cheaper than `AF()` root charge), `seg_desc_sieve_hit8` (`46/8=5.75+1.26=7.01<=7.015=SIEVE_HIT`, `0` errs), `R=2..150` `_desc_bound_q2_line8` (`theta_min_ratio=0.7087>=0.70`), Zero-`H-EB0-3G` `O_48` boot (`At2===At`, `FIX_LLL=32e9`, `KNAP-2G` `124.1458/575`, `two_logs<=2^{76.489380674}` u).

## 1. Tower, Algebra, `{2,3,7,19}` Passive Jensen & CRT SM

BN254 (`u=4965661367192848881`, `p,r` 254b, `6|r-1`, `ord_r(p)=12`, `gcd(r,p^6-1)=1`). `C_6` `K_h=Q[y]/(y^6-2y^5+y^4+2y^3-4y+3)`, `w=-y^5+y^4-y^2-2y`, `MONIC_M1`: `f_{M1}(x)=x^8+(8+5w)x^6+(30+6w)x^4+(-4-7w)x^2+(-5-2w)` (`r_2=24, epsilon_f=r^2-1`), `g_{M1}(a,b)=((u+1)w+2)a^2+b^2` (`r_2=6, epsilon_g=r-1`). Live-verified (`verify_tower_algebra_and_crt`, `verify_exhaustive_fd` `min_lo=+0.449890, unit_index1_proved=True`). `{2,3,7,19}` Passive Jensen (`2,979` classes, `ET() ok=True`, kept conservatively). Exact CRT deg-2/1 SM mod `r^2` (`iso_errs=hom_errs=0`) -> **`sm<=2^{68.080121361}` u**.

## 2. Stage-1/2: C47 Sieve, 4-Chunk `F_0`, `canon` & `B_coord`

`E_{12,trunc} cap JointVor` (`log2_V<=89.477486`, `B_f=B_g=2^{65.5}`, `P_min=19`, `sl=88`, `U'=2^{58.443182}`, `exc=0.0592`, `R_a=416.11`, `R_{b,GA}=552.66`, `sup log2|N_f|<=400.27<448`, `sup log2|N_g|<=471.77<512`, `r_g=0.991357, sf=2.2742e-6, s0=6.1199e-7`).
- **Band-1 `[2^{19},2^{42})` (`rep_lo<=1.1035`, `occ_sb=hi_ap=0`):** Disjoint VA, `256x b1_apply=1.251`, `C_B1_ROW=32.7`, `C_B1C_ROW=25.7`, `20,865,128<=2^{27}` shards, `C_LIST_B1=6.33`, **`lists<=2^{73.318965678}` u**.
- **All-64-Shell `EMIT8`/`EMIT9` B2 `[2^{42},2^{65.5}]` (`lat_b2<=4.2449, lat_lll<=1.4566, C_LAT_LEAF=6.235`):** `64/64` shells `128 KiB` (`E_0<=2^{63.0828}` B), `emit8_lazy_flush=2.75`, 66-bit `3/4->24/25` Bareiss LLL (`C_LAT_LLL=2^{30.74}`), ellipsoid-DP `C_LAT_EXC=2^{27.30}` (`min(J[:3])=+0.230`), `4,096`-orbit `ht_pool.b85` (`R_a=416.00<=416.11`, max 16-seed `6.2321<=6.235`, `0/4,096` PT fallbacks at `0.50%`, `PT_FB_EXC=0.056>=0.05575`, `PT_BUILD_IR=2^{30.36}`).
- **Scan & Cofactoring:** `init8_u8`/`scan8_u8` (`0.188721`, `C_SCAN_ZERO=0.375`, `scan_zero<=0.2238`), `g`-SRT `L_g=8` (`35,087<=35,100`), 4-chunk `6/7`-limb `f`-SRT `L_f=51` -> **`cof<=2.7330`**, total **`<=9.7619`** Ir/cell (**`collection<=2^{78.476933922}` u**), **`canon<=2^{52.636529291}` u**.

## 3. Stage-3 Filtering (H3), BW LA & Descent

- **LA:** 50-run 9-scale `2^{20}..2^{28}` `W=16` `H3` ladder (`exc=0.0592, TEXC_REL=6.0e-6`, 50/50 zero-loss, `min_ncols_28=131>=50`, `max N_sw_U_28<=6.583e-6<7.6e-6`, `inv_log err=0.135<0.15`, `exc_crit=0.055480<0.0592`, `h=0.996911`) feeds unmodified `M_gram=M_prod^T D_alpha M_prod` (`c_live<=2^{37.8901}`, `NC27=6.5e-7`, `bw=(768,40)`, `_seg_mont4_cios=162<=167`, `mem_1own<=2^{60.0397}` B) -> **`gen<=2^{69.534471818}`, `la<=2^{75.215171911}`, `split<=2^{74.057300134}`**.
- **Descent:** 62-row 16-col `plan59` + 2-band bottom (`Bot L [46.5,54.0)` `m=0`, `Bot H [54.0,59.0)` `m<=1`; `bot_r=[117,111]`, `bot_mu=(2339.86,2059.95)`), Zero-`0.6` exact 2-core + `Aq2` (`STEP=0.125`), zero-independence adaptive ladders (`R=2..150`, `SIEVE_HIT=7.015`, `_desc_bound_q2_line8`), zero fractional offspring (`k_f+k_g in [2,9]`, `K_boot=6`, `O_lo<=2e-4`), Zero-`H-EB0-3G` (`At2===At`, `boot=[165,76,12,1]`, `ea=[2,1115]`, `KNAP-2G` `124.1458/575`, `FIX_LLL=32e9`): **`two_logs<=2^{76.489380674}` u** (`two_dag<=75.773928`, `two_boot_exp<=75.134570`, `Phi_tree<=0.5060`, `E[runs/log]<=2.024292`, `c_det_one=283.0`).

## 4. 15-Row Ledger, FIX-U & Exact Rational Gate

|Row|Comp.|Decl.|Row|Comp.|Decl.|
|---|---:|---:|---|---:|---:|
|collection|78.476933921|78.476933922|misc|70.797236740|70.797236740|
|chi_setup|65.712288000|65.712288000|fb|69.435387328|69.435387328|
|la|75.215171910|75.215171911|split|74.057300134|74.057300134|
|gen|69.534471818|69.534471818|gtree|63.794760018|63.794760019|
|lists|73.318965677|73.318965678|cert|50.000001000|50.000001000|
|two_logs|76.489380673|76.489380674|verify|11.000001000|11.000001000|
|canon|52.636529290|52.636529291|wrapper|53.712288000|53.712288000|
|sm|68.080121360|68.080121361|—|—|—|
|exp_run|79.003894856|79.003894858|E[W] claim|77.645443771|77.645443773|

FIX-U: LA `<=6.9042e-8` + `O_lo` `<=1.8184e-10` + split `<=3.785e-12` + meter `t_run=2^{112}` `<=1.167e-10` + MR `<=1.735e-18` + group/SM `<=2.215e-61` + storage/descent `0.0` `=>` `success>=0.99999993>=0.999998`. Exact `K=7,194,244,577,235,879,602` (`K/2^{64}*0.999998>=0.39`); **`E[W]<=1+(K/2^{64})*2^{79.003894858}<=2^{77.645443773}` u**.

## 5. Declared Exploratory Heuristics, PT, Sensitivity & Ablation

- **Premises:** `H1/H2` (`rho_dB`, Murphy alpha `-0.995/-0.946`, `ExactScore2D`, `JointVor SE=0.001196`, 4,096-sample MC sectors, `C_LAT_LEAF=6.235`, Chebotarev); `H3/H3-left` (50-run 9-scale `W=16, exc=0.0592` caps `7.6e-6/11.20/1.00`, `NC27=6.5e-7`, zero `H-trim`; Gram squaring unconditional); `H-SM/H-R/H-X` (`RANK-BRIDGE.md`); `H5/H5-W/H-FM/H-ECM/H-SEP/H-EB0..H-EB3` (ZERO `0.6`, ZERO `H-EB0-3G`, ZERO shell-independence; `ADAPTIVE.md`); `H-PT` (`[2^{42},2^{65.5}]`, pop `<=1.010/1.030/0.006`, `pt_cert` `T=round(1764*416^2*196608)`, `EPS_OR_MAX=0.50%`, `lemma_e min=+0.230>0`, `exact_level_work_ir=162,651,294<=2^{27.30}`, `0/4,096` fail `0.50%`, stress `0.43%` `6/4,096` -> `0.05575<=0.056=PT_FB_EXC`, `38/38` mutants).
- **Sensitivity:** `plain_dickman_rho=77.547423`, `lat_b2+10%=78.210765`, `srt_030=77.647403`, `flat_shared=77.686244`, `de_bruijn=77.606944`, `dag_survivors x2=77.646552`, `boot_charge=4: 77.740912`, `boot_surv x4: 77.820869`.
- **Ablation (`15/15` strictly raise claim):** `all_on=77.645443771`, `ADAPT_LAD_off=82.307957790`, `FIX_LLL_32_off=77.940798094`, `SIEVE_HIT8_off=77.665839754`, `BOUND_Q2_off=77.720868737`, `LA_MONT4_off=77.657071584`, `F0_67_SCAN_off=77.648906763`, `CANON_off=77.667585597`, `SM_CRT_off=77.719353843`, `C47_RPN_off=77.803583939`, `SECTORS_off=77.674325815`, `LISTS_LS64_off=77.721441964`, `EMIT7_off=77.763337998`, `PT_off=77.862077524`, `L_LA_off=78.211857742`.
