# bls12-381-g1-ecdlp-plain: 39%-coverage BSGS, traced generation and traced store (v6)

Status: candidate, **not submitted** — held for peer review. Conditional analytic
bound; not a proof, a qualification, an executed production attack, a novelty
claim or a security estimate. The target profile and
`classical-group-work-v2.json` are unchanged.

Revision note. Fifth rejection (of v5) named two gaps: the point-generation
surround did not cover the modular subtractions, the conditional corrections or
the batch-inversion scratch traffic, and the distributed store's 120-instruction
dispatch and 8-instruction-per-word transfer had no routing algorithm behind
them. This revision replaces both allowances with complete traces: Section 3
traces one point through both batch-inversion passes, and Section 4 traces one
insert and one worst-case lookup through a named topology with per-hop work.
Every number below is summed from those schedules by `ledger.py`.

## 1. Objective and the opening

Given only `T = [x]P0` in BLS12-381 G1, `x` uniform in `[0, r)`, no auxiliary
powers, recover `x`. Group, field and input keep full production sizes.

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
    idx = H(key); c = counter[idx]
    if c >= 40: abort                 # full bucket: fail, no write
    slot[idx][c] = (key, j); counter[idx] = c + 1

Baby table, j = 0 .. m-1: Insert(x(jP), j), including the infinity record.

Giant chain, i = 0 .. h-1:
    gamma_i = T - i*(m*P)
    for every stored record j with x(jP) = x(gamma_i):
        a = (i*m + j) mod r;  if [a]P = T: return a
        a = (i*m - j) mod r;  if [a]P = T: return a
Fail after the fixed loops.

Attack-side check: canonical decode, T on G1, [r]T = O, 0 <= a < r, [a]P0 = T.
```

Correctness. Write `x = i*m + j`, `0 <= i < h`, `0 <= j < m` (Euclidean division,
`i = floor(x/m) <= floor((M-1)/m) = h-1`). At step `i`, `gamma_i = [j]P`, so the
table holds a record with the same x-coordinate; `x(gamma_i) = x(jP)` implies
`gamma_i = +-jP`, so `a = i*m +- j`, and `[a]P0 = T` accepts the right one. Since
`m < r/2`, two indices below `m` share an x-coordinate only if they sum to `r`,
impossible, so at most one record matches. Algorithm coins: the two PRF keys.

Field representation: `2^381-381`-ish prime `p`, elements as 6 little-endian
64-bit limbs, always canonical (`< p`). A modular subtraction of two canonical
elements is `6 SUBS/SBCS` into a 7th borrow flag, then `6 ADCS` to add `p` back
and `6 CSEL` to keep the original when no borrow occurred: 18 instructions. Every
schedule below uses that price.

## 3. Traced point generation

A batch of width `w` computes `{G_t + S_k : k<w}` from the small table
`{kQ : k<w}` and the starts `{G_t}` with all denominators `x(S_k) - x(G_t)` known,
so one Montgomery batch inversion serves the batch. The 6M kernel is 2,298
instructions. One point's complete trace inside the batch:

| # | step | instr |
| --- | --- | ---: |
| 1 | load `x(S_k)`, `y(S_k)`: 12 words | 12 |
| 2 | `den = x(S_k) - x(G_t)`: 6 SUBS/SBCS, 6 ADCS add-back, 6 CSEL | 18 |
| 3 | store `den_k` to scratch | 6 |
| 4 | load running product `prod_{k-1}` | 6 |
| 5 | store `prod_k` (the multiplication itself is in the 3M amortisation) | 6 |
| 6 | reverse pass: load `prod_{k-1}`, `den_k`, `inv_k`; store `inv_k` | 24 |
| 7 | `num = y(S_k) - y(G_t)`: 6 SUBS/SBCS, add-back, select | 18 |
| 8 | `x3 = lambda^2 - x(S_k) - x(G_t)`: two 6-limb modular subtractions | 24 |
| 9 | `y3 = lambda*(x(S_k) - x3) - y(S_k)`: two 6-limb modular subtractions | 24 |
| 10 | store `x3`, `y3`: 12 words | 12 |
| 11 | loop: index advance, bounds check, branch | 8 |
| | **surround per point** | **158** |

One point therefore costs `2,298 + 158 = 2,456` instructions. Per batch:

| # | step | instr |
| --- | --- | ---: |
| 1 | setup: pointers, width, running-product initialisation | 24 |
| 2 | small-table base address, start-point load | 16 |
| 3 | completion: publish batch results, release scratch | 16 |
| 4 | loop control across batches | 8 |
| | **surround per batch** | **64** |

so one batch inversion costs `306,400 + 64 = 306,464` instructions. Both traces
hold `x_R` and `y_R` from input coordinates to stored results: every load, every
six-limb operation with its borrow and add-back, both passes over the prefix
products with their scratch traffic, and the stores are itemised. The protected
`6M` convention sets `A = 0`, so charging the subtractions separately is
conservative, not double counting: they are not part of the six multiplications.

`gen(N, blk)` decomposes the chain into batches and recurses on the small table
and the starts:

```
gen(N, blk):
    if N <= 2^10: return N additions, N inversions        # sequential base
    w = min(blk, max(2^10, N//2)); blocks = ceil(N / w)
    return N + gen(w,2^10) + gen(blocks,w), blocks + ...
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

Small tables are rebuilt per level, so the totals over-count them by at most four
rebuilds. Totals: baby
`170141183500083312998042844565630640142` points,
`39614081266355540835787891740` batches; giant
`120194554563487971434501195706969339326` points,
`27984975502707057500853791813` batches, plus `4*2^32` points and 4 batches for
the at-most-two exceptional batches (a zero batch product detects
`x(S_k) = x(G_t)`, i.e. `T = (k -+ t*w)D`, one equation in `i` for each sign).

## 4. Traced store

Topology. `2^96` shards, each holding `2^32` buckets of 2,568 bytes (8-byte
counter plus 40 slots of 64 bytes) = `2^43.326` bytes, so a local byte offset
always fits one 64-bit register. Routing: a radix-2^16 butterfly over the 96-bit
shard id, parsed as six 16-bit fields, so **six forwarding hops** each way.

Message format. Header 4 words: `[shard_id_hi, shard_id_lo, opcode|length, return_addr]`.
Insert payload 8 words (`x[6]`, `j[2]`); lookup payload 6 words (`x[6]`), which is
the full key the shard compares against its slots. Reply: 1 status word plus up to
two records of 8 words. Every word moved is charged 8 instructions (pack at
source, unpack at destination, queue bookkeeping).

Work at one forwarding processor:

| # | step | instr |
| --- | --- | ---: |
| 1 | read the 2-word destination id | 2 |
| 2 | extract this level's 16-bit field: shift, and | 2 |
| 3 | port table: index*8 + base, load descriptor | 3 |
| 4 | enqueue: store tail slot, increment tail | 4 |
| 5 | decrement TTL | 1 |
| 6 | credit accounting | 2 |
| 7 | loop and control | 6 |
| | **per hop** | **20** |

One complete insert, worst case (bucket holds 39 records):

| hop | step | instr |
| --- | --- | ---: |
| caller | two SipHash-1-3 calls on the 48-byte key | 512 |
| caller | framing: 4-word header, opcode/len, return address, NIC push | 24 |
| fabric out | 6 hops x 20 | 120 |
| caller | payload out: 8 words x 8 | 64 |
| shard | counter read, compare with 40, 8-word store, counter write | 12 |
| fabric back | 6 hops x 20 | 120 |
| shard | ack 2 words x 8 | 16 |
| caller | completion: status, copy, release buffer | 16 |
| | **total** | **884** |

One complete worst-case lookup (bucket at capacity, two records returned):

| hop | step | instr |
| --- | --- | ---: |
| caller | two SipHash-1-3 calls | 512 |
| caller | framing | 24 |
| fabric out | 6 hops x 20 | 120 |
| caller | payload out: the 6-word x-coordinate the shard must compare | 48 |
| shard | counter read | 2 |
| shard | scan 40 slots: 6 loads, 6 compares, 6 branches, 4 addressing each | 880 |
| fabric back | 6 hops x 20 | 120 |
| shard | reply: two records x 8 words x 8 | 128 |
| caller | completion and status | 16 |
| | **total** | **1,850** |

The scan charges all 40 slots whatever the occupancy, so the cost does not depend
on the data or the keys. The capacity check precedes the write, so a full bucket
aborts with no write outside it and there is no post-construction scan. Counter
clear: `2^128 x 4 = 2^130` instructions, its own line.

## 5. Ledger and score

| Component | Count | Instructions |
| --- | ---: | ---: |
| counter clear (2^128 x 4) | 2^128 | 1361129467683753853853498429727072845824 |
| baby points (x 2,456) | 170141183500083312998042844565630640142 | 417866746676204616723193226253188852188752 |
| baby batches (x 306,464) | 39614081266355540835787891740 | 12140289801212384466698900454207360 |
| baby inserts (m x 884) | 170141183460469231731687303715884105728 | 150404806179054800850811576484841549463552 |
| giant points (x 2,456) | 120194554563487971434501195706969339326 | 295197826007926457843134936656316697384656 |
| giant batches (x 306,464) | 27984975502707057500853791813 | 8576387532461615669941656454179232 |
| giant lookups (h x 1,850) | 120194554535502995931794138175292242902 | 222359925890680542473819155624290649368700 |
| fixed: 2^24 reserve, four scalar mults | - | 20297752 |

Sum = **1087190454938227505418812530088921749935828** instructions
(`2^139.641585`), i.e. `W = 271797613734556876354703132522230437483957/500 =
2^128.675800395642` after the single division by `C = 2,000`.

Submitted `time_log2` = **128.675801** = `128675801/1000000`, rounded up.
Preprocessing = **2^127.7433** (exact `127.743299558882`), including the counter
clear, included in `W`. Peak memory = **2^139.326430** (exact
`139.326429487131`) = `873845118258040576574858909491179897798656` bytes. Advice
= 0. Baby and giant halves are `2^138.705632` and `2^138.570772`, balanced to
0.135 bits.

## 6. Success probability

`Pr[x < M] = M/r = 0.390001`, exact. H1: keyed SipHash-1-3 puts the `m` keys into
`2^128` buckets like balls in bins at `lambda = 1/2`; a Poisson tail and a union
bound over `2^128` buckets give `Pr[any bucket reaches a 41st insert] <= 2^-78.2`.
The insert aborts before writing, observably. Success is
`0.390001 * (1 - 2^-78.2) > 0.39`. H1 affects success only: the cost charges the
full scan, and a failed build returns failure before any giant work. The index is
keyed because a multiplicative fold is seed-invariant (odd multiplication is a
bijection on `Z/2^k`), which was v1's defect.

## 7. Memory and failure paths

Peak memory: slots `2^128*40*64`, counters `2^128*8`, giant buffers `2^32*96`,
shard metadata `2^96*64`, 1 MiB reserve, 2^10 base table. Live buffers are
reconciled by the level table: the largest is the baby level-1 starts at
`2^63*48 = 2^68.6` bytes, 70 orders of magnitude below the index. Unsuccessful
inputs exhaust all `h` steps, lookups and verifications, all charged. A bucket
overflow aborts during the build.

## 8. Alternatives, and what this does not claim

A sorted baby table with merge sort and binary search is about `2^131.2` here and
worse once its lookups must also cross the fabric (each binary-search step is a
remote access), so the bucketed index wins on this ledger for a second reason
beyond its sort cost.

A negation-class Pollard rho walk is the main unanalysed alternative. It needs no
distributed store — a distinguished-point table of `2^40` records is `2^46` bytes
and fits one address space — and it scores in the same range under this
normalisation, at the price of a collision-time heuristic instead of exact
counting. This candidate is not claimed to be the cheapest known method and the
reviewed bound should not be tightened on the strength of that remark.

## 9. Evidence, limitations, provenance

`ledger.py` prints both schedules and derives every integer from them;
`experiment.py` exhausts every scalar in `[0, m*h)`, records both sides of the
coverage boundary, and checks the identity, the capacity-checked index and the
seed behaviour of the fold versus the keyed index. Neither establishes production
cost, production occupancy or BLS12-381 hardness.

Limitations: analytic instruction bound, not a measurement; H1 is a model; the
store is a specified abstraction with a per-hop schedule, not an implementation;
memory `2^139.3` bytes is astronomical; 39% coverage fails on inputs at or above
`M`; no rho comparison is claimed; no baseline is qualified for this track.

Provenance: textbook BSGS with Montgomery batch inversion, SipHash-1-3 and a
bucketed index. The unpromoted `submissions/secp256k1-ecdlp` control was read as
a structural comparator only. All six candidates for this track are this
session's own work.

References: [HAC 3.6](https://cacr.uwaterloo.ca/hac/about/chap3.pdf);
[Montgomery 1987](https://dl.acm.org/doi/10.1090/S0025-5718-87-00112-8);
[SipHash](https://github.com/veorq/SipHash).
