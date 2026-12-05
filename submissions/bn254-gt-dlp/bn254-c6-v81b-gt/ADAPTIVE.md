# ADAPTIVE.md: 100% True-`peel_h` Descent, Single-Counter Zero-Indep Markov Ladders, Gram L-LA & `DESCBK`

## 1. Pure k = 1 Boole + Wald 3-Gate Boot & True-`peel_h` Single-Counter Markov Ladders

Pure `k=1` Boole descent (`LB=59.0`, uniform `p0_floor=0.001`, `260` nodes: `248`-row `plan59` with `J_row in {54.4,57.0,59.0}` on `i=j=0` + `12` `P_2core` bottom bins `[(46,48)..(57,59)]x{f,g}`, `t_run=2^{112}` u) wrapped in unbounded i.i.d. fresh-`e` 3-gate boot (`MONIC_M1`, `ALPHA=-0.995/-0.946`, 1-rung T2 ECM `SEPARATION=0.60`, `2.0*psurv512_hi`, `boot=[174,87,13,1], ea=[2,1340]`, `x_EA=61.3958`):

1. **Separated Descent Premises (`p_node_abort=p_repeat_loss=p_descent_fail=0`):**
   - **`H5`:** `P(M=0|slot)<=max(0.001,(1+0.5*mu)^{-1})` (uniform `0.001` floor; tested in §2/`diagnostics`).
   - **`H5-W`:** Expected gated survivors entering cofactorization `<=2.0*psurv512_hi`.
   - **`H5-C` (`legacy_04_eliminated=True`):** `G===1.0` unconditionally on `[2^{54.4},2^{59.0}]` and exact `G=exp(-M(d)(1-peel_h))` with **`peel_h=0.997865`** below `2^{54.4}` (`peel_h_used==la.peel.h` asserted live; reverse-peeling back-substitution `reconstruct` explicitly charged `500*2^{log2_rels}` Ir in `C1` and `misc`). Live `verify_h5c_omitted_incidence()` verifies 6 exhaustive smooth regimes (`<=0.9861`) and `500` live special-`q` descents (`799->707`).
2. **Strict Lower-Endpoint `P_2core` & Single-Counter Upper-Moment Zero-Independence Ladders (`exact_levels.py`):**
   - `build_p2core_lb` uses exact `0.2`-bit grid on `[46.0,B_s)`, upper-endpoint `r_lo(d_hi)`, lower-endpoint `S_lo`, boundary guard `S_hi<=ceil(m)` (`verify_p2core_strict_lb` `max_ratio=1.000000`, monotone for `m>=100`).
   - Across all `12` bottom bins and `198` laddered `plan59` rows (strictly increasing radii `R_0<...<R_m<=117`, all verified exact by `verify_cells_theta`), each rung runs deterministic sieve/setup `W_det` plus a **single live post-sieve instruction counter cap `alp*W_post_ub`** where `W_post_ub=BW*DE+DM*DG` uses **ONLY `H5-W` upper-moment expectations (`C9+Ah`, `C0+Ah` with upper-endpoint `Cq`/`EL_fn`) — ZERO lower-bound `At` in any Markov cap**. Deterministic rung work `C_k=W_det+alp*W_post_ub`, failure `p_k=min(1,max(0.001,(1+0.5*mu_k)^{-1})+1/alp)`. Ladder work `C_0+sum_{k>=1} p_{k-1} C_k` and failure `p_{m-1}` require **ZERO independence between rungs**.
   - Boole gives `Phi_tree=0.531234<=0.60` (`443.93` slots); Wald gives **`E[runs/log]=2.133258<=2.50`**. `H-ECM`/`H-SEP>=0.60` verify `525` targets / `563,461` intervals.
3. **3-Gate Boot (`H-EB0..3G`, `BA=2.0, D2=2.0`):** Exact multi-stage Bareiss LLL (`<=61.60B<=62B=FIX_LLL`, `part="boot_dp"`), `22,019` norms, DF root `<=2^{58.9247}` B (peak `<=2^{61.9247}` B), Step B `2^{59}` Ir, `p_boot>=8.8518e-15`, exact `KNAP-3G`; `boot_mini` (`u=-3,5`): `6/6` point `>=0.5`, `5/6` 95%-CI `>=0.5`; `BA=4`->`76.209518`, `4x`-surv->`76.272017`.

## 2. Diagnostics (`part="diagnostics"`, `7/7` PASS) & Gram L-LA (`(66,66), exc=0.0300, W=14`)

- `MONIC_M1` mini (`u=5`), 24 prod special-`q` + 24 boot 12D lattices reduced live (`0` fails), quadratic analogues `u=13,2` all PASS.
- Zero-skip 9-scale `2^{20}..2^{28}` `H3` ladder (86/86 zero-loss, `min_ncols_28=58`, `max_rel_fit_err=0.1427`, `exc_crit=0.025289<0.0300`, `peel_h=0.997865`, caps `2.6e-6/2.6e-6/11.20/1.00`, `NC27=2.7e-7`) feeds unmodified `M` to `M_gram=M_prod^T D_alpha M_prod` (`_seg_mont4_cios=162<=167`, `bw=(512,24)`, `mem_1own<=2^{59.5987}` B).

## 3. Plan Numbers & Proved `DESCBK` (`part='descbk'`)

`260` nodes (`248` `plan59` + `12` ladders, `R<=117`, `p0_floor=0.001`, `legacy_04_eliminated=True`, `peel_h=0.997865`, `KNAP-3G`): `mu_min>=500.51`, `p0_max=0.004892`, `Phi_tree=0.531234`, `E[runs/log]=2.133258`, `two_logs<=75.048763966`, claim **`<=76.154489667`**.

|Constant|Typed|Proved|Live Proof|
|---|---:|---:|---|
|`SIEVE_HIT`|20.0|6.39|8x in-place `seg_desc_sieve_hit8` (`41/8+1.26=6.385<=6.39`, `9/9` live)|
|`SCAN`/`ZERO`|2.0/0.25|13/64 / 10/256|Live-emulated `desc_scan8_u8`, `desc_zero16`|
|`PAIR_SETUP`|7.7088e7|17,800,000|`univ_pair_setup_p59_ir_int=17,778,607`|
|`IDEAL`|2^{26}|2^{24}|`6*215*45*mul_L(4)=16,602,300<16,777,216`|
|`FIX_LLL`|2^{40}|62,000,000,000|`univ_boot_wc_ir_int=61,600,441,317`|
|`OMEGA_BITS`|16|20|`tdiv20` strips all `82,025` primes `<=2^{20}`|
