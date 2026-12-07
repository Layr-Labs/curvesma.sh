# bn254-gt-dlp (v122-gt): `D2=3.0` / `BA=8.0` `BOOT_TAU2=659` Uncapped 3-Gate Boot, Live `u=-55` Rare-Tail `10^{-5}` Ladder & `+ls64` Bareiss LLL (`<= 2^75.697194333` u)

Track `bn254-gt-dlp`. Input: uniform `z in G_T` (`g=e(P_0,Q_0)`, prime order `r`); return `x in [0,r-1]` with `g^x=z` via (6,2) STNFS (`verify <2^{11.000001000}` u). Unit: `C=20,000` scalar AArch64 integer instructions (`-march=armv8.7-a+ls64 -mgeneral-regs-only`, `simd=0`; disclosed `1`-Ir `FEAT_LSE`/`FEAT_LS64` exploratory-v1 ISA assumption; no SIMD/DC ZVA/fp64/TABM/C/routers/`x18`; all movement charged, `STORAGE.md` §2; `p_num=0`). Verifier `audit_bn_cm.py`: `42/42` default `5.3s` (`<50 KiB`), `kernels` `4.5s`, `boot_evidence` `7/7` (`8.3s`).

Wave-19 upgrades (zero new heuristic families): (a) **50% wider `H-EB0` envelope (`D2=3.0`) + Gate-3 knapsack optimum (`BOOT_TAU2=659.0`, `km2=60`, `b_mid2=131.5`, `+19`b wider Gate-3 raising `boot_prob>=4.2779e-17`) + `BA=8.0` (`BOOT_ALPHA_G=0.0`)** in the zero-abort uncapped fixed-threshold `B[0]`-only 3-gate boot (`H-EB2` eliminated, zero LLL abort, zero quota truncation, exact single-trial Wald; `Phi_tree<=0.531593`, `E[runs/log]<=2.134892`); (b) **live self-certifying `u=-55` (`190.7`b) rare-tail ladder (`rare_tail_u55_audit`, `0` errs):** replays all `25` 3-gate witnesses (`u_sm=4.2/4.5/4.8`, `m/LB=12.46/13.35/14.24`, `P=8.3e-5..1.7e-5`, `2,000x` deeper than percent-scale: `25/18.56=1.347x`, `10/7.51=1.332x`, `5/3.42=1.462x`) + `6` `m/LB=29.00` Gate-1 witnesses + `150` live unbiased i.i.d. `u=-55` controls (`obs=4, ctrl=5`), complementing `prod_p59_p88_80_witness_audit` (`68` `p<=2^{59}` + `7` `p<=2^{88}` Pocklington-proved primes) and `4,028` production norms `p<=2^{24}`; (c) **`+ls64` 2x8 Hensel Bareiss LLL (`FIX_LLL=31.2B>=31,174,551,370`, `C_LLL_EB=0.82B`, `4` live replays `[0,4096,8192,12287]` of `N=12,288`, `0` errs)**, `+ls64` R8 4-tier NTT & `DESC_B1_6D6D_ON`. No prior verdict is a premise.

## 1. Tower, Exact Algebra, `{2,3,7,19}` Passive Jensen & CRT SM

BN254: `u=4965661367192848881`, `p=36u^4+36u^3+24u^2+6u+1` (254b), `r=36u^4+36u^3+18u^2+6u+1` (254b, `6|r-1`, `ord_r(p)=12`, `gcd(r,p^6-1)=1`). `K_h=Q[y]/(h(y))` (`h=y^6-2y^5+y^4+2y^3-4y+3`, `w=-y^5+y^4-y^2-2y`, `O_h=ZK_NUM/3`, `disc=-184,832`). `MONIC_M1`: `f_{M1}=x^8+(8+5w)x^6+(30+6w)x^4+(-4-7w)x^2+(-5-2w)` (`r_2=24, epsilon_f=r^2-1`), `g_{M1}=((u+1)w+2)a^2+b^2` (`r_2=6, epsilon_g=r-1`). Live checks: `verify_tower_algebra_and_crt`, `verify_exhaustive_fd` (`min_lo=+0.449890`, `eps_G_hi=2.588e-5`, `unit_index1_proved=True`), `{2,3,7,19}` Passive Jensen `ET()` (`2,979` `Fraction` classes, `trunc_f=8.00153<=8.03358`, `trunc_g=5.37781<=5.41069`), CRT SM (`24` quad `508`b + `12` lin `254`b mod `r^2`, `0` errs, `DESC.Bv(508)[0]=1,685`) -> **`sm<=2^{65.512745118}` u**.

## 2. Stage-1 & Stage-2: C47 Sieve, `448 KiB` `EMIT8`, `+ls64` R8 NTT & 2-Phase Drain

`E_{12,trunc} cap JointVor` (`log2_V<=88.291537<=92.60`, `B_f=B_g=2^{63.5}`, `P_min=19`, `sl=88`, `U'=2^{56.488986}`, `exc=0.0387`, `R_a=388.56`, `R_{b,GA}=516.07`, `sup|N_f|<=395.53<448`, `sup|N_g|<=470.58<512`). C47 sieve (`N_sc=25,699,085,723,765`, `N_L=2^{27}`, `P_B1_SPLIT=31, P_cut=36, P_lat=41, P_top=63.5`, `DELTA=1.50%`):
1. **Band-1 `[2^{19},2^{41})` (`rep_lo<=1.0305<=1.15`):** `256x b1_apply`, `b1c_row` (`21.13<=21.15`), `b1_row_sec` (`4.125<=4.13`), `lists_node_max<=2^{59.6825}` B, `C_LIST_B1=5.78` -> **`lists<=2^{71.626598781}` u**.
2. **All-64-Shell `448 KiB` `EMIT8`+`EMIT9` Band-2 `[2^{41},2^{63.5}]` (`lat_b2<=3.9743<=4.25`, `lat_lll<=0.1117<=0.85`, `C_LAT_EMIT=4.673`, `C_LAT_LEAF=5.933`):** `E_0<=2^{63.9505}` B, `C_LAT_LLL=2^{27.87}` (`245,179,145`), `C_LAT_EXC=2^{25.15}` (`36,994,784`), 2-phase drain (`verify_dist_handoff`, `0` hooks): `e8<=26.0`, `e9=1.27150<=1.272`, `PT_BUILD_IR=2^{27.19}`, `ht_pool` max `5.9325<=5.933`, `0/4,096` fail `1.50%`, `PT_FB_EXC=0.050>=0.04981`, `38/38` `t5` + `11/11` `pop` PASS.
3. **Scan, Stage-B (`+ls64` R8 NTT) & `canon`:** `C_SCAN_ZERO=0.208`; `C_SRT_G_LEAF=26,400>=26,374`; `F0_67_ON`; `+ls64` R8 4-tier NTT (`26.20/26.52/27.90/44.20`, caps `150/250`, `0` errs -> `cof<=0.5254`), total `<=5.8578<=7.05` Ir/cell -> **`collection<=2^{76.554179221}`**, **`canon<=2^{50.071732417}`**, **`split<=2^{69.395313288}` u**.

## 3. Stage-3 Filtering (H3) & 24-Vec `LD64B` Cauchy-Binet Gram BW LA

Zero-skip 9-scale `2^{20}..2^{28}` `W=14` `H3` ladder (`(63.5,63.5), exc=0.0387, TEXC_REL=2.0e-6`, `50/50` zero-loss, `min_ncols_all50=4>=3`, `min_ncols_28=76>=50`, `max_rel_fit_err=0.1300<0.15`, `beta=4.809>1.4`, `max N_sw_U_28<=2.3321e-6<3.05e-6`, `max k5_exp_28<=9.1687<10.60`, `NC_CAP=3.8e-7`, `tab_r<=0.7242<1.00`, peel `exc_crit=0.037352<0.0387`, `h=0.998490`) feeds unmodified `M` (`0` drops) to `M_gram=M_prod^T D_alpha M_prod` (`RANK-BRIDGE.md` §1; `_seg_mont4_cios=162<=167`, `bw=(384,24)`, `C_UNIT_5=5.87`, `c_tail_z6=364`) -> **`gen<=2^{64.283613967}`**, **`la<=2^{69.611196781}`**, `mem_1own<=2^{59.3274}` B.

## 4. Stage-4: `D2=3.0` / `BA=8.0` `BOOT_TAU2=659` Uncapped 3-Gate Boot & `u=-55` Rare-Tail Audit

944-row `0.25`-bit DP `plan59` (`cells[2..117]`) + 92 `0.1`-bit bottom leaves (`[54.4,59.0]->54.4`, `1,036` nodes, `0.00` err, `bot_mu_min>=1857.82`, `bot_p0_max<=0.001076`, `mu_min>=501.00>=500`, `p0_max<=0.003977<=0.005`), Citardauq `_desc_bound_q2_line8`, `desc_sieve_hit8` (`5.51<=5.99`), `PAIR_SETUP=8.417M`, uncapped **`FIX_LLL=31.2B>=31,174,551,370`**, `G_HI_ONE_ON=True`, `DESC_B1_6D6D_ON` (`116/116` radii, `414` hits `0` errs, `max_stor_log2=78.06`), and **zero-abort uncapped fixed-threshold `B[0]`-only 3-gate boot (`D2=3.0, BA=8.0, BOOT_TAU2=659.0, BOOT_ALPHA_G=0.0`, `ADAPTIVE.md` §1)**:
- **Zero LLL Abort (`P(Abort)===0`), `H-EB3` (`C_LLL_EB=0.82B`) & Zero `H-EB2`:** `N=12,288` production runs (`mean_ub=690.71M`, `max_ub=724.38M`, `[0,31.2B]` envelope `818.14M<=0.82B`, `4` live replays `[0,4096,8192,12287]`, `0` errs); `v=B[0]` eliminates `H-EB2` (`pair_loss===0.0`), `CS<=1.023B`, `E[W_trial]<=2^{32.1181}` Ir.
- **Uncapped `E_use(N)`, `H-EB0` (`D2=3.0`), `H-EB1` (`BA=8.0`) & `boot_evidence` (`7/7` PASS, `8.3s`):** `boot=[175,96,22,0], ea=[0,1340], x_EA=59.0` => `#A<=22,#B==0`; `E_use(N):={P_1<=2^{175}, N_{>59}<=2^{1340}, N_{>88}<=2^{1100}, N_{>131.5}<=2^{659}}`. Every survivor forwards (`100%` retention, zero quota truncation, exact single-trial Wald): `H-EB0` bounds `P(cof_g<=tau_g)<=3.0*surv_g` (`D2=3.0`, plus `C4=10.0`b norm shift in `Bj(m)`; `claim_if_boot_survivors_x4=76.125467` tests `12x` base survival); `H-EB1` asserts `P(E_use)>=(1/8)*P_df_sg(E_use;m)` (`BA=8.0`, `BOOT_ALPHA_G=0.0` adds modest `~1.07x` at slope `0.072..0.080` -> `~8.56x` combined; `claim_if_boot_charge_16=75.897879`). Corroborated live by `rare_tail_u55_audit` (`25` 3g witnesses at `m/LB=12.46..14.24`, `P=10^{-5}`: `1.347/1.332/1.462x` + `6` `m/LB=29.00` Gate-1 witnesses + `150` live unbiased controls `obs=4, ctrl=5`), `prod_p59_p88_80_witness_audit` (`68` `p<=2^{59}` `0.9947x` Mertens + `7` `p<=2^{88}` Pocklington-proved), `prod_s24_4096_audit` (`4,028` norms `p<=2^{24}`), `mini_3g_iid_m3/p5`, and `dp_quadrature_check`.
  -> **`two_logs<=2^{75.082240848}` u** (`two_dag<=73.808096`, `two_boot_exp<=74.312518`, `Phi_tree<=0.531593`, `E[runs/log]<=2.134892`, `boot_prob>=4.2779e-17`, `p_descent_fail=0.0`).

## 5. Itemized 15-Row Ledger, FIX-U & Exact Rational Gate

|Row|Comp.|Decl.|Row|Comp.|Decl.|
|---|---:|---:|---|---:|---:|
|collection|76.554179220|76.554179221|misc|68.613302331|68.613302331|
|chi_setup|65.712288000|65.712288000|fb|67.480125643|67.480125643|
|la|69.611196781|69.611196781|split|69.395313287|69.395313288|
|gen|64.283613967|64.283613967|gtree|61.145913345|61.145913345|
|lists|71.626598781|71.626598781|cert|50.000001000|50.000001000|
|two_logs|75.082240847|75.082240848|verify|11.000001000|11.000001000|
|canon|50.071732417|50.071732417|wrapper|53.712288000|53.712288000|
|sm|65.512745118|65.512745118|—|—|—|
|exp_run|77.055645416|77.055645418|E[W] claim|75.697194331|75.697194333|

FIX-U: CB+SZ `<=1.04163e-8` + split `<=1.496e-13` + meter `t_run=2^{112}` `<=3.025e-11` + MR `<=1.735e-18` + group/SM `<=4.560e-60` + storage/descent/num `0` `=>` `success>=0.99999998>=0.999998`. `K=7,194,244,577,235,879,602`; **`E[W]<=1+(K/2^{64})*2^{77.055645418}<=2^{75.697194333}` u** (`75697194333/1000000000`).

## 6. Declared Exploratory Heuristics

- **H1/H2:** `rho_dB` + coprime-to-6 alpha (`-0.995/-0.946`, `+0.08` pad), 2,979-class `{2,3,7,19}` CRT, `ExactScore2D`, `E_{12,trunc} cap JointVor`, 4,096-sample MC sectors, 12D Lattice B2 HT (`C_LAT_LEAF=5.933`), Chebotarev caps `0.30/0.08/0.16/0.20`.
- **H3/H3-left:** Zero-skip 9-scale `2^{20}..2^{28}` `(63.5,63.5), exc=0.0387, W=14, TEXC_REL=2.0e-6` 4-cap envelope `3.05e-6/3.05e-6/10.60/1.00` (`50/50`) & `c_M/U'<=3.8e-7`. Gram squaring is unconditional.
- **H-SM/H-R/H-X (`RANK-BRIDGE.md` §1):** Trivial `chi`-isotypic `Cl[r]` & full ranks `4,1`; `H-R` on unmodified `A_rect`; Coppersmith BW `H-X` on `M_gram`.
- **H5..H-SEP / H-EB0/H-EB1/H-EB3 (`ADAPTIVE.md` §§1–2; `H-EB2` ELIMINATED, ZERO LLL ABORT):** `p0_floor=0.001`, `2.0*psurv512_hi` (DAG), `G===1.0` on `[54.4,59.0]`, 1-rung T2 ECM (`SEPARATION>=0.60`), `H-EB2` eliminated (`v=B[0]`), zero LLL abort (`H-EB3` `E[lll_ir]<=0.82B`, `N=12,288`, `4` live replays), `BOOT_ALPHA_G=0.0`, zero quota truncation, and `H-EB0/H-EB1` declared directly on count-cap-free `E_use(N)` at **`D2=3.0`/`BA=8.0`/`BOOT_TAU2=659.0`**. Finite-scale `u=-55`/`-3`/`+5` audits are corroborative only; production transfer at `1711`b rests on declared `H-EB0/H-EB1`.
- **H-PT (§8):** `kernels_pt.s` realizes §8 (`(CW=26,PB=28,CW3=24,EB=26)`, `DELTA=1.50%`, `PT_FB_EXC=0.050`, `PT_BUILD_IR=2^{27.19}`). Zero new heuristic families added.

## 7. Sensitivity, Ablation & Audit Summary

- **Sensitivity:** `plain_dickman_rho` `75.573057`, `lat_b2+10` `76.546021`, `srt_030` `75.698832`, `flat_shared_arena` `75.764300`, `dB_tighter` `75.694813`.
- **Ablation (`41` states, all `40` raise claim):** `shipped_all_on` `75.697194331`, `NTT_R8_off` `75.697673529`, `DESC_B1_6D6D_off` `75.788466484`, `BOUND_CELL_Q2_off` `75.850851245`, `v75_all_off` `76.030752159`, `F0_67_off` `75.705724971`, `PJ719_off` `75.712693885`, `v73_all_off` `77.089833336`; `descbk`: `PAIR_off` `76.003121`, `FIXB_off` `80.864605`, `all_off` `80.877381`, `HIT_off` `75.814161`, `SCANZERO_off` `75.713120`, `IDEAL_off` `75.699593`, `OMEGA_off` `75.701804`.
- **PT/Audit (§8):** `T=round(1764*388.56^2*196608)`, `lemma_e min=+1.961>0`, `C_LAT_EXC=2^{25.15}`, `D(O):=p*J_fix/V_lo+26/G` (`V_lo=2^{88.20}`), `0/4,096` fail `1.50%`, stress `1.28%` (`0.04981<=0.050`), 16-seed max `5.9325<=5.933`, `E_0<=2^{63.9505}` B; `audit_bn_cm.py` `42/42` default (`5.3s`, `<50 KiB`) + 14 parts (`kernels` `4.5s`, `boot_evidence` `7/7` `8.3s`) PASS; `clang -arch arm64 -march=armv8.7-a+ls64 -mgeneral-regs-only -Wall -Wextra -Werror` `0/0`.
