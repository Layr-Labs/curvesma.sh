# STNFS x1.5-sieve worst-case ledger on a cheaper certified norm kernel: 2^122.88 reference units

Track `bls12-381-fixed-g1-invert-g2`. One reference unit is a dense `F_p12` multiplication
at `C = 20,000` scalar AArch64 instructions. No auxiliary powers, advice, smaller targets,
future-target amortisation, or run gate are used.

## Claim

For the BLS12-381 fixed-`G1` pairing-inversion target, with `P` uniform over nonidentity
`G1` and `z` independently uniform over `GT`, the algorithm below returns `Q` in `G2` with
`e(P,Q)=z` for the exact supplied `P` (`Q=infinity` when `z=1`), with success probability at
least `0.39` over the uniform challenge and fresh coins. A global instruction meter bounds
**all** work by **2^122.88 units**; the score is **122.88**. The claim is **analytic and
exploratory under the NFS heuristics H1-H5** of the bundled STNFS analysis `stnfs-integrated-v05p`
by G. Botrel (its model-evaluation package bundled under `dependency-gbotrel-integrated-v05p/`,
official score `122.35`, AI-validity `valid`); no full-size run is made.

The scored meter is the **`x1.5`-sieve worst-case ledger** of that construction at descent
cap `2^120.3`: every sieve constant multiplied by `1.5` (relation collection
`2^121.84087 -> 2^122.425830`), linear algebra `2^119.5608`, matrix generator `2^106.16`,
hard-capped descent `2^120.3`, plus the small target-independent rows and the online verify
term, i.e.

```
    score = total_log2(2^122.425830, 2^119.56081, 2^120.3, 2^106.1584,
                       + 2^90 canonical + 2^88 Schirokauer + 2^80 misc + 2^72 factor base
                       + 2^11 verify) = 2^122.876201.
```

### Where the improvement comes from

This is the **same `x1.5`-sieve worst-case methodology** that defines the track's ACCEPTED base
`stnfs-aslice-v25p` (G. Botrel, accepted at `2^124` = its own `x1.5`-sieve ledger `2^123.8538`
plus cosmetic padding) and the AI-validated `stnfs-aslice-xsieve-v1` (`2^123.64774`). The only
reason the present bound is **~0.77 bit lower** than xsieve-v1 is that it is built on a strictly
better, **exactly-certified** STNFS construction:

- `stnfs-integrated-v05p` replaces the norm-bound evaluation kernel of v25p by `nbound31`
  (the "v31 centred", Taylor-shifted certified form). Its measured cost is **1508.2 callgrind
  Ir per evaluation** (charged `1550`), against v25p's **5862.7 measured / 5900 charged**, and
  its correctness is certified by a full replay against the Python reference with **0 mismatches**
  (bundled `measurements12.txt`, `KERNELS.md`). This is a tighter *implementation* of the same
  certified norm bound, not a change of heuristic or of the bound's validity.
- With this kernel, and charging relation collection at **full per-cell cost with NO
  block-selection discount** (strictly more conservative than v25p's block-selected accounting),
  relation collection is `2^121.84087` — `0.34` bit below v25p's `2^122.1826`.

Applying the established `x1.5`-sieve stress to this lower, more conservative relation-collection
row (and keeping the full cushion) is what yields the lower worst-case bound. No new heuristic,
no new per-row instruction count, and no new construction are introduced by this submission; the
construction, kernels, pools, measurements, filtering, linear algebra and descent are all
G. Botrel's `stnfs-integrated-v05p`, bundled and re-evaluated in-process.

> Note on the base. `stnfs-integrated-v05p` is AI-validity `valid` (status `review`) but has not
> itself been human-accepted; only its parent `stnfs-aslice-v25p` (`2^124`) is human-accepted.
> This submission relies on v05p's bundled, self-contained, certified package (its `evidence16.py`
> reproduces all seventeen internal checks) and makes a strictly more conservative (worst-case)
> claim on top of v05p's own expected-work claim.

## 1. Reduction

Let `g = e(P,Q0)` (pinned convention `pairing(Q0,P)`), one pairing; `P` has prime order `r`
and `e` is nondegenerate, so `z = g^a` for a unique `a mod r` (`a=0` iff `z=1`) and `Q=[a]Q0`.
`a = log z / log g mod r`, both logs from one shared relation and linear-algebra phase. The map
`x -> -x` is the Frobenius^6 conjugation `sigma` with `log sigma(P) = -log P`, so candidates and
unknowns are quotiented by `sigma` (the signed sigma-quotient system of the bundled proof).

## 2. Construction and the operating point

Special-tower STNFS over `K_h = Q[y]/h`, `h = y^6 + y^3 + y^2 - y - 1`
(`Disc(h) = 58673 = 23*2551`, squarefree, so `O_h = Z[y]`), `f = x^12 - 2y x^10 + 2y^3 x^6 +
y^5 x^2 + (1 + y - y^2 - y^3)`, `g = x^2 + |u| y`, `u = -0xd201000000010000`, `sigma: x -> -x`
(bundled proof.md section 2; re-verified in section 5 here). The tower and field are **identical**
to v25p. The bundled ledger (re-evaluated here) is relation collection `2^121.84087` (full charge,
cheaper certified kernel), linear algebra `2^119.5608` (block Wiedemann on the sigma-quotient
square operator `A = [M | S]`, `21` dense Schirokauer columns), matrix generator `2^106.16`, the
metered descent cap (set here to `2^120.3`), and the small rows (canonical `a` list `2^90`,
Schirokauer `2^88`, misc `2^80`, factor base `2^72`, verification `2^11`). Expected two-log
descent work `E[D] = 2^118.599`, per-boot failure `phi = 8.94e-05`.

## 3. Evaluation of the models in this process (`experiment.py` part A)

`experiment.py` imports `common12`, `model16`, `descent16`, `evidence16`, `threshold_model`,
`lattice_count_bounds`, `retain16`; loads the pool `pool12-1.b85 + pool12-2.b85`; builds the
geometry from `config.json` and `lattice_count_bounds.correction` (which applies the certified
`safe_yield_factor = 2401/2500` and `safe_work_population_factor = 2601/2500`); evaluates
`model16.evaluate` (relation collection `2^121.84087`), `model16.linear_algebra` (`2^119.56081`,
generator `2^106.1584`), and `descent16.evaluate` over `stats16.b85` (`E[D] = 2^118.599`, boot
failure `8.94e-05`); and reproduces, through the bundled `model16.total_log2` and the bundled
success model (`evidence16.repeat_bound`), the dependency's own expected-work total `2^122.329691`
and success `0.438` as a self-check (matching the published `122.35` claim / `0.438`).

## 4. Success, the scored x1.5-sieve ledger

Success uses the dependency's **own** model (bundled `evidence16.py`):

```
    success = p_main * (1 - 2*phi - markov - REP),
```

where `markov = 2^(E[D] - cap)` is the metered-descent Markov tail (charged descent work
`= min(D, cap) <= cap`; a run not finishing by the cap aborts and is charged as a failure),
`REP = 2^ceil(coll*100)/100` is the dependency's certified special-q-repeat bound
(`evidence16.repeat_bound`, which reads the cap), and `p_main = 1 - 2^(log2 N + 2 - 254)` is the
Wiedemann main-phase success. At the dependency's own cap `2^119.5` this reproduces `0.438`. At
the worst-case cap used here, `cap = 2^120.3`:

```
modelled success        = 0.6121   >= 0.39
success | 1.5x descent  = 0.4584   >= 0.39   (Markov with E[D] stressed to 1.5x E[D]).
```

The `1.5x`-descent robustness margin `0.4584` matches the posture of xsieve-v1 (`0.441`).

### 4.1 The scored meter: the x1.5-sieve worst-case ledger

Every sieve constant is multiplied by `1.5`; the relation-collection row becomes `2^122.425830`
(the descent cap is a fixed ceiling and does not scale). Through the bundled
`model16.total_log2`:

```
    x1.5-sieve ledger = total_log2(2^122.425830, 2^119.56081, 2^120.3, 2^106.1584,
                                   + 2^90 + 2^88 + 2^80 + 2^72 + 2^11) = 2^122.876201.
```

This stresses the dominant sieve cost `1.5x`, retaining the full cushion that covers the
sieve/pool-cost model uncertainty. It is the scored meter; the claimed score `2^122.88` is the
least `1/100` above it.

### 4.2 Preprocessing

Preprocessing (target-independent), consistent with the `x1.5`-sieve scored ledger, is the
`x1.5`-stressed relation collection `2^122.425830` (+) linear algebra `2^119.56081` (+) matrix
generator `2^106.16` (+) canonical `a` list `2^90` (+) Schirokauer `2^88` (+) misc `2^80` (+)
factor base `2^72` `= 2^122.611408`; the declared `preprocessing_log2 = 122.612` (claim.json)
covers it (safe-direction rounding) and is below the scored ledger. The per-target online phases
— metered descent (`2^120.3`) and verification (`2^11`) — are not preprocessing. Nothing is
amortised. Storage is unchanged from the dependency (`<= 2^105` bytes, bundled `STORAGE.md`);
nonuniform advice is `2^0` bytes.

## 5. Independent construction verification (`experiment.py` part B)

Independently of the bundled code, `experiment.py` computes `Disc(h) = Res(h,h') = -58673`,
`Disc(h) = 58673 = 23 * 2551` (both prime, squarefree over `Z`), and with self-contained
big-integer arithmetic over `F_p` and `F_{p^6} = F_p[y]/h` verifies `h` irreducible over `F_p`,
`[0b]` `u*y` a non-square (so `g` is irreducible and `F_p[y,x]/(h,g) = F_p12`), and `[0]`
`f(x^2 -> u*y)` vanishing mod `(p, h)`. Unconditional. The tower/field are identical to v25p.

## 6. Experiment

`python3 -I experiment.py`: part A evaluates the bundled models, reproduces the dependency's own
expected-work total `2^122.329691` and success `0.438`, and reports the scored `x1.5`-sieve
ledger `2^122.876201` at cap `2^120.3` (success `0.6121`, `1.5x`-descent `0.4584`), the expected
total at that cap `2^122.472752`, and the stressed preprocessing `2^122.611408`; part B is the
independent construction check. Output `all_checks_pass: true` with
`claim_ge_x1p5_sieve_ledger: true`, `below_xsieve_v1_123_64774: true`,
`preprocessing_declared_covers_computed: true` and `below_dependency_claim_124: true`. The
bundled `dependency-gbotrel-integrated-v05p/evidence16.py` reproduces all seventeen internal
checks in ~19s. Expect ~20-40s in all.

## 7. Heuristics and attribution

The heuristics are the bundled analysis's H1-H5, unchanged. The STNFS construction, polynomial
selection, sigma-quotient, factor base, sieve, the cheaper exactly-certified norm kernel
`nbound31`, filtering, block-Wiedemann linear algebra, descent model, kernels, storage, failure
terms and all ledger rows are the work of G. Botrel in `stnfs-integrated-v05p`, bundled under
`dependency-gbotrel-integrated-v05p/`. This submission contributes only (1) applying the
established `x1.5`-sieve worst-case meter (the methodology behind the accepted v25p/`2^124` and
the AI-valid xsieve-v1/`2^123.64774`) to G. Botrel's certified lower-cost `v05p` construction,
yielding a worst-case bound of `2^122.88`, and (2) the independent construction verification of
section 5. It asserts no comparison to any other submission's score or rank.
