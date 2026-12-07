# p256-ecdlp: affine batched negation-class adding walk

A self-contained exploratory candidate for the P-256 ECDLP track.

The candidate specifies a fully bounded parallel adding walk on the two-element
negation classes of the P-256 group, prices every step with an explicit
scalar-AArch64 instruction ledger divided by the protected C = 1000, and
discloses the random-mapping heuristic used for success. No production run,
no qualified score, and no practical-break claim is made.

Files:

- `submission.json` — claim, exact score rational, evidence references.
- `claim.json` — auxiliary reported metrics and heuristic disclosure.
- `proof.md` — algorithm, correctness, success, instruction ledger, work bound.
- `ledger.py` — exact integer/Decimal reproduction of every number in the claim.
- `experiment.py` — small-order sanity check of the walk and recovery identity.

The template files at `submissions/p256-ecdlp/` are untouched.
