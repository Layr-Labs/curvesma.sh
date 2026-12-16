# BLS12-381 Cheon package kernel analysis (v46-cheon ledger)

## Fp kernel

CIOS Montgomery multiplication, 6x64 limbs, R=2^384, with final
conditional subtraction (fp_mont.c, function fe_montmul, supplied
from our generic BLS package). Precondition: inputs canonical,
0 <= a, b < p. The CIOS loop yields t = (a*b + m*p)/R for some
m < R, hence t = a*b*R^-1 (mod p) and t < p + p^2/R < 2p; the
final conditional subtraction gives canonical r < p.
Canonicalisation points in the leaf pipeline: comb entries
canonical; denominators, numerators, x01/y01/final-x formations
canonicalised in overhead by the flag-safe sequences below;
batch-inversion products, Fermat chain, lambda, lambda^2 are
kernel outputs (canonical by the final conditional subtraction
inside M); beta x canonical by chunk-table correction; beta^2 x
flag-safe sequence below; key min over canonical representatives.
No lazy (<2p) representative enters a kernel or the key function.

Pricing: reference budget M=S=383 for a fully-reducing multiply
(conditional subtraction inside M), cited from public plain-text
sources only (nothing copied, built or executed): in blst
0.3.13, mul_fp in src/fields.h calls the AArch64 assembly routine
mul_mont_384 (build/elf/mul_mont_384-armv8.S, generated from
src/asm/mul_mont_384-armv8.pl), exported as blst_fp_mul in
src/exports.c. Full-reduction evidence: blst's sqr_n_mul_mont_383
variant is documented in src/sqrt.c as omitting full reductions
at the ends of squarings, distinguishing it from the
fully-reducing 384 routines such as mul_mont_384, the library's
general Fp multiply (canonical output for canonical inputs),
which is the operation priced. Count method: plain-text count of
instruction lines in the published routine body, excluding
labels, directives and comments, including prologue/epilogue and
ret, plus one call instruction at the call site: mul about 371
including call, squaring routine about 314 by the same method,
both under the 383 budget priced for both M and S; 383 is our
priced budget with that citation and method, not an exact
verified blst count. The supplied C is correctness evidence
only, and its count is stated executed, not static: counting
non-directive, non-label lines in the fe_montmul body of the
supplied fp_mont.s (including prologue/spills, final conditional
subtraction and operand-less ret) gives 220 static instructions,
221 with the call, but the CIOS loop body (.LBB0_1, x8 += 8 until
x8 = 48) is 103 instructions executed 6 times, so the executed
count is 221 + 5 x 103 = **736 including the call** (no NEON;
scalar ldp/stp pairs count as one instruction each, the same
convention as for Fr below). The supplied looped C is therefore
not evidence for, and is not priced at, M=S=383: that budget
rests solely on the cited unrolled reference routine above.
Sensitivity prices the supplied executed count M=S=736.
The call instruction is inside M; forming/incrementing the three
(out, a, b) argument pointers per call is charged separately in
overhead at 12 calls/leaf x 3 = 36/leaf. No hand-assembly saving
is claimed (an earlier M=333/S=315 sketch used an algebraically
wrong 4-instruction carry sequence; a correct straightforward
sequence is 6 instructions per limb product).

## Fr kernel

CIOS Montgomery multiplication mod r, 4x64 limbs, R_r=2^256, with
final conditional subtraction (fr_mont.c, function fr_montmul).
Precondition canonical inputs in [0,r); loop proper yields
t < r + r^2/R_r < 2r; final conditional subtraction
canonicalises. Leaf use: delta_block and step multipliers A_j /
B_j stored in canonical Montgomery form; one call gives eR_r
resp. sigma R_r canonical; comb digits taken from that form,
comb tables absorb R_r^-1 (table_i[x] =
[x * 2^(85i) * R_r^-1 mod r] Base), so no conversion
multiplication per leaf. **Executed count, itemised (v26 fix:
the v25 ledger priced a static line count).** Compiled AArch64
assembly (fr_mont.s, clang --target=aarch64-linux-gnu -O2)
contains 142 static instructions in the fr_montmul body, 143
with the call, of which six are NEON copy/zero instructions
(movi v0.2d, stp q0,q0, two ldp/stp q0,q1 pairs). The analytic
machine is scalar (no SIMD), so scalarise: zero store
movi+stp q0,q0 (32 B) = 2 stp xzr,xzr (net 0); each copy
ldp/stp q0,q1 (32 B) = 2 scalar ldp + 2 scalar stp (net +2
per pair; scalar ldp/stp pairs count as one instruction each).
Static scalarised total 143 - 6 + (2+4+4) = 147 including the
call. But the CIOS loop body (.LBB0_1, x8 += 8 until x8 = 32)
is 60 static instructions, 62 scalarised (its ldp/stp q0,q1
copy nets +2), executed 4 times, so the executed scalarised
count is 147 + 3 x 62 = **333 including the call**, not 147.
Correcting the v25 price of 180 to the executed 333 alone would
give score about 117.148 (recomputed 117.099417 at 180),
only 0.022 bits under the v25 claim 117.16 and priced below
executed cost. Ledger therefore
prices one Fr multiplication at **384 scalar instructions**
(call inside the price, argument pointers in overhead), a
margin of 51 over the executed scalarised count 333. Every Fr
use is repriced at 384 and included in sensitivity (ledger.md):
1 per leaf; midpoint exponentiation 469/block (0.172/leaf in
the preprocessing/per-block line, itemised total 18.073 < 18.6);
step-set construction 469 per coefficient, 16 x 2^20
coefficients at the redraw maximum (broadcast itemised
2^45.677 < 2^47 declared); stored/candidate regeneration
470 per event (469 exponentiation + 1 leaf, alias included);
degenerate fallback 1 by-1 multiplication inside the 2^20
fallback allowance. Sensitivity at 450/512/768 in ledger.md
includes all of these uses.

## Flag-safe canonical sequences

p limbs, zero and table bases register-resident across the block
loop; csel does not modify flags; a+b < 2p < 2^382 fits 6 limbs.
Subtraction a-b, 18: t=a-b (6 subs/sbcs, borrow is the select
flag), u=t+p (6 adds/adcs), select u iff borrow (6 csel).
Addition a+b, 18: s=a+b (6 adds/adcs), t=s-p (6 subs/sbcs),
select t iff no borrow (6 csel). Min of three, 24: two 6-limb
compare chains (borrow = a<b) each driving 6 csel. Beta^2 x, 24:
s=x+beta x (6 adds/adcs), t=p-s mod 2^384 (6 subs/sbcs, borrow
iff s>p), u=t+p (6 adds/adcs), select u iff borrow (6 csel);
exact beta^2 x in [0,p) for x>0, returns p for x=0 where
min{xR,beta xR,beta^2 xR}=xR=0 is unaffected. Simulated including
x=0 in verify_fp.py and experiment.py.

## Ledger (v46-cheon; routing mechanism in routing.md, full ledger in ledger.md)

Comb assembly 9M+2S = 4213 (two separate batch inversions, 3M
each for d1 then d2 -- d2 depends on x01, so the denominators
cannot share one batch; zero denominators replaced by
placeholder 1 in their batch slot, leaf flagged for fallback;
lambda1 1M, lambda1^2 1S, y01 1M, lambda2 1M, lambda2^2 1S;
two per-block Fermat inversions, 2 x 608 kernel calls
= 0.444/leaf in the preprocessing/per-block line). Comb-table
construction is Jacobian mixed addition (7M+4S) plus batch
Z-inversion and affine conversion (7 kernel ops), about 19
kernel operations/entry all-in, priced 8000 instructions/entry
(itemised 7756: 7277 kernel + 252 canonical + 128 traffic +
57 call pointers + 32 loop + 10 slot store),
total 6 x 2^85 x 8000 = 2^100.55 instructions in preprocessing
(iterative affine addition cannot batch-invert its denominators:
each depends on the previous affine point). Fr montmul 384
scalar (executed scalarised count 333, above). Overhead 413
itemised exactly: base 318 (canonical add/sub 180, ten
18-instruction sequences; zero-denominator checks 12; digit-zero
checks 9; digit extraction 8; step-multiplier load 4;
batch-array traffic 59; call-interface argument pointers 36,
12 calls x 3; loop/batch addressing 6; slack 4) plus 95 for
operand traffic and bucket selection itemised in ledger.md
(canonical operand loads/stores 38, loop control over seven
passes 21, beta accumulator initialisation 8, comb/collision
bucket descriptor handling and selection 16, home slot
formation 12). GLV canonicalisation 153: beta x 105 via local
chunk tables (8 chunks 48x7+45 bits; 64-byte aligned padded
entries; largest table 2^48 entries = 2^54 bytes, 54-bit local
byte addressing, LD64B 64-byte aligned; extraction 22 +
address/LD64B 16 + accumulator adds 42 + canonical correction
25 via Q-table quotient estimate; the accumulator sum S of
canonical chunk residues satisfies S = beta*xR (mod p),
congruence with 0<=S<8p, correction subtracts q0*p; Q table
65536x8 bytes built in-run (at most 64 instructions/entry,
at most 2^22/node and 2^42 over all generators; q0 in 0..8
on reachable t at most 53256), q0*p 9-entry aligned table,
exactness in ledger.md, simulated in verify_fp.py), beta^2 x 24,
min 24. Key formation 11 (index 3, fingerprint 4,
ID/sentinel/record packing 4). Expected probing 21.4 (1.043
expected probes at the generous 16/probe itemised in routing.md
plus 4 insert = 20.68). Collision routing 168 expected (base touches 145: generator 11, 5 intermediate aggregator touches x17 including inbound loop control and bucket-base formation, 6 link transfers x6, home 10 including loop control, home priority check 3; plus publish allowance 12, dirty/EOF/stop 4, slack 7; 2069 worst-case path = 145 + 4 + 6 links x 320 full publish budget charged to one leaf) via the three-level aggregator tree always through the root in table-routing.md step 6, bounded routing queues under 2^80 bytes system-wide (bulk, four priority subfabrics admit/part/grant/reply in each direction, plus control; aggregator local under 2^48.8 bytes), EOF cap-drain propagation with done aggregation, regeneration channels alive past bulk EOF until TERM, as specified there. Comb routing 492 (3 fetches x 164 per digit in comb-routing.md step 5: base touches 128 including 3-instruction shard tag assembly and per-digit arrival-flag store, publish allowance 28, priority/ dirty/epoch checks 4, slack 4; 1412/digit worst case = 128 + 4 + 4 links x 320 full publish budget) via the R = 49,152 valid-root comb fabric (table field 0..5 only, stall-demand.md), bounded comb queues under 2^56 bytes, dirty-list age flush by record epochs (generator age 4 blocks; root/shard/response epoch=floor(records consumed/128), thresholds 65537/9/2097153 epochs; age chunks about 256/128/1024/256, publish 5.31/digit age regime, bound recomputed about 21.66/digit including charged head-only quiescence scan, declared 25.20/digit retained, invariant under inbound chunk size) plus quiescence minimum-size (128) head-only flush, serialised stall-wave eventual flush (no idle timeout, pinned 2^20 counted-demand threshold with 16-block demand rate limit plus accounted trigger |E|+|P|+|D| >= 2^20 counting wave-parked type-13 generators in P, 128-bit seqlock version, bounded handoffs, demand blocked/skipped-pending/rate-limited; stall-demand.md), regeneration buckets flushing immediately on separate channels with split credits by construction, and at most 8 GiB pipeline arena per generator. Routing mechanism (routing.md): no gate protocol; single-producer chunk channels (one named producer and consumer per channel), credit reserved at bucket activation against a cumulative mailbox (single debit), MPSC doorbell rings (atomic ldadd reservation, per-slot sequence flags, capacity exceeding 3x inbound channels, minimum 4), register 39/dispatch 68, one waiter/site, MPSC home ready ring, separate TERM slot, 72-byte sender and 40-byte receiver descriptors, about 2^66.000 channels (grant/reply leaf-up only at generators, exact originator topology) and 2^67.000 descriptor objects, doorbell plus descriptor bytes about 2^73.70, initialisation about 2^72.60 declared under 2^72.7 (sender 36/receiver 20, ring 3.5/entry, ledger.md). Home insert never waits on upstream credit (bounded admit/part outboxes, dedicated producer threads); regeneration records carry source/destination/type/part/tag with admission grant, 216-bit prefix + candidate-ID part payloads and full-key genuine-bit reply (alias continuation, proof.md step 7). 
Table zeroing 2.125 per
64-byte store (ST64B 1 + address advancement 1 + loop 0.125 at
16x unrolling): 2.125 x 2^120 instructions, 17.492/leaf over
expected opened leaves; preprocessing + per-block line
18.6/leaf (itemised under 18.08 including midpoint Fr
exponentiation 0.172, two batch Fermat inversions 0.444 and
comb construction amortised exactly 2^-16.411 instructions/leaf, entries/leaf 2^-29.377), absolute
preprocessing at most 2^110.15 units deterministic.

Per-leaf ledger: 4213 + 384 + 413 + 153 + 11 + 21.4 + 168 + 492
+ 18.6 = **5874 instructions/leaf**. Success model: cross-list
gated birthday in H, classes N_H=m/6, s(L)=1-exp(-L^2/(4 N_H)),
cap 6 sqrt(N_H), gate 0.3908, expected leaves cold 0.692658
sqrt(N_H) = 2^115.606, cold success 0.390752 before losses below
10^-6 (at least 0.39075 after). Independent baby/giant step sets
are load-bearing (shared set halves the exponent; proof.md).
Score = 115.606 + log2(5874/2000) + wave terms = **117.161**, claimed
**117.22** (margin 0.059). Canonical subtraction/addition/beta^2
x/Q-correction flag sequences use the carry-out identity proved
in ledger.md and simulated at flag level in experiment.py;
cset+cmp alternative +24/leaf (12 sequences) in sensitivity,
score 117.167.

Sensitivity (every use of a repriced primitive included;
ledger.md): M=S=390 gives 5951/leaf, score 117.179; M=S=402
gives 6083/leaf, score 117.211, under claim;
M=S=450 gives 6611/leaf, score 117.331, over claim, disclosed
(other M=S uses -- comb construction 19 ops/entry amortised,
two Fermat inversions/block, block starts, stage 2 S2(d)=(6*(B(d)+T(d))+6)*2^20+2*2^21.5, B=ceil(sqrt(d)), T=ceil(d/B) (<2^34 at d=2^20, <2^40 at d=2^31; every k2=j+Bt covered, <=2 duplicate matches same s'/wrong never/verify-continue-stop, baby compressed sort/lookup in allowance, proof step 8), capped fallbacks/regenerations -- included, negligible); Fr at the
executed 333 gives 117.148, at 450 gives 117.177, at 512 gives
117.192, at 768 gives 117.252 over claim disclosed (leaf +
midpoint 469/block + step-set/alias/regeneration uses);
comb routing depth-2 248/digit gives 6129/leaf, score 117.221933 unrounded (117.222 rounded), over claim, disclosed;
collision fanout 2^24 (routing 224) gives 117.174; combined
depth-2 comb fabric plus collision fanout 2^24 gives 117.235,
disclosed over the 117.22 claim; worst-case routing paths
in the expected ledger (collision 2069, comb 1412/digit) give
118.132, over claim, disclosed; doubling all routing gives
117.314, over claim, disclosed; probing 24/probe gives 117.163,
32/probe 117.165; a further +95 overhead gives 117.184;
canonical cset+cmp +24 gives 117.167; no GLV gives about
117.898; supplied compiled Fp at its executed count M=S=736
would give about 9757/leaf, score 117.893 (not priced; the
383 budget is the cited reference routine, above). Point ops: Jacobian doubling 3600 (2M+5S
itemised about 3025), complete addition 7000 (12M+4S=6128
kernel alone), scalar multiplication evaluation under 2^20 itemised
(582,064), width-8 comb tables explicitly prebuilt in
preprocessing at itemised 2,566,544 instructions, declared
under 2^21.5 per table (generators P0/A_d, shards S_i, root
P0/T; under 2^53.1 total), construction charged separately
from evaluation (proof.md step 3, ledger.md).
Worst-case probing at the generous 16/probe, probe cap 4096
(Chernoff union tail below 2^-4500, recomputed 2^-4522),
worst-case routing 2069 + 3x1412, regeneration bound 2^21
(components 1,248,960 = 2^20.252 including fallback and assembly-slot/mailbox allowance; genuine reply pair + STOP handoff extra under 6656, ledger.md) instructions
(admit + grant + two part records + reply pair at worst-case routing,
95-bit fingerprint expectation under 2^25) capped at 2^40 per
run, EOF/done/TERM cap-drain publish work under 2^74.5
instructions, and capped fallbacks give worst-case opened-run
work at most 2^123.99 units (recomputed 2^123.989). Collision
table sharded over 2^63 home leaves x 2^58 slots = 2^63
bytes/node; comb tables 6 x 2^85 entries x 128 bytes sharded
over 3x2^30 shard nodes x 2^63 bytes; active generators at
most 2^20, early-stop overshoot at most one wave W = 2^88 leaves (release gated on root join ack-total W and |P| = G, either order; wave-backpressure.md). Leaf ID
119 bits used of the 160-bit field (side 1 + block 98 +
offset 20), sentinel in slot word 0, fingerprint 95 bits
(key bits 121..215): slot widths 1+95+160=256 exactly.

## Verification evidence

verify_fp.py tries cc, gcc and clang in turn (deduplicated
by resolved path, 5 s compile/run timeouts) to compile
fp_mont.c exactly as supplied (native) and run edge pairs from
{0,1,2,3,2^64-1,2^64,2^192,p-3,p-2,p-1}, 20000 random canonical
pairs and 20000 near-p pairs, asserting exact equality
r = a*b*R^-1 mod p and r < p; if no compiler works (absent,
failing or timing out) it falls back to transliteration-only
and its method line says so (compiled-output mismatch stays
fatal). A limb-for-limb transliteration additionally asserts the pre-subtraction bound t < 2p and counts
t >= p cases (they occur). It also checks the beta-correction
Q-table interval property for all t and simulates the 48-bit
chunk tables, canonical correction, beta^2 x flag-safe sequence
(including x=0) and min exactly on edge and random canonical x.
verify_fr.py does the same for fr_mont.c (edge pairs from
{0,1,2,3,2^64-1,2^64,2^192,r-3,r-2,r-1}, 20000 random, 20000
near-r; exact equality out = a*b*R_r^-1 mod r and out < r;
transliteration bound t < 2r) and checks the comb-digit identity
on 5000 cases. In experiment.py (v46), the exact fp_mont.c/fr_mont.c
sources are embedded in the experiment payload itself and
SHA-256-asserted against KSHA and, when present, the archived
sibling files, so an isolated experiment run never reports
the kernel sources absent. Every run, isolated or in-package,
executes a limb-for-limb CIOS transliteration (identical
64-bit truncation, pre-subtraction t<2p resp. t<2r asserted,
final conditional subtraction) and tries cc/gcc/clang in
turn (deduplicated, deadline-capped: attempts only while experiment elapsed <7 s, compile timeout <=3 s, run <=2 s, inside the 20 s runner limit) to compile
and run the embedded exact C, on
25 edge pairs from {0,1,2,mod-2,mod-1}, 2000 random and
500 near-modulus canonical pairs per kernel, asserting exact
equality out=a*b*R^-1 mod p (resp. r) and canonical out<mod.
If every compiler is absent/fails/times out, that kernel
falls back to transliteration-only (already executed and
asserted); compiled-output mismatch (harness exit 3) is
fatal, not masked. Output mode is conditional: "exact-C+trans"
only if both kernels compiled+ran, "exact-C(partial)+trans"
if one did, "trans" if none; emb/hash/trans list both
kernels, exact lists the compiled subset (possibly empty). The archived C files are in the archive
and in submission.json evidence; their code is unchanged from
v42 except comments removed and indentation narrowed
(token-identical code). experiment.py does not subprocess-run verify_fp.py/verify_fr.py (20 s runner protocol; v44 captured run transliteration-only/protocol_error): one JSON object out, seed JSON in, deadline-capped compilers, and when the verify scripts are present their sources are SHA-256-asserted (vhash, 128-bit truncated); standalone verify runs remain evidence. Factorisation evidence: factor_r.py,
factor_results.json. Key-distribution evidence:
key_distribution.py, key_distribution_results.json, RESULTS.md
(including shard bits 58..120 and top index bit 120
measurements). experiment.py additionally checks the Jacobian
mixed-addition + batch Z-inversion comb construction including
x=0/1 exceptional entries, and recomputes the probe-cap
Chernoff exponent.
