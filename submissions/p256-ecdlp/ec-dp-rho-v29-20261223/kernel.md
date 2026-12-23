# Kernel inlining / register allocation (v29, item 14)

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

Charged kernel prices: mul M = 113 (product 76 + reduction 32
+ condsel charged 5), squaring S = 101 (64 + 32 + 5). The
condsel is branch-priced and charged at its worst-common path
(5, the o=1 path), so no o-rate heuristic enters the claim:
executed paths are 3 (o=0, t3<p3), 5 (o=1), 8 (rare handler,
t<p) and 13 (rare handler, t>=p); expected 3.5 (mul) / 11/3
(squaring) at the measured o rates (~1/4 / ~1/3, experiment
item 1), handler rate ~2^-32/op (top limb in
[0xffffffff00000001, 2^64)). Standalone prices (assumed +9 per
op for call/const setup, as before): expected 120.5/108.67,
charged 122/110, handler-worst 130/118; deterministic caps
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
  pointer setup <= 16, total <= 20 per batch of B = 2^16
  walkers. Charged inside the batch-inversion allowance of
  0.8/step: Fermat 384 field ops at charged M=113 is 43,392
  (handler-worst 384x121 = 46,464) plus setup 20, inside the
  0.8 x 65,536 = 52,428.8/batch allowance either way.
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
  the count; live sets below unchanged (phase C <=30).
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
  in the x4 phase bodies (kernel condsel, canonical sub,
  parity fold, dx handler, DP/partition branches) gets its
  branch labels renamed per instance (unique local labels,
  done/next = the instruction after that instance); no
  instance branches into another instance's labels.
- Memory layout pinned: dx/dy/prefix arrays are 32B/walker,
  arrays pinned parallel with `dy_base = dx_base + 2^21`
  (2^16 walkers x 32B), prefix array likewise at a fixed
  batch-setup offset. Phase C rematerialises
  `add dy_ptr, dx_ptr, #2097152` once per step (1/step,
  charged in phase C overhead; single encodable instruction,
  2^21 = 0x200<<12), loads dy into the lambda mul's b
  registers, and dy_ptr is dead before that kernel starts.
  With p0 dropped there is now one slack register at the
  tightest phase-C points (30 <= 31 below); holding dy_ptr
  live instead would save the rematerialisation minus a
  block advance (~0.75/step), but that saving is NOT banked:
  dy rematerialisation stays charged and the slack is kept
  as allocation headroom.

## Live-set table (registers, worst point per phase)

Phase A (no kernel): X,Y,RX,RY 16 + canonical-sub scratch 0
(branchy subs are in place; the former 3 csel scratch regs
are freed) + hoisted consts 2 + pointers/counter 5 (record,
step base, dx, dy, counter/end) + step offset j 1 = 24 <= 31.
No spill. Unroll x4: record accesses at `[rec+80k]`, k=0..3
(ldp/stp immediate offsets <= 240+64, encodable), one
`add rec,rec,#320` per 4-walker block; loop control
`subs`+`b.ne` once per block.

Phase B (prefix mul): kernel 21 (incl. p1/p3) +
pointers/counter 3 (dx, prefix, counter/end) = 24 <= 31.
Previous prefix is the a-input (renamed instance takes it in
the previous instance's output registers); dx loads into the
b registers; prefix stores from the output registers. No
spill, no moves. dy/record pointers are not live in phase B;
they are set up once at phase C entry (batch setup above).
Unroll x4 as in phase A (offset addressing, loop per block);
the prefix accumulator bank is the previous instance's output
registers for every walker (no rotation period), so the x4
body needs no epilogue: B = 2^16 divisible by 4.

Phase C (backward; pointers/counter 5 live during kernels =
record, dx, prefix, step base, counter/end; dy rematerialised
per step as above and dead during kernels; prev-j is reloaded
from memory when the perturb check needs it, charged in the
+1.5 perturb extras, not held live). Load order pinned per
instance; no early materialisation of X/RX/Y or dx/dy:

- inv_dx mul (inv_acc x prefix_prev): kernel 21 + pointers 5
  = 26. dx/dy are still in memory (loaded after, inside the
  counted 14 loads); inv_acc is an input and survives in its
  registers for the update mul.
- inv_acc update mul (inv_acc x dx): 21 + 5 + inv_dx live
  across 4 = 30 <= 31. dx loaded into b registers before the
  instance; dy still in memory.
- lambda mul (dy x inv_dx): 21 + 5 + new inv_acc live across
  4 = 30 <= 31. dy_ptr rematerialised (+1 charged), dy loaded
  into b registers, dy_ptr dead before the instance starts.
- lambda^2 squaring: kernel 17 + pointers 6 (conservative;
  5 under the dy-dead schedule) + inv_acc live across 4
  = 27 <= 31. No spill: inv_acc stays in registers. X/RX/Y are
  still in memory at this point (loaded after the squaring,
  inside the counted 14 loads); dy/dx/prefix_prev are dead.
- Y mul (lambda x t): 21 + 5 + inv_acc live across 4 = 30
  <= 31, with X3 stored before the mul (inside the counted 5
  stores) and Y loaded after it (counted loads); X/RX are dead
  once t is formed. Canonical subs and the parity fold between
  the squaring and this mul use registers disjoint from
  lambda/inv_acc/pointers/consts (sub dest = operand
  registers, no scratch; fold `tbz Y0,#0,done; mvn/subs/sbcs`
  writes only Y limbs).

The tightest points are 30 <= 31 (one slack register, from
dropping p0); the parity fold (no threshold register) and dy
rematerialisation (5, not 6, live pointers) are both still
in the charged ledger (parity fold 3.0 expected in phase C;
dy add 1/step), and neither saving from the slack is banked.

## Spill allowances: itemised need vs charged

Itemised spill need is 0/step: no instance spills under the
allocation above. The +6/step phase-C allowance in the ledger
is retained explicitly as conservatism, not as an itemised
cost: it covers any address-formation, pointer-adjustment or
move instructions a concrete assembler schedule might still
need beyond the counted loads/stores/loop steps (e.g. the
phase-C dx/prefix block advances, 0.5/step under offset
addressing, sit inside this margin rather than itemised
above).
Per-step total: 666 + 89 + 0.8 + 1.5 + 0 + 6 = 763.3
charged, of which 757.3 would suffice under this allocation
(itemised spill 0; the +6 is unneeded margin kept in the
claim). Sensitivity to losing the inlined counts entirely
(standalone handler-worst M=130/S=118) is in the proof ledger
(126.262, loses), so this allocation, not the +6 margin, is
what the claim rests on.
