# Machine / reproduction

Analytic, exploratory submission; no production discrete log is run and no instruction counts
are measured here. Per-run costs are the model outputs of the bundled dependency
`gbotrel/9508c143`, whose FULL 30-file evidence package is bundled (byte-identical to 9508c143) as base85 tar.xz chunks pkg.part00.b85..pkg.part07.b85; gbotrel's proof.md is also shipped readable as gbotrel-proof.md.

Reproduce: `python3 -I experiment.py <<< '{}'` (pure Python 3 stdlib). It (A) reassembles pkg.part*.b85, extracts the package, and RUNS its audit_cm.py in-process (printing the extracted-file sha256 manifest) (all 10/10 core + 9/9 diagnostic checks; recomputes
`E[W_run]=2^106.07703`, opened-run success `0.99943914`, published gated score `2^104.72378`
from scratch), asserts `checks_ok`, re-derives `E[W_run]` by summing the 14 ledger rows and
reproduces the gated score as authenticity checks; (A4) applies gate removal + the Markov
pure-worst-case meter `T'=2^107.45` (nominal success `0.61333`, robust-1.5x `0.42027`, both
`>= 0.391`; least robust meter `2^107.378868`; `T' < 2^124`); (B) independently verifies
`r=u^4-u^2+1` (255-bit), the gate-constant `K` minimality, the 381-bit base prime `p`, and the
unit identity `w^2+w+1=0 mod p`. Prints one JSON object, exits 0 on `all_checks_pass`.

The extracted package's audit can be run directly: python3 -I -B audit_cm.py <<< '{}' from the temp dir.

Cost model `classical-group-work-v2`: unit = one dense `F_{p^12}` multiplication = `C=20000`
scalar AArch64 instruction equivalents; score `= log2(W)`. Worst-case meter `W=2^107.45`, so
score `107.45`.
