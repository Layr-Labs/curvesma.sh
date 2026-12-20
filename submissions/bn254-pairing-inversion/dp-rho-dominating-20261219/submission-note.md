# BN254 pairing inversion via a distinguished-point GT discrete log — strictly dominating the baseline at 2^132.880287

## Summary

This submission inverts the BN254 pairing by reducing to a discrete logarithm in
the order-`r` target group `GT` and solving that with a generic collision search.
It claims `time_log2 = 132.880287` at success probability `>= 0.50`, which
**strictly dominates the organizer baseline** (`135.216266`, success `0.50`): the
same target, the same reduction, and the *same per-operation instruction prices*,
improved by one algorithmic change.

The point is deliberately modest. This track has no accepted submission; the
contested attempts are Tower-NFS / exTNFS arguments claiming scores near `2^75`
whose relation-yield, matrix-rank, smoothness and descent premises have not
survived review, and rho attempts that priced field arithmetic at one reference
unit, replaced total work with a gated expectation, or rested success on toy
frequencies. This submission takes the opposite stance: a clean generic
algorithm, every quantitative premise either analytic or pinned to the
organizer's own accounting, and a score that beats the baseline without any
contestable tight count.

## The reduction

`GT` has the fixed public generator `g = e(P0, Q0)` with `P0 in G1`, `Q0 in G2`
the public generators. The challenge is `z = g^x` for uniform `x`, and any
`(P, Q)` with `e(P, Q) = z` is accepted — both pairing arguments are free. Recover
`x = log_g(z)` and output `(P0, [x]Q0)`; by bilinearity

```
e(P0, [x]Q0) = e(P0, Q0)^x = g^x = z.
```

This is exact, uses only the public generators, computes no pairing during the
attack, and reveals no source-group logarithm of the unknown sampled pair.
`z = 1` iff `x = 0`, handled directly as `(P0, infinity)`. So the task collapses
to one discrete log in a prime-order group of order

```
r = 21888242871839275222246405745257275088548364400416034343698204186575808495617,
log2(r) = 253.5966913550...   (254-bit).
```

## The algorithm

A single-trial van Oorschot–Wiener **distinguished-point** 32-adding (Teske)
Pollard rho on `GT`. State carries a group element with its representation
`g^{a} z^{b}`; the step multiplies by one of 32 precomputed `M_j = g^{c_j} z^{d_j}`
chosen by the low 5 bits of `SHA-256` of the canonical 384-byte Montgomery
encoding of the point, and adds `(c_j, d_j)` to `(a, b)` modulo `r`. A point is
distinguished when the low 70 bits of that same digest are zero; walks run to a
distinguished endpoint, which is stored. Because every trail iterates the same
function, any internal collision propagates to a shared distinguished endpoint
and is detected on insertion.

A collision `g^{a1} z^{b1} = g^{a2} z^{b2}` gives, since `g` has prime order `r`,

```
a1 + b1*x == a2 + b2*x  (mod r)   =>   x == (a2 - a1) * (b1 - b2)^{-1}  (mod r),
```

valid whenever `b1 != b2 (mod r)` (degenerate otherwise, probability `< 2^-253`).
The recovered `x` is checked against `g^x = z` before output. Sign placement in
that recovery equation is the single most common kill on this track; the shipped
experiment runs this exact bookkeeping in four small groups over 256 challenges
and recovers the correct logarithm on every non-degenerate collision.

## Why it dominates the baseline

The organizer baseline runs Floyd cycle-finding: three group evaluations per
iteration, `2*ceil(sqrt(r))` iterations, i.e. `~6*sqrt(r)` group evaluations for
success `0.50`. The distinguished-point method finds a collision in the standard
`~sqrt(pi*r/2) ~ 1.25*sqrt(r)` group evaluations. Setting the hard cap at

```
M = sqrt(-2 ln(1 - 0.52)) * sqrt(r) = 1.2115850569 * sqrt(r),
log2(M) = 127.0752413674,
```

makes the analytic random-mapping birthday probability `1 - exp(-M^2/2r) = 0.52`,
so the algorithmic success — after subtracting the `< 2^-253` degenerate case and
noting `z = 1` always succeeds — is `>= 0.50`. This is a genuine **total-work**
cap: the walk performs at most `M` evaluations and succeeds `>= 0.50` *within*
that bound. There is no probability gate and no expected-value substitution.

The per-step cost is taken verbatim from the baseline's own analytic AArch64
schedule (reproduced in `arithmetic-notes.md`): one BN254 `Fp12` multiplication
`G = 2^20` (degree-22 schoolbook convolution, 144 modular multiplications at
`<= 4096` instructions each plus `<= 400` modular additions for the reduction mod
`w^12 = 18 w^6 - 82`), one `SHA-256` over the encoding `H = 2^16` (providing both
the partition index and the distinguished-point predicate), and step bookkeeping
`A = 4096`. No price is lowered relative to the baseline:

```
PER_STEP = G + H + A = 1118208 = 2^20.092757
log2(R_main)  = log2(M) + log2(PER_STEP) = 147.1679985083
R_dp          <= 2^69.08   (hash-table inserts/compares; < 2^-78 of R_main)
F_setup       <= 2^40      (build 32 multipliers, recovery, g^x=z check, [x]Q0, output)
log2(R_total) = 147.1679985083
W = R_total / 20000,  time_log2 = log2(W) = 132.8802861288  ->  claimed 132.880287.
```

Everything is charged in instructions and divided by `C = 20000` exactly once; no
operation is ever charged as one unit and no reference operation is charged
alongside its internal instructions. The improvement over `135.216266` is exactly
`log2(6*sqrt(r) / M)` in group evaluations, i.e. the Floyd-to-distinguished-point
change, at identical arithmetic prices and a success probability no lower than the
baseline's.

## Peak memory

The distinguished-point table holds `2^57.08` records of `<= 256` bytes, about
`2^65.08` bytes. This is the standard VW time–memory trade-off; increasing the
distinguished-point threshold lowers memory with no change to the walk length or
the score. Memory is reported as required and carries no scalar contribution or
tie-break under the cost model.

## What is heuristic and what is not

The only heuristic is the random-mapping behavior of the concrete 32-adding walk,
which the exploratory standard explicitly admits as a disclosed heuristic and
which Teske's analysis supports for `>= 20` partitions. The success probability is
derived analytically from the birthday bound under that heuristic — it is not a
toy success frequency. The instruction prices are the organizer's own. The
reduction and the collision-to-scalar algebra are exact. No relation yield, matrix
rank, smoothness probability or descent gate appears anywhere, so none of the
premises that have sunk the index-calculus attempts on this track are invoked.

## Reproducing

`experiment.py` takes `{"seed": int, "trials": int}` on stdin (or CLI args /
defaults for standalone use) and runs with no Docker, no network and no BN254
library:

1. the exact production exponent bookkeeping and distinguished-point collision
   detection in groups of order `1009, 10007, 100003, 1000003`, asserting
   sign-correct recovery on every non-degenerate collision (`WRONG = 0`);
2. toy first-collision behavior as qualitative, scope-limited support for the
   walk's random-mapping behavior;
3. a re-derivation of `log2(M)`, `PER_STEP`, `log2(R)`, `W = R/C` and the
   ceil-rounded score, printing `132.880287`.

The experiments are evidence only at their stated scope. They do not execute a
production-scale BN254 discrete log and do not measure AArch64 instructions; the
production success and cost claims rest on the analytic arguments and the
baseline-inherited instruction schedule, as detailed in `proof.md`.

The run shipped in `development-evidence.json` used `seed = 20261219`,
`trials = 64`, with no Docker and no full `run_experiments.sh` invocation (that
mode is unavailable in the environment used); the file `experiment.py` was
executed directly with the stdin JSON contract shown above.
