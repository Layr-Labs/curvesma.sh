# bls12-381-g1-ecdlp-plain: 39%-coverage BSGS with a batched-affine table

Status: ready for independent review. Conditional analytic accounting bound; not
a proof, a qualification, an executed production attack, a novelty claim or a
security estimate. The target profile and `classical-group-work-v2.json` are the
protected inputs; this document changes neither.

## 1. Objective and the opening

Given only `T = [x]P0` in BLS12-381 G1 with `x` uniform in `[0, r)` and no
auxiliary powers, recover `x`. The group, the field and the input keep their full
production sizes.

Set

```
M = ceil(390001 * r / 1000000)      coverage M/r = 0.390001 > 0.39
m = 2^127                           baby entries
h = ceil(M / m) = 120194554535502995931794138175292242902
```

The table covers the scalars `0 .. m*h-1`, and `m*h >= M`. Every `x < M` is
inside the covered interval, so

```
Pr[x < M] = M/r = 0.390001  >=  0.39
```

by exact counting over the uniform scalar, with `1e-6` of slack left for the one
probabilistic premise of Section 6. The identity target `x = 0` is inside the
covered interval and is handled explicitly.

This differs from a full-coverage baby-step/giant-step table: `2*sqrt(r) = 2^128.43`
reference operations cover `r` scalars before index overhead, and `2^128.92` with
it, while `2*sqrt(0.390001*r) = 2^127.75` covers 39% and prices at `2^128.20` on
the same ledger, a 0.72-bit reduction. Section 9 prices the full-coverage variant.

## 2. Algorithm

```
Input T in G1 (on curve, [r]T = O).  Parameters m = 2^127, h = ceil(M/m).
If T = O: return 0.

Baby table, for j = 0 .. m-1:  store the record (x(jP), j) in the index of
Section 4, including the infinity record (j = 0).  Retain y for the block
construction only.

Giant chain, for i = 0 .. h-1:
    gamma_i = T - i*(m*P)
    look up x(gamma_i) in the index
    for every stored record j with x(jP) = x(gamma_i):
        a = (i*m + j) mod r;  if [a]P = T: return a
        a = (i*m - j) mod r;  if [a]P = T: return a
Exhaust the fixed loops; fail.

Attack-side check: decode T and a canonically, require T on G1 and [r]T = O,
0 <= a < r, and accept exactly when [a]P0 = T.
```

Correctness for `x < M`. Write `x = i*m + j` with `0 <= i < h` and `0 <= j < m`;
this is the Euclidean division because `i = floor(x/m) <= floor((M-1)/m) = h-1`.
At giant step `i`, `gamma_i = (x - i*m)P = [j]P`, so the index contains a record
with the same x-coordinate. If `x(gamma_i) = x(jP)` then `gamma_i = +-jP`, so
either `a = i*m + j = x` or `a = i*m - j = x (mod r)`; both are tried and the
attack-side equality check accepts the correct one. Distinct baby entries share
an x-coordinate only as `j` and `r-j`, so at most two records match any lookup;
the verification budget is therefore bounded by two scalar multiplications.

No randomness is used to choose `m`, `h` or the walk; the only algorithm coins
are the index seed of Section 4.

## 3. Batched affine arithmetic at the reference price

The protected reference operation is the 6M batched incomplete affine G1
addition (`S = M`, `A = 0`). Its pinned cost is `6 * 383 = 2,298` instructions
against the fixed `C = 2,000`, so charging 2,298 and dividing by 2,000 is
conservative by 15% on the dominant term and never double counts an addition and
its implementation.

A sequential affine chain cannot amortise its inversions, so both chains are
computed with a block decomposition that makes every denominator known in
advance:

* Let `Q` be the step and `n = 2^32`. Build the small table `S_k = kQ`,
  `k = 0..n-1`, and the block starts `G_t = c + t*n*Q`, `t = 0..len/n-1`.
* For a block, `c + (t*n + k)Q = G_t + S_k`. All denominators
  `x(S_k) - x(G_t)` are known, so one Montgomery batch inversion
  (1 inversion + `3n` multiplications) serves the block, and each point costs
  `3M` (formula) + `3M` (batch amortisation) = 6M = one reference operation.
* `S_k` and the block starts are themselves built by the same rule one level
  down; the recursion terminates at sequential tables of 2^11 points, charged at
  `I_FP + 6M` each in the fixed term. Every level's overhead is `O(n * 6M)` and
  is charged explicitly below.

The giant chain is processed block by block: compute `2^32` giant points, look
each up, discard. This keeps the working buffer at `2^32 * 48` bytes instead of
storing `h` giant x-coordinates.

Exceptional denominators. For the baby table the decomposition is
`jP = (t*n)P + kP`; `x(kP) = x(t*n*P)` would need `k = +-t*n (mod r)`, impossible
for `1 <= t` and `k < n`, and `t = 0` is the identity block, so the baby table has
no exceptional block. For the giant chain `x(S_k) = x(G_t)` means
`T = (k - t*n)D` or `T = -(k + t*n)D` with `D = -m*P`; each is one equation in
`i = t*n +- k`, so at most two of the `h` giant points are exceptional. A batch
inversion detects a zero denominator through a zero product, and the affected
block is recomputed with the identity or doubling rule. At most two blocks are
affected; four extra block passes are charged.

## 4. Index structure and its cost bound

The index is a bucketed direct map with a fixed capacity, chosen because the
sorted-table alternative is dominated by its own comparison and move cost under
this reference price (Section 9).

* `2^128` buckets, capacity 40 slots, slot = `(x, j)` = 6 + 2 words = 64 bytes.
* Bucket index: fold the six x words into two 64-bit halves
  (`x0^x2^x4`, `x1^x3^x5`), multiply each by a fresh random odd 64-bit constant,
  concatenate. Cost 20 instructions.
* Insert: read the bucket counter, store the 8-word record, increment. 48
  instructions.
* Lookup: hash, read the counter, scan the bucket comparing six words per slot.
  The bound charges all 40 slots regardless of occupancy:
  `20 + 2 + 40*22 = 902` instructions.

The cost bound is therefore independent of the data and of the seed. The seed
only decides whether the build fits, which Section 6 bounds.

## 5. Instruction ledger

Kernels, all on 64-bit words (Section 3 of `tracks/docs/COST_MODEL.md`):

| Kernel | Instructions |
| --- | ---: |
| 6M batched incomplete affine addition | 2,298 |
| field inversion (p-2, <= 381 squarings + <= 381 muls + overhead) | 306,400 |
| record insert | 48 |
| bucket lookup (capacity 40) | 902 |

Exact components (`ledger.py` recomputes all of them):

| Component | Count | Instructions |
| --- | ---: | ---: |
| baby additions (`m` + 2^95 block starts + 2^32 small table) | 170141183500083312988819472516951048192 | 390984439683191453248307147843953508745216 |
| baby batch inversions (2^95 + 1) | 12137754497185296519330933191781600 | 12137754497185296519330933191781600 |
| baby inserts (`m`) | 170141183460469231731687303715884105728 | 8166776806102523123120990578362437074944 |
| giant additions (`h` + 2^94.5 starts + 2^32 small table + 4 block passes) | 120194554563487971427985435838674464508 | 276207086386895358341510531557273919439384 |
| giant batch inversions | 8574596492033013597480422802912800 | 8574596492033013597480422802912800 |
| giant lookups (`h`) | 120194554535502995931794138175292242902 | 108415488191023702330478312634113603097604 |
| fixed: decode/encode/compare reserve 2^24, four scalar multiplications (383 additions each), base tables | - | 652511256 |

Total: **783773811779564026261727099425060115562804** instructions, i.e.
`W = 195943452944891006565431774856265028890701/500 = 2^128.203704974721`
target-group-operation equivalents after dividing once by `C = 2,000`.

Submitted `time_log2` = **128.203705** (rounded upward to six decimals, the exact
rational `128203705/1000000`).

Preprocessing (whole baby table, index and block starts) is
**2^127.230203058** units and is included in `W` with no reuse credit. The giant
chain is `2^138.142495` instructions, so the two halves of the search are
balanced to within 0.06 bits.

## 6. Success probability and the one heuristic

Two independent premises:

1. `Pr[x < M] = M/r = 0.390001`, exact, by counting over the uniform scalar.
2. The build fits the bucket capacity. With `m = 2^127` keys in `2^128` buckets,
   `lambda = 1/2`. Under the model that the seeded multiplicative fold behaves as
   a random function on the table keys, a Poisson tail bound and a union bound
   over the `2^128` buckets give
   `Pr[some bucket exceeds 40 slots] <= 2^-78.2`. The attack charges the full
   capacity for every lookup, so the cost bound does not depend on this premise;
   only the success probability does, and the build is verified before use, so a
   failed seed is observable.

Combined success: `0.390001 - 2^-78.2 > 0.39`. This clears the threshold with
`1e-6` of slack, which is 19 orders of magnitude larger than the failure term.

Disclosed heuristic H1: the random-function model for the folded multiplicative
hash. Support: the standard random-function/random-oracle treatment of
multiplicative hashing, and the observation that the x-coordinates of `jP` for
`0 <= j < m` show no known algebraic structure. Limitation: it is a model, not a
theorem, and no production-size build was executed; an adversary who could
predict the fold could force overflow, but the challenge distribution is uniform
and the seed is fresh per run. Scope: success probability only, never cost.

## 7. Memory, preprocessing and advice

Peak memory is `2^128 * 40 * 64` bytes for the index plus `2^32 * 48` bytes for
the giant block buffer, the small table, and a 1 MiB reserve:
**871122859317602466466238995025738939334656 bytes = 2^139.321928095**. Nonuniform
advice is 0 bytes; every table is built by the attack and charged. Memory is
supplementary under the track rules and carries no tie-break. The table must hold
at least `m` records of 64 bytes, so `2^133.9` bytes is forced by the construction
and the remaining factor buys the fixed 40-slot scan bound.

## 8. Verification and failure paths

Decode `T` and the returned scalar canonically, require `T` on the G1 curve with
`[r]T = O` and `0 <= a < r`, and accept exactly when `[a]P0 = T`. The attack runs
the same check before returning. Unsuccessful inputs (`x >= M`) exhaust all `h`
giant steps, all `h` lookups and the two verification multiplications; that work
is inside the declared bound. Malformed or off-curve inputs are rejected before
any table work. No output is derived from a stored answer, so no output work is
excluded.

## 9. Alternatives priced on the same ledger

Sorted baby table, following the shape of the secp256k1 accounting control
(merge sort on `(x, j)` records, binary search per giant step, key compare
`16*6+64 = 160`, record move `16*8+64 = 192`, `L = log2 m` passes): the sort alone
costs `m*L*672` instructions, which is `2^130.4` units at `m = 2^125`. Re-optimising
`m` under that term gives a best of `2^131.17`, i.e. 3.0 bits worse than the
bucketed index. The reason is the reference price: under the protected 6M
convention an addition costs 2,298 instructions, so `m log m` comparisons and
record moves are no longer negligible against `2m` additions. The secp256k1
ledger charges a full inversion per affine addition (2^26 word operations), which
is why sorting is cheap there; its numerical prices do not transfer here.

A negation-class Pollard rho walk is not analysed. Under this normalisation it is
of comparable order (`~sqrt(r)` group operations with negligible memory) and it
relies on a collision-time heuristic instead of the exact counting argument used
here. This submission makes no claim to be the cheapest known method, and the
reviewed bound should not be tightened on the strength of this paragraph.

## 10. Evidence, limitations, provenance

Evidence at its actual scope: `experiment.py` checks the coverage argument, the
`+-` ambiguity, the identity case and the fixed-capacity index exhaustively on
small cyclic groups. `ledger.py` recomputes every integer above from the
protected constants. Neither establishes production cost, the production bucket
occupancy, or BLS12-381 hardness.

Limitations:

* Analytic instruction bound, not a measurement or a full-size execution.
* H1 is a model; the bucket-capacity premise is not a theorem.
* Memory is astronomical (`2^139.3` bytes) and mandatory for this construction.
* Not compared against, and not claimed to beat, Pollard rho or the promoted
  frontier; no baseline has been qualified for this track.
* The 39% coverage is a success-probability trade, not a cryptanalytic break: the
  attack fails on the 61% of inputs above `M`.

Provenance: the construction is textbook baby-step/giant-step with Montgomery
batch inversion and a bucketed hash index; no prior Curvesma.sh submission is
reused. The coverage accounting follows the outline of the unpromoted
`submissions/secp256k1-ecdlp` accounting control (coverage fraction, table,
giant search, verification, peak storage), but no file, constant or code from it
is used, and its prices are not reused.

References: [generic DLP algorithms, HAC section 3.6](https://cacr.uwaterloo.ca/hac/about/chap3.pdf);
[Montgomery batch inversion](https://dl.acm.org/doi/10.1090/S0025-5718-87-00112-8).
