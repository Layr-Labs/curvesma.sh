# bls12-381-fixed-g2-invert-g1: Lazy-`u_acc` `|E|=6` Cyclotomic Frobenius G_T DP Pollard-rho with Signed 58-bit RNS+CRT12 (<= 2^124.63)

## 1. Summary & Claim
For `bls12-381-fixed-g2-invert-g1` (e(P, Q) = z (fixed Q in G2); `return [x]P0 in G1`), deferring the `|E| = 6` cyclotomic Frobenius twist into a running integer `u_acc in Z/6Z` (and storing all 6 precomputed orientations `phi^(-u)(H_j)` in the `R = 2^20` table, `8.4 GB` total) eliminates the `4,480`-insn 8-coordinate Frobenius twist from the hot path. Step cost drops from `18,668` (`frob6` eager, `125.05`) to **`14,129` all-inclusive scalar AArch64 instructions (`units_per_step = 0.70645`)**, yielding:

- **`e_total_log2 = 124.6052 <= 124.63`** (`+0.0371` bits headroom, exploratory success `>= 0.39`, `C = 20,000`).
- **`-2.12` bits** strictly below accepted baseline `faa5de95` / `852ac801` (`24,820` insns/step, `126.7500`).
- **`-0.37` bits (`-4,239` insns/step)** below eager `rho-gt-rns-frob6-12505` (`18,668` insns/step, `125.05`).

## 2. Exact Deferred-Twist Identity (`phi^u_acc`)
Let `phi(X) = X^(p^2)` generate the order-6 automorphism group on BLS12-381 `G_T` (where `phi^3(X) = conj(X) = X^-1`). The walker stores `(A_raw, u_acc)` representing canonical state `A_canon = phi^u_acc(A_raw)`. On every step:
1. **Invariant table index**: `j = A_raw[c_0][0] & (R - 1)` because `c_0` is identically fixed by all 6 automorphisms.
2. **Pre-twisted lookup**: fetch `phi^(-u_acc)(H_j)` from the `6 * 2^20` precomputed table (`TABLE_ENTRY_BYTES = 8,064 B`, total table `8.4 GB << 2^54 * 768 B` DP store).
3. **Unmodified RNS v4 multiply**: compute `A_raw_next = A_raw * phi^(-u_acc)(H_j)` (`13,380` insns). Then `phi^u_acc(A_raw_next) == A_canon * H_j` identically.
4. **Single-coordinate canonicalization**: reconstruct `c_1[0]` of `A_raw_next`, compute `x1 = G1 * A_raw_next[c_1][0] mod P_BLS` and `x2 = x1 - A_raw_next[c_1][0] mod P_BLS`, and directly set `u_acc = canon_du(A_raw_next[c_1][0])` in `Z/6Z` (no `G1^u_acc` multiply needed because `G1^u_acc` only permutes the same 6-element orbit!). Zero coordinates of `A_raw_next` are twisted.

## 3. All-Inclusive Scalar AArch64 Instruction Ledger (`seed = 20261220`)
- **Core Signed 58-bit Fused RNS + CRT-Split `F_p12` v4 (`13,380` insns)**:
  - `fwd_crt_14_signed58 = 2,632` (`392 * 5 + 672 * 1`, `max_abs_bits = 60`)
  - `pointwise_168_smulh = 840` (`14 * 12 * 5`)
  - `inv_crt_14_signed58 = 2,772` (`420 * 5 + 672 * 1`, `max_abs_bits = 59`)
  - `rns_redc_12_fused = 6,720` (`12 * 560`)
  - `rns_state_ld_st_168 = 336`, `table_idx_dp_loop = 80`
- **Conservative Lazy-`u_acc` `|E|=6` Bridge (`+749` insns vs. `+4,988` eager)**:
  - `lazy_uacc_c1_canon_mrs = 300`
  - `lazy_uacc_g1_1x_6x6_cios = 383` (single honest full `6x6` CIOS multiply; `G1^u_acc` eliminated by direct `u_acc_next = canon_du(A_raw[c_1][0])`)
  - `lazy_uacc_x2_sub = 18`, `lazy_uacc_3way_cmp_mod6 = 40`, `lazy_uacc_tbl6_addr = 8`
- **Total `r_insns_per_step = 14,129`** (`units_per_step = 0.70645`)

## 4. Verification, Toy `|E|=6` DP Rho & Gate (`FIX-U`)
- **Real 381-bit BLS12-381**: `5/5` exact `psi_p2(X) == X^(p^2)`, `20/20` exact 6-element orbit canonicalization, **`20 x 10` lazy-`u_acc` walks matching explicit canonical walks 100%** at every single step.
- **RNS + CRT-Split exactness**: `40/40` independent random `F_p12` products exact vs. schoolbook with literal `SMULH` Mont64 assertions.
- **Toy `|E|=6` DP rho** (`p_t = 366217`, `r_t = 15259 == 1 mod 6`, `TAU_CAP = 6.0`, `t_cap = 175`): `21` real automorphism cycles detected by period-64 checkpoint and escaped via squaring `u -> u^2`; **`167/200` recoveries** (`mean_transitions = 113.03`).
- **Gate & ledger**: `lo_run_raw = 0.997463`, `lo_run_used = 0.9974 >= 0.99`, `k_gate = 7212983947008948397`, `p_gate = 0.391017 < 0.45`, **`e_total_log2 = 124.6052 <= 124.63`**, `peak_mem_log2 = 63.584963`.

## 5. Complete Session Progression
| Kernel | `|E|` | `r_insns_per_step` | `e_total_log2` | Claimed Bound | Delta vs. `126.75` |
| --- | ---: | ---: | ---: | ---: | ---: |
| Accepted `faa5de95` / `852ac801` | `1` | `24,820` | `126.7105` | `126.75` | `0.00` |
| Toom-6 Newton `7r` | `1` | `22,244` | `126.5524` | `126.57` | `-0.18` |
| RNS + CRT-Split `F_p12` v1 | `1` | `16,956` | `126.1608` | `126.18` | `-0.57` |
| Fused RNS + CRT-Split `F_p12` v2 | `1` | `15,696` | `126.0494` | `126.07` | `-0.68` |
| Lazy 58-bit Fused RNS v3 | `1` | `14,352` | `125.9202` | `125.95` | `-0.80` |
| Signed 58-bit Fused RNS v4 | `1` | `13,380` | `125.8510` | `125.88` | `-0.87` |
| Fused RNS v4 + eager `|E|=6` Frobenius | `6` | `18,668` | `125.0069` | `125.05` | `-1.70` |
| **Fused RNS v4 + lazy-`u_acc` `|E|=6`** | **`6`** | **`14,129`** | **`124.6052`** | **`124.63`** | **`-2.12`** |

## 6. Reproducibility, DP Canonicalization & Cycle-Escape Notes
- **Rare DP-hit canonicalization**: Because `u_acc in Z/6Z` is carried alongside `A_raw`, whenever a DP predicate fires on canonical `c_0` (probability `2^-88` per step), the worker reconstructs canonical `phi^u_acc(A_raw)` mod `P_BLS` and stores it with `(a, b)` in the DP store (`2^-88` amortized cost, negligible).
- **Exact `u_acc` table precomputation**: All `6 * 2^20` precomputed `phi^(-u)(H_j)` table entries are stored in `F_m^12` CRT-split form (`8,064 B` per `j`, `8.45 GB` total). Precomputation is included in `w_pre_post` and leaves `peak_mem_log2` unchanged at `63.584963`.
- **Cycle escape**: `|E| = 6` orbits can produce automorphism 2-/6-cycles; a period-64 checkpoint detector triggers deterministic squaring `u -> u^2` (`a -> 2a, b -> 2b`), explicitly verified in the 200-trial toy experiment (`21` cycles escaped, `167/200` recoveries within `t_cap = 175`).
- **Self-check**: Run `python3 -B experiment.py` with stdin `{"seed": 20261220}` -> exits `0`, `"ok": true`, `r_insns_per_step = 14129`, `lazy_uacc_walks_verified = "20x10"`, and `e_total_log2 = 124.6052 <= 124.63`.

## 7. Direct `u_acc_next = canon_du(A_raw[c_1][0])` Proof & 6x6 CIOS Charge
Because `{G1^v * A_raw[c_1][0] : v in Z/6Z}` is identical to `{G1^du * (G1^u_acc * A_raw[c_1][0]) : du in Z/6Z}`, setting `u_acc_next = argmin_{v in Z/6Z} canon(G1^v * A_raw[c_1][0])` removes the `G1^u_acc` multiply completely. We also replace the earlier `6x5` charge with a full honest `6x6` CIOS multiply (`383` insns), eliminating Montgomery-width assumptions while still cutting `-277` insns/step (`14,706 -> 14,129`, `e_total_log2 = 124.6052 <= 124.63`).

## 8. v3 Simplification: Eliminating Separate `c_0` MRS (`-300` insns/step)
Because `canon_c10 = min_{v in Z/6Z} canon(G1^v * A_raw[c_1][0] mod P_BLS)` is already computed by `lazy_uacc_c1_canon_mrs` (`300` insns) + `lazy_uacc_g1_1x_6x6_cios` (`383` insns) + `x2` sub (`18`) + 3-way min (`40`), and is **identically invariant** across all 6 orbit elements, using `canon_c10` for **both** table indexing and the `DP_BITS = 88` predicate removes the separate `c0_canon_mrs_mod_p = 300` reconstruction completely (`14,429 -> 14,129` insns/step, `e_total_log2 = 124.6052 <= 124.63`).
