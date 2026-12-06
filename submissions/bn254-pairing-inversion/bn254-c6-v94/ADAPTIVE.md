# ADAPTIVE.md: Pure k=1 Boole + Wald Conservative `BA=4.0` 9-Gate Boot (`[174,89,14,1]`, `KNAP-SG`, `sc=2`), `0.25`-Bit `plan59` + 46-Bin `[54.4,59.0]` & Proved `DESCBK`

## 1. Pure k=1 Zero-Retry Boole + Wald i.i.d. `BA=4.0` 9-Gate Boot, `0.25`-Bit `plan59` & 46-Bin `[54.4,59.0]`

Pure `k=1` Boole descent (`LB=59.0`, `p0_floor=0.001`, **1,030 nodes**: 938-row `0.25`-bit `plan59` over `cells[2..117]` + **92 exact `0.1`-bit bottom leaves** on `[54.4,59.0]->54.4`, `t_run=2^{112}` u) wrapped in unbounded i.i.d. fresh-`e` 9-gate staggered-ECM boot (Wald, **conservative `BA=4.0`** — 2x more conservative than `bn254-c6-v84` and `4089395a`), `MONIC_M1` (`ALPHA=-0.995/-0.946`), 1-rung T2 ECM (`SEPARATION=0.60`), `2.0*psurv512_hi`, `boot=[174,89,14,1], ea=[2,1340]` (`x_EA=61.3958`):

1. **Zero-Retry `k=1` DAG (`p_descent_fail=0`):** 1,030 nodes (`mu_min>=500.53>=500`, `p0_max<=0.003980<=0.005`), pre/post-norm gates, `tdiv20`:
   - **`H5`:** `P(M=0|slot)<=max(0.001,(1+0.5*mu)^{-1})` (§2/`diagnostics`). **`H5-W`:** gated candidates `<=2.0*psurv512_hi`.
   - **`H5-C` (`G===1.0` on `[54.4,59.0]` & 46-Bin Exact `0.1`-Bit Partition):** `G_HI_ONE_ON=True` (`verify_h5c_omitted_incidence()`: 6 exhaustive smooth regimes `obs/pred_g1<=0.9861`; 500 live peeled descents `799->707`, `92` purged rows: `obs_omit=0.0940`, `3SE<=0.1332<=0.1614<0.2546`). `BOT_SUBBINS_ON=True` partitions `[54.4,59.0]` into 46 exact `0.1`-bit sub-bins (`part_err=0.00e+00`, `R_f,R_g in [58..67]` inside `cells[2..117]`, `bot_mu_min>=1559.55`, `bot_p0_max<=0.001281`), cutting bottom-band work `~3.3x`.
   - Boole + Wald: `Phi_tree<=0.476967<=0.60`, **`E[runs/log]<=1.911925<=2.50`**. **H-ECM/H-SEP:** `536` targets / `550,764` intervals (`min_iv_ratio=1.005293`).
2. **Conservative `BA=4.0` 9-Gate Staggered-ECM Boot (`[174,89,14,1]`, `KNAP-SG`, `sc=2`):**
   - Exact `11/40->9/10` Bareiss LLL (`FIX_LLL=41B>=40.70B`), `86.012/144` primitive distinct-`|N_g|` vectors (`22,019` norms in `boot_dp.b85`), Gate-1 `<=1340` (`x_EA=61.3958`), 8 tuned staggered 1-rung T2 ECM intermediate gates `BOOT_SG_GATES=((12,1278),(19,1215),(23,1138),(40,968),(46,862),(62,621),(73,486),(76,349))`, final ECM to `n_A=165.6146` (`<=14` A-primes, `<=1` B-prime `<=2^{174}`), Step B (`2^{59}` Ir) deferred past the last gate.
   - **Boot Premises (`H-EB0..3`) — Explicit Statistical Premise & Exact Production-Ratio Bridge:**
     - **`H-EB1` (Declared Exploratory Factorization Premise, Conservative `BA=4.0`):** Conditional on the norm size `m=ceil(log2|N_g|)` and ideal-primitivity / coprimality-to-6 of a reduced 12D Bareiss-LLL boot candidate, the prime factorization of the coprime-to-6 part of `|N_g|` obeys the standard random-integer Poisson-Dirichlet / Dickman smoothness law up to the empirical small-prime shift `ALPHA_G` and a **conservative factor `BA=4.0`** (2x more conservative than `BA=2.0` in `4089395a` and `bn254-c6-v84`), so the true acceptance probability of any monotone smoothness/gate indicator `E` is at least `(1/BA)=1/4` of the continuous random-integer model for `E`.
     - **Conditioned on `H-EB1`, Zero Extra Heuristic for Production 9-Gate Conditioning (`prod_df_sg_bridge_audit` in `part='boot_evidence'`):** The 9-gate staggered-ECM acceptance event is a deterministic indicator on the prime factorization of `|N_g|`. At the **exact production ratios** `(LB=59, L_top=174, r_mid=89, cap_A=14, tau1=1340, tau1/LB=22.71, all 8 intermediate gates, m=1800, 1850, 1900)`, `prod_df_sg_bridge_audit` verifies directly that our `ms=96` lower-bound Riemann discretization `df_sg` is strictly conservative vs `ms=192` (`df96/df192 = 0.70277, 0.69069, 0.67962 < 1`) AND strictly below the exact continuous Poisson-Dirichlet/Dickman Monte Carlo 9-gate integral (`cont_mc / df_sg(96) = 2.154..2.379`, `>=1.75` at every `m`), giving an effective `~8.6..9.5x` combined margin vs the continuous random-integer 9-gate integral!
     - **Scoped Empirical Corroboration (`H-EB0/2/3`, `boot_dp`, `boot_mini`, `part='boot_evidence'`):**
       1. *Production 256 lattices (`22,019` norms, `boot_dp.b85`) + live `(2^{16}, 2^{19}]` medium-prime band vs matched coprime-to-6 random integer controls (`rough_med_audit`):* Exact norm-size distribution, `<2^{16}` small-prime shift `ALPHA_G` (`1.0256+-0.0062`), live production 1,920-bit LLL norms in `(2^{16},2^{19}]` show `mean=2.3456` vs matched coprime-to-6 random integer controls `ctrl_mean=3.7187` and `moment_008_ratio=0.9533` vs `ctrl_moment_008_ratio=1.0854`, pair loss `<=1.80e-4` (`H-EB2`), and `+-3SE` norm-distribution margin (`H-EB3`, `boot_prob>=3.4114e-15`, `2x` stress `BA=8.0` -> `75.748183`, `4x`-surv -> `75.790469`).
       2. *Exhaustive miniature towers (`boot_mini5a/5b`, `14,784` lattices, `0` errs):* `6/6` ratios `>=0.6307`, `5/6` 95% CI LB `>=0.5260` (vs `1/BA=0.25`).
       3. *i.i.d. uniform-`e` matched 9-gate miniature corroboration with **paired-lattice ratio bootstrap** (`matched_9g_accept_audit` in `part='boot_evidence'`, sampling `e` i.i.d. uniformly from `[1,r-1]` and resampling `(o9[i], m9[i])` and `(o9[i], c9[i])` jointly by lattice):* `u=-3` (`30` i.i.d. lats, `use_9g_obs=57`, `ctrl=63`, `mod=55.19`, `obs/mod=1.0329`, paired 95% CI `[0.7984, 1.2742]`, `obs/ctrl=0.9048`, paired ctrl CI `[0.6769, 1.1961]`, `ret_9g/1g=0.3353` vs mod `0.3023`); `u=5` (`25` i.i.d. lats, `use_9g_obs=21`, `ctrl=26`, `mod=29.14`, `obs/mod=0.7206`, paired 95% CI `[0.4402, 1.0401]`, `obs/ctrl=0.8077`, paired ctrl CI `[0.4444, 1.4286]`, `ret_9g/1g=0.3443` vs mod `0.2815`). Explicitly scoped as miniature-regime corroboration (`tau1/LB=4.46..4.69` vs production `22.71`): it checks absence of 12D-LLL/gate factorization bias in miniature towers, while transfer to production `tau1/LB=22.71` rests on declared premise `H-EB1` + `prod_df_sg_bridge_audit`.
   - **Exact `0.5`-Bit (`sc=2`) 1D Nested-Suffix `KNAP-SG` (`fd_bounds.py::boot_gate_knapsack_sg`):** Integer DP weights `floor(2*I)` and gate caps `floor(2*tau)` tighten the 1-bit integer-floor slack on `0.25`-bit `plan59` while keeping default verification fast (`~6.5s`; `verify_boot_gate_knapsack_sg` exact argmax + brute-force checks, `boot_gate_knapsack_ok=True`).

## 2. Empirical Diagnostics (`{"part": "diagnostics"}`, `7/7` PASS)

1. **`MONIC_M1` Miniature (`u=5, p=27631, r=27481`):** 100 matched-`q` ideals + 6 live replays: `0/100` zeros vs `19.80` summed bounds, Fano `<=1.50`, H5-W `0.9763<1.00`, `prod_mu_cons_over_mod_min=1.65>=1.5`.
2. **24 Production Special-q + 24 Boot 12D Lattices:** Bareiss `9/10` reduced live (`q in [2^{65},2^{212}]`), `3,456` boot candidates gated (`0` fails).
3. **Quadratic-Tower Analogues (`u=13, 2`):** `0/224` zeros (`u=13`), 64 live strict-`k=1` roots + 9,870-root dataset (`u=2`, `pooled_oe_fail=0.7935<0.85`).

## 3. L-LA via Cauchy-Binet Gram Operator (`(63.5,63.5)`, `exc=0.0387`, `W=14`)

Zero-skip 9-scale `2^{20}..2^{28}` `W=14` `H3` ladder using canonical 50-run seeds `201..206`/`201..204` (`50/50` zero-loss, `min_ncols_all50=4>=3`, `min_ncols_28=76>=50`, `max_rel_fit_err=0.1300<0.15`, `beta=4.809>1.4`, peel `exc_crit=0.037352<0.0387`, `h=0.998490`) feeds unmodified `M` (`0` drops, `NU_SW=NU_L=3.5e-6`, `K5=11.20`, `W_ROW=20.5`, `TAB_R=1.00`, `NC=5.0e-7`) to `M_gram=M_prod^T D_alpha M_prod` (`RANK-BRIDGE.md` §1; `main_matrix<=1.37057e-8`, `LA_MONT4_IR=167>=162`, `bw=(384,24)`, `mem_1own<=2^{59.3440}` B).

## 4. Plan-Dependent Numbers & `KNAP-SG` (`proof.md` §§4, 9)

2-zone Lagrangian DP (`lam=(5.0e26,6.5e26)`) + exact `sc=2` `KNAP-SG` `0.25`-bit `plan59` (`938` rows) + `92` `0.1`-bit bottom leaves (`1,030` nodes, `p0_floor=0.001`, **conservative `BA=4.0`, `D2=2.0`**): `mu_min>=500.53`, `p0_max<=0.003980`, `Phi_tree<=0.476967`, `E[runs/log]<=1.911925`, `boot_prob>=3.4114e-15`, `boot_root_bytes<=2^{61.9246}` B `<2^{64}` B, `bbw<=1.3797e24, bbp<=0.012184, bbc<=11.612`, **`two_logs<=2^{74.755581135}`**, claim **`<=2^{75.669356006}`**.

## 5. DESCBK: Six Proved Descent Constants (`part='descbk'`)

|Constant|Typed|Proved|Live Proof|
|---|---:|---:|---|
|`SIEVE_HIT`|20.0|6.39|`desc_sieve_hit8` (`41/8+1.26=6.385<=6.39`, `9/9` live `0` errs)|
|`SCAN`/`ZERO`|2.0 / 0.25|13/64 / 10/256|`desc_scan8_u8`, `desc_zero16`|
|`PAIR_SETUP`|7.7088e7|11,640,000|`univ_pair_setup_p59_ir_int=11,630,688` (8-stage `9/32->3/4` Bareiss)|
|`IDEAL`|2^26|2^24|`6*215*45*mul_L(4)=16,602,300<16,777,216`|
|`FIX_LLL`|2^40|41,000,000,000|`univ_boot_wc_ir_int=40,692,920,651` (`11/40->9/10` Bareiss)|
|`OMEGA_BITS`|16|20|`tdiv20` (`82,025` primes `<=2^{20}`, `536` ECM targets)|
