# ADAPTIVE.md: k=1 Boole+Wald 12D-2G Baked-Cushion Boot (`BA=8, D2=4, 2x p0`), Exact `BP(544)`, L-LA (`exc=0.120`) & `DESCBK` 6/6

## 1. k=1 Boole+Wald Fresh-`e` 12D-2G Baked-Cushion Boot (`pure_k1_boole_wald_iid_dp_boot`)

64-node Bottom-Up Lagrangian DP DAG on `cells[2..117]` (62-row asym `(f,g)` `plan59` + 2 `[54.4,59.0]` bottom nodes, `R_bot=84, LB=59.0, p0_floor=0.0004, BOUND_CELL=24.0, b_main=63.50, jc=54.4, t_run=2^{112}` u), Wald retries on `MONIC_M1` (`ALPHA_F=-0.995, ALPHA_G=-0.946`), 1-rung T2 Suyama-12 ECM (`TORSION=12, ECM_T2_PAD=0.05, SEPARATION=0.60, W<=B1, MR_ROUNDS=110`), 2-gate `4.0*psurv512_hi` (`D2=4.0, mesh=512, SURV_DM=10.0`), `boot=[185,80,12,1], ea=[3,1265]` (`x_EA=62.9375, n_A=164.0, n_B=185.0, b_mid=132.5, tau2=800.0`), exact non-overlapping `[30.0,54.4) U [54.4,59.0)` boot/bottom-node partition (`BP(m)` integrates `[30.0,54.4)` while `_Eb=C5(ceil(4*AU/J),DP,b3_skip,544,590)` routes `[54.4,59.0)` boot ideals to `_BW['g']`; Step-B smooth-splitting `Aw=2^{59}` and `CB+CC` are billed once per winning relation):

1. **Zero-Retry `k=1` DAG (`p_node_abort=p_repeat_loss=p_descent_fail=0`):** Single scan, gates, `tdiv20` + `strip_price`, first usable rel (`M=0` restarts fresh `e`).
   - **H5 (Declared Exploratory-v1 Conditional Zero-Count Premise w/Baked `2x` Cushion):** `P(M=0|slot)<=min(1,max(0.0004,2.0/(1+0.5*mu)))` (baking a `2x` zero-probability multiplier directly into the declared ledger) conditional on slot reachability -> Boole `Phi_tree<=0.503093<=0.60` (`mu_min>=1502.393>=1500, p0_max<=0.002659<=0.003, bot_mu=5251.0/4658.2, bot_p0=7.61e-4/8.58e-4`); §2 falsification checks: live `MONIC_M1` adaptive `0/18` zeros (`3.21`), `0/100` matched-`q` (Fano `<=1.318`), `0/224` quad-tower (not unconditional proofs of the prod DAG law).
   - **H5-W & H-ECM/H-SEP (`>=0.60`):** `2.0*psurv512_hi` at `QBINS_LO`; `curves=ceil(log(0.001)/log(1-0.60*p_1))` monotone *within* `H-ECM` (`246` targets; iso `51/53, 61/63, 43/45`).
2. **Wald `12D` `g`-Side 2-Gate Boot (`boot_dp.py`, `boot_mini.py`, `BA=8.0, D2=4.0` Baked In):** Fresh `e`, exact-integer Bareiss 12D LLL (`delta=9/10`, `univ_boot_wc_ir_int=960,960,331,872<=2^{39.81}=FIX_LLL`; total per-lattice fixed `boot_dp_fix_ir=970,909,221,024` Ir billed in `BV`), `|N_g|<2^{1975}`, keeps ideal-primitive distinct `|N_g|` (`86.012/144, K_min=62`), stripped `<=2^{62.9375}` (DF `<=2^{60.4664}` B, peak `<=2^{63.4664}` B, Step B `<=2^{58.136}` charged `2^{59}` Ir once per winning boot relation):
   - **H-EB0-2G (Declared Exploratory-v1 2-Gate Survivor Premise, `D2=4.0` Baked):** Gate 1 (`4.0*psurv512_hi(m-10)`, `surv_per_lat=4.5826e-5`) + Gate 2 (`b_mid=132.5, tau2=800.0`, `g2_surv=1.3739e-7`, `boot_2gate_mono=True`); nl `1.0779+-0.0072` (`+3 SE=1.0995<=1.4419=boot_dp_surv_margin/2, <=4.0`; `3-SE` bounds finite-sample MC error, not rare-event `5.5607e-15` extrapolation). Live `part="boot_evidence"` (`9.73s`): `u=-3` (`40` lats, `3,416` kept) `surv=1,161/1,330.7=0.8725` (ctrl `1,108`), `g2=154/210.0=0.7333` (`0.1833` vs `D2=4`), `use=10/12.0=0.8329` (ctrl `11`); `u=5` (`20` lats, `1,707` kept) `surv=245/380.9=0.6432` (ctrl `317`), `g2=19/29.0=0.6546` (`0.1637` vs `D2=4`); `prod_rough_16_20` (`4` lats, `348` norms) `alpha_med=0.5409, moment_008_ratio=0.9523`. Extreme `8x` raw-survivor stress (`2x` on top of baked `D2=4`) `->2^{78.778633}`.
   - **H-EB1 (Declared Exploratory-v1 Usable-Mass Premise, `BA=8.0` Baked):** `E[usable]>=(1/8)E[sum ea_mass0(m)]` at `ALPHA_G=-0.946` (zero `48D` ideal-counting premise). Finite-sample checks: `256`-lat `F=1.0275+-0.0067` [`-3 SE>=1.0074>=1.0`], nl `1.0281+-0.0076` [`-3 SE=1.0053>=1.0`]; exhaustive `boot_mini` (`L=22`, exact `ALPHA_G=-0.946`): `u=-3` CI95 `[0.8047,0.9198]` (lat `[1.0218,1.2023]`), `u=5` `[0.5732,0.6881]` (lat `[0.5760,0.6923]`; all lower bounds `>=0.5732>>0.125=1/8`). Simultaneous `(BA=4, D2=4, 2x p0)` stress `->2^{78.626321}` (**strictly below** declared `2^{78.694955934}`).
   - **H-EB2/3:** `8/944,091` pairs share `>2^{16}` (`max_shared_rough_bits=20`, `boot_dp_pair_loss=1.1646e-3<0.005`, deducted in `AM`); `3-SE` MC means.

## 2. Scoped Multi-Regime Diagnostics (`part="diagnostics"`, `6/6` PASS)

1. **`MONIC_M1` `u=5` (`p=27631, r=27481`):** Live unplanted multi-hop `k=1` adaptive descent (`10` roots -> `18` slots, depths `[16,2]`, `0/18` zeros vs `3.21`, `f`: `13` `mean=12.54, min=7, 1.1440x` ctrl; `g`: `5` `mean=8.00, min=3, 1.2658x` ctrl) + `100` matched-$q$ + `6` replays: `0/100` zeros vs `19.80`, `f_d1/ctrl=0.9380` (`fano=0.628`), `g_d1/ctrl=1.0316` (`fano=1.318<=1.50`), `surv_d1/ctrl=0.9763<1.0`.
2. **24 Special-$q$ + 24 Boot 12D Lattices:** Bareiss `9/10` (`q in [2^{65},2^{212}]`), `3,456` gated (`0` fails), `cf/cg` below `QBINS` (`>=1.03`), headroom `min=2.27x, med=5.53x` (true `min=2.3x, med=5.5x`).
3. **Quadratic-Tower Analogues (`u=13, 2`, NOT `MONIC_M1`):** `0/224` zeros (`obs/env=0.1961`); `64` live + `9,870`-root dataset (`pooled_oe_fail=0.7935<0.85`).

## 3. L-LA: Rank-Preserving `H-trim` (Joint Contraction Bound) & `H3-left`

L-LA runs rank-preserving purge/trim/merge (`texc=6`, DZ `exc=0.120>0.078598=exc_crit, surplus_u=0.0001282>0.000060=10*TEXC_REL` [`2.137x` margin]; 9-scale `2^{20}..2^{28}` at `(63.50,63.50), exc=0.120, W=22, TEXC_REL=6.0e-6`, plus live `part="filtsim"` at `u<=17`): `N_l^sim` rows, `N_l=N_l^sim-6` cols, `D=N_l+5`.
- **`H-trim` & Joint Contraction Bound:** `c<=c_old, TAB_R_CAP=1.0, W_ROW<=22.5, K5<=15.19` (`K5_CAP=9.80, K5_LLA=1.55`), `<=2^{12}` passes (`2^{28}` Ir/rel in `misc`). We directly bound the **joint LA work product `c_new*avgw_new*k5_new`**: `31` `u=17` `W=22` `trim_pairs` (`k5_ratio<=1.0891, avg_w<=22.10, tab_r<=0.699`), `24` high-scale `H-trim` pairs (`exc=0.120, W=22, u=22..24`: `0` loss, `k5_ratio<=1.5210<=1.55, avg_w<=22.43<=22.5, tab_r<=0.82335<1.0`), plus `4` extreme `u=24` `texc=1000->6` contraction pairs (`c_old=193..248 -> c_new=2..15`, joint LA linear factor `<=0.06608`, quadratic `la` contracts `>229x`, `hi_scale_exc0120_ok=True`). 0 col loss / backsub errs (`hx_z6.py`, live `u=14` `verify_live_trim_pair`).
- **`H3-left`:** `c_old/U'<=NC27=3.0e-7` (`2^{27}` `2.012e-7`, `2^{28}` `1.481e-7`, 9 scales `4.450e-6..1.481e-7`, `42/42` zero-loss [`6` seeds `u=20..22`, `4` `u=23..28`], strictly monotone on `N_sw/U, N_l/U, nc/U`, `max_ratio=0.9259<1.0`, `min_ncols_27=23, 28=38`, `NC27>=8.669x` max pred, `cap_over_c28=2.026`).

## 4. Plan & `KNAP-2G`

`64`-node Bottom-Up Lagrangian DP asym `(f,g)` `plan59` (`b_main=63.50, jc=54.4, R_bot=84, BA=8.0, D2=4.0, 2x p0` baked, `g`-side boot, `two_logs<=79.059006294`): `boot=[185,80,12,1], ea=[3,1265], x_EA=62.9375, n_A=164.0, n_B=185.0, b_mid=132.5, tau2=800.0, mu_min>=1502.393, p0_max<=0.002659, Phi_tree<=0.503093<=0.60, E[runs/log]<=2.012448<=2.50, boot_prob=5.5607e-15, boot_root_bytes<=2^{63.4664}` B.
`boot_gate_knapsack_2g` (`fd_bounds.py`, `7` exh + `48` rand, `ok=True`) on `A+B` (`cof<=2^{1265}, cof_hi<=2^{800}`): total `w_dag_one<=2.5495e27` (`wc<=4.6363e27`), `phi_dag_one<=0.503093` (`wc<=0.925380`), `c_det_one<=554.42` (`wc<=969.03`), incl. bottom `[54.4,59.0]` (`bbw=4.2217e25, bbp=0.009502, bbc=11.070`) -> `two_logs<=79.059006294` (`two_dag=78.763463, two_boot_exp=76.626432`), claim `78.694955934`.

## 5. `DESCBK`: Six Proved Descent Constant Groups (`part="descbk"`)

|Constant|Typed|Now|Proved Value (`descbk`)|
|---|---:|---:|---|
|`SIEVE_HIT`|20.0 Ir|5.6 Ir|Scoped to per-hit emission+apply+flush: 4-op `EMIT8` `desc_sieve_hit` (4) + `C_LAT_APPLY` (1.257) + flush (0.21) -> `5.467<=5.6` Ir (setup & cell scan billed separately)|
|`SCAN`/`ZERO`|2.0/0.25|22/64 / 18/256|`desc_scan8_u8` (`0.34375`) / `desc_zero16` (`0.0703125`)|
|`IDEAL`|2^{26}|2^{24}|Worst-case ideal conv `16,602,300<=2^{24}` Ir|
|`PAIR_SETUP`|7.7088e7|24,237,444|`univ_pair_setup_p59_ir_int` (1-stage Bareiss `3/4`, `p<2^{59}`, `<=2^{24.54}`)|
|`FIX_LLL`|2^{40}|960,960,331,872|`univ_boot_wc_ir_int=960,960,331,872` (exact-integer 12D Bareiss LLL `9/10`, `<=2^{39.81}`)|
|`OMEGA_BITS`|16|20|`tdiv20` (`82,025` primes) -> `<=nb//20` factors (`246` targets)|

All 6 switches active (`descbk_constants_ok=True`).
