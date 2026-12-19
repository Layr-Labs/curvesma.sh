# bn254-pairing-inversion: gated early-stop GT birthday search with orbit-canonical Frobenius folding (v10)

## Claim

For uniform `z` in BN254 GT, the classical algorithm below succeeds with probability
at least `0.39019` over the uniform challenge and fresh algorithm coins,
with **expected** total work at most `2^126.75` target-group-operation
equivalents (`C = 20000` scalar AArch64 instruction equivalents),
including the 39.02% run gate, preprocessing, collision-table zeroing,
routing, failed/aborted runs, verification and output. Peak memory is
at most `2^136.01` bytes. Preprocessing inside an opened run is at most
`2^117.00` units and is included in the expected total. Nonuniform
advice is 0 bytes. Worst-case work in an opened run is at most
`2^131.00` units under the explicit probe caps and total-generated-leaf cap including redraw waste below.
Heuristics and their limitations are disclosed below. This is an
analytic claim, not a practical execution, and it is not competitive
with the STNFS frontier on this track (see Limitations).

This is a v10 revision of the accepted v9 package on this track (claim 126.90). The ONLY change is the leaf key hash: SHAKE256 (FIPS 202, 24 rounds) is replaced by TurboSHAKE256 (RFC 9861, Keccak-p[1600,12], rate 136 bytes, capacity 512 bits, domain byte `D = 0x1F`), priced by the accepted v9 scalar itemisation with the round term halved, exactly as in the v18-ec packages: 4352 instructions per permutation (`12 x 320 + 512`; v9 `24 x 320 + 512 = 8192`), 3 permutations for the unchanged 384-byte canonical-representative input, absorb/squeeze 384 unchanged, leaf hash `3 x 4352 + 384 = 13440` (v9 24960, saving 11520 per leaf). Per-leaf total 133667 -> 122147; recomputed expected score 126.777 -> 126.647; claimed 126.75 (margin 0.103 bits). The heuristic is restated for TurboSHAKE256 with its Informational status and reduced-round caveat disclosed below, and `experiment.py` implements TurboSHAKE256, verifies the RFC 9861 test vectors, and reruns the hash-invariance and hashed-table checks with it. The step-2 coefficient PRF remains SHAKE256, charged in preprocessing. Everything else is unchanged from accepted v9: the orbit-canonical representative, 11/12 clustering, supplied `fp_mont.c`/`fp_mont_aarch64.s` with base field priced at 300 and sensitivity over all 285 uses per leaf, the consistent packed collision-table record (129-bit identifier plus 63-bit extended key, word 3 shift-by-one extraction), hypercube routing, 16/probe probing, 2.25/chunk zeroing, worst case 131.00, memory 136.01, preprocessing 117.00 and cold success are kept verbatim; the worst-case, memory and preprocessing bounds still hold as written since the only priced change is cheaper.

## Reduction to a GT discrete logarithm

Fix standard generators `P0`, `Q0`, `g = e(P0, Q0)`. Solve
`z = g^x`, output `P = [x]P0`, `Q = Q0`. Pairing/scalar multiplication
charged in preprocessing; epsilon over GT DLP below `10^-30` bits. No
cheaper route is claimed: choosing `P` with known scalar forces
exactly this discrete logarithm.

GT is the prime-order subgroup of `F_{p^12}^*` of order `r`,
`log2(r) = 253.596691`. Frobenius `z -> z^p` acts on GT as exponentiation
by `p mod r`, of order 12 (`p^6 = -1 mod r`, `p^12 = 1 mod r`), giving
12-element orbits `{z^{p^k}}`. Orbit count `N = (r - 1)/12`, `sqrt(N) = 2^125.005864`. The 12-fold folding is by explicit canonicalisation over the 12 Frobenius conjugates (below), charged in full in the ledger; this is deliberately more expensive than the rejected trace-invariant key, in exchange for removing its unsupported fiber/distribution heuristics. Negation-only canonicalisation (conjugation is inversion on cyclotomic elements) would fold only 2-fold and score about 1.73 bits worse in leaf count before key-extraction costs.

Tower basis and representation: `F_{p^2} = F_p[u]/(u^2 + 1)`, `F_{p^6} = F_{p^2}[v]/(v^3 - (9 + u))`, `F_{p^12} = F_{p^6}[w]/(w^2 - v)`, basis ordered `{u^i v^j w^k}` (coefficient index `i + 2j + 6k`). Base-field coefficients are held in Montgomery form inside the multiplication kernel.

**Canonical orbit representative (design change, kept in v10).** The collision
key is no longer derived from the trace invariant `coeff0`. For a
leaf element `z`, form its 12 Frobenius conjugates
`z, z^p, ..., z^{p^11}` and take the lexicographic minimum of their
canonical encodings, where the encoding of an element is its 12
coefficients in basis order, each coefficient represented by its
canonical Montgomery-form limbs in `[0, p)` (4 little-endian
64-bit limbs). This representative is a function of the Frobenius
orbit alone: starting from any conjugate `z^{p^k}` produces the same
set of 12 conjugates and hence the same minimum. Distinct orbits
have disjoint conjugate sets, so distinct orbits have distinct
canonical representatives exactly -- there is no trace fiber and no
fiber-collision term anywhere in the accounting. The only false
collisions possible are hash collisions of the TurboSHAKE256 leaf hash below,
detected by regeneration and full canonical-representative
comparison (step 5).

Canonicalisation of coefficients: **all 12 conjugates** are
canonicalised before comparison, exactly as `experiment.py` does
(`canonical_rep` encodes every conjugate). Each conjugate has 12
coefficients, each mapped to its canonical Montgomery representative
in `[0, p)` by 5 conditional subtractions of `p` (each
charged 14 instructions, 70
per coefficient, 840 per conjugate), for
`12 x 840 = 10080` instructions total in the
key-extraction line. No conjugate is assumed already canonical. Any limb value below
`2^256` is mapped to `[0, p)` by 5 subtractions
(since `2^256 / p < 6`), whatever output bound
the multiplication kernel has; the subtractions are no-ops on an
already canonical representative, so every recomputation of the same
leaf yields bit-identical encodings regardless of kernel laziness.

Frobenius action in this tower, derived: `p = 3 mod 4` on this curve,
so for `a + bu in F_{p^2}`, `(a + bu)^p = a - bu` (conjugation).
Write `xi = (9 + u)` (so `v^3 = xi`), `gamma = xi^{(p-1)/3} in F_{p^2}`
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
rate -- one `F_{p^2}` multiplication at `3*300 + 60 = 960`
instructions (Karatsuba: 3 base-field multiplications at the
ledgered 300 instructions each, derived below from the supplied
`fp_mont.c`/`fp_mont_aarch64.s`, plus the same 60-instruction
`F_{p^2}` addition/reduction overhead used in the dense tower;
the overhead is not dropped here) --
plus 200 instructions for conjugations, sign-flip canonicalisation
(negation modulo `p`), loads/stores and pointer handling gives
`7 * 960 + 200 = 6920` instructions per Frobenius
step, charged as a generous allowance (the actual constants are
sparse -- e.g. `gamma` is a fixed public constant and `delta` is sparse as above -- so a
real implementation is cheaper; no sparsity saving is claimed).
Eleven steps generate the remaining conjugates iteratively:
`11 * 6920 = 76120` instructions. All arithmetic
is Montgomery arithmetic with constants held in Montgomery form, so
conjugates stay in the canonical Montgomery encoding above.
Lexicographic comparison of the 12 encodings: 11 comparisons against
the running minimum, each at most 12 coefficients x 4 limbs
x 4 instructions per limb (load, compare, branch, select/housekeeping)
= 2112 instructions, charged at the full-width worst case
for every comparison.

**Leaf key hash: TurboSHAKE256 (RFC 9861).** The canonical
representative is hashed with TurboSHAKE256, domain byte
`D = 0x1F` (RFC 9861 default, suffix `1111`, pad10*1).
Input encoding unchanged from v9: the 12 canonical coefficients
in basis order, each as 32 bytes little-endian of its
canonical Montgomery limbs, 384 bytes total, fixed length, no
length prefix. Output unchanged: 320 bits (40 bytes) squeezed;
bits 0-130 are the slot index, bits 131-194 the fingerprint,
bits 195-257 the extended key (step 5). Keccak-p[1600,12]
(last 12 of the 24 Keccak-f[1600] rounds, RC[12..23]), rate
1088 bits (136 bytes), capacity 512 bits: the accepted v9
SHAKE256 sponge with the round count halved, nothing else
changed. Absorption of 384 bytes plus the `D` byte and padding
needs 3 rate blocks (3 x 136 = 408 bytes of padded input),
hence exactly 3 Keccak-p[1600,12] permutations; the 40-byte
squeeze is read from the state after the final permutation and
needs no further permutation. The machine model is scalar
AArch64 with **no SIMD and no SHA3-extension instructions**, so
Keccak is priced as plain scalar software on 25 64-bit lanes,
by the accepted v9 itemisation with the round term halved
(exactly as in the v18-ec packages): per permutation
**4352 instructions** = 12 rounds at the same 320-instruction
allowance per round (theta: 20 lane XORs for column parities,
15 rotate/XOR for the D values, 25 XORs to apply; rho/pi: 24
rotations and lane moves; chi: 25 x (NOT, AND, XOR) = 75; iota:
1 XOR; subtotal about 160 scalar lane operations, with the
other 160 per round covering loads/stores, register moves,
spills and loop control in an unoptimised scalar
implementation), plus the same 512 for state load/store and
round-constant handling: `12 x 320 + 512 = 4352` (v9 SHAKE256:
`24 x 320 + 512 = 8192`; the 512 term does not halve).
Absorb/squeeze handling is unchanged: 384 instructions for
loading the 384 input bytes as 48 64-bit words, XORing each
rate block into the state, applying the `D` byte at offset 384
and the pad10*1 bits, and storing the 40-byte output, including
address advancement and loop control. TurboSHAKE256 total
`3 x 4352 + 384 = 13440` instructions (v9: `3 x 8192 + 384 =
24960`; saving 11520 per leaf). The step-2 coefficient PRF is
**not** TurboSHAKE: it remains SHAKE256 (FIPS 202, 24 rounds),
domain bytes `0x01`/`0x02` (step 2), priced in preprocessing
at the v9 scalar SHAKE256 pricing (8192/permutation plus
handling, per block, not per leaf) and absorbed by the
preprocessing-line margin below; distinct constructions, no
output reuse.
Status, honestly: RFC 9861 (Oct 2025, CFRG/IRTF) is
**Informational -- not Internet Standards Track, not
FIPS/NIST**; a CFRG-consensus reference on FIPS 202
definitions, claiming SHAKE256's 256-bit strength at capacity
512. Reduced-round caveat: assurance rests on 12-round
cryptanalysis (2023 TurboSHAKE note: best collision ~6 rounds,
preimage ~4, distinguisher ~9, as of that date, not a current
claim). Capacity 512, not 256: the query count `q` is at most
the opened-run total-generated cap `L_cap <= 2^127.591`
(step 4; expected opened-run and cold counts are lower), so
the generic bound `q^2/2^(c+1)` is at most `2^-257.82` at
`c = 512`, while at `c = 256` it is order 1 or larger and
gives no useful bound.

The distribution heuristic is restated for the new leaf hash:
**TurboSHAKE256 (D = 0x1F) output is modelled as uniform
independent 320-bit strings for distinct canonical
representatives**, replacing the v9 SHAKE256 heuristic; no
other heuristic changes. Distinct orbits
have distinct representatives exactly (above), so no algebraic
fiber or trace-distribution assumption remains; index, fingerprint
and extended-key bits are TurboSHAKE256 output. `experiment.py`
verifies at full-size parameters for this curve: the Frobenius
formula above equals `z^p` computed by exponentiation on random GT
elements, the 12 conjugates are `z^{p^k}`, the canonical minimum
and its TurboSHAKE256 hash are invariant across the orbit, distinct
random orbits have distinct canonical representatives, and lazy
coefficient representatives canonicalise identically; it also
measures probe-displacement and shard-balance statistics of
TurboSHAKE256 keys in an actual linear-probing table, and
verifies TurboSHAKE256 against the RFC 9861 test vectors.

## Algorithm

1. **Gate.** Fresh 128-bit random value; open with probability
   `p_gate = 0.3902` exactly, else abort before preprocessing.
2. **Run seed and deterministic coefficients.** On opening, draw a
   256-bit run seed. Step coefficients `(a_j, b_j)`, `j = 1..m`,
   `m = 2^20`, and midpoint coefficients `(a0, b0)` for block-attempt
   counter `c = 0, 1, 2, ...` are derived from SHAKE256 (the
   step-2 PRF; the leaf hash is TurboSHAKE256, above) with a
   fixed-width encoding: 32-byte seed, 1-byte domain separator
   (`0x01` for steps, `0x02` for midpoints), then the index as a
   fixed-width little-endian unsigned integer -- step index `j` as
   uint32 (21 bits used, `j <= 2^20`) for steps, block-attempt
   counter `c` as uint128 for midpoints (values below
   `2^107` on this track, step 5, so the high bytes are zero).
   Two 64-byte outputs are reduced mod `r` to give the coefficient
   pair. Redraws (step 4) consume successive values of `c`, so there
   is no separate redraw index in the PRF input or the leaf
   identifier: `c` alone identifies the exact attempt, accepted or
   discarded, and regeneration from an identifier is exact. PRF cost is at most about `2^14` instructions per block at the
   scalar SHAKE256 pricing (8192/permutation plus handling;
   the step-2 PRF is unchanged from v9), charged in the ledger
   below. This
   makes every leaf regenerable from its identifier (step 5) with no
   stored coefficient table.
3. **Fixed random step set.** `T_j = g^{a_j} z^{b_j}` with inverses
   by conjugation, stored as representations. Fixed across blocks, not
   an arithmetic progression in exponent space.
   Generator nodes: `2^73` generator nodes, co-located with the
   `2^73` home nodes of step 5; blocks are assigned to generator
   nodes round-robin by block counter. Each generator node holds
   a full replica of the step set (`2^20` elements x 384 bytes
   = `2^28.58` bytes per node, inside the non-table half of its
   64-bit local space; inverses are obtained by conjugation, not
   stored). Step-set construction (below) is performed once and
   the representations are broadcast to all generator nodes:
   total broadcast volume `2^73 x 2^28.58 = 2^101.58` bytes,
   charged at 1 instruction-equivalent per 8 bytes
   (`2^98.58` instructions), covered by the preprocessing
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
   64 instructions per conjugation (negation plus load/store/pointer margin), one per `j` per block,
   amortised 32 instructions per leaf, itemised in the
   key-extraction/handling ledger line). Identity midpoint or any
   identity leaf discards the whole attempt (a redraw): the next
   attempt uses the next counter value `c + 1`, at most 8 discarded
   attempts in a row before an accepted attempt, exceeding which
   aborts the opened run.

   The cap is on **total generated leaves including redraw waste**,
   not on accepted leaves. Attempt counters are restricted to
   `c < A_max = floor(6 sqrt(N) / K)`, about `2^106.591` attempts
   on this track, assigned round-robin to generator nodes; no node
   starts an attempt with `c >= A_max`, so no global counter
   communication is needed and in-flight attempts are already
   counted by their counter values. Total generated leaves,
   accepted plus discarded, are therefore at most
   `L_cap = K * A_max <= 6 sqrt(N)`, about `2^127.591`; the run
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
   (107 bits: under the total-generated cap of step 4,
   redraw attempts included, `c < A_max`, about `2^106.591`
   attempts, so `c` fits in 107 bits with the redraw
   consumption already counted, no extra factor), the within-block
   offset (22 bits for
   `2m + 1 = 2097153` leaves), and, in the 63 spare bits, an
   extended key: `H` bits 195-257 (63 bits). Identifier plus
   extended key is 129 + 63 = 192 bits, exactly the field
   width. The packing is exact: the identifier is
   `(c << 22) | offset` (counter in bits 22-128, offset in
   bits 0-21; regeneration decodes `offset` as the low 22
   bits and `c` as the identifier shifted right by 22), and
   the 192-bit identifier field is
   `identifier | (extended_key << 129)`. In the 32-byte
   slot, word 0 is the fingerprint, words 1-2 are the
   identifier's low 128 bits, word 3 bit 0 is identifier
   bit 128 -- the one identifier bit remaining after the
   low 128 -- and word 3 bits 1-63 are the full 63-bit
   extended key. Record formation shifts the extended key
   left by one into word 3 (the shift/or are part of the
   record-formation charge in the key-extraction line);
   the probe sequence below extracts it by shifting word 3
   right by one and compares all 63 bits, untruncated,
   against the incoming extended key (`H` bits 195-257).
   No truncation of either comparison operand occurs
   anywhere. The full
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
   64-bit fingerprint, 63-bit extended key, 129-bit leaf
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
   load factor 0.021 at the typical stopping point and
   0.094 at cap). Probe/insert is charged at 16 instructions per probe, itemised
   as a scalar sequence with no fused steps (slot layout: word 0
   fingerprint, words 1-2 identifier low 128 bits, word 3
   bit 0 identifier bit 128 -- the one remaining identifier
   bit, since the identifier is 129 bits -- and extended key
   in bits 1-63, all 63 bits): (1) `ldp` load of slot words
   0-1; (2) `ldp` load of slot words 2-3; (3) fingerprint
   `cmp`; (4) extended-key extraction `lsr` of word 3 by 1
   (logical shift: the result is exactly the 63-bit extended
   key, top bit zero); (5) extended-key `cmp` against the
   incoming 63-bit extended key, untruncated;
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
   sharing them is about `2^54.8` (about `2^59.2` at cap).
   Regenerating on every such match would be wasteful and capping
   regenerations at that level would destroy success, so the extended
   key in the identifier field is compared first: a fingerprint match with a differing extended key is not a collision candidate — linear probing simply continues past that slot and the new leaf is inserted normally at the first empty slot in its probe sequence, with no regeneration and no abort. Only pairs agreeing
   on all 258 stored hash bits trigger regeneration, at which point the
   full canonical representatives are compared: equal representatives
   mean the same Frobenius orbit (a true collision, step 6); differing
   representatives mean a TurboSHAKE256 hash collision, detected and never
   silently accepted, and the new leaf is inserted and the search
   continues. Expected about 0.007 such regeneration events per opened run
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
   the negligible-loss accounting below. False collisions are only TurboSHAKE256 hash collisions: distinct orbits have distinct canonical representatives exactly, so a stored-key match with differing representatives (expected about 0.007 regeneration events per opened run, step 5) is detected by regeneration and full representative comparison, then inserted and continued; cost negligible, success loss absorbed in the gate margin. Fingerprint-level matches without the extended key are filtered in-slot as described in step 5.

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
`0.3902 * 1.30904 sqrt(N) = 0.51079 sqrt(N) = 2^124.037`.

## Cost ledger

Per leaf:

| Item | Instructions |
|---|---:|
| `F_{p^12}` multiplication (1/leaf) | 19180 |
| Key extraction (coefficient canonicalisation 10080 + 11 Frobenius conjugate steps 76120 + lexicographic comparisons 2112 + TurboSHAKE256 13440 + inverse-leaf conjugation amortised 32 + handling/loop/record formation 37) | 101821 |
| Hypercube routing to home node (worst-case hops, itemised step 5) | 1060 |
| Table probe sequence at home node, expected (16/probe itemised step 5, ~1.33 probes; insert/record formation in key line; ~26 total) | 22 |
| Preprocessing and midpoint search amortised | 64 |
| **Total per leaf** | **122147** |

Preprocessing and midpoint-search amortisation, itemised: table zeroing `2.25 * 2^130 = 2^131.17` instructions (store + address advance + amortised loop control per 64-byte chunk, itemised in step 5) over expected opened-run leaves `2^125.394` is 54.7 instructions per leaf. Midpoint exponentiation `R = g^{a0} z^{b0}` is search work, not preprocessing: by simultaneous square-and-multiply it costs about 446 `F_{p^12}` multiplications per block (254 squarings, about 192 multiplications on average), i.e. about 4.1 instructions per leaf over a `2^21`-leaf block at the ledgered `F_{p^12}` price. Step-set construction is `2^20` exponentiations of the same form, about `2^43.1` instructions absolute; PRF evaluation at the scalar SHAKE256 pricing (8192/permutation plus handling; step-2 PRF unchanged) is at most about `2^14` instructions per block (two short-input SHAKE256 evaluations, one permutation each plus handling) plus `2^20` step derivations at the same per-evaluation bound, about `2^34` instructions absolute, negligible against preprocessing and under 0.01 instructions per expected leaf; any reduction pairing and output scalar multiplication are below `2^35` instructions generously bounded; gate and expected regeneration (step 5) are negligible. Queue-buffer zeroing (under `2^94.2` bytes aggregate) adds under `2^92` instructions, negligible here. These sum to under 60 instructions per expected leaf; the 64-instruction line carries the remainder as margin. In absolute terms opened-run preprocessing proper (excluding midpoint exponentiation, classified as search work above) is at most `2^117.00` units: zeroing `2.25 * 2^130 / 20000 = 2^116.88` units dominates, and step-set construction, step-set broadcast to generator nodes, PRF evaluation, and the reduction pairing/output scalar multiplication are each negligible against it. It is included in the total.

The BN254 arithmetic budget is derived from a supplied implementation, not an assumed price. `fp_mont.c` is a CIOS Montgomery multiplication for BN254 `F_p` (4x64-bit limbs, `p' = -p^{-1} mod 2^64 = 0x87d20782e4866389`): for canonical inputs in `[0, p)` it computes `a*b*R^{-1} mod p`, `R = 2^256`, with the CIOS result below `2p` and a final conditional subtraction of `p` (per-limb borrow and select) always performed, so the output is canonical in `[0, p)`. Compiled with `clang -target aarch64-linux-gnu -nostdinc -O3 -S`, it is the supplied `fp_mont_aarch64.s`: **259 scalar AArch64 instructions**, fully unrolled with no loop, including prologue/epilogue, constant materialisation (`mov`/`movk` for `p` and `p'` limbs), loads/stores, spills, and the final conditional subtraction. The ledger prices one base-field multiplication at **300 instructions** (259 compiled + 41 allowance for call/loop integration in tower code; inlining with constants held in registers would be cheaper, and no such saving is claimed). `experiment.py` verifies a line-by-line Python model of `fp_mont.c` against `a*b*R^{-1} mod p` with canonical output on edge cases (`0`, `1`, `p-1`, `p-2`, near-`p` values) and random inputs; the runner cannot compile C, so the instruction count is read off the supplied assembly, whose source is supplied for recompilation. Tower composition (Karatsuba, reproduced by `tower_count.py`): `F_{p^2} = 3*300 + 60 = 960`, `F_{p^6} = 6*960 + 500 = 6260`, `F_{p^12} = 3*6260 + 400 = 19180`, where the additive constants cover Karatsuba additions/subtractions, nonresidue (`xi`) multiplications and reductions. The same `F_{p^2} = 960` (including its 60-instruction overhead) is charged for every Frobenius constant multiplication above; there is no separate cheaper Frobenius rate. **Sensitivity over all uses:** each leaf uses 54 base-field multiplications in the dense `F_{p^12}` product and `11*7*3 = 231` in Frobenius generation, 285 in total, so with the `F_{p^2}` overhead and all other lines fixed the per-leaf total is `285*F + 36647` at base-field price `F` (the constant drops by the 11520 TurboSHAKE256 saving). Scores: `F = 259` (the compiled count itself) gives per-leaf 110,462 and score about 126.502; `F = 300` (ledgered) gives 122,147 and 126.647; `F = 330` gives 130,697 and about 126.745, below the claimed 126.75; `F = 360` gives 139,247 and about 126.836, above the claim, disclosed as such. The claim therefore covers a base-field price up to about 331 instructions, against 259 compiled and 300 ledgered. **Hash sensitivity, every use included:** TurboSHAKE256 is used only for the leaf key hash (the step-2 coefficient PRF remains SHAKE256, charged in preprocessing at about `2^34` instructions absolute, under 0.01 per expected leaf, so even doubling it moves the score by far under 0.001 bits); doubling the TurboSHAKE256 leaf hash (13440 -> 26880) adds `log2((122147 + 13440)/122147) = 0.151` bits, to about 126.798, above the 126.75 claim, disclosed as such. TurboSHAKE256 pricing is the accepted v9 scalar itemisation with the round term halved (4352/permutation = `12 x 320 + 512`, absorb/squeeze 384 unchanged; 13440/leaf), the same pricing as the v18-ec packages.

Expected total work:

```
E[work] = 2^124.037 leaves * 122147 instructions / 20000
        = 2^126.647 units
        <= 2^126.75 units   (claimed, margin 0.103 bits)
```

Worst-case opened-run work uses the explicit caps, not expectations:
total generated leaves including redraw waste at most
`L_cap <= 2^127.591` (step 4), each charged at per-leaf cost
with probing at its
4096-probe cap (4096 x 16 = 65,536 extra instructions at the itemised 16-instruction probe sequence; the expected-probing part of the per-leaf ledger is double-counted, conservatively), plus
the `2^20` regeneration cap (below `2^44` instructions) and
preprocessing, the bounded queue/coordination work of step 5 (routing already charged at worst-case hops per leaf; stop flood under `2^80` instructions; in-flight descriptors under `2^94.2`), under `2^131.00` units. The claimed score is expected
work with the gate and early stopping, matching the accounting
convention of gated frontier submissions; the worst-case figure is
stated for readers who require it.

## Memory and advice

Peak memory is the `2^136`-byte sharded table (`2^73` home nodes x
`2^63` table bytes, half of each node's 64-bit local space), plus
bounded routing queues (146 fixed rings of 256 x 64 bytes per
node, under `2^21.2` bytes per node, under `2^94.2` bytes
aggregate), step-set replicas (`2^73` x `2^28.58` bytes
aggregate `2^101.58`), and code/buffers (under `2^24` bytes per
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
2. **Canonical-representative key and TurboSHAKE256 heuristic.** Index, fingerprint and extended-key bits are TurboSHAKE256 (RFC 9861, `D = 0x1F`) output over the full canonical orbit representative (lexicographic minimum over the 12 Frobenius conjugates). Distinct orbits have distinct representatives exactly, so the only heuristic is: TurboSHAKE256 output uniform independent for distinct representatives, replacing the v9 SHAKE256 heuristic. No trace-fiber, raw-coefficient distribution, or nonstandard-mixer assumption remains. RFC 9861 is Informational (CFRG/IRTF), not FIPS/NIST, and the 12-round permutation carries the reduced-round cryptanalysis caveat stated above; that is a weaker footing than the v9 SHAKE256 (FIPS 202) design and is the judgment call of this revision, priced at the accepted scalar itemisation with the round term halved and with the doubling sensitivity disclosed in the ledger. Probe-displacement and regeneration losses are negligible under the hashed-index heuristic at the stated load factors; the experiment verifies TurboSHAKE256 against the RFC 9861 test vectors, the Frobenius formula, canonical-representative invariance and orbit distinctness at full-size parameters, and measures TurboSHAKE256-key probe statistics in an actual linear-probing table at moderate scale. Conjugate generation is charged at generous full-generic constant-multiplication rates; exploiting constant sparsity would only improve the score.

3. **Expected-work scoring**, worst case stated above with explicit
   probe caps and the total-generated-leaf cap including redraw waste.
4. **Arithmetic budget** as derived above from the supplied
   `fp_mont.c`/`fp_mont_aarch64.s` (259 compiled instructions,
   ledgered at 300) and `tower_count.py`, with sensitivity over
   all 285 base-field uses per leaf. The tower additive
   constants (60/500/400) are allowances for Karatsuba
   additions/subtractions, nonresidue multiplications and
   reductions, not compiled counts; the claim margin and the
   `F <= 331` coverage above bound their effect jointly with
   the base-field price.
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
6. **Relation to the leaderboard.** At submission time there was no accepted entry and the published awaiting-review best was 74.754317 via STNFS, about 48 bits below this claim. Nothing here
   reproduces STNFS; this is a self-contained generic baseline whose
   nonstandard ingredients are explicit 12-fold Frobenius canonicalisation
   and the clustering analysis above.

## Verification

`experiment.py` (standard library only, deterministic, seconds) checks
on a toy `F_{p^12}` tower (`p = 211`, GT order 229) that conjugation
is inversion and a canonical-representative collision recovers the
secret; verifies at full-size parameters for this curve that the
Frobenius formula in the proof equals `z^p` by exponentiation on
random GT elements, that the conjugates are `z^{p^k}`, that the
canonical minimum and its TurboSHAKE256 hash are invariant
across the orbit, that distinct random orbits have distinct
canonical
representatives, and that lazy coefficient representatives
canonicalise identically; measures dangerous-set sizes per Frobenius
channel; simulates the abstract block structure against the `11/12`
model; verifies TurboSHAKE256 against the RFC 9861 test
vectors (including the 384-byte production input shape,
domain separation, and inequality with SHAKE256); inserts
TurboSHAKE256 keys of structured representative-like
inputs into an actual linear-probing table at load factor 0.25 and
measures mean/max probe displacement and shard balance against the
uniform-hash model; packs, decodes and probe-compares
collision-table records at the exact production widths
(131-bit index, 64-bit fingerprint, 63-bit extended key,
107-bit counter, 22-bit offset, 129-bit identifier, 192-bit
identifier field, word 3 = identifier bit 128 in bit 0 plus
extended key in bits 1-63, extracted by shifting right by
one), including genuine-collision matches with the top
extended-key bit set, truncation cases differing only in
that bit or the low bit, identifier-top-bit cases, hash-field
slicing, and the all-zero empty record; and recomputes the score
(`126.647 < 126.75`, margin 0.103 bits).
`tower_count.py` reproduces the multiplication budget derivation
and the all-uses sensitivity table. `experiment.py` also
verifies a line-by-line Python model of the supplied
`fp_mont.c` Montgomery multiplication against
`a*b*R^{-1} mod p` with canonical output (edge and random
cases); it cannot compile C in the runner, so the
259-instruction count is read off the supplied
`fp_mont_aarch64.s`, recompilable from `fp_mont.c` with the
command stated in the ledger. Neither validates production
heuristics beyond that scope; the
full-size checks validate the canonical-key construction and
Frobenius derivation at production parameters, and the hashed-table
measurement supports the probe-loss accounting at moderate scale
under the TurboSHAKE256 heuristic (RFC 9861, Informational,
reduced-round caveat above).
