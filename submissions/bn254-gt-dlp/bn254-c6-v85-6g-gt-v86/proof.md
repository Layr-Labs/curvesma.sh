# bn254-gt-dlp (`v85-6g-gt`): 6-Gate Progressive Boot (`df_sg` + `KNAP-6G`) on Radix-3/5 NTT & `+ls64` `pt_pair` (`<= 2^75.874699775` u)

Track `bn254-gt-dlp`. Input: uniform `z in G_T` (`g=e(P_0,Q_0)`, prime order `r`); return `x in [0,r-1]` with `g^x=z` as JSON `{"x":"<64 lowercase hex>"}` via (6,2) STNFS. Verification `g^x==z` in `G_T subset F_p[W]/(W^{12}-18W^6+82)` via 254b square-and-multiply takes `<=508` `F_{p^{12}}` products (`m_{12}=75*MONT5+6875=28,325` Ir, `MONT5=286`) `<=14,389,100` Ir + eq/JSON `<=5,000` Ir `<=14,394,100` Ir (`719.705` u `<2^{11.000001}` u in `verify`, covering decoding `z`; `wrapper<=2^{53.712288}` u); `z=1` returns `x=0`, no pairing preimage computed (§10). Unit: `C=20,000` scalar AArch64 integer Ir (`-march=armv8.7-a+ls64 -mgeneral-regs-only`, `simd=0`); disclosed `1`-Ir atomics: `FEAT_LSE` `STADDB`/`LDADD` & `FEAT_LS64` `LD64B`/`ST64B` (64B atomic across 8 even GPRs, `Xn%64==0`, Normal Non-Cacheable; exploratory-v1 ISA assumption). No SIMD/DC ZVA/fp64/TABM/C/routers/`x18`; all movement charged (`STORAGE.md` §2); `p_num=0`. Self-contained (`38/38` default, `9/9` `replay`, 12 other parts). Base: `bn254-c6-v84-gt-r2` (`711e0844`, `75.920279882`, **`-0.044662728` b** via 6-gate boot `df_sg` + `KNAP-6G`, sibling of `bn254-c6-v85-6g`). No prior verdict is a premise.

## 1. Tower, Exact Algebra, `{2,3,7,19}` Passive Jensen & CRT Schirokauer Maps

BN254: `u=4965661367192848881`, `p=36u^4+36u^3+24u^2+6u+1` (254b), `r=36u^4+36u^3+18u^2+6u+1` (254b, `6|r-1`, `ord_r(p)=12`, `gcd(r,p^6-1)=1`). Totally complex `C_6` tower `K_h=Q[y]/(h(y))` (`h(y)=y^6-2y^5+y^4+2y^3-4y+3`, `w=-y^5+y^4-y^2-2y`, `norm_w=216`, `sigma(w)==w`, `tau=Frob^{10}`; maximal order `O_h` basis `ZK_NUM/3`, `disc(O_h)=-184,832`, Dedekind-certified). `MONIC_M1`: `f_{M1}(x)=x^8+(8+5w)x^6+(30+6w)x^4+(-4-7w)x^2+(-5-2w)` (`CONTENT_BITS=0.0`, `norm_f_lead=1`, `norm_f_const=729`, `r_2=24`, `epsilon_f=r^2-1`) and `g_{M1}(a,b)=((u+1)w+2)a^2+b^2` (`r_2=6`, `epsilon_g=r-1`). Setting `A:=(u+1)w+2`, affine root `eta=a/b` of `A X^2+1=0` satisfies `eta^2=-1/A` (preserving norms, ideal-primitivity, `O_h^*`, SMs). Verified live in `verify_tower_algebra_and_crt`, `verify_exhaustive_fd` (`min_lo=+0.449890`, `eps_G_hi=2.588e-5`, `max_order_dedekind_ok=True`, `unit_index1_proved=True`), `stor_bound.py`.
- **`{2,3,7,19}` Passive Jensen (`ET()`):** `h` splits over `F_7` (`q_0=49, r_f=4, r_g=2, shared=0`) and `F_19` (`P_19=(19,y-13), e=3, q_0=19, r_f=4, r_g=2, shared=0`). Exact `Fraction` convolution -> `2,979` classes (`trunc_f=8.00153<=8.03358`, `trunc_g=5.37781<=5.41069`, exact means restored in `AU`, `ET() ok=True`).
- **CRT SM mod `r^2` (`verify_crt_sm_r2`):** `O_{K_f}/r^2` -> `24` monic quadratics (508b), `O_{K_g}/r^2` -> `12` linears (254b), `iso_errs=hom_errs=0`; `DESC.Bv(508)[0]=1,685` Ir -> **`sm<=2^{65.538607633}` u**.

## 2. Stage-1 & Stage-2: C47 Sieve, `F0_67`, `C_SCAN_ZERO=0.375` & `canon`

- `E_{12,trunc} cap JointVor` on 2,000,000-active HNF `MONIC_M1` pool (`log2_V<=88.330808<=92.60`, `B_f=B_g=2^{63.5}`, `P_min=19`, `sl=88`, `U'=2^{56.488986}`, target `0.0394*U'`, `R_a=389.44`, `R_{b,GA}=517.24`, `V_b<=2^{47.9451}`, `N_a<=2^{43.9036}`, `N_5<=2^{36.4115}`, `sup|N_f|<=395.69<448`, `sup|N_g|<=470.62<512`).
- **Constant `b_init(a)` (`EV`):** On `E_a(0.855)` (`R_a<=410`), `|log2 N_g(a,b)-log2 N_g(a,0)|<0.004` b (`eb=0.020`, `u8_thr_max=127<=128`, `u8_init_min=1>=0`, `u8_max_val=170<=255`, `wp_errs=0`).
- **Two-tier C47 sieve (`N_sc=24,830,205,366,346`, `N_L=2^{27}`, `P_B1_SPLIT=32, P_cut=36, P_lat=41, P_top=63.5`; `KERNELS.md` §1, `STORAGE.md`):**
  1. **Band-1 `[2^{19},2^{41})` (`rep_lo<=1.0518<=1.15`, `occ_sb=hi_ap=0`):** Disjoint VA, `256x b1_apply` (`1.251`), `7,104,867<=2^{27}` shards, `lists_node_max<=2^{59.7451}` B, `C_LIST_B1=6.33` -> **`lists<=2^{71.794674985}` u**.
  2. **All-64-Shell `EMIT8`+`EMIT9` Band-2 `[2^{41},2^{63.5}]` (`lat_b2<=4.2394<=4.25`, `lat_lll<=0.2900<=0.85`, `C_LAT_LEAF=6.318`):** `128 KiB`/shell (`E_0<=2^{62.5986}` B), shell-free flush (§8), `3/4->24/25` Bareiss LLL (`C_LAT_LLL=2^{28.13}>=293.36M`), ellipsoid-DP `C_LAT_EXC=2^{27.30}`, 4,096-orbit `ht_pool.b85` (`0` errs, max 16-seed `6.3158<=6.318`, `ht_run=5` `6.2909`, `0/4,096` fallbacks, `PT_FB_EXC=0.064`, `PT_ROWS=1.011`, `PT_CANDS=1.032`, `PT_EXTRA=0.0065`), `+ls64` computed-ladder `pt_pair`/packed `pt_e3_build` (`kernels_pt.s`: 16-seed max `701.24M=2^{29.385}<=2^{29.39}=PT_BUILD_IR`, `0` dev, `38/38` `t5` + `11/11` `pop` mutants).
- **Scan, Stage-B (`F0_67_ON` + Radix-3/5 `NTT3`) & `canon`:** `C_SCAN_ZERO=0.375` (`scan_zero<=0.2234<=0.23`), `g`-SRT `L_g=8`, 6/7-limb `f`-SRT `L_f=51` (`F0_67_ON`), certified radix-3/5 `NTT3` (`R3_51, R5_51, R3_54`, `0` errs) -> `cof<=0.6054<=0.78`, total `<=6.4098<=7.05` Ir/cell -> **`collection<=2^{76.723369044}` u**; **`canon<=2^{50.097580044}` u**.

## 3. Stage-3 Filtering (H3) & 24-Vec `LD64B` Cauchy-Binet Gram BW LA (`_seg_mont4_cios`)

Zero-skip 9-scale `2^{20}..2^{28}` `W=14` `H3` ladder at `(63.5,63.5), exc=0.0394, TEXC_REL=2.0e-6` (`nf=365.05, ng=460.18`, **50/50** zero-loss seeds, `min_ncols_28=83>=50`, `max rel_fit_err=0.0944<0.15`, `max N_sw_U_28<=2.3917e-6<3.5e-6`, `max k5_exp_28<=9.1249<11.20`, `tab_r<=0.7759<1.00`, peel `exc_crit=0.037349<0.0394`, `h=0.998490`) feeds unmodified `M` (`0` drops, `N_M<=3.5e-6 U'`, `c_M<=5.0e-7 U'`, `W<=20.5`) to `M_gram=M_prod^T D_alpha M_prod` (`RANK-BRIDGE.md` §1; `_seg_mont4_cios=162<=167=LA_MONT4_IR`): `bw=(384,24)`, `C_UNIT_5=5.87`, `c_tail_z6=364` -> **`gen<=2^{64.896015170}`**, **`la<=2^{70.139794078}`**, `mem_1own<=2^{59.3440}` B, **`split<=2^{69.582142929}`**. Live filtering replays (`replay`, `filtsim`; `2^{17}`, `2^{18}`) run `(64,64), exc=0.105` as monotonicity checks only; `(63.5,63.5), exc=0.0394` rests on the stored ladder above.

## 4. Pure k=1 Boole + Wald 6-Gate Progressive Boot (`df_sg` + `KNAP-6G`), `_desc_bound_q2_line8`, Bareiss LLL & `G===1.0`

248-row 1-bit 2-zone Lagrangian DP + **exact 6-gate `KNAP-6G`** minimax `plan59` (`cells[2..117]`) + `2` `(54.4,59.0)` `R=72` bottom nodes (`250` nodes, `p0_floor=0.001`, `mu_min>=500.50>=500`, `p0_max<=0.003981<=0.005`), `_desc_bound_q2_line8` (`4.375+13.7/(0.709*sqrt(R))`), `desc_sieve_hit8` (`SIEVE_HIT=6.39`), scalar Bareiss LLL (`FIX_LLL=41B`, `PAIR_SETUP=11.8M`), and **6-gate progressive 1-rung T2 ECM boot** (`boot=[174,87,13,1], ea=[2,1340]`, gates `61.3958/1340, 73.3750/1278, 80.5625/1201, 94.9375/1058, 110.5104/854.75, 129.6771/615.75`):
- Splitting `v84`'s Gate-1->1.5 ECM jump (`61.40->86.55`, `1.141e11` Ir/lat) cuts boot ECM **`2.43x`** (`1.479e11 -> 6.078e10` Ir/lat; `two_boot_exp: 72.6897 -> 72.1964`).
- Enforcing all 6 cofactor bit-sum caps in exact integer Pareto DP **`KNAP-6G`** (`fd_bounds.py::boot_gate_knapsack_sg`, argmax-certified vs brute force on reduced + 16 random 6-gate instances) cuts `Phi_tree: 0.497865 -> 0.478620`, `E[runs/log]: 1.991497 -> 1.917985`, `two_dag: 75.2153 -> 75.0995`.
- All 6 boot ECM targets verified live in `verify_live_mont5_and_suyama12_ecm` (`481` targets / `504,366` intervals, `min_iv_ratio=1.005293>=1.0`, run in `part="replay"`); `df_sg` matches `df_3g` to `<1e-15` at `s=3`; `boot_evidence` audits all 5 intermediate gates (`u=-3`: `obs/mod in [0.5461,0.7934]<=1.0`; `u=+5`: `[0.4932,0.6118]<=1.0`). With `G_HI_ONE_ON=True` -> **`two_logs<=2^{75.276948164}` u** (`two_dag<=75.099792`, `two_boot_exp<=72.163600`, `boot_prob>=4.8227e-15`, `p_descent_fail=0.0`).

## 5. Itemized 15-Row Ledger (`bn254-gt-dlp`), FIX-U & Exact Rational Gate

|Row|Comp.|Decl.|Row|Comp.|Decl.|
|---|---:|---:|---|---:|---:|
|collection|76.723369043|76.723369044|misc|68.644371272|68.644371272|
|chi_setup|65.712288000|65.712288000|fb|67.480125643|67.480125643|
|la|70.139794077|70.139794078|split|69.582142929|69.582142929|
|gen|64.896015169|64.896015170|gtree|61.289868276|61.289868277|
|lists|71.794674984|71.794674985|cert|50.000001000|50.000001000|
|two_logs|75.276948163|75.276948164|verify|11.000001000|11.000001000|
|canon|50.097580044|50.097580044|wrapper|53.712288000|53.712288000|
|sm|65.538607633|65.538607633|—|—|—|
|exp_run|77.233150859|77.233150860|E[W] claim|75.874699773|75.874699775|

FIX-U: CB+SZ `<=1.37057e-8` + split `<=1.875e-13` + meter `t_run=2^{112}` `<=3.424e-11` + MR `<=1.735e-18` + group/SM `<=3.634e-62` + storage/descent/num `0` `=>` `success>=0.99999998>=0.999998` (filtering-cap failure `0` conditional on `H3`). `K=7,194,244,577,235,879,602`; **`E[W]<=1+(K/2^{64})*2^{77.233150860}<=2^{75.874699775}` u**.

## 6. Declared Exploratory Heuristics

- **H1/H2:** `rho_dB` + coprime-to-6 alpha (`-0.995/-0.946`, `+0.08` pad), 2,979-class `{2,3,7,19}` CRT (`ET()`), `ExactScore2D`, uniform `E_{12,trunc} cap JointVor` (`SE=0.001234`), 4,096-sample MC sectors, 12D Lattice B2 HT (`C_LAT_LEAF=6.318`), Chebotarev caps `0.30/0.08/0.16/0.20`.
- **H3/H3-left:** Zero-skip 9-scale `2^{20}..2^{28}` `(63.5,63.5), exc=0.0394, W=14, TEXC_REL=2.0e-6` 4-cap envelope `3.5e-6/3.5e-6/11.20/1.00` (50/50) & `c_M/U'<=5.0e-7`. Gram nonsingularity needs only `H-R`.
- **H-SM/H-R/H-X (`RANK-BRIDGE.md` §1):** Trivial `chi`-isotypic `Cl[r]` & ranks `4,1`; `H-R` on unmodified `A_rect`; Coppersmith BW `H-X` on `M_gram`.
- **H5/H5-W/H5-C/H-ECM/H-SEP/H-EB0..6G (`ADAPTIVE.md` §§1–2):** `p0_floor=0.001`, `2.0*psurv512_hi`, `G===1.0` on `[54.4,59.0]`, 1-rung T2 ECM (`SEPARATION>=0.60`, 481 targets live-checked in `replay`), 6-gate progressive boot (`H-EB0-6G` audited across all 5 intermediate gates in `boot_evidence`; `H-EB1` `boot_mini` `6/6` point `>=0.6307`, `5/6` CI LB `>=0.5260`, `(u=5,L=18)` `0.7717` CI `[0.4911,1.1083]`).
- **H-PT (§8):** `kernels_pt.s` realizes §8; `PT_ROWS<=1.011`, `PT_CANDS<=1.032`, `PT_EXTRA<=0.0065`, `PT_FB_EXC=0.064`, `PT_BUILD_IR=2^{29.39}`. `df_sg` & `KNAP-6G` add zero new heuristic premises.

## 7. Sensitivity & Ablation (`part="sensitivity"`, `part="ablation"`)

- **Sensitivity:** `plain_dickman_rho` `75.756235`, `lat_b2+10` `76.664205`, `srt_030` `75.877453`, `flat_arena` `75.936257`, `dB_tighter` `75.872311`; boot stress: `BA=4.0` `75.918838`, `4x`-all-6-gates-surv `75.934288`.
- **Ablation (`32` switches, all raise claim):** `shipped_all_on` `75.874699773`, **`BOOT_6G_off` `75.920279880`** (exact `v84`), `BOOT_3G_off` `76.799871339`, `v75_all_off` `76.159228880`, `BOUND_CELL_Q2_off` `76.025933234`, `LA_MONT4_off` `75.876580702`, `F0_67_off` `75.883522850`, `v75_exc394_off` `75.965913838`; `descbk`: `PAIR_off` `76.096516`, `FIXB_off` `76.182537`, `HIT_off` `76.292480`, `all_off` `76.673446`.

## 8. PT & Deterministic Shell-Free `EMIT8` Flush Accounting (Lattice Band 2)

- **Enumeration & Ellipsoid-DP (`KERNELS.md` §5):** `T=round(1764*389.00^2*196608)`, C1–C3 + IH (`fd_bounds.py` `lemma_e min=+1.961>0`, `C_LAT_EXC=2^{27.30}`) guarantee zero missed points & `Q<=T(1+eps)` vs `G=0.50%`.
- **Deterministic Shell-Free `EMIT8` Flush:** For any orbit `O` (`p in [2^{41},2^{63.5}]`) and uniform trigger `G in {120,248,504,1016,2040,4088}`, `m_gs_ell_dp` certifies `K_s(O)=3*m_gs_ell_dp(s)`, `T_s(O,G)=floor((F_s-G+1)/K_s(O))>=1` (`F_s=16,375`), `C_flush(O)<=J_fix(O,G)+(98.0/G)*N_emit(O)`, `J_fix:=sum_{s=0}^{63}(ceil(L_s/T_s)*2.75+ceil(L_s/2^{38})*45.5+98.0)`, `L_s=N_sc/64`. Adding `D(O):=p*J_fix(O,G)/V_lo+98.0/G` (`V_lo=2^{88.25}<V_reg<V_{E_{12,trunc}}`; `D(O)>0.98` -> `EMIT9`) cancels `1/p` with `p` identically (`e8_denom_le_current_pop_ok=True` in `default`, `e8_ht_strata_below_mertens_ok` in `replay`).

## 9. REPLAN, `KNAP-6G` & Verification

Plan-dependent numbers (`Phi_tree<=0.478620`, `E[runs/log]<=1.917985`, `two_logs<=75.276948164`): §4 & `ADAPTIVE.md` §4. `audit_bn_cm.py`: `38/38` default, `9/9` `replay` (`{"part":"replay","ht_run":5}`), 12 other parts PASS; `clang -arch arm64 -march=armv8.7-a+ls64` `0/0`.

## 10. GT Input/Output Bridge (`wrapper`, `verify`)

`z` arrives, and the profile fixes `g`, in pinned basis `F_p[W]/(W^{12}-18W^6+82)`; Cantor-Zassenhaus finds root `w_0` of `f` in the tower field (`<2^{40}` Ir), giving `F_p`-linear map `sum c_i W^i -> sum c_i w_0^i` applied to `z,g` (`<2^{20}` Ir) inside `wrapper`. Each descent randomizes target by fresh `e` (`z*g^e`, `<=14,394,100` Ir, inside `FIX_LLL` slack; bad `e` in FIX-U `group/SM`) and returns virtual log `l` up to a nonzero scalar (`H-SM, H-R, H-X`), so `l(g)!=0` and `x=(l(z*g^e)*l(g)^{-1}-e) mod r`; `verify` rejects wrong `x`.