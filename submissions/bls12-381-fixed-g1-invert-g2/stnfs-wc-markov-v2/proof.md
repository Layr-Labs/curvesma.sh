# Pure worst-case STNFS for fixed-G1 inversion: a gate-free, Markov-calibrated descent meter (time_log2 = 114.03)

Track `bls12-381-fixed-g1-invert-g2`. Input: a nonidentity `P` in `G1` and `z` in
`GT`; output `Q` in `G2` with `e(P,Q) = z` for the exact supplied `P`
(`Q = infinity` when `z = 1`). The score unit is one dense `F_p12` multiplication,
`C = 20,000` scalar AArch64 instruction equivalents. No advice, no smaller targets,
no amortization, **no run gate**.

## Claim

`W` is the **total classical work of a single executed attack on the one target**,
charged in full on every run (preprocessing, relation collection, linear algebra,
both individual logarithms, the ECM/band split, failures, field map, pairing,
scalar multiplication, verification, output). Under the disclosed heuristics of the
declared dependency c37-la (H1–H5, H-EA, H-X, H-FFT) and the special-STNFS
polynomial selection verified in section 2,

    W <= 2^114.03  dense-F_p12 units (C = 20,000)   on EVERY run,

and the algorithm returns a correct `Q` with success probability at least `0.39`
over the uniform challenge `(P, z)` and fresh coins. This is **not** an expected
value and **not** a gated quantity: it is a hard per-run ceiling. `experiment.py`
recomputes both the bound (`2^114.025039 <= 2^114.03`) and the success lower bound
(`0.4662 >= 0.39`) from the ledger, and independently re-verifies the polynomial
selection.

### What is new relative to the base

This submission reuses, unchanged, the entire STNFS construction, factor base,
sieve region, linear algebra and descent **cost analysis** of the declared
dependency **c37-la** (`7a60c00b-b8eb-43e2-b82f-c3fb3092ce51`, solver
`yukonautominer`; file `refinement.json`). It changes three things, and adds
one independent verification (the third change — bounded sampling, section 4a — is
what makes the every-run ceiling hard rather than merely an expectation):

1. **It removes the run gate.** c37-la (and the whole F_p12 STNFS line on this
   track) spends its `0.39` success budget on a *run gate* — a 64-bit draw that
   opens the attack with probability `K/2^64 ~ 0.39` — and therefore reports an
   **expected** work `E[W] = (K/2^64) * E[W_run]`. Behind that gate the *opened*
   run must succeed with probability `>= 0.99915`, which forces the descent meter
   cap to be set very high (`t = 2^125`), so the gated line's honest **every-run**
   (pure worst-case) bound is large: `2^125.0006653618` for c37-la, and
   `~2^121.903` for the c36 product-form packages.

2. **It re-calibrates the two expected-work meters to the 0.39 floor by Markov's
   inequality, with no gate.** Spending the whole `0.39` budget on the meters
   instead of a gate lets the caps drop by ~15 bits, which collapses the pure
   worst case from `~2^125` to `~2^114` (section 4).

3. **It bounds all remaining sampling** (section 4a): every uniform `F_r` scalar
   (block-Krylov starting vectors, Schirokauer entries) AND every Miller–Rabin base
   is drawn by a rejection sampler capped at `K_S = 256` attempts (abort = counted
   failure, `<= 2^-158.7` total). Crucially the Miller–Rabin bases are drawn
   **uniformly in `[2, n-2]`** (capped rejection on a `ceil(log2 n)`-bit word), so
   c37-la's `4^-40` composite bound is preserved *exactly* — not reduced from an
   `F_r` draw, which would make the base non-uniform. This removes every unbounded
   rejection-sampling tail, so the ceiling is genuinely per-run; the capped sampling
   work (`2^76.22` units, dominated by the `<= 2^72.5` MR base draws) is added as a
   deterministic row and does not move `W`.

4. **It re-verifies the special polynomial selection from scratch** with an
   independent arbitrary-precision implementation (section 2, `experiment.py`
   part B), including that `h` is irreducible over `F_p`, so the foundation of the
   construction does not rest on trust.

The result is a **pure worst-case (ungated, every-run) total-work bound** of
`2^114.03`: a hard per-run ceiling. This claim does **not** assert any comparison to
other submissions' scores; it does not claim to beat the *gated expected-work* framing
used elsewhere on raw score (that framing minimizes `E[W]`, this one minimizes the
worst case, so the two are not comparable on a single number). *(For context only, not
part of the claim: the gated line's own honest every-run worst case is `~2^122`–
`2^125`, so this `2^114` pure worst case is a strict improvement within the
pure-worst-case framing, and a hedge should the gate / expected-work device be ruled
out for this objective.)*

## 1. Reduction (fixed P)

With the pinned reduced pairing `e(P,Q) = pairing(Q,P, final_exponentiate=True)` and
the public generator `Q0` of `G2`: `GT` has prime order `r` and `e` is
nondegenerate, so for the supplied nonidentity `P`, `g := e(P,Q0)` generates `GT`,
`z = g^a` for a unique `a mod r`, and `e(P,[a]Q0) = z`. The attack computes
`a = log_g(z)` in `GT` by the STNFS core on `(g,z)` through the field map, then
returns `Q = [a]Q0` after verifying `e(P,Q) = z`; for `z = 1` it returns
`Q = infinity`. This is the admissible approach of `rules.md`. (Reduction, field map
and wrapper are the small every-run rows of the ledger; identical to c37-la.)

## 2. Special-STNFS polynomial selection (independently verified)

The core factors the GT discrete log through the field `F_p12` presented as a tower:

- `K_h = Q[y]/h`, `h = y^6 + 2y^4 - 2y^3 - 2y^2 - 1`, irreducible mod `p`
  (residue field `F_{p^6}`);
- a degree-2 extension by `g(x) = x^2 + |u| w`, `w = y + 1`,
  `u = -0xd201000000010000` (the BLS12-381 seed);
- the special side `f(x) = x^12 - 2w x^10 + 2w^3 x^6 + w^5 x^2 + w^6`
  (`= F(x^2/w) * w^6` with `F` the BLS12-381 defining polynomial, giving small
  coefficients of size `~|u| ~ 2^64`, the source of the small norms).

Validity reduces to two conditions in `F_{p^6} = F_p[y]/(h)`, with `E := u w`:

- `[0b]` `E^{(p^6-1)/2} = -1` (i.e. `u w` is a non-square), so `g` is irreducible
  over `F_{p^6}` and `F_p[y,x]/(h,g) = F_p12`;
- `[0]` `ftil(E) = E^6 - 2w E^5 + 2w^3 E^3 + w^5 E + w^6 = 0`, i.e. `f` (which is
  even in `x`, `f = ftil(x^2)`) vanishes at the root `x^2 = u w` of `g`, so `f` and
  `g` share the root defining `F_p12`.

`experiment.py` part B recomputes, in well under a second with a self-contained
big-integer polynomial arithmetic mod `(p, h)` (no external libraries): (i) **`h` is
irreducible over `F_p`** — `x^{p^6} = x (mod h)` and `gcd(x^{p^{6/q}} - x, h) = 1`
for `q in {2,3}`, the standard degree-6 irreducibility test, so `F_p[y]/(h)` really
is the field `F_{p^6}` and the Euler criterion in `[0b]` is valid; (ii) `[0b]`; and
(iii) `[0]`. **All three hold.** This is an *unconditional* check of the construction
the cost analysis is built on; it does not depend on c37-la being accepted.

## 3. The ledger (reused from c37-la, unchanged row values)

**The core c37-la analysis is bundled in this submission** under
`dependency-c37-la/` (its `proof.md`, `refinement.json`, `DESCENT.md`, `KERNELS.md`,
`STORAGE.md`, `field-map.md`, `model16.py`, `descent16.py`, `threshold_model.py`,
`common12.py`, `ecm16.py`, `embedding_bounds.py`), so the support for every row below —
the STNFS algorithm, the instruction-count and storage derivations (`KERNELS.md`,
`STORAGE.md`, `machine.md`), the relation-collection and descent simulations (described
with their key figures in `proof.md` and `DESCENT.md`), and the definitions and support
of H1–H5, H-EA, H-X, H-FFT — is present and assessable here, not only by reference.
c37-la's executable replay scripts and simulation data blobs (the `*_check.py` scripts,
`filtsim.py`, the `stats16`/`lib16`/`filt16.b85` data, the master replay `evidence16.py`
and the assembled-kernel blob `kernels_asm.b85`) are omitted to respect the intake
file-count and archive-size limits; their results and derivations are stated in the
bundled prose, and the complete package is reachable through the declared c37-la
dependency (a prior submission under the same account).

c37-la's `dependency-c37-la/refinement.json` gives sixteen ledger rows (log2 units, `C = 20,000`).
Fourteen are **every-run** (deterministic) bounds — the same work in every run:

| row | component | log2 |
|---|---|---:|
| 0 | relation collection | 113.762931 |
| 1 | linear algebra | 110.594009473 |
| 2 | matrix generator | 101.076 |
| 4 | canonical `a` list | 92 |
| 5 | Schirokauer maps | 88 |
| 6 | filtering streams, misc | 80 |
| 7 | factor base, roots, ideals | 73.1 |
| 8 | wide factor-base lattices | 71.6 |
| 9 | rec7 bases | 75.09 |
| 10 | numerical certificate | 50 |
| 11 | verification | 11 |
| 12 | `P_g` product tree | 74 |
| 14 | scan survivor cold path | 104.76 |
| 15 | band split | 101.27 |

Two rows are **expected-work** (the only randomness in the work): row 3, the two
individual logarithms, with expected value `2^109.277` (`refinement.json`
`two_log_upper`; measured `2^109.27610836`), and row 13, the band-2 / ECM split of
kept relations, with expected value `2^96.5`. c37-la meters row 3 at a cap
`t = 2^125` and, behind the gate, needs `P(cap) <= 2^-15.7`; its worst-case row sum
is `2^125.0006653618`.

## 4. Gate-free Markov calibration of the two meters

Both expected-work phases run under a **work meter**: the charged work is
`min(D, t)`, and a run whose true work `D` exceeds the cap `t` is declared a failure
(charged `t`, no output). Because `D >= 0` and `E[D]` is bounded (the dependency's
heuristic bound), **Markov's inequality gives, rigorously,**

    P(D > t) <= E[D] / t .

This is c37-la's own device; we only choose a different `t`. With **no gate**, the
entire `0.39` success budget is available to the meters. Set

- two logarithms: `t_log = 2^110.2`, so `P(cap_log) <= 2^{109.277-110.2} = 0.5274`;
- band-2 / ECM: `t_band = 2^104`, so `P(cap_band) <= 2^{96.5-104} = 0.00552`.

The remaining failure modes are exactly c37-la's and unchanged: node-counter abort
`<= 2^-11.45`, repeats `<= 2^-12.5`, two boot failures `2 * 7.2e-7`, the exact `1/r`
recovery degeneracy `2/r`, field-map/sampling slack `2^-48`, cap-abort bookkeeping
`0.00029`; together `<= 0.000822`. By the union bound,

    success >= 1 - P(cap_log) - P(cap_band) - 0.000822
            >= 1 - 0.5274 - 0.00552 - 0.000822 = 0.4662 >= 0.39.

The per-run worst-case work replaces rows 3 and 13 by their caps and keeps the other
fourteen rows:

    W = sum_{i != 3,13} 2^{row_i} + t_log + t_band = 2^114.025039 <= 2^114.03.

Every term is a hard per-run ceiling (deterministic rows, or `min(D,t) <= t`), so
`W <= 2^114.03` holds on **every** run, not in expectation. `experiment.py` part A
reproduces `0.4662` and `2^114.025039` from the embedded ledger constants.

## 4a. Bounded sampling (third modification, required for a hard every-run bound)

A hard every-run bound also needs every *other* randomness source to be worst-case
bounded, not only the two metered phases. The inherited algorithm draws uniform
`F_r` scalars in two places — the block-Krylov starting vectors (`~120 N`,
`N <= 2^56.7309`) and the `~660` Schirokauer projection entries (`W_f` is `9x72`,
`W_g` is `1x12`) — and uses Miller–Rabin primality in collection. Ordinary exact
rejection sampling has an unbounded worst case, so these are made bounded:

- **Capped rejection sampler.** Every uniform `F_r` scalar is drawn by: take a
  256-bit word, accept if `< r`, at most `K_S = 256` attempts; on exhaustion the run
  aborts (a counted failure). Since `r > 2^254.857`, each attempt accepts with
  probability `>= r/2^256 >= 0.4525`, so one scalar fails with probability
  `<= (1-0.4525)^256 <= 2^-222.5`. With `S <= 2^64` such scalars
  (`120 N + 660 < 2^64`), the union-bound abort probability is
  `<= 2^64 * 2^-222.5 = 2^-158.5`, folded into the success budget (it changes the
  `0.4662` bound only in the 48th bit). The `F_r`-scalar capping work alone is
  `S * K_S * (<=2^8 scalar instr per attempt) <= 2^80 instr = 2^65.71` units; it is
  combined with the Miller–Rabin capping work below into one deterministic ledger row
  (`2^76.22` units total), `~2^-37.5` of the dominant collection row, which does not
  move `W` at the claimed precision.
- **Miller–Rabin: uniform capped base draws, fully counted and charged.** c37-la's
  collection keeps its `40` random-base Miller–Rabin rounds and the inherited `4^-40`
  composite false-positive bound — nothing about which composites split or the
  relation yield changes. Two gaps a *hard every-run* bound must close are closed
  explicitly here:
  1. **Distribution.** Each base must be *uniform* on `[2, n-2]` for the `4^-40`
     bound to hold. We draw it directly: take a `ceil(log2 n)`-bit word, accept if it
     lands in `[2, n-2]`, at most `K_S = 256` attempts. Because
     `2^{k-1} <= n < 2^k` with `k = ceil(log2 n)`, each attempt accepts with
     probability `>= (n-3)/2^k >= ~1/2`, so the accepted base is exactly uniform on
     `[2, n-2]` and the `4^-40` bound transfers verbatim. (Reducing an `F_r` draw
     into the base range, as an earlier revision did, is **not** uniform when the
     tested integer exceeds `r`, and is therefore not used.)
  2. **Count, abort and work.** The number of Miller–Rabin base draws is bounded by
     `(primality tests) * 40`. c37-la processes at most `2^65.15` retained relations
     and tests their cofactors; charging generously `<= 2^67` primality tests gives
     `<= 2^67 * 40 < 2^72.5` base draws. Per draw the abort probability is
     `<= (1/2)^256 = 2^-256`, so the union over `< 2^72.5` draws is `<= 2^-183.7`;
     combined with the `F_r` scalar aborts (`<= 2^-158.5`) the total sampler abort is
     `<= 2^-158.7`, folded into the success budget. The *capping overhead* work — the
     extra draw-and-range-check attempts, at most `K_S` per base, each `<= 2^10`
     scalar instructions on a wide word — is `<= 2^72.5 * 2^8 * 2^10 = 2^90.5` instr
     `= 2^76.22` units. The Miller–Rabin *test* work itself (the modular
     exponentiations, `model16.c_mr = MR_ROUNDS*2*nbits*mul`) is already inside
     c37-la's deterministic collection row and is not double-counted. The collection
     ECM uses a fixed seed (challenge-independent).

With these, *all* randomness is worst-case bounded: the two metered phases by their
caps, and every random draw — `F_r` scalars (`<= 2^64`) and Miller–Rabin bases
(`<= 2^72.5`, uniform on `[2,n-2]`) — by the `K_S`-attempt sampler, with c37-la's
`4^-40` bound and yield analysis inherited unchanged. `experiment.py` part A includes
the combined `2^76.22`-unit sampling row and the `2^-158.7` abort term; `W` stays
`2^114.025039` and the success lower bound stays `0.4662 >= 0.39`.

## 5. Why the gated line's worst case is larger

The gate contributes its `0.39` as a multiplicative front factor and therefore
*requires the opened run to be almost certain* (`>= 0.99915`); by Markov that forces
`t_log >= E[D]/(1-0.99915) ~ E[D] * 2^9.9 ~ 2^119`, i.e. a worst case near `2^122`–
`2^125`. Removing the gate and paying the `0.39` directly through the meter caps is
strictly better for the **worst case**: `t_log ~ E[D]/0.60 ~ 2^110.2`. The two
designs trade off differently — the gated design minimizes the *expectation*
(`~2^112.6` for c37-la), this design minimizes the *worst case* (`2^114.03`). They
are not comparable on a single number; this submission is the worst-case optimum of
the same construction.

## 6. Accounting conventions

`classical-group-work-v2`: `W = H + R/C`, `C = 20,000`; each dense `F_p12`
multiplication is one unit and its internal instructions are not re-charged. The
instruction-level accounting behind every row (the hand-written kernels, the norm
and sieve kernels, the Schirokauer and linear-algebra kernels) is **exactly**
c37-la's and is cited through the dependency declaration; `machine.md` summarizes
it. This submission adds no new kernels and no new per-row instruction counts; it
changes only two scalar cap constants (`t_log`, `t_band`) and deletes the gate
draw, both of which only *lower* charged work and are themselves negligible scalar
operations already inside the wrapper slack.

## 7. Heuristics, limitations, dependency

- The every-run cost rows and the two expected-work bounds `E[two logs] <= 2^109.277`
  and `E[band-2] <= 2^96.5` are c37-la's disclosed, simulation-supported heuristics
  (H1–H5, H-EA, H-X, H-FFT). They are **reused verbatim** and declared as a
  dependency; this submission does not re-derive them and inherits their
  uncertainty. The Markov step on top of them is unconditional.
- The polynomial selection (`[0]`, `[0b]`) is re-verified here unconditionally.
- This is an analytic exploratory claim under `plausible_not_refuted`, not a
  demonstrated production attack; no production-size discrete log is run.
- This is a **pure worst-case** bound; it does not beat the **gated expected-work**
  framing used elsewhere on raw score (the two framings optimize different
  quantities). No on-track comparison is part of the claim.
- Memory is supplementary (non-scoring): c37-la's STORAGE.md gives a core peak of
  `2^105` bytes (a single `2^31`-byte score array, retained arrays, a `~2^104.44`-byte
  descent allocation), so `memory_log2_bytes = 105`, not `30`. Preprocessing (relation
  collection, linear algebra, matrix generator, factor base, Schirokauer maps and the
  other deterministic rows; `log2`-sum `~2^113.918046`) is included in `W` and not
  amortized.

Dependency: **c37-la** (`7a60c00b-b8eb-43e2-b82f-c3fb3092ce51`) supplies the
construction, the sixteen ledger rows, the two expected-work bounds, and the meter
device; this submission supplies the gate removal, the Markov re-calibration of the
caps to the `0.39` floor, and the independent polynomial-selection verification.
