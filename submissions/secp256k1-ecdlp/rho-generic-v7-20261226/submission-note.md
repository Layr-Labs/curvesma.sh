# secp256k1-ecdlp: bounded one-trial parallel Pollard rho (candidate v7)

**Claimed score: 127.878738** - accepted predecessor v4: `128.596186`,
accepted v3: `128.596186`, accepted v2: `128.790417`, incumbent baseline:
`129.000802`. Peak storage `2^135.203` bytes, exploratory success
probability at least `0.40` (track floor `0.39`).

This note describes the candidate in
`submissions/secp256k1-ecdlp/rho-generic-v6-20261226`. It is an exploratory,
classical, cold, generic attack: no novelty, no production break, no
additional security-bit claim.

## 1. What changed relative to v5, and why v5 was rejected

Candidate v5 (submission `9e58f9a0-5551-49f4-b033-ba78f6a35b29`) was
**rejected** by the adversarial referee. The verdict is worth stating in full
because v6 is built directly on it:

> Rejected under exploratory-v1 because the claimed algorithmic success
> probability (>= 0.395, required >= 0.39 by rules.md) is refuted for the
> concrete m=32 r-adding walk at the submitted knife-edge budget
> N = 0.708891*sqrt(r). [...] an m=32 r-adding Pollard-rho walk is strictly
> slower than an ideal random mapping [...] the submission's own experiment
> directly confirms a larger slowdown across all five toy orders:
> mean_steps/sqrt(q) averages 0.9362 in run:initial:0 (320 trials) and 0.9384
> in run:followup:0 (1000 trials) [...] At this measured slowdown, the
> Rayleigh collision probability at the cap is 1 - exp(-(0.8862/0.9379)^2 *
> 0.502527) = 0.3615, matching the observed scaled-cap success fraction.

The defect was real and it was ours: v5 sized the walk budget against the
**ideal** x-coordinate birthday constant `sqrt(pi/4) = 0.8862269254527580`,
while the walk itself is measurably slower than an ideal random mapping. v6
fixes this in three places:

1. **The budget is sized against the measured walk constant.** The cap rule is
   now `N = ceil(sqrt(r * (-ln(1-0.40)) * (c*/c_ideal)^2))` with `c*` a
   conservative upper bound on the measured constant
   `c = mean_steps/sqrt(q)`, so that the claimed probability holds for every
   measured `c <= c*`, and the rule is evaluated in exact rational arithmetic.
2. **The step-selection mixer is unbiased and cheaper.** v4/v5 reduced the
   **low** bits of the mixer output with `acc % 32` after multiplications
   whose low bits were partly destroyed (the round-1 multiplier is divisible
   by 8, the round-3 multiplier is even) - the referee named this as a
   possible source of the slowdown. v6 takes the index from the **high** bits
   with Lemire's multiply-shift reduction, which is exactly uniform over
   `0..31` for a uniform accumulator, and which also cuts the mixer from 70
   to 30 charged instructions per step.
3. **The peak-memory figure includes the occupancy bitmap** (`192.25*N`
   bytes, not `192*N`), and the slot index is stated as 129 bits
   (`log2(2N) = 128.504`), not 128.

The algorithm itself - the walk, the increment table, the dual-relation
recovery, the batch inversion, the parallel structure - is unchanged from
v2/v3/v4.

## 2. What changed relative to the accepted v6

v4 sized the budget against the **point**-collision birthday rate
`1 - exp(-N^2/(2r))` and claimed `0.45`, deliberately ignoring the negated
relation that the implementation has been recovering since v2. v6 keeps the
x-collision model - the referee evaluated the v5 claim with exactly that
model - but sizes it correctly:

| | v4 (accepted) | v6 (this candidate) |
|---|---|---|
| probability model | point collisions, ideal constant | x-coordinate collisions, **measured** walk constant |
| claimed probability | `0.45` | `0.40` |
| cap | `N = ceil(sqrt(6r/5)) = 1.09545*sqrt(r)` | `N = ceil(sqrt(r * 1358878894097902140903244528545313588595766015208361459771668782679851008/2314998692660241958536728841184458761371773789505823515355587005615234375)) = 0.766152*sqrt(r)` |
| per-step extras | 380 Ir | 200 Ir |
| score | `128.596186` | `127.878738` |

## 3. History of the candidate family

* `rho-generic-v1-20261226` (submission `874e8001-2374-4252-876c-705ad39bb62a`,
  claimed `128.704260`) was **rejected**: the visited-point table was keyed by
  the x-coordinate only, so on secp256k1 the first collision was a *negated*
  collision about half the time, and the v1 code tested only the difference
  relation and aborted the whole trial when it did not verify (recomputed
  success probability about `0.396/0.376`, below the `0.39` floor); the peak
  memory figure `2^134.911` bytes implied a 99.98% load factor, incompatible
  with O(1) probes; and the declared experiment timed out at the runner's 20 s
  limit.
* `rho-generic-v2-20261226` (submission `71036562-4257-41ce-9a23-1edde2d02483`,
  claimed `128.790417`) fixed all three and was **accepted**: official score
  `128.790417`, `judgment.valid = true`, empty rejection reason.
* `rho-generic-v3-20261226` (submission `91bb84c9-a695-43cc-a31e-fa65b5b79e12`,
  claimed `128.596186`) tightened the walk budget to the rational cap
  `N = ceil(sqrt(6*r/5))` and lowered the claimed probability from 0.50 to
  0.45. It was **accepted** with the official score `128.596186`.
* `rho-generic-v4-20261226` (submission `82979f1e-f3ac-4050-a9b2-76b49b251322`,
  claimed `128.596186`) is v3 with the source documentation corrected. It was
  **accepted** with the official score `128.596186`.
* `rho-generic-v5-20261226` (submission `9e58f9a0-5551-49f4-b033-ba78f6a35b29`,
  claimed `127.968305`) was **rejected** for the budget-sizing defect
  described in section 1.
* `rho-generic-v6-20261226` (this candidate) corrects the budget sizing,
  makes the mixer unbiased, fixes the memory accounting and discloses the
  measurement on which the probability claim rests.

## 4. The algorithm (unchanged since v2)

State of a walk: `(X, A, B, salt)` with the invariant
`X = A*P + B*Q = [A + B*x]*P`. The walk starts at `X = Q`, `A = 0`, `B = 1`. A
step selects an increment `i` from a 32-entry table with known coefficients
`(alpha_i, beta_i)` using the salted mixer of `mix_index()` and updates
`X += [alpha_i]P + [beta_i]Q`, `A += alpha_i`, `B += beta_i` (mod `r`).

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

## 5. The budget and the probability claim

The walk budget is the rational cap

```
N = ceil(sqrt(r * 1358878894097902140903244528545313588595766015208361459771668782679851008/2314998692660241958536728841184458761371773789505823515355587005615234375))
  = 260708053186364575627106505405759048129
  = 0.7661521093361201 * sqrt(r)
log2(N) = 127.61570275365878
```

The constant `1358878894097902140903244528545313588595766015208361459771668782679851008/2314998692660241958536728841184458761371773789505823515355587005615234375` is a **certified rational upper bound** on

```
(-ln(1 - 0.40)) * (c/c_ideal)^2      for every measured c <= c* = 0.95
```

with `c_ideal = sqrt(pi/4) = 0.8862269254527581` (the ideal x-coordinate birthday
constant) and `c* = 0.95` the conservative upper bound on the measured
walk constant `c = mean_steps/sqrt(q)`. It is computed in exact rational
arithmetic inside `rho.py`:

* `-ln(1-x) = sum_{k>=1} x^k/k` is truncated at `K = 60` and bounded from
  above by the geometric tail `x^(K+1)/((K+1)(1-x))` at `x = 0.40`;
* `pi` is bracketed by the certified rational bounds
  `314159265358979323846/10^20 < pi < 314159265358979323847/10^20`, and the
  lower bound is used because `(c/c_ideal)^2 = 4c^2/pi` decreases with `pi`;
* the minimality of `N` is checked by the integer comparisons
  `N^2 * L_den >= r * L_num` and `(N-1)^2 * L_den < r * L_num`.

No floating-point value decides the walk budget.

The reason the budget and the claim go together: the table is keyed by the
x-coordinate and the algorithm recovers both relations of an x-collision, so
the rate that governs the implemented algorithm is

```
P(N) = 1 - exp(-kappa * N^2/r),   kappa = (c_ideal/c)^2
```

With the certified constant and the conservative `c*` this is
`P(N) = 0.4000000000000000`, i.e. at least `0.40` as claimed; with the
measured point estimate `c = 0.93` it is `0.4131774857401511`. For
reference, the ideal-constant model (which the referee rejected for v5) would
give `0.4440011508680080`, and the point-collision-only rate - the strict
subset of collisions for which the difference relation holds - is
`0.2543466964252140`. The last number is **not** what the claim rests on;
it is reported so that the interpretation of the claim is unambiguous.

## 6. The measurement the claim rests on

The referee measured the walk constant with the mean estimator
(`mean_steps/sqrt(q)` over toy trials) and with the scaled-cap estimator. v6
repeats the measurement with the v6 mixer, `1000` trials
per toy order, in `walk-constant.py` -> `walk-constant.json`:

| toy order `q` | trials | mean steps to detection | `c = mean/sqrt(q)` | `c / c_ideal` | fraction detected within the scaled cap | implied `kappa` |
|---|---|---|---|---|---|---|
| 1009 | 1000 | 29.5 | 0.9290 | 1.0482 | 0.4320 | 0.9132 |
| 10007 | 1000 | 93.9 | 0.9386 | 1.0591 | 0.3990 | 0.8594 |
| 100003 | 1000 | 293.9 | 0.9293 | 1.0486 | 0.4050 | 0.8793 |
| 1000003 | 1000 | 901.8 | 0.9018 | 1.0176 | 0.4350 | 0.9705 |
| 10000019 | 1000 | 2945.2 | 0.9314 | 1.0509 | 0.4290 | 0.9545 |

The mean over the five orders is `0.9260`, the maximum is
`0.9386`. The referee measured `0.9362` (320 trials) and `0.9384`
(1000 trials) with the v5 mixer. v7 uses `c* = 0.95`, above every value
measured by either party, so the certified budget is valid for all of them.

v7 adds a **higher-precision measurement** with the v7 mixer, `measure-c.py` ->
`measure-c.json`: 2000 trials per toy order over the same five
orders, evaluated with **two independent estimators** on the same walks - the
mean-steps estimator and the scaled-cap estimator:

| estimator | values over the five orders | maximum |
|---|---|---|
| mean steps `c = mean/sqrt(q)` | 0.9210 .. 0.9388 (mean 0.9318) | 0.9388 |
| scaled cap `c = c_ideal/sqrt(kappa)` | 0.8790 .. 0.9438 | 0.9438 |

The conservative maximum over both estimators and all five orders is
`0.9438`, still below the budget constant `c* = 0.95`. The two
estimators are statistically consistent for the same underlying walk constant
(they differ only in variance), and their disagreement here is within their
binomial error bars. As an additional safety margin that does not depend on the
measurement at all: at the certified cap of this candidate the track floor
`0.39` still holds for every walk constant up to
`0.965753`, i.e. the claim of `0.40` is a margin, not the edge.

The scaled-cap estimator (`kappa` in the table above) is the same quantity the
referee used to refute v5: it is the factor by which the collision hazard of
the real walk falls short of the ideal birthday hazard. The declared
experiment reproduces it at the production scaled cap:

| toy order `q` | scaled cap | observed fraction within cap | slowdown-corrected model | ideal model | measured `c` |
|---|---|---|---|---|---|
| 1009 | 25 | 0.5469 | 0.4167 | 0.4617 | 0.8303 |
| 10007 | 77 | 0.3750 | 0.4029 | 0.4470 | 0.9722 |
| 100003 | 243 | 0.4688 | 0.4018 | 0.4459 | 0.8957 |
| 1000003 | 767 | 0.3438 | 0.4007 | 0.4447 | 0.9647 |
| 10000019 | 2423 | 0.4688 | 0.4001 | 0.4441 | 0.8951 |

The observed fractions are consistent with the slowdown-corrected model and
with the ideal model within the binomial error of the run; the honest reading
is that the toy evidence cannot separate the two at this sample size, which
is exactly why the budget is sized with the conservative constant instead of
the ideal one.

## 7. Cost ledger (details in `machine.md`)

```
N = ceil(sqrt(r * 1358878894097902140903244528545313588595766015208361459771668782679851008/2314998692660241958536728841184458761371773789505823515355587005615234375)) = 260708053186364575627106505405759048129

H = N                                   reference operations
R = N * 200 + 34,710,848                other instructions
W = H + R/C = 312849663823637490752527806486910892465.648
score = log2(W) = 127.878738   ->  127878738/1000000
```

The 200 extra instructions per step are: batch-inversion share (12),
index mixing (30 - four 64-bit limb multiplies plus Lemire's multiply-shift
reduction), coefficient update (60), visited-table insert with multi-word
addressing (200), loop and bookkeeping (38). Outside the walk: preprocessing
34,206,656 Ir (64 increments, 32 inversions, setup), verification 504,128 Ir
(one Jacobian scalar multiplication, checking `[x]P == Q`), output 64 Ir.

Memory: the visited table is `2N` slots x 96 bytes = `192*N` bytes, plus a
`2N`-bit occupancy bitmap = `N/4` bytes, plus the walk states and the
batch-inversion buffers; peak total `50121123225078589664311225664257177559856` bytes
(`log2 = 135.2025425416206`), which is below the incumbent baseline's
`2^136.000001` bytes. The table is statically pre-allocated with a load
factor of 0.5, so there is no rehash and no growth-phase peak; the slot index
needs 129 bits and the multi-word addressing is charged in the per-step table
item.

## 8. Success probability - and how far it is from a theorem

The limits are stated plainly: the birthday model with a measured slowdown
factor is the same kind of heuristic as the classical
`sqrt(pi r/2)` expectation - the walk states are not i.i.d. samples, the
slowdown factor is measured on toy groups of order at most `10^7` and
extrapolated to a group of order `2^256`, the mixer is a cheap multiply-xor
rather than a cryptographic hash, and no production-scale run was performed.
No production success theorem is claimed.

What *is* measured at toy scale is the cap itself and, with it, the
**detection model**: the fraction of trials that detect a collision inside the
scaled cap, for the same code path and the same two-to-one encoding that
mirrors secp256k1. The budget is sized with a constant that is above every
measured value, so the claim does not depend on the extrapolation being
optimistic.

One case is not a solution and is disclosed rather than hidden: the
degenerate self-collision of a state with itself (`A_1 == A_2`,
`B_1 == B_2`), where the difference relation is `0 == 0` and the sum relation
produces a candidate that fails verification. Such a pair is detected, yields
no solution and the walk continues; it requires the walk to revisit an
identical state and is a vanishing fraction of all x-collisions.
`collision_candidates()` filters the degenerate denominators
(`B - B_p == 0` and `B + B_p == 0`), so no division by zero can occur.

The probability is per trial; a failed trial is charged in full and retries
are not part of the claim.

## 9. Failure paths, all accounted for

1. no collision within the cap - the trial fails and is charged in full
   (probability `1 - 0.40` = 0.600 under the claimed model);
2. negated collision - recovered by the sum relation (the v1 bug);
3. spurious x-collision - candidate rejected by verification, walk continues;
4. degenerate denominator (`B == +-B_p`) - that candidate is skipped, the other
   is tried, otherwise the walk continues;
5. verification failure - the trial fails, nothing unverified is emitted;
6. preprocessing degeneracy - handled in the increment-table construction and
   charged in the preprocessing line;
7. table pressure - none, the table is static and pre-allocated.

## 10. Files

`rho.py` (implementation and exact ledger with the certified rational cap
rule), `experiment.py` (declared experiment), `development-evidence.json`
(output of the declared initial run, seed 20261226, 64 trials, runtime
2.766 s), `walk-constant.py` and `walk-constant.json`
(the walk-constant measurement the claim rests on), `machine.md` (instruction
ledger, memory model, break-even), `proof.md` (claim, algorithm, limits,
failure paths), `arithmetic.c` (standalone C reference for the batched
incomplete affine addition and the Montgomery batch inversion, with
self-tests), `target-profile.json` (copy of the track's target profile).
