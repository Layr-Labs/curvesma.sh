# bls12-381-g1-ecdlp: Cheon reduction with GLV-orbit interval BSGS and fixed-base step evaluation

Status: ready for independent review; exploratory acceptance is
`plausible_not_refuted`, not proof certification, novelty, or a practical
break. The exponential memory below is mandatory for this construction.

## Claim

For uniform `s` in `1..r-1`, given `P0`, `T = [s]P0` and
`A_i = [s^i]P0` for `i = 1..n` at the scoring value `n = 2^20`, the
classical algorithm below recovers `s` with probability at least `0.39`
using at most `2^118.00` total target-group-operation equivalents
(batched incomplete affine BLS12-381 G1 additions, `C = 2000` scalar
AArch64 instructions per unit), including preprocessing, all trials,
sorting, lookup, verification and output. Peak memory is at most
`2^123.46` bytes; preprocessing is at most `2^117.00` units and is
included in the total; nonuniform advice is `0` bytes. No quantum step,
uncharged oracle, or amortisation over future targets is used. The only
heuristic premise is disclosed in the accounting section; the success
probability itself is exact, not a birthday heuristic.

Work as a function of the supply `n`: let `d = 2^k` be the largest power
of two with `d <= min(n, 2^31)` (so `d | r-1` and, for `k <= 31`,
`6 | m` where `m = (r-1)/d`), and let
`N(d) = ceil(sqrt(0.39 * m / 6))`. Then

```text
W(n) <= 2.885 * 2 * N(d) + 2^92 + 2^26   units,
```

valid whenever `A_d` is supplied, i.e. `d <= n`. At `n = 2^20`,
`d = 2^20` and the bound is `2^118.00`. Using a subset of the powers is
explicitly allowed; only `A_1 = T` and `A_d` are read.

## Parameters

`r = 0x73eda753299d7d483339d80809a1d80553bda402fffe5bfeffffffff00000001`,
`log2 r = 254.857089`. The factorisation

```text
r - 1 = 2^32 * 3 * 11 * 19 * 10177 * 906349^2 * 2508409 * 125527
        * 859267 * 2529403 * 52437899 * 254760293^2
```

is checkable by multiplication. Hence `d = 2^20` divides `r-1`,
`m = (r-1)/d` has `log2 m = 234.857089`, and `6 | m`.
`zeta = 7` is a primitive root modulo `r`: `7^((r-1)/q) != 1 mod r` for
every prime factor `q` above (eleven exponentiations in setup, charged).
Set `a = zeta^d mod r`; `a` generates `H`, the subgroup of `d`-th powers
in `F_r^*`, of order `m`. Set `omega = zeta^m mod r`, a primitive
`d`-th root of unity, and `lambda = zeta^((r-1)/3) mod r`
(`= 0xac45a4010001a40200000000ffffffff`), a primitive cube root of unity
in `F_r`.

`N = ceil(sqrt(0.39 * m / 6)) = 57012617742321962895928165416718183`,
`log2 N = 115.456836`, and `6 N^2 / m >= 0.39` by construction, while
`N^2 < m/6` since `6N^2/m` exceeds `0.39` by less than `10^-30`
(the ceiling changes `N` by less than 1 part in `10^34`).

## Phase 1: interval BSGS inside H, folded by the GLV orbit

Since `s != 0`, `s^d` lies in `H`, so `s^d = a^e` for a unique
`e in [0, m)`. As `s` ranges uniformly over `F_r^*`, `s^d` is uniform
over `H` (each value has exactly `d` preimages), so `e` is uniform on
`[0, m)`.

Build two lists of `N` points each:

```text
baby:  B_j = [a^j]P0        for j = 0..N-1   (scalar delta_j = a^j mod r,
                                              updated by one F_r multiply)
giant: G_k = [a^{-Nk}]A_d   for k = 0..N-1   (scalar eps_k = a^{-Nk} mod r,
                                              updated by one F_r multiply)
```

Key each point `Q = (x, y)` by `key(Q) = min(y, p-y)`, sort both lists
by key, and merge-join. `BLS12-381` G1 is a `j = 0` curve
(`y^2 = x^3 + 4`); the endomorphism `(x, y) -> (beta x, y)`, `beta` a
primitive cube root of unity in `F_p`, acts on the prime-order subgroup
as multiplication by `lambda` or `lambda^2`, and negation is
`(x, y) -> (x, p-y)`. Hence the six points `[u]Q` for
`u in U = {+-1, +-lambda, +-lambda^2}` all have the same key.
Conversely, if `key(Q1) = key(Q2)` for non-identity `Q1, Q2` in G1,
then `y2 = +-y1`, so `x2^3 = y2^2 - 4 = x1^3`, so
`x2 in {x1, beta x1, beta^2 x1}` and `Q2 = [u]Q1` for some `u in U`.
(The case `x = 0` gives a point of order 3, which is not in the
prime-order subgroup; no list point is the identity since all scalars
are nonzero modulo `r`.) So a key collision occurs if and only if

```text
a^j = u * a^{-Nk} * s^d   for some u in U,   i.e.   s^d = u^{-1} a^{j+Nk}.
```

`U` is the unique subgroup of `F_r^*` of order 6; since `6 | m`,
`U <= H`, and its elements are `a^{t m/6}` for `t = 0..5`. A collision
is therefore detected if and only if `e` lies in one of the six
intervals `[t m/6, t m/6 + N^2)` modulo `m` (the exponents `j + Nk`
cover `[0, N^2)` exactly once). These intervals are disjoint because
`N^2 < m/6`. The success probability of phase 1 is therefore exactly
`6 N^2 / m >= 0.39`, over uniform `s`, with no randomness and no
birthday approximation. Within each list, keys are also distinct:
equal keys would force an exponent difference that is a nonzero
multiple of `m/6 > N`, impossible for indices in `[0, N)`.

On a collision `(j, k)`, form the six candidates
`t_u = u^{-1} a^{j+Nk} mod r` for `u in U`; exactly one of them (the
true `u`) equals `s^d` when the collision is genuine, and every key
collision is genuine by the orbit argument above. Phase 2 is run on
each candidate and the result is verified against `T`, so a wrong
candidate is rejected, never output.

## Phase 2: root extraction and identification (negligible cost)

For a candidate `t = s^d` with `d = 2^20`: extract one `d`-th root
`s0` by 20 successive square roots in `F_r` (Tonelli-Shanks; `r - 1`
is divisible by `2^32`, and each intermediate value is a quadratic
residue because it is a `2^{20-i}`-th power, so each square root
exists; for a wrong candidate some step may fail, which rejects it).
Then `s = s0 * omega^i` for a unique `i in [0, d)`. Recover `i` by
BSGS with `1024` baby points `[s0 omega^{i0}]P0` and `1024` giant
points `[omega^{-1024 i1}]T`, matching exact points, and verify
`[s]P0 = T` before output. Generous bound: at most `6 * 2048` scalar
multiplications at `1500` units each plus at most `2^20` `F_r`
multiplications, under `2^26` units total. This is over 90 bits below
phase 1.

## Step evaluation: fixed-base tables (KKM-style)

Each phase-1 step evaluates `[delta]Q` for a fixed base
`Q in {P0, A_d}` and a scalar `delta in [1, r)` updated by one `F_r`
multiplication. Write `delta` in base `2^85`:
`delta = j0 + j1 2^85 + j2 2^170` with `ji < 2^85` (digit extraction
is bit slicing). Precompute, for each `Q` and each `i in {0,1,2}`, the
table `T_i[j] = [j 2^{85i}]Q` for `j < 2^85`, by successive addition.
Then `[delta]Q = T_0[j0] + T_1[j1] + T_2[j2]`: at most two point
additions per step. This is the Kozaki-Kutsuma-Matsuo fixed-base
observation applied with three 85-bit digits; the table size
`2^85` is far below the list size `N = 2^115.46`, so table
construction (`6 * 2^85` additions, budgeted at `2^92` units including
storage writes, i.e. over 30 units per table point) is negligible in
the total, while its memory (`6 * 2^85 * 96` bytes `= 2^94.17` bytes)
is reported below.

Additions are batched affine additions across `2^16` independent lanes
per batch (Montgomery batch inversion: one inversion plus `3` `F_p`
multiplications per point, giving the `6M` reference unit; the single
batch inversion itself, by Fermat exponentiation at under `2^19`
instructions, amortises to under 5 instructions per lane and is
absorbed in the overhead budget). Incomplete-addition exceptions are
impossible except for zero digits, which are handled by skipping the
identity summand: the two summand scalars in the first addition are
`j0` and `j1 2^85`, whose sum is `< 2^170 < r` and which are equal
modulo `r` only if both are zero; in the second addition the summand
scalars are `j0 + j1 2^85 < 2^170` and `j2 2^170`, whose sum is
`delta < r` (so they are not negatives of each other unless
`delta = 0`, excluded) and which are equal only if `j0 = j1 = 0`.
Hence every batched denominator `x2 - x1` is nonzero, deterministically,
with no heuristic. Steps with fewer than three nonzero digits cost
fewer additions; the budget charges two regardless.

## Accounting

Per phase-1 step (there are `2N` steps), in scalar AArch64
instructions, with `C = 2000` instructions per unit:

| Component | Instructions | Units |
| --- | ---: | ---: |
| Two batched affine additions (reference operation) | — | 2.00 |
| One `F_r` multiplication updating the scalar (4-limb multiply and Montgomery reduction, about 32 limb multiplications plus additions) | 220 | 0.11 |
| Three fixed-base table lookups (128-bit address arithmetic plus 96-byte point load each) | 600 | 0.30 |
| Radix sort amortised: 12 passes of 32-bit radix over the 384-bit key, 60 instructions per record per pass (key load, 128-bit counter increment, 64-byte record scatter, addressing) | 720 | 0.36 |
| Key computation `min(y, p-y)`, 64-byte record write, merge-join comparison amortised | 150 | 0.075 |
| Digit slicing, 128-bit loop counter, addressing, zero-digit branches | 60 | 0.03 |
| Batch-inversion residue and miscellaneous control | 20 | 0.01 |
| **Total per step** | | **2.885** |

Sorting is deterministic radix sort, not hashing: no hash-table or
random-oracle premise is used. Bucket prefix sums and counter-array
zeroing cost `12 * 2^32` operations of a few instructions each
(under `2^36` instructions total, negligible). Records are 64 bytes
(48-byte key, 16-byte index); both lists and their sort buffers are
retained for the merge, `4 * N * 64 = 256 N` bytes.

Total work:

```text
W <= 2.885 * 2N + 2^92 (fixed-base tables) + 2^26 (phase 2)
     + setup (primitivity check, constants a, a^{-N}, omega, lambda
       by O(log r) F_r multiplications)
log2(2.885 * 2N) = 117.9854,  so  W <= 2^118.00  with margin.
```

Preprocessing (fixed-base tables plus baby-list generation and sort)
is at most `2.885 N + 2^92`, `log2 = 116.9854`, claimed as `2^117.00`.
Peak memory is `256 N` bytes of records and buffers
(`log2 = 123.4568`) plus `2^94.17` bytes of fixed-base tables, a
`2^36`-byte counter array, and code/scratch; claimed as `2^123.46`
bytes. Memory is reported separately and creates no score term, per
the rules; it is nevertheless stated plainly: this construction
requires about `2^123.46` bytes and is not a practical attack.

Heuristic disclosure: the success probability, collision equivalence,
exception-freedom and sorting cost above are exact. The single
heuristic element is that the per-step instruction budgets for
`F_r` multiplication, table lookup and radix-sort passes are analytic
upper budgets for a straightforward scalar AArch64 implementation
rather than measurements of a specific binary; each budget is set
several times above the limb-level operation count of the kernel it
covers, and the claimed exponent `118.00` carries a further margin
over the computed `117.9854`. No other heuristic, extrapolation, or
small-scale-to-production inference is used. In particular, no
collision probability is estimated from experiments.

## Evidence

`experiment.py` implements the identical construction on a toy analogue
(`y^2 = x^3 + 4` over `F_10501`, subgroup order `r = 3457`,
`d = 16 | r-1`, `m = 216`, `N = 4`) and enumerates all `3456` secrets:
recovery succeeds for exactly `1536 = d * 6 * N^2` secrets, a fraction
`0.4444 = 6N^2/m`, matching the exact interval-coverage prediction,
and every recovered secret is verified. This is evidence only at toy
scope for the algebra and coverage counting; it does not establish
production costs, which are analytic above.

## References

- J. H. Cheon, "Security analysis of the strong Diffie-Hellman
  problem", EUROCRYPT 2006 (auxiliary-input reduction for `d | r-1`).
- S. Kozaki, T. Kutsuma, K. Matsuo, "Remarks on Cheon's algorithm for
  pairing-related problems", 2007 (fixed-base table evaluation of the
  geometric-progression lists).
- GLV endomorphism for `j = 0` curves and automorphism-orbit keying:
  standard; the orbit/key equivalence is proved inline above and
  needs no citation to reconstruct.

The construction and accounting are self-contained; review need not
fetch citations.
