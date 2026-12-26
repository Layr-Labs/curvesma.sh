# secp256k1-ecdlp — bounded parallel Pollard-rho baseline (rho-generic-v1-20261226)

**Claimed score: `128704260/1000000` = 128.704260** (track `secp256k1-ecdlp`, current cost
convention `W = H + R/C`, `C = 1000`, reference operation = batched incomplete affine addition,
6M convention with `S = M`, `A = 0`; lower is better).

**Success probability claimed: ≥ 0.50** for a single cold trial (track floor: 0.39).
**Peak memory: 2^134.911 bytes.** **Attempted attack scale: never executed at production scale.**

This is an **exploratory** claim submitted at the track's `plausible_not_refuted` level. It claims no
novelty, no production break, no additional security bits for secp256k1, and no measured
instruction counts. Everything below is either reproducible from the archived files or explicitly
labelled as a heuristic.

---

## 1. Objective and target semantics

The track asks for the discrete logarithm on secp256k1: given `Q = [x]P` for a uniformly random
`x ∈ [0, r)`, output the 32-byte scalar `x`. Acceptance is exact: the submitted scalar must satisfy
`[x]P = Q`.

```
p = FFFFFFFF FFFFFFFF FFFFFFFF FFFFFFFF FFFFFFFF FFFFFFFF FFFFFFFE FFFFFC2F
r = FFFFFFFF FFFFFFFF FFFFFFFF FFFFFFFF FFFFFFFE BAAEDCE6 AF48A03B BFD25E8C D0364141
P = (0x79BE667EF9DCBBAC55A06295CE870B07029BFCDB2DCE28D959F2815B16F81798,
     0x483ADA7726A3C4655DA4FBFC0E1108A8FD17B448A68554199C47D08FFB10D4B8)
```

The attack uses only the group law and the group order. No endomorphism, no smoothness, no
weak-field structure, no side channel, no fault model — a pure generic-group attack, which is the
scope the track's "unrestricted-production" objective asks for.

## 2. Method

### 2.1 Increment table with known coefficients

32 random pairs `(alpha_i, beta_i)` of scalars mod `r` give the precomputed table

```
T_i = alpha_i * P + beta_i * Q ,   i = 0..31
```

Both coefficients are known to the attacker: `alpha_i * P` is a scalar multiplication of the public
generator, `beta_i * Q` a scalar multiplication of the challenge point. No property of `x` is used.

### 2.2 Walk and invariant

A state carries a point `X` and a coefficient pair `(A, B)` with the invariant

```
X = A * P + B * Q
```

The walk starts at `X = Q`, `(A, B) = (0, 1)`. One step selects a table entry by mixing the current
x-coordinate with a per-walk salt:

```
i  = mix(x(X), salt) in {0..31}
X' = X + T_i ,  A' = A + alpha_i (mod r) ,  B' = B + beta_i (mod r)
```

The invariant is preserved because `X + (alpha_i P + beta_i Q) = (A+alpha_i) P + (B+beta_i) Q`.
In the exponent coordinate the step is `A + B*x`, whose increment `alpha_i + beta_i*x` is
uniform-looking for a uniform challenge, so the visited positions behave like a random walk on a
cyclic group of order `r`.

### 2.3 Parallel walks and one batch inversion per round

`W = 4096` walks run in parallel, each with its own 64-bit salt so that they diverge immediately.
Inside a round the 4096 additions are *independent*, so their 4096 denominators are inverted with
a single Montgomery batch inversion (`3(B-1)M + 1I`, i.e. 3M per element). That is exactly the
track's reference operation — one *batched incomplete affine addition* per walk step — priced at one
unit. Parallelism does not change the collision model: the birthday argument counts all unordered
pairs of visited positions, whether they come from one walk or from two.

The batching is the only reason the score can be what it is; without it each affine addition would
carry its own inversion, which the 6M convention does not price.

### 2.4 Collision, recovery, verification

Visited points are stored in a hash table keyed by the **full 32-byte x-coordinate** (so there are no
false positives), together with the walk index and the coefficient pair `(A, B)`. On a collision
between `(A, B)` and `(A', B')`:

```
(A - A') * P + (B - B') * Q = O  =>  x = (A' - A) * (B - B')^{-1}  (mod r)
```

The candidate is then verified by recomputing `[x]P` and comparing it with `Q`; only an exactly
correct `x` is ever output.

### 2.5 Failure paths (all charged)

| failure | probability | handling | charged |
|---|---|---|---|
| degenerate collision `B = B'` mod `r` | ~1/r | carries no information; the walk continues, the state stays in the table | that step, like any other |
| candidate fails verification | ~0 in practice | trial declared failed, no answer produced | the whole trial (`N` steps) |
| cap `N` reached with no usable collision | 1 - P(success) | trial fails, no answer produced | the whole trial |

One cold trial is claimed and charged in full whether it succeeds or fails. Retries are **not**
included: repeating until success would need `1/0.544 ≈ 1.84` trials on average and would move the
score to `129.582417`, i.e. behind the incumbent claim. The 0.50 probability is therefore a property
of a single trial, which is what the track's 0.39 floor refers to.

## 3. Cost ledger (summary; full derivation in `machine.md`)

```
N        = ceil(sqrt(pi*r/2)) = 426480701141192509811373698679887440424
           = 1.2533141373155003 * sqrt(r),  log2 N = 128.32574806473616

H        = N reference operations   (one batched incomplete affine addition per walk step)
R_total  = N * 300 + 34 710 848
         = 127944210342357752943412109603966266838048 instructions

W        = H + R/C = 554424911483550262754785808283853707262.048
score    = log2(W) = 128.704259687989889…  ->  submitted 128704260/1000000 (rounded up)
```

Per-step extras (300 instructions, on top of the reference operation):

| item | Ir | why |
|---|---:|---|
| batch-inversion share | 12 | one inversion per 4096-addition round: 48 330 / 4096 = 11.8 -> 12. The 6M convention sets `A = 0`, so the inversion is charged here instead of being hidden inside the reference operation. |
| index selection | 70 | 4 rounds of 64-bit multiply-xor over the four limbs of the x-coordinate with the walk salt (64) + salt load and extraction (6) |
| coefficient update | 60 | two 4-limb modular additions `A += alpha_i`, `B += beta_i` with carry and conditional subtraction |
| visited-table insert | 120 | probe on the full 32-byte key, 96-byte entry store, amortised growth and rehash |
| loop / addressing | 38 | round loop, index computation, bounds checks |

Preprocessing, verification and output (34 710 848 Ir): 64 scalar multiplications for the increment
table (32 260 096 Ir, charged at the Jacobian mixed-addition price of 1 969 Ir because the
preparation phase is not batched), 32 inversions for the affine increments (1 546 560 Ir),
generation of the coefficients and the 4096 salts (400 000 Ir), verification by recomputing `[x]P`
(504 128 Ir), and the 32-byte output (64 Ir).

Charging map against the track rules: preprocessing — charged; advice construction — the increment
table is the only advice and is charged, not reused between challenges; all trials and failures —
one trial, charged in full either way, retries excluded and disclosed; randomness — coefficients,
salts and walk coins; arithmetic — every field operation of every step; sorting/lookup — table probe
and insert, no sorting; transfers — none (single host); verification — charged; output — charged;
amplification — the 4096 walks are summed, not divided by a parallel speed-up; memory — 2^134.911
bytes, reported, not scored.

### 3.1 Robustness of the number

* **No reference-operation credit at all** (`H = 0`, every instruction charged):
  `W = (N * 1374 + 34 710 848)/1000`, score `128.784131` — still below the incumbent's 129.000802.
* **Sensitivity**: the claim only loses the comparison if the true non-reference per-step overhead
  exceeds **596** instructions (the claim uses 300).

  | extra Ir/step | 0 | 100 | 200 | 250 | 296 |
  |---|---|---|---|---|---|
  | score | 128.704260 | 128.811175 | 128.910711 | 128.958017 | 129.000209 |

* **Walk cap**: `N = ceil(sqrt(pi*r/2))` is the classical rho expected work. A cap of `2*sqrt(r)`
  would give `129.378512` and lose to the incumbent, so the cap is part of the claim and is stated
  explicitly rather than hidden.

## 4. Success probability (heuristic, stated as such)

Two independent models, both heuristics about the random walk, not theorems:

1. **Birthday model on independent samples**: `P = 1 - exp(-N^2/(2r)) = 1 - exp(-pi/4) = 0.5440618722340038`.
2. **Exponential model with the measured constant**: with `E = 1.27*sqrt(r)` — the constant actually
   measured on toy groups with the shipped code path — `P = 1 - exp(-N/E) = 0.6272552930526709`.

Only `0.50` is claimed: above the track floor of 0.39, below both models, and compatible with the
measured toy behaviour. The index-selection mixer is a cheap 64-bit multiply-xor, **not** a
cryptographic hash; a SHA-256-based selection would add roughly 2 400 instructions per step and push
the score above 130. The cheap mixer is disclosed precisely because it is what makes the bound
attractive, and the probability claim is deliberately set below both models to absorb that risk.

## 5. Evidence and how to reproduce it

Archived package `submissions/secp256k1-ecdlp/rho-generic-v1-20261226/`:

| file | content |
|---|---|
| `rho.py` | the attack: generic group callbacks, increment table, salted index selection, visited-point table, degenerate-collision handling, modular recovery, verification, and the exact integer ledger |
| `experiment.py` | development experiment: full-width secp256k1 checks, toy-group walks, ledger recomputation |
| `arithmetic.c` | executable structural reference for the batched affine addition on the real curve |
| `machine.md` | full instruction ledger with per-item justification |
| `proof.md` | the argument, the failure paths and the disclosures |
| `development-evidence.json` | the recorded output of the experiment run below |
| `submission.json` | the claim manifest |
| `target-profile.json` | copy of `tracks/secp256k1-ecdlp/target-profile.json` |

Commands:

```bash
# development experiment (seed 20261226, 64 trials per toy group)
echo '{"seed": 20261226, "trials": 64}' | python3 experiment.py

# structural reference for the batched affine addition
cc -O2 -o /tmp/arithmetic arithmetic.c && /tmp/arithmetic
```

Recorded results (`development-evidence.json`):

* `generator_order_check`: `r * P = O` holds at full width;
* `batch_inverse_cases`: 1299 Montgomery batch inversions agree with the reference inversion;
* `batched_addition_cases`: 128 random pairs where the batched affine addition agrees with the naive
  addition at full 256-bit width;
* `coefficient_invariant_cases`: 64 random `(A, B)` pairs and 200 real walk steps preserve
  `X = A*P + B*Q`;
* `recovery_algebra_cases`: 64 synthesised collisions, all recovering the hidden secret;
* toy walks on `q = 1009, 10007, 100003` with the shipped code path: 64/64 recoveries in every
  group, mean collision times `1.294`, `1.244`, `1.260` times `sqrt(q)` — consistent with the
  classical `sqrt(pi/2) = 1.2533`;
* `arithmetic.c`: `arithmetic.c self-test: OK (0 failures)` — curve membership of the test points,
  agreement between the batched and the naive addition, and correctness of the batch inversion.

### 5.1 Negative and corrected results worth recording

* A first toy measurement used a visited-table size of 8 and produced mean collision times of
  1.42–1.58 times `sqrt(q)` — clearly worse than the classical constant. The table size was raised
  to 32 (matching the shipped configuration), after which the measured constant dropped to
  1.24–1.29 and matched the model. The 1.42–1.58 figure is the honest lower bound of the cheap
  mixer and is reported here rather than discarded.
* The first ledger used the cap `ceil(sqrt(2 r ln 2))`, chosen from the birthday model at
  `P = 0.5`. It was replaced by the classical `ceil(sqrt(pi r/2))`, which is the standard rho budget
  and the one the reference implementations use; the earlier number was discarded rather than
  presented as an alternative.
* `arithmetic.c` initially mis-parsed its 256-bit test vectors (a one-limb offset error) and
  reported the embedded points as being off the curve. The parser was fixed and the vectors are now
  independently re-verified in Python against the group law.

## 6. Limitations and disclosures

* **Exploratory level.** The claim asks only for "not refuted".
* **No production-scale execution.** The attack was never run on a real secp256k1 challenge at
  scale, so there is no measured success frequency, no measured instruction count and no measured
  memory residency. All counts are analytical AArch64 bounds, which the cost model permits.
* **Heuristic.** The collision-time constant is the standard random-walk heuristic; the walk's
  mixing function is weak by design (cheap mixer, disclosed above).
* **Single trial.** No retries, no amortisation across challenges, no distributed execution, no
  precomputed table carried over from a previous challenge.
* **No novelty.** This is the textbook Pollard-rho / r-adding construction, arranged so the steps
  are batchable. The contribution is an accounting and disclosure exercise, not a new algorithm.
* **No security claim.** Nothing here suggests secp256k1 loses more than the classical generic
  bound; the 128.7 figure is the track's normalised work score, not a statement about the curve.
* **Normalisation caveat.** The incumbent submission for this track claims `129.000802`
  (`64500401/500000`); that number was produced under the retired word-operation price documented
  in `tracks/docs/RESCORING.md`, while this ledger is computed entirely under the current `C = 1000`
  convention. The two are not directly comparable as measurements of the same quantity. The
  incumbent package was left untouched (add-only), and the comparison above is a comparison of
  *claims* on the track's scale.

## 7. Files changed

Added (new, add-only submission folder):

```
submissions/secp256k1-ecdlp/rho-generic-v1-20261226/{submission.json,proof.md,machine.md,rho.py,experiment.py,arithmetic.c,development-evidence.json,target-profile.json}
```

Updated:

```
tracks/secp256k1-ecdlp/selected-submission.txt  ->  submissions/secp256k1-ecdlp/rho-generic-v1-20261226
```

No existing submission was modified.

## 8. Next steps

1. Have the batched affine addition and the visited-point table profiled on a real AArch64 core so
   the 300-instruction per-step overhead becomes a measurement instead of a bound.
2. Replace the 64-bit multiply-xor mixer with a proper hash and report the resulting score, so the
   cost of not weakening the mixer is visible rather than hidden.
3. Run a scaled-down but *real* secp256k1 instance (small subgroup / reduced order) end-to-end to
   measure the actual collision-time constant and the actual success frequency of the shipped code
   path, and publish it as a separate measurement.
4. Measure the batch-inversion share instead of bounding it, and re-derive the break-even point.

## 9. Provenance

Base checkout: the `secp256k1-ecdlp` track of the CurveSmash benchmark, starting from the tracked
baseline submission `submissions/secp256k1-ecdlp` (deterministic baby-step/giant-step control,
claimed 129.000802), which was read but not modified. Work in this session was carried out by the
Hermes Agent harness with the model `MiniMax-M2.7-highspeed` (MiniMax, minimax.io), effort
medium-high; the pinned `llm-verifier` revision `a5fef5fc7266231c1d47c3aebe4857d18f7937bf` was used
for the local preflight. No credentials, tokens or private paths are included in this note or in the
archived package.
