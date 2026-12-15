# Stage-3 Rank Bridge, Zero-SGE-Credit `U20..U33` `coupled_2d_np` 6-Bucket `TG-CSR` (`fm = 21`, `W24`, `H3 = (7.48x, 7.21x)`), Real-Alg Calibration, P4-C DirPtr, Native PFA `F_r`-NTT, Global CRT SM & `S5` RAM (`RANK-BRIDGE.md`)

## 1. Exact 6-Bucket `Z[zeta_12]` Unit-Pivot Merging (`fm = 21`, `W24`, `|v| <= 255`)
On BLS12-381 (`r = Phi_12(u) = u^4 - u^2 + 1`, `chi = u mod r`), the `/12` tower automorphism acts by `zeta_12^j`. Markowitz elimination pivots strictly on the 12 units `+-zeta_12^j` and enforces **expanded 6-bucket target `W_tgt = 24.0` (observed `U33` `W_row_exp = 24.023 <= W_row_cap = 24.57`) and `|v_b| <= 255`** across `U20..U33` (`s3_ladder.b85`), with `+112 B/row` headers billed in `mat_tot` and `mat_1` (`mat_owner = 0.46254 EiB`).

## 2. `coupled_2d_np_row_rejection`, Zero-SGE-Credit `U20..U33` Ladder (`678.0` Cols, `7.48x / 7.21x`), Real-Alg Calibration, Full-vs-Proxy Domination & Shifted-RHS BW (`H-X`)
- **Zero-SGE-Credit Frozen `U33` Caps (`678.0` Cols, `7.48x` / `7.21x`):** Stage 1 runs at `(82.0, 82.0, exc = 0.25, log2_Up = 73.612515)` (`> 2x` relation surplus vs `0.11`), while Stage 3 takes **ZERO SGE credit and ZERO `1 - h` credit**, freezing `nc_cap = 5.9015583e-07`, `nsw_cap = 1.3233046e-06`, `W_row_cap = 24.57`, `nonunit_ub = 0.1200`, and `1 - h = 0.020000` at the verified `exc = 0.11` `U33` ladder (`m = 65536, n = 2048, nbnd = 8`, `M_mid = 163,527`, `h_omit = 249`). Across `U20..U33` (`34` seeds, `14` recon, `0` col loss, surplus `= 6`), `c_live/U` and `N_sw/U` drop monotonically (`U33` `678.0` cols, retention `0.027274`, `U27–U33` min `0.027118`, S4 floor `0.020000`), billed at **`7.48x` cols (`7.42x` worst) / `7.21x` `N_sw`** (`cap/(mean+2*SE) = 7.368x`).
- **Unified `_gen_coupled_2d_np_pool_csr` (`marginal_degree_rescaling_used = False`) + `_sge_z12_core(..., w_tgt=24.0, surplus=6, v_cap=255)`:**
  1. *Symmetric CRT `deg-(4, 4)` (`real_alg_deg44_ru011.b85`, `core`):* `p_0 = 189,659,452,553`, `r_0 = 96,847,879,637`, `U = 156,954`, `R = 17,265`, `u = (2.004, 2.017)`: `0.2682x` cols (`228` vs `850`), `0.2773x` `N_sw` (`4,309` vs `15,538`), `1.0145x` `W_row`, `0` missing recon.
  2. *Both-Sides High-`u` CRT `deg-(3, 3)` (`real_alg_both_hiu.b85`, `core`):* `p_0 = 202,981`, `U = 2,416`, `u = (5.556, 5.439)`: `1.0690x` cols, `1.0794x` `N_sw`, `1.0099x` `W_row`.
  3. *Supplementary `deg-(2, 4)` (`real_alg_u160k.b85`, `U = 160,357`, `hx_filtsim`):* inside `7.48x / 7.21x` across `R/U in [0.10, 0.25]`.
- **Bit-Identical Full-vs-Proxy Domination (`W24`):** (1) Unaggregated real-alg (`core`): `deg-(4,4)` `full_nl = 228 < 286 (0.7972)`, `full_N_sw = 4,309 < 5,593 (0.7704)`, full rank `228/228`; `both_hiu` `2,015 < 2,049 (0.9834)`, `47,449 < 48,017 (0.9882)`. (2) Scaled synthetic `coupled_2d_np` (`U = 40960` at frozen `exc = 0.11` in `core`; `45056..81920` at `exc = 0.25` in `diagnostics`/`hx_filtsim`): bit-identical retained `Z[zeta_12]` coeffs, strict `< 1.0` domination on `c_live` & `N_sw`, exact full rank (`+64` reserve).
- **Native PFA `F_r`-NTT (`2^31*10177`, ZERO CRT) & P4-C DirPtr SpMV (`c_row_chi = 330.0`):** Good-Thomas PFA (`10177 -> 32768 | R_BLS - 1`), `_mont4_rbls_opt` (`157 Ir`), `_fr_mat_mac9_bls12` (`78 <= 80 Ir/mac`) -> `gen_2m4_u_exact = 91.8857 <= 91.8887`, `pm_owner_M4 = 4.48638 EiB`. P4-C DirPtr (`6.125/19.50 Ir`, `k5_eff = 8.0620`, combine `228 <= 330.0`, fold `456 <= 465.0`) -> `la_u_exact = 102.6649 <= 102.6679`, peak **`13.21671 EiB < 16.000 EiB`**.
- **Shifted-RHS BW (`Y = [S_1 + B Z_1, ..., S_4 + B Z_4, B Z_5..n]`) & `H_N = O_N * K_N` (`H-X`):** With `N <= N_cap = 8,522,004,771,575,746` (`2^52.9201`, `m = 65,536, n = 2,048`), sample `P in {0..2^128-1}^{N x 6}`, `D_row in (F_r^*)^N`, strided disjoint-block `X` (`b(j) = j mod m`, `x_j in {1..2^128-1}`, `16 B`/col, `65 Ir`/col), and `Z in F_r^{N x n}` (`K_rej = 64 -> p_rej_ZD < 2^-154`): `B = D_row(M_top + P M_bot)`, `S_fold = D_row(S_top + P S_bot)`. Under `H-R`, `p_fold <= 6 / 2^128`. Under `H-X` (`det(O_N), det(K_N) != 0`), `D_O + D_K = 36,569,376,461,550,748,096,614,292,172` (`2^94.8846`) gives **`p_bw_joint <= 2^-33.1153 < 1.08e-10`** (fixed-`B` `<= 2^-75.0798`). Verified live on `W24` matrices (`deg-(4,4)` `228/228`, `U = 40,960`), `PM-Basis` (`N = 36, 35`), 2-field real-4-SM E2E (`p0 = 1997, 907`), and `40 / 40` + `3/3` mod-`R_BLS` rank checks (`+64` reserve).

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
2. **Global Hensel CRT `mod r^2` & Witt–Frobenius:** `H_39 == h_lin_2 * h_4_2 mod r^2`. Global `eps_g = r^12 - 1`, `eps_f = r^36 - 1`; `z^{r^d} == phi^{-1}(z^r) mod r^2` gives `Lambda_P(z) == ((phi^{-1}(z^r) - z)/r) * z^{-1} mod r` (`1` `r`-th power/place, live on `R_BLS` and bit-exact on `r_0 = 241`; `schirokauer_4col_crt = 87.4181` u).
3. **`P_chi` (`2` on `K_g`, `6` on `K_f`) & `4` Compressed Columns:** `P_chi = (1/12) sum chi^{-j} tau^j`, compressed via uniform `(W_f, W_g)` to `4` columns `S = [W_f P_chi Lambda_f | -W_g P_chi Lambda_g]` (`0` failures on `r_0 = 241`, `5/5` targets, `62/62` `K_f` fit).
4. **Exploratory `H-SM / H-VL`, `H-R` & `recp` Blinding Cancellation:** Under `r nmid h(K_f) h(K_g)`, full `chi`-unit ranks `(3, 1)`, `rank(M) = N`, `rank([M | S_full]) = N + 3`, `dim ker([M | S]) = 1` with prob `>= 1 - 6/r`. Blinding `h = e(P0, Q)` and `z` with fresh `e in [1, r-1]` on every boot draw cancels the single nonzero scale identically in `a = vlog(z) * vlog(h)^{-1} mod r`, returning `P = [a] P0 in G1`.

## 5. Peak-Live Memory Architecture & Level-Wise RAM Schedule (`S5`)
Every owner stays `< 16.000 EiB` (`2^64 B`), Stage-4 Band-1 `< 8.0 EiB` (`2^63 B`), and global total `<= 2^94 B` (exact integer bytes in `certify_bounds.py`):
- **Stage-1 (`B_f = B_g = 82.0`, `c_ntt = 42.75`, `> +7.0b` CRT headroom):** Band-1 owner = `3.2515 EiB`; unified Stage-1 peak (`l9` = `9.9212 EiB`; `l11` + `4.00 EiB` tile = **`10.8665 EiB < 16.000 EiB`**); global `2^89.0043 B <= 2^94 B`.
- **Stage-3 9-Class Owner RAM (PFA `2^31*10177`, Zero-SGE-Credit `U33 W24`, `H3 = 7.48x`, `m = 65536, n = 2048, nbnd = 8`):** `dense_owner` = **`13.21671 EiB`** | `proj_owner` = `7.68733 EiB` | `merge_owner` = `6.12764 EiB` | `recon_owner` = `5.92082 EiB` | `purge_owner` = `5.42568 EiB` | `pm_owner_M4` = `4.48638 EiB` | `seq_owner` = `3.93329 EiB` | `mat_owner` = `0.46254 EiB` | `gen_vec_owner` = `0.24584 EiB` (peak **`13.21671 EiB < 16.000 EiB`**, global `2^84.3533 B << 2^94 B`).
- **Stage-4 `PT-3D DESCBK` Single-Owner Band-1 RAM:** `R <= 96`, `max_b1_ram <= 2^62.9550 B < 2^63 B = 8.0 EiB` (including `4 KiB` sampling state).

## 6. Mechanistic `H3` Transfer Rationale & Epistemic Scope
1. Under fixed `exc = 0.11`, `W_tgt = 24`, `c_live/U` decays monotonically as `O(1/(log U)^alpha)` across `U20..U33` (`2.54e-5 -> 7.89e-8`, retention `0.027274`, `U27–U33` min `0.027118`, S4 floor `0.020000`). Raising Stage-1 excess to `exc = 0.25` increases relation surplus while Stage 3 takes **zero SGE credit and zero `1 - h` credit**, pricing a flat `7.48x` multiple of `U33` with zero further asymptotic decay past `2^33`.
2. Complementary irreducible CRT benchmarks (`deg-(4,4)` `0.27x`, `deg-(3,3)` high-`u` `1.07x`) and bit-identical full-vs-proxy comparisons (`U = 40,960` at frozen `exc = 0.11` in `core`, `U = 45,056..81,920` at `exc = 0.25` in `hx_filtsim`) motivate `H3` as an exploratory-v1 scaling premise (not an unconditional `deg-(72, 24)` proof at `U = 2^73.61`).
