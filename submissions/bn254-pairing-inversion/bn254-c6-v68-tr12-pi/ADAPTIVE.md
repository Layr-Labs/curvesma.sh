# ADAPTIVE.md: k=1 Boole+Wald 12D-2G Boot (`BA=4.0, D2=4.0, p0_floor=0.001, mu_min>=1001`), Exact `BP(544)`, Surplus-Trimmed `H3` (`TEXC_REL=1.2e-6`, No Post-Merge `L-LA`) & `DESCBK` 6/6

## 1. k=1 Boole+Wald Fresh-`e` 12D-2G Boot (`pure_k1_boole_wald_iid_dp_boot`)

64-node Bottom-Up Lagrangian DP DAG on `cells[2..117]` (62-row asym `(f,g)` `plan59` + 2 `[54.4,59.0]` bottom nodes, `R_bot=74, LB=59.0, p0_floor=0.001, BOUND_CELL=24.0, b_main=63.50, jc=54.4, t_run=2^{112}` u), Wald retries on `MONIC_M1` (`ALPHA_F=-0.995, ALPHA_G=-0.946`), 1-rung T2 Suyama-12 ECM (`TORSION=12, ECM_T2_PAD=0.05, SEPARATION=0.60, W<=B1, MR_ROUNDS=110`), 2-gate `4.0*psurv512_hi` (`D2=4.0, mesh=512, SURV_DM=10.0`), `boot=[185,80,12,1], ea=[3,1220]` (`x_EA=62.9375, n_A=164.0, n_B=185.0, b_mid=132.5, tau2=740.0`), exact non-overlapping `[30.0,54.4) U [54.4,59.0)` boot/bottom-node partition (`BP(m)` integrates `[30.0,54.4)` while `_Eb=C5(ceil(4*AU/J),DP,b3_skip,544,590)` routes `[54.4,59.0)` boot ideals to `_BW['g']`; Step-B smooth-splitting `Aw=2^{59}` and `CB+CC` are billed once per winning relation):

1. **Zero-Retry `k=1` DAG (`p_node_abort=p_repeat_loss=p_descent_fail=0`):** Single scan, gates, `tdiv20` + `strip_price`, first usable rel (`M=0` restarts fresh `e`).
   - **H5 (Declared Exploratory-v1 Conditional Zero-Count Premise):** `P(M=0|slot)<=max(0.001,(1+0.5*mu)^{-1})` conditional on slot reachability -> Boole `Phi_tree<=0.549061<=0.55` (`mu_min>=1001.12>=1000, p0_max<=0.001994<=0.002, bot_mu=2338.2/2135.8, bot_p0=0.001/0.001`); §2 falsification checks: live `MONIC_M1` adaptive `0/18` zeros (`3.21`), `0/100` matched-`q` (Fano `<=1.318`), `0/224` quad-tower (not unconditional proofs of the prod DAG law).
   - **H5-W & H-ECM/H-SEP (`>=0.60`):** `4.0*psurv512_hi` at `QBINS_LO`; `curves=ceil(log(0.001)/log(1-0.60*p_1))` monotone *within* `H-ECM` (`246` targets; iso `51/53, 61/63, 43/45`).
2. **Wald `12D` `g`-Side 2-Gate Boot (`boot_dp.py`, `boot_mini.py`, Built-In `BA=4.0, D2=4.0`):** Fresh `e`, exact-integer Bareiss 12D LLL (`delta=9/10`, `univ_boot_wc_ir_int=960,960,331,872<=2^{39.81}=FIX_LLL`; total per-lattice fixed `boot_dp_fix_ir=970,909,221,024` Ir billed in `BV`), `|N_g|<2^{1975}`, keeps ideal-primitive distinct `|N_g|` (`86.012/144, K_min=62`), stripped `<=2^{62.9375}` (DF `<=2^{60.4664}` B, peak `<=2^{63.4664}` B, Step B `<=2^{58.136}` charged `2^{59}` Ir once per winning boot relation):
   - **H-EB0-2G (Declared Exploratory-v1 2-Gate Survivor Premise, Built-In `D2=4.0`):** Gate 1 (`4.0*psurv512_hi(m-10)`, `surv_per_lat=4.2522e-6`) + Gate 2 (`b_mid=132.5, tau2=740.0`, `g2_surv=9.3857e-9`, `boot_2gate_mono=True`); nl `1.0822+-0.0080` (`+3 SE<=1.1062<=1.4677<=boot_dp_surv_margin/2, <=4.0`, `3.61x` headroom inside `D2=4.0`; `3-SE` bounds finite-sample MC error, not rare-event `1.7170e-15` extrapolation). Live `part="boot_evidence"` (`8.7s`): `u=-3` (`40` lats, `3,416` kept) `surv=1,161/1,330.7=0.8725` (ctrl `1,108`), `g2=154/210.0=0.7333` (`0.1833` vs `D2=4`), `use=10/12.0=0.8329` (ctrl `11`); `u=5` (`20` lats, `1,707` kept) `surv=245/380.9=0.6432` (ctrl `317`), `g2=19/29.0=0.6546` (`0.1637` vs `D2=4`); `prod_rough_16_20` (`4` lats, `348` norms) `alpha_med=0.5409, moment_008_ratio=0.9523`.
   - **H-EB1 (Declared Exploratory-v1 Usable-Mass Premise, Built-In `BA=4.0`):** `E[usable]>=(1/4)E[sum ea_mass0(m)]` at `ALPHA_G=-0.946` (zero `48D` ideal-counting premise; `4x` usable-mass discount baked directly into `two_logs<=2^{78.430065597}` and `claim<=2^{78.426022949}`). Finite-sample checks: `256`-lat `F=1.0300+-0.0074` [`-3 SE>=1.0077>=1.0`], nl `1.0304+-0.0083` [`-3 SE>=1.0055>=1.0`]; exhaustive `boot_mini` (`L=22`, exact `ALPHA_G=-0.946`, `0` replay mismatches): `u=-3` CI95 `[0.8047,0.9198]` (lat `[1.0218,1.2023]`), `u=5` `[0.5732,0.6881]` (lat `[0.5760,0.6923]`, all lower bounds `>=0.5732>=0.50`, `2.29x` above `1/BA=0.25`).
   - **H-EB2/3:** `8/944,091` pairs share `>2^{16}` (`max_shared_rough_bits=20`, `boot_dp_pair_loss=8.9794e-5<0.001`, deducted in `AM`); `3-SE` MC means.

## 2. Scoped Multi-Regime Diagnostics (`part="diagnostics"`, `6/6` PASS)

1. **`MONIC_M1` `u=5` (`p=27631, r=27481`):** Live unplanted multi-hop `k=1` adaptive descent (`10` roots -> `18` slots, depths `[16,2]`, `0/18` zeros vs `3.21`, `f`: `13` `mean=12.54, min=7, 1.1440x` ctrl; `g`: `5` `mean=8.00, min=3, 1.2658x` ctrl) + `100` matched-$q$ + `6` replays: `0/100` zeros vs `19.80`, `f_d1/ctrl=0.9380` (`fano=0.628`), `g_d1/ctrl=1.0316` (`fano=1.318<=1.50`), `surv_d1/ctrl=0.9763<1.0`.
2. **24 Special-$q$ + 24 Boot 12D Lattices:** Bareiss `9/10` (`q in [2^{65},2^{212}]`), `3,456` gated (`0` fails), `cf/cg` below `QBINS` (`>=1.03`), headroom `min>=2.27x, med>=5.50x`.
3. **Quadratic-Tower Analogues (`u=13, 2`, NOT `MONIC_M1`):** `0/224` zeros (`obs/env=0.1961`); `64` live + `9,870`-root dataset (`pooled_oe_fail=0.7935<0.85`).

## 3. Surplus-Trimmed `H3` (`TEXC_REL=1.2e-6`) + No-Post-Merge-LLA, Zero-Schur `M_sw`-Direct Ladder (`LLA_ON = False`)

Stage-3 filtering executes the 3-step `verify_live_filtsim_z6` pipeline (billed in `misc` at `2^{u+30.4}` Ir): **(a)** exact singleton purge, **(b)** standard CADO-NFS heaviest-row **pre-merge surplus-trimming** (`while rows - cols > texc`, `TEXC_REL = 1.2e-6`, reducing post-purge surplus `0.0001282 U'` to `<= 1.2e-6 U'`, plus re-purge), and **(c)** `_dc`-guarded merge (`W=22, W_ROW=22.5`, DZ `exc=0.120>0.078598=exc_crit, surplus_u=0.0001282>0.000012=10*TEXC_REL`, `10.68x` margin). **`LLA_ON = False` disables ONLY the separate post-merge `L-LA` trimming pass** and performs **zero `L_rec` Schur complement**: ALL `R = N_sw <= NU_SW_CAP * U' = 1.50e-6 * U'` rows and `N_cols <= R` columns of the surplus-trimmed post-merge sparse `Z[w]` matrix `M_sw in Z[w]^{R x N_cols}` (`D = N_cols + 5 <= R + 5`) directly enter `A = [M_sw | S_sw]` and `G = D_R A^T D_L A` (`RANK-BRIDGE.md` §1) with zero post-merge row deletion and zero Schur fill-in.
- **9-Scale `2^{20}..2^{28}` `W=22, TEXC_REL=1.2e-6` H3 Ladder:** `42/42` zero-loss (`6` seeds `u=20..22`, `4` `u=23..28`), strictly monotone decreasing on `N_sw/U` (`1.0967e-5 -> 1.2144e-6`), `N_l/U` (`1.0967e-5 -> 1.2144e-6`), and `nc/U` (`5.8810e-6 -> 1.4901e-8`); all `u=28` runs (`N_sw=326, N_cols=4`) strictly below all 4 caps (`NU_SW_CAP=1.50e-6` [`1.235x`], `NU_L_CAP=1.49e-6` [`1.227x`], `K5_CAP=13.50` vs `u=28` max `11.871` / mean `11.3597`, `TAB_R_CAP=1.00` vs max `0.8040`, directly bounding the exact `M_sw` matrix stored in CSR/CSC).

## 4. Plan & `KNAP-2G`

`64`-node Bottom-Up Lagrangian DP asym `(f,g)` `plan59` (`b_main=63.50, jc=54.4, R_bot=74, BA=4.0, D2=4.0`, `g`-side boot, `two_logs<=78.430065597`): `boot=[185,80,12,1], ea=[3,1220], x_EA=62.9375, n_A=164.0, n_B=185.0, b_mid=132.5, tau2=740.0, mu_min>=1001.12, p0_max<=0.001994, Phi_tree<=0.549061<=0.55, E[runs/log]<=2.217595<=2.50, boot_prob=1.7170e-15, boot_root_bytes<=2^{63.4664}` B.
`boot_gate_knapsack_2g` (`fd_bounds.py`, `7` exh + `48` rand, `ok=True`) on `A+B` (`cof<=2^{1220}, cof_hi<=2^{740}`): total `w_dag_one<=1.0576e27` (`wc<=2.2269e27`), `phi_dag_one<=0.549061` (`wc<=1.001909`), `c_det_one<=529.33` (`wc<=963.50`), incl. bottom `[54.4,59.0]` (`bbw=9.4974e24, bbp=0.011071, bbc=11.071`) -> `two_logs<=78.430065597` (`two_dag=77.634135, two_boot_exp=77.192300`), claim `78.426022949`.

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
