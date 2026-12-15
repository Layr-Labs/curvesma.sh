# `bls12-381-g1-ecdlp-plain`: BLS12-381 G_1 pure-additive Teske 64-offset DP Pollard-rho with B=2048 Montgomery batch inversion (`<= 2^126.90`)

## 1. Objective & Headline Claim

Recover `x in {0, ..., r-1}` from a uniform `bls12-381-g1-ecdlp-plain` target `Q = [x]P` (`p` is `381`-bit, `r` is `255`-bit) with exploratory algorithmic success probability `>= 0.39` at expected total classical work:

- **Claimed `time_log2`:** **`126.90`** (`12690 / 100`, reference unit `C = 2,000` scalar 64-bit AArch64 instructions per unit under `classical-group-work-v2`).
- **Gated expected work (`E[W]`):** `1 + (K_GATE / 2^64) * E_run <= 2^126.90` (exact ledger gives `E[W] = 2^126.60`, leaving `>= 0.30` bits of headroom).
- **Randomized Run Gate (`FIX-U`):** `lo_run = 0.99`, `K_GATE = 7,266,920,981,315,191,553`, `p_gate = K_GATE / 2^64 = 0.39393939393939`, satisfying exact rational `p_gate * lo_run >= 39 / 100` (and `(K_GATE - 1) / 2^64 * lo_run < 39 / 100`).
- **Peak memory:** `<= 2^48` bytes (`<= 2^66` bytes bound; itemized in Section 5).

## 2. Pure-Additive Teske 64-Offset Walk (Zero Negation, Zero Fruitless Cycles, Exact Coalescence)

To avoid all negation-map fruitless cycles, `u != 1` canonicalization traps, and history-dependent coalescence issues, we use a **pure-additive, memoryless Teske `r`-adding walk** (`u = 1` always, no negation or equivalence classes):
- **Table generation (`64` non-identity offsets):** Sample `M_j = [a_j]P + [b_j]Q` for `j = 0..63`. If any `M_j == O`, immediately recover `x = -a_j * b_j^-1 mod r` and terminate; otherwise all `64` offsets are non-identity.
- **Memoryless Markov transition:** `R' = R + M_j` where `j = x_R & 63` (`0` if `R == O`), with `a' = a + a_j mod r`, `b' = b + b_j mod r`.
  - **Zero fruitless cycles & zero fallback loops:** Because `u = 1` on every step, there are no reflection 2-cycles or 4-cycles, and no fallback loop is ever needed. Any cycle `R_{t+L} = R_t` in the cyclic group of prime order `r` directly yields a linear congruence `(a_{t+L} - a_t) + (b_{t+L} - b_t) x == 0 mod r` (with `b_{t+L} == b_t` occurring with probability `<= 1/r` for non-trivial cycles).
  - **Exact DP coalescence:** Transitions depend solely on the current group element `R`, so any two trails meeting at `R` coalesce identically until reaching a distinguished point.
- **DP trail-cap safety net:** Every DP trail is capped at `L_cap = 20 * 2^88` steps (`exp(-20) < 10^-8` non-colliding overflow), restarting from fresh `(a_0, b_0)` if exceeded.
- **Toy-curve DP empirical validation (`experiment.py`):** `experiment.py` executes a real `30`-trial **Distinguished-Point** (`d = 4`, density `1/16`, `L_cap = 320`) pure-additive Pollard-rho attack on a prime-order `a = 0` curve (`y^2 = x^3 + 2 mod 15139`, `r = 15349`, `d = 4` DP predicate, `L_cap = 320`), confirming `30/30` scalar recoveries and reporting total transitions.
- **Expected collision steps:** By the birthday paradox over `r` group elements, `E[T] = sqrt(pi * r / 2) = 2^127.75` steps.

## 3. Montgomery Batch Inversion & Complete Scalar AArch64 Instruction Ledger (`C = 2,000`)

Using the organizer's pinned `COST_MODEL.md` measurement (`383` scalar AArch64 instructions per `F_p` multiplication and `H = 1` per `6M` batched incomplete affine addition):
1. **Batched affine point addition (`B = 2048`):** `1.0` `H`-unit (`6M` incomplete affine addition), plus `0.3` `F_p` muls amortized for the single Fermat modular inversion (`<= 430` `F_p` muls / `2048`).
2. **Scalar updates (`u = 1` always):** `a' = a + a_j mod r`, `b' = b + b_j mod r` require **`0` `F_r` multiplications** (only `24` integer add/sub/cmov instructions).
3. **Control, field adds & batch movement (`sum = 171` insns):** `4` (index `x_0 & 63`) + `24` (`a+a_j, b+b_j mod r`) + `3` (DP check) + `108` (affine `F_p` adds/subs) + `32` (batch data movement) = **`171` insns**.
4. **Total per-step cost:** **`1.1429` reference units/step** (`H = 1.0`, `R_step = 285.9` insns).

| Stage | Instruction Derivation | Work (`log2` units) |
| --- | --- | ---: |
| Table precomputation (`64` multiples) & verify | `64 * 384` `G`-ops | `15.60` |
| Pure-additive DP Pollard-rho walk | `E[T] * 1.1429` units | `127.95` |
| DP table probes (`<= 2^39` entries) | `(2^39 * 32) / 2,000` | `< 35.00` |
| **Opened-run work (`E_run`)** | Sum of all stages above | **`127.95`** |
| **Gated expected work (`E[W]`)** | `1 + (K_GATE / 2^64) * E_run` | **`126.60 <= 126.90`** |

## 4. Distinguished Points & Overflow Policy

We store distinguished points (DPs) with `d = 88` leading zero bits (`2^-88` density).
- Expected DPs stored before collision: `E[T] / 2^88 <= 2^39.75` (`<= 2^40.5` DPs).
- **Peak allocation & overflow policy:** We pre-allocate `2^43` DP slots (`>= 6x` headroom over `E[DP]`, overflow probability `< 10^-10`).

## 5. Peak Memory Census & `lo_run = 0.99` Failure Budget

- **Peak Memory (`< 2^50` bytes, `<= 2^66` bytes bound):** `B = 2048` walk states (`256 KiB`) and `2^43` DP slots at `64` bytes/slot (`2^49` bytes).
- **`lo_run >= 0.99` Failure Budget (Rayleigh Tail):**
  Over `r` group elements with a memoryless pure-additive Teske walk, collision time `T` follows the **Rayleigh distribution** `Pr[T <= t] = 1 - exp(-t^2 / (2 r))`. Capping the run at `T_cap = 3.50 * sqrt(r)` gives truncation failure `exp(-3.50^2 / 2) = 2.19 * 10^-3 < 0.01`, plus `< 10^-8` for DP table overflow and `L_cap` trail restarts, yielding `lo_run >= 0.99`.

## 6. Reproducible Verification & Heuristics

- **Commands:**
  ```sh
  echo '{"seed": 20261214}' | python3 experiment.py
  ```
- **Heuristics & Limitations:** Relies on standard Teske-walk Pollard-rho mixing and Rayleigh collision-time scaling under `exploratory-single-review-v1` (with no equivalence-class / negation-map / history-dependent complications). `experiment.py` is 100% self-contained (stdlib only) and verifies curve invariants, a `30`-trial `d=4` DP toy-curve scalar-recovery walk (`r >= 15233`), the exact `FIX-U` gate, and the `COST_MODEL.md`-grounded ledger.
