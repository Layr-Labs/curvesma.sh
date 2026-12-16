# Comb fetch fabric (step 5 of proof.md)

Part of the proof of the v44-cheon package, split from
routing.md only to keep every package file under 60 KB.
Channel/credit/doorbell mechanism, deadlock freedom and
priority layout are in routing.md; stall waves/demand in
stall-demand.md; collision table/routing in
table-routing.md; ledger totals in ledger.md.

5. **Comb fetch fabric.** Fabric: **R = 49,152 valid root aggregators** partitioned by table (3 bits, values 0..5 only;
6-7 invalid, no root/shard/channel/EOF/ack/STOP/TERM exists for them, stall-demand.md) and digit bits 72..84 (13 bits).
Each active generator (at most 2^20) has one bulk and one regeneration channel to every valid root; each root has one
bulk and one regeneration channel to each of the S = 2^16 shards in its partition and to each of the 2^20 generators for
return traffic. Path per fetch: generator -> root -> shard (request), shard -> root -> generator (response): 2 link
traversals and 1 intermediate aggregator touch per direction. Logical adjacency is disclosed: a root has 2^16 shard links
and 2^20 generator return channels per class, a generator has 49,152 root links per class; memory is accounted below and a deeper fabric is priced in
Sensitivity. Request record, fixed 24 bytes: word 0 = digit bits 0..63; word 1 = digit bits 64..84 (bits 0..20) || table (bits
21..23) || generator id (bits 24..43) || pipeline slot (bits 44..48) || digit index (bits 49..50) || side (bit 51) ||
regeneration flag (bit 52), bits 53..63 zero; word 2 = leaf offset (bits 0..19), rest zero. The header is never stripped and payload bits are never modified in transit: the root is selected by table
|| digit bits 72..84 (shift/mask from word 1, 3 instructions in
the root touch), the shard within the root partition by digit bits 56..71 (shift/or/mask across words 0-1), and the shard extracts
the local entry index from the low 56 digit bits (word 0 masked, 2 instructions). Response record, fixed 104 bytes: words 0..5 =
affine x, words 6..11 = affine y, word 12 = return tag (generator id bits 0..19 || pipeline slot bits 20..24 || digit index bits
25..26 || side bit 27 || leaf offset bits 28..47 || regeneration flag bit 48; pipeline slots 0..15 bulk blocks, 16 the reserved
regeneration mailbox; tag bits 49..63 zero, validated exactly
by the mailbox consumer for slot 16 -- routing.md). The shard assembles the tag from the request header in 3 instructions (UBFX of request word-1 bits
24..51, load of request word 2, BFI of offset into tag bits 28..47; the tag store is one of the 7 append stores), charged as
tag assembly 3 in the shard-response line. Expected chunk sizes, derived with R = 49,152 valid roots: a generator issues 3M requests per block spread over R roots, 64 per root per block; age-4-blocks flush gives about
**256-record** generator->root chunks. A root receives 2^20 x 64 = 2^26 records per generator-block interval, i.e.
524288 record-epochs (epoch = records/128); its S shard buckets each receive 1024 records per interval, and the
65537-epoch age threshold is crossed after 65536*128 root records = 0.125 intervals, giving about **128-record**
root->shard chunks. A shard receives 1024 records per interval; its 9-epoch (1024-record) age threshold and the 1024-record full flush give about **1024-record** shard->root chunks. A root receives 2^26 responses per
interval; generator-return buckets accumulate 64 responses per generator per interval, and the 2097153-epoch threshold
is crossed after 2097152*128 response records = 4 intervals, giving about **256-record** root->generator chunks. Flush
delay is about 4 + 0.125 + 1 + 4 = 9.125 block intervals, inside the 16-block pipeline window. Age-regime publish cost
is 320 x (1/256 + 1/128 + 1/1024 + 1/256) = **5.31/digit**; the ledger allows **28/digit**, bounding every regime by
work-counter amortisation with **no bounded-delay scheduler assumption** and **no inbound-chunk-size assumption** (each
chunk charged to exactly one cause; age separations are in records consumed, rule (2), so small inbound chunks --
window-full 64-record generator chunks, quiescence 128-record chunks, or adversarial 1-record chunks -- cannot advance age faster):
- **full** (1024): 4 x 320/1024 = 1.25/digit.
- **quiescence** (at least 128, three forwarder links):
  3 x 320/128 = 7.50/digit; no smaller quiescence chunk exists.
- **age** (record separations, rule (2); intervals for one
  bucket are disjoint, so age flushes of a bucket are at most
  records consumed by its forwarder divided by the
  separation, with no +1 term): generator link
  320 x R/(4 x 3x2^20) = 1.25; root->shard: S buckets per
  root, separation 65536*128 records, records partition over
  roots, so flushes/digit <= S/(65536*128) = 1/128, cost
  2.50; shard->root: one bulk bucket per shard, separation
  1024 records, flushes/digit <= 1/1024, cost 0.313;
  root->generator: 2^20 buckets per root, separation
  2097152*128 records, flushes/digit <= 2^20/(2097152*128)
  = 1/256, cost 1.25. Age total 5.313/digit, invariant
  under inbound chunk size (experiment.py score_check
  recomputes it and the v10 chunk-epoch counterfactual:
  64-record inbound chunks would give 32-record age chunks
  and 10/digit on root->shard alone).
- **generator window-full flush-all**: at most R chunks per
  block issued, 320 x R/(3x2^20) = 5.00/digit.
- **stall wave** (serialised, stall-demand.md): publish
  chunks per wave at most root return flush R x 2^20, root
  shard flush R x S, root->shard stall R x S, shard response
  flush R x S, shard acks R x S, comb-root control R and root
  acks R, plus local handoff operations. One wave per 2^20
  blocks would cost 6.25/digit; demand waves (at most total
  blocks/(16 x 2^20)+1 by the 16-block demand rate limit)
  contribute 0.391/digit, tail waves (distinct demanders
  plus exhausted generators = 2^20) at most 0.781/digit and
  parked waves (distinct demanders plus wave-parked type-13
  generators in P = 2^20, P retained across triggers and
  cleared only at the ack-W-and-|P|=G root join; at most
  2^44 + 1 per generation wave by the last-waiter charging
  in stall-demand.md) at most 0.391/digit, full R x 2^20
  return flush per accounted wave: stall total at most
  **1.60/digit** (recomputed 1.563).
  Demand records route at worst-case priority cost at most
  once per 16 blocks: 2069/(48x2^20), under 0.001/digit.
- **EOF**: at most one EOF chunk per comb bulk channel, under
  2^74.5 instructions total with done/TERM, negligible per digit
  and included in the worst case; wave-end flush-all precedes type-13 (wave-backpressure.md); early stop drops buckets.
- **dirty-list scan examinations** (6 each, rule (3);
  arithmetic in ledger.md): successful quiescence
  examinations 6 x 3/128 = 0.141/digit; terminal examinations
  at most inbound chunks + credit returns + handoffs, at
  most 12 x (20.63/320) per digit by the chunk bound above,
  0.773/digit; window-full flush-all scan 6R/(3 x 2^20) =
  0.094/digit; stall flush-all scan 6 x 1.563/320 =
  0.029/digit; EOF scan negligible in the EOF term; age-tick
  terminal checks at most 0.48/digit in the priority/dirty/
  epoch line. Scan total at most **1.04/digit**; no
  all-bucket quiescence scan exists. Summing per-cause maxima (overcounting): 1.25 + 7.50 + 5.313 + 5.00 + 1.563 + 1.037 = at most **21.66 per digit**
recomputed; the declared bound **25.20 per digit** is retained conservatively, inside the 28 allowance, age regime 5.31. No idle-timeout flush
exists; adversarial delay and small inbound chunks only move chunks between bounded causes. experiment.py recomputes this bound, tests record-epoch age under
1-record inbound chunks and head-only quiescence scan (large bucket behind small head retained, age-flushed head,
then quiescence flush; cache-skipped repeat), and asserts no quiescence chunk below the scaled 128 minimum. Comb pipeline storage: a generator
retains per-leaf state (digits/eR_r, digit points, denominators/numerators, x01/y01, flags; at most 384 bytes per
leaf) for at most 16 in-flight blocks, at most 16 x 2^20 x 384 bytes = 6 GiB, plus buffers below; an arena of at most 8 GiB per
generator is stated and counted in peak memory (2^53 bytes system-wide). When the window is full the generator flushes dirty
buckets (rule 3) and stalls; idle executor in WFE executes nothing. Queue storage, hard-bounded (bulk and regeneration, both
directions, headers included in experiment.py recomputation): a generator holds outbound request double buffers (2 classes x
R roots x 2 x 24 KiB, about 2^32.17 B), response doorbell rings (2 x 2^18 entries x 24 B; ring capacity exceeds 3R), descriptors
(under 2^18 channels x 112 B) and its dirty list: under 2^33 B plus the 8 GiB arena, local. A root holds shard request buckets
(2 x S x 2 x 24 KiB), generator return buckets (2 x 2^20 x 2 x 104 KiB = 2^38.7 B), doorbell rings (request capacity 2^22,
response 2^18, per class), handoff queues and stall state (under 2^10 B) and descriptors (about 2^22.09 channels x 112 B);
control and root-ack bucket buffers are at root control (R channels each x 2 x 832 B, under 2^27.7 B together): root
total under 2^38.8 B local. A shard holds return buckets (2 classes x 2 x 104 KiB), rings and descriptors under 2^20 B,
plus its comb table (2^63 B) and construction buffers. System-wide comb queue memory is under 2^56 B (roots about
2^54.3, generators 2^53, arenas 2^53 separately), inside the peak bound. Per-digit accounting (aggregator CPU copy and link DMA at 1
equivalent per 8 bytes both charged; inbound loop control 2/record and bucket-base formation at every touch; bucket selection at the generator additionally itemised in overhead, ledger item (d), not counted twice):

   | Touch | Itemisation | Instr |
   |---|---|---:|
   | Generator request | header/tag packing 4; append 24-byte record (stp+str) 2; cursor advance + full-check + loop 2 | 8 |
   | Root aggregator (request) | load record 2; store to bucket 2; descriptor 1; cursor advance + store-back 2; full-check 2; prefix/chunk extraction 3; inbound loop control 2; bucket-base formation 2 | 16 |
   | Link DMA (request, 2 traversals) | 24 bytes at 1 equiv/8 bytes, x2 | 6 |
   | Shard | load record 2; extract local index 2; stream cursor/credit 2; inbound loop control 2; bucket-base formation 1 | 9 |
   | Shard response | address composition 2; load entry 6 ldp; append 104-byte record 7 stores; tag assembly 3; cursor/full/loop 3; bucket-base formation 1 | 22 |
   | Root aggregator (response) | load 7; store 7; descriptor 1; cursor advance + store-back 2; full-check 2; prefix extraction 3; inbound loop control 2; bucket-base formation 2 | 26 |
   | Link DMA (response, 2 traversals) | 104 bytes at 1 equiv/8 bytes, x2 | 26 |
   | Generator response | load record 7; extract tag 3; cursor advance 1; per-digit arrival-flag store 1; inbound loop control 2; bucket-base formation 1 | 15 |
   | Publish/doorbell/credit/register/dispatch allowance | 320/chunk/link over 4 links; age regime 5.31, bound 25.20 incl. scan above | 28 |
   | Priority-flag, dirty-list and epoch checks | regeneration bit test at root touches, dirty link/unlink and tick head check amortised per chunk | 4 |
   | Slack | stop polling, EOF/done amortised | 4 |

Base touches sum to 128; total charged **164 instructions per digit**, 492 per leaf. Worst case per digit: base 128 + priority/dirty/epoch 4 + full publish budget 320 on each of 4 links charged to one digit
(single-record chunks on every link, register and dispatch on every chunk) = **1412 per digit**. The expected-regime slack line (4) is explicitly dropped from the worst derivation, not omitted silently: its items (stop polling,
EOF/done amortisation) are already inside the publish budget itemised 311 (control polling 8/chunk/link, ordering/recheck slack 16) charged at the full 320 on every link, so adding slack again would double-count.
The generator response line charges dequeue only; storing the point into its batch-array slot and later loading it for assembly are in overhead.

Step 6 (canonical key, sharded collision table and collision routing) is in table-routing.md.

**Experiment coverage** is stated in full in ledger.md (appendix) and proof-success.md Verification; scaling and cost-charging rules there are part of this specification.

**Generator window-full register/dispatch**: the generator issue thread flushes dirty comb bulk buckets (rule (3) flush-all), then at the demand point dedups, skips-pending, or resets and sets the demand slot (rule (4), stall-demand.md), rechecks the 16-block window, and registers waiter with snapshot = generation read at episode start (single waiter: issue; assembly increments generation and dispatches it each time a pipeline slot is freed, after resetting that slot's arrival count, below). Assembly waits on a per-block arrival-count word (generation-wait order above); the response consumer increments it per response and dispatches the assembly thread when the count reaches 3M (amortised under 0.001/leaf, in slack). Immediate returns from the assembly arrival wait (generation changed between load and registration) and from the window-space wait are bounded by the response chunks consumed during the wait: each immediate return rechecks the count/window once (load, compare, branch, 3 instructions) and is charged inside that chunk's publish budget receiver register/recheck allowance, so repeat cost is at most one recheck per response chunk, never an unbounded spin. **Pipeline slot reset synchronisation**: a slot's arrival count is reset to zero only by the assembly thread, after it has read all digit points for the block and before it increments the window-space generation and dispatches the issue thread (release store of the count, then generation increment); the issue thread acquire-loads the generation before reissuing the slot, and no response for the previous block can arrive after reset because the count reached 3M, i.e. every response was already received. The regeneration mailbox slot (16) arrival word is reset to zero, then the expectation valid bit cleared, by the service thread after its reply is appended through the reply channel and before the service head advances, the assembly slot is returned or the next request is dequeued/issued (mailbox wait above); on a 216-bit prefix match the same reset is also done between the stored/candidate assemblies (safe: count=3, exactly-once; proof.md step 7). Control threads wait only on their control doorbell / handoff-space generation (root control on its handoff/ack generation, stall-demand.md) and never on a data bucket. No thread holds a lock while waiting; there are no locks.
