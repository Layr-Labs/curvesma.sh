# bn254-pairing-inversion (bn254-c6-v129-zero04-pi): Zero-`0.4` `(69,69)` `exc=0.400` STNFS, Janson LOO Stage-3.5 (`CT_CUT=54.0`), Pure k=1 Cantelli Descent & Strictly-`B[0]` `BA=64` Boot (`<= 2^{82.706732547}` u)

Track `bn254-pairing-inversion`. Input: `z=g^x` uniform in `G_T` (`g=e(P_0,Q_0)`, prime order `r`, identity `z=1_{G_T}` included); output any `(P,Q) in G_1 x G_2` satisfying `e(P,Q)=z` (`rules.md`, `target-profile.json`). Identity short-circuit: when `z=1_{G_T}` (`[1,0,...,0]`), output `(null,null)` (`(infinity,infinity)`) directly in `O(1)` work (`<=2^0` u); otherwise recover `x in [1,r-1]` via (6,2) STNFS, compute `P=P_0, Q=[x]Q_0` (`output<=2^{11.761902224}` u, `G2_OUTPUT_BOUND=69,456,896>=5,422,256` Ir live-verified in `verify_v43_descent` incl. subgroup check & canonical JSON encoding), and verify `e(P_0,[x]Q_0)==z` via optimal Ate pairing (`verify<=2^{11.000001000}` u `>=40,297,005` Ir, `KERNELS.md` §2). Unit: `C=20,000` scalar AArch64 integer instructions (`-march=armv8.7-a+ls64 -mgeneral-regs-only`, `simd=0`; disclosed `1`-Ir `FEAT_LSE`/`FEAT_LS64`, exploratory-v1 ISA). No SIMD/DC ZVA/fp64/TABM/C/`x18`; movement & 2-phase `E_0`/`C[a]` live-assembled (`STORAGE.md`); `p_num=0`. Self-contained (`proof/RANK-BRIDGE/STORAGE/KERNELS/ADAPTIVE.md` + `audit_bn_cm.py` + `zero04_verify.py`).

## 1. Tower, Algebra, `{2,3,7,19}` Passive Jensen & CRT SM

BN254: `u=4965661367192848881`, `p=36u^4+36u^3+24u^2+6u+1`, `r=36u^4+36u^3+18u^2+6u+1` (254b, `6|r-1`, `ord_r(p)=12`, `gcd(r,p^6-1)=1`). `C_6` tower `K_h=Q[y]/(h)` (`h=y^6-2y^5+y^4+2y^3-4y+3`, `w=-y^5+y^4-y^2-2y`, `norm_w=216`, `tau=Frob^{10}`; `O_h=ZK_NUM/3`, `disc=-184,832`, Dedekind-certified). `MONIC_M1`: `f_{M1}=x^8+(8+5w)x^6+(30+6w)x^4+(-4-7w)x^2+(-5-2w)` (`CONTENT_BITS=0.0`, `r_2=24`), `g_{M1}=((u+1)w+2)a^2+b^2` (`r_2=6`). Verified in `verify_tower_algebra_and_crt`, `verify_exhaustive_fd` (`min_lo=+0.449890`, `max_order_dedekind_ok`, `unit_index1_proved`), `stor_bound.py`. `{2,3,7,19}` Passive Jensen (`2,979` classes) ON. CRT SM (`verify_crt_sm_r2`, `1,685` Ir) -> **`sm<=2^{74.259565012}` u**.

## 2. Stage-1/2: C47 Sieve (`R_A_MAX=560, N_EMIT=20, PT_SPLIT=2^{60}`), `F_0` & Drain

- `E_{12,trunc} cap JointVor` 2M-active pool (`log2_V<=94.4022`, `B_f=B_g=2^{69.0}`, `P_min=19`, `sl=86`, `log2_U<=61.866369`, `exc=0.400`, `+0.005` b `>4.29*SE`, `Ra<=553.04`, `Rb_GA<=734.51`, `sup|N_f|<=419.98<448`, `sup|N_g|<=476.70<512`, `wp_errs=0`).
- **Band-1 `[2^{19},2^{40})` (`rep_lo<=0.9206<=1.15`):** `N_L=2^{27}`, `P_B1_SPLIT=31, P_cut=35`, disjoint VA, `256x b1_apply`, `b1c_row` (`21.13<=21.15`), `16x b1_row_sec` (`4.125<=4.13`), `lists_node_max<=2^{61.6409}` B, `C_LIST_B1=5.78` -> **`lists<=2^{73.683995511}` u**.
- **Band-2 `[2^{40},2^{69.0}]` (`lat_b2<=4.9922<=6.00`, `lat_lll<=0.0715<=3.50`, `C_LAT_EMIT=4.65`, `C_LAT_APPLY=1.30`, `C_LAT_LEAF=5.95`):** `N_sc=168.801T` (`Dw=48`), `N_EMIT=20`, `A5=2^{61}`, `R_A_MAX=560`, `DELTA=2.50%`, `E_0<=2^{63.9158}` B (`139,255` slots), 64-shell `EMIT8` (`V_lo=2^{92.45}`, `p>2^{64}` -> `EMIT9`), uniform `p<=2^{69}` 14-st `15/16` LLL (`<2^{26.83}`) & `E_min` DP (`<2^{28.17}`). 2-phase drain (`hooks=0`): `EMIT8` `4.0/25.25<=26.0`, `EMIT9` `e9_ir_per_hit<=1.2977<=1.30`. 2-tier PT (`PT_SPLIT=2^{60}`, `PT_CERT_IR=65,536`): 4,096-orbit `ht_pool.b85` + `pt_pop.py` (`pooled_bound<=5.5282<=5.95`, `pooled_bound_uniform_103<=5.6423<=5.95`, `0` errs, `1/4,096` fallback, stress `0.04456<=0.080`, `38/38` `t5` + `11/11` `pop`).
- **Scan, 32-Chunk `F_0` & `canon`:** `scan_zero<=0.2186`, `C_SRT_G_LEAF=26,400`, `F0_67_ON`, `F2_KS2=32`, `F2_CAP=207` (`F_0<=2^{63.3793}` B), `+ls64` NTT (`26.87`), `cof<=2.9179`, `per_cell_total<=9.1206<=15.00` Ir/cell -> **`collection<=2^{83.303538864}`**, **`canon<=2^{58.815158497}`**, **`machine_total<=2^{98.5395}` B `<2^{99}` B**.

## 3. Stage-3 `H3`, Gram BW LA & Janson LOO Stage-3.5 (`CT_CUT=54.0`)

- **66-Run `2^{23}..2^{30}` `H3` (`exc=0.400`, `TEXC_REL=2^{-17}`, `W=13.0<=19.5`):** 66/66 zero-loss (`min_ncols_30=263>=150`, `max_ratio<=0.8984`, `beta_K=6.824`, `max_rel_fit_err<=0.0323`, `NU_SW=NU_L=9.40e-6`, `K5=11.50` [`<=9.8619`], `tab_r<=0.7941`, `NC=3.20e-7` [`K_30<=2.5380e-7`], `exc_crit<=0.046023`, `peel_h<=0.898249`; `filtsim/l`, `filtsim/z`, `hx` at `69/69, exc=0.400`). Unmodified `M` -> `M_gram=M_prod^T D_alpha M_prod` (`RANK-BRIDGE.md`; `bw=(1024,32)`, `C_UNIT_5=5.87`, `c_tail_z6=364`, Gram setup `<=2^{60.4035}<2^{61}` Ir) -> **`gen<=2^{73.371820086}`**, **`la<=2^{81.246438348}`**, `mem_1own<=2^{62.2199}` B, **`split<=2^{79.554947292}`**, **`gtree<=2^{68.440375795}`**, **`log_reconstruct<=2^{54.908200855}`**.
- **Stage-3.5 Gate (`ADAPTIVE.md` §1):** Scans every `Z_6` (`tau`)-orbit `p<=2^{54.0}` (`<=2^{52.4237}` * `256` Ir -> `<=2^{46.1360}` u, charged `2^{47.0}` u -> **`cert<=2^{50.169925891}`**); aborts if any absent. **Soundness:** `missing===∅` `<54.0` (`G===0`, `CERT_FLOOR=K_OMIT=0`, `soundness_bad_F_pass_ub=0.0`), `G===1` on `(54.0,59.0]`, eliminating `0.4` & `H5-C`. **Unconditional LOO (`F_{-q} subseteq F(R)`) + exploratory Janson (`min_lam_core>=524.6537>=500`, declared `Delta/lam<=delta_J=3`):** `janson_d1<=6.046e-43`, `janson_d2<=5.894e-24`, `janson_d3<=1.854e-14<=1e-12`, fixed `delta_J=3` `-25%` `janson_075x<=2.503e-7<=1e-6` (`0` DAG shift), plus synthetic `(69/69, exc=0.400)` `filtsim`-model `F_rec` scan/LOO (`46` lower, `0` missing, mutant caught, `min_loo_hits=11`, `s_loo/core=0.9533`) & real algebraic `MONIC_M1` (`verify_genuine_monic_m1_h5c`).

## 4. Stage-4: Pure k=1 Cantelli DAG, Prod Child Geometry & `BA=64.0` Boot

`plan59` (`944` rows `R in [7..117]`) + 100 exact `0.1`-bit leaves (`[54.0,59.0]->54.0`, `bot_mu_min>=24,282.37`, `bot_p0_max<=0.000530`, `mu_min>=1,221.95>=1,000`, `p0_max<=0.006705<=0.01`, additive Cantelli `p0=min(1,0.0002+(1+0.125*mu)^{-1})`, strict `k=1` zero retry -> exact i.i.d. fresh-`e` Wald), `ADAPTIVE.md` §1:
- **Prod 254b Child Geometry (`verify_prod_bn254_child_transfer`):** `9/9` in-range (`>=54b`) strictly-decreasing prod 254b children (`6` `sq` `97b..204b->60b..70b` + `3` `boot B[0] 254b->55b,58b,66b`) pass `_isp`, roots, primitivity, parent provenance, divisibility, sublattice, Bareiss `9/10`, `min_shield_ratio>=12.087`, exact `R=4` discrete `6/6` `QBINS` (`min_modeled_rho_over_qbins_r4>=1.481`, mean `2.042x`), exact `0.5*` `R=32` (`min_modeled_rho_over_qbins_r32>=1.309`, mean `2.414x`), vs `2` non-decreasing controls (`68b->411b,426b`, `shield<=4.6e-9`, `planted_B0=True`, `cf_med>=+1,302.7`).
- **D1 & Zero-`H-PT` B2 (`kernels_desc.s`):** Exact `r_5` (`_D1_ROW_IR=152`, `116/116` `R=2..117`, `<=2^{79.99}` B). B2: 11-st `7/8` LLL (`PAIR_SETUP=23.35M`) + `kernels_desc.s` (real `.Ldx_3..11` nonzero-mask emulated: `max_ir_per_exact_node<=819.8<=1,960`, `clang -Werror 0/0`, `SIEVE_HIT=40.0`) + `exact_levels.py` `base-236` (`R<=117`, `54.0` cutoff; 20-base HT `<=29.80<=40.0`).
- **Strictly-`B[0]`-Only `BA=64.0` Boot (`C_LLL_EB=1.56B`, `FIX_LLL=41B`, `BOOT_ALPHA_G=0.0`):** `ea=[3,1360]` (`boot_root_bytes<=2^{63.1539}` B), gates `(26,1140)/(61,680)`, `sc=2 KNAP-SG`; 3-step `BA=64.0` bridge: 600-lat `boot_evidence` (`47.8x..61.8x` above `1/64`, pooled `56.5x`) + 512-lat prod 254b `B[0]` `prod_s20_audit` (`s16=16.85 vs 14.88`, `tail_s20>=55b: 1.667x`) + strictly-`B[0]`-only `verify_b0_only_boot_transfer` (`candidate_pool_size=1`, `236` `B[0]` `pooled_s16_ge_12b_over_rand>=0.956`, `pooled_s16_ge_20b_over_rand>=1.101`, `pooled_obs_over_mod>=1.2288`), `hsep_lcb95_bal>=0.8013`/`hsep_lcb95_pool>=0.8631` -> **`two_logs<=2^{81.847535288}`** (`two_dag<=81.788549`, `two_boot_exp<=77.205903`, `Phi_tree<=0.3127101`, `E[runs/log]<=1.454993`, `boot_prob>=3.0066e-17`, `p_descent_fail=0.0`; `BA=128`: `<=82.719099`; `4x` surv.: `<=82.740271`).

## 5. Itemized 17-Row Ledger, FIX-U & Exact Rational Gate

|Row|Comp.|Decl.|Row|Comp.|Decl.|
|---|---:|---:|---|---:|---:|
|collection|83.303538863|83.303538864|misc|76.833183177|76.833183177|
|chi_setup|65.712288000|65.712288000|fb|72.860285873|72.860285873|
|la|81.246438347|81.246438348|split|79.554947292|79.554947292|
|gen|73.371820086|73.371820086|gtree|68.440375794|68.440375795|
|lists|73.683995510|73.683995511|log_reconstruct|54.908200855|54.908200855|
|two_logs|81.847535287|81.847535288|cert|50.169925890|50.169925891|
|canon|58.815158497|58.815158497|verify|11.000001000|11.000001000|
|sm|74.259565012|74.259565012|wrapper|53.712288000|53.712288000|
|output|11.761902223|11.761902224|exp_run|84.065183631|84.065183632|
|—|—|—|E[W] claim|82.706732545|82.706732547|

FIX-U: CB+SZ `<=3.6462e-7` + split `<=1.7103e-10` + meter `t_run=2^{112}` `<=3.8975e-9` + S3.5 `<=1.0e-12` + MR `<=1.735e-18` + group/SM `<=4.422e-60` + storage/descent/num `0` `=>` `success>=0.999999631>=0.999998`. `K=7,194,244,577,235,879,602`; **`E[W]<=1+(K/2^{64})*2^{84.065183632}<=2^{82.706732547}` u**.

## 6. Declared Exploratory Heuristics

- **H1/H2:** `rho_dB` + alpha (`-0.995/-0.946`, `+0.08`), 2,979-class `{2,3,7,19}` CRT, `ExactScore2D`, `E_{12,trunc} cap JointVor`, 4,096 MC sectors, 12D B2 HT (`C_LAT_LEAF=5.95`), Chebotarev `0.30/0.08/0.16/0.20`.
- **H3/H3-left:** 8-scale `2^{23}..2^{30}` `(69,69), exc=0.400, W=13, W_row=19.5, TEXC_REL=2^{-17}` 4-cap `9.40e-6/9.40e-6/11.50/1.00` (66/66 zero-loss) & `c_M/U'<=3.20e-7` (Gram unconditional).
- **H-SM/H-R/H-X (`RANK-BRIDGE.md`):** Trivial `chi`-isotypic `Cl[r]`, ranks `4,1`; `H-R` on unmodified `A_rect`; BW `H-X` on `M_gram`.
- **Stage-3.5 & H5..H-EB3 (`ADAPTIVE.md`; ZERO `0.4`/`H5-C`, zero S4 `H-PT`):** Deterministic `G===0` `<54.0`, `G===1` on `(54.0,59.0]`; unconditional LOO `F_{-q} subseteq F(R)` + declared Janson `Delta/lam<=delta_J=3` (`janson_d3<=1.854e-14`, `-25%` `janson_075x<=2.503e-7`); strict `k=1` zero-retry additive-Cantelli DAG (`H5-W`: `Var<=8*mu` + `0.0002` LTP), `H5-B2` (`SIEVE_HIT=40.0`), T2 ECM (`SEPARATION>=0.60`), zero LLL abort (`C_LLL_EB=1.56B`), `H-EB0/H-EB1` (`BA=64.0`, strictly `B[0]`-only).
- **Stage-2 H-PT (NOT S4):** `kernels_pt.s` Stage-2 only (`PT_SPLIT=2^{60}`, `(1.5%,2.5%)`, `PT_FB_EXC=0.080`). LLL (`2^{26.83}`) & `E_min` DP (`2^{28.17}`) are deterministic WC for `p<=2^{69}`.

## 7. Sensitivity, Ablation & Verification

- **Sensitivity:** `plain_dickman_rho` `82.619935`, `lat_b2+10` `83.325343`, `srt_030` `82.709157`, `flat_shared_arena` `82.742044`, `dB_tighter` `82.631029`, **`zero04_075lam`** `82.706733` (`Phi_tree=0.31271`, fixed `delta_J=3` `janson_075x<=2.503e-7<=1e-6`); `dag_survivors` (`2x`) `82.706997`.
- **Ablation (`18`):** `shipped_all_on` `82.706732545`, `DESC_B1_6D6D_off` `83.328805073`, `BOUND_CELL_Q2_off` `82.848802275`, `BOT_SUBBINS_off` `82.816804000`, `F0_67_off` `82.709394751`, `PJ719_off` `82.705978533`, `KNAP_S4_off` `82.706732545`, `PT_off` `83.022018837`, `L_LA_off` `84.570397933`, `SM_CRT_off` `82.862615928`, `BOOT_3G_off` `82.967714863`, `BOOT_1CAND_CAP_off` `82.723611721`, `C47_RPN_off` `82.909853719`; **`descbk` (7/7):** `PAIR_off` `82.708173036`, `HIT_off` `82.837785186`, `FIXB_off` `83.043242273`, `all_off` `83.160016372`.
- **Verification:** `audit_bn_cm.py` default (27) + 58 replay parts (`diagnostics` 11/11 `~22.2s` 256 MiB Docker); `clang -Werror` `0/0` on all 3 `.s` files.
