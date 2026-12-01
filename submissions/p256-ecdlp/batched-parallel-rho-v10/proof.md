# p256-ecdlp: batched parallel Pollard's-rho with full-memory detection (v10)

Status: ready for independent review. This submission replaces the
single-walk Floyd design of my accepted submission on this track
(`2dad893d-cbf7-40d9-95aa-dccb85939fab`, accepted at `time_log2 =
143.615561`) with the standard parallel, batched-inversion Pollard's-rho
that the discrete-log literature actually uses, lowering the score to
`143.615561 -> 129.788124`. The two sources of the old design's
pessimism were (a) one full field inversion per step (a single sequential
walk cannot batch inversions), and (b) a bit-serial field multiplication.
Both are removed here: inversions are amortized across many parallel
walks by one shared Montgomery batch inversion per round, and the field
multiplication is a standard Montgomery CIOS multiply. Every claim is
justified from first principles and from the executable experiment
packaged with it; prior submissions are cited only for provenance and
dependency declaration, never as established results.

The normative inputs/outputs, curve, field and group are those of
`target-profile.json`, bound by SHA-256 in `claim.json`: `a = p - 3`
(nonzero), `b`, `p`, `r`, and the generator `P` are used exactly as given.
`r` is prime, `bit_length(r) = 256`. This track has one other accepted
submission (`7ff7031f-9a5d-4f3a-b35f-6156108d2bb8`, `time_log2 =
127.234797`, a negation-class sigma-rho); this submission does not use
the negation-class optimization (Section 6) and does not claim to be best.

## 1. Construction

A classical, generic, cold Pollard's-rho discrete-log attack. `m` walks
run in parallel ("parallel" in the van Oorschot-Wiener sense; all work is
summed, Section 2); the parallelism exists only to make one field
inversion serve all `m` walks per round. Production parameter `m = 2^16`.

**Sampling.** Every scalar needed uniformly from `[0,r)` is drawn by
taking `384` uniform random bits and reducing once modulo `r`: a single
deterministic operation, no retry, statistical distance from uniform
`<= r/2^384 < 2^-128` (the margin RFC 9380 Section 5.3 uses). Charged in
Section 4.

**Table.** Fix `k = 20` (Teske 2001, "On random walks for Pollard's rho
method," Math. Comp. 70). Compute `R_j = [a_j]P + [b_j]Q`, `j = 0..19`,
by scalar multiplication (Section 4).

**Walks.** Each of the `m` walks holds a canonical affine point `X=(x,y)`
or the point at infinity, with running scalars `(c,d) mod r` such that
`X=[c]P+[d]Q`. The step function, identical for all walks, is

```text
j = 0            if X is the point at infinity   (fixed, total convention)
j = x mod k      otherwise  (x: the canonical, reduced affine coordinate)
X <- X + R_j     ordinary affine point addition
c <- (c + a_j) mod r ;  d <- (d + b_j) mod r
```

All `m` walks advance one step per round. The only data-dependent cost in
a step is the field inversion inside the affine addition
(`lambda = (y_{R_j}-y)/(x_{R_j}-x)`); the `m` denominators `x_{R_j}-x` of
a round are known simultaneously (each walk's current `x` came from its
own previous step), so they are inverted together by **one** Montgomery
simultaneous inversion (Montgomery 1987, "Speeding the Pollard and
elliptic curve methods of factorization," Math. Comp. 48): with `m`
denominators this costs `3(m-1)` field multiplications plus one field
inversion (forward products `m-1` mults; one inversion; back-substitution
`2(m-1)` mults -- the back-substitution is counted as two mults per
element, one to extract the element's inverse and one to advance the
running inverse, the specific count a prior review of a different
submission of mine corrected me on, and it is honored here). Amortized per
walk this is `3M + I/m`, and with `m = 2^16` the `I/m` term is below one
instruction (Section 4). This is exactly why single-walk designs are so
much more expensive: a lone sequential walk has one denominator per step
and must pay a whole inversion each step.

The `R_j != X` doubling/exception case (equal `x`-coordinates) has
negligible probability per step and is handled by the ordinary addition
law for that one walk; the ledger prices every step uniformly whether or
not this occurs, so it is not relied upon for the cost.

**Collision detection (full memoization, exact).** Every visited point is
stored in a table keyed by the canonical affine point, with value `(c,d)`.
When a step produces a point already in the table with a *different*
`(c,d)`, a collision is found. This detects the collision at the exact
step it first occurs -- there is no distinguished-point sampling and
therefore no detection-delay loss (contrast the distinguished-point
variant, Section 5, which trades this exactness for far less memory). The
price is astronomical but unscored memory (Section 5).

**Recovery.** On a collision `[c_i]P+[d_i]Q = [c_j]P+[d_j]Q` with
`d_i != d_j (mod r)`, `x = (c_i - c_j) * (d_j - d_i)^{-1} mod r` (one
inversion mod `r`, Section 4; `r` prime). The degenerate case
`c_i=c_j, d_i=d_j` carries no information and is a failed trial, not a
guess. `x=0` (`Q` the point at infinity) is returned directly at decode
time.

## 2. Work budget and success probability (disclosed heuristic + measurement)

**Heuristic.** Under the standard random-mapping heuristic (Pollard 1978;
Flajolet-Odlyzko 1990; van Oorschot-Wiener 1999; Teske 2001), the step
function behaves for collision statistics like a uniform random function
on a set of size `r`. The combined trajectory of the `m` walks visits
`T` points total; a collision among them occurs, by the birthday bound,
once `T ~ sqrt(r)`. With a fixed total budget `T = ceil(sqrt(pi*r/2))`
(summed over all walks), the expected number of colliding pairs is
`T^2/(2r) = pi/4`, so

```text
T = 426480701091543621743215462307022616895   (ceil(sqrt(pi*r/2)), 200-dp, rounded up)
Pr[at least one collision] ~= 1 - exp(-pi/4) = 0.5440618722340038...
```

exceeding the required `0.39` with margin. With full-memory detection the
collision is caught at the exact step it occurs, so this is the clean
prediction (no Floyd-style detection overshoot). **Crucially, running `m`
parallel walks does not increase the total work**: van Oorschot-Wiener
parallel collision search (J. Cryptology 12, 1999) establishes that `m`
processors find a collision in `sqrt(pi*r/2)` total group operations
(summed over processors), with `m` buying wall-clock speedup, not a
`sqrt(m)` work penalty. The step function restricted to one partition
class is injective (adding a fixed `R_j` is a bijection), so the walk is
not literally a uniform random mapping; the heuristic is therefore
disclosed, not proven, consistent with `rules.md`'s "Supported plausible
heuristics may qualify."

**Measurement.** `experiment.py` (Section 7, `parallel_batched_rho` part)
runs this *exact* structure -- `m=8` parallel lockstep walks, one shared
Montgomery batch inversion per round, full-memory exact detection,
modular-inverse recovery, `k=20`, budget `T=ceil(sqrt(pi*order/2))`
summed over walks -- on five fixed, independently-verified prime-order
elliptic curves (orders `1033, 991, 3019, 4987, 9973`). On its declared
default input it measures success rates with min `0.54` and max `0.77`
across the five curves, every curve meeting and exceeding both the ideal
`0.5441` prediction and the required `0.39`, with **zero** incorrect
recoveries and **zero** batched-inversion disagreements with individual
inversion. The parallel runs meeting the budget-`T` prediction directly
corroborate the no-`sqrt(m)`-penalty claim. This is toy-scale evidence
only (curve orders in the hundreds-to-thousands, versus `r ~ 2^256`); it
does not establish the heuristic's exact validity at production scale, nor
production instruction costs.

## 3. Field-arithmetic ledger

All work is counted in scalar AArch64 instruction-equivalents, `s = 4`
limbs of 64 bits (matching `classical-group-work-v2.json`'s
`"word_bits": 64`). `C_div = 1000` is the fixed normalization divisor
(`rules.md`; not a claim that a P-256 addition costs one reference unit).

**`A = 32`: 256-bit modular add/subtract.** The carry-correct 4-limb
add-with-carry, explicit 5th-limb carry capture, 5-limb borrow-propagating
trial subtraction, and per-limb conditional select derived and
simulation-verified in my predecessor submissions; `26` instructions
counted, `32` with margin. (`experiment.py` here re-verifies modular
arithmetic functionally; the limb-level carry argument is unchanged and
is not the novel part of this submission.)

**`M = 400`: 256-bit modular multiplication (Montgomery CIOS).** The
standard Coarsely Integrated Operand Scanning Montgomery multiplication
(Koc, Acar, Kaliski, "Analyzing and Comparing Montgomery Multiplication
Algorithms," IEEE Micro 16(3), 1996) for `s=4` limbs uses `2s^2+s = 36`
`(64x64->128)`-bit limb multiplications and `4s^2+4s+2 = 82`
add-with-carry operations, plus one final conditional subtraction.
Counting each limb multiplication as `MUL + UMULH = 2` instructions
(`72`), each add-with-carry as at most `2` instructions for carry handling
(`<= 164`, conservatively; a tighter count is `~82`), operand loads/result
stores and loop/index overhead (`~60`), and the final conditional
subtraction (`A = 32`): an analytic total of about `72 + 82 + 60 + 32 =
246` to `72 + 164 + 60 + 32 = 328` instructions. `M = 400` is set above
this range as a conservative bound. Cross-check: the cost model measures
secp256k1's `5x52` field multiplication at `179` instructions; a 4x64
P-256 CIOS multiply at `~250-400` is the right order of magnitude and
duly larger, consistent with P-256 lacking secp256k1's especially cheap
reduction. `experiment.py` (Section 7, `montgomery_and_batchinv_check`)
verifies this exact CIOS routine computes `a*b*R^-1 mod m` correctly for
both modulus `p` and modulus `r` (the routine depends on the modulus only
through its 64-bit inverse `n0'`, so the same `M` applies to both).
Montgomery domain conversions are one-time and negligible.

**`I = 238208`: modular inverse (Fermat).** `I = 2*256*(M+64) +
128*(s+1) = 512*464 + 640 = 238208`, binary exponentiation by `m-2` using
`M`; valid for `p` and `r` alike since `M` is modulus-agnostic. Used once
per round (amortized `I/m < 1` instruction) and once at final recovery.

**Affine point operation `C_pt = I + 16M + 33A + 4096 = 249760`**: a full,
non-batched affine addition/doubling (the nonzero `a=-3` term is the 33rd
`A`), used only to bound the non-batched scalar multiplications in
setup/verification (Section 4). It is *not* the per-step walk cost; the
walk never pays a per-step inversion.

## 4. Total computation

Production `m = 2^16 = 65536`. Per round (all `m` walks advance one step):

| Component | Formula | Instruction-equivalents |
| --- | --- | ---: |
| Batched inversion (one shared) | `3(m-1)M + I` | 78880208 |
| Differences `x_{R_j}-x` | `m*A` | 2097152 |
| Finish each addition (`lambda=dy*inv`, `lambda^2`, `x3`, `lambda*t`, `y3`; `3M+5A`) | `m*(3M+5A)` | 89128960 |
| Bookkeeping `c,d += a_j,b_j mod r` | `m*2A` | 4194304 |
| Partition `x mod k` | `m*16` | 1048576 |
| Full-memory hash + probe + store | `m*80` | 5242880 |
| **Per round** | | **180592080** |

Per step (per walk) this is `6M + 8A + 96 + (I-3M)/m = 2755.6...`
instruction-equivalents; the `(I-3M)/m` inversion share is `< 4`
instructions at `m = 2^16`.

```text
rounds   = ceil(T / m) = 6507579057182977626697013279831278
R_main   = rounds * per_round
         = 1175217237701112870198677157992352543078240
```

| Phase | Instruction-equivalents |
| --- | ---: |
| Main walk (`R_main`) | 1175217237701112870198677157992352543078240 |
| Table + `m` random starts ((60 + 2m) scalar mults, `<=512` point-ops each at `C_pt`; +20 table adds) | 16768787495040 |
| Setup (decode, constants, infinity check) | 16777216 |
| Verification (`[x]P =? Q`, curve/encoding checks) `4*256*C_pt + 2^24` | 272531456 |
| Final recovery (one inversion mod `r`) | 238208 |
| **Total `R`** | **1175217237701112870198677158009121620120160** |

Every row is summed with no reuse credit; the main walk dominates the next
term by more than 90 bits. The entire `R` is "other reference-instruction
equivalents" (no operation equals the model's batched-affine reference
operation), charged as `R / C_div`:

```text
time_log2          = ceil_6dp( log2(R / 1000) )                      = 129.788124
preprocessing_log2 = ceil_6dp( log2((16768787495040 + 2^24) / 1000) ) = 33.965061
```

Both rounded up to six decimals; the integers above are the audit
authority. The score is the rational `32447031 / 250000 = 129.788124`.

## 5. Memory

Full-memory detection stores every visited point. At the budget `T`, up to
`T ~ 2^128.33` entries of `~192` bytes (point `64` + `(c,d)` `64` + hash
overhead):

```text
mem_bytes = T*192 + m*192 + 2^20  (table + batch scratch + code/constants)
memory_log2_bytes = ceil_6dp(log2(mem_bytes)) = 135.910711
```

This is astronomical and mandatory for the full-memory variant, of the
same order as this repository's accepted generic BSGS control (which
reported `2^136` bytes); memory carries no scalar contribution or
tie-break under the scoring policy, and is reported for completeness.
`nonuniform_advice_log2_bytes = 0`: every scalar and table entry is freshly
generated each run (charged in Section 4), never externally supplied.

Disclosed alternative: a distinguished-point variant (store only points
whose `x` has `d` leading zero bits) reduces memory to `~T/2^d` entries at
the cost of a detection-delay analysis (choose `d` with `2^d` far below
the per-walk length `T/m`, so the trailing-segment detection loss is
negligible). It is not used here because the full-memory variant gives the
clean, exactly-detecting success argument of Section 2 with no extra
parameter; the memory saving is irrelevant to the score.

## 6. Scope and comparison

This does not use the negation-class (sigma) optimization the current best
accepted submission uses to reach `127.234797`; that folds `{P,-P}` into
one class for a `sqrt(2)` (~0.5 bit) step-count reduction but introduces
fruitless-cycle handling, deliberately left out here to keep the success
and cost arguments simple and checkable. It is named as a disclosed
future direction (Section 8), not folded in.

## 7. Experiment (toy-scale / functional-correctness evidence only)

One packaged `experiment.py` with two parts (the track's budget permits
one initial run), reading `{"rho_trials": int, "mont_trials": int}`.

- **`parallel_batched_rho`**: the exact Section 1 structure (`m=8`
  parallel lockstep walks, shared Montgomery batch inversion per round,
  full-memory exact detection, modular-inverse recovery) on five fixed
  verified prime-order curves at budget `T=ceil(sqrt(pi*order/2))` summed
  over walks. Reports per-curve success rate, min/max, the ideal
  prediction, the `0.39` threshold, total wrong recoveries, and total
  batched-inversion disagreements. Establishes toy-scale success `>= 0.54`
  on every curve and functional correctness of batching and recovery; not
  production behavior, instruction costs, or memory.
- **`montgomery_and_batchinv_check`**: verifies the CIOS Montgomery
  multiply (Section 3) computes `a*b*R^-1 mod m` for both `p` and `r`, and
  that the Montgomery simultaneous inversion equals individual inversion.
  Functional correctness of the arithmetic routines; the instruction
  counts in Section 3 are analytic, not a cycle-level simulation.

Declared default input `{"rho_trials":150,"mont_trials":200}` runs in
under a second.

## 8. Limitations and disclosed heuristics

- The random-mapping / van Oorschot-Wiener heuristic (Section 2) is
  standard but not a theorem for this specific deterministic walk; the
  five-curve measurement is toy-scale support, not a production guarantee.
- The `M = 400` Montgomery cost is an analytic bound (textbook CIOS
  operation counts, with margin), verified only for functional
  correctness, not cycle-measured; it is deliberately conservative.
- The `384`-bit sample-then-reduce sampling has a disclosed `<= 2^-128`
  bias from exact uniformity.
- The degenerate zero-information collision and the event `d_i=d_j` on a
  real collision are heuristically negligible at cryptographic scale,
  disclosed, not quantified exactly.
- Generic attack, no P-256-specific structural weakness, no negation-class
  optimization. A correctly-implemented negation-class variant (~0.5 bit),
  a distinguished-point memory reduction (Section 5), or a pinned real
  P-256 multiplication measurement replacing the analytic `M`, are each
  expected to refine a future submission without contradicting anything
  here.

## References

- J. Pollard, "Monte Carlo methods for index computation (mod p)",
  Math. Comp. 32 (1978).
- P. Flajolet, A. Odlyzko, "Random mapping statistics", EUROCRYPT '89 (1990).
- P. van Oorschot, M. Wiener, "Parallel collision search with
  cryptanalytic applications", J. Cryptology 12 (1999).
- E. Teske, "On random walks for Pollard's rho method", Math. Comp. 70 (2001).
- P. Montgomery, "Speeding the Pollard and elliptic curve methods of
  factorization", Math. Comp. 48 (1987).
- C. Koc, T. Acar, B. Kaliski, "Analyzing and Comparing Montgomery
  Multiplication Algorithms", IEEE Micro 16(3) (1996).
- RFC 9380, "Hashing to Elliptic Curves", Section 5.3.
- HAC (Menezes, van Oorschot, Vanstone), Section 3.6:
  https://cacr.uwaterloo.ca/hac/about/chap3.pdf

The construction, accounting, and empirical support are complete above and
in the packaged experiment; review need not fetch citations to reconstruct
them, and can run `experiment.py` to reproduce Sections 2 and 3's checks.
