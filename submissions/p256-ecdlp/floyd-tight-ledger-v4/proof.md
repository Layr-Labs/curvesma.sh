# p256-ecdlp: Floyd-cycle-detection Pollard's-rho baseline, corrected 64-bit ledger (v4)

Status: ready for independent review. This is the fourth submission in this
line, after three rejections, all accepted as correct and fixed here
point by point (Section 0):

1. `floyd-rho-jacobian-v1` (`f1eb1d11-fa76-45c0-ae40-5b61284a5df5`,
   **rejected**): Jacobian-coordinate partition vs. affine-equality
   collision test, a representation mismatch.
2. `affine-rho-floyd-v2` (`3deed9a5-1fe3-47a1-883e-2b4fd6c647b3`,
   **rejected**): fixed (1), but had unbounded scalar sampling, a
   64-bit-register-inconsistent (`s=1`) limb model, and an undefined
   partition value at the point at infinity.
3. `batched-multiwalk-dp-v3` (`33876376-849b-437d-8661-ff229a28d01a`,
   **rejected**): fixed all three of (2)'s points, but introduced a new,
   more complex batched multi-walk/distinguished-points architecture with
   four new defects: an undercounted Montgomery back-substitution, a
   preprocessing total that counted one random start instead of `2^20`,
   a success-probability argument that compared the distinguishing-point
   detection delay to the *aggregate* work budget instead of each walk's
   own, much smaller, remaining budget (where the comparison is not
   negligible), and an incomplete memory accounting.

**This submission drops the multi-walk/distinguished-points architecture
entirely and returns to (2)'s single-walk Floyd cycle detection**, which
(3)'s rejection never challenged (its four points were all specific to the
batching this revision removes) and which (2)'s rejection explicitly
accepted as structurally sound ("the prime-order collision-recovery
equation is correct"). Floyd's design checks slow against fast at every
step, so there is no distinguishing-point sampling delay to misjudge (no
analogue of (3)'s point 3), no separate per-walk/aggregate budget
distinction (a single walk has only one budget), no multi-walk
preprocessing to undercount (one random start, not `2^20`), and no batch
scratch memory to omit. What is kept from (3): the corrected,
64-bit-limb, mnemonic-level instruction ledger (Section 3), and the
bounded, retry-free scalar-sampling method (Section 1). The net result is
less competitive than (3)'s claimed (and incorrect) `130.199309`, but is
intended to actually be correct.

The normative inputs/outputs, curve, field and group are those of
`target-profile.json`, bound by SHA-256 in `claim.json`: `a = p - 3`
(nonzero), `b`, `p`, `r`, and the generator `P` are used exactly as given.
This track currently has one accepted submission
(`7ff7031f-9a5d-4f3a-b35f-6156108d2bb8`, `time_log2 = 127.234797`, using a
negation-class optimization this submission does not attempt -- see
Section 6); this submission does not claim to be first and does not
dispute that score.

## 0. Response to all three prior rejections

**v1 (representation mismatch).** Fixed by (and retained from) v2/v3: the
walk holds and compares one canonical affine state throughout (Section 1).

**v2, point 1 (unbounded sampling).** Fixed by (and retained from) v3: every
uniform scalar in `[0,r)` is drawn by taking `384` uniform random bits and
reducing once, deterministically, modulo `r` (Section 1, "Sampling") --
bounded cost, no retry, no failure mode, disclosed bias `<= 2^-128` (the
margin RFC 9380 Section 5.3 uses for hash-to-field).

**v2, point 2 (limb-count inconsistency).** Fixed by (and retained from)
v3: every instruction bound uses `s = 4` sixty-four-bit limbs, derived
mnemonic-by-mnemonic (Section 3), not a bit-serial method and not `s=1`.

**v2, point 3 (partition undefined at infinity).** Fixed by (and retained
from) v3: `h(infinity) = 0` by fixed, total convention (Section 1, "Walk").

**v3, point 1 (Montgomery batch inversion undercounted).** Not applicable:
this submission performs no batch inversion. Each step's single field
inverse is charged in full as part of `C` (Section 3), which already
includes the complete addition-formula multiplication and subtraction
count (`16*M + 33*A`), so there is no separate "formula-only" partial sum
that could omit subtractions the way v3's per-walk `3*M` term did.

**v3, point 2 (preprocessing undercounted: `w` random starts, not `1`).**
Not applicable: a single Floyd walk needs exactly one random start
`(c_0, d_0)`, not one per parallel walk, since there are no parallel
walks. Section 4's precomputation total counts `k=20` table-point pairs
plus this one start pair -- `21` scalar-multiplication pairs, `42`
underlying scalar samples -- with nothing uncounted.

**v3, point 3 (detection-delay vs. a finite per-walk budget).** Not
applicable: Floyd's slow/fast comparison happens at every single step
(Section 1, "Collision detection"), so detection is immediate once the two
pointers coincide -- there is no distinguishing-point sampling process and
therefore no separate "expected delay to the next distinguished point" to
compare against any budget, per-walk or aggregate. The success argument
(Section 2) is the same `T = ceil(sqrt(pi*r/2))`, `Pr >= 1-exp(-pi/4)`
argument v2's rejection did not challenge.

**v3, point 4 (memory omits batch scratch).** Not applicable: there is no
batch (Section 5): peak memory is the two current points, their `(c,d)`
pairs, and the fixed `k=20` table -- `O(1)` in `r`, with every retained
object named.

## 1. Construction

Let `p`, `r`, `a`, `b`, `P` be the protected field modulus, subgroup order,
curve coefficients and generator. `r` is prime and `bit_length(r) = 256`.

**Sampling.** Every scalar needed uniformly from `[0, r)` -- the `k=20`
table pairs `(a_j, b_j)`, `j=0..19`, and the one random start `(c_0, d_0)`
-- is drawn by taking `384` independent uniform random bits as a
big-endian integer `v` in `[0, 2^384)` and outputting `v mod r` (Section 3,
`WIDEREDUCE`; charged in full, `42` draws, Section 4). This is a single
deterministic reduction: no retry, no rejection, no failure mode. Its
statistical distance from exactly uniform is at most
`r / 2^384 < 2^256/2^384 = 2^-128`, the same margin RFC 9380 Section 5.3
uses for hash-to-field scalar generation; disclosed, not hidden.

**Table.** Fix `k = 20` (Teske 2001, "On random walks for Pollard's rho
method," Math. Comp. 70). Compute `R_j = [a_j]P + [b_j]Q` for `j = 0..19`
by ordinary affine scalar multiplication (Section 4).

**Walk.** Maintain a canonical affine point `X = (x,y)` or the point at
infinity, with running scalars `(c,d) mod r` such that `X = [c]P + [d]Q`.
The step function is

```text
j = 0            if X is the point at infinity   (fixed, total convention)
j = x mod k      otherwise  (x: the canonical, reduced affine coordinate)
X <- X + R_j     ordinary affine point addition (one field inversion)
c <- (c + a_j) mod r
d <- (d + b_j) mod r
```

`X + R_j` uses the standard affine addition law (the special cases --
either operand infinity, or equal `x` with opposite `y` -- apply when they
occur; otherwise `lambda = (y_{R_j}-y)/(x_{R_j}-x) mod p`,
`x' = lambda^2 - x - x_{R_j}`, `y' = lambda*(x-x') - y`). This is priced in
full by `C` (Section 3) for every step regardless of which case occurs.

**Collision detection (Floyd, `O(1)` memory).** Run a slow pointer `X_i`
and a fast pointer `X_{2i}` from the same random start
`X_0 = [c_0]P + [d_0]Q`. Each iteration advances the slow pointer by one
step and the fast pointer by two steps, and tests equality of the two
canonical states directly at every iteration: both infinity, or neither
infinity with equal `(x,y)` pairs. Stop at the first iteration `i` with
equality, or after a fixed budget `T` iterations (Section 2), whichever
comes first; charge the full `T` iterations in either case ("all trials
and failures" per `classical-group-work-v2`). This is the standard
Floyd/Brent cycle-finding trick (Pollard 1978; HAC Section 3.6.3): the
classical guarantee `i <= rho` (the sequence's rho-length) applies because
slow, fast, and the equality test all share the one canonical state space
defined above (no gap of the kind (1) was rejected for).

**Recovery.** On a genuine (non-degenerate) equality `X_i = X_{2i}` with
bookkeeping `(c_i,d_i)` and `(c_{2i},d_{2i})`,
`x = (c_i - c_{2i}) * (d_{2i}-d_i)^{-1} mod r` whenever `d_{2i} != d_i mod
r` (one modular inverse mod `r`, Section 4, negligible, charged once). The
degenerate case `c_i = c_{2i}` and `d_i = d_{2i}` simultaneously carries no
information and is a failed trial, not a guess; `experiment.py` makes this
explicit (Section 6). Infinity: `x=0` is accepted directly by checking `Q`
against the point at infinity during decoding, before entering the walk
(negligible cost, folded into "setup," Section 4).

## 2. Success probability (disclosed heuristic)

Unchanged from v1/v2/v3, and not challenged by any of the three
rejections: the standard **random-mapping heuristic** (Pollard 1978;
Flajolet and Odlyzko 1990, "Random mapping statistics," EUROCRYPT '89; van
Oorschot and Wiener 1999; Teske 2001) treats the walk's step function as
behaving, for collision statistics, like a uniform random function on a
set of size `r`. Disclosed as a well-supported heuristic, not a theorem
for this specific deterministic walk, per `rules.md`'s "Supported
plausible heuristics may qualify."

Floyd's algorithm detects the first repeat at some index `i <= rho` (the
sequence's rho-length: tail `lambda` plus cycle `mu`), checked at every
step with no sampling delay, so running the walk for a fixed budget
`T >= c*sqrt(r)` iterations succeeds whenever `rho <= T`, with heuristic
probability `>= 1 - exp(-c^2/2)` (Flajolet-Odlyzko's random-mapping tail
bound).

```text
T = ceil(sqrt(pi*r/2)) = 426,480,701,091,543,621,743,215,462,307,022,616,895
c = sqrt(pi/2) ; c^2/2 = pi/4 = 0.7853981633974483...
Pr[success] ~= 1 - exp(-pi/4) = 0.5440618722340038...
```

exceeding the required `0.39` with margin `>= 0.15`. Computed in
200-decimal-digit precision, `T` rounded up (a genuine upper bound, not a
rounded estimate).

## 3. Word-operation ledger

Every primitive is counted limb-by-limb for `s = ceil(256/64) = 4`
sixty-four-bit limbs (matching `classical-group-work-v2.json`'s
`"word_bits": 64`), with named AArch64 instruction mnemonics.

**`A`: 256-bit modular add/subtract, canonically reduced.**

```text
ADDS x0,x0,x4 / ADCS x1,x1,x5 / ADCS x2,x2,x6 / ADCS x3,x3,x7   (4: add + carry chain)
SUBS x8,x0,p0 / SBCS x9,x1,p1 / SBCS x10,x2,p2 / SBCS x11,x3,p3 (4: trial subtract of p)
CSEL x0,x0,x8,cc / CSEL x1,x1,x9,cc / CSEL x2,x2,x10,cc / CSEL x3,x3,x11,cc  (4: conditional correction)
8 x LDR (two 4-limb operands) + 4 x STR (result)                (12)
```

Total `24`; `A = 32` (margin).

**`M`: 256-bit modular multiplication.** Raw schoolbook product
(`4x4` limb pairs, `MUL`+`UMULH` each, carry-accumulate):

```text
16 x (MUL + UMULH + ADDS/ADCS accumulate-low + ADDS/ADCS accumulate-high) ~= 80
+ zero 8-word result (8) + load two 4-limb inputs (8) + store 8-word result (8) = 24
```

`M_raw = 104`, `:= 128` (margin). Reduction uses the published NIST P-256
fast-reduction formula for `p = 2^256-2^224+2^192+2^96-1` (FIPS 186-4
Appendix D.1.2 / Solinas 1999): the product's low 256 bits plus nine
signed 256-bit terms assembled from 32-bit slices of its high 256 bits,
each one more 256-bit add/subtract (`9*A = 288`), plus word-selection/shift
bookkeeping (`8` thirty-two-bit words/term x `2` instr x `9` terms `=
144`), plus up to two final conditional corrections (`2*A = 64`):
`288+144+64 = 496`, `:= 512` (margin). Control/addressing reserve `32`.

```text
M = 128 + 512 + 32 = 672
```

**`I`: modular inverse mod `p`,** Fermat/binary exponentiation
(`256`-bit exponent `p-2`, worst-case square-and-multiply):

```text
I = 2*256*(M+64) + 128*(s+1) = 512*736 + 640 = 377,472
```

**`C`: full affine point addition/doubling.** Slope `(v-y)/(u-x)` or, for
doubling, `(3*x^2+a)/(2*y)`; the nonzero `a=-3` term costs one extra
modular addition beyond the `a=0` case (the 33rd `A` below). `C` already
includes every multiplication and modular addition/subtraction the
addition formula needs (the slope numerator and denominator, `x'`, `y'`,
and the special-case checks), so, unlike v3's per-walk `3*M`-only term,
there is no separate component that could omit a subtraction:

```text
C = I + 16*M + 33*A + 4096 = 377,472 + 10,752 + 1,056 + 4,096 = 393,376
```

**`WIDEREDUCE`: one 384-bit-to-256-bit modular reduction** (Section 1,
"Sampling"). `r` has no special Solinas form; generic (Barrett-style)
reduction needs on the order of `s_wide*s_r = 6*4 = 24` limb-products
(about two schoolbook multiplications) plus correction passes:

```text
WIDEREDUCE = 8*M = 5,376
```

**Per-Floyd-iteration overhead** (one slow step, two fast steps; every
term explicitly priced):

```text
BOOKKEEPING = 3 * 2*A = 192   (c,d updated once for slow, twice for fast)
PARTITION   = 3 * 32  =  96   (x mod k=20 for each of the 3 point-ops, or the infinity->0 rule)
EQUALITY    =          96     (compare slow vs. fast canonical state: both-infinity,
                                exactly-one-infinity, or (x,y)-pair equality)
CTRL        =          64
OVERHEAD    =          448

FLOYD_ITER = 3*C + OVERHEAD = 3*393,376 + 448 = 1,180,576
```

## 4. Total computation

```text
main = T * FLOYD_ITER = 426,480,701,091,543,621,743,215,462,307,022,616,895 * 1,180,576
     = 503,492,880,171,850,202,783,118,337,628,575,532,963,431,520
```

| Component | Formula | Instruction-equivalents |
| --- | --- | ---: |
| Main walk (`T` Floyd iterations) | `T * FLOYD_ITER` | 503,492,880,171,850,202,783,118,337,628,575,532,963,431,520 |
| Sampling (`k=20` table pairs + 1 random start pair = 42 scalar draws) | `42 * WIDEREDUCE` | 225,792 |
| Table + random-start precomputation (21 scalar-multiplication pairs, `<= 2*256` point-ops each) | `21*2*512*C` | 8,459,157,504 |
| Setup (decoding `Q`, profile constants, infinity check) | fixed reserve | 16,777,216 |
| Verification (`[x]P =? Q`, encoding/curve checks) | `4*256*C + 2^24` | 419,594,240 |
| Final recovery (`(d_{2i}-d_i)^{-1} mod r`, one inversion) | `I` | 377,472 |

```text
R = 503,492,880,171,850,202,783,118,337,628,575,541,859,563,744
```

(every component summed with no reuse credit, each charged exactly once).
The main-walk term dominates every other term by more than 85 bits.

`p256-ecdlp` fixes `C_div = 1000` as a pure normalization divisor
(`rules.md`: "Account for actual P-256 operations through their justified
instruction costs divided by 1,000"; not a P-256 measurement). This
submission performs no operation equal to the model's literal "batched
incomplete affine, 6M" reference operation (every point operation uses
full affine arithmetic including an inversion, the opposite of that
convention's batching), so the entire `R` above is "other
reference-instruction equivalents," charged as `R / C_div`:

```text
time_log2           = ceil_6dp( log2(R / 1000) )                 = 138.531024
preprocessing_log2  = ceil_6dp( log2((precompute+setup) / 1000) ) = 23.014980
```

(`precompute + setup = 8,459,157,504 + 225,792 + 16,777,216 = 8,476,160,512`.)
Both rounded **up** to six decimal places; the integers above remain the
audit authority.

## 5. Memory

```text
mem_bytes = 2*2*32 (slow, fast points) + 2*2*32 ((c,d) pairs)
          + 20*(32+32+64) (k=20 table: a_j,b_j,R_j) + 65,536 (code/stack/constants reserve)
          = 68,352
memory_log2_bytes = ceil_6dp(log2(68352)) = 16.060696
```

`O(1)` in `r`: no table of size `sqrt(r)` or larger, and (unlike v3) no
batch-inversion scratch, since there is no batch. `nonuniform_advice_log2_bytes
= 0`: every scalar and table entry is freshly generated by the attack each
run (charged in full in Section 4), never externally supplied, searched,
or reused.

## 6. Scope and comparison

This does not use the negation-class (equivalence-class) optimization the
current accepted submission (`7ff7031f-9a5d-4f3a-b35f-6156108d2bb8`,
`127.234797`) uses, nor the batched multi-walk architecture this
submission's own immediate predecessor attempted and had rejected
(Section 0). Both are disclosed, named directions for a future revision
(Section 7), not silently omitted; after three rejections, this submission
prioritizes a construction simple enough that every success-probability
and cost-ledger claim can be checked directly against a single, unbatched,
immediately-detecting walk, over a lower score obtained by a construction
with more moving parts.

## 7. Experiment (toy correctness check only)

`experiment.py` implements the identical high-level construction (table-
based r-adding walk, Floyd slow/fast pointers on one canonical state,
explicit rejection of the degenerate zero-information collision, linear
recovery) on a small additive group `Z_n` with `n` given by the caller
(JSON `{"order": n}` on stdin; a JSON object on stdout), standing in for
the elliptic-curve group purely to exercise the bookkeeping logic. It
cannot and does not exercise production curve behavior, the random-mapping
heuristic's validity at `r ~ 2^256`, instruction costs, memory bounds, or
the point-at-infinity partition rule (every residue of `Z_n`, including
`0`, is already in the domain of `mod k`; that rule is justified directly
in Section 1, not by this toy). Across 300 trials (`n` in `{97, 101, 1009,
10007, 65521, 104729}`, 50 seeds each, `k=20`): 299 correctly recovered the
secret, 1 explicitly-flagged degenerate collision, 0 silent wrong answers.

## 8. Limitations and disclosed heuristics

- The random-mapping heuristic (Section 2) is standard but not a theorem
  for this walk; disclosed, supported by Teske (2001) at `k=20`.
- The `384`-bit sample-then-reduce sampling method (Section 1) has a
  disclosed, bounded bias `<= 2^-128` from exact uniformity.
- The degenerate zero-information collision and the event `d_{2i}=d_i`
  (with `c_i != c_{2i}`, making a collision unusable) are each
  heuristically negligible at cryptographic scale and disclosed, not
  quantified exactly.
- Generic attack, no P-256-specific structural weakness; does not use the
  negation-class optimization (Section 6) or any multi-walk batching, and
  is not a best-possible or state-of-the-art classical attack. A correctly
  implemented negation-class and/or batched-multi-walk variant -- or a real
  pinned measurement of P-256 field multiplication in place of the
  analytical bound derived here -- are expected to tighten a future
  submission without contradicting anything claimed here.

## References

- J. Pollard, "Monte Carlo methods for index computation (mod p)",
  Math. Comp. 32 (1978).
- P. Flajolet, A. Odlyzko, "Random mapping statistics", EUROCRYPT '89
  (1990).
- P. van Oorschot, M. Wiener, "Parallel collision search with cryptanalytic
  applications", J. Cryptology 12 (1999).
- E. Teske, "On random walks for Pollard's rho method", Math. Comp. 70
  (2001).
- J. Solinas, "Generalized Mersenne Numbers", CORR 99-39, University of
  Waterloo (1999); FIPS 186-4 Appendix D.1.2 (NIST P-256 fast reduction).
- RFC 9380, "Hashing to Elliptic Curves", Section 5.3 (bounded-bias
  wide-sample-then-reduce scalar generation).
- HAC (Menezes, van Oorschot, Vanstone), "Handbook of Applied Cryptography",
  Section 3.6: https://cacr.uwaterloo.ca/hac/about/chap3.pdf

The needed construction and accounting are given in full above; review need
not fetch citations to reconstruct the correctness argument, cost ledger, or
heuristic justification.
