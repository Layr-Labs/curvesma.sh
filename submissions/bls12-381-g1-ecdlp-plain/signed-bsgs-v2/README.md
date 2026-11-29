# bls12-381-g1-ecdlp-plain: signed-window deterministic BSGS (v2)

Revises `../signed-bsgs-v1` (left in place, add-only; no longer selected),
which was rejected for a single, specific gap: it charged the addressing
tree's routing *instructions* but not the tree's own per-node *storage* in
the peak-memory bound, which the reviewer correctly identified as
proportional to the (~2^128) node count rather than lower-order. This
version keeps the construction, the success argument, and the entire
time/preprocessing ledger unchanged, and fixes only `memory_log2_bytes`
(134.906891 → 145.001321) by explicitly charging both addressing trees'
processor storage. See `proof.md`'s `Memory` section for the corrected
derivation.

Given `T=[x]P0` in BLS12-381 G1, recover `x` using a deterministic,
negation-keyed baby-step/giant-step construction with `m = h = 2^127`. The
signed window's coverage (`h*(2m-1) ≈ 1.104 * r`) exceeds the group order,
so every scalar is recovered with probability exactly 1 — no heuristic,
no partial-coverage argument, no amplification.

- `submission.json` — the claim statement, exact rational score, and the
  declared toy experiment.
- `claim.json` — structured claim fields and SHA-256 bindings to the
  protected target profile and cost model.
- `proof.md` — the full construction, success argument, and cost ledger
  (time/preprocessing unchanged from v1; memory corrected).
- `experiment.py` — unchanged from v1: a toy, non-production check of the
  signed-window tiling/uniqueness/disambiguation logic on small additive
  groups `Z/nZ`.

This is a conservative generic accounting control, not a best-known
attack: it does not use Pollard's rho, any curve automorphism, batched
field inversion, or the pairing transfer to GT that `rules.md` permits.
`proof.md` discusses why those routes were not attempted here, including a
caution (from this repository's own prior research on the sibling
`bls12-381-fixed-g1-invert-g2` track) about a rank-premise soundness gap in
the STNFS-based GT-transfer approach that would need to be re-derived and
honestly priced before relying on it.
