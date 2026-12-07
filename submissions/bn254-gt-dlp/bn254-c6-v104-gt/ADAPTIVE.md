# ADAPTIVE.md: Pure k=1 Boole + Wald 9-Gate Boot (`sc=2` `KNAP-9G`), 46-Bin Bottom Band (`Ct=54.4`), 0.5-Bit `plan59`, Gram L-LA & `DESCBK`

## 1. Pure k=1 Zero-Retry Boole + Wald i.i.d. Kept-Candidate 9-Gate Boot

Pure `k=1` zero-retry Boole descent (`LB=59.0`, `p0_floor=0.001`, **572 nodes**: `0.5`-bit 480-row `plan59` + `92` leaves from exact 46-bin `0.1`-bit bottom band `[54.4,59.0]->54.4`, `t_run=2^{112}` u) wrapped in unbounded i.i.d. fresh-`e` 9-gate progressive early-abort boot (Wald), `MONIC_M1` (`ALPHA=-0.995/-0.946`), 1-rung T2 ECM (`SEPARATION=0.60`), `2.0*psurv512_hi`, `boot=[174,87,14,1], ea=[2,1340]` (`x_EA=61.3958`):

1. **Zero-Retry `k=1` DAG (`p_node_abort=p_repeat_loss=p_descent_fail=0`):** Each of the 572 nodes scans its ball once, enforces pre-norm (`|a_k|,|b_k|<2^{48}`, `ncrt=44`) and post-norm gates, strips `<=2^{20}` via `tdiv20` (`<=2^{59}` via `strip_price`), and takes its first usable relation:
   - **`H5`:** `P(M=0|slot)<=max(0.001,(1+0.5*mu)^{-1})` (§2/`diagnostics`). **`H5-W`:** Expected gated cands `<=2.0*psurv512_hi`.
   - **`H5-C` (`G===1.0` on `[54.4,59.0]` & Post-Purge `<2^{54.4}` Survival):** `BOT_SUBBINS_ON=True` partitions `[54.4,59.0]` into 46 exact `0.1`-bit sub-bins (`92` leaves, `BOT_RF in [58..68]`, `BOT_RG in [58..69]`, monotone, `bot_part_err=0.0`, `G===1.0` unconditionally, zero `peel_h` dependence). Below `2^{54.4}`, every prime `q<2^{54.4}` has high initial incidence `M>=2^{56.49}/q^2>>10` (vs low-incidence `[58,63.5]`-bit primes dominating `1-h=0.00151`), so post-purge survival `1-exp(-0.6*M)` is indistinguishable from `1` (`filtsim`/`RANK-BRIDGE.md`). `verify_h5c_omitted_incidence()` checks `f_{G=1}` on 6 exhaustive `B`-smooth regimes (`obs/pred_g1<=0.9861<1.0`) and 500 live conjugate-prime-ideal descents post-purge (`799->707` rels): `obs_omit=0.0940` (`3SE ub=0.1332<=0.1614<0.2546`), `obs_all=0.1720` (`0.6755<1.0`).
   Boole gives `Phi_tree<=0.493457<=0.60` => Wald **`E[runs/log]<=1.974163<=2.50`**. **H-ECM/H-SEP (`>=0.60`)** verify all `670` targets / `669,527` intervals (`min_iv_ratio=1.005428>=1.0`).
2. **Wald i.i.d. Fresh-`e` 9-Gate Progressive Boot (`boot=[174,87,14,1], ea=[2,1340]`):**
   - Uniform `e in [0,r-1]`, exact `11/40->9/10` Bareiss LLL (`<=37.70B<=38B=FIX_LLL`, `boot_dp`), `O_K`-primitive distinct-`|N_g|` vectors (`86.012/144` mean, `K_min=62`, `22,019` norms), batch-stripped `<=2^{61.3958}`, then 9 progressive gates `(k,b,tau,surv/lat,Ir/lat)`:
     `(2,61.40,1340,6.30e-4,2.28e10)`, `(12,73.38,1278,2.08e-4,1.18e10)`, `(18,80.56,1215,5.16e-5,5.89e9)`, `(23,86.55,1133,8.83e-6,1.42e10)`, `(41,108.11,958,9.87e-7,3.52e9)`, `(49,117.70,857,2.74e-7,5.30e9)`, `(62,133.27,606,6.04e-9,3.15e8)`, `(73,146.45,466,1.91e-9,1.43e8)`, `(78,152.44,335,2.78e-10,4.49e7->174.0)`.
     Total boot ECM `6.398e10` Ir/lat (`0.4755` of `W`), `boot_prob>=5.6156e-15` (`+16.4%` vs `v85`), `two_boot_exp<=72.0197`. Retains DF root `P` (`<=2^{58.9246}` B, peak `<=2^{61.9246}` B); Step B (`<=2^{58.092}` Ir, charged `2^{59}` Ir) deferred past Gate-9.
   - **Boot Premises (`H-EB0`, `H-EB0-9G`, `H-EB1..3`):** `BA=D2=2.0`, `p_use(m)=A_1(m)` (`df_sg`, `<1e-15` vs `df_3g`):
     - **`H-EB0`:** Gate-1 `<=2.0*psurv512_hi(m_i-10)` (`1.0735+-0.0065`, `+3SE=1.0930<=1.1021<2.0`).
     - **`H-EB0-9G`:** Gates `r=2..9` `<=S_r(m_i)` via `joint_u2(k_0,k_r)` (`D2=2.0`, `S_r<=S_{r-1}`), audited on all 8 intermediate gates (`boot_evidence`, `u=-3`: `[0.5538,0.7848]<=1.0`; `u=+5`: `[0.0000,0.6369]<=1.0`).
     - **`H-EB1`:** `E[U(e)]>=c_st_min*E[E(e)]/BA` (`1.0261+-0.0063`, `-3SE=1.0072>>0.50`; `boot_mini` `14,784` lat: `6/6` point `>=0.6307`, `5/6` CI LB `>=0.5260`, `(u=5,L=18)` `0.7717` CI `[0.4911,1.1083]`).
     - **`H-EB2/H-EB3`:** Pair loss `C_a=7.3771e-5<<1`; `256`-lat `3SE` `p_boot>=5.6156e-15` (`BA=4.0` -> `75.638135`, `4x`-all-9-gates -> `75.657948`).
   - **Exact `sc=2` `KNAP-9G` (`boot_gate_knapsack_sg(..., sc=2)`):** Exact 9-gate integer Pareto DP (`floor(2*w)<=floor(2*tau)`, zero discretization slack on `0.5`-bit rows, exact branch-and-bound pruning), verified `J_2<=J_1` + brute force + 48 random + 16 6-gate instances (`boot_gate_knapsack_ok=True`, zero new premises).

## 2. Empirical Diagnostics (`part="diagnostics"`, `7/7` PASS, `<300 MB` RSS)

1. **`MONIC_M1` Miniature (`u=5, p=27631, r=27481`):** 100 matched-`q` ideals + 6 replays: `0/100` zeros vs `19.80`, Fano `<=1.50`, H5-W `0.9763<1.00`, `prod_mu_cons_over_mod_min=1.65>=1.5`.
2. **24 Special-q + 24 Boot 12D Lattices:** Bareiss `9/10` live (`q in [2^{65},2^{212}]`), `3,456` boot cands (`0` fails).
3. **Quadratic Analogues (`u=13, 2`):** `0/224` zeros (`u=13`); 64 live strict-`k=1` roots + 9,870-root set (`u=2`, `pooled_oe_fail=0.7935<0.85`).

## 3. L-LA via Unconditional Cauchy-Binet Gram Operator (`(63.5,63.5)`, `exc=0.0394`, `W=14`)

9-scale `2^{20}..2^{28}` `W=14` `H3` ladder (`50/50` zero-loss, `min_ncols_28=83>=50`, `max_rel_fit_err=0.0944<0.15`, peel `exc_crit=0.037349<0.0394`, `h=0.998490`) feeds unmodified `M` (`0` drops, `3.5e-6/11.20/1.00`, `NC_CAP=5.0e-7`) to `M_gram=M_prod^T D_alpha M_prod` (`P(det=0)<=1.37057e-8`, `_seg_mont4_cios=162<=167`, `bw=(384,24)`, `mem_1own<=2^{59.3440}` B).

## 4. Plan-Dependent Numbers & `sc=2` `KNAP-9G` (`proof.md` §§4, 9)

572-node DAG (`480`-row `0.5`-bit `plan59` + `92`-leaf 46-bin `[54.4,59.0]` bottom band, `p0_floor=0.001`, `BA=D2=2.0`, `boot=[174,87,14,1], ea=[2,1340]`): `mu_min>=500.78`, `p0_max<=0.003978`, `Phi_tree<=0.493457`, `E[runs/log]<=1.974163`, `boot_prob>=5.6156e-15`, `boot_root_bytes<=2^{61.9246}` B, `bbw<=1.3679e24, bbp<=0.012027, bbc<=11.612`, **`two_logs<=74.256100876`** (`two_dag<=73.911983`, `two_boot_exp<=72.019673`), claim **`<=75.591639002`**.

## 5. DESCBK: All Six Descent Constants (`verify_descbk_constants`, `part='descbk'`)

|Constant|Typed|Now (Proved)|Live Proof|
|---|---:|---:|---|
|`SIEVE_HIT`|20.0|6.13|`+ls64` `desc_sieve_hit8` (`34/8`)+`1.26=5.51<=6.13` & `>=6.120=C_LAT_LEAF+PT_FB_EXC`|
|`SCAN`/`ZERO`|2.0 / 0.25|83/512 / 34/1024|Live `+ls64` `desc_scan8_u8` (`83/512`), `desc_zero16` (`34/1024`)|
|`PAIR_SETUP`|7.7088e7|10,000,000|`univ_pair_setup_p59_ir_int=9,959,704` (`3/8->3/4` + reg-res Bareiss)|
|`IDEAL`|2^{26}|2^{24}|`6 * 215 * 45 * mul_L(4) = 9,694,350 < 16,777,216`|
|`FIX_LLL`|2^{40}|38,000,000,000|`univ_boot_wc_ir_int=37,692,606,171` (`11/40->9/10` + reg-res Bareiss)|
|`OMEGA_BITS`|16|20|`tdiv20` strips all `82,025` primes `<=2^{20}` (`670` ECM targets)|
