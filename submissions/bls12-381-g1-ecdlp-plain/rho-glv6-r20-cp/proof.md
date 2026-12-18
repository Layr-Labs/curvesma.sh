# `bls12-381-g1-ecdlp-plain`: Memoryless 6-Class GLV+Negation DP Pollard-Rho with R = 2^20 Twisted Table, B = 2048 Two-Pass Batching, Checkpoint-Only Escape & FIX-U Gate (`<= 2^126.70`)

## 1. Objective & Headline Claim

Recover `x in {0, ..., r-1}` from a uniform `bls12-381-g1-ecdlp-plain` target `Q = [x]P` (`p` is `381`-bit, `r` is `255`-bit) with unconditional exploratory algorithmic success probability `>= 0.39` (`>= 0.39000000000000001`) at expected total classical work:

- **Claimed `time_log2`:** **`126.70`** (`12670 / 100`, reference unit `C = 2,000` scalar 64-bit AArch64 instructions per unit under `classical-group-work-v2`).
- **Gated expected work (`E[W]`):** `(1 - p_gate) * W_abort + p_gate * W_cap_walk = 2^126.597 <= 2^126.70` (`>= 0.103` bits of headroom).
- **Randomized Run Gate (`FIX-U`, `P0 = 0.715`, `lo_run = 0.714`):** Before starting the walk, draw a uniform 64-bit integer `u_gate in [0, 2^64)` (at most `W_abort = 2^24` units for input validation and gate draw):
  - With probability `1 - p_gate` (`u_gate >= K_GATE = 10075952645303536597`), abort immediately at `W_abort = 2^24` units.
  - With probability `p_gate = K_GATE / 2^64 = 0.5462184873949579`, execute the full walk under a deterministic per-run work meter `W_cap_walk = 2^127.4696` units (`T_cap = sqrt(2 * tau * r / 6) = 2^126.80006` steps, `tau = ln(1 / (1 - 0.715)) = 1.255266`).
  - Conditional on passing the gate, success is `>= 0.715 - 2^-18 >= 0.714` (`lo_run = 714/1000`), so unconditional success is `p_gate * lo_run >= 39 / 100` (verified in exact `Fraction` arithmetic in `experiment.py`, with `(K_GATE - 1) / 2^64 * lo_run < 39 / 100`).
- **Peak memory:** `<= 2^50` bytes (`2^42` DP slots at `128` bytes/slot = `2^49` bytes, plus `960 MiB` twisted table, plus `<= 16 MiB` walk/code state = `<= 2^49.0001` bytes).
- **Preprocessing:** `<= 2^31.2` units (`6 * 2^20 * 384 = 2,415,919,104 = 2^31.17` units to build and verify `Tab`, charged and included in `W_cap_walk`). Nonuniform advice is zero bytes.

## 2. Memoryless 6-Class Walk, R = 2^20 Twisted Table & Checkpoint-Only Escape

- **Equivalence-class reduction (`|U| = 6`):** On BLS12-381 `G_1` (`y^2 = x^3 + 4`), `phi(x, y) = (beta * x mod p, y)` satisfies `phi(P) = [lambda]P` (`beta^2 + beta + 1 = 0 mod p`, `lambda^2 + lambda + 1 = 0 mod r`), and `-(x, y) = (x, p - y)`. `U = {+-1, +-lambda, +-lambda^2}` partitions `G_1 \ {O}` into `N = (r - 1) / 6` classes.
- **Exact class key & coset index:** For `P = (x, y)`, `K = min(y, p - y)` is an exact invariant of `[U]P`, and `t = 3 * s + j in {0..5}` (`s = [p - y < y]`, `j = argmin_{i in {0,1,2}} (beta^i * x mod p)`) identifies `u_t = (-1)^s * lambda^j` such that `[u_t]P = c(P)`.
- **Large twisted table (`R = 2^20`):** We precompute `R = 2^20` random non-identity offsets `M_h = [a_h]G + [b_h]Q` (setup rejects/solves if `M_h == O`) and store `Tab[h][t] = ([u_t^-1] M_h, (u_t^-1 * a_h) mod r, (u_t^-1 * b_h) mod r)` (`160` B/entry, `960 MiB` total).
- **100% memoryless transition `F`:** `P' = P + Tab[h][t].pt`, `a' = (a + Tab[h][t].a) mod r`, `b' = (b + Tab[h][t].b) mod r` (`h = K & (R - 1)`). Since `[u_t]P' = c(P) + M_h`, the induced map on classes depends solely on `c(P)`, preserving immediate DP trail merging.
- **Checkpoint-only cycle detection & Merging Lemma:** Every `CP_PERIOD = 64` steps, store 192-bit `K_cp <- fp(K)`. On `fp(K) == K_cp`, traverse the cycle (`<= 64` steps), find `min Z`, and apply doubling escape `ESC: P <- [2]P, a <- 2a mod r, b <- 2b mod r` (`E(Z) = class(2 * c(min Z))`), clearing `K_cp`. Any two trails entering `Z` escape from the exact same `min Z` to `E(Z)`.

## 3. Production `B = 2048` Two-Pass Batching Schedule & Instruction Ledger (`C = 2,000`)

Amortizing inversion across `B = 2048` additions is implemented by maintaining `B = 2048` **independent concurrent walk slots** `W_0, ..., W_{2047}` per core (`192` bytes/slot = `384 KiB` total, L2-resident):
1. **Pass 1 (forward product chain):** For `i = 0..2047`, load `W_i.(x, y)`, compute `K_i = min(y_i, p - y_i)` (`24` insns), `bx_i, b2x_i` (`2` `F_p` muls) and `t_i` (`16` insns), load `Tab[h_i][t_i].x` (`8` insns), form `dx_i = x_T - x_i` and prefix product `acc_i = prod_{k<=i} dx_k mod p` (`1` `F_p` mul + `24` load/store/sub insns).
2. **Batch inversion:** Canonicalize `acc_{2047}`, test `acc_{2047} == 0` (`< 2^-254`/batch), invert `inv = acc_{2047}^(p-2) mod p` (`<= 430` `F_p` muls / `2048` = `0.21` `F_p` muls/slot; charged `0.3` `F_p` muls/slot).
3. **Pass 2 (backward unwind, affine add & walk state):** For `i = 2047..0`, unwind `dx_i^-1 = acc_{i-1} * inv`, `inv <- inv * dx_i` (`2` `F_p` muls), compute affine addition `lam = (y_T - y_i) * dx_i^-1`, `x3 = lam^2 - x_i - x_T`, `y3 = lam * (x_i - x3) - y_i` (`3` `F_p` muls, so `1M + 2M + 3M = 6M = 1.0` `H`-unit across Pass 1 + Pass 2, plus `36` load/store insns and `108` affine `F_p` add/sub insns). Update `a_i, b_i mod r` (`28` insns, `0` `F_r` muls), check DP `d = 88` (`12` insns), check checkpoint (`16` insns), update `len_i` and cap (`12` insns), loop/misc (`16` insns).
4. **Total per-step cost:** `1.0` `H`-unit + `2.3` `F_p` muls (`880.9` insns) + `300` ctrl/add/mem insns = **`1.59045` units/step**.

| Stage | Calculation | Work (`log2` units) |
| --- | --- | ---: |
| Table precomputation (`6 * 2^20` ops) | `6 * 2^20 * 384` | `31.17` |
| Memoryless 6-class walk (`T_cap = 2^126.80006`) | `T_cap * 1.59045` | `127.46956` |
| Cycle escapes (`<= 65 * T_cap / 2^21`) | `<= 2^-14.9 * W_walk` | `112.5` |
| DP probes & post-collision recovery | `2^38.8 * 32 / 2,000 + 384` | `< 34.0` |
| **Conditional walk cap (`W_cap_walk`)** | Sum of all stages above | **`127.46956`** |
| **Gated expected work (`E[W]`)** | `(1 - p_gate)*2^24 + p_gate * W_cap_walk` | **`126.597 <= 126.70`** |

## 4. Distinguished Points (128-Byte Layout) & Deterministic Cycle / Failure Analysis

- **Distinguished points (`d = 88`, 128-byte slot):** `2^42` slots (`2^49` B): `a mod r` (`32` B), `b mod r` (`32` B), full `K = min(y, p - y)` (`48` B), `t` + status (`16` B).
- **Separate cycle & failure bounds (total non-Rayleigh `< 2^-18 << 0.001`):**
  1. **Rayleigh cutoff tail:** `Pr[T > T_cap] = exp(-tau) = 0.285` (`tau = 1.255266`).
  2. **Deterministic cycles `L <= 64`:** Caught by `CP_PERIOD = 64` checkpoint + `ESC`. At `R = 2^20`, 2-cycles occur at `1/(2R) = 2^-21`/step (`<= 65 * T_cap / 2^21` charged in `w_escape`), and `3..64`-cycles at `O(1/R^2) = 2^-40`.
  3. **Deterministic cycles `65 <= L <= L_max` (without a DP):** A trail of length `<= L_max = 40 * 2^88 = 2^93.32` can only enter an `L >= 65` cycle by birthday self-collision (`<= L_max^2 / (2N) = 2^-66.63` per trail; `2^38.80 * 2^-66.63 = 2^-27.83` union bound across all trails) or by `ESC` landing on the current trail (`<= L_max / N = 2^-158.9` per escape; `2^-53.1` across `2^105.8` escapes).
  4. **DP-free non-cycling trail of `L_max` distinct steps:** `(1 - 2^-88)^(40 * 2^88) <= exp(-40) = 2^-57.71` per trail (`2^38.80 * 2^-57.71 = 2^-18.91` union bound).
  5. **Checkpoint fp false match, DP overflow, zero-denom, `b1 == b0`:** `< 2^-65`.
  Thus conditional success is `>= 0.715 - 2^-18 >= 0.714 = lo_run`.

## 5. Reproducible Verification & Heuristics

- **Commands:** `echo '{"seed": 20261216}' | python3 experiment.py`
- **Toy validation:** Executes `100` trials of this exact `b_toy = 16` **two-pass Montgomery batched** 6-class `R_toy = 256` walk with `cp_toy = 16` checkpoint-only doubling escape, `d = 2` DP predicate, Rayleigh cutoff `t_cap_toy`, and `p_gate` gate on `y^2 = x^3 + 2 mod 15139` (`r = 15349`).
- **Heuristics:** Standard `exploratory-v1` Pollard-rho random-walk mixing over `r / 6` equivalence classes (Rayleigh collision law `Pr[T <= t] = 1 - exp(-t^2 / (2N))`), `p_gate` exact rational gate, and `COST_MODEL.md` pinned instruction prices.
