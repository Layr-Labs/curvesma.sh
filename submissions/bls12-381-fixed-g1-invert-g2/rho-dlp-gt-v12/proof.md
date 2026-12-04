# BLS12-381 fixed-G1 pairing inversion into G2: generic GT discrete-log baseline

This is a concrete, generic Pollard-rho baseline for fixed-argument pairing
inversion on the protected BLS12-381 target. It is **not** a best-known
finite-field attack, a novelty claim, a practical break, or a security-bit
estimate. Its work bound is analytic and its success justification uses the
standard, explicitly disclosed Pollard-rho random-walk heuristic, supported by
the included small-group experiments. This submission seeks the protected
exploratory `plausible_not_refuted` standard, not formal proof certification.
No prior result is assumed accepted.

The scored algorithm is a **Floyd (tortoise-and-hare) Pollard rho**. It uses
`O(1)` memory and a **fixed, worst-case-bounded** amount of work per iteration
(three group multiplications, six scalar additions, and one equality
comparison) — no collision table, no lookup, no distinguished points, and no
memory beyond a handful of group elements plus the fixed `L`-entry increment
table (~`2^20` bytes), all addressable with ordinary 64-bit pointers. This
removes any dependence on expected-time table operations or wide-address
storage.

The sole scored quantity is `time_log2 = log2(W)`, the base-2 logarithm of the
total classical computation in target-group-operation equivalents, where one
reference operation is one dense `blst` Fp12 multiplication (`C = 20,000` scalar
AArch64 instruction equivalents), per `tracks/docs/COST_MODEL.md` and
`tracks/classical-group-work-v2.json`. The submitted bound is

    time_log2 = 129.132319.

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

## 2. The discrete-logarithm algorithm (Floyd Pollard rho)

`GT` is a cyclic group of prime order `r` whose group operation is a dense Fp12
multiplication — **the reference operation of this track**. We solve
`a = log_g z` by a standard additive-walk Pollard rho with Floyd cycle finding.

**Increments.** Sample `L = 1024` independent uniform pairs
`(c_j, d_j)` in `[0,r) x [0,r)` and form the fixed group elements
`M_j = g^{c_j} * z^{d_j}` for `j = 0,...,L-1`. Sample a fresh start
`(a_0, b_0)` and `Y_0 = g^{a_0} * z^{b_0}`.

**Step map.** A state is a triple `(Y, a, b)` maintaining the invariant
`Y = g^a * z^b`. A balanced partition `part : GT -> {0,...,L-1}` selects an
increment, and one step is

    j = part(Y)
    step(Y,a,b) = ( Y * M_j , (a + c_j) mod r , (b + d_j) mod r ),

i.e. exactly **one dense Fp12 multiplication** `Y * M_j` plus two scalar
additions modulo `r`. The invariant holds initially and is preserved by each
step. The step map is a deterministic function `f` of the group element `Y`.

**Floyd iteration.** Keep two states, a tortoise `T` and a hare `H`, both
starting at `(Y_0, a_0, b_0)`. For at most

    K = ceil((21/20) * ceil(sqrt(r)))     (>= 1.05 * sqrt(r))

iterations do

    T <- step(T)            # one group multiplication
    H <- step(step(H))      # two group multiplications
    if (group element of T) == (group element of H): stop.

Each iteration is three group multiplications, six scalar modular additions, and
one fixed-size (576-byte) equality comparison of the two group elements. There
is **no** collision table, hash lookup, distinguished-point test, or
data-dependent loop; the per-iteration work is a fixed constant (`machine.md`).
`rho.py` is the executable reference for this loop and recovery, and
`experiment.py` executes precisely this Floyd loop.

**Detection guarantee.** Writing `mu` for the tail length and `lambda` for the
cycle length of the functional graph of `f` from `Y_0`, the first repeated value
in the sequence occurs at step `T = mu + lambda`. Floyd's tortoise and hare meet
at the smallest positive iteration index `k_F` that is a multiple of `lambda`
with `k_F >= mu`. That smallest value is `k_F = lambda * max(1, ceil(mu/lambda))`,
and it satisfies, in all cases,

    mu <= k_F <= mu + lambda .

(The lower bound `k_F >= mu` holds by construction; for the upper bound, if
`mu > 0` then `lambda*ceil(mu/lambda) < mu + lambda`, while if `mu = 0` the
smallest positive multiple of `lambda` is `k_F = lambda = mu + lambda`, the
closed endpoint — e.g. a fixed start `Y_0` with the chosen increment equal to the
identity gives `mu = 0, lambda = 1, k_F = 1`. So the upper endpoint is attained,
and only the closed bound `k_F <= mu + lambda` is asserted.) Therefore

    if  mu + lambda <= K   then   k_F <= mu + lambda <= K,

so the meeting is detected within the `K` iterations. In words: **whenever the
first repeat occurs within the `K`-iteration budget, Floyd detects a collision
within the budget.** (Floyd may also detect in some cases where `mu+lambda > K`,
only improving success; the bound above is what we rely on.)

**Recovery.** At the meeting, `T` and `H` have the same group element with labels
`(a, b)` (tortoise, `k_F` steps) and `(A, B)` (hare, `2 k_F` steps). The invariant
gives `g^a z^b = g^A z^B`, i.e. `g^{a-A} = z^{B-b}`. With `z = g^a` (true log
`a`),

    (a - A) = a * (B - b)   (mod r).

If `B - b != 0 mod r` (the non-degenerate case), then since `r` is prime

    a = (a - A) * (B - b)^{-1}   (mod r).

Compute `a`, then **verify** `g^a = z` before output; a verification failure is
counted as a failed trial, never an accepted wrong answer. Output
`Q = [a]Q0` (or `O` when `a = 0`). There is no hidden restart, uncharged
amplification, or amortization: one bounded trial of at most `K` iterations.

## 3. Success probability (>= 0.39 required)

The challenge draws `P` uniform over nonidentity `G1` and `z` independently
uniform over `GT`. Then `g = e(P,Q0)` is a uniformly random generator of `GT`
and `a = log_g z` is uniform in `[0,r)`; the identity target `z = 1` (`a = 0`)
occurs with probability `1/r` and is solved directly. Pollard rho is a generic
algorithm whose behaviour depends on its fresh coins (start, increments,
partition) and not on the specific instance, so the success analysis below holds
for the uniform instance distribution and fresh coins jointly.

**What is rigorous vs. heuristic.** Two parts of the success analysis are
unconditional: (i) by the detection guarantee of Sec. 2, *if* the first-repeat
time `T = mu + lambda <= K` then Floyd detects a collision within the `K`-iteration
budget; and (ii) *given* a detection at index `k_F` with `0 < k_F <= K < r`, the
recovery is non-degenerate with probability exactly `1 - 1/r` (proved below).
What is *not* proved from first principles is the probability that `T <= K` (or
more precisely that Floyd detects within `K`); that probability is estimated by a
disclosed heuristic and then measured directly in experiments. We make the
heuristic status explicit and do **not** assert any rigorous tail inequality.

**Collision probability (disclosed heuristic, approximate).** The standard
Pollard-rho heuristic models the step map `f : Y |-> Y * M_{part(Y)}` as a
uniformly random function on the `r` group elements. Under that *model* the
first-repeat time obeys the birthday approximation

    P_model(T > t) = prod_{i=1}^{t} (1 - i/r) ≈ exp(-t^2 / (2r)),
    so  P_model(T <= K) ≈ 1 - exp(-K^2/(2r)) ≈ 1 - exp(-(1.05)^2/2) = 0.4238
    at the budget K ≈ 1.05 sqrt(r).

This is an **approximation, not a rigorous bound**. The actual `L = 1024`-adding
walk is *not* a uniform random function: for example, two consecutive steps that
fall in the same partition bucket reuse the same increment, so the true
early-step tail deviates from the random-function value (concretely
`P(T > 2) = 1 - 3/r + (2/r)*sum_j (n_j/r)^2`, slightly above the random-map
`exp(-3/r)` for bucket sizes `n_j`). We therefore do not claim
`P(T<=K) >= 1 - exp(-K^2/2r)`; we use `0.4238` only as the random-map *estimate*,
and justify the operative success probability by direct measurement below.

**Non-degeneracy (exact, 1/r).** Fix the instance's true `a` (not given to the
algorithm) and condition on the partition trajectory, the salt, the increment
logarithms `s_j = c_j + a*d_j mod r`, and the start logarithm
`s_0 = a_0 + a*b_0 mod r`. Conditional on these, each `d_j` remains independent
uniform modulo `r` (for every `d_j` there is a unique `c_j` realising the fixed
`s_j`), and the group walk and the selected meeting depend only on the `s_j`,
`s_0` and the partition, not on the residual `d_j`. The label difference
`B - b` equals the hare's accumulated `d` over `2 k_F` steps minus the tortoise's
over `k_F` steps, `sum_j (h_j - t_j) d_j mod r`, with net integer coefficients
summing to `2 k_F - k_F = k_F`, where `0 < k_F <= K < r`. At least one net
coefficient is nonzero modulo `r`, so `B - b` is a nonzero integer combination of
independent uniform field elements, hence uniform, and `P(B - b = 0) = 1/r`
exactly. Bounded rejection sampling of the scalars is uniform on acceptance and
fails with negligible probability (a 255-bit draw accepts with probability
`r/2^255 > 0.45`; `O(L)` scalars each with up to 128 draws give failure
probability `< 2^-100`).

**Direct measurement (the operative justification).** Rather than rely on the
random-map tail, `experiment.py` *measures the true quantity*: it runs the exact
Floyd algorithm with the production `L = 1024` on prime groups of order
`10^5, 10^6, 10^7` at the production budget rule `K = ceil(1.05 sqrt(q))` and
records the actual fraction of instances for which Floyd recovers the discrete
log within `K` iterations. The observed success fractions are `0.57, 0.54, 0.56`
(seed 20261204, 300 trials each): flat in group size (no degradation as the group
grows by two decades) and well above the required `0.39`. These exceed the
random-map estimate `0.4238`, because Floyd also detects many runs with
`T > K` (it meets at `k_F <= mu + lambda`, which can be `<= K` even when the first
repeat `T` slightly exceeds `K`). By Teske's analysis the collision statistics of
`r`-adding walks approach the random-map model as `L` grows and are essentially
ideal for `L` in the low hundreds, independently of group size, which supports
extrapolating the measured behaviour to `r ≈ 2^255`. This is statistical evidence
at the experiments' actual scope and a disclosed extrapolation to GT at `r`, not
a proof of the probability at `r`.

**Declared success (exploratory estimate).** Combining the measured/estimated
detection probability with the rigorous `1 - 1/r` non-degeneracy and the
`< 2^-100` sampler-failure term, the one-trial success probability is estimated
at approximately `0.4238 * (1 - 1/r) - 2^-100 ≈ 0.42` under the random-map
heuristic, and is measured at `0.54-0.57` directly. We declare the exploratory
success estimate **0.42** — a deliberately conservative figure (below the
measured `~0.56`) chosen to leave margin over the required `0.39`. This is a
heuristic, experiment-supported estimate under the exploratory
`plausible_not_refuted` standard, **not** a proven lower bound; the only rigorous
success elements are the detection-given-`T<=K` implication and the `1/r`
non-degeneracy.

## 4. Computation bound and score

The cost model charges `W = H + R/C`, where `H` counts reference operations
(dense Fp12 multiplications, one unit each) and `R` counts other scalar
instructions, each contributing `R/C` with `C = 20,000`; a reference operation
and its internal instructions are never both charged.

**Per iteration.** One Floyd iteration performs exactly three dense Fp12
multiplications (one tortoise step, two hare steps: three reference units,
`H`-side) plus non-group work: three balanced partition evaluations, six 4-limb
modular additions mod `r`, and one fixed 576-byte equality comparison, together
with counter/control. `machine.md` bounds this non-group work, unconditionally
and per iteration, by `R_iter = 2048` scalar instructions. So each iteration
costs `3 + 2048/20000 = 3.1024` units. The budget is at most
`K = ceil((21/20) ceil(sqrt(r)))` iterations.

**Setup, recovery, output.** Forming `g = e(P,Q0)` (one pairing), building the
`L = 1024` increments (`<= 2L` exponentiations and `L` multiplications), the
final modular inverse and verification `g^a = z`, and the single `G2` scalar
multiplication `Q = [a]Q0` with optional subgroup checks are all bounded, in
reference units, by a lumped slack `S = 2^40` (`machine.md`). `2^40` dominates
the true setup (`< 2^22` units) by a wide margin and is negligible against the
walk term.

**Total.**

    W = K * (3 + R_iter/C) + S
      = ceil((21/20) ceil(sqrt(r))) * (62048/20000) + 2^40.

Numerically `ceil(sqrt(r)) = 2^127.0000...` (128-bit), `K = 2.74786...e38`, and

    log2(W) = 129.132318...,  submitted (rounded up, 6 dp) = 129.132319.

`experiment.py` recomputes this exact rational from the protected `r`. The score
in `submission.json` is `129132319 / 1000000`.

## 5. Memory, addressing, and secondary costs

**Memory and addressing (unconditional).** Floyd keeps only the tortoise state,
the hare state, the fixed increment table of `L = 1024` records (each a 576-byte
group element plus two 32-byte labels, `~640` bytes), a few scalar temporaries,
and a `128`-bit iteration counter. Hence

    peak memory <= L*640 + O(1) < 2^21 bytes  (actual < 2^19.4),

independent of `K`. All of it is addressed with ordinary 64-bit pointers: the
only indexed structure is the `1024`-entry increment table (index in `[0,1024)`,
a 10-bit offset into a `~2^20`-byte table). There is **no** arena of `~2^128`
records, no wide or segmented addressing, and no per-iteration memory transfer
beyond reading one increment record and the two live states. The scalar counts
in `machine.md` include these loads and stores. Memory has no scalar
contribution and no tie-break under the cost model; the reported
`memory_log2_bytes = 21` is a strict upper bound. Nonuniform advice is absent:
`advice_bytes = 1`, `log2 = 0`.

**No table, no lookup.** Collision detection is a single fixed-size comparison of
the tortoise and hare group elements each iteration — a bounded, worst-case
constant — not a hash insertion or probe. The per-iteration work therefore has
no expected-time or load-factor dependence.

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

**Preprocessing.** All preprocessing (increment construction, setup) is charged
in full inside `S`, i.e. `preprocessing <= 2^40` units, included in the total `W`.

## 6. Scope, limits, and relation to stronger attacks

This is an ordinary generic-group baseline. Its security-relevant content is a
concrete, fully-charged upper bound on the work to invert the fixed-argument
pairing, equal to a generic discrete logarithm in `GT` at `~1.05 sqrt(r)` Floyd
iterations (three group operations each), exploiting that one `GT` operation is
one reference unit on this track. The disclosed heuristic is confined to the
Pollard-rho collision probability; the reduction, the recovery algebra, the
non-degeneracy `1/r`, the detection guarantee, the `O(1)` memory and
worst-case-bounded per-iteration work, and the cost accounting are
unconditional. Lower-constant generic variants exist (a distinguished-point or
Brent walk reduces the constant below three at the cost of a more involved
detection/accounting argument) but are not used here; they would only lower the
score. Finite-field index calculus and tower-NFS discrete logarithm in `Fp12`
are generally **stronger** and remain fully eligible under the rules; nothing
here claims this bound is tight, optimal, or the appropriate reward threshold.
Quantum algorithms are out of scope. Small experiments are evidence only at
their actual scope and are never a production complexity proof.

## 7. Reproduction

Install the pinned verifier (README) and run

    bash scripts/run_experiments.sh bls12-381-fixed-g1-invert-g2 \
         submissions/bls12-381-fixed-g1-invert-g2/rho-dlp-gt-v3 --preflight-only
    bash scripts/run_experiments.sh bls12-381-fixed-g1-invert-g2 \
         submissions/bls12-381-fixed-g1-invert-g2/rho-dlp-gt-v3

`experiment.py` reproduces the toy-group Floyd success statistics, the
full-width Fp12/GT invariant checks, and the exact score recomputation from the
protected order. `rho.py` is the executable mathematical reference; `machine.md`
gives the scalar instruction accounting behind `R_iter`, `S`, and the memory
bound.
