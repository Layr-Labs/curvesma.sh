# ADAPTIVE.md: Pure k=1 Boole + Wald Multi-LB Table-Free 12D FP DAG, Zero-Abort `B[0]`-Only 3-Gate Boot & Proved `DESCBK`

## 1. Pure k=1 Zero-Retry Multi-LB `[54.4..62.0]` FP DAG & Zero-Abort `B[0]`-Only 3-Gate Boot

Pure `k=1` Boole descent (`used_lbs={54.4,56.0,57.5,59.0,61.0,61.4167,62.0}`, `p0_floor=0.001`, **534 nodes**: 388 `0.5`-bit Multi-LB rows on `[59.0,156.0]` + 38 `1`-bit Multi-LB tail rows on `[156.0,175.0]` + 16 tail rows on `[175.0,215.0]` + **92 exact `0.1`-bit bottom leaves** on `[54.4,59.0]->54.4`, ALL `44<=R<=103`, `t_run=2^{112}` u) wrapped in unbounded i.i.d. fresh-`e` **zero-abort `B[0]`-only 3-gate bootstrap** (`BOOT_1CAND_CAP_ON=True`, `BOOT_3GATE_ON=True`, `BOOT_SG_ON=False`, `BA=4.0`, `BOOT_ALPHA_G=0.0`, `boot=[175,91,13,1]`, `ea=[2,1320]`), `MONIC_M1` (`ALPHA=-0.995/-0.946` for sieve/DAG), 1-rung T2 ECM (`SEPARATION=0.60`), `2.0*psurv512_hi`:

1. **Zero-Retry `k=1` Multi-LB Table-Free 12D FP DAG (`p_descent_fail=0`):** 534 nodes (`mu_min>=501.10`, `p0_max<=0.003976`), acyclic `lb_n in {54.4,56.0,57.5,59.0,61.0,62.0}` (`G===1.0` on `(59.0,lb_n]`), Band-D1 `6D+6D` + table-free 12D FP (`R in [44..103]`, `0` PT tables, `27.6121` Ir/cell @`R=103`), `PAIR_SETUP_BY_LB[55..63]`, `tdiv20`:
   - **`H5`/`H5-W`/`H5-C`:** `P(M=0|slot)<=max(0.001,(1+0.5*mu)^{-1})`, gated `<=2.0*psurv512_hi`, `G===1.0` on `[54.4,59.0]` & `(59.0,lb_n]`, 46 exact `0.1`-bit sub-bins (`part_err=0`, `bot_mu_min>=993.57`, `bot_p0_max<=0.002009`).
   - **`H-FP-D1`/`H-FP-D2` (in `boot_evidence` `mode='full'`):** `N_g%P==0` & `N_f%P==0` (`0` errs) + neg control + zero-miss sphere enum (`58,788` ref pts). `H-FP-D1`: `64` random `L_q` (`g`+`f`) primes across 8 bins `[36..63]`: every `k=1..11` `+4SE<=0.9306<=1.00`, every `(k,bin)` mean `<=0.9520<=1.00`, `weighted_4se<=0.8661<=1.00`. `H-FP-D2`: `12` zero-float Q32/Q38 trees spanning `[44,50,72,84,103]` (`445,181` leaves, `196` rej `q_>rm` charged full `FP_DESC_NODES[k]`): `obs_ov_with_rej/dl_ov max=1.0122<=1.05`, `tot_obs/tot_ub mean=0.8351<=1.00`. Boole+Wald: `Phi_tree<=0.369866`, `E[runs/log]<=1.586963`.
2. **Zero-Abort `B[0]`-Only 3-Gate Bootstrap (`H-EB0/H-EB1/H-EB3`, `H-EB2` Eliminated):**
   - Uncapped `11/40->9/10` Bareiss LLL (`P(Abort)===0`, WC `40.69B<=41B`, `H-EB3` `E[lll_ir]<=1.56B` backed by `4,096` `MT19937` production runs: `mean=1,056.1M`, `std=14.24M`, `max=1,108.7M`, Maurer-Pontil `delta=1e-9` envelope `1,557.9M<=1.56B`). Inspecting exclusively `v=B[0]` (`4,028/4,096` ideal-primitive) gives `kept_pairs===0`, `boot_dp_pair_loss===0.0`.
   - Count-restricted `E_use(N):={P_1(N)<=2^{175}, N_{>61.4167}<=2^{1320}, N_{>88.0}<=2^{1100}, N_{>131.5}<=2^{640}, #A<=13, #B<=1}` with `BOOT_ALPHA_G=0.0`, `BA=4.0`, exact `sc=2` `KNAP-SG` (`verify_boot_gate_knapsack`), deferred Step B (`<=2^{57.997}` Ir, charged `2^{59}`).
   - `boot_evidence` verifies: (i) `band_d1_fp_full` (`64` `L_q` + `12` Q32/Q38 trees), (ii) `prod_lll_eb_replay` (`0` errs, `abort_prob=0.0`), (iii) `prod_s20_512_audit` (`498/512` primitive `B[0]`, `s(16,20]` ratio `0.9783`, `p<=2^{20}` only), (iv) matched `E_use` miniature corroboration (`u=-3`: `15/14.59=1.0280`, CI `[0.5560,1.5305]`; `u=+5`: `12/17.10=0.7019`, CI `[0.3529,1.1523]`), (v) `dp_quadrature_check` (`df96/df192=0.7125..0.7316`, `cont_mc/df96=1.928..2.116`).

## 2. Empirical Diagnostics (`{"part": "diagnostics"}`, `7/7` PASS)

1. **`MONIC_M1` Miniature (`u=5, p=27631, r=27481`):** 100 matched-`q` ideals + 6 live replays: `0/100` zeros vs `19.80` bounds, Fano `<=1.50`, H5-W `0.9763<1.00`.
2. **24 Production Special-q + 24 Boot 12D Lattices:** Bareiss `9/10` reduced live (`q in [2^{65},2^{212}]`), `3,456` boot candidates gated (`0` fails).
3. **Quadratic-Tower Analogues (`u=13, 2`):** `0/224` zeros (`u=13`), 64 live strict-`k=1` roots + 9,870-root dataset (`u=2`, `pooled_oe_fail=0.7935<0.85`).

## 3. L-LA via Cauchy-Binet Gram Operator (`(64.0,64.0)`, `exc=0.034755`, `W=13`)

Zero-skip 9-scale `2^{20}..2^{28}` `W=13` `H3` ladder (`50/50` zero-loss, `min_ncols_28=81>=50`, `max_rel_fit_err=0.1378<0.15`, `beta=4.957>1.4`, peel `exc_crit=0.034262<0.034755`, `h=0.998443`) + zero-`AO` full-spectrum `[1,64.0]` audit (`RANK-BRIDGE.md` §3, `part="filtsim"`) feeds unmodified `M` (`0` drops, `NU_SW=NU_L=3.5e-6`, `K5=11.20`, `W_ROW=20.5`, `TAB_R=1.00`, `NC=5.0e-7`) to `M_gram=M_prod^T D_alpha M_prod` (`LA_MONT4_IR=167>=162`, `bw=(384,24)`, `mem_1own<=2^{59.3716}` B).

## 4. Plan-Dependent Numbers & Exact `sc=2` `KNAP-SG` (`proof.md` §§4, 5)

Multi-LB `[54.4..62.0]` Band-D1 `6D+6D` + table-free 12D Euclidean FP (`534` nodes, `R in [44..103]`) + zero-abort `B[0]`-only 3-gate boot (`BA=4.0`, `BOOT_ALPHA_G=0.0`, `C_LLL_EB=1.56B`, `boot=[175,91,13,1]`, `ea=[2,1320]`, exact `sc=2` `KNAP-SG`): `mu_min>=501.10`, `p0_max<=0.003976`, `Phi_tree<=0.369866`, `E[runs/log]<=1.586963`, `two_boot_exp<=72.746482`, `two_dag<=72.613227`, **`two_logs<=2^{73.681392042}`**, claim **`<=2^{75.367585775}`**.

## 5. DESCBK: Six Proved Descent Constants (`part='descbk'`)

|Constant|Typed|Proved|Live Proof|
|---|---:|---:|---|
|`SIEVE_HIT`|20.0|8.25|Table-free 12D FP (`0` PT tables, 4D-owner/8D-payload, `R in [44..103]`): `desc_fp_leaf4` (`5.50`) + `0.25` flush + `desc_fp_apply8` (`2.50`) = `8.25` Ir/leaf + `1.05x` exact-integer Q32/Q38 FP tree traversal (`desc_fp_line<=20`, `desc_fp_node<=18`, `rej<=12`, `H-FP-D1/D2` in `boot_evidence`, `errs=0`)|
|`SCAN`/`ZERO`|2.0 / 0.25|43/256 / 34/1024|4x `desc_scan8_u8`, 16x `desc_zero16`; 8x `DB_F8` Citardauq `_desc_bound_q2_line8` (`0.171875+140/(0.7087*R)`)|
|`PAIR_SETUP`|7.7088e7|7.766M..10.602M (`8.343M` @59b)|Per-bit-bound `PAIR_SETUP_BY_LB[55..63]`: exact 8-stage `9/32->3/4` Bareiss LLL worst-case `q(nb)` + `20,000` Ir GS setup|
|`IDEAL`|2^26|2^24|`6*215*45*mul_L(4)=16,602,300<16,777,216`|
|`FIX_LLL`|2^40|41B (WC)|`univ_boot_wc_ir_int=39,973,153,212<=41B` (uncapped `P(Abort)===0`; `H-EB3` `C_LLL_EB=1.56B`)|
|`OMEGA_BITS`|16|20|`tdiv20` (`82,025` primes `<=2^{20}`, all Multi-LB DAG & 3-gate boot ECM targets verified live)|
