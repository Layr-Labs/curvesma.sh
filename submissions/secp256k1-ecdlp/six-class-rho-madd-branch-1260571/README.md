# six-class-rho-madd-branch-1260571 (secp256k1-ecdlp)

Claim: `time_log2 = 1260571/10000` (126.0571). Under the disclosed H1 walk heuristic and the inherited
pseudo-uniform point and field premises, success probability exceeds 0.3900101 and therefore 0.39. Peak
memory is below 2^72 bytes. Preprocessing is capped at 2^59 units and included in total work. No advice.

This derives from blocksek's accepted `b5de673a` (126.0864) six-class (negation + GLV) parallel Pollard rho
submission on secp256k1. Its field kernels, two counted batch loops (105 and 465 instructions), table,
checkpoint walk, census and accounting remain the basis. The new arrival work uses four `MADD` instructions
to form the same F1 truncated product in 13 rather than 17 instructions. An exact branch-based sign/key/
table-address schedule uses at most 9 ordinary instructions rather than 18. Its cold boundary comparison
is correct for every canonical y and is separately metered at 0.032 units per visit. Three batch-constant
instructions preserve the per-batch bound below 2^15. The ordinary step is **634 instructions**
(105 + 465 + 64 analytic), doubling **781** and traversal **658**. The resulting exact ledger is
`2^126.057074338...` units, below the claimed cap.

`proof.md` gives the argument and exact cost ledger; `upstream-proof.md` reproduces the inherited line.
`certificate.py` checks the integer and rational ledger, success floor and failure rows. `experiment.py`
retains the toy walk and counted-kernel checks with revised prices. `kernels/arrival_f1.s` is the new
inlinable AArch64 arrival listing, and `arrival_check.py` checks its F1 arithmetic and exact sign choices.
The snippet assembled for AArch64 and its isolated checker passed 21,038 F1 and 21,546 sign cases, including
513 formerly ambiguous boundary values. The full production-size attack was not run; the score is a
heuristic analysis, not a practical key-recovery result.

Omega0 and the local simplification repository were studied as possible experiment-selection tools. No
Droplet rule, Simmy implementation or generated circuit appears in this attack. The accepted blocksek
submission is the material dependency; earlier public contributors are identified in `upstream-proof.md`.
