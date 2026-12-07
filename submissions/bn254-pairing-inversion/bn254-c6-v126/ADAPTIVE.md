# ADAPTIVE.md: Pure k=1 Boole + Wald Multi-LB Table-Free 12D Sphere FP DAG, Pure-Integer 12D-Ball Sieve Bootstrap & Proved `DESCBK`

## 1. Pure k=1 Zero-Retry Multi-LB `[54.4..62.0]` FP DAG & Pure-Integer 12D-Ball Sieve Bootstrap (`L_e cap B_{12}(88)`)

Pure `k=1` Boole descent (`used_lbs={54.4,56.0,57.5,59.0,61.0,62.0}`, `p0_floor=0.001`, **534 nodes**: 388 `0.5`-bit Multi-LB rows on `[59.0,156.0]` + 38 `1`-bit Multi-LB tail rows on `[156.0,175.0]` + 16 tail rows on `[175.0,215.0]` + **92 exact `0.1`-bit bottom leaves** on `[54.4,59.0]->54.4`, ALL `44<=R<=103`, `t_run=2^{112}` u) wrapped in unbounded i.i.d. fresh-`e` **12D-ball sieve bootstrap** (`L_e cap B_{12}(88)`, `LB=62.0`, `L_top=165.0`, `C_max=950`, `BA=2.0`, `C6=0.6869`, `BOOT_ALPHA_G=0.0`), `MONIC_M1` (`ALPHA=-0.995/-0.946` for sieve/DAG), 1-rung T2 ECM (`SEPARATION=0.60`), `2.0*psurv512_hi`:

1. **Zero-Retry `k=1` Multi-LB Table-Free 12D FP DAG (`p_descent_fail=0`):** 534 nodes (`mu_min>=501.10`, `p0_max<=0.003976`), acyclic `lb_n in {54.4,56.0,57.5,59.0,61.0,62.0}` (`G===1.0` on `(59.0,lb_n]`), Band-D1 `6D+6D` + table-free 12D FP (`R in [44..103]`, `0` PT tables, `27.6121` Ir/cell @`R=103`), `PAIR_SETUP_BY_LB[55..63]`, `tdiv20`:
   - **`H5`/`H5-W`/`H5-C`:** `P(M=0|slot)<=max(0.001,(1+0.5*mu)^{-1})`, gated `<=2.0*psurv512_hi`, `G===1.0` on `[54.4,59.0]` & `(59.0,lb_n]`, 46 exact `0.1`-bit sub-bins (`part_err=0`, `bot_mu_min>=993.57`, `bot_p0_max<=0.002009`).
   - **`H-FP-D1`/`H-FP-D2` (directly in `default`):** `N_g%P==0` & `N_f%P==0` (`0` errs) + neg control + zero-miss sphere enum. `H-FP-D1`: `64` random `L_q` (`g`+`f`) primes across 8 bins `[36..63]`: every `k=1..11` `+4SE<=0.9337<=1.00`, every `(k,bin)` mean `<=0.9812<=1.00`, `weighted_4se<=0.8227<=1.00`. `H-FP-D2`: `6` zero-float Q32/Q38 trees spanning `[44,50,72,84,103]` (`248,693` leaves, `68` rej `q_>rm` charged full `FP_DESC_NODES[k]`): `obs_ov_with_rej/dl_ov max=1.0244<=1.05`, `tot_obs/tot_ub mean=0.7394<=1.00`. Boole+Wald: `Phi_tree<=0.382282`, `E[runs/log]<=1.618860`.
2. **Pure-Integer 12D-Ball Sieve Bootstrap (`L_e cap B_{12}(88)`, `R=88, LB=62.0, L_top=165.0, C_max=950, BA=2.0, C6=0.6869, BOOT_ALPHA_G=0.0`, Premise `H-BOOT-BALL`):**
   - **Zero `B[0]`-Only Selection, Zero 3-Gate, Zero `cap_A`, Zero `ng_cof_0`, Zero Floats in Gate, Zero `H-EB0/1/2/3`:** Reduce `L_e` via uncapped Bareiss LLL (`FIX_LLL=41B` Ir unconditional WC, conservative `p_gate_lll=0.50` `2x` retry factor) and sieve ALL `Z[88]=2^{76.931}` half-ball points `c in B_{12}(88)` on the `g`-side using exact table-free 12D FP (`nsides=1`, `19.539` Ir/cell, `band_af=1.0992`) under declared exploratory premise **`H-BOOT-BALL`** (`proof.md` §6).
   - **Unconditional Post-`B0` Case-1/Case-2 Cofactor Gate:** Requiring both `M_{62}(N) >= 2^{S_cof}` (`S_cof = ng_lo - C_max = 817.513`) AND `C = N/M_{62}(N) <= 2^{C_max}` (`950`) proves `p_cof <= 2*BI(floor(ng_lo), 62, C_max)` unconditionally for EVERY `N in [1, 2^{ng_hi}]` (Case 1 `N>=2^{ng_lo}` uses `C<=2^{C_max}` decreasing in `N`; Case 2 `N<2^{ng_lo}` uses `M_{62}(N)>=2^{S_cof}` increasing in `N`), eliminating `ng_cof_0` completely.
   - **Live Audits (`default`+`boot_evidence`):**
     1. `verify_pure_int_rouche_roots` (`default`, `0.000s`) & `verify_det_amgm_norm_gate` (`boot_evidence`, `10` production `L_e`, `590` vectors): 100% pure-integer `Q64`/`Q40` Rouché root certification (radius `2^{-50}`) + exact integer `tr(M^{16})^{1/16}` via 4 matrix squarings and 4 `isqrt_ceil` calls + certified perturbation cushions (`pure_int_zero_float=True`, `10/10` pass, `max=1728.219<=1729`, `lambda_max_tr16 in [2.394,3.155]`, `emp in [1693.839,1719.934]`, `0` violations, `0` target-lift errors, `0` below `1690.0`, `max_lll_ir=1.090B<=41B`);
     2. `verify_prod_sublattice_sieve` (`boot_evidence`+`kernels`): `8` real `62`-bit `K_{12}` split primes (`0` degen, `max_lll_ir=1,267,685=0.1249x` of `PAIR_SETUP_BY_LB[62]`, `+120k` Ir/prime explicitly charged for `(r_0,s,m_i mod p)`, `80/80` `p|N_g(v)`, `80/80` lift, `80/80` neg ctrl);
     3. `verify_mini_ball_sieve` (`boot_evidence`): exhaustive `B_{12}(sqrt(3))` (`1,024` vecs x `28` fresh `L_e` balls = `28,672` exhaustive vecs per family, `57,344` total) on `u=5,6` running real `L_{e,P}` hyperplane sieve (`60`/`66` split `K_{12}` ideals) + real `B0` + real Case-1/Case-2 filter + real 1-rung Suyama-12 projective Montgomery-curve ECM + exact selected-child lift/knapsack check: `0` pure-int AM-GM viol, `u=5`: `30` usable (`mean=1.071`), `zero=0.5000<=0.6512`, `Fano=1.931<=2.0`, `14/14` selected-child exact lift (`max bitsum 90.77<=94`); `u=6`: `23` usable (`mean=0.821`), `zero=0.5357<=0.7089`, `Fano=1.448<=2.0`, `13/13` selected-child exact lift (`max bitsum 101.83<=102`);
     4. `verify_boot_gate_knapsack` (`default`+`boot_evidence`): exact deterministic 1D unbounded knapsack (`197` bins in `[62,165)`, `cap=1900` half-bits, `kmax=15`, `w_knap=2^{70.9763}`, `phi_knap=0.365325`, zero conditional-distribution assumption on `[62,165)` children) + `H-BOOT-BALL` `CL([54.4,62.0))`.

## 2. Empirical Diagnostics (`{"part": "diagnostics"}`, `7/7` PASS)

1. **`MONIC_M1` Miniature (`u=5, p=27631, r=27481`):** 100 matched-`q` ideals + 6 live replays: `0/100` zeros vs `19.80` bounds, Fano `<=1.50`, H5-W `0.9763<1.00`.
2. **24 Production Special-q + 24 Boot 12D Lattices:** Bareiss `9/10` reduced live (`q in [2^{65},2^{212}]`), `3,456` boot candidates gated (`0` fails).
3. **Quadratic-Tower Analogues (`u=13, 2`):** `0/224` zeros (`u=13`), 64 live strict-`k=1` roots + 9,870-root dataset (`u=2`, `pooled_oe_fail=0.7935<0.85`).

## 3. L-LA via Cauchy-Binet Gram Operator (`(64.0,64.0)`, `exc=0.034755`, `W=13`)

Zero-skip 9-scale `2^{20}..2^{28}` `W=13` `H3` ladder (`50/50` zero-loss, `min_ncols_28=81>=50`, `max_rel_fit_err=0.1378<0.15`, `beta=4.957>1.4`, peel `exc_crit=0.034262<0.034755`, `h=0.998443`) + zero-`AO` full-spectrum `[1,64.0]` audit (`RANK-BRIDGE.md` §3) feeds unmodified `M` (`0` drops, `NU_SW=NU_L=3.5e-6`, `K5=11.20`, `W_ROW=20.5`, `TAB_R=1.00`, `NC=5.0e-7`) to `M_gram=M_prod^T D_alpha M_prod` (`LA_MONT4_IR=167>=162`, `bw=(384,24)`, `mem_1own<=2^{59.3716}` B).

## 4. Plan-Dependent Numbers & 1D Deterministic Knapsack (`proof.md` §§4, 5)

Multi-LB `[54.4..62.0]` Band-D1 `6D+6D` + table-free 12D Euclidean FP (`534` nodes, `R in [44..103]`) + pure-integer 12D-ball sieve bootstrap (`L_e cap B_{12}(88)`, `LB=62.0`, `L_top=165.0`, `C_max=950`, `BA=2.0`, `C6=0.6869`, `BOOT_ALPHA_G=0.0`, `p_gate_lll=0.50`, uncapped `FIX_LLL=41B`, unconditional Case-1/2 post-`B0` filter, exact 1D unbounded knapsack): `mu_min>=501.10`, `p0_max<=0.003976`, `Phi_tree<=0.382282`, `E[runs/log]<=1.618860`, `two_boot_exp<=73.646566`, `two_dag<=72.695870`, **`two_logs<=2^{74.248150833}`**, claim **`<=2^{75.449356489}`**.

## 5. DESCBK: Six Proved Descent Constants (`part='descbk'`)

|Constant|Typed|Proved|Live Proof|
|---|---:|---:|---|
|`SIEVE_HIT`|20.0|8.25|Table-free 12D Euclidean FP (`0` PT tables, `0` Stage-1/2 transfer; 4D-owner/8D-payload; full `R in [44..103]`): `desc_fp_leaf4` (`5.50`) + `0.25` flush + `desc_fp_apply8` (`2.50`) = `8.25` Ir/leaf + `1.05x` exact-integer Q32/Q38 FP tree traversal (`desc_fp_line<=20`, `desc_fp_node<=18`, `rej<=12`, `FP_DESC_NODES=(32,28..48)`, `H-FP-D1` individual per-`k` `<=0.9337` & per-`(k,bin)` `<=0.9812`, `H-FP-D2` `6` zero-float trees spanning all 5 radii `[44,50,72,84,103]` charging full `FP_DESC_NODES[k]` to all `68` rejected `q_>rm`, `obs_ov_with_rej/dl_ov max=1.0244<=1.05`, `errs=0`)|
|`SCAN`/`ZERO`|2.0 / 0.25|43/256 / 34/1024|4x `desc_scan8_u8`, 16x `desc_zero16`; 8x `DB_F8` Citardauq `_desc_bound_q2_line8` (`0.171875+140/(0.7087*R)`, live `134.609<=140.0`)|
|`PAIR_SETUP`|7.7088e7|7.766M..10.602M (`8.343M` @59b)|Per-bit-bound `PAIR_SETUP_BY_LB[55..63]`: exact 8-stage `9/32->3/4` Bareiss LLL worst-case `q(nb)` + `20,000` Ir GS setup, verified live on 59b & 63b primes|
|`IDEAL`|2^26|2^24|`6*215*45*mul_L(4)=16,602,300<16,777,216`|
|`FIX_LLL`|2^40|41B (WC)|`univ_boot_wc_ir_int=39,973,153,212<=41B` (uncapped `P(Abort)===0`; conservative `p_gate_lll=0.50` `2x` pure-integer AM-GM norm-gate retry factor in 12D-ball sieve bootstrap)|
|`OMEGA_BITS`|16|20|`tdiv20` (`82,025` primes `<=2^{20}`, all Multi-LB DAG & 12D-ball sieve bootstrap ECM targets verified live)|
