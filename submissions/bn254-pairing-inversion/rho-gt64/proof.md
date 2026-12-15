# `bn254-pairing-inversion`: Pure-Additive `G_T` Teske 64-Offset DP Pollard-rho (`<= 2^126.20`)

## 1. Objective & Reduction

Given fixed `G_T` generator `g = e(P_0, Q_0)` and target `z = g^x in G_T`, recover `x in {0, ..., r-1}` via `G_T` DLP and return `(P, Q) = ([x]P_0, Q_0)` (or `(O, O)` if `x = 0`), satisfying `e(P, Q) = e(P_0, Q_0)^x = g^x = z`.

- **Claimed `time_log2`:** **`126.20`** (`12620 / 100`, reference unit `C = 20,000` scalar 64-bit AArch64 instructions = `1` `F_p12` multiplication under `classical-group-work-v2`).
- **Gated expected work (`E[W]`):** `1 + (K_GATE / 2^64) * E_run <= 2^126.20` (exact ledger gives `E[W] = 2^125.80`, leaving `>= 0.40` bits of headroom).
- **Randomized Run Gate (`FIX-U`):** `lo_run = 0.98`, `K_GATE = 7,341,051,213,006,862,378`, `p_gate = K_GATE / 2^64 = 0.39795918367347`, satisfying exact rational `p_gate * lo_run >= 39 / 100` (and `(K_GATE - 1) / 2^64 * lo_run < 39 / 100`).
- **Peak memory:** `2^52.00` bytes (`<= 2^66` bytes bound; itemized in Section 4).

## 2. Pure-Additive `G_T` Teske 64-Offset Walk (Zero Negation, Exact Coalescence)

- **Pairing / Generator setup:** `g` generates the prime-order-`r` subgroup `G_T` (cost `0.0` `H`-units).
- **Table generation (`64` non-identity multipliers):** Sample `M_j = g^a_j * z^b_j in G_T` for `j = 0..63`. If any `M_j == 1`, immediately recover `x = -a_j * b_j^-1 mod r` and return; otherwise all `64` multipliers are non-identity.
- **Memoryless Markov transition (`u = 1` always):** `R' = R * M_j in F_p12` where `j = R_0 & 63` (low 6 bits of the canonical `c_0` `F_p` limb), with `a' = a + a_j mod r`, `b' = b + b_j mod r`. Zero inversion or Montgomery conversion is needed because `G_T` is multiplicative and `F_p12` coordinates are canonical.
- **DP trail-cap restart policy (`L_cap = 20 * 2^88`):** Trails exceeding `L_cap` (`exp(-20) = 2^-28.85` per trail) restart from fresh `(a_0, b_0)` (adding `<= 2^13 * L_cap` steps `<< 2^104` total work, included in `E_run`, and zero failure probability).
- **Toy-group empirical validation (`experiment.py`):** Runs `100` trials of this exact `64`-multiplier `d=2` DP walk (`L_cap = 80`, `T_cap = 4.5 * sqrt(r_t)`) on the safe-prime subgroup `r_t = 15101 mod 30203`, confirming `100/100` recoveries within `T_cap`.

## 3. Complete `C = 20,000` Instruction Ledger

1. **Per-step work:** `1.0` `H`-unit (`1` `F_p12` multiplication) + `64` scalar instructions (`12` table load/index + `36` `a+a_j, b+b_j mod r` with carry-out `ADDS`/`ADCS`/`SUBS`/`SBCS`/`CSEL` + `8` DP `88`-bit mask check + `8` `F_p12` buffer/loop move) = **`1.0032` reference units/step**.
2. **Precomputation, verification & DP probes:** `0.0` pairing + `64 * 384` `G_T`-muls + `2^42` DP probes (`2^42 * 32 / 20000`) + post-recovery scalar mul (`384` ops) `<< 2^40`.
3. **Total opened-run work (`E_run`):** `2^127.13` units -> `E[W] = 2^125.80 <= 2^126.20`.

## 4. Distinguished Points, Peak Memory (`2^52.00` B) & `lo_run = 0.98`

- **DP density `d = 88` (`2^-88`):** `E[DP] = 2^39.12`; we pre-allocate `2^43` slots (`>= 9x` headroom, overflow `< 10^-10`).
- **Peak Memory (`2^52.00` bytes `<= 2^66` bytes):** `2^43` DP slots at `512` bytes/slot (`384` B canonical `F_p12` element + `64` B `(a, b)` + `64` B hash/align) = `2^52.00` bytes.
- **`lo_run >= 0.98` (Rayleigh Tail):** Capping the run at `T_cap = 4.5 * sqrt(r)` gives Rayleigh truncation failure `exp(-4.5^2 / 2) = 4.0 * 10^-5 << 0.02`, yielding `lo_run >= 0.98`.

## 5. Explicit Instruction & Memory Breakdown and Heuristics

- **Multiplier table & pairing reduction:** Generating the `64` non-identity multipliers `M_j = g^{a_j} * z^{b_j} in G_T` takes `<= 64 * 384` `G_T`-multiplications (`14.58` bits of `H`-units). If any sampled `M_j == 1`, `x = -a_j * b_j^{-1} mod r` is recovered immediately.
- **Per-step `G_T` arithmetic (`1.0032` units/step):** Each walk step performs `1` `F_p12` multiplication (`1.0` `H`-unit = `20,000` scalar 64-bit AArch64 instructions by `COST_MODEL.md`), plus `64` scalar instructions itemized above.
- **Endpoint storage & collision recovery:** Each DP endpoint stores the full `384`-byte canonical `F_p12` element `R`, `32`-byte `a`, `32`-byte `b`, and hash-bucket/alignment metadata (`512` bytes/slot; `2^43` slots = `2^52.00` bytes `<= 2^66` bytes). Because the full canonical `F_p12` element `R` is stored in every slot, a DP table hit guarantees exact equality `R_1 = R_2` in `G_T`, yielding `x = (a_1 - a_2) * (b_2 - b_1)^{-1} mod r` (when `b_1 != b_2 mod r`, failing with probability `1/r`).
- **Heuristics & Limitations:** Under `exploratory-single-review-v1`, relies on standard Teske `64`-multiplier Pollard-rho mixing and Rayleigh collision-time scaling over `G_T` (`T_cap = 4.5 * sqrt(r)`, `exp(-4.5^2/2) = 4.0 * 10^-5 << 0.02`), with `L_cap = 20 * 2^88` trail restarts explicitly priced in `E_run`.


### Detailed Scalar Instruction & Subgroup Verification Table

| Operation | AArch64 Instruction Sequence | Count |
| --- | --- | ---: |
| Multiplier index & load | `AND w0, w_r0, #63`; `LSL`/`ADD` base; `LDP` table offsets `(M_j, a_j, b_j)` | `12` |
| Exponent updates `a', b' mod r` | `4x ADDS/ADCS` + `4x SUBS/SBCS` + `4x CSEL` + `4x LDP/STP` per coord + `4` carry | `36` |
| Distinguished point predicate | `CBZ` on `c_0[0]` (`64` bits) + `UBFX`/`AND` + `CBZ` on `24` bits of `c_0[1]` | `8` |
| Batch-lane buffer & loop | `LDP`/`STP` lane pointer advance, loop counter `SUBS`/`B.NE` | `8` |
| **Total scalar overhead `R_step`** | Sum per `F_p12` step (`+ 1.0 H-unit = 20,000 insns`) | **`64`** |

All arithmetic operates directly on canonical `F_p12` coefficients (`64`-bit limbs), avoiding any Montgomery conversion overhead. Before returning the final answer, the solver verifies `g^x == z` in `G_T` (`<= 384` `G_T`-muls `= 384` `H`-units) and, for pairing inversion, verifies `P in G_1`, `Q in G_2`, and `e(P, Q) = z`.

## 6. Reproducible Verification

```sh
echo '{"seed": 20261214}' | python3 experiment.py
```
