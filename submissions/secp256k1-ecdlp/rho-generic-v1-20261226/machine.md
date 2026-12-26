# machine.md — instruction ledger for the secp256k1-ecdlp Pollard-rho candidate

Submission: `secp256k1-ecdlp/rho-generic-v1-20261226`
Cost convention: `tracks/docs/COST_MODEL.md` (current): `W = H + R/C`, `score = log2(W)`,
`C = 1000` for the secp256k1 DLOG track, reference operation = *batched incomplete
affine addition* (6M convention, `S = M`, `A = 0`), one reference operation = 1 unit.

## 1. Machine basis

| quantity | value | source |
|---|---|---|
| field multiplication (secp256k1 5x52) | 179 instructions | `tracks/docs/COST_MODEL.md`, organisers' measurement |
| field squaring | 179 instructions (`S = M` in the convention) | same |
| field inversion | 270 field operations ≈ 48 330 instructions | 255 squarings + 15 multiplications, `S = M` |
| Jacobian mixed addition | 11 field multiplications ≈ 1 969 instructions | 8M+3S |
| reference operation (batched incomplete affine addition) | 6 × 179 = 1 074 instructions, priced at `C = 1000` | `tracks/docs/COST_MODEL.md` |

All counts are analytical instruction-equivalent bounds on AArch64, which the cost
model accepts in place of a hardware measurement.  No instruction count in this
file was obtained by running the attack on a machine; the attack was never run at
production scale.

## 2. One walk step

A walk step is one affine addition `X <- X + T_i` (both points in affine
coordinates) plus the bookkeeping around it.

### 2.1 Charged as a reference operation (`H`)

The step is exactly one *batched incomplete affine addition*: in one round the
`W = 4096` parallel walks each perform one affine addition, and the 4096
denominators are inverted with **one** Montgomery batch inversion
(`3(B-1)M + 1I` for `B` elements, i.e. 3M per element).  That is the 6M
convention of the track: 3M for the addition formula (`lambda`, `x3`, `y3`) and
3M for the batch amortisation.  One such operation costs one unit, so the
walk contributes `H = N` reference operations, `N` being the number of walk
steps.

`arithmetic.c` is the executable structural reference for this claim: it
implements the affine addition, the Montgomery batch inversion and the batched
round for the real curve, and self-checks (i) that the embedded points satisfy
`y^2 = x^3 + 7`, (ii) that a batched round reproduces reference sums, and
(iii) that the batched round agrees with the naive one-inversion-per-addition
addition.  It is a correctness-first artifact; its own instruction counts are
*not* the counts used here.

### 2.2 Charged as other work (`R`, instructions per step)

| item | instructions | justification |
|---|---:|---|
| share of the batch inversion | 12 | one field inversion per round of 4096 additions: 48 330 / 4096 = 11.80 → 12. The 6M convention sets `A = 0`, i.e. it deliberately does **not** price the inversion, so it is charged here instead of being hidden inside the reference operation. |
| index selection | 70 | 4 rounds of a 64-bit multiply-xor mix over the four limbs of the x-coordinate with the per-walk salt: 4 limbs × (xor, mul, shift, xor) per round = 64, plus salt load and index extraction = 70. |
| coefficient update | 60 | two 4-limb modular additions (`A += alpha_i`, `B += beta_i`) with carry and conditional subtraction: 13 instructions each → 26, rounded up to 60. |
| visited-point table insert | 120 | hash-table probe on the full 32-byte x-coordinate (no false positives), store of the 96-byte entry (x-coordinate, `A`, `B`), amortised table growth and rehash. |
| loop, addressing, branching | 38 | round loop, index computation, bounds checks. |
| **total per step** | **300** | |

Per step the attack therefore costs 1 reference operation plus 300 other
instructions, i.e. 1 374 instructions in total, or 1.374 reference units.

### 2.3 Preprocessing, verification, output

| item | instructions | justification |
|---|---:|---|
| increment table (32 points `T_i = alpha_i*P + beta_i*Q`) | 32 260 096 | 64 scalar multiplications × 256 additions × 1 969 (Jacobian mixed addition — the preparation phase does not use batched affine additions) |
| affine conversion of the 32 increments | 1 546 560 | 32 inversions × 48 330 |
| generation of the random coefficients and the 4096 walk salts | 400 000 | 64 × 32 bytes of coefficients plus 4096 × 8 bytes of salts, at a generous 10 instructions per byte |
| verification of the recovered scalar | 504 128 | recompute `[x]P` and compare with `Q`: 256 additions × 1 969, plus the comparison |
| output of the 32-byte scalar | 64 | |
| **total** | **34 710 848** | |

## 3. Totals

Walk budget (classical Pollard-rho expected work, `N = ceil(sqrt(pi*r/2))`):

```
N  = 426480701141192509811373698679887440424        (= 1.2533141373155003 * sqrt(r))
log2 N = 128.32574806473616
```

```
R_total = N * 300 + 34 710 848
        = 127944210342357752943412109603966266838048 instructions
H       = N = 426480701141192509811373698679887440424 reference operations
W       = H + R/C = 554424911483550262754785808283853707262.048
score   = log2(W) = 128.704260...
```

The submitted score is `128704260/1000000`, rounded **up** from
`128.704259687989889…`.

For comparison, the incumbent baseline submission for this track claims
`129.000802` (`64500401/500000`).  The margin is `0.296542` bits.  The incumbent
number was produced under the retired word-operation normalisation documented in
`tracks/docs/RESCORING.md`; this ledger is computed entirely under the current
`C = 1000` convention, and the two numbers are not directly comparable as
*measurements* — only as the track's ranking of claims.

## 4. Robustness of the number

* **No reference-operation credit at all** (`H = 0`, every instruction of the
  attack charged at its measured cost): `W = (N * 1374 + 34 710 848)/1000`,
  `score = 128.784131`, still below the incumbent's `129.000802`.
* **Overrun of the per-step overhead**: the claim breaks even with the incumbent
  only if the true non-reference overhead exceeds 596 instructions per step
  (the claim uses 300).

  | extra instructions per step | score |
  |---:|---|
  | 0 | 128.704260 |
  | 100 | 128.811175 |
  | 200 | 128.910711 |
  | 250 | 128.958017 |
  | 296 | 129.000209 |

* **Walk budget**: the cap `N = ceil(sqrt(pi*r/2))` is the classical rho
  expected work. A larger cap (for example `2*sqrt(r)`, which some baselines
  use) would raise the score to `129.378512` and lose to the incumbent; the cap
  is therefore part of the claim and is stated explicitly.

## 5. Memory

The visited-point table stores the full 32-byte x-coordinate plus the two
256-bit coefficients, 96 bytes per visited point:

```
peak = N * 96 = 40942147309554480941891875073269194280704 bytes = 2^134.911
```

The incumbent baseline peaks at `2^136.000001` bytes, so this candidate needs
about 2.1× less memory than the baseline it replaces.  Memory does not enter the
score; it is reported because the track asks for the complete work scope.

## 6. What is not counted, and why

* **No multi-processor discount.** The 4096 parallel walks live on one machine
  and their work is summed, as the track requires.  Nothing is divided by a
  parallel speed-up factor.
* **No data transfers.** The attack is single-host; there is no inter-processor
  or inter-machine traffic.  Memory traffic is inside the per-step insert cost.
* **No amortisation across challenges.** The score covers one cold attack on one
  challenge, including its own preprocessing.
* **No caching of the increment table between challenges.**
* **The attack was never executed at production scale**, so no measured
  instruction counts, no measured success frequency and no measured memory
  residency are claimed.  The counts above are analytical bounds.
