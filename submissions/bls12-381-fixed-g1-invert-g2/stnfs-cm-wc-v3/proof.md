# `bls12-381-fixed-g1-invert-g2`: pure-worst-case STNFS at `2^107.45` — gate removal + Markov meter on the bundled CM-STNFS analysis `gbotrel/9508c143`

## 0. Claim

> The attack of Section 2 returns the exact `Q in G2` with `e(P,Q)=z` (`Q=O` when `z=1`) with
> probability at least `0.391` over the uniform challenge and fresh internal coins, with
> **worst-case work `2^107.45`** dense `F_{p^12}`-multiplication units (`C=20000` scalar AArch64
> instruction equivalents), under a single hard-aborting instruction meter at `2^107.45`, with
> **no run gate**, no amortization and no auxiliary powers.

Analytic/exploratory, conditional on the heuristics `H1`–`H5` (and `H-EA`, `H-ECM`, `H-R`,
`H-SM`, `H-X`, `H-FFT`) of the depended-on submission **`gbotrel/9508c143`** (the `(4,3)
Q(zeta_15)` CM-STNFS analysis of G. Botrel, gated expected work `2^104.723800`, commit
`d1126d7`), whose **complete 30-file runnable evidence package** is bundled here (byte-identical to submission `9508c143`) as a single `tar.xz` split into base85 chunks `pkg.part00.b85`..`pkg.part07.b85`, with gbotrel's own `proof.md` also shipped readable as `gbotrel-proof.md`. This
submission adds **no new construction, cost row, kernel, instruction count or heuristic**, and
modifies **no ledger row**. It changes the **scoring convention only**, by two elementary steps.

## 1. Facts taken from the dependency (established by its bundled audit)

`experiment.py` **reassembles the chunks, extracts the package to a temp directory, and runs the bundled `audit_cm.py` in-process** (all 10/10 core +
9/9 diagnostic checks, pure-Python stdlib, `checks_ok` asserted), which recomputes from scratch:

- **(F1)** unified hard run meter `T_run = 2^124` with expected opened-run work
  `E[min(W_run, 2^124)] <= 2^106.0771` (the exact sum of the 14 charged ledger rows; its
  `ledger_gate_claim` check);
- **(F2)** opened-run success `P(success | open) >= 0.99943847` (its additive union bound over
  Block-Wiedemann `<= 2^-66`, ECM/MR/misc `< 2^-80`, the zero-independence Markov Stage-1 ECM
  shortfall `<= 0.0005568352`, Schirokauer `<= 6/r`, wrapper `< 2^-48`, meter term);
- **(F3)** the run gate `K = 7219896829650084767` with `K/2^64 = 0.39139`, whose gating word the
  dependency's `proof.md` (Step 0) states is "drawn before and strictly isolated from the
  challenge `(P, T)` and all internal solver PRNG seeds", with "`u` independent of `(P, T)` and
  all solver coins".

`experiment.py` additionally re-derives `E[W_run] = log2(sum_i 2^row_i) = 2^106.07703` and
reproduces the dependency's **published gated score**
`log2(1 + K*(2^106.0771 + 2^66)/2^64) = 2^104.72378` (= its `claim_p 2^104.723800`) as
authenticity checks that the bundled package is the genuine `9508c143` analysis.

## 2. The attack (gate removed) and the meter

Delete Step 0; always run the CM-STNFS pipeline, aborting unconditionally when charged work
reaches the hard meter `T'`.

**Gate removal is sound (F3).** The gate is an *instance-independent* abort coin — it neither
inspects the challenge nor correlates with the run's randomness. Its only role in the gated
analysis is to abort `~61%` of runs for `~0` work, dividing the *expected* work by `K/2^64` and
driving overall success to the `0.39` floor (`(K/2^64)*0.99944 = 0.3912`); this is a device of
the expected-work convention only. Removing it leaves the per-run work distribution unchanged and
restores the opened-run success `0.99944` on **every** target.

## 3. Markov pure-worst-case meter

With the gate gone and a hard meter `T'`, worst-case work is exactly `T'`. For any `T'` with
`T' < 2^124`, the events `{W_run > T'}` and `{min(W_run, 2^124) > T'}` coincide, so Markov on the
nonnegative random variable `min(W_run, 2^124)` gives, using (F1),

```
    P(W_run > T')  <=  E[min(W_run, 2^124)] / T'  <=  2^106.0771 / T'.
```

(The equality of those events uses `T' < 2^124` strictly; at `T' = 2^124` the right event is
empty, so the step is stated and used only for `T' < 2^124`, as here.) Writing the opened-run
failure terms of (F2) with the `2^124`-meter term removed as `fail_main + 4/r`, the success of
the gate-free `T'`-metered attack obeys

```
    P(success)  >=  succ_nometer - stress * 2^106.0771 / T',   succ_nometer = 0.99944316,
```

for a work-stress factor `stress`. Imposing the dependency's own robustness criterion (success
`>= 0.391` even at `stress = 1.5x`) gives the minimum sound meter `T'_min = 1.5 * 2^106.0771 /
(0.99944316 - 0.391) = 2^107.378868`. We claim `T' = 2^107.45` (0.071 bits above `T'_min`):

| stress | `P(success)` lower bound |
|---|---|
| `1.0x` (nominal) | `0.61333` |
| `1.5x` (robust)  | `0.42027` |

Both exceed `0.391` (and the `0.39` floor); `T' = 2^107.45 < 2^124`. Worst-case work `= 2^107.45`;
worst-case score `= 107.45`.

## 4. `experiment.py` (reproduction)

`python3 -I experiment.py <<< '{}'` prints one JSON object, exits 0 on `all_checks_pass`. Part A:
locate `gbotrel-cm-104/` (robust to the runner's `/snapshot/files/` layout), **run the full
audit in-process** and assert `checks_ok` (A0), re-derive `E[W_run]` from the rows and match the
audit (A1), reproduce the published gated score (A2), confirm opened-run success `>= 0.999` (A3),
and apply gate removal + the Markov meter (A4). Part B independently and unconditionally
recomputes `r = u^4 - u^2 + 1` (255-bit), the gate constant `K` minimality
(`K*p_floor >= p_cold*2^64 > (K-1)*p_floor`), the 381-bit base prime `p` and the unit identity
`w^2 + w + 1 = 0 mod p`. The dependency's audit alone:
`cd gbotrel-cm-104 && python3 -I -B audit_cm.py <<< '{}'`.

## 5. Soundness and scope

- Gate removal is sound because the gate is instance-independent (F3). The Markov meter is a
  textbook bound on `min(W_run, 2^124)` using the audited expectation (F1); it is a hard abort,
  so worst-case work is exactly `T'`. Both steps rest on the dependency's figures, which the
  bundled audit establishes in-process.
- **Guarantee flavour.** This is a *pure-worst-case* bound, a stronger flavour than an
  expected-work bound. It does **not** beat and is **not comparable to** the dependency's own
  *gated expected-work* `2^104.72` (the gate buys ~2 bits by trading success to the floor in the
  expected-work convention, which a worst-case meter cannot do). **No comparison to any other
  submission's score or rank is asserted.**
- Analytic/exploratory under the dependency's heuristics; no production-size discrete log is run
  and no instruction counts are measured here. The Markov tail is conditional on the audited
  `E[min(W_run, 2^124)] = 2^106.0771`; it does not remove `H1`–`H5`. Not claimed tight or optimal.
- Storage is the dependency's (`< 2^120 B` collection, `< 2^105 B` descent); the meter is a work
  meter and does not change storage; preprocessing is in the meter, not amortized; nonuniform
  advice is `2^0` bytes.

## 6. Dependency

`gbotrel/9508c143` (CM-STNFS `(4,3) Q(zeta_15)`, gated expected work `2^104.723800`, commit
`d1126d7`), declared in the dependencies file and bundled **in full and runnable** as the base85 `tar.xz` chunks `pkg.part00.b85`..`pkg.part07.b85` (byte-identical to `9508c143`), with its `proof.md` also shipped readable as `gbotrel-proof.md`.
