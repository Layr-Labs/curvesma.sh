# ADAPTIVE.md: Pure k=1 Boole + Wald Zero-Abort Zero-`H-EB2` `B[0]`-Only Count-Cap-Free 3-Gate Boot (`C_LLL_EB=1.56B`, `BOOT_ALPHA_G=0.0`, `BA=6.0`, `[175,96,22,0]`), `0.25`-Bit `L_top=175` `plan59` & Proved `DESCBK`

## 1. Pure k=1 Zero-Retry Boole + Wald i.i.d. Zero-Abort `B[0]`-Only 3-Gate Boot, `0.25`-Bit `L_top=175` `plan59` & 46-Bin `[54.4,59.0]`

Pure `k=1` Boole descent (`LB=59.0`, `p0_floor=0.001`, **1,036 nodes**: 944-row `0.25`-bit `L_top=175` `plan59` over `cells[2..117]` + **92 exact `0.1`-bit bottom leaves** on `[54.4,59.0]->54.4`, `t_run=2^{112}` u) wrapped in unbounded i.i.d. fresh-`e` **zero-abort `B[0]`-only** 3-gate boot (Wald, **conservative `BA=6.0`**, **zero boot Murphy-alpha credit `BOOT_ALPHA_G=0.0`**), `MONIC_M1` (`ALPHA=-0.995/-0.946`), 1-rung T2 ECM (`SEPARATION=0.60`), `2.0*psurv512_hi`, `boot=[175,96,22,0], ea=[0,1340]` (`x_EA=59.0`, zero factor-count caps):

1. **Zero-Retry `k=1` DAG (`p_descent_fail=0`):** 1,036 nodes (`mu_min>=500.67>=500`, `p0_max<=0.003979<=0.005`), pre/post-norm gates, `tdiv20`:
   - **`H5`:** `P(M=0|slot)<=max(0.001,(1+0.5*mu)^{-1})` (§2/`diagnostics`). **`H5-W`:** gated candidates `<=2.0*psurv512_hi`.
   - **`H5-C` (`G===1.0` on `[54.4,59.0]` & 46-Bin Partition):** `G_HI_ONE_ON=True` (`verify_h5c_omitted_incidence()`). `BOT_SUBBINS_ON=True` partitions `[54.4,59.0]` into 46 exact `0.1`-bit sub-bins (`part_err=0.00e+00`, `R_f,R_g in [58..69]`, `bot_mu_min>=1782.79`, `bot_p0_max<=0.001121`).
   - Boole + Wald: `Phi_tree<=0.550742<=0.60`, **`E[runs/log]<=2.225888<=2.50`**. **H-ECM/H-SEP:** `536` targets / `550,764` intervals (`min_iv_ratio=1.005293`).
2. **Zero-Abort `B[0]`-Only Zero-Count-Cap 3-Gate Boot (`[175,96,22,0]`, `KNAP-SG`, `sc=2`, Zero `H-EB2`, Zero LLL Abort):**
   - **Uncapped Bareiss LLL (`P(Abort)===0`) & Empirical Mean-Work Premise `E[lll_ir]<=1.56B` (`H-EB3`):** Each i.i.d. trial draws uniform `e in [1,r-1]` and runs **uncapped** deterministic `11/40->9/10` Bareiss LLL (`bareiss_lll_12d_counted`) to completion (`P(Abort)===0`, universal WC `FIX_LLL=41B>=40,692,920,651`). Wald's identity (`E[sum_{i=1}^T W_i]=E[T]*E[W_1]`) requires only an upper bound on mean trial work `E[W_1]`; `E[lll_ir]<=1.56B=C_LLL_EB` Ir is declared inside `H-EB3`, backed by `N=4,096` production runs (`mean=1,056,116,551.3`, `std=14,242,570.7`, `min=1,004,611,405`, `max=1,108,732,594`; `[0,41B]` `delta=1e-9` surrogate envelope `1,557,899,463.3<=1.56B`).
   - **Zero Post-Selection & Elimination of `H-EB2` (`v = B[0]` Only):** Inspects **exclusively `v=B[0]`** (`4,028/4,096=98.3398%` `O_h`-primitive; skips `68/4,096` non-primitive lattices). Thus `kept_pairs===0`, `boot_dp_pair_loss===0.0` (**`H-EB2` eliminated**), `CS=1,762,375,232<=1.763B` Ir, `E[W_trial]<=2^{31.9309}` Ir.
   - **3-Gate Cascade (`BOOT_3GATE_ON=True, BOOT_SG_ON=False`):** Gate-1 (`<=1340` at `x_EA=59.0`, deterministically implying `#A<=22` and `#B==0` since `23*59=1357>1340`), 2 intermediate 1-rung T2 ECM gates `(24,1100.0)` (`88.0`b) and `(60,640.0)` (`131.5`b), final ECM to `175`b, deferred Step B (`<=2^{57.997}` Ir, charged `2^{59}` Ir).
   - **Boot Premises (`H-EB0`, `H-EB1`, `H-EB3`; `H-EB2` Eliminated):**
     - **`H-EB0`/`H-EB0-3G`:** `2.0*psurv512_hi` + `fd_bounds.py::joint_u2`/`df_sg` (`boot_2gate_mono=True`, `boot_dp_surv_exact_nl=1.0727+-0.0150`, `boot_dp_surv_margin=2.7912>=1.0`).
     - **`H-EB1` (Declared Exploratory Count-Cap-Free 3-Gate Premise on `E_use(N)`, `BA=6.0`, `BOOT_ALPHA_G=0.0`):** Define `E_use(N):={P_1(N)<=2^{175}, N_{>59.0}<=2^{1340}, N_{>88.0}<=2^{1100}, N_{>131.5}<=2^{640}}` (zero factor-count caps). Under `df_sg`, `E_use` decomposes into standard NFS `H1` smoothness `P(P_1(N)<=2^{175})=rho(9.78)=6.26e-11` times conditional 3-gate retention `2.93e-5`. Under `exploratory-v1`, we declare `P(E_use(N))>=(1/BA)*P_df_sg(E_use;m)` at conservative `BA=6.0` (`BOOT_ALPHA_G=0.0`), corroborated across four regimes in `part="boot_evidence"`:
       1. *ALL `4,028/4,096` REAL production `1711`-bit `B[0]` norms up to `p<=2^{24}` (`prod_s24_4096_audit`, `1,077,871` primes, `0` live replay errs on `[0,1]`):* `s(0,16]=16.4681+-0.1817` vs `15.6199+-0.1796` (`ratio=1.0543`), `s(16,20]=3.8937+-0.1321` vs `3.8303+-0.1288` (`1.0166`), `s(20,24]=3.8262+-0.1471` vs `3.9843+-0.1486` (`0.9603`), `s(0,24]=24.1880+-0.2684` vs `23.4346+-0.2663` (`1.0321`). All 6 LLL-norm and cross-band correlations lie within `1/sqrt(4028)=0.0158` of zero (`bl_s16=-0.0064`, `bl_s20=+0.0134`, `bl_s24=-0.0075`, `s16_s20=+0.0083`, `s16_s24=-0.0032`, `s20_s24=-0.0075`). Matched-`u_1` Gate-1 rare-tail survival `P_prod(s(0,24]>=t)/P_rand`: `t=24 (1.018)`, `48 (1.095)`, `72 (0.871)`, `84 (1.235)`, `96 (1.750)`, `108 (1.000)`. **4-quartile LLL-norm decoupling (`Q1..Q4` by `bit_length(N)`, `1,007` norms/quartile):** `P(s16>=16 & s(16,24]>=20)=0.0775, 0.0745, 0.0814, 0.0785` — flat from shortest (`1695..1710`b) to longest (`1714..1720`b) `B[0]` norms. Also `4,096`-lat `s16`: `fm=1.0815+-0.0182` (`3SE LB=1.0270`), `fm_nl=1.0768+-0.0165` (`3SE LB=1.0273`), `boot_prob>=4.9433e-17`, `2x` stress `BA=12.0`->`75.806395`, `4x`-surv->`75.909885`.
       2. *`400,000`-lattice `191`-bit `u=-55` real 12D `K_h`-LLL `B[0]` rare-tail `u`-scaling ladder (`rare_tail_u_ladder`, `p=323,505,271, r=323,487,121`, `m_ref=190.8`b, exact production relative ratios, zero count caps, `23/23` live Python hit replays `0` errs):* `u=3.50` (`20k` lats, `L=54.51`, `p_df=1.027e-3`: `obs=21, ctrl=21, exp=19.93`, `obs/df=1.054`, `obs/ctrl=1.000`, `g1=1.1192`), `u=4.40` (`400k` lats, `L=43.36`, `p_df=2.990e-5`: `obs=15, ctrl=14, exp=11.60`, `obs/df=1.293`, `obs/ctrl=1.071`, `g1=1.1469`), `u=4.80` (`400k` lats, `L=39.75`, `p_df=1.020e-5`: `obs=4, ctrl=3, exp=3.96`, `obs/df=1.011`, `obs/ctrl=1.333`, `g1=1.2301`), plus deep Gate-1 tail `u=5.20 -> 1.3231` (`3202/2420`) and `u=5.60 -> 1.3569` (`1821/1342`). Directly probes the `10^{-5}` joint rare-tail regime matching production conditional 3-gate retention (`2.93e-5`), with zero downward drift across `u`.
       3. *Exact-ratio live miniatures & quadrature (`boot_mini5a/5b` `14,784` lats `0` errs; `mini_3g_iid_m3/p5`; `dp_quadrature_check`):* `u=-3` (`400` lats: `15/11.96=1.2537`, `obs/ctrl=1.000`, 95% CI `[0.6746,1.9350]`); `u=+5` (`600` lats: `10/17.21=0.5812`, `obs/ctrl=0.5882`, 95% CI `[0.2363,0.9619]`), both `>1/6=0.1667`; `df96/df192=0.70268..0.72175`, `cont_mc/df96=1.710..1.801`.
   - **Exact `0.5`-Bit (`sc=2`) `KNAP-SG`:** Integer DP weights `floor(2*I)` and caps `floor(2*tau)` (`boot_gate_knapsack_ok=True`).

## 2. Empirical Diagnostics (`{"part": "diagnostics"}`, `7/7` PASS)

1. **`MONIC_M1` Miniature (`u=5, p=27631, r=27481`):** 100 matched-`q` ideals + 6 live replays: `0/100` zeros vs `19.80` bounds, Fano `<=1.50`, H5-W `0.9763<1.00`, `prod_mu_cons_over_mod_min=1.65>=1.5`.
2. **24 Production Special-q + 24 Boot 12D Lattices:** Bareiss `9/10` reduced live (`q in [2^{65},2^{212}]`), `3,456` boot candidates gated (`0` fails).
3. **Quadratic-Tower Analogues (`u=13, 2`):** `0/224` zeros (`u=13`), 64 live strict-`k=1` roots + 9,870-root dataset (`u=2`, `pooled_oe_fail=0.7935<0.85`).

## 3. L-LA via Cauchy-Binet Gram Operator (`(63.5,63.5)`, `exc=0.0387`, `W=14`)

Zero-skip 9-scale `2^{20}..2^{28}` `W=14` `H3` ladder (canonical 50-run seeds `201..206`/`201..204`, `50/50` zero-loss, `min_ncols_all50=4>=3`, `min_ncols_28=76>=50`, `max_rel_fit_err=0.1300<0.15`, `beta=4.809>1.4`, peel `exc_crit=0.037352<0.0387`, `h=0.998490`) feeds unmodified `M` (`0` drops, `NU_SW=NU_L=3.05e-6`, `K5=10.60`, `W_ROW=20.5`, `TAB_R=1.00`, `NC=3.8e-7`) to `M_gram=M_prod^T D_alpha M_prod` (`RANK-BRIDGE.md` §1; `main_matrix<=1.04163e-8`, `LA_MONT4_IR=167>=162`, `bw=(384,24)`, `mem_1own<=2^{59.3274}` B).

## 4. Plan-Dependent Numbers & `KNAP-SG` (`proof.md` §§4, 9)

2-zone Lagrangian DP (`lam=1.9e26`) + exact `sc=2` `KNAP-SG` `0.25`-bit `L_top=175` `plan59` (`944` rows) + `92` `0.1`-bit bottom leaves (`1,036` nodes, `p0_floor=0.001`, **`BA=6.0, D2=2.0, BOOT_ALPHA_G=0.0`**): `mu_min>=500.67`, `p0_max<=0.003979`, `Phi_tree<=0.550742`, `E[runs/log]<=2.225888`, `boot_prob>=4.9433e-17`, `boot_root_bytes<=2^{59.5289}` B `<2^{64}` B, `bbw<=7.410e23, bbp<=0.011891, bbc<=11.612`, **`two_logs<=2^{74.839388170}`**, claim **`<=2^{75.639202464}`**.

## 5. DESCBK: Six Proved Descent Constants (`part='descbk'`)

|Constant|Typed|Proved|Live Proof|
|---|---:|---:|---|
|`SIEVE_HIT`|20.0|5.99|`+ls64 ld64b` `desc_sieve_hit8` (`34/8+1.26=5.51<=5.983<=5.99`, `9/9` live `0` errs)|
|`SCAN`/`ZERO`|2.0 / 0.25|43/256 / 34/1024|4x `desc_scan8_u8`, 16x `desc_zero16`; Citardauq `_desc_bound_q2_line8` (`0.21875+148/(0.7087*R)`)|
|`PAIR_SETUP`|7.7088e7|8,417,000|`univ_pair_setup_p59_ir_int=8,416,539` (8-stage `9/32->3/4` Bareiss)|
|`IDEAL`|2^26|2^24|`6*215*45*mul_L(4)=16,602,300<16,777,216`|
|`FIX_LLL`|2^40|41B (WC) / `C_LLL_EB=1.56B` (`H-EB3`)|`univ_boot_wc_ir_int=40,692,920,651<=41B`; `4,096`-run envelope `1.5579B<=1.56B`|
|`OMEGA_BITS`|16|20|`tdiv20` (`82,025` primes `<=2^{20}`, `536` ECM targets)|
