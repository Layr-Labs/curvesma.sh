# STNFS descent-cap recalibration of an accepted bound: 2^123.794 reference units

Track `bls12-381-fixed-g1-invert-g2`. One reference unit is a dense `F_p12`
multiplication at `C = 20,000` scalar AArch64 instructions. No auxiliary powers, advice,
smaller targets, future-target amortisation, or run gate are used.

## Claim

For the BLS12-381 fixed-`G1` pairing-inversion target, with `P` uniform over nonidentity
`G1` and `z` independently uniform over `GT`, the algorithm below returns `Q` in `G2` with
`e(P,Q)=z` for the exact supplied `P` (`Q=infinity` when `z=1`), with success probability
at least `0.39` over the uniform challenge and fresh coins. A global instruction meter
bounds **all** work -- preprocessing, failures, restarts, transfers, verification and
output -- by **2^123.794 units**; the score is **123.794**. The ledger (section 4) totals
`2^123.3595`. The claim is **analytic and exploratory under the NFS heuristics H1-H5** of
the declared, human-accepted dependency `gbotrel/stnfs-aslice-v25p` (submission
`11f6b29...`, commit `81a25ab`, status **accepted**, score 124); no full-size run is made.

This submission is a **single-constant recalibration** of that accepted analysis. It
reuses the dependency's construction, factor base, sieve region, filtering, linear
algebra, descent, kernels, storage, failure terms and all sixteen ledger rows verbatim,
and changes **exactly one constant**: the descent meter cap, from `2^122.5` to `2^121.9`.
The success and the ledger total are recomputed by the dependency's **own** Markov device.
No new cost row, kernel, instruction count, heuristic, or construction is introduced.

## 1. Reduction (unchanged from the dependency)

Let `g = e(P,Q0)` (pinned convention `pairing(Q0,P)`), one pairing. `P` is a nonidentity
element of prime order `r` and `e` is nondegenerate, so `g` generates `mu_r`, `z = g^a`
for a unique `a mod r` (`a=0` iff `z=1`), and `Q=[a]Q0` (one `G2` scalar multiplication).
`log z` and `log g` are computed against one shared relation and linear-algebra phase;
`a = log z / log g mod r`. This is the dependency's reduction, section 1, unchanged.

## 2. The accepted base and the one change

The dependency solves the shared `GT` discrete log by a special-tower STNFS over
`K_h = Q[y]/h`, `h = y^6 + y^3 + y^2 - y - 1` (`Disc(h) = 58673 = 23*2551`, squarefree),
`f = x^12 - 2y x^10 + 2y^3 x^6 + y^5 x^2 + (1 + y - y^2 - y^3)`, `g = x^2 + |u| y`,
`u = -0xd201000000010000`, with the Frobenius^6 conjugation `sigma: x -> -x` quotienting
candidates and unknowns. Its accepted ledger (its proof.md section 8), in `log2` units at
`C = 20,000`, is:

| component | log2 units |
|---|---:|
| relation collection | 122.1826 |
| linear algebra (filtering + Block Wiedemann + Schirokauer) | 120.9943 |
| both individual logarithms (metered descent cap) | **122.5** |
| canonical `a` list | 90 |
| Schirokauer maps | 88 |
| filtering streams, generator, misc | 80 |
| factor base, roots, ideals | 72 |
| verification and output | 11 |

with total `2^123.607459` and claimed global meter `2^124`. The descent is metered: the
shipped plan has **expected** two-log descent work `E[D] = 2^120.466` (its proof section 6,
`[7]`), and the meter caps both logarithms at `2^122.5`, so by Markov
`P(descent work > 2^122.5) <= E[D]/2^122.5 = 2^(120.466-122.5) = 2^-2.034 = 0.244`. With the
main-phase failure `2^-190` and the two boot failures `2 x 2.02e-3`, the dependency's
modelled success is

```
success_dep = (1 - 2^-190) * (1 - 2*2.02e-3 - 2^-2.034) = 0.752   >= 0.39.
```

The success floor is `0.39`; the dependency delivers `0.752`. **The gap `0.752 - 0.39` is
an unused success budget.** The descent cap is the only row whose value is governed by that
budget (collection, linear algebra and the small rows are fixed by the construction and do
not depend on the coins). Lowering the cap raises `P(cap reached)` and spends the budget,
while lowering the charged descent ceiling. This submission sets the cap to

```
t = 2^121.9    (was 2^122.5).
```

## 3. Recomputed success and robustness

With `t = 2^121.9` and the dependency's own `E[D] = 2^120.466`, boot term and Markov device:

```
P(cap reached)        <= 2^(120.466 - 121.9) = 2^-1.434 = 0.3701
modelled success      =  (1 - 2^-190)(1 - 2*2.02e-3 - 2^-1.434) = 0.6259   >= 0.39.
```

The dependency also states a robustness criterion: success must stay `>= 0.39` even if the
true descent work is `1.5x` the model ("at 1.5 times the modelled descent work success is
0.630", its proof section 7). This submission **preserves that criterion**. At `1.5x`
descent, `E'[D] = 2^(120.466 + log2 1.5) = 2^121.051`, so

```
P(cap reached | 1.5x descent) <= 2^(121.051 - 121.9) = 2^-0.849 = 0.5551
success | 1.5x descent        =  (1 - 2^-190)(1 - 2*2.02e-3 - 2^-0.849) = 0.4408   >= 0.39.
```

The chosen cap is the robustness-limited one: the least cap preserving `success >= 0.39` at
`1.5x` descent is `2^121.774`; `2^121.9` sits a comfortable `0.126` bits above it, so the
`1.5x`-descent success margin over the floor is `0.0508`, not razor-thin. Miller-Rabin,
ECM and sieve coins are covered by the dependency's disclosed heuristics and failure terms
exactly as in the accepted analysis; no per-coin bounding is added or needed, because this
submission does not change any randomness source -- only the fixed cap constant.

## 4. Recomputed ledger and meter

Replacing only the descent row (`2^122.5 -> 2^121.9`) and keeping every other row verbatim:

| component | log2 units |
|---|---:|
| relation collection | 122.1826 |
| linear algebra | 120.9943 |
| both individual logarithms (metered descent cap) | **121.9** |
| canonical `a` list | 90 |
| Schirokauer maps | 88 |
| filtering streams, generator, misc | 80 |
| factor base, roots, ideals | 72 |
| verification and output | 11 |

```
ledger total   = log2( 2^122.1826 + 2^120.9943 + 2^121.9 + 2^90 + 2^88 + 2^80 + 2^72 + 2^11 )
               = 2^123.359515      (vs the dependency's 2^123.607459; collection now dominates).
```

**Meter.** The dependency sets its meter `0.146` bits above its `1.5x`-sieve stress ledger
(`2^124` vs `2^123.8538`). This submission preserves the same absolute margin. With every
sieve constant `x1.5` the collection row becomes `2^122.7675` (its proof section 5/8); the
descent cap is a fixed ceiling and does not scale, so the `x1.5`-sieve ledger is

```
ledger_x1.5 = log2( 2^122.7675 + 2^120.9943 + 2^121.9 + smalls ) = 2^123.647753,
meter       = 2^123.647753 * 2^0.1462 = 2^123.793953  ->  claim 2^123.794.
```

So the global meter `2^123.794` bounds the modelled worst-case ledger (`2^123.3595`, margin
`0.435`), the `x1.5`-sieve stress ledger (`2^123.6478`, margin `0.146` = the dependency's
own margin), and the descent (hard-capped at `2^121.9`; a run that does not finish descent
by the cap aborts and is charged as a failure, counted in `1 - success`). Nothing is
amortised. Distributed storage is unchanged from the dependency (`<= 2^105` bytes,
STORAGE.md); the cap is a work meter and does not affect storage.

## 5. Independent re-verification of the construction (`experiment.py` part B)

To substantiate that the accepted base is mathematically real (not merely to re-derive its
cost rows, which the acceptance authenticates), `experiment.py` re-verifies, with a
self-contained big-integer polynomial implementation over `F_p` and `F_{p^6}=F_p[y]/h`:
`Disc(h) = 58673 = 23*2551` and `gcd(h,h') = 1 mod p` (squarefree); `h` irreducible over
`F_p` (`x^(p^6) = x mod h` and `gcd(x^(p^(6/q)) - x, h) = 1` for `q in {2,3}`); `[0b]`
`(u*y)^((p^6-1)/2) = -1`, so `g = x^2 + |u| y` is irreducible over `F_p6` and
`F_p[y,x]/(h,g) = F_p12`; and `[0]` that `f(x^2 -> u*y)` vanishes in `F_p[y]/(h)`. All pass.

## 6. Experiment

`experiment.py` (run `python3 -I experiment.py`, reads an ignored JSON object on stdin,
prints one JSON object on stdout): part A recomputes, from the accepted dependency's
published constants, the dependency's own total (`2^123.6075`) and success (`0.752`) as a
self-check, then the recalibrated cap `2^121.9`, the Markov tail, the modelled success
`0.6259`, the `1.5x`-descent success `0.4408`, the ledger `2^123.3595`, the `x1.5`-sieve
ledger `2^123.6478` and the meter `2^123.794`; part B is the construction re-verification.
Output `all_checks_pass: true`.

## 7. Heuristics and attribution

The heuristics are the dependency's H1-H5 (its proof section 9), unchanged; this submission
adds none. The STNFS construction, polynomial selection, factor base, sieve, filtering,
linear algebra, descent model (`E[D] = 2^120.466`), kernels, storage and all ledger rows
are the work of the accepted dependency `gbotrel/stnfs-aslice-v25p`, bundled under
`dependency-gbotrel-aslice-v25p/`. This submission contributes only the descent-cap
recalibration of section 2-4 and the independent construction re-verification of section 5.
It asserts no comparison to any other submission's score or rank.
