# bn254-gt-dlp (`v107-gt`): Supercritical `exc=0.50` 2x-Penalized 2-Core Survival, Two-Node RPC `EMIT8`/`EMIT9`, Unified Bareiss LLL & `+ls64` Kernels (`<= 2^80.809016193` u)

Track `bn254-gt-dlp`. Input: uniform `z in G_T` (`g=e(P_0,Q_0)`, prime order `r`); under `H1..H5-C, H-SM, H-R, H-X, H-PT & H-EB0..9G`, return `x in [0,r-1]` with `g^x=z` as JSON `{"x":"<64 lowercase hex>"}` via (6,2) STNFS. Verification `g^x==z` takes `<=508` `F_{p^{12}}` products (`28,325` Ir, `MONT5=286`) + eq/JSON `<=14,394,100` Ir (`<2^{11.000001}` u in `verify`; `wrapper<=2^{53.712288}` u); `z=1` returns `x=0` (§10). Unit: `C=20,000` scalar AArch64 Ir (`-march=armv8.7-a+ls64 -mgeneral-regs-only`, `simd=0`; 1-Ir `FEAT_LSE`/`FEAT_LS64` exploratory-v1 ISA; no SIMD/DC ZVA/fp64/TABM/C/routers/`x18`; all movement, RPC handshakes & barriers charged; `p_num=0`). Self-contained (`43/43` default, `9/9` `replay`, 13 other parts); eliminates below-cutoff `0.4` & `C<100` via supercritical `exc=0.50` + `BOT_LAM_PEN=0.5` calibrated by live 6-orbit high-peel runs, enforces isolated two-node owner-side RPC (`E_0.m16=None`, `_PaView`, `hooks_used=0`), and unifies `(11/40->9/10)` Bareiss LLL (`FIX_LLL=41B`). Sibling of `bn254-c6-v107`. No prior verdict is a premise.

## 1. Tower, Exact Algebra, `{2,3,7,19}` Passive Jensen & CRT Schirokauer Maps

BN254: `u=4965661367192848881`, `p=36u^4+36u^3+24u^2+6u+1` (254b), `r=36u^4+36u^3+18u^2+6u+1` (254b, `6|r-1`, `ord_r(p)=12`, `gcd(r,p^6-1)=1`). Totally complex `C_6` tower `K_h=Q[y]/(h(y))` (`h(y)=y^6-2y^5+y^4+2y^3-4y+3`, `w=-y^5+y^4-y^2-2y`, `norm_w=216`, `sigma(w)==w`, `tau=Frob^{10}`; `O_h` basis `ZK_NUM/3`, `disc(O_h)=-184,832`, Dedekind-certified). `MONIC_M1`: `f_{M1}(x)=x^8+(8+5w)x^6+(30+6w)x^4+(-4-7w)x^2+(-5-2w)` (`norm_f_lead=1`, `norm_f_const=729`, `r_2=24`, `epsilon_f=r^2-1`), `g_{M1}(a,b)=((u+1)w+2)a^2+b^2` (`r_2=6`, `epsilon_g=r-1`), `A:=(u+1)w+2`, `eta^2=-1/A`. Verified live in `verify_tower_algebra_and_crt`, `verify_exhaustive_fd` (`min_lo=+0.449890`, `eps_G_hi=2.588e-5`, `max_order_dedekind_ok=True`, `unit_index1_proved=True`), `stor_bound.py`.
- **`{2,3,7,19}` Passive Jensen (`ET()`):** `2,979` exact `Fraction` classes (`trunc_f=8.00153<=8.03358`, `trunc_g=5.37781<=5.41069`). **CRT SM mod `r^2`:** 24 quad (508b) + 12 lin (254b), `iso_errs=hom_errs=0`, `DESC.Bv(508)[0]=1,456` Ir -> **`sm<=2^{69.491060425}` u**.

## 2. Stage-1 & Stage-2: C47 Sieve, Two-Node RPC `EMIT8`/`EMIT9`, `+ls64` Signed NTT & `C_SCAN_ZERO=0.198`

- `E_{12,trunc} cap JointVor` on 2M-active HNF `MONIC_M1` pool (`log2_V<=93.9490<=94.0`, `B_f=B_g=2^{64.0}`, `P_min=19`, `sl=88`, `U'=2^{56.977397}`, `exc=0.50`, `+0.005` b `>4.01*SE`, `R_a=538.74<540`, `R_{b,GA}=715.53<=720`, `V_b<=2^{50.7541}`, `N_a<=2^{46.7126}`, `N_5<=2^{38.7524}`, `sup|N_f|<=418.16<448`, `sup|N_g|<=476.24<512`).
- **Two-tier C47 sieve (`N_sc=131,455,748,992,043`, `N_L=2^{28}`, `P_B1_SPLIT=32, P_cut=36, P_lat=41, DELTA=0.015`; `KERNELS.md` §1, `STORAGE.md`):**
  1. **Band-1 `[2^{19},2^{41})` (`rep_lo<=0.9492`, `occ_sb=hi_ap=0`):** Disjoint VA, `256x b1_apply` (`1.251`), `list_p1` (`3.2695`)+`32x list_b1_p2` (`2.5078`)=`5.7773<=5.78`, `b1_row_sec` (`4.125`), `b1c_row` (`21.125`), `44,949,227<=2^{28}` shards, `lists_node_max<=2^{61.3971}` B -> **`lists<=2^{74.424725052}` u**.
  2. **Two-Node RPC `EMIT8`+`EMIT9` Band-2 `[2^{41},2^{64.0}]` (`lat_b2<=3.6047`, `lat_lll<=0.0036`, `C_LAT_LEAF=5.280`):** `32` inner `128 KiB` (`F_s=16,375`) + `32` outer `64 KiB` (`F_s=8,183`), `E_0<=2^{63.8277}` B. `E_0` (`m16=None`, `_iso_e0`) runs `emit8_lazy_flush` (`2.375<=2.38`) -> RPC `e8_sync_apply` (`mov x19, x23`, `<=34`+`16` Ir `<=50` inside `F_fl=98.0`) on `C[a]`'s isolated VM (`_PaView`, `_iso_pa`, `hooks_used=0`, `two_node_rpc_isolated_ok=True`). `ld64b` FP enum (`fp_pinned_regs_ok=True`), Bareiss LLL (`C_LAT_LLL=2^{27.85}`), `C_LAT_EXC=2^{26.15}>=73.79M` (exact `T12_MAX=stor_bound.d+2`), 4,096-orbit `ht_pool.b85` at `R_a=539` (`0/16` errs, 16-seed max `5.2766`/`5.2637<=5.280`, `ht_run=5` `5.2653`/`5.2609`, `0/4,096` fallbacks at `1.50%`, max `eps=1.03%`, stress `O=99` `8>=5` -> `PT_FB_EXC=0.051>=0.0502`; `PT_ROWS=1.017`, `PT_CANDS=1.043`, `PT_EXTRA=0.0115`, `PT_BUILD_IR=2^{27.47}`, `38/38` `t5` + `11/11` `pop` mutants).
- **Scan, Stage-B (`+ls64` Signed NTT + `F0_67`) & `canon`:** `C_SCAN_ZERO=0.198` (`scan_zero<=0.2153`), `L_g=8`, `L_f=51`, signed Shoup NTT (`r4<=28.27`, `pwise=6.0`, `ntt2<=48`, `ntt3<=91`; unsigned `>2^{53}` `133/136/258`) -> `cof<=0.5695`, total `<=5.3422` Ir/cell -> **`collection<=2^{82.078667370}` u**; **`canon<=2^{54.249591147}` u**.

## 3. Stage-3 Filtering (H3) & 48-Vec `LD64B` Cauchy-Binet Gram BW LA (`_seg_mont4_cios`)

9-scale `2^{20}..2^{28}` `W=19, W_ROW=25.0` `H3` ladder at `(64.0,64.0), exc=0.50, TEXC_REL=3.0e-5` (**50/50** zero-loss, strictly monotone on `N_sw_U`, `N_l_U`, `ncols_U`, `max_ratio=0.9236`, `ncols_pow_r2=0.95256` on `20..28` & `0.98067` on `22..28`, `min_ncols_all50=11`, `min_ncols_28=304`, `N_sw_U_28<=3.1252e-5<3.7e-5`, `k5_exp_28<=10.3285<12.0`, `tab_r<=0.7414<1.00`, zero-cutoff `EK()` `exc_crit=0.279924<0.50`, `peel_h=0.946811`, `surplus_u=4.460e-3`) feeds unmodified `M` (`0` drops, `N_M<=3.7e-5 U'`, `c_M<=1.8e-6 U'`, `W<=25.0`) to `M_gram=M_prod^T D_alpha M_prod` (`RANK-BRIDGE.md` §1; `gram_setup_ir<=2^{57.5322}<2^{58.0}`, `_seg_mont4_cios=162<=167`, `bw=(1024,48)`, `C_UNIT_5=5.87`, `c_tail_z6=364`) -> **`gen<=2^{70.285839373}`**, **`la<=2^{76.164108786}`**, `mem_1own<=2^{60.2997}` B, **`split<=2^{73.855599558}`**. Live `2^{17}/2^{18}` replays run at production `exc=0.50, W_target=19` (`N_sw_U`: `0.002098 -> 0.000282 > 6.755e-5 = cur20`, `ncols`: `272 -> 67`).

## 4. Pure k=1 Boole + Wald 9-Gate Boot (`sc=2` `KNAP-9G`), Supercritical `2x`-Penalized `<2^{53.3}` Model & Unified Bareiss LLL

480-row `plan59` + **57-bin `[53.3,59.0]->53.3`** (`114` leaves, `G===1.0`, `bot_part_err=0.0`, `594` nodes, `p0_floor=0.001`, `mu_min>=500.78`, `p0_max<=0.003978`), supercritical `2x`-penalized 2-core `<2^{53.3}` model `P_omit=(1+lam_eff)*exp(-lam_eff)` (`Ec=6`, `log2_rels=55.9746`, `peel_h=0.946811`, `BOT_LAM_PEN=0.5` -> `lam_eff(53.2)=12.4363`, `P_omit_2x=5.336e-5`; zero `0.4`, zero `C<100`, zero skips; calibrated live by `log2U=17` 6-orbit `Z[omega]` campaigns at `peel_h=0.9151, 0.99177`, `ADAPTIVE.md` §1), `+ls64` descent kernels (`ZERO=34/1024`, `SCAN=83/512`, `SIEVE_HIT=5.52`), unified `(11/40->9/10)` Bareiss LLL (`FIX_LLL=41B>=40.693B`, `PAIR_SETUP=10M>=9.96M`), and 9-gate progressive T2 ECM boot (`boot=[174,87,14,1], ea=[2,1340]`, `686` targets `min_iv_ratio=1.005428>=1.0`, `boot_evidence` 8 gates): `Phi_tree<=0.558761<=0.60`, `E[runs/log]<=2.266344<=2.50`, `boot_prob>=5.6156e-15`, `two_dag<=77.2112`, `two_boot_exp<=72.2503` -> **`two_logs<=2^{77.256754926}` u** (`p_descent_fail=0.0`).

## 5. Itemized 15-Row Ledger (`bn254-gt-dlp`), FIX-U & Exact Rational Gate

|Row|Comp.|Decl.|Row|Comp.|Decl.|
|---|---:|---:|---|---:|---:|
|collection|82.078667369|82.078667370|misc|73.559596888|73.559596888|
|chi_setup|65.712288000|65.712288000|fb|67.968810329|67.968810330|
|la|76.164108785|76.164108786|split|73.855599558|73.855599558|
|gen|70.285839372|70.285839373|gtree|61.710098837|61.710098837|
|lists|74.424725051|74.424725052|cert|50.000001000|50.000001000|
|two_logs|77.256754926|77.256754926|verify|11.000001000|11.000001000|
|canon|54.249591147|54.249591147|wrapper|53.712288000|53.712288000|
|sm|69.491060424|69.491060425|—|—|—|
|exp_run|82.167467277|82.167467278|E[W] claim|80.809016192|80.809016193|

FIX-U: CB+SZ `<=6.922e-8` + split `<=3.292e-12` + meter `t_run=2^{112}` `<=1.046e-9` + MR `<=1.735e-18` + group/SM `<=3.688e-62` + storage/descent/num `0` `=>` `success>=0.99999992>=0.999998`. `K=7,194,244,577,235,879,602`; **`E[W]<=1+(K/2^{64})*2^{82.167467278}<=2^{80.809016193}` u**.

## 6. Declared Exploratory Heuristics

- **H1/H2:** `rho_dB` + coprime-to-6 alpha (`-0.995/-0.946`, `+0.08` pad), 2,979-class `{2,3,7,19}` CRT (`ET()`), `ExactScore2D`, uniform `E_{12,trunc} cap JointVor` (`SE=0.001246`), 4,096-sample MC sectors, 12D Lattice B2 HT (`C_LAT_LEAF=5.280`), Chebotarev caps `0.30/0.08/0.16/0.20`.
- **H3/H3-left:** 9-scale `2^{20}..2^{28}` `(64.0,64.0), exc=0.50, W=19, W_ROW=25.0, TEXC_REL=3.0e-5` envelope `3.7e-5/3.7e-5/12.0/1.00` (50/50) & `c_M/U'<=1.8e-6`. Gram squaring unconditional.
- **H-SM/H-R/H-X (`RANK-BRIDGE.md` §1):** Trivial `chi`-isotypic `Cl[r]` & ranks `4,1`; `H-R` on unmodified `A_rect`; Coppersmith BW `H-X` on `M_gram`.
- **H5/H5-W/H5-C/H-ECM/H-SEP/H-EB0..9G (`ADAPTIVE.md` §§1–2):** `p0_floor=0.001`, `2.0*psurv512_hi`, `G===1.0` on `[53.3,59.0]`, `2x`-penalized 2-core heuristic `(1+lam_eff)*exp(-lam_eff)` below `53.3` (`Ec=6`, `peel_h=0.946811`, `BOT_LAM_PEN=0.5`, calibrated live via 6-orbit runs at `peel_h=0.9151, 0.99177`), 1-rung T2 ECM (`SEPARATION>=0.60`), 9-gate boot (`boot_evidence`, `boot_mini`).
- **H-PT (§8):** `kernels_pt.s` realizes §8; all-16-seed bounds (§2). Zero new heuristic families.

## 7. Sensitivity & Ablation (`part="sensitivity"`, `part="ablation"`)

- **Sensitivity:** `plain_dickman_rho` `80.637926`, `lat_b2+10` `81.940063`, `srt_030` `80.811176`, `flat_arena` `80.905283`, `dB_tighter` `80.800817`, `dag_survivors x2` `80.809181`; boot stress: `BA=4.0` `80.810506`, `4x`-all-9-gates `80.811109`.
- **Ablation (`19` switches, all raise claim):** `shipped_all_on` `80.809016192`, `BOT_SUBBINS_off` `80.954891378`, `V104_STAGE13_off` `80.987724402`, `BOOT_9G_vs_6G` `80.813717631`, `KNAP_SC2_off` `80.809588548`, `BOOT_6G_off` `80.819399706`, `BOUND_CELL_Q2_off` `80.837235355`, `F0_67_off` `80.812209145`, `PT_off` `81.506887948`, `C47_RPN_off` `81.289197821`, `EMIT7_off` `81.214919522`, `v50_off` `81.161482325`, `BOOT_3G_off` `80.895393839`.

## 8. PT & Deterministic Two-Node RPC `EMIT8` Flush Accounting (Lattice Band 2)

- **Enumeration & Ellipsoid-DP (`KERNELS.md` §5):** `T=round(1764*539.00^2*196608)`, C1–C3 + IH (`fd_bounds.py` `T12_MAX=stor_bound.d+2`, `lemma_e min=+1.961>0`, `C_LAT_EXC=2^{26.15}`) guarantee zero missed points & `Q<=T(1+eps)` vs `G=1.50%`.
- **Deterministic Two-Node RPC `EMIT8` Flush:** For orbit `O` (`p in [2^{41},2^{64.0}]`), `G in {120,248,504,1016,2040,4088}`, `K_s=3*m_gs_ell_dp(s)`, `T_s=floor((F_s-G+1)/K_s)>=1` (`F_s=16,375` inner 32 / `8,183` outer 32), `C_flush<=J_fix+(98.0/G)*N_emit`, `J_fix:=sum_{s=0}^{63}(ceil(L_s/T_s)*2.38+ceil(L_s/2^{38})*45.5+98.0)`, `L_s=N_sc/64`. `E_0` (`m16=None`) runs `emit8_lazy_flush` locally -> synchronous RPC (`16` Ir + `<=34` Ir `e8_sync_apply` `mov x19, x23` `<=50` inside `F_fl=98.0`; `C[a]` runs isolated over `_PaView` + private row, 0 drain queue, 0 hooks). `D(O):=p*J_fix/V_lo+98.0/G` (`V_lo=2^{93.8}<V_reg`; `D>0.98` -> `EMIT9`) cancels `1/p` identically.

## 9. REPLAN, `sc=2` `KNAP-9G` & Verification

Plan-dependent numbers (§4 & `ADAPTIVE.md` §4). `audit_bn_cm.py`: `43/43` default, `9/9` `replay` (`{"part":"replay","ht_run":5}`), 13 other parts PASS; `clang -arch arm64 -march=armv8.7-a+ls64 -mgeneral-regs-only -Wall -Wextra -Werror` `0/0`.

## 10. GT Input/Output Bridge (`wrapper`, `verify`)

`z,g` arrive in pinned `F_p[W]/(W^{12}-18W^6+82)`; Cantor-Zassenhaus finds root `w_0` (`<2^{40}` Ir), mapping `z,g` into the tower (`<2^{20}` Ir) inside `wrapper`. Each descent randomizes by fresh `e` (`z*g^e`, `<=14,394,100` Ir, inside `FIX_LLL` slack) and returns virtual log `l` up to a nonzero scalar (`H-SM, H-R, H-X`), so `x=(l(z*g^e)*l(g)^{-1}-e) mod r`; `verify` rejects wrong `x`.
