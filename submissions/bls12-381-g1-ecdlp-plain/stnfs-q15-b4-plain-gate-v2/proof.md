# bls12-381-g1-ecdlp-plain: order-12 (4,3) special tower over Q(zeta_15), LS64 tier, 0.391 cold-run gate: 2^108.263 G1 units

Track `bls12-381-g1-ecdlp-plain`. Input `T = [x]P0` in BLS12-381 G1 (uniform
`x` in `0..r-1`, the identity target included and meaning `x = 0`); output the
scalar `x`. Unit: one G1 operation, `C_G1 = 2,000` retired scalar AArch64
integer instructions. Internal rows are priced in `C = 20,000`-instruction
units, and are converted at the claim by `+log2 10 = +3.321928`.

This package instantiates the published complete-run order-12 `(4,3)` special
tower over `Q(zeta_15)` of

> G. Botrel, "Twisted Towers: Fully Costed Special Tower NFS Attacks on
> BLS12-381 and BN254", IACR Cryptology ePrint Archive 2026/2831, major
> revision 2026-12-02, CC BY 4.0

(`[TW]`; full text in `paper-2026-2831.txt.part1..4`) on this track. The same
author's package `8431fdc5` on this track is the older `l3b LD64B`
configuration (`exp_run 2^106.7574`, score `108.7260`, [TW] Table 15); this
package uses the later `(4,3)` final ledger instead. Unlike the earlier
version of this candidate, the complete-run total here is **not** taken from
the paper: it is the log-sum of the nine outward-rounded row bounds below,
computed by `audit.py`; and the descent is charged with a conservative
uniform per-slot bound that does not use the paper's unreported per-slot plan.

## 0. Claim

Step 0 draws a fresh uniform 64-bit word `u` and stops as a failure (*< 1
unit*) unless `u < K`; a stopped or opened run is a Las Vegas algorithm whose
opened-run success is at least `p_floor = 0.999` [TW, Table 7]. With

    K = 7219896829650084767

(the exact 64-bit gate of [TW] Appendix C; `(K/2^64) * 0.999 >= 0.391 >=
0.39`, and `K` is the least such integer), the expected work in G1 units is

    E[W_G1] <= 1 + (K/2^64) * 10 * (2^106.293617 + 2^66)
            < 2^108.262229 < 2^108.263  G1 units (C_G1 = 2,000 Ir),

and the success probability over the uniform challenge and the fresh algorithm
coins is

    P[success] >= (K/2^64) * 0.999 = 0.390999... > 0.39.

The attack returns the scalar `x` and verifies `[x]P0 = T` before output.
Every run costs at most `10 * (2^124 + 2^66) < 2^127.322` G1 units behind one
hard aborting run meter of `2^124` units, so `W` is finite on every run.
Peak *aggregate* storage is below `2^120` bytes and every processor node holds
strictly less than `2^64` bytes of private RAM. Preprocessing, sieving,
cofactorisation, filtering, linear algebra, both individual logarithms, ECM,
inter-node transfers, failed trials and verification are inside the
`2^106.293617` complete-run bound; nothing is amortised over future targets
and no advice is used. The declared objective is the rational `108263/1000`.

## 1. Reduction: plain G1 ECDLP to two logarithms in the GT subgroup

Let `e` be the pairing of the protected target profile
(`py_ecc.optimized_bls12_381.pairing(Q, P)` at the pinned commit), `P0` the
profile G1 generator of prime order `r = u0^4 - u0^2 + 1`,
`u0 = -0xd201000000010000`, and `Q0` the profile G2 generator.

1. Decode and validate `T`: on the curve `y^2 = x^3 + 4`, in G1 (`[r]T = O`).
   If `T = O`, output `x = 0` and stop (cost `< 2^11` units).
2. Compute `g = e(P0, Q0)` and `z = e(T, Q0)` (two pairings; the plain track
   supplies no precomputed pairing value).
3. Run the GT discrete-logarithm core of section 2 on the pair `(g, z)`: it
   returns `x` with `z = g^x` in the order-`r` subgroup `mu_r` of `F_{p^12}^*`.
4. Check `[x]P0 = T` with one variable-base scalar multiplication and output
   the 32-byte scalar; otherwise fail.

Bilinearity and non-degeneracy give `z = e([x]P0, Q0) = e(P0,Q0)^x = g^x`, so
step 3 solves exactly the challenge and step 4 rejects any wrong output. The
core produces the *ratio* of two individual logarithms (section 6): the
relation algebra defines virtual logarithms only up to one global scaling
constant, which cancels in `log_g z = lambda(z)/lambda(g)`.

Wrapper. The two pairings, the G1 validation and the final `[x]P0` check are
below `2^80 Ir = 2^66.3` units, inside the `2^66` wrapper row and far below
the `2^83.96` "other" row of the ledger. The inversion-track package on the
same configuration [TW, Table 15, `9508c143`] charges the same two pairings
plus a G2 point recovery, so the plain track's wrapper is the same or smaller.

## 2. The tower: order 12 over `H = Q(zeta_15)`, shape `(4,3)`

The BLS12-381 prime is `p = ((u0-1)^2 * r) / 3 + u0` with
`r = u0^4 - u0^2 + 1`, `|u0| = 2^63.87`, `log2 p^12 = 4568.41`.

`H = Q(zeta_15)` is the degree-8 CM base field. Because `p = 7 (mod 15)` the
order of `p` modulo 15 is 4, so `(p)` splits in `O_H` as `P * conj(P)` with
residue degree `eta = 4`; write `F_{p^4} = O_H/P`. With
`omega = zeta_15^5` (a cube root of unity, lying in `F_p` because `3 | p-1`)
put

    g(x) = x^3 - u0 * omega^2        (degree kappa = 3 over F_{p^4}),
    f(x) = x^9 + (omega+1) x^6 + x^3 - omega   (degree 9 over O_H),

so `12 = eta * kappa = 4 * 3`. The special relation is

    f(x) = 0  in  F_{p^4}[x]/(g),

i.e. `x^3 = u0 omega^2` gives `u0^3 - u0^2 + u0 omega^2 - omega = 0 (mod P)`.
`audit.py` verifies with exact integer arithmetic: `p` and `r` prime;
`3(p-u0) = (u0-1)^2 r`; `r | p^12 - 1` and the multiplicative order of `p`
modulo `r` is exactly 12; `p mod 15 = 7`; the special relation as a monic
irreducible quartic `gcd(Phi_15(Y) mod p, (u0^3-u0^2) + u0 Y^10 - Y^5)`;
`omega = Y^5` a primitive cube root of unity in `F_{p^4}`; and
`x^3 - u0 omega^2` irreducible over `F_{p^4}`
(`(u0 omega^2)^((p^4-1)/3) != 1`), so `F_{p^4}[x]/(g) = F_{p^12}`.

**Symmetry and its eigenvalue (corrected).** The map `x -> omega x` fixes `f`
and `g` exactly (`omega^3 = omega^6 = omega^9 = 1`), so `x -> omega x` is an
order-3 automorphism of `F_{p^12}/F_{p^4}`. On the residue field
`F_{p^4} = O_H/P` the `p`-Frobenius `phi` acts with order 4 (it is `sigma`),
and on `x`

    x^p = (u0 omega^2)^((p-1)/3) * x = omega^2 * x   (mod (P,g)),

because `x^3 = u0 omega^2` and `(u0 omega^2)^((p-1)/3)` is a cube root of
unity in `F_p`. `audit.py` evaluates this factor exactly and finds it equal to
`omega^2`, so the order-12 tower automorphism is

    tau = phi^11        (11 = 3 mod 4  and  11 = 2 mod 3),

and its eigenvalue on `mu_r` is `chi = p^11 mod r`. Since
`ord_r(p) = 12` and `gcd(11,12) = 1`, `chi` is a *primitive 12th* root of
unity: `audit.py` verifies `chi^12 = 1`, `chi^k != 1` for `k < 12`,
`chi^6 = -1 (mod r)`, and hence that a generic ideal orbit under
`<tau> = <phi>` has exactly 12 elements. (An earlier version of this
candidate wrote `chi = p^3`, which has order 4; that was wrong and is
repaired here.) The factor base is quotiented by these 12-element orbits, and
the compressed Schirokauer count is `s_sm = 4` dense columns, so the
linear-algebra width is `D = N_l + 4`.

Why the norms are small. `g` carries the 64-bit seed `u0` and `f` inherits the
cubic Eisenstein factor of `F(z) = (z^6-2z^5+2z^3+z+1)/3`; a generic element
`a - b x` has mean norms `E[log2 N_f] = 537.5` bits and
`E[log2 N_g] = 662.4` bits over the sieve region [TW, Figure 1], against
`log2 p^12 = 4568.4`. With smoothness bounds `(B_f, B_g) = (2^74.40,
2^74.76)` the Dickman ratios are `u_f = 7.2245`, `u_g = 8.8604`; `audit.py`
solves Dickman's delay equation by unit-interval Chebyshev collocation
(matching the standard table to `4e-6`) and evaluates de Bruijn's *local*
density `rho_dB(x,B) ~ rho(u) - gamma rho(u-1)/ln x` at both ratios,
reproducing the 3.6% and 3.9% per-side corrections.

## 3. Geometry and relation collection (row recomputed)

The duplicate census of [TW, section 4.1] (109 points, 7x overcount in the
earlier literature) fixes an exact fundamental domain for `O_H^*` before
sieving. Complex-place `L_2 -> L_1 -> L_{3/4}` quasi-ball shaping with a
certified per-place 256-vertex covering gives `K = 2` shells, an `L_{3/4}(b)`
inner region, a 16-dimensional sieve, and

    V = 2^117.56  cells,

at `5.3593` instructions per cell: `3.73` sieve plus `0.54` scan and `1.08`
2D-56b three-prime NTT cofactorisation ([TW, section 5.3]), times the `1.005`
H2 geometry margin. Hence

    relation collection = log2( 2^117.56 * 5.3593 * 1.005 / 20000 ) = 105.7015,

which `audit.py` recomputes from the parameters. The factor base has
`U' = 2^66.34` potential `tau`-orbit columns; the collection target is
`0.44 U'` relations.

## 4. Filtering and linear algebra

Filtering is the near-percolation zero-column-loss ladder of [TW, section 6]
(Markowitz merging on the `2^16..2^26` BLS12 ladder, guarded to stay below
the charged caps; a 148-run ladder with 0/148 stalls or lost columns; class
numbers coprime to `r`). The post-filtering matrix has `N_l = 2^51.94` live
columns and `N_sw = 2^53.13` evaluated rows, solved over `F_r` by Block
Wiedemann with block `W = 200` and `(m,n) = (32768,128)`, with the
multi-vector 64-byte `SpMV` kernel at `6.38` Ir per vector entry and a
`15.80` Ir/vector-row streaming price, plus the shifted `sigma`-basis
eigenvector extraction; the signed block-triangular SGE rank invariance is
machine-checked in Lean 4.36 (Theorem 12 of [TW]). Rows: replay lists and
table build `102.54`, linear algebra matrix products `102.03`, Block Wiedemann
generator `95.76` units (all from [TW, Table 9]).

## 5. Individual logarithms: a conservative accounting

Descent is the pure `k = 1` Boole-Wald schedule of [TW, section 7]: fresh
blinding, initial splitting, then a tree of special-`q` nodes (76 single-node
balls covering `2^68.25` to `2^260` bits, radius `R <= 2^75`, Fincke-Pohst
slabs) down to the solved factor base, with Random Brent-Suyama-12 ECM
splitting and a two-gate progressive boot.

Published plan. [TW, section 7.4] states: every node carries expected yield
`mu(b) >= 1100.5`, so by the H5 per-slot bound
`p0(b) = max(0.001, (1+0.5 mu(b))^-1)` each slot fails with probability at
most `p0,max = 1/(1+0.5*1100.5) = 0.001814059`; there are
`c_det = 463` deterministic tree slots; the paper's own optimized plan has
`Phi_tree <= 0.477747` and per-attempt expectation `<= 1.914781`, and its
expected two-logarithm work is `2^102.27` units (boot `2^100.96`, subtree
`2^101.52`).

Our bound (does not use the paper's per-slot plan). By Boole's union bound
over the `c_det = 463` slots, with only the published *uniform* per-slot
bound,

    Phi_tree <= 463 * 0.001814059 = 0.839909,
    E[attempts per logarithm] <= 1/(1-Phi_tree) = 6.246459,

and charging the per-attempt descent work scaled conservatively,

    two-log descent <= 2^102.27 * (6.246459 / 1.914781) = 2^103.975859 units.

`audit.py` recomputes `p0,max`, `Phi_tree`, both attempt factors and the
scaled descent row. The paper's tighter `Phi_tree <= 0.477747` plan would
give `2^102.27` and a score `0.20` bits lower; it is **not** claimed here,
because its per-slot calculations are not part of the submitted material.
The finite-scale support for H5 is the paper's exact-degree `deg-(72,24)`
100-orbit cohort (`0/100` empty balls, raw Fano ratio in `[0.90,1.72] < 2.0`,
95% one-sided limit `2.95%`), together with the failure budgets of [TW, Table
7] (opened-run success `>= 0.999438`). These are diagnostics, not proofs, and
are disclosed as such in section 9.

## 6. Complete ledger

All rows in units of `20,000` instructions. The complete-run bound is the
log-sum of the rows (computed by `audit.py`; it is `0.0005` bits *larger*
than the paper's separately asserted unrounded total `106.0771`, so nothing
is tightened):

| row | log2 |
| --- | ---: |
| relation collection | 105.70 (recomputed: 105.7015) |
| replay lists / table build | 102.54 |
| linear algebra (matrix products) | 102.03 |
| Block Wiedemann generator | 95.76 |
| two individual logarithms (conservative, section 5) | 103.975859 |
| splitting kept relations (ECM) | 99.63 |
| canonical a list and sort | 86.00 |
| Schirokauer maps | 84.00 |
| other (band split, filter, FB, trees, verify), log-sum of (83.5, 82.0, 77.5, 76.0, 50.0, 11.0) | 83.9591 |
| **complete-run total (log-sum of the nine rows)** | **106.293617** |
| in scalar instructions | 2^120.581329 |

## 7. Gate, success probability, and the declared score

Step 0 is an independent coin gate: draw a fresh uniform 64-bit integer `U`
and open the run iff `U < K`. Then

    P[open] = K/2^64 = 0.391391...,   P[success] >= P[open] * 0.999 = 0.390999 > 0.39,

and `K` is minimal for the `0.391` cold-run floor
(`K*0.999 >= 0.391*2^64 > (K-1)*0.999`; exact integers in `audit.py`). With
the complete-run expectation `2^106.293617` units and a wrapper `<= 2^66`
units,

    E[W] <= 1 + (K/2^64) * (2^106.293617 + 2^66) = 2^104.940301 units
         = 2^108.262229 G1 units,

using `log2(K/2^64) = -1.3533160705`. The declared objective `108.263` is
above this computed bound (no tightening) and below the plain-track best
`108.722089`.

Every run is finite: the run meter aborts at `T_run = 2^124` units, so
`W_G1 <= 10 * (2^124 + 2^66) < 2^127.322`. The gate is the Lean-verified
Step-0 wrapper of [TW, Theorem 14 and Appendix A.2] (`p_open = p0/p_floor`,
shift `-1.353` bits).

## 8. Unit conversion

One internal unit is `C = 20,000` instructions (the rounded `blst` dense
`F_{p^12}` multiplication, `22,996 Ir` measured); one G1 target-group
operation is `C_G1 = 2,000` instructions. Hence one internal unit is `10` G1
units and the score is the complete-run exponent `+log2 10 = +3.321928`.
`audit.py` checks `20000/2000 = 10` and the exact conversion.

## 9. Disclosed hypotheses and instruction tier

Exactly the hypotheses of [TW, Tables 7 and 11 and Appendix A], declared, not
proved, each with the finite-scale or formal support listed there:

* **H1/H10** norms follow de Bruijn's local density `rho_dB`, Murphy's
  `alpha`, the exact 2/3-adic splits and conditional `(f,g)` independence.
* **H2** uniform pools give unbiased yield; `L_{3/4}(b)` covering radii,
  lattice leaf costs and asymptotic Chebotarev density caps hold at scale
  (exact `S_3 wr C_2` density `2131/34992`; 4096-orbit live LLL calibration).
* **H3** guarded zero-column-loss near-percolation filtering completes
  without stalling and stays under its caps (148-run BLS12 ladder, 0/148).
* **H-SM, H-R, H-X** Schirokauer injectivity (4 columns) and full-rank Krylov
  controllability; unplanted shifted `sigma`-basis DLP recoveries.
* **H4, H-FFT, 64B** the scalar AArch64 opcode prices hold; the disclosed
  LS64 tier prices one `LD64B`/`ST64B`/`STADDB` at 1 Ir on designated
  64-byte-aligned regions (an explicit exploratory ISA-modelling assumption,
  not a measured deployment); bivariate NTT scaling; `< 2^64` bytes per node.
* **H-ECM, H-EA, 2-gate boot** Random Brent-Suyama-12 group-order/miss-tail
  heuristics and the outward-rounded Buchstab-Dickman two-gate boot bounds.
* **H5, H5-W** the pure `k = 1` reached-slot bound with zero internal retries,
  used here only through the uniform per-slot bound of section 5.

Sensitivity. Under the stricter pure ARMv8.1-A tier (no LS64) or stricter
communication baselines the same design is 1.5-4.7 bits more expensive; the
claimed score therefore depends on the disclosed LS64 tier, exactly as the
ancestor package `8431fdc5` did. Aggregate RAM and memory latency are not
billed by this metric (disclosed, not savings).

## 10. Storage

Every processor node holds private flat 64-bit-addressed RAM strictly below
`2^64` bytes (the largest node, the 64-column slab owner, takes
`13.13 EiB = 2^63.71` bytes); aggregate storage is below `2^120` bytes. The
linear-algebra dense owner takes `8.730 EiB`. `audit.py` checks these
published figures against their caps.

## 11. Limitations

This is an *analytic instruction-model bound conditional on section 9*, not a
production run and not a practical break: `2^120.58` scalar instructions and
`< 2^120` bytes are far beyond current hardware. Filtering is extrapolated
across 29-40 doublings from finite ladders; the smoothness model is calibrated
at finite scale (the paper's measured ~4% scalar-`alpha` overestimate is on
BN254; the BLS12 rows use `rho_dB` with `alpha` from exact Kummer-Dedekind
local laws); the H5 reached-slot bound and the descent plan are heuristics
supported by the paper's finite-scale cohorts, not proved; ECM and boot tails
are heuristics. The descent is charged here with the conservative uniform
per-slot bound, so the score does not depend on the paper's unreported
per-slot plan; the *per-attempt* descent work (`2^102.27` expected at the
paper's own plan) is the paper's outward-rounded figure. The ledger rows
other than relation collection are the paper's outward-rounded bounds; their
kernel opcode tallies and finite-scale ladders are the cited public artifact's
evidence, not re-derived here. The bound is an expectation paired with a hard
aborting run meter, and `p_floor = 0.999` is conditional on the opened run.

## 12. Provenance

[TW] as cited above; Tables 1, 7, 8, 9, 11, 14, 15, section 8, section 9 and
Appendix A are used. The attack design, the tower, the kernel prices, the
geometry, the filtering and linear algebra, the descent scheme and the
hypotheses are the paper's, and the same author's package `8431fdc5` is the
published plain-track ancestor of this configuration. This package's own
contribution: the plain-track instantiation (two-pairing reduction, two-log
ratio, wrapper charged), the corrected `tau = phi^11`, `chi = p^11`
eigenvalue with an exact evaluation of `x^p`, the self-derived complete-run
total, the conservative uniform-slot descent bound, the exact gate and unit
conversion, and `audit.py`.

## 13. Reproduction

```
python3 -I -B audit.py <<< '{}'      # prints one JSON object; ~1 s
```

The audit recomputes the gate, the nine-row ledger log-sum, the
relation-collection row, Dickman/de Bruijn densities, the full BLS12-381
`(4,3)` tower algebra including the corrected Frobenius eigenvalue, the
real-curve G1 generator/order/verification with a planted scalar, a toy
index-calculus run end to end, a toy `k = 2` Tate pairing, the descent
accounting of section 5, the storage caps and the unit conversion. It writes
nothing and needs no network or credentials.
