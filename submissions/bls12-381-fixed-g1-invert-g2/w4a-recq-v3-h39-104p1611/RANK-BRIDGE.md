# Stage-3 Rank Bridge, Explicit `H3`/`H-R`/`H-X` Scaling, 4-SM Direct-Fold BW & Honest `fm = 0` Ladder (`RANK-BRIDGE.md`)

## 1. Explicit `H3` Filtering Extrapolation, `H-R`/`H-X` Production Rank Bridge & 4-SM Direct-Fold BW
Given the filtered rectangular system `[M_rect | S_rect]` of `N_all = N + 6` rows (`surplus = 6` excess rows over `N` prime columns, plus **4 Schirokauer columns** `S_rect`), split `M_rect = [M_top; M_bot]` and `S_rect = [S_top; S_bot]`.
Choose a bounded random fold `P in [1, 2^128)^{N x 6}` (with per-row 6-bit sign mask) and random invertible diagonal `D_row in (F_r^*)^N`.
The square `N x N` folded operator `A_fold = D_row * (M_top + P * M_bot)` is applied strictly as a black box (`1` SpMV + 6-row fold + `D_row`; never formed explicitly).

- **Explicit `H3` Filtering Extrapolation Mechanism (`U24..U28` -> `U = 2^73.612515`):**
  1. *Finite-`U` Harmonic Dilution & Monotone Percolation (`1 - h` increasing):* At fixed `exc = 0.14` (`filter_mode = 0`, `ret_mult === 1.0000`), smaller `U` suffers stronger finite-`U` harmonic truncation of low-weight prime-ideal incidence, making small `U` strictly *harder* to percolate than production `U = 2^73.612515`. Accordingly, `e14` transitions from subcritical (`U20: -3, U22: -13`) to supercritical (`U24..U28: +6` on every seed), with `1 - h` increasing strictly monotonically (`0.000807 -> 0.001367 -> 0.002031 -> 0.002313 -> 0.002631`, verified live in `verify_stage3_hx.py`), while `N_sw / U` decreases monotonically (`7.87e-6 -> 1.87e-6 -> 5.25e-7 -> 5.16e-7 -> 2.38e-7`) as clique-trimming to `texc = 6` + Markowitz merging + Cascade-FVS L-LA isolate the dense inner core.
  2. *Conservative Multi-Seed `U27/U28` Envelope (ZERO fragile 2-seed `U28` row-weight extrapolation):* Because `U28` (`2` seeds) merges down to small finite cores, production Stage-3 is **NOT** priced at `U28` alone; instead it uses the **strict 6-seed `max(U27, U28)` envelope** (`nc_cap = 3.688575e-07`, `nsw_cap = 5.163791e-07`, `W_row_cap = 24.0`, `nonunit_ub = 0.79551`, `> 2.0x` above `U28` max on BOTH matrix size and row weight; companion `e18` uses the uniform 7-seed `max(U27, U28)` envelope). Finite-scale `U24..U28` -> `U = 2^73.612515` extrapolation remains an explicit exploratory-v1 `H3` premise.
  3. *Strict 2-Core Survival (`K_p >= 2`) & 2-Core `reconstructlog` Undo:* After BW recovers virtual logs on `c_live`, reverse back-substitution through `L_rec`, `merge_stack`, and `repurge_stack` recovers **every 2-core column (`K_p >= 2`)** without relying on singleton recovery (`missing_recon == 0` across all `27/27` `--recon` runs, matching strict 2-core `_theta(t) = 1 - (1 + v) * exp(-v)` in Stage 4!). Reverse back-substitution costs `<= 1,000 Ir/rel` (covered with `> 36x` margin inside `filtering_and_misc = 87.6261` u = `36,000 Ir/rel`) and fits inside `recon_owner < 16.000 EiB`.
- **Explicit `H-R` & `H-X` Production Rank Specification (Proved | `H-R`, `H-X`):**
  - **`H-R` (Relation-Matrix Rank Premise):** Post-filtering `(N + 6) x (N + 4)` matrix `[M_rect | S_rect]` over 255-bit `F_r` satisfies `rank(M_rect) = N` and `rank([M_rect | S_rect]) = N + 3` (1D virtual-log kernel line), with `<= 2 / R_BLS` Schirokauer injectivity loss under `H-SM`.
  - **Conditional Direct-Fold & Block Wiedemann (`H-X`) + Costed Full-Rank Recovery Fallback:** Given `rank(M_rect) = N`, the determinant `det(M_top + P M_bot)` is a non-zero polynomial of total degree `<= 6` in the entries of `P in [1, 2^128)^{N x 6}`; by Schwartz-Zippel, `P(det(A_fold) == 0) <= 6 / 2^128 = 2^-125.415`. Conditional on `det(A_fold) != 0` and **`H-X`** (that random block projection `X` and `D_row` yield a full-rank Krylov/Hankel generator of degree `<= L_bm` at `m = 16384, n = 256`), Kaltofen-Villard / Coppersmith Block Wiedemann fails with single-run probability `<= 4 * c_live / 2^128 = 2^-73.7579`. **Costed recovery fallback:** if `A_fold` drops rank or single-run BW fails, resample `(P, D_row)` and rerun (expected rerun overhead `< 2^-73 * W_LA`, strictly covered by the `+0.005` bit upward row margin).
- **Algebraic & Solver Pipeline Consistency Tests (Explicitly NOT Validation of Production Scaling/Rank):**
  - *4-SM Algebraic Pipeline Consistency Test (`verify_stage3_hx.py::verify_direct_fold_unplanted_algebraic_4sm`):* Uses `102` real `H_39` algebraic relations (`p0 = 727, r0 = 241`), retaining `4` genuine SM cols + `8` independent `g`-FB cols + `1` BSGS `G_T` `-dl` col (`N = 9` base + `6` surplus = `15` folded rows), running black-box `m = 4, n = 4` BW (`72` calls to `apply_A_fold`, `0` residual on all `102` relations, `5/5` `(a, b)` pairs verified). This verifies exact 4-SM Direct-Fold algebraic mechanics and zero-residual recovery, NOT production `U = 2^73.612515` filtering scaling or rank.
  - *Concealed-Kernel Solver Unit Test (`verify_stage3_hx.py::verify_direct_fold_4sm_bw_concealed_solver`):* `42 x 40` folded system (`112` black-box calls, `rank(M_bot*V + S_bot) == 3`, `rank(M_rect*V + S_rect) == 3`, `0` residual on all `42` pre-fold rows).

## 2. Fused Zero-Glue Kernel Cost, Caller Breakdown & Consistent `2 * M4` NTT4 Generator
- **4 Signed SpMV Runs (`+1, -1, +c, -c`):** Biased 5-limb accumulators (`init = 2^32 * R_BLS`), `6.375 <= 6.40 Ir/vec-entry` (unit) and `21.00 Ir/vec-entry` (general). `c_row_chi = 450.0 Ir/row` explicitly budgets accumulator init (`~24 Ir`), 4-run headers/tails (`~120 Ir`), canonical 5-limb -> 4-limb `y_row mod R_BLS` reduction (`~180 Ir`), and sign-mask/`D_row` pointer prep (`~36 Ir`).
- **Single-Call Fused Fold + Reduction + `D_row`:** `_df_fold_p6_128_and_drow_bls12` runs in **`711 Ir/row` exact constant time** (billed **`720.0 Ir/row`**).
- **Consistent `2 * M4` Power-of-2 NTT4 Generator (`M4 = 2^47` at `e14`, `2^46` at `e18`):** Both generator recurrence cost (`gen_2m4 = 92.8608 <= 92.8659` at `e14`; `91.8283` at `e18`) and PM-basis owner RAM (`3.4066 EiB` at `e14`) use the exact same padded transform length **`M4`**. Corrected `4x` middle-limb + `m = 16384` matrix-poly CRT headroom is **`+53.70` bits** (`e14`, `M4 = 2^47`) and **`+54.70` bits** (`e18`, `M4 = 2^46`). Live mixed-radix `2^5 * 3^2 = 288` NTT3/CRT reconstruction over the unified `27 * 2^48` NTT3 primes is verified bit-exact on 80-bit random coefficients with **`287 / 287` nonzero 3rd Garner digits (`k3 != 0`)** in `verify_stage3_hx.py`.

## 3. Bias-Free `fm = 0` `U18..U28` `H_39` Ladder (Honest Per-Seed Surplus) & `--recon` Provenance
Every rung uses unfiltered `filter_mode = 0` (`ret_mult === 1.0000`, `keep_frac === 1.0`). Actual observed per-seed `final_surplus` values are reported verbatim below: subcritical small-scale rungs (`e14 U20: -3, U22: -13`; `e18 U18: -15, -14`) are retained honestly, while EVERY supercritical rung (`e14 U24..U28`; `e18 U20..U28`) achieves `final_surplus == +6` on every seed.

- **Honest `--recon` Provenance (`4/4` Primary `e14 fm = 0` + `27/27` Multi-Point Archive):**
  - **Primary `H39_82_82_e14 fm = 0`:** **`4/4`** runs (`U25` seeds `202, 303` and `U26` seeds `101, 202`) verify `exact_match_pct == 100.0`, `missing_recon == 0`, `n_mismatches == 0`, `n_row_eq_errors == 0`, and `final_surplus == +6`. Neither primary `U28` run enabled `--recon`.
  - **Extended Archive:** `2/2` diagnostic `H39_82_82_e18 fm = 0` (`U25, U26`) plus `21/21` auxiliary operating-point/filter-mode runs (`27/27` total) also verify `100.0%` exact reconstruction with `0` missing and `0` mismatches.

### Primary `H39_82_82_e14` (`fm = 0`, `B = (82, 82)`, `exc = 0.14`)
| Rung | Seeds | `fm` | `ret_mult` | Observed Per-Seed Surplus | `1 - h` min | Peak Owner RAM (`EiB`) |
|---|---:|---:|---:|---|---:|---:|
| `U20` | `1` | `0` | `1.0000` | `-3` (subcrit) | `0.000654` | `subcrit` |
| `U22` | `1` | `0` | `1.0000` | `-13` (subcrit) | `0.000063` | `subcrit` |
| `U24` | `1` | `0` | `1.0000` | `+6` (supercrit) | `0.000807` | `9.46038` |
| `U25` | `3` | `0` | `1.0000` | `+6, +6, +6` (supercrit) | `0.001367` | `9.82223` |
| `U26` | `2` | `0` | `1.0000` | `+6, +6` (supercrit) | `0.002031` | `10.98582` |
| `U27` | `4` | `0` | `1.0000` | `+6, +6, +6, +6` (supercrit) | `0.002313` | `11.94497` |
| `U28` | `2` | `0` | `1.0000` | `+6, +6` (supercrit) | `0.002631` | `10.90179` |

### Sensitivity `H39_82_82_e18` (`fm = 0`, `B = (82, 82)`, `exc = 0.18`)
| Rung | Seeds | `fm` | `ret_mult` | Observed Per-Seed Surplus | `1 - h` min | Peak Owner RAM (`EiB`) |
|---|---:|---:|---:|---|---:|---:|
| `U18` | `2` | `0` | `1.0000` | `-15, -14` (subcrit) | `0.002162` | `subcrit` |
| `U20` | `2` | `0` | `1.0000` | `+6, +6` (supercrit) | `0.003380` | `subcrit` |
| `U22` | `2` | `0` | `1.0000` | `+6, +6` (supercrit) | `0.005915` | `subcrit` |
| `U24` | `2` | `0` | `1.0000` | `+6, +6` (supercrit) | `0.006891` | `11.03716` |
| `U25` | `4` | `0` | `1.0000` | `+6, +6, +6, +6` (supercrit) | `0.007191` | `9.93365` |
| `U26` | `2` | `0` | `1.0000` | `+6, +6` (supercrit) | `0.007502` | `8.5938` |
| `U27` | `4` | `0` | `1.0000` | `+6, +6, +6, +6` (supercrit) | `0.007770` | `10.97406` |
| `U28` | `3` | `0` | `1.0000` | `+6, +6, +6` (supercrit) | `0.008028` | `4.92041` |
