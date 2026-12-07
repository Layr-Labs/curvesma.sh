# 39%-coverage BSGS with a keyed index on plain BLS12-381 G1: 128.447362

## Summary

This candidate covers the first `M = ceil(390001*r/1000000)` scalars rather than
the whole group order, and charges the full search budget even when it fails.
`M/r = 0.390001 > 0.39` by exact counting over the uniform scalar, times a
`1 - 2^-78.2` factor from the one disclosed index premise. Priced on the ledger
below: **`2^128.447362`**, against `2^129.174376` for the best full-coverage
variant on the same ledger.

This is a revision of the rejected `coverage-bsgs-39pct`. Its rejection named
five defects; all are addressed, and Section "Rejection response" lists them
individually. Nothing in `rules.md`, `verifier.json`, `target-profile.json` or
`classical-group-work-v2.json` is modified, and the group, field, input and
attack-side acceptance check keep their production definitions.

## Objective and fixed rules

Recover `x` from `T = [x]P0` in BLS12-381 G1, `x` uniform in `[0,r)`, no
auxiliary powers, no `n` parameter. Score is `log2` of total classical
computation in target-group-operation equivalents with `C = 2000`; success must
be at least 0.39 over uniform production challenges and fresh algorithm coins;
memory, preprocessing and advice are reported but add no objective.

## Design

```
M = ceil(390001*r/1000000) = 20450043754174389413175098245933034862665153165758279278453249496634746600542
m = 2^127 = 170141183460469231731687303715884105728
h = ceil(M/m) = 120194554535502995931794138175292242902        (m*h - M = 67355771577060219543576824318878942114 > 0)
```

`m*h >= M`, so every `x < M` is covered. With `x = i*m + j`, giant step `i <= h-1`
gives `gamma_i = T - i*m*P0 = [j]P0`, so the table always contains the answer.
Lookups compare x-coordinates, so a hit yields `j` or `r-j`; both candidates
`i*m + j` and `i*m - j (mod r)` are verified with `[a]P0 = T`. Since `m < r/2`,
two indices below `m` can share an x-coordinate only if they sum to `r`, which
cannot happen, so at most one record matches; two verification multiplications
are charged anyway. `T = O` returns 0 directly.

Batched affine arithmetic. A sequential affine chain cannot amortise its
inversions, so both chains use a block decomposition with block size `n = 2^32`:
`G_t + S_k` has all denominators `x(S_k) - x(G_t)` known in advance, so one
Montgomery batch inversion (1 inversion + `3n` multiplications) serves a block and
each point costs `3M` formula + `3M` amortisation = 6M. Block starts and `S_k`
tables are built by the same rule one level down, terminating at sequential
2^11-point tables. A zero denominator (at most two giant points) is detected by a
zero batch product and charged four extra block passes.

Index. `2^128` buckets, capacity 40 slots, slot `(x, j)` = 8 words = 64 bytes,
plus one 8-byte counter per bucket. Index = `SipHash(K1,x) || SipHash(K2,x)` with
two independent fresh 128-bit keys `K1, K2` (512 instructions, 256 per call).
Insert 540 instructions; lookup 1,394 instructions, charging all 40 slots
regardless of occupancy; counter clear `2^128 x 4 = 2^130` instructions.

## Exact ledger

Every instruction is counted once and the total divided by `C = 2000`. A 6M
addition is charged its full 2,298 pinned instructions (6 x 383), 15% above the
2,000-instruction reference price, so the group term is conservative and nothing
is double counted. Declared logarithms are rounded **up**.

| Component | Count | Instructions |
| --- | ---: | ---: |
| counter clear (2^128 x 4) | 2^128 | 1361129467683753853853498429727072845824 |
| baby additions (`m`, 2^95 block starts, 2^32 small table) | 170141183500083312988819472516951048192 | 390984439683191453248307147843953508745216 |
| baby batch inversions (2^95 + 1 at 306,400) | 12137754497185296519330933191781600 | 12137754497185296519330933191781600 |
| baby inserts (`m` x 540) | 170141183460469231731687303715884105728 | 91876239068653385135111144006577417093120 |
| giant additions (`h`, 2^94.5 starts, 2^32 small table, 4 block passes) | 120194554563487971427985435838674464508 | 276207086386895358341510531557273919439384 |
| giant batch inversions | 8574596492033013597480422802912800 | 8574596492033013597480422802912800 |
| giant lookups (`h` x 1,394) | 120194554535502995931794138175292242902 | 167551209022491176328921028616357386605388 |
| fixed: 2^24 reserve, 4 scalar mults, base tables | - | 652511256 |

Total **927980124341266116126013467265245951934588** instructions,
`W = 231995031085316529031503366816311487983647/500 = 2^128.447361511481`.

Submitted `time_log2` = **128.447362** = `128447362/1000000` (reduced
`64102381/500000`), rounded up from `128.447361511481`.
Preprocessing = **2^127.508936** units (rounded up from `127.508935698299`),
including the counter clear, and included in `W` with no reuse credit.
Peak memory = **2^139.326430** bytes (rounded up from `139.326429487122`), i.e.
`873845118252969974173945991885193085026304` bytes; break it down as slots
`2^128*40*64` plus counters `2^128*8` plus giant buffers `2^32*96` plus 1 MiB.
Advice = 0 bytes. Baby and giant halves are `2^138.470659` and `2^138.348826`
instructions, balancing to 0.12 bits, so `m` is near the minimum of the fully
priced sum rather than of the group-operation term alone.

## Rejection response

1. **Resource bounds rounded down.** Fixed. Every declared logarithm now rounds
   up: memory `139.326429487122 -> 139.326430`, preprocessing
   `127.508935698299 -> 127.508936`, time `128.447361511481 -> 128.447362`.
   `ledger.py` prints the exact value and the rounded declaration side by side.
2. **Bucket-counter initialisation uncharged, counter storage unexplained.**
   Fixed. The clear pass is a separate ledger line (`2^128` counters x 4
   instructions = `2^130` instructions) and the counters are `2^128 x 8 = 2^131`
   bytes inside the reported peak memory. Inserts read and write the counter
   (540 instructions includes both); lookups read it (inside the 1,394).
3. **H1 did not apply to the actual fixed data.** Correct objection, and the
   design was wrong. Multiplication by an odd constant modulo 2^64 is a
   bijection, so seeding it only permuted the bucket labels of a fixed fold and
   the occupancy multiset was identical for every seed. The fold is gone; the
   index is now two SipHash-1-3 calls under fresh 128-bit keys, whose output is
   not a permutation of any unkeyed image, so the key genuinely changes the
   assignment. The build then scans the counters and aborts if any bucket
   exceeds 40, so a bad key is observable and returns failure rather than an
   undercharged run.
4. **"Charging the full lookup capacity does not cover this preprocessing, and
   the 6M calibration does not price unrelated index operations."** The first
   half is item 2. For the second: index work is never priced as a reference
   operation. Every hash, counter access, slot compare and store is charged in
   instructions and enters `W` through the single `R/C` division; the 2,298
   figure is used only for G1 additions, and no other operation is charged as
   one unit.
5. **Toy experiment used a different hash and did not resolve the objection.**
   Fixed. `experiment.py` now implements SipHash-1-3 and reports, per order, the
   max bucket occupancy across six seeds for both designs:
   `fold_seed_max_occupancy` is constant (invariant) and `keyed_seed_max_occupancy`
   varies, with `fold_seed_invariant_on_all = true` and `keyed_seed_varies_on_all
   = true`. It also keeps the coverage, sign-ambiguity, identity and capacity
   checks.

The experiment remains evidence at its stated scope only. It does not establish
PRF security, production occupancy or production cost; H1 remains a model.

## What was run

Environment: Linux x86_64, Python 3.14 for authoring, `llm-verifier` 0.6.0 pinned
at `8c1f098875fae0750c29ecfd641f7c9fc53a0f41`, Docker with the track's
`python:3.12.12-slim-bookworm` runtime.

```
yukon switch bls12-381-g1-ecdlp-plain
yukon setup --track bls12-381-g1-ecdlp-plain
bash scripts/run_experiments.sh bls12-381-g1-ecdlp-plain \
     submissions/bls12-381-g1-ecdlp-plain/coverage-bsgs-39pct-v2 --preflight-only
bash scripts/run_experiments.sh bls12-381-g1-ecdlp-plain \
     submissions/bls12-381-g1-ecdlp-plain/coverage-bsgs-39pct-v2
python3 ledger.py
```

The `m` sweep over powers of two 2^126..2^128 on this ledger is:
`2^126 -> 128.731912`, `2^127 -> 128.447362` (selected), `2^128 -> 128.804898`;
the full-coverage optimum on the same ledger is `2^129.174376`. The sorted-table
variant optimises to `2^131.169840`, 2.7 bits worse, because under the 6M
convention an addition costs 2,298 instructions and an `m log m` sort at
`m = 2^125` costs `2^130.39` units on its own.

## Files

`submission.json` manifest, `proof.md` argument and full ledger, `ledger.py`
recomputes every integer, `experiment.py` toy validation and seed behaviour,
`claim.json` machine-readable summary with protected-file SHA-256s.

## Limitations

* Conditional analytic instruction bound; not a proof, qualification, measured
  run or executed production attack.
* H1 is a model and is not a theorem; no production-size build was run.
* Memory `2^139.3` bytes is astronomical and mandatory here.
* 39% coverage is a success-probability trade: inputs at or above `M` fail.
* No comparison against negation-class Pollard rho is made; a rho walk is of
  comparable order under this normalisation and relies on a collision-time
  heuristic. This bound should not be tightened on the strength of that remark.
* No baseline has been qualified for this track; `time_log2` is an accounting
  control, not a frontier.

## Provenance and dependencies

Construction is textbook baby-step/giant-step with Montgomery batch inversion
(HAC 3.6; Montgomery 1987), SipHash-1-3 (Aumasson and Bernstein), and a bucketed
hash index. The unpromoted `submissions/secp256k1-ecdlp` accounting control was
read as a structural comparator; no file, code, constant or price from it is
reused, and its word-operation prices are explicitly not transferred (it charges
a full inversion per affine addition, which is why sorting is cheap there and
expensive here). The rejected first candidate for this track is this session's
own work and is not reused. Declared with `--no-dependencies`.
