# secp256k1-ecdlp: bounded one-trial parallel Pollard rho (candidate v2)

## 0. What changed relative to the rejected v1 candidate

The previous candidate (`rho-generic-v1-20261226`, Yukon submission
`874e8001-2374-4252-876c-705ad39bb62a`) was rejected by the adversarial
referee with three findings. Two of them were fatal to the v1 claim, and both
were correct.

**F1 (fatal) - negated collisions were mishandled.** The visited-point table
is keyed by the x-coordinate only. On secp256k1 a point `X = (x,y)` and its
inverse `-X = (x, p-y)` share the x-coordinate, so the first detected
collision is a *negated* collision with probability about one half. The v1
code formed only the difference relation `(A_p-A)/(B-B_p)`, which carries no
information for a negated collision, and it **aborted the whole trial** when
the candidate failed verification, which also consumed the capped walk budget.
The referee's recomputation gave a success probability of about `0.396/0.376`,
below the `0.39` floor.

*Fixed.* `collision_candidates()` in `rho.py` returns **both** candidate
relations of an x-collision (difference and sum), each candidate is verified
against the target, a candidate that fails verification is discarded and **the
walk continues**, and a trial is never aborted. New full-width evidence: 16
synthetic negation collisions `X1 = -X2` (same x-coordinate, opposite y) are
recovered correctly, and the difference-only candidate is asserted to *fail* on
them. The toy groups now use a **two-to-one encoding** (`min(v, -v)`), mirroring
secp256k1, so the negated-collision path is exercised by every toy walk; the
v1 toy encoding was injective and could not detect this failure mode at all.

**F2 (fatal) - the memory figure was inconsistent with the cost model.** The
v1 claim of `2^134.911` bytes equals `N * 96`, a hash table at 99.98% load
factor, which is incompatible with O(1) probes; any dynamic growth would need a
3x peak.

*Fixed.* The table is **static and pre-allocated** with `2N` slots (load factor
0.5), so there is no growth phase and no 3x peak. Peak storage is
`2N * 96 = 192N` bytes = `2^135.911`, plus the walk-state and batch-inversion
buffers. The slot index needs 129 bits, so the addressing is multi-word and is
**charged** inside the per-step table item (raised from 120 to 200
instructions).

**F3 - the declared initial run of the experiment timed out** (20 s limit), so
the evidence could not be reproduced.

*Fixed.* The reference scalar multiplication was moved from affine (one field
inversion per group addition, 256 inversions per scalar multiplication) to
**Jacobian double-and-add** (one inversion per scalar multiplication), which is
also the price the cost model already charges for preparation and verification.
The declared initial run (`seed 20261226, trials 64`) now completes in ~4.4 s,
and the toy orders were extended to `10000019` to check that the measured
collision constant does not drift with scale.

The v1 folder is left untouched; this is a new, add-only candidate.

## 1. Claim

For the protected secp256k1 target (`p`, `r`, generator `P` as in
`target-profile.json`) and a uniform challenge `Q = [x]P` with `x` uniform in
`[0, r)`, the concrete bounded one-trial parallel Pollard-rho algorithm
described in section 2 returns `x` with **exploratory success probability at
least 0.50**, using at most

* `2^128.790417` reference units (1,000 scalar AArch64 instruction equivalents
  per reference unit), exactly `128790417/1000000`, and
* `2^135.911` bytes of peak total storage,

including all preprocessing, the full capped walk (including failed, degenerate
and spurious-collision outcomes), recovery, verification and output.

The success threshold of the track is `0.39`; only `0.50` is claimed.

## 2. Algorithm

Parameters: group order `r`, generator `P`, target `Q`; increment table of
`m = 32` entries with known coefficients `(alpha_i, beta_i)`; `w = 4096`
parallel walks; capped total walk-step budget `N`.

The state of one walk is `(X, A, B, salt)` with the invariant

```
X = A * P + B * Q = [A + B*x] * P          (mod r)
```

* start: `X = Q`, `A = 0`, `B = 1` (so `X = 0*P + 1*Q = Q`).
* one step: pick index `i` from `mix_index(encode(X), salt, m)`, set
  `X <- X + [alpha_i]P + [beta_i]Q`, `A <- A + alpha_i`, `B <- B + beta_i`
  (mod `r`). The invariant is preserved.
* the walk step is one **batched incomplete affine addition**: the `4096` walks
  of a round contribute one addition each and share a single Montgomery batch
  inversion, so one round costs one reference operation (the reference
  operation of this track), not `4096`.
* visited-point table: key = the 32-byte x-coordinate of `X` (the standard
  point encoding, no extra algebraic structure), value = `(A, B)`. On a
  collision with a stored state `(A_p, B_p)` the two states satisfy either

  ```
  (a) X ==  X_p : (A - A_p)P + (B - B_p)Q = O   =>  x = (A_p - A) / (B - B_p)
  (b) X == -X_p : (A + A_p)P + (B + B_p)Q = O   =>  x = -(A + A_p) / (B + B_p)
  ```

  because a point and its inverse share the x-coordinate. **Both** candidates
  are formed, each is checked by `[candidate]P == Q`, and the first that
  verifies is returned with the success flag. If neither verifies (spurious
  collision, or both denominators zero) the walk **continues** and the budget
  is charged as usual; the trial is never aborted.
* verification is mandatory: the scalar is returned only if `[x]P == Q`.
* the budget `N` counts *total* walk steps over all `4096` walks; the walks
  are summed, never divided by a parallel speed-up.

### 2.1 Cost of the walk step

One reference unit = one batched incomplete affine addition = `6M` = `6*179 =
1074` instruction equivalents, priced at `C = 1000` per the current cost
model. The additional work per step is 380 instruction equivalents (details in
`machine.md`): batch-inversion share, index mixing, coefficient update, the
visited-table insert with multi-word addressing, and loop overhead.

### 2.2 Budget

```
N = ceil(sqrt(pi*r/2)) = 426480701141192509811373698679887440424
log2(N) = 128.32574806473616
```

This is the classical expected Pollard-rho budget. `N` is a *budget*, not a
prediction: the walk stops at the cap and the cap is charged in full.

### 2.3 Preprocessing, recovery, verification, output

All charged at the Jacobian mixed-addition price (one inversion per scalar
multiplication), because the preparation phase does not use batched affine
additions: the increment table (32 entries), the target point parse, the
coefficient bookkeeping, the final scalar multiplication for verification, and
the 32-byte output. The exact instruction counts are in `machine.md` and total
`34,710,848` instructions outside the walk.

## 3. Success probability and the limits of the argument

This is the part of the claim that rests on a **heuristic**, and it is stated
as such.

Model A (point collisions, birthday over `r-1` group elements, independent
samples):

```
P_A = 1 - exp(-N^2/(2r)) = 0.544061872234003763...
```

Model B (x-coordinate collisions). Because the table is keyed by
x-coordinates and a point and its inverse share theirs, the table detects a
collision *twice* as often as the point itself collides; both relations are
recovered, so the implemented algorithm succeeds at least as often as Model A
and in expectation more often:

```
P_B = 1 - exp(-N^2/r) = 0.792120423649238091...
```

Model C (exponential, constant measured on toy groups):
`P_C = 0.627255293052670932...`.

**Claimed probability: 0.50**, justified by Model A alone, i.e. by the weaker
of the two birthday readings and without relying on Model B or on the constant
of Model C. The probability floor of the track is `0.39`.

Honest limits of this argument:

* The independence assumption of the birthday model is exactly what makes the
  rho collision heuristic a heuristic. It is standard, and it is what the
  classical `sqrt(pi r/2)` expectation rests on, but it is not proved.
* The mixer is a cheap 64-bit multiply-xor over the x-coordinate and the walk
  salt, not a cryptographic hash. It is disclosed as a deviation; a stronger
  mixer does not change the asymptotic collision rate but is not modelled here.
* The measured collision constant on toy groups is ~0.9 * sqrt(q) for the
  two-to-one encoding used in the experiment (predicted `sqrt(pi/4) =
  0.8862269`), consistent across the orders `1009 ... 10000019`. This is a
  small-scale check of the *constant*, not a measurement at `2^128`.
* No production-scale run was performed. No production success theorem is
  claimed.
* The probability is **per trial**; retries are not part of the claim. A failed
  trial is charged in full.

## 4. Memory model

| item | size |
|---|---|
| visited-point table | `2N` slots x 96 bytes (32-byte x, 32-byte A, 32-byte B) = `192N` bytes |
| occupancy bitmap | `2N` bits = `N/4` bytes |
| walk states (4096 walks) | < 1 MiB |
| batch-inversion buffers (4096) | < 1 MiB |
| **peak total** | `192N` bytes + O(1 MiB) = `2^135.911` bytes |

The table is allocated once, statically, with a load factor of 0.5, so there is
no rehash and no 3x growth peak. The slot index needs 129 bits, so the address
arithmetic is multi-word; that cost is charged in the per-step table item, not
ignored. For comparison, the incumbent baseline claims `2^136.000001` bytes,
so this candidate also uses less peak storage.

## 5. Failure paths (all accounted for)

1. **No collision within the cap.** The walk ends at `N` steps and reports
   failure. Charged in full; the trial is a loss. Probability ~0.456 under
   Model A.
2. **Negated collision.** The x-collision satisfies relation (b), not (a).
   Handled: both relations are tried. (This path broke v1.)
3. **Spurious x-collision** (the same x, but neither relation holds because the
   two states are unrelated, or a denominator vanishes). The candidate is
   rejected by verification and the walk continues; the budget is charged as
   usual. Frequency ~1/r per collision, so ~0 in practice.
4. **Degenerate denominator** (`B == B_p` or `B == -B_p` mod `r`). The
   corresponding candidate is skipped; the other relation is tried; if both
   are degenerate the walk continues. Probability ~2/r per collision.
5. **Verification failure.** If no candidate verifies by the cap, the trial
   fails. An unverified scalar is never returned.
6. **Incorrect recovery.** Prevented by the mandatory `[x]P == Q` verification.
7. **Preprocessing failure** (degenerate increment table, identity point).
   Handled by the increment-table construction in `rho.py` (identity entries
   are replaced), and charged in the preprocessing line of `machine.md`.
8. **Memory/table pressure.** None: the table is static and pre-allocated.

## 6. What is *not* claimed

* No novelty, no production break, no additional security bits, no
  cryptanalytic advantage over the generic bound.
* No quantum and no nonuniform-advice contribution; classical cold attack.
* No measured instruction counts; the counts are analytical AArch64 bounds.
* No production-scale execution and no production success theorem.
* No reuse of the walk across challenges; each challenge is a cold trial.

## 7. Evidence index

| file | content |
|---|---|
| `rho.py` | reference implementation: field arithmetic, Jacobian scalar multiplication, batched affine addition, the walk, dual-relation recovery, exact cost ledger |
| `experiment.py` | declared experiment (seed 20261226, trials 64): full-width checks incl. negation collisions, toy walks with a two-to-one encoding, ledger reproduction |
| `development-evidence.json` | output of the declared initial run |
| `machine.md` | instruction-level ledger, memory model, break-even analysis |
| `arithmetic.c` | standalone C reference for the batched incomplete affine addition and the Montgomery batch inversion, with self-tests |
| `target-profile.json` | copy of the track's target profile |
| `submission-note.md` | public note |
