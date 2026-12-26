# secp256k1-ecdlp - bounded one-trial parallel Pollard rho (candidate v7)

## 0. Version history

* v1 (`rho-generic-v1-20261226`) was **rejected**: an x-keyed table detects
  negated collisions about half the time, v1 tested only the difference
  relation and aborted the trial, the memory figure implied a 99.98% load
  factor, and the declared experiment timed out.
* v2 (`rho-generic-v2-20261226`, submission
  `71036562-4257-41ce-9a23-1edde2d02483`) fixed all three and was
  **accepted**: official score `128.790417`, `judgment.valid = true`, empty
  rejection reason.
* v3 (`rho-generic-v3-20261226`, submission
  `91bb84c9-a695-43cc-a31e-fa65b5b79e12`) tightened the walk budget to the
  rational cap `N = ceil(sqrt(6*r/5))` and lowered the claimed probability
  from 0.50 to 0.45. **Accepted**, official score `128.596186`.
* v4 (`rho-generic-v4-20261226`, submission
  `82979f1e-f3ac-4050-a9b2-76b49b251322`) is v3 with the source documentation
  corrected. **Accepted**, official score `128.596186`.
* v5 (`rho-generic-v5-20261226`, submission
  `9e58f9a0-5551-49f4-b033-ba78f6a35b29`) sized the budget against the
  *ideal* x-coordinate birthday constant and was **rejected**: the referee
  measured the walk slowdown (`mean_steps/sqrt(q) = 0.9379`) and showed that
  the success probability at the v5 budget is 0.3615, below the 0.39 floor.
* v6 (`rho-generic-v6-20261226`, this candidate) sizes the budget against the
  **measured** walk constant with a certified rational cap rule, makes the
  step-selection mixer unbiased (Lemire reduction over the high bits) and
  cheaper, includes the occupancy bitmap in the peak-memory figure, and
  states the 129-bit slot index.

## 1. Claim

For the full protected secp256k1 target and a uniform challenge `Q = [x]P`,
the concrete bounded one-trial parallel Pollard-rho algorithm with a 32-entry
increment table of known coefficients, described in section 2, can return `x`
with **exploratory success probability at least 0.40**, using at most

* `2^127.878737` reference units
  (1,000 scalar AArch64 instruction equivalents per unit), exactly
  `127878738/1000000`, and
* `2^135.203` bytes of peak total storage,

including all preprocessing, the full capped walk (including failed, degenerate
and spurious-collision outcomes), recovery, verification and output.

The success threshold of the track is `0.39`; `0.40` is claimed, i.e. a
margin of 0.01 above the floor.

## 2. The algorithm

State of a walk: `(X, A, B, salt)` with the invariant
`X = A*P + B*Q = [A + B*x]*P`; the walk starts at `X = Q`, `A = 0`, `B = 1`.
A step selects an increment `i` from a table of 32 points
`T_i = [alpha_i]P + [beta_i]Q` with known `(alpha_i, beta_i)`, and updates
`X += T_i`, `A += alpha_i`, `B += beta_i` (mod `r`).

The `4096` parallel walks of a round each contribute one incomplete affine
addition and share a single Montgomery batch inversion, so one walk step is
one reference operation (the batched incomplete affine addition of
`tracks/docs/COST_MODEL.md`, `C = 1000`).

### 2.1 The algebra of a collision

The visited-point table is keyed by the **x-coordinate**. On a curve of prime
order `r` the x-coordinate takes exactly `r/2` distinct values, because
`X = (x,y)` and `-X = (x,p-y)` share it. Two states with the same key are
therefore either equal or inverse:

* equal, `X_1 = X_2`: `(A_1-A_2)P + (B_1-B_2)Q = O`, so
  `x = (A_2-A_1)/(B_1-B_2)`;
* inverse, `X_1 = -X_2`: `(A_1+A_2)P + (B_1+B_2)Q = O`, so
  `x = -(A_1+A_2)/(B_1+B_2)`.

Both are formed by `collision_candidates()`, each candidate is verified with
`[x]P == Q`, and the walk continues when neither verifies. A candidate that
verifies is the discrete logarithm, because `[x]P == Q` with `Q = [x_0]P` and
`r` prime implies `x = x_0 mod r`.

Degenerate cases: `B_1 = B_2` makes the difference relation `0 = 0` and the
sum relation has denominator `2*B_1`, which is invertible (`r` is an odd
prime); `B_1 = -B_2` makes the sum relation `0 = 0` and the difference
relation has denominator `2*B_1`. `collision_candidates()` filters the
degenerate denominators, so no division by zero can occur. The self-collision
of a state with itself (`A_1 = A_2` and `B_1 = B_2`) yields no solution: the
difference relation is `0 = 0` and the sum relation produces a candidate that
fails verification. It is detected, costs nothing and the walk continues.

### 2.2 The budget

```
N = ceil(sqrt(r * 1358878894097902140903244528545313588595766015208361459771668782679851008/2314998692660241958536728841184458761371773789505823515355587005615234375)) = 260708053186364575627106505405759048129 = 0.7661521093361201 * sqrt(r)
log2(N) = 127.61570275365878
```

### 2.3 The probability model

The x-coordinate birthday rate of an **ideal** random mapping is
`1 - exp(-N^2/r)` (the x-coordinate takes `r/2` values and both relations are
recovered). A Pollard-rho walk is not an ideal random mapping: measured on
toy groups, the mean number of additions until the first x-collision is
`c * sqrt(q)` with `c > c_ideal = sqrt(pi/4) = 0.8862269254527581`. The model
used here is

```
P(N) = 1 - exp(-kappa * N^2/r),  kappa = (c_ideal/c)^2,  c <= c* = 0.95
```

which is the referee's own yardstick for v5, applied with a conservative
constant. At the submitted budget:

| model | value |
|---|---|
| slowdown-corrected, certified constant (`c* = 0.95`) - **claimed** | `0.4000000000000000` |
| slowdown-corrected, measured point estimate (`c = 0.93`) | `0.4131774857401511` |
| ideal constant (kappa = 1) | `0.4440011508680080` |
| point collisions only (kappa/2) | `0.2543466964252140` |

The budget is sized so that the **claimed** model holds at
`P >= 0.40`; every measured `c <= c*` gives a probability at least that
large. The rule is evaluated in exact rational arithmetic (`rho.py`:
`ledger_numbers()`), including a certified upper bound for
`-ln(1 - 0.40)` and certified rational brackets for `pi`.

## 3. Failure paths

1. no collision within the cap - the trial fails and is charged in full
   (probability `0.600` under the claimed model);
2. negated collision - recovered by the sum relation;
3. spurious x-collision - the candidate is rejected by verification and the
   walk continues;
4. degenerate denominator - the candidate is skipped, the other relation is
   tried, otherwise the walk continues;
5. verification failure - the trial fails; no unverified scalar is emitted;
6. preprocessing degeneracy - handled in the increment-table construction and
   charged in the preprocessing line;
7. table pressure - none, the table is static and pre-allocated.

## 4. Limits (what is *not* claimed)

* The birthday model with a measured slowdown factor is a **heuristic**: the
  walk states are not i.i.d. samples, and the classical
  `sqrt(pi r/2)` expectation rests on the same kind of assumption.
* The slowdown factor is measured on toy groups of order at most `10^7` and
  extrapolated to a group of order `2^256`. The budget uses a constant above
  every measured value (by us and by the referee) to absorb that
  extrapolation.
* The mixer is a cheap multiply-xor, not a cryptographic hash; it is unbiased
  by construction (Lemire reduction) but its mixing quality at production
  scale is unverified.
* No production-scale run was performed; no production success theorem, no
  novelty, no production break and no additional security-bit claim is made.
* Instruction counts are analytical AArch64 bounds, not measurements.

## 5. Cost basis

```
H = N = 260708053186364575627106505405759048129                     reference operations (one per walk step)
R = N * 200 + 34,710,848         other instructions
W = H + R/C = 312849663823637490752527806486910892465.648
score = log2(W) = 127.878738
```

The per-step extras (200 Ir) are itemised in `machine.md`; the
preprocessing, verification and output instructions are itemised there as
well. The 4096 parallel walks are summed, not divided by a parallel
speed-up.

## 6. Memory scope

The visited-point table is statically pre-allocated with a load factor of
0.5: `2N` slots of 96 bytes (`32`-byte x-coordinate `||` `A` `||` `B`) plus a
`2N`-bit occupancy bitmap, i.e. `192.25*N` bytes, plus the walk states and
the batch-inversion buffers. Peak total `50121123225078589664311225664257177559856` bytes
(`log2 = 135.2025425416206`). The slot index needs 129 bits
(`log2(2N) = 128.616`), so the addressing is multi-word and is
charged inside the per-step table item.

## 7. Evidence index

| file | content |
|---|---|
| `rho.py` | reference implementation: field arithmetic, Jacobian scalar multiplication, batched affine addition, the walk, dual-relation recovery, exact cost ledger with the certified rational cap rule |
| `experiment.py` | the declared experiment: full-width secp256k1 invariants, toy walks with the production code path, the exact ledger |
| `development-evidence.json` | output of the declared initial run (seed 20261226, 64 trials) |
| `walk-constant.py`, `walk-constant.json` | the walk-constant measurement the probability claim rests on |
| `machine.md` | per-step instruction ledger, memory model, break-even |
| `arithmetic.c` | standalone C reference for the batched incomplete affine addition and the Montgomery batch inversion, with self-tests |
