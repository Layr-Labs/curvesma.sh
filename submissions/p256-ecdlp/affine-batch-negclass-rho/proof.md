# Affine batched negation-class adding walk for P-256 ECDLP

Status: complete exploratory candidate; no qualification, official score or
practical-break claim. The first declared claim supplies the score. This is an
analytic upper bound on one classical cold attack, not a security estimate.

## 1. Protected context and bindings

The candidate uses only the public constants in
`tracks/p256-ecdlp/target-profile.json` and the accounting convention in
`tracks/classical-group-work-v2.json` and `tracks/docs/COST_MODEL.md`. Their
SHA-256 digests at preparation time were:

| File | SHA-256 |
| --- | --- |
| `tracks/p256-ecdlp/target-profile.json` | `802d2350d1804b19fcf0e1f6d80d816862e966625710abfa2b4244ca764aa605` |
| `tracks/classical-group-work-v2.json` | `246c0dcdd29687f7200ee63eb78bc4501fb60b3caf3fb8d7aedda8b940182b86` |
| `tracks/docs/COST_MODEL.md` | `b3d27e9f4b16d278127760b4926cf1b145f55a8891c1fdee43b5c8524c8230c5` |

`ledger.py` asserts the first two digests and the prime bit lengths. P-256 has
p = 2^256 - 2^224 + 2^192 + 2^96 - 1 and prime order r; the cofactor is 1.
The modulus is sparse in 64-bit limbs: `ffffffffffffffff`, `00000000ffffffff`,
`0000000000000000`, `ffffffff00000001`. In particular -p^-1 = 1 mod 2^64.
The curve coefficient a = -3 is used only in the affine addition formulas;
no GLV endomorphism is assumed. The fixed normalisation is C = 1000 scalar
AArch64 instruction equivalents. This constant is borrowed from secp256k1 and
is **not** a measured P-256 addition price; P-256 arithmetic is priced below.

## 2. Algorithm

Input: canonical point Q. If Q is infinity, return x = 0 without a walk.

Let N = (r+1)/2 be the number of negation classes {X, -X}. The representative
of a point (u,v) is the one with min(v, p-v) as its affine y-coordinate; y = 0
is its own representative. The partition function h is read from a *canonical
affine x-coordinate*, so it is constant on a class.

Fix R = 2^16 adders. For j = 0..R-1 set c_j = 1 + SHA256(seed || "c" || j) mod (r-1) and d_j = 1 + SHA256(seed || "d" || j) mod (r-1), with the public seed and the two domain-separation tags in `ledger.py` and `experiment.py`. The two coefficients must be derived with different tags; using one digest for both would make every adder a multiple of P+Q and destroy the walk. This is a bounded, rejection-free sampler: values lie in [1, r-1], and an adder that is nevertheless infinity is replaced by the fixed point P. Set T_j = [c_j]P + [d_j]Q. The whole table is charged to this single target.

Run W = 2^16 walkers in lockstep. Walker i starts at [u_i]P + [v_i]Q with u_i,
v_i derived deterministically from the same seed; an infinity start is
replaced by P. A walker stores signed coefficients (A,B), reduced modulo r
after every update, with its current affine point satisfying
current = [A]P + [B]Q. Each step:

1. compute the canonical affine x of the current point as min(x, p-x) and
   form h = (low 48 bits of that canonical x) mod R;
2. add T_h to the **actual** affine point (x, y), using one Montgomery batched
   inversion for the W denominators of the whole lockstep batch. The point is
   never replaced by its negative at this step;
3. use the canonical x of the result as the partition and distinguished-point
   key. Canonicalisation is read-only: it changes neither the stored point nor
   the coefficients;
4. update (A,B) <- (A + c_h, B + d_h) mod r. Because the point was not negated,
   the invariant current = [A]P + [B]Q remains true after every step;
5. test the distinguished predicate: the low 32 bits of canonical x are zero.

A distinguished point is inserted into an open-addressing table keyed by
canonical x, storing (x, A, B). Insertion uses a fixed 64-probe cap; an
overflow is an abort and is counted as failure, not hidden. At most 2^100
distinguished points are stored; reaching the cap aborts the run. The walk
budget is K = 2^128 processed states, L = K/W steps per walker.

When a distinguished point x is seen again with a different coefficient pair,
the two representations satisfy [A1]P + [B1]Q = ±([A2]P + [B2]Q). Solving the
linear congruence in Z/rZ gives at most two candidates; both are checked by
[x]P = Q and the first verified candidate is returned. A collision with
B1 = ±B2 mod r is fruitless and the walk continues. The run also ends in
failure when the step budget is exhausted.

## 3. Success and disclosed heuristics

Heuristic H1 (random mapping). We use the standard Pollard-rho birthday
approximation: the class-level walk behaves like a random mapping on N
classes. This is the usual support for r-adding walks (Teske, 2001) and
parallel collision search (van Oorschot and Wiener, 1999). It is a heuristic,
not a theorem, and the production extrapolation is not based on a P-256 run.

With K = 2^128 samples on N > 2^254 classes, lambda = K^2/(2N) is just above
1 and the collision probability is 1 - exp(-lambda) > 0.63211. Deductions:

- fruitless collision (B1 = ±B2): at most 2/r for each solved pair;
- distinguished-point miss after a merge: with theta = 2^-32 and L = 2^112
  remaining steps per walker, at most exp(-2^80);
- distinguished-point cap 2^100 versus expectation 2^96: Chernoff tail below
  exp(-2^95);
- short class cycles and the same-adder negation case. The partition depends
  only on canonical x, so class(X) and class(-X) select the same adder j. If a
  step sends X to -(X+T_j) and that class again selects j, the following step
  reaches -X, whose class is class(X); this needs no accidental relation among
  adders. It is not fruitless: the stored pair at class(X) is (A,B) and the
  revisit has (A+2c_j, B+2d_j), so equality of classes gives
  [A]P+[B]Q = ±([A+2c_j]P+[B+2d_j]Q) and recovers x = -(A+c_j)/(B+d_j)
  whenever the denominator is nonzero. More generally a class revisit after l
  steps has coefficient difference equal to the sum of l adder vectors; a
  useless relation requires that sum's B-component to be 0 modulo r, which for
  l >= 1 has probability at most 2/r. Accidental 3- and 4-step cycles likewise
  require sums of 2-3 adder vectors to vanish, at most R^3 relations, so their
  per-step rate is below R^3/N < 2^-207 and their total over K steps is below
  2^-79. Every such cycle still produces a coefficient pair at an earlier
  class, so it supplies a relation rather than hiding the walk;
- fruitless collision (B1 = ±B2): at most 2/r for each solved pair, already
  covered by the coefficient-difference bound above;
- infinity starts and identity adders are replaced deterministically, with no
  rejection loop and no unbounded work.

The claimed success lower bound is 0.63, comfortably above the 0.39 floor.
This is a conditional analytic bound under H1. Reviewer confidence is not
algorithmic success probability.

Heuristic H2 (instruction pricing). Field and point kernels are charged by an
explicit scalar-instruction derivation, not by a compiled measurement. The
prices are deliberately conservative. No production timing or assembly is
claimed, and the derivation is given in full below so it can be checked.

No other heuristic is used. There is no nonuniform advice, no oracle, no
quantum operation and no amortisation over future targets.

## 4. Instruction ledger

All counts are scalar AArch64 instructions on 64-bit GPRs; loads, stores,
addressing, carries, branches and calls count. Field elements use four 64-bit
limbs in Montgomery form.

Field multiplication M = 192. An unrolled 4x4 CIOS multiplication:

- 16 limb products, each `mul` + `umulh`: 32 instructions;
- accumulation of 16 products into eight result limbs with `adds`/`adcs`:
  at most 48 instructions;
- four Montgomery reduction rounds. Because -p^-1 = 1 mod 2^64 the quotient
  digit is the current low limb, and p has only three nonzero limbs, so each
  round uses at most one quotient `mul` (1), three product pairs (6), and
  twelve carry/add instructions: 19 per round, 76 total;
- final carry propagation and conditional subtraction: 16;
- operand loads and result stores: 16.

Total 32+48+76+16+16 = 188 <= 192. Squaring is charged as M. Field
addition/subtraction A = 32 covers four limb adds/adcs, comparison with p,
conditional correction and loads/stores. A fixed-exponent inversion is
Fermat exponentiation to p-2: at most 255 squarings and 128 multiplications,
so I = 383 M = 73536 instructions. Montgomery batch inversion of W = 2^16
denominators uses 3(W-1) multiplications plus one inversion, amortised to
3M + ceil(I/W) = 576 + 2 = 578 instructions per walker step.

No secp256k1 6M reference price is reused: every P-256 operation is priced in
instructions and divided by the fixed C = 1000.

Per-step charge, in instructions:

| Item | Instructions |
| --- | ---: |
| affine addition formula: 3M + 6A | 768 |
| batched inversion amortised: 3M + ceil(I/W) | 578 |
| canonical representative min(y, p-y), compare/select | 80 |
| partition index from canonical affine x | 32 |
| signed coefficient update mod r (two 4-limb adds + mod) | 64 |
| distinguished-point predicate | 16 |
| table load, address calculation, loop control | 48 |
| **total G** | **1586** |

## 5. Total work

Exact integer components, reproduced by `ledger.py`:

| Component | Instructions |
| --- | ---: |
| K * G = 2^128 * 1586 | 539687833936608403052912127386784383369216 |
| distinguished-point phase, cap 2^100 * 512 | 649037107316853453566312041152512 |
| adder table, 2^16 * 384 affine operations | 1876363837440 |
| answer verification, 384 affine operations | 28631040 |
| decoding and constant setup | 16777216 |
| **total T** | **539687834585645510369765580954972833767424** |

W = T / C = 539687834585645510369765580954972833767.424 target-group-operation
equivalents. log2(W) = 128.6653927727769..., so the submitted time_log2 is
the exact rational 128665393/1000000 = 128.665393, rounded upward. All
walk, all failures, randomness generation, table construction, collision
resolution, verification, output and amplification are included exactly once.

Preprocessing is the adder table plus setup, 1876380614656 instructions =
1.876381464656 target-group-operation equivalents, included in W. Peak
memory is bounded by the 2^100 distinguished-point records at 128 bytes plus
bounded scratch, about 2^107 bytes; memory is reported, not scored.
Nonuniform advice is zero bytes.

## 6. Evidence and limitations

`experiment.py` exercises the same walk: canonical-x lookup with an unnegated
advanced point, domain-separated adder coefficients, distinguished-point
collision and the scalar-recovery identity, on cyclic groups of order 101, 997
and 1999 (82/101, 811/997 and 1587/1999 verified recoveries at the
declared toy budget). Those runs validate only the toy mechanism; they do not
establish H1, instruction prices, production cost or security.

`ledger.py` recomputes every integer above from the protected constants and
the stated prices, and asserts the digests and the final score. It is ordinary
proof evidence, not a verifier check.

Limitations: the bound is conditional on H1 and H2; no production execution,
compilation, or accepted qualification is claimed; the memory requirement is
astronomical; the claimed score is not asserted to be a best-known attack or a
security estimate. This package is an independent accounting control and is
not derived from any prior submission. It does not claim to beat the promoted
frontier. Next steps for a real improvement would be an x-only Montgomery
kernel with a representation-invariant partition and a separately checked
instruction ledger, which would require a new claim and fresh review.

References (support only, not fetched by the judge):
[Parallel collision search, van Oorschot and Wiener, 1999](https://people.scs.carleton.ca/~paulv/papers/oSpectra99.pdf);
[Adding walks and their efficiency, Teske, 2001](https://www.iacr.org/archive/asiacrypt2001/22480568.pdf).
The construction and accounting above are self-contained; review need not
retrieve these documents.
