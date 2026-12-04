# bn254-pairing-inversion (v71): Sub-77 `(62,62)` `exc=0.055` `W=14`, Current-Geometry `EMIT8` Denom & 1-Bit 250-Node `plan59` (`<= 2^76.638094730` u)

Track `bn254-pairing-inversion`. Input: `z` uniform in `G_T` (`g=e(P_0,Q_0)` of prime order `r`); recover `x in [0,r-1]` with `g^x=z` via (6,2) STNFS and output `(P_0,[x]Q_0)` (`<=5,422,256` Ir `<< 2^{11.761903}` u in `output`, verified via optimal Ate pairing `<=40,297,005` Ir `< 2^{11.000001}` u in `verify`, `KERNELS.md` §3). Score unit: `C=20,000` scalar AArch64 integer instructions (`-march=armv8.7-a+ls64 -mgeneral-regs-only`, `simd=0`; disclosed `1`-Ir scalar atomics: `FEAT_LSE` `STADDB`/`LDADD` & `FEAT_LS64` `LD64B`/`ST64B` — explicit exploratory-v1 ISA assumption; no NEON/SVE, DC ZVA, fp64, TABM, external C, routers, or `x18`; every cross-node byte/flush charged in `STORAGE.md` §2; `p_num=0`). Self-contained across `proof.md`, `RANK-BRIDGE.md`, `STORAGE.md`, `KERNELS.md`, `ADAPTIVE.md` and pure-stdlib `audit_bn_cm.py` (`41/41` default checks + 12 parts). Direct base: `bn254-c6-v69` (`e36b5fd5`, `77.401879865`). No prior verdict/score is a premise.

**Delta (`bn254-c6-v71`, `<= 2^{76.638094730}`, `-0.763785135` b vs `v69`, zero new premises):**
1. **`(Lf,Lg)=(62,62)`, `exc=0.055, TEXC_REL=2.0e-6, W=14` + Zero-Skip 50-Run `H3` Ladder (`§§2–3`):** Shrinks `U'` `3.87x` (`2^{55.02}`), cuts `lat_lll<=0.1936` (`p<2^{62}` `C_LAT_LLL=2^{30.60}`), `cof<=0.3551`, `la<=68.2935`, `log2_V<=89.001173` (`R_a=404.82`) -> `collection<=2^{77.165564617}`, `lists<=2^{73.090026103}`.
2. **Current-Geometry `EMIT8` Flush Denominator (`E8_LOG2_V_LO=88.90`), `R_A_MAX=435` & Fresh `Lg=62, R_a=404` PT/HT (`§§2, 8`):** Replaces legacy hardcoded `2^{92.45}*1.5184/(0.34*p)` in `v20_lat_b2.py::e8_orbit_flush_ir` with `I=2^{88.90}/p`. Because `D(I) = sum_s min_G [(Q_s N_SC/I)(2.75/T+45.5/2^{38})+R_s*98/G]` is strictly decreasing in `I`, any lower bound `I<=I_actual` yields a strict upper bound `D(I)>=D(I_actual)` (orbits with `D(I)>0.98` switch to `EMIT9`, no `N_SC` scan). `audit_bn_cm.py` enforces `e8_denom_le_current_pop_ok=True`: `88.90<=log2_V-0.05` and `(512/729)*Vol(E_{12}(404))/(12*p)>=2^{88.90}/p` (below even 1 ideal's wheel-filtered count, `6x` below a `Z_6`-orbit). Fresh 4,096-orbit `ht_pool.b85` + `pt_pop.TAB` certify `C_LAT_LEAF=5.999>=5.9981` across all 16 seeds (`0` replay errs, `0/4,096` PT fallbacks at `0.50%`, `PT_FB_EXC=0.040>=0.03979`).
3. **1-Bit 250-Node DP `plan59` & Proved `SIEVE_HIT=10.26` (`§§4, 9`):** 1-bit bins over `[59,175]` (`248` rows + `2` `R=72` `(54.4,59.0)` bottom nodes = `250` nodes, uniform `p0_floor=0.001`) + verbatim 9-op `seg_desc_sieve_hit` + `C_LAT_APPLY=1.26` (`SIEVE_HIT=10.26`) -> `two_logs<=2^{76.675498689}` (`two_dag<=76.331429`, `mu_min>=502.76`, `Phi_tree<=0.533397`, `E[runs/log]<=2.143149`).

## 1. Tower, Exact Algebra, `{2,3,7,19}` Passive Jensen & CRT Schirokauer Maps

BN254: `u=4965661367192848881`, `p=36u^4+36u^3+24u^2+6u+1` (254b), `r=36u^4+36u^3+18u^2+6u+1` (254b, `6|r-1`, `ord_r(p)=12`, `gcd(r,p^6-1)=1`). Totally complex `C_6` tower `K_h=Q[y]/(h(y))` (`h=y^6-2y^5+y^4+2y^3-4y+3`, `w=-y^5+y^4-y^2-2y`, `norm_w=216`, `sigma(w)=w`, `tau=Frob^{10}`). `MONIC_M1`: `f_{M1}=x^8+(8+5w)x^6+(30+6w)x^4+(-4-7w)x^2+(-5-2w)` (`CONTENT_BITS=0`, `norm_f_lead=1`, `norm_f_const=729`, `r_2=24`, `epsilon_f=r^2-1`) and `g_{M1}=((u+1)w+2)a^2+b^2` (`r_2=6`, `epsilon_g=r-1`). Verified live (`verify_tower_algebra_and_crt`, `verify_exhaustive_fd` `min_lo=+0.449890`, `eps_G_hi=2.588e-5`, `unit_index1_proved=True`, `stor_bound.py`).
- **Exact `{2,3,7,19}` Passive Jensen (`ET()`):** Exact `Fraction` convolution (`2,979` classes, `1/64`-b floor, `trunc_f=8.00153<=8.03358`, `trunc_g=5.37781<=5.41069`; live over `F_49,F_19`, zero new premises).
- **Exact CRT Degree-2/1 SM (`verify_crt_sm_r2`):** `24` quadratics mod `r^2` (`508`b) + `12` linears (`254`b), `iso_errs=hom_errs=0`, `DESC.Bv(508)[0]=1,685` Ir (`<=2.675e8` Ir/rel) -> **`sm<=2^{64.555268882}` u**.

## 2. Stage-1 & Stage-2: C47 Two-Tier Sieve, `b_init(a)`, `canon` & `B_coord` Stage-B

- `E_{12,trunc} cap JointVor` on 2,000,000-active HNF `MONIC_M1` pool (`log2_V<=89.001173<=92.60`, `B_f=B_g=2^{62}`, `P_min=19`, `sl=88`, `U'=2^{55.024319}`, target `0.055*U'`, `+0.005` b `>3.9*SE`, `R_a=404.82`, `R_{b,GA}=537.66`, `V_b<=2^{48.2803}`, `N_a<=2^{44.2387}`, `N_5<=2^{36.6908}`, `L_b=187.14`, `L_max=381.24`, `sup|N_f|<=398.37<448`, `sup|N_g|<=471.29<512`).
- **`b_init(a)` (`EV`):** On `E_a(0.855)` (`R_a<=435`), `|log2 N_g(a,b)-log2 N_g(a,0)|<0.004` b (`eb=0.020`), certifying `r_g=0.989310`, `sf=8.7343e-7`, `s0=1.7482e-7` (`u8_scale=0.325, thr<=127, init>=1, max<=170, wp_errs=0`).
- Two-tier C47 sieve (`N_sc=35,245,519,831,138`, `ROW_VBASE=2^{48}`, `N_L=2^{27}`, `P_min=19, P_B1_SPLIT=32, P_cut=37, P_lat=42, P_top=62`; `KERNELS.md` §1, `STORAGE.md`):
  1. **Band-1 `[2^{19},2^{42})` (`rep_lo<=1.1288<=1.150`, `occ_sb=hi_ap=0`):** Disjoint VA, `256x b1_apply` (`1.251`), `C_B1_ROW=32.7`, `C_B1C_ROW=25.7`, `18,085,243<=2^{27}` shards, `lists_node_max<=2^{61.0740}` B, `C_LIST_B1=6.33`, **`lists<=2^{73.090026103}` u**.
  2. **All-64-Shell `EMIT8` + `EMIT9` Lattice B2 `[2^{42},2^{62}]` (`lat_b2<=3.5714<=3.950`, `lat_lll<=0.1936<=0.450`, `C_LAT_LEAF=5.999`):** `64/64` shells `128 KiB` (`E_0<=2^{62.8571}` B), `emit8_lazy_flush` (`2.75`) amortized over `I=2^{88.90}/p` (`e8_denom_le_current_pop_ok=True`; `D(I)>0.98` -> `EMIT9`), `3/4->24/25` Bareiss LLL (`C_LAT_LLL=2^{30.60}>=1,622,811,280`), ellipsoid-DP `C_LAT_EXC=2^{27.30}` (`Lg=62, R_a>=390`), 4,096-orbit `ht_pool.b85` at `R_a=404.00<=404.82` (`5.9981<=5.999`, `0/4,096` PT fallbacks at `0.50%`, `PT_FB_EXC=0.040>=0.03979`, `PT_ROWS=1.010>=1.00882`, `PT_CANDS=1.030>=1.02626`, `PT_BUILD_IR=2^{30.59}>=2^{30.585}`).
- **Scan, Stage-B & `canon`:** `init8_u8`/`scan8_u8` (`0.188721`, `scan_zero<=0.2235<=0.230`), `C_NORM_G=8,130`, `C_NORM_F=16,660`, `g`-SRT `L_g=8` (`cios8+reg_bingcd8`, `35,087<=35,100`), `f`-SRT `L_f=51` (`2^{53}/2^{55}/2^{56}` NTTs + `NTT2`) -> **`cof<=0.3551<=0.780`**, total **`<=5.4722<=6.500`** Ir/cell (**`collection<=2^{77.165564617}` u**); operation-counted `canon` (`6,000` Ir/rel + `200` Ir/pt) -> **`canon<=2^{49.119374643}` u**.

## 3. Stage-3 Filtering (H3) & `LD64B` Cauchy-Binet Gram Block Wiedemann LA

Zero-skip 9-scale `2^{20}..2^{28}` `W=14` `H3` ladder at `(62,62), exc=0.055, TEXC_REL=2.0e-6` (`nf=367.51, ng=460.80`, **50/50** zero-loss on seeds `201..206`/`201..204`, `min_ncols_all50=4>=3`, `min_ncols_28=92>=50`, `max_rel_fit_err=0.1165<0.15`, `max N_sw_U_28<=2.4140e-6<3.5e-6`, peel `surplus_u>=2.464e-5`, `exc_crit=0.048677<0.055`, `h=0.998624`) yields unmodified `M` (`0` drops, `N_M<=3.5e-6 U'`, `c_M<=5.0e-7 U'`, `K5<=11.20`, `W_ROW=20.5`, `TAB_R_CAP=1.00`). BW on `M_gram=M_prod^T D_alpha M_prod` (`c_live<=2^{34.0928}`, `RANK-BRIDGE.md` §1; fail `<=c_live/2^{64}`, `MONT5=286`, setup `<2^{55.93}` Ir in `misc`): `bw=(256,24)`, `C_UNIT_5=5.87`, `c_tail_z6=364.0`, **`gen<=2^{61.736687412}`**, **`la<=2^{68.293449086}`**, `mem_1own<=2^{59.2858}` B `<2^{64}` B, `split<=2^{68.299014648}`.

## 4. Pure k = 1 Boole + Wald 3-Gate Boot & 1-Bit 250-Node `plan59` (`KNAP-3G`)

1-bit DP `plan59` (`248` rows + `2` `(54.4,59.0)` `R=72` bottom nodes = `250` nodes, `p0_floor=0.001`, `mu_min>=502.76>=500`, `p0_max<=0.003963<=0.005`), all 6 `DESCBK` constants proved (`ADAPTIVE.md` §5: verbatim 9-op `desc_sieve_hit` + `C_LAT_APPLY=1.26` -> `SIEVE_HIT=10.26`, `PAIR_SETUP=20.3M`, `FIX_LLL=402B`), 3-gate 1-rung T2 ECM (`b_mid1=98.53125/tau15=1060.0`, `b_mid2=129.6771/tau2=610.0`), DF boot root (`<=2^{60.1226}` B, peak `<=2^{63.1226}` B), `boot=[174,86,13,1], ea=[3,1300]`, and `KNAP-3G`: **`two_logs<=2^{76.675498689}` u** (`two_dag<=76.331429`, `two_boot_exp<=74.438891`, `Phi_tree<=0.533397`, `E[runs/log]<=2.143149`, `p_descent_fail=0.0`).

## 5. Itemized 16-Row Ledger (`bn254-pairing-inversion`), FIX-U & Gate

|Row|Comp. (log2 u)|Decl. (log2 u)|Row|Comp. (log2 u)|Decl. (log2 u)|
|---|---:|---:|---|---:|---:|
|collection|77.165564616|77.165564617|misc|68.420138092|68.420138092|
|chi_setup|65.712288000|65.712288000|fb|66.014614019|66.014614020|
|la|68.293449085|68.293449086|split|68.299014647|68.299014648|
|gen|61.736687412|61.736687412|gtree|59.493322448|59.493322449|
|lists|73.090026102|73.090026103|cert|50.000001000|50.000001000|
|two_logs|76.675498688|76.675498689|verify|11.000001000|11.000001000|
|canon|49.119374642|49.119374643|wrapper|53.712288000|53.712288000|
|sm|64.555268881|64.555268882|output (`[x]Q0 in G2`)|11.761902223|11.761902224|
|exp_run|77.996545814|77.996545815|E[W] claim|76.638094728|76.638094730|

FIX-U: `main_matrix<=4.96582e-09` + split `<=6.994e-14` + descent `0` + meter `t_run=2^{112}` `<=5.807e-11` + storage `0` (`<=2^{94.1645}` B `<2^{95}` B) + MR `<=1.735e-18` + group/boot/SM `<=3.072e-62` + numerical `0` `=>` `success>=0.99999999>=0.999998`. Gate `K=7,194,244,577,235,879,602` (`K/2^{64}*0.999998>=0.39`, `(K-1)/2^{64}*0.999998<0.39`): **`E[W]<=1+(K/2^{64})*2^{77.996545815}<=2^{76.638094730}` u**.

## 6. Declared Exploratory Heuristics

- **H1 / H2:** `rho_dB` + coprime-to-6 alpha (`-0.995/-0.946`, `+0.08` pad), 2,979-class `{2,3,7,19}` `ET()`, `ExactScore2D` (`r_g=0.989310, sf=8.7343e-7, s0=1.7482e-7`), uniform `E_{12,trunc} cap JointVor` (`SE=0.001274`), 4,096-sample HT sector bounds, 12D B2 H2 & `Lg=62, R_a=404` HT calibration under `I=2^{88.90}/p` (`C_LAT_LEAF=5.999`), Chebotarev caps `0.30/0.08/0.16/0.20`.
- **H3 / H3-left:** Zero-skip 9-scale `2^{20}..2^{28}` `(62,62), exc=0.055, W=14, TEXC_REL=2.0e-6` 4-cap envelope `3.5e-6/3.5e-6/11.20/1.00` (50/50 zero-loss) & `c_M/U'<=5.0e-7`. Gram squaring `M_gram` is unconditional.
- **H-SM / H-R / H-X (`RANK-BRIDGE.md` §1):** Trivial `chi`-isotypic `Cl[r]` & full `F_r`-ranks `4,1`; `H-R` on unmodified `A_rect`; Coppersmith BW `H-X` on `M_gram` (`main_matrix<=4.96582e-9`).
- **H5 / H5-W / H-ECM / H-SEP / H-EB0..H-EB3 / H-EB0-3G (`ADAPTIVE.md` §§1–2):** Uniform `p0_floor=0.001`, `2.0*psurv512_hi`, 1-rung T2 ECM (`SEPARATION>=0.60`), 3-gate boot (`b_mid1=98.53125/tau15=1060.0`; `b_mid2=129.6771/tau2=610.0`).
- **H-PT (§8):** `kernels_pt.s` §8.1; pop factors `<=1.010/1.030/0.006`; `PT_FB_EXC=0.040` (stress `0.03979`, `5/4,096` events, `0/4,096` at `0.50%`); `PT_BUILD_IR=2^{30.59}`. Zero new premises from `(62,62)`, `E8_LOG2_V_LO=88.90`, 1-bit `plan59`, `SIEVE_HIT=10.26`, `{2,3,7,19}`, `canon`, `R_A_MAX=435`, `C_LAT_LLL=2^{30.60}`, `C_LAT_EXC=2^{27.30}`, Gram BW, CRT SM, `Ct=54.4`, `KNAP-3G`.

## 7. L-LA, Sensitivity & Ablation (`part="ablation"`, `part="sensitivity"`)

1. **L-LA (`ADAPTIVE.md` §3):** `c_M/U'<=5.0e-7` (`2^{28}` `min_ncols_28=92`, `max N_sw_U<=2.4140e-6`, `max k5_exp<=9.199`, `max tab_r<=0.7191`, `max avg_w<=14.50`); `M_gram` (`0` drops) strictly bounds LA for all `0<=c_M<=5.0e-7 U'`.
2. **Sensitivity:** `plain_dickman_rho` `76.535912`, `conservative_lat_b2_plus10` `77.322926`, `conservative_srt_030_cap` `76.639184`, `flat_shared_arena_ref` `76.696685`, `de_bruijn_tighter_cap` `76.637810`; `dag_survivors x2` `76.641146`; `boot_charge=4` `76.755548`, `boot_survivors x4` `76.714691`.
3. **Ablation (`25` switches):** `shipped_all_on` `76.638094728` (`<=declared`), `v70_all_off` `77.305751557`, `PJ719_off` `76.653136562`, `CANON_off` `76.675629937`, `v69_exc_off` `77.834786379`, `v69_all_off` `77.876618903`, `CT544_off` `79.390182611`, `v68_all_off` `78.685877409`, `BOOT_3G_off` `76.977728508`, `v65_off` `79.005827313`, `SM_CRT_off` `76.651278684` (`each_switch_lowers_the_claim_from_all_on=True`).

## 8. PT: Patch-Stencil Tables for Lattice Band 2 (Levels 2..0)

For every B2 orbit (`[2^{42},2^{62}]`), `kernels_pt.s` replaces levels `2..0` with per-orbit E3 candidate lists and shared row arrays, gated by `pt_cert` and `orbit_check`:
- **Integer Enumeration:** `T=round(1764*404.00^2*196608)` (`R_a=404.00<=404.82`), `MU[j][k]=(lam[j][k]<<32)//d[k+1]`, `EK[k]=min(2^{64}-1,(d[k+1]<<64)//(d[k]T))`, `GW[k]=ceil(2^{38}d[k]T/d[k+1])`, `CV[k]=isqrt(ceil(d[k]T/d[k+1]))+1+sum_{j>k}ceil(CV[j]/2)`, `K_k=1+sum_{j>k}CV[j]`, `en_k(D)=(((max(D-K_k,0)>>13)^2 EK[k])>>64)`, `Lam(M)=isqrt(M<<52)+1`; `node_L2` (`26`), mod-3 wheel `BAD(v mod 3)`.
- **Completeness & Ellipsoid-DP (`KERNELS.md` §5):** C1–C3 + IH (`fd_bounds.py` at `Lg=62, R_a>=390`: `lemma_e min=+5.334>0`, `exact_nodes_per_orbit_max=17,849`, `exact_level_work_ir=162,651,294<=2^{27.30}=C_LAT_EXC`) guarantee zero missed points and `Q<=T(1+eps)` vs `G=0.50%` (`EPS_OR_MAX=50/10000==DELTA`).
- **Current-Geometry `EMIT8` Amortization & Fallback:** `e8_orbit_flush_ir(p,r)` amortizes `N_SC` scans over `I=2^{88.90}/p` (`e8_denom_le_current_pop_ok=True`; `D(I)>0.98` -> `EMIT9`). At `p_lat=42, lx2=62, R_a=404, R_A_MAX=435`, `0/4,096` fail `0.50%` (max `0.402%`); stress `0.384%` (`O=192`) gives `5/4,096` (`0.03979<=0.040=PT_FB_EXC`), `c_lat_use=5.999+0.040=6.039`/leaf; HT `1.00882<=1.010`, `1.02626<=1.030`, `0.00564<=0.006`, max 16-seed bound `5.9981<=5.999=C_LAT_LEAF`; `PT_BUILD_IR=2^{30.59}>=2^{30.585}`, `PT_CERT_IR=131,072`, `PT_GLOBAL_IR=2^{40}`, `lat_lll<=0.1936`, `E_0<=2^{62.8571}` B.

## 9. REPLAN (1-Bit 250-Node `plan59`), `R=72` `Ct=54.4` Bottom Nodes & `KNAP-3G`

`c6_data.b85` holds exact dense `cells[2..117]` and 1-bit DP `plan59` (`248` rows tiling `[59,175]` + `[175,215]` witness bins, `cells_exact_ok=True`) + `2` `(54.4,59.0)` bottom nodes (`R=72`, `250` nodes, `p0_floor=0.001`, `bot_mu>=(1996.05,1840.10)`, `bot_p0<=(0.001001,0.001086)`), verbatim 9-op `seg_desc_sieve_hit` (`SIEVE_HIT=10.26=9+1.26`), 3-gate boot (`boot=[174,86,13,1], ea=[3,1300]`, Gate-1.5 `<=2^{1060}` above `2^{98.53125}`, Gate-2 `<=2^{610}` above `2^{129.6771}`), and exact `KNAP-3G`: `mu_min>=502.76`, `Phi_tree<=0.533397`, `E[runs/log]<=2.143149`, **`two_logs<=76.675498689`**.
