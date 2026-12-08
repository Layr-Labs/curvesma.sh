# ADAPTIVE.md: Pure k=1 Boole + Wald 9-Gate Boot (`sc=2` `KNAP-9G`), Distribution-Free Cantelli `F=2.0` `<2^{53.3}`, 57-Bin Bottom Band, Gram L-LA & `DESCBK`

## 1. Pure k=1 Zero-Retry Boole + Wald i.i.d. 9-Gate Boot

Pure `k=1` zero-retry Boole descent (`LB=59.0`, `p0_floor=0.001`, **594 nodes**: 480-row `0.5`-bit `plan59` + `114` leaves from 57-bin `[53.3,59.0]->53.3`, `t_run=2^{112}` u) wrapped in i.i.d. fresh-`e` 9-gate progressive boot (Wald), `MONIC_M1` (`ALPHA=-0.995/-0.946`), 1-rung T2 ECM (`SEPARATION=0.60`), `2.0*psurv512_hi`, `boot=[174,87,14,1], ea=[2,1340]` (`x_EA=61.3958`):

1. **Zero-Retry `k=1` DAG (`p_node_abort=p_repeat_loss=p_descent_fail=0`):** Each node scans once (`|a_k|,|b_k|<2^{48}`, `ncrt=44`), strips `<=2^{20}` via `tdiv20` (`<=2^{59}` via `strip_price`), takes first usable relation:
   - **`H5`/`H5-W`:** `P(M=0|slot)<=max(0.001,(1+0.5*mu)^{-1})` (§2/`diagnostics`); gated cands `<=2.0*psurv512_hi`.
   - **`H5-C` (`G===1.0` on `[53.3,59.0]` & Distribution-Free Cantelli `F=2.0` `<2^{53.3}`):**
     - **Above cutoff (`[53.3,59.0]`):** 57 exact `0.1`-bit sub-bins (`114` leaves, `BOT_RF in [71..89]`, `BOT_RG in [71..91]`, `bot_part_err=0.0`, **`G===1.0`**).
     - **Below cutoff (`[20.0,53.3)` — Cofactor-Reduction Dominance + One-Sided Cantelli):** Zero `0.4`, zero `C<100` in `EK()`, zero Poisson/exponential tail. Order-6 quotient (`tau=Frob^{10}`) collapses 6 conjugate ideals into 1 `Z[omega]` col (`Ec=6`), raw incidence `M(E)=6*2^{log2_rels-E}*kappa_rho(u_main,E/l_main)` (`lf=lg=64.0`, `log2_rels=55.979595`). Full-range `EK()` at `exc=0.50` gives `exc_crit=0.279924<0.50`, `peel_h=0.946811` (`1-peel_h=0.053189`), `surplus_u=4.460e-3`, baseline post-peel expectation `lam(E)=M(E)*(1-peel_h)`. Any relation containing small `q<2^{53.3}` has smaller cofactor `N/q<N`, so its remaining factors are smaller and strictly more likely to survive 2-core peeling: cofactor-reduction dominance `E[D_q]>=lam(E)` (empirically `core/mu=1.91..2.08>1.0` in genuine `C_6`). In a 2-core, surviving cols have `D_q>=2`, so `{D_q=0}={D_q<=1}`. By **one-sided Cantelli** under `Var(D_q)/E[D_q]<=F` (`BOT_FANO_F=2.0`, empirically `fano_lo<=0.33, fano_tot<=1.00<<2.0`), `P(D_q=0)=P(D_q<=1)<=Var/(Var+(E[D_q]-1)^2)<=F*E[D_q]/(F*E[D_q]+(E[D_q]-1)^2)<=F*lam/(F*lam+(lam-1)^2)` for `lam>1` (`1` for `lam<=1`), as `(m-1)^2/(F*m)` increases for `m>1`. At `E=53.2..53.3`: `M_f=439.77, lam_f=23.3906, G_f=0.085348`; `M_g=544.54, lam_g=28.9630, G_g=0.068971`; at `50.0..50.1`: `lam_f=186.56, G_f=0.010720`. Sensitivity `F=1/2/3`: `80.810107` / **`80.811378`** / `80.813437` (`ok=True`).
     - **100% Genuine Number-Field + `C_6` 6-Orbit High-Peel Audit (`verify_h5c_omitted_incidence`, `synthetic_h5c_used=False`, `skipped_below_cutoff=0`, `peel_straddles_prod=True`):** (a) 6 exhaustive `B`-smooth regimes (`obs/pred_g1<=0.9777`) + 2 genuine quadratic peels (`B=1009, C=512`, `500` real special-`q` descents, Cantelli `F=2.0`: `peel_h=0.1151` `obs_lo+3SE=0.0446<=0.6868, tot+3SE=0.1797<=0.9661`; `peel_h=0.3256` `obs_lo+3SE=0.2893<=1.2295, tot+3SE=0.4833<=1.5088`). (b) Two **genuine `K_h` `O_h^2` 6-orbit `C_6` high-peel + real `C_6` special-`q` first-usable descents** straddling `peel_h=0.946811` (`B_cut=400`, `64` omitted split targets each, 2D Gauss+Babai, zero skips): `c6_6orb_peel92` (`B=1.5e6`, `855->70` rels, `peel_h=0.91813<0.946811`, `core/mu=1.9114`, `fano_lo=0.3035, fano_tot=0.7487<2.0`, `obs_lo+3SE=0.0970<=0.8364` an / `<=0.7409` raw, `obs_hi=1.5625<=1.7969`, `obs_tot+3SE=1.8501<=2.6333`); `c6_6orb_peel95` (`B=3.0e6`, `830->36` rels, `peel_h=0.95663>0.946811`, `core/mu=2.0800`, `fano_lo=0.3247, fano_tot=0.9983<2.0`, `obs_lo+3SE=0.2720<=1.1326` an / `<=1.0670` raw, `obs_hi=1.7656<=1.8750`, `obs_tot+3SE=2.1794<=3.0076`).
   - Boole: `Phi_tree<=0.576241<=0.60` => Wald **`E[runs/log]<=2.359834<=2.50`**. **H-ECM/H-SEP (`>=0.60`):** `686` targets (`min_iv_ratio=1.005428>=1.0`).
2. **Wald i.i.d. Fresh-`e` 9-Gate Progressive Boot (`boot=[174,87,14,1], ea=[2,1340]`):**
   - Unified `11/40->9/10` Bareiss LLL (`<=40.693B<=41B=FIX_LLL`), `O_K`-primitive distinct-`|N_g|` (`86.012/144` mean, `K_min=62`, `22,019` norms), batch-stripped `<=2^{61.3958}`, 9 gates `(k,b,tau,surv/lat,Ir/lat)`: `(2,61.40,1340,6.30e-4,2.28e10)`, `(12,73.38,1278,2.08e-4,1.18e10)`, `(18,80.56,1215,5.16e-5,5.89e9)`, `(23,86.55,1133,8.83e-6,1.42e10)`, `(41,108.11,958,9.87e-7,3.52e9)`, `(49,117.70,857,2.74e-7,5.30e9)`, `(62,133.27,606,6.04e-9,3.15e8)`, `(73,146.45,466,1.91e-9,1.43e8)`, `(78,152.44,335,2.78e-10,4.49e7->174.0)`. Boot ECM `6.398e10` Ir/lat (`0.4651` of `W`), `boot_prob>=4.4989e-15`, `two_boot_exp<=72.6281`; DF root `<=2^{58.9247}` B (peak `<=2^{61.9247}` B); Step B (`<=2^{57.645}` Ir, charged `2^{59}`) deferred past Gate-9.
   - **Boot Premises (`H-EB0..9G`, `H-EB1..3`):** `BA=D2=2.0`, `df_sg` (`<1e-15` vs `df_3g`): Gate-1 `1.0735+-0.0065` (`+3SE=1.0930<2.0`); Gates `2..9` (`boot_evidence`, `u=-3:[0.5538,0.7848]`, `u=+5:[0.0000,0.6369]`); `H-EB1` `1.0261+-0.0063`, `boot_mini` `14,784` lat (`6/6` point `>=0.6307`, `5/6` CI LB `>=0.5260`); `H-EB2/3` `C_a=7.3771e-5` (`BA=4.0` -> `80.813310`, `4x`-all-9-gates -> `80.814092`). Exact `sc=2` `KNAP-9G` (`boot_gate_knapsack_ok=True`).

## 2. Empirical Diagnostics (`part="diagnostics"`, `7/7` PASS, `<300 MB` RSS)

1. **`MONIC_M1` (`u=5, p=27631, r=27481`):** 100 matched-`q` + 6 replays: `0/100` zeros vs `19.80`, Fano `<=1.50`, H5-W `0.9763<1.00`, `prod_mu_cons_over_mod_min=1.65>=1.5`.
2. **24 Special-q + 24 Boot 12D Lattices:** Unified Bareiss `9/10` (`q in [2^{65},2^{212}]`), `3,456` boot cands (`0` fails).
3. **Quadratic Analogues (`u=13, 2`):** `0/224` zeros (`u=13`); 64 live strict-`k=1` + 9,870-root (`u=2`, `pooled_oe_fail=0.7935<0.85`).
4. **Live `Z[omega]` Trim Pair (`log2U=16, exc=0.50, W_target=22, texc_abs=12`):** `s901` (`merges=20, ncols=61`), `s907` (`merges=28, ncols=131`), `0` lost cols, `0` kernel errs.

## 3. L-LA via Unconditional Cauchy-Binet Gram (`(64.0,64.0)`, `exc=0.50`, `W=19`)

9-scale `2^{20}..2^{28}` `W=19, W_ROW=25.0, TEXC_REL=3.0e-5` `H3` ladder (`50/50` zero-loss, strict monotonicity on `N_sw_U/N_l_U/ncols_U`, `max_ratio=0.9236`, `ncols_pow_r2=0.95256` on `20..28` & `0.98067` on `22..28`, `min_ncols_all50=11`, `min_ncols_28=304`, `EK()` `exc_crit=0.279924`, `peel_h=0.946811`) feeds unmodified `M` (`0` drops, `3.7e-5/3.7e-5/12.0/1.00`, `NC27=1.8e-6 >= 1.508x c_28 & 7.088x max_pred`) to `M_gram=M_prod^T D_a M_prod` (`gram_setup_ir<=2^{57.5322}<2^{58.0}`, `CB+SZ<=6.922e-8`, `_seg_mont4_cios=162<=167`, `bw=(1024,48)`, `mem_1own<=2^{60.2997}` B).

## 4. Plan-Dependent Numbers & `sc=2` `KNAP-9G` (`proof.md` §§4, 9)

594-node DAG (`BOT_FANO_F=2.0`, `p0_floor=0.001`, `BA=D2=2.0`, `boot=[174,87,14,1], ea=[2,1340]`): `mu_min>=413.90`, `p0_max<=0.004809`, `Phi_tree<=0.576241`, `E[runs/log]<=2.359834`, `boot_prob>=4.4989e-15`, `boot_root_bytes<=2^{61.9247}` B, `bbw<=2.7435e25, bbp<=0.013883, bbc<=13.883`, **`two_logs<=77.326155859`** (`two_dag<=77.2695`, `two_boot_exp<=72.6281`), claim **`<=80.811377899`**.

## 5. DESCBK: All Six Descent Constants (`verify_descbk_constants`, `part='descbk'`)

|Constant|Typed|Now (Proved)|Live Proof|
|---|---:|---:|---|
|`SIEVE_HIT`|20.0|5.52|`+ls64` `desc_sieve_hit8`(`34/8`)+`1.26=5.51<=5.52 >=5.331=C_LAT_LEAF+PT_FB_EXC`|
|`SCAN`/`ZERO`|2.0 / 0.25|83/512 / 34/1024|Live `+ls64` `desc_scan8_u8`(`83/512`), `desc_zero16`(`34/1024`)|
|`PAIR_SETUP`|7.7088e7|10,000,000|`univ_pair_setup_p59_ir_int=9,959,704` (`3/8->3/4`+reg-res Bareiss)|
|`IDEAL`|2^{26}|2^{24}|`6*215*45*mul_L(4)=9,694,350<16,777,216`|
|`FIX_LLL`|2^{40}|41,000,000,000|`univ_boot_wc_ir_int=40,692,922,191` (unified `11/40->9/10`+reg-res Bareiss)|
|`OMEGA_BITS`|16|20|`tdiv20` strips all `82,025` primes `<=2^{20}` (`686` ECM targets)|
