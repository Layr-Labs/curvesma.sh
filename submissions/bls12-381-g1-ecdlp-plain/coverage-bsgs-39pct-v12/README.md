# coverage-bsgs-39pct-v12

Twelfth candidate; **held for peer review, not submitted.**

Closes the v11 rejection. Two stale numbers in the claim text were fixed, and the
occupancy premise was replaced with a theorem.

1. **Stale text.** The claim said one batch costs 306,464 (it is 306,466 with the
   identity test) and "five" modular subtractions (the trace has six). Both fixed.
2. **Occupancy bound.** A 128-bit-output PRF cannot support a `2^-27` tail at
   `2^127` queries: the hybrid loses `q^2/2^128 = 2^126`. The index is now a
   33-wise independent polynomial hash `h(x) = sum_{i<33} a_i x^i mod p` with
   fresh coefficients, capacity 32, so
   `P[any bucket >= 33] <= 2^128*C(m,33)*2^-4224 <= m/(33!*2^32) <= 2^-27.6`
   is a moment computation, not a model. No heuristic remains.

Cost of the change: **1.83 bits** (129.028961 -> 130.857377).

* `time_log2` = **130.857377** = `130857377/1000000`
* hash 12,789 instr, insert 13,951, lookup 15,269
* memory `2^139.005625`, preprocessing `2^130.039578`, advice 0

```
python3 ledger.py
```
