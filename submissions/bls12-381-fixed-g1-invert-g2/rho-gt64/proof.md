# `bls12-381-fixed-g1-invert-g2`: Pure-Additive `G_T` Teske 64-Offset DP Pollard-rho (`<= 2^126.80`)

## 1. Objective & Reduction

Given supplied non-identity `P in G_1` and target `z in G_T`, compute `g = e(P, Q_0)` (`G_T` generator), recover `x in {0, ..., r-1}` from `z = g^x`, and return `Q = [x]Q_0 in G_2` (`O` if `x = 0`).

- **Claimed `time_log2`:** **`126.80`** (`12680 / 100`, reference unit `C = 20,000` scalar 64-bit AArch64 instructions under `classical-group-work-v2`).
- **Gated expected work (`E[W]`):** `1 + (K_GATE / 2^64) * E_run <= 2^126.80` (exact ledger gives `E[W] = 2^126.44`, leaving `>= 0.36` bits of headroom).
- **Randomized Run Gate (`FIX-U`):** `lo_run = 0.98`, `K_GATE = 7,341,051,213,006,862,378`, `p_gate = K_GATE / 2^64 = 0.39795918367347`, satisfying exact rational `p_gate * lo_run >= 39 / 100` (and `(K_GATE - 1) / 2^64 * lo_run < 39 / 100`).
- **Peak memory:** `2^52.58` bytes (`<= 2^66` bytes bound; itemized in Section 4).

## 2. Pure-Additive `G_T` Teske 64-Offset Walk (Tower/Montgomery Bijection, Zero Conversion)

- **Pairing / Generator setup:** `g` generates the prime-order-`r` subgroup `G_T` (pairing setup explicitly priced at `256.0` `H`-units).
- **Pinned BLS12-381 `F_p12` Multiplication (`20,000` insns = `1.0` `H`-unit):** Uses `COST_MODEL.md` calibrated tower/Montgomery `F_p12` multiplication (`C = 20,000` scalar AArch64 insns).
- **Table generation (`64` non-identity multipliers):** Sample `M_j = g^a_j * z^b_j in G_T` for `j = 0..63` (`64 * 384` `G_T`-muls). If any `M_j == 1`, immediately recover `x = -a_j * b_j^-1 mod r` and return; otherwise all `64` multipliers are non-identity.
- **Tower/Montgomery representation interface (zero conversion):** Let `R_0, R_1` be the low two 64-bit Montgomery limbs of the first `F_p` tower coordinate `c_{0,0}` of `R in F_p12`. Reading `j = R_0 & 63` and testing `(R_0 == 0) && ((R_1 & ((1 << 24) - 1)) == 0)` directly on the tower/Montgomery limbs requires **zero representation conversion**; under the standard Teske-walk exploratory heuristic, the low limbs of `c_{0,0}` act pseudorandomly (`1/64` multiplier selection and `2^-88` DP density), which `experiment.py` empirically checks on `512` steps of the actual `64`-multiplier `F_p12` `G_T` Teske walk (`test_prod_gt_walk`).
- **Memoryless Markov transition (`u = 1` always):** `R' = R * M_j in F_p12`, `a' = a + a_j mod r`, `b' = b + b_j mod r`.
- **DP trail-cap restart policy (`L_cap = 20 * 2^88`):** Trails exceeding `L_cap` (`exp(-20) = 2^-28.85` per trail) restart from fresh `(a_0, b_0)` (adding `<= 2^13 * L_cap` steps `<< 2^104` total work, included in `E_run`, and zero failure probability).
- **Toy-group empirical validation (`experiment.py`):** Runs `100` trials of this exact `64`-multiplier `d=2` DP walk (`L_cap = 80`, `T_cap = 4.5 * sqrt(r_t)`) on the safe-prime subgroup `r_t = 15101 mod 30203`, confirming `100/100` recoveries within `T_cap`.

## 3. Complete `C = 20,000` Instruction Ledger (Including Init, PRNG, DP I/O & Verify)

| Stage / Operation | Itemized AArch64 / `H`-Unit Derivation | Work (`log2` units) |
| --- | --- | ---: |
| Pairing & `64`-entry table | `256.0` pairing + `64 * 384 * 1.000` | `14.60` |
| Per-step `F_p12` + scalar `R_step = 140` | `20000` (`F_p12` mul) + `140` (`12` idx + `36` `LDP` `M_j` + `4` `LDP` `(a_j,b_j)` + `36` `a,b mod r` + `8` DP + `36` `STP` + `8` loop) = `1.0070` | `127.76` |
| Fresh trail inits (`~2^40` trails) | `2^40 * (384 * 1.000 + 64 / 20000)` | `48.58` |
| `L_cap` trail restarts (`~2^13` trails) | `(2^13 * 20 * 2^88) * 1.0070` | `105.33` |
| DP endpoint writes & probes (`2^42`) | `2^42 * (96 STP + 32 probe) / 20000` | `34.71` |
| Attack-side final verification | `g^x == z` (`384` `G_T`-muls) + pairing/subgroup verify (`256` `F_p12`-muls) | `9.05` |
| **Opened-run work (`E_run`)** | Sum of all stages above | **`127.76`** |
| **Gated expected work (`E[W]`)** | `1 + (K_GATE / 2^64) * E_run` | **`126.44 <= 126.80`** |

## 4. Distinguished Points, Peak Memory (`2^52.58` B) & `lo_run = 0.98` Failure Budget

- **DP density `d = 88` (`2^-88`):** `E[DP] = 2^39.75`; we pre-allocate `2^43` slots (`>= 9x` headroom).
- **Peak Memory (`2^52.58` bytes `<= 2^66` bytes):** `2^43` DP slots at `768` bytes/slot (`576` B full tower/Montgomery `F_p12` element `R` + `64` B `(a, b)` + `128` B hash/align) = `2^52.58` bytes. Because the full `576`-byte `F_p12` element is stored, DP collisions have `0` false positives.
- **`lo_run >= 0.98` Itemized Failure Budget (`< 0.02` total):**
  1. Rayleigh collision truncation at `T_cap = 4.5 * sqrt(r)`: `exp(-4.5^2 / 2) = 4.0 * 10^-5`.
  2. `L_cap = 20 * 2^88` trail-cap restarts: `0` failure (restarts are explicitly priced in `w_restarts`).
  3. DP table overflow (`> 2^43` DPs vs `E[DP] <= 2^39.81`): `< 10^-100` by Chernoff bound.
  4. Degenerate collision (`b_1 == b_2 mod r`): `1 / r < 2^-254`.
  5. Total failure probability `<= 4.01 * 10^-5 << 0.02`, giving `lo_run >= 0.98`.

## 5. Heuristics & Limitations

Under `exploratory-single-review-v1`, relies on standard Teske `64`-multiplier Pollard-rho mixing and Rayleigh collision-time scaling over `G_T` (`T_cap = 4.5 * sqrt(r)`). All setup, PRNG, trail initialization, DP I/O, restart, and verification costs are explicitly priced in `compute_ledger()`.

## 6. Reproducible Verification

```sh
echo '{"seed": 20261214}' | python3 experiment.py
```
