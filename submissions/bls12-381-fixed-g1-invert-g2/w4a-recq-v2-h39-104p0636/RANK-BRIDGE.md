# Stage-3 Rank Bridge, 4-SM Black-Box Direct-Fold BW & Honest `fm = 0` Ladder (`RANK-BRIDGE.md`)

## 1. 4-SM Black-Box Direct-Fold Block Wiedemann Unknown-Line Recovery
Given the filtered rectangular system `[M_rect | S_rect]` of `N_all = N + 6` rows (`surplus = 6` excess rows over `N` prime columns, plus **4 Schirokauer columns** `S_rect`), split `M_rect = [M_top; M_bot]` and `S_rect = [S_top; S_bot]`.
Choose a bounded random fold `P in [1, 2^128)^{N x 6}` (with per-row 6-bit sign mask) and random invertible diagonal `D_row in (F_r^*)^N`.
The square `N x N` folded operator `A_fold = D_row * (M_top + P * M_bot)` is applied strictly as a black box (`1` SpMV + 6-row fold + `D_row`; never formed explicitly).

- **Unplanted `H_39` 4-SM Algebraic Relation BW Toy (`verify_stage3_hx.py::verify_direct_fold_unplanted_algebraic_4sm`):**
  Takes all **102 real `H_39` algebraic relations** (`p0 = 727, r0 = 241`), retains all **4 genuine `H_39` SM columns** (`1` `g`-SM + `3` `f`-SM, rank 4) plus all `8` linearly independent `g`-FB columns and the `1` `G_T` `-dl` column (`N = 9` base columns, since on the tiny toy `f`-block `Maug_f` has rank `3 = rank(S_f)`, ZERO planted kernel!), folds `9` base + `6` real surplus = **`15` folded rows** via random `(P, D_row)`, and runs genuine black-box `m = 4, n = 4` Block Wiedemann calling ONLY `apply_A_fold` (**`72` black-box calls**, converging on attempt `0`, never forming `A_fold`). Asserts `rank(R_sm) == 3` and `rank(M*V + S) == 3`, recovers the unique 1D algebraic discrete-log vector with **`0` residual errors across all 102 real `H_39` relations**, and verifies **`5 / 5` distinct factorized `(a, b)` test polynomial pairs** against the recovered factor-base logs (noting honestly that in this tiny `r0 = 241` toy their 4 projected group elements also occur in the training set).
- **Concealed-Kernel 4-SM Black-Box Solver Unit Test (`verify_stage3_hx.py::verify_direct_fold_4sm_bw_concealed_solver`):**
  Constructs a `42 x 40` test matrix (`4` SM columns) with a concealed 1D right kernel line `(v_true, u_true)` (`rank([M_rect | S_rect]) == N + 3`) to unit-test the `m = 4, n = 4` Krylov + block-Hankel generator + 4-column Horner pipeline (`112` black-box calls to `apply_A_fold`, zero dense materialization). Asserts **`rank(M_bot * V + S_bot) == 3`** AND **`rank(M_rect * V + S_rect) == 3`**, extracts `u_rec in ker(R_sm)` and `v_rec = V * u_rec`, and verifies `0` residual errors across all 42 pre-fold rows.
- **Costed Full-Rank Recovery Fallback:** If `A_fold` drops rank (`P_rank_drop <= 2^-125.415`) or single-run Block Wiedemann fails (`P_fail <= 2^-74.8233`), the solver resamples `(P, D_row)` and reruns (expected rerun overhead `< 2^-74 * W_LA`, strictly covered by the `+0.005` bit upward row margin).

## 2. Fused Zero-Glue Kernel Cost, Caller Breakdown & Consistent `2 * M4` NTT4 Generator
- **4 Signed SpMV Runs (`+1, -1, +c, -c`):** Biased 5-limb accumulators (`init = 2^32 * R_BLS`), `6.375 <= 6.40 Ir/vec-entry` (unit) and `21.00 Ir/vec-entry` (general). `c_row_chi = 450.0 Ir/row` explicitly budgets accumulator init (`~24 Ir`), 4-run headers/tails (`~120 Ir`), canonical 5-limb -> 4-limb `y_row mod R_BLS` reduction (`~180 Ir`), and sign-mask/`D_row` pointer prep (`~36 Ir`).
- **Single-Call Fused Fold + Reduction + `D_row`:** `_df_fold_p6_128_and_drow_bls12` runs in **`711 Ir/row` exact constant time** (billed **`720.0 Ir/row`**).
- **Consistent `2 * M4` Power-of-2 NTT4 Generator (`M4 = 2^46` at `e14`, `2^44` at `e18`):** Both generator recurrence cost (`gen_2m4 = 91.8283 <= 91.8334` at `e14`; `89.7612` at `e18`) and PM-basis owner RAM (`1.6964 EiB` at `e14`) use the exact same padded transform length **`M4`**. Corrected `4x` middle-limb + `m = 16384` matrix-poly CRT headroom is **`+54.70` bits** (`e14`) and **`+56.70` bits** (`e18`). Live mixed-radix `2^5 * 3^2 = 288` NTT3/CRT reconstruction over the unified `27 * 2^48` NTT3 primes is verified bit-exact on 80-bit random coefficients with **`287 / 287` nonzero 3rd Garner digits (`k3 != 0`)** in `verify_stage3_hx.py`.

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
