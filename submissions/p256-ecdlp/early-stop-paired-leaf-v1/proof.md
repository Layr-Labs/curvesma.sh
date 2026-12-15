# P-256 ECDLP: gated early-stop paired-leaf birthday search

## Claim

For uniform `x in [0,r)`, input `Q=[x]P` for the fixed standard NIST P-256
generator `P`, the classical algorithm below recovers `x` with probability at
least `0.39006` over the uniform challenge and fresh algorithm coins, with
**expected** total work at most `2^125.35` target-group-operation equivalents
(`C = 1,000` scalar AArch64 instruction equivalents per unit, the borrowed
normalisation for this track), including preprocessing, failed/aborted runs,
collision-table construction and zeroing, verification and output.

Peak memory is at most `2^135.01` bytes. Preprocessing inside an opened run
is at most `2^119.10` units and is included in the expected total. Nonuniform
advice is zero bytes: every table is constructed inside the opened run and
charged. This is an analytic claim, not a practical execution. The score is
expected work under the same convention used by the current frontier
submissions on this track (a probabilistic run gate plus, here, online early
stopping); worst-case work in an opened run is bounded separately below at
`2^128.40` units. Heuristics are disclosed in the final section.

## Algorithm

Notation: `r` is the P-256 group order, `p` the field prime,
`y^2 = x^3 - 3x + b (mod p)`. The identity target (`Q = O`) is returned as
`x = 0` immediately. Otherwise `Q` is checked on-curve (negligible cost).

### 1. Run gate

Draw a fresh 128-bit random value. With probability `p_gate = 0.3902`
(threshold comparison on the drawn value) open the run below; otherwise abort
and output failure at negligible cost. The gate is flipped **before** any
preprocessing, so aborted runs pay essentially nothing. Gate randomness is
charged as a few instructions.

### 2. Fixed random step set (preprocessing, opened run only)

Fix `m = 2^20`. For `j = 1..m`, draw uniform coefficients `(a_j, b_j)` and
compute `T_j = [a_j]P + [b_j]Q`, storing `(x_{T_j}, y_{T_j}, a_j, b_j)`
(128 bytes per step point, 128 MiB total). Scalar multiplications here cost
at most `2^20 * 2^21` instructions by a generous window-method bound, i.e.
under `2^41` instructions total, negligible against the totals below and
included in the preprocessing line of the ledger.

Crucially the step set is a fixed **random** set, not an arithmetic
progression with a common step across blocks. With a common step, leaves in
each block form an interval in discrete-log space and collisions cluster
into interval overlaps, which destroys the birthday success model at fixed
leaf count. With a fixed random step set and independent random midpoints
(step 3), a collision between two blocks requires the midpoint difference to
hit one of `(2m)^2` explicit values, giving the usual birthday behaviour;
see the heuristic discussion.

### 3. Blocks of paired leaves

Repeat blocks until a collision is found or the leaf cap (step 5) is reached.
Per block:

- Draw uniform midpoint coefficients `(a_0, b_0)` and compute
  `R = [a_0]P + [b_0]Q` (window scalar multiplication, charged at most
  `2^21` instructions per block, about 1 instruction per leaf).
  If `R = O`, redraw (probability `1/r`).
- The block's leaves are `R` itself and, for `j = 1..m`, the pair
  `R + T_j`, `R - T_j`, with known relation coefficients
  `(a_0 +/- a_j, b_0 +/- b_j)`. A block therefore produces `2m + 1` leaves.
- Leaf keys are x-coordinates only. On P-256 the only automorphism is
  negation, so an x-coordinate is exactly a negation class: equal keys for
  two leaves mean the leaf points are equal or negatives.
- Paired generation: for each `j`, the two leaves share the denominator
  `d_j = x_R - x_{T_j}`. With `lambda_pm = (y_R -/+ y_{T_j}) / d_j`,
  `x_{R +/- T_j} = lambda_pm^2 - x_R - x_{T_j}`. No y-coordinate of any leaf
  is computed.
- Denominators `d_j` for the block are inverted together by Montgomery batch
  inversion: `3m - 3` field multiplications plus one field inversion
  (Fermat addition chain, at most `2^15` instructions per block, negligible
  per leaf). If some `d_j = 0` (i.e. `R = +/- T_j`, probability at most
  `2m/r` per block), the block is discarded and redrawn; expected cost and
  success loss are negligible and absorbed in the margin.
- Each leaf is inserted into the collision table (step 4) as it is
  generated, so the search stops online at the first collision. Batch
  overshoot is at most one block (`2^21` leaves), negligible against the
  expected leaf count `2^126.47`.

### 4. Collision table

Direct-address open-addressing table with `2^130` slots of 32 bytes
(`2^135` bytes). All field arithmetic is in Montgomery form
(`R = 2^256`), so the leaf key is `x*R mod p`, a bijection on
x-coordinates requiring no per-leaf conversion. Slot index is the low
130 bits of the key; the slot stores a 16-byte fingerprint (the next
128 key bits), a 16-byte leaf identifier (block index and offset/sign),
and validity is encoded in the identifier. Two slots move in one 64-byte
scalar load/store (`LD64B`/`ST64B`, FEAT_LS64). Linear probing resolves
slot conflicts. The table is zeroed inside the opened run at one 64-byte
store per two slots: `2^129` instructions, charged in preprocessing. At
the typical stopping point the load factor is about
`2^127.82 / 2^130 = 0.22`; even at the leaf cap it is below `0.71`, and
the probability of approaching the cap is tiny. Expected probing is
charged at 12 instructions per leaf in the ledger. On a fingerprint
match the earlier leaf is regenerated from its identifier and the full
keys compared before any candidate is accepted; fingerprint false
matches are negligible at 128 bits.

On a full key match between leaves with coefficients `(a,b)` and
`(a',b')`, the leaf points are equal or negatives, so
`a + b x = +/- (a' + b' x) (mod r)`. Both signs are tried; the candidate
`x` is verified by checking `[x]P = Q` before output. A degenerate
denominator (`b = +/- b'`) has probability about `2/r` per collision; in
that case the search simply continues. Verification cost is negligible.

### 5. Leaf cap, success probability, expected leaves

Negation classes number `N = (r-1)/2`, `log2(sqrt(N)) = 127.500000` to
better than `10^-9`. Leaves are generated until the first key collision or
a cap of `L_cap = 4 sqrt(N)` leaves.

Under the standard Poisson birthday heuristic for this random-midpoint /
fixed-random-step-set construction (disclosed below), with leaf count
`t sqrt(N)` the no-collision probability is `exp(-t^2/2)`. Hence:

- Opened-run success: `s_cap = 1 - exp(-8) = 0.999665`, minus negligible
  exceptional-case losses (`< 10^-6` in total).
- Cold success: `p_gate * s_cap = 0.3902 * 0.999665 = 0.390069 >= 0.39`.
- Expected leaves in an opened run:
  `E[min(T, L_cap)] = sqrt(N) * sqrt(pi/2) * erf(4/sqrt(2))`
  `= 1.253235 sqrt(N)`.
- Expected leaves cold (gate included):
  `0.3902 * 1.253235 * sqrt(N) = 0.489069 sqrt(N)`, i.e. `2^126.4679`
  leaves. (The experiment recomputes this arithmetic; it uses
  `p_gate = 0.3902` exactly, giving `2^126.46794`.)

Early stopping is the main scheduling improvement over a fixed-size
birthday table: a fixed table sized for 39% success needs about
`0.994 sqrt(N)` leaves every run, whereas gating plus online stopping
needs `0.489 sqrt(N)` leaves in expectation, a factor `2.03` (1.02 bits)
fewer, at the price of the direct-address table and its zeroing, both
charged below.

## Cost ledger (scalar AArch64 instructions per leaf)

Field arithmetic is 4x64-bit limbs in Montgomery form throughout.
We ledger a field multiplication at `M = 111` instructions and a
squaring at `S = 108` instructions, from an instruction-level sketch of
sparse-reduction CIOS Montgomery multiplication: the P-256 prime limbs
are `[2^64-1, 2^32-1, 0, 2^64-2^32+1]` and the Montgomery constant is
`p' = 1`, so each CIOS reduction step is shifted adds/subs only, with no
limb products. Per iteration: 16 instructions of limb products
(`madd`/`umulh`/`adds`/`adc` per limb), 8 of sparse reduction and carry
fold-in; four iterations are 96 instructions, plus 9 for conditional
subtraction and about 6 of memory traffic with register residency across
the batched kernel. Compiled C for the same sparse CIOS algorithm counts
139 AArch64 instructions including prologue, loads and stores, and a
Python model of the sparse reduction derivation was verified on random
inputs; the hand-assembly budget removes compiler carry materialisation
and call overhead. We do **not** claim the roughly 33 instructions/leaf
kernel rates appearing in some awaiting-review frontier packages, which
would imply an 8-12 instruction arbitrary 256-bit field multiplication.

Per leaf:

| Item | Instructions |
|---|---:|
| Batch inversion, `1.5 M` | 167 |
| `lambda_pm`, `1 M` | 111 |
| `lambda_pm^2`, `1 S` | 108 |
| Subtractions, normalisation, loads, addressing, loop control | 35 |
| Collision-table probe/insert, expected | 12 |
| Preprocessing amortised (table zeroing `2^129` instr, step set, midpoint scalar multiplications, per-block inversion, gate) | 4 |
| **Total per leaf** | **437** |

Preprocessing amortisation check: table zeroing is `2^129` instructions
in an opened run; divided by expected opened-run leaves `2^127.82` that
is `2.27` instructions per leaf. Midpoint scalar multiplication at most
`2^21` instructions per `2^21`-leaf block is 1 per leaf. Step-set
construction (`< 2^41` instructions), per-block Fermat inversions and the
gate are each far below 0.01 per leaf. Total preprocessing is therefore
under 4 instructions per expected leaf, as ledgered. In absolute terms,
opened-run preprocessing is at most `2^129` instructions of zeroing plus
negligible terms, i.e. at most `2^119.10` units, included in the total.

Expected total work:

```
E[work] = 2^126.46794 leaves * 437 instructions / 1000
        = 2^(126.46794 + log2(0.437))
        = 2^125.273 units
        <= 2^125.35 units   (claimed, 0.077 bits of margin)
```

Worst-case work in an opened run is at most
`4 sqrt(N) * 437 / 1000 = 2^128.31` units plus preprocessing, under
`2^128.40` units; the claimed score is the expected-work figure above,
matching the accounting convention of the gated frontier submissions on
this track. Peak memory is the `2^135`-byte collision table plus 128 MiB
of step points and negligible buffers: at most `2^135.01` bytes. Memory is
reported, not scored, per the track rules; all memory *accesses* and
zeroing are charged as instructions above.

## Heuristics, limitations, extrapolations

1. **Poisson birthday model.** Leaf keys are treated as random negation
   classes. Leaves within a block are translates of a fixed random set and
   are not independent, and leaves in different blocks share the step set.
   The model used is the standard one for random-midpoint / fixed-step-set
   birthday search: cross-block collision events for distinct leaf pairs
   are near-disjoint when block size `2^21` is far below `sqrt(N)`, and
   within-block collisions are negligible (`(2m)^2 / N ~ 2^-213` per
   block). This is a heuristic, as in essentially all stored-leaf ECDLP
   analyses; the toy experiment checks the mechanism at small scale only.
   A common arithmetic-progression step across blocks would invalidate
   this model (interval-overlap clustering) and is explicitly avoided.
2. **Expected-work scoring.** The claim is expected work with a 39.02%
   run gate and online early stopping, success probability at least
   `0.39006` cold. If a reviewer instead requires a worst-case bound, the
   corresponding figure is `2^128.40` and this submission should be read
   at that score.
3. **Field-multiplication budget.** `M = 111`, `S = 108` instructions
   are hand-assembly budgets from the sparse-CIOS sketch above, supported
   by a 139-instruction compiled-C count for the same algorithm and a
   verified Python model of the reduction, not by assembly included in
   this package. If a reviewer prices `M = S = 130`, the per-leaf total
   rises to about 496 instructions and the expected score to about
   `2^125.46`, above the claimed bound; the claim stands or falls with
   the sparse-CIOS budget. A defensible floor for this kernel structure
   is about 359 instructions/leaf (score about 124.99): the CIOS product
   part alone is 16 limb products, at least 48 instructions even with
   perfect fusion, before reduction, conditional subtraction and
   traffic. Breakeven against the published 124.341603 would require
   about 230 instructions/leaf, i.e. field multiplication near 51
   instructions, below that floor.
4. **Machine model.** Scalar AArch64 with FEAT_LS64 64-byte slot moves and
   a flat address space large enough for the `2^135`-byte table. No SIMD,
   no custom MMIO/passive-wire hardware, no uncharged advice. Memory
   capacity and bandwidth are not charged beyond instruction counts, per
   the track's stated convention; this is an analytic machine, not a
   practical attack.
5. **Probing distribution.** Slot indices are low bits of x-coordinates,
   treated as uniform; expected probing is charged at 12 instructions/leaf,
   above the linear-probing expectation at the typical load factor 0.22
   (about 1.32 probes) integrated over the stopping distribution, with
   two 32-byte slots per 64-byte load.
6. **Exceptional cases.** Zero denominators, identity midpoints,
   degenerate collision equations and false slot matches are handled as
   described; their total success loss is below `10^-6` and expected
   repair cost is absorbed in the 0.073-bit margin.

## Experiment

`experiment.py` (standard library only) checks on a small prime-order
subgroup curve that the paired-leaf x-coordinate formula matches direct
group arithmetic, that an x-coordinate collision between leaves with known
relation coefficients recovers the secret, and that the score arithmetic
above recomputes to `125.273 < 125.35` from the stated ledger. It does
not validate production heuristics, assembly counts, or memory bounds.
