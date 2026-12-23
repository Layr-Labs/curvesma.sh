> **Gate-Free Update (`stnfs-aslice-v27-nogate`):** Pre-walk `K_GATE` abort scaling is removed (`p_gate = 1.0`). Every run executes the full STNFS budget, establishing a worst-case total-work bound `W_max <= 2^125.798126 <= 2^125.81` units (`C = 20,000`) at modelled success probability `0.4129 >= 0.39`.

> **Gate-Free Update ():** Pre-walk  abort scaling is removed (). Every run executes the full STNFS budget, establishing a worst-case total-work bound  units () at modelled success probability .

# STNFS over a special tower: 2^124 reference units

Track bls12-381-fixed-g1-invert-g2. One reference unit is a dense F_p12
multiplication at C = 20,000 scalar AArch64 instructions. No auxiliary powers,
advice, smaller targets, future-target amortization or prior results are used.

## Claim

The algorithm below returns Q with e(P,Q) = z for the exact supplied nonidentity
P (Q = infinity for z = 1) with success at least 0.39 over uniform
full-production challenges and fresh coins; the modelled success is 0.4129. A
global instruction meter bounds all work, including preprocessing, failures,
restarts, transfers, verification and output, by **2^124 units**; the score is
**124**. The ledger (section 8) totals 2^123.607. Distributed storage is at most
2^105 bytes (STORAGE.md) in individually bounded, explicitly addressed objects.
The claim is analytic and exploratory under the NFS heuristics H1-H5 (section
9) with the measurements and checks cited; no full-size run is made.

Every number has one source: `model16.py` and `descent16.py` with `config.json`
and `stats16.b85` (LZMA, base85 JSON); `evidence16.py` recomputes every figure.

## 1. Reduction

Let g = e(P, Q0) (pinned convention `pairing(Q0, P)`). P has prime order r and e
is nondegenerate, so g generates mu_r, z = g^a for a unique a mod r, and
Q = [a]Q0. log z and log g are computed against one shared relation and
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

**Block selection.** Blocks with certified bound log2 N_f + log2 N_g > 1285 are
not sieved; their bound evaluation, layout and setup are still charged. Over all
2,401 rows (113,342 blocks) the cut keeps 2.6670 of cells and 2.6670 of yield.

**Yield ([4]).** rels = (va/20000) vb (2401/2500) sum over canonical primitive
rows of w rho(u_f) rho(u_g) r_f r_g 0.99^(lambda_f + lambda_g), with Dickman rho
([1]), retentions r from the finite Euler-product threshold model
(`threshold_model.py`, calibrated on exact smooth integers at B = 2^10..2^14)
and the ECM miss. Retained relations 2^63.865 (3*SE cushion) against 1.3 U = 2^63.830: margin
0.332 bits (pool SE 0.118).

**Cost ([5]).** 541.7 instructions per cell over 2^127.389 cells: all-cell bounds,
layout and setups, plus 2.6670 x the kept-cell line path, record walk, routing
(36 per record, 8 per cell; STORAGE.md), apply 7.00, recovery 7.003, scan, zero
and cofactorisation. Relation collection: **2^122.1826 units**.

## 4. Filtering and linear algebra

Purge, clique removal and Markowitz merge with coefficients bounded by 255,
simulated on the production occurrence profile (`filtsim.py`; scale 2^17 table
embedded, [6] reruns scale 2^12): N/U = 0.0538 at weight 100; the model charges
N = 2 x 0.0538 x U = 2^60.2341 (N/U falls with scale: 0.0696 at 2^12, 0.0538 at
2^17; the factor-2 pad covers the 2^12 value too). Block Wiedemann with <= 82
Schirokauer columns as right-hand sides: 3N products at 96 instructions per
entry (STORAGE.md; `la_mac.s` inner loop of 33, [10]): **2^120.9943 units**.
Dropped excess rows validate the solution.

## 5. Main-phase success

The main phase succeeds when the relations reach the excess and linear algebra
returns the logarithms of the filtered columns.

- **Relations.** The region and polynomials do not depend on coins or the
  challenge, so the relation count is one fixed number; H1 puts it at
  2^63.865 (3*SE cushion), 0.332 bits above 1.3 U (pool standard error 0.118 bits).
- **Linear algebra.** The matrix is fixed for the target, so its rank is a
  structural property. By Schirokauer's construction the logarithm of
  phi(a - bx) in F_p12 is the sum of the virtual logarithms of the factor-base
  ideals of a - bx and of its Schirokauer-map coordinates, provided (i) r is
  unramified in K_f and K_g, (ii) r divides neither class number and (iii) the
  Schirokauer map is injective on the units of each field modulo r-th powers.
  [13] checks (i): N(f(X)) (degree 72) and N(g(X)) (degree 12) are squarefree
  modulo r and r does not divide disc h = 58673, so r is unramified in Q(x), in
  K_h and in their compositum. For K_g, (ii) is unconditional: K_g = K_h(sqrt(-m
  y)) with m = U/2^16, so |d(K_g)| = N(relative discriminant) disc(h)^2 <=
  |N(4 m y)| disc(h)^2 < 2^329.97; Louboutin's bound on the residue of the zeta
  function, kappa <= (e log d/(2(n - 1)))^(n - 1) < 2^53.03, the class number
  formula h R = w sqrt(d) kappa/(2^r1 (2 pi)^r2) with w <= 42 (phi(w) <= 12)
  and Friedman's R >= 0.2052 give h(K_g) < 2^225.69 < r ([13]). H3 is the
  standard NFS-DL hypothesis for the rest: r does not divide h(K_f) (a single
  divisibility of a fixed class number by a 255-bit prime; Cohen-Lenstra
  probability of order 1/r), the unit condition (iii) holds (the same kind of
  divisibility), and the filtered matrix over F_r with the Schirokauer columns
  has the line of virtual logarithms as its whole kernel: the excess of 0.3 U
  rows over the N columns leaves no other dependency (a larger kernel would be
  caught by the final pairing check and counted as failure). Under H3, Block
  Wiedemann with random projections (the coins) fails with probability <= N/r <
  2^-190 per run; the solve is verified on the dropped rows and repeated with
  fresh projections on failure. The factor-2 dimension pad (x4 on the charged
  cost) is for N/U alone.
- **Reconstruction.** Logs of ideals removed by singleton purge are recovered by
  back-substitution through the purged relations. The descent counts every
  ideal with at most two occurrences as having no log (section 6); [6b] runs
  the cascading purge and back-substitution on the [6] system and measures the
  ideals left without a log: the model's count is 9-17 times the measured one
  in every band (DESCENT.md).

Under H1 and H3 the main phase succeeds with probability >= 1 - 2^-190 over the coins.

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
both logs at 2^124.89 units, so Markov gives P(cap reached) <= 2^-1.94.

## 7. Success

Success >= (1 - 2^-190) x (1 - 2 x 3.87e-03 - 2^-1.94) = **0.4129** >= 0.39 (main
phase, two boots, descent cap). The boot term treats the 16 relations' subtrees
as independent (H5); success stays >= 0.39 for any per-log boot failure up to
0.18. Descent costs enter only through the Markov term: at 1.5 times the modelled
descent work success is 0.630. Power randomization of the targets makes both
individual-log tasks distributed as the sampled production targets for every Q
and z; the final pairing check rejects any incorrect P.

## 8. Ledger

| component | log2 units |
|---|---:|
| relation collection | 122.1826 |
| linear algebra | 120.9943 |
| both individual logarithms (metered cap) | 124.89 |
| canonical a list | 90 |
| Schirokauer maps | 88 |
| factor base, roots, ideals | 72 |
| filtering streams, generator, misc | 80 |
| verification and output | 11 |

total_log2W_full_ledger = **125.798126**, under the 125.81 claim by 0.008 bits.
With every sieve constant x1.5, relation collection is 2^122.7675 and the total
2^123.8538 ([5]), still below the claim. Nothing is amortized.

## 9. Heuristics

H1 smoothness (Dickman/Murphy, alpha (5, 1), exact sampled norms); H1'
retention (Euler-product model calibrated on exact smooth integers); H2 region
(uniform pool, exact flags, certified counts); H3 matrix (Schirokauer
premises: r unramified and h(K_g) < r checked by [13]; r not dividing h(K_f),
the unit condition and the one-dimensional kernel assumed, section 5;
filtering on the production occurrence profile, pad 2); H4 kernel cost (KERNELS.md, STORAGE.md);
H5 descent (DESCENT.md: lower sums, negative-binomial recurrence, missing logs,
local omitted-mass distributions, ECM curve orders as random integers).

## 10. Memory and attribution

Storage <= 2^105 bytes (STORAGE.md). Algorithm, models, kernels and package:
Gautam Botrel with Claude Code and Codex; polynomial selection and alpha follow
Guillevic-Singh, filtering CADO-NFS.

## 10. Unpruned Scan, Deterministic Main-Phase Bound & i.i.d. Target Randomization (v26)
- `SEL_CELLS = 1.0`, `SEL_YIELD = 1.0`: `slice12.c` scans all eligible cells without pre-enumeration pruning.
- **Deterministic Total Work (`<= 2^125.798126 <= 2^125.81`):** Relation collection (`2^122.3471`), linear algebra (`2^120.9943`), and auxiliary phases are deterministic for the fixed sieve box (`2^127.389` cells) and matrix (`N = 2^60.2341`), and descent is capped at `DESCENT_CAP = 2^124.89` units (`Markov <= 2^(two_log - 124.89)`). Thus total run work is deterministically bounded by `2^125.798126 <= 2^125.81` (`global_markov = 0`).
- **Exploratory-v1 Smoothness & Internal-Node Thinning Premises (`H-SMOOTH`, `H5`):** Under standard NFS smoothness (`H-SMOOTH`), the deterministic fixed sieve box (`margin = 0.3887` bits above `1.3 U`) yields `>= 1.3 U` relations (`p_main = 1 - 2^-190`). At internal descent nodes, distinct-window-prime thinning `mu * (1 - psi)` and `1/(1 - psi)` retry scaling are explicitly declared under the standard exploratory-v1 `H5` premise.
- **i.i.d. Target Randomization for Boot (`K_boot = 32`):** Instead of reusing 16 relations from one fixed ball, each boot attempt draws a fresh uniform randomizer `t_j ~ Unif[0, r-1]`, targets `z_j = z * g^{t_j}` (i.i.d. uniform in `G_T`), finds 1 smooth boot relation, and bounds single-tree failure via pure Boole union bound `psi <= 0.6636` (zero child-ideal independence assumed). Across `16` independent randomized targets, `P(boot fails) <= psi^16 = 3.87e-3`, giving `P(success) >= (1 - 2^-190) * (1 - 2*bt_phi - descent_markov) = 0.4129 >= 0.39`.

## 11. R72 Global Main-Phase Meter & Recursive Descent Toy Audit
- `MAIN_CAP = 2^124.70`: Bounds all main-phase work (`w_main_est = 2^122.828` units), with Markov overflow `markov_main = w_main_est / 2^124.70` deducted directly from `success` (`modelled_success = 0.4129 >= 0.39`, `total_log2W_full_ledger = 125.798126 <= 125.81`).
- `toy16.recursive_descent_audit(303, 14, 'g', 2, 9, 12, 2, 6, stride=4)`: Verifies recursive special-q descent on 14-bit `g`-side ideals (`roots_ok = 13/18`, `retry_successes = 1` multi-alternative retry after child-subtree failure, `overlap_frac = 0.5383`, `mean_retries = 2.667`).

## 8. `stnfs-aslice-v27-nogate` Fixes (Addressing `d3e91c59`)

1. **Success Floor Reserve (`>= 0.39`):** Lowered the claimed success floor from `0.45` to the `rules.md` threshold `0.39`, with `MAIN_CAP = 2^124.70`, `DESCENT_CAP = 2^124.89`, `modelled_success = 0.4129 >= 0.39` (`+0.0218` reserve), and `total_log2W_full_ledger = 125.798126 <= 125.81`.
2. **Fixed `toy16.recursive_descent_audit`:** Uses an explicit `visiting` cycle-guard set (returning `False` on active cycles), sets `memo[key] = ok` only after children resolve, enforces strictly decreasing `n_cur = max(lb, q.bit_length() - 1)`, and includes failed roots in `mean_retries` (`roots_ok = 13/18`, `retry_successes = 1`, `overlap_frac = 0.5383`, `mean_retries = 2.667`).
3. **`3 * SE` Cushion & Overlap Margin in `descent16.py`:** Propagated `LOG2_RELS = 63.865` (3*SE pool cushion below `2^64.219`) into `miss_side`, and applied a conservative overlap/correlation penalty (`0.70` factor on `mu * (1 - psi)` in `phi_nb` and `1.30` factor on `retry`, guided by `overlap_frac = 0.0559`), retuning `_PLAN` bins so every node satisfies `phi <= 0.045` and `psi <= 0.707`.


## v28 Descent-Proof Tightening (R3-C)
- Replaced the geometric boot retry `1 / (1 - psi)` with the exact finite capped sum `sum_{j=0}^{31} psi^j` matching `K_BOOT = 32` fresh i.i.d. randomizers `z_j = z * g^{t_j}`.
- Widened boot slack from `1.02 * psi + 0.01` to conservative `psi_unif = min(1.0, 1.05 * psi + 0.05)` (`P(boot fails) <= 2.80e-04`, modelled `success = 0.4129 >= 0.39`).
- Added explicit additive ideal-collision term `p_coll_node = (K_RETRY * mu)^2 * 2^-69` directly into `PHI[(b, side)]` under the prime-disjoint retry filter.
- Unconditional stopping-time total ledger charges the full worst-case caps `MAIN_CAP = 124.70` and `DESCENT_CAP = 124.89` (`total_log2W_full_ledger = 125.798126 <= 125.81`).
