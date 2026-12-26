# Machine basis and cost ledger (secp256k1-ecdlp, candidate v4)

The ledger below is identical to the accepted v3 candidate: same algorithm,
same per-step items, same budget `N = ceil(sqrt(6*r/5))`, same work and the
same score `128.596186`. v4 changes the source documentation only (see
section 10).

## 1. Cost convention used

* Reference operation of the track: **batched incomplete affine addition**,
  `6M`, with `S = M`, `A = 0`; one reference operation is priced at
  `C = 1000` scalar AArch64 instruction equivalents (`6 * 179 = 1074`
  rounded down to the track price).
* `W = H + R/C`, where `H` counts **reference operations** and `R` counts
  **all other instructions** (instruction equivalents).
* `score = log2(W)`, lower is better. Incumbent baseline: `129.000802`
  (`64500401/500000`). Previous candidate v2: `128.790417`.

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
| visited-point table insert | 200 | static table, load factor 0.5, <= 3 probes; each probe = multi-word address arithmetic (slot index needs 129 bits -> 3-word byte offset, ~15 Ir) + 32-byte key compare (~10 Ir); insert = 96-byte entry write + occupancy bitmap update (~20 Ir). Upper bound 200 Ir. |
| loop, branching, walk-state bookkeeping | 38 | |
| **extras per step** | **380** | charged in `R` |

Total instruction count per step is 1,454 Ir, of which the reference operation
is priced at `C = 1000`; the excess 380 Ir is charged in `R`.

## 4. Walk budget

```
N = ceil(sqrt(6*r/5)) = 372760656567695505646399274068377725140
log2(N) = 128.1315172029169
N / sqrt(r) = 1.0954451150103321
```

The cap rule is exact and rational: `5*N^2 >= 6*r` and `5*(N-1)^2 < 6*r` are
verified by integer arithmetic in `rho.py`. At this cap the conservative
point-collision birthday model gives `1 - exp(-3/5) = 0.4511883639`, which is
the claimed probability (0.45).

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
H = N                              = 372760656567695505646399274068377725140
R = N * 380 + 34,710,848           = 141649049495724292145631724145983570264048
W = H + R/C
  = 372760656567695505646399274068377725140
    + 141649049495724292145631724145983570264048 / 1000
  = 514409706063419797792030998214361295404.048
score = log2(W) = 128.59618546992033...
```

Submitted as `128596186/1000000 = 128.596186` (rounded up). Against the
incumbent baseline `129.000802` the margin is `0.404616` bits; against the
accepted v2 candidate `128.790417` it is `0.194231` bits.

## 7. Break-even analysis

The score reaches a given reference when the per-step extras grow to
`1000 * (2^reference / N - 1)`:

| reference | break-even extras Ir | charged |
|---|---|---|
| incumbent baseline `129.000802` | 826.8 | 380 |
| accepted v2 `128.790417` | 578.9 | 380 |

So the claim has more headroom than v2 (439.7 against the baseline): the same
absolute overhead is relatively smaller at a smaller cap. Sensitivity:

| extras Ir/step | score |
|---|---|
| 380 (charged) | 128.596186 |
| 400 | 128.616944 |
| 420 | 128.637408 |
| 440 | 128.657586 |

## 8. Memory model

| item | size |
|---|---|
| visited-point table | `2N` slots x 96 bytes (32-byte x-coordinate, 32-byte A, 32-byte B) = `192N` bytes = `71,570,046,060,997,537,084,108,660,621,128,523,226,880` |
| occupancy bitmap | `2N` bits = `N/4` bytes |
| walk states (`4096` walks) | < 1 MiB |
| batch-inversion buffers (`4096`) | < 1 MiB |
| **peak total** | `2^135.716` bytes (`log2 = 135.71647970363804`) |

The table is **statically pre-allocated** with a load factor of 0.5, so there
is no rehash and no growth-phase 3x peak; the slot index needs 129 bits, so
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

## 10. Relation to v3

v4 is v3 with the source documentation corrected. Three sentences that v3
inherited from v1 were inaccurate and are fixed here:

1. the `rho.py` module docstring named the v1 candidate folder;
2. it stated that keying the visited-point table by the 32-byte x-coordinate
   makes "a repeated point detected with certainty (**no false positives**)",
   which is false as stated - on a curve of prime order that key is two-to-one
   onto `(r-1)/2` values because `X = (x,y)` and `-X = (x,p-y)` share it.  The
   algorithm handles that correctly (both relations are formed, each is
   verified against the target, and the walk continues when neither verifies),
   but the sentence was the kind of overstatement the referee objected to in
   v1, so v4 states the two-to-one property explicitly in the module
   docstring and in `pt_encode()`;
3. it quoted stale magnitudes (`2^128.24` steps, `2^134.8` bytes of table)
   from the v1 budget instead of the v4 budget (`2^128.13` steps, `2^135.72`
   bytes of table).

No cost, budget, probability or memory figure changes.
