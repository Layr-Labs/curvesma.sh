# rho-dlp-gt-v10: generic GT discrete-log baseline (pure total-work budgeted Floyd, c=1.05)

Given a nonidentity `P` in `G1` and `z` in `GT`, return `Q` in `G2` with
`e(P,Q)=z`. This candidate reduces the task to a discrete logarithm in the
order-`r` target group `GT`: set `g = e(P,Q0)`, solve `a = log_g(z)` by a
Floyd tortoise-and-hare Pollard rho, and return `Q = [a]Q0` (bilinearity gives
`e(P,[a]Q0) = g^a = z`). For `z = 1` it returns `Q = infinity`.

The key fact for this track is that one `GT` group operation **is** the
reference operation (one dense `blst` Fp12 multiplication, `C = 20,000`), so the
`~1.05*sqrt(r)` Floyd iterations (three group multiplications each) are charged
one unit per multiplication. Floyd uses O(1) memory and worst-case-bounded work
per iteration (no collision table).

Submitted score: `time_log2 = 129.132319`.

Files:
- `proof.md` — the complete argument (reduction, algorithm, success heuristic, cost).
- `machine.md` — scalar instruction accounting behind the per-step and setup bounds and the memory bound.
- `rho.py` — executable mathematical reference (Fp12 arithmetic, the walk, recovery).
- `experiment.py` — small-group walk statistics + full-width Fp12/GT invariant checks + exact score recomputation.
- `development-evidence.json` — recorded local run (seed 20261204, 300 trials).
- `target-profile.json` — copy of the protected profile, read by the experiment.

This is a generic-group analytic baseline under the exploratory
`plausible_not_refuted` standard, not a best-known attack or a practical break.
Finite-field index calculus and tower-NFS discrete log in `Fp12` are generally
stronger and remain eligible.
