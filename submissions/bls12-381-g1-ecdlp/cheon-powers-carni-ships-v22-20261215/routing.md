# Routing mechanism

Part of the v22-cheon proof. Comb fabric: comb-routing.md;
collision routing: table-routing.md; stall/demand:
stall-demand.md; totals: ledger.md. 
**Design choice: no gate protocol.** Every bucket is a **single-producer chunk channel** (one producer, one consumer); the only multi-producer structure is the per-receiver **doorbell ring**. No gate word, waiter queue, timing wheel, broadcast wake or idle timeout. Comb fabric: R = 49,152 valid roots only (table 0..5); stall waves serialised; demand backpressure explicit (stall-demand.md).
v22 supersedes v21 (claim 117.16, recomputed 117.099417;
design/numbers unchanged, archive-entry-structure fix
only: no directory entries outside the editable paths);
v21 superseded v20 fixing only the v20 review blockers
(embedded hash, selected-submission, missing archive);
v20 superseded v19 by:
mailbox park on the full packed arrival-word snapshot with a
counted expectation word stored before issue; admission-space
park retaining the head record in the inbound chunk buffer,
credit withheld, second-slot bound executed; pending
pop-else-bump allocation; generator leaf-local 621,664 B
(expectation 8 B offset by part-consumer start/wake-gen reuse,
table-routing.md).
experiment.py embeds the three check files compressed.

## Channel, chunk, credit and doorbell mechanism (both fabrics)

A **channel** is a directed link from one sender node to one receiver node in one class/direction. Classes: comb bulk request, comb bulk response, comb regeneration request, comb regeneration response; collision bulk
up, collision bulk down; and four collision priority subfabrics, each up and down -- **admit** (regeneration admission requests up, plus done/stop/stall- demand up; admission requests down), **part** (regeneration key
parts), **grant** (admission grants, generator to home) and **reply** (regeneration replies) -- plus control down. The priority subfabrics are separate channels, credits, doorbell rings and forwarder threads at every
hop, so no priority record type can head-of-line block another type (Deadlock freedom below). Records are appended by the channel's sole producer thread to a bucket buffer of up to **1024 records** (collision bulk
and comb bulk classes) or **16 records** (priority, control and comb regeneration classes, which flush immediately after every append, so their chunks normally hold one record; priority/control capacity 16 is the
production capacity the experiment scales to 4). Every chunk buffer begins with a **64-byte header** line: word 0 = chunk sequence (32 bits) || record count (11 bits) || chunk type (2 bits: 0 data, 1 broadcast, 2 EOF,
3 control) || flags (19 bits: bit 0 stall-flush, bit 1 stall-ack, bit 2 STOP, bit 3 TERM, rest zero; type-3 chunks have count 0); word 1 = broadcast stream offset (48 bits, broadcast chunks only) or stall-wave sequence
(type-3 stall/ack chunks), else zero; word 2 = valid payload bytes in the final broadcast chunk, else zero; words 3..7 zero. The producer writes the header before publishing (header formation in the publish
itemisation); the consumer reads type/count from it. Buffer sizes below are header plus records. The bucket is double-buffered: two chunk buffers, parity bit selecting the filling buffer. Publishing a chunk makes the
filled buffer receiver-visible and switches parity; the producer may not append to a published buffer again until its credit returns (retention, below). At most **2 chunks per channel** are outstanding (credit window
W=2), so the two buffers suffice and no third buffer ever exists.

**Credit, reserved at bucket activation.** Each channel has a cumulative credit mailbox word `cum_returned` in the sender-side descriptor (word 5 below), written only by the consumer (release store) and read only by the
producer (acquire load). The producer tracks `seq_next` (chunks published); outstanding published = seq_next - cum_returned. A filling bucket holds a **reserved credit**: before appending the first record to an empty
bucket (empty-to-nonempty transition), the producer acquire-loads `cum_returned` and checks outstanding published < 2; if so it reserves one credit for the filling buffer (so published + reserved <= 2 always, and
the filling buffer is never a buffer whose previous chunk is still outstanding). Publishing converts the reservation into a published chunk with no second debit, so credit is debited exactly once per chunk, by the
sole producer, at activation; there is no publish-time debit that could be repeated after a park. If outstanding published = 2 at activation, the producer parks (below) **before appending the head record**: the
head record is retained in the producer thread's pending slot, the descriptor RETAINED flag (word 1) is set, the bucket stays empty and unlinked from the dirty list, and the inbound cursor does not advance past that
record. On wake it re-loads `cum_returned` fresh (no stale cursor, tail or credit is ever reused across a park), rechecks, reserves, and appends the retained head record exactly once. An EOF chunk likewise reserves a
credit before publishing (parking if both are outstanding), so EOF counts in the window as stated below. A flush (full, age, quiescence, EOF-after-flush) therefore never parks for credit: the filling buffer's credit
was reserved at activation. Split credits are structural: bulk and regeneration/priority traffic use different channels with different mailboxes, so neither class can consume the other's window, and regeneration-first
consumption (home insert, below) never has to return or re-debit a bulk credit.

**Retained record:** one pending slot per producer thread,
at most **136 bytes** (32-byte header: kind 0 record / 1
control-EOF / 2 broadcast-cursor, chunk type/flags, payload
length, header words 1-2, signed resume cursor; plus the
record, at most 104 bytes; broadcast retains the header/cursor
only -- kind 2, chunk type/flags, payload length, stream
offset, valid-byte count, resume cursor (chunk index in bits
0..10, generator index in bits 11..30) -- and the payload
stays in an already-accounted chunk buffer owned by the
producer: at the root, its step-set arena is copied into the
filling bucket buffer only after credit is reserved; at
level 2, the inbound head chunk buffer; at level 1, the
inbound head chunk buffer with credit return to level 2
withheld until fanout of that chunk completes. There is no
source table at any aggregator and no re-read on resume;
the resumed publish copies from that retained source buffer
into the destination channel's bucket buffer, inside the
broadcast bound, ledger.md).
Accounting charges 136 B/channel (threads at most channels): packed = accounted.

**Doorbell ring.** Each receiver node has one doorbell ring per inbound class/direction: a bounded MPSC queue of 24-byte entries (word 0 slot sequence; word 1
ring-local channel id low 32 bits (unique only within this
ring, dense 0..inbound-1, indexing its receiver-descriptor
array) || chunk sequence high 32 bits;
**word 2 published chunk-buffer pointer** = sender
descriptor word 0 base + parity x chunk-bytes, parity
recovered from the pointer; count/type/flags are read from
the 64-byte chunk header, not the entry), capacity a power of
two strictly greater than 3 x (number of inbound channels of that class at that node), minimum 4 (a leaf ring with one inbound channel has capacity 4). Ring slot sequence words are initialised to the slot index at
channel initialisation (charged in the initialisation bound below); tail, head and wake generation start at zero and are never reset during the run, including across the step-set broadcast. To publish, the producer
reserves a slot by one atomic fetch-add (`ldadd`, acquire-release) on the ring tail, stores the entry fields, then release-stores the slot sequence word to reservation-index+1, increments the consumer thread's wake
generation by `ldadd`, and wakes that sole consumer thread (below). The wake generation word is per consumer thread, shared by every ring that thread consumes (home insert consumes bulk, grant and reply rings), so a
publish to any of its rings wakes it. The consumer reads entries in reservation order: it acquire-loads the head slot sequence word; if it equals head-index+1 the entry is complete and its fields may be read; otherwise
the slot is either unreserved or a **hole** (reserved, store not yet visible). The consumer never skips a hole, so per-channel chunk order is preserved (a channel's sole producer reserves in chunk-sequence order),
while chunks from different channels are processed in reservation order, which correctness does not depend on: collision insertion order is arbitrary and comb responses carry their tag. The ring can never fill:
outstanding doorbell entries correspond to credited chunks not yet consumed, at most 2 per inbound channel (EOF chunks, below, are published under the same credit window and count in the 2), and capacity exceeds 3 per
channel, so a reserved slot's previous cycle has always been consumed. The consumer returns credit **only after it has finished processing the chunk's records** (never on dequeue): it then release-stores
`cum_returned` incremented by one in the sender descriptor, wakes that channel's sole producer thread, and only then release-stores the slot sequence word to head-index+capacity (ready for the next cycle) and advances
its head index, in that order, before examining the next entry. Reset-after-credit-return is safe because reuse of that slot requires a further capacity-many reservations, each gated by credits this consumer returns
only after processing intervening chunks, by which time the reset store (the consumer's next action) is long visible; the capacity bound above already guarantees the previous cycle was consumed before reuse.
experiment.py asserts the mailbox is unchanged while records are being processed and increments only
afterwards. Entry fields identify the channel, hence the bucket, destination and consumer; there is no other routing state to reconstruct.

Counter wraparound, widths pinned: ring tail/head and slot
sequences modulo 2^64 (at most capacity outstanding, cycles
differ by capacity); wake generations modulo 2^64 (increments
between load and park bounded by credited publishes, at most
2 per inbound channel and 2^32 at the largest ring, before
producers credit-park); `cum_returned` and `seq_next` modulo
2^64 with outstanding their difference in {0,1,2}, doorbell/
header and expected chunk sequences low 32 bits equality-
compared with at most 2 outstanding, credit-park alias needs
2^64 mailbox increments of which at most 2 can occur between
the sole producer's check and park; demand generation modulo
2^64, at most one increment per wait episode
(stall-demand.md); activation sequence modulo 2^32, equality-
compared only within one dirty-list episode by its sole
producer; oldest-record epoch modulo 2^32 (flush rule (2)).
**Local queue counters, widths pinned (outbox/FIFO/handoff).**
Every local SPSC queue in this package -- home admit/part
outboxes (capacity 64), admission FIFO (1024), service FIFO
(1024), comb-root handoff queues (4), aggregator/root control
handoff queues (4) -- has head and tail as unsigned 64-bit
counters modulo 2^64, never reset, each written only by its
sole consumer resp. producer thread (release store after the
slot write resp. read). Occupancy is (tail-head) mod 2^64,
always in [0, capacity] because the producer checks occupancy
before enqueue and capacity <= 1024 << 2^63, so the modular
difference is unambiguous; slot index is the counter's low
log2(capacity) bits (capacities are powers of two). Wrap is
certain, not hypothetical, for the demand-carrying admit
outbox (up to about 2^74 demand records per generator over a
run, stall-demand.md) and possible for admission/service
FIFOs (regenerations capped at 2^40 system-wide, so per
generator under 2^40, no wrap) and handoff queues (stall
waves under 2^76, wrap possible); the modulo rule above
covers all cases identically, and experiment.py drives
outbox and admission/service FIFO counters across the 2^64
boundary checking occupancy and slot indices, handoff
head/tail and handoff-space generation included. Queue
generation words (outbox nonempty, admission space,
admission nonempty/slot-free, service nonempty, handoff
space, window-space) are likewise unsigned 64-bit modulo
2^64, incremented only by the thread that changes the
condition, before wake. Generation-park aliasing would need
2^64 increments between the waiter's load and park; in each
case increments while the waiter is not running are bounded
by queue capacity, because the incrementing thread can only
enqueue/dequeue/free until the queue is full/empty and then
blocks or stops: outbox nonempty <= 64 enqueues, admission
space <= 1024 dequeues, admission nonempty/slot-free
<= 1024 enqueues + 1024 slot frees, service nonempty
<= 1024 completions (assembly-slot bound), handoff space
<= 4 dequeues, window-space <= 16 slot frees. Assembly
free-list head is a 10-bit slot index or sentinel 1024
(empty), free count 0..1024 authoritative alongside it
(count=0 iff head=1024), each in its own 8-byte word; slot
1023 cannot alias sentinel 1024 and no 0xFFFF form exists.
Pending allocation: bump counter 0..1024 plus free-list
head (10-bit index or sentinel 1024), allocation by free-list pop if nonempty, else bump counter --
link in free-slot bytes 62..63, initialisation bump=0,
head=1024 only (proof.md step 7); per-home sequence 22 bits
in the tag. Mailbox/assembly arrival
counts are small reset counters (0..3 resp. 0..3M), not
modulo counters, reset only by their consumer after the
target is reached. Quiescence park order: load generation, check rings,
head-only scan (rule (3)), recheck, `park(gen_addr,
gen_seen)`; immediate returns correspond to charged publish
events.

**Conditional park/wake.** The analytic machine provides a futex-like primitive pair, disclosed in Heuristics and priced realistically: `park(addr, expected)` at **8 equivalents** (atomically compare *addr with expected;
if unequal return immediately; else enqueue the current thread on addr's wait queue, save PC/SP and thread state, deschedule; zero instructions while waiting) and `wake(addr, 1)` at **16 equivalents** (load wait-queue
head, unlink one waiter, clear its park state, enqueue it on the runnable queue by tail store, restore PC/SP and callee registers, branch to resume entry; no queue scan). Every park address has **exactly one possible
waiter by construction**: a credit mailbox is parked on only by its channel's sole producer, a consumer wake-generation word only by that consumer thread, a pipeline arrival flag only by the assembly thread. Wake
therefore never scans and never broadcasts; 16 equivalents is generous for a single-waiter list. Lost wakeup is impossible by the atomic compare: a producer that checks credit, then parks on `cum_returned` with expected
= the value it checked, returns immediately if the consumer updated the mailbox in between; a consumer that checks the doorbell head and wake generation, then parks on the generation word with expected = the generation
it read, returns immediately if any producer published in between (publish increments the generation before waking). Every park site rechecks its condition after wake in a loop, so spurious or early returns are
harmless and counted in the publish budget. **Generation-park load order, pinned at every park site.** Every park in this package follows exactly: (1) acquire-load the generation word g; (2) check the condition; (3) if
false, `park(addr, g)`; (4) on any return loop to (1) with a fresh load. Every waker updates the condition (release store / chunk publication / credit return) before `ldadd`ing the generation and waking. Sites, with
condition checked after the generation load in each case: doorbell consumer (ring head ready / hole filled; receiver park check executed at the consume site); home insert (grant, reply, demand-retry or bulk work ready
-- all four checked); **generic producer credit park** (every channel producer: load `cum_returned`, check outstanding < 2, park on the mailbox with the **pre-check loaded value**, never a reloaded one); outbox
producer (outbox nonempty; separately its channel credit mailbox as generic producer); admission FIFO consumer (space available) and admission thread (FIFO nonempty and assembly slot free); **regeneration service
mailbox** (service FIFO nonempty generation, then the packed
mailbox arrival word itself -- full-word snapshot below; sole
waiter service); generator window-space (generation loaded at the start of the window-full episode, before flush-all and the demand point; pipeline
slot free checked after the demand point; park on that loaded generation, so a slot freed during flush/demand causes an immediate return, bounded and charged below); assembly arrival count (count reached target;
generation is the arrival word); comb-root handoff-space (queue space available); root control (release-store `waves_completed_low`, `dmb ish`, load generation, check STOP/TERM flag, root ack ready, or trigger counter
pending, park on loaded generation -- Dekker order, stall-demand.md); final-demand wait (demand state `enqueued`, stall-demand.md; insert running between check and park makes park return immediately and the loop
rechecks); start barrier (start word set); TERM park at root control (TERM flag set). No site checks its condition before loading its generation, and no site parks on a generation value loaded before an earlier
condition check in a previous episode, except the window-space episode above where the load point is pinned before flush/demand precisely so intervening frees are not lost. experiment.py models this order with a single
park-check helper (plus the explicitly modelled credit-mailbox, window-space, root-control and final-demand episodes) and asserts every named site above is exercised. There is **no timeout park variant**: no flush rule
depends on wall-clock or idle time. Scheduler model, disclosed: the analytic machine's scheduler eventually schedules every runnable thread (fairness/liveness only); **no bounded-delay assumption is made**, and the
publish bound below is derived from record work counters (record epochs, demand counts) that hold under any interleaving, including adversarial delay of upstream producers. Eventual flush of a small comb bucket
stranded by a stalled pipeline is by the demand- counted stall wave (flush rule (4) below), whose frequency is bounded by blocks issued, not by idle phases.

**Remote pointers and memory ordering, disclosed and charged.** Descriptor word 4 (ring base), word 6 (wake-generation word) and the receiver descriptor's sender-descriptor pointer are remote pointers: the
producer stores the doorbell entry, `ldadd`s ring tail and wake generation, and wakes the consumer; the consumer release-stores the credit mailbox and wakes the producer. Scalar instructions are in the publish
itemisation; bytes moved (64-byte header, 24-byte entry, credit and wake-generation words, (64+24+8+8)/8 = 13 DMA equivalents at 1 per 8 bytes) are in the publish budget; record-byte DMA and aggregator copy are in the
per-touch tables. Ordering: record stores precede the release store of the slot sequence word, whose acquire load by the consumer makes records visible; `cum_returned` is release-stored only after processing and
acquire-loaded before buffer reuse; `ldadd`s are acquire-release; descriptor fields other than the mailbox have exactly one writer thread. Flag/seqlock ordering is specified in stall-demand.md: STOP/TERM payload
before flag release store, acquire load before payload; 128-bit-version trigger seqlock (`LDAXP`/ `STLXP` pair, retry re-loads, bounded reader spin/`WFE`, writer `SEV`) with `dmb ish` / `dmb ishld`, gated wake
`ldadd`s; demand publication slot-write, outbox-tail release store, then demand-state release store (stall-demand.md); stop-word release/acquire poll; arrival-count release before window generation `ldadd`.
Acquire/release are single instructions in the publish/polling itemisations; seqlock/flag fences occur once per trigger/stop/term/demand, inside ordering/recheck slack and stall accounting.

**Publish cost, itemised 141, budgeted 160 per chunk per link.** Sender: chunk header formation (sequence, count, EOF/flush flags) 6; credit acquire load, outstanding computation and compare 4 (charged here, executed
at bucket activation); cursor/parity/sequence advance and descriptor store-back 6; dirty-list unlink/state update 4; doorbell tail `ldadd` 1; entry field stores 3; release store of slot sequence 1; wake-generation
`ldadd` 1; `wake` of consumer 16; one conditional `park` allowance 8 (producer activation credit park, worst case every chunk); loop/slack 6. Sender subtotal 56. Receiver: one conditional `park` allowance 8 (consumer
doorbell park, worst case every chunk); doorbell slot acquire load and sequence compare 3; entry loads 2; channel descriptor load and expected-sequence compare 4; header load and count extract 3; credit return after
processing (load, add, release store of `cum_returned`) 4; `wake` of producer 16; expected-sequence advance and store 2; doorbell slot-sequence reset release store and head advance 3; inbound loop control and slack 3.
Receiver subtotal 48. Control/EOF/stop-flag polling amortised per chunk 8; ordering/fence and recheck-loop slack 16; header/entry/credit/wake-word DMA 13 (above). Itemised total **141**; the ledger budgets **160
equivalents per chunk per link**, slack 19, including both doorbell wakes and both parks at the realistic 8/16
prices on every chunk. Expected per-record publish cost is 160 divided by the expected chunk size (derived per fabric below); the worst case charges the full 160 to a single-record chunk on every link. Link DMA movement
of record bytes (1 equivalent per 8 bytes) and the aggregator CPU copy are charged separately in the per-touch tables; there is no free MMIO enqueue.

**Descriptors: layout and field homes.** Sender-side bucket descriptor, 64 bytes, one per channel, at the sender node. Word 0: chunk-buffer base pointer (two buffers are base and base+chunk-bytes; parity in word 1).
Word 1 (producer only): cursor bits 0..10 (0..1024), parity bit 11, chunk sequence bits 12..43 (32-bit, equality-compared only; at most 2 outstanding, so wraparound at 2^32 chunks is unambiguous), RETAINED bit 44,
EOF-sent bit 45, dirty-linked bit 46, bits 47..63 zero. Word 2 (producer only): oldest-record epoch low 32 bits, activation sequence 32 bits (incremented on every empty-to-nonempty transition; the stale-flush check compares it,
below). Word 3: **ring-local channel id** bits 0..31, rest zero.
Unique only within the destination receiver ring (inbound
per ring at most 2^31: level-1/2 priority/bulk-up rings;
comb root request 2^20, generator response and root-ack R,
others 1-2), dense IDs 0..2^31-1 fitting the doorbell field;
the ID indexes that ring's receiver-descriptor array and no
globally unique ID exists or is needed (sender descriptor
identified by its address, receiver word 1; outbound per
node at most 6 x 2^31 + 5 < 2^34 bounds descriptor-array
indices, no sender-scoped ID stored). Word 4: receiver doorbell ring base pointer. Word 5: **the credit mailbox `cum_returned` itself** (consumer sole writer by release store, producer sole reader by acquire load; park address for the producer -- not a snapshot or copy). Word 6: consumer wake-generation word pointer (consumer thread's park address,
shared by its rings; producer increments and wakes through it). Word 7 (producer only): dirty-list next bucket index bits 0..31, prev bucket index bits 32..63 (bucket counts per producer thread at most 2^31, fitting
unsigned 32-bit indices; 0 = none, indices stored +1). Receiver-side channel descriptor, 32 bytes, one per channel, at the receiver node: word 0 expected chunk sequence bits 0..31 || **EOF-received bit 32** (set by the consumer only when it consumes the EOF chunk, never from the producer's EOF-sent bit; rest zero); word 1 sender descriptor pointer (for
credit return); word 2 **chunk-buffer base pointer** (same value as sender word 0; the published buffer is the doorbell word-2 pointer, validated against this base, no staging copy); word 3 consumer thread id bits 0..31 (**per-node scope**:
index of the consumer thread at that receiver node, assigned
at initialisation; threads per node are under 100 by the
producer/consumer table, far inside 32 bits; the same index
at another node is a different thread) || **layout class**: record size bits 32..47, chunk capacity bits 48..58, immediate-flush bit 59, rest zero -- distinguishing every layout class in the package (24-byte bulk, 48-byte priority/control, 104-byte response, at their capacities; fabric identity is which ring/descriptor array the channel sits in). FIFO order is doorbell reservation
order plus per-channel sequence; there is no other queue. **Word-granular stores only:** after initialisation the
producer stores sender words 1, 2, 7 only, the consumer
sender word 5 (mailbox) and receiver word 0 only; all other
words are initialisation-only. Whole-record store-back over
the other thread's word is prohibited (same rule for the
demand slot, stall-demand.md); experiment.py tests word-
granular interleavings. Synthetic pointers in experiment.py are deterministic.
Channel counts/descriptor bytes: about 2^66.000 channels
(exact originator topology, ledger.md itemises every leg),
2^67.000 descriptor objects. Initialisation is itemised generously in ledger.md: sender descriptor 32
(including channel-id word formation 4), receiver 16, ring entries 3.5 (loop 0.25 at 8x unrolling) plus 4/ring tail/head/generation zeroing, per-leaf state 24, per-generator 128, per-aggregator/root/ shard 64; no
record-array zeroing (allocation counter/ free-list and head/tail state define valid entries, records written before read; the root E bitmap/D tag array zeroing is the explicit exception, stall-demand.md). Total about 2^72.087 instructions, **declared under 2^72.5** (amortisation under 2^-44/leaf, ledger.md); descriptor bytes about 2^72.585 system-wide and doorbell ring bytes about 2^72.585, together about 2^73.585 bytes.

**Dirty list and flush rules (comb bulk buckets; priority and comb regeneration immediate).** Each producer thread owning comb buckets keeps an intrusive doubly-linked dirty list of its nonempty buckets through
descriptor word 7, head/tail in two leaf-local 8-byte words
of the owning producer thread (generator issue thread:
16 B in the generator leaf-local total, table-routing.md;
zeroed at initialisation), in activation order (insertion order; epochs nondecreasing modulo wrap, activation sequence tie-break), written only by that thread: append to an empty bucket links it at the tail and stamps word 2
(epoch, activation sequence); publishing a bucket (full, age, quiescence, stall, EOF) unlinks it; a bucket flushed full and refilled is unlinked then relinked at the tail with a fresh activation sequence, so it can
never be flushed early by a stale entry and is never linked twice (dirty-linked bit). There is no timing wheel, no entry pool and no stale-entry race: at most one entry per bucket, capacity is the bucket count, and
the stale check on popping the head is cursor > 0 and activation sequence unchanged since the head was read (same thread, so it cannot change; stated for the experiment's transliteration). Flush rules are exactly: (1)
**full**: cursor reaches 1024, publish before the next append; the filling buffer's credit was reserved at activation, so publish cannot park; the only credit park is at activation, before the head record is appended,
with the inbound cursor not advanced past it, so chunk continuation after wake appends that record exactly once; (2) **age** (comb only): at the producer thread's tick, flush every dirty head entry whose modular age
(current epoch - oldest epoch, mod 2^32) is at least the class threshold. Epochs are **record work counters, not chunk counts** (v11 fix: a chunk-count epoch advances faster under small inbound chunks -- window-full
64-record generator chunks would make root->shard age chunks 32 records and break the publish bound; record epochs are chunk-size invariant, tested with 1-record inbound chunks): generator epoch = blocks issued, tick
at each block boundary, threshold 4 blocks; root request-forwarder epoch = floor(inbound request **records** consumed / 128), tick per inbound chunk, threshold **65537 epochs**; shard epoch = floor(inbound request
records / 128), threshold **9**; root response-forwarder epoch = floor(inbound response records / 128), threshold **2097153**. The +1 epoch in each threshold is the flooring guard: a bucket stamped at epoch e and
age-flushed at epoch >= e+threshold was activated after more than (threshold-1)*128 records had been consumed since its previous flush, so successive age flushes of one bucket are separated by >65536*128 (root), >1024
(shard) or >2097152*128 (response) records consumed by that forwarder, whatever the inbound chunk sizes -- the separation the publish bound in step 5 is derived from. The record counter is updated once per inbound chunk
by the header count (add+store, in the dirty/epoch line); a bucket activated mid-chunk is stamped from records-before-chunk plus the inbound cursor offset (subtract+shift at activation, same line), so no
per-record counter increment is charged or needed. The tick processes all due head entries in FIFO order (tick coalescing harmless; tick check O(due+1), amortised in the dirty/epoch line). Modular age is unambiguous
because a tick occurs at every inbound chunk boundary, an epoch advances by at most 8 per chunk (1024 records / 128), and thresholds are far below 2^31, so a bucket in activation order is always observed due at the first
tick after crossing its threshold, long before 32-bit wraparound could alias; if the thread stalls, its record counter stops and rules (3)-(4) apply instead. (3) **quiescence (head-only scan, bounded and charged)**: a
comb forwarder whose inbound doorbell ring is empty examines **only the dirty-list head**: while the head bucket holds at least **128 records** (the quiescence minimum) it flushes that head and examines the new head;
it stops at the first head below 128 (or an empty list) and **never scans past a small head** -- there is no all-bucket quiescence scan at any frequency. It then parks on its wake-generation word with the
conditional-park recheck order stated above. A repeat entry with unchanged (generation, head bucket, activation sequence, head cursor) skips the scan entirely (cache check in the park recheck), so spurious wakes
cannot repeat it. Each head examination is charged **6 instructions** (head load, descriptor cursor load, extract, compare, branch, next-head load) in the publish bound in step 5: successful examinations flush a
chunk of at least 128, and terminal examinations are bounded by inbound-chunk, credit-return and handoff events there. No quiescence chunk below 128 records is ever published. Liveness of a bucket holding at least
128 behind a small head: it flushes when it reaches 1024 (rule (1), unlinked from the middle), or when the small head leaves the head -- the head was activated earlier, so its age threshold (rule (2), which has **no**
128 minimum: an age-due bucket below 128 is retained by quiescence only until the next age tick flushes it) is
crossed no later than the bucket behind it, after which the next quiescence entry examines it as head -- or by stall-wave flush-all (rule (4), if flow stops and epochs freeze) or EOF flush-all (rule (5)). Window-full,
stall and EOF flush-all scans examine each dirty bucket once and flush it; their 6-per-bucket scan cost is likewise charged in step 5. A generator whose 16-block pipeline window is full flushes all its dirty comb bulk
buckets before parking on the window-space generation word (Deadlock freedom); this flush-all is frequency-bounded -- at most once per block issued, since the generator then parks until a pipeline slot frees
-- and is charged in the publish bound in step 5. (4) **stall wave** (eventual flush, demand-counted, serialised; full specification in stall-demand.md): a generator issue thread that window-full parks first
flushes its dirty buckets and, unless deduped, rate-limited (fewer than 16 blocks since its last counted demand) or skipped-pending (below), sets one stall demand (priority type 8), charged to the latest block it
issued; a quota-exhausted generator always sends one final demand record (counted only if it is the first demand for the final block, otherwise an exhaustion notice only, stall-demand.md). A demand undrained in the
admit outbox is the blocked-demand state of stall-demand.md (per-kind outbox limits admit 61 / demand 62 / stop,done 64, retry on outbox dequeue, grant/reply scan priority). At a demand point while the previous demand
is still pending-unenqueued -- the window freed, issue issued further blocks and filled the window again before enqueue -- issue **skips** setting a new demand and parks window-full (skipped-pending, no slot write;
the pending demand is the stall evidence and its snapshot includes the just-flushed chunks, stall-demand.md). Every counted demand is charged to a distinct issued block at least 16 blocks after that generator's previous
counted demand, so counted demands are at most total blocks/16 + 2^20. The demand slot resets enqueued->none by the issue thread only, before its next demand or EOF (stall-demand.md). Demands travel the admit subfabric
to the root; every **exactly 2^20 counted demands** (pinned constant threshold, not the active generator count) increment a 128-bit trigger counter, and a **tail trigger** increments it when distinct demanders since
the last trigger plus distinct exhausted generators is >= 2^20 (stall-demand.md), so a remainder smaller than the threshold cannot deadlock after quota exhaustion. The counter (128-bit seqlock version, gated wake
`ldadd`s) is handed to root control without parking the admit forwarder. Root control runs **one wave at a time**: broadcast type-9 stall-flush only to the R = 49,152 valid comb roots, each root's request forwarder
drains its inbound snapshot, flushes dirty shard buckets and publishes type-3 stall chunks to its S = 2^16 shards, each shard flushes its response bucket and publishes a type-3 stall-ack, the root response forwarder
keeps consuming data chunks while counting all S acks, flushes generator-return buckets and publishes one root ack; the next wave starts only after all R root acks, so no future-wave ack can be dropped as stale.
Control-to-forwarder handoffs are bounded FIFO queues that work while a forwarder is credit-parked mid-chunk retaining its head record; STOP/TERM flags abandon a wave at root boundaries. Stall publish is at most
0.60/digit under any scheduler interleaving (demand waves at most total blocks/(16 x 2^20)+1 plus tail waves charged with the full R x 2^20 return flush per wave as in stall-demand.md); liveness and the deadlock
argument are there. Quota exhaustion also flushes by EOF, rule (5). (5) **EOF / cap-drain**: flush dirty buckets, then publish an EOF chunk (header type EOF, count 0) under the same credit window. Bulk comb and
collision bulk channels EOF as in the EOF propagation below; regeneration comb channels and the priority subfabrics never EOF during the run (below). (6) **priority / regeneration immediate**: priority, control and
comb regeneration buckets publish after every append (immediate partial flush; single-record chunks charged in the regeneration bound, not per leaf; comb regeneration therefore never needs a stall wave). (7) **stop**:
dirty buckets are dropped, not flushed (early stop; the verified collision is already in hand). Collision bulk buckets flush only by (1), (5) and (7), plus broadcast chunks on generator-path channels in the pre-run phase
(proof.md step 2): collision records need no response, partial buckets fill eventually or drain at EOF, and
backpressure through credits bounds every queue. There is no partial-flush-on-empty-inbound rule for collision bulk and no other flush rule anywhere.

**EOF propagation and cap-drain.** Only bulk classes EOF: comb bulk and collision bulk. Comb regeneration channels and the four priority subfabrics **never EOF during the run**: their forwarders, shard/root
regeneration threads and generator mailbox consumer stay alive after bulk EOF, because a regeneration admitted before the cap may still need comb fetches after every bulk channel has drained. They terminate only on the
control-tree STOP/TERM broadcast (below): TERM is sent after done aggregation completes, which implies no regeneration is outstanding anywhere (a home sends done only with an empty pending table, and an in-flight
admit/part/grant/ reply implies a nonempty pending slot at its home), so no regeneration work is stranded by TERM; on STOP, queued regeneration work is dropped with everything else. No EOF chunk is ever published on a
regeneration or priority channel, so their credit windows and doorbell rings need no EOF accounting. Every bulk forwarder counts EOF chunks on its inbound channels; when the count reaches its inbound channel count and
its ring is empty, it flushes dirty/partial buckets, publishes EOF on each outbound channel, and exits (bulk threads only). Counts: comb root request forwarder 2^20 generator EOFs; shard 1 root EOF per class; root
response forwarder S = 2^16 shard EOFs; generator response consumer R = 49,152 root EOFs, after which final assembly completes and the collision producer flushes and sends bulk EOF. Collision: L1 up-forwarder counts
generator leaves in its subtree (a subtree with none sends EOF upstream at start); L2 counts 2^31 L1 EOFs; root counts 2, flushes down buckets, EOF to L2s; L2/L1 down-forwarders count 1, flush, EOF to each child/home
leaf; home insert, after bulk EOF with no pending regeneration, enqueues one done record; admit up-forwarders aggregate done counts per subtree (counted, not forwarded, one aggregate record up on completion) and the root
sets the TERM flag in the root-control handoff (stall-demand.md; the admit forwarder never parks on it). EOF/done/TERM publish work is bounded by channel count x 160, about 2^73.644 instructions, declared under
2^74, included in the worst case. Done aggregation is real accumulation: each aggregator adds payload counts into its subtree counter and sends one aggregate upward only when its expected subtree leaf count is reached;
the root total must equal 2^63 before TERM. No colliding record is stranded in a partial chunk at the cap, and a regeneration admitted before the cap completes its comb fetches after bulk EOF.

**Stop broadcast.** A home leaf that verifies a collision enqueues one stop record in its admit outbox (local dedup: a per-home stop-sent flag, so at most one stop per home; stop supersedes done). Admit up-forwarders
dispatch by record type (priority record layout below): the first stop seen in a subtree is forwarded up and sets the node's stop word immediately; later stops in that subtree are dropped (**stop dedup at every
aggregator and at the root**), so at most one stop reaches the root. Stop-word writers are sole and named: at an aggregator node the admit up-forwarder thread is the only writer of that node's stop word (release store on
first stop; forwarders and generators only acquire-load/poll it); at a leaf the control thread is the only writer on STOP broadcast; at the root the admit forwarder is the only writer of the root-control STOP
flag/payload words. No stop word has two writers. The root admit forwarder writes that one stop's leaf ID and STOP flag into the root-control handoff words (stall-demand.md; sole writer, release flag store, generation
increment and wake, never parking). Root control has no parent control channel; it parks only on its wake-generation word (single waiter, conditional-park recheck, priority STOP > TERM > root acks > next wave)
and on wake broadcasts STOP down the control tree (root -> L2 -> L1 -> leaf, one control channel per child, immediate flush, same credit/doorbell mechanism) and to the R valid comb roots, each control thread setting
its node's stop word and handing STOP to its forwarders through the bounded handoff queues. TERM after done aggregation takes the same flag handoff and broadcast, with type TERM, cancelling any pending or active stall
wave. Forwarders poll the stop word once per inbound chunk (load and branch, in the publish budget's polling allowance) and drop queued records once set; generators poll per block issue and per chunk flush and halt
issuing new blocks. Broadcast work is about 2^63 control publishes x 160 plus 3x2^30 type-3 shard chunks x 160, under 2^71 instructions, negligible. Overshoot is bounded by queued records (routing queue bytes under
2^80, at least 24 bytes per record, under 2^75.5 records) plus concurrently generating leaves (2^20 generators
x 16 pipeline blocks x 2^20 leaves = 2^44), under 2^78 leaves, inside the preassigned quotas of step 4 and double-counted in the worst case anyway.

**Deadlock freedom.** Each forwarder parks only on (a) its inbound wake generation or (b) one outbound credit mailbox. Classes/subfabrics are separate threads, so each channel dependency graph is acyclic toward a sink
that always drains: collision bulk down sinks at home insert (which may pause bulk consumption with a full pending table/outbox but never parks on upstream credit and keeps consuming grant/reply, so space frees); comb
responses sink at generator consumers draining into pre-reserved arena slots while request producers park; part sinks at the leaf part consumer into grant-reserved slots; grant/reply sink at home insert; admit sinks
at the admission consumer, whose FIFO space frees as service dequeues, service depending only on part/reply/comb-regeneration fabrics. Stall waves (rule (4)) flush stranded comb bulk buckets when every
generator has demanded; regeneration/priority immediate flush needs no wave. **Home insert never parks on upstream credit**: it enqueues admit/part/done/stop/demand records into bounded local SPSC outboxes (admit
outbox and part outbox, 64 records each, sole producer home insert, sole consumer a dedicated priority-up producer thread per outbox that owns the corresponding up channel bucket and parks on its credit mailbox in
the insert thread's place). Stall demand mediation and the demand blocked state are specified in stall-demand.md: the issue thread sets the per-generator demand slot (state, blocks-issued count) -- or
dedups/skips-pending at a demand point while a previous demand is pending-unenqueued, writing nothing -- and wakes insert, which enqueues the type-8 record itself under per-kind admit-outbox occupancy limits (admit
below 61, demand below 62, stop/done below 64 of 64), so stop and done always fit and an undrained demand stays pending-unenqueued, never overwritten, retrying on every outbox dequeue generation increment with grant
ring, then reply ring, scanned before demand retry and before bulk. Admission rules keep other enqueue non-blocking: a request's two part records are enqueued only if the part outbox has 2 free slots; otherwise
the candidate waits in its pending slot (state admit-queued / part-queued), bulk consumption pauses as with a full pending table, and insert parks on its wake generation (single waiter; incremented and woken by bulk,
grant and reply publishes and by outbox producers on every dequeue), rechecking grant/reply first on every wake. The outbox producer parks on the outbox nonempty generation word when empty (single waiter; insert
increments and wakes on enqueue), wakes insert after every dequeue, and parks on the channel credit mailbox when credit is full (single waiter; consumer credit return wakes it), rechecking both conditions after either
wake; an enqueue wake while credit-parked is harmless because the generation word changed and the outbox is rechecked after the credit wake. Occupancy is bounded by the 64-record capacity and per-kind limits; the
no-deadlock-cycle argument (blocked demand waits only for a dequeue, admission space frees through grants that
insert processes first) is in stall-demand.md. **Regeneration FIFO wake pairs:** admission consumer parks on admission-space when the 1024-entry FIFO is full (admission thread increments/wakes after granting/dequeueing; retention below); admission thread parks on admission-nonempty/slot-free when empty or no slot free (consumer wakes on enqueue, service on slot free). **Assembly-slot lookup/reuse/free (direct index):** admission peeks the FIFO head and dequeues it only after popping a free-list slot index i, incrementing slot i's generation, and writing state/mask/source/tag/ID (proof.md step 7); the grant payload carries i (bits 0..9) and generation (bits 10..25), home echoes both in each part payload (bits 108..117 resp. 118..133), and the part consumer indexes the fixed 1024-slot array by i in O(1) -- there is no hash table, dictionary or search anywhere in this protocol -- validating type/destination, part index 0/1, payload zero
above bit 133, state=1, generation, source, tag and unset
part bit before copying the part in; any failure is a
fail-stop abort before any mutation, never a silent drop
(proof.md step 7, the only semantics). On completion the part consumer copies the slot into the service-FIFO tail (assembly index i in copy bytes 60..61) and increments the service-nonempty generation, waking service; the assembly slot stays held (state 2, then 3 in the service copy while processed in place at the FIFO head) until service's reply record has been appended, whereupon service advances the service head, frees slot i onto the free list (state 0, mask 0, next-free
old head or sentinel 1024 in bytes 60..61, head=i, free
count increment), increments the slot-free generation and wakes admission. Service-FIFO entries biject with held assembly slots, so the bounded 1024-entry service FIFO always fits and a slot is never reused before its reply. The service thread parks on the service-nonempty generation word when the FIFO is empty (single waiter: service thread; a wake delivered while service is processing is harmless, the FIFO is rechecked before parking again). **Regeneration mailbox wait:** service first release-stores
the expectation word (8 B counted in generator leaf-local and
queue totals, table-routing.md: generator id bits 0..19, side
bit 20, leaf offset bits 21..40, valid bit 41, rest zero;
arrival word already 0), then issues all three comb
regeneration requests tagged pipeline slot 16, one per digit
bucket channel, before parking. The consumer acquire-loads the expectation and validates the
tag exactly (generator 0..19, slot 16 20..24, digit 25..26,
side 27, offset 28..47, regen 48, bits 49..63 zero) and unset
mask bit (failure: abort before any store/count change),
stores the point (3 x 128 B slots), only then release-stores
the packed arrival word (count 0..7, mask 8..10; digit 2
first = 1025) and wakes service: point visible before count.
Service parks by generation-park order on the **full-word
snapshot**: acquire-load w, check count(w)=3, else
`park(addr, w)` -- never the count alone (busy-spin); at most
3 wakes/immediate returns. It reads the slots, appends the
reply, and only then release-stores arrival=0, then
expectation valid=0, before advancing head/freeing/dequeuing;
no consumer increment can intervene before next issue
(count=3, exactly-once), so no stale response follows reset. **Admission-space park:** when the FIFO is full the consumer
parks retaining the head record **in its inbound chunk
buffer** (accounted double buffer; cursor in saved thread
state, no pending slot/stash), credit withheld (mailbox
unincremented, ring head unadvanced) as in broadcast fanout;
on wake it re-reads at the cursor, enqueues, only then
finishes the chunk/returns credit. Second slot holds the
next chunk; upstream producer parks retained on the following
chunk (bound executed in experiment.py). Admission thread
parks without dequeuing if no slot is free. **Grant/reply
credit-parked resumption:** admission/service parks retaining
the grant/reply in its counted retained slot, assembly slot
held (for reply also mailbox/head) until credit wake+append
complete, only then granting next/resetting+freeing; home
insert always drains grant/reply, so no deadlock. No FIFO-full park can block reply consumption: reply and grant sinks are home insert threads on separate fabrics. **Packed queue-slot layouts, exact:** admission FIFO entries are the 48-byte admit records themselves; assembly slots and service-FIFO slots are **192 bytes**: bytes 0..7 source home address, 8..11 tag, byte 12 part mask, byte 13 state (0 free, 1 granted, 2 complete, 3 in-service in the service copy), bytes 14..15 slot generation (16 bits, incremented modulo 2^16 on each reserve), bytes 16..30 stored leaf ID (119 bits), byte 31 zero, bytes 32..59 key prefix (216 bits in 28 bytes: part 0, 108
bits, bytes 32..45; part 1, 108 bits, bytes 46..59; the top
4 bits of bytes 45 and 59 are zero), bytes 60..61 next-free slot index or sentinel 1024 when free / assembly slot index in the service-FIFO copy / zero while granted, bytes 62..63 zero, bytes 64..111 part-0 record copy, bytes 112..159 part-1 record copy, bytes 160..191 zero reply scratch. On completion the 192-byte assembly slot is copied into the service-FIFO slot with bytes 60..61 overwritten by its own index; the assembly slot itself is freed only after the reply (above), so experiment.py reuses the same packed slot array entries across requests. **Outbox slots are exactly 48 bytes**: the priority record itself, with no kind byte -- the per-kind occupancy class is derived from the record type field (admit 0, part 1, done 4, stop 5, demand 8) at enqueue/dequeue, so leaf-local outbox storage is 2 x 64 x 48 bytes as accounted in table-routing.md.
**Generator window-full park/wake**: the generator issue thread flushes dirty comb bulk buckets (rule (3) flush-all), then at the demand point dedups, skips-pending, or resets and sets the demand slot (rule (4),
stall-demand.md), rechecks the 16-block window, and parks on the window-space generation word with expected = the generation it read (single waiter: issue thread; the assembly thread increments the generation and wakes
it each time a pipeline slot is freed, after resetting that slot's arrival count, below). Assembly parks on a per-block arrival-count word (generation-park order above); the response consumer increments it per response
and wakes the assembly thread when the count reaches 3M (amortised under 0.001/leaf, in slack). Immediate returns from the assembly arrival park (generation changed between load and park) and from the window-space
park are bounded by the response chunks consumed during the wait: each immediate return rechecks the count/window once (load, compare, branch, 3 instructions) and is charged inside that chunk's publish budget
receiver park/recheck allowance, so repeat cost is at most one recheck per response chunk, never an unbounded spin. **Pipeline slot reset synchronisation**: a slot's arrival count is reset to zero only by the assembly
thread, after it has read all digit points for the block and before it increments the window-space generation and wakes the issue thread (release store of the count, then generation increment); the issue thread
acquire-loads the generation before reissuing the slot, and no response for the previous block can arrive after reset because the count reached 3M, i.e. every response was already received. The regeneration mailbox
slot (16) arrival word is reset to zero, then the expectation
valid bit cleared, by the service thread after its reply is
appended through the reply channel and before the service
head advances, the assembly slot is freed or the next request
is dequeued/issued (mailbox wait above). Control threads park only on their control doorbell / handoff-space generation (root control on its handoff/ack generation,
stall-demand.md) and never on a data bucket. No thread holds a lock while parking; there are no locks.

**Producer/consumer table (single-writer proof).** Comb bulk: generator request producer -> root request forwarder -> shard consumer (also response producer) -> root response forwarder -> generator response
consumer. Comb regeneration: same shape, separate threads/channels, generator regeneration producer and mailbox consumer. Collision bulk: generator assembly producer -> L1 up-forwarder -> L2 up-forwarder -> root
forwarder (turns to down buckets; root has no down-forwarder) -> L2 down-forwarder -> L1 down-forwarder -> home insert thread. Collision priority, four subfabrics with the same tree shape (leaf -> L1 up -> L2 up ->
root -> L2 down -> L1 down -> leaf), separate forwarder thread per subfabric per direction at every aggregator: **admit** originator is the home admit-outbox producer thread (admit, done, stop, demand records;
demand enqueued by home insert on behalf of the issue thread, above), sink is the leaf admission consumer thread (done/stop/demand terminate by aggregation/dedup/counting at aggregators and root, below); **part**
originator is the home part-outbox producer thread, sink is the leaf part consumer thread; **grant** originator is the generator admission thread, sink is the home insert thread; **reply** originator is the
generator regeneration service thread, sink is the home insert thread. Home insert is thus sole consumer of the bulk, grant and reply down rings at its leaf (one wake generation shared by the three rings) and sole
producer of the two local outboxes; it produces no channel directly. The leaf admission and part consumer threads exist at every leaf; assembly/service FIFOs are allocated only at generator leaves (addresses below
2^20), the only leaves an admit/part record can be destined for. Control: parent control thread -> child control thread on the collision tree, and root control -> each comb root control thread on dedicated control
channels (STOP/TERM/stall-flush); comb root -> shard STOP/TERM/stall delivery is by type-3 chunks on the existing shard request channels, produced by the root request forwarder. Root control's inbound is the R
root-ack channels from comb root response forwarders plus the counter/flag handoff from the root admit forwarder (128-bit trigger counter with 128-bit seqlock version, gated wake `ldadd`s, STOP and TERM flags;
admit forwarder never parks, triggers counted not coalesced, stall-demand.md). Comb-root control threads hand stall/STOP/TERM to their request and response forwarders through bounded capacity-4 local FIFO queues
(response queue first), returning control credit only after both enqueues. Every bucket named in the accounting below is one of these channels; no bucket has two producers and no channel has two consumers.
Contention: ring tail/wake `ldadd`s are single atomics, no retry loop.

**Priority record layout, addressing and dispatch.** All priority and control records are fixed 48 bytes (6 words, little-endian bit order) with a common header carrying source, destination, type and part discriminator
in every record: word 0 = destination leaf address (bits 0..62) || type bit 0 (bit 63); word 1 = source leaf address (bits 0..62) || type bit 1 (bit 63); word 2 = tag (bits 0..31: pending-slot index 10 bits low,
per-home sequence 22 bits high) || part index (bits 32..33) || type bits 2..3 (bits 34..35) || payload bits 0..27 (bits 36..63); words 3..5 = payload bits 28..219. Payload capacity is 220 bits. Types: 0 admit, 1 part,
2 grant, 3 reply, 4 done, 5 stop, 6 control STOP, 7 control TERM, 8 stall demand, 9 control stall-flush, 10 root stall-ack. Payloads: admit = leaf ID (119 bits, rest zero); part 0 = candidate key-prefix bits 0..107,
part 1 = key-prefix bits 108..215 (108 bits each, rest zero; prefix = table index plus fingerprint, proof.md step 7), part index in the header, so the two parts plus the admit record carry ID plus key prefix with
source, destination, type, part and tag explicit in each record; grant = assembly slot index (payload bits 0..9) || slot generation (bits 10..25), rest zero; part payload bits 108..117 = assembly slot index, bits 118..133 = slot generation, rest zero beyond the 108-bit prefix half (direct-index lookup, above); reply = match bit (payload bit 0, rest zero); done = completed-leaf count for the subtree (63 bits; 1
from a home leaf, aggregated counts from aggregators); stop = verified leaf ID (119 bits); control STOP = verified leaf ID, control TERM = zero; stall demand = blocks issued by the demanding generator in payload bits
0..93 (**94 bits**; per-generator blocks under 2^79 so untruncated), bit 94 counted-toward-threshold, bit 95 final/ exhaustion notice, rest zero; the root counts records and distinct sources, never payload block
values); control stall-flush = wave sequence (63 bits); root stall-ack = wave sequence (63 bits, source field carries the comb root index). Destination for admit/part is the designated generator leaf address (below 2^20,
in the 63-bit field); for grant/reply the home leaf address, taken from the admit/part source field, so the reply path needs no other addressing state; for done/stop/demand up and root stall-ack the destination field
is the sentinel 2^63-1 (root), and forwarders dispatch on type before destination (root acks travel only on the direct response-forwarder-to-root-control ack channels, never on the admit subfabric); for control records
the destination is the child subtree's root leaf address, or
the comb root index for comb-root control channels, and the
source field is the sending node's subtree-root leaf address,
or the sentinel 2^63-1 for root-originated control (STOP/
TERM/stall-flush from root control). **Sentinel dispatch:** destination sentinel 2^63-1 equals
the highest leaf address numerically, so dispatch is on
type/subfabric before destination: types 4, 5, 8, 10
terminate at aggregators/root, never forwarded by
destination; other types carry real destinations including
leaf 2^63-1. **Pairing is unique across homes**: assembly slot keyed by
(source home, tag); pending index makes outstanding tags
from one home distinct, source distinguishes equal tags;
parts accepted only into the slot reserved for that
(source, tag), either order, each part at most once. **Forwarder dispatch**: admit up-forwarders extract type (4 bits across words 0..2, about 5 instructions, priority traffic
only, inside the regeneration bound) and dispatch: admit records route by destination chunk toward the root and down; done records are counted toward the subtree total and not forwarded (one aggregate done sent up on
completion, payload = subtree leaf count); stop records are forwarded up only if first in the subtree (dedup flag), else dropped; demand records are forwarded up unchanged (no dedup, no aggregation -- each counted
demand is at least 16 issued blocks' worth of stall evidence, final notices carry exhaustion). The root admit forwarder turns admit records to the down leg, aggregates done (completion sets the TERM flag), writes the
first stop to the root-control handoff flag/payload (later stops dropped), and counts demand records in E bitmap/epoch-tagged D (epoch
initialised to 1, tag array zeroed at initialisation, clear
writes 0, 0 permanently absent, wrap zeroes array and resets
epoch to 1) with running counts, incrementing the 128-bit root-control trigger counter per exactly 2^20
counted demands (pinned threshold; cycle count and distinct set reset on any trigger) or on the tail trigger
|E|+|D| >= 2^20 (never parking, stall-demand.md). Part/grant/reply forwarders route every record by destination
chunk; their type is fixed by subfabric and checked at the sink. Home insert dispatches grant vs reply by subfabric ring and tag; leaf admission/part consumers dispatch by type/part fields. experiment.py packs/extracts these as bytes, two homes interleaving.

