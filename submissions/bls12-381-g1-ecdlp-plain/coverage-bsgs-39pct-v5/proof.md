# bls12-381-g1-ecdlp-plain: 39%-coverage BSGS, keyed index, execution ledger (v5)

Status: ready for independent review. Conditional analytic bound; not a proof, a
qualification, an executed production attack, a novelty claim or a security
estimate. The target profile and `classical-group-work-v2.json` are unchanged.

Revision note. Fifth candidate for this track. V1 and V2 were rejected; V3 was
withdrawn in validation; V4 was rejected because the ledger priced accesses to a
`2^139`-byte table as ordinary scalar loads and did not bound the surround of the
point-generation recurrence. This revision answers that objection directly.
Sections 3 and 4 give an explicit execution model: one complete insert and one
complete worst-case lookup, hop by hop, and one complete generation batch at each
level. The score is then derived from those unit costs rather than from a
closed-form guess, and it moves from 128.448420 to 128.579185.

## 1. Objective and the opening

Given only `T = [x]P0` in BLS12-381 G1 with `x` uniform in `[0, r)` and no
auxiliary powers, recover `x`. Group, field and input keep full production sizes.

```
M = ceil(390001 * r / 1000000)      coverage M/r = 0.390001 > 0.39
m = 2^127                           baby entries
h = ceil(M / m) = 120194554535502995931794138175292242902
m*h - M = 67355771577060219543576824318878942114 > 0
```

`Pr[x < M] = M/r = 0.390001 >= 0.39` by exact counting, subject only to the index
premise of Section 6. The identity `x = 0` is covered and handled explicitly.

## 2. Algorithm

```
Input T in G1 (on curve, [r]T = O).  Parameters m = 2^127, h = ceil(M/m).
If T = O: return 0.

Clear the 2^128 bucket counters.
Insert(key, j):                       # capacity checked BEFORE the write
    idx = H(key)                      # two SipHash-1-3 calls
    c = counter[idx]
    if c >= 40: abort                 # full bucket: fail, no write
    slot[idx][c] = (key, j)
    counter[idx] = c + 1

Baby table, j = 0 .. m-1: Insert(x(jP), j), including the infinity record.

Giant chain, i = 0 .. h-1:
    gamma_i = T - i*(m*P)
    for every stored record j with x(jP) = x(gamma_i):
        a = (i*m + j) mod r;  if [a]P = T: return a
        a = (i*m - j) mod r;  if [a]P = T: return a
Fail after the fixed loops.

Attack-side check: canonical decode, T on G1, [r]T = O, 0 <= a < r, [a]P0 = T.
```

No post-construction scan exists; overflow aborts at the offending insert.

Correctness. Write `x = i*m + j`, `0 <= i < h`, `0 <= j < m` (Euclidean division,
`i = floor(x/m) <= floor((M-1)/m) = h-1`). At step `i`, `gamma_i = [j]P`, so the
table holds a record with the same x-coordinate. `x(gamma_i) = x(jP)` implies
`gamma_i = +-jP`, so `a = i*m +- j`; both candidates are tried and
`[a]P0 = T` accepts the right one. Since `m < r/2`, two indices below `m` share an
x-coordinate only if they sum to `r`, impossible here, so at most one record
matches. The algorithm coins are the two 128-bit PRF keys.

## 3. Point generation: kernel and surround

A batch of width `w` computes `{G_t + S_k : k<w}` from the small table
`{kQ : k<w}` and the starts `{G_t}`, with all denominators `x(S_k) - x(G_t)`
known, so one Montgomery inversion plus `3w` multiplications serves the batch and
each point costs `3M` (formula) + `3M` (amortisation) = 6M = 2,298 instructions.

The surround per point, itemised:

| step | instructions |
| --- | ---: |
| load `S_k` (6 words) | 6 |
| denominator `x(S_k) - x(G_t)` (6-word subtract) | 6 |
| numerator `y(S_k) - y(G_t)` | 6 |
| copy denominator into the inversion work area | 6 |
| write `x`, `y` (12 words) | 12 |
| loop control, index advance | 6 |
| slack (register pressure, bounds checks) | 6 |
| total surround | 48 |

Per batch: setup, hand-off of the small table and start pointers, and completion,
64 instructions. Hence one point costs `1,173` units of a reference operation's
worth of instructions (2,346 against C = 2,000) and one batch inversion costs
`306,464` instructions (306,400 kernel + 64 surround).

`gen(N, blk)` produces `N` points `{k*Q + c}` and returns its addition and
inversion counts:

```
gen(N, blk):
    if N <= 2^10: return N additions, N inversions        # sequential base
    w      = min(blk, max(2^10, N//2))
    blocks = ceil(N / w)
    return N additions + gen(w, 2^10) + gen(blocks, w)
         , blocks inversions + gen(w, 2^10) + gen(blocks, w)
```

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

Every level also builds its own `2^32`-point small table at width 2^10 (`2^22`
batches); the recursion adds that cost at each level, so the totals over-count
those tables by at most four rebuilds. Totals:

```
baby : 170141183500083312998042844565630640142 additions, 39614081266355540835787891740 inversions
giant: 120194554563487971434501195706969339326 additions, 27984975502707057500853791813 inversions
       (+ 4*2^32 additions and + 4 inversions for the at-most-two exceptional batches)
```

## 4. Index access: specified store, hop by hop

Store. `2^128` buckets; a bucket is an 8-byte occupancy counter followed by 40
slots of 64 bytes, 2,568 bytes in total. The array is distributed as `2^96`
shards of `2^32` consecutive buckets each, so one shard is
`2^43.326` bytes and a local byte offset always fits a single 64-bit register.
The 128-bit bucket index splits into a 96-bit shard identifier and a 32-bit local
bucket index; no multiword address arithmetic is needed after the split.

One complete insert, worst case (bucket already holds 39 records):

| hop | step | instructions |
| --- | --- | ---: |
| caller | two SipHash-1-3 calls on the 48-byte x encoding | 512 |
| caller | build request: 128-bit id (2 words), opcode, payload pointer | 16 |
| caller | shard id = high 96 bits (shift, mask, move on 2 words) | 6 |
| caller | local index = low 32 bits (and, move) | 2 |
| caller | local offset = index*2568 + shard base (mul, add, move) | 4 |
| caller | dispatch: queue, frame, completion registration | 120 |
| caller | payload out, 8 words x 8 | 64 |
| shard | read counter, compare with 40, store 8 words, write counter | 12 |
| return | ack, 2 words x 8 | 16 |
| caller | completion handling | 16 |
| | **total** | **768** |

One complete worst-case lookup (bucket at capacity, two records returned):

| hop | step | instructions |
| --- | --- | ---: |
| caller | two SipHash-1-3 calls | 512 |
| caller | request, shard select, local index, offset (as above) | 28 |
| caller | dispatch | 120 |
| shard | read counter | 2 |
| shard | scan all 40 slots: 6 loads, 6 compares, 6 branches, 4 addressing each | 880 |
| return | up to two matching records, 2 x 8 words x 8 | 128 |
| caller | completion and status | 24 |
| | **total** | **1,694** |

The scan bound charges all 40 slots whatever the occupancy, so it does not depend
on the data or the keys. Two records are returned because a record's x-coordinate
can match for `j` and for `r-j`; the count is bounded by two as argued in
Section 2. Counter clear before the build: `2^128` counters at 4 instructions
each, `2^130`, its own ledger line.

Exceptions. For the baby table `x(kP) = x(t*w*P)` would need `k = +-t*w (mod r)`,
impossible for `1 <= t` and `k < w`, and `t = 0` is the identity batch, so the
baby table has no exceptional batch. For the giant chain `x(S_k) = x(G_t)` means
`T = (k -+ t*w)D`; each case is one equation in `i = t*w +- k`, so at most two of
the `h` giant points are exceptional. A zero batch product detects the case and
the affected batch is recomputed with the identity or doubling rule; four extra
batch passes are charged.

## 5. Instruction ledger and score

| Component | Count | Instructions |
| --- | ---: | ---: |
| counter clear (2^128 x 4) | 2^128 | 1361129467683753853853498429727072845824 |
| baby points, all levels (x 2,346) | 170141183500083312998042844565630640142 | 399151216491195452293408513350969481773132 |
| baby batches (x 306,464) | 39614081266355540835787891740 | 12140289801212384466698900454207360 |
| baby inserts (m x 768) | 170141183460469231731687303715884105728 | 130668428897640369969935849253798993199104 |
| giant points, all levels + 4 passes (x 2,346) | 120194554563487971434501195706969339326 | 281976425005942780985339805128550070058796 |
| giant batches (x 306,464) | 27984975502707057500853791813 | 8576387532461615669941656454179232 |
| giant lookups (h x 1,694) | 120194554535502995931794138175292242902 | 203609575383142075108459270068945059475988 |
| fixed: 2^24 reserve, four scalar multiplications | - | 20297752 |

Total **1016766795962281765884997072872547606037188** instructions
(`2^139.544969`), i.e. `W = 254191698990570441471249268218136901509297/500 =
2^128.579184523471` after the single division by `C = 2,000`.

Submitted `time_log2` = **128.579185** = `25715837/200000`, rounded **up**.
Preprocessing (counter clear, whole baby table and its inserts) is
**2^127.642471** (exact `127.642470570541`, rounded up), included in `W` with no
reuse credit. The giant half is `2^138.478779` instructions against
`2^138.604553` for preprocessing, a 0.126-bit balance.

Peak memory: slots `2^128*40*64`, counters `2^128*8`, giant batch buffers
`2^32*96`, shard metadata `2^96*64`, 1 MiB reserve, 2^10 base table:
**873845118258040576574858909491179897798656 bytes = 2^139.326430** (exact
`139.326429487131`, rounded up). Advice = 0 bytes.

The eight rows above sum exactly to the stated total; `ledger.py` prints the
level table and the totals from the same code path and the sum was checked
against the integer total before submission.

## 6. Success probability and the index premise

**(a)** `Pr[x < M] = M/r = 0.390001`, exact by counting.

**(b)** The index is `SipHash(K1,x) || SipHash(K2,x)` with fresh 128-bit keys.
V1 used a multiplicative fold, which was seed-invariant (multiplication by an odd
constant is a bijection on `Z/2^k`, so it only permuted bucket labels); a keyed
PRF has no such invariance, so different keys give different assignments.

**(c)** Model SipHash-1-3 as a PRF: for each key the `m` keys map to `2^128`
buckets like balls into bins with `lambda = 1/2`. A Poisson tail plus a union
bound over `2^128` buckets gives `Pr[some bucket reaches a 41st insert] <=
2^-78.2`. The insert checks the counter before writing, aborts on a full bucket,
and is observable. Success is `0.390001 * (1 - 2^-78.2) > 0.39`.

H1 (PRF/random-function model) is disclosed. Support: SipHash is a standard keyed
PRF and the random-function model is the usual basis for hash-table occupancy.
Limitations: a model, not a theorem; no production-size build was executed; the
experiment checks mechanism, boundaries and seed sensitivity on small groups only.
Scope: success probability only — the cost bound charges the full scan, and an
aborted build returns failure before any giant work.

## 7. Memory, verification and failure paths

Peak memory is stated above. Live buffers are reconciled in Section 3's level
table: the sequential base table, the current level's `2^32`-point small table,
the current level's starts (at most `2^63*48 = 2^68.6` bytes at baby level 1), and
the `2^32*96` giant buffer; the largest is 70 orders of magnitude below the index.

Verification is the attack-side check of Section 2, run before returning.
Unsuccessful inputs (`x >= M`) exhaust all `h` steps, all `h` lookups and both
verification multiplications, which the bound covers. A bucket overflow aborts
during the build. Malformed inputs are rejected before table work.

## 8. Alternatives

Sorted baby table with merge sort and binary search: the sort alone is `m*L*672`
instructions, `2^130.39` units at `m = 2^125`, and the variant optimises to about
`2^131.17`, 2.6 bits worse. Under the protected 6M convention an addition costs
2,298 instructions, so `m log m` record operations are not negligible against
`2m` additions, unlike on secp256k1 where the reference charges a full inversion
per addition. Pollard rho is not analysed and this candidate is not claimed to be
the cheapest known method.

## 9. Evidence, limitations, provenance

`experiment.py` exhausts every scalar in `[0, m*h)`, records both sides of the
coverage boundary, checks the identity, the capacity-checked index, and the seed
behaviour of the fold versus the keyed index. `ledger.py` derives every integer
from the execution model of Sections 3 and 4. Neither establishes production
cost, production occupancy or BLS12-381 hardness.

Limitations: analytic instruction bound, not a measurement; H1 is a model; memory
`2^139.3` bytes is astronomical and the store is a specified abstraction, not an
implementation; 39% coverage fails on inputs at or above `M`; no comparison with
rho; no baseline is qualified for this track.

Provenance: textbook BSGS with Montgomery batch inversion, SipHash-1-3, and a
bucketed index. The unpromoted `submissions/secp256k1-ecdlp` control was read as
a structural comparator only; no file, code, constant or price is reused. All
five candidates for this track are this session's own work.

References: [HAC 3.6](https://cacr.uwaterloo.ca/hac/about/chap3.pdf);
[Montgomery 1987](https://dl.acm.org/doi/10.1090/S0025-5718-87-00112-8);
[SipHash](https://github.com/veorq/SipHash).
