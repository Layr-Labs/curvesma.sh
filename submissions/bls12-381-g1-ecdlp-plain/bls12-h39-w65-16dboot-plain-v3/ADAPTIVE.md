# Stage-4 Individual Logarithms: Standard 16D `B_16(2)/{+-1}` Guillevic Boot, 16D `PT-3D DESCBK` & Pure `k_try = 1` Boole Descent (`ADAPTIVE.md`)

## 1. Standard 16D `B_16(2)/{+-1}` Guillevic Rank-2 Torus Boot (Zero BKZ)
Stage-4 uses the standard **`16D` `B_16(2)/{+-1}` Guillevic rank-2 torus boot** over `O_{H_39} x O_{H_39}` (`det = P_BLS^4`, Gram `G8_CM x G8_CM`, `C_R2 = 17,072` cells, `g`-side 5-gate root knapsack):
1. **Exact `8 x 8` `G8_CM` Conditioning & 16D Bareiss-LLL(99/100) Cost (`2,522,717,261,941 Ir = 2^41.1981`):** `certify_bounds.py` verifies exact `8 x 8` `Fraction` `L D L^T` proving `4.04 < lambda_min(G8_CM) <= lambda_max(G8_CM) < 100.0`. Unconditional worst-case divisor Knuth-D pricing (`_dv(u, dd_ub) = max_{1<=d<=min(u,dd_ub)} T(u, d)`) gives `LLL_BOOT16 = 2,522,717,261,941 Ir` (`2^41.1981`).
2. **Live 381-Bit `16 x 16` HNF Lifting & 16D Bareiss-LLL (`verify_stage4_boot.py`):** Live Docker execution constructs the full 381-bit `16 x 16` Guillevic lattice `L_16(t')` for a fresh target `t' = g_0^e in GT \ {1}`, checks `Easy(zel, 1, 0) == t'`, verifies all `16/16` columns satisfy `N(u) == zel * X(u) mod P_BLS`, checks exact leading minors `d_init[1..6]`, runs 7-stage 16D Bareiss-LLL at `p_toy = 257`, and evaluates the real `H_39` `g`-norm of the reduced vector.
3. **`64`-Target Production-HNF Pool (`16 cal + 48 holdout`, `1,092,608` Points):** Across all `48` disjoint holdout targets (`819,456` cells, `m_min = 2515.01b`, `m_max = 2588.63b`), **`0 / 48`** exceed `BOOT_BINS` max (`-226.38`) or fall below `m_min` (exact outward `CP95` lower bound **`9394/10000 = 0.9394 > 0.90 = BOOT_KEEP_FRAC`**, paired with `UDUP_BOOT = 0.45` vs `0.769` measured and `CF = 0.89898`).

## 2. 14-Kernel 16D `PT-3D DESCBK` & Pure `k_try = 1` Zero-Retry Boole Descent (`H5`, `p_0 = 0.0010`)
Every descent node runs our 100%-emulated 14-kernel ARM64 16D `PT-3D DESCBK` siever (`11D+5D` single-owner Band-1 `R <= 96`, `<= 2^62.9550 B < 8.0 EiB` + `1.25x` 16D `PT-3D` Band-2 charging full `7.47 Ir/hit` leaf+RX, `_ntt3_F = 50.625 * N * log2(N)`, `PAIR_SETUP = 1,256,869,788 Ir = 2^30.2272`, `LLL_NODE = 11,432,272,656 Ir = 2^33.4124`, `MONT5 = 286.0`; 64-lattice GSO calibration `0/4,072` FN, max ratio `<= 0.846 < 1.0`):
- **Deliberately Loose Inverse-Mean `H5` Node-Failure Envelope (`p_0 = 0.0010`, `mu_min = 3000.7`):**
  At every descent node (`mu >= 3000.7`, `LX = 65.4`, `one_minus_h = 0.000800 < 0.000831` U27+U28 min):
  - `P(M = 0 or discarded | slot, F) <= max(0.0010, (1 + 0.5*mu)^-1) = 0.0010` (with `(1 + 0.5 * 3000.7)^-1 = 0.0006661` — orders of magnitude looser than Poisson `exp(-mu)`),
  - **`k_try = 1`**, **`E[tries] === 1.0`** (single deterministic pass per node; zero retries, zero sibling/retry independence),
  - Across the 5-gate `g`-side root knapsack (`n1 = 205.0, iA_b = 23, kA = 20, mesh_b = 24`, gates `(65.40, 2320.0), (94.48, 2080.0), (123.57, 1745.0), (152.65, 1200.0), (175.92, 560.0)`): **`c_det_one = 427`** -> **`Phi_tree_ub = 427 * 0.0010 = 0.42700 <= 0.44`**, `E[runs] <= 1.7452`, `boot_u_ub = 103.0328`, `sub_u_ub = 106.1520`, **`two_u_ub = 106.3091`** (billed `106.3241`; replayed in exact outward-dyadic `Fraction` by `certify_bounds.py`).

## 3. High-Signal `H_39` Diagnostic & Compatibility Cohorts (Replayed Live in Docker)
Production `H5` is a standard exploratory-v1 STNFS heuristic calibrated (not proved) by the following low-dispersion, reached-child (`d1` vs `ctrl`), and bit-exact live-replayed `H_39` cohorts:

1. **`20,000`-Orbit Strictly-Decreasing (`max_lp <= 0.80 * q < q`) `H_39` `t = x^3` Cohort (`s4_cohort_20000_strict`):**
  - `f_ctrl` (`n = 5,000`): `0 / 5,000` empty, `min M = 112`, `mean = 201.32`, `q_adj_fano = 0.6771`, `k_hat_qadj = 0.0`, raw `k_hat = 0.0`.
  - `f_d1` (`n = 5,000`): `0 / 5,000` empty, `min M = 62`, `mean = 158.05`, `q_adj_fano = 0.7064`, `k_hat_qadj = 0.0`, raw `k_hat = 0.02285`.
  - `g_ctrl` (`n = 5,000`): `0 / 5,000` empty, `min M = 37`, `mean = 85.42`, `q_adj_fano = 0.9058`, `k_hat_qadj = 0.0`, raw `k_hat = 0.0`.
  - `g_d1` (`n = 5,000`): `0 / 5,000` empty, `min M = 35`, `mean = 69.44`, `q_adj_fano = 0.9472`, `k_hat_qadj = 0.0`, raw `k_hat = 0.01436`.
   - **Pooled Result:** **`0 / 20,000` empty** (`min_M = 35`, `q_adj_fano in [0.6771, 0.9472]`), plus `40/40` min-orbit witnesses & `12/12` depth-2 chain links replayed live.
2. **High-`q` Exact `H_39` `deg-(72, 24)` Strictly-`< 0.80 * q` Cohort (`u_toy = 4`):**
   - `50`-orbit `f`-side strict count (`q ~ 2^48.16`): **`0 / 50` empty** (`M in [2, 12]`, `mean = 6.68`, `q_adj_fano = 0.8998`, `d1/ctrl = 0.9647`).
   - `100`-orbit (`4 x 25`) real-norm expectation dispersion: `f_d1/f_ctrl = 0.9979`, `g_d1/g_ctrl = 0.9998`, plus `10/10` live witnesses.
3. **Production BLS12-381 `H_39` `deg-(72, 24)` Raw-`L_q` Survey & Unplanted Reached-Child Cohort (`u_BLS`):**
   - `9,000` production ideals (`576,000` points): `0/9,000` `v_q` fails, **`0/9,000` discarded / below `1.0x`** (`min = 1.4123x`, `p01 = 1.6866x`, `median = 2.8877x`).
   - `200` unplanted reached children vs controls: **`0/200` discarded**, `geom_mean = 1.0073`, `KS p = 0.9154`, plus `4/4` live witnesses.
4. **`12,400`-Root `H_39` Real-2-Core Multi-Level Recursive `k = 1` Descent Campaign (`q_child < q_parent`):**
   - Genuine `H_39` `t = x^3` real 2-core FB (`5,909/6,000` surviving relations, `B_FB = 16,384`): **`O/E fail = 0.5350 < 1.0`** across all 6 settings (`O/E work = 1.0214`, `max C_bday = 1.2079`), plus **full bit-exact norm, divisibility, factorization, and recursive-descent replay of ALL `3 / 3` depth-2 trees (`11` total nodes, `2.68 ms`)** inside `certify_bounds.py`.
5. **High-`mu` Real-2-Core Cohorts (`max_lp <= 0.95*q < q`, Replayed Bit-Exact in Docker):**
   - *Exact `deg-(72, 24)` `f`-Side High-`mu` (`50` disjoint `C_12` orbits, `q ~ 2^40`):* `mean M_2core = 3.58`, **`1 / 50` empty vs `14.826` NB -> `O/E = 0.0675`**, `fano_mu_adj = 1.1083`, `surv_d1/ctrl = 1.0323`, plus `2/2` live witnesses.
   - *`H_39` `deg-(24, 8)` 4-Arm High-`mu` (`100` disjoint `C_4` orbits, `B_FB = 16,384`):* `mean M_2core = 19.44` (`f_ctrl = 28.08`, `f_d1 = 28.48`, `g_ctrl = 10.16`, `g_d1 = 11.04`), **`0 / 100` empty vs `11.171` NB -> `O/E = 0.0000`**, `obs/mu_pred = 0.9731`, plus `4/4` live witnesses.
