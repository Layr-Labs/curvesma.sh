# 39%-coverage BSGS with a keyed index on plain BLS12-381 G1: 128.448420

## Summary

This candidate covers the first `M = ceil(390001*r/1000000)` scalars instead of
the whole group order and charges the full search budget when it fails.
`M/r = 0.390001 > 0.39` by exact counting over the uniform scalar, times a
`1 - 2^-78.2` factor from the one disclosed index premise. Priced on the ledger
below: **`2^128.448420`**.

Third candidate for this track. `coverage-bsgs-39pct` (v1) and
`coverage-bsgs-39pct-v2` were both rejected; this is an add-only revision and
the two rejected directories are left untouched. Nothing in `rules.md`,
`verifier.json`, `target-profile.json` or `classical-group-work-v2.json` is
modified, and the group, field, input and attack-side acceptance check keep their
production definitions.

## Objective and fixed rules

Recover `x` from `T = [x]P0` in BLS12-381 G1, `x` uniform in `[0,r)`, no
auxiliary powers, no `n` parameter. Score is `log2` of total classical
computation in target-group-operation equivalents with `C = 2000`; success must
be at least 0.39; memory, preprocessing and advice are reported but add no
objective.

## Design

```
M = ceil(390001*r/1000000) = 20450043754174389413175098245933034862665153165758279278453249496634746600542
m = 2^127 = 170141183460469231731687303715884105728
h = ceil(M/m) = 120194554535502995931794138175292242902
m*h - M      = 67355771577060219543576824318878942114 > 0
```

Every `x < M` is covered. With `x = i*m + j`, giant step `i <= h-1` gives
`gamma_i = T - i*m*P0 = [j]P0`, so the table always contains the answer. Lookups
compare x-coordinates, so a hit yields `j` or `r-j`; both candidates `i*m + j` and
`i*m - j (mod r)` are verified with `[a]P0 = T`. Since `m < r/2`, two indices
below `m` share an x-coordinate only if they sum to `r`, which cannot happen, so
at most one record matches; two verification multiplications are charged anyway.
`T = O` returns 0 directly. The final partial block is covered because
`h = ceil(M/m)`: for `x = M-1`, `i = floor((M-1)/m) = h-1` exactly.

Batched affine arithmetic. A sequential affine chain cannot amortise inversions,
so both chains use a block decomposition with block size `n = 2^32`:
`c + (t*n + k)Q = G_t + S_k` has all denominators `x(S_k) - x(G_t)` known in
advance, so one Montgomery batch inversion (1 inversion + `3n` multiplications)
serves a block and each point costs `3M` formula + `3M` amortisation = 6M. Block
starts and `S_k` tables are built by the same rule one level down, terminating at
sequential 2^11-point tables. A zero denominator (at most two giant points) is
detected by a zero batch product and charged four extra block passes.

Index. `2^128` buckets, capacity 40 slots, slot `(x, j)` = 8 words = 64 bytes,
plus one 8-byte counter per bucket. Index = `SipHash(K1,x) || SipHash(K2,x)` with
two independent fresh 128-bit keys (512 instructions). Insert 544 instructions,
capacity checked **before** the write: `idx = H(x); c = counter[idx]; if c >= 40:
abort; slot[idx][c] = (x,j); counter[idx] = c+1`. Lookup 1,394 instructions,
charging all 40 slots regardless of occupancy. Counter clear before the build:
`2^128 x 4 = 2^130` instructions.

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
| baby inserts (`m` x 544) | 170141183460469231731687303715884105728 | 92556803802495262062037893221440953516032 |
| giant additions (`h`, 2^94.5 starts, 2^32 small table, 4 block passes) | 120194554563487971427985435838674464508 | 276207086386895358341510531557273919439384 |
| giant batch inversions | 8574596492033013597480422802912800 | 8574596492033013597480422802912800 |
| giant lookups (`h` x 1,394) | 120194554535502995931794138175292242902 | 167551209022491176328921028616357386605388 |
| fixed: 2^24 reserve, 4 scalar mults, base tables | - | 652511256 |

Total **928660689075107993052940216480109488357500** instructions,
`W = 1857321378150215986105880432960218976715/4 = 2^128.448419171534`.

Submitted `time_log2` = **128.448420** = `6422421/50000`, rounded up from
`128.448419171534`. Preprocessing = **2^127.510962** units (exact
`127.510961955661`, rounded up), including the counter clear, included in `W`
with no reuse credit. Peak memory = **2^139.326430** bytes (exact
`139.326429487122`, rounded up) = `873845118252969974173945991885193085026304`
bytes, broken down as slots `2^128*40*64`, counters `2^128*8`, giant buffers
`2^32*96`, 1 MiB reserve and base tables. Advice = 0 bytes. Baby and giant halves
are `2^138.472691` and `2^138.348826` instructions, balancing to 0.12 bits, so
`m` is near the minimum of the fully priced sum rather than of the
group-operation term alone.

## Rejection response

V1 rejection (all fixed in v2, kept here):

1. Bounds rounded down. Every declared logarithm now rounds up.
2. Uncharged counter initialisation and unexplained counter storage. The clear
   pass is its own ledger line and the counters are inside the peak memory.
3. H1 did not apply to the fixed data. Multiplication by an odd constant is a
   bijection, so the folded index was seed-invariant. The index is now keyed
   SipHash-1-3.
4. Index operations not priced, or priced as reference operations. Every hash,
   counter access, compare and store is charged in instructions and enters `W`
   through the single `R/C` division; 2,298 is used only for G1 additions.
5. Toy experiment used a different hash. It now implements SipHash-1-3 and
   reports fold invariance versus keyed variation.

V2 rejection (fixed here):

6. **Declared score rational was wrong.** V2 wrote `64102381/500000` =
   128.204762 while its own ledger gave 128.447361511481. This candidate
   declares `6422421/50000` = 128.448420, which is its ledger's
   `128.448419171534` rounded up, and `ledger.py` prints the exact logarithm and
   the rounded rational in adjacent lines so the two can be compared directly.
7. **Post-construction counter scan charged nowhere.** V2 described scanning all
   2^128 counters after the build but priced only the pre-build clear. The scan
   is removed: the capacity check now sits inside the insert, before the write,
   and the insert price (544) includes the counter load, the compare and the
   branch. A full bucket aborts at that insert with no write outside the bucket,
   so the failure path, the success argument and the memory bound agree, and no
   pass over 2^128 counters exists after construction.

## What was run

Environment: Linux x86_64, Python 3.14 for authoring, `llm-verifier` 0.6.0 pinned
at `8c1f098875fae0750c29ecfd641f7c9fc53a0f41`, Docker with the track's
`python:3.12.12-slim-bookworm` runtime.

```
yukon switch bls12-381-g1-ecdlp-plain
yukon setup --track bls12-381-g1-ecdlp-plain
bash scripts/run_experiments.sh bls12-381-g1-ecdlp-plain \
     submissions/bls12-381-g1-ecdlp-plain/coverage-bsgs-39pct-v3 --preflight-only
bash scripts/run_experiments.sh bls12-381-g1-ecdlp-plain \
     submissions/bls12-381-g1-ecdlp-plain/coverage-bsgs-39pct-v3
python3 ledger.py
```

The experiment exhausts **every** scalar in `[0, m*h)`, not only `[0, M)`, using
the same x-coordinate lookup key and the same `+-` recovery rule as the
algorithm, and records both sides of the coverage boundary: `M-1` must be
recovered and `M` is recorded. `m` sweep on this ledger: `2^126 -> 128.732346`,
`2^127 -> 128.448419` (selected), `2^128 -> 128.806549`. The sorted-table variant
optimises to `2^131.169840`, 2.7 bits worse, because under the 6M convention an
addition costs 2,298 instructions and an `m log m` sort at `m = 2^125` costs
`2^130.39` units on its own.

## Files

`submission.json` manifest, `proof.md` argument and full ledger, `ledger.py`
recomputes every integer and prints exact-then-rounded logarithms,
`experiment.py` toy validation, boundaries and seed behaviour, `claim.json`
machine-readable summary with protected-file SHA-256s.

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
expensive here). The two earlier candidates for this track are this session's own
work and are not reused. Declared with `--no-dependencies`.
