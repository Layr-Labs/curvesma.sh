# bls12-381-g1-ecdlp-plain: 39%-coverage BSGS, one lifetime trace (v8)

Status: candidate, **not submitted** — held for peer review. Conditional analytic
bound; not a proof, qualification, executed attack, novelty claim or security
estimate.

Revision note. V7 was held for one focused accounting revision. This revision
answers the release criterion: a single lifetime trace for a generation batch,
used for both the instruction ledger and the peak-memory ledger. It also fixes the
four smaller points:

1. Coordinates are read twice. The forward pass needs only `x(S_k)`; after the
   batch product is inverted the reverse pass re-reads `x(S_k)` and `y(S_k)`.
   Eighteen coordinate limbs per point, not twelve.
2. The starts array is no longer claimed live. Starts are streamed in order, one
   per batch, so the 2^68.6-byte array that Section 7 of v7 mentioned does not
   exist; the FIFO that replaces it is priced.
3. The subtraction flag argument is stated correctly: the borrow chain's final
   flag is overwritten by the add-back, so the `CSEL` selects on the add-back's
   carry, and the two cases are separated by `2p < 2^384`.
4. The fabric states switch count and port count separately, where the inline
   frame waits, and the queue storage.

## 1. Objective and the opening

```
M = ceil(390001 * r / 1000000)      coverage M/r = 0.390001 > 0.39
m = 2^127,  h = ceil(M/m) = 120194554535502995931794138175292242902
m*h - M = 67355771577060219543576824318878942114 > 0
```

`Pr[x < M] = M/r = 0.390001 >= 0.39` by exact counting, subject only to H1 of
Section 6. The identity `x = 0` is covered and handled explicitly.

## 2. Algorithm

```
Input T in G1 (on curve, [r]T = O).  m = 2^127, h = ceil(M/m).
If T = O: return 0.
Clear the 2^128 bucket counters.
Insert(key, j):                       # capacity checked BEFORE the write
    idx = H(key); c = counter[idx]
    if c >= 40: abort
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

Correctness as before: Euclidean division gives `x = i*m + j` with `i < h`,
`j < m`; at step `i` the point `gamma_i` equals `[j]P`, the table holds that
x-coordinate, `gamma_i = +-jP`, both candidates are tried, and `[a]P0 = T`
accepts the right one. `m < r/2` means at most one record matches.

## 3. Lifecycle of one generation batch

This section is the single trace used by both Section 5's instruction ledger and
Section 7's memory ledger.

Arrays, with lifetime and residence:

| array | size | lifetime | residence |
| --- | ---: | --- | --- |
| `S = {kQ : k<w}`, `w = 2^32` | 2^32 x 48 B = 2^37.585 B | whole chain | generator local memory; one table serves every level because the step `Q` is the same, only the offset `c` changes |
| `den[0..w-1]` | 2^32 x 48 B | one batch, forward to reverse | generator local scratch |
| `prod[0..w-1]` | 2^32 x 48 B | one batch, forward to reverse | generator local scratch, reused in place for `inv_k` |
| `x(G_t), y(G_t)` | 12 limbs | one batch | registers, loaded once per batch |
| start FIFO | 6 levels x 2 pts x 48 B = 576 B | whole chain | driven by the level below, one start consumed per batch |
| batch output | 2^32 x 96 B = 2^38.585 B | one batch | giant chain only; the baby table inserts each point immediately, so it has no output buffer |

Pass structure. A batch of width `w` computes `{G_t + S_k : k < w}` with all
denominators `x(S_k) - x(G_t)` known in advance:

*Forward pass*, `k = 0 .. w-1`: read `x(S_k)` (6 limbs) from `S`, form
`den_k`, store it, read the running product, store `prod_k`. Only the six x limbs
of `S_k` are needed here, and they cannot all stay in registers across a batch of
2^32, so the coordinates are read again on the reverse pass.

*Inversion*: one field inversion of `prod_{w-1}` (`I_FP`).

*Reverse pass*, `k = w-1 .. 0`: read `prod_{k-1}`, `den_k`, `inv_k`; write
`inv_k`; then re-read `x(S_k)` and `y(S_k)` (12 limbs) to form `num`, the
affine output `x3`, `y3`, and store them. `x(G_t)`, `y(G_t)` are register-resident
for the whole batch.

Instruction trace for one point (F = forward, R = reverse):

| # | pass | step | instr |
| --- | --- | --- | ---: |
| 1 | F | load `x(S_k)`: 6 limbs | 6 |
| 2 | F | `den = x(S_k) - x(G_t)`: modular subtraction | 18 |
| 3 | F | store `den_k` | 6 |
| 4 | F | load `prod_{k-1}` | 6 |
| 5 | F | store `prod_k` (multiplication inside the 3M amortisation) | 6 |
| 6 | R | load `prod_{k-1}`, `den_k`, `inv_k`; store `inv_k` | 24 |
| 7 | R | load `x(S_k)`, `y(S_k)`: 12 limbs, second read | 12 |
| 8 | R | `num = y(S_k) - y(G_t)` | 18 |
| 9 | R | `x3 = lambda^2 - x(S_k) - x(G_t)`: two modular subtractions | 36 |
| 10 | R | `y3 = lambda*(x(S_k) - x3) - y(S_k)`: two modular subtractions | 36 |
| 11 | R | store `x3`, `y3`: 12 limbs | 12 |
| 12 | | loop: index advance, bounds check, branch | 8 |
| | | **surround per point** | **188** |

One point costs `2,298 + 188 = 2,486`; one batch costs `306,400 + 64` (setup 24,
`x(G_t) y(G_t)` load 16, completion 16, batch loop 8) `= 306,464`.

## 4. Field subtraction and the flag chain

Six little-endian 64-bit limbs, canonical. For `a, b < p`, `d = a - b` is formed
by `6 SUBS/SBCS`: the first `SUBS` compares the low limbs and every `SBCS` consumes
and regenerates the borrow, so the chain's final `C` is the full-width no-borrow
flag. The add-back `d + p` is `6 ADCS`, and those instructions overwrite `C`. The
selection therefore uses the **add-back's** carry, which separates the two cases
exactly because `2p < 2^384`:

* No underflow (`a >= b`): `d = a - b < p`, so `d + p < 2p < 2^384` and the
  `ADCS` chain produces no carry (`C = 0`). The `CSEL`s keep `d`.
* Underflow (`a < b`): `d = 2^384 - (b-a)` with `b-a < p`, so `d + p = 2^384 +
  (p - (b-a))` and the `ADCS` chain produces a carry (`C = 1`). The `CSEL`s keep
  the low 384 bits, which are `p - (b-a) = a - b mod p`.

`6 SUBS/SBCS + 6 ADCS + 6 CSEL = 18` instructions, and the `CSEL` operands are the
raw difference and the add-back result, selected on `C` from the last `ADCS`.

## 5. Store, fabric and access traces

`2^96` shards of `2^32` buckets of 2,568 bytes; a shard is `2^43.326` B, so a
local offset fits one 64-bit register.

Fabric topology, stated as counts. Six stages of radix `2^16`. Stage `j` routes on
bits `[16j, 16j+16)` of the 96-bit shard id, so a stage is selected by the other
80 bits: `2^80` switches per stage, `2^16` output ports each, `2^96` port entries
per stage and `6 * 2^96 * 16 B = 2^102.6 B` of port tables. The inline frame waits
in the output queue of the switch it just left; depth 8 frames of 64 B gives
`6 * 2^96 * 8 * 64 = 2^107.6 B` of queue storage, charged in Section 7.

Message: two id words carry the 96-bit shard id and the 32-bit local bucket index;
then opcode|length and the return address. The frame is inline and every word is
charged at every hop: `20 + 8*(4 + payload)` per hop.

| frame | words | per-hop |
| --- | ---: | ---: |
| insert request (header + 8) | 12 | 116 |
| insert ack (header + 2) | 6 | 68 |
| lookup request (header + 6) | 10 | 100 |
| lookup reply (header + 17) | 21 | 188 |

At the shard: extract the 32-bit local index from id word 1, form
`base + 2568*index`, read the counter (6 instructions), then the insert's
`compare/store/write` (12) or the lookup's scan (880).

One complete insert: hash 512 + frame 24 + 6x116 + shard 18 + 6x68 + completion 16
= **1,674**. One complete worst-case lookup: 512 + 24 + 6x100 + (6 + 2 + 880) +
6x188 + 16 = **3,168**.

## 6. Ledger and score

| Component | Count | Instructions |
| --- | ---: | ---: |
| counter clear (2^128 x 4) | 2^128 | 1361129467683753853853498429727072845824 |
| baby points (x 2,486) | 170141183500083312998042844565630640142 | 422970982181207116113134511590157771393012 |
| baby batches (x 306,464) | 39614081266355540835787891740 | 12140289801212384466698900454207360 |
| baby inserts (m x 1,674) | 170141183460469231731687303715884105728 | 284816341112825493918844546420389992988672 |
| giant points (x 2,486) | 120194554563487971434501195706969339326 | 298803662644831096986169972527525777564436 |
| giant batches (x 306,464) | 27984975502707057500853791813 | 8576387532461615669941656454179232 |
| giant lookups (h x 3,168) | 120194554535502995931794138175292242902 | 380776348768473491111923829739325825513536 |
| fixed: 2^24 reserve, four scalar mults | - | 20297752 |

Sum = **1388728484891698285657926495347683368989824** instructions
(`2^139.994745`), `W = 86795530305731142853620405959230210561864/125 =
2^129.028960261200`. `time_log2` = **129.028961** = `129028961/1000000`, rounded
up. Preprocessing = **2^128.059356** (exact `128.059355302515`). Halves
`2^139.022`/`2^138.964`, balanced to 0.059 bits.

## 7. Peak memory, from the same trace

| component | bytes | log2 |
| --- | ---: | ---: |
| index slots and counters | 873845118252969974173945991884780767019008 | 139.326 |
| small table `S` (2^32 points) | 206158430208 | 37.585 |
| prefix scratch (`den` + `prod`) | 412316860416 | 38.585 |
| giant output buffer | 412316860416 | 38.585 |
| start FIFOs | 576 | 9.170 |
| router port tables | 2^102.585 B | 102.585 |
| router queues | 2^107.585 B | 107.585 |
| reserve and base table | 1097728 | 20.066 |

Peak = **873845118503964793019135413382158794934528 bytes = 2^139.326430**
(exact `139.326429487537`), rounded up. Advice = 0. The generator contributes
`2^38.6` B and the fabric `2^107.6` B; the index dominates by 31 bits. The
2^68.6-byte starts array of v7 does not exist, and the batch buffer is the
2^38.585-byte output row above.

## 8. Success probability

`Pr[x < M] = M/r = 0.390001`, exact. H1: keyed SipHash-1-3 gives a random
assignment of the `m` keys to `2^128` buckets at `lambda = 1/2`; a Poisson tail and
a union bound over `2^128` buckets give
`Pr[any bucket reaches a 41st insert] <= 2^-78.2`. The insert aborts before
writing. Success `0.390001*(1-2^-78.2) > 0.39`. H1 affects success only; the cost
charges the full scan. The index is keyed because a multiplicative fold is
seed-invariant.

## 9. Alternatives, evidence, limitations

Sorted table: about `2^131.2`, worse again once each binary-search step crosses
the fabric. Negation-class rho: derived in
`../rho-negation-class-analysis/ANALYSIS.md`; a canonical state costs one
inversion per step and lands at `2^134.19`, and the cheap Jacobian state violates
the class-successor lemma. Batching inversions across independent walks is not
analysed here.

`ledger.py` prints both schedules and derives every integer; `experiment.py`
exhausts every scalar in `[0, m*h)`, records both sides of the coverage boundary,
and checks the identity, the capacity-checked index and seed behaviour.

Limitations: analytic bound, not a measurement; H1 is a model; the store is a
specified abstraction with per-hop prices, not an implementation; memory `2^139.3`
bytes; 39% coverage fails above `M`; no baseline is qualified.

Provenance: textbook BSGS, Montgomery batch inversion, SipHash-1-3. The secp256k1
control was read as a structural comparator only. All eight candidates are this
session's own work.

References: [HAC 3.6](https://cacr.uwaterloo.ca/hac/about/chap3.pdf);
[Montgomery 1987](https://dl.acm.org/doi/10.1090/S0025-5718-87-00112-8);
[SipHash](https://github.com/veorq/SipHash).
