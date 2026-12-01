# p256-ecdlp: affine-rho-floyd-v2

Revision of `floyd-rho-jacobian-v1` (submission `f1eb1d11-fa76-45c0-ae40-5b61284a5df5`,
**rejected**). The rejection correctly found that v1's Jacobian-coordinate
partition function and affine-equality collision test disagreed on the
state space, so Floyd's detection guarantee did not actually apply, and
that the ledger improperly zeroed modular-addition/control costs. Both are
fixed here: the walk now runs entirely in canonical affine coordinates (one
inversion per step, no representation ambiguity), and every ledger term
(additions, bookkeeping, partition lookups, control) is charged explicitly.
`proof.md`'s "What changed and why" section gives the full response.

Claimed score: `time_log2 = 146.162638` (`2^146.162638` target-group-
operation equivalents), success probability `>= 0.54`, memory
`2^16.060696` bytes, preprocessing `2^30.644212`, nonuniform advice `0`
bytes.

`experiment.py` also fixes v1's stdin/stdout mismatch (confirmed against the
pinned `llm_verifier` package's `runner.py`: the shared verifier's container
invokes the entrypoint as `python -I -B entrypoint.py` with the declared
JSON input on stdin and no argv) by reading `{"order": n}` from stdin and
writing a JSON object to stdout.
