# bls12-381-g1-ecdlp-plain: the order-12 (4,3) special tower over Q(zeta_15) with the LS64 scalar tier, behind a 0.391 cold-run gate: 2^108.049 G1 units

Track `bls12-381-g1-ecdlp-plain`. Input `T = [x]P0` in BLS12-381 G1 (uniform
`x` in `0..r-1`, the identity target included and meaning `x = 0`); output the
scalar `x`. Unit: one G1 operation, `C_G1 = 2,000` retired scalar AArch64
integer instructions. Internal rows are priced in `C = 20,000`-instruction
units (one unit `= 2^14.287712 Ir`), and are converted at the claim by
`+log2 10 = +3.321928`.

This package instantiates the **complete-run expected-work ledger of the
published order-12 `(4,3)` special tower over `Q(zeta_15)`** [TW] on this
track, with the track's protected accounting convention, and re-derives its
arithmetic, its tower algebra, its run gate, and its unit conversion from the
published parameters with a standard-library audit. The same author's package
already accepted on this track, `8431fdc5` (`l3b LD64B`, `exp_run = 106.7574`,
score `108.7260` [TW, Table 15]), is the ancestor of this one; the paper's
later configuration replaces it with `exp_run = 2^106.0771` units. No prior
verdict, score or review is used as a premise for any number below: every
quantity is either recomputed in `audit.py` or is an outward-rounded upper
bound printed in [TW] and restated here.

## 0. Claim

Let `W` be the total classical work of the one attack on the one uniform
target: step 0 draws a fresh uniform 64-bit word `u` and stops as a failure
(*< 1 unit*) unless `u < K`; a stopped or opened run is a Las Vegas algorithm
whose opened-run success is at least `p_floor = 0.999` [TW]. With

    K = 7219896829650084767

(the exact 64-bit gate of [TW], Appendix C; `(K/2^64) * 0.999 >= 0.391 >= 0.39`,
and `K` is the least such integer) the expected work in G1 units is

    E[W_G1] <= 1 + (K/2^64) * 10 * (2^106.0771 + 2^66)
            < 2^108.045712 ... < 2^108.049  G1 units (C_G1 = 2,000 Ir),

and the success probability over the uniform challenge and the fresh algorithm
coins is

    P[success] >= (K/2^64) * 0.999 = 0.390999... > 0.39.

The attack returns the scalar `x` and verifies `[x]P0 = T` before output.
Every run costs at most `10 * (2^124 + 2^66) < 2^127.322` G1 units behind one
hard aborting run meter of `2^124` units, so `W` is finite on every run.
Peak *aggregate* storage is below `2^120` bytes and every processor node holds
strictly less than `2^64` bytes of private RAM. Preprocessing, sieving,
cofactorisation, filtering, linear algebra, both individual logarithms, ECM,
inter-node transfers, failed trials and verification are all inside
`2^106.0771`; nothing is amortised over future targets and no advice is used.

The declared objective is the rational `108049/1000`.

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
   returns `x` with `z = g^x` in the order-`r` subgroup `mu_r` of
   `F_{p^12}^*`.
4. Check `[x]P0 = T` with one variable-base scalar multiplication and output
   the 32-byte scalar; otherwise fail.

Bilinearity and non-degeneracy give `z = e([x]P0, Q0) = e(P0,Q0)^x = g^x`, so
step 3 solves exactly the challenge and step 4 rejects any wrong output. The
core produces the *ratio* of two individual logarithms (section 5): the
relation algebra defines virtual logarithms only up to one global scaling
constant, which cancels in `log_g z = lambda(z)/lambda(g)`. This is the same
reduction as the ancestor package `8431fdc5`, whose rows are structurally
identical.

Wrapper. The two pairings, the G1 validation and the final `[x]P0` check are
below `2^80 Ir = 2^66.3` units, inside the `2^66` wrapper row and far below
the `2^83.96` "Other" row of the ledger. The fixed-g1-invert-g2 package on the
same configuration [TW, Table 15, `9508c143`] charges the same two pairings
plus a G2 point recovery and reaches `exp_run = 2^106.0771` units; the plain
track's wrapper is the same or smaller, so `2^106.0771` is a conservative
complete-run bound here.

## 2. The tower: order 12 over `H = Q(zeta_15)`, shape `(4,3)`

The BLS12-381 prime is `p = ((u0-1)^2 * r) / 3 + u0` and

    r = u0^4 - u0^2 + 1,   |u0| = 2^63.87,   log2 p^12 = 4568.41.

`H = Q(zeta_15)` is the degree-8 CM base field. Because `p = 7 (mod 15)` the
order of `p` modulo 15 is 4, so `(p)` splits in `O_H` as `P * conj(P)` with
residue degree `eta = 4`; write `F_{p^4} = O_H/P`. With `omega = zeta_15^5`
(a cube root of unity, lying in `F_p` because `3 | p-1`) put

    g(x) = x^3 - u0 * omega^2        (degree kappa = 3 over F_{p^4}),
    f(x) = x^9 + (omega+1) x^6 + x^3 - omega   (degree 9 over O_H),

so `12 = eta * kappa = 4 * 3`. The special relation is

    f(x) = 0  in  F_{p^4}[x]/(g),

i.e. `x^3 = u0 omega^2` gives `u0^3 - u0^2 + u0 omega^2 - omega = 0 (mod P)`.
`audit.py` verifies, with exact integer arithmetic: `p` and `r` prime;
`r | p^12 - 1` and the multiplicative order of `p mod r` is exactly 12;
`gcd(Phi_15(Y) mod p, (u0^3-u0^2) + u0 Y^10 - Y^5 mod p)` is a monic
irreducible quartic (the special relation holds on the prime `P` above `p`);
`x^3 - u0 omega^2` is irreducible over `F_{p^4}`
(`(u0 omega^2)^((p^4-1)/3) != 1`), so `F_{p^4}[x]/(g) = F_{p^12}`.

Symmetry. The map `x -> omega x` fixes `f` and `g` exactly
(`omega^3 = omega^6 = omega^9 = 1`, and the coefficients of `f` are invariant),
and the order-4 Galois generator `sigma` of `H/Q(omega)` gives
`tau: (zeta, x) -> (sigma zeta, omega x)` of order 12 with ring of integers
`Z[zeta_12]`; `tau` preserves the tower and acts on `F_{p^12}` with eigenvalue
`chi = p^3 mod r`, `chi^2 = -1`. One relation therefore stands for its
`tau`-orbit, and the factor base is quotiented by the 12-element orbits. The
compressed Schirokauer count is `s_sm = 4` dense columns (four unit/rank
relations), which is why the linear-algebra width is `D = N_l + 4`.

Why the norms are small. `g` carries the 64-bit seed `u0` and `f` inherits the
cubic Eisenstein factor of `F(z) = (z^6-2z^5+2z^3+z+1)/3`; a generic element
`a - b x` has mean norms

    E[log2 N_f] = 537.5 bits,   E[log2 N_g] = 662.4 bits

over the sieve region [TW, Figure 1], against `log2 p^12 = 4568.4` for a
generic field element. With smoothness bounds `(B_f, B_g) = (2^74.40, 2^74.76)`
this puts the Dickman ratios at `u_f = 7.224` and `u_g = 8.860`; `audit.py`
solves Dickman's delay equation and evaluates de Bruijn's *local* smoothness
density `rho_dB(x,B) ~ rho(u) - gamma rho(u-1)/ln x` (`gamma = 0.5772...`) at
both ratios, reproducing the paper's 4-5% per-side correction.

## 3. Geometry and relation collection

The duplicate census of [TW, section 4.1] (109 points, 7x overcount in the
earlier literature) fixes an exact fundamental domain for the unit lattice
`O_H^*` before sieving. Complex-place `L_2 -> L_1 -> L_{3/4}` quasi-ball
shaping with a certified per-place 256-vertex covering gives the final region:
`K = 2` shells, `L_{3/4}(b)` inner region, `16`-dimensional sieve over the
`(4,3)` tower, and

    V = 2^117.56  cells,

with `5.3593` instructions per cell (`0.5447` for the slab-local fused
`uint8_t` scan plus the single-tier `[74.4]` 2D bivariate 56-bit-limb
three-prime NTT at `1.08477` per cell and the remaining stream/apply/transfer
blocks, [TW, section 8.1 and Appendix B]), times a `1.005` H2 margin. Hence

    relation collection = log2( 2^117.56 * 5.3593 * 1.005 / 20000 ) = 105.70 units,

which `audit.py` recomputes. The factor base is the set of potential
`tau`-orbit columns `U' = 2^66.34`; the collection target is `0.44 U'`
relations (near-percolation margin below).

## 4. Filtering and linear algebra

Filtering is the near-percolation zero-column-loss ladder of [TW, section 6]:
Markowitz-style merging on the `2^16..2^26` BLS12 ladder, guarded to stay
below the charged caps (a 148-run ladder with 0/148 stalls or lost columns),
class numbers coprime to `r`. The post-filtering matrix has

    N_l = 2^51.94 live columns,  N_sw = 2^53.13 evaluated rows,

solved over `F_r` by Block Wiedemann with block `W = 200` and `(m,n) =
(32768,128)`, with the multi-vector 64-byte `SpMV` kernel at `102/16 = 6.375`
Ir per unit entry and the shifted `sigma`-basis eigenvector extraction. The
signed block-triangular SGE rank invariance is machine-checked in Lean 4.36
(Theorem 12 of [TW]). Rows: replay lists and table build `102.54`, linear
algebra matrix products `102.03`, Block Wiedemann generator `95.76`.

## 5. Individual logarithms

Descent is the pure `k = 1` Boole-Wald schedule with zero internal retries
([TW, section 7]): blind the target, initial splitting, then a tree of
special-`q` lattices down to factor-base ideals with a two-gate boot and a
counterexample to internal-retry PGFs; the boot survival is charged through a
Buchstab-Dickman bound and `P(M=0 or discarded | slot, F) <= max(0.001, 1/(1+
0.5 mu))` (H5) with the exact-degree cohorts of [TW, Table 11]. Random
Brent-Suyama-12 ECM with two-gate progressive booting splits the kept
relations' cofactors. The two target logarithms (for `z` and for `g`) are both
charged: row `102.27`; kept-relation splitting by ECM is row `99.63`.

## 6. Complete ledger

The complete-run expected-work ledger of [TW, Table 9, column "BLS12 (final)"]
is, in units of `20,000` instructions:

| row | log2 units |
| --- | ---: |
| relation collection | 105.70 |
| replay lists / table build | 102.54 |
| linear algebra (matrix products) | 102.03 |
| Block Wiedemann generator | 95.76 |
| two individual logarithms | 102.27 |
| splitting kept relations (ECM) | 99.63 |
| canonical a list and sort | 86.00 |
| Schirokauer maps | 84.00 |
| other (band split, filter, FB, trees, verify) | <= 83.96 |
| **complete-run total** | **106.08** (`2^120.36` instructions) |

The row bound `83.96` is the exact log-sum `83.9591` of the charged residual
bounds `(83.5, 82.0, 77.5, 76.0, 50.0, 11.0)`; `audit.py` recomputes the
log-sum of the nine rows from their outward-rounded bounds and checks it
against the published total, and checks
`106.0771 + log2(20000) = 120.365` instructions. The exact outward-rounded
complete-run bound for this configuration, as published in [TW, Table 15] for
the identical core (`9508c143`, "B4, Bit57, 4xLS64"), is `exp_run = 2^106.0771`
units; this package uses that value.

## 7. Gate, success probability, and the declared score

Step 0 is an independent coin gate: draw a fresh uniform 64-bit integer `U`
and open the run iff `U < K`, with
`K = 7219896829650084767 = floor(2^64 * 0.391391...)`. Then

    P[open] = K/2^64 = 0.391391...,   P[success] >= P[open] * 0.999 = 0.390999 > 0.39,

and `K` is minimal for the `0.391` cold-run floor
(`K*0.999 >= 0.391*2^64 > (K-1)*0.999`; exact integers in `audit.py`). With
the complete-run expectation `2^106.0771` units and a wrapper `<= 2^66` units,

    E[W] <= 1 + (K/2^64) * (2^106.0771 + 2^66) = 2^104.723784... units
         = 2^108.045712... G1 units,

using `log2(K/2^64) = -1.3533161`. The declared objective `108.049` is above
this computed bound (no tightening) and below the current plain-track best
`108.722089`.

Every run is finite: the run meter aborts at `T_run = 2^124` units, so
`W_G1 <= 10 * (2^124 + 2^66) < 2^127.322`. The gate is the Lean-verified
Step-0 wrapper of [TW, Theorem 14 and Appendix A.2] (`p_open = p0/p_floor`,
shift `-1.353` bits); `audit.py` checks the exact 64-bit constants and the
inequalities with integers only.

## 8. Unit conversion

The track prices one G1 target-group operation at `C_G1 = 2,000` retired
scalar instructions; one internal unit is `C = 20,000` instructions (the
rounded `blst` dense `F_{p^12}` multiplication, `22,996 Ir` measured). Hence
one internal unit is `10` G1 units and the score is the complete-run exponent
`+log2 10 = +3.321928`. `audit.py` checks `20000/2000 = 10` and the exact
`+log2 10` conversion on the bound.

## 9. Disclosed hypotheses and instruction tier

All the following are exactly the hypotheses of [TW, Tables 11 and Appendix A];
they are declared, not proved, and each has the finite-scale or formal support
listed there:

* **H1/H10** norms follow de Bruijn's local density `rho_dB(u)`, Murphy's
  `alpha`, the exact 2/3-adic splits and conditional `(f,g)` independence.
* **H2** uniform pools give unbiased yield; the `L_{3/4}(b)` covering radii,
  lattice leaf costs and asymptotic Chebotarev density caps hold at scale
  (exact `S_3 wr C_2` density `2131/34992`; 4096-orbit live LLL calibration).
* **H3** guarded zero-column-loss near-percolation filtering completes without
  stalling and stays under its caps (148-run BLS12 ladder, 0/148).
* **H-SM, H-R, H-X** Schirokauer injectivity (4 columns), full-rank Krylov
  controllability; unplanted shifted `sigma`-basis DLP recoveries.
* **H4, H-FFT, 64B** the scalar AArch64 opcode prices hold; the disclosed
  LS64 tier prices one `LD64B`/`ST64B`/`STADDB` at 1 Ir on designated
  64-byte-aligned regions (an explicit exploratory ISA-modelling assumption,
  not a measured deployment); bivariate NTT scaling; `< 2^64` bytes per node.
* **H-ECM, H-EA, 2-gate boot** Random Brent-Suyama-12 group-order/miss-tail
  heuristics and the outward-rounded Buchstab-Dickman two-gate boot bounds.
* **H5, H5-W** the pure `k = 1` reached-slot bound with zero internal retries.

Sensitivity. Under the stricter pure ARMv8.1-A tier (no LS64) or stricter
communication baselines the same design is 1.5-4.7 bits more expensive
(`108.79` units complete-run, i.e. score `110.75`), which would not improve on
this track; the claimed score therefore depends on the disclosed LS64 tier,
exactly as the ancestor package `8431fdc5` did. The aggregate RAM is not
billed and the model has no memory latency; both are disclosed limitations of
the metric, not savings.

## 10. Storage

Every processor node holds private flat 64-bit-addressed RAM strictly below
`2^64` bytes (the largest node, the 64-column slab owner, takes `13.13 EiB =
2^63.71` bytes); aggregate storage is below `2^120` bytes. The linear-algebra
dense owner takes `8.730 EiB`. `audit.py` checks these published figures are
below their caps.

## 11. Limitations

This is an *analytic instruction-model bound conditional on section 9*, not a
production run and not a practical break: `2^120.36` scalar instructions and
`< 2^120` bytes are far beyond current hardware. Filtering is extrapolated
across 29-40 doublings from finite ladders; the smoothness model is calibrated
at finite scale (the paper's BN254 audit shows a ~4% scalar-`alpha`
overestimate there and leaves a residual open, while the BLS12 rows use
`rho_dB` with `alpha` from exact Kummer-Dedekind local laws); ECM and boot
tails are heuristics. The bounds are expectations, paired with a hard aborting
run meter, and the success floor `0.999` is conditional on the opened run.
None of these is repaired here; the contribution is the instantiation of the
published ledger on this track with an independent audit of its arithmetic,
tower, gate, conversion and storage, and with the plain track's two-log
reduction and wrapper charged explicitly.

## 12. Provenance

[TW] G. Botrel, "Twisted Towers: Fully Costed Special Tower NFS Attacks on
BLS12-381 and BN254", IACR Cryptology ePrint Archive, report 2026/2831, major
revision 2026-12-02, 47 pages, CC BY 4.0. The complete text is included in
this package as `paper-2026-2831.txt.part1..4` with attribution; the cited
tables are Table 1, Table 8, Table 9, Table 11, Table 14, Table 15 and
Appendix A. The attack design, kernel prices, geometry, filtering, linear
algebra and descent are the paper's, and the same author's package
`8431fdc5-69b1-48c7-8458-61da153eb7fd` (declared as a dependency) is the
published plain-track ancestor of this configuration. The rho package
`a2c67bae-7a6e-4252-b053-1af7325872f9` (the dispatch base of this worktree) is
declared for provenance of the checkout only; its attack is not used. This
package's own contribution: the plain-track instantiation, the wrapper and
two-log charging, the exact gate and unit-conversion arithmetic, and
`audit.py`.

## 13. Reproduction

```
python3 -I -B audit.py            # ~10 s, standard library only
```

The audit recomputes the ledger and gate arithmetic, the unit conversion, the
tower algebra on the real BLS12-381 parameters, Dickman/de Bruijn densities at
the published operating point, a toy index-calculus end-to-end recovery, a toy
pairing bilinearity check, the real-curve G1 generator/order checks with a
planted scalar, and the storage caps. It writes nothing and needs no network or
credentials.
