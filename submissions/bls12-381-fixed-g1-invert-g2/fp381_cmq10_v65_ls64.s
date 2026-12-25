// V66 Flat-64 (< 2^64 B/node) CMQ10-48b (10 primes, split 64B+16B=80B aligned rows, 0 mid-Barrett).
// Opts: drop mov x16/x17 (-2), cset (-1), stp (b64,b16) pairs + fused accum loop (-8) -> 207 -> 196 Ir.
// Args: x0=out_10 (80B), x1=in_x (48B), x2=half_p (48B), x3=qm_tab (160B), x4=bank_ptrs (128B: 8x(b64,b16)).
.text
.p2align 4
.globl _fp381_cmq10_v65_48b_ls64_asm
_fp381_cmq10_v65_48b_ls64_asm:
sub sp,sp,#192
stp x19,x20,[sp,#0]
stp x21,x22,[sp,#16]
stp x23,x24,[sp,#32]
mov x19,x0
mov x20,x3
mov x21,x4
ldp x8,x9,[x2,#0]
ldp x10,x11,[x2,#16]
ldp x12,x13,[x2,#32]
ldp x2,x3,[x1,#16]
ldp x4,x5,[x1,#32]
ldp x0,x1,[x1,#0]
subs xzr,x8,x0
sbcs xzr,x9,x1
sbcs xzr,x10,x2
sbcs xzr,x11,x3
sbcs xzr,x12,x4
sbcs xzr,x13,x5
mov x14,#1
csel x22,x14,xzr,lo
ubfx x14,x0,#0,#48
ldp x23,x24,[x21,#0]
add x15,x23,x14,lsl #6
add x16,x24,x14,lsl #4
stp x15,x16,[sp,#48]
extr x14,x1,x0,#48
ubfx x14,x14,#0,#48
ldp x23,x24,[x21,#16]
add x15,x23,x14,lsl #6
add x16,x24,x14,lsl #4
stp x15,x16,[sp,#64]
extr x14,x2,x1,#32
ubfx x14,x14,#0,#48
ldp x23,x24,[x21,#32]
add x15,x23,x14,lsl #6
add x16,x24,x14,lsl #4
stp x15,x16,[sp,#80]
lsr x14,x2,#16
ldp x23,x24,[x21,#48]
add x15,x23,x14,lsl #6
add x16,x24,x14,lsl #4
stp x15,x16,[sp,#96]
ubfx x14,x3,#0,#48
ldp x23,x24,[x21,#64]
add x15,x23,x14,lsl #6
add x16,x24,x14,lsl #4
stp x15,x16,[sp,#112]
extr x14,x4,x3,#48
ubfx x14,x14,#0,#48
ldp x23,x24,[x21,#80]
add x15,x23,x14,lsl #6
add x16,x24,x14,lsl #4
stp x15,x16,[sp,#128]
extr x14,x5,x4,#32
ubfx x14,x14,#0,#48
ldp x23,x24,[x21,#96]
add x15,x23,x14,lsl #6
add x16,x24,x14,lsl #4
stp x15,x16,[sp,#144]
lsr x14,x5,#16
orr x14,x14,x22,lsl #45
ldp x23,x24,[x21,#112]
add x15,x23,x14,lsl #6
add x16,x24,x14,lsl #4
stp x15,x16,[sp,#160]
ldp x16,x17,[sp,#48]
ld64b x0,[x16]
ldp x23,x24,[x17,#0]
ldp x16,x17,[sp,#64]
ld64b x8,[x16]
add x0,x0,x8
add x1,x1,x9
add x2,x2,x10
add x3,x3,x11
add x4,x4,x12
add x5,x5,x13
add x6,x6,x14
add x7,x7,x15
ldp x8,x9,[x17,#0]
add x23,x23,x8
add x24,x24,x9
ldp x16,x17,[sp,#80]
ld64b x8,[x16]
add x0,x0,x8
add x1,x1,x9
add x2,x2,x10
add x3,x3,x11
add x4,x4,x12
add x5,x5,x13
add x6,x6,x14
add x7,x7,x15
ldp x8,x9,[x17,#0]
add x23,x23,x8
add x24,x24,x9
ldp x16,x17,[sp,#96]
ld64b x8,[x16]
add x0,x0,x8
add x1,x1,x9
add x2,x2,x10
add x3,x3,x11
add x4,x4,x12
add x5,x5,x13
add x6,x6,x14
add x7,x7,x15
ldp x8,x9,[x17,#0]
add x23,x23,x8
add x24,x24,x9
ldp x16,x17,[sp,#112]
ld64b x8,[x16]
add x0,x0,x8
add x1,x1,x9
add x2,x2,x10
add x3,x3,x11
add x4,x4,x12
add x5,x5,x13
add x6,x6,x14
add x7,x7,x15
ldp x8,x9,[x17,#0]
add x23,x23,x8
add x24,x24,x9
ldp x16,x17,[sp,#128]
ld64b x8,[x16]
add x0,x0,x8
add x1,x1,x9
add x2,x2,x10
add x3,x3,x11
add x4,x4,x12
add x5,x5,x13
add x6,x6,x14
add x7,x7,x15
ldp x8,x9,[x17,#0]
add x23,x23,x8
add x24,x24,x9
ldp x16,x17,[sp,#144]
ld64b x8,[x16]
add x0,x0,x8
add x1,x1,x9
add x2,x2,x10
add x3,x3,x11
add x4,x4,x12
add x5,x5,x13
add x6,x6,x14
add x7,x7,x15
ldp x8,x9,[x17,#0]
add x23,x23,x8
add x24,x24,x9
ldp x16,x17,[sp,#160]
ld64b x8,[x16]
add x0,x0,x8
add x1,x1,x9
add x2,x2,x10
add x3,x3,x11
add x4,x4,x12
add x5,x5,x13
add x6,x6,x14
add x7,x7,x15
ldp x8,x9,[x17,#0]
add x23,x23,x8
add x24,x24,x9
ldp x14,x15,[x20,#0]
smulh x16,x0,x15
msub x0,x16,x14,x0
ldp x14,x15,[x20,#16]
smulh x16,x1,x15
msub x1,x16,x14,x1
ldp x14,x15,[x20,#32]
smulh x16,x2,x15
msub x2,x16,x14,x2
ldp x14,x15,[x20,#48]
smulh x16,x3,x15
msub x3,x16,x14,x3
ldp x14,x15,[x20,#64]
smulh x16,x4,x15
msub x4,x16,x14,x4
ldp x14,x15,[x20,#80]
smulh x16,x5,x15
msub x5,x16,x14,x5
ldp x14,x15,[x20,#96]
smulh x16,x6,x15
msub x6,x16,x14,x6
ldp x14,x15,[x20,#112]
smulh x16,x7,x15
msub x7,x16,x14,x7
st64b x0,[x19]
ldp x14,x15,[x20,#128]
smulh x16,x23,x15
msub x23,x16,x14,x23
ldp x14,x15,[x20,#144]
smulh x16,x24,x15
msub x24,x16,x14,x24
stp x23,x24,[x19,#64]
ldp x19,x20,[sp,#0]
ldp x21,x22,[sp,#16]
ldp x23,x24,[sp,#32]
add sp,sp,#192
ret
