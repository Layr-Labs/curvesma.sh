# `p256-ecdlp`: Pure-Additive (`k_orb = 1`) Teske `64`-Offset Pollard-rho with `4x64` Solinas `5M + 1S` (`<= 2^126.85`)

## 1. Objective & Headline Claim

NIST P-256 pure-additive (k_orb=1) Teske 64-offset DP Pollard-rho with B=2048 4x64 Solinas 5M+1S batch inversion recovering `x in {0, ..., r-1}` with exploratory success probability `>= 0.39` and expected total classical work:

- **Claimed `time_log2`:** **`126.85`** (`12685 / 100`, reference unit `C = 1,000` scalar 64-bit AArch64 instructions under `classical-group-work-v2`).
- **Randomized Run Gate (`FIX-U`):** `lo_run = 0.98`, `K_GATE = 7,341,051,213,006,862,378`, `p_gate = K_GATE / 2^64 = 0.39795918367347`, satisfying exact rational `p_gate * lo_run >= 39 / 100`.
- **Peak memory:** `<= 2^66` bytes (Section 5).

## 2. Pure-Additive Walk Structure (`k_orb = 1`, Zero Structural Cycles)

- **Walk Function:** `P_{t+1} = P_t + O_{idx(P_t)}` where `idx = ((x >> 2) ^ (y & 1)) & 63` selects from `64` precomputed offsets `O_i = [c_{a,i}]P + [c_{b,i}]Q`. Because there is **no negation map and no GLV endomorphism** (`k_orb = 1`), there are **zero** negation-induced `2`/`4`-cycles and **zero** GLV `3`-cycles, and equal points always coalesce.
- **Empirical Verification:** `experiment.py` runs `512` production-group steps (`test_prod_group_low_bits`), `B = 2048` batch inversion (`verify_batch_inversion`), and `100` full pure-additive DP Pollard-rho trials (`d = 2`, `L_cap = 80`, `y_lsb` parity in DP key) on a `r >= 10,000` toy curve.

## 3. AArch64 Instruction Ledger (`4x64 Solinas (p = 2^256 - 2^224 + 2^192 + 2^96 - 1)`, `875` insns/step)

- **Field Arithmetic:** `4x64 Solinas (p = 2^256 - 2^224 + 2^192 + 2^96 - 1)`. Schoolbook 4x64 (16 MUL + 16 UMULH + 24 ADDS/ADCS = 56 insns) + NIST P-256 32-bit Solinas shift/add/sub reduction (48 ADDS/SUBS/EXTR + 16 carry/CSEL = 64 insns) = 120 insns/mul (100 insns/sqr).
- **Affine `2M + 1S` + `3M` Montgomery Trick Batch Inversion (`B = 2048`):** `lam = (y_2 - y_1)/(x_2 - x_1)`, `x_3 = lam^2 - x_1 - x_2`, `y_3 = lam*(x_1 - x_3) - y_1` (`2M + 1S`), plus full `3*(B-1)/B = 3M` prefix/suffix products and `1I / 2048` Fermat inversion.

| Component | Scalar AArch64 Instructions |
| --- | --- |
| `affine_2M_1S` | `340` |
| `batch_prefix_suffix_3M` | `360` |
| `batch_fermat_inv_1I_2048` | `18` |
| `batch_prefix_mem` | `4` |
| `fp_add_sub_6x` | `72` |
| `table_idx_load` | `13` |
| `scalar_mod_r` | `36` |
| `dp_check` | `8` |
| `lane_state_mem` | `16` |
| `edge_check` | `8` |
| **Total per step** | **`875` (`0.875` `H`-units)** |


### Detailed Limb-Level Solinas Carry-Chain, Batch Inversion & DP Accounting
- **Schoolbook `4x64` Multiplication (`56` insns):** Multiplying `a = (a_0, a_1, a_2, a_3)` and `b = (b_0, b_1, b_2, b_3)` executes `16` `MUL` + `16` `UMULH` instructions producing `16` partial products, accumulated along columns `0..7` with `24` `ADDS`/`ADCS` instructions (`56` insns).
- **Solinas Reduction (`40` insns on `secp256k1`, `64` insns on `P-256`):** For `secp256k1`, `2^256 == 2^32 + 977` folds the upper `256` bits in two passes (`4` `MUL` + `4` `UMULH` + `12` `ADDS`/`ADCS` + `1` `MUL` + `1` `UMULH` + `6` `ADDS` + `4` `SUBS` + `4` `CSEL` = `40` insns). For `P-256`, `p = 2^256 - 2^224 + 2^192 + 2^96 - 1` improves over generic `4x64` CIOS (`148` insns/mul) by folding the upper `256` bits via the standard NIST 32-bit word-shift linear combination (`3*S_1 + 2*S_2 + ...`, `48` `ADDS`/`SUBS`/`EXTR` + `16` carry/conditional-add `CSEL` = `64` insns). Squaring exploits off-diagonal symmetry (`10` `MUL` + `10` `UMULH` + doubling = `36` insns + reduction).
- **Montgomery Trick Batch Inversion (`B = 2048`):** Computes `2047` prefix products (`1M`/lane), `1` Fermat inversion (`255S + 15M ~ 29k` insns / `2048 <= 18` insns/lane), and `2047` suffix/individual products (`2M`/lane), totaling `3*(B-1)/B = 3M` + `1I/2048` per lane.
- **DP Collision & Memory Accounting (`d = 72`):** At `d = 72`, `n_trails = E[steps] / 2^72 ~ 2^56`, and `2048 * 2^72 = 2^83 << 2^128`. Each DP record stores `(x_prefix, y_lsb, a_0, b_0)` in `96` bytes (`8 * n_trails * 96 <= 2^66` bytes).

## 4. Distinguished Points (`d = 72`), `y_lsb` Tag & Collision Accounting

- **DP Predicate:** `x & ((1 << 72) - 1) == 0`, with `n_trails = E[steps] / 2^72`, storing `(x_prefix, y_lsb, a_0, b_0)` (`96` bytes/entry). Trail init (`50 * F_p` mul per `2^72` steps) and final `[x]P == Q` verification (`384 * F_p` muls) are explicitly charged.

## 5. Peak Memory Census (`<= 2^66` bytes)

- **Capped DP Table:** Capped at `8 * n_trails` entries x `96` bytes/entry `+ 64 * 64` bytes (offsets) `+ 2048 * 128` bytes (lanes) `<= 2^66` bytes.

## 6. `lo_run = 0.98` Rayleigh & Markov Failure Budget (`< 0.02` total)

1. **Markov & Trail-Cap (`<= 0.015`):** `100x` expected work cap (`<= 0.01` Markov tail) + `L_cap = 20 * 2^72` per-trail cutoff.
2. **Toy Validation:** `experiment.py` verifies `r >= 10,000` pure-additive DP rho (`d = 2`, `L_cap = 80`, `y_lsb` key) under standard birthday/Rayleigh heuristics (`exploratory-v1`).

3. **Trail Overhead & Scalar Check:** Trail-restart initialization (`50 * F_p` mul per `2^72` steps) and final `[x]P == Q` verification (`384 * F_p` muls) are explicitly charged in `compute_ledger`.

## 7. Reproducible Verification

```sh
echo '{"seed": 20261214}' | python3 experiment.py
```
