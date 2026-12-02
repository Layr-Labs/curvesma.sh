# bn254-pairing-inversion: Scalar ARMv8.7-A +ls64 Hybrid NTT, `sos8_sqr_v2`, `P_min=19` `L_g=8` SRT, 54-Shell `EMIT8`, Bareiss 12D LLL & `KNAP-2G`: E[W] <= 2^80.368119022 u

Track `bn254-pairing-inversion`. Input: `z` uniform in `G_T` (`g=e(P_0,Q_0)`, prime `r`); recover `x in [0,r-1]` via (6,2) STNFS and output `(P_0,[x]Q_0)` (`<=5,422,256` Ir `<<2^{11.761903}` u in `output`, Ate pairing `<=40,297,005` Ir `<2^{11.000001}` u in `verify`, `wrapper<=2^{53.712288}` u; `KERNELS.md` §3). Unit: `C=20,000` scalar AArch64 integer ops (`-march=armv8.7-a+ls64 -mgeneral-regs-only`, `simd=0`; disclosed `1`-Ir `exploratory-v1` atomics `STADDB`/`LDADD`/`LD64B`/`ST64B`; no NEON/SVE/DC ZVA/fp64/C/`x18`; `p_num=0`). Self-contained (`audit_bn_cm.py`, `37/37` default + 9 follow-up parts). Analytic, exploratory claim (`bn254-c6-v58b-pi`, `2^{80.368119022}`). All pads (`ALPHA_F=-0.995,ALPHA_G=-0.946,SCAN_OV=1.05,BA=D2=2.0`) & `.s` kernels live-verified. No prior verdict, status, or score is a premise.

## 1. Tower, Algebra & Geometry

BN254: `u=4965661367192848881`, `p=36u^4+36u^3+24u^2+6u+1` (254b), `r=36u^4+36u^3+18u^2+6u+1` (254b, `6|r-1`, `ord_r(p)=12`, `gcd(r,p^6-1)=1`). Input map: 1 deg-12 CZ root (`<=2^{30}` Ir in `chi_setup<=2^{65.712288}` u). `C_6` tower `K_h=Q[y]/(h)` (`h=y^6-2y^5+y^4+2y^3-4y+3`), `w=-y^5+y^4-y^2-2y` (`norm_w=216`, `sigma(w)==w`), `tau=Frob^{10}`. `MONIC_M1`: `f_{M1}(x)=x^8+(8+5w)x^6+(30+6w)x^4+(-4-7w)x^2+(-5-2w)` (deg 48, `r_2=24`, `[2,2,2,2]` mod `r`, `epsilon_f=r^2-1`, `norm_f_const=729`), `g_{M1}(a,b)=((u+1)w+2)a^2+b^2` (deg 12, `r_2=6`, `[1,1]` mod `r`, `epsilon_g=r-1`). Live-verified (`verify_tower_algebra_and_crt`, `verify_exhaustive_fd` `min_lo=+0.449890`, `eps_G_hi=2.588e-5`, `unit_index1_proved=True`, `prod_bits_9=576.0`, `stor_bound.py`).

## 2. Stage-1 & Stage-2: C47 Sieve, 54-Shell `EMIT8`, Bareiss 12D LLL & `P_min=19` SRT

- `E_{12,trunc}={Q(a)+Q(b)<=1,Q(a),Q(b)<=17/20} cap JointVor` on 2M-active HNF pool: `log2_V=93.458698<=93.4650`, `B_f=B_g=2^{64.00}`, `P_min=19`, `sl=94.0`, `U'=2^{56.977397}`, target `0.395*U'`, `+0.005` b `>3.78*SE` (`SE=0.001244`), `R_a=523.69`, `R_{b,GA}=695.55`, `V_b=2^{50.5090}`, `N_a=2^{46.4675}`, `N_5=2^{38.5480}`, `L_b=242.09`, `L_max=493.19`, `sup log2|N_f|=416.20<448`, `sup log2|N_g|=475.75<=478.0<512`.
- **Constant `b_init(a)` (`v32_verify.py::EV`):** `|log2 N_g(a,b)-log2 N_g(a,0)|<=0.000963` b (`<=0.002890` b naive `<0.004` b pad in `eb=0.020`). `ExactScore2D` (`scale=1/3`, `u8_thr_max=128`, `u8_max_val=173<=255`, `bstep=0.5` vs `0.25`: `rg_diff=0.000148`, `sf_rel=0.0032`): `r_g=0.991734`, `sf=1.8989e-6`, `s0=2.8086e-7`.
- **Two-tier C47 sieve (`N_sc=113,661,131,023,264`, `N_L=2^{30}`, `P_min=19`, `P_cut=37.5`, `P_lat=44.00`, `P_top=64.00`; `KERNELS.md` §1, `STORAGE.md`):**
  1. **Direct-Apply Band-1 `[2^{19},2^{44.00})` (`rep_lo=1.1396`, `occ_sb=hi_ap=0`):** B1a `[19,33)` `16x16` (`744`, `S_b1a=0.711`, `624` runs), B1b `[33,37.5)` `4x4` (`48`, `S_b1b=0.810`, `42.2` runs), B1c `[37.5,44.00)` contiguous `b_0`-chord (`2.3975<=2.50` Ir/pt, `7.3696<=7.45` Ir/res). `272,342,689<=2^{30}` shards (`lists<=2^{75.978635}`, `misc<=2^{74.282057}`).
  2. **54-Shell `+ls64` `EMIT8`/`EMIT9` Lattice B2 `[2^{44.00},2^{64.00}]` (`lat_b2=3.1577`, `lat_lll=0.1202`, `C_LAT_LEAF=5.505`):** `54` inner `128 KiB` + `10` outer `64 KiB` shells (`E_0<=2^{63.999041}` B, `DUMMY_ARENA<=2^{59.0903}` B). `M_m=3*M_gs_ell_K(24)` proves `p_overflow=0` on `[2^{44.0},2^{61.5}]`; `emit8_lazy_flush_ls64` (`1.6719<=1.75` Ir/bucket, `80.96<=96.0` Ir/flush in `misc`) + `EMIT9` (`<=1.268`). **Cauchy-Interlacing Bareiss 12D LLL (`9/10->99/100`):** Sturm `lambda_i(G_6)` (`g6_eigen_sturm_ok=True`) -> S1 (`9/10`, `<=9,783` swaps, `<=2^{29.87}` Ir) + S2 (`99/100`, `<=59,313` swaps, `<=2^{32.46}` Ir) prove **`<=6,883,638,144 Ir<=2^{32.69}=C_LAT_LLL`** (`p<2^{64}`, `lat_b2_p64_proved=True`). Lemma E (`fd_bounds.py::e()`, `p<=2^{64}`, `R_a>=523.5`): `E[0..2]>=+9.58>0`, exact levels `3..11`, `exact_level_work_ir=2^{31.0265}<=2^{31.05}=C_LAT_EXC`; `PT_BUILD_IR=2^{31.0}`. `ht_pool.b85` (`4,096` orbs, `R_a=524.0,log2_V=93.460`): `R=5.3730+-0.0179`, all `16/16` `ht_run` `<=5.4981<=5.505=C_LAT_LEAF` (`0/4,096` fallbacks at `0.50%`, `PT_FB_EXC=0.045>=0.04466`).
- **Scan, `P_min=19` `L_g=8` `g`-SRT (`sos8_sqr_v2`) & `L_f=51` `F_0` (Hybrid NTT):** `C_SCAN_G8=773/4096` (`scan_zero=0.2205`); `B_coord` (`N_B=2^{16}`, `C_NORM_G=8,130`, `C_NORM_F=16,660`), S1 `g`-SRT (`B_1-60<=3*w_raw`, `14,327<=15,000` Ir, `s1_gate_sandwich_ok=True`), S2 `L_g=8` (`497,392` B, `sos8_sqr_v2_body`+`reg_bingcd8` `34,223<=34,250=C_SRT_G_LEAF`), and `L_f=51` `F_0` (eligible `f`-side prime product `P`, `F_0<=2^{63.9278}` B, hybrid NTT `CF=1,982,267.8` Ir; `STORAGE.md` §1) -> `cof=0.6327`, **total `5.2706` Ir/cell** (`collection<=2^{81.568949127}`).

## 3. Stage-3 Filtering (H3, L-LA) & `+ls64` 2-Vec BW LA

9-scale `2^{20}..2^{28}` `W=50` H3 ladder (`(64,64), exc=0.395, TEXC_REL=1.40e-4`, `36/36` zero-loss; live `verify_live_filtsim_z6` at exact production `exc=0.395`; `surplus_u=0.001646>0.00140`, `exc_crit=0.376371<0.395`, `min_ncols_27=719`, `min_ncols_28=1,162`) + L-LA (`H-trim`, `H3-left`, §7) -> `N_l^sim<=6.2e-6 U'+6<=2^{39.6781}` (`D=N_l+5`, `K5<=9.1425`, `W<=50.5`, `TAB_R<=1.0`). Guarded `+ls64` 2-vec BW (`bw=(768,32)`, `5.5058<=5.51`, tail `470.26<=480.0`, shifted `PM-Basis` `gen<=2^{71.706162}`, `la<=2^{75.204075}`, `mem_1own<=2^{61.0937}` B), `split<=2^{73.670414}`, `RANK-BRIDGE.md`, `G_2` output + Ate verify.

## 4. Pure k=1 Boole + Wald i.i.d. Boot (`BA=D2=2.0`, `DESCBK` 6/6, `KNAP-2G`)

Coordinate-ball `plan59` + 2 `[56.0,59.0]` nodes (`64` nodes, `R_bot=58`, `BOUND_CELL=24.0`, `b_main=64.0`, `jc=56.0`, `mu_min>=577.666`, `p0_max<=3.451e-3`), `DESCBK` 6/6 (`ADAPTIVE.md` §6), 2-gate T2 Suyama-12 ECM (`boot=[185,80,12,1]`, `ea=[3,1265]`, `b_mid=132.5`, `BOOT_KM=56`, `tau2=800.0`, `surv_per_lat=2.2913e-5`, `g2_surv=6.869e-8` under `H-EB0-2G`, Step B `<=2^{58.136}` Ir charged `2^{59}` Ir; `166` targets / `197,011` intervals), DF boot root (`<=2^{60.4663}` B), and `KNAP-2G` (§9): `Phi_tree<=0.506029<=0.60`, `E[runs/log]<=2.024407<=2.50`, `two_logs<=2^{76.878712991}` u (`two_dag=76.514711,two_boot_exp=74.713787,p_fail=0`).

## 5. Itemized 16-Row Ledger (`bn254-pairing-inversion`), FIX-U & Rational Gate

|Row|Comp.|Decl.|Row|Comp.|Decl.|
|---|---:|---:|---|---:|---:|
|collection|81.568949126|81.568949127|misc|74.282056556|74.282056556|
|chi_setup|65.712288000|65.712288000|fb|67.968810329|67.968810330|
|la|75.204074253|75.204074254|split|73.670413260|73.670413260|
|gen|71.706161710|71.706161711|gtree|61.958740291|61.958740291|
|lists|75.978634944|75.978634945|cert|50.000001000|50.000001000|
|two_logs|76.878712991|76.878712991|verify|11.000001000|11.000001000|
|canon|74.979738978|74.979738979|wrapper|53.712288000|53.712288000|
|sm|76.040722465|76.040722466|output (`[x]Q0 in G2`)|11.761902223|11.761902224|
|exp_run (sum 81.7265701062)|81.726570105|81.726570107|E[W] claim|80.368119020|80.368119022|

FIX-U: SZ `<=1.90739e-7` + split `<=2.895e-12` + meter `t_run=2^{112}` `<=7.706e-10` + MR `<=1.735e-18` + group/boot/SM `<=1.292e-62` + descent/storage/num `0.0` `=>` `success>=0.99999980>=0.999998`. Gate `K=7,194,244,577,235,879,602` (`K/2^{64}*0.999998>=0.39`, `(K-1)/2^{64}*0.999998<0.39`); `E[W]<=1+(K/2^{64})*2^{81.726570107}<=2^{80.368119022}` u.

## 6. Declared Exploratory Heuristics

- **H1/H2:** `rho_dB` + coprime-to-6 alpha (`-0.995,-0.946`), 167-class CRT, `ExactScore2D` (`scale=1/3, bstep=0.5, pad=0.270`, 2-stage `g`-SRT `(14,60.0)` `(-1.5,+2.0)` b), uniform `E_{12} cap JointVor` (`SE=0.001244`), 4,096-sample HT sectors (`S_b1a=0.711, RUNS_b1a=624, S_sc=0.711, S_b1b=0.810, RUNS_b1b=42.2`), 16-run 4,096-orbit HT `[44.0,64.0]` (`R_a=524.0, log2_V=93.460, C_LAT_LEAF=5.505`), Chebotarev `0.30/0.08/0.17/0.20`.
- **H3/H-trim/H3-left:** 9-scale 4-cap (`0.000180/0.000178/7.95/1.00`, `C_UNIT_5=5.51`, `c_tail_z6=480.0`, live `verify_live_filtsim_z6` at exact production `exc=0.395`); L-LA `N_l^sim<=6.2e-6 U'+6`, `K5 x 1.15`, `W_ROW=50.5`, `bw=(768,32)` (§7).
- **H-SM/H-R/H-X (`RANK-BRIDGE.md` §1):** standard `exploratory-v1` STNFS/BW premises (trivial `chi`-isotypic `Cl[r]`, full `F_r`-ranks `4,1`; 1D kernel; Coppersmith/Kaltofen–Villard/Thomé generic `(X,Z)` controllability/observability, conditional `SZ<=1.90739e-7`).
- **H5/H5-W/H-ECM/H-SEP/H-EB0..3 (`ADAPTIVE.md` §1):** `P(M=0|slot)<=max(0.001,(1+0.5*mu)^{-1})` (`Phi_tree<=0.506029`, `E[runs/log]<=2.024407`); `2.0*psurv512_hi`; `H-SEP>=0.60` (`166` targets/`197,011` intervals `min_iv_ratio=1.005406`); Gate-1 margin `2.8838`; `H-EB0-2G` (`C_1<=2^{1265}, C_2<=2^{800}`, matched dimensionless ratios `b_mid` `0.5833` & `tau_2/tau_1=0.6324`, `part="boot_evidence"`: `u=-3` `154/210.0=0.7333` [`D2` `0.3666`, `ctrl=141`], `u=5` `19/29.0=0.6546` [`D2` `0.3273`, `ctrl=18`]; `4x` surv `->2^{80.383885}`); usable `>=1/2` (`1/4->2^{80.379220}`); pairs `<=2^{30}`; 3-SE means.
- **H-PT (§8):** `kernels_pt.s` (`6/27/38`), `PT_ROWS=1.008, CANDS=1.025, EXTRA=0.006`, `PT_FB_EXC=0.045` (stress `0.04466` at `0.346%`), `PT_BUILD_IR`, `PT_CERT_IR`, host table & `DESC`.

## 7. L-LA & Ablation (`part="ablation"`)

L-LA (`ADAPTIVE.md` §3): `texc=6` trim -> `N_l^sim<=6.2e-6 U'+6<=2^{39.6781}` (`2^{27}` `5.554e-6`, `2^{28}` `4.577e-6`), `<=2^{12}` passes (`<=14,685` Ir/pass/rel + `8,192` Ir/drop; `2^{28}` Ir/rel in `misc`).
Ablation: `v58_off` `80.671292581`, `v55_off` `80.911200404`, `v54_off` `81.544783796`, `v53_off` `82.085741096`, `v52_off` `82.233309658`, `v51_off` `82.239288547`, `v50_off` `80.750643682`, `C47_RPN_off` `80.792038987`, `SECTORS_off` `80.446579889`, `LISTS_LS64_off` `80.554053774`, `EMIT7_off` `80.681274047`, `PT_off` `80.934651239`, `L_LA_off` `83.595628703`; `shipped_equals_declared=True`, `each_switch_lowers_the_claim_from_all_on=True`.

## 8. PT: Patch-Stencil Tables (Levels 2..0)

On `[2^{44.00},2^{64.00}]`, levels `11..3` splice to `E_0` tables (`kernels_pt.s`, `KERNELS.md` §5) when `pt_cert` & `orbit_check` accept, else `level3_fallback`. With Bareiss `(d,lam)` (`9/10->99/100`) and `T=95,227,490,598,912` (`R_a=524.0>=523.69`): `MU[j][k]=(lam[j][k]<<32)//d[k+1]`, `EK[k]=min(2^64-1,(d[k+1]<<64)//(d[k] T))`, `GW[k]=ceil(2^38 d[k] T/d[k+1])`, `CV[k]=isqrt(ceil(d[k] T/d[k+1]))+1+sum_{j>k} ceil(CV[j]/2)`, `K_k=1+sum_{j>k} CV[j]`, `en_k(D)=(((max(D-K_k,0)>>13)^2 EK[k])>>64)`, `Lam(M)=isqrt(M<<52)+1`. `pt_cert` checks C1 (`2|lam[j][k]|<=d[k+1]`), C2 (`2^39<=EK[k]<2^64-1`), C3 (`en_{1,2}(120 Q32+1)>2^38`), `eps<=0.50%==DELTA` (`PT_G=2`; Thms A/B `KERNELS.md` §5.3–§5.4; Run-5 `eps`: `0.177..0.345%`). Charge: `c_lat_use=5.505+0.045=5.550`/leaf (`0/4,096` `>0.50%`, `6/4,096` `>0.346%`, Poisson `0.04466<=0.045`; `R_hat=5.3730+-0.0179`, `ht_run=5` `k_live=4` `pooled_bound=5.4981<=5.505`; `PT_BUILD_IR=2^{31.0}` [`2^{30.942}`], `PT_CERT_IR=131,072`, `PT_GLOBAL_IR=2^{40}` in `misc`; `lat_lll=0.120145`, `lat_b2=3.157653`).

## 9. REPLAN & `KNAP-2G` (`ADAPTIVE.md` §§4–5)

`62`-row `plan59` + `2` bottom `[56.0,59.0]` nodes (`R=58`, `nodes=64`, `b_main=64.0`, `jc=56.0`): `surplus_u=0.001646`, `exc_crit=0.376371<0.395`, `boot=[185,80,12,1]`, `ea=[3,1265]`, `b_mid=132.5`, `tau2=800.0`, `mu_min>=577.666>=500`, `p0_max<=3.451e-3<=0.005`, `Phi_tree<=0.506029<=0.60`, `E[runs/log]<=2.024407<=2.50`, `min_iv_ratio=1.005406`, `two_logs<=76.878713`. `boot_gate_knapsack_2g` (`KNAP-2G`, exact over conservative relaxed integer row budgets, straddling `(130,135)` has 0 Gate-2 wt) bounds boot children under `cof<=2^{1265}` and `cof_{>132.5}<=2^{800}` (`<=12` A, `<=1` B) by `min(M_V, worst row)` (`48` random + `7` reduced exhaustive `ok=True`; `KNAP_ON=False`: `two_logs<=82.017932`, claim `81.498100409`).
