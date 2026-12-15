# Collision table and routing (step 6 of proof.md)

Part of the proof of the v29-cheon package: step 6 in full.
The channel, credit, doorbell and dirty-list mechanism is
routing.md's, comb fabric comb-routing.md's, stall waves and
demand backpressure stall-demand.md's, ledger totals
ledger.md's.

6. **Canonical key, sharded collision table and routing.** The key
is min{xR,beta xR,beta^2 xR} over canonical representatives (step
4 invariant; beta x via local chunk tables and the flag-safe
beta^2 x sequence, ledger.md). Key equality holds iff the leaf
scalars differ by an automorphism scalar g in G: negation
preserves x, phi multiplies x by beta, so orbit points have
x-coordinates {x,beta x,beta^2 x} and equal minima; conversely
equal minima give beta^i x = beta^j x' for some i,j, so
x' = beta^{j-i} x and the points differ by +/-phi^{j-i}, i.e.
scalar ratio in G. The x=0 edge is exact: beta*0=0, min=0, and the
only other point with x=0 is the negation, ratio -1 in G. Since
-1,lambda in H, orbits stay inside H; every orbit has exactly 6
elements (g e = e with e != 0 forces g = 1), so the number of
classes is exactly N_H = m/6, log2(N_H) = 232.272127,
sqrt(N_H) = 2^116.136063.
Table: 2^121 slots x 32 bytes = 2^126 bytes, sharded over 2^63
home leaves: shard = top 63 bits of the 121-bit table index (key
bits 0..120), local slot index = low 58 bits; each home node
holds 2^58 slots = 2^63 bytes, half of its 64-bit local address
space (58-bit slot index + 5-bit byte offset = 63-bit byte
address). Load factor at the cap is 0.206; at the typical stopping
point below 0.12. Fingerprint: the next 95 key bits (bits
121..215). Slot layout (32 bytes, widths summing exactly to 256
bits): word 0 holds a 1-bit occupancy sentinel in its top bit plus
fingerprint bits 0..62 (63 bits); bytes 8..11 hold fingerprint
bits 63..94 (exactly 32 bits); bytes 12..31 are the 20-byte
(160-bit) leaf-ID field (step 7). Total 1 + 95 + 160 = 256 bits.
The sentinel rides in word 0 so it is present in the first 16-byte
load together with the full fingerprint. Empty-slot rule: a slot
is empty iff word 0 is exactly zero, unambiguous because every
occupied slot has sentinel 1. Check order per probe is match
first, then empty; the two are disjoint. A fingerprint match
against a same-side leaf continues probing without regeneration
(side bit readable in the stored ID); against an opposite-side
leaf it triggers regeneration (step 7). Genuine reply is a
pair carrying both leaf IDs to home/root/stage 2 (step 7,
ledger.md handoff), only on full canonical key equality; on
non-genuine reply bit 0 --
false fingerprint match (216-bit prefixes differ) or alias
(prefixes equal, full keys distinct, i.e. distinct classes
sharing the truncated prefix) -- probing continues from the
probe-resume position in the pending slot, the slot after the
matched slot, and the candidate is inserted normally. A
prefix match by itself never stops or aborts the search.
Suppression is structural: the candidate's probe sequence
advances through distinct slots (4096 cap, no 2^58 wrap
revisit), pauses at the matched slot and resumes after it,
the stored slot is untouched for other candidates, and each
leaf is inserted once, so each ordered (candidate, stored
slot) pair triggers at most one regeneration and no alias
pair can re-trigger unboundedly; no per-alias state is kept
beyond the pending slot's probe-resume position. Alias
accounting (expected 2^16.272 encountered in an opened run,
2^19.442 pairs at the cap, zero success loss) is in
proof-success.md and ledger.md. Probe sequence,
priced generously at **16 instructions/probe**, expected and worst
case alike: address composition and wrap mask 2, 16-byte load of
words 0-1 (ldp) 1, expected-word compare 1, match branch 1,
sentinel check and branch 2, advance and pointer recomposition 2,
probe-cap counter decrement and compare 2, loop branch 1,
fingerprint/ID word handling on the non-match path 2, slack 2:
total 16/probe. Insert is 4 instructions: two 16-byte stores of
the 32-byte record, 1 address/offset composition, 1
slot-state/acknowledgement mark; forming the 32-byte slot record
at the home node is charged separately in overhead (ledger item
(e)). Probe cap 4096 (Worst case). Expected probing charged
21.4/leaf: linear-probing insertion at load alpha costs
0.5(1+1/(1-alpha)^2) probes on average; integrating over the
stopping-time distribution gives 1.043 expected probes
(experiment.py recomputes the integral), at 16/probe plus 4 insert
= 20.68, under the 21.4 charged.
Table zeroed in-run by each home node over its own 2^63 bytes:
2^120 64-byte stores in total at 2.125 instructions per store
(ST64B 1, address advancement 1 because ST64B has no post-index or
offset form, loop control 0.125 amortised with 16x unrolling: at
most 2 loop instructions per 16-store iteration), i.e.
2.125 x 2^120 = 2^121.087 instructions, charged in preprocessing.
Routing is a three-level aggregator tree with the channel
mechanism above, charged **164 instructions/leaf expected, 1109
worst case**. Leaf nodes (2^63) are co-located home shard plus,
for exactly 2^20 of them, an assigned generator; each generator leaf
has a bulk up channel to its level-1 aggregator; each leaf has
admit and part up channels (owned by its outbox producer
threads); grant and reply up channels exist **only** at
generator leaves, their originators (admission resp. service
thread) -- a non-generator leaf has no grant/reply up
channel, buffer or sender descriptor, and the topology
counts in ledger.md use exactly this, with aggregator up/down
legs uniform at every aggregator; each leaf has bulk, admit,
part, grant, reply and control down channels from its
level-1 aggregator (grant/reply sink at home insert). Level-1
aggregators (2^32) each cover a subtree of 2^31 leaves; two
level-2 aggregators each cover 2^62 leaves; one root covers all.
Aggregators are extra nodes; their work is in the per-touch
charges and their memory in the peak bound. The 63-bit destination
(top 63 table-index bits) is written 1+31+31: top bit selects the
level-2 half, then two 31-bit chunks select the level-1 subtree
and the leaf within it. No node forms an address beyond 64 bits.
The routed record is a fixed 48 bytes: word 0 = table index bits
0..63; word 1 = table index bits 64..120 (bits 0..56) ||
fingerprint bits 0..6 (bits 57..63); word 2 = fingerprint bits
7..70; word 3 = fingerprint bits 71..94 (bits 0..23) || leaf ID
bits 0..39 (bits 24..63); word 4 = leaf ID bits 40..103; word 5 =
leaf ID bits 104..118 (bits 0..14), rest zero -- there is
no virtual-channel or chunk-local-tag field (class is the
channel/ring the record arrives on, position is the chunk
cursor; neither needs record bits). Meaningful
bits 121 + 95 + 119 = **335** in 384, and experiment.py
packs word 5 with bits 15..63 zero. Destination chunks extract as:
top bit = index bit 120 (word 1 bit 56); next 31 bits = index bits
89..119 (word 1 bits 25..55, shift/mask); low 31 bits = index bits
58..88 (word 0 bits 58..63 and word 1 bits 0..24, shift/or/mask);
local slot index = index bits 0..57 (word 0 masked). Header never
stripped, payload never modified, delivery exact. Path is always
leaf -> L1 up -> L2 up -> root -> L2 down -> L1 down -> home leaf:
6 traversals, 5 intermediate touches, expected and worst case
alike. (Earlier versions turned same-half destinations at level
2; v7 always routes through the root so that up and down
forwarders are separate threads with no turn channel and no shared
bucket, at a cost of about 23 instructions/leaf against the
same-half path, inside the margin and with the gate cost removed.)
Records are batched into per-channel bucket buffers flushed as
1024-record chunks under the 2-chunk credit window with sender
retention and exactly-once insertion at the home leaf, which
processes its shard sequentially with the single insert thread.
Expected chunk size is full 1024 except priority and drain, so
expected publish cost is about 6 x 160/1024 = 0.94/leaf; the
ledger allows **8**. Queue storage, hard-bounded (bulk, four priority
subfabrics each direction, control; headers included), with
**leaf-local totals recounted component by component per leaf
kind** (experiment.py asserts every component and the sums,
not a net figure). Common to every leaf: outboxes
2 x 64 x 48 = 6,144 B; inbound rings capacity 4 per class
6 x 4 x 24 = 576 B; pending slots 1024 x 64 = 65,536 B;
ring head/tail words 6 x 16 = 96 B (64-bit modulo counters,
routing.md); wake-generation words for insert, admission
consumer, part consumer and control threads 4 x 8 = 32 B;
outbox head/tail/generation 2 x 24 = 48 B (64-bit modulo
head/tail, routing.md); stop word, seen generation, pending
allocation counter, pending free-list head, flags word
5 x 8 = 40 B.
**Non-generator leaf:** outbound double buffers for its two
sender channels only (admit, part: 2 x 2 x (64+16x48)
= 3,328 B; no bulk/grant/reply outbound buffer exists at
this leaf), descriptors 2 sender x 64 + 6 receiver x 32
= 320 B, retained records for its 2 outbox producer threads
2 x 80 = 160 B, no demand slot, no admission/assembly/service
FIFOs, no start-generation words: wave state 48 B (128-bit received count, ack state/wave,
padding): **total 76,328 B = 2^16.220**, plus its table shard. (v16 charged this leaf
bulk/grant/reply buffers and sender descriptors it does not
have; corrected here, a safe overcount removed.)
**Generator leaf:** outbound double buffers bulk
2 x (64+48 KiB) = 98,432 B plus admit/part/grant/reply
4 x 2 x 832 = 6,656 B; descriptors 5 sender x 64 + 6
receiver x 32 = 512 B; retained records bulk/admit/part/
grant/reply producers 5 x 80 = 400 B plus comb bulk/
regeneration request producers 2 x 56 = 112 B; demand slot
32 B; admission FIFO 1024 x 48 = 49,152 B, assembly slots
1024 x 192 = 196,608 B, service FIFO 1024 x 192 = 196,608 B,
slot-return ring 1024 x 4 = 4,096 B (slot-handoff.md);
FIFO state 88 B itemised (admission head/tail/space-gen/
nonempty-gen 32 B, service head/tail/nonempty-gen 24 B,
assembly free-list head/count 16 B, slot-return ring
head/tail 16 B; counts derived from
modulo head/tail, no separate count words); window-space
generation 8 B, 16 pipeline arrival counts 128 B,
last-demanded spill slot 8 B, **four extra start-generation
words 4 x 8 = 32 B** (issue, assembly, admission, service;
the part consumer's start word is its common wake-generation
word above, not a second word -- proof.md step 2; five start
park addresses in all), regeneration mailbox digit slots
3 x 128 = 384 B plus mailbox arrival word 8 B plus mailbox
expectation word 8 B (generator/side/offset/valid, stored
before issue) plus comb bulk/regeneration response-consumer
wake generations 16 B,
comb dirty-list head/tail words 2 x 8 = 16 B (issue thread,
routing.md dirty list; zeroed at initialisation), wave state
128 B (wave/quota/issued/assembled/released/generation/
type-13 slot, wave-backpressure.md):
**total 625,904 B = 2^19.256** of leaf-local
collision/regeneration state. Further generator-local state,
stated separately and not in that total: comb request/
response buffers and pipeline arena at most 8 GiB = 2^33 B
(comb-routing.md), beta chunk tables 2^57 B and Q table
512 KiB (ledger.md), step sets 64 MiB, width-8 comb tables
for P0/A_d 2 x 256 x 192 = 98,304 B (ledger.md), batch arrays
under 2^30 B per generator (16 pipeline blocks); peak memory
is unaffected (table-dominated, ledger.md).
An L1 aggregator holds bulk down buffers (2^31 channels x
2 x (64+48 KiB), 2^47.587 B), priority/control down buffers
(5 x 2^31 x 2 x 832 B, 2^44.022 B), priority-up rings (admit/part capacity 2^33 each;
grant/reply capacity 2^22 at the generator-subtree L1, 4
elsewhere, exact originator topology), bulk-up ring
(capacity 2^22 at the generator-subtree L1, 4 elsewhere),
descriptors (about 2^40.585 B): total at most 2^47.717 B
(generator-subtree L1 is the maximum), under 2^48.8 B local; L2 is
the same shape, under 2^48.8 B; root holds comb-root
control buffers under 2^27.7 B, otherwise negligible.
System-wide, recomputed in experiment.py with headers:
channel double buffers about 2^79.748 B (collision bulk
down 2^79.587 dominates; priority about 2^76.285, control
about 2^73.700, comb about 2^53.698), rings and descriptors
about 2^73.585 together, home outboxes about 2^75.585,
producer retained records charged at the packed 136 bytes
per channel (one slot per producer thread in production,
threads at most channels; broadcast payload in the accounted
chunk buffers, not the retained slot, routing.md), demand slots (32 B per
generator), root E bitmap (128 KiB) and D epoch-tag array
(8 MiB) at full size (epoch initialised to 1, array zeroed
at initialisation, clear writes 0, wrap zeroes and resets
to 1), per-leaf ring/outbox head/tail/generation and
stop/done/sequence state (216 B per leaf), non-leaf ring
head/tail words, and generator admission/assembly/service
FIFOs with their head/tail/generation state, all included
in the experiment.py recomputation,
total about **2^79.862** (incl. wave state under 2^69 B), **under 2^80 bytes** (home
pending-regeneration tables, 2^79 bytes system-wide, are in
peak memory, not this queue total). Backpressure stalls generators rather
than dropping records; waiting executes no instructions.
Per-touch accounting (aggregator CPU copy and link DMA both
charged; inbound loop control and bucket-base formation at every
touch including home; bucket selection at the generator and home
slot formation additionally itemised in overhead items (d)/(e),
not counted twice):

   | Touch | Itemisation | Instr |
   |---|---|---:|
   | Generator leaf | record word packing residual 3; append 48-byte record (3 stp); cursor + full-check + loop 3; bucket-base formation 2 | 11 |
   | Intermediate aggregator (each of 5) | load 3 ldp; store to bucket 3 stp; descriptor ldp 1; cursor advance + store-back 2; full-check 2; prefix compare + chunk extraction 3; inbound loop control 2; bucket-base formation 1 | 17 |
   | Link transfer (each of 6) | DMA, 48 bytes at 1 equiv/8 bytes | 6 |
   | Home leaf | load record 3 ldp; extract local index/fingerprint 2; stream cursor/credit 2; inbound loop control 2; bucket-base formation 1 | 10 |
   | Home priority check | load shared wake-generation word 1; compare with seen generation 1; branch 1 (before every bulk record, on change grant/reply rings scanned, in slack/regen bound, seen generation updated) | 3 |
   | Publish/doorbell/credit/park-wake allowance | 160/chunk/link over 6 links at full chunks (itemised 0.94) | 8 |
   | Dirty/EOF/stop checks | epoch/dirty head check, EOF count, stop poll amortised per chunk | 4 |
   | Slack | descriptors/credits recheck loops amortised | 7 |

Base touches sum to 11 + 5x17 + 6x6 + 10 + 3 = 145; total charged
145 + 8 + 4 + 7 = **164 instructions/leaf expected**. Worst case:
145 + 4 + full publish budget 160 on each of 6 links charged to
one leaf = **1109/leaf**. The expected-regime slack line (7,
descriptor/credit recheck loops amortised) is explicitly
dropped from the worst derivation: recheck loops, park/wake
on every chunk and control polling are inside the publish
budget itemised 141 charged at the full 160 on every link,
so adding slack again would double-count; the dirty/EOF/stop
line (4) is retained. Fanout 2^31 is a logical adjacency in
the analytic machine, disclosed as such, with memory accounted
above; fanout 2^24 (two extra aggregator touches and traversals
on the up and down legs, +48/leaf) is priced in Sensitivity.
Generator co-location check: an active generator node holds its
collision shard (2^63 bytes) plus beta chunk tables (2^57 bytes,
ledger.md), step sets (64 MiB), batch arrays, comb pipeline arena
(at most 8 GiB) and comb/collision buffers (under 2^40 bytes),
total under 2^63.1 bytes, inside a 64-bit local space with each
table separately based and 64-byte aligned. Early stop overshoot is
bounded by wave credit (at most one wave, W = 2^88 leaves,
wave-backpressure.md); generated leaves are inside the
preassigned per-generator cap quotas of step 4.

