# bn254-gt-dlp (v123-gt): Single-Threshold `1LP` Sieve-Ball Wald Boot (`R=80`), 12-Root Theorem & Worst-Case `FIX_LLL=31.2B` (`<= 2^75.581053161` u)

Track `bn254-gt-dlp`. Input: uniform `z in G_T` (`g=e(P_0,Q_0)`, prime order `r`); return `x in [0,r-1]` with `g^x=z` via (6,2) STNFS (`verify <2^{11.000001000}` u). Unit: `C=20,000` scalar AArch64 integer instructions (`-march=armv8.7-a+ls64 -mgeneral-regs-only`, `simd=0`; disclosed `1`-Ir `FEAT_LSE`/`FEAT_LS64` exploratory-v1 ISA assumption; no SIMD/DC ZVA/fp64/TABM/C/routers/`x18`; all movement charged, `STORAGE.md` §2; `p_num=0`). Verifier `audit_bn_cm.py`: `39/39` default `5.0s` (`<50 KiB`), `kernels` `4.6s`, `boot_evidence` `5/5` (`6.5s`).

Wave-20 upgrade (**eliminates `H-EB0`/`H-EB1`/`H-EB2`/`H-EB3` completely**: zero 3-gate cascade, zero `B[0]`-only selection, zero empirical LLL mean envelope, zero redraw loop): replaces the `B[0]`-only boot with a **Single-Threshold `1LP` Sieve-Ball Wald Boot** over `B_{12}(80)` (`U[80]=45,900,097,950,907,999,286,464` antipodal pairs, `M_CAP=1812, S_min=770, tau=1042, x=146, A=175, A3=112, D2=3.0, BA=4.0, C_2=4.0, p_amgm=0.95`), charging unconditional worst-case `FIX_LLL=31.2B` on every trial (`Phi_tree<=0.431909`, `E[runs/log]<=1.760280`, **`two_logs<=2^{74.559939012}` u**). No prior verdict is a premise.

## 1. Tower, Exact Algebra, `{2,3,7,19}` Passive Jensen & CRT SM

BN254: `u=4965661367192848881`, `p=36u^4+36u^3+24u^2+6u+1` (254b), `r=36u^4+36u^3+18u^2+6u+1` (254b, `6|r-1`, `ord_r(p)=12`, `gcd(r,p^6-1)=1`). `K_h=Q[y]/(h(y))` (`h=y^6-2y^5+y^4+2y^3-4y+3`, `w=-y^5+y^4-y^2-2y`, `O_h=ZK_NUM/3`, `disc=-184,832`). `MONIC_M1`: `f_{M1}=x^8+(8+5w)x^6+(30+6w)x^4+(-4-7w)x^2+(-5-2w)` (`r_2=24, epsilon_f=r^2-1`), `g_{M1}=((u+1)w+2)a^2+b^2` (`r_2=6, epsilon_g=r-1`). Live: `verify_tower_algebra_and_crt`, `verify_exhaustive_fd` (`min_lo=+0.449890`, `eps_G_hi=2.588e-5`, `unit_index1_proved=True`), `{2,3,7,19}` Passive Jensen `ET()` (`2,979` `Fraction` classes, `trunc_f=8.00153<=8.03358`, `trunc_g=5.37781<=5.41069`), CRT SM (`24` quad `508`b + `12` lin `254`b mod `r^2`, `0` errs, `DESC.Bv(508)[0]=1,685`) -> **`sm<=2^{65.512745118}` u**.

## 2. Stage-1 & Stage-2: C47 Sieve, `448 KiB` `EMIT8`, `+ls64` R8 NTT & 2-Phase Drain

`E_{12,trunc} cap JointVor` (`log2_V<=88.291537<=92.60`, `B_f=B_g=2^{63.5}`, `P_min=19`, `sl=88`, `U'=2^{56.488986}`, `exc=0.0387`, `R_a=388.56`, `R_{b,GA}=516.07`, `sup|N_f|<=395.53<448`, `sup|N_g|<=470.58<512`). C47 (`N_sc=25,699,085,723,765`, `N_L=2^{27}`, `P_B1_SPLIT=31, P_cut=36, P_lat=41, P_top=63.5`, `DELTA=1.50%`):
1. **Band-1 `[2^{19},2^{41})` (`rep_lo<=1.0305<=1.15`):** `256x b1_apply`, `b1c_row` (`21.13<=21.15`), `b1_row_sec` (`4.125<=4.13`), `lists_node_max<=2^{59.6825}` B, `C_LIST_B1=5.78` -> **`lists<=2^{71.626598781}` u**.
2. **All-64-Shell `448 KiB` `EMIT8`+`EMIT9` Band-2 `[2^{41},2^{63.5}]` (`lat_b2<=3.9743<=4.25`, `lat_lll<=0.1117<=0.85`, `C_LAT_EMIT=4.673`, `C_LAT_LEAF=5.933`):** `E_0<=2^{63.9505}` B, `C_LAT_LLL=2^{27.87}` (`245,179,145`), `C_LAT_EXC=2^{25.15}` (`36,994,784`), 2-phase drain (`verify_dist_handoff`, `0` hooks): `e8<=26.0`, `e9=1.27150<=1.272`, `PT_BUILD_IR=2^{27.19}`, `ht_pool` max `5.9325<=5.933`, `0/4,096` fail `1.50%`, `PT_FB_EXC=0.050>=0.04981`, `38/38` `t5` + `11/11` `pop` PASS.
3. **Scan, Stage-B (`+ls64` R8 NTT) & `canon`:** `C_SCAN_ZERO=0.208`; `C_SRT_G_LEAF=26,400>=26,374`; `F0_67_ON`; `+ls64` R8 4-tier NTT (`26.20/26.52/27.90/44.20`, caps `150/250`, `0` errs -> `cof<=0.5254`), total `<=5.8578<=7.05` Ir/cell -> **`collection<=2^{76.554179221}`**, **`canon<=2^{50.071732417}`**, **`split<=2^{69.395313288}` u**.

## 3. Stage-3 Filtering (H3) & 24-Vec `LD64B` Cauchy-Binet Gram BW LA

Zero-skip 9-scale `2^{20}..2^{28}` `W=14` `H3` ladder (`(63.5,63.5), exc=0.0387, TEXC_REL=2.0e-6`, `50/50` zero-loss, `min_ncols_all50=4>=3`, `min_ncols_28=76>=50`, `max_rel_fit_err=0.1300<0.15`, `beta=4.809>1.4`, `max N_sw_U_28<=2.3321e-6<3.05e-6`, `max k5_exp_28<=9.1687<10.60`, `NC_CAP=3.8e-7`, `tab_r<=0.7242<1.00`, peel `exc_crit=0.037352<0.0387`, `h=0.998490`) feeds unmodified `M` (`0` drops) to `M_gram=M_prod^T D_alpha M_prod` (`RANK-BRIDGE.md` §1; `_seg_mont4_cios=162<=167`, `bw=(384,24)`, `C_UNIT_5=5.87`, `c_tail_z6=364`) -> **`gen<=2^{64.283613967}`**, **`la<=2^{69.611196781}`**, `mem_1own<=2^{59.3274}` B.

## 4. Stage-4: Single-Threshold `1LP` Sieve-Ball Wald Boot (`R=80`, `D2=3.0`, `BA=4.0`, `C_2=4.0`)

944-row `0.25`-bit DP `plan59` (`cells[2..117]`) + 92 `0.1`-bit bottom leaves (`[54.4,59.0]->54.4`, `1,036` nodes, `0.00` err, `bot_mu_min>=1857.82`, `bot_p0_max<=0.001076`, `mu_min>=501.00>=500`, `p0_max<=0.003977<=0.005`), Citardauq `_desc_bound_q2_line8`, `desc_sieve_hit8` (`5.51<=5.99`), `PAIR_SETUP=8.417M`, uncapped worst-case **`FIX_LLL=31.2B>=31,174,551,370`**, `G_HI_ONE_ON=True`, `DESC_B1_6D6D_ON` (`116/116` radii incl. `R=80`, `414` hits `0` errs, `max_stor_log2=78.06`), and **Single-Threshold `1LP` Sieve-Ball Wald Boot (`ADAPTIVE.md` §1)**:
- **Unconditional LLL + Exact Integer `G_6` Gershgorin Cap (`P(Abort)===0`, Zero Redraw Loop, Zero `H-EB3`):** Each i.i.d. fresh-`e` trial runs ONE uncapped `+ls64` Bareiss LLL charged at unconditional worst-case `FIX_LLL=31.2B` (`~126.6` calls total = `2^{27.5}` u). From `verify_exhaustive_fd` (`eps_G_hi=2.588e-5<1e-4`) and `max_k|(u+1)sigma_k(w)+2|/(w_a/w_b)=0.99999957<1`, triangle inequality + Gershgorin on exact integer `M_int` + AM-GM prove `log2|N_g(v)|<=6*log2(gersh_int*6400*(1+1e-4)/(753729*w_b))` for ALL `v in B_{12}(80)`. Trial sieves iff `|N_g(B[0])|>=2^{1680}` AND `M_g(B)<=2^{1812}` (else skip and count as failed Wald trial; `512/512=100%` pass in `amgm512`, `b0_min=1694.4`, `g80_max=1811.1`, `4` live replays `[0,170,340,511]`, `0` errs; charged at `p_amgm=0.95`).
- **Unconditional 12-Root Lower-Norm Theorem (`f_good=0.788356`) & Exhaustive `312`-Interval Strict Outward `1LP` Monotonicity:** On every fiber `t->f(t)=N_g(tB[0]+v_0)` (`(c_1..c_{11}) in B_{11}(80)`), `|a_{12}|>=2^{1680}` implies `|f(t)|<2^{1500} => min_j|t-Re(r_j)|<=2^{-15}<1/2` (at most `12` integers = `6` antipodal pairs/fiber). Exact integer theta-series `B_{11}(80)=1,619,079,605,355,383,187,065` proves `>=f_good=1-6*B_{11}(80)/U[80]=0.788356` of pairs in `B_{12}(80)` satisfy `2^{1500}<=|N_g(v)|<=2^{1812}`. Strict outward `p1_real_strict` (`29` exact 1-bit bins `[146..175]` with `(mlo-t1,mhi-t0,tb-t1)` and `0.999` Mertens factor) verifies `mono_bad=0` across all `312` intervals `[1500..1812]`, `min_k=1811`, `p_ref=1.111173e-23`.
- **Two-Tier `A3=112` Sieve + Single `ECM(146)` + Free MR(`<=175`) + Paley-Zygmund (`C_2=4.0`, `BA=4.0`, `D2=3.0`):** Tier-1 (`s_59>=658`, `BP_g=3.882e-7<<0.05`, `c_t1=2^{54.095}` u) filters to exact `s_59>=770` (`N_{>59}<=2^{1042}`), Tier-2 runs ONE `ECM(146,1042,0.999)` + `(18+1)*PRIME` (`c_t2=2^{66.082}` u). Global-max `psurv512` over `[1500..1812]` and `[S_thr..1499]` (`D2=3.0`, zero monotonicity assumption) gives `c_ball<=2^{66.746}` u (`c_sieve=2^{65.307}` u). With `mu_1ball=0.033164`, Paley-Zygmund `P(M>=1)>=mu/(1+4.0*mu)` yields `p_trial=0.027816`, `E[trials/root]=35.951`, `KNAP-SG` (`nA=146, nB=175, kA=18, tau=1042, sc=2, n_gates=1`) gives `Phi_tree<=0.431909`, `E[runs/log]<=1.760280`, **`two_logs<=2^{74.559939012}` u** (`two_boot_exp<=73.730150`, `two_dag<=73.366928`, `p_descent_fail=0.0`). Corroborated live in `boot_evidence` (`5/5` PASS, `6.5s`): `sieve_ball_amgm_and_mono_audit`, `mini_sieve_ball_audit` (`u=-3`: `mu=3.097x, C2=0.0, surv=2.736<3.0`; `u=+5`: `mu=1.371x, C2=0.0, surv=0.380<3.0`), `prod_lll_eb_replay`, `prod_s24_4096_audit`, `prod_p59_p88_80_witness_audit`.

## 5. Itemized 15-Row Ledger, FIX-U & Exact Rational Gate

|Row|Comp.|Decl.|Row|Comp.|Decl.|
|---|---:|---:|---|---:|---:|
|collection|76.554179220|76.554179221|misc|68.613302331|68.613302331|
|chi_setup|65.712288000|65.712288000|fb|67.480125643|67.480125643|
|la|69.611196781|69.611196781|split|69.395313287|69.395313288|
|gen|64.283613967|64.283613967|gtree|61.145913345|61.145913345|
|lists|71.626598781|71.626598781|cert|50.000001000|50.000001000|
|two_logs|74.559939012|74.559939012|verify|11.000001000|11.000001000|
|canon|50.071732417|50.071732417|wrapper|53.712288000|53.712288000|
|sm|65.512745118|65.512745118|—|—|—|
|exp_run|76.939504245|76.939504246|E[W] claim|75.581053160|75.581053161|

FIX-U: CB+SZ `<=1.04163e-8` + split `<=1.496e-13` + meter `t_run=2^{112}` `<=3.025e-11` + MR `<=1.735e-18` + group/SM `<=4.560e-60` + storage/descent/num `0` `=>` `success>=0.99999998>=0.999998`. `K=7,194,244,577,235,879,602`; **`E[W]<=1+(K/2^{64})*2^{76.939504246}<=2^{75.581053161}` u** (`75581053161/1000000000`).

## 6. Declared Exploratory Heuristics

- **H1/H2:** `rho_dB` + coprime-to-6 alpha (`-0.995/-0.946`, `+0.08` pad), 2,979-class `{2,3,7,19}` CRT, `ExactScore2D`, `E_{12,trunc} cap JointVor`, 4,096-sample MC sectors, 12D Lattice B2 HT (`C_LAT_LEAF=5.933`), Chebotarev caps `0.30/0.08/0.16/0.20`.
- **H3/H3-left:** Zero-skip 9-scale `2^{20}..2^{28}` `(63.5,63.5), exc=0.0387, W=14, TEXC_REL=2.0e-6` 4-cap envelope `3.05e-6/3.05e-6/10.60/1.00` (`50/50`) & `c_M/U'<=3.8e-7`. Gram squaring is unconditional.
- **H-SM/H-R/H-X (`RANK-BRIDGE.md` §1):** Trivial `chi`-isotypic `Cl[r]` & full ranks `4,1`; `H-R` on unmodified `A_rect`; Coppersmith BW `H-X` on `M_gram`.
- **H5 / H5-W / H5-C / H-ECM / H-SEP (`ADAPTIVE.md` §§1–2; `H-EB0`/`H-EB1`/`H-EB2`/`H-EB3` ELIMINATED):** `p0_floor=0.001` and `2.0*psurv512_hi` (DAG), `G===1.0` on `[54.4,59.0]`, 1-rung T2 ECM (`SEPARATION>=0.60`); on the `R=80` boot ball, single-threshold `1LP` smoothness (`BA=4.0`), global-max `H5-W` survivor cap (`D2=3.0`), Paley-Zygmund dispersion (`C_2=4.0`), and `p_amgm>=0.95` (`512/512=100%` in `amgm512`). Unconditional worst-case `FIX_LLL=31.2B` eliminates `H-EB3`.
- **H-PT (§8):** `kernels_pt.s` realizes §8 (`(CW=26,PB=28,CW3=24,EB=26)`, `DELTA=1.50%`, `PT_FB_EXC=0.050`, `PT_BUILD_IR=2^{27.19}`). Zero new heuristic families added.

## 7. Sensitivity, Ablation & Audit Summary

- **Sensitivity:** `plain_dickman_rho` `75.446007`, `lat_b2+10` `76.482693`, `srt_030` `75.582828`, `flat_shared_arena` `75.653645`, `dB_tighter` `75.578472`; boot stress: `claim_if_boot_charge_8` `75.712579`, `claim_if_boot_c2_x4` `75.634840`, `claim_if_boot_survivors_x4` `75.849776`, `dag_survivors_x2` `75.609766`.
- **Ablation (`41` states, all `40` raise claim):** `shipped_all_on` `75.581053160`, `BOOT_BALL_off` `75.697194331`, `BOOT_3G_off` `77.862301360`, `NTT_R8_off` `75.581572523`, `DESC_B1_6D6D_off` `75.669207397`, `BOUND_CELL_Q2_off` `75.729811126`, `v75_all_off` `75.924440086`, `F0_67_off` `75.590296654`, `PJ719_off` `75.597844546`, `v73_all_off` `77.039787177`; `descbk`: `PAIR_off` `75.910777`, `FIXB_off` `75.581053` (`boot_fix_ir` `31.2B->2^{40}`), `all_off` `76.015296`, `HIT_off` `75.697653`, `SCANZERO_off` `75.596887`, `IDEAL_off` `75.581370`, `OMEGA_off` `75.583401`.
- **PT/Audit (§8):** `T=round(1764*388.56^2*196608)`, `lemma_e min=+1.961>0`, `C_LAT_EXC=2^{25.15}`, `D(O):=p*J_fix/V_lo+26/G` (`V_lo=2^{88.20}`), `0/4,096` fail `1.50%`, stress `1.28%` (`0.04981<=0.050`), 16-seed max `5.9325<=5.933`, `E_0<=2^{63.9505}` B; `audit_bn_cm.py` `39/39` default (`5.0s`, `<50 KiB`) + 14 parts (`kernels` `4.6s`, `boot_evidence` `5/5` `6.5s`) PASS; `clang -arch arm64 -march=armv8.7-a+ls64 -mgeneral-regs-only -Wall -Wextra -Werror` `0/0`.
