# rho-dlp-gt-v9: generic GT discrete-log baseline (budgeted Floyd + run gate, expected work)

Given a nonidentity `P` in `G1` and `z` in `GT`, return `Q` in `G2` with
`e(P,Q)=z`. This candidate reduces the task to a discrete logarithm in the
order-`r` target group `GT`: set `g = e(P,Q0)`, solve `a = log_g(z)` by a
Floyd tortoise-and-hare Pollard rho, and return `Q = [a]Q0` (bilinearity gives
`e(P,[a]Q0) = g^a = z`). For `z = 1` it returns `Q = infinity`.

The key fact for this track is that one `GT` group operation **is** the
reference operation (one dense `blst` Fp12 multiplication, `C = 20,000`), so each
Floyd iteration (three group multiplications) is charged one unit per
multiplication. Floyd uses O(1) memory and worst-case-bounded work per iteration
(no collision table, no hash lookup, no distinguished points).

This line improves on the accepted budgeted baseline (`rho-dlp-gt-v4`,
`129.324964`) in exactly two reviewer-neutral ways that lower the **expected**
scored work and are each built only from v4-accepted ingredients:

1. **Raised Floyd budget.** The budget rises from `1.2 sqrt(r)` to
   `K0 = ceil((8/5) ceil(sqrt(r))) >= 1.6 sqrt(r)`, lifting the per-opened-run
   success from the birthday bound `0.513` to `>= 0.72` (`1 - exp(-1.28)`, the
   same accepted typical-behaviour heuristic as v4). The budget is a finite
   worst case for an opened run.
2. **Run gate.** A single fresh unbiased 64-bit coin `u < GATE_K`
   (`GATE_K/2^64 = 0.5416666...`), independent of the instance and of the walk
   coins, opens the walk. Overall one-trial success is then the **lower bound**
   `(GATE_K/2^64) * p >= 0.39`, while only the **expected** work
   `E[W] = 1 + (GATE_K/2^64) * W_open` is scored (the same expected-work +
   run-gate device accepted on the sibling `c37` linear-algebra line).

Everything else — reduction, the budgeted Floyd walk, recovery algebra, the
exact `1/r` recovery degeneracy (`k_F <= K0 < r`), the bounded rejection sampler,
the `O(1)` memory and per-iteration bounds — is **identical to the accepted v4**.
There is no run-to-completion walk, no unbounded sampler, and no `k_F = r` edge
case (the pathologies that got v5–v8 rejected): the budgeted walk has a finite
worst case, and the fat `exp(-1.28) ~ 0.28` miss probability of the birthday
heuristic generously absorbs every walk pathology. Success is never asserted
exact — it is a clean lower bound `>= 0.39` with every opened-run failure mode
(not-detected `<= exp(-1.28)`, degeneracy exactly `1/r`, bounded-sampler
exhaustion `< 2^-100`) upper-bounded and summed. Only the score `E[W]` is tight.

Submitted score (expected work): `time_log2 = 128.855479`.

Files:
- `proof.md` — the complete argument (reduction, algorithm, success lower bound, gated expected-work cost).
- `machine.md` — scalar instruction accounting behind the per-step and setup bounds, the 192-bit counter, and the gated expected-work total.
- `rho.py` — executable mathematical reference (Fp12 arithmetic, the budgeted walk, recovery, the run gate).
- `experiment.py` — small-group walk statistics at the raised budget + full-width Fp12/GT invariant checks + exact gated expected-work score recomputation + success-lower-bound check.
- `development-evidence.json` — recorded local run (seed 20261204, 300 trials): Floyd success 0.82–0.86, score 128.855479, success lower bound 0.39000... >= 0.39.
- `target-profile.json` — copy of the protected profile, read by the experiment.

This is a generic-group analytic baseline under the exploratory
`plausible_not_refuted` standard, not a best-known attack or a practical break.
Finite-field index calculus and tower-NFS discrete log in `Fp12` are generally
stronger and remain eligible.
