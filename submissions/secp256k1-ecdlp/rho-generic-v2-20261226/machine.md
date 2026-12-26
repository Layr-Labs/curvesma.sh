# Machine basis and cost ledger (secp256k1-ecdlp, candidate v2)

## 1. Cost convention used

* Reference operation of the track: **batched incomplete affine addition**,
  `6M`, with `S = M`, `A = 0`; one reference operation is priced at
  `C = 1000` scalar AArch64 instruction equivalents (`6 * 179 = 1074`
  rounded down to the track price).
* `W = H + R/C`, where `H` counts **reference operations** and `R` counts
  **all other instructions** (instruction equivalents).
* `score = log2(W)`, lower is better. Incumbent baseline: `129.000802`
  (`64500401/500000`).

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

The table insert item was raised from 120 Ir (v1) to 200 Ir because the v1
memory claim implied a 99.98% load factor, which is incompatible with O(1)
probes and with multi-word addressing.

## 4. Walk budget

```
N = ceil(sqrt(pi*r/2)) = 426480701141192509811373698679887440424
log2(N) = 128.32574806473616
```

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
H = N                              = 426480701141192509811373698679887440424
R = N * 380 + 34,710,848           = 162062666433653153728322005498357262071968
W = H + R/C
  = 426480701141192509811373698679887440424
    + 162062666433653153728322005498357262071968 / 1000
  = 588543367574845663539695704178244702495.968
score = log2(W) = 128.7904163317396...
```

Submitted as `128790417/1000000 = 128.790417` (rounded up). The incumbent
baseline is `129.000802`; the margin is `0.210385` bits.

## 7. Break-even analysis

The score reaches the incumbent baseline when the per-step extras grow to

```
extras_break-even = 380 * (2^129.000802 / W - 1) + 380 = 439.66 Ir
```

We charge 380 Ir, i.e. 59.66 Ir of headroom. Sensitivity of the score:

| extras Ir/step | score |
|---|---|
| 380 (charged) | 128.790417 |
| 400 | 128.826 |
| 440 | 128.895 |
| 460 (would exceed the baseline) | 128.930 |
| 300 (if the table insert were cheaper than charged) | 128.622 |

The claim is therefore not knife-edge: even a 60% overrun of the table insert
item stays below the incumbent.

## 8. Memory model

| item | size |
|---|---|
| visited-point table | `2N` slots x 96 bytes (32-byte x-coordinate, 32-byte A, 32-byte B) = `192N` bytes = `81,884,294,619,108,961,883,783,750,146,538,388,561,408` |
| occupancy bitmap | `2N` bits = `N/4` bytes |
| walk states (`4096` walks) | < 1 MiB |
| batch-inversion buffers (`4096`) | < 1 MiB |
| **peak total** | `2^135.911` bytes (`log2 = 135.91071056545732`) |

The table is **statically pre-allocated** with a load factor of 0.5, so there
is no rehash and no growth-phase 3x peak; the slot index needs 129 bits, so
addressing is multi-word and is charged in the per-step table item. For
comparison, the incumbent baseline claims `2^136.000001` bytes, so this
candidate uses less peak storage as well as less work.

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
  with a two-to-one encoding, and the exact ledger recomputation.
