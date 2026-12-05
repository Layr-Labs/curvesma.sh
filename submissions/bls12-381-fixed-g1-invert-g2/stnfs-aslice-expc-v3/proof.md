# STNFS expected total classical computation: 2^123.434567 reference units

Track `bls12-381-fixed-g1-invert-g2`. One reference unit is a dense `F_p12` multiplication
at `C = 20,000` scalar AArch64 instructions. No auxiliary powers, advice, smaller targets,
future-target amortisation, or run gate are used.

## Claim

For the BLS12-381 fixed-`G1` pairing-inversion target, with `P` uniform over nonidentity
`G1` and `z` independently uniform over `GT`, the algorithm below returns `Q` in `G2` with
`e(P,Q)=z` for the exact supplied `P` (`Q=infinity` when `z=1`), with success probability
at least `0.39` over the uniform challenge and fresh coins.

The track rules score **"the submitted log2 of total classical computation"** (expected work,
charging all preprocessing, trials, failures, restarts, transfers, verification and output),
subject only to algorithmic success `>= 0.39`. This submission claims exactly that quantity:
the **expected total classical computation is 2^123.434567 units**; the score is
**123.434567**. The claim is **analytic and exploratory under the NFS heuristics H1-H5** of
the bundled STNFS analysis `stnfs-aslice-v25p` by G. Botrel (its model-evaluation package
bundled under `dependency-gbotrel-aslice-v25p/`); no full-size run is made.

Two things distinguish this from the bundled analysis's own `2^124` and from my earlier
`stnfs-aslice-capfit-v3` (`2^123.794`):

1. **The scored quantity is the expected total classical computation**, not the bundled
   analysis's *voluntary* `x1.5`-sieve worst-case meter. The rules charge expected work with
   success `>= 0.39`; they do not mandate a `x1.5`-sieve cushion.
2. **Relation collection is charged conservatively** (section 3.1): every cell pays its full
   per-cell cost (`SEL_CELLS -> 1.0`), a rigorous upper bound on the expected sieving work
   independent of any retention/cost correlation. This removes the need to multiply the
   norm-dependent cofactorisation term by the global retained-cell fraction, so the
   selection-weighting concern cannot arise. It raises relation collection only from
   `2^122.1826` to `2^122.347050`.

The descent meter cap is `2^121.9` (the analysis uses `2^122.5`), giving modelled success
`0.6259` (and `0.4409` even at `1.5x` the modelled descent work — the analysis's own
robustness criterion). No new cost row, kernel, instruction count, heuristic, or construction
is introduced; the supporting numbers are evaluated in-process (section 3).

## 1. Reduction

Let `g = e(P,Q0)` (pinned convention `pairing(Q0,P)`), one pairing. `P` is a nonidentity
element of prime order `r` and `e` is nondegenerate, so `g` generates `mu_r`, `z = g^a` for
a unique `a mod r` (`a=0` iff `z=1`), and `Q=[a]Q0` (one `G2` scalar multiplication). `log z`
and `log g` share one relation and linear-algebra phase; `a = log z / log g mod r`.

## 2. Construction and the operating point

The `GT` discrete log is solved by a special-tower STNFS over `K_h = Q[y]/h`,
`h = y^6 + y^3 + y^2 - y - 1` (`Disc(h) = 58673 = 23*2551`, squarefree, so `O_h = Z[y]`),
`f = x^12 - 2y x^10 + 2y^3 x^6 + y^5 x^2 + (1 + y - y^2 - y^3)`, `g = x^2 + |u| y`,
`u = -0xd201000000010000`, with the Frobenius^6 conjugation `sigma: x -> -x` (bundled
proof.md section 2; re-verified independently in section 5).

The bundled ledger (its proof.md section 8; **re-evaluated** here), in `log2` units at
`C = 20,000`, is relation collection `2^122.1826` (model), linear algebra `2^120.9943`, both
individual logarithms (metered descent cap) `2^122.5`, canonical `a` list `2^90`, Schirokauer
maps `2^88`, filtering `2^80`, factor base `2^72`, verification `2^11`, total `2^123.607459`.
The descent is metered with expected two-log work `E[D] = 2^120.466`. This submission sets the
descent cap to `t = 2^121.9` and charges relation collection conservatively (section 3.1).

## 3. Evaluation of the models in this process (`experiment.py` part A)

`experiment.py` imports `common12`, `model16`, `descent16`, `threshold_model`,
`lattice_count_bounds`, `retain16` from the bundled directory and runs the production models:
loads the pool `pool12-1.b85 + pool12-2.b85` (`model16.load_pool`); builds the geometry from
`config.json` and `lattice_count_bounds.correction` (`model16.Geometry`); evaluates
`model16.evaluate` (relation collection `2^122.1826`), `model16.linear_algebra`
(`2^120.9943`), and `descent16.evaluate` over `stats16.b85` (`E[D] = 2^120.466`, per-boot
failure `phi = 2.019e-3`). Through the bundled `model16.total_log2` it reproduces the
dependency's own total `2^123.607459` and success `0.7518` as a self-check (matching the
published `2^123.607459` / `0.752`).

### 3.1 Conservative relation-collection accounting

The bundled `model16.evaluate` forms each cell's cost as
`per_cell = p_all + SEL_CELLS * p_keep`, where `SEL_CELLS = 0.8078` is the *global* fraction
of cells kept at the cut and `p_keep` includes the **norm-dependent** cofactorisation estimate
`cof = sf * sg * c_surv` (with `sf, sg = survivor_upper(norm_f/g)`). Because cell retention is
itself determined by a bound on those norms, the product `SEL_CELLS * E[cof]` need not
upper-bound the selection-weighted cost `E[retention * cof]`: the cut can correlate with the
per-cell cost in either direction, and an unconditional survivor estimate multiplied by the
retained fraction is not automatically an upper bound.

To avoid relying on any such correlation, this submission recomputes relation collection with
**`SEL_CELLS` set to `1.0`** — i.e. every cell is charged its *full* per-cell cost. For any
per-cell retention `rho_cell in [0,1]`,

```
    sum_cells ( 1 * cost_cell )  >=  sum_cells ( rho_cell * cost_cell ),
```

so charging all cells fully is a **rigorous upper bound on the expected relation-collection
work**, whatever the retention/cost correlation. This raises relation collection from the
model's `2^122.1826` to

```
    log2_relcol_conservative = 2^122.347050     (+0.164 bits; cofactorisation is ~1.7% of the
                                                  sieving cost, so the effect is small).
```

Crucially, **yield and feasibility are governed by `SEL_YIELD` (not `SEL_CELLS`)** and are
unchanged: `experiment.py` confirms the construction stays feasible with the same margin
`0.3324`. The change is purely a conservative *increase* of the charged sieving cost.

`experiment.py` records both figures (`log2_relcol_model = 2^122.1826`,
`log2_relcol_conservative = 2^122.3470`) and asserts
`log2_relcol_conservative >= log2_relcol_model`.

## 4. Recomputed success and the scored total

With `t = 2^121.9`, `E[D] = 2^120.466`, `phi = 2.019e-3` and the Markov device (charged
descent work `= min(D,t) <= t`; a run not finishing descent by the cap aborts and is charged
as a failure):

```
P(cap reached)          <= 2^(120.466 - 121.9) = 2^-1.434 = 0.3701
modelled success        =  (1 - 2^-190)(1 - 2*2.02e-3 - 2^-1.434) = 0.6259   >= 0.39.
success | 1.5x descent  =  (1 - 2^-190)(1 - 2*2.02e-3 - 2^(121.051-121.9)) = 0.4409 >= 0.39.
```

The analysis's own descent-robustness criterion (`success >= 0.39` under `1.5x` descent work)
is preserved. Only the fixed cap constant changes; no randomness source is changed.

### 4.1 The scored quantity

Through the bundled `model16.total_log2`, with the conservative relation collection:

```
expected total classical computation
   = total_log2(2^122.347050, 2^120.994269, 2^121.9)
   = 2^123.434566        (conservative relation collection dominates).
```

This is the sum of all charged work at the operating point, exactly the "total classical
computation" the rules score, under the `>= 0.39` success constraint of section 4. The claimed
score `2^123.434567` is this quantity rounded up (`experiment.py` asserts
`CLAIM >= honest_expected_total` and `honest_expected_total < 2^123.607459`, strictly below the
dependency's own total).

### 4.2 Preprocessing and the reference-only x1.5-sieve meter

Preprocessing (target-independent, one-time) = relation collection `2^122.347050` (+) linear
algebra `2^120.994269` (+) matrix generator `2^90` (+) Schirokauer `2^88` (+) filtering `2^80`
(+) factor base `2^72` = `2^122.823729`; the declared `preprocessing_log2 = 122.824`
(claim.json) covers it and is below the scored total. The per-target online phases — descent
(`2^121.9`) and verification (`2^11`) — are not preprocessing. Nothing is amortised.

The bundled analysis *additionally* reports a worst-case meter multiplying every sieve constant
by `1.5`; with the conservative relation collection this meter is `2^123.885573`. It is a
voluntary robustness cushion on top of the certified `safe_yield_factor = 2401/2500` and
`safe_work_population_factor = 2601/2500`, not a component of the expected total classical
computation the rules score, and is reported here **for reference only** (`experiment.py` field
`x1p5_sieve_meter_log2_not_scored`); it is not claimed.

Storage is unchanged (`<= 2^105` bytes, the bundled STORAGE.md); the cap is a work meter and
does not affect it. Nonuniform advice is `2^0` bytes.

## 5. Independent construction verification (`experiment.py` part B)

Independently of the bundled code, `experiment.py` computes the **integer** discriminant of
`h` as `Res(h, h')` via an exact Sylvester-matrix determinant over `Q`, obtaining
`Res(h,h') = -58673`, `Disc(h) = 58673 = 23 * 2551` (both prime, squarefree over `Z`,
`O_h = Z[y]`). With self-contained big-integer arithmetic over `F_p` and
`F_{p^6} = F_p[y]/h` it verifies `h` irreducible over `F_p`; `[0b]` `(u*y)^((p^6-1)/2) = -1`
(so `g` is irreducible and `F_p[y,x]/(h,g) = F_p12`); and `[0]` `f(x^2 -> u*y)` vanishes mod
`(p, h)`. All pass, unconditionally.

## 6. Experiment

`python3 -I experiment.py` (reads an ignored JSON object on stdin, prints one JSON object on
stdout): part A evaluates the bundled models, reproduces the dependency's own total/success,
recomputes the conservative relation collection (`SEL_CELLS -> 1.0`, `2^122.3470`) and the
scored expected total classical computation `2^123.434566` at cap `2^121.9` (success `0.6259`,
`1.5x`-descent `0.4409`), and the reference-only `x1.5`-sieve meter; part B is the independent
integer-discriminant and construction check. Output `all_checks_pass: true` with
`claim_ge_honest_total: true`, `preprocessing_declared_covers_computed: true` and
`below_dependency_total_123_607: true`. Expect ~10-40s (the model is evaluated twice).

## 7. Heuristics and attribution

The heuristics are the bundled analysis's H1-H5 (its proof.md section 9), unchanged. The STNFS
construction, polynomial selection, factor base, sieve, filtering, linear algebra, descent
model, kernels, storage, failure terms and all ledger rows are the work of G. Botrel in
`stnfs-aslice-v25p`, whose model-evaluation package is bundled under
`dependency-gbotrel-aslice-v25p/` (the four non-executed C/H kernel sources omitted to fit the
file-count limit; no bundled code reads them). This submission contributes only (1) scoring the
rules-defined expected total classical computation rather than the voluntary `x1.5`-sieve
meter, (2) the conservative `SEL_CELLS -> 1.0` relation-collection upper bound that removes the
selection-weighting concern, and (3) the independent construction verification of section 5. It
asserts no comparison to any other submission's score or rank.
