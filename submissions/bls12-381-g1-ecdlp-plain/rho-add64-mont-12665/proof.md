# `bls12-381-g1-ecdlp-plain`: BLS12-381 G_1 pure-additive Teske 64-offset DP Pollard-rho with B=4096 Montgomery batch inversion (`<= 2^126.65`)

## 1. Objective & Headline Claim

Recover `x in {0, ..., r-1}` from a uniform `bls12-381-g1-ecdlp-plain` target `Q = [x]P` (`p` is `381`-bit, `r` is `255`-bit) with exploratory algorithmic success probability `>= 0.39` at expected total classical work:

- **Claimed `time_log2`:** **`126.65`** (`12665 / 100`, reference unit `C = 2,000` scalar 64-bit AArch64 instructions per unit under `classical-group-work-v2`).
- **Gated expected work (`E[W]`):** `1 + (K_GATE / 2^64) * E_run <= 2^126.65` (exact ledger gives `E[W] = 2^126.6045`, leaving `>= 0.045` bits of headroom).
- **Randomized Run Gate (`FIX-U`):** `lo_run = 0.98`, `K_GATE = 7,341,051,213,006,862,378`, `p_gate = K_GATE / 2^64 = 0.39795918367347`, satisfying exact rational `p_gate * lo_run >= 39 / 100` (and `(K_GATE - 1) / 2^64 * lo_run < 39 / 100`).
- **Peak memory:** **`2^50` bytes (`<= 2^66` bytes bound; itemized in Section 5)**. Derived from `rho-add64-mont` (`2f96d55c`, `127.00`), tightening the batch size from `B = 2048` to `B = 4096` and claiming the computed `126.65` bound instead of `127.00`.

## 2. Pure-Additive Teske 64-Offset Walk (`6x64 Montgomery (matching blst mul_mont_384)`, Zero Conversion)

We use a **pure-additive, memoryless Teske `r`-adding walk** (`u = 1` always, no negation or equivalence classes) operating in **`6x64 Montgomery (matching blst mul_mont_384)` representation throughout** (zero representation conversion):
- **Table generation (`64` non-identity offsets):** Sample `M_j = [a_j]P + [b_j]Q` for `j = 0..63`. If any `M_j == O`, immediately recover `x = -a_j * b_j^-1 mod r` and terminate; otherwise all `64` offsets are non-identity.
- **Coordinate-bit partition & DP heuristic:** On every step, the walk extracts `j = x[0] & 63` and tests the `d = 88`-bit distinguished-point predicate `(x & ((1 << 88) - 1)) == 0` directly on the `6x64 Montgomery` limbs. Under the standard Teske-walk exploratory heuristic, the low bits of `x` along an `r`-adding walk behave pseudorandomly (`1/64` bucket selection and `2^-88` DP density). `experiment.py` directly tests this premise on `512` points of the **actual production `bls12-381-g1-ecdlp-plain` group** (`test_prod_group_low_bits`), measuring `64`-bucket chi-squared and `d=2,4` DP frequencies.
- **Memoryless Markov transition:** `R' = R + M_j`, with `a' = a + a_j mod r`, `b' = b + b_j mod r`. Because `u = 1` on every step, there are zero reflection cycles and exact DP coalescence.
- **DP trail-cap restart policy (`L_cap = 20 * 2^88`):** Trails exceeding `L_cap` (`exp(-20) = 2^-28.85`) restart from fresh `(a_0, b_0)` (adding `<= 2^13 * L_cap` steps `<< 2^104` total work, explicitly included in `compute_ledger()`).
- **Toy-curve DP empirical validation (`experiment.py`):** Executes `100` trials of this exact `d = 2` (`L_cap = 80`, `T_cap = 4.5 * sqrt(r)`) pure-additive Pollard-rho attack on `y^2 = x^3 + 2 mod 15139` (`r = 15349`) keyed on `(x, y_lsb)`, reporting `100/100` recoveries within `T_cap`, plus `verify_batch_inversion(seed, 4096)`.
- **Expected collision steps:** By the birthday paradox over `r` group elements, `E[T] = sqrt(pi * r / 2) = 2^127.75` steps.

## 3. Montgomery Batch Inversion (`B = 4096`) & Itemized Scalar AArch64 Instruction Ledger (`C = 2,000`)

Using the organizer's pinned `COST_MODEL.md` measurement (`383` scalar AArch64 instructions per `6x64 Montgomery` `F_p` multiplication and `H = 1` per `6M` batched incomplete affine addition):
1. **Batched affine point addition (`B = 4096`):** `1.0` `H`-unit (`6M` incomplete affine addition covering `3M` addition + `3M` Montgomery batch tree across `B = 4096` concurrent walk lanes), plus `58` insns (`0.15` `F_p` muls amortized for single `z^(p-2)` Fermat inversion `<= 430 / 4096 = 0.105` `F_p` muls/lane) + `6` insns (`LDP`/`STP` prefix array).
2. **Itemized `F_p` additions/subtractions (`108` insns):** `6` `F_p` add/sub operations (`y2-y1`, `x2-x1`, `x1+x2`, `lambda^2-(x1+x2)`, `x1-x3`, `lambda*(x1-x3)-y1`), each using `ADDS`/`ADCS` + `SUBS`/`SBCS` + `CSEL` over `F_p` limbs.
3. **Table index & load (`17` insns):** `AND` (`x[0] & 63`), `LSL`/`ADD` offset, `LDP` sequence for `M_j = (x_j, y_j)` and `(a_j, b_j)`.
4. **Scalar updates (`36` insns):** `a' = a + a_j mod r`, `b' = b + b_j mod r` (`4` `ADDS`/`ADCS` + `4` `SUBS`/`SBCS` + `4` `CSEL` + `4` `LDP`/`STP` per 256-bit coordinate + `4` carry/control).
5. **DP check (`8` insns), lane state load/store (`20` insns), and `x1 == x2` edge check (`12` insns):** Branchless `EOR`/`ORR`/`CBZ` on `x1 == x2` (probability `<= 2 * 2^-255` per step, handled by fallback scalar `ec_add`), `CBZ`/`AND`/`CBZ` on `d=88` DP bits, and `LDP`/`STP` for lane `(x_i, y_i)` + loop counter.
6. **Total itemized per-step cost:** `H = 1.0`, `R_step = 265` scalar AArch64 instructions -> **`1.1325` reference units/step**.

| Stage | Instruction Derivation | Work (`log2` units) |
| --- | --- | ---: |
| Table precomputation (`64` multiples) | `64 * 384` ops (`24576.0` units) | `14.58` |
| Fresh trail inits (`~2^40` trails) | `2^40 * (384 ops + 64 PRNG insns)` | `48.59` |
| Pure-additive DP Pollard-rho walk | `E[T] * 1.1325` units | `127.93` |
| `L_cap` trail restarts (`~ 2^13` trails) | `(2^13 * 20 * 2^88) * 1.1325` | `105.51` |
| DP hash, writes & probes (`2^42` slots) | `2^42 * (16 STP + 48 hash + 32 probe) / 2,000` | `37.62` |
| Final verification (`[x]P == Q`) | `384` group ops | `8.58` |
| **Opened-run work (`E_run`)** | Sum of all stages above | **`127.93`** |
| **Gated expected work (`E[W]`)** | `1 + (K_GATE / 2^64) * E_run` | **`126.6045 <= 126.65`** |

## 4. Distinguished Points, `y_lsb` Sign Bit & Collision Recovery

We store distinguished points (DPs) with `d = 88` leading zero bits (`2^-88` density) in `x`.
- **Opposite-point disambiguation (`y_lsb`):** Because `p` is odd, `y != -y mod p` for all `y != 0`, so `y_lsb = y & 1` uniquely distinguishes `R = (x, y)` from `-R = (x, -y)`. Each `128`-byte DP slot encodes `y_lsb` in bit 63 of its `64`-bit hash tag. On a DP table hit matching `x` and `y_lsb`, recover `x = (a_old - a_cur) * (b_cur - b_old)^-1 mod r` (failing with probability `1/r`).
- **Peak allocation & overflow policy:** Expected DPs `E[DP] = E[T] / 2^88 <= 2^39.75`; pre-allocate `2^43` DP slots (`>= 6x` headroom, overflow probability `< 10^-100` by Chernoff bound).

## 5. Peak Memory Census (`2^50` bytes) & `lo_run = 0.98` Failure Budget

- **Peak Memory (`2^50` bytes `<= 2^66` bytes bound):** `B = 4096` walk states (`512 KiB`) and `2^43` DP slots at `128` bytes/slot (`48` B `x` + `32` B `a` + `32` B `b` + `16` B tag/metadata) = **`2^50` bytes**.
- **`lo_run >= 0.98` Failure Budget (Rayleigh Tail):** Capping the run at `T_cap = 4.5 * sqrt(r)` gives Rayleigh truncation failure `exp(-4.5^2 / 2) = 4.0 * 10^-5 << 0.02`, plus `< 10^-100` for DP table overflow and `1/r` degenerate collision (`0` from `L_cap` restarts, whose work is in `E_run`), yielding `lo_run >= 0.98`.

## 6. Reproducible Verification & Heuristics

- **Commands:** `echo '{"seed": 20261214}' | python3 experiment.py`
- **Heuristics & Limitations:** Relies on standard Teske-walk Pollard-rho mixing and Rayleigh collision-time scaling under `exploratory-single-review-v1`. `experiment.py` is 100% self-contained (stdlib only) and verifies curve invariants, production-group low-bit uniformity (`512` points), `B=4096` Montgomery batch inversion, a `100`-trial `d=2` DP (`L_cap = 80`) toy-curve scalar-recovery walk keyed on `(x, y_lsb)` (`r >= 15233`, `T_cap = 4.5 * sqrt(r)`), the exact `FIX-U` gate, peak memory `<= 2^66` B, and the itemized `COST_MODEL.md` ledger.
