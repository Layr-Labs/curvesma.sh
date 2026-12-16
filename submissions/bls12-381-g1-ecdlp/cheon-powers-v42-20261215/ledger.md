# Cost ledger, worst case, memory and sensitivities

Part of v42-cheon proof: kernel/canonical pricing, ledger,
preprocessing, sensitivities, worst case, memory, framing.
Routing: routing/comb/table/stall/slot-handoff; success:
proof-success.md.

## Cost ledger

Fp kernel: CIOS Montgomery multiplication, 6x64 limbs, R=2^384,
with final conditional subtraction (fp_mont.c, supplied from our
generic BLS package). The CIOS loop proper yields t<2p for
canonical inputs; the supplied C subtracts p conditionally so
the output is canonical, and verify_fp.py compiles and runs this
exact C on edge cases (0,1,p-2,p-1 pairs) plus 40000 random and
near-p canonical inputs, asserting exact equality
r=a*b*R^-1 mod p and r<p (a limb-for-limb transliteration also
asserts the pre-subtraction bound t<2p). Pricing basis: reference
budget, not a hand-assembly budget and not the compiled C in
this package. The supplied fp_mont.c -> fp_mont.s is correctness
evidence only, counted executed not static (v26 audit, same
correction as Fr below): non-directive, non-label lines in the
fe_montmul body of fp_mont.s (including prologue/spills, final
conditional subtraction and operand-less ret) give 220 static
instructions, 221 with the call, but the CIOS loop body
(.LBB0_1, x8 += 8 until x8 = 48) is 103 instructions executed
6 times, so the executed count is 221 + 5 x 103 = **736
including the call** (no NEON; scalar ldp/stp pairs count as
one each). The supplied looped C is not evidence for the priced
budget and is not priced; Sensitivity prices M=S=736. The
priced budget is M=S=383
for a fully-reducing reference multiply (final conditional
subtraction inside M), cited as in the generic package from
public plain-text sources only (no competitor or library code
copied, built or executed): in blst 0.3.13, mul_fp in
src/fields.h calls the AArch64 assembly routine mul_mont_384
(build/elf/mul_mont_384-armv8.S, generated from
src/asm/mul_mont_384-armv8.pl), exported as blst_fp_mul in
src/exports.c; blst's separate sqr_n_mul_mont_383 variant is
documented in src/sqrt.c as omitting full reductions at the ends
of squarings, which is precisely what distinguishes it from the
fully-reducing 384 routines such as mul_mont_384, the general Fp
multiply with canonical output for canonical inputs, which is
the operation priced here. Count method: plain-text count of
instruction lines in the published mul_mont_384 body, excluding
labels/directives/comments, including prologue/epilogue and ret,
plus one call instruction, gives about 371 including the call,
squaring routine about 314 by the same method, both under the
383 budget priced for both M and S; 383 is our priced budget
with that citation and method, not an exact verified blst count,
and Sensitivity prices M=S above the budget. No hand-assembly
saving is claimed (an earlier M=333/S=315 sketch used an
algebraically wrong carry sequence).

Fr kernel: CIOS Montgomery multiplication mod r, 4x64 limbs,
R_r=2^256, with final conditional subtraction (fr_mont.c).
Precondition canonical inputs in [0,r); loop proper yields
t<r+r^2/R_r<2r; final conditional subtraction canonicalises.
verify_fr.py compiles and runs the exact supplied C on edge
cases (0,1,r-2,r-1 pairs) plus 40000 random and near-r canonical
inputs, asserting exact equality out=a*b*R_r^-1 mod r and out<r,
with the transliteration asserting t<2r, and checks the
comb-digit identity of step 3. **Executed count (v26 fix: v25
priced a static line count, 180, below the executed count).**
Compiled AArch64 assembly (fr_mont.s, clang
--target=aarch64-linux-gnu -O2) contains 142 static
instructions in the fr_montmul body, 143 with the call — six
are NEON copy/zero instructions (movi v0.2d, stp q0,q0, two
ldp/stp q0,q1 pairs) and the analytic machine is scalar (no
SIMD). Scalarisation: zero store movi+stp q0,q0 (32 B) =
2 stp xzr,xzr (net 0); each 32 B copy ldp/stp q0,q1 =
2 scalar ldp + 2 scalar stp (net +2 per pair; scalar pairs
count as one instruction each). Static scalarised count
= 143 - 6 + (2+4+4) = 147 including the call. The CIOS loop
body (.LBB0_1, x8 += 8 until x8 = 32) is 60 static
instructions, 62 scalarised (its q-pair copy nets +2),
executed 4 times: executed scalarised count
= 147 + 3 x 62 = **333 including the call**. At 333 alone the
score would be 117.148 (per-leaf 5783), only 0.022 bits under
the v25 claim 117.16 with price below executed cost; the ledger prices one Fr multiplication at **384
scalar instructions** (call inside the price; argument-pointer
formation in overhead), margin 51 over executed 333.
Sensitivity prices 450/512/768 over every Fr use (below).

Flag-safe canonical sequences (p limbs, zero and table bases
held in registers across the block loop; csel does not modify
flags; a+b<2p<2^382 fits 6 limbs). Canonical subtraction a-b,
18: t=a-b (6 subs/sbcs, borrow-out is the select flag), u=t+p
(6 adds/adcs), select u iff borrow (6 csel). The adds/adcs chain
overwrites the borrow flag, so the select uses the following
carry-out identity, stated and proved: for a,b in [0,p) with
p<2^381, the carry-out of the 384-bit addition u=t+p equals the
borrow-out of t=a-b. Indeed if a>=b then borrow=0, t=a-b in
[0,p), u=t+p in [p,2p) with 2p<2^382, so no carry out of bit
383; if a<b then borrow=1, t=a-b+2^384, u=t+p wraps modulo
2^384 to a-b+p in (0,p) with carry-out 1. Hence the final
carry flag after the adds/adcs chain is exactly the original
borrow, and the csel chain selects u iff carry-out, giving
a-b mod p canonical in [0,p) with no extra cset/cmp. The same
identity covers every conditional-add sequence below: beta^2 x
(t=p-s with s in [0,2p): borrow iff s>p; u=t+p carry-out equals
that borrow by the same case split, since s<=p gives t=p-s in
[0,p), u in [p,2p), and s>p gives t=2^384-(s-p), u wraps to
2p-s in (0,p)) and the Q-table correction (S-q0*p in (-p,p):
borrow iff S<q0*p; conditional add of p has carry-out equal to
that borrow). Canonical addition needs no identity: its select
flag is the borrow of the final subs/sbcs chain, read directly
by csel. experiment.py simulates the exact AArch64 flag
semantics (adds/adcs/sbcs carry chains over 6 limbs) for the
subtraction, addition, beta^2 x and Q-correction sequences on
edge cases (0, 1, p-2, p-1, x=0) and random canonical inputs,
asserting carry-out equals original borrow and the selected
result is canonical; Sensitivity prices the alternative
cset+cmp-per-sequence fix at +24/leaf (12 sequences: the ten assembly sequences plus beta^2 x and the Q-table correction; min compares already pay their compare chains). Canonical addition
a+b, 18: s=a+b (6 adds/adcs), t=s-p (6 subs/sbcs), select t iff
no borrow (6 csel). Min of three, 24: two 6-limb compare chains
(borrow=a<b) each driving 6 csel. Beta^2 x, 24, flag-safe
including x=0: s=x+beta x (6 adds/adcs); t=p-s mod 2^384
(6 subs/sbcs, borrow iff s>p); u=t+p (6 adds/adcs); select u iff
borrow (6 csel). For x>0 this is exactly beta^2 x=-x-beta x mod p
in [0,p); for x=0 it returns p, which cannot affect the key
since min{xR,beta xR,beta^2 xR} then selects xR=0. verify_fp.py
and experiment.py simulate this exact sequence including x=0.
Beta x via local chunk tables, 105: canonical xR<p<2^381 split
into 8 chunks of widths 48x7+45 at offsets 0,48,...,336.
table_i[c]=(beta*c*2^offset_i) mod p, canonical, in 64-byte
padded entries; largest table 2^48 entries x 64 bytes = 2^54
bytes, byte address chunk<<6 is 54 bits, local to a generator
node; eight tables total 2^57 bytes per generator node,
replicated on at most 2^20 generator nodes for 2^77 bytes total,
negligible against the collision table. Entries 64-byte
aligned, LD64B loads aligned; tables reside in
FEAT_LS64-accessible memory in the analytic machine, the same
assumption as ST64B zeroing, disclosed in Heuristics. Built
in-run on each generator node by iterative canonical addition of
beta*2^offset_i (at most 40 instructions/entry including the
64-byte store, which also writes zero padding); total
construction over all generator nodes under 2^77 instructions,
charged in preprocessing. Lookup: chunk extraction 22 (first
chunk AND 1; each other 48-bit chunk spans limb boundaries,
2 UBFX + ORR = 3, x7), address composition + LD64B 2 per chunk
= 16, accumulator adds 42 (seven adds of 6 limb adds/adcs; the
accumulator initialisation from the first chunk entry — load,
zero/clear of the remaining limbs, store — is charged in
overhead, Cost ledger; sum S<8p<2^384 fits 6 limbs), canonical
correction 25. Exactness, stated precisely: each table entry is
the canonical residue (beta*c_i*2^offset_i) mod p, so the
accumulator sum S satisfies S = beta*xR (mod p) — congruence,
not integer equality — with 0<=S<8p, and the Q-table correction
below subtracts q0*p to give the canonical representative.
Correction: t=S>>368 (1); q0=Q[t] from a local Q table
(address+load 2); load q0*p from a 9-entry 64-byte-padded table
(address+LD64B 2); subtract (6 subs/sbcs); conditional add of p
if borrowed (6 adds/adcs + 6 csel + flag 1); total 25 with
slack. Q table 65536 entries x 8 bytes (512 KiB per generator,
built in-run in preprocessing, Q[t]=floor(((t+1)*2^368-1)/p)
by incremental remainder update -- add 2^368, compare and
conditionally subtract p, q0 taking only values 0..8 -- at
at most 64 instructions/entry, so at most 65536 x 64 =
2^22 instructions per node and at most 2^42 over all 2^20
generators exactly as bounded, inside the preprocessing
allowances below; the 9-entry q0*p table is built by 8
canonical additions in the same pass); q0 in 0..8 on every
reachable input (S<8p gives t=S>>368 at most 53256, and
Q[53256]=8; Q[t]=9 only for unreachable t above that,
checked in experiment.py); since the
t-interval width 2^368 is below p, q0 is floor(S/p) or one more,
so S-q0*p in (-p,p) and the conditional add gives the canonical
representative of beta xR mod p. verify_fp.py checks the Q
interval property for all t and simulates the chunk tables and
correction exactly on edge and random canonical x. GLV canonicalisation priced 153/leaf,
itemised exactly: beta x 105 + beta^2 x 24 + min 24. (The final
x itself is canonicalised by the assembly subtraction sequence
charged in overhead, before beta x is formed.)

Overhead priced 413/leaf, itemised exactly. Base 318 as in
v1-cheon: canonical add/sub sequences in assembly 180
(denominators 2x18, numerators 2x18, x01 formation 2x18, y01
formation 2x18, final x formation 2x18); zero-denominator
checks 12 (OR-reduce of denominator limbs 5 orr +
compare/branch 1, per denominator); digit-zero checks 9
(3 per digit); digit extraction from eR_r 8; step-multiplier
load and addressing 4; batch-array memory traffic 59 (comb
response point slot stores 18, assembly point loads 15 —
digit-2 y is stored but not loaded, since only final x is
needed — denominator/numerator array stores 12, x01/y01 stores
6, x01/y01 loads 6, eR_r load 2; kernel-internal operand loads
and prefix-product stores are inside M and not counted again);
kernel call-interface argument-pointer formation 36 (12 kernel
calls/leaf: two batch inversions 6, lambda1, lambda1^2, y01,
lambda2, lambda2^2, Fr multiplication 1; three argument
pointers formed/incremented per call, call instruction inside
the kernel prices); loop control and batch addressing 6; slack
4. Additional 95/leaf for operand traffic and bucket selection
that v1-cheon left inside those lines, itemised: (a) canonical
add/sub operand loads/stores 38 — the ten 18-instruction
sequences operate on batch-array operands, not purely
register-resident values across the seven passes; charged at
an average 3.8 load/store instructions per sequence beyond the
batch-array traffic line (operands partly register-resident
within a pass); (b) loop control for the seven block passes 21
— formation, first batch prefix, first batch backward,
lambda1/x01/y01, second batch prefix/backward, lambda2/final-x
plus GLV/key, routing append: 3 per pass (pointer increment,
end compare, branch) beyond the 6 already charged; (c) beta
accumulator initialisation 8 — first chunk entry load into the
accumulator, clearing/zeroing, and store-back, not in the
105-instruction beta x line; (d) comb/collision bucket
descriptor handling and bucket selection 16 — per comb fetch
(3 x 4: root-bucket index formation from the comb address,
descriptor/cursor load, cursor store-back, full/flush check
beyond the per-digit routing table) plus collision bucket
selection at the generator (4: next-hop chunk extraction,
descriptor/cursor load and store-back, full check); (e) home
slot formation 12 — at the home node, forming the 32-byte slot
record from the routed record (sentinel/fingerprint split
across words, ID field copy, operand loads/stores) beyond the
4-instruction insert and the 10-instruction home routing touch
(table-routing.md step 6 table).
38+21+8+16+12 = 95; 318+95 = 413. Key formation 11/leaf,
itemised: table-index extraction from canonical key limbs 3,
fingerprint extraction (bits 121..215, shift/or across limbs)
4, leaf-ID/sentinel/slot-record packing 4 (generator side; home
slot formation is item (e) above).

Point-operation prices (comb construction block starts, stage 2,
regeneration, degenerate fallback; all field operations
canonical, kernel M=S=383, canonical add/subtract 18): Jacobian
doubling priced 3600 instructions (formula 2M+5S = 2681 kernel
instructions, canonical formations about 14 sequences x 18
= 252, operand traffic and call-interface pointers 7 calls x 6
= 42, loop/slack; itemised about 3025, under 3600); complete
Jacobian-Jacobian addition priced 7000 instructions (formula
12M+4S = 6128 kernel instructions alone — v2-cheon priced this
at 6000, below its own kernel count — plus canonical formations
about 16 sequences x 18 = 288, operand traffic and call
pointers 16 x 6 = 96, exceptional-input checks; itemised about
6560, under 7000); Fermat inversion 608 kernel calls =
232,864. **Width-8 fixed-base comb, evaluation and table
construction priced separately.** Table for a non-identity
base Base of order r (P0, A_d after the s^d=1 branch, T
after s=0 is excluded, step bases S_i; proof.md steps 1, 3):
entry[x] = [sum_{i=0..7} bit_i(x) 2^(32i)] Base for x in
0..255, stored Jacobian in 192-byte slots (3 x 48-byte
coordinates + 48 padding), 49,152 bytes per table; entry 0 is
the identity sentinel (0,1,0). Construction at the priced
route: column bases C_i=[2^(32i)]Base by 7 x 32 = 224
Jacobian doublings x 3600 = 806,400 (C_0 is Base embedded
with Z=1; every C_i is non-identity of order r, so y != 0 and
doubling is non-exceptional); the 8 singleton entries are
copies of C_i; the remaining 247 entries by
entry[x] = entry[x without low bit] + C_{low bit} at the
complete Jacobian-Jacobian price 247 x 7000 = 1,729,000
(summand scalars are distinct and sum to under 2^225 < r, so
neither equality nor opposition occurs; the complete formula
is priced regardless); operand/table traffic, call pointers
and loop control 471 operations x 64 = 30,144; copies and
sentinel 1,000. **Itemised construction 2,566,544
instructions per table, declared under 2^21.5.** No affine
conversion of table entries is needed or charged (entries
stay Jacobian). Tables held: generators 2 each (P0, A_d),
shards 1 each (their S_i), root 2 (P0, T):
3x2^30 + 2x2^20 + 2 tables, construction under 2^53.1
instructions in total, charged in preprocessing below.
Evaluation of one scalar multiplication with a prebuilt
table: 32 columns, accumulator doubled 32 times and the
selected entry added per column (zero pattern skips the
addition; zero scalar returns the identity sentinel with no
inversion): 32 doublings x 3600 + 32 additions x 7000
= 339,200, plus one affine conversion (Fermat inversion
232,864 + 4 kernel operations and formations), plus pattern
extraction/table loads/loop/copy overhead, itemised under
582,064 in total, **declared at most 2^20 instructions per
multiplication for evaluation only**. Table construction is
not inside that bound and the bound does not claim to cover
it; v16's wording conflating the two (ops plus table
exceeding 2^20, priced construction exceeding its 2^21/table
declaration) is corrected by the separate declarations
above. Every bound fed by these prices (block starts under
2^88 total at the evaluation bound, stage 2 under 2^34,
fallback cap 2^40 x 2^20, regeneration 2^21 per leaf
(2^22 per prefix-match event), width-8
construction under 2^53.1 in preprocessing) holds at these
prices. Per-block batch-inversion Fermat inversions: two per block
(step 4, one per denominator batch), 2 x 232,864/2^20
= 0.444/leaf (2 x 608 kernel calls per block; the 6M/leaf
batch-inversion component of assembly is the prefix/backward
multiplications of the two batches, and the Fermat term is in
the preprocessing/per-block line — see amortisation below;
total batch inversion cost per leaf is 6M + 0.444 instructions
of Fermat work, not 6M alone).

Per leaf:

| Item | Instructions |
|---|---:|
| Comb assembly 9M+2S (M=S=383) | 4213 |
| Fr Montgomery multiplication (static scalarised 147; loop 62/iter x4; executed 333 incl. call; priced) | 384 |
| Overhead (itemised above, incl. +95 operand/bucket traffic) | 413 |
| GLV canonicalisation (beta x 105 + beta^2 x 24 + min 24) | 153 |
| Key formation (itemised above) | 11 |
| Collision-table probe/insert, expected (16/probe) | 21.4 |
| Collision routing, aggregator tree always through root (base touches 145 incl. home priority check 3 + publish allowance 12 + dirty/EOF/stop 4 + slack 7, routing.md) | 168 |
| Comb routing, 3 fetches x 164 (base 128 + publish allowance 28 + priority/dirty/epoch 4 + slack 4 per digit, routing.md) | 492 |
| Preprocessing + per-block amortised | 18.6 |
| **Total per leaf** | **5874** |

Comb publish bound, including dirty-list scan examinations
(routing.md rules (2)-(4), step 5): per-cause maxima are
full chunks 1.25/digit, quiescence chunks (at least 128,
three forwarder links) 7.50, record-epoch age 5.313,
generator window-full flush-all 5.00 and serialised stall
waves 1.563, declared 1.60 (16-block demand rate limit plus
accounted trigger |E|+|P|+|D| >= 2^20 -- exhausted tail
0.781, wave-parked P 0.391 at most 2^44+1 parked waves per
generation wave, demand 0.391 -- full R x 2^20 return flush
per accounted wave, stall-demand.md; one wave per 2^20
blocks would cost 6.25), summing to 20.63/digit
before scan cost. Head
examinations at 6 instructions each (head load, descriptor
cursor load, extract, compare, branch, next-head load) add:
successful quiescence examinations, each flushing at least
128 records on three links, 6 x 3/128 = 0.141/digit;
terminal quiescence examinations, cache-skipped repeats
excluded, at most inbound chunks + credit returns +
handoff events -- total comb chunks per digit on all four
links are at most 20.63/320 = 0.0645 by the per-cause bound,
so at most 2 x 0.0645 terminal examinations per digit plus
negligible handoffs, 0.773/digit; window-full flush-all
scan at most R = 49,152 dirty buckets per block issued,
6R/(3 x 2^20 digits per block) = 0.094/digit; stall
flush-all scan of dirty buckets flushed per wave, at most
the stall chunk count, 6 x 1.563/320 = 0.029/digit; EOF
flush-all scan once per comb channel, negligible per digit
inside the EOF term. Scan total at most 1.04/digit, so the
publish bound recomputes to about **21.66/digit**; the
declared bound **25.20/digit** is retained conservatively
inside the 28/digit allowance in the 164/digit
comb routing charge; per-leaf total 5874, and
parked-wave cost is also charged explicitly in the score
recomputation (conservative double count, 0.000290 bits).
Age-tick terminal head checks (at most one per inbound
chunk, same chunk bound, at most 0.48/digit) are inside the
priority/dirty/epoch 4/digit line. In the worst case
(1412/digit) a scan examination is inside the full
320/chunk/link publish budget (dirty unlink 4 plus
ordering/recheck slack 16 itemised), so the worst figure is
unchanged. Trigger seqlock (reader spin <=4 then register, writer claim)/
gated-`ldadd`/`waves_completed_low` work is O(1) once per
trigger or wave, root E/P-bitmap/D-epoch-tag test/set with
running counts O(1) (no popcount; P bitmap zeroed once per
wave at wave-complete, charged in wave ledger)
per demand/type-13 record (at most once per 16 blocks per
generator), demand-point state checks O(1) once per
window-full episode, all inside stall accounting/slack
(stall-demand.md); the extra root-control handoff words
(128-bit version pair, completed-low), the E bitmap
(128 KiB each) and D epoch-tag array (8 MiB, zeroing charged in
initialisation below)
are state at one node, moving no bound. Counter widths:
trigger counter and seqlock version 128 bits (triggers
under 2^76.32, version increments under 2^77.32, never
wrap; writer stores `ver_reg + 1` twice per trigger),
`waves_completed_low` and event generations 64 bits (gated
`ldadd` bound, stall-demand.md), ring tail/head and slot
sequences 64 bits, chunk sequence 32 bits (at most 2
outstanding), demand payload field 96 bits (94-bit
blocks-issued count plus counted/final bits), cycle demand
count and E/P/D running counts 21 bits, D epoch tags 64 bits
(epoch initialised to 1, array zeroed at initialisation,
clear writes 0, 0 permanently absent, wrap zeroes array
and resets epoch to 1; initial E+D zeroing 282,880
instructions and wrap zeroing 278,528/wrap, at most 2^12
wraps under 2^30.1, inside init/stall slack), per-generator
blocks under 2^79.

Preprocessing amortisation, recomputed exactly: collision table
zeroing is 2.125 x 2^120 = 2^121.087 instructions; over expected
opened-run leaves 1.772415 sqrt(N_H)=2^116.962 this is 17.456
instructions/leaf. Per-block work: midpoint Fr exponentiation
469x384/2^20 = 0.172/leaf, two batch Fermat inversions 0.444/leaf, PRF
0.001/leaf. Other preprocessing (comb construction
2^100.55 instructions = 2^89.58 units, exactly 2^-16.411 instructions/leaf
amortised (entries/leaf 2^-29.377); step-set construction/broadcast under 2^47,
beta-table construction under 2^77, Q-table construction
(under 2^42 in total, above), seed/step-set broadcast under
2^47 declared, itemised under 2^45.677 at the 8-attempt-per-
side redraw maximum (headroom 1.328 bits, proof.md step 2),
generator-path replication only, no counter reset and a
start barrier (proof.md step 2), routing channel initialisation under 2^72.7
instructions -- channel count system-wide is about 2^66.000
(exact originator topology, every leg stated: collision bulk
2^20+2^32+2+2+2^32+2^63 (leaf-up generators only, aggregator
legs uniform, down to every home); priority admit and part
each 2^63+2^32+2+2+2^32+2^63 (leaf-up every leaf: done/stop/
demand and part originators; down to every leaf); priority
grant and reply each **2^20+2^32+2+2+2^32+2^63** (leaf-up
only at the 2^20 generator leaves, their originators --
admission resp. service thread; aggregator up legs uniform;
down to every home leaf, their sink); comb channels, with
R = 49,152 valid
roots and S = 2^16 shards per root, 2 classes x (generator->root
2^20 x R + root->shard R x S + shard->root R x S + root->generator
R x 2^20); control channels 2+2^32+2^63+R (collision tree plus
valid comb roots) and root-ack channels R; table values 6-7
have no channels at all, stall-demand.md), each channel has a
72-byte sender descriptor and a 40-byte receiver descriptor
(routing.md layouts), about 2^67.000 descriptor objects,
initialised sender **36** / receiver **20** per channel:
sender 9 word stores, remote pointer formation (chunk-buffer,
ring, generation, activity descriptor) 4 each (16), channel-id
formation 4, cursor/flags pack 2, dirty-link sentinel 2,
loop/slack 3; receiver 5 word stores, sender/activity remote
pointers 8, destination/state/thread pack 4, sequence init 2,
loop/slack 1. Together 56/channel, about 2^71.807, plus doorbell
ring slot-sequence initialisation at **3.5** instructions
per ring entry (sequence store 1, 24-byte entry-pointer
advance 1, sequence increment 1, loop control **0.25** at
8x unrolling -- 2 loop instructions per 8-entry iteration,
not 0.125 -- slack 0.25) over ring entries derived, not
asserted, from inbound channel counts per receiver class:
every ring in the topology: home leaves 2^63 x 6 rings x
capacity 4; level-1 aggregators: admit/part priority-up
rings 2^32 x 2 x capacity 2^33 (2^31 inbound each),
grant/reply priority-up rings capacity 2^22 at the one
generator-subtree aggregator (2^20 inbound each) and
capacity 4 at the other 2^32-1 (no inbound grant/reply
leaf-up channels there), 6 down-inbound rings x capacity 4
per aggregator, 1 bulk-up ring capacity 2^22 at the
generator-subtree aggregator and 4 elsewhere; level-2
aggregators 2 x (5 up rings
-- bulk plus four priority -- x capacity 2^33 for 2^31
inbound each, 6 down-inbound rings x capacity 4); root 5
up rings x capacity 8 (2 inbound each) plus the root-ack
ring capacity ring_cap(R); generator leaves 2^20 x 2 comb
response rings x capacity ring_cap(R); comb roots R x (2
request rings capacity ring_cap(2^20), 2 response rings
capacity ring_cap(S), 1 control ring capacity 4); shards
R x S x 2 request rings x capacity 4; about 2^68.000 entries in total (about
2^69.807 instructions; slot sequence words initialised to
slot index), plus 4 per ring to zero tail, head and event
generation over about 2^65.585 rings (6x2^63 + 11x2^32 + 22 + 6 + 2x2^20 + 5R + 2RS) (2^67.585), plus
non-descriptor state initialisation itemised per node: per
home leaf **24** instructions (pending bump counter =0 and
free-list head =1024 sentinel, 2 stores, no slot linking, admit and part outbox head/tail/generation 6,
demand slot state/blocks/generation 3, stop/done flags 2,
insert event and seen generations 2, base pointer formation
4, loop/slack 5), 2^67.585 over 2^63 leaves; per generator
4,226 instructions (130 for FIFO head/tail/generation,
free-list head/count, return-ring head/tail,
16 pipeline arrival counts, window generation, four extra start
generations (part start = its event-gen word), demand slot,
mailbox arrival/expectation and dirty-list head/tail
words, plus assembly
free-list linking 1024 slots x 4 instructions: state/
generation word store, next-free store, index increment,
loop branch), under 2^32.1 total; per aggregator, comb root and shard 64 instructions
(done/stop/demand counters, dirty-list head/tail and record
epoch per forwarder thread, stall ack count/target/sequence,
handoff queue head/tail/generations, root-control trigger
counter/flags at the root), under 2^38 total. No pending
slot, outbox/FIFO record array, assembly slot or chunk
buffer is zeroed: counters/free lists/head-tail define valid
entries, records written before read. Activity init itemised (table-routing.md; leaf 162, generator 246, other <=234, +1 idle 10 slack). Init recomputed **2^72.60, declared <2^72.7**. Amortised: 2^72.60 over expected opened leaves 2^116.962 is under 2^-44 instructions/leaf, and 2^72.7/2000 is under 2^61.7 preprocessing units against
the 2^110.15 preprocessing bound dominated by zeroing, so
neither the per-leaf ledger nor the preprocessing bound
moves. Descriptor bytes system-wide are about
2^66.000 x 112 = 2^72.807 bytes and doorbell ring bytes about
2^72.585, together about 2^73.70, inside the queue and
peak-memory bounds below. Producer retained records are
one slot per producer thread,
packed at most 136 bytes (32-byte header + record at most
104 bytes; broadcast header/cursor only, payload in the
accounted inbound/filling chunk buffer with credit withheld
at the level-1 fanout, no source-table re-read, routing.md), charged at 136 bytes per channel in the queue
total as an upper bound (producer threads at most channels)
packed=accounted; home outboxes 2x64/leaf, comb-root handoff
queues are 2 x 4 entries per valid root, demand slots 32 B
per generator, root E bitmap 128 KiB and D epoch-tag array
8 MiB at full size (epoch initialised to 1, array zeroed at
initialisation, clear writes 0, wrap zeroes and resets to
1), per-leaf ring/outbox head/tail/generation and
stop/done/sequence state 216 B per leaf, non-leaf ring
head/tail words and generator FIFOs/assembly slots are all
included likewise (queue total about 2^79.927 bytes incl.
activity/executor allowance 5,328 B/leaf, under
2^80; leaf-local totals recounted per kind in
table-routing.md: non-generator 81,720 B, generator
632,344 B plus comb buffers/arena/beta/step-set/width-8
tables stated separately there);
home pending-regeneration tables (2^79 bytes system-wide)
are counted in peak memory below, not in the routing queue
total, and are not double-counted.
PRF setup) amortises to under 0.01/leaf.
Itemised total under 18.08/leaf; the ledger line is rounded up
to 18.6/leaf. Absolute opened-run preprocessing, defined as
work before leaf generation (zeroing 2^121.087 instructions
= 2^110.122 units at C=2000, comb construction 2^89.58 units,
beta-table construction 2^77 instructions = 2^66.03 units,
step-set broadcast under 2^47 instructions, width-8 table
construction under 2^53.1 instructions, routing descriptor/ring/state
initialisation under 2^72.7 instructions = under 2^61.7 units,
Q-table/seed setup negligible; sum dominated by zeroing,
log2 total under 110.13), is at most
2^110.15 units deterministic, included in the total; per-block
midpoint/Fermat work is run work, amortised in the ledger line
above, not preprocessing. Every separately declared bound in this package
(preprocessing, peak memory, worst case) is stated to hold
exactly as written, with deterministic vs expected labelled:
preprocessing and worst case are deterministic bounds, the
headline score and probing/routing path lengths are expected
figures under the stated heuristics.

Expected total work:

  E[work] = 2^115.606 leaves x 5874 / 2000
          = 2^117.161 units <= 2^117.22 (claimed, margin 0.059 bits,
            245 instructions/leaf (245.56 unrounded) of headroom)
General n: W(n) in proof.md (d=d(n) in [2^20,2^31], fixed
preprocessing P + 5856.544/leaf variable + wave/stage-2 terms;
W(2^20)=2^117.160915, W(2^31)=2^111.839, no claim n<2^20).

Sensitivity (one change at a time; experiment.py recomputes;
every use of a repriced primitive included): M=S=390
gives 5951/leaf, score 117.179, still under the claim;
M=S=402 gives 6083/leaf, score 117.211, under the claim,
disclosed (the cited plain-text blst counts, mul about 371
including call and sqr about 314, are under the 383 budget;
the supplied looped C at executed 736 is not the priced
routine, above); M=S=450 gives
6611/leaf, score 117.331, over the claim and disclosed as such.
The M=S deltas above are the 11 assembly operations per leaf;
every other M=S use is included and negligible at these deltas:
comb construction (19 kernel operations/entry, amortised exactly
2^-16.411 instructions/leaf, entries/leaf 2^-29.377), the two per-block Fermat inversions
(1216 kernel calls/block, 0.0012 calls/leaf), block starts,
stage 2, fallbacks and regenerations (capped, steps 4/7/8).
Fr multiplication repriced over **every** use -- 1/leaf in the
ledger line; midpoint exponentiation 469/block in the
preprocessing/per-block line (469/2^20 = 0.000447 calls/leaf,
0.172/leaf at 384, itemised preprocessing total 18.073 < 18.6
so the 18.6 line still covers it); step-set construction
469/coefficient x 16 x 2^20 coefficients at the redraw maximum
in preprocessing (broadcast itemised 2^45.677 < 2^47 declared,
amortised under 2^-70/leaf); stored/candidate regeneration and
alias second regeneration 470 Fr/event (expected alias extra
under 2^40.442 instructions opened, below; capped events
2^40 x 2^22 worst case); degenerate fallback 1 Fr inside the
2^20 allowance -- gives: at the executed 333, score 117.148;
at 450, 117.177 (delta 66.03/leaf); at 512, 117.192 (delta
128.06/leaf); at 768, 117.252, over the claim, disclosed
(delta 384.17/leaf). Comb routing at 248/digit (depth-2 fabric over the
R = 49,152 valid roots: one extra aggregator touch pair 42,
DMA 32 and publish allowance 11 per digit at the routing.md
itemised rates, +85/digit) gives 6129/leaf, score 117.221933
unrounded (117.222 rounded), over the claim, disclosed;
collision routing at fanout 2^24 (224 expected, +56: two extra
touches/traversals plus publish allowance) gives
117.174; **combined fanout sensitivity**: depth-2 comb fabric
and collision fanout 2^24 together (+311/leaf) give 6185/leaf,
score 117.235, disclosed over the 117.22 claim -- the claim
basis is the stated fanout (collision 2^31, comb R = 49,152 valid roots),
and a reviewer requiring both deeper fabrics simultaneously
would price this design at the claim boundary. Worst-case
routing paths charged in the expected ledger (collision 2069,
comb 1412/digit, +5645/leaf, including the full 320-per-chunk-per-link
publish budget with register 39/dispatch 68 on every link charged to
single-record chunks) give 118.132, over the claim
and disclosed (single-record chunks on every link
are not the expected regime; expected chunk sizes and the
publish bound recomputed about 21.66/digit incl. scan,
declared 25.20/digit retained, routing.md).
**WFE stipulation + sensitivity:** analytic machine
(proof.md) is event-only WFE (monitored-granule store, no SEV;
no interrupt/timer/spurious wake); 64 B isolation means
pointer/sequence, ready and residue wakes occur,
residue charged first-setter per-push, exhaustive split
max 19<20 allowance (routing.md), dispatch itemised 63<=68
budget/publish 311 stand. One extra wake/dispatch (two/publish): hole publish 319
(<320 budget, worst unchanged), idle publish 325 (worst
1432/2099), both 117.161<117.22. Unbounded not claimed.
Doubling routing: 117.314, disclosed. Probing at 24/probe gives 117.163 and at
32/probe 117.165 (16/probe is already in the ledger). A further
+95/leaf of overhead/operand traffic on top of the current
itemisation gives 117.184. Canonical sequences repriced with
an explicit cset+cmp per sequence instead of the carry-out
identity (+24/leaf: twelve sequences at 2 instructions each --
ten assembly, beta^2 x, Q-table correction) give 117.167,
under the claim; the identity is nevertheless proved and
simulated (above) and is the claim basis. Doubling the
comb-construction entry price to 16000 instructions/entry
moves the score by under 10^-5 bits (amortisation arithmetic
in step 3). No GLV canonicalisation (classes m/2, save
135/leaf, leaves x sqrt(3)) gives about 117.898; kernel at the
supplied compiled executed count M=S=736 would give about
9757/leaf, score 117.893 (not priced; the cited reference
budget 383 is the claim basis, kernel section above).
Residual risks disclosed honestly: (i) the raw GLV-min key
low-bit joint distribution remains a heuristic supported by the
measured marginals/windows of the Key-distribution section,
not proved; failure would move shard balance/probing/routing
path length at second order, not success or correctness;
(ii) the fanout sensitivities above -- depth-2 comb fabric
alone (117.222), or fanout below 2^24 on the collision tree
combined with it (117.235), prices this design above its
claim, disclosed; (iii) M=S at about 406 or above, Fr at 768,
or doubled routing would exceed the claim, as stated. What
would have to be true to beat accepted 116.335493: per-leaf
at most about 3315 instructions at the current leaf count
(assembly in about 5 Fp multiplications instead of 11, or
kernel M<=238), or leaf count x0.62 (effective d about 2.6x
larger, not supplied; or a single-list collision model with
coefficient at least 0.65 instead of cross-list 1/4, for which
no construction is known -- baby/giant types are inherent to
the Cheon reduction), or an additive H-preserving leaf walk
replacing comb assembly (the character-sieve obstruction is
quantified in our design notes: keeping additive leaves in H
costs a character test per candidate with budget under 0.005
instructions/candidate to match this design, and no
per-candidate arithmetic fits). None is claimed.

Truncated-prefix alias handling (proof.md step 7,
proof-success.md): a prefix match regenerates the candidate
leaf as well and compares full canonical keys; only full-key
equality stops, an alias continues probing after the matched
slot with zero success loss. Per-alias extra cost, itemised
generously at worst-case routing prices: Fr exponentiation
469x384 = 180,096; comb fetches 3x1412 = 3,852; assembly 4213;
overhead 413; GLV 153; Fr 384; key formation 11; mailbox/
assembly-slot/return-handoff allowance 512 (handoff 155<=160 itemised, slot-handoff.md); candidate-ID extraction from part
copies plus full-key (upper-bit) compare 64; degenerate-
fallback allowance 2^20. Total 1,238,658, under 2^20.240,
declared at most **2^21 instructions per alias** (the same
declared bound as a whole first regeneration, which also
carries the five/six routing records the alias does not repeat);
a whole prefix-match event is at most 2^22. Expected alias
events: 2^16.272 (about 79,131) encountered before the genuine
stop in an opened run, and at most the 2^19.442 (about
712,264) alias pairs present at the cap L = 6 sqrt(N_H) under
the uniform-prefix heuristic (BG 2^-216 at B = G = 3 sqrt(N_H);
proof-success.md derives both). Charging the cruder cap-pairs
bound, expected extra work is under 712,264 x 2^21 = 2^40.442
instructions in an opened run, under 2^28.121 units cold
(x gate 0.3908, /2000), a relative addition under 2^-88 to
the recomputed 2^117.161 expected work. Per-leaf total 5874,
recomputed score 117.160915, claim 117.22 with margin 0.059085
bits (245 instructions/leaf headroom) already include the Fr
repricing in every alias/regeneration term above. Worst case:
alias events are a subset of fingerprint-triggered
regeneration events, capped at 2^40 per run at at most 2^22
instructions per event, added work at most 2^62 instructions,
negligible against the worst-case bound below. No extra
memory: candidate ID halves ride in spare part-payload bits
and the existing part record copies, the stored key upper
bits use the existing 32-byte reply scratch, and the mailbox
slot is reused sequentially.

## Collision-to-recovery handoff (both leaf IDs to root/stage 2)

v26 fix: in v25 the genuine reply carried only a genuine bit and
the STOP record one 119-bit ID, so step 8 at the root had no
mechanism supplying both leaf IDs. Now both IDs are delivered
end to end on existing channels; no new channel, record size or
slot layout. All records are the existing 48-byte priority
records (220-bit payload, routing.md). Payload layout for the
genuine reply pair (type 3, parts 0/1), the STOP pair (type 5,
parts 0/1) and the downward control-STOP pair (type 6, parts
0/1) is identical: bit 0 = 1 (genuine/verified), bits 1..119 =
leaf ID (part 0: stored leaf, part 1: candidate leaf; each ID
side 1 + block 98 + offset 20 = 119 bits), bits 120..182 = home
leaf address (63 bits), bits 183..214 = tag echo (32 bits),
bits 215..219 zero. A non-genuine reply is unchanged: one
type-3 part-0 record, bit 0 = 0, rest zero, so alias/false-match
cost and continuation are exactly as before. The two IDs are
all the collision state step 8 needs: side/block/offset of each
leaf, with midpoints regenerated from the run seed by the
specified PRF domains and deltas from the broadcast step sets;
full-key equality was already verified in step 7, and each of
the six k0 candidates is verified by [s]P0 = T, so no key,
prefix or point need be carried.

Route, exactly: (1) The regeneration service thread, which
holds the stored ID in its assembly slot and extracts the
candidate ID from the part-record copies, appends both reply
parts (either order on the wire is accepted; it appends part 0
then part 1) on the existing reply subfabric to the home,
holding the assembly slot, service-FIFO head and mailbox
expectation until both appends complete (credit wait retains
the head record as in routing.md; second record packed from
still-held slot fields). Then mailbox reset, head advance,
slot return. (2) Home insert validates each part
(tag matches the pending slot, home field equals its own
address, spare bits zero; part 1 candidate ID equals pending
bytes 43..57; part 0 stored side differs from candidate side),
sets flag bit 5 (stored held) resp. bit 6 (candidate confirmed)
in pending byte 7, writes the stored ID into pending bytes
16..30 (the key-prefix field, dead once genuine; candidate ID
stays in bytes 43..57), state 5 = genuine-collecting. The
pending slot is not freed, and probing does not resume, until
both flags are set; then home enqueues the STOP pair
consecutively into its bounded admit outbox (if full, it waits
retaining the pair in the pending slot, flags both set) and
only then frees the pending slot. Bounded storage: one pending
slot (64 B, already counted) per collecting pair, at most 1024
per home as before. (3) The STOP pair travels the existing
admit subfabric upward (destination sentinel, source = home,
tag echoed). Each aggregator keeps bounded dedup state (winning
home 63 + tag 32 + part mask 2 + closed 1 bits, two words,
under 2^68 bytes system-wide, absorbed in peak memory): the
first STOP part seen in its subtree establishes the winning
(home, tag), is forwarded, and sets its mask bit; the matching
second part (same home/tag, other part) is forwarded and
closes the state; every other STOP part -- duplicate of a
forwarded part, part of a later pair, or part after close --
is dropped idempotently with no state change. A mismatched
pair cannot be assembled: a home enqueues its pair
consecutively and the per-source path is FIFO, so both parts
of an earlier pair from that home precede any later pair
(including after 22-bit tag-sequence wrap) at every aggregator.
(4) The root admit forwarder applies the same dedup and writes
the winning pair into the root-control handoff words: six
payload words (stored ID words 0..1, candidate ID words 2..3,
home word 4, tag+mask word 5) plus the STOP flag word, sole
writer as before; payload stores first, mask bits set per part,
and the STOP flag release-store, generation ldadd and dispatch
only when mask = 3 (both parts arrived). A partial pair never
sets the flag, never broadcasts STOP and never enters stage 2.
(5) Root control, on dispatch, acquire-loads the STOP flag before
the six words, validates mask = 3, both IDs < 2^119, opposite
sides, spare bits zero, copies the 48-byte payload to its
bounded root-local stage-2 buffer, latches stage-2 entry
(exactly once; later duplicate STOP parts are dropped by the
closed dedup state and cannot re-enter stage 2), broadcasts
the control-STOP pair downward (leaves stop on the first part
seen; the second part is idempotent and fills the second ID
word of the leaf stop payload), and only then runs step 8
from the delivered IDs. No ack record is needed: channels are
exactly-once as specified, duplicate STOP/control-STOP parts
are idempotent drops, and the STOP broadcast plus stage-2
latch is the acknowledgement-equivalent. A duplicate or stale
genuine reply part at a home (impossible under exactly-once
delivery) is the existing fail-stop abort before mutation.

Failure/abandonment interaction: if another pair wins, this
pair is dropped at the first aggregator where it loses; the
winning pair supplies stage 2, so no ID is lost. STOP/TERM
abandonment drops queued regeneration work but never a STOP
pair already enqueued on the admit subfabric (dispatch is by
type; regeneration/priority channels never EOF before TERM);
TERM (done aggregation) does not discard an in-flight STOP
pair, root priority remains STOP > TERM, and if the mask
completes after TERM broadcast the verified collision still
enters stage 2. The s^d = 1 branch (k0 = 0) and s = 0 use no
handoff. If a part never arrives (channel fault, outside the
exactly-once model) the run fail-stop aborts with no stage-2
entry on a partial pair; no success loss is charged beyond
that fault model, as for every other exactly-once channel.

Cost, itemised one-time per genuine pair, charged in expected
and worst case: service pack second reply 24 + reply routing
worst 2069 + home validate/store/enqueue 80 + STOP pair routing
2 x 2069 (first STOP record already existed in v25; counted
here in full) + aggregator dedup 3 hops x 48 + root write/read/
validate/latch 96 = 6551, declared at most **6656 instructions
per genuine pair** excluding the downward broadcast; the extra
control-STOP record per node at most doubles the one-time STOP
broadcast, under 2^71.9 instructions, inside the existing
2^74.5 cap-drain allowance and the wave ledger below. Expected:
at most one winning pair is needed and genuine pairs before
the broadcast are regeneration events already capped at 2^40
x 2^22 worst case (extra handoff under 2^52 there); expected
extra work is under 6656 + 2^71.9 instructions total, under
2^-44 relative to claimed work, so per-leaf 5874, recomputed
117.160915 and claim 117.22 are unchanged at stated precision,
and the worst-case bound 2^123.99 (recomputed 2^123.989)
absorbs it. Genuine regeneration total: 1,248,960 (stored) +
1,238,658 (candidate) + 6656 handoff < 2^22, as declared.
experiment.py executes this handoff end to end (reply parts
out of order, home collection, STOP dedup with duplicate and
losing pairs, root mask/words, duplicate STOP idempotent,
stage-2 inputs assembled from delivered payloads only) and the
toy recovery recovers s from delivered IDs, not retained
collision state.

## Worst case

Deterministic worst-case opened-run bound, itemised. Probing is
capped at 4096 probes per insertion at the same generous
16 instructions/probe as the expected ledger (step 6), plus
the 4-instruction insert; exceeding the cap aborts the run.
Abort probability under the random-hashing heuristic
(supported by the measured probing statistics above):
displacement above 4096 at maximum load factor 0.206 requires
some interval of 4096 consecutive slots to receive at least
4096 keys, against a mean of 844 keys per such interval at cap
leaf counts. The Chernoff bound
P(X>=k) <= exp(-mu*((k/mu)ln(k/mu)-k/mu+1)) with k=4096,
mu=844 gives probability at most 2^-4642 per interval, union
over all 2^121 intervals below 2^-4500 per run (recomputed
2^-4522; experiment.py recomputes the exponent), negligible
against the success margin. (v1-cheon stated 2^-9000/2^-8800
here, double-counting the exponent; corrected.)
Collision routing is charged at the worst-case path 2069/leaf and comb routing at 1412/digit (routing.md/comb-routing.md itemisations): base touches plus dirty/priority-epoch line plus the full publish budget of 320 equivalents per chunk per link charged to a single record on every link (6 collision links, 4 comb links), the publish budget including doorbell reservation/entry/sequence release, event-generation increment, dispatch 68 and register 39 on every chunk, credit return and producer dispatch, control/EOF/stop polling and ordering/recheck slack (itemised 311 including header/entry/credit/claim/cursor/w7/slot/counter DMA 16, budgeted 320). The expected-regime slack lines (collision 7, comb 4) are explicitly dropped from these worst derivations because their items are inside that publish budget charged at full 320 on every link; adding them would double-count (comb-routing.md step 5, table-routing.md step 6). Queues cannot grow (2-chunk credit windows reserved at bucket activation, doorbell ring capacity exceeding 3x inbound channels, minimum 4), steps 5-6.
Redraw waste: midpoints never
redraw (step 4), so there is no midpoint redraw term; step-set
redraws are construction work bounded in preprocessing at
the deterministic maximum (at most 8 attempts per side, 16
side-attempts: exponentiations 2^41.458, PRF 2^33.966,
sorting under 2^33, broadcast of the accepted sets only;
itemised construction/broadcast total under 2^45.677 against
2^47 declared, proof.md step 2; Fr at 384 throughout).
Degenerate-leaf fallbacks are capped at 2^40 per run at at most
2^20 instructions each (added work at most 2^60 instructions,
with the detection points charged in overhead for every leaf);
fingerprint-triggered regeneration events (including alias
second regenerations inside the same event) are capped at
2^40 per run at at most 2^22 instructions each (added work at
most 2^62 instructions);
EOF/done/TERM cap-drain publish work is under 2^74.5
instructions (routing.md; regeneration/priority channels never
EOF, TERM follows done aggregation); wave barrier work is at
most 2^81 instructions/wave over at most 1,769,906,445 waves
(wave-backpressure.md), under 2^111.722 instructions total,
and generated leaves never exceed the cap quota, all
negligible at this scale against the bound below. Worst-case per-leaf cost
is therefore the ledger with expected probing (21.4), expected
collision routing (168) and expected comb routing (492)
replaced by 4096x16+4 insert, 2069 and 3x1412 respectively:
5874-21.4-168-492+65540+2069+4236 = 77,037.6, at most 77,038
instructions/leaf, and worst-case opened-run work at the
6 sqrt(N_H) cap (2^118.721 leaves; hard per-generator quota
ceiling, step 4), including fixed
preprocessing (already over-counted by the per-leaf
preprocessing line at cap leaf counts), the
fallback/regeneration caps, cap drain and overshoot
(double-counted, step 6), is at
most 2^123.99 units (the per-leaf figure at cap leaves is
2^123.989; the bound is stated rounded up, and the additive
caps/drain/wave terms are each under 2^111.722 instructions,
moving the exponent by under 2^-19 relative).
This worst case
is dominated by the deliberately generous probe cap at the
generous 16/probe price; the claimed score is expected work,
matching gated frontier accounting. Worst-case figure stated
for readers who require it.

## Memory, advice, heuristics

Peak memory: 2^126-byte sharded collision table (2^63 home
leaves x 2^63 bytes) plus comb tables 2^94.585 bytes, beta chunk
tables 2^77 bytes over all generator nodes, routing queues
(channel double buffers including chunk headers, doorbell rings
and descriptors together about 2^73.70 bytes, home outboxes,
both fabrics) under 2^80 bytes system-wide, comb pipeline arenas at most 8 GiB per generator
(2^53 bytes system-wide, step 5), comb-construction pipeline
buffers under 512 MiB per shard node (under 2^61 bytes
system-wide), step sets 2^46 bytes over all generator nodes,
batch arrays under 2^50 bytes, pending-regeneration tables
(1024 slots per home node at about 64 bytes per slot,
2^79 bytes system-wide, step 7; peak total unaffected at
the stated precision),
width-8 comb tables (3x2^30 shard tables + 2x2^20 generator
tables + 2 root tables, 49,152 bytes each, under 2^46.1
bytes system-wide) and Q tables negligible, at most
2^126.01 bytes total (the additions multiply the table by
1+2^-31.4+smaller terms). Aggregator nodes hold no table,
under 2^48.8 bytes of buffers each (collision L1/L2, routing.md)
and under 2^38.8 bytes (comb roots); comb shard nodes hold 2^63 bytes of
table plus under 512 MiB of construction pipeline buffers.
Memory reported, not scored; accesses, routing, construction
and zeroing charged. Advice
0 bytes; all tables built in-run from public constants and the
run seed, construction charged (comb tables are not nonuniform
advice smuggled past the ledger: their 2^100.55 construction
instructions are in preprocessing, negligible amortised only
by the stated 2^85 << 2^116.96 arithmetic).
Heuristics: block-collision Poisson model derived above
(sumset size plus random-midpoint heuristic, simulation-checked
at toy scale with the actual block structure), kernel pricing at
a cited reference budget with supplied correctness evidence,
canonical-key low-bit uniformity supported by the measured
evidence on the H-restricted GLV-min key and its stated limits,
hashing/probing distribution, aggregator-tree and comb-fabric
routing on the analytic machine as specified (fanout 2^31
collision tree, R = 49,152 valid-root comb fabric, logical adjacency
disclosed), scalar AArch64 + FEAT_LS64 slot/table moves +
LSE atomics (`ldadd`/`swpal` acquire-release) for doorbell
tail, event generations, claim words, remote-pointer doorbell/credit/dispatch
operations charged as specified in routing.md (scalar
instructions plus header/entry/credit/claim/cursor/next/counter DMA 16 in
publish budget), claim-and-resume continuations charged
register 39/dispatch 68, one waiter/site, 64 B activity
descriptor, MPSC home ready ring, separate TERM slot,
credit coalescing (routing.md); no futex/OS park, no
timeout wait, no bounded-delay assumption (claim fairness
only; publish bound derived from work
counters and demand counting, comb-routing.md step 5),
single-producer channels with credit reserved at
activation, AES-128-CTR PRF output treated as uniform apart
from the negligible mod-m bias. No SIMD, no custom MMIO, no uncharged advice.

## Leaderboard framing

Accepted powers-of-tau score 116.335493 (Cheon), published
awaiting-review best 107.961664 via STNFS, both as recorded in
our package notes at preparation time and to be rechecked live
before any submission. This claim at 117.22 (recomputed 117.160915)
improves on our generic powers package (125.08, powers
unused) by about 8.0 bits, matching the theoretical Cheon
gain sqrt(d)=2^10 in leaf count net of the heavier per-leaf
comb assembly and routing; it does not beat the accepted
score (gap 0.88 bits) and does not reproduce STNFS. It is an
honest independent Cheon slot; v42 micro-step/exhaustive-residue fix (routing.md, dispatch 63<=68/publish 311/handoff 155; retains v40 ready-before-seq, v39 seqlock CLREX; earlier:
(width-8 construction itemised 2,566,544 under 2^21.5/table,
evaluation under 2^20 separately; redraw-maximum broadcast
2^45.677 itemised under 2^47 declared (Fr 384); s^d=1 (A_d=P0) direct
stage 2 (root P0/T tables only in that branch); assembly
end to end through channels/outboxes, mailbox full-word wait/expectation and reset-after-reply,
admission-space retained-buffer credit withheld, stale/duplicate/invalid
records fail-stop abort everywhere; broadcast fanout inside
the level-1 consume, source credit withheld, second-slot
bound executed, six copy passes/byte; pending pop-else-bump
allocation, assembly sentinel 1024/authoritative count;
counter widths modulo 2^64 incl. handoff/generation wrap;
leaf-local recount generator 632,344 B (incl. 128 B wave state, (retained 5 x 80,
mailbox expectation 8 B included, part-consumer start/
event-gen double-count removed) / non-generator 81,720 B (incl. 48 B wave state);
grant/reply topology
exact, channels about 2^66.000, init about 2^72.60, queues 2^79.927; wave W = 2^88, overshoot <=1 wave, barrier
<=2^81/wave, parked trigger |E|+|P|+|D|, P retained/cleared
only at ack-W-and-|P|=G root join (either order; join check
4G+16 under 2^22.001/wave inside barrier), parked waves
<=2^44+1/wave, added 0.000290 bits (wave-backpressure.md,
stall-demand.md); proof split, every file under 60 KB); no
not claimed.

## Appendix: experiment coverage (routing specification)

**Experiment coverage (exactly what experiment.py tests).** Packed records/descriptor (word-granular interleavings),
retained record 136 B (broadcast header/cursor only), demand slot
128-bit b and generation wrap, pending, handoff, outbox-ring, demand-slot, assembly
entries, extraction/ comparison exercised; Channel.publish reserve/store (hole in reservation order), credit wait on pre-check loaded mailbox/ recheck/retention, chunk continuation, credit after processing before slot
reset, response draining while waiting; dirty age flush incl. record-epoch age under 1-record chunks; head-only quiescence scan (large bucket behind small head, cache-skipped repeat, age-head then quiescence) examinations
charged 6 each at site, likewise stall/window flush-all scans; valid-root map excl. tables 6-7; demand end to end (slot -> outbox -> channel -> root counter), overlapping triggers counted during wave 1, wave 2 after all
root acks, pinned threshold scaled, tail half-exhausted/adversarial, exhaustion loss/duplication, parked-laggard composed pipeline/dirty-bucket scenario (G-1 parked, trigger/refire, drain, quota, second wave, two laggards, P/D/E/cycle mirrored), ack-before-type-13 join interleaving (occupancy 62, ack first, ack-complete held at |P|=G-1, type-13 counted, P cleared/release only at join); seqlock torn/odd retry across wraps, STLXP retry re-LDAXP (ver_reg + 1 stores), bounded spin (<=4) then register waiter, writer dispatch claim; gated
ldadds with modelled dmb ish, waves_issued_low acquire-load, root-control Dekker episode, suppression connected to recheck; register snapshot->condition->publish order + claim micro-step interleavings asserted every named site (doorbell, home insert grant/reply/demand/
bulk, generic producer credit, outbox producer, admission space/nonempty, regeneration service mailbox, window-space, assembly arrival, handoff-space, root control, final demand incl. immediate return, start
barrier; TERM separate-slot conflation); STOP/TERM abandonment, trigger while forwarder credit-waiting, snapshot drain, ack-counting, stale-ack rejection; split credits, home priority, outbox per-kind limits; second demand blocked grant/reply
before retry, deduped/rate-limited (b = blocks issued, initial last-demanded 0), third point skipped-pending, publication-ordering interleaving, 96-bit payload field (94-bit count), slot reset/second cycle, final-demand
mechanism-driven (pending-earlier outbox-full blocked retry, duplicate notice, state=none, immediate return; final record reaches root counter, EOF through channel); admission FIFO/grant-before-parts with direct-index assembly
slots end to end through admit/grant/part/reply channels
and home outboxes into pending bytes 58..61 (admission-space
slot-return/SPSC drain, interleavings (reviewer/random/lost-dispatch), free-list reuse, generation
increment and wrap, stale/duplicate part fail-stop abort
without mutation, held-until-reply, mailbox consumer
validation of the exact tag (bits 49..63 zero) against the
expectation word stored before issuing all three digit
requests, out-of-order bucket delivery, duplicate-digit and
stale-expectation abort snapshots (slots+arrival+expectation
unchanged), packed arrival word (digit2 first 1025) wait on
full-word snapshot, mailbox contents deciding the reply
match, reset arrival then expectation only after reply
append), admission-space wait retaining the head record in
the inbound chunk buffer with cursor retained and credit
withheld, second-slot/upstream-wait bound executed, pending
pop-else-bump allocation with
sentinel 1024, outbox/FIFO/handoff head/tail and generation
modulo-2^64 wrap, pairing across homes, regen fetch after
bulk EOF, broadcast fanout in level-1 consume, source credit withheld
through mid-fanout wait, second-slot bound executed, credit wait/start
barrier (five start wait sites, four extra words), pending-full pause/resume, done/stop/TERM, cap-drain EOF, stop polling, window-full demand/slot reset, seeded random interleaving.
Capacities enforced. Publish costs asserted per chunk vs
itemisation 311/320 (sibling tables cross-checked);
ready-ring cascade 600/800, home-executor micro-step model
(rp/rs/rh/rq/rd/rt/ru/rc, executed costs, first-setter
attribution, triple 19, coalesced third ready/seq),
>=3 idle cycles, last-seen=head, TERM sweep +
registering interleaving, ring wrap tail!=head, w7 decode,
per-site condition/Dekker all 17 (no force-filled sets),
yield requeue current resume-id + RETAINED discrimination, executed costs 39/58<=68/17 asserted,
home-only dispatch, packed claim word, TERM conflation.
Touch costs vs parsed tables (comb 128/164/1412, collision
145/168/2069). Scaling: chunk 1024->8, priority 16->4, quiescence 128->4, pending 1024->2, outbox 64->8 (limits 61/62/64->5/6/8), FIFOs 1024->2, stall roots/shards
2x2, trigger threshold 2^20->3, accounted generators 2^20->4/8, pipeline window 16 unscaled, demand rate limit 16 and reader spin 4 unscaled; production arithmetic in score_check.py; ring minimum 4.
experiment.py embeds three check files; standalone.
