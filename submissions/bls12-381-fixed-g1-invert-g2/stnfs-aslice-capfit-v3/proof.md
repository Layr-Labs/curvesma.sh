# STNFS descent-cap recalibration: 2^123.794 reference units

Track `bls12-381-fixed-g1-invert-g2`. One reference unit is a dense `F_p12` multiplication
at `C = 20,000` scalar AArch64 instructions. No auxiliary powers, advice, smaller targets,
future-target amortisation, or run gate are used.

## Claim

For the BLS12-381 fixed-`G1` pairing-inversion target, with `P` uniform over nonidentity
`G1` and `z` independently uniform over `GT`, the algorithm below returns `Q` in `G2` with
`e(P,Q)=z` for the exact supplied `P` (`Q=infinity` when `z=1`), with success probability
at least `0.39` over the uniform challenge and fresh coins. A global instruction meter
bounds **all** work -- preprocessing, failures, restarts, transfers, verification and
output -- by **2^123.794 units**; the score is **123.794**. The ledger (section 4) totals
`2^123.3595`. The claim is **analytic and exploratory under the NFS heuristics H1-H5** of
the bundled STNFS analysis `stnfs-aslice-v25p` by G. Botrel (its model-evaluation
package bundled under `dependency-gbotrel-aslice-v25p/`); no full-size run is made.

This submission is a **single-constant recalibration** of that bundled analysis: it reuses
the construction, factor base, sieve region, filtering, linear algebra, descent model,
kernels, storage, failure terms and all sixteen ledger rows, and changes **exactly one
constant** -- the descent meter cap, from `2^122.5` to `2^121.9`. The success and the ledger
total are recomputed by the bundled analysis's **own** model code and Markov device. No new
cost row, kernel, instruction count, heuristic, or construction is introduced.

The supporting numbers are **not taken on faith and not substituted as fixed values**:
`experiment.py` imports the bundled modules and **evaluates the production models in this
process** (section 3), reproducing the relation-collection, linear-algebra and descent
figures before applying the one change. The bundled package is self-contained Python
(stdlib only); its own `evidence16.py` reproduces all eighteen internal checks in ~22s
(`python3 -I dependency-gbotrel-aslice-v25p/evidence16.py <<< '{}'`).

## 1. Reduction

Let `g = e(P,Q0)` (pinned convention `pairing(Q0,P)`), one pairing. `P` is a nonidentity
element of prime order `r` and `e` is nondegenerate, so `g` generates `mu_r`, `z = g^a` for
a unique `a mod r` (`a=0` iff `z=1`), and `Q=[a]Q0` (one `G2` scalar multiplication). `log z`
and `log g` are computed against one shared relation and linear-algebra phase;
`a = log z / log g mod r`.

## 2. Construction and the one change

The `GT` discrete log is solved by a special-tower STNFS over `K_h = Q[y]/h`,
`h = y^6 + y^3 + y^2 - y - 1` (`Disc(h) = 58673 = 23*2551`, squarefree, so `O_h = Z[y]`),
`f = x^12 - 2y x^10 + 2y^3 x^6 + y^5 x^2 + (1 + y - y^2 - y^3)`, `g = x^2 + |u| y`,
`u = -0xd201000000010000`, with the Frobenius^6 conjugation `sigma: x -> -x` quotienting
candidates and unknowns (bundled proof.md section 2; re-verified independently in section 5).

The bundled ledger (its proof.md section 8; **re-evaluated** here, section 3), in `log2`
units at `C = 20,000`, is relation collection `2^122.1826`, linear algebra `2^120.9943`,
both individual logarithms (metered descent cap) `2^122.5`, canonical `a` list `2^90`,
Schirokauer maps `2^88`, filtering `2^80`, factor base `2^72`, verification `2^11`, total
`2^123.607459` at meter `2^124`. The descent is metered: the shipped plan has **expected**
two-log descent work `E[D] = 2^120.466`, and the meter caps both logarithms at `2^122.5`, so
by Markov `P(descent work > 2^122.5) <= E[D]/2^122.5 = 2^-2.034 = 0.244`. With the main-phase
failure `2^-190` and two boot failures `2*2.02e-3`, the modelled success is

```
success = (1 - 2^-190)(1 - 2*2.02e-3 - 2^-2.034) = 0.752   >= 0.39.
```

The success floor is `0.39`; the analysis delivers `0.752`. The gap `0.752 - 0.39` is an
**unused success budget**. The descent cap is the only ledger row governed by it (relation
collection and linear algebra are fixed by the construction and do not depend on the coins).
Lowering the cap raises `P(cap reached)` and spends the budget, while lowering the charged
descent ceiling. This submission sets the cap to `t = 2^121.9`.

## 3. Evaluation of the models in this process (`experiment.py` part A)

`experiment.py` does not substitute published constants. It locates the bundled dependency
directory (beside this file for a local run, or under `/snapshot/files/` in the scoring
runner), adds it to `sys.path`, imports `common12`, `model16`, `descent16`,
`threshold_model`, `lattice_count_bounds` and `retain16`, and runs the production models:

- loads the production relation pool `pool12-1.b85 + pool12-2.b85` (`model16.load_pool`);
- builds the region geometry from `config.json` and the certified count corrections
  (`lattice_count_bounds.correction`, `model16.Geometry`);
- evaluates the yield/cost model `model16.evaluate` -> **relation collection `2^122.1826`**
  and `log2 U`;
- evaluates the linear-algebra model `model16.linear_algebra` -> **`2^120.9943`**;
- loads the measured statistics `stats16.b85` and evaluates the descent model
  `descent16.evaluate` over the shipped plan and boot -> **expected two-log work `E[D] =
  2^120.466`** and the per-boot failure `phi = 2.019e-3`.

From these **evaluated** quantities it reconstructs, through the bundled analysis's own
`model16.total_log2`, the dependency's own total `2^123.607459` and success `0.7518` as a
self-check (matching the published `2^123.607459` and `0.752`), then applies the one change.
The full internal check suite (resultant, tower, rho, pool regeneration, region, linear
algebra, ball counts, missing logs, record widths, descent feasibility, toy, audit,
retention, ECM, number fields, feasibility, within-claim, success) is reproduced by the
bundled `evidence16.py`.

## 4. Recomputed success, robustness, ledger and meter

With `t = 2^121.9` and the evaluated `E[D] = 2^120.466`, `phi = 2.019e-3` and the Markov
device (charged descent work `= min(D,t) <= t`; a run not finishing descent by the cap
aborts and is charged as a failure):

```
P(cap reached)        <= 2^(120.466 - 121.9) = 2^-1.434 = 0.3701
modelled success      =  (1 - 2^-190)(1 - 2*2.02e-3 - 2^-1.434) = 0.6259   >= 0.39.
```

**Robustness is preserved.** The bundled analysis requires success `>= 0.39` even if the
true descent work is `1.5x` the model. At `1.5x` descent, `E'[D] = 2^121.051`, so

```
P(cap reached | 1.5x descent) <= 2^(121.051 - 121.9) = 2^-0.849 = 0.5551
success | 1.5x descent        =  (1 - 2^-190)(1 - 2*2.02e-3 - 2^-0.849) = 0.4409   >= 0.39.
```

The chosen cap is the robustness-limited one: the least cap keeping `success >= 0.39` at
`1.5x` descent is `2^121.774`; `2^121.9` sits `0.126` bits above it. No randomness source is
changed (Miller-Rabin, ECM and sieve coins are the bundled analysis's, under its disclosed
heuristics and failure terms); only the fixed cap constant changes.

**Ledger**, via the bundled `model16.total_log2` with only the descent row changed
(`2^122.5 -> 2^121.9`):

```
ledger total = total_log2(2^122.1826, 2^120.9943, 2^121.9) = 2^123.359502
             (relation collection 2^122.1826 now dominates; the bundled total was 2^123.607459).
```

**Meter.** The bundled analysis sets its meter `0.1462` bits above its `1.5x`-sieve stress
ledger (`2^124` vs `2^123.8538`). This submission preserves the same absolute margin. With
every sieve constant `x1.5` the collection row is `2^122.7675` (the descent cap is a fixed
ceiling and does not scale), so, again through `model16.total_log2`,

```
x1.5-sieve ledger = total_log2(2^122.7675, 2^120.9943, 2^121.9) = 2^123.647740
meter             = 2^123.647740 * 2^0.1462 = 2^123.793902  ->  claim 2^123.794 < 2^124.
```

The meter bounds the modelled worst-case ledger (`2^123.3595`), the `1.5x`-sieve stress
ledger (`2^123.6477`) and the hard-capped descent (`2^121.9`). Storage is unchanged
(`<= 2^105` bytes, the bundled STORAGE.md); the cap is a work meter and does not affect it.
Nothing is amortised; nonuniform advice is `2^0` bytes.

## 5. Independent construction verification (`experiment.py` part B)

Independently of the bundled code, `experiment.py` computes the **integer** discriminant of
`h` as `Disc(h) = (-1)^(6*5/2) * Res(h, h') / lc(h)` via an exact Sylvester-matrix
determinant over `Q`, obtaining `Res(h,h') = -58673`, `Disc(h) = 58673`, then factors
`58673 = 23 * 2551` with both factors verified prime by trial division -- so `h` is
squarefree over `Z` and `O_h = Z[y]`. (The earlier revision wrongly hard-coded this value;
it is now genuinely computed.) With a self-contained big-integer polynomial implementation
over `F_p` and `F_{p^6} = F_p[y]/h` it further verifies: `h` irreducible over `F_p`
(`x^(p^6) = x mod h` and `gcd(x^(p^(6/q)) - x, h) = 1` for `q in {2,3}`); `[0b]`
`(u*y)^((p^6-1)/2) = -1`, so `g = x^2 + |u| y` is irreducible over `F_p6` and
`F_p[y,x]/(h,g) = F_p12`; and `[0]` `f(x^2 -> u*y)` vanishes in `F_p[y]/(h)`. All pass,
unconditionally.

## 6. Experiment

`python3 -I experiment.py` (reads an ignored JSON object on stdin, prints one JSON object on
stdout): part A evaluates the bundled production models in-process and recomputes the
dependency's own total/success, then the recalibrated cap `2^121.9`, success `0.6259`,
`1.5x`-descent success `0.4409`, ledger `2^123.3595`, `x1.5`-sieve ledger `2^123.6477` and
meter `2^123.7939`; part B is the independent integer-discriminant and construction check.
Output `all_checks_pass: true`. Expect ~10-30s (the model evaluation loads the pool and the
descent plan).

## 7. Heuristics and attribution

The heuristics are the bundled analysis's H1-H5 (its proof.md section 9), unchanged; this
submission adds none. The STNFS construction, polynomial selection, factor base, sieve,
filtering, linear algebra, descent model (`E[D] = 2^120.466`), kernels, storage, failure
terms and all ledger rows are the work of G. Botrel in `stnfs-aslice-v25p`, whose
model-evaluation package is bundled under `dependency-gbotrel-aslice-v25p/` (the four
non-executed C/H kernel sources omitted to fit the file-count limit; no bundled code reads
them and machine code is not required by the rules). This submission contributes only the descent-cap
recalibration of sections 2-4 and the independent construction verification of section 5. It
asserts no comparison to any other submission's score or rank.
