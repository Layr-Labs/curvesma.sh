# secp256k1-ecdlp: bounded one-trial parallel Pollard rho (candidate v4)

## 0. Lineage: v1 -> v2 -> v3 -> v4

**v4 differs from v3 in the source documentation only.** The algorithm, the
recovery logic, the cost ledger, the memory model, the evidence and the
claimed score are identical to v3 (`128.596186`). What v4 fixes are three
inaccurate sentences that v3 inherited from v1's `rho.py` docstrings:

* the module docstring still named the v1 candidate folder;
* it claimed that keying the table by the 32-byte x-coordinate makes "a
  repeated point detected with certainty (**no false positives**)", which is
  false as stated: on a curve of prime order the key is **two-to-one** onto
  `(r-1)/2` values, since `X = (x,y)` and `-X = (x,p-y)` share it.  The
  algorithm handles that correctly (both relations are formed and verified),
  but the sentence as written is exactly the kind of overstatement the
  referee objected to in v1;
* it quoted stale magnitudes ("`2^128.24` steps and `2^134.8` bytes of table")
  from the v1 budget.

v4 states the two-to-one property of the key and the actual magnitudes
(`2^128.13` steps, `2^135.72` bytes of table) in `rho.py` and in
`pt_encode()`.

The rest of this document describes v3, which is identical in substance.

**v1 -> v2.** v1 (`rho-generic-v1-20261226`, Yukon submission
`874e8001-2374-4252-876c-705ad39bb62a`) was rejected by the adversarial
referee with three findings. Two of them were fatal to the v1 claim, and both
were correct.

**v2 -> v3.** v2 (`rho-generic-v2-20261226`, Yukon submission
`71036562-4257-41ce-9a23-1edde2d02483`) was accepted by the adversarial
referee with the official score `128.790417` and an empty rejection reason.
v3 keeps the algorithm, the recovery logic, the memory model and the evidence
of v2 unchanged and changes exactly two things:

1. **The walk budget.** v2 used the classical expected Pollard-rho budget
   `N = ceil(sqrt(pi*r/2)) = 1.2533*sqrt(r)`. v3 uses the rational cap
   `N = ceil(sqrt(6*r/5)) = 1.0954*sqrt(r)`.
2. **The claimed probability, lowered accordingly from 0.50 to 0.45.**

Why that is the right trade: after the v1 fix, the algorithm recovers **both**
relations of an x-coordinate collision, so the *conservative* model of the
implemented algorithm - the subset of collisions for which the difference
relation holds, i.e. genuine **point** collisions - is a rigorous lower
bound on its success probability, and it gives

```
P_point-birthday = 1 - exp(-N^2/(2r)) = 1 - exp(-3/5) = 0.4511883639...
```

at the v3 cap. That is the number this candidate claims (0.45), comfortably
above the track's `0.39` floor. The other two models are higher and are
reported in section 4.

The effect on the score is `-0.194` bits against v2 (`128.790417 ->
128.596186`) and `-0.405` bits against the incumbent baseline (`129.000802`).
The headroom also improves: the per-step extras could grow to `826.8`
instructions before the score reached the incumbent baseline (v2: `439.7`),
because the same absolute overhead is relatively smaller at a smaller cap.

Everything the referee objected to in v1 (negated collisions, inconsistent
memory accounting, unreproducible experiment) was fixed in v2 and is inherited
unchanged; section 0 of v2's `proof.md` records that history, and v2's
`proof.md`, `machine.md` and `development-evidence.json` remain in the
repository as the record of the accepted candidate.

## 1. Claim

For the protected secp256k1 target (`p`, `r`, generator `P` as in
`target-profile.json`) and a uniform challenge `Q = [x]P` with `x` uniform in
`[0, r)`, the concrete bounded one-trial parallel Pollard-rho algorithm
described in section 2 returns `x` with **exploratory success probability at
least 0.45**, using at most

* `2^128.596186` reference units (1,000 scalar AArch64 instruction equivalents
  per reference unit), exactly `128596186/1000000`, and
* `2^135.716` bytes of peak total storage,

including all preprocessing, the full capped walk (including failed, degenerate
and spurious-collision outcomes), recovery, verification and output.

The success threshold of the track is `0.39`; only `0.45` is claimed.

## 2. Algorithm (inherited from v2, unchanged)

Parameters: group order `r`, generator `P`, target `Q`; increment table of
`m = 32` entries with known coefficients `(alpha_i, beta_i)`; `w = 4096`
parallel walks; capped total walk-step budget `N`.

The state of one walk is `(X, A, B, salt)` with the invariant

```
X = A * P + B * Q = [A + B*x] * P          (mod r)
```

* start: `X = Q`, `A = 0`, `B = 1`.
* one step: pick index `i` from `mix_index(encode(X), salt, m)`, set
  `X <- X + [alpha_i]P + [beta_i]Q`, `A <- A + alpha_i`, `B <- B + beta_i`
  (mod `r`). The invariant is preserved.
* the walk step is one **batched incomplete affine addition**: the `4096`
  walks of a round contribute one addition each and share a single Montgomery
  batch inversion, so one round costs one reference operation, not `4096`.
* visited-point table: key = the 32-byte x-coordinate of `X`, value =
  `(A, B)`. On a collision with a stored state `(A_p, B_p)` the two states
  satisfy either

  ```
  (a) X ==  X_p : (A - A_p)P + (B - B_p)Q = O   =>  x = (A_p - A) / (B - B_p)
  (b) X == -X_p : (A + A_p)P + (B + B_p)Q = O   =>  x = -(A + A_p) / (B + B_p)
  ```

  because a point and its inverse share the x-coordinate. **Both** candidates
  are formed, each is checked by `[candidate]P == Q`, and the first that
  verifies is returned. If neither verifies the walk **continues**; a trial is
  never aborted.
* verification is mandatory: the scalar is returned only if `[x]P == Q`.
* `N` counts *total* walk steps over all `4096` walks; the walks are summed,
  never divided by a parallel speed-up.

### 2.1 Cost of the walk step

One reference unit = one batched incomplete affine addition = `6M` = `6*179 =
1074` instruction equivalents, priced at `C = 1000`. The additional work per
step is 380 instruction equivalents (details in `machine.md`): batch-inversion
share (12), index mixing (70), coefficient update (60), visited-table insert
with multi-word addressing (200), loop and bookkeeping (38).

### 2.2 Budget

```
N = ceil(sqrt(6*r/5)) = 372760656567695505646399274068377725140
log2(N) = 128.1315172029169
```

The cap is a *budget*, not a prediction: the walk stops at the cap and the cap
is charged in full whether or not the trial succeeds.

### 2.3 Preprocessing, recovery, verification, output

All charged at the Jacobian mixed-addition price (one inversion per scalar
multiplication), because the preparation phase does not use batched affine
additions: the increment table (32 entries), the target point parse, the
coefficient bookkeeping, the final scalar multiplication for verification and
the 32-byte output. The exact instruction counts are in `machine.md` and total
`34,710,848` instructions outside the walk.

## 3. Why this cap

The cap is chosen so that the *weakest* of the reported models is the claimed
`0.45`:

| model | formula | at the v3 cap |
|---|---|---|
| point collisions, birthday (weakest, claimed) | `1 - exp(-N^2/(2r))` | `0.4511883639059735673715` |
| point collisions, exponential (mean `1.27*sqrt(r)`) | `1 - exp(-N/(1.27*sqrt(r)))` | `0.5779178048475353662768` |
| x-coordinate collisions, birthday | `1 - exp(-N^2/r)` | `0.6988057880877979033550` |
| x-coordinate collisions, exponential (mean `0.898*sqrt(r)`) | `1 - exp(-N/(0.898*sqrt(r)))` | `0.7047217876597612608014` |

The rule `N = ceil(sqrt(6r/5))` is rational and exact: `5*N^2 >= 6r` and
`5*(N-1)^2 < 6r` are verified by integer arithmetic in `rho.py`, and the
point-collision birthday model at that cap is exactly
`1 - exp(-3/5) = 0.4511883639...`.

## 4. Success probability: model and limits

The claim rests on the standard Pollard-rho collision-time heuristic, and is
disclosed as such.

* The point-collision birthday model is a **lower bound** for the implemented
  algorithm: a point collision (`X_1 == X_2`) always satisfies the difference
  relation, which the algorithm forms and verifies, so whenever a point
  collision occurs the trial succeeds. The x-coordinate collisions that the
  table actually detects are a superset, which is why the other three numbers
  are higher.
* The independence assumption of the birthday model is exactly what makes the
  rho collision heuristic a heuristic. It is standard and it is what the
  classical `sqrt(pi r/2)` expectation rests on, but it is not proved.
* The mixer is a cheap 64-bit multiply-xor over the x-coordinate and the walk
  salt, not a cryptographic hash. Disclosed as a deviation; a stronger mixer
  does not change the asymptotic collision rate but is not modelled here.
* The toy-scale check of the cap is empirical and consistent with the model:
  with the scaled cap `N_toy = ceil(sqrt(6q/5))` the measured fraction of
  toy trials that detect a collision inside the cap was `0.672, 0.625, 0.703,
  0.703, 0.641` for orders `1009, 10007, 100003, 1000003, 10000019`, against
  the x-collision birthday model `0.703, 0.702, 0.700, 0.699, 0.699`. The
  toy groups detect x-coordinate collisions (they use a two-to-one encoding),
  so they validate the *detection* model; the claimed probability is the
  weaker point-collision bound.
* The measured detection constant on toy groups is ~0.9*sqrt(q), consistent
  with `sqrt(pi/4) = 0.8862`, across orders `1009 ... 10000019`.
* No production-scale run was performed. No production success theorem is
  claimed.
* The probability is **per trial**; retries are not part of the claim. A
  failed trial is charged in full.

## 5. Memory model

| item | size |
|---|---|
| visited-point table | `2N` slots x 96 bytes (32-byte x, 32-byte A, 32-byte B) = `192N` bytes |
| occupancy bitmap | `2N` bits = `N/4` bytes |
| walk states (4096 walks) | < 1 MiB |
| batch-inversion buffers (4096) | < 1 MiB |
| **peak total** | `192N` bytes + O(1 MiB) = `2^135.716` bytes |

The table is allocated once, statically, with a load factor of 0.5, so there
is no rehash and no growth-phase 3x peak. The slot index needs 129 bits, so
the addressing is multi-word and is charged in the per-step table item. The
incumbent baseline claims `2^136.000001` bytes, so this candidate uses less
peak storage as well as less work.

## 6. Failure paths (all accounted for)

1. **No collision within the cap.** The walk ends at `N` steps and reports
   failure; charged in full. Probability ~0.549 under the claimed model.
2. **Negated collision.** Handled by the sum relation (the v1 bug).
3. **Spurious x-collision.** The candidate is rejected by verification and the
   walk continues; the budget is charged as usual.
4. **Degenerate denominator** (`B == +-B_p`). That candidate is skipped, the
   other relation is tried, otherwise the walk continues.
5. **Verification failure.** The trial fails; an unverified scalar is never
   emitted.
6. **Incorrect recovery.** Prevented by the mandatory `[x]P == Q` verification.
7. **Preprocessing failure.** Handled in the increment-table construction and
   charged in the preprocessing line of `machine.md`.
8. **Memory/table pressure.** None: the table is static and pre-allocated.

## 7. What is *not* claimed

* No novelty, no production break, no additional security bits, no
  cryptanalytic advantage over the generic bound.
* No quantum and no nonuniform-advice contribution; classical cold attack.
* No measured instruction counts; the counts are analytical AArch64 bounds.
* No production-scale execution and no production success theorem.
* No reuse of the walk across challenges; each challenge is a cold trial.

## 8. Evidence index

| file | content |
|---|---|
| `rho.py` | reference implementation: field arithmetic, Jacobian scalar multiplication, batched affine addition, the walk, dual-relation recovery, exact cost ledger with the rational cap rule |
| `experiment.py` | declared experiment (seed 20261226, trials 64): full-width checks incl. negation collisions, toy walks with a two-to-one encoding and the scaled-cap success fraction, ledger reproduction |
| `development-evidence.json` | output of the declared initial run |
| `machine.md` | instruction-level ledger, memory model, break-even analysis |
| `arithmetic.c` | standalone C reference for the batched incomplete affine addition and the Montgomery batch inversion, with self-tests |
| `target-profile.json` | copy of the track's target profile |
| `submission-note.md` | public note |
