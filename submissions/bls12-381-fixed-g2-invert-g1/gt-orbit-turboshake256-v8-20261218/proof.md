# bls12-381-fixed-g2-invert-g1: gated early-stop GT birthday search with orbit-canonical Frobenius folding, TurboSHAKE256 leaf hash (v8)

## Claim

For nonidentity `Q` in G2 fixed by the challenge and uniform `z` in GT, the classical algorithm below succeeds with probability
at least `0.39019` over the uniform challenge and fresh algorithm coins,
with **expected** total work at most `2^127.85` target-group-operation
equivalents (`C = 20000` scalar AArch64 instruction equivalents),
including the 39.02% run gate, preprocessing, collision-table zeroing,
routing, failed/aborted runs, verification and output. Peak memory is
at most `2^136.01` bytes. Preprocessing inside an opened run is at most
`2^117.00` units and is included in the expected total. Nonuniform
advice is 0 bytes. Worst-case work in an opened run is at most
`2^131.85` units under the explicit probe caps and total-generated-leaf cap including redraw waste below.
Heuristics and their limitations are disclosed below. This is an
analytic claim, not a practical execution, and it is not competitive
with the STNFS frontier on this track (see Limitations).

This is a v8 revision of the accepted v7 package (claim 128.00). The **only** design change is the leaf key hash: SHAKE256 is replaced by TurboSHAKE256 (RFC 9861, Keccak-p[1600,12], same rate 136 bytes, capacity 512 bits and delimited suffix, domain byte `D = 0x1F`), priced by the identical scalar itemisation with the round term halved (below): hash 41472 -> 22272 instructions/leaf, per-leaf total 182840 -> 163640, recomputed score 127.859 -> 127.699, claimed 127.85 (margin 0.151 bits). Everything else is unchanged from v7: the canonical representative is still the lexicographic minimum over the 12 Frobenius conjugates of the full `F_{p^12}` element (distinct orbits have distinct canonical representatives exactly, so false collisions are only TurboSHAKE256 hash collisions), conjugate generation is still charged at full generic constant-multiplication rates, and clustering, routing, probing, zeroing, caps and the step-2 coefficient PRF (still SHAKE256, in preprocessing) are as in v7. The v7 redesign itself had replaced the rejected v6 trace-fiber / nonstandard-mixer key with this orbit-canonical key; that history is unchanged.

## Reduction to a GT discrete logarithm

Compute `g = e(P0, Q)` for the fixed standard G1 generator `P0`. Then
`z = g^x` for unique `x mod r`, and the output is `P = [x]P0`. One
pairing and one G1 scalar multiplication are charged in preprocessing.
The problem is exactly the GT discrete logarithm `z = g^x`.

GT is the prime-order subgroup of `F_{p^12}^*` of order `r`,
`log2(r) = 254.857089`. Frobenius `z -> z^p` acts on GT as exponentiation
by `p mod r`, of order 12 (`p^6 = -1 mod r`, `p^12 = 1 mod r`), giving
12-element orbits `{z^{p^k}}`. Orbit count `N = (r - 1)/12`, `sqrt(N) = 2^125.636063`. The 12-fold folding is by explicit canonicalisation over the 12 Frobenius conjugates (below), charged in full in the ledger; this is deliberately more expensive than the rejected trace-invariant key, in exchange for removing its unsupported fiber/distribution heuristics. Negation-only canonicalisation (conjugation is inversion on cyclotomic elements) would fold only 2-fold and score about 1.73 bits worse in leaf count before key-extraction costs.

Tower basis and representation: `F_{p^2} = F_p[u]/(u^2 + 1)`, `F_{p^6} = F_{p^2}[v]/(v^3 - (1 + u))`, `F_{p^12} = F_{p^6}[w]/(w^2 - v)`, basis ordered `{u^i v^j w^k}` (coefficient index `i + 2j + 6k`). Base-field coefficients are held in Montgomery form inside the multiplication kernel.

**Canonical orbit representative (v7 design change).** The collision
key is no longer derived from the trace invariant `coeff0`. For a
leaf element `z`, form its 12 Frobenius conjugates
`z, z^p, ..., z^{p^11}` and take the lexicographic minimum of their
canonical encodings, where the encoding of an element is its 12
coefficients in basis order, each coefficient represented by its
canonical Montgomery-form limbs in `[0, p)` (6 little-endian
64-bit limbs). This representative is a function of the Frobenius
orbit alone: starting from any conjugate `z^{p^k}` produces the same
set of 12 conjugates and hence the same minimum. Distinct orbits
have disjoint conjugate sets, so distinct orbits have distinct
canonical representatives exactly -- there is no trace fiber and no
fiber-collision term anywhere in the accounting. The only false
collisions possible are TurboSHAKE256 hash collisions (below),
detected by regeneration and full canonical-representative
comparison (step 5).

Canonicalisation of coefficients: **all 12 conjugates** are
canonicalised before comparison, exactly as `experiment.py` does
(`canonical_rep` encodes every conjugate). Each conjugate has 12
coefficients, each mapped to its canonical Montgomery representative
in `[0, p)` by 9 conditional subtractions of `p` (each
charged 18 instructions, 162
per coefficient, 1944 per conjugate), for
`12 x 1944 = 23328` instructions total in the
key-extraction line. No conjugate is assumed already canonical. Any limb value below
`2^384` is mapped to `[0, p)` by 9 subtractions
(since `2^384 / p < 10`), whatever output bound
the multiplication kernel has; the subtractions are no-ops on an
already canonical representative, so every recomputation of the same
leaf yields bit-identical encodings regardless of kernel laziness.

Frobenius action in this tower, derived: `p = 3 mod 4` on this curve,
so for `a + bu in F_{p^2}`, `(a + bu)^p = a - bu` (conjugation).
Write `xi = (1 + u)` (so `v^3 = xi`), `gamma = xi^{(p-1)/3} in F_{p^2}`
and `delta = v^{(p-1)/2} in F_{p^6}`; `delta` has a single nonzero
`F_{p^2}` coefficient (its constant coefficient), as verified in
`experiment.py` at full-size parameters. Then `v^p = v * gamma` and
`w^p = w * delta`, so for `c = (c_0, c_1, c_2) in F_{p^6}`,
`c^p = (conj(c_0), conj(c_1) * gamma, conj(c_2) * gamma^2)`, and for
`a + bw in F_{p^12}`, `(a + bw)^p = a^p + (b^p * delta) w`. One
Frobenius step therefore costs: 6 `F_{p^2}` conjugations (sign flips),
4 `F_{p^2}` constant multiplications in the two `F_{p^6}` halves
(by `gamma` and `gamma^2`), and 3 `F_{p^2}` constant multiplications
for the sparse `delta` multiply: 7 `F_{p^2}` constant multiplications
in total. Pricing every constant multiplication at the full generic
rate -- 3 base-field multiplications per `F_{p^2}` multiplication
(Karatsuba), 383 instructions per base-field multiplication --
plus 200 instructions for conjugations, sign-flip canonicalisation
(negation modulo `p`), loads/stores and pointer handling gives
`7 * 3 * 383 + 200 = 8243` instructions per Frobenius
step, charged as a generous allowance (the actual constants are
sparse -- e.g. `gamma` has a single nonzero component on this curve and `delta` is sparse as above -- so a
real implementation is cheaper; no sparsity saving is claimed).
Eleven steps generate the remaining conjugates iteratively:
`11 * 8243 = 90673` instructions. All arithmetic
is Montgomery arithmetic with constants held in Montgomery form, so
conjugates stay in the canonical Montgomery encoding above.
Lexicographic comparison of the 12 encodings: 11 comparisons against
the running minimum, each at most 12 coefficients x 6 limbs
x 4 instructions per limb (load, compare, branch, select/housekeeping)
= 3168 instructions, charged at the full-width worst case
for every comparison.

**Leaf key hash: TurboSHAKE256 (RFC 9861).** The canonical
representative is hashed with TurboSHAKE256, domain byte
`D = 0x1F` (RFC 9861 default, delimited suffix `1111`, pad10*1).
Input encoding: the 12 canonical coefficients in basis order, each
as 48 bytes little-endian of its canonical Montgomery limbs, 576
bytes total, fixed length, no length prefix. Output: 320 bits
(40 bytes) squeezed; bits 0-130 are the slot index, bits 131-194
the fingerprint, bits 195-256 the extended key (step 5).
TurboSHAKE256 is Keccak[r=1088, c=512] -- the same sponge, rate
(136 bytes), capacity (512 bits) and suffix as the SHAKE256 of v7 --
with the permutation reduced to Keccak-p[1600,12], the last 12 of
the 24 Keccak-f[1600] rounds (round constants RC[12..23]).
Absorption of 576 bytes plus the domain/padding bytes needs
5 rate blocks (5 x 136 = 680 bytes of padded input), hence
5 Keccak-p[1600,12] permutations; the 40-byte squeeze is read from
the state after the final permutation and needs no further
permutation. The machine model is scalar AArch64 with **no SIMD
and no SHA3-extension instructions**, so Keccak is priced as plain
scalar software on 25 64-bit lanes, by the identical itemisation
as v7 with only the round count changed. Per permutation
**4352 instructions** is charged, itemised as 12 rounds at the
same 320-instruction allowance per round as v7 (theta: 20 lane
XORs for column parities, 15 rotate/XOR for the D values, 25 XORs
to apply; rho/pi: 24 rotations and lane moves; chi: 25 x (NOT,
AND, XOR) = 75; iota: 1 XOR; subtotal about 160 scalar lane
operations, with the other 160 per round covering loads/stores,
register moves, spills and loop control in an unoptimised scalar
implementation), plus the same 512 for state load/store and
round-constant handling: `12 x 320 + 512 = 4352` (v7:
`24 x 320 + 512 = 8192`; the 512 term does not halve).
Absorb/squeeze handling is charged separately and unchanged: 512
instructions for loading the 576 input bytes as 72 64-bit words,
XORing each rate block into the state, applying the domain byte
and pad10*1 bits, and storing the 40-byte output, including
address advancement and loop control. TurboSHAKE256 total
`5 x 4352 + 512 = 22272` instructions (v7 SHAKE256:
`5 x 8192 + 512 = 41472`). The step/midpoint coefficient PRF in
step 2 is **not** TurboSHAKE: it remains SHAKE256 (FIPS 202,
24 rounds) at the v7 scalar pricing, per block (not per leaf),
absorbed by the preprocessing-line margin below; distinct
constructions, no output reuse.

Status, honestly: RFC 9861 (October 2025, CFRG/IRTF) is
**Informational -- not an Internet Standards Track specification
and not a FIPS/NIST standard**; it is a CFRG-consensus reference
built on FIPS 202 definitions, claiming SHAKE256's 256-bit
strength at capacity 512. Reduced-round caveat: assurance rests
on 12-round Keccak cryptanalysis (2023 TurboSHAKE note: best
collision attacks about 6 rounds, preimage about 4, distinguisher
about 9, as of that date, not a current cryptanalysis claim).
Capacity 512, not 256, is required at this query count: the
number of leaf-hash queries `q` is at most the opened-run
total-generated cap `L_cap <= 2^128.221` (step 4; expected
opened-run and cold counts are lower), so the generic sponge
inner-collision bound `q^2/2^(c+1)` is at most `2^-256.56` at
`c = 512`, while at `c = 256` (TurboSHAKE128, same permutation
price at these sizes) it is `2^-0.56`, order 1, and gives no
useful bound. TurboSHAKE128 is therefore not used.

The distribution heuristic is restated for the new hash:
**TurboSHAKE256 (D = 0x1F) output is modelled as uniform
independent 320-bit strings for distinct canonical
representatives**, replacing the v7 SHAKE256 heuristic; no other
heuristic changes. Distinct orbits have distinct representatives
exactly (above), so no algebraic fiber or trace-distribution
assumption remains; index, fingerprint and extended-key bits are
TurboSHAKE256 output. `experiment.py` implements TurboSHAKE256,
verifies it against RFC 9861 test vectors, and verifies at
full-size parameters for this curve: the Frobenius formula above
equals `z^p` computed by exponentiation on random GT elements,
the conjugates agree with `z^{p^k}` exponentiation on sampled
channels (k = 2..11 on one orbit; k = 1 is the `z^p` check on
every orbit and the k = 6 inversion channel is checked by
multiplication on every orbit), the canonical minimum and its
TurboSHAKE256 hash are invariant across the orbit, distinct
random orbits have distinct canonical representatives, and lazy
coefficient representatives canonicalise identically; it also
measures probe-displacement and shard-balance statistics of
TurboSHAKE256 keys (full 576-byte representative-like inputs) in
an actual linear-probing table.

## Algorithm

1. **Gate.** Fresh 128-bit random value; open with probability
   `p_gate = 0.3902` exactly, else abort before preprocessing.
2. **Run seed and deterministic coefficients.** On opening, draw a
   256-bit run seed. Step coefficients `(a_j, b_j)`, `j = 1..m`,
   `m = 2^20`, and midpoint coefficients `(a0, b0)` for block-attempt
   counter `c = 0, 1, 2, ...` are derived from SHAKE256 (the
   step-2 coefficient PRF, unchanged from v7; only the leaf key
   hash is TurboSHAKE256, above) with a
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
   Montgomery-form negation with margin:
   96 instructions per conjugation (negation plus load/store/pointer margin), one per `j` per block,
   amortised 48 instructions per leaf, itemised in the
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
   per node. Slot index is bits 0-130 of the TurboSHAKE256 output `H`: the top 73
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
   instruction count charged per leaf.    Routing mechanism (concrete; charged 1060 instructions per leaf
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
   copy `LD64B`/`ST64B` 2, queue head load + tail store +
   ring mask 3, next-hop computation (address xor, lowest set
   bit, link select, queue-base formation) 4, credit accounting
   amortised 1, batch/pointer housekeeping 2 (subtotal 12 per
   hop, every load/store/branch counted separately, at most
   73 hops = 876); destination dequeue 8, slot-index extraction 6,
   slot address formation 6, final credit return amortised 4,
   handoff to probe/insert 8 (subtotal 32); early-stop
   coordination allowance 40 (below); margin 64. Total
   48 + 876 + 32 + 40 + 64 = 1060. This is an implementation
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
   1060-instruction routing charge, queues cannot grow, and the
   stop flood is a fixed `2^80`-instruction bound.
   Two slots move in one 64-byte scalar load/store (`LD64B`/`ST64B`,
   FEAT_LS64) at the home node. Linear probing within the node,
   capped at 4096 probes per leaf; exceeding the cap aborts the opened
   run (success loss negligible under the hashed-index heuristic at
   load factor 0.032 at the typical stopping point and
   0.146 at cap). Probe/insert is charged at 16 instructions per probe, itemised
   as a scalar sequence with no fused steps (slot layout: word 0
   fingerprint, words 1-2 identifier low 128 bits, word 3
   identifier top 2 bits in bits 0-1 and extended key in bits
   2-63): (1) `ldp` load of slot words 0-1; (2) `ldp` load of
   slot words 2-3; (3) fingerprint `cmp`; (4) extended-key
   extraction `lsr` of word 3 by 2; (5) extended-key `cmp`;
   (6) occupancy `orr` of words 0-1; (7) occupancy `orr` with
   word 2; (8) occupancy `orr` with word 3 (three `orr` for four
   words; one is not enough); (9) empty-slot branch on the
   occupancy result; (10) fingerprint/extended-key match branch;
   (11) probe-pointer advance `add` by one 32-byte slot;
   (12) wrap `and` masking the pointer into the shard (the shard
   slot count is a power of two, so masking is exact; the mask
   step is charged on every probe, wrapping or not);
   (13) probe-cap counter decrement `subs`; (14) loop branch on
   the counter; (15-16) margin for flag/pointer housekeeping.
   Total 16, with every decrement, branch, extraction and
   occupancy word counted separately. Expected
   probes per insert, integrated over the stopping load
   distribution (load 0.032 typical, 0.146 at cap), are at most
   about 1.33 under the hashed-index heuristic, so the expected
   probe sequence costs at most about 21.3 instructions, charged
   22 in the ledger; with the
   4-instruction slot write/record formation already charged in
   the key-extraction line, expected probing/insertion is about
   26 instructions per leaf in total. The ledger probe line
   carries the 22-instruction probe-sequence part. Table zeroing is charged at 2.25 instructions per 64-byte chunk: one `ST64B` store (1), one address-advance add (1; `ST64B` has no post-indexed update), loop control amortised over a 16-chunk unrolled traversal (2/16 = 0.125), and 0.125 margin, summed over nodes: `2.25 * 2^130 = 2^131.17` instructions, charged in preprocessing.

   Fingerprint matches are common and are filtered in-slot before any
   regeneration: index plus fingerprint is 195 hash bits, so among
   expected opened-run leaves the expected number of leaf pairs
   sharing them is about `2^56.0` (about `2^60.4` at cap).
   Regenerating on every such match would be wasteful and capping
   regenerations at that level would destroy success, so the extended
   key in the identifier field is compared first: a fingerprint match with a differing extended key is not a collision candidate — linear probing simply continues past that slot and the new leaf is inserted normally at the first empty slot in its probe sequence, with no regeneration and no abort. Only pairs agreeing
   on all 257 stored hash bits trigger regeneration, at which point the
   full canonical representatives are compared: equal representatives
   mean the same Frobenius orbit (a true collision, step 6); differing
   representatives mean a TurboSHAKE256 hash collision, detected and never
   silently accepted, and the new leaf is inserted and the search
   continues. Expected about 0.016 such regeneration events per opened run
   (stored-key pairs among expected opened-run leaves). Regeneration of an earlier
   leaf costs PRF midpoint coefficients, a midpoint exponentiation
   (about 446 `F_{p^12}` multiplications, see ledger), one leaf
   multiplication, its 12 conjugates and canonical representative; expected total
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
   the negligible-loss accounting below. False collisions are only TurboSHAKE256 hash collisions: distinct orbits have distinct canonical representatives exactly, so a stored-key match with differing representatives (expected about 0.016 regeneration events per opened run, step 5) is detected by regeneration and full representative comparison, then inserted and continued; cost negligible, success loss absorbed in the gate margin. Fingerprint-level matches without the extended key are filtered in-slot as described in step 5.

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
| Key extraction (coefficient canonicalisation 23328 + 11 Frobenius conjugate steps 90673 + lexicographic comparisons 3168 + TurboSHAKE256 22272 (5 Keccak-p[1600,12] permutations at 4352 + 512 absorb/squeeze, itemised above) + inverse-leaf conjugation amortised 48 + handling/loop/record formation 25) | 139514 |
| Hypercube routing to home node (worst-case hops, itemised step 5) | 1060 |
| Table probe sequence at home node, expected (16/probe itemised step 5, ~1.33 probes; insert/record formation in key line; ~26 total) | 22 |
| Preprocessing and midpoint search amortised | 48 |
| **Total per leaf** | **163640** |

Preprocessing and midpoint-search amortisation, itemised: table zeroing `2.25 * 2^130 = 2^131.17` instructions (store + address advance + amortised loop control per 64-byte chunk, itemised in step 5) over expected opened-run leaves `2^126.025` is 35.4 instructions per leaf. Midpoint exponentiation `R = g^{a0} z^{b0}` is search work, not preprocessing: by simultaneous square-and-multiply it costs about 446 `F_{p^12}` multiplications per block (255 squarings, about 191 multiplications on average), i.e. about 4.9 instructions per leaf over a `2^21`-leaf block. Step-set construction is `2^20` exponentiations of the same form, about `2^43.3` instructions absolute; PRF evaluation at the v7 scalar SHAKE256 pricing (8192/permutation; the step-2 PRF is unchanged SHAKE256, not TurboSHAKE) is at most about `2^14` instructions per block (two short-input SHAKE256 evaluations, one permutation each plus handling) plus `2^20` step derivations at the same per-evaluation bound, about `2^34` instructions absolute, negligible against preprocessing and under 0.01 instructions per expected leaf; the reduction pairing and output scalar multiplication are below `2^35` instructions generously bounded; gate and expected regeneration (step 5) are negligible. Queue-buffer zeroing (under `2^94.2` bytes aggregate) adds under `2^92` instructions, negligible here. These sum to under 41 instructions per expected leaf; the 48-instruction line carries the remainder as margin. In absolute terms opened-run preprocessing proper (excluding midpoint exponentiation, classified as search work above) is at most `2^117.00` units: zeroing `2.25 * 2^130 / 20000 = 2^116.88` units dominates, and step-set construction, step-set broadcast to generator nodes, PRF evaluation, and the reduction pairing/output scalar multiplication are each negligible against it. It is included in the total.

The BLS12-381 dense `F_{p^12}` multiplication is priced at the track cost model's reference count: `tracks/docs/COST_MODEL.md` measures blst dense Fp12 multiplication at 22,996 instructions, rounded to `C = 20000`, in the same tower representation used here, with reduction and internal additions/memory included. That reference count is the pricing basis for the ledger. A tower cross-check from the 383-instruction base-field reference multiply (Karatsuba composition, reproduced by `tower_count.py`) gives about 24,702; at that price the per-leaf total is 165346 and the recomputed score is 127.714, still below the claimed 127.85, so the claim covers both the reference count and the tower cross-check. Sensitivity: multiplication at 18,000 gives score about 127.655; at 26,000, about 127.726. Claim margin is 0.151 bits over the recomputed 127.699. TurboSHAKE256 pricing is the v7 scalar itemisation with the round term halved (4352/permutation = 12 x 320 + 512, absorb/squeeze 512 unchanged; 22272/leaf over 5 permutations); doubling the TurboSHAKE256 leaf hash adds `log2((163640 + 22272)/163640) = 0.184` bits (score 127.883), which the claim does **not** cover -- disclosed, as in v7 where key extraction dominated. Every use of the priced hash primitive is included in that sensitivity: TurboSHAKE256 is used only for the leaf key hash (regeneration compares full canonical representatives and needs no rehash; even rehashing at the `2^20` regeneration cap would add under `2^35` instructions absolute, negligible), and the step-2 coefficient PRF remains SHAKE256, charged in preprocessing at about `2^34` instructions absolute, so doubling it moves nothing at this precision. Key extraction still dominates the non-multiplication cost; it is charged at generous full-generic rates (above), so a sparsity-exploiting implementation would score better than claimed, not worse.

Expected total work:

```
E[work] = 2^124.667 leaves * 163640 instructions / 20000
        = 2^127.699 units
        <= 2^127.85 units   (claimed)
```

Worst-case opened-run work uses the explicit caps, not expectations:
total generated leaves including redraw waste at most
`L_cap <= 2^128.221` (step 4), each charged at per-leaf cost
with probing at its
4096-probe cap (4096 x 16 = 65,536 extra instructions at the itemised 16-instruction probe sequence; the expected-probing part of the per-leaf ledger is double-counted, conservatively), plus
the `2^20` regeneration cap (below `2^44` instructions) and
preprocessing, the bounded queue/coordination work of step 5 (routing already charged at worst-case hops per leaf; stop flood under `2^80` instructions; in-flight descriptors under `2^94.2`), under `2^131.85` units (raw bound 2^131.739 at the new per-leaf
total). The claimed score is expected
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
2. **Canonical-representative key and TurboSHAKE256 heuristic.** Index, fingerprint and extended-key bits are TurboSHAKE256 (RFC 9861, D = 0x1F, Keccak-p[1600,12], rate 136, capacity 512) output over the full canonical orbit representative (lexicographic minimum over the 12 Frobenius conjugates). Distinct orbits have distinct representatives exactly, so the only heuristic is: TurboSHAKE256 output uniform independent for distinct representatives, replacing the v7 SHAKE256 heuristic with no other change. RFC 9861 is Informational (CFRG/IRTF), not a FIPS/NIST or Internet Standards Track standard, and the 12-round permutation carries the reduced-round caveat stated above; capacity 512 (not TurboSHAKE128's 256) is what keeps the generic sponge bound negligible at up to `2^128.221` queries. No trace-fiber, raw-coefficient distribution, or nonstandard-mixer assumption remains. Probe-displacement and regeneration losses are negligible under the hashed-index heuristic at the stated load factors; the experiment verifies TurboSHAKE256 against RFC 9861 test vectors, verifies the Frobenius formula, canonical-representative invariance and orbit distinctness at full-size parameters, and measures TurboSHAKE256-key probe statistics in an actual linear-probing table at moderate scale. Conjugate generation is charged at generous full-generic constant-multiplication rates; exploiting constant sparsity would only improve the score.
3. **Expected-work scoring**, worst case stated above with explicit
   probe caps and the total-generated-leaf cap including redraw waste.
4. **`F_{p^12}` multiplication budget** as derived in
   `tower_count.py`, with sensitivity above. Kernel engineering cannot
   move this score by more than about 0.4 bits; leaf count dominates.
5. **Machine model.** Scalar AArch64, FEAT_LS64 slot/descriptor
   moves, `2^73` nodes in a 73-dimensional hypercube with
   dimension-order store-and-forward routing, credit-based flow
   control, fixed bounded queues counted in peak memory, and
   routing charged at 1060 instructions/leaf at worst-case hop
   count (step 5, itemised). No SIMD, no custom hardware, no
   uncharged advice. What is not modelled: link bandwidth as a
   time (not instruction) constraint, node failures, and any
   instruction cost of the physical fabric beyond the per-hop
   descriptor handling itemised in step 5. Queue contention
   cannot create unbounded storage or work: queues are fixed
   rings, senders stall on credits, and every descriptor's hop
   count and per-hop work are bounded above.
6. **Relation to the leaderboard.** This v8 claim (127.85) improves the accepted v7 generic baseline (128.00) on this track by the TurboSHAKE256 hash saving alone. It does not claim STNFS competitiveness: at v7 submission time the published awaiting-review best via STNFS was far below (better than) this generic claim, and nothing here reproduces STNFS; this is a self-contained generic baseline whose nonstandard ingredients are explicit 12-fold Frobenius canonicalisation, the clustering analysis above, and now the RFC 9861 TurboSHAKE256 leaf hash. Live frontier figures should be rechecked before any submission.

## Verification

`experiment.py` (standard library only, deterministic; roughly
7 seconds in isolated runs on the build VM, measured -- runner
CPU speed may differ) checks
TurboSHAKE256 against RFC 9861 test vectors (including the
576-byte production input length: deterministic, domain-separated,
and distinct from SHAKE256 output); on a toy `F_{p^12}` tower
(`p = 211`, GT order 229) that conjugation
is inversion and a canonical-representative collision recovers the
secret; verifies at full-size parameters for this curve that the
Frobenius formula in the proof equals `z^p` by exponentiation on
random GT elements, that the conjugates agree with `z^{p^k}`
exponentiation on sampled channels (k = 2..11 on one orbit,
k = 6 inversion by multiplication on every orbit; k = 1 is the
`z^p` check itself), that the canonical minimum and its
TurboSHAKE256 hash are invariant across the
orbit, that distinct random orbits have distinct canonical
representatives, and that lazy coefficient representatives
canonicalise identically; measures dangerous-set sizes per Frobenius
channel; simulates the abstract block structure against the `11/12`
model; inserts TurboSHAKE256 keys of structured representative-like
576-byte inputs into an actual linear-probing table at load factor 0.25
(2048 inserts into 8192 slots, 64 shards; reduced from v7's
65536 inserts for pure-Python TurboSHAKE256 runtime -- restoring
4096 inserts measured about 8.6 seconds isolated on the build
VM, above the 8-second target used here, while 2048 inserts
keeps the whole experiment at roughly 7 seconds isolated,
measured; the input length and load factor are unchanged) and
measures mean/max probe displacement and shard balance against the
uniform-hash model; and recomputes the ledger arithmetic
(hash `5 x 4352 + 512 = 22272`, key extraction 139514, per-leaf
163640) and the score (`127.699 < 127.85`, margin 0.151).
`tower_count.py` reproduces the multiplication budget derivation.
Neither validates production heuristics or assembly counts; the
full-size checks validate the canonical-key construction and
Frobenius derivation at production parameters, and the hashed-table
measurement supports the probe-loss accounting at moderate scale
under the TurboSHAKE256 heuristic stated above.
