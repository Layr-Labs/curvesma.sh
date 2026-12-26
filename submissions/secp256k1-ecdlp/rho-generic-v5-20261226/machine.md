# Machine basis and cost ledger (secp256k1-ecdlp, candidate v5)

The per-step instruction ledger of this candidate is identical to the accepted
v4 and v3 candidates: same algorithm, same per-step items, same extras of
`380` Ir per walk step, same preprocessing / verification / output items. What
changed is the **walk budget** and the **probability model** it is sized
against: the budget is `N = ceil(sqrt(r * 502526820951295639 / 10^18))`
instead of `ceil(sqrt(6*r/5))`, the claimed probability is `0.395` instead of
`0.45`, and the score is `127.968305` instead of `128.596186`. See section 10
and `proof.md` for the rationale and for the certification of the bound.

## 1. Cost convention used

* Reference operation of the track: **batched incomplete affine addition**,
  `6M`, with `S = M`, `A = 0`; one reference operation is priced at
  `C = 1000` scalar AArch64 instruction equivalents (`6 * 179 = 1074`
  rounded down to the track price).
* `W = H + R/C`, where `H` counts **reference operations** and `R` counts
  **all other instructions** (instruction equivalents).
* `score = log2(W)`, lower is better. Incumbent baseline: `129.000802`
  (`64500401/500000`). Previous candidates: v2 `128.790417`, v3 and v4
  `128.596186`.

## 2. Field-arithmetic basis (analytical AArch64 bounds, not measurements)

| item | formula | Ir |
|---|---|---|
| field multiplication `M` (secp256k1 5x52) | measured reference cost | 179 |
| field inversion `S` (one inversion = `M`) | `270 * 179` | 48,330 |
| Jacobian mixed addition (8M+3S) | `11 * 179` | 1,969 |
| reference operation (6M) | `6 * 179`, priced `C = 1000` | 1,074 -> 1,000 |

The Jacobian form is used for scalar multiplication (one inversion per scalar
multiplication instead of one per group addition) both in the reference code
and in the cost model, so the accounting and the implementation agree.

## 3. Cost of one walk step

Each walk step is one **batched incomplete affine addition** (the `4096` walks
of a round share a single Montgomery batch inversion), so one step costs
`H = 1` reference operation. The additional instructions of the step are
charged in `R`:

| item | Ir | why |
|---|---|---|
| batch inversion share | 12 | one inversion per 4096-addition batch: `48,330 / 4096 = 11.8` -> 12 |
| index selection (4-round 64-bit multiply-xor mix of the x-coordinate with the walk salt) | 70 | 4 rounds x ~17 Ir |
| coefficient update `A += alpha_i`, `B += beta_i` (mod r) | 60 | two 256-bit modular reductions |
| visited-point table insert | 200 | static table, load factor 0.5, <= 3 probes; each probe = multi-word address arithmetic (slot index needs 128 bits -> 3-word byte offset, ~15 Ir) + 32-byte key compare (~10 Ir); insert = 96-byte entry write + occupancy bitmap update (~20 Ir). Upper bound 200 Ir. |
| loop, branching, walk-state bookkeeping | 38 | |
| **extras per step** | **380** | charged in `R` |

Total instruction count per step is 1,454 Ir, of which the reference operation
is priced at `C = 1000`; the excess 380 Ir is charged in `R`.

## 4. Walk budget

```
N = ceil(sqrt(r * 502526820951295639 / 10^18)) = 241223196429649448716915192783635335702
log2(N) = 127.50363625161833
N / sqrt(r) = 0.7088912617258698
```

The cap rule is exact and rational.  `B = 502526820951295639 / 10^18` is a
*certified rational upper bound* on `-ln(0.605) = -ln(1 - 0.395)`, certified in
`rho.py` by the series `-ln(1-x) = sum_{k>=1} x^k / k` truncated at `K = 60`
with the geometric tail bound `x^(K+1)/((K+1)(1-x))` evaluated at
`x = 395/1000`; the resulting rational upper bound is strictly below `B`, so
`B` is an upper bound as well.  `N` is the smallest integer with
`N^2 * 10^18 >= r * 502526820951295639`, which is verified in integer
arithmetic in `rho.py` (`N*N*B_DEN >= target` and
`(N-1)*(N-1)*B_DEN < target`).

Why this bound and not the point-collision one: the visited table is keyed by
the 32-byte **x-coordinate** of the walk state.  On a curve of prime order the
x-coordinate takes exactly `r/2` distinct values, because `X = (x, y)` and
`-X = (x, p-y)` share it, and the walk recovers **both** relations implied by
an x-collision (the difference relation for equal points, the sum relation for
inverse points), verifying each candidate against the target.  The birthday
collision probability of the x-keyed table is therefore

```
P = 1 - exp(-N^2 / r)  =  0.39500000000000003005...   >= 0.395
```

which is the claimed probability, above the track floor of `0.39`.  The
point-collision rate `1 - exp(-N^2/(2r)) = 0.2221825406...` is the rate of the
strict subset of collisions for which the difference relation happens to
hold; it is reported as a cross-check only and is **not** what the claim
rests on, because the implementation does not restrict itself to that subset.

`N` counts **total** walk steps over all `4096` parallel walks; the walks are
summed, never divided by a parallel speed-up, and no multi-processor transfer
or amortisation across challenges is assumed. `N` is a budget: the walk stops
at the cap and the cap is charged in full whether or not the trial succeeds.

## 5. Preprocessing, recovery, verification, output (outside the walk)

| phase | Ir | content |
|---|---|---|
| preprocessing | 34,206,656 | 64 increments x 256-bit Jacobian double-and-add (`64*256*1969`), 32 field inversions for the increment table (`32*48,330`), 400,000 Ir of parsing, coefficient bookkeeping and setup |
| recovery | (in walk) | modular inversion of the collision denominator, ~2 inversions, negligible against the walk |
| verification | 504,128 | one 256-bit Jacobian double-and-add (`256*1969`) plus 64 Ir, checking `[x]P == Q` |
| output | 64 | 32-byte scalar emission |
| **total** | **34,710,848** | charged in `R` |

## 6. Total work and score

```
H = N                              = 241223196429649448716915192783635335702
R = N * 380 + 34,710,848           = 91664814643266790512427773257781462277608
W = H + R/C
  = 241223196429649448716915192783635335702
    + 91664814643266790512427773257781462277608 / 1000
  = 332888011072916239229342966041416797979.608
score = log2(W) = 127.96830451862177...
```

Submitted as `127968305/1000000 = 127.968305` (rounded up). Against the
incumbent baseline `129.000802` the margin is `1.032497` bits; against the
accepted v2 candidate `128.790417` it is `0.822112` bits; against the accepted
v3/v4 candidate `128.596186` it is `0.627881` bits.

## 7. Break-even analysis

The score reaches a given reference when the per-step extras grow to
`1000 * (2^reference / N - 1)`:

| reference | break-even extras Ir | charged |
|---|---|---|
| incumbent baseline `129.000802` | 1822.9 | 380 |
| accepted v2 `128.790417` | 1439.8 | 380 |
| accepted v3/v4 `128.596186` | 1132.5 | 380 |
| 398th best score in the field `127.600` | 69.1 | 380 |

So the claim has far more headroom than v3/v4: the same absolute overhead is
relatively smaller at a smaller cap.  Sensitivity:

| extras Ir/step | score |
|---|---|
| 380 (charged) | 127.968305 |
| 400 | 127.989063 |
| 420 | 128.009527 |
| 440 | 128.029705 |

The last row of the first table is the operative one: with the charged
per-step extras of 380 Ir the candidate scores `127.968305`, i.e. **above** the
`127.600` of the 398th-ranked scored submission, so this ledger does not by
itself move the submission past that cliff.  Reaching `127.600` would require
the per-step extras to drop to 69 Ir or less, which the per-step instruction
audit does not support.

## 8. Memory model

| item | size |
|---|---|
| visited-point table | `2N` slots x 96 bytes (32-byte x-coordinate, 32-byte A, 32-byte B) = `192N` bytes = `46,314,853,714,492,694,153,647,717,014,457,984,454,784` |
| occupancy bitmap | `2N` bits = `N/4` bytes |
| walk states (`4096` walks) | < 1 MiB |
| batch-inversion buffers (`4096`) | < 1 MiB |
| **peak total** | `2^135.089` bytes (`log2 = 135.0885987523395`) |

The table is **statically pre-allocated** with a load factor of 0.5, so there
is no rehash and no growth-phase 3x peak; the slot index needs 128 bits, so
addressing is multi-word and is charged in the per-step table item. The
incumbent baseline claims `2^136.000001` bytes, so this candidate uses less
peak storage as well as less work.

Note that this is a cost-accounting figure, as in the incumbent baseline: the
claimed storage is not physically available on any machine. The reference
implementation in `rho.py` is a Python model whose own memory behaviour
differs; the figure above describes the intended production implementation.

## 9. Measured vs analytical

* **Analytical (not measured):** every instruction count above, including
  `M = 179`, the Jacobian and inversion prices, and the per-step items.
* **Measured:** nothing at production scale. `arithmetic.c` implements the
  batched incomplete affine addition and the Montgomery batch inversion and
  self-tests them; its instruction counts are *not* the source of the numbers
  above.
* **Executed:** the declared experiment (seed 20261226, trials 64) - full-width
  secp256k1 invariants including synthetic negation collisions, toy-scale walks
  with a two-to-one encoding and the measured success fraction at the scaled
  cap, and the exact ledger recomputation.

## 10. Relation to v4

v5 changes exactly one thing: the **probability model** the walk budget is
sized against, and with it the walk budget itself.

* v4 sized the budget for the *point*-collision birthday rate
  `1 - exp(-N^2/(2r))` and claimed `0.45`, i.e. it deliberately ignored the
  negated relation that the implementation had been recovering since v2.  The
  table is keyed by the x-coordinate, so the honest rate of the implemented
  algorithm is the x-collision rate `1 - exp(-N^2/r)`, which is twice as
  large.
* v5 therefore needs `N^2/r >= -ln(0.605)` instead of `N^2/(2r) >= -ln(0.55)`,
  which shrinks the walk budget by a factor `sqrt(2)`:
  `N = 241223196429649448716915192783635335702` instead of
  `372760656567695505646399274068377725140`.
* The claimed probability drops from `0.45` to `0.395` (still above the `0.39`
  floor), because the budget is smaller; the model that justifies it is now
  the one the code actually implements.
* The per-step instruction ledger (380 Ir of extras on top of the `C = 1000`
  reference operation), the algorithm, the increment table, the batch
  inversion and the parallel structure are **unchanged** from v4.
* Two stale figures inherited from v4 are corrected here: the memory comment
  in `rho.py` said `2^135.911` bytes for a `192N` table (the correct value at
  the v4 budget was `2^135.716`), and the v4 slot-index width was 129 bits
  (it is 128 bits at both budgets).

Cost, budget, probability and memory figures of v5 are stated in full above;
v4's own submission is left untouched.
