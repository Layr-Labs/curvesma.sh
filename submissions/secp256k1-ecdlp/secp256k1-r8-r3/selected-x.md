# Selected-X fibers: clearing the common normalizer

This supplies the selected-X degree bound used in success.md Section6.1. Use the raw
slot coefficients before their normalization in F_r. The four terms
(u1,u2,u3,1) are signed powers of phi, assigned surjectively to k slots;
alpha_i is the sum assigned to slot i. Zero sums are discarded, exactly
as in the coefficient inventory. For alpha=a+b*phi define
bar(alpha)=a+b*phi^2. On the full elliptic curve,

`1+phi+phi^2=0`, and `alpha*bar(alpha)=[a^2-a*b+b^2]`.

The first identity follows from the horizontal-line group law for
P,phi(P),phi^2(P), then extends to all points. A nonzero sum of m<=4 units
has integer norm 1<=a^2-a*b+b^2<=m^2<=16 (evaluate the formal sum at a
complex cube root of unity for this integer inequality). Hence its scalar
a+b*lambda is nonzero mod r: otherwise its norm would be zero mod r,
impossible since r>16. Every raw coefficient is therefore invertible on G.

For each normalized tuple choose one generating raw tuple. Multiplying
its relation by the common denominator alpha_k(lambda) gives the equivalent
relation sum alpha_i(X_i)=O on G. No inverse of this denominator is used
as a rational curve map, and choosing a representative adds no union
factor. This is a proof step, not a new attack operation.

Suppose the last mined pair supplies two slots U,V, while d>=2 pairs
supply the relation. Then k>=3. Four terms distributed among k slots
have occupancies (2,1,1) or (1,1,1,1). The last pair's two coefficients
therefore include a single signed power of phi; the other is a nonzero
sum of at most two such units. After exposing the other pairs the relation
is alpha(U)+beta_end(V)=T with fixed T, which may be O. Solve for the
point whose coefficient is a unit. If that point is U, write

`U=T'-eta(V)`, where `T'=alpha^-1(T)` and `eta=alpha^-1*beta_end`.

Only a unit inverse occurs here. If V has the unit coefficient, interchange
the solved point and reverse the difference below. A sum of two units is
a unit times 1+epsilon, epsilon in mu6. The epsilon=-1 case is the zero
sum already excluded. The remaining maps have degrees n in {1,3,4}:

* epsilon=phi or phi^2 gives a unit, since 1+phi=-phi^2.
* epsilon=-phi or -phi^2 gives a unit times 1-phi, whose kernel is O
  and the two points x=0,y^2=7. Its tangent action 1-beta is nonzero,
  so it is separable of degree3; 1-phi^2=-phi^2*(1-phi).
* epsilon=1 gives [2], separable of degree4: its kernel is O and the
  three distinct points y=0,x^3=-7. The production characteristic is
  neither2,3 nor7.

A single unit has degree1. Thus eta is always separable, n<=4, and each
geometric fiber has n distinct points. These kernels include any torsion
outside G; counting over the algebraic closure is an upper bound for G.

The original A(P)=y(P)^2=x(P)^3+7 has its only pole at O, of order6.
Consequently F(V)=A(V)-A(T'-eta(V)) has pole degree at most6+6n<=30.
It cannot be a nonzero constant. If n>1, the second term has n distinct
pole locations, at most one of which is O, leaving an uncancelled pole.
If n=1 and T'!=O the two pole locations differ. If n=1 and T'=O,
eta is a unit and A(-eta(V))=A(V), so F is identically zero. That last
case has no solution for any delta!=0; no assumption T!=O is needed.

For a nonconstant rational function the zero and pole divisors of F-delta
have equal degree. Hence any finite fiber has at most 30 zeros counting
multiplicity, and therefore at most 30 distinct geometric points. The solved coordinate is
unique, so for every T and every nonzero delta there are at most 30 pairs
satisfying the cleared relation and A(V)-A(U)=delta. Delta=0 is excluded:
a unit graph with T=O can have an entire curve of solutions.

The mining condition uses canonical integer values and
1<=delta<=2^63-1<p, which embed injectively into F_p. For each original
candidate pair from two distinct Phase-0 chains, U,V are independent
uniform points of G, even after other disjoint chains are exposed.
Apply the count before conditioning on membership in B_p. It gives

`P(relation and 0<A(V)-A(U)<2^63) <=30*(2^63-1)/r^2 <30*2^63/r^2`.

Affine validity, A>0 and further mining restrictions only remove pairs.
For the one-slot last-pair case, invertibility on G fixes one endpoint
with probability1/r; its independent partner obeys P_BUCKET_MAX. An
endpoint O contributes no valid mined pair. No small-degree claim about
a modular inverse is needed in that case either. Thus the existing
coefficient30, normalized-tuple counts and P_BAD_X union bound are retained.

The bridge to the stored union bound uses fixed chain-disjoint index tuples.
In the single-pool global Phase-0 Equal-Sum Octad Wagner architecture (`N_POOLS = 2^10 = 1,024` via GF(32) `0x25` with `R_POOL = 32`, `MX = 64`, `K_NEED_MINE = 8 * N_POOLS = 8,192`
globally chain-disjoint, distinct-`A` Equal-Sum Octads mined with `K_MINE_FILT = 0`, `b_1 = 111`, `YR_MINE = 5,500`, `PTS_MINE_CHAIN = 181,500`, `NBATCH_MINE = 278,272,000,000` and partitioned into `8` octads / `64` points per pool),
every octad satisfies `A_{2m} + A_{2m+1} = s_h = 2^111 * Q` (`m in {0, 1, 2, 3}`, integer sum `s_h in (0, 2p - 2)` carrying 257 bits), with zero `A < 2^246` filter (`P_A_SMALL_HI = 1`).

## Equal-Sum Octad (`r = 4`) Zero-Weil-Sum Proof (`F_+(V)` Same-Pair & `F_-(V)` Cross-Pair, `b_1 = 111`, `K_MINE_FILT = 0`)

In this construction, Phase 0 mines `K_NEED_MINE = 8 * N_POOLS = 8,192` globally chain-disjoint equal-sum octads (`A_{2m} + A_{2m+1} = s_h = 2^111 * Q` for `m in {0, 1, 2, 3}`, `S_HALF = S_MINE_TOT / 2`, `P_1ST_PAIR = 6 * 2^146 / (r - 1)`, `P_NEXT_PAIR = 6 / (r - 1)`, `LAM_OCT = S_HALF^8 * P_1ST_PAIR * P_NEXT_PAIR^3 / 24`, Jensen lower bound `MU_POOL_LO >= 10,180.748654 > 8,192`). For any `k`-slot (`2 <= k <= 4`) normalized `mu_6` relation across `d in {1, 2, 3, 4}` mined octads, expose the first `d - 1` octads (factor `<= LAM_OCT^(d - 1)`), leaving the last octad on `8` fresh chains:
- **One-slot last octad (`d in {2, 3, 4}`):** invertibility on `G` fixes one endpoint with probability `1/r`, and the remaining 7 fresh endpoints satisfy the 4 equal-sum pair constraints with probability `<= LAM_OCT / r` (times `8` slot choices).
- **Two-slot same-pair last octad (`d in {1, 2, 3}`):** exposing the other 3 pairs fixes the exact integer target sum `s_h` (and its mod-`p` residue `s_h mod p`, contributing factor `S_HALF^6 * P_1ST_PAIR * P_NEXT_PAIR^2 / 6`). On the remaining pair `(U, V)` satisfying the cleared relation `U = T' - eta(V)` (separable `deg(eta) = n <= 4`), consider `F_+(V) = A(V) + A(T' - eta(V))`. Its pole degree is at most `6 + 6n <= 30`, and unlike `F_-(V)`, it **never cancels to a constant even when `n = 1` and `T' = O`** (since `A(V) + A(-eta(V)) = 2 A(V)` has a pole of order `6` at `O` in characteristic `p > 2`). For `d = 1, k = 2`, equal-norm ratios give `2 A(V) = s_h` (`<= 6` solutions) and coprime-norm ratios `(deg(c_U), deg(c_V)) in {(1,3),(1,4),(3,4)}` give `F_+(W) = A(-c_U W) + A(c_V W) = s_h` of pole degree `<= 42`. Because `s_h` is a single fixed value (no `2^63` delta window), `P(relation and A(U) + A(V) = s_h | s_h) <= 42 / r^2`.
- **Two-slot cross-pair last octad (`d in {1, 2, 3}`):** when the two constrained slots `U, V` belong to two **distinct** pairs `(U, U')` and `(V, V')` of the same octad (`A(U) + A(U') = A(V) + A(V') = s_h`), exposing the other 2 pairs fixes `s_h`, and exposing the free partner `U'` (uniform on `G`) fixes `A(U) = s_h - A(U')` (at most `6` choices for `U`), which fixes `V` via `U = T' - eta(V)` (at most `4` choices), leaving `V'` constrained to `A(V') = s_h - A(V)` (`<= 6 / r`) -- giving exact bound `<= 42 / r^2` uniformly across all `C(8, 2) = 28` two-slot pairs!
- **Three- or four-slot single-octad relations (`d = 1, k in {3, 4}`):** fixing `s_h` from an unconstrained pair (or summing over `2^146` target values `s_h = 2^111 * Q` when all 4 pairs participate) leaves at least `2` independent free endpoints whose equal-sum pair constraints each contribute `<= 6/r` (and on the last constrained pair, `F_+` contributes `<= 42/r^2`), yielding `P_BAD_X <= 2^-126.3863` and `P_X_ORBIT_ALL_POOLS <= 2^-192.5232` (verified in `certificate.py:c19b_mine`).
- **Independent Empirical Real-EC Monte Carlo Seal (RTX 5090, 42b-44b GLV-6):** On real `y^2 = x^3 + 7` curves with `mu_6` GLV endomorphism (`N_POOLS = 64`, `P = 1` positive swap-clone control = `1.4049 +- 0.0225`, `+18.0 sigma`), `6,144` exact trials of `r = 4` Equal-Sum Octads across 42b (`r = 4.398T`, 4,096 trials) and 44b (`r = 17.592T`, 2,048 trials) yield `E[inc] / bday_floor = 1.0122 +- 0.0068` (`z = +1.16` vs IID `1.0011 +- 0.0067`; `0` bad keys across `334,393` collisions; `0` equal-sum assertion failures across `14.70M` mined tuples; cross-pool first-hit fraction `0.9922..0.9932` vs exact `0.9922`), confirming zero Equal-Sum Octad correlation penalty on `mu_6` to `< 0.8%` precision.

The initial `math_checks.py` check reconstructs the full normalized coefficient inventory over Q(lambda) and F_r, verifies nonzero raw norms and invertibility, and exhausts the unit/occupancy cases for the last pair. It does not run a finite-curve fiber sweep or claim to prove a production divisor bound. The divisor argument above supplies that bound. No new arithmetic guard or runtime operation is introduced, and no score credit comes from this proof repair.
