# recover-Q (bls12-381) through two GT logarithms with the STNFS core behind a run gate: expected work 2^112.592288656142 units

Track bls12-381-fixed-g1-invert-g2. Input: a nonidentity P in G1 and z in GT; output Q in G2 with e(P,Q) = z
for the exact supplied P (Q = infinity for z = 1). The score unit is one dense F_p12 multiplication, C = 20,000
scalar AArch64 instruction equivalents. No advice, smaller targets or amortization
are used. Predecessor work is credited at the end; no prior verdict is a premise.

## Claim

W is the total classical work of the one attack on the one target. Step 0 is a run gate (kaankolcu's device, Provenance): draw a 64-bit word u;
unless u < K = 7200350486660386459, stop as a failure (< 1 unit). K is the least integer with K x 0.99915 >= 0.39 x 2^64. Under H1-H5, H-EA, H-X and
H-FFT (section 9) the algorithm below returns such a Q with probability >= 0.99915 once past the gate (section 7); u is independent of the challenge and the
other coins, so success is at least 0.39 over uniform challenges and fresh coins, and

    E[W] <= 1 + (K/2^64)(2^113.9495158148 + 2^66) < 2^112.592288656142  dense-Fp12 units (C = 20,000).

2^113.9495158148: section 8's rows: every-run bounds (collection and linear algebra are the same in every run; their measured means carry + 2 SE) except two at expected work, the two logarithms, 2^109.277 (section 6), and the ECM split of kept relations (section 3). The score 112.596160059442 is an
expectation, not a bound on every run: all work of a run (preprocessing, both logarithms, failures, restarts, field map, pairing, scalar multiplication,
verification, output) is at most

    W <= 2^125.0006533953 + 2^66 < 2^125.000653395301  units.

Conventions. Bounds round in the safe direction; evidence16.py checks each against its unrounded value
(declared_bounds) and reruns the checks cited [n]. Model:
stats16.b85 (config, pool_d), the constants of model16.py and descent16.py (owner10.install: C_ROW
500; c39 kernel krylov5c.s).

## 1. Reduction (fixed P: two GT logarithms) and field map

With the pinned reduced pairing e and the public generator Q0 of G2:

0. Run gate (Claim): draw u; if u >= K, fail.
1. Check P (on curve, [r]P = infinity, P != infinity) and z (z^r = 1). If z = 1 return Q = infinity.
2. g = e(P, Q0) (pinned pairing(Q0, P), protected encoding).
3. Map g and z into the core's tower (appendix A, field map).
4. Run the core on (g, z) under its meter and node counter (any failure is a failure): a = log_g(z) mod r.
5. Q = [a]Q0; output Q if e(P, Q) = z, otherwise fail.

GT has prime order r and e is nondegenerate: for the supplied P, g generates GT, z = g^a for a unique a mod r, e(P, [a]Q0) = z. For uniform P, g is uniform on GT minus {1}, independent of the uniform z: the core's input law. The
field isomorphism preserves z = g^a; the final check rejects any wrong output.

One relation/LA phase serves log z and log g (section 6; 2/r charged). Wrapper below 2^80 instructions (pairing, scalar multiplication, check < 2^50, field map < 2^67, appendix A):
2^65.71 units, a 2^66 row. Wrapper failure: field map below 2^-48.

## 2. Tower, polynomials, automorphism ([0], [0b], [0c], [14])

K_h = Q[y]/h, h = y^6 + 2y^4 - 2y^3 - 2y^2 - 1, irreducible mod p. Disc(h) = 2^13 x 19^2; O_h has no power basis:
common12.py fixes a Z-basis e_0 = 1, ..., e_5 of O_h (index 4 over Z[y]); [0c] certifies maximality (19: Dedekind;
2: runs16.py, 2 O_h = (w)^2 (pi4)^2 with (w), (pi4) maximal of norms 2, 4): Disc(O_h) = 2^9 x 19^2. With w = y + 1 (N(w) = 2), f = w^6 F(x^2/w)
= x^12 - 2w x^10 + 2w^3 x^6 + w^5 x^2 + w^6 (F the BLS12 polynomial) and g = x^2 + |u| w, u = -0xd201000000010000. [0b] checks
(u w)^((p^6-1)/2) = -1 in F_p6, so F_p[y,x]/(h, g) = F_p12; [0] checks Res_y(h, f(x^2 -> u w)) = 0 mod p.
Twisted symmetry. sigma(y) = -y^5 - 2y^3 + 2y^2 + 2y is an automorphism of K_h of order 2, c = (y^5 + 3y^3 - 3y^2 - 3)/2
a unit with c sigma(c) = -1; tau: (y, x) -> (sigma y, c x) maps f to c^12 f and g to c^2 g ([0b]), tau^2 = (x -> -x). On F_p12 tau is Frobenius^3 ([0b]: sigma(y) = y^(p^3), (u w)^((p^3-1)/2) = c), so
log tau(P) = chi log P with chi = p^3 mod r, chi^2 = -1. One relation stands for its tau-orbit (4 pairs) and the factor
base is quotiented by tau-orbits of 4 ideals. Murphy alpha (charged at (0.29, 0.75));
[14] recomputes it (Kummer-Dedekind for odd p, exact local laws at 2 from runs16.py: f -1, g -1.39998):
(-0.047244, 0.706684) over p <= 2000, (0.285135, 0.745775) over p < 50000, both below.

## 3. Relation collection

Candidates: (a, b) in O_h^2 with a - bx B-smooth on both sides, B = 2^69.5; factor base: relative-degree-1 ideals of
norm <= B, U' = 2^62.941 tau-orbits (U/2: orbits of 4 ideals; U = 2^63.941).

Region. Exact rational forms Q_a, Q_b (stats16 config), A^2 = 2^21. Pool (common12.regenerate_pair): uniform on theta = 3/8 (a5 > 0, Q_a(a) <=
(3/8) A^2; b uniform in the half-slice b5 >= 1, Q_b(b) <= A^2 - Q_a(a)). Region, by 2-adic class of a. Cells with a in P2 (class Y, flag p2a; X: the rest) carry exactly 2^6 in N_f whatever b is (below; all 144,173 primitive pool rows): a Y slice is richer per cell by the rows' own yield law (model16.a2). Class scales s = (47/50, 103/100) (model16.CLS): a5 > 0, Q_a(a) <= s_c (2608/8000) A^2; b5
>= 1, Q_b(b) <= lam_c A^2 - kap Q_a(a), lam_c = s_c 4/5, kap = 16/17 (exact), so the restricted sample is uniform on it. G has 22808 region rows (14223
primitive) of 87197 canonical draws, H 45763 (28471) of 174159; sums are scaled by pool points over all draws. Weights: w = (1 - qa)^3 (yield), vb (1 - qa)^3 x factor (work, population);
slice-geometry costs use S' = vb (lam_c - kap qa)^3 x the lower factor and K' = floor(sqrt((lam_c - kap qa) A^2 / Q_b(e_5))) lines. The
canonical a is the (Q_a, lex)-least element with a5 > 0 of its <+-1, units, sigma> class (exact enumeration of tO, t in {a, sigma a}); with b5 >= 1, one point per <+-1, units, tau> orbit (tau^2(a, b) = (a, -b)); non-primitive pairs are excluded by an exact HNF test. Counts ([3]). Points per volume of each half-ellipsoid, measured by the sampler's acceptance experiment (common12.uniform_half_ellipsoid frame box, exact hit test; 2.5e11 trials per box): Q_a (pool box, every t/8000, t = 2300..3000): 0.999206..0.999331, bracket [0.999062, 0.999429]. Q_b (four boxes, 32,840 radii^2 in [0.44 A^2, A^2], step 2.5e-5; count nondecreasing, volume ~ radius^6): [0.998999, 0.999595] at every radius^2 in [0.44 A^2, A^2] (all pool slices (1 - qa) A^2 and region slices (lam_c - kap qa) A^2: s_c (4/5 - 16/17 x 2608/8000) >= 0.44, s_c 4/5 <= 1, [3]; a: the pool ball). Each point carries 6 SE (SE = ratio/sqrt(hits) <= 2.4e-5; union bound over 67,082 one-sided events < 1.03e-3), rounded outward. Factors: 0.998061 = 0.999062 x 0.998999 (yield, run cells, S') and 0.999595 = 1 x 0.999595 (work, population, D_SUP; a's end raised to 1, so each product also bounds b alone). Fallback: lattice_count_bounds.py certifies (exact rationals) [0.975583, 1.024127] (Q_a), [0.988357, 1.010732] (Q_b) at every radius >= 801; [3] checks the brackets inside it and replays 2^17 trials of two boxes.

Pools (PREREG-G; rows regenerated at this region). 656,000 uniform pairs each on theta = 3/8: S (seeds 261-264) sizes the region; G (251-254, drawn
after the configuration was fixed), H (255-260, 265, 266: 1,312,000 pairs, pre-registered after G) and K (2801-2816: 2,624,000 pairs, drawn after c27 was filed) are
judged, every seed kept; S, G and K give the work; the region keeps a only if its run has T >= 48 (model16.RUN_TMIN); no draw dropped. pool_d (stats16) holds per-seed counts (H, K: totals), list hashes and sums, 8 anchor rows of G, G's canonical lists over draws 0..49 ([2] replays them) and the contamination sample. theta is the smallest t on the 1/8000 grid with margin_S
>= 0.06 + sqrt(2) SE_S (pre-registered), on S with the exact 2-adic yield: 2608/8000 (0.104630 >= 0.104216; 2607: 0.103978 < 0.104235; [4s]). The band
charge applies to the judged count only.

Sieve and survivors (f ideals only), two stages. Stage A. Line sieve (scores only) for p in [2^24, 2^48); record walk for p in [2^48, 2^64) (slice12,
KERNELS.md; X2 = 2^64; per clean a-run, below; [2^63, 2^64) of contaminated runs on the wide path). Survivors pass the f threshold at slack SA = 356.5; the norm kernel (C_NORMS = 16,700 with L, the compare and the scan survivor cold path: c38's norms2.s, interpreted, <= 16,598 + 7 + 93; KERNELS.md, [5t]) gives N_f and the g norm z. Recheck. The scan hands each survivor's score s on (its survivor record is (cell, si, s, 0), KERNELS.md; scan_check.py checks s against the reference); the kernel returns L (L <= 16 log2 N_f < L + 2) and the survivor goes on only if L - s <= 16 SA. Each of the <= c scored ideals (c = floor((n_f - v_2)/24)) is rounded down by < 1/16 bit, so L - s is within (-2, c) of 16 x the omitted mass (N_f outside the scored ideals): every cell with omitted mass <= SA - (c + 1)/16 goes on, and one that goes on has omitted mass < SA + 1/8.
Stage B (rechecked survivors). y = P24 mod N_f by the scaled remainder tree (lemma below; P24 = the product of the primes below 2^24; waves of 2^15 norms); with N_f = 2^v z', m = 2^v gcd(z', y^(2^10) mod z') is the part of N_f made of primes below 2^24 (each such prime of z' divides y, and v_p(z') <= 832 < 2^10; model16.k2, [10v]). With Lm = floor(16 log2 m), O = L - s - Lm is within (-2, c + 1) of 16 x the outside mass (N_f outside m and the scored ideals). The survivor goes on iff O <= 16 SB, SB = 276.5, and 16 x 64 k - 1 <= O <= 16 x 69.5 k + c + 1 for some k in 0..4. Window lemma: if N_f is B-smooth and its primes in [2^24, 2^64) divide it only through scored ideals, the outside part is k primes of (2^64, B], of mass in (64 k, 69.5 k]: such a cell with outside mass <= SB - (c + 1)/16 goes on (k <= 4: 5 x 64 > SB); a cell that goes on has outside mass < SB + 1/8, within (c + 3)/16 of a window. Cells where a prime >= 2^24 divides N_f beyond its scored ideals (a square, an ideal of degree >= 2) are outside the yield law (squarefree sieved part). N_f carries 2^0 (class X) or 2^6 (class Y) exactly (below): on Y slices T and the recheck use SA + 6 (stage B needs no offset: m holds the 2^6), so every test is on the odd part.
Laws (threshold_model.two: an Euler product without the prime 2, read at n = n_f - v_2; primes below 2^24 small with all powers, [2^24, 2^64) sieved, above large; explicit below 2^14, prime density above). Yield: r_f = P(sieved and large parts squarefree, small + large <= SA - (c + 1)/16, large <= SB - (c + 1)/16 - 1/8 | smooth), 0.8650 at n = 740 ([2w]). Work (H-EA; all integers, all powers): norms on survivor_upper(n, SA, 32), stage B on survivor_upper(n, SA, 1/4), the g batch and later steps on the same law with large <= SB + 1/4 inside the windows widened by (c + 2)/16 + 1/4. [12w]: on 4,000,000 random integers with exact factorisations at two toy sizes (law with the prime 2; stored counts, first 200,000 of each replayed) both stages' survivors are below the laws, the kept smooth integers above r_f. [4b]: r_f recomputed with the exact odd parts below 2^24 of 8,000 pool norms in place of the law's small part (stored 2-bit histogram, upper bin edges; H1': the small part is independent of the rest) is 0.9017 / 0.8679 / 0.8293 at n = 700 / 740 / 780 against 0.8995 / 0.8650 / 0.8257; at - 2 SE the loss is <= 0.0003 <= REL_BAND_LOSS = 0.009 bits. C_SB = 820,000 per rechecked survivor (KERNELS.md, [10k]). Survivors with B-smooth z get trial division by the 82,025 primes below 2^20 on both cofactors (2^23.649 <= C_TDIV = 2^24.5, [5t]). Batch band strip ([10b], KERNELS.md). Survivor sides wait in
waves of K = 2^39 (<= 832 bits). P = product of the primes in (2^20, 2^48] (< 1.000028 x 2^48/ln 2 bits, Rosser-Schoenfeld); a scaled remainder tree
(Bernstein; model16.srt) gives P mod z, the band part is gcd(z, (P mod z)^(2^6) mod z) (2^6 >= 41 >= any band exponent);
the f band-miss factor (1 - 41 x 0.001^2) stays as a margin. Records carry scores only; a g-passed f side gets a second strip, P2 = the primes in (2^48, 2^64] (exponents <= 17 < 2^5; K = 2^54, C_BATCH2 = 2^25.25 >= 2^25.2401).
g batch ([10g]). Same SRT with P_g the product of all primes <= B (< 1.000028 B/ln 2 bits), waves of K = 2^61 g norms (<= 576 bits, 9 limbs): z is B-smooth iff (P_g mod z)^(2^10) = 0 mod z (exponents <= 576 < 2^10). r_g >= 1 - 2^-38 (ideals of norm p^d > B drop a relation; in the margin). A kept relation's g norm is split by trial division, band split and ECM (<= 12 primes of (2^48, B]): <= 12 x 1.002 x 2^39.89 + 13 C_MR = 2^43.48 per relation, <= 2^65.15 relations ([10t]). Its f band-2 part (<= 17 primes) is split by ECM until found (1.002 x 2^41.06 at 840 bits + 2^26
lookup each, + 18 C_MR(840)): with g 2^96.41 <= 2^96.5 units (ledger row): an expected work (ECM model: independent schedules, each finding its prime with probability >= 1/1.002), metered at the row (reached = failure): Chebyshev (count variance <= 0.00201, a schedule <= 2^26.8 units) gives P <= 0.00201 x 2^26.8/(0.06^2 x 2^96.5) < 2^-70, within the rounding of 0.99915.
Lemma (exact SRT). Product tree Z_v (L <= 61 levels); node v holds Y_v of b_v = 64 (n_v + G) bits (n_v limbs of
Z_v, G = L + 2). Root: Newton quotient q of P 2^b by Z, corrected by <= 2 add/subtracts, Y_root = q mod 2^b. Child c,
sibling s: Y_c = floor((Y_v Z_s mod 2^(b_v))/2^(b_v - b_c)). Leaf: r = ceil(z Y 2^-b) (0 if r = z) = P mod z. Proof: eta_v = (frac(P/Z_v) - Y_v 2^(-b_v) mod 1) Z_v gains < 2^(-64G) per level, so eta < (L + 1) 2^(-64G) < 1 (no wrap). Cost (H-FFT; products <= model16.fft_F, gbatch_cost): C_BATCH = 2^24 (2^23.921, K = 2^39), C_GBATCH = 2^24.98 (2^24.973, K = 2^61). [10v]: model16.srt on 2^8
planted leaves (Newton offsets -2/+2) vs Python's %, K2 on them. P's, P2's and P24's builds (< 2^80 instructions) are misc, P_g's tree (< 2^88) the 2^74 row.
Band split ([10t]). A kept relation is split: the band parts are trial-divided by every prime of (2^20, 2^48] (< 2^43.272; 180 instructions per prime with a 2^(64 i) mod p table, misc row), each hit divided out to full power (<= 41 + 28 divisions, 2^10 each). Each found prime gets its ideal and exponent from the factor base (<= 2^26): 2^50.7634 instructions per relation, none lost. Kept
relations <= the judged 2^63.13438 + 2 SE over the count envelope
(0.999595/0.998061), the ECM miss (0.999^22: <= 13 + 9 primes above 2^64), the band margin and the least
f retention on the model's norm grid (0.7317): <= 2^63.6281, 2^101.1038 <= 2^101.27 units (ledger row; audit).
A stage-B survivor's f cofactor above 2^64 is < 2^284; ECM is the ecm16.py schedule at 99.9% per
prime ([12]): 69.5-bit primes in a 284-bit cofactor cost 2^38.1877 instructions.
A smooth side's cofactor C (no prime below 2^64 after division and both strips) is 1, a prime <= B or composite; ECM runs only then. Compositeness: 40 Miller-Rabin rounds, random bases (C_MR = 40 x 2 x 284 five-limb
products = 2^22.995); a composite passes with probability <= 4^-40. Every stage-B survivor with smooth z is charged the whole schedule. g first: the f side's division, strip, test and ECM run only if the g batch passes:
per threshold survivor C_NORMS, per rechecked one C_SB, per stage-B survivor C_GBATCH + q_g (C_TDIV + C_BATCH + C_BATCH2 + C_MR + 2^38.1877), q_g = min(1, 10 rho(u_g)) per pool row
(rho(u_g) is the yield law's g factor, H1; the 10 covers P(z smooth | the cell passed stage B) / rho(u_g). The two norms of a coprime pair depend on each other through the primes dividing both; for the primes below 2^24 [12q] measures it on 8,000 real pairs (exact small parts, correlation -0.007 +- 0.011): tilted as the two events tilt them, and at twice those tilts, joint over product stays below the factor); ~2^-18.8, 2^-21.1 and 2^-24.6 of them per cell at n_f 740. S, G and K work sums use it on
all 3,936,000 draws (pool_row, runs16).

Thresholds, two levels (kaankolcu's idea, Provenance; model16.two_level). T = lower - 16 x slack, lower a certified lower bound of 16 log2 N_f (embedding_bounds.py: Taylor shift per place, outward rounding; NormBounds.block) for exactly the rows and cells it is used on: every B-smooth cell with omitted mass below slack is kept whatever the bound's width; a wide bound only sends more cells to the exact norms (charged at slack + 32 bits). Level 1: the rows of an aligned 8 x 8 x 8 box (model16.box_rows) share the hull (EB.hull) of the hulls of its 2 x 2 x 4 sub-boxes; in an aligned 256-cell block each 64-cell node meeting the box's cells is evaluated on it; certified (finite, <= 32 bits wide) it is a leaf for all rows, else halved, down to 16 cells. Level 2: a failed 16-cell node runs EB.box_leaves per sub-box (hull, bisection to cells, then rows; uncertified cells are rejected: none in the pools). Merge: with no level 2 in the block and (largest upper - smallest lower) <= 32 bits, the block is one leaf at its smallest lower bound (a lower bound for each cell). A row's part of a leaf is one scan leaf at 256 cells, else cut at multiples of 64 (measured scan lengths). Counts are exact per pool row: 1.6e-04 evaluations, 0.0106 scan leaves per cell. Prices: C_NB_EVAL 1,104, C_NB_ROW 378 (measured, KERNELS.md, [10s]). NormBounds.row: per slice and place c_j = mid e_j, w_j = up((rad e_j + |c_j| 2^-49) UP);
a row takes m = sum b_j c_j, r = (sum |b_j| w_j)(1 + 2^-48): nine roundings < 2^-49.8 relative, so |b(v) - m| <= r. [2b] checks exact f norms of six anchor blocks and two level-2 blocks against their leaves, [2] and the audit the anchors' fields.

Record walk per canonical a-run (rec7; KERNELS.md). A canonical a's run is the maximal integer t-interval
containing 0 with a + t e_0 canonical and inside the limit s_c theta A^2 of a's class c; rec7 walks its sub-run of class c (runs16.py). On a run, a prime ideal (p, s, r)'s hits in all its slices form one coset of a 7-dim
lattice (t = r b(s) - a(s) mod p), walked once per run and ideal pair (p, s, +-r) with one setup6 ([10r], KERNELS.md).
Clean-run rule: rec7 walks a run only if all its a-values are in the canonical list (tested in the 2^92
row); otherwise its slices take the slice walk. A clean run of 32 to 2,048 a-values uses the run walk (x-walk-asm, our AArch64 kernel, source not shipped: REC7_K x the reference curve from its 512 x 10 campaign at this theta; KERNELS.md) in each band
p in [2^48, 2^64) with h' = 2 x run cells x lower/upper ([3]) / p >= 2^4.99 (the curve's bottom) instead of the slice walk and empty cosets; run
cells are exact (runs16.lrs: integer sum over the run's a-values of (lam_c - kap qa)^3, halved). Each row pays its cells' share
(per hit at h'; setup6 per (run, pair) replaces its slices', f ideals). Contamination. A contaminated run's slices cost at most
the slice walk: per slice <= D_SUP = contam_sup = 2^72.457 on [2^48, 2^64) (c38 setup prices; 2^72.639 in c37) (exact band maxima with empty cosets and setup6;
[k7c]: slices peak at 2^72.293). Every row pays RUN_ALLOW x D_SUP/2 per slice (f ideals), RUN_ALLOW = 0.00091 (draws are
uniform over canonical a): in 4,000 a-uniform runs (PREREG-C: seeds 5001-5010, the first 400 canonical a inside their class limit
per seed, runs at that limit, sha256-16 in pool_d) the exact predicate found no non-canonical a-value among 1,966,129
(675,989 new, the rest in runs inside their run tested at 2565/8000; its 47 runs above 1,024 a-values hold 51,313):
contaminated runs hold under 1 - 0.05^(1/4000) = 0.00074866 <= 0.00091 of the canonical a (95%). [k7c]/[2r] replay 6 sampled/3 anchor runs.
Coset sieve at P2. 2 = P2^2 P4^2, P2 = wO; b is in P2 iff P2F.b is even (common12.P2F; [10r] checks wO = ker P2F).
If a and b are in P2 the pair is not primitive, so those cells are not sieved; P2 is fixed by units, sigma, tau and
b -> -b, so the canonical domain is unchanged. In the basis e_0, e_j - (P2F.e_j) e_0 a slice with a in P2 sieves
b_0 = 2k + 1 (half the cells, congruence constants halved mod p, setup6 + 10). P2F(a + t) alternates along a run, so
rec7 walks it as two cosets (1/2 and 1/4 of its cells, setup6 + 10 each). model16.evaluate: p2a-and-p2b rows carry
nothing; p2a slices are priced at S/2 or the sub-run's cells.
S' uses the lower count factor ([3]), so the per-a charge is >= 0.00091 D_SUP >= 0.000749 D_SUP.
runs16's run ends (< 2^69.3 units) are misc.

Yield ([4], pools G + H + K). rels = (va_pool/4592000) vb (0.998061) sum over their canonical primitive region rows of
w rho(u_f) rho(u_g) r_f 0.999^lambda_f x the f band margin (g exact): Dickman rho ([1]), retentions r from the
two-stage law above (threshold_model.py), the ECM miss; cells with qa < 0.02 are sieved and charged, relations discarded. Estimate
2^63.13437 (SE 0.0192 bits) less the band charge 0.009: 2^63.1254 against 1.05 U' <= 2^63.01108: margin >= 0.1142
bits = 5.9 pool SE (>= max(0.06, 2 SE)). Band charge (H1'): [4b], above. Descent input. LOG2_RELS = 63.074 is <= the charged count
lowered by two relative pool SE, 2^63.08651 ([4] rels_input); the descent's mean norms 738.2/498.2 are not above the judged
739.834/498.338 ([4]; smaller means and count only lower kappa and lambda, DESCENT.md).
Exact 2-adic part (H1, [14v], [14t]). rho prices a random integer (mean v_2 = 1); each row's v_s = v_2 of its exact norm
is known (pool_row), so u_s = (n_s + alpha_s + E_s + kappa_s - v_s)/69.5 (model16.a2, also q_g): E = (2, 2.399985) >= the
local means (runs16; alpha_2 = 1 - E), kappa = (0.06, 0.05) >= kappa2(u) (sum_k 2^-(k+1) rho(u - (k-1-kappa)/69.5) = rho(u),
rising in u) at n_f 840, n_g 530, above every yielding row. Toy census (92,108 primitive (a, b) in {-1,0,1}^12, exact 2^20-smooth N_f): class chi^2 at 2^18/20/22 10/6/18 (exact) vs 88/30/23 (average); totals within 1 SE.

Cost ([5]). Sampled mean 18.89 instructions/kept cell over pools S, G and K (c38 setup, scan leaf and norm prices), charged 19.02 with the allowance, over
2^123.779 kept cells (every step at KERNELS.md/STORAGE.md constants; rec7 at its measured stratum means + 2 SE): collection <= 2^113.741093
units (estimate 2^113.731244 times allowance 1.00685). Allowance (H2, [4a]): a Monte Carlo estimate over S, G and K's
3,936,000 draws, relative SE row 0.2157%, incidence sqrt((1-144691/3936000)/144691) = 0.2581%, total <= 0.3415%;
charged 1.00685 >= 1 + 2 SE.

## 4. Filtering and linear algebra

Purge (to excess 0.0001 U', filtsim.PEXC), clique removal and Markowitz merge (order: (rows - 2) x lightest unit pivot)
are simulated on the production occurrence profile (filtsim.py; [6] reruns 2^12) as the tau-quotient system: tau^k(I) enters I's orbit column with
coefficient chi^k (entries a + b chi, merged |a|, |b| <= 255). All retained relations are used; H1 puts the count at >= 2^63.08651
>= 1.09 U' ([4]): filtering at excess 1.09, fixed by the rule margin >= max(0.06, 2 SE) on the judged count (0.005 grid; sizing and judgment stay at 1.05; margin
0.0603, [4]). Collection is challenge-independent (it does not depend on (P, z)) but not deterministic: each run of the attack draws its own ECM curves with the attack's fresh coins, so the filtered size N = N(U') is a random variable over those coins, not a fixed public constant. The gate and E[W] already average over the challenge and these fresh coins (section 1); the filtering abort is one event in that same probability space. H3 is the premise that governs its distribution: E[W] is dominated by per-attack relation collection (2^113.74, section 5); the attack re-runs collection with fresh ECM coins on every invocation (nothing is amortized), so the relation set and its filtered size N are redrawn each attack, and the across-seed campaign [10c] samples exactly that per-attack distribution of N (not an unrelated ensemble and not a single fixed matrix shared across challenges).
production N(250)/U' <= 0.01351 with abort probability at most P_CAP = 2.9e-04 over the fresh coins (campaigns below: mean <= 0.01346; the across-seed spread [10c] is exactly the variation of N over the fresh ECM/filtering coins, since each simulated instance redraws that seed). The attack aborts (< 1 unit) if the realized N exceeds the cap; LA is
charged at 0.01351. [10c]: Chebyshev over the fresh-coin distribution of x = N(250)/U', with sd(x) <= 0.046 U'^(-1/4) (2 x the largest per-run sd x U^(1/4); sd x sqrt(U) is 0.26-0.67: no U^(-1/2) law): P(x > 0.01351) <= (0.046 x 2^(-62.94068/4)/(0.01351 - 0.01346))^2 = 2.845e-04 <= P_CAP. This is an abort probability over the attack's own randomness, not a spread across unrelated instances. The cap 0.01351 balances this abort against the N^2 linear-algebra charge (revision note at the end). [10ce] isolates the exact per-attack coin: repeated ECM detection on one FIXED arithmetic relation set. We fix a single build_system seed (fixed candidate cells, norms and ideal factorizations) and, over independent detection coins, keep each findable relation with probability pdet = ECM_FIND = 0.999, dropping the rest; nothing in the incidence support is redrawn (this is the "repeated-ECM experiment on fixed arithmetic relations" rather than a redraw of the incidence space). Across six fixed relation sets per scale (lu = 12, 13; 12 coins each) the fresh-ECM detection moves N(250)/U by a mean of at most 1.5% (median ~1%, inside the 1.0159 splitting slack already carried in NU_H), and its across-coin standard deviation is at most 0.13 x the [10c] envelope 0.046 U^(-1/4) (median ~0.07x; ok requires <= 0.25x). So the coin that actually fires per attack on fixed arithmetic has spread strictly inside the across-seed envelope the Chebyshev above uses, with a negligible mean shift: the across-seed [10c] spread (which additionally varies the sampled arithmetic) conservatively over-estimates, never under-estimates, the true per-attack detection coin. The dropped count is Binomial(R, 1 - pdet); at production R ~ 2^63, so the dropped fraction concentrates with relative deviation ~2^(-26) (LLN) and the small-scale coin_sd measured here -- driven by only ~3-9 dropped relations per coin -- over-states the production spread. A campaign at B = 2^69.5, excess 1.09, merge weight 250 and relation
means 740.3/498.7 (not below the judged pools' 739.834/498.338, [10y]) measures x = N(250)/U' on 8-16 seeds per scale: 2^16 0.01765, 2^17 0.01686, 2^18 0.01609, 2^19 0.01515, 2^20 0.01477, 2^21 0.01422, 2^22 0.01360, 2^23 0.01317 ([10] lists SE): it falls at every step. Correction: the explicit band takes every fourth prime per side ([::4], occurrence min(1, 4 kappa/q)), the pi(B)/2 orbit model of the other bands. The tower's actual tau-orbits (all degrees, norm <= 2^19.5) as band scale x by 1.0062 +- 0.0048 (2^18-2^22): NU_H carries 1.0159.
Columns (filtsim): explicit primes to lsmall = min(log2(Rp/25)+1, 0.8L), w_mid on [lsmall/L, 0.8], dense above: disjoint, w_mid >= 0. Measured scales (lsmall <= 19.48) are unchanged; production has w_mid = 0. w_mid is unpivotable row weight that grows on merges; measured (2^14-18), x falls as w_mid -> 0 or lsmall - 2: production is at or below the trend.
H3 (premise): x does not rise with scale, so production is not above 2^23: mean + 2 SE at 2^23 is 0.013246, x 1.0159 (splitting) <= 0.01346. FILT_RUNS (excess 1.05, weight 400) is the older campaign. Merge to mean weight 250 (charged 251; stored runs' mean weights in [250, 251], [10y]). N <= 0.01351 U' <= 2^56.7309 < 3 x 2^64/320 (four owners, STORAGE.md).

The square system A = [M | S] has N + 10 rows, N orbit columns and 10 dense Schirokauer columns: the chi-eigenpart of
the unit groups, (rk K_f - rk K_f^+ + rk K_g - rk K_h)/2 = (35 - 17 + 5 - 3)/2 from signatures K_f (0, 36), K_f^+ (0, 18),
K_g (0, 6), K_h (2, 2) ([13]; tau^2 = -1 on the sigma-odd part, so its chi and chi^-1 eigenspaces have equal dimension);
under H3 its kernel is the line of virtual logs (w, c), c != 0, and M has rank N. Block Wiedemann (m, n) = (8192, 130) with S as right-hand sides:
B = [M | 0]; Y = (S_1..S_10, B z_11..B z_n), z uniform in F_r; X block-diagonal (H-X): the 10 pad coordinates (zero columns of B)
in blocks 1..10, the others shuffled and cut into m blocks, X_l uniform in [0, 2^128) on block l. A generator sum_k B^k Y f_k = 0 of
a_i = X^T B^i Y with f_0 = (c, e), c != 0, gives S c + B w = 0, w = Z e + sum_(k >= 1) B^(k-1) Y f_k: one Horner pass, no product touches S. d = ceil(D/n_r) + 1 + ceil(D/128n_r), n_r = n - 10, e = ceil(D/m) + 1 + ceil(D/128m), D = N + 10: d + e < (1 + 2^-7) D (1/m + 1/n_r) + 6 products and terms, d Horner steps, charged; Horner runs as five interleaved chains from checkpoints
B^(jL) Y (L = Horner length / 5; 4n = 520 checkpoint vectors, < 2^72 bytes, 4L < N/m + N/n) at the five-vector rate. Each
vector element is stored with chi x_j. Rows reduce exactly (_row_red). Per row and vector (STORAGE.md, [10]): 251 x 7.67 x 0.8406 (H4u, PREREG-U at the c39 krylov5c.s prices; tables below) + 18.4 x 2^47.71/N (table builds) + 500 (row tail, four owners; c39 owner_part) + 150 (_chi_mul; c37 la_hand.s); per
Horner element n generator terms and one reduction (270); projections: each vector element meets one
X entry, (1 + n/m) N^2 terms at 41 (c37 la_hand.s; was 60). Linear algebra <= 2^110.553774736 units; generator (matrix Berlekamp-Massey by half-gcd, k = m + n = 8322: a node of l
sequence terms makes (m + k) k^2 products of polynomials with <= l and <= l/2 + 1 coefficients, each one Kronecker integer product in 9-limb
slots (coefficients < k L r^2 < 2^576): F(18 l + 18) under H-FFT, + 640 l to pack, reduce (270) and add; leaves m k^2 (78 + 270). The sum over
the recursion is below model16.generator ([10m]): 4 k^3 log2 L (F(18 L) + 640 L) instructions, L = (1 + 2^-7)(N + 10)(1/m + 1/n_r) + 6): <= 2^101.971 units.
Dense-band tables (subset sums). Per product and 5-vector group the group's 4th owner (owners 1-3 hold the other columns; it holds the columns of norm <= 2^28) reduces x, chi x, 2r - x, chi(2r - x) into [0, r) for each orbit column of norm <= 2^28 and stores every multiset sum of g of them over norms <= 2^28, 2^18.25, 2^14 (g = 2, 3, 4), reduced into [0, r): 4^g/2 C(n_g + g - 1, g) + 4 n_2 = 2^47.71 elements at C_TAB = 18.4 (tab.txt), 2^55.04 bytes per group, under half its free space for all 26 groups ([10d]). A row's terms there are grouped greedily, densest band first; a group is one unit entry (same sums). Price (H4u): the FILT_X runs' merged rows grouped row by row (implicit mid weight by filtsim's law, Poisson), grouped/plain entry price 2^16 0.7955 +- 0.0011 (8), 2^17 0.7970 +- 0.0006 (8), 2^18 0.7964 +- 0.0001 (8), 2^19 0.7973 +- 0.0001 (6), 2^20 0.7982 +- 0.0001 (4): it rises; charged 0.8406 = the largest mean + 2 SE + (least-squares slope + 2 SE = 0.00106 per doubling) x (0.8 L - lsmall) (filt16 TABM, tab_ratio).

## 5. Main-phase success

Region and polynomials are coin- and challenge-independent; with seeded ECM curves the relation count is fixed:
2^63.1254 under H1 (section 3). Under H3 (section 9; H-SM: P Lambda is injective on the chi-part of the units modulo r-th powers, of dimension 9 + 1 by [13]; then W is
injective on its image except with probability <= 10/r < 2^-250, inside the success rounding) and H-X, Block Wiedemann fails with probability <= 4N/2^128 < 2^-66 (Schwartz-Zippel, conditional on H-X: the relevant minors are nonzero polynomials in (z, X) for this matrix and block support; they
have degree <= N in z, <= N + 9 in X, entries uniform on >= 2^128 values); (w, c) is used only if A (w, c) = 0; a failed solve (checked on the dropped rows) is a failure.

Reconstruction. Purged ideals' logs come by back-substitution; ideals with <= 2 occurrences are log-less in the descent
([6b]: model >= 6.3x measured; DESCENT.md).

## 6. Individual logarithms

DESCENT.md ([7], [7e], [7l]): 62 nodes + boot (215, 304, 15, 4), retention >= 0.6490.

Expected two-log work <= 2^109.277 units ([7]; unrounded 2^109.27611; one log 2^122.564 instructions: boot own
2^120.08 (whole balls, DESCENT.md) + subtree 2^121.40 x retry 1.836). The meter caps both logs at t = 2^125 units (reached = failure). Metered work is min(D, t) <= D for the uncapped two-log work D: its expectation is <= 2^109.277 for any t, and
P(cap) <= E[D]/t <= 2^(109.277 - 125) <= 0.0000185 (Markov); with 10% more expected work, <= 0.0000204.

## 7. Success

Core: success >= (1 - 2^-66 - P_CAP) x (1 - 2 x 7.2e-07 - 0.0000185 - 2^-11.45 - 2^-12.50 - 2/r) >= 0.99916 (main
phase, two boots with all 18 relations failing, cap, node counter, repeats); >= 0.99915 + 2^-48 with the cap bound at +10% (0.0000204).

- Node counter: the run aborts (failure) before special-q node N_MAX + 1, N_MAX = 2^26.4. E[N] uses the same
  recurrence with unit node cost (descent16.expected_nodes): E[N] <= 2^14.9427 for both logs, P(abort) <= 2^-11.45.
- Repeats: N_MAX nodes in the smallest bin (2^70.30 ideals), 2^6 for 1/p weighting: P <= 2^-12.50, charged.

Subtrees are independent (H5). Past the gate P(success) >= 0.99915 with the wrapper (the +10% figure); every abort and a closed gate fail: P(success) >= (K/2^64) x 0.99915 >= 0.39. W <= 1 + 1[u < K] W_run, u independent of W_run: E[W] <= 1 + (K/2^64) E[W_run] (audit: gate, expected_run).

## 8. Ledger

| component | log2 units (C = 20,000) |
|---|---:|
| relation collection (section 3, H-EA; estimate 113.731244 + 0.685% allowance; c38 prices) | <= 113.741093 |
| linear algebra (weight 251, N <= 2^56.7309, (8192, 130), block-diagonal X, tables; c37 la_hand.s; section 4) | <= 110.553774736 |
| matrix generator | <= 101.076 |
| both individual logarithms (metered cap; expected 109.277) | 125 |
| canonical a list | 92 |
| Schirokauer maps | 88 |
| filtering streams, misc | 80 |
| factor base, roots, ideals | 73.1 |
| wide factor-base lattices ([2^63, 2^64), A and coset, KERNELS.md) | 71.6 |
| rec7 bases (2 per ideal x run and two cosets, p in [2^48, 2^64), KERNELS.md) | 75.09 |
| scan survivor cold path (<= 93 per survivor, record (cell, si, s), KERNELS.md, [10s]; c38: charged per survivor inside C_NORMS, nominal row) | 66 |
| band split (section 3, [10t]) | 101.27 |
| P_g product tree (section 3) | 74 |
| g and f band-2 split of kept relations (section 3; expected) | 96.5 |
| numerical certificate construction | 50 |
| verification | 11 |
| wrapper (section 1; <= 2^80 instructions) | 66 |

Fixed rows (units x 2^14.29 = instructions): canonical list 2^92 (2^42.8 per a with Q_a <= s_Y theta A^2, both classes: every run's a-values; 2^62.966 of them); Schirokauer maps 2^88 (below); factor base 2^73.1 (2^23.4 per prime, pi(B) < 2^63.95); filtering and
back-substitution 2^80 (2^24.4 per entry against < 2^14). The rows sum to <= 2^125.00065339528862550517531300263340952007730552547873662488177974091623888440589: core meter 2^125.0006533953 (audit-checked); with the two logarithms at 2^109.277, not the cap, <= 2^113.9495158148.

Schirokauer maps. R = (Z/r^2)[y, x]/(h, f) (rank 72; g: 12), r unramified ([13]); phi = a - bx, Lambda(phi) = (phi^eps - 1)/r mod r on the basis y^i x^j of F_r[y, x]/(h, f); P = (1/4) sum_(k<4) chi^-k tau^k (chi = p^3 mod r; tau(y) = sigma(y), tau(x) = c x: common12 SIGP, C2P) projects on the chi-eigenspace; the 10 columns are W_f P Lambda_f and W_g P Lambda_g (same on g), W_f 9 x 72 and W_g 1 x 12 with independent uniform F_r entries, drawn at the start of the run before collection; eps = lcm(r^d_i - 1) < r^72 (18,360 bits; g: 3,060), by left-to-right powering on eight-limb coefficients: < 2^21.31 instructions per bit (2,628 schoolbook 8 x 8-limb products, 72 Barrett reductions by h and f, times phi), < 2^36 per relation, 2^86.86 units at 2^65.15 relations, within 2^88.

## 9. Heuristics

H1 smoothness (Dickman/Murphy, alpha (0.29, 0.75), exact v_2 and kappa, exact sampled norms; boot pair ratio kappa <= 2^24, DESCENT.md). H1' retention (Euler-product model, two-stage law; band charge 0.009 bits). H-EA (work only): H1''s survivor law prices the survivors of both stages ([12w]). H-FFT (work only): F(N) bounds the local SSA work past 2^26 limbs (KERNELS.md). H2 region (uniform pools, exact flags, runs T >= 48, measured counts ([3], 6 SE; certified bracket as fallback); sized on S, judged on G + H + K; S+G+K work with the 0.685% allowance). H3 matrix (r unramified, [13]; r prime to the class numbers, H-SM (section 5), a one-dimensional kernel; N(250)/U' over the fresh per-attack ECM/filtering coins
<= 0.01346 in mean, abort over those coins <= P_CAP, sd <= 0.046 U'^(-1/4) [10c]; the per-attack fresh-ECM detection coin on fixed relations [10ce] has spread <= 0.13 x that envelope and mean shift <= 1.5%, section 4). H4 kernel cost (KERNELS.md, STORAGE.md; FEAT_LSE); H4u (unit share >= 86%;
k5 <= 7.67, PREREG-U at the c39 kernel prices, [10]; the dense-band price ratio rises at most at its fitted slope + 2 SE to lsmall = 0.8 L, [10d]); rec7's mean per-hit price in each density stratum is at most the mean + 2 SE of its 512 production draws (REC7_K, KERNELS.md); contaminated runs hold at most 0.091%
of the canonical a (95% bound; a shortfall changes cost only); f/g dependence of stage-B survivors within q_g's 10x ([12q]). H-X. (i) Reachability: C_d contains B Z, B^2 Z, .., B^(d+1) Z, and B Z (n_r columns, z uniform in F_r) is uniform on Im B; if B on Im B has at most n_r nontrivial invariant factors (premise), the standard block-Krylov statement for uniform starts (Kaltofen 1995, Villard 1997) gives rank N by length ceil(N/n_r) < d except where a minor of degree <= N vanishes (section 5's bound); the S columns only add rank. (ii) Observability (premise): (X; X B; ..; X B^(e-1)) is injective on span S + Im B for this block support at the charged e. Support by construction: bw_analogue.py ([10xc], an experiment) builds small two-sided-NFS analogue square systems A = [M | S] over F_r (M sparse orbit columns with chi-like coefficients, S dense Schirokauer columns), plants a one-dimensional right kernel (w, c) with the Schirokauer part c nonzero, and recomputes by exact linear algebra mod r, for each instance: reachability (the block-Krylov space of n_r random starting blocks reaches rank N = rank B within ceil(N/n_r) + 1 steps), observability for the actual production-shape block-diagonal X (s singleton block-rows on the pad coordinates = the zero columns of B, the rest shuffled into m - s blocks of uniform combinations) -- the stacked map [X; X B; ..; X B^(e-1)] is injective on span S + Im B, so the observability minor is nonzero for this structured support, not a generic dense projection -- and recovery (ker A is one-dimensional with c != 0). Blinded controls, whose X is zeroed on the planted kernel's support with reachability unchanged, fail observability and recovery, so the check has teeth. The shipped record [10x] (7 Schirokauer maps, merged matrices, this support, (m, n) up to (2048, 130), n/m to 1/64, no trend with N; s = 7: unit rank 10 needs total degree 12) documents the same ranks at production formula lengths; it is a record, while [10xc] reconstructs the ranks from scratch at small scale. Neither is a production-scale proof, which is infeasible; together they are the exploratory evidence that the structured projection stays observable. H5 descent (DESCENT.md): lower sums; per-ideal yield certificate (DISC); lazy order independent of outcomes; negative-binomial recurrence, independent
subtrees of distinct ideals (measured: [7e]); missing logs (Poisson occurrence at the 2-SE input); local omitted-mass laws; random-integer ECM orders; UDUP = 0.65 (DESCENT.md, [11]).

## 10. Memory

Core storage <= 2^105 bytes (STORAGE.md), wrapper below 2^30: below 2^106 bytes. All preprocessing is for this target,
charged once in W.

## Provenance

GT core: kaankolcu recover-P 1b8fa720 and its lineage (9332a74d mpjunior92; 2c2ce2ab / 42e80f80 gbotrel; 6282ab79
bernardo-lima12; 6734bd5a GPT-6 in Codex; Gemini 45ce22e5 / 4bb6c381); polynomials after Guillevic-Singh; filtering after CADO-NFS. H-EA, H-X,
rec7, band strip and split, f-only sieve, g batch, twisted C4 field: gbotrel, Claude Opus 5.5 in Claude Code. Wrapper: 4f8baf8c. Carry-merge _combine: yukonautominer (9a7df12c). Run gate, expected total work, high cap: kaankolcu (8ab78e96, 5b97b072, b6f0a0f6, d7ca6b98); logarithms at their expectation: also mpjunior92 (ea928ab4; and blocks (8192, 130)); residue price 0.02, the same norm-kernel design, two-level thresholds: kaankolcu (538bf09c, 8b2b8442; 01aabb8f, a02dda7e). Two-stage detector: gbotrel, Claude Fable 5.2.


## Revision: 3fd82969-0bb0-435e-ba76-bdb17e1c1677

N_MAX=floor(2^26.4). Repeats: N(N-1)2^6/(2 x 2^70.3)<=2^-12.5. Larger t preserves E[min(D,t)]<=E[D]. Nodes remain sequential; 64-bit node counter, 140-bit instruction meter; same peak storage. Only abort limits and gate change.

## Revision: NU/P_CAP balance (c33)

Only the linear-algebra size cap and its abort allowance change. The filtering premise H3 (production N(250)/U' <= NU_H = 0.01346, mean + 2 SE at 2^23 with the splitting factor) and the spread bound sd(x) <= 0.046 U'^(-1/4) over the fresh per-attack coins are inherited unchanged. The previous cap NU = 0.01366 left a Chebyshev abort probability of 1.78e-05 (charged P_CAP = 2e-05) against an N^2 linear-algebra charge; the two are now balanced: NU = 0.01351 gives P(x > NU) <= 2.845e-04, charged P_CAP = 2.9e-04, and N <= 0.01351 U' <= 2^56.7309. Linear algebra (same kernels, (m, n) = (8192, 130), same tables and row tail) falls to <= 2^110.719308212, the generator to <= 2^101.076; the core success bound falls to >= 0.99916 (0.99915 + 2^-48 with the +10% cap figure), the gate is recomputed (K = 7200350486660386459, least with K x 0.99915 >= 0.39 x 2^64), and E[W] <= 1 + (K/2^64)(2^114.0151046655 + 2^66) < 2^112.657877506842. Owner layout is unchanged (N x 320 bytes < 3 x 2^64). audit_refinement.py rechecks every number.

## Revision: c34 fused Krylov owner kernel

Built on c33 (NU = 0.01351, P_CAP = 2.9e-04, gate K = 7200350486660386459 at 0.99915, all unchanged here). Only the per-owner Krylov kernel and its two charged constants change; see STORAGE.md (Krylov passes) for the kernel.
- krylov5b.s (kernels_asm.b85) replaces the compiled owner_part/unit_run5/gen_run1: entries hold absolute addresses (one add per stored entry at load, misc row), so the unit loop is 38 instructions per entry (7.6 per vector-entry, was 39/7.8); the general loop computes c x as five limbs with one carry chain and adds it once, 23 per vector-entry (was 33); all four groups run inline with no calls, fixed work <= 176 per owner and five vectors (was 267). krylov_check.py interprets the listing instruction by instruction (new experiment krylov_kernel; [10]).
- Row tail C_ROW = 500 (owner_part 4 x ceil((176 + 6)/5) = 4 x 37; was 4 x 55): owner10.row_tail.
- k5: the PREREG-U campaign (unit_entries.py; the same 20 runs: 2^15 seeds 1-4, 2^16 and 2^17 seeds 1-8, weight 250, excess 1.09) recomputed with the new prices and the unchanged classification (c <= 4 as c unit entries, so the dense-band grouping sees the same entries; the grouped/plain ratio (U a' + G b)/(U a + G b) only falls as G/U falls, so 0.8406 still bounds it): 2^15 8.001 +- 0.012, 2^16 7.975 +- 0.006, 2^17 7.932 +- 0.002 (mean +- SE); it falls with scale as before; charged 7.99 >= the largest mean + 2 SE of 2^16 and 2^17 (7.9873). The same runs at the old prices reproduce the stored c32 values (8.283 ... 8.193) exactly.
- Linear algebra <= 2^110.644503869 (was 2^110.719308212); opened-run expected work 2^114.0076624477; E[W] <= 1 + (K/2^64)(2^114.0076624477 + 2^66) < 2^112.650435289042. Core meter 2^125.0006813580.

## Revision: c36 threshold scan with score-carrying survivor records, 8-byte slice-walk records (c36)

Built on c34 (krylov5b.s, k5 7.99, C_ROW 500; NU = 0.01351, P_CAP = 2.9e-04, gate K = 7200350486660386459 at 0.99915, all unchanged). Only relation-collection kernels change; see KERNELS.md (Scan) and STORAGE.md (Record format). No heuristic, law or threshold changes: the same cells receive the same scores, the same survivors leave the scan with the same scores.
- Scan: scan64b.s (kernels_asm.b85) replaces slice12oh.c's scan_segment (SCAN8, 1.125 per cell + 42.88 per leaf): 64-cell groups of 51 instructions (0.796875 per cell) tested before they are reset; the remainder takes at most one 32-, 16- and 8-cell group, each chosen by one tbz, then a 17-instruction masked tail; per-leaf overhead at most 29.078 (charged 29.08). Every survivor leaves as a 32-byte record (cell, si, s, 0) whose s is its sieve score (read from the lane of w - T before the reset: s = lane + T - H), the input of the recheck L - s and of stage B's O = L - s - Lm (section 3); the cell is then set to SENTINEL. The survivor's cold path is <= 93 instructions, charged in its own ledger row 2^104.76 >= collection x 93/C_NORMS (every survivor is normed inside the collection row). scan_check.py interprets the listing instruction by instruction against a reference that emits (cell, si, s) ([10s], inside the audit): every leaf length 1..64 and 256, survivors at every lane, adjacent and gapped leaves; records, resets, SENTINELs, untouched cells and callee-saved registers exact. (My earlier scan64.s submission emitted (cell, si) only, dropping s; that is corrected here.)
- Records: the slice walk emits the run walk's 8-byte record (cell mod 2^32, 16 log2 p) through scatter8.s (5 instructions inline: lsr, tail load, stp, tail store, tbnz bit 20; charged 7) instead of the 16-byte (cell, ideal); records carry scores only, so the ideal id was never read. Owners copy and apply them with lean8 (copy and hand-off 1.07, apply 3.13, as for run-walk records). REC_ROUTE 10.01 -> 8.07 (= 7 + 1.07), C_APPLY 5.76 -> 3.13. rec8_check.py interprets scatter8.s (300,000 records, page hand-offs, every page's records in emission order).
- Pool work: S, G and K's work and work2 sums (stats16.b85) are recomputed from the regenerated pool rows (common12.regenerate_pair, canonical a, class-scaled region, runs with T >= RUN_TMIN; model16.evaluate; poolwork.py, a section of kernels_asm.b85 shipped for reproduction, not an experiment: hours of CPU) at the new constants. At the c35 constants the same recomputation reproduces the stored S work to 2e-11 and gives G and K 4.5e-5 and 3.6e-5 above the stored sums (we use the recomputed, larger basis throughout); work2 is now exact (it was an upper bound). Row SE 0.2166%, total 0.3420%, allowance 1 + 2 SE = 1.006840, charged 1.00685. The eight anchors' per-row work is recomputed ([2w]).
- Collection <= 2^113.762931 (c34: 2^113.798223000). Opened-run expected work 2^113.9796120081 (c34: 2^114.0076624477); E[W] <= 1 + (K/2^64)(2^113.9796120081 + 2^66) < 2^112.622384849442. Core meter 2^125.0006677279.

## Revision: c37 hand-written linear-algebra kernels (c37)

Built on c36 (scan64b.s, scatter8.s, the recomputed pool sums; krylov5b.s, k5 7.99, C_ROW 500; NU = 0.01351, P_CAP = 2.9e-04, gate K = 7200350486660386459 at 0.99915, all unchanged). Only three linear-algebra kernels that were compiled C change, each to a hand-written AArch64 routine with the same interface and the same output bit for bit (kernels_asm.b85 section la_hand.s; the compiled listings stay for reference). Collection, the pool, the descent, laws, thresholds and heuristics are unchanged.
- chi x_j: _chi_mul is REDC(y CM) (CM = chi 2^256 mod r, chi = p^3 mod r) as before; the 4 x 4 product takes 63 instructions and each of the four word REDC rounds 18 (the last 17): with n' = -r^-1 mod 2^64 = 0xfffffffeffffffff and r_0 = 0xffffffff00000001, t_i + lo(m r_0) = 0 mod 2^64 carries exactly when t_i != 0, so one cmp replaces the low product and its add, and each round's top carry rides on the next round's hi(m r_3). 144 instructions, straight-line, no callee-saved registers (was 194): C_CHI 200 -> 150 (>= 144 + 4).
- Projections (X^T B^i Y terms, bw_dot2) and generator terms (bw_full): per term the 2 x 4 or 4 x 4 limb product, then one adds/adcs chain into the 7- or 9-limb accumulator: 41 and 78 instructions per term (were 59 and 97): C_PROJ 60 -> 41, C_FULL 97 -> 78.
- la_check.py ([10] and the audit, la_hand_kernels) interprets la_hand.s instruction by instruction: _chi_mul on 409 inputs (0, 1, r - 1, r, 2r - 1, 2^256 - 1, 2^255, 2^64 - 1, chi and random) equals Python's REDC and chi y mod r, below 2r, in exactly 144 instructions; both multiply-accumulate loops are exact modulo 2^448 / 2^576 for 0, 1, 2, 3 and 7 terms with all-ones, zero and random limbs, per-term counts exactly 41 and 78 by differences; callee-saved registers, sp and x18 untouched, only the output written. 25 of 25 single-instruction mutants of the listing are rejected. An independent Unicorn AArch64 emulation of the assembled routines agrees on 20,000 chi inputs and 3,000 multiply-accumulate cases, and reproduces the compiled listings' 59 and 97 per term.
- Linear algebra <= 2^110.594009473 (c36: 2^110.644503869; owner10.LA_BOUND). Opened-run expected work 2^113.9746866397 (c36: 2^113.9796120081); E[W] <= 1 + (K/2^64)(2^113.9746866397 + 2^66) < 2^112.617459481042. Core meter 2^125.0006653618.

## Revision: c38 pair setup, exact scan leaf prices, survivor norm kernel (c38)

Built on c37 (la_hand.s; scan64b.s, scatter8.s; krylov5b.s, k5 7.99, C_ROW 500; NU = 0.01351, P_CAP = 2.9e-04, gate K = 7200350486660386459 at 0.99915, all unchanged). Three relation-collection prices change; each new kernel has the old interface and output, and is interpreted instruction by instruction in the audit. No heuristic, law, threshold, region or pool draw changes: the same cells, survivors, relations and matrix.
- Pair setup (KERNELS.md "Pair setup"): setup6f.s, 39 straight-line instructions, replaces slice12.c's setup6 (Horner with 13 Barrett reductions, priced 406.87 per (slice, pair)). The factor-base entry gains F_j = e_j(s) r^-1 2^64 mod p, O = p 2^40 and n' = -p^-1 mod 2^64 (<= 80 bytes per ideal; STORAGE.md); c = REDC(O + sum a_j F_j) = sum a_j e_j(s) r^-1 mod p, one Montgomery step and one conditional subtract. setup_check.py ([10], audit setup6f_kernel): 3,000 cases plus 64 edge cases, equal to the definition and, in the power basis, to slice12.c's setup6 ported line by line; 39 instructions on every input. C_SETUP6 = 60 + 72 + 21.13 (was 406.87 + 72 + 21.13); 60 = 39 + 21 covers the bench driver's measured overhead (<= 19.96). Wide primes (p >= 2^63, outside setup6f's p < 2^63) keep setup6w (141.00, wide12.txt): each wide pair is charged WIDE_SETUP x C_SETUP6 with WIDE_SETUP = 1.53 (234.29 >= 141.00 + 72 + 21.13; it was 1 while setup6's 406.87 covered setup6w; [10w]). The wide factor applies wherever a wide pair's setup is priced: per slice (pairs_all), in the per-run rec7 replacement u7 (both the per-run setup added and the per-slice setup removed), and in contam_sup (D_SUP); with WIDE_SETUP = 1 these are c37's formulas.
- Scan leaves: model16 charges each scan leaf 51/64 L + ov(L) with ov the interpreted per-length overhead of scan64b.s (SCAN_OV_S, SCAN_OV_L; KERNELS.md), instead of 29.08 for every leaf. scan_check.py's table for L = 1..191 must equal model16's and be periodic mod 64 ([10s], audit scan_kernel). pool_row records leafov, the sum of ov over the row's leaf pieces. Lengths 65..255 (256-cell leaves cut by the row's interval, p2a cosets) reach 30.078, above the c36 maximum over 1..64 and 256 (29.078); they are now charged exactly.
- Survivor norms (KERNELS.md "Norms"): norms2.s, nk() compiled from generated straight-line C (norms2.s, norms2.txt and gen_norms2.py are the sections of kernels_nm.b85; fixed-width product scanning with signed 64-bit digits, the same algebra as norms.c with the cubic norm regrouped), replaces norms.c (<= 48,231 Ir). nm_check.py ([5t], audit norms2_kernel) interprets the listing on 72 inputs: N_f, N_g, L and the compare equal common12.norms and norms.c's lg; registers and memory as required; <= 16,598 instructions. nm_check.bounds() proves every intermediate fits its width for |coordinates| <= 2^13. A differential run against norms.c on 10,000,000 inputs (norms2.txt) has 0 mismatches. C_NORMS = 16,700 >= 16,598 + 7 (call) + 93: the scan survivor cold path (<= 93, [10s]) is charged per survivor here (every survivor is normed), so its ledger row (2^104.76 in c36-c37) becomes a nominal 2^66.
- Pool work: S, G and K's work and work2 sums are recomputed from the regenerated pool rows (as in c36; poolwork.py in kernels_asm.b85, model16.evaluate) at the new prices: work -1.50% in each of S, G and K at the c38 prices (S 1.5689e25 -> 1.5453e25, G 1.5600e25 -> 1.5366e25, K 6.3134e25 -> 6.2185e25; work2 likewise); row SE 0.2157%, total 0.3415%, allowance 1 + 2 SE = 1.006829, charged 1.00685 unchanged. The eight anchors' per-row work is recomputed ([2w]).
- Collection <= 2^113.741093 (c37: 2^113.762931). Opened-run expected work 2^113.9533872181 (c37: 2^113.9746866397); E[W] <= 1 + (K/2^64)(2^113.9533872181 + 2^66) < 2^112.596160059442. Core meter 2^125.0006552223.

## Revision: c39 unrolled Krylov owner kernel (this submission)

Built on c38 (setup6f.s, exact scan leaf prices, norms2.s; la_hand.s; scan64b.s, scatter8.s; collection 2^113.741093; NU = 0.01351, P_CAP = 2.9e-04, gate K = 7200350486660386459 at 0.99915, all unchanged). Only the Krylov owner kernel changes. It has the same interface, the same entry layout and the same sums: krylov5c.s (kernels_asm.b85, generated by gen_k5c.py) replaces krylov5b.s.

- Unit groups: krylov5b.s's 25-register body (ldr of the address, ten ldp, twenty adds/adcs, five cinc) is unrolled four times with a computed entry, so subs/b.ne run once per four entries: 36.5 per entry, 7.3 per unit vector-entry (was 38, 7.6). The entry costs add, lsr, and and two or three tbnz/b per group. The remainder 2 ceil(u/4) - u/2 is at most 1.5 per group and is part of the fixed work.
- General groups: two passes (vectors 0-2, then 3-4) instead of five, sharing the ldr/ldrb/subs/b.ne of each entry: 61 + 42 = 103 per entry, 20.6 per vector-entry (was 23).
- Fixed work per owner and five vectors is at most 179 (was 176). Every call costs at most 179 + 36.5 u + 103 g. This is checked by interpretation (krylov_check.py, [10]; the maximum is reached and not exceeded over all unit counts 0-8 x 0-8 and general counts 0-3 x 0-3) and by an independent Unicorn emulation of the assembled code (3,000 cases). The row tail stays 500: owner_part 4 x ceil((179 + 6)/5) = 4 x 37.
- k5: the PREREG-U campaign (unit_entries.py; the same 20 runs: 2^15 seeds 1-4, 2^16 and 2^17 seeds 1-8, weight 250, excess 1.09; the same classification, c <= 4 as c unit entries) is recomputed at U5 = 7.3, G1 = 20.6. The means are 7.6770 (2^15), 7.6517 +- 0.0059 (2^16) and 7.6104 +- 0.0021 (2^17); max mean + 2 SE is 7.6636, charged C_ENTRY_K = 7.67 (was 7.99). Unit fraction >= 0.9504 >= 0.86 in every run.
- Dense-band ratio (H4u): TABM was measured at the c33 prices (b/a = 33/7.8). The grouped/plain ratio (U a' + G b)/(U a + G b) is increasing in (G b)/(U a), with a' a fixed fraction of a (grouped sums go through the same unit loop). b/a falls to 20.6/7.3 = 2.82, below c34's 23/7.6 = 3.03, so the charged 0.8406 still bounds it, as in c34. H4u itself is unchanged.
- Linear algebra <= 2^110.553774736 (c38: 2^110.594009473; owner10.LA_BOUND = ledger row 1).
- Opened-run expected work 2^113.9495158148 (c38: 2^113.9533872181); E[W] <= 1 + (K/2^64)(2^113.9495158148 + 2^66) < 2^112.592288656142, 0.003871 bits below c38 and 0.025171 below c37. Core meter 2^125.0006533953.

## Appendix A. Field map (was field-map.md before c38; the file limit of 32 folds it in unchanged)

The wrapper's map (no precomputed isomorphism is free; needs h and g irreducible, [0]/[0b]). In F[Y], F the protected
representation of F_(p^12), factor h(Y) = Y^6+2Y^4-2Y^3-2Y^2-1 and take a root y (h splits over F), then a root x of
X^2+|u|(y+1) (it splits in F): Y -> y, X -> x is a field isomorphism, the 12 vectors y^i x^j an Fp basis; invert the 12 x 12
coordinate matrix by Gaussian elimination. One map serves both inputs; all is charged once per attack.

Bounded factorization. A completely splitting squarefree f of degree d <= 6 over F splits by gcd(R, f) or
gcd(R^((p^12-1)/2) - 1, f), R of degree < d uniform, repeated on unresolved factors: the values at the roots are jointly
uniform (Vandermonde), and two roots get opposite quadratic characters with probability ((|F|-1)/|F|)^2/2 > 1/4,
independently of earlier trials. Five splits serve h, one the quadratic; capped at 128 trials each, failure <= 6
(3/4)^128 < 2^-50 (counted). Uniform F elements use twelve Fp coordinates by 381-bit rejection sampling (<= 128
attempts, failure < 2^-128 each; < 2^16 coordinates in all, failure < 2^-112); a 2^-48 allowance covers both, and
random bits, rejections and failed trials are charged.

Cost. Per trial (mod a degree-<= 6 polynomial: powering with < 4572 bits, gcds, inversions) < 2^26 Fp12 operations,
< 2^36 over < 2^10 trials, at < 2^31 instructions each: below 2^67 instructions. Inversion, validation, pairing, scalar output, coordinate generation and
control fit with large slack in the 2^80-instruction wrapper cap. Maps and polynomials take < 2^30 bytes.
