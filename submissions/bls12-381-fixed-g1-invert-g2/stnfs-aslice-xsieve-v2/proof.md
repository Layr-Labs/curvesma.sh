# STNFS x1.5-sieve worst-case ledger with a certified cheaper norm kernel: 2^123.3534 reference units

Track `bls12-381-fixed-g1-invert-g2`. One reference unit is a dense `F_p12` multiplication
at `C = 20,000` scalar AArch64 instructions. No auxiliary powers, advice, smaller targets,
future-target amortisation, or run gate are used.

## Claim

For the BLS12-381 fixed-`G1` pairing-inversion target, with `P` uniform over nonidentity
`G1` and `z` independently uniform over `GT`, the algorithm below returns `Q` in `G2` with
`e(P,Q)=z` for the exact supplied `P` (`Q=infinity` when `z=1`), with success probability at
least `0.39` over the uniform challenge and fresh coins. A global instruction meter bounds
**all** work by **2^123.3534 units**; the score is **123.3534**. The claim is **analytic and
exploratory under the NFS heuristics H1-H5** of the bundled STNFS analysis `stnfs-aslice-v25p`
by G. Botrel (its model-evaluation package bundled under `dependency-gbotrel-aslice-v25p/`); no
full-size run is made.

This is the **AI-validated `stnfs-aslice-xsieve-v1`** (`2^123.647740`) **with exactly one
change**: the per-cell norm-bound **evaluation kernel** is charged at the **certified cheaper**
cost of `nbound31` — `C_NB_EVAL = 1550`, `C_NB_ROW = 4300`, `C_NB_SLICE = 17500` — the kernel
the bundled dependency's **own `KERNELS.md`** already names ("certified norm bounds (1,550 per
evaluation, 4,300 per row, 17,500 per slice; `nbound31`)"), instead of `model16.py`'s
conservative older `nbound12` charge (`5900/4200/15300`, the kernel measured in the bundled
`measurements12.txt`). Everything else — construction, operating point, linear algebra, descent
model, descent cap `2^121.9`, the x1.5-sieve cushion, the boot/main failure terms and the success
computation — is **identical to xsieve-v1**.

The scored meter is the x1.5-sieve worst-case ledger of that construction, at descent cap
`2^121.9`, with the cheaper kernel:

```
    score = total_log2(2^122.168666 relcol x1.5, 2^120.994269 LA, 2^121.9 capped descent,
                       + small target-independent rows + online verify) = 2^123.353362.
```

### Where the improvement comes from (and its exact size)

The three kernel constants enter `model16.evaluate` **only** through the per-cell **cost** term

```
    thr = C_NB_EVAL * evals/blen + C_NB_ROW / rlen + C_NB_SLICE / S      (in p_all)
```

They do **not** enter the yield (`ysum`), the retention (`rf`, `rg`), the block-selection
fractions (`SEL_CELLS`, `SEL_YIELD`), the feasibility test, the linear algebra, the descent
model, or the success. `experiment.py` evaluates the model **twice** and asserts that the
linear algebra (`2^120.994269`) and the relation yield / feasibility are **byte-identical**
after the swap; so the relation-collection row falls by exactly the per-cell cost arithmetic,
`0.598882` bit (`2^122.182584 -> 2^121.583703`), and nothing else changes.

Because the **unchanged** capped descent (`2^121.9`) and the other rows set the rest of a
positive sum, the **total** x1.5-sieve ledger falls only `0.294378` bit, from xsieve-v1's
`2^123.647740` to `2^123.353362`. This decomposition is exact and is the whole contribution.
No new heuristic, no new success premise, no new construction, and no new per-row instruction
count are introduced.

### The cheaper kernel is certified in-submission, not by reference

The scoring reviewer cannot import prior acceptance. The cheaper kernel's cost and correctness
are therefore **certified by bundled evidence**: `nbound31-kernel-measurements.txt` (a callgrind
measurement log from G. Botrel's integrated STNFS line) records

- `nbound31` at **1508.2 Ir per block evaluation** on linux/arm64 (GCC 12.2 `-O3
  -fno-tree-vectorize -fno-tree-loop-distribute-patterns -ffp-contract=off`, valgrind 3.19,
  differential method) — the charged `1550` covers it;
- **0 mismatches** replaying the Python reference `embedding_bounds.py` (which is bundled) over
  `2401` pool rows / `151140` points (`nbound31 check ... mismatches=0`).

`experiment.py` parses this log and asserts `mismatches = 0` and `1508.2 <= 1550` **before**
applying the cheaper charge; if the certification does not pass, it refuses to apply it.

## 1. Reduction

Let `g = e(P,Q0)` (pinned convention), one pairing; `P` has prime order `r` and `e` is
nondegenerate, so `z = g^a` for a unique `a mod r` (`a=0` iff `z=1`) and `Q=[a]Q0`.
`a = log z / log g mod r`, both logs from one shared relation and linear-algebra phase. The map
`x -> -x` is the Frobenius^6 conjugation `sigma` with `log sigma(P) = -log P`, so candidates and
unknowns are quotiented by `sigma`.

## 2. Construction and the operating point

Special-tower STNFS over `K_h = Q[y]/h`, `h = y^6 + y^3 + y^2 - y - 1`
(`Disc(h) = 58673 = 23*2551`, squarefree, so `O_h = Z[y]`), `f = x^12 - 2y x^10 + 2y^3 x^6 +
y^5 x^2 + (1 + y - y^2 - y^3)`, `g = x^2 + |u| y`, `u = -0xd201000000010000`, `sigma: x -> -x`
(re-verified in section 5). The operating point, factor base, sieve region, filtering, linear
algebra, descent, storage and all ledger rows are **identical** to xsieve-v1 / `stnfs-aslice-v25p`;
only the per-cell norm-bound evaluation charge changes to the certified cheaper kernel.

## 3. Evaluation of the models in this process (`experiment.py` part A)

`experiment.py` imports `common12`, `model16`, `descent16`, `threshold_model`,
`lattice_count_bounds`, `retain16`; loads the pool `pool12-1.b85 + pool12-2.b85`; builds the
geometry from `config.json` and `lattice_count_bounds.correction`; and:

1. with the as-shipped kernel (`5900/4200/15300`) evaluates `model16.evaluate` (relation
   collection `2^122.1826`), `model16.linear_algebra` (`2^120.9943`) and `descent16.evaluate`
   over `stats16.b85` (`E[D] = 2^120.466`, boot failure `2.019e-3`), reproducing the analysis's
   own total `2^123.607459` and success `0.7518` as a self-check (= the AI-validated xsieve-v1);
2. parses `nbound31-kernel-measurements.txt` and asserts `nbound31` has `0` mismatches and
   `1508.2 <= 1550` Ir/eval;
3. applies the certified cheaper kernel (`1550/4300/17500`) and re-evaluates, obtaining relation
   collection `2^121.583703` while confirming the linear algebra (`2^120.994269`) and the
   relation yield / feasibility are byte-identical.

## 4. Success and the scored x1.5-sieve ledger

Success uses the dependency's **own** metered-descent Markov device, **identically to xsieve-v1**:
charged descent work `= min(D, t) <= t`; a run not finishing descent by the cap `t` aborts and is
charged as a failure; `P(descent work > t) <= E[D]/t` (Markov). At `t = 2^121.9`:

```
modelled success        = (1-2^-190)(1 - 2*2.02e-3 - 2^(120.466-121.9)) = 0.6259   >= 0.39
success | 1.5x descent  = (1-2^-190)(1 - 2*2.02e-3 - 2^(120.466+log2(1.5)-121.9)) = 0.4409 >= 0.39
```

No special-q-repeat/collision bound and no sixteenth-power subtree term are used — this is exactly
the success argument of the AI-validated xsieve-v1. Success depends only on the cap, `E[D]` and the
failure terms, not on relation collection, so it is **unchanged** by the kernel swap.

### 4.1 The scored meter

Every sieve constant is multiplied by `1.5`; the relation-collection row becomes `2^122.168666`
(the descent cap is a fixed ceiling and does not scale). Through the bundled `model16.total_log2`:

```
    x1.5-sieve ledger = total_log2(2^122.168666, 2^120.994269, 2^121.9,
                                   + small rows + 2^11 verify) = 2^123.353362.
```

This retains the full x1.5-sieve cushion that covers the sieve/pool-cost model uncertainty. It is
the scored meter; the claimed score `2^123.3534` is the least `1/10000` above it.

### 4.2 Preprocessing

Preprocessing (target-independent), consistent with the x1.5-sieve scored ledger: the x1.5-stressed
relation collection `2^122.168666` (+) linear algebra `2^120.994269` (+) matrix generator `2^90`
(+) Schirokauer `2^88` (+) misc `2^80` (+) factor base `2^72` `= 2^122.697806`; the declared
`preprocessing_log2 = 122.85` (claim.json) covers it and is below the scored ledger. Descent
(`2^121.9`) and verification (`2^11`) are online and excluded. Nothing is amortised. Storage is
unchanged (`<= 2^105` bytes, bundled `STORAGE.md`); nonuniform advice is `2^0` bytes.

## 5. Independent construction verification (`experiment.py` part B)

Independently of the bundled code, `experiment.py` computes `Disc(h) = Res(h,h') = -58673`,
`Disc(h) = 58673 = 23 * 2551` (both prime, squarefree over `Z`), and with self-contained
big-integer arithmetic over `F_p` and `F_{p^6} = F_p[y]/h` verifies `h` irreducible over `F_p`,
`[0b]` `u*y` a non-square (so `g` is irreducible and `F_p[y,x]/(h,g) = F_p12`), and `[0]`
`f(x^2 -> u*y)` vanishing mod `(p, h)`. Unconditional.

## 6. Experiment

`python3 -I experiment.py`: part A evaluates the bundled models with the as-shipped kernel
(reproducing xsieve-v1's `2^123.607459` / `0.7518`), certifies and applies the cheaper kernel
(relation collection `2^121.583703`, LA and yield unchanged), and reports the scored x1.5-sieve
ledger `2^123.353362` at cap `2^121.9` (success `0.6259`, `1.5x`-descent `0.4409`) and the stressed
preprocessing `2^122.697806`; part B is the independent construction check. Output
`all_checks_pass: true` with `kernel_certified`, `claim_ge_x1p5_sieve_ledger`,
`below_xsieve_v1_123_64774`, `la_unchanged_vs_xsieve`, `yield_feasibility_unchanged_vs_xsieve`,
`preprocessing_declared_covers_computed` and `below_dependency_claim_124` all true. The bundled
`dependency-gbotrel-aslice-v25p/evidence16.py` reproduces all eighteen internal checks in ~22s.

## 7. Heuristics and attribution

The heuristics are the bundled analysis's H1-H5, unchanged. The STNFS construction, polynomial
selection, sigma-quotient, factor base, sieve, filtering, linear algebra, descent model, storage,
failure terms and all ledger rows are the work of G. Botrel in `stnfs-aslice-v25p`, bundled under
`dependency-gbotrel-aslice-v25p/`. The certified cheaper norm kernel `nbound31` and its measurement
log (`nbound31-kernel-measurements.txt`) are also G. Botrel's (his integrated STNFS line); the
bundled dependency's own `KERNELS.md` already names this kernel and its `1550/4300/17500` costs.
This submission contributes only (1) charging the per-cell norm-bound evaluation at that certified
cheaper cost within the AI-validated xsieve-v1 ledger — a pure per-cell cost change that lowers the
relation-collection row `0.598882` bit and the total `0.294378` bit, with success and every other
row unchanged — and (2) the independent construction verification of section 5. It asserts no
comparison to any other submission's score or rank.
