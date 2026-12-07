# ADAPTIVE.md: Pure k=1 Boole + Wald Multi-LB Table-Free 12D Sphere FP DAG, 3-Gate `B[0]`-Only `4,096`-Lattice Boot & Proved `DESCBK`

## 1. Pure k=1 Zero-Retry Multi-LB `[54.4..62.0]` FP DAG & Zero-Abort 3-Gate `B[0]`-Only `4,096`-Lattice Boot

Pure `k=1` Boole descent (`used_lbs={54.4,56.0,57.5,59.0,61.0,62.0}`, `p0_floor=0.001`, **534 nodes**: 388 `0.5`-bit Multi-LB rows on `[59.0,156.0]` + 38 `1`-bit Multi-LB tail rows on `[156.0,175.0]` + 16 tail rows on `[175.0,215.0]` + **92 exact `0.1`-bit bottom leaves** on `[54.4,59.0]->54.4`, ALL `44<=R<=103`, `t_run=2^{112}` u) wrapped in unbounded i.i.d. fresh-`e` **zero-abort `B[0]`-only 3-gate `4,096`-lattice DP boot** (`boot=[175,91,13,1]`, `ea=[2,1320]`, `BOOT_SG_ON=False`, `BOOT_2GATE_ON=BOOT_3GATE_ON=True`, `BOOT_ALPHA_G=0.0`, `BA=4.0`), `MONIC_M1` (`ALPHA=-0.995/-0.946` for sieve/DAG), 1-rung T2 ECM (`SEPARATION=0.60`), `2.0*psurv512_hi`:

1. **Zero-Retry `k=1` Multi-LB Table-Free 12D FP DAG (`p_descent_fail=0`):** 534 nodes (`mu_min>=501.09`, `p0_max<=0.003976`), acyclic `lb_n in {54.4,56.0,57.5,59.0,61.0,62.0}` (`G===1.0` on `(59.0,lb_n]`), Band-D1 `6D+6D` + table-free 12D FP (`R in [44..103]`, `0` PT tables, `27.6121` Ir/cell @`R=103`), `PAIR_SETUP_BY_LB[55..63]`, `tdiv20`:
   - **`H5`/`H5-W`/`H5-C`:** `P(M=0|slot)<=max(0.001,(1+0.5*mu)^{-1})`, gated `<=2.0*psurv512_hi`, `G===1.0` on `[54.4,59.0]` & `(59.0,lb_n]`, 46 exact `0.1`-bit sub-bins (`part_err=0`, `bot_mu_min>=993.56`, `bot_p0_max<=0.002009`).
   - **`H-FP-D1`/`H-FP-D2` (directly in `default`):** `N_g%P==0` & `N_f%P==0` (`0` errs) + neg control + zero-miss sphere enum. `H-FP-D1`: `64` random `L_q` (`g`+`f`) primes across 8 bins `[36..63]`: every `k=1..11` `+4SE<=0.9337<=1.00`, every `(k,bin)` mean `<=0.9812<=1.00`, `weighted_4se<=0.8227<=1.00`. `H-FP-D2`: `6` zero-float Q32/Q38 trees spanning `[44,50,72,84,103]` (`248,693` leaves, `68` rej `q_>rm` charged full `FP_DESC_NODES[k]`): `obs_ov_with_rej/dl_ov max=1.0244<=1.05`, `tot_obs/tot_ub mean=0.7394<=1.00`. Boole+Wald: `Phi_tree<=0.366769`, `E[runs/log]<=1.579201`.
2. **Zero-Abort `B[0]`-Only `4,096`-Lat 3-Gate DP Boot (`BOOT_1CAND_CAP_ON=True, BOOT_SG_ON=False, BA=4.0, BOOT_ALPHA_G=0.0`):**
   - **Zero LLL Abort (`P(Abort)===0`), `H-EB3` & No `H-EB2`:** Uncapped Bareiss LLL (`WC=39.97B<=41B`); `N=4,096` prod lattices (`mean=1.056B`, `max=1.109B`, MP `1.558B<=1.56B=C_LLL_EB`). Strictly `v=B[0]` (`98.3398%` prim) gives `pair_loss===0.0`, `CS=1.762B`.
   - **`H-EB0/H-EB1` 4-Pillar Transfer (`default`+`boot_evidence`):** `(61.4167,1320)`, `(88.0,1100)`, `(131.5,640)`, `#A<=13,#B<=1`, `n_A=168.9583, n_B=175`, `sc=2` `KNAP-SG ok=True`, Step B `2^{59}`: (1) `prod_gate_k12_equidist` (`a_bits in [110,112], b_bits in [142,143] >> 131.5`; live `C_6` `K_{12}` splitting `1.050, 0.825, 0.825, 1.275` & `g(a,b) mod p_ideal` KS `0.056, 0.075, 0.088, 0.032 < 0.102` at `2^{61.4}..2^{175}`); (2) `prod_s28_512_audit` (`498` prim `1711`b norms, `[2,2^{16}]..(2^{28},2^{44}]`, `(2^{16},2^{28}]=0.9799`, `(2^{24},2^{28}]=1.0310`, `(2^{28},2^{44}]=1.0508`, `100`b tail zero blowup); (3) `mini_3g_tau22_p5` (`tau_1/LB=22.372, tau_15/LB=18.644, tau_2/LB=10.847`, binding `cap_A=5` cutting `38.9%`: `11>=10`, `obs/mod=1.4424`, `CI95 [0.675,2.338]>>0.25`, `obs/ctrl=0.846`, gate surv `[1.074,0.967,0.750]`) + `mini_3g_b0_iid_m3` (`L_top/LB=2.97`, `15>=10`, `obs/mod=1.028`); (4) `dp_quadrature_3g_check` (`cont/df_96>=1.75x`, `>=7.0x` lower / `3.15x` upper cushion). `boot_mini` is auxiliary multi-cand stats.

## 2. Empirical Diagnostics (`{"part": "diagnostics"}`, `7/7` PASS)

1. **`MONIC_M1` Miniature (`u=5, p=27631, r=27481`):** 100 matched-`q` ideals + 6 live replays: `0/100` zeros vs `19.80` bounds, Fano `<=1.50`, H5-W `0.9763<1.00`.
2. **24 Production Special-q + 24 Boot 12D Lattices:** Bareiss `9/10` reduced live (`q in [2^{65},2^{212}]`), `3,456` boot candidates gated (`0` fails).
3. **Quadratic-Tower Analogues (`u=13, 2`):** `0/224` zeros (`u=13`), 64 live strict-`k=1` roots + 9,870-root dataset (`u=2`, `pooled_oe_fail=0.7935<0.85`).

## 3. L-LA via Cauchy-Binet Gram Operator (`(63.5,64.0)`, `exc=0.0365`, `W=14`)

Zero-skip 9-scale `2^{20}..2^{28}` `W=14` `H3` ladder (`50/50` zero-loss, `min_ncols_28=79>=50`, `max_rel_fit_err=0.1297<0.15`, `beta=4.651>1.4`, peel `exc_crit=0.035533<0.0365`, `h=0.998443`) + zero-`AO` full-spectrum `[1,64.0]` audit (`RANK-BRIDGE.md` §3) feeds unmodified `M` (`0` drops, `NU_SW=NU_L=3.5e-6`, `K5=11.20`, `W_ROW=20.5`, `TAB_R=1.00`, `NC=5.0e-7`) to `M_gram=M_prod^T D_alpha M_prod` (`LA_MONT4_IR=167>=162`, `bw=(384,24)`, `mem_1own<=2^{59.3579}` B).

## 4. Plan-Dependent Numbers & 3-Gate `KNAP-SG` (`proof.md` §§4, 9)

Multi-LB `[54.4..62.0]` Band-D1 `6D+6D` + table-free 12D Euclidean FP (`534` nodes, `R in [44..103]`) + `4,096`-lattice 3-gate `B[0]`-only boot (`boot=[175,91,13,1]`, `ea=[2,1320]`, `BOOT_SG_ON=False`, `BOOT_ALPHA_G=0.0`, `BA=4.0`, `C_LLL_EB=1.56B`, `P(Abort)===0`, `sc=2` `KNAP-SG`): `mu_min>=501.09`, `p0_max<=0.003976`, `Phi_tree<=0.366769`, `E[runs/log]<=1.579201`, `two_boot_exp<=72.739412`, `two_dag<=72.595340`, **`two_logs<=2^{73.669173207}`**, claim **`<=2^{75.392098009}`**.

## 5. DESCBK: Six Proved Descent Constants (`part='descbk'`)

|Constant|Typed|Proved|Live Proof|
|---|---:|---:|---|
|`SIEVE_HIT`|20.0|8.25|Table-free 12D Euclidean FP (`0` PT tables, `0` Stage-1/2 transfer; 4D-owner/8D-payload; full `R in [44..103]`): `desc_fp_leaf4` (`5.50`) + `0.25` flush + `desc_fp_apply8` (`2.50`) = `8.25` Ir/leaf + `1.05x` exact-integer Q32/Q38 FP tree traversal (`desc_fp_line<=20`, `desc_fp_node<=18`, `rej<=12`, `FP_DESC_NODES=(32,28..48)`, `H-FP-D1` individual per-`k` `<=0.9337` & per-`(k,bin)` `<=0.9812`, `H-FP-D2` `6` zero-float trees spanning all 5 radii `[44,50,72,84,103]` charging full `FP_DESC_NODES[k]` to all `68` rejected `q_>rm`, `obs_ov_with_rej/dl_ov max=1.0244<=1.05`, `errs=0`)|
|`SCAN`/`ZERO`|2.0 / 0.25|43/256 / 34/1024|4x `desc_scan8_u8`, 16x `desc_zero16`; 8x `DB_F8` Citardauq `_desc_bound_q2_line8` (`0.171875+140/(0.7087*R)`, live `134.609<=140.0`)|
|`PAIR_SETUP`|7.7088e7|7.766M..10.602M (`8.343M` @59b)|Per-bit-bound `PAIR_SETUP_BY_LB[55..63]`: exact 8-stage `9/32->3/4` Bareiss LLL worst-case `q(nb)` + `20,000` Ir GS setup, verified live on 59b & 63b primes|
|`IDEAL`|2^26|2^24|`6*215*45*mul_L(4)=16,602,300<16,777,216`|
|`FIX_LLL`|2^40|41B (WC)|`univ_boot_wc_ir_int=39,973,153,212<=41B` (uncapped `P(Abort)===0`; `H-EB3` mean `C_LLL_EB=1.56B` backed by `4,096` live production runs)|
|`OMEGA_BITS`|16|20|`tdiv20` (`82,025` primes `<=2^{20}`, all Multi-LB DAG & 3-gate boot ECM targets verified live)|
