# bn254-pairing-inversion (v77): Adaptive Local-Slab Descent Sieve (`_desc_sieve_hit_local`, `SIEVE_HIT=7.60`) on `v75` (`<= 2^76.176330960` u)

Track `bn254-pairing-inversion`. Input: `z` uniform in `G_T` (`g=e(P_0,Q_0)`, prime order `r`); recover `x in [0,r-1]` with `g^x=z` via (6,2) STNFS and output `(P_0,[x]Q_0)` (`<=5,422,256` Ir `<< 2^{11.761903}` u in `output`, verified via optimal Ate `<=40,297,005` Ir `< 2^{11.000001}` u in `verify`, `KERNELS.md` §3). Unit: `C=20,000` scalar AArch64 integer instructions (`-march=armv8.7-a+ls64 -mgeneral-regs-only`, `simd=0`); disclosed `1`-Ir scalar atomics: `FEAT_LSE` `STADDB`/`LDADD` & `FEAT_LS64` `LD64B`/`ST64B` (`64`B atomic across 8 GPRs `Xt..Xt+7`, even `t<=22`, `Xn not in Xt..Xt+7`, `Xn%64==0`, Normal Non-Cacheable; `1` Ir is an explicit exploratory-v1 ISA assumption). No SIMD/DC ZVA/fp64/TABM/C/routers/`x18`; all movement charged (`STORAGE.md` §2); `p_num=0`. Self-contained (`proof/RANK-BRIDGE/STORAGE/KERNELS/ADAPTIVE.md` + `audit_bn_cm.py`: `44/44` default + 12 parts). Base: `bn254-c6-v75` (`911369ea`, `76.257950567`, `-0.0816` b); ref: `bn254-gt-dlp` (`e011176f`). No prior verdict is a premise.

## 1. Tower, Exact Algebra, `{2,3,7,19}` Passive Jensen & CRT Schirokauer Maps

BN254: `u=4965661367192848881`, `p=36u^4+36u^3+24u^2+6u+1` (254b), `r=36u^4+36u^3+18u^2+6u+1` (254b, `6|r-1`, `ord_r(p)=12`, `gcd(r,p^6-1)=1`). Totally complex `C_6` tower `K_h=Q[y]/(h(y))` (`h(y)=y^6-2y^5+y^4+2y^3-4y+3`, `w=-y^5+y^4-y^2-2y`, `norm_w=216`, `sigma(w)==w`, `tau=Frob^{10}`; maximal order `O_h` has integral basis `ZK_NUM/3`, `disc(O_h)=-184,832`, certified via Dedekind's criterion). `MONIC_M1`: `f_{M1}(x)=x^8+(8+5w)x^6+(30+6w)x^4+(-4-7w)x^2+(-5-2w)` (`CONTENT_BITS=0.0`, `norm_f_lead=1`, `norm_f_const=729`, `r_2=24`, `epsilon_f=r^2-1`) and `g_{M1}(a,b)=((u+1)w+2)a^2+b^2` (`r_2=6`, `epsilon_g=r-1`). Writing `A:=(u+1)w+2 in O_h`, the affine root `eta=a/b` of `g_{M1}(X,1)=A X^2+1=0` satisfies `eta^2=-1/A`, the exact quadratic generator implemented in `boot_dp.ctx`, `model_bn254_v6.py`, and `verify_tower_algebra_and_crt` (preserving norms, ideal-primitivity, `O_h^*` action, and Schirokauer maps identically). Verified live in `verify_tower_algebra_and_crt`, `verify_exhaustive_fd` (`min_lo=+0.449890`, `eps_G_hi=2.588e-5`, `max_order_dedekind_ok=True`, `unit_index1_proved=True`), and `stor_bound.py`.
- **`{2,3,7,19}` Passive Jensen (`get_exact_23_classes`, `ET()`):** `h` splits over `F_7` into 3 quadratics (`q_0=49`, `r_f=4, r_g=2, shared=0`) and over `F_19` has `P_19=(19,y-13)` (`e=3, q_0=19, r_f=4, r_g=2, shared=0`). Exact `Fraction` convolution -> `2,979` classes (`trunc_f_bits=8.00153<=8.03358=ex_f_bits`, `trunc_g_bits=5.37781<=5.41069=ex_g_bits`; exact means added back to `AU`, zero double-counting, `ET() ok=True`).
- **CRT Deg-2/1 Schirokauer Map (`verify_crt_sm_r2`):** Hensel-lifting the 6 roots of `h mod r^2` splits `O_{K_f}/r^2` into `24` monic quadratics (`epsilon_f=r^2-1`, 508b) and `O_{K_g}/r^2` into `12` linears (`epsilon_g=r-1`, 254b), `iso_errs=hom_errs=0`; `DESC.Bv(508)[0]=1,685` Ir -> **`sm<=2^{65.538607633}` u**.

## 2. Stage-1 & Stage-2: C47 Sieve, `F0_67`, `C_SCAN_ZERO=0.375` & `canon`

- `E_{12,trunc} cap JointVor` on 2M-active HNF `MONIC_M1` pool (`log2_V<=88.330808<=92.60`, `B_f=B_g=2^{63.5}`, `P_min=19`, `sl=88`, `U'=2^{56.488986}`, `exc=0.0394`, `R_a=389.44`, `R_{b,GA}=517.24`, `sup|N_f|<=395.69<448`, `sup|N_g|<=470.62<512`). Constant `b_init(a)` (`EV`, `eb=0.020`): `u8_thr_max=127`, `u8_init_min=1`, `u8_max_val=170`, `wp_errs=0`.
- **Two-tier C47 sieve (`N_sc=24,830,205,366,346`, `N_L=2^{27}`, `P_B1_SPLIT=32, P_cut=36, P_lat=41`; `KERNELS.md` §1, `STORAGE.md`):**
  1. **Band-1 `[2^{19},2^{41})` (`rep_lo<=1.0518`, `occ_sb=hi_ap=0`):** Disjoint VA, `256x b1_apply` (`1.251`), `lists_node_max<=2^{59.7451}` B, `C_LIST_B1=6.33` -> **`lists<=2^{71.794674985}` u**.
  2. **All-64-Shell `EMIT8`+`EMIT9` Band-2 `[2^{41},2^{63.5}]` (`lat_b2<=4.2394`, `lat_lll<=0.8345`, `C_LAT_LEAF=6.318`):** `128 KiB`/shell (`E_0<=2^{62.5986}` B), deterministic shell-free flush (§8; `e8_denom_le_current_pop_ok=True`), verbatim Bareiss LLL (`C_LAT_LLL=2^{30.63}`), ellipsoid-DP `C_LAT_EXC=2^{27.30}`, 4,096-orbit `ht_pool.b85` (`0` errs/16 seeds, max bound `6.3158<=6.318`, `0/4,096` at `0.50%`, `PT_FB_EXC=0.064`, `PT_BUILD_IR=2^{30.50}`).
- **Scan, Stage-B (`F0_67_ON`) & `canon`:** `C_SCAN_ZERO=0.375` -> `scan_zero<=0.2234`; `g`-SRT `L_g=8` (`35,087<=35,100`) & 6/7-limb `f`-SRT `L_f=51` (`F0_67_ON`, `CW+CW6` in `misc`) -> `cof<=0.6641`, total `<=7.0129<=7.05` Ir/cell -> **`collection<=2^{76.853102683}` u**; **`canon<=2^{50.097580044}` u**.

## 3. Stage-3 Filtering (H3) & 32-Vec `LD64B` Cauchy-Binet Gram BW LA (`_seg_mont4_cios`)

Zero-skip 9-scale `2^{20}..2^{28}` `W=14` `H3` ladder at `(63.5,63.5), exc=0.0394, TEXC_REL=2.0e-6` (**50/50** zero-loss, `min_ncols_all50=3`, `min_ncols_28=83>=50`, `max rel_fit_err=0.0944<0.15`, `max N_sw_U_28<=2.3917e-6<3.5e-6`, `max k5_exp_28<=9.1249<11.20`, `tab_r<=0.7759<1.00`, peel `exc_crit=0.037349<0.0394`, `h=0.998490`) feeds **unmodified** `M` (`0` drops) to `M_gram=M_prod^T D_alpha M_prod` (`RANK-BRIDGE.md` §1; `_seg_mont4_cios=162<=167=LA_MONT4_IR`, 24/24 tests, `verify_live_trim_pair(901)` asserts `N_sw>ncols` on `11x10` & `18x11`): `bw=(384,32)`, `C_UNIT_5=5.87`, `c_tail_z6=364` -> **`gen<=2^{64.523011537}`**, **`la<=2^{70.150625027}`**, `mem_1own<=2^{59.4014}` B, **`split<=2^{69.721437227}`**.

## 4. Pure k=1 Boole + Wald Boot, Adaptive Local-Slab Descent Sieve (`7.60`) & `G===1.0`

248-row 1-bit DP `plan59` over `cells[2..117]` + `2` `(54.4,59.0)` `R=72` bottom nodes (`250` nodes, `p0_floor=0.001`, `mu_min>=504.59>=500`, `p0_max<=0.003948<=0.005`), `_desc_bound_q2_line8` (`4.5+30.0/(0.70*sqrt(R))`, `60/60` tests, `theta_3^{12}/theta_3^{11}>=0.70958>=0.70`), verbatim Bareiss LLL (`PAIR_SETUP=20.3M, FIX_LLL=402B`, zero basis changes, zero statistical fallbacks), 3-gate ECM (`88.9479/1090, 130.875/620`), `boot=[174,87,13,1], ea=[2,1340]`, `KNAP-3G`, `G_HI_ONE_ON=True` (`G===1.0` on `[54.4,59.0]` + live `verify_h5c_omitted_incidence()`), and **Two-Tier Adaptive Local-Slab Descent Sieve (`fd_bounds.py::verify_v77_local_slab_sieve`, `KERNELS.md` §4, zero new premises):**
- Partition each ball `B_{12}(R)` (`R<=104`) into disjoint adaptive `(k_fix,m_s)` local slabs (`k_fix=0` for `R<=40`; `k_fix in {1,2,3}` for `42<=R<=104`). Exact `theta_3^d` counts prove per-slab RAM `<=2^{63.500}` B `<2^{64}` B and total machine RAM `<=2^{79.824}` B `<<2^{93.2984}` B.
- Tier-1 primes `p<=2^{42}` run live-emulated counted loops `_desc_sieve_hit_local` (`7` ops/hit incl. `adds`+`b.ne`, `staddb w1,[x8]`, `0` apply, `0` errs across 18 tests `k=1..32`, worst-case `<=7.00` Ir/hit for EVERY line length `k>=1`) and `_desc_sieve_hit_local_b` (`5` ops/hit for `da=0`); live miniature 4D ball (`3,121` cells, 8 prime ideals, 11 slabs) confirms **0 mismatches** vs global sieve.
- Exact prime sum `[2^8,2^{16}]` + Rosser-Schoenfeld (1962) Thm 5 certifies `frac59_lo>=0.82837` (`frac544_lo>=0.86365`); worst-case per-(prime,slab) Babai shift (`2,000` Ir) across all `R in plan59` is `<=0.02393` Ir/hit. With unchanged Tier-2 (`p>2^{42}`, `9+1.26=10.26`), **`0.82837*7.0+0.17163*10.26+0.02393=7.58346<=7.60=SIEVE_HIT`** -> **`two_logs<=2^{75.994075932}` u** (`two_dag<=75.648581`, `Phi_tree<=0.514191`, `E[runs/log]<=2.058420`, `boot_prob>=8.8517e-15`, `p_descent_fail=0.0`).

## 5. Itemized 16-Row Ledger, FIX-U & Exact Rational Gate

|Row|Comp.|Decl.|Row|Comp.|Decl.|
|---|---:|---:|---|---:|---:|
|collection|76.853102682|76.853102683|misc|68.644420809|68.644420810|
|chi_setup|65.712288000|65.712288000|fb|67.480125643|67.480125643|
|la|70.150625026|70.150625027|split|69.721437227|69.721437227|
|gen|64.523011536|64.523011537|gtree|61.289868276|61.289868277|
|lists|71.794674984|71.794674985|cert|50.000001000|50.000001000|
|two_logs|75.994075931|75.994075932|verify|11.000001000|11.000001000|
|canon|50.097580044|50.097580044|wrapper|53.712288000|53.712288000|
|sm|65.538607633|65.538607633|output|11.761902223|11.761902224|
|exp_run|77.534782044|77.534782045|E[W] claim|76.176330959|76.176330960|

FIX-U: CB+SZ `<=1.37057e-8` + split `<=1.875e-13` + meter `t_run=2^{112}` `<=4.462e-11` + MR `<=1.735e-18` + group/SM `<=2.125e-62` + storage/descent/num `0` `=>` `success>=0.99999998>=0.999998`. `K=7,194,244,577,235,879,602` (`K/2^{64}*0.999998>=0.39`, `(K-1)/2^{64}*0.999998<0.39`); **`E[W]<=1+(K/2^{64})*2^{77.534782045}<=2^{76.176330960}` units**.

## 6. Declared Exploratory Heuristics

- **H1/H2:** `rho_dB` + coprime-to-6 Murphy alpha (`-0.995/-0.946`, `+0.08` pad), 2,979-class `{2,3,7,19}` CRT (`ET()`), `ExactScore2D`, uniform `E_{12,trunc} cap JointVor` (`SE=0.001234`), 4,096-sample MC sector bounds, 12D Lattice B2 HT (`C_LAT_LEAF=6.318`), Chebotarev caps `0.30/0.08/0.16/0.20`.
- **H3/H3-left:** Zero-skip 9-scale `2^{20}..2^{28}` `(63.5,63.5), exc=0.0394, W=14, TEXC_REL=2.0e-6` 4-cap envelope `3.5e-6/3.5e-6/11.20/1.00` (50/50 zero-loss) & `c_M/U'<=5.0e-7`. Gram squaring is unconditional.
- **H-SM/H-R/H-X (`RANK-BRIDGE.md` §1):** Trivial `chi`-isotypic `Cl[r]` & full ranks `4,1`; `H-R` on unmodified `A_rect`; Coppersmith BW `H-X` on `M_gram`.
- **H5/H5-W/H5-C/H-ECM/H-SEP/H-EB0..3G (`ADAPTIVE.md` §§1–2):** `p0_floor=0.001`, `2.0*psurv512_hi` (`H5-W`), `G===1.0` unconditionally on `[54.4,59.0]` (`H5-C`, benchmarked live in `verify_h5c_omitted_incidence()`), 1-rung T2 ECM (`SEPARATION>=0.60`), 3-gate boot (`88.9479/1090`, `130.875/620`).
- **H-PT (§8):** `kernels_pt.s` realizes §8; `PT_ROWS<=1.011`, `PT_CANDS<=1.032`, `PT_EXTRA<=0.0065`, `PT_FB_EXC=0.064`, `PT_BUILD_IR=2^{30.50}`. Adaptive local-slab descent sieve (`_desc_sieve_hit_local`/`_b`, `SIEVE_HIT=7.60`), `_desc_bound_q2_line8`, `_seg_mont4_cios`, `F0_67_ON`, `C_SCAN_ZERO=0.375`, `G===1.0`, deterministic `EMIT8` flush (§8), `{2,3,7,19}` PJ, `canon`, `R_A_MAX=410`, `NTT2`, `C_LAT_EXC=2^{27.30}`, Bareiss LLL, Gram BW, CRT SM, `Ct=54.4`, `KNAP-3G` add zero new premises.

## 7. Sensitivity & Ablation (`part="sensitivity"`, `part="ablation"`)

- **Sensitivity:** `plain_dickman_rho` `76.079329`, `lat_b2+10` `76.845835`, `srt_030` `76.177821`, `flat_arena` `76.225754`, `dB_tighter` `76.173634`, `dag_surv x2` `76.200551`, `boot_charge4` `76.278083`, `boot_surv x4` `76.288253`.
- **Ablation (`30` switches, all raise claim):** `shipped_all_on` `76.176330959`, `LOCAL_SLAB_off` `76.257950566`, `v75_all_off` `76.413082371`, `BOUND_CELL_Q2_off` `76.290237038`, `LA_MONT4_off` `76.177120686`, `F0_67_off` `76.178977410`, `v75_exc394_off` `76.225484856`, `v73_all_off` `77.279450863`, `PJ719_off` `76.188101660`, `CANON_off` `76.217259897`, `CT544_off` `79.005455323`, `BOOT_3G_off` `76.995471989`, `SM_CRT_off` `76.211949708`.

## 8. PT & Deterministic Shell-Free `EMIT8` Flush Accounting (Lattice Band 2)

- **Enumeration & Ellipsoid-DP (`KERNELS.md` §5):** `T=round(1764*389.00^2*196608)` (`R_a=389.00<=389.44`), C1–C3 + IH (`lemma_e min=+1.961>0`, `C_LAT_EXC=2^{27.30}`) guarantee zero missed points & `Q<=T(1+eps)` vs `G=0.50%`.
- **Deterministic Shell-Free `EMIT8` Flush Accounting:** For any orbit `O` (`p in [2^{41},2^{63.5}]`) and uniform trigger `G in {120,248,504,1016,2040,4088}` across all 64 shells, `m_gs_ell_dp` certifies `K_s(O)=3*m_gs_ell_dp(s)` and `T_s(O,G)=floor((F_s-G+1)/K_s(O))>=1` (`F_s=16,375`). For **any** `N_emit(O,s)>=0`, `C_flush(O)<=J_fix(O,G)+(98.0/G)*N_emit(O)`; `D(O):=p*J_fix(O,G)/V_lo+98.0/G` (`V_lo=2^{88.25}<V_reg<V_{E_{12,trunc}}`; `D(O)>0.98` -> `EMIT9`) cancels `1/p` with `p` identically (`e8_denom_le_current_pop_ok=True`).
- **Calibration:** `0/4,096` fail `0.50%` (max `0.430%`); stress `0.414%` -> `10/4,096` (`0.06325<=0.064=PT_FB_EXC`); max 16-seed `k_live=4` bound `6.3158<=6.318=C_LAT_LEAF` (`0` replay errs/16 seeds); `PT_BUILD_IR=2^{30.50}`, `C_LAT_LLL=2^{30.63}`, `E_0<=2^{62.5986}` B.

## 9. REPLAN, `R=72` `Ct=54.4` Bottom Nodes & `KNAP-3G`

`c6_data.b85`: exact dense `cells[2..117]`, 248-row 1-bit `plan59` + `2` `(54.4,59.0)` `R=72` bottom nodes (`250` nodes, `bot_mu>=(1999.30,1843.39)`, `bot_p0<=(0.001001,0.001084)`), `_desc_bound_q2_line8`, `G===1.0` on `[54.4,59.0]`, two-tier adaptive local-slab sieve (`SIEVE_HIT=7.60`), 3-gate boot (`[174,87,13,1]`, `ea=[2,1340]`, `88.9479/1090`, `130.875/620`), exact `KNAP-3G` -> `Phi_tree<=0.514191`, `E[runs/log]<=2.058420`, **`two_logs<=75.994075932`**.

`audit_bn_cm.py`: `44/44` default + 12 parts PASS; `clang -arch arm64 -march=armv8.7-a+ls64` `0/0`.
