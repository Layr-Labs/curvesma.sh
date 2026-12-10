# Stage-3 Rank Bridge, `Z[zeta_12]` `fm = 21` `W20` (`H3 = 2.00x`), Monolithic 4-Vec `TG-CSR` & 24-Seed `U25..U28` Ladder (`RANK-BRIDGE.md`)

## 1. Ring-Closed `Z[zeta_12]` Unit-Pivot Merging (`fm = 21`, `W20`) & Bucket Accounting
On BLS12-381 (`r = Phi_12(u) = u^4 - u^2 + 1`, `chi = u mod r`), the `/12` tower automorphism acts by powers of `zeta_12`. Markowitz elimination pivots strictly on the 12 units `+-zeta_12^j` (exact ring closure, zero denominators). Surviving entries map to minimal signed 6-bucket form (`|v| <= 255`; `W_row_cap = 21.02` bills full expanded bucket terms), with `+112 B/row` headers billed in BOTH `mat_tot` and `mat_1` (`mat_owner = 0.17812 EiB`).

## 2. Explicit `2.00x` `H3` Envelope, Three-Tier Rank-Bridge Scope & Monolithic 4-Vec `TG-CSR`
- **Conservative 12-Seed `U27+U28` `2.00x` `W20` Envelope (`H3`, `nbnd = 16`):** Production Stage-3 prices **`2.00x` the worst observed value across all 12 seeds of `U27 + U28` (`W20`)**: `nc_cap = 6.705522e-07`, `nsw_cap = 1.430511e-06` (`3.07x` above `U28 W20` max `4.657e-7`!), `W_row_cap = 21.02`, `nonunit_ub = 0.0932`. Across `U25 -> U26 -> U27 -> U28`, `W20` mean `N_sw/U` decreases monotonically (`1.132e-6 -> 6.283e-7 -> 5.737e-7 -> 4.371e-7`, `-61.4%` across 3 doublings of `U`), `1 - h >= 0.000831` (`U28` min `0.000845 > 0.000800`), `W_row` stays flat at `20.46..20.52 <= 21.02`, `nonunit` drops (`0.106 -> 0.091 -> 0.078 <= 0.0932`), and all `20/20` leaf survival bins strictly exceed 2-core theory.
- **Three-Tier Rank-Bridge Disclosure (Exact Theorems vs Finite Diagnostics vs Declared Mode-A `H-R`/`H-SM`):**
  1. **Exact Conditional Theorems & Clean SGE Hygiene Features (`p_floor = 0.999`):**
     - (`VL-020`) Conditioned on `rank(M) = N` (`H-R`), Schwartz–Zippel on `det(M_top + P M_bot)` (`deg <= 6`) gives `p_fold <= 6 / 2^128 = 2^-125.415`.
     - (`VL-006`) Unit-pivot SGE preserves exact nullity over `F_r` (`rank_loss === 0`).
     - **Joint Multivariate Schwartz–Zippel Over `(P, D_row, X, Z)` (`m = 16384, n = 256`):** With `Y = [S_1..S_4, B Z]` (`Z` i.i.d. uniform `F_r` via 255-bit rejection sampling, `K_rej = 64`, `< 2^-150`) and `X` partitioning `c_live` into `m = 16,384` balanced disjoint blocks with uniform `[0, 2^128)` weights, total joint polynomial degree is `<= 2 * (n*k*(k+2) + m*l^2) <= 2^96.4494` -> **`p_bw_joint <= 2^-31.5506 < 2^-31.0 < 10^-9`** billed inside `audit_cm.py`. Conditioned on `H-SM`, `p_sm <= 6 / r < 2^-252`. Hall/twin-column pruning and `+64`-row surplus reserve provide deterministic SGE hygiene.
  2. **Finite-Scale Diagnostics:**
     - *2-Field Live-Sieved Unselected Real-4-SM Two-Sided NFS E2E Solved via Disjoint-Block `X` BW (`verify_stage3_hx.py`, run live on `{}`):*
       1. `p0 = 1997, r0 = 499, m0 = 564`: `c_live = 44`, `surplus = +6`, `rank_prefold = 44/44`, `rank([M|S_4]) = 47/48`, disjoint-block `X` BW `0` residual, `10/10` BSGS targets.
       2. `p0 = 907, r0 = 151, m0 = 699`: `c_live = 40`, `surplus = +6`, `rank_prefold = 40/40`, `rank([M|S_4]) = 43/44`, disjoint-block `X` BW `0` residual, `10/10` BSGS targets.
     - *Structural Pre-Fold `M`-Rank Checks Over 255-Bit `F_{R_BLS}`:* **`40 / 40`** (`20/20 U25` + `20/20 U27`) + **`3 / 3`** live Docker `U27 W32` matrices (`c_live = 36, 29, 32`) achieve `nullity = 0` before & after fold (`s1014` ablation confirms Hall pruning + `+64`-reserve swap). Explicitly tests structural `M`-rank over `F_{R_BLS}` (NOT real SM columns).
     - *Separate Algebraic & Solver Consistency Tests (Exact Disjoint-Block `X` BW):* `H_39` 4-SM algebraic pipeline (`102` relations at `p0 = 727, r0 = 241`, `72` calls, `0` residual, `5/5` pairs) and concealed-kernel unit test (`42 x 36`, `252` calls, `rank == 3`, `0` residual, disjoint-block `X`, also exposed interactively via `hx_filtsim` in `submission.json`).
  3. **Declared Fixed-Instance Premises (`H-R`/`H-SM`/`H-VL`):** Production-scale `rank(M) = N`, `rank([M|S_4]) = N + 3`, and `H-VL` are declared exploratory-v1 STNFS premises.
- **Monolithic 4-Vec `TG-CSR` (`c_row_chi = 360.0 Ir/vec-row`) & `2 * M4` Generator (`M4 = 2^46`):** `_tg_csr_z12_row_4vec_ls64` (`6.9453 < 7.50` unit, `20.1094 < 21.50` gen, `k5_eff = 8.8048`, residual `346.25 <= 360.0`, combiner `257 Ir`) + `_df_fold_p6_128_and_drow_bls12` (`713 <= 720.0 Ir`) -> `la_u_exact = 103.7175 <= 103.7225`, `gen_2m4_u_exact = 95.1504 <= 95.1554`, CRT `+54.70b`, `287/287` nonzero Garner `k3`, peak RAM **`10.68575 EiB < 16.000 EiB`**.

## 3. Complete 24-Seed `U25..U28` `W6_CLEAN` (`fm = 21`, `W20`) SGE Ladder & `18/24` `--recon=1`
All **24/24** seeds pass `final_surplus == +6`, `cols_lost == 0`, `w_mid === 0`; all **18/24** `--recon=1` runs pass `missing_recon == 0` (`100.0%` exact):

| Rung | Seeds | `fm` | `--recon=1` | Surplus | `1 - h` min | `c_live/U` max (`W20`) | `N_sw/U` mean / max (`W20`) | `W_row` max (`W20`) | `nonunit` max (`W20`) |
|---|---:|---:|---|---|---:|---:|---:|---:|---:|
| `U25` | `6` | `21` | `6/6` (`0` miss) | `all +6` | `0.000838` | `6.557e-07` | `1.132e-06` / `1.281e-06` | `20.70` | `0.10628` |
| `U26` | `6` | `21` | `4/6` (`0` miss) | `all +6` | `0.000841` | `3.278e-07` | `6.283e-07` / `7.153e-07` | `20.46` | `0.09110` |
| `U27` | `6` | `21` | `4/6` (`0` miss) | `all +6` | `0.000831` | `3.353e-07` | `5.737e-07` / `7.153e-07` | `20.52` | `0.07820` |
| `U28` | `6` | `21` | `4/6` (`0` miss) | `all +6` | `0.000845` | `2.384e-07` | `4.371e-07` / `4.657e-07` | `20.46` | `0.07825` |
