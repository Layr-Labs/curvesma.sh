# Stage-3 Rank Bridge, 9-Scale `U21..U29` 6-Bucket `Z[zeta_12]` `TG-CSR` (`fm = 21`, `W24`, `H3 = 4.00x`) & Shifted-RHS Block Wiedemann (`RANK-BRIDGE.md`)

## 1. Exact 6-Bucket `Z[zeta_12]` Unit-Pivot Merging (`fm = 21`, `W24`, `|v| <= 255`)
On BLS12-381 (`r = Phi_12(u) = u^4 - u^2 + 1`, `chi = u mod r`), the `/12` tower automorphism acts by powers of `zeta_12`. Markowitz elimination pivots strictly on the 12 units `+-zeta_12^j` (exact ring closure, zero denominators) and enforces the **exact expanded 6-bucket row weight `W_row_exp` and strict per-bucket `|v_b| <= 255` guard** on every merge (`max|v| <= 12 << 255` across all 9 scales `U21..U29`), with `+112 B/row` headers billed in BOTH `mat_tot` and `mat_1` (`mat_owner = 0.21583 EiB`).

## 2. Explicit `4.00x` `H3` Envelope over `U29` (`536.9M`), Shifted-RHS BW Regularity (`H-X`) & Live Diagnostics
- **Conservative `4.00x` `U29 W24` Envelope (`H3`, `nbnd = 16`):** Across all 9 dyadic scales `U21 -> U29` (`26` seeds, `19/26` `--recon=1` including `U29`, `0` `cols_lost`, `0` `missing_recon`), BOTH `c_live/U` (`8.106e-6 -> 1.807e-7`) and expanded `N_sw_exp/U` (`1.637e-5 -> 3.874e-7`) decrease **strictly monotonically** at every single doubling, while `1 - h >= 0.000813` (`U29` min `0.000854 > 0.000800`). Production Stage-3 prices **`4.00x` the worst `U29 W24` seed**: `nc_cap = 7.376076e-07`, `nsw_cap = 1.616776e-06`, `W_row_cap = 24.74`, `nonunit_ub = 0.092` -> `la_u_exact = 100.7326 <= 100.7376`, `gen_2m4_u_exact = 91.8285 <= 91.8335` (`M4 = 2^46`, CRT `+54.70b`, peak owner **`11.96568 EiB < 16.000 EiB`**).
- **Exact Conditional Bounds (`VL-020`, `VL-006`), Shifted RHS `Y = [S_1 + B Z_1, ..., S_4 + B Z_4, B Z_5..n]`, & Canonical `N x N` Leading Square Minor `H_N = O_N * K_N` (`H-X`):**
  Let `N = c_live`, `m = 16384`, `n = 256`, `k = ceil(N / n)`, `l = ceil(N / m)`. Set `B = D_row * (M_top + P * M_bot)`, draw `Z = [Z_1, ..., Z_n] in F_r^{N x n}`, form shifted structured RHS `Y = [S_1 + B Z_1, ..., S_4 + B Z_4, B Z_5, ..., B Z_n]` (an affine bijection of `Z` whenever `B` is invertible under `H-R`), and partition `{1..N}` into `m` disjoint blocks for `X`. Because the full `(m*l) x (n*k)` block Hankel matrix `H_{l,k} = O_l * K_k` factors through `F_r^N` (and is rectangular or rank-deficient whenever `m*l > N` or `n*k > N`), we restrict to the **canonical `N x N` leading square minor** `H_N = O_N * K_N` where `O_N = O_{l, [1..N]}` consists of the first `N` rows of `O_l` and `K_N = K_{k, [:, 1..N]}` consists of the first `N` columns of `K_k` (well-defined for EVERY `N >= 1` with zero divisibility assumption on `N`). Row `r` of `O_N` has degree `2*floor(r/m) + 1 <= 2*(l-1) + 1` -> `deg(det(O_N)) <= m * l^2`; col `c` of `K_N` has degree `2*floor(c/n) + 3` -> `deg(det(K_N)) <= n * k * (k + 2)`. Conditioned on `H-R` and declared Block-Wiedemann regularity premise `H-X` (`det(H_N) = det(O_N) * det(K_N) !== 0` over `F_r[P, D_row, X, Z]`), multivariate Schwartz–Zippel proves `p_bw_joint <= 2^-31.2756 < 2^-31.0 < 10^-9`, and `det(H_N) != 0` immediately forces `rank(O_l) = rank(K_k) = rank(H_{l,k}) = N`; paired with `p_fold <= 6 / 2^128` and `p_sm <= 6 / r < 2^-252` conditioned on `H-SM`, any residual mismatch triggers an independent redraw as a costed recovery fallback (`< 10^-9` expected work, absorbed in the LA ledger margin).
- **Live Stage-3 Diagnostics (`verify_stage3_hx.py`, `certify_bounds.py`):**
  - *Shifted-RHS `m = 12 > n = 8 > s_sm = 4` Recursive `PM-Basis`, Live `N x N` Square Minor `H_N`, & Zero-SM Negative Control:* Verified live at BOTH `N = 36` (`36 x 40` Hankel -> `rank(H_36) == 36`, `0` residual, balanced degrees `[4,4,4,4,5,5,5,5]`; unshifted `S = 0` blows up to `Dmax = 8 > k`) AND non-divisible `N = 35` (`m = 12, n = 8` neither divides `35`; `rank(H_35) == 35`).
  - *2-Field Live-Sieved Unselected Real-4-SM E2E:* `p0 = 1997, r0 = 499` (`c_live = 44`, `10/10` BSGS) & `p0 = 907, r0 = 151` (`c_live = 40`, `10/10` BSGS).
  - *Structural Mod-`R_BLS` `M`-Rank Checks & 6-Bucket `filtsim_z12`:* `40 / 40` (`U25`/`U27`) + `3 / 3` live Docker `U27 W32` exact 255-bit mod-`R_BLS` matrices (`nullity = 0`, Hall pruning + `+64`-row reserve), plus live production-ratio `R / U = 0.060` 4-rung `U = 16,384..131,072` 6-bucket `|v| <= 255` `Z[zeta_12]` SGE (`final_surplus == 6`, `missing_recon == 0`).
  - *Monolithic 4-Vec `TG-CSR` (`c_row_chi = 360.0 Ir/vec-row`):* `_tg_csr_z12_row_4vec_ls64` (`6.9453 < 7.50` unit, `20.1094 < 21.50` gen, `k5_eff = 8.788`, residual `346.25 <= 360.0`, combiner `257 Ir`) + `_df_fold_p6_128_and_drow_bls12` (`713 <= 720.0 Ir`).

## 3. Complete 9-Scale `U21..U29` `W6_80_81_e060` (`fm = 21`, `W24`, 6-Bucket `|v| <= 255`) Ladder
All **26/26** seeds pass `final_surplus == +6`, `cols_lost == 0`, `w_mid === 0`, `max|v| <= 12 << 255`; all **19/19** `--recon=1` runs pass `missing_recon == 0`:

| Rung | Seeds | `fm` | `--recon=1` | Surplus | `1 - h` min | `c_live/U` max (`W24`) | `N_sw_exp/U` mean / max (`W24`) | `W_row_exp` max | `nonunit_exp` max | `max|v|` |
|---|---:|---:|---|---|---:|---:|---:|---:|---:|---:|
| `U21` | `3` | `21` | `3/3` (`0` miss) | `all +6` | `0.000850` | `8.583e-06` | `1.637e-05` / `1.669e-05` | `24.333` | `0.08468` | `8` |
| `U22` | `3` | `21` | `3/3` (`0` miss) | `all +6` | `0.000723` | `5.245e-06` | `1.001e-05` / `1.121e-05` | `25.000` | `0.08340` | `8` |
| `U23` | `3` | `21` | `3/3` (`0` miss) | `all +6` | `0.000693` | `2.146e-06` | `4.212e-06` / `5.245e-06` | `24.933` | `0.10829` | `10` |
| `U24` | `3` | `21` | `3/3` (`0` miss) | `all +6` | `0.000801` | `9.537e-07` | `1.967e-06` / `2.027e-06` | `25.147` | `0.11206` | `10` |
| `U25` | `3` | `21` | `3/3` (`0` miss) | `all +6` | `0.000822` | `4.768e-07` | `9.437e-07` / `1.013e-06` | `26.000` | `0.16048` | `8` |
| `U26` | `3` | `21` | `1/3` (`0` miss) | `all +6` | `0.000834` | `2.980e-07` | `5.563e-07` / `6.109e-07` | `24.927` | `0.12133` | `10` |
| `U27` | `3` | `21` | `1/3` (`0` miss) | `all +6` | `0.000813` | `2.682e-07` | `4.868e-07` / `5.215e-07` | `24.810` | `0.09109` | `10` |
| `U28` | `3` | `21` | `1/3` (`0` miss) | `all +6` | `0.000833` | `2.198e-07` | `4.135e-07` / `4.396e-07` | `24.373` | `0.08017` | `12` |
| `U29` | `2` | `21` | `1/2` (`0` miss) | `all +6` | `0.000854` | `1.844e-07` | `3.874e-07` / `4.042e-07` | `24.236` | `0.07695` | `8` |

## 4. Peak-Live Memory Architecture & Level-Wise RAM Schedule (`S5`)

Every stage and owner class stays strictly below **`16.000 EiB/owner`** (`2^64 B`) in the flat-RAM model, with Stage-4 Band-1 `< 8.0 EiB` (`2^63 B`), simultaneous machine total `<= 2^94 B`, zero MMU/TTBR remapping, and zero cross-owner `ld64b`/`st64b` (checked in exact integer bytes inside `certify_bounds.py`).

- **Stage-1 Epoch Tile (`S_ep = 2^89 B`, `2^27` owners x `4.0000 EiB/owner`) & Baked Polar Band-1 (`p_lat = 55.5`, `Kr = 128, Ka = 32`):** Local sieve tile (`4.0000 EiB`) + per-owner `256 B/orbit` metadata + `4 MiB` scratchpad; global Stage-1 footprint `2^89.0022 B <= 2^94 B`; Baked Polar Band-1 peak owner RAM = **`0.9962 EiB < 16.000 EiB`**. Pigeonhole DirRX (`_pt3d_row_disp_pigeonhole_bls12` + `_pigeonhole_drain_sweep_w6` `dmb ish` + owner-local `_rx_apply_u256_ls64_baked`) enforces synchronous handoff with `0` cross-owner `ld64b`/`st64b`.
- **Forced `48`-Bit Admissible `27 * 2^48` 2D-NTT3 RAM Schedule (`B_f = 80.0`, `B_g = 81.0`, `prod = 2^182.5993`, `+7.0143b` min CRT headroom):**

| Side / Tree (`P_own = 2^21`, `w_bits = 48`) | CRT Headroom | Dedicated Peak (`EiB`) | Unified w/ `4.00 EiB` Epoch Tile | Status |
|---|---:|---:|---:|---|
| `B_f = 80.0` (`L = 68`, `leaf = 9`) | `+7.0143b` | `1.4442` | `5.4442` | **PASS `< 16.000 EiB`** |
| `B_g = 81.0` (`L = 69`, `leaf = 9`) | `+7.0143b` | `2.9215` | `6.9215` | **PASS `< 16.000 EiB`** |
| `B_g = 81.0` (`L = 69`, `leaf = 11`, true S1 peak) | `+7.0143b` | `3.3902` | **`7.3963`** | **PASS `< 16.000 EiB`** |

- **Stage-3 9-Class Owner RAM (`M4 = 2^46`, `U29 W24 H3 = 4.00x`, `nbnd = 16`, `+112 B/row` Header):** `dense_owner` = **`11.96568 EiB`** (peak `< 16.000 EiB`) | `recon_owner` = `6.11824 EiB` | `merge_owner` = `4.50275 EiB` | `purge_owner` = `3.97244 EiB` | `proj_owner` = `3.66384 EiB` | `pm_owner_M4` = `1.78529 EiB` | `seq_owner` = `0.92312 EiB` | `mat_owner` = `0.21583 EiB` | `gen_vec_owner` = `0.11539 EiB` (global sum `2^81.5595 B << 2^94 B`).
- **Stage-4 `PT-3D DESCBK` Single-Owner Band-1 RAM (`< 8.0 EiB`):** Every Stage-4 `11D+5D` Band-1 tile fits inside one single owner's local memory (`R <= 96`, `max_b1_ram <= 2^62.9550 B < 2^63 B = 8.0 EiB`, `0` cross-owner transfers). Band-2 16D `PT-3D` and 16D Guillevic Bareiss LLL fit in `< 1 GiB`.
