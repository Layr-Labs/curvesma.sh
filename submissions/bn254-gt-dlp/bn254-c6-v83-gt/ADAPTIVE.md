# ADAPTIVE.md: 100% True-`peel_h` & `B=66` Incidence Descent, Computed-Branch `q2`, 26-Bin Ladders (`R<=124`) & Schedule-Matched `DESCBK`

## 1. Pure k = 1 Boole + Wald 3-Gate Boot & 26-Bin True-`peel_h` Single-Counter Markov Ladders

Pure `k=1` Boole descent (`LB=59.0`, uniform `p0_floor=0.001`, `300` nodes: `248`-row `plan59` with `J_row in {50.0,51.0,52.0,53.0,54.4,56.0,57.5,59.0}` on `i=j=0` + `52` `0.5`-bit `P_2core` bottom bins on `[46.0,59.0]x{f,g}`, `t_run=2^{112}` u) wrapped in unbounded i.i.d. fresh-`e` 3-gate boot (`MONIC_M1`, `ALPHA=-0.995/-0.946`, 1-rung T2 ECM `SEPARATION=0.60`, `2.0*psurv512_hi`, `boot=[174,87,13,1], ea=[2,1340]`, `x_EA=61.3958`):

1. **Separated Descent Premises (`p_node_abort=p_repeat_loss=p_descent_fail=0`):**
   - **`H5`:** `P(M=0|slot)<=max(0.001,(1+0.5*mu)^{-1})` (uniform `0.001` floor; tested in §2/`diagnostics`).
   - **`H5-W`:** Expected gated survivors entering cofactorization `<=2.0*psurv512_hi`.
   - **`H5-C` (`legacy_04_eliminated=True`, `h5c_incidence_matches_main_fb_ok=True`):** `G===1.0` unconditionally on `[2^{54.4},2^{59.0}]` and exact `G=exp(-M(d)(1-peel_h))` with **`peel_h=0.997865`** below `2^{54.4}` (`peel_h_used==la.peel.h` asserted live), where `M(d)=6*2^{log2_rels-d}*rho((n_main-d)/66)/rho(n_main/66)` uses the exact main collection smoothness bounds `lf=lg=66.0` identically to `DZ` in both `evaluate_descent` and `build_p2core_lb` (reverse-peeling back-substitution `reconstruct` explicitly charged `500*2^{log2_rels}` Ir in `C1` and `misc`). Live `verify_h5c_omitted_incidence()` verifies 6 exhaustive smooth regimes (`<=0.9861`) and `500` live special-`q` descents (`799->707`).
2. **Strict Lower-Endpoint `P_2core` & Single-Counter Upper-Moment Zero-Independence Ladders (`exact_levels.py`):**
   - `build_p2core_lb` uses exact `0.2`-bit grid `(460+2*i)/10` on `[46.0,B_s)` with exact `bm=66.0` incidence, upper-endpoint `r_lo(d_hi)`, lower-endpoint `S_lo`, boundary guard `S_hi<=ceil(m)` (`verify_p2core_strict_lb` `max_ratio=1.000000`, `bm_f=bm_g=66.0`, monotone for `m>=100`).
   - Across all `52` bottom bins and laddered `plan59` rows (strictly increasing radii `R_0<...<R_m<=124`, EVERY radius `2..124` verified exact by `verify_cells_theta`, bound-test `4.375+13.7/(0.709*sqrt(R))` live-emulated in `fd_bounds.py`), each rung runs deterministic sieve/setup `W_det` plus a **single live post-sieve instruction counter cap `alp*W_post_ub`** using **ONLY `H5-W` upper-moment expectations (`C9+Ah`, `C0+Ah` via upper-endpoint `Cq`/`EL_fn`) — ZERO lower-bound `At` in any Markov cap**. Deterministic rung work `C_k=W_det+alp*W_post_ub`, failure `p_k=min(1,max(0.001,(1+0.5*mu_k)^{-1})+1/alp)`. Ladder work `C_0+sum_{k>=1} p_{k-1} C_k` and failure `p_{m-1}` require **ZERO independence between rungs**.
   - Boole gives `Phi_tree<=0.589709<=0.60`; Wald gives **`E[runs/log]<=2.437295<=2.50`**. `H-ECM`/`H-SEP>=0.60` verify `525` targets / `563,461` intervals.
3. **3-Gate Boot (`H-EB0..3G`, `BA=2.0, D2=2.0`):** Exact schedule-matched 2-stage `((11,40),(9,10))` Abel Bareiss LLL (`<=40.693B<=41B=FIX_LLL`, `swap_back_sr_updates=0`, `part="boot_dp"`), `22,019` norms, DF root `<=2^{58.9246}` B (peak `<=2^{61.9246}` B), Step B `2^{59}` Ir, `p_boot>=8.8518e-15`, exact `KNAP-3G`; `boot_mini` (`u=-3,5`): `6/6` point `>=0.5`, `5/6` 95%-CI `>=0.5`; `BA=4`->`76.244686`, `4x`-surv->`76.314758`.

## 2. Scoped `H5` Diagnostics & Live `66/66` Filtering Ladder (`H3`)

- `part="diagnostics"` (`5/5`): 24 special-`q` + 24 boot 12D lattices, deg-8 dispersion (`<=0.02`), `c6_adaptive` H5 (`P_emp<=P_H5`), depth-2 PGF & `H-EA`, live trim pairs.
- Zero-skip 9-scale `2^{20}..2^{28}` `H3` ladder (`TEXC_REL=2.0e-6`, 86/86 zero-loss, `min_ncols_28=58`, `max_rel_fit_err=0.1427`, `exc_crit=0.025289<0.0300`, `peel_h=0.997865`, caps `2.6e-6/2.6e-6/11.20/1.00`, `NC27=2.70e-7`). Live `verify_live_filtsim_ladder(seed=10)` runs at exact production `(66.0,66.0,exc=0.0300)`: `U18=2.3e-5 > U19=1.1e-5 > cur20=6.915e-6`, `merges=2`, `0` kernel/backsub/col errors.

## 3. Exact Ledger Summary & `DESCBK` Table

`300` nodes (`248` `plan59` + `52` ladders, `R<=124`, `p0_floor=0.001`, `legacy_04_eliminated=True`, `h5c_incidence_matches_main_fb_ok=True`, `peel_h=0.997865`, `KNAP-3G`): `mu_min>=500.74`, `p0_max<=0.004864`, `Phi_tree<=0.589709`, `E[runs/log]<=2.437295`, `two_logs<=75.450929473`, claim **`<=76.188562519`**.

|Constant|Legacy|Current|Justification (`descbk_constants_ok=True`)|
|---|---:|---:|---|
|`SIEVE_HIT`|20.0|6.39|8x in-place `seg_desc_sieve_hit8` (`41/8+1.26=6.385<=6.39`, `9/9` live)|
|`SCAN`|0.35|13/64|`desc_scan8_u8` (`13` insns / `64` cells)|
|`ZERO`|0.125|10/256|`desc_zero16` (`10` insns / `256` cells)|
|`PAIR_SETUP`|280M|11.8M|Live-verified 5-stage Abel Bareiss LLL (`11.798M<=11.8M`, `p<=2^{59}`)|
|`FIX_LLL`|69B|41B|Exact 2-stage `((11,40),(9,10))` Abel Bareiss LLL (`40.693B<=41B`, `part="boot_dp"`)|
|`OMEGA_BITS`|16|20|`tdiv20` strips all `82,025` primes `<=2^{20}`|
