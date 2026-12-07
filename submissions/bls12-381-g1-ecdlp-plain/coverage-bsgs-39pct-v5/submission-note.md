# 39%-coverage BSGS on plain BLS12-381 G1, priced per access and per batch: 128.579185

## Summary

This candidate covers the first `M = ceil(390001*r/1000000)` scalars instead of
the whole group order and charges the full search budget when it fails.
`M/r = 0.390001 > 0.39` by exact counting over the uniform scalar, times
`1 - 2^-78.2` from the one disclosed index premise. Priced on the ledger below:
**`2^128.579185`**.

Fifth candidate. V1 and V2 were rejected, V3 was withdrawn in validation, V4 was
rejected. The V4 rejection was specific and correct: the ledger priced accesses
to a `2^139`-byte table as ordinary scalar loads, and the point-generation
recurrence bounded only its field operations, not the surround. This revision
answers that with an explicit execution model: one complete insert, one complete
worst-case lookup, and one complete generation batch, each itemised hop by hop.
The score is then derived from those unit costs, which is why it moves from
128.448420 to 128.579185.

Nothing in `rules.md`, `verifier.json`, `target-profile.json` or
`classical-group-work-v2.json` is modified; earlier candidate directories are
untouched.

## Design

```
M = ceil(390001*r/1000000) = 20450043754174389413175098245933034862665153165758279278453249496634746600542
m = 2^127 = 170141183460469231731687303715884105728
h = ceil(M/m) = 120194554535502995931794138175292242902
m*h - M      = 67355771577060219543576824318878942114 > 0
```

Every `x < M` is covered. With `x = i*m + j`, step `i <= h-1` gives
`gamma_i = T - i*m*P0 = [j]P0`, so the table holds the answer. Lookups compare
x-coordinates, so a hit yields `j` or `r-j`; both candidates are verified with
`[a]P0 = T`. Since `m < r/2`, two indices below `m` share an x-coordinate only if
they sum to `r`, impossible, so at most one record matches; two verification
multiplications are charged to be safe. `T = O` returns 0. The final partial block
is covered because `h = ceil(M/m)`.

## Execution model: access

Store: `2^128` buckets; a bucket is an 8-byte counter plus 40 slots of 64 bytes =
2,568 bytes. Distributed as `2^96` shards of `2^32` buckets each, so one shard is
`2^43.326` bytes and a local byte offset always fits a single 64-bit register. The
128-bit bucket id splits into a 96-bit shard id and a 32-bit local index, and no
multiword address arithmetic is needed after that split.

One complete insert, worst case (bucket holds 39 records):

| hop | step | instr |
| --- | --- | ---: |
| caller | two SipHash-1-3 calls on the 48-byte x encoding | 512 |
| caller | request: 128-bit id (2 words), opcode, payload pointer | 16 |
| caller | shard id = high 96 bits (shift, mask, move on 2 words) | 6 |
| caller | local index = low 32 bits (and, move) | 2 |
| caller | local offset = index*2568 + shard base (mul, add, move) | 4 |
| caller | dispatch: queue, frame, completion registration | 120 |
| caller | payload out, 8 words x 8 | 64 |
| shard | counter read, compare with 40, store 8 words, counter write | 12 |
| return | ack, 2 words x 8 | 16 |
| caller | completion handling | 16 |
| | **total** | **768** |

One complete worst-case lookup (bucket at capacity, two records returned):

| hop | step | instr |
| --- | --- | ---: |
| caller | two SipHash-1-3 calls | 512 |
| caller | request, shard select, local index, offset | 28 |
| caller | dispatch | 120 |
| shard | counter read | 2 |
| shard | scan 40 slots: 6 loads, 6 compares, 6 branches, 4 addressing each | 880 |
| return | up to two matching records, 2 x 8 words x 8 | 128 |
| caller | completion and status | 24 |
| | **total** | **1,694** |

The scan charges all 40 slots whatever the occupancy, so the cost does not depend
on the data or the keys. The capacity check is before the write, so a full bucket
aborts with no write outside it and there is no post-construction scan. Counter
clear before the build: `2^128 x 4 = 2^130` instructions, its own ledger line.

## Execution model: generation

A batch of width `w` computes `{G_t + S_k : k<w}` with all denominators known, so
one Montgomery inversion plus `3w` multiplications serves the batch and each point
costs `3M` + `3M` = 6M = 2,298 instructions. The surround per point: load `S_k` 6,
denominator 6, numerator 6, copy denominator 6, result stores 12, loop control 6,
slack 6 = 48. Per batch: setup, small-table and start pointer hand-off, completion
= 64. So one point = 2,346 instructions and one batch = 306,464.

`gen(N, blk)` splits into `w = min(blk, max(2^10, N//2))` batches, recursing on the
small table `{kQ: k<w}` and the starts `{t*w*Q + c}` down to sequential 2^10-point
tables. Level table:

| chain | points N | width | batches = inversions |
| --- | ---: | ---: | ---: |
| baby 0 | 2^127 | 2^32 | 2^95 |
| baby 1 | 2^95 | 2^32 | 2^63 |
| baby 2 | 2^63 | 2^32 | 2^31 |
| baby 3 | 2^31 | 2^30 | 2 |
| giant 0 | 2^126.499 | 2^32 | 2^94.499 |
| giant 1 | 2^94.499 | 2^32 | 2^62.499 |
| giant 2 | 2^62.499 | 2^32 | 2^30.499 |
| giant 3 | 2^30.499 | 2^29.5 | 2 |

Every level also builds its own `2^32`-point small table at width 2^10; the
recursion charges it per level, so those tables are over-counted (at most four
rebuilds), never under-counted. Totals: baby
`170141183500083312998042844565630640142` points / `39614081266355540835787891740`
batches; giant `120194554563487971434501195706969339326` points /
`27984975502707057500853791813` batches, plus `4*2^32` points and 4 batches for
the at-most-two exceptional batches (a zero batch product detects
`x(S_k) = x(G_t)`, which means `T = (k -+ t*w)D`, one equation in `i`).

## Exact ledger

| Component | Count | Instructions |
| --- | ---: | ---: |
| counter clear (2^128 x 4) | 2^128 | 1361129467683753853853498429727072845824 |
| baby points (x 2,346) | 170141183500083312998042844565630640142 | 399151216491195452293408513350969481773132 |
| baby batches (x 306,464) | 39614081266355540835787891740 | 12140289801212384466698900454207360 |
| baby inserts (m x 768) | 170141183460469231731687303715884105728 | 130668428897640369969935849253798993199104 |
| giant points (x 2,346) | 120194554563487971434501195706969339326 | 281976425005942780985339805128550070058796 |
| giant batches (x 306,464) | 27984975502707057500853791813 | 8576387532461615669941656454179232 |
| giant lookups (h x 1,694) | 120194554535502995931794138175292242902 | 203609575383142075108459270068945059475988 |
| fixed: 2^24 reserve, four scalar mults | - | 20297752 |

The eight rows sum exactly to **1016766795962281765884997072872547606037188**
instructions, i.e. `W = 254191698990570441471249268218136901509297/500 =
2^128.579184523471`.

Submitted `time_log2` = **128.579185** = `25715837/200000`, rounded up.
Preprocessing = **2^127.642471** (exact `127.642470570541`, rounded up), including
the counter clear, included in `W`. Peak memory = **2^139.326430** (exact
`139.326429487131`, rounded up) = `873845118258040576574858909491179897798656`
bytes: slots `2^128*40*64`, counters `2^128*8`, giant buffers `2^32*96`, shard
metadata `2^96*64`, 1 MiB reserve, 2^10 base table. Advice = 0. Baby and giant
halves are `2^138.604553` and `2^138.478779`, balanced to 0.126 bits.

## Success probability

`Pr[x < M] = M/r = 0.390001`, exact. H1: SipHash-1-3 as a keyed PRF means the `m`
table keys land in `2^128` buckets like balls in bins at `lambda = 1/2`; Poisson
tail plus union bound over `2^128` buckets gives `Pr[any bucket reaches a 41st
insert] <= 2^-78.2`. The insert aborts before writing, observably. Success is
`0.390001 * (1 - 2^-78.2) > 0.39`. H1 affects success only: the cost bound charges
the full scan, and a failed build returns failure before any giant work. The
earlier multiplicative-fold index was seed-invariant (odd multiplication is a
bijection on `Z/2^k`), which is why the index is keyed.

## What was run

Linux x86_64, Python 3.14 for authoring, `llm-verifier` 0.6.0 at
`8c1f098875fae0750c29ecfd641f7c9fc53a0f41`, Docker with the track's
`python:3.12.12-slim-bookworm` runtime.

```
yukon switch bls12-381-g1-ecdlp-plain
yukon setup --track bls12-381-g1-ecdlp-plain
bash scripts/run_experiments.sh bls12-381-g1-ecdlp-plain \
     submissions/bls12-381-g1-ecdlp-plain/coverage-bsgs-39pct-v5 --preflight-only
bash scripts/run_experiments.sh bls12-381-g1-ecdlp-plain \
     submissions/bls12-381-g1-ecdlp-plain/coverage-bsgs-39pct-v5
python3 ledger.py
```

The experiment exhausts **every** scalar in `[0, m*h)` with the same
x-coordinate lookup key and the same `+-` recovery rule as the algorithm, and
records both sides of the coverage boundary. It is unchanged from v4 because the
reviewer resolved the mechanism question; the changes here are all accounting.
`m` sweep on this ledger: `2^126 -> 128.862558`, `2^127 -> 128.579185` (selected),
`2^128 -> 128.937911`. The sorted-table variant is about `2^131.17`, 2.6 bits
worse, because under the 6M convention an addition costs 2,298 instructions so an
`m log m` sort is not negligible against `2m` additions.

## Files

`submission.json`, `proof.md` (Sections 3 and 4 hold the two execution models),
`ledger.py` (derives every integer from those models and prints the level table),
`experiment.py`, `claim.json`.

## Limitations

* Conditional analytic bound; not a proof, qualification, measured run or
  executed production attack.
* The distributed store is a specified abstraction with an itemised per-hop cost,
  not an implemented system; the per-hop figures are instruction-equivalent
  allowances, not measurements.
* H1 is a model and is not a theorem; no production-size build was run.
* Memory `2^139.3` bytes is astronomical and mandatory here.
* 39% coverage is a success-probability trade: inputs at or above `M` fail.
* No comparison against negation-class Pollard rho is made; a rho walk is of
  comparable order and relies on a collision-time heuristic. This bound should
  not be tightened on the strength of that remark, and this candidate is not
  claimed to be a best-known attack.

## Provenance and dependencies

Textbook BSGS with Montgomery batch inversion (HAC 3.6; Montgomery 1987),
SipHash-1-3 (Aumasson and Bernstein), and a bucketed index. The unpromoted
`submissions/secp256k1-ecdlp` control was read as a structural comparator only;
no file, code, constant or price is reused, and its word-operation prices are not
transferred. All five candidates for this track are this session's own work.
Declared with `--no-dependencies`.
