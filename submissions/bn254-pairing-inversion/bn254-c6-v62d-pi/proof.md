# bn254-pairing-inversion (v62d): `(64.00,64.00)` `exc=0.220` `W=22`, MONT5 Sparse `H-X` Retry, `48D O_48` Boot (`KNAP-1G`), Asym `plan59`, 64-Shell `EMIT8` & Hybrid NTT: E[W] <= 2^79.404092260 u

Track `bn254-pairing-inversion`. Input `z` uniform in `G_T` (`g=e(P_0,Q_0)`, prime `r`); recover `x in [0,r-1]` via (6,2) STNFS, output `(P_0,[x]Q_0)` (`<=5,422,256` Ir `<<2^{11.761903}` u in `output`, Ate `<=40,297,005` Ir `<2^{11.000001}` u in `verify`, `wrapper<=2^{53.712288}` u). Unit: `C=20,000` scalar AArch64 integer ops (`-march=armv8.7-a+ls64 -mgeneral-regs-only`, `simd=0`; disclosed `1`-Ir `STADDB`/`LDADD`/`LD64B`/`ST64B`; no NEON/SVE/DC ZVA/fp64/C/`x18`; `p_num=0`). Self-contained (`audit_bn_cm.py`, `37/37` default + 11 follow-up parts). Exploratory claim (`bn254-c6-v62d-pi`, `2^{79.404092260}`). Pads (`ALPHA_F=-0.995,ALPHA_G=-0.946,ALPHA_F_BOOT=3.05,SCAN_OV=1.05,BA=D2=2.0`) & `.s` live-verified. No prior verdict, status, or score is a premise.

## 1. Tower, Algebra & Geometry

BN254: `u=4965661367192848881`, `p=36u^4+36u^3+24u^2+6u+1` (254b), `r=36u^4+36u^3+18u^2+6u+1` (254b, `6|r-1`, `ord_r(p)=12`, `gcd(r,p^6-1)=1`). Input map: 1 deg-12 CZ root (`<=2^{30}` Ir in `chi_setup<=2^{65.712288}` u). `C_6` tower `K_h=Q[y]/(h)` (`h=y^6-2y^5+y^4+2y^3-4y+3`), `w=-y^5+y^4-y^2-2y` (`norm_w=216, sigma(w)==w`), `tau=Frob^{10}`. `MONIC_M1`: `f_{M1}(x)=x^8+(8+5w)x^6+(30+6w)x^4+(-4-7w)x^2+(-5-2w)` (deg 48, `r_2=24`, `[2,2,2,2]` mod `r`, `epsilon_f=r^2-1, norm_f_const=729`; certified full-rank integral order `O_48 subset O_{K_f}`: `[O_48:Z[y,x]/(h,f)]=2^{12} 3^{35}` [`okf_idx_ok=True`], all `1,176` `b_i b_j in O_48` [`okf_ring_ok=True`], exact `48x48` trace-matrix Bareiss `disc(O_48)=det(Tr_{K_f/Q}(b_i b_j))=2^{144} 3^{36} 19^{16}` [`okf_disc_ok=True`], hence locally maximal & unramified at all `q>19`, `lcm_den=18`), `g_{M1}(a,b)=((u+1)w+2)a^2+b^2` (deg 12, `r_2=6`, `[1,1]` mod `r`, `epsilon_g=r-1`). Live-verified (`verify_tower_algebra_and_crt`, `verify_exhaustive_fd` `min_lo=+0.449890, eps_G_hi=2.588e-5, unit_index1_proved=True, prod_bits_9=576.0, stor_bound.py`).

## 2. Stage-1 & Stage-2: C47 Sieve, `EMIT8`, Sturm 12D LLL & `P_min=19` SRT

- `E_{12,trunc}={Q(a)+Q(b)<=1,Q(a),Q(b)<=17/20} cap JointVor` on 2M-active HNF pool: `log2_V=92.171552<=92.2000`, `(B_f,B_g)=(2^{64.00},2^{64.00})`, `P_min=19, sl=94.0, U'=2^{56.977397}`, target `0.220*U'`, `+0.005` b `>3.78*SE` (`SE=0.001238`), `R_a=486.17, R_{b,GA}=645.71, V_b=2^{49.8654}, N_a=2^{45.8239}, N_5=2^{38.0117}, L_b=224.75, L_max=457.85, sup log2|N_f|=411.05<448, sup log2|N_g|=474.46<=512`.
- Constant `b_init(a)` (`v32_verify.py::EV`): `<=0.000963` b (`<0.004` pad in `eb=0.020`). `ExactScore2D` (`scale=1/3, u8_thr_max=128, u8_max_val=173<=255, bstep=0.5`): `r_g=0.991802, sf=2.0530e-6, s0=3.0151e-7`.
- **C47 sieve (`N_sc=95,858,282,916,545, N_L=2^{30}, P_min=19, P_cut=37.5, P_lat=44.00, P_top=64.00`):**
  1. **B1 `[2^{19},2^{44.00})` (`rep_lo=1.2161, occ_sb=hi_ap=0`):** B1a `16x16` (`S=0.711,624`), B1b `4x4` (`S=0.810,42.2`), B1c `b_0`-chord (`2.3975<=2.50, 7.3696<=7.45`), `185,371,824<=2^{30}` shards (`lists<=2^{75.389806}, misc<=2^{73.098267}`).
  2. **64/64-Shell `EMIT8`/`EMIT9` B2 `[2^{44.00},2^{64.00}]` (`lat_b2=3.3295, lat_lll=0.1945, C_LAT_LEAF=5.742`):** `R_A_MAX=515`, `64/64` `128 KiB` shells (`E_0<=2^{63.759909}` B), `p_overflow=0` on `[2^{44},2^{61.5}]`, `emit8_lazy_flush_ls64` (`<=1.75`, flush `<=96.0`), `EMIT9` (`<=1.268`). **Sturm Bareiss 12D LLL (`3/4->24/25, KAPPA=0.71`):** Sturm floor `6,595,719.05` -> S1 (`<=3,583` sw, `2^{28.42}`) + S2 (`<=15,469` sw, `2^{30.53}`) prove **`<=1,900,857,152 Ir<=2^{30.83}=C_LAT_LLL`** (`p<2^{64}`); Lemma E (`p<=2^{64}, R_a>=485.0, min=+4.694>0`): `3,421,809,309<=2^{31.68}=C_LAT_EXC`; `PT_BUILD_IR=2^{31.0}`. `ht_pool.b85` (`4,096` orbs, `R_a=487.0, log2_V=92.170`): `R=5.5958+-0.0204, ht_pool.pooled_bound=5.7393<=5.742` (`k_live=4`, all 16 seeds `<=5.7393`, `0/4,096` fb at `0.50%`, `PT_FB_EXC=0.110>=0.10945` at `0.354%`, 32 events).
- **Scan, `P_min=19` `L_g=8` SRT & `L_f=51` `F_0`:** `C_SCAN_G8=773/4096` (`scan_zero=0.2212`); S1 (`14,327<=15,000`), S2 `L_g=8` (`497,392` B, `sos8_sqr_v2_body`+`reg_bingcd8` `34,223<=34,250`), `L_f=51` `F_0` (`<=2^{63.9278}` B, `15.2180` EiB, hybrid NTT) -> `cof=0.6795`, **total `5.6408` Ir/cell** (`collection<=2^{80.379736174}`).

## 3. Stage-3 Filtering (H3, L-LA) & `+ls64` 2-Vec BW LA w/Sparse `H-X` Retry

DZ 2-core cutoff: `exc_crit=0.200236<0.220`, `surplus_u=0.000423>0.000350=10*TEXC_REL` (`1.208x`). 9-scale `2^{20}..2^{28}` `W=22` H3 ladder (`exc=0.220, TEXC_REL=3.5e-5`, `42/42` zero-loss [`6` seeds `901..906` at `u=20..22`, `4` at `u=23..28`], strictly monotone; `min_ncols_27=360, 28=645`, `2^{27}=2.770e-6<=2.8e-6=NC27, 2^{28}=2.488e-6`; live `part="filtsim"` `exc=0.220, u=17`) + L-LA (`ADAPTIVE.md` §3, `24` high-scale `H-trim` pairs at `exc=0.220, u=22..24`) -> `N_l^sim<=2^{38.5313}` (`K5<=9.315, W_ROW=22.5, TAB_R<=1.0`). Guarded `+ls64` 2-vec BW (`bw=(768,32), 5.5058<=5.51`, tail `<=480.0`) w/**unconditionally billed `1.0x` sparse preconditioned retry** (`A` untouched small-coeff; `D_L, D_R` via live-emulated `seg_mont5_cios` `2*(286+34)=640` Ir/row/vec + 1-nnz/col `X'` `286+54=340` Ir/col/vec + setup/unmap `F1_fb` + `98 N_sw` B RAM, `RANK-BRIDGE.md` §1, `la<=2^{74.215035}, gen<=2^{71.639307}, mem_1own<=2^{60.3983}` B), `split<=2^{72.825829}`, `G_2` + Ate verify.

## 4. Stage-4: Single-Gate `48D O_48` Boot (`KNAP-1G`, `DESCBK` 6/6, `H-EB1`)

48D order `O_48 subset O_{K_f}` boot on `MONIC_M1` (`det=p^6`, `okf_idx_ok=okf_ring_ok=okf_disc_ok=t2_chol_102_ok=True`, `|N_{K_f}(gamma)|<2^{1690.65}<2^{1691}`, guarded 3-stage `L^2` caps `(40000,320000,85000)` + limbs `[8,12,12,8,6]` + `8/8` tests `<=162,597,555,778 Ir<=268,435,456,000 Ir=FIX_LLL`, `ALPHA_F_BOOT=3.05`, exploratory `H-EB1` `q^2|N` deduction `BA*eps_q2=0.059097` in `AM` via full-gate `[1197,1691]` `s_max=0.087520` & Dusart Abel sum over `q>2^{16}`) + asym `(f,g)` side-`'f'` `62`-row `plan59` on `cells[2..117]` + `2` `[54.4,59.0]` bottom nodes (`64` nodes, `R_bot=72, b_main=64.00, jc=54.4, mu_min>=570.872, p0_max<=3.492e-3`), `DESCBK` 6/6 (`ADAPTIVE.md` §6), single-gate 1-rung T2 Suyama-12 ECM (`boot=[169,75,12,1], ea=[3,1065], x_EA=62.4375, n_A=144.9375, n_B=169`, `186`-target check within `H-ECM`), DF root (`<=2^{59.9663}` B), single-gate `KNAP-1G`: `Phi_tree<=0.569983<=0.60`, `E[runs/log]<=2.325485<=2.50`, `two_logs<=2^{78.068413710}` u (`two_dag=77.065220, two_boot_exp=77.071601, p_fail=0`).

## 5. Itemized 16-Row Ledger (`bn254-pairing-inversion`), FIX-U & Gate

|Row|Comp.|Decl.|Row|Comp.|Decl.|
|---|---:|---:|---|---:|---:|
|collection|80.379736173|80.379736174|misc|73.098266194|73.098266195|
|chi_setup|65.712288|65.712288|fb|67.968810329|67.968810330|
|la|74.215034199|74.215034200|split|72.825828051|72.825828052|
|gen|71.639306918|71.639306919|gtree|61.958740291|61.958740291|
|lists|75.389805525|75.389805526|cert|50.000001|50.000001|
|two_logs|78.068413709|78.068413710|verify|11.000001|11.000001|
|canon|74.336165877|74.336165878|wrapper|53.712288|53.712288|
|sm|75.196361267|75.196361268|output|11.761902223|11.761902224|
|exp_run|80.762543344|80.762543345|claim|79.404092258|79.404092260|

FIX-U (conditional on exploratory premises below): SZ `<=8.61399e-8` + split `<=1.61213e-12` + meter `t_run=2^{112}` `<=3.94993e-10` + MR `<=1.73473e-18` + group/boot/SM `<=1.45671e-61` + descent/storage/num `0.0` `=>` `success>=0.99999991>=0.999998`. Gate `K=7,194,244,577,235,879,602` (`K/2^{64}*0.999998>=0.39, (K-1)/2^{64}*0.999998<0.39`); `E[W]<=1+(K/2^{64})*2^{80.762543345}<=2^{79.404092260}` u.

## 6. Declared Exploratory Heuristics

- **H1/H2:** `rho_dB` + alpha (`-0.995,-0.946`), 167-class CRT, `ExactScore2D` (`scale=1/3, bstep=0.5, pad=0.270`, `g`-SRT `(14,60.0)`), uniform `E_{12} cap JointVor` (`SE=0.001238`), HT sectors (`0.711/624/0.711/0.810/42.2`), 16-run 4,096-orbit HT `[44.0,64.0]` (`C_LAT_LEAF=5.742`), Chebotarev `0.30/0.08/0.17/0.20`.
- **H3/H-trim/H3-left:** 9-scale 4-cap (`4.6e-5/4.55e-5/8.10/1.00`, `C_UNIT_5=5.51, c_tail_z6=480.0`, `42/42` zero-loss + `24` high-scale `exc=0.220` `H-trim` pairs); L-LA `N_l^sim<=2.8e-6 U'+6, K5 x 1.15, W_ROW=22.5, bw=(768,32)`.
- **H-SM/H-R/H-X (`RANK-BRIDGE.md` §1):** standard `exploratory-v1` STNFS/BW premises (primary & sparse retry controllability/observability both declared as exploratory `H-X`, w/`1.0x` sparse retry `D_L,D_R` `+640` Ir/row/vec & 1-nnz/col `X'` `340` Ir/col/vec via `seg_mont5_cios=286` Ir billed in `la`/`gen`; `FIX-U` conditional on `H-X` & `SZ<=8.61399e-8`).
- **H5/H5-W/H-ECM/H-SEP/H-EB0..3 (`ADAPTIVE.md` §1):** `P(M=0|slot)<=max(0.001,(1+0.5*mu)^{-1})` (`Phi_tree<=0.569983`); single-gate `2.0*psurv512_hi` (`H-EB0`, margin `3.6081`, `4x` surv `->2^{79.601639}`); `H-SEP>=0.60` (`186`-target check within `H-ECM`); usable `>=1/2` (`ALPHA_F_BOOT=3.05`, exploratory `H-EB1` `q^2|N` deduction `BA*eps_q2=0.059097` over `[1197,1691]`, `boot_mini` `0/62` bad, `1/4->2^{79.525498}`); pairs `<=2^{30}`; 3-SE means.
- **H-PT (`KERNELS.md` §5):** `kernels_pt.s` (`6/27/38`), `PT_ROWS=1.009, CANDS=1.031, EXTRA=0.006, PT_FB_EXC=0.110` (`0.10945`, 32 events), `PT_BUILD_IR=2^{31.0}, PT_CERT_IR=131,072, PT_GLOBAL_IR=2^{40}`, `c_lat_use=5.742+0.110=5.852`, `pt_cert` (C1–C3, `eps<=0.50%==DELTA, PT_G=2`; Thms A/B) else `level3_fallback`.

## 7. L-LA & Ablation (`part="ablation"`)

L-LA (`ADAPTIVE.md` §3): `texc=6` trim -> `N_l^sim<=2.8e-6 U'+6<=2^{38.5313}` (`2^{27}` `2.770e-6`, `2^{28}` `2.488e-6`), `<=2^{12}` passes (`2^{28}` Ir/rel in `misc`).
Ablation (`all_on=79.404092258`, `each_switch_lowers=True`): `v61_off=79.745170554, v60_off=79.863442096, v59_off=80.386906071, v58_off=79.708735162, v55_off=80.928256560, v54_off=82.117590589, v53_off=82.632667370, v52_off=82.721485573, v51_off=82.725750612, v50_off=79.753761674, C47_RPN_off=79.731159439, SECTORS_off=79.464708057, LISTS_LS64_off=79.632777480, EMIT7_off=79.637013104, PT_off=79.843858222, L_LA_off=81.304432437`.
