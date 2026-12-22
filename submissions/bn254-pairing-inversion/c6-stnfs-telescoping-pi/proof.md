# bn254-pairing-inversion (c6-stnfs-telescoping-pi): (6,2) C6 STNFS (`<=2^73.827029947` u)

Track `bn254-pairing-inversion`. Input: `z=g^x` uniform in `G_T` (identity incl.); output `(P,Q) in G_1 x G_2` with `e(P,Q)=z`. For `z=1_{G_T}`, return `(null,null)` in `O(1)` (`<=2^0` u); else recover `x in [1,r-1]`, return `(P_0,[x]Q_0)` (`output<=2^11.761902224` u, `G2_OUTPUT_BOUND=69,456,896>=5,422,256` Ir incl. subgroup/JSON), verify `e(P_0,[x]Q_0)==z` (`verify<=2^11.000001000` u `>=40,297,005` Ir). Unit: `C=20,000` scalar AArch64 integer insns (`-march=armv8.7-a+ls64 -mgeneral-regs-only`, `simd=0`); disclosed `1`-Ir scalar atomics `FEAT_LSE` `STADDB`/`LDADD` & `FEAT_LS64` `LD64B`/`ST64B` (exploratory-v1 ISA assumption). No SIMD/DC ZVA/fp64/TABM/C/routers/`x18`; all movement/drain charged (`STORAGE.md` §2); `p_num=0`. Params: `(B_f,B_g)=(2^{64.0},2^{64.0})`, `exc=0.00880`, `TEXC_REL=2^{-22}`, `W=13.0<=19.5=W_row`, `p_cut=35`, `p_lat=40`, `PT_SPLIT=2^{60}`, `sl=86`, `BA=4.0`, `c_boot=96`, `[175,91,13,1]`, `machine_total<=2^{92.0407}` B `<2^{93}` B. Self-contained: `proof/RANK-BRIDGE/STORAGE/KERNELS/ADAPTIVE.md`, `telescoping_bn254.py`, `audit_bn_cm.py`.

## 1. Tower, Algebra, Passive Jensen & CRT Schirokauer Maps

BN254: `u=4965661367192848881`, `p=36u^4+36u^3+24u^2+6u+1` (254b), `r=36u^4+36u^3+18u^2+6u+1` (254b, `6|r-1`, `ord_r(p)=12`, `gcd(r,p^6-1)=1`). `K_h=Q[y]/(h)`, `h(y)=y^6-2y^5+y^4+2y^3-4y+3`, `w=-y^5+y^4-y^2-2y` (`N(w)=216, sigma(w)=w, tau=Frob^{10}`), `O_h` basis `ZK_NUM/3`, `disc(O_h)=-184,832` (Dedekind-certified). `MONIC_M1`: `f_{M1}(x)=x^8+(8+5w)x^6+(30+6w)x^4+(-4-7w)x^2+(-5-2w)` (`norm_f_lead=1, norm_f_const=729, r_2=24, epsilon_f=r^2-1`), `g_{M1}(a,b)=((u+1)w+2)a^2+b^2` (`r_2=6, epsilon_g=r-1, |N(A)|` 381b). `verify_tower_algebra_and_crt`, `verify_exhaustive_fd` (`min_lo=+0.449890, eps_G_hi=2.588e-5, unit_index1_proved=True`). `{2,3,7,19}` Jensen (`get_exact_23_classes`, `ET()`): 2,979 classes (`trunc_f=8.00153<=8.03358, trunc_g=5.37781<=5.41069`). CRT SM (`verify_crt_sm_r2`): 24 quad (508b) + 12 lin (254b), `iso/hom_errs=0`, `DESC.Bv(508)[0]=1,685` -> `sm<=2^{63.864344731}` u.

## 2. Stages 1–2: C47 Sieve, Single-Batch `F_0`, `EMIT8/9` & 2-Tier PT

`E_{12,trunc} cap JointVor` on 2M-active HNF `MONIC_M1` pool (`log2_V<=85.129817<=87.659047, P_min=19, U'<=2^{56.977398}, R_a=323.70, R_{b,GA}=429.92, V_b<=2^{46.3446}, N_a<=2^{42.3031}, N_5<=2^{35.0777}, sup|N_f|<=382.89<448, sup|N_g|<=467.42<512`, `wp_errs=0`). `N_sc=13,157,303,891,781, N_L=2^{27}, P_B1_SPLIT=31, DELTA=2.50%, R_A_MAX=R_enum=J_lemE=364`:
- **Band-1 `[2^{19},2^{40})` (`rep_lo<=1.0592<=1.15`):** `256x b1_apply`, `b1c_row` (`21.13<=21.15`), `b1_row_sec` (`4.125<=4.13`), `1,273,620` shards (`lists_node_max<=2^{57.3170}` B), `C_LIST_B1=5.78` (`3.2695+2.5078`) -> `lists<=2^{69.160557479}` u.
- **Band-2 `[2^{40},2^{64.0}]` (`1,088 KiB` `EMIT8`+`EMIT9`, `KERNELS.md` §§1,5; `STORAGE.md` §2):** `139,255` slots/owner, `E_0<=2^{63.9131}` B incl. `2^{61}` B `EMIT9` slab; shell-free flush `D(O)=p*J_fix/V_lo+26/G` (`V_lo=2^{85.05}, G in {64..32760}, 4.0` empty, `25.25<=26.0` flush); 14-stage `15/16` Bareiss LLL `C_LAT_LLL=2^{26.70}` (`108,829,619<=109,018,671`); det. `E_min` DP `C_LAT_EXC=2^{25.79}` (`57,836,226<=58,018,111, D3=40 ppm>=39.002 ppm`, `<=54` ramified in `misc`); 2-phase drain `e9_spill_push` (`17`) + `e9_owner_drain` (`1.26921<=1.272` Ir/hit, `12,777` hits, `hooks_used=0`); 2-tier PT (`PT_SPLIT=2^{60}`, Tier-A `1.50%` `PT_BUILD_IR=2^{27.57}`, Tier-B `2.50%` `PT_BUILD_IR_B=2^{25.16}`, `PT_CERT_IR=65,536>=33,068`, `ht_pool.b85` `0/4,096` fail `(1.50%,2.50%)` & `(1.25%,2.50%)`, stress `(1.16%,1.80%)` `8/4,096` `0.06471<=0.065=PT_FB_EXC`, `pooled_bound=6.1754<=6.195=C_LAT_LEAF`, `16/16` replays `<=6.1936`, `C_LAT_EMIT=4.935`).
- **Scan/Stage-B/NTT:** `C_SCAN_ZERO=0.208`, `C_SRT_G_LEAF=26,400>=26,374`, `F0_67_ON`, `F2_KS2=1` (`F_0<=2^{63.3793}` B, `F2_CAP=198`), `+ls64` `NTT3/2` (`26.87`, `cof<=0.7213`), `<=7.1576<=8.50` Ir/cell -> `collection<=2^{73.681576287}` u; `canon<=2^{48.423497696}` u.

## 3. Stage-3 `H3` Ladder & `TG-CSR` Gram BW LA (`RANK-BRIDGE.md`)

9-scale `2^{25}..2^{33}` `W=13.0<=19.5=W_ROW` `H3` ladder (`48/48` zero-loss, `surplus/texc=1.0000`, `min_ncols_all48=4, min_ncols_33=150, max_nc_ratio=0.9426, max_rel_fit_err=0.0844, beta=2.048, max N_sw_U_33=2.5752e-7<3.3e-7, max k5_exp_33=8.7173<10.40=K5_CAP, max tab_r_33=0.7500<1.00, mean ncols_33/U=1.7957e-8<2.3e-8, peel exc_crit<=0.008250<0.00880, h<=0.999312`) feeds unmodified `M` into `M_gram=M_prod^T D_alpha M_prod` (`_tgcsr_ext32_loop`: `C_M4_TG=18.50, C_SCALE_TG=22.45, C_UNIT_5=5.87, c_tail_z6=364, LA_MONT4_IR=167>=162, bw=(256,32)`) -> `gen<=2^{58.498968676}, la<=2^{67.476421596}, mem_1own<=2^{59.3497}` B, `split<=2^{68.874967203}, gtree<=2^{61.680482829}, log_reconstruct<=2^{44.512980575}`.

## 4. Stage-4 Telescoping Descent & Zero-Abort 3-Gate Boot (`ADAPTIVE.md`)

Full theorems, `H5-C`/`H5-B2`/`H-EB*` bounds, and diagnostics are in `ADAPTIVE.md` §§1–4. Summary: 1,036-node additive `<=4`-rung nested-ball DAG (`telescoping_bn254.py`, `R_k in [2..104]`, sieve `R_k in [35,104]`, `E[W_node]<=E[W_1]+sum q_{k-1}W_k^det`, zero cross-rung independence, det. `Ba_cap`/`Dn_cap`/`SH_CAP=160.0` meters, `GL_12(F_p)` Mertens `var=0.730652<=1.0`, `mu_min>=526.23, bot_mu_min>=1926.34, p0_max<=0.003857, Phi_tree<=0.502466, E[runs/log]<=2.009914`); `K=64` 6D+6D `B_1` (`_D1_ROW_IR=448`, max LHS/RHS `<=0.666235`, `max_stor<=2^{79.03}` B at `R=117` / `<=2^{77.05}` at `R=104`); zero-`H-PT` Stage-4 Band-2 Q32/Q38 FP DFS (`PAIR_SETUP=25.95M, leaf=9.0>=8.272, SIEVE_HIT=40.0`); `1,162` 1-rung T2 ECM targets (`min_iv_ratio=1.005403`); zero-abort `B[0]`-only 3-gate boot (`P(Abort)===0, FIX_LLL=41B, C_LLL_EB=1.56B, H-EB2 elim., BOOT_ALPHA_G=0.0, BA=4.0, sc=2 KNAP-SG, boot_prob>=8.4715e-17`) -> `two_logs<=2^{74.456886125}` (`two_dag<=73.734648, two_boot_exp<=73.112581`). Robustness: `BA=8.0` -> `74.134220`; `4x` boot surv. -> `74.288873`; `2x` DAG surv. -> `73.828876`.

## 5. Itemized 17-Row Ledger, `FIX-U` & Exact Rational Gate

|Row|Comp.|Decl.|Row|Comp.|Decl.|
|---|---:|---:|---|---:|---:|
|collection|73.681576287|73.681576287|misc|66.574929875|66.574929875|
|chi_setup|65.712288000|65.712288000|fb|67.968810329|67.968810330|
|la|67.476421595|67.476421596|split|68.874967203|68.874967203|
|gen|58.498968675|58.498968676|gtree|61.680482828|61.680482829|
|lists|69.160557478|69.160557479|log_reconstruct|44.512980574|44.512980575|
|two_logs|74.456886124|74.456886125|cert|50.000001000|50.000001000|
|canon|48.423497695|48.423497696|verify|11.000001000|11.000001000|
|sm|63.864344731|63.864344731|wrapper|53.712288000|53.712288000|
|output|11.761902223|11.761902224|exp_run|75.185481031|75.185481032|
|—|—|—|E[W] claim|73.827029945|73.827029947|

`FIX-U`: CB+SZ `<=8.8448e-10` + split `<=1.0425e-13` + meter `t_run=2^{112}` `<=8.2742e-12` + MR `<=1.735e-18` + group/SM `<=2.168e-60` -> `success>=0.999999999>=0.999998`. `K=7,194,244,577,235,879,602`; `E[W]<=1+(K/2^{64})*2^{75.185481032}<=2^{73.827029947}` units.

## 6. Declared Exploratory Heuristics

- **H1/H2:** `rho_dB`, coprime-6 Murphy alpha (`-0.995/-0.946`, `+0.08` pad), 2,979-class CRT, `ExactScore2D`, `E_{12,trunc} cap JointVor`, 4,096 MC sectors, 12D B2 HT (`6.195`), Chebotarev `0.30/0.08/0.16/0.20`.
- **H3/H3-left:** 9-scale `2^{25}..2^{33}` `(64.0,64.0), exc=0.00880, W=13.0, TEXC_REL=2^{-22}` caps `3.3e-7/3.3e-7/10.40/1.00`, `c_M/U'<=2.3e-8` (Gram squaring uncond.).
- **H-SM/H-R/H-X:** `RANK-BRIDGE.md` §1 (`Cl[r]`, ranks `4,1`; `H-R` on `A_rect`; Coppersmith BW `H-X` on `M_gram`).
- **H5/H5-W/H5-C/H5-B2/H-ECM/H-SEP/H-EB0/H-EB1/H-EB3 (`H-EB2` elim., zero Stage-4 `H-PT`, `P(Abort)===0`):** Detailed scope & finite-regime caveats in `ADAPTIVE.md` §§1–2.
- **Stage-2 H-PT:** `kernels_pt.s` (Stage-2 only; `PT_SPLIT=2^{60}, 1.50%/2.50%, DELTA=2.50%, D3=40 ppm, PT_FB_EXC=0.065`). Band-2 `C_LAT_LLL=2^{26.70}` and `C_LAT_EXC=2^{25.79}` are det. WC bounds.

## 7. Sensitivity, Ablation & Audit Parts

- **Sensitivity (`part="sensitivity"`):** `plain_dickman_rho` `73.773171`, `lat_b2+10` `74.261664`, `srt_030` `73.827821`, `flat_shared_arena` `73.854006`, `dB_tighter` `73.826922`.
- **Ablation (`part="ablation"`, 20 states):** `all_on` `73.827029945`, `TELESCOPING_off` `74.741203439`, `TG_CSR_off` `73.827042809`, `DESC_B1_6D6D_off` `74.161714828`, `BOUND_CELL_Q2_off` `73.844505930`, `BOT_SUBBINS_off` `75.307458815`, `KNAP_S4_off` `73.828009809`, `F0_67_off` `73.831967381`, `PJ719_off` `73.832906598`, `PT_off` `74.020498043`, `L_LA_off` `73.829777677`, `BOOT_3G_off` `75.919979479`, `BOOT_1CAND_CAP_off` `75.722497515`, `C47_RPN_off` `73.942287378`. **`descbk` (8):** `PAIR_off` `74.443431801`, `HIT_off` `73.857565907`, `FIXB_off` `79.774834060`, `all_off` `79.732615040`.
- **Audit (`audit_bn_cm.py`):** default 26 checks + `d1`, `desc_b2`, `exact_w2d`, `kernels`, `filtsim`, `pt`, `descbk`, `sensitivity`, `ablation`, `boot_evidence`, `diagnostics`, `boot_dp`, `hx`, `boot_mini`, `dag_survivors`, `full`. `clang -arch arm64 -march=armv8.7-a+ls64 -mgeneral-regs-only -Wall -Wextra -Werror`: `0/0`.
