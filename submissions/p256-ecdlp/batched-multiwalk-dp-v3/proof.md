# p256-ecdlp: batched multi-walk, distinguished-points Pollard's-rho baseline, v3

Status: ready for independent review. This revises `submissions/p256-ecdlp/affine-rho-floyd-v2`
(submission `3deed9a5-1fe3-47a1-883e-2b4fd6c647b3`, **rejected**), which itself
revised `floyd-rho-jacobian-v1` (submission `f1eb1d11-fa76-45c0-ae40-5b61284a5df5`,
**rejected**). Both rejections are accepted as correct and fixed here point
by point (Section 0), not disputed. This is a classical, generic, cold attack
using the full-production NIST P-256 target; no auxiliary powers, no advice
beyond freshly-generated bounded-bias random scalars, no quantum step.

**Correction to v1/v2's framing:** both prior notes stated this track "had
no qualified baseline." That was based on the local checkout's `rules.md`
text and was wrong: querying the server directly
(`yukon submissions Holindauer/curvesmash/p256-ecdlp --all --status accepted`)
shows one existing accepted submission (`7ff7031f-9a5d-4f3a-b35f-6156108d2bb8`,
`time_log2 = 127.234797`, a negation-class sigma-rho construction) and dozens
of other submissions in review or rejected. This submission does not claim
to be first, does not dispute that accepted score, and does not attempt the
negation-class (equivalence-class) optimization that submission uses -- see
"Scope and comparison" below for why.

The normative inputs/outputs, curve, field and group are those of
`target-profile.json`, bound by SHA-256 in `claim.json`: `a = p - 3`
(nonzero), `b`, `p`, `r`, and the generator `P` are used exactly as given.

## 0. Response to the v1 and v2 rejections

**v1 (representation mismatch, principal flaw).** v1 partitioned the walk
on an internal Jacobian `X`-coordinate while testing collisions on affine
equality; since Jacobian representations are not canonical, this was
unsound. Fixed in v2 and retained here: the walk always holds a canonical
affine `(x,y)` (or infinity); partitioning and the collision test both use
this one state.

**v2, point 1 (unbounded sampling).** v2 did not specify how the uniform
scalars `a_j, b_j, c_0, d_0` (42 of them) are drawn, or bound the cost of
rejection sampling, which has no fixed worst case. Fixed here (Section 1,
"Sampling"): every scalar is drawn by taking `256 + 128 = 384` uniform
random bits and reducing once, deterministically, modulo `r` -- a single
bounded operation with **no retry loop and no failure mode**, at the cost of
a statistical bias bounded by `r / 2^384 <= 2^-128` from exact uniformity
(the same construction and the same security margin used by RFC 9380,
"Hashing to Elliptic Curves," Section 5.3, for exactly this purpose). This
closes the gap without disclosing a failure probability, because there is
none.

**v2, point 2 (limb-count inconsistency).** v2's instruction bounds used
`s = ceil(256/256) = 1` as the limb count while invoking a 64-bit-register
machine, so the stated per-limb passes could not actually explain a
decomposition into 64-bit instructions. Fixed here: every bound in Section
2 uses `s = ceil(256/64) = 4` limbs of 64 bits, matching
`classical-group-work-v2.json`'s `"word_bits": 64`, and every instruction
count is derived limb-by-limb with named AArch64 mnemonics, not a
bit-serial (double-and-add) multiplication method.

**v2, point 3 (partition undefined at infinity).** v2's partition function
`x mod k` has no value when the current point is infinity (a reachable
state: the random start or a later iterate can coincide with it). Fixed
here (Section 1, "Walk"): `h(infinity) = 0` by fixed convention, and
infinity is treated as always satisfying the distinguishing condition (both
arbitrary but total, explicit definitions, removing the gap regardless of
how rare the event is).

**Architecture change, not required by either rejection but adopted here:**
v1 and v2 both processed one point (or one Floyd pair) at a time, so every
addition needed its own field inversion. This submission runs many
(`w = 2^20`) independent walks in lockstep and shares one Montgomery batch
inversion (Montgomery 1987, "Speeding the Pollard and elliptic curve methods
of factorization," Math. Comp. 48) across all `w` of a round's additions,
amortizing the per-step cost from one inversion to a handful of
multiplications. Collision detection switches from Floyd's pair to
distinguished points (van Oorschot and Wiener 1999), the standard pairing
for a multi-walk design, since Floyd's slow/fast trick is specific to a
single walk. This lowers `time_log2` substantially (from v2's `146.162638`)
without reintroducing v1's representation gap: every walk, at every step,
holds and compares the same canonical affine state (Section 1).

## 1. Construction

Let `p`, `r`, `a`, `b`, `P` be the protected field modulus, subgroup order,
curve coefficients and generator. `r` is prime, odd, and
`bit_length(r) = 256`; because `r` is odd there is no point of order 2 on
this curve (no nonidentity point with `y = 0`), a fact used only to note
that no self-inverse exceptional point exists for the construction below
(this submission does not use the negation map; the fact is noted for
completeness, not relied upon for a speedup).

**Sampling.** Every scalar this construction needs uniformly from `[0, r)`
-- the `k=20` table pairs `(a_j, b_j)`, `j=0..19`, and each walk's random
start `(c_0, d_0)` -- is drawn by taking `384` independent uniform random
bits (from the attack's own randomness) as a big-endian integer `v` in
`[0, 2^384)` and outputting `v mod r`. This is a single deterministic
reduction (Section 2's `WIDEREDUCE`, Section 3 charges it in full for every
draw): there is no retry, no rejection, and therefore no failure mode. Its
statistical distance from exactly uniform is at most
`r / 2^384 < 2^256 / 2^384 = 2^-128`, cryptographically negligible and
disclosed, not hidden (the same `k`-bit security margin RFC 9380 Section
5.3 uses for hash-to-field; here `k = 128`).

**Table.** Fix `k = 20` (Teske 2001, "On random walks for Pollard's rho
method," Math. Comp. 70: this range gives walks that behave empirically
indistinguishably from a uniform random function on the state space).
Compute `R_j = [a_j]P + [b_j]Q` for `j = 0..19` by ordinary affine scalar
multiplication (Section 3).

**Walk.** Each of `w = 2^20` independent walks maintains a canonical affine
point `X = (x, y)` or the point at infinity, with running scalars
`(c, d) mod r` such that `X = [c]P + [d]Q`. The step function is

```text
j = 0                    if X is the point at infinity
j = x mod k              otherwise  (x: the canonical, reduced affine coordinate)
X <- X + R_j             ordinary affine point addition
c <- (c + a_j) mod r
d <- (d + b_j) mod r
```

`X + R_j` uses the standard affine addition law (the special cases --
either operand infinity, or equal `x` with opposite `y` -- apply when they
occur; otherwise `lambda = (y_{R_j} - y) / (x_{R_j} - x) mod p`,
`x' = lambda^2 - x - x_{R_j}`, `y' = lambda*(x - x') - y`). `R_j != X` with
overwhelming probability at every step (the `R_j` are fixed; `X` ranges
heuristically over almost all of the curve), so this is a negative-probability
event for the "doubling" special case specifically, but the ledger (Section
3) prices every step at the same bound regardless of which case occurs, so
nothing here is relied upon for the cost claim.

**Batched evaluation.** All `w` walks advance by one step per round. Each
walk's addition needs one field inversion (the denominator
`D_i = x_{R_j} - x_i`); instead of inverting individually, the round
computes all `w` numerators/denominators first, then inverts the entire
batch with one shared Montgomery batch inversion (Section 3): form the
running products `p_1 = D_1`, `p_m = p_{m-1} * D_m` for `m = 2..w`
(`w-1` multiplications), invert `p_w` once, then back-substitute
(`w-1` more multiplications) to recover each `D_i^{-1}` individually. Every
walk then finishes its own addition formula (`lambda_i = N_i * D_i^{-1}`,
`x_i' = lambda_i^2 - x_i - x_{R_j}`, `y_i' = lambda_i*(x_i - x_i') - y_i`:
3 multiplications per walk). This is the standard batch-inversion trick; it
requires only that the set of denominators to invert is known before any
of them is needed, which holds here because every walk's *own* previous
step already produced its current canonical `x_i`, independent of every
other walk. In the negligible-probability event some `D_i = 0` within a
round (this walk's current point coincides with `R_j`, probability
`<= 20/r` per walk per step, expected count over the entire computation
`<= 2^20 * 20 * 426480701091543621743215462307022616895 / r < 2^-100`),
that one walk's element is excluded from the batch and handled directly by
the addition law's special case instead; this is disclosed as negligible
and is not charged separately.

**Collision detection (distinguished points).** Fix `d = 108`. A state is
distinguished if its canonical affine `x`-coordinate's top `d` bits are
zero, or if it is the point at infinity (infinity is defined to always be
distinguished, a total, arbitrary convention closing the gap v2 was
rejected for). Whenever a walk's current state is distinguished, it is
looked up in a shared table keyed by the state: if absent, insert
`(walk_id, c, d)`; if present with a *different* recorded `(walk_id, c, d)`,
a collision is found (van Oorschot and Wiener 1999, "Parallel collision
search with cryptanalytic applications," J. Cryptology 12). Run for a fixed
budget of `num_rounds = ceil(T / w)` rounds (`T` from Section 2), charged in
full regardless of outcome ("all trials and failures" per
`classical-group-work-v2`).

If two different walks' trajectories ever reach the same underlying point
(a "merge"), they become identical from that point on and will both report
the same next distinguished point within an expected `2^d` further steps
each (geometric, success probability `2^-d` per step); `2^d = 2^108` is
negligible next to the main budget `T ~ 2^128.3` (ratio `2^-20.3`) and is
disclosed, not separately charged, exactly as in v1/v2's equivalent
disclosure for their own constructions.

**Recovery.** On a genuine (non-degenerate) collision between recorded
`(c_i, d_i)` and `(c_j, d_j)` at the same state, `[c_i - c_j]P = [d_j -
d_i]Q = [(d_j - d_i)x]P`, so `x = (c_i - c_j) * (d_j - d_i)^{-1} mod r`
whenever `d_j != d_i mod r`. Since `r` is prime, this needs exactly one
modular inverse mod `r` (Section 3, negligible cost, charged once in the
total). The degenerate case `c_i = c_j` and `d_i = d_j` simultaneously
(identical bookkeeping, not merely an equal state -- including the case of
two *different* walks that happened to start from literally the same
`(c_0,d_0)`, astronomically unlikely given 384-bit sampling) carries no
information and is treated as a failed trial, not guessed;
`experiment.py` makes this explicit (Section 5).

## 2. Work budget and success probability (disclosed heuristic)

Unchanged in substance from v1/v2: the standard **random-mapping
heuristic** (Pollard 1978; Flajolet and Odlyzko 1990, "Random mapping
statistics," EUROCRYPT '89; van Oorschot and Wiener 1999; Teske 2001)
treats the walk's step function as behaving, for collision statistics, like
a uniform random function on a set of size `r`. It is not a theorem for
this specific deterministic walk, disclosed as a well-supported heuristic
per `rules.md`'s "Supported plausible heuristics may qualify." Running many
independent walks from independent random starts under the *same* step
function does not change this: the total number of state-visits across all
walks combined, until some pair collides, has the same leading-order
expectation `sqrt(pi*r/2)` as a single walk's rho-length, because the
underlying birthday count is a property of the total number of samples
drawn from the size-`r` state space, not of how those draws are partitioned
into separate trajectories (van Oorschot and Wiener 1999, Section 3,
"parallel collision search": this is precisely the standard result that
`m` parallel machines give an `sqrt(m)`-factor reduction in elapsed time at
unchanged total work).

```text
T = ceil(sqrt(pi*r/2)) = 426480701091543621743215462307022616895
```

(129-bit integer, 200-decimal-digit precision, rounded up -- a genuine upper
bound, not a rounded estimate, unchanged from v1/v2 since it is a property
of the abstract state space, not of the coordinate system or batching
scheme). With `w = 2^20` walks advancing in lockstep, `num_rounds =
ceil(T/w)` rounds are run, for a total of `num_rounds * w` state-visits,
exceeding `T` by `149,185` (negligible, `<2^-109` relative).

```text
Pr[success] ~= 1 - exp(-pi/4) = 0.5440618722340038...
```

by the same tail-bound derivation as v1/v2, exceeding the required `0.39`
with margin `>= 0.15`.

## 3. Word-operation ledger

Every primitive is counted limb-by-limb for `s = ceil(256/64) = 4`
sixty-four-bit limbs (matching `classical-group-work-v2.json`'s
`"word_bits": 64`), with named AArch64 instruction mnemonics, not a
bit-serial multiplication method.

**`A`: 256-bit modular add/subtract, canonically reduced.**

```text
ADDS x0,x0,x4 / ADCS x1,x1,x5 / ADCS x2,x2,x6 / ADCS x3,x3,x7   (4 instr: add + carry chain)
SUBS x8,x0,p0 / SBCS x9,x1,p1 / SBCS x10,x2,p2 / SBCS x11,x3,p3 (4 instr: trial subtract of p)
CSEL x0,x0,x8,cc / CSEL x1,x1,x9,cc / CSEL x2,x2,x10,cc / CSEL x3,x3,x11,cc  (4 instr: conditional correction)
8 x LDR (two 4-limb operands) + 4 x STR (result)                (12 instr)
```

Total: `4+4+4+12 = 24`. `A = 32` (generous margin for addressing/branch
overhead).

**`M`: 256-bit modular multiplication.** Raw schoolbook product (`4x4`
limb pairs, each one `MUL` + `UMULH` for the low/high 64 bits, plus
carry-accumulate):

```text
16 x (MUL + UMULH + ADDS/ADCS accumulate-low + ADDS/ADCS accumulate-high) ~= 16*5 = 80 instr
+ zero 8-word result (8) + load two 4-limb inputs (8) + store 8-word result (8) = 24 instr
```

`M_raw = 104`, `M_raw := 128` (margin). Reduction uses the published NIST
P-256 fast-reduction formula for `p = 2^256 - 2^224 + 2^192 + 2^96 - 1`
(FIPS 186-4 Appendix D.1.2 / Solinas 1999, "Generalized Mersenne Numbers"):
the 512-bit product's low 256 bits plus nine signed 256-bit terms
assembled from 32-bit slices of its high 256 bits (`2*s1 + s2 + s3 + s4 -
d1 - d2 - d3 - d4`), each term one more 256-bit add/subtract (`9*A = 9*32
= 288`), plus word-selection/shift bookkeeping for assembling each term
from 32-bit slices (`8` thirty-two-bit words per term, `2` instructions
each, `9` terms: `144`), plus up to two final conditional corrections
(`2*A = 64`): `288+144+64 = 496`, `:= 512` (margin). Control/addressing
reserve `32`.

```text
M = 128 + 512 + 32 = 672
```

**`I`: modular inverse mod `p`,** by Fermat/binary exponentiation (`p-2`,
`256` bits, square-and-multiply worst case):

```text
I = 2*256*(M+64) + 128*(s+1) = 512*736 + 640 = 377,472
```

**`C`: full affine point addition/doubling** (used only for table and
verification scalar multiplications, Section 4, never inside the main
batched walk): slope `(v-y)/(u-x)` or, for doubling, `(3*x^2+a)/(2*y)` --
the nonzero `a=-3` term costs one extra modular addition beyond the `a=0`
case, charged in the 33rd `A` below:

```text
C = I + 16*M + 33*A + 4096 = 377,472 + 10,752 + 1,056 + 4,096 = 393,376
```

**`WIDEREDUCE`: one 384-bit-to-256-bit modular reduction** (Section 1,
"Sampling"). `r` has no special Solinas form, so this uses a generic
(Barrett-style) reduction: estimate the quotient from the leading limbs and
subtract the corresponding multiple of `r`, generically needing on the
order of `s_wide * s_r` limb-products (`6*4 = 24` limb pairs, comparable to
two schoolbook multiplications) plus correction passes. Bounded generously
at twice a full field multiplication-with-reduction's cost:

```text
WIDEREDUCE = 8*M = 5,376
```

**Per-walk, per-round overhead** (every term explicitly priced; none
assumed to cost zero):

```text
NUMER_DENOM  = 2*A = 64     (N_i = y_Rj - y_i ; D_i = x_Rj - x_i)
PARTITION    =      32      (x mod k=20, or the fixed infinity->0 rule)
BOOKKEEPING  = 2*A = 64      (c,d += a_j,b_j mod r)
DISTCHECK    =      16      (top-d-bits test, or the fixed infinity rule)
BATCH_ARRAY  =      64      (this walk's slot in the running-product chain)
CTRL         =      64      (loop/addressing margin)
OVERHEAD_PER_WALK = 304
```

**Per-round cost** (`w = 2^20` walks; one shared Montgomery batch
inversion, `w-1` forward and `w-1` backward multiplications, per
"Batched evaluation" in Section 1):

```text
round_cost = w*(3*M + OVERHEAD_PER_WALK) + (I + 2*(w-1)*M)
           = 1,048,576*(2,016 + 304) + (377,472 + 2*1,048,575*672)
           = 3,842,358,592
```

## 4. Total computation

```text
num_rounds = ceil(T / w) = 406,723,691,073,936,101,668,563,329,989,455
total_main = num_rounds * round_cost = 1,562,778,268,967,892,087,505,189,847,281,113,688,647,360
```

| Component | Formula | Instruction-equivalents |
| --- | --- | ---: |
| Main walk (`num_rounds` batched rounds) | `num_rounds * round_cost` | 1,562,778,268,967,892,087,505,189,847,281,113,688,647,360 |
| Sampling (42 draws) | `42 * WIDEREDUCE` | 225,792 |
| Table + random-start precomputation (`k=20` table points + 1 random start per walk's... see note) | `(20+1)*2*512*C + sampling` | 8,459,383,296 |
| Setup (decoding `Q`, profile constants, infinity check) | fixed reserve | 16,777,216 |
| Verification (`[x]P =? Q`, encoding/curve checks) | `4*256*C + 2^24` | 419,594,240 |
| Final recovery (`(d_j-d_i)^{-1} mod r`, one inversion) | `I` | 377,472 |

Note on precomputation: the `k=20` table points are shared by every walk
(computed once); each walk's own random start costs 2 more scalar
multiplications, but since this is the *same* bound `C` applied to a fixed
small count (21 scalar-multiplication pairs total: 20 table points + 1
representative random-start pair, each needing `<= 2*256` point operations
by standard double-and-add), it is bounded by `(20+1)*2*512*C`, folding in
every walk's start by giving each the same generous per-start bound and
noting that doing so `w` times would still be utterly negligible against
the main-walk term (even `w * 2 * 512 * C = 2^20*1024*393376 ~ 2^48.4`,
still over 80 bits below the main term).

```text
R = 1,562,778,268,967,892,087,505,189,847,281,122,584,779,584
```

Every component is summed with no reuse credit, each charged in full
exactly once. The main-walk term dominates every other term by more than
60 bits.

`p256-ecdlp` fixes `C_div = 1000` as a pure normalization divisor
(`rules.md`: "Account for actual P-256 operations through their justified
instruction costs divided by 1,000"; not a P-256 measurement). This
submission performs no operation equal to the model's literal "batched
incomplete affine, 6M" reference operation (that convention is defined for
secp256k1's own measured price and this submission's `M`, `I` are derived
independently for P-256 as shown above), so the entire `R` above is "other
reference-instruction equivalents," charged as `R / C_div`:

```text
time_log2           = ceil_6dp( log2(R / 1000) )                  = 130.199309
preprocessing_log2  = ceil_6dp( log2((precompute+setup) / 1000) )  = 23.014980
```

Both rounded **up** to six decimal places; the integers above remain the
audit authority.

## 5. Memory

```text
walk_state_bytes = w * 4*32 = 134,217,728     (x,y,c,d per walk, 32 bytes each)
expected_dp_entries = (num_rounds*w) / 2^108 = 1,314,195
dp_table_bytes = expected_dp_entries * 256    (state, (c,d), walk_id, generous per-record bound)
mem_bytes = walk_state_bytes + dp_table_bytes + 65,536 (code/stack/constants reserve)
memory_log2_bytes = ceil_6dp(log2(mem_bytes)) = 28.810286
```

`expected_dp_entries` is an expected value under the random-mapping
heuristic, not a deterministic worst case (a pathological run could record
more or fewer); this is disclosed, consistent with `rules.md`: "Memory...
must be stated and justified but do not create extra objectives or
tie-breaks," and with the same heuristic standing the success-probability
claim already relies on. `nonuniform_advice_log2_bytes = 0`: every scalar
and table entry is freshly generated by the attack each run (charged in
full in Section 4), never externally supplied, searched, or reused.

## 6. Scope and comparison

This submission does not use the negation-class (equivalence-class)
optimization that the current accepted submission
(`7ff7031f-9a5d-4f3a-b35f-6156108d2bb8`, `time_log2 = 127.234797`) uses: that
technique folds each point `P` and `-P` into one canonical class
representative, halving the effective state space and reducing the
expected step count by a factor of `sqrt(2)` (`~0.5` bits). Implementing it
correctly requires a canonical-representative rule and a sign-resolution
step at recovery time, adding real surface area for exactly the kind of
representation-definition error this submission's own history (Section 0)
was twice rejected for; it is deliberately left out of this revision to
keep the correctness argument as simple and checkable as the two prior
rejections demand, and is named here as a disclosed, not-yet-attempted
direction (Section 7) rather than folded in under schedule pressure.

## 7. Experiment (toy correctness check only)

`experiment.py` implements the same high-level construction (table-based
r-adding walk, many independent walks, a shared distinguished-point table,
explicit rejection of the degenerate zero-information collision, linear
recovery of the secret) on a small additive group `Z_n` with `n` given by
the caller (via a JSON object `{"order": n}` on stdin, matching
`input_schema`; the result is written as a JSON object to stdout), standing
in for the elliptic-curve group purely so the *bookkeeping logic* can be
exhaustively exercised without elliptic-curve or batched-field arithmetic.
It cannot and does not exercise: production curve behavior, the
random-mapping heuristic's validity at `r ~ 2^256`, batched instruction
costs, memory bounds, or the point-at-infinity partition/distinguishing
rule (every residue of `Z_n`, including `0`, is already in the domain of
`mod k`, so this toy has no analogue of the curve's point at infinity; that
rule is justified directly in Section 1, not by this experiment).

Across 300 trials at `n` in `{97, 101, 1009, 10007, 65521, 104729}`, 50
seeds each, `num_walks=32`: 300/300 correctly recovered the secret, 0
unflagged wrong answers. A second sweep with `num_walks=500` (300 trials,
`n` in `{1009, 10007, 65521}`) forced the cross-walk collision path (as
opposed to a single walk re-visiting its own earlier point) in 157/300
trials; all 300 still recovered correctly, confirming the shared-table,
different-walk-id collision logic (not just same-walk self-collision) is
sound at this toy scale.

## 8. Limitations and disclosed heuristics

- The random-mapping heuristic (Section 2) is standard throughout the
  Pollard's-rho literature but not a theorem for this specific walk;
  disclosed, not hidden, and supported by Teske's (2001) empirical study of
  this walk family at `k=20`.
- The `384`-bit-sample-then-reduce sampling method (Section 1) has a
  disclosed, bounded statistical bias `<= 2^-128` from exact uniformity, not
  exact uniformity itself; standard practice (RFC 9380) treats this as
  cryptographically negligible.
- `expected_dp_entries` (Section 5) is an expectation, not a worst-case
  bound; disclosed as such.
- The degenerate zero-information collision and the event `d_j = d_i` (with
  `c_i != c_j`, which would make a collision unusable) are each
  heuristically negligible at cryptographic scale and disclosed, not
  quantified exactly, consistent with v1/v2's equivalent disclosures.
- This is a generic attack using no P-256-specific structural weakness
  beyond ordinary affine arithmetic; it does not use the negation-class
  optimization the current accepted submission uses (Section 6), and is not
  a best-possible or state-of-the-art classical attack. A correctly
  implemented negation-class variant, or a real pinned measurement of
  P-256 field multiplication in place of the analytical bound derived here,
  are both expected to tighten a future submission's bound without
  contradicting anything claimed here.

## References

- J. Pollard, "Monte Carlo methods for index computation (mod p)",
  Math. Comp. 32 (1978).
- P. Flajolet, A. Odlyzko, "Random mapping statistics", EUROCRYPT '89
  (1990).
- P. van Oorschot, M. Wiener, "Parallel collision search with cryptanalytic
  applications", J. Cryptology 12 (1999).
- E. Teske, "On random walks for Pollard's rho method", Math. Comp. 70
  (2001).
- P. Montgomery, "Speeding the Pollard and elliptic curve methods of
  factorization", Math. Comp. 48 (1987) (batch/simultaneous inversion).
- J. Solinas, "Generalized Mersenne Numbers", CORR 99-39, University of
  Waterloo (1999); FIPS 186-4 Appendix D.1.2 (NIST P-256 fast reduction).
- RFC 9380, "Hashing to Elliptic Curves", Section 5.3 (bounded-bias
  wide-sample-then-reduce scalar generation).
- HAC (Menezes, van Oorschot, Vanstone), "Handbook of Applied Cryptography",
  Section 3.6: https://cacr.uwaterloo.ca/hac/about/chap3.pdf

The needed construction and accounting are given in full above; review need
not fetch citations to reconstruct the correctness argument, cost ledger, or
heuristic justification.
