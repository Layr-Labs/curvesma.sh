# bn254-gt-dlp (bn254-c6-tgcsr-v147-gt): Dual-Certified Rank-6 Short-Sublattice Tail Reserve on `C_6` STNFS (`<= 2^74.793828205` u)

Track `bn254-gt-dlp`. Input: uniform `z in G_T` (`g=e(P_0,Q_0)`, prime `r`); recover `x in [0,r-1]` with `g^x=z` via (6,2) `MONIC_M1` STNFS (`verify<=2^{11.000001000}` u). Unit: `C=20,000` scalar AArch64 integer insns (`-march=armv8.7-a+ls64 -mgeneral-regs-only`, `simd=0`; disclosed `1`-Ir `FEAT_LSE`/`FEAT_LS64` exploratory-v1 ISA assumption; RAM `<2^{64}` B/node, total `<=2^{92.0407}<2^{93}` B). No SIMD/DC ZVA/fp64/TABM/C/routers/`x18`; `p_num=0`. Self-contained with `audit_bn_cm.py` (cold `~4.8s` 30-check `default` suite; all replay modes `<=5.5s`).

## 1. Tower, Algebra & CRT Schirokauer Maps
BN254: `u=4965661367192848881`, `p=36u^4+36u^3+24u^2+6u+1` (254b), `r=36u^4+36u^3+18u^2+6u+1` (254b). `K_h=Q[y]/(h(y))`, `h(y)=y^6-2y^5+y^4+2y^3-4y+3`, `w=-y^5+y^4-y^2-2y`, `norm_w=216`, `O_h` basis `ZK_NUM/3`, `disc(O_h)=-184,832`, `|Res(h,h')|=1,663,488=2^9*3^2*19^2`. `f_{M1}(x)=x^8+(8+5w)x^6+(30+6w)x^4+(-4-7w)x^2+(-5-2w)` (`r_2=24`), `g_{M1}(a,b)=((u+1)w+2)a^2+b^2` (`r_2=6`, `|N((u+1)w+2)|` 381b). Passive `{2,3,7,19}` Jensen (`2,979` classes, `trunc_f=8.00153`, `trunc_g=5.37781`). CRT deg-2/1 SM: `24` quad + `12` lin -> **`sm<=2^{63.864344731}`**.

## 2. Stage-1 & Stage-2: C47 Sieve, `F2_KS2=1` `F_0`, `EMIT8`/`EMIT9` & 14-Stage `15/16` LLL
`E_{12,trunc} cap JointVor` (`(64.0,64.0)`, `P_min=19`, `sl=86`, `exc=0.00880`, `log2_V<=85.129817`, `N_sc=13,157,303,891,781`, `N_L=2^{27}`, `DELTA=2.50%`, `R_A_MAX=364`). Band-1 `[2^{19},2^{40})`: `C_LIST_B1=5.78` -> **`lists<=2^{69.160557479}`**. Band-2 `[2^{40},2^{64.0}]`: 64-shell `1,088 KiB` `EMIT8` (`139,255` slots/owner, `25.25<=26.0` Ir/flush) + `EMIT9` (`1.26921<=1.272` Ir/hit, `hooks_used=0`), det. 14-stage `15/16` Bareiss LLL (`C_LAT_LLL=2^{26.70}`), det. `E_min` DP (`C_LAT_EXC=2^{25.79}`, `delta1=39.002<=40` ppm), 2-tier Stage-2 PT (`C_LAT_LEAF=6.195`, `PT_SPLIT=2^{60}`, `pooled_bound=6.1754<=6.195`), `F2_KS2=1` `F_0<=2^{63.3793}` B -> **`collection<=2^{73.681576287}`**, **`canon<=2^{48.423497696}`**.

## 3. Stage-3: Conditioned Widened `H3` & Locked `bw=(256,32)` `TG-CSR` Gram BW LA
9-scale `2^{25}..2^{33}` `W=13.0<=19.5` `H3` ladder (`48/48` zero-loss, `min_ncols_33=150`, `beta=2.048`, `exc_crit<=0.008250<0.00880`) conditioned directly on `H3` within widened `1.55x..1.78x` (`>40` SD) caps `4.50e-7/4.50e-7/K5_CAP=13.50/NC=3.20e-8` (`filt_cap_h3_given_H3=0.0`). Gram `M_gram=M_prod^T D_alpha M_prod`, locked `bw=(256,32)` `TG-CSR` (`_tgcsr_ext32_loop`, `LA_MONT4_IR=167>=162`, `mem_1own<=2^{59.3504}` B) -> **`gen<=2^{59.194694462}`**, **`la<=2^{67.545189800}`**, **`split<=2^{68.874967203}`**, **`gtree<=2^{61.680482829}`**, **`log_reconstruct<=2^{44.512980575}`**.

## 4. Stage-4: Monge-DP `K=24` D1, Dual-Certified Rank-6 Tail Reserve & Zero-Abort 3-Gate Boot
1,036-node pure `k=1` Boole DAG (`944`-row `plan59`, `L_top=175`, active `R in [35..94]`, + `92` `0.1`-bit bottom leaves on `[54.4,59.0]->54.4`, `bot_mu_min>=1822.12`, `mu_min>=500.56`, `p0_max<=0.003980`, `G_HI_ONE_ON=True`).
- **Monge-DP `K=24` Exact-Trace D1 (`fd_bounds.py`, `part="d1"`):** `_D1_ROW_IR=92` (`lhs/rhs<=0.8115`, `116/116` radii exact, `max_stor<=2^{79.99}` B).
- **Uncapped Band-2 Pullback + Exact Dual-Certified Rank-6 Short-Sublattice Tail Reserve (`exact_levels.py`, `fd_bounds.py::desc_b1_6d6d_cost`, `part="desc_b2"`):** Zero Stage-4 `H-PT`, zero hit truncation (`100%` yield, zero fixed loss constant), `14`-stage `5/19->23/25` Bareiss LLL (`15,344,534+10.0M<=25.35M=PAIR_SETUP`), uncapped Q32/Q38 FP DFS (`FP_CL=[24..95]`, `1,960` Ir/exact-node, `leaf=9.0>=8.272`). **Bulk (`lambda_1 > 0.185*p^{1/12}`):** charged at **`SIEVE_HIT=43.0` Ir/hit** (`H5-B2`). **Short-sublattice tail (`lambda_1 <= 0.185*p^{1/12}`):** *explicitly bounded and charged in full in `desc_b1_6d6d_cost` via `tl = sum(tb[B+1:bh+1])/U_R`* — resolving `v146`'s uncapped short-sublattice work-tail gap!
  1. **Primal Rank-6 `O_h`-Wedge:** Verified exact `G_6 >= 125,620*T_2` (Durand-Kerner 6-root embedding Gram Cholesky) gives `lambda_1 * lambda_7 >= c(B_q) * p^{1/6}`, with `c(B_q) = sqrt(6*125,620 / lmax(B_q diag(G_6,G_6) B_q^T)) * q^{1/12} >= 0.138` (live-verified `>= 0.3727` across all 24 `special_q` bases, `>= 0.4071` in `default`).
  2. **Dual `7 + 6 > 12` Dimension-Count Lemma:** 13 optimal `Q`-independent `O_h` integer matrices `A_i = B_q diag(M_{x_i}, M_{x_i}) B_q^{-1} in Z^{12x12}` live-verified integral with per-`B_q` 6th-smallest `||A_i||_op <= 6.68` (obs `<= 6.6759` across all 24 `special_q` bases). By `7 + 6 = 13 > 12`, every dual sublattice `W_{12-t0}^*` yields `prod_{t=t0}^{11} d_t <= GMH[12-t0] * (sqrt(2.5) * M_A * d_{t*})^{12-t0}` across the 7 exhaustive cases `t* in {0..6}`.
  3. **Exact Integer Dual LP Certificates (`1,197` certs, `9,937` B b85, `max_D=20`, `max_v=35`):** Live-verified in exact integer arithmetic (`(-A_{ts,m}^T) y == D_lcm * c_vec`, `y > 0`) on 168 canonical Fubini subsets with **unconditional `1960*ex + 4*FP + 18/128` DFS node weights** (LLL `d_0 <= 0.67^{-5.5}*sqrt(S)` excludes `oo[0]` where `R > 9.04875*sqrt(S)`), exact primitive 12D half-ball counts `H_{12}^{prim}(S)`, and `sqrt(S)` norm bound `cnm = sqrt((6*125,620/0.138)/173,221)`. Adds `185.18` Ir/eh at `R=46`, `36.59` at `R=58`, `1,470.70` at `R=35`. On the sub-`0.185` ideal `gs=0.1766` (`R=46, b=51, S=11`): **`62,354,754 <= 2,136,002,310,999` Ir** (`34,256x` headroom!).
  4. **Bulk Audits (`H5-B2`):** `1/N(P)` sampling (`default..dense ub3 <= 41.18 <= 43.0`, Mertens `33.87 <= 43.0`, `28/28` seeds), 6 near-cutoff bulk `(0.22,0.686]` BN254 pullback ideals (all `marg/eh <= 42.57 <= 43.0`, `tot/hit <= 31.15 <= 43.0`), 2-sided `u=+5` `live_d2` + 3-gate boot, and five `[65..171]`b BN254 1-sided + `109`b skewed ideals (`ub3=15.75<=43.0`).
- **Zero-Abort `B[0]`-Only `BA=4.0` 3-Gate Boot:** `FIX_LLL=29B`, `H-EB3 E[lll_ir]<=1.42B`, `[175,91,13,1]`, `sc=2 KNAP-SG` -> **`two_logs<=2^{75.824945119}`** (`two_dag<=75.585573`, `two_boot_exp<=73.115479`, **`Phi_tree<=0.519643`**, **`E[runs/log]<=2.081783`**, both rounded **UP** from `0.519642354054` and `2.081782206320`).

## 5. Itemized 16-Row Ledger (`v147`, `declared.json`)
|Row|Comp.|Decl.|Row|Comp.|Decl.|
|---|---:|---:|---|---:|---:|
|collection|73.681576287|73.681576287|misc|66.574929875|66.574929875|
|chi_setup|65.712288000|65.712288000|fb|67.968810329|67.968810330|
|la|67.545189799|67.545189800|split|68.874967203|68.874967203|
|gen|59.194694461|59.194694462|gtree|61.680482828|61.680482829|
|lists|69.160557478|69.160557479|log_reconstruct|44.512980574|44.512980575|
|two_logs|75.824945118|75.824945119|cert|50.000001000|50.000001000|
|canon|48.423497695|48.423497696|verify|11.000001000|11.000001000|
|sm|63.864344731|63.864344731|wrapper|53.712288000|53.712288000|
|exp_run|76.152279289|76.152279290|E[W] claim|74.793828203|74.793828205|

FIX-U (conditional on `H1..H5-C`): `succ_exact=0.999999998753>=0.999998`. `K=7,194,244,577,235,879,602`; **`E[W]<=1+(K/2^{64})*2^{76.152279290}<=2^{74.793828205}` units**.

## 6. Declared Exploratory Heuristics
- **H1/H2:** `rho_dB` + Murphy alpha (`-0.995/-0.946`), `{2,3,7,19}` CRT, `E_{12,trunc} cap JointVor`, 12D B2 HT (`6.195`).
- **H3/H3-left:** 9-scale `2^{25}..2^{33}` widened caps `4.50e-7/4.50e-7/13.50/1.00, NC=3.20e-8`, conditioned (`filt_cap_h3_given_H3=0.0`).
- **H-SM/H-R/H-X:** Trivial `chi`-isotypic `Cl[r]`, Coppersmith BW on `M_gram` (`bw=(256,32)`).
- **H5/H5-W/H5-C/H5-B2/H-ECM/H-SEP/H-EB0/H-EB1/H-EB3:** Pure `k=1` DAG (`G===1.0` on `[54.4,59.0]`), `H5-B2` (`SIEVE_HIT=43.0` on bulk `lambda_1>0.185*p^{1/12}`, plus **exact dual-certified Rank-6 short-sublattice tail reserve charged directly in `fd_bounds.py::desc_b1_6d6d_cost`** conditional on bounded 9/10-LLL special-`q` basis distortion `c(B_q)>=0.138, M_A(B_q)<=6.68` verified live on all 24 `special_q` bases, `C_up=11.44`), T2 ECM (`>=0.60`), `B[0]`-only zero-abort boot (`FIX_LLL=29B, H-EB3<=1.42B`).
- **Stage-2 H-PT:** Strictly Stage-2 (`PT_SPLIT=2^{60}`, `1.50%/2.50%`, `D3=40` ppm); NOT in Stage 4.

## 7. Verification
`python3 -B submissions/bn254-gt-dlp/bn254-c6-tgcsr-v147-gt/audit_bn_cm.py <<< '{}'` (30 checks, `~4.8s`), plus parts `d1`, `desc_b2` (`core/peak/hi/dense`), `kernels`, `descbk`, `ablation`, `sensitivity`, `diagnostics`. `clang -arch arm64 -march=armv8.7-a+ls64 -mgeneral-regs-only -Wall -Wextra -Werror` `0/0`.
