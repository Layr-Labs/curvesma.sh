# coverage-bsgs-39pct-v5

Fifth candidate for this track; supersedes `coverage-bsgs-39pct` and `-v2`
(rejected), `-v3` (withdrawn) and `-v4` (rejected). Baby-step/giant-step over the
first `M = ceil(0.390001*r)` scalars.

* `m = 2^127` baby entries, `h = ceil(M/m) = 2^126.4986` giant steps.
* Success by exact counting: `M/r = 0.390001`, times `(1 - 2^-78.2)` for H1.
* Submitted `time_log2` = **128.579185** = `25715837/200000`.
* Peak memory `2^139.326430` bytes, preprocessing `2^127.642471`, advice 0.

New in v5: the score is derived from an **explicit execution model**, not from
closed-form estimates.

* Generation: one point = 2,346 instructions (6M kernel 2,298 + 48 itemised:
  load `S_k` 6, denominator 6, numerator 6, copy 6, result stores 12, loop 6,
  slack 6). One batch inversion = 306,464 (kernel 306,400 + batch surround 64).
  Applied to the level-by-level hierarchy (`2^95`, `2^63`, `2^31`, ... batches).
* Store: `2^128` buckets x 2,568 B = `2^139.33` B, distributed as `2^96` shards
  of `2^32` buckets (`2^43.33` B per shard), so a 128-bit bucket id splits into a
  96-bit shard id and a 32-bit local index and every local offset fits one
  64-bit register.
* Access: one complete insert = 768 instructions, one complete worst-case lookup
  = 1,694, both itemised hop by hop in `proof.md` Section 4 (request formation,
  shard select, offset arithmetic, dispatch, payload transfer, remote processing,
  return, completion).

The score moves from v4's 128.448420 to 128.579185 because the previously
abstracted surround and access hops are now charged.

Files: `submission.json`, `proof.md`, `ledger.py`, `experiment.py`, `claim.json`.

```
python3 ledger.py
echo '{"order": 4099}' | python3 experiment.py
```
