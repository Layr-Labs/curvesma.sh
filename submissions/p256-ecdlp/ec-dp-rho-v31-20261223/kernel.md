# Kernel inlining / register allocation (v31, item 14)

Count convention (only convention used): inlined executed
instructions, with branch-priced sequences charged as stated.
`mont_mul.s` static text = 125 instructions, `mont_sqr.s` = 113;
neither contains `bl`/`ret` or any call, and no call/return,
argument-move or stack-frame instruction is charged or needed:
each use is an inlined instance inside the phase loop, with the
local labels `1:`/`2:` renamed per instance (label `2:` is the
next instruction after the instance; see branch layout below).
An instance may be a register renaming of the shipped canonical
text (same opcode sequence and executed count, semantics
isomorphic) provided the sets {a limbs, b limbs, t limbs,
scratch, hoisted consts} stay pairwise disjoint and disjoint
from every value live across the instance except its own
inputs/output. Loads (`ldp`) write limbs directly into the
instance's input registers, canonical subs write directly into
their destination registers (in place, no scratch), and stores
(`stp`) read kernel output limbs directly (output limb order
x12,x8,x9,x10 in the canonical text stores as `stp x12,x8` /
`stp x9,x10`), so no limb moves are needed between a producer
and its consumer instance. Experiment item 14 parses both
shipped texts and asserts the register facts below; experiment
item 1 emulates the exact embedded texts incl. branches/C/Z
with poison-filled non-input registers (10,011 mul + 10,008
squaring cases/seed, exact canonical output, executed condsel
count recorded per case).

Charged kernel prices (expected condsel banked): mul
M_exp = 111.5 (product 76 + reduction 32 + condsel expected
3.5), squaring S_exp = 99.667 (64 + 32 + 11/3); kernel
5M_exp+S_exp = 657.167/step. The condsel is branch-priced:
executed paths 3 (o=0, t3<p3), 5 (o=1, worst-common), 8 (rare
handler, t<p), 13 (rare handler, t>=p), so worst-common
M=113/S=101 and handler-worst M=121/S=109 are stated beside
the expected prices everywhere, and the worst-case ledger
charges handler 13/op. Expected count is 3+2q at o-rate
q=1/4 (mul) / 1/3 (squaring) — the one banked distribution
heuristic, same class as borrow r=1/2 and parity flip 1/2;
measured on random inputs (experiment item 1) and on walk
trajectories per production site (item 3, pooled step
q_m~1/4, q_s~1/3; construction/sensitivity in proof).
Handler rate ~2^-32/op (top limb in
[0xffffffff00000001, 2^64)). Standalone prices (assumed +9 per
op for call/const setup, as before): expected 120.5/108.67,
worst-common 122/110, handler-worst 130/118; deterministic caps
(preprocessing, conversions) use the handler-worst standalone
130/118. Input domain: canonical inputs in [0,p) for canonical
output (callers supply exactly that); the wider 4-limb
< 2^256 bound supports only the dead t8 adc deletion. Sensitivity to standalone/reference pricing is in the
proof ledger and loses; the inlined charged counts are
load-bearing.

## Register facts (canonical text, experiment-asserted)

- Mul: 21 distinct registers (a x0-x3, b x4-x7, t0..t7
  x13 x14 x15 x16 x12 x8 x9 x10, lo3 x11, scratch hi3 x20 /
  hi32 x21, consts p1/p3 x18/x19); writes only t/lo3/scratch,
  never inputs x0-x7 or consts, so both operands survive.
- Squaring: 17 distinct (a x0-x3, same t rotation, lo3 x11,
  scratch x20/x21, consts x18/x19; no retained pairs);
  writes never x0-x7, so its input survives and x4-x7 are
  untouched.
- Usable registers x0-x30 (31); `xzr` is not allocatable.
- Hoisted across the whole batch (all phases): p1, p3 only
  (2 registers). p0 = 2^64-1 is dropped from the hoisted
  consts and materialised nowhere on the step path: the
  condsel/handler use `adds t0,t0,#1` for t0-p0 (carry iff
  t0 = 2^64-1, flag-equivalent to `subs t0,t0,p0`), the
  canonical sub adds p via `subs d0,d0,#1` (carry iff d0>=1,
  flag-equivalent to `adds d0,d0,p0`) + `adcs` chain, and the
  parity fold negates via `mvn` + plain `subs` limb 1
  (p0-Y0 = ~Y0 never borrows). Experiment emulates the
  p0-free edges (t0 = 2^64-1, d0 = 0/1 on the borrow path
  in exact-text site cases, Y0 = 2^64-1).
  Materialisation once per batch: p1 `mov #0xffffffff` (1),
  p3 `movz`+2x`movk` (3) = 4 instructions, plus per-phase
  pointer setup <= 15 (A 5, B 3, C 6 incl. initial dy_ptr
  formation below; 4+15 <= 20) per batch of B = 2^16 walkers. Charged inside
  the batch-inversion allowance of 0.8/step, retained whole
  (Fermat expected saving NOT banked): Fermat 128M+256S
  expected mix 39,787/batch = 0.607/step, worst-common mix
  40,320 = 0.615, handler-worst mix 43,392 = 0.662,
  handler-worst all-M 384x121 = 46,464 = 0.709, plus setup
  20, inside the 0.8 x 65,536 = 52,428.8/batch allowance
  every way.
- Reduction: hi3 in x20, because shifted-register
  `adds t_{i+1},t_{i+1},m,lsl #32` still reads m = t_i after
  `umulh`; hi32 in x21 (`adcs` has no shifted form, `lsr`
  materialises it), lo3 in x11 (written by row 0 `mul` before
  any read; dead product t8 adc deleted, t8=0 for any 4-limb
  inputs < 2^256, deletion claim only). Rows 0-2 materialise no o register: the row
  carry stays in C across the next row's `lsr`/`mul`/`umulh`
  (non-S forms, NZCV preserved) into `adc hi3,hi3,xzr`; only
  row 3 ends `adc o` into dead t3 for condsel `cbnz`. The
  freed o registers are allocation slack, not banked beyond
  the count; live sets below (phase C tight points 31/31).
  Experiment asserts row opcode sequences, exactly the
  lsr/mul/umulh gap between row-final `adcs` and `adc hi3`,
  no `adc x11`, x11 write-before-read, hi3=x20, no shifted
  `adcs`, and no row writes m (row 3 final `adc o` excepted).
- Branch layout (condsel): `cbnz o,1f`; o=0/handler entry
  `cmp t3,p3; b.lo 2f; adds/sbcs` x4 into dead regs
  x13,x14,x15,x20; `b.cc 2f`; `mov` x4; `b 2f`; `1:` o=1
  block `adds/sbcs` x4 in place; `2:` next instruction. No
  path falls through into the o=1 block (mov block ends
  `b 2f`); o=1 block falls through to `2:`.
  Experiment audits this label layout from the parsed text.
  Flag safety: `cbz`/`cbnz`/`tbz` set no flags; `b.cs`
  immediately follows the canonical-sub `sbcs` chain; handler
  `b.cc` immediately follows its `sbcs` chain; reduction
  carry-flag liveness spans only lsr/mul/umulh (above).
- Label renaming in unrolled bodies: every inlined instance
  in the x16 phase bodies (kernel condsel, canonical sub,
  parity fold, dx handler, DP/partition branches; 16 instances
  per site per phase) gets its branch labels renamed per
  instance (unique local labels, done/next = the instruction
  after that instance); no instance branches into another
  instance's labels. Audit: renaming is mechanical per
  instance index k=0..15; the shipped kernel text's 1:/2:
  layout is asserted per canonical instance (item 1).
  Accumulator renaming alternates with period 2 (next bullet),
  the record-base bump has period 4, so body period is
  lcm(2,4)=4, lcm(16,4)=16, B=2^16 divisible by 16, no
  remainder/epilogue; perturb/prev-j are per-walker sequential
  state with no further schedule period. Counts, 31/31 tight
  points and spill 0 are unchanged by the alternation.
- Accumulator renaming period 2 (prefix phase B, inv_acc
  phase C): with A={x0-x3}, B={x4-x7},
  T={x13,x14,x15,x16,x12,x8,x9,x10} (t0..t7 in order),
  O={x12,x8,x9,x10} (t4..t7, the output limbs), scratch
  {x11,x20,x21} and consts {x18,x19} fixed, the even walker
  instance (walker-index parity; phase C runs backward, so
  initial inv_acc is loaded into O for walker B-1, initial
  prefix into A for walker 0) is a=A, b=B, t=T, output O;
  the odd instance is
  a=O, b=B, t=(T\O) union A (t0..t3={x13-x16}, t4..t7=A),
  output A. The output set of each parity is the a-input set
  of the next (the accumulator: prefix in B, inv_acc in C;
  b is the loaded dx in B each time), and no period-1
  renaming exists: an identical renaming would need the
  a-set disjoint from t yet equal to the previous output
  subset of t. Both parities use the same 21-register pool
  set with roles alternating. Allocation constraint, every
  site and parity: no renamed instance pool uses x22
  (dy_ptr) or the other five pointer registers x23-x27, and
  consts x18/x19 stay fixed; experiment item 14 encodes
  these partitions (disjointness, output-to-next-input,
  pointer exclusion, lcm) as set assertions.
- Memory layout pinned: dx/dy/prefix arrays are 32B/walker,
  arrays pinned parallel with `dy_base = dx_base + 2^21`
  (2^16 walkers x 32B), prefix array likewise at a fixed
  batch-setup offset. Phase C holds dy_ptr live in **x22**
  across the whole phase: formed once at phase-C entry
  (`add x22, dx_ptr, #2097152` with dx_ptr at the last
  block's base, single encodable immediate 0x200<<12;
  inside the <=20/batch setup allowance
  above), dy accesses at `[x22+32k]`, k=15..0 in backward
  processing order (max offset 480, ldp pair 496 <= 504
  encodable), one `add x22,x22,#-512` per 16-walker block
  = 0.0625/step charged in phase C overhead (replacing the
  former 1/step rematerialisation; saving 0.9375/step).
  x22 disjointness: the accumulator-instance pool is the
  same 21 registers both parities (x0-x16 except x17,
  x18/x19 consts, x20/x21 scratch — enumerated above), so
  x22 is never a kernel input, output, t/scratch or const
  register there, and by the allocation constraint above no
  renamed instance pool at any site/parity uses x22 or the
  other five pointers x23-x27 (experiment item 14 asserts
  x22 absent from the shipped text, the free pool is exactly
  10 registers, and every encoded partition excludes the
  six pointers). Per-parity live-across sets at the phase-C
  tight points: inv_acc update, inv_dx in {x17,x28,x29,x30}
  both parities (inv_acc A->O even, O->A odd); lambda and Y
  muls, new inv_acc in O (even) / A (odd), with their pools
  chosen disjoint from pointers+live-across (explicit
  partitions experiment-encoded, live-set table below).
  Tight points are therefore exactly 31/31 with zero
  allocation slack; spill itemised 0. Any extra live value a
  concrete schedule demanded (prev-j, a threshold register)
  would spill out of the +6 margin (proof sensitivity:
  dy-live refused fallback still claims 126.07).

## Live-set table (registers, worst point per phase)

Phase A (no kernel): X,Y,RX,RY 16 + canonical-sub scratch 0
(branchy subs are in place; the former 3 csel scratch regs
are freed) + hoisted consts 2 + pointers/counter 5 (record,
step base, dx, dy, counter/end) + step offset j 1 = 24 <= 31.
No spill. Unroll x16: loop control `subs`+`b.ne` once per
16-walker block (0.125/step); dx/dy accesses `[ptr+32k]`,
k=0..15 encodable; record accesses `[rec+80k]` exceed the
+-512 ldp/stp range at k=6 (Y at 512 > 504), so the record
base still bumps every 4 walkers inside the x16 body
(`add rec,rec,#320` per 4, 0.25/step retained).

Phase B (prefix mul): kernel 21 (incl. p1/p3) +
pointers/counter 3 (dx, prefix, counter/end) = 24 <= 31.
Previous prefix is the a-input (renamed instance takes it in
the previous instance's output registers); dx loads into the
b registers; prefix stores from the output registers. No
spill, no moves. dy/record pointers are not live in phase B;
they are set up once at phase C entry (batch setup above).
Unroll x16 as in phase A (offset addressing `[ptr+32k]`,
loop control 0.125/step); the prefix accumulator renaming
alternates period 2 (even a=A,b=B,t=T, output O; odd a=O,
b=B, t=(T\O) union A, output A; consts fixed, phase-B
pointers in the free set {x17,x22-x30}, disjoint from both
parity pools), so with the record-bump period 4 in A/C the
body period is 4, lcm(16,4)=16, B = 2^16 divisible by 16,
no remainder/epilogue.

Phase C (backward; pointers/counter 6 live during kernels =
record, dx, prefix, step base, counter/end, dy_ptr x22 live
across the phase as above; prev-j is reloaded
from memory when the perturb check needs it, charged in the
+1.5 perturb extras, not held live). Load order pinned per
instance; no early materialisation of X/RX/Y or dx/dy:

- inv_dx mul (inv_acc x prefix_prev): kernel 21 + pointers 6
  = 27. dx/dy are still in memory (loaded after, inside the
  counted 14 loads); inv_acc is an input (A even, O odd) and
  survives in its registers for the update mul; inv_dx
  output lands in {x17,x28,x29,x30} (t4..t7 of its renamed
  instance), the live-across set for the update.
- inv_acc update mul (inv_acc x dx): 21 + 6 + inv_dx live
  across {x17,x28,x29,x30} = 31/31, both parities (even
  a=A,b=B,t=T, output new inv_acc O; odd a=O,b=B,
  t=(T\O) union A, output A). dx loaded into b=B before the
  instance; dy still in memory, x22 live.
- lambda mul (dy x inv_dx): 21 + 6 + new inv_acc live across
  (O even, A odd) = 31/31. Renamed partitions (scratch
  {x11,x20,x21}, consts {x18,x19}, pointers x22-x27
  excluded): even a=dy in A, b=inv_dx in {x17,x28,x29,x30},
  t={x4-x7,x13-x16}; odd a=dy in B, b=inv_dx as above,
  t={x8,x9,x10,x12,x13-x16}; lambda output {x13-x16} both
  parities. dy loaded from `[x22+32k]` into the a registers;
  x22 stays live across the instance (disjoint, above).
- lambda^2 squaring: kernel 17 + pointers 6 + inv_acc live
  across 4 = 27 <= 31. No spill: inv_acc stays in registers.
  X/RX/Y are still in memory at this point (loaded after the
  squaring, inside the counted 14 loads); dy/dx/prefix_prev
  values are dead (pointers, incl. x22, stay live).
- Y mul (lambda x t): 21 + 6 + inv_acc live across (O even,
  A odd) = 31/31. Renamed partitions (scratch/consts/
  pointer exclusion as lambda): a=lambda in {x13-x16} both
  parities; even b=t in B, t-set {x0-x3,x17,x28,x29,x30};
  odd b=t in O, t-set {x4-x7,x17,x28,x29,x30}.
  with X3 stored before the mul (inside the counted 5
  stores) and Y loaded after it (counted loads); X/RX are dead
  once t is formed. Canonical subs and the parity fold between
  the squaring and this mul use registers disjoint from
  lambda/inv_acc/pointers/consts (sub dest = operand
  registers, no scratch; fold `tbz Y0,#0,done; mvn/subs/sbcs`
  writes only Y limbs).

The tightest points are exactly 31/31 (inv_acc update,
lambda, Y mul): kernel 21 + pointers 6 (incl. dy_ptr x22) +
live-across 4, zero allocation slack, spill itemised 0.
Parity fold 3.0 expected and dy block advance 0.0625/step
are in the charged ledger; prev-j/threshold values are not
held live (prev-j reloaded, charged in perturb extras).

## Spill allowances: itemised need vs charged

Itemised spill need is 0/step: no instance spills under the
allocation above. The +6/step allowance in the ledger is
retained explicitly as margin, not as an itemised cost.
Known unitemised pointer advances inside it, inventoried:
phase A dx/dy block advances 2x(1/16), phase B dx/prefix
2x(1/16), phase C dx/prefix 2x(1/16) = 0.375/step total
under x16 offset addressing (dy advance 0.0625 and record
bumps 0.25 in A/C are itemised in overhead, not here). The
remaining margin covers any further address-formation,
pointer-adjustment, move or first-spill instructions a
concrete assembler schedule might need beyond the counted
loads/stores/loop steps — at exactly 31/31 it is more
load-bearing, not less, and is not spent.
Per-step total: 657.167 + 86.938 + 0.8 + 1.5 + 0 + 6 =
752.404 charged, of which 746.404 would suffice under this
allocation (itemised spill 0; the +6 is margin kept in the
claim, headroom 5.00/step to the 757.40 break-even).
Sensitivity to losing the inlined counts entirely
(standalone handler-worst M=130/S=118) is in the proof ledger
(126.259, loses), so this allocation, not the +6 margin, is
what the claim rests on.
