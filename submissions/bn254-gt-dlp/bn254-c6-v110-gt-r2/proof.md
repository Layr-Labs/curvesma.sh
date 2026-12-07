# bn254-gt-dlp (`v110-gt-r2`): Deep64 4,096-Orb HT, `+ls64` R8 NTT, 6D+6D Stage-4 B1 & 9-Gate `KNAP-9G` (`<= 2^75.482702942` u)

Track `bn254-gt-dlp`. Input: uniform `z in G_T` (`g=e(P_0,Q_0)`, prime order `r`); return `x in [0,r-1]` with `g^x=z` as JSON `{"x":"<64 lowercase hex>"}` via (6,2) STNFS. Verification `g^x==z` in `G_T subset F_p[W]/(W^{12}-18W^6+82)` via 254-bit square-and-multiply takes `<=508` `F_{p^{12}}` products (`m_{12}=75*MONT5+6875=28,325` Ir, `MONT5=286`) + equality/JSON `<=14,394,100` Ir (`719.705` u `<2^{11.000001}` u in `verify`; `wrapper<=2^{53.712288}` u); no pairing preimage is computed (§9). Unit: `C=20,000` scalar AArch64 integer instructions (`-march=armv8.7-a+ls64 -mgeneral-regs-only`, `simd=0`); disclosed `1`-Ir scalar atomics: `FEAT_LSE` `STADDB`/`LDADD` & `FEAT_LS64` `LD64B`/`ST64B` (`1` Ir is an explicit exploratory-v1 ISA assumption). No SIMD/DC ZVA/fp64/TABM/C/routers/`x18`; all movement charged (`STORAGE.md` §2); `p_num=0`. Self-contained (`48/48` default, 12 other parts). Every premise used is stated here; no prior verdict or score is a premise.

## 1. Tower, Exact Algebra, `{2,3,7,19}` Passive Jensen & CRT SM

BN254: `u=4965661367192848881`, `p=36u^4+36u^3+24u^2+6u+1` (254b), `r=36u^4+36u^3+18u^2+6u+1` (254b, `6|r-1`, `ord_r(p)=12`, `gcd(r,p^6-1)=1`). Totally complex `C_6` tower `K_h=Q[y]/(h(y))` (`h=y^6-2y^5+y^4+2y^3-4y+3`, `w=-y^5+y^4-y^2-2y`, `norm_w=216`, `sigma(w)=w`, `tau=Frob^{10}`; `O_h` basis `ZK_NUM/3`, `disc(O_h)=-184,832`, Dedekind-certified). `MONIC_M1`: `f_{M1}(x)=x^8+(8+5w)x^6+(30+6w)x^4+(-4-7w)x^2+(-5-2w)` (`CONTENT_BITS=0`, `r_2=24`, `epsilon_f=r^2-1`), `g_{M1}(a,b)=((u+1)w+2)a^2+b^2` (`r_2=6`, `epsilon_g=r-1`). Verified live: `verify_tower_algebra_and_crt`, `verify_exhaustive_fd` (`min_lo=+0.449890`, `eps_G_hi=2.588e-5`, `max_order_dedekind_ok=unit_index1_proved=True`), `stor_bound.py`.
- **`{2,3,7,19}` PJ (`ET()`):** `2,979` exact `Fraction` classes (`trunc_f=8.00153<=8.03358`, `trunc_g=5.37781<=5.41069`).
- **CRT SM (`verify_crt_sm_r2`):** Hensel-lifted `h mod r^2` splits `O_{K_f}/r^2` (24 quads) & `O_{K_g}/r^2` (12 linears), `iso_errs=hom_errs=0`, `DESC.Bv(508)[0]=1,685` Ir -> **`sm<=2^{65.512745118}` u**.

## 2. Stages 1–2: C47 Sieve, Deep64 4,096-Orb HT, `+ls64` R8 NTT & `canon`

- `E_{12,trunc} cap JointVor` on 2,000,000-active HNF pool (`log2_V<=88.2916<=92.60`, `B_f=B_g=2^{63.5}`, `P_min=19`, `sl=88`, `U'=2^{56.488986}`, `exc=0.0387`, `+0.005`b `>4.05*SE`, `R_a=388.56`, `R_{b,GA}=516.07`, `sup|N_f|<=395.53<448`, `sup|N_g|<=470.58<512`).
- **Band-1 `[2^{19},2^{41})` (`N_sc=25,699,085,723,765`, `N_L=2^{27}`, `P_B1_SPLIT=31, P_cut=36, P_lat=41`, `rep_lo<=1.0305<=1.15`, `occ_sb=hi_ap=0`):** Disjoint VA, `256x b1_apply` (`1.251`), `lists_node_max<=2^{59.6824}` B, `C_LIST_B1=5.78` (`5.7773`) -> **`lists<=2^{71.626598781}` u**.
- **Band-2 `[2^{41},2^{63.5}]` (`lat_b2<=3.9245<=4.25`, `lat_lll<=0.1459<=0.85`, `C_LAT_LEAF=5.865`):** 64-shell `448 KiB` `EMIT8`+`EMIT9` 2-phase drain (`E_0<=2^{63.9505}` B, `V_lo=2^{88.20}`, `D(O)>1.02` -> `EMIT9`, `e8_denom_le_current_pop_ok=True`), `+ls64` Bareiss `Deep64` LLL (`C_LAT_LLL=2^{27.90}>=248,829,182`), `C_LAT_EXC=2^{27.30}`, 4,096-orb `ht_pool.b85` pooling `ir` (`5.7349+/-0.0234`) & `ceil(gauss*16)/16` (`1.8416+/-0.0191`) (`0` replay errs, `pooled_bound=5.8640<=5.865`, `0/4,096` fallbacks at `1.25%`/`1.50%`, max `1.23662%` at `ht_run=5`, `PT_FB_EXC=0.043`), `PT_BUILD_IR=2^{27.19}` (`T=round(1764*388.56^2*196608)`, `lemma_e min=+1.961`, `38/38` `t5` + `11/11` `pop` mutants).
- **Scan, Stage-B (`+ls64` R8 `sqrt(2)` 4-Tier NTT, `F0_67_ON`) & `canon`:** `C_SCAN_ZERO=0.208` (`scan_zero<=0.2160`); `L_g=8`, `L_f=51`, `NTT_R8_TIERS_ON` (`26.20/26.52/27.90/44.20`, `0` errs) -> `cof<=0.5233`, total `<=5.8401` Ir/cell -> **`collection<=2^{76.549809739}` u**; **`canon<=2^{50.071732417}` u**.

## 3. Stage-3 Filtering (H3) & 24-Vec `LD64B` Cauchy-Binet Gram BW LA

Zero-skip 9-scale `2^{20}..2^{28}` `W=14` `H3` ladder (`(63.5,63.5), exc=0.0387, TEXC_REL=2.0e-6`, **44/44** zero-loss, `min_ncols_28=76>=50`, `max rel_fit_err=0.13<0.15`, peel `exc_crit=0.037352<0.0387`, `h=0.998490`) feeds unmodified `M` (`0` drops) to `M_gram=M_prod^T D_alpha M_prod` (`RANK-BRIDGE.md`; `_seg_mont4_cios=162<=167`, `bw=(384,24)`, `C_UNIT_5=5.87`, `c_tail_z6=364`) -> **`gen<=2^{64.715243370}`**, **`la<=2^{70.139794078}`**, `mem_1own<=2^{59.3440}` B, **`split<=2^{69.385501617}`**. Live `filtsim` (`2^{17},2^{18}`) checks `(64,64)` monotonicity; `(63.5,63.5)` caps rest on the stored ladder above.

## 4. Stage-4 Descent: 6D+6D `K=64` B1, 944-Row `plan59`, 46-Bin Bottom & 9-Gate `KNAP-9G`

944-row `0.25`b `plan59` + 92 exact `0.1`b bottom leaves `[54.4,59.0]->54.4` (`0.00` part. err, `1,036` nodes, `p0_floor=0.001`, `mu_min>=500.51>=500`, `p0_max<=0.003981<=0.005`), incremental 6D+6D `K=64` Band-1 (`DESC_B1_6D6D_ON`, `0` errs), Citardauq `_desc_bound_q2_line8`, `desc_sieve_hit8` (`SIEVE_HIT=5.99`), `+ls64` Bareiss LLL (`FIX_LLL=35.8B>=35,743,665,310`, `C_LAT_LLL=2^{27.90}>=248,829,182`, `PAIR_SETUP=10.57M>=10,559,630`), 9-gate progressive 1-rung T2 ECM boot over all 144 candidates (`boot=[175,91,14,1], ea=[2,1320], n_A=168.9583`, 8 gates `((12,1278)..(76,339))`, `df_sg` + exact 1D nested-suffix `0.5`b `KNAP-9G`, `boot_evidence` `u=-3:[0.4872,0.7934]`, `u=+5:[0.3462,0.6265]`, `min_iv_ratio=1.005328`), `boot_mini5a/5b` (`14,784` lat `0` err), `G_HI_ONE_ON` (`ADAPTIVE.md`) -> **`two_logs<=2^{73.948844078}` u** (`two_dag<=73.462697`, `two_boot_exp<=72.143289`, `Phi_tree<=0.471159`, `E[runs/log]<=1.890927`, `boot_prob>=3.8594e-15`, `p_descent_fail=0`).

## 5. Itemized 15-Row Ledger (`bn254-gt-dlp`), FIX-U & Exact Rational Gate

|Row|Comp.|Decl.|Row|Comp.|Decl.|
|---|---:|---:|---|---:|---:|
|collection|76.549809739|76.549809739|misc|68.613300045|68.613300045|
|chi_setup|65.712288000|65.712288000|fb|67.480125643|67.480125643|
|la|70.139794077|70.139794078|split|69.385501617|69.385501617|
|gen|64.715243370|64.715243370|gtree|61.143948316|61.143948317|
|lists|71.626598781|71.626598781|cert|50.000001000|50.000001000|
|two_logs|73.948844077|73.948844078|verify|11.000001000|11.000001000|
|canon|50.071732417|50.071732417|wrapper|53.712288000|53.712288000|
|sm|65.512745118|65.512745118|—|—|—|
|exp_run|76.841154026|76.841154027|E[W] claim|75.482702940|75.482702942|

FIX-U: CB+SZ `<=1.37057e-8` + split `<=1.486e-13` + meter `t_run=2^{112}` `<=2.611e-11` + MR `<=1.735e-18` + group/SM `<=4.5e-62` + storage/descent/num `0` `=>` `success>=0.99999998>=0.999998` (`0` filt-cap term conditional on `H3`). `K=7,194,244,577,235,879,602` (`K/2^{64}*0.999998>=0.39`, `(K-1)/2^{64}*0.999998<0.39`); **`E[W]<=1+(K/2^{64})*2^{76.841154027}<=2^{75.482702942}` u** (`37741351471/500000000`).

## 6. Declared Exploratory Heuristics

- **H1/H2:** `rho_dB` + coprime-to-6 Murphy alpha (`-0.995/-0.946`, `+0.08` pad), 2,979-class `{2,3,7,19}` CRT, `ExactScore2D`, uniform `E_{12,trunc} cap JointVor`, 4,096-sample MC sectors, 12D Lattice B2 HT (`C_LAT_LEAF=5.865`), Chebotarev caps `0.30/0.08/0.16/0.20`.
- **H3/H3-left:** 9-scale `2^{20}..2^{28}` `(63.5,63.5), exc=0.0387, W=14, TEXC_REL=2.0e-6` 4-cap envelope `3.5e-6/3.5e-6/11.20/1.00` (44/44 zero-loss) & `c_M/U'<=5.0e-7`. Gram nonsingularity needs only `H-R`.
- **H-SM/H-R/H-X (`RANK-BRIDGE.md`):** Trivial `chi`-isotypic `Cl[r]`, full ranks `4,1`; `H-R` on unmodified `A_rect`; Coppersmith BW `H-X` on `M_gram`.
- **H5/H5-W/H5-C/H-ECM/H-SEP/H-EB0..9G (`ADAPTIVE.md`):** `p0_floor=0.001`, `2.0*psurv512_hi`, `G===1.0` on `[54.4,59.0]`, 1-rung T2 ECM (`SEPARATION>=0.60`), 9-gate boot (`H-EB0-9G`, `BA=2.0, D2=2.0`, 144 cands).
- **H-PT:** `kernels_pt.s` realizes PT (`PT_ROWS=1.013, PT_CANDS=1.027, PT_EXTRA=0.011, PT_FB_EXC=0.043, PT_BUILD_IR=2^{27.19}`). `Deep64` LLL, `+ls64` R8 NTT, 6D+6D `K=64` Stage-4 B1, `+ls64` Bareiss LLL, 46-bin bottom band, `0.5`b `KNAP-9G`, 2-phase `448 KiB` `EMIT8`, `F0_67_ON`, `G===1.0`, PJ, `canon`, Gram BW, CRT SM add zero new premises.

## 7. Sensitivity, Ablation & GT I/O Bridge (`wrapper`, `verify`)

- **Sensitivity:** `plain_dickman_rho` `75.339000`, `lat_b2+10` `76.430883`, `srt_030` `75.484603`, `flat_arena` `75.560281`, `dB_tighter` `75.478376`; `dag_survivors` `x2` `75.509893`; `BA=4.0` `75.537198`, `4x`-surv `75.540342`.
- **Ablation (`43` states, 42/42 raise claim):** `shipped_all_on` `75.482702940`, `DEEP64_LLL_off` `75.488146021`, `NTT_R8_TIERS_off` `75.488397018`, `DESC_B1_6D6D_off` `75.551925437`, `BOOT_9G_vs_6G` `75.496735887`, `BOOT_SG_off` `75.506313983`, `KNAP_S4_off` `75.484390135`, `LLL_MS_off` `75.491905029`, `EMIT8_448K_off` `75.520310038`, `BOT_SUBBINS_off` `75.561739636`, `BOUND_CELL_Q2_off` `75.602618358`, `v75_all_off` `75.822208364`; `descbk`: `PAIR_off` `75.752850`, `FIXB_off` `75.952932`, `HIT_off` `75.573969`, `all_off` `76.204653`.
- **GT I/O Bridge:** `z,g` in `F_p[W]/(W^{12}-18W^6+82)`; Cantor-Zassenhaus finds `w_0` (`<2^{40}` Ir) mapping `z,g` once (`wrapper`). Each descent randomizes by fresh `e` (`z*g^e<=14,394,100` Ir, inside `FIX_LLL` slack `35.8e9-35,743,665,310` Ir) -> `x=(l(z*g^e)*l(g)^{-1}-e) mod r`; `verify` checks `g^x==z`. Submitter checks: `48/48` default, 12 other parts PASS; `clang -arch arm64 -march=armv8.7-a+ls64 -mgeneral-regs-only -Wall -Wextra -Werror` `0/0`.
