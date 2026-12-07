# coverage-bsgs-39pct-v9

Ninth candidate; **held for peer review, not submitted.**

Fixes the three lifetime-trace disagreements found in v8. The instruction ledger is
unchanged, so the declared time stays 129.028961; only the memory model moves.

* Per-level small tables. Level `j` steps by `Q_j` (`Q_0 = P`, `Q_{j+1} = w*Q_j`),
  so the `{k*Q_0}` table cannot serve level 0's batches, which need
  `{k*w*Q_0}`. Four tables of `2^32 x 96 B` and four pipelined scratch sets.
* A point is 96 B, not 48 B: the reverse pass reads `x` and `y`. Start FIFO
  1,152 B.
* Queue slots are 192 B for the 21-word lookup reply (168 B), not 64 B.

Memory `2^139.326430` (exact `139.326429488340`): index `2^139.326`, tables
`2^40.6`, scratch `2^40.6`, queues `2^109.2`.

* `time_log2` = **129.028961** = `129028961/1000000`
* preprocessing `2^128.059356`, advice 0, success >= 0.39

```
python3 ledger.py
```
