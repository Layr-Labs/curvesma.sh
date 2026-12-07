# ADAPTIVE.md: Pure k=1 Boole + Wald Multi-LB Table-Free 12D Sphere FP DAG, 9-Gate `B[0]`-Only `4,096`-Lattice Boot & Proved `DESCBK`

## 1. Pure k=1 Zero-Retry Multi-LB `[54.4..62.0]` FP DAG & Zero-Abort 9-Gate `B[0]`-Only `4,096`-Lattice Boot

Pure `k=1` Boole descent (`used_lbs={54.4,56.0,57.5,59.0,61.0,62.0}`, `p0_floor=0.001`, **504 nodes**: 388 `0.5`-bit Multi-LB rows on `[59.0,156.0]` + 24 coarse tail rows on `[156.0,215.0]` + **92 exact `0.1`-bit bottom leaves** on `[54.4,59.0]->54.4`, ALL `44<=R<=103`, `t_run=2^{112}` u) wrapped in unbounded i.i.d. fresh-`e` **zero-abort `B[0]`-only 9-gate staircase `4,096`-lattice DP boot** (`boot=[175,91,15,1]`, `ea=[2,1350]`, `BOOT_SG_ON=True`, `BOOT_ALPHA_G=0.0`, `BA=4.0`), `MONIC_M1` (`ALPHA=-0.995/-0.946` for sieve/DAG), 1-rung T2 ECM (`SEPARATION=0.60`), `2.0*psurv512_hi`:

1. **Zero-Retry `k=1` Multi-LB Table-Free 12D FP DAG (`p_descent_fail=0`):** 504 nodes (`mu_min>=500.91>=500`, `p0_max<=0.003977<=0.005`), per-node `lb_n in {54.4,56.0,57.5,59.0,61.0,62.0}` under strict acyclicity (`lb_n<=x`; `lb_n<x` when `lb_n>59.0`, with conservative `G===1.0` on `(59.0,lb_n]`), Band-D1 `6D+6D` + table-free 12D Euclidean FP (`R in [44..103]`, `all_prod_radii_in_44_103=True`, `0` PT tables, `0` Stage-1/2 transfer, `27.6121` Ir/cell at `R=103`, `30.7657` at `R=72`), per-bit-bound proved `PAIR_SETUP_BY_LB[55..63]`, `tdiv20`:
   - **`H5`:** `P(M=0|slot)<=max(0.001,(1+0.5*mu)^{-1})` (§2/`diagnostics`). **`H5-W`:** gated candidates `<=2.0*psurv512_hi`.
   - **`H5-C` (`G===1.0` on `[54.4,59.0]` & `(59.0,lb_n]`, 46-Bin Exact `0.1`-Bit Partition):** `G_HI_ONE_ON=True` (`verify_h5c_omitted_incidence()`). `BOT_SUBBINS_ON=True` partitions `[54.4,59.0]` into 46 exact `0.1`-bit sub-bins (`part_err=0.00e+00`, `R_f,R_g in [58..64]`, `bot_mu_min>=993.56`, `bot_p0_max<=0.002009`).
   - **`H-FP-D1`/`H-FP-D2` (`exact_levels.py::verify_desc_fp_emu`):** Exact algebraic `N_g%P==0` (`ry*a-b==0`) & `N_f%P==0` (`a-r_f*b==0`) (`0` errs) + wrong-sign negative control + exact rational zero-miss sphere enumeration. `H-FP-D1`: `64` random split primes across all 8 bins `[36..63]` on real BN254 `L_q` (`g`+`f` sides) verify **every individual `k=1..11` `+4SE` ratio `<=0.9306<=1.00`** (`default`: `<=0.9155`), **every individual `(k,bin)` mean across all 88 pairs `<=0.9520<=1.00`** (`default`: `<=0.9172`), and `weighted_4se<=0.8661<=1.00`. `H-FP-D2`: `12` zero-float exact-integer Q32/Q38 trees spanning `R in [44,50,72,84,103]` (`445,181` leaves, `196` rejected `q_>rm` charged FULL `FP_DESC_NODES[k]`): `obs_ov_with_rej/dl_ov max=1.0122<=1.05`, `tot_obs/tot_ub mean=0.8351<=1.00`.
   - Boole + Wald: `Phi_tree<=0.335334<=0.60`, **`E[runs/log]<=1.504515<=2.50`**.
2. **Zero-Abort `B[0]`-Only `4,096`-Lattice 9-Gate Staircase i.i.d. DP Boot (`BOOT_1CAND_CAP_ON=True, BOOT_SG_ON=True, BA=4.0, BOOT_ALPHA_G=0.0`):**
   - **Zero LLL Abort (`P(Abort)===0`), `C_LLL_EB=1.56B` (`H-EB3`) & Elimination of `H-EB2`:** Each i.i.d. trial runs uncapped `11/40->9/10` Bareiss LLL (`WC=40,692,920,651<=41B=FIX_LLL`); `N=4,096` `MT19937` production lattices (`mean=1.056B`, `max=1.109B`; Maurer-Pontil `delta=1e-9` envelope `1.558B<=1.56B`). Inspecting exclusively `v=B[0]` (`4,028/4,096=98.3398%` primitive) gives `pair_loss===0.0` and `CS=1.762B<=1.763B` Ir.
   - **`H-EB1` on 9-Gate Staircase `E_use(N)` & Exact `sc=2` `KNAP-SG`:** Base gate `(x_EA=61.4167, tau_0=1350)` + 8 intermediate 1-rung T2 ECM gates `((12,1278),(19,1215),(23,1138),(40,968),(46,862),(62,621),(73,486),(76,349))`, `#A<=15`, `#B<=1`, `n_A=168.9583, n_B=175`, `BOOT_ALPHA_G=0.0`, `BA=4.0` (`4,096`-lat `fm_lb=1.0275`, `nl_lb=1.0274`, `surv_margin=2.7454`, `boot_2gate_mono=True`, `verify_boot_gate_knapsack_sg ok=True`, deferred Step B `<=2^{58.074}` Ir charged `2^{59}`). Corroborated in `part="boot_evidence"` (`prod_lll_eb_replay`, `prod_s20_512_audit`, miniature `u=-3`/`u=+5` `E_use` audits, `dp_quadrature_check`, `knap_sg_exact`).

## 2. Empirical Diagnostics (`{"part": "diagnostics"}`, `7/7` PASS)

1. **`MONIC_M1` Miniature (`u=5, p=27631, r=27481`):** 100 matched-`q` ideals + 6 live replays: `0/100` zeros vs `19.80` bounds, Fano `<=1.50`, H5-W `0.9763<1.00`.
2. **24 Production Special-q + 24 Boot 12D Lattices:** Bareiss `9/10` reduced live (`q in [2^{65},2^{212}]`), `3,456` boot candidates gated (`0` fails).
3. **Quadratic-Tower Analogues (`u=13, 2`):** `0/224` zeros (`u=13`), 64 live strict-`k=1` roots + 9,870-root dataset (`u=2`, `pooled_oe_fail=0.7935<0.85`).

## 3. L-LA via Cauchy-Binet Gram Operator (`(63.5,63.5)`, `exc=0.0387`, `W=14`)

Zero-skip 9-scale `2^{20}..2^{28}` `W=14` `H3` ladder (`50/50` zero-loss, `min_ncols_28=76>=50`, `max_rel_fit_err=0.1300<0.15`, `beta=4.809>1.4`, peel `exc_crit=0.037352<0.0387`, `h=0.998490`) + zero-`AO` full-spectrum `[1,63.5]` audit (`RANK-BRIDGE.md` §3) feeds unmodified `M` (`0` drops, `NU_SW=NU_L=3.5e-6`, `K5=11.20`, `W_ROW=20.5`, `TAB_R=1.00`, `NC=5.0e-7`) to `M_gram=M_prod^T D_alpha M_prod` (`LA_MONT4_IR=167>=162`, `bw=(384,24)`, `mem_1own<=2^{59.3440}` B).

## 4. Plan-Dependent Numbers & 9-Gate `KNAP-SG` (`proof.md` §§4, 9)

Multi-LB `[54.4..62.0]` Band-D1 `6D+6D` + table-free 12D Euclidean FP (`504` nodes, `R in [44..103]`) + `4,096`-lattice 9-gate staircase `B[0]`-only boot (`boot=[175,91,15,1]`, `ea=[2,1350]`, `BOOT_SG_ON=True`, `BOOT_ALPHA_G=0.0`, `BA=4.0`, `C_LLL_EB=1.56B`, `P(Abort)===0`, `sc=2` `KNAP-SG`): `mu_min>=500.91`, `p0_max<=0.003977`, `Phi_tree<=0.335334`, `E[runs/log]<=1.504515`, `two_boot_exp<=72.623304`, `two_dag<=72.992548`, **`two_logs<=2^{73.819706425}`**, claim **`<=2^{75.449962937}`**.

## 5. DESCBK: Six Proved Descent Constants (`part='descbk'`)

|Constant|Typed|Proved|Live Proof|
|---|---:|---:|---|
|`SIEVE_HIT`|20.0|8.25|Table-free 12D Euclidean FP (`0` PT tables, `0` Stage-1/2 transfer; 4D-owner/8D-payload; full `R in [44..103]`): `desc_fp_leaf4` (`5.50`) + `0.25` flush + `desc_fp_apply8` (`2.50`) = `8.25` Ir/leaf + `1.05x` exact-integer Q32/Q38 FP tree traversal (`desc_fp_line<=20`, `desc_fp_node<=18`, `rej<=12`, `FP_DESC_NODES=(32,28..48)`, `H-FP-D1` individual per-`k` `<=0.9306` & per-`(k,bin)` `<=0.9520`, `H-FP-D2` `12` zero-float trees spanning `[44..103]` charging full `FP_DESC_NODES[k]` to all `196` rejected `q_>rm`, `obs_ov_with_rej/dl_ov max=1.0122<=1.05`, `errs=0`)|
|`SCAN`/`ZERO`|2.0 / 0.25|43/256 / 34/1024|4x `desc_scan8_u8`, 16x `desc_zero16`; 8x `DB_F8` Citardauq `_desc_bound_q2_line8` (`0.171875+140/(0.7087*R)`, live `134.609<=140.0`)|
|`PAIR_SETUP`|7.7088e7|7.766M..10.602M (`8.343M` @59b)|Per-bit-bound `PAIR_SETUP_BY_LB[55..63]`: exact 8-stage `9/32->3/4` Bareiss LLL worst-case `q(nb)` + `20,000` Ir GS setup, verified live on 59b & 63b primes|
|`IDEAL`|2^26|2^24|`6*215*45*mul_L(4)=16,602,300<16,777,216`|
|`FIX_LLL`|2^40|41B (WC)|`univ_boot_wc_ir_int=40,692,920,651<=41B` (uncapped `P(Abort)===0`; `H-EB3` mean `C_LLL_EB=1.56B` backed by `4,096` live production runs)|
|`OMEGA_BITS`|16|20|`tdiv20` (`82,025` primes `<=2^{20}`, all Multi-LB DAG & 9-gate boot ECM targets verified live)|
