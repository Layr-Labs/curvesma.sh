# ADAPTIVE.md: k=1 Boole+Wald Single-Gate `48D O_48` Boot (`rouche_cert`, `mu_min>=2000, p0_max<=0.0010`), Exact `BP(544)`, Zero-`w_mid` `H3` & `DESCBK` 6/6

## 1. k=1 Boole+Wald Fresh-`e` Single-Gate `48D O_48` Boot (`pure_k1_boole_wald_iid_dp_boot`)

64-node Bottom-Up DP DAG on `cells[2..117]` (62-row asym `(f,g)` `plan59` + 2 `[54.4,59.0]` bottom nodes, `R_bot=74, LB=59.0, p0_floor=0.001, BOUND_CELL=24.0, b_main=63.50, jc=54.4, t_run=2^{112}` u), Wald retries on `MONIC_M1` (`ALPHA_F=-0.995, ALPHA_G=-0.946, ALPHA_F_BOOT=3.05`), 1-rung T2 Suyama-12 ECM (`TORSION=12, ECM_T2_PAD=0.05, SEPARATION=0.60, W<=B1, MR_ROUNDS=110`), single-gate `2.0*psurv512_hi` (`D2=2.0, mesh=512, SURV_DM=10.0`), `boot=[169,74,12,1], ea=[3,1080]` (`x_EA=62.4375, n_A=143.792, n_B=169.0`), non-overlapping `[30.0,54.4) U [54.4,59.0)` boot/bottom partition (`BP(m)` on `[30.0,54.4)` + `_Eb=C5(ceil(4*AU/J),DO,0,544,590)` on `f`-side; Step-B `Aw=2^{59}` once/win):

1. **Zero-Retry `k=1` DAG (`p_node_abort=p_repeat_loss=p_descent_fail=0`):** Single scan, gates, `tdiv20` + `strip_price`, first usable rel (`M=0` restarts fresh `e`).
   - **H5 (Declared Exploratory-v1 Conditional Premise):** `P(M=0|slot)<=max(0.001,(1+0.5*mu)^{-1})` at **`mu_min>=2001.05>=2000, p0_max<=0.0010`** (`bot_mu=2338.23/2135.79, bot_p0=0.001/0.001`) -> Boole `Phi_tree<=0.516197<=0.52<=0.60`; §2 checks: live `MONIC_M1` adaptive `0/18` zeros (`3.21`), `0/100` matched-`q` (Fano `<=1.318`), `0/224` quad-tower.
   - **H5-W & H-ECM/H-SEP (`>=0.60`):** `2.0*psurv512_hi` at `QBINS_LO`; `curves=ceil(log(0.001)/log(1-0.60*p_1))` (`232` targets).
2. **Wald `48D O_48 subset O_{K_f}` Single-Gate Boot (`boot_dp.py`, `boot_mini.py`, `BA=2.0, D2=2.0`):** Fresh `e`, **pure-integer** hard-capped 3-stage `48D L^2` (`l2_int_48d`, `prec=96`, `1/2->3/4->99/100`, caps `(40000,320000,85000)`, limbs `[8,12,12,8,6]`, `8/8` guards, `0/256` hits, `wc_ir=162,597,555,778<=165e9=FIX_LLL`; `boot_dp_fix_ir=174,948,889,152` Ir billed), `det=p^6`, **certified full-rank integral order `O_48 subset O_{K_f}`** (`[O_48:Z[y,x]/(h,f)]=2^{12} 3^{35}`, `1,176` ring products, `disc(O_48)=2^{144} 3^{36} 19^{16}`, `lcm_den=18`).
   - **Exact `Fraction` Rouché 48-Disk + Bareiss Sylvester Norm/CRT Proof (`verify_l2_48d_wc_bound`, zero fp trust):** Aberth proposes `2^{-50}` centers; exact `Fraction` Rouché certifies 6 disjoint `D(y_m, 2^{-43})` (`rouche_h_ok=True`) and 48 disjoint `D(x_{m,l}, 2^{-34})` (`rouche_f_ok=True`), bounding `||256*T_2-T2_m/1000||_2<=1.6357` (`t2_max_err<=0.494`). Exact Bareiss Sylvester proves `48/48` minors of `1020*G48-T2_m-1660*I` strictly positive (`sylvester_48_exact_ok=True, min_piv>=85.42>0`), and AM-GM proves `quad_norm_int(v)<2^{84} => |N_{K_f}(alpha)|<2^{1691}<<2^{1770}=crt_half` (`+79` b headroom). Keeps `2 nmid N`, `BAD3`-free, sqfree `[5,2^{16}]`, distinct `|N_f|` (`95.137/144, K_min=77`), stripped `<=2^{62.4375}` (DF `<=2^{59.9663}` B, peak `<=2^{62.9663}` B, Step B `<=2^{57.935}` charged `2^{59}` Ir).
   - **H-EB0 (`D2=2.0`):** Single-gate `2.0*psurv512_hi(m-10)` (`surv_per_lat=1.9465e-6`, `smallprime_factor<=0.9083`, nl `0.8753+-0.0062`, `+3 SE<=0.8940<=1.7869=surv_margin/2, <=2.0`, `surv_margin>=3.5738`). Live `boot_evidence` (`which="a"`): `u=-3` `48/58.96=0.8141`, `u=5` `23/30.64=0.7506`, pooled `71/89.60=0.7924<=2.0`. `4x` raw surv `->claim<=2^{78.117441}`.
   - **H-EB1 (`BA=2.0`):** `E[usable]>=(1/2)E[sum ea_mass0(m)]` at `ALPHA_F_BOOT=3.05` (`alpha_emp+3se=1.9717<=3.05`). `256`-lat `F=1.032980+-0.008808` (`-3 SE>=1.0065`), nl `1.0332+-0.0077` (`-3 SE>=1.0100`); exhaustive `boot_mini` (`0` errs): `u=-3` `35/30.24=1.1575` (`CI95 [0.7692,1.6098]`), `u=5` `27/30.98=0.8714` (`CI95 [0.5431,1.2679]`, all `>=0.5431>=0.50`); live `boot_evidence` (`which="a"`): `u=-3` `13/22.50=0.5778`, `u=5` `7/10.21=0.6857`, pooled `20/32.71=0.6114>=0.50` (`bad_hi_16=0/20`); `which="b"` `alpha_med=0.9485, moment_008_ratio=0.88`. `BA=4.0->claim<=2^{78.102655}`.
   - **H-EB2/3:** `28/1,151,393` pairs (`boot_dp_pair_loss<=6.8386e-5<0.001`); `3-SE` MC means.

## 2. Scoped Multi-Regime Diagnostics (`part="diagnostics"`, `6/6` PASS)

1. **`MONIC_M1` `u=5` (`p=27631, r=27481`):** Live unplanted `k=1` (`10` roots -> `18` slots, `0/18` zeros vs `3.21`, `f`: `13` `1.1440x` ctrl; `g`: `5` `1.2658x` ctrl) + `100` matched-$q$ (`0/100` zeros vs `19.80`, `f_d1/ctrl=0.9380`, `g_d1/ctrl=1.0316`, `fano=1.318<=1.50`, `surv_d1/ctrl=0.9763<1.0`).
2. **24 Special-$q$ + 24 Boot 12D Lattices:** Bareiss `9/10` (`3,456` gated, `0` fails), `cf/cg` below `QBINS` (`>=1.03`), headroom `min>=2.27x, med>=5.50x`.
3. **Quadratic-Tower Analogues (`u=13, 2`, NOT `MONIC_M1`):** `0/224` zeros (`obs/env=0.1961`); `pooled_oe_fail=0.7935<0.85`.

## 3. Zero-`w_mid` Surplus-Trimmed `H3` Ladder (`W=36`, No Post-Merge `L-LA`, Zero Schur)

Stage-3 (priced `2^{u+30.4}` Ir in `misc`) runs exact singleton purge (DZ `exc=0.120>0.078598, surplus_u=0.0001282>10*TEXC_REL`), pre-merge heaviest-row surplus-trim (`TEXC_REL=6.0e-6` + re-purge), and `_dc`-guarded merge (`W=36, W_ROW=36.5, AE=24`). Disclosed exploratory-v1 heuristic `H3` (caps on `R, D, K5`) is supported by synthetic-incidence simulator `verify_live_filtsim_z6` (`w_mid===0.0`, zero residual scalar weight, zero col exclusions; `p<=2^{Av}` modeled by `CR=ceil(pi(2^{Av})/6)` splitting-prime `tau`-orbit reps at `min(1,6*kappa/p)`, `(2^{Av},2^B]` sampled from Mertens/Dickman), genuine miniature filter check, elementary small-prime row-weight ceiling (`sum_{p<=2^{28.575}} 1/p<=3.3`/side carried in `avgw<=28.42<=36.5=W_ROW` & `k5<=7.581<=8.20=K5_CAP`), and exact wheel+degree col bound `ideals_ub/U'=4.5523e-8<=4.555e-8=SMALL_PRIME_UB` (`X=400000000, X^8>=2^{228}`). No post-merge `L-LA` (`LLA_ON=False`) & zero Schur: `R<=8.40e-6 U'`, `N_cols<=1.44555e-6 U'` (`D=N_cols+5`) enter `G=D_R A^T D_L A` directly.
- **9-Scale `2^{20}..2^{28}` Ladder:** `42/42` zero-loss, strictly monotone on `N_sw/U, N_l/U, ncols/U` (`min_ncols_27=169>=100, min_ncols_28=289>=200`); `u=28` `N_sw/U=7.204e-6 < 8.40e-6`, `N_l/U=6.578e-6 < 7.70e-6`, `ncols/U=1.20e-6 < 1.40e-6`, `k5_exp=7.4503` (`max 7.5815 < 8.20`), `tab_r_max=0.6308 < 1.00`.

## 4. Plan & `KNAP-1G`

`64`-node DP `plan59` (`R_bot=74, BA=2.0, D2=2.0`, `two_logs<=76.927430626`): `boot=[169,74,12,1], ea=[3,1080], x_EA=62.4375, mu_min>=2001.05>=2000, p0_max<=0.0010, Phi_tree<=0.516197<=0.52, E[runs/log]<=2.066954<=2.07, boot_prob=4.8652e-15, boot_root_bytes<=2^{62.9663}` B. `boot_gate_knapsack`: `w_dag_one<=5.9327e26` (`wc<=9.7990e26`), `phi_dag_one<=0.516197` (`wc<=0.879027`), `c_det_one<=516.20` (`bbw=7.9964e24, bbp=0.009321, bbc=9.321`) -> `two_logs<=76.927430626` (`two_dag<=76.698613, two_boot_exp<=74.158044`), claim `78.065675448`.

## 5. `DESCBK`: Six Proved Descent Constant Groups (`part="descbk"`)

|Constant|Typed|Now|Proved Value (`descbk`)|
|---|---:|---:|---|
|`SIEVE_HIT`|20.0 Ir|5.6 Ir|4-op `EMIT8` `desc_sieve_hit` (4) + `C_LAT_APPLY` (1.257) + flush (0.21) -> `5.467<=5.6` Ir|
|`SCAN`/`ZERO`|2.0/0.25|22/64 / 18/256|`desc_scan8_u8` (`0.34375`) / `desc_zero16` (`0.0703125`)|
|`IDEAL`|2^{26}|2^{24}|Worst-case ideal conv `16,602,300<=2^{24}` Ir|
|`PAIR_SETUP`|7.7088e7|24,237,444|`univ_pair_setup_p59_ir_int` (`3/4` Bareiss, `p<2^{59}`, `<=2^{24.54}`)|
|`FIX_LLL`|2^{40}|165,000,000,000|`univ_boot_wc_ir_int=162,597,555,778` (pure-int `48D O_48` `L^2`, `<=2^{37.25}`)|
|`OMEGA_BITS`|16|20|`tdiv20` (`82,025` primes) -> `<=nb//20` factors (`232` targets)|

All 6 switches active (`descbk_constants_ok=True`).
