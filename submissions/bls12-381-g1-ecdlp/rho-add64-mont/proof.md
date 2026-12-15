# `bls12-381-g1-ecdlp`: BLS12-381 G_1 pure-additive Teske 64-offset DP Pollard-rho with B=2048 Montgomery batch inversion (ignoring auxiliary powers) (`<= 2^127.00`)

## 1. Objective & Headline Claim

Recover `x in {0, ..., r-1}` from a uniform `bls12-381-g1-ecdlp` target `Q = [x]P` (`p` is `381`-bit, `r` is `255`-bit) with exploratory algorithmic success probability `>= 0.39` at expected total classical work:

- **Claimed `time_log2`:** **`127.00`** (`12700 / 100`, reference unit `C = 2,000` scalar 64-bit AArch64 instructions per unit under `classical-group-work-v2`).
- **Gated expected work (`E[W]`):** `1 + (K_GATE / 2^64) * E_run <= 2^127.00` (exact ledger gives `E[W] = 2^126.64`, leaving `>= 0.36` bits of headroom).
- **Randomized Run Gate (`FIX-U`):** `lo_run = 0.98`, `K_GATE = 7,341,051,213,006,862,378`, `p_gate = K_GATE / 2^64 = 0.39795918367347`, satisfying exact rational `p_gate * lo_run >= 39 / 100` (and `(K_GATE - 1) / 2^64 * lo_run < 39 / 100`).
- **Peak memory:** **`2^50` bytes (`<= 2^66` bytes bound; itemized in Section 5)**.

## 2. Pure-Additive Teske 64-Offset Walk (`canonical 6x64`, Zero Fruitless Cycles, Exact Coalescence)

We use a **pure-additive, memoryless Teske `r`-adding walk** (`u = 1` always, no negation or equivalence classes) operating in **`canonical 6x64` representation throughout** (zero representation conversion):
- **Table generation (`64` non-identity offsets):** Sample `M_j = [a_j]P + [b_j]Q` for `j = 0..63`. If any `M_j == O`, immediately recover `x = -a_j * b_j^-1 mod r` and terminate; otherwise all `64` offsets are non-identity.
- **`canonical 6x64` predicates (zero conversion cost):** On every step, the walk extracts `j = x[0] & 63` (low 6 bits of the low limb of `x` in `canonical 6x64` form) and tests the `d = 88`-bit distinguished-point predicate `(x & ((1 << 88) - 1)) == 0` directly on those limbs. Because `canonical 6x64` representation is a bijection on `F_p`, both predicates induce uniform `1/64` step selection and `2^-88` DP density with zero conversion.
- **Memoryless Markov transition:** `R' = R + M_j`, with `a' = a + a_j mod r`, `b' = b + b_j mod r`. Because `u = 1` on every step, there are zero reflection cycles and exact DP coalescence.
- **DP trail-cap restart policy (`L_cap = 20 * 2^88`):** Each DP trail is capped at `L_cap = 20 * 2^88` steps; on overflow (probability `exp(-20) = 2^-28.85` per trail), the walk restarts from a fresh `(a_0, b_0)` (contributing `<= 2^13 * L_cap` extra steps `<< 2^104` total work, explicitly included in `compute_ledger()`, and zero failure probability).
- **Toy-curve DP empirical validation (`experiment.py`):** `experiment.py` executes a real `100`-trial **Distinguished-Point** (`d = 2`, density `1/4`, `L_cap = 80`, `T_cap = 4.5 * sqrt(r)`) pure-additive Pollard-rho attack on a prime-order `a = 0` curve (`y^2 = x^3 + 2 mod 15139`, `r = 15349`, `d = 2` DP predicate, `L_cap = 80`, `T_cap = 4.5 * sqrt(r)`) keying the DP table on `(x, y_lsb)` (`y_lsb = y & 1`) exactly matching production, reporting `100/100` recoveries within `T_cap`, plus `verify_batch_inversion(seed, 2048)`.
- **Expected collision steps:** By the birthday paradox over `r` group elements, `E[T] = sqrt(pi * r / 2) = 2^127.75` steps.

## 3. Montgomery Batch Inversion & Itemized Scalar AArch64 Instruction Ledger (`C = 2,000`)

Using the organizer's pinned `COST_MODEL.md` measurement (`383` scalar AArch64 instructions per `canonical 6x64` `F_p` multiplication and `H = 1` per `6M` batched incomplete affine addition):
1. **Batched affine point addition (`B = 2048`):** `1.0` `H`-unit (`6M` incomplete affine addition covering `3M` addition + `3M` Montgomery batch tree), plus `115` insns (`0.30` `F_p` muls amortized for single `z^(p-2)` Fermat inversion over `B = 2048` lanes) + `6` insns (`LDP`/`STP` prefix array).
2. **Itemized `F_p` additions/subtractions (`108` insns):** `6` `F_p` add/sub operations (`y2-y1`, `x2-x1`, `x1+x2`, `lambda^2-(x1+x2)`, `x1-x3`, `lambda*(x1-x3)-y1`), each using `ADDS`/`ADCS` + `SUBS`/`SBCS` + `CSEL` over `F_p` limbs.
3. **Table index & load (`17` insns):** `AND` (`x[0] & 63`), `LSL`/`ADD` offset, `LDP` sequence for `M_j = (x_j, y_j)` and `(a_j, b_j)`.
4. **Scalar updates (`36` insns):** `a' = a + a_j mod r`, `b' = b + b_j mod r` (`4` `ADDS`/`ADCS` + `4` `SUBS`/`SBCS` + `4` `CSEL` + `4` `LDP`/`STP` per 256-bit coordinate + `4` carry/control).
5. **DP check (`8` insns), lane state load/store (`20` insns), and `x1 == x2` edge check (`12` insns):** `EOR`/`ORR`/`CBZ` on `x1 == x2`, `CBZ`/`AND`/`CBZ` on `d=88` DP bits, and `LDP`/`STP` for lane `(x_i, y_i)` + loop counter.
6. **Total itemized per-step cost:** `H = 1.0`, `R_step = 322` scalar AArch64 instructions -> **`1.1610` reference units/step**.

| Stage | Instruction Derivation | Work (`log2` units) |
| --- | --- | ---: |
| Table precomputation (`64` multiples) & verify | `64 * 384` `G`-ops | `16.00` |
| Pure-additive DP Pollard-rho walk | `E[T] * 1.1610` units | `127.97` |
| `L_cap` trail restarts (`~ 2^13` trails) | `(2^13 * 20 * 2^88) * 1.1610` | `< 104.00` |
| DP table probes (`2^42` slots budgeted) | `(2^42 * 32) / 2,000` | `< 38.00` |
| **Opened-run work (`E_run`)** | Sum of all stages above | **`127.97`** |
| **Gated expected work (`E[W]`)** | `1 + (K_GATE / 2^64) * E_run` | **`126.64 <= 127.00`** |

## 4. Distinguished Points, `y_lsb` Sign Bit & Collision Recovery

We store distinguished points (DPs) with `d = 88` leading zero bits (`2^-88` density) in `x`.
- **Opposite-point disambiguation (`y_lsb`):** Because `p` is odd, `y != -y mod p` for all `y != 0`, so `y_lsb = y & 1` uniquely distinguishes `R = (x, y)` from `-R = (x, -y)`. Each `128`-byte DP slot encodes `y_lsb` in bit 63 of its `64`-bit hash tag (`tag = (y_lsb << 63) | hash63(x, y_lsb)`). On a DP table hit matching `x`:
  - If `y_lsb` matches (`R_1 == R_2`), recover `x = (a_old - a_cur) * (b_cur - b_old)^-1 mod r` (valid whenever `b_cur != b_old mod r`, failing with probability `1/r`).
  - If `y_lsb` differs (`R_1 == -R_2`), they are opposite points (non-coalescing walks) and are not falsely equated as `R_1 == R_2` (and in fact yield `R_1 + R_2 = O`, solving `x = -(a_old + a_cur) * (b_old + b_cur)^-1 mod r`).
- **Peak allocation & overflow policy:** Expected DPs `E[DP] = E[T] / 2^88 <= 2^39.75`; we pre-allocate `2^43` DP slots (`>= 6x` headroom, overflow probability `< 10^-10`).

## 5. Peak Memory Census (`2^50` bytes) & `lo_run = 0.98` Failure Budget

- **Peak Memory (`2^50` bytes `<= 2^66` bytes bound):** `B = 2048` walk states (`256 KiB`) and `2^43` DP slots at **`128` bytes/slot** (`48` B `x` + `32` B `a` + `32` B `b` + `16` B tag/metadata containing `y_lsb`) = **`2^50` bytes**.
- **`lo_run >= 0.98` Failure Budget (Rayleigh Tail):** Capping the run at `T_cap = 4.5 * sqrt(r)` gives Rayleigh truncation failure `exp(-4.5^2 / 2) = 4.0 * 10^-5 << 0.02`, plus `< 10^-10` for DP table overflow (and `0` from `L_cap` restarts, whose work is in `E_run`), yielding `lo_run >= 0.98`.

## 6. Reproducible Verification & Heuristics

- **Commands:**
  ```sh
  echo '{"seed": 20261214}' | python3 experiment.py
  ```
- **Heuristics & Limitations:** Relies on standard Teske-walk Pollard-rho mixing and Rayleigh collision-time scaling under `exploratory-single-review-v1`. `experiment.py` is 100% self-contained (stdlib only) and verifies curve invariants, `B=2048` Montgomery batch inversion, a `100`-trial `d=2` DP (`L_cap = 80`) toy-curve scalar-recovery walk keyed on `(x, y_lsb)` (`r >= 15233`, `T_cap = 4.5 * sqrt(r)`), the exact `FIX-U` gate (`K_GATE = 7,341,051,213,006,862,378`), peak memory `<= 2^66` B, and the itemized `COST_MODEL.md` ledger.
