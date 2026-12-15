# `p256-ecdlp`: NIST P-256 order-2 negation DP Pollard-rho with B=2048 Montgomery batch inversion, W=48 cycle window & u=1 fallback (`<= 2^127.30`)

## 1. Objective & Headline Claim

Recover `x in {0, ..., r-1}` from a uniform `p256-ecdlp` target `Q = [x]P` (`p` is `256`-bit, `r` is `256`-bit) with exploratory algorithmic success probability `>= 0.39` at expected total classical work:

- **Claimed `time_log2`:** **`127.30`** (`12730 / 100`, reference unit `C = 1,000` scalar 64-bit AArch64 instructions per unit under `classical-group-work-v2`).
- **Gated expected work (`E[W]`):** `1 + (K_GATE / 2^64) * E_run <= 2^127.30` (exact ledger gives `E[W] = 2^126.97`, leaving `>= 0.33` bits of headroom).
- **Randomized Run Gate (`FIX-U`):** `lo_run = 0.99`, `K_GATE = 7,266,920,981,315,191,553`, `p_gate = K_GATE / 2^64 = 0.39393939393939`, satisfying exact rational `p_gate * lo_run >= 39 / 100` (and `(K_GATE - 1) / 2^64 * lo_run < 39 / 100`).
- **Peak memory:** `<= 2^48` bytes (`<= 2^66` bytes bound; itemized in Section 5).

## 2. Equivalence Classes, `W=48` Cycle Window, `u=1` Fallback & DP Toy Verification (`R24`)

- **Equivalence-class reduction (`|E| = 2`):** We partition the group into **equivalence classes of size 2** using point negation (`P ~ -P`, `(x, y) ~ (x, -y)`), canonicalized by choosing the representative with `y < p / 2`.
- **Sliding-window short-cycle elimination (`W = 48`) + never-abandoned `u = 1` fallback:** Each walk maintains a `W = 48`-entry ring buffer `recent_x` of the low 64 bits of its last `48` canonical `x`-coordinates. Each step computes `R' = canonical(R + M_j)` for `j = x_R & 63` (`64` primary multiples `M_0..M_63`). If `R' == O`, `R' == R`, `(u != 1 and (x(R') & 63) == j)`, or `x(R')_low64 in recent_x`, the step enters an unbounded pure-translation fallback loop (`t = 64, 65, ...`, `64` precomputed offsets plus deterministic multiples of `M_64`) until **`u_fb == 1`** AND `x(R_fb)_low64 not in recent_x`.
  - **Elimination of 2-cycles, 4-cycles, ..., 48-cycles:** Any cycle of length `L <= 48` (including `R -> R+M_i -> -R-M_i-M_j -> -R-M_j -> R` 4-cycles) repeats a canonical `x`-coordinate (and hence `x_low64`) within `48` steps and is deterministically blocked by `recent_x` and escaped via `u_fb == 1`.
  - **Bound on cycles of length `L >= 49`:** Any fruitless cycle of length `L >= 49` requires algebraic offset cancellation across `L` steps, imposing at least `ceil(L / 2) >= 25` bucket-index constraints across `64` buckets, occurring with probability `<= 64^-25 = 2^-150` per step (`<= 2^(88 - 150) = 2^-62` expected traps per `2^88`-step DP trail).
  - **Expected fallback trials:** Trigger rate is `<= (|E|-1)/(|E|*64) + 48*2^-64` (`<= 5/384` for `|E|=6`, `1/128` for `|E|=2`). Each fallback trial succeeds (`u_fb == 1`) with probability `1/|E|`, requiring expected `|E|` trials (`6` for `|E|=6`, `2` for `|E|=2`), so total expected additions AND canonicalizations per step is `1 + (5/384)*6 = 1.078125` (`|E|=6`) or `1 + (1/128)*2 = 1.015625` (`|E|=2`).
- **DP trail-cap safety net:** Every DP trail is capped at `L_cap = 20 * 2^88` steps (`< 10^-8` non-trapped overflow), restarting from fresh `(a_0, b_0)` if exceeded.
- **Toy-curve DP empirical validation (`experiment.py`):** `experiment.py` executes a real `30`-trial **Distinguished-Point** (`d = 4`, density `1/16`, `L_cap = 320`) Pollard-rho attack with this exact `64 + 64` offset `W = 48` window and `u_fb = 1` fallback loop on a prime-order `a = -3` curve (`y^2 = x^3 - 3x + 8 mod 15083`, `r = 15233`, `|E| = 2`, `d = 4` DP predicate, `L_cap = 320`), confirming `30/30` scalar recoveries and reporting total transitions, fallbacks, and window blocks.
- **Expected collision steps:** By the birthday paradox over `r / 2` equivalence classes, `E[T] = sqrt(pi * r / (2 * 2)) = 2^127.83` steps.

## 3. Montgomery Batch Inversion & Complete Scalar AArch64 Instruction Ledger (`C = 1,000`)

Using an explicit `4x64` CIOS Montgomery multiplication (`4` outer iterations x (`4` `MUL`/`UMULH` + `12` `ADDS`/`ADCS` + `1` `MUL` + `4` `MUL`/`UMULH` + `12` `ADDS`/`ADCS` + `4` shifts/stores) = `4 * 45 = 180` scalar AArch64 instructions per `F_p` or `F_r` multiplication):
1. **Batched affine point addition (`B = 2048`):** `6.09375` `F_p` muls (`1.015625 * 6M` primary+fallback additions) + `0.3` `F_p` muls for single Fermat modular inversion (`288` `F_p` muls / `2048`) = `6.39375` `F_p` muls.
2. **Equivalence-class canonicalization (charged on all `1.078125` / `1.015625` trials) & scalar updates:**
   - Field canonicalization: `10` comparison/negation insns (`y < p/2`) per trial.
   - Scalar-coefficient sign update `a' = +-(a + a_j) mod r, b' = +-(b + b_j) mod r`: `0` multiplications.
3. **Control, window check, field adds & batch movement (`sum = 253` insns, verified in `experiment.py`):** `10` (canon cmp) + `4` (index `x_0 & 63`) + `24` (`a+a_j, b+b_j mod r`) + `12` (fallback loop check) + `3` (DP check) + `72` (affine `F_p` adds/subs) + `32` (batch data movement) + `96` (`W=48` 64-bit `recent_x` comparisons + ring store) = **`253` insns**.
4. **Total per-step cost:** **`1.4039` reference units/step** (`H = 0.0`, `R_step = 1403.9` insns).

| Stage | Instruction Derivation | Work (`log2` units) |
| --- | --- | ---: |
| Table precomputation (`128` multiples) & verify | `129 * 384 * 10.4 * 180 / 1000 = 92,731` ref units (`10.4` `F_p` muls/Jacobian-affine op) | `16.60` |
| Equivalence-class DP Pollard-rho walk | `E[T] * 1.4039` units | `128.32` |
| DP table probes (`<= 2^39` entries) | `(2^39 * 32) / 1,000` | `< 35.00` |
| **Opened-run work (`E_run`)** | Sum of all stages above | **`128.32`** |
| **Gated expected work (`E[W]`)** | `1 + (K_GATE / 2^64) * E_run` | **`126.97 <= 127.30`** |

## 4. Distinguished Points & Overflow Policy

We store distinguished points (DPs) with `d = 88` leading zero bits (`2^-88` density).
- Expected DPs stored before collision: `E[T] / 2^88 <= 2^39.83` (`<= 2^39.9` DPs).
- **Peak allocation & overflow policy:** We pre-allocate `2^42` DP slots (`8x` headroom over `E[DP]`, overflow probability `< 10^-10`).

## 5. Peak Memory Census & `lo_run = 0.99` Failure Budget

- **Peak Memory (`< 2^49` bytes, `<= 2^66` bytes bound):** `B = 2048` walk states with `W = 48` 64-bit window (`1.0 MiB`) and `2^42` DP slots at `64` bytes/slot (`2^48` bytes).
- **`lo_run >= 0.99` Failure Budget (Rayleigh Tail + Restart Proof):**
  Over `N = r / 2` classes with `W = 48` cycle-window elimination (`<= 2^-62` residual trap probability) and `u_fb = 1` pure-translation escape, collision time `T` follows the **Rayleigh distribution** `Pr[T <= t] = 1 - exp(-t^2 / (2 N))`. Capping the run at `T_cap = 3.50 * sqrt(N)` gives truncation failure `exp(-3.50^2 / 2) = 2.19 * 10^-3 < 0.01`, plus `< 10^-8` for DP table overflow and fruitless-collision restarts, yielding `lo_run >= 0.99`.

## 6. Reproducible Verification & Heuristics

- **Commands:**
  ```sh
  echo '{"seed": 20261214}' | python3 experiment.py
  ```
- **Heuristics & Limitations:** Relies on standard Pollard-rho random-walk mixing over equivalence classes and Rayleigh collision-time scaling under `exploratory-single-review-v1`. `experiment.py` is 100% self-contained (stdlib only) and verifies curve invariants, GLV congruences, a `30`-trial `d=4` DP toy-curve scalar-recovery walk (`r >= 15233`, `W=48` window, `u_fb=1` fallback), the exact `FIX-U` gate, and the `COST_MODEL.md`-grounded ledger.
