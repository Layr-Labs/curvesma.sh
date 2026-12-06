# r4 evidence: decreasing-descent (PLAN16-rule) cohort and geometric H3 gate law

Workstream note for the r4 plain-track package
(`submissions/bls12-381-g1-ecdlp-plain/stnfs-q15-w3b-bit57-wsb64-plain-r4`),
2026-12-05/06 UTC. Everything here is standalone stdlib Python; no package
code is imported. Seeds were declared before the runs; all executed
configurations are reported, including negatives.

## Why r4 replaced the r3 ladder

The r3 `z15_prod_ladder.b85` cohorts scanned `q < 8191` while admitting
A/B factors up to `2^24`/`2^48`, which are not smaller than `q`, and used
short signed-coordinate combinations rather than the production Gram
ellipsoid. That was the reviewer's H5 objection, and its verifier was also
the 77 s / ~344 MiB exit-137 component of the hosted diagnostics part.
r4 withdraws it and ships a decreasing-rule cohort at `q ~ 2^29`.

## Cohort (`scripts/dq_cohort.py`, `dq_analyze.py`, `poisson_stats.py`)

- tower `u = -5` (`p = 7207`, `r = 601`), exact production polynomial pair
  `deg-(72, 24)`;
- `q in [2^29, 2^30)`, law `[lb, nA, n, kA, kB] = [18, 24, 28, 3, 1]`,
  so `nA, n < b0 = 29` and every child prime is `< 2^28 < q`;
- candidate generation reproduces the package listing: `_sq_hnf` lattice,
  exact `Q_CM` LLL, `E_16(R_gram)`, `C_30` sector, `F_Vor(a,b)` over the
  10 shipped units; exact certified gate; independent per-slot yield is
  `ss_lower2_tau` over the `O_H`-coprime survivors (`ds_model.py`, a
  transcription of the package functions);
- cohorts: `C_R = 2^13` (seed 20261221, 1500 primes, 2037 slots, 3022.3 s)
  and `C_R = 2^16` (seed 20261231, 300 primes, 426 slots, 3768.0 s).

| side | slots | S | M | S/M | 95% CI | P(X<=S) | empty-slot `lambda_lb` / model |
|---|---:|---:|---:|---:|---|---:|---:|
| f | 1195 | 49 | 48.5968 | 1.0083 | [0.7459, 1.3330] | 0.561 | 0.0310/0.0407 = 0.762 |
| g | 1268 | 1 | 5.2160 | 0.1917 | [0.0049, 1.0682] | 0.034 | 4.0e-5/0.0041 = 0.010 |
| pooled | 2463 | 50 | 53.8128 | 0.9291 | [0.6896, 1.2250] | 0.332 | 0.01525/0.02185 = 0.698 |

Negatives / limits: the g side is a `2σ`-level deficit (not explained
away); the cohorts do not reach `mu_min = 1100.54` (measured means 0.021 /
0.027 per slot; about `5e4` times the `2^13` cell count would be needed,
`C_R` of order `2^29`); the absolute rarity `u ~ 8` is below the production
`[9.39, 19.63]`, so the model is validated where it is measurable, not at
production rarity.

The live anchor is one `2^9` slot (`q = 942028921`, 181 survivors, 1 usable
relation, `mu = 0.0650887`), re-scanned cell for cell by the in-package
verifier. The `C_30` boundary convention includes cells within `1e-12`
relative of the edge because a libm one-ulp difference between arm64 and
amd64 moved one boundary cell; the anchor was regenerated under that
convention and the container replay matches exactly.

## Geometric H3 gate law (`scripts/ge_cohort.py`, package `filtsim_z12.py`)

One population (`U = 1024` columns, 2400 rows, 75 lattices of 32 rows)
with explicit 2-adic classes, four gates on the same rows: (A) row proxy
with clamped budgets; (B) proxy with impossible rows rejected; (C) the
production per-row geometric threshold from `B_{g,odd,max}(b,c)`; (D) the
production per-column threshold (each lattice shares the threshold of its
largest g-norm). Measured: the clamp keeps 368 of 621 impossible rows
(25.9%); clamp-vs-reject keep effect 0.1533; geometric-row vs proxy keep
difference 0.0057 (95% CI [-0.0275, +0.0161]) with identical 2-core count
830; per-column threshold 0.0246 below per-row with 2.5% fewer 2-core
columns; `T - proxy` spans -6..+1 and `T_column - T_row` spans 0..+19.

Residual: the population is still structural (independent entries,
Gaussian scores, grouped-lattice column proxy), not a calibrated joint
relation law.

## Files

- `data/r4-ge/dqA_c13_q2e29.json`, `dqB_c16_q2e29.json`: full cohort
  records (per-slot counts, digests, usable relations and certificates).
- `data/r4-ge/dq_live_c9.json`: the live anchor record.
- `data/r4-ge/DQ-A_ANALYSIS.{md,json}`: regenerated analysis with exact
  Poisson/Garwood intervals and the distribution-free empty-slot bound.
- `data/r4-ge/ge_L2_c16_stdband.json`, `ge_EF_c16_stdband.json`,
  `dd_ef_c13_q3061_65536.json`: Gram-ellipsoid scans used to choose the
  miniature law and to check the cell counts.
- `scripts/`: drivers and the corrected Poisson/binomial statistics.
- `logs/r4-ge/`: run logs.

## Reproduction

```sh
cd scripts
python3 -B dq_cohort.py --cells 13 --law 18,24,28,3,1 --qlo 536870912 --qhi 1073741824 \
    --n-primes 1500 --seed 20261221 --out ../data/r4-ge/dqA_c13_q2e29.json
python3 -B dq_cohort.py --cells 16 --law 18,24,28,3,1 --qlo 536870912 --qhi 1073741824 \
    --n-primes 300 --seed 20261231 --out ../data/r4-ge/dqB_c16_q2e29.json
python3 -B make_live_anchor.py ../data/r4-ge/dqA_c13_q2e29.json /tmp/live.json 9
python3 -B dq_analyze.py ../data/r4-ge/DQ-A_ANALYSIS.md ../data/r4-ge/DQ-A_ANALYSIS.json \
    ../data/r4-ge/dqA_c13_q2e29.json ../data/r4-ge/dqB_c16_q2e29.json
python3 -B poisson_stats.py   # self-test in the module docstring; import runs it
```
