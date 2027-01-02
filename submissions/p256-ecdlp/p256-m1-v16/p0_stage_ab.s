// p0_stage_ab.s - Scalar ARMv8.7-A Phase-0 Stage A/B full-bucket-scan hash-table step.
.text
.global p0_stage_ab_pt
.type p0_stage_ab_pt, %function
p0_stage_ab_pt:
  cmp x1, x4
  b.hs Lp0_ovf
  mov x5, #0
Lp0_loop:
  cmp x5, x1
  b.hs Lp0_store
  lsl x6, x5, #4
  add x6, x0, x6
  ldr x7, [x6]
  cmp x7, x2
  b.eq Lp0_hit
  add x5, x5, #1
  b Lp0_loop
Lp0_store:
  lsl x6, x1, #4
  add x6, x0, x6
  str x2, [x6]
  str x3, [x6, #8]
  add x1, x1, #1
  mov x0, #0
  ret
Lp0_hit:
  ldr x1, [x6, #8]
  mov x0, #1
  ret
Lp0_ovf:
  mov x0, #2
  ret
