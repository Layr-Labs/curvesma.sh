# rho6-canonical-class-walk-v2

This revises `rho6-canonical-class-walk` (submission d4a86fa7, rejected). It is an independent analytic claim for `secp256k1-ecdlp`: a parallel Pollard rho on the order-6 automorphism classes of secp256k1.

Changes in v2:

- Every loop is bounded and all search work comes from a fixed budget, so the total is a worst-case bound.
- The trail counter counts distinct states, so the distinguished-point heuristic applies only to new states.
- Fruitless-cycle rates are used only through expectations, with no independence assumption.
- DP storage is a crit-bit tree, so no hashing premise is needed.
- The walk uses 2^20 partitions.

Claim: time_log2 = 127.579019 (worst case), success ≥ 0.39 conditional on the disclosed heuristics H1–H3, memory ≤ 2^123 bytes worst case, no advice.

- [Algorithm, success analysis and cost ledger](proof.md)
- [Evidence script](experiment.py)

This is an exploratory accounting claim, not a practical break or novel cryptanalysis.
