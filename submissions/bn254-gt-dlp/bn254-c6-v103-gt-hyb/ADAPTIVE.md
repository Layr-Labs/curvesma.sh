# ADAPTIVE.md: Pure k = 1 Boole + Wald 9-Gate Boot, 46-Bin 0.1b Bottom Band (`Ct=54.4`), Cauchy-Binet Gram L-LA & Proved `DESCBK` (Stage 4 of `7faeac3e`, premises unchanged)

**Provenance.** Section 1 is `7faeac3e`'s Stage-4 text, carried unchanged; the numbers it prints differ only through this tree's kernel constants (section 4). Premises: `H5`, `H5-W`, `H5-C` bound the chance that a reached descent node yields no usable relation (Boole, then Wald: `E[runs/log]<=1/(1-Phi_tree)`); `H-EB0..3` bound `boot_prob`, the chance that one i.i.d. fresh-`e` nine-gate boot attempt succeeds. They are production-scale assumptions: the diagnostics below test them at miniature scale, and `boot_prob` is a model value on 256 production lattices, not an observed recovery frequency.

## 1. Pure k = 1 Zero-Retry Boole + Wald i.i.d. Kept-Candidate 9-Gate Boot & 46-Bin `[54.4,59.0]`

Pure `k=1` zero-retry Boole descent (`LB=59.0`, `p0_floor=0.001`, **340 nodes**: 248-row 1-bit `plan59` over `cells[2..117]` + **92 exact `0.1`-bit bottom leaf nodes** covering `[54.4,59.0]` on sides `f,g` directly to `54.4`, `t_run=2^{112}` u) wrapped in unbounded i.i.d. fresh-`e` 9-gate progressive early-abort boot (Wald's identity), `MONIC_M1` (`ALPHA=-0.995/-0.946`), 1-rung T2 ECM (`SEPARATION=0.60`), `2.0*psurv512_hi`, `boot=[174,87,13,1], ea=[2,1340]` (`x_EA=61.3958`):

1. **Zero-Retry `k=1` DAG (`p_node_abort=p_repeat_loss=p_descent_fail=0`):** Each of the 340 nodes (uniform `p0_floor=0.001`, `mu_min>=500.78>=500`, `p0_max<=0.003978<=0.005`) scans its ball once, enforces pre-norm (`|a_k|,|b_k|<2^{48}`, `ncrt=44`) and post-norm gates, strips primes `<=2^{20}` via `tdiv20` (`<=2^{59}` via `strip_price`), and takes its first usable relation:
   - **`H5` (Empty-Node Envelope):** `P(M=0|slot)<=max(0.001,(1+0.5*mu)^{-1})` (tested in §2/`diagnostics`).
   - **`H5-W` (Survivor Bound):** Expected gated candidates entering cofactorization per node `<=2.0*psurv512_hi`.
   - **`H5-C` (`G===1.0` on `[54.4,59.0]` & 46-Bin Exact `0.1`-Bit Bottom Partition):** `G_HI_ONE_ON=True` sets `G===1.0` unconditionally on `[2^{54.4},2^{59.0}]` (`verify_h5c_omitted_incidence()`: 6 exhaustive smooth regimes `obs/pred_g1<=0.9861<1.0`; 500 live special-`q` descents after real peeling `799->707`, `92` purged rows: `obs_omit=0.0940`, `3SE<=0.1332<=0.1614<0.2546`). Rather than pricing all primes in `[54.4,59.0]` at one coarse `R=72` ball, `BOT_SUBBINS_ON=True` partitions `[54.4,59.0]` into **46 exact `0.1`-bit sub-bins** `[54.4+0.1k, 54.5+0.1k]` matching `g`'s native `0.1`-bit mesh (`bot_subbins_part_err=0.00e+00 < 1e-12`). Each sub-bin `(a,b)` descends directly to `J_bot=54.4` (zero extra DAG depth, zero new premises) using its own monotone radius `R_f,R_g in [58..67]` (all inside `cells[2..117]`, verified by `verify_cells_theta`), conservative upper norm `BW=(b+log2 U[R])/12` subtracting `a`, and conservative lower norm `DD=(a+log2 U[R])/12` subtracting `b` for sieve survivors (`bot_subbins_mu_min>=1559.55>=500`, `bot_subbins_p0_max<=0.001281<=0.005`), cutting bottom-band work `~3.3x`.
   Under `H5`, `H5-W`, `H5-C`, Boole gives `Phi_tree<=0.485500<=0.60`, so Wald gives **`E[runs/log]<=1/(1-Phi_tree)<=1.943632<=2.50`**. **H-ECM** & **H-SEP (`>=0.60`)** verify `536` targets / `550,764` intervals (`min_iv_ratio=1.005368`).
2. **Wald i.i.d. Fresh-`e` 9-Gate Progressive Boot (`boot=[174,87,13,1], ea=[2,1340]`, `df_sg` + `KNAP-9G`):**
   - Each attempt draws uniform `e in [0,r-1]`, runs exact `11/40->9/10` Bareiss LLL (`FIX_LLL=41B>=40.70B`), keeps `O_K`-primitive distinct-`|N_g|` vectors (`86.012/144` mean, `K_min=62`, `22,019` norms in `boot_dp.b85`), strips `<=2^{61.3958}` (Gate-1 `<=1340`), then runs **8 progressive 1-rung T2 ECM early-abort gates** `BOOT_SG_GATES=((12,1278),(19,1215),(23,1133),(40,958),(46,857),(62,606),(73,466),(76,339))` (`73.375..150.042` b; note the high-band gates `(73,466)` and `(76,339)` forbid 3-giant-prime and 2-giant-A+B-child packings in `KNAP-9G`), then final ECM to `n_A=163.2188`, with Step B (`<=2^{58.02}` Ir, charged `2^{59}` Ir) deferred past Gate-9.
   - **Population-Space Boot Premises (`H-EB0`, `H-EB0-9G`, `H-EB1`, `H-EB2`, `H-EB3`; carried unchanged from `7faeac3e`):** Identical structure to `H-EB0..3G`/`H-EB0-6G` (zero new heuristic families): `H-EB0` (`2.0*psurv512_hi`, small-prime `1.0735+-0.0065`); `H-EB0-9G` (`fd_bounds.py::joint_u2` + `df_sg`, `boot_2gate_mono=True`, `part='boot_evidence'` audits all 8 intermediate scaled gates: `u=-3` `obs/mod in [0.4872,0.7934]<=1.0`, `u=+5` `[0.3462,0.6265]<=1.0`); `H-EB1` (`BA=2.0`, stored `boot_mini` census of `14,784` lattices (part `boot_mini` replays `n<=40` of them per run, `0` mismatches), `6/6` point `>=0.6307`, `5/6` CI LB `>=0.5260`, `(u=5,L=18)` `0.7717` CI `[0.4911,1.1083]`); `H-EB2` (`2^{30}*E[Q]`, pair loss `<=1e-4`); `H-EB3` (`256` i.i.d. lattices `+-3SE`, `boot_prob>=4.8470e-15`, `BA=4.0` -> `75.651724`, `4x`-all-9-gates-surv -> `75.679904`).
   - **Exact 1D Nested-Suffix `KNAP-9G` (`fd_bounds.py::boot_gate_knapsack_sg`):** Because all 9 cofactor caps `(b_j, tau_j)` are nested suffixes `[b_j, n_A)`, processing bands top-down collapses the 9-constraint integer knapsack to an exact 1D Pareto DP at every stage (`verify_boot_gate_knapsack_sg` checks exact argmax certificates, reduced + 48 random fractional + multi-gate brute-force equivalence, `boot_gate_knapsack_ok=True`, zero new premises).

## 2. Empirical Diagnostics (`{"part": "diagnostics"}`, `5/5` PASS)

1. **`MONIC_M1` Miniature (`u=5, p=27631, r=27481`):** 100 matched-`q` ideals + 6 live replays: `0/100` zeros vs `19.80` summed bounds, Fano `<=1.50`, H5-W `0.9763<1.00`, `prod_mu_cons_over_mod_min=1.65>=1.5`, `true=1.70>=1.5`.
2. **24 Production Special-q + 24 Boot 12D Lattices:** Bareiss `9/10` reduced live (`q in [2^{65},2^{213})`), `3,456` boot candidates gated (`0` fails).
3. **Quadratic-Tower Analogue (`u=2`):** 64 live strict-`k=1` roots + 9,870-root dataset (`pooled_oe_fail=0.7935<0.85`).

## 3. Plan-Dependent Numbers & `KNAP-9G` (`proof.md` §§3-5)

2-zone Lagrangian DP (`lam=(3.0e26,4.0e26)`) + `KNAP-9G` 1-bit `plan59` (`248` rows over `cells[2..117]`) + `92` exact `0.1`-bit `[54.4,59.0]` bottom leaf nodes (`340` nodes, uniform `p0_floor=0.001`, `BA=2.0, D2=2.0`): `boot=[174,87,13,1]`, `ea=[2,1340]`, `boot_root_bytes<=2^{61.9246}` B `<2^{64}` B, `bbw<=1.2786e24, bbp<=0.012184, bbc<=11.612`, **`two_logs<=2^{74.484668553}`**, claim **`<=2^{75.594161117}`**.

## 4. DESCBK: All Descent Constants at Proved Values (`verify_descbk_constants`, `part='descbk'`)

|Constant|Typed|Proved|Live Proof|
|---|---:|---:|---|
|`SIEVE_HIT`|20.0|5.99|`desc_sieve_hit8` (`34/8+1.26=5.51<=5.983<=5.99`)|
|`SCAN`/`ZERO`|2.0 / 0.25|43/256 / 34/1024|`desc_scan8_u8` (4x), `desc_zero16` (16x)|
|`PAIR_SETUP`|7.7088e7|8,921,000|`univ_pair_setup_p59_ir_int=8,920,804` (8-stage Bareiss, `3by2` kernels)|
|`IDEAL`|2^26|2^24|`6*215*45*mul_L(4)=16,602,300<16,777,216`|
|`FIX_LLL`|2^40|41,000,000,000|`univ_boot_wc_ir_int=40,692,920,651` (`11/40->9/10` Bareiss)|
|`OMEGA_BITS`|16|20|`tdiv20` (`82,025` primes `<=2^{20}`, `536` ECM targets)|
