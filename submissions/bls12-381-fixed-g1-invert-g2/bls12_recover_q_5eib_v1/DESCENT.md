# Stage-4 Individual-Log Descent (`B_f = 64.50, B_g = 64.86, LB = 61.0, K = 6` Disjoint-Child Backtracking)

## 1. Architecture & Parameters (`q15_descent16.py`)
Individual logarithms of `g_0 = e(P, Q_0)` and `T = e(P, Q)` are computed via Mode-A `E_16` Gram-ellipsoid special-`q` descent down to the `<= 5.00 EiB` main-phase factor base (`B_f = 2^{64.50}`, `B_g = 2^{64.86}`, `R_rels = 0.88 * U' = 2^{56.4684}`, `nf_cond = 575.16`, `ng_cond = 682.54`, `ret_f = 0.9028`, `ret_g = 0.9172`):
- **Descent cutoff:** `LB = LX = 61.0` (2-bit bins `61.0..75.0`, then 5-bit bins `75.0..260.0`; `44` bins per side).
- **`K = 6` disjoint-child backtracking (`RHO_CORR = 2.0, RHO_WORK = 1.5`):**
  - Strictly additive per-node failure floor `PK_FLOOR = P_EXC_DISC + P_TAIL_K = 0.005 + 0.025 = 0.030` (zero `O(1)` Fano requirement; `MU_MIN = 900.0`).
  - Backtracking recurrence per node: `phi_n = min(1, pK + p_rel * (min(1, 2.0 * p_rel))^5)` and work multiplier `w_mult = 1 + 1.5 * sum_{j=1}^5 p_rel * (min(1, 2.0 * p_rel))^{j-1}`.
- **Wald i.i.d. fresh-`e` boot:** `BOOT16 = (210, 280, 13, 2)` (`TAU_BOOT = 2095`, `BOOT_KEEP_FRAC = 0.90`, `LLL_BOOT = 2^{44.7}` Ir). Because each fresh random blind `e in [1, r-1]` is independent, `boot_phi == 0.0` and `p_descent_fail == 0.0` (unbounded expected work bounded via Markov against the `2^{132}` pointwise work meter: `markov_abort = 2.91e-5 << 1e-3`).

## 2. Live Verified Recurrence Metrics (`verify_q15_descent.py`)
- **Two-log expected descent work:** **`2^{116.2809}` dense-`F_{p^{12}}` units** (charged at `116.2863` u in ledger).
- **Per-boot tree failure probability:** `phi_tree = 0.4394 <= 0.50 = MAX_PHI_TREE`.
- **Maximum special-`q` ellipsoid radius:** `max_R = 146` (Fincke-Pohst tiled in `<= 1 TiB` working RAM; `CELLS_16D[146]` computed and verified live by `compute_cells_16d`).
- **Maximum missing-ideal fraction:** `max_miss_node = 0.5976` (fully applied via `lin_keep = 1 - miss` inside `mu`).
- **Minimum sieve retention:** `min_ret = 0.8999` (`max_loss = 0.0073 < 0.01`, fully applied via `mu *= ret`).
- **H5 empirical support (`part="diagnostics"`):** `exact_deg72_h5` (`100` disjoint `C_12` orbits, `pooled_obs_over_mu_pred_2core >= 1.0`), `highmu_narrow100` (`n_lt6_2core == 0`, `min_M_2core >= 8`, `cp95_ub_lt6 < 0.030`, live `K = 6` disjoint-child scans `>= 6` disjoint relations), `prod_q70_cert_diag` (`min_ratio >= 2.0` across `62, 102, 182, 232`-bit production lattices).

## 3. Descent Storage (`1.5861 EiB << 5.00 EiB`)
During Stage 4, all collection and linear-algebra structures are freed. Only the active ideal log table (`<= 0.50 * U' * 32 B = 1.573 EiB` + 1-bit presence bitmap & rank index `0.013 EiB`) plus `<= 1 TiB` Fincke-Pohst tiled descent / Stage-2 ECM scratch reside in RAM (`1.5861 EiB` total).
