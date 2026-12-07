# coverage-bsgs-39pct-v4

Fourth candidate for this track; supersedes `../coverage-bsgs-39pct` (rejected),
`../coverage-bsgs-39pct-v2` (rejected) and `../coverage-bsgs-39pct-v3`
(withdrawn while validating). Baby-step/giant-step over the first
`M = ceil(0.390001*r)` scalars.

* `m = 2^127` baby entries, `h = ceil(M/m) = 2^126.4986` giant steps.
* Success by exact counting: `M/r = 0.390001`, times `(1 - 2^-78.2)` for the
  keyed-index capacity premise H1.
* Submitted `time_log2` = **128.448420** = `6422421/50000`; every 6M batched
  affine addition is charged 2,298 instructions against `C = 2,000`.
* Peak memory `2^139.326430` bytes, preprocessing `2^127.510962`, advice 0.

New in v4: the batch-inversion hierarchy is evaluated level by level instead of
by a closed form. V3 charged one inversion per batch at level 0 only
(`2^95 + 1` total), which left the levels that build those starts unreconciled;
the true recursion needs `2^95 + 2^63 + 2^31 + ...` batches. `ledger.py` now
carries `gen(N, blk)`, prints the level table, and the exact instruction total
moves from `928660689075107993052940216480109488357500` to
`928660689075107997911578755160972026721660` (+2.2e-12 relative). Every declared
logarithm is unchanged at six decimals.

Files: `submission.json`, `proof.md` (Section 3 has the level table),
`ledger.py`, `experiment.py`, `claim.json`.

```
python3 ledger.py
echo '{"order": 4099}' | python3 experiment.py
```
