# BN254 pairing inversion by distinguished-point Pollard rho on the GT discrete log

**Claimed score `time_log2 = 132.880287`** (success probability `>= 0.50`,
peak memory `2^65.08` bytes, one processor-equivalent of summed work).

This package **strictly dominates the organizer baseline** (`135.216266`,
success `0.50`): it uses the *same* target, the *same* reduction, and the
*exact same per-operation instruction accounting* as the baseline's
`machine.md`, and improves the score by one algorithmic change only — replacing
Floyd cycle-finding (three group evaluations per iteration, `2*ceil(sqrt r)`
iterations) with the van Oorschot–Wiener distinguished-point collision method,
which finds the collision in `~1.21*sqrt(r)` total group evaluations. No
per-operation price is lowered, no new arithmetic is claimed, no gating or
expected-value substitution is used.

All numbers below are reproduced by `experiment.py` (section 9); `submission.json`
quotes them verbatim.

---

## 1. Problem and exact reduction to a GT discrete logarithm

From `target-profile.json` and `rules.md`: GT is the order-`r` subgroup of
`Fp12^*` with fixed public generator `g = e(P0, Q0)`, where `P0 in G1` and
`Q0 in G2` are the fixed public generators and

```
r = 0x30644e72e131a029b85045b68181585d2833e84879b9709143e1f593f0000001
  = 21888242871839275222246405745257275088548364400416034343698204186575808495617
log2(r) = 253.5966913550...   (254-bit prime)
```

The challenge gives only `z = g^x` for `x` uniform in `0..r-1`, and asks for
**any** `P in G1`, `Q in G2` with `e(P,Q) = z`. Both pairing arguments are free.

**Reduction.** Recover `x = log_g(z)` and output `(P, Q) = (P0, [x]Q0)`. By
bilinearity of the pairing,

```
e(P0, [x]Q0) = e(P0, Q0)^x = g^x = z.
```

This is exact, requires no pairing evaluation during the attack, and uses only
the public generators — it does not require revealing any source-group logarithm
of the (unknown, unneeded) sampled pair. Identity handling: `z = 1` iff `x = 0`;
we test `z == 1` first and output `(P0, O)` with `O` the point at infinity, for
which `e(P0, O) = 1 = z`, permitted by the profile exactly when `z = 1`. The
freedom in both arguments is therefore irrelevant: a single GT discrete log to
the known base `g`, plus one scalar multiplication `[x]Q0`, solves the task.
No claim of equivalence, optimality, or exact difficulty with GT-DLP or
fixed-argument inversion is made; this is one sufficient strategy, as the rules
explicitly permit.

The GT-DLP is a discrete logarithm in a cyclic group of prime order `r`. We
solve it with a generic collision search (Pollard rho) under the standard
random-mapping heuristic. This is weaker than the finite-field index-calculus /
tower-NFS methods that others have attempted on this track, but it needs **no**
relation-yield, matrix-rank, smoothness or descent premises — the entire class
of objections those attempts died on — and it still beats the baseline.

## 2. Algorithm: distinguished-point r-adding Pollard rho (one trial)

We run one GT discrete-log search. State is a group element carried together
with its representation `value_i = g^{a_i} * z^{b_i}`, `a_i, b_i in Z/r`.

**r-adding (Teske) walk.** Precompute 32 multipliers `M_j = g^{c_j} z^{d_j}`
with `c_j, d_j` uniform in `Z/r` (`j = 0..31`), via 32 double-exponentiations.
The step function is

```
j        = index(value_i)                         # 5 bits of SHA-256(enc(value_i))
value_{i+1} = value_i * M_j                        # one BN254 Fp12 multiplication
a_{i+1}  = a_i + c_j (mod r),  b_{i+1} = b_i + d_j (mod r)
```

Teske's analysis shows the 32-adding walk closely matches a random mapping on
the group — markedly better than Pollard's original 3-adding walk. The
random-mapping behavior of this concrete walk is the one disclosed heuristic
of this submission (section 4).

**Distinguished points and collision detection (van Oorschot–Wiener).** A point
is *distinguished* iff the low `t = 70` bits of `SHA-256(enc(value_i))` are zero;
the density is `theta = 2^-70`. Walks start from random `(a,b)`, run until they
reach a distinguished point (or an abandon cap of `20/theta` steps), and the
distinguished endpoint is stored in a hash table together with `(a,b)` and the
trail start. Because every walk iterates the *same* function `f`, any collision
between two generated points — on any two trails — makes the two trails merge
and arrive at the *same* subsequent distinguished point, which is detected on
table insertion. This is the standard single-function VW collision search; its
expected total work to a collision is `~sqrt(pi r / 2)` group evaluations.

`enc(value)` is the injective 384-byte concatenation of the twelve canonical
Montgomery residues of the element (as in the baseline's `machine.md`), so the
walk, index and distinguished-point predicate are all deterministic functions of
the point and the `enc`/hash is computed once per step.

## 3. Collision to scalar, with explicit signs

A detected collision is two stored records with equal distinguished point:

```
g^{a1} z^{b1} = g^{a2} z^{b2}   in GT.
```

Substituting `z = g^x` and using that `g` has prime order `r`:

```
a1 + b1*x  ==  a2 + b2*x        (mod r)
(b1 - b2)*x  ==  (a2 - a1)      (mod r)
```

If `b1 == b2 (mod r)` the collision is **degenerate** (no information); otherwise

```
x  ==  (a2 - a1) * (b1 - b2)^{-1}   (mod r).
```

The inverse exists because `r` is prime and `b1 != b2`. We then verify
`g^x == z` (one GT exponentiation) before producing output; a failed check or a
degenerate collision is counted as a failure within the one-trial cap. The sign
placement here is exactly the recurring kill on this track; `experiment.py`
runs this identical bookkeeping in four small groups over 256 challenges and
recovers the correct logarithm on **every** non-degenerate collision
(0 wrong), confirming the signs.

Degeneracy probability per useful collision is `< 1/r < 2^-253`, absorbed into
the success margin of section 4.

## 4. Success probability (analytic, not empirical)

The success claim is an **analytic birthday bound under the disclosed
random-mapping heuristic**, not a toy-run frequency. For a random mapping on a
set of size `r`, the probability that `M` generated points contain at least one
collision is

```
P_collision(M) = 1 - exp( - M^2 / (2r) ).
```

We set the hard cap on the **total number of walk points** to

```
M = coeff * sqrt(r),   coeff = sqrt( -2 ln(1 - 0.52) ) = 1.2115850569...,
log2(M) = 127.0752413674...
```

so that `P_collision(M) = 0.52` under the heuristic. The attack performs at most
`M` group evaluations (trails abandoned past `20/theta` steps contribute a loss
`< e^-20` fraction, already inside the cap). Accounting:

- analytic collision probability within the cap: `>= 0.52`;
- a collision is non-degenerate except with probability `< 2^-253`;
- the identity challenge `z = 1` (probability `1/r`) is solved directly and
  always succeeds.

Hence the algorithmic success probability over uniform challenges and fresh
coins is **`>= 0.50`**, with explicit cushion above the `0.3900101` floor. The
cushion (`0.52` set-point vs `0.50` claim) covers the degenerate case and any
slack between the birthday approximation and the exact random-mapping collision
count. No empirical success frequency is used to support this bound; the toy
runs in `experiment.py` are reported only as qualitative, scope-limited support
for the random-mapping behavior of the concrete walk.

This is a genuine **total-work** bound: the algorithm never exceeds `M` steps,
and succeeds with probability `>= 0.50` *within* that work. There is no
probability-gated expected-work substitution anywhere.

## 5. Instruction ledger (per-operation prices identical to the baseline)

We charge every cost in scalar AArch64 instruction equivalents `R` and divide by
`C = 20000` exactly once; no operation is ever charged as "one unit" and no
reference operation is charged alongside its internal instructions.

The per-step instruction bounds are taken **verbatim** from the organizer
baseline's `machine.md` analytic schedule (reproduced in `arithmetic-notes.md`):

| Symbol | Work | Instruction bound |
|---|---|---:|
| `G` | one BN254 Fp12 multiplication (degree-22 convolution: 144 modular mults + <=400 modular add/sub for reduction mod `w^12 = 18 w^6 - 82`, plus scratch/indexing) | `2^20 = 1048576` |
| `H` | SHA-256 over the 384-byte canonical Montgomery encoding, yielding both the 5-bit partition index and the 70-bit distinguished-point predicate | `2^16 = 65536` |
| `A` | one table-record read, two mod-`r` exponent additions, state update | `4096` |

Each BN254 `Fp` multiplication is charged at `<= 4096` instructions and each
`Fp` modular add/sub/neg at `<= 256` instructions, by the explicit CIOS/REDC
word schedule in the baseline `machine.md` (schoolbook product cells, REDC
cells, carry-propagation cells, all loads/stores/addressing/control counted).
The Fp12 convolution bound `144*4096 + 400*256 = 692224 < 2^20` therefore holds
with the memory, indexing and reduction overhead included. These are the
organizer's own figures; this submission introduces **no** cheaper arithmetic
price and so inherits none of the "unsupported per-multiplication price"
objections.

**Per step:** `PER_STEP = G + H + A = 1118208 = 2^20.092757`.

The distinguished-point predicate reuses the digest already computed for the
partition index (`H`), so it adds nothing per step.

**Total walk work:** `R_main = M * PER_STEP`,
`log2(R_main) = 127.0752413674 + 20.0927568569 = 147.1679985083`.

**Distinguished-point table work:** `#DP = M * theta = 2^(127.0752 - 70) =
2^57.075`. Each distinguished point costs at most one hash-table insert/compare
of a `<=256`-byte record, `<= 2^12` instructions, so
`R_dp <= 2^(57.075 + 12) = 2^69.08` — a factor `< 2^-78` of `R_main`.

**One-target setup, recovery and output:** at most `F = 2^40` instructions,
covering input validation and `z^r = 1` check, generation of the salt and the
`c_j, d_j` scalars (fresh coins, charged), the 32 double-exponentiations building
`M_j` and the initial `g^a z^b`, the final modular division and `g^x = z` check,
the scalar multiplication `[x]Q0` in affine `G2` (`<= 254` doublings + `254`
additions) and output serialization. This matches the baseline `F` and is
`< 2^-107` of `R_main`.

**Total:**

```
R_total = R_main + R_dp + F  =>  log2(R_total) = 147.1679985083
W       = R_total / C = R_total / 20000
time_log2 = log2(W) = 147.1679985083 - 14.2877123795 = 132.8802861288
```

Claimed score (rounded up at `1e-6`): **`132.880287`**. The claimed rational
`132880287 / 1000000` is `>= log2(W)`, so it is a valid (conservative) bound on
the computed work.

Work is summed across processors: the VW method parallelizes with linear speedup
and no change in *total* work, so the single-processor-equivalent total above is
the charged quantity regardless of processor count. No amortization over future
targets is used; all precomputation is charged to this one target.

## 6. Peak memory (supplementary; no scalar contribution)

The distinguished-point table holds `#DP = 2^57.075` records of `<= 256` bytes,
`2^65.08` bytes, which dominates peak storage. This is the standard VW
time–memory trade-off; raising `t` lowers memory at no change to `R_main` (the
walk length is unchanged; only trail length and table size move). Memory is
reported as required and has no scalar contribution or tie-break under the cost
model. The abandon cap `20/theta` bounds trail length and the `< e^-20`
abandoned-work fraction.

## 7. Objection → answer

Each row answers a documented rejection pattern on this track.

| Objection (observed verbatim on this track) | How this submission answers it |
|---|---|
| "prices each BN254 Fp12 multiplication at one reference unit (20,000) solely from the normalization constant — prohibited." | We never charge any operation as a unit. We charge the Fp12 multiplication at `2^20` **instructions** via the organizer baseline's explicit word schedule, then divide total instructions by `C` once. |
| "the supplied decomposition does not establish the constituent prices (CIOS 4 instructions cannot implement both additions and carry propagation; xi multiplication omits reductions; 210 tower adds charged as 96)." | We adopt the baseline's own loose per-op caps (`Fp` mult `<=4096`, `Fp` add/sub `<=256`, Fp12 mult `<=2^20`), which already include loads, addressing, carry propagation and reduction. No tighter, contestable count is asserted. |
| "E[W] = 1 + p_gate·E_run is a gated expectation, not a total-work bound; the walk cap alone permits `2^128+` units." | No gating. The hard cap `M` is the total work; success `>= 0.50` holds **within** `M`. The charged `W` is the full capped work, not an expectation. |
| "metered work cap alone does not establish recovery probability > 0.3900101"; "zero failures in a toy gives a 0.0444 upper bound, not 0.00014"; "three standard errors for a toy mean are not an algorithmic success bound." | The `>= 0.50` success is the **analytic** birthday bound `1 - exp(-M^2/2r)` with `M` set for `0.52`, under the disclosed random-mapping heuristic — not a toy frequency. Toy runs are labeled qualitative, at their actual scope only. |
| "the specified scalar extraction has the wrong sign." | Section 3 derives `x = (a2-a1)(b1-b2)^{-1} mod r` from `a1+b1 x == a2+b2 x`; `experiment.py` confirms correct recovery on every non-degenerate collision across four groups (0 wrong). |
| "production distinguished-point density / coordinate uniformity unsupported (first Fp coordinate need not be uniform)." | The DP predicate is on the SHA-256 digest of the canonical encoding, whose low `t` bits are uniform to within `2^-256`; and DP density affects only the negligible table-overhead term (`< 2^-78` of work) and memory, never the success probability, which is a birthday bound over all `M` points. |
| "production algorithm underspecified — partition `j(A)` and DP predicate only defined for small integers." | Section 2 defines index and DP predicate on `SHA-256(enc(value))` for the actual 384-byte canonical BN254 encoding, identical form to the baseline. |
| "forgot fruitless-cycle handling / DP storage / verification." | No automorphism is used (`a = 1` plain rho), so there are no fruitless cycles. DP storage, the `g^x = z` verification and the `[x]Q0` output are all charged (sections 5–6). |
| "numeric self-contradiction between claim, proof and certificate." | Every number in this proof and in `submission.json` is printed by `experiment.py`'s LEDGER section from the same constants; `score_ceil_1e6 = 132.880287`. |
| "relies on prior work / acceptances not available to the reviewer." | Self-contained; the only external facts used are `r` (from the profile) and the per-op instruction caps (reproduced in `arithmetic-notes.md` from the in-repo baseline `machine.md`). |

## 8. Why this is not another rejected attempt

The dominant failure mode on this track is Tower-NFS / exTNFS submissions whose
relation-yield, matrix-rank and descent probabilities are asserted. This
submission uses none of that: a generic rho needs only the random-mapping
heuristic, which the review standard explicitly admits as a disclosed
exploratory heuristic. The second failure mode is rho submissions that (a) priced
Fp12 at one unit, (b) replaced total work with a gated expectation, or (c) leaned
on toy success frequencies. This submission avoids all three by construction, and
pins every per-operation price to the organizer's own accounting.

## 9. Experiment (scope-limited)

`experiment.py` (run with `python -I experiment.py [seed] [trials]`; no Docker,
no network, no BN254 library required) does three things:

1. **Sign / recovery check** — runs the exact production exponent bookkeeping and
   VW distinguished-point collision detection in groups of order
   `1009, 10007, 100003, 1000003`, over `trials` uniform challenges each, and
   asserts the recovered logarithm equals the true one on every non-degenerate
   collision. Observed: `WRONG = 0` in all groups.
2. **Birthday sanity** — records toy first-collision behavior as qualitative
   support for the walk's random-mapping behavior, at toy scale only.
3. **Ledger re-derivation** — recomputes `log2(M)`, `PER_STEP`, `log2(R_total)`,
   `log2(W)` and the ceil-rounded score from the constants, printing
   `score_ceil_1e6 = 132.880287`. The default invocation is
   `seed = 20261219, trials = 64`; `development-evidence.json` records a
   `trials = 64` run and the derived ledger.

These experiments are evidence only at their stated scope. They do not execute a
production-scale BN254 discrete log, do not measure AArch64 instruction counts,
and do not by themselves prove production success; the production success and
cost claims rest on the analytic arguments of sections 4–5 under the disclosed
random-mapping heuristic.
