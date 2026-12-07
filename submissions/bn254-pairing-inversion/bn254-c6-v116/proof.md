# bn254-pairing-inversion (v116): 512 KiB EMIT8 + ld64b Drain, +ls64 C28 NTT55, 50-Bit CRT Norms, SRT, b1c_row & Bareiss LLL (<= 2^75.622977131 u)

Track `bn254-pairing-inversion`. Input: `z` uniform in `G_T` (`g=e(P_0,Q_0)`, prime order `r`); recover `x in [0,r-1]` with `g^x=z` via (6,2) STNFS and output `(P_0,[x]Q_0)` (`<=5,422,256` Ir `<<2^{11.761903}` u; Ate verify `<=40,297,005` Ir `<2^{11.000001000}` u, `KERNELS.md` §3). Unit: `C=20,000` scalar AArch64 integer insns (`-march=armv8.7-a+ls64 -mgeneral-regs-only`, `simd=0`; disclosed `1`-Ir `FEAT_LSE` `STADDB`/`LDADD` & `FEAT_LS64` `LD64B`/`ST64B`, Normal Non-Cacheable, exploratory-v1 ISA assumption). No SIMD/DC ZVA/fp64/TABM/C/routers/`x18`; all movement & 2-phase `E_0`/`C[a]` drain live-assembled & charged (`STORAGE.md` §2); `p_num=0`. Self-contained (`audit_bn_cm.py`: `46/46` default `<8s`, `<54 KiB` stdout + 14 parts). Highlights: (a) `512 KiB` `EMIT8` + `ld64b` 16-owner `e8_scan16_trigger` (`1.4375` Ir/empty, `110.25<=112.0` Ir/flush, `2^{60}` B `EMIT9` slab `1.27619<=1.277`, `E_0<=2^{63.9929}` B, `C_LAT_LEAF=5.884`); (b) live `+ls64` kernels: centered C28 `NTT55` (`30.24`) + `U`-bit pack/unpack, 50b split-prime CRT norms (`4,316/5,401`), `_exact_sq8`+`_srt_mont_red8`+`_srt_bingcd8` (`24,220/21,850/19,500`), 16B-desc 2-row `b1c_row` (`15.13<=15.15`), `2x _exact_div1w` (`C_LAT_EXC=2^{24.95}`), 7/8-stage Bareiss LLL (`C_LAT_LLL=2^{27.77}`, `PAIR_SETUP=8.323M`), and `8x DB_F8` Citardauq (`0.171875+140/(0.7087*R)`); (c) zero-abort `B[0]`-only 3-gate boot (`P(Abort)===0`, `H-EB2` eliminated, `C_LLL_EB=1.56B` under `H-EB3`, `BA=4.0, D2=2.0, BOOT_ALPHA_G=0.0`).

## 1. Tower, Exact Algebra, `{2,3,7,19}` Passive Jensen & CRT Schirokauer Maps

BN254: `u=4965661367192848881`, `p=36u^4+36u^3+24u^2+6u+1` (254b), `r=36u^4+36u^3+18u^2+6u+1` (254b, `6|r-1`, `ord_r(p)=12`, `gcd(r,p^6-1)=1`). Totally complex `C_6` tower `K_h=Q[y]/(h(y))` (`h(y)=y^6-2y^5+y^4+2y^3-4y+3`, `w=-y^5+y^4-y^2-2y`, `norm_w=216`, `sigma(w)==w`, `tau=Frob^{10}`; maximal order `O_h` has integral basis `ZK_NUM/3`, `disc(O_h)=-184,832`, certified via Dedekind's criterion). `MONIC_M1`: `f_{M1}(x)=x^8+(8+5w)x^6+(30+6w)x^4+(-4-7w)x^2+(-5-2w)` (`CONTENT_BITS=0.0`, `norm_f_lead=1`, `norm_f_const=729`, `r_2=24`, `epsilon_f=r^2-1`) and `g_{M1}(a,b)=((u+1)w+2)a^2+b^2` (`r_2=6`, `epsilon_g=r-1`). Writing `A:=(u+1)w+2 in O_h`, the affine root `eta=a/b` of `g_{M1}(X,1)=A X^2+1=0` satisfies `eta^2=-1/A`, the exact quadratic generator implemented in `boot_dp.ctx`, `model_bn254_v6.py`, and `verify_tower_algebra_and_crt` (preserving norms, ideal-primitivity, `O_h^*` action, and Schirokauer maps identically). Verified live in `verify_tower_algebra_and_crt`, `verify_exhaustive_fd` (`min_lo=+0.449890`, `eps_G_hi=2.588e-5`, `max_order_dedekind_ok=True`, `unit_index1_proved=True`), and `stor_bound.py`.
- **`{2,3,7,19}` Passive Jensen (`get_exact_23_classes`, `ET()`):** `h` splits over `F_7` into 3 quadratics (`q_0=49`, `r_f=4, r_g=2, shared=0`) and over `F_19` has `P_19=(19,y-13)` (`e=3, q_0=19, r_f=4, r_g=2, shared=0`). Exact `Fraction` convolution -> `2,979` classes (`trunc_f_bits=8.00153<=8.03358=ex_f_bits`, `trunc_g_bits=5.37781<=5.41069=ex_g_bits`; exact means added back to `AU`, zero double-counting, `ET() ok=True`).
- **CRT Deg-2/1 Schirokauer Map (`verify_crt_sm_r2`):** Hensel-lifting the 6 roots of `h mod r^2` splits `O_{K_f}/r^2` into `24` monic quadratics (`epsilon_f=r^2-1`, 508b) and `O_{K_g}/r^2` into `12` linears (`epsilon_g=r-1`, 254b), `iso_errs=hom_errs=0`; `DESC.Bv(508)[0]=1,685` Ir -> **`sm<=2^{65.538607633}` u**.

## 2. Stage-1 & Stage-2: C47 Sieve, `512 KiB` `EMIT8`/`EMIT9`, `+ls64` Kernels & 2-Phase Drain

- `E_{12,trunc} cap JointVor` (`MONIC_M1`, `log2_V<=88.291537<=92.60`, `B_f=B_g=2^{63.5}`, `P_min=19`, `sl=88`, `U'=2^{56.488986}`, `exc=0.0387`, `R_a=388.56`, `R_{b,GA}=516.07`, `V_b<=2^{47.9254}`, `N_a<=2^{43.8839}`, `N_5<=2^{36.3951}`, `sup|N_f|<=395.53<448`, `sup|N_g|<=470.58<512`; `wp_errs=0`).
- **Two-tier C47 sieve (`N_sc=25,699,085,723,765`, `N_L=2^{27}`, `P_B1_SPLIT=31, P_cut=36, P_lat=41, P_top=63.5`, `DELTA=1.50%`; `KERNELS.md` §1, `STORAGE.md`):**
  1. **Band-1 `[2^{19},2^{41})` (`rep_lo<=1.0106<=1.15`, `occ_sb=hi_ap=0`):** Disjoint VA, `256x b1_apply`, 16B-desc 2-row `b1c_row` (`15.13<=15.15`), `16x b1_row_sec` (`4.125<=4.13`), `lists_node_max<=2^{59.6824}` B, `list_p1` (`3.2695`) + `32x list_b1_p2` (`2.5078`) -> `C_LIST_B1=5.78` -> **`lists<=2^{71.626598781}` u**.
  2. **All-64-Shell `512 KiB` `EMIT8`+`EMIT9` Band-2 `[2^{41},2^{63.5}]` (`lat_b2<=3.9418<=4.25`, `lat_lll<=0.1063<=0.85`, `C_LAT_EMIT=4.624`, `C_LAT_LEAF=5.884`, `(CW=26,PB=28,CW3=24,EB=26)`):** `512 KiB`-aligned `P_a` (`65,535` slots/owner, `E_0<=2^{63.9929}` B), shell-free flush (§8, `G in {64..32768}`), 7-stage `+ls64` Bareiss LLL **`C_LAT_LLL=2^{27.77}`** (`>=228,565,731`), 2x `_exact_div1w` **`C_LAT_EXC=2^{24.95}`** (`>=32,229,101`, `y=1,693`). **2-phase drain (`verify_dist_handoff`, `0` hooks, `e0_score_ram_mapped=False`):** `E_0` runs `ld64b` 16-owner `e8_scan16_trigger` (`1.4375` Ir/empty, `+83.0` Ir/triggered) + `C[a]` `e8_owner_drain+e8_sync_apply` (`110.25<=112.0` Ir/flush); `EMIT9` `e9_spill_push` (`17`, `2^{60}` B slab) + `e9_owner_drain` (`1.27619<=1.277` Ir/hit). **`+ls64`/`bfxil` PT+FP:** `node_L2` (`22`), `handoff3` (`32`), `body_3` (`17`), `body_4` (`75`), `ROWDISP=5/4/6`, `PT_BUILD_IR=2^{27.19}>=2^{27.188}`. 4,096-orbit `ht_pool.b85`: `0` errs/16 seeds, max **`5.8835<=5.884`**, `0/4,096` fail `1.50%`, stress `1.28%` `0.04981<=0.050`, `38/38` `t5` + `11/11` `pop` PASS.
- **Scan, Stage-B & `canon`:** `init4_u8`+`desc_scan8_u8` -> `C_SCAN_ZERO=0.208` (`scan_zero<=0.2160`); 50b CRT norms (`4,316<=4,320`, `5,401<=5,410`); `_exact_sq8`+`_srt_mont_red8`+`_srt_bingcd8` (`24,220/21,850/19,500`, `F0_67_ON`); `+ls64` NTT (`26.87`), C28 `r4_c28_hoist_tw_x16` (`30.24`), `U`-bit pack/unpack -> `cof<=0.4846`, total `<=5.7591<=7.05` Ir/cell -> **`collection<=2^{76.529664989}` u**; **`canon<=2^{50.071732417}` u**; **`sm<=2^{65.512745118}` u** (`<` §1 `2^{65.538607633}`).

## 3. Stage-3 Filtering (H3) & 24-Vec `LD64B` Cauchy-Binet Gram BW LA (`_seg_mont4_cios`)

Zero-skip 9-scale `2^{20}..2^{28}` `W=14` `H3` ladder at `(63.5,63.5), exc=0.0387, TEXC_REL=2.0e-6` (canonical 50-run seeds, **50/50** zero-loss, `min_ncols_all50=4`, `min_ncols_28=76`, `max_rel_fit_err=0.1300<0.15`, `beta=4.809>1.4`, `max N_sw_U_28<=2.3321e-6<3.5e-6`, `max k5_exp_28<=9.1687<11.20`, `tab_r<=0.7242<1.00`, peel `exc_crit=0.037352<0.0387`, `h=0.998490`) feeds unmodified `M` (`0` drops) to `M_gram=M_prod^T D_alpha M_prod` (`RANK-BRIDGE.md` §1; `_seg_mont4_cios=162<=167`): `bw=(384,24)`, `C_UNIT_5=5.87`, `c_tail_z6=364` -> **`gen<=2^{64.734773775}`**, **`la<=2^{70.139794078}`**, `mem_1own<=2^{59.3440}` B, **`split<=2^{69.488445520}`**.

## 4. Stage-4: Pure k=1 1,036-Node `plan59` + 46-Bin `[54.4,59.0]`, 8x Citardauq & Zero-Abort `B[0]`-Only 3-Gate Boot

- **1,036-Node `plan59` + 46-Bin `[54.4,59.0]` (`ADAPTIVE.md` §1):** `944` `0.25`-bit `L_top=175` rows (`lam=(4.0e26,4.5e26)`) + `92` bottom leaves (`G_HI_ONE_ON=True`, `bot_mu_min>=1559.55`, `bot_p0_max<=0.001281`, `mu_min>=500.51`, `p0_max<=0.003981`), 8x `DB_F8` Citardauq `_desc_bound_q2_line8` (`0.171875+140/(0.7087*R)`, live `134.609<=140.0`), `SIEVE_HIT=5.99`, `PAIR_SETUP=8.323M`, `FIX_LLL=41B`.
- **Zero-Abort `B[0]`-Only 3-Gate Boot (`BA=4.0, D2=2.0, BOOT_ALPHA_G=0.0`, `ADAPTIVE.md` §1):** Uncapped Bareiss LLL (`P(Abort)===0`, WC `40.69B<=41B`, `H-EB3` `E[lll_ir]<=1.56B`, 4,096 runs `mean=1.0561B`, `[0,41B]` envelope `1.5579B<=1.56B`). `v=B[0]` only (`4,028/4,096` prim, `H-EB2` eliminated, `pair_loss=0`). `boot=[175,91,13,1], ea=[2,1320]` (`x_EA=61.4167`, retained root `<=2^{58.9455}` B, peak `<=2^{61.9455}` B), 2 intermediate 1-rung T2 ECM gates `(24,1100.0)` & `(60,640.0)`, `sc=2` `KNAP-SG` + deferred Step B (`<=2^{58.074}`, charged `2^{59}`). Corroborated in `part='boot_evidence'` (`5/5` PASS: `prod_lll_eb_replay`, `prod_s20_512_audit` `0.9783`, matched `E_use` `u=-3/+5` `1.0280/0.7019`, `dp_quadrature_check` `cont_mc/df96=1.928..2.116`). -> **`two_logs<=2^{74.827866900}` u** (`two_dag<=74.274728`, `two_boot_exp<=73.177073`, `Phi_tree<=0.532624`, `E[runs/log]<=2.139602`, `boot_prob>=8.6241e-17`, `p_descent_fail=0.0`).

## 5. Itemized 16-Row Ledger, FIX-U & Exact Rational Gate

|Row|Comp.|Decl.|Row|Comp.|Decl.|
|---|---:|---:|---|---:|---:|
|collection|76.529664988|76.529664989|misc|68.613283550|68.613283551|
|chi_setup|65.712288000|65.712288000|fb|67.480125643|67.480125643|
|la|70.139794077|70.139794078|split|69.488445519|69.488445520|
|gen|64.734773774|64.734773775|gtree|61.180482828|61.180482829|
|lists|71.626598781|71.626598781|cert|50.000001000|50.000001000|
|two_logs|74.827866900|74.827866900|verify|11.000001000|11.000001000|
|canon|50.071732417|50.071732417|wrapper|53.712288000|53.712288000|
|sm|65.512745118|65.512745118|output|11.761902223|11.761902224|
|exp_run|76.981428215|76.981428216|E[W] claim|75.622977129|75.622977131|

FIX-U: CB+SZ `<=1.37057e-8` + split `<=1.595e-13` + meter `t_run=2^{112}` `<=2.874e-11` + MR `<=1.735e-18` + group/SM `<=2.267e-60` + storage/descent/num `0` `=>` `success>=0.99999998>=0.999998`. `K=7,194,244,577,235,879,602`; **`E[W]<=1+(K/2^{64})*2^{76.981428216}<=2^{75.622977131}` units**.

## 6. Declared Exploratory Heuristics

- **H1/H2:** `rho_dB` + coprime-to-6 Murphy alpha (`-0.995/-0.946`, `+0.08` pad), 2,979-class `{2,3,7,19}` CRT (`ET()`), `ExactScore2D`, `E_{12,trunc} cap JointVor`, 4,096-sample MC sectors, 12D Lattice B2 HT (`C_LAT_LEAF=5.884`), Chebotarev caps `0.30/0.08/0.16/0.20`.
- **H3/H3-left:** Zero-skip 9-scale `2^{20}..2^{28}` `(63.5,63.5), exc=0.0387, W=14, TEXC_REL=2.0e-6` 4-cap envelope `3.5e-6/3.5e-6/11.20/1.00` (50/50 canonical seeds) & `c_M/U'<=5.0e-7`. Gram squaring is unconditional.
- **H-SM/H-R/H-X (`RANK-BRIDGE.md` §1):** Trivial `chi`-isotypic `Cl[r]` & full ranks `4,1`; `H-R` on unmodified `A_rect`; Coppersmith BW `H-X` on `M_gram`.
- **H5..H-EB3 (`ADAPTIVE.md` §§1–2):** `p0_floor=0.001`, `D2=2.0` (`2.0*psurv512_hi`), `G===1.0` on `[54.4,59.0]`, 1-rung T2 ECM, `H-EB2` eliminated (`v=B[0]` only), `P(Abort)===0` (`H-EB3` `C_LLL_EB=1.56B`), 3-gate `BA=4.0, BOOT_ALPHA_G=0.0` on `E_use(N)`, corroborated in `boot_evidence` (`5/5` PASS).
- **H-PT (§8):** `kernels_pt.s` realizes §8 (`(CW=26,PB=28,CW3=24,EB=26)`, `DELTA=1.50%`); `PT_ROWS<=1.014`, `PT_CANDS<=1.032`, `PT_EXTRA<=0.011`, `PT_FB_EXC=0.050`, `PT_BUILD_IR=2^{27.19}`.

## 7. Sensitivity & Ablation (`part="sensitivity"`, `part="ablation"`)

- **Sensitivity:** `plain_dickman_rho` `75.493808`, `lat_b2+10` `76.505285`, `srt_030` `75.624701`, `flat_shared_arena` `75.693540`, `dB_tighter` `75.619051`.
- **Ablation (`38` states, all 37 switches strictly raise claim):** `shipped_all_on` `75.622977`, `BOOT_1CAND_CAP_off` `76.486324`, `BOOT_3G_off` `76.589069`, `BOT_SUBBINS_off` `75.779357`, `LLL_MS_off` `75.645171`, `EMIT8_448K_off` `75.654048`; `part="descbk"`: `PAIR_off` `75.908708`, `FIXB_off` `79.892576`, `OMEGA_off` `75.624853`, `all_off` `79.925811`.

## 8. PT & Deterministic Shell-Free `512 KiB` `EMIT8` Flush Accounting (Lattice Band 2)

- **Enumeration & Ellipsoid-DP (`KERNELS.md` §5):** `T=round(1764*388.56^2*196608)` (`R_a=388.56`), `(CW=26,PB=28,CW3=24,EB=26)`, C1–C3 + IH (`lemma_e min=+1.961>0`, `C_LAT_EXC=2^{24.95}`).
- **Shell-Free `512 KiB` `EMIT8` Flush (`e8_scan16_trigger` + `e8_owner_drain`):** For any orbit `O` and power-of-2 trigger `G in {64,128,256,512,1024,2048,4096,8192,16384,32768}` across 64 shells (`65,535` slots/owner, `512 KiB`-aligned `P_a&0x7ffff==0`), `E_0` scans `a_tab` in 16-owner `ld64b` groups with mask `0x7ffff&~(8*G-1)` (`23/16=1.4375` Ir/empty owner, `+83.0` Ir/triggered owner) and triggered `C[a]` run `e8_owner_drain+e8_sync_apply` (`110.25<=112.0` Ir fixed/flush). Thus `C_flush(O)<=J_fix(O,G)+(112.0/G)*N_emit(O)`, `D(O):=p*J_fix(O,G)/V_lo+112.0/G` (`V_lo=2^{88.20}<V_reg`, `D(O)>1.025` -> `EMIT9`) cancels `1/p` identically (`e8_denom_le_current_pop_ok=True`).
- **Calibration:** `0/4,096` fail `1.50%` (max `1.35%`); stress `1.28%` (`5/4,096`, `0.04981<=0.050=PT_FB_EXC`); 16-seed `k_live=4` max `5.8835<=5.884=C_LAT_LEAF` (`ht_run=5` pooled `5.8614`, `0` errs/16 seeds); `PT_BUILD_IR=2^{27.19}` (`ht_run=5` `27.188`), `C_LAT_LLL=2^{27.77}`, `E_0<=2^{63.9929}` B.

## 9. Plan-Dependent Summary & Audit

Plan-dependent numbers (`1,036` nodes, `BA=4.0`, `D2=2.0`, `BOOT_1CAND_CAP_ON=True`, `C_LLL_EB=1.56B`, `P(Abort)===0`, `BOOT_3GATE_ON=True`, `BOOT_ALPHA_G=0.0`, `boot=[175,91,13,1]`, `ea=[2,1320]`, `Phi_tree<=0.532624`, `E[runs/log]<=2.139602`, **`two_logs<=2^{74.827866900}`**): `ADAPTIVE.md` §4 (`c6_data.b85`, `sc=2` `KNAP-SG`, `0.25`-bit `L_top=175` `plan59` + 46-bin `[54.4,59.0]->54.4`). `audit_bn_cm.py`: `46/46` default (`<8s`, `<54 KiB` stdout) + 14 other parts PASS; `clang -arch arm64 -march=armv8.7-a+ls64 -mgeneral-regs-only -Wall -Wextra -Werror` `0/0`.
