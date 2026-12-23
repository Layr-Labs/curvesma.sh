# Kernel inlining / register allocation (v19, item 14)

Count convention (only convention used): inlined executed
instructions. `mont_mul.s` = 134, `mont_sqr.s` = 122 parsed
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
parses both shipped texts and asserts the register facts below.

## Register facts (canonical text, experiment-asserted)

- Mul: 20 distinct registers (a x0-x3, b x4-x7, t x8-x12,
  scratch x13-x16, consts p0/p1/p3 x17/x18/x19); writes only
  t/scratch, never its input registers x0-x7, so both operands
  survive the instance unchanged.
- Squaring: 24 distinct (a x0-x3, t x8-x12, scratch x13-x16,
  consts x17-x19, retained off-diagonal pairs x20-x27); writes
  never x0-x7, so its input survives and x4-x7 are untouched.
- Usable registers x0-x30 (31); `xzr` is not allocatable.
- Hoisted across the whole batch (all phases): p0, p1, p3 and
  the sign threshold thr3 = 0x7fffffff80000000 (4 registers;
  thr3 is counted live even in phases A/B, conservatively).
  Materialisation once per batch: p0 `mov #-1` (1), p1
  `mov #0xffffffff` (1), p3 `movz`+2x`movk` (3), thr3
  `movz`+2x`movk` (3) = 8 instructions, plus per-phase pointer
  setup <= 16, total <= 24 per batch of B = 2^16 walkers
  (< 0.001/step), inside the batch-inversion amortised
  allowance of 1/step (Fermat ~384 field ops x 134 = 51,456
  of the 65,536/batch allowance; headroom > 14,000/batch).

## Live-set table (registers, worst point per phase)

Phase A (no kernel): X,Y,RX,RY 16 + canonical-sub scratch 3 +
hoisted consts 4 + pointers/counter 5 (record, step base, dx,
dy, counter/end) + step offset 1 = 29 <= 31. No spill.

Phase B (prefix mul): kernel 20 (incl. p0/p1/p3) + thr3 1 +
pointers/counter 3 (dx, prefix, counter/end) = 24 <= 31.
Previous prefix is the a-input (renamed instance takes it in
the previous instance's output registers); dx loads into the
b registers; prefix stores from the output registers. No
spill, no moves. dy/record pointers are not live in phase B;
they are set up once at phase C entry (batch setup above).

Phase C (backward; pointers/counter 6 = record, dx, dy,
prefix, step base, counter/end; prev-offset is reloaded from
memory when the perturb check needs it, charged in the +2.5
perturb extras, not held live):

- inv_dx mul (inv_acc x prefix_prev): kernel 20 + thr3 1 +
  pointers 6 = 27. dx/dy are still in memory (loaded after,
  inside the counted 14 loads); inv_acc is an input and
  survives in its registers for the update mul.
- inv_acc update mul (inv_acc x dx): 20 + 1 + 6 + inv_dx
  live across 4 = 31 <= 31.
- lambda mul (dy x inv_dx): 20 + 1 + 6 + new inv_acc live
  across 4 = 31 <= 31.
- lambda^2 squaring: kernel 24 + thr3 1 + pointers 6 +
  inv_acc live across 4 = 35 > 31, so inv_acc is spilled
  around the squaring: 2 `stp` before + 2 `ldp` after =
  the charged +4/step squaring spill, giving 31 <= 31.
  X/RX/Y are still in memory at this point (loaded after
  the squaring, inside the counted 14 loads); dy/dx/
  prefix_prev are dead. This is the only spill the
  allocation requires.
- Y mul (lambda x t): 20 + 1 + 6 + inv_acc live across 4
  = 31 <= 31, with X3 stored before the mul (inside the
  counted 5 stores) and Y loaded after it (counted loads);
  X/RX are dead once t is formed. Canonical subs and the
  sign fold between the squaring and this mul use scratch
  disjoint from lambda/inv_acc/pointers/consts (sub dest =
  operand registers, 3 scratch from the free pool).

## Spill allowances: itemised need vs charged

Itemised need is exactly the +4/step inv_acc spill around the
squaring. The further +6/step phase-C allowance in the ledger
is retained explicitly as conservatism, not as an itemised
cost: it covers any address-formation, pointer-adjustment or
move instructions a concrete assembler schedule might still
need beyond the counted loads/stores/loop steps (the table
above needs none), and it is not double-counted with the +4:
the +4 is the one required spill, the +6 is unneeded margin
kept in the claim. Per-step total is therefore unchanged:
792 + 123 + 1 + 2.5 + 4 + 6 = 928.5 expected, of which 922.5
would suffice under this allocation. Sensitivity to losing
the inlined counts entirely (standalone M=143/S=131) is in
the proof ledger (126.445, loses), so this allocation, not
the +6 margin, is what the claim rests on.
