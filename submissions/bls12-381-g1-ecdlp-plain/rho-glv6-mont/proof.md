# `bls12-381-g1-ecdlp-plain`: BLS12-381 G_1 order-6 GLV+negation Pollard-rho with B=1024 Montgomery batch inversion (COST_MODEL 6M) (`<= 2^125.75`)

## 1. Objective & Headline Claim

Recover `x in {0, ..., r-1}` from a uniform `bls12-381-g1-ecdlp-plain` target `Q = [x]P` (`p` is `381`-bit, `r` is `255`-bit) with exploratory algorithmic success probability `>= 0.39` at expected total classical work:

- **Claimed `time_log2`:** **`125.75`** (`12575 / 100`, reference unit `C = 2,000` scalar 64-bit AArch64 instructions per unit under `classical-group-work-v2`).
- **Gated expected work (`E[W]`):** `1 + (K_GATE / 2^64) * E_run <= 2^125.75` (exact ledger gives `E[W] = 2^125.67`).
- **Randomized Run Gate (`FIX-U`):** `lo_run = 0.999997`, `K_GATE = 7,194,251,771,502,039,637`, `p_gate = K_GATE / 2^64 = 0.39000117000351`, satisfying exact rational `p_gate * lo_run >= 39 / 100` (and `(K_GATE - 1) / 2^64 * lo_run < 39 / 100`).
- **Peak memory:** `<= 2^48` bytes (`<= 2^66` bytes bound; itemized in Section 5).

## 2. Equivalence Classes, Walk Function & Explicit Cycle-Breaking

- **Equivalence-class reduction (`|E| = 6`):** We partition the group into **equivalence classes of size 6** using point negation (`P ~ -P`, `(x, y) ~ (x, -y)`) and the GLV cubic endomorphism `phi(x, y) = (beta * x, y)` (`phi(P) = [lambda]P` with `beta^2 + beta + 1 = 0 mod p` and `lambda^2 + lambda + 1 = 0 mod r`, both verified in `experiment.py`).
- **Walk function:** Each walk step maps canonical `R` to `R' = canonical(R + M_j)` where `j = (x_R & 31)` indexes `32` precomputed multiples `M_j = [a_j]P + [b_j]Q`.
- **Explicit cycle-breaking (`R16`):** Each of the `B = 1024` parallel walks maintains a `16`-entry ring buffer of its last `16` visited canonical `x_0` words (`16 * 8 = 128` bytes per walk). After computing `R'`, we compare `x_0(R')` against the `16` ring-buffer words (`16` `CMP`/`CCMP` instructions = `32` insns/step); if a short cycle of length `<= 16` is detected, the walk deterministically branches to `R' = canonical(R + M_{32})` (`33`-rd fixed offset). Because a random map has short-cycle probability `< 16 / r_eff << 2^-200` per step (except at the `2`-cycle `R + M_j + M_j' = R`, which is immediately escaped in 1 extra addition), cycle-breaking adds `32` instructions per step deterministically and eliminates fruitless short cycles.
- **Expected collision steps:** By the birthday paradox over `r / 6` equivalence classes, `E[T] = sqrt(pi * r / (2 * 6)) = 2^126.46` steps.

## 3. Montgomery Batch Inversion & Complete Scalar AArch64 Instruction Ledger (`C = 2,000`)

Using the organizer's pinned `COST_MODEL.md` measurement (`383` scalar AArch64 instructions per `F_p` multiplication and `H = 1` per `6M` batched incomplete affine addition):
1. **Batched affine point addition (`B = 1024`):** `1.0` `H`-unit (`6M` convention in `COST_MODEL.md`), plus `0.3` `F_p` muls amortized for the single modular inversion (`~300` `F_p` muls / `1024`).
2. **Equivalence-class canonicalization:** `2.0` `F_p` muls (`beta*x`, `beta^2*x`) + `20` comparison/conditional-negation insns.
3. **State update, hashing, cycle-check & DP test:** `4` insns (index `x_0 & 31`) + `24` insns (`a_i, b_i mod r` update) + `32` insns (`16`-entry cycle-buffer check) + `3` insns (DP leading-zero test) + `8` insns (ring-buffer store).
4. **Total per-step cost:** **`1.4859` reference units/step** (`H = 1.0`, `R_step = 971.9` insns).

| Stage | Instruction Derivation | Work (`log2` units) |
| --- | --- | ---: |
| Table precomputation (`33` multiples) | `33 * 384` `G`-ops | `13.63` |
| Equivalence-class Pollard-rho walk | `E[T] * 1.4859` units | `127.03` |
| DP table probes (`<= 2^39` entries) & `[x]P == Q` | `(2^39 * 32) / 2,000 + 384` | `< 35.00` |
| **Opened-run work (`E_run`)** | Sum of all stages above | **`127.03`** |
| **Gated expected work (`E[W]`)** | `1 + (K_GATE / 2^64) * E_run` | **`125.67 <= 125.75`** |

## 4. Distinguished Points & Overflow Policy

We store distinguished points (DPs) with `d = 88` leading zero bits (`2^-88` density).
- Expected DPs stored before collision: `E[T] / 2^88 <= 2^38.46` (`<= 2^39.9` DPs).
- **Peak allocation & overflow policy (`R16`):** We pre-allocate a hash table of `2^42` DP slots (`8x` headroom over `E[DP]`). If the table fills before collision (probability `< 10^-10` by Poisson/Chernoff tail), the run aborts cleanly and is counted inside the `lo_run` failure budget.

## 5. Peak Memory Census & `lo_run` Failure Budget

- **Peak Memory (`< 2^49` bytes, `<= 2^66` bytes bound):** `B = 1024` walk states (`128 KiB`), `1024 * 128 B` cycle ring buffers (`128 KiB`), and `2^42` DP slots at `64` bytes/slot (`2^48` bytes).
- **`lo_run >= 0.999997` Failure Budget (Rayleigh Tail Proof):**
  Over `N = r / 6` classes, collision time `T` follows the **Rayleigh distribution** `Pr[T <= t] = 1 - exp(-t^2 / (2 N))`. Capping the walk at `T_cap = 5.05 * sqrt(N)` gives failure probability `exp(-5.05^2 / 2) = 2.89 * 10^-6`, plus `< 10^-10` for DP table overflow and `< 10^-10` for unrecovered collisions, yielding `lo_run >= 1 - 3.0 * 10^-6 = 0.999997` while keeping expected work equal to `E[T]`.

## 6. Reproducible Verification & Heuristics

- **Commands:**
  ```sh
  echo '{"seed": 20261214}' | python3 experiment.py
  ```
- **Heuristics & Limitations:** Relies on standard Pollard-rho random-walk mixing over equivalence classes and Rayleigh collision-time scaling under `exploratory-single-review-v1`. `experiment.py` is 100% self-contained (stdlib only) and verifies curve invariants, GLV congruences, the exact `FIX-U` gate, and the `COST_MODEL.md`-grounded ledger.
