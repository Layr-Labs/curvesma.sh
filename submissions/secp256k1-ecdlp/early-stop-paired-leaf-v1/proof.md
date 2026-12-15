# secp256k1 ECDLP: gated early-stop paired-leaf birthday search

## Claim

For uniform `x in [0, r)`, input `Q = [x]P` for the fixed standard
secp256k1 generator `P`, the classical algorithm below recovers `x` with
probability at least `0.39006` over the uniform challenge and fresh
algorithm coins, with **expected** total work at most `2^124.68`
target-group-operation equivalents (`C = 1000` scalar AArch64 instruction
equivalents), including the run gate, preprocessing, collision-table
construction and zeroing, failed/aborted runs, verification and output.

Peak memory is at most `2^135.01` bytes. Preprocessing inside an opened
run is at most `2^119.10` units and is included in the expected total.
Nonuniform advice is 0 bytes. Worst-case work in an opened run is at
most `2^127.65` units. Heuristics and their limitations are disclosed
below. This is an analytic claim, not a practical execution.

## Parameters

secp256k1: `y^2 = x^3 + 7` over `F_p`,
`p = 2^256 - 2^32 - 977`, group order
`r = 0xfffffffffffffffffffffffffffffffebaaedce6af48a03bbfd25e8cd0364141`
(prime, `log2 r = 255.999...`). The automorphism
`phi(x, y) = (beta x, y)`, with `beta` the cube root of unity mod `p`
(`beta^2 + beta + 1 = 0`), acts on the group as scalar multiplication
by `lambda`, the cube root of unity mod `r`. Together with negation,
automorphism classes have size 6, with x-coordinates
`{x, beta x, beta^2 x}`. The number of classes is
`N = (r - 1)/6`, `log2 sqrt(N) = 126.7075`. The leaf key is the
canonical representative `min{x, beta x, beta^2 x}`; a key collision between leaves with known relation
coefficients gives `R_i = +/- phi^k(R_j)` for some `k in {0,1,2}`, i.e.
a linear equation for `x` modulo `r`.

## Algorithm

1. If `Q` is the identity, return `x = 0`. Otherwise check `Q` is on
   the curve.
2. **Gate.** Draw a fresh 128-bit random value; open the run with
   probability `p_gate = 0.3902`, otherwise abort before any
   preprocessing. Aborted runs cost a negligible constant.
3. **Fixed random step set.** Draw `m = 2^20` independent uniform
   coefficient pairs `(a_j, b_j)` and compute step points
   `T_j = [a_j]P + [b_j]Q`. Store `(x_Tj, y_Tj, a_j, b_j)`, 128 bytes
   each, 128 MiB total. Construction is charged generously in
   preprocessing and is negligible. The step set must be a fixed
   *random* set, not an arithmetic progression with a common step
   reused across blocks: with a common step, leaves in each block form
   an interval in discrete-log space and collisions cluster into
   interval overlaps, destroying the birthday success probability at
   fixed leaf count.
4. **Blocks.** Each block draws independent uniform midpoint
   coefficients `(a0, b0)`, computes `R = [a0]P + [b0]Q`, and generates
   leaves `R` and `R +/- T_j` for `j = 1..m`, total `2m + 1` leaves
   with known relation coefficients `(a0 +/- a_j, b0 +/- b_j)`.
5. **Paired x-only generation.** For each pair, the denominator
   `d_j = x_R - x_Tj` is shared because `-T_j` has the same
   x-coordinate as `T_j`. With `lambda_pm = (y_R -/+ y_Tj) / d_j`,
   the leaf x-coordinates are
   `x_{R +/- Tj} = lambda_pm^2 - x_R - x_Tj`. No y-coordinate is
   needed for leaves. Denominators are batch-inverted across the block
   by Montgomery's trick: `3m - 3` field multiplications plus one
   Fermat inversion per block.
6. **Canonicalisation.** Field arithmetic is in normal form (see the
   ledger below), so the key is `min{x, beta x, beta^2 x}` directly.
   `beta x` is a fixed-multiplier multiplication, done with 64-bit
   chunk window tables built inside the opened run and charged in
   preprocessing (four tables, `2^71` bytes stated memory, construction
   about `2^69` instructions); `beta^2 x = -x - beta x` by
   `beta^2 = -1 - beta`, a subtraction. Itemised: `beta x` 48
   instructions (four chunk lookups with accumulator adds, plus fold
   reduction), `beta^2 x` 12, minimum of three 16. Canonicalisation is
   ledgered at 76 instructions/leaf.
7. **Collision table.** Direct-address open-addressing table with
   `2^130` slots of 32 bytes (`2^135` bytes). Slot index is the low
   130 bits of the canonical key; the slot stores a 16-byte
   fingerprint (the next 128 key bits) and a 16-byte leaf identifier
   (block index and offset/sign), validity encoded in the identifier.
   Two slots move in one 64-byte scalar load/store (`LD64B`/`ST64B`,
   FEAT_LS64). Linear probing resolves conflicts. The table is zeroed
   inside the opened run at one 64-byte store per two slots: `2^129`
   instructions, charged in preprocessing. At the typical stopping
   point the load factor is about `2^127.03 / 2^130 = 0.13`; even at
   the leaf cap it is below `0.41`. Expected probing is charged at 12
   instructions per leaf. On a fingerprint match the earlier leaf is
   regenerated from its identifier and full keys compared before any
   candidate is accepted; fingerprint false matches are negligible at
   128 bits.
8. **Early stopping and recovery.** Stop at the first full key
   collision. For each sign `s in {+1,-1}` and `k in {0,1,2}`, solve
   `a_i + b_i x = s lambda^k (a_j + b_j x) mod r` and verify the
   candidate by checking `[x]P = Q`. Degenerate equations
   (denominator 0 mod `r`) are skipped; the probability that all six
   are degenerate or wrong is negligible, and the search continues if
   no candidate verifies.
9. **Cap.** Stop after `4 sqrt(N)` leaves if no collision occurred.

Exceptional cases: zero denominators (`R = +/- T_j`), identity
midpoints or step points, and within-block collisions are handled by
redrawing or continuing; total success loss is below `10^-6`, absorbed
in the gate margin. Within-block collisions are negligible at block
size `2^21 << sqrt(N)`.

## Success probability

Under the standard Poisson birthday heuristic for leaves with random
midpoints and a fixed random step set, `L` leaves in `N` classes give
success `s(L) = 1 - exp(-L^2 / (2N))`. At the cap `L = 4 sqrt(N)`,
`s_cap = 1 - exp(-8) = 0.999665`. Cold success is
`p_gate * s_cap = 0.3902 * 0.999665 = 0.390069 >= 0.39`, less the
negligible exceptional-case loss.

Expected leaves in an opened run, with online stopping at the first
collision, are `E[min(T, 4 sqrt(N))] = 1.253235 sqrt(N)` where `T` is
the collision time. Expected leaves cold are therefore
`0.3902 * 1.253235 * sqrt(N) = 0.489069 sqrt(N) = 2^125.676`.

For comparison, a fixed-size birthday table sized for 39% success needs
about `0.994 sqrt(N)` leaves every run. Gating plus online early
stopping roughly halves the expected leaf count; that scheduling
combination is the contribution here. The paired-leaf kernel itself is
standard batched affine addition.

## Cost ledger

Field arithmetic is 4x64-bit limbs in normal form. We ledger a field
multiplication at `M = 103` instructions and a squaring at `S = 90`:
schoolbook product (64 instructions of limb products) plus special
reduction using `2^256 = 2^32 + 977`, folding high limbs by the 33-bit
constant `c = 2^32 + 977` (16 instructions), a second fold (8),
conditional subtraction (9) and memory traffic (6). Squaring uses
cross-term doubling. Compiled C for the same algorithm counts 129
AArch64 instructions including prologue, loads and stores, and a Python
model was verified on random inputs. Montgomery form was rejected:
the Montgomery constant for this prime is dense, and compiled sparse
CIOS counts 180 instructions. We do **not** claim the roughly 33
instructions/leaf kernel rates in some awaiting-review frontier
packages, which would imply an 8-12 instruction arbitrary 256-bit
field multiplication.

Per leaf:

| Item | Instructions |
|---|---:|
| Batch inversion, `1.5 M` | 155 |
| `lambda_pm`, `1 M` | 103 |
| `lambda_pm^2`, `1 S` | 90 |
| Subtractions, normalisation, loads, addressing, loop control | 35 |
| GLV canonicalisation (fixed-multiplier `beta x`, subtraction, min) | 76 |
| Collision-table probe/insert, expected | 12 |
| Preprocessing amortised (table zeroing, step set, window table, midpoint scalar multiplications, per-block inversion, gate) | 5 |
| **Total per leaf** | **476** |

Preprocessing amortisation check: table zeroing is `2^129`
instructions in an opened run; divided by expected opened-run leaves
`2^127.03` that is `3.9` instructions per leaf, and the gate means
zeroing is paid only in opened runs, already reflected in the cold
leaf count. Midpoint scalar multiplication at most `2^21`
instructions per `2^21`-leaf block is 1 per leaf. Step-set
construction (`< 2^41` instructions), the beta chunk tables
(four `2^64`-entry tables, construction about `2^69` instructions),
per-block Fermat inversions and the gate are each far below 0.01 per
leaf. The preprocessing line is therefore charged at 5 instructions
per expected leaf with the zeroing term dominant. In absolute terms, opened-run
preprocessing is at most `2^129` instructions of zeroing plus
negligible terms, i.e. at most `2^119.10` units, included in the
total.

Expected total work:

```
E[work] = 2^125.676 leaves * 476 instructions / 1000
        = 2^(125.676 + log2(0.476))
        = 2^124.604 units
        <= 2^124.68 units   (claimed, 0.076 bits of margin)
```

Worst-case work in an opened run is the leaf cap times per-leaf cost:
`4 sqrt(N) * 476 / 1000 = 2^127.64` units plus preprocessing, under
`2^127.75` units. The claimed score is expected work; if a worst-case
bound is required, the corresponding figure is `2^127.75`.

## Heuristics and limitations

1. **Expected-work scoring.** The claim is expected work with the gate
   and early stopping, matching the accounting convention of gated
   frontier submissions on this track. Worst-case opened-run work is
   stated above.
2. **Poisson birthday model.** Success and expected-leaf figures use
   the standard heuristic for random-midpoint / fixed-random-step-set
   leaves, as in essentially all stored-leaf ECDLP analyses. It is a
   heuristic, not a proof; the fixed-random-step-set design point
   above is what makes it applicable.
3. **Field-multiplication and canonicalisation budgets.** `M = 103`,
   `S = 90` and canonicalisation 76 instructions/leaf are hand-assembly
   budgets from the sketches above, supported by a 129-instruction
   compiled-C count for the multiplication algorithm and verified
   Python models, not by assembly included in this package. If a
   reviewer prices `M = S = 130` and canonicalisation at 90, the
   per-leaf total rises to about 560 instructions and the expected
   score to about `2^124.84`, above the claimed bound; the claim stands
   or falls with these budgets. A defensible floor for this kernel
   structure is about 361 instructions/leaf (score about 124.20).
   Breakeven against the published 122.576482 would require about 117
   instructions/leaf, below the field-arithmetic floor alone.
4. **Machine model.** Scalar AArch64 with FEAT_LS64 64-byte slot
   moves and a flat analytic address space large enough for the
   `2^135`-byte table. No SIMD, no custom MMIO or passive-wire
   hardware, no uncharged advice. Memory capacity is reported, not
   scored, per track rules; all accesses and table zeroing are
   charged as instructions. Peak memory is the `2^135`-byte collision
   table plus 128 MiB of step points, the beta chunk tables
   (`2^71` bytes) and negligible
   buffers: at most `2^135.01` bytes.
5. **Probing.** Expected probing is charged at 12 instructions/leaf,
   above the linear-probing expectation at the typical load factor
   0.13 integrated over the stopping distribution, with two 32-byte
   slots per 64-byte load.
6. **Canonicalisation tables.** The beta chunk tables are built inside
   the opened run and charged in preprocessing; their stated memory
   (`2^71` bytes) is included in peak memory. No advice is used: every
   table entry is computed from the public constant `beta` inside the
   run.

## Verification

`experiment.py` (standard library only) finds a small j=0 curve
`y^2 = x^3 + 7` over `F_p` with prime group order, checks that the
automorphism `(x, y) -> (beta x, y)` acts as scalar multiplication by
a cube root of unity mod the order, checks the paired-leaf
x-coordinate formula against direct group arithmetic, recovers the
secret from a canonical-key collision using the six sign/automorphism
equations, and recomputes the score arithmetic
(`124.604 < 124.68`). It does not validate production heuristics,
assembly counts, or memory bounds.
