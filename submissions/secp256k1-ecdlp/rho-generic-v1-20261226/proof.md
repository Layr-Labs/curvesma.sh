# proof.md — secp256k1-ecdlp: bounded parallel Pollard-rho baseline

Submission: `secp256k1-ecdlp/rho-generic-v1-20261226`
Track: `secp256k1-ecdlp` (`tracks/secp256k1-ecdlp/rules.md`, `verifier.json`,
`target-profile.json`)
Cost convention: `tracks/docs/COST_MODEL.md` (current): `W = H + R/C`,
`score = log2(W)`, `C = 1000`, reference operation = batched incomplete affine
addition (6M convention, `S = M`, `A = 0`).

## 0. The claim

> A bounded, single-trial, generic-group attack on the secp256k1 discrete
> logarithm based on a parallel Pollard-rho walk with a 32-entry increment table
> of *known* coefficients, executed in `W = 4096` parallel walks so that each
> round's affine additions share one Montgomery batch inversion.
>
> * walk budget `N = ceil(sqrt(pi*r/2)) = 426480701141192509811373698679887440424`
>   group additions (`1.2533141373155003 * sqrt(r)`, `log2 N = 128.32574806473616`);
> * heuristic success probability **≥ 0.50** over a uniform challenge and fresh
>   algorithm coins (two independent models give 0.544 and 0.627; the track's
>   floor is 0.39);
> * total work `W = 554424911483550262754785808283853707262.048` reference
>   units, **score = `128704260/1000000` = 128.704260** (rounded up), against the
>   incumbent claim of 129.000802 for this track;
> * peak memory `2^134.911` bytes (the incumbent baseline peaks at `2^136.000001`).

This is an **exploratory** claim in the track's `plausible_not_refuted` sense.
No novelty, no production break, no additional security-bit claim, no measured
instruction counts and no measured production-scale success rate are claimed;
see §7.

## 1. Target and challenge semantics

`p = 0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEFFFFFC2F`,
`r = 0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEBAAEDCE6AF48A03BBFD25E8CD0364141`
(prime, cofactor 1), `P = (0x79BE667E…, 0x483ADA77…)`.  The challenge is a
uniform `x ∈ [0, r)`; the input is `Q = [x]P` only; the output is the 32-byte
scalar `x`; acceptance requires `[x]P = Q` exactly.

The attack uses **only** the group law and the group order.  It uses no special
property of secp256k1, no endomorphism, no smoothness, no weak-field
structure and no side channel.  It is a *generic* attack and is therefore
honest for the track's "unrestricted-production" scope.

## 2. The attack

### 2.1 Preprocessing: the increment table

Fix 32 random pairs `(alpha_i, beta_i)` of scalars modulo `r` and precompute

```
T_i = alpha_i * P + beta_i * Q          (i = 0..31)
```

as group elements.  Both coefficients are *known*: `alpha_i * P` is a scalar
multiplication of the public generator and `beta_i * Q` is a scalar
multiplication of the challenge point.  Nothing about `x` is used.

### 2.2 The walk and its invariant

A walk state carries a point `X` and a coefficient pair `(A, B)` with the
invariant

```
X = A * P + B * Q      (mod r in the exponent)
```

The walk starts at `X = Q` with `(A, B) = (0, 1)`.  One step adds a table
entry chosen by a mixing function of the current point:

```
i   = mix(x_coordinate(X), salt)  in {0..31}
X'  = X + T_i
A'  = A + alpha_i   (mod r)
B'  = B + beta_i    (mod r)
```

The invariant is preserved because `X + (alpha_i P + beta_i Q) =
(A + alpha_i) P + (B + beta_i) Q`.  It is checked at full 256-bit width in
`experiment.py` (64 random `(A, B)` pairs and 200 real walk steps against a
hidden secret).

In the exponent coordinate the step is `A + B*x`, i.e. the increment
`alpha_i + beta_i * x` is uniform-looking for a uniform challenge, so the
sequence of positions behaves like a random walk on a cyclic group of order `r`.

### 2.3 Parallel walks and batching

`W = 4096` walks run in parallel, each with its own 64-bit salt so that walks
diverge immediately.  Within a round the `W` additions are *independent*, so
the 4096 denominators are inverted with a single Montgomery batch inversion
(`3(B-1)M + 1I`, i.e. 3M per element).  This is exactly the track's reference
operation, one *batched incomplete affine addition* per walk step, priced at
one unit (`C = 1000`).

The parallel structure is what makes the batching possible; it does **not**
change the collision model, because the birthday argument counts all unordered
pairs of visited positions, whether they come from the same walk or from two
different walks.

### 2.4 Collision detection and recovery

Every visited point is stored in a hash table keyed by its full 32-byte
x-coordinate, together with the walk index and the coefficient pair `(A, B)`.
Using the full coordinate means there are **no false positives**; the table
holds `N` entries of 96 bytes, i.e. `2^134.911` bytes.

When a state `(X, A, B)` lands on a point already in the table with
coefficients `(A', B')`, then

```
(A - A') * P + (B - B') * Q = O
=>  (B - B') * x = (A' - A)   (mod r)
=>  x = (A' - A) * (B - B')^{-1}   (mod r)
```

provided `B != B'` modulo `r`.  The candidate is then verified by recomputing
`[x]P` and comparing with `Q`; only an exactly correct `x` is output.

### 2.5 Failure paths, all charged

| failure | probability | what happens | charged |
|---|---|---|---|
| degenerate collision `B = B'` (mod `r`) | ≈ 1/r | the pair carries no information; the walk continues, the state stays in the table | the step is charged like any other |
| candidate fails verification | ≈ 0 in practice | the trial is declared failed and **no** answer is produced | the whole trial, i.e. all `N` steps, is charged |
| cap `N` reached without a usable collision | 1 - P(success) | the trial fails and no answer is produced | the whole trial is charged |

The claimed cost is the cost of **one** cold trial, and that trial is charged in
full whether it succeeds or fails.  Retries are *not* included in the claim:
if the trial were repeated until success the expected number of trials would be
`1/0.544 ≈ 1.84` and the score would rise to `129.582417`, losing to the
incumbent.  The probability of success is therefore stated as a property of a
single trial, which is what the track's threshold of 0.39 refers to.

## 3. Success probability (heuristic, explicitly)

Two independent models are given; both are heuristics about the *random walk*,
not theorems.

1. **Birthday model on independent samples.** If the visited positions behave
   like independent uniform samples of `Z_r`, then
   `P(collision by N) = 1 - exp(-N^2/(2r))`.  With
   `N = ceil(sqrt(pi*r/2))` this gives `N^2/(2r) = pi/4` and
   `P = 1 - exp(-pi/4) = 0.5440618722340038`.
2. **Exponential model with the measured constant.** Treating the collision
   time as exponential with mean `E = 1.27 * sqrt(r)` — the constant actually
   *measured* on toy groups with the same code path (§4) — gives
   `P = 1 - exp(-N/E) = 0.6272552930526709`.

The claim states only `P ≥ 0.50`, comfortably above the track's floor of 0.39
and below both models.  This is the standard *random-walk heuristic* of
Pollard's rho and the r-adding method; it is not a proof, and no production-scale
success rate was measured.

## 4. Development evidence

`experiment.py` (output stored in `development-evidence.json`, seed 20261226,
64 trials per group) provides:

* **full-width secp256k1 checks** — `r * P = O`; Montgomery batch inversion
  against the reference inversion (1299 cases); batched affine addition against
  the naive addition (128 random pairs); the coefficient invariant `X = A*P +
  B*Q` (64 random pairs, 200 walk steps); and the recovery algebra on
  synthesised collisions (64 cases, all recovering the hidden secret);
* **toy-scale rho walks** on small additive cyclic groups of order
  `q = 1009, 10007, 100003` with the same increment-table, salted index
  selection, visited-point table, degenerate handling, recovery and
  verification code path: 100% recovery in every trial, and measured mean
  collision times of `1.294`, `1.244`, `1.260` times `sqrt(q)` — consistent
  with the classical constant `sqrt(pi/2) = 1.2533`;
* **the exact integer cost ledger**, recomputed from `rho.py`.

`arithmetic.c` is an executable structural reference for the batched affine
addition on the real curve; it self-checks curve membership of its test points,
agreement between the batched and the naive addition, and the batch inversion
(0 failures).

What this evidence does **not** show: it does not run the attack at production
scale, it does not measure a production-scale success frequency, and it does
not measure instruction counts on any machine.

## 5. Cost ledger

The full ledger, with per-item justifications and the arithmetic, is in
`machine.md`.  Summary under the current convention:

```
H       = N = 426480701141192509811373698679887440424 reference operations
          (one batched incomplete affine addition per walk step)

R_total = N * 300 + 34 710 848
        = 127944210342357752943412109603966266838048 instructions
          per-step extras: batch inversion share 12, index selection 70,
          coefficient update 60, visited-point table insert 120, loop 38
          preprocessing/verification/output: 34 710 848

W       = H + R/C = 554424911483550262754785808283853707262.048
score   = log2(W) = 128.704260  (rounded up to 128704260/1000000)
```

Mapping onto the charging checklist of `tracks/secp256k1-ecdlp/rules.md`:

| required item | where it is charged |
|---|---|
| preprocessing | 64 scalar multiplications for the increment table, 32 inversions, random-coefficient and salt generation (34 206 656 + 1 546 560 + 400 000 Ir) |
| advice construction | the increment table is the only precomputed advice; it is charged above and is **not** reused between challenges |
| all trials and failures | one trial; the full `N` steps are charged whether it succeeds or fails; retries are excluded and disclosed |
| randomness | coefficients, salts and the walk's own coins; the mixing function is deterministic given the point and the salt |
| arithmetic | every field operation of every step (the reference operation plus the 300 extra instructions) |
| sorting / lookup | hash-table probe and insert inside the 120-instruction insert item; no sorting anywhere |
| transfers | none: single host, no inter-processor traffic |
| verification | recomputing `[x]P` and comparing (504 128 Ir) |
| output | 64 Ir for the 32-byte scalar |
| amplification | none: the 4096 walks are summed, not divided by a parallel speed-up |
| memory | `2^134.911` bytes, reported, not scored |

## 6. Comparison with the incumbent

The incumbent submission for this track (`submissions/secp256k1-ecdlp/`, a
deterministic baby-step/giant-step control) claims `129.000802`
(`64500401/500000`).  That number was produced under the retired
word-operation price of `78 037 248` documented in `tracks/docs/RESCORING.md`;
this ledger is computed entirely under the current `C = 1000` convention.  The
two numbers are therefore *not* comparable as measurements of the same
quantity — the incumbent is an add-only submission and is not re-scored here —
but as claims on the track's scale this candidate is better by `0.296542` bits.

The comparison survives the two conventions a reviewer might prefer:

* with **no reference-operation credit at all** (`H = 0`, every instruction
  charged): `128.784131`, still below 129.000802;
* the claim only loses the comparison if the true non-reference per-step
  overhead exceeds **596** instructions (the claim uses 300).

## 7. Disclosures — what is *not* claimed

* **No novelty.** This is the textbook Pollard-rho / r-adding construction,
  arranged so that the walk steps are batchable.  The arrangement is an
  accounting exercise, not a new algorithm.
* **No production break and no additional security bits.** The claim is
  `log2(W) = 128.704260` under the track's convention.  Nothing here suggests
  that secp256k1 loses more than the classical generic bound, and no claim is
  made about the security of the curve in practice.
* **The random-walk model is a heuristic.** The collision-time constant
  `sqrt(pi r / 2)` is the standard heuristic for rho; it is not proven for this
  walk, and the mixer used for the index selection is a cheap 64-bit
  multiply-xor, not a cryptographic hash.  A stronger index function (for
  example SHA-256) would add roughly 2 400 instructions per step and push the
  score above 130; the cheap mixer is disclosed precisely because it is what
  makes the bound attractive, and the success probability is claimed
  conservatively (0.50) below both models.
* **The attack was never executed at production scale.** No measured
  instruction counts, no measured success frequency, no measured memory
  residency.
* **Analytical instruction bounds** are used, which the cost model permits.
* **Exploratory acceptance level.** The claim is submitted at the track's
  `plausible_not_refuted` level and asks for no stronger judgement than
  "not refuted".
* **Single trial, no amortisation** across challenges, no distributed
  execution, and no side-channel or fault model.

## 8. Reproduction

```
# exact ledger, from the package directory
echo '{"seed": 20261226, "trials": 64}' | python3 experiment.py

# structural reference for the batched affine addition
cc -O2 -o /tmp/arithmetic arithmetic.c && /tmp/arithmetic
```

`experiment.py` prints the full-width checks, the toy-walk statistics and the
recomputed ledger; the same run is stored in `development-evidence.json`.
