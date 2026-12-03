# bn254-pairing-inversion (v62): Native `(64.00,64.00)` `exc=0.220` `W=22`, Costed `H-X` Fallback, Single-Gate `48D O_{K_f}` Boot (`KNAP-1G`), Asym `plan59`, 64-Shell `EMIT8` & Hybrid NTT: E[W] <= 2^79.398424585 u

Track `bn254-pairing-inversion`. Input `z` uniform in `G_T` (`g=e(P_0,Q_0)`, prime `r`); recover `x in [0,r-1]` via (6,2) STNFS, output `(P_0,[x]Q_0)` (`<=5,422,256` Ir `<<2^{11.761903}` u in `output`, Ate `<=40,297,005` Ir `<2^{11.000001}` u in `verify`, `wrapper<=2^{53.712288}` u). Unit: `C=20,000` scalar AArch64 integer ops (`-march=armv8.7-a+ls64 -mgeneral-regs-only`, `simd=0`; disclosed `1`-Ir `STADDB`/`LDADD`/`LD64B`/`ST64B`; no NEON/SVE/DC ZVA/fp64/C/`x18`; `p_num=0`). Self-contained (`audit_bn_cm.py`, `37/37` default + 11 follow-up parts). Exploratory claim (`bn254-c6-v62-pi`, `2^{79.398424585}`). All pads (`ALPHA_F=-0.995,ALPHA_G=-0.946,ALPHA_F_BOOT=3.05,SCAN_OV=1.05,BA=D2=2.0`) & `.s` live-verified. No prior verdict, status, or score is a premise.

## 1. Tower, Algebra & Geometry

BN254: `u=4965661367192848881`, `p=36u^4+36u^3+24u^2+6u+1` (254b), `r=36u^4+36u^3+18u^2+6u+1` (254b, `6|r-1`, `ord_r(p)=12`, `gcd(r,p^6-1)=1`). Input map: 1 deg-12 CZ root (`<=2^{30}` Ir in `chi_setup<=2^{65.712288}` u). `C_6` tower `K_h=Q[y]/(h)` (`h=y^6-2y^5+y^4+2y^3-4y+3`), `w=-y^5+y^4-y^2-2y` (`norm_w=216, sigma(w)==w`), `tau=Frob^{10}`. `MONIC_M1`: `f_{M1}(x)=x^8+(8+5w)x^6+(30+6w)x^4+(-4-7w)x^2+(-5-2w)` (deg 48, `r_2=24`, `[2,2,2,2]` mod `r`, `epsilon_f=r^2-1, norm_f_const=729`, `[O_{K_f}:O_{K_h}[x]]=2^{12} 3^{27}~=2^{54.794}`, `disc(O_{K_f})=2^{144} 3^{36} 19^{16}` [`|disc(O_{K_h})|=2^9 19^2, |N_{K_h/Q}(disc_x(f_{M1}))|=2^{96} 3^{90}, |disc(O_{K_h}[x])|=2^{168} 3^{90} 19^{16}, okf_idx_ok=True`], `lcm_den=18`), `g_{M1}(a,b)=((u+1)w+2)a^2+b^2` (deg 12, `r_2=6`, `[1,1]` mod `r`, `epsilon_g=r-1`). Live-verified (`verify_tower_algebra_and_crt`, `verify_exhaustive_fd` `min_lo=+0.449890, eps_G_hi=2.588e-5, unit_index1_proved=True, prod_bits_9=576.0, stor_bound.py`).

## 2. Stage-1 & Stage-2: C47 Sieve, 64/64-Shell `EMIT8`, Sturm Bareiss 12D LLL & `P_min=19` SRT

- `E_{12,trunc}={Q(a)+Q(b)<=1,Q(a),Q(b)<=17/20} cap JointVor` on 2M-active HNF pool: `log2_V=92.171552<=92.2000`, `(B_f,B_g)=(2^{64.00},2^{64.00})`, `P_min=19, sl=94.0, U'=2^{56.977397}`, target `0.220*U'`, `+0.005` b `>3.78*SE` (`SE=0.001238`), `R_a=486.17, R_{b,GA}=645.71, V_b=2^{49.8654}, N_a=2^{45.8239}, N_5=2^{38.0117}, L_b=224.75, L_max=457.85, sup log2|N_f|=411.05<448, sup log2|N_g|=474.46<=512`.
- **Constant `b_init(a)` (`v32_verify.py::EV`):** `<=0.000963` b (`<0.004` pad in `eb=0.020`). `ExactScore2D` (`scale=1/3, u8_thr_max=128, u8_max_val=173<=255, bstep=0.5`): `r_g=0.991802, sf=2.0530e-6, s0=3.0151e-7`.
- **Two-tier C47 sieve (`N_sc=95,858,282,916,545, N_L=2^{30}, P_min=19, P_cut=37.5, P_lat=44.00, P_top=64.00`):**
  1. **Band-1 `[2^{19},2^{44.00})` (`rep_lo=1.2161, occ_sb=hi_ap=0`):** B1a `16x16` (`S=0.711,624`), B1b `4x4` (`S=0.810,42.2`), B1c `b_0`-chord (`2.3975<=2.50, 7.3696<=7.45`), `185,371,824<=2^{30}` shards (`lists<=2^{75.389806}, misc<=2^{73.098267}`).
  2. **64/64-Shell `EMIT8`/`EMIT9` B2 `[2^{44.00},2^{64.00}]` (`lat_b2=3.3295, lat_lll=0.1945, C_LAT_LEAF=5.742`):** `R_A_MAX=515`, `64/64` `128 KiB` shells (`E_0<=2^{63.759909}` B), `p_overflow=0` on `[2^{44},2^{61.5}]`, `emit8_lazy_flush_ls64` (`<=1.75`, flush `<=96.0`) + `EMIT9` (`<=1.268`). **Sturm Bareiss 12D LLL (`3/4->24/25, KAPPA=0.71`):** Sturm floor `6,595,719.05` -> S1 (`<=3,583` sw, `2^{28.42}`) + S2 (`<=15,469` sw, `2^{30.53}`) prove **`<=1,900,857,152 Ir<=2^{30.83}=C_LAT_LLL`** (`p<2^{64}`); Lemma E (`p<=2^{64}, R_a>=485.0, min=+4.694>0`): `3,421,809,309<=2^{31.68}=C_LAT_EXC`; `PT_BUILD_IR=2^{31.0}`. `ht_pool.b85` (`4,096` orbs, `R_a=487.0, log2_V=92.170`): `R=5.5958+-0.0204, ht_pool.pooled_bound=5.7393<=5.742` (`k_live=4`, all 16 seeds `<=5.7393`, `0/4,096` fb at `0.50%`, `PT_FB_EXC=0.110>=0.10945` at `0.354%`, 32 events).
- **Scan, `P_min=19` `L_g=8` SRT & `L_f=51` `F_0`:** `C_SCAN_G8=773/4096` (`scan_zero=0.2212`); S1 (`14,327<=15,000`), S2 `L_g=8` (`497,392` B, `sos8_sqr_v2_body`+`reg_bingcd8` `34,223<=34,250`), `L_f=51` `F_0` (`<=2^{63.9278}` B, `15.2180` EiB, hybrid NTT) -> `cof=0.6795`, **total `5.6408` Ir/cell** (`collection<=2^{80.379736174}`).

## 3. Stage-3 Filtering (H3, L-LA) & `+ls64` 2-Vec BW LA w/Costed `H-X` Fallback

Modeled 2-core surplus cutoff (`DZ`, 0.1-bit grid): `exc_crit=0.200236<0.220`, `surplus_u=0.000423>0.000350=10*TEXC_REL` (`1.208x`). 9-scale `2^{20}..2^{28}` `W=22` H3 ladder (`(64.00,64.00), exc=0.220, TEXC_REL=3.5e-5`, `42/42` zero-loss [`6` seeds `901..906` at `u=20..22`, `4` at `u=23..28`], strictly monotone; `min_ncols_27=360, 28=645`, `2^{27}=2.770e-6<=2.8e-6=NC27, 2^{28}=2.488e-6`; live `part="filtsim"` at `exc=0.220, u=17`) + L-LA (`ADAPTIVE.md` §3, `24` high-scale `H-trim` pairs at `exc=0.220, u=22..24`) -> `N_l^sim<=2^{38.5313}` (`K5<=9.315, W_ROW=22.5, TAB_R<=1.0`). Guarded `+ls64` 2-vec BW (`bw=(768,32), 5.5058<=5.51`, tail `<=480.0`) w/**unconditionally reserved `1.0x` preconditioned unrestricted-support fallback** (`RANK-BRIDGE.md` §1, `la<=2^{73.555874}, gen<=2^{71.639307}, mem_1own<=2^{60.3983}` B), `split<=2^{72.825829}`, `G_2` + Ate verify.

## 4. Pure k=1 Boole + Wald Single-Gate `48D O_{K_f}` Boot (`BA=D2=2.0`, `DESCBK` 6/6, `KNAP-1G`, Conditional `q^2|N`)

Full-ring `48D O_{K_f}` boot on `MONIC_M1` (`det=p^6`, `[O_{K_f}:O_{K_h}[x]]=2^{12} 3^{27}~=2^{54.794}`, `disc(O_{K_f})=2^{144} 3^{36} 19^{16}`, `okf_idx_ok=True, okf_ring_ok=True, t2_chol_102_ok=True`, `lcm_den=18`, `|N_{K_f}(gamma)|<2^{1690.65}<2^{1691}`, guarded 3-stage `L^2` caps `(40000,320000,85000)` + limbs `[8,12,12,8,6]` + `8/8` adversarial tests proving unconditional `<=162,597,555,778 Ir<=268,435,456,000 Ir=FIX_LLL`, `ALPHA_F_BOOT=3.05`, exploratory `H-EB1` joint divisibility/smoothness `q^2|N` deduction `BA*eps_q2=0.059097` in `AM` via full-gate `[1197,1691]` max slope `s_max=0.087520` & Dusart Abel sum over `q>2^{16}`) + asym `(f,g)` side-`'f'` `62`-row `plan59` on exact `cells[2..117]` + `2` `[54.4,59.0]` bottom nodes (`64` nodes, `R_bot=72, b_main=64.00, jc=54.4, mu_min>=570.872, p0_max<=3.492e-3`), `DESCBK` 6/6 (`ADAPTIVE.md` §6), single-gate 1-rung T2 Suyama-12 ECM (`boot=[169,75,12,1], ea=[3,1065], x_EA=62.4375, n_A=144.9375, n_B=169`, `186`-target monotonicity within `H-ECM`), DF root (`<=2^{59.9663}` B), single-gate `KNAP-1G` (`ADAPTIVE.md` §4): `Phi_tree<=0.569983<=0.60`, `E[runs/log]<=2.325485<=2.50`, `two_logs<=2^{78.068413710}` u (`two_dag=77.065220, two_boot_exp=77.071601, p_fail=0`).

## 5. Itemized 16-Row Ledger (`bn254-pairing-inversion`), FIX-U & Rational Gate

|Row|Comp.|Decl.|Row|Comp.|Decl.|
|---|---:|---:|---|---:|---:|
|collection|80.379736173|80.379736174|misc|73.098266194|73.098266195|
|chi_setup|65.712288|65.712288|fb|67.968810329|67.968810330|
|la|73.555873262|73.555873263|split|72.825828051|72.825828052|
|gen|71.639306918|71.639306919|gtree|61.958740291|61.958740291|
|lists|75.389805525|75.389805526|cert|50.000001|50.000001|
|two_logs|78.068413709|78.068413710|verify|11.000001|11.000001|
|canon|74.336165877|74.336165878|wrapper|53.712288|53.712288|
|sm|75.196361267|75.196361268|output|11.761902223|11.761902224|
|exp_run|80.756875668|80.756875670|claim|79.398424583|79.398424585|

FIX-U: SZ `<=8.61399e-8` + split `<=1.61213e-12` + meter `t_run=2^{112}` `<=3.93444e-10` + MR `<=1.73473e-18` + group/boot/SM `<=1.45671e-61` + descent/storage/num `0.0` `=>` `success>=0.99999991>=0.999998`. Gate `K=7,194,244,577,235,879,602` (`K/2^{64}*0.999998>=0.39, (K-1)/2^{64}*0.999998<0.39`); `E[W]<=1+(K/2^{64})*2^{80.756875670}<=2^{79.398424585}` u.

## 6. Declared Exploratory Heuristics

- **H1/H2:** `rho_dB` + alpha (`-0.995,-0.946`), 167-class CRT, `ExactScore2D` (`scale=1/3, bstep=0.5, pad=0.270`, 2-stage `g`-SRT `(14,60.0)`), uniform `E_{12} cap JointVor` (`SE=0.001238`), HT sectors (`0.711/624/0.711/0.810/42.2`), 16-run 4,096-orbit HT `[44.0,64.0]` (`C_LAT_LEAF=5.742`), Chebotarev `0.30/0.08/0.17/0.20`.
- **H3/H-trim/H3-left:** 9-scale 4-cap (`4.6e-5/4.55e-5/8.10/1.00`, `C_UNIT_5=5.51, c_tail_z6=480.0`, `42/42` zero-loss + `24` high-scale `exc=0.220` `H-trim` pairs); L-LA `N_l^sim<=2.8e-6 U'+6, K5 x 1.15, W_ROW=22.5, bw=(768,32)` (§7).
- **H-SM/H-R/H-X (`RANK-BRIDGE.md` §1):** standard `exploratory-v1` STNFS/BW premises w/**unconditionally billed `1.0x` preconditioned unrestricted-support recovery fallback** & conditional `SZ<=8.61399e-8`.
- **H5/H5-W/H-ECM/H-SEP/H-EB0..3 (`ADAPTIVE.md` §1):** `P(M=0|slot)<=max(0.001,(1+0.5*mu)^{-1})` (`Phi_tree<=0.569983`); single-gate `2.0*psurv512_hi` (`H-EB0`, margin `3.6081`, `4x` surv `->2^{79.596698}`); `H-SEP>=0.60` (`186`-target check within `H-ECM`); usable `>=1/2` (`ALPHA_F_BOOT=3.05`, exploratory `H-EB1` joint divisibility/smoothness `q^2|N` deduction `BA*eps_q2=0.059097` over `[1197,1691]`, `boot_mini` `0/62` bad, `1/4->2^{79.520289}`); pairs `<=2^{30}`; 3-SE means.
- **H-PT (§8):** `kernels_pt.s` (`6/27/38`), `PT_ROWS=1.009, CANDS=1.031, EXTRA=0.006, PT_FB_EXC=0.110` (stress `0.10945`, 32 events), `PT_BUILD_IR, PT_CERT_IR`, host table & `DESC`.

## 7. L-LA & Ablation (`part="ablation"`)

L-LA (`ADAPTIVE.md` §3): `texc=6` trim -> `N_l^sim<=2.8e-6 U'+6<=2^{38.5313}` (`2^{27}` `2.770e-6`, `2^{28}` `2.488e-6`), `<=2^{12}` passes (`2^{28}` Ir/rel in `misc`).
Ablation (`all_on=79.398424583`, `each_switch_lowers=True`): `v61_off=79.716164276, v60_off=79.837497114, v59_off=80.372803967, v58_off=79.704148088, v55_off=80.924486948, v54_off=81.597606537, v53_off=82.313390139, v52_off=82.423389294, v51_off=82.428631471, v50_off=79.749315769, C47_RPN_off=79.726643223, SECTORS_off=79.459274020, LISTS_LS64_off=79.627942011, EMIT7_off=79.632191834, PT_off=79.839681863, L_LA_off=80.833371905`.

## 8. PT Tables (Levels 2..0) & Single-Gate `KNAP-1G` (`KERNELS.md` §5, `ADAPTIVE.md` §4)

- **PT:** `[2^{44.00},2^{64.00}]`, Sturm Bareiss `3/4->24/25` (`KAPPA=0.71, R_a=487.0>=486.17`) + `pt_cert` (C1–C3, `eps<=0.50%==DELTA, PT_G=2`; Thms A/B) splices to `E_0` else `level3_fallback`. Charge: `c_lat_use=5.742+0.110=5.852`/leaf (`0/4,096` `>0.50%`, `32/4,096` `>0.354%` Poisson `0.10945<=0.110`; `R_hat=5.5958+-0.0204`, `ht_run=5` `k_live=4` `ht_pool.pooled_bound=5.7393<=5.742` (all `16/16` seeds `<=5.7393`; `PT_BUILD_IR=2^{31.0}, PT_CERT_IR=131,072, PT_GLOBAL_IR=2^{40}` in `misc`; `lat_lll=0.194531, lat_b2=3.329475`).
- **REPLAN & `KNAP-1G`:** `62`-row asym `(f,g)` side-`'f'` `plan59` on `cells[2..117]` + `2` `[54.4,59.0]` nodes (`R_bot=72, jc=54.4, b_main=64.00, exc_crit=0.200236<0.220, surplus_u=0.000423, mu_min>=570.872, p0_max<=3.492e-3, Phi_tree<=0.569983<=0.60, E[runs/log]<=2.325485<=2.50, two_logs<=78.068414`); single-gate DP `boot_gate_knapsack` (`48` rand + `7` exh `ok=True`).
