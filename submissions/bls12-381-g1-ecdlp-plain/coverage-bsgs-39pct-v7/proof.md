# bls12-381-g1-ecdlp-plain: 39%-coverage BSGS, traced and corrected (v7)

Status: candidate, **not submitted** — held for peer review. Conditional analytic
bound; not a proof, qualification, executed attack, novelty claim or security
estimate.

Revision note. V6 was held after review found three defects, all local. This
revision fixes them:

1. The receiver trace never formed the local bucket address. It does now: the
   96-bit shard id and 32-bit local bucket index travel in the two id words, and
   the shard extracts the index, computes `base + index*2568`, and reads the
   counter, as an explicit 6-instruction step in both traces.
2. The field-subtraction prices disagreed: rows 2 and 7 charged 18 for one
   six-limb modular subtraction while rows 8 and 9 charged 24 for two. Every
   subtraction is now 18, so those rows are 36 and the per-point surround is 182.
3. The hop schedule enqueued a tail slot without pricing the packet's words. The
   frame is now carried inline and every word is charged at every hop:
   `20 + 8*(4 header + payload)` per hop. The port tables are added to the memory
   line, and the descriptor-versus-packet question is settled in favour of the
   packet so no backing-store access model is needed.

The score moves from 128.675801 to 129.027150. All three fixes make the bound
larger; none of them changes the coverage argument.

## 1. Objective and the opening

```
M = ceil(390001 * r / 1000000)      coverage M/r = 0.390001 > 0.39
m = 2^127
h = ceil(M / m) = 120194554535502995931794138175292242902
m*h - M = 67355771577060219543576824318878942114 > 0
```

`Pr[x < M] = M/r = 0.390001 >= 0.39` by exact counting, subject only to H1 of
Section 6. The identity `x = 0` is covered and handled explicitly.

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

Correctness. `x = i*m + j` with `0 <= i < h`, `0 <= j < m` by Euclidean division.
At step `i`, `gamma_i = [j]P`, so the table holds a record with that
x-coordinate; `x(gamma_i) = x(jP)` implies `gamma_i = +-jP`, both candidates are
tried, and `[a]P0 = T` accepts the right one. `m < r/2` means at most one record
matches. Coins: the two PRF keys.

Field representation: six little-endian 64-bit limbs, canonical. A modular
subtraction is `6 SUBS/SBCS` (the borrow chain is initialised by the first `SUBS`,
which sets C from the most significant limb's comparison and is consumed by the
`CSEL`s), then `6 ADCS` to add `p` back and `6 CSEL` selected on the final `C`:
18 instructions. Every subtraction in every schedule below is priced this way.

## 3. Traced point generation (182 instructions per point)

| # | step | instr |
| --- | --- | ---: |
| 1 | load `x(S_k)`, `y(S_k)`: 12 words | 12 |
| 2 | `den = x(S_k) - x(G_t)`: one modular subtraction | 18 |
| 3 | store `den_k` to scratch | 6 |
| 4 | load running product `prod_{k-1}` | 6 |
| 5 | store `prod_k` (multiplication inside the 3M amortisation) | 6 |
| 6 | reverse pass: load `prod_{k-1}`, `den_k`, `inv_k`; store `inv_k` | 24 |
| 7 | `num = y(S_k) - y(G_t)`: one modular subtraction | 18 |
| 8 | `x3 = lambda^2 - x(S_k) - x(G_t)`: two modular subtractions | 36 |
| 9 | `y3 = lambda*(x(S_k) - x3) - y(S_k)`: two modular subtractions | 36 |
| 10 | store `x3`, `y3`: 12 words | 12 |
| 11 | loop: index advance, bounds check, branch | 8 |
| | **surround per point** | **182** |

One point costs `2,298 + 182 = 2,480` instructions; one batch costs
`306,400 + 64 = 306,464` (setup 24, small-table base and start load 16,
completion 16, batch loop 8). The multiplications are inside the 6M kernel and
its 3M amortisation; the subtractions are extra because the protected convention
sets `A = 0`, so charging them is conservative rather than double counting.

`gen(N, blk)` recurses on the small table and the starts; levels are
`2^127 -> 2^95 -> 2^63 -> 2^31` for the baby chain and
`2^126.499 -> 2^94.499 -> 2^62.499 -> 2^30.499` for the giant chain, with the
`2^32`-point small table rebuilt per level (over-counted, never under-counted).
Totals: baby `170141183500083312998042844565630640142` points and
`39614081266355540835787891740` batches; giant
`120194554563487971434501195706969339326` points and
`27984975502707057500853791813` batches, plus `4*2^32` points and 4 batches for
the at-most-two exceptional batches.

## 4. Traced store and access

`2^96` shards of `2^32` buckets, bucket = 8-byte counter + 40 slots x 64 B =
2,568 B, so a shard is `2^43.326` B and a local offset fits one 64-bit register.
Routing: radix-2^16 butterfly over the 96-bit shard id, six forwarding hops each
way.

Message. Two id words carry the 96-bit shard id in the high bits and the 32-bit
local bucket index in the low bits of id word 1; then opcode|length and the
return address. The frame is carried **inline**: header 4 words plus payload, and
every word is charged at every hop. Per hop: `20` control instructions (read id,
extract the 16-bit routing field, port table, enqueue, TTL, credit, loop) plus
`8` per frame word.

| frame | words | per-hop cost |
| --- | ---: | ---: |
| insert request (header + 8) | 12 | 116 |
| insert ack (header + 2) | 6 | 68 |
| lookup request (header + 6) | 10 | 100 |
| lookup reply (header + 17: status + two records) | 21 | 188 |

At the shard the receiver extracts the 32-bit local index from id word 1,
computes `base + index*2568`, and reads the counter: 6 instructions, in both
traces. This was the first defect in v6.

One complete insert, worst case:

| hop | step | instr |
| --- | --- | ---: |
| caller | two SipHash-1-3 calls | 512 |
| caller | framing: header, opcode/len, return address, NIC push | 24 |
| out | 6 hops x 116 | 696 |
| shard | local index, offset, counter read/compare, 8-word store, counter write | 18 |
| back | 6 hops x 68 | 408 |
| caller | completion | 16 |
| | **total** | **1,674** |

One complete worst-case lookup:

| hop | step | instr |
| --- | --- | ---: |
| caller | two SipHash-1-3 calls | 512 |
| caller | framing | 24 |
| out | 6 hops x 100 (frame includes the 6-word x-coordinate) | 600 |
| shard | local index and offset 6, counter read 2, scan 40 slots x 22 | 888 |
| back | 6 hops x 188 (status + two records) | 1,128 |
| caller | completion and status | 16 |
| | **total** | **3,168** |

Port tables live in router state: six levels of `2^96` 16-byte entries,
`2^102.6` bytes, added to the memory line below. Counter clear before the build:
`2^128 x 4 = 2^130` instructions.

## 5. Ledger and score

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

Sum = **1386986470463316857951331231106047769113016** instructions
(`2^139.992934`), `W = 173373308807914607243916403888255971139127/250 =
2^129.027149415384`.

`time_log2` = **129.027150** = `2580543/20000`, rounded up. Preprocessing =
**2^128.057277** (exact `128.057276990007`), including the counter clear. Peak
memory = **2^139.326430** (exact `139.326429487143`) =
`873845118265646480176228285900160117030912` bytes. Advice = 0. Halves
`2^139.020286` / `2^138.962164`, balanced to 0.058 bits.

## 6. Success probability

`Pr[x < M] = M/r = 0.390001`, exact. H1: keyed SipHash-1-3 gives a random
assignment of the `m` keys to `2^128` buckets at `lambda = 1/2`; a Poisson tail
and a union bound over `2^128` buckets give
`Pr[any bucket reaches a 41st insert] <= 2^-78.2`. The insert aborts before
writing. Success `0.390001 * (1 - 2^-78.2) > 0.39`. H1 affects success only; the
cost charges the full scan and a failed build returns failure before any giant
work. The index is keyed because a multiplicative fold is seed-invariant.

## 7. Memory, failure paths, alternatives

Memory: slots `2^128*40*64`, counters `2^128*8`, giant buffers `2^32*96`, shard
metadata `2^96*64`, router tables `6*2^96*16`, 1 MiB, 2^10 base table. The
largest live buffer is the baby level-1 starts at `2^68.6` bytes.

Unsuccessful inputs exhaust all `h` steps, lookups and verifications, all charged.
A bucket overflow aborts during the build.

A sorted table is worse here (about `2^131.2`) and worse again once every
binary-search step crosses the fabric. Negation-class Pollard rho was derived
before being built: a rigorous canonical state costs one field inversion per step,
which lands at `2^134.19`, and the cheap Jacobian state violates the
class-successor lemma. See `../rho-negation-class-analysis/ANALYSIS.md`.

## 8. Evidence, limitations, provenance

`ledger.py` prints both schedules and derives every integer; `experiment.py`
exhausts every scalar in `[0, m*h)`, records both sides of the coverage boundary,
and checks the identity, the capacity-checked index and seed behaviour.

Limitations: analytic bound, not a measurement; H1 is a model; the store is a
specified abstraction with per-hop prices, not an implementation; memory
`2^139.3` bytes; 39% coverage fails above `M`; no rho or baseline comparison is
claimed.

Provenance: textbook BSGS, Montgomery batch inversion, SipHash-1-3. The secp256k1
control was read as a structural comparator only. All seven candidates are this
session's own work.

References: [HAC 3.6](https://cacr.uwaterloo.ca/hac/about/chap3.pdf);
[Montgomery 1987](https://dl.acm.org/doi/10.1090/S0025-5718-87-00112-8);
[SipHash](https://github.com/veorq/SipHash).
