# Mode-A `H5` Adaptive Descent Tree & Live 3-Gate Evaluation (`ADAPTIVE.md`)

## 1. Strict Mode-A `H5` Invariants & Epistemic Framing
Stage-4 operates strictly under standard exploratory-v1 Mode-A `H5` and `H-EB1` premises with zero bespoke tail proofs:
- **Exact Legacy Empty-Ball Floor Law (`p0_modeA`):** Every descent node uses `p0_modeA(mu) = max(0.001, 1 / (1 + 0.5 * mu))` (exact `NB_R = 1, NB_ALPHA = 0.5, P0_FLOOR = 0.001` law) together with exact prime harmonic measure `ln((x + h) / x)` and zero negative-residual overcount.
- **Strict Zero-Tolerance Volterra & `KNAP-3G` Certification:** `verify_stage4_boot.py` builds and certifies `rth_f, rth_g` with exact dyadic `Fraction` fallback (`0` positive tolerance), verifies `KNAP-3G` against brute force (`16` trials + F2 fractional-edge regression) and inward `df_ng` (zero mass leak), and evaluates all `146` `(bin, side)` nodes live (`mu_min >= 2000.0`, `max_phi <= 0.001`, `Phi_tree <= 0.48`).
- **Conditional Meter & Disjoint-Holdout Coupling:** Under `H5` and `H-EB1`, `Phi_tree <= 0.48` bounds the expected restart multiplier `1 / (1 - Phi_tree)`. Combining the empirical disjoint-holdout norm-window Clopper-Pearson uncertainty (`1 - 0.998200 = 0.001800`) with hard-meter Markov exceedance `1.1 * p_meter` (`p_meter <= 3.0e-6`), Mode-A Chebyshev collection shortfall (`C_cov = 2^50`, unrounded `yield_margin_3se_exact` -> `0.0005209895 < 10^-3`), and exact Schwartz-Zippel/BW failure yields `succ_head = 0.99767625 >= 0.985 = p_floor` (**`6.4x` headroom**) and `p_cold >= 0.392 > 0.39`.

## 2. Live 3-Gate Adaptive `H_39` Schedule (Legacy 16D `E_16 cap C_6` + Single-Basis Pure-LLL 48D, Strictly Disjoint `2,048`-Target Holdout)
| Operating Point | `LX` | 3-Gate `(q_gate, tau_norm)` Schedule | `Phi_tree` | `mu_min` | `max_phi` | `boot_u` | `sub_u` | `both_individual_logs_exp` |
|---|---:|---|---:|---:|---:|---:|---:|---:|
| **`H39_82_82_e14` (Primary)** | `72.5` | `(72.5, 2020.0), (108.12, 1576.0), (155.62, 1172.0)` | **`0.435`** | **`2000.02`** | `0.001` | `96.4454` | `96.7983` | **`97.6476`** (`exact 97.6326`) |
| `H39_82_82_e18` (Sensitivity) | `72.5` | `(72.5, 2020.0), (110.62, 1576.0), (161.46, 1172.0)` | `0.327` | `2008.7` | `0.001` | `92.2036` | `94.9678` | `95.1809` (`exact 95.1659`) |
