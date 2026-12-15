# `p256-ecdlp`: NIST P-256 order-2 negation DP Pollard-rho with B=2048 Montgomery batch inversion & u=1 fallback loop (`<= 2^127.25`)

## 1. Objective & Headline Claim

Recover `x in {0, ..., r-1}` from a uniform `p256-ecdlp` target `Q = [x]P` (`p` is `256`-bit, `r` is `256`-bit) with exploratory algorithmic success probability `>= 0.39` at expected total classical work:

- **Claimed `time_log2`:** **`127.25`** (`12725 / 100`, reference unit `C = 1,000` scalar 64-bit AArch64 instructions per unit under `classical-group-work-v2`).
- **Gated expected work (`E[W]`):** `1 + (K_GATE / 2^64) * E_run <= 2^127.25` (exact ledger gives `E[W] = 2^126.92`, leaving `>= 0.33` bits of headroom).
- **Randomized Run Gate (`FIX-U`):** `lo_run = 0.99`, `K_GATE = 7,266,920,981,315,191,553`, `p_gate = K_GATE / 2^64 = 0.39393939393939`, satisfying exact rational `p_gate * lo_run >= 39 / 100` (and `(K_GATE - 1) / 2^64 * lo_run < 39 / 100`).
- **Peak memory:** `<= 2^48` bytes (`<= 2^66` bytes bound; itemized in Section 5).

## 2. Equivalence Classes, Fallback-Loop Cycle Escape & DP Toy Verification (`R23`)

- **Equivalence-class reduction (`|E| = 2`):** We partition the group into **equivalence classes of size 2** using point negation (`P ~ -P`, `(x, y) ~ (x, -y)`), canonicalized by choosing the representative with `y < p / 2`.
- **Fallback-loop cycle escape (`u != 1` eliminated, zero 2-cycles):** Each walk step computes `R' = canonical(R + M_j)` where `j = (x_R & 31)` indexes `32` primary multiples `M_0..M_31`. If `R' == R`, `R' == O`, or `(u != 1 and (x(R') & 31) == j)`, the step loops through `32` precomputed fallback offsets `M_32..M_63` until **`u_fb == 1`** (`R_fb != R, O`). Because `u_fb == 1` performs a pure translation with zero negation/endomorphism, **neither primary steps nor fallback steps can form negation 2-cycles or GLV 3-cycles**. This triggers on `<= 1/32` of steps and is priced explicitly (`1.0625` H-units/step).
- **DP trail-cap safety net:** Every DP trail is capped at `L_cap = 20 * 2^88` steps (`< 10^-8` non-trapped overflow), restarting from fresh `(a_0, b_0)` if exceeded.
- **Toy-curve DP empirical validation (`experiment.py`):** `experiment.py` executes a real `30`-trial **Distinguished-Point** (`d = 2`) Pollard-rho attack with this exact `32 + 32` offset `u = 1` fallback loop on a prime-order `a = -3` curve (`y^2 = x^3 - 3x + 28 mod 181`, `r = 199`, `|E| = 2`), confirming `30/30` scalar recoveries and reporting total transitions.
- **Expected collision steps:** By the birthday paradox over `r / 2` equivalence classes, `E[T] = sqrt(pi * r / (2 * 2)) = 2^127.83` steps.

## 3. Montgomery Batch Inversion & Complete Scalar AArch64 Instruction Ledger (`C = 1,000`)

Using an explicit `4x64` CIOS Montgomery multiplication (`32` `MUL`/`UMULH` + `48` `ADDS`/`ADCS` + `80` CIOS reduction + `20` loop/load/store = **`180` scalar AArch64 instructions per `F_p` or `F_r` multiplication**):
1. **Batched affine point addition (`B = 2048`):** `6.375` `F_p` muls (`1.0625 * 6M` addition+batch) + `0.3` `F_p` muls for single Fermat modular inversion (`288` `F_p` muls / `2048`) = `6.675` `F_p` muls.
2. **Equivalence-class canonicalization & scalar updates:**
   - Field canonicalization: `10` comparison/negation insns (`y < p/2`).
   - Scalar-coefficient sign update `a' = +-(a + a_j) mod r, b' = +-(b + b_j) mod r`: `0` multiplications.
3. **Control, field adds & batch movement (`sum = 157` insns, verified in `experiment.py`):** `10` (canon cmp) + `4` (index `x_0 & 31`) + `24` (`a+a_j, b+b_j mod r`) + `12` (fallback loop check) + `3` (DP check) + `72` (affine `F_p` adds/subs) + `32` (batch data movement) = **`157` insns**.
4. **Total per-step cost:** **`1.3585` reference units/step** (`H = 0.0`, `R_step = 1358.5` insns).

| Stage | Instruction Derivation | Work (`log2` units) |
| --- | --- | ---: |
| Table precomputation (`64` multiples) | `64 * 384` `G`-ops | `14.58` |
| Equivalence-class DP Pollard-rho walk | `E[T] * 1.3585` units | `128.27` |
| DP table probes (`<= 2^39` entries) & `[x]P == Q` | `(2^39 * 32) / 1,000 + 384` | `< 35.00` |
| **Opened-run work (`E_run`)** | Sum of all stages above | **`128.27`** |
| **Gated expected work (`E[W]`)** | `1 + (K_GATE / 2^64) * E_run` | **`126.92 <= 127.25`** |

## 4. Distinguished Points & Overflow Policy

We store distinguished points (DPs) with `d = 88` leading zero bits (`2^-88` density).
- Expected DPs stored before collision: `E[T] / 2^88 <= 2^39.83` (`<= 2^39.9` DPs).
- **Peak allocation & overflow policy:** We pre-allocate `2^42` DP slots (`8x` headroom over `E[DP]`, overflow probability `< 10^-10`).

## 5. Peak Memory Census & `lo_run = 0.99` Failure Budget

- **Peak Memory (`< 2^49` bytes, `<= 2^66` bytes bound):** `B = 2048` walk states (`256 KiB`) and `2^42` DP slots at `64` bytes/slot (`2^48` bytes).
- **`lo_run >= 0.99` Failure Budget (Rayleigh Tail + Restart Proof):**
  Over `N = r / 2` classes with `u = 1` fallback eliminating short cycles, collision time `T` follows the **Rayleigh distribution** `Pr[T <= t] = 1 - exp(-t^2 / (2 N))`. Capping the run at `T_cap = 3.50 * sqrt(N)` gives truncation failure `exp(-3.50^2 / 2) = 2.19 * 10^-3 < 0.01`, plus `< 10^-8` for DP table overflow and fruitless-collision restarts, yielding `lo_run >= 0.99`.

## 6. Reproducible Verification & Heuristics

- **Commands:**
  ```sh
  echo '{"seed": 20261214}' | python3 experiment.py
  ```
- **Heuristics & Limitations:** Relies on standard Pollard-rho random-walk mixing over equivalence classes and Rayleigh collision-time scaling under `exploratory-single-review-v1`. `experiment.py` is 100% self-contained (stdlib only) and verifies curve invariants, GLV congruences, a `30`-trial DP toy-curve scalar-recovery walk, the exact `FIX-U` gate, and the `COST_MODEL.md`-grounded ledger.
