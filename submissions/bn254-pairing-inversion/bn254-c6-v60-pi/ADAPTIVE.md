# ADAPTIVE.md: Pure k=1 Boole + Wald Boot, L-LA, Dense `KNAP-2G`, `DESCBK` 6/6 & Diagnostics

## 1. Pure k=1 Zero-Retry Boole + Wald i.i.d. Fresh-e Boot (`pure_k1_boole_wald_iid_dp_boot`)

64-node DP DAG on dense exact theta-series `cells[2..117]` (`62`-row `plan59` + `2` bottom `[55.0,59.0]` nodes, `R_bot=68`, `LB=59.0`, `p0_floor=0.001`, `BOUND_CELL=24.0`, `b_main=64.0`, `jc=55.0`, `t_run=2^{112}` u) wrapped in unbounded i.i.d. fresh-`e` Wald boot retries on `MONIC_M1` (`ALPHA_F=-0.995, ALPHA_G=-0.946`), 1-rung T2 Suyama-12 ECM (`TORSION=12, ECM_T2_PAD=0.05, SEPARATION=0.60, W<=B1, MR_ROUNDS=110`), `2.0*psurv512_hi` (`mesh=512, SURV_DM=10.0`), `boot=[185,80,12,1]`, `ea=[3,1265]` (`x_EA=62.9375`), `b_mid=132.5, BOOT_KM=56, tau_2=800.0`:

1. **Zero-Retry `k=1` DAG (`p_node_abort=p_repeat_loss=p_descent_fail=0`):** Single coordinate-ball scan, pre/post-norm gates, `tdiv20` + `strip_price`, first usable relation (`M=0` aborts; Wald restarts fresh `e`).
   - **H5 (Slot Tail Heuristic):** `P(M=0|slot)<=max(0.001,(1+0.5*mu)^{-1})` -> Boole `Phi_tree<=0.558283<=0.60` (`mu_min>=538.067`, `p0_max<=3.704e-3`). Standard NFS special-$q$ heuristic (Barbulescu 2013 / Guillevic 2019 / Boudot et al. 2020) with `0.5` variance pad and `0.001` floor, cross-checked in §2 (`0/324` zeros, Fano `<=1.32`).
   - **H5-W & H-ECM/H-SEP (`>=0.60`):** `2.0*psurv512_hi` at `QBINS_LO`; `curves=ceil(log(0.001)/log(1-0.60*p_1))` checked for monotonicity *within* `H-ECM` across `166` targets / `197,011` intervals (checks curve-count monotonicity only, not the production norm-survival law; isolation `51/53, 61/63, 43/45`).
2. **Wald i.i.d. Boot (`boot_dp.py`, `boot_mini.py`):** Fresh `e`, Bareiss 12D LLL (`<=960,960,331,872` Ir), keeps `O_K`-primitive distinct-`|N_g|` vectors (`86.012/144`, `K_min=62`, `22,019` norms in `boot_dp.b85`), batch-stripped `<=2^{62.9375}` (2-gate ECM, DF root `<=2^{60.4663}` B, Step B `<=2^{58.136}` Ir charged `2^{59}` Ir):
   - **H-EB0:** `2.0*psurv512_hi(m-10)` (`smallprime_factor=1.1083`, exact nl `1.0779`, `SE 0.0072`, `+3 SE=1.0995<=0.5*2.8838=1.4419`).
   - **H-EB0-2G (Joint 2-Gate Survival Heuristic):** For `b_mid=132.5, BOOT_KM=56, tau_2=800.0, tau_1=1265` (ratios `0.5833`, `0.6324`), `E[Gate-2 surv]<=E[S_{2,l}]` via `At2(m)=min(At(m), 2.0*sum_u w(u)*psurv512(m-min(1265,u+8)-10, min(1265-u,800)))` (explicit `exploratory-v1` Buchstab/Poisson heuristic with `D2=2.0`, not deduced from `H-EB0`). Live `part="boot_evidence"` at matched ratios: `u=-3` (`0.5833, 0.6328`, `40` lat, `154/210.0=0.7333`, `D2 0.3666`, `ctrl=141`), `u=5` (`0.5800, 0.6325`, `20` lat, `19/29.0=0.6546`, `D2 0.3273`, `ctrl=18`). `4x` surv `-> 2^{79.808552}`.
   - **H-EB1:** `E[usable]>=(1/2)E[sum ea_mass0(m)]` (`256`-lat `F=1.0275` [`-3 SE=1.0075`], exact nl `1.0281` [`-3 SE=1.0053>=1.0`]; `u=-3,5` CI95 `>=0.976`; `1/4` usable `-> 2^{79.800483}`).
   - **H-EB2/3:** `8/944,091` pairs share prime `>2^{16}` (`max=20b`, corr `0.9980`, mini `kappa_hat=1.9008/1.4831<<2^{30}`); 3-SE means. `verify_threshold_counterexample` avoids `G(psi)`/`psi^k`.

## 2. Scoped Multi-Regime Diagnostics (`part="diagnostics"`, `6/6` PASS)

1. **`MONIC_M1` `u=5` (`p=27631, r=27481`):** `100` matched-$q$ + `6` replays: `0/100` zeros vs `19.80`, `f_d1/ctrl=0.9380` (`fano=0.628`), `g_d1/ctrl=1.0316` (`fano=1.318<=1.50`), `surv_d1/ctrl=0.9763<1.0`.
2. **24 Special-$q$ + 24 Boot 12D Lattices:** Bareiss `9/10` live (`q in [2^{65},2^{212}]`), `3,456` gated (`0` fails), `cf/cg` below `QBINS` (min `1.03>=1.0`), headroom `min=2.72x, med=5.51x`.
3. **Scaled Quadratic-Tower Analogues (`u=13, 2`, NOT `MONIC_M1`):** `0/224` zeros (`obs/env=0.1961`); `64` live roots + `9,870`-root dataset (`pooled_oe_fail=0.7935<0.85`).

## 3. L-LA: `H-trim` & `H3-left`

L-LA runs purge/trim/merge with `texc=6` (`verify_live_filtsim_z6` at supercritical finite-size `exc=0.415` for `u<=17` where `w_mid=13.1..13.5` puts initial unmerged weight at `19.69..20.76>=19=W`, and 9-scale `2^{20}..2^{28}` ladder at exact production `exc=0.283, W=19`; `hx_z6.py` non-vacuous at `u=13`): `N_l^sim` rows, `N_l=N_l^sim-6` cols, `D=N_l+5=N_l^sim-1`.
- **`H-trim`:** `c<=c_old` (`texc=max(250,floor(4.8e-5 U'))`), `TAB_R_CAP=1.0`, `W_ROW<=22.5`, `K5<=8.9125`, `<=2^{12}` passes (`2^{28}` Ir/rel in `misc`). `31` `W=19` `trim_pairs` (`u=17, exc=0.415`, `29/31>=100` cols, `k5_ratio_max=1.0709<=1.15`, `avg_w_max=20.45<=22.5`, `passes_at_prod=463<=4,096`, `trim_pairs_ok=True`).
- **`H3-left`:** `c_old/U'<=NC27=7.0e-6` at `U'=2^{56.978}` (`2^{27}` `6.931e-6`, `2^{28}` `5.991e-6`, 9 scales `6.652e-5..5.991e-6`, strictly monotone `max_ratio=0.8866<1.0`, `min_ncols_27=889`, `min_ncols_28=1,558`, col power-law exp `6.524>2.5`, `N_sw/U` exp `1.732>1.0`, 3 extrapolators `<=1.406e-6`, `NC27>=4.980x` largest).

## 4. Plan Numbers & `KNAP-2G` (`proof.md` §8)

`64`-node DP `plan59` (`b_main=64.0, jc=55.0, R_bot=68, BA=D2=2.0`, `two_logs<=77.577351`): `boot=[185,80,12,1], ea=[3,1265], b_mid=132.5, BOOT_KM=56, tau2=800.0`, `mu_min>=538.067`, `p0_max<=3.704e-3`, `Phi_tree<=0.558283<=0.60`, `E[runs/log]<=2.263892<=2.50`, `boot_prob=1.381e-14`, `boot_root_bytes<=2^{63.4663}` B.
`boot_gate_knapsack_2g` (`fd_bounds.py`, `7` exhaustive + `48` random, `ok=True`) bounds `(W,PHI,CC)` under `cof<=2^{1265}` & `cof_{>132.5}<=2^{800}`: `w=8.3315e26` (`1.5779e27`), `phi=0.55064` (`0.92279`), `c_det=507.48` (`753.53`) -> `Phi_tree<=0.558283`, `E[runs/log]<=2.263892`, `two_logs<=77.577351`, claim `79.781200738`.

## 6. `DESCBK`: Six Proved Descent Constant Groups (`part="descbk"`)

|Constant|Typed|Now|Proved Value (`descbk`)|
|---|---:|---:|---|
|`SIEVE_HIT`|20.0 Ir|10.6 Ir|`desc_sieve_hit` (9) + `C_LAT_APPLY` (1.26) -> `10.56<=10.6` Ir|
|`SCAN`/`ZERO`|2.0/0.25|22/64 / 18/256|`desc_scan8_u8` (`0.34375`) / `desc_zero16` (`0.0703125`)|
|`IDEAL`|2^{26}|2^{24}|Worst-case ideal conv `16,602,300<=2^{24}` Ir|
|`PAIR_SETUP`|7.7088e7|65,888,196|`univ_pair_setup_p59_ir_int` (Bareiss `9/10`, `p<2^{59}`)|
|`FIX_LLL`|2^{40}|960,960,331,872|`univ_boot_wc_ir_int` (uniform across all `e`)|
|`OMEGA_BITS`|16|20|`tdiv20` (`82,025` primes) -> `<=nb//20` factors (`190` targets)|

All 6 switches active (`descbk_constants_ok=True`).
