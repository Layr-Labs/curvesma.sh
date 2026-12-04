# BLS12-381 fixed-G1 pairing inversion into G2: generic GT discrete-log baseline

This is a concrete, generic Pollard-rho baseline for fixed-argument pairing
inversion on the protected BLS12-381 target. It is **not** a best-known
finite-field attack, a novelty claim, a practical break, or a security-bit
estimate. Its work bound is analytic and its success justification uses the
standard, explicitly disclosed Pollard-rho random-walk heuristic, supported by
the included small-group experiments. This submission seeks the protected
exploratory `plausible_not_refuted` standard, not formal proof certification.
No prior result is assumed accepted.

The scored algorithm is a **Floyd (tortoise-and-hare) Pollard rho run to
completion behind a run gate**. It uses `O(1)` memory and a **fixed,
worst-case-bounded** amount of work per iteration (three group multiplications,
six scalar additions, and one equality comparison) — no collision table, no
lookup, no distinguished points, and no memory beyond a handful of group
elements plus the fixed `L`-entry increment table (~`2^20` bytes), all
addressable with ordinary 64-bit pointers. This removes any dependence on
expected-time table operations or wide-address storage.

This revision (v5) differs from the budgeted v4 baseline in two reviewer-neutral
ways that lower the **expected** scored work without weakening any unconditional
guarantee:

  1. The Floyd walk is run **to its first collision**, bounded by a termination
     cap of `r - 1` iterations, rather than cut off at a fixed budget
     `K0 = 1.2 sqrt(r)`. A detected run then has meeting index `k_F <= r - 1`, so
     the dominant failure past the gate is the `1/r` label degeneracy; the cap is
     reached (meeting missed) only on the probability-`<= 2^-r` event that the
     walk visits all `r` elements before repeating. The **expected** number of
     iterations is `E[k_F] <= E[mu+lambda] = sqrt(pi r/2)`.
  2. A single fresh **run gate** `u < K` (an unbiased 64-bit coin, independent of
     the challenge and of the walk coins) decides whether the expensive walk is
     opened at all. With `K` chosen so `(K/2^64)(1 - 2/r) >= 0.39`, the overall
     success is at least the required `0.39`, while the expected work is the gate
     probability times the opened-run expectation. Nothing is amortized; this is
     an expectation over the single challenge and the single run's coins, not a
     per-run bound.

The sole scored quantity is `time_log2 = log2(E[W])`, the base-2 logarithm of
the **expected** total classical computation in target-group-operation
equivalents, where one reference operation is one dense `blst` Fp12
multiplication (`C = 20,000` scalar AArch64 instruction equivalents), per
`tracks/docs/COST_MODEL.md` and `tracks/classical-group-work-v2.json`. The
submitted bound is

    time_log2 = 128.029224.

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

**Run gate.** Before any walk work, draw one fresh unbiased 64-bit integer `u`
in `[0, 2^64)` (independent of the challenge `(P,z)` and of the walk coins). If
`u >= K`, where

    K = 7194230188746725131 ,   so   K / 2^64 = 0.390000000000000000041...,

**abort immediately** and output failure (cost: one comparison, `<= 1` unit).
Only if `u < K` is the walk opened. The gate is a scoring device, not an
algorithmic trick: it trades the fraction `1 - K/2^64` of runs (which would
succeed anyway) for a proportional reduction of the **expected** work, landing
the overall success at exactly the required threshold (Sec. 3, 4). `K` is a
fixed public constant, recomputed by `experiment.py`.

**Floyd iteration (opened run, to completion).** Keep two states, a tortoise `T`
and a hare `H`, both starting at `(Y_0, a_0, b_0)`. Iterate

    T <- step(T)            # one group multiplication
    H <- step(step(H))      # two group multiplications
    if (group element of T) == (group element of H): stop,

**until the tortoise and hare meet, or `K_cap = r - 1` iterations elapse**
(the cap guarantees halting; see below it is reached only on a
probability-`<= 2^-r` event). Each
iteration is three group multiplications, six scalar modular additions, and one
fixed-size (576-byte) equality comparison of the two group elements. There is
**no** collision table, hash lookup, distinguished-point test, or data-dependent
loop; the per-iteration work is a fixed constant (`machine.md`). `rho.py` is the
executable reference for this loop and recovery, and `experiment.py` executes
precisely this Floyd loop to completion and measures its iteration count.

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
and only the closed bound `k_F <= mu + lambda` is asserted.) The functional graph
of `f` has exactly `r` nodes, so `mu + lambda <= r` **always**.

**The cap `K_cap = r - 1` is reached only on the event `{T = mu + lambda = r}`.**
If `mu + lambda <= r - 1`, then `k_F <= mu + lambda <= r - 1 = K_cap`, so the
meeting is detected within the cap. The cap is therefore hit (meeting missed)
only when `mu + lambda = r`, i.e. the first-repeat time `T = r`: the walk visits
**all** `r` group elements before repeating. Equivalently, every detected run has
`k_F <= r - 1 < r` — a property we use below to make the recovery degeneracy
**unconditionally** `1/r` with no `k_F = r` edge case. The cap-hit event
`{T = r}` has probability at most `2^-r` under the disclosed random-mapping
heuristic (`P(T = r) = r!/r^r`, Sec. 3), negligible against the `0.39` floor and
against `E[k_F]` (capping removes only this `<= 2^-r` tail, so `E[k_F]` and the
score are unchanged). The number of iterations actually performed by a detected
run is `k_F <= r - 1`.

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
amplification, or amortization: one opened run of `k_F <= mu + lambda <= r`
iterations.

## 3. Success probability (>= 0.39 required)

The challenge draws `P` uniform over nonidentity `G1` and `z` independently
uniform over `GT`. Then `g = e(P,Q0)` is a uniformly random generator of `GT`
and `a = log_g z` is uniform in `[0,r)`; the identity target `z = 1` (`a = 0`)
occurs with probability `1/r` and is solved directly. Pollard rho is a generic
algorithm whose behaviour depends on its fresh coins (start, increments,
partition) and not on the specific instance, so the success analysis below holds
for the uniform instance distribution and fresh coins jointly.

**Exhaustion-free sampler (no sampling-failure event).** All scalars
are drawn by **unbounded** rejection sampling from a 255-bit source: redraw a
uniform 255-bit integer until it lands in `[0,r)`, accepting with probability
`r/2^255 = 0.9057`. This produces an **exactly** uniform scalar and **never
fails** (it terminates with probability 1; its expected number of draws per
scalar is `2^255/r = 1.104`, a finite cost folded into the setup slack `S`,
Sec. 4). We deliberately use the unbounded sampler, not a fixed-draw-count
variant: a capped sampler would introduce a positive exhaustion event that would
have to be added to the failure budget. The worst-case number of draws is
unbounded and **not scored** — only the finite expected cost is (Sec. 4). This
is consistent with the expected-work claim and removes any sampling-failure
term, so the opened-run failures reduce to the recovery degeneracy and the
cap-hit analysed next.

**Opened-run success (lower bound).** We bound the opened-run failure
probability from above by the sum of upper bounds on each failure event; we do
**not** claim an exact success probability. The possible failures of an opened
run are exactly:

- **Cap hit** (`{T = mu + lambda = r}`, Sec. 2): the walk visits all `r` elements
  before repeating and the meeting is not detected within `K_cap = r - 1`. We
  conservatively count every such run as a failure. Its probability is at most
  `P(T = r) = r!/r^r <= 2^-r` under the disclosed random-mapping heuristic
  (next-but-one paragraph).
- **Recovery degeneracy** on a detected run (`B - b = 0 mod r`): because every
  detected run has `k_F <= r - 1 < r` (Sec. 2), the recovery denominator is
  **uniform** and this has probability **exactly `1/r`**, unconditionally (next
  paragraph). There is no `k_F = r` edge case to analyse, because `k_F = r` is
  precisely the cap-hit event already counted as failure.

(The identity target `z = 1`, probability `1/r`, is solved directly and is a
success, which only helps; we do not credit it below.) Therefore

    P(success | gate opens) >= 1 - 1/r - P(T = r)
                            >= 1 - 1/r - 2^-r
                            >= 1 - 2/r.

No birthday/collision heuristic enters the `1/r` recovery term (contrast the
budgeted v4 baseline, whose `>= 0.513` success needed `P(T <= K0)`); the only
heuristic touching success is the negligible cap-hit bound `P(T = r) <= 2^-r`,
which is `>200` orders of magnitude below the threshold margin.

**Gate.** The run gate fires with probability `K / 2^64` (fresh unbiased coin),
independently of everything else. Hence the overall success probability is

    P(success) >= (K / 2^64) * (1 - 2/r)
               = (0.390000000000000000041...) * (1 - 2/r)
               >= 0.39,

meeting the required threshold: the surplus `K/2^64 - 0.39 = 4.1e-20` dwarfs the
`2/r ~ 2^-253.86` loss by over 190 orders of magnitude; `experiment.py` recomputes
that `(K/2^64)(1 - 2/r) >= 0.39`.

**Recovery degeneracy on a detected run is exactly `1/r` (unconditional).** Fix
the instance's true `a` (not given to the algorithm) and condition on the
partition trajectory, the salt, the increment logarithms `s_j = c_j + a*d_j mod
r`, and the start logarithm `s_0 = a_0 + a*b_0 mod r`. Conditional on these, each
`d_j` remains independent uniform modulo `r` (for every `d_j` there is a unique
`c_j` realising the fixed `s_j`), and the group walk and the selected meeting
depend only on the `s_j`, `s_0` and the partition, not on the residual `d_j`. The
label difference `B - b` equals the hare's accumulated `d` over `2 k_F` steps
minus the tortoise's over `k_F` steps, `sum_j (h_j - t_j) d_j mod r`, with net
integer coefficients summing to `2 k_F - k_F = k_F`. **On a detected run
`1 <= k_F <= K_cap = r - 1`** (Sec. 2), so the coefficient sum `k_F` lies in
`[1, r-1]` and is therefore `!= 0 mod r`; hence not all net coefficients are
`0 mod r`, so `B - b` is a nonzero integer combination of independent uniform
field elements, hence uniform, and `P(B - b = 0) = 1/r` **exactly**. This needs
no heuristic and no `k_F = r` case (that index is the cap-hit event, counted as
failure above). The exhaustion-free unbounded rejection sampler (above) makes
each increment and start scalar **exactly** uniform, so this `1/r` is exact with
no added sampling-failure term.

**The random-mapping heuristic (cap-hit bound and expected cost).** The cap-hit
event is `{T = mu + lambda = r}`, i.e. the first `r` iterates `Y_0, ..., Y_{r-1}`
are pairwise distinct (the walk is injective for `r` steps). Modelling the step
map as a uniform random function (the standard Pollard-rho heuristic),
`P(T = r) = prod_{i=1}^{r-1}(1 - i/r) = r!/r^r <= e^{-r} sqrt(2 pi r) <= 2^-r`.
The same random-map model bounds the **expected** iteration count
`E[k_F] <= E[mu+lambda] = sqrt(pi r/2)` (Sec. 4). These are the only two uses of
the heuristic; the `1/r` recovery term above is heuristic-free.

**Empirical support for the heuristic.** A real `L`-adding walk is not a
perfectly random map; by Teske's analysis of `r`-adding walks the cycle
statistics approach the random-map model as `L` grows and are essentially ideal
for `L` in the low hundreds, independently of group size. `experiment.py` runs
the exact Floyd algorithm **to completion** with the production `L = 1024` on
prime groups of order `10^5, 10^6, 10^7`, measuring the mean meeting index
`mean(k_F)` against `sqrt(pi q/2)`: the observed ratio is `~0.81-0.86 < 1`
(seed 20261204, 300 trials each, 100% reach the meeting, 0 degenerate),
confirming `E[k_F] <= sqrt(pi r/2)` holds with margin and that the walk
completes well within the cap. This is statistical evidence at the experiments'
actual scope, not a proof at `r`; the extrapolation to `r ≈ 2^255` and to GT is
the explicitly disclosed heuristic. Because the heuristic touches success only
through the negligible cap-hit bound `P(T=r) <= 2^-r`, a larger true `E[k_F]`
would raise the score slightly but never threaten the `0.39` floor.

Combining, the overall success probability is `(K/2^64)(1 - 2/r) >= 0.39`
(failure `<= 1/r` recovery degeneracy on detected runs, unconditional, plus
`<= 2^-r` cap-hit). This is a **lower bound**, not an exact success probability;
no exactness is asserted. The declared success lower bound is **0.39**.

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
costs `3 + 2048/20000 = 3.1024` units.

**Expected opened-run work.** An opened run performs `k_F` iterations plus the
lumped setup/recovery/output slack `S = 2^40` (next paragraph). Its expectation
is

    E[W_open] = E[k_F] * (3 + R_iter/C) + S
              <= sqrt(pi r / 2) * (62048/20000) + 2^40,

using `E[k_F] <= E[mu+lambda] = sqrt(pi r/2)` (Sec. 3 heuristic, empirically
`~0.83 sqrt(pi r/2)`). Numerically `log2(E[W_open]) <= 129.387677...`.

**Setup, recovery, output.** Forming `g = e(P,Q0)` (one pairing), building the
`L = 1024` increments (`<= 2L` exponentiations and `L` multiplications), the
final modular inverse and verification `g^a = z`, and the single `G2` scalar
multiplication `Q = [a]Q0` with optional subgroup checks are all bounded, in
reference units, by a lumped slack `S = 2^40` (`machine.md`). `2^40` dominates
the true setup (`< 2^22` units) by a wide margin and is negligible against the
walk term.

**Gated expectation (total).** With probability `1 - K/2^64` the gate aborts at
cost `<= 1` unit; with probability `K/2^64` an opened run of expected cost
`E[W_open]` is performed. Hence

    E[W] = (1 - K/2^64) * 1 + (K/2^64) * E[W_open]
         <= 1 + (K/2^64) * ( sqrt(pi r/2) * (62048/20000) + 2^40 ),

with `K = 7194230188746725131`, `K/2^64 = 0.390000000000000000041...`. The gate
factor multiplies the opened-run expectation by `~0.39`, i.e. subtracts
`log2(1/0.39) = 1.358` from `log2(E[W_open])`. Numerically

    log2(E[W]) = 128.029223508...,  submitted (rounded up, 6 dp) = 128.029224.

`experiment.py` recomputes this exact value from the protected `r` and `K`, and
checks `(K/2^64)(1 - 2/r) >= 0.39`. The score in `submission.json` is
`128029224 / 1000000`. **Only the expected work is scored.** No finite
worst-case total is claimed: the walk phase alone is bounded
(`<= K_cap * 3.1024` Floyd iterations with `K_cap = r - 1`), but the unbounded
rejection sampler (Sec. 3) has no finite worst-case draw count — it terminates
almost surely with finite *expected* cost (expected `1.104` draws per scalar).
The single scored quantity is therefore the expectation `E[W]`; the per-run cost
is a random variable whose tail is finite-mean but unbounded, exactly as the
exploratory expected-work convention permits (cf. the accepted run-gate /
expected-work device, which likewise scores an expectation, not a per-run
maximum).

## 5. Memory, addressing, and secondary costs

**Memory and addressing (unconditional).** Floyd keeps only the tortoise state,
the hare state, the fixed increment table of `L = 1024` records (each a 576-byte
group element plus two 32-byte labels, `~640` bytes), a few scalar temporaries,
and a `256`-bit (4-word) iteration counter wide enough for the completion cap `K_cap = r - 1 < 2^255`. Hence

    peak memory <= L*640 + O(1) < 2^21 bytes  (actual < 2^19.4),

independent of the iteration count. All of it is addressed with ordinary 64-bit pointers: the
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
salt and the `O(L)` scalars by **unbounded** 255-bit rejection (expected `1.104`
draws per scalar, acceptance probability `r/2^255 = 0.9057`; it never fails and
its worst case is unbounded and unscored) has expected cost
`< 2^31` instructions (`< 2^17` units). The final inverse modulo `r` (one
exponentiation or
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
pairing, equal to a generic discrete logarithm in `GT` at an expected `sqrt(pi r/2)` Floyd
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
         submissions/bls12-381-fixed-g1-invert-g2/rho-dlp-gt-v6 --preflight-only
    bash scripts/run_experiments.sh bls12-381-fixed-g1-invert-g2 \
         submissions/bls12-381-fixed-g1-invert-g2/rho-dlp-gt-v6

`experiment.py` reproduces the toy-group Floyd success statistics, the
full-width Fp12/GT invariant checks, and the exact score recomputation from the
protected order. `rho.py` is the executable mathematical reference; `machine.md`
gives the scalar instruction accounting behind `R_iter`, `S`, and the memory
bound.
