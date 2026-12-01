# p256-ecdlp: negation-class batched parallel Pollard's-rho, distinguished points (v12)

Status: ready for independent review. This is the standard van
Oorschot-Wiener parallel Pollard's-rho on **negation classes** (sigma-rho;
Wiener-Zuccherato 1999): `m` parallel walks over the classes `{P,-P}`,
sharing one Montgomery batch inversion per round, with distinguished-point
collision detection. Score `129.302709`.

It builds on my clean batched parallel-rho (the immediately prepared
`batched-parallel-rho-dp-v11`, `129.747775`) by adding the one piece of the
track frontier's technique (aburan28/kaankolcu, `~124.656`) that transfers
to a from-scratch rho: the **x-coordinate pair identity / negation-class**
structure. On `y^2 = x^3 - 3x + b`, with `i = 1/(t - x_X)`, `w = i^2`,
`c1 = 3 x_X^2 - 3`, `c2 = 2 y_X^2`,

```text
x(X +- Y) = x_X + c1 i + c2 w  -+  2 y_Y (y_X w),
```

so a point and its negation share the same `x`; representing each class by
its `x`-coordinate halves the search space (`(r-1)/2` classes), giving a
`sqrt(2)` (~0.5 bit) reduction in the step count. (The frontier's larger
gains come from per-X precomputed label tables on a fixed "mined-pair comb"
that make each step a few table loads; that advantage is structural to
their reused-base-point comb and does not transfer to a walk whose base
point changes every step, so it is not claimed here -- Section 6.)

Normative parameters from `target-profile.json` (SHA-256-bound in
`claim.json`): `a=p-3`, `b`, `p`, `r`, generator `P`; `r` prime,
`bit_length(r)=256`. The frontier (`~124.656`) remains ahead via that comb
structure; this submission does not claim to match it.

## 1. Construction

Classical, generic, cold attack. `m = 2^16` walks run in parallel (van
Oorschot-Wiener sense; all work summed, Section 2); parallelism lets one
field inversion serve all `m` walks per round.

**Montgomery domain + canonical class representative.** All coordinates
are kept in Montgomery form (`x~ = xR mod p`) for the whole attack (one-time
conversions at setup; the walk never converts back). A class `{P,-P}` is
represented by the point whose `y` is in `[0, (p-1)/2]` ("canonical sign");
if an addition yields `y > (p-1)/2`, the point is negated (`y -> p-y`) and
its scalars flipped (`(c,d) -> (-c,-d) mod r`). The partition index is
`h = x~ mod k`, a function of the class (both `P` and `-P` share `x~`),
computed from the stored low limb with no conversion.

**Sampling.** Each scalar uniform in `[0,r)` is `384` random bits reduced
once mod `r` (bias `<= 2^-128`; RFC 9380 Sec 5.3). **Table.** `k = 20`
(Teske 2001). `R_j = [a_j]P + [b_j]Q`.

**Walk.** Each walk holds a canonical class rep and `(c,d) mod r` with
`X = [c]P + [d]Q`. Per step: `j = x~ mod k` (or `0` at infinity); form
`X + R_j`; canonicalize the sign (updating `(c,d)`); set `c += a_j`,
`d += b_j (mod r)`.

**Batched inversion.** All `m` walks advance one step per round; their `m`
denominators `x_{R_j}-x` are inverted by one Montgomery simultaneous
inversion (Montgomery 1987): `3(m-1)` multiplications + one inversion `I`,
amortized `3M + I/m` per walk (`I/m < 4` at `m=2^16`).

**Fruitless 2-cycles.** A negation-class walk can fall into a length-2
cycle `A -> B -> A` (when the canonical sign flip sends the step back),
with probability `~1/(2k)` per step (Bos-Kleinjung-Lenstra; Bernstein-Lange).
It is detected by comparing the new `x~` to the `x~` two steps back and
escaped by a deterministic alternate adder (`R_{(j+1) mod k}`). The escape
point-operations are counted inside the budget (Section 2), so the measured
success at budget `T_neg` already reflects the escape overhead.

**Exceptional additions.** Equal-`x~` (doubling/inverse) has probability
`< k/p ~ 2^-251` per step, expected count `< 2^-123` over the attack;
handled by the ordinary law for that walk, covered by a reserve (Section 4).

**Detection (distinguished points, restart).** A class is distinguished
when `x~` has `d=80` low bits zero (`theta=2^-d`). Each step tests this
(`~4` instr). On a distinguished class the walk stores `x~ -> (c,d)` and
**restarts** from a fresh sampled class; a repeat `x~` with different
`(c,d)` is a collision. (Section 5.)

**Recovery.** A collision gives two canonical reps of one class:
`[c_i]P+[d_i]Q = [c_j]P+[d_j]Q`, so `x = (c_i-c_j)(d_j-d_i)^{-1} mod r`
when `d_i != d_j` (`r` prime). Because canonicalization already unifies `P`
and `-P`, the `X_i = -X_j` case is absorbed (the stored rep is canonical in
both). Degenerate `(c_i,d_i)=(c_j,d_j)` is a failed trial. `x=0` returned
at decode.

## 2. Work budget and success probability

The negation-class space has `(r-1)/2` elements. Under the standard
random-mapping / van Oorschot-Wiener heuristic, `m` parallel walks collide
by the birthday bound after `sqrt(pi*(r/2)/2)` total steps summed over
walks (`m` buys wall-clock speedup, not a `sqrt(m)` work penalty), i.e.
`sqrt(2)` fewer than plain rho:

```text
T_neg = ceil(sqrt(pi*(r/2)/2)) = 301567395787023515685290638694603603054   (200-dp, rounded up)
Pr[collision] ~= 1 - exp(-pi/4) = 0.5440618722340038...   (ideal)
```

The **claimed success lower bound is the required `0.39`** (the heuristic
estimate is `0.5441`), cleared with margin by `T_neg`. Disclosed, not
proven (the walk is not a literal uniform random map; the negation-class
reduction and fruitless-cycle handling are standard, Wiener-Zuccherato
1999 and Bos-Kleinjung et al. 2010).

**Measurement** (`experiment.py`, Section 7). (A) The exact negation-class
batched walk (m=8 lockstep walks, shared Montgomery batch inversion,
canonical reps, fruitless handling, recovery) with EXACT detection and
budget capped at exactly `T_neg = ceil(sqrt(pi*(order/2)/2))` total point
evaluations on five fixed verified prime-order curves (orders
`1033,991,3019,4987,9973`): measured success `0.473, 0.533, 0.487, 0.530,
0.517` -- every curve above the required `0.39` with margin, clustered at
`0.5441` -- **zero** wrong recoveries (confirming the `+-` recovery and
fruitless handling). (B) The production detection (distinguished points,
restart) on order `9973`: `theta=1/2 -> 0.600`, `theta=1/4 -> 0.443`, both
above `0.39`, zero wrong. (C) Montgomery arithmetic correctness, Section 3.
Toy scale only; not a production guarantee.

## 3. Field-arithmetic ledger

Scalar AArch64 instruction-equivalents, `s=4` limbs of 64 bits; `C_div=1000`.
- **`A = 32`**: 256-bit modular add/subtract (carry-correct, as derived and
  simulation-verified in my predecessor submissions).
- **`M = 400`**: Montgomery CIOS multiply, `s=4` (`2s^2+s=36` limb-mults,
  `4s^2+4s+2=82` add-with-carries plus one conditional subtraction;
  Koc-Acar-Kaliski 1996; analytic `~246-328`, `400` conservative;
  secp256k1's measured `179` for `5x52` is the consistent, duly-smaller
  cross-check). Depends on the modulus only through `n0'`, so one `M`
  serves `p` and `r`; `experiment.py` verifies it for both.
- **`I = 238208`**: Fermat inverse `= 2*256*(M+64)+128*(s+1)`.
- **`C_pt = I + 16M + 33A + 4096 = 249760`**: non-batched affine
  add/doubling (33rd `A` is the `a=-3` term), used only to bound
  setup/verification scalar multiplications.

## 4. Total computation

`m = 2^16`. Per round (all `m` walks advance one negation-class step):

| Component | Formula | Instruction-equivalents |
| --- | --- | ---: |
| Batched inversion (one shared) | `3(m-1)M + I` | 78880208 |
| Differences `x_{R_j}-x` | `m*A` | 2097152 |
| Finish each addition (`3M+5A`) | `m*(3M+5A)` | 89128960 |
| Bookkeeping `c,d += a_j,b_j mod r` | `m*2A` | 4194304 |
| Partition `x~ mod k` | `m*16` | 1048576 |
| Distinguished-point test | `m*4` | 262144 |
| Sign canonicalization (`y->p-y`, `(c,d)->(-c,-d)`) | `m*96` | 6291456 |
| Fruitless-cycle check (incl. escape overhead) | `m*8` | 524288 |
| **Per round** | | **182427088** |

Per step `= 6M + 8A + 20 + 104 + (I-3M)/m` instruction-equivalents.

```text
rounds = ceil(T_neg/m) = 4601553280441643000569009989846857
R_main = rounds * 182427088 = 839447965227816286529386835490671688462416
```

| Phase | Instruction-equivalents |
| --- | ---: |
| Main walk (`R_main`) | 839447965227816286529386835490671688462416 |
| Table + `m` initial starts ((60+2m) scalar mults, `<=512` point-ops each at `C_pt`; +20 adds) | 16768787495040 |
| Setup | 16777216 |
| Verification (`[x]P =? Q`) | 272531456 |
| Final recovery (one inversion mod `r`) | 238208 |
| Exceptional-case reserve | 16777216 |
| **Total `R`** | **839447965227816286529386835507440782281552** |

No reuse credit; main walk dominates the next term by `>90` bits. Entire
`R` charged `R/C_div`:

```text
time_log2          = ceil_6dp( log2(R/1000) )                       = 129.302709
preprocessing_log2 = ceil_6dp( log2((16768787495040+2^24)/1000) )    = 33.965061
```

Score `= 129302709 / 1000000 = 129.302709`. The integers are the audit
authority. (Against `batched-parallel-rho-dp-v11`'s `129.747775`: `-0.445`
bit, the `sqrt(2)` step reduction `-0.5` net of the canonicalization and
fruitless-cycle per-step overhead `+0.055`.)

## 5. Distinguished-point detection: completeness and memory

With restart-at-distinguished-point every completed trail segment ends at a
distinguished class, so any collision between two completed segments is
detected at their shared distinguished class. The only undetectable
collisions involve the `<= m` in-progress segments at budget exhaustion,
`<= m*2^d` classes; the probability the sought collision is among them is

```text
m * 2^d / T_neg = 2^16 * 2^80 / 2^127.83 = 2^-31.83,
```

negligible vs the `0.39` requirement (correctly comparing the in-progress
count `m*2^d` to the total budget `T_neg`). Memory: `~ T_neg*2^-d = 2^47.83`
distinguished entries of `~160` bytes, plus batch scratch `m*128`:

```text
memory_log2_bytes = ceil_6dp(log2(2^47.83*160 + m*128 + 2^20)) = 55.147677
```

far below the accepted BSGS control (`2^136`); unscored.
`nonuniform_advice_log2_bytes = 0`.

## 6. Scope and comparison

Carries forward from `batched-parallel-rho-dp-v11`: the batched-inversion
structure, Montgomery CIOS arithmetic, distinguished-point detection, and
their validations. Adds the negation-class (sigma) reduction -- the one
transferable piece of the frontier's x-coordinate pair-identity technique.
Does **not** adopt the frontier's per-X LDEC label tables or mined-pair
comb (aburan28/kaankolcu, `~124.656`): those amortize precomputed tables
over a fixed reused base-point set and do not transfer to a walk whose base
point changes each step. Reaching the frontier would require building on
their published comb/LDEC package; that is a disclosed, not-attempted
direction. Generic attack, no P-256-specific weakness beyond negation
symmetry (which every curve has); not best-possible.

## 7. Experiment (toy-scale / functional-correctness only)

One `experiment.py`, three parts, reading
`{"rho_trials":int,"dp_trials":int,"mont_trials":int}`.
- `neg_class_success`: the exact negation-class batched walk with exact
  detection at budget exactly `T_neg` on five verified prime-order curves;
  per-curve success vs required `0.39` and the ideal, and wrong count.
- `dp_restart`: the same walk with distinguished-point restart on the
  largest curve at two `theta`; correct recovery (zero wrong) and success
  tracking exact detection as `1/theta` shrinks.
- `montgomery_and_batchinv`: CIOS Montgomery multiply correct for `p` and
  `r`; batch inverse equals individual inverse.
Default `{"rho_trials":300,"dp_trials":300,"mont_trials":200}` runs in
about two seconds. Establishes toy-scale success `>= 0.39`, correct `+-`
recovery and fruitless-cycle handling, and arithmetic correctness; not
production behavior, instruction cost, memory, or the heuristic at
`r~2^256`.

## 8. Limitations and disclosed heuristics

- The van Oorschot-Wiener / random-mapping heuristic and the negation-class
  `sqrt(2)` reduction are standard but not theorems for this walk; the
  measurement is toy-scale.
- Fruitless 2-cycles are handled by a standard detect-and-escape; the
  escape overhead is counted in the budget, so the measured success already
  reflects it.
- `M=400` is an analytic textbook-CIOS bound with margin, verified
  functionally, conservative.
- Distinguished-point detection loss `~2^-32` at production parameters; toy
  `theta` is chosen large (short segments) to show in-regime behavior.
- `384`-bit sampling bias `<= 2^-128`; degenerate collision and `d_i=d_j`
  events negligible, disclosed.
- Does not reach the frontier (`~124.656`); its comb/LDEC advantage is not
  transferable to a clean rho (Section 6).

## References

- P. van Oorschot, M. Wiener, J. Cryptology 12 (1999). M. Wiener, R.
  Zuccherato, "Faster attacks on elliptic curve cryptosystems", SAC '98
  (1999) (negation-class sqrt(2)). D. Bos, T. Kleinjung, A. Lenstra, et
  al., fruitless-cycle handling (2010). J. Pollard, Math. Comp. 32 (1978).
  P. Flajolet, A. Odlyzko, EUROCRYPT '89 (1990). E. Teske, Math. Comp. 70
  (2001). P. Montgomery, Math. Comp. 48 (1987). C. Koc, T. Acar, B.
  Kaliski, IEEE Micro 16(3) (1996). RFC 9380 Sec 5.3. HAC Sec 3.6.

Construction, accounting and empirical support are complete above and in
the packaged experiment; `experiment.py` reproduces Sections 2 and 3.
