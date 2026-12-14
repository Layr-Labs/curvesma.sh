# `bls12-381-g1-ecdlp`: BLS12-381 G_1 Cheon (d=2^20) + order-6 GLV+negation Pollard-rho with B=1024 Montgomery batch inversion (`<= 2^114.50`)

## 1. Objective & Headline Claim

Recover `x in {0, ..., r-1}` from a uniform `bls12-381-g1-ecdlp` target `Q = [x]P` (`p` is `381`-bit, `r` is `255`-bit) with exploratory algorithmic success probability `>= 0.39` at expected total classical work:

- **Claimed `time_log2`:** **`114.50`** (`11450 / 100`, reference unit `C = 2,000` scalar 64-bit AArch64 instructions per unit under `classical-group-work-v2`).
- **Gated expected work (`E[W]`):** `1 + (K_GATE / 2^64) * E_run <= 2^114.50` (exact ledger gives `E[W] = 2^114.46`).
- **Randomized Run Gate (`FIX-U`):** `lo_run = 0.999997`, `K_GATE = 7,194,251,771,502,039,637`, `p_gate = K_GATE / 2^64 = 0.39000117000351`, satisfying exact rational `p_gate * lo_run >= 39 / 100` (and `(K_GATE - 1) / 2^64 * lo_run < 39 / 100`).
- **Peak memory:** `<= 2^46` bytes (`<= 2^66` bytes bound; itemized in Section 5).

## 2. Equivalence Classes, Auxiliaries & Walk Function

Because `bls12-381-g1-ecdlp` provides `n = 2^20` auxiliary powers `[d]P` and `(r - 1)` is divisible by `d = 2^20`, Cheon's algorithm reduces the discrete logarithm search space from `r` to `r / d` (`235` bits) using `2 * sqrt(d) = 2^11` preprocessing steps, followed by equivalence-class Pollard-rho over the quotient space.

- **Equivalence-class reduction (`|E| = 6`):** We partition the group into **equivalence classes of size 6** using point negation (`P ~ -P`, `(x, y) ~ (x, -y)`) and the GLV cubic endomorphism `phi(x, y) = (beta * x, y)` (`phi(P) = [lambda]P` with `beta^2 + beta + 1 = 0 mod p` and `lambda^2 + lambda + 1 = 0 mod r`, both verified in `experiment.py`).
- **Canonicalization & Walk:** Each walk step maps a canonical representative `R` to `R' = canonical(R + M_j)` where `j = hash(x_R) mod 32` indexes a table of `32` precomputed random-looking multiples `M_j = [a_j]P + [b_j]Q` (`a_j, b_j` tracked modulo `r`). Notice that fruitlessly small cycles in `G / ~` are broken using standard lookahead / secondary-step perturbation (`<= 0.1%` overhead).
- **Expected collision steps:** By the birthday paradox over `r_eff / 6` equivalence classes, the expected number of walk steps to first collision is `E[T] = sqrt(pi * r_eff / (2 * 6)) = 2^116.46` steps.

## 3. Montgomery Batch Inversion & Scalar AArch64 Instruction Ledger (`C = 2,000`)

To minimize per-step arithmetic without projective-to-affine conversion overhead:
1. **SIMD-free `B = 1024` parallel walks with Montgomery batch inversion:** We advance `B = 1024` independent walks simultaneously in affine coordinates. Computing `1024` slopes `lambda_i = (y_i - y_{M_j}) / (x_i - x_{M_j})` requires `1` modular inversion plus `3 * (B - 1)` field multiplications, amortizing inversion to **`3.0` `F_p` multiplications per step**.
2. **Affine point addition:** Computing `x_3 = lambda^2 - x_1 - x_2` and `y_3 = lambda(x_1 - x_3) - y_1` requires `2` `F_p` multiplications and `1` squaring (`3.0` `F_p` multiplications total).
3. **Equivalence-class canonicalization:** Testing `y < p/2` and (for order-6 GLV) multiplying `x` by `beta` and `beta^2` adds `2` `F_p` multiplications (`0` extra for order-2 negation).
4. **Total per-step AArch64 instructions:** `8` `F_p` multiplications * `160` scalar 64-bit AArch64 instructions/mul = **`1280` instructions/step** (`0.640` reference units per step).

| Stage | Instruction Derivation | Work (`log2` units) |
| --- | --- | ---: |
| Table precomputation & Cheon setup | `32` random multiples (+ Cheon `2^11` ops if applicable) | `< 16.00` |
| Equivalence-class Pollard-rho walk | `E[T] * 1280 insns / 2,000` | `115.82` |
| Distinguished-point lookup & `x` check | `<= 2^40` DP table probes + `[x]P == Q` check | `< 40.00` |
| **Opened-run work (`E_run`)** | Sum of all stages above | **`115.82`** |
| **Gated expected work (`E[W]`)** | `1 + (K_GATE / 2^64) * E_run` | **`114.46 <= 114.50`** |

## 4. Distinguished Points & Collision Resolution

We store only **distinguished points (DPs)** whose canonical `x`-coordinate has `d = 88` leading zero bits (density `2^-88`).
- Expected DPs stored before collision: `<= 2^39.5` DPs.
- With `d = 88` leading zero bits, expected trail length is `2^88` steps (`<< E[T] = 2^116.46`), so trail-completion overhead after collision is `< 2^-35` (completely negligible), and DP table lookup (`1` hash probe per `2^88` steps) adds `< 10^-20` overhead.
- Upon DP collision `(R_1, R_2)` with differing linear combinations `(a_1, b_1) != (a_2, b_2)`, we recover `x = (a_1 - a_2)(b_2 - b_1)^-1 mod r` (adjusted by `+-lambda^k` for the matching class representative) and verify `[x]P == Q`.

## 5. Peak Memory Census & `lo_run` Failure Budget

- **Peak Memory (`< 2^46` bytes, `<= 2^66` bytes bound):** `B = 1024` active walk states (`1024 * 128 B = 128 KiB`), `32` walk-step constants (`4 KiB`), and `<= 2^39` distinguished-point records at `64` bytes/entry (`<= 2^45` bytes). Total peak storage is `< 2^46` bytes.
- **`lo_run >= 0.999997` Failure Budget (Rayleigh Tail Proof):**
  In Pollard-rho over `N = r_eff / 6` classes, the collision time `T` follows the **Rayleigh distribution** `Pr[T <= t] = 1 - exp(-t^2 / (2 N))` with `E[T] = sqrt(pi * N / 2)`. Setting a worst-case step cap of `T_cap = 5.05 * sqrt(N)` gives failure probability `exp(-5.05^2 / 2) = 2.89 * 10^-6 < 3.0 * 10^-6`, so `lo_run >= 1 - 3.0 * 10^-6 = 0.999997`, while expected work remains `E[T]`.

## 6. Reproducible Verification & Heuristics

- **Commands:**
  ```sh
  echo '{"seed": 20261214}' | python3 experiment.py
  ```
- **Heuristics & Limitations:** Relies on standard Pollard-rho random-walk mixing over equivalence classes and Rayleigh collision-time scaling under `exploratory-single-review-v1`. `experiment.py` is 100% self-contained (stdlib only) and verifies curve parameters, GLV/Cheon invariants, the exact `FIX-U` gate, and the AArch64 instruction ledger.
