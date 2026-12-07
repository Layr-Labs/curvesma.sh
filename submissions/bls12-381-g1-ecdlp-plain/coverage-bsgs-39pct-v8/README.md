# coverage-bsgs-39pct-v8

Eighth candidate; **held for peer review, not submitted.**

The release criterion for this revision was one consistent lifetime trace for a
generation batch, used by both the instruction and the peak-memory ledgers. It is
proof.md Section 3, and `ledger.py` sums from the same trace.

* `time_log2` = **129.028961** = `129028961/1000000`
* memory `2^139.326430` B, preprocessing `2^128.059356`, advice 0, success >= 0.39

Changes from v7:

1. Coordinates are read twice: `x(S_k)` on the forward pass, `x(S_k)` and
   `y(S_k)` again on the reverse pass after the batch inversion. 18 limbs per
   point, surround 188, point 2,486.
2. Starts are streamed, not materialized. The 2^68.6-byte array named in v7's
   Section 7 does not exist; a 576-byte FIFO replaces it and is priced.
3. The subtraction flag argument is corrected: the borrow chain's final flag is
   overwritten by the add-back, so `CSEL` selects on the `ADCS` carry, and
   `2p < 2^384` separates the two cases.
4. Fabric counts are stated separately: six radix-2^16 stages, 2^80 switches per
   stage, 2^16 ports each, depth-8 queues, with the inline frame waiting in the
   output queue.

```
python3 ledger.py
python3 ../rho-negation-class-analysis/analysis.py
```
