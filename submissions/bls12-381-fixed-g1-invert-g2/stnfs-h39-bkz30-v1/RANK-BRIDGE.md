# Stage-3 Rank Bridge, `U20..U33` `coupled_2d_np` 6-Bucket `TG-CSR` (`fm = 21`, `W24`, `H3 = (7.48x, 7.21x)`), Real-Alg Calibration, P4-C DirPtr, Native PFA `F_r`-NTT, Global CRT SM & `S5` RAM (`RANK-BRIDGE.md`)

## 1. Exact 6-Bucket `Z[zeta_12]` Unit-Pivot Merging (`fm = 21`, `W24`, `|v| <= 255`)
On BLS12-381 (`r = Phi_12(u) = u^4 - u^2 + 1`, `chi = u mod r`), the `/12` tower automorphism acts by `zeta_12^j`. Markowitz elimination pivots strictly on the 12 units `+-zeta_12^j` (exact ring closure) and enforces **expanded 6-bucket target `W_tgt = 24.0` (observed `U33` `W_row_exp = 24.023 <= W_row_cap = 24.57`) and `|v_b| <= 255`** across `U20..U33` (`s3_ladder.b85`), with `+112 B/row` headers billed in `mat_tot` and `mat_1` (`mat_owner = 0.12026 EiB`).

## 2. `coupled_2d_np_row_rejection`, 14-Scale `U20..U33` Ladder (`678.0` Cols, `7.48x / 7.21x`), Real-Alg Calibration, Full-vs-Proxy Domination & Shifted-RHS BW (`H-X`)
- **14-Scale `U20..U33` Ladder (`678.0` Cols, `7.48x` / `7.21x`):** Per-row 2D-NP byte-sieve gates + middle-prime band `[0.68, 0.80]` (`M_mid = 163,527`, `h_omit = 249` at `U33`), matched at exact `exc = 0.11` (`log2_Up = 71.669597`). Across `U20..U33` (`34` seeds, `14` recon, `0` col loss, surplus `= 6`), `c_live/U` and `N_sw/U` drop monotonically (`U33` `678.0` cols, retention `0.027274`, `U27–U33` min `0.027118`, S4 floor `0.020000`), billed at **`7.48x` cols (`7.42x` worst) / `7.21x` `N_sw`** (`cap/(mean+2*SE) = 7.368x`, `nc_cap = 5.901558e-07`, `nsw_cap = 1.323305e-06`, `W_row_cap = 24.57`, `nonunit_ub = 0.1200`, `m = 32768, n = 512, nbnd = 32`).
- **Unified `_gen_coupled_2d_np_pool_csr` (`marginal_degree_rescaling_used = False`) + `_sge_z12_core(..., w_tgt=24.0, surplus=6, v_cap=255)`:**
  1. *Symmetric CRT `deg-(4, 4)` (`real_alg_deg44_ru011.b85`, `core`):* `p_0 = 189,659,452,553`, `r_0 = 96,847,879,637`, `U = 156,954`, `R = 17,265`, `u = (2.004, 2.017)`: `0.2682x` cols (`228` vs `850`), `0.2773x` `N_sw` (`4,309` vs `15,538`), `1.0145x` `W_row`, `0` missing recon.
  2. *Both-Sides High-`u` CRT `deg-(3, 3)` (`real_alg_both_hiu.b85`, `core`):* `p_0 = 202,981`, `U = 2,416`, `u = (5.556, 5.439)`: `1.0690x` cols, `1.0794x` `N_sw`, `1.0099x` `W_row`.
  3. *Supplementary `deg-(2, 4)` (`real_alg_u160k.b85`, `U = 160,357`, `hx_filtsim`):* inside `7.48x / 7.21x` across `R/U in [0.10, 0.25]`.
- **Bit-Identical Full-vs-Proxy Domination (`exc = 0.11`, `W24`):**
  1. *Unaggregated Real-Alg (`core`):* `deg-(4,4)` (`130` omitted): `228 < 286 (0.7972)`, `4,309 < 5,593 (0.7704)`, exact full rank `228/228`; `both_hiu` (`474` omitted): `2,015 < 2,049 (0.9834)`, `47,449 < 48,017 (0.9882)`.
  2. *Scaled `coupled_2d_np` (`U = 40960, 49152` `core`; `49152..81920` `diagnostics`/`hx_filtsim`):* `Z[zeta_12]` units drawn once before omission & asserted bit-identical: `< 1.0` domination on `c_live` (`0.9425..0.9753`) & `N_sw` (`0.9437..0.9815`) and full rank via purge + `+64`-row reserve (`U = 40,960 -> 131/135`; `U = 49,152 -> 164/174`).
- **Native PFA `F_r`-NTT (`2^31*10177`, ZERO CRT) & P4-C DirPtr SpMV (`c_row_chi = 330.0`):** Good-Thomas PFA (`10177 -> 32768 | R_BLS - 1`), `_mont4_rbls_opt` (`157 Ir`), `_fr_mat_mac9_bls12` (`78 <= 80 Ir/mac`) -> `gen_2m4_u_exact = 88.8634 <= 88.8664`, `pm_owner_M4 = 2.18197 EiB`. P4-C DirPtr (`6.125/19.50 Ir`, `k5_eff = 8.0620`, combine `228 <= 330.0`, fold `456 <= 465.0`) -> `la_u_exact = 98.7594 <= 98.7624`, peak **`13.01189 EiB < 16.000 EiB`**.
- **Shifted-RHS BW (`Y = [S_1 + B Z_1, ..., S_4 + B Z_4, B Z_5..n]`) & `H_N = O_N * K_N` (`H-X`):** With `N <= N_cap = 2,216,486,936,049,758` (`2^50.9772`, `m = 32,768, n = 512`), sample `P in {0..2^128-1}^{N x 6}`, `D_row in (F_r^*)^N`, strided disjoint-block `X` (`b(j) = j mod m`, `x_j in {1..2^128-1}`, `16 B`/col, `65 Ir`/col), and `Z in F_r^{N x n}` (`K_rej = 64 -> p_rej_ZD < 2^-158`): `B = D_row(M_top + P M_bot)`, `S_fold = D_row(S_top + P S_bot)`. Under `H-R`, `p_fold <= 6 / 2^128`. Under `H-X` (`det(O_N), det(K_N) != 0`), `D_O + D_K = 9,745,267,698,647,952,891,021,587,844` (`2^92.9768`) gives **`p_bw_joint <= 2^-35.0232 < 10^-10`** (fixed-`B` `<= 2^-77.0228`). Verified live on `W24` matrices (`deg-(4,4)` `228/228`, `U = 40,960` `131/131`), `PM-Basis` (`N = 36, 35`), 2-field real-4-SM E2E (`p0 = 1997, 907`), and `40 / 40` + `3/3` mod-`R_BLS` rank checks (`+64` reserve).

## 3. Complete 14-Scale `U20..U33` `coupled_2d_np` (`fm = 21`, `W24`, 6-Bucket `|v| <= 255`) Ladder
| Rung | `fm` | Surplus | `1 - h` min | Active Cols | `c_live/U` max | `N_sw_exp/U` mean / max | `W_row_exp` max | `nonunit_exp` max | `max|v|` |
|---|---:|---|---:|---:|---:|---:|---:|---:|---:|
| `U20` | `21` | `all +6` | `0.021076` | `26.7` | `2.766e-05` | `4.514e-05` / `5.054e-05` | `26.636` | `0.09968` | `8` |
| `U21` | `21` | `all +6` | `0.022117` | `31.0` | `1.574e-05` | `2.829e-05` / `3.004e-05` | `24.871` | `0.08625` | `8` |
| `U22` | `21` | `all +6` | `0.025043` | `38.3` | `9.537e-06` | `1.772e-05` / `1.860e-05` | `25.111` | `0.08352` | `8` |
| `U23` | `21` | `all +6` | `0.025369` | `46.7` | `5.960e-06` | `1.109e-05` / `1.156e-05` | `24.542` | `0.08871` | `10` |
| `U24` | `21` | `all +6` | `0.026143` | `55.7` | `3.517e-06` | `6.795e-06` / `7.212e-06` | `24.440` | `0.08302` | `11` |
| `U25` | `21` | `all +6` | `0.026682` | `78.0` | `2.384e-06` | `4.699e-06` / `4.858e-06` | `24.451` | `0.07776` | `11` |
| `U26` | `21` | `all +6` | `0.026607` | `102.0` | `1.669e-06` | `3.025e-06` / `3.278e-06` | `24.337` | `0.08821` | `14` |
| `U27` | `21` | `all +6` | `0.027124` | `124.5` | `9.909e-07` | `1.956e-06` / `2.034e-06` | `24.145` | `0.08345` | `11` |
| `U28` | `21` | `all +6` | `0.027118` | `154.0` | `5.811e-07` | `1.220e-06` / `1.241e-06` | `24.142` | `0.08637` | `10` |
| `U29` | `21` | `all +6` | `0.027260` | `200.5` | `3.781e-07` | `8.009e-07` / `8.084e-07` | `24.098` | `0.08502` | `14` |
| `U30` | `21` | `all +6` | `0.027244` | `263.0` | `2.505e-07` | `5.378e-07` / `5.448e-07` | `24.132` | `0.08944` | `13` |
| `U31` | `21` | `all +6` | `0.027253` | `357.0` | `1.686e-07` | `3.728e-07` / `3.767e-07` | `24.068` | `0.09339` | `18` |
| `U32` | `21` | `all +6` | `0.027288` | `490.5` | `1.171e-07` | `2.591e-07` / `2.608e-07` | `24.037` | `0.09679` | `16` |
| `U33` | `21` | `all +6` | `0.027274` | `678.0` | `7.951e-08` | `1.834e-07` / `1.835e-07` | `24.023` | `0.10167` | `14` |

## 4. Production Global Schirokauer Virtual-Log Bridge (`H-SM / H-VL`), Witt–Frobenius CRT & `rank([M | S_full]) = N + 3` (`H-R`)
1. **Unramifiedness & `v_r(p^12 - 1) = 1` (`audit_algebra.py`):** `H_39` (`O_{H_39} = Z[y]`, `disc = 1,601,613`), `K_g = H_39(X)/(X^3 - u*w_1)` (`r_2 = 12`), `K_f = H_39(X)/(X^9 - w_1*X^6 + w_1*X^3 - w_1)` (`r_2 = 36`), `gcd(r, disc(O_g)*disc(O_f)) = 1`, `v_r(p^12 - 1) = 1`, `gcd(r, e_cof) = 1`, `chi = p mod r`.
2. **Global Hensel CRT `mod r^2`, Exponents (`eps_g = r^12 - 1`, `eps_f = r^36 - 1`) & Witt–Frobenius:** `H_39 == h_lin_2 * h_4_2 mod r^2`; above `r`, `g` splits `[3]` / `[1,1,1]`, `f` splits `[9]` / `[9]`, giving global `eps_g = r^12 - 1, eps_f = r^36 - 1` and `Lambda_P(z) == ((phi^{-1}(z^r) - z)/r) * z^{-1} mod r` (`1` `r`-th power/place, live on 255-bit `R_BLS` & exact on `r_0 = 241`; `schirokauer_4col_crt = 84.2908` u).
3. **`P_chi` (`2` on `K_g`, `6` on `K_f`) & `4` Compressed Columns (`3` on `f`, `1` on `g`):** `tau(y) = sigma(y), tau(X) = w_1^2 X` gives `chi`-unit dims `3` and `1`; uniform `(W_f, W_g) in F_r^{3x6} x F_r^{1x2}` compresses to `4` columns (`0` fails on `r_0 = 241`, `5/5` targets, `62/62` `K_f` fit).
4. **`H-SM / H-VL` & `H-R` + Blinding Cancellation:** Assuming `r nmid h(K_f) h(K_g)`, full `chi`-unit ranks `(3, 1)`, and `rank(M) = N, rank([M | S_full]) = N + 3` (`H-R`), random `(W_f, W_g)` gives `dim ker([M | S]) = 1` with prob `>= 1 - 6/r` (`p_sm = 6 / R_BLS`). Fresh blinding `e in [1, r-1]` on every boot draw cancels the single nonzero scale identically in `b = vlog(z) * vlog(h)^{-1} mod r`.

## 5. Peak-Live Memory Architecture & Level-Wise RAM Schedule (`S5`)
Every owner stays `< 16.000 EiB/owner` (`2^64 B`), Stage-4 Band-1 `< 8.0 EiB` (`2^63 B`), machine total `<= 2^94 B` (checked in exact integer bytes in `certify_bounds.py`):
- **Stage-1 Epoch Tile & 48-Bit 2D-NTT3 (`B_f = 80.25, B_g = 79.75`, `> +7.0b` CRT headroom):** B1 owner = `2.3442 EiB`; unified S1 peak (`leaf = 11` + `4.00 EiB` tile) = **`5.7812 EiB < 16.000 EiB`** (`global <= 2^94 B`).
- **Stage-3 9-Class Owner RAM (`U33 W24`, `H3 = 7.48x`):** `dense_owner = 13.01189 EiB` | `recon_owner = 6.31136` | `purge_owner = 4.96730` | `merge_owner = 5.60865` | `proj_owner = 3.96804` | `pm_owner_M4 = 2.18197` | `seq_owner = 1.00751` | `mat_owner = 0.12026` | `gen_vec_owner = 0.06297` (peak **`13.01189 EiB < 16.000 EiB`**, global `2^81.8278 B << 2^94 B`).
- **Stage-4 `PT-3D DESCBK` B1 RAM:** `R <= 96`, `max_b1_ram <= 2^62.9550 B < 2^63 B = 8.0 EiB`.

## 6. Mechanistic `H3` Transfer Rationale & Epistemic Scope
Under exact `exc = 0.11` and `W_tgt = 24`, `c_live / U` decays monotonically across all `14` octaves `U20..U33` (`2.54e-5 -> 7.89e-8`) with `U33` retention `0.027274` (`U27–U33` min `0.027118`, S4 floor `0.020000`), while flat `7.48x` / `7.21x` pricing absorbs no further decay past `2^33`. Complementary irreducible CRT `deg-(4, 4)` (`0.27x` at exact `R/U = 0.11`) and `deg-(3, 3)` (`1.07x` at high `u`) plus bit-identical full-vs-proxy domination motivate `H3` as an explicit exploratory-v1 scaling premise at `U = 2^71.67` (not a full-production proof).
