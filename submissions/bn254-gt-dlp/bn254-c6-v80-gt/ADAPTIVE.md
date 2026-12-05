# ADAPTIVE.md: Sound True-`peel_h` Descent (`P_2core` + Pure-Markov Ladders), Gram L-LA & Proved `DESCBK`

## 1. Pure k = 1 Boole + Wald 3-Gate Boot & True-`peel_h` Pure-Markov Bottom Ladders

Pure `k=1` Boole descent (`LB=59.0`, uniform `p0_floor=0.001` unchanged, 260 nodes: 248-row `plan59` + `12` zero-independence pure-Markov `P_2core` bottom ladders across `[(46,48),(48,50),(50,52),(52,54.4),(54.4,57),(57,59)]x{f,g}`, `t_run=2^{112}` u) wrapped in unbounded i.i.d. fresh-`e` 3-gate boot (`MONIC_M1`, `ALPHA=-0.995/-0.946`, 1-rung T2 ECM `SEPARATION=0.60`, `2.0*psurv512_hi`, `boot=[174,87,13,1], ea=[2,1340]`, `x_EA=61.3958`):

1. **Separated Descent Premises (`p_node_abort=p_repeat_loss=p_descent_fail=0`):**
   - **`H5`:** Across reached-child slots, `P(M=0|slot)<=max(0.001,(1+0.5*mu)^{-1})` (unchanged `0.001` floor; tested in §2/`diagnostics`).
   - **`H5-W`:** Expected gated survivors entering cofactorization `<=2.0*psurv512_hi`.
   - **`H5-C` (`legacy_04_eliminated=True`):** `descent_bn254_v6.py:416` sets `G===1.0` unconditionally on `[2^{54.4},2^{59.0}]` and `G=exp(-M(d)(1-peel_h))` with exact `peel_h=0.997327` below `2^{54.4}`. In `model_bn254_v6.py:954-970`, `(1-peel_h)` is the fixed-point probability that all other primes of an incident relation lie in the 2-core; after Stage-3 LA solves the 2-core (`>=2` relations, `1-(1+lam)e^{-lam}`), reverse-peeling singleton back-substitution (`reconstruct`, priced `500*2^{log2_rels}` Ir in `C1` alongside `2*EJ(54.4)`) recovers `log(p) mod r` in `O(1)` whenever `p` has `>=1` such relation (`r_known=1-exp(-M(d)(1-peel_h))`, `G=exp(-M(d)(1-peel_h))`). Live `c6_adaptive.py::verify_h5c_omitted_incidence()` verifies: (a) 6 exhaustive smooth regimes (`obs/pred_g1<=0.9861`), (b) `500` live special-`q` descents after real conjugate prime-ideal peeling (`799->707`, `obs_omit=0.0940`, `3SE<=0.1332<=0.1614=pred_peel<0.2546=pred_g1`), and (c) low-survival cascading NF peeling + back-substitution (`B=5003`, `698->242` rows, `row_survival=0.3467`, `5` rounds, `1-h_emp=0.4937`: `obs_reconstructed=515>=344.59=pred_ge1_exp`, ratio `1.4945`).
2. **Strict Lower-Endpoint `P_2core` & Zero-Independence Pure-Markov Ladders (`exact_levels.py`):**
   - `build_p2core_lb` uses exact `0.2`-bit integer grid (`46.0+0.2*i`, zero `round()` offset), upper-endpoint `r_lo(d_hi)=1-exp(-M(d_hi)(1-peel_h))`, lower-endpoint sum `S_lo=k*46.0+u*0.2`, and boundary guard `S_hi=k*46.0+(u+k)*0.2<=ceil(m)`. Live `verify_p2core_strict_lb` certifies `p2c(m;r=1)<=rho(m/54.4)` (`max_ratio=1.000000`), `rho(m/46)<=p2c_f,p2c_g<=p2c_r1<=rho(m/54.4)` for `m=46..600`, monotone for `m>=100`.
   - Each of the 12 bottom bins `(Q,BN,side)` runs a fixed ladder `((R_0,B_0,alp1_0),...,(R_{m-1},B_{m-1},alp1_{m-1}))` (`R_k<=117`, `B_k in {50.0,52.0,54.4}`). Sieving `FB_known(<=B_k) subset {p<=B_k}` bounds false positives by `A4(Cz,B_k,BB)` and sieve misses by `BH_p2c=num(rho_ub((m-g)/B_k))/(p2c_lb(m)*F_)`. Hard deterministic survivor caps `M_1=min(W,alp1_k*BP_exp)`, `M_2=min(W,10^6*DH_exp)` yield **sample-path deterministic** `C_k^{det}` (zero conditional-work correlation premise) and unconditional Markov+`H5` failure `p_k=min(1,max(0.001,(1+0.5*mu_k)^{-1})+1/alp1_k[M_1<W]+10^{-6}[M_2<W])`. Expected work `C_0^{det}+sum_{k>=1} p_{k-1} C_k^{det}` and failure bound `p_{m-1}` require **ZERO independence between rungs**.
   - Boole gives `Phi_tree=0.730601<=0.75` (`616.50` slots); Wald gives **`E[runs/log]=3.711960<=4.0`**. `H-ECM`/`H-SEP>=0.60` verify `525` targets / `563,461` intervals (`min_iv_ratio=1.005288`).
3. **3-Gate Boot (`H-EB0..3G`, `BA=2.0, D2=2.0`):** Verbatim `11/40->9/10` Bareiss LLL (`<=64.57B<=65B=FIX_LLL`, `part="boot_dp"`), `22,019` norms, Gate-1 `>2^{1340}`, Gate-1.5 `88.9479/1090`, Gate-2 `130.875/620`, ECM `n_A=163.2188`, DF root `<=2^{58.9246}` B (peak `<=2^{61.9246}` B), Step B charged `2^{59}` Ir, `p_boot>=8.8518e-15`, exact `KNAP-3G`; `BA=4` -> `77.486199`, `4x`-surv -> `77.531033`.

## 2. Diagnostics (`part="diagnostics"`, `7/7` PASS) & Gram L-LA (`(64,64), exc=0.075, W=20`)

- `MONIC_M1` mini (`u=5`): `0/100` zeros vs `19.80`, Fano `<=1.50`, H5-W `0.9763<1.00`, `true=1.70>=1.5`. 24 prod special-`q` + 24 boot 12D lattices reduced live (`0` fails). Quadratic analogues `u=13` (`0/224`), `u=2` (`pooled_oe_fail=0.7935<0.85`).
- Zero-skip 9-scale `2^{20}..2^{28}` `H3` ladder (50/50 zero-loss, `min_ncols_28=67`, `max_rel_fit_err=0.1096`, `exc_crit=0.070328<0.075`, `peel_h=0.997327`, caps `8e-6/8e-6/11.20/1.00`, `NC_CAP=5e-7`) feeds unmodified `M` to `M_gram=M_prod^T D_alpha M_prod` (`_seg_mont4_cios=162<=167`, `bw=(384,32)`, `mem_1own<=2^{59.5663}` B).

## 3. Plan Numbers & Proved `DESCBK` (`part='descbk'`)

`260` nodes (`248` `plan59` + `12` ladders, `R<=117`, `p0_floor=0.001`, `legacy_04_eliminated=True`, `peel_h=0.997327`, `KNAP-3G`): `mu_min=504.61`, `p0_max=0.003948`, `Phi_tree=0.730601`, `E[runs/log]=3.711960`, `two_logs<=77.153957854`, claim **`<=77.446546544`**.

|Constant|Typed|Proved|Live Proof|
|---|---:|---:|---|
|`SIEVE_HIT`|20.0|9.51|4x-unrolled 2D-stride `desc_sieve_hit4` (`33/4+1.26=9.51`)|
|`SCAN`/`ZERO`|2.0/0.25|13/64 / 10/256|Live-emulated `desc_scan8_u8`, `desc_zero16`|
|`PAIR_SETUP`|7.7088e7|17,800,000|`univ_pair_setup_p59_ir_int=17,765,596`|
|`IDEAL`|2^{26}|2^{24}|`6*215*45*mul_L(4)=16,602,300<16,777,216`|
|`FIX_LLL`|2^{40}|65,000,000,000|`univ_boot_wc_ir_int=64,568,095,829`|
|`OMEGA_BITS`|16|20|`tdiv20` strips all `82,025` primes `<=2^{20}`|
