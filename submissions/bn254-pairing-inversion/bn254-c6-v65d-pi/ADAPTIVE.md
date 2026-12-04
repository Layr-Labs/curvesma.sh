# ADAPTIVE.md: k=1 Boole+Wald Single-Gate `48D O_48` Boot, L-LA (`exc=0.185`), Bottom-Up DP `plan59`, `DESCBK` 6/6

## 1. k=1 Boole+Wald Fresh-`e` Single-Gate `48D O_48` Boot (`pure_k1_boole_wald_iid_dp_boot`)

64-node Bottom-Up Lagrangian DP DAG on `cells[2..117]` (62-row asym `(f,g)` side-`'f'` `plan59` + 2 `[54.4,59.0]` nodes, `R_bot=72, LB=59.0, p0_floor=0.001, BOUND_CELL=24.0, b_main=64.00, jc=54.4, t_run=2^{112}` u), Wald retries on `MONIC_M1` (`ALPHA_F=-0.995, ALPHA_G=-0.946, ALPHA_F_BOOT=3.05`), 1-rung T2 Suyama-12 ECM (`TORSION=12, ECM_T2_PAD=0.05, SEPARATION=0.60, W<=B1, MR_ROUNDS=110`), single-gate `2.0*psurv512_hi` (`mesh=512, SURV_DM=10.0`), `boot=[177,84,12,1], ea=[3,1040]` (`x_EA=62.6875, n_A=162.25, n_B=177`):

1. **Zero-Retry `k=1` DAG (`p_node_abort=p_repeat_loss=p_descent_fail=0`):** Single scan, gates, `tdiv20` + `strip_price`, first usable rel (`M=0` restarts fresh `e`).
   - **H5 (Declared Exploratory-v1 Conditional Zero-Count Premise):** `P(M=0|slot)<=max(0.001,(1+0.5*mu)^{-1})` conditional on slot reachability -> Boole `Phi_tree<=0.503165<=0.60` (`mu_min>=507.532, p0_max<=3.926e-3`); §2 falsification checks: live `MONIC_M1` adaptive `0/18` zeros (`3.21`), `0/100` matched-`q` (Fano `<=1.32`), `0/224` quad-tower (not unconditional proofs of the prod DAG law).
   - **H5-W & H-ECM/H-SEP (`>=0.60`):** `2.0*psurv512_hi` at `QBINS_LO`; `curves=ceil(log(0.001)/log(1-0.60*p_1))` monotone *within* `H-ECM` (`228` targets / `274,821` ivs; iso `51/53, 61/63, 43/45`).
2. **Wald `48D` `O_48` Boot (`boot_dp.py`, `boot_mini.py`):** Fresh `e`, pure-int 3-stage `L^2` (`1/2->3/4->99/100`, `prec=96`, caps `(40000,320000,85000)`, limbs `[8,12,12,8,6]`, `8/8` tests -> `162,597,555,778<=165,000,000,000=FIX_LLL` [`boot_dp_fix_ir=174.95e9` = `FIX_LLL`+setup+144 norms], `0/256` hits, `det=p^6`, `[O_48:Z[y,x]/(h,f)]=2^{12} 3^{35}` [`okf_idx_ok`], `1,176` `b_i b_j in O_48` [`okf_ring_ok`], Bareiss `disc(O_48)=2^{144} 3^{36} 19^{16}` [`okf_disc_ok`] -> locally maximal & unramified `q>19`, `lcm_den=18`), `G48_int=round(256*T_2)` (`t2_chol_102_ok=True`, `|N_{K_f}(gamma)|<2^{1690.65}<2^{1691}`), keeps `2 nmid N`, `BAD3`-free, sqfree `[5,2^{16}]`, distinct `|N_f|` (`95.137/144, K_min=77`), stripped `<=2^{62.6875}` (DF `<=2^{60.2163}` B, Step B `<=2^{57.935}` charged `2^{59}` Ir):
   - **H-EB0 (Declared Exploratory-v1 Survivor Premise):** `2.0*psurv512_hi(m-10)` (`smallprime_factor=0.9042`, nl `0.8714+-0.0065`, `+3 SE=0.8909<=1.8298`; `3-SE` bounds finite-sample MC error, not rare-event `3.0785e-15` extrapolation); `boot_evidence` (`which="a"`, `12` lats, `1,114` kept): `u=-3` `52/67.82=0.7667` (ctrl `47`), `u=5` `25/35.21=0.7101` (ctrl `26`), pooled `77/103.03=0.7474` (ctrl `73`); `4x` surv `->2^{78.989542}`.
   - **H-EB1 (Declared Exploratory-v1 Usable-Mass & Post-Reduction `q^2|N` Premise):** `E[usable]>=(1/2)E[sum ea_mass0(m)]` at `ALPHA_F_BOOT=3.05`. Unramified `q>2^{16}` have `<=1,176` norm-`q^2` ideals; **conditional on the declared exploratory-v1 STNFS distributional premise** that post-`L^2`/post-gate norm-`q^2` incidence obeys the conditional Dickman-tilted uniform-ideal rate (`[1197,1691]` `s_max=0.089101`, not proved from ideal counting alone), Dusart Abel sum -> `eps_q2=0.030700`, `BA*eps_q2=0.061401` in `AM`. Finite-sample checks (`3-SE` = MC error): `256`-lat `F=1.0326` [`-3 SE=1.0052>=1.0`], nl `1.0325` [`-3 SE=1.0082>=1.0`]; `sqfree`-filtered `boot_mini` (`L=24`): `u=-3` `1.1575`, `u=5` `0.8714` (`boot_mini.replay` counts unfiltered `bad_hi`); live `boot_evidence` (`which="a"`, `ok` requires `surv_ratio<=2.0` & `ea_ratio>=0.50`, unfiltered `bad_hi`): `u=-3` `ea=16/25.69=0.6229` (ctrl `22`, `bad_hi_16=0/16`, `raw_bad_hi_8=0/43`), `u=5` `7/11.70=0.5983` (ctrl `7`, `bad_hi_16=0/7`, `raw_bad_hi_8=2/14`), pooled `23/37.39=0.6151>=0.50` (ctrl `29`, `bad_hi_16=0/23`, `raw_bad_hi_8=2/57` vs ctrl `0/34`); `which="b"` `(2^{16},2^{20}]` `alpha_med=0.9485, mom_008=0.88`; `1/4` usable `->2^{78.972226}`.
   - **H-EB2/3:** `28/1,151,393` pairs share `>2^{16}` (`pair_loss=1.905e-4`, mini `kappa_hat=2.179/0.0<<2^{30}`); `3-SE` MC means.

## 2. Scoped Multi-Regime Diagnostics (`part="diagnostics"`, `6/6` PASS)

1. **`MONIC_M1` `u=5` (`p=27631, r=27481`):** Live unplanted multi-hop `k=1` adaptive descent (`10` roots -> `18` reached slots, depths `[16,2]`, `0/18` zeros vs `3.21`, `f`: `13` `mean=12.54, min=7, 1.1440x` ctrl; `g`: `5` `mean=8.00, min=3, 1.2658x` ctrl) + `100` matched-$q$ + `6` replays: `0/100` zeros vs `19.80`, `f_d1/ctrl=0.9380` (`fano=0.628`), `g_d1/ctrl=1.0316` (`fano=1.318<=1.50`), `surv_d1/ctrl=0.9763<1.0`.
2. **24 Special-$q$ + 24 Boot 12D Lattices:** Bareiss `9/10` (`q in [2^{65},2^{212}]`), `3,456` gated (`0` fails), `cf/cg` below `QBINS` (`>=1.03`), headroom `min=2.51x, med=5.50x`.
3. **Quadratic-Tower Analogues (`u=13, 2`, NOT `MONIC_M1`):** `0/224` zeros (`obs/env=0.1961`); `64` live + `9,870`-root dataset (`pooled_oe_fail=0.7935<0.85`).

## 3. L-LA: `H-trim` & `H3-left`

L-LA runs purge/trim/merge (`texc=6`, DZ `exc=0.185>0.150001=exc_crit, surplus_u=0.0003083>0.000200=10*TEXC_REL`; 9-scale `2^{20}..2^{28}` at `(64.00,64.00), exc=0.185, W=22, TEXC_REL=2.0e-5`, plus live `part="filtsim"` at `u<=17`): `N_l^sim` rows, `N_l=N_l^sim-6` cols, `D=N_l+5`.
- **`H-trim`:** `c<=c_old, TAB_R_CAP=1.0, W_ROW<=22.5, K5<=10.37, <=2^{12}` passes (`2^{28}` Ir/rel in `misc`). `31` `u=17` `W=22` `trim_pairs` (`28/31>=100` cols, `k5_ratio_max=1.0891<=1.22, avg_w_max=22.10, tab_r_max=0.699, passes_at_prod=463<=4,096`) + `24` high-scale `H-trim` pairs at `exc=0.185, W=22, u=22..24` (`12` `untrim->prod`: `s0=144..940, 0` loss, `k5_ratio<=1.2184<=1.22, avg_w<=22.35, tab_r<=0.7471`; `12` `prod->6`: `0` loss, `avg_w<=22.18, tab_r<=0.8188<1.0`; `hi_scale_exc0185_ok=True`). 0 col loss / backsub errs (`hx_z6.py`).
- **`H3-left`:** `c_old/U'<=NC27=1.2e-6` (`2^{27}` `1.056e-6`, `2^{28}` `8.913e-7`, 9 scales `1.494e-5..8.913e-7`, `42/42` zero-loss [`6` seeds `u=20..22`, `4` `u=23..28`], monotone `max_ratio=0.9026<1.0`, `min_ncols_27=135, 28=226`, `pred_invlin=2.038e-7`, `NC27>=5.890x` max pred, `cap_over_c28=1.346, cap_over_top_scale=1.173`).

## 4. Plan & `KNAP-1G`

`64`-node Bottom-Up Lagrangian DP asym `(f,g)` `plan59` (`b_main=64.00, jc=54.4, R_bot=72, BA=D2=2.0`, side-`'f'`, `two_logs<=76.779773039`): `boot=[177,84,12,1], ea=[3,1040], x_EA=62.6875, n_A=162.25, n_B=177, mu_min>=507.532, p0_max<=3.926e-3, Phi_tree<=0.503165<=0.60, E[runs/log]<=2.012737<=2.50, boot_prob=3.0785e-15, boot_root_bytes<=2^{63.2163}` B.
`boot_gate_knapsack` (`fd_bounds.py`, `7` exh + `48` rand, `ok=True`) on `A+B` (`cof<=2^{1040}`): `w=3.9514e26` (`7.6702e26`), `phi=0.49466` (`0.95896`), `c_det=441.25` (`839.43`); + bottom `[54.4,59.0]` -> `Phi_tree<=0.503165, E[runs/log]<=2.012737, two_logs<=76.779773039`, claim `78.918097466`.

## 5. `DESCBK`: Six Proved Descent Constant Groups (`part="descbk"`)

|Constant|Typed|Now|Proved Value (`descbk`)|
|---|---:|---:|---|
|`SIEVE_HIT`|20.0 Ir|5.6 Ir|4-op `EMIT8` `desc_sieve_hit` (4) + `C_LAT_APPLY` (1.257) + flush (0.21) -> `5.467<=5.6` Ir|
|`SCAN`/`ZERO`|2.0/0.25|22/64 / 18/256|`desc_scan8_u8` (`0.34375`) / `desc_zero16` (`0.0703125`)|
|`IDEAL`|2^{26}|2^{24}|Worst-case ideal conv `16,602,300<=2^{24}` Ir|
|`PAIR_SETUP`|7.7088e7|24,237,444|`univ_pair_setup_p59_ir_int` (1-stage Bareiss `3/4`, `p<2^{59}`, `<=2^{24.54}`)|
|`FIX_LLL`|2^{40}|165,000,000,000|`univ_boot_wc_ir_int=162,597,555,778` (48D `O_48` `L^2`, `[8,12,12,8,6]`, incl. `1.25x` ctrl)|
|`OMEGA_BITS`|16|20|`tdiv20` (`82,025` primes) -> `<=nb//20` factors (`232` targets)|

All 6 switches active (`descbk_constants_ok=True`).
