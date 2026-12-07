# 39%-coverage BSGS on plain BLS12-381 G1, v7: 129.027150

## Summary

Covers the first `M = ceil(390001*r/1000000)` scalars and charges the full search
budget when it fails. `M/r = 0.390001 > 0.39` by exact counting, times
`1 - 2^-78.2` from the single index premise. Priced: **`2^129.027150`**
(`2580543/20000`).

Seventh candidate; six rejected or withdrawn. V6 was held after review found three
local defects. All three are fixed here, and all three enlarge the bound, so the
score moves from 128.675801 to 129.027150.

## Design

```
M = 20450043754174389413175098245933034862665153165758279278453249496634746600542
m = 2^127,  h = 120194554535502995931794138175292242902,  m*h - M = 67355771577060219543576824318878942114
```

`x = i*m + j` with `0 <= i < h`, `0 <= j < m`; at step `i`,
`gamma_i = [j]P`, so the table holds that x-coordinate; `x(gamma_i) = x(jP)`
implies `gamma_i = +-jP` and both candidates are verified with `[a]P0 = T`.
`m < r/2` means at most one record matches. `T = O` returns 0.

## Fixes over v6

1. **Receiver address.** The two id words carry the 96-bit shard id and the
   32-bit local bucket index. The shard extracts the index, computes
   `base + 2568*index`, and reads the counter: 6 instructions, now an explicit
   step in both the insert and the lookup trace.
2. **Subtraction pricing.** Six-limb modular subtraction is 18 instructions
   (6 SUBS/SBCS with the borrow chain initialised by the first SUBS, 6 ADCS
   add-back, 6 CSEL on the final C flag). Rows 8 and 9 each contain two of them,
   so they are 36, and the per-point surround is 182.
3. **Hop payload.** The frame is carried inline: header 4 words plus payload
   (8 words for an insert, 6 for a lookup, 2 for the ack, 17 for the reply which
   holds a status word and two records). Every word is charged at every hop:
   `20 + 8*(4 + payload)`.

## Traces

One point: load 12, den 18, store den 6, load prod 6, store prod 6, reverse pass
24, num 18, x3 (two subtractions) 36, y3 (two subtractions) 36, stores 12, loop 8
= 182, plus the 2,298 kernel = **2,480**. One batch = 306,400 + 64 = **306,464**.

Per hop 20 control instructions. Frames and per-hop costs: insert request 12
words / 116, ack 6 / 68, lookup request 10 / 100, reply 21 / 188.

Insert: hash 512 + frame 24 + 6x116 + shard 18 + 6x68 + completion 16 = **1,674**.
Lookup: hash 512 + frame 24 + 6x100 + (6 address + 2 counter + 880 scan) +
6x188 + 16 = **3,168**.

## Exact ledger

| Component | Count | Instructions |
| --- | ---: | ---: |
| counter clear (2^128 x 4) | 2^128 | 1361129467683753853853498429727072845824 |
| baby points (x 2,480) | 170141183500083312998042844565630640142 | 421950135080206616235146254522763987552160 |
| baby batches (x 306,464) | 39614081266355540835787891740 | 12140289801212384466698900454207360 |
| baby inserts (m x 1,674) | 170141183460469231731687303715884105728 | 284816341112825493918844546420389992988672 |
| giant points (x 2,480) | 120194554563487971434501195706969339326 | 298082495317450169157562965353283961528480 |
| giant batches (x 306,464) | 27984975502707057500853791813 | 8576387532461615669941656454179232 |
| giant lookups (h x 3,168) | 120194554535502995931794138175292242902 | 380776348768473491111923829739325825513536 |
| fixed: 2^24 reserve, four scalar mults | - | 20297752 |

Sum **1386986470463316857951331231106047769113016** instructions
(`2^139.992934`), `W = 173373308807914607243916403888255971139127/250 =
2^129.027149415384`. `time_log2` = **129.027150**, rounded up. Preprocessing
**2^128.057277** (exact `128.057276990007`). Memory **2^139.326430** (exact
`139.326429487143`) = `873845118265646480176228285900160117030912` bytes,
including the six router port-table levels (`6*2^96*16` bytes). Advice 0. Halves
`2^139.020286` / `2^138.962164`, balanced to 0.058 bits.

## Success probability

Exact counting for `x < M`. H1: keyed SipHash-1-3 gives a random assignment of
the `m` keys to `2^128` buckets at `lambda = 1/2`; Poisson tail plus union bound
over `2^128` buckets gives `Pr[any bucket reaches a 41st insert] <= 2^-78.2`, and
the insert aborts before writing. Success `0.390001*(1-2^-78.2) > 0.39`. H1
affects success only; the cost charges the full scan.

## Rho fork

Derived before building, in `../rho-negation-class-analysis/ANALYSIS.md`. The
class-successor lemma shows the walk is well defined on classes only for a
canonical state; a canonical state needs one field inversion per step, which puts
rho at `2^134.19`. The cheap Jacobian state (6,144 instructions per step) reaches
`2^129.04` but is not a map on the group, so its sqrt(r) collision time does not
follow. Rho is therefore not competitive with this candidate, and no rho
submission is proposed.

## What was run

`python3 ledger.py` sums both schedules; the eight rows sum exactly to the stated
total. `python3 ../rho-negation-class-analysis/analysis.py` reproduces the three
rho models. `echo '{"order": 4099}' | python3 experiment.py` exhausts every
scalar in `[0, m*h)` and the coverage boundary. Preflight and the Docker
experiment were run; nothing is uploaded.

## Limitations

* Conditional analytic bound; not a proof, qualification or executed attack.
* The store is a specified abstraction with per-hop prices, not an implementation.
* H1 is a model; no production-size build was run.
* Memory `2^139.3` bytes; 39% coverage fails above `M`.
* No baseline is qualified for this track.

## Provenance

Textbook BSGS with Montgomery batch inversion, SipHash-1-3, a bucketed index. The
unpromoted `submissions/secp256k1-ecdlp` control was read as a structural
comparator only. All seven candidates are this session's own work.
