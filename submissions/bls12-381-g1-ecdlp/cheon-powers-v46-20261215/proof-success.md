# Success probability, key distribution and verification

Part of the proof of the v46-cheon package, split from
proof.md only to keep every package file under 60 KB.
Claim, setting and algorithm steps 1-8 are in proof.md;
routing mechanism routing.md, comb fabric comb-routing.md,
collision table table-routing.md, stall/demand
stall-demand.md, wave backpressure wave-backpressure.md,
ledger ledger.md.

## Success probability: cross-list derivation with independent step sets

Classes: N_H=m/6 exactly (step 6). A baby leaf has exponent
v=k_t+delta_u in Z_m (log_a of its scalar), class v mod N_H; a
giant leaf has exponent v'=k-k'_{t'}-delta'_v, class v' mod N_H.
A useful collision is a class equality between opposite sides:
k_t + k'_{t'} + delta_u + delta'_v = k (mod N_H). Baby–baby and
giant–giant class equalities give no equation and are ignored
(they still occupy table slots, which the load/probing figures
include). Only cross pairs count, which is where the coefficient
1/4 below comes from; it is derived, not assumed, and it is not
the generic paired-leaf 5/12 (which needs a single list where
every pair is useful and four of six channels are unclustered).

Difference/sumset analysis, per block pair (t,t'): the collision
condition is k_t+k'_{t'} in k-D where
D={delta_u+delta'_v mod N_H : u,v<M}. With **independent** step
sets, |D| is about M^2: expected sum collisions are
M^4/(2 N_H)=2^-153, so |D|=M^2 outside negligible degeneracy.
With a **shared** step set (delta'=delta) the sumset would be
symmetric, delta_u+delta_v=delta_v+delta_u, so
|D| <= M(M+1)/2 and collisions would cluster in swapped pairs,
halving the exponent — the same failure mode as the symmetric
paired-leaf step set that rejected our first P-256 submission
(cold success 0.383<0.39). The independent domains 0x01/0x02 in
step 2 exist precisely to avoid this; experiment.py's block
simulation uses independent sets and would show the halved
exponent if they were shared. Per block pair, over uniform
independent midpoints, the collision probability is therefore
|D|/N_H = M^2/N_H outside negligible degeneracies (duplicate
step coefficients, sumset collisions, within-block class
collisions, each O(M^2/m) or smaller, conditioned away or
redrawn in step 2). Pairs sharing a block share one midpoint;
the standard Poisson heuristic for the number of colliding block
pairs, with mean mu = (number of baby blocks)(number of giant
blocks) M^2/N_H, is the model, and it is simulation-checked
below at toy scale with the actual block structure, including
the finite sumset size. At total leaves L split evenly between
sides, mu=L^2/(4 N_H), giving

  s(L) = 1 - exp(-L^2/(4 N_H))
  E[min(T,L)] = sqrt(pi N_H) erf(L/(2 sqrt(N_H)))

At cap L=6 sqrt(N_H): s_cap=1-exp(-9)=0.999877. Cold success =
0.3908 x 0.999877 = 0.390752, minus probe-cap, regeneration-cap,
fallback-cap, step-set-redraw and degeneracy losses (truncated-
prefix aliases contribute zero loss: they are continued past
after a full-key compare, step 7 and the alias section below),
each
budgeted below 10^-9 in steps 2,4,6,7 and Worst case (total
below 10^-6 with wide margin), still >= 0.39075 > 0.39, margin
7.5x10^-4 above 0.39 before losses (v2-cheon's gate 0.3902 left
only 1.5x10^-4; the raised gate costs 0.0022 bits).
experiment.py asserts cold success after subtracting the full
10^-6 loss budget. Expected leaves cold =
0.3908 x sqrt(pi) erf(3) sqrt(N_H) = 0.692658 sqrt(N_H)
= 2^115.606; expected opened-run oracle leaves
E[min(T,cap)] = 1.772415 sqrt(N_H) = 2^116.962. Wave
backpressure (wave-backpressure.md) bounds generated
leaves by min(T,cap) + W, W = 2^88, under arbitrary
verification delay, so expected opened generated leaves
are at most 2^116.962 + 2^88; success is unchanged (same
leaf sets per wave, alias continuation retained). Deterministic BSGS in H would need about
2 sqrt(m) leaves at success 1 with no gate/automorphism gain,
score about 119.7 at this ledger; the gated cross-list birthday
search with 6-fold classes is what reaches 117.151 recomputed.

Simulation at the simulated parameters exactly (experiment.py,
stdlib only): exponent-space block simulation with N_H=14400,
m=86400, M=12, cap 720=6 sqrt(N_H), 4000 trials, independent
step sets drawn from the input seed, secret and midpoints uniform,
leaves inserted one by one in alternating blocks, first
opposite-side class collision recorded. The model compared is
1-exp(-B_side^2 |D|/N_H) with |D| the actual finite sumset size
for the drawn step sets (142–144 of M^2=144) and B_side=L/(2M),
i.e. the production formula evaluated at the simulated
parameters, not at nominal L. At seed 20261215 empirical success
at L=120/240/360/480/720 is 0.205/0.625/0.889/0.982/1.000 against
model 0.220/0.630/0.893/0.981/1.000 (z=-2.2/-0.6/-0.9/+0.5/-0.7);
the assertion is |empirical-model| <= 5 sigma + 0.005 at each L,
closer to the 1/4-coefficient model than to the 5/12 or 1/2
alternatives at L=240, and mean stopping leaves within
5 sigma + 2 of sqrt(pi N_H M^2/|D|) erf(3). The experiment was
tested on multiple seeds including the schema maximum
2147483647 during package preparation. Toy recovery
(experiment.py): order-r subgroup of F_Q^*, r about 2^27,
d=2^13, 6|m; stage-1 BSGS in H plus d-dependent stage-2 BSGS (B=ceil(sqrt(d))=91 baby, T=ceil(d/B)=91 giant, stride B; endpoint k2 in {0,1,B-1,B,d-1} recovered exactly, duplicate k2 in {0,88,89,d-1} at toy delta=B*T-d=89 (<=2 hits, same s', wrong candidates none, verify/continue/stop), plus dimension/coverage assertions d in {1..5000 exhaustive k2, duplicate boundary k2 per d, 8192, 2^20, 1546904, 2^31}: (B-1)^2<d<=B^2, T<=B, delta=BT-d in [0,B) (=0/632/4633 at production d), representations e=k2[,k2+d], S2(d) bound) recovers s exactly from T and A_d only in 12 random trials plus edge cases s=1, s=r-1, and a class-collision equation check (independent step sets, six automorphism-offset candidates, stage-2 verification) passes 6/6. Production coverage/duplicates: k2=j+Bt, j=k2 mod B, t=floor(k2/B)<d/B<=T; <=2 matches/candidate (e=k2 or k2+d iff k2<delta=BT-d), same s', wrong candidate (i m/6 shift) never, verify/continue/stop dedup, baby compressed-entry mergesort/binary-search lookup charged in 2^20 allowance (proof step 8); W(n) charges S2(d)=(6*(B(d)+T(d))+6)*2^20+2*2^21.5, <2^34 at d=2^20 and <2^40 at d=2^31 (B=T=46341), success deterministic in stage 2 for all eligible d. The toy demonstrates the algebra,
equation solving and success model; it does not validate
production leaf-generation costs, comb routing, or
key-distribution heuristics. Truncated-prefix alias scenario
(experiment.py, mirroring step 6/7 exactly at toy scale: 11-bit
prefix = 8-bit index + 3-bit fingerprint, 16-bit full keys,
linear probing with probe-resume after the matched slot): a
constructed alias (distinct full keys, equal prefix, opposite
sides) occurs before a genuine collision, the search continues
without abort, the candidate is inserted past the alias slot,
the alias pair triggers exactly once, and a later genuine
full-key collision stops the search; randomised runs count
alias events against the BG 2^-11 model, assert no ordered pair
re-triggers, and assert the stopping leaf equals the
exact-class-equality oracle. This discriminates the v31
continuation mechanism from the v24 truncated-prefix stopping
rule, which the exact-equality toy simulation did not test.

## Key-distribution evidence

The table index, shard and fingerprint are taken from the low
bits of the canonical key min{xR,beta xR,beta^2 xR}. Shard
balance, expected probing, the probe-cap tail and the expected
collision shard balance all assume these low bits are close
to uniform over classes. This is supported by
production-representation measurement on the exact production
marginal (key_distribution.py, key_distribution_results.json in
this package; our own code, Python stdlib only, deterministic
seed 2026121511), not disclosure alone. Sampled: n=65,536 values
e=a^k with k uniform mod m (e uniform in H; baby marginal, and
giant marginal too since sigma*s^d is uniform in H), points
[e]P0, key material the exact production canonical key including
the GLV minimum (which the generic package's evidence did not
test). Results for the GLV-min key: chi-square of the low
8/12/16 bits against uniform gives z=-0.07 (p 0.52) / -0.26
(p 0.60) / +0.43 (p 0.33); worst per-bit bias over the low 64
bits is z=-2.61 (bit 29), consistent with 64 fair bits; maximum
load over 2^16 shards is 7 at mean 1.0 (Poisson-consistent);
low-32-bit and low-40-bit truncated-key collision pairs are 0
against 0.50 and 0.002 expected; scaled linear probing with the
real keys (2^17 slots, index = low 17 bits) gives mean probes
1.1667 at load 0.25 and 1.4955 at load 0.5, against theory
1.1667/1.5000. The shard field itself is measured directly
(measured for v3-cheon, carried forward unchanged): per-bit bias over shard bits 58..120 of the 121-bit
index has worst |z|=2.43 (bit 99; expected maximum over 63 fair
bits is about 2.5), the top index bit 120 has 32891/65536 ones,
z=+0.96 (routing always goes through the root, so path
length no longer rests on this marginal; shard balance does), and chi-square
of the 16-bit windows starting at bits 58/74/90/105 (the last
covering bits 105..120) gives z=-1.71/-0.54/+0.62/-0.68. The
negation-invariant x key sampled alongside for comparison is
likewise consistent (smallest chi-square p 0.020 at low 16
bits, one of six tests).

Limits, honestly: (1) Scale: samples test the low 16 bits
jointly, 16-bit windows across the shard field, per-bit
marginals to bit 120, and truncated collisions to 40 bits; they
cannot test the joint distribution of the full 121-bit index or
correlations between index and fingerprint bits beyond 40-bit
truncation, and extrapolation from 2^16 measured shards to
2^63 production shards remains heuristic — the shard-bit
measurements above support the marginals and window joints, not
the full 63-bit joint. A 1–2%
shard-load imbalance, or finer-scale imbalance, is not excluded
by samples of this size and would move expected probing only at
second order. (2) Production leaves within a block share a
midpoint (exponents k_block+delta_j); sampled keys are
marginal-uniform but not block-correlated, so within-block key
correlations affecting probing/load are not tested (collision
clustering is modelled separately above). (3) Consequence
asymmetry: key-distribution failure would not affect collision
correctness or the success model (key equality is exact); it
would affect shard balance, expected probing, the probe-cap
abort tail and shard balance, which are bounded
by the probe cap, the worst-case routing charges and claim
margins, so the residual heuristic risk is to the expected-work
figure at second order, not to success probability. Hashing the
canonical key with a charged standard hash before taking index
bits would make uniformity a property of the hash at the cost of
slot redesign; the measured evidence, now including the GLV-min
key on the H-restricted marginal, does not show it is necessary,
and the raw-bit design keeps fingerprint false matches resting
on the step-7 regeneration compare: 216-bit prefix first, then
full canonical key equality before any stop, so truncated-
prefix aliases are continued past rather than aborting (next
section).


## Truncated-prefix aliases: frequency, continuation, zero loss

A 216-bit prefix is the table index (121 bits) plus fingerprint
(95 bits). Distinct automorphism classes can share it: such a
cross pair is an alias. The v24 text bounded this by 2^-216 per
regeneration, which is wrong conditional on the fingerprint
match and probe selection that trigger regeneration; aliases
are in fact frequent and v31 handles them by continuation.

Heuristic, stated: distinct-class 216-bit prefixes are uniform
over 2^216 values and independent across classes (the same
key-distribution heuristic as the fingerprint bound, supported
by the measured marginals/windows above and limited as stated
there). Unconditionally, a cross pair of distinct classes then
shares its prefix with probability 2^-216, while a genuine
class collision has probability 1/N_H per cross pair. With B
baby and G giant leaves, expected alias pairs are BG 2^-216
(the distinct-class factor 1-1/N_H is negligible) against
genuine mean BG/N_H: the alias rate is N_H/2^216 = 2^16.272
(about 79,140) times the genuine rate. At total leaves L split
evenly, expected alias pairs are L^2/(4 x 2^216), reaching 1 at
L = 2^109 leaves, against genuine mean 1 at L = 2 sqrt(N_H) =
2^117.136. At the cap L = 6 sqrt(N_H), B = G = 3 sqrt(N_H) and
expected alias pairs present in the cap lists are
9 N_H 2^-216 = 2^19.442, about 712,264. Encountered before the
genuine stop: alias pairs form at rate (t/2) 2^-216 per leaf at
total leaves t (the new leaf against t/2 opposite-side leaves),
and the opened run survives to t with probability
exp(-t^2/(4 N_H)) in the success model, so expected alias
events encountered up to the cap are the integral
int_0^{6 sqrt(N_H)} exp(-t^2/(4 N_H)) (t/2) 2^-216 dt
= N_H 2^-216 (1-exp(-9)) = 2^16.272, about 79,131 opened and
about 30,924 cold (x gate 0.3908). The ledger charges the
cruder cap-pairs bound 712,264, which needs no survival
integral. Same-side prefix sharing never triggers regeneration
(step 6) and is not counted; only cross pairs can stop or alias.

Mechanism (proof.md step 7): on an opposite-side fingerprint
match the stored leaf is regenerated; if prefixes differ, reply
bit 0 (false fingerprint match). If prefixes match, the
candidate leaf is regenerated from the candidate ID carried in
the part records and the full 381-bit canonical keys are
compared: equal is genuine (reply pair with both IDs, STOP
pair to root, step 8 from delivered IDs), distinct is
an alias (bit 0). On bit 0 the home resumes probing at the
probe-resume position after the matched slot and inserts the
candidate normally; the stored slot is untouched. Suppression:
probe sequences advance through distinct slots (4096 cap, no
2^58 wrap revisit), pause at the matched slot and resume after
it, and each leaf is inserted once, so each ordered (candidate
insertion, stored slot) pair triggers at most once and no alias
pair re-triggers; no per-alias storage exists beyond the
pending probe-resume position. There is no abort path on an
alias and stage-2 scalar verification is never attempted for
one; entered only after full-key equality, it succeeds
deterministically for exactly one of the six candidates (step
8), so no verification-failure abort remains.

Zero success loss: alias handling leaves table contents, probe
order, the candidate's eventual insertion slot, leaf generation
order, midpoints and step sets identical to an oracle search
that stops only on exact class equality -- the pause/resume is
the pre-existing false-fingerprint path and the alias slot is
one probe like any occupied slot, so the probe-cap tail is
unchanged, and alias second regenerations are inside the same
capped fingerprint-triggered event (cap 2^40, mean under 2^25),
adding no new cap. The stopping time and success event are
therefore unchanged; residual losses remain the pre-existing
budgeted caps totalling below 10^-6, far inside the gate
margin. experiment.py recomputes the alias counts above and
runs a discriminating truncated-prefix scenario (small prefix
width, alias before genuine collision, continuation, later
genuine collision, no re-trigger) mirroring this mechanism.

## Cost ledger, worst case, memory

See ledger.md in full (including alias handling: at most
2^21 extra instructions per prefix-match event, expected extra
under 2^40.442 instructions opened by the cap-pairs bound,
under 2^-88 of claimed work, so no ledger line moves):
per-leaf total 5874 instructions
(comb assembly 4213, Fr multiplication 384, overhead 413, GLV
153, key formation 11, probing 21.4, collision routing 168,
comb routing 492, preprocessing/per-block amortised 18.6),
recomputed expected work 2^117.160915 against the 2^117.22 claim
(wave overshoot, barrier and parked stall waves add
0.000290 bits; parked generators count in P toward the
accounted stall trigger, stall-demand.md),
sensitivity table, worst-case opened-run work at most
2^123.99 units, peak memory at most 2^126.01 bytes, advice
0 bytes, heuristics and leaderboard framing.

## Verification

experiment.py (stdlib only, seed-bounded schema, seed type
strictly int): factorisation arithmetic, toy Cheon recovery from
T and A_d only (12 random + edge cases including s^d=1 /
s^d=1 (A_d=P0) direct stage-2 recovery and s=0) and class-collision
equation checks, block-structure simulation (N_H=14400, M=12,
cap 720, 4000 trials, independent step sets) against the
finite-sumset model at the simulated parameters exactly, beta
chunk-table and beta^2 x flag-safe checks including x=0, Jacobian
comb-construction checks including the x=0/1/2 transition, packed
slot/routing/priority/descriptor/doorbell/pending/handoff/
outbox/demand/assembly byte-struct pack/extract (priority
header source/destination/type/part/tag, descriptor word 5
mailbox and word 6 event-generation pointer, receiver fields,
dirty links in packed descriptor word 7), a transliteration of the exact
routing.md mechanism (single-producer channels, credit reserved
at activation and returned only after processing, doorbell
reservation/hole/out-of-order store, conditional register/dispatch,
dirty-list age including record-epoch age under 1-record
inbound chunks and head-only quiescence scan (no chunk below
the scaled minimum; large bucket behind small head retained,
cache-skipped repeat, age-flushed head then quiescence
flush), valid-root map excluding table values 6-7, serialised
stall-wave triggers counted during wave 1 at the pinned
2^20 threshold (scaled), demand records end to end slot->outbox->channel->root counter
(loss/duplication tested), tail trigger half-exhausted/
adversarial (scaled G=4), parked trigger composed scenario
(G=8, 16-block pipeline, dirty small root-to-shard buckets,
G-1 type-13 parked, laggard window-full, trigger on the
completing type-13 and refiring per demand with P retained,
drain, quota, wave completion, P cleared only at the
ack-total-W-and-|P|=G join; second wave and two-laggard
repeats, P/D/E/cycle mirrored), ack-before-type-13
interleaving (occupancy 62, ack enqueued first, root holds
ack-complete at |P|=G-1 with no clear/advance/release/abort,
type-13 then counted, join and release only then; symmetric
order, markers ungated on type-13 counting), 128-bit-version trigger seqlock
torn/odd retry across counter and version-low 2^64 wraps,
STLXP retry re-executing LDAXP, bounded reader spin/register,
gated trigger ldadds with modelled dmb fences and
waves_issued_low acquire-load, root-control Dekker
check/register episode, generation-wait load order asserted at
every named wait site, STOP/TERM abandonment at root/
shard boundaries, trigger
queued while the request forwarder is credit-waiting mid-chunk
(snapshot drain, phased root/shard/root-return flush, response
forwarder consuming data while ack-counting, root ack), split credits,
home priority check, outbox producer/drain dispatch with per-kind
reservation limits, second demand blocked under backpressure
with grant/reply before demand retry, third demand point
skipped-pending (window frees/issue/window-full again/still
blocked), rate-limited demand, demand publication-ordering
interleaving, 96-bit demand payload field (94-bit count, counted/final
bits), demand-slot reset and second demand cycle, 128-bit demand
blocks field above 2^78, demand generation 2^64 wrap wait,
word-granular descriptor/demand store interleavings,
retained record 136 bytes, ring-local channel IDs,
final-demand loop mechanism-driven quota branches (outbox-full
blocked retry, state=none, immediate return, EOF through
channel), admission
FIFO dispatch pairs and grant-before-parts with direct-index
assembly slots end to end through admit/grant/part/reply
channels and home outboxes into pending bytes 58..61
(admission-space/slot-return waiting, SPSC return drain, interleaving model, grant payload
slot index+generation, part echo, free-list reuse with
generation increment and wrap, stale/duplicate/invalid part
fail-stop abort without mutation, held-until-reply,
service-FIFO capacity), pending pop-else-bump allocation
(sentinel 1024, link bytes 62..63), regeneration mailbox
consumer validation (exact tag incl. bits 49..63 zero vs
expectation word stored before issuing all three digits,
out-of-order bucket delivery, duplicate-digit/stale-
expectation abort snapshots unchanged), mailbox contents
deciding the reply genuine bit/pair, packed arrival word 0->1795
wait on the full-word snapshot, reset arrival then expectation
after reply (pair if genuine) append through the reply channel (and between the
stored/candidate assemblies on a prefix match in the alias
scenario below), admission-
space wait retaining the head record in the inbound chunk
buffer with credit withheld and second-slot bound executed, outbox/admission/service FIFO
and handoff head/tail/generation modulo-2^64 wrap
across the boundary with occupancy/slot-index checks,
regeneration pairing across homes with equal tags,
regeneration comb fetch after bulk EOF, generator-path-only
broadcast fanout inside the level-1 inbound consume with
credit wait mid-replication (retained slot header/cursor
only, payload from the inbound source buffer outside the
slot, source mailbox observably unincremented through the
park, second slot occupied, upstream producer retained-
waiting on the next chunk, credit returned only after
fanout completes), no counter reset
and start barrier (five start wait sites, four extra words)
(off-path channels receive no broadcast and start at sequence
0), pending-table-full with real bulk/grant/reply channels and
bulk pause/resume, done/stop/TERM, root stop dedup and comb
root/shard STOP/TERM delivery, cap-drain
EOF with real done aggregation (counts accumulated through
aggregator records, not asserted as a sum), stop polling,
chunk continuation, response draining while the request
producer is waiting, generator window-full wait/demand/dispatch
and pipeline slot reset, seeded random interleaving; chunk
capacity scaled 1024 -> 8, priority 16 -> 4, quiescence minimum
128 -> 4, pending table 1024 -> 2, outbox 64 -> 8, admission/
service FIFO 1024 -> 2, trigger threshold 2^20 -> 3,
accounted-trigger generators 2^20 -> 4/8, demand rate limit 16
and reader spin bound 4 unscaled,
disclosed in routing.md, production
capacity/record-epoch/publish arithmetic asserted separately;
experiment.py embeds routing_check.py + routing_check_b.py +
score_check.py compressed (LZMA), single 128-bit truncated SHA-256 of joined payload asserted, siblings byte-equal when present (kernel-source hashes full), and runs
standalone copied alone to an isolated directory) with
publish cost assertions charged at Channel publish/consume
execution sites (per chunk sender 140 + receiver 131 + other
40 = 311 itemised, 320 budget; receiver wait check executed
and allowance charged in consume, quiescence/stall/window
flush-scan examinations charged where examined, parsed
itemisation cross-checked against sibling tables when
present) and touch costs charged at execution sites with
amounts stated/record-size-derived there against the parsed
itemised tables (comb base
128 charged 164 worst 1412, collision base 145 charged 168
worst 2069; a weighted operation model of the itemisations,
not execution of every production record and not AArch64
step execution, which is not claimed), flag-level carry-chain
simulation, kernel verification, qualified exactly: exact
fp_mont.c/fr_mont.c sources are embedded in experiment.py,
SHA-256-asserted against the archive siblings when present, unconditionally including isolated runs (never absent); a limb-for-limb CIOS transliteration is
executed every run and cc/gcc/clang are tried in turn
(deduplicated, deadline-capped inside the 20 s runner limit) to compile+run the embedded
exact C (2525 edge/random/near-modulus cases per kernel,
exact equality, canonical output; all-compilers-absent/
failing/timing-out falls back to transliteration-only,
compiled mismatch fatal; mode conditional: exact-C+trans
iff both compiled, exact-C(partial)+trans iff one, trans
iff none), verify_fp.py/verify_fr.py are not subprocess-run by experiment.py (20 s protocol; v44 captured run was transliteration-only with protocol_error -- output was a JSON list and in-package verify subprocesses with 600 s timeout pushed runtime toward/over the limit); when present their sources are SHA-256-asserted against embedded hashes, and they remain standalone evidence; experiment.py prints exactly one JSON object (seed echoed, named checks) and reads seed int(JSON['seed']) from stdin (argv[1] JSON only on stdin empty/malformed/missing/non-integer, else default 20261215); and score/
zeroing/probing/Chernoff/worst-case/preprocessing/memory/queue/
descriptor/regeneration/handoff recomputation (117.161 < 117.22, margin
0.059085; worst case 2^123.989 < 2^123.99; channels about 2^66.000 (grant/reply leaf-up only at
generators, exact originator topology), descriptor objects
about 2^67.000, initialisation including ring sequences and
per-leaf state about 2^72.60 < 2^72.7 declared, doorbell plus
descriptor bytes about 2^73.70; routing queues about
2^79.927 bytes, under 2^80; width-8 table construction
2,566,544 instructions itemised, declared under 2^21.5 per
table; step-set construction/broadcast at the 8-attempt
redraw maximum under 2^45.677 itemised, under 2^47 declared; age-regime publish 5.31/digit, publish bound
recomputed about 21.66/digit including charged head-only
scan, declared 25.20/digit retained inside the 28 allowance;
ready-ring cascade/micro-step push-pop/TERM-sweep/w7-decode/
all-17-sites/Dekker models asserted;
combined fanout sensitivity
117.235 and depth-2 comb 117.222, disclosed over the claim;
Fr executed 333 priced 384, Fp executed 736 priced 383
reference; handoff both IDs end to end, duplicate STOP
idempotent, toy recovery from delivered IDs; cold success after budgeted
losses at least 0.39075).
Kernel evidence files
in this package: fp_mont.c/fp_mont.s and verify_fp.py (tries cc/gcc/clang; trans fallback if none works;
runs the exact supplied Fp C asserting exact equality and
output < p on edge and random canonical inputs; simulates beta
chunk tables, Q-table correction, beta^2 x and min sequences
exactly); fr_mont.c/fr_mont.s and verify_fr.py (same for the
Fr kernel, plus the comb-digit identity; both C files are
code-token-identical to v42, comments removed, assembly
unchanged, and are embedded in experiment.py as above);
kernel-analysis.md (pricing, count methods,
canonicalisation points, ledger). Factorisation evidence:
factor_r.py and factor_results.json. Toy evidence:
toy_cheon.py and toy_results.txt (design-stage toy recovery,
20/20 exact plus edge cases; experiment.py supersedes it with
6|m parameters and the block simulation). Key-distribution
evidence: key_distribution.py and key_distribution_results.json
(GLV-min key on the H-restricted marginal, n=65536, including
shard bits 58..120 and the top index bit). Experiments do not
validate production heuristics or assembly counts beyond what
is stated.
