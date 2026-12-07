# ADAPTIVE.md: Pure k = 1 Boole + Wald 9-Gate Boot, 46-Bin Bottom (`Ct=54.4`), Stage-4 6D+6D `K=64` & `DESCBK`

## 1. Pure k = 1 Boole + Wald i.i.d. 9-Gate Boot, 248-Row `plan59` & 46-Bin `[54.4,59.0]`

Pure `k=1` zero-retry Boole descent (`LB=59.0`, `p0_floor=0.001`, **340 nodes**: 248-row 1-bit `plan59` over `cells[2..117]` + **92 exact `0.1`b bottom leaves** `[54.4,59.0]->54.4`, `t_run=2^{112}` u) wrapped in unbounded i.i.d. fresh-`e` 9-gate progressive boot (Wald), `MONIC_M1` (`ALPHA=-0.995/-0.946`), 1-rung T2 ECM (`SEPARATION=0.60`), `2.0*psurv512_hi`, `boot=[175,91,14,1], ea=[2,1346]` (`x_EA=61.4167`, `n_A=168.9583`):
1. **Zero-Retry `k=1` DAG (`p_node_abort=p_repeat_loss=p_descent_fail=0`):** Each of the 340 nodes (`mu_min>=501.05>=500`, `p0_max<=0.003976<=0.005`) scans its ball once via incremental 6D+6D `K=64` Band-1 (`DESC_B1_6D6D_ON`, `verify_desc_b1_6d6d`: `116/116` radii identity + live 12D half-ball sieve `0` errs, `<=2^{78.06}` B across `<=1,092,189<<2^{27}` list nodes), enforces pre/post-norm gates, strips `<=2^{20}` (`tdiv20`) / `<=2^{59}`, and takes its first usable relation: `H5` `P(M=0|slot)<=max(0.001,(1+0.5*mu)^{-1})`, `H5-W` `<=2.0*psurv512_hi`, `H5-C` `G===1.0` on `[54.4,59.0]` (`verify_h5c_omitted_incidence`: 6 regimes `<=0.9861<1.0`; 500 peeled descents `obs_omit=0.0940`, `3SE<=0.1332<=0.1614`). `BOT_SUBBINS_ON` partitions `[54.4,59.0]` into 46 exact `0.1`b sub-bins (`part_err=0.0`, `mu_min>=1857.83`, `p0_max<=0.001076`). Boole gives `Phi_tree<=0.470894<=0.60`, Wald gives **`E[runs/log]<=1.889980<=2.50`**. `H-ECM`/`H-SEP` verify `583` targets (`ecm_1rung_t2_ok=True`).
2. **Wald i.i.d. 9-Gate Progressive Boot (`df_sg` + `KNAP-9G`):** Draws uniform `e`, runs uncapped `+ls64` `11/40->9/10` Bareiss LLL (`FIX_LLL=35.8B>=35,743,665,310`, `P(Abort)===0`), keeps `O_K`-primitive distinct-`|N_g|` vectors among all `144` `B[i], B[i]+-B[j]` cands (`86.012/144` mean, `K_min=62`, `22,019` norms in `boot_dp.b85`), strips `<=2^{61.4167}` (Gate-1 `<=1346`), runs 8 progressive 1-rung T2 ECM gates `((11,1281),(18,1213),(23,1140),(39,968),(46,857),(62,609),(72,482),(76,347))` + final ECM (`n_A=168.9583`, Step B `<=2^{57.989}` charged `2^{59}` deferred past Gate-9). Premises: `H-EB0` (`2.0*psurv512_hi`, small-prime `1.1010`); `H-EB0-9G` (`joint_u2`+`df_sg`, `boot_2gate_mono=True`, `boot_evidence` all 8 gates `u=-3:[0.4872,0.7934]<=1.0`, `u=+5:[0.3462,0.6265]<=1.0`); `H-EB1` (`BA=2.0`, `boot_mini` `14,784` lat `0` err, `6/6` point `>=0.6307`, `5/6` CI LB `>=0.5260`); `H-EB2` (`2^{30}*E[Q]`, pair loss `1.019e-4<1e-3`); `H-EB3` (`256` lat `+-3SE`, `boot_prob>=7.7561e-15`, `BA=4.0->75.546106`, `4x`-surv `->75.574183`). Exact 1D nested-suffix `KNAP-9G` (`verify_boot_gate_knapsack_sg` `ok=True`, zero new premises).

## 2. Diagnostics (`part="diagnostics"`, `7/7` PASS), H3 & Plan Numbers

- `MONIC_M1` mini (`u=5,p=27631`): `0/100` zeros vs `19.80`, Fano `<=1.50`, H5-W `0.9763<1.00`, `prod_mu_cons>=1.65>=1.5`.
- 24 prod special-`q` + 24 boot 12D lattices: Bareiss `9/10` live, `3,456` boot cands gated (`0` fails). Quadratic analogues (`u=13,2`): `0/224` zeros; `u=2` `pooled_oe_fail=0.7935<0.85`.
- L-LA (`(63.5,63.5), exc=0.0394, W=14`): 50/50 zero-loss (`min_ncols_28=83>=50`, `max_rel_fit_err=0.0944<0.15`), peel `exc_crit=0.037349`, `surplus_u>=2.159e-5`, `h=0.998490`, live `filtsim` at exact `(63.5,63.5), exc=0.0394` (`U=2^{19}->2^{20}` `1.1e-5->7.0e-6`, `tab_r=0.697`), `M_gram` `main_matrix<=1.37057e-8`, `LA_MONT4_IR=167>=162`, `mem_1own<=2^{59.3440}` B.
- Plan (`340` nodes, `BA=2.0, D2=2.0`): `boot_root_bytes<=2^{61.9455}` B, `bbw<=7.9152e23, bbp<=0.011785, bbc<=11.612`, **`two_logs<=2^{73.897993328}`**, claim **`<=2^{75.505751467}`**.

## 3. DESCBK (`verify_descbk_constants`, `part='descbk'`)

|Constant|Typed|Proved|Live Proof|
|---|---:|---:|---|
|`SIEVE_HIT`|20.0|5.95|`desc_sieve_hit8` (`4.25+1.26=5.51`, `5.865+0.077=5.942<=5.95`)|
|`SCAN`/`ZERO`|2.0 / 0.25|43/256 / 34/1024|`desc_scan8_u8`, `desc_zero16`|
|`PAIR_SETUP`|7.7088e7|10,570,000|`univ_pair_setup_p59_ir_int=10,559,630`|
|`IDEAL`|2^26|2^24|`6*215*45*mul_L(4)=16,602,300<2^{24}`|
|`FIX_LLL`|2^40|35,800,000,000|`univ_boot_wc_ir_int=35,743,665,310`|
|`OMEGA_BITS`|16|20|`tdiv20` (`82,025` primes, `583` ECM targets)|
