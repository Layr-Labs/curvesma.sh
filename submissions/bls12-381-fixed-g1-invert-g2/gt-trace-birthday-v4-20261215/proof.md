# bls12-381-fixed-g1-invert-g2: gated early-stop GT birthday search with trace-invariant Frobenius folding (v4)

## Claim

For nonidentity `P` in G1 fixed by the challenge and uniform `z` in GT, the classical algorithm below succeeds with probability
at least `0.39019` over the uniform challenge and fresh algorithm coins,
with **expected** total work at most `2^125.10` target-group-operation
equivalents (`C = 20000` scalar AArch64 instruction equivalents),
including the 39.02% run gate, preprocessing, collision-table zeroing,
routing, failed/aborted runs, verification and output. Peak memory is
at most `2^136.01` bytes. Preprocessing inside an opened run is at most
`2^116.90` units and is included in the expected total. Nonuniform
advice is 0 bytes. Worst-case work in an opened run is at most
`2^129.55` units under the explicit probe caps and total-generated-leaf cap including redraw waste below.
Heuristics and their limitations are disclosed below. This is an
analytic claim, not a practical execution, and it is not competitive
with the STNFS frontier on this track (see Limitations).

This is a v4 revision. The v3 submission on the fixed-G1 track
(a0c0a84a) was rejected on two grounds, both fixed here by
construction rather than by allowance: (i) routing was an
8-instruction remote enqueue inside a 24-instruction allowance
across `2^73` nodes, with no concrete delivery mechanism, flow
control, or bounded queue storage -- step 5 now specifies a
73-dimensional hypercube with dimension-order store-and-forward
routing, credit-based flow control, fixed-size queues counted in
peak memory, and a 768-instruction-per-leaf routing charge
itemised step by step at worst-case hop count; (ii) index and
fingerprint bits were raw low bits of Montgomery-form `coeff0`,
whose distribution was unsupported -- key bits now come from a
specified ARX mixer applied to the full canonical `coeff0`
(charged in the ledger), so uniformity rests on the standard
hash heuristic for that mixer, and the experiment measures
hashed-key probe statistics in an actual linear-probing table.
Canonicalisation of `coeff0` before mixing charges 9
conditional subtractions, enough for any limb value, so no
kernel output bound is assumed. The success model derives the
11/12 clustering factor from difference sets, as in v3.

## Reduction to a GT discrete logarithm

Compute `g = e(P, Q0)` for a fixed standard G2 generator `Q0`. Then
`z = g^y` for unique `y mod r`, and the output is `Q = [y]Q0`. One
pairing and one G2 scalar multiplication are charged in preprocessing.
The problem is exactly the GT discrete logarithm `z = g^y`.

GT is the prime-order subgroup of `F_{p^12}^*` of order `r`,
`log2(r) = 254.857089`. Frobenius `z -> z^p` acts on GT as exponentiation
by `p mod r`, of order 12 (`p^6 = -1 mod r`, `p^12 = 1 mod r`), giving
12-element orbits `{z^{p^k}}`. In the standard tower
`F_{p^12} = F_{p^6}[w]/(w^2 - v)`, `Tr(z) = 12 * coeff0(z)`, so the
constant coefficient `coeff0` is Frobenius-invariant and keys the
orbit, up to distinct orbits sharing a constant coefficient (handled
below). Orbit count `N = (r - 1)/12`, `sqrt(N) = 2^125.636063`. The
12-fold folding costs nothing per leaf; explicitly canonicalising over
12 Frobenius images would cost thousands of instructions per leaf and
is not used. Negation-only canonicalisation (conjugation is inversion
on cyclotomic elements) would score about 1.73 bits worse.

Tower basis and representation: `F_{p^2} = F_p[u]/(u^2 + 1)`, `F_{p^6} = F_{p^2}[v]/(v^3 - (1 + u))`, `F_{p^12} = F_{p^6}[w]/(w^2 - v)`, basis ordered `{u^i v^j w^k}`, and `coeff0` is the `i = j = k = 0` coefficient, the only basis component with nonzero trace. Base-field coefficients are held in Montgomery form inside the
multiplication kernel. Key material is **not** taken from raw
`coeff0` limbs. First, `coeff0` is canonicalised: 9 conditional
subtractions of `p` are applied to its 6 limbs (each: 6
`subs`/`sbcs` + 6 `csel` + overhead, charged 15
instructions, 135 total in the key-extraction line). Any limb
value below `2^384` is mapped by 9 subtractions to the
canonical representative in `[0, p)` (since
`2^384 / p < 10`), whatever output bound the multiplication
kernel has; the subtractions are no-ops on an already canonical
representative. **Canonical representation invariant:** the mixer
below sees only the canonical Montgomery-form limbs of `coeff0`
in `[0, p)`, so every element of a Frobenius orbit, and every
recomputation of the same leaf, yields bit-identical key material
regardless of kernel laziness.

Second, the canonical limbs `l_0..l_5` are passed through a
fixed ARX mixer (all arithmetic mod `2^64`, constants fixed and
public): state `s = 0x9E3779B97F4A7C15`; for each limb,
`s ^= l_i + 0x9E3779B97F4A7C15 + (s << 6) + (s >> 2)`;
`s *= 0xBF58476D1CE4E5B9`; `s ^= s >> 27` (8 instructions per
limb, 48 total). Output expansion, for `i = 0..4`:
`x = s + i * 0x9E3779B97F4A7C15` (precomputed constants);
`x ^= x >> 30`; `x *= 0xBF58476D1CE4E5B9`; `x ^= x >> 27`;
`x *= 0x94D049BB133111EB`; `x ^= x >> 31` (12 instructions per
output word including store, 60 total), plus 12 instructions of
finalisation/loop control: mixer total 120 instructions,
charged in the key-extraction line. The 320-bit output `H` is
the sole source of index, fingerprint and extended-key bits
(step 5). The distribution heuristic is now exactly this: **the
mixer output `H` is modelled as a uniform independent 320-bit
string for distinct canonical `coeff0` values** (standard
hash-function heuristic for a specified ARX mixer). No assumption
is made about low bits, shard balance, or any other statistic of
raw `coeff0` limbs. The remaining trace-key assumption is only
that distinct orbits rarely share the full canonical `coeff0`
(fiber collisions, quantified below); those share `H` by
construction and are detected by regeneration and full
comparison. `experiment.py` implements this exact mixer, checks
orbit invariance and lazy-representative canonicalisation on the
toy tower, and measures probe-displacement and shard-balance
statistics of hashed keys in an actual linear-probing table.

## Algorithm

1. **Gate.** Fresh 128-bit random value; open with probability
   `p_gate = 0.3902` exactly, else abort before preprocessing.
2. **Run seed and deterministic coefficients.** On opening, draw a
   256-bit run seed. Step coefficients `(a_j, b_j)`, `j = 1..m`,
   `m = 2^20`, and midpoint coefficients `(a0, b0)` for block-attempt
   counter `c = 0, 1, 2, ...` are derived from SHAKE256 with a
   fixed-width encoding: 32-byte seed, 1-byte domain separator
   (`0x01` for steps, `0x02` for midpoints), then the index as a
   fixed-width little-endian unsigned integer -- step index `j` as
   uint32 (21 bits used, `j <= 2^20`) for steps, block-attempt
   counter `c` as uint128 for midpoints (values below
   `2^108` on this track, step 5, so the high bytes are zero).
   Two 64-byte outputs are reduced mod `r` to give the coefficient
   pair. Redraws (step 4) consume successive values of `c`, so there
   is no separate redraw index in the PRF input or the leaf
   identifier: `c` alone identifies the exact attempt, accepted or
   discarded, and regeneration from an identifier is exact. PRF cost is a few
   hundred instructions per block, charged in preprocessing. This
   makes every leaf regenerable from its identifier (step 5) with no
   stored coefficient table.
3. **Fixed random step set.** `T_j = g^{a_j} z^{b_j}` with inverses
   by conjugation, stored as representations. Fixed across blocks, not
   an arithmetic progression in exponent space.
   Generator nodes: `2^73` generator nodes, co-located with the
   `2^73` home nodes of step 5; blocks are assigned to generator
   nodes round-robin by block counter. Each generator node holds
   a full replica of the step set (`2^20` elements x 576 bytes
   = `2^29.17` bytes per node, inside the non-table half of its
   64-bit local space; inverses are obtained by conjugation, not
   stored). Step-set construction (below) is performed once and
   the representations are broadcast to all generator nodes:
   total broadcast volume `2^73 x 2^29.17 = 2^102.17` bytes,
   charged at 1 instruction-equivalent per 8 bytes
   (`2^99.17` instructions), covered by the preprocessing
   margin in the ledger. Replica storage summed over nodes is
   negligible against the `2^136`-byte table in peak memory.
4. **Blocks, redraws, and the total-generated cap.** Let
   `K = 2m + 1 = 2097153`. A block attempt with counter `c` computes
   midpoint `R = g^{a0} z^{b0}` and leaves `R` and
   `R * T_j^{+/-1}`, `K` leaves with relation coefficients
   `(a0 +/- a_j, b0 +/- b_j)`. Each leaf is one `F_{p^12}`
   multiplication. Inverse leaves use `T_j^{-1}` obtained by
   conjugation (sign flips on the 6 odd-`w` coefficients, each a
   Montgomery-form negation at 2 instructions per limb:
   72 instructions per conjugation, one per `j` per block,
   amortised 36 instructions per leaf, itemised in the
   key-extraction/handling ledger line). Identity midpoint or any
   identity leaf discards the whole attempt (a redraw): the next
   attempt uses the next counter value `c + 1`, at most 8 discarded
   attempts in a row before an accepted attempt, exceeding which
   aborts the opened run.

   The cap is on **total generated leaves including redraw waste**,
   not on accepted leaves. Attempt counters are restricted to
   `c < A_max = floor(6 sqrt(N) / K)`, about `2^107.221` attempts
   on this track, assigned round-robin to generator nodes; no node
   starts an attempt with `c >= A_max`, so no global counter
   communication is needed and in-flight attempts are already
   counted by their counter values. Total generated leaves,
   accepted plus discarded, are therefore at most
   `L_cap = K * A_max <= 6 sqrt(N)`, about `2^128.221`; the run
   aborts when the attempt range is exhausted without a verified
   collision. Worst-case work below charges every generated leaf,
   discarded ones included, at the full per-leaf worst-case cost,
   and midpoint exponentiations number at most `A_max`, so redraw
   waste cannot multiply the worst case or the counter range.
   Success loss is negligible: an attempt is discarded only if one
   of its `K` leaves is the identity, probability at most `K/r`
   per attempt, so by a union bound over at most `A_max` attempts
   the probability of any redraw (hence of the 8-in-a-row cap, or
   of accepted leaves falling materially below `L_cap`) is below
   `2^-120`; the floor in `A_max` removes fewer than `K` leaves
   from the nominal `6 sqrt(N)` cap. Expected redraw waste is
   likewise negligible against the per-leaf ledger.
5. **Sharded collision table.** `2^131` slots of 32 bytes
   (`2^136` bytes), sharded over `2^73` home nodes with `2^58` slots
   per node. Slot index is bits 0-130 of the mixer output `H`: the top 73
   index bits select the home node, the low 58 bits select the slot
   within the node. Each node's table is `2^58 x 32 = 2^63` bytes,
   half its 64-bit local byte address space, leaving the other half
   for code, descriptor queues, step-set replicas and buffers; no node
   forms an address beyond 64 bits. A slot stores an 8-byte
   fingerprint, exactly `H` bits 131-194, and a 24-byte leaf
   identifier field containing the block-attempt counter `c`
   (108 bits: under the total-generated cap of step 4,
   redraw attempts included, `c < A_max`, about `2^107.221`
   attempts, so `c` fits in 108 bits with the redraw
   consumption already counted, no extra factor), the within-block
   offset (22 bits for
   `2m + 1 = 2097153` leaves), and, in the 62 spare bits, an
   extended key: `H` bits 195-256. Identifier plus extended key is
   130 + 62 = 192 bits, exactly the field width. The full
   element is never stored. An empty slot is the all-zero 32-byte
   record (table zeroing, below, initialises every slot to it); a
   generated leaf whose stored record would be exactly all-zero --
   possible only for counter/offset zero with zero fingerprint and
   extended key, probability below `2^-120` -- is discarded,
   counted toward the total-generated cap, and never inserted, so
   occupancy is unambiguous. Each home node performs probe/insert
   for its shard serially, one descriptor at a time in dequeue
   order, completing the probe sequence and slot write before
   starting the next descriptor for that shard; there are no
   concurrent inserts into a shard, so the linear-probing
   invariant holds with no lost updates or double-claimed empty
   slots. Serialisation affects elapsed time only, not the
   instruction count charged per leaf.    Routing mechanism (concrete; charged 768 instructions per leaf
   in the ledger, at worst-case hop count, not average). The
   `2^73` nodes form a 73-dimensional hypercube: node addresses are
   73-bit strings (the top 73 index bits of `H`), and each node has
   73 links, to the neighbours differing in one address bit. A leaf
   descriptor is a fixed 64-byte record: 131-bit slot index,
   64-bit fingerprint, 62-bit extended key, 130-bit leaf
   identifier, padding/flags. Routing is dimension-order
   store-and-forward: at each hop, if the current node address
   differs from the destination home-node address, forward on the
   link corresponding to the lowest differing bit. Each hop fixes
   one more address bit, so a descriptor traverses at most 73 hops
   (mean 36.5 for uniform destinations, but the ledger charges the
   73-hop worst case for every leaf), delivery to the destination
   home node is exact, and the route is acyclic, so credit waits
   (below) cannot deadlock: a descriptor only ever waits for a
   queue strictly closer to its destination in hop order.

   Queues and flow control are bounded by construction. Per node
   there are 73 outbound queues (one per link) and 73 inbound
   queues (one per link), each a fixed ring buffer of 256
   descriptors (256 x 64 = 16 KiB per queue; 146 queues x 16 KiB
   is under `2^21.2` bytes of queue storage per node, counted in
   peak memory below). Flow control is credit-based per link: the
   receiver initially grants 256 credits (its inbound ring
   capacity); the sender may enqueue a descriptor on a link only
   while holding a credit for it, decrementing per descriptor;
   the receiver returns credits in batches of 64 as it drains its
   inbound ring. If an outbound queue is full or credits are
   exhausted the generator stalls (backpressure); no descriptor is
   ever stored outside these fixed rings, so total in-flight
   descriptors are at most `2^73 x 146 x 256 < 2^94.2` and queue
   memory is bounded, not merely expected. Link transfers move
   descriptors in batches of up to 64 (4 KiB) drawn from the
   outbound ring, but the per-descriptor accounting below does not
   assume full batches except for credit returns, which are
   batched 64-at-a-time by construction. There is no per-leaf
   acknowledgement: credit return is the acknowledgement, and the
   destination home node frees the descriptor after probe/insert
   and returns its final credit the same way.

   Per-leaf routing charge, itemised (instructions, summed over
   source, intermediate and destination nodes):
   source descriptor formation 24, destination extraction 6,
   outbound enqueue 8, batch header amortised 2, flow-control
   check 4, source miscellany 4 (subtotal 48); per hop: descriptor
   copy `LD64B`/`ST64B` 2, queue head/tail update 2, next-hop
   computation (xor of addresses, lowest set bit, link select) 3,
   credit accounting amortised 1 (subtotal 8 per hop, at most
   73 hops = 584); destination dequeue 8, slot-index extraction 6,
   slot address formation 6, final credit return amortised 4,
   handoff to probe/insert 8 (subtotal 32); early-stop
   coordination allowance 40 (below); margin 64. Total
   48 + 584 + 32 + 40 + 64 = 768. This is an implementation
   budget for the mechanism as described, not a sensitivity
   allowance: every step a descriptor takes is one of the steps
   above, bounded in count by the hop bound.

   Early-stop coordination: the node verifying a collision floods
   a stop token on a spanning tree of the hypercube
   (`2^73 - 1` tree edges, one 64-byte message per edge, at most
   128 instructions of processing per message, total under
   `2^80` instructions, negligible against cap work and covered
   many times over by the 40-instruction-per-leaf coordination
   allowance). Generators check the stop flag once per block;
   overshoot after a collision is at most the in-flight
   descriptors (under `2^94.2`, above) plus one in-progress block
   per generator node (`2^73 x 2^21 = 2^94` leaves), both
   negligible against the total-generated cap (in-flight attempts already counted by counter value, step 4) and already charged per leaf in
   the ledger/worst case. Worst-case queue and coordination work
   is therefore bounded: every descriptor costs at most the
   768-instruction routing charge, queues cannot grow, and the
   stop flood is a fixed `2^80`-instruction bound.
   Two slots move in one 64-byte scalar load/store (`LD64B`/`ST64B`,
   FEAT_LS64) at the home node. Linear probing within the node,
   capped at 4096 probes per leaf; exceeding the cap aborts the opened
   run (success loss negligible under the hashed-index heuristic at
   load factor 0.032 at the typical stopping point and
   0.146 at cap). Table zeroing is charged at 2.125 instructions per 64-byte chunk: one `ST64B` store (1), one address-advance add (1; `ST64B` has no post-indexed update), and loop control amortised over a 16-chunk unrolled traversal (2/16 = 0.125), summed over nodes: `2.125 * 2^130 = 2^131.09` instructions, charged in preprocessing.

   Fingerprint matches are common and are filtered in-slot before any
   regeneration: index plus fingerprint is 195 hash bits, so among
   expected opened-run leaves the expected number of leaf pairs
   sharing them is about `2^56.0` (about `2^60.4` at cap).
   Regenerating on every such match would be wasteful and capping
   regenerations at that level would destroy success, so the extended
   key in the identifier field is compared first: a fingerprint match with a differing extended key is not a collision candidate — linear probing simply continues past that slot and the new leaf is inserted normally at the first empty slot in its probe sequence, with no regeneration and no abort. Only pairs agreeing
   on all 257 stored hash bits trigger regeneration, at which point the
   full canonical `coeff0` values are compared and the 12-image orbit
   test is run (so both hash collisions and `coeff0` fiber collisions
   are detected, never silently accepted), expected
   about 0.016 such events per opened run. Regeneration of an earlier
   leaf costs PRF midpoint coefficients, a midpoint exponentiation
   (about 446 `F_{p^12}` multiplications, see ledger), one leaf
   multiplication, and the 12-image orbit test; expected total
   regeneration cost is negligible per leaf and is covered by the
   preprocessing margin. Regenerations are capped at `2^20` per
   opened run, exceeding which aborts the run; at the expected rate
   above the Poisson tail beyond `2^20` is negligible, so the success
   loss from this cap is negligible, and worst-case regeneration work
   is bounded by `2^20` regenerations (below `2^44` instructions,
   negligible against cap work).
6. **Early stopping and cap.** Stop at the first verified orbit
   collision: leaf `i` equal to leaf `j` raised to `p^k` gives
   `a_i + b_i x = p^k (a_j + b_j x) mod r`; try all 12 `k`, verify
   candidates. If the linear equation is degenerate
   (`b_i - p^k b_j = 0 mod r` for the matching `k`), the collision
   yields no candidate: the new leaf is inserted and the search
   continues (insert-and-continue, no abort). Degeneracy requires an
   exact relation among PRF coefficients, probability about `1/r`
   per collision, so the success loss is about `1/r`, included in
   the negligible-loss accounting below. False full-`coeff0` (fiber) collisions are negligible here even at the larger cap: about `2^251.3` orbits map into `2^380.7` possible constant coefficients, and cap leaf pairs are about `2^255.4`, so the expected number of false full-coefficient pairs at cap is about `2^-125`. Fingerprint-level matches are far more numerous and are filtered by the extended key as described in step 5.

## Success probability: clustering derivation

Work in exponent space `Z_r`. A block is `R + S` with symmetric step
set `S = {0, +/-t_j}`, `K = 2m + 1` leaves, `t_j = a_j + b_j x` fixed
unknowns. A new block with midpoint `R` collides in orbit space with a
prior block `R_j` iff `R + s = p^k (R_j + s')` for some `s, s' in S`,
`k in 0..11`, i.e. iff `R` lies in the dangerous set
`p^k(R_j + S) - S`, of size `|p^k S - S|`.

- `k = 0`: `|S - S| <= (K^2 + 1)/2`. Representations `s - s'` duplicate
  under `(s, s') -> (-s', -s)` by symmetry of `S`. This is the
  clustering factor that halved the exponent in the sibling ECDLP
  design, where negation classes make `k = 0` the only channel.
- `k = 6`: `p^6 = -1`, so `|-S - S| = |S + S| <= (K^2 + 1)/2` by the
  same duplication `(s, s') -> (-s', -s)`.
- `k not in {0, 6}`: `|p^k S - S| = K^2 (1 - o(1))`. No duplication
  identity exists: `(s, s') -> (-s, -s')` maps the value to its
  negative, a different element; collisions among the `K^2` values
  require algebraic relations among the random `t_j` and are
  negligible at `K^2 = 2^42 << r`.

Total dangerous values per prior block: `(10 + 1/2 + 1/2) K^2 = 11 K^2`,
against `12 K^2` for independent leaves. Overlaps between channels and
within-block orbit collisions are lower order at `K^2 << r`. Hence,
with `L` leaves generated, the no-collision probability is

```
exp(-11 L^2 / (24 N))   (heuristic, N = (r-1)/12 orbits)
```

i.e. the naive orbit-birthday exponent `L^2/(2N)` scaled by `11/12`,
not by `1/2`: Frobenius folding supplies ten unclustered channels and
two clustered ones. The experiment measures `|p^k S - S|/K^2` per
channel (about 0.5 for `k = 0, 6`, about 1.0 otherwise) and simulates
the block structure at the exact simulated leaf count
`L_sim = 952` leaves (56 blocks of 17, ratio `L_sim/sqrt(N) = 1.475`
in the toy parameters), with the model evaluated at that exact
count, matching
`1 - exp(-11 L^2/(24 N))` and excluding the halved-exponent model.

At the total-generated cap `L_cap = K * floor(6 sqrt(N) / K)`,
accepted leaves equal `L_cap` up to the negligible redraw/floor
losses of step 4, so opened-run success
`s_cap = 1 - exp(-16.5) = 0.99999993`. Cold success
`0.3902 * s_cap = 0.390200`, above the required `0.39` with margin
after the negligible losses above. Expected opened-run leaves
`E[min(T, 6 sqrt(N))] = sqrt(6 pi N / 11) = 1.30904 sqrt(N)` (erf
correction below `10^-7`); expected leaves cold
`0.3902 * 1.30904 sqrt(N) = 0.51079 sqrt(N) = 2^124.667`.

## Cost ledger

Per leaf:

| Item | Instructions |
|---|---:|
| `F_{p^12}` multiplication (1/leaf) | 22996 |
| Key extraction (canonicalisation 135 + ARX mixer 120 + inverse-leaf conjugation amortised 36 + coefficient handling/loop/record formation 25) | 316 |
| Hypercube routing to home node (worst-case hops, itemised step 5) | 768 |
| Table probe/insert at home node, expected | 12 |
| Preprocessing and midpoint search amortised | 48 |
| **Total per leaf** | **24140** |

Preprocessing and midpoint-search amortisation, itemised: table zeroing `2.125 * 2^130 = 2^131.09` instructions (store + address advance + amortised loop control per 64-byte chunk, itemised in step 5) over expected opened-run leaves `2^126.025` is 33.4 instructions per leaf. Midpoint exponentiation `R = g^{a0} z^{b0}` is search work, not preprocessing: by simultaneous square-and-multiply it costs about 446 `F_{p^12}` multiplications per block (255 squarings, about 191 multiplications on average), i.e. about 4.9 instructions per leaf over a `2^21`-leaf block. Step-set construction is `2^20` exponentiations of the same form, about `2^43.3` instructions absolute; PRF evaluation is a few hundred instructions per block plus `2^20` step derivations; the reduction pairing and output scalar multiplication are below `2^35` instructions generously bounded; gate and expected regeneration (step 5) are negligible. Queue-buffer zeroing (under `2^94.2` bytes aggregate) adds under `2^92` instructions, negligible here. These sum to under 39 instructions per expected leaf; the 48-instruction line carries the remainder as margin. In absolute terms opened-run preprocessing proper (excluding midpoint exponentiation, classified as search work above) is at most `2^116.90` units: zeroing `2.125 * 2^130 / 20000 = 2^116.80` units dominates, and step-set construction, step-set broadcast to generator nodes, PRF evaluation, and the reduction pairing/output scalar multiplication are each negligible against it. It is included in the total.

The BLS12-381 dense `F_{p^12}` multiplication is priced at the track cost model's reference count: `tracks/docs/COST_MODEL.md` measures blst dense Fp12 multiplication at 22,996 instructions, rounded to `C = 20000`, in the same tower representation used here, with reduction and internal additions/memory included. That reference count is the pricing basis for the ledger. A tower cross-check from the 383-instruction base-field reference multiply (Karatsuba composition, reproduced by `tower_count.py`) gives about 24,702; at that price the per-leaf total is 25,846 and the recomputed score is 125.04, still below the claimed 125.10, so the claim covers both the reference count and the tower cross-check. Sensitivity: multiplication at 18,000 gives score about 124.60; at 26,000, about 125.11.

Expected total work:

```
E[work] = 2^124.667 leaves * 24140 instructions / 20000
        = 2^124.938 units
        <= 2^125.10 units   (claimed)
```

Worst-case opened-run work uses the explicit caps, not expectations:
total generated leaves including redraw waste at most
`L_cap <= 2^128.221` (step 4), each charged at per-leaf cost
with probing at its
4096-probe cap (4096 x 6 = 24,576 extra instructions), plus
the `2^20` regeneration cap (below `2^44` instructions) and
preprocessing, the bounded queue/coordination work of step 5 (routing already charged at worst-case hops per leaf; stop flood under `2^80` instructions; in-flight descriptors under `2^94.2`), under `2^129.55` units. The claimed score is expected
work with the gate and early stopping, matching the accounting
convention of gated frontier submissions; the worst-case figure is
stated for readers who require it.

## Memory and advice

Peak memory is the `2^136`-byte sharded table (`2^73` home nodes x
`2^63` table bytes, half of each node's 64-bit local space), plus
bounded routing queues (146 fixed rings of 256 x 64 bytes per
node, under `2^21.2` bytes per node, under `2^94.2` bytes
aggregate), step-set replicas (`2^73` x `2^29.17` bytes
aggregate `2^102.17` for BLS-sized elements; less here if
elements are smaller), and code/buffers (under `2^24` bytes per
node, `2^97` aggregate). Every non-table component is below
`2^103` bytes aggregate, so peak memory is at most `2^136.01`
bytes with the queue storage explicitly included, not absorbed
silently. Memory capacity is reported, not scored, per track
rules; accesses, routing and zeroing are charged as instructions.
Nonuniform advice is 0 bytes: coefficients are PRF-derived inside the
run from the run seed.

## Heuristics and limitations

1. **Birthday model with derived clustering factor** `11/12`, as
   derived above and simulated in the experiment. Still a heuristic:
   dangerous-set overlaps and step-set algebraic relations are argued
   negligible at `K^2 << r`, not proved.
2. **Trace-key collisions and hash heuristic.** Index,
   fingerprint and extended-key bits are mixer output `H` over the
   full canonical `coeff0`; no low-bit statistic of raw `coeff0`
   is assumed. The heuristic is exactly: `H` uniform independent
   for distinct canonical `coeff0` values, plus distinct orbits
   rarely sharing full `coeff0` (fiber collisions negligible for
   BLS12-381 by the counting in step 6, and detected by
   regeneration/full comparison in any case). Probe-displacement
   and regeneration losses are negligible under the hashed-index
   heuristic at the stated load factors; the experiment measures
   hashed-key probe statistics in an actual linear-probing table
   at moderate scale. The negation-only fallback avoids the
   trace key at about 1.73 bits worse score.
3. **Expected-work scoring**, worst case stated above with explicit
   probe caps and the total-generated-leaf cap including redraw waste.
4. **`F_{p^12}` multiplication budget** as derived in
   `tower_count.py`, with sensitivity above. Kernel engineering cannot
   move this score by more than about 0.4 bits; leaf count dominates.
5. **Machine model.** Scalar AArch64, FEAT_LS64 slot/descriptor
   moves, `2^73` nodes in a 73-dimensional hypercube with
   dimension-order store-and-forward routing, credit-based flow
   control, fixed bounded queues counted in peak memory, and
   routing charged at 768 instructions/leaf at worst-case hop
   count (step 5, itemised). No SIMD, no custom hardware, no
   uncharged advice. What is not modelled: link bandwidth as a
   time (not instruction) constraint, node failures, and any
   instruction cost of the physical fabric beyond the per-hop
   descriptor handling itemised in step 5. Queue contention
   cannot create unbounded storage or work: queues are fixed
   rings, senders stall on credits, and every descriptor's hop
   count and per-hop work are bounded above.
6. **Relation to the leaderboard.** At submission time the accepted entry was 124 and the published awaiting-review best was 104.0095 via STNFS, about 21 bits below this claim. This submission does not beat the accepted score. Nothing here
   reproduces STNFS; this is a self-contained generic baseline whose
   nonstandard ingredients are free 12-fold folding via the trace
   invariant and the clustering analysis above.

## Verification

`experiment.py` (standard library only, deterministic, seconds) checks
on a toy `F_{p^12}` tower (`p = 211`, GT order 229) that `coeff0` is
Frobenius-invariant, conjugation is inversion, and a `coeff0`
collision recovers the secret; measures dangerous-set sizes per
Frobenius channel; simulates the abstract block structure against the
`11/12` model; implements the exact production ARX mixer and checks
that Frobenius images and lazy representatives (`coeff0 + k*p`)
canonicalise and hash identically; inserts hashed keys derived from
structured (quadratic-sequence) `coeff0`-like values into an actual
linear-probing table at load factor 0.25 and measures mean/max probe
displacement and shard balance against the uniform-hash model; and
recomputes the score (`124.938 < 125.10`).
`tower_count.py` reproduces the multiplication budget derivation.
Neither validates production heuristics or assembly counts; the
hashed-table measurement supports the probe-loss accounting at
moderate scale under the stated hash heuristic, and does not prove
mixer uniformity in the production regime.
