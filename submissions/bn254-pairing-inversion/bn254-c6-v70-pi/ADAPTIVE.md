# ADAPTIVE.md: k=1 Boole+Wald 2-Stage `48D O_48` Boot (`rouche_cert`, `mu_min>=2000`), Lossless `BOUND_CELL=2.0`, Zero-`w_mid` `H3` & `DESCBK` 6/6

## 1. k=1 Boole+Wald Fresh-`e` 2-Stage `48D O_48` Boot (`pure_k1_boole_wald_iid_dp_boot`)

64-node Bottom-Up DP DAG on `cells[2..117]` (62-row asym `(f,g)` `plan59` + 2 `[54.4,59.0]` bottom nodes, `R_bot=74, LB=59.0, p0_floor=0.001, BOUND_CELL=2.0` via 100% lossless `_desc_bound_q2_convex_fill64` [zero `<100%` `BOUND_KEEP`], `b_main=63.50, jc=54.4, t_run=2^{112}` u), `MONIC_M1` (`ALPHA_F=-0.995, ALPHA_G=-0.946, ALPHA_F_BOOT=3.05`), 1-rung T2 Suyama-12 ECM (`TORSION=12, ECM_T2_PAD=0.05, SEPARATION=0.60, W<=B1, MR_ROUNDS=110`), `D2=2.0, mesh=512, SURV_DM=10.0, BOOT_KM=60, b_mid=127.75, tau2=640.0`, `boot=[169,74,12,1], ea=[3,1080]` (`x_EA=62.4375, n_A=143.792, n_B=169.0`), non-overlapping `[30.0,54.4) U [54.4,59.0)` boot/bottom partition (`BP(544)` + `_Eb` on `f`-side; Step-B `Aw=2^{59}` once/win):

1. **Zero-Retry `k=1` DAG (`p_node_abort=p_repeat_loss=p_descent_fail=0`):** Single scan, gates, `tdiv20` + `strip_price`, first usable rel (`M=0` restarts fresh `e`).
   - **H5 (Declared Exploratory-v1 Premise & Transfer Mechanism):** `P(M=0|slot)<=max(0.001,(1+0.5*mu)^{-1})` at **`mu_min>=2001.05>=2000, p0_max<=0.0010`** (`bot_mu=2338.23/2135.79, bot_p0=0.001/0.001`) -> **`Phi_tree<=0.434460<=0.44<<0.60`**, **`E[runs/log]<=1.768219<=1.77`**.
     *Why dispersion persists across reached production slots:* (i) Every reached degree-1 prime ideal `q>2^{63.5}` induces a 12D special-`q` lattice with uniform Minkowski/Hermite reduced basis geometry (`24/24` prod lattices Bareiss `9/10`-reduced give `min>=2.27x, med>=5.50x` headroom over modeled `mu`). (ii) Small-prime local splitting mod `{2,3,5,7,19}` (governing `alpha(F),alpha(G)`) is fixed by `(h,f,g)` and independent of large `q>2^{63.5}`. (iii) Parent relations select child ideals via smooth cofactor factorization rather than bad-`alpha` conditioning, keeping child slots unbiased vs random degree-1 ideals (live `MONIC_M1` unplanted `k=1` `0/18` zeros vs `3.21`; `100` matched-`q` `0/100` vs `19.80`, `f_d1/ctrl=0.9380, g_d1/ctrl=1.0316`, Fano `<=1.318<=1.50`; `0/224` quad-tower). (iv) `mu_min>=2000` at all 64 nodes + 2-stage post-ECM knapsack caps `Phi_tree<=0.434460` under the conservative NB-1 envelope.
   - **H5-W & H-ECM/H-SEP (`>=0.60`):** `2.0*psurv512_hi` at `QBINS_LO`; `curves=ceil(log(0.001)/log(1-0.60*p_1))` (`232` targets).
2. **Wald `48D O_48 subset O_{K_f}` Boot (`boot_dp.py`, `boot_mini.py`, `BA=2.0, D2=2.0`):** Fresh `e`, pure-int hard-capped 3-stage `48D L^2` (`l2_int_48d`, `prec=96`, caps `(40000,320000,85000)`, limbs `[8,12,12,8,6]`, `8/8` guards, `0/256` hits, `wc_ir=162,597,555,778<=165e9=FIX_LLL`; `boot_dp_fix_ir=174,948,889,152` Ir billed), `det=p^6`, certified full-rank order `O_48 subset O_{K_f}` (`[O_48:Z[y,x]/(h,f)]=2^{12} 3^{35}`, `disc(O_48)=2^{144} 3^{36} 19^{16}`, `lcm_den=18`).
   - **Exact `Fraction` Rouché + Bareiss Sylvester (`verify_l2_48d_wc_bound`, zero fp trust):** `6` disjoint `D(y_m,2^{-43})` (`rouche_h_ok=True`) & `48` disjoint `D(x_{m,l},2^{-34})` (`rouche_f_ok=True`); `48/48` minors of `1020*G48-T2_m-1660*I` strictly positive (`sylvester_48_exact_ok=True, min_piv>=85.42`); AM-GM proves `quad_norm_int(v)<2^{84} => |N_{K_f}|<2^{1691}<<2^{1770}=crt_half` (`+79` b). Keeps `2 nmid N`, `BAD3`-free, sqfree `[5,2^{16}]`, distinct `|N_f|` (`95.137/144, K_min=77`), stripped `<=2^{62.4375}` (DF `<=2^{59.9663}` B, peak `<=2^{62.9663}` B, Step B `<=2^{57.935}` charged `2^{59}` Ir).
   - **H-EB0 (`D2=2.0`):** Gate-1 `2.0*psurv512_hi(m-10,x_EA,1080)` (`surv_per_lat=1.9465e-6`, `smallprime_factor<=0.9083`, nl `0.8753+-0.0062`, `+3SE<=0.8940<=1.7869=surv_margin/2, <=2.0`). Full Stage-2 ECM (`Ay2=BF(127.75,143.792,640)`) is charged on **100% of Gate-1 survivors** (`At2(m)===At(m)`, `boot_2gate_mono=True`, **zero extra survivor heuristic**), followed by deterministic post-ECM cofactor cap `<=640` bits at `b_mid=127.75`. Live `boot_evidence`: `u=-3` `48/58.96=0.8141`, `u=5` `23/30.64=0.7506`, pooled `71/89.60=0.7924<=2.0`.
   - **H-EB1 (`BA=2.0`):** `E[usable]>=(1/2)E[sum ea_mass0(m)]` at `ALPHA_F_BOOT=3.05` (`alpha_emp+3se=1.9717<=3.05`). `256`-lat `F-3SE>=1.0065`, nl `-3SE>=1.0098`; exhaustive `boot_mini` (`0` errs): `u=-3` `1.1575` (`CI95>=0.7692`), `u=5` `0.8714` (`CI95>=0.5431>=0.50`); live `boot_evidence`: pooled `20/32.71=0.6114>=0.50` (`bad_hi_16=0/20`); `which="b"` `alpha_med=0.9485, moment_008_ratio=0.88`.
   - **H-EB2/3:** `28/1,151,393` pairs (`boot_dp_pair_loss<=6.8386e-5<0.001`); `3-SE` MC means.

## 2. Diagnostics (`part="diagnostics"`, `6/6` PASS) & `H3` (`W=36`, Zero Schur)

- **`MONIC_M1` `u=5`:** Live `k=1` `0/18` zeros (`3.21`), `100` matched-`q` `0/100` (`19.80`, Fano `<=1.318`, `surv_d1/ctrl=0.9763<1.0`); `24` sq + `24` boot 12D Bareiss `9/10` (`min>=2.27x, med>=5.50x`); quad-tower `0/224` (`pooled_oe_fail=0.7935<0.85`).
- **Zero-`w_mid` Surplus-Trimmed `H3` (`LLA_ON=False`, zero Schur):** DZ `exc=0.120>0.078598, surplus_u=0.0001282>10*TEXC_REL`; `TEXC_REL=6.0e-6`, `W=36, W_ROW=36.5, AE=24`; synthetic-incidence `verify_live_filtsim_z6` (`w_mid===0.0`, 9 scales `2^{20}..2^{28}`, `42/42` zero-loss, `min_ncols_28=289>=200`, `u=28` `N_sw/U=7.204e-6<8.40e-6, N_l/U=6.578e-6<7.70e-6, ncols/U=1.20e-6<1.40e-6, k5_exp=7.4503, max 7.5815<8.20, tab_r_max=0.6308<1.0`), wheel col bound `4.5523e-8<=4.555e-8`, small-prime row-weight `<=3.3`/side.

## 3. Plan, Exact 2-Stage Knapsack & `DESCBK` 6/6 + Lossless `BOUND_CELL=2.0`

`64`-node `plan59` (`R_bot=74, BA=2.0, D2=2.0, BOUND_CELL=2.0`, `two_logs<=75.971022894`): `mu_min>=2001.05>=2000, p0_max<=0.0010, Phi_tree<=0.434460<=0.44, E[runs/log]<=1.768219<=1.77, boot_prob=4.1616e-15`. `boot_gate_knapsack_2g` (brute-force verified in `fd_bounds.py`): `w_dag_one<=3.2366e26` (`wc<=6.0123e26`), `phi_dag_one<=0.434460` (`wc<=0.879027`), `c_det_one<=434.46` (`bbw=4.2194e24, bbp=0.009321, bbc=9.321`) -> `two_logs<=75.971022894` (`two_dag<=75.599186, two_boot_exp<=73.833071`), claim `77.883799539`.

|Constant|Typed|Now|Proved Value (`descbk` / `v70_la_and_bound_kernels`)|
|---|---:|---:|---|
|`SIEVE_HIT`|20.0|5.47|`desc_sieve_hit` (4) + `C_LAT_APPLY` (1.257) + flush (0.21) = `5.467<=5.47` Ir|
|`SCAN`/`ZERO`|2.0/0.25|22/64 / 18/256|`desc_scan8_u8` (`0.34375`) / `desc_zero16` (`0.0703125`)|
|`IDEAL`|2^{26}|2^{24}|Worst-case ideal conv `16,602,300<=2^{24}` Ir|
|`PAIR_SETUP`|7.7088e7|24,237,444|`univ_pair_setup_p59_ir_int` (`3/4` Bareiss, `p<2^{59}`)|
|`FIX_LLL`|2^{40}|165e9|`univ_boot_wc_ir_int=162,597,555,778` (pure-int `48D O_48` `L^2`)|
|`OMEGA_BITS`|16|20|`tdiv20` (`82,025` primes) -> `<=nb//20` factors (`232` targets)|
|`BOUND_CELL`|24.0|2.0|100% lossless `_desc_bound_q2_convex_fill64` (`0.3438` Ir/cell + int endpoints `<=2.0`; uncond. `_desc_bound_q2_bitmask64` `4.0547`)|

All 6 `DESCBK` switches active (`descbk_constants_ok=True`) & lossless `BOUND_CELL=2.0` live-emulated (`v70_la_and_bound_kernels_ok=True`).
