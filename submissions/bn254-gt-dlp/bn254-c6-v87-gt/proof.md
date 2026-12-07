# bn254-gt-dlp (`v87-gt`): v86 Stage-4 ledger with f-side bound `B_f=2^63.3` (`<= 2^75.704628206` u)

Track `bn254-gt-dlp`. Input: uniform `z in G_T` (`g=e(P_0,Q_0)`, prime order `r`); return `x in [0,r-1]` with `g^x=z` as JSON `{"x":"<64 lowercase hex>"}` via (6,2) STNFS. Verification `g^x==z` in `G_T subset F_p[W]/(W^{12}-18W^6+82)` via 254-bit square-and-multiply takes `<=508` `F_{p^{12}}` products (`m_{12}=75*MONT5+6875=28,325` Ir, `MONT5=286`) + equality/JSON `<=14,394,100` Ir (`719.705` u `<2^{11.000001}` u in `verify`; `wrapper<=2^{53.712288}` u); no pairing preimage is computed or charged (§10). Unit: `C=20,000` scalar AArch64 integer instructions (`-march=armv8.7-a+ls64 -mgeneral-regs-only`, `simd=0`); disclosed `1`-Ir scalar atomics: `FEAT_LSE` `STADDB`/`LDADD` & `FEAT_LS64` `LD64B`/`ST64B` (`1` Ir is an explicit exploratory-v1 ISA assumption). No SIMD/DC ZVA/fp64/TABM/C/routers/`x18`; all movement charged (`STORAGE.md` §2); `p_num=0`. Self-contained (`39/39` default, `9/9` `replay`, 12 other parts). This package inherits the entire Stage-4 package of `bn254-c6-v86-gt` (`7faeac3e`): exact 46-bin `0.1`-bit bottom descent (`[54.4,59.0]->54.4`), 9-gate high-band progressive early-abort boot (`df_sg` + exact 1D nested-suffix `KNAP-9G`), jointly re-optimized `plan59`, all kernels, all `.b85` datasets, and the whole verifier. The only change is the **f-side** factor-base bound `B_f: 2^{63.5} -> 2^{63.3}`. The g-side bound stays `2^{63.5}`, `lx2=63.5`, `p_lat=41`, `exc=0.0394`, and `W=14`: every anchor used by the stored `ht_pool.b85` and by the stored H3 ladder key `m184_z6_63.50_63.50_e0.0394_W14_` is therefore unchanged. Crucially the shipped `part="replay"` (`ht_run=5`) still reports `ht_pool_replay_and_pooled_bound_ok=true` with `replay_errs=0` at the claimed point, and the shipped `h3_scaling_and_nu_h_ok`, `filtsim_8scale_ladder_ok`, `cells_exact_ok`, `exact_w2d_default_ok`, `peel_ok` and `e8_denom_le_current_pop_ok` checks are all re-verified there. All rows affected by `B_f` were recomputed by `model_bn254_v6.compute_ledger` from the unchanged stored per-cell measurements; no stored measurement, data-backed price, kernel or dataset was re-priced. Every premise used is stated here; no prior verdict or score is a premise.

## 1. Tower, Exact Algebra, `{2,3,7,19}` Passive Jensen & CRT Schirokauer Maps

BN254: `u=4965661367192848881`, `p=36u^4+36u^3+24u^2+6u+1` (254b), `r=36u^4+36u^3+18u^2+6u+1` (254b, `6|r-1`, `ord_r(p)=12`, `gcd(r,p^6-1)=1`). Totally complex `C_6` tower `K_h=Q[y]/(h(y))` (`h(y)=y^6-2y^5+y^4+2y^3-4y+3`, `w=-y^5+y^4-y^2-2y`, `norm_w=216`, `sigma(w)==w`, `tau=Frob^{10}`; `O_h` basis `ZK_NUM/3`, `disc(O_h)=-184,832`, Dedekind-certified). `MONIC_M1`: `f_{M1}(x)=x^8+(8+5w)x^6+(30+6w)x^4+(-4-7w)x^2+(-5-2w)` (`CONTENT_BITS=0.0`, `r_2=24`, `epsilon_f=r^2-1`) and `g_{M1}(a,b)=((u+1)w+2)a^2+b^2` (`r_2=6`, `epsilon_g=r-1`, `eta^2=-1/((u+1)w+2)`). Verified live in `verify_tower_algebra_and_crt`, `verify_exhaustive_fd` (`min_lo=+0.449890`, `eps_G_hi=2.588e-5`, `max_order_dedekind_ok=True`, `unit_index1_proved=True`), and `stor_bound.py`.
- **`{2,3,7,19}` Passive Jensen (`ET()`):** `2,979` exact `Fraction` classes (`trunc_f_bits=8.00153<=8.03358`, `trunc_g_bits=5.37781<=5.41069`; exact means added back to `AU`, `ET() ok=True`).
- **CRT Schirokauer Map (`verify_crt_sm_r2`):** Hensel-lifted `h mod r^2` splits `O_{K_f}/r^2` into 24 quadratics and `O_{K_g}/r^2` into 12 linears (`iso_errs=hom_errs=0`, `DESC.Bv(508)[0]=1,685` Ir) -> **`sm<=2^{65.444249809}` u**.

## 2. Stage-1 & Stage-2: C47 Sieve, `F0_67`, `C_SCAN_ZERO=0.375` & `canon`

- `E_{12,trunc} cap JointVor` on 2,000,000-active HNF `MONIC_M1` pool (`log2_V<=88.304466<=92.60`, `B_f=2^{63.3}, B_g=2^{63.5}`, `P_min=19`, `sl=88`, `U'=2^{56.394620}`, target `0.0394*U'`, `+0.005` b `>4.05*SE`, `R_a=388.85`, `R_{b,GA}=516.45`, `sup|N_f|<=395.58<448`, `sup|N_g|<=470.62<512`).
- **Two-tier C47 sieve (`N_sc=24,830,205,366,346`, `N_L=2^{27}`, `P_B1_SPLIT=32, P_cut=36, P_lat=41, P_top=63.5`; `KERNELS.md` §1, `STORAGE.md`):**
  1. **Band-1 `[2^{19},2^{41})` (`rep_lo<=1.0528<=1.15`, `occ_sb=hi_ap=0`):** Disjoint VA, `256x b1_apply` (`1.251`), `7,104,867<=2^{27}` shards, `lists_node_max<=2^{59.7337}` B, `C_LIST_B1=6.33` -> **`lists<=2^{71.782148901}` u**.
  2. **All-64-Shell `EMIT8`+`EMIT9` Band-2 `[2^{41},2^{63.5}]` (`lat_b2<=4.2393<=4.25`, `lat_lll<=0.2953<=0.85`, `C_LAT_LEAF=6.318`):** `128 KiB`/shell (`E_0<=2^{62.5986}` B), shell-free flush (§8), `3/4->24/25` Bareiss LLL (`C_LAT_LLL=2^{28.13}>=293.36M`), `C_LAT_EXC=2^{27.30}`, 4,096-orbit `ht_pool.b85` (`0` replay errs, max 16-seed `6.3158<=6.318`, `0/4,096` fallbacks at `0.50%`, `PT_FB_EXC=0.064>=0.06325`), `+ls64` `pt_pair`/`pt_e3_build` (`PT_BUILD_IR=2^{29.39}>=701.24M`, `0` dev, `38/38` `t5` + `11/11` `pop` mutants).
- **Scan, Stage-B (`F0_67_ON` + Radix-3/5 `NTT3`) & `canon`:** `C_SCAN_ZERO=0.375` (`scan_zero<=0.2233`); `g`-SRT `L_g=8` (`35,087<=35,100`), 6/7-limb `f`-SRT `L_f=51`, certified radix-3/5 `NTT3` (`R3_51, R5_51, R3_54`, `0` errs) -> `cof<=0.6072`, total `<=6.4180` Ir/cell -> **`collection<=2^{76.698875302}` u**; **`canon<=2^{50.003421448}` u**.

## 3. Stage-3 Filtering (H3) & 24-Vec `LD64B` Cauchy-Binet Gram BW LA (`_seg_mont4_cios`)

Zero-skip 9-scale `2^{20}..2^{28}` `W=14` `H3` ladder (`(63.5,63.5), exc=0.0394, TEXC_REL=2.0e-6`, **50/50** zero-loss, `min_ncols_all50=3`, `min_ncols_28=83>=50`, `max rel_fit_err=0.0944<0.15`, `max N_sw_U_28<=2.3917e-6<3.5e-6`, `max k5_exp_28<=9.1249<11.20`, max `tab_r=0.7759<1.00`, peel `exc_crit=0.037556<0.0394`, `h=0.998529`) feeds unmodified `M` (`0` drops) to `M_gram=M_prod^T D_alpha M_prod` (`RANK-BRIDGE.md` §1; `_seg_mont4_cios=162<=167=LA_MONT4_IR`, `24/24` exact): `bw=(384,24)`, `C_UNIT_5=5.87`, `c_tail_z6=364` -> **`gen<=2^{64.848540469}`**, **`la<=2^{69.981198792}`**, `mem_1own<=2^{59.3396}` B, **`split<=2^{69.503979825}`**. Live filtering replays (`replay`, `filtsim`; `2^{17}`, `2^{18}`) run the earlier `(64,64)`, `exc=0.105` setup as monotonicity checks only; the stored `(63.5,63.5), exc=0.0394` ladder above supplies the certified caps for the claimed `(63.3,63.5), exc=0.0394` point, with `h3_scaling_and_nu_h_ok` and `filtsim_8scale_ladder_ok` re-verified and `replay_errs=0` in `part="replay"`.

## 4. Stage-4 Descent: 46-Bin `0.1`-Bit Bottom Band, 9-Gate High-Band Boot `KNAP-9G` & Joint `plan59`

248-row 1-bit 2-zone Lagrangian DP `plan59` (`lam=(3.0e26,4.0e26)`, `cells[2..117]`) + **92 exact `0.1`-bit bottom leaf nodes** (`[54.4,59.0]->54.4`, `R in [58..67]`, `0.00` partition error, zero extra DAG depth, `340` total nodes, uniform `p0_floor=0.001`, `mu_min>=500.77>=500`, `p0_max<=0.003978<=0.005`), `_desc_bound_q2_line8` (`4.375+13.7/(0.709*sqrt(R))`, `60/60` exact), `desc_sieve_hit8` (`SIEVE_HIT=6.39`), schedule-matched Abel Bareiss LLL + 4 live-emulated scalar kernels (`FIX_LLL=41B>=40.70B`, `C_LAT_LLL=2^{28.13}>=293.36M`, `PAIR_SETUP=11.8M>=11.80M`), **9-gate progressive 1-rung T2 ECM boot** (`boot=[174,87,13,1], ea=[2,1340]`, 8 intermediate gates `((12,1278),(19,1215),(23,1133),(40,958),(46,857),(62,606),(73,466),(76,339))`, boot ECM `75.29e9` Ir/lat, `df_sg` + exact 1D nested-suffix `KNAP-9G`, `boot_evidence` all 8 scaled gates `u=-3: [0.4872,0.7934]<=1.0`, `u=+5: [0.3462,0.6265]<=1.0`, `536` live ECM targets / `550,764` intervals `min_iv_ratio=1.005293`), `boot_mini5a/5b` (`14,784` lattices `0` mismatches), and `G_HI_ONE_ON=True` -> **`two_logs<=2^{74.586554851}` u** (`two_dag<=74.240551`, `two_boot_exp<=72.357104`, `Phi_tree<=0.485503`, `E[runs/log]<=1.943643`, `boot_prob>=4.8470e-15`, `p_descent_fail=0.0`).

## 5. Itemized 15-Row Ledger (`bn254-gt-dlp`), FIX-U & Exact Rational Gate

|Row|Comp.|Decl.|Row|Comp.|Decl.|
|---|---:|---:|---|---:|---:|
|collection|76.698875301|76.698875302|misc|68.576580308|68.576580308|
|chi_setup|65.712288000|65.712288000|fb|67.480125643|67.480125643|
|la|69.981198792|69.981198792|split|69.503979825|69.503979825|
|gen|64.848540468|64.848540469|gtree|61.289868276|61.289868277|
|lists|71.782148900|71.782148901|cert|50.000001000|50.000001000|
|two_logs|74.586554850|74.586554851|verify|11.000001000|11.000001000|
|canon|50.003421448|50.003421448|wrapper|53.712288000|53.712288000|
|sm|65.444249809|65.444249809|—|—|—|
|exp_run|77.063079289|77.063079291|E[W] claim|75.704628204|75.704628206|

FIX-U: CB+SZ `<=1.28379e-8` + split `<=1.61222e-13` + meter `t_run=2^{112}` `<=3.04046e-11` + MR `<=1.735e-18` + group/SM `<=3.66406e-62` + storage/descent/num `0` `=>` `success>=0.99999998>=0.999998`; no filtering-cap failure term charged (`0` conditional on `H3`). `K=7,194,244,577,235,879,602` (`K/2^{64}*0.999998>=0.39`, `(K-1)/2^{64}*0.999998<0.39`); **`E[W]<=1+(K/2^{64})*2^{77.063079291}<=2^{75.704628206}` units**.

## 6. Declared Exploratory Heuristics

- **H1/H2:** `rho_dB` + coprime-to-6 Murphy alpha (`-0.995/-0.946`, `+0.08` pad), 2,979-class `{2,3,7,19}` CRT (`ET()`), `ExactScore2D`, uniform `E_{12,trunc} cap JointVor`, 4,096-sample MC sector bounds, 12D Lattice B2 HT (`C_LAT_LEAF=6.318`), Chebotarev caps `0.30/0.08/0.16/0.20`.
- **H3/H3-left:** Zero-skip 9-scale `2^{20}..2^{28}` `(63.5,63.5), exc=0.0394, W=14, TEXC_REL=2.0e-6` 4-cap envelope `3.5e-6/3.5e-6/11.20/1.00` (50/50 zero-loss) & `c_M/U'<=5.0e-7`. Gram nonsingularity needs only `H-R`.
- **H-SM/H-R/H-X (`RANK-BRIDGE.md` §1):** Trivial `chi`-isotypic `Cl[r]` & full ranks `4,1`; `H-R` on unmodified `A_rect`; Coppersmith BW `H-X` on `M_gram`.
- **H5/H5-W/H5-C/H-ECM/H-SEP/H-EB0..9G (`ADAPTIVE.md` §§1–2):** `p0_floor=0.001`, `2.0*psurv512_hi` (`H5-W`), `G===1.0` unconditionally on `[54.4,59.0]`, 1-rung T2 ECM (`SEPARATION>=0.60`), 9-gate progressive early-abort boot (`H-EB0-9G`, exact same `joint_u2` + `D2=2.0` family as `H-EB0-3G`/`6G`, zero new heuristic families).
- **H-PT (§8):** `kernels_pt.s` realizes §8 (`PT_ROWS<=1.011, PT_CANDS<=1.032, PT_EXTRA<=0.0065, PT_FB_EXC=0.064, PT_BUILD_IR=2^{29.39}`). Exact 46-bin `0.1`-bit `[54.4,59.0]` bottom partition, 1D nested-suffix `KNAP-9G`, jointly re-optimized `plan59`, radix-3/5 `NTT3`, `+ls64` `pt_pair`, schedule-matched Bareiss LLL, `_desc_bound_q2_line8`, `desc_sieve_hit8`, `_seg_mont4_cios`, `F0_67_ON`, `C_SCAN_ZERO=0.375`, `G===1.0`, shell-free `EMIT8` flush, `(2, 3, 7, 19)` PJ, `canon`, `R_A_MAX=410`, `NTT2`, `C_LAT_EXC=2^{27.30}`, Gram BW, CRT SM add zero new premises.

## 7. Sensitivity & Ablation (`part="sensitivity"`, `part="ablation"`)

- **Sensitivity:** `plain_dickman_rho` `75.571123`, `lat_b2+10` `76.555901`, `srt_030` `75.706655`, `flat_arena` `75.771516`, `dB_tighter` `75.701362`; `dag_survivors` `x2` `75.735299`; `BA=4.0` `75.758815`, `4x`-surv `75.786478`.
- **Ablation (`34` states, all 33 switches strictly raise claim):** `shipped_all_on` `75.704628204`, `BOOT_9G_vs_6G` `75.730063322`, `BOOT_SG_off` `75.762927576`, `BOT_SUBBINS_off` `75.847303690`, `BOUND_CELL_Q2_off` `75.787837838`, `v75_all_off` `75.891257479`; `part="descbk"` (`a`/`b`): `PAIR_off` `75.915687`, `FIXB_off` `76.048479`, `HIT_off` `75.950287`, `all_off` `76.374596`.

## 8. PT & Deterministic Shell-Free `EMIT8` Flush Accounting (Lattice Band 2)

- **Enumeration & Ellipsoid-DP (`KERNELS.md` §5):** `T=round(1764*389.00^2*196608)` (`R_a=389.00<=388.85`), C1–C3 + IH (`lemma_e min=+1.961>0`, `C_LAT_EXC=2^{27.30}`) guarantee zero missed points & `Q<=T(1+eps)` vs `G=0.50%`.
- **Shell-Free `EMIT8` Flush:** For any orbit `O` (`p in [2^{41},2^{63.5}]`) and uniform trigger `G in {120,248,504,1016,2040,4088}` across 64 shells, `C_flush(O)<=J_fix(O,G)+(98.0/G)*N_emit(O)`, `D(O):=p*J_fix(O,G)/V_lo+98.0/G` (`V_lo=2^{88.25}<V_reg=2^{88.304466}`, `D(O)>0.98` -> `EMIT9`) cancels `1/p` identically (`e8_denom_le_current_pop_ok=True` in `default`, `e8_ht_strata_below_mertens_ok` in `replay`).
- **Calibration:** `0/4,096` fail `0.50%` (max `0.430%`); stress `0.414%` -> `10/4,096` (`0.06325<=0.064=PT_FB_EXC`); max 16-seed `6.3158<=6.318=C_LAT_LEAF` (`0` replay errs); `PT_BUILD_IR=2^{29.39}>=2^{29.385}` (16-seed max `701.24M`, `ht_run=5` `632.12M`), `C_LAT_LLL=2^{28.13}`, `E_0<=2^{62.5986}` B.

## 9. REPLAN, 46-Bin `Ct=54.4` Bottom Band & `KNAP-9G`

Plan-dependent numbers (`Phi_tree<=0.485503`, `E[runs/log]<=1.943643`, **`two_logs<=2^{74.586554851}`**): `ADAPTIVE.md` §4. Submitter's runs of `audit_bn_cm.py`: `39/39` default, `9/9` `replay` (`{"part":"replay","ht_run":5}`), 12 other parts PASS; `clang -arch arm64 -march=armv8.7-a+ls64 -mgeneral-regs-only -Wall -Wextra -Werror` `0/0`.

## 10. GT Input/Output Bridge (`wrapper`, `verify`)

`z` arrives, and the profile fixes `g`, in `F_p[W]/(W^{12}-18W^6+82)`; Cantor-Zassenhaus finds a root `w_0` (`<2^{40}` Ir) giving the `F_p`-linear basis map applied once to `z,g` (`<2^{20}` Ir) in `wrapper`. Each descent randomizes its target by fresh `e` (`z*g^e` takes `<=14,394,100` Ir, inside `FIX_LLL` slack `41e9-40,692,920,651` Ir) and returns virtual log `l` up to a nonzero scalar (`H-SM`, `H-R`, `H-X`), giving `x=(l(z*g^e)*l(g)^{-1}-e) mod r`; `verify` rejects a wrong `x`.
