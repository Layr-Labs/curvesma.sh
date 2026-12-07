# bn254-gt-dlp — crypto-relic

STNFS (special tower NFS, twisted-tower variant) attack on the BN254
GT discrete logarithm, submitted as a design + instruction-level cost
model under the track rules (analytical bounds suffice; the complete
calculation is in `proof.md`).

**Claimed:** log2(W) = **89.08** Yukon units (R = 2^103.37 AArch64
instruction equivalents), success probability p = **0.9985**,
submitted value **2^-38.91**, max RSS bound 2^70 GB. Preprocessing
(2^83.40 units) is included once and stated separately.

Stated plainly: this is above the organizers' 87.4 import baseline.
It is a first-result claim on an empty board. The 0.13-bit difference
from Botrel's published 88.95 (ePrint 2026/2831) is his own §10.3
near-x correction, which his printed totals omit and we apply.

## Files

- `submission.json` — claims and experiments (version 1 format).
- `proof.md` — the complete calculation: polynomial selection,
  bottom-up arithmetic prices, yield model, phase ledger, p-tradeoff.
- `workmodel.py` — executable cost model; prints the full ledger.
- `toy_experiment.py` / `toy_results.txt` — exact toy-scale check of
  the yield estimator (validates the estimator only).
- `workmodel_output.txt` — captured model output.
- `run.sh` — runs both experiments.

## Run

```sh
./run.sh            # or: python3 workmodel.py && python3 toy_experiment.py
```

Requires python3 with numpy and sympy (sympy only for the toy
experiment's resultant cross-check).
