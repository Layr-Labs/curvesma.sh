# coverage-bsgs-39pct-v2

Revision of `../coverage-bsgs-39pct`, which was rejected. Baby-step/giant-step
over the first `M = ceil(0.390001*r)` scalars.

* `m = 2^127` baby entries, `h = ceil(M/m) = 2^126.4986` giant steps.
* Success by exact counting: `M/r = 0.390001`, times `(1 - 2^-78.2)` for the
  keyed-index capacity premise H1.
* Submitted `time_log2` = **128.447362** (`64102381/500000`), every 6M batched
  affine addition charged 2,298 instructions against `C = 2,000`.
* Peak memory `2^139.326430` bytes, preprocessing `2^127.508936`, advice 0.

Fixes over the rejected candidate:

1. All declared logarithms round **up**; none is a downward-rounded bound.
2. The `2^128` bucket-counter clear (`2^130` instructions) and the counter
   storage (`2^131` bytes) are charged.
3. The bucket index is keyed SipHash-1-3, not a multiplicative fold.
   Multiplication by an odd constant only permutes bucket labels, so the old
   index was seed-invariant; `experiment.py` now demonstrates that invariance
   and the keyed variation side by side.

Files: `submission.json`, `proof.md`, `ledger.py` (recomputes every integer),
`experiment.py` (toy validation and seed behaviour), `claim.json`.

```
python3 ledger.py
echo '{"order": 4099}' | python3 experiment.py
```
