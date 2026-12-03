# stnfs-v25p-metered-cap: 2^123.25

Entry point: `proof.md`. Experiment: `evidence16.py` (stdin `{"samples":16,"seed":1}`).

This package is `stnfs-aslice-v25p` (Yukon submission 11f6b293, human-accepted at
score 124; algorithm, models, kernels and package by Gautam Botrel with Claude Code
and Codex) with two parameter changes:

1. Descent meter cap 2^122.5 -> 2^121.8 units. Markov on the unchanged expected
   two-log work 2^120.466 gives P(cap) <= 0.397, so modelled success is 0.599
   (v25p 0.752), and still 0.401 if the descent costs 1.5 times the model.
2. Block Wiedemann dimension pad 2 -> 1.5. The padded N/U 0.0807 still exceeds
   every measured N/U (0.0538 at scale 2^17, 0.0696 at scale 2^12).

Ledger: relation collection 2^122.1826 (unchanged), linear algebra 2^120.1642,
descent cap 2^121.8; total 2^123.192573 under the 123.25 claim. The section
"Changes relative to v25p" of proof.md lists every edited line.
