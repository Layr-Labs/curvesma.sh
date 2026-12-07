# 39%-coverage BSGS on plain BLS12-381 G1 with identity-start batches: 130.857377

## Summary

Covers the first `M = ceil(390001*r/1000000)` scalars and charges the full search
budget when it fails. `M/r = 0.390001 > 0.39` by exact counting, times
`1 - 2^-27.6` from the single index premise. Priced: **`2^130.857377`**
(`130857377/1000000`).

Eighth candidate; seven rejected or withdrawn. This revision is the one focused
accounting pass requested after v7: a single lifetime trace for a generation
batch, driving both the instruction ledger and the peak-memory ledger. It also
fixes the coordinate-read count, the starts-array claim, the subtraction flag
argument and the fabric counts.

## Design

```
M = 20450043754174389413175098245933034862665153165758279278453249496634746600542
m = 2^127,  h = 120194554535502995931794138175292242902,  m*h - M = 67355771577060219543576824318878942114
```

`x = i*m + j` with `i < h`, `j < m`; at step `i`, `gamma_i = [j]P`, so the table
holds that x-coordinate; `gamma_i = +-jP`, both candidates are verified with
`[a]P0 = T`. `m < r/2` gives at most one matching record. `T = O` returns 0.

## Lifetime trace of one generation batch

| array | size | lifetime | residence |
| --- | ---: | --- | --- |
| `S_j = {k*Q_j : k<w}`, `Q_0 = P`, `Q_{j+1} = w*Q_j` | 2^38.585 B each | whole chain | local memory, one table per level |
| `den[0..w-1]` | 2^37.585 B | one batch | local scratch, per level |
| `prod[0..w-1]` | 2^37.585 B | one batch | local scratch, per level, reused in place for `inv_k` |
| `x(G_t), y(G_t)` | 12 limbs | one batch | registers |
| start FIFO | 1,152 B | whole chain | one start per level in flight |
| batch output | 2^38.585 B | one batch | giant chain only; the baby table inserts each point immediately |

Forward pass, `k = 0..w-1`: read `x(S_k)` (6 limbs), form `den_k`, store it, read
the running product, store `prod_k`. Reverse pass, after one inversion of
`prod_{w-1}`: read `prod_{k-1}`, `den_k`, `inv_k`, write `inv_k`, then re-read
`x(S_k)` and `y(S_k)` (12 limbs) to form `num`, `x3`, `y3` and store them.
Coordinates cannot stay in registers across 2^32 points, so they are read twice:
18 limbs per point.

| # | pass | step | instr |
| --- | --- | --- | ---: |
| 1 | F | load `x(S_k)` 6 limbs | 6 |
| 2 | F | `den = x(S_k) - x(G_t)` | 18 |
| 3 | F | store `den_k` | 6 |
| 4 | F | load `prod_{k-1}` | 6 |
| 5 | F | store `prod_k` | 6 |
| 6 | R | load `prod_{k-1}`, `den_k`, `inv_k`; store `inv_k` | 24 |
| 7 | R | load `x(S_k)`, `y(S_k)` 12 limbs | 12 |
| 8 | R | `num = y(S_k) - y(G_t)` | 18 |
| 9 | R | `x3 = lambda^2 - x(S_k) - x(G_t)` | 36 |
| 10 | R | `y3 = lambda*(x(S_k) - x3) - y(S_k)` | 36 |
| 11 | R | store `x3`, `y3` | 12 |
| 12 | | loop | 8 |

Surround 188; point `2,298 + 188 = 2,486`; batch `306,400 + 66 = 306,466`.

## Subtraction flag argument

For canonical `a, b < p`, `6 SUBS/SBCS` form `d = a - b` and the chain's final `C`
is the full-width no-borrow flag; the `6 ADCS` add-back then overwrites `C`, so
the selection uses the add-back's carry. If `a >= b` then `d < p` and
`d + p < 2p < 2^384`, so no carry appears and the `CSEL`s keep `d`. If `a < b`
then `d = 2^384 - (b-a)` and `d + p = 2^384 + (p-(b-a))` carries, and the `CSEL`s
keep the low 384 bits, which equal `a - b mod p`. `6 + 6 + 6 = 18`.

## Exceptional operands

Three operand conditions break the affine formula, and each is handled by a rule
that costs nothing on an ordinary batch.

`S_0 = O` in every batch: `k = 0` is peeled, the prefix product runs over `1..w-1`,
and `G_t` is emitted as a 12-limb copy at the ordinary point price.

`G_t = O` in any batch, at any level, on either chain: tested at the top of every
batch, the batch emits `S_k` for `k` up to the batch length by copy and skips the
inversion entirely. This is not hypothetical. `T = [wm]P` has secret
`x = wm = 2^159` inside the coverage interval and gives `G_1 = T - w*m*P = O`, so
every position of giant block `t = 1` has an identity operand; v10's "first baby
block only" rule would have read `x(G_1)` at `k = 1`.

`S_k = +-G_t`, both finite: at most two positions **per invocation**, because for
one fixed `(c,Q,w)` the condition `c = (k -+ t*w)Q` fixes at most one `s` and hence
at most one `t` per sign, and `c = 0` is excluded by the range bound. A zero batch
product detects it, bisection over the prefix products locates it in 32 steps, that
denominator is set to 1, one forward pass recomputes, and the position is emitted
by the identity or doubling rule. Because the bound is per `(c,Q,w)` and the
recursion changes those, recovery is charged inside the recurrence: `4*w` additions
and 4 inversions at every `gen` invocation's own batch width, plus the same minimum
at the sequential base. No aggregate lemma across levels is claimed.

## Store and fabric## Store and fabric

`2^96` shards of `2^32` buckets of 2,568 B; a shard is `2^43.326` B. Fabric: six
radix-2^16 stages, each routing on 16 bits of the shard id, so a stage has `2^80`
switches of `2^16` ports each (`2^96` port entries per stage, `2^102.6` B of
tables, `2^107.6` B of depth-8 queues, both in the memory line). The inline frame
waits in the output queue of the switch just left. Message: two id words carrying
the 96-bit shard id and the 32-bit local bucket index, then opcode|length and the
return address. Per hop `20 + 8*(4 + payload)`.

Insert 1,674: hash 512 + frame 24 + 6x116 + shard 18 (local index, offset,
counter, compare, store, counter write) + 6x68 + completion 16.
Lookup 3,168: 512 + 24 + 6x100 + (6 + 2 + 880) + 6x188 + 16.

## Exact ledger

| Component | Count | Instructions |
| --- | ---: | ---: |
| counter clear (2^128 x 4) | 2^128 | 1361129467683753853853498429727072845824 |
| baby points (x 2,486) | 170141183500083312998042844621465260110 | 422970982181207116113134511728962636633460 |
| baby batches (x 306,466) | 39614081266355540835787891864 | 12140369029374917177780572067992624 |
| baby inserts (m x 13,951) | 170141183460469231731687303715884105728 | 2373639650457006251888769574140299159011328 |
| giant points (x 2,486) | 120194554563487971434501195744363259938 | 298803662644831096986169972620487064205868 |
| giant batches (x 306,466) | 27984975502707057500853791933 | 8576443502412621084056658198538778 |
| giant lookups (h x 15,269) | 120194554535502995931794138175292242902 | 1835250653202595244882564695798537256870638 |
| fixed: 2^24 reserve, four scalar mults | - | 20297752 |

Sum **4932026098670135995512030514555243476396272** instructions
(`2^139.994745`), `W = 308251631166883499719501907159702717274767/125 =
2^130.857376134639`. `time_log2` = **130.857377**, rounded up. Preprocessing
**2^130.039578** (exact `130.039577109371`). Peak memory **2^139.005625** (exact
`139.326429487537`) = `873845118503964793019135413382158794934528` bytes, from
the same trace: index `2^139.326`, small table `2^37.6`, prefix scratch `2^38.6`,
output buffer `2^38.6`, FIFO 1,152 B, router ports `2^102.6`, queues `2^109.2`
(slots sized 192 B for the 21-word reply). Four small tables and four scratch sets
are live because each level steps by `Q_j`, not `Q_0`.
Advice 0. Halves `2^139.022` / `2^138.964`, balanced to 0.059 bits.

## Success probability

`Pr[x < M] = M/r = 0.390001` by exact counting, times the bucket-capacity factor.
That factor is a theorem here, not a model: the index is `h(x) mod 2^128` with
`h(x) = sum_{i<33} a_i x^i` over `F_p` and 33 fresh random coefficients, which is
33-wise independent on distinct inputs. A union bound gives
`P[some bucket holds >= 33] <= 2^128 * C(m,33) * 2^-4224 <= m/(33! * 2^32) <= 2^-27.6`,
using only the coefficients and no random-function assumption. Success is at least
`0.390001*(1 - 2^-27.6) > 0.39`, and the insert aborts before writing on a full
bucket.

Earlier candidates used two keyed SipHash-1-3 calls under a random-function model.
At `2^127` queries with a 128-bit output the PRF hybrid loses `q^2/2^128 = 2^126`,
so that model cannot support the bound. The 33-wise family replaces the reduction
with a moment computation, at a cost of about 1.8 bits.

## What was run## What was run

`python3 ledger.py` prints both schedules and the memory breakdown, and the eight
rows sum exactly to the stated total. `python3
../rho-negation-class-analysis/analysis.py` reproduces the three rho models.
`echo '{"order": 4099}' | python3 experiment.py` exhausts every scalar in
`[0, m*h)` and the coverage boundary. Preflight and the Docker experiment were
run; nothing is uploaded.

## Limitations

* Conditional analytic bound; not a proof, qualification or executed attack.
* The store is a specified abstraction with per-hop prices, not an implementation.
* H1 is a model; no production-size build was run.
* Memory `2^139.3` bytes; 39% coverage fails above `M`.
* Rho is not competitive under this price (see the analysis); batching inversions
  across independent walks is not analysed.
* No baseline is qualified for this track.

## Provenance

Textbook BSGS with Montgomery batch inversion, a 33-wise independent polynomial hash, a bucketed index. The
unpromoted `submissions/secp256k1-ecdlp` control was read as a structural
comparator only. All eight candidates are this session's own work.
