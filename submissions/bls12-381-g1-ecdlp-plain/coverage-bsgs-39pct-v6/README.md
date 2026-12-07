# coverage-bsgs-39pct-v6

Sixth candidate for this track; supersedes five rejected/withdrawn candidates.
**Held for peer review — not submitted.**

Baby-step/giant-step over the first `M = ceil(0.390001*r)` scalars,
`m = 2^127`, `h = 2^126.4986`.

* Success: `M/r = 0.390001`, times `(1 - 2^-78.2)` for H1.
* `time_log2` = **128.675801** = `128675801/1000000`.
* Peak memory `2^139.326430` B, preprocessing `2^127.7433`, advice 0.

New in v6: every allowance replaced by a traced schedule.

* **Generation**: 158 instructions per point beyond the 2,298 kernel — both
  input loads, both six-limb modular subtractions with SBC borrow chain and
  conditional add-back/select (18 each), prefix-product scratch stores and loads
  for both passes (42), the four modular subtractions inside the affine formulas
  (48), 12 result stores, loop control (8). 64 per batch. Total 2,456 per point.
* **Store**: `2^96` shards × `2^32` buckets of 2,568 B, radix-2^16 butterfly over
  the 96-bit shard id = six forwarding hops each way, 20 instructions per hop
  (traced step list).
* **Insert 884**, **lookup 1,850**, both traced hop by hop, including the 6-word
  x-coordinate payload the shard actually compares.

Files: `submission.json`, `proof.md` (Sections 3 and 4 are the traces),
`ledger.py` (sums the schedules), `experiment.py`, `claim.json`.

```
python3 ledger.py
```
