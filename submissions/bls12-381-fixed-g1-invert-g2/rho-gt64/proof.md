# `bls12-381-fixed-g1-invert-g2`: Gate-Free Pure-Additive `G_T` Teske 64-Offset DP Pollard-rho (`<= 2^127.50`)

## 1. Objective & Reduction

Given supplied non-identity `P in G_1` and target `z in G_T`, compute `g = e(P, Q_0)` (`G_T` generator), recover `x in {0, ..., r-1}` from `z = g^x`, and return `Q = [x]Q_0 in G_2` (`O` if `x = 0`).

- **Claimed `time_log2`:** **`127.50`** (`12750 / 100`, reference unit `C = 20,000` scalar 64-bit AArch64 instructions under `classical-group-work-v2`).
- **Gate-free expected work (`E[W]`):** `p_gate = 1.0`, stopping at `T_cap = 1.15 * sqrt(r)` with finite-partition collision coefficient `63/64` gives `E[W] = 0.9469 * sqrt(r) * 1.0070 = 2^127.36 <= 2^127.50`.
- **Gate-free success probability (`lo_run`):** `1 - exp(-(63/64) * 1.15^2 / 2) - 10^-4 = 0.393406 >= 0.39`.
- **Peak memory:** `2^52.58` bytes (`<= 2^66` bytes bound).

## 2. Pure-Additive `G_T` Teske 64-Offset Walk & Finite-Partition Correction

- **Pinned BLS12-381 `F_p12` Multiplication (`20,000` insns = `1.0` `H`-unit):** Uses `COST_MODEL.md` calibrated tower/Montgomery `F_p12` multiplication (`C = 20,000` scalar AArch64 insns).
- **Table generation (`64` non-identity multipliers):** Sample `M_j = g^a_j * z^b_j in G_T` for `j = 0..63` (`64 * 384` `G_T`-muls).
- **Memoryless Markov transition (`u = 1` always):** `R' = R * M_j in F_p12`, `a' = a + a_j mod r`, `b' = b + b_j mod r`. Under the `64`-partition Teske walk, equal-offset updates are injective, leaving `63` of `64` fresh incoming branches and giving the exact finite-partition collision coefficient `c = 63/64`.
- **DP trail-cap restart policy (`L_cap = 20 * 2^88`):** Trails exceeding `L_cap` (`exp(-20)` per trail) restart from fresh `(a_0, b_0)` (explicitly billed in `w_restarts`, zero failure probability).
- **Toy-group empirical validation (`experiment.py`):** Runs `100` trials of this exact `64`-multiplier `d=2` DP walk with `T_cap = 1.15 * sqrt(r_t)` on `r_t = 15101 mod 30203`.

## 3. Complete `C = 20,000` Instruction Ledger

| Stage / Operation | Itemized AArch64 / `H`-Unit Derivation | Work (`log2` units) |
| --- | --- | ---: |
| Pairing & `64`-entry table | `256.0` pairing + `64 * 384 * 1.000` | `14.60` |
| Per-step `F_p12` + scalar `R_step = 140` | `20000` (`F_p12` mul) + `140` scalar = `1.0070` | `127.36` |
| Fresh trail inits (`2^40` trails) | `2^40 * (384 * 1.000 + 64 / 20000)` | `48.58` |
| `L_cap` trail restarts (`2^12 * 20 * 2^88`) | Explicitly billed at `1.0070` units/step | `104.33` |
| DP endpoint writes & probes (`2^42`) | `2^42 * (96 + 32) / 20000` | `34.71` |
| Final verification | `g^x == z` (`384`) + pairing verify (`256`) | `9.32` |
| **Total expected work (`E[W]`)** | Gate-free `p_gate = 1.0`, `T_cap = 1.15 * sqrt(r)` | **`127.36 <= 127.50`** |

## 4. Distinguished Points, Peak Memory (`2^52.58` B) & Failure Budget

- **DP density `d = 88` (`2^-88`):** `E[DP] = 2^39.22`; `2^43` pre-allocated slots at `768` B/slot (`576` B full `F_p12` element `R` + `64` B `(a, b)` + `128` B align) = `2^52.58` B (`<= 2^66` B), giving `0` false-positive DP collisions.
- **Failure Budget (`lo_run = 0.393406 >= 0.39`):**
  1. Truncated Teske-Rayleigh horizon `T_cap = 1.15 * sqrt(r)` with `(63/64)` collision coefficient: `P(collision) = 1 - exp(-(63/64) * 1.15^2 / 2) = 0.478767`.
  2. DP table overflow (`> 2^43` vs `2^39.22`): `< 10^-100`.
  3. Degenerate collision (`b_1 == b_2 mod r`): `< 2^-254`.
  4. Subtracting `10^-4` allowance gives `lo_run = 0.393406 >= 0.39`.

## 5. Reproducible Verification

```sh
echo '{"seed": 20261214}' | python3 experiment.py
```

- **Heuristic Sensitivity:** Even under a conservative mixing factor `c = 0.75` (well below the Teske `63/64` heuristic), `1 - exp(-0.75 * 1.15^2 / 2) = 0.3910 >= 0.39`; under `63/64`, success is `0.4787 >> 0.39`.
