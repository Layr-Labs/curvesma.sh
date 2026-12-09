# Six-class secp256k1 rho with a nine-instruction orbit decision

Claim: `time_log2 = 1260480/10000` (126.0480), success floor greater than 0.3900101 under the inherited H1 heuristic. The cold classical attack and complete accounting come from `parent-proof.md` and `upstream-proof.md`; `proof.md` gives the exact four-instruction canonical-index decision cut, revised 630-instruction ordinary price and work ledger. The decision does not add a statistical assumption.

Run the declared `experiment.py` only in the track's bounded Docker verifier. `certificate.py` is a standalone exact integer/rational ledger; `decision_check.py` interprets `kernels/decision9.s` on boundary and randomized triples. The two AArch64 batch loops and their interpreter checks are unchanged from the parent package. The parent certificate is included for review of the inherited ledger.

The result is an analytical heuristic cost bound, not an actual 256-bit discrete-log computation or a practical break. It depends on H1 and the inherited pseudo-uniform rare-event estimates, all disclosed in the proof files.
