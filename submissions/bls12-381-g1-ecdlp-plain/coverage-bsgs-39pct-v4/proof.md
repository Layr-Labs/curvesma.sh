# bls12-381-g1-ecdlp-plain: 39%-coverage BSGS with a keyed index, v4

Status: ready for independent review. Conditional analytic accounting bound; not
a proof, a qualification, an executed production attack, a novelty claim or a
security estimate. The target profile and `classical-group-work-v2.json` are the
protected inputs; this document changes neither.

Revision note. Fourth candidate for this track. V1 was rejected for
downward-rounded bounds, an uncharged bucket-counter clear, and a seed that could
not randomise a multiplicative fold. V2 fixed those and was rejected because its
declared score rational (`64102381/500000` = 128.204762) was not the value of its
own ledger, and because it described a post-construction scan of all 2^128
counters that the ledger never charged. V3 fixed both of those; it was withdrawn
before a verdict while in validation. The reason for withdrawing it was that its
inversion line `2^95 + 1` accounted only for the level-0 batches and left the
block-start hierarchy unreconciled: building the 2^95 starts itself needs
`2^63` batches at the next level, so the exact instruction total in v3 was
inconsistent with its own construction, even though the effect is
`2^81.2 / 2^139.4 = 2^-58` and does not move any declared logarithm at six
decimals. This revision replaces the closed-form counts with an explicit
level-by-level evaluation of the same recursion. Section 5 prints that
reconciliation, and `ledger.py` derives every number from it.

## 1. Objective and the opening

Given only `T = [x]P0` in BLS12-381 G1 with `x` uniform in `[0, r)` and no
auxiliary powers, recover `x`. The group, field and input keep their full
production sizes.

```
M = ceil(390001 * r / 1000000)      coverage M/r = 0.390001 > 0.39
m = 2^127                           baby entries
h = ceil(M / m) = 120194554535502995931794138175292242902
```

`m*h >= M` (`m*h - M = 67355771577060219543576824318878942114`), so the table
covers `0 .. m*h-1` and every `x < M` is inside the covered interval:

```
Pr[x < M] = M/r = 0.390001  >=  0.39
```

by exact counting over the uniform scalar, with `1e-6` of slack for the single
probabilistic premise of Section 6. The identity target `x = 0` is covered and is
handled explicitly.

Priced on the ledger below, `2*sqrt(r) = 2^128.43` reference operations cover the
whole group before index overhead. 39% coverage optimises to `2^128.448`.

## 2. Algorithm

```
Input T in G1 (on curve, [r]T = O).  Parameters m = 2^127, h = ceil(M/m).
If T = O: return 0.

Clear the 2^128 bucket counters.
Insert(key, j):                       # capacity checked BEFORE the write
    idx = H(key)                      # two SipHash-1-3 calls, 512 instructions
    c = counter[idx]                  #  1 load
    if c >= 40: abort                 #  1 compare, 1 branch: full bucket, no write
    slot[idx][c] = (key, j)           #  8 stores
    counter[idx] = c + 1              #  1 store

Baby table, for j = 0 .. m-1: Insert(x(jP), j), including the infinity record
(j = 0).  Retain y for the block construction only.

Giant chain, for i = 0 .. h-1:
    gamma_i = T - i*(m*P)
    look up x(gamma_i)                # hash, counter load, full 40-slot scan
    for every stored record j with x(jP) = x(gamma_i):
        a = (i*m + j) mod r;  if [a]P = T: return a
        a = (i*m - j) mod r;  if [a]P = T: return a
Exhaust the fixed loops; fail.

Attack-side check: decode T and a canonically, require T on G1 and [r]T = O,
0 <= a < r, and accept exactly when [a]P0 = T.
```

There is no post-construction scan. Overflow is detected at the offending insert,
before any write to a full bucket, so the failure path is exactly what the insert
price covers and the memory bound is never exceeded at run time.

Correctness for `x < M`. Write `x = i*m + j` with `0 <= i < h` and `0 <= j < m`;
this is Euclidean division because `i = floor(x/m) <= floor((M-1)/m) = h-1`. At
giant step `i`, `gamma_i = (x - i*m)P = [j]P`, so the index holds a record with
the same x-coordinate. If `x(gamma_i) = x(jP)` then `gamma_i = +-jP`, so either
`a = i*m + j = x` or `a = i*m - j = x (mod r)`; both are tried and the
attack-side equality check accepts the correct one. Since `m < r/2`, two indices
below `m` share an x-coordinate only if they sum to `r`, which cannot happen, so
at most one record matches and two verification multiplications are charged to be
safe.

No randomness chooses `m`, `h` or the walk. The algorithm coins are the two
128-bit PRF keys of Section 4.

## 3. Batched affine arithmetic and its exact hierarchy

The protected reference operation is the 6M batched incomplete affine G1
addition (`S = M`, `A = 0`), pinned at `6 * 383 = 2,298` instructions against
`C = 2,000`. Charging 2,298 and dividing by 2,000 is conservative by 15% on the
dominant term and never double counts an addition and its implementation.

A sequential affine chain cannot amortise its inversions, so both chains use a
batch decomposition that makes every denominator known in advance.

`gen(N, blk)` produces `N` points `{k*Q + c}` for a fixed offset `c`:

```
gen(N, blk):
    if N <= 2^10: return N additions, N inversions        # sequential base
    w      = min(blk, max(2^10, N//2))                    # batch width, w < N
    blocks = ceil(N / w)
    return N additions + gen(w, 2^10) + gen(blocks, w)
         , blocks inversions + gen(w, 2^10) + gen(blocks, w)
```

A batch of width `w` computes `{t*w*Q + c + k*Q : k<w} = G_t + S_k` with all
denominators `x(S_k) - x(G_t)` known, so one inversion plus `3w` multiplications
serves the batch (Montgomery batch inversion), and each point costs
`3M` formula + `3M` amortisation = 6M. The recursion terminates at sequential
2^10-point tables, charged one inversion and one addition per point.

Level-by-level result for the baby table (`N = 2^127`) and the giant chain
(`N = h`):

| chain | points N | batch width | batches = inversions |
| --- | ---: | ---: | ---: |
| baby 0 | 2^127 | 2^32 | 2^95 |
| baby 1 | 2^95 | 2^32 | 2^63 |
| baby 2 | 2^63 | 2^32 | 2^31 |
| baby 3 | 2^31 | 2^30 | 2 |
| baby base | 2 | 1 | 2 |
| giant 0 | 2^126.499 | 2^32 | 2^94.499 |
| giant 1 | 2^94.499 | 2^32 | 2^62.499 |
| giant 2 | 2^62.499 | 2^32 | 2^30.499 |
| giant 3 | 2^30.499 | 2^29.5 | 2 |
| giant base | 2 | 1 | 2 |

Every level also builds its own `2^32`-point small table with width 2^10, which
is `2^22` batches; `gen` is memoised but the cost is added at each level, so the
reported totals over-count those tables by at most four rebuilds
(`4 * 2^32` additions, `4 * 2^22` inversions) rather than under-counting.
Summing the recursion gives

```
baby :  additions 170141183500083312998042844565630640142
        inversions 39614081266355540835787891740
giant:  additions 120194554563487971434501195706969339326  (+ 4*2^32 exception passes)
        inversions 27984975502707057500853791813          (+ 4)
```

Exceptional denominators. For the baby table `jP = (t*w)P + kP`; `x(kP) = x(t*w*P)`
would need `k = +-t*w (mod r)`, impossible for `1 <= t` and `k < w`, and `t = 0`
is the identity batch, so the baby table has no exceptional batch. For the giant
chain `x(S_k) = x(G_t)` means `T = (k -+ t*w)D` with `D = -m*P`; each case is one
equation in `i = t*w +- k`, so at most two of the `h` giant points are
exceptional. A batch inversion detects a zero denominator through a zero product
and the affected batch is recomputed with the identity or doubling rule. At most
two batches are affected; four extra batch passes are charged, and they appear
above as the `+4*2^32` additions and `+4` inversions.

The giant chain is processed batch by batch: compute `2^32` giant points, look
each up, discard. The buffer stays at `2^32 * 96` bytes instead of holding `h`
giant x-coordinates.

## 4. Index structure

The index is a bucketed table with a fixed capacity, chosen because the
sorted-table alternative is dominated by its own comparison and move cost under
this reference price (Section 9).

* `2^128` buckets, capacity 40 slots, slot `(x, j)` = 6 + 2 words = 64 bytes,
  plus one 8-byte counter per bucket.
* Bucket index, 128 bits: run SipHash-1-3 twice on the 48-byte x encoding with
  two independent fresh 128-bit keys `K1`, `K2`; the index is
  `SipHash(K1,x) || SipHash(K2,x)`. Cost 512 instructions, charged 256 per call.
* Insert: 544 instructions — hash 512, counter load 1, capacity compare 1,
  branch 1, address 2, eight word stores 8, counter store 1, loop and addressing
  10, rounded up from 536.
* Lookup: 1,394 instructions — hash 512, counter load 2, and a full 40-slot scan
  at 22 instructions per slot (6 loads, 6 compares, 6 branches, 4 addressing).
* Counter clear before the build: 2^128 counters at 4 instructions each,
  `2^130` instructions, charged as its own ledger line.

The cost bound is independent of the data and of the keys. The keys only decide
whether the build fits, which Section 6 bounds.

## 5. Instruction ledger

Kernels, all on 64-bit words (`tracks/docs/COST_MODEL.md`):

| Kernel | Instructions |
| --- | ---: |
| 6M batched incomplete affine addition | 2,298 |
| field inversion (p-2, <= 381 squarings + <= 381 muls + overhead) | 306,400 |
| keyed index hash (two SipHash-1-3 calls) | 512 |
| record insert, capacity checked before the write | 544 |
| bucket lookup, capacity 40 | 1,394 |
| bucket counter clear (per bucket) | 4 |

Exact components (`ledger.py` recomputes all of them):

| Component | Count | Instructions |
| --- | ---: | ---: |
| counter clear (2^128 x 4) | 2^128 | 1361129467683753853853498429727072845824 |
| baby additions, all levels | 170141183500083312998042844565630640142 | 390984439683191453269502456811819211046316 |
| baby inversions, all levels | 39614081266355540835787891740 | 12137754500011337712085410029136000 |
| baby inserts (`m` x 544) | 170141183460469231731687303715884105728 | 92556803802495262062037893221440953516032 |
| giant additions, all levels + 4 exception passes | 120194554563487971434501195706969339326 | 276207086386895358356483747734615541771148 |
| giant inversions, all levels + 4 | 27984975502707057500853791813 | 8574596494029442418261601811503200 |
| giant lookups (`h` x 1,394) | 120194554535502995931794138175292242902 | 167551209022491176328921028616357386605388 |
| fixed: 2^24 decode/encode reserve, four scalar multiplications | - | 20297752 |

Total: **928660689075107997911578755160972026721660** instructions, i.e.
`W = 46433034453755399895578937758048601336083/100 = 2^128.448419171534`
target-group-operation equivalents after dividing once by `C = 2,000`.

Submitted `time_log2` = **128.448420**, the exact rational `6422421/50000`,
rounded **up** from `128.448419171534`.

Preprocessing (counter clear, whole baby table, index, block starts) is
**2^127.510962** units, exact `127.510961955661`, rounded up, and is included in
`W` with no reuse credit. The giant chain is `2^138.348826` instructions against
`2^138.472691` for preprocessing, so the halves balance to 0.12 bits.

The eight row totals above sum exactly to the stated total; `ledger.py` prints
the level table and the totals from the same code path, and the sum was verified
against the integer total before submission.

## 6. Success probability and the index premise

**(a) Counting.** `Pr[x < M] = M/r = 0.390001`, exact.

**(b) Why the index needs a keyed function.** V1 folded the six x words into two
64-bit halves and multiplied each by a fresh odd constant. Multiplication by an
odd constant modulo 2^64 is a bijection, so changing it only permuted bucket
labels of the fixed fold and the multiset of occupancies was identical for every
seed: overflow happened for all seeds or none, and an ideal random-function
calculation was not support for that premise. The index is now
`SipHash(K1,x) || SipHash(K2,x)` with fresh 128-bit keys, a keyed pseudorandom
function whose output is not a permutation of the unkeyed input's image, so
different keys give different assignments and different occupancies.

**(c) The bound and the failure path.** Model SipHash-1-3 as a PRF, so that for
each key the `m` table keys map to the `2^128` buckets like balls into bins
(`lambda = m/2^128 = 1/2`). A Poisson tail bound plus a union bound over `2^128`
buckets gives `Pr[some bucket reaches a 41st insert] <= 2^-78.2` per key. The
insert checks `counter[idx] >= 40` before writing, so the offending insert aborts
with no write outside the bucket; the abort is observable and costs nothing
beyond the already-charged insert. Success is therefore
`0.390001 * (1 - 2^-78.2) > 0.39`, with 19 orders of magnitude of margin.

Disclosed heuristic H1: the PRF/random-function model for SipHash-1-3. Support:
SipHash is a standard keyed PRF, and the random-function model for keyed hashing
is the usual basis for hash-table occupancy bounds. Limitations: a model, not a
theorem; no production-size build was executed; the experiment of Section 10
checks the mechanism, the coverage boundary and seed sensitivity on small groups
only. Scope: success probability only. The cost bound charges the full 40-slot
scan for every lookup, so it does not depend on H1, and an aborted build returns
failure rather than an undercharged run.

## 7. Memory, preprocessing and advice

Peak memory: `2^128 * 40 * 64` bytes of slots, plus `2^128 * 8` bytes of bucket
counters, plus `2^32 * 96` bytes of giant batch buffers, plus 1 MiB reserve and a
2^10-point sequential base table:
**873845118252969974173945991885193084977152 bytes = 2^139.326430**, exact
`139.326429487122`, rounded **up**. The `2^133` bytes needed for `m` 64-byte
records is forced by the construction; the remaining factor buys the fixed
40-slot scan bound and the capacity headroom. Nonuniform advice is 0 bytes.
Memory is supplementary under the track rules and carries no tie-break.

Live buffers, reconciled against the hierarchy: the sequential base table
(`2^10 * 48` bytes), the current level's small table (`2^32 * 48` bytes), the
current level's batch starts (`up to 2^63 * 48` bytes at baby level 1), and the
giant batch buffer (`2^32 * 96` bytes). The largest of these is
`2^63 * 48 = 2^68.6` bytes, 70 orders of magnitude below the declared index, so
the declared peak stands.

## 8. Verification and failure paths

Decode `T` and the returned scalar canonically, require `T` on the G1 curve with
`[r]T = O` and `0 <= a < r`, and accept exactly when `[a]P0 = T`. The attack runs
the same check before returning. Unsuccessful inputs (`x >= M`) exhaust all `h`
giant steps, all `h` lookups and both verification multiplications; that work is
inside the declared bound. A bucket overflow aborts during the build, before any
giant work, and is counted as failure. Malformed or off-curve inputs are rejected
before any table work. No output is derived from a stored answer.

## 9. Alternatives priced on the same ledger

Sorted baby table, following the shape of the secp256k1 accounting control (merge
sort on `(x, j)` records, binary search per giant step, key compare
`16*6+64 = 160`, record move `16*8+64 = 192`): the sort alone costs `m*L*672`
instructions, `2^130.39` units at `m = 2^125`. Re-optimising `m` under that term
gives a best of about `2^131.17`, 2.7 bits worse than this index. The reason is
the reference price: under the protected 6M convention an addition costs 2,298
instructions, so `m log m` comparisons and record moves are no longer negligible
against `2m` additions. The secp256k1 ledger charges a full inversion per affine
addition (2^26 word operations), which is why sorting is cheap there; its
numerical prices do not transfer here.

A negation-class Pollard rho walk is not analysed. Under this normalisation it is
of comparable order and relies on a collision-time heuristic instead of the exact
counting argument used here. This candidate makes no claim to be the cheapest
known method.

## 10. Evidence, limitations, provenance

Evidence at its actual scope: `experiment.py` exhausts every scalar in
`[0, m*h)`, not only `[0, M)`, using the same x-coordinate lookup key and the
same +- recovery rule as the algorithm, and records the two sides of the coverage
boundary (`M-1` and `M`), the identity, the fixed-capacity index, and the seed
behaviour of both index designs. `ledger.py` derives every integer from the
recursion and prints the level table. Neither establishes production cost,
production bucket occupancy or BLS12-381 hardness.

Limitations:

* Analytic instruction bound, not a measurement or a full-size execution.
* H1 is a model; the bucket-capacity premise is not a theorem.
* Memory is astronomical (`2^139.3` bytes) and mandatory for this construction.
* Not compared against, and not claimed to beat, Pollard rho or the promoted
  frontier; no baseline has been qualified for this track.
* 39% coverage is a success-probability trade, not a cryptanalytic break: the
  attack fails on the 61% of inputs at or above `M`.

Provenance: textbook baby-step/giant-step with Montgomery batch inversion and a
keyed hash index. The unpromoted `submissions/secp256k1-ecdlp` accounting control
was read as a structural comparator for the coverage fraction and the
table/giant/verify/storage outline; no file, constant or code from it is reused,
and its prices are not transferred. All four candidates for this track are this
session's own work.

References: [generic DLP algorithms, HAC section 3.6](https://cacr.uwaterloo.ca/hac/about/chap3.pdf);
[Montgomery batch inversion](https://dl.acm.org/doi/10.1090/S0025-5718-87-00112-8);
[SipHash](https://github.com/veorq/SipHash).
