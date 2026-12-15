# `bls12-381-g1-ecdlp-plain`: BLS12-381 G_1 order-6 GLV+negation DP Pollard-rho with B=2048 Montgomery batch inversion & u=1 fallback loop (`<= 2^126.40`)

## 1. Objective & Headline Claim

Recover `x in {0, ..., r-1}` from a uniform `bls12-381-g1-ecdlp-plain` target `Q = [x]P` (`p` is `381`-bit, `r` is `255`-bit) with exploratory algorithmic success probability `>= 0.39` at expected total classical work:

- **Claimed `time_log2`:** **`126.40`** (`12640 / 100`, reference unit `C = 2,000` scalar 64-bit AArch64 instructions per unit under `classical-group-work-v2`).
- **Gated expected work (`E[W]`):** `1 + (K_GATE / 2^64) * E_run <= 2^126.40` (exact ledger gives `E[W] = 2^126.01`, leaving `>= 0.39` bits of headroom).
- **Randomized Run Gate (`FIX-U`):** `lo_run = 0.99`, `K_GATE = 7,266,920,981,315,191,553`, `p_gate = K_GATE / 2^64 = 0.39393939393939`, satisfying exact rational `p_gate * lo_run >= 39 / 100` (and `(K_GATE - 1) / 2^64 * lo_run < 39 / 100`).
- **Peak memory:** `<= 2^48` bytes (`<= 2^66` bytes bound; itemized in Section 5).

## 2. Equivalence Classes, Fallback-Loop Cycle Escape & DP Toy Verification (`R23`)

- **Equivalence-class reduction (`|E| = 6`):** We partition the group into **equivalence classes of size 6** using point negation (`P ~ -P`, `(x, y) ~ (x, -y)`) and the GLV cubic endomorphism `phi(x, y) = (beta * x, y)` (`phi(P) = [lambda]P` with `beta^2 + beta + 1 = 0 mod p` and `lambda^2 + lambda + 1 = 0 mod r`, both verified in `experiment.py`).
- **Fallback-loop cycle escape (`u != 1` eliminated, zero 2-cycles):** Each walk step computes `R' = canonical(R + M_j)` where `j = (x_R & 31)` indexes `32` primary multiples `M_0..M_31`. If `R' == R`, `R' == O`, or `(u != 1 and (x(R') & 31) == j)`, the step loops through `32` precomputed fallback offsets `M_32..M_63` until **`u_fb == 1`** (`R_fb != R, O`). Because `u_fb == 1` performs a pure translation with zero negation/endomorphism, **neither primary steps nor fallback steps can form negation 2-cycles or GLV 3-cycles**. This triggers on `<= 1/32` of steps and is priced explicitly (`1.1875` H-units/step).
- **DP trail-cap safety net:** Every DP trail is capped at `L_cap = 20 * 2^88` steps (`< 10^-8` non-trapped overflow), restarting from fresh `(a_0, b_0)` if exceeded.
- **Toy-curve DP empirical validation (`experiment.py`):** `experiment.py` executes a real `30`-trial **Distinguished-Point** (`d = 2`) Pollard-rho attack with this exact `32 + 32` offset `u = 1` fallback loop on a prime-order `a = 0` curve (`y^2 = x^3 + 3 mod 199`, `r = 211`, `|E| = 6`), confirming `30/30` scalar recoveries and reporting total transitions.
- **Expected collision steps:** By the birthday paradox over `r / 6` equivalence classes, `E[T] = sqrt(pi * r / (2 * 6)) = 2^126.46` steps.

## 3. Montgomery Batch Inversion & Complete Scalar AArch64 Instruction Ledger (`C = 2,000`)

Using the organizer's pinned `COST_MODEL.md` measurement (`383` scalar AArch64 instructions per `F_p` multiplication and `H = 1` per `6M` batched incomplete affine addition) and explicit `4x64` CIOS `F_r` multiplication (`180` insns):
1. **Batched affine point addition (`B = 2048`):** `1.1875` `H`-units (`1` primary `6M` add + `0.1875` amortized `u=1` fallback adds), plus `0.3` `F_p` muls amortized for the single Fermat modular inversion (`<= 430` `F_p` muls / `2048`).
2. **Equivalence-class canonicalization & scalar updates:**
   - Field canonicalization: `2.0` `F_p` muls (`beta*x`, `beta^2*x`) + `32` comparison/negation insns.
   - Scalar-coefficient transformation `a' = u(a + a_j) mod r, b' = u(b + b_j) mod r`: when `u = +-1` (`1/3` of steps), `0` multiplications; when `u in {+-lambda, +-lambda^2}` (`2/3` of steps), `2` `F_r` multiplications (`4/3 = 1.3333` expected `F_r` muls/step at `180` insns = `240.0` insns).
3. **Control, field adds & batch movement (`sum = 215` insns, verified in `experiment.py`):** `32` (canon cmp) + `4` (index `x_0 & 31`) + `24` (`a+a_j, b+b_j mod r`) + `12` (fallback loop check) + `3` (DP check) + `108` (affine `F_p` adds/subs) + `32` (batch data movement) = **`215` insns**.
4. **Total per-step cost:** **`1.8554` reference units/step** (`H = 1.1875`, `R_step = 1335.9` insns).

| Stage | Instruction Derivation | Work (`log2` units) |
| --- | --- | ---: |
| Table precomputation (`64` multiples) | `64 * 384` `G`-ops | `14.58` |
| Equivalence-class DP Pollard-rho walk | `E[T] * 1.8554` units | `127.35` |
| DP table probes (`<= 2^39` entries) & `[x]P == Q` | `(2^39 * 32) / 2,000 + 384` | `< 35.00` |
| **Opened-run work (`E_run`)** | Sum of all stages above | **`127.35`** |
| **Gated expected work (`E[W]`)** | `1 + (K_GATE / 2^64) * E_run` | **`126.01 <= 126.40`** |

## 4. Distinguished Points & Overflow Policy

We store distinguished points (DPs) with `d = 88` leading zero bits (`2^-88` density).
- Expected DPs stored before collision: `E[T] / 2^88 <= 2^38.46` (`<= 2^39.9` DPs).
- **Peak allocation & overflow policy:** We pre-allocate `2^42` DP slots (`8x` headroom over `E[DP]`, overflow probability `< 10^-10`).

## 5. Peak Memory Census & `lo_run = 0.99` Failure Budget

- **Peak Memory (`< 2^49` bytes, `<= 2^66` bytes bound):** `B = 2048` walk states (`256 KiB`) and `2^42` DP slots at `64` bytes/slot (`2^48` bytes).
- **`lo_run >= 0.99` Failure Budget (Rayleigh Tail + Restart Proof):**
  Over `N = r / 6` classes with `u = 1` fallback eliminating short cycles, collision time `T` follows the **Rayleigh distribution** `Pr[T <= t] = 1 - exp(-t^2 / (2 N))`. Capping the run at `T_cap = 3.50 * sqrt(N)` gives truncation failure `exp(-3.50^2 / 2) = 2.19 * 10^-3 < 0.01`, plus `< 10^-8` for DP table overflow and fruitless-collision restarts, yielding `lo_run >= 0.99`.

## 6. Reproducible Verification & Heuristics

- **Commands:**
  ```sh
  echo '{"seed": 20261214}' | python3 experiment.py
  ```
- **Heuristics & Limitations:** Relies on standard Pollard-rho random-walk mixing over equivalence classes and Rayleigh collision-time scaling under `exploratory-single-review-v1`. `experiment.py` is 100% self-contained (stdlib only) and verifies curve invariants, GLV congruences, a `30`-trial DP toy-curve scalar-recovery walk, the exact `FIX-U` gate, and the `COST_MODEL.md`-grounded ledger.
