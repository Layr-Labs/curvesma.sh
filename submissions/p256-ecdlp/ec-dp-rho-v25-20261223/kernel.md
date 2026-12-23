# Kernel inlining / register allocation (v25, item 14)

Count convention (only convention used): inlined executed
instructions. `mont_mul.s` = 125, `mont_sqr.s` = 113 parsed
instructions; neither contains `bl`/`ret` or any call, and no
call/return, argument-move or stack-frame instruction is charged
or needed: each use is an inlined instance inside the phase loop.
An instance may be a register renaming of the shipped canonical
text (same opcode sequence and count, semantics isomorphic)
provided the sets {a limbs, b limbs, t limbs, scratch, hoisted
consts} stay pairwise disjoint and disjoint from every value live
across the instance except its own inputs/output. Loads (`ldp`)
write limbs directly into the instance's input registers,
canonical subs write directly into their destination registers,
and stores (`stp`) read kernel output limbs directly (output
limb order x12,x8,x9,x10 in the canonical text stores as
`stp x12,x8` / `stp x9,x10`), so no limb moves are needed
between a producer and its consumer instance. Experiment item 14
parses both shipped texts and asserts the register facts below;
Experiment item 1 emulates the exact embedded texts incl.
NZCV with poison-filled non-input registers (10,009 mul +
10,008 squaring cases/seed, exact canonical output).

## Register facts (canonical text, experiment-asserted)

- Mul: 22 distinct registers (a x0-x3, b x4-x7, t0..t8
  x13 x14 x15 x16 x12 x8 x9 x10 x11, scratch lo/hi x20/x21,
  consts p0/p1/p3 x17/x18/x19); writes only t/scratch, never its
  input registers x0-x7 or consts, so both operands survive.
- Squaring: 18 distinct (a x0-x3, same t rotation, scratch
  x20/x21, consts x17-x19; no retained off-diagonal pairs);
  writes never x0-x7, so its input survives and x4-x7 are
  untouched.
- Usable registers x0-x30 (31); `xzr` is not allocatable.
- Hoisted across the whole batch (all phases): p0, p1, p3 only
  (3 registers; the parity fold needs no threshold register).
  Materialisation once per batch: p0 `mov #-1` (1), p1
  `mov #0xffffffff` (1), p3 `movz`+2x`movk` (3) = 5 instructions
  (favourable vs the former 8, uncounted as a saving: it sits
  inside the amortised allowance below), plus per-phase pointer
  setup <= 16, total <= 21 per batch of B = 2^16 walkers.
  Charged inside the batch-inversion allowance of 0.8/step:
  Fermat 384 field ops x 125 = 48,000 plus setup 21 = 48,021
  of the 0.8 x 65,536 = 52,428.8/batch allowance.
- Memory layout pinned: dx/dy/prefix arrays are 32B/walker,
  arrays pinned parallel with `dy_base = dx_base + 2^21`
  (2^16 walkers x 32B), prefix array likewise at a fixed
  batch-setup offset. Phase C rematerialises
  `add dy_ptr, dx_ptr, #2097152` once per step (1/step, charged
  in phase C overhead; single encodable instruction,
  2^21 = 0x200<<12), loads dy into the lambda mul's b
  registers, and dy_ptr is dead before that kernel starts: its
  transient register comes from the kernel pool (dead at that
  point), so it is never a sixth live pointer during a kernel.

## Live-set table (registers, worst point per phase)

Phase A (no kernel): X,Y,RX,RY 16 + canonical-sub scratch 3 +
hoisted consts 3 + pointers/counter 5 (record, step base, dx,
dy, counter/end) + step offset j 1 = 28 <= 31. No spill.
Unroll x4: record accesses at `[rec+80k]`, k=0..3 (ldp/stp
immediate offsets <= 240+64, encodable), one `add rec,rec,#320`
per 4-walker block; loop control `subs`+`b.ne` once per block.

Phase B (prefix mul): kernel 22 (incl. p0/p1/p3) +
pointers/counter 3 (dx, prefix, counter/end) = 25 <= 31.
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

- inv_dx mul (inv_acc x prefix_prev): kernel 22 + pointers 5
  = 27. dx/dy are still in memory (loaded after, inside the
  counted 14 loads); inv_acc is an input and survives in its
  registers for the update mul.
- inv_acc update mul (inv_acc x dx): 22 + 5 + inv_dx live
  across 4 = 31 <= 31. dx loaded into b registers before the
  instance; dy still in memory.
- lambda mul (dy x inv_dx): 22 + 5 + new inv_acc live across
  4 = 31 <= 31. dy_ptr rematerialised (+1 charged), dy loaded
  into b registers, dy_ptr dead before the instance starts.
- lambda^2 squaring: kernel 18 + pointers 6 (conservative;
  5 under the dy-dead schedule) + inv_acc live across 4
  = 28 <= 31. No spill: inv_acc stays in registers. X/RX/Y are
  still in memory at this point (loaded after the squaring,
  inside the counted 14 loads); dy/dx/prefix_prev are dead.
- Y mul (lambda x t): 22 + 5 + inv_acc live across 4 = 31
  <= 31, with X3 stored before the mul (inside the counted 5
  stores) and Y loaded after it (counted loads); X/RX are dead
  once t is formed. Canonical subs and the parity fold between
  the squaring and this mul use scratch disjoint from
  lambda/inv_acc/pointers/consts (sub dest = operand
  registers, 3 scratch from the free pool; fold `tst Y0,#1;
  b.eq done; negate p-Y x4` writes only Y limbs/scratch).

Dependency, stated plainly: the three phase-C muls at exactly
31 need both the parity fold (no threshold register held) and
dy rematerialisation (5, not 6, live pointers). With either
missing they are 32 > 31 and spill. Both are in the charged
ledger (parity fold 4.0 expected in phase C; dy add 1/step).
There is no slack register at those points: any extra
live-across value, or a load-order change materialising
X/RX/Y or dx/dy early, forces a spill; the retained +6 margin
below is the cover.

## Spill allowances: itemised need vs charged

Itemised spill need is 0/step: no instance spills under the
allocation above (the former squaring spill is eliminated by
the SOS squaring pool of 18 with no retained pairs). The
+6/step phase-C allowance in the ledger is retained explicitly
as conservatism, not as an itemised cost: it covers any
address-formation, pointer-adjustment or move instructions a
concrete assembler schedule might still need beyond the
counted loads/stores/loop steps (e.g. the phase-C dx/prefix
block advances, 0.5/step under offset addressing, sit inside
this margin rather than itemised above).
Per-step total: 738 + 114 + 0.8 + 1.5 + 0 + 6 = 860.3
expected, of which 854.3 would suffice under this allocation
(itemised spill 0; the +6 is unneeded margin kept in the
claim). Sensitivity to losing the inlined counts entirely
(standalone M=134/S=122) is in the proof ledger (126.342,
loses), so this allocation, not the +6 margin, is what the
claim rests on.
