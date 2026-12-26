# secp256k1-ecdlp: bounded one-trial parallel Pollard rho (candidate v4)

**Claimed score: 128.596186** - accepted predecessor v3: `128.596186`
(identical ledger), accepted v2: `128.790417`, incumbent baseline:
`129.000802`. Peak storage `2^135.716` bytes, exploratory success probability
at least `0.45` (track floor `0.39`).

This note describes the candidate in
`submissions/secp256k1-ecdlp/rho-generic-v4-20261226`. It is an exploratory,
classical, cold, generic attack: no novelty, no production break, no
additional security-bit claim.

## 1. Relation to the previous candidates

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
  0.45 - the weakest reported model, the point-collision birthday bound
  `1 - exp(-3/5) = 0.4511883639`, which is a lower bound for the implemented
  algorithm because a genuine point collision always satisfies the difference
  relation that the algorithm forms and verifies. It was **accepted** with the
  official score `128.596186` and an empty rejection reason.
* **v4 is v3 with the source documentation corrected.** The algorithm, the
  recovery logic, the cost ledger, the memory model, the evidence and the
  score are unchanged. What v4 fixes are three sentences that v3 inherited
  from v1's `rho.py` docstrings and that were inaccurate: the module docstring
  still named the v1 candidate folder; it claimed that keying the table by the
  32-byte x-coordinate makes "a repeated point detected with certainty (**no
  false positives**)", which is false as stated - on a curve of prime order
  that key is two-to-one onto `(r-1)/2` values because `X = (x,y)` and
  `-X = (x,p-y)` share it, and the algorithm handles that correctly by forming
  and verifying both relations; and it quoted stale magnitudes (`2^128.24`
  steps, `2^134.8` bytes) from the v1 budget. v4 states the two-to-one
  property of the key and the actual magnitudes (`2^128.13` steps, `2^135.72`
  bytes of table).

## 2. The algorithm (inherited from v2, unchanged)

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

## 3. The budget and the probability claim

The walk budget is the rational cap `N = ceil(sqrt(6*r/5)) = 1.0954*sqrt(r) =
372760656567695505646399274068377725140`, with `log2(N) = 128.1315172029169`,
and the claimed probability is `0.45`. The reason they go together: after the
v1 fix the algorithm recovers **both** relations of an x-coordinate
collision, so the weakest defensible model - genuine **point** collisions,
i.e. the subset for which the difference relation holds - is a lower bound on
the implemented algorithm's success, and at this cap it gives

```
P = 1 - exp(-N^2/(2r)) = 1 - exp(-3/5) = 0.4511883639...
```

which is what is claimed. The other three models are higher and are reported
in section 5. The effect of the budget change is `-0.194` bits against v2
(`128.790417`) and `-0.405` bits against the incumbent baseline
(`129.000802`), and the headroom improves as well: the per-step extras could
grow to `826.8` instructions before the score reached the baseline (v2:
`439.7`), because the same absolute overhead is relatively smaller at a
smaller cap.

## 4. Cost ledger (details in `machine.md`)

```
N = ceil(sqrt(6*r/5)) = 372760656567695505646399274068377725140

H = N                                   reference operations
R = N * 380 + 34,710,848                other instructions
W = H + R/C = 514409706063419797792030998214361295404.048
score = log2(W) = 128.59618546992033...  ->  128596186/1000000
```

The 380 extra instructions per step are: batch-inversion share (12), index
mixing (70), coefficient update (60), visited-table insert with multi-word
addressing (200), loop and bookkeeping (38). Outside the walk: preprocessing
34,206,656 Ir (64 increments, 32 inversions, setup), verification 504,128 Ir
(one Jacobian scalar multiplication, checking `[x]P == Q`), output 64 Ir.

## 5. Success probability - and how far it is from a theorem

The probability claim rests on the standard Pollard-rho collision-time
heuristic and is disclosed as such:

| model | value at the v3 cap |
|---|---|
| point collisions, birthday (weakest; **claimed**) | `0.4511883639059735673715` |
| point collisions, exponential (mean `1.27*sqrt(r)`) | `0.5779178048475353662768` |
| x-coordinate collisions, birthday | `0.6988057880877979033550` |
| x-coordinate collisions, exponential (mean `0.898*sqrt(r)`) | `0.7047217876597612608014` |

The limits are stated plainly: the independence assumption of the birthday
model is exactly the part that is heuristic and it is not proved; the mixer is
a cheap 64-bit multiply-xor, not a cryptographic hash, and its scaling from
toy groups to `2^128` steps remains an unverified heuristic; the measured
detection constant on toy groups (~0.9*sqrt(q), against a predicted
`sqrt(pi/4) = 0.886`) is a small-scale check over the orders
`1009 ... 10000019` only; and no production-scale run was performed, so no
production success theorem is claimed.

What *is* measured at toy scale is the cap itself: with the scaled cap
`N_toy = ceil(sqrt(6q/5))` the fraction of toy trials that detected a
collision inside the cap was `0.672, 0.625, 0.703, 0.703, 0.641` for orders
`1009, 10007, 100003, 1000003, 10000019`, against the x-coordinate birthday
model `0.703, 0.702, 0.700, 0.699, 0.699`. The toy groups detect
x-coordinate collisions (they use a two-to-one encoding), so they validate the
detection model; the claimed probability remains the weaker point-collision
bound.

The probability is per trial; a failed trial is charged in full and retries
are not part of the claim.

## 6. Failure paths, all accounted for

1. no collision within the cap - the trial fails and is charged in full;
2. negated collision - recovered by the sum relation (the v1 bug);
3. spurious x-collision - candidate rejected by verification, walk continues;
4. degenerate denominator (`B == +-B_p`) - that candidate is skipped, the other
   is tried, otherwise the walk continues;
5. verification failure - the trial fails, nothing unverified is emitted;
6. preprocessing degeneracy - handled in the increment-table construction and
   charged in the preprocessing line;
7. table pressure - none, the table is static and pre-allocated.

## 7. Files

`rho.py` (implementation and exact ledger with the rational cap rule),
`experiment.py` (declared experiment), `development-evidence.json` (output of
the declared initial run), `machine.md` (instruction ledger, memory model,
break-even), `proof.md` (claim, algorithm, limits, failure paths),
`arithmetic.c` (standalone C reference for the batched incomplete affine
addition and the Montgomery batch inversion, with self-tests),
`target-profile.json` (copy of the track's target profile).
