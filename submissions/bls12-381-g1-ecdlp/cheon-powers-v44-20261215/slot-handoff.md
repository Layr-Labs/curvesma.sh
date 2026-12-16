# Assembly-slot return handoff: single-owner free list (v44)

This file is part of the proof of the v44-cheon package. It replaces
the v28 assembly-slot freeing rule, which was rejected because the
admission thread (pop/decrement) and the regeneration service thread
(push/increment) both mutated the shared free-list head and free
count with no atomic, lock or ownership rule, in a design that
otherwise has no locks: an interleaving could reuse a granted slot
or lose slots, and the experiment modelled only sequential
execution. v29 removed the second writer (retained since;
waiting claim-and-resume, home dispatch, routing.md). No lock.
Review of the first v29 draft then found a completion-ordering
defect in the return path itself: service enqueued the slot
return before advancing the service-FIFO head, so with the
service FIFO full, admission could drain, regrant and complete
the slot again and the part consumer's tail copy would land on
the still-occupied head entry, overwriting (losing) a queued
regeneration. The completion order below is the fix: reply,
mailbox reset, service-FIFO head advance, and only then return
enqueue and dispatch. Handoff cost restated <=160 instructions/
regeneration (register 39/dispatch 68 in v44;
itemised 155 below), inside same 512 allowance.

## Design: admission owns the free list; service returns by SPSC ring

Per generator leaf there are 1024 assembly slots (192 B each,
layout routing.md) and, new in v29, one **slot-return ring**:

- Capacity **1024 entries** (= the number of assembly slots), each
  entry one 4-byte word: slot index i in bits 0..9, slot generation
  in bits 10..25, bits 26..31 zero. Storage 1024 x 4 = 4096 B.
- `ret_head`, `ret_tail`: 8-byte unsigned counters modulo 2^64
  (16 B). Entry for counter value c is at index c mod 1024.
  Occupancy is `(ret_tail - ret_head) mod 2^64`, in [0,1024].
- **Producer: the regeneration service thread only**, sole writer
  of `ret_tail` and of ring entries. **Consumer: the admission
  thread only**, sole writer of `ret_head`. This is a bounded
  single-producer/single-consumer (SPSC) queue; no CAS, no lock,
  no retry loop anywhere in the handoff.
- The **free-list head word, free-count word, and bytes 12 (part
  mask), 13 (state) and 60..61 (next-free link) of a free slot are
  written by the admission thread only.** The service thread never
  stores to the free-list head, the free count, or any byte of the
  assembly slot after completion; it reads i and the generation
  from its service-FIFO copy (bytes 60..61 and 14..15 of the copy).
  The part consumer's writes (mask, state 2, part copies) happen
  while it owns a granted slot, before the service-FIFO copy is
  published (ownership table below); after that copy is published
  the original slot is read-only until admission reclaims it.

### Completion and return (service thread, once per request)

The completion order is fixed and load-bearing. After the reply
record (both parts if genuine) has been appended and the mailbox
reset (arrival=0, then expectation valid=0), and before
dequeuing the next service-FIFO entry, service:

1. loads i and generation g from the service-FIFO head copy
   into registers (the head copy may be overwritten once step 2
   frees its ring slot, so nothing may be read from it later;
   the reply and the reply scratch in the copy are already
   finished, which is why they precede step 2);
2. advances the service-FIFO head (increment + release store of
   its own counter), freeing the head ring slot;
3. acquire-loads `ret_head` and checks occupancy < 1024
   (fail-stop if not; proved unreachable below, including for a
   stale `ret_head`, so service never waits, blocks or retries
   on the return ring);
4. stores the entry word `i | (g << 10)` at `ret_tail mod 1024`;
5. release-stores `ret_tail + 1` (the entry store is visible to
   admission before the tail advance is);
6. `ldadd`s the admission nonempty/slot-return generation word
   and `dispatch`s the admission thread (single waiter).

Why step 2 must precede steps 4-6: slot i can be regranted only
after admission drains its return entry, which can happen only
after step 5 publishes it. With the head already advanced, a
regrant of i that completes again copies into the service-FIFO
tail slot, which -- even if the FIFO was full (1024 entries)
before step 2 -- is exactly the head slot step 2 freed, so the
copy never overwrites a live entry. In the rejected order
(return enqueue before head advance) that same interleaving
overwrote the unadvanced head entry and lost its regeneration;
experiment.py reproduces that overwrite under the old order and
asserts it cannot occur under this order. After step 5 service
holds no reference it may use: ownership of slot i has passed
to the ring/admission. Exactly-once: each service-FIFO entry is
dequeued once (step 2), steps 1-6 run once per dequeue, and
the return entry carries the generation the slot was granted
under, so each held slot is returned exactly once.

### Drain and grant (admission thread)

At the top of **every** admission loop iteration, before peeking
the admission FIFO, before any grant decision and before any wait
decision, admission drains the return ring:

1. acquire-load `ret_tail`;
2. while local head != snapshot `ret_tail`: load entry at
   `local head mod 1024`, extract i and g, and validate
   i < 1024, entry bits 26..31 zero, slot i state = 2 (complete)
   and slot i generation (bytes 14..15) = g (any failure is the
   fail-stop abort of proof.md step 7, before any mutation);
   then push slot i onto the free list in this order: store
   next-free = old head in slot bytes 60..61, store mask 0 /
   state 0 in bytes 12/13, store head = i, increment free count;
   finally increment its local `ret_head` copy;
3. release-store `ret_head` once at the end of the drain batch
   (also when the batch is empty, the store is skipped: nothing
   changed). Admission's local head therefore runs ahead of the
   published `ret_head` during a batch (publication lag):
   service's occupancy check may see a stale, smaller
   `ret_head` and hence a larger occupancy than the true one.
   That is safe -- the stale value never makes the ring look
   full at enqueue, proved below -- and it means service never
   sees a slot as returned before admission has actually
   pushed it.

Only after draining does admission test "admission FIFO nonempty
and free count > 0" and, if true, pop the free-list head
(i = head, head = next-free of slot i, free count decrement,
generation increment, state 1, mask 0, source/tag/stored ID
written, bytes 60..63 zeroed) and issue the grant as in
proof.md step 7. Pop and push are now executed by one thread, so
head and count are always mutually consistent at every point any
other thread could observe a consequence: count = 0 iff
head = 1024 (sentinel), count equals the free-list length, and no
slot is on the list twice. The intermediate states inside a push
(next-free stored before head/count) are observable only to
admission itself, the sole reader of head/count.

### Full/empty, boundedness

Invariant (partition): at all times each of the 1024 slots is in
exactly one class: (a) on admission's free list, (b) granted /
complete / in service / in completion (held; includes a slot
whose service thread is between completion steps 1 and 5, i.e.
after its service-FIFO head advance but before its return is
published), or (c) in the return ring (enqueued, not yet
drained; during admission's drain push it moves (c)->(a) at the
local head increment, after the push stores). Grant moves
(a)->(b), return step 5 moves (b)->(c), drain moves (c)->(a);
no other transition exists, and each is performed by the single
thread named above. Service-FIFO entries are exactly the held
slots that have completed and whose head advance (step 2) has
not yet run, hence a subset of class (b); a slot completing
into the FIFO is held and not yet an entry, so occupancy before
its tail copy is at most 1023 and the bounded 1024-entry ring
copy never overwrites a live entry (the producer asserts
occupancy < 1024 and an empty tail slot; experiment.py asserts
the same at scaled capacity). Likewise, before a return
enqueue the returning slot is in class (b), so true ring
occupancy <= 1023. **Stale `ret_head` never makes the ring
look full either:** the published `ret_head` lags admission's
local head only during a drain batch, by exactly the slots
that batch has already pushed onto the free list and not yet
regranted (grants happen only after the batch-end publication),
so observed occupancy = true occupancy + lag <= true occupancy
+ free count = 1024 - held count <= 1023, the returning slot
itself being held. Hence **the ring can never be full at
enqueue**, service never waits on it, and capacity 1024
suffices with one entry to spare. Empty is
`ret_head == ret_tail`; admission then grants only from the
existing free list. Counters are modulo 2^64; occupancy is a
difference of counters that never differ by more than 1024, so
wrap is harmless (modelled across the boundary in
experiment.py, as for the other FIFOs).

### Liveness: no lost dispatch

Admission waits only in this order (the package-wide
generation-wait order, routing.md): (1) acquire-load the
admission generation word, call it g0; (2) drain the return ring;
(3) check FIFO-nonempty and free-count > 0; (4) if false,
register waiter with snapshot g0 (routing.md activity
descriptor claim word desc+0, home-only dispatch). Both updaters
release-publish their condition before `ldadd`ing generation
and dispatching: the admission
consumer release-stores the FIFO tail, then increments; service
release-stores `ret_tail`, then increments (completion step 6).
If a
return is enqueued before step (1)'s load, its `ret_tail` release
store happens-before the generation increment admission could
have loaded, so the drain in step (2) acquire-loads a `ret_tail`
that includes it. If it is enqueued after step (1), the generation
word differs from g0, so register recheck resumes immediately
and the loop re-drains. No interleaving leaves admission waiting
while a returned slot and queued admit both wait: dispatch is
generation `ldadd` + claim-swap of completion step 6: the
one claim returning nonzero owns the resume (exactly once),
the other coalesces. A dispatch while admission runs is
harmless (generation changed; recheck). Progress needs only
claim fairness (routing.md).
Deadlock: service never waits on the ring (never full), admission
never waits holding anything service needs, and the admission
FIFO space dispatch pair is unchanged.

### Cost and storage (charged inside the existing allowance)

Per regeneration, itemised scalar instructions (restated; the
earlier 47 omitted the grant pop, the service-FIFO head
advance, the `ret_head` publication and addressing/loop
branches):

- Completion/return (service): load i/generation 2, form entry
  word + ring address 3, acquire-load `ret_head` 1, occupancy
  subtract/compare/branch 3, service-FIFO head increment +
  release store 2, entry store 1, `ret_tail` increment +
  release store 2, generation `ldadd` 1, dispatch 68, loop
  branch 1. Total **84** (2+3+1+3+2+1+2+1+68+1).
- Drain (admission, per returned slot; each slot drained once):
  entry load 1, extract i/g 2, validate (i bound, spare bits,
  state, generation: 4 compares/branches counted as 6 with
  loads), push stores (next-free, mask/state, head) 3, count
  increment 1, local ring-head increment 1, address/loop 3,
  `ret_head` release publication amortised 1 (once per batch,
  charged per slot). Total **18**.
- Drain/wait check per admission iteration: generation load 1,
  acquire-load `ret_tail` 1, compare/branch 2, loop branch 1,
  plus register waiter 39 worst case once per wait episode
  (charged to dispatch that resumes it, at most one per
  return/admit enqueue). Total **44**.
- Grant pop (admission): head load 1, count load 1, next-free
  load 1, head store 1, count decrement 1, generation increment
  1, state/mask store 1, sentinel/count compare+branch 2.
  Total **9**.

Handoff total 84 + 18 + 44 + 9 = **155, declared <=160 per
regeneration** worst case, inside existing 512-instruction
mailbox/assembly-slot allowance per regeneration (ledger.md),
which also covers reserve writes, part lookup/validation, the
192-byte service-FIFO copy (24 loads + 24 stores) and mailbox
handling. Per-leaf total 5874, recomputed 117.160915,
claim 117.22 (ledger.md).
No per-leaf cost is added: regenerations are capped at 2^40
system-wide (ledger.md), so even charging 160 to every
regeneration is negligible against expected work, exactly as
for the 512 allowance it sits inside.

Storage: ring 4096 B + head/tail 16 B = **4112 B per generator**,
2^32.006 B system-wide over 2^20 generators. Generator leaf-local
total becomes 621,880 + 4,112 + 6,352 activity/executor allowance = **632,344 B = 2^19.270**
(table-routing.md); queue storage system-wide stays under
2^80 bytes and peak memory stays at most 2^126.01 bytes
(table-dominated). Initialisation: `ret_head = ret_tail = 0`
(2 stores per generator, in ledger.md initialisation); ring
entries are not zeroed -- head/tail define the valid entries and
every entry is written before it is read.

## Ownership audit: other shared mutable structures

Every shared mutable structure in the regeneration path, and the
counters it interacts with, has exactly one writer per word, or
is an atomic `ldadd` word, or changes writer only across a
release/acquire handoff with the previous writer provably silent.
No structure has two unsynchronised writers.

| Structure | Writer(s) | Synchronisation |
|---|---|---|
| Assembly free-list head/count, free-slot bytes 12/13/60..61 | admission only | single owner (this file) |
| Return ring entries, `ret_tail` | service only | release tail; admission acquire |
| `ret_head` | admission only | release after drain; service acquire (occupancy check) |
| Assembly slot granted fields (state 1, mask 0, source/tag/ID, generation) | admission only (generation: admission is sole writer at all times) | grant record publishes i+generation to home; parts echo them |
| Assembly slot part copies, mask bits, state 2 | part consumer only, while slot granted | validates state/generation/source/tag before each write; publishes via service-FIFO tail release |
| Service-FIFO entries/tail | part consumer only | tail release; service acquire |
| Service-FIFO head, head-copy state 3/scratch | service only | sole consumer; head release-advanced before return enqueue (completion step 2), so a regranted slot's tail copy lands in the freed head slot |
| Admission FIFO entries/tail | admission consumer only | tail release; admission acquire |
| Admission FIFO head | admission only | space generation `ldadd` + dispatch |
| Pending table bump counter, free-list head, slot fields/links (per home) | home insert only: it is sole consumer of bulk/grant/reply at the leaf and sole producer of the outboxes, so allocation (bulk path) and freeing (reply path) are the same thread | single owner; outbox producers only dequeue records, never touch pending state |
| Mailbox expectation word | service only | release store before issuing requests; consumer acquire |
| Mailbox digit slots | mailbox response consumer only | written before arrival release store; service reads only at count 3 |
| Mailbox arrival word | consumer increments (release store of packed count/mask); service resets to 0 only after observing count 3, when exactly-once delivery proves no further consumer write can occur before the next expectation is issued | writer change across acquire of count 3 + reset before reissue; never concurrent |
| Pipeline arrival counts (16 blocks) | response consumer increments; assembly resets only after count 3M observed, same argument | as mailbox |
| Outbox entries/tail (admit, part) | home insert only | tail release; producer acquire |
| Outbox head | outbox producer only | nonempty/space generation `ldadd` + dispatch |
| Doorbell ring tail, event-generation words | many producers, `ldadd` only (single atomic, no read-modify-write race, no retry) | slot sequence release/acquire per routing.md |
| Doorbell ring head, slot-sequence reset | ring consumer only | credit mailbox release after processing |
| Credit mailbox `cum_returned` | channel consumer only | release store; producer acquire before buffer reuse |
| Demand slot (per generator) | issue thread sets/resets state+count; home insert reads and marks enqueued only under the demand-state release/acquire order of stall-demand.md, and issue does not rewrite while state is pending | state-word handoff, stall-demand.md |
| Root trigger counter/seqlock, E/P/D accounting, STOP/TERM flags | root admit forwarder only (sole writer); root control reads via 128-bit seqlock / flag acquire | stall-demand.md |
| Wave ack/type-13 counters at aggregators/root | the aggregator thread owning that subtree counter only; children report by records, not shared writes | wave-backpressure.md |
| Dirty-list head/tail (comb buckets) | generator issue thread only | single owner |
| Handoff queues (comb-root control) | SPSC: control producer tail, forwarder head | capacity 4, generation wait, routing.md |
| Waiter claim descriptor (64 B/activity, w0 claim word) | activity publishes, claimer `swpal`s to 0 | atomic claim, exactly one winner; updater writes condition/generation + claim word only (routing.md) |

In particular the two structures most similar to the rejected
free list are already single-owner: pending allocation is
home-insert-only (alloc and free in one thread), and the mailbox
arrival word's two writers are separated by the count-3
exactly-once barrier specified in proof.md step 7. The assembly
free list was the only two-writer structure; the current design makes it
single-owner like the rest.

## Experiment

experiment.py (routing_check_b.py, embedded) models the return
ring in the end-to-end assembly scenario (reply, mailbox reset,
service-FIFO dequeue, then return enqueue, in that asserted
order; free count unchanged until admission drains before its
next grant; generation wrap and FIFO/ring counter wrap across
2^64). The instruction-granularity interleaving model
(score_check.py, embedded) decomposes admission
drain/push/pop/register, service completion (reply append, mailbox
arrival reset, expectation clear, FIFO head advance, stale
`ret_head` check, return entry store, `ret_tail` publish,
generation `ldadd`, dispatch -- each a separate micro-step) and
part-consumer completion (bounded service-FIFO ring copy with
capacity/empty-tail-slot assert, then tail publish) into
single-store/single-load micro-steps over a scaled 4-slot /
4-entry-FIFO / 4-entry-ring system. It explores exhaustively
(state-space search, 2506 states / 4623 transitions / 461 goal
states) every interleaving from the all-slots-complete,
full-service-FIFO state with a pending demand, through up to
two service completions and two regrants, asserting after every
micro-step the partition invariant, head/count consistency,
service-FIFO occupancy <= capacity with distinct held entries,
no double grant, no lost slot, entry generation validity, and
`ret_head` publication lag (local head ahead of published head
during a drain batch, lag up to 2 observed) with the stale
occupancy check never full; waiting states and immediate
registration resumes (lost-dispatch race) are both reached. It also runs
200 randomised schedules with random demand/completion
arrivals, reproduces the rejected completion order (return
enqueue before head advance: full FIFO, regrant, recompletion
hits the capacity assert on the still-occupied head entry, so
the lost regeneration is detected), and runs the v28
shared-head/count rule and asserts that rule does violate the
invariant, so the tests are known to be sensitive to both
rejected defects.
