# p256-ecdlp: canonical-affine Pollard's-rho baseline (Floyd cycle detection), v2

Status: ready for independent review. This revises and replaces, as a new
add-only candidate, `submissions/p256-ecdlp/floyd-rho-jacobian-v1`, which was
rejected (judgment on submission `f1eb1d11-fa76-45c0-ae40-5b61284a5df5`). The
rejection reason is accepted as correct and is fixed here, not disputed; see
"What changed and why" below. `p256-ecdlp` still holds no qualified baseline
(`rules.md`: "No baseline has been qualified for this track."), so this
remains the first substantive claim that would, if accepted, fix the score.

The normative inputs/outputs, curve, field and group are those of
`target-profile.json`, bound by SHA-256 in `claim.json`. In particular
`a = p - 3` (nonzero) is used exactly as specified; `b`, `p`, `r`, and the
generator `P` are taken unmodified from that file.

## What changed and why (response to the v1 rejection)

The v1 construction partitioned the walk using the Jacobian `X`-coordinate
(cheap, no inversion) while testing collisions using affine equality. The
rejection correctly identified that this is unsound: a Jacobian
representation is not canonical -- `(X,Y,Z)` and `(u^2 X, u^3 Y, u Z)`
describe the same affine point for any nonzero `u` -- so two walk instances
reaching the *same affine point* via different `Z` can select *different*
table entries `R_j` and diverge on the next step. Floyd's cycle-detection
theorem requires a single deterministic map `f` on a well-defined state
space, with the equality test and the step function agreeing on what a
"state" is; v1's step function and equality test disagreed on that, so the
inference "an affine collision within the stated budget implies Floyd
detects it" was unsupported, exactly as the judgment states. No defense of
v1's specific construction is offered; it is withdrawn in favor of the
corrected construction below.

**Fix: work entirely in canonical affine coordinates.** The walk state is a
canonical point `(x,y)` on the curve (or the point at infinity), updated by
ordinary affine point addition. The partition function `h` is computed from
the actual, canonical `x`-coordinate, and Floyd's slow/fast equality test
compares the same canonical `(x,y)` pairs. There is now only one notion of
"state," used identically by the step function and the equality test, so
Floyd's classical guarantee ("the first repeated value is found within the
rho-length of the sequence") applies to this construction without the
representation gap. This necessarily removes the Jacobian/no-inversion
optimization: each step performs one full affine point addition, including
a modular inverse. The resulting cost is higher (Section 4), which is the
honest price of the correction, not a cosmetic change.

**Fix: no zero-cost ("`S=M, A=0`") shortcut.** v1's word-operation ledger
imported the model's `S=M, A=0` convention, which is specific to the
officially-defined "batched incomplete affine" reference operation, and used
it to zero out modular-addition and control costs inside this submission's
own, different formulas. The judgment is correct that this was not
established for this construction. This version charges every modular
addition, scalar-bookkeeping update, partition lookup, and comparison
explicitly and by name (Section 3-4), with no term assumed to cost zero.

**Fix: experiment stdin/stdout contract.** v1's `experiment.py` read a
scalar from `sys.argv`, so the shared verifier's container -- which the
installed `llm_verifier` runner invokes as `python -I -B entrypoint.py` with
the declared input written to the process's stdin as JSON, no extra argv
(confirmed from the pinned package's `runner.py`: `request = root /
"stdin.json"`; `stdin=request.open("rb")`; the command list ends in
`/snapshot/entrypoint.py` with no further arguments) -- always fell through
to the script's hardcoded default, independent of the declared
`initial_inputs`. `experiment.py` here reads a single JSON object from
stdin (`{"order": int}`, matching `input_schema`) and writes a JSON object to
stdout, matching the runner's `output_object_required` check.

## 1. Construction

Let `p`, `r`, `a`, `b`, `P` be the protected field modulus, subgroup order,
curve coefficients and generator. `r` is prime and `bit_length(r) = 256`.

**Table.** Fix `k = 20` (Teske 2001, "On random walks for Pollard's rho
method," Math. Comp. 70: this range gives walks that behave empirically
indistinguishably from a uniform random function on the state space). Draw
`k` independent pairs `(a_j, b_j)` uniformly from `[0, r)` using the attack's
own randomness and compute `R_j = [a_j]P + [b_j]Q` for `j = 0..k-1` by
ordinary affine scalar multiplication. These are generated fresh by the
attack from the public `P, Q`, not externally supplied, so they contribute
no `nonuniform_advice` bytes, only charged construction time (Section 4).

**Walk.** Maintain a canonical affine point `X = (x, y)` (or the point at
infinity) together with running scalars `(c, d) mod r` such that
`X = [c]P + [d]Q`. The step function is

```text
j = x mod k                 # x is the canonical, reduced affine coordinate
X <- X + R_j                # ordinary affine point addition (one inversion)
c <- (c + a_j) mod r
d <- (d + b_j) mod r
```

`X + R_j` uses the standard affine addition law: if `X` and `R_j` have equal
`x`-coordinates with opposite `y` (or either is infinity), the special cases
apply; otherwise `lambda = (y_{R_j} - y) / (x_{R_j} - x) mod p` (one
inversion), `x' = lambda^2 - x - x_{R_j}`, `y' = lambda*(x-x') - y`. Because
`R_j != X` with overwhelming probability at every step (`R_j` is drawn once
and fixed; `X` ranges heuristically over almost all of the curve), doubling
inside the walk is a negligible-probability event, but the cost ledger below
prices every step at the same generous bound regardless, so this is not
relied upon for the cost claim (Section 3's `C` bound "covers every case").

**Collision detection (Floyd, `O(1)` memory).** Run a slow pointer `X_i` and
a fast pointer `X_{2i}` from the same random start `X_0 = [c_0]P + [d_0]Q`,
`c_0, d_0` uniform in `[0, r)`. Each iteration advances the slow pointer by
one step and the fast pointer by two steps, and tests equality of the two
*canonical* affine states directly: `X_i = X_{2i}` iff their `(x,y)` pairs
are equal (or both are infinity). Stop at the first iteration `i` with
equality, or after a fixed budget `T` iterations (Section 2), whichever
comes first; charge the full `T` iterations in either case ("all trials and
failures" per `classical-group-work-v2`). This is the standard Floyd/Brent
cycle-finding trick applied to Pollard's rho (Pollard 1978; HAC Section
3.6.3), now operating on the same state space its equality test uses, so the
classical guarantee `i <= rho` (the rho-length of the sequence) applies
without the v1 gap. Parallelizing the *same* total step budget across many
independent walks would not change the total charged work (summed across
processors, per `classical-group-work-v2` "parallel_computation"); no claim
is made that wall-clock time is reduced, only that the serial op-count bound
below holds.

**Recovery.** On a genuine (non-degenerate) equality `X_i = X_{2i}` with
bookkeeping `(c_i,d_i)` and `(c_{2i},d_{2i})`, `[c_i - c_{2i}]P =
[d_{2i}-d_i]Q = [(d_{2i}-d_i)x]P`, so `x = (c_i - c_{2i}) * (d_{2i}-d_i)^{-1}
mod r` whenever `d_{2i} != d_i mod r`. Since `r` is prime, this needs exactly
one modular inverse mod `r` (Section 4, negligible cost). The degenerate case
`c_i = c_{2i}` and `d_i = d_{2i}` simultaneously (identical bookkeeping, not
merely an equal point) carries no information and is treated as a failed
trial, not guessed; `experiment.py` makes this explicit (Section 5). This
degenerate event and the event `d_{2i} = d_i` (with `c_i != c_{2i}`, which
would make the collision unusable) are each heuristically rare at
cryptographic scale and are disclosed, not quantified exactly, in Section 7,
exactly as in v1; nothing about the representation fix changes this part of
the argument, since recovery only ever used the canonical, well-defined
bookkeeping scalars.

Infinity: `x = 0` is accepted directly by checking `Q` against the point at
infinity during decoding, before entering the walk (negligible cost, folded
into "setup" below).

## 2. Success probability (disclosed heuristic)

This is the standard **random-mapping heuristic** underlying every published
Pollard's-rho discrete-log analysis: the walk's step function is assumed to
behave, for the purpose of collision statistics, like a uniformly random
function `f` on a set of size `r` (Pollard 1978; Flajolet and Odlyzko 1990,
"Random mapping statistics," EUROCRYPT '89 proceedings; van Oorschot and
Wiener 1999, J. Cryptology 12; Teske 2001). It is **not** a theorem for the
specific deterministic r-adding walk used here -- Teske's point is precisely
that no such theorem is known, only strong empirical agreement at `k >=
16-20` -- and is disclosed as a plausible, well-supported heuristic, not a
proof, consistent with `rules.md`'s "Supported plausible heuristics may
qualify." Unlike v1, this heuristic is now applied to a walk whose step
function and collision test agree on the state space (Section 1), so the
*structural* premise the heuristic needs (a single well-defined deterministic
map, whose iterates Floyd's algorithm actually tracks) is satisfied; what
remains disclosed as heuristic is only the random-mapping *statistics*
themselves, which is the standard and unavoidable disclosure in this
literature.

Under this heuristic, for a uniform random function on a set of size `r` and
a uniform random starting point, Flajolet-Odlyzko's random-mapping analysis
gives the rho-length `rho` (tail `lambda` plus cycle `mu`, i.e. the smallest
index at which a value repeats) expectation `E[rho] = sqrt(pi*r/2)` and tail
bound `Pr[rho > c*sqrt(r)] ~ exp(-c^2/2)` for the relevant range of `c`.
Floyd's algorithm detects the repeat at some index `i <= rho` (the first
common multiple of the cycle length `mu` that is `>= lambda` is at most
`lambda + mu = rho`), so running the walk for a fixed budget `T >=
c*sqrt(r)` iterations succeeds whenever `rho <= T`, with heuristic
probability at least `1 - exp(-c^2/2)`.

Choose `T = ceil(sqrt(pi*r/2))`, i.e. `c = sqrt(pi/2)`, matching the
literature's standard expected-time budget exactly (no extra safety padding
beyond rounding up to an integer). Then

```text
c^2/2 = pi/4 = 0.7853981633974483...
Pr[success] ~= 1 - exp(-pi/4) = 0.5440618722340038...
```

which exceeds the required `0.39` with margin `>= 0.15`.

Exact value of `T` for this target's `r`
(`0xffffffff00000000ffffffffffffffffbce6faada7179e84f3b9cac2fc632551`):

```text
T = 426480701091543621743215462307022616895   (129-bit integer, = ceil(sqrt(pi*r/2)))
```

computed in 200-decimal-digit precision and rounded up (never down) so that
`T` is a genuine upper bound on `sqrt(pi*r/2)`, not merely a rounded estimate
of it. This integer is unchanged from v1: the representation fix changes the
*per-step cost* (Section 3-4), not the number of steps, since the
random-mapping statistics are a property of the abstract state space, not of
which coordinate system implements it.

## 3. Word-operation ledger

Every primitive below is a from-first-principles schoolbook bound on scalar
AArch64 instruction-equivalents, depending only on the field word-size
`k = bit_length(p) = 256` and limb count `s = ceil(k/256) = 1`:

| Primitive | Bound (scalar AArch64 instruction-equivalents) |
| --- | ---: |
| Modular addition/subtraction `A` | `128*(s+1) = 256` |
| Base-field multiplication `M` | `k*(2*A+64) + 128*(s+1) = 147712` |
| Nonzero base-field inverse `I` | `2*k*(M+64) + 128*(s+1) = 75661568` |

For `A`: zero-extend to `s+1` limbs, add/subtract with carry/borrow, compare
against `p`, and make one conditional correction; six passes of at most 16
operations per limb plus `32*(s+1)` for comparison/selection/control. For
`M`: scan the `k` bits of the multiplier, two `A` calls and 64
bit-extraction/loop operations per bit, plus `128*(s+1)` for
initialization/output. `I` uses binary powering by `p-2`: at most `2*k`
multiplications plus 64 operations per bit. All instructions, including
memory transfers, are counted; multiplication/inversion are not unit-cost
primitives. No term in `A`, `M`, or `I` is assumed to cost zero.

**Affine point addition/doubling, `C`.** Return the other operand for
infinity; return infinity for opposite points; use slope
`lambda = (v-y)/(u-x)` for distinct `x`-coordinates or
`lambda = (3*x^2 + a)/(2*y)` for doubling (the nonzero `a = -3` term is
charged as one extra modular addition beyond the `a=0` case, below), with
`y=0` handled as infinity. Compute `x' = lambda^2 - x - u` and
`y' = lambda*(x-x') - y` modulo `p`. Negation is `(x, -y mod p)`.

```text
C = I + 16*M + 33*A + 4096
  = 75,661,568 + 16*147,712 + 33*256 + 4096
  = 75,661,568 + 2,363,392 + 8,448 + 4,096
  = 78,037,504
```

`16*M` and the base `32*A` bound every add/doubling case's multiplications
and ordinary modular additions/subtractions (slope numerator and
denominator, `x'`, `y'`, and the special-case checks); the 33rd `A` is the
one additional modular addition `3*x^2 + a` needs beyond `3*x^2` alone when
`a != 0`, i.e. exactly P-256's `a = -3`. The flat `4096` is a generous
control/branch reserve. `C` is used for every point operation in this
submission -- the main walk, table/verification scalar multiplications, and
precomputation -- with no distinction between addition and doubling, since
both fit under this single bound ("`C` covers every case").

**Per-Floyd-iteration overhead.** Beyond the three point operations (one
slow step, two fast steps), each Floyd iteration performs: scalar bookkeeping
(`c`, `d` updated for each of the three steps, `2*A` each); partition lookup
(`x mod k` and a table index for each of the three steps, bounded generously
at `512` each); and the final affine equality comparison of the two
`(x,y)` pairs (`2*A`):

```text
bookkeeping       = 3 * 2*A = 1,536
partition lookups = 3 * 512 = 1,536
equality compare  =     2*A =   512
control reserve   =           4,096
OVERHEAD          =           7,680

FLOYD_ITER = 3*C + OVERHEAD = 3*78,037,504 + 7,680 = 234,120,192
```

## 4. Total computation

| Component | Formula | Instruction-equivalents |
| --- | --- | ---: |
| Main walk (`T` Floyd iterations) | `T * FLOYD_ITER` | 99,845,123,326,419,295,854,884,988,416,888,483,668,841,640,960 |
| Table + random-start precomputation (`k=20` table points + 1 random start, 2 scalar mults each, `<= 2*256` point-ops per scalar mult) | `(20+1)*2*512*C` | 1,678,118,486,016 |
| Setup (decoding `Q`, profile constants, infinity check) | fixed reserve | 16,777,216 |
| Verification (`[x]P =? Q`, encoding/curve checks) | `4*256*C + 2^24` | 79,927,181,312 |
| Final recovery (`(d_{2i}-d_i)^{-1} mod r`, one inversion) | `I` | 75,661,568 |

Exact total `R` (every row summed with no reuse credit, each charged in full
exactly once, "all work included exactly once"):

```text
R = 99,847,743,623,846,802,298,896,978,732,688,899,773,937,949,952
```

The main walk term dominates every other term by more than 90 bits; the
precomputation, setup, verification and final-recovery rows are included for
completeness and auditability, not because they are competitive with the
main term.

`p256-ecdlp` fixes `C_div = 1000` as a pure normalization divisor (borrowed
from `secp256k1-ecdlp`, explicitly *not* a P-256 measurement; `rules.md`:
"Account for actual P-256 operations through their justified instruction
costs divided by 1,000"). This submission performs no operation equal to the
model's literal "batched incomplete affine, 6M" reference operation (every
point operation here uses full affine arithmetic including an inversion, the
opposite of that convention's batching), so the entire total `R` above is
"other reference-instruction equivalents," charged as `R/C_div` with no
separate `H` term:

```text
time_log2           = ceil_6dp( log2(R / 1000) )                     = 146.162638
preprocessing_log2  = ceil_6dp( log2((precompute+setup) / 1000) )     = 30.644212
```

(`precompute + setup = 1,678,118,486,016 + 16,777,216 = 1,678,135,263,232`;
this counts only the table/random-start construction phase that happens
before the main search, consistent with `classical-group-work-v2`'s
`preprocessing_log2` field.)

Both logarithms are rounded **up** to six decimal places; the integers above
remain the audit authority.

## 5. Memory

Peak storage holds: the current slow and fast canonical affine points
(`2 * 2 * 32` bytes), their `(c,d)` scalar pairs (`2 * 2 * 32` bytes), the
`k=20`-entry table of `(a_j, b_j, R_j)` (`20 * (32+32+64)` bytes for the two
scalars and the affine point), plus a 64 KiB reserve for code, loop state,
stack and the fixed field/curve constants:

```text
mem_bytes = 128 + 128 + 20*128 + 65536 = 68,352
memory_log2_bytes = ceil_6dp(log2(68352)) = 16.060696
```

This is `O(1)` in `r` (no table of size `sqrt(r)` or larger is ever
materialized), the central practical advantage of Floyd's algorithm over a
distinguished-points or full-table variant, and over a BSGS deterministic
baseline's exponential-byte requirement. Memory carries no scalar
contribution or tie-break under the scoring policy; it is reported for
completeness. `nonuniform_advice_log2_bytes = 0`: the table `R_j` is freshly
randomly generated by the attack from public `P, Q` each run (charged in
full in Section 4's precomputation row), not externally supplied, searched,
or reused advice.

## 6. Experiment (toy correctness check only)

`experiment.py` implements the identical high-level construction (table-based
r-adding walk in a single canonical state space, Floyd slow/fast pointers,
explicit rejection of the degenerate zero-information collision, linear
recovery of the secret) on a small additive group `Z_n` with `n` given by
the caller (via a JSON object `{"order": n}` on stdin, matching
`input_schema`; the result is written as a JSON object to stdout), standing
in for the elliptic-curve group purely so the *bookkeeping logic* can be
exhaustively exercised without elliptic-curve arithmetic. It is evidence
only at this tiny scope: it does not and cannot establish production curve
behavior, the random-mapping heuristic's validity at `r ~ 2^256`,
instruction costs, or memory bounds. Across 300 trials at `n` in `{97, 101,
1009, 10007, 65521, 104729}` with `k=20` (matching the production parameter)
and 50 seeds per order, 299 trials correctly recovered the secret, 1 trial
hit the explicitly-flagged degenerate collision and correctly reported
failure rather than a wrong answer, and zero trials returned an incorrect,
unflagged recovery. Unlike v1, there is now only one representation (`Z_n`
elements are already canonical), so this toy experiment cannot by itself
demonstrate the representation fix's relevance; it demonstrates only that
the shared table-walk/Floyd/recovery bookkeeping, now also used by the
corrected production construction, is logically sound.

## 7. Limitations and disclosed heuristics

- The random-mapping heuristic (Section 2) is standard throughout the
  Pollard's-rho literature but is not a theorem for this specific
  deterministic r-adding walk; it is disclosed, not hidden, and is supported
  by Teske's (2001) empirical study of exactly this walk family at
  `k >= 16-20`. Unlike v1, the heuristic is now applied to a walk whose step
  function and Floyd equality test share one well-defined state space
  (Section 1-2), which was the specific structural gap the v1 rejection
  identified; what remains heuristic is the random-mapping statistics
  themselves, standard throughout this literature.
- The degenerate zero-information collision (Section 1, Section 6) is
  disclosed and explicitly detected rather than silently mis-answered; its
  probability at cryptographic `r` and `k=20` is not quantified beyond
  "known to be negligible relative to the stated `0.39` threshold at this
  walk family's recommended parameters" (Teske 2001), which is weaker than a
  proof but is the standard level of justification given in the literature
  this construction is drawn from.
- This is a generic attack: it uses no P-256-specific structural weakness,
  matches the generic `O(sqrt(r))`-group-operation lower bound for the
  discrete-log problem in a generic group, and is intended as an honest,
  reviewable first baseline for this track, not a best-possible or
  state-of-the-art classical attack. The per-step cost here (one full affine
  inversion-based addition) is deliberately not the cheapest possible
  implementation; a tighter bound using Jacobian coordinates with a
  correctly-canonicalized collision test (e.g. periodic affine
  normalization, or a cross-multiplication equality test paired with a
  partition function proven invariant under the Jacobian scaling, neither of
  which is attempted here), or a pinned real measurement of P-256 field
  multiplication in place of the generic schoolbook bound reused here, are
  both expected to be achievable by a future submission and would not
  contradict anything claimed here.

## References

- J. Pollard, "Monte Carlo methods for index computation (mod p)",
  Math. Comp. 32 (1978).
- P. Flajolet, A. Odlyzko, "Random mapping statistics", EUROCRYPT '89
  (1990).
- P. van Oorschot, M. Wiener, "Parallel collision search with cryptanalytic
  applications", J. Cryptology 12 (1999).
- E. Teske, "On random walks for Pollard's rho method", Math. Comp. 70
  (2001).
- HAC (Menezes, van Oorschot, Vanstone), "Handbook of Applied Cryptography",
  Section 3.6 (generic discrete-log algorithms):
  https://cacr.uwaterloo.ca/hac/about/chap3.pdf
- The pinned `llm_verifier` package's `runner.py` (installed at
  `~/.venvs/llm-verifier`, revision `8c1f098875fae0750c29ecfd641f7c9fc53a0f41`)
  was read directly to confirm the experiment entrypoint's exact
  stdin/stdout contract after v1's mismatch; quoted in "What changed and
  why" above.

The needed construction and accounting are given in full above; review need
not fetch citations to reconstruct the correctness argument, cost ledger, or
heuristic justification.
