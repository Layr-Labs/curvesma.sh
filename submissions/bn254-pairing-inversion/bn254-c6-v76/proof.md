# bn254-pairing-inversion (v76): Pure-Int 12D `L^2`-LLL (`_l2_mac2_sh96`/`_l2_div2_sh96`) Across Boot, Band-2 & Pair-Setup + Retuned 3-Gate Boot (`<= 2^76.051298577` u)

Track `bn254-pairing-inversion`. Input: `z` uniform in `G_T` (`g=e(P_0,Q_0)`, prime order `r`); recover `x in [0,r-1]` with `g^x=z` via (6,2) STNFS and output `(P_0,[x]Q_0)` (`<=5,422,256` Ir `<< 2^{11.761903}` u in `output`, verified via optimal Ate `<=40,297,005` Ir `< 2^{11.000001}` u in `verify`, `KERNELS.md` §3). Unit: `C=20,000` scalar AArch64 integer instructions (`-march=armv8.7-a+ls64 -mgeneral-regs-only`, `simd=0`); disclosed `1`-Ir scalar atomics: `FEAT_LSE` `STADDB`/`LDADD` & `FEAT_LS64` `LD64B`/`ST64B` (`64`B atomic across 8 GPRs `Xt..Xt+7`, even `t<=22`, `Xn not in Xt..Xt+7`, `Xn%64==0`, Normal Non-Cacheable; `1` Ir is an explicit exploratory-v1 ISA assumption). No SIMD/DC ZVA/fp64/TABM/C/routers/`x18`; all movement charged (`STORAGE.md` §2); `p_num=0`. Self-contained (`proof/RANK-BRIDGE/STORAGE/KERNELS/ADAPTIVE.md` + `audit_bn_cm.py`: `44/44` default + 12 parts). Base: `bn254-c6-v75` (`911369ea`, `76.257950567`, `-0.2067` b; `-1.3506` b vs `v69`); ref: `bn254-gt-dlp` (`e011176f`). No prior verdict is a premise.

## 1. Tower, Exact Algebra, `{2,3,7,19}` Passive Jensen & CRT Schirokauer Maps

BN254: `u=4965661367192848881`, `p=36u^4+36u^3+24u^2+6u+1` (254b), `r=36u^4+36u^3+18u^2+6u+1` (254b, `6|r-1`, `ord_r(p)=12`, `gcd(r,p^6-1)=1`). Totally complex `C_6` tower `K_h=Q[y]/(h(y))` (`h(y)=y^6-2y^5+y^4+2y^3-4y+3`, `w=-y^5+y^4-y^2-2y`, `norm_w=216`, `sigma(w)==w`, `tau=Frob^{10}`; maximal order `O_h` has integral basis `ZK_NUM/3`, `disc(O_h)=-184,832`, certified via Dedekind's criterion). `MONIC_M1`: `f_{M1}(x)=x^8+(8+5w)x^6+(30+6w)x^4+(-4-7w)x^2+(-5-2w)` (`CONTENT_BITS=0.0`, `norm_f_lead=1`, `norm_f_const=729`, `r_2=24`, `epsilon_f=r^2-1`) and `g_{M1}(a,b)=((u+1)w+2)a^2+b^2` (`r_2=6`, `epsilon_g=r-1`). Writing `A:=(u+1)w+2 in O_h`, the affine root `eta=a/b` of `g_{M1}(X,1)=A X^2+1=0` satisfies `eta^2=-1/A`, the exact quadratic generator implemented in `boot_dp.ctx`, `model_bn254_v6.py`, and `verify_tower_algebra_and_crt` (preserving norms, ideal-primitivity, `O_h^*` action, and Schirokauer maps identically). Verified live in `verify_tower_algebra_and_crt`, `verify_exhaustive_fd` (`min_lo=+0.449890`, `eps_G_hi=2.588e-5`, `max_order_dedekind_ok=True`, `unit_index1_proved=True`), and `stor_bound.py`.
- **`{2,3,7,19}` Passive Jensen (`get_exact_23_classes`, `ET()`):** `h` splits over `F_7` into 3 quadratics (`q_0=49`, `r_f=4, r_g=2, shared=0`) and over `F_19` has `P_19=(19,y-13)` (`e=3, q_0=19, r_f=4, r_g=2, shared=0`). Exact `Fraction` convolution -> `2,979` classes (`trunc_f_bits=8.00153<=8.03358=ex_f_bits`, `trunc_g_bits=5.37781<=5.41069=ex_g_bits`; exact means added back to `AU`, zero double-counting, `ET() ok=True`).
- **CRT Deg-2/1 Schirokauer Map (`verify_crt_sm_r2`):** Hensel-lifting the 6 roots of `h mod r^2` splits `O_{K_f}/r^2` into `24` monic quadratics (`epsilon_f=r^2-1`, 508b) and `O_{K_g}/r^2` into `12` linears (`epsilon_g=r-1`, 254b), `iso_errs=hom_errs=0`; `DESC.Bv(508)[0]=1,685` Ir -> **`sm<=2^{65.538607633}` u**.


## 2. Stage-1 & Stage-2: C47 Sieve, Pure-Int `l2_12d` Band-2, `F0_67`, `C_SCAN_ZERO=0.375` & `canon`

- `E_{12,trunc} cap JointVor` on 2,000,000-active HNF `MONIC_M1` pool (`log2_V<=88.330808<=92.60`, `B_f=B_g=2^{63.5}`, `P_min=19`, `sl=88`, `U'=2^{56.488986}`, target `0.0394*U'`, `+0.005` b `>4.05*SE`, `R_a=389.44`, `R_{b,GA}=517.24`, `V_b<=2^{47.9451}`, `N_a<=2^{43.9036}`, `N_5<=2^{36.4115}`, `sup|N_f|<=395.69<448`, `sup|N_g|<=470.62<512`).
- **Constant `b_init(a)` (`EV`):** On `E_a(0.855)` (`R_a<=410`), `|log2 N_g(a,b)-log2 N_g(a,0)|<0.004` b (`eb=0.020`), certifying `u8_thr_max=127<=128`, `u8_init_min=1>=0`, `u8_max_val=170<=255`, `wp_errs=0`.
- **Two-tier C47 sieve (`N_sc=24,830,205,366,346`, `N_L=2^{27}`, `P_B1_SPLIT=32, P_cut=36, P_lat=41, P_top=63.5`; `KERNELS.md` §1, `STORAGE.md`):**
  1. **Band-1 `[2^{19},2^{41})` (`rep_lo<=1.0518<=1.15`, `occ_sb=hi_ap=0`):** Disjoint VA, `256x b1_apply` (`1.251`), `7,104,867<=2^{27}` shards, `lists_node_max<=2^{59.7451}` B, `C_LIST_B1=6.33` -> **`lists<=2^{71.794674985}` u**.
  2. **All-64-Shell `EMIT8`+`EMIT9` Band-2 `[2^{41},2^{63.5}]` (`lat_b2<=4.2394<=4.25`, `lat_lll<=0.4217<=0.85`, `C_LAT_LEAF=6.318`):** `128 KiB`/shell (`E_0<=2^{62.5986}` B), deterministic shell-free flush (§8; `e8_denom_le_current_pop_ok=True`), **2D-Gauss + pure-int 12D `L^2`-LLL (`_l2_mac2_sh96<=26` Ir, `_l2_div2_sh96<=209` Ir, exact integer Lovász/SR post-check + exact Bareiss fallback; `4,096/4,096` real `ht_pool` orbits 0 fallbacks -> `C_LAT_LLL=6.80e6>=6,432,010` Ir incl. 99.9% CP fallback `2.801e6`, `KERNELS.md` §4)**, ellipsoid-DP `C_LAT_EXC=2^{27.30}`, 4,096-orbit `ht_pool.b85` at `p_lat=41, lx2=63.5, R_a=389<=389.44` (`0` replay errs/16 seeds, max `k_live=4` 16-seed bound `6.3158<=6.318=5.058+1.260`, `0/4,096` PT fallbacks at `0.50%`, `PT_FB_EXC=0.064>=0.06325`, `PT_BUILD_IR=2^{30.50}`).
- **Scan, Stage-B (`F0_67_ON`) & `canon`:** `C_SCAN_ZERO=0.375` -> `scan_zero<=0.2234<=0.23`; `g`-SRT `L_g=8` (`35,087<=35,100`) & 6/7-limb `f`-SRT `L_f=51` (`F0_67_ON`, `CW+CW6` in `misc`) -> `cof<=0.6641<=0.78`, total `<=6.6002<=7.05` Ir/cell -> **`collection<=2^{76.765588378}` u**; operation-counted `canon` -> **`canon<=2^{50.097580044}` u**.

## 3. Stage-3 Filtering (H3) & 32-Vec `LD64B` Cauchy-Binet Gram BW LA (`_seg_mont4_cios`)

Zero-skip 9-scale `2^{20}..2^{28}` `W=14` `H3` ladder at `(63.5,63.5), exc=0.0394, TEXC_REL=2.0e-6` (`nf=365.05, ng=460.18`, **50/50** zero-loss consecutive seeds, `min_ncols_all50=3`, `min_ncols_28=83>=50`, `max rel_fit_err=0.0944<0.15`, `max N_sw_U_28<=2.3917e-6<3.5e-6`, `max k5_exp_28<=9.1249<11.20`, 50-run max `tab_r=0.7759<1.00`, peel `exc_crit=0.037349<0.0394`, `h=0.998490`) feeds **unmodified** `M` (`0` drops, `N_M<=3.5e-6 U'`, `c_M<=5.0e-7 U'`, `W<=20.5`) to `M_gram=M_prod^T D_alpha M_prod` (`RANK-BRIDGE.md` §1; live-emulated `_seg_mont4_cios=162<=167=LA_MONT4_IR`, `24/24` tests, `verify_live_trim_pair(901)` checks `N_sw>ncols` on `11x10` & `18x11`): `bw=(384,32)`, `C_UNIT_5=5.87`, `c_tail_z6=364` -> **`gen<=2^{64.523011537}`**, **`la<=2^{70.150625027}`**, `mem_1own<=2^{59.4014}` B, **`split<=2^{69.721437227}`**.

## 4. Pure k=1 Boole + Wald Boot, Pure-Int `l2_12d` (`PAIR_SETUP=3.0M`, `FIX_LLL=2.6B`), `_desc_bound_q2_line8` & `G===1.0`

248-row 1-bit DP `plan59` over `cells[2..117]` + `2` `(54.4,59.0)` `R=72` bottom nodes (`250` nodes, `p0_floor=0.001`, `mu_min>=504.59>=500`, `p0_max<=0.003948<=0.005`), live-emulated `_desc_bound_q2_line8` (`4.5+30.0/(0.70*sqrt(R))`, `60/60` tests, `theta_3^{12}/theta_3^{11}>=0.70958>=0.70`), **pure-int 12D `L^2`-LLL + exact integer Lovász/SR post-check + deterministic Bareiss fallback** (`KERNELS.md` §4, `verify_v76_l2_12d`: `PAIR_SETUP=3.0M>=2,937,110` Ir [`8,192/8,192` 0 fb], `FIX_LLL=2.6B>=2,359,827,172` Ir [`2,048/2,048` 0 fb], `SIEVE_HIT=10.26`), retuned 3-gate 1-rung T2 ECM (`boot=[175,86,13,1], ea=[2,1305]`, `86.7917/1065, 127.875/615`), exact `KNAP-3G`, and **`G_HI_ONE_ON=True` (`G===1.0` on `[54.4,59.0]`, live `verify_h5c_omitted_incidence()` in `ADAPTIVE.md` §1)** -> **`two_logs<=2^{75.785231750}` u** (`two_dag<=75.655751`, `two_boot_exp<=72.243029`, `Phi_tree<=0.498239`, `E[runs/log]<=1.992980`, `boot_prob>=2.3858e-15`, `p_descent_fail=0.0`).

## 5. Itemized 16-Row Ledger, FIX-U & Exact Rational Gate

|Row|Comp.|Decl.|Row|Comp.|Decl.|
|---|---:|---:|---|---:|---:|
|collection|76.765588377|76.765588378|misc|68.644420809|68.644420810|
|chi_setup|65.712288000|65.712288000|fb|67.480125643|67.480125643|
|la|70.150625026|70.150625027|split|69.721437227|69.721437227|
|gen|64.523011536|64.523011537|gtree|61.289868276|61.289868277|
|lists|71.794674984|71.794674985|cert|50.000001000|50.000001000|
|two_logs|75.785231750|75.785231750|verify|11.000001000|11.000001000|
|canon|50.097580044|50.097580044|wrapper|53.712288000|53.712288000|
|sm|65.538607633|65.538607633|output|11.761902223|11.761902224|
|exp_run|77.409749661|77.409749662|E[W] claim|76.051298576|76.051298577|

FIX-U: CB+SZ `<=1.37057e-8` + split `<=1.875e-13` + meter `t_run=2^{112}` `<=3.867e-11` + MR `<=1.735e-18` + group/SM `<=2.125e-62` + storage/descent/num `0` `=>` `success>=0.99999998>=0.999998`. `K=7,194,244,577,235,879,602` (`K/2^{64}*0.999998>=0.39`, `(K-1)/2^{64}*0.999998<0.39`); **`E[W]<=1+(K/2^{64})*2^{77.409749662}<=2^{76.051298577}` u**.

## 6. Declared Exploratory Heuristics

- **H1/H2:** `rho_dB` + coprime-to-6 Murphy alpha (`-0.995/-0.946`, `+0.08` pad), 2,979-class `(2, 3, 7, 19)` CRT (`ET()`), `ExactScore2D`, uniform `E_{12,trunc} cap JointVor` (`SE=0.001234`), 4,096-sample MC sector bounds, 12D Lattice B2 HT (`C_LAT_LEAF=6.318`), Chebotarev caps `0.30/0.08/0.16/0.20`.
- **H3/H3-left:** Zero-skip 9-scale `2^{20}..2^{28}` `(63.5,63.5), exc=0.0394, W=14, TEXC_REL=2.0e-6` 4-cap envelope `3.5e-6/3.5e-6/11.20/1.00` (50/50 zero-loss) & `c_M/U'<=5.0e-7`. Gram squaring is unconditional.
- **H-SM/H-R/H-X (`RANK-BRIDGE.md` §1):** Trivial `chi`-isotypic `Cl[r]` & full ranks `4,1`; `H-R` on unmodified `A_rect`; Coppersmith BW `H-X` on `M_gram`.
- **H5/H5-W/H5-C/H-ECM/H-SEP/H-EB0..3G (`ADAPTIVE.md` §§1–2):** `p0_floor=0.001`, `2.0*psurv512_hi`, `G===1.0` on `[54.4,59.0]` with `verify_h5c_omitted_incidence()` (`H5-C`), 1-rung T2 ECM (`SEPARATION>=0.60`), 3-gate boot (`86.7917/1065`, `127.875/615`).
- **H-PT (§8) & Pure-Int `l2_12d` (`KERNELS.md` §4):** `PT_ROWS<=1.011`, `PT_CANDS<=1.032`, `PT_EXTRA<=0.0065`, `PT_FB_EXC=0.064`, `PT_BUILD_IR=2^{30.50}`. Pure-int `l2_12d` (`_l2_mac2_sh96`/`_l2_div2_sh96`, exact Lovász/SR post-check + deterministic Bareiss fallback + 99.9% CP fallback budget across `8,192+4,096+2,048` zero-fallback lattices), `_desc_bound_q2_line8`, `_seg_mont4_cios`, `F0_67_ON`, `C_SCAN_ZERO=0.375`, `G===1.0`, deterministic `EMIT8` flush, `(2, 3, 7, 19)` PJ, `canon`, `R_A_MAX=410`, `NTT2`, `C_LAT_EXC=2^{27.30}`, Bareiss fallback, Gram BW, CRT SM, `Ct=54.4`, `KNAP-3G` add zero new premises.

## 7. Sensitivity & Ablation (`part="sensitivity"`, `part="ablation"`)

- **Sensitivity:** `plain_rho` `75.945184`, `lat_b2+10` `76.768498`, `srt_030` `76.052924`, `flat_arena` `76.105114`, `dB_tighter` `76.048358`, `dag_surv x2` `76.069611`, `boot_c4` `76.090889`, `boot_s4` `76.106315`.
- **Ablation (`30` switches, all > shipped `76.051298576`):** `L2_12D_off` `76.365821839`, `v75_all_off` `76.221574578`, `Q2_off` `76.168707094`, `LA_MONT4_off` `76.052159778`, `F0_67_off` `76.054184376`, `exc394_off` `76.104821126`, `v73_off` `77.203770214`, `PJ719_off` `76.064130181`, `CANON_off` `76.095876217`, `CT544_off` `78.433307680`, `BOOT_3G_off` `76.613249013`, `SM_CRT_off` `76.090098977`.

## 8. PT & Deterministic Shell-Free `EMIT8` Flush Accounting (`KERNELS.md` §§1,5)

`T=round(1764*389^2*196608)` (`R_a=389<=389.44`), C1–C3 + IH (`lemma_e min=+1.961>0`, `C_LAT_EXC=2^{27.30}`) -> zero missed points & `Q/T<=1.005` (`0/4,096` fail `0.50%`, stress `0.414%` -> `10/4,096`, `PT_FB_EXC=0.064>=0.06325`). Deterministic shell-free `EMIT8`: `K_s=3*m_gs_ell_dp(s)`, `T_s=floor((F_s-G+1)/K_s)>=1` (`F_s=16,375`), `C_flush(O)<=J_fix+(98/G)*N_emit(O)`, `D(O)=p*J_fix/V_lo+98/G` (`V_lo=2^{88.25}<V_reg<V_{E_{12,trunc}}`, `e8_denom_le_current_pop_ok=True`). Max 16-seed `k_live=4` bound `6.3158<=6.318=C_LAT_LEAF` (`0` errs/16 seeds); `PT_BUILD_IR=2^{30.50}`, `C_LAT_LLL=6.80e6`, `E_0<=2^{62.5986}` B.

`audit_bn_cm.py`: `44/44` default + 12 parts PASS; `clang -arch arm64 -march=armv8.7-a+ls64` `0/0`.
