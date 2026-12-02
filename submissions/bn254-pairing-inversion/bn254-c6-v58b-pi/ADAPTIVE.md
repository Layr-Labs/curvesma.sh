# ADAPTIVE.md: Pure k = 1 Boole + Wald i.i.d. Boot, L-LA, `KNAP-2G`, `DESCBK` 6/6 & Diagnostics

## 1. Pure k = 1 Zero-Retry Boole + Wald i.i.d. Fresh-e Boot (`pure_k1_boole_wald_iid_dp_boot`)

64-node DP-optimized DAG (`62`-row `plan59` + `2` bottom `[56.0, 59.0]` nodes at `R_bot = 58`, `LB = 59.0`, `p0_floor = 0.001`, `BOUND_CELL = 24.0`, exact `b_main = 64.0`, `jc = 56.0`, `t_run = 2^{112}` u) wrapped in unbounded i.i.d. fresh-`e` Wald boot retries on `MONIC_M1` (`ALPHA_F = -0.995, ALPHA_G = -0.946`), 1-rung T2 Suyama-12 ECM (`TORSION = 12, ECM_T2_PAD = 0.05, SEPARATION = 0.60, W <= B1, MR_ROUNDS = 110`), `2.0 * psurv512_hi` (`mesh = 512, SURV_DM = 10.0`), `boot = [185, 80, 12, 1]`, `ea = [3, 1265]` (`x_EA = 62.9375`), `b_mid = 132.5, BOOT_KM = 56, tau_2 = 800.0`:

1. **Zero-Retry `k = 1` DAG (`p_node_abort = p_repeat_loss = p_descent_fail = 0`):** Single coordinate-ball scan, pre/post-norm gates, `tdiv20` + `strip_price`, first usable relation (`M = 0` aborts; Wald restarts fresh `e`).
   - **H5 (Exploratory-v1 Slot Tail Heuristic):** `P(M = 0 | slot) <= max(0.001, (1 + 0.5*mu)^{-1})` -> Boole `Phi_tree <= 0.506029 <= 0.60` (`486.34` slots, `mu_min >= 577.666`, `p0_max <= 3.451e-3`). *Applicability rationale:* Each child special-$q$ ideal is a distinct large prime factor of a newly found parent norm, modeled under standard NFS special-$q$ heuristics (Barbulescu 2013, Guillevic 2019, Boudot et al. 2020) with `0.5` second-moment variance padding and `0.001` floor, cross-checked across 3 multi-regime diagnostics (§2: `0/324` zeros, Fano `<= 1.32`).
   - **H5-W & H-ECM/H-SEP (`>= 0.60`):** `2.0 * psurv512_hi` at `QBINS_LO`; `curves = ceil(log(0.001)/log(1 - 0.60 * p_1))` verified on `166` targets / `197,011` intervals incl. `(132.5, 1265)` & `(164, 800)` (`min_iv_ratio = 1.005406`; isolation `51/53, 61/63, 43/45`).
2. **Wald i.i.d. Boot (`boot_dp.py`, `boot_mini.py`):** Fresh `e`, Bareiss 12D LLL (`<= 960,960,331,872` Ir), keeps `O_K`-primitive distinct-`|N_g|` vectors (`86.012/144`, `K_min = 62`, `22,019` norms in `boot_dp.b85`), batch-stripped `<= 2^{62.9375}` (2-gate ECM, DF root `<= 2^{60.4663}` B, Step B `<= 2^{58.136}` Ir charged `2^{59}` Ir):
   - **H-EB0:** `2.0 * psurv512_hi(m - 10)` (`smallprime_factor = 1.1083`, exact nl `1.0779`, `SE 0.0072`, `+3 SE = 1.0995 <= 0.5 * 2.8838 = 1.4419`).
   - **H-EB0-2G (Joint 2-Gate Survival Heuristic, extending H-EB0):** For 2-gate boot (`b_mid = 132.5, BOOT_KM = 56, tau_2 = 800.0`, `tau_1 = 1265`; dimensionless ratios `(b_mid - LB)/(L_top - LB) = 0.5833`, `tau_2/tau_1 = 0.6324`), `E[Gate-2 surv] <= E[S_{2,l}]` via `At2(m) = min(At(m), 2.0 * sum_u w(u) * psurv512(m - min(1265, u+8) - 10, min(1265 - u, 800)))` (explicit `exploratory-v1` Buchstab/Poisson joint-residual heuristic with `D2 = 2.0` safety factor, not claimed to follow deductively from `H-EB0`). Verified live in `boot_dp.py::joint_ea_mini_audit` (`part="boot_evidence"`) at the **exact matched production ratios**: `u = -3` (`BM = 17.5` [`0.5833`], `T2/W = 40.5/64 = 0.6328`, `40` lat, `3,416` kept, `g2_obs = 154` vs `g2_mod = 210.0`, `0.7333`, `D2` `0.3666`, `ctrl = 141`) & `u = 5` (`BM = 18.9` [`0.5800`], `T2/W = 50.6/80 = 0.6325`, `20` lat, `1,707` kept, `19` vs `29.0`, `0.6546`, `D2` `0.3273`, `ctrl = 18`). Sensitivity: `4x` survivors raises total claim only `+0.0158` b (`-> 2^{80.383885}`).
   - **H-EB1:** `E[usable] >= (1/2) E[sum ea_mass0(m)]` (`256`-lat linear `F = 1.0275` [`-3 SE = 1.0075`], exact nl `1.0281` [`-3 SE = 1.0053 >= 1.0 >> 0.50`]; `u = -3, 5` CI95 `>= 0.976`; `1/4` usable -> `2^{80.379220}`).
   - **H-EB2/3:** `8/944,091` pairs share prime `> 2^{16}` (`max = 20b`, corr `0.9980`, mini `kappa_hat = 1.9008/1.4831 << 2^{30}`); 3-SE means. `verify_threshold_counterexample` avoids `G(psi)`/`psi^k`.

## 2. Scoped Multi-Regime Diagnostics (`part="diagnostics"`, `6/6` PASS)

1. **`MONIC_M1` `u = 5` (`p = 27631, r = 27481`):** `100` matched-$q$ ideals + `6` replays: `0/100` zeros vs `19.80`, `f_d1/ctrl = 0.9380` (`fano = 0.628`), `g_d1/ctrl = 1.0316` (`fano = 1.318 <= 1.50`), `surv_d1/ctrl = 0.9763 < 1.0`.
2. **24 Special-$q$ + 24 Boot 12D Lattices:** Bareiss `9/10` live (`q in [2^{65}, 2^{212}]`), `3,456` gated (`0` fails), `cf`/`cg` below `QBINS` (min `1.03 >= 1.0`), headroom `min = 2.72x, med = 5.51x`.
3. **Scaled Quadratic-Tower Structural Analogues (`u = 13`, `u = 2`, NOT `MONIC_M1`):** `0/224` zeros (`obs/env = 0.1961`); `64` live roots + `9,870`-root dataset (`pooled_oe_fail = 0.7935 < 0.85`).

## 3. L-LA: `H-trim` & `H3-left`

L-LA runs purge/trim/merge with `texc = 6` (`verify_live_filtsim_z6`, live at exact production `exc = M.OP['exc'] = 0.395`, `hx_z6.py`): `N_l^sim` rows, `N_l = N_l^sim - 6` cols, `D = N_l + 5 = N_l^sim - 1`.
- **`H-trim`:** `c <= c_old` (`texc = max(250, floor(1.40e-4 U'))`), uncollapsed (`>= 100` cols, `W >= 45`) merges keep `TAB_R_CAP = 1.0`, `W <= 50.5`, `K5 <= 9.1425`, in `<= 2^{12}` passes (`2^{28}` Ir/rel in `misc`). `31` `trim_pairs` (`2^{17}..2^{22}`, `0` errs): cols drop `0.032..0.734x`, `8` uncollapsed have `tab_r <= 0.740`, `W <= 50.43`, `K5` ratio `<= 1.0862 <= 1.15`; passes `<= 823 <= 2^{12}`.
- **`H3-left`:** Standard `exploratory-v1` scaling premise `c_old/U' <= NC27 = 6.2e-6` at `U' = 2^{56.978}` (`2^{27}` `5.554e-6`, `2^{28}` `4.577e-6`, 9 scales `7.305e-4..4.577e-6`, doubling `<= 0.8239`, `min_ncols_27 = 719`, `min_ncols_28 = 1,162`, `inv_log_beta = 4.078 > 2.5`, 3 extrapolators `<= 1.014e-6`, `NC27 >= 6.118x` largest).

## 4. Plan Numbers & `KNAP-2G` (`proof.md` §9)

`64`-node `plan59` + `[56.0, 59.0]` (`b_main = 64.0`, `jc = 56.0`, `R_bot = 58`, `BA = D2 = 2.0`, `two_logs <= 76.878713`): `boot = [185, 80, 12, 1]`, `ea = [3, 1265]`, `b_mid = 132.5`, `BOOT_KM = 56`, `tau2 = 800.0`, `mu_min >= 577.666`, `p0_max <= 3.451e-3`, `Phi_tree <= 0.506029 <= 0.60`, `E[runs/log] <= 2.024407 <= 2.50`, `boot_prob = 1.432e-14`, `boot_root_bytes <= 2^{63.4663}` B.
`boot_gate_knapsack_2g` (`fd_bounds.py`, exact over conservative relaxed integer row budgets — straddling `(130, 135)` gets 0 Gate-2 wt — verified `7` exhaustive + `48` random, `ok = True`) bounds `(W, PHI, CC)` under `cof <= 2^{1265}` & `cof_{>132.5} <= 2^{800}` (`<= 12` A, `<= 1` B). **Values** (incl. bottom Boole `bbw = 1.4097e24, bbp = 0.004475, bbc = 4.475`; worst row in brackets): `w_dag_one = 5.3324e26` (`1.0392e27`), `Phi_tree = 0.506029` (`0.975650`), `c_det_one = 486.34` (`940.66`), `E[runs/log] = 2.024407` (`41.067452`), `two_logs <= 76.878713` (`82.017932`), claim `80.368119022` (`KNAP_off` `81.498100409`). Argmax: `w`: 4x(59,65), 1x(75,80), 3x(130,135), 1x(140,145), 3x(160,165); B(180,185); `phi`/`c_det`: 4x(59,65), 3x(115,120), 1x(130,135), 1x(145,150), 3x(160,165); B(165,170).

## 6. `DESCBK`: Six Proved Descent Constant Groups (`part="descbk"`)

|Constant|Typed|Now|Proved Value (`descbk`)|
|---|---:|---:|---|
|`SIEVE_HIT`|20.0 Ir|10.6 Ir|`desc_sieve_hit` (9) + `C_LAT_APPLY` (1.26) -> `10.56 <= 10.6` Ir|
|`SCAN`/`ZERO`|2.0 / 0.25|22/64 / 18/256|`desc_scan8_u8` (`0.34375`) / `desc_zero16` (`0.0703125`)|
|`IDEAL`|2^{26} Ir|2^{24} Ir|Worst-case ideal conv `16,602,300 <= 2^{24}` Ir|
|`PAIR_SETUP`|7.7088e7|65,888,196|`univ_pair_setup_p59_ir_int` (Bareiss `9/10`, `p < 2^{59}`)|
|`FIX_LLL`|2^{40} Ir|960,960,331,872|`univ_boot_wc_ir_int` (uniform across all `e`)|
|`OMEGA_BITS`|16|20|`tdiv20` (`82,025` primes) -> `<= nb//20` factors (`190` targets)|

All 6 switches active (`descbk_constants_ok = True`).
