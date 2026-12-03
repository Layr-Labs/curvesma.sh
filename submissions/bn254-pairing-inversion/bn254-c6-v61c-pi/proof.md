# bn254-pairing-inversion: Full-Ring `48D O_{K_f}` Maximal-Order Boot, Asymmetric `(63.75,64.00)` `exc=0.268` `W=19` Filtering, 64/64-Shell `EMIT8`, Sturm `3/4->24/25` Bareiss 12D LLL (`KAPPA=0.71`), Hybrid NTT & Dense `KNAP-1G`: E[W] <= 2^79.676951834 u

Track `bn254-pairing-inversion`. Input: `z` uniform in `G_T` (`g=e(P_0,Q_0)`, prime `r`); recover `x in [0,r-1]` via (6,2) STNFS and output `(P_0,[x]Q_0)` (`<=5,422,256` Ir `<<2^{11.761903}` u in `output`, Ate pairing `<=40,297,005` Ir `<2^{11.000001}` u in `verify`, `wrapper<=2^{53.712288}` u; `KERNELS.md` §3). Unit: `C=20,000` scalar AArch64 integer ops (`-march=armv8.7-a+ls64 -mgeneral-regs-only`, `simd=0`; disclosed `1`-Ir `exploratory-v1` atomics `STADDB`/`LDADD`/`LD64B`/`ST64B`; no NEON/SVE/DC ZVA/fp64/C/`x18`; `p_num=0`). Self-contained (`audit_bn_cm.py`, `37/37` default + 11 follow-up parts). Analytic, exploratory claim (`bn254-c6-v61c-pi`, `2^{79.676951834}`). All pads (`ALPHA_F=-0.995,ALPHA_G=-0.946,ALPHA_F_BOOT=3.05,SCAN_OV=1.05,BA=D2=2.0`) & `.s` kernels live-verified. No prior verdict, status, or score is a premise.

## 1. Tower, Algebra & Geometry

BN254: `u=4965661367192848881`, `p=36u^4+36u^3+24u^2+6u+1` (254b), `r=36u^4+36u^3+18u^2+6u+1` (254b, `6|r-1`, `ord_r(p)=12`, `gcd(r,p^6-1)=1`). Input map: 1 deg-12 CZ root (`<=2^{30}` Ir in `chi_setup<=2^{65.712288}` u). `C_6` tower `K_h=Q[y]/(h)` (`h=y^6-2y^5+y^4+2y^3-4y+3`), `w=-y^5+y^4-y^2-2y` (`norm_w=216`, `sigma(w)==w`), `tau=Frob^{10}`. `MONIC_M1`: `f_{M1}(x)=x^8+(8+5w)x^6+(30+6w)x^4+(-4-7w)x^2+(-5-2w)` (deg 48, `r_2=24`, `[2,2,2,2]` mod `r`, `epsilon_f=r^2-1`, `norm_f_const=729`, `[O_{K_f}:O_{K_h}[x]]=2^{54.794}`, `lcm_den=18`), `g_{M1}(a,b)=((u+1)w+2)a^2+b^2` (deg 12, `r_2=6`, `[1,1]` mod `r`, `epsilon_g=r-1`). Live-verified (`verify_tower_algebra_and_crt`, `verify_exhaustive_fd` uniform `JointVor` margin `eps_inf=10^{-4}` -> `min_lo=+0.449890`, `eps_G_hi=2.588e-5`, `unit_index1_proved=True`, `prod_bits_9=576.0`, `stor_bound.py`).

## 2. Stage-1 & Stage-2: C47 Sieve, 64/64-Shell `EMIT8`, Sturm `3/4->24/25` Bareiss 12D LLL & `P_min=19` SRT

- `E_{12,trunc}={Q(a)+Q(b)<=1,Q(a),Q(b)<=17/20} cap JointVor` on 2M-active HNF pool: `log2_V=92.581038<=92.6000`, `(B_f,B_g)=(2^{63.75},2^{64.00})`, `P_min=19`, `sl=94.0`, `U'=2^{56.860450}`, target `0.268*U'`, `+0.005` b `>3.78*SE` (`SE=0.001245`), `R_a=497.81`, `R_{b,GA}=661.17`, `V_b=2^{50.0701}`, `N_a=2^{46.0286}`, `N_5=2^{38.1823}`, `L_b=230.13`, `L_max=468.81`, `sup log2|N_f|=412.69<448`, `sup log2|N_g|=474.87<=512`.
- **Constant `b_init(a)` (`v32_verify.py::EV`):** `|log2 N_g(a,b)-log2 N_g(a,0)|<=0.000963` b (`<0.004` b pad in `eb=0.020`). `ExactScore2D` (`scale=1/3`, `u8_thr_max=128`, `u8_max_val=173<=255`, `bstep=0.5` vs `0.25`): `r_g=0.991773`, `sf=2.0007e-6`, `s0=2.9499e-7`.
- **Two-tier C47 sieve (`N_sc=95,858,282,916,545`, `N_L=2^{30}`, `P_min=19`, `P_cut=37.5`, `P_lat=44.00`, `P_top=64.00`; `KERNELS.md` §1, `STORAGE.md`):**
  1. **Band-1 `[2^{19},2^{44.00})` (`rep_lo=1.1880`, `occ_sb=hi_ap=0`):** B1a `16x16` (`S=0.711,624` runs), B1b `4x4` (`S=0.810,42.2` runs), B1c `b_0`-chord (`2.3975<=2.50`, `7.3696<=7.45`), `208,960,548<=2^{30}` shards (`lists<=2^{75.573813}`, `misc<=2^{73.448337}`).
  2. **64/64-Shell `+ls64` `EMIT8`/`EMIT9` B2 `[2^{44.00},2^{64.00}]` (`lat_b2=3.2754`, `lat_lll=0.1465`, `C_LAT_LEAF=5.680`):** `R_A_MAX=515` -> all `64/64` `128 KiB` shells (`E_0<=2^{63.759909}` B), `p_overflow=0` on `[2^{44.0},2^{61.5}]`, `emit8_lazy_flush_ls64` (`<=1.75`, flush `<=96.0`) + `EMIT9` (`<=1.268`). **Sturm Cauchy-Interlacing Bareiss 12D LLL (`3/4->24/25`, `KAPPA=24/25-1/4=0.71` aligned across `fd_bounds.py`, `pt_verify.py`, & Theorem B):** Sturm `lambda_i(G_6)` (downward floor `6,595,719.05`, `g6_eigen_sturm_ok=True`) -> S1 (`3/4`, `<=3,583` swaps, `2^{28.42}`) + S2 (`24/25`, `<=15,469` swaps, `2^{30.53}`) prove **`<=1,900,857,152 Ir<=2^{30.83}=C_LAT_LLL`** (`p<2^{64}`, `lat_b2_p64_proved=True`); Lemma E (`p<=2^{64}, R_a>=497.0`, `min(k<=2)=+5.399>0`): `3,421,809,309<=2^{31.68}=C_LAT_EXC`; `PT_BUILD_IR=2^{31.0}`. `ht_pool.b85` (`4,096` orbs, `R_a=498.5, log2_V=92.575`): `R=5.5197+-0.0195`, `pooled_bound=5.6569<=5.680` (`0/4,096` fb at `0.50%`, `PT_FB_EXC=0.077>=0.07666`).
- **Scan, `P_min=19` `L_g=8` `g`-SRT (`sos8_sqr_v2`) & `L_f=51` `F_0`:** `C_SCAN_G8=773/4096` (`scan_zero=0.2210`); S1 (`B_1-60<=3*w_raw`, `14,327<=15,000`), S2 `L_g=8` (`497,392` B, `sos8_sqr_v2_body`+`reg_bingcd8` `34,223<=34,250`), `L_f=51` `F_0` (`<=2^{63.8961}` B, `14.8877` EiB, `B_f=2^{63.75}`, hybrid NTT) -> `cof=0.6646`, **total `5.4954` Ir/cell** (`collection<=2^{80.751535476}`).

## 3. Stage-3 Filtering (H3, L-LA) & `+ls64` 2-Vec BW LA

Non-stalling modeled 2-core surplus-criterion cutoff (`DZ`, 0.1-bit discretized fixed-point/bisection, lower bracket `0.15`): `exc_crit=0.244786<0.268`, modeled `surplus_u=0.000587>0.000480=10*TEXC_REL` (`1.222x` margin). 9-scale `2^{20}..2^{28}` `W=19` H3 ladder (`(63.75,64.00), exc=0.268, TEXC_REL=4.8e-5`, `36/36` zero-loss, strictly monotone; `min_ncols_27=966, 28=1,788`, `2^{27}=7.607e-6<=7.7e-6=NC27`, `2^{28}=6.795e-6`; finite-size `u<=17` uses supercritical `exc=0.435`) + L-LA (`ADAPTIVE.md` §3) -> `N_l^sim<=2^{39.8738}` (`K5<=8.9125, W_ROW=22.5, TAB_R<=1.0`). Guarded `+ls64` 2-vec BW (`bw=(768,32)`, `5.5058<=5.51`, tail `<=480.0`, `gen<=2^{72.455772}`, `la<=2^{75.172124}`, `mem_1own<=2^{61.2337}` B), `split<=2^{72.983636}`, `RANK-BRIDGE.md`, `G_2` + Ate verify.

## 4. Pure k=1 Boole + Wald i.i.d. Single-Gate `48D O_{K_f}` Boot (`BA=D2=2.0`, `DESCBK` 6/6, `KNAP-1G`)

Full-ring `48D O_{K_f}` maximal-order Stage-4 boot on `MONIC_M1` (`det=p^6`, zero $u^6$ tax, `[O_{K_f}:O_{K_h}[x]]=2^{54.794}`, `disc(K_f)=2^{84} 3^6 19^{16}`, `lcm_den=18`, `|N_{K_f}(gamma)|<=2^{1691}`, runtime-guarded pure-integer 3-stage `L^2` with zero-overshoot caps `(40000,320000,85000)` + operand limb guards `[8,12,12,8,6]` + `8/8` live adversarial guard tests proving unconditional `x1.25` `<=162,597,555,778 Ir<=268,435,456,000 Ir=FIX_LLL`, `ALPHA_F_BOOT=3.05`, Dickman-tilted conditional `q^2|N` deduction `BA*eps_q2=0.054971` in `AM` covering all `1,176` norm-`q^2` ideals across unramified `q>2^{16}` via Dusart Abel summation at global 1-bit max slope `0.084529`) paired with side-`'f'` root `62`-row DP `plan59` on dense exact `cells[2..117]` + `2` `[55.0,59.0]` nodes (`64` nodes, `R_bot=68`, `b_main=63.75`, `jc=55.0`, `mu_min>=505.102`, `p0_max<=3.944e-3`), `DESCBK` 6/6 (`ADAPTIVE.md` §6), single-gate T2 Suyama-12 ECM (`boot=[169,75,12,1], ea=[3,1065], x_EA=62.4375, n_A=144.9375, n_B=169`, CRT TV `<=6/N+sum 6/p_i`, `186`-target monotonicity check within `H-ECM`), DF root (`<=2^{59.9663}` B), and `KNAP-1G` (`ADAPTIVE.md` §4): `Phi_tree<=0.549992<=0.60`, `E[runs/log]<=2.222185<=2.50`, `two_logs<=2^{77.659109495}` u (`two_dag=76.685027, two_boot_exp=76.632718, p_fail=0`).

## 5. Itemized 16-Row Ledger (`bn254-pairing-inversion`), FIX-U & Rational Gate

|Row|Comp.|Decl.|Row|Comp.|Decl.|
|---|---:|---:|---|---:|---:|
|collection|80.751535476|80.751535476|misc|73.448337365|73.448337366|
|chi_setup|65.712288000|65.712288000|fb|67.968810329|67.968810330|
|la|75.172123444|75.172123444|split|72.983635209|72.983635210|
|gen|72.455771046|72.455771047|gtree|61.958740291|61.958740291|
|lists|75.573812005|75.573812006|cert|50.000001000|50.000001000|
|two_logs|77.659109494|77.659109495|verify|11.000001000|11.000001000|
|canon|74.540909137|74.540909138|wrapper|53.712288000|53.712288000|
|sm|75.364157698|75.364157698|output (`[x]Q0 in G2`)|11.761902223|11.761902224|
|exp_run (sum 81.035402918)|81.035402918|81.035402919|E[W] claim|79.676951832|79.676951834|

FIX-U: SZ `<=2.18440e-7` + split `<=1.79848e-12` + meter `t_run=2^{112}` (`2^{exp_run_decl}/2^{112}`) `<=4.77230e-10` + MR `<=1.73473e-18` + group/boot/SM `<=1.07453e-61` + descent/storage/num `0.0` `=>` `success>=0.99999978>=0.999998`. Gate `K=7,194,244,577,235,879,602` (`K/2^{64}*0.999998>=0.39`, `(K-1)/2^{64}*0.999998<0.39`); `E[W]<=1+(K/2^{64})*2^{81.035402919}<=2^{79.676951834}` u.

## 6. Declared Exploratory Heuristics

- **H1/H2:** `rho_dB` + coprime-to-6 alpha (`-0.995,-0.946`), 167-class CRT, `ExactScore2D` (`scale=1/3, bstep=0.5, pad=0.270`, 2-stage `g`-SRT `(14,60.0)` `(-1.5,+2.0)` b), uniform `E_{12} cap JointVor` (`SE=0.001245`), 4,096-sample HT sectors (`S_b1a=0.711, RUNS_b1a=624, S_sc=0.711, S_b1b=0.810, RUNS_b1b=42.2`), 16-run 4,096-orbit HT `[44.0,64.0]` (`R_a=498.5, log2_V=92.575, C_LAT_LEAF=5.680`), Chebotarev `0.30/0.08/0.17/0.20`.
- **H3/H-trim/H3-left:** 9-scale 4-cap (`0.000080/0.000079/7.75/1.00`, `C_UNIT_5=5.51`, `c_tail_z6=480.0`, `(63.75,64.00), exc=0.268, W=19`); L-LA `N_l^sim<=7.7e-6 U'+6`, `K5 x 1.15`, `W_ROW=22.5`, `bw=(768,32)` (§7).
- **H-SM/H-R/H-X (`RANK-BRIDGE.md` §1):** standard `exploratory-v1` STNFS/BW premises (trivial `chi`-isotypic `Cl[r]`, full `F_r`-ranks `4,1`; 1D kernel; Coppersmith/Kaltofen–Villard/Thomé generic `(X,Z)` controllability/observability, conditional `SZ<=2.18440e-7`).
- **H5/H5-W/H-ECM/H-SEP/H-EB0..3 (`ADAPTIVE.md` §1):** `P(M=0|slot)<=max(0.001,(1+0.5*mu)^{-1})` (`Phi_tree<=0.549992`, `E[runs/log]<=2.222185`); `2.0*psurv512_hi`; `H-SEP>=0.60` (`186`-target monotonicity check *within* `H-ECM`, CRT TV `<=6/N+sum 6/p_i`); single-gate `H-EB0` (`C_1<=2^{1065}`, margin `3.6081`, `part="boot_evidence"`: `u=-3` `6` lat `24/34.88=0.6880` [`D2 0.3440`], `u=5` `4` lat `13/24.19=0.5374` [`D2 0.2687`]; `4x` surv `->2^{79.800751}`); usable `>=1/2` minus conditional `q^2|N` deduction `BA*eps_q2=0.054971` (`ALPHA_F_BOOT=3.05`, `1/4->2^{79.751600}`); pairs `<=2^{30}`; 3-SE means.
- **H-PT (§8):** `kernels_pt.s` (`6/27/38`), `PT_ROWS=1.009, CANDS=1.031, EXTRA=0.006`, `PT_FB_EXC=0.077` (stress `0.07666` at `0.354%`), `PT_BUILD_IR`, `PT_CERT_IR`, host table & `DESC`.

## 7. L-LA & Ablation (`part="ablation"`)

L-LA (`ADAPTIVE.md` §3): `texc=6` trim -> `N_l^sim<=7.7e-6 U'+6<=2^{39.8738}` (`2^{27}` `7.607e-6`, `2^{28}` `6.795e-6`), `<=2^{12}` passes (`2^{28}` Ir/rel in `misc`).
Ablation (`all_on=79.676951832`, `each_switch_lowers=True`): `v60_off=79.796341035`, `v59_off=80.330330877`, `v58_off=79.980953020`, `v55_off=80.909460436`, `v54_off=80.854400687`, `v53_off=81.889674607`, `v52_off=82.033527140`, `v51_off=82.040492968`, `v50_off=80.040265300`, `C47_RPN_off=80.038731502`, `SECTORS_off=79.744436687`, `LISTS_LS64_off=79.895850977`, `EMIT7_off=79.937445405`, `PT_off=80.164357564`, `L_LA_off=81.127037712`.

## 8. PT Tables (Levels 2..0) & `KNAP-1G` (`KERNELS.md` §5, `ADAPTIVE.md` §4)

- **PT:** On `[2^{44.00},2^{64.00}]`, Sturm Bareiss `3/4->24/25` (`KAPPA=0.71`, `R_a=498.5>=497.81`) + `pt_cert` (C1–C3, `eps<=0.50%==DELTA`, `PT_G=2`; Thms A/B in `KERNELS.md` §5) splices to `E_0` tables else `level3_fallback`. Charge: `c_lat_use=5.680+0.077=5.757`/leaf (`0/4,096` `>0.50%`, `17/4,096` `>0.354%` Poisson `0.07666<=0.077`; `R_hat=5.5197+-0.0195`, `ht_run=5` `k_live=4` `pooled_bound=5.6569<=5.680`; `PT_BUILD_IR=2^{31.0}`, `PT_CERT_IR=131,072`, `PT_GLOBAL_IR=2^{40}` in `misc`; `lat_lll=0.146461`, `lat_b2=3.275425`).
- **REPLAN & `KNAP-1G`:** `62`-row side-`'f'` root DP `plan59` on dense exact `cells[2..117]` + `2` bottom `[55.0,59.0]` nodes (`R_bot=68`, `jc=55.0`, `b_main=63.75`, modeled `DZ` cutoff `exc_crit=0.244786<0.268`, `surplus_u=0.000587`, `mu_min>=505.102`, `p0_max<=3.944e-3`, `Phi_tree<=0.549992<=0.60`, `E[runs/log]<=2.222185<=2.50`, `two_logs<=77.659110`); exact relaxed-row single-gate DP `boot_gate_knapsack` (`48` random + `7` exhaustive `ok=True`).
