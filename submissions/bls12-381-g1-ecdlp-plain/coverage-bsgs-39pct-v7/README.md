# coverage-bsgs-39pct-v7

Seventh candidate; **held for peer review, not submitted**. Supersedes six
rejected/withdrawn candidates.

BSGS over the first `M = ceil(0.390001*r)` scalars, `m = 2^127`.

* `time_log2` = **129.027150** = `2580543/20000`
* memory `2^139.326430` B, preprocessing `2^128.057277`, advice 0, success >= 0.39

The three v6 defects and their fixes:

1. Receiver never formed the local bucket address → the shard now extracts the
   32-bit local index from id word 1 and computes `base + 2568*index`
   (6 instructions, both traces).
2. Rows 8 and 9 priced two 18-instruction modular subtractions at 24 → now 36
   each; surround 158 → 182; per point 2,480.
3. Payload charged once across six hops → frame carried inline, every word
   charged at every hop: `20 + 8*(4 header + payload)`; port tables added to
   memory. Insert 1,674, lookup 3,168.

Every number is summed from the traces by `ledger.py`.

```
python3 ledger.py
python3 ../rho-negation-class-analysis/analysis.py
```

The rho fork was derived rather than built: canonical-state rho is `2^134.19`,
and the cheap Jacobian state breaks the class-successor lemma.
