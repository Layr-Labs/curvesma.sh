# Stall waves, demand backpressure and control handoffs

Part of the proof of the v46-cheon package. This file specifies
the demand-counted stall wave (routing.md flush rule (4)), the
parked-generator (type-13) accounted trigger that fixes the
v27 liveness rejection, the second-demand backpressure state,
and every control handoff those mechanisms use. It is split from routing.md only to keep every
package file under 60 KB; the channel, credit, doorbell and
conditional register/dispatch mechanism is routing.md's, unchanged.

## Valid comb address space (no invalid roots or shards)

There are six comb tables (proof.md step 3), so the 3-bit table
field takes values 0..5 only; values 6 and 7 never occur and
have no root, shard, channel, descriptor, bucket, doorbell ring,
EOF count, stall ack, STOP or TERM delivery. A comb root is
selected by table (3 bits, 0..5) and digit bits 72..84 (13
bits): exactly **R = 6 x 2^13 = 49,152 valid roots**. Each valid
root's partition contains the **S = 2^16 shards** selected by
digit bits 56..71, all valid because the table is already
fixed valid; total shards R x S = 3 x 2^30 = 6 x 2^29, matching
step 3. Every topology count in this package uses R, not 2^16,
for roots: a generator has bulk and regeneration channels to
each of the R roots per class and receives return channels from
R roots; root control has one control channel to each of the R
roots and one stall-ack channel from each; the generator
response consumer counts R root EOFs; a stall wave broadcasts
to R roots, publishes R x S = 3 x 2^30 stall chunks and
receives the same number of shard acks and R root acks; STOP
and TERM type-3 delivery to shards is 3 x 2^30 chunks. Shards
per root remain S, so a root request forwarder counts 2^20
generator EOFs and a root response forwarder counts S shard
EOFs. Bucket selection at a generator forms the root index
only from a table in 0..5 (three digits, two bases), so no
fetch can address an invalid root.

## Stall waves are serialised; triggers are counted, not queued

**Trigger: pinned demand threshold plus accounted
(tail/parked) trigger.**
The demand threshold is a pinned constant: exactly
**2^20 counted demands per demand trigger**, never
recomputed from the active generator count. Throughout,
**b is the number of blocks issued** by a generator at a
demand point (latest issued block index b-1, b >= 1; final
demand at b = Q, its quota in blocks), and the issue-local
**last-demanded register is initialised to 0**. Since b = 0
is never a demand point, the first window-full demand
(b = 16) is neither deduped (b != 0) nor rate-limited
(b - 0 = 16); there is no first-demand deadlock. A generator
sends a counted demand at most once per **16 blocks issued**
(demand rate limit, below; final demand exempt), each
counted demand charged to a distinct blocks-issued count b,
successive values at least 16 apart, so counted demands are
at most total blocks/16 + 2^20 and demand-trigger waves at
most total blocks/(16 x 2^20) + 1. The pinned threshold
alone deadlocks in two accounted remainders. Tail: some
generators exhaust quota (final demand once) and the remainder,
fewer than 2^20, wait window-full; no further demands arrive
and no wave fires. Parked (the v27 rejection): in a non-final
generation wave, G-1 generators reach wave quota, flush, send
type-13 and wave-park, while one laggard below quota fills its
16-block pipeline; its requests strand in small root-to-shard
buckets below full/quiescence/age thresholds, its single
counted demand cannot meet the pinned threshold, the tail
trigger is inapplicable (nobody is exhausted), and the
wave-end drain needs all G type-13 records, which the laggard
cannot reach without that drain -- a permanent wait. The
accounted trigger therefore counts wave-parked generators as
exhausted-for-demand, exactly as exhausted generators are
counted in the tail.
The root admit forwarder therefore also tracks the set **E**
of distinct exhausted generators (final-demand notice,
below, counted once per generator; duplicate notice is a
protocol error) and the set **D** of distinct non-exhausted
generators that have sent a counted demand since the last
trigger of either kind. Representation, exact: E is a
2^20-bit bitmap (128 KiB) with a **running count** |E|;
D is a 2^20-entry array of 64-bit **cycle-epoch tags**
(8 MiB) with a running count |D|. **Tag values are pinned:**
the current epoch is **initialised to 1**, the tag array is
**zeroed at initialisation**, a generator is present in D
iff its tag equals the current epoch, **clearing a tag
(final record) writes 0**, and **0 is permanently absent**
(it never equals any current epoch, since the epoch is
never 0). The epoch increments on every trigger, so D is
cleared by epoch advance, never by a bitmap scan, and no
population count is ever computed; the first cycle is
therefore empty at start (zeroed tags 0 != epoch 1), not
full. On epoch wrap (increment from 2^64-1; at most 2^12
wraps in a run by the trigger bound below) the tag array
is **zeroed and the epoch resets to 1**, so the post-wrap
cycle is likewise empty. Zeroing is charged explicitly:
initial E-bitmap (128 KiB) plus D-array (8 MiB) zeroing is
(8 MiB + 128 KiB)/64 x 2.125 = 282,880 instructions in
initialisation; each wrap zeroing is 8 MiB/64 x 2.125 =
278,528 instructions, at most 2^12.32 wraps under 2^30.4
instructions total, inside stall-accounting slack below
(amortised under 2^-86/digit); neither moves any bound.
experiment.py tests the first-cycle tail and a post-wrap
tail (epoch 2^64-1 -> wrap -> epoch 1, tags zero).
The root admit forwarder -- the same sole writer that
processes demand records and counts type-13 records, serially,
so every update below is atomic with respect to the others --
also tracks the set **P** of wave-parked generators for the
current non-final wave: P is the existing type-13 bitmap
(2^20 bits, 128 KiB, wave-backpressure.md) with its running
count |P|, now **retained** from the first type-13 of the
wave until the both-complete wave-complete transition
(ack total exactly W **and** |P| = G, either order;
wave-backpressure.md phase 5), not reset at count G and not
cleared by an ack total of W reached while |P| < G.
Invariants, maintained by the updates below:
**P, D and E are pairwise disjoint**, |P| is the bitmap
population count, and in a non-final wave E is empty (no
generator exhausts its total quota before the final wave,
wave-backpressure.md) while in the final wave P is empty
(cleared at the previous wave-complete; no type-13 is sent
in the final wave). Home insert enqueues a pending demand
before any type-13 from the same generator (scan order:
grant, reply, demand retry, then type-13/ack enqueue;
type-13 is not enqueued while that generator's demand slot
is pending-unenqueued), and per-source admit order is
preserved through the aggregators (the STOP-before-ack
argument, wave-backpressure.md), so every counted demand a
generator sent before wave-waiting is processed at the root
before its type-13: no stale demand from a parked generator
can arrive after it enters P, and no demand generated in
wave w is first counted in wave w+1.

A demand record updates the structures atomically in this
order: a final record enters **E only** for bitmap/tag
purposes (set E bit, |E| += 1, clear its D tag, |D| -= 1
if it was present) and its counted bit, if set, affects
**only the cycle demand count** (+= 1), never D (a final
record from a generator in P is a protocol error, fail-stop
before mutation: issue is wave-parked until release, and P
is cleared before release, so it cannot occur); a counted
non-final record increments the cycle count and enters D
(tag store, |D| += 1) if not already present this epoch
and not in E **or P** -- a counted record from a generator
already in E or P (duplicate injection only, by the ordering
above) affects only the cycle count and never double-counts
that generator in D. A **type-13 record** updates likewise:
source below 2^20 and wave equal to the root's current wave
asserted (stale/future wave fail-stop before mutation, as
before). Ack completion does not advance the root's current
wave (phase-5 join), so a type-13 delayed behind its own
leaf's ack -- outbox occupancy 62, ack limit below 63,
type-13 limit below 62 -- still arrives current-wave and is
counted, never stale-aborted; only a post-transition copy
(unreachable on exactly-once channels, since the transition
needs every type-13 counted) or a future wave aborts; if its P bit is already set it is an idempotent
duplicate drop with no count change and no trigger check
(state did not change); otherwise set the bit, |P| += 1,
clear its D tag (|D| -= 1 if present, preserving
disjointness), and only then run the same trigger check --
so the last waiter's type-13 can itself complete the
accounted sum when the laggard already demanded. If that
type-13 makes |P| = G it instead fires the separate
wave-end trigger (wave-backpressure.md phase 2; D is then
empty, since every type-13 cleared its sender's tag, so no
accounted trigger can also fire). Only **after** each such
atomic update does the root check, with **>=** in both
cases: if cycle count >= 2^20, or if D is nonempty, E or P
is nonempty, and **|E| + |P| + |D| >= 2^20** (**accounted
trigger**: every generator is exhausted, wave-parked, or
has demanded in this cycle; the tail trigger is the
P-empty case, the **parked trigger** the E-empty case),
exactly one trigger fires: the trigger counter increments
once (seqlock handoff and gated dispatch below), cycle count
resets to 0 and the D epoch advances, while **E, P and
their counts are retained** -- exhaustion and parked
credits are never spent by a demand or accounted wave, so
the trigger is not one-shot: after the stall wave drains
the stranded buckets and the laggard issues its next
16 blocks and demands again, |P| + |D| reaches 2^20 again
and it refires, once per window-full episode, until the
laggard reaches quota. Using >= and checking only after
the atomic update means a record that simultaneously
completes the accounted sum and the cycle threshold fires
one wave, never double-increments past an equality test,
and cannot skip the accounted condition. **Release clears
P, at the join only:** the root admit forwarder holds two
independent completion conditions for wave w -- ack-complete
(ack total exactly W) and |P| = G -- and runs the same join
check after each ack aggregate and each type-13 update
(wave-backpressure.md phase 5). Whichever completes first
is held with no side effect on the other: ack total W with
|P| < G sets ack-complete only (P retained, current wave
unchanged, no handoff, no release, accounted-trigger
accounting unchanged), and |P| = G with acks incomplete
retains P at G after firing the wave-end trigger. Only when
both hold does it, atomically and exactly once, zero the P
bitmap, reset |P| to 0, clear ack-complete, advance its
current wave, and only then write the wave-complete handoff
flag and dispatch root control, which broadcasts release; no
wave w+1 type-13 or demand can precede release, so P is
empty throughout the release broadcast and the whole final
wave. Aggregators advance their ack wave on aggregate
publish without a join: they forward type-13/demand/stop/
done wave-agnostically (root-only wave validation), and ack
w+1 needs release w, so root-only gating suffices.
Bitmap zeroing (128 KiB, 4,352 instructions) is the same
zeroing already charged in the wave ledger, moved from
count G to wave-complete; the join adds one flag byte in
existing root padding and a 4-instruction check per type-13
plus 16/wave (under 2^22.001/wave, wave ledger), no new
message or channel, and the trigger check is O(1) (two
adds, two compares) inside the per-record accounting below.
Test/set/tag operations are O(1) per demand or type-13
record (word load, bit test, or/store, running-count and
accounted-sum update, about 10 instructions, inside demand
routing accounting); source
field of a demand record is the generator leaf address
below 2^20, asserted at the root. experiment.py drives
demand records end to end (demand slot -> outbox -> admit
channel -> root trigger counter) for these cases, including
loss (withheld final notice: no tail until delivered) and
duplication (duplicated exhaustion notice rejected).

**Liveness.** Consider any non-final wave with no STOP or
TERM latched (either ends the run and abandons the barrier,
wave-backpressure.md). Generators in P have reached quota;
every other generator either is still issuing -- finite
quota, so under eventual fairness it reaches quota and
parks, or fills its 16-block window -- or is window-full
parked. If every non-parked, non-exhausted generator is
window-full waited, each has either a counted demand in the
current cycle (in D), a pending/blocked demand that will
enqueue and enter D (backpressure argument below), a
**deduped wait** (b = last-demanded: that counted demand
is pending-unenqueued, enqueued in transit to the root, in
D, or was consumed by a trigger whose wave snapshot
included its flushed chunks -- the four sub-cases of the
rate-limited case below), or a rate-limited wait
(b - last-demanded < 16, b > last-demanded) whose last
counted demand is likewise pending, in transit, in D, or
was consumed by such a trigger. The initial
last-demanded = 0 cannot dedup or rate-limit the first
demand (b = 16 at first window-full, above). In the last case the wave delivers responses
for all 16 window blocks at that demand, so under the fair
scheduler all 16 slots eventually free and the generator
issues exactly **16-k further blocks** where k = b -
last-demanded (1 <= k < 16; then b - last-demanded = 16
and it demands again, entering D)
or exhausts quota (entering E by final notice) before it can
park permanently. Hence a permanently waiting remainder
implies |E|+|P|+|D| reaches 2^20 -- every generator
accounted for -- and an accounted trigger fires on whichever
record completes the sum, the last demand or the last
type-13 (>= check after the atomic update, above). This
covers the v27 counterexample directly: G-1 parked plus the
laggard's one counted demand gives |P| + |D| = 2^20 with
cycle count 1 and E empty, and the parked trigger fires
where neither the pinned threshold nor the tail trigger
could. Its snapshot includes chunks flushed before each
demand and before each type-13 (flush-all precedes both),
the wave flushes every dirty shard/response/return bucket
in phase order regardless of size, quiescence or age --
including the laggard's stranded small root-to-shard
buckets -- responses deliver into pre-reserved arena slots,
all 16 pipeline blocks of each demander assemble and its
slots free. Each demander then issues at least one further
block (quota not reached, window empty) and either reaches
quota and enters P, or window-fills and, after exactly the
rate-limit interval above, demands again and re-enters D
while P is retained, refiring the parked trigger. Total
blocks per wave are finite (G x 2^48), so after finitely
many such episodes every generator reaches quota, |P| = G,
the wave-end stall wave, marker cascade and ack aggregation
complete the wave in whichever order ack-total-W and |P| = G
arrive, the join fires and release clears P; the symmetric case
of several laggards is identical, the accounted sum
completing only when the last not waiting generator has
demanded or parked, and each stall wave advancing every
demander. No generator waits permanently in tail, parked
or adversarial schedules under eventual fairness; progress
otherwise is by issue, age/full/quiescence flush, EOF,
STOP or TERM. The final wave is the P-empty tail case with
EOF/done drain, unchanged.

**Wave bound.** Publish chunks per wave are as in Accounting
below: return-bucket flush is **R x 2^20 per wave** (every
generator's return bucket at every root, exhausted
generators included -- charging only demanders' R x |D|
undercharges the tail, since exhausted generators' return
buckets flush in every tail wave until TERM). Demand waves
contribute at most 6.25/16 = 0.391/digit. For tail waves,
let A = |D| at the trigger. Between tail triggers every
demander in D must demand again to re-enter D, requiring at
least 16 further blocks issued (rate limit) or exhaustion,
so sum of A over tail waves is at most total blocks/16 +
2^20. The per-tail-wave chunk count (return R x 2^20, shard/
control at most 4RS+2R, handoff operations) is bounded by
cases on the number of tail waves: if A >= 2^19 at every
tail wave, tail waves are at most (total blocks/16+2^20)/
2^19; if A drops below 2^19, more than 2^19 generators
have exhausted, each having issued its full quota (quotas
differ by at most one block per side, proof.md step 4),
while tail waves are at most max-quota/16 + 2^20 (each tail
wave, every remaining generator issues 16 blocks or exhausts
before the next). Either case bounds tail-wave publish,
full return flush included, at
(320(R x 2^20+4RS+2R)+192R)/(24 x 2^40) = 0.781/digit.
For parked waves, per generation wave: choose a generator
that waits last in that wave, or, if the wave is aborted by
STOP/TERM with some generator never waiting, any
never-waiting generator. At every parked trigger of the wave
that generator is not waiting and unexhausted, so the accounted
condition puts it in D; the trigger consumes that D entry,
so distinct parked triggers consume distinct counted demands
of that one generator, whose blocks-issued values in the
wave are at least 16 apart (rate limit; ordering above keeps
its wave-w demands counted in wave w) inside a quota of
2^48 blocks: at most **2^44 + 1 parked triggers per wave**,
each one ordinary serialised stall wave costing
320(RG + 4RS + 2R) + 192R = 2^44.229 instructions (Accounting
below), at most 2^88.229 instructions per wave, i.e.
2^88.229 / (3 x 2^88) = **0.391/digit** over the wave's
digits. Total stall publish is therefore at most
**1.60/digit** (recomputed 0.391 demand + 0.781 tail + 0.391
parked = 1.563), well inside the previous 6.25/digit
wave bound and inside the publish allowance below;
experiment.py recomputes it. The declared publish bound
25.20/digit is retained conservatively (recomputed bound
about 21.66/digit, comb-routing.md step 5).

At most **one stall wave is active at any time**, globally.
Root control broadcasts wave w only after wave w-1 has
completed (root acks from all R roots, below) or been abandoned
on STOP/TERM. A future-wave shard ack therefore cannot exist:
shard acks for wave w+1 are generated only after root control
consumed every root ack for wave w, which is after every root
counted all S shard acks for wave w. The stale-ack deadlock of
an unserialised design (future acks dropped as stale, current
wave never completing) is excluded by construction, and no
per-wave ack table is needed: each root response forwarder
holds one ack counter for the one active wave. Wave sequences
in chunk headers (word 1) and records (63-bit payload) are the
low 63 bits of the wave number; aliasing is unambiguous because no shard or root ack
for a wave can remain outstanding when a later wave starts
(completion requires consuming them), and after an abandonment
no further wave starts.

The root admit forwarder hands triggers to root control
**without a bounded ring and without ever waiting**. It is the
sole writer of the root-control handoff words: a 128-bit
trigger counter `waves_issued` (low word, high word) guarded
by a **128-bit seqlock version** (version-low word,
version-high word), a STOP flag with both verified leaf IDs
in six payload words (stored ID words 0..1, candidate ID
words 2..3, home word 4, tag+mask word 5; mask=3 only when
both STOP-pair parts arrived, ledger.md handoff), a TERM
flag, and it reads the
`waves_completed_low` word below. **Handoff layout/granules:** 64 B-aligned block: version pair +0..15 (own granule), counter pair +64..79, STOP flag+IDs +128..191, TERM +192, `waves_completed_low` +256, event-generation +320, padding elsewhere; no monitored/atomic words share a granule, so counter/STOP/TERM/completed/event stores cannot clear version monitor or wake version waiter. Reader `LDAXP`+`CLREX` **every** path (never `STLXP`); writer sole `STLXP` user, reader `LDAXP` also arms version monitor (residue below). No `SEV`: wake is writer post-commit event `ldadd` + dispatch claim. **Version width and
atomicity, specified:** the version is a 128-bit integer
stored as an aligned word pair; writer and reader load/store
the pair atomically (AArch64 **`LDAXP`/`STLXP`** acquire/
release exclusive pair accesses -- not the non-acquire/
release `LDXP`/`STXP`). The writer is sole and keeps the version in a local
register `ver_reg`; every `STLXP` stores exactly
**`ver_reg + 1`** and is immediately preceded by an `LDAXP`
of the version pair (loaded value asserted equal to
`ver_reg`), and if the `STLXP` fails because a reader pair
load cleared the exclusive monitor, the writer
**re-executes the `LDAXP`** before retrying the `STLXP`
with the same `ver_reg + 1`; it never retries a
store-exclusive without a new load-exclusive, and `ver_reg`
advances by 1 only on a successful store. Each trigger is
therefore **+1 to odd, then +1 to even** (two stores, never
a single +2), and dispatches root control after the even commit
(below). Writer retry count is bounded: a retry requires a
reader `LDAXP` between the writer's `LDAXP`/`STLXP` pair,
the reader spins at most 4 attempts then registers a
waiter (routing.md) issuing no pair loads, so at most 8 retries per trigger
(two version stores), each charged to that reader load in
the ordering slack. Exact exponents: cap leaves 2^118.721,
total blocks 2^98.721, demand triggers at most
2^98.721/(16 x 2^20) = 2^74.721, tail waves at most
max-quota/16 + 2^20 with max quota 2^78.721 blocks per
generator, parked waves at most (2^44 + 1) per generation
wave over at most 1,769,906,445 waves = 2^74.721, so
triggers (demand plus tail plus parked) are under
**2^76.32** and version increments under **2^77.32**, far
below 2^128: **the 128-bit version never wraps in a run**. Its low word wraps modulo 2^64 about 2^14 times;
the high word distinguishes those epochs, so a reader
delayed across 2^64 version increments (low word identical,
high word changed) still sees a changed version and retries
-- the torn-accept failure of a 64-bit version is excluded.
**Ordering, specified:** seqlock writer: `LDAXP` version
pair, `STLXP` `ver_reg + 1` (odd; retry from the `LDAXP`
on failure), `dmb ish` (so the odd store is visible before
the counter stores), store counter low, store counter high,
`LDAXP` version pair, `STLXP` `ver_reg + 1` again (even,
retry from the `LDAXP` on failure; release semantics make
counter stores visible before the even version), then event-
generation `ldadd` + dispatch claim of root control.
Seqlock reader (sole): `LDAXP` version, **`CLREX` at once**;
if odd retry; load counter low/high; `dmb ishld`; `LDAXP`
version again, **`CLREX` at once**; if changed retry.
Every reader `LDAXP` pairs with priced `CLREX` before any
branch/retry/register/accept exit: all paths disarm monitor.
**Reader spin is bounded and starvation-free:** the reader
spins at most **4** failed attempts, then registers waiter
on root-control event generation (register 39, routing.md)
and re-reads only after writer's post-commit dispatch claim
(coalesced claims recheck version, re-enter bounded spin). While
waiting it issues no pair loads, so cannot repeatedly clear
writer's exclusive monitor; writer's next pair succeeds and
its claim dispatches reader exactly once. Writer priority is
structural, not scheduler-dependent. Accounting: writer ~16+fences+dispatch 68; reader <=16/
attempt incl. 2x`CLREX`, <=4 attempts, <=1 register 39 and
<=1 residue idle (7) per trigger, in stall slack. **Event residue, priced:** version store between reader
`LDAXP`/`CLREX` sets root executor's 1-bit event register;
`CLREX` disarms monitor, not event (proof.md); neighbour
granule stores set neither. Next `WFE` consumes it (idle 7 or hole 4): <=1 extra
iteration/trigger read in stall slack (bit coalesces;
none sets it post-`CLREX` pre-next `LDAXP`). Ready/hole
residue charged per-push, exhaustive split (routing.md v42, retained v46,
windows (a)-(e), max 19/push); no clear step.
A torn low/high pair is therefore
never accepted, including across the counter 2^64 boundary
and the version-low 2^64 boundary (both modelled in
experiment.py with split writer/reader steps, version words
modulo 2^64). STOP/TERM: payload stores, then flag release
store, then generation `ldadd` and dispatch (unconditional,
below); for STOP the flag store happens only at mask=3 (both
ID parts written), a partial pair sets no flag and root
control never enters stage 2 on it; duplicate/later STOP
parts are dropped by closed dedup state. Reader
acquire-loads the flag before loading payload, validates
mask/IDs/sides, copies 48 B to its stage-2 buffer. Retries correspond to concurrent reader pair loads, at
most 8 per trigger (above).
Root control tracks `waves_completed` in 128 bits locally,
derives pending waves as issued minus completed, and
release-stores its low 64 bits to the shared
`waves_completed_low` word after every completion (and
before every check/register episode below). Multiplicity is
preserved exactly by the counter: triggers arriving while
root control is credit-waiting mid-broadcast, waiting for
root acks, or broadcasting STOP/TERM are counted, never
coalesced into a boolean and never overwritten, and the
admit forwarder's demand/done/stop/admit forwarding is never
blocked by root control. This replaces the capacity-16 local
ring, whose overflow under stall triggers during a
credit-waiting broadcast was unspecified. The handoff is O(1)
memory and O(1) instructions per trigger, stop or TERM.

**Dispatch-generation wraparound (trigger `ldadd`s while root
control checks/parks).** Root control waits on a 64-bit
event-generation word shared by root-ack doorbell publishes
and admit-forwarder handoff updates. Unconditional trigger
`ldadd`s could in principle wrap that word back to the
expected value while root control is preempted between its
generation load and its park (triggers under 2^76.32 in a
run, above), losing the dispatch. They are therefore gated: after
committing a trigger increment and executing a `dmb ish`
(modelled as an explicit fence operation in experiment.py),
the admit forwarder acquire-loads **`waves_issued_low`**
and `waves_completed_low`, computes pending modulo 2^64 as
`(waves_issued_low - waves_completed_low) mod 2^64`, and
`ldadd`s the generation
and dispatches root control **only if that value lies in
1..2^20**; otherwise it neither `ldadd`s nor dispatches (root
control already has, or is already runnable for, pending
work and rechecks the counter before waiting). STOP and
TERM `ldadd`/dispatch unconditionally (once each). Root control
likewise executes `dmb ish` after storing
`waves_completed_low` and before loading `waves_issued` and
the generation in every check/register episode, so by the
two-sided full-fence (Dekker) pattern either root control
sees the new trigger and does not wait, or the forwarder
sees the new completed word and the pending value for the
first trigger after a quiescent check is 1, inside the gate.
Gated `ldadd`s are at most 2^20 per 2^64-trigger cycle, hence
under 2^20 x (2^12.32 + 1) < 2^32.32 in the whole run.
Ack `ldadd`s in any one check/register episode are at most R
(one ack per root for the one active wave; no new wave
starts without root control) plus at most R stale acks from
an abandoned wave. The generation therefore changes by
under 2^32.32 + 2R + 2 during any episode in which root
control is between generation load and park, and by at
least 1 if a trigger, ack, STOP or TERM event that root
control has not already seen occurs in that episode: it
cannot wrap back to the expected value, and no dispatch is
lost. The gate computation is about 6 instructions once per
trigger, in the stall accounting below.

Root control's loop priority is fixed: (1) STOP flag, (2) TERM
flag, (3) root-ack consumption for the active wave, (4) start
the next pending wave. It waits only on its event-generation
word (shared by root-ack doorbell publishes and gated
admit-forwarder handoff updates, above; single waiter,
conditional park), rechecking flags, ack ring and counter
after every dispatch in that order; each check/register episode is
exactly: **release-store `waves_completed_low`, `dmb ish`,
load the event generation, check flags/ack ring/counter,
conditional wait on the loaded generation** (Dekker order:
the completed store precedes the generation load, never
the reverse).
Broadcasting a wave is a cursor over the R root control
channels in index order, publishing one immediate-flush
type-9 stall-flush record per root under the usual 2-chunk
credit window. If a root's control consumer is slow and both
credits are outstanding, root control credit-waits mid-broadcast
retaining the cursor and the head record exactly as routing.md
specifies; triggers, STOP and TERM accumulate in the counter
and flags meanwhile, root acks for roots already sent
accumulate in the ack doorbell ring (R inbound ack channels,
capacity 2^18, at most one ack per root for the active wave).
At each root boundary after a credit dispatch, root control
rechecks the STOP and TERM flags before publishing to the next
root: on STOP or TERM it abandons the wave (remaining roots
receive no stall record), cancels all pending waves, and
broadcasts STOP or TERM instead. Acks already in the ring for
the abandoned wave are consumed and ignored (sequence not
active) whenever root control next scans the ring; an ack
publish can never credit-wait, because the previous wave's ack
from that root was consumed before this wave started, so at
most one ack chunk per root is ever outstanding and abandonment
starts no new wave.

## Comb-root control handoff queues

Each comb root has a control thread consuming its dedicated
control channel from root control, and two bounded local SPSC
handoff queues, capacity 4 entries of 16 bytes (word 0
kind: **1 stall, 2 STOP, 3 TERM**, distinct; word 1 wave
sequence, zero for STOP/TERM): control thread to request forwarder, and control
thread to response forwarder. On a stall record the control
thread enqueues the response-queue entry first, then the
request-queue entry, so the response forwarder's ack state is
queued before any shard ack can be generated; on STOP or TERM
it enqueues both entries likewise. It returns the control
chunk's credit only after both enqueues (processing means
enqueue), so a slow forwarder backpressures root control's
broadcast through the control channel credit window, never
through the admit forwarder. Enqueue increments the target
forwarder's shared event-generation word (the same word its
doorbell publishes increment) and dispatches it; dequeue increments
a queue-space generation word and dispatches the control thread.
If a queue is full the control thread waits on that space
generation (single waiter) retaining the entry; in fact at
most three entries can be queued (one stall entry, since the
next wave starts only after this root acked, which requires
both forwarders to have dequeued; plus at most one TERM and
one STOP entry -- TERM may be broadcast after done aggregation
and a later verified stop still broadcasts STOP, while if both
flags are set before either broadcast root control broadcasts
STOP only), so capacity 4 is never reached and the wait is
specified only for completeness. STOP/TERM broadcast itself
uses the same retained-cursor credit-wait mechanism as a wave
broadcast; once STOP broadcast starts, pending waves and TERM
are ignored.

Forwarder loop order is fixed and is what makes a trigger
arriving while the forwarder is credit-waiting mid-chunk safe.
A forwarder that is credit-waiting retains its head record and
inbound cursor (routing.md); the handoff entry waits in the
queue, the event-generation increment is not lost (the word
changed, and the forwarder rechecks the queue before any
further wait), and multiple entries cannot coalesce or
overwrite because the queue is FIFO with the capacity argument
above. On credit dispatch the forwarder first appends the retained
head record exactly once and finishes the current inbound
chunk; only at that chunk boundary does it dequeue a handoff
entry, before consuming the next inbound chunk and before
waiting on its doorbell generation. A stall flush therefore
never overtakes a retained head record, and the head record is
never appended twice. The same order applies to the response
forwarder with return-bucket credit waits.

## Wave phases at a root

**Request forwarder.** On dequeuing a stall entry it first
drains its inbound request doorbell ring up to a snapshot of
the ring tail taken at dequeue: every generator that demanded
had flushed its dirty buckets and published those chunks
(doorbell reservation at this root) before its demand was
enqueued, so all such chunks are inside the snapshot (waiting on its event generation if the head slot is
a reserved-but-not-yet-stored hole inside the snapshot; the
publisher's store increments the generation and dispatches it),
while chunks reserved after the snapshot belong to blocks
issued after the demand and are flushed by age, full,
quiescence, EOF or the next counted wave. Draining appends records to shard
buckets under the usual credit waits (retained head, stall
state held in thread state, not in the queue); EOF chunks
inside the snapshot are counted but EOF publication to shards
is deferred until after the stall sequence, so per shard
channel the stall chunk precedes the EOF chunk. It then
flushes every dirty bulk shard bucket (nonempty buckets hold
reserved credit, so flush never waits) and publishes a type-3
stall chunk (flag bit 0, wave sequence in header word 1) on
each of the S bulk shard request channels in index order,
holding a stall cursor (next shard index, wave sequence) in
thread state. A stall chunk whose channel credits are both
outstanding credit-waits the forwarder retaining the cursor;
the shard drains queued data chunks first, credit returns, and
the stall chunk publishes exactly once before the cursor
advances. Inbound generator chunks queue in the doorbell ring
meanwhile (at most 2 per generator channel, ring capacity
exceeding 3 per channel) and their producers credit-wait
retaining head records; nothing is dropped or reordered per
channel. A STOP or TERM handoff dequeued at a chunk boundary
supersedes a queued stall entry; if it arrives during a stall
sequence it is acted on at the next shard boundary after any
current credit wait resolves, abandoning the remaining stall
publishes and publishing STOP or TERM type-3 chunks to all S
shards instead.

**Shard.** The bulk shard consumer processes its request ring
in reservation order, so all data chunks published before the
stall chunk on its channel are consumed before it. On the
stall chunk it flushes its bulk response bucket, then
publishes a type-3 stall-ack chunk (flag bit 1, wave sequence
echoed) on its bulk response channel, credit-waiting retaining
the ack state if both credits are outstanding; the root
response forwarder keeps consuming queued data chunks (below),
so credit returns and the ack publishes exactly once. EOF
after the stall chunk is processed after the ack, per channel
order.

**Response forwarder.** On dequeuing the stall entry (loop
top, before consuming the next inbound chunk, hence before
any ack chunk for this wave can be consumed, since the entry
was enqueued before the request entry that generates acks) it
sets ack state (wave sequence, count 0, target S) and then
**keeps consuming inbound response chunks while ack-counting**:
ack-wait is a state, never a registered wait. Data chunks are appended to
generator-return buckets (credit waits retain the head record;
shard acks queue in the doorbell ring meanwhile, at most 2
chunks per shard channel against ring capacity exceeding 3 per
channel), and credit for every consumed chunk, data or ack, is
returned after processing and before doorbell slot reset, as
routing.md specifies, so shards are never blocked by the ack
count. Per shard channel, data chunks precede the ack, and
ring reservation order preserves that, so when an ack is
counted all pre-stall responses from that shard are already in
return buckets. An ack whose sequence is not the active wave
is counted as stale and ignored; by serialisation it can only
be a leftover from an abandoned wave, never a future wave, and
each shard publishes exactly one ack per stall chunk, so the
count reaches S exactly once. On reaching S the forwarder
immediately flushes every dirty generator-return bucket
(reserved credit, no wait) before consuming the next inbound
chunk, publishes one type-10 root-ack record (wave sequence
payload) on its ack channel to root control, and clears the
ack state. Records arriving after that flush belong to the
next epoch and are flushed by age, full, quiescence, EOF or
the next wave.

**Completion and abandonment.** Root control counts root acks
for the active wave; at R it increments waves_completed and
may start the next pending wave. Liveness is the accounted-
trigger argument above: a permanently waiting remainder
forces |E|+|P|+|D| = 2^20, an accounted (or demand) trigger
advances the
counter, the wave drains snapshot data at every root,
flushes shard and return buckets in phase order, responses
deliver into pre-reserved arena slots, and pipeline slots
free. Snapshot tail atomicity: the request forwarder takes
its snapshot by one acquire load of the doorbell ring tail
(the `ldadd` reservation counter); reservations below the
snapshot are inside it even if their slot stores are still
holes (waited on via the event generation, above), and
reservations at or above it belong to later blocks. A demand
record is enqueued only after the generator flushed its
dirty buckets and those chunks were doorbell-reserved at the
roots, so they lie below any later wave snapshot. If a root's
bulk request forwarder has already exited on EOF, every
generator has sent that root EOF, so no generator needs that
root's wave; its missing root ack blocks only later waves,
which are likewise unnecessary, and the TERM flag (done
aggregation implies comb bulk drained) abandons the wave at
root control's priority check. STOP abandons likewise at any
stage. No thread waits for an ack that a stopped or terminated
fabric will not send, because flags are checked before ack
consumption on every dispatch and at every broadcast root boundary.

## Second demand under backpressure

The admit outbox (64 records, sole producer home insert, sole
consumer the admit priority-up producer thread) has per-kind
occupancy limits, not a shared reserved pool: admit records
enqueue only below 61, demand records only below 62, stop and
done records below 64. Admit plus demand occupancy is therefore
at most 62, so the once-per-home stop and done records always
fit in the remaining slots, and a first demand undrained in the
outbox makes a second demand **blocked**, not lost and not
overwriting: the per-generator demand state machine is
`none -> pending-unenqueued -> enqueued-for-block-b -> none`,
held in one 32-byte demand slot per generator -- byte 0
state (0 none, 1 pending-unenqueued, 2 enqueued), byte 1
flags (bit 0 final, bit 1 counted, bits 2..7 zero), bytes
2..7 zero, word 1 blocks-issued count b low 64 bits, word 2
demand-enqueued generation word (the generation lives **in
the slot**, incremented by insert on enqueue, modulo 2^64),
word 3 b high bits, so b is a **128-bit field**: per-generator
blocks at the cap are cap leaves / (2^20 generators x 2^20
leaves per block) = 2^78.721, exceeding 64 bits, and b < 2^79
fits the 128-bit slot field and the 94-bit payload field
untruncated -- plus an issue-local
last-demanded register (full width, never truncated,
initialised to 0, above) and the generator's own source
identity, neither of which is stored in the slot. Packed
exactly so in experiment.py.
Transitions and ownership are exact. At a window-full demand
point with b blocks issued (b >= 16 at first window-full),
issue thread only:
(i) if b equals last-demanded, **deduped**: no write, wait
window-full. (iia) if b - last-demanded < 16, **rate-limited**:
no write, wait window-full (liveness argument above: the
last counted demand is in D, or its wave frees all 16 slots
and exactly 16-k further blocks issue, k = b -
last-demanded, before the next counted demand point).
(ii) if state is `pending-unenqueued` for an
earlier b, **skipped-pending**: no write of state,
blocks or last-demanded, and issue waits window-full without
setting a new demand -- the existing pending demand is the
stall evidence (below). This is the third demand point: the
window can free while a demand is still pending-unenqueued,
issue can issue further blocks and reach window-full again
before insert enqueues that demand, and this transition,
not an overwrite or a wait, is what happens then.
(iii) if state is `enqueued`, issue first resets it to
`none` (below) and then sets a new pending demand for b.
(iv) if state is `none`, issue sets pending for b, by
**separate word/byte stores in this order**: word 1 = b low,
word 3 = b high, byte 1 = flags, last-demanded = b, and only
then release-stores byte 0 state `pending-unenqueued`; then
increments insert's event generation and dispatches insert (so a
demand set just after an insert scan is retried immediately,
not only on the next dequeue; insert acquire-loading state
therefore sees every field). No whole-slot repack ever
occurs: issue stores words 1/3 and bytes 0-1, insert stores
byte 0 and word 2 only, so neither can store back a stale
generation or b over the other's update (experiment.py tests
the interleaving and a large b above 2^78).
`pending -> enqueued`: home insert only, with **publication
ordering specified**: insert acquire-loads state
before reading blocks/flags, writes the type-8 record into
the outbox slot, then **release-stores the outbox tail**
(publishing the slot to the sole producer thread, which
acquire-loads tail before reading any slot), and only then
release-stores demand state byte `enqueued`, `ldadd`s the
demand-enqueued generation word (word 2 only) and dispatches
issue. State `enqueued`
therefore implies the record is already visible in the
outbox queue, never merely written to an unpublished slot;
issue observing `enqueued` (acquire) and resetting or sending
comb EOF cannot overtake the demand record's publication.
The reverse order (state store before tail publication)
is excluded; experiment.py models the
interleaving with split slot-write / tail-publish /
state-store phases and asserts dequeue before tail
publication fails and state is still `pending` after the
slot write. The same order applies to every outbox record:
slot stores, tail release store, then any state/generation
publication. Outbox ring ordering: head and tail are
unsigned 64-bit counters modulo 2^64 (never reset; wrap is
certain for the demand-carrying admit outbox at about 2^74
demand records per generator, occupancy (tail-head) mod 2^64
in [0,64] and slot index the low 6 bits, routing.md Local
queue counters) over 64 packed slots; the producer
acquire-loads tail, reads slot head mod 64, and only then
advances head (release store) and dispatches insert; a slot is
reused for tail mod 64 only after its previous occupant was
dequeued and head advanced past it, which the per-kind
occupancy limits (< 64) guarantee can never overwrite an
undrained record. experiment.py models the packed ring,
head-advance and slot-reuse assertion.
**`enqueued -> none` reset: issue thread only**, and only
at one of two points -- immediately before setting its next
demand (case (iii), after issuing a later block and finding
the window full or quota exhausted), or before sending comb
EOF after a final demand. Issue acquire-loads state, sees
`enqueued`, release-stores state byte `none` first, then
zeroes words 1 and 3 and the flags byte by separate stores
(the generation word and last-demanded register are not
reset), and only then may write a new pending demand. Insert never
writes state in `enqueued` or `none`, and issue never writes
in `pending` (case (ii) writes nothing), so no transition
has two writers and the reset cannot race an enqueue:
enqueue already happened before `enqueued` was visible.
Skipped-pending liveness: a pending demand has not yet been
enqueued, hence not yet counted at the root; it will enqueue
on an outbox dequeue (retry scan below) and then count
toward the pinned 2^20 threshold and enter D. Moreover issue flushed
its dirty comb buckets before this demand point, and those
chunks were doorbell-reserved at the roots before the
pending demand record is enqueued, so the wave that demand
helps trigger snapshot-drains them exactly as if a fresh
demand had been set; no stall evidence is lost by skipping.
Issue does not wait for enqueue/reset at a window-full point
(that wait is only the final-demand procedure below, where
EOF ordering requires it). Every counted demand is charged
to a distinct blocks-issued count b at least 16 greater
than the previous counted demand's b from that generator
(last-demanded survives reset, skip and rate-limiting;
initial last-demanded = 0 charges the first demand to
b >= 16), so counted demands are at most total blocks/16 +
2^20; a second full cycle, the
rate-limited wait, and the window-frees/issue/window-full-
again/still-blocked third-point cycle are tested in
experiment.py. The demand record payload field is
**96 bits**: blocks-issued count b in the low **94 bits**
(per-generator blocks under 2^79, so no truncation), bit 94
= counted toward the demand threshold, bit 95 = final
(exhaustion notice); the root counts records and distinct
sources, never payload b values, and dedup uses only the
issue-local register.
**Final demand loop and wait order (implemented as a
loop over the real insert mechanism).** At quota exhaustion the
issue thread always sends exactly one final type-8 record
(bit 95 set), so the root learns exhaustion even when the
final b = Q was already demanded: if that record is the
first demand for b = Q it is also counted (bit 94 set,
charged to b = Q; this includes the no-prior-demand
state=`none` quota branch); if b = Q was already demanded
it is a notice only (bit 94 clear, not counted toward the
threshold, still enters E once). The loop is:
(1) if state is `pending-unenqueued`, wait for enqueue
(below); (2) if state is `enqueued`, reset to `none`;
(3) set the final pending demand (rate limit exempt);
(4) wait for enqueue; (5) reset to `none`; (6) publish comb
EOF through its channel. EOF therefore never precedes final-record publication
(M2 ordering). The wait loop order is fixed: **(1)
acquire-load the demand-enqueued generation g; (2)
acquire-load state; if `enqueued`, proceed; (3) otherwise
register waiter with snapshot g; (4) on any resume, loop to
(1)** -- generation load before state check at this and
every wait site (routing.md site table). Insert's
slot-write, tail-release, state-release, generation-`ldadd`,
dispatch order makes lost dispatch impossible: if insert runs
between (1) and (2), state is seen `enqueued`; between (2)
and (3), the generation differs from g and registration resumes
immediately; after (3), the dispatch delivers. Spurious dispatches
recheck state and re-register with a fresh generation.
experiment.py executes this loop mechanism-driven (real
insert scan grant/reply/demand-retry/bulk, outbox producer,
admit channel, root trigger counter; no scripted step list)
for the pending-earlier branch with outbox-full blocked
retry during the final wait, the enqueued-final duplicate-
notice branch, the state=`none` no-prior-demand branch,
and the immediate-return interleaving (insert enqueues
between generation load/state check and registration, register recheck resumes
immediately, loop rechecks), asserting the final record
reaches the root counter and EOF is published through its
channel only after final enqueue. A window-full issue
thread waits on window-space instead; the demand-enqueued
dispatch is harmless and the reset happens at its next demand
point above.

**Generation wraparound.** The demand-enqueued generation
is modulo 2^64 and is never reset, but aliasing is
impossible by the episode bound: insert increments it only
on the pending->enqueued transition of this generator's
single demand slot, and no new pending demand can be set
until issue itself resets/sets after observing `enqueued`,
so at most one increment occurs between issue's generation
load and registration in any wait episode; g+1 mod 2^64 != g, so
an enqueue in that window (including across the 2^64 wrap,
tested in experiment.py) always makes the register generation compare
return immediately. The same at-most-one-increment argument
covers every final-demand wait iteration, each with a fresh
load.

Retry triggers and scan order are fixed. The outbox producer
increments home insert's event-generation word and dispatches insert
after **every dequeue**, and grant/reply publishes increment
the same word. Insert's dispatch scan order is: (1) grant ring,
(2) reply ring, processing every available grant/reply record;
(3) blocked-demand retry, a non-blocking try-enqueue under the
per-kind limit; (4) admit/part-queued candidates (grant
processing at step (1) likewise only try-enqueues part records
or marks the candidate part-queued, never waits); (5) bulk
records, with the home priority check (event-generation load,
compare, branch) before every bulk record returning to step
(1) whenever the generation changed. If the demand retry still
finds occupancy at the limit, insert does not spin or wait on
the outbox: it proceeds to grant/reply/bulk work or waits on
its event generation with the loaded snapshot,
and the next dequeue or grant/reply publish re-triggers the
scan. A demand slot cannot free without a dequeue generation
increment, so no retry opportunity is missed.

No deadlock cycle exists. Blocked demand waits only for an
admit-outbox dequeue; the outbox producer drains into the
admit fabric, whose sink is the admission consumer; if the
admission FIFO is full, space frees when the admission thread
grants, and grant delivery sinks at home insert, which
processes grants at scan step (1) before demand retry and
before bulk, never waiting while holding an unprocessed grant
or reply. Reply delivery likewise sinks at insert step (2) and
frees pending slots; part records use the separate part outbox,
so blocked demand cannot block parts, grants or replies, and
bulk consumption pausing on a full pending table does not pause
steps (1)-(3). Each retry scan is O(1) beyond the grant/reply
records processed, triggered only by a dequeue or a grant/reply
publish, both already charged in the priority/regeneration
accounting; the demand record itself routes at worst-case
priority cost at most once per 16 blocks issued (final
notice once per generator), as before.

## Accounting

Publish chunks per wave are at most: root-control stall
records R, root return-bucket flush R x 2^20, root shard-bucket
flush R x S, root-to-shard stall chunks R x S, shard response
flush R x S, shard acks R x S, root acks R, at 320 per chunk.
One wave per 2^20 blocks would cost 6.25/digit; with the
16-block demand rate limit and accounted (tail/parked)
trigger the stall component recomputes to at most
**1.60/digit** (recomputed 1.563 = 0.391 demand + 0.781
tail + 0.391 parked, full R x 2^20 return flush per
accounted wave; wave-bound derivation above), including
local handoff queue operations
(at most 192 instructions per root per wave for two enqueues,
two dequeues, generation increments and dispatches),
trigger-counter/seqlock updates with bounded reader register,
the gated-`ldadd` computation, `waves_completed_low` stores
(once per trigger/wave), root E-bitmap/D-epoch-tag test/set (epoch initialised to 1,
array zeroed at initialisation, clear writes 0, wrap zeroes
and resets to 1) with running counts
per demand record, demand-point state checks (once per window-full
episode) and dirty-list scan examinations for stall
flush-all (6 per dirty bucket, comb-routing.md step 5). With the
valid-root counts and the head-only quiescence scan charged
there, the comb publish bound recomputes to about
**21.66/digit**; the declared bound **25.20/digit** is
retained conservatively inside the 28/digit
allowance; age-regime publish is 5.31/digit. Worst-case
per-digit routing is 1412, since stall, control and
ack chunks are inside the per-link publish budget charged to a
single digit there. Memory added: two 4-entry handoff queues
and O(1) stall state per comb root, O(1) trigger/flag state
plus the E bitmap (128 KiB) and D epoch-tag array (8 MiB)
at root control,
ack channel buffers R x 2 x 832 bytes at roots and root
control, all inside the queue bound of routing.md.
Initialisation of this state is O(1) words per root, shard,
aggregator and leaf plus explicit E-bitmap zeroing
(128 KiB) and D tag-array zeroing (8 MiB) at 2.125
instructions per 64-byte store = 282,880 instructions, and
epoch-wrap D zeroing 278,528 instructions per wrap (at
most 2^12.32 wraps, under 2^30.4 total), both inside the
stall/init slack above and itemised in ledger.md; no queue, pending slot, outbox or FIFO record
array is zeroed (head/tail/counter state defines the valid
entries, records are written before they are read).

experiment.py (routing_check.py, routing_check_b.py and
score_check.py embedded compressed, SHA-256 asserted (128-bit truncated),
standalone in isolation) transliterates
these scenarios with the real Channel publish/credit/
doorbell mechanism: invalid table values excluded; demand
records flow end to end (demand slot -> outbox -> producer
-> admit channel -> root trigger counter, no hand-constructed
records into the counter) for triggers counted **during**
wave 1 (acks outstanding) at the pinned 2^20 threshold
(scaled to 3), wave 2 only after all root acks; tail trigger
in half-exhausted and adversarial schedules (scaled G=4:
early demand wave does not spend exhaustion credits,
repeated tail cycles, duplicated exhaustion notice rejected,
withheld final notice causes no tail until delivered);
parked trigger in the composed scaled scenario (G=8,
16-block pipeline, dirty root-to-shard buckets below
full/quiescence/age thresholds: G-1 type-13 parked, laggard
window-full, accounted sum fires on the last type-13 and
again on each later demand with P retained, stall drain
assembles the pipeline, laggard reaches quota, wave
completes and P clears only at the both-complete join;
repeated for a second wave and for two laggards, counters
P/D/E/cycle mirrored exactly, duplicate type-13 and
parked-source demand idempotent for D); the
ack-before-type-13 interleaving (outbox occupancy 62, ack
enqueued first under below-63, type-13 pending under
below-62, root ack total W with |P| = G-1 holding
ack-complete with no P clear/wave advance/release/abort,
type-13 then counted current-wave, join, P cleared and
release only then; symmetric order, duplicate drop and
post-transition stale abort mirrored, markers ungated on
type-13 counting);
seqlock reader monitor/event/neighbour micro-steps (residue
= exactly one extra idle `WFE`, neighbour neither, `CLREX`
all paths disarmed), 128-bit odd/torn reads across the
counter 2^64 boundary and the version-low 2^64 wrap,
`STLXP` failure retry re-executing `LDAXP` with `ver_reg + 1`
stores, reader spin bounded at 4 then waiter registration
dispatched by writer claim; gated trigger `ldadd`s integrated in the root trigger
counter with modelled `dmb ish` fence operations and
acquire-load of `waves_issued_low` (generation word,
`waves_completed_low` stored before generation load in the
root-control check/register episode: register, gated ldadd dispatch,
runnable recheck; pending above cap suppresses the ldadd
and the connected root-control recheck is runnable); STOP
and TERM abandonment at root and shard boundaries; stall
trigger queued while the request forwarder is credit-waiting
mid-chunk, snapshot drain, then flush; response forwarder
consuming data and returning credit while ack-counting;
second demand blocked under per-kind limits with grant/reply
first and retry on dequeue; deduped and rate-limited demand
parks with no slot write (b = blocks issued, initial
last-demanded 0); third demand point while pending-unenqueued
(skipped-pending, original demand enqueues once, next cycle
resets and sets); demand publication ordering interleaving
(fields, slot write, tail publish, state store; packed outbox
ring head-advance/slot-reuse); 96-bit demand payload field
(94-bit blocks-issued count, 128-bit slot field tested above
2^78, counted/final flag bits); demand generation 2^64 wrap
register generation compare; word-granular descriptor/demand interleavings; demand-slot enqueued->none reset and a second
full demand cycle; final-demand loop quota branches
mechanism-driven through the real insert scan (pending-earlier
with outbox-full blocked retry during the final wait,
duplicate-final notice, state=`none` no-prior-demand,
immediate-return interleaving) with the final record reaching
the root counter and EOF published through its channel only
after final enqueue; stale-ack rejection after abandonment.
Publish costs are charged at Channel publish/consume
execution sites (receiver wait check executed and allowance
charged in consume; quiescence and stall/window flush-all
scan examinations charged 6 each at the examination sites)
and asserted per chunk against the parsed itemisation
(311 itemised / 320 budget; sibling routing.md/table-routing.md
tables parsed and cross-checked when present, embedded
itemisation is the single source of truth isolated); touch
costs are charged at execution sites with amounts stated or
record-size-derived there and checked against the parsed
component tables (128/145 bases), not by executing every
production record. Packed descriptor/pending/handoff/outbox/
demand/assembly entries are bytes with extraction exercised.
No AArch64 execution is claimed.

## Wave-end and parked stall triggers

Generation waves (wave-backpressure.md) add one wave-end
stall trigger per non-final wave: root admit forwarder
counts distinct type-13 wave-end records in the P bitmap
(duplicate bits idempotent, wrong wave fail-stop -- a
type-13 delayed behind an ack total of W is current-wave,
not wrong-wave, because ack completion alone never advances
the root wave), and at |P| = 2^20 increments a separate
wave-end trigger counter in the root-control handoff with
one event-generation `ldadd`, then join-checks against
ack-complete; P is retained until the both-complete
wave-complete transition clears it before release (above),
whichever of ack-total-W and |P| = G completes second. Root control priority: STOP, TERM,
wave-complete release, then stall waves (counted-demand,
accounted and wave-end triggers serialised one active wave
as above, all counted in the same trigger counter except
the separate wave-end counter; a wave-end wave is never
discharged by an earlier demand or parked wave, since its
snapshot must include chunks flushed before every type-13,
and a parked wave is never discharged by an earlier wave
either -- triggers are counted, not coalesced). Type-13
enters P only, never D/E; it does not reset the demand slot,
rate limit or cycle count, and parked waves are charged in
the 1.60/digit stall publish bound above (at most 2^44 + 1
per wave), while the one wave-end wave per generation wave
is charged in the wave ledger (at most 2^81
instructions/wave all-in). At most one issue-complete and
one wave-complete event can occur while root control is
between generation load and park (next wave needs release),
so the event-generation no-wrap argument gains at most +2.
