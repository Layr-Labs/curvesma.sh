# bn254-gt-dlp (v67-nohtrim): `(63.50,63.50)` `exc=0.120` `W=22`, Zero-Row-Deletion Normal-Equations LA (`D_R A^T D_L A`), `64x256 KiB` `EMIT8` + `b4->b3`, Hensel-CRT SM, `{2,3,7,19}` Jensen & `12D-2G` Boot (`BA=2, D2=2`): E[W] <= 2^78.610309336 u

Track `bn254-gt-dlp`. Input `z` uniform in `G_T` (`g` generator, prime `r`); recover `x in [0,r-1]` via (6,2) STNFS, verify `g^x==z` in `F_{p^{12}}` (`<=1.5e7` Ir `<2^{11.000001}` u, `wrapper<=2^{53.712288}` u). Unit: `C=20,000` scalar AArch64 integer ops (`armv8.7-a+ls64`, `simd=0`, `1`-Ir `STADDB/LDADD/LD64B/ST64B`, no NEON/SVE/DC ZVA/fp64/C/`x18`, `p_num=0`). Self-contained (`audit_bn_cm.py`, `37/37` default + 11 parts; `bn254-c6-v67-nohtrim-gt`, `2^{78.610309336}`). No prior verdict or score is a premise.

## 1. Tower, Algebra, Hensel-CRT SM & Geometry

BN254: `u=4965661367192848881`, `p=36u^4+36u^3+24u^2+6u+1`, `r=36u^4+36u^3+18u^2+6u+1` (`6|r-1, ord_r(p)=12, gcd(r,p^6-1)=1`). CZ map `<=2^{30}` Ir (`chi_setup<=2^{65.712288}` u). `C_6` `K_h=Q[y]/(h)` (`h=y^6-2y^5+y^4+2y^3-4y+3`), `w=-y^5+y^4-y^2-2y` (`norm_w=216, sigma(w)==w`), `tau=Frob^{10}`. `MONIC_M1`: `f_{M1}(x)=x^8+(8+5w)x^6+(30+6w)x^4+(-4-7w)x^2+(-5-2w)` (deg 48, `r_2=24`, `[2,2,2,2]` mod `r`, `eps_f=r^2-1, norm_f_const=729`), `g_{M1}(a,b)=((u+1)w+2)a^2+b^2` (deg 12, `r_2=6`, `[1,1]` mod `r`, `eps_g=r-1`).
- **Hensel-Split CRT Schirokauer Map (`sm_hensel_crt_r2_ok=True`):** `h(y)` splits into 6 linear roots mod `r` lifted mod `r^2`; at each root, `f(x,y_i)=F_4(x^2)` splits into 4 monic quadratics `x^2+-a_{ij}x+b_{ij}` mod `r^2` (24 quadratic `f`-factors + 12 linear `g`-factors), live-verified bit-for-bit against degree-8 exponentiation mod `f(x,y_0)`. Billed conservatively at `SM_HENSEL_CRT_IR=80,000,000` Ir/rel -> **`sm<=2^{65.403674895}` u**.
- Live-verified (`verify_tower_algebra_and_crt`, `verify_exhaustive_fd` `min_lo=+0.449890, eps_G_hi=2.588e-5, unit_index1_proved=True, prod_bits_9=576.0, stor_bound.py`).

## 2. Stage-1 & Stage-2: C47 Sieve, `{2,3,7,19}` Passive Jensen, `64x256 KiB` `EMIT8` + `b4->b3`, Ellipsoid-DP & `NTT2`

- `E_{12,trunc}={Q(a)+Q(b)<=1,Q(a),Q(b)<=17/20} cap JointVor` (2M HNF): `log2_V=90.797466<=90.9000`, `(B_f,B_g)=(2^{63.50},2^{63.50})`, `P_min=19, sl=94.0, U'=2^{56.488985}`, target `0.120*U'`, `+0.005` b `>3.78*SE` (`SE=0.001244`), `R_a=449.07, R_{b,GA}=596.44, V_b=2^{49.1783}, N_a=2^{45.1368}, N_5=2^{37.4392}, L_b=207.60, L_max=422.91, sup log2|N_f|=405.55<448, sup log2|N_g|=473.09<=512`.
- **Exact `{2,3,7,19}` Passive Jensen (`v32_verify.py::get_exact_23719_classes`):** Exact `Fraction` convolution of `{2,3,7,19}` with zero flooring, tail `<1e-5` conservatively folded into `(0,0)`, `{2,3,7,19}` excluded from `Retention` (`excl=(7,19)`). `ExactScore2D` (`scale=1/3, u8_thr_max=128, u8_max_val=173<=255, bstep=0.5`): `r_g=0.991346, sf=1.9374e-6, s0=2.7287e-7`.
- **C47 (`N_sc=52,318,164,377,909, N_L=2^{30}, P_min=19, P_B1_SPLIT=32.0, P_cut=37.0, P_lat=43.50, P_top=63.50`):**
  1. **B1 `[2^{19},2^{43.50})` (`rep_lo=1.2369, occ_sb=hi_ap=0`):** B1a `16x16` (`S=0.711,624`), B1b `4x4` (`S=0.810,42.2`), B1c `b_0`-chord (`2.3975<=2.50, 7.3696<=7.45`), `83,974,228<=2^{30}` shards (`lists<=2^{74.234711}` incl. `a/b` dedup; `canon<=2^{55.154746}`; `misc<=2^{69.550549}`).
  2. **64/64 `256 KiB` `EMIT8`/`EMIT9` B2 `[2^{43.50},2^{63.50}]` (`lat_b2=3.3315, lat_lll=0.1892, C_LAT_LEAF=5.760`):** `R_A_MAX=465`, `64/64` `256 KiB` (`cp=32,759, T_m=8,184, E_0<=2^{63.785963}` B), `emit8_lazy_flush_ls64` (`<=1.75`), `EMIT9` (`<=1.268`), `body_4->body_3` incremental `(c1,c0)` recurrence (`FP_CL[2]=70, PT_OLD_HAND=39, b43_inc_ok=True`). **Sturm Bareiss 12D LLL (`3/4->24/25, KAPPA=0.71`):** `<=1,900,857,152<=2^{30.83}=C_LAT_LLL` (`p<2^{64}`). **Ellipsoid-DP (`fd_bounds.py::_edp`, `gb=2048`):** Lemma E (`p<=2^{64}, 448.0<=R_a`, `I=9,216>=2*4,352`) -> `exact_nodes<=17,722, fp_above<=20,101`, **`165,315,951<=2^{27.31}=C_LAT_EXC`**. `PT_BUILD_IR=2^{30.80}`. `ht_pool.b85` (`4,096` orbs, `R_a=450.0, log2_V=90.806, p_lat=43.5`, `80.1%` `EMIT8`): `R=5.6108+-0.0199, pooled_bound<=5.7539<=5.760` (`k_live=4`, all `16/16` seeds, `0` replay errs, `0/4,096` fb at `0.50%`, `PT_FB_EXC=0.040>=0.03821`).
- **Scan, `L_g=8` SRT & `NTT2`:** `C_SCAN_G8=773/4096` (`scan_zero=0.2217`); S1 (`14,327<=15,000`), S2 `L_g=8` (`497,392` B, `34,223<=34,250`), `L_f=51` `F_0` (`<=2^{63.8689}` B, Hybrid NTT + `NTT2` `b in {54..44}`) -> `cof=0.5873`, **`5.5664` Ir/cell** (`collection<=2^{78.986490898}`).

## 3. Stage-3 Filtering (`H3`, Zero Row Deletion) & Proved Cauchy–Binet Normal-Equations BW LA

DZ cutoff: `exc_crit=0.078598<0.120`, `surplus_u=0.0001282>0.000060=10*TEXC_REL` (`2.137x`). 9-scale `2^{20}..2^{28}` `W=22` H3 (`(63.50,63.50), exc=0.120`, `42/42` zero-loss, strictly monotone on `N_sw/U, N_l/U`). **ZERO rows are deleted after merge (`LLA_ON = False`):** all `R = N_sw <= NU_SW_CAP * U' = 7.20e-6 * U' <= 2^{39.4055}` merged rows and `N_l <= NU_L_CAP * U' = 7.19e-6 * U' <= 2^{39.4035}` live columns (`D = N_l + 5, K5<=9.80, W_ROW=22.5, TAB_R<=1.0`) are retained untouched in `A = [M_prod | S_prod] in F_r^{R x D}`.
- **Proved Cauchy–Binet Normal Equations (`RANK-BRIDGE.md` Thms 1–4, `bw=(24,4)`):** Form `G = D_R A^T D_L A in F_r^{D x D}` with uniform `D_L in (F_r^*)^R`, `D_R in (F_r^*)^D` and **100% dense 64-bit random projections `X in [0,2^{64}-1]^{24 x D}, Z in [0,2^{64}-1]^{D x 4}`** (`C_X=48` Ir/entry, `z6_spmv_ls64_2vec` `5.5058<=5.51`, tail `<=480.0`, `Ai_fwd=701.47`, both forward `A` and transpose `A^T` + `5`-col `S_prod`/`S_prod^T` + `D_L`/`D_R` fully priced). From `H-R` alone (zero row-trimming premise, zero sparse-projection observability premise): Thm 1 proves `ker(G)=ker(A)` w.p. `>=1-(D-1)/(r-1)`; Thm 2 proves `D-1` distinct nonzero eigenvalues and diagonalizability w.p. `>=1-(D-1)^2/(r-1)`; Thm 3 proves dense block-Vandermonde controllability/observability w.p. `>=1-2(D-1)/2^{64}`; Thm 4 gives total LA failure `<=2(D-1)/2^{64}+D(D-1)/(r-1)<=7.88349e-8` (`la<=2^{77.693561}, gen<=2^{60.379532}, mem_1own<=2^{59.1459}` B, `split<=2^{70.315542}`, `g^x==z` verify `<2^{11.000001}` u).

## 4. Stage-4: Clean `12D-2G` Boot (`BA=2, D2=2, p0_floor=0.001`), Exact `BP(544)` & DP `plan59`

Exact-integer `12D` Bareiss LLL (`delta=9/10`, `univ_boot_wc_ir_int=960,960,331,872<=2^{39.81}=FIX_LLL`, `boot_dp_fix_ir=970,909,221,024` Ir billed in full, `ALPHA_G=-0.946`, `|N_g|<2^{1975}`) with `BA=2.0` (`1/2` usable), `D2=2.0` (`2x` survivors on Gate 1 & Gate 2), and `p0_floor=0.001` (`P(M=0|slot)<=max(0.001,(1+0.5*mu)^{-1})`, `mu_min>=1001.12>=1000`, `p0_max<=0.001994<=0.002`). Combined with 4-op `EMIT8` `desc_sieve_hit` (`5.467<=5.60=SIEVE_HIT`), 1-stage `3/4` Bareiss `PAIR_SETUP` (`24,237,444<=2^{24.54}`), exact non-overlapping `[30.0,54.4) U [54.4,59.0)` boot/bottom partition (`BP(m)` `[30.0,54.4)` + `_Eb` `[54.4,59.0)` on `g`-side, Step-B `Aw=2^{59}` once per winning relation), `64`-node asym `(f,g)` DP `plan59` (`cells[2..117]`, `R_bot=74, b_main=63.50, jc=54.4`), `DESCBK` 6/6, 1-rung T2 Suyama-12 ECM (`boot=[185,80,12,1], ea=[3,1220], b_mid=132.5, tau2=740.0, x_EA=62.9375`, `246` targets), DF (`<=2^{60.4664}` B), and `KNAP-2G`: `Phi_tree<=0.549061<=0.55`, `E[runs/log]<=2.217595<=2.50`, `two_logs<=2^{78.059355063}` u (`two_dag=77.634134, two_boot_exp=76.089480, p_fail=0`). Genuinely stricter sensitivities: `BA=4.0` (`1/4` usable) `->2^{78.705098}`, `4x` raw survivors (`2x` on top of `D2=2`) `->2^{78.617568}`.

## 5. Itemized 15-Row Ledger (`bn254-gt-dlp`), FIX-U & Gate

|Row|Comp.|Decl.|Row|Comp.|Decl.|
|---|---:|---:|---|---:|---:|
|collection|78.986490898|78.986490898|misc|69.550548142|69.550548143|
|chi_setup|65.712288|65.712288|fb|67.480125643|67.480125643|
|la|77.693560310|77.693560311|split|70.315541626|70.315541626|
|gen|60.379531691|60.379531692|gtree|61.458740291|61.458740291|
|lists|74.234710610|74.234710611|cert|50.000001|50.000001|
|two_logs|78.059355062|78.059355063|verify|11.000001|11.000001|
|canon|55.154745117|55.154745118|wrapper|53.712288|53.712288|
|sm|65.403674894|65.403674895|exp_run|79.968760419|79.968760421|
||||claim|78.610309334|78.610309336|

FIX-U (conditional on exploratory premises below): proved normal-eq LA `<=7.88349e-8` + split `<=2.82962e-13` + meter `t_run=2^{112}` `<=2.27844e-10` + MR `<=1.73473e-18` + group/boot/SM `<=5.90051e-62` + descent/storage/num `0.0` `=>` `success>=0.99999992>=0.999998`. Gate `K=7,194,244,577,235,879,602` (`K/2^{64}*0.999998>=0.39, (K-1)/2^{64}*0.999998<0.39`); `E[W]<=1+(K/2^{64})*2^{79.968760421}<=2^{78.610309336}` u.

## 6. Declared Exploratory Heuristics

- **H1/H2:** `rho_dB` + alpha (`-0.995,-0.946`), exact `{2,3,7,19}` CRT (`excl=(7,19)`), `ExactScore2D` (`scale=1/3, bstep=0.5, pad=0.270`, `g`-SRT `(14,60.0)`), uniform `E_{12} cap JointVor` (`SE=0.001244`), HT sectors (`0.711/624/0.711/0.810/42.2`), 16-run 4,096-orbit HT `[43.5,63.5]` (`C_LAT_LEAF=5.760`), Chebotarev `0.30/0.080/0.17/0.20`.
- **H3 (`LLA_ON = False`, Zero Row Deletion):** 9-scale 4-cap (`7.20e-6/7.19e-6/9.80/1.00`, `C_UNIT_5=5.51, c_tail_z6=480.0`, `42/42` zero-loss); zero rows trimmed after merge, `N_l<=7.19e-6 U'`, `R=N_sw<=7.20e-6 U'`, `W_ROW=22.5`, `bw=(24,4)`.
- **H-SM/H-R (`RANK-BRIDGE.md` §1):** Thms 1–4 unconditionally prove exact kernel preservation `ker(G)=ker(A)`, `D-1` distinct nonzero eigenvalues, and dense 64-bit `(X,Z)` block-Vandermonde controllability/observability from `H-R` alone (`main_matrix<=7.88349e-8`).
- **H5/H-ECM/H-EB0-2G..3 (`ADAPTIVE.md` §1):** Declared exploratory-v1 conditional zero-count premise `P(M=0|slot)<=max(0.001,(1+0.5*mu)^{-1})` (`mu_min>=1001.12, Phi_tree<=0.549061`, live `MONIC_M1` adaptive `0/18` zeros); 2-gate `2.0*psurv512_hi` (`H-EB0-2G`, `D2=2.0`, `boot_evidence` `u=-3` `g2=0.7333`, `u=5` `g2=0.6546`, `4x` raw surv `->2^{78.617568}`); `H-SEP>=0.60` (`246` targets); usable `>=1/2` (`BA=2.0, ALPHA_G=-0.946`, `256`-lat `F=1.0275`, `boot_mini` CI95 `>=0.5732>=0.50`, `BA=4.0->2^{78.705098}`); pairs `<=2^{30}`; `3-SE` MC error.
- **H-PT (`KERNELS.md` §5):** `kernels_pt.s` (`6/27/38`), `PT_ROWS=1.009, CANDS=1.031, EXTRA=0.006, PT_FB_EXC=0.040`, `c_lat_use=5.800`, `pt_cert` (`eps<=0.50%`) else `level3_fallback`.

## 7. Ablation (`part="ablation"`)

All 15 active switches strictly lower the claim (`all_on=78.610309334`, `each_switch_lowers=True`): `v61_off=79.735339646, v60_off=79.884431009, v59_off=80.326696324, v58_off=79.095399025, v55_off=80.891412411, v54_off=78.655612596, v53_off=81.459719597, v52_off=81.653424978, v51_off=81.659920249, v50_off=78.918809314, C47_RPN_off=78.835771303, SECTORS_off=78.650052650, LISTS_LS64_off=78.789631730, EMIT7_off=78.770412341, PT_off=78.921021832`.
