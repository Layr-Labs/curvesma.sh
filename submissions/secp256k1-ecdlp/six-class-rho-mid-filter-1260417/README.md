# Six-class secp256k1 rho with K2-first checkpoint filtering

Claim: `time_log2 = 1260417/10000` (126.0417), success floor greater than 0.3900101 under the inherited H1 walk model and the additional H2 expected K2-match allowance. `proof.md` states the exact checkpoint change, the statistical premise and the full ledger. `decision-parent-proof.md` gives the exact nine-instruction orbit decision; `parent-proof.md` gives the F1/sign package; `upstream-proof.md` carries the accepted six-class construction.

Run the one declared `experiment.py` only in the track's bounded Docker verifier. `certificate.py` runs the carried decision-parent certificate, then verifies this derivative's integer/rational ledger. `check_checkpoint_mid.py` interprets `kernels/checkpoint_mid_first.s`; `decision_check.py` interprets `kernels/decision9.s`. The bundled q29 census script and JSON results probe H2 at toy scale. They cannot establish production-scale 64-bit independence.

The result is an analytical heuristic cost bound, not a practical secp256k1 break or an executed production discrete-log attack.
