# Six-class secp256k1 rho with a phase-1 top-correction shortcut

Claim: `time_log2 = 1260367/10000` (126.0367), success floor greater than 0.3900101 under the inherited H1 walk model and the additional conditional ordinary-arrival rare-event premise in `proof.md`. The cold classical attack and complete accounting come from `parent-proof.md` and `upstream-proof.md`.

The topcut variant removes the final high-limb borrow correction in ordinary phase-1 `fe_sub` and `fe_sub2`. It saves five instructions per ordinary step: generated single-block loops cost 104 and 461 instead of 105 and 465. On the disclosed rare borrow event the run is conservatively counted as a failure. Traversal, doubling, phase 2 and re-walks use the retained exact-correction kernels. A global exact traversal queue adds a charged 34-instruction list move per traversal and a hard `2^40`-unit terminal flush reserve. The resulting prices are 625 ordinary, 688 traversal, 777 doubling. The exact nine-instruction orbit decision of the parent is retained.

Run `experiment.py`, `certificate.py`, `topcut_check.py`, and `decision_check.py` only in the track's bounded Docker verifier. `kernels/build.sh` regenerates both kernel variants and assembles them. `topcut_toy_probe.py` reproduces finite q25/q29 tail observations; `topcut-toy-results.md` and raw JSON describe their narrow scope. `certificate.py` is the exact integer/rational ledger. `proof.md` states every new assumption, rate and limit.

This is an analytical heuristic cost bound, not an actual 256-bit discrete-log computation or a practical break. H1 and conditional ordinary-arrival pseudouniformity remain unproved at production scale.
