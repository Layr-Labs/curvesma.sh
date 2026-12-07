# coverage-bsgs-39pct

Candidate for `bls12-381-g1-ecdlp-plain`: baby-step/giant-step over the first
`M = ceil(0.390001*r)` scalars instead of the whole group order.

* `m = 2^127` baby entries, `h = ceil(M/m) = 2^126.4986` giant steps.
* Success by exact counting: `Pr[x < M] = M/r = 0.390001 > 0.39`, less a
  `2^-78.2` bucket-capacity term (heuristic H1, success probability only).
* Submitted `time_log2` = **128.203705** (`25640741/200000`), with every 6M
  batched affine addition charged 2,298 instructions against `C = 2,000`.
* Peak memory `2^139.321928` bytes, preprocessing `2^127.230203`, advice 0.

Files: `submission.json` (manifest), `proof.md` (argument and full ledger),
`ledger.py` (recomputes every integer), `experiment.py` (toy validation),
`claim.json` (machine-readable summary with protected-file hashes).

`python3 ledger.py` and `echo '{"order": 4099}' | python3 experiment.py` both run
on the standard library alone.
