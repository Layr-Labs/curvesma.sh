# ADAPTIVE.md: Pure k=1 Boole + Wald 9-Gate Boot (`sc=2` `KNAP-9G`), Exact 2-Core `<2^{53.3}` Survival, 57-Bin Bottom Band (`Ct=53.3`), 0.5-Bit `plan59`, Gram L-LA & `DESCBK`

## 1. Pure k=1 Zero-Retry Boole + Wald i.i.d. Kept-Candidate 9-Gate Boot

Pure `k=1` zero-retry Boole descent (`LB=59.0`, `p0_floor=0.001`, **594 nodes**: `0.5`-bit 480-row `plan59` + `114` leaves from 57-bin `0.1`-bit bottom band `[53.3,59.0]->53.3`, `t_run=2^{112}` u) wrapped in unbounded i.i.d. fresh-`e` 9-gate progressive boot (Wald), `MONIC_M1` (`ALPHA=-0.995/-0.946`), 1-rung T2 ECM (`SEPARATION=0.60`), `2.0*psurv512_hi`, `boot=[174,87,14,1], ea=[2,1340]` (`x_EA=61.3958`):

1. **Zero-Retry `k=1` DAG (`p_node_abort=p_repeat_loss=p_descent_fail=0`):** Each of the 594 nodes scans once, enforces pre-norm (`|a_k|,|b_k|<2^{48}`, `ncrt=44`) and post-norm gates, strips `<=2^{20}` via `tdiv20` (`<=2^{59}` via `strip_price`), and takes its first usable relation:
   - **`H5`:** `P(M=0|slot)<=max(0.001,(1+0.5*mu)^{-1})` (§2/`diagnostics`). **`H5-W`:** Expected gated cands `<=2.0*psurv512_hi`.
   - **`H5-C` (`G===1.0` on `[53.3,59.0]` & Exact 2-Core `peel_h` Omission `<2^{53.3}`):**
     - **Above cutoff (`[53.3,59.0]`):** `BOT_SUBBINS_ON=True` partitions `[53.3,59.0]` into 57 exact `0.1`-bit sub-bins (`114` leaves, `BOT_RF in [71..89]`, `BOT_RG in [71..91]`, monotone, `bot_part_err=0.0`, **`G===1.0` unconditionally**, zero `peel_h` dependence).
     - **Below cutoff (`[20.0,53.3)`):** Zero hard-coded `0.4` constant; zero `C<100` cutoff in `EK()`. For a prime ideal `q` of bit-length `E<53.3`, raw incidence in `R_0=2^{55.3385}` relations (`log2_rels=log2_R-2.25*SE`) is `M(E)=2^{log2_rels-E}*(1/6)*kappa_rho(u_main,E/l_main)` (`lf_main=lg_main=64.0`). Under full-range `EK()` over `[20,64]` (`peel_h=0.992482`, `exc_crit=0.115088<0.320`, `surplus_u=5.912e-4`), surviving degree is `Poisson(lam)` with `lam=M(E)*(1-peel_h)`. A column is absent from the 2-core iff surviving degree `<=1`, giving exact **`P_omit(E)=(1+lam)*exp(-lam)`** in `evaluate_descent()`, matching `EK()` algebraically 1-to-1.
     - **Zero-skip `verify_h5c_omitted_incidence()` (`skipped_below_cutoff=0`):** Validates `f_{G=1}` on 6 exhaustive `B`-smooth regimes (`obs/pred_g1<=0.9777<1.0`) and 2 live peeling+descent campaigns (`B=1009, C=512`, `500` targets each): moderate (`box=(22,44)`, `799->707`, `peel_h=0.1151`: `obs_lo=0.0240 +3SE=0.0446<=0.1611`, `obs_hi=0.1100 +3SE=0.1520<=0.1828<=0.2793`, `obs_tot=0.1340 +3SE=0.1797<=0.4404`); heavy (`box=(15,30)`, `473->319`, `peel_h=0.3256`: `obs_lo=0.2320 +3SE=0.2893<=0.4787`, `obs_hi=0.1840 +3SE=0.2360<=0.2793`, `obs_tot=0.4160 +3SE=0.4833<=0.7580`).
   - Boole gives `Phi_tree<=0.524824<=0.60` => Wald **`E[runs/log]<=2.104482<=2.50`**. **H-ECM/H-SEP (`>=0.60`)** verify all `686` targets (`min_iv_ratio=1.005428>=1.0`).
2. **Wald i.i.d. Fresh-`e` 9-Gate Progressive Boot (`boot=[174,87,14,1], ea=[2,1340]`):**
   - Uniform `e in [0,r-1]`, unified 2-stage `11/40->9/10` Bareiss LLL (`<=40.693B<=41B=FIX_LLL` across `boot_dp`, `descent_bn254_v6.py`, and replay), `O_K`-primitive distinct-`|N_g|` vectors (`86.012/144` mean, `K_min=62`, `22,019` norms), batch-stripped `<=2^{61.3958}`, then 9 progressive gates `(k,b,tau,surv/lat,Ir/lat)`: `(2,61.40,1340,6.30e-4,2.28e10)`, `(12,73.38,1278,2.08e-4,1.18e10)`, `(18,80.56,1215,5.16e-5,5.89e9)`, `(23,86.55,1133,8.83e-6,1.42e10)`, `(41,108.11,958,9.87e-7,3.52e9)`, `(49,117.70,857,2.74e-7,5.30e9)`, `(62,133.27,606,6.04e-9,3.15e8)`, `(73,146.45,466,1.91e-9,1.43e8)`, `(78,152.44,335,2.78e-10,4.49e7->174.0)`. Boot ECM `6.398e10` Ir/lat (`0.4651` of `W`), `boot_prob>=3.8782e-15`, `two_boot_exp<=72.6768`. Retains DF root `P` (`<=2^{58.9246}` B, peak `<=2^{61.9246}` B); Step B (`<=2^{57.644}` Ir, charged `2^{59}` Ir) deferred past Gate-9.
   - **Boot Premises (`H-EB0`, `H-EB0-9G`, `H-EB1..3`):** `BA=D2=2.0`, `p_use(m)=A_1(m)` (`df_sg`, `<1e-15` vs `df_3g`): `H-EB0` Gate-1 `<=2.0*psurv512_hi(m_i-10)` (`1.0735+-0.0065`, `+3SE=1.0930<2.0`); `H-EB0-9G` Gates `2..9` `<=S_r(m_i)` (`boot_evidence`, `u=-3`: `[0.5538,0.7848]`, `u=+5`: `[0.0000,0.6369]`); `H-EB1` `1.0261+-0.0063`, `boot_mini` `14,784` lat (`6/6` point `>=0.6307`, `5/6` CI LB `>=0.5260`, `(u=5,L=18)` `0.7717` CI `[0.4911,1.1083]`); `H-EB2/3` `C_a=7.3771e-5`, `p_boot>=3.8782e-15` (`BA=4.0` -> `79.909288`, `4x`-all-9-gates -> `79.910800`).
   - **Exact `sc=2` `KNAP-9G`:** Exact 9-gate integer Pareto DP (`boot_gate_knapsack_ok=True`, zero new premises).

## 2. Empirical Diagnostics (`part="diagnostics"`, `7/7` PASS, `<300 MB` RSS)

1. **`MONIC_M1` (`u=5, p=27631, r=27481`):** 100 matched-`q` ideals + 6 replays: `0/100` zeros vs `19.80`, Fano `<=1.50`, H5-W `0.9763<1.00`, `prod_mu_cons_over_mod_min=1.65>=1.5`.
2. **24 Special-q + 24 Boot 12D Lattices:** Unified Bareiss `9/10` live (`q in [2^{65},2^{212}]`), `3,456` boot cands (`0` fails).
3. **Quadratic Analogues (`u=13, 2`):** `0/224` zeros (`u=13`); 64 live strict-`k=1` roots + 9,870-root set (`u=2`, `pooled_oe_fail=0.7935<0.85`).

## 3. L-LA via Unconditional Cauchy-Binet Gram (`(64.0,64.0)`, `exc=0.320`, `W=20`)

9-scale `2^{20}..2^{28}` `W=20, W_ROW=26.0` `H3` ladder (`50/50` zero-loss, strictly monotone on `N_sw_U`, `N_l_U`, `ncols_U`, `max_ratio=0.6048<1.0`, `ncols_pow_r2=0.99624>=0.98`, `min_ncols_all50=2`, `min_ncols_28=12>=10`, zero-cutoff `EK()` `exc_crit=0.115088<0.320`, `peel_h=0.992482`) feeds unmodified `M` (`0` drops, `2.6e-6/2.6e-6/14.0/1.00`, `NC27=2.0e-7` >= `2.863x` `c_28` & `10.533x` `max_pred`) to `M_gram=M_prod^T D_alpha M_prod` (`P(det=0)<=7.69106e-9`, `_seg_mont4_cios=162<=167`, `bw=(384,24)`, `mem_1own<=2^{59.3138}` B).

## 4. Plan-Dependent Numbers & `sc=2` `KNAP-9G` (`proof.md` §§4, 9)

594-node DAG (`480`-row `0.5`-bit `plan59` + `114`-leaf 57-bin `[53.3,59.0]` bottom band, `p0_floor=0.001`, `BA=D2=2.0`, `boot=[174,87,14,1], ea=[2,1340]`): `mu_min>=529.60`, `p0_max<=0.003763`, `Phi_tree<=0.524824`, `E[runs/log]<=2.104482`, `boot_prob>=3.8782e-15`, `boot_root_bytes<=2^{61.9246}` B, `bbw<=2.7435e25, bbp<=0.013883, bbc<=13.883`, **`two_logs<=77.596719562`** (`two_dag<=77.548258`, `two_boot_exp<=72.676784`), claim **`<=79.905544896`**.

## 5. DESCBK: All Six Descent Constants (`verify_descbk_constants`, `part='descbk'`)

|Constant|Typed|Now (Proved)|Live Proof|
|---|---:|---:|---|
|`SIEVE_HIT`|20.0|5.52|`+ls64` `desc_sieve_hit8` (`34/8`)+`1.26=5.51<=5.52` & `>=5.439=C_LAT_LEAF+PT_FB_EXC`|
|`SCAN`/`ZERO`|2.0 / 0.25|83/512 / 34/1024|Live `+ls64` `desc_scan8_u8` (`83/512`), `desc_zero16` (`34/1024`)|
|`PAIR_SETUP`|7.7088e7|10,000,000|`univ_pair_setup_p59_ir_int=9,959,704` (`3/8->3/4` + reg-res Bareiss)|
|`IDEAL`|2^{26}|2^{24}|`6 * 215 * 45 * mul_L(4) = 9,694,350 < 16,777,216`|
|`FIX_LLL`|2^{40}|41,000,000,000|`univ_boot_wc_ir_int=40,692,922,191` (unified 2-stage `11/40->9/10` + reg-res Bareiss)|
|`OMEGA_BITS`|16|20|`tdiv20` strips all `82,025` primes `<=2^{20}` (`686` ECM targets)|
