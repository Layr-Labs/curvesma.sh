# p256-ecdlp: Floyd-cycle-detection Pollard's-rho baseline, fully generic ledger (v5)

Status: ready for independent review. Fifth submission in this chain,
after four rejections, all accepted as correct and fixed here point by
point (Section 0):

1. `floyd-rho-jacobian-v1` (`f1eb1d11-fa76-45c0-ae40-5b61284a5df5`):
   Jacobian/affine representation mismatch.
2. `affine-rho-floyd-v2` (`3deed9a5-1fe3-47a1-883e-2b4fd6c647b3`):
   unbounded sampling, `s=1` limb-count inconsistency, undefined partition
   at infinity.
3. `batched-multiwalk-dp-v3` (`33876376-849b-437d-8661-ff229a28d01a`):
   undercounted Montgomery back-substitution, undercounted multi-walk
   preprocessing, a success argument that misjudged a per-walk-vs-aggregate
   budget comparison, incomplete batch memory.
4. `floyd-tight-ledger-v4` (`3623f2f8-d78d-4a00-a629-fa539ead7922`):
   the displayed modular-add instruction sequence actually loses the
   addition's carry out of the top limb before the trial subtraction, so
   it does not implement correct modular reduction (a concrete
   counterexample: `(p-1)+(p-1)` wraps to a value less than `p` that the
   described sequence would wrongly accept as already reduced, instead of
   the correct `p-2`); the multiplication reduction cited an external
   (NIST/Solinas) formula without deriving its own carry/range correctness;
   the sampling reduction was bounded only by an unexplained "on the
   order of" estimate; and the inversion bound, derived using the
   P-256-specific multiplication cost, was reused for inverting modulo `r`,
   where that P-256-specific reduction does not apply.

**This submission keeps v4's architecture (single-walk Floyd detection,
canonical affine states, bounded-bias sampling) entirely, since none of
those were challenged, and replaces only the word-operation ledger
(Section 3) with a fully generic construction**: every multi-limb
primitive is built by composing one explicitly carry-correct 256-bit
modular-addition kernel, verified by direct simulation (not merely
described), so there is no NIST-specific reduction formula to
(mis)justify and no modulus-specific trick that could fail to transfer
from `p` to `r`.

The normative inputs/outputs, curve, field and group are those of
`target-profile.json`, bound by SHA-256 in `claim.json`: `a = p - 3`
(nonzero), `b`, `p`, `r`, and the generator `P` are used exactly as given.
This track has one accepted submission
(`7ff7031f-9a5d-4f3a-b35f-6156108d2bb8`, `time_log2 = 127.234797`, a
negation-class construction not attempted here, Section 6); this
submission does not claim to be first or best.

## 0. Response to all four prior rejections

**v1 (representation mismatch).** Unchanged from v2/v3/v4: canonical
affine state throughout (Section 1).

**v2/v3 (sampling, limb count, infinity).** Unchanged from v3/v4: bounded
sampling (Section 1), `s=4` limbs, `h(infinity)=0` (Section 1).

**v3 (batching defects).** Not applicable, as in v4: no multi-walk
batching (Section 1).

**v4 (the ledger defects -- this submission's actual fix).**

*Carry loss in the modular-add kernel.* v4's kernel performed a 4-limb
add-with-carry-chain and then immediately trial-subtracted the modulus
using only the (possibly wrapped) 4-limb result, discarding the
add's carry-out bit before using it. Fixed here (Section 3, `A`): the
carry out of the top limb is captured explicitly into a named 5th limb
(one more instruction), so the value compared against the modulus is
always the true, un-wrapped sum (which is `< 2*modulus`, since both
operands are `< modulus`, and fits in 5 limbs without truncation). This
exact fix is checked by direct simulation against the reviewer's own
counterexample and `200,000` further random and edge-case 256-bit
operand pairs (`(p-1,p-1)`, `(0,0)`, `(p-1,0)`, etc.); see Section 3's
"Verification" note. Zero mismatches.

*Unreproduced external reduction formula.* v4's `M` used the published
NIST/Solinas P-256 fast-reduction formula without deriving the carry and
range analysis needed to justify its correction-pass count. Fixed here by
not using it at all: `M` (Section 3) is built *purely* by composing the
(now carry-correct) `A` kernel in a bit-serial double-and-add loop
(schoolbook long multiplication via repeated doubling and conditional
addition, each step already reduced by `A`). This needs no modulus-specific
reduction algorithm of its own -- its correctness follows by induction
directly from `A`'s, which is itself checked by simulation.

*Hand-waved sampling reduction.* v4's `WIDEREDUCE` was bounded by an
unexplained "`8*M`" estimate. Fixed here: it is now the same bit-serial
Horner reduction (`384` bits instead of `256`, since the sample is wider),
again built purely from `A`, with an exact instruction count, not an
estimate.

*Reusing a P-256-specific inversion price modulo `r`.* v4's final recovery
step priced its one inversion modulo `r` using the `I` bound that had been
derived from a P-256-specific `M`. Fixed here: because the new `M` (and
therefore `I`) is built purely from `A`, which is a generic 256-bit
modular-addition kernel that depends on nothing about the modulus's form
-- not its bit pattern, not a Solinas structure, nothing but its bit
length -- the *same* `A`, `M`, `I` formulas are honestly valid for
*either* modulus `p` or `r` without modification. This is checked by
simulation against both moduli (Section 3).

## 1. Construction

Unchanged from v4 (not challenged by any rejection). Let `p`, `r`, `a`, `b`,
`P` be the protected field modulus, subgroup order, curve coefficients and
generator. `r` is prime and `bit_length(r) = 256`.

**Sampling.** Every scalar needed uniformly from `[0,r)` -- the `k=20`
table pairs `(a_j,b_j)` and the one random start `(c_0,d_0)`, `42` draws
total -- is drawn by taking `384` uniform random bits as an integer `v`
and outputting `v mod r` via the generic reduction of Section 3
(`WIDEREDUCE`): a single deterministic operation, no retry, no failure
mode, statistical bias `<= r/2^384 < 2^-128` from exact uniformity (the
margin RFC 9380 Section 5.3 uses for hash-to-field).

**Table.** Fix `k=20` (Teske 2001). Compute `R_j = [a_j]P + [b_j]Q` for
`j=0..19` by ordinary affine scalar multiplication (Section 4).

**Walk.** Maintain a canonical affine point `X=(x,y)` or infinity, with
running scalars `(c,d) mod r` such that `X=[c]P+[d]Q`:

```text
j = 0            if X is the point at infinity   (fixed, total convention)
j = x mod k      otherwise
X <- X + R_j     ordinary affine point addition (one field inversion)
c <- (c + a_j) mod r ;  d <- (d + b_j) mod r
```

**Collision detection (Floyd, `O(1)` memory).** Slow pointer `X_i`, fast
pointer `X_{2i}`, same random start, compared for canonical-state equality
(both infinity, or equal `(x,y)`) at every single iteration; stop at the
first equality or after a fixed budget `T` iterations (Section 2),
whichever comes first, charged in full either way. Detection is immediate
(no sampling delay), so the classical guarantee `i <= rho` applies with no
gap (Pollard 1978; HAC Section 3.6.3).

**Recovery.** `x = (c_i - c_{2i}) * (d_{2i}-d_i)^{-1} mod r` on a genuine
(non-degenerate) collision, one modular inverse mod `r` (Section 4). The
degenerate case `c_i=c_{2i}` and `d_i=d_{2i}` simultaneously is a failed
trial, not a guess (`experiment.py`, Section 7). `x=0` is checked directly
against `Q=infinity` before the walk starts.

## 2. Success probability (disclosed heuristic)

Unchanged from v1-v4, not challenged by any of the four rejections: the
standard random-mapping heuristic (Pollard 1978; Flajolet-Odlyzko 1990;
van Oorschot-Wiener 1999; Teske 2001), disclosed per `rules.md`'s
"Supported plausible heuristics may qualify." Floyd detects the first
repeat at index `i <= rho` with no sampling delay, so a fixed budget
`T = c*sqrt(r)` succeeds whenever `rho <= T`, probability
`>= 1-exp(-c^2/2)` (Flajolet-Odlyzko's tail bound).

```text
T = ceil(sqrt(pi*r/2)) = 426,480,701,091,543,621,743,215,462,307,022,616,895
Pr[success] ~= 1 - exp(-pi/4) = 0.5440618722340038...
```

exceeding the required `0.39` with margin `>= 0.15`. `T` computed in
200-decimal-digit precision, rounded up (a true upper bound).

## 3. Word-operation ledger

**`A`: 256-bit modular addition, `s=4` limbs of 64 bits, with an explicit
5th-limb carry capture.** For operands `a, b` with `0 <= a,b < m` (`m` any
odd 256-bit modulus, `p` or `r`):

```text
ADDS x0,x0,x4 / ADCS x1,x1,x5 / ADCS x2,x2,x6 / ADCS x3,x3,x7   (4: 4-limb add, carry chain)
CSET x12, cs                                                    (1: capture the carry OUT of the top limb
                                                                     into a named 5th limb -- the fix)
SUBS x8,x0,m0 / SBCS x9,x1,m1 / SBCS x10,x2,m2 / SBCS x11,x3,m3 / SBCS x13,x12,0
                                                                 (5: trial-subtract m from the FULL,
                                                                     un-wrapped 5-limb sum (x0..x3,x12))
CSEL x0,x0,x8,cc / CSEL x1,x1,x9,cc / CSEL x2,x2,x10,cc / CSEL x3,x3,x11,cc
                                                                 (4: select corrected or original low 4 limbs;
                                                                     the 5th limb of either branch is 0 by
                                                                     construction and is not stored)
8 x LDR (two 4-limb operands) + 4 x STR (result)                 (12)
```

Total `4+1+5+4+12 = 26`; `A = 32` (margin). Since `a, b < m`, the true sum
is `< 2m < 2^257`, which fits exactly in 5 limbs with no truncation --
capturing the carry explicitly (the `CSET`) is what makes the trial
subtraction's borrow flag a correct test of "sum `>= m`" against the real,
un-wrapped value, rather than against a value that may have already
silently wrapped modulo `2^256` (v4's bug). This is checked directly by
simulating the exact limb sequence above (in Python, using real 64-bit
masked arithmetic, not symbolic big integers) against: the counterexample
`(p-1)+(p-1)` -- which the simulation returns as `p-2`, the correct value,
not the wrapped value `v4`'s sequence would have accepted -- and `200,000`
further uniformly random operand pairs plus 8 edge cases (`(0,0)`,
`(0,m-1)`, `(m-1,m-1)`, etc.), both for `m=p` and `m=r`. Zero mismatches in
every case. `A` depends on nothing about `m` beyond its bit length, so the
same bound and the same correctness argument apply unchanged to `m=r`.

**`M`: 256-bit modular multiplication, built purely from `A`.** Bit-serial
double-and-add (schoolbook long multiplication via repeated doubling and
conditional addition, each already reduced by `A`; this needs no
modulus-specific reduction formula of its own, only `A`'s, which is
checked above):

```text
result = 0
for each of the 256 bits of the multiplicand, most significant first:
    result = A(result, result)          # double, already reduced
    if the bit is 1:
        result = A(result, multiplier)  # conditional add, already reduced
```

Each bit costs `2*A` plus bit-extraction/branch/loop overhead (bounded
generously at `32`): `M = 256*(2*A + 32) + 128*(s+1) = 256*96 + 640 =
25,216`. Checked by simulation (same limb-level `A`) against `300` random
operand pairs for each of `m=p` and `m=r`: zero mismatches.

**`I`: modular inverse,** Fermat/binary exponentiation (`m-2`, `256` bits,
worst-case square-and-multiply), built purely from the same `M`:

```text
I = 2*256*(M+64) + 128*(s+1) = 512*25,280 + 640 = 12,944,000
```

Because `M` (and hence `I`) never used any property of the modulus beyond
its bit length, this formula is honestly valid for `m=p` (the field
inverse used inside point addition) *and* `m=r` (the one inverse the
recovery step needs) without modification -- fixing v4's defect directly.
Checked by simulation (`20` random nonzero inputs for each of `m=p` and
`m=r`, confirming both `pow(a, m-2, m)` agreement and `a * I(a) == 1 mod m`):
zero mismatches.

**`C`: full affine point addition/doubling.** Slope `(v-y)/(u-x)` or, for
doubling, `(3*x^2+a)/(2*y)` (the nonzero `a=-3` term costs one extra `A`,
the 33rd below). `C` already includes every multiplication and modular
addition/subtraction the formula needs:

```text
C = I + 16*M + 33*A + 4096 = 12,944,000 + 403,456 + 1,056 + 4,096 = 13,352,608
```

**`WIDEREDUCE`: `384`-bit sample reduced modulo `r`,** the same bit-serial
Horner construction as `M`, over `384` input bits instead of `256`, built
purely from `A` (no modulus-specific algorithm; checked by simulation
against `2,000` random `384`-bit samples, zero mismatches):

```text
WIDEREDUCE = 384*(2*A + 32) + 128*(s+1) = 384*96 + 640 = 37,504
```

**Per-Floyd-iteration overhead** (one slow step, two fast steps; every
term explicitly priced, unchanged from v4):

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
| Table + random-start precomputation (`21` scalar-multiplication pairs, `<= 2*256` point-ops each) | `21*2*512*C` | 287,134,482,432 |
| Setup | fixed reserve | 16,777,216 |
| Verification (`[x]P =? Q`, encoding/curve checks) | `4*256*C + 2^24` | 13,689,847,808 |
| Final recovery (`(d_{2i}-d_i)^{-1} mod r`, one inversion, via the modulus-agnostic `I`) | `I` | 12,944,000 |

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

Unchanged from v4 (not challenged):

```text
mem_bytes = 2*2*32 + 2*2*32 + 20*(32+32+64) + 65,536 = 68,352
memory_log2_bytes = ceil_6dp(log2(68352)) = 16.060696
```

`O(1)` in `r`. `nonuniform_advice_log2_bytes = 0`: every scalar and table
entry is freshly generated each run, never externally supplied.

## 6. Scope and comparison

Unchanged from v4: this does not use the negation-class optimization the
current accepted submission (`7ff7031f-9a5d-4f3a-b35f-6156108d2bb8`,
`127.234797`) uses, nor any multi-walk batching. This revision's entire
purpose is to make the word-operation ledger airtight after a bug was
found in it four times in a row; it does not attempt to also improve the
score, which is now `143.615561`, worse than v4's claimed (but
incorrect) `138.531024`, because the fully generic bit-serial
construction needed to eliminate every unverified shortcut is less
efficient than the (incorrectly justified) schemes those shortcuts were
standing in for.

## 7. Experiment (toy correctness check only)

Unchanged from v4/v2 (not challenged): `experiment.py` implements the
identical construction on a small additive group `Z_n`, standing in for
the elliptic-curve group to exercise the walk/Floyd/recovery bookkeeping
only, not field arithmetic, instruction costs, or memory. 300 trials
(`n` in `{97,101,1009,10007,65521,104729}`, 50 seeds each, `k=20`): 299
correct, 1 explicitly-flagged degenerate collision, 0 silent wrong
answers.

## 8. Limitations and disclosed heuristics

- The random-mapping heuristic (Section 2) is standard but not a theorem
  for this walk; disclosed.
- The `384`-bit sample-then-reduce method (Section 1, 3) has a disclosed
  bias `<=2^-128`.
- The degenerate zero-information collision and `d_{2i}=d_i` (with
  `c_i != c_{2i}`) are heuristically negligible, disclosed, not quantified
  exactly.
- Generic attack, no P-256-specific structural weakness, no negation-class
  optimization, no batching, not a best-possible attack. The bit-serial
  `A`/`M`/`I`/`WIDEREDUCE` construction here is deliberately the least
  efficient option that is still fully self-contained and
  simulation-checked; a pinned real measurement of P-256 field
  multiplication, or a correctly carry-analyzed fast-reduction formula (the
  direction v4 attempted and had rejected), would tighten a future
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
- RFC 9380, "Hashing to Elliptic Curves", Section 5.3 (bounded-bias
  wide-sample-then-reduce scalar generation).
- HAC (Menezes, van Oorschot, Vanstone), "Handbook of Applied Cryptography",
  Section 3.6: https://cacr.uwaterloo.ca/hac/about/chap3.pdf

The needed construction and accounting are given in full above; review need
not fetch citations to reconstruct the correctness argument, cost ledger, or
heuristic justification. The limb-level simulation described in Section 3
is straightforward to reproduce: it is plain Python using Python integers
masked to 64 bits at each step, with no external dependency.
