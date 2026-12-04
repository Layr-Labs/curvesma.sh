# bn254-pairing-inversion (v73): `(63.5,63.5)` `exc=0.041` `W=14`, Deterministic `EMIT8` Flush, `R_A_MAX=415` / `R_a=391` PT/HT & 1-Bit 3-Gate Descent (`<= 2^76.406448932` u)

Track `bn254-pairing-inversion`. Input: `z` uniform in `G_T` (`g=e(P_0,Q_0)`, prime order `r`); recover `x in [0,r-1]` with `g^x=z` via (6,2) STNFS and output `(P_0,[x]Q_0)` (`<=5,422,256` Ir `<< 2^{11.761903}` u in `output`, verified via optimal Ate `<=40,297,005` Ir `< 2^{11.000001}` u in `verify`, `KERNELS.md` §3). Unit: `C=20,000` scalar AArch64 integer instructions (`-march=armv8.7-a+ls64 -mgeneral-regs-only`, `simd=0`); disclosed `1`-Ir scalar atomics: `FEAT_LSE` `STADDB`/`LDADD` & `FEAT_LS64` `LD64B`/`ST64B` (`64`B atomic across 8 GPRs `Xt..Xt+7`, even `t<=22`, `Xn not in Xt..Xt+7`, `Xn%64==0`, Normal Non-Cacheable; `1` Ir is an explicit exploratory-v1 ISA assumption). No NEON/SVE, DC ZVA, fp64, TABM, external C, routers, or `x18`; every cross-node byte/flush charged (`STORAGE.md` §2); `p_num=0`. Self-contained across `proof.md`, `RANK-BRIDGE.md`, `STORAGE.md`, `KERNELS.md`, `ADAPTIVE.md` & pure-stdlib `audit_bn_cm.py` (`41/41` default + 12 extra parts). Direct base: `bn254-c6-v69` (`e36b5fd5`, `77.401879865`, `-0.995430933` b); cross-track ref: `bn254-gt-dlp` (`e011176f`, `77.649275888`). No prior verdict/status/score is a premise.

## 1. Tower, Exact Algebra, `{2,3,7,19}` Passive Jensen & CRT Schirokauer Maps

BN254: `u=4965661367192848881`, `p=36u^4+36u^3+24u^2+6u+1` (254b), `r=36u^4+36u^3+18u^2+6u+1` (254b, `6|r-1`, `ord_r(p)=12`, `gcd(r,p^6-1)=1`). Totally complex `C_6` tower `K_h=Q[y]/(h(y))` (`h(y)=y^6-2y^5+y^4+2y^3-4y+3`, `w=-y^5+y^4-y^2-2y`, `norm_w=216`, `sigma(w)==w`, `tau=Frob^{10}`; maximal order `O_h` has integral basis `ZK_NUM/3`, `disc(O_h)=-184,832`, certified via Dedekind's criterion). `MONIC_M1`: `f_{M1}(x)=x^8+(8+5w)x^6+(30+6w)x^4+(-4-7w)x^2+(-5-2w)` (`CONTENT_BITS=0.0`, `norm_f_lead=1`, `norm_f_const=729`, `r_2=24`, `epsilon_f=r^2-1`) and `g_{M1}(a,b)=((u+1)w+2)a^2+b^2` (`r_2=6`, `epsilon_g=r-1`). Writing `A:=(u+1)w+2 in O_h`, the affine root `eta=a/b` of `g_{M1}(X,1)=A X^2+1=0` satisfies `eta^2=-1/A`, the exact quadratic generator implemented in `boot_dp.ctx`, `model_bn254_v6.py`, and `verify_tower_algebra_and_crt` (preserving norms, ideal-primitivity, `O_h^*` action, and Schirokauer maps identically). Verified live in `verify_tower_algebra_and_crt`, `verify_exhaustive_fd` (`min_lo=+0.449890`, `eps_G_hi=2.588e-5`, `max_order_dedekind_ok=True`, `unit_index1_proved=True`), and `stor_bound.py`.
- **`{2,3,7,19}` Passive Jensen (`get_exact_23_classes`, `ET()`):** `h` splits over `F_7` into 3 quadratics (`q_0=49`, `r_f=4, r_g=2, shared=0`) and over `F_19` has `P_19=(19,y-13)` (`e=3, q_0=19, r_f=4, r_g=2, shared=0`). Exact `Fraction` convolution -> `2,979` classes (`trunc_f_bits=8.00153<=8.03358=ex_f_bits`, `trunc_g_bits=5.37781<=5.41069=ex_g_bits`; exact means added back to `AU`, zero double-counting, `ET() ok=True`).
- **CRT Deg-2/1 Schirokauer Map (`verify_crt_sm_r2`):** Hensel-lifting the 6 roots of `h mod r^2` splits `O_{K_f}/r^2` into `24` monic quadratics (`epsilon_f=r^2-1`, 508b) and `O_{K_g}/r^2` into `12` linears (`epsilon_g=r-1`, 254b), `iso_errs=hom_errs=0`; `DESC.Bv(508)[0]=1,685` Ir -> **`sm<=2^{65.596036665}` u**.

## 2. Stage-1 & Stage-2: C47 Sieve, Constant `b_init(a)`, `canon` & Stage-B

- `E_{12,trunc} cap JointVor` on 2,000,000-active HNF `MONIC_M1` pool (`log2_V<=88.417979<=92.60`, `B_f=B_g=2^{63.5}`, `P_min=19`, `sl=88`, `U'=2^{56.488986}`, target `0.041*U'`, `+0.005` b `>4.05*SE`, `R_a=391.41`, `R_{b,GA}=519.85`, `V_b<=2^{47.9887}`, `N_a<=2^{43.9471}`, `N_5<=2^{36.4478}`, `sup|N_f|<=396.03<448`, `sup|N_g|<=470.71<512`).
- **Constant `b_init(a)` (`EV`):** On `E_a(0.855)` (`R_a<=415`), `|log2 N_g(a,b)-log2 N_g(a,0)|<0.004` b (`eb=0.020`), certifying `rg_468=0.994050`, `sf_468=1.0864e-6` (`u8_thr_max=127<=128`, `u8_init_min=1>=0`, `u8_max_val=170<=255`, `wp_errs=0`).
- **Two-tier C47 sieve (`N_sc=26,676,192,731,343`, `N_L=2^{27}`, `P_B1_SPLIT=32, P_cut=37, P_lat=41, P_top=63.5`; `KERNELS.md` §1, `STORAGE.md`):**
  1. **Band-1 `[2^{19},2^{41})` (`rep_lo<=1.0371<=1.15`, `occ_sb=hi_ap=0`):** Disjoint VA, `256x b1_apply` (`1.251`), `9,268,161<=2^{27}` shards, `lists_node_max<=2^{60.1589}` B, `C_LIST_B1=6.33` -> **`lists<=2^{72.040266768}` u**.
  2. **All-64-Shell `EMIT8`+`EMIT9` Band-2 `[2^{41},2^{63.5}]` (`lat_b2<=4.2161<=4.25`, `lat_lll<=0.7905<=0.85`, `C_LAT_LEAF=6.298`):** `128 KiB`/shell (`E_0<=2^{62.6479}` B), deterministic shell-free flush accounting (§8; `e8_denom_le_current_pop_ok=True`), `3/4->24/25` Bareiss LLL (`C_LAT_LLL=2^{30.63}`), ellipsoid-DP `C_LAT_EXC=2^{27.30}` (`R_a>=385`), fresh 4,096-orbit `ht_pool.b85` at `p_lat=41, lx2=63.5, R_a=391<=391.41` (`0` replay errs/16 seeds, max bound `6.2975<=6.298`, `0/4,096` fallbacks at `0.50%`, `PT_FB_EXC=0.049>=0.04806`, `PT_ROWS=1.011`, `PT_CANDS=1.032`, `PT_EXTRA=0.0065`, `PT_BUILD_IR=2^{30.52}`).
- **Scan, Stage-B & `canon`:** `scan_zero<=0.2244<=0.23`, `g`-SRT `L_g=8` (`35,087<=35,100`) & `f`-SRT `L_f=51` (`2^{53}/2^{55}/2^{56}` NTTs + `NTT2`) -> `cof<=0.6808<=0.78`, total `<=6.9488<=7.00` Ir/cell -> **`collection<=2^{76.927012424}` u**; operation-counted `canon` (`6,000` Ir/rel + `200` Ir/point) -> **`canon<=2^{50.154976207}` u**.

## 3. Stage-3 Filtering (H3) & 32-Vec `LD64B` Cauchy-Binet Gram BW LA

9-scale `2^{20}..2^{28}` `W=14` `H3` ladder at `(63.5,63.5), exc=0.041, TEXC_REL=2.0e-6` (`nf=365.52, ng=459.98`, **50/50** zero-loss consecutive seeds, `min_ncols_28=83>=50`, `max rel_fit_err=0.1249<0.15`, `max N_sw_U_28<=2.3470e-6<3.5e-6`, `max k5_exp_28<=9.3149<11.20`, 50-run max `tab_r=0.7459<1.00`, peel `surplus_u>=2.330e-5`, `exc_crit=0.037369<0.041`, `h=0.998423`) feeds **unmodified** `M` (`0` drops, `N_M<=3.5e-6 U'`, `c_M<=5.0e-7 U'`, `W<=20.5`) to `M_gram=M_prod^T D_alpha M_prod` (`RANK-BRIDGE.md` §1; `MONT5=286`, `verify_live_trim_pair(901)` checks `N_sw>ncols` on `11x10` & `18x11`): `bw=(384,32)`, `C_UNIT_5=5.87`, `c_tail_z6=364` -> **`gen<=2^{64.523011537}`**, **`la<=2^{70.276896344}`**, `mem_1own<=2^{59.4014}` B, **`split<=2^{69.795044646}`**.

## 4. Pure k=1 Boole + Wald Boot & 1-Bit 250-Node `plan59`

248-row 1-bit DP `plan59` over `cells[2..117]` + `2` `(54.4,59.0)` `R=72` bottom nodes (`250` nodes, `p0_floor=0.001`, `mu_min>=504.59>=500`, `p0_max<=0.003948<=0.005`), all 6 `DESCBK` proved (`ADAPTIVE.md` §5: `SIEVE_HIT=10.26`, `PAIR_SETUP=20.3M`, `FIX_LLL=402B`), 3-gate 1-rung T2 ECM (`b_mid1=88.9479/1090`, `b_mid2=130.875/620`), DF boot root (`<=2^{58.9246}` B retained, peak `<=2^{61.9246}` B), `boot=[174,87,13,1], ea=[2,1340]`, exact `KNAP-3G` (§9) -> **`two_logs<=2^{76.474420507}` u** (`two_dag<=76.237193`, `two_boot_exp<=73.753014`, `Phi_tree<=0.510902`, `E[runs/log]<=2.044579`, `boot_prob>=8.8517e-15`, `p_descent_fail=0.0`).

## 5. Itemized 16-Row Ledger, FIX-U & Exact Rational Gate

|Row|Comp.|Decl.|Row|Comp.|Decl.|
|---|---:|---:|---|---:|---:|
|collection|76.927012423|76.927012424|misc|68.713042273|68.713042274|
|chi_setup|65.712288000|65.712288000|fb|67.480125643|67.480125643|
|la|70.276896344|70.276896344|split|69.795044646|69.795044646|
|gen|64.523011536|64.523011537|gtree|61.289868276|61.289868277|
|lists|72.040266768|72.040266768|cert|50.000001000|50.000001000|
|two_logs|76.474420507|76.474420507|verify|11.000001000|11.000001000|
|canon|50.154976206|50.154976207|wrapper|53.712288000|53.712288000|
|sm|65.596036664|65.596036665|output|11.761902223|11.761902224|
|exp_run|77.764900016|77.764900017|E[W] claim|76.406448931|76.406448932|

FIX-U: CB+SZ `<=1.37057e-8` + split `<=1.973e-13` + meter `t_run=2^{112}` `<=4.946e-11` + MR `<=1.735e-18` + group/SM `<=2.111e-62` + storage/descent/num `0` `=>` `success>=0.99999998>=0.999999`. `K=7,194,244,577,235,879,602` (`K/2^{64}*0.999999>=0.39`, `(K-1)/2^{64}*0.999999<0.39`); **`E[W]<=1+(K/2^{64})*2^{77.764900017}<=2^{76.406448932}` units**.

## 6. Declared Exploratory Heuristics

- **H1/H2:** `rho_dB` + coprime-to-6 Murphy alpha (`-0.995/-0.946`, `+0.08` pad), 2,979-class `{2,3,7,19}` CRT (`ET()`), `ExactScore2D`, uniform `E_{12,trunc} cap JointVor` (`SE=0.001229`), 4,096-sample MC sector bounds, 12D Lattice B2 HT (`C_LAT_LEAF=6.298`), Chebotarev caps `0.30/0.08/0.16/0.20`.
- **H3/H3-left:** 9-scale `2^{20}..2^{28}` `(63.5,63.5), exc=0.041, W=14, TEXC_REL=2.0e-6` 4-cap envelope `3.5e-6/3.5e-6/11.20/1.00` (50/50 zero-loss) & `c_M/U'<=5.0e-7`. Gram squaring is unconditional.
- **H-SM/H-R/H-X (`RANK-BRIDGE.md` §1):** Trivial `chi`-isotypic `Cl[r]` & full ranks `4,1`; `H-R` on unmodified `A_rect`; Coppersmith BW `H-X` on `M_gram`.
- **H5/H5-W/H5-C/H-ECM/H-SEP/H-EB0..3G (`ADAPTIVE.md` §§1–2):** `p0_floor=0.001`, `2.0*psurv512_hi` (`H5-W`), conditional omitted-factor child-incidence Dickman ratio (`H5-C`), 1-rung T2 ECM (`SEPARATION>=0.60`), 3-gate boot (`88.9479/1090`, `130.875/620`).
- **H-PT (§8):** `kernels_pt.s` realizes §8; `PT_ROWS<=1.011`, `PT_CANDS<=1.032`, `PT_EXTRA<=0.0065`, `PT_FB_EXC=0.049`, `PT_BUILD_IR=2^{30.52}`. Deterministic `EMIT8` flush (§8), `{2,3,7,19}` PJ, `canon`, `R_A_MAX=415`, `NTT2`, `C_LAT_EXC=2^{27.30}`, Bareiss LLL, Gram BW, CRT SM, `Ct=54.4`, `KNAP-3G` add zero new premises.

## 7. Sensitivity & Ablation (`part="sensitivity"`, `part="ablation"`)

- **Sensitivity:** `plain_dickman_rho` `76.319075`, `lat_b2+10` `77.024518`, `srt_030` `76.407795`, `flat_arena` `76.450324`, `dB_tighter` `76.403903`, `dag_surv x2` `76.423560`, `boot_charge4` `76.493074`, `boot_surv x4` `76.501781`.
- **Ablation (`25` switches, all raise claim):** `shipped_all_on` `76.406448931`, `v73_all_off` `77.264102837`, `PJ719_off` `76.417033830`, `CANON_off` `76.442475240`, `v69_exc_off` `77.807366714`, `CT544_off` `79.035614588`, `HIT_off` `76.649869763`, `BOOT_3G_off` `77.171870657`, `SM_CRT_off` `76.438093170`.

## 8. PT & Deterministic Shell-Free `EMIT8` Flush Accounting (Lattice Band 2)

- **Enumeration & Ellipsoid-DP (`KERNELS.md` §5):** `T=round(1764*391.00^2*196608)` (`R_a=391.00<=391.41`), C1–C3 + IH (`fd_bounds.py` at `Lg=63.5, R_a>=385.0`: `lemma_e min=+1.961>0`, `C_LAT_EXC=2^{27.30}`) guarantee zero missed points & `Q<=T(1+eps)` vs `G=0.50%`.
- **Deterministic Shell-Free `EMIT8` Flush Accounting (Zero Per-Ideal Lattice-Point Lower Bound):** For any orbit `O` (`p in [2^{41},2^{63.5}]`) and uniform trigger `G in {120,248,504,1016,2040,4088}` across all 64 shells, `m_gs_ell_dp` deterministically certifies occupancy `K_s(O)=3*m_gs_ell_dp(s)` and epoch `T_s(O,G)=floor((F_s-G+1)/K_s(O))>=1` (`F_s=16,375`). For **any** actual emitted counts `N_emit(O,s)>=0` (even `0`, with **no** per-ideal lattice-point lower bound and **no** shell-uniformity assumption), total flush cost satisfies deterministically:
  `C_flush(O) <= J_fix(O,G) + (98.0/G)*N_emit(O)`, `J_fix(O,G):=sum_{s=0}^{63}(ceil(L_s/T_s(O,G))*2.75+ceil(L_s/2^{38})*45.5+98.0)`, `L_s=N_sc/64` (`R_A_MAX=415`, `>1.42x` actual `R_a=391.41`).
  In `v20_lat_b2.py::e8_orbit_flush_ir`, adding `D(O):=p*J_fix(O,G)/V_lo+98.0/G` (`V_lo=2^{88.35}<V_reg=2^{88.417979}<V_{E_{12,trunc}}=2^{89.020560}`; orbits with `D(O)>0.98` use `EMIT9`) in the `1/p`-weighted HT estimator cancels `1/p` with `p` **identically** under the ledger's global `lat_b2` weight `V_{E_{12,trunc}}*ln(63.5/41.0)`:
  `V_{E_{12,trunc}}*ln(63.5/41.0)*(sum_O(1/p)*(p*J_fix(O,G)/V_lo))/(sum_O 1/p) = (V_{E_{12,trunc}}/V_lo)*(ln(63.5/41.0)/sum_O(1/p))*sum_O J_fix(O,G) >= sum_O J_fix(O,G)`,
  verified live in `e8_denom_le_current_pop_ok=True` (`V_lo<=V_reg*2^{-0.05}<V_{E_{12,trunc}}` and `sum_O(1/p)<ln(63.5/41.0)`). Uniform `98.0/G` bounds per-leaf writeback for any shell distribution, charged conservatively per chord point `b>=L` on the `H0` global leaf-density basis.
- **Calibration:** `0/4,096` fail `0.50%` (max `eps=0.428%`); stress `0.414%` -> `5/4,096` (`0.04806<=0.049=PT_FB_EXC`); max 16-seed bound `6.2975<=6.298=C_LAT_LEAF` (`ht_run=5` pooled `6.2729`, `0` replay errs/16 seeds); `PT_BUILD_IR=2^{30.52}`, `C_LAT_LLL=2^{30.63}`, `E_0<=2^{62.6479}` B.

## 9. REPLAN, `R=72` `Ct=54.4` Bottom Nodes & `KNAP-3G`

`c6_data.b85`: exact dense `cells[2..117]`, 248-row 1-bit `plan59` + `2` `(54.4,59.0)` `R=72` bottom nodes (`250` nodes, `bot_mu>=(1999.30,1843.40)`, `bot_p0<=(0.001001,0.001084)`), `SIEVE_HIT=10.26`, 3-gate boot (`[174,87,13,1]`, `ea=[2,1340]`, `88.9479/1090`, `130.875/620`), exact branch-and-bound `KNAP-3G` -> `Phi_tree<=0.510902`, `E[runs/log]<=2.044579`, **`two_logs<=76.474420507`**.

`python3 audit_bn_cm.py`: default (`{"ht_run":5}`) `41/41` PASS (`~6.4s` local); 12 extra parts ALL PASS; `clang -arch arm64 -march=armv8.7-a+ls64 -Wall -Wextra -c kernels_v32.s kernels_pt.s` -> `0/0`.
