# bls12-381-g1-ecdlp: gated early-stop paired-leaf birthday search with orbit-canonical key and SHAKE256 (v10)

## Claim

For uniform `x in [0, r)`, input `Q = [x]P` for the fixed standard
BLS12-381 G1 powers-of-tau (powers unused) generator `P`, the classical algorithm below succeeds
with probability at least `0.39015` over the uniform challenge and
fresh algorithm coins, with **expected** total work at most
`2^128.50` target-group-operation equivalents
(`C = 2000` scalar AArch64 instruction equivalents), including
the 39.02% run gate, preprocessing, collision-table zeroing,
routing, failed/aborted runs, verification and output. Peak memory
is at most `2^136.01` bytes. Preprocessing inside an opened run is
at most `2^120.35` units and is included in the
expected total. Nonuniform advice is 0 bytes. Worst-case work in an
opened run is at most `2^134.10` units under the
explicit probe caps and total-generated-leaf cap including redraw
waste below. Heuristics and their limitations are disclosed below.
This is an analytic claim, not a practical execution, and it is not
competitive with the frontier on this track (see Limitations). The auxiliary powers at n = 2^20 are not used; the track rules permit using any subset of the supplied powers, including none, and this generic package is explicitly not a Cheon-style powers attack.

This is a v10 acceptance-oriented revision applying the lessons of
our earlier rejected submissions and of the accepted GT v7 design:
canonical orbit representative hashed with standard SHAKE256 at
generous scalar pricing, concrete hypercube routing with bounded
queues priced by a fully itemised scalar per-hop sequence
(64 instructions/hop, 5056/leaf at worst-case hops, including
73-bit two-word address XOR with the flags field masked out of
descriptor word 1 before the XOR, both-word arrival test
(`orr` + `cbz`), bit scan with the conditional +64 link offset
performed by explicit `add` + `csel` (not `csinc`, which only
increments by one), both inbound-dequeue and outbound-enqueue
ring updates, and credit handling; the forwarding rule is also
simulated in the experiment, including the bit-64 and
nonzero-flags edge cases), probe
sequences priced at 16 instructions/probe with every scalar
instruction counted separately, table zeroing at 2.25
instructions per 64-byte chunk including address advancement,
kernels priced at or above the executed instruction count of the
exact supplied implementation including the call instruction
(loop bodies counted per iteration, not static line counts and
not another library's measurement), canonical output verified on
the exact supplied C code with the captured verification output
and source SHA256 embedded in `kernel-verification.txt` and
re-checked by `experiment.py`, and every separately declared
bound (success, preprocessing, memory, worst case, and the
routing bound itself) holding exactly as written. The generous
SHAKE256 and routing pricing raises the claim well above our
earlier tight-priced versions; that is deliberate.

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
representative ever leaves the kernel. Exact-C verification
evidence is supplied, not merely a procedure: `verify_kernel.py`
compiles and runs the exact supplied C code (`fp_mont.c`)
on edge cases (0, 1, p-2, p-1 pairs, including a = p-1, b = p-2)
plus random and near-p canonical inputs, asserting exact equality
and output `< p`, not mere congruence, and
`kernel-verification.txt` embeds the captured output of that run
(22036 cases, exact equality, output `< p`), the compiler and
Python versions, and the SHA256 of the exact C source and assembly
verified. `experiment.py` locates the supplied `fp_mont.c` from
its own directory (`Path(__file__).parent`, with cwd/argv[0]/
ancestor/bounded-search fallbacks, so the working directory
does not matter) and, when the sibling files are present,
recomputes its SHA256 and asserts it equals both the embedded
constant and the hash recorded in `kernel-verification.txt`,
so the captured run is tied to the exact source in this
package; if a runner extracts `experiment.py` without its
sibling files, the experiment reports the source as not
present in its JSON output rather than crashing; it additionally checks a
limb-for-limb transliteration of the kernel algorithm against
Python big integers. The captured host compilation validates the
C semantics and canonical output; the AArch64 instruction count
rests on the supplied assembly and the count method in
`kernel-analysis.md`, as stated there. Canonical addition/subtraction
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

   Routing mechanism (concrete; charged 5056 instructions per leaf
   in the ledger, at worst-case hop count, not average, itemised
   scalar-by-scalar below). The `2^73` nodes form a 73-dimensional
   hypercube: node addresses are 73-bit strings (the top 73 index
   bits of `H`), held as two 64-bit registers (low word plus a
   9-bit high word), and each node has 73 links, to the neighbours
   differing in one address bit. A leaf descriptor is a fixed
   64-byte (512-bit) record with this exact word layout (little-
   endian 64-bit words 0-7). The destination address is not stored
   separately from the slot index: it is by definition the top 73
   bits of the 131-bit slot index, and the descriptor stores those
   73 bits once, in the header words the per-hop sequence loads,
   plus the remaining low 58 index bits in word 2. Word 0:
   destination bits 0-63 (slot-index bits 58-121). Word 1:
   destination bits 64-72 (slot-index bits 122-130) in bits 0-8,
   an 8-bit flags field in bits 9-16, bits 17-63 zero. Word 2:
   slot-index bits 0-57 in bits 0-57, bits 58-63 zero. Word 3:
   the 64-bit fingerprint (`H` bits 131-194). Words 4-5: leaf
   identifier bits 0-127. Word 6: identifier bits 128-129
   (2 bits) in its low bits and the 62-bit
   extended key above them (2 + 62 = 64
   exactly, the same packing as slot word 3). Word 7: zero
   padding. Distinct payload is therefore 73 + 58 + 64 +
   130 + 62 = 387 bits, plus 8 flag bits = 395
   of the 512 bits; the remaining 117 bits are the stated zero
   padding (word 1 bits 17-63, word 2 bits 58-63, word 7), so
   every field fits with no overlap and no truncation, and the
   full 131-bit slot index is recovered exactly as
   `(destination << 58) | word2`. Routing is dimension-order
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
   peak memory below). Queue metadata layout is fixed so the
   paired loads in the per-hop sequence are single instructions:
   each inbound ring's head and tail indices are adjacent words
   (one `ldp`), and each outbound ring's tail index and credit
   count are adjacent words (one `ldp`). Flow control is
   credit-based per link: the receiver initially grants 256
   credits (its inbound ring capacity); the sender may enqueue a
   descriptor on a link only while holding a credit for it,
   decrementing per descriptor; the receiver returns credits in
   batches of 64 as it drains its inbound ring. If an outbound
   queue is full or credits are exhausted the descriptor waits in
   its current ring (backpressure); no descriptor is ever stored
   outside these fixed rings, so total in-flight descriptors are
   at most `2^73 x 146 x 256 < 2^94.2` and queue memory is
   bounded, not merely expected. There is no per-leaf
   acknowledgement: credit return is the acknowledgement, and the
   destination home node frees the descriptor after probe/insert
   and returns its final credit the same way.

   Service is event-driven with bounded wakeups; nothing polls.
   Credit check, parking and resumption are specified concretely
   and charged in the per-hop sequence below, steps (41)-(52),
   as a worst case, not an amortisation. The credit check
   (steps (18)-(20)) happens before any dequeue, copy or queue
   mutation: if no credit is held for the selected link, the
   descriptor is not dequeued and no prefix work is discarded --
   the only work done is the address/link computation
   (steps (1)-(17)), which is charged once in the 40-step
   forwarding sequence whether the descriptor parks or not, and
   is not repeated on resumption because the computed link
   number is stored in the waiter entry (below). Each outbound
   link has a fixed waiter list (a bounded array of 256 entries,
   one per inbound ring that can wait on it, counted in queue
   memory): a parking descriptor's inbound-ring identity and
   computed link are appended to that link's waiter list
   (steps (41)-(46)), and the link service then stops; a parked
   descriptor executes no instructions and is not re-examined
   until dispatched. When a credit batch (64 credits) returns
   for a link, the dispatcher walks that link's waiter list in
   order and, for each waiter while credits remain, reserves
   one credit to that waiter (decrementing the link credit
   count at dispatch time) and resumes it exactly once
   (steps (47)-(52): waiter entry load, reserved-credit flag
   store, dispatch branch, continuation-state restore of the
   stored link and inbound slot address, waiter-list head
   advance/mask/store). Because the credit is reserved at
   dispatch, a resumed descriptor cannot park a second time on
   the same hop: it proceeds through steps (21)-(37) with its
   reserved credit. Hence each descriptor parks at most once
   and resumes at most once per hop, at most 73 parks and 73
   resumes per leaf, and the full park-plus-resume cost
   (12 instructions, steps (41)-(52)) is charged for every hop
   in the 64/hop bound whether or not parking occurs. Waiters
   for different outbound links sit on different waiter lists,
   so a credit return for one link never scans or wakes waiters
   of another; total dispatch work per credit batch is at most
   64 resumes, each charged to the resumed descriptor. No
   polling, no repeated prefix execution, and no unbounded
   waiter scan occurs anywhere in this mechanism.

   Per-hop forwarding sequence, itemised as a scalar sequence
   with no fused steps (64 instructions: steps (1)-(40) forwarding,
   steps (41)-(52) credit park/resume worst case, steps (53)-(64)
   link transport to the neighbouring node; current node address in
   two registers `cur_lo` and `cur_hi`, the latter holding only
   the 9 high address bits; destination address in the descriptor
   header words 0-1, with flags in word 1 bits 9-16):
   (1) `ldp` inbound head/tail indices; (2) `madd` inbound slot
   address from head index; (3) `ldp` descriptor words 0-1
   (`dest_lo` and word 1); (4) `and dest_hi, word1, #0x1ff`,
   masking the flags field and the zero padding out of word 1
   before any address use, so nonzero flags can never contaminate
   the destination high word; (5) `ubfx flags, word1, #9, #8`,
   extracting the 8-bit flags field from the already-loaded word
   1; (6) `eor xor_lo, dest_lo, cur_lo`; (7) `eor xor_hi,
   dest_hi, cur_hi` (the 73-bit address XOR is two word
   operations, counted as two); (8) `orr arrival, xor_lo, xor_hi`;
   (9) `cbz arrival, destination`: arrival is detected only when
   **both** XOR words are zero, and diverts to the destination
   sequence below instead of forwarding (that path executes no
   further per-hop steps, so it costs no more than the per-hop
   charge plus the destination subtotal, both charged);
   (10) `cmp xor_lo, #0`, setting the `ne` condition iff the
   low word differs; (11) `csel scan, xor_lo, xor_hi, ne`, so
   the low word is scanned first and the selected link is the
   globally lowest differing address bit (dimension order);
   (12) `rbit scan_rev, scan`; (13) `clz bitpos, scan_rev`, the
   lowest set bit position within the scan word (0..63, and
   0..8 when the high word was scanned, since `dest_hi` and
   `cur_hi` are 9-bit values after step (4), and the high word
   is scanned only when `xor_lo` is zero); (14) `add
   bitpos_plus64, bitpos, #64` -- the plain, non-flag-setting
   `add` form, so the `ne` condition from step (10) is preserved
   (`rbit` and `clz` also do not set flags); (15) `csel link,
   bitpos, bitpos_plus64, ne`, giving the link number 0..72:
   the low-word bit position when the low word differs, and
   64 plus the high-word bit position otherwise.
   No `csinc` is used: `csinc` conditionally increments an
   operand by one and cannot add 64, so the conditional addition
   of 64 is performed explicitly by the `add` at step (14) plus
   the `csel` at step (15). Worked edge case: current address 0,
   destination high word 1 and low word 0, flags nonzero. Step
   (4) masks word 1 to `dest_hi = 1`; steps (6)-(8) give
   `xor_lo = 0`, `xor_hi = 1`, `arrival = 1`, so step (9) does
   not divert; step (10) compares `xor_lo = 0`, so `ne` is
   clear; step (11) therefore scans `xor_hi`; steps (12)-(13)
   give `bitpos = 0`; step (14) gives 64; step (15) selects
   `bitpos_plus64` because `ne` is clear: link 64, exactly the
   differing address bit. With flags nonzero but destination equal to the
   current address, step (4) removes the flags, both XOR words
   are zero, and step (9) correctly detects arrival.
   (16) `madd` link queue offset (link number times fixed queue
   stride); (17) `add` node queue base, forming the outbound
   ring address; (18) `ldp` outbound tail index and credit
   count; (19) `cmp` credit count against 1;    (20) branch to
   the park sequence (41)-(46) if credit is below 1 and no
   reserved credit is held (the descriptor stays in the inbound
   ring, undequeued, and this check is not repeated until the
   dispatcher resumes it with a reserved credit, above); (21) `madd` outbound slot
   address from tail index; (22) `LD64B` load the 64-byte
   descriptor from the inbound slot; (23) `ST64B` store it to
   the outbound slot; (24) `add` outbound tail plus one;
   (25) `and` mask outbound tail into the ring (256 slots, power
   of two, charged every hop); (26) `str` outbound tail;
   (27) `add` inbound head plus one (draining the inbound ring
   is charged explicitly, separately from the outbound enqueue);
   (28) `and` mask inbound head; (29) `str` inbound head;
   (30) `sub` credit count minus one; (31) `str` credit count;
   (32) `ldr` upstream credit-return batch counter (credits owed
   to the previous hop for draining this inbound ring);
   (33) `add` batch counter plus one; (34) `cmp` batch counter
   against 64; (35) `csel batch_next, xzr, batch, eq`, resetting
   the counter to zero exactly when it reaches 64 and otherwise
   keeping the incremented value (the counter increments by one
   and resets at 64, so it never exceeds 64); (36) `str`
   batch_next; (37) branch on `eq` to the batched credit-return
   send when the counter reached 64, else loop control (the
   send itself is amortised at one per 64 descriptors and is
   covered by the coordination allowance below); (38)-(40)
   margin for flag/pointer housekeeping. Forwarding subtotal
   40. Credit park/resume worst case, charged every hop
   (at most one park and one resume per descriptor per hop, by
   the reservation argument above): (41) `madd` waiter-list
   slot address from the link's waiter tail; (42) `str` waiter
   entry (inbound-ring identity plus computed link number, one
   packed word); (43) `add` waiter tail plus one; (44) `and`
   mask waiter tail into the 256-entry list; (45) `str` waiter
   tail; (46) park branch/return to event wait (no further
   instructions until dispatch); (47) `ldr` waiter entry at
   dispatch; (48) `str` reserved-credit flag for the resumed
   descriptor (credit count already decremented by the
   dispatcher against the returned batch, charged here);
   (49) `add` waiter head plus one; (50) `and` mask waiter
   head; (51) `str` waiter head; (52) dispatch branch to the
   continuation at step (21) with the stored link and inbound
   slot address restored from the waiter entry (no repetition
   of steps (1)-(20)). Park/resume subtotal 12. Link transport
   to the neighbouring node, charged every hop (draining the
   outbound ring and publishing into the receiver's inbound
   ring are explicit charged procedures, not assumed fabric
   services): (53) `ldp` outbound head/tail indices for the
   transport drain; (54) `madd` outbound slot address from
   head index; (55) `LD64B` load the 64-byte descriptor from
   the outbound slot; (56) `madd` receiver inbound slot address
   from the receiver tail index (receiver ring base is a fixed
   per-link constant in the machine model); (57) `ST64B`
   remote store of the descriptor into the receiver's inbound
   slot; (58) `add` receiver tail plus one; (59) `and` mask
   receiver tail into the 256-slot ring; (60) `stlr` release
   store publishing the receiver tail (the descriptor store at
   (57) is visible to the receiver before the tail update);
   (61) `str` arrival-notification doorbell word for the
   receiver link service; (62) `add` outbound head plus one;
   (63) `and` mask outbound head; (64) `str` outbound head.
   Transport subtotal 12. The receiver's arrival event invokes
   its link service exactly once per published descriptor (the
   doorbell store (61) is that notification; coalescing is
   permitted only if the service then drains until the ring is
   empty, so no descriptor is stranded and no extra wakeup
   work arises beyond the per-descriptor sequences charged).
   Total 40 + 12 + 12 = 64 per hop, at most 73 hops = 4672.
   The experiment simulates this exact forwarding rule --
   masking, both-word arrival test, scan, conditional +64 link
   selection -- on random source/destination pairs, the bit-64
   edge case, nonzero flags, and arrival, asserts delivery in
   exactly the Hamming distance (at most 73) hops with one
   address bit fixed per hop, and additionally simulates the
   bounded queue/credit transport mechanism (rings, credits,
   park/resume with reservation, receiver publication) on a
   small hypercube, asserting delivery, ring capacity, and at
   most one park per descriptor per hop.

   Per-leaf routing charge, itemised (instructions, summed over
   source, intermediate and destination nodes): source subtotal
   64 (descriptor formation 28: field stores and shifts/masks
   packing the exact word layout above -- destination (top 73
   index bits) into words 0-1, flags into word 1 bits 9-16, low
   58 index bits into word 2, fingerprint word 3, identifier and
   extended key words 4-6, zero padding word 7 and the stated
   zero bits; destination-address extraction from the slot index
   (top 73 bits, stored once, not duplicated) 6;
   outbound queue-base formation 4; tail/credit load, credit
   check and park branch 4; outbound slot address 2; descriptor
   store 2; tail advance/mask/store 4; credit decrement/store 4;
   wakeup signalling amortised 4; source miscellany 6); per-hop
   forwarding 64 x 73 = 4672 (sequence above); destination
   subtotal 64 (inbound head/tail `ldp` 1, slot address `madd` 1,
   descriptor header `ldp` (words 0-1) 1, `and` mask of word 1
   to its 9 destination bits before any address/index use 1,
   flags `ubfx` from word 1 bits 9-16 1, slot-index
   reconstruction shifts/masks from the masked destination
   (`(destination << 58) | word2`, word 2 load included) 6,
   fingerprint/extended-key/identifier extraction (words 3-6) 8, inbound head advance/mask/store 3,
   credit-return batch counter add/compare/branch 3, batched
   credit-return message amortised 8, handoff of extracted fields
   to probe/insert 8, descriptor free and queue housekeeping 8,
   margin 14); early-stop and coordination allowance 128 (stop
   flood, credit-return messages, wakeups, block assignment and
   stop-flag checks, below); margin 128. Total
   64 + 4672 + 64 + 128 + 128 = 5056. This is an implementation
   budget for the mechanism as described, not a sensitivity
   allowance: every step a descriptor takes is one of the steps
   above, bounded in count by the hop bound, and the routing
   bound of 5056 instructions per leaf is itself a declared bound
   of this submission.

   Early-stop coordination and bounded overshoot: the node
   verifying a collision floods a stop token on a spanning tree
   of the hypercube (`2^73 - 1` tree edges, one 64-byte message
   per edge, at most 128 instructions of processing per message,
   total under `2^80` instructions, negligible against cap work
   and covered many times over by the 128-instruction-per-leaf
   coordination allowance). The stop token travels on a separate
   priority control ring per link, serviced before data queues
   and before a generator starts a new block, so data-queue
   contention cannot delay it behind descriptor forwarding. The
   machine model (Heuristics item 5) bounds control-hop latency
   at 1024 scalar instruction-times per hop; the token therefore
   reaches every node within `73 x 1024 < 2^17` instruction-times
   of the verified collision. In that interval a generator node
   executes under `2^17` local instructions, far less than the
   local generation work of one block (`2^21` leaves at over
   1000 local instructions per leaf in the ledger), so no
   generator can both finish its in-progress block and start
   another before the stop flag is set; generators also check
   the stop flag before starting each block. Overshoot after a
   collision is therefore at most the in-flight descriptors
   (under `2^94.2`, above) plus one in-progress block per
   generator node (`2^73 x 2^21 = 2^94` leaves), both negligible
   against the total-generated cap (in-flight attempts already
   counted by counter value, step 4) and already charged per
   leaf in the ledger/worst case. Worst-case queue and
   coordination work is therefore bounded: every descriptor
   costs at most the 5056-instruction routing charge, queues
   cannot grow, service wakeups are bounded as argued above, and
   the stop flood is a fixed `2^80`-instruction bound.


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
   regeneration. The probe comparison compares exactly the
   64-bit fingerprint and the 62-bit extended key:
   126 compared hash bits. It does not compare the
   131-bit home-slot index, and a linear-probing slot does not
   retain the home index of the record displaced into it, so a
   probe can match a displaced record whose home index differs
   from the probing leaf's index; agreement on all
   257 stored hash bits is therefore not
   necessary to trigger regeneration, and the correct trigger
   probability per probe comparison against an unrelated stored
   record is `2^-126` under the SHAKE256 heuristic,
   not `2^-257`. Expected regeneration events
   per opened run are then: genuine orbit collisions (a small
   constant, about one at the stopping point) plus false
   fingerprint/extended-key matches, whose expected count is at
   most (expected total probe comparisons) x `2^-126`.
   Expected probe comparisons per opened run are at most about
   2 per inserted leaf (above) over at most the cap leaf count
   `2^128.458`, so false-match regenerations are
   below `2^3.5` in
   expectation -- utterly negligible; even the absolute worst
   case of 4096 probes for every cap leaf bounds expected false
   matches below `2^14.5`.
   On any match, the full canonical representatives are
   compared after regeneration: equal representatives mean the
   same orbit (a true collision, step 6); differing
   representatives mean a false match (hash collision on the
   126 compared bits, or a displaced record from a
   different home index), detected and never silently accepted,
   and the new leaf is inserted and the search continues. Each
   regeneration costs a midpoint generation, one leaf
   recomputation and its canonical representative (under `2^24`
   instructions), so expected total regeneration cost is
   negligible per leaf and is covered by the preprocessing
   margin. Regenerations are capped at `2^20` per opened run,
   exceeding which aborts the run; at the expected rate above
   (small constant) the Poisson tail beyond `2^20` is
   negligible, so the success loss from this cap is negligible,
   and worst-case regeneration work is bounded by `2^20`
   regenerations (below `2^44` instructions, negligible against
   cap work).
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
| Hypercube routing to home node (worst-case hops, itemised step 5) | 5056 |
| Table probe sequence at home node, expected (16/probe itemised step 5, at most about 2 probes, including slot-write allowance) | 32 |
| Preprocessing and midpoint generation amortised | 48 |
| **Total per leaf** | **17424.0** |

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
0.141 bits. SHAKE256 pricing is the
generous scalar itemisation above (8192/permutation), the same
pricing accepted in our GT v7 package, and is the dominant per-leaf
cost by design; the claim does not also cover a doubling of that
already-generous allowance. Kernel and routing repricing effects
are small by comparison, computed at this track's per-leaf total:
kernel uses are 3456.0 instructions/leaf
(1.5M batch inversion + 1M slope + 1S slope square, plus 1M beta constant multiplication in canonicalisation),
so doubling the kernel count M adds
`log2((17424.0 + 3456.0)/17424.0) = 0.261`
bits, and doubling routing adds
`log2((17424.0 + 5056)/17424.0) = 0.368`
bits.

Expected total work:

```
E[work] = 2^125.236 leaves * 17424.0 instructions / 2000
        = 2^128.359 units
        <= 2^128.50 units   (claimed)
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
`2^134.10` units (raw recomputation
`2^133.832`). The claimed score is expected work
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
   implementation including the call instruction (loop bodies per
   iteration), with captured exact-C verification output and source
   SHA256 supplied in `kernel-verification.txt` and re-checked by
   `experiment.py`; no hand-assembly saving claimed. Kernel
   engineering cannot move this score much; SHAKE256 pricing and
   leaf count dominate.
5. **Machine model.** Scalar AArch64, FEAT_LS64 slot/descriptor
   moves, `2^73` nodes in a 73-dimensional hypercube with
   dimension-order store-and-forward routing, credit-based flow
   control, fixed bounded queues counted in peak memory, and
   routing charged at 5056 instructions/leaf at worst-case hop
   count (step 5, itemised scalar sequence at 64 instructions/hop
   including both ring updates and credit handling). Service is
   event-driven with no polling (step 5), and the stop token uses
   a priority control ring with control-hop latency bounded at
   1024 scalar instruction-times per hop, which bounds early-stop
   overshoot as argued in step 5; that latency bound is a stated
   premise of this machine model. No SIMD, no SHA3-extension
   instructions, no custom hardware, no uncharged advice. What is
   not modelled: link bandwidth as a time (not instruction)
   constraint beyond the stated control-latency premise, node
   failures, and any instruction cost of the physical fabric
   beyond the per-hop descriptor handling itemised in step 5.
   Queue contention cannot create unbounded storage or work:
   queues are fixed rings, senders park on credits without
   polling, wakeups are bounded per descriptor, and every
   descriptor's hop count and per-hop work are bounded above.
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
against the uniform-hash model; encodes and decodes the packed
64-byte routing descriptor of step 5 at production field widths
(1004 cases including all-maximum fields), asserting exact
round-trip, destination equal to the top 73 slot-index bits, and
zero padding bits; simulates the dimension-order forwarding
rule of step 5 (flags masked from descriptor word 1 before the
address XOR, arrival iff both XOR words are zero, lowest
differing bit with explicit conditional +64 link selection) on
random source/destination pairs plus the bit-64, nonzero-flags
and arrival edge cases, asserting delivery in exactly the
Hamming-distance number of hops, at most 73; locates the
supplied `fp_mont.c` via the experiment file's own
directory with robust fallbacks and, when the sibling files are
present, recomputes its SHA256 and asserts it equals the
embedded constant and the hash in `kernel-verification.txt`
(if a runner extracts `experiment.py` alone, the experiment
reports the source as not present in its JSON output instead of
crashing, and the remaining checks still complete); and
recomputes
the score (`128.359 < 128.50`).
`verify_kernel.py` compiles and runs the exact supplied C kernel
asserting exact equality and canonical output, and
`kernel-verification.txt` embeds the captured output of that run
(22036 cases) with compiler/Python versions and source/assembly
SHA256 values, tying the captured exact-C verification to the
exact source in this package. Neither validates production
heuristics or assembly counts beyond the supplied assembly and
count method in `kernel-analysis.md`.
