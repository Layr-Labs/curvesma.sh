# STNFS over a special tower, fully charged walks and projections, tighter descent cap: 2^123.35 reference units

Track bls12-381-fixed-g1-invert-g2. One reference unit is a dense F_p12
multiplication at C = 20,000 scalar AArch64 instructions. No auxiliary powers,
advice, smaller targets, future-target amortization or prior results are used.

**What this package is.** It revises `stnfs-v25p-metered-cap` (Yukon submission
df2c97b0, claim 123.5; same folder name without `-v4`) by changes (3) and (4) and a
descent cap of 2^121.7 instead of 2^121.8; that package in turn is the human-accepted `stnfs-aslice-v25p` package
(Yukon submission 11f6b293, score 124, by Gautam Botrel with Claude Code and
Codex; provenance only, its acceptance is not a premise of this claim) with two accounting corrections and two parameter changes, all made in
`model16.py` (plus one new kernel `la_proj.s`) and recomputed by `evidence16.py`;
every other algorithm, kernel, measurement, pool, descent plan and heuristic is
byte-identical. (A) **No block selection.** v25p multiplied the line-sieve and
record-walk costs by the kept-cell fraction 0.8078 of its certified-bound block
cut, but its walkers enumerate the whole region and have no block-skipping
mechanism. This package removes the cut altogether: every cell is walked,
applied, scanned and cofactor-tested and every cell's yield counts (fractions
1.0/1.0), so all relation-collection terms are charged at the measured
full-region kernel costs (607.1 instructions per cell instead of 541.7) and the
yield rises by the 1/0.9617 v25p discarded. (B) **The linear algebra is specified and charged in full** (section 4): the 41
Schirokauer columns (unit ranks 35 + 6, computed exactly in [10d]) are dense
columns inside a square operator, solved by scalar Wiedemann with uniform random
projections and no prescribed right-hand sides; every product pays for the dense
columns, and the dot products, Horner updates and minimal-polynomial step are
charged; [10c] runs the exact procedure over F_r on toy operators. (1) The descent meter cap is
lowered from 2^122.5 to **2^121.7** units (sections 6-7): v25p's modelled
success 0.752 was far above the 0.39 floor, and the lower cap trades that surplus
for work while success stays >= 0.39 even if the descent costs 1.4 times the model.
(2) The linear-algebra dimension pad is **1.5** instead of 2 (section 4): the
padded ratio 1.5 x 0.0511 = 0.0766 (excess 1.35, interpolated from the
embedded 2^17 runs at 1.3 and 1.4) still exceeds the N/U measured at the smallest
simulated scale 2^12 at this excess (0.0667; N/U falls with scale). (3) The
relation excess is **1.35** instead of 1.3, which the higher yield of (A) allows
(margin 0.334 >= 0.30 bits). (4) The measured 84-instruction multiply-accumulate
loop is charged **100** instead of 120. The
section "Changes relative to v25p" at the end lists every edited line.

## Claim

The algorithm below returns Q with e(P,Q) = z for the exact supplied nonidentity
P (Q = infinity for z = 1) with success at least 0.39 over uniform
full-production challenges and fresh coins; the modelled success is 0.571. A
global instruction meter bounds all work, including preprocessing, failures,
restarts, transfers, verification and output, by **2^123.35 units**; the score is
**123.35** (exact rational 2467/20). The ledger (section 8) totals 2^123.291. Distributed storage is at most
2^105 bytes (STORAGE.md) in individually bounded, explicitly addressed objects.
The claim is analytic and exploratory under the NFS heuristics H1-H5 (section
9) with the measurements and checks cited; no full-size run is made.

Every number has one source: `model16.py` and `descent16.py` with `config.json`
and `stats16.b85` (LZMA, base85 JSON); `evidence16.py` recomputes every figure.

## 1. Reduction

Let g = e(P, Q0) (pinned convention `pairing(Q0, P)`), one pairing. P is
nonidentity of prime order r and e is nondegenerate, so g generates mu_r,
z = g^a for a unique a mod r (a = 0 iff z = 1), and Q = [a]Q0 (one G2 scalar
multiplication, about 255 doublings and additions over F_p2). log z and log g are computed against one shared relation and
linear-algebra phase; a = log z / log g mod r.

## 2. Tower, polynomials, automorphism ([0], [0b], [0c])

K_h = Q[y]/h, h = y^6 + y^3 + y^2 - y - 1: Disc(h) = 58673 = 23 x 2551 is
squarefree, so O_h = Z[y]; h is irreducible mod p. f = x^12 - 2y x^10 + 2y^3 x^6
+ y^5 x^2 + (1 + y - y^2 - y^3) (the BLS12 characteristic polynomial in x^2/y)
and g = x^2 + |u| y, u = -0xd201000000010000. [0b] checks that
(u y)^((p^6-1)/2) = -1 in F_p6, so g is irreducible over F_p6 and
F_p[y,x]/(h, g) = F_p12; [0] checks Res_y(h, f(x^2 -> u y)) = 0 mod p. The map
x -> -x is the Frobenius^6 conjugation sigma (log sigma(P) = -log P), so
candidates and unknowns are quotiented by sigma. Murphy alpha is charged at
(5, 1) (rounded up from 4.868, 0.844).

## 3. Relation collection

Candidates are (a, b) in O_h^2 with a - bx B-smooth on both sides, B = 2^69. The
factor base is the relative-degree-1 prime ideals over K_h of norm <= B on both
sides; U = 2^63.451 sigma-orbits (indices fit 64 bits).

**Region and fundamental domain.** Two exact rational forms Q_a, Q_b
(`config.json`); A^2 = 2^21, theta = 1/2; eligible a: a5 > 0, Q_a(a) <= A^2/2;
half-slice b5 >= 1, Q_b(b) <= A^2 - Q_a(a). The canonical a of each unit class
is the least of its exact HNF key class in (Q_a, lex) order, so each relation
orbit of <units, sigma> has exactly one point in the domain; non-primitive pairs
are excluded by an exact HNF test. `lattice_count_bounds.py` certifies counts
within [0.98, 1.02] of the volumes; the model scales work by 2601/2500 and yield
by 2401/2500. The canonical list costs 2^90 units.

**Pool.** 20,000 uniform eligible pairs from seeded indices (`pool12-*.b85`),
2,401 canonical rows with exact norms, primitivity flags and certified
norm-bound statistics; [2] regenerates sampled indices and verifies every field.

**Sieve, thresholds, cofactorisation.** Line sieve for p in [2^8, 2^20), record
walk for p in [2^20, 2^63) (`slice12.c`), primes in [2^63, 2^69] taken by ECM
within the slacks (292, 220). Certified per-block bounds (`embedding_bounds.py`:
rational Rouche root disks, outward-rounded intervals, 64-cell blocks of width
128) give thresholds T = lower - 16 x slack, retaining every B-smooth cell with
omitted mass below slack and bounding survivors' cofactors by slack + 8 bits.
Survivors get exact norms, trial division below 2^20 and ECM (B1 = 5 x 10^4,
99% per prime, 367.76-instruction Montgomery multiplication, `ecm12.c`): 2^40.1
instructions per survivor (the explicit schedule of `ecm16.py` prices 69-bit
primes in a 300-bit cofactor at 99% at 2^37.4, below the charge).

**No block selection.** v25p skipped blocks whose certified bound exceeded a cut
(1285 bits) and discounted the walkers by the kept fraction. This package does not
select: every block of every row is sieved by the full line sieve and record walk
of `slice12.c`, exactly the full-region enumeration that the kernels measure, and
every cell's yield is counted. `model16.py` sets SEL_CELLS = SEL_YIELD = 1.0.

**Yield ([4]).** rels = (va/20000) vb (2401/2500) sum over canonical primitive
rows of w rho(u_f) rho(u_g) r_f r_g 0.99^(lambda_f + lambda_g), with Dickman rho
([1]), retentions r from the finite Euler-product threshold model
(`threshold_model.py`, calibrated on exact smooth integers at B = 2^10..2^14)
and the ECM miss. Retained relations 2^64.219 against 1.35 U = 2^63.884: margin
0.334 bits (pool SE 0.118).

**Cost ([5]).** 607.1 instructions per cell over 2^127.389 cells: bounds, layout
and setups, line path, record walk, routing (36 per record, 8 per cell;
STORAGE.md), apply 7.00, recovery 7.003, scan, zero and cofactorisation, every
term on every cell (no selection discount). Relation collection:
**2^122.3471 units**.

## 4. Filtering and linear algebra

Purge, clique removal and Markowitz merge with coefficients bounded by 255,
simulated on the production occurrence profile (`filtsim.py`; scale 2^17 table
embedded, [6] reruns scale 2^12): at excess 1.35 the embedded 2^17 runs give
N/U = 0.0511 (linear interpolation of the worst seeds at 1.3 and 1.4); the model
charges N = 1.5 x 0.0511 x U = 2^59.7444 (N/U falls with scale: [6] measures 0.0667
at 2^12 and excess 1.35; the padded ratio 0.0766 covers it with 15% to spare, and
[5] asserts this as check `pad_covers_2e12`).

**The linear system.** The unknowns are the N virtual logarithms of the filtered
ideal columns and one unknown per Schirokauer coordinate. The number of
Schirokauer coordinates is the unit rank of each field: [10d] computes the exact
integer norm polynomials N(f)(X) (degree 72) and N(g)(X) (degree 12) and counts
their real roots by exact Sturm sequences (both are squarefree over Q, so real
roots are the real embeddings): K_f has signature (0, 36), unit rank 35; K_g has
signature (2, 5), unit rank 6; so **41 dense Schirokauer columns** (v25p allowed
82). The operator is the square n' x n' matrix A = [M | S], n' = N + 41, formed
by n' of the filtered rows (the remaining excess rows are kept to validate the
solution); M holds the <= 100 small sparse coefficients per row, S the 41 dense
Schirokauer values (full 255-bit elements of F_r) per row. The virtual-log
vector (with its 41 Schirokauer unknowns) is a kernel vector of A; H3 (section
5) is that it spans the kernel.

**Wiedemann solve (scalar, no prescribed right-hand sides).** Draw u and y
uniformly from F_r^n' (the coins), b = A y. Compute the 2n' terms u . A^i b
(2n' products), the minimal polynomial f of this sequence by Berlekamp-Massey,
write f(l) = l^k g(l) with g(0) != 0, form w = g(A) y by Horner (<= n' products
and n' vector updates w <- A w + g_j y), and apply A to w until the next vector
is zero (<= k + 1 more products); the last nonzero vector is in the kernel. In
total <= 3n' + 3 products, 2n' dot products of length n' and n' vector updates,
i.e. 3 n'^2 multiply-accumulates outside the products. If f is the minimal
polynomial of b (failure probability at most deg f / r <= n'/r over u by
Wiedemann's argument) then g(A) A^(k+1) y = 0, and w = g(A) y is nonzero unless y
lies in the kernel of g(A), which has probability <= 1/r because the generalized
null space of a singular A has dimension >= 1 (Wiedemann 1986; Kaltofen and
Saunders 1991). Hence one run fails with probability <= (n' + 1)/r < 2^-195.
The result is checked on the dropped rows; a failed check ends the run as a
failure (no paid retry). [10c] runs exactly this procedure (same order of steps,
same stopping rule) over the production field F_r on square operators with small
sparse entries plus full-size dense columns and a planted kernel (every sparse
column occupied): in 30/30 trials (n' = 40, 80, 160) it returns a nonzero kernel
vector with at most 3n' + 1 products, every toy has exact rank n' - 1 (Gaussian
elimination mod r), and the returned vector is a multiple of the planted one in
all 30 (also for seeds 7, 999, 12345). An earlier toy generator that allowed empty
columns produced one rank n' - 2 operator, for which the method still returned a
valid kernel vector; such corank > 1 cases are excluded at production by H3.

**Cost.** Each product costs, per row, 100 sparse entries at 96 instructions
(STORAGE.md; `la_mac.s` inner loop of 33, [10]) plus 41 dense Schirokauer entries
at 100 instructions per 255-bit x 255-bit multiply-accumulate: `la_proj.s` (an
exact 576-bit lazy accumulator: 4 loads, four 12-instruction 1x4-limb rows, carry
chains of 9, 8, 7 and 6, loop 2 = 84 instructions; [10b] interprets the shipped
loop instruction by instruction on 204 cases including carry-saturating edges
and compares with exact integers). The dot products and Horner updates use the
same kernel. With 3 products per dimension:
sparse entries 2^120.0148, dense Schirokauer entries 2^118.7874, dot products
and Horner updates 2^113.4299 units: **linear algebra 2^120.5384 units** (with
v25p's pad 2 it would be 2^121.3685 and the total 2^123.4487, above this claim:
the pad change is load-bearing; the evidence prints this sensitivity). The
products are distributed over the 20 vector-block owners exactly as v25p's
(STORAGE.md); the dense S rows (41 x 32 bytes per row, 2^70.2 bytes) are stored
with the matrix rows.

**Minimal polynomial.** Berlekamp-Massey on the 2n' = 2^60.82 terms is done by the
fast half-gcd form (Brent-Gustavson-Yun), O(M(n') log n') field operations with
quasi-linear polynomial multiplication (Kronecker substitution into integer
multiplication, since n' exceeds the 2^32 two-adic NTT length of F_r): at most
2^6 x 2^60.82 x 60.82^2 < 2^78.7 field operations at <= 2^9 instructions each,
i.e. < 2^88 instructions = 2^73.7 units. It is charged a separate ledger row of
**2^95 units** (2^21 times this estimate); quadratic Berlekamp-Massey is not used.

## 5. Main-phase success

The main phase succeeds when the relations reach the excess and linear algebra
returns the logarithms of the filtered columns.

- **Relations.** The region and polynomials do not depend on coins or the
  challenge, so the relation count is one fixed number; H1 puts it at
  2^64.219, 0.334 bits above 1.35 U (pool standard error 0.118 bits).
- **Linear algebra.** The matrix is fixed for the target, so its rank is a
  structural property. By Schirokauer's construction the logarithm of
  phi(a - bx) in F_p12 is the sum of the virtual logarithms of the factor-base
  ideals of a - bx and of its Schirokauer-map coordinates, provided (i) r is
  unramified in K_f and K_g, (ii) r divides neither class number and (iii) the
  Schirokauer map is injective on the units of each field modulo r-th powers.
  [13] checks (i): N(f(X)) (degree 72) and N(g(X)) (degree 12) are squarefree
  modulo r and r does not divide disc h = 58673, so r is unramified in Q(x), in
  K_h and in their compositum. [13] also evaluates, as a sanity check that is not relied on, the
  classical bound h(K_g) < 2^225.69 < r from |d(K_g)| < 2^329.97 and the analytic class number
  formula (Louboutin's residue bound for a degree-12 field, kappa <= (e log d/(2(n - 1)))^(n - 1);
  Friedman's regulator bound R >= 0.2052; w <= 42). Those external inequalities are not premises:
  condition (ii) for both K_f and K_g is part of H3, with the same Cohen-Lenstra probability of
  order 1/r. H3 is the
  standard NFS-DL hypothesis: r divides neither h(K_f) nor h(K_g) (a single
  divisibility of a fixed class number by a 255-bit prime; Cohen-Lenstra
  probability of order 1/r), the unit condition (iii) holds (the same kind of
  divisibility), and the filtered matrix over F_r with the Schirokauer columns
  has the line of virtual logarithms as its whole kernel: the excess of 0.35 U
  rows over the N columns leaves no other dependency (a larger kernel would be
  caught by the final pairing check and counted as failure). For the square
  operator of section 4, H3 includes that the n' chosen rows keep this
  property (rank n' - 1). Under H3 the Wiedemann run of section 4 fails with
  probability <= (n' + 1)/r < 2^-195 over the coins u, y; a failed check on the
  dropped rows ends the run as a failure (no paid retry). The bound is not
  load-bearing: the rest of the success budget is 0.571, so total success stays
  >= 0.39 whenever this one LA run succeeds with probability >= 0.684. The
  factor-1.5 dimension pad is for N/U alone.
- **Reconstruction.** Logs of ideals removed by singleton purge are recovered by
  back-substitution through the purged relations. The descent counts every
  ideal with at most two occurrences as having no log (section 6); [6b] runs
  the cascading purge and back-substitution on the [6] system and measures the
  ideals left without a log: the model's count is 9-17 times the measured one
  in every band (DESCENT.md).

Under H1 and H3 the main phase succeeds with probability >= 1 - 2^-190 over the coins;
the claim needs only >= 0.684 from it (section 7).

## 6. Individual logarithms

DESCENT.md specifies the descent: a boot by ECM trials on balls of certified p^6
lattices, then special-q nodes that sieve an exact lattice ball with the
measured `dsieve16.c` kernel, take relations with a two-tier window of children
and recurse with backtracking over the exact child ideals; survivors are
selected by per-cell certified norm bounds. Only base-primitive
cells are counted (fraction 0.9100; the others repeat smaller relations), and
the retention of relations through the survivor test is computed, not measured:
the omitted factor-base mass of a counted cell has an explicit local
distribution (one Hensel bound per root of the side polynomial at every prime
ideal below 2^9, exact for simple roots), and the loss among
relations weights each mass x by the semismooth probability at size m - x
(`retain16.py`); every sieve node retains at least 0.8592 of its relations
([7]). Cofactors are factored by the explicit ECM schedule of `ecm16.py`
(B1, B2, wheel, curves, per-curve operation count and per-curve probability
from Dickman's rho on the curve order; the same procedure is run on random
36- and 40-bit primes in [12]). Relation counts are negative binomial with
shapes set by the toy counts of ideals without a relation, including empty
windows (DESCENT.md); survivors are bounded at each bin's lowest norms.
Factor-base ideals without a logarithm are handled explicitly: their expected
number per relation follows from the main-phase occurrence model, and each node
either discards relations containing one or descends them as further children
(DESCENT.md). The shipped plan (66 nodes and the boot) gives expected two-log
work **2^120.466 units** ([7]). Node failure uses the negative-binomial shape of
the effective window: the empty-window base nodes take r = 0.5. Records carry a
64-bit owner (index >> 40) and a 40-bit offset; the largest ball has half count
2^102.44, so owners stay below 2^62.44 ([7], STORAGE.md). The descent meter caps
both logs at 2^121.7 units (v25p: 2^122.5), so Markov gives P(cap reached)
<= 2^(120.466 - 121.7) = 2^-1.234 = 0.425. The meter is a counter of executed
instructions over the whole descent of both logarithms; when it reaches the cap
the run stops and reports failure, so the cap is a hard bound on descent work
whatever the true descent work distribution is.

## 7. Success

Success >= (1 - 2^-190) x (1 - 2 x 2.02e-03 - 2^-1.234) = **0.571** >= 0.39 (main
phase, two boots, descent cap; with the main phase at only 0.684 instead of
1 - 2^-190, success is still 0.39). The boot term treats the 16 relations' subtrees
as independent (H5); success stays >= 0.39 for any per-log boot failure up to
0.09. Descent costs enter only through the Markov term: at 1.4 times the modelled
expected descent work the Markov term is 0.595 and success is 0.401 >= 0.39
([7] sensitivity line, check `success_at_1p4x_descent`). Markov's inequality is
the only tail bound used; it needs only the expectation, not independence
between the two logarithms or between nodes. Power randomization of the targets makes both
individual-log tasks distributed as the sampled production targets for every P
and z; the final pairing check rejects any incorrect Q.

## 8. Ledger

| component | log2 units |
|---|---:|
| relation collection | 122.3471 |
| linear algebra (sparse entries 120.0148, dense Schirokauer entries 118.7874, dot products 113.4299) | 120.5384 |
| both individual logarithms (metered cap) | 121.7 |
| canonical a list | 90 |
| Schirokauer maps | 88 |
| factor base, roots, ideals | 72 |
| filtering streams, misc | 80 |
| minimal polynomial (fast Berlekamp-Massey; section 4) | 95 |
| verification and output (pairing, G2 scalar multiplication, check) | 11 |

total_log2W_full_ledger = **123.291192**, under the 123.35 claim by 0.059 bits.
With every sieve constant x1.5 relation collection is 2^122.9320 and the total
2^123.6245 ([5]); like v25p's, the claim relies on the measured sieve constants
(H4), and the global meter stops any run that would exceed 2^123.35 units (such
a run counts as a failure). Nothing is amortized.

## 9. Heuristics

H1 smoothness (Dickman/Murphy, alpha (5, 1), exact sampled norms); H1'
retention (Euler-product model calibrated on exact smooth integers); H2 region
(uniform pool, exact flags, certified counts); H3 matrix (Schirokauer
premises: r unramified and h(K_g) < r checked by [13]; r not dividing h(K_f),
the unit condition and the one-dimensional kernel assumed, section 5;
filtering on the production occurrence profile, pad 1.5); H4 kernel cost (KERNELS.md, STORAGE.md);
H5 descent (DESCENT.md: lower sums, negative-binomial recurrence, missing logs,
local omitted-mass distributions, ECM curve orders as random integers).

## 10. Memory and attribution

Storage <= 2^105 bytes (STORAGE.md). Algorithm, models, kernels and package:
Gautam Botrel with Claude Code and Codex; polynomial selection and alpha follow
Guillevic-Singh, filtering CADO-NFS.


## Changes relative to v25p (complete list)

- `model16.py`: `SEL_CELLS = 0.8078 -> 1.0`, `SEL_YIELD = 0.9617 -> 1.0`, `SEL_CUT -> None`
  (no block selection, section 3); `linear_algebra` now charges scalar Wiedemann on the square
  operator with `N_SM = 41` dense Schirokauer columns at `C_PMAC = 120` per multiply-accumulate
  plus `N_DOT = 3` n'^2 dot-product/Horner MACs (section 4); new ledger row `LOG2_GEN = 95`;
  `PAD_N = 2.0 -> 1.5`; `DESCENT_CAP = 122.5 -> 121.7`; `excess 1.3 -> 1.35`; `C_PMAC = 100`.
- New `la_proj.s` (255-bit multiply-accumulate kernel) and `la_checks.py` (its instruction-level
  interpreter, the toy scalar-Wiedemann runs over F_r, and the exact Sturm signature count), run
  as [10b], [10c], [10d].
- `evidence16.py`: `CLAIM = 124.0 -> 123.35`; report lines for [4] (no selection), [5]
  (LA split), [10b]-[10d], the ledger row and the descent-work x1.4 / pad-2 / 2^12-coverage sensitivities; added
  checks `la_proj`, `wiedemann_toys`, `schirokauer_count`, `success_at_1p4x_descent`,
  `pad_covers_2e12`.
- `store16.py`: the linear-algebra storage check uses the new N = 2^59.7444 (14 vector blocks
  of 2^56 elements needed; 20 still allocated).
- The empty v25p `README.md` is removed (verifier file-count limit). Text: this file, `submission.json`, `KERNELS.md` (new kernel row), the cap
  sentence of `DESCENT.md`, and the N / projection sentences of `STORAGE.md`.

Nothing else changes: the tower, polynomials, region, pool, sieve kernels, thresholds,
ECM schedules, filtering simulation, descent plan, retention model, missing-log handling,
heuristics H1-H5 and storage layout are v25p's.

Why the changes are sound. (A) and (B) only add charged work, remove a discount or
replace an unanalysed step by a classical one;
(A) also restores yield that the cut discarded. The cap is enforced by an instruction
meter, so the descent term is exactly the cap; its only effect is on success, through
Markov's inequality applied to the same expected two-log work 2^120.466 that v25p
used (P(cap) <= 2^-1.234). The pad is a safety factor on the measured N/U; at 1.5 it
still dominates every measured N/U value including the smallest-scale (most
pessimistic) one; the LA cost is quadratic in N.
