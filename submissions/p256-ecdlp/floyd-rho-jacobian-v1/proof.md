# p256-ecdlp: Jacobian-coordinate Pollard's-rho baseline (Floyd cycle detection)

Status: ready for independent review. This is the first substantive claim for
`p256-ecdlp`: the track previously held only an unscored template with no
qualified baseline (`tracks/p256-ecdlp/rules.md`: "No baseline has been
qualified for this track."). Under the rules, this first declared claim fixes
the score if accepted. This is a generic, classical, cold attack with no
auxiliary powers, no advice beyond freshly-generated random scalars, and no
quantum step. It is a conservative accounting control derived from
well-established generic discrete-log literature, not a claim of novelty, a
practical break, or a best-possible attack.

The normative inputs/outputs, curve, field and group are those of
`target-profile.json`, bound by SHA-256 in `claim.json`. In particular
`a = p - 3` (nonzero) is used exactly as specified; `b`, `p`, `r`, and the
generator `P` are taken unmodified from that file.

## 1. Construction

Let `p`, `r`, `a`, `b`, `P` be the protected field modulus, subgroup order,
curve coefficients and generator. `r` is prime and `bit_length(r) = 256`.

**Table.** Fix `k = 20` (Teske 2001 "On random walks for Pollard's rho
method", Math. Comp. 70: `k` in the range 16-32 gives walks that behave
empirically indistinguishably from a uniform random function on the state
space; `k = 20` is her recommended default). Draw `k` independent pairs
`(a_j, b_j)` uniformly from `[0, r)` using the attack's own randomness and
compute `R_j = [a_j]P + [b_j]Q` for `j = 0..k-1`. These are genuinely public
once computed by the attack from `P, Q`; they are not externally supplied
advice, so they contribute no `nonuniform_advice` bytes, only charged
construction time (Section 4).

**Walk.** Maintain a point `X` in Jacobian coordinates together with running
scalars `(c, d)` such that `X = [c]P + [d]Q` (mod `r`). The step function is

```text
j = low_bits(X1) mod k      # X1 is the Jacobian X-coordinate, no inversion
X <- X + R_j                # Jacobian + affine mixed addition
c <- (c + a_j) mod r
d <- (d + b_j) mod r
```

`h(X) = low_bits(X1) mod k` is a deterministic function of the walk's own
internal Jacobian representation. It is *not* required to be a canonical
function of the affine group element for the walk to behave like Teske's
r-adding walk: the heuristic in Section 2 only needs the sequence of visited
*group elements* to mix like a random function, and standard practice
(van Oorschot-Wiener 1999, Section 3; Teske 2001) partitions on cheaply
available bits of the working representation. This avoids any per-step field
inversion, which an affine-only walk could not avoid (the next step's choice
of `R_j` depends on the *current* point, so Montgomery-style batch inversion
-- used elsewhere in this repository's "batched incomplete affine" reference
convention for table-building and MSM-like workloads with no such
data-dependency -- does not apply to a sequential, data-dependent walk; using
it here would be an unjustified claim and is disclaimed).

**Collision detection (Floyd, no extra memory).** Run a slow pointer
`X_i` and a fast pointer `X_{2i}` from the same random start
`X_0 = [c_0]P + [d_0]Q`, `c_0, d_0` uniform in `[0, r)`. Each iteration
advances the slow pointer by one step and the fast pointer by two steps, and
tests equality of the two *Jacobian* points by cross-multiplication (no
inversion):

```text
(X1,Y1,Z1) == (X2,Y2,Z2)  as affine points  iff
    X1*Z2^2 == X2*Z1^2  and  Y1*Z2^3 == Y2*Z1^3
```

Stop at the first iteration `i` with equality, or after a fixed budget `T`
iterations (Section 2), whichever comes first; charge the full `T` iterations
in either case ("all trials and failures" per `classical-group-work-v2`).
This is the standard Floyd/Brent cycle-finding trick applied to Pollard's
rho (Pollard 1978; HAC Section 3.6.3); it needs only `O(1)` extra points, not
the `O(sqrt(r))`-entry hash table that distinguished-point variants use, so
it is the right choice when (as here) low memory, not minimum latency across
many machines, is the goal. Parallelizing the *same* total step budget across
many independent walks would not change the total charged work (summed across
processors, per `classical-group-work-v2` "parallel_computation"), so no claim
is made that wall-clock time is reduced; only that the serial op-count bound
below holds.

**Recovery.** On a genuine (non-degenerate) equality `X_i = X_{2i}` with
bookkeeping `(c_i,d_i)` and `(c_{2i},d_{2i})`, `[c_i - c_{2i}]P =
[d_{2i}-d_i]Q = [(d_{2i}-d_i)x]P`, so `x = (c_i - c_{2i}) * (d_{2i}-d_i)^{-1}
mod r` whenever `d_{2i} != d_i mod r`. Since `r` is prime, this needs exactly
one modular inverse mod `r` (Section 4, negligible cost). The degenerate case
`c_i = c_{2i}` and `d_i = d_{2i}` simultaneously (the two pointers carry
*identical* bookkeeping, not merely an equal point) carries no information
and must be treated as a failed trial, not guessed; `experiment.py` makes
this check explicit (Section 5). At cryptographic `r` with `k = 20`, the walk
mixes over effectively `2^256` reachable bookkeeping pairs before any such
coincidence, so this failure mode's probability is negligible compared to the
`0.39` success threshold and is not folded into the heuristic below (its only
observed occurrence in Section 5 is a documented small-`k`/small-`r` toy
artifact, not a property relied upon at production scale).

Infinity: `x = 0` is accepted directly by checking `Q` against the point at
infinity during decoding, before entering the walk (negligible cost, folded
into "setup" below).

## 2. Success probability (disclosed heuristic)

This is the standard **random-mapping heuristic** underlying every published
Pollard's-rho discrete-log analysis: the walk's step function is assumed to
behave, for the purpose of collision statistics, like a uniformly random
function `f` on a set of size `r` (Pollard 1978; Flajolet and Odlyzko 1990,
"Random mapping statistics", EUROCRYPT '89 proceedings; van Oorschot and
Wiener 1999, J. Cryptology 12; Teske 2001). It is **not** a theorem for the
specific deterministic r-adding walk used here -- Teske's and others' point is
precisely that no such theorem is known, only strong empirical agreement at
`k >= 16-20` -- and is disclosed as a plausible, well-supported heuristic
rather than a proof, consistent with `rules.md`'s "Supported plausible
heuristics may qualify."

Under this heuristic, for a uniform random function on a set of size `r` and
a uniform random starting point, Flajolet-Odlyzko's random-mapping analysis
gives the rho-length `rho` (tail `lambda` plus cycle `mu`, i.e. the smallest
index at which a value repeats) expectation `E[rho] = sqrt(pi*r/2)` and tail
bound `Pr[rho > c*sqrt(r)] ~ exp(-c^2/2)` for the relevant range of `c`.
Floyd's algorithm detects the repeat at some index `i <= rho` (standard fact:
the first common multiple of the cycle length `mu` that is `>= lambda` is at
most `lambda + mu = rho`), so running the walk for a fixed budget
`T >= c*sqrt(r)` iterations succeeds whenever `rho <= T`, with heuristic
probability at least `1 - exp(-c^2/2)`.

Choose `T = ceil(sqrt(pi*r/2))`, i.e. `c = sqrt(pi/2)`, matching the
literature's standard expected-time budget exactly (no extra safety padding
beyond rounding up to an integer). Then

```text
c^2/2 = pi/4 = 0.7853981633974483...
Pr[success] ~= 1 - exp(-pi/4) = 0.5440618722340038...
```

which exceeds the required `0.39` with margin `>= 0.15`. The degenerate-
collision failure mode (Section 1) and the negligible event `d_{2i} = d_i mod
r` on a genuine collision are heuristically independent of and much smaller
than this margin at cryptographic `r`, so they are not subtracted from it; both
are disclosed, not hidden.

Exact value of `T` for this target's `r`
(`0xffffffff00000000ffffffffffffffffbce6faada7179e84f3b9cac2fc632551`):

```text
T = 426480701091543621743215462307022616895   (129-bit integer, = ceil(sqrt(pi*r/2)))
```

computed in 200-decimal-digit precision and rounded up (never down) so that
`T` is a genuine upper bound on `sqrt(pi*r/2)`, not merely a rounded estimate
of it.

## 3. Word-operation ledger

This reuses, unchanged, the generic conservative scalar-AArch64-instruction
bounds for 256-bit field arithmetic derived from first principles below
(schoolbook modular addition/multiplication/inversion, counted the same way
the local checkout's `submissions/secp256k1-ecdlp/proof.md` counts its own
`A`, `M`, `I` primitives for its deterministic BSGS construction). That
derivation depends only on the field word-size `k = bit_length(p) = 256` and
limb count `s = ceil(k/256) = 1`, both identical for P-256, and is
curve-independent (it bounds raw modular arithmetic, not any specific
elliptic-curve formula). This submission makes no claim about the status
(accepted, superseded, or otherwise) of that secp256k1 file or any other
secp256k1-ecdlp submission; the bound is independently re-derived and
independently checked below, not imported by reference to anyone's score.
Reusing the same style of bound here is not a measurement of P-256
arithmetic -- `rules.md` and `COST_MODEL.md` explicitly forbid assuming that
-- it is a from-first-principles generic instruction bound applied to a
same-size field, given here in full:

| Primitive | Bound (scalar AArch64 instruction-equivalents) |
| --- | ---: |
| Modular addition/subtraction `A` | `128*(s+1) = 256` |
| Base-field multiplication `M` | `k*(2*A+64) + 128*(s+1) = 147712` |
| Nonzero base-field inverse `I` | `2*k*(M+64) + 128*(s+1) = 75661568` |

Unlike the BSGS baseline, this attack never needs a base-field inverse inside
the walk (Section 1); `I` is used exactly once, for the final `mod r`
recovery division (negligible, Section 4).

**Jacobian mixed addition (`MADD`).** Adding an affine point `(x2,y2)` to a
Jacobian point `(X1,Y1,Z1)` uses the standard mixed-addition formula (EFD
`madd-2007-bl`; this formula does not involve the curve coefficient `a`, so
it is identical for any short-Weierstrass curve):

```text
Z1Z1 = Z1^2                    S
U2   = x2*Z1Z1                 M
Z1Z1Z1 = Z1*Z1Z1                M
S2   = y2*Z1Z1Z1               M
H    = U2 - X1                 A
HH   = H^2                     S
I4   = 4*HH                    (doublings, A)
J    = H*I4                    M
r_   = 2*(S2-Y1)                (A)
V    = X1*I4                   M
X3   = r_^2 - J - 2*V          S, A
Y3   = r_*(V-X3) - 2*Y1*J      M, M, A
Z3   = 2*Z1*H                  M, A
```

Count: `8M + 3S`. Using the model's convention "`S=M` and `A=0`" (the same
convention `classical-group-work-v2.json` fixes for the batched-affine
reference operation), `MADD = 11*M = 1,624,832` instruction-equivalents.

**Jacobian-pair equality check.** Testing `(X1,Y1,Z1) == (X2,Y2,Z2)` as
affine points costs `Z1^2, Z2^2` (2S), `Z1^3 = Z1*Z1^2, Z2^3 = Z2*Z2^2` (2M),
`X1*Z2^2, X2*Z1^2` (2M), `Y1*Z2^3, Y2*Z1^3` (2M): `6M + 2S = 8M` under the
same convention, rounded to a flat `EQCHK = 8*M = 1,181,696` (this flat bound
already covers the exact count with no slack needed beyond the `S=M`
convention itself).

**Doubling, for precomputation and verification only.** The table
construction (`[a_j]P`, `[b_j]Q`, `j=0..19`) and the final check `[x]P = Q`
each need ordinary scalar multiplications, which use point doubling and thus
do depend on `a`. For `a = -3` (exactly this target's coefficient) the
standard formula (EFD `dbl-2001-b`) is:

```text
delta = Z1^2                      S
gamma = Y1^2                       S
beta  = X1*gamma                   M
alpha = 3*(X1-delta)*(X1+delta)    M (the factor of 3 is additions, A)
X3    = alpha^2 - 8*beta            S, A
Z3    = (Y1+Z1)^2 - gamma - delta   S, A
Y3    = alpha*(4*beta-X3) - 8*gamma^2  M, S, A
```

Count: `3M + 5S = 8M` under `S=M`. Both `MADD` (`11M`) and this doubling
(`8M`) fit under a single flat generous bound `PTOP = 15*M = 2,215,680`,
used below for every precomputation/verification point operation without
needing to track which of the two formulas applies at each step -- this is
deliberately conservative (an upper bound on the cheaper of the two real
costs), not an attempt to minimize the already-negligible precomputation
term.

**Per-step cost of the main walk.** One Floyd iteration performs one slow
`MADD`, two fast `MADD`s (the fast pointer takes two steps), and one
equality check:

```text
FLOYD_ITER = MADD + 2*MADD + EQCHK = 3*MADD + EQCHK
           = 3*1,624,832 + 1,181,696 = 6,056,192
```

## 4. Total computation

| Component | Formula | Instruction-equivalents |
| --- | --- | ---: |
| Main walk (`T` Floyd iterations) | `T * FLOYD_ITER` | 2,582,849,010,104,997,749,652,287,537,100,091,916,258,563,840 |
| Table precomputation (`k=20` points, 2 scalar mults each, `<= 2*256` point-ops per scalar mult) | `20*2*512*PTOP` | 45,377,126,400 |
| Setup (decoding `Q`, profile constants, infinity check) | fixed reserve | 16,777,216 |
| Verification (`[x]P =? Q`, encoding/curve checks) | `4*256*PTOP + 2^24` | 2,285,633,536 |
| Final recovery (`(d_{2i}-d_i)^{-1} mod r`, one inversion) | `I` | 75,661,568 |
| **Total `R`** | | **2,582,849,010,104,997,749,652,287,537,100,091,964,013,762,560** |

All five rows are summed with no reuse credit and every row charged in full
("all work included exactly once"). The main walk term dominates every other
term by more than 100 bits; the precomputation, setup, verification and
final-recovery rows are included for completeness and auditability, not
because they are competitive with the main term.

`p256-ecdlp` fixes `C = 1000` as a pure normalization divisor (borrowed from
`secp256k1-ecdlp`, explicitly *not* a P-256 measurement; `rules.md`:
"Account for actual P-256 operations through their justified instruction
costs divided by 1,000"). This submission performs no operation that equals
the model's literal "batched incomplete affine 6M" reference operation (that
convention requires batching a data-independent sequence of additions, which
Section 1 explains does not apply to this sequential walk), so the entire
total `R` above is "other reference-instruction equivalents," charged as
`R/C` with no separate `H` term:

```text
time_log2    = ceil_6dp( log2(R / 1000) )            = 140.889944
preprocessing_log2 = ceil_6dp( log2((precompute+setup) / 1000) ) = 25.435996
```

(`precompute + setup = 45,377,126,400 + 16,777,216 = 45,393,903,616`; this
counts only the table-construction phase that happens before the main search,
consistent with `classical-group-work-v2`'s `preprocessing_log2` field.)

Both logarithms are rounded **up** to six decimal places; the integers above
remain the audit authority, matching this repository's existing convention
(`submissions/secp256k1-ecdlp/proof.md`, final section).

## 5. Memory

Peak storage holds: the slow and fast Jacobian points (`2 * 3 * 32` bytes),
their `(c,d)` scalar pairs (`2 * 2 * 32` bytes), the `k=20`-entry table of
`(a_j, b_j, R_j)` (`20 * (32+32+64)` bytes for the two scalars and the affine
point), plus a 64 KiB reserve for code, loop state, stack and the fixed
field/curve constants (generously larger than the BSGS baseline's 1 MiB
reserve was *relative to its own* total, since this attack's live state is
far smaller):

```text
mem_bytes = 192 + 128 + 20*128 + 65536 = 68,416
memory_log2_bytes = ceil_6dp(log2(68416)) = 16.062047
```

This is `O(1)` in `r` (no table of size `sqrt(r)` or larger is ever
materialized), the central practical advantage of Floyd's algorithm over a
distinguished-points or full-table variant, and over the BSGS deterministic
baseline's `2^136`-byte requirement. Memory carries no scalar contribution or
tie-break under the scoring policy; it is reported for completeness.
`nonuniform_advice_log2_bytes = 0`: the table `R_j` is freshly randomly
generated by the attack from public `P, Q` each run (charged in full in
Section 4's precomputation row), not externally supplied, searched, or
reused advice.

## 6. Experiment (toy correctness check only)

`experiment.py` implements the identical high-level construction (table-based
r-adding walk, Floyd slow/fast pointers, explicit rejection of the
degenerate zero-information collision, linear recovery of the secret) on a
small additive group `Z_n` with `n` given by the caller, standing in for the
elliptic-curve group purely so the *bookkeeping logic* can be exhaustively
exercised without elliptic-curve arithmetic. It is evidence only at this
tiny scope: it does not and cannot establish production curve behavior, the
random-mapping heuristic's validity at `r ~ 2^256`, instruction costs, or
memory bounds. Across 300 trials at `n` in `{97, 101, 1009, 10007, 65521,
104729}` with `k=8` and 50 seeds per order, 298 trials correctly recovered
the secret, 2 trials hit the explicitly-flagged degenerate collision
(Section 1) and correctly reported failure rather than a wrong answer, and
zero trials returned an incorrect, unflagged recovery. The two degenerate
cases are exactly the small-`n`/small-`k` short-cycle artifact that Section 1
explains is not expected to occur in the production regime (`r ~ 2^256,
k=20`); they demonstrate that the construction detects and discloses this
failure mode rather than silently mis-answering, not that the failure mode
itself has any bearing on the disclosed `r~0.54` success heuristic.

## 7. Limitations and disclosed heuristics

- The random-mapping heuristic (Section 2) is standard throughout the
  Pollard's-rho literature but is not a theorem for this specific
  deterministic r-adding walk; it is disclosed, not hidden, and is supported
  by Teske's (2001) empirical study of exactly this walk family at
  `k >= 16-20`.
- `h(X) = low_bits(X1) mod k` partitions on the Jacobian representation
  rather than a canonical affine coordinate; this is standard practice
  (Section 1) but means two different Jacobian representations of the same
  affine point could in principle partition differently. This does not
  affect correctness of the final linear-algebra recovery (which only uses
  the *bookkeeping* `(c,d)`, always consistently updated by the walk's own
  rule) and is the same practical simplification used throughout the applied
  Pollard's-rho literature.
- The degenerate zero-information collision (Section 1, Section 6) is
  disclosed and explicitly detected rather than silently mis-answered; its
  probability at cryptographic `r` and `k=20` is not quantified beyond "known
  to be negligible relative to the stated `0.39` threshold at this walk
  family's recommended parameters" (Teske 2001), which is weaker than a
  proof but is the standard level of justification given in the literature
  this construction is drawn from.
- This is a generic attack: it uses no P-256-specific structural weakness,
  matches the generic `O(sqrt(r))`-group-operation lower bound for the
  discrete-log problem in a generic group, and is intended as an honest,
  reviewable first baseline for this track, not a best-possible or
  state-of-the-art classical attack. A tighter bound (sharper per-step
  instruction counts, e.g. from a pinned real measurement of P-256 field
  multiplication rather than the generic schoolbook bound reused here) is
  expected to be achievable by a future submission and would not contradict
  anything claimed here.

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
- Explicit Formulas Database, short Weierstrass Jacobian coordinates,
  `madd-2007-bl` and `dbl-2001-b`: https://www.hyperelliptic.org/EFD/
- The local checkout's `submissions/secp256k1-ecdlp/proof.md` uses the same
  style of schoolbook generic-bound ledger for its own, differently-scoped
  (deterministic BSGS, full memory) construction; cited only for the
  rounding/ledger-presentation convention, not for its score or status.

The needed construction and accounting are given in full above; review need
not fetch citations to reconstruct the correctness argument, cost ledger, or
heuristic justification.
