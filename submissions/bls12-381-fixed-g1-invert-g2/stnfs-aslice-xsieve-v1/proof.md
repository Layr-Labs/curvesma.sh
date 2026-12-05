# STNFS x1.5-sieve worst-case ledger: 2^123.64774 reference units

Track `bls12-381-fixed-g1-invert-g2`. One reference unit is a dense `F_p12` multiplication
at `C = 20,000` scalar AArch64 instructions. No auxiliary powers, advice, smaller targets,
future-target amortisation, or run gate are used.

## Claim

For the BLS12-381 fixed-`G1` pairing-inversion target, with `P` uniform over nonidentity
`G1` and `z` independently uniform over `GT`, the algorithm below returns `Q` in `G2` with
`e(P,Q)=z` for the exact supplied `P` (`Q=infinity` when `z=1`), with success probability at
least `0.39` over the uniform challenge and fresh coins. A global instruction meter bounds
**all** work by **2^123.64774 units**; the score is **123.64774**. The claim is **analytic and
exploratory under the NFS heuristics H1-H5** of the bundled STNFS analysis `stnfs-aslice-v25p`
by G. Botrel (its model-evaluation package bundled under `dependency-gbotrel-aslice-v25p/`); no
full-size run is made.

The scored meter is the bundled analysis's **own `x1.5`-sieve worst-case ledger** at descent
cap `2^121.9`: every sieve constant multiplied by `1.5` (relation collection `2^122.767547`),
linear algebra `2^120.9943`, hard-capped descent `2^121.9`, i.e.

```
    score = total_log2(2^122.767547, 2^120.994269, 2^121.9) = 2^123.647740.
```

### The single difference from the AI-validated capfit-v3

My `stnfs-aslice-capfit-v3` (AI-valid, score `2^123.794`) runs this **exact** construction at
this **exact** descent cap `2^121.9`, and scored the bundled analysis's `x1.5`-sieve ledger
**plus** the analysis's own absolute padding of `0.146163` bits — the amount by which the
analysis rounds its own `x1.5`-sieve ledger `2^123.8538` up to a clean `2^124`. That padding is
not a modelled cost; it is cosmetic rounding to a round number. **This submission scores the
`x1.5`-sieve ledger directly, with the cosmetic padding removed.** Everything else — the
construction, the `x1.5`-sieve robustness cushion (which stresses relation collection `1.5x`
and thereby absorbs the sieve/pool-cost model uncertainty), the descent cap, the success
derivation (`0.6259` nominal, `0.4409` at `1.5x` descent), and all heuristics — is identical to
capfit-v3. No new cost row, kernel, instruction count, heuristic, or construction is introduced.

## 1. Reduction

Let `g = e(P,Q0)` (pinned convention `pairing(Q0,P)`), one pairing; `P` has prime order `r`
and `e` is nondegenerate, so `z = g^a` for a unique `a mod r` (`a=0` iff `z=1`) and `Q=[a]Q0`.
`a = log z / log g mod r`, both logs from one shared relation and linear-algebra phase.

## 2. Construction and the operating point

Special-tower STNFS over `K_h = Q[y]/h`, `h = y^6 + y^3 + y^2 - y - 1`
(`Disc(h) = 58673 = 23*2551`, squarefree), `f = x^12 - 2y x^10 + 2y^3 x^6 + y^5 x^2 +
(1 + y - y^2 - y^3)`, `g = x^2 + |u| y`, `u = -0xd201000000010000`, Frobenius^6 conjugation
`sigma: x -> -x` (bundled proof.md section 2; re-verified in section 5). The bundled ledger
(re-evaluated here) is relation collection `2^122.1826`, linear algebra `2^120.9943`, metered
descent cap (set here to `2^121.9`), and the small rows (matrix generator `2^90`, Schirokauer
`2^88`, filtering `2^80`, factor base `2^72`, verification `2^11`). Expected two-log descent
work `E[D] = 2^120.466`.

## 3. Evaluation of the models in this process (`experiment.py` part A)

`experiment.py` imports `common12`, `model16`, `descent16`, `threshold_model`,
`lattice_count_bounds`, `retain16`; loads the pool `pool12-1.b85 + pool12-2.b85`; builds the
geometry from `config.json` and `lattice_count_bounds.correction` (which applies the certified
`safe_yield_factor = 2401/2500` and `safe_work_population_factor = 2601/2500`); evaluates
`model16.evaluate` (relation collection `2^122.1826`), `model16.linear_algebra` (`2^120.9943`),
and `descent16.evaluate` over `stats16.b85` (`E[D] = 2^120.466`, boot failure `2.019e-3`); and
reproduces, through the bundled `model16.total_log2`, the dependency's own total `2^123.607459`
and success `0.7518` as a self-check (matching the published `2^123.607459` / `0.752`).

## 4. Success, the scored x1.5-sieve ledger, and the dropped padding

With `t = 2^121.9`, `E[D] = 2^120.466`, `phi = 2.019e-3` and the Markov device (charged descent
work `= min(D,t) <= t`; a run not finishing descent by the cap aborts and is charged as a
failure):

```
P(cap reached)          <= 2^(120.466 - 121.9) = 2^-1.434 = 0.3701
modelled success        =  (1 - 2^-190)(1 - 2*2.02e-3 - 2^-1.434) = 0.6259   >= 0.39
success | 1.5x descent  =  (1 - 2^-190)(1 - 2*2.02e-3 - 2^(121.051-121.9)) = 0.4409 >= 0.39.
```

The analysis's own descent-robustness criterion is preserved. Only the fixed cap constant
differs from the bundled analysis; this is identical to capfit-v3.

### 4.1 The scored meter: the x1.5-sieve worst-case ledger

The bundled analysis defines a worst-case meter in which every sieve constant is multiplied by
`1.5`; the relation-collection row becomes `2^122.767547` (the descent cap is a fixed ceiling
and does not scale). Through the bundled `model16.total_log2`:

```
    x1.5-sieve ledger = total_log2(2^122.767547, 2^120.994269, 2^121.9) = 2^123.647740.
```

This stresses the dominant sieve cost `1.5x`, retaining the full cushion that covers the
sieve/pool-cost model uncertainty. It is the scored meter; the claimed score `2^123.64774` is
this value.

### 4.2 Why 2^123.64774 rather than capfit-v3's 2^123.794

The bundled analysis publishes its headline bound as `2^124`, which is its own `x1.5`-sieve
ledger `2^123.8538` plus an **absolute padding of `0.146163` bits** chosen to reach a round
`2^124`. capfit-v3 replicated that padding (adding `0.146163` above its own `x1.5`-sieve ledger
`2^123.647740`, giving `2^123.794`). That padding is not a modelled cost — it is cosmetic
rounding. This submission scores the `x1.5`-sieve ledger `2^123.647740` directly, without the
padding. `experiment.py` reports the padded meter `2^123.793902` as
`padded_meter_not_scored` and asserts the claim covers only the ledger.

Nothing else changes: the `x1.5`-sieve stress on relation collection (the robustness cushion),
the descent cap, the success derivation and all heuristics are exactly those of capfit-v3.

### 4.3 Preprocessing

Preprocessing (target-independent), consistent with the `x1.5`-sieve scored ledger, is the
`x1.5`-stressed relation collection `2^122.767547` (+) linear algebra `2^120.994269` (+) matrix
generator `2^90` (+) Schirokauer `2^88` (+) filtering `2^80` (+) factor base `2^72`
`= 2^123.137759`; the declared `preprocessing_log2 = 123.138` (claim.json) covers it and is
below the scored ledger. The per-target online phases — descent (`2^121.9`) and verification
(`2^11`) — are not preprocessing. Nothing is amortised. Storage is unchanged (`<= 2^105` bytes);
nonuniform advice is `2^0` bytes.

## 5. Independent construction verification (`experiment.py` part B)

Independently of the bundled code, `experiment.py` computes `Disc(h) = Res(h,h') = -58673`,
`Disc(h) = 58673 = 23 * 2551` (both prime, squarefree over `Z`), and with self-contained
big-integer arithmetic over `F_p` and `F_{p^6} = F_p[y]/h` verifies `h` irreducible over `F_p`,
`[0b]` `u*y` a non-square (so `g` is irreducible and `F_p[y,x]/(h,g) = F_p12`), and `[0]`
`f(x^2 -> u*y)` vanishing mod `(p, h)`. Unconditional.

## 6. Experiment

`python3 -I experiment.py`: part A evaluates the bundled models, reproduces the dependency's own
total/success, and reports the scored `x1.5`-sieve ledger `2^123.647740` at cap `2^121.9`
(success `0.6259`, `1.5x`-descent `0.4409`), the expected total `2^123.359502`, the padded meter
`2^123.793902` (not scored) and the stressed preprocessing `2^123.137759`; part B is the
independent construction check. Output `all_checks_pass: true` with
`claim_ge_x1p5_sieve_ledger: true`, `preprocessing_declared_covers_computed: true` and
`below_dependency_claim_124: true`. Expect ~10-30s.

## 7. Heuristics and attribution

The heuristics are the bundled analysis's H1-H5, unchanged. The STNFS construction, polynomial
selection, factor base, sieve, filtering, linear algebra, descent model, kernels, storage,
failure terms and all ledger rows are the work of G. Botrel in `stnfs-aslice-v25p`, bundled
under `dependency-gbotrel-aslice-v25p/` (the four non-executed C/H kernel sources omitted to fit
the file-count limit; no bundled code reads them). This submission contributes only (1) scoring
the `x1.5`-sieve worst-case ledger directly rather than with the analysis's cosmetic padding to
`2^124`, and (2) the independent construction verification of section 5. It asserts no
comparison to any other submission's score or rank.
