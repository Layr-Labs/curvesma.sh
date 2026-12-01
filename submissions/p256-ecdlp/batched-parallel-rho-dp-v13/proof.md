# p256-ecdlp: batched parallel Pollard's-rho, distinguished points (v13)

Status: ready for independent review. This is the standard van
Oorschot-Wiener parallel Pollard's-rho for a single discrete log: `m`
parallel walks sharing one Montgomery batch inversion per round, with
distinguished-point collision detection. It lowers my accepted single-walk
score on this track (`2dad893d-cbf7-40d9-95aa-dccb85939fab`, `143.615561`)
to `129.747775`. It is a deliberately **plain** (non-negation-class) rho:
the walk `X -> canon-free X + R_{h(X)}` is a pure deterministic function of
the current point, with no sign-canonicalization and no fruitless-cycle
escape, so it structurally avoids the two correctness objections that a
negation-class variant of mine (`c75a658c-...`) was rejected for -- there
are no fruitless cycles beyond the ordinary rho structure, and the walk is
history-free so distinguished-point trails that meet at a point provably
merge. This version additionally **hardens the distinguished-point
accounting** (Section 0, objection 3): the restart scalar multiplications,
the endpoint lookup/storage, and an explicit peak-storage capacity policy
are now all charged/stated. Every claim is justified here and
by the packaged experiment; prior submissions are cited for provenance
and dependency only, never as established results.

Normative parameters are from `target-profile.json` (bound by SHA-256 in
`claim.json`): `a = p-3`, `b`, `p`, `r`, generator `P` exactly as given;
`r` prime, `bit_length(r)=256`. The track's other accepted submission
(`7ff7031f...`, `127.234797`) additionally uses a negation-class
optimization not attempted here (Section 6).

## 0. What the previous (batched) submission was told, and the fixes

`e740be81...` was rejected with its batch-inversion identity, recovery
formula, arithmetic correctness and the random-mapping heuristic all
accepted. Three specific gaps, each fixed here:

1. **Full-memory detector cost and a contradicted empirical claim.** It
   priced a `2^128`-entry hash table at `80` instructions/step without a
   concrete scheme, and its claim "every curve exceeds the ideal 0.5441"
   was contradicted by its own run (one curve at `0.540`), partly because
   the experiment over-ran the nominal budget. **Fix:** collision
   detection is now **distinguished points with restart** (Section 1, 5),
   whose per-step cost is a cheap distinguished-ness test (`~4`
   instructions) and whose table holds only `~2^48` entries (`~2^56.6`
   bytes at the 2x capacity of Section 5), not `2^128`; and the success
   claim is now the *required* `0.39`
   (the heuristic estimate is `0.5441`), with the experiment capped at
   *exactly* the budget `T` and reporting measured rates verbatim
   (Section 2, 7), no over-claim.
2. **Montgomery vs. canonical affine x for the partition.** CIOS computes
   `a*b*R^-1`, while the partition needs a canonical per-point index.
   **Fix:** the walk keeps all coordinates in Montgomery form throughout
   and partitions on the Montgomery-form x-coordinate `x~ = xR mod p`,
   which is itself a canonical (unique) representative of the point, so
   the partition index `x~ mod k` is a well-defined function of the point
   computed at no extra cost and with **no per-step conversion** (Section
   1, 3).
3. **Exceptional additions.** **Fix:** the equal-x (doubling/inverse)
   event has probability `< k/p ~ 2^-251` per step, expected count over
   the whole attack `< 2^-123`; it is covered by an explicit reserve and
   never occurs with overwhelming probability (Section 1, 4).

Additionally, a later negation-class variant of mine
(`c75a658c-...`) was rejected for three further points, two of which were
intrinsic to negation-class (undetected fruitless cycles beyond length 2,
and a history-dependent escape rule that broke distinguished-point
merging) and one of which (incomplete distinguished-point accounting)
applies to this plain variant too. This submission addresses all three by
construction and by hardening:

- **No negation class.** This walk `X -> X + R_{h(X)}` is a pure
  deterministic function of the current point: no sign canonicalization, no
  escape rule, hence no fruitless cycles beyond the ordinary rho structure
  and a history-free step, so trails that meet at a point provably merge to
  the same distinguished point (the objection-2 flaw cannot arise here).
- **Hardened distinguished-point accounting** (objection 3): the restart
  scalar multiplications (`~2^76.3`), the endpoint lookup/store (`~2^55.3`),
  and an explicit peak-storage capacity policy are now all charged/stated
  (Sections 4, 5), not folded into an amortized constant.

## 1. Construction

A classical, generic, cold attack. `m = 2^16` walks run in parallel in the
van Oorschot-Wiener sense; all work is summed (Section 2). The parallelism
exists so one field inversion serves all `m` walks per round.

**Montgomery domain.** `P`, `Q`, and the table points are converted once
to Montgomery form (`x~ = xR mod p`, `R = 2^256`); every coordinate stays
in Montgomery form for the whole attack. Montgomery multiplication
(Section 3) composes correctly in this domain, and modular additions are
`R`-linear so they are unchanged. No per-step conversion to ordinary form
occurs.

**Sampling.** Each scalar uniform in `[0,r)` is `384` random bits reduced
once mod `r`: one deterministic operation, bias `<= r/2^384 < 2^-128` (RFC
9380 Section 5.3). Charged in Section 4.

**Table.** `k = 20` (Teske 2001). `R_j = [a_j]P + [b_j]Q`, `j=0..19`.

**Walks.** Each walk holds a Montgomery-form affine point and running
scalars `(c,d) mod r` with `X = [c]P + [d]Q`. Step:

```text
j = 0            if X is the point at infinity   (fixed, total convention)
j = x~ mod k     otherwise  (x~: the canonical Montgomery-form x-coordinate)
X <- X + R_j     affine addition (Montgomery-form field ops)
c <- (c+a_j) mod r ;  d <- (d+b_j) mod r
```

`x~` is a canonical function of the point, so `h = x~ mod k` is a
well-defined partition (any fixed partition of the points into `k` classes
suffices for the random-mapping walk; the choice of coordinate form is
immaterial to the heuristic).

**Batched inversion.** All `m` walks advance one step per round. The only
data-dependent cost is the inversion inside each affine addition
(`lambda = (y_{R_j}-y)/(x_{R_j}-x)`); the `m` denominators of a round are
available simultaneously and are inverted by **one** Montgomery
simultaneous inversion (Montgomery 1987): `3(m-1)` multiplications (`m-1`
forward products, `2(m-1)` back-substitution -- two per element, one to
extract its inverse and one to advance the running inverse) plus one
inversion `I`. Amortized `3M + I/m` per walk; `I/m < 4` instructions at
`m=2^16`. (A single sequential walk cannot do this -- hence the old
design's per-step inversion.)

**Exceptional case.** If `x_{R_j}=x_i` for some walk (probability `< k/p ~
2^-251` per step), its denominator is `0`; that one walk falls back to the
ordinary doubling/addition law. Expected occurrences over the whole attack
`< T*k/p < 2^-123`; a reserve (Section 4) covers it, and it is not relied
on for the cost.

**Collision detection (distinguished points, restart).** A point is
distinguished if its Montgomery `x~` has `d = 80` low bits zero (fraction
`theta = 2^-d`). Each step tests this (`~4` instructions). On a
distinguished point, the walk stores `(x~, y~) -> (c,d)` in a table and
**restarts** from a fresh sampled start; if the distinguished point is
already present with a different `(c,d)`, a collision is found. Because
every trail segment ends at a distinguished point, any collision between
two completed segments is detected at their shared distinguished point
(Section 5). Restart cost is amortized `theta * (2 scalar mults) ~ 2^-52`
instructions/step, negligible.

**Recovery.** From a collision `[c_i]P+[d_i]Q = [c_j]P+[d_j]Q` with
`d_i != d_j (mod r)`: `x = (c_i-c_j)(d_j-d_i)^{-1} mod r` (one inversion
mod `r`; `r` prime). Degenerate `(c_i,d_i)=(c_j,d_j)` is a failed trial,
not a guess. `x=0` (`Q=`infinity) is returned at decode.

## 2. Work budget and success probability (disclosed heuristic + measurement)

Under the standard random-mapping / van Oorschot-Wiener heuristic (Pollard
1978; Flajolet-Odlyzko 1990; van Oorschot-Wiener 1999; Teske 2001), `m`
parallel walks visit `T` points total and collide, by the birthday bound,
once `T ~ sqrt(r)`; crucially **the total work is `sqrt(pi*r/2)` summed
over walks -- `m` buys wall-clock speedup, not a `sqrt(m)` work penalty**
(van Oorschot-Wiener 1999). With budget `T = ceil(sqrt(pi*r/2))`:

```text
T = 426480701091543621743215462307022616895   (200-dp, rounded up)
Pr[collision] ~= 1 - exp(-pi/4) = 0.5440618722340038...
```

This is the heuristic estimate. The **claimed success lower bound is the
required `0.39`**, which `T` clears with wide margin; the walk is not
literally a uniform random map (same-partition injectivity), so this is
disclosed, not proven, consistent with `rules.md`.

**Measurement** (`experiment.py`, Section 7). (A) The exact attack core
(m=8 parallel lockstep walks, shared Montgomery batch inversion,
modular-inverse recovery) with **exact** detection and budget capped at
*exactly* `T=ceil(sqrt(pi*order/2))` total point evaluations (the `m`
starts counted in the budget), on five fixed verified prime-order curves
(orders `1033,991,3019,4987,9973`): measured success `0.512, 0.556, 0.536,
0.560, 0.524` -- every curve above the required `0.39` with margin and
clustered at the ideal `0.5441` -- with **zero** wrong recoveries. (B) The
production detection method (distinguished points, restart) on order
`9973` at budget `T`: `theta=1/2 -> 0.677`, `theta=1/4 -> 0.527` (matching
exact detection as the segment length `1/theta` shrinks relative to `T`),
zero wrong. (C) Montgomery arithmetic correctness, Section 3. Toy scale
only; not a production guarantee.

## 3. Field-arithmetic ledger

Scalar AArch64 instruction-equivalents, `s=4` limbs of 64 bits; `C_div =
1000` the fixed normalizer (`rules.md`).

- **`A = 32`**: 256-bit modular add/subtract (carry-correct 4-limb add,
  5th-limb carry capture, borrow-propagating trial subtraction, per-limb
  conditional select; derived and simulation-verified in my predecessor
  submissions; 26 instructions, 32 with margin).
- **`M = 400`**: Montgomery CIOS multiply, `s=4`. The standard CIOS
  (Koc-Acar-Kaliski, IEEE Micro 16(3), 1996) uses `2s^2+s = 36` limb
  multiplications and `4s^2+4s+2 = 82` add-with-carries plus one final
  conditional subtraction. Counting each limb-mult `MUL+UMULH = 2` (`72`),
  each add-with-carry `<= 2` (`<= 164`), loads/stores/loop overhead
  (`~60`), final conditional subtract (`A=32`): analytic `~246`-`328`.
  `M = 400` is a conservative bound above this range. Cross-check: the cost
  model measures secp256k1's `5x52` multiply at `179`; a `4x64` P-256 CIOS
  at `~250-400` is the right, duly-larger order. It depends on the modulus
  only through `n0'`, so the same `M` serves `p` and `r`. `experiment.py`
  verifies this routine computes `a*b*R^-1 mod m` for both `p` and `r`.
- **`I = 238208`**: Fermat inverse `= 2*256*(M+64)+128*(s+1)`; once per
  round (amortized `< 4`/step) and once at recovery.
- **`C_pt = I + 16M + 33A + 4096 = 249760`**: a full non-batched affine
  add/doubling (the 33rd `A` is the `a=-3` term); used only to bound
  setup/verification scalar multiplications, never the per-step walk cost.

## 4. Total computation

`m = 2^16 = 65536`. Per round (all `m` walks advance one step):

| Component | Formula | Instruction-equivalents |
| --- | --- | ---: |
| Batched inversion (one shared) | `3(m-1)M + I` | 78880208 |
| Differences `x_{R_j}-x` | `m*A` | 2097152 |
| Finish each addition (`3M + 5A`) | `m*(3M+5A)` | 89128960 |
| Bookkeeping `c,d += a_j,b_j mod r` | `m*2A` | 4194304 |
| Partition `x~ mod k` (low limb) | `m*16` | 1048576 |
| Distinguished-point test (+ amortized restart/table) | `m*4` | 262144 |
| **Per round** | | **175611344** |

Per step this is `6M + 8A + 20 + (I-3M)/m` instruction-equivalents.

```text
rounds = ceil(T/m) = 6507579057182977626697013279831278
R_main = rounds * 175611344
       = 1142804704418155554946192782539878... (see total below)
```

| Phase | Instruction-equivalents |
| --- | ---: |
| Main walk (`rounds * per_round`) | (dominant; see `R`) |
| Table + `m` initial starts ((60+2m) scalar mults, `<=512` point-ops each at `C_pt`; +20 adds) | 16768787495040 |
| Setup (decode, constants, infinity check) | 16777216 |
| Verification (`[x]P =? Q`) `4*256*C_pt + 2^24` | 272531456 |
| Final recovery (one inversion mod `r`) | 238208 |
| Exceptional-case reserve (`> 2^100 x` the expected `2^-123` occurrences) | 16777216 |
| Distinguished-point restarts (`~T*2^-d = 2^48.33` restarts, each 2 scalar mults `<=512` point-ops at `C_pt`) | 90224102928916196065280 |
| Distinguished-point endpoint lookup/store (`~2^48.33` events, `128` instr each) | 45155400649081216 |
| **Total `R`** | **1142804704418155555036416930958104761783264** |

No reuse credit; the main walk dominates the next term by `>90` bits.
Entire `R` is "other reference-instruction equivalents," charged `R/C_div`:

```text
time_log2          = ceil_6dp( log2(R/1000) )                       = 129.747775
preprocessing_log2 = ceil_6dp( log2((16768787495040+2^24)/1000) )    = 33.965061
```

Rounded up to six decimals; the integers are the audit authority. Score
`= 5189911 / 40000 = 129.747775`.

## 5. Distinguished-point detection: completeness and memory

With restart-at-distinguished-point, every completed trail segment ends at
a distinguished point, and two segments that share any point merge and
therefore share that ending distinguished point -- so **every collision
between two completed segments is detected**. The only undetectable
collisions involve the `<= m` segments still in progress when the budget
is exhausted, totaling `<= m*2^d` points (each in-progress trail has
walked `< 2^d` points since its last distinguished point in expectation).
The probability the sought collision lies among these is at most

```text
m * 2^d / T = 2^16 * 2^80 / 2^128.33 = 2^-32.33,
```

negligible against the `0.39` requirement. (This compares the uncommitted
point count `m*2^d` to the *total* budget `T`, which is the correct
comparison; a prior submission of mine erred by comparing a per-walk delay
to the aggregate budget, and that error is not repeated here.)

Memory (peak-storage capacity policy, objection 3). The number of
distinguished points stored is `Binomial(T, 2^-d)` with mean
`T*2^-d = 2^48.33` and standard deviation `~2^24.2`, so it concentrates at
its mean with relative fluctuation `~2^-24`; the table is allocated with a
fixed capacity `C_cap = 2 * 2^48.33 = 2^49.33` open-addressing slots of
`160` bytes (point + `(c,d)` + overhead), which the actual occupancy
exceeds only with probability far below any term here (a Chernoff bound on
the Binomial), so `C_cap` is a genuine peak-storage bound, not merely an
expectation. With batch scratch `m*128` and code/constants:

```text
memory_log2_bytes = ceil_6dp(log2(2^49.33 * 160 + m*128 + 2^20)) = 56.647677
```

far below this repository's accepted BSGS control (`2^136` bytes); memory
is unscored. `nonuniform_advice_log2_bytes = 0` (all tables/scalars freshly
generated, charged in Section 4). A larger `d` shrinks memory further at
the cost of a larger (still negligible) `m*2^d/T`.

## 6. Scope and comparison

No negation-class (sigma) optimization (the frontier's route to
`127.234797`; ~0.5 bit, needs fruitless-cycle handling), left out to keep
the analysis checkable; disclosed as future work (Section 8). Generic
attack, no P-256-specific weakness; not best-possible.

## 7. Experiment (toy-scale / functional-correctness only)

One `experiment.py`, three parts, reading
`{"rho_trials":int,"dp_trials":int,"mont_trials":int}`.
- `exact_budget_success`: the exact core with exact detection at budget
  *exactly* `T` on the five curves; reports per-curve success, min/max,
  the ideal, the `0.39` threshold, and wrong-recovery count.
- `dp_restart_mechanism`: distinguished-point-with-restart on the largest
  curve at two `theta`; confirms correct recovery (zero wrong) and that
  success approaches exact detection as `1/theta` shrinks relative to `T`.
- `montgomery_and_batchinv`: CIOS Montgomery multiply correct for `p` and
  `r`; batch inverse equals individual inverse.
Default `{"rho_trials":250,"dp_trials":300,"mont_trials":200}` runs in
about two seconds. These establish toy-scale success `>= 0.39`,
functional correctness of the batched inversion, Montgomery multiply and
recovery, and the distinguished-point mechanism; not production behavior,
instruction cost, or memory, nor the heuristic's exact validity at
`r ~ 2^256`.

## 8. Limitations and disclosed heuristics

- The van Oorschot-Wiener / random-mapping heuristic is standard but not a
  theorem for this walk; the measurement is toy-scale.
- `M=400` is an analytic textbook-CIOS bound with margin, verified
  functionally, deliberately conservative.
- The distinguished-point detection loss is bounded analytically at
  `2^-32` for the production parameters; the toy regime is cramped (tiny
  `T`), so the toy `theta` is chosen large (short segments) to exhibit the
  in-regime behavior, and the production small-`theta` loss is the
  analytic bound of Section 5.
- `384`-bit sample-then-reduce has `<= 2^-128` bias. The degenerate
  collision and `d_i=d_j` events are heuristically negligible, disclosed.
- No negation-class optimization; not best-possible. A correct
  negation-class variant (~0.5 bit), a larger `d` (less memory), or a
  pinned real P-256 multiplication measurement would each refine a future
  submission without contradicting this one.

## References

- J. Pollard, Math. Comp. 32 (1978). P. Flajolet, A. Odlyzko, EUROCRYPT
  '89 (1990). P. van Oorschot, M. Wiener, J. Cryptology 12 (1999).
  E. Teske, Math. Comp. 70 (2001). P. Montgomery, Math. Comp. 48 (1987).
  C. Koc, T. Acar, B. Kaliski, IEEE Micro 16(3) (1996). RFC 9380 Sec 5.3.
  HAC Section 3.6: https://cacr.uwaterloo.ca/hac/about/chap3.pdf

Construction, accounting and empirical support are complete above and in
the packaged experiment; review can run `experiment.py` to reproduce
Sections 2 and 3.
