# bls12-381-g1-ecdlp: gated early-stop paired-leaf birthday search with orbit-canonical key and SHAKE256 (v8)

## Claim

For uniform `x in [0, r)`, input `Q = [x]P` for the fixed standard
BLS12-381 G1 powers-of-tau (powers unused) generator `P`, the classical algorithm below succeeds
with probability at least `0.39015` over the uniform challenge and
fresh algorithm coins, with **expected** total work at most
`2^128.10` target-group-operation equivalents
(`C = 2000` scalar AArch64 instruction equivalents), including
the 39.02% run gate, preprocessing, collision-table zeroing,
routing, failed/aborted runs, verification and output. Peak memory
is at most `2^136.01` bytes. Preprocessing inside an opened run is
at most `2^120.35` units and is included in the
expected total. Nonuniform advice is 0 bytes. Worst-case work in an
opened run is at most `2^133.90` units under the
explicit probe caps and total-generated-leaf cap including redraw
waste below. Heuristics and their limitations are disclosed below.
This is an analytic claim, not a practical execution, and it is not
competitive with the frontier on this track (see Limitations). The auxiliary powers at n = 2^20 are not used; the track rules permit using any subset of the supplied powers, including none, and this generic package is explicitly not a Cheon-style powers attack.

This is a v8 acceptance-oriented revision applying the lessons of
our earlier rejected submissions and of the accepted GT v7 design:
canonical orbit representative hashed with standard SHAKE256 at
generous scalar pricing, concrete hypercube routing with bounded
queues, probe sequences priced at 16 instructions/probe with every
scalar instruction counted separately, table zeroing at 2.25
instructions per 64-byte chunk including address advancement,
kernels priced at or above the executed
instruction count of the exact supplied implementation (loop
bodies counted per iteration, not static line counts and not
another library's measurement) with canonical output verified
on the exact supplied C code, and every separately
declared bound (success, preprocessing, memory, worst case)
holding exactly as written. The generous SHAKE256 and routing
pricing raises the claim well above our earlier tight-priced
versions; that is deliberate.

## Problem, orbits, and canonical key

Group order `r`, `log2(r) = 254.857089413047`. A leaf point is
`[a]P + [b]Q = [a + bx]P` with known coefficients `(a, b)`; an orbit
collision between leaves gives a linear equation for `x` (step 6).

The curve has a 6-fold automorphism group: negation and the GLV
endomorphism `(x, y) -> (beta x, y)` with `beta^3 = 1 mod p`,
`beta != 1`, acting on exponents as multiplication by
`{+1, -1, +lambda, -lambda, +lambda^2, -lambda^2}` with
`lambda^3 = 1 mod r`. Orbit count `N = (r - 1)/6`,
`sqrt(N) = 2^126.136063`. The 6-fold folding is by explicit
canonicalisation over the orbit representatives below, charged in
full in the ledger.

**Canonical orbit representative.** Leaves are generated in affine
form with canonical field representatives (kernel invariant below):
every multiplication input and output is canonical in `[0, p)`, so
the leaf x-coordinate representative `x_rep` is a canonical residue,
not a lazy representative. For a leaf point the three residues
`x_rep`, `beta_rep = beta * x_rep mod p` and
`beta2_rep = beta^2 * x_rep mod p` are formed and the collision key
representative is `min(x_rep, beta_rep, beta2_rep)` as integers in
`[0, p)`. Starting from any automorphism image of the leaf permutes
these three residues (negation does not change x), so the minimum
is a function of the 6-fold orbit alone. Distinct orbits have
disjoint residue sets, hence distinct minima exactly: there is no
algebraic fiber and no fiber-collision term anywhere in the
accounting. The only false collisions possible are hash collisions
of the standard hash below, detected by regeneration and full
representative comparison (step 5).

Canonicalisation cost, charged in full: `beta_rep` by one kernel
multiplication by a fixed constant (M instructions; for Montgomery
form the constant is `beta * R mod p`, so the Montgomery product
`(xR)(beta R)/R = beta x R` is exactly the canonical Montgomery
representative of `beta x`; for normal form the constant is `beta`
itself), `beta2_rep` by the canonical sequence
`-(x_rep + beta_rep) mod p` using canonical addition/negation
primitives (exact also at `x_rep = 0`, giving 0; charged 64
instructions with margin), and min-of-three by two full-width
compare/select chains (charged 64 with margin). Total itemised
M + 128, priced 960 in the ledger. No chunk tables are used, so no
auxiliary-table replication or construction cost arises on any
node.

**Standard hash.** The canonical representative is hashed with
SHAKE256 (FIPS 202). Input encoding: the representative as
48 bytes little-endian of its canonical limbs, fixed
length, no length prefix or domain separator. Output: 320 bits
(40 bytes) squeezed; bits 0-130 are the slot index, bits 131-194
the fingerprint, bits 195-256 the extended key
(step 5). SHAKE256 rate is 1088 bits (136 bytes); the
48-byte input plus padding fits one rate block, hence
exactly 1 Keccak-f[1600] permutation, and the 40-byte squeeze needs
no further permutation. The machine model is scalar AArch64 with
**no SIMD and no SHA3-extension instructions**, so Keccak is priced
as plain scalar software on 25 64-bit lanes. Per permutation a
generous **8192 instructions** is charged, itemised as 24 rounds at
a 320-instruction allowance per round (theta: 20 lane XORs for
column parities, 15 rotate/XOR for the D values, 25 XORs to apply;
rho/pi: 24 rotations and lane moves; chi: 25 x (NOT, AND, XOR) =
75; iota: 1 XOR; subtotal about 160 scalar lane operations, with
the other 160 per round covering loads/stores, register moves,
spills and loop control in an unoptimised scalar implementation),
plus 512 for state load/store and round-constant handling:
`24 x 320 + 512 = 8192`. Absorb/squeeze handling is charged
separately at 256 instructions (loading the input words, XOR into
the state, SHAKE padding, storing the 40-byte output, address
advancement and loop control, with margin). SHAKE total
`8192 + 256 = 8448` instructions per leaf. The same scalar pricing
applies to PRF evaluations in step 2; those are per block, not per
leaf, and are absorbed by the preprocessing margin below.

The distribution heuristic is exactly the standard one:
**SHAKE256 output is modelled as uniform independent 320-bit
strings for distinct canonical representatives.** Distinct orbits
have distinct representatives exactly (above), so no algebraic
fiber, raw-coordinate distribution, or nonstandard-mixer assumption
remains; index, fingerprint and extended-key bits are standard-hash
output. `experiment.py` verifies at full-size parameters that the
canonical representative and its SHAKE256 hash are invariant across
each orbit and that distinct random orbits have distinct
representatives, and measures probe-displacement and shard-balance
statistics of SHAKE256 keys in an actual linear-probing table.

**Kernel and canonical invariant.** Field multiplication is the
CIOS Montgomery multiplication (R = 2^384) with final conditional subtraction, priced at M = S = 768, above the executed instruction count of the exact supplied implementation: the supplied AArch64 assembly (fp_mont.s) has 45 instructions before a 103-instruction loop body executed exactly 6 times (once per limb, loop branch included in the 103), followed by 72 instructions including the operand-less ret, for 45 + 6 x 103 + 72 = 735 executed instructions, 736 including the call; the static line count (221) is not the executed count and is not used, the code is not branchless because of that loop, and no other library's measurement (in particular not the 383-instruction blst reference count behind C = 2000) is claimed as the cost of this implementation; squaring is priced at the same 768 with no squaring discount. Precondition and postcondition are canonical:
inputs in `[0, p)`, output the exact residue in `[0, p)` including
the final conditional subtraction inside the priced count; no lazy
representative ever leaves the kernel. `verify_kernel.py` compiles
and runs the exact supplied C code (`fp_mont.c`) on edge
cases (0, 1, p-2, p-1 pairs, including a = p-1, b = p-2) plus
random and near-p canonical inputs, asserting exact equality and
output `< p`, not mere congruence; `experiment.py` additionally
checks a limb-for-limb transliteration of the kernel algorithm
against Python big integers. Canonical addition/subtraction
primitives used in leaf generation are charged in the overhead
line at full limb width with flag-safe compare/select sequences.
Generator and target coordinates are converted to the kernel
representation once in preprocessing (negligible, in the
preprocessing margin). No hand-assembly budget is claimed anywhere.

## Algorithm

1. **Gate.** Fresh 128-bit random value; open with probability
   `p_gate = 0.3902` (threshold on the 128-bit draw, so
   the opening probability equals `p_gate` up to a discretisation
   error below `2^-128`, absorbed in the success margin below),
   else abort before preprocessing.
2. **Run seed and deterministic coefficients.** On opening, draw a
   256-bit run seed. Step coefficients `(a_j, b_j)`, `j = 1..m`,
   `m = 2^20`, and midpoint coefficients `(a0, b0)` for
   block-attempt counter `c = 0, 1, 2, ...` are derived from
   SHAKE256 with a fixed-width encoding: 32-byte seed, 1-byte
   domain separator (`0x01` for steps, `0x02` for midpoints), then
   the index as a fixed-width little-endian unsigned integer --
   step index `j` as uint32 followed by a 1-byte step-attempt
   counter `u in {0, ..., 7}` for steps (step 3), block-attempt
   counter `c` as uint128 for midpoints (values below
   `2^108.5` on this track, step 4, so the high
   bytes are zero). Two 64-byte outputs are reduced mod `r` to
   give the coefficient pair (reduction bias about `2^-128`
   relative, negligible). Step redraws (step 3) consume successive
   values of `u` in the PRF input, so every redraw has a distinct,
   specified input; block redraws (step 4) consume successive
   values of `c`, so `c` alone identifies the exact block attempt,
   accepted or discarded. Regeneration from a leaf identifier is
   exact: midpoint coefficients from `(seed, 0x02, c)`, step
   coefficients from `(seed, 0x01, j, u_j)` where `u_j` is the
   accepted attempt index for step `j`, stored as one byte per
   step in the broadcast step-set replica (step 3). PRF cost at
   the scalar SHAKE pricing above is at most about `2^14`
   instructions per block plus at most `8 x 2^20` step derivations
   (attempt cap, step 3) at the same bound, about `2^37`
   instructions absolute, negligible against preprocessing.
3. **Fixed random step set.** `T_j = [a_j]P + [b_j]Q` in affine
   form, fixed across blocks, not an arithmetic progression.
   Construction checks each `T_j` is non-identity. The identity
   case is possible on a valid challenge (`T_j` is the identity
   iff `a_j + b_j x = 0 mod r`), so the redraw policy is bounded
   and fully specified, not open-ended rejection sampling: for
   each `j`, attempts `u = 0, 1, ..., 7` are tried in order, with
   coefficient pair derived from PRF input `(seed, 0x01, j, u)`
   (step 2, distinct input per attempt); the first attempt with
   `T_j` non-identity is accepted and its index `u_j = u` is
   recorded; if all 8 attempts give the identity, the opened run
   aborts before the search (a bounded abort, counted in the
   success accounting below). For uniform coefficient pairs the
   identity probability per attempt is `1/r` up to the negligible
   reduction bias, attempts are PRF-independent, so the abort
   probability is at most `m / r^8 = 2^20 / r^8`, utterly
   negligible against the success margin, and the expected number
   of redraws is below `2^20/r`. Worst-case step construction is
   therefore at most `8 x 2^20` scalar-multiplication pairs (at
   the per-block midpoint bound below, under `2^46` instructions
   absolute) plus identity checks, inside the preprocessing bound
   and margin; no uncapped loop remains. The step set thereafter
   is fixed for the run, and coefficient recovery for leaf
   regeneration is exact from `(seed, j, u_j)` as in step 2.
   Generator nodes: `2^73` generator nodes, co-located with the
   `2^73` home nodes of step 5; blocks are assigned to generator
   nodes round-robin by block counter. Each generator node holds a
   full replica of the step set (`2^20` affine points, under
   `2^27` bytes per node, inside the non-table half of its 64-bit
   local space). Step-set construction is performed once
   (at most `8 x 2^20` scalar-multiplication pairs including
   capped identity redraws, at the per-block midpoint bound below,
   under `2^46` instructions) and the representations, together
   with the one-byte accepted attempt index `u_j` per step, are
   broadcast to all generator nodes: total broadcast volume
   under `2^100` bytes, charged at 1 instruction-equivalent per
   8 bytes, negligible against table zeroing and covered by the
   preprocessing margin. Replica storage summed over nodes is
   negligible against the `2^136`-byte table in peak memory.
4. **Blocks, redraws, and the total-generated cap.** Let
   `K = 2m + 1 = 2097153`. A block attempt with counter `c`
   computes midpoint `R = [a0]P + [b0]Q` in affine form and leaves
   `R` and `R +/- T_j`, `K` leaves with relation coefficients
   `(a0 +/- a_j, b0 +/- b_j)`. Leaf x-coordinates are computed by
   paired batch inversion: denominators `d_j = x_Tj - x_R` are
   batch-inverted (3 multiplications per denominator, one Fermat
   inversion per block -- at most about 762 kernel operations for
   a fixed exponent, under 0.3 instructions/leaf at the priced
   kernel count, charged in the preprocessing line margin), numerators
   `y_Tj - y_R` and `-y_Tj - y_R` share the same denominator, so
   per pair the cost is 3M batch inversion + 2M slopes + 2S
   slope squares, i.e. 1.5M + 1M + 1S per leaf, plus canonical
   addition/subtraction overhead itemised in the ledger. Identity
   midpoint, any zero denominator (`R = +/- T_j`, equivalently an
   identity leaf), discards the whole attempt (a redraw): the next
   attempt uses the next counter value `c + 1`, at most 8 discarded
   attempts in a row before an accepted attempt, exceeding which
   aborts the opened run.

   The cap is on **total generated leaves including redraw waste**,
   not on accepted leaves. Attempt counters are restricted to
   `c < A_max = floor(5 sqrt(N) / K)`, about
   `2^107.458` attempts on this track, assigned
   round-robin to generator nodes; no node starts an attempt with
   `c >= A_max`, so no global counter communication is needed and
   in-flight attempts are already counted by their counter values.
   Total generated leaves, accepted plus discarded, are therefore
   at most `L_cap = K * A_max <= 5 sqrt(N)`, about
   `2^128.458`; the run aborts when the attempt range
   is exhausted without a verified collision. Worst-case work below
   charges every generated leaf, discarded ones included, at the
   full per-leaf worst-case cost, and midpoint generations number
   at most `A_max`, so redraw waste cannot multiply the worst case
   or the counter range. Success loss is negligible: an attempt is
   discarded only if the midpoint is the identity or equals
   `+/- T_j` for some `j`, probability at most `K/r` per attempt
   up to the negligible coefficient bias, so by a union bound over
   at most `A_max` attempts the probability of any redraw (hence of
   the 8-in-a-row cap, or of accepted leaves falling materially
   below `L_cap`) is below `2^-110`; the floor in `A_max` removes
   fewer than `K` leaves from the nominal cap. Expected redraw
   waste is likewise negligible against the per-leaf ledger.
5. **Sharded collision table.** `2^131` slots of 32 bytes
   (`2^136` bytes), sharded over `2^73` home nodes with `2^58`
   slots per node. Slot index is bits 0-130 of the SHAKE256 output
   `H`: the top 73 index bits select the home node, the low 58
   bits select the slot within the node. Each node's table is
   `2^58 x 32 = 2^63` bytes, half its 64-bit local byte address
   space, leaving the other half for code, descriptor queues,
   step-set replicas and buffers; no node forms an address beyond
   64 bits. A slot stores an 8-byte fingerprint, exactly `H` bits
   131-194, and a 24-byte leaf identifier field containing the
   block-attempt counter `c` (108 bits: under the
   total-generated cap of step 4, redraw attempts included,
   `c < A_max`, about `2^107.458` attempts, so `c`
   fits with the redraw consumption already counted, no extra
   factor), the within-block offset (22 bits for
   `2m + 1 = 2097153` leaves), and, in the 62 spare bits,
   an extended key: `H` bits 195-256. Identifier plus
   extended key is 130 + 62 = 192 bits, exactly
   the field width. The full point is never stored. An empty slot
   is the all-zero 32-byte record (table zeroing, below,
   initialises every slot to it); a generated leaf whose stored
   record would be exactly all-zero -- possible only for
   counter/offset zero with zero fingerprint and extended key,
   probability below `2^-110` -- is discarded, counted toward the
   total-generated cap, and never inserted, so occupancy is
   unambiguous. Each home node performs probe/insert for its shard
   serially, one descriptor at a time in dequeue order, completing
   the probe sequence and slot write before starting the next
   descriptor for that shard; there are no concurrent inserts into
   a shard, so the linear-probing invariant holds with no lost
   updates or double-claimed empty slots. Serialisation affects
   elapsed time only, not the instruction count charged per leaf.

   Routing mechanism (concrete; charged 1060 instructions per leaf
   in the ledger, at worst-case hop count, not average). The
   `2^73` nodes form a 73-dimensional hypercube: node addresses are
   73-bit strings (the top 73 index bits of `H`), and each node has
   73 links, to the neighbours differing in one address bit. A leaf
   descriptor is a fixed 64-byte record: 131-bit slot index,
   64-bit fingerprint, 62-bit extended key,
   130-bit leaf identifier, padding/flags. Routing is
   dimension-order store-and-forward: at each hop, if the current
   node address differs from the destination home-node address,
   forward on the link corresponding to the lowest differing bit.
   Each hop fixes one more address bit, so a descriptor traverses
   at most 73 hops (mean 36.5 for uniform destinations, but the
   ledger charges the 73-hop worst case for every leaf), delivery
   to the destination home node is exact, and the route is
   acyclic, so credit waits (below) cannot deadlock: a descriptor
   only ever waits for a queue strictly closer to its destination
   in hop order.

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
   source, intermediate and destination nodes): source descriptor
   formation 24, destination extraction 6, outbound enqueue 8,
   batch header amortised 2, flow-control check 4, source
   miscellany 4 (subtotal 48); per hop: descriptor copy
   `LD64B`/`ST64B` 2, queue head load + tail store + ring mask 3,
   next-hop computation (address xor, lowest set bit, link select,
   queue-base formation) 4, credit accounting amortised 1,
   batch/pointer housekeeping 2 (subtotal 12 per hop, every
   load/store/branch counted separately, at most 73 hops = 876);
   destination dequeue 8, slot-index extraction 6, slot address
   formation 6, final credit return amortised 4, handoff to
   probe/insert 8 (subtotal 32); early-stop coordination allowance
   40 (below); margin 64. Total 48 + 876 + 32 + 40 + 64 = 1060.
   This is an implementation budget for the mechanism as
   described, not a sensitivity allowance: every step a descriptor
   takes is one of the steps above, bounded in count by the hop
   bound.

   Early-stop coordination: the node verifying a collision floods
   a stop token on a spanning tree of the hypercube
   (`2^73 - 1` tree edges, one 64-byte message per edge, at most
   128 instructions of processing per message, total under `2^80`
   instructions, negligible against cap work and covered many
   times over by the 40-instruction-per-leaf coordination
   allowance). Generators check the stop flag once per block;
   overshoot after a collision is at most the in-flight
   descriptors (under `2^94.2`, above) plus one in-progress block
   per generator node (`2^73 x 2^21 = 2^94` leaves), both
   negligible against the total-generated cap (in-flight attempts
   already counted by counter value, step 4) and already charged
   per leaf in the ledger/worst case. Worst-case queue and
   coordination work is therefore bounded: every descriptor costs
   at most the 1060-instruction routing charge, queues cannot
   grow, and the stop flood is a fixed `2^80`-instruction bound.

   Linear probing within the node, capped at 4096 probes per leaf;
   exceeding the cap aborts the opened run (success loss negligible
   under the hashed-index heuristic at load factor at most
   0.172 at cap, lower at the typical stopping
   point). Probe/insert is charged at 16 instructions per probe,
   itemised as a scalar sequence with no fused steps (slot layout:
   word 0 fingerprint, words 1-2 identifier low 128 bits, word 3
   identifier top bits and extended key): (1) `ldp` load of slot
   words 0-1; (2) `ldp` load of slot words 2-3; (3) fingerprint
   `cmp`; (4) extended-key extraction `lsr` of word 3 by
   2 (word 3 holds the top 2
   identifier bits in its low bits and the 62-bit extended
   key above them, 2 + 62 = 64 exactly,
   so the shift extracts exactly the stored extended key, neither
   truncated nor including identifier bits);
   (5) extended-key `cmp`; (6) occupancy `orr` of words 0-1;
   (7) occupancy `orr` with word 2; (8) occupancy `orr` with
   word 3 (three `orr` for four words; one is not enough);
   (9) empty-slot branch on the occupancy result; (10) fingerprint/
   extended-key match branch; (11) probe-pointer advance `add` by
   one 32-byte slot; (12) wrap `and` masking the pointer into the
   shard (the shard slot count is a power of two, so masking is
   exact; the mask step is charged on every probe, wrapping or
   not); (13) probe-cap counter decrement `subs`; (14) loop branch
   on the counter; (15-16) margin for flag/pointer housekeeping.
   Total 16, with every decrement, branch, extraction and
   occupancy word counted separately. Expected probes per insert,
   integrated over the stopping load distribution (load at most
   0.172 at cap), are at most about 2 under the
   hashed-index heuristic, so the expected probe sequence costs at
   most about 32 instructions, charged 32 in the ledger, including
   the slot write/record formation allowance. Table zeroing is
   charged at 2.25 instructions per 64-byte chunk: one `ST64B`
   store (1), one address-advance add (1; `ST64B` has no
   post-indexed update), loop control amortised over a 16-chunk
   unrolled traversal (2/16 = 0.125), and 0.125 margin, summed over
   nodes: `2.25 * 2^130 = 2^131.17` instructions, charged in
   preprocessing.

   Fingerprint matches are filtered in-slot before any
   regeneration: only pairs agreeing on all
   257 stored hash bits trigger regeneration, at
   which point the full canonical representatives are compared:
   equal representatives mean the same orbit (a true collision,
   step 6); differing representatives mean a SHAKE256 hash
   collision, detected and never silently accepted, and the new
   leaf is inserted and the search continues. Expected regeneration
   events per opened run are a small constant (stored-key pairs
   among expected opened-run leaves), each costing a midpoint
   generation, one leaf recomputation and its canonical
   representative (under `2^24` instructions), so expected total
   regeneration cost is negligible per leaf and is covered by the
   preprocessing margin. Regenerations are capped at `2^20` per
   opened run, exceeding which aborts the run; at the expected
   rate above the Poisson tail beyond `2^20` is negligible, so the
   success loss from this cap is negligible, and worst-case
   regeneration work is bounded by `2^20` regenerations (below
   `2^44` instructions, negligible against cap work).
6. **Early stopping and cap.** Stop at the first verified orbit
   collision: leaf `i` equal to an automorphism image of leaf `j`
   gives `a_i + b_i x = g (a_j + b_j x) mod r` for one of the
   automorphism multipliers `g`; try all of them, solve, and verify
   `[x]P = Q` before output. If the linear equation is degenerate
   (`b_i - g b_j = 0 mod r` for the matching `g`), the collision
   yields no candidate: the new leaf is inserted and the search
   continues (insert-and-continue, no abort). Degeneracy requires
   an exact relation among PRF coefficients, probability about
   `1/r` per collision, so the success loss is about `1/r`,
   included in the negligible-loss accounting below. False
   collisions are only SHAKE256 hash collisions: distinct orbits
   have distinct canonical representatives exactly, so a stored-key
   match with differing representatives is detected by regeneration
   and full representative comparison, then inserted and continued;
   cost negligible, success loss absorbed in the gate margin.
   Every rejection/redraw loop in the algorithm is finitely
   capped with a specified abort or continuation: step-identity
   redraws at 8 attempts per step with distinct PRF inputs then
   abort (step 3); block redraws consume successive attempt
   counters inside the total-generated cap, with 8 discarded
   attempts in a row aborting (step 4); probing at 4096 probes
   then abort and regenerations at `2^20` then abort (step 5);
   degenerate equations and hash collisions insert-and-continue
   within the total-generated leaf cap (this step). Scalar
   multiplication, Fermat inversion and canonicalisation are
   fixed-length procedures. Hence preprocessing and worst-case
   opened-run work have finite bounds as declared, with no
   unbounded rejection sampling anywhere.

## Success probability: clustering derivation

Work in exponent space `Z_r`. A block is `R + S` with symmetric step
set `S = {0, +/-t_j}`, `K = 2m + 1` leaves,
`t_j = a_j + b_j x` fixed unknowns. A new block with midpoint `R`
collides in orbit space with a prior block `R_j` iff
`R + s = g (R_j + s')` for some `s, s' in S` and automorphism
multiplier `g`, i.e. iff `R` lies in the dangerous set
`g(R_j + S) - S`, of size `|gS - S|`.

- `g = +1`: `|S - S| <= (K^2 + 1)/2`. Representations `s - s'`
  duplicate under `(s, s') -> (-s', -s)` by symmetry of `S`.
- `g = -1`: `|-S - S| = |S + S| <= (K^2 + 1)/2` by the same
  duplication.
- `g in {+lambda, -lambda, +lambda^2, -lambda^2}`:
  `|gS - S| = K^2 (1 - o(1))`. No duplication identity exists;
  collisions among the `K^2` values require algebraic relations
  among the random step exponents and are negligible at
  `K^2 = 2^42 << r`.

Total dangerous values per prior block:
`(4 + 1/2 + 1/2) K^2 = 5 K^2`, against `6 K^2` for independent
leaves. Overlaps between channels and within-block orbit
collisions are lower order at `K^2 << r`. Hence, with `L` leaves
generated, the no-collision probability is

```
exp(-5 L^2 / (12 N))   (heuristic, N = (r-1)/6 orbits)
```

i.e. the naive orbit-birthday exponent `L^2/(2N)` scaled by `5/6`,
not by `1/2`: GLV folding supplies four unclustered channels and
two clustered ones. The experiment measures `|gS - S|/K^2` per
channel in a toy exponent group (about 0.5 for `g = +/-1`, about
1.0 otherwise) and simulates the block structure at a
non-saturated point, `B = 4` blocks of `K = 17` toy leaves
(`L = 68`, toy orbit count `N = 1668`): the derived model predicts
success `1 - exp(-5 L^2/(12 N)) = 0.685`, the halved-exponent
model `1 - exp(-L^2/(4 N)) = 0.500`, and the independent-leaf
model `1 - exp(-L^2/(2 N)) = 0.750`. The experiment asserts the
simulated rate is within 0.04 of 0.685 and closer to it than to
either alternative, so the simulation discriminates between the
models rather than saturating at 1.

At the total-generated cap `L_cap = K * floor(5 sqrt(N) / K)`,
accepted leaves equal `L_cap` up to the negligible redraw/floor
losses of step 4, so opened-run success `s_cap = 1 - exp(-125/12) = 0.999970`. Cold success
`0.3902 * s_cap = 0.390188` is above
`0.39015` with margin after the negligible losses above,
including the step-construction abort probability at most
`2^20 / r^8` from the 8-attempt identity-redraw cap (step 3).
Expected opened-run leaves
`E[min(T, 5 sqrt(N))] = sqrt(3 pi N / 5) = 1.37294 sqrt(N)`
`= 2^126.593`; expected leaves cold
`0.3902 * E = 2^125.236`.

## Cost ledger

Per leaf:

| Item | Instructions |
|---|---:|
| Batch inversion, 1.5M (M = 768) | 1152.0 |
| Slope, 1M | 768 |
| Slope square, 1S (S = 768) | 768 |
| Overhead: canonical add/subtract for denominators/numerators/s_j amortised at 6-limb width 72, step-coordinate loads 24, batch-array buffer traffic 36, zero-denominator check 8, kernel call-interface argument formation 24, loop control/addressing 12, key/record formation 8, midpoint leaf amortised 8 (subtotal itemised, with margin; re-estimated upward from an earlier tight 96 allowance for 6-limb canonical add/subtract) | 192 |
| GLV canonicalisation (beta constant multiplication M + beta^2 sequence 64 + min-of-three 64, itemised above, priced with margin) | 960 |
| SHAKE256 over canonical representative (1 permutation at 8192 scalar + 256 absorb/squeeze, itemised above) | 8448 |
| Hypercube routing to home node (worst-case hops, itemised step 5) | 1060 |
| Table probe sequence at home node, expected (16/probe itemised step 5, at most about 2 probes, including slot-write allowance) | 32 |
| Preprocessing and midpoint generation amortised | 48 |
| **Total per leaf** | **13428.0** |

Preprocessing and midpoint amortisation, itemised: table zeroing
`2.25 * 2^130 = 2^131.17` instructions (store + address advance +
amortised loop control per 64-byte chunk, itemised in step 5) over
expected opened-run leaves `2^126.593` is
23.9 instructions per leaf. Midpoint generation
is search work, not preprocessing: a simultaneous scalar
multiplication pair by double-and-add or comb methods costs at most
`2^23` instructions per block generously bounded (under 512 point
operations at under 16384 instructions each at the priced kernel
count), i.e. at most 4 instructions per leaf over a `2^21`-leaf
block. Step-set construction including capped identity redraws
(under `2^46` instructions), step-set broadcast (under `2^97`
instructions at 1 per 8 bytes), PRF evaluation (about `2^37`
absolute), the per-block Fermat inversion (under 0.3/leaf),
coordinate conversion, gate, and expected regeneration are each
negligible against zeroing. These sum to
under 28.3 instructions per expected leaf;
the 48-instruction line carries the remainder as
margin. In absolute terms opened-run preprocessing proper
(excluding midpoint generation, classified as search work above) is
at most `2^120.35` units: zeroing
`2.25 * 2^130 / 2000 = 2^120.20` units
dominates, and step-set construction, broadcast, PRF evaluation and
conversion are each negligible against it. It is included in the
total.

Sensitivity: the claim margin is
0.117 bits. SHAKE256 pricing is the
generous scalar itemisation above (8192/permutation), the same
pricing accepted in our GT v7 package, and is the dominant per-leaf
cost by design; the claim does not also cover a doubling of that
already-generous allowance. Kernel and routing repricing effects
are small by comparison, computed at this track's per-leaf total:
kernel uses are 3456.0 instructions/leaf
(1.5M batch inversion + 1M slope + 1S slope square, plus 1M beta constant multiplication in canonicalisation),
so doubling the kernel count M adds
`log2((13428.0 + 3456.0)/13428.0) = 0.330`
bits, and doubling routing adds
`log2((13428.0 + 1060)/13428.0) = 0.110`
bits.

Expected total work:

```
E[work] = 2^125.236 leaves * 13428.0 instructions / 2000
        = 2^127.983 units
        <= 2^128.10 units   (claimed)
```

Worst-case opened-run work uses the explicit caps, not
expectations: total generated leaves including redraw waste at
most `L_cap <= 2^128.458` (step 4), each charged at
per-leaf cost with probing at its 4096-probe cap
(4096 x 16 = 65536 extra instructions at the itemised
16-instruction probe sequence; the expected-probing part of the
per-leaf ledger is double-counted, conservatively), plus the
`2^20` regeneration cap (below `2^44` instructions), preprocessing
(including capped step-set construction, step 3),
and the bounded queue/coordination work of step 5 (routing already
charged at worst-case hops per leaf; stop flood under `2^80`
instructions; in-flight descriptors under `2^94.2`), under
`2^133.90` units (raw recomputation
`2^133.761`). The claimed score is expected work
with the gate and early stopping, matching the accounting
convention of gated frontier submissions; the worst-case figure is
stated for readers who require it.

## Memory and advice

Peak memory is the `2^136`-byte sharded table (`2^73` home nodes x
`2^63` table bytes, half of each node's 64-bit local space), plus
bounded routing queues (146 fixed rings of 256 x 64 bytes per
node, under `2^21.2` bytes per node, under `2^94.2` bytes
aggregate), step-set replicas (under `2^27` bytes per node, under
`2^100` aggregate), and code/buffers including batch-inversion
arrays (under `2^27` bytes per node, `2^100` aggregate). Every
non-table component is below `2^101`
bytes aggregate, so peak memory is at most `2^136.01` bytes with
the queue storage explicitly included, not absorbed silently.
Memory capacity is reported, not scored, per track rules; accesses,
routing and zeroing are charged as instructions. Nonuniform advice
is 0 bytes: coefficients are PRF-derived inside the run from the
run seed.

## Heuristics and limitations

1. **Birthday model with derived clustering factor**, as derived
   above and simulated in the experiment. Still a heuristic:
   dangerous-set overlaps and step-set algebraic relations are
   argued negligible at `K^2 << r`, not proved.
2. **Canonical-representative key and standard-hash heuristic.**
   Index, fingerprint and extended-key bits are SHAKE256 output
   over the full canonical orbit representative. Distinct orbits
   have distinct representatives exactly, so the only heuristic is
   the standard one: SHAKE256 output uniform independent for
   distinct representatives. No raw-coordinate distribution,
   algebraic-fiber, or nonstandard-mixer assumption remains.
   Probe-displacement and regeneration losses are negligible under
   the hashed-index heuristic at the stated load factors; the
   experiment verifies canonical-representative invariance and
   orbit distinctness at full-size parameters and measures
   SHAKE256-key probe statistics in an actual linear-probing table
   at moderate scale.
3. **Expected-work scoring**, worst case stated above with explicit
   probe caps and the total-generated-leaf cap including redraw
   waste.
4. **Kernel budget** at or above the executed count of the supplied
   implementation (loop bodies per iteration) with exact-C
   verification supplied; no hand-assembly saving claimed. Kernel
   engineering cannot move this score much; SHAKE256 pricing and
   leaf count dominate.
5. **Machine model.** Scalar AArch64, FEAT_LS64 slot/descriptor
   moves, `2^73` nodes in a 73-dimensional hypercube with
   dimension-order store-and-forward routing, credit-based flow
   control, fixed bounded queues counted in peak memory, and
   routing charged at 1060 instructions/leaf at worst-case hop
   count (step 5, itemised). No SIMD, no SHA3-extension
   instructions, no custom hardware, no uncharged advice. What is
   not modelled: link bandwidth as a time (not instruction)
   constraint, node failures, and any instruction cost of the
   physical fabric beyond the per-hop descriptor handling itemised
   in step 5. Queue contention cannot create unbounded storage or
   work: queues are fixed rings, senders stall on credits, and
   every descriptor's hop count and per-hop work are bounded above.
6. **Relation to the leaderboard.** At preparation time the
   accepted entry 116.335493 and published awaiting-review best 107.961664 (STNFS) on this track, below this claim. This submission
   does not beat the accepted score; it is a self-contained generic
   baseline whose ingredients are paired-leaf batch inversion,
   orbit canonicalisation, the clustering analysis above, and
   generous standard-hash/routing pricing, intended as an
   acceptance-oriented reference package.

## Verification

`experiment.py` (standard library only, deterministic, seconds)
checks a limb-for-limb transliteration of the kernel algorithm
against Python big integers on edge and random canonical inputs
(exact equality and canonical output `< p`); verifies at full-size
parameters that the canonical representative and its SHAKE256 hash
are invariant across each orbit and that distinct random orbits
have distinct representatives; measures dangerous-set sizes per
automorphism channel in a toy exponent group; simulates the
abstract block structure against the derived clustering model at a
non-saturated point (B = 4 blocks of K = 17 toy leaves (L = 68) at a non-saturated point: derived model 0.685, halved-exponent model 0.500, independent-leaf model 0.750), asserting the simulated
rate is within 0.04 of the derived model and closer to it than to
the alternative model(s);
inserts SHAKE256 keys into an actual linear-probing table at load
factor 0.25 and measures mean probe displacement and shard balance
against the uniform-hash model; and recomputes the score
(`127.983 < 128.10`).
`verify_kernel.py` compiles and runs the exact supplied C kernel
asserting exact equality and canonical output. Neither validates
production heuristics or assembly counts beyond the supplied
assembly and count method in `kernel-analysis.md`.
