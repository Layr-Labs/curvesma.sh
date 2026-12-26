# secp256k1-ecdlp: bounded one-trial parallel Pollard rho (candidate v4)

## 0. Lineage: v1 -> v2 -> v3 -> v4

**v4 differs from v3 in the source documentation only.** The algorithm, the
recovery logic, the cost ledger, the memory model, the evidence and the
claimed score are identical to v3 (`127.968305`). What v4 fixes are three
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
(`2^127.50` steps, `2^135.09` bytes of table) in `rho.py` and in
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

**v4 -> v5.** v4 (`rho-generic-v4-20261226`, Yukon submission
`82979f1e-f3ac-4050-a9b2-76b49b251322`) was accepted by the adversarial
referee with the official score `128.596186` and an empty rejection reason;
its submission remains in the repository untouched.  v5 changes exactly one
thing: the probability model the walk budget is sized against, and with it the
budget itself.

1. **The model.** v3 and v4 deliberately priced the budget against the
   *point*-collision birthday rate `1 - exp(-N^2/(2r))` and claimed `0.45`,
   i.e. they ignored the negated relation that the implementation has been
   recovering since v2.  The visited table is keyed by the **x-coordinate**, so
   the rate that actually governs the implemented algorithm is the
   x-collision rate `1 - exp(-N^2/r)`, which is twice as large.  v5 sizes the
   budget against that rate.
2. **The budget.** `N^2/r >= -ln(0.605)` instead of `N^2/(2r) >= -ln(0.55)`,
   so `N` shrinks by a factor `sqrt(2)`:
   `241223196429649448716915192783635335702` instead of
   `372760656567695505646399274068377725140`.
3. **The claimed probability drops from `0.45` to `0.395`** - still above the
   `0.39` floor - because the budget is smaller.  The model that justifies it
   is now the one the code implements.

The per-step instruction ledger (380 Ir of extras on top of the `C = 1000`
reference operation), the algorithm, the increment table, the batch inversion,
the parallel structure and the memory model are **unchanged** from v4.  The
score moves `128.596186 -> 127.968305`, i.e. `-0.628` bits.

## 1. Claim

For the protected secp256k1 target (`p`, `r`, generator `P` as in
`target-profile.json`) and a uniform challenge `Q = [x]P` with `x` uniform in
`[0, r)`, the concrete bounded one-trial parallel Pollard-rho algorithm
described in section 2 returns `x` with **exploratory success probability at
least 0.395**, using at most

* `2^127.968305` reference units (1,000 scalar AArch64 instruction equivalents
  per reference unit), exactly `127968305/1000000`, and
* `2^135.089` bytes of peak total storage,

including all preprocessing, the full capped walk (including failed, degenerate
and spurious-collision outcomes), recovery, verification and output.

The success threshold of the track is `0.39`; only `0.395` is claimed.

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
N = ceil(sqrt(r * 502526820951295639 / 10^18)) = 241223196429649448716915192783635335702
log2(N) = 127.50363625161833
```

The cap rule is `N = ceil(sqrt(r * B))` with `B = 502526820951295639 / 10^18`,
a **certified rational upper bound** on `-ln(0.605) = -ln(1 - 0.395)`; the
certification is done in exact rational arithmetic inside `rho.py` by the
truncated series `-ln(1-x) = sum_{k>=1} x^k / k` with the geometric tail bound
`x^(K+1)/((K+1)(1-x))` at `x = 395/1000`, `K = 60`, and the minimality of `N`
is checked by integer comparisons (`N^2 * 10^18 >= r * 502526820951295639` and
`(N-1)^2 * 10^18 < r * 502526820951295639`).  No floating-point value decides
the walk budget.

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

The cap is chosen so that the model that governs the implemented algorithm -
the x-collision birthday rate - is at the claimed `0.395`:

| model | formula | at the v5 cap |
|---|---|---|
| x-coordinate collisions, birthday (**governing, claimed**) | `1 - exp(-N^2/r)` | `0.395000000000000030050756635687528191582038284812644068496533805562838853792784889366226757` |
| point collisions, birthday (strict subset, cross-check) | `1 - exp(-N^2/(2r))` | `0.222182540694797742476429198849477240441474941567430576246630502819307582417530546856600923` |
| point collisions, exponential (mean `1.27*sqrt(r)`) | `1 - exp(-N/(1.27*sqrt(r)))` | `0.427751588390793277030821995611193397647912594832138839479996719744790238672804718047455384` |
| x-coordinate collisions, exponential (mean `0.898*sqrt(r)`) | `1 - exp(-N/(0.898*sqrt(r)))` | `0.545877680137977039085228177885796332761200965821444601139978274206200514555014234936450140` |

The rule `N = ceil(sqrt(r * 502526820951295639 / 10^18))` is rational and
exact: `N^2 * 10^18 >= r * 502526820951295639` and
`(N-1)^2 * 10^18 < r * 502526820951295639` are verified by integer arithmetic
in `rho.py`, and `502526820951295639 / 10^18` is certified to be an upper
bound on `-ln(0.605)`, so the x-collision birthday probability at that cap is
`1 - exp(-N^2/r) >= 1 - exp(-0.605) = 0.395`.

The point-collision birthday model is listed as a cross-check and is **not**
what the claim rests on: it is the rate of the strict subset of collisions for
which the difference relation holds, while the implementation also recovers
the sum relation, so the rate of the implemented algorithm is the larger
x-collision rate.  A referee who insisted on the point-only interpretation
would read the claim as `0.222`, which is below the `0.39` floor; that is
stated here explicitly so that the interpretation of the claim is not
ambiguous.

## 4. Success probability: model and limits

The claim rests on the standard Pollard-rho collision-time heuristic, and is
disclosed as such.

* The x-coordinate birthday model is the rate of the implemented algorithm:
  the table is keyed by the x-coordinate, and an x-collision is either
  `X_1 == X_2` (difference relation) or `X_1 == -X_2` (sum relation).  Both
  relations are formed by `collision_candidates()`, each candidate is verified
  against the target, and the walk continues when neither verifies.  A
  point collision (`X_1 == X_2`) always satisfies the difference relation, so
  whenever a point collision occurs the trial succeeds; the x-collision rate
  is the larger of the two because it also counts the inverse pairs.
* The one case that does *not* yield a solution is the degenerate
  self-collision of a state with itself (`A_1 == A_2` and `B_1 == B_2`), where
  the difference relation is `0 == 0` and the sum relation produces a
  candidate that fails verification.  Such a pair is detected, produces no
  solution and the walk continues; it is a vanishing fraction of all
  x-collisions (it requires the walk to revisit an identical state), and it
  is disclosed here rather than hidden.  `collision_candidates()` filters the
  degenerate denominators (`B - B_p == 0` and `B + B_p == 0`), so no
  division by zero can occur.
* The independence assumption of the birthday model is exactly what makes the
  rho collision heuristic a heuristic.  It is standard, and it is what the
  classical `sqrt(pi r/2)` expectation rests on, but it is not proved.
* The mixer is a cheap 64-bit multiply-xor over the x-coordinate and the walk
  salt, not a cryptographic hash. Disclosed as a deviation; a stronger mixer
  does not change the asymptotic collision rate but is not modelled here.
* The toy-scale check of the cap is empirical and consistent with the model:
  with the scaled cap `N_toy = ceil(sqrt(q * 502526820951295639 / 10^18))` the
  measured fraction of toy trials that detect a collision inside the cap is
  compared in `development-evidence.json` against both the x-collision
  birthday model `1 - exp(-N_toy^2/q)` (the governing model) and the
  point-collision model `1 - exp(-N_toy^2/(2q))`.  The toy groups detect
  x-coordinate collisions (they use a two-to-one encoding), so they validate
  the *detection* model that the claim now rests on.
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
| **peak total** | `192N` bytes + O(1 MiB) = `2^135.089` bytes |

The table is allocated once, statically, with a load factor of 0.5, so there
is no rehash and no growth-phase 3x peak. The slot index needs 128 bits, so
the addressing is multi-word and is charged in the per-step table item. The
incumbent baseline claims `2^136.000001` bytes, so this candidate uses less
peak storage as well as less work.

## 6. Failure paths (all accounted for)

1. **No collision within the cap.** The walk ends at `N` steps and reports
   failure; charged in full. Probability `1 - 0.395 = 0.605` under the
   claimed model.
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
| `rho.py` | reference implementation: field arithmetic, Jacobian scalar multiplication, batched affine addition, the walk, dual-relation recovery, exact cost ledger with the certified rational cap rule |
| `experiment.py` | declared experiment (seed 20261226, trials 64): full-width checks incl. negation collisions, toy walks with a two-to-one encoding and the scaled-cap success fraction, ledger reproduction |
| `development-evidence.json` | output of the declared initial run |
| `machine.md` | instruction-level ledger, memory model, break-even analysis |
| `arithmetic.c` | standalone C reference for the batched incomplete affine addition and the Montgomery batch inversion, with self-tests |
| `target-profile.json` | copy of the track's target profile |
| `submission-note.md` | public note |
