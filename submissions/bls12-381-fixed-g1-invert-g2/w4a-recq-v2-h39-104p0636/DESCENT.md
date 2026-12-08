# Stage-4 Individual Logarithms: Single-Basis Pure-LLL 48D Boot + Live Legacy 16D Mode-A Descent (`DESCENT.md`)

## 1. Single-Basis Matched Job #3 Pure-LLL 48D `L_24` `B[0]`-Only Boot (ZERO BKZ!)
Stage-4 uses **ONE single matched unimodular basis `job3_h39_u24_k44` at `scale_S = 64`** across setup, Bareiss certification, Sylvester+Weyl conditioning, R8 bit-length guards, holdout norms, and live ledger evaluation:

- **Unimodularity:** Exact integer Bareiss determinant `|det(U24)| == 1` verified live in `verify_stage4_boot.py`.
- **Exact Integer Sylvester + Weyl Conditioning (`S = 64`, Weyl radius `d/2 = 12`):**
  All 4 shifted `24 x 24` integer Gram matrices (`100*MN64 - 11070*I > 0`, `398687*I - 100*MN64 > 0`, `100*MD64 - 10283*I > 0`, `393260*I - 100*MD64 > 0`) are proved positive definite via exact integer Bareiss leading principal minors, certifying **`kappa_weyl_S64 = 44.025873 < 44.035`**.
- **Exact Matched Pure-LLL 48D Setup Bound:** **`lll_boot48_ir = 59,866,768,891,506`** (`2^45.7668` Ir), verified by both the original `1,344`-target R8 guards AND all `2,048` disjoint-holdout R8 guards (`sw_obs = 17,159 <= sw_ub = 5,556,623`).
- **Brand-New Strictly Disjoint `2,048`-Target Holdout (`lll_B0` ONLY, ZERO BKZ):** The original `1,280`-target dataset was used during gate-schedule selection (`dev_selection`, clearly labeled and NOT used for final evaluation). After freezing the 3-gate schedule, we executed native `job3_engine` (pure-LLL only) on a **brand-new strictly disjoint `2,048`-target holdout (`domain_tag = w4a6_r3_disjoint_holdout_20261209`)**: **`2,048 / 2,048`** pass exact `F_{p^12}` `Easy([Nu, Xu, 0]) == h`, **`2,048 / 2,048`** pass exact integer `O_{K_f}` norm (`< 10^-11` rel err vs embedding) and all 5 R8 guards, and **`2,048 / 2,048`** land in `[2269, 2389]` (`min = 2290`, `max = 2369`, `mean = 2332.88`), yielding equal-tail 95% Clopper-Pearson interval coverage **`CP95_eq = 0.998200`** (whose `1 - CP95_eq = 0.001800` empirical uncertainty is debited directly against `p_floor = 0.985`; under exploratory-v1 `H-EB1`, conditional smoothness and whole-attempt work follow `H5`/`H-EB1`).
- **Conservative Smoothing:** `BA = 4.0`, `BOOT_ALPHA = 0.0` (zero optimistic boot alpha credit).

## 2. Live Legacy 16D `E_16 cap C_6` Mode-A Special-q Descent & 3-Gate Boot (ZERO `8D+8D`!)
All special-`q` descent nodes use the **legacy 16D `E_16 cap C_6` Mode-A** lattice siever and are **evaluated LIVE inside `verify_stage4_boot.py`** (zero hardcoded `Phi_tree`, `min_mu`, `boot_u`, `sub_u`, or `two_u`!):
- **Locked Constants:** `BOUND_CELL = 4400.0`, `SIEVE_HIT = 1400.0`, `MONT5 = 367.76`, `max_stor_log2_B = 0.0`, plus live-certified 16D Bareiss `PAIR_SETUP` (`2^28.1029` Ir) and `LLL_NODE` (`2^33.4703` Ir) from exact `G8_CM` Sylvester brackets.
- **Primary `H39_82_82_e14` (`B = 82`, `exc = 0.14`, `LX = 72.5`):**
  - 3-gate schedule: `[(72.5, 2020.0), (108.12, 1576.0), (155.62, 1172.0)]`.
  - Live-computed on all `146` `(bin, side)` nodes & the **strictly disjoint `2,048`-target holdout**: `boot_u = 96.4454`, `sub_u = 96.7983`, **`two_u = 97.6326 <= 97.6476`** (**`7.6933` bits below charged collection**).
  - Strict Mode-A `H5` invariants: **`Phi_tree = 0.435 <= 0.48`**, **`mu_min = 2000.02 >= 2000`**, **`max_phi = 0.001 <= 0.001`**.
- **Sensitivity `H39_82_82_e18` (`B = 82`, `exc = 0.18`, `LX = 72.5`):**
  - Live-computed in `part="diagnostics"` on the same strictly disjoint `2,048`-target holdout: `boot_u = 92.2036`, `sub_u = 94.9678`, **`two_u = 95.1659 <= 95.1809`**, `Phi_tree = 0.327 <= 0.48`, `mu_min = 2008.7 >= 2000`.
