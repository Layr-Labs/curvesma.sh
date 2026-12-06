# ADAPTIVE.md: Pure k = 1 Boole + Wald 9-Gate Boot, 46-Bin 0.1b Bottom Band (`Ct=54.4`), Cauchy-Binet Gram L-LA & Proved `DESCBK`

## 1. Pure k = 1 Zero-Retry Boole + Wald i.i.d. Kept-Candidate 9-Gate Boot & 46-Bin `[54.4,59.0]`

Pure `k=1` zero-retry Boole descent (`LB=59.0`, `p0_floor=0.001`, **572 nodes**: 480-row `0.5`-bit minimax `plan59` over `cells[2..117]` + **92 exact `0.1`-bit bottom leaf nodes** covering `[54.4,59.0]` on sides `f,g` directly to `54.4`, `t_run=2^{112}` u) wrapped in unbounded i.i.d. fresh-`e` 9-gate progressive early-abort boot (Wald's identity), `MONIC_M1` (`ALPHA=-0.995/-0.946`), 1-rung T2 ECM (`SEPARATION=0.60`), `2.0*psurv512_hi`, `boot=[174,87,13,1], ea=[2,1340]` (`x_EA=61.3958`):

1. **Zero-Retry `k=1` DAG (`p_node_abort=p_repeat_loss=p_descent_fail=0`):** Each of the 572 nodes (uniform `p0_floor=0.001`, `mu_min>=500.68>=500`, `p0_max<=0.003979<=0.005`) scans its ball once, enforces pre-norm (`|a_k|,|b_k|<2^{48}`, `ncrt=44`) and post-norm gates, strips primes `<=2^{20}` via `tdiv20` (`<=2^{59}` via `strip_price`), and takes its first usable relation:
   - **`H5` (Empty-Node Envelope):** `P(M=0|slot)<=max(0.001,(1+0.5*mu)^{-1})` (tested in §2/`diagnostics`).
   - **`H5-W` (Survivor Bound):** Expected gated candidates entering cofactorization per node `<=2.0*psurv512_hi`.
   - **`H5-C` (`G===1.0` on `[54.4,59.0]` & 46-Bin Exact `0.1`-Bit Bottom Partition):** `G_HI_ONE_ON=True` sets `G===1.0` unconditionally on `[2^{54.4},2^{59.0}]` (`verify_h5c_omitted_incidence()`: 6 exhaustive smooth regimes `obs/pred_g1<=0.9861<1.0`; 500 live special-`q` descents after real peeling `799->707`, `92` purged rows: `obs_omit=0.0940`, `3SE<=0.1332<=0.1614<0.2546`). Rather than pricing all primes in `[54.4,59.0]` at one coarse `R=72` ball, `BOT_SUBBINS_ON=True` partitions `[54.4,59.0]` into **46 exact `0.1`-bit sub-bins** `[54.4+0.1k, 54.5+0.1k]` matching `g`'s native `0.1`-bit mesh (`bot_subbins_part_err=0.00e+00 < 1e-12`). Each sub-bin `(a,b)` descends directly to `J_bot=54.4` (zero extra DAG depth, zero new premises) using its own monotone radius `R_f,R_g in [58..67]` (all inside `cells[2..117]`, verified by `verify_cells_theta`), conservative upper norm `BW=(b+log2 U[R])/12` subtracting `a`, and conservative lower norm `DD=(a+log2 U[R])/12` subtracting `b` for sieve survivors (`bot_subbins_mu_min>=1559.55>=500`, `bot_subbins_p0_max<=0.001281<=0.005`), cutting bottom-band work `~3.3x`.
   Under `H5`, `H5-W`, `H5-C`, Boole gives `Phi_tree<=0.479971<=0.60`, so Wald gives **`E[runs/log]<=1/(1-Phi_tree)<=1.922968<=2.50`**. **H-ECM** & **H-SEP (`>=0.60`)** verify `756` targets / `765,802` intervals (`min_iv_ratio=1.005368`).
2. **Wald i.i.d. Fresh-`e` 9-Gate Progressive Boot (`boot=[174,87,13,1], ea=[2,1340]`, `df_sg` + Half-Bit `KNAP-9G`):**
   - Each attempt draws uniform `e in [0,r-1]`, runs exact `11/40->9/10` Bareiss LLL (`FIX_LLL=41B>=40.70B`), keeps `O_K`-primitive distinct-`|N_g|` vectors (`86.012/144` mean, `K_min=62`, `22,019` norms in `boot_dp.b85`), strips `<=2^{61.3958}` (Gate-1 `<=1340`), then runs **8 progressive 1-rung T2 ECM early-abort gates** `BOOT_SG_GATES=((12,1278),(18,1209),(23,1135),(40,963),(46,854),(62,608),(73,466),(76,339))` (`73.375..150.042` b; note the high-band gates `(73,466)` and `(76,339)` forbid 3-giant-prime and 2-giant-A+B-child packings in `KNAP-9G`), then final ECM to `n_A=163.2188`, with Step B (`<=2^{58.092}` Ir, charged `2^{59}` Ir) deferred past Gate-9.
   - **Population-Space Boot Premises (`H-EB0`, `H-EB0-9G`, `H-EB1`, `H-EB2`, `H-EB3`):** Identical structure to `H-EB0..3G`/`H-EB0-6G` (zero new heuristic families): `H-EB0` (`2.0*psurv512_hi`, small-prime `1.0735+-0.0065`); `H-EB0-9G` (`fd_bounds.py::joint_u2` + `df_sg`, total boot ECM `72.04e9` Ir/lat, `boot_2gate_mono=True`, `part='boot_evidence'` audits all 8 intermediate scaled gates: `u=-3` `obs/mod in [0.4872,0.7934]<=1.0`, `u=+5` `[0.3462,0.6265]<=1.0`); `H-EB1` (`BA=2.0`, `boot_mini` `14,784` lattices `0` mismatches, `6/6` point `>=0.6307`, `5/6` CI LB `>=0.5260`, `(u=5,L=18)` `0.7717` CI `[0.4911,1.1083]`); `H-EB2` (`2^{30}*E[Q]`, pair loss `<=1e-4`); `H-EB3` (`256` i.i.d. lattices `+-3SE`, `boot_prob>=4.8590e-15`, `BA=4.0` -> `75.743372`, `4x`-all-9-gates-surv -> `75.768681`).
   - **Exact Half-Bit (`sc=2`) 1D Nested-Suffix `KNAP-9G` (`fd_bounds.py::boot_gate_knapsack_sg`):** Because all 9 cofactor caps `(b_j, tau_j)` are nested suffixes `[b_j, n_A)`, scaling weights/caps by `sc=2` (`floor(2*a_i)` vs `floor(2*tau_j)`) collapses the 9-constraint knapsack to an exact 1D Pareto DP with zero floor loss on `0.5`-bit A-child endpoints while preserving `U_exact<=U_sc2<=U_sc1` unconditionally (`verify_boot_gate_knapsack_sg` verifies exact argmax certificates, monotonicity vs `sc=1`, and exhaustive brute-force on reduced + 48 random fractional/multi-gate instances, `boot_gate_knapsack_ok=True`, zero new premises).

## 2. Empirical Diagnostics (`{"part": "diagnostics"}`, `7/7` PASS, `< 256 MiB` RSS)

1. **`MONIC_M1` Miniature (`u=5, p=27631, r=27481`):** 100 matched-`q` ideals + 6 live replays: `0/100` zeros vs `19.80` summed bounds, Fano `<=1.50`, H5-W `0.9763<1.00`, `prod_mu_cons_over_mod_min=1.65>=1.5`, `true=1.70>=1.5`.
2. **24 Production Special-q + 24 Boot 12D Lattices:** Bareiss `9/10` reduced live (`q in [2^{65},2^{212}]`), `3,456` boot candidates gated (`0` fails).
3. **Quadratic-Tower Analogues (`u=13, 2`):** `0/224` zeros (`u=13`), 64 live strict-`k=1` roots + 9,870-root dataset (`u=2`, `pooled_oe_fail=0.7935<0.85`).

## 3. L-LA via Cauchy-Binet Gram Operator (given `H-R`) (`(63.5,63.5)`, `exc=0.0394`, `W=14`)

Zero-skip 9-scale `2^{20}..2^{28}` `W=14` `H3` ladder (`(63.5,63.5), exc=0.0394, TEXC_REL=2.0e-6`, `nf=365.05, ng=460.18`, **50/50** zero-loss, `min_ncols_all50=3`, `min_ncols_28=83>=50`, `max_rel_fit_err=0.0944<0.15`, peel `exc_crit=0.037349<0.0394`, `surplus_u>=2.159e-5`, `h=0.998490`) feeds unmodified `M` (`0` drops, `NU_SW_CAP=NU_L_CAP=3.5e-6`, `K5_CAP=11.20`, `W_ROW=20.5`, `TAB_R_CAP=1.00`, `NC_CAP=5.0e-7`) to `M_gram=M_prod^T D_alpha M_prod` (`RANK-BRIDGE.md` §1; `c_live<=2^{35.5575}`, `main_matrix<=1.37057e-8`, `LA_MONT4_IR=167>=162`, `bw=(384,24)`, `mem_1own<=2^{59.3440}` B).

## 4. Plan-Dependent Numbers & Half-Bit `KNAP-9G` (`proof.md` §§4, 9)

Minimax `0.5`-bit `plan59` (`480` rows over `cells[2..117]`) + `92` exact `0.1`-bit `[54.4,59.0]` bottom leaf nodes (`572` nodes, uniform `p0_floor=0.001`, `BA=2.0, D2=2.0`, exact `sc=2` `KNAP-9G`): `boot=[174,87,13,1]`, `ea=[2,1340]`, `mu_min>=500.68>=500`, `p0_max<=0.003979<=0.005`, `Phi_tree<=0.479971<=0.60`, `E[runs/log]<=1.922968<=2.50`, `boot_prob>=4.8590e-15`, `boot_root_bytes<=2^{61.9246}` B `<2^{64}` B, `bbw<=1.3821e24, bbp<=0.012183, bbc<=11.611`, **`two_logs<=2^{74.454426936}`**, claim **`<=2^{75.690527541}`**.

## 5. DESCBK: All Six Descent Constants at Proved Values (`verify_descbk_constants`, `part='descbk'`)

|Constant|Typed|Proved|Live Proof|
|---|---:|---:|---|
|`SIEVE_HIT`|20.0|6.39|`desc_sieve_hit8` (`41/8+1.26=6.385<=6.39`, `9/9` live `0` errs)|
|`SCAN`/`ZERO`|2.0 / 0.25|13/64 / 10/256|`desc_scan8_u8`, `desc_zero16`|
|`PAIR_SETUP`|7.7088e7|11,800,000|`univ_pair_setup_p59_ir_int=11,798,286` (`3/8->3/4` Bareiss)|
|`IDEAL`|2^26|2^24|`6*215*45*mul_L(4)=16,602,300<16,777,216`|
|`FIX_LLL`|2^40|41,000,000,000|`univ_boot_wc_ir_int=40,692,920,651` (`11/40->9/10` Bareiss)|
|`OMEGA_BITS`|16|20|`tdiv20` (`82,025` primes `<=2^{20}`, `756` ECM targets)|
