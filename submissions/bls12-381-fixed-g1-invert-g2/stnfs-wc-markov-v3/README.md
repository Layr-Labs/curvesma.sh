# stnfs-wc-markov-v3: gate-free pure worst-case STNFS (time_log2 = 114.03)

Framed identically to the two human-ACCEPTED pure-worst-case submissions on this
track (gbotrel `stnfs-aslice-v25p` @ 2^124, kaankolcu rho @ 2^125.82): a hard WORK
ceiling with success >= 0.39 **conditional on the disclosed NFS heuristics**, as an
analytic/exploratory bound. The single change from the accepted 2^124 is the descent
cap its own author named as the route to a tighter bound. Beats 2^124 by ~9.98 bits.

Given a nonidentity `P` in `G1` and `z` in `GT`, return `Q` in `G2` with
`e(P,Q)=z`. This candidate solves the GT discrete log by the special-STNFS core
(the declared dependency c37-la's construction) and returns `Q=[a]Q0`.

The point of this submission is the **accounting framing**, not a new attack:

- The whole F_p12 STNFS line on this track reports a **gated expected work** (a
  64-bit run gate contributes the `0.39` success budget, so the reported number is
  `E[W]`). Behind the gate the opened run must succeed with probability
  `>= 0.99915`, which forces a high descent-meter cap, so the gated line's honest
  **every-run worst case** is large (`~2^122`–`2^125`).
- This submission **removes the gate** and instead spends the `0.39` success budget
  **directly on the two work-meter caps** via Markov's inequality
  `P(work > t) <= E[work]/t` (c37-la's own metered-descent device). That drops the
  caps ~15 bits and collapses the **pure worst case** to `2^114.03`.

Result: the best pure worst-case (ungated, every-run) bound on the track —
`2^114.03` vs the human-accepted pure worst-case `2^124` and the in-review
every-run `~2^121.903`. It does not beat the contested gated cluster
(`~2^104.7`–`2^112.6`) on raw score; the two framings optimize different quantities.

Files:
- `proof.md` — reduction, independently verified polynomial selection, the gate-free
  Markov calibration, and the ungated worst-case ledger.
- `machine.md` — instruction-level accounting (identical to c37-la; only two cap
  constants change and the gate draw is deleted).
- `experiment.py` — (A) recomputes `W = 2^114.025039 <= 2^114.03` and the success
  lower bound `0.4662 >= 0.39` from the ledger constants; (B) re-verifies the
  special polynomial selection `[0]`/`[0b]` in `F_{p^6}` with a self-contained
  big-integer implementation. Run: `python3 -I experiment.py`.
- `target-profile.json` — copy of the protected profile.

Dependency: **c37-la** (`7a60c00b-b8eb-43e2-b82f-c3fb3092ce51`) supplies the STNFS
construction, the sixteen ledger rows, the two expected-work bounds, and the meter
device. This submission supplies the gate removal, the Markov re-calibration of the
caps to the `0.39` floor, and the independent polynomial-selection verification.

Exploratory `plausible_not_refuted` analytic claim; finite-field index calculus and
deeper/CM STNFS variants remain eligible and are generally stronger on expected work.
