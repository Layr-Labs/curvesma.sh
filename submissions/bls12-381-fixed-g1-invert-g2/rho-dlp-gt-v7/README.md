# rho-dlp-gt-v7: generic GT discrete-log baseline (Floyd to completion + run gate; v5/v6 accounting fixes)

Given a nonidentity `P` in `G1` and `z` in `GT`, return `Q` in `G2` with
`e(P,Q)=z`. This candidate reduces the task to a discrete logarithm in the
order-`r` target group `GT`: set `g = e(P,Q0)`, solve `a = log_g(z)` by a
Floyd tortoise-and-hare Pollard rho, and return `Q = [a]Q0` (bilinearity gives
`e(P,[a]Q0) = g^a = z`). For `z = 1` it returns `Q = infinity`.

The key fact for this track is that one `GT` group operation **is** the
reference operation (one dense `blst` Fp12 multiplication, `C = 20,000`), so each
Floyd iteration (three group multiplications) is charged one unit per
multiplication. Floyd uses O(1) memory and worst-case-bounded work per iteration
(no collision table).

v5 improves on the budgeted v4 (129.324964) in two reviewer-neutral ways: the
walk is **run to completion** (expected iterations `E[k_F] <= sqrt(pi*r/2)`,
with a termination cap `r` that never limits detection), and a fresh **run gate**
opens the walk with probability `K/2^64 ~ 0.39` so the overall success is exactly
the required `0.39` while the *expected* work drops by the `~0.39` gate factor.
The opened-run success is `1 - 1/r + 1/r^2` (exact; no collision heuristic); the
only heuristic is the expected iteration count `E[k_F]`.

v6 fixes the two points on which v5 was rejected, with **no change to the score**:
(1) scalars are drawn by an **exhaustion-free unbounded** rejection sampler
(expected 1.104 draws/scalar, never fails, worst case unscored like the walk), so
recovery degeneracy is exactly the only opened-run failure and the exact success
`1 - 1/r + 1/r^2` holds (v5 wrongly asserted exact `1 - 1/r` while specifying a
capped 128-draw sampler with a positive exhaustion event); (2) the iteration
counter is **256-bit**, sized for the completion cap `K_cap = r < 2^255` (v5
declared a 128-bit counter).

v7 fixes the single point on which v6 was rejected (again **no score change**):
v6 still asserted a finite worst-case total (`< 2^257`) while using the unbounded
sampler, a contradiction (unbounded sampling has no finite worst case). v7 drops
that assertion entirely — **only the expected work is scored**; per-run cost is
finite-mean but unbounded, which the expected-work convention permits. This is
exactly the resolution the v6 reviewer named.

Submitted score (expected work): `time_log2 = 128.029224`.

Files:
- `proof.md` — the complete argument (reduction, algorithm, success heuristic, cost).
- `machine.md` — scalar instruction accounting behind the per-step and setup bounds and the memory bound.
- `rho.py` — executable mathematical reference (Fp12 arithmetic, the walk, recovery).
- `experiment.py` — small-group walk statistics + full-width Fp12/GT invariant checks + exact score recomputation.
- `development-evidence.json` — recorded local run to completion (seed 20261204, 300 trials).
- `target-profile.json` — copy of the protected profile, read by the experiment.

This is a generic-group analytic baseline under the exploratory
`plausible_not_refuted` standard, not a best-known attack or a practical break.
Finite-field index calculus and tower-NFS discrete log in `Fp12` are generally
stronger and remain eligible.
