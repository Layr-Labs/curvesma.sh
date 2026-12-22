# bn254-pairing-inversion — crypto-relic

Pairing inversion on BN254 by reduction to one GT discrete logarithm
plus a charged, deterministic conversion: recover x = log_g z with
the STNFS attack of the companion `bn254-gt-dlp` package, then output
P = [x]P0, Q = Q0, so e(P, Q) = z.

**Claimed:** log2(W) = **88.09** Yukon units (expected total
computation of the gated procedure, E[R] = 2^102.38), success
probability p = **0.502** (the gated DLP's; the conversion is
deterministic), submitted value **2^-38.91**, max RSS bound 2^70 GB.
Conversion work charged separately: 31,063,752 instructions (one G1
scalar multiplication at 1,063,752 + one pairing verification at a
30,000,000-instruction cap), executed inside the gated procedure —
it does not move the total at the reported precision.

Stated plainly: above the organizers' 87.4 import baseline; a
first-result claim on an empty board.

## Files

- `submission.json` — claims and experiments (version 1 format).
- `proof.md` — conversion derivation followed by the full GT-DLP
  calculation it builds on.
- `workmodel.py` — the shared executable cost model (prints the DLP
  ledger, the Step-0 run gate, and the conversion line).
- `run.sh` — runs the cost model.

## Run

```sh
./run.sh            # or: python3 workmodel.py
```
