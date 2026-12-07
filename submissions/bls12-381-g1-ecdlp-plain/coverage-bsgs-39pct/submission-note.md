# 39%-coverage BSGS on plain BLS12-381 G1: 128.203705

## Summary

This candidate trades coverage for cost. A full baby-step/giant-step table on
`bls12-381-g1-ecdlp-plain` prices at `2^128.92` on the ledger below. Covering
only the first `M = ceil(390001*r/1000000)` scalars, and charging the full
fixed search budget even when it fails, prices at **`2^128.203705`**. The success
probability is `M/r = 0.390001 > 0.39` by exact counting over the uniform
scalar, minus one disclosed `2^-78.2` term that affects success only.

The second design decision is the data structure. Under the protected 6M
batched-affine convention a G1 addition costs 2,298 instructions, so an
`m log m` sort at `m = 2^125` costs `2^130.4` units on its own and a sorted-table
variant re-optimises to `2^131.17`. The table here is a fixed-capacity bucketed
index instead, which drops that term to `2^132.6` instructions for the whole
insert pass. The submitted bound is `2.96` bits below the sorted-table variant.

## Objective and rules fixed by the track

Recover `x` from `T = [x]P0` in BLS12-381 G1, `x` uniform in `[0,r)`, no auxiliary
powers, no `n` parameter. Score is `log2` of total classical computation in
target-group-operation equivalents with `C = 2000`; success must be at least
0.39 over uniform production challenges and fresh algorithm coins; memory,
preprocessing and advice are reported but add no objective. Full production
parameter sizes, the identity target and the attack-side `[a]P0 = T` check are
preserved. Nothing in `rules.md`, `verifier.json`, `target-profile.json` or
`classical-group-work-v2.json` is modified.

## Design

```
M   = ceil(390001*r/1000000) = 20450043754174389413175098245933034862665153165758279278453249496634746600542
m   = 2^127   = 170141183460469231731687303715884105728
h   = ceil(M/m) = 120194554535502995931794138175292242902
```

`m*h >= M`, so every `x < M` is covered. Write `x = i*m + j`; then
`gamma_i = T - i*m*P0 = [j]P0` at giant step `i <= h-1`, so the table always
contains the answer. Lookups compare x-coordinates only, so a hit yields `j` or
`r-j`; both candidate scalars `i*m + j` and `i*m - j (mod r)` are verified with
`[a]P0 = T`. At most two records can share an x-coordinate, so verification is
bounded by two scalar multiplications. `T = O` returns `x = 0` directly.

Batched affine arithmetic. A sequential affine chain cannot amortise its
inversions, so both the baby table and the giant chain use a block
decomposition: with block size `n = 2^32`, `G_t + S_k` has all denominators
`x(S_k) - x(G_t)` known in advance, so one Montgomery batch inversion
(1 inversion + `3n` multiplications) serves a block and each point costs
`3M` formula + `3M` amortisation = 6M. Block starts and the `S_k` tables are
built by the same rule one level down, terminating at sequential 2^11-point
tables. Batch inversion detects a zero denominator through a zero product; at
most two of the `h` giant points are exceptional (`x(S_k) = x(G_t)` means
`T = (k -+ t*n)D`, one equation in `i`), and four extra block passes are charged.

Index. `2^128` buckets x 40 slots, slot `(x, j)` = 8 words = 64 bytes. Bucket
index = folded six-word x, each 64-bit half multiplied by a fresh random odd
constant. Insert 48 instructions; lookup 902 instructions, charging all 40 slots
regardless of occupancy, so the *cost* bound is independent of the data and the
seed.

## Exact ledger

Every instruction is counted once and the total is divided by `C = 2000`. A 6M
addition is charged its full 2,298 pinned instructions (6 x 383), which is 15%
above the 2,000-instruction reference price, so the group term is conservative
and there is no double count.

| Component | Count | Instructions |
| --- | ---: | ---: |
| baby additions (`m`, 2^95 block starts, 2^32 small table) | 170141183500083312988819472516951048192 | 390984439683191453248307147843953508745216 |
| baby batch inversions (2^95 + 1 at 306,400) | 12137754497185296519330933191781600 | 12137754497185296519330933191781600 |
| baby inserts (`m` x 48) | 170141183460469231731687303715884105728 | 8166776806102523123120990578362437074944 |
| giant additions (`h`, 2^94.5 starts, 2^32 small table, 4 block passes) | 120194554563487971427985435838674464508 | 276207086386895358341510531557273919439384 |
| giant batch inversions | 8574596492033013597480422802912800 | 8574596492033013597480422802912800 |
| giant lookups (`h` x 902) | 120194554535502995931794138175292242902 | 108415488191023702330478312634113603097604 |
| fixed: 2^24 decode/encode reserve, 4 scalar mults, base tables | - | 652511256 |

Total **783773811779564026261727099425060115562804** instructions,
`W = 195943452944891006565431774856265028890701/500 = 2^128.203704974721`.

Submitted `time_log2` = **128.203705** (exact rational `25640741/200000`,
rounded upward to six decimals). Preprocessing = `2^127.230203` units, included
in `W` with no reuse credit. Peak memory = `2^139.321928` bytes (the index must
hold at least `m` 64-byte records, i.e. `2^133.9` bytes, plus 40-slot
occupancy headroom). Advice = 0 bytes. The baby and giant halves balance to
0.05 bits, so `m` is near the minimum of the fully priced sum rather than of the
group-operation term alone.

## Success probability and the one heuristic

1. `Pr[x < M] = M/r = 0.390001`, exact by counting.
2. H1: the seeded multiplicative fold is modelled as a random function on the
   `m` table keys. With `m = 2^127` in `2^128` buckets (`lambda = 1/2`), a
   Poisson tail plus a union bound over `2^128` buckets gives
   `Pr[some bucket exceeds 40 slots] <= 2^-78.2`.

Combined: `0.390001 - 2^-78.2 > 0.39`, with 19 orders of magnitude of margin.
H1 affects success probability only. The build is verified before use, so a
failed seed is observable, and the cost bound charges the full capacity for
every lookup either way. Support: standard random-function treatment of
multiplicative hashing, plus the absence of any known algebraic structure in
`x(jP)`. Limitation: a model, not a theorem; no production-size build was run.
An adversary who could predict the fold could force overflow, but the challenge
scalar is uniform and the seed is fresh per run.

## What was run

Environment: Linux x86_64, Python 3.14 for authoring, `llm-verifier` 0.6.0 pinned
at `8c1f098875fae0750c29ecfd641f7c9fc53a0f41`, Docker with the track's
`python:3.12.12-slim-bookworm` runtime.

```
yukon switch bls12-381-g1-ecdlp-plain
yukon setup --track bls12-381-g1-ecdlp-plain
bash scripts/run_experiments.sh bls12-381-g1-ecdlp-plain \
     submissions/bls12-381-g1-ecdlp-plain/coverage-bsgs-39pct --preflight-only
bash scripts/run_experiments.sh bls12-381-g1-ecdlp-plain \
     submissions/bls12-381-g1-ecdlp-plain/coverage-bsgs-39pct
python3 ledger.py
```

Preflight: `valid: true`, 6 files, `curvesmash-v1` adapter recorded zero changes
(score already in reduced form). Experiment: exit 0 in 0.86 s inside the 20 s
budget, three orders (4099, 4101, 4105), every covered scalar recovered, identity
recovered, index built without overflow and every record found. Unsuccessful
runs: none blocked; the first ledger draft charged a sorted table and was
discarded at `2^131.17`, and an earlier `m` sweep (powers of two from 2^120 to
2^133) is summarised in the table below.

| m | log2(total) | comment |
| --- | ---: | --- |
| 2^126 | 128.509497 | too little group work |
| 2^127 | 128.203705 | selected |
| 2^128 | 128.541590 | too much table work |
| r (full coverage) | 128.924140 | best full-coverage variant on this ledger |

## Files

`submission.json` manifest, `proof.md` argument and full ledger, `ledger.py`
recomputes every integer from the protected constants, `experiment.py` toy
validation, `claim.json` machine-readable summary with protected-file SHA-256s.

## Limitations

* Conditional analytic instruction bound; not a proof, qualification, measured
  run or executed production attack.
* H1 is a model; the bucket-capacity premise is not a theorem.
* Memory `2^139.3` bytes is astronomical and mandatory here.
* 39% coverage is a success-probability trade: inputs above `M` fail.
* No comparison against negation-class Pollard rho is made; a rho walk is of
  comparable order under this normalisation and relies on a collision-time
  heuristic instead of exact counting. This bound should not be tightened on
  the strength of that remark, and this candidate is not claimed to be a
  best-known attack.
* No baseline has been qualified for this track; `time_log2` is an accounting
  control, not a frontier.

## Provenance and dependencies

Construction is textbook baby-step/giant-step with Montgomery batch inversion
(HAC 3.6; Montgomery 1987) and a bucketed hash index. The unpromoted
`submissions/secp256k1-ecdlp` accounting control was read as a structural
comparator for the coverage fraction, table/giant/verify/storage outline; no
file, code, constant or price from it is reused, and its word-operation prices
are explicitly not transferred (they charge a full inversion per affine
addition, which is why sorting is cheap there and expensive here). Declared with
`--no-dependencies`: no prior submission is materially used.
