# ADAPTIVE.md: Pure k=1 Boole + Wald 3-Gate Boot (`KNAP-3G`), 46-Bin `[54.4,59.0]` & Proved `DESCBK`

## 1. Pure k=1 Zero-Retry Boole + Wald i.i.d. 3-Gate Boot & 46-Bin `[54.4,59.0]`

Pure `k=1` Boole descent (`LB=59.0`, `p0_floor=0.001`, **340 nodes**: 248-row `plan59` over `cells[2..117]` + **92 exact `0.1`-bit bottom leaves** on `[54.4,59.0]->54.4`, `t_run=2^{112}` u) wrapped in unbounded i.i.d. fresh-`e` 3-gate boot (Wald, identical to `bn254-c6-v84`), `MONIC_M1` (`ALPHA=-0.995/-0.946`), 1-rung T2 ECM (`SEPARATION=0.60`), `2.0*psurv512_hi`, `boot=[174,87,13,1], ea=[2,1340]` (`x_EA=61.3958`):

1. **Zero-Retry `k=1` DAG (`p_descent_fail=0`):** 340 nodes (`mu_min>=500.78>=500`, `p0_max<=0.003978<=0.005`), pre/post-norm gates, `tdiv20`:
   - **`H5`:** `P(M=0|slot)<=max(0.001,(1+0.5*mu)^{-1})` (§2/`diagnostics`). **`H5-W`:** gated candidates `<=2.0*psurv512_hi`.
   - **`H5-C` (`G===1.0` on `[54.4,59.0]` & 46-Bin Exact `0.1`-Bit Partition):** `G_HI_ONE_ON=True` (`verify_h5c_omitted_incidence()`: 6 exhaustive smooth regimes `obs/pred_g1<=0.9861`; 500 live peeled descents `799->707`, `92` purged rows: `obs_omit=0.0940`, `3SE<=0.1332<=0.1614<0.2546`). `BOT_SUBBINS_ON=True` partitions `[54.4,59.0]` into 46 exact `0.1`-bit sub-bins (`part_err=0.00e+00`, `R_f,R_g in [58..67]` inside `cells[2..117]`, `bot_mu_min>=1559.55`, `bot_p0_max<=0.001281`), cutting bottom-band work `~3.3x`.
   - Boole + Wald: `Phi_tree<=0.525983<=0.60`, **`E[runs/log]<=2.109631<=2.50`**. **H-ECM/H-SEP:** `536` targets / `550,764` intervals (`min_iv_ratio=1.005293`).
2. **3-Gate Boot (`KNAP-3G`, identical to `bn254-c6-v84`):**
   - Exact `11/40->9/10` Bareiss LLL (`FIX_LLL=41B>=40.70B`), `86.012/144` primitive distinct-`|N_g|` vectors (`22,019` norms in `boot_dp.b85`), Gate-1 `<=1340`, Gate-1.5 1-rung T2 ECM (`b_mid1=86.5521`, abort `>2^{1075}`), Gate-2 1-rung T2 ECM (`b_mid2=130.875`, abort `>2^{620}`), final ECM to `163.2188`, Step B (`2^{59}` Ir) deferred past Gate-2.
   - **Boot Premises (`H-EB0..3`):** `H-EB0` (`2.0*psurv512_hi`, small-prime `1.0735+-0.0065`); `H-EB0-3G` (`joint_u2` + `df_sg`, `boot_2gate_mono=True`, `joint_ea_mini_audit` enforcing `_ok` on `use_obs` vs `df_sg`: `u=-3` `9/10.9`, all intermediate survivor ratios `<=1.0`); `H-EB1` (`BA=2.0`, `boot_mini` `14,784` exhaustive lattices `0` errs, `6/6` `>=0.6307`, `5/6` CI LB `>=0.5260`); `H-EB2` (pair loss `<=1e-4`); `H-EB3` (`256` lat `+-3SE`, `boot_prob>=5.8771e-15`, `BA=4.0` -> `75.828105`, `4x`-surv -> `75.894914`).
   - **Exact 1D Nested-Suffix `KNAP-3G` (`fd_bounds.py::boot_gate_knapsack_sg`):** Exact 1D Pareto DP (`verify_boot_gate_knapsack_sg` exact argmax + brute-force checks, `boot_gate_knapsack_ok=True`).

## 2. Empirical Diagnostics (`{"part": "diagnostics"}`, `7/7` PASS)

1. **`MONIC_M1` Miniature (`u=5, p=27631, r=27481`):** 100 matched-`q` ideals + 6 live replays: `0/100` zeros vs `19.80` summed bounds, Fano `<=1.50`, H5-W `0.9763<1.00`, `prod_mu_cons_over_mod_min=1.65>=1.5`.
2. **24 Production Special-q + 24 Boot 12D Lattices:** Bareiss `9/10` reduced live (`q in [2^{65},2^{212}]`), `3,456` boot candidates gated (`0` fails).
3. **Quadratic-Tower Analogues (`u=13, 2`):** `0/224` zeros (`u=13`), 64 live strict-`k=1` roots + 9,870-root dataset (`u=2`, `pooled_oe_fail=0.7935<0.85`).

## 3. L-LA via Cauchy-Binet Gram Operator (`(63.5,63.5)`, `exc=0.0394`, `W=14`)

Zero-skip 9-scale `2^{20}..2^{28}` `W=14` `H3` ladder (`50/50` zero-loss, `min_ncols_28=83>=50`, `max_rel_fit_err=0.0944<0.15`, peel `exc_crit=0.037349<0.0394`, `h=0.998490`) feeds unmodified `M` (`0` drops, `NU_SW=NU_L=3.5e-6`, `K5=11.20`, `W_ROW=20.5`, `TAB_R=1.00`, `NC=5.0e-7`) to `M_gram=M_prod^T D_alpha M_prod` (`RANK-BRIDGE.md` §1; `main_matrix<=1.37057e-8`, `LA_MONT4_IR=167>=162`, `bw=(384,24)`, `mem_1own<=2^{59.3440}` B).

## 4. Plan-Dependent Numbers & `KNAP-3G` (`proof.md` §§4, 9)

2-zone Lagrangian DP (`lam=(3.0e26,4.0e26)`) + `KNAP-3G` `plan59` (`248` rows) + `92` `0.1`-bit bottom leaves (`340` nodes, `p0_floor=0.001`, `BA=2.0, D2=2.0`): `mu_min>=500.78`, `p0_max<=0.003978`, `Phi_tree<=0.525983`, `E[runs/log]<=2.109631`, `boot_prob>=5.8771e-15`, `boot_root_bytes<=2^{61.9246}` B `<2^{64}` B, `bbw<=1.3821e24, bbp<=0.012184, bbc<=11.612`, **`two_logs<=2^{74.884625484}`**, claim **`<=2^{75.758862377}`**.

## 5. DESCBK: Six Proved Descent Constants (`part='descbk'`)

|Constant|Typed|Proved|Live Proof|
|---|---:|---:|---|
|`SIEVE_HIT`|20.0|6.39|`desc_sieve_hit8` (`41/8+1.26=6.385<=6.39`, `9/9` live `0` errs)|
|`SCAN`/`ZERO`|2.0 / 0.25|13/64 / 10/256|`desc_scan8_u8`, `desc_zero16`|
|`PAIR_SETUP`|7.7088e7|11,800,000|`univ_pair_setup_p59_ir_int=11,798,286` (`3/8->3/4` Bareiss)|
|`IDEAL`|2^26|2^24|`6*215*45*mul_L(4)=16,602,300<16,777,216`|
|`FIX_LLL`|2^40|41,000,000,000|`univ_boot_wc_ir_int=40,692,920,651` (`11/40->9/10` Bareiss)|
|`OMEGA_BITS`|16|20|`tdiv20` (`82,025` primes `<=2^{20}`, `536` ECM targets)|
