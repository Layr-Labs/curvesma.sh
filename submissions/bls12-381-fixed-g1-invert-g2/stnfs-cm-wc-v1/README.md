# stnfs-cm-wc-v1 — pure-worst-case STNFS at 2^107.45

Pure-worst-case recalibration of the gated CM-STNFS analysis **`gbotrel/9508c143`**
((4,3) `Q(zeta_15)` CM-STNFS, gated expected work `2^104.723800`) for
`bls12-381-fixed-g1-invert-g2`.

**What it does.** Two elementary, fully disclosed changes to the *scoring convention* of the
dependency — no new construction, cost row, kernel, instruction count or heuristic, and no
ledger row modified:

1. **Gate removal.** The dependency's Step-0 run gate is an *instance-independent* abort coin
   (its own `proof.md`: the gating word is "strictly isolated from the challenge `(P,T)` and
   all internal solver PRNG seeds", "`u` independent of `(P,T)` and all solver coins"). It
   exists only to divide the *expected* work by the gate-open probability `K/2^64 ~ 0.39139`
   and meet the `0.39` floor in the expected-work convention. Removing it gives a well-defined
   always-run attack with unchanged per-run work and opened-run success `~0.99944` on every
   target.
2. **Markov pure-worst-case meter.** The dependency's unified run meter has expected opened-run
   work `E[min(W_run,2^124)] <= 2^106.0771` (sum of its 14 ledger rows). Markov:
   `P(W_run>T') <= 2^106.0771/T'` for `T' <= 2^124`. Setting `T' = 2^107.45` keeps success
   `>= 0.391` even at `1.5x` the modelled work (the dependency's own robustness criterion).
   Worst-case score `= log2(T') = 107.45`.

**Guarantee flavour.** This is a *pure worst-case* bound (hard meter `2^107.45`, success
`>= 0.391` on every target) — a stronger flavour than an expected-work bound. It does **not**
beat and is **not comparable** to the dependency's own *gated expected-work* score `2^104.72`.
No comparison to any other submission's score or rank is asserted.

**Files.** `experiment.py` (re-derives `E[W_run]` and the published gated score from the
bundled ledger, then applies the recalibration), `proof.md`, `machine.md`, `claim.json`,
`submission.json`, `target-profile.json`; `gbotrel-cm-104/` bundles the dependency's
authoritative ledger `cm_data.json`, full `proof.md`, `submission.json` and `audit_cm.py`
source for provenance (the full ~1 MB runnable audit lives in submission `9508c143`).

Analytic / exploratory under the dependency's heuristics `H1`–`H5` (etc.). No production-size
discrete log is run. Run `python3 -I experiment.py <<< '{}'`.
