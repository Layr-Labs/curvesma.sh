# Wave backpressure: bounded early-stop overshoot (v44-cheon)

Part of the v44-cheon proof. Generation waves fix the v26
rejection, and the parked-generator accounted trigger
(stall-demand.md) fixes the v27 liveness rejection of those
waves: G-1 generators wave-waiting on type-13 while one
laggard below quota filled its 16-block pipeline with
requests stranded in small root-to-shard buckets, its single
counted demand meeting neither the pinned threshold nor the
tail trigger, and the wave-end drain needing all G type-13
records the laggard could not reach without it. Wave-parked generators (issue continuation registered in its
64 B activity descriptor, type-12 release wait, routing.md; P is root
accounting bitmap, not an OS park) now count in set P toward
the stall trigger, repeatedly, until the laggard reaches
quota (phase 2 below). Wave completion is a **join** of two
independent conditions at the root -- ack total exactly W and
|P| = G -- in either order (phase 5): a type-11 ack enqueued
under outbox occupancy below 63 can overtake a pending type-13
(below 62) from the same leaf at occupancy 62, and the marker
cascade is not gated on type-13 counting, so acks can total W
before the last type-13 is counted. Neither condition alone
clears P, advances the root wave, or releases. The v26 rejection was:
the expected-work figure used the stopping-time expectation
1.772 sqrt(N_H) opened leaves, but v26 routing guaranteed only
eventual scheduling. Verification/notification delay could let
queues drain and refill while generators issued further blocks,
in the worst interleaving up to the 6 sqrt(N_H) cap, before a
STOP became visible; bounding queued-plus-generating leaves did
not bound leaves generated during that delay. Generation is
therefore credit-limited by completed
verification: no generator may issue wave w+1 leaves until
every wave-w leaf is resolved (inserted, or genuine-collision
resolved) and no STOP is latched. Delay then costs latency
only, never leaves. No bounded-delay scheduling premise is
used anywhere; the scheduler assumption remains eventual
scheduling of runnable threads (liveness only).

## Parameters

Generators G = 2^20, block size M = 2^20 leaves (proof.md
step 4, unchanged assignment and alternating baby/giant order).
One **wave** is a per-generator quota of B = 2^48 blocks
(2^47 baby + 2^47 giant, order swapped for odd g as before),
i.e. Q = B x M = 2^68 leaves per generator and
W = G x Q = 2^88 leaves per wave, exactly half baby, half
giant. Waves are numbered w = 0, 1, ...; the final wave
w_f is preassigned from the cap schedule, has per-generator
quota equal to that generator's remaining blocks (the last
block truncated as in step 4), total W_f <= W, and uses the
existing EOF/done cap-drain instead of a release (below).
Per-generator total block quotas differ by at most 2 blocks,
so every generator participates in every wave before w_f.
Waves to cap: at most ceil(6 sqrt(N_H)/W) = 1,769,906,445
< 2^30.722. Expected opened waves started at most
E[min(T,cap)]/W + 1 = 2^28.962 + 1, where T is the oracle
stopping leaf below and E[min(T,cap)] = 1.772415 sqrt(N_H)
= 2^116.962 opened leaves. Wave indices fit the 64-bit
fields below with 33 bits to spare; no counter wraps.

## Messages and state (existing fabrics only, no new channels)

Three priority record types are added in the free 4-bit type
space (routing.md layout, 48-byte records, payload 220 bits),
plus one chunk-header flag:

- **Type 13, wave-end** (admit subfabric, generator leaf to
  root, destination sentinel 2^63-1): payload bits 0..63 =
  wave w, rest zero. Sent once per generator per non-final
  wave after quota issue and comb flush-all (phase 1).
- **Wave marker** (collision bulk channels): a type-3
  control chunk, header flag bit 4 set (bits 0..3 remain
  stall-flush/stall-ack/STOP/TERM), header word 1 = wave w,
  count 0. Published after the producer's wave-w data chunks
  on that channel; per-channel FIFO therefore orders it
  after every wave-w record from that producer.
- **Type 11, wave-resolved ack** (admit subfabric upward,
  destination sentinel): payload bits 0..63 = wave w,
  bits 64..191 = resolved-leaf count for the sender's
  subtree (128 bits; a home count is at most W = 2^88, a
  subtree sum at most W), rest zero. Homes send one per
  wave; aggregators send one aggregate per wave.
- **Type 12, wave-release** (control down, destination-
  directed to the generator subtree, not broadcast):
  payload bits 0..63 = completed wave w, rest zero. Root
  publishes only on its L2-half-0 control channel, that L2
  only to L1 subtree 0, that L1 only to its 2^20 generator
  leaves (addresses below 2^20). Types 6/7 (STOP/TERM)
  remain full broadcasts; type 9 remains comb-root only.

Bounded new state, all zeroed at initialisation (charged
below): per generator 128 B (current wave, blocks issued
this wave, blocks assembled this wave, quota this wave,
released-wave word, wave generation word, type-13 pending
slot state/wave, padding); per home leaf 48 B (128-bit
received-this-wave count, ack state byte + pending wave,
padding); per aggregator/root admit up-forwarder 64 B
(current wave, ack child count, 128-bit resolved sum,
marker child count for bulk up-forwarders, padding; the root's
padding holds the one-byte **ack-complete flag** below, so no
new state word exists); at the root additionally a 2^20-bit
type-13 bitmap (128 KiB) with running count |P|, and root-control handoff words for
wave-complete (flag + wave) and wave-end stall triggers
(counter), written solely by the root admit forwarder like
the TERM flag. No per-leaf, per-home-table, or per-wave
history state exists anywhere.

## Protocol

**Phase 1, issue gate.** The issue thread may issue a block
of wave w only if blocks issued this wave is below quota
(2^48, or remaining quota in w_f) and the stop word is
clear (existing per-block poll, plus a 4-instruction quota
compare/increment per block, charged below). Wave 0 is
authorised by the step-2 start barrier. On reaching quota
in a non-final wave the issue thread (a) flushes all dirty
comb bulk buckets (flush-all scan, as at window-full),
(b) sets the type-13 pending slot and dispatches home insert,
which enqueues the type-13 record under admit-outbox
occupancy limit below 62 (demand's limit; admit below 61,
ack below 63, stop/done below 64, so stop/done always fit),
retrying on every outbox dequeue with grant/reply scanned
first and any pending demand from the same generator
enqueued before the type-13 (insert scan order grant, reply,
demand retry, then type-13/ack; stall-demand.md ordering),
exactly as the demand slot; the slot is never
overwritten, and the next type-13 cannot arise before
release, so one slot suffices. No enqueue order between this
pending type-13 and the same leaf's type-11 ack is assumed:
at admit-outbox occupancy 62 the type-13 (limit below 62)
stays pending while the ack (below 63) enqueues first; the
join in phase 5, not outbox order, is what makes that safe; then (c) registers waiter on wave generation word by
generation-wait order (load generation, check released wave /
stop word, register with loaded snapshot; leaf control
claims issue on release). Waiting issue blocks nothing
else at the leaf: assembly, response consumer, admission,
service, part consumer, home insert and control threads all
continue, so pipeline blocks assemble and regenerations are
serviced while the barrier waits. In the final wave the
existing quota-exhaustion path runs instead (final demand,
comb bulk EOF, collision bulk EOF, done aggregation, TERM);
no type-13, marker, ack or release is used for w_f, and the
cap quota itself is the bound.

**Phase 2, comb drain and parked trigger.** The root admit
forwarder counts type-13 records in the parked set P (the
bitmap plus running count, stall-demand.md): source below
2^20 asserted, wave must equal the root's current wave, a
duplicate bit is an idempotent drop, a stale/future wave is
a fail-stop abort before mutation; a new bit enters P and
clears the sender's D tag, preserving P/D/E disjointness,
and the accounted trigger check |E| + |P| + |D| >= 2^20
(D nonempty) runs after that update and after every demand
update. P is **retained** across accounted and demand
triggers (only D/cycle reset), so a laggard that is still
below quota after one parked stall wave demands again after
its next 16 blocks and refires the trigger; P is cleared
only at the both-complete wave-complete transition, before
release (phase 5/6, stall-demand.md) -- in particular an ack
total of W reached while |P| < G does not clear P, advance
the root's current wave, or make the outstanding type-13
records stale: they still carry the root's current wave and
are counted normally when they arrive. At |P| = G the
forwarder increments the separate wave-end stall-trigger
counter in the root-control handoff and `ldadd`s the
root-control event generation once, then runs the phase-5
join check; if acks are incomplete P is simply retained.
Root control runs one additional serialised stall wave per
such trigger (triggers counted, never coalesced, none
discharging another: a parked wave's snapshot need not
include chunks flushed before later type-13 records, and a
demand wave need not include the laggard's stranded
buckets). Type-13 enters P only, never D/E, and does not
reset any demand slot, rate limit or cycle count; parked
waves are charged in the 1.60/digit stall publish bound
(at most 2^44 + 1 per wave, stall-demand.md), wave-end
waves in the wave ledger below. Because each generator
flushed its comb buckets before its type-13 was enqueued,
and the wave-end stall wave starts only after all G
type-13 records reached the root, every wave-w comb request
chunk is inside the roots' stall snapshots (the demand
snapshot argument), so stranded small buckets in the comb
fabric are flushed and every wave-w pipeline block can
assemble; likewise a parked wave's snapshot includes chunks
flushed before each demand in D and each type-13 in P, so
the laggard's stranded root-to-shard buckets drain and its
16 pipeline blocks assemble (liveness proof,
stall-demand.md). A stall wave already active or queued
from counted demands or parked triggers does not discharge
the wave-end obligation; the wave-end wave runs after it.
If acks already total W when |P| reaches G, root control may
release before that wave-end wave runs (phase-6 priority):
it is then redundant, since ack total W proves every wave-w
leaf assembled and resolved, so no wave-w comb bucket is
stranded; running it after release only flushes small
wave-(w+1) buckets early, is charged as the one wave-end
wave below, and discharges no later trigger (triggers are
counted, never coalesced, so a later demand's own wave still
runs after its snapshot). The same release-before-wave-end-
wave order was already possible when acks completed last.

**Phase 3, collision marker cascade.** The generator
assembly thread counts blocks assembled this wave; at quota
it flushes its collision bulk bucket (partial chunk
published under reserved credit) and publishes the wave
marker on its bulk up channel, then resets the count. The
cascade is gated only on assembly quota and marker counts,
never on type-13 counting, |P|, or the wave-end stall wave:
a generator can assemble its quota (pipeline already
delivered) while its type-13 is still pending in its outbox,
so markers and acks can complete before |P| = G. The stall
wave is needed only in schedules where assembly is stranded,
and there it is the parked trigger, not marker gating, that
drains the buckets. The
L1-subtree-0 bulk up-forwarder counts markers from its
2^20 generator channels (data chunks from a channel are
processed before its marker, per-channel sequence); at G it
flushes its up bucket and publishes one marker to L2 half
0. That L2 counts 1 marker (only subtree 0 originates
leaves; other L1/L2 up-forwarders expect 0 markers and send
none, so no marker can run ahead of its wave), flushes, and
publishes one marker to the root. The root bulk forwarder,
on that marker, knows every wave-w collision record has
reached it: it flushes both down buckets and publishes a
marker on each L2 down channel after the data. Each L2
down-forwarder on marker flushes its 2^31 down buckets and
publishes a marker to every L1; each L1 down-forwarder
flushes its 2^31 home buckets and publishes a marker to
every home leaf. Marker/partial-flush publishes use the
existing 2-chunk credit windows; a credit-waiting forwarder
retains the marker/head record exactly as routing.md
specifies and resumes exactly once. Forwarders validate the
marker wave against their current wave (advance on
completion); excess or wrong-wave markers are fail-stop
aborts before mutation. Down markers cannot run ahead:
marker w+1 is published by the root only after wave w+1
records reached it, which requires release w, which
requires both ack total W and |P| = G for wave w (phase 5),
hence every home's ack w, hence marker w consumed at every
home. Bulk forwarders advancing their marker wave on marker
completion is safe for the same reason as aggregator ack
advance (phase 5): marker w+1 cannot exist before release w.

**Phase 4, home resolution and ack.** Home insert adds each
bulk chunk's header record count to its received-this-wave
count exactly once, when the chunk is first consumed (4
instructions per chunk: extract, 128-bit add, store; a
mid-chunk pending pause retains the cursor and a chunk-
counted flag, so resume never re-adds). It consumes the
marker chunk only after every prior bulk chunk is fully
processed and the pending table is empty; while a
regeneration is pending the marker stays at the bulk ring
head with credit withheld and grant/reply consumption
continues with priority (existing bulk-pause semantics), so
arbitrary verification delay delays the ack, never loses
it. At marker consumption every wave-w leaf routed to this
home is resolved: inserted normally (including same-side
fingerprint matches, false fingerprint matches and aliases
after reply bit 0 and probe-resume insertion, step 7
unchanged), or genuine-resolved (reply pair collected,
STOP pair enqueued in the admit outbox before the ack, or
dropped locally under the per-home stop-sent flag when an
earlier genuine pair from this home already went up). The
home then enqueues one type-11 ack with count =
received-this-wave under outbox limit below 63, retaining
it in the ack pending state and retrying on outbox dequeue
(grant/reply first) if the outbox is full; on enqueue it
resets the received count to 0. This ack may enqueue ahead
of the same leaf's still-pending type-13 (occupancy 62:
ack limit below 63, type-13 limit below 62); that overtaking
is explicitly permitted and handled by the root join, and
the type-13 slot stays pending, retrying on dequeue, until
occupancy falls below 62. One pending ack suffices:
ack w+1 requires marker w+1, which requires release w,
which requires ack w aggregated at the root and |P| = G. If the stop
word is set before enqueue, the ack is dropped; the run is
stopping and no release is needed or sent.

**Phase 5, ack aggregation and the root join.** Each L1
admit up-forwarder sums type-11 counts from its 2^31 home
leaves and counts ack records; each L2 sums aggregates from
its 2^31 L1s; the root admit forwarder sums the 2 L2
aggregates. Wave field must equal the aggregator's current
wave and child count must not exceed the child total;
violations are fail-stop aborts before mutation (channels
are exactly-once, so a duplicate ack cannot occur without a
protocol bug; there is no silent double-count path). On the
last child ack an L1/L2 aggregator publishes one aggregate
ack upward (immediate flush; credit wait retains the
aggregate record in its counted retained slot), resets
sum/count, and advances its **ack wave only**. That advance
needs no join of its own (root-only gating): aggregators
forward type-13, demand, stop and done records
wave-agnostically, with no wave validation outside the root
(routing.md dispatch), so a delayed type-13 w passes an
already-advanced aggregator unchanged; and ack w+1 cannot be
generated before release w, which the root withholds until
the join below, so the advanced ack state sits idle and can
accept nothing early. The same holds for bulk marker
forwarders (phase 3) and homes (received count reset on ack
enqueue; marker w+1 needs release w).

Root state for the join, all written solely by the serial
root admit forwarder (the same thread that counts type-13
in P and sums the root acks, so every update and check below
is atomic with respect to the others): current wave w,
|P| with its bitmap, root ack child count and 128-bit ack
sum, and the ack-complete flag (initially clear). Two events
can complete a condition, and each ends by running the same
join check:

- **Ack completes first.** On the second L2 aggregate the
  root validates wave = w and total exactly W (any other
  total, excess child, or wrong wave is a fail-stop abort
  before mutation), sets ack-complete, and join-checks. If
  |P| < G nothing else happens: P and |P| are retained, the
  current wave stays w, no wave-complete handoff is written
  and no release is sent; the root simply holds the
  ack-complete state. Accounted-trigger accounting is
  unchanged in this state (P retained, D/E as usual), and
  each later type-13 w is counted into P normally -- it is
  current-wave, never stale, however long the ack total has
  been complete. The last one makes |P| = G, fires the
  wave-end trigger (phase 2), and its join check succeeds.
- **Type-13 completes first.** At |P| = G with ack-complete
  clear, the wave-end trigger fires and the join check
  fails; P is retained at |P| = G (duplicate type-13 bits
  remain idempotent drops and refire nothing) until the ack
  total reaches W, whose join check then succeeds.

**Both-complete transition (exactly once).** The join check
fires iff ack-complete is set **and** |P| = G. In that
order, atomically in the forwarder: zero the P bitmap,
reset |P| to 0, clear ack-complete and reset root ack
count/sum, advance current wave to w+1, then write
wave-complete flag + completed wave w in the handoff words,
release-store the flag, and `ldadd` the root-control dispatch
generation once (zeroing charged below). It fires exactly
once per wave: firing resets both conditions and advances
w, so no later record can re-fire it for w, and the next
firing needs ack-complete and |P| = G afresh for w+1, which
need release w first. Idempotence: duplicate type-13 within
wave w (bit already set) is a drop with no count, trigger
or join change; duplicate release is dropped at generators
(phase 6). A type-13 with wave below the root's current
wave (post-transition) or above it remains a fail-stop
abort before mutation, and is unreachable legitimately:
the transition requires |P| = G, i.e. every generator's
sole type-13 w already counted, on exactly-once channels,
so no copy of it can still be in flight; a future-wave
type-13 would need release w, which needs the transition.
Each leaf record is counted exactly once: routed to exactly
one home, in exactly one chunk header, summed once per
level; ack total W therefore still proves resolution of
every wave-w leaf, whenever it is reached.

**Phase 6, release.** Root control priority is STOP, then
TERM, then wave-complete release, then stall waves. The
wave-complete handoff exists only after the both-complete
transition, so release is gated on ack total W **and**
|P| = G, never on either alone. On
wave-complete w with STOP and TERM clear and w not final,
it broadcasts type-12 release w down the generator path
above (retained-cursor credit waits as for STOP/TERM; the
L1 fanout checks the stop word before each publish). Each
generator leaf control thread, on release w: if w is below
its current wave, drop idempotently; if w equals its
current wave and quota is exhausted, advance current wave
to w+1, reset issued/assembled counts, set quota, increment
the wave generation word and dispatch the issue thread; if w is
above its current wave, fail-stop abort (root releases are
sequential, so this cannot occur without a bug). The issue
thread rechecks stop word and quota after dispatch before
issuing any wave w+1 block. A release reaching a generator
after STOP latched is dropped by the stop-word check at
fanout, leaf control, or issue, whichever comes first.

## Why the overshoot is now bounded

**Drain invariant.** Release w is sent only after the
both-complete transition, hence after resolved total W and
after every generator's type-13 w has been counted. A pending regeneration slot exists iff its
candidate leaf is unresolved (not inserted, reply not
collected); an in-flight admit/part/grant/reply implies a
nonempty pending slot at its home (the existing TERM
argument); a comb regeneration fetch implies a service
entry, which implies a pending slot. Hence at release w
there is no pending genuine, alias, or fingerprint
verification arising from waves up to w, and every such
leaf is inserted (genuine candidate excepted, next
paragraph). Verification delay inside the wave is
unbounded and harmless: it delays marker consumption, ack,
aggregation and release, while the issue gate holds every
generator at quota. Queues draining and refilling cannot
create leaves; queued records are wave-quota leaves already
counted, and no leaf beyond quota exists to enqueue.

**STOP ordering.** If a genuine collision occurs in waves
up to w, the winning home enqueues its STOP pair before its
ack w in the same outbox; at each aggregator the single
admit up-forwarder forwards the winning pair upward before
it can generate the aggregate containing that home's ack
(per-channel order at the home, aggregate only on last
child ack), and likewise at the root. The root STOP flag
(mask = 3, both IDs) is therefore latched before the ack
total reaches W, hence before ack-complete is set and
before the join can fire in either order (a last type-13
arriving after ack-complete cannot outrun a STOP already
latched), root control checks STOP before release, and no
release w is ever sent. The transition still clears P and
hands off wave-complete under a latched STOP; only the
release is suppressed, uniformly. Partial
pairs never release or stop anything (step 7 unchanged).

**Leaf bound.** Order leaves wave by wave (any fixed order
inside a wave) and let T be the first prefix length whose
leaf set contains an opposite-side class collision, capped
at L_cap = 6 sqrt(N_H). The first wave containing a
collision is the wave containing leaf T, generation stops
at that wave's end with no release, and total generated
search leaves are at most min(T, L_cap) + W - 1 < min(T,
L_cap) + W (final-wave partial quota only improves this).
Regenerated stored/candidate leaves are verification work
already charged in the alias/fingerprint/handoff budgets,
not new search leaves. Therefore expected opened generated
leaves are at most E[min(T,cap)] + W
= 1.772415 sqrt(N_H) + 2^88, with W/E = 2^-28.962
= 1.91e-9, adding log2(1 + 1.91e-9) = 2.8e-9 bits. This
replaces the v26 queued-plus-generating overshoot bound,
which is withdrawn: in-flight queues add zero generated
leaves beyond the wave quota.

**Success unchanged.** Block assignment, leaf sets per
wave, baby/giant balance per wave (exactly half/half before
the final wave), step sets, keys, table, probing and
verification are identical to v26; a wave is only a pause
point in issue order. Insertion order was already arbitrary
under routing; the cumulative inserted set after each wave
is the v26 set for the same leaf prefix, alias continuation
and probe-resume are retained, and verification before the
next wave cannot lose a collision (drain invariant + STOP
ordering). Cold success, gate, cap success and all loss
budgets are unchanged.

## Cost

Per non-final wave, itemised generously (publish = 320
equivalents per chunk per link, routing.md):

| Item | Instructions |
|---|---:|
| Home chunk-count adds, 4 x (W/1024 full chunks + 2^63 partial) | under 2^80.001 |
| Home acks, 2^63 x 416 (enqueue 32, publish 320, aggregator count/sum 64) | under 2^71.8 |
| Marker + partial-bucket flush publishes, 2 x 2^63 x 320 | 2^72.322 |
| Marker handling/scan at homes and aggregators, 64 x 2^63 | 2^69 |
| Generator quota checks, 4 x 2^68 blocks | 2^70 |
| Generator comb flush-all scan/publish, G x R x (6 + 1152) | under 2^45.762 |
| Wave-end stall wave, 320(RG + 4RS + 2R) + 192R | under 2^44.229 |
| Type-13 + release + marker/flush at generators, 2048 x G | 2^31 |
| Aggregator ack aggregates, 2^32 x 256 | 2^40 |
| Root bitmap zeroing + type-13 counting, 4352 + 16G | under 2^24.001 |
| Root join check, 4 per type-13 (flag load, |P| compare, branch) + 16 per wave (ack-complete set, join check on ack completion) = 4G + 16 | under 2^22.001 |
| **Total per wave, declared** | **at most 2^81** |

The join adds no message, channel or state word (flag in
existing root padding, initialised clear inside the init
bound below) and under 2^22.001 instructions/wave against
the declared 2^81, a relative 2^-59; recomputed score and
per-leaf ledger are unchanged at the stated precision.
Expected opened wave work is at most
2^81 x (2^28.962 + 1) instructions = 2^99.0 units after
dividing by C = 2000; relative to expected opened leaf work
E x 5874 instructions this is under 2^-19.5, adding under
1.9e-6 bits. Parked stall waves add at most
(2^44 + 1) x (320(RG + 4RS + 2R) + 192R) = 2^88.229
instructions per wave (stall-demand.md last-waiter bound),
0.391/digit inside the 1.60/digit stall publish bound and
the 25.20/digit declared publish bound, so the per-leaf
ledger is unchanged; charged again explicitly in the score
recomputation as a conservative double count, expected
parked work is at most 2^88.229 x (2^28.962 + 1)
instructions, adding 0.000290 bits. With the overshoot-leaf
and barrier terms, total added expected cost is 0.000290
bits: recomputed score 117.160915 (was 117.160625 before
wave terms), claim 117.22, margin 0.059085 bits, headroom
245 instructions/leaf (245.56 unrounded), per-leaf ledger
5874 unchanged. Worst case: at most 1,769,906,445 waves x
2^81 = 2^111.722 instructions = 2^100.722 units of wave
work plus at most 1,769,906,445 x 2^88.229 = 2^118.950
instructions = 2^107.832 units of parked work, generated
leaves at most the cap, so worst-case opened work stays at
most 2^123.99 units (recomputed 2^123.989). Latency (barrier waiting) is
not charged, as throughout; every instruction above is.
Initialisation of new state: at most 8 instructions per
home/aggregator/generator plus root bitmap zeroing, under
2^67 instructions, inside the declared init bound under
2^72.7 (recomputed about 2^72.60) and preprocessing bound
2^110.15 units, both unchanged. Added memory: 48 B x 2^63
homes + 64 B x (2^32 + 2) aggregators + 128 B x G
generators + 128 KiB root bitmap, under 2^69 bytes; queue
total stays under 2^80 bytes (now about 2^79.927) and peak
memory at most 2^126.01 bytes, unchanged. Leaf-local totals
become generator 632,344 B, non-generator 81,720 B
(table-routing.md).

## Deadlock, EOF, stall and stop interactions

No new dependency cycle: issue waits only on the wave
generation word; release depends on acks, acks on markers
and pending drain, pending drain on grant/reply/comb-
regeneration fabrics whose threads never wait on the issue
gate, markers on bulk forwarders sinking at home insert,
and the wave-end stall wave on the serialised stall
mechanism. Each fabric keeps its acyclic order and
thread separation; the barrier adds only the edge
ack-aggregation -> release -> issue, and issue is a source,
never a sink, in every other fabric. The join adds no cycle:
a root holding ack-complete waits only for type-13 records
whose path (outbox dequeue retry, wave-agnostic aggregator
forwarding) never waits on release, P clearing, or the root
wave advancing, and outboxes drain through aggregators that
forward admit records regardless of their ack-wave state; a
root holding |P| = G waits only for acks, whose marker path
likewise never waits on P. Fair scheduling then
gives liveness: parked stall waves drain a laggard's
stranded buckets until it reaches quota and waits
(stall-demand.md), comb drain assembles the pipeline,
markers reach homes, verification replies free pending
slots, acks aggregate, the second of ack-total-W / |P| = G
fires the join, release dispatches issue. EOF/cap: final wave
uses existing EOF/done/TERM with no release; a genuine
collision in the final wave still stops via STOP pair with
STOP > TERM. Stall/demand: counted demands, demand slot
and rate limit unchanged inside waves; the accounted
trigger counts wave-parked generators in P with D/E,
retained across triggers and cleared only at the
both-complete join, parked waves charged in the 1.60/digit
stall bound and the one wave-end wave per wave charged
above. STOP/TERM abandon the
barrier: issue dispatches on the stop word, dirty buckets are
dropped, in-flight markers/acks are dropped by stop-word
polling, and no release is sent after STOP (ordering
above) or TERM. Root-control event generation: wave events
add at most two `ldadd`s (issue-complete, wave-complete)
per wave, and at most one of each can occur while root
control is between generation load and registration, because
next wave cannot complete without its release; the
no-wrap argument is unchanged with +2 in the episode bound.

experiment.py mirrors this mechanism at scaled size
(generators, homes, aggregators, P bitmap, marker counts,
ack sums, ack-complete flag, join/release gate) under an
adversarial scheduler that delays verification, markers,
acks, type-13 records and STOP arbitrarily inside a wave --
markers are not gated on type-13 counting or the stall
wave, so ack completion can precede |P| = G in the scaled
runs -- asserting quota is never exceeded before
drain, overshoot at most one wave over the oracle, a
genuine collision in wave w prevents wave w+1 issue, alias
continuation across the barrier, duplicate type-13 /
release idempotence, and P cleared only at the both-complete
transition; plus the explicit ack-before-type-13
interleaving: one generator/home leaf at admit-outbox
occupancy 62 with type-13 pending, its type-11 ack enqueued
first (below 63), aggregators advanced, root ack total W
with |P| = G-1 holding ack-complete with no P clear, wave
advance, handoff or release and no abort, then outbox
drain, type-13 enqueue and arrival counted as current-wave,
|P| = G, wave-end trigger, join, P cleared and release only
then (and the symmetric |P| = G-first order, duplicate
type-13 drop, and post-transition stale type-13 abort with
state unchanged), counters mirrored exactly; and, composed with the 16-block
pipeline and dirty root-to-shard buckets below
full/quiescence/age thresholds (not whole-quota immediate
issue), the parked-laggard scenario: G-1 generators
type-13 parked, laggard window-full with stranded buckets,
parked trigger firing on the completing type-13 and
refiring on each later demand with P retained, stall drain
assembling the pipeline, laggard reaching quota, wave
completing and P clearing at the join, repeated for a second
wave and for two laggards, with P/D/E/cycle counters
mirrored exactly. score_check.py recomputes W, wave counts,
per-wave and parked cost, added bits and the recomputed
score.
