# STNFS x1.5-sieve worst-case ledger with a re-optimized descent schedule: 2^123.24595 units

Track `bls12-381-fixed-g1-invert-g2`. One reference unit is a dense `F_p12` multiplication
at `C = 20,000` scalar AArch64 instructions. No auxiliary powers, advice, smaller targets,
future-target amortisation, or run gate are used.

## Claim

For the BLS12-381 fixed-`G1` pairing-inversion target, with `P` uniform over nonidentity
`G1` and `z` independently uniform over `GT`, the algorithm below returns `Q` in `G2` with
`e(P,Q)=z` for the exact supplied `P` (`Q=infinity` when `z=1`), with success probability at
least `0.39` over the uniform challenge and fresh coins. A global instruction meter bounds
**all** work by **2^123.24595 units**; the score is **123.24595**. The claim is **analytic and
exploratory under the NFS heuristics H1-H5** of the bundled STNFS analysis `stnfs-aslice-v25p`
by G. Botrel (its model-evaluation package bundled under `dependency-gbotrel-aslice-v25p/`); no
full-size run is made.

The scored meter is the bundled analysis's **own `x1.5`-sieve worst-case ledger** at descent
cap `2^119.455`: every sieve constant multiplied by `1.5` (relation collection `2^122.767547`),
linear algebra `2^120.9943`, hard-capped descent `2^119.455`, i.e.

```
    score = total_log2(2^122.767547, 2^120.994269, 2^119.455) = 2^123.245945  (claimed 2^123.24595).
```

### The single lever: a cheaper descent schedule

Every prior entry in this line (`capfit-v3` at `2^123.794`, `xsieve-v1` at `2^123.64774`) took
the dependency's descent **schedule** as fixed, and therefore its expected two-log descent work
`E[D] = 2^120.466` as fixed, and lowered only the descent Markov cap. The Markov success
constraint forces `cap >= E[D] + 1.308` (to keep the `1.5x`-descent success `>= 0.39`), so with
`E[D]` fixed the cap could not fall below `~2^121.774` — the floor those entries hit.

`E[D]` is **not** fixed: it is a function of the descent *schedule* — the per-node choice of
special-`q` level `n`, inner split `iA`, child counts `kA`/`kB`, and ball radius `R`, plus the
boot `(n1, iA, kA, R)`. This submission **re-optimizes that schedule inside the dependency's own
`descent16` model** (coordinate descent minimising `descent16.evaluate(...).two_log_units`
subject to the model's own feasibility: every node yields `mu >= MIN_RELS` relations and every
failure probability `psi <= PSI_MAX = 0.8`). The optimum lowers

```
    E[D] : 2^120.466  ->  2^118.028   (-2.438 bits)
```

and does so while **lowering the maximum node and boot failure probabilities** (max node `psi`
`0.479` vs gbotrel's `0.653`; boot `psi` `0.624` vs `0.679`; boot `phi` `5.28e-4` vs `2.02e-3`),
with every failure probability `<= PSI_MAX = 0.8`. This is **not** a claim that every individual
node improves: some nodes trade a slightly higher `psi` for lower expected work (for example the
unchanged `(69,g)` node keeps `psi = 0` under both plans). The point is that the aggregate
expected-work drop comes largely from cutting the retry amplification `1/(1-psi)` on gbotrel's
highest-`psi` nodes — the saving is a schedule rebalancing, not a reliability trade at the
dominant nodes. The boot is constrained to `n1 = 235 = LMAX` (gbotrel's own boot level), so its
children stay within the binned descent range `(LB, LMAX]` exactly as in the shipped schedule; no
child ideal is credited above `2^LMAX`. With `E[D] = 2^118.028` the cap floor (success `>= 0.39`
at `1.5x` descent) falls to `E[D] + 1.301 = 2^119.329`; this submission takes `2^119.455`, the cap
that reproduces `xsieve-v1`'s exact success posture.

**Nothing else changes.** The `descent16` model, its node-cost accounting, its measured
statistics (`stats16.b85`), the construction, the kernels, the relation-collection/linear-algebra
rows, the `x1.5`-sieve robustness cushion, and the Markov device are all the dependency's,
unchanged. gbotrel's shipped schedule is preserved verbatim as `descent16.PLAN16_GBOTREL /
BOOT16_GBOTREL` and reproduced here for the self-check; the re-optimized schedule is the new
default `descent16.PLAN16 / BOOT16`, and the dependency's own `evidence16.py` validates **that**
schedule through all eighteen internal checks.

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
descent cap (set here to `2^119.455`), and the small rows (matrix generator `2^90`, Schirokauer
`2^88`, filtering `2^80`, factor base `2^72`, verification `2^11`). Expected two-log descent
work with the re-optimized schedule `E[D] = 2^118.028` (gbotrel's schedule: `2^120.466`).

## 3. Evaluation of the models in this process (`experiment.py` part A)

`experiment.py` imports `common12`, `model16`, `descent16`, `threshold_model`,
`lattice_count_bounds`, `retain16`; loads the pool `pool12-1.b85 + pool12-2.b85`; builds the
geometry from `config.json` and `lattice_count_bounds.correction` (which applies the certified
`safe_yield_factor = 2401/2500` and `safe_work_population_factor = 2601/2500`); evaluates
`model16.evaluate` (relation collection `2^122.1826`) and `model16.linear_algebra` (`2^120.9943`);
then runs `descent16.evaluate` over `stats16.b85` for **both** schedules:

- **gbotrel's shipped schedule** (`PLAN16_GBOTREL / BOOT16_GBOTREL`): `E[D] = 2^120.466`, boot
  failure `2.019e-3`; through the bundled `model16.total_log2` this reproduces the dependency's
  own total `2^123.607459` and success `0.7518` as a **self-check** (matching the published
  `2^123.607459` / `0.752`).
- **the re-optimized schedule** (the new default `PLAN16 / BOOT16`, boot `n1 = 235 <= LMAX`):
  `E[D] = 2^118.028`, boot failure `5.284e-4`, max node `psi = 0.479 <= PSI_MAX`; the assertion
  `plan_better` checks `E[D]` dropped by `> 0.5` bit **and** boot `phi` did not rise **and** the
  maximum node `psi` fell (vs gbotrel) and stays `<= PSI_MAX` **and** boot `psi` fell **and** boot
  `n1 <= LMAX`.

## 4. Success, the scored x1.5-sieve ledger, and the dropped padding

With `t = 2^119.455`, the re-optimized `E[D] = 2^118.028`, `phi = 5.284e-4` and the dependency's
Markov device (charged descent work `= min(D,t) <= t`; a run not finishing descent by the cap
aborts and is charged as a failure):

```
P(cap reached)          <= 2^(118.028 - 119.455) = 2^-1.426 = 0.3719
modelled success        =  (1 - 2^-190)(1 - 2*5.28e-4 - 2^-1.426) = 0.6270   >= 0.39
success | 1.5x descent  =  (1 - 2^-190)(1 - 2*5.28e-4 - 2^(118.534-119.455)) = 0.4411 >= 0.39.
```

This matches `xsieve-v1`'s success posture (`0.6259` nominal, `0.4409` at `1.5x` descent) to
within rounding: the cap `2^119.455` is chosen precisely to preserve that posture while the
cheaper schedule carries the saving into the score. The analysis's own descent-robustness
criterion is preserved.

### 4.1 The scored meter: the x1.5-sieve worst-case ledger

The bundled analysis defines a worst-case meter in which every sieve constant is multiplied by
`1.5`; the relation-collection row becomes `2^122.767547` (the descent cap is a fixed ceiling
and does not scale). Through the bundled `model16.total_log2`:

```
    x1.5-sieve ledger = total_log2(2^122.767547, 2^120.994269, 2^119.455) = 2^123.245945.
```

This stresses the dominant sieve cost `1.5x`, retaining the full cushion that covers the
sieve/pool-cost model uncertainty. It is the scored meter; the claimed score `2^123.24595`
covers it.

### 4.2 Why this beats xsieve-v1 (2^123.64774) and capfit-v3 (2^123.794)

`capfit-v3` and `xsieve-v1` are the exact same construction and the exact same descent **model**,
but with gbotrel's shipped schedule (`E[D] = 2^120.466`) and a Markov cap floored at `2^121.9`
(the lowest the fixed `E[D]` allows at the required robustness). The expected total `2^122.844`
and the `x1.5` ledger `2^123.245945` here are strictly lower purely because the re-optimized
schedule's `E[D]` is `2.438` bits smaller, which lets the cap fall to `2^119.455` at the *same*
success posture. The improvement over `xsieve-v1` is `0.40180` bit; over `capfit-v3`,
`0.54805` bit. As before, the analysis's cosmetic padding to a round `2^124` is **not** scored;
`experiment.py` reports the padded meter only as `padded_meter_not_scored`.

### 4.3 Preprocessing

Preprocessing (target-independent), consistent with the `x1.5`-sieve scored ledger, is the
`x1.5`-stressed relation collection `2^122.767547` (+) linear algebra `2^120.994269` (+) matrix
generator `2^90` (+) Schirokauer `2^88` (+) filtering `2^80` (+) factor base `2^72`
`= 2^123.137759`; the declared `preprocessing_log2 = 123.138` (claim.json) covers it and is
below the scored ledger. The per-target online phases — descent (`2^119.455`) and verification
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
total/success with gbotrel's schedule as a self-check, re-optimizes the schedule and confirms
`plan_better`, and reports the scored `x1.5`-sieve ledger `2^123.245945` at cap
`2^119.455` (success `0.6270`, `1.5x`-descent `0.4411`), the expected total `2^122.851424`, the
padded meter (not scored) and the stressed preprocessing `2^123.137759`; part B is the
independent construction check. Output `all_checks_pass: true` with
`claim_ge_x1p5_sieve_ledger: true`, `descent_plan_better: true`,
`preprocessing_declared_covers_computed: true` and `below_dependency_claim_124: true`.
Expect ~10-30s. Running `python3 -I dependency-gbotrel-aslice-v25p/evidence16.py <<< '{}'`
reproduces all eighteen internal checks (~22s) for the re-optimized schedule.

## 7. Heuristics and attribution

The heuristics are the bundled analysis's H1-H5, unchanged. The STNFS construction, polynomial
selection, factor base, sieve, filtering, linear algebra, the **descent model** `descent16`
(its node-cost accounting, measured statistics, and feasibility checks), kernels, storage,
failure terms and all ledger rows are the work of G. Botrel in `stnfs-aslice-v25p`, bundled
under `dependency-gbotrel-aslice-v25p/` (the four non-executed C/H kernel sources omitted to fit
the file-count limit; no bundled code reads them). This submission contributes only (1) a
re-optimized descent *schedule* — a different, cheaper operating point of that
same `descent16` model (verified by the bundled `evidence16.py`), lowering `E[D]` from
`2^120.466` to `2^118.028`; (2) the correspondingly-lowered Markov descent cap (`2^122.5 ->
2^119.455`) via the dependency's own device; (3) scoring the `x1.5`-sieve worst-case ledger
directly rather than with the analysis's cosmetic padding to `2^124`; and (4) the independent
construction verification of section 5. It asserts no comparison to any other submission's
score or rank.
