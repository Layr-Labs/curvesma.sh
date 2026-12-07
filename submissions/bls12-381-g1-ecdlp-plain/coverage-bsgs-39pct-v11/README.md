# coverage-bsgs-39pct-v11

Eleventh candidate; **held for peer review, not submitted.**

Closes two items from the v10 review. The declared time is unchanged at
129.028961; the exact total and preprocessing moved in their low digits.

1. **Identity starts are tested in every batch**, at every recursion level and on
   both chains, not just the first baby block. `T = [wm]P` has `x = 2^159` inside
   coverage and gives `G_1 = O` in giant block `t = 1`; v10 would have read
   `x(G_1)` at `k = 1`. Such a batch emits its small table truncated to the batch
   length and skips the inversion. Test cost: 2 instructions in batch setup.
2. **Exceptional recovery is charged per invocation** in the recurrence
   (`4*w` additions and 4 inversions at that invocation's batch width, plus the
   same minimum at the sequential base), replacing the single per-chain allowance.
   The "at most two" lemma is per `(c,Q,w)`, and the recursion changes those.

| case | action | charged |
| --- | --- | --- |
| `S_k = O` (`k=0`) | peel; emit `G_t` | ordinary point price |
| `G_t = O` | emit `S_k`, skip inversion | ordinary point price + 2 per batch |
| `S_k = +-G_t` | zero-product detect, bisect, emit | 4*w + 4 per invocation |

* `time_log2` = **129.028961** = `129028961/1000000`
* total 1388728484891833483771464620776122879016514
* memory `2^139.326430`, preprocessing `2^128.059356`, advice 0
