# ADAPTIVE.md: Band-D1 `6D+6D` Prefix-Slice Descent, Pure k=1 Boole + Wald Zero-Abort `B[0]`-Only 3-Gate Boot (`C_LLL_EB=1.56B`, `BOOT_ALPHA_G=0.0`, `BA=4.0`, `[175,91,13,1]`) & Proved `DESCBK`

## 1. Band-D1 `6D+6D` Prefix-Slice Descent, Pure k=1 Boole DAG & Zero-Abort `B[0]`-Only 3-Gate Boot

Pure `k=1` Boole descent (`LB=59.0`, `p0_floor=0.001`, **1,036 nodes**: 944-row `0.25`-bit `L_top=175` `plan59` over `cells[2..117]` + **92 exact `0.1`-bit bottom leaves** on `[54.4,59.0]->54.4`, `t_run=2^{112}` u) wrapped in unbounded i.i.d. fresh-`e` **zero-abort `B[0]`-only** 3-gate boot (Wald, `BA=4.0`, `BOOT_ALPHA_G=0.0`), `MONIC_M1` (`ALPHA=-0.995/-0.946` for sieve/DAG), 1-rung T2 ECM (`SEPARATION=0.60`), `2.0*psurv512_hi`, `boot=[175,91,13,1], ea=[2,1320]` (`x_EA=61.4167`):

1. **Band-D1 `6D+6D` Contiguous Prefix-Slice Radial Direct-Apply (`DESCBK_BANDED_ON=True`, `R>=20`, `exact_levels.py::banded_cell_ir`, `verify_band_d1`):**
   - For any `R>=20`, split `c=(a,b) in Z^6 x Z^6` (`|a|^2+|b|^2<=R^2`, exact half-ball `U[R]` verified via 5D/6D theta convolution `theta_6d6d_exact=True`) into `K in {16,24,32,48,64}` radial shells `S_m=floor(m*R^2/K)` (`m=0..K`). Store the `b`-vectors of `B_6(R)` in a single contiguous shell-ordered array (`E_b=P_6[R^2]` entries) with `K+1` prefix cursors per residue mod `p`; shell `j` of `a` (`|a|^2 in (S_j,S_{j+1}]`) scans the contiguous prefix `|b|^2<=S_{K-j}` (`radial_cov_exact=True`, exact covering factor `ak=sum_j Az[j]*P_6[S_{K-j}]/U[R]`, `1` `b1c_row` call per `a`-vector `rc=sum(Az)=(P_6[R^2]+1)/2`, `prefix_slice_exact=True`).
   - Reuses live-emulated `list_p1`/`list_b1_p2`/`b1_line`/`b1c_row`/`b1c_apply`/`b1c_big` (`0` new kernels) on Band-D1 primes `p in (2^8,2^{P_1}]` (`P_1 in [22..37]`, 1-list-node RAM `8*E_b+8*(K+1)*2^{P_1}<=2^{62}/16` B, `band_d1_ram_ok=True`) and Band-D2 lattice sieving (`SIEVE_HIT=5.99`) on `(2^{P_1},2^J]`.
   - **Airtight accounting & explicit `H5` scope:** Includes Rosser-Schoenfeld Mertens remainders (`h_1=ak*ns*(ln(P_1/8)+0.02)*C_LAT_APPLY`, `h_2=ns*(ln(J/P_1)+0.002)*SIEVE_HIT`; live `mertens_16_8=0.68418<=ln(2)+0.02`). Extra covering cells `(ak-1)*U[R]` are charged in `h_1`, `scan/zero`, and Stage-1 survivor counts (`Ba=U[n]*(ak*Ai+A9)`, `BX` on bottom sub-bins), plus a `16`-Ir integer check `|a|^2+|b|^2<=R^2` discarding out-of-ball cells before Stage-2 cofactorization (`DO`/`Db`) and usable counting (`B0`). Band-D1's `1/p` ideal density on `(2^8,2^{P_1}]` is explicitly declared under **`H5`** alongside Band-D2 (NOT unconditional), corroborated live on 20 real BN254 special-q `(L_q,P)` pairs (66b `g` & 68b `f` Bareiss lattices x 10 `O_g` ideals: mean `1.00016`, `[0.99241,1.00702]`, `0.052s`). Yields **`11.1594` Ir/cell** at `R=103` (`K=48,P_1=34,ak=1.064423,ram=2^{45.6732}` B) and **`11.2270` Ir/cell** at `R=72`.
2. **Zero-Retry `k=1` DAG (`p_descent_fail=0`):** 1,036 nodes (`mu_min>=502.06>=500`, `p0_max<=0.003968<=0.005`), pre/post-norm gates, `tdiv20`:
   - **`H5`:** `P(M=0|slot)<=max(0.001,(1+0.5*mu)^{-1})` + `1/p` ideal incidence on Band-D1 & Band-D2 (§2/`diagnostics`). **`H5-W`:** gated candidates `<=2.0*psurv512_hi`.
   - **`H5-C` (`G===1.0` on `[54.4,59.0]` & 46-Bin Exact `0.1`-Bit Partition):** `G_HI_ONE_ON=True` (`verify_h5c_omitted_incidence()`: 6 exhaustive regimes `obs/pred_g1<=0.9861`; 500 live peeled descents `obs_omit=0.0940`, `3SE<=0.1332<=0.1614<0.2546`). `BOT_SUBBINS_ON=True` partitions `[54.4,59.0]` into 46 exact `0.1`-bit sub-bins (`part_err=0.00e+00`, `R_f,R_g in [58..69]`, `bot_mu_min>=1835.98`, `bot_p0_max<=0.001089`).
   - Boole + Wald: `Phi_tree<=0.522937<=0.60`, **`E[runs/log]<=2.096156<=2.50`**. **H-ECM/H-SEP:** all DAG + boot targets verified (`min_iv_ratio>=1.0052`).
3. **Zero-Abort `B[0]`-Only 3-Gate Boot (`[175,91,13,1]`, `sc=2` `KNAP-SG`, Zero `H-EB2`, Zero LLL Abort):**
   - **Uncapped Bareiss LLL (`P(Abort)===0`) & Empirical Mean-Work Premise `E[lll_ir]<=1.56B` (`H-EB3`):** Uniform `e in [1,r-1]` runs uncapped deterministic `11/40->9/10` Bareiss LLL (`boot_dp.py::bareiss_lll_12d_counted`, `P(Abort)===0`, WC `FIX_LLL=41B>=39,973,153,212`). Wald's identity requires only `E[W_1]` (no work/success independence); `E[lll_ir]<=1.56B=C_LLL_EB` is declared under `H-EB3`, backed by `4,096` `MT19937` prod runs (`mean=1.0561B, std=14.24M, max=1.1087B`; Maurer-Pontil `delta=1e-9` `[0,41B]` surrogate envelope `1.5579B<=1.56B`).
   - **Zero Post-Selection & Elimination of `H-EB2` (`v=B[0]` Only):** Inspects only `v=B[0]` (`4,028/4,096=98.3398%` `O_h`-primitive & `<128/160`b; skips non-primitive with zero `B[1..11]` search). Thus `kept_pairs===0`, `boot_dp_pair_loss===0.0` (**`H-EB2` eliminated**), `CS=1,762,375,232<=1.763B` Ir, `E[W_trial]<=2^{31.993}` Ir.
   - **3-Gate Cascade (`BOOT_3GATE_ON=True, BOOT_SG_ON=False`):** Gate-1 (`<=1320` at `61.4167`), 2 intermediate 1-rung T2 ECM gates `(24,1100.0)` (`88.0`b) & `(60,640.0)` (`131.5`b), final ECM to `168.9583` (`<=13` A-primes, `<=1` B-prime `<=2^{175}`), Step B (`<=2^{57.997}` Ir, charged `2^{59}`) deferred past Gate-3.
   - **Boot Premises (`H-EB0`, `H-EB1`, `H-EB3`; `H-EB2` Eliminated):**
     - **`H-EB0`/`H-EB0-3G`:** `2.0*psurv512_hi` + `df_sg` (`boot_2gate_mono=True`, `surv_exact_nl=1.0727+-0.0150`, `surv_margin=2.7912`).
     - **`H-EB1` (Declared Exploratory Stage-4 Count-Restricted 3-Gate Premise on `E_use(N)`, `BA=4.0`, `BOOT_ALPHA_G=0.0`):** For `E_use(N):={P_1<=2^{175}, N_{>61.4167}<=2^{1320}, N_{>88.0}<=2^{1100}, N_{>131.5}<=2^{640}, #A<=13, #B<=1}`, `H-EB1` is declared directly as the Stage-4 Pomerance extension of `H1`: `P(E_use(N))>=(1/BA)*P_df_sg(E_use;m)` at `BA=4.0, BOOT_ALPHA_G=0.0` (exploratory heuristic, NOT an analytic production-transfer proof).
     - **`H-EB3` & Multi-Regime Corroboration (`part='boot_evidence'`, `~7.6s`):** (1) `4,096` prod `B[0]` lats: `mean_s16=16.4681+-0.1817` (`alpha_emp=-1.2960`), `fm=1.0815+-0.0182` (`3SE LB=1.0270`), `fm_nl=1.0768+-0.0165`, `boot_prob>=8.6241e-17` (stress `BA=8.0`->`75.632913`, `4x`-surv->`75.690918`); `prod_lll_eb_replay` `0` errs, envelope `1.5579B<=1.56B`. (2) `prod_s20_512_audit` (`498/512` primitive `1711`b norms, `0` errs): `s(16,20]=4.4929+-0.4221` vs `4.5926+-0.3816` (`ratio=0.9783`), tail survival `1.017..1.667x` (`t=15..55`, `p<=2^{20}` only). (3) Miniature (`boot_mini5a/5b` `14,784` lats `6/6` ratios `>=0.6307`; `matched_3g_accept_audit` exact `E_use`): `u=-3` (`300` lats: `15/14.59=1.0280`, 95% CI `[0.5560,1.5305]`, `ctrl=16`), `u=+5` (`600` lats: `12/17.10=0.7019`, 95% CI `[0.3529,1.1523]`, `ctrl=16`); `dp_quadrature_check` `df96/df192=0.7125..0.7316`, `cont_mc/df96=1.928..2.116`. Scoped to miniature/quadrature regimes; production transfer rests on `H-EB1`.
   - **Exact `0.5`-Bit (`sc=2`) `KNAP-SG` (`fd_bounds.py::boot_gate_knapsack_sg`):** Integer DP weights `floor(2*I)` and caps `floor(2*tau)` (`boot_gate_knapsack_ok=True`).

## 2. Empirical Diagnostics (`{"part": "diagnostics"}`, `7/7` PASS)

1. **`MONIC_M1` Miniature (`u=5, p=27631, r=27481`):** 100 matched-`q` ideals + 6 live replays: `0/100` zeros vs `19.80` bounds, Fano `<=1.50`, H5-W `0.9763<1.00`, `prod_mu_cons_over_mod_min=1.65>=1.5`.
2. **24 Production Special-q + 24 Boot 12D Lattices:** Bareiss `9/10` reduced live (`q in [2^{65},2^{212}]`), `3,456` boot candidates gated (`0` fails).
3. **Quadratic-Tower Analogues (`u=13, 2`):** `0/224` zeros (`u=13`), 64 live strict-`k=1` roots + 9,870-root dataset (`u=2`, `pooled_oe_fail=0.7935<0.85`).

## 3. L-LA via Cauchy-Binet Gram Operator (`(63.5,63.5)`, `exc=0.0387`, `W=14`)

Zero-skip 9-scale `2^{20}..2^{28}` `W=14` `H3` ladder (canonical 50-run seeds `201..206`/`201..204`, `50/50` zero-loss, `min_ncols_all50=4>=3`, `min_ncols_28=76>=50`, `max_rel_fit_err=0.1300<0.15`, `beta=4.809>1.4`, peel `exc_crit=0.037352<0.0387`, `h=0.998490`) feeds unmodified `M` (`0` drops, `NU_SW=NU_L=3.5e-6`, `K5=11.20`, `W_ROW=20.5`, `TAB_R=1.00`, `NC=5.0e-7`) to `M_gram=M_prod^T D_alpha M_prod` (`RANK-BRIDGE.md` §1; `main_matrix<=1.37057e-8`, `_seg_mont4_cios=162<=167`, `bw=(384,24)`, `mem_1own<=2^{59.3440}` B).

## 4. Plan-Dependent Numbers & `KNAP-SG` (`proof.md` §§4, 9)

Band-D1-optimal Lagrangian DP (`lam=1.50e26`) + exact `sc=2` `KNAP-SG` `0.25`-bit `L_top=175` `plan59` (`944` rows) + `92` `0.1`-bit bottom leaves (`1,036` nodes, `p0_floor=0.001`, `BA=4.0, D2=2.0, BOOT_ALPHA_G=0.0`): `mu_min>=502.06`, `p0_max<=0.003968`, `bot_mu_min>=1835.98`, `bot_p0_max<=0.001089`, `Phi_tree<=0.522937`, `E[runs/log]<=2.096156`, `boot_prob>=8.6241e-17`, `boot_root_bytes<=2^{61.9455}` B, `bbw<=6.1442e23, bbp<=0.011821, bbc<=11.612`, `two_dag<=73.465265`, `two_boot_exp<=73.147480`, **`two_logs<=2^{74.315104346}`**, claim **`<=2^{75.528948296}`**.

## 5. DESCBK: Six Proved Descent Constants (`part='descbk'`)

|Constant|Typed|Proved|Live Proof|
|---|---:|---:|---|
|`SIEVE_HIT`|20.0|5.99|`+ls64 ld64b` `desc_sieve_hit8` (`5.51<=5.983<=5.99`, `9/9` live `0` errs); Band-D1 `6D+6D` (`R>=20`) reuses Band-1 `b1c_row`/`b1c_apply`|
|`SCAN`/`ZERO`|2.0 / 0.25|43/256 / 34/1024|4x `desc_scan8_u8`, 16x `desc_zero16`; 8x `DB_F8` Citardauq `_desc_bound_q2_line8` (`0.171875+140/(0.7087*R)` for `R<20`)|
|`PAIR_SETUP`|7.7088e7|8,323,000|`univ_pair_setup_p59_ir_int=8,322,133` (`+ls64` Bareiss 8-stage `9/32->3/4`)|
|`IDEAL`|2^26|2^24|`6*215*45*mul_L(4)=16,602,300<16,777,216`|
|`FIX_LLL`|2^40|41B (WC) / `C_LLL_EB=1.56B` (`H-EB3`)|`univ_boot_wc_ir_int=39,973,153,212<=41B`; `H-EB3` `E[lll_ir]<=1.56B` (`4,096` runs `mean=1.0561B, max=1.1087B`; `[0,41B]` envelope `1.5579B<=1.56B`)|
|`OMEGA_BITS`|16|20|`tdiv20` (`82,025` primes `<=2^{20}`)|
