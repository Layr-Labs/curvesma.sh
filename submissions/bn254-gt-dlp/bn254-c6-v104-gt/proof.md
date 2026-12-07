# bn254-gt-dlp (`v104-gt`): `+ls64` Signed NTT/Band-1/Bareiss, 512 KiB `EMIT8`, 46-Bin Bottom Band & 9-Gate `sc=2` `KNAP-9G` Boot (`<= 2^75.591639002` u)

Track `bn254-gt-dlp`. Input: uniform `z in G_T` (`g=e(P_0,Q_0)`, prime order `r`); return `x in [0,r-1]` with `g^x=z` as JSON `{"x":"<64 lowercase hex>"}` via (6,2) STNFS. Verification `g^x==z` in `G_T subset F_p[W]/(W^{12}-18W^6+82)` via 254b square-and-multiply takes `<=508` `F_{p^{12}}` products (`m_{12}=75*MONT5+6875=28,325` Ir, `MONT5=286`) `<=14,389,100` Ir + eq/JSON `<=5,000` Ir `<=14,394,100` Ir (`719.705` u `<2^{11.000001}` u in `verify`; `wrapper<=2^{53.712288}` u); `z=1` returns `x=0`, no pairing preimage computed (§10). Unit: `C=20,000` scalar AArch64 integer Ir (`-march=armv8.7-a+ls64 -mgeneral-regs-only`, `simd=0`); disclosed `1`-Ir atomics: `FEAT_LSE` `STADDB`/`LDADD` & `FEAT_LS64` `LD64B`/`ST64B` (64B atomic across 8 even GPRs, `Xn%64==0`, Normal Non-Cacheable; exploratory-v1 ISA assumption). No SIMD/DC ZVA/fp64/TABM/C/routers/`x18`; all movement & phase barriers charged (`STORAGE.md` §2); `p_num=0`. Self-contained (`43/43` default, `9/9` `replay`, 13 other parts). Bases: `7c209bb0` (`75.875617154`, **`-0.283978152` b**) and `7faeac3e` (`75.725882115`, **`-0.134243113` b**), sibling of `bn254-c6-v104`. No prior verdict is a premise.

## 1. Tower, Exact Algebra, `{2,3,7,19}` Passive Jensen & CRT Schirokauer Maps

BN254: `u=4965661367192848881`, `p=36u^4+36u^3+24u^2+6u+1` (254b), `r=36u^4+36u^3+18u^2+6u+1` (254b, `6|r-1`, `ord_r(p)=12`, `gcd(r,p^6-1)=1`). Totally complex `C_6` tower `K_h=Q[y]/(h(y))` (`h(y)=y^6-2y^5+y^4+2y^3-4y+3`, `w=-y^5+y^4-y^2-2y`, `norm_w=216`, `sigma(w)==w`, `tau=Frob^{10}`; maximal order `O_h` basis `ZK_NUM/3`, `disc(O_h)=-184,832`, Dedekind-certified). `MONIC_M1`: `f_{M1}(x)=x^8+(8+5w)x^6+(30+6w)x^4+(-4-7w)x^2+(-5-2w)` (`CONTENT_BITS=0.0`, `norm_f_lead=1`, `norm_f_const=729`, `r_2=24`, `epsilon_f=r^2-1`) and `g_{M1}(a,b)=((u+1)w+2)a^2+b^2` (`r_2=6`, `epsilon_g=r-1`). Setting `A:=(u+1)w+2`, affine root `eta=a/b` of `A X^2+1=0` satisfies `eta^2=-1/A` (preserving norms, ideal-primitivity, `O_h^*`, SMs). Verified live in `verify_tower_algebra_and_crt`, `verify_exhaustive_fd` (`min_lo=+0.449890`, `eps_G_hi=2.588e-5`, `max_order_dedekind_ok=True`, `unit_index1_proved=True`), `stor_bound.py`.
- **`{2,3,7,19}` Passive Jensen (`ET()`):** `h` splits over `F_7` (`q_0=49, r_f=4, r_g=2, shared=0`) and `F_19` (`P_19=(19,y-13), e=3, q_0=19, r_f=4, r_g=2, shared=0`). Exact `Fraction` convolution -> `2,979` classes (`trunc_f=8.00153<=8.03358`, `trunc_g=5.37781<=5.41069`, exact means restored in `AU`, `ET() ok=True`).
- **CRT SM mod `r^2` (`verify_crt_sm_r2` + `+ls64` `seg_cios_gen`):** `O_{K_f}/r^2` -> `24` monic quadratics (508b), `O_{K_g}/r^2` -> `12` linears (254b), `iso_errs=hom_errs=0`; `+ls64` `seg_cios_gen` (`11.5*L^2+85*L+40`, `DESC.Bv(508)[0]=1,456` Ir) -> **`sm<=2^{65.336960830}` u**.

## 2. Stage-1 & Stage-2: C47 Sieve, 512 KiB `EMIT8`, `+ls64` Signed NTT & `C_SCAN_ZERO=0.198`

- `E_{12,trunc} cap JointVor` on 2,000,000-active HNF `MONIC_M1` pool (`log2_V<=88.330808<=92.60`, `B_f=B_g=2^{63.5}`, `P_min=19`, `sl=88`, `U'=2^{56.488986}`, target `0.0394*U'`, `R_a=389.44`, `R_{b,GA}=517.24`, `V_b<=2^{47.9451}`, `N_a<=2^{43.9036}`, `N_5<=2^{36.4115}`, `sup|N_f|<=395.69<448`, `sup|N_g|<=470.62<512`).
- **Constant `b_init(a)` (`EV`):** On `E_a(0.855)` (`R_a<=410`), `|log2 N_g(a,b)-log2 N_g(a,0)|<0.004` b (`eb=0.020`, `u8_thr_max=127`, `u8_init_min=1`, `u8_max_val=170`, `wp_errs=0`).
- **Two-tier C47 sieve (`N_sc=25,699,085,723,765`, `N_L=2^{27}`, `P_B1_SPLIT=32, P_cut=36, P_lat=41, P_top=63.5`, `DELTA=0.015`; `KERNELS.md` §1, `STORAGE.md`):**
  1. **Band-1 `[2^{19},2^{41})` (`rep_lo<=1.0286<=1.15`, `occ_sb=hi_ap=0`):** Disjoint VA, `256x b1_apply` (`1.251`), 2-lane `list_p1` (`3.2695`) + `32x list_b1_p2` (`2.5078`) = `5.7773<=5.78`, `16x b1_row_sec` (`4.125`), 2-row `b1c_row` (`21.125`), `7,104,867<=2^{27}` shards, `lists_node_max<=2^{59.7451}` B -> **`lists<=2^{71.670583203}` u**.
  2. **512 KiB All-64-Shell `EMIT8`+`EMIT9` Band-2 `[2^{41},2^{63.5}]` (`lat_b2<=4.0654`, `lat_lll<=0.1177`, `C_LAT_LEAF=6.071`):** `512 KiB`/shell (`F_s=65,527`, `E_0<=2^{63.8993}` B), single-emitter synchronous `emit8_lazy_flush` (`2.375<=2.38`) -> `bl e8_sync_apply` (`F_fl=98.0`, §8 & `STORAGE.md` §2), `ld64b` FP enum (`fp_pinned_regs_ok=True`), `bfxil` `node_L2` (`PRICE_CAND=23`), `ld64b` `handoff3` (`PRICE_HAND=31`), Bareiss LLL (`C_LAT_LLL=2^{27.85}>=241.75M`), `C_LAT_EXC=2^{26.15}>=73.79M`, 4,096-orbit `ht_pool.b85` (`0` replay errs on 16/16 seeds, all-16-seed max `6.0705<=6.071`, `ht_run=5` `6.0476`, `0/4,096` fallbacks at `1.50%`, all-16-seed bounds `PT_FB_EXC=0.049`, `PT_ROWS=1.017`, `PT_CANDS=1.043`, `PT_EXTRA=0.0115`, `PT_BUILD_IR=2^{27.21}>=2^{27.205}`, `38/38` `t5` + `11/11` `pop` mutants).
- **Scan, Stage-B (`+ls64` Signed NTT + `F0_67`) & `canon`:** `+ls64` `init1_u8`/`scan1_u8` (`C_SCAN_ZERO=0.198>=101/512`, `scan_zero<=0.2156`), `g`-SRT `L_g=8`, 6/7-limb `f`-SRT `L_f=51` (`F0_67_ON`), `+ls64` signed Shoup NTT (`r4<=28.27`, `pwise=6.0`, `ntt2<=48`, `ntt3<=91`, signed `r3=30, r5=67`; unsigned `>2^{53}` `133/136/258`) -> `cof<=0.5689`, total `<=5.9959` Ir/cell -> **`collection<=2^{76.627069426}` u**; **`canon<=2^{50.097580044}` u**.

## 3. Stage-3 Filtering (H3) & 24-Vec `LD64B` Cauchy-Binet Gram BW LA (`_seg_mont4_cios`)

Zero-skip 9-scale `2^{20}..2^{28}` `W=14` `H3` ladder at `(63.5,63.5), exc=0.0394, TEXC_REL=2.0e-6` (`nf=365.05, ng=460.18`, **50/50** zero-loss, `min_ncols_28=83>=50`, `max rel_fit_err=0.0944<0.15`, `N_sw_U_28<=2.3917e-6<3.5e-6`, `k5_exp_28<=9.1249<11.20`, `tab_r<=0.7759<1.00`, peel `exc_crit=0.037349<0.0394`, `h=0.998490`) feeds unmodified `M` (`0` drops, `N_M<=3.5e-6 U'`, `c_M<=5.0e-7 U'`, `W<=20.5`) to `M_gram=M_prod^T D_alpha M_prod` (`RANK-BRIDGE.md` §1; `_seg_mont4_cios=162<=167`): `bw=(384,24)`, `C_UNIT_5=5.87`, `c_tail_z6=364`, `+ls64` signed NTT -> **`gen<=2^{64.774749589}`**, **`la<=2^{70.139794078}`**, `mem_1own<=2^{59.3440}` B, **`split<=2^{69.538991469}`**. Live filtering replays (`2^{17}, 2^{18}`) run `(64,64), exc=0.105` as monotonicity checks only; `(63.5,63.5), exc=0.0394` rests on the stored ladder.

## 4. Pure k=1 Boole + Wald 9-Gate Boot (`sc=2` `KNAP-9G`), 46-Bin Bottom Band, 0.5-Bit `plan59` & Bareiss LLL

480-row `0.5`-bit `plan59` (`cells[2..103]`) + **46-bin `0.1`-bit bottom band `[54.4,59.0]->54.4`** (`92` leaves, `BOT_RF in [58..68]`, `BOT_RG in [58..69]`, `G===1.0`, `bot_part_err=0.0`, `572` total nodes, `p0_floor=0.001`, `mu_min>=500.78`, `p0_max<=0.003978`), `_desc_bound_q2_line8`, `+ls64` `desc_zero16`/`desc_scan8_u8`/`desc_sieve_hit8` (`ZERO=34/1024`, `SCAN=83/512`, `SIEVE_HIT=6.13`), register-resident Bareiss LLL (`FIX_LLL=38B>=37.69B`, `PAIR_SETUP=10M>=9.96M`), and **9-gate progressive 1-rung T2 ECM boot** (`boot=[174,87,14,1], ea=[2,1340]`, `ADAPTIVE.md` §1):
- **46-bin bottom band + `0.5`-bit `plan59` + `sc=2` `KNAP-9G`:** Eliminating coarse bin-width slack cuts `two_dag: 75.0995 -> 73.9120` (`-1.1875` b) with `Phi_tree<=0.493457<=0.60`, `E[runs/log]<=1.974163<=2.50`, `G===1.0` on `[54.4,59.0]`, and near-unit `<2^{54.4}` survival (`ADAPTIVE.md` §1).
- **9-gate progressive boot:** Raises `boot_prob: 4.8227e-15 -> 5.6156e-15` (`+16.4%`) and cuts `two_boot_exp: 72.1964 -> 72.0197`. All `670` ECM targets / `669,527` intervals live-verified (`min_iv_ratio=1.005428>=1.0`, `replay`); `boot_evidence` audits all 8 intermediate gates (`u=-3`: `[0.5538,0.7848]`; `u=+5`: `[0.0000,0.6369]`) -> **`two_logs<=2^{74.256100876}` u** (`p_descent_fail=0.0`).

## 5. Itemized 15-Row Ledger (`bn254-gt-dlp`), FIX-U & Exact Rational Gate

|Row|Comp.|Decl.|Row|Comp.|Decl.|
|---|---:|---:|---|---:|---:|
|collection|76.627069426|76.627069426|misc|68.644337592|68.644337593|
|chi_setup|65.712288000|65.712288000|fb|67.480125643|67.480125643|
|la|70.139794077|70.139794078|split|69.538991469|69.538991469|
|gen|64.774749588|64.774749589|gtree|61.210098837|61.210098837|
|lists|71.670583203|71.670583203|cert|50.000001000|50.000001000|
|two_logs|74.256100875|74.256100876|verify|11.000001000|11.000001000|
|canon|50.097580044|50.097580044|wrapper|53.712288000|53.712288000|
|sm|65.336960830|65.336960830|—|—|—|
|exp_run|76.950090086|76.950090087|E[W] claim|75.591639001|75.591639002|

FIX-U: CB+SZ `<=1.37057e-8` + split `<=1.652e-13` + meter `t_run=2^{112}` `<=2.806e-11` + MR `<=1.735e-18` + group/SM `<=3.213e-62` + storage/descent/num `0` `=>` `success>=0.99999998>=0.999998`. `K=7,194,244,577,235,879,602`; **`E[W]<=1+(K/2^{64})*2^{76.950090087}<=2^{75.591639002}` u**.

## 6. Declared Exploratory Heuristics

- **H1/H2:** `rho_dB` + coprime-to-6 alpha (`-0.995/-0.946`, `+0.08` pad), 2,979-class `{2,3,7,19}` CRT (`ET()`), `ExactScore2D`, uniform `E_{12,trunc} cap JointVor` (`SE=0.001234`), 4,096-sample MC sectors, 12D Lattice B2 HT (`C_LAT_LEAF=6.071`), Chebotarev caps `0.30/0.08/0.16/0.20`.
- **H3/H3-left:** Zero-skip 9-scale `2^{20}..2^{28}` `(63.5,63.5), exc=0.0394, W=14, TEXC_REL=2.0e-6` envelope `3.5e-6/3.5e-6/11.20/1.00` (50/50) & `c_M/U'<=5.0e-7`. Gram squaring unconditional.
- **H-SM/H-R/H-X (`RANK-BRIDGE.md` §1):** Trivial `chi`-isotypic `Cl[r]` & ranks `4,1`; `H-R` on unmodified `A_rect`; Coppersmith BW `H-X` on `M_gram`.
- **H5/H5-W/H5-C/H-ECM/H-SEP/H-EB0..9G (`ADAPTIVE.md` §§1–2):** `p0_floor=0.001`, `2.0*psurv512_hi`, `G===1.0` on `[54.4,59.0]` (46 sub-bins, `<2^{54.4}` high-incidence survival), 1-rung T2 ECM (`SEPARATION>=0.60`), 9-gate progressive boot (`H-EB0-9G` audited in `boot_evidence`; `H-EB1` `boot_mini` `6/6` point `>=0.6307`, `5/6` CI LB `>=0.5260`).
- **H-PT (§8):** `kernels_pt.s` realizes §8; all-16-seed bounds (§2). `df_sg`, `sc=2` `KNAP-9G`, and 46-bin bottom partition add zero new heuristic families.

## 7. Sensitivity & Ablation (`part="sensitivity"`, `part="ablation"`)

- **Sensitivity:** `plain_dickman_rho` `75.450862`, `lat_b2+10` `76.506680`, `srt_030` `75.593501`, `flat_arena` `75.665139`, `dB_tighter` `75.587625`, `dag_survivors x2` `75.605194`; boot stress: `BA=4.0` `75.638135`, `4x`-all-9-gates `75.657948`.
- **Ablation (`36` switches, all raise claim):** `shipped_all_on` `75.591639001`, **`BOT_SUBBINS_off` `75.769250507`**, **`V104_STAGE13_off` `75.676776821`**, **`BOOT_9G_vs_6G` `75.608132877`**, **`KNAP_SC2_off` `75.595740755`**, `BOOT_6G_off` `75.646597048`, `BOUND_CELL_Q2_off` `75.665171894`, `F0_67_off` `75.601503213`, `v75_exc394_off` `75.753856205`; `descbk`: `PAIR_off` `75.862180`, `FIXB_off` `75.920403`, `HIT_off` `75.811957`, `SCANZERO_off` `75.600332`, `all_off` `76.277224`.

## 8. PT & Deterministic Shell-Free 512 KiB `EMIT8` Flush Accounting (Lattice Band 2)

- **Enumeration & Ellipsoid-DP (`KERNELS.md` §5):** `T=round(1764*389.00^2*196608)`, C1–C3 + IH (`lemma_e min=+1.961>0`, `C_LAT_EXC=2^{26.15}`) guarantee zero missed points & `Q<=T(1+eps)` vs `G=1.50%`.
- **Deterministic Shell-Free 512 KiB `EMIT8` Flush:** For any orbit `O` (`p in [2^{41},2^{63.5}]`) and trigger `G in {120,248,504,1016,2040,4088}`, `m_gs_ell_dp` certifies `K_s(O)=3*m_gs_ell_dp(s)`, `T_s=floor((F_s-G+1)/K_s)>=1` (`F_s=65,527`), `C_flush(O)<=J_fix(O,G)+(98.0/G)*N_emit(O)`, `J_fix:=sum_{s=0}^{63}(ceil(L_s/T_s)*2.38+ceil(L_s/2^{38})*45.5+98.0)`, `L_s=N_sc/64`. `E_0` runs `emit8_lazy_flush` locally and synchronously calls `bl e8_sync_apply` (`<=34` Ir inside `F_fl=98.0` Ir, `>=64` Ir headroom dominating any 2-Ir `dmb ish+ldadd` fence; zero distributed drain queue). Adding `D(O):=p*J_fix/V_lo+98.0/G` (`V_lo=2^{88.25}<V_reg`; `D(O)>0.98` -> `EMIT9`) cancels `1/p` with `p` identically (`e8_denom_le_current_pop_ok=True`).

## 9. REPLAN, `sc=2` `KNAP-9G` & Verification

Plan-dependent numbers (§4 & `ADAPTIVE.md` §4). `audit_bn_cm.py`: `43/43` default, `9/9` `replay` (`{"part":"replay","ht_run":5}`), 13 other parts PASS; `clang -arch arm64 -march=armv8.7-a+ls64 -mgeneral-regs-only -Wall -Wextra -Werror` `0/0`.

## 10. GT Input/Output Bridge (`wrapper`, `verify`)

`z` arrives, and the profile fixes `g`, in pinned basis `F_p[W]/(W^{12}-18W^6+82)`; Cantor-Zassenhaus finds root `w_0` of `f` in the tower field (`<2^{40}` Ir), giving `F_p`-linear map `sum c_i W^i -> sum c_i w_0^i` applied to `z,g` (`<2^{20}` Ir) inside `wrapper`. Each descent randomizes target by fresh `e` (`z*g^e`, `<=14,394,100` Ir, inside `FIX_LLL` slack; bad `e` in FIX-U `group/SM`) and returns virtual log `l` up to a nonzero scalar (`H-SM, H-R, H-X`), so `l(g)!=0` and `x=(l(z*g^e)*l(g)^{-1}-e) mod r`; `verify` rejects wrong `x`.
