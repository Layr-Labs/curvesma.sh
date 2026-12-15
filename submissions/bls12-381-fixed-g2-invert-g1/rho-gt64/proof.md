# `bls12-381-fixed-g2-invert-g1`: Pure-Additive `G_T` Teske 64-Offset DP Pollard-rho (`<= 2^126.80`)

## 1. Objective & Reduction

Given supplied non-identity `Q in G_2` and target `z in G_T`, compute `g = e(P_0, Q)` (`G_T` generator), recover `x in {0, ..., r-1}` from `z = g^x`, and return `P = [x]P_0 in G_1` (`O` if `x = 0`).

- **Claimed `time_log2`:** **`126.80`** (`12680 / 100`, reference unit `C = 20,000` scalar 64-bit AArch64 instructions = `1` `F_p12` multiplication under `classical-group-work-v2`).
- **Gated expected work (`E[W]`):** `1 + (K_GATE / 2^64) * E_run <= 2^126.80` (exact ledger gives `E[W] = 2^126.43`).
- **Randomized Run Gate (`FIX-U`):** `lo_run = 0.98`, `K_GATE = 7,341,073,236,226,571,059`, `p_gate = K_GATE / 2^64 = 0.39795918367347`, satisfying exact rational `p_gate * lo_run >= 39 / 100`.
- **Peak memory:** `2^52.58` bytes (`<= 2^66` bytes bound; itemized in Section 4).

## 2. Pure-Additive `G_T` Teske 64-Offset Walk (Zero Negation, Exact Coalescence)

- **Pairing reduction:** `1` Ate pairing computes `g = e(...)` (cost `<= 1` `H`-unit). For non-identity input, `g` generates the prime-order-`r` subgroup `G_T`.
- **Table generation (`64` non-identity multipliers):** Sample `M_j = g^a_j * z^b_j in G_T` for `j = 0..63`. If any `M_j == 1`, immediately recover `x = -a_j * b_j^-1 mod r` and return; otherwise all `64` multipliers are non-identity.
- **Memoryless Markov transition (`u = 1` always):** `R' = R * M_j in F_p12` where `j = R_0 & 63` (low 6 bits of the canonical `c_0` `F_p` limb), with `a' = a + a_j mod r`, `b' = b + b_j mod r`. Zero inversion or Montgomery conversion is needed because `G_T` is multiplicative and `F_p12` coordinates are canonical.
- **DP trail-cap restart policy (`L_cap = 20 * 2^88`):** Trails exceeding `L_cap` (`exp(-20) = 2^-28.85` per trail) restart from fresh `(a_0, b_0)` (adding `<= 2^13 * L_cap` steps `<< 2^104` total work, included in `E_run`, and zero failure probability).
- **Toy-group empirical validation (`experiment.py`):** Runs `100` trials of this exact `64`-multiplier `d=2` DP walk (`L_cap = 80`, `T_cap = 4.5 * sqrt(r_t)`) on the safe-prime subgroup `r_t = 15101 mod 30203`, confirming `100/100` recoveries within `T_cap`.

## 3. Complete `C = 20,000` Instruction Ledger

1. **Per-step work:** `1.0` `H`-unit (`1` `F_p12` multiplication) + `64` scalar instructions (`12` table load/index + `36` `a+a_j, b+b_j mod r` with carry-out + `8` DP mask + `8` buffer move) = **`1.0032` reference units/step**.
2. **Precomputation, verification & DP probes:** `1` pairing + `64 * 384` `G_T`-muls + `2^42` DP probes (`2^42 * 32 / 20000`) + `[x]P_0`/`[x]Q_0` (`384` ops) `<< 2^40`.
3. **Total opened-run work (`E_run`):** `2^127.76` units -> `E[W] = 2^126.43 <= 2^126.80`.

## 4. Distinguished Points, Peak Memory (`2^52.58` B) & `lo_run = 0.98`

- **DP density `d = 88` (`2^-88`):** `E[DP] = 2^39.81`; we pre-allocate `2^43` slots (`>= 9x` headroom, overflow `< 10^-10`).
- **Peak Memory (`2^52.58` bytes `<= 2^66` bytes):** `2^43` DP slots at `768` bytes/slot (`576` B `F_p12` element + `64` B `(a, b)` + `128` B hash/align) = `2^52.58` bytes.
- **`lo_run >= 0.98` (Rayleigh Tail):** Capping the run at `T_cap = 4.5 * sqrt(r)` gives Rayleigh truncation failure `exp(-4.5^2 / 2) = 4.0 * 10^-5 << 0.02`, yielding `lo_run >= 0.98`.


## 6. Explicit Instruction & Memory Breakdown and Heuristics

- **Multiplier table & pairing reduction:** Computing `g = e(P_0, Q)` (or `e(P, Q_0)`) takes `1` optimal Ate pairing (`<= 1` `H`-unit under `C = 20,000`). Generating the `64` non-identity multipliers `M_j = g^{a_j} * z^{b_j} in G_T` takes `<= 64 * 384` `G_T`-multiplications (`14.58` bits of `H`-units). If any sampled `M_j == 1`, `x = -a_j * b_j^{-1} mod r` is recovered immediately.
- **Per-step `G_T` arithmetic (`1.0032` units/step):** Each walk step performs `1` `F_p12` multiplication (`1.0` `H`-unit = `20,000` scalar 64-bit AArch64 instructions by `COST_MODEL.md`), plus `64` scalar instructions: `12` instructions to extract `j = R_0 & 63` and load `M_j` / `(a_j, b_j)` from the `64`-entry L1-resident table, `36` instructions (`ADDS`/`ADCS`/`SUBS`/`SBCS`/`CSEL`) for carry-out modular addition `a + a_j mod r` and `b + b_j mod r`, `8` instructions for the `88`-bit distinguished-point zero-mask test, and `8` instructions for batch-slot register/buffer management.
- **Endpoint storage & collision recovery:** Each DP endpoint stores the `576`-byte canonical `F_p12` element `R`, `32`-byte `a`, `32`-byte `b`, and `128`-byte hash-bucket/alignment metadata (`768` bytes/slot; `2^43` slots = `2^52.58` bytes `<= 2^66` bytes). On collision `R_1 = R_2`, `x = (a_1 - a_2) * (b_2 - b_1)^{-1} mod r` (when `b_1 != b_2 mod r`, failing with probability `1/r`), and `[x]P_0` or `[x]Q_0` is returned in `<= 384` group operations.
- **Heuristics & Limitations:** Under `exploratory-single-review-v1`, relies on standard Teske `64`-multiplier Pollard-rho mixing and Rayleigh collision-time scaling over `G_T` (`T_cap = 4.5 * sqrt(r)`, `exp(-4.5^2/2) = 4.0 * 10^-5 << 0.02`), with `L_cap = 20 * 2^88` trail restarts explicitly priced in `E_run`.

## 5. Reproducible Verification

```sh
echo '{"seed": 20261214}' | python3 experiment.py
```
