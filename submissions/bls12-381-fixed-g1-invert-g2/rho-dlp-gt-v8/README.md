# rho-dlp-gt-v8: generic GT discrete-log baseline (Floyd to completion + run gate; v5/v6/v7 accounting fixes)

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

This line improves on the budgeted v4 (129.324964) in two reviewer-neutral ways:
the walk is **run to completion** (expected iterations `E[k_F] <= sqrt(pi*r/2)`),
and a fresh **run gate** opens the walk with probability `K/2^64 ~ 0.39` so the
overall success is at least the required `0.39` while the *expected* work drops
by the `~0.39` gate factor. Success is a **lower bound** `>= (K/2^64)(1 - 2/r)
>= 0.39`, not an exact value.

The v5→v8 chain fixed three narrow accounting points the reviewer raised, each
with **no change to the score (128.029224)**:
- **v6** (fixing v5): scalars drawn by an **exhaustion-free unbounded** rejection
  sampler (expected 1.104 draws/scalar, never fails), removing v5's capped-sampler
  exhaustion event; iteration counter widened to **256-bit**.
- **v7** (fixing v6): dropped v6's self-contradictory finite worst-case total
  (`< 2^257`) — unbounded sampling has no finite worst case; **only expected work
  is scored**.
- **v8** (fixing v7): v7 claimed opened-run success *exactly* `1 - 1/r + 1/r^2`,
  but the degeneracy argument breaks at the single index `k_F = r` (counts sum to
  `r ≡ 0 mod r`). v8 **caps the walk at `K_cap = r - 1`**, so every *detected* run
  has `k_F <= r-1` and the degeneracy is exactly `1/r` unconditionally with **no
  `k_F = r` edge case**; the lone `k_F = r` configuration becomes a cap-hit
  (`⊆ {T = r}`, probability `<= 2^-r`), counted conservatively as failure. Success
  is then the clean lower bound `>= 1 - 1/r - 2^-r >= 1 - 2/r`, no exactness
  asserted.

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
