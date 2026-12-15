# Wave backpressure: bounded early-stop overshoot (v27-cheon)

Part of the v27-cheon proof. This file fixes the v26 rejection:
the expected-work figure used the stopping-time expectation
1.772 sqrt(N_H) opened leaves, but v26 routing guaranteed only
eventual scheduling. Verification/notification delay could let
queues drain and refill while generators issued further blocks,
in the worst interleaving up to the 6 sqrt(N_H) cap, before a
STOP became visible; bounding queued-plus-generating leaves did
not bound leaves generated during that delay. v27 therefore
makes generation itself credit-limited by completed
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
marker child count for bulk up-forwarders, padding); at the
root additionally a 2^20-bit type-13 bitmap (128 KiB) with
running count, and root-control handoff words for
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
(b) sets the type-13 pending slot and wakes home insert,
which enqueues the type-13 record under admit-outbox
occupancy limit below 62 (demand's limit; admit below 61,
ack below 63, stop/done below 64, so stop/done always fit),
retrying on every outbox dequeue with grant/reply scanned
first, exactly as the demand slot; the slot is never
overwritten, and the next type-13 cannot arise before
release, so one slot suffices; then (c) parks on the wave
generation word by the generation-park order (load
generation, check released wave / stop word, park on the
loaded generation). Parking the issue thread blocks nothing
else at the leaf: assembly, response consumer, admission,
service, part consumer, home insert and control threads all
continue, so pipeline blocks assemble and regenerations are
serviced while the barrier waits. In the final wave the
existing quota-exhaustion path runs instead (final demand,
comb bulk EOF, collision bulk EOF, done aggregation, TERM);
no type-13, marker, ack or release is used for w_f, and the
cap quota itself is the bound.

**Phase 2, comb drain.** The root admit forwarder counts
type-13 records in the bitmap: source below 2^20 asserted,
wave must equal the root's current wave, a duplicate bit is
an idempotent drop, a stale/future wave is a fail-stop
abort before mutation. At count G it resets bitmap/count,
increments the wave-end stall-trigger counter in the
root-control handoff, and `ldadd`s the root-control wake
generation once. Root control runs one additional
serialised stall wave per such trigger (stall-demand.md
mechanism unchanged; wave-end triggers are counted, never
coalesced, and are separate from counted-demand triggers:
type-13 does not enter D/E, does not reset any demand rate
limit, and the 0.60/digit stall publish bound is unchanged,
wave-end waves being charged in the wave ledger below).
Because each generator flushed its comb buckets before its
type-13 was enqueued, and the stall wave starts only after
all G type-13 records reached the root, every wave-w comb
request chunk is inside the roots' stall snapshots (the
demand snapshot argument), so stranded small buckets in the
comb fabric are flushed and every wave-w pipeline block can
assemble. A stall wave already active or queued from
counted demands does not discharge this obligation; the
wave-end wave runs after it, still before any release,
because release requires phase 5 completion, which stranded
comb buckets would prevent.

**Phase 3, collision marker cascade.** The generator
assembly thread counts blocks assembled this wave; at quota
it flushes its collision bulk bucket (partial chunk
published under reserved credit) and publishes the wave
marker on its bulk up channel, then resets the count. The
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
existing 2-chunk credit windows; a credit-parked forwarder
retains the marker/head record exactly as routing.md
specifies and resumes exactly once. Forwarders validate the
marker wave against their current wave (advance on
completion); excess or wrong-wave markers are fail-stop
aborts before mutation. Down markers cannot run ahead:
marker w+1 is published by the root only after wave w+1
records reached it, which requires release w, which
requires every home's ack w, which requires marker w
consumed at every home.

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
resets the received count to 0. One pending ack suffices:
ack w+1 requires marker w+1, which requires release w,
which requires ack w aggregated at the root. If the stop
word is set before enqueue, the ack is dropped; the run is
stopping and no release is needed or sent.

**Phase 5, ack aggregation.** Each L1 admit up-forwarder
sums type-11 counts from its 2^31 home leaves and counts
ack records; each L2 sums aggregates from its 2^31 L1s;
the root admit forwarder sums the 2 L2 aggregates. Wave
field must equal the aggregator's current wave and child
count must not exceed the child total; violations are
fail-stop aborts before mutation (channels are exactly-once,
so a duplicate ack cannot occur without a protocol bug;
there is no silent double-count path). On the last child
ack the aggregator publishes one aggregate ack upward
(immediate flush; credit park retains the aggregate record
in its counted retained slot), resets sum/count, and
advances its wave. The root, on total exactly W (a total
different from W is a fail-stop abort), writes wave-complete
flag + wave in the handoff words, release-stores the flag,
and `ldadd`s the root-control wake generation once. Each
leaf record is counted exactly once: routed to exactly one
home, in exactly one chunk header, summed once per level.

**Phase 6, release.** Root control priority is STOP, then
TERM, then wave-complete release, then stall waves. On
wave-complete w with STOP and TERM clear and w not final,
it broadcasts type-12 release w down the generator path
above (retained-cursor credit parks as for STOP/TERM; the
L1 fanout checks the stop word before each publish). Each
generator leaf control thread, on release w: if w is below
its current wave, drop idempotently; if w equals its
current wave and quota is exhausted, advance current wave
to w+1, reset issued/assembled counts, set quota, increment
the wave generation word and wake the issue thread; if w is
above its current wave, fail-stop abort (root releases are
sequential, so this cannot occur without a bug). The issue
thread rechecks stop word and quota after wake before
issuing any wave w+1 block. A release reaching a generator
after STOP latched is dropped by the stop-word check at
fanout, leaf control, or issue, whichever comes first.

## Why the overshoot is now bounded

**Drain invariant.** Release w is sent only after resolved
total W. A pending regeneration slot exists iff its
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
(mask = 3, both IDs) is therefore latched before wave-
complete w can be handed off, root control checks STOP
before release, and no release w is ever sent. Partial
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

Per non-final wave, itemised generously (publish = 160
equivalents per chunk per link, routing.md):

| Item | Instructions |
|---|---:|
| Home chunk-count adds, 4 x (W/1024 full chunks + 2^63 partial) | under 2^80.001 |
| Home acks, 2^63 x 256 (enqueue 32, publish 160, aggregator count/sum 64) | 2^71 |
| Marker + partial-bucket flush publishes, 2 x 2^63 x 160 | 2^71.322 |
| Marker handling/scan at homes and aggregators, 64 x 2^63 | 2^69 |
| Generator quota checks, 4 x 2^68 blocks | 2^70 |
| Generator comb flush-all scan/publish, G x R x (6 + 640) | under 2^44.921 |
| Wave-end stall wave, 160(RG + 4RS + 2R) + 80R | under 2^43.229 |
| Type-13 + release + marker/flush at generators, 2048 x G | 2^31 |
| Aggregator ack aggregates, 2^32 x 256 | 2^40 |
| Root bitmap zeroing + type-13 counting, 4352 + 16G | under 2^24.001 |
| **Total per wave, declared** | **at most 2^81** |

Expected opened wave work is at most
2^81 x (2^28.962 + 1) instructions = 2^99.0 units after
dividing by C = 2000; relative to expected opened leaf work
E x 5834 instructions this is under 2^-19.5, adding under
1.9e-6 bits. With the overshoot-leaf term, total added
expected cost is under 2e-6 bits: recomputed score
117.150769 (was 117.150767), claim 117.20, margin 0.049231
bits, headroom 202 instructions/leaf (202.52 unrounded),
per-leaf ledger 5834 unchanged. Worst case: at most
1,769,906,445 waves x 2^81 = 2^111.722 instructions
= 2^100.722 units of wave work, generated leaves at most
the cap, so worst-case opened work stays at most 2^123.95
units (recomputed 2^123.934). Latency (barrier waiting) is
not charged, as throughout; every instruction above is.
Initialisation of new state: at most 8 instructions per
home/aggregator/generator plus root bitmap zeroing, under
2^67 instructions, inside the declared init bound under
2^72.5 (recomputed about 2^72.087) and preprocessing bound
2^110.15 units, both unchanged. Added memory: 48 B x 2^63
homes + 64 B x (2^32 + 2) aggregators + 128 B x G
generators + 128 KiB root bitmap, under 2^69 bytes; queue
total stays under 2^80 bytes (was about 2^79.861) and peak
memory at most 2^126.01 bytes, unchanged. Leaf-local totals
become generator 621,792 B, non-generator 76,328 B
(table-routing.md).

## Deadlock, EOF, stall and stop interactions

No new dependency cycle: issue parks only on the wave
generation word; release depends on acks, acks on markers
and pending drain, pending drain on grant/reply/comb-
regeneration fabrics whose threads never park on the issue
gate, markers on bulk forwarders sinking at home insert,
and the wave-end stall wave on the serialised stall
mechanism. Each fabric keeps its v26 acyclic order and
thread separation; the barrier adds only the edge
ack-aggregation -> release -> issue, and issue is a source,
never a sink, in every other fabric. Fair scheduling then
gives liveness: comb drain assembles the pipeline, markers
reach homes, verification replies free pending slots,
acks aggregate, release wakes issue. EOF/cap: final wave
uses existing EOF/done/TERM with no release; a genuine
collision in the final wave still stops via STOP pair with
STOP > TERM. Stall/demand: counted demands, tail trigger,
demand slot and rate limit unchanged inside waves; type-13
is separate and wave-end stall waves are charged above,
not in the per-digit stall bound. STOP/TERM abandon the
barrier: issue wakes on the stop word, dirty buckets are
dropped, in-flight markers/acks are dropped by stop-word
polling, and no release is sent after STOP (ordering
above) or TERM. Root-control wake generation: wave events
add at most two `ldadd`s (issue-complete, wave-complete)
per wave, and at most one of each can occur while root
control is between generation load and park, because the
next wave cannot complete without its release; the v26
no-wrap argument is unchanged with +2 in the episode bound.

experiment.py mirrors this mechanism at scaled size
(generators, homes, aggregators, bitmap, marker counts,
ack sums, release gate) under an adversarial scheduler that
delays verification, markers, acks and STOP arbitrarily
inside a wave, asserting quota is never exceeded before
drain, overshoot at most one wave over the oracle, a
genuine collision in wave w prevents wave w+1 issue, alias
continuation across the barrier, and duplicate type-13 /
release idempotence. score_check.py recomputes W, wave
counts, per-wave cost, added bits and the recomputed score.
