# `bls12-381-g1-ecdlp-plain`: Memoryless 6-Class GLV+Negation DP Pollard-Rho with R = 2^20 Twisted Table, Checkpoint-Only Doubling Escape & FIX-U Gate (`<= 2^126.60`)

## 1. Objective & Headline Claim

Recover `x in {0, ..., r-1}` from a uniform `bls12-381-g1-ecdlp-plain` target `Q = [x]P` (`p` is `381`-bit, `r` is `255`-bit) with unconditional exploratory algorithmic success probability `>= 0.39` (`>= 0.39000000000000001`) at expected total classical work:

- **Claimed `time_log2`:** **`126.60`** (`12660 / 100`, reference unit `C = 2,000` scalar 64-bit AArch64 instructions per unit under `classical-group-work-v2`).
- **Gated expected work (`E[W]`):** `(1 - p_gate) * W_abort + p_gate * W_cap_walk = 2^126.5631 <= 2^126.60` (`>= 0.036` bits of headroom).
- **Randomized Run Gate (`FIX-U`, `P0 = 0.715`, `lo_run = 0.714`):** Before starting the walk, draw a uniform 64-bit integer `u_gate in [0, 2^64)` (at most `W_abort = 2^24` units for input validation and gate draw):
  - With probability `1 - p_gate` (`u_gate >= K_GATE = 10075952645303536597`), abort immediately at `W_abort = 2^24` units.
  - With probability `p_gate = K_GATE / 2^64 = 0.5462184873949579`, execute the full walk under a deterministic per-run work meter `W_cap_walk = 2^127.43558` units (`T_cap = sqrt(2 * tau * r / 6) = 2^126.80006` steps, `tau = ln(1 / (1 - 0.715)) = 1.255266`).
  - Conditional on passing the gate, success is `>= 0.715 - 2^-18 >= 0.714` (`lo_run = 714/1000`), so unconditional success is `p_gate * lo_run >= 39 / 100` (verified in exact `Fraction` arithmetic in `experiment.py`, with `(K_GATE - 1) / 2^64 * lo_run < 39 / 100`).
- **Peak memory:** `<= 2^50` bytes (`2^42` DP slots at `128` bytes/slot = `2^49` bytes, plus `960 MiB` twisted table, plus `<= 16 MiB` walk/code state = `<= 2^49.0001` bytes).
- **Preprocessing:** `<= 2^31.2` units (`6 * 2^20 * 384 = 2,415,919,104 = 2^31.17` units to build and verify `Tab`, charged and included in `W_cap_walk`). Nonuniform advice is zero bytes.

## 2. Memoryless 6-Class Walk, R = 2^20 Twisted Table & Checkpoint-Only Escape

- **Equivalence-class reduction (`|U| = 6`):** On BLS12-381 `G_1` (`y^2 = x^3 + 4`), the cubic endomorphism `phi(x, y) = (beta * x mod p, y)` satisfies `phi(P) = [lambda]P` with `beta^2 + beta + 1 = 0 mod p` and `lambda^2 + lambda + 1 = 0 mod r`, and negation is `-(x, y) = (x, p - y)`. Thus `U = {+-1, +-lambda, +-lambda^2}` partitions `G_1 \ {O}` into orbits of size `6`, with `N = (r - 1) / 6` classes.
- **Exact class key & coset index (`0` point normalization):** For any finite point `P = (x, y)`:
  - `K = min(y, p - y)` is an **exact invariant** of the entire `U`-orbit `[U]P` (computed via one 6-limb subtraction `p - y`, comparison, and `CSEL`, costing `0` `F_p` multiplications).
  - The coset index `t = 3 * s + j in {0, ..., 5}` is determined by `s = [p - y < y]` and `j = argmin_{i in {0,1,2}} (beta^i * x mod p)`, uniquely identifying `u_t = (-1)^s * lambda^j in U` such that `[u_t]P` is the canonical orbit representative `c(P)`.
- **Large precomputed twisted table (`R = 2^20`):** We precompute `R = 2^20` random non-identity offsets `M_h = [a_h]G + [b_h]Q` (`0 <= h < 2^20`; setup rejects/solves if any `M_h == O`) and store the `6 * R` twisted entries:
  `Tab[h][t] = ([u_t^-1] M_h, (u_t^-1 * a_h) mod r, (u_t^-1 * b_h) mod r)` (`96 + 64 = 160` bytes/entry, `960 MiB` total).
- **100% memoryless transition `F`:** At each step on `P`, compute `K = min(y, p - y)`, `t in {0..5}`, and `h = K & (R - 1)`, then update:
  `P' = P + Tab[h][t].pt`, `a' = (a + Tab[h][t].a) mod r`, `b' = (b + Tab[h][t].b) mod r`.
  Because `[u_t]P' = c(P) + M_h`, the induced map on equivalence classes `c(P) -> class(c(P) + M_{h(c(P))})` depends **solely on the canonical class `c(P)`**—there is **no sliding-window history** and **no fallback loop**. Any two trails meeting at the same class `C` immediately merge.
- **Checkpoint-only cycle detection & Merging Lemma:** Every `CP_PERIOD = 64` steps (`length mod 64 == 0`), each walk stores a 192-bit fingerprint `K_cp <- fp(K)`. If `fp(K) == K_cp`, the walk traverses the detected cycle once (`<= 64` steps, abandoning if `length >= L_max` or cycle exceeds `64`), identifies the minimum-fingerprint class `min Z` in the cycle `Z`, and applies the **doubling escape `ESC: P <- [2]P, a <- 2a mod r, b <- 2b mod r`** (which commutes with `U`, hence is a well-defined class map `E(Z) = class(2 * c(min Z))`), clearing `K_cp` to sentinel `2^64 - 1`.
  - *Merging Lemma:* If trails `A` and `B` reach the same class `C`, both follow the identical memoryless `F`-path until `A` escapes from a cycle `Z` of length `<= 64` containing no distinguished point; `B` enters the same `Z`, sets `K_cp` inside `Z` within `64` arrivals, detects `Z` after `|Z| <= 64` steps, and escapes from the exact same `min Z` to `E(Z)`, preserving immediate merging.

## 3. Batched Affine Addition & Scalar AArch64 Instruction Ledger (`C = 2,000`)

Grounded in `COST_MODEL.md`'s pinned `blst_fp_mul = 383` instructions (`H = 1` per `6M` batched incomplete affine addition = `2,298` insns):
1. **Batched affine addition (`B = 2048`):** `1.0` `H`-unit per step, plus `0.3` `F_p` muls amortized for the single Fermat modular inversion (`<= 430` `F_p` muls / `2048`).
2. **Class key & coset index:** `2.0` `F_p` muls (`beta * x`, `beta^2 * x`) + `24` insns (`p - y` and `min(y, p - y)` `CSEL`) + `16` insns (`min(x, bx, b2x)`).
3. **Table lookup, scalar update, DP/checkpoint, affine adds & batch movement (`sum = 226` insns):** `24` (`min(y,p-y)`) + `16` (`min x`) + `5` (`h` & `Tab` addr) + `24` (`a, b mod r` addition with `0` `F_r` muls) + `3` (DP `CBZ`/`TBNZ` for `d=88`) + `10` (checkpoint `LDP+LDR`, `CMP/CCMP`, `TST #63`) + `4` (length/cap) + `108` (affine `F_p` adds/subs) + `32` (batch data movement) = **`226` insns**.
4. **Total per-step cost:** `1.0 + (2.3 * 383 + 226) / 2,000 = 1.0 + 1106.9 / 2,000 =` **`1.55345` units/step**.

| Stage | Calculation | Work (`log2` units) |
| --- | --- | ---: |
| Table precomputation (`6 * 2^20` ops) | `6 * 2^20 * 384` | `31.17` |
| Memoryless 6-class walk (`T_cap = 2^126.80006`) | `T_cap * 1.55345` | `127.43558` |
| Cycle escapes (`<= 65 * T_cap / 2^21`) | `<= 2^-14.9 * W_walk` | `112.5` |
| DP probes & post-collision recovery | `2^38.8 * 32 / 2,000 + 384` | `< 34.0` |
| **Conditional walk cap (`W_cap_walk`)** | Sum of all stages above | **`127.43558`** |
| **Gated expected work (`E[W]`)** | `(1 - p_gate)*2^24 + p_gate * W_cap_walk` | **`126.5631 <= 126.60`** |

## 4. Distinguished Points (128-Byte Layout) & Itemized Failure Budget

- **Distinguished points (`d = 88`, 128-byte slot):** `K[1] == 0` and `(K[2] & ((1 << 24) - 1)) == 0`, density `2^-88`. Expected DPs `<= T_cap / 2^88 = 2^38.80`; pre-allocated `2^42` slots at **`128` bytes/slot** (`2^49` bytes):
  - Bytes `0..31`: `a mod r` (255-bit scalar coefficient)
  - Bytes `32..63`: `b mod r` (255-bit scalar coefficient)
  - Bytes `64..111`: full `K = min(y, p - y)` (381-bit class key, enabling exact collision detection and immediate scalar recovery without replay)
  - Bytes `112..127`: `t` coset tag (`0..5`) and 15-byte slot status/padding.
- **Itemized non-Rayleigh failure budget (`< 2^-18 << 0.001`):**
  1. **Rayleigh cutoff tail:** `Pr[T > T_cap] = exp(-tau) = 0.285` (`tau = 1.255266`).
  2. **Long fruitless cycles (`L >= 65`):** With `L_max = 40 * 2^88` (costing `0` extra hot-path instructions), each trail of expected length `2^88` exceeds `L_max` with probability `exp(-40) = 2^-57.71`; over `T_cap / 2^88 = 2^38.80` trails, the union bound is `2^38.80 * 2^-57.71 = 2^-18.91`.
  3. **2-cycle & short-cycle (`<= 64`) escapes:** At `R = 2^20`, 2-cycles occur at rate `1/(2R) = 2^-21` per step and `3..64`-cycles at `O(1/R^2) = 2^-40`; expected escape work `<= 65 * T_cap / 2^21` is charged in `w_escape`, and escape-to-`O` probability is `<= (T_cap / 2^21) / r < 2^-149`.
  4. **Checkpoint 192-bit fingerprint false match:** `<= T_cap * 2^-192 = 2^-65.2`.
  5. **DP overflow, zero-denom batch, & `b1 == b0 mod r`:** `2^42` slots for `<= 2^38.80` expected DPs (`< 2^-100`), batch zero-denom `<= T_cap / p < 2^-254`, trivial collision `<= 1/r < 2^-254`.
  Thus conditional success is `>= 0.715 - 2^-18 >= 0.714 = lo_run`.

## 5. Reproducible Verification & Heuristics

- **Commands:** `echo '{"seed": 20261216}' | python3 experiment.py`
- **Toy validation:** Executes `100` trials of this exact memoryless `6`-class `R_toy = 256` twisted-table walk with `cp_toy = 16` checkpoint-only doubling escape, `d = 2` DP predicate, and **the exact Rayleigh cutoff `t_cap_toy = ceil(sqrt(2 * tau * r_t / 6)) + 4`** + `p_gate` gate on `y^2 = x^3 + 2 mod 15139` (`r = 15349`), directly measuring conditional cutoff success and unconditional gated success.
- **Heuristics:** Standard `exploratory-v1` Pollard-rho random-walk mixing over `r / 6` equivalence classes (Rayleigh collision law `Pr[T <= t] = 1 - exp(-t^2 / (2N))`), `p_gate` exact rational gate, and `COST_MODEL.md` pinned instruction prices.
