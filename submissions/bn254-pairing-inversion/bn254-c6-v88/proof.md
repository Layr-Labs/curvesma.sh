# bn254-pairing-inversion (v88): `+ls64` `ld64b` 2-Row Pair Dispatch (`PRICE_ROW=5`), Distributed Handoff Audit, 46-Bin Bottom Band & 9-Gate `KNAP-9G` (`<= 2^75.697668210` u)

Track `bn254-pairing-inversion`. Input: `z` uniform in `G_T` (`g=e(P_0,Q_0)`, prime order `r`); recover `x in [0,r-1]` with `g^x=z` via (6,2) STNFS and output `(P_0,[x]Q_0)` (`<=5,422,256` Ir `<< 2^{11.761903}` u in `output`, verified via optimal Ate `<=40,297,005` Ir `< 2^{11.000001}` u in `verify`, `KERNELS.md` §3). Unit: `C=20,000` scalar AArch64 integer instructions (`-march=armv8.7-a+ls64 -mgeneral-regs-only`, `simd=0`); disclosed `1`-Ir scalar atomics: `FEAT_LSE` `STADDB`/`LDADD` & `FEAT_LS64` `LD64B`/`ST64B` (`64`B atomic across 8 GPRs `Xt..Xt+7`, even `t<=22`, `Xn not in Xt..Xt+7`, `Xn%64==0`, Normal Non-Cacheable; `1` Ir is an explicit exploratory-v1 ISA assumption). No SIMD/DC ZVA/fp64/TABM/C/routers/`x18`; all movement & distributed `E_0->C[a]` handoff charged (`STORAGE.md` §2); `p_num=0`. Self-contained (`proof/RANK-BRIDGE/STORAGE/KERNELS/ADAPTIVE.md` + `audit_bn_cm.py`: `47/47` default in ~6s + 12 other parts). Builds on `bn254-c6-v84` (`e1e4ae08`, `75.920279882`), generalizes live `#1` `4089395a` (`75.875617154`, `-0.17795` b), and extends sister-track `#1` `7faeac3e` (`75.725882115`, `-0.02821` b). No prior verdict is a premise.

## 1. Tower, Exact Algebra, `{2,3,7,19}` Passive Jensen & CRT Schirokauer Maps

BN254: `u=4965661367192848881`, `p=36u^4+36u^3+24u^2+6u+1` (254b), `r=36u^4+36u^3+18u^2+6u+1` (254b, `6|r-1`, `ord_r(p)=12`, `gcd(r,p^6-1)=1`). Totally complex `C_6` tower `K_h=Q[y]/(h(y))` (`h(y)=y^6-2y^5+y^4+2y^3-4y+3`, `w=-y^5+y^4-y^2-2y`, `norm_w=216`, `sigma(w)==w`, `tau=Frob^{10}`; maximal order `O_h` has integral basis `ZK_NUM/3`, `disc(O_h)=-184,832`, certified via Dedekind's criterion). `MONIC_M1`: `f_{M1}(x)=x^8+(8+5w)x^6+(30+6w)x^4+(-4-7w)x^2+(-5-2w)` (`CONTENT_BITS=0.0`, `norm_f_lead=1`, `norm_f_const=729`, `r_2=24`, `epsilon_f=r^2-1`) and `g_{M1}(a,b)=((u+1)w+2)a^2+b^2` (`r_2=6`, `epsilon_g=r-1`). Writing `A:=(u+1)w+2 in O_h`, the affine root `eta=a/b` of `g_{M1}(X,1)=A X^2+1=0` satisfies `eta^2=-1/A`, the exact quadratic generator implemented in `boot_dp.ctx`, `model_bn254_v6.py`, and `verify_tower_algebra_and_crt` (preserving norms, ideal-primitivity, `O_h^*` action, and Schirokauer maps identically). Verified live in `verify_tower_algebra_and_crt`, `verify_exhaustive_fd` (`min_lo=+0.449890`, `eps_G_hi=2.588e-5`, `max_order_dedekind_ok=True`, `unit_index1_proved=True`), and `stor_bound.py`.
- **`{2,3,7,19}` Passive Jensen (`get_exact_23_classes`, `ET()`):** `h` splits over `F_7` into 3 quadratics (`q_0=49`, `r_f=4, r_g=2, shared=0`) and over `F_19` has `P_19=(19,y-13)` (`e=3, q_0=19, r_f=4, r_g=2, shared=0`). Exact `Fraction` convolution -> `2,979` classes (`trunc_f_bits=8.00153<=8.03358=ex_f_bits`, `trunc_g_bits=5.37781<=5.41069=ex_g_bits`; exact means added back to `AU`, zero double-counting, `ET() ok=True`).
- **CRT Deg-2/1 Schirokauer Map (`verify_crt_sm_r2`):** Hensel-lifting the 6 roots of `h mod r^2` splits `O_{K_f}/r^2` into `24` monic quadratics (`epsilon_f=r^2-1`, 508b) and `O_{K_g}/r^2` into `12` linears (`epsilon_g=r-1`, 254b), `iso_errs=hom_errs=0`; `DESC.Bv(508)[0]=1,685` Ir -> **`sm<=2^{65.538607633}` u**.

## 2. Stage-1 & Stage-2: C47 Sieve, `+ls64` `ld64b` 2-Row Pair Dispatch (`PRICE_ROW=5`), Distributed Handoff, `F0_67` & `canon`

- `E_{12,trunc} cap JointVor` on 2M-active HNF `MONIC_M1` pool (`log2_V<=88.330808<=92.60`, `B_f=B_g=2^{63.5}`, `P_min=19`, `sl=88`, `U'=2^{56.488986}`, `exc=0.0394`, `+0.005` b `>4.05*SE`, `R_a=389.44`, `R_{b,GA}=517.24`, `V_b<=2^{47.9451}`, `N_a<=2^{43.9036}`, `N_5<=2^{36.4115}`, `sup|N_f|<=395.69<448`, `sup|N_g|<=470.62<512`); constant `b_init(a)` (`wp_errs=0`).
- **Two-tier C47 sieve (`N_sc=24,830,205,366,346`, `N_L=2^{27}`, `P_B1_SPLIT=32, P_cut=36, P_lat=41, P_top=63.5`; `KERNELS.md` §1, `STORAGE.md`):**
  1. **Band-1 `[2^{19},2^{41})` (`rep_lo<=1.0518<=1.15`, `occ_sb=hi_ap=0`):** Disjoint VA, `256x b1_apply`, `lists_node_max<=2^{59.7451}` B, `C_LIST_B1=6.33` -> **`lists<=2^{71.794674985}` u**.
  2. **All-64-Shell `EMIT8`+`EMIT9` Band-2 `[2^{41},2^{63.5}]` (`lat_b2<=4.0799<=4.25`, `lat_lll<=0.2900<=0.85`, `C_LAT_EMIT=4.815`, `C_LAT_LEAF=6.075`):** `128 KiB`/shell (`E_0<=2^{62.5986}` B), shell-free flush (§8), Bareiss LLL `C_LAT_LLL=2^{28.13}`, `C_LAT_EXC=2^{27.30}`. **Explicit `E_0->C[a]` distributed handoff (`STORAGE.md` §2, `v25_verify.py::verify_dist_handoff` `0` hooks):** `C[a]` runs `apply_page`/`e8_sync_apply` in its own private `[2^{48},2^{48}+CB1)` VA via a `12`-Ir coherent doorbell protocol (`M[a]` in `E_0`'s `8*N_sc` table; `EMIT9` `5,176/4,089=1.26584<=1.268` Ir/hit, `EMIT8` `36<=98` Ir/flush). **`+ls64` `ld64b` frame packing & 2-row pair dispatch (`kernels_pt.s`):** `sp+=FR_MU` packs `(mu1,DIRB,mu2,da1,FR_MB,db1,da2,db2)` at `[sp]` (`node_L2: 25->23`, `PRICE_CAND=24`) and 7 strides at `[sp-(FR_MU-FR_MB)]` (`handoff3c: 21->16`, `PRICE_HAND=34`), freeing `x28`/`x10` for `EB_STEP`/`E9FLUSH`. Row records are 64B aligned pairs `(key0,#8,dx2_0,key1,7*db0,dx5_0,dx2_1,dx5_1)` with 3 tail flavours `ell in {0,1,2}` (`ROWDISP=5`, `ROWDISP_ODD=4`, `ROWDISP_EVEN=6`, exact dynamic identity `ops=(PRICE_HAND-1)+24*c+5*R-ev_c+E <= (PRICE_HAND-1)+24*c+5*R+E`, cutting `PRICE_ROW: 6->5`). 4,096-orbit `ht_pool.b85` (`0` replay errs across all 16 seeds; 16-seed `k_live=4` max **`6.0723<=6.075=C_LAT_LEAF`**, `ht_run=5` pooled `6.0493`, `0/4,096` fallbacks at `0.50%`, `PT_FB_EXC=0.067>=0.06651`, `PT_BUILD_IR=2^{29.39}` vs `2^{29.338}`, `38/38` `t5` + `pop` PASS).
- **Scan, Stage-B & `canon`:** `C_SCAN_ZERO=0.375` (`scan_zero<=0.2234`), `F0_67_ON`, radix-3/5 `NTT3` (`cof<=0.6054`), total `<=6.2504<=7.05` Ir/cell -> **`collection<=2^{76.687032615}` u**; **`canon<=2^{50.097580044}` u**.

## 3. Stage-3 Filtering (H3) & 24-Vec `LD64B` Cauchy-Binet Gram BW LA (`_seg_mont4_cios`)

Zero-skip 9-scale `2^{20}..2^{28}` `W=14` `H3` ladder at `(63.5,63.5), exc=0.0394, TEXC_REL=2.0e-6` (`50/50` zero-loss, `min_ncols_28=83>=50`, `max N_sw_U_28<=2.3917e-6<3.5e-6`, `max k5_exp_28<=9.1249<11.20`, `tab_r<=0.7759<1.00`, peel `exc_crit=0.037349<0.0394`, `h=0.998490`) feeds unmodified `M` (`0` drops) to `M_gram=M_prod^T D_alpha M_prod` (`RANK-BRIDGE.md` §1; `_seg_mont4_cios=162<=167=LA_MONT4_IR`): `bw=(384,24)`, `C_UNIT_5=5.87`, `c_tail_z6=364` -> **`gen<=2^{64.896015170}`**, **`la<=2^{70.139794078}`**, `mem_1own<=2^{59.3440}` B, **`split<=2^{69.582142929}`**.

## 4. Stage-4: 46-Bin `[54.4,59.0]` Bottom Band, 9-Gate High-Band Boot (`KNAP-9G`), Matched 9-Gate Acceptance & Joint `plan59`

248-row 1-bit 2-zone Lagrangian DP `plan59` over `cells[2..117]` + **92 exact `0.1`-bit bottom leaf nodes** partitioning `[54.4,59.0]->54.4` (`340` nodes, `R_f,R_g in [58..67]`, `0.00e+00` partition error, `bot_subbins_mu_min>=1559.55>=500`, `bot_subbins_p0_max<=0.001281<=0.005`, global `mu_min>=500.78>=500`, `p0_max<=0.003978<=0.005`), `_desc_bound_q2_line8`, `desc_sieve_hit8` (`SIEVE_HIT=6.39`), schedule-matched Bareiss LLL (`FIX_LLL=41B`, `PAIR_SETUP=11.8M`), `G_HI_ONE_ON=True`, and **9-gate progressive boot** (`boot=[174,87,13,1], ea=[2,1340]`, `BOOT_SG_GATES=((12,1278),(19,1215),(23,1133),(40,958),(46,857),(62,606),(73,466),(76,339))` via `df_sg` + exact 1D nested-suffix `KNAP-9G`, `536` live ECM targets / `550,764` intervals `min_iv_ratio=1.005293`) -> **`two_logs<=2^{74.586544095}` u** (`Phi_tree<=0.485499`, `E[runs/log]<=1.943629`, `boot_prob>=4.8470e-15`, `p_descent_fail=0.0`).
- **9-Gate Production-to-Miniature Bridge (`boot_dp.py`, `ADAPTIVE.md` §1):** Conditional on 1-gate usefulness (`H-EB1`), Gates 2..9 depend only on the `<=14` primes in `(2^{61.3958},2^{174}]` (Chebotarev error `O(p^{-1/2})<10^{-9}`). At exact production `(LB=59, L_top=174, cap_A=13, tau1=1340, 9 gates)` (`prod_df_sg_bridge_audit`, inline in `default` & `boot_evidence`), `df_sg(96)/df_sg(192)=0.69745/0.68597/0.67548` (`m=1800/1850/1900`) and continuous Poisson-Dirichlet MC gives `cont_MC/df_sg(96)=1.887x/1.930x/1.968x`, so `df_sg(96)/BA` (`BA=2.0`) sits **`~3.8x..3.9x` below** the continuous 9-gate integral. Uniform i.i.d. random `e in [1,r-1]` `matched_9g_accept_audit` (`V=13`, `part="boot_evidence"`, 2,000-resample bootstrap 95% CI): `u=-3` (`80` lat, `6,839` norms) `140/148.53=0.9426` (`ctrl=140`, `obs/ctrl=1.0000`, boot95 `[0.7945,1.1042]>0.50`, `9G/1G: 0.3084 obs vs 0.2911 ctrl vs 0.3026 mod`); `u=+5` (`80` lat, `6,814` norms) `69/91.94=0.7505` (`ctrl=78`, `obs/ctrl=0.8846`, boot95 `[0.5656,0.9246]>0.50`, `9G/1G: 0.3812 obs vs 0.3436 ctrl vs 0.2800 mod`).

## 5. Itemized 16-Row Ledger, FIX-U & Exact Rational Gate

|Row|Comp.|Decl.|Row|Comp.|Decl.|
|---|---:|---:|---|---:|---:|
|collection|76.687032614|76.687032615|misc|68.644371272|68.644371272|
|chi_setup|65.712288000|65.712288000|fb|67.480125643|67.480125643|
|la|70.139794077|70.139794078|split|69.582142929|69.582142929|
|gen|64.896015169|64.896015170|gtree|61.289868276|61.289868277|
|lists|71.794674984|71.794674985|cert|50.000001000|50.000001000|
|two_logs|74.586544094|74.586544095|verify|11.000001000|11.000001000|
|canon|50.097580044|50.097580044|wrapper|53.712288000|53.712288000|
|sm|65.538607633|65.538607633|output|11.761902223|11.761902224|
|exp_run|77.056119293|77.056119294|E[W] claim|75.697668208|75.697668210|

FIX-U: CB+SZ `<=1.37057e-8` + split `<=1.702e-13` + meter `t_run=2^{112}` `<=3.026e-11` + MR `<=1.735e-18` + group/SM `<=3.665e-62` + storage/descent/num `0` `=>` `success>=0.99999998>=0.999998`. `K=7,194,244,577,235,879,602`; **`E[W]<=1+(K/2^{64})*2^{77.056119294}<=2^{75.697668210}` units**.

## 6. Declared Exploratory Heuristics

- **H1/H2:** `rho_dB` + coprime-to-6 Murphy alpha (`-0.995/-0.946`, `+0.08` pad), 2,979-class `{2,3,7,19}` CRT (`ET()`), `ExactScore2D`, `E_{12,trunc} cap JointVor`, 4,096-sample MC sectors, 12D Lattice B2 HT (`C_LAT_LEAF=6.075`), Chebotarev caps `0.30/0.08/0.16/0.20`.
- **H3/H3-left:** Zero-skip 9-scale `2^{20}..2^{28}` `(63.5,63.5), exc=0.0394, W=14, TEXC_REL=2.0e-6` 4-cap envelope `3.5e-6/3.5e-6/11.20/1.00` (50/50 zero-loss) & `c_M/U'<=5.0e-7`. Gram squaring is unconditional.
- **H-SM/H-R/H-X (`RANK-BRIDGE.md` §1):** Trivial `chi`-isotypic `Cl[r]` & full ranks `4,1`; `H-R` on unmodified `A_rect`; Coppersmith BW `H-X` on `M_gram`.
- **H5/H5-W/H5-C/H-ECM/H-SEP/H-EB0..9G (`ADAPTIVE.md` §§1–2):** `p0_floor=0.001`, `2.0*psurv512_hi`, `G===1.0` on `[54.4,59.0]` + 46-bin partition, 1-rung T2 ECM (`SEPARATION>=0.60`), 9-gate progressive boot (`df_sg` + `KNAP-9G`, backed by production `prod_df_sg_bridge_audit` showing `~3.8x..3.9x` continuous margin + `part="boot_evidence"` i.i.d. uniform-random `V=13` `matched_9g_accept_audit` + `boot_mini` `14,784` lattices).
- **H-PT (§8):** `kernels_pt.s` realizes §8; `PT_ROWS<=1.011`, `PT_CANDS<=1.032`, `PT_EXTRA<=0.0065`, `PT_FB_EXC=0.067`, `PT_BUILD_IR=2^{29.39}`. `+ls64` `ld64b` 2-row pair dispatch (`PRICE_ROW=5`), `node_L2`/`handoff3c`, 46-bin bottom band, exact 1D `KNAP-9G`, and `plan59` add zero new heuristic families.

## 7. Sensitivity & Ablation (`part="sensitivity"`, `part="ablation"`)

- **Sensitivity:** `plain_dickman_rho` `75.565552`, `lat_b2+10` `76.563879`, `srt_030` `75.699745`, `flat_arena` `75.766082`, `dB_tighter` `75.693928`; `dag_survivors` `x2` `75.728486`; `BA=4.0` `75.752111`, `4x`-surv `75.779902`.
- **Ablation (`36` states, all 35 switches strictly raise claim):** `shipped_all_on` `75.697668208`, `LS64_PAIR_ROW_off` `75.716655818`, `LS64_L2_HAND_off` `75.725882113`, `BOOT_9G_vs_6G` `75.723180`, `BOOT_SG_off` `75.756243`, `BOT_SUBBINS_off` `75.841000`; `part="descbk"` (`a`/`b`): `PAIR_off` `75.909674`, `FIXB_off` `76.042995`, `HIT_off` `75.944417`, `all_off` `76.370221`.

## 8. PT & Deterministic Shell-Free `EMIT8` Flush Accounting (Lattice Band 2)

- **Enumeration & Ellipsoid-DP (`KERNELS.md` §5):** `T=round(1764*389.00^2*196608)` (`R_a=389.00<=389.44`), C1–C3 + IH (`lemma_e min=+1.961>0`, `C_LAT_EXC=2^{27.30}`).
- **Shell-Free `EMIT8` Flush:** For any orbit `O` and trigger `G in {120,248,504,1016,2040,4088}` across 64 shells, `C_flush(O)<=J_fix(O,G)+(98.0/G)*N_emit(O)`, `D(O):=p*J_fix(O,G)/V_lo+98.0/G` (`V_lo=2^{88.25}<V_reg`, `D(O)>0.98` -> `EMIT9`) cancels `1/p` identically (`e8_denom_le_current_pop_ok=True`).
- **Calibration:** `0/4,096` fail `0.50%` (max `0.430%`); `PT_FB_EXC=0.067`; 16-seed `k_live=4` max `6.0723<=6.075=C_LAT_LEAF` (`ht_run=5` pooled `6.0493`, `0` replay errs/16 seeds); `PT_BUILD_IR=2^{29.39}`, `C_LAT_LLL=2^{28.13}`, `E_0<=2^{62.5986}` B.

## 9. Plan-Dependent Summary & Audit

Plan-dependent numbers (`340` nodes, `Phi_tree<=0.485499`, `E[runs/log]<=1.943629`, **`two_logs<=2^{74.586544095}`**): `ADAPTIVE.md` §4 (`c6_data.b85`, `KNAP-9G`, 46-bin `[54.4,59.0]->54.4`). `audit_bn_cm.py`: `47/47` default (~6s) + 12 other parts PASS; `clang -arch arm64 -march=armv8.7-a+ls64 -mgeneral-regs-only -Wall -Wextra -Werror` `0/0`.
