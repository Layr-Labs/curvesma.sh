# ADAPTIVE.md: Pure k=1 Boole + 9-Gate Boot (`KNAP-9G`), `EK()`, Split `53.3/53.7`, Sharded `D1` & BBLP-16

## 1. Pure k=1 Zero-Retry Boole + Wald i.i.d. 9-Gate Boot

Pure `k=1` zero-retry Boole descent (`LB=59.0`, `p0_floor=0.001`, **590 nodes**: 480-row `plan59` + `57` `f`-leaves `[53.3,59.0]->53.3` + `53` `g`-leaves `[53.7,59.0]->53.7`, `t_run=2^{112}` u) in i.i.d. 9-gate progressive boot (Wald), `MONIC_M1` (`ALPHA=-0.995/-0.946`), BBLP-16 (`AX=16`, `SEPARATION=0.60`), `2.0*psurv512_hi`, `boot=[174,87,14,1], ea=[2,1340]` (`x_EA=61.3958`):

1. **Zero-Retry `k=1` DAG (`p_node_abort=p_repeat_loss=p_descent_fail=0`):**
   - **`H5`/`H5-W`:** `P(M=0|slot)<=max(0.001,(1+0.5*mu)^{-1})` (§2); gated cands `<=2.0*psurv512_hi`.
   - **`H5-C` (`G===1.0` on `[53.3,59.0]`/`[53.7,59.0]` & Observable Floored `2/lam^2` Below Cutoff):**
     - **Above cutoff:** 110 exact `0.1`-bit leaves (`bot_part_err=0.0`, **`G===1.0`**).
     - **Below cutoff (`[20,53.3)` `f`, `[20,53.7)` `g`; zero `C<100`, zero `10^{-9}` tail):** Exact unbiased midpoint `EK()` (`lf=67.0, lg=66.5, exc=0.120`) certifies **`exc_crit=0.069597<0.120`** (`1.7242x`), **`peel_h=0.996012`**, `surplus_u=1.71e-4` (`42.7x` above `TEXC_REL=4e-6`). With `Ec=6`, `M(E)=6*2^{log2_rels-E}*kappa_rho(u_main,E/l_main)`, `lam(E)=M(E)*(1-peel_h)*BOT_LAM_SCALE`, we charge:
       $$G(E)=\max\!\left(0.005,\;\min\!\left(1.0,\;\frac{2}{\lambda(E)^2}\right)\right)\quad(\text{`ek\_molloy\_cooper\_2core\_floored\_2overlam2'`}).$$
       Since $2e^\lambda-\lambda^2(1+\lambda)\ge +2.462253>0$ for all $\lambda>0$, $(1+\lambda)e^{-\lambda}<\min(1,2/\lambda^2)\le G(E)$ globally (`floored_2overlam2_dominates_ek=True`).
     - **Genuine `C_6` Calibration (`verify_h5c_omitted_incidence=True`, `synthetic_h5c_used=False`, `skipped_below_cutoff=0`, `peel_straddles_prod=True`):** 6 `B`-smooth + 2 quadratic + genuine `K_h` `O_h^2` 6-orbit `C_6` campaigns straddling `0.996012` (`mean_peel_h=0.93167` & `0.99624`, all `obs+3SE<=pred`).
   - **Sharded `D1`, Cogentic & BBLP-16:** `verify_d1_5d_row_cert=True` (`KERNELS.md` §3); `verify_cogentic_stnfs_lemmas=True` (`55/55` neg-corr, `617.92x`; `<=6.773e-5`); `verify_bblp16_rank1_family=True` (`AX=16`, `128/128` pairs, `711` targets).
2. **Wald i.i.d. 9-Gate Boot (`KNAP-9G`, `sc=2`):** Bareiss LLL (`<=40.693B<=41B`), `22,019` distinct-`|N_g|`, 9 gates (`61.40/1340`..`152.44/335`), `boot_prob>=1.56e-15`, `two_boot_exp<=74.02`, Pollard-Strassen `<=2^{57.522}` Ir (charged `2^{59}`), DF root `<=2^{58.9246}` B (peak `<=2^{61.9246}` B). **Premises (`H-EB0..9G`):** `BA=D2=2.0`, Gate-1 `1.0735+-0.0065` (`+3SE=1.0930<2.0`), `boot_evidence`, `boot_mini` `14,784` lat (`6/6` `>=0.6307`, `5/6` CI LB `>=0.5260`), `boot_gate_knapsack_ok=True`.

## 2. Diagnostics (`7/7`), L-LA & Plan Summary

- **Diagnostics:** `MONIC_M1` (`u=5`, `0/100` zeros, H5-W `0.9763<1`), 24 sq + 24 boot 12D lattices (`3,456` cands, `0` fails), quadratic `u=13/2` (`pooled_oe_fail=0.7935<0.85`), live trim pair (`log2U=17, exc_override=0.25`, `0` lost/errs).
- **L-LA (`(67.0,66.5), exc=0.120, W=21, td=Aa=0.732`):** 32-run `2^{24}..2^{29}` unmodified C `filtsim_csr` (synced live Python `2^{18}->2^{19}` zero `exc_override`): `32/32` zero-loss & 4-metric monotonicity, `ncols_pow_r2=0.99487>=0.95`, `min_ncols_29=233`, `N_sw_U_29<=4.4610e-6<5.20e-6`, `N_l_U_29<=4.4536e-6<5.20e-6`, `ncols_U_29=4.4750e-7<5.20e-7`, `k5_exp_max_29=8.4636<9.0` (`C_GEN_1=38.0`), `tab_r<=0.7010<1.00` -> Gram BW (`bw=(1024,48)`, `mem_1own<=2^{60.7613}` B). **Totals:** `Phi_tree=0.5452<=0.6`, `mu_min=452.75>=400`, `two_dag<=76.8322`, **`two_logs<=77.023906157`**, claim **`<=78.849834180`**.

## 3. DESCBK: Six Descent Constants (`part='descbk'`)

|Constant|Typed|Now|Live Proof|
|---|---:|---:|---|
|`SIEVE_HIT`|20.0|6.12|`desc_sieve_hit8`(34/8)+`1.27=5.52<=6.12>=6.04+0.072=6.112`|
|`SCAN`/`ZERO`|2.0/0.25|83/512, 34/1024|`desc_scan8_u8`(83/512), `desc_zero16`(34/1024)|
|`PAIR_SETUP`|7.71e7|10,000,000|`univ_pair_setup_p59_ir_int=9,959,704`|
|`IDEAL`|2^{26}|2^{24}|`6*215*45*mul_L(4)=9,694,350<16,777,216`|
|`FIX_LLL`|2^{40}|41,000,000,000|`univ_boot_wc_ir_int=40,692,922,191`|
|`OMEGA_BITS`|16|20|`tdiv20` strips `82,025` primes `<=2^{20}` (`711` targets)|
