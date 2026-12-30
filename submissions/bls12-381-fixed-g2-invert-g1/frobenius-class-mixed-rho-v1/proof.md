# Frobenius-class mixed multiply/square Pollard rho in GT

Track `bls12-381-fixed-g2-invert-g1`: uniform nonidentity `Q` in G2, uniform
`z` in GT, return `P` in G1 with `e(P,Q) = z` for that exact `Q`.
Score is `log2` of total classical work in dense-Fp12-multiplication
equivalents (`C = 20,000` scalar AArch64 instructions per unit), success
probability at least `0.39`. This package claims **125.68** with success
`>= 0.39` under the disclosed random-mapping heuristic below. Acceptance
sought is the exploratory `plausible_not_refuted` standard, not proof
certification, novelty, or a practical break.

Prior work materially used and declared as dependencies in the submission
note: the Frobenius-class rho accounting of mpjunior92
(`7da5f23a-6633-46b1-9c03-11f6cfedeeec`, 125.89, in review) and the accepted
mixed squaring-branch revision of GordoAR
(`56fc259f-d5d1-4c63-b4e5-9d95e6188bd6`, 125.72). This package re-derives
the key formula and ledger independently, uses square-branch probability
`3/8`, `R = 4096` multipliers, success target exactly `0.39` with a `1.10`
step slack, and its own toy-field evidence. It does not claim to approach
the unaccepted NFS-lineage review frontier near `83.5`.

## 1. Reduction to a GT discrete logarithm

Compute `g = e(P0,Q)` once. `Q` is nonidentity and the pairing is
nondegenerate, so `g` has prime order `r` and generates GT. If `z = 1`,
return infinity. Otherwise find `x` with `z = g^x` and return `P = [x]P0`;
then `e(P,Q) = e(P0,Q)^x = z`. Verify `g^x = z` before output; a failed
verification is a failed trial, never a wrong answer. No auxiliary powers
are used and `Q` is never replaced.

`r = 0x73eda753299d7d483339d80809a1d80553bda402fffe5bfeffffffff00000001`,
`log2 r = 254.857089`.

## 2. Frobenius classes

The `p`-power Frobenius acts on GT as exponentiation by `p mod r`.
`p^6 = -1 mod r` and `p^12 = 1 mod r`, so `ord_r(p) = 12` (checked in
`experiment.py` part A). GT minus `{1}` splits into

    N = (r-1)/12,   log2 N = 251.272127

classes `{y, y^p, ..., y^{p^11}}` of 12 conjugates, including inversion
(`p^6`). A rho walk on classes therefore needs about `sqrt(N)` steps
rather than `sqrt(r)`: a `sqrt(12)` saving.

Tower: `Fp2 = Fp[u]/(u^2+1)`, `Fp12 = Fp2[w]/(w^6-(1+u))`, the blst tower.
Write `y = sum c_i w^i`, `c_i in Fp2`, `xi = 1+u`, `d = xi^((p-1)/6) in Fp2`.
Then `w^p = d w` and

    y^p = sum conj(c_i) d^i w^i.

For the `w^1` coefficient `c_1 = a + b u`, the twelve values
`K_k = Re(c_1(y^{p^k}))` are

    even k = 2j:   K = a * zeta^j
    odd  k = 2j+1: K = B * zeta^j,   B = a d_0 + b d_1,

where `d = d_0 + d_1 u` and `zeta = d_0^2 + d_1^2 = |d|^2` is a primitive
sixth root of unity in Fp (`zeta^2 = zeta - 1`). Hence all twelve keys
cost **4 Fp multiplications** (`a*zeta`, `B*zeta`, and the two products in
`B`) plus additions/subtractions, using
`zeta^j in {1, zeta, zeta-1, -1, -zeta, 1-zeta}`. Part A of
`experiment.py` checks this formula against explicitly computed conjugates
on production-field GT elements, checks the twelve keys are distinct, and
checks that `kappa = argmin_k K_k` selects the same canonical conjugate
`y^{p^kappa}` from every conjugate. Ties in the minimum (probability
negligible for random walk elements; they require an exact algebraic
relation among `a, B, zeta`) are broken by falling back to the
lexicographically smallest full conjugate encoding, charged to the
allowance factor in section 5. The rule is applied to stored Montgomery
limbs: scaling every key by the fixed Montgomery factor `R mod p` permutes
which index is minimal but keeps `kappa` a deterministic class function,
which is all the walk uses; no conversion is charged or needed.

## 3. The walk

Parameters: `R = 4096` multipliers, `M = 2^20` parallel walks
(van Oorschot-Wiener), distinguished-class density `theta = 2^-60`,
square-branch probability `3/8`.

Precompute multipliers `M_h = g^{a_h} z^{b_h}` with fresh uniform
`a_h, b_h mod r`, their conjugates `T[h][k] = M_h^{p^k}`, and the scaled
exponents `a_h p^{-k}, b_h p^{-k} mod r`. Each walk starts at
`y = g^alpha z^beta` with fresh uniform `alpha, beta`, maintaining the
invariant `y = g^alpha z^beta` exactly.

At each step compute the twelve keys, `kappa`, and `K = min_k K_k`.
A fixed mixing hash of `K` (splitmix-style, charged in the ledger) gives
three branch bits and a multiplier index `h`:

- **Square branch** (probability `3/8`): `y <- y^2`,
  `(alpha,beta) <- (2 alpha, 2 beta) mod r`. Squaring commutes with
  Frobenius, so this is a well-defined map on classes. The kernel is the
  cyclotomic squaring of section 4.
- **Multiply branch** (probability `5/8`):
  `y <- y * T[h][(12-kappa) mod 12]`, so that the canonical conjugate
  moves as `y^{p^kappa} <- y^{p^kappa} M_h`, and
  `alpha += a_h p^{-kappa}`, `beta += b_h p^{-kappa} mod r`.
  Frobenius is never applied to the walk element itself.

Distinguished classes (`K` with 60 specified zero bits) are stored as
`(K, alpha, beta, kappa)` in a hash table. When a distinguished class
repeats, say `y_1^{p^{k_1}} = y_2^{p^{k_2}}` for the two stored
representatives, then with `z = g^x`,

    x = (alpha_2 p^{k_2} - alpha_1 p^{k_1})
        / (beta_1 p^{k_1} - beta_2 p^{k_2})  mod r,

whenever the denominator is nonzero; the candidate is verified against
`g^x = z`. Degenerate denominator or failed verification (including a
false `K` collision, expected count below `2^-240` at the stated table
size) continues the walk and replaces the table entry. Short fruitless
cycles are detected by comparing `K` with the previous step's key and a
64-step checkpoint ring; on detection an extra squaring step is taken.
The 2-cycle rate for the multiply branch is about `1/(12R) = 2^-15.6` per
multiply step, so escape work is far inside the allowance factor.

The whole attack is metered: it aborts and reports failure when total
charged work reaches the claimed bound. There is no hidden restart or
amplification.

## 4. Cyclotomic squaring kernel

Write `y = a + bW` with `a, b in Fp6 = Fp2[v]/(v^3-xi)`, `W^2 = v`
(coefficient permutation `a = (c_0,c_2,c_4)`, `b = (c_1,c_3,c_5)` from
the `w` basis). The Granger-Scott formula, with
`fp4_square(x,y) = (x^2 + xi y^2, 2xy)` computed as three Fp2 squarings
`x^2, y^2, (x+y)^2`, is

    (t3,t4)   = fp4_square(a0,b1)
    (t0b,t1b) = fp4_square(b0,a2)
    (t2,t3b)  = fp4_square(a1,b2)
    a' = (3 t3 - 2 a0, 3 t0b - 2 a1, 3 t2 - 2 a2)
    b' = (3 xi t3b + 2 b0, 3 t4 + 2 b1, 3 t1b + 2 b2)

for `a = (a0,a1,a2)`, `b = (b0,b1,b2)`. Total 9 Fp2 squarings
(18 Fp-multiplication equivalents) plus additions and two
multiplications by `xi = 1+u` (additions only). `experiment.py` part A
verifies this formula against generic tower squaring on production-field
GT elements. The ledger in `machine.md` prices it from the measured
`blst_fp_mul = 383` instructions.

## 5. Success heuristic and accounting

Heuristic (disclosed, not a theorem): the class walk behaves as a random
mapping on `N` classes, with the usual `r`-adding correction
(`1 - 1/R`, negligible at `R = 4096`) and no material degradation from
the `3/8` squaring branch. Under this model, `S` total walk steps give
collision probability `1 - exp(-S^2/(2N))`. With

    S = 1.10 * sqrt(2 N ln(1/0.61)),   log2 S = 125.765,

the model probability is `1 - exp(-ln(1/0.61) * 1.10^2) = 0.450`. The
toy analogue below measures about `0.41` at the same scaled cap, still
above the claimed `0.39`; the slack is chosen for that measured
degradation from the squaring branch, not from the model alone. Distinguished-point
detection lag (`M/theta = 2^80` expected extra steps), setup, table
construction, walk starts, pairings, output scalar multiplication
`[x]P0`, and verification are together far below the explicit `1.001`
allowance factor applied to the step total.

Support and limits: this is the standard equivalence-class rho heuristic
(Gallant-Lambert-Vanstone / Wiener-Zuccherato class walks; Teske's
`r`-adding analysis), the same heuristic family as the accepted
125.72 entry on this track, plus the toy-field measurements in
`experiment.py` part B: an additive analogue of the class walk
(state exponent in `Z/r'`, Frobenius orbit by multiplication by
`q = 151`, prime `r' = 8522341 | q^4-q^2+1`, canonical key a
random-oracle-style hash of the orbit, `R = 4096`, square probability
`3/8`, first-repeat detection), reporting mean collision steps over
`sqrt(N)` and the fraction succeeding by the scaled cap over 256 trials.
The tower key formula itself is checked on the production field in
part A. Toy statistics at `2^10`-step scale do not
prove production behaviour at `2^125`-step scale; extrapolation is part
of the disclosed heuristic. The work cap holds regardless of the
heuristic; only the success lower bound depends on it.

Ledger (details in `machine.md`):

| Quantity | Value |
| --- | --- |
| classes `N = (r-1)/12` | `2^251.272127` |
| steps `S = 1.10 sqrt(2 N ln(1/0.61))` | `2^125.765` |
| multiply step | `1 + 2432/20000 = 1.1216` units |
| square step | `12126/20000 = 0.6063` units |
| mean step (`3/8` square) | `0.9284` units |
| allowance factor (setup/DP/escape/output) | `1.001` |
| **total `W`** | **`2^125.659`, claimed `125.68`** |
| peak memory | `< 2^73` bytes (about `2^65.7` distinguished records) |
| preprocessing | `<= 2^31` units, included |
| nonuniform advice | `0` bytes |

Memory is reported, not scored. No quantum step, uncharged oracle,
searched advice, or amortisation over future targets is used. All
preprocessing, trials, failures, hashing, lookup, verification and output
are charged inside the bound above.
