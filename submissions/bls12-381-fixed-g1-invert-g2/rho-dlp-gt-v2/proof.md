# BLS12-381 fixed-G1 pairing inversion into G2: generic GT discrete-log baseline

This is a concrete, generic Pollard-rho baseline for fixed-argument pairing
inversion on the protected BLS12-381 target. It is **not** a best-known
finite-field attack, a novelty claim, a practical break, or a security-bit
estimate. Its work bound is analytic and its success justification uses the
standard, explicitly disclosed Pollard-rho random-walk heuristic, supported by
the included small-group experiments. This submission seeks the protected
exploratory `plausible_not_refuted` standard, not formal proof certification.
No prior result is assumed accepted.

The scored algorithm is a **single-walk, store-all-states** Pollard rho: every
visited group element is stored, so the first repeated state is detected at the
step it occurs (no cycle-finding, no detection delay, no distinguished points).
This is exactly the algorithm the included experiments execute. Its only large
resource is memory, which carries no score under the cost model; its memory
bound is nonetheless unconditional (at most `N+1` states are ever generated).

The sole scored quantity is `time_log2 = log2(W)`, the base-2 logarithm of the
total classical computation in target-group-operation equivalents, where one
reference operation is one dense `blst` Fp12 multiplication (`C = 20,000` scalar
AArch64 instruction equivalents), per `tracks/docs/COST_MODEL.md` and
`tracks/classical-group-work-v2.json`. The submitted bound is

    time_log2 = 127.763617.

## 1. Problem and reduction to a discrete logarithm in GT

The challenge supplies a nonidentity `P` in `G1` and a target `z` in `GT`, and
asks for `Q` in `G2` with `e(P,Q) = z`, for the fixed supplied `P`. The pinned
pairing is `e(P,Q) = pairing(Q,P,final_exponentiate=True)` (`py_ecc` v8.0.0,
optimized BLS12-381), a nondegenerate bilinear map onto the order-`r` group
`GT`, with `r` the protected 255-bit subgroup order

    r = 0x73eda753299d7d483339d80809a1d80553bda402fffe5bfeffffffff00000001.

Fix the public generator `Q0` of `G2` from `target-profile.json`. For a fixed
nonidentity `P`, the map `phi_P : G2 -> GT`, `Q |-> e(P,Q)`, is a group
isomorphism: it is a homomorphism by bilinearity, both groups are cyclic of
prime order `r`, and it is nontrivial because `P != O` and the pairing is
nondegenerate, hence injective and therefore bijective. Consequently a unique
`Q` exists for every `z`, and `Q = phi_P^{-1}(z)`.

Set the GT base

    g := e(P, Q0).

Because `phi_P` is an isomorphism and `Q0` generates `G2`, `g` generates `GT`
(equivalently, writing the challenge's sampling `P = [b]P0`, `g = e(P0,Q0)^b`
with `b` in `[1,r-1]`, and `e(P0,Q0)` is an order-`r` generator, so `g` has
order `r`). Therefore there is a unique `a` in `[0,r)` with

    z = g^a,

namely `a = log_g z`, the discrete logarithm of `z` to base `g` in `GT`. Given
`a`, bilinearity yields

    e(P, [a]Q0) = e(P, Q0)^a = g^a = z,

so **`Q = [a]Q0` is a valid answer**, lies in the order-`r` subgroup `G2`
(it is an integer multiple of `Q0`), and satisfies `[r]Q = O`. This is exactly
the admissible approach named in `rules.md` ("solve `z = e(P,Q0)^a` in GT and
return `Q = [a]Q0`"); below its complete work and success are justified. For the
included identity target `z = 1` we have `a = 0` and return `Q = O` (infinity),
which the profile accepts exactly when `z = 1`.

The attack thus consists of: (i) one setup pairing to form `g`; (ii) a discrete
logarithm `a = log_g z` in the order-`r` group `GT`; (iii) one `G2` scalar
multiplication to output `Q = [a]Q0`. Steps (i) and (iii) are negligible (Sec.
5); the cost is dominated by (ii).

## 2. The discrete-logarithm algorithm (single-walk, store-all Pollard rho)

`GT` is a cyclic group of prime order `r` whose group operation is a dense Fp12
multiplication — **the reference operation of this track**. We solve
`a = log_g z` with a standard additive-walk Pollard rho whose every state is
stored, so collision detection is immediate.

**Increments.** Sample `L = 1024` independent uniform pairs
`(c_j, d_j)` in `[0,r) x [0,r)` and form the fixed group elements
`M_j = g^{c_j} * z^{d_j}` for `j = 0,...,L-1`. Sample a fresh start
`(a_0, b_0)` and `Y_0 = g^{a_0} * z^{b_0}`.

**State and step.** A state is a triple `(Y, a, b)` maintaining the invariant
`Y = g^a * z^b`. A balanced partition `part : GT -> {0,...,L-1}` maps the
element to one bucket. One step is

    j = part(Y)
    (Y, a, b) <- (Y * M_j, (a + c_j) mod r, (b + d_j) mod r),

i.e. exactly **one dense Fp12 multiplication** `Y * M_j` plus two scalar
additions modulo `r`. The invariant holds initially and is preserved by each
step.

**Store-all collision detection (immediate).** Maintain a hash index from the
canonical encoding of each visited state to its labels `(a,b)`. Run at most

    N = ceil((6/5) * ceil(sqrt(r)))      (>= 1.2 * sqrt(r))

steps; at each step, after computing the new `Y`, look it up. The **first** step
whose `Y` equals a previously stored value is the first repeated state, detected
at that exact step `<= N`. There is no cycle-finding, no distinguished-point
sampling, and no detection delay: detection and the budget cutoff coincide.
`rho.py` is the executable reference for this loop and recovery, and
`experiment.py` executes precisely this store-all detection.

**Recovery.** At the first repeat `Y_i = Y_j` (`i < j <= N`) with stored labels
`(a_i, b_i)` and `(a_j, b_j)`, the invariant gives
`g^{a_i} z^{b_i} = g^{a_j} z^{b_j}`, i.e. `g^{a_i - a_j} = z^{b_j - b_i}`. With
`z = g^a`,

    (a_i - a_j) = a * (b_j - b_i)   (mod r).

If `b_j - b_i != 0 mod r` (the non-degenerate case), then since `r` is prime

    a = (a_i - a_j) * (b_j - b_i)^{-1}   (mod r).

Compute `a`, then **verify** `g^a = z` before output; a verification failure is
counted as a failed trial, never an accepted wrong answer. Output
`Q = [a]Q0` (or `O` when `a = 0`). There is no hidden restart, uncharged
amplification, or amortization: one bounded trial of at most `N` steps.

## 3. Success probability (>= 0.39 required)

The challenge draws `P` uniform over nonidentity `G1` and `z` independently
uniform over `GT`. Then `g = e(P,Q0)` is a uniformly random generator of `GT`
and `a = log_g z` is uniform in `[0,r)`; the identity target `z = 1` (`a = 0`)
occurs with probability `1/r` and is solved directly. Pollard rho is a generic
algorithm whose behaviour depends on its fresh coins (start, increments,
partition) and not on the specific instance, so the success analysis below
holds for the uniform instance distribution and fresh coins jointly.

**Collision probability (disclosed heuristic).** Model the step map
`f : Y |-> Y * M_{part(Y)}` as a uniformly random function on the `r` group
elements (the standard Pollard-rho heuristic). Before the first repeat the
iterates `Y_0, Y_1, ...` are pairwise distinct, and under the random-function
model each new iterate is uniform over the remaining values, so the first
repeat time `T = mu + lambda` (tail plus cycle length) satisfies the birthday
law

    P(T > t) = prod_{i=1}^{t} (1 - i/r) ≈ exp(-t^2 / (2r)).

Because store-all detects at exactly the step of the first repeat, the event
"first repeat occurs within the `N`-step budget" is exactly the event
"a collision is detected before the cutoff". Hence with `N >= 1.2 sqrt(r)`,

    P(detected collision within N) ≈ 1 - exp(-N^2 / (2r)) >= 1 - exp(-(1.2)^2/2)
                                   = 1 - exp(-0.72) = 0.5132.

**Non-degeneracy (exact, 1/r).** Fix the instance's true `a` (not given to the
algorithm) and condition on the partition trajectory, the salt, the increment
logarithms `s_j = c_j + a*d_j mod r`, and the start logarithm
`s_0 = a_0 + a*b_0 mod r`. Conditional on these, each `d_j` remains independent
uniform modulo `r` (for every `d_j` there is a unique `c_j` realising the fixed
`s_j`), and the group walk and the selected first repeat depend only on the
`s_j`, `s_0` and the partition, not on the residual `d_j`. At a repeat between
times `i` and `j` the label difference `b_j - b_i` equals a sum
`sum_k n_k d_k mod r` with nonnegative counts summing to `j - i`, `0 < j-i <= N
< r`, so at least one `n_k` is nonzero modulo `r`. A nonzero integer combination
of independent uniform field elements is uniform, so `P(b_j - b_i = 0) = 1/r`
exactly. Bounded rejection sampling of the scalars is uniform on acceptance and
fails with negligible probability (a 255-bit draw accepts with probability
`r/2^255 > 0.45`; `O(L)` scalars each with up to 128 draws give failure
probability `< 2^-100`).

**r-adding deviation and the empirical check.** A real `L`-adding walk is not a
perfectly random map. By Teske's analysis of `r`-adding walks the collision
statistics approach the random-map model as `L` grows and are essentially ideal
for `L` in the low hundreds, independently of group size. `experiment.py` runs
the exact store-all algorithm with the production `L = 1024` on prime groups of
order `10^5, 10^6, 10^7` at the production budget rule `N = ceil(1.2 sqrt(q))`
and observes success fractions `0.54, 0.47, 0.50` (seed 20261204, 300 trials
each): flat in group size and matching the heuristic `0.513`. This is
statistical evidence at the experiments' actual scope, not a proof of the
probability at `r`; the extrapolation to `r ≈ 2^255` and to GT is the explicitly
disclosed heuristic. The large margin between the modelled `0.513` and the
required `0.39` is intentional: even a substantial pessimistic correction to the
collision model leaves success above `0.39`.

Combining, the one-trial success probability is at least
`0.513 * (1 - 1/r) - 2^-100 >= 0.50`, comfortably above the required `0.39`.
The declared success lower bound is **0.50** (exploratory, heuristic-supported).

## 4. Computation bound and score

The cost model charges `W = H + R/C`, where `H` counts reference operations
(dense Fp12 multiplications, one unit each) and `R` counts other scalar
instructions, each contributing `R/C` with `C = 20,000`; a reference operation
and its internal instructions are never both charged.

**Per step.** One step is exactly one dense Fp12 multiplication `Y*M_j`
(one reference unit, `H`-side) plus non-group work: a balanced partition
evaluation, two 4-limb modular additions mod `r`, and one hash-index store and
lookup of the state. The state records are kept in a preallocated arena (the
Fp12 multiplication writes its output directly into the arena slot, so insertion
copies no field coefficients; the hash index stores an 8-byte slot reference
keyed by a short window of the encoding, with full-encoding comparison only on a
bucket hit). `machine.md` bounds this non-group work by `R_step = 1024` scalar
instructions, so each step costs `1 + 1024/20000 = 1.0512` units. The walk is at
most `N = ceil((6/5) ceil(sqrt(r)))` steps.

**Setup, recovery, output.** Forming `g = e(P,Q0)` (one pairing), building the
`L = 1024` increments (`<= 2L` exponentiations and `L` multiplications), the
final modular inverse and verification `g^a = z`, and the single `G2` scalar
multiplication `Q = [a]Q0` with optional subgroup checks are all bounded, in
reference units, by a lumped slack `S = 2^40` (`machine.md`). `2^40` dominates
the true setup (`< 2^22` units) by a wide margin and is negligible against the
walk term.

**Total.**

    W = N * (1 + R_step/C) + S
      = ceil((6/5) ceil(sqrt(r))) * (21024/20000) + 2^40.

Numerically `ceil(sqrt(r)) = 2^127.0000...` (128-bit), `N = 2.74786...e38`,
and

    log2(W) = 127.763616...,  submitted (rounded up, 6 dp) = 127.763617.

`experiment.py` recomputes this exact rational from the protected `r`. The score
in `submission.json` is `127763617 / 1000000`.

## 5. Memory (unconditional, non-scoring), setup, and secondary costs

**Memory.** The store-all index holds one record per generated state. At most
`N + 1` states are ever generated (the start and one per step), so the number of
stored records is **unconditionally at most `N + 1`** — a hard cap from the loop
bound, not an expectation or distribution assumption. Each record is a canonical
encoding of a `GT` element (`12 * 48 = 576` bytes) plus two `32`-byte labels,
`640` bytes, held in the preallocated arena; the hash index adds `O(1)` words
per record. Hence

    peak memory <= (N + 1) * 640 + O(N) index words < 2^138 bytes,

with the actual value `< 2^137.02`. The declared `memory_log2_bytes = 138` is a
strict upper bound on this unconditional quantity. The arena is sized to `N + 1`
slots in advance; no capacity can be exceeded because the loop performs at most
`N` steps. Memory has no scalar contribution and no tie-break under the cost
model; it is reported only. (Standard distinguished-point or Brent/Floyd
variants would reduce memory at the cost of a larger Fp12-multiplication count
and additional detection accounting; they are **not** used and **not** part of
this scored claim, precisely because memory is free in this metric. No property
of those variants is relied upon here.)

**Setup detail.** `g = e(P,Q0)` is one Miller loop plus final exponentiation,
`< 2^13` Fp12-multiplication equivalents. Each increment `M_j = g^{c_j} z^{d_j}`
is a double exponentiation, `< 2^10` multiplications with a small precomputation
table; `L = 1024` of them total `< 2^20` multiplications. Scalar sampling of the
salt and the `O(L)` scalars by 255-bit rejection is `< 2^31` instructions
(`< 2^17` units). The final inverse modulo `r` (one exponentiation or
extended-gcd), the verification `g^a = z` (one exponentiation, `< 2^9`
multiplications), and `Q = [a]Q0` (one `G2` scalar multiplication, charged
through its Fp2 instructions in `machine.md`, `< 2^35` instructions) are all
negligible. Every such quantity is included in `S = 2^40` with slack and is
charged to this one target with no amortization.

**Advice and preprocessing.** There is no nonuniform advice or embedded searched
table (`advice_bytes = 1`, `log2 = 0`). All preprocessing (increment
construction, setup) is charged in full inside `S`, i.e.
`preprocessing <= 2^40` units, included in the total `W`.

## 6. Scope, limits, and relation to stronger attacks

This is an ordinary generic-group baseline. Its security-relevant content is a
concrete, fully-charged upper bound on the work to invert the fixed-argument
pairing, equal to a generic discrete logarithm in `GT` at `~1.2 sqrt(r)` group
operations, exploiting that one `GT` operation is one reference unit on this
track. The disclosed heuristic is confined to the Pollard-rho collision
probability; the reduction, the recovery algebra, the non-degeneracy `1/r`, the
unconditional memory cap, and the cost accounting are unconditional. Finite-field
index calculus and tower-NFS discrete logarithm in `Fp12` are generally
**stronger** and remain fully eligible under the rules; nothing here claims this
bound is tight, optimal, or the appropriate reward threshold for such algorithms.
Quantum algorithms are out of scope. Small experiments are evidence only at
their actual scope and are never a production complexity proof.

## 7. Reproduction

Install the pinned verifier (README) and run

    bash scripts/run_experiments.sh bls12-381-fixed-g1-invert-g2 \
         submissions/bls12-381-fixed-g1-invert-g2/rho-dlp-gt-v2 --preflight-only
    bash scripts/run_experiments.sh bls12-381-fixed-g1-invert-g2 \
         submissions/bls12-381-fixed-g1-invert-g2/rho-dlp-gt-v2

`experiment.py` reproduces the toy-group store-all success statistics, the
full-width Fp12/GT invariant checks, and the exact score recomputation from the
protected order. `rho.py` is the executable mathematical reference; `machine.md`
gives the scalar instruction accounting behind `R_step`, `S`, and the
unconditional memory bound.
