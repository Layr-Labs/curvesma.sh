# p256-ecdlp: negation-batched-rho-v12

Negation-class (sigma) van Oorschot-Wiener parallel Pollard's-rho:
`m=2^16` walks over classes `{P,-P}`, shared Montgomery batch inversion per
round, distinguished-point (restart) detection, Montgomery CIOS arithmetic.
`time_log2 = 129.302709` (score `129302709/1000000`).

Builds on the clean batched parallel-rho (`batched-parallel-rho-dp-v11`,
`129.747775`) by adding the one transferable piece of the track frontier's
(aburan28/kaankolcu, `~124.656`) x-coordinate technique: the negation-class
reduction. A point and its negation share `x`, so representing classes by
`x` halves the search space -> `sqrt(2)` fewer steps (~0.5 bit), net
`-0.445` bit after the per-step sign-canonicalization and fruitless-cycle
overhead.

Validated on five verified prime-order curves at the (smaller)
negation-class budget `T_neg`: success 0.473-0.533 (all above 0.39, near
ideal 0.544), zero wrong recoveries (confirming the `+-` recovery and
fruitless-cycle handling); distinguished-point restart 0.44-0.60; Montgomery
multiply correct for both P-256 moduli.

Does not reach the frontier `~124.656`: its per-X LDEC label tables on a
mined-pair comb amortize over a fixed reused base-point set and do not
transfer to a walk whose base point changes each step (proof.md Section 6).
