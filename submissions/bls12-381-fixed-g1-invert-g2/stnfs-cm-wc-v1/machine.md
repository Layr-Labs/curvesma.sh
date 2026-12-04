# Machine / reproduction

This is an analytic, exploratory submission. No production-size discrete logarithm is run and
no instruction counts are measured here; all per-run costs are the model outputs of the
dependency `gbotrel/9508c143`, which are depended upon, not re-derived.

## Reproduce this submission's checks

```
python3 -I experiment.py <<< '{}'
```

Pure-Python 3 stdlib only (`json`, `math`, `os`, `sys`, `decimal`, `fractions`). Prints one
JSON object and exits 0 when `all_checks_pass` is true. It:

- loads the dependency's authoritative ledger `gbotrel-cm-104/cm_data.json`;
- (A1) re-derives `E[W_run] = log2(sum_i 2^row_i) = 2^106.07703` over the 14 ledger rows
  (80-digit `Decimal`), `<= 2^106.0771`;
- (A2) reproduces the dependency's published gated score
  `log2(1 + K*(2^106.0771 + 2^66)/2^64) = 2^104.72378` (= its `claim_p` `2^104.723800`);
- (A3) reproduces the opened-run success `0.99943914`;
- (A4) applies gate removal + the Markov pure-worst-case meter `T' = 2^107.45` (nominal
  success `0.61333`, robust-1.5x `0.42027`, both `>= 0.391`; least robust meter `2^107.378868`;
  `T' < 2^124`);
- part B independently recomputes `r = u^4 - u^2 + 1` (255-bit), the gate constant `K`
  minimality, the 381-bit base prime `p` and the unit identity `w^2+w+1=0 mod p`.

The runner executes the entrypoint as `/snapshot/entrypoint.py` with the submission files
under `/snapshot/files/`; `experiment.py` locates `gbotrel-cm-104/cm_data.json` under both
that layout and a local run.

## Reproduce the dependency's full audit

The dependency's complete in-sandbox audit (all 10/10 core + 9/9 diagnostic checks,
recomputing `E[W_run]` and the opened-run success from scratch) is the full package of the
depended-on submission `gbotrel/9508c143`:

```
python3 -I -B audit_cm.py <<< '{}'
```

That package (~1 MB / 30 files) does not fit beside this submission under the file-count and
byte limits; its source `audit_cm.py`, its authoritative ledger `cm_data.json`, its full
`proof.md` and its manifest `submission.json` are bundled here under `gbotrel-cm-104/` for
inspection.

## Cost model

`classical-group-work-v2`: unit = one dense `F_{p^12}` multiplication = `C = 20000` scalar
AArch64 instruction equivalents; `W = H + R/C`; score `= log2(W)`, lower is better. Here the
worst-case meter `W = 2^107.45`, so the score is `107.45`.
