# Routing: dim-40 hypercube DP delivery (v19)

This file gives the full numbered per-hop sequence (1)-(122) in
proof form. The mechanism is our own accepted v16/v18 hypercube pattern (128 instructions/hop worst case,
credit flow control, bounded rings, cumulative mailbox) rescaled to
dimension 40; no other-harness or competitor code, constants, or
ledgers are used.

## Architecture and layouts

- `2^40` nodes, each a co-located home shard + walker batch
  `B = 2^16` (`m = 2^56` walkers). DP table `2^95` slots x 64B
  `= 2^101` bytes; per node `2^55` slots, `2^61` bytes (half the
  64-bit local space), plus step-table replica `2^34` B, rings
  81 x 256 x 64B, waiter/control allocated `2^18` B, walker arrays
  allocated `2^24` B (peak bound in proof.md).
- Slot (64B exact): Montgomery-form key `X = f(x)` 32B (full
  key, exact compare, no false collisions, `X = 0` allowed;
  representation pinned in proof.md) + trail ID 16B + 16B pad.
  Occupancy sentinel: ID tag bit 127 always set in a stored record;
  zeroed slot ID `= 0`; no discarded-record case. Trail ID = node
  40 + walker-in-batch 16 + trail counter 40 + tag = 97 bits
  `< 128`. Trails/walker at cap `2^37.5` plus epoch discards
  `2^26.8`; counter `2^40` safe, monotonic across epochs, no epoch
  field. Counter starts 0, monotonic, retire-at-`2^40-1` guard
  (no wrap/reuse); full counter-width inventory in proof.md
  (Memory and advice), asserted in experiment item 11.
- Index: TurboSHAKE256(`X` key bytes) at the walker, 4608 instructions/DP
  (accepted v18 price; capacity 512, queries `2^93.5 << 2^128`;
  RFC 9861 Informational — heuristic/status restated in proof.md).
  Top 40 hash bits = home node, next 55 = slot in node. Hashing the
  full key `X` (not raw `X` bits, whose top 36 are zero by the DP
  condition) gives the uniform shard/slot distribution.
- Descriptor (64B, words 0-7): words 0-3 `X`; words 4-5 trail ID
  (97 bits used, tag bit 127 set); word 6 hash128 low 64 bits;
  word 7 hash128 high 64 bits. Destination node `= word7 >> 24`
  (top 40 hash bits). Home slot
  `= ((word7 & 0xffffff) << 31) | (word6 >> 33)` (next 55 bits).
  Low 33 hash bits spare. `40 + 55 + 33 = 128` exactly: no
  truncation, no overlap; reconstruction asserted on 20,002 cases
  incl. all-ones and spare-only (spare bits cannot contaminate
  dest/slot). Current node address is one 40-bit register (v18
  needed two words + flag masking for 73 bits; the prefix shrinks
  by 6 instructions, kept as margin, not banked).
- Rings per node: 40 outbound + 40 inbound + 1 local source ring
  (identity 40), 256 descriptors each. A formed descriptor is
  stored in the source ring and forwarded from there; it is never
  injected into an inbound link ring. Reason: dimension-order
  acyclicity (later hops strictly increase in link index) holds for
  routed descriptors because arrival via link `l` implies bits
  `< l` already match the destination; an arbitrarily injected
  inbound-ring descriptor could need a lower link and close a
  credit-wait cycle (the design verifier's first sim deadlocked
  exactly this way; source-ring injection quiesces). Waiter ring
  identities are therefore 0..40 (41 values, 6 bits); waiters per
  link `<= 41 < 256` capacity. In-flight descriptors
  `< 2^40 x 81 x 256 < 2^54.3` by construction. No per-DP
  acknowledgement; credit return is the acknowledgement. Home node
  probes/inserts serially per shard, one descriptor at a time in
  dequeue order: single writer, linear-probing invariant, no lost
  updates. Serialisation affects elapsed time only.
- Descriptor formation charged 32: pack trail ID (node 40 + walker
  16 + counter 40 + tag, ~8), 4 `stp` stores (`X`, ID, hash),
  source-ring occupancy check + tail load/advance/mask/store +
  occupancy `ldadd` + doorbell (~10), margin. If the source ring
  is full the walker batch stalls holding the descriptor in its
  record (backpressure, no loss, no extra storage); DP production
  is `theta = 2^-36`/step so this is a correctness bound, not a
  throughput term. Source-ring drain owes no credit return (no
  previous hop); steps (30)-(35) owed-counter work is skipped on
  that path and the full 128 is still charged.
- Service model: event-driven, nothing polls. Each outbound link's
  service (forwarding attempts, credit dispatcher, transport drain
  for that link) is serial: at most one of those activities for a
  given link executes at a time, so queue metadata loaded by a
  sequence cannot change underneath it before its stores complete.
  A register `reserved` records whether the descriptor being
  forwarded already holds a credit reserved (and already debited)
  by the dispatcher: 0 on normal entry (step (1)), 1 on resumed
  entry (step (56)). No scheduler semantics are stipulated on
  ordinary stores: publish, doorbell, credit, and blocked-flag
  writes are explicit priced steps below.
- Address-formation audit (2026-12-22, closes the former open
  item; representative encodings assembled with clang
  `--target=aarch64`, LS64 for `LD64B`/`ST64B`). Layout pinned:
  ring storage units are 256x64B at stride 16384 (outbound units
  first, then inbound, then source); waiter arrays are 256x8B at
  stride 2048 per link; each ring has one 128B control record
  (81 records, outbound by link first, then inbound/source by
  ring identity) with fields occupancy 0, head 8, tail 16,
  credit 24, owed 32, blocked 40, waiter head 48, waiter tail
  56, receiver-tail shadow 64, `cum_returned` 72, `last_seen`
  80, mailbox 88. Every `ldp` pair is then adjacent at an
  encodable offset (head/tail #8, tail/credit #16, waiter
  head/tail #48, occupancy/head #0 in that register order);
  every `ldr`/`str` field access is an unsigned-offset access
  from its record base; `ldadd`/`ldar`/`stlr`/`LD64B`/`ST64B`
  take no offset, so each is addressed by a register pointing
  exactly at its word (occupancy is field 0, so the record base
  itself; slot registers from the numbered `madd`s; mailbox,
  receiver-tail and doorbell addresses are per-link context
  registers below). Service contexts (forwarding per ring;
  dispatcher/transport/credit-consumer per link; destination
  per ring) hold at most 16 preserved context registers set at
  init (inside the 4096/node init charge, proof.md): control
  arena base, current node, strides 64/16384, outbound/inbound
  storage arena bases, waiter arena base, inbound control base,
  own/outbound unit and control bases, own ring identity,
  waiter base, receiver unit/occupancy/tail/doorbell addresses,
  sender mailbox/doorbell addresses, local mailbox address,
  table base/mask (destination). Context registers are context
  state preserved across invocations, like `batch_remaining`;
  no per-hop formation is charged for them and none is needed.
  Exactly six formations/loads in (1)-(122) are not numbered
  steps, and they are exactly the 6-instruction headroom
  (122 numbered + 6 = 128 charged; margin steps (36)/(105)/
  (106)/(122) remain margin): H1 outbound control record
  `add octrl, ctrl, link, lsl #7` (forwarding, after (11); park
  reuses it); H2 waiter array base `add wbase, warena, link,
  lsl #11` (park, before (40), which is `add wslot, wbase,
  wtail, lsl #3`); H3 waiter tail load `ldr wtail, [octrl,
  #56]` (park; no numbered step loaded it); H4 inbound control
  record `add ictl, ctrl_in, ring, lsl #7` (dispatcher, before
  the (63) blocked-flag clear); H5 receiver-tail shadow load
  `ldr rtail, [octrl, #64]` and H6 its store `str rtail,
  [octrl, #64]` after (72) (transport; no numbered step loaded
  the receiver tail (68) consumes). The shadow is authoritative
  because the sender's transport context is the only writer of
  that receiver ring's tail (initial 0 at both ends; (73)
  publishes it remotely for the receiver's own head/tail read).
  All other memory steps are offset/scaled-register addressing
  from a numbered `madd`/`add` result or a context register:
  (2)/(4)/(12)/(53)/(65)/(79)/(101) `ldp` offsets above, (47)
  `ldr [wbase, whead, lsl #3]` with `whead` from guard (101),
  field `ldr`/`str`/`ldadd` as above, doorbell/mailbox stores
  to context addresses. Formation (32/DP), destination-fixed
  (32), collision-notice (<=32 enqueue) and broadcast (32/chunk)
  allowances each already contain their slot/control/doorbell
  address formations from the same context registers, as
  itemised in those sections; no fixed-address constant is
  materialised per hop anywhere (no `movz`/`movk`/`adrp` in the
  ledger).

## Per-hop sequence (122 numbered, 128 charged)

Forwarding/enqueue (1)-(36). Entry guards (107)-(122) run first.
The credit check (13)-(14) happens before any dequeue, copy, or
queue mutation: if no credit is held for the selected link, the
descriptor stays at the head of its ring, which is not serviced
again until dispatch dequeues it (blocked flag, steps (46)/(63)/
(110)-(112)); prefix work (1)-(12) is charged once whether the
descriptor parks or not and is not repeated on resumption because
link, ring identity, and head index are packed into the waiter
entry (37)-(39).

(1) `mov reserved, xzr` (normal entry: no reserved credit);
(2) `ldp` inbound/source head/tail; (3) `madd` inbound slot from
head; (4) `ldp` hash words `[slot, #48]`; (5) `lsr dest, word7,
#24`; (6) `eor xor, dest, cur` (single word; both addresses are
40-bit); (7) `cbz xor, destination` (arrival iff the XOR word is
zero); (8) `rbit rev, xor`; (9) `clz link, rev` (lowest differing
bit, 0..39; dimension order — hops strictly increase in link,
hops `=` popcount `<= 40`, asserted on 20,000 random routes);
(10) `madd` link queue offset; (11) `add` outbound ring base;
(12) `ldp` outbound tail/credit; (13) `cmp credit, #1`;
(14) `b.lo park` (to (37); descriptor undequeued at ring head).
Continuation, entered from (14) fall-through with `reserved = 0`
and tail/credit from (12), or from (64) with `reserved = 1` and
fresh tail/credit from (53): (15) `madd` outbound slot from tail
register (never stale: resumed tail reloaded at (53), per-link
serial service prevents further change before (17));
(16) `LD64B` descriptor from inbound slot; (17) `ST64B` to
outbound slot; (18) `add tail, tail, #1`; (19) `and tail, tail,
#255`; (20) `str tail`; (21) `ldadd +1` outbound occupancy
(inline at enqueue, before any transport drain can read it);
(22) `add head, head, #1`; (23) `and head, head, #255`;
(24) `str head`; (25) `ldadd -1` inbound occupancy (immediately
after the head store and before the flush test (79)-(85), so a
ring drained to empty reads occupancy 0 there);
(26) `sub credit_dec, credit, #1`, where `credit` holds `C`
loaded at (12) (normal) or (53) (resumed), so `credit_dec = C-1`
on both paths; (27) `cmp reserved, #0`;
(28) `csel credit_next, credit_dec, credit_dec, eq` —
`credit_dec` is selected on **both** paths: normal path storing
it performs this hop's single debit; resumed path it is the same
`C-1` the dispatcher stored at (55), so re-storing is idempotent
and neither debits twice nor restores `C`; (29) `str
credit_next`; (30) `ldr` owed batch counter (credits owed to the
previous hop for draining this ring; skipped on source-ring path,
full charge kept); (31) `add batch, batch, #1`;
(32) `cmp batch, #64`; (33) `csel batch_next, xzr, batch, eq`
(counter increments by one and resets at 64, never exceeds 64);
(34) `str batch_next`; (35) `b.eq` to producer (86) with
`flush_count = 64` in the batch register (full-batch return,
skipping the partial-flush test (79)-(85), which would select
zero since owed was just reset), else fall through to (79)-(85);
either way at most one credit return per descriptor drained per
hop, and (79)-(122) are charged worst-case every hop, not
amortised; (36) margin. Forwarding/enqueue subtotal 36 (v18: 42).

Park worst case (37)-(46), at most once/descriptor/hop (resumed
descriptor cannot park again: credit reserved and debited at
dispatch). At most one waiter per ring (parked head, ring blocked
until dispatch), at most 41/link, below 256 capacity, append can
never overflow. Waiter entry packed: ring bits 0-5, head bits
8-15, link bits 16-21, rest zero (pack/unpack asserted exact,
41 rings x 40 links): (37) `lsl packed, head, #8`;
(38) `orr packed, packed, ring`; (39) `orr packed, packed, link,
lsl #16`; (40) `add` waiter slot from waiter tail (headroom H2/H3 above:
waiter base formation and waiter-tail load);
(41) `str` packed entry; (42) `add` waiter tail +1;
(43) `and` waiter tail `#255`; (44) `str` waiter tail;
(45) park branch/return to event wait (descriptor stays in ring,
executes nothing, not re-examined until dispatched);
(46) `str` waiter-tail-plus-one register (value 1..256, nonzero)
to the ring's blocked-flag word at fixed control offset — this
allocates the former margin step to the blocked-flag set the
entry guard (110)-(112) reads; nonzero = blocked. Park subtotal
10.

Dispatcher/resume worst case (47)-(64), charged every hop (at
most one resume/descriptor/hop; at most `batch_remaining`
dispatches per credit return, each charged to the resumed
descriptor; waiters for different links sit on different lists,
so a return never scans another link's waiters; no unbounded
scan): (47) `ldr` waiter entry at list head (scaled-offset
addressing from waiter base/head); (48) `and ring, entry, #0x3f`;
(49) `ubfx head, entry, #8, #8`; (50) `ubfx link, entry, #16,
#6`; (51) `madd` link queue offset; (52) `add` outbound ring
base; (53) `ldp` outbound tail/credit **freshly reloaded** (tail
advancement during the park is reflected; continuation enqueues
at current tail, cannot overwrite an occupied slot);
(54) `sub credit_dec, credit, #1`; (55) `str credit_dec` (the
reserved credit's single debit; load/subtract/store counted as
three scalar instructions (53)/(54)/(55), no store performing
arithmetic); (56) `mov reserved, #1`; (57) `madd` inbound/source
ring base from ring identity; (58) `madd` slot from head
(restores continuation's inbound slot); (59) `add` waiter head
+1; (60) `and` waiter head `#255`; (61) `str` waiter head;
(62) `sub batch_remaining, batch_remaining, #1`;
(63) `str xzr, [ictl, #40]` — clear the dispatched ring's
blocked flag (set at (46); ring identity from (48), inbound
control record formed at headroom H4, one store).
Ownership/timing pinned: executed only on the dispatch path, by
the link's dispatcher (the serial service context for that link),
after the waiter-head advance (59)-(61) and before the
continuation dequeues the head (22)-(24); the no-dispatch path
executes no clear, so a still-parked ring stays blocked, and no
other context clears the flag. Arrivals to the ring meanwhile
only enqueue behind the head (occupancy `ldadd`/tail steps) and
their doorbell invocations queue behind the serial link service,
re-reading flag/occupancy at the entry guard after the dequeue.
(64) unconditional branch to continuation (15) with
`reserved = 1`, fresh tail/credit, restored slot. No dispatcher
loop test is taken from (62) flags (the continuation overwrites
flags at (27)/(32) among others): after continuation/transport/
credit-return complete, guard (101)-(106) re-loads and re-tests
`batch_remaining` and waiter emptiness from memory before
repeating from (47); that re-test is charged worst-case every
hop. Dispatcher/resume subtotal 18.

Link transport (65)-(78), every hop (outbound drain and
receiver-inbound publish are explicit charged procedures, not
assumed fabric): (65) `ldp` outbound head/tail; (66) `madd`
outbound slot from head; (67) `LD64B` descriptor;
(68) `madd` receiver inbound slot from receiver tail (shadow
loaded/stored at headroom H5/H6; receiver unit base a per-link
context register, address audit above);
(69) `ST64B` remote store into receiver inbound slot;
(70) `ldadd +1` receiver occupancy, inline at publish, before
tail publication/doorbell, so receiver service can never drain
(and decrement) before the increment; (71) `add` receiver tail
+1; (72) `and` receiver tail `#255`; (73) `stlr` release-publish
receiver tail (descriptor at (69) visible first);
(74) `str` arrival doorbell for receiver link service;
(75) `add` outbound head +1; (76) `and` outbound head `#255`;
(77) `str` outbound head; (78) `ldadd -1` outbound occupancy.
Transport subtotal 14.

Cumulative-mailbox credit return worst case (79)-(100), at most
one return per descriptor drained per hop (full-batch 64 or
ring-empty partial, never both: full batch resets owed at (33)
and skips (79)-(85) via (35)); full sequence charged whether or
not a return is produced, zero-count a no-op. Flush decision:
(79) `ldp` inbound head/occupancy (fresh after drain (22)-(24)
and occupancy decrement (25)); (80) `cmp occupancy, #0` (`eq` iff
empty, by explicit occupancy count, not head/tail coincidence);
(81) `ldr` owed counter; (82) `ccmp owed, #0`, preset flags
`0100` (Z set) on the not-empty path, so `ne` iff ring empty
**and** owed nonzero; (83) `csel flush_count, owed, xzr, ne`;
(84) `csel owed_next, xzr, owed, ne` (clear owed exactly when
flushing); (85) `str owed_next`. Producer (data receiver):
(86) `ldr cum_returned` local cumulative total for this link;
(87) `add cum_next, cum_returned, flush_count`;
(88) `str cum_next` local total; (89) `stlr cum_next`
release-store into sender's mailbox word (overwriting any
unconsumed earlier total, which the new total subsumes —
overwrite-safe cumulative total); (90) `str` doorbell for sender
link service. Consumer (sender, on doorbell; charged worst-case
every hop): (91) `ldar` mailbox acquire-load;
(92) `ldr last_seen`; (93) `sub diff, mailbox, last_seen`
(modulo `2^64`, exact as true diff `<= 256` outstanding credits);
(94) `cmp diff, #0`; (95) `ldr` outbound credit count;
(96) `add credit_next, credit, diff`; (97) `str credit_next`;
(98) `str last_seen, mailbox` (each returned credit accounted
exactly once; repeated service computes diff 0 at (93) and adds
nothing at (96)); (99) `mov batch_remaining, diff` (at most 256,
not merely one batch of 64, since several returns may have
accumulated); (100) branch to dispatcher guard (101)-(106) if
diff nonzero, else return. A positive diff alone never enters
(47): the guard first tests waiter emptiness and
`batch_remaining`. Credit-return subtotal 22, none amortised.
Exactly-once: monotone totals and telescoping diffs lose nothing
to overwrite, duplicate nothing on re-service/coalescing;
outstanding + held + owed credits sum to 256 per link (asserted
in design sim: held + receiver ring + in-flight + owed `=` cap).

Dispatcher guard (101)-(106), worst-case every hop, entered from
(100) on positive diff and re-entered after each resumed
continuation (whose flags it cannot reuse): (101) `ldp` waiter
head/tail; (102) `cmp` head vs tail (`ne` iff waiters remain;
unambiguous, at most 41 `< 256` waiters);
(103) `ccmp batch_remaining, #0`, preset `0100` on the
no-waiters path, so `ne` iff waiters remain **and**
`batch_remaining` nonzero; (104) `b.ne` dispatch (47), else
return — no waiter entry is loaded before this guard, so a
credit return with an empty waiter list (ordinary uncongested
case) dispatches nothing; (105)/(106) margin. (The blocked-flag
clear is step (63) in the dispatcher, where the dispatched ring
is known; an earlier draft placed it here at (105), after the
(104) dispatch branch, where it could only run on the
no-dispatch path against an unspecified ring — that placement
was unreachable for its stated purpose and is removed.)
Guard subtotal 6.
`batch_remaining` lives in the dispatcher frame, decremented at
(62), untouched by other nodes' mailbox work in the
continuation.

Entry guards (107)-(122), charged worst-case, executed before
their sequences: (107) `ldr` inbound occupancy; (108) `cmp` vs
0; (109) branch return if empty (spurious doorbell) — forwarding
entry, before (1); (110) `ldr` blocked-ring flag; (111) `cmp` vs
0; (112) branch return if blocked — forwarding entry, matching
the design sim's `forward_head` guard (one waiter/ring enforced);
(113) `ldr` outbound occupancy; (114) `cmp` vs 0; (115) branch
return if empty — transport entry, before (65);
(116) `ldr` source-ring occupancy; (117) `cmp` vs 0;
(118) branch return if empty — source entry;
(119) `ldr` destination-ring occupancy; (120) `cmp` vs 0;
(121) branch return if empty — destination entry;
(122) margin. Entry-guard subtotal 16. Invocation-frequency
bound and doorbell invocation/coalescing (pinned 2026-12-22,
no suppression saving claimed — the v17 lesson): a doorbell is
a priced store step ((74) arrival, (90) credit return, inside
the 32 formation charge, control/broadcast rings likewise)
whose only stipulated effect is the machine-model premise
already stated for accepted v16/v18: eventual invocation of
the addressed serial service context. No level-pending,
suppression, or guard-once-per-batch semantics are assigned to
ordinary stores, and no guard frequency is saved by coalescing:
every invocation executes its entry-guard triples and they are
charged worst-case in the 128/hop. Invocation accounting:
invocations are caused only by charged doorbell stores, at
most one invocation per doorbell store, plus re-entry by the
serial service chain itself (forwarding -> transport ->
credit return -> dispatcher guard, and ring re-entry after a
dispatch dequeue). Each guard execution is charged to a
distinct descriptor's hop allowance: a forwarding/transport/
destination/source guard triple to the descriptor that
iteration forwards/drains/inserts (its 128 includes the
16-instruction entry-guard allocation, of which a single hop
executes at most the forwarding 6 + transport 3 triples);
a blocked-ring or empty-ring exit guard (at most 6) to the
arriving descriptor whose doorbell invoked service (charged
to its hop, not the parked head's); a dispatcher-guard
execution to the credit-returning descriptor (first test) or
to the descriptor just resumed (re-test after its
continuation), so `k` dispatches execute `k+1` guards against
`k` resumed + 1 returning hop allowances; a spurious credit
consumer run (diff 0 at (93)) to the descriptor whose return
rang (90). Coalescing is therefore harmless to the ledger and
to liveness, for two distinct reasons: credit doorbells
coalesce into the cumulative mailbox, where one consumer run
accounts the whole telescoping diff and a repeat run adds 0;
arrival doorbells coalesce only in that a queued invocation
may find the ring already drained or blocked and exit at the
guard, while descriptors queued behind a parked head are not
stranded — the dispatch that dequeues the parked head
re-enters the ring guard in the same serial chain (paid from
the resumed descriptor's unused forwarding-guard triples,
since a resumed descriptor runs no (107)-(112) entry), and
each subsequent head forwarded by that chain is charged its
own hop allowance, until the ring is empty (exit guard as
above) or its new head parks (park charged to that head,
flag set at (46), resumed only by dispatch). Nothing polls;
a descriptor whose doorbell invocation exits blocked is
exactly a descriptor queued behind a parked head, covered by
the dispatch chain, and a parked head itself is resumed by
the credit dispatcher, never by a doorbell. The experiment's
routing sim models the queue/credit/flag mechanism, not
doorbell timing; the invocation premise itself is the stated
machine-model premise (proof.md Limitations), as in v18.

Total numbered `36 + 10 + 18 + 14 + 22 + 6 + 16 = 122`, of which
(36), (105), (106), (122) are explicit margin steps; charged
**128/hop** (6 headroom over numbered steps, exactly the
address-audit items H1-H6 above). Encodings for the dim-40 prefix
(`ldp` offset, `lsr #24/#33`, `and #0xffffff/#0x3f`, `ubfx`,
shifted `orr`) assembled clean with clang `--target=aarch64` in
design notes. Occupancy `ldadd`s inline: outbound +1 enqueue
(21), inbound -1 after head store (25), receiver +1 before
publication (70), outbound -1 drain (78); empty iff 0, full iff
256, exact at all times.

## Destination sequence and per-DP ledger

Arrival (`cbz` at (7), or dest = source node, 0 hops): `ldp`
head/tail (1), `madd` slot (1), `ldp` hash words (1), slot
extraction `and/lsl/lsr/orr` (4), table slot address `lsl #6` +
`add` (2), head advance/mask/store (3), occupancy `ldadd -1`
(1) = 13 fixed, inside the flat **32** destination-fixed charge
(19 margin for compare/housekeeping; probe compare itself is in
the probe allowance). The owed-counter/credit-return work for
the final drain is **not** double-counted here: it is the final
hop's (79)-(106) charge inside `40 x 128` (arrival via an inbound
ring), and a 0-hop source-ring arrival owes no credit return.
Probe/insert: linear probing, 16 instructions/probe (checklist
generous price), flat 256/DP allowance (16 probes;
E[probes] 1.13 expected load, 1.70 cap load). Probe cap 1024 for
the worst-case bound: tail `~2^-1536`/insert at cap load,
`~2^-1442` over all cap inserts, success loss negligible vs the
`2.5e-4` margin. Probe compare sequence, at most 16
instructions per probe inside the flat 256/DP allowance
(arriving `X` words `aX0..aX3` in registers from the
descriptor; table base `2^61`-aligned, wrap mask in a
register hoisted inside destination-fixed):
(1) `ldr id_hi, [slot, #40]`; (2) `tbz id_hi, #63, empty`
(tag bit 127 clear iff slot empty; insert stores `3 stp`
inside the destination-fixed margin); (3) `ldp sx0, sx1,
[slot]`; (4) `cmp sx0, ax0`; (5) `b.ne advance`;
(6) `cmp sx1, ax1`; (7) `b.ne advance`;
(8) `ldp sx2, sx3, [slot, #16]`; (9) `cmp sx2, ax2`;
(10) `b.ne advance`; (11) `cmp sx3, ax3`;
(12) `b.eq collision`; advance: (13) `add slot, slot, #64`;
(14) `and slot, slot, table_mask`; (15) `subs probes_left,
probes_left, #1`; (16) `b.ne probe_loop` (fall-through is
the probe-cap drop after owed accounting). Word order
`x0,x1,x2,x3` with early exit: `X0` is a full-entropy 64-bit
word, `X3` carries only 28 bits under the DP condition, so
an occupied probe mismatches at `X0` except with probability
`2^-64`. A truncated/prefix or index match never stops or
aborts alone: only full-`X` equality (all four words) with
distinct trail IDs is a collision, and probing continues on
any word mismatch (Cheon v24 gate). Alias frequency from
cross pairs at production counts: expected `2^91.77`
records give `2^182.54` pairs (cap `2^93.5` records,
`2^186` pairs); distinct records sharing the 95-bit home
index: `2^87.54` expected pairs, routine probing charged in
the probe allowance; sharing `X0` anywhere: `2^118.54`
pairs; actually-compared `X0`-alias pairs (same home index
and same `X0`, generous x16 displacement factor for linear
probing): `< 2^27.54` expected, `< 2^31` at cap, each at
most 7 instructions beyond the `X0` compare and inside the
16/probe sequence above, `< 2^24` equivalents at cap. On
full-`X` match the arriving record is consumed, not
inserted; the stored record is unchanged. Equal trail IDs
(stored vs arriving, compare at most 5 instructions inside
the destination-fixed margin) is a duplicate descriptor:
dropped, no notice, no stop. Same trail cannot emit two
DPs; distinct-ID same-start and coefficient-difference-0
degenerates are specified in proof.md (Collision handoff).

## Collision handoff to the solver (2026-12-22)

Solver context at root node 0; both collision sides are
delivered end-to-end (Cheon v25 gate). On a verified
collision (full-`X` match, distinct IDs) the detecting home
node, single writer for its shard, first initiates the stop
flood (proof.md Early stop; not gated on solver
verification), then packages a 64B notice
`X | stored trail ID | arriving trail ID`: notice-sent flag
check/set (3), `ldp` stored ID, `ldp` arriving ID from the
descriptor, 4 `stp` stores, margin — at most 16
instructions. Enqueue on the parent-edge priority control
ring at most 32: parent computed as `cur & (cur - 1)`
(clears the lowest set bit; depth `popcount(cur) <= 40`),
slot address, `ST64B`, tail add/mask/store, occupancy
`ldadd +1`, `stlr` publish, doorbell store — the priced
publish/doorbell pattern of transport (69)-(74), no
scheduler semantics stipulated on ordinary stores. If the
detecting node is the root, the notice is stored directly
in the solver mailbox by the same sequence. Each node
forwards the first notice it generates or receives toward
its parent and suppresses later ones (flag check at most 8
instructions; at most 41 received per node — its own plus
at most 40 tree children, root children being the 40 powers
of two), at most 128 instructions per forwarded message,
the stop-flood per-message price. Per-link control rings
hold at most one stop token and one notice per directed
edge under first-forward suppression (4 slots x 64B x 40
links `= 10240` B, inside the allocated waiter/control
`2^18` B per node; peak-memory bound unchanged). Control
service runs before data queues, stop tokens before
notices, so notice traffic cannot delay the stop flood and
the overshoot bound is unchanged. Root solver dequeue at
most 32, acting on the first notice only; at most 40
child-edge notices can reach the root, the rest dropped by
flag check. Single-notice delivery at most
`16 + 32 + 40x128 + 32 = 5200 < 2^13` instructions, inside
the former `2^20` notice allowance. Duplicate bound:
at most one notice generated per home node and at most one
forwarded per node, so at most `2^40` forwarded messages
worst case (`2^47` instructions `= 2^37` equivalents);
matches after the local notice-sent flag is set — including
in-flight descriptors and post-stop arrivals, which the
sink still drains with owed accounting per Liveness — are
suppressed by a 3-instruction flag check inside the
destination-fixed margin. Expected case: one notice, at
most 40 hops. Solver recovery from the delivered IDs only
(trail-start PRF replay, batch-lane rewalk of both trails,
endpoint verification against the notice `X`, coefficient
solve, `[x]P = Q` verification), its restated charge
(expected recovery `< 2^54` equivalents; the former `2^20`
covered notice plus final solve, not the rewalk), and the
degenerate `b1 = b2` handling are specified in proof.md
(Collision handoff and recovery); claim `126.37` unchanged.

Per-DP total: 4608 hash + 32 formation + `40 x 128` routing +
32 destination fixed + 256 probe allowance = **10,048**
instructions/DP, amortised `2^-22.71` instructions/step at
`theta = 2^-36`; per-step ledger (928.5) and score (126.364)
unchanged at quoted precision. Worst case (probe cap 1024)
per-DP 26,176, still dominated by cap steps (worst-case bound in
proof.md unchanged). Sensitivity: per-DP total x1000 moves the
score `< 10^-6` bits (SENSITIVITY.md).

## Verification (design notes + experiment port DONE 2026-12-22)

`verify_routing_hop.py`: dest/slot extraction exact (20,002
cases); link selection + dimension-order routes exact (20,000
random dim-40 routes, hops = popcount `<= 40`, strictly
increasing links); waiter pack/unpack exact (41 rings x 40
links); queue/credit sim (dim-4 analogue, cap 8/batch 4):
128/128 delivered in the recorded run, credit conservation
held+ring+in-flight+owed = cap per link asserted; contention sim
(cap 4/batch 2, convergent): 64/64 delivered, 54 parks = 54
resumes, waiter max 4, exactly-once debit and stale-tail
overwrite asserted throughout; cumulative mailbox overwrite +
re-service exact (telescoping diff, repeat service adds 0).
Ported 2026-12-22 into `experiment.py` routing_checks (seeded):
blocked flag is an explicit per-ring flag word set (46) / cleared
(63) / read by guard (110)-(112), source-ring injection,
delayed-mailbox scenario (7-round delay, 64/64 delivered, 46
parks=resumes, max outbound occupancy 1 <= ring cap), capacities
enforced, credit conservation incl. pending mailbox diff asserted
every round; descriptor 4,002 cases/seed, routes 2,000/seed,
waiter pack 4,920 cases; seeds 0/1/20261222/max + isolated pass.
Collision handoff ported 2026-12-22 into `experiment.py`
collision_checks (item 9 in proof.md): probe word-compare
sequence with alias-before-genuine, prefix match never stops,
both-IDs notice, duplicate/self/suppression, dim-10
forwarding-suppression analogue, IDs-only recovery at toy
scale, alias/charge arithmetic.

## Liveness and early stop (2026-12-22)

Proved in proof.md (Routing) under the stated eventual-service
and control-latency premises (accepted v18 pattern): parked
states are exactly forwarding park (37)-(46), source-ring-full
walker stall, and bounded dispatcher/credit-return sequences;
destination probe/insert and transport never park; wait-for
edges go from arrival link `l` to a strictly higher link or the
sink (dimension order), so the wait graph is acyclic and
induction from link 39 down gives eventual delivery or
probe-cap drop. Early stop: priority stop-token flood over a
spanning tree (`< 2^47` equivalents), stop-flag check before
each batch iteration (`< 5e-5` instr/step), overshoot at most
flood-latency work (`< 2^46` equiv) + one batch iteration/node
(`< 2^56` equiv) + in-flight descriptors (`< 2^54.3`, already
charged); detection delay `<= 2^92` total steps. Collision notice
delivery (above) rides the same control rings at lower
priority than stop tokens, first-forward suppressed, so it
neither delays the flood nor adds walker overshoot; solver
verification does not gate stopping. Experiment
item 8 checks this arithmetic and link monotonicity, item 9
the collision handoff. The
doorbell invocation accounting is pinned above under the
stated eventual-service premise (accepted v18 pattern).

## Preprocessing broadcast and init (2026-12-22)

Step-table broadcast uses the parent tree `parent(n) = n & (n-1)`
(`2^40 - 1` edges, depth <= 40, root children the powers of
two), the same tree as the collision notice. The root builds
the table once (Shamir pair mul per entry, proof.md Algorithm);
every other node receives the full `2^28`-entry replica exactly
once from its parent in `2^16`-entry chunks (`2^12` chunks/edge,
at most 4 in flight per edge under chunk credits, initial 4),
forwards each chunk to its children only after its receiver
descriptor is published, and acks its parent after all chunks
are received and forwarded; the walk starts only after the
root's ack tree completes. Sender per entry: `LD64B` + remote
`ST64B` into the receiver replica slot (transport step (69)
pattern, receiver replica base a per-edge context register) +
2 address adds + 16x-unrolled loop control = 4.125
instructions/entry copy, `(2^40-1) x 2^28` copies. Per chunk
per edge: sender descriptor/publish 32 (credit check, 64B
chunk descriptor into the receiver descriptor ring, occupancy
`ldadd`, tail advance/mask, `stlr` publish, doorbell store) and
receiver 32 per receiver (guard, descriptor load, head
advance, occupancy decrement, chunk-bitmap set, cumulative-
mailbox credit return + doorbell). Descriptor ring 8x64B +
512B bitmap per node inside the allocated waiter/control
`2^18` B; peak bound unchanged. Seed distribution and ack
convergecast 128/edge each. Broadcast total `2^70.045`
instructions. Queue/ring/descriptor init per node (field
writes after zeroing, outbound credits 256, broadcast credits
4, mailbox/waiter words, flags) charged 4096/node plus
8/walker, `2^59.011` instructions total; zeroing of table,
rings, walker and control regions at 2.125/store (16x unroll:
16 `ST64B` + 16 address adds + `subs` + `b.ne` per 16 stores)
is itemised in proof.md Cost ledger. No scheduler semantics
are stipulated on ordinary stores; publish/doorbell/credit
writes are the priced steps above, under the doorbell
invocation premise/accounting pinned above.

## Open items (not proved here)
- None in routing.
