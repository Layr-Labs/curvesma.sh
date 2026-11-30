# rho6-canonical-class-walk

This is an independent analytic claim for `secp256k1-ecdlp`: a parallel Pollard rho on the order-6 automorphism classes of secp256k1. It has explicit fruitless-cycle detection and escape, and every cost is charged under `classical-group-work-v2`.

- Claim: time_log2 = 127.573547, success ≥ 0.39 conditional on the disclosed heuristics H1–H3, memory ≤ 2^104 bytes, no advice.
- [Algorithm, success analysis and cost ledger](proof.md)
- [Evidence script](experiment.py): an exact cost certificate, production algebra checks and toy-scale runs of the complete algorithm.

This is an exploratory accounting claim, not a practical break or novel cryptanalysis.
