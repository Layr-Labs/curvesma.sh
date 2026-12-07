# 39%-coverage BSGS on plain BLS12-381 G1 with traced generation and store: 128.675801

## Summary

Covers the first `M = ceil(390001*r/1000000)` scalars and charges the full search
budget when it fails. `M/r = 0.390001 > 0.39` by exact counting, times
`1 - 2^-78.2` from the single index premise. Priced on the ledger below:
**`2^128.675801`** (`128675801/1000000`).

Sixth candidate; five rejected or withdrawn. The V5 rejection named two gaps: the
point-generation surround did not price the modular subtractions, the conditional
corrections, both input coordinates or the batch-inversion scratch traffic, and
the store's dispatch and per-word transfer had no routing algorithm behind them.
This revision replaces both with complete step traces, and every number in the
ledger is summed from those traces by `ledger.py`.

## Design

```
M = ceil(390001*r/1000000) = 20450043754174389413175098245933034862665153165758279278453249496634746600542
m = 2^127 = 170141183460469231731687303715884105728
h = ceil(M/m) = 120194554535502995931794138175292242902
m*h - M      = 67355771577060219543576824318878942114 > 0
```

Every `x < M` is covered. With `x = i*m + j`, step `i <= h-1` gives
`gamma_i = T - i*m*P0 = [j]P0`; a lookup compares x-coordinates, so a hit yields
`j` or `r-j` and both candidates are verified with `[a]P0 = T`. Since `m < r/2`,
two indices below `m` share an x-coordinate only if they sum to `r`, impossible,
so at most one record matches. `T = O` returns 0. The final partial block is
covered because `h = ceil(M/m)`.

## Traced generation (158 instructions per point)

Field elements are six 64-bit limbs, canonical. A modular subtraction is
`6 SUBS/SBCS`, then `6 ADCS` to add `p` back and `6 CSEL` to keep the original
when there was no borrow: 18 instructions.

| step | instr |
| --- | ---: |
| load `x(S_k)`, `y(S_k)` (12 words) | 12 |
| `den = x(S_k) - x(G_t)` | 18 |
| store `den_k` to scratch | 6 |
| load running product `prod_{k-1}` | 6 |
| store `prod_k` | 6 |
| reverse pass: load `prod_{k-1}`, `den_k`, `inv_k`; store `inv_k` | 24 |
| `num = y(S_k) - y(G_t)` | 18 |
| `x3 = lambda^2 - x(S_k) - x(G_t)` (two modular subtractions) | 24 |
| `y3 = lambda*(x(S_k) - x3) - y(S_k)` (two modular subtractions) | 24 |
| store `x3`, `y3` (12 words) | 12 |
| loop: index advance, bounds check, branch | 8 |

One point = `2,298 + 158 = 2,456`. One batch = `306,400 + 64 = 306,464`
(setup 24, small-table base and start load 16, completion 16, batch loop 8).
The multiplications themselves are inside the 6M kernel and its 3M amortisation;
the subtractions are extra because the protected convention sets `A = 0`.

`gen(N, blk)` recurses on the small table and the starts:

```
if N <= 2^10: return N additions, N inversions
w = min(blk, max(2^10, N//2)); blocks = ceil(N/w)
return N + gen(w,2^10) + gen(blocks,w), blocks + small + starts
```

levels: baby `2^127 -> 2^95 -> 2^63 -> 2^31`, giant
`2^126.499 -> 2^94.499 -> 2^62.499 -> 2^30.499`, small tables rebuilt per level
(over-counted, never under-counted). Totals: baby
`170141183500083312998042844565630640142` points /
`39614081266355540835787891740` batches; giant
`120194554563487971434501195706969339326` points /
`27984975502707057500853791813` batches, plus `4*2^32` points and 4 batches for
the at-most-two exceptional batches.

## Traced store

`2^96` shards × `2^32` buckets of 2,568 bytes (8-byte counter + 40 slots × 64 B)
= `2^43.326` B per shard, so a local offset fits one 64-bit register. Routing over
the 96-bit shard id is a radix-2^16 butterfly, six 16-bit fields, **six hops each
way**. Header 4 words; insert payload 8 words; lookup payload 6 words (the full
x-coordinate); reply = status + up to two 8-word records. Every word moved costs
8 instructions.

Per forwarding hop: read destination id 2, extract field 2, port table 3, enqueue
4, decrement TTL 1, credit 2, loop/control 6 = **20**.

One complete insert (worst case, 39 records present): hash 512 + framing 24 +
6 hops out 120 + payload 64 + shard work 12 + 6 hops back 120 + ack 16 +
completion 16 = **884**.

One complete worst-case lookup: hash 512 + framing 24 + 6 hops out 120 + key
payload 48 + counter read 2 + full 40-slot scan 880 + 6 hops back 120 + two
records 128 + completion 16 = **1,850**.

## Exact ledger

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
(`2^139.641585`), `W = 271797613734556876354703132522230437483957/500 =
2^128.675800395642`. `time_log2` = **128.675801**, rounded up. Preprocessing =
**2^127.7433** (exact `127.743299558882`), including the counter clear. Peak
memory = **2^139.326430** (exact `139.326429487131`) =
`873845118258040576574858909491179897798656` bytes. Advice = 0. Baby and giant
halves `2^138.705632` / `2^138.570772`, balanced to 0.135 bits.

## Success probability

`Pr[x < M] = M/r = 0.390001`, exact. H1: keyed SipHash-1-3 → `2^128` buckets at
`lambda = 1/2`; Poisson tail plus union bound over `2^128` buckets gives
`Pr[any bucket reaches a 41st insert] <= 2^-78.2`. The insert aborts before
writing, observably. Success `0.390001*(1-2^-78.2) > 0.39`. H1 affects success
only. The index is keyed because a multiplicative fold is seed-invariant.

## What was run

Linux x86_64, Python 3.14, `llm-verifier` 0.6.0 at `8c1f098...`, Docker with the
track's `python:3.12.12-slim-bookworm`. `python3 ledger.py` prints both schedules,
the level table and every total; the eight rows sum exactly to the stated total
and the sum was checked against the integer total before this document was
written. `echo '{"order": 4099}' | python3 experiment.py` exhausts every scalar in
`[0, m*h)`, records both sides of the coverage boundary, and checks the identity,
the capacity-checked index and the fold-versus-keyed seed behaviour.

## Limitations

* Conditional analytic bound; not a proof, qualification or executed attack.
* The store is a specified abstraction with a per-hop schedule, not an
  implemented system; its figures are instruction-equivalent allowances.
* H1 is a model; no production-size build was run.
* Memory `2^139.3` bytes is astronomical and mandatory here.
* 39% coverage fails on inputs at or above `M`.
* A negation-class rho walk needs no distributed store, fits one address space at
  `2^46` bytes, and scores in the same range; this candidate is not claimed to be
  the cheapest known method and the bound should not be tightened on that remark.
* No baseline is qualified for this track.

## Provenance

Textbook BSGS with Montgomery batch inversion (HAC 3.6; Montgomery 1987),
SipHash-1-3, and a bucketed index. The unpromoted
`submissions/secp256k1-ecdlp` control was read as a structural comparator only.
All six candidates for this track are this session's own work. Declared with
`--no-dependencies`.
