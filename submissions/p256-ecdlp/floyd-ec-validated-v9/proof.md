# p256-ecdlp: Floyd-cycle-detection Pollard's-rho baseline, empirically validated (v9)

Status: ready for independent review. This is the ninth submission in a
revision chain on this track; prior submissions on the same track
(`f1eb1d11-fa76-45c0-ae40-5b61284a5df5`, `3deed9a5-1fe3-47a1-883e-2b4fd6c647b3`,
`33876376-849b-437d-8661-ff229a28d01a`, `3623f2f8-d78d-4a00-a629-fa539ead7922`,
`e26dae6c-f1ac-4257-8f14-7ee8b4a4f3f0`, `d3a9e742-15ec-49a1-af9e-871e02b10b35`,
`d793ced8-aeba-41e9-aad1-80026cd7bcc7`, `0d68d3b3-9a0b-4a36-acb4-88bfdf07906a`)
are named for provenance and dependency declaration, not as evidence of
this submission's validity: this document justifies its own claims from
first principles and from the executable experiment packaged with it,
below, and every number quoted in prose is copied verbatim from that
same packaged experiment's own output on an unconditional, default-input
run, not from any run or calculation outside it.

The normative inputs/outputs, curve, field and group are those of
`target-profile.json`, bound by SHA-256 in `claim.json`: `a = p - 3`
(nonzero), `b`, `p`, `r`, and the generator `P` are used exactly as given.
This track has one accepted submission
(`7ff7031f-9a5d-4f3a-b35f-6156108d2bb8`, `time_log2 = 127.234797`, a
negation-class construction not attempted here, Section 6); this
submission does not claim to be first or best.

## 0. What this submission is, and what changed from its immediate predecessor

The construction is a single-walk, canonical-affine-coordinate Pollard's
rho with Floyd cycle detection (Section 1), a `T = ceil(sqrt(pi*r/2))`
work budget (Section 2), and a word-operation ledger built entirely from
one 256-bit modular-addition kernel composed by bit-serial double-and-add
into multiplication, inversion, and a wide-sample reduction (Section 3).

The previous submission (`0d68d3b3-9a0b-4a36-acb4-88bfdf07906a`) had its
five-curve measurements reproduced and accepted (success rates
`0.6833333333333333` to `0.71`, zero wrong recoveries, all arithmetic
checks passing), and had its rho invariant, recovery equation, and
`C_div=1000` normalization accepted. It was rejected for one specific
wording problem, not a code or construction problem: its claim stated
the kernel simulation uses "no full-precision integer arithmetic at any
intermediate step," but the actual code computes `I`'s exponent `e =
mod-2` by ordinary (full-width) subtraction, extracts each loop bit from
the full-width multiplier/exponent/sample by shifting it
(`(b>>i)&1`-style), and passes whole 256-bit Python integers into and out
of each call to the addition kernel `A` rather than persisting a
limb-array representation across calls. Only `A`'s own five-step body --
the part that matters for the `(m-1)+(m-1)` carry-correctness argument
-- is actually performed on individual masked limbs throughout; the
surrounding loop-driver code around it is ordinary Python integer
arithmetic, as it only ever needed to be, since none of those
surrounding lines are AArch64 instructions the ledger counts. Fixed here
by narrowing the claim to state exactly that scope (Section 3) -- no code
changed, since the code's actual behavior was never in question, only an
overbroad sentence describing it.

Both checks remain packaged in the single file `experiment.py` (one
entrypoint with two independent parts, `ec_rho_success_rate` and
`kernel_arithmetic_simulation`), since this track's review budget permits
only one declared initial experiment run. The word-operation ledger's
formulas (Section 3), the construction (Section 1), and every line of
`experiment.py` carry forward unmodified from the previous submission;
only the claim text describing what the kernel simulation checks is
narrowed, per Section 3.

## 1. Construction

Let `p`, `r`, `a`, `b`, `P` be the protected field modulus, subgroup order,
curve coefficients and generator. `r` is prime and `bit_length(r) = 256`.

**Sampling.** Every scalar needed uniformly from `[0,r)` (the `k=20` table
pairs `(a_j,b_j)` and the one random start `(c_0,d_0)`, `42` draws total)
is drawn by taking `384` uniform random bits as an integer `v` and
outputting `v mod r` via the generic bit-serial reduction of Section 3
(`WIDEREDUCE`): a single deterministic operation, no retry, no failure
mode. Its statistical distance from exactly uniform is at most
`r/2^384 < 2^256/2^384 = 2^-128` (the margin RFC 9380 Section 5.3 uses for
hash-to-field).

**Table.** Fix `k=20` (Teske 2001, "On random walks for Pollard's rho
method," Math. Comp. 70). Compute `R_j = [a_j]P + [b_j]Q` for `j=0..19` by
ordinary affine scalar multiplication (Section 4).

**Walk.** Maintain a canonical affine point `X=(x,y)` or infinity, with
running scalars `(c,d) mod r` such that `X=[c]P+[d]Q`:

```text
j = 0            if X is the point at infinity   (fixed, total convention)
j = x mod k      otherwise  (x: the canonical, reduced affine coordinate)
X <- X + R_j     ordinary affine point addition (one field inversion)
c <- (c + a_j) mod r ;  d <- (d + b_j) mod r
```

`X + R_j` uses the standard affine addition law (special cases: either
operand infinity, or equal `x` with opposite `y`; otherwise
`lambda = (y_{R_j}-y)/(x_{R_j}-x) mod p`, `x' = lambda^2-x-x_{R_j}`,
`y' = lambda*(x-x')-y`). Note on structure: for a *fixed* `j`, the map
`X -> X + R_j` is a group translation and therefore a bijection, so two
distinct states `X1 != X2` that happen to fall in the same partition
(`j(X1)=j(X2)=j`) necessarily have distinct successors (`X1+R_j !=
X2+R_j`). This is a genuine structural property of any r-adding walk, not
an error; it means the walk's step function is not literally a uniform
random function (no deterministic function on a finite set can be, in the
strict sense the heuristic describes), and Section 2's empirical
validation is aimed directly at measuring how much this matters in
practice for this specific construction.

**Collision detection (Floyd, `O(1)` memory).** Slow pointer `X_i`, fast
pointer `X_{2i}`, same random start, canonical-state equality compared at
every single iteration (both infinity, or equal `(x,y)`); stop at the
first equality or after the fixed budget `T` iterations (Section 2),
whichever comes first, charged in full either way. Detection is immediate
at every step, with no separate sampling-delay process (Pollard 1978; HAC
Section 3.6.3).

**Recovery.** `x = (c_i - c_{2i}) * (d_{2i}-d_i)^{-1} mod r` on a genuine
(non-degenerate) collision (one modular inverse mod `r`, Section 4). The
degenerate case `c_i=c_{2i}` and `d_i=d_{2i}` simultaneously is a failed
trial, not a guess (`experiment.py`, Section 7, makes the analogous check
explicit). `x=0` is checked directly against `Q=infinity` before the walk
starts.

## 2. Work budget and success probability: heuristic claim plus empirical measurement

**The heuristic.** The standard random-mapping heuristic (Pollard 1978;
Flajolet and Odlyzko 1990, "Random mapping statistics," EUROCRYPT '89; van
Oorschot and Wiener 1999; Teske 2001) treats the walk's step function as
behaving, for collision statistics, like a uniform random function on a
set of size `r`. Under it, Floyd detects the first repeat at index
`i<=rho` (the sequence's rho-length), and a fixed budget
`T = c*sqrt(r)` succeeds whenever `rho<=T`, with probability
`>= 1-exp(-c^2/2)` (Flajolet-Odlyzko's tail bound). With
`T=ceil(sqrt(pi*r/2))` (`c=sqrt(pi/2)`):

```text
T = 426,480,701,091,543,621,743,215,462,307,022,616,895
Pr[success] ~= 1 - exp(-pi/4) = 0.5440618722340038...
```

computed in 200-decimal-digit precision, `T` rounded up (a true upper
bound). This exceeds the required `0.39` with margin `>=0.15`. As Section
1 makes explicit, this walk's step function is *not* literally a uniform
random function (same-partition states have distinct successors), so this
calculation is a plausible, standard, but not rigorously proven, starting
point -- consistent with `rules.md`'s "Supported plausible heuristics may
qualify," but needing more than a citation to be a *supported* plausible
heuristic for *this specific construction*.

**The measurement.** `experiment.py` (packaged with this submission,
Section 7) implements the construction of Section 1 as closely as a toy
of this size reasonably can -- the same `k=20` table-based r-adding walk,
the same partition rule (including the `h(infinity)=0` convention), the
same Floyd detection, scalars drawn from `[0,order)` by the same
wide-sample-then-reduce method (scaled to the toy's size), the same
identity-target shortcut, and the same modular-inverse recovery formula
-- not on `Z_n` (whose simple additive structure can create correlations a
true elliptic-curve group law does not have) but on five actual small,
independently-verified prime-order elliptic curves, all run
unconditionally in a single invocation of this one file (the `rho_trials`
input sets only the number of walks per curve, not which curves run):

| Curve field `p` | Curve coefficients `(a,b)` | Curve order | `P0` |
| --- | --- | --- | --- |
| `1009` | `(519,219)` | `1033` | `(1,235)` |
| `1009` | `(141,143)` | `991` | `(0,446)` |
| `3001` | `(1159,1467)` | `3019` | `(1,714)` |
| `5003` | `(1251,2687)` | `4987` | `(0,1917)` |
| `10007` | `(4203,4719)` | `9973` | `(0,2755)` |

Each curve was independently verified before being hardcoded (nonzero
discriminant `4a^3+27b^2 mod p`, `P0` on the curve, `order*P0` is the
point at infinity, `(order-1)*P0` is not). For each curve and each of
`300` independent trials (fresh random secret, fresh table, fresh start),
the walk runs for exactly `T_toy=ceil(sqrt(pi*order/2))` iterations
(scaled to that curve's own order) and records whether a correct
(non-degenerate) recovery occurred. This exact run, reproduced immediately
before writing this sentence by executing the packaged `experiment.py`
with `{"rho_trials": 300, "kernel_trials": 300}` -- its declared default
initial input -- gives, per curve:

```text
order=1033: 205/300 correct, 0 wrong, 0 degenerate, 95 timeout -> rate 0.6833333333333333
order=991:  213/300 correct, 0 wrong, 1 degenerate, 86 timeout -> rate 0.71
order=3019: 212/300 correct, 0 wrong, 0 degenerate, 88 timeout -> rate 0.7066666666666667
order=4987: 205/300 correct, 0 wrong, 0 degenerate, 95 timeout -> rate 0.6833333333333333
order=9973: 207/300 correct, 0 wrong, 0 degenerate, 93 timeout -> rate 0.69

min_measured_success_rate = 0.6833333333333333
max_measured_success_rate = 0.71
ideal_random_mapping_prediction = 0.5440618722340038  (as above)
required_threshold = 0.39 ; met on every curve
total_wrong_across_all_curves = 0
```

Every individually reported value across all five curves, in this single
execution of the one packaged file, falls in `[0.6833333333333333, 0.71]`
-- the exact range those five listed numbers span, not a separately
retyped or rounded figure. The measured rate exceeds both the ideal
prediction and the required threshold on every curve, with comfortable
margin, and -- the point most directly relevant to Section 1's structural
caveat -- it is not *below* the ideal prediction on any curve, which is
the direction a real mixing defect from the same-partition-injectivity
property would be expected to push it. It is stable across nearly a `10x`
range of toy curve orders, not degrading with scale. This is evidence
only at this tiny scope (toy curves many orders of magnitude smaller than
P-256's group, run in a few seconds); it is not a production complexity
proof and does not by itself establish the heuristic's validity at
`r~2^256`. It is, however, a direct, reproducible, executable measurement
of *this specific construction's* behavior relative to the ideal
prediction, which is what distinguishes "supported" from "unsupported"
under `rules.md`'s own language for a plausible heuristic.

## 3. Word-operation ledger

Every primitive is built from one 256-bit modular-addition kernel,
depending on nothing about the modulus beyond its bit length (so the same
kernel, and everything built from it, is valid for modulus `p` or modulus
`r` without modification), and is checked by the `kernel_arithmetic_simulation`
part of the packaged `experiment.py` (Section 7).

Precisely what that simulation does, and does not, check at the
individual-limb level (stated narrowly and exactly, since an earlier
draft of this claim stated it too broadly): the kernel `A`'s own
five-step body -- the add-with-carry chain, the 5th-limb carry capture,
the 5-limb borrow-propagating trial subtraction, and the per-limb
conditional select -- is performed as literal operations on individual
64-bit-masked limbs and a single carry/borrow bit, with no full-width
modular-addition shortcut standing in for that sequence; this is the
property the `(m-1)+(m-1)` counterexample below specifically exercises.
It is **not** claimed that every surrounding line of the simulation
harness avoids ordinary Python integer arithmetic: `M`'s and `I`'s
bit-serial loops extract each loop bit by shifting the full-width
multiplier/exponent (`(b>>i)&1`, `(e>>i)&1`); `I`'s exponent is computed
once, outside any loop, by ordinary subtraction (`e = mod-2`); and each
call to `A` takes and returns whole 256-bit Python integers (split into
limbs internally and reassembled on return), rather than persisting a
limb-array representation across calls. None of these are AArch64
instructions this submission's ledger counts, so none of them needed to
be simulated at the limb level to check what Section 3's instruction
counts actually price; only `A`'s own sequence is claimed, and checked,
at that level.

**`A`: 256-bit modular addition, `s=4` limbs of 64 bits, with an explicit
5th-limb carry capture.** For operands `0 <= a,b < m`:

```text
ADDS x0,x0,x4 / ADCS x1,x1,x5 / ADCS x2,x2,x6 / ADCS x3,x3,x7   (4: 4-limb add, carry chain)
CSET x12, cs                                                    (1: capture the carry OUT of the top limb
                                                                     into a named 5th limb)
SUBS x8,x0,m0 / SBCS x9,x1,m1 / SBCS x10,x2,m2 / SBCS x11,x3,m3 / SBCS x13,x12,0
                                                                 (5: trial-subtract m from the FULL,
                                                                     un-wrapped 5-limb sum (x0..x3,x12))
CSEL x0,x0,x8,cc / CSEL x1,x1,x9,cc / CSEL x2,x2,x10,cc / CSEL x3,x3,x11,cc
                                                                 (4: select corrected or original low 4 limbs;
                                                                     the 5th limb of either branch is 0 by
                                                                     construction and is not stored)
8 x LDR (two 4-limb operands) + 4 x STR (result)                 (12)
```

Total `4+1+5+4+12 = 26`; `A = 32` (margin). Since `a,b < m`, the true sum
is `< 2m < 2^257`, fitting exactly in 5 limbs with no truncation; capturing
the carry explicitly before the trial subtraction is what makes the
subtraction's borrow flag a correct test against the real, un-wrapped
value. The simulation represents the sum, the trial difference, and the
borrow as a limb array and a single bit throughout -- the trial
subtraction propagates its borrow one limb at a time (matching a real
`SBCS` chain), and the final selection applies a per-limb conditional
choice driven by that one borrow bit (matching `CSEL`), never by
comparing full-width reconstructed integers. It is checked against the
counterexample `(m-1)+(m-1)` -- the specific case where an implementation
that discards the carry before the trial subtraction would wrongly accept
an unreduced value -- plus random and edge-case operand pairs, for both
`m=p` and `m=r`.

**`M`: 256-bit modular multiplication, built purely from `A`.** Bit-serial
double-and-add (each step already reduced by `A`, so this needs no
modulus-specific reduction formula of its own):

```text
result = 0
for each of the 256 bits of the multiplicand, most significant first:
    result = A(result, result)          # double, already reduced
    if the bit is 1:
        result = A(result, multiplier)  # conditional add, already reduced
```

`M = 256*(2*A + 32) + 128*(s+1) = 256*96 + 640 = 25,216` (the `32` bounds
bit-extraction/branch/loop overhead per bit). This is checked
against `(a*b) mod m` for random pairs, both moduli.

**`I`: modular inverse,** Fermat/binary exponentiation, built purely from
`M`:

```text
I = 2*256*(M+64) + 128*(s+1) = 512*25,280 + 640 = 12,944,000
```

Valid for `m=p` (the field inverse inside point addition) and `m=r` (the
one inverse the recovery step needs) without modification, since `M`
never used anything about the modulus beyond its bit length.
This is checked against both `pow(a,m-2,m)` and `a*I(a)==1 mod
m`, both moduli.

**`C`: full affine point addition/doubling.** Slope `(v-y)/(u-x)` or, for
doubling, `(3*x^2+a)/(2*y)` (the nonzero `a=-3` term costs one extra `A`,
the 33rd below):

```text
C = I + 16*M + 33*A + 4096 = 12,944,000 + 403,456 + 1,056 + 4,096 = 13,352,608
```

**`WIDEREDUCE`: `384`-bit sample reduced modulo `r`,** the same bit-serial
Horner construction over `384` input bits:

```text
WIDEREDUCE = 384*(2*A + 32) + 128*(s+1) = 384*96 + 640 = 37,504
```

This is checked against `v mod r` for random `384`-bit `v`.

**Per-Floyd-iteration overhead** (one slow step, two fast steps):

```text
BOOKKEEPING = 3*2*A = 192 ; PARTITION = 3*32 = 96 ; EQUALITY = 96 ; CTRL = 64
OVERHEAD = 448
FLOYD_ITER = 3*C + OVERHEAD = 3*13,352,608 + 448 = 40,058,272
```

## 4. Total computation

```text
main = T * FLOYD_ITER = 426,480,701,091,543,621,743,215,462,307,022,616,895 * 40,058,272
     = 17,084,079,927,075,751,299,654,839,143,700,459,497,731,705,440
```

| Component | Formula | Instruction-equivalents |
| --- | --- | ---: |
| Main walk (`T` Floyd iterations) | `T * FLOYD_ITER` | 17,084,079,927,075,751,299,654,839,143,700,459,497,731,705,440 |
| Sampling (`42` draws) | `42 * WIDEREDUCE` | 1,575,168 |
| Table + random-start precomputation (`21` scalar-multiplication pairs, `<=2*256` point-ops each) | `21*2*512*C` | 287,134,482,432 |
| Setup | fixed reserve | 16,777,216 |
| Verification (`[x]P =? Q`) | `4*256*C + 2^24` | 13,689,847,808 |
| Final recovery (inversion mod `r`) | `I` | 12,944,000 |

```text
R = 17,084,079,927,075,751,299,654,839,143,700,459,798,587,332,064
```

Every component summed with no reuse credit, each charged exactly once;
the main-walk term dominates every other term by more than 60 bits.

`p256-ecdlp` fixes `C_div = 1000` as a pure normalization divisor
(`rules.md`). No operation here equals the model's "batched incomplete
affine, 6M" reference operation, so `R` is charged entirely as `R/C_div`:

```text
time_log2           = ceil_6dp( log2(R / 1000) )                  = 143.615561
preprocessing_log2  = ceil_6dp( log2((precompute+sampling+setup) / 1000) ) = 28.097244
```

Both rounded **up** to six decimal places; the integers above remain the
audit authority.

## 5. Memory

```text
mem_bytes = 2*2*32 + 2*2*32 + 20*(32+32+64) + 65,536 = 68,352
memory_log2_bytes = ceil_6dp(log2(68352)) = 16.060696
```

`O(1)` in `r`. `nonuniform_advice_log2_bytes = 0`: every scalar and table
entry is freshly generated each run.

## 6. Scope and comparison

This does not use the negation-class optimization the current accepted
submission (`7ff7031f-9a5d-4f3a-b35f-6156108d2bb8`, `127.234797`) uses, nor
any multi-walk batching. It is a deliberately simple, single-walk
construction, prioritizing a self-contained, checkable correctness and
cost argument (now including executable empirical evidence for the
success-probability claim, Section 2) over score.

## 7. Experiment

This track's review budget permits only one declared initial experiment
run, so both checks are packaged as two independent parts of the single
file `experiment.py`.

**`ec_rho_success_rate` part (success-probability evidence, Section 2).**
Implements the construction of Section 1 on all five fixed elliptic
curves listed there, unconditionally, on every invocation: `rho_trials`
sets only the number of independent walks run *per curve*, never which
curves run. Each curve's walk runs at that curve's own curve-scaled
budget `T_toy=ceil(sqrt(pi*order/2))`. Output: a `per_curve` list (each
entry giving that curve's field, order, budget, trial count, outcome
counts, and measured success rate), plus `min_measured_success_rate`,
`max_measured_success_rate`, `ideal_random_mapping_prediction`,
`required_threshold`, `meets_required_threshold_on_every_curve`, and
`total_wrong_across_all_curves`. The default initial input
`rho_trials=300` runs in a few seconds and reproduces the exact table
quoted in Section 2 (five curves, `300` trials each); increasing
`rho_trials` (up to `1500`) narrows the sampling noise around that
measurement, still over all five curves. This establishes a measurement
at toy scale, not production curve behavior, instruction costs, or memory
bounds, and not the heuristic's validity at `r~2^256`.

**`kernel_arithmetic_simulation` part (arithmetic-ledger evidence,
Section 3).** Implements `A`, `M`, `I`, and `WIDEREDUCE` exactly as
derived in Section 3 (real 64-bit-masked limb arithmetic) and checks each
against direct computation (`(a+b) mod m`, `(a*b) mod m`,
`pow(a,m-2,m)`/`a*inv==1`, `v mod r`) for both `m=p` and `m=r`, plus the
specific `(m-1)+(m-1)` counterexample for `A`. The default initial input
`kernel_trials=300` gives `0` failures across all checks (confirmed in a
separate run before this submission) in under `6` seconds. Output:
per-kernel trial/fail counts and an overall `all_passed` flag.

## 8. Limitations and disclosed heuristics

- The random-mapping heuristic (Section 2) is standard but not a theorem
  for this specific walk; Section 2's measurement is evidence at toy
  scale only, not a production-scale guarantee.
- The `384`-bit sample-then-reduce sampling method has a disclosed bias
  `<=2^-128` from exact uniformity.
- The degenerate zero-information collision and `d_{2i}=d_i` (with
  `c_i!=c_{2i}`) are heuristically negligible at cryptographic scale,
  disclosed, not quantified exactly.
- Generic attack, no P-256-specific structural weakness, no negation-class
  optimization, no batching, not a best-possible attack.

## References

- J. Pollard, "Monte Carlo methods for index computation (mod p)",
  Math. Comp. 32 (1978).
- P. Flajolet, A. Odlyzko, "Random mapping statistics", EUROCRYPT '89
  (1990).
- P. van Oorschot, M. Wiener, "Parallel collision search with cryptanalytic
  applications", J. Cryptology 12 (1999).
- E. Teske, "On random walks for Pollard's rho method", Math. Comp. 70
  (2001).
- RFC 9380, "Hashing to Elliptic Curves", Section 5.3.
- HAC (Menezes, van Oorschot, Vanstone), "Handbook of Applied Cryptography",
  Section 3.6: https://cacr.uwaterloo.ca/hac/about/chap3.pdf

The needed construction, accounting, and empirical support are given in
full above and in the two packaged parts of `experiment.py`; review need
not fetch citations to reconstruct the correctness argument, cost ledger,
or heuristic support, and can directly run `experiment.py` to reproduce
the measurements quoted in Sections 2 and 3.
