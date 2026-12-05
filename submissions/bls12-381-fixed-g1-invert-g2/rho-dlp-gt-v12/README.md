# rho-dlp-gt-v12: generic GT discrete-log baseline (pure total-work budgeted Floyd, c=1.05)

Given a nonidentity `P` in `G1` and `z` in `GT`, return `Q` in `G2` with
`e(P,Q)=z`. This candidate reduces the task to a discrete logarithm in the
order-`r` target group `GT`: set `g = e(P,Q0)`, solve `a = log_g(z)` by a
Floyd tortoise-and-hare Pollard rho, and return `Q = [a]Q0` (bilinearity gives
`e(P,[a]Q0) = g^a = z`). For `z = 1` it returns `Q = infinity`.

The key fact for this track is that one `GT` group operation **is** the
reference operation (one dense `blst` Fp12 multiplication, `C = 20,000`), so the
`~1.05*sqrt(r)` Floyd iterations (three group multiplications each) are charged
one unit per multiplication. The scored quantity is the **total worst-case**
computation (no run gate, no expected-work averaging). Floyd uses O(1) memory and
worst-case-bounded work per iteration (no collision table).

**Success framing (corrected from v10, formula fixed from v11).** v10 was rejected for asserting a
rigorous birthday-tail inequality `P(T>t) <= exp(-t(t+1)/2r)` that is structurally
false for an `L`-adding walk (its early-step tail is heavier than a true random
function's). v11 corrected the framing but mis-stated the illustrative deviation
formula as `P(T>2)=1-3/r+2*sum_j(n_j/r)^2` (missing a `1/r` factor, so `>1`);
v12 uses the correct `P(T>2)=1-3/r+(2/r)*sum_j(n_j/r)^2`. v12 does **not** claim
any tail inequality. Two parts remain
rigorous: detection whenever `T = mu+lambda <= K`, and the exact `1/r` recovery
non-degeneracy for a detection at `k_F <= K < r`. The probability that Floyd
detects within `K` is justified as a disclosed random-map **approximation**
(`~1-exp(-K^2/2r) ~ 0.42` at `c=1.05`) **plus direct measurement**: `experiment.py`
measures the actual Floyd success at the production budget and observes
`0.54-0.57` across three group sizes, flat and well above `0.39`. The declared
exploratory success estimate is `0.42` (conservative; a heuristic,
experiment-supported estimate, not a proven lower bound).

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
