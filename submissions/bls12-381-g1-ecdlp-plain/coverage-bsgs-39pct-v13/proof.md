# bls12-381-g1-ecdlp-plain: skip-on-full bucketed BSGS with a pairwise index (v13)

Status: candidate, **not submitted** — held for peer review. Conditional analytic
bound; not a proof, qualification, executed attack or security estimate.

What changed and why. V11 was rejected because its bucket-overflow bound rested on
treating two SipHash-1-3 outputs as random at `2^127` inputs; a 128-bit-output PRF
cannot support that at this scale, and that objection is not fixable by wording.
This revision changes the failure semantics and the index instead, so the success
probability is bounded by a moment argument on the one record that matters.

## 1. Objective

```
M = ceil(2*r/5)             coverage M/r >= 0.40, strict (r prime > 5)
m = 2^127                   baby entries
h = ceil(M/m)               giant positions
m*h - M = 125616945736761790580814807471748231986 > 0
```

Success. Let `x < M` be a fixed covered scalar and `j = x mod m`. The baby record
`j` is skipped with probability below `1/80` over the fresh random multiplier, and
uniformly so for every covered scalar (Section 4). If it is present it is found at
giant step `i = floor(x/m) < h` because `gamma_i = [j]P0`. Hence

```
Pr[recover | x] >= 79/80            for every covered x
Pr[recover]     >= (M/r) * (79/80) >= 0.40 * (79/80) = 0.395
```

`M/r >= 0.40` and the inequality is strict because `M = ceil(2r/5)` and `r` is
prime and greater than 5. No independence between the factors is claimed: the seed
is drawn after the challenge, but `j` depends on the challenge, so the argument is
the uniform conditional bound above, which is sufficient on its own.

## 2. Algorithm

```
Input T in G1 (on curve, [r]T = O).  m = 2^127, h = ceil(M/m).
If T = O: return 0.
Clear the 2^129 bucket counters.
Insert(key, j):                        # skip on full, never abort
    idx = H(key); c = counter[idx]
    if c < 40: slot[idx][c] = (key, j); counter[idx] = c + 1
    else:      skip j                  # the build continues
Baby table, j = 0 .. m-1, in increasing j: Insert(x(jP), j)
Giant chain, i = 0 .. h-1:
    gamma_i = T - i*(m*P)
    for every stored record j with x(jP) = x(gamma_i):
        a = (i*m + j) mod r;  if [a]P = T: return a
        a = (i*m - j) mod r;  if [a]P = T: return a
Fail after the fixed loops.
Attacker-side check: canonical decode, T on G1, [r]T = O, 0 <= a < r, [a]P0 = T.
```

Skipping is what makes the bound work: the attack never aborts, and a scalar is
lost only if its own record was among those skipped.

## 3. Index

`2^129` buckets, capacity 40, slot `(x, j)` = 8 words = 64 bytes, plus an 8-byte
counter. Bucket index: multiply-shift on the 6-word encoding with a fresh random
odd 384-bit multiplier, keeping the top 129 bits — 256 instructions.

*Pairwise bound.* For distinct 384-bit encodings `u != v` and a uniform odd
multiplier `a`, `Pr[ (a*u mod 2^384) >> 255 = (a*v mod 2^384) >> 255 ] <= 2/2^129
= 2^-128`. This is the standard multiply-shift bound; it needs only pairwise
independence, which the single random multiplier supplies.

The encoding is injective on the `m` table records. Reserve the 384-bit value `p`
(the field modulus) as the infinity tag; canonical finite `x`-coordinates lie in
`[0,p)`, so the tag collides with no finite key. For `0 < j, j' < m`, equal affine
`x`-coordinates imply `jP = +-j'P`, and the minus case needs `j + j' = r`, which is
impossible because `2m < r`. Distinct positive indices therefore have distinct
`x`, and each is a 6-word value. That is the domain condition multiply-shift needs.

*Routing carries all 129 bits, computed once.* The hash is evaluated at the caller
only; the receiving shard never rehashes, so the 256-instruction charge is spent
once per insert and once per lookup, not twice. The 129-bit id is packed into the
four-word header, which keeps its size and per-hop word count:

```
word 0  [63:0]   H[128:65]     top 64 routing bits
word 1  [63:32]  H[64:33]      next 32 routing bits
word 1  [31:0]   H[31:0]       low 32 bits of the local field
word 2  [31:0]   opcode | length (unmodified)
word 2  [32]     H[32]         reserved bit outside opcode and length
word 3           return address
```

Every one of the 129 bits is placed. The top 96 (word 0 plus word 1's upper half)
drive the six 16-bit routing decisions; forwarding preserves those fields, since
each stage shifts its 16-bit field out of the same two words, and word 2 survives
unchanged apart from the reserved bit. On receipt the shard forms

```
route = (w0 << 32) | (w1 >> 32)                       # == H >> 33, 96 bits
index = (w1 & 0xFFFFFFFF) | (((w2 >> 32) & 1) << 32)  # == H & (2^33 - 1)
base  = base + 2568 * index                           # 40 slots*64 B + 8 B counter
```

Distinct ids in the same shard therefore differ on the wire: ids `0` and `1` differ
in `word1[0]`, and ids `0` and `1 << 32` differ in `word2[32]`, each difference
surviving decoding.

*Charges, matching that sequence.* Caller packing, 12: `ubfx` `H[64:33]`, `lsl 32`,
`mov w` for `H[31:0]`, `orr` to complete word 1 (4); `lsr H>>1`, `lsl` the top bit
in from `H[128:64]`, `orr` to complete word 0 (3); `bfi` `H[32]` into bit 32 of the
opcode word (1); three stores (3). The six 16-bit routing extracts are part of the
per-hop control charge, not this sequence. Receiver unpacking, 12: two loads, the
two field extracts, the shift-or, the index multiply-add and addressing. Both are
inside `I_INS` and `I_LOOKUP`.

The round-trip is checked mechanically in `experiment.py`: all 129 single-bit ids
plus `0`, all-ones and a mixed id, each under three opcode/length pairs, must decode
to `route == H >> 33` and `local == H & (2^33 - 1)` with opcode and length intact.
396 cases, zero failures.

*Multiplier distribution.* The multiplier is global, so one 384-bit value is
broadcast once to all `2^96` shards (6 words each, `2^101.585` instructions) and
stored at 48 bytes per shard. That is charged in `DISTRIB`, outside the per-operation
prices, and it is what makes a single hash evaluation sufficient at both ends.

## 4. Why the success bound holds

Insert in increasing `j`; keep the first 40 in a bucket and skip the rest. For the
required record `j`, let `C_j = #{ j' < j : H(j') = H(j) }`.

* `E[C_j] = j * Pr[collision] <= (m-1) * 2^-128 < 1/2`, by linearity of
  expectation over the single random multiplier. No independence between the
  collision events is used.
* `j` is dropped only if `C_j >= 40`, because 40 earlier records must already
  occupy its bucket. Markov's inequality gives `Pr[drop] <= E[C_j]/40 < 1/80`.
* `Pr[record j present] >= 1 - 1/80 = 79/80`, and the bound is uniform in `j`
  because `E[C_j] <= j*2^-128 <= (m-1)*2^-128 < 1/2` holds for every `j < m`.

So for every fixed covered scalar, the skip probability is below `1/80`, and

```
Pr[recover] >= (M/r) * (79/80) >= 0.40 * (79/80) = 0.395
```

Two precision points. The family supplies a *pairwise collision bound*, not
pairwise-independent outputs: `h_a(0) = 0` for every multiplier, for instance. The
collision bound is all Markov uses, and nothing else is assumed. And the factors
are not claimed independent — the seed is independent of the challenge, but the
required index depends on it, so the argument is the uniform conditional bound, not
a product of independent events.

Both inputs are evaluated at production dimensions: `m = 2^127`, a 129-bit bucket
id, collision probability at most `2^-128`, capacity 40. Nothing is extrapolated
from toy seeds. The toy experiment checks the mechanism and the survivor property
only.

## 5. Cost

Generation is unchanged from v11 (its two rejections were about the index and the
manifest, and its generator handling was accepted): one point 2,486 instructions
(2,298-instruction 6M kernel plus 188 of traced loads, six 18-instruction modular
subtractions, prefix-product scratch traffic and stores), one batch 306,466, the
block-start recursion charged level by level including `4*w` additions and 4
inversions of exceptional recovery per invocation.

| component | count | instructions |
| --- | ---: | ---: |
| counter clear (2^129 x 4) | 2^129 | 2722258935367507707706996859454145691648 |
| multiplier distribution (6 words x 2^96) | 2^96 | 3802951800684688204490109616128 |
| baby points (x 2,486) | 170141183500083312998042844621465260110 | 422970982181207116113134511728962636633460 |
| baby batches (x 306,466) | 39614081266355540835787891864 | 12140369029374917177780572067992624 |
| baby inserts (x 1,442) | 170141183460469231731687303715884105728 | 245343586549996632157093091958304880459776 |
| giant points (x 2,486) | 120194554563487971434501195744363259938 | 306464509213905704842982425805557108951152 |
| giant batches (x 306,466) | 27984975502707057500853791933 | 8796329755475110150031986195031768 |
| giant lookups (x 2,936) | 120194554535502995931794138175292242902 | 361938776686456492220017476552786300713304 |
| fixed: 2^24 reserve, four scalar mults | - | 20297752 |

Total **1339440134507435189691646518922113465387612** instructions
(`2^139.942610`), `W = 334860033626858797422911629730528366346903/500 =
2^128.976825802818`.

`time_log2` = **128.976826**, preprocessing **2^127.979660**, peak memory
**2^140.326430** bytes (slots `2^129*40*64`, counters `2^129*8`, four per-level
small tables and scratch sets at `2^32*96` each, giant buffer, start FIFO, router
port tables `2^102.6`, router queues 192-byte slots `2^109.2`), advice 0.

## 6. Memory and failure paths

Halves `2^138.939579` / `2^138.939771`, balanced to 0.000 bits. Memory terms are
the same list as v11 with `2^129` buckets and the four per-level tables. A full
bucket no longer aborts anything; it only skips a record. Unsuccessful inputs
(`x >= M`, or `j` skipped) exhaust all `h` steps and lookups, which the bound
covers. Malformed inputs are rejected before table work.

## 7. What is not claimed

No best-known-attack claim, no novelty, no executed production attack. The
distributed store is a specified abstraction with per-hop prices (six radix-2^16
stages, 20 control instructions per hop plus 8 per frame word), not an
implementation. Negation-class rho is not competitive under this price and is
analysed separately in `../rho-negation-class-analysis/ANALYSIS.md`. No baseline is
qualified for this track.

## 8. Evidence

`ledger.py` prints every schedule and derives all integers above. `experiment.py`
checks, on small groups, that the skip-on-full build loses only skipped records,
that every surviving required record is recovered, that the mean drop rate over 24
seeds is below the Markov bound, and that the identity is recovered.

Provenance: textbook BSGS, Montgomery batch inversion, a multiply-shift universal
hash. The unpromoted secp256k1 control was read as a structural comparator only.
All thirteen candidates are this session's own work.

References: [HAC 3.6](https://cacr.uwaterloo.ca/hac/about/chap3.pdf);
[Montgomery 1987](https://dl.acm.org/doi/10.1090/S0025-5718-87-00112-8);
[multiply-shift hashing](https://doi.org/10.1137/S0097539793242499).
