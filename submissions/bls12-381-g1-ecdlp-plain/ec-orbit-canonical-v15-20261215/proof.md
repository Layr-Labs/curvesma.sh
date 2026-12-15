# bls12-381-g1-ecdlp-plain: gated early-stop paired-leaf birthday search with orbit-canonical key and SHAKE256 (v15)

## Claim

For uniform `x in [0, r)`, input `Q = [x]P` for the fixed standard
BLS12-381 G1 (plain, no powers) generator `P`, the classical algorithm below succeeds
with probability at least `0.39015` over the uniform challenge and
fresh algorithm coins, with **expected** total work at most
`2^128.75` target-group-operation equivalents
(`C = 2000` scalar AArch64 instruction equivalents), including
the 39.02% run gate, preprocessing, collision-table zeroing,
routing, failed/aborted runs, verification and output. Peak memory
is at most `2^136.01` bytes. Preprocessing inside an opened run is
at most `2^120.35` units and is included in the
expected total. Nonuniform advice is 0 bytes. Worst-case work in an
opened run is at most `2^134.10` units under the
explicit probe caps and total-generated-leaf cap including redraw
waste below. Heuristics and their limitations are disclosed below.
Analytic claim, not practical execution; not frontier-competitive
(see Limitations).

v15: canonical representative + SHAKE256, generous scalar
pricing; hypercube routing, bounded queues, itemised 112/hop
(8580/leaf) with occupancy ldadds inline at enqueue/drain/
publish; probe 16/probe; zeroing 2.25/64B chunk; kernels at/
above executed count incl. call; captured exact-C verification
re-checked by `experiment.py`; every declared bound as written.

## Problem, orbits, and canonical key

Group order `r`, `log2(r) = 254.857089413047`. A leaf point is
`[a]P + [b]Q = [a + bx]P` with known coefficients `(a, b)`; an orbit
collision between leaves gives a linear equation for `x` (step 6).

6-fold automorphisms: negation and GLV
`(x, y) -> (beta x, y)`, `beta^3 = 1 mod p`, `beta != 1`, exponents
multiplied by `{+1, -1, +lambda, -lambda, +lambda^2, -lambda^2}`,
`lambda^3 = 1 mod r`. `N = (r - 1)/6`, `sqrt(N) = 2^126.136063`; folding by
explicit canonicalisation below, charged in full.

**Canonical representative.** Affine leaves, canonical field
representatives (kernel invariant): multiplication inputs/outputs
in `[0, p)`, so `x_rep` is canonical, not lazy. Key representative
is `min(x_rep, beta*x_rep mod p, beta^2*x_rep mod p)` in `[0, p)`.
Any automorphism image permutes these three (negation fixes x), so
the minimum depends only on the 6-fold orbit. Distinct orbits have
disjoint residue sets, hence distinct minima exactly: no algebraic
fiber/fiber-collision term. Only false collisions are hash
collisions, detected by regeneration/full comparison (step 5).

Cost, charged in full: `beta_rep` one kernel multiplication by a
fixed constant (M; Montgomery constant `beta*R mod p`, since
`(xR)(beta R)/R = beta x R`; normal form `beta`), `beta2_rep` by
`-(x_rep + beta_rep) mod p` canonical add/negate (exact at
`x_rep = 0`; 64 with margin), min-of-three two full-width
compare/select chains (64 with margin). Itemised M + 128, priced
960. No chunk tables, hence no table replication/construction cost.

**Standard hash.** SHAKE256 (FIPS 202) over the representative as
48 bytes little-endian canonical limbs, fixed length,
no length prefix/domain separator. Output 320 bits (40 bytes):
bits 0-130 slot index, 131-194 fingerprint, 195-256
extended key (step 5). Rate 1088 bits (136 bytes): input+padding
fits one block, exactly 1 Keccak-f[1600] permutation, 40-byte
squeeze needs none further. Scalar AArch64, **no SIMD/SHA3
extensions**: plain scalar Keccak on 25 64-bit lanes, generous
**8192/permutation** = 24 rounds x 320 + 512 state/round-constant
handling. Per round about 160 lane ops (theta 20+15+25, rho/pi 24,
chi 25x3=75, iota 1) + 160 loads/stores, moves, spills, loop
control (unoptimised scalar). Absorb/squeeze 256 (input load/XOR,
padding, 40-byte store, address advance, loop control, margin).
Total `8192 + 256 = 8448`/leaf. Same pricing for step-2 PRF (per
block, in preprocessing margin).

Heuristic: **SHAKE256 output uniform independent 320-bit
strings for distinct canonical representatives** (distinct
orbits have distinct representatives exactly; no fiber/raw-
coordinate assumption). `experiment.py` verifies invariance/
distinctness and probe-displacement/shard balance.

**Kernel/canonical invariant.** Multiplication is the
CIOS Montgomery multiplication (R = 2^384), final conditional subtraction, M = S = 768, above supplied executed count: fp_mont.s is 45 + 6 x 103-instruction loop body (branch included) + 72 incl. ret = 735 executed, 736 incl. call; static count 221 unused, not branchless (loop), no other library's measurement (not the 383 blst count behind C = 2000) claimed; squaring also 768, no discount. Inputs/output canonical: in `[0, p)`, exact
residue incl. final conditional subtraction in the priced count;
no lazy representative leaves the kernel. Evidence is supplied:
`verify_kernel.py` compiles/runs exact `fp_mont.c` on
edge cases (0, 1, p-2, p-1, incl. a = p-1, b = p-2) + random/
near-p inputs, asserting exact equality and output `< p` (not
mere congruence); `kernel-verification.txt` embeds that captured
run (22036 cases), compiler/Python versions, source/assembly
SHA256. `experiment.py` locates `fp_mont.c` via its own
directory (robust fallbacks), asserts SHA256 matches the embedded
constant/record when siblings are present (absence reported, not
a crash, if extracted alone), and checks a transliteration vs
big integers. Host run validates C semantics; AArch64 count
rests on supplied assembly + `kernel-analysis.md`. Canonical add/subtract in leaf
generation is charged in overhead at full width, flag-safe.
Generator/target conversion once in preprocessing (negligible,
in margin). No hand-assembly budget anywhere.

## Algorithm

1. **Gate.** Fresh 128-bit random value; open with probability
   `p_gate = 0.3902` (threshold on the 128-bit draw, so
   the opening probability equals `p_gate` up to a discretisation
   error below `2^-128`, absorbed in the success margin below),
   else abort before preprocessing.
2. **Run seed/coefficients.** On opening, draw a 256-bit seed.
   Step `(a_j, b_j)`, `j = 1..m`, `m = 2^20`, and midpoint
   `(a0, b0)` for attempt `c = 0, 1, ...` come from SHAKE256,
   fixed-width: 32-byte seed, 1-byte domain (`0x01` steps,
   `0x02` midpoints), index little-endian -- `j` uint32 + 1-byte
   step-attempt `u in {0, ..., 7}` (step 3), `c` uint128
   (below `2^108.5` here, step 4, high bytes
   zero). Two 64-byte outputs reduced mod `r` (bias about
   `2^-128` relative, negligible). Step redraws consume successive
   `u`, block redraws successive `c`: distinct specified inputs,
   `c` alone identifies the attempt, accepted or discarded.
   Regeneration exact: midpoints `(seed, 0x02, c)`, steps
   `(seed, 0x01, j, u_j)`, accepted `u_j` one byte/step in the
   broadcast replica (step 3). PRF cost at scalar SHAKE pricing:
   at most about `2^14`/block + at most `8 x 2^20` step
   derivations (step 3 cap), about `2^37` absolute, negligible vs
   preprocessing.
3. **Fixed random step set.** `T_j = [a_j]P + [b_j]Q` affine,
   fixed across blocks, not an arithmetic progression; each
   checked non-identity. Identity is possible (`a_j + b_j x = 0
   mod r`), so redraws are bounded, not open-ended: attempts
   `u = 0..7` in order, coefficients from `(seed, 0x01, j, u)`
   (distinct input/attempt); first non-identity accepted, `u_j`
   recorded; all 8 identity aborts the opened run before search
   (counted below). Identity probability/attempt `1/r` up to
   reduction bias, attempts PRF-independent: abort at most
   `m / r^8 = 2^20 / r^8`, negligible vs success margin; expected
   redraws below `2^20/r`. Worst-case construction at most
   `8 x 2^20` scalar-multiplication pairs (per-block midpoint
   bound below, under `2^46` instructions) + identity checks,
   inside preprocessing bound/margin; no uncapped loop. Recovery
   exact from `(seed, j, u_j)` (step 2). `2^73` generator nodes,
   co-located with home nodes (step 5), blocks round-robin by
   counter; each holds a full step-set replica (`2^20` affine
   points, under `2^27` bytes/node, in the non-table half of its
   64-bit space). Construction once (at most `8 x 2^20` pairs
   incl. redraws, under `2^46`); representations + one-byte `u_j`
   broadcast to all generators: under `2^100` bytes at 1
   instruction-equivalent/8 bytes, negligible vs zeroing, in
   preprocessing margin. Aggregate replica storage negligible vs
   the `2^136`-byte table.
4. **Blocks, redraws, total-generated cap.** `K = 2m + 1 =
   2097153`. Attempt `c`: midpoint `R = [a0]P + [b0]Q` affine,
   leaves `R`, `R +/- T_j` (`K` leaves, coefficients
   `(a0 +/- a_j, b0 +/- b_j)`). Paired batch inversion:
   denominators `d_j = x_Tj - x_R` batch-inverted (3M/denominator,
   one Fermat inversion/block, at most about 762 kernel ops,
   under 0.3/leaf at priced kernel count, in preprocessing-line
   margin); numerators `y_Tj - y_R`, `-y_Tj - y_R` share the
   denominator: per pair 3M inversion + 2M slopes + 2S squares =
   1.5M + 1M + 1S/leaf plus ledger overhead. Identity midpoint or
   any zero denominator (`R = +/- T_j`, identity leaf) discards
   the attempt; next attempt uses `c + 1`; over 8 discarded in a
   row aborts the opened run.

   Cap is on **total generated leaves incl. redraw waste**, not
   accepted leaves: `c < A_max = floor(5 sqrt(N) /
   K)`, about `2^107.458` attempts, round-robin to
   generators; none starts `c >= A_max`, so no global counter
   communication and in-flight attempts are counted by counter.
   Total generated at most `L_cap = K * A_max <= 5
   sqrt(N)`, about `2^128.458`; abort when the
   range is exhausted without a verified collision. Worst case
   charges every generated leaf (discarded included) at full
   per-leaf worst-case cost; midpoints at most `A_max`, so redraw
   waste cannot multiply worst case/counter range. Success loss
   negligible: discard only if midpoint is identity or `+/- T_j`,
   probability at most `K/r`/attempt (up to coefficient bias);
   union bound over `A_max` attempts: any redraw (hence 8-in-a-row
   cap or accepted leaves materially below `L_cap`) below
   `2^-110`; floor removes fewer than `K` leaves. Expected redraw
   waste negligible vs ledger.
5. **Sharded collision table.** `2^131` slots x 32 bytes
   (`2^136` bytes) over `2^73` home nodes x `2^58` slots. Index =
   `H` bits 0-130: top 73 bits home node, low 58 slot in node.
   Per-node table `2^58 x 32 = 2^63` bytes, half its 64-bit local
   space (rest: code, queues, replicas, buffers; no address
   beyond 64 bits). Slot: 8-byte fingerprint (`H` bits 131-194)
   + 24-byte identifier field: counter `c` (108
   bits; `c < A_max`, about `2^107.458` attempts
   incl. redraws under step 4's cap, so it fits with redraw
   consumption counted, no extra factor), within-block offset
   (22 bits, `2m + 1 = 2097153` leaves), 62 spare bits =
   extended key `H` bits 195-256; identifier + key
   = 130 + 62 = 192 bits exactly. Full point
   never stored. Empty slot = all-zero record (zeroing below); a
   leaf whose record would be all-zero (only counter/offset zero
   with zero fingerprint/key, probability below `2^-110`) is
   discarded, counted toward the cap, never inserted, so
   occupancy is unambiguous. Each home node probes/inserts
   serially per shard, one descriptor at a time in dequeue order,
   completing probe + slot write before the next: no concurrent
   inserts, linear-probing invariant holds, no lost updates/
   double-claimed slots. Serialisation affects elapsed time only,
   not charged instructions/leaf.

   Routing mechanism (concrete; charged 8580 instructions per leaf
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
   plus 73 waiter lists of 256 x 8 bytes is under `2^21.3`
   bytes of queue storage per node, counted in
   peak memory below). Queue metadata layout is fixed so the
   paired loads in the per-hop sequence are single instructions:
   each inbound ring's head and tail indices are adjacent words
   (one `ldp`), and each outbound ring's tail index and credit
   count are adjacent words (one `ldp`). Each ring also has an
   explicit occupancy count (0..256): empty iff 0, full iff
   256 (head/tail coincide in both states), maintained by
   atomic `ldadd` (FEAT_LSE) inline at each operation, in
   execution order: outbound +1 at enqueue (27), inbound -1
   immediately after the inbound-head store (31), before the
   flush test; receiver inbound +1 before tail publication/
   doorbell (76); outbound -1 at transport drain (84).
   Credits guarantee publish only below 256.
   Flow control is
   credit-based per link: the receiver initially grants 256
   credits (its inbound ring capacity); the sender may enqueue a
   descriptor on a link only while holding a credit for it,
   decrementing per descriptor; the receiver returns credits in
   batches of 64 as it drains its inbound ring, and additionally
   flushes any partial batch (fewer than 64 owed credits) whenever
   its inbound ring becomes empty, so credits can never be
   stranded in a partial batch while the sender is blocked; a
   flush is one credit return, charged worst-case in the
   per-hop sequence below, steps (85)-(112), at most once per
   descriptor drained per hop, hence at most 73 times per
   routed leaf; not amortised into coordination. A full-batch
   (64-credit) return uses the same path: at most one return
   -- full-batch or partial flush, never both, since a full
   batch resets the owed counter to zero -- per descriptor
   drained per hop, charged every hop whether or not sent.
   Credit returns use a **cumulative monotonic mailbox** per
   link, not a per-message count that could be overwritten:
   the producer (receiver of data) keeps a local 64-bit total
   `cum_returned` of all credits ever returned on the link;
   each return adds its flush count to that total and
   release-stores the new total into the sender's mailbox word
   for the link, then rings a doorbell. The consumer (sender)
   keeps `last_seen`; on service it acquire-loads the mailbox
   total, computes `diff = cum - last_seen`, adds exactly
   `diff` to its credit count, and sets `last_seen = cum`.
   Overwriting an unconsumed value is harmless: the newer
   total subsumes earlier returns and diffs telescope, so
   each credit is accounted exactly once (repeat service:
   diff 0). No acknowledgement is needed; monotonicity is
   the reliability mechanism. Totals/diffs are modulo
   `2^64`, exact since the true diff is at most the 256
   outstanding credits. Doorbell coalescing is likewise
   harmless: one service consumes the whole diff. If an outbound
   queue is full or credits are exhausted the descriptor waits in
   its current ring (backpressure); no descriptor is ever stored
   outside these fixed rings, so total in-flight descriptors are
   at most `2^73 x 146 x 256 < 2^94.2` and queue memory is
   bounded, not merely expected. There is no per-leaf
   acknowledgement: credit return is the acknowledgement, and the
   destination home node frees the descriptor after probe/insert
   and returns its final credit the same way.

   Service is event-driven with bounded wakeups; nothing polls.
   Each outbound link's service (forwarding attempts, credit
   dispatcher and transport drain for that link) is serial: at
   most one of those activities for a given link executes at a
   time, so queue metadata loaded by a sequence cannot change
   underneath it before its stores complete. Credit check,
   parking, dispatch and resumption are specified concretely and
   charged in the per-hop sequence below, steps (43)-(70), as a
   worst case, not an amortisation. A register `reserved` records
   whether the descriptor being forwarded already holds a credit
   reserved (and already debited) by the dispatcher: it is 0 on
   the normal entry (step (1)) and 1 on the resumed entry
   (step (62)). The credit check (steps (18)-(20)) happens before
   any dequeue, copy or queue mutation: if no credit is held for
   the selected link, the descriptor is not dequeued -- it stays
   at the head of its inbound ring, which is not serviced again
   until the descriptor is dispatched and dequeued -- and no
   prefix work is discarded: the only work done is the
   address/link computation (steps (1)-(17)), charged once in
   the 42-step forwarding sequence whether the descriptor parks
   or not, and not repeated on resumption because the computed
   link, the inbound-ring identity and the inbound head index are
   packed into the waiter entry (steps (43)-(52)).

   Each outbound link has a fixed waiter list (a bounded array of
   256 eight-byte entries, counted in queue memory). At most one
   waiter per inbound ring can exist on any waiter list, because
   a parked descriptor remains at its inbound ring's head and
   that ring is not serviced again until dispatch dequeues it;
   with 73 inbound rings the waiter count per link is therefore
   at most 73, strictly below the 256-entry capacity, so the
   capacity bound is enforced by construction and an append can
   never overflow. A parked descriptor executes no instructions
   and is not re-examined until dispatched. When a credit batch
   (64 credits, or a partial-batch flush as above) returns for a
   link, the consumer first adds the mailbox diff to the link
   credit count (steps (98)-(106) of the per-hop sequence,
   charged worst-case once per descriptor per hop as above;
   `batch_remaining` is initialised to that diff, at most 256,
   not merely one batch of 64, since several returns may have
   accumulated in the cumulative total), and the dispatcher
   then walks that link's
   waiter list in order, dispatching at most as many waiters as
   credits in the consumed diff (a `batch_remaining` register
   initialised to the diff, decremented at step (68)
   per dispatch, so the dispatcher never dispatches a waiter
   without a credit to reserve). For each dispatched waiter the
   dispatcher unpacks the waiter entry, recomputes the outbound
   ring address, **reloads the current outbound tail index and
   credit count** (step (59), so a tail advanced by other
   descriptors while this one was parked is never used stale),
   debits exactly one credit by an explicit load/subtract/store
   (steps (59)-(61)), sets `reserved = 1` (step (62)), restores
   the inbound slot address from the packed ring identity and
   head index (steps (63)-(64)), advances the waiter-list head
   (steps (65)-(67)), and branches to the enqueue continuation
   at step (21) (steps (68)-(70)). The resumed continuation
   therefore enqueues at the freshly loaded tail, and the credit
   is debited **exactly once** in total: the `credit` register
   holds the count `C` loaded at step (18) (normal path) or
   step (59) (resumed path), and on **both** paths steps
   (32)-(35) select and store `credit_dec = C - 1`. On the
   normal path (`reserved = 0`) that store performs the single
   debit. On the resumed path the dispatcher already stored
   `C - 1` at step (61), so the step (35) store of the same
   `credit_dec = C - 1` value is idempotent: it neither debits
   a second time nor restores the pre-debit count `C` still
   held in the `credit` register.
   Because the credit is reserved and debited at dispatch, a
   resumed descriptor cannot park a second time on the same hop.
   Hence each descriptor parks at most once and resumes at most
   once per hop, at most 73 parks and 73 resumes per leaf, and
   the full park-plus-dispatch/resume cost (28 instructions,
   steps (43)-(70)) is charged for every hop in the 112/hop bound
   whether or not parking occurs. Waiters for different outbound
   links sit on different waiter lists, so a credit return for
   one link never scans or wakes waiters of another; total
   dispatch work per mailbox service is at most 256 resumes, each
   charged to the resumed descriptor. No polling, no repeated
   prefix execution, and no unbounded waiter scan occurs
   anywhere in this mechanism.
   Per-hop forwarding sequence, itemised as a scalar sequence
   with no fused steps (112 instructions: steps (1)-(42)
   forwarding/enqueue incl. inline occupancy ldadds (27)/(31),
   steps (43)-(52) credit park worst case,
   steps (53)-(70) dispatcher/resume worst case, steps (71)-(84)
   link transport incl. inline occupancy ldadds (76)/(84),
   steps (85)-(106)
   cumulative-mailbox credit return (flush decision, producer
   cumulative release-store, consumer diff accounting) worst
   case once per descriptor per hop, steps (107)-(110)
   dispatcher loop-return re-test worst case, steps
   (111)-(112) margin; current node address in
   two registers `cur_lo` and `cur_hi`, the latter holding only
   the 9 high address bits; destination address in the descriptor
   header words 0-1, with flags in word 1 bits 9-16):
   (1) `mov reserved, xzr` (normal entry: no reserved credit;
   the resumed entry instead arrives at step (21) with
   `reserved = 1` set at step (62)); (2) `ldp` inbound head/tail
   indices; (3) `madd` inbound slot address from head index;
   (4) `ldp` descriptor words 0-1 (`dest_lo` and word 1);
   (5) `and dest_hi, word1, #0x1ff`, masking the flags field and
   the zero padding out of word 1 before any address use, so
   nonzero flags can never contaminate the destination high
   word; (6) `eor xor_lo, dest_lo, cur_lo`; (7) `eor xor_hi,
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
   `cur_hi` are 9-bit values after step (5), and the high word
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
   (5) masks word 1 to `dest_hi = 1`; steps (6)-(8) give
   `xor_lo = 0`, `xor_hi = 1`, `arrival = 1`, so step (9) does
   not divert; step (10) compares `xor_lo = 0`, so `ne` is
   clear; step (11) therefore scans `xor_hi`; steps (12)-(13)
   give `bitpos = 0`; step (14) gives 64; step (15) selects
   `bitpos_plus64` because `ne` is clear: link 64, exactly the
   differing address bit. With flags nonzero but destination equal to the
   current address, step (5) removes the flags, both XOR words
   are zero, and step (9) correctly detects arrival.
   (16) `madd` link queue offset (link number times fixed queue
   stride); (17) `add` node queue base, forming the outbound
   ring address; (18) `ldp` outbound tail index and credit
   count; (19) `cmp` credit count against 1; (20) branch to the
   park sequence (43)-(52) if credit is below 1 (the descriptor
   stays at the head of its inbound ring, undequeued; this check
   is not repeated until the dispatcher resumes it, below).
   Enqueue continuation, entered either from step (20) with
   `reserved = 0` and tail/credit loaded at step (18), or from
   step (70) with `reserved = 1` and tail/credit freshly
   reloaded at step (59): (21) `madd` outbound slot address
   from the tail index in register (never a stale tail: on the
   resumed path the tail was reloaded at step (59) after any
   advancement by other descriptors during the park, and
   per-link serial service prevents further change before
   step (26)); (22) `LD64B` load the 64-byte descriptor from the
   inbound slot; (23) `ST64B` store it to the outbound slot;
   (24) `add` outbound tail plus one; (25) `and` mask outbound
   tail into the ring (256 slots, power of two, charged every
   hop); (26) `str` outbound tail; (27) `ldadd` +1 on the
   outbound ring's occupancy, inline at enqueue, before any
   transport drain can read it; (28) `add` inbound head plus
   one (draining the inbound ring is charged explicitly,
   separately from the outbound enqueue); (29) `and` mask
   inbound head; (30) `str` inbound head; (31) `ldadd` -1 on
   this inbound ring's occupancy, immediately after the
   inbound-head store and before the flush test at (85)-(88),
   so a ring drained to empty reads occupancy 0 there;
   (32) `sub credit_dec,
   credit, #1`, where the `credit` register holds the count `C`
   loaded at step (18) on the normal path or step (59) on the
   resumed path, so `credit_dec = C - 1` on both paths;
   (33) `cmp reserved, #0`; (34) `csel credit_next, credit_dec,
   credit_dec, eq` -- `credit_dec` is selected on **both**
   paths: if `reserved = 0` (normal path, `eq` set) storing it
   performs this hop's single credit debit; if `reserved = 1`
   (resumed path, `eq` clear) it is the same `C - 1` value the
   dispatcher already stored at step (61), so storing it again
   is idempotent and neither debits a second time nor restores
   the pre-debit count `C` held in the `credit` register;
   (35) `str credit_next`; (36) `ldr` upstream credit-return
   batch counter (credits owed to the previous hop for draining
   this inbound ring); (37) `add` batch counter plus one;
   (38) `cmp` batch counter against 64; (39) `csel batch_next,
   xzr, batch, eq`, resetting the counter to zero exactly when
   it reaches 64 and otherwise keeping the incremented value
   (the counter increments by one and resets at 64, so it never
   exceeds 64);    (40) `str batch_next`; (41) branch on `eq` to step (92)
   with `flush_count = 64` in register when the counter
   reached 64 (full-batch return, skipping the partial-flush
   test at steps (85)-(91), which would otherwise select a
   zero count since the owed counter was just reset), else
   fall through to steps (85)-(91), which test for a
   partial-batch flush on ring-empty; either way at most one credit return
   is produced per descriptor drained per hop, and steps
   (85)-(112) are charged worst-case every hop, not amortised
   and not covered by the coordination allowance; (42) margin for
   flag/pointer housekeeping.
   Forwarding/enqueue subtotal 42.
   Credit park worst case, every hop (at most one park/descriptor/
   hop by reservation; descriptor stays at its inbound head, ring
   unserviced until dispatch, so at most one waiter/ring, at most
   73/link, below 256 capacity): waiter entry is one packed word
   (ring identity bits 0-6, head index bits 8-15, link bits
   16-22, rest zero): (43) `lsl packed, head, #8`; (44) `orr
   packed, packed, ring_id`; (45) `orr packed, packed, link, lsl
   #16` (one instruction); (46) `madd` waiter slot from waiter
   tail; (47) `str` packed entry; (48) `add` waiter tail +1;
   (49) `and` mask waiter tail (256-entry list); (50) `str`
   waiter tail; (51) park branch/return to event wait (descriptor
   stays in inbound ring); (52) margin. Park subtotal 10.
   Dispatcher/resume worst case, charged every hop (at most one
   resume per descriptor per hop; executed by the dispatcher on
   credit-batch return, at most `batch_remaining` times per
   batch, each charged to the resumed descriptor): (53) `ldr`
   waiter entry at the waiter-list head; (54) `and ring_id,
   entry, #0x7f`, unpacking the inbound-ring identity;
   (55) `ubfx head, entry, #8, #8`, unpacking the inbound head
   index; (56) `ubfx link, entry, #16, #7`, unpacking the
   computed link (steps (1)-(17) are not repeated); (57) `madd`
   link queue offset from the unpacked link; (58) `add` node
   queue base, forming the outbound ring address; (59) `ldp`
   outbound tail index and credit count, **freshly reloaded at
   dispatch** -- any tail advancement by other descriptors
   while this descriptor was parked is reflected here, so the
   continuation at step (21) enqueues at the current tail and
   cannot overwrite an occupied slot; (60) `sub credit_dec,
   credit, #1`; (61) `str credit_dec` -- the dispatcher's
   explicit load/subtract/store debit of the one reserved
   credit, counted as three separate scalar instructions
   (59), (60), (61), no store performing arithmetic implicitly;
   (62) `mov reserved, #1`, marking the continuation; steps
   (32)-(35) then recompute and re-store `credit_dec = C - 1`
   from the `credit` register's pre-debit load `C`, exactly the
   value stored here at step (61), so the resumed store is
   idempotent and the credit is debited exactly once; (63) `madd` inbound ring base from the
   unpacked ring identity (fixed ring stride); (64) `madd`
   inbound slot address from the unpacked head index, restoring
   the continuation's inbound slot; (65) `add` waiter head plus
   one; (66) `and` mask waiter head into the 256-entry list;
   (67) `str` waiter head; (68) `sub batch_remaining,
   batch_remaining, #1`; (69) `cmp batch_remaining, #0`;
   (70) branch to the enqueue continuation at step (21) with
   `reserved = 1`, fresh tail/credit in registers, and restored
   inbound slot address. The compare at step (69) does **not**
   implement the dispatcher loop repetition test: the
   continuation overwrites the condition flags (steps (33) and
   (38) among others), so after the continuation, transport and
   credit-return sequence complete, the dispatcher loop return
   at steps (107)-(110) re-loads and re-tests both
   `batch_remaining` and waiter-list emptiness from memory
   before repeating from step (53); that re-test is charged
   worst-case every hop at steps (107)-(110), not covered by the
   coordination allowance. At most as many waiters are
   dispatched as credits returned, and every dispatched waiter
   is guaranteed the credit debited at steps (60)-(61).
   Dispatcher/resume subtotal 18.
   Link transport, every hop (outbound drain and receiver-inbound
   publish are explicit charged procedures, not assumed fabric):
   (71) `ldp` outbound head/tail; (72) `madd` outbound slot from
   head; (73) `LD64B` descriptor from outbound slot; (74) `madd`
   receiver inbound slot from receiver tail (ring base a fixed
   per-link machine-model constant); (75) `ST64B` remote store
   into receiver inbound slot; (76) `ldadd` +1 on the receiver
   inbound ring's occupancy, inline at publish, before tail
   publication/doorbell, so receiver service can never drain
   (and decrement) before the increment; (77) `add` receiver tail +1;
   (78) `and` mask receiver tail (256-slot ring); (79) `stlr`
   release-publish receiver tail (descriptor at (75) visible
   first); (80) `str` arrival doorbell for receiver link service;
   (81) `add` outbound head +1; (82) `and` mask outbound head;
   (83) `str` outbound head; (84) `ldadd` -1 on the outbound
   ring's occupancy, inline at transport drain.
   Transport subtotal 14.
   Cumulative-mailbox credit return, worst-case every hop
   (at most one return/descriptor drained/hop -- full-batch at
   64 owed or partial on ring-empty, never both, as a full batch
   resets owed at (39) -- hence at most 73/leaf; full sequence
   charged whether or not a return is produced, zero-count a
   no-op): flush decision (85) `ldp` inbound head/occupancy
   (fresh after drain (28)-(30) and inline occupancy decrement (31)); (86) `cmp` occupancy vs 0
   (`eq` iff empty, by the explicit occupancy count, not
   head/tail coincidence); (87) `ldr` owed counter; (88) `ccmp`
   owed vs 0, preset flags `0100` (Z set) on the not-empty
   path, so `ne` iff ring empty **and** owed nonzero
   (partial-flush condition; full batches skip (85)-(91) via
   (41) to (92) with `flush_count = 64`, so selection cannot
   overwrite it); (89) `csel flush_count, owed, xzr, ne`;
   (90) `csel owed_next, xzr, owed, ne` (clear owed exactly when
   flushing); (91) `str owed_next`. Producer (data receiver,
   previous hop's credits): (92) `ldr cum_returned` local
   cumulative total for this link; (93) `add cum_next,
   cum_returned, flush_count`; (94) `str cum_next` local total;
   (95) `stlr cum_next` release-store into the sender's mailbox
   word for this link (overwriting any unconsumed earlier
   total, which the new total subsumes); (96) `str` doorbell
   for sender link service. Consumer (sender, on doorbell;
   charged worst-case every hop): (97) `ldar cum_mailbox`
   acquire-load mailbox total; (98) `ldr last_seen`; (99) `sub
   diff, cum_mailbox, last_seen` (modulo `2^64`, exact as the
   true diff is at most 256 outstanding credits); (100) `cmp
   diff, #0`; (101) `ldr` outbound credit count; (102) `add
   credit_next, credit, diff`; (103) `str credit_next`;
   (104) `str last_seen, cum_mailbox` (each returned credit is
   now accounted exactly once; a repeated service computes
   diff 0 at (99) and adds nothing at (102)); (105) `mov
   batch_remaining, diff`; (106) branch to dispatcher entry
   (53)-(70) if diff nonzero (at most `diff` waiters, each
   charged to the resumed descriptor), else return.
   Credit-return subtotal 22, none amortised. Exactly-once:
   monotone totals and telescoping diffs lose nothing to
   overwrite, duplicate nothing on re-service/coalescing;
   outstanding + held + owed credits sum to 256 per link.
   Dispatcher loop return, worst-case every hop (re-tested from
   memory after each continuation overwrites step (69)'s flags):
   (107) `ldp` waiter head/tail; (108) `cmp` waiter head vs tail
   (`ne` iff waiters remain); (109) `ccmp batch_remaining` vs 0,
   preset flags `0100` (Z set) on the no-waiters path
   (`batch_remaining` in a callee-saved register preserved by the
   continuation/transport/flush, which use caller-saved registers
   only, so it is the count decremented at (68); flags are fresh
   from (108)-(109)), so `ne` iff waiters remain **and**
   `batch_remaining` nonzero; (110) branch on `ne` to step (53),
   else return. Loop-return subtotal 4. (111)-(112) margin for
   occupancy/doorbell housekeeping. Occupancy ldadds are inline
   in execution order -- outbound +1 at enqueue (27), inbound
   -1 immediately after the inbound-head store (31), receiver
   inbound +1 before tail publication/doorbell (76), outbound
   -1 at transport drain (84) -- never deferred past the test
   or service that reads them; empty iff occupancy 0 and full
   iff 256 at all times, so the ring-empty test at (86) and
   the capacity bound are exact, with no head/tail ambiguity.
   The receiver's arrival event invokes link service once per
   published descriptor (doorbell (80)); coalescing only if
   service then drains to empty, so nothing is stranded and no
   wakeup work arises beyond the charged per-descriptor
   sequences. Total 42 + 10 + 18 + 14 + 22 + 4 + 2 = 112/hop,
   at most 73 hops = 8176.
   The experiment simulates forwarding (masking, both-word
   arrival, scan, +64; random/bit-64/flags/arrival cases,
   delivery in Hamming distance) and the queue/credit
   mechanism as specified (parked at inbound head, one
   waiter/ring, capacity, exactly-once debit, fresh tail,
   ring-empty flush, cumulative-mailbox returns with delayed/
   overwritten writes and exactly-once diff accounting) on a
   small hypercube, asserting delivery and the park/debit bounds.

   Per-leaf routing charge (summed over source/intermediate/
   destination): source 64 (descriptor formation 28: packing the
   exact layout -- destination words 0-1, flags word 1 bits 9-16,
   low 58 index bits word 2, fingerprint word 3, identifier/
   extended key words 4-6, zero padding word 7 and stated zero
   bits; destination extraction (top 73 index bits, stored once)
   6; outbound queue-base 4; tail/credit load, credit check, park
   branch 4; outbound slot address 2; descriptor store 2; tail
   advance/mask/store 4; credit decrement/store 4; wakeup
   signalling amortised 4; miscellany incl. outbound occupancy `ldadd` +1 at source enqueue 6); per-hop 112 x 73 = 8176;
   destination 84 (head/tail `ldp`, slot `madd`, header `ldp`,
   word-1 mask, flags `ubfx`: 5; index reconstruction incl.
   word 2 load 6; extraction words 3-6: 8; head advance 3;
   owed counter 3; mailbox return (85)-(106) 22 + loop-return
   4 + margin 2 + inline inbound occupancy `ldadd` -1 at
   final drain 1, charged once, not amortised; handoff 8;
   free/housekeeping 8; margin 14);
   early-stop/coordination 128 (stop flood, wakeups, block
   assignment, stop-flag checks; credit returns charged per hop
   and at destination, not here); margin 128. Total
   64 + 8176 + 84 + 128 + 128 = 8580. This is an implementation
   budget for the mechanism as described; 8580/leaf is itself
   a declared bound.

   Early-stop: stop token floods a hypercube spanning tree
   (`2^73 - 1` edges, 64-byte message/edge, at most 128
   instructions/message, under `2^80` total, covered by the
   128/leaf coordination allowance) on a separate priority
   control ring per link, serviced before data queues and
   before a generator starts a block. Machine-model control
   latency at most 1024 instruction-times/hop reaches all
   nodes within `73 x 1024 < 2^17` instruction-times, far
   less than one block's local work, so no generator finishes
   its block and starts another first; generators also check
   the flag before each block. Overshoot is at most in-flight
   descriptors (under `2^94.2`) plus one in-progress block per
   generator (`2^73 x 2^21 = 2^94` leaves), negligible vs the cap
   (in-flight attempts already counted, step 4) and already
   charged per leaf. Queue/coordination work is bounded: each
   descriptor costs at most 8580 routing instructions, queues
   cannot grow, wakeups are bounded, stop flood is fixed under
   `2^80`.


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
   gives `a_i + b_i x = g (a_j + b_j x) mod r`; try all `g`,
   solve, verify `[x]P = Q` before output. If degenerate
   (`b_i - g b_j = 0 mod r` for the matching `g`), insert the new
   leaf and continue (no abort); degeneracy needs an exact PRF-
   coefficient relation, probability about `1/r` per collision,
   success loss about `1/r` (negligible-loss accounting below).
   False collisions are only SHAKE256 collisions: distinct
   orbits have distinct representatives exactly, so a key match
   with differing representatives is detected by regeneration/
   full comparison, then inserted and continued; cost negligible,
   success loss in the gate margin. Every loop is finitely
   capped: step redraws 8/step then abort (step 3); block
   redraws inside the total-generated cap, 8 discarded in a row
   aborting (step 4); probing 4096 then abort, regenerations
   `2^20` then abort (step 5); degenerate/hash collisions
   insert-and-continue within the leaf cap. Scalar multiplication,
   Fermat inversion and canonicalisation are fixed-length. Hence
   finite preprocessing/worst-case bounds, no unbounded rejection
   sampling.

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
| Hypercube routing to home node (worst-case hops, itemised step 5) | 8580 |
| Table probe sequence at home node, expected (16/probe itemised step 5, at most about 2 probes, including slot-write allowance) | 32 |
| Preprocessing and midpoint generation amortised | 48 |
| **Total per leaf** | **20948.0** |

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
0.126 bits. SHAKE256 pricing is the
generous scalar itemisation above (8192/permutation), the same
pricing accepted in our GT v7 package, and is the dominant per-leaf
cost by design; the claim does not also cover a doubling of that
already-generous allowance. Kernel and routing repricing effects
are small by comparison, computed at this track's per-leaf total:
kernel uses are 3456.0 instructions/leaf
(1.5M batch inversion + 1M slope + 1S slope square, plus 1M beta constant multiplication in canonicalisation),
so doubling the kernel count M adds
`log2((20948.0 + 3456.0)/20948.0) = 0.220`
bits, and doubling routing adds
`log2((20948.0 + 8580)/20948.0) = 0.495`
bits.

Expected total work:

```
E[work] = 2^125.236 leaves * 20948.0 instructions / 2000
        = 2^128.624 units
        <= 2^128.75 units   (claimed)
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
`2^133.892`). The claimed score is expected work
with the gate and early stopping, matching the accounting
convention of gated frontier submissions; the worst-case figure is
stated for readers who require it.

## Memory and advice

Peak memory is the `2^136`-byte sharded table (`2^73` home nodes x
`2^63` table bytes, half of each node's 64-bit local space), plus
bounded routing queues (146 fixed rings of 256 x 64 bytes plus
73 waiter lists of 256 x 8 bytes per node, under `2^21.3` bytes
per node, under `2^94.3` bytes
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
   routing charged at 8580 instructions/leaf at worst-case hop
   count (step 5, itemised scalar sequence at 112 instructions/hop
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
   accepted entry 126.2225 and published awaiting-review best 107.961605 (STNFS) on this track, below this claim. This submission
   does not beat the accepted score; it is a self-contained generic
   baseline whose ingredients are paired-leaf batch inversion,
   orbit canonicalisation, the clustering analysis above, and
   generous standard-hash/routing pricing, intended as an
   acceptance-oriented reference package.

## Verification

`experiment.py` (standard library only, deterministic, seconds)
checks: kernel-algorithm transliteration vs Python big integers on
edge/random canonical inputs (exact equality, output `< p`);
full-size canonical-representative/SHAKE256 invariance across each
orbit and distinctness for distinct random orbits; dangerous-set
sizes per channel; block simulation vs the derived clustering
model at a non-saturated point (B = 4 blocks of K = 17 toy leaves (L = 68) at a non-saturated point: derived model 0.685, halved-exponent model 0.500, independent-leaf model 0.750), asserting the
rate is within 0.04 of the derived model and closer to it than to
the alternative(s); SHAKE256 keys in an actual linear-probing
table at load 0.25 (mean displacement, shard balance vs uniform
hash); packed 64-byte descriptor encode/decode at production
widths (1004 cases incl. all-maximum fields; exact round-trip,
destination = top 73 slot-index bits, zero padding); forwarding
rule (flags masked before XOR, arrival iff both XOR words zero,
lowest differing bit, explicit conditional +64) on random pairs
plus bit-64/nonzero-flags/arrival cases, delivery in exactly
Hamming-distance hops, at most 73; kernel-source SHA256 tie-in:
`fp_mont.c` located via the experiment's own directory
with fallbacks, and when present its SHA256 asserted equal to the
embedded constant and `kernel-verification.txt` (if extracted
alone, absence is reported in JSON, not a crash, and other checks
complete); and score recomputation
(`128.624 < 128.75`).
`verify_kernel.py` compiles/runs the exact supplied C kernel
(exact equality, canonical output); `kernel-verification.txt`
embeds that captured run (22036 cases), compiler/Python versions
and source/assembly SHA256. Neither validates production
heuristics or assembly counts beyond the supplied assembly and
count method in `kernel-analysis.md`.
