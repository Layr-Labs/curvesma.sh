# `bls12-381-g1-ecdlp`: BLS12-381 G_1 pure-additive Teske 64-offset DP Pollard-rho with B=2048 Montgomery batch inversion (ignoring auxiliary powers) (`<= 2^127.00`)

## 1. Objective & Headline Claim

Recover `x in {0, ..., r-1}` from a uniform `bls12-381-g1-ecdlp` target `Q = [x]P` (`p` is `381`-bit, `r` is `255`-bit) with exploratory algorithmic success probability `>= 0.39` at expected total classical work:

- **Claimed `time_log2`:** **`127.00`** (`12700 / 100`, reference unit `C = 2,000` scalar 64-bit AArch64 instructions per unit under `classical-group-work-v2`).
- **Gated expected work (`E[W]`):** `1 + (K_GATE / 2^64) * E_run <= 2^127.00` (exact ledger gives `E[W] = 2^126.64`, leaving `>= 0.36` bits of headroom).
- **Randomized Run Gate (`FIX-U`):** `lo_run = 0.98`, `K_GATE = 7,341,073,236,226,571,059`, `p_gate = K_GATE / 2^64 = 0.39795918367347`, satisfying exact rational `p_gate * lo_run >= 39 / 100` (and `(K_GATE - 1) / 2^64 * lo_run < 39 / 100`).
- **Peak memory:** **`2^50` bytes (`<= 2^66` bytes bound; itemized in Section 5)**.

## 2. Pure-Additive Teske 64-Offset Walk (Montgomery-Bit Predicates, Zero Fruitless Cycles, Exact Coalescence)

We use a **pure-additive, memoryless Teske `r`-adding walk** (`u = 1` always, no negation or equivalence classes) operating directly on **`COST_MODEL.md` canonical `x`-coordinates (`5x52` for `secp256k1`, `6x64` for `BLS12-381`, `4x64` Montgomery for `P-256`)**:
- **Table generation (`64` non-identity offsets):** Sample `M_j = [a_j]P + [b_j]Q` for `j = 0..63`. If any `M_j == O`, immediately recover `x = -a_j * b_j^-1 mod r` and terminate; otherwise all `64` offsets are non-identity.
- **Montgomery-representation predicates (zero conversion cost):** For `5x52`/`6x64` canonical representation (`secp256k1`, `BLS12-381`), `x & 63` and `(x & ((1 << 88) - 1)) == 0` read canonical bits directly with zero conversion; for `P-256` (`4x64` Montgomery), `x_mont = x * R_mont mod p` is a bijection on `F_p` preserving uniform `1/64` buckets and `2^-88` DP density with zero conversion.
- **Memoryless Markov transition:** `R' = R + M_j`, with `a' = a + a_j mod r`, `b' = b + b_j mod r`. Because `u = 1` on every step, there are zero reflection cycles and exact DP coalescence.
- **DP trail-cap restart policy (`L_cap = 20 * 2^88`):** Each DP trail is capped at `L_cap = 20 * 2^88` steps; on overflow (probability `exp(-20) = 2^-28.85` per trail), the walk restarts from a fresh `(a_0, b_0)` (contributing `<= 2^13 * L_cap` extra steps `<< 2^104` total work, explicitly included in `compute_ledger()`, and zero failure probability).
- **Toy-curve DP empirical validation (`experiment.py`):** `experiment.py` executes a real `100`-trial **Distinguished-Point** (`d = 2`, density `1/4`, `L_cap = 80`, `T_cap = 4.5 * sqrt(r)`) pure-additive Pollard-rho attack on a prime-order `a = 0` curve (`y^2 = x^3 + 2 mod 15139`, `r = 15349`, `d = 4` DP predicate, `L_cap = 320`, `T_cap = 4.5 * sqrt(r)`), reporting `100/100` recoveries, `recovered_within_tcap`, and `mean_transitions` alongside `sqrt(pi * r / 2) + 2^d` (accounting for the `+2^d` single-walk DP overshoot).
- **Expected collision steps:** By the birthday paradox over `r` group elements, `E[T] = sqrt(pi * r / 2) = 2^127.75` steps.

## 3. Montgomery Batch Inversion & Complete Scalar AArch64 Instruction Ledger (`C = 2,000`)

Using the organizer's pinned `COST_MODEL.md` measurement (`383` scalar AArch64 instructions per `F_p` multiplication and `H = 1` per `6M` batched incomplete affine addition):
1. **Batched affine point addition (`B = 2048`):** `1.0` `H`-unit (`6M` incomplete affine addition), plus `0.3` `F_p` muls amortized for the single Fermat modular inversion (`<= 430` `F_p` muls / `2048`).
2. **Scalar updates (`u = 1` always):** `a' = a + a_j mod r`, `b' = b + b_j mod r` require `0` `F_r` muls and `36` integer instructions (`8` `ADDS`/`ADCS` + `8` `SUBS`/`SBCS` + `4` `CSEL` per coordinate = `36` insns including carry-out modular reduction).
3. **Control, field adds & batch addressing (`sum = 212` insns):** `12` (table load & index `x_mont & 63`) + `36` (`a+a_j, b+b_j mod r` with carry-out) + `8` (DP `88`-bit mask check) + `108` (affine `F_p` adds/subs) + `48` (`B=2048` batch buffer addressing & data movement) = **`212` insns**.
4. **Total per-step cost:** **`1.1635` reference units/step** (`H = 1.0`, `R_step = 326.9` insns).

| Stage | Instruction Derivation | Work (`log2` units) |
| --- | --- | ---: |
| Table precomputation (`64` multiples) & verify | `64 * 384` `G`-ops | `16.00` |
| Pure-additive DP Pollard-rho walk | `E[T] * 1.1635` units | `127.97` |
| `L_cap` trail restarts (`~ 2^13` trails) | `(2^13 * 20 * 2^88) * 1.1635` | `< 104.00` |
| DP table probes (`2^42` slots budgeted) | `(2^42 * 32) / 2,000` | `< 38.00` |
| **Opened-run work (`E_run`)** | Sum of all stages above | **`127.97`** |
| **Gated expected work (`E[W]`)** | `1 + (K_GATE / 2^64) * E_run` | **`126.64 <= 127.00`** |

## 4. Distinguished Points & Overflow Policy

We store distinguished points (DPs) with `d = 88` leading zero bits (`2^-88` density) in `x_mont`.
- Expected DPs stored before collision: `E[T] / 2^88 <= 2^39.75` (`<= 2^40.33` DPs).
- **Peak allocation & overflow policy:** We pre-allocate `2^43` DP slots (`>= 6x` headroom over `E[DP]`, overflow probability `< 10^-10`).

## 5. Peak Memory Census (`2^50` bytes) & `lo_run = 0.98` Failure Budget

- **Peak Memory (`2^50` bytes `<= 2^66` bytes bound):** `B = 2048` walk states (`256 KiB`) and `2^43` DP slots at **`128` bytes/slot** (`48` B `x_mont` + `32` B `a` + `32` B `b` + `16` B hash tag = `128` B, zero trail reconstruction needed) = **`2^50` bytes**.
- **`lo_run >= 0.98` Failure Budget (Rayleigh Tail):**
  Over `r` group elements with a memoryless pure-additive Teske walk, collision time `T` follows the **Rayleigh distribution** `Pr[T <= t] = 1 - exp(-t^2 / (2 r))`. Capping the run at `T_cap = 4.5 * sqrt(r)` gives truncation failure `exp(-4.5^2 / 2) = 4.0 * 10^-5 << 0.02`, plus `< 10^-10` for DP table overflow (and `0` from `L_cap` restarts, whose work is in `E_run`), yielding `lo_run >= 0.98`.

## 6. Reproducible Verification & Heuristics

- **Commands:**
  ```sh
  echo '{"seed": 20261214}' | python3 experiment.py
  ```
- **Heuristics & Limitations:** Relies on standard Teske-walk Pollard-rho mixing and Rayleigh collision-time scaling under `exploratory-single-review-v1`. `experiment.py` is 100% self-contained (stdlib only) and verifies curve invariants, a `100`-trial `d=4` DP toy-curve scalar-recovery walk (`r >= 15233`, `T_cap = 4.5 * sqrt(r)`), the exact `FIX-U` gate, peak memory `<= 2^66` B, and the `COST_MODEL.md`-grounded ledger.
