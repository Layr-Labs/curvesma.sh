# bn254-gt-dlp (`v106-gt`): Zero-`0.4` Poisson 2-Core Survival, 57-Bin Bottom Band, Unified 2-Stage Bareiss LLL & `+ls64` Kernels (`<= 2^79.905544896` u)

Track `bn254-gt-dlp`. Input: uniform `z in G_T` (`g=e(P_0,Q_0)`, prime order `r`); under `H1..H5-C, H-SM, H-R, H-X, H-PT & H-EB0..9G`, return `x in [0,r-1]` with `g^x=z` as JSON `{"x":"<64 lowercase hex>"}` via (6,2) STNFS. Verification `g^x==z` takes `<=508` `F_{p^{12}}` products (`28,325` Ir, `MONT5=286`) + eq/JSON `<=14,394,100` Ir (`<2^{11.000001}` u in `verify`; `wrapper<=2^{53.712288}` u); `z=1` returns `x=0` (§10). Unit: `C=20,000` scalar AArch64 Ir (`-march=armv8.7-a+ls64 -mgeneral-regs-only`, `simd=0`; 1-Ir `FEAT_LSE`/`FEAT_LS64` exploratory-v1 ISA; no SIMD/DC ZVA/fp64/TABM/C/routers/`x18`; all movement & barriers charged; `p_num=0`). Self-contained (`43/43` default, `9/9` `replay`, 13 other parts); reconciles below-cutoff Poisson 2-core survival (`Ec=6`, zero `0.4`, zero `C<100`, zero skips), unified 2-stage Bareiss LLL (`FIX_LLL=41B`), and `e8_sync_apply` `mov x19, x23` (zero verifier register injection). Sibling of `bn254-c6-v106`. No prior verdict is a premise.

## 1. Tower, Exact Algebra, `{2,3,7,19}` Passive Jensen & CRT Schirokauer Maps

BN254: `u=4965661367192848881`, `p=36u^4+36u^3+24u^2+6u+1` (254b), `r=36u^4+36u^3+18u^2+6u+1` (254b, `6|r-1`, `ord_r(p)=12`, `gcd(r,p^6-1)=1`). Totally complex `C_6` tower `K_h=Q[y]/(h(y))` (`h(y)=y^6-2y^5+y^4+2y^3-4y+3`, `w=-y^5+y^4-y^2-2y`, `norm_w=216`, `sigma(w)==w`, `tau=Frob^{10}`; `O_h` basis `ZK_NUM/3`, `disc(O_h)=-184,832`, Dedekind-certified). `MONIC_M1`: `f_{M1}(x)=x^8+(8+5w)x^6+(30+6w)x^4+(-4-7w)x^2+(-5-2w)` (`CONTENT_BITS=0.0`, `norm_f_lead=1`, `norm_f_const=729`, `r_2=24`, `epsilon_f=r^2-1`), `g_{M1}(a,b)=((u+1)w+2)a^2+b^2` (`r_2=6`, `epsilon_g=r-1`), `A:=(u+1)w+2`, `eta^2=-1/A`. Verified live in `verify_tower_algebra_and_crt`, `verify_exhaustive_fd` (`min_lo=+0.449890`, `eps_G_hi=2.588e-5`, `max_order_dedekind_ok=True`, `unit_index1_proved=True`), `stor_bound.py`.
- **`{2,3,7,19}` Passive Jensen (`ET()`):** `F_7` (`q_0=49, r_f=4, r_g=2`), `F_19` (`e=3, q_0=19, r_f=4, r_g=2`); `2,979` exact `Fraction` classes (`trunc_f=8.00153<=8.03358`, `trunc_g=5.37781<=5.41069`, `ET() ok=True`).
- **CRT SM mod `r^2` (`verify_crt_sm_r2` + `+ls64` `seg_cios_gen`):** `24` quad (508b) + `12` lin (254b), `iso_errs=hom_errs=0`, `DESC.Bv(508)[0]=1,456` Ir -> **`sm<=2^{68.847194953}` u**.

## 2. Stage-1 & Stage-2: C47 Sieve, 128 KiB `EMIT8`, `+ls64` Signed NTT & `C_SCAN_ZERO=0.198`

- `E_{12,trunc} cap JointVor` on 2,000,000-active HNF `MONIC_M1` pool (`log2_V<=92.966459<=93.0`, `B_f=B_g=2^{64.0}`, `P_min=19`, `sl=88`, `U'=2^{56.977397}`, `exc=0.320`, `+0.005` b `>4.02*SE`, `R_a=509.01<510`, `R_{b,GA}=676.05<685`, `V_b<=2^{50.2629}`, `N_a<=2^{46.2214}`, `N_5<=2^{38.3430}`, `sup|N_f|<=414.23<448`, `sup|N_g|<=475.25<512`). Constant `b_init(a)` (`eb=0.020`, `wp_errs=0`).
- **Two-tier C47 sieve (`N_sc=93,642,510,861,597`, `N_L=2^{28}`, `P_B1_SPLIT=32, P_cut=36, P_lat=41, P_top=64.0`, `DELTA=0.015`; `KERNELS.md` §1, `STORAGE.md`):**
  1. **Band-1 `[2^{19},2^{41})` (`rep_lo<=0.9546`, `occ_sb=hi_ap=0`):** Disjoint VA, `256x b1_apply` (`1.251`), `list_p1` (`3.2695`)+`32x list_b1_p2` (`2.5078`)=`5.7773<=5.78`, `b1_row_sec` (`4.125`), `b1c_row` (`21.125`), `32,209,921<=2^{28}` shards, `lists_node_max<=2^{60.9195}` B -> **`lists<=2^{73.937603271}` u**.
  2. **128 KiB All-64-Shell `EMIT8`+`EMIT9` Band-2 `[2^{41},2^{64.0}]` (`lat_b2<=3.6778`, `lat_lll<=0.0070`, `C_LAT_LEAF=5.390`):** `128 KiB`/shell (`F_s=16,375`, `64 KiB` stride, `E_0<=2^{63.6986}` B), `emit8_lazy_flush` (`2.375<=2.38`) -> `bl e8_sync_apply` (`mov x19, x23`, zero verifier register injection, `F_fl=98.0`), `ld64b` FP enum (`fp_pinned_regs_ok=True`), `node_L2` (`23`), `handoff3` (`31`), Bareiss LLL (`C_LAT_LLL=2^{27.85}>=241.75M`), `C_LAT_EXC=2^{26.15}>=73.79M`, 4,096-orbit `ht_pool.b85` at `R_a=509` (`0/16` errs, 16-seed max `5.3869` (`k_live=4`) / `5.3724` (`k_live=8`) `<=5.390`, `ht_run=5` `5.3742`/`5.3693`, `0/4,096` fallbacks at `1.50%`, stress gate `1.05%` `6>=5` events -> `PT_FB_EXC=0.049>=0.04764`; `PT_ROWS=1.017`, `PT_CANDS=1.043`, `PT_EXTRA=0.0115`, `PT_BUILD_IR=2^{27.41}`, `38/38` `t5` + `11/11` `pop` mutants).
- **Scan, Stage-B (`+ls64` Signed NTT + `F0_67`) & `canon`:** `C_SCAN_ZERO=0.198` (`scan_zero<=0.2154`), `g`-SRT `L_g=8`, `f`-SRT `L_f=51` (`F0_67_ON`), `+ls64` signed Shoup NTT (`r4<=28.27`, `pwise=6.0`, `ntt2<=48`, `ntt3<=91`, `r3=30, r5=67`; unsigned `>2^{53}` `133/136/258`) -> `cof<=0.5945`, total `<=5.4491` Ir/cell -> **`collection<=2^{81.124738257}` u**; **`canon<=2^{53.605877067}` u**.

## 3. Stage-3 Filtering (H3) & 24-Vec `LD64B` Cauchy-Binet Gram BW LA (`_seg_mont4_cios`)

Zero-skip 9-scale `2^{20}..2^{28}` `W=20, W_ROW=26.0` `H3` ladder at `(64.0,64.0), exc=0.320, TEXC_REL=2.0e-6` (`nf=383.52, ng=464.83`, **50/50** zero-loss, strictly monotone on `N_sw_U`, `N_l_U`, `ncols_U`, `max_ratio=0.6048<1.0`, `ncols_pow_r2=0.99624>=0.98`, `min_ncols_all50=2`, `min_ncols_28=12>=10`, `N_sw_U_28<=2.0788e-6<2.6e-6`, `k5_exp_28<=11.4851<14.0`, `tab_r<=0.8156<1.00`, zero-cutoff `EK()` `exc_crit=0.115088<0.320`, `peel_h=0.992482`) feeds unmodified `M` (`0` drops, `N_M<=2.6e-6 U'`, `c_M<=2.0e-7 U'`, `W<=26.0`) to `M_gram=M_prod^T D_alpha M_prod` (`RANK-BRIDGE.md` §1; `_seg_mont4_cios=162<=167`, `bw=(384,24)`, `C_UNIT_5=5.87`, `c_tail_z6=364`) -> **`gen<=2^{63.963386270}`**, **`la<=2^{69.713184799}`**, `mem_1own<=2^{59.3138}` B, **`split<=2^{73.211919158}`**. Miniature `2^{17}/2^{18}` replays (`replay`, `filtsim`) run `(64,64), exc_mini=0.38, W_target=22` as finite-size monotonicity checks only; `(64,64), exc=0.320, W=20` rests on the stored 50-run `2^{20}..2^{28}` ladder.

## 4. Pure k=1 Boole + Wald 9-Gate Boot (`sc=2` `KNAP-9G`), Poisson 2-Core `<2^{53.3}` Model, 57-Bin Bottom Band & Unified Bareiss LLL

480-row `0.5`-bit `plan59` + **57-bin `0.1`-bit bottom band `[53.3,59.0]->53.3`** (`114` leaves, `BOT_RF in [71..89]`, `BOT_RG in [71..91]`, `G===1.0`, `bot_part_err=0.0`, `594` nodes, `p0_floor=0.001`, `mu_min>=529.59`, `p0_max<=0.003763`), Poisson-thinning 2-core `<2^{53.3}` omission heuristic `P_omit=(1+lam)*exp(-lam)` (`M(E)=6*2^{log2_rels-E}*kappa_rho`, `Ec=6` Galois orbit normalization, `lam=M(E)*(1-peel_h)`, `peel_h=0.992482`, zero `0.4` hard-code, zero skips in miniature `verify_h5c_omitted_incidence`, `ADAPTIVE.md` §1), `_desc_bound_q2_line8`, `+ls64` `desc_zero16`/`desc_scan8_u8`/`desc_sieve_hit8` (`ZERO=34/1024`, `SCAN=83/512`, `SIEVE_HIT=5.52`), unified 2-stage `(11/40->9/10)` Bareiss LLL (`FIX_LLL=41B>=40.693B`, `PAIR_SETUP=10M>=9.96M`), and 9-gate progressive 1-rung T2 ECM boot (`boot=[174,87,14,1], ea=[2,1340]`, `686` live ECM targets `min_iv_ratio=1.005428>=1.0`, `boot_evidence` all 8 gates): `Phi_tree<=0.524824<=0.60`, `E[runs/log]<=2.104482<=2.50`, `boot_prob>=3.8782e-15`, `two_dag<=77.5483`, `two_boot_exp<=72.6768` -> **`two_logs<=2^{77.596719562}` u** (`p_descent_fail=0.0`).

## 5. Itemized 15-Row Ledger (`bn254-gt-dlp`), FIX-U & Exact Rational Gate

|Row|Comp.|Decl.|Row|Comp.|Decl.|
|---|---:|---:|---|---:|---:|
|collection|81.124738256|81.124738257|misc|72.709394911|72.709394912|
|chi_setup|65.712288000|65.712288000|fb|67.968810329|67.968810330|
|la|69.713184798|69.713184799|split|73.211919157|73.211919158|
|gen|63.963386270|63.963386270|gtree|61.710098837|61.710098837|
|lists|73.937603271|73.937603271|cert|50.000001000|50.000001000|
|two_logs|77.596719561|77.596719562|verify|11.000001000|11.000001000|
|canon|53.605877067|53.605877067|wrapper|53.712288000|53.712288000|
|sm|68.847194953|68.847194953|—|—|—|
|exp_run|81.263995979|81.263995981|E[W] claim|79.905544894|79.905544896|

FIX-U: CB+SZ `<=7.69106e-9` + split `<=2.107e-12` + meter `t_run=2^{112}` `<=5.592e-10` + MR `<=1.735e-18` + group/SM `<=4.959e-62` + storage/descent/num `0` `=>` `success>=0.99999999>=0.999998`. `K=7,194,244,577,235,879,602`; **`E[W]<=1+(K/2^{64})*2^{81.263995981}<=2^{79.905544896}` u**.

## 6. Declared Exploratory Heuristics

- **H1/H2:** `rho_dB` + coprime-to-6 alpha (`-0.995/-0.946`, `+0.08` pad), 2,979-class `{2,3,7,19}` CRT (`ET()`), `ExactScore2D`, uniform `E_{12,trunc} cap JointVor` (`SE=0.001241`), 4,096-sample MC sectors, 12D Lattice B2 HT (`C_LAT_LEAF=5.390`), Chebotarev caps `0.30/0.08/0.16/0.20`.
- **H3/H3-left:** Zero-skip 9-scale `2^{20}..2^{28}` `(64.0,64.0), exc=0.320, W=20, W_ROW=26.0, TEXC_REL=2.0e-6` envelope `2.6e-6/2.6e-6/14.0/1.00` (50/50) & `c_M/U'<=2.0e-7`. Gram squaring unconditional.
- **H-SM/H-R/H-X (`RANK-BRIDGE.md` §1):** Trivial `chi`-isotypic `Cl[r]` & ranks `4,1`; `H-R` on unmodified `A_rect`; Coppersmith BW `H-X` on `M_gram`.
- **H5/H5-W/H5-C/H-ECM/H-SEP/H-EB0..9G (`ADAPTIVE.md` §§1–2):** `p0_floor=0.001`, `2.0*psurv512_hi`, `G===1.0` on `[53.3,59.0]` (57 bins), Poisson-thinning 2-core heuristic `(1+lam)*exp(-lam)` below `53.3` with `Ec=6` and `peel_h=0.992482` (supported at miniature scope by zero-skip `verify_h5c_omitted_incidence`), 1-rung T2 ECM (`SEPARATION>=0.60`), 9-gate boot (`boot_evidence`, `boot_mini`).
- **H-PT (§8):** `kernels_pt.s` realizes §8; all-16-seed bounds (§2). Zero new heuristic families.

## 7. Sensitivity & Ablation (`part="sensitivity"`, `part="ablation"`)

- **Sensitivity:** `plain_dickman_rho` `79.741484`, `lat_b2+10` `80.994184`, `srt_030` `79.907693`, `flat_arena` `79.996839`, `dB_tighter` `79.905405`, `dag_survivors x2` `79.905870`; boot stress: `BA=4.0` `79.909288`, `4x`-all-9-gates `79.910800`.
- **Ablation (`19` switches, all raise claim):** `shipped_all_on` `79.905544894`, `BOT_SUBBINS_off` `80.175944556`, `V104_STAGE13_off` `80.068425114`, `BOOT_9G_vs_6G` `79.917983579`, `KNAP_SC2_off` `79.905824022`, `BOOT_6G_off` `79.930748070`, `BOUND_CELL_Q2_off` `79.971865789`, `F0_67_off` `79.909803797`, `PT_off` `80.562344549`, `C47_RPN_off` `80.350711433`, `EMIT7_off` `80.278724306`, `v50_off` `80.238262357`, `BOOT_3G_off` `80.057935032`.

## 8. PT & Deterministic Shell-Free 128 KiB `EMIT8` Flush Accounting (Lattice Band 2)

- **Enumeration & Ellipsoid-DP (`KERNELS.md` §5):** `T=round(1764*509.00^2*196608)`, C1–C3 + IH (`lemma_e min=+1.961>0`, `C_LAT_EXC=2^{26.15}`) guarantee zero missed points & `Q<=T(1+eps)` vs `G=1.50%`.
- **Deterministic Shell-Free 128 KiB `EMIT8` Flush:** For any orbit `O` (`p in [2^{41},2^{64.0}]`) and `G in {120,248,504,1016,2040,4088,8184}`, `m_gs_ell_dp` certifies `K_s=3*m_gs_ell_dp(s)`, `T_s=floor((F_s-G+1)/K_s)>=1` (`F_s=16,375`), `C_flush<=J_fix+(98.0/G)*N_emit`, `J_fix:=sum_{s=0}^{63}(ceil(L_s/T_s)*2.38+ceil(L_s/2^{38})*45.5+98.0)`, `L_s=N_sc/64`. `E_0` runs `emit8_lazy_flush` locally and synchronously calls `bl e8_sync_apply` (`mov x19, x23`, `<=34` Ir inside `F_fl=98.0` Ir, zero drain queue, zero verifier register injection). `D(O):=p*J_fix/V_lo+98.0/G` (`V_lo=2^{92.7}<V_reg`; `D>0.98` -> `EMIT9`) cancels `1/p` identically (`e8_denom_le_current_pop_ok=True`).

## 9. REPLAN, `sc=2` `KNAP-9G` & Verification

Plan-dependent numbers (§4 & `ADAPTIVE.md` §4). `audit_bn_cm.py`: `43/43` default, `9/9` `replay` (`{"part":"replay","ht_run":5}`), 13 other parts PASS; `clang -arch arm64 -march=armv8.7-a+ls64 -mgeneral-regs-only -Wall -Wextra -Werror` `0/0`.

## 10. GT Input/Output Bridge (`wrapper`, `verify`)

`z,g` arrive in pinned `F_p[W]/(W^{12}-18W^6+82)`; Cantor-Zassenhaus finds root `w_0` (`<2^{40}` Ir), mapping `z,g` into the tower (`<2^{20}` Ir) inside `wrapper`. Each descent randomizes by fresh `e` (`z*g^e`, `<=14,394,100` Ir, inside `FIX_LLL` slack) and returns virtual log `l` up to a nonzero scalar (`H-SM, H-R, H-X`), so `x=(l(z*g^e)*l(g)^{-1}-e) mod r`; `verify` rejects wrong `x`.
