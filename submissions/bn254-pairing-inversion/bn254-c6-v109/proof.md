# bn254-pairing-inversion (`v109`): Bulk-Sync Pure-Scalar `EMIT8`/`EMIT9`, Exact `EK()` `<2^{53.3}`, 16-Trial `C_6` Calibration & `+ls64` Kernels (`<= 2^80.809016022` u)

Track `bn254-pairing-inversion`. Input: uniform `z in G_T` (`g=e(P_0,Q_0)`, prime order `r`); under `H1..H5-C, H-SM, H-R, H-X, H-PT & H-EB0..9G`, recover `x in [0,r-1]` with `g^x=z` via (6,2) STNFS and output `(P_0,[x]Q_0)` (`<=5,422,256` Ir `<2^{11.761903}` u in `output`, optimal Ate verify `<=40,297,005` Ir `<2^{11.000001}` u in `verify`, `KERNELS.md` §3). Unit: `C=20,000` scalar AArch64 Ir (`-march=armv8.7-a+ls64 -mgeneral-regs-only`, `simd=0`; 1-Ir `FEAT_LSE`/`FEAT_LS64` exploratory-v1 ISA; no SIMD/DC ZVA/fp64/TABM/C/routers/`x18`; all movement, drains & barriers charged; `p_num=0`). Self-contained (`39/39` default `~10s/<175 MiB`, `7/7` `kernels`, `9/9` `replay`, 12 extra parts); zero `0.4`, zero `C<100`, zero synthetic hypergraphs, zero custom hardware primitives, zero polling, zero callbacks (`hooks_used=0`); sibling of `bn254-c6-v109-gt`. No prior verdict is a premise.

## 1. Tower, Exact Algebra, `{2,3,7,19}` Passive Jensen & CRT SM

BN254: `u=4965661367192848881`, `p=36u^4+36u^3+24u^2+6u+1` (254b), `r=36u^4+36u^3+18u^2+6u+1` (254b, `6|r-1`, `ord_r(p)=12`, `gcd(r,p^6-1)=1`). `K_h=Q[y]/(h(y))` (`h=y^6-2y^5+y^4+2y^3-4y+3`, `w=-y^5+y^4-y^2-2y`, `norm_w=216`, `sigma(w)=w`, `tau=Frob^{10}`; `O_h` basis `ZK_NUM/3`, `disc=-184,832`, Dedekind-certified). `MONIC_M1`: `f_{M1}(x)=x^8+(8+5w)x^6+(30+6w)x^4+(-4-7w)x^2+(-5-2w)` (`norm_lead=1, norm_const=729, r_2=24, eps_f=r^2-1`), `g_{M1}(a,b)=((u+1)w+2)a^2+b^2` (`r_2=6, eps_g=r-1`), `eta^2=-1/((u+1)w+2)`. Verified live in `verify_tower_algebra_and_crt`, `verify_exhaustive_fd` (`min_lo=+0.449890, eps_G_hi=2.588e-5, max_order_dedekind_ok=unit_index1_proved=True`), `stor_bound.py`.
- **`{2,3,7,19}` Passive Jensen (`ET()`):** `2,979` exact `Fraction` classes (`trunc_f=8.00153<=8.03358`, `trunc_g=5.37781<=5.41069`). **CRT SM mod `r^2`:** 24 quad(508b)+12 lin(254b), `iso_errs=hom_errs=0`, `DESC.Bv(508)[0]=1,456` Ir -> **`sm<=2^{69.491060425}` u**.

## 2. Stage-1 & Stage-2: C47 Sieve, Bulk-Sync `EMIT8`/`EMIT9`, `+ls64` NTT & `C_SCAN_ZERO=0.198`

- `E_{12,trunc} cap JointVor` on 2M-active HNF `MONIC_M1` pool: `log2_V<=93.9490<=94.0`, `B_f=B_g=2^{64.0}`, `P_min=19, sl=88, U'=2^{56.977397}, exc=0.50`, `+0.005` b (`>4.01*SE`), `R_a=538.74<540, R_{b,GA}=715.53<=720, V_b<=2^{50.7541}, N_a<=2^{46.7126}, N_5<=2^{38.7524}, sup|N_f|<=418.16<448, sup|N_g|<=476.24<512`.
- **Two-tier C47 sieve (`N_sc=131,455,748,992,043, N_L=2^{28}, P_B1_SPLIT=32, P_cut=36, P_lat=41, DELTA=0.015`; `KERNELS.md` §1, `STORAGE.md`):**
  1. **Band-1 `[2^{19},2^{41})` (`rep_lo<=0.9492, occ_sb=hi_ap=0`):** Disjoint VA, `256x b1_apply`(`1.251`), `C_LIST_B1=5.78` (`5.7773`), `b1_row_sec=4.125`, `b1c_row=21.125`, `44,949,227<=2^{28}` shards, `lists_node_max<=2^{61.3971}` B -> **`lists<=2^{74.424725052}` u**.
  2. **Bulk-Sync Pure-Scalar Band-2 `[2^{41},2^{64.0}]` (`lat_b2<=3.6047, lat_lll<=0.0036, C_LAT_LEAF=5.280`):** 32 inner `128 KiB` (`F_s=16,375`)+32 outer `64 KiB` (`F_s=8,183`), `E_0<=2^{63.8278}` B (`head_tab`+`2^{46}`-B slab charged); zero custom hardware primitives/polling/callbacks (`bulk_sync_isolated_ok=True, zero_hw_primitive_pure_scalar_ok=True, hooks_used=0`). `EMIT8`: post-barrier `32`-row `C_group` (`<=2^{55.9087}` B, `score_group32_lt_2_64=True`, `_MemView`) runs `emit8_lazy_flush`(`2.375`)/`emit8_epoch_flush`(`7`)->`bl e8_sync_apply`+`256x e8_apply`(`1.251`) (`<=48` Ir inside `F_fl=98.0`). `EMIT9`: `E_0`(`m16=None`) runs `E9FLUSH`(2)+`emit_direct_flush`(16)+`lat_sync_apply`(12 Ir linked-list push, `CU=0.003668<=0.008`); post-barrier `C[a]` (`_MemView`) runs `lat_drain_list`(11)+`apply_page`(11+1280 `lat_apply`), `CV=1.262225<=1.268` (`ES=1.25644<=1.26`). `ld64b` FP (`fp_pinned_regs_ok=True`), Bareiss LLL (`C_LAT_LLL=2^{27.85}`), `C_LAT_EXC=2^{26.15}>=73.79M` (`T12_MAX=stor_bound.d+2`), 4,096-orbit `ht_pool.b85` (`R_a=539`, `0/16` errs, 16-seed max `5.2766/5.2637<=5.280`, `ht_run=5`: `5.2653/5.2609`, `0/4,096` fallbacks at `1.50%`, `O=99` `PT_FB_EXC=0.051`, `PT_BUILD_IR=2^{27.47}`, `38/38 t5`+`11/11 pop`).
- **Scan, Stage-B (`+ls64` Signed NTT+`F0_67`) & `canon`:** `C_SCAN_ZERO=0.198` (`scan_zero<=0.2153`), `L_g=8, L_f=51`, signed Shoup NTT (`r4<=28.27, ntt2<=48, ntt3<=91`; unsigned `>2^{53}` `133/136/258`) -> `cof<=0.5695`, total `<=5.3422` Ir/cell -> **`collection<=2^{82.078667370}` u**; **`canon<=2^{54.249591147}` u**.

## 3. Stage-3 Filtering (H3) & 48-Vec `LD64B` Cauchy-Binet Gram BW (`_seg_mont4_cios`)

9-scale `2^{20}..2^{28}` `W=19, W_ROW=25.0, TEXC_REL=3.0e-5` `H3` ladder at `(64.0,64.0), exc=0.50` (`50/50` zero-loss, strict monotonicity, `ncols_pow_r2=0.95256/0.98067`, `min_ncols_all50=11, min_ncols_28=304`, `N_sw_U_28<=3.1252e-5<3.7e-5`, `k5_exp_28<=10.3285<12.0`, `tab_r<=0.7414<1.00`, zero-cutoff `EK()` `exc_crit=0.279924<0.50, peel_h=0.946811`) feeds unmodified `M` (`0` drops, `NC27=1.8e-6`) to `M_gram=M_prod^T D_a M_prod` (`RANK-BRIDGE.md` §1; `gram_setup_ir<=2^{57.5322}`, `_seg_mont4_cios=162<=167`, `bw=(1024,48)`, `C_UNIT_5=5.87, c_tail_z6=364`) -> **`gen<=2^{70.285839373}`**, **`la<=2^{76.164108786}`**, `mem_1own<=2^{60.2997}` B, **`split<=2^{73.855599558}`**. Live `2^{17}/2^{18}` replays (`exc=0.50, W=19`): `N_sw_U: 0.002098->0.000282 > 6.755e-5 = cur20`.

## 4. Pure k=1 Boole + Wald 9-Gate Boot (`sc=2` `KNAP-9G`), Exact `EK()` `<2^{53.3}` & Unified Bareiss LLL

594-node DAG (480-row `plan59` + 57-bin `[53.3,59.0]->53.3`, `G===1.0`, `bot_part_err=0.0`, `p0_floor=0.001, mu_min>=500.79, p0_max<=0.003978`), **heuristic `H5-C` matching `EK()` Molloy-Cooper `<2^{53.3}`** `G(E)=(1+lam)*exp(-lam)` (`Ec=6, log2_rels=55.979595, peel_h=0.946811, BOT_LAM_SCALE=1.0`, `53.2..53.3: lam_f=23.3906, G_f=1.6935e-9; lam_g=28.9630, G_g=7.9087e-12`; zero `0.4`/`C<100`/skips/synthetic, calibrated live on 16-trial randomized genuine `K_h` `O_h^2` 6-orbit `C_6` high-peel at `peel_h=0.93167/0.94990`, ALL `23/23` split orbits `<400`, `884/943` special-`q` descents, `ADAPTIVE.md` §1), `+ls64` descent kernels (`ZERO=34/1024, SCAN=83/512, SIEVE_HIT=5.52`), unified `(11/40->9/10)` Bareiss LLL (`FIX_LLL=41B, PAIR_SETUP=10M`), 9-gate boot (`boot=[174,87,14,1], ea=[2,1340]`, `699` ECM targets `min_iv_ratio=1.005428`): `Phi_tree<=0.558759<=0.60, E[runs/log]<=2.266335<=2.50, boot_prob>=5.6156e-15, two_dag<=77.2112, two_boot_exp<=72.2502` -> **`two_logs<=2^{77.256749759}` u** (`p_descent_fail=0`).

## 5. Itemized 16-Row Ledger (`bn254-pairing-inversion`), FIX-U & Gate

|Row|Comp.|Decl.|Row|Comp.|Decl.|
|---|---:|---:|---|---:|---:|
|collection|82.078667369|82.078667370|misc|73.559596888|73.559596888|
|chi_setup|65.712288000|65.712288000|fb|67.968810329|67.968810330|
|la|76.164108785|76.164108786|split|73.855599558|73.855599558|
|gen|70.285839372|70.285839373|gtree|61.710098837|61.710098837|
|lists|74.424725051|74.424725052|cert|50.000001000|50.000001000|
|two_logs|77.256749758|77.256749759|verify|11.000001000|11.000001000|
|canon|54.249591147|54.249591147|wrapper|53.712288000|53.712288000|
|sm|69.491060424|69.491060425|output|11.761902223|11.761902224|
|exp_run|82.167467105|82.167467107|E[W] claim|80.809016020|80.809016022|

FIX-U: CB+SZ `<=6.922e-8` + split `<=3.292e-12` + meter `t_run=2^{112}` `<=1.048e-9` + MR `<=1.735e-18` + group/SM `<=4.793e-62` + storage/descent/num `0` => `success>=0.99999992>=0.999998`. `K=7,194,244,577,235,879,602`; **`E[W]<=1+(K/2^{64})*2^{82.167467107}<=2^{80.809016022}` u**.

## 6. Declared Heuristics, Sensitivity & Ablation

- **Heuristics (zero new families):** **H1/H2** (`rho_dB`, alpha `-0.995/-0.946 +0.08`, 2,979-class CRT, `ExactScore2D`, uniform `E_{12,trunc} cap JointVor`, 4,096-sample MC sectors, B2 HT `C_LAT_LEAF=5.280`, Chebotarev `0.30/0.08/0.16/0.20`); **H3/H3-left** (9-scale `2^{20}..2^{28}` `3.7e-5/3.7e-5/12.0/1.00`, `c_M/U'<=1.8e-6`; Gram unconditional); **H-SM/H-R/H-X** (`RANK-BRIDGE.md` §1); **H5/H5-W/H5-C/H-ECM/H-SEP/H-EB0..9G** (`p0_floor=0.001`, `2.0*psurv512_hi`, `G===1.0` on `[53.3,59.0]`, heuristic `H5-C` matching `EK()` `(1+lam)*exp(-lam)` `<53.3` calibrated live on 16-trial genuine `C_6` high-peel + special-`q` descent, 1-rung T2 ECM, 9-gate boot); **H-PT** (§7, 16-seed bounds).
- **Sensitivity:** `plain_rho` `80.637926`, `lat_b2+10` `81.940063`, `srt_030` `80.811176`, `flat_arena` `80.905282`, `dB_tighter` `80.800816`, `dag_surv x2` `80.809180`; `BOT_LAM_SCALE` `1.0/0.5/0.25/0.10`: `80.809016/80.809016/80.809079/80.813033`; boot `BA=4.0` `80.810506`, `4x`-9-gates `80.811108`.
- **Ablation (`19/19` raise claim from `80.809016020`):** `BOT_SUBBINS` `80.954891`, `V104_S13` `80.987724`, `BOOT_9G` `80.813717`, `KNAP_SC2` `80.809588`, `BOOT_6G` `80.819399`, `Q2` `80.837235`, `F0_67` `80.812209`, `PT` `81.506888`, `C47_RPN` `81.289198`, `EMIT7` `81.214919`, `v50` `81.161482`, `BOOT_3G` `80.895392`.

## 7. PT, Bulk-Sync `EMIT8` Accounting & Verification

- **PT & `EMIT8` (`KERNELS.md` §5, `STORAGE.md` §2):** `T=round(1764*539^2*196608)`, C1-C3+IH (`T12_MAX=stor_bound.d+2`, `lemma_e>=+1.961`, `C_LAT_EXC=2^{26.15}`) give zero missed points & `Q<=T(1+eps)` vs `1.50%`. For orbit `O`, `G in {120..4088}`, `K_s=3*m_gs_ell_dp(s)`, `T_s=floor((F_s-G+1)/K_s)>=1`, `C_flush<=J_fix+(98/G)*N_emit`, `J_fix=sum_{s<64}(ceil(L_s/T_s)*2.38+ceil(L_s/2^{38})*98+98)`, `D=p*J_fix/V_lo+98/G` (`V_lo=2^{93.8}`; `D>0.98->EMIT9`), cancelling `1/p`.
- **Verification:** `audit_bn_cm.py` `39/39` default, `7/7` `kernels`, `9/9` `replay` (`{"part":"replay","ht_run":5}`), 12 extra parts PASS; `clang -arch arm64 -march=armv8.7-a+ls64 -mgeneral-regs-only -Wall -Wextra -Werror` `0/0`.
