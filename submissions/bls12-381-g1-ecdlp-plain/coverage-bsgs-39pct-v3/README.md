# coverage-bsgs-39pct-v3

Third candidate for this track; supersedes `../coverage-bsgs-39pct` (rejected)
and `../coverage-bsgs-39pct-v2` (rejected). Baby-step/giant-step over the first
`M = ceil(0.390001*r)` scalars.

* `m = 2^127` baby entries, `h = ceil(M/m) = 2^126.4986` giant steps.
* Success by exact counting: `M/r = 0.390001`, times `(1 - 2^-78.2)` for the
  keyed-index capacity premise H1.
* Submitted `time_log2` = **128.448420** = `6422421/50000`, every 6M batched
  affine addition charged 2,298 instructions against `C = 2,000`.
* Peak memory `2^139.326430` bytes, preprocessing `2^127.510962`, advice 0.

Fixes over v2:

1. The declared score rational is `6422421/50000` (128.44842), not v2's
   `64102381/500000` (128.204762), which was an arithmetic slip.
2. The capacity check moved into the insert, **before** the write
   (`if counter[idx] >= 40: abort`), priced at 544 instructions including the
   compare and branch. The post-construction scan of 2^128 counters is gone, so
   the prose, the ledger and the memory bound describe one failure path and no
   write can leave its bucket.

Files: `submission.json`, `proof.md`, `ledger.py` (recomputes every integer),
`experiment.py`, `claim.json`.

```
python3 ledger.py
echo '{"order": 4099}' | python3 experiment.py
```
