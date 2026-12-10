# Stage-4 Individual Logarithms: Standard 16D `B_16(2)/{+-1}` Guillevic Boot, 16D `PT-3D DESCBK` & Pure `k_try = 1` Zero-Retry Boole Descent (`ADAPTIVE.md`)

## 1. Standard 16D `B_16(2)/{+-1}` Guillevic Rank-2 Torus Boot (Zero BKZ)
Stage-4 uses the standard **`16D` `B_16(2)/{+-1}` Guillevic rank-2 torus boot** over `O_{H_39} x O_{H_39}` (`det = P_BLS^4`, Gram `G8_CM x G8_CM`, `C_R2 = 17,072` cells, `g`-side 5-gate root knapsack):
1. **Exact `8 x 8` `G8_CM` Conditioning & 16D Bareiss-LLL(99/100) Cost (`2,522,717,261,941 Ir = 2^41.1981`):** `certify_bounds.py` verifies exact `8 x 8` `Fraction` `L D L^T` proving `4.04 < lambda_min(G8_CM) <= lambda_max(G8_CM) < 100.0`. Unconditional worst-case divisor Knuth-D pricing (`_dv(u, dd_ub) = max_{1<=d<=min(u,dd_ub)} T(u, d)`) gives `LLL_BOOT16 = 2,522,717,261,941 Ir` (`2^41.1981`, conservative `v4` formula `3,201,298,541,133 Ir = 2^41.5418` -> `< 105.334000`).
2. **Live 381-Bit `16 x 16` HNF Lifting & 16D Toy-`p` Bareiss-LLL (`verify_stage4_boot.py`):** Live Docker execution constructs the full 381-bit `16 x 16` Guillevic lattice `L_16(t')` for a fresh target `t' = g_0^e in GT \ {1}`, checks `Easy(zel, 1, 0) == t'`, verifies all `16/16` columns satisfy `N(u) == zel * X(u) mod P_BLS`, verifies exact leading minors `d_init[1..6]`, runs 7-stage 16D Bareiss-LLL at `p_toy = 257` (exact det & Lovasz `99/100`), and evaluates the real `H_39` `g`-norm of the reduced vector.
3. **`64`-Target Production-HNF Pool (`16 cal + 48 holdout`, `1,092,608` Points):** Across all `48` disjoint holdout targets (`819,456` cells, `m_min = 2515.01b`, `m_max = 2588.63b`), **`0 / 48`** exceed `BOOT_BINS` max (`-226.38`) or fall below `m_min`. Exact integer cross-multiplied outward Clopper–Pearson (`certify_bounds.py`) gives upper exceedance bound `606/10000 = 0.0606` (`605/10000` refuted) -> lower bound **`9394/10000 = 0.9394 > 0.90 = BOOT_KEEP_FRAC`**, paired with `UDUP_BOOT = 0.45` (vs `0.769` measured) and `CF = 0.89898`.

## 2. 14-Kernel 16D `PT-3D DESCBK` & Pure `k_try = 1` Zero-Retry Boole Descent (`H5`, `p_0 = 0.0010`)
Every descent node runs our 100%-emulated 14-kernel ARM64 16D `PT-3D DESCBK` siever (`11D+5D` single-owner Band-1 `R <= 96`, `<= 2^62.9550 B < 8.0 EiB` + `1.25x` 16D `PT-3D` Band-2 charging full `7.47 Ir/hit` leaf+RX, `_ntt3_F = 50.625 * N * log2(N)`, `PAIR_SETUP = 1,256,869,788 Ir = 2^30.2272`, `LLL_NODE = 11,432,272,656 Ir = 2^33.4124`, `MONT5 = 286.0`; 64-lattice GSO calibration `0/4,072` FN, max ratio `<= 0.846 < 1.0`; zero `8D+8D`, zero BKZ, zero cross-owner LS64):
- **Standard Exploratory-v1 STNFS `H5` Negative-Binomial Premise (`p_0 = 0.0010`, `mu_min = 3000.7`):**
  At every descent node (`mu >= 3000.7`, `LX = 65.4`, `one_minus_h = 0.000800 < 0.000831` U27+U28 min):
  - `P(M = 0 or discarded | slot, F) <= p_0(mu) = max(0.0010, (1 + 0.5*mu)^-1) = 0.0010` (note `(1 + 0.5 * 3000.7)^-1 = 0.0006661` and even adding `CP95_discard(0/9000) = 0.0003329` gives `0.0009990 < 0.0010`!),
  - **`k_try = 1`**, **`E[tries] === 1.0`** (single deterministic pass per node; NO multi-try backtracking, NO sibling/retry independence premise!),
  - Across the 5-gate `g`-side root knapsack (`n1 = 205.0, iA_b = 23, kA = 20, mesh_b = 24`, gates `(65.40, 2320.0), (94.48, 2080.0), (123.57, 1745.0), (152.65, 1200.0), (175.92, 560.0)`): **`c_det_one = 427`** -> **`Phi_tree_ub = 427 * 0.0010 = 0.42700 <= 0.44`**, `E[runs] <= 1.7452`, `boot_u_ub = 103.0328`, `sub_u_ub = 106.1520`, **`two_u_ub = 106.3091`** (billed `106.3241`; replayed in exact outward-dyadic `Fraction` by `certify_bounds.py`).

## 3. Seven Verified `H_39` Diagnostic Cohorts & Honest Mode-A `H5` Boundary (Empirical Calibration ONLY)
Production `H5` is an explicitly declared exploratory-v1 STNFS modeling premise (not an unconditional theorem derived from finite-scale cohorts). All seven finite-scale `H_39` calibration cohorts run live in Docker (`verify_stage3_hx.py`, `certify_bounds.py`):

1. **Cohort 1 — `20,000`-Orbit Strictly-Decreasing (`max_lp <= 0.80 * q < q`) `H_39` `t = x^3` Cohort (`s4_cohort_20000_strict`):**
  - `f_ctrl` (`n = 5,000`): `0 / 5,000` empty, `min M = 112`, `mean = 201.32`, `q_adj_fano = 0.6771`, `k_hat_qadj = 0.0`, raw `k_hat = 0.0` (outward `CP95_arm = 599/1000000 = 0.000599`).
  - `f_d1` (`n = 5,000`): `0 / 5,000` empty, `min M = 62`, `mean = 158.05`, `q_adj_fano = 0.7064`, `k_hat_qadj = 0.0`, raw `k_hat = 0.02285` (outward `CP95_arm = 599/1000000 = 0.000599`).
  - `g_ctrl` (`n = 5,000`): `0 / 5,000` empty, `min M = 37`, `mean = 85.42`, `q_adj_fano = 0.9058`, `k_hat_qadj = 0.0`, raw `k_hat = 0.0` (outward `CP95_arm = 599/1000000 = 0.000599`).
  - `g_d1` (`n = 5,000`): `0 / 5,000` empty, `min M = 35`, `mean = 69.44`, `q_adj_fano = 0.9472`, `k_hat_qadj = 0.0`, raw `k_hat = 0.01436` (outward `CP95_arm = 599/1000000 = 0.000599`).
   - **Pooled & Per-Arm Result:** **`0 / 20,000` empty** (`min_M = 35`, `q_adj_fano in [0.6771, 0.9472]`, outward `CP95_arm = 599/1000000 = 0.000599`, `CP95_pooled = 150/1000000 = 0.000150`), plus `40/40` min-orbit witnesses & `12/12` depth-2 chain links replayed live.
2. **Cohort 2 — High-`q` Zero-Degree-Reduction Exact `H_39` `deg-(72, 24)` Strictly-`< 0.80 * q` Cohort (`u_toy = 4`):**
   - *`50`-Orbit `f`-Side Strict Count (`q ~ 2^48.16`):* **`0 / 50` empty** (`M in [2, 12]`, `mean = 6.68`, `q_adj_fano = 0.8998`, `d1/ctrl = 0.9647`, `CP95 <= 0.05816`).
   - *`100`-Orbit (`4 x 25`) Real-Norm Smoothness-Expectation Dispersion:* `f_d1/f_ctrl = 0.9979`, `g_d1/g_ctrl = 0.9998`, plus `10/10` live witnesses.
3. **Cohort 3 — Production BLS12-381 `H_39` `deg-(72, 24)` Raw-`L_q` Survey & Unplanted Reached-Child Cohort (`u_BLS`):**
   - *Part (A) `9,000` Production Ideals (`576,000` points):* `0/9,000` `v_q` fails, **`0/9,000` discarded / below `1.0x`** (`min = 1.4123x`, `p01 = 1.6866x`, `median = 2.8877x`), exact integer outward **`CP95_discard = 3329/10000000 = 0.0003329`** (`3328/10000000` refuted).
   - *Part (B) `200` Unplanted Reached Children vs Controls:* **`0/200` discarded**, `geom_mean = 1.0073`, `KS p = 0.9154`, plus `4/4` live witnesses. Combined arithmetic check: `d + (1 - d)*e_arm = 0.000932 < 0.001` & `d + (1 - d)*e_pooled = 0.000483 < 0.001`.
4. **Cohort 4 — `500`-Orbit Zero-Degree-Reduction Exact `H_39` `deg-(72, 24)` Real-2-Core `NB(1, 0.5)` `O/E` Calibration (`max_lp <= 0.95*q < q`):**
   - *Regime 1 (`100` EA-gated 4-arm orbits):* `60 / 100` empty vs `76.065` NB -> **`O/E = 0.7888 < 1.0`** on every arm (`f_ctrl = 0.6470`, `f_d1 = 0.6463`, `g_ctrl = 0.9047`, `g_d1 = 0.9029`); joint EA ratio `R_joint_matched = 1.07556 << 4.00x`.
   - *Regime 2 (`400` narrow-`q` `f`-side orbits):* `176 / 400` empty vs `272.052` NB -> **`O/E = 0.6469 < 1.0`**, `fano_mu_adj = 1.0524`, `4/4` live witnesses.
5. **Cohort 5 — `12,400`-Root `H_39` Real-2-Core Multi-Level Recursive `k = 1` Descent Campaign (`q_child < q_parent`):**
   - Genuine `H_39` `t = x^3` real 2-core FB (`5,909/6,000` surviving relations, `B_FB = 16,384`): `8,644` 1st attempts / `4,040` fails; `3,473` after-failure depth-2 attempts / `1,810` fails vs `7,552.03` NB -> **`O/E fail = 0.5350 < 1.0`** across ALL 6 settings, `O/E work = 1.0214`, `max C_bday = 1.2079`.
   - **Full Bit-Exact Recursive Tree Replay (`certify_bounds.py`, ZERO stubs):** ALL **`3 / 3`** complete depth-2 real-2-core descent trees (`11` total nodes) replay exact `(a, b)` coprimality, ideal congruence, `|N_f|, |N_g|` norms, exact divisibility `% q == 0`, complete FB + child-LP prime factorizations, `max_lp <= 0.95*q < q`, and recursive child resolutions bit-for-bit in Docker (`2.68 ms`).
6. **Cohort 6 — `50`-Orbit Exact `deg-(72, 24)` `H_39` `f`-Side High-`mu` Real-2-Core Cohort (`h39_deg72_f_highmu`, `q ~ 2^40`, `max_lp <= 0.95*q < q`):**
   - `25 f_ctrl + 25 f_d1` disjoint `C_12` orbits: `mean M_2core = 3.58`, **`1 / 50` empty vs `14.826` NB -> `O/E = 0.0675`**, `fano_mu_adj = 1.1083`, `surv_d1/ctrl = 1.0323`, plus **`2 / 2`** live witnesses replayed bit-exact in Docker.
7. **Cohort 7 — `100`-Orbit `H_39` `deg-(24, 8)` 4-Arm High-`mu` Real-2-Core Cohort (`h39_deg24_4arm_highmu`, `B_FB = 16,384`, `max_lp <= 0.95*q < q`):**
   - `25 x 4` disjoint `C_4` orbits (`f_ctrl = 28.08`, `f_d1 = 28.48`, `g_ctrl = 10.16`, `g_d1 = 11.04`, pooled `mean M_2core = 19.44`): **`0 / 100` empty vs `11.171` NB -> `O/E = 0.0000`** (exact outward `CP95 = 2952/100000 = 0.02952`), `obs/mu_pred = 0.9731`, plus **`4 / 4`** live witnesses replayed bit-exact in Docker.

## 4. Parameterized Sensitivity Summary (`part="sensitivity"`, `p_node_fail in [0.0005, 0.0025]`)
| Scenario | `p_0` | `Phi_tree_ub` | `two_u_ub` | Core `E[W_run]` | Claim `E[W]` |
|---|---:|---:|---:|---:|---:|
| Primary 16D Hedge (`R <= 96`) | `0.0010` | `0.42700` | `106.3091` | `<= 106.6816` | **`< 105.332000`** |
| Default Docker Sensitivity (`p_0 = 0.0015`) | `0.0015` | `0.64050` | `106.9817` | `<= 107.2311` | **`< 105.881500`** |
| Stress Empty-Ball (`p_0 = 0.0020`) | `0.0020` | `0.85400` | `108.2817` | `<= 108.3966` | **`< 107.047000`** |
| Conservative `v4` 16D LLL (`3.201T`) | `0.0010` | `0.42700` | `106.3115` | `<= 106.6836` | **`< 105.334000`** |
