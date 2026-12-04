# `bls12-381-fixed-g1-invert-g2`: a pure-worst-case STNFS bound at `2^107.45` by removing the instance-independent run gate from the CM-STNFS analysis `gbotrel/9508c143` and setting a Markov hard meter

## 0. Summary and what is and is not claimed

For the BLS12-381 fixed-`G1` pairing-inversion target (given a nonidentity `P in G1`
and `z in GT`, find `Q in G2` with `e(P,Q) = z`; `P` is the fixed challenge point, so the
task is one discrete logarithm in the order-`r` subgroup of `GT = F_{p^12}^*`), this
submission states a **pure-worst-case** work bound:

> The attack of Section 2 returns the exact `Q` with probability at least `0.391` over the
> uniform challenge and its fresh internal coins, with **worst-case work `2^107.45`** dense
> `F_{p^12}`-multiplication units (`C = 20000` scalar AArch64 instruction equivalents per
> dense `F_{p^12}` multiplication), under a single hard-aborting instruction meter at
> `2^107.45`, with no amortization, no auxiliary powers, and **no run gate**.

The claim is **analytic and exploratory**, conditional exactly on the heuristics `H1`–`H5`,
`H-EA`, `H-ECM`, `H-R`, `H-SM`, `H-X`, `H-FFT` of the depended-on submission
**`gbotrel/9508c143`** (the `(4,3) Q(zeta_15)` CM-STNFS analysis of G. Botrel, commit
`d1126d7`, cold-run expected work `2^104.723800` behind a randomized run gate). This
submission introduces **no new construction, no new cost row, no new kernel, no new
instruction count, and no new heuristic**. It changes the **scoring convention only**, by two
elementary and fully disclosed steps:

1. **Gate removal.** The dependency's Step-0 run gate is an *instance-independent* abort coin
   (its own `proof.md` states the gating word is "drawn before and strictly isolated from the
   challenge `(P, T)` and all internal solver PRNG seeds" and "`u` is independent of `(P, T)`
   and all solver coins"). Removing it yields a well-defined always-run attack with the same
   per-run work distribution and with opened-run success no longer multiplied down by the gate.
2. **Markov pure-worst-case meter.** The dependency establishes one unified hard-aborting run
   meter with expected opened-run work `E[min(W_run, 2^124)] <= 2^106.0771`. For any hard meter
   `T' <= 2^124`, Markov's inequality bounds the overflow probability `P(W_run > T') <=
   2^106.0771 / T'`. Setting `T' = 2^107.45` keeps overall success `>= 0.391` even at `1.5x`
   the modelled expected work (the dependency's own robustness criterion), with worst-case
   work `T'`.

It is **not** claimed that this bound is tight or optimal, nor that it improves on the
dependency's own gated expected-work score `2^104.72` (that is a different, weaker guarantee —
see Section 6). **No comparison to any other submission's score or rank is asserted.** The
only novel content is the gate-removal observation and the Markov worst-case recalibration;
everything about the construction and its per-run cost is the dependency's and is depended
upon, not re-derived here.

## 1. The depended-on construction (summarised; full detail in `gbotrel-cm-104/proof.md`)

`gbotrel/9508c143` is a special-tower NFS discrete-log analysis for `F_{p^12}` built over the
base field `H = Q(zeta_15)` (`Phi_15(y) = y^8 - y^7 + y^5 - y^4 + y^3 - y + 1`, monogenic
maximal order `Z[zeta_15]`, `h_K = 1`), with degree-`(4,3)` CM polynomial pair `g(x) =
x^3 - u*omega^2`, `f(x) = x^9 + (omega+1) x^6 + x^3 - omega` (`omega = y^5`), automorphism
group `Z/12Z`, smoothness bounds `B_f = 2^74.40`, `B_g = 2^74.76`, excess `exc = 0.44`. The
attack reduces the fixed-target pairing inversion to two individual `GT` logarithms via a
relation-collection / linear-algebra / individual-logarithm NFS pipeline; its full cost ledger
and all heuristics are in `gbotrel-cm-104/proof.md` and its complete in-sandbox audit (10/10
core + 9/9 diagnostic checks) is bundled **in full** in the depended-on submission
`9508c143` itself. Here only the ledger, the proof, the manifest and the audit source are
bundled under `gbotrel-cm-104/` (the full package is ~1 MB / 30 files and does not fit beside
this submission under the file-count and byte limits).

The ledger (`gbotrel-cm-104/cm_data.json`, the object the dependency's own
`unitdomain.load_pkg_tables` reads as `data["ledger"]`) charges 14 rows, in `log2`
dense-`F_{p^12}`-mul units:

| row | log2 units |
|---|---|
| relation_collection | 105.7001 |
| replay_a_tables | 102.5386 |
| linear_algebra | 102.0265 |
| both_individual_logs_exp | 102.2669 |
| ecm_split_expected | 99.6268 |
| matrix_generator | 95.7603 |
| canonical_a_and_sort | 86.0 |
| schirokauer_4col_crt | 84.0 |
| band_split | 83.5 |
| filtering_and_misc | 82.0 |
| factor_base_roots_ideals | 77.5 |
| pg_pf_product_trees | 76.0 |
| numerical_certificate | 50.0 |
| verification | 11.0 |

with `sum_i 2^row_i = 2^{106.0770}` (claimed `2^{106.0771}`), a unified hard run meter at
`T_run = 2^124`, a wrapper term `2^66`, a run gate constant `K = 7219896829650084767`
(`K / 2^64 = 0.39139`), opened-run success floor `p_floor = 0.999`, cold target `0.391`, and
the published gated score `claim_p = 2^104.723800`.

## 2. The attack after gate removal

The dependency's attack, with Step 0 deleted, is: on challenge `(P, z)`, always run the
CM-STNFS pipeline (relation collection, filtering, linear algebra, two individual logarithms,
unblinding), aborting unconditionally if total charged work reaches the hard meter `T'`.
Return the recovered `Q` on completion; report failure on meter abort or on any of the
disclosed internal failure events.

Two facts from the dependency, used verbatim:

- **(F1) Opened-run work.** `E[min(W_run, 2^124)] <= 2^106.0771` (the dependency's unified
  metered expected work, equal to the `log2` of the sum of its 14 ledger rows; its
  `audit_cm.py` check `ledger_gate_claim` recomputes this with 80-digit `Decimal`).
- **(F2) Opened-run success.** Conditional on `H1`–`H5` etc., `P(success | opened run) >=
  0.99943847` (the dependency's additive union bound over Block-Wiedemann `<= 2^-66`,
  ECM/MR/misc `< 2^-80`, the zero-independence Markov Stage-1 ECM collection shortfall
  `<= 0.0005568352`, Schirokauer `<= 6/r`, wrapper `< 2^-48`, and the meter term; see
  `gbotrel-cm-104/proof.md` Section 7).

**(F3) The gate is instance-independent.** The dependency's `proof.md` Section/Step 0 states
the 64-bit gating word `u` is "drawn before and strictly isolated from the challenge `(P, T)`
and all internal solver PRNG seeds" and "`u` is independent of `(P, T)` and all solver coins".
Hence the gate does **not** select instances: it neither inspects the challenge nor correlates
with the run's internal randomness. Its only effect in the gated analysis is to abort `~61%`
of runs for `~0` work so that the *expected* work is `(K/2^64)` times the opened-run expected
work — a device that is meaningful only in the expected-work convention and that drives
overall success down to the `0.39` floor (`(K/2^64) * 0.99944 = 0.3912`). Removing the gate
therefore leaves the per-run work distribution and the opened-run success **unchanged**, and
restores the full success `0.99944` on **every** target.

## 3. The Markov pure-worst-case meter

With the gate gone, the attack always runs and aborts at a hard meter `T'`. Its worst-case
work is exactly `T'`, so the worst-case score is `log2(T')`. The only effect of lowering `T'`
below the dependency's `2^124` is to convert more runs (those whose work would have exceeded
`T'`) into meter-abort failures. We bound that added failure mass by Markov.

For any `T' <= 2^124`, since `T' < 2^124` implies `{W_run > T'} = {min(W_run, 2^124) > T'}`,
Markov's inequality on the nonnegative random variable `min(W_run, 2^124)` gives, using (F1),

```
    P(W_run > T')  =  P(min(W_run, 2^124) > T')  <=  E[min(W_run, 2^124)] / T'  <=  2^106.0771 / T'.
```

Overall success of the gate-free, `T'`-metered attack is therefore at least the opened-run
success minus the meter-overflow mass. Writing the opened-run failure terms of (F2) without
the `2^124`-meter term as `fail_main + 4/r` (the Block-Wiedemann, ECM-shortfall, wrapper and
Schirokauer terms; the dropped term is the meter term we are replacing), the success of the
`T'`-metered attack obeys

```
    P(success)  >=  succ_nometer  -  P(W_run > T')  >=  succ_nometer  -  2^106.0771 / T',
    succ_nometer  =  1 - fail_main - 4/r  =  0.99944316.
```

**Robustness.** The dependency's own robustness criterion is that success stays above the
floor even if the true work is `1.5x` the modelled expectation. Replacing `E[min]` by
`1.5 * E[min]` in the Markov bound, the robust success is `succ_nometer - 1.5 * 2^106.0771 /
T'`. Requiring this to be at least the dependency's cold target `0.391` gives the minimum
sound meter

```
    T'_min  =  1.5 * 2^106.0771 / (0.99944316 - 0.391)  =  2^107.378868.
```

We set the claimed meter `T' = 2^107.45`, which sits `0.071` bits above `T'_min` and gives

| | nominal (`1.0x` work) | robust (`1.5x` work) |
|---|---|---|
| `P(W_run > T')` bound | `2^106.0771/2^107.45 = 0.3867` | `1.5 * 0.3867 = 0.5800` |
| `P(success)` lower bound | `0.61333` | `0.42027` |

Both exceed the `0.391` cold target (and hence the `0.39` track floor), and `T' = 2^107.45 <
2^124` so the Markov step is valid. The worst-case work is `T' = 2^107.45`; the worst-case
score is `log2(T') = 107.45`.

## 4. In-process reproduction (`experiment.py`)

`experiment.py` reads an ignored JSON object from stdin and prints one JSON object. It does
**not** substitute fixed ledger values:

- **Part A** locates the bundled authoritative ledger `gbotrel-cm-104/cm_data.json` (robustly,
  under both a local layout and the scoring runner's `/snapshot/files/` layout), loads
  `data["ledger"]`, and with 80-digit `Decimal`:
  - **(A1)** re-derives `E[W_run] = log2(sum_i 2^row_i) = 2^106.07703` over the 14 rows (the
    identical computation the dependency's `audit_cm.py` performs), confirming `<= 2^106.0771`;
  - **(A2)** reproduces the dependency's **published gated score**
    `log2(1 + K*(2^106.0771 + 2^66)/2^64) = 2^104.72378` from the ledger, matching its
    `claim_p = 2^104.723800` — an authenticity check that the bundled ledger is the genuine
    `9508c143` ledger and that the arithmetic agrees with the published `104.72`;
  - **(A3)** reproduces the opened-run success `0.99943914` from the disclosed additive failure
    terms;
  - **(A4)** applies gate removal + the Markov meter: computes `T'_min` at `1.0x` and `1.5x`
    stress, sets `T' = 2^107.45`, and verifies nominal success `0.61333`, robust success
    `0.42027` (both `>= 0.391`) and `T' < 2^124`.
- **Part B** independently and unconditionally recomputes the subgroup order
  `r = u^4 - u^2 + 1` (255 bits) from `u = -0xd201000000010000`, verifies the gate constant `K`
  is the least integer meeting the declared floor inequality
  `K*p_floor >= p_cold*2^64 > (K-1)*p_floor`, and checks the base-field prime `p` (381-bit,
  Miller-Rabin) and the unit identity `w^2 + w + 1 = 0 mod p` with
  `w = (u^3 - u^2 - u)(u+1)^{-1} mod p`.

The process prints `all_checks_pass: true` and exits 0 when every check holds. The
dependency's **full** audit (recomputing `E[W_run]` and the opened-run success from scratch in
pure-Python stdlib, all 10/10 core + 9/9 diagnostic checks) is run inside the depended-on
submission `9508c143` via `python3 -I -B audit_cm.py <<< '{}'`; its source is bundled here as
`gbotrel-cm-104/audit_cm.py` for inspection.

## 5. Soundness of the two steps

- **Gate removal is sound** because the gate is instance-independent (F3): deleting it
  produces a concrete alternative algorithm (always run) whose per-run work law is identical
  and whose success is the opened-run success on every target. Nothing about the NFS pipeline,
  its heuristics, its cost rows or its failure analysis changes. Gate removal can only raise
  the average work (you always pay instead of `39%` of the time) and raise the success — both
  harmless for a worst-case bound.
- **The Markov meter is sound** because `min(W_run, 2^124)` is a nonnegative random variable
  with the dependency's established expectation `2^106.0771`, and for `T' < 2^124` the event
  `{W_run > T'}` coincides with `{min(W_run, 2^124) > T'}`, so `P(W_run > T') <=
  2^106.0771/T'` is a textbook Markov bound. The meter is a hard abort, so worst-case work is
  exactly `T'`. This is the same metered-tail device the conservative pure-worst-case analyses
  on this target already use, applied here to the dependency's *unified* run meter rather than
  to a single phase.

Both steps rest on the dependency's figures (F1), (F2), (F3); this submission does not
re-derive them and depends on `9508c143` for them. The `H1`–`H5` heuristics are the
dependency's; no new heuristic is added.

## 6. Scope, limitations, and relationship to the gated score

- This is a **pure-worst-case** bound (hard meter `2^107.45`, success `>= 0.391` on every
  target), a *stronger flavour of guarantee* than an expected-work bound. It does **not** beat,
  and is not comparable to, the dependency's own **gated expected-work** score `2^104.72`:
  the gate buys roughly two bits precisely by trading success down to the floor in the
  expected-work convention, which a worst-case meter cannot do. The two numbers measure
  different things; no ranking between them is asserted.
- The bound is analytic/exploratory under the dependency's heuristics; **no production-size
  discrete log is executed and no instruction counts are measured here**. The per-run costs
  are the dependency's model outputs.
- The sole contribution is the gate-removal observation plus the single Markov worst-case
  recalibration. No new cost row, kernel, instruction count, heuristic or construction is
  introduced, and no individual ledger row is modified.
- Not claimed tight or optimal. Deeper constructions with lower per-run NFS cost, or tighter
  (non-Markov) tail control given a variance or distribution for `W_run`, would give lower
  worst-case meters and remain eligible.
- Storage is the dependency's (`< 2^120 B` during collection, `< 2^105 B` during descent);
  the meter is a work meter and does not change storage. Preprocessing is included in the
  meter and not amortized; nonuniform advice is `2^0` bytes.

## 7. Dependency

Depends on **`gbotrel/9508c143`** (CM-STNFS `(4,3) Q(zeta_15)`, gated expected work
`2^104.723800`, commit `d1126d7`), declared in `dependencies.json` and bundled for reference
under `gbotrel-cm-104/` (`cm_data.json` the authoritative ledger, `proof.md` the full
argument including the gate-independence statement and the Section-7 success derivation,
`submission.json` the manifest, `audit_cm.py` the audit source). The full runnable audit
package lives in that submission.
