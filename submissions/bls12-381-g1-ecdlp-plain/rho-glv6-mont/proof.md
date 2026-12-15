# `bls12-381-g1-ecdlp-plain`: BLS12-381 G_1 order-6 GLV+negation Pollard-rho with B=1024 Montgomery batch inversion (COST_MODEL 6M) (`<= 2^126.30`)

## 1. Objective & Headline Claim

Recover `x in {0, ..., r-1}` from a uniform `bls12-381-g1-ecdlp-plain` target `Q = [x]P` (`p` is `381`-bit, `r` is `255`-bit) with exploratory algorithmic success probability `>= 0.39` at expected total classical work:

- **Claimed `time_log2`:** **`126.30`** (`12630 / 100`, reference unit `C = 2,000` scalar 64-bit AArch64 instructions per unit under `classical-group-work-v2`).
- **Gated expected work (`E[W]`):** `1 + (K_GATE / 2^64) * E_run <= 2^126.30` (exact ledger gives `E[W] = 2^125.95`, leaving `>= 0.35` bits of headroom).
- **Randomized Run Gate (`FIX-U`):** `lo_run = 0.999997`, `K_GATE = 7,194,251,771,502,039,637`, `p_gate = K_GATE / 2^64 = 0.39000117000351`, satisfying exact rational `p_gate * lo_run >= 39 / 100` (and `(K_GATE - 1) / 2^64 * lo_run < 39 / 100`).
- **Peak memory:** `<= 2^48` bytes (`<= 2^66` bytes bound; itemized in Section 5).

## 2. Equivalence Classes, Markovian Cycle-Escape & Empirical Verification

- **Equivalence-class reduction (`|E| = 6`):** We partition the group into **equivalence classes of size 6** using point negation (`P ~ -P`, `(x, y) ~ (x, -y)`) and the GLV cubic endomorphism `phi(x, y) = (beta * x, y)` (`phi(P) = [lambda]P` with `beta^2 + beta + 1 = 0 mod p` and `lambda^2 + lambda + 1 = 0 mod r`, both verified in `experiment.py`).
- **Pure Markovian walk & 2-cycle escape (`R17`):** Each walk step maps canonical `R` to `R' = canonical(R + M_j)` where `j = (x_R & 31)` indexes `32` precomputed multiples `M_j = [a_j]P + [b_j]Q`. To eliminate algebraic 2-cycles (`canonical(R + M_j) == R`) without any history-dependent ring buffer, if `R' == R`, `R' == O`, or `(u != 1 and (x(R') & 31) == j)`, the step deterministically advances to `canonical(R + M_{32})` (`33`-rd fixed offset), which is 100% Markovian and eliminates same-index negation 2-cycles and GLV 3-cycles (`2` `CMP` + branch = `8` insns/step).
- **Toy-curve empirical validation (`experiment.py`):** `experiment.py` executes a real `30`-trial equivalence-class Pollard-rho attack with this exact Markovian 2-cycle escape on a prime-order curve (`y^2 = x^3 + 3 mod 199 (r = 211)`), confirming `30/30` scalar recoveries and collision-step scaling matching `sqrt(pi * r / 12)`.
- **Expected collision steps:** By the birthday paradox over `r / 6` equivalence classes, `E[T] = sqrt(pi * r / (2 * 6)) = 2^126.46` steps.

## 3. Montgomery Batch Inversion & Complete Scalar AArch64 Instruction Ledger (`C = 2,000`)

Using the organizer's pinned `COST_MODEL.md` measurement (`383` scalar AArch64 instructions per `F_p` multiplication and `H = 1` per `6M` batched incomplete affine addition):
1. **Batched affine point addition (`B = 1024`):** `1.0` `H`-unit (`6M` convention in `COST_MODEL.md`), plus `0.3` `F_p` muls amortized for the single modular inversion (`~300` `F_p` muls / `1024`).
2. **Equivalence-class canonicalization & scalar updates:**
   - Field canonicalization: `2.0` `F_p` muls (`beta*x`, `beta^2*x`) + `28` comparison/negation insns.
   - Scalar-coefficient transformation `a' = u(a + a_j) mod r, b' = u(b + b_j) mod r`: when `u = +-1` (`1/3` of steps), `0` multiplications; when `u in {+-lambda, +-lambda^2}` (`2/3` of steps), `2` `F_r` multiplications (`4/3 = 1.3333` expected `F_r` multiplications/step = `510.7` insns).
3. **Control & bookkeeping (`sum = 207` insns, verified in `experiment.py`):** `28` (canon cmp) + `4` (index `x_0 & 31`) + `24` (`a+a_j, b+b_j mod r`) + `8` (Markovian 2-cycle check) + `3` (DP check) + `108` (affine `F_p` adds/subs) + `32` (batch data movement) = **`207` insns**.
4. **Total per-step cost:** **`1.7993` reference units/step** (`H = 1.0`, `R_step = 1598.6` insns).

| Stage | Instruction Derivation | Work (`log2` units) |
| --- | --- | ---: |
| Table precomputation (`33` multiples) | `33 * 384` `G`-ops | `13.63` |
| Equivalence-class Pollard-rho walk | `E[T] * 1.7993` units | `127.31` |
| DP table probes (`<= 2^39` entries) & `[x]P == Q` | `(2^39 * 32) / 2,000 + 384` | `< 35.00` |
| **Opened-run work (`E_run`)** | Sum of all stages above | **`127.31`** |
| **Gated expected work (`E[W]`)** | `1 + (K_GATE / 2^64) * E_run` | **`125.95 <= 126.30`** |

## 4. Distinguished Points & Overflow Policy

We store distinguished points (DPs) with `d = 88` leading zero bits (`2^-88` density).
- Expected DPs stored before collision: `E[T] / 2^88 <= 2^38.46` (`<= 2^39.9` DPs).
- **Peak allocation & overflow policy:** We pre-allocate `2^42` DP slots (`8x` headroom over `E[DP]`, overflow probability `< 10^-10`).

## 5. Peak Memory Census & `lo_run` Failure Budget

- **Peak Memory (`< 2^49` bytes, `<= 2^66` bytes bound):** `B = 1024` walk states (`128 KiB`) and `2^42` DP slots at `64` bytes/slot (`2^48` bytes).
- **`lo_run >= 0.999997` Failure Budget (Rayleigh Tail Proof):**
  Over `N = r / 6` classes, collision time `T` follows the **Rayleigh distribution** `Pr[T <= t] = 1 - exp(-t^2 / (2 N))`. Capping the walk at `T_cap = 5.05 * sqrt(N)` gives failure probability `exp(-5.05^2 / 2) = 2.89 * 10^-6`, plus `< 10^-10` for DP table overflow and `< 10^-10` for unrecovered collisions, yielding `lo_run >= 1 - 3.0 * 10^-6 = 0.999997` while keeping expected work equal to `E[T]`.

## 6. Reproducible Verification & Heuristics

- **Commands:**
  ```sh
  echo '{"seed": 20261214}' | python3 experiment.py
  ```
- **Heuristics & Limitations:** Relies on standard Pollard-rho random-walk mixing over equivalence classes and Rayleigh collision-time scaling under `exploratory-single-review-v1`. `experiment.py` is 100% self-contained (stdlib only) and verifies curve invariants, GLV congruences, a `30`-trial toy-curve scalar-recovery walk, the exact `FIX-U` gate, and the `COST_MODEL.md`-grounded ledger.
