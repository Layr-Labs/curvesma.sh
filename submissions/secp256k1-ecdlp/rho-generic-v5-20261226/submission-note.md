# secp256k1-ecdlp: bounded one-trial parallel Pollard rho (candidate v5)

**Claimed score: 127.968305** - accepted predecessor v4: `128.596186`,
accepted v3: `128.596186`, accepted v2: `128.790417`, incumbent baseline:
`129.000802`. Peak storage `2^135.089` bytes, exploratory success probability
at least `0.395` (track floor `0.39`).

This note describes the candidate in
`submissions/secp256k1-ecdlp/rho-generic-v5-20261226`. It is an exploratory,
classical, cold, generic attack: no novelty, no production break, no
additional security-bit claim.

## 1. What changed relative to v4

**Only the probability model the walk budget is sized against, and with it the
budget itself.** The algorithm, the recovery logic, the per-step instruction
ledger, the memory model, the experiment and the evidence are unchanged from
v4.

* v3 and v4 sized the walk budget against the **point**-collision birthday
  rate `1 - exp(-N^2/(2r))` and claimed `0.45`, deliberately ignoring the
  negated relation that the implementation has been recovering since v2.
* The visited table is keyed by the 32-byte **x-coordinate**. On a curve of
  prime order the x-coordinate takes exactly `r/2` distinct values, because
  `X = (x,y)` and `-X = (x,p-y)` share it, and the walk recovers **both**
  relations of such a collision. The birthday rate of the implemented
  algorithm is therefore the x-collision rate `1 - exp(-N^2/r)`, which is
  twice the point-collision rate.
* v5 requires `N^2/r >= -ln(0.605)` instead of `N^2/(2r) >= -ln(0.55)`, so the
  walk budget shrinks by a factor `sqrt(2)`:
  `N = 241223196429649448716915192783635335702` instead of
  `372760656567695505646399274068377725140`.
* The claimed probability drops from `0.45` to `0.395` - still above the
  `0.39` floor - because the budget is smaller. The model that justifies it is
  now the one the code actually implements.

The score moves `128.596186 -> 127.968305`, i.e. `-0.628` bits.

## 2. History of the candidate family

* `rho-generic-v1-20261226` (submission `874e8001-2374-4252-876c-705ad39bb62a`,
  claimed `128.704260`) was **rejected** by the adversarial referee: the
  visited-point table was keyed by the x-coordinate only, so on secp256k1 the
  first collision was a *negated* collision about half the time, and the v1
  code tested only the difference relation and aborted the whole trial when it
  did not verify (recomputed success probability about `0.396/0.376`, below the
  `0.39` floor); the peak-memory figure `2^134.911` bytes implied a 99.98%
  load factor, incompatible with O(1) probes; and the declared experiment
  timed out at the runner's 20 s limit.
* `rho-generic-v2-20261226` (submission `71036562-4257-41ce-9a23-1edde2d02483`,
  claimed `128.790417`) fixed all three and was **accepted**: official score
  `128.790417`, `judgment.valid = true`, empty rejection reason.
* `rho-generic-v3-20261226` (submission `91bb84c9-a695-43cc-a31e-fa65b5b79e12`,
  claimed `128.596186`) tightened the walk budget to the rational cap
  `N = ceil(sqrt(6*r/5))` and lowered the claimed probability from 0.50 to
  0.45. It was **accepted** with the official score `128.596186` and an empty
  rejection reason.
* `rho-generic-v4-20261226` (submission `82979f1e-f3ac-4050-a9b2-76b49b251322`,
  claimed `128.596186`) is v3 with the source documentation corrected: the
  module docstring named the v1 folder, it claimed that an x-keyed table
  detects a repeated point "with certainty (**no false positives**)" (false as
  stated - the key is two-to-one onto `(r-1)/2` values), and it quoted stale
  magnitudes from the v1 budget. It was **accepted** with the official score
  `128.596186` and an empty rejection reason.

## 3. The algorithm (inherited from v2, unchanged)

State of a walk: `(X, A, B, salt)` with the invariant
`X = A*P + B*Q = [A + B*x]*P`. The walk starts at `X = Q`, `A = 0`, `B = 1`. A
step selects an increment `i` from a 32-entry table with known coefficients
`(alpha_i, beta_i)` using a salted 64-bit multiply-xor mix of the
x-coordinate, and updates `X += [alpha_i]P + [beta_i]Q`, `A += alpha_i`,
`B += beta_i` (mod `r`).

The `4096` parallel walks of a round each contribute one incomplete affine
addition and share a single Montgomery batch inversion, so **one walk step is
one reference operation**. The walks are summed, never divided by a parallel
speed-up.

On a collision with a stored state, both candidate relations are formed and
verified against the target - the difference relation `x = (A_p-A)/(B-B_p)`
for equal points and the sum relation `x = -(A+A_p)/(B+B_p)` for inverse
points, which share their x-coordinate - and the first that satisfies
`[x]P == Q` is returned. A candidate that fails verification is discarded and
the walk continues; a trial is never aborted. Verification is mandatory: no
unverified scalar is ever emitted.

## 4. The budget and the probability claim

The walk budget is the rational cap

```
N = ceil(sqrt(r * 502526820951295639 / 10^18))
  = 241223196429649448716915192783635335702
  = 0.7088912617258698 * sqrt(r)
log2(N) = 127.50363625161833
```

`502526820951295639 / 10^18` is a **certified rational upper bound** on
`-ln(0.605) = -ln(1 - 0.395)`. The certification is done in exact rational
arithmetic inside `rho.py`: `-ln(1-x) = sum_{k>=1} x^k / k` truncated at
`K = 60` with the geometric tail bound `x^(K+1)/((K+1)(1-x))` at
`x = 395/1000` gives a rational upper bound strictly below
`502526820951295639 / 10^18`, and the minimality of `N` is checked by the
integer comparisons `N^2 * 10^18 >= r * 502526820951295639` and
`(N-1)^2 * 10^18 < r * 502526820951295639`. No floating-point value decides
the walk budget.

The reason the budget and the claim go together: the table is keyed by the
x-coordinate and the algorithm recovers both relations of an x-collision, so
the rate that governs the implemented algorithm is

```
P = 1 - exp(-N^2/r) = 0.395000000000000030050756635687528191582038284812644068496533805562838853792784889366226757
```

which is at least `0.395`, above the `0.39` floor. The point-collision rate
`1 - exp(-N^2/(2r)) = 0.2221825406...` is the rate of the *strict subset* of
collisions for which the difference relation happens to hold; it is reported
as a cross-check and is **not** what the claim rests on. This is stated
explicitly so that the interpretation of the claim is not ambiguous: a reader
who insisted on the point-only interpretation would read the claim as `0.222`,
which is below the floor.

The effect of the budget change is `-0.628` bits against v4 (`128.596186`) and
`-1.032` bits against the incumbent baseline (`129.000802`).

## 5. Cost ledger (details in `machine.md`)

```
N = ceil(sqrt(r * 502526820951295639 / 10^18)) = 241223196429649448716915192783635335702

H = N                                   reference operations
R = N * 380 + 34,710,848                other instructions
W = H + R/C = 332888011072916239229342966041416797979.608
score = log2(W) = 127.96830451862177...  ->  127968305/1000000
```

The 380 extra instructions per step are: batch-inversion share (12), index
mixing (70), coefficient update (60), visited-table insert with multi-word
addressing (200), loop and bookkeeping (38). Outside the walk: preprocessing
34,206,656 Ir (64 increments, 32 inversions, setup), verification 504,128 Ir
(one Jacobian scalar multiplication, checking `[x]P == Q`), output 64 Ir.

Memory: the visited table is `2N` slots x 96 bytes = `192N` bytes =
`46,314,853,714,492,694,153,647,717,014,457,984,454,784`, plus a `2N`-bit
occupancy bitmap, plus the walk states and batch-inversion buffers (< 1 MiB
each); peak total `2^135.089` bytes (`log2 = 135.0885987523395`), which is
below the incumbent baseline's `2^136.000001` bytes. The table is statically
pre-allocated with a load factor of 0.5, so there is no rehash and no
growth-phase peak; the slot index needs 128 bits and the multi-word
addressing is charged in the per-step table item.

## 6. Success probability - and how far it is from a theorem

| model | value at the v5 cap |
|---|---|
| x-coordinate collisions, birthday (**governing, claimed**) | `0.395000000000000030050756635687528191582038284812644068496533805562838853792784889366226757` |
| point collisions, birthday (strict subset, cross-check) | `0.222182540694797742476429198849477240441474941567430576246630502819307582417530546856600923` |
| point collisions, exponential (mean `1.27*sqrt(r)`) | `0.427751588390793277030821995611193397647912594832138839479996719744790238672804718047455384` |
| x-coordinate collisions, exponential (mean `0.898*sqrt(r)`) | `0.545877680137977039085228177885796332761200965821444601139978274206200514555014234936450140` |

The limits are stated plainly: the independence assumption of the birthday
model is exactly the part that is heuristic and it is not proved; the mixer is
a cheap 64-bit multiply-xor, not a cryptographic hash, and its scaling from
toy groups to `2^128` steps remains an unverified heuristic; the measured
detection constant on toy groups (~0.9*sqrt(q), against a predicted
`sqrt(pi/4) = 0.886`) is a small-scale check over the orders
`1009 ... 10000019` only; and no production-scale run was performed, so no
production success theorem is claimed.

What *is* measured at toy scale is the cap itself and, with it, the
**detection model**. With the scaled cap
`N_toy = ceil(sqrt(q * 502526820951295639 / 10^18))` (the same certified
rational bound applied to the toy order `q`), the fraction of the 64 toy
trials that detected a collision inside the scaled cap was

| toy order `q` | scaled cap | observed fraction | x-collision model | point-collision model |
|---|---|---|---|---|
| 1009 | 23 | 0.4375 | 0.4080 | 0.2306 |
| 10007 | 71 | 0.3438 | 0.3957 | 0.2227 |
| 100003 | 225 | 0.4062 | 0.3972 | 0.2236 |
| 1000003 | 709 | 0.4688 | 0.3951 | 0.2222 |
| 10000019 | 2242 | 0.3281 | 0.3951 | 0.2222 |

The toy groups use a two-to-one encoding (`v` and `-v` share the key), so they
detect exactly the kind of collision the production table detects. The
observed fractions track the **x-collision** model (mean 0.397 over the five
orders) and are far above the point-collision model (0.222), which is direct
small-scale evidence for the model the claim rests on.

One case is not a solution and is disclosed rather than hidden: the
degenerate self-collision of a state with itself (`A_1 == A_2`,
`B_1 == B_2`), where the difference relation is `0 == 0` and the sum relation
produces a candidate that fails verification. Such a pair is detected,
yields no solution and the walk continues; it requires the walk to revisit an
identical state and is a vanishing fraction of all x-collisions.
`collision_candidates()` filters the degenerate denominators
(`B - B_p == 0` and `B + B_p == 0`), so no division by zero can occur.

The probability is per trial; a failed trial is charged in full and retries
are not part of the claim.

## 7. Failure paths, all accounted for

1. no collision within the cap - the trial fails and is charged in full
   (probability `0.605` under the claimed model);
2. negated collision - recovered by the sum relation (the v1 bug);
3. spurious x-collision - candidate rejected by verification, walk continues;
4. degenerate denominator (`B == +-B_p`) - that candidate is skipped, the other
   is tried, otherwise the walk continues;
5. verification failure - the trial fails, nothing unverified is emitted;
6. preprocessing degeneracy - handled in the increment-table construction and
   charged in the preprocessing line;
7. table pressure - none, the table is static and pre-allocated.

## 8. Files

`rho.py` (implementation and exact ledger with the certified rational cap
rule), `experiment.py` (declared experiment), `development-evidence.json`
(output of the declared initial run, seed 20261226, 64 trials, runtime
4.5 s), `machine.md` (instruction ledger, memory model, break-even),
`proof.md` (claim, algorithm, limits, failure paths), `arithmetic.c`
(standalone C reference for the batched incomplete affine addition and the
Montgomery batch inversion, with self-tests), `target-profile.json` (copy of
the track's target profile).
