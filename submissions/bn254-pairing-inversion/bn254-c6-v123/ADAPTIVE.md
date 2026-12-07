# ADAPTIVE.md: Pure k=1 Boole + Wald Multi-LB Table-Free 12D Sphere FP DAG, 9-Gate `B[0]`-Only `4,096`-Lattice Boot & Proved `DESCBK`

## 1. Pure k=1 Zero-Retry Multi-LB `[54.4..62.0]` FP DAG & Zero-Abort 9-Gate `B[0]`-Only `4,096`-Lattice Boot

Pure `k=1` Boole descent (`used_lbs={54.4,56.0,57.5,59.0,61.0,62.0}`, `p0_floor=0.001`, **504 nodes**: 388 `0.5`-bit Multi-LB rows on `[59.0,156.0]` + 24 coarse tail rows on `[156.0,215.0]` + **92 exact `0.1`-bit bottom leaves** on `[54.4,59.0]->54.4`, ALL `44<=R<=103`, `t_run=2^{112}` u) wrapped in unbounded i.i.d. fresh-`e` **zero-abort `B[0]`-only 9-gate staircase `4,096`-lattice DP boot** (`boot=[175,91,15,1]`, `ea=[2,1350]`, `BOOT_SG_ON=True`, `BOOT_ALPHA_G=0.0`, `BA=4.0`), `MONIC_M1` (`ALPHA=-0.995/-0.946` for sieve/DAG), 1-rung T2 ECM (`SEPARATION=0.60`), `2.0*psurv512_hi`:

1. **Zero-Retry `k=1` Multi-LB Table-Free 12D FP DAG (`p_descent_fail=0`):** 504 nodes (`mu_min>=500.90`, `p0_max<=0.003977`), acyclic `lb_n in {54.4,56.0,57.5,59.0,61.0,62.0}` (`G===1.0` on `(59.0,lb_n]`), Band-D1 `6D+6D` + table-free 12D FP (`R in [44..103]`, `0` PT tables, `27.6121` Ir/cell @`R=103`), `PAIR_SETUP_BY_LB[55..63]`, `tdiv20`:
   - **`H5`/`H5-W`/`H5-C`:** `P(M=0|slot)<=max(0.001,(1+0.5*mu)^{-1})`, gated `<=2.0*psurv512_hi`, `G===1.0` on `[54.4,59.0]` & `(59.0,lb_n]`, 46 exact `0.1`-bit sub-bins (`part_err=0`, `bot_mu_min>=993.56`, `bot_p0_max<=0.002009`).
   - **`H-FP-D1`/`H-FP-D2` (directly in `default`):** `N_g%P==0` & `N_f%P==0` (`0` errs) + neg control + zero-miss sphere enum. `H-FP-D1`: `64` random `L_q` (`g`+`f`) primes across 8 bins `[36..63]`: every `k=1..11` `+4SE<=0.9337<=1.00`, every `(k,bin)` mean `<=0.9812<=1.00`, `weighted_4se<=0.8227<=1.00`. `H-FP-D2`: `6` zero-float Q32/Q38 trees spanning `[44,50,72,84,103]` (`248,693` leaves, `68` rej `q_>rm` charged full `FP_DESC_NODES[k]`): `obs_ov_with_rej/dl_ov max=1.0244<=1.05`, `tot_obs/tot_ub mean=0.7394<=1.00`. Boole+Wald: `Phi_tree<=0.335334`, `E[runs/log]<=1.504515`.
2. **Zero-Abort `B[0]`-Only `4,096`-Lat 9-Gate Staircase DP Boot (`BOOT_1CAND_CAP_ON=BOOT_SG_ON=True, BA=4.0, BOOT_ALPHA_G=0.0`):**
   - **Zero LLL Abort (`P(Abort)===0`), `H-EB3` & No `H-EB2`:** Uncapped Bareiss LLL (`WC=39.97B<=41B`); `N=4,096` prod lattices (`mean=1.056B`, `max=1.109B`, MP `1.558B<=1.56B=C_LLL_EB`). Strictly `v=B[0]` (`98.3398%` prim) gives `pair_loss===0.0`, `CS=1.762B`.
   - **`H-EB1` 9-Gate `E_use(N)` & Production-Matched 9-Gate Audits (`default` + `boot_evidence`):** `(x_EA=61.4167, tau_0=1350)` + 8 intermediate gates `((12,1278),(19,1215),(23,1138),(40,968),(46,862),(62,621),(73,486),(76,349))`, `#A<=15,#B<=1`, `n_A=168.9583, n_B=175`, `fm_lb=1.0275, nl_lb=1.0274, surv_margin=2.7454`, exact `sc=2` 9-gate `KNAP-SG ok=True`, Step B `2^{59}`. **Directly in `default`:** (i) `boot_9g_quadrature` (`LB=59, L_top=175, cap_A=15, r_mid=91, tau1=1350, 9 gates`): `df_96/df_192 in [0.6857,0.7083]<1.0`, MC (`n=2,000`) `cont/df_96 in [1.771,1.834]>=1.75`; (ii) `boot_9g_b0_mini_m3` strictly `B[0]`-only (`u=-3, n=300`, `cap_A=15, tau1_prod=1350, 9 gates`): `14>=10` obs vs `15.17` mod (`obs/mod=0.9227`, CI95 `[0.4767,1.3919]>=0.25`, `ret_9g/1g=0.3415` vs `0.3265`). In `boot_evidence`: `u=+5` strictly `B[0]`-only (`n=600`, `12>=10` obs, `obs/mod=0.7119`, CI95 `[0.3582,1.1369]>=0.25`, `ret=0.2667` vs `0.2977`), `prod_lll_eb_replay`, `prod_s20_512_audit` (`0.9783`); `boot_mini` is auxiliary multi-cand norm stats.

## 2. Empirical Diagnostics (`{"part": "diagnostics"}`, `7/7` PASS)

1. **`MONIC_M1` Miniature (`u=5, p=27631, r=27481`):** 100 matched-`q` ideals + 6 live replays: `0/100` zeros vs `19.80` bounds, Fano `<=1.50`, H5-W `0.9763<1.00`.
2. **24 Production Special-q + 24 Boot 12D Lattices:** Bareiss `9/10` reduced live (`q in [2^{65},2^{212}]`), `3,456` boot candidates gated (`0` fails).
3. **Quadratic-Tower Analogues (`u=13, 2`):** `0/224` zeros (`u=13`), 64 live strict-`k=1` roots + 9,870-root dataset (`u=2`, `pooled_oe_fail=0.7935<0.85`).

## 3. L-LA via Cauchy-Binet Gram Operator (`(63.5,64.0)`, `exc=0.0365`, `W=14`)

Zero-skip 9-scale `2^{20}..2^{28}` `W=14` `H3` ladder (`50/50` zero-loss, `min_ncols_28=79>=50`, `max_rel_fit_err=0.1297<0.15`, `beta=4.651>1.4`, peel `exc_crit=0.035533<0.0365`, `h=0.998443`) + zero-`AO` full-spectrum `[1,64.0]` audit (`RANK-BRIDGE.md` §3) feeds unmodified `M` (`0` drops, `NU_SW=NU_L=3.5e-6`, `K5=11.20`, `W_ROW=20.5`, `TAB_R=1.00`, `NC=5.0e-7`) to `M_gram=M_prod^T D_alpha M_prod` (`LA_MONT4_IR=167>=162`, `bw=(384,24)`, `mem_1own<=2^{59.3579}` B).

## 4. Plan-Dependent Numbers & 9-Gate `KNAP-SG` (`proof.md` §§4, 9)

Multi-LB `[54.4..62.0]` Band-D1 `6D+6D` + table-free 12D Euclidean FP (`504` nodes, `R in [44..103]`) + `4,096`-lattice 9-gate staircase `B[0]`-only boot (`boot=[175,91,15,1]`, `ea=[2,1350]`, `BOOT_SG_ON=True`, `BOOT_ALPHA_G=0.0`, `BA=4.0`, `C_LLL_EB=1.56B`, `P(Abort)===0`, `sc=2` `KNAP-SG`): `mu_min>=500.90`, `p0_max<=0.003977`, `Phi_tree<=0.335334`, `E[runs/log]<=1.504515`, `two_boot_exp<=72.623292`, `two_dag<=72.992539`, **`two_logs<=2^{73.819696029}`**, claim **`<=2^{75.411578878}`**.

## 5. DESCBK: Six Proved Descent Constants (`part='descbk'`)

|Constant|Typed|Proved|Live Proof|
|---|---:|---:|---|
|`SIEVE_HIT`|20.0|8.25|Table-free 12D Euclidean FP (`0` PT tables, `0` Stage-1/2 transfer; 4D-owner/8D-payload; full `R in [44..103]`): `desc_fp_leaf4` (`5.50`) + `0.25` flush + `desc_fp_apply8` (`2.50`) = `8.25` Ir/leaf + `1.05x` exact-integer Q32/Q38 FP tree traversal (`desc_fp_line<=20`, `desc_fp_node<=18`, `rej<=12`, `FP_DESC_NODES=(32,28..48)`, `H-FP-D1` individual per-`k` `<=0.9337` & per-`(k,bin)` `<=0.9812`, `H-FP-D2` `6` zero-float trees spanning all 5 radii `[44,50,72,84,103]` charging full `FP_DESC_NODES[k]` to all `68` rejected `q_>rm`, `obs_ov_with_rej/dl_ov max=1.0244<=1.05`, `errs=0`)|
|`SCAN`/`ZERO`|2.0 / 0.25|43/256 / 34/1024|4x `desc_scan8_u8`, 16x `desc_zero16`; 8x `DB_F8` Citardauq `_desc_bound_q2_line8` (`0.171875+140/(0.7087*R)`, live `134.609<=140.0`)|
|`PAIR_SETUP`|7.7088e7|7.766M..10.602M (`8.343M` @59b)|Per-bit-bound `PAIR_SETUP_BY_LB[55..63]`: exact 8-stage `9/32->3/4` Bareiss LLL worst-case `q(nb)` + `20,000` Ir GS setup, verified live on 59b & 63b primes|
|`IDEAL`|2^26|2^24|`6*215*45*mul_L(4)=16,602,300<16,777,216`|
|`FIX_LLL`|2^40|41B (WC)|`univ_boot_wc_ir_int=39,973,153,212<=41B` (uncapped `P(Abort)===0`; `H-EB3` mean `C_LLL_EB=1.56B` backed by `4,096` live production runs)|
|`OMEGA_BITS`|16|20|`tdiv20` (`82,025` primes `<=2^{20}`, all Multi-LB DAG & 9-gate boot ECM targets verified live)|
