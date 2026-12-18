# bls12-381-g1-ecdlp-plain: gated early-stop paired-leaf birthday search with orbit-canonical key and TurboSHAKE256 (v17)

## Claim

For uniform `x in [0, r)`, input `Q = [x]P` for the fixed standard
BLS12-381 G1 (plain, no powers) generator `P`, the classical algorithm below succeeds
with probability at least `0.39015` over the uniform challenge and
fresh algorithm coins, with **expected** total work at most
`2^128.50` target-group-operation equivalents
(`C = 2000` scalar AArch64 instruction equivalents), including
the 39.02% run gate, preprocessing, collision-table zeroing,
routing, failed/aborted runs, verification and output. Peak memory
is at most `2^136.01` bytes. Preprocessing inside an opened run is
at most `2^120.35` units and is included in the
expected total. Nonuniform advice is 0 bytes. Worst-case work in an
opened run is at most `2^133.95` units under the
explicit probe caps and total-generated-leaf cap including redraw
waste below. Heuristics and their limitations are disclosed below.
Analytic claim, not practical execution.

v17: canonical rep + TurboSHAKE256 leaf hash; routing 121/hop (9243/leaf).

## Problem, orbits, and canonical key

Group order `r`, `log2(r) = 254.857089413047`. Leaf `[a]P+[b]Q`
with known `(a,b)`; orbit collision gives equation for `x`.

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

**Leaf key hash: TurboSHAKE256 (RFC 9861).** Over the
representative as 48 bytes little-endian canonical
limbs, fixed length, no length prefix; domain byte `D = 0x1F`
(RFC 9861 default, suffix `1111`, pad10*1). Keccak-p[1600,12]
(last 12 of 24 Keccak-f[1600] rounds, RC[12..23]), rate 1088
bits (136 bytes), capacity 512 bits: the accepted v16 SHAKE256
sponge with round count halved, nothing else changed. Output
320 bits: bits 0-130 slot index, 131-194 fingerprint,
195-256 extended key (step 5). Input+padding fits
one rate block (exactly 1 permutation); 40-byte squeeze needs
none further. Scalar AArch64, **no SIMD/SHA3 extensions**,
25 64-bit lanes, priced by the accepted itemisation, round term halved:
**4352/permutation** = 12 x 320 + 512 state/round-constant
handling (v16: 24 x 320 + 512 = 8192; per round ~160 lane ops
-- theta 20+15+25, rho/pi 24, chi 75, iota 1 -- + 160
loads/stores, moves, spills, loop control). Absorb/squeeze 256
unchanged (load/XOR, `D` byte at offset 48,
40-byte store, addressing, margin). Total `4352 + 256 =
4608`/leaf. Step-2 coefficient PRF is **not** TurboSHAKE: it
remains SHAKE256 (FIPS 202, 24 rounds), domain bytes
`0x01`/`0x02` (step 2), priced in preprocessing; distinct
constructions, no output reuse.
Status, honestly: RFC 9861 (Oct 2025, CFRG/IRTF) is
**Informational -- not Internet Standards Track, not
FIPS/NIST**; a CFRG-consensus reference on FIPS 202
definitions, claiming SHAKE256's 256-bit strength at capacity
512. Reduced-round caveat: assurance rests on 12-round
cryptanalysis (2023 TurboSHAKE note: best collision ~6 rounds,
preimage ~4, distinguisher ~9, as of that date, not a current
claim). Capacity 512, not 256: the query count `q` is at most
the opened-run total-generated cap `L_cap <=
2^128.458` (step 4; expected opened-run and cold
counts are lower), so the generic bound `q^2/2^(c+1)` is at
most `2^-256.08` at `c = 512`, while at
`c = 256` it is order 1 or larger and gives no useful bound. Heuristic restated: **TurboSHAKE256 (D = 0x1F)
output uniform independent** for distinct representatives
(distinct orbits, distinct reps exactly), replacing the v16
SHAKE256 heuristic; no other heuristic changes. Experiment
implements TurboSHAKE256, verifies RFC 9861 vectors, reruns
hash/probe/routing checks with it.

**Kernel/canonical invariant.** Multiplication is the
CIOS Montgomery multiplication (R = 2^384), final conditional subtraction, M = S = 768, above supplied executed count: fp_mont.s is 45 + 6 x 103-instruction loop body (branch included) + 72 incl. ret = 735 executed, 736 incl. call; static instruction-line count 220 (= 45 + 103 + 72, function label and directives excluded) unused, not branchless (loop), no other library's measurement (not the 383 blst count behind C = 2000) claimed; squaring also 768, no discount. Inputs/output canonical: in `[0, p)`, exact
residue incl. final conditional subtraction in the priced count;
no lazy representative leaves the kernel. Evidence is supplied:
`verify_kernel.py` compiles/runs exact `fp_mont.c` on
edge cases (0, 1, p-2, p-1, incl. a = p-1, b = p-2) + random/
near-p inputs, asserting exact equality and output `< p` (not
mere congruence); `kernel-verification.txt` embeds that captured
run (22036 cases), compiler/Python versions, source/assembly
SHA256. `experiment.py` locates `fp_mont.c` via its own
directory (fallbacks), asserts SHA256 vs embedded constant/
record when siblings present (absence reported, not a crash),
checks a transliteration vs big integers. Host run validates
C semantics; AArch64 count rests on supplied assembly +
`kernel-analysis.md`. Canonical add/subtract charged in
overhead, full width, flag-safe. Generator/target conversion
once in preprocessing (negligible). No hand-assembly budget.

## Algorithm

1. **Gate.** Fresh 128-bit random value; open with probability
   `p_gate = 0.3902` (threshold on the 128-bit draw, so
   the opening probability equals `p_gate` up to a discretisation
   error below `2^-128`, absorbed in the success margin below),
   else abort before preprocessing.
2. **Run seed/coefficients.** On opening, draw a 256-bit seed.
   Step `(a_j, b_j)`, `j = 1..m`, `m = 2^20`, and midpoint
   `(a0, b0)` for attempt `c = 0, 1, ...` come from SHAKE256 (step-2 PRF; the leaf hash is
   TurboSHAKE256, above),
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
   broadcast replica (step 3). This PRF remains SHAKE256
   (24 rounds, FIPS 202), distinct from the TurboSHAKE256 leaf
   hash above; its cost is charged in preprocessing, not per
   leaf: at scalar SHAKE pricing (8192/permutation + 256) at
   most about `2^14`/block + at most `8 x 2^20` step
   derivations (step 3 cap), about `2^37` absolute, negligible
   vs preprocessing (doubling it is likewise negligible).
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

   Routing mechanism (concrete; charged 9243/leaf at worst-case
   hops, itemised scalar-by-scalar below). `2^73` nodes, 73-dim
   hypercube, 73-bit addresses (two registers: low word + 9-bit
   high word), 73 links each. Descriptor: fixed 64-byte record,
   little-endian words 0-7. Destination = top 73 slot-index
   bits, stored once: word 0 destination bits 0-63 (index bits
   58-121); word 1 destination bits 64-72 (index 122-130) in
   bits 0-8, 8-bit flags bits 9-16, bits 17-63 zero; word 2
   index bits 0-57, bits 58-63 zero; word 3 fingerprint (bits
   131-194); words 4-5 identifier bits 0-127; word 6 identifier
   bits 128-129 (2 bits) low,
   62-bit extended key above (2 +
   62 = 64, as slot word 3); word 7 zero. Payload
   73+58+64+130+62 = 387 bits + 8 flags = 395
   of 512, rest stated zero padding; index recovered exactly
   as `(destination << 58) | word2`. Dimension-order
   store-and-forward on lowest differing bit: at most 73 hops
   (mean 36.5, ledger charges 73), exact delivery, acyclic, so
   credit waits cannot deadlock (waits only closer to target).

   Queues/flow control bounded by construction: per node 73
   outbound + 73 inbound rings, 256 descriptors each (16 KiB;
   146 rings + 73 waiter lists of 256x8B under `2^21.3` B/node,
   in peak memory). Metadata layout makes paired loads single
   instructions: inbound head/tail adjacent (`ldp`), outbound
   tail/credit adjacent (`ldp`). Explicit occupancy (0..256;
   empty iff 0, full iff 256) by atomic `ldadd` (FEAT_LSE)
   inline: outbound +1 enqueue (27), inbound -1 after head
   store (31) before flush test, receiver inbound +1 before
   publication/doorbell (78), outbound -1 drain (86). Credits
   guarantee publish only below 256. Per link receiver grants
   256 credits; sender enqueues only holding a credit,
   decrementing per descriptor; receiver returns batches of 64
   on drain plus partial flush whenever its inbound ring
   empties (credits never stranded), at most one return --
   full or partial, never both (full resets owed) -- per
   descriptor drained per hop, steps (87)-(121), charged every
   hop, not amortised. Returns use a **cumulative monotonic
   mailbox**: producer adds flush count to local 64-bit
   `cum_returned`, release-stores total to sender's mailbox,
   rings doorbell; consumer acquire-loads, `diff = cum -
   last_seen`, adds `diff`, sets `last_seen = cum`. Overwrite
   harmless (new total subsumes, diffs telescope, exactly-once;
   repeat service diff 0; modulo `2^64` exact, true diff <=
   256). Doorbell coalescing harmless. Full queue/exhausted
   credits: descriptor waits in its ring; in-flight at most
   `2^73 x 146 x 256 < 2^94.2`; no per-leaf ack (credit return
   is the ack; destination frees descriptor after probe/insert,
   returns final credit likewise).

   Event-driven, bounded wakeups, nothing polls. Per-link
   service (forwarding, dispatcher, transport) is serial, so
   loaded metadata cannot change before stores complete.
   Park/dispatch/resume charged steps (42)-(71) worst case.
   `reserved`: 0 normal entry (1), 1 resumed entry (62).
   Credit check (18)-(20) before any dequeue/copy/mutation:
   no credit => descriptor stays at inbound head, no prefix
   discarded (address/link steps (1)-(17) charged once in the
   41-step forwarding sequence, not repeated; link/ring/head
   packed into waiter entry (42)-(52)). **Guard invocation
   discipline (inside 121/hop).** The blocked-ring flag set at
   park (51) is also the ring's doorbell mask: while set, an
   arrival executes publication only -- store (77), occupancy
   `ldadd` (78), tail release (81), masked doorbell store
   (82) -- invoking no service and no entry guard; it queues
   behind the parked head. The doorbell is a level pending
   condition (ring nonempty, flag clear, no service active),
   not a queued count, so arrivals coalesce into at most one
   pending invocation and no empty/blocked guard return can
   occur (occupancy incremented (78) before doorbell (82);
   only forwarding drains the ring; blocked doorbell
   suppressed). Dispatch clears the flag (68), unmasking the
   ring; the continuation dequeues the parked head (21)-(41)
   bypassing the entry guard (its execution was the pre-park
   one). If the ring is then nonempty, the continuation
   directly services the next head at step (1) without a
   second entry guard: trigger is the flag-clear store (68)
   unmasking the level pending condition, taken up when the
   dispatcher activation exits (serial service; no reserved
   batch credit can be stolen); nonempty is the pending
   condition's own state (occupancy word maintained inline by
   ldadds (31)/(78), load/compare (87)-(88) already charged
   where the flush test executes), flag-clear by (68) with no
   intervening park; queued heads likewise. Hence forwarding
   guard (113)-(118) executes at most once per
   descriptor-hop (once for an isolated arrival, zero for a
   resumed/directly serviced head), transport guard
   (119)-(121) likewise under the same discipline on the
   outbound ring, source/destination guards at most once per
   leaf. Waiter list per link: 256x8B, counted; at most one
   waiter per inbound ring, so <= 73/link < 256, append never
   overflows; parked descriptor executes nothing until
   dispatched. On credit return, consumer adds mailbox diff
   (100)-(108) (`batch_remaining` = diff `B`, <= 256);
   dispatcher walks waiters in order, at most `B`: unpacks,
   recomputes ring address, **reloads tail/credit** (59),
   debits (59)-(61), `reserved = 1` (62), restores slot
   (63)-(64), advances waiter head (65)-(67), clears flag
   (68), enters continuation (21) directly, and in its tail
   executes decrement-and-branch (69)-(71): decrement,
   compare, branch to dispatcher guard (109) only if nonzero;
   `batch_remaining = 0` exits with no final guard re-test.
   Dispatcher guard executions per batch are thus at most
   `B`: waiters `W >= B` gives initial guard plus re-entries
   after first `B-1` resumes, total `B` (batch 1: one guard,
   one resume); `W < B` gives initial plus re-entry after
   each of `W` resumes, last finding list empty, total
   `W+1 <= B`. Charged against the `B` returned credits'
   descriptor-hops at 4/hop for (109)-(112); no `B+1`th
   execution exists. Exactly once: `credit` holds `C` from
   (18) normal or (59) resumed; both paths (32)-(35) store
   `credit_dec = C - 1`, single debit normally, idempotent
   re-store of dispatcher's (61) value when resumed.
   Reserved credit => no second park same hop; <= 73 parks/
   resumes per leaf; park+dispatch (30, steps (42)-(71))
   charged every hop whether or not parking occurs. No
   polling, repeated prefix, or unbounded scan.

   Per-hop forwarding sequence, itemised as a scalar sequence
   with no fused steps (121 instructions: steps (1)-(41)
   forwarding/enqueue incl. inline occupancy ldadds (27)/(31),
   steps (42)-(52) credit park worst case (incl. waiter-tail
   load and blocked-ring flag set),
   steps (53)-(71) dispatcher/resume worst case (incl.
   blocked-ring flag clear), steps (72)-(86)
   link transport incl. receiver-tail load and inline
   occupancy ldadds (78)/(86),
   steps (87)-(108)
   cumulative-mailbox credit return worst case once per
   descriptor per hop, steps (109)-(112) dispatcher
   entry/loop guard, steps (113)-(121) per-hop entry guards
   (forwarding 6 + transport 3; the source and destination
   entry guards, 3 each, run once per leaf and are charged in
   the source/destination subtotals below, not per hop);
   mailbox/doorbell/occupancy/batch-counter words are reached
   by offset addressing from the per-link frame base formed at
   steps (16)-(17)/(57)-(58); current node address in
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
   No `csinc` (increments by one, cannot add 64): explicit
   `add` (14) + `csel` (15). Edge: current 0, destination high
   1, low 0, flags nonzero: (5) masks to `dest_hi = 1`,
   `xor_lo = 0`, `xor_hi = 1`, no arrival diversion, `ne`
   clear, scan high word, `bitpos = 0`, link 64. Flags nonzero
   with destination = current: masked out, both XORs zero,
   arrival correct.
   (16) `madd` link queue offset (link number times fixed queue
   stride); (17) `add` node queue base, forming the outbound
   ring address; (18) `ldp` outbound tail index and credit
   count; (19) `cmp` credit count against 1; (20) branch to the
   park sequence (42)-(52) if credit is below 1 (the descriptor
   stays at the head of its inbound ring, undequeued; this check
   is not repeated until the dispatcher resumes it, below).
   Enqueue continuation, entered either from step (20) with
   `reserved = 0` and tail/credit loaded at step (18), or
   directly from dispatcher step (68) with `reserved = 1` and
   tail/credit freshly reloaded at step (59) (steps (69)-(71)
   are the dispatcher continuation tail: resumed copy executes
   (21)-(40) in the dispatcher activation then tail (69)-(71),
   while flush branch (41) is executed once by the
   credit-return activation triggered by the drain; normal
   activation executes (21)-(41) and not (69)-(71) -- static
   duplication, dynamic count unchanged): (21) `madd` outbound slot address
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
   inbound-head store and before the flush test at (87)-(90),
   so a ring drained to empty reads occupancy 0 there;
   (32) `sub credit_dec,
   credit, #1`, where the `credit` register holds the count `C`
   loaded at step (18) on the normal path or step (59) on the
   resumed path, so `credit_dec = C - 1` on both paths;
   (33) `cmp reserved, #0`; (34) `csel credit_next, credit_dec,
   credit_dec, eq` -- `credit_dec` selected on **both** paths:
   normal store = single debit; resumed store idempotently
   re-stores dispatcher's (61) `C - 1`, neither double-debit
   nor restoring `C`;
   (35) `str credit_next`; (36) `ldr` upstream credit-return
   batch counter -- **the same memory word** as the owed
   counter read at (89) and stored at (93) below (one counter
   per inbound ring, credits owed to the previous hop for
   draining this ring; "batch counter" at (36)-(40) and "owed
   counter" at (87)-(93) are two names for that single word,
   never two counters that could diverge); (37) `add` batch counter plus one;
   (38) `cmp` batch counter against 64; (39) `csel batch_next,
   xzr, batch, eq`, resetting the counter to zero exactly when
   it reaches 64 and otherwise keeping the incremented value
   (the counter increments by one and resets at 64, so it never
   exceeds 64);    (40) `str batch_next`; (41) branch on `eq` to step (94)
   with `flush_count = 64` in register when the counter
   reached 64 (full-batch return, skipping the partial-flush
   test at steps (87)-(93), which would otherwise select a
   zero count since the owed counter was just reset), else
   fall through to steps (87)-(93), which test for a
   partial-batch flush on ring-empty; either way at most one credit return
   is produced per descriptor drained per hop, and steps
   (87)-(121) are charged worst-case every hop, not amortised
   and not covered by the coordination allowance.
   Forwarding/enqueue subtotal 41.
   Credit park worst case, every hop (at most one park/descriptor/
   hop by reservation; descriptor stays at its inbound head, ring
   unserviced until dispatch, so at most one waiter/ring, at most
   73/link, below 256 capacity): waiter entry is one packed word
   (ring identity bits 0-6, head index bits 8-15, link bits
   16-22, rest zero): (42) `lsl packed, head, #8`; (43) `orr
   packed, packed, ring_id`; (44) `orr packed, packed, link, lsl
   #16` (one instruction); (45) `ldr` waiter tail (in memory,
   not register-resident); (46) `madd` waiter slot from the
   loaded waiter tail; (47) `str` packed entry; (48) `add`
   waiter tail +1 (the already-computed nonzero tail+1 value
   is reused at step (51)); (49) `and` mask waiter tail
   (256-entry list); (50) `str` waiter tail; (51) `str` of
   that nonzero value to the ring's blocked-ring flag (offset
   addressing from the per-link frame base), setting the flag
   the forwarding entry guard (116)-(118) reads and masking
   the ring's arrival doorbell, so arrivals while parked
   publish only and invoke no service or guard; (52) park
   branch/return
   to event wait (descriptor stays in inbound ring).
   Park subtotal 11.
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
   (62) `mov reserved, #1` (continuation (32)-(35) re-stores
   `C - 1` idempotently, exactly once total); (63) `madd` inbound ring base from the
   unpacked ring identity (fixed ring stride); (64) `madd`
   inbound slot address from the unpacked head index, restoring
   the continuation's inbound slot; (65) `add` waiter head plus
   one; (66) `and` mask waiter head into the 256-entry list;
   (67) `str` waiter head; (68) `str wzr` to the blocked-ring
   flag, clearing (51) and unmasking the doorbell; serial
   service bars interleaved forwarding before the continuation
   dequeues the head, and direct next-head service triggered
   by this unmasking (nonempty unblocked ring pending
   condition) is taken up after the dispatcher activation
   exits, entering at (1) with no second entry guard.
   Resumed continuation (21)-(40) executes in the dispatcher
   activation (flush branch (41) once in the credit-return
   activation), then its tail:
   (69) `sub batch_remaining, batch_remaining, #1`; (70) `cmp
   batch_remaining, #0`; (71) branch to dispatcher guard
   (109) if nonzero, else exit -- `batch_remaining = 0`
   avoids any final guard re-test, and decrement-and-branch
   in the continuation tail reuses no pre-continuation flags.
   At most as many waiters dispatched as credits returned,
   each guaranteed the credit debited at (60)-(61); guard
   executions per batch at most batch size `B`.
   Dispatcher/resume subtotal 19.
   Link transport, every hop (outbound drain and receiver-inbound
   publish are explicit charged procedures, not assumed fabric):
   (72) `ldp` outbound head/tail; (73) `madd` outbound slot from
   head; (74) `LD64B` descriptor from outbound slot; (75) `ldr`
   receiver tail (in memory; only the receiver ring base is a
   fixed per-link machine-model constant); (76) `madd`
   receiver inbound slot from the loaded receiver tail;
   (77) `ST64B` remote store into receiver inbound slot;
   (78) `ldadd` +1 on the receiver inbound ring's occupancy,
   inline at publish, before tail publication/doorbell, so
   receiver service can never drain (and decrement) before
   the increment; (79) `add` receiver tail +1;
   (80) `and` mask receiver tail (256-slot ring); (81) `stlr`
   release-publish receiver tail (descriptor at (77) visible
   first); (82) `str` arrival doorbell for receiver link service --
   masked by the receiver ring's blocked-ring flag: if that
   flag is set, this store completes publication only and
   invokes no service and no entry guard (doorbell
   suppression); if clear, it raises the level pending
   condition for forwarding service;
   (83) `add` outbound head +1; (84) `and` mask outbound head;
   (85) `str` outbound head; (86) `ldadd` -1 on the outbound
   ring's occupancy, inline at transport drain.
   Transport subtotal 15.
   Cumulative-mailbox credit return, worst-case every hop
   (at most one return/descriptor drained/hop -- full-batch at
   64 owed or partial on ring-empty, never both, as a full batch
   resets owed at (39) -- hence at most 73/leaf; full sequence
   charged whether or not a return is produced, zero-count a
   no-op; the owed counter here is the same word as the batch
   counter at (36)-(40), incremented there per drain, reset
   there at 64, read/cleared here on partial flush): flush
   decision (87) `ldp` inbound head/occupancy
   (fresh after drain (28)-(30) and inline occupancy decrement (31)); (88) `cmp` occupancy vs 0
   (`eq` iff empty, by the explicit occupancy count, not
   head/tail coincidence); (89) `ldr` owed counter; (90) `ccmp`
   owed vs 0, preset flags `0100` (Z set) on the not-empty
   path, so `ne` iff ring empty **and** owed nonzero
   (partial-flush condition; full batches skip (87)-(93) via
   (41) to (94) with `flush_count = 64`, so selection cannot
   overwrite it); (91) `csel flush_count, owed, xzr, ne`;
   (92) `csel owed_next, xzr, owed, ne` (clear owed exactly when
   flushing); (93) `str owed_next`. Producer (data receiver,
   previous hop's credits): (94) `ldr cum_returned` local
   cumulative total for this link; (95) `add cum_next,
   cum_returned, flush_count`; (96) `str cum_next` local total;
   (97) `stlr cum_next` release-store into the sender's mailbox
   word for this link (overwriting any unconsumed earlier
   total, which the new total subsumes); (98) `str` doorbell
   for sender link service. Consumer (sender, on doorbell;
   charged worst-case every hop): (99) `ldar cum_mailbox`
   acquire-load mailbox total; (100) `ldr last_seen`; (101) `sub
   diff, cum_mailbox, last_seen` (modulo `2^64`, exact as the
   true diff is at most 256 outstanding credits); (102) `cmp
   diff, #0`; (103) `ldr` outbound credit count; (104) `add
   credit_next, credit, diff`; (105) `str credit_next`;
   (106) `str last_seen, cum_mailbox` (each returned credit is
   now accounted exactly once; a repeated service computes
   diff 0 at (101) and adds nothing at (104)); (107) `mov
   batch_remaining, diff`; (108) branch to the dispatcher
   initial entry guard (109)-(112) if diff nonzero, else
   return (diff 0 executes no dispatcher guard). A positive
   diff alone never enters (53): the guard first tests waiter
   emptiness and `batch_remaining`.
   Credit-return subtotal 22, none amortised. Exactly-once:
   monotone totals and telescoping diffs lose nothing to
   overwrite, duplicate nothing on re-service/coalescing;
   outstanding + held + owed credits sum to 256 per link.
   Dispatcher entry/loop guard, charged 4/hop, entered from
   (108) on positive diff (initial guard) and re-entered from
   continuation tail (71) only while `batch_remaining` nonzero
   after a resume -- never as a final `batch_remaining = 0`
   re-test, which exits at (69)-(71): (109) `ldp` waiter
   head/tail; (110) `cmp` head vs tail (`ne` iff waiters
   remain; at most 73 < 256); (111) `ccmp batch_remaining`
   vs 0, preset `0100` on no-waiters path, so `ne` iff
   waiters remain **and** `batch_remaining` nonzero; (112)
   branch on `ne` to (53), else return -- no waiter loaded
   before guard, empty waiter list dispatches nothing, that
   single execution charged against the returned batch.
   Subtotal 4; executions per batch `B` at most `B`, not
   `B+1`. `batch_remaining` lives in dispatcher frame,
   decremented at (69), untouched by other nodes' mailbox
   work. Per-hop entry guards, charged 9/hop (forwarding 6 +
   transport 3): (113) `ldr` inbound occupancy; (114) `cmp`
   vs 0; (115) branch return if empty; (116) `ldr` blocked
   flag (51)/(68); (117) `cmp` vs 0; (118) branch return if
   blocked, before (1); (119) `ldr` outbound occupancy;
   (120) `cmp` vs 0; (121) branch return if empty, before
   (72). Under the invocation discipline these returns are
   defensive only: blocked doorbell suppressed at (82), level
   pending coalesces arrivals (no empty invocation), resumed
   head re-enters at (21) and direct next head at (1), both
   without a second guard. Each guard execution services
   exactly the current head descriptor-hop, serviced once, so
   forwarding/transport guard executions are each at most one
   per descriptor-hop. Source/destination guards (3 each,
   same form) run at most once per leaf, charged in
   source/destination subtotals. Occupancy ldadds inline:
   outbound +1 (27), inbound -1 (31), receiver +1 (78),
   outbound -1 (86); empty iff 0, full iff 256.
   Total 41+11+19+15+22+4+9 = 121/hop, 73 hops = 8833.
   Arrival raises level pending only if unblocked (doorbell
   (82) suppressed while blocked: publication only); service
   drains by direct next-head entry until empty/parked, and a
   ring unblocked by dispatch is serviced likewise after the
   dispatcher activation exits, so nothing is stranded and no
   guard work arises beyond the charged sequences/frequency
   bounds. The experiment models invocation counts explicitly
   (pending activations, not polling): entry-guard executions
   asserted at most one per descriptor-hop, dispatcher guard
   at most returned batch size (including blocked-arrival +
   batch-size-1: suppressed arrival with zero guard
   executions, one credit, one dispatcher guard, one resume,
   direct next-head service with no second entry guard),
   flag set/clear counts equal to parks/resumes; plus
   forwarding (masking, both-word arrival, scan, +64) and
   queue/credit mechanism (one waiter/ring, capacity,
   exactly-once debit, fresh tail, ring-empty flush,
   cumulative-mailbox exactly-once diffs) on a small
   hypercube, asserting delivery and park/debit bounds.

   Per-leaf routing charge (summed over source/intermediate/
   destination): source 67 (source entry guard 3, once per
   leaf; descriptor formation 28: packing the
   exact layout -- destination words 0-1, flags word 1 bits 9-16,
   low 58 index bits word 2, fingerprint word 3, identifier/
   extended key words 4-6, zero padding word 7 and stated zero
   bits; destination extraction (top 73 index bits, stored once)
   6; outbound queue-base 4; tail/credit load, credit check, park
   branch 4; outbound slot address 2; descriptor store 2; tail
   advance/mask/store 4; credit decrement/store 4; wakeup
   signalling amortised 4; miscellany incl. outbound occupancy `ldadd` +1 at source enqueue 6); per-hop 121 x 73 = 8833;
   destination 87 (destination entry guard 3, once per leaf;
   head/tail `ldp`, slot `madd`, header `ldp`,
   word-1 mask, flags `ubfx`: 5; index reconstruction incl.
   word 2 load 6; extraction words 3-6: 8; head advance 3;
   owed counter 3 (same batch/owed word as (36)/(89));
   mailbox return (87)-(108) 22 + guard/loop-return
   6 + inline inbound occupancy `ldadd` -1 at
   final drain 1, charged once, not amortised; handoff 8;
   free/housekeeping 8; margin 14);
   early-stop/coordination 128 (stop flood, wakeups, block
   assignment, stop-flag checks; credit returns charged per hop
   and at destination, not here); margin 128. Total
   67 + 8833 + 87 + 128 + 128 = 9243, a declared bound not
   relying on coordination/margin cushions to absorb guard
   re-entry: invocation discipline bounds entry guards at one
   per descriptor-hop and dispatcher guard at batch size,
   inside 121/hop. Cushions kept verbatim from v16; routing
   changes vs v16 are entry-guard accounting, guard invocation
   discipline, and relabelling former margin steps as
   waiter-tail load (45), flag set (51), flag clear (68),
   receiver-tail load (75).

   Early-stop: stop token floods spanning tree (`2^73 - 1`
   edges, 64B/edge, <= 128/message, under `2^80` total, in
   128/leaf coordination) on priority control ring, serviced
   before data queues and before starting a block. Control
   latency <= 1024 instruction-times/hop reaches all nodes in
   `73 x 1024 < 2^17`, under one block's local work; flag also
   checked before each block. Overshoot <= in-flight
   descriptors (under `2^94.2`) + one block/generator
   (`2^94` leaves), negligible vs cap, already charged/leaf.
   Each descriptor <= 9243 routing instructions, queues fixed,
   wakeups bounded, stop flood under `2^80`.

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

   Fingerprint matches filtered in-slot before regeneration.
   Compared bits: 64-bit fingerprint + 62-bit extended
   key = 126; home index not compared/retained in
   displaced slots, so trigger probability per comparison vs
   unrelated record is `2^-126` (TurboSHAKE256
   heuristic), not `2^-257`. Expected
   regenerations: genuine collisions (small constant) + false
   matches <= (expected probe comparisons ~2/leaf x cap
   `2^128.458`) x `2^-126`, below
   `2^3.5`; even 4096
   probes/cap leaf bounds them below
   `2^14.5`. On match,
   regenerate + compare full representatives: equal = true
   collision (step 6); differing = false match, detected,
   inserted, continue. Each regeneration under `2^24`
   instructions, negligible, in preprocessing margin; capped
   `2^20`/run (Poisson tail negligible), worst work below
   `2^44`, negligible vs cap work.
6. **Early stopping and cap.** Stop at the first verified orbit
   collision: leaf `i` equal to an automorphism image of leaf `j`
   gives `a_i + b_i x = g (a_j + b_j x) mod r`; try all `g`,
   solve, verify `[x]P = Q` before output. If degenerate
   (`b_i - g b_j = 0 mod r` for the matching `g`), insert the new
   leaf and continue (no abort); degeneracy needs an exact PRF-
   coefficient relation, probability about `1/r` per collision,
   success loss about `1/r` (negligible-loss accounting below).
   False collisions are only TurboSHAKE256 collisions: distinct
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
| TurboSHAKE256 (RFC 9861, D = 0x1F) over canonical representative (1 Keccak-p[1600,12] permutation at 4352 scalar + 256 absorb/squeeze, itemised above) | 4608 |
| Hypercube routing to home node (worst-case hops, itemised step 5) | 9243 |
| Table probe sequence at home node, expected (16/probe itemised step 5, at most about 2 probes, including slot-write allowance) | 32 |
| Preprocessing and midpoint generation amortised | 48 |
| **Total per leaf** | **17771.0** |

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
instructions at 1 per 8 bytes), step-2 SHAKE256 PRF evaluation (about `2^37`
absolute), the per-block Fermat inversion (under 0.3/leaf),
coordinate conversion, gate, and expected regeneration are each
negligible against zeroing. These sum to
under 28.3 instructions per expected leaf;
the 48-instruction line carries the remainder as
margin. In absolute terms opened-run preprocessing proper
(excluding midpoint generation, classified as search work above) is
at most `2^120.35` units: zeroing
`2.25 * 2^130 / 2000 = 2^120.20` units
dominates, and step-set construction, broadcast, step-2 PRF evaluation and
conversion are each negligible against it. It is included in the
total.

Sensitivity: the claim margin is
0.113 bits. TurboSHAKE256 pricing is
the accepted v16 scalar itemisation with round term halved
(4352/permutation = 12 x 320 + 512, absorb/squeeze 256 unchanged;
4608/leaf), and routing is the v16 mechanism at 121/hop
(9243/leaf) with the coordination/margin cushions kept. The claim
does not cover a doubling of either allowance: doubling the leaf
hash adds `log2((17771.0 + 4608)/17771.0) =
0.333` bits and doubling routing adds
`log2((17771.0 + 9243)/17771.0) =
0.604` bits. Every use of each priced
primitive is included: TurboSHAKE256 is used only for the leaf
key hash (the step-2 coefficient PRF remains SHAKE256, charged
in preprocessing at about `2^37` absolute, so doubling it moves
nothing at this precision); routing is charged once per leaf at
worst-case hops including source/destination guards once and
coordination/margin. Kernel uses are 3456.0
instructions/leaf (1.5M batch inversion + 1M slope + 1S slope
square, plus 1M beta constant multiplication in canonicalisation),
so doubling the kernel count M adds
`log2((17771.0 + 3456.0)/17771.0) = 0.256`
bits.

Expected total work:

```
E[work] = 2^125.236 leaves * 17771.0 instructions / 2000
        = 2^128.387 units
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
`2^133.95` units (raw recomputation
`2^133.838`). The claimed score is expected work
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
2. **Canonical-representative key and TurboSHAKE256 heuristic.**
   Index, fingerprint and extended-key bits are TurboSHAKE256
   (RFC 9861, D = 0x1F, Keccak-p[1600,12], rate 136, capacity
   512) output over the full canonical orbit representative.
   Distinct orbits have distinct representatives exactly, so the
   only heuristic is: TurboSHAKE256 output uniform independent
   for distinct representatives. RFC 9861 is Informational
   (CFRG/IRTF), not a FIPS/NIST or Internet Standards Track
   standard, and the 12-round permutation carries the
   reduced-round caveat stated above; this is weaker standard
   footing than the v16 SHAKE256 (FIPS 202) design and is the
   principal new assumption of v17. No raw-coordinate
   distribution, algebraic-fiber, or nonstandard-mixer
   assumption remains. Probe-displacement and regeneration
   losses are negligible under the hashed-index heuristic at
   the stated load factors; the experiment verifies
   TurboSHAKE256 against RFC 9861 test vectors, verifies
   canonical-representative invariance and orbit distinctness
   at full-size parameters, and measures TurboSHAKE256-key
   probe statistics in an actual linear-probing table at
   moderate scale.
3. **Expected-work scoring**, worst case stated above with explicit
   probe caps and the total-generated-leaf cap including redraw
   waste.
4. **Kernel budget** at or above the executed count of the supplied
   implementation including the call instruction (loop bodies per
   iteration), with captured exact-C verification output and source
   SHA256 supplied in `kernel-verification.txt` and re-checked by
   `experiment.py`; no hand-assembly saving claimed. Kernel
   engineering cannot move this score much; hash/routing pricing and
   leaf count dominate.
5. **Machine model.** Scalar AArch64, FEAT_LS64 slot/descriptor
   moves, `2^73` nodes in a 73-dimensional hypercube with
   dimension-order store-and-forward routing, credit-based flow
   control, fixed bounded queues counted in peak memory, and
   routing charged at 9243 instructions/leaf at worst-case hop
   count (step 5, itemised scalar sequence at 121 instructions/hop
   including both ring updates, credit handling, blocked-flag
   set/clear and the waiter/receiver tail loads; guard
   invocation frequency bounded by doorbell suppression while
   blocked, direct next-head service without a second entry
   guard, and `batch_remaining = 0` dispatcher exit without a
   final guard re-test). Service is event-driven with no
   polling (step 5), and the stop token uses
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
   TurboSHAKE256 leaf hash and itemised routing pricing, intended as an
   acceptance-oriented reference package.

## Verification

`experiment.py` (standard library only, deterministic, seconds)
checks: kernel-algorithm transliteration vs Python big integers on
edge/random canonical inputs (exact equality, output `< p`);
TurboSHAKE256 implementation vs RFC 9861 test vectors;
full-size canonical-representative/TurboSHAKE256 invariance across each
orbit and distinctness for distinct random orbits; dangerous-set
sizes per channel; block simulation vs the derived clustering
model at a non-saturated point (B = 4 blocks of K = 17 toy leaves (L = 68) at a non-saturated point: derived model 0.685, halved-exponent model 0.500, independent-leaf model 0.750), asserting the
rate is within 0.04 of the derived model and closer to it than to
the alternative(s); TurboSHAKE256 keys in an actual linear-probing
table at load 0.25 (mean displacement and shard balance:
256-shard counts from the same TurboSHAKE256 keys, chi-square
against uniform asserted); packed 64-byte descriptor
encode/decode at production
widths (1004 cases incl. all-maximum fields; exact round-trip,
destination = top 73 slot-index bits, zero padding); forwarding
rule (flags masked before XOR, arrival iff both XOR words zero,
lowest differing bit, explicit conditional +64) on random pairs
plus bit-64/nonzero-flags/arrival cases, delivery in exactly
Hamming-distance hops, at most 73; queue/credit transport
modelling invocation counts explicitly (pending-condition
activations, not polling): blocked-ring flag set on park /
cleared on dispatch with counts asserted against parks/resumes,
arrival at a blocked ring suppressed (publication only, zero
entry-guard executions), dispatcher continuation directly
servicing the next head with no second entry guard, entry-guard
executions at most one per descriptor-hop, dispatcher guard
executions at most the returned batch size including the
batch-size-1 scenario; kernel-source SHA256 tie-in:
`fp_mont.c` located via the experiment's own directory
with fallbacks, and when present its SHA256 asserted equal to the
embedded constant and `kernel-verification.txt` (if extracted
alone, absence is reported in JSON, not a crash, and other checks
complete); and score recomputation
(`128.387 < 128.50`).
`verify_kernel.py` compiles/runs the exact supplied C kernel
(exact equality, canonical output); `kernel-verification.txt`
embeds that captured run (22036 cases), compiler/Python versions
and source/assembly SHA256. Neither validates production
heuristics or assembly counts beyond the supplied assembly and
count method in `kernel-analysis.md`.
