# bls12-381-g1-ecdlp: Cheon auxiliary-input attack on powers of tau (v22-cheon)

## Claim

For uniform s in [0,r), input P0 (the fixed standard BLS12-381 G1
generator), T=[s]P0 and powers A_i=[s^i]P0 for i=1..n, n=2^20, the
algorithm below recovers s with probability at least 0.39075 over
the uniform challenge and fresh coins, with **expected** total work
at most 2^117.16 target-group-operation equivalents
(C=2000 scalar AArch64 instruction equivalents), including
preprocessing, table zeroing and construction, routing, aborted
runs, verification and output. Recomputed expected work is
2^117.099 (2^115.606 expected cold leaves x 5630 instructions/leaf
/ 2000); the claim carries 0.061 bits of margin, 241
instructions/leaf of headroom (241.45 unrounded). The proof is split across proof.md and proof-success.md
(success/key-distribution/verification), routing.md
(single-producer channel mechanism), comb-routing.md (step 5),
table-routing.md (step 6), stall-demand.md (serialised stall
waves, handoffs, demand backpressure) and ledger.md (cost
ledger/worst case/memory), every package file under 60 KB. Peak
memory at most 2^126.01 bytes, including bounded routing queues
(under 2^80 bytes) and the comb pipeline arena (step 5).
Opened-run preprocessing (work before leaf generation: collision
table zeroing, comb/step-set/beta-table construction and
broadcast, routing channel initialisation, PRF setup) at most
2^110.15 units, deterministic, included in the total. Nonuniform
advice 0 bytes. Worst-case opened-run work at most 2^123.95 units
(recomputed 2^123.930; see ledger.md Worst case). Analytic claim,
not practical execution.
This v22-cheon package supersedes v21-cheon (same claim
117.16, recomputed 117.099417 at 5630 instructions/leaf)
with no design or number change, fixing only the
v21 intake failure (archive directory entries submissions/,
tracks/ and tracks/bls12-381-g1-ecdlp/ outside the editable
paths; the archive now contains only entries inside
submissions/bls12-381-g1-ecdlp and the
tracks/bls12-381-g1-ecdlp/selected-submission.txt file),
every file at this one version. The carried v21 design
superseded v20-cheon fixing only the v20 review blockers
(embedded routing_check_b.py hash mismatch,
selected-submission.txt pointing at v19, missing archive);
the carried v20 design superseded v19-cheon by fixing the v19
adversarial-review blockers, all cost-neutral within
existing allowances:
(1) the regeneration mailbox is modelled end to end -- service
release-stores a counted expectation word (generator/side/
offset, valid bit) before issuing all three comb requests,
the mailbox consumer validates the tag exactly (incl. bits
49..63 zero), stores the point and only then release-stores
the packed arrival word (count bits 0..7, mask bits 8..10)
and wakes service; service parks on the full-word snapshot
(never the count alone), reads the mailbox contents, appends
the reply, and only then resets arrival, then expectation,
before dequeuing (step 7);
(2) stale, duplicate or invalid part/mailbox records have one
semantics everywhere -- fail-stop abort before any mutation,
never a silent drop (step 7, routing.md, experiment.py);
(3) assembly is driven end to end through the actual
admit/grant/part/reply channels and home outboxes, with the
pending slot's bytes 58..61 written on grant receipt and
admission-space parking retaining the head record in the
inbound chunk buffer with credit withheld (second-slot bound
executed) and slot-free parking modelled, not asserted;
(4) broadcast source-credit withholding is transliterated:
fanout runs inside the level-1 inbound consume, the source
mailbox is observably unincremented through a mid-fanout
park, the second slot holds the next chunk and the upstream
producer parks retained on the following chunk; copy passes
are recounted exactly (six per delivered byte, step 2,
itemised broadcast bound under 2^45.630, declared 2^47);
(5) leaf-local retained records are 5 x 80 = 400 B and the
generator total is 621,664 B including the 8 B mailbox
expectation word, offset by part-consumer start/wake-gen
reuse (non-generator 76,280 B, table-routing.md);
(6) pending-slot allocation is free-list pop, else bump
counter, link in free-slot bytes 62..63, head sentinel
1024, initialisation writing only bump=0 and head=1024, so
the 2-instruction/leaf init itemisation stands (step 7);
(7) assembly free-list sentinel is 1024 (never a slot index;
slot 1023 cannot alias it) with the free count authoritative
alongside the 10-bit head index (routing.md); (8) version
and embedding wording is v22 throughout, all three embedded
files (routing_check.py, routing_check_b.py, score_check.py)
named wherever embedding is claimed. Minors: s^d=1 builds only root P0/T width-8 tables in the
stage-2 bound; generation/handoff wraps modelled. Width-8,
redraw, counter widths, grant/reply topology as before
(2,566,544/table under 2^21.5; channels 2^66.000, init
2^72.087 under 2^72.5, queues 2^79.861 under 2^80).
D epoch tags pinned (init 1, clear 0, wrap zero+reset 1).
The comb
fabric remains R = 49,152 valid roots (table 0..5 only), stall
waves serialised, demand blocked under per-kind limits,
single-producer chunk channels with credit reserved at bucket
activation, MPSC doorbell rings, conditional park 8 / wake 16,
head-only quiescence scan, record-epoch age flush. Collision
routing 164/leaf expected (worst 1109), comb routing
152/digit (worst 772/digit), 456/leaf. experiment.py is
standalone (routing_check.py, routing_check_b.py and
score_check.py embedded compressed, SHA-256 asserted).
Gate 0.3908. Prepared for independent adversarial re-review;
no submission is made here and no sign-off is claimed.

Only T and A_d with d=2^20=n are used; the remaining powers are
ignored (permitted subset). Independent implementation of the
published auxiliary-input method: lineage credited to
Brown-Gallant (2004) and Cheon (EUROCRYPT 2006; J. Cryptol. 2010)
for the reduction to a discrete logarithm in H=(F_r^*)^d, and to
Kozaki-Kutsuma-Matsuo (2007) for fixed-base table assembly
removing the logarithmic factor in leaf generation. All constants,
ledgers, mechanisms and code are our own; no competitor code,
constants or ledgers were copied or executed. Honest framing: the
claim beats our generic (powers unused) package at 125.08 by about
8.0 bits, does not beat the accepted powers-of-tau score
116.335493 (gap 0.76 bits), and is far from the awaiting-review
STNFS score 107.961664. See ledger.md Leaderboard framing.

Design corrections relative to earlier sketches are load-bearing:
(i) baby and giant step sets must be **independent** (shared set
makes the sumset symmetric, halving the success exponent);
(ii) comb-table lookups are remote fetches charged through a
concrete routing fabric (456 instructions/leaf for three fetches),
not folded into the 164-instruction collision routing allowance;
(iii) comb-table construction is Jacobian mixed addition plus
batch Z-inversion at about 19 kernel operations, 8000
instructions/entry (step 3); (iv) probing priced generously at
16 instructions/probe (step 6); (v) overhead/routing operand
traffic itemised at an additional 95 instructions/leaf (ledger.md);
(vi) routing has no shared bucket and no gate (above), so no
contention frequency is amortised in the expected ledger.

## Setting and parameters

BLS12-381 G1 is the prime-order subgroup of y^2=x^3+4 over F_p
(381-bit p), order
r = 0x73eda753299d7d483339d80809a1d80553bda402fffe5bfeffffffff00000001,
log2(r)=254.857089, powers of tau scored at n=2^20.
Endomorphism (x,y)->(beta x,y) with beta =
0x5f19672fdf76ce51ba69c6076a0f77eaddb3a93be6f89688de17d813620a00022e01fffffffefffe,
a cube root of unity mod p, gives 6-fold automorphism classes
under G={+/-1,+/-lambda,+/-lambda^2} acting by scalar
multiplication, lambda of order 3 mod r. Canonical key
min{xR,beta xR,beta^2 xR} in Montgomery form (R=2^384) over
canonical representatives.

Factorisation evidence (factor_r.py, own trial division to 2^21
plus Pollard–Brent rho, no library factoriser; output in
factor_results.json; product verified; experiment.py re-checks
product, primality of the stated factors, and the divisor
enumeration):

```
r-1 = 2^32 * 3 * 11 * 19 * 10177 * 125527 * 859267 * 906349^2
      * 2508409 * 2529403 * 52437899 * 254760293^2
r+1 = 2 * 2437 * 242243 * C,  C a 225-bit composite cofactor
      (unfactored within the rho cap; no prime factor <= 2^21)
```

Consequences, each checked numerically in experiment.py:

- v2(r-1)=32 exactly, so every d=2^k, k<=32, divides r-1. The
  supply bound binds: A_d is supplied only for d<=n=2^20, so the
  largest usable power-of-two divisor is d=2^20, and no divisor
  d<=2^20 of r-1 exceeds it (enumerated exactly from the
  factorisation; next below is 1004216). d=3*2^18=786432<=n is
  worse (stage-1 gain sqrt(d) smaller); d=3*2^19>n is not
  supplied. Combining two divisors cannot beat this: simultaneous
  use would need A_{lcm} with lcm>n.
- The r+1 variant was checked and rejected: trial division to
  2^21 enumerates all divisors <=2^20 exactly (any such divisor's
  prime factors are <=2^20); the largest is 484486=2*242243, and
  under the published r+1 requirement 2d<=n the largest usable d
  is 242243, theoretical leaf gain sqrt(d)=2^8.94 < 2^10, with
  Dickson-polynomial leaf generation and an O(d) second stage not
  costed to package standard. Not chosen.
- m=(r-1)/d, log2(m)=234.857089. H=(F_r^*)^d, the d-th powers, is
  the unique subgroup of F_r^* of order m. -1 and lambda both lie
  in H because 2|m and 3|m.
- zeta=7 is the smallest primitive root mod r, verified directly
  against the factorisation (7^((r-1)/p)!=1 for every prime factor
  p of r-1; 2..6 fail). a=zeta^d generates H; beta_r=zeta^m (written
  beta_r to distinguish it from the curve endomorphism constant
  beta) has order d. log_a(-1)=m/2 and log_a(lambda)=m/3 for
  lambda=7^((r-1)/3), checked numerically.

Cheon reduction: s=0 is checked first (T identity, after the
gate, step 1; then A_d=[0]P0 is also the identity, the only
way A_d can be the identity, since for s != 0 the scalar
s^d in F_r^* is nonzero). The edge s^d=1 is checked next:
then A_d=[s^d]P0=[1]P0=P0 -- **not** the identity -- and,
writing s=zeta^k, a^k=s^d=1 iff m divides k, i.e. k mod m=0
exactly; in that case k0=0 is already known, stage 1 (step
sets, six comb tables, leaf generation, routing) is skipped
entirely and stage 2 (step 8) runs directly with the single
candidate k0=0, recovering k2 and verifying [s]P0=T
deterministically; the only tables this branch builds are
the root width-8 P0/T tables stage 2 evaluates with (two
tables, construction itemised 2,566,544 each in ledger.md,
charged inside the stage-2 bound below, not preprocessing
for stage 1; no A_d table is built, A_d=P0).
(Stage 1 would also work unchanged in this case, giant
leaves being [sigma]P0; the branch is a specified shortcut,
not a repair of a degeneracy.) This branch has probability
1/m over uniform s, costs only the stage-2 bound (under
2^34 instructions), and is inside the success/work
accounting below (it can only succeed, and the gate has
already been applied, so cold success is unchanged at the
stated precision). An input with T non-identity but A_d
identity is not a powers-of-tau input and aborts as
malformed, outside the claim. Otherwise A_d is a
non-identity point of order r, T is non-identity, and every
comb step base S_i=[2^(85i) R_r^-1]Base for Base in {P0,A_d}
is non-identity (nonzero scalar mod r times a point of order
r), which step 3 relies on. Write s=zeta^k, k in Z/(r-1),
uniform. Then s^d=a^k in H and A_d=[a^k]P0. Stage 1 finds k mod m by a gated cross-list birthday
search in H (below); stage 2 finds the remaining k2 in Z/d where
s=zeta^{k0} beta_r^{k2}, k0=k mod m, by a 2^11-leaf BSGS and is
negligible. Note k uniform mod r-1=dm implies k mod m uniform and
k2 uniform conditional on k0.

## Algorithm

1. **Gate.** Fresh uniform 128-bit random value U; open iff
   U < ceil(0.3908 * 2^128), so the opening probability p_gate
   satisfies 0.3908 <= p_gate < 0.3908 + 2^-128, else abort before
   any preprocessing. The 2^-128 excess is absorbed in all
   margins below (expected-work figures use 0.3908). The gate is
   deliberately above the 0.39 success floor: cold success is
   0.3908 x (1-exp(-9)) = 0.390752 before budgeted losses below
   10^-6, so at least 0.39075, a margin of 7.5x10^-4 above 0.39
   at a cost of log2(0.3908/0.3902) = 0.0022 bits against the
   v2-cheon gate. Immediately after the gate opens, before any
   preprocessing: if T is the identity, output s=0 and stop;
   else if A_d equals P0 (the s^d=1 edge), run stage 2
   directly with k0=0 (Setting above, step 8) and stop; else
   if A_d is the identity, abort as malformed (impossible for
   a genuine powers input with s != 0). The checks are
   point-identity/equality tests on the supplied
   affine/Jacobian input representation (a few limb compares,
   inside preprocessing slack); the s=0 branch builds nothing;
   the s^d=1 branch builds only the root P0/T width-8 tables
   (two tables, inside the step-8 stage-2 bound) and no step
   sets, six comb tables or routing channels, so every
   preprocessing bound below is an upper bound over both
   branches and stage 2 is charged exactly once.

2. **Run seed, PRF, independent step sets.** Draw a 128-bit run
   seed, used as an AES-128 key in counter mode. The 128-bit
   counter block is encoded as domain (8 bits) || index (110
   bits) || retry (3 bits) || output-block (4 bits) || zero
   (3 bits). Domain values are fixed: 0x01 = baby step
   coefficients (index=j), 0x02 = giant step coefficients
   (index=j), 0x03 = baby block midpoints (index=block index),
   0x04 = giant block midpoints (index=block index); retry is the
   step-set attempt 0..7 for domains 0x01/0x02 and zero for
   midpoints (midpoints never redraw, step 4); no other PRF use
   occurs and the gate uses fresh randomness, not the PRF. Each
   coefficient is 512 PRF output bits (output-blocks 0..3) reduced
   mod m, so reduction bias is below 2^-277 in total variation per
   coefficient. PRF cost is charged generously at at most 1000
   instructions per coefficient in construction/block amortisation
   (AES key schedule once in preprocessing; 4 AES blocks plus
   counter formation per coefficient).
   Step coefficients delta_j (baby) and delta'_j (giant),
   j=0..M-1, M=2^20, are drawn from the two independent domains
   above. **Independence of the two step sets is essential** (see
   Success probability): with a shared set the collision sumset
   is symmetric and the exponent halves. Multipliers
   A_j=a^{delta_j} mod r and B_j=a^{-delta'_j} mod r are computed
   once by Fr exponentiation in Montgomery form (square-and-
   multiply, at most 469 Fr multiplications each at the priced
   180 instructions; B_j via exponentiation of a^{-1} or batch
   inversion, either way negligible) and stored in canonical
   Montgomery form (R_r=2^256), 32 bytes each: two step sets of
   32 MiB, 64 MiB per generator node, addressed by the 20-bit
   index j (byte offset j*32, local). If either step set contains
   a duplicate coefficient (checked by sorting during
   construction (sorting M=2^20 coefficients per side:
   M log2(M) comparisons at about 16 instructions per
   235-bit compare/swap, under 2^30 instructions for both
   sides, inside the construction/broadcast bound below),
   probability O(M^2/m)=2^-195 per attempt) that
   side's step set is redrawn with retry+1, capped at 8 attempts
   with negligible failure probability charged to the success
   budget; the retry values actually used are broadcast with the
   seed so regeneration replays the same step sets. Other step-set
   degeneracies (sumset collisions in
   D={delta_u+delta'_v mod N_H}) have probability about
   M^4/(2 N_H)=2^-153 and are conditioned away in the success
   derivation. Construction plus broadcast to the at most 2^20
   active generator nodes is under 2^47 instructions in total,
   itemised exactly as the mechanism below delivers it.
   Generator leaves are the 2^20 leaves with 63-bit address
   below 2^20 (step 7): top bit 0, next 31 bits 0, so all
   generators lie in one level-1 subtree (subtree 0 of
   level-2 half 0) of the collision tree (table-routing.md step 6).
   The broadcast replicates **only down the generator path**:
   root -> the one level-2 aggregator of half 0 -> the one
   level-1 aggregator of subtree 0 -> the 2^20 generator
   leaves. No other aggregator or leaf receives a broadcast
   chunk; channels off the generator path carry no broadcast
   traffic and their first chunk is data or EOF at sequence 0.
   Accounting, at the redraw maximum (deterministic bound:
   each side is attempted at most 8 times, so at most 16
   side-attempts in total; only the two accepted step sets
   are broadcast, once): exponentiations at most
   16 x 2^20 coefficients x 469 Fr multiplications x 180
   = 2^40.365; PRF coefficients at most 16 x 2^20 x 1000
   = 2^33.966; sorting at most 16 side-sorts, each under
   2^29 (both sides under 2^30 per attempt, above), under
   2^33 in total. (With no redraw the same components are
   under 2^37.37 / 2^31 / 2^30 and the itemised total is
   under 2^45.60; the declared itemised bound below is the
   redraw maximum, not the no-redraw figure.) Delivered
   payload is 64 MiB to each of 2^20
   generators, 2^46 bytes in total, charged six copy passes
   per delivered byte at 1 equivalent per 8 bytes, enumerated
   exactly: level-1 inbound buffer read, level-1 outbound
   bucket write, link DMA, leaf inbound buffer write, leaf
   inbound read, step-set arena write = 6 x 2^46/8 =
   3 x 2^44 = 2^45.585; the root -> level-2 and level-2 ->
   level-1 copies of the single 64 MiB stream (six passes
   over 64 MiB, under 2^28) are inside the publish/headroom
   margin of the itemised total below. Publish handling: the stream is
   ceil((64 MiB + stream header)/48 KiB) = 1366 chunks per
   receiving channel, on 2^20 + 2 generator-path channels, at
   the full publish budget of 160 equivalents per chunk per
   link (routing.md) = under 2^37.74. Total construction
   plus broadcast at the redraw maximum is therefore
   2^45.585 + 2^37.738 + 2^40.365 + 2^33.966 + 2^33
   = 54,447,435,066,240 = under 2^45.630, and under
   2^47 is declared with margin (headroom 1.370 bits); the declared bound holds
   exactly as written for the mechanism as specified, since
   replication is confined to the generator path. Charged in
   preprocessing and negligible per leaf. The seed and step
   sets are broadcast through the collision bulk down tree
   before leaf generation, as broadcast-type chunks (chunk
   header type 1, routing.md) on the same bulk down channels,
   single producers and consumers as data chunks, in a
   pre-run phase, **on generator-path channels only**.
   Broadcast chunk format: a stream header record (seed
   16 bytes, baby/giant retry values, step-set byte length,
   total stream length) followed by the 64 MiB step-set
   payload as a byte stream in 48 KiB chunk payloads, each
   chunk header carrying its stream offset and the final
   chunk its valid byte count. Replication rule, exactly:
   the root bulk forwarder emits the broadcast stream only
   on its down channel to level-2 half 0, before processing
   any inbound data chunk; that level-2 down-forwarder
   replicates broadcast chunks only to level-1 subtree 0;
   that level-1 down-forwarder replicates broadcast chunks
   only to generator leaves (address below 2^20). Every
   other down channel receives no broadcast chunk. On a
   generator-path channel, per-channel order guarantees all
   broadcast chunks precede any data chunk, since no
   generator issues leaves before its start barrier (below)
   and therefore no collision data exists during broadcast.
   Replication is by an explicit fanout cursor in the
   replicating forwarder thread: root and level-2 forwarders
   hold a stream-chunk cursor for their single child channel;
   the level-1 forwarder holds (stream chunk, generator index)
   and replicates chunk i to every generator leaf before chunk
   i+1, completing the whole fanout before consuming any data
   chunk, so broadcast and data buckets never mix on a channel
   even though an early generator may start issuing while the
   final chunk is still replicating to others (its collision
   records backpressure in upstream credit windows). If a
   generator channel's two credits are outstanding, the
   forwarder credit-parks mid-replication retaining only the
   cursor (chunk index, generator index) in its 136-byte
   retained slot header; the payload itself stays in the
   level-1 forwarder's inbound head chunk buffer, whose
   credit return to level 2 is withheld until fanout of that
   chunk to every generator completes (the second credit
   window slot holds at most one further inbound chunk, so
   retention is bounded by the accounted double buffers and
   no source-table re-read exists or is needed at any
   aggregator: root emits from its step-set arena into its
   filling bucket buffer, level 2 forwards inbound buffer to
   outbound bucket, level 1 fans out from its retained
   inbound buffer into each generator channel's bucket
   buffer, the copy passes charged above). That generator's
   broadcast consumer drains and returns credit, the chunk
   publishes exactly once from the retained source buffer,
   and the cursor advances -- no chunk is coalesced,
   overwritten or delivered twice, and cursor operations are
   inside the per-chunk publish budget.
   **No counter is reset** on generator-path channels: chunk
   sequence, expected sequence, credit mailbox cumulative
   count, doorbell head/tail and wake generation all continue
   from broadcast into data chunks, so there is no reset race
   and credit accounting is uninterrupted; off-path channels
   simply start at sequence 0 with their first data/EOF
   chunk. Completion and start barrier: each **generator**
   leaf's bulk down consumer (home insert thread) counts
   broadcast bytes against the stream length in the header
   and writes the step sets, seed and retry values into its
   step-set arena; non-generator leaves receive no broadcast
   payload and have no start barrier. On completion the
   consumer release-stores an increment of each generator
   thread's start generation word (issue, assembly,
   admission, part consumer, regeneration service; five park
   addresses, one waiter each, wakes each once). Four are
   extra 8-byte words (32 B in the generator leaf-local
   total); the part consumer's start word **is** its doorbell
   wake-generation word (already counted in the common 4 x 8 B
   wake generations, table-routing.md) -- no part traffic can
   exist before admission grants, and after the start wake the
   same word serves generation-park load-before-check for the
   part ring, so counting both would double-count 8 B. No
   other generator thread needs a start word: admission
   consumer, home insert, outbox producers and comb response
   consumers can only receive traffic that cannot exist before
   those five threads start. Generator
   threads park on their start word at startup (conditional
   park, expected 0) and acquire-load it before reading the
   arena, so the step-set handoff is synchronised and no
   thread reads a partially written step set. Broadcast
   completion at generator-path aggregators needs no separate
   barrier: order per channel is the synchronisation. Home and comb-shard nodes
   do not need the seed (regeneration is executed by a generator
   node, step 7).

3. **Comb tables: size, addressing, construction.** Leaf scalars
   e (baby) and sigma (giant) lie in H; points [e]P0 and
   [sigma]A_d are assembled from three fixed-base comb tables per
   base (Kozaki–Kutsuma–Matsuo): base b=2^85, the canonical
   Montgomery form eR_r mod r (R_r=2^256, produced by the single
   Fr multiplication of step 4) split into 85-bit digits
   eR_r = x0 + x1 b + x2 b^2, and table_i[x] =
   [x * 2^(85i) * R_r^{-1} mod r] Base for Base in {P0, A_d},
   i=0,1,2. The R_r^{-1} factor absorbs the Montgomery form, so
   sum_i table_i[x_i] = [e]Base exactly with no conversion
   multiplication (identity checked in verify_fr.py). Six tables
   of 2^85 entries; each entry is the affine point in canonical
   Montgomery coordinates (x, y at 48 bytes each) in a 128-byte
   padded slot (32 bytes padding, zero), so each table is
   2^92 bytes and all six are 2^94.585 bytes. Entry x=0 is the
   identity, stored as an all-zero sentinel slot, not as an
   affine point; a zero digit is detected at the generator
   (charged in overhead) and handled by the degenerate-leaf
   fallback of step 4, never by affine addition against the
   sentinel. c=2 digits (one addition, tables of 2^128 entries)
   is impossible: construction alone would dominate the whole
   score. c=4 digits (three additions, 2^64-entry tables) costs
   17 kernel operations per leaf against 11 here and four remote
   fetches against three. c=3 is the optimum at this kernel
   price.
   Addressing and sharding: each table is sharded by the top 29
   bits of the 85-bit digit into 2^29 shard nodes; a shard holds
   2^56 consecutive entries x 128 bytes = 2^63 bytes, half of its
   64-bit local address space (56-bit local index + 7-bit byte
   offset = 63-bit byte address), leaving the upper half for
   code, buffers and queue staging. No node addresses beyond
   64 bits. Total comb shard nodes: 6 * 2^29 = 3*2^30. The
   32-bit comb address is table (3 bits, values 0..5 only;
   6-7 invalid and never addressed) || shard (29 bits); the
   local entry index is the low 56 digit bits. The fetch fabric
   therefore has R = 6 x 2^13 = 49,152 valid roots (table ||
   digit bits 72..84), each with S = 2^16 shards (digit bits
   56..71); see stall-demand.md for the valid-address-space
   counts used everywhere.
   Construction is shard-local (no construction traffic): each
   shard node builds its own 2^56 entries in blocks of 2^20
   consecutive digits. A block start point [x0 * 2^(85i) R_r^{-1}]
   Base is computed by fixed-base comb scalar multiplication
   (width 8, 32 columns; the width-8 comb tables are
   explicitly prebuilt in preprocessing, before leaf
   generation, itemised in ledger.md Point-operation prices:
   column bases by 224 doublings, 247 non-singleton entries
   by Jacobian-Jacobian addition, traffic allowance, total
   2,566,544 instructions, declared under 2^21.5 per table.
   Tables held: each generator node builds P0 and A_d tables
   (fallback/regeneration), each comb shard node builds the
   one S_i table for its table, the root builds P0 and T
   tables (stage 2/verification): 3x2^30 + 2x2^20 + 2 tables
   in total, under 2^53.1 instructions, inside the
   preprocessing bound. The per-multiplication bound below
   (under 2^20) covers evaluation only -- 32 doublings, 32
   additions, one affine conversion, overhead -- and never
   has to absorb table construction, which is charged
   separately here; the two bounds are not interchangeable
   and neither is claimed to imply the other. At most 2^20
   instructions per block start by that evaluation bound,
   2^67.585 block starts in total,
   under 2^88 instructions). Within a block, entries are built by
   iterative **Jacobian mixed addition** of the affine step point
   S_i=[2^(85i) R_r^{-1}]Base, followed by batch inversion of the
   Jacobian Z coordinates. (Iterative affine addition with
   batch-inverted denominators, as in v1-cheon, is not
   implementable as priced: the denominator for entry j+1 depends
   on the affine point for entry j, so the denominators are not
   known in advance and cannot be batch-inverted across the
   block. Jacobian iteration removes the per-step inversion.)
   Mixed addition (P=(X,Y,Z) Jacobian, S_i affine, all field
   elements canonical Montgomery form): Z1Z1=Z^2 (1S), U2=x_S*Z1Z1
   (1M), S2=y_S*Z*Z1Z1 (2M), H=U2-X, HH=H^2 (1S), I=4*HH,
   J=H*I (1M), rr=2*(S2-Y), V=X*I (1M), X'=rr^2-J-2V (1S),
   Y'=rr*(V-X')-2*Y*J (2M), Z'=((Z+H)^2-Z1Z1-HH) (1S): 7M+4S.
   The small-constant scalings (2*, 4*) and the H/rr/V/X'/Y'
   formations are canonical add/subtract sequences, charged
   below. After the block's Jacobian triples are formed, the Z
   coordinates are batch-inverted (prefix/backward products 3M
   per entry plus one Fermat inversion per block, negligible per
   entry) and each entry converted to affine: zinv^2 (1S),
   x=X*zinv^2 (1M), zinv^3=zinv^2*zinv (1M), y=Y*zinv^3 (1M).
   Total about 19 kernel operations per entry (11 mixed-addition
   + 7 batch-inversion/conversion + 1 allowance for the
   block-start/Fermat amortisation and exceptional-entry
   handling), priced at M=S=383: 7277 instructions, plus
   canonical add/subtract sequences (mixed-addition formations
   about 10 sequences and conversion formations about 4, at
   18 each = 252), operand loads/stores and batch-array traffic
   (128), call-interface pointer formation (19 calls x 3 = 57),
   loop control (32) and the 128-byte slot store with address
   advancement (8 16-byte stores + 2 = 10, which also writes the
   zero padding, so no separate zeroing is needed): itemised
   about 7756, at most **8000 instructions per entry** in total
   declared. (v2-cheon declared 7600, leaving only 14
   instructions/entry beyond the kernel operations for all of
   the above; that was not credible and is repriced here.)
   Exceptional entries and the x=1 to x=2 transition: mixed
   addition is exceptional only when the running point equals
   +/-S_i or the identity, i.e. digit x=1, x=r-1 (outside the
   digit range) or x=0. A block starting at x0>=2 never meets an
   exceptional input (the running scalar increases by 1 per step
   and stays in [2,2^85)). The first block of each shard with
   x0=0 writes x=0 (all-zero sentinel) and x=1 (the step point
   S_i itself) directly; [2]S_i is then obtained by one Jacobian
   doubling of S_i (affine input embedded with Z=1; S_i has
   order r, an odd prime, so y_{S_i} != 0, [2]S_i is not the
   identity, and the doubling formula is non-exceptional; priced
   at the Jacobian-doubling bound 3600 of the Cost ledger, once
   per such block, amortised over 2^20 entries and inside the
   1-kernel-operation/entry allowance above), after which mixed
   additions continue from x=2. A block starting at x0=1 likewise
   writes S_i directly, forms [2]S_i by the same charged
   doubling, and continues by mixed addition; H=U2-X=0 would
   occur only for the uncharged mixed addition [1]S_i + S_i,
   which is never performed. Z=0 occurs only at x=0, which is
   excluded from the batch inversion (placeholder 1 in its Z
   slot, output discarded), so no division by zero occurs.
   experiment.py simulates the x=0/1/2 transition with the exact
   Jacobian doubling and mixed-addition formulas. Construction
   pipeline storage per shard node: Jacobian triples, prefix
   products and Z-inverse arrays for one 2^20-entry block are
   under 512 MiB, inside the node's upper address half; counted
   in peak memory. Total comb construction is at most
   6*2^85*8000 = 2^100.55 instructions = 2^89.58 units, charged
   in preprocessing; amortised over expected opened-run leaves
   it is exactly 2^-16.411 instructions/leaf, negligible only because
   2^85 << 2^116.96 expected opened leaves — that arithmetic is
   the whole justification and is stated as such. Advice is
   0 bytes: the tables are built in-run from public constants
   (P0, A_d, R_r) and their construction is charged above.

4. **Blocks and leaf generation.** Block assignment and cap
   coordination are preassigned, with no runtime negotiation:
   exactly 2^20 generators are assigned, indexed
   g=0..2^20-1, and per side the block indices are interleaved
   round-robin, generator g owning side-blocks
   t = g, g+2^20, g+2x2^20, ... up to the per-side cap block count
   B_side = ceil(3 sqrt(N_H)/M) (the final block per side is
   truncated to the remaining leaves, so total leaves never
   exceed L_cap = 6 sqrt(N_H); the truncation changes the cap
   success by a relative factor under 2^-110, inside every
   margin). Per-generator quotas therefore differ by at most
   one block per side and sum exactly to B_side blocks per
   side: the 6 sqrt(N_H) cap is a hard preassigned quota
   ceiling, enforced locally by each generator exhausting its
   own quota, not by a global counter. Each generator issues
   its blocks in alternating baby/giant pairs (baby block
   t=g+kx2^20, then giant block t=g+kx2^20, order swapped for odd g),
   with at most 8 baby and 8 giant blocks in its 16-block
   pipeline window, so at any instant the global baby/giant
   leaf counts differ by at most 2^20 x 9 blocks regardless of
   relative generator speeds, a relative imbalance under
   2^-70 against sqrt(N_H) that cannot move the cross-list
   mean mu = L_baby L_giant M^2/N_H at the stated precision.
   Early stop is distinct from the cap: a verified collision
   broadcasts a stop flag (routing.md); generators poll it per
   block issue and per chunk flush and halt issuing new
   blocks, but blocks already in the pipeline window and
   records already queued may complete -- that overshoot
   (bounded in routing.md at under 2^78 leaves) is a subset of
   the preassigned quota leaves, never leaves beyond the cap,
   and the worst-case bound adds it on top of the cap figure
   anyway, conservatively double-counting it. Cap drain: a
   generator that exhausts its quota flushes its partial comb
   bulk buckets and sends EOF on each comb **bulk** channel only;
   comb regeneration channels stay alive (below). Bulk EOF
   propagates through roots and shards back to the generators,
   then collision bulk EOF propagates up to the root and down to
   the homes, and done records aggregate per subtree to the root
   on the admit subfabric, which then broadcasts TERM
   (routing.md EOF propagation; publish work under 2^74). A
   regeneration admitted before the cap therefore still
   completes its comb fetches after bulk EOF, and TERM is sent
   only when done aggregation proves no regeneration is
   outstanding. Generator window-full parking, stall demand
   and pipeline slot reset synchronisation are specified in
   routing.md and stall-demand.md (issue thread flushes dirty
   buckets, then dedups, rate-limits (fewer than 16 blocks
   since its last counted demand), skips-pending, or sets one
   stall demand charged to its latest issued block, and parks on
   the window-space generation word; an undrained demand
   stays in the blocked-demand state under per-kind outbox
   limits, retrying on dequeue with grant/reply priority,
   never overwritten, and a further demand point while it is
   pending-unenqueued skips with no slot write; a
   quota-exhausted generator always sends one final demand
   record (counted only if first demand for its final block,
   otherwise exhaustion notice only), waiting for that record
   to enqueue before comb EOF (final-demand loop,
   stall-demand.md);
   assembly resets the slot arrival
   count before freeing the slot, and no stale response can
   arrive after reset because the count reached 3M). A designated
   regeneration generator (step 7) may regenerate any block,
   not only its own quota blocks, since step sets and the seed
   are replicated. Block index t=0,1,... per side; midpoint coefficient k_block
   (baby) resp. k'_block (giant) from the PRF (domain 0x03 resp.
   0x04, index=t), uniform mod m; delta_block=a^{k_block} resp.
   a^{-k'_block} by one Fr exponentiation in Montgomery form per
   block (at most 469 Fr multiplications, 0.081 instructions/leaf
   amortised). Baby leaf j has scalar e=delta_block * A_j mod r,
   i.e. e=a^{k_block+delta_j}; giant leaf j has scalar
   sigma=delta'_block * B_j mod r, i.e.
   sigma=a^{-(k'_block+delta'_j)}, point [sigma]A_d =
   [a^{k-k'_block-delta'_j}]P0. One Fr Montgomery multiplication
   per leaf (priced 180, step Cost ledger) gives the canonical
   Montgomery form eR_r resp. sigma R_r; digits are extracted
   from it and the three comb entries fetched through the comb
   fabric (step 5). Midpoints never redraw: delta_block is always
   a nonzero element of H, and e, sigma are always nonzero, so
   leaf points are never the identity.
   Assembly: digit points P0d, P1d, P2d (renamed Q0,Q1,Q2 here to
   avoid confusion with the generator P0) are summed by two affine
   additions, only the final x-coordinate needed. The two
   denominators are batch-inverted in **two separate batches**,
   because d2=x_{01}-x_{Q2} depends on x01, which depends on
   lambda1, which depends on d1^{-1}: first batch inverts
   d1=x_{Q0}-x_{Q1} across the block (prefix pass, backward pass
   and one Fermat inversion of the total product, 3M per leaf
   plus 608 kernel calls per block for the Fermat inversion);
   lambda1=(y_{Q0}-y_{Q1})/d1 (1M), lambda1^2 (1S),
   x01=lambda1^2-x_{Q0}-x_{Q1}, y01=lambda1*(x_{Q0}-x01)-y_{Q0}
   (1M) are formed; second batch inverts d2 across the block
   (another 3M per leaf plus a second 608-kernel-call Fermat
   inversion per block); lambda2=(y01-y_{Q2})/d2 (1M),
   lambda2^2 (1S), x=lambda2^2-x01-x_{Q2}. Total assembly
   9M+2S kernel operations per leaf, plus two Fermat inversions
   per block (2*608 kernel calls = 0.444 instructions/leaf
   amortised, in the preprocessing/per-block ledger line; Fermat
   accumulator initialised to R mod p, the Montgomery form of 1,
   every squaring/multiplication a kernel call on canonical
   inputs). Zero denominators never enter either batch product:
   a leaf with d1=0 (or a zero digit) is flagged in the formation
   pass and its d1 slot is filled with the placeholder 1 (in
   Montgomery form, R mod p) before the first batch; a leaf with
   d2=0, detected after x01 is formed and before the second
   batch, likewise gets placeholder 1 in its d2 slot in the
   second batch. Flagged leaves are recomputed by the fallback
   below and their batch outputs discarded, so both batch
   products are nonzero by construction.
   **Canonicalisation points (invariant):** every field element
   entering or leaving a multiplication kernel is canonical, in
   [0,p) (Montgomery form with canonical representative). Comb
   entries are canonical; denominators, numerators and the
   x01/y01/x formations are canonicalised by the flag-safe
   add/subtract sequences charged in overhead (ten sequences,
   180 instructions/leaf); batch-inversion products, the Fermat
   chain, lambda and lambda^2 are kernel outputs, canonical by
   the kernel's final conditional subtraction inside the priced
   M. No lazy (<2p) representative is ever fed to a kernel or to
   the key function, so min{xR,beta xR,beta^2 xR} is over
   canonical representatives and equal classes give equal keys.
   Batch arrays (digit points, denominators, numerators, x01/y01)
   are 64-byte-aligned local buffers on the generator node,
   addressed by post-indexed pointer increments; kernel argument
   pointers (out,a,b) are formed/incremented per call and charged
   in overhead (12 kernel calls/leaf including the Fr
   multiplication, 36 instructions/leaf), the call instruction
   itself being inside the kernel prices. Kernel outputs go to
   distinct buffers from their inputs except squaring lambda into
   its own buffer, so no aliasing assumption beyond the supplied
   C (which reads both inputs before writing the output) is
   needed.
   Degenerate leaves: a zero digit (probability about 3*2^-85 per
   leaf), a zero denominator d1 or d2 (Q0=+/-Q1 or Q01=+/-Q2,
   probability O(2^-170) per leaf over the random midpoint/step
   structure), or x=0 final (ratio in G, handled by the key
   argument in step 6, not a degeneracy) are detected by the
   digit-zero and zero-denominator checks charged in overhead
   (d1 in the formation pass, d2 after x01 formation, each before
   its batch inversion, with the placeholder rule above).
   A degenerate leaf is recomputed by direct fixed-base comb
   scalar multiplication [e]P0 resp. [sigma]A_d (width-8 comb
   table for the base prebuilt in preprocessing as in step 3
   at under 2^21.5 instructions per table, charged there;
   evaluation at most 2^20 instructions per multiplication) and inserted
   normally, so correctness does not depend on the degeneracy
   probability. The scalar for the fallback is recovered from
   the retained canonical Montgomery form eR_r resp. sigma R_r
   (kept in the leaf's batch-array slot) by one Fr Montgomery
   multiplication by the canonical integer 1:
   montmul(eR_r, 1) = eR_r * 1 * R_r^-1 = e, canonical in
   [0,r); likewise montmul(sigma R_r, 1) = sigma. That one
   180-instruction multiplication is inside the 2^20 fallback
   bound. Fallbacks are capped at 2^40 per run (added work
   at most 2^60 instructions, negligible against every bound);
   exceeding the cap aborts the run, with probability negligible
   by a Chernoff bound (mean below 2^36 at cap leaf counts:
   cap leaves x 3 x 2^-85 for zero digits dominates),
   charged to the success budget. Detection points are before
   the respective batch inversions (placeholder rule above), so a
   zero denominator never enters a batch product.

5. **Comb fetch fabric.** See comb-routing.md (step 5 in full) and
   stall-demand.md: R = 49,152 valid-root fabric (table field
   0..5 only), 24-byte requests / 104-byte responses,
   1024-record chunks on single-producer channels under 2-chunk
   credit windows reserved at bucket activation, doorbell rings,
   conditional park (8) / wake (16), dirty-list age flush by
   record epochs (age chunks about 256/128/1024/256, publish
   2.66/digit age regime, publish bound recomputed about
   11.13/digit including charged head-only quiescence scan,
   declared 13.96/digit retained conservatively, invariant
   under inbound chunk size), quiescence minimum-size (128)
   head-only flush with serialised stall-wave eventual flush
   (no idle timeout, one active wave, pinned 2^20 counted-
   demand threshold with 16-block demand rate limit plus
   distinct-demander/exhausted tail trigger, bounded
   handoffs),
   regeneration buckets
   flushing immediately on separate channels kept alive past
   bulk EOF, charged 152 instructions/digit itemised, 456/leaf,
   worst case 772/digit.

6. **Canonical key, sharded collision table and routing.** See
   table-routing.md (step 6 in full): key min{xR,beta xR,beta^2 xR},
   2^121 slots x 32 bytes over 2^63 home leaves, 95-bit
   fingerprint slot layout 1+95+160=256 bits, probing priced
   16/probe, three-level aggregator tree always through the root,
   charged 164/leaf expected, worst case 1109/leaf.

7. **Leaf ID and regeneration.** ID field (bytes 12..31 of the
   slot, 160 bits), little-endian bit order: bit 0 side
   (0 baby, 1 giant), bits 1..98 block index per side (98 bits
   allocated; at most 3 sqrt(N_H)/M = 2^97.721 blocks per side at
   cap), bits 99..118 offset j (20 bits, M=2^20 offsets
   0..2^20-1), bits 119..159 zero. 119 ID bits used; capacity
   checked against the cap count explicitly. The occupancy valid
   bit is the sentinel in slot word 0, not in the ID field.
   Regeneration: the home node that finds an opposite-side full
   fingerprint match allocates a pending slot (at most 1024
   pending candidates per home node, each slot exactly
   64 bytes with layout: bytes 0..3 tag, byte 4 state
   (0 empty, 1 admit-queued, 2 part-queued, 3 granted,
   4 replied), bytes 5..6 probe count so far (13 bits used,
   cap 4096; bits 13..15 zero), byte 7 candidate side
   (bit 0) and flags (bit 1 admit-enqueued, bit 2
   parts-enqueued, bit 3 grant-received, bit 4
   reply-received, bits 5..7 zero), bytes 8..15 **probe-resume
   position** (58-bit local slot index of the next slot to
   probe in bits 0..57, bulk chunk cursor parity in bit 58,
   bits 59..63 zero,
   so probing resumes exactly where it paused after a reply),
   bytes 16..42 candidate key prefix (216 bits: table index
   bits 0..120 plus fingerprint bits 121..215, the bits the
   routed record actually carries), bytes 43..57 candidate
   leaf ID (119 bits), bytes 58..59 assembly slot index
   (10 bits, written by home insert on grant receipt, below),
   bytes 60..61 assembly slot generation (16 bits, likewise),
   bytes 62..63 zero while occupied, next-free link (10-bit
   index or sentinel 1024) while free; so
   pending-regeneration tables are 1024 x 64 bytes x 2^63
   home nodes = 2^79 bytes
   system-wide, counted in peak memory below, where it does not
   move the 2^126.01-byte bound; bounded; bulk traffic to a home
   node with a full pending table is backpressured by the bounded
   queues while grant/reply consumption continues, routing.md).
   **Pending allocation, exactly:** each home holds a bump
   counter (next never-allocated index, 0..1024) and a
   free-list head word (10-bit index, or sentinel 1024 when
   the free list is empty), both 8-byte leaf-local words
   (table-routing.md). Initialisation writes bump=0 and
   head=1024 and nothing else -- no slot array is zeroed or
   linked, which is exactly the 2 instructions/leaf
   (pending allocation counter/free-list) in ledger.md
   initialisation. Allocation: if head != 1024, pop it
   (index = head, head = link in that slot's bytes 62..63);
   else if bump < 1024, index = bump, bump += 1; else the
   table is full and bulk backpressures (no overwrite, grant/
   reply consumption continues). Every field of the slot is
   written on allocation before any read. On reply, home
   insert frees the slot by writing the old head into bytes
   62..63, state 0, head = index. The request is tagged with tag = pending-slot index (10 bits)
   || per-home sequence number (22 bits). The designated
   generator is selected by the low bits of the home address,
   spreading requests over the 2^20 generators (generator leaf
   addresses are the 2^20 leaves with address below 2^20, so the
   destination is a 63-bit leaf address). Addressing uses the
   common priority record layout (routing.md): every record
   carries destination (63 bits), **source home address
   (63 bits)**, type (4 bits), part index (2 bits) and tag
   (32 bits) in its header, with 220 payload bits, so pairing is
   unique across homes even when tags collide. The exchange is
   five records on four separate priority subfabrics: (1) an
   **admit** record (type 0, payload = stored ID 119 bits) on
   the admit subfabric. **Assembly-slot protocol (direct
   index, no hash/dict lookup).** The generator holds a fixed
   array of 1024 assembly slots (192 bytes each, layout
   routing.md) and a free list through bytes 60..61 of free
   slots: head word holds a 10-bit slot index or sentinel
   1024 when empty, free count 0..1024 in its own 8-byte
   word is authoritative alongside the head (count=0 iff
   head=1024; sentinel 1024 is never a slot index, so slot
   1023 cannot alias it, and no 0xFFFF truncation exists);
   initialised linked 0->1->...->1023->1024, generation 0,
   state 0=free, charged in ledger.md initialisation). The
   admission thread peeks the head of the bounded 1024-entry
   admission FIFO; if no slot is free it parks without
   dequeuing (wake pairs in routing.md). Otherwise it pops
   the free-list head (slot index i), increments that slot's
   16-bit generation (bytes 14..15, modulo 2^16), writes
   state 1=granted, part mask 0, source, tag and stored ID
   from the admit record, zeroes bytes 60..63, only then
   dequeues the admission FIFO head (waking the admission
   consumer) and returns (2) a **grant** record (type 2,
   destination = source home address from the admit header,
   tag echoed, payload = slot index i in bits 0..9 ||
   generation in bits 10..25, rest zero) on the grant
   subfabric. Home insert validates the grant tag against
   its pending slot, stores i and the generation in pending
   bytes 58..61, and only then sends (3,4) two **part**
   records (type 1, part index 0/1, payload = candidate
   key-prefix bits 0..107 resp. 108..215 in payload bits
   0..107, slot index i in payload bits 108..117, generation
   in payload bits 118..133, rest zero; the home node holds
   exactly these 216 prefix bits -- table index plus
   fingerprint -- from the routed candidate record, and no
   full key is claimed to be available at the home) on the
   part subfabric. The leaf part consumer indexes the slot
   array directly by i (O(1), no search), and accepts the
   part only if state=1, generation, source and tag all
   match the record and that part bit is unset; it copies
   the record and prefix half into the slot and sets the
   mask bit, in either part order, each part index at most
   once. **Fail-stop semantics (the only semantics):** a
   part failing any check -- wrong type/destination, part
   index above 1, nonzero payload above bit 133, state not
   granted, generation/source/tag mismatch, or that part bit
   already set (duplicate) -- cannot occur under
   exactly-once delivery plus grant-before-parts (a stale
   part for a previous generation of slot i cannot exist:
   completion required both parts to have arrived, and
   generation wrap after 2^16 reuses cannot alias a part
   still in flight for the same reason); observing one
   aborts the run fail-stop, before any mutation of the
   slot, rather than silently dropping it. There is no
   silent-drop path anywhere in this protocol; the same
   fail-stop rule applies to invalid mailbox responses
   below, and experiment.py models exactly this (injections
   are separate modelled runs from a snapshot). On mask=3 the part consumer sets state 2=complete,
   copies the 192-byte slot into the service-FIFO tail slot
   (writing i into copy bytes 60..61), and wakes the service
   thread. The assembly slot is **held, not freed**, until
   the service thread has processed the FIFO head in place
   (state 3=in-service in the copy) and its reply record has
   been appended; only then does service advance the FIFO
   head, free slot i (state 0, mask 0, next-free = old head
   or sentinel 1024 in bytes 60..61, head = i, free count
   increment), increment the slot-free
   generation and wake the admission thread. Invariant:
   service-FIFO entries correspond bijectively to held
   assembly slots, so the 1024-entry service FIFO always
   fits and slot reuse cannot overtake an unreplied request.
   Reserve/lookup/copy/free work is at most 512 instructions
   per regeneration in total, inside the bound below. The
   regeneration service thread recomputes the midpoint
   coefficient from PRF(seed, domain by side, block), delta_block
   by Fr exponentiation, the leaf scalar from the stored step
   set, fetches the three comb entries through the comb
   regeneration fabric (kept alive past bulk EOF, step 4)
   into the reserved mailbox slot 16 and waits for them
   (**mailbox wait, specified**: service first release-stores
   the expectation word -- one counted 8-byte generator-local
   word, generator id bits 0..19, side bit 20, leaf offset
   bits 21..40, valid bit 41, rest zero, arrival word already
   0 -- and only then issues all three requests, one per digit
   bucket channel, with pipeline-slot field 16, digit index
   0..2, side and leaf offset from the stored ID, before
   parking; the mailbox response consumer acquire-loads the
   expectation word and validates the response tag exactly
   (generator bits 0..19, slot 16 bits 20..24, digit bits
   25..26, side bit 27, offset bits 28..47, regeneration flag
   bit 48, bits 49..63 zero) against that expectation and
   that digit's bit in the received mask is unset -- any
   failure is the fail-stop abort above, before any store or
   count change -- then stores the response point into
   mailbox digit slot digit-index (3 x 128 bytes) and only
   then release-stores the packed arrival word (count bits
   0..7, received mask bits 8..10; digit 2 first is 1025) and
   wakes service, so the point is visible before the count
   increment; service parks by the generation-park order on
   the arrival word itself -- acquire-load the full word w,
   check count(w)=3, park(addr, w) on that snapshot, never
   park(addr, count) -- so a response arriving between check
   and park returns immediately, at most 3 wakes/immediate
   returns per regeneration; only at count=3 (mask=7) does
   service read the three mailbox slots and assemble, and
   after the reply record has been appended through the reply
   channel it release-stores arrival=0, then expectation
   valid=0, only then advancing the service-FIFO head and
   freeing the assembly slot, before dequeuing/issuing the
   next request; the consumer cannot increment between reset
   and next issue, so no stale response can arrive after
   reset (count=3, exactly-once); a degenerate
   regenerated leaf detected from the digits/denominators
   takes the fallback below and still resets the count the
   same way), assembles the leaf, forms the key, compares
   its 216-bit
   prefix (index plus fingerprint) against the candidate
   prefix, and
   sends (5) a **reply** record (type 3, destination = home
   address, tag echoed, payload = match bit) on the reply
   subfabric. Done (type 4, payload = subtree completed-leaf
   count) and stop (type 5, payload = verified ID) records share
   the admit subfabric upward with destination sentinel
   2^63-1; aggregator and root dispatch by type (done counted,
   stop deduped, admit routed) is specified in routing.md. Home
   insert enqueues admit/part/done/stop records into bounded
   local outboxes drained by dedicated producer threads and never
   parks on upstream credit (routing.md Deadlock freedom). If
   the regenerated leaf is itself degenerate (zero digit or zero
   denominator, detected exactly as in step 4), it is recomputed
   by the step-4 fallback (scalar recovered from eR_r resp.
   sigma R_r by one Fr multiplication by 1, then fixed-base comb
   scalar multiplication) before the key comparison; the same
   applies if the candidate leaf was degenerate, since such
   leaves are fallback-computed and inserted normally in step 4
   and their key prefix is what the home node sent. Deterministic
   and specified, including the step-set retry values broadcast
   in step 2, at most **2^21 instructions per regeneration**
   including all five routing records at worst-case routing
   charges (5 x 1109), the Fr exponentiation (469 x 180), the
   three comb fetches at worst-case routing (3 x 772), assembly,
   key formation and the degenerate-fallback allowance: itemised
   components sum to about 2^20.129 instructions including the
   2^20 fallback allowance and the 512-instruction
   assembly-slot/mailbox allowance above (about 2^16.5
   without the fallback), so the
   declared 2^21 bound holds with about 1.8x margin.
   Regeneration priority at every hop, serial service and
   queueing: admit/part/grant/reply travel on separate priority
   subfabrics (separate channels, credits, rings and forwarder
   threads at every hop, immediate flush), so no priority type
   head-of-line blocks another and bulk backpressure cannot
   starve a pending regeneration; comb fetches travel on
   regeneration comb channels (request word 1 bit 52 and response
   tag bit 48 mark the class, tested in the priority/dirty/epoch
   line), from the generator regeneration producer to the
   reserved mailbox pipeline slot 16. Home insert checks its
   shared wake-generation word before every bulk record
   (3/record, routing.md) and processes grant/reply records
   before further bulk records, so a reply is processed with at
   most one bulk record of delay and the bulk chunk cursor is
   retained. Concurrent regenerations at one designated generator
   are serviced **serially** by its single regeneration thread
   from the bounded service FIFO above (backpressure through
   admission: at most 1024 reserved slots, admission FIFO
   1024 entries of 48 bytes, assembly/service-FIFO slots
   192 bytes each (layout routing.md; key prefix bytes
   32..59, part 0 bytes 32..45 and part 1 bytes 46..59,
   generation bytes 14..15, next-free/assembly-index bytes
   60..61, bytes 62..63 zero), counted in generator
   queue memory); different designated generators service in
   parallel. Queueing delay affects latency only, not instruction
   count or success. This cannot deadlock (routing.md Deadlock
   freedom): part records always have a reserved slot to land in,
   grant/reply sink at home insert threads that never park on
   upstream credit, and the servicing generator always eventually
   replies because its regeneration comb channels drain to its
   mailbox consumer and never EOF before termination. If a
   grant/reply channel credit is full, the admission/service
   producer parks retaining that record in its counted
   retained slot, assembly slot (and for reply, mailbox
   arrival/expectation and service head) held until the credit
   wake and append complete; admission-space parking likewise
   retains the head admit record in the inbound chunk buffer
   with credit withheld (routing.md). If the
   216-bit prefixes differ (false fingerprint match) the home
   node resumes probing at the pending slot's probe-resume
   position and eventually inserts the candidate normally; if
   they match it enqueues a stop record and the collision
   equations are solved (step 8). A prefix match between
   distinct classes has probability at most 2^-216 per
   regeneration under the key-distribution heuristic; with at
   most 2^40 capped regenerations the success loss is at most
   2^-176, inside the 10^-6 loss budget, and a stage-2
   verification failure after a prefix match aborts the run
   charged to that budget. Fingerprint false matches: per occupied
   probe the false-match probability is at most 2^-95 (95-bit
   fingerprint, step 6), so the expected number in an opened run
   is at most cap leaves x expected probes x load x 2^-95
   < 2^118.721 x 1.05 x 0.21 x 2^-95 < 2^22.4, declared under
   2^25 with margin; each regeneration costs at most 2^21
   instructions, so expected added work is under 2^46
   instructions, negligible. experiment.py recomputes this bound
   at 95 bits. For the worst case, regenerations are capped at
   2^40 per run (added work at most 2^61 instructions); exceeding
   the cap aborts the run, with probability negligible by a
   Chernoff bound (mean below 2^25, cap 2^40), charged to the
   success budget. The false-match bound is thus probabilistic in
   count but capped deterministically in work.

8. **Solving, stage 2, cap.** Stop at the first verified
   opposite-side key collision. With baby leaf (block t, offset
   u) and giant leaf (block t', offset v), key equality gives
   a^{k_t+delta_u} = g * a^{k-k'_{t'}-delta'_v} for some g in G,
   i.e. k = k_t + k'_{t'} + delta_u + delta'_v - log_a(g)
   (mod m), where log_a(g) ranges over the multiples of m/6.
   Six candidates k0 mod m are tried (in the s^d=1 / A_d=P0
   branch of step 1, k0=0 is exact and only that one candidate
   is tried; the 6 x 2048 bound below covers both). For each, stage 2 solves
   s = zeta^{k0} beta_r^{k2}: baby points
   [zeta^{k0} beta_r^j]P0 for j<1024, giant points
   [beta_r^{-1024t}]T for t<1024, by fixed-base comb scalar
   multiplication (width-8 comb tables for P0 and T explicitly
   prebuilt at the root in preprocessing, step 3, their
   construction under 2^21.5 instructions per table charged
   there and not inside the per-multiplication bound;
   evaluation at most 2^20 instructions per scalar
   multiplication by the ledger itemisation, 6 x 2048
   multiplications, under 2^34 instructions in total, negligible).
   Each candidate s is verified by [s]P0=T; exactly one verifies,
   deterministically: the map s -> [s]P0 is injective on Z/r, so
   a false candidate s' != s gives [s']P0 != T with no
   probabilistic exception. Cap: L_cap=6 sqrt(N_H)=2^118.721
   total leaves (half per side, alternating blocks); abort the
   opened run at cap. Stage-2 and verification work is included
   in the total and negligible at the stated precision.

Success probability, key-distribution evidence, cost-ledger
pointer and verification are in proof-success.md, split from
this file only to keep every package file under 60 KB.
