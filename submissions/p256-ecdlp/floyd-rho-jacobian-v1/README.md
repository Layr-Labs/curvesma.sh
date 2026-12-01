# p256-ecdlp: floyd-rho-jacobian-v1

First substantive claim for `p256-ecdlp` (previously an unscored template
with no qualified baseline). Generic Pollard's-rho attack: a `k=20`-entry
r-adding walk in Jacobian coordinates with Floyd slow/fast-pointer cycle
detection (no base-field inversion in the main loop, `O(1)` memory).

Read `proof.md` for the full construction, the word-operation ledger
(reusing this repository's own generic 256-bit-field instruction bounds from
`submissions/secp256k1-ecdlp/proof.md`, applied to P-256's `a=-3` curve
where relevant), the disclosed random-mapping success heuristic, and the
final computation/preprocessing/memory bounds. `experiment.py` is a toy
logic check only (small `Z_n`, not the production curve).

Claimed score: `time_log2 = 140.889944` (`2^140.889944` target-group-
operation equivalents), success probability `>= 0.54`, memory
`2^16.062047` bytes, preprocessing `2^25.435996`, nonuniform advice `0`
bytes.
