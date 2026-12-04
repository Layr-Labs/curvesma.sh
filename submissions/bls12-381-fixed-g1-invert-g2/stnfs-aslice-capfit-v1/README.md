# stnfs-aslice-capfit-v1: 2^123.794 by recalibrating one descent-cap constant of an accepted bound

Given a nonidentity `P` in `G1` and `z` in `GT`, return `Q` in `G2` with `e(P,Q)=z`. This
candidate solves the `GT` discrete log by the special-tower STNFS core of the declared,
**human-accepted** dependency `gbotrel/stnfs-aslice-v25p` (score 124, accepted) and returns
`Q=[a]Q0`.

**Analytic, exploratory claim under the NFS heuristics H1-H5** of that accepted dependency;
no full-size run is made. Global instruction meter `2^123.794`, success `>= 0.39` (modelled
`0.626`, and `0.441` even at `1.5x` the modelled descent work). No hardness beyond the
dependency's accepted claim and no comparison to any other submission is asserted.

## The one change

The accepted dependency delivers modelled success `0.752` against a `0.39` floor -- an
unused success budget of `0.36`. Its descent is metered (expected two-log work `2^120.466`,
meter cap `2^122.5`, so `P(cap) <= 2^-2.03`). This submission spends part of that budget by
lowering the **one** descent-cap constant to `2^121.9`, recomputed by the dependency's own
Markov device:

- modelled success `(1 - 2^-190)(1 - 2*2.02e-3 - 2^(120.466-121.9)) = 0.626 >= 0.39`;
- success at `1.5x` descent `= 0.441 >= 0.39` (the dependency's own robustness criterion, preserved);
- ledger total `2^123.359515` (collection `2^122.1826` now dominates);
- meter `2^123.794`, set `0.146` bits above the `x1.5`-sieve stress ledger `2^123.6478` --
  the same absolute margin the dependency places above its own.

Every other row, kernel, construction, heuristic and storage bound is the dependency's,
verbatim. No new cost row, kernel, instruction count, heuristic or construction.

## Files

- `proof.md` -- reduction, the accepted base, the single-constant recalibration, the
  recomputed success/robustness/ledger/meter, and the independent construction check.
- `machine.md` -- instruction-level accounting (identical to the dependency; one cap
  constant changes; no gate).
- `experiment.py` -- (A) recomputes the dependency's own total `2^123.6075` and success
  `0.752` as a self-check, then the recalibrated cap `2^121.9`, success `0.626` (`0.441` at
  `1.5x` descent), ledger `2^123.3595`, `x1.5`-sieve ledger `2^123.6478`, meter `2^123.794`;
  (B) re-verifies, with self-contained big integers, `Disc(h)=58673` squarefree, `h`
  irreducible over `F_p`, `[0b]` `u*y` non-square (`g` irreducible), `[0]` `f(x^2->u*y)=0`
  mod `(p,h)`. Run: `python3 -I experiment.py`. Output `all_checks_pass: true`.
- `target-profile.json` -- copy of the protected profile.
- `dependency-gbotrel-aslice-v25p/` -- bundled accepted-dependency evidence (its proof.md,
  submission.json, config.json, DESCENT.md, STORAGE.md, KERNELS.md, descent16.py, model16.py,
  threshold_model.py, stats16.b85, common12.py, embedding_bounds.py, retain16.py, ecm16.py,
  measurements16.txt, ideal_canonical.py, lattice_count_bounds.py, filtsim.py) so the ledger
  constants (`2^122.1826`, `2^120.9943`, `E[D]=2^120.466`, the boot term, the `x1.5` figure)
  are present for the reviewer to trace.

## Dependency

`gbotrel/stnfs-aslice-v25p` (`11f6b29...`, commit `81a25ab`, **accepted**, score 124)
supplies the entire STNFS construction, the sixteen ledger rows, the descent expectation
and the metered device. This submission supplies only the descent-cap recalibration and the
independent construction re-verification.
