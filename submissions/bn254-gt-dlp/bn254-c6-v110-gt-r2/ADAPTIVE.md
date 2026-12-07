# ADAPTIVE.md: Pure k = 1 Boole + Wald 9-Gate Boot, 46-Bin Bottom (`Ct=54.4`), Stage-4 6D+6D `K=64` & `DESCBK`

## 1. Pure k = 1 Boole + Wald i.i.d. 9-Gate Boot, `0.25`b `plan59` & 46-Bin `[54.4,59.0]`

Pure `k=1` zero-retry Boole descent (`LB=59.0`, `p0_floor=0.001`, **1,036 nodes**: 944-row `0.25`b `plan59` over `cells[2..117]` + **92 exact `0.1`b bottom leaves** `[54.4,59.0]->54.4`, `t_run=2^{112}` u) wrapped in unbounded i.i.d. fresh-`e` 9-gate progressive boot (Wald), `MONIC_M1` (`ALPHA=-0.995/-0.946`), 1-rung T2 ECM (`SEPARATION=0.60`), `2.0*psurv512_hi`, `boot=[175,91,14,1], ea=[2,1320]` (`x_EA=61.4167`, `n_A=168.9583`):
1. **Zero-Retry `k=1` DAG (`p_node_abort=p_repeat_loss=p_descent_fail=0`):** Each node (`mu_min>=500.51>=500`, `p0_max<=0.003981<=0.005`) scans its ball once via incremental 6D+6D `K=64` Band-1 (`DESC_B1_6D6D_ON`, `verify_desc_b1_6d6d`: `116/116` radii identity + live 12D half-ball sieve `0` errs, `<=2^{78.06}` B across `<=1,092,189<<2^{27}` list nodes), enforces pre/post-norm gates, strips `<=2^{20}` (`tdiv20`) / `<=2^{59}`, and takes its first usable relation: `H5` `P(M=0|slot)<=max(0.001,(1+0.5*mu)^{-1})`, `H5-W` `<=2.0*psurv512_hi`, `H5-C` `G===1.0` on `[54.4,59.0]` (`verify_h5c_omitted_incidence`: 6 regimes `<=0.9861<1.0`; 500 peeled descents `obs_omit=0.0940`, `3SE<=0.1332<=0.1614`). `BOT_SUBBINS_ON` partitions `[54.4,59.0]` into 46 exact `0.1`b sub-bins (`part_err=0.0`, `mu_min>=1682.17`, `p0_max<=0.001188`). Boole gives `Phi_tree<=0.471159<=0.60`, Wald gives **`E[runs/log]<=1.890927<=2.50`**. `H-ECM`/`H-SEP` verify `536` targets / `550,764` intervals (`min_iv_ratio=1.005328`).
2. **Wald i.i.d. 9-Gate Progressive Boot (`df_sg` + `0.5`b `KNAP-9G`):** Draws uniform `e`, runs uncapped `+ls64` `11/40->9/10` Bareiss LLL (`FIX_LLL=35.8B>=35,743,665,310`, `P(Abort)===0`), keeps `O_K`-primitive distinct-`|N_g|` vectors among all `144` `B[i], B[i]+-B[j]` cands (`86.012/144` mean, `K_min=62`, `22,019` norms in `boot_dp.b85`), strips `<=2^{61.4167}` (Gate-1 `<=1320`), runs 8 progressive 1-rung T2 ECM gates `((12,1278),(19,1215),(23,1133),(40,958),(46,857),(62,606),(73,466),(76,339))` + final ECM (`n_A=168.9583`, Step B `<=2^{57.989}` charged `2^{59}` deferred past Gate-9). Premises: `H-EB0` (`2.0*psurv512_hi`, small-prime `1.1055`); `H-EB0-9G` (`joint_u2`+`df_sg`, `boot_2gate_mono=True`, `boot_evidence` all 8 gates `u=-3:[0.4872,0.7934]<=1.0`, `u=+5:[0.3462,0.6265]<=1.0`); `H-EB1` (`BA=2.0`, `boot_mini` `14,784` lat `0` err, `6/6` point `>=0.6307`, `5/6` CI LB `>=0.5260`); `H-EB2` (`2^{30}*E[Q]`, pair loss `5.07e-5<1e-3`); `H-EB3` (`256` lat `+-3SE`, `boot_prob>=3.8594e-15`, `BA=4.0->75.537198`, `4x`-surv `->75.540342`). Exact 1D nested-suffix `KNAP-9G` (`sc=2`, `BOOT_KNAP_S4_ON=True`, `verify_boot_gate_knapsack_sg` `ok=True`, zero new premises).

## 2. Diagnostics (`part="diagnostics"`, `7/7` PASS) & Plan Numbers

- `MONIC_M1` mini (`u=5,p=27631`): `0/100` zeros vs `19.80`, Fano `<=1.50`, H5-W `0.9763<1.00`, `prod_mu_cons>=1.65>=1.5`.
- 24 prod special-`q` + 24 boot 12D lattices: Bareiss `9/10` live, `3,456` boot cands gated (`0` fails). Quadratic analogues (`u=13,2`): `0/224` zeros; `u=2` `pooled_oe_fail=0.7935<0.85`.
- L-LA (`(63.5,63.5), exc=0.0387, W=14`): 44/44 zero-loss, `min_ncols_28=76`, `peel exc_crit=0.037352`, `h=0.998490`, `M_gram` `main_matrix<=1.37057e-8`, `LA_MONT4_IR=167>=162`, `mem_1own<=2^{59.3440}` B.
- Plan (`1,036` nodes, `BA=2.0, D2=2.0`): `boot_root_bytes<=2^{61.9455}` B, `bbw<=8.3570e23, bbp<=0.011818, bbc<=11.612`, **`two_logs<=2^{73.948844078}`**, claim **`<=2^{75.482702942}`**.

## 3. DESCBK (`verify_descbk_constants`, `part='descbk'`)

|Constant|Typed|Proved|Live Proof|
|---|---:|---:|---|
|`SIEVE_HIT`|20.0|5.99|`desc_sieve_hit8` (`44/8+0.485<=5.99`)|
|`SCAN`/`ZERO`|2.0 / 0.25|43/256 / 34/1024|`desc_scan8_u8`, `desc_zero16`|
|`PAIR_SETUP`|7.7088e7|10,570,000|`univ_pair_setup_p59_ir_int=10,559,630`|
|`IDEAL`|2^26|2^24|`6*215*45*mul_L(4)=16,602,300<2^{24}`|
|`FIX_LLL`|2^40|35,800,000,000|`univ_boot_wc_ir_int=35,743,665,310`|
|`OMEGA_BITS`|16|20|`tdiv20` (`82,025` primes, `536` ECM targets)|
