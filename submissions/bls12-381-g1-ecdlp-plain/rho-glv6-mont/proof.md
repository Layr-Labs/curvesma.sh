# `bls12-381-g1-ecdlp-plain`: BLS12-381 G_1 order-6 GLV+negation DP Pollard-rho with B=2048 Montgomery batch inversion, W=48 cycle window & u=1 fallback (`<= 2^126.40`)

## 1. Objective & Headline Claim

Recover `x in {0, ..., r-1}` from a uniform `bls12-381-g1-ecdlp-plain` target `Q = [x]P` (`p` is `381`-bit, `r` is `255`-bit) with exploratory algorithmic success probability `>= 0.39` at expected total classical work:

- **Claimed `time_log2`:** **`126.40`** (`12640 / 100`, reference unit `C = 2,000` scalar 64-bit AArch64 instructions per unit under `classical-group-work-v2`).
- **Gated expected work (`E[W]`):** `1 + (K_GATE / 2^64) * E_run <= 2^126.40` (exact ledger gives `E[W] = 2^126.04`, leaving `>= 0.36` bits of headroom).
- **Randomized Run Gate (`FIX-U`):** `lo_run = 0.95`, `K_GATE = 7,572,873,882,891,289,611`, `p_gate = K_GATE / 2^64 = 0.41052631578947`, satisfying exact rational `p_gate * lo_run >= 39 / 100` (and `(K_GATE - 1) / 2^64 * lo_run < 39 / 100`).
- **Peak memory:** `<= 2^48` bytes (`<= 2^66` bytes bound; itemized in Section 5).

## 2. Equivalence Classes, `W=48` Cycle Window, `u=1` Fallback & DP Toy Verification (`R24`)

- **Equivalence-class reduction (`|E| = 6`):** We partition the group into **equivalence classes of size 6** using point negation (`P ~ -P`, `(x, y) ~ (x, -y)`) and the GLV cubic endomorphism `phi(x, y) = (beta * x, y)` (`phi(P) = [lambda]P` with `beta^2 + beta + 1 = 0 mod p` and `lambda^2 + lambda + 1 = 0 mod r`, both verified in `experiment.py`).
- **Sliding-window short-cycle elimination (`W = 48`) + never-abandoned `u = 1` fallback:** Each walk maintains a `W = 48`-entry ring buffer `recent_x` of the low 64 bits of its last `48` canonical `x`-coordinates. Each step computes `R' = canonical(R + M_j)` for `j = x_R & 63` (`64` primary multiples `M_0..M_63`). If `R' == O`, `R' == R`, `(u != 1 and (x(R') & 63) == j)`, or `x(R')_low64 in recent_x`, the step enters an bounded pure-translation fallback loop (`t = 64..575`, `MAX_FB = 512`: `64` precomputed non-identity offsets plus up to `448` deterministic multiples of `M_64`) until **`u_fb == 1`** AND `x(R_fb)_low64 not in recent_x`.
  - **Elimination of 2-cycles, 4-cycles, ..., 48-cycles:** Any cycle of length `L <= 48` (including `R -> R+M_i -> -R-M_i-M_j -> -R-M_j -> R` 4-cycles) repeats a canonical `x`-coordinate (and hence `x_low64`) within `48` steps and is deterministically blocked by `recent_x` and escaped via `u_fb == 1`.
  - **Bound on cycles of length `L >= 49`:** Setup rejects/solves any `M_j == O` (`x = -a_j b_j^-1 mod r`), and if all `MAX_FB = 512` fallback offsets fail (`u_fb != 1` or `x_low64 in recent_x`), the trail restarts immediately from fresh `(a_0, b_0)`, guaranteeing strict termination in `<= 513` additions/step. Under uniform `1/6` canonicalization, exhaustion probability is `(5/6)^512 = 2^-134.6` per trigger (`2^-141.6` per step, `<= 2^-53.6` per `2^88`-step DP trail, `<= 2^-15` across the entire `2^126.46`-step run), so fallback restarts are negligible. Cycles of length `L >= 49` are governed by standard `exploratory-v1` Pollard-rho random-walk mixing and caught by `L_cap = 20 * 2^88` (`p_cycle <= 0.01`).
  - **Expected fallback trials:** Trigger rate is `<= (|E|-1)/(|E|*64) + 48*2^-64` (`<= 5/384` for `|E|=6`, `1/128` for `|E|=2`). Each fallback trial succeeds (`u_fb == 1`) with probability `1/|E|`, requiring expected `|E|` trials (`6` for `|E|=6`, `2` for `|E|=2`), so total expected additions AND canonicalizations per step is `1 + (5/384)*6 = 1.078125` (`|E|=6`) or `1 + (1/128)*2 = 1.015625` (`|E|=2`).
- **DP trail-cap safety net:** Every DP trail is capped at `L_cap = 20 * 2^88` steps (`< 10^-8` non-trapped overflow), restarting from fresh `(a_0, b_0)` if exceeded.
- **Toy-curve DP empirical validation (`experiment.py`):** `experiment.py` executes a real `30`-trial **Distinguished-Point** (`d = 4`, density `1/16`, `L_cap = 320`) Pollard-rho attack with this exact `64 + 64` offset `W = 48` window and `u_fb = 1` fallback loop on a prime-order `a = 0` curve (`y^2 = x^3 + 2 mod 15139`, `r = 15349`, `|E| = 6`, `d = 4` DP predicate, `L_cap = 320`), confirming `30/30` scalar recoveries and reporting total transitions, fallbacks, and window blocks.
- **Expected collision steps:** By the birthday paradox over `r / 6` equivalence classes, `E[T] = sqrt(pi * r / (2 * 6)) = 2^126.46` steps.

## 3. Montgomery Batch Inversion & Complete Scalar AArch64 Instruction Ledger (`C = 2,000`)

Using the organizer's pinned `COST_MODEL.md` measurement (`383` scalar AArch64 instructions per `F_p` multiplication and `H = 1` per `6M` batched incomplete affine addition) and an explicit `4x64` CIOS Montgomery multiplication (`4` outer iterations x (`4` `MUL`/`UMULH` + `12` `ADDS`/`ADCS` + `1` `MUL` + `4` `MUL`/`UMULH` + `12` `ADDS`/`ADCS` + `4` shifts/stores) = `4 * 45 = 180` scalar AArch64 instructions per `F_r` multiplication):
1. **Batched affine point addition (`B = 2048`):** `1.078125` `H`-units (`1.078125` primary+fallback `6M` adds), plus `0.3` `F_p` muls amortized for the single Fermat modular inversion (`<= 430` `F_p` muls / `2048`).
2. **Equivalence-class canonicalization (charged on all `1.078125` / `1.015625` trials) & scalar updates:**
   - Field canonicalization: `2.15625` `F_p` muls (`1.078125 * 2` for `beta*x`, `beta^2*x`) + `32` comparison/negation insns.
   - Scalar-coefficient transformation `a' = u(a + a_j) mod r, b' = u(b + b_j) mod r`: when `u = +-1` (`1/3` of primary steps) or `u_fb = 1` (all fallback steps), `0` multiplications; when `u in {+-lambda, +-lambda^2}` (`2/3` of primary steps), `2` `F_r` multiplications (`(1 - 5/384) * (4/3) = 1.3160` expected `F_r` muls/step at `180` insns = `236.9` insns).
3. **Control, window check, field adds & batch movement (`sum = 311` insns, verified in `experiment.py`):** `32` (canon cmp) + `4` (index `x_0 & 63`) + `24` (`a+a_j, b+b_j mod r`) + `12` (fallback loop check) + `3` (DP check) + `108` (affine `F_p` adds/subs) + `32` (batch data movement) + `96` (`W=48` 64-bit `recent_x` comparisons + ring store) = **`311` insns**.
4. **Total per-step cost:** **`1.8224` reference units/step** (`H = 1.078125`, `R_step = 1488.6` insns).

| Stage | Instruction Derivation | Work (`log2` units) |
| --- | --- | ---: |
| Table precomputation (`128` multiples) & verify | `128 * 384` `G`-ops | `16.60` |
| Equivalence-class DP Pollard-rho walk | `E[T] * 1.8224` units | `127.33` |
| DP table probes (`<= 2^39` entries) | `(2^39 * 32) / 2,000` | `< 35.00` |
| **Opened-run work (`E_run`)** | Sum of all stages above | **`127.33`** |
| **Gated expected work (`E[W]`)** | `1 + (K_GATE / 2^64) * E_run` | **`125.98 <= 126.40`** |

## 4. Distinguished Points & Overflow Policy

We store distinguished points (DPs) with `d = 88` leading zero bits (`2^-88` density).
- Expected DPs stored before collision: `E[T] / 2^88 <= 2^38.46` (`<= 2^39.9` DPs).
- **Peak allocation & overflow policy:** We pre-allocate `2^42` DP slots (`8x` headroom over `E[DP]`, overflow probability `< 10^-10`).

## 5. Peak Memory Census & `lo_run = 0.95` Failure Budget

- **Peak Memory (`< 2^49` bytes, `<= 2^66` bytes bound):** `B = 2048` walk states with `W = 48` 64-bit window (`1.0 MiB`) and `2^42` DP slots at `64` bytes/slot (`2^48` bytes).
- **`lo_run >= 0.95` Failure Budget (Rayleigh Tail + Restart Proof):**
  Over `N = r / 6` classes with `W = 48` cycle-window elimination and `u_fb = 1` pure-translation escape, collision time `T` follows the **Rayleigh distribution** `Pr[T <= t] = 1 - exp(-t^2 / (2 N))`. Capping the run at `T_cap = 3.50 * sqrt(N)` gives truncation failure `exp(-3.50^2 / 2) = 2.19 * 10^-3 < 0.01`, plus `< 10^-8` for DP table overflow and fruitless-collision restarts, yielding `lo_run >= 0.95`.

## 6. Reproducible Verification & Heuristics

- **Commands:**
  ```sh
  echo '{"seed": 20261214}' | python3 experiment.py
  ```
- **Heuristics & Limitations:** Relies on standard Pollard-rho random-walk mixing over equivalence classes and Rayleigh collision-time scaling under `exploratory-single-review-v1`. `experiment.py` is 100% self-contained (stdlib only) and verifies curve invariants, GLV congruences, a `30`-trial `d=4` DP toy-curve scalar-recovery walk (`r >= 15233`, `W=48` window, `u_fb=1` fallback), the exact `FIX-U` gate, and the `COST_MODEL.md`-grounded ledger.
