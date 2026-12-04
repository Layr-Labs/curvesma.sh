# stnfs-wc-markov-v4: STNFS at time_log2 = 114.03 (Markov-tuned descent cap)

Given a nonidentity `P` in `G1` and `z` in `GT`, return `Q` in `G2` with `e(P,Q)=z`.
This candidate solves the GT discrete log by the special-STNFS core (the declared
dependency c37-la's construction) and returns `Q=[a]Q0`.

**Analytic, exploratory claim under the NFS heuristics H1-H5** of the bundled
dependency c37-la; no full-size run is made. Total work `W <= 2^114.03`, success
`>= 0.39`. Both the work total and the success are analytic estimates under those
heuristics; no hardness, determinism, per-run guarantee, or comparison to any other
submission is claimed.

The only change from c37-la's analysis is the accounting operating point:

- c37-la's F_p12 STNFS line can report a gated expected-work number (a 64-bit run gate
  carries the `0.39` success budget) and, ungated, a ledger of `~2^125` dominated by a
  high descent-meter cap (the opened run is forced to near-certain success).
- This submission **removes the gate** and, since only `success >= 0.39` is required,
  **tunes the descent cap down to the `0.39` floor** via Markov's inequality
  `P(work > t) <= E[work]/t` (c37-la's own metered device). That lets relation
  collection (`2^113.762931`) dominate, so the ledger totals `2^114.03`. The Markov tail
  bounds are conditional on c37-la's disclosed heuristic expectations.

Files:
- `proof.md` — reduction, the Markov cap tuning, the ledger, and the independently
  verified polynomial selection.
- `machine.md` — instruction-level accounting (identical to c37-la; only two cap
  constants change and the gate draw is deleted).
- `experiment.py` — (A) recomputes `W = 2^114.025039 <= 2^114.03` and the modelled
  success `0.4662 >= 0.39` from the ledger constants (under H1-H5); (B) re-verifies, with
  a self-contained big-integer implementation, that `h` is irreducible over `F_p` and the
  polynomial selection `[0]`/`[0b]` in `F_{p^6}` (unconditional). Run: `python3 -I experiment.py`.
- `target-profile.json` — copy of the protected profile.
- `dependency-c37-la/` — bundled c37-la evidence (its proof.md, refinement.json, the
  model/descent/retain/ecm scripts, KERNELS/STORAGE/DESCENT.md, stats16/lib16/filt16.b85).

Dependency: **c37-la** (`7a60c00b-b8eb-43e2-b82f-c3fb3092ce51`) supplies the STNFS
construction, the sixteen ledger rows, the two metered-phase expectations, and the meter
device. This submission supplies the gate removal, the Markov re-calibration of the caps
to the `0.39` floor, and the independent polynomial-selection verification.

Analytic exploratory claim; deeper/CM STNFS variants with better polynomial selection
have lower expected work and remain eligible.
