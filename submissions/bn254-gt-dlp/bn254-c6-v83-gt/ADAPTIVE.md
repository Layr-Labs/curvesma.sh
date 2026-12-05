# ADAPTIVE.md: True-`peel_h` & `B=66` Descent, Computed-Branch `q2`, 26-Bin Ladders (`R<=124`) & `DESCBK`

Pure `k=1` Boole descent (`LB=59.0`, `p0_floor=0.001`, `300` nodes: `248` `plan59` with `J_row in {50.0,51.0,52.0,53.0,54.4,56.0,57.5,59.0}` on `i=j=0` + `52` `0.5`-bit `P_2core` bins on `[46,59]x{f,g}`, `t_run=2^{112}` u) in i.i.d. fresh-`e` 3-gate boot (`MONIC_M1`, `ALPHA=-0.995/-0.946`, 1-rung T2 ECM `SEPARATION=0.60`, `2.0*psurv512_hi`, `boot=[174,87,13,1], ea=[2,1340]`, `x_EA=61.3958`):

1. **Separated Premises (`p_node_abort=p_repeat_loss=p_descent_fail=0`):**
   - `H5`: `P(M=0|slot)<=max(0.001,(1+0.5*mu)^{-1})` (`part="diagnostics"`). `H5-W`: gated survivors `<=2.0*psurv512_hi`.
   - `H5-C` (`legacy_04_eliminated=True`, `h5c_incidence_matches_main_fb_ok=True`): `G===1.0` on `[2^{54.4},2^{59.0}]`, exact `G=exp(-M(d)(1-peel_h))` with `peel_h=0.997865` (`peel_h_used==la.peel.h`) and `lf=lg=66.0` in `M(d)=6*2^{log2_rels-d}*rho((n_main-d)/66)/rho(n_main/66)` identically to `DZ` in `evaluate_descent` and `build_p2core_lb` (`reconstruct` priced `500*2^{log2_rels}` Ir in `C1` and `misc`). `verify_h5c_omitted_incidence()` checks 6 regimes (`<=0.9861`) + `500` live descents (`799->707`).
2. **Strict `P_2core` & Single-Counter Upper-Moment Zero-Indep Ladders (`exact_levels.py`):**
   - `build_p2core_lb` (`0.2`-bit grid `(460+2*i)/10`, `bm=66.0`, `verify_p2core_strict_lb` `max_ratio=1.000000`, `bm_f=bm_g=66.0`, monotone `m>=100`).
   - Across `52` bottom bins and laddered `plan59` rows (`R_0<...<R_m<=124`, EVERY radius `2..124` verified exact by `verify_cells_theta`, bound-test `4.375+13.7/(0.709*sqrt(R))` live-emulated), each rung runs `W_det` + single post-sieve counter cap `alp*W_post_ub` using **ONLY `H5-W` upper moments (`C9+Ah`, `C0+Ah`) — ZERO lower-bound `At` in any Markov cap**, `C_k=W_det+alp*W_post_ub`, `p_k=min(1,max(0.001,(1+0.5*mu_k)^{-1})+1/alp)`, ladder `C_0+sum_{k>=1} p_{k-1} C_k`, fail `p_{m-1}` (**ZERO independence between rungs**).
   - Boole `Phi_tree<=0.589709<=0.60`; Wald `E[runs/log]<=2.437295<=2.50`; `H-ECM`/`H-SEP>=0.60` (`525` targets / `563,461` intervals).
3. **3-Gate Boot (`H-EB0..3G`, `BA=2.0, D2=2.0`):** Schedule-matched 2-stage `((11,40),(9,10))` Abel Bareiss (`<=40.693B<=41B=FIX_LLL`, `swap_back_sr_updates=0`, `part="boot_dp"`), `22,019` norms, DF root `<=2^{58.9246}` B (peak `<=2^{61.9246}` B), Step B `2^{59}` Ir, `p_boot>=8.8518e-15`, `KNAP-3G`; `boot_mini` (`u=-3,5`): `6/6` point `>=0.5`, `5/6` 95%-CI `>=0.5`; `BA=4`->`76.244686`, `4x`-surv->`76.314758`.
4. **Scoped Diagnostics & Live `66/66` `H3`:** `part="diagnostics"` (`5/5` incl. live trim pair `seed=6`). 9-scale `2^{20}..2^{28}` `H3` (`TEXC_REL=2.0e-6`, 86/86 zero-loss, `min_ncols_28=58`, `max_rel_fit_err=0.1427`, `exc_crit=0.025289<0.0300`, `peel_h=0.997865`, `NC27=2.70e-7`); live `verify_live_filtsim_ladder(seed=10)` at exact `(66.0,66.0,exc=0.0300)`: `U18=2.3e-5 > U19=1.1e-5 > cur20=6.915e-6`, `0` errs.

## `DESCBK` Summary (`mu_min>=500.74`, `p0_max<=0.004864`, `two_logs<=75.450929473`, claim `<=76.188562519`)

|Const|Legacy|Curr|Justification (`descbk_constants_ok=True`)|
|---|---:|---:|---|
|`SIEVE_HIT`|20.0|6.39|8x `seg_desc_sieve_hit8` (`41/8+1.26=6.385<=6.39`, `9/9` live)|
|`SCAN`/`ZERO`|0.35/0.125|13/64, 10/256|`desc_scan8_u8`, `desc_zero16`|
|`PAIR_SETUP`|280M|11.8M|Live 5-stage Abel Bareiss (`11.798M<=11.8M`, `p<=2^{59}`)|
|`FIX_LLL`|69B|41B|2-stage `((11,40),(9,10))` Abel Bareiss (`40.693B<=41B`, `boot_dp`)|
|`OMEGA_BITS`|16|20|`tdiv20` strips all `82,025` primes `<=2^{20}`|
