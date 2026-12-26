.text
.p2align 4
.globl _part_31b_h2_1pass_h1_v91_asm
_part_31b_h2_1pass_h1_v91_asm:
cbz x1,L3
lsr x6,x1,#5
cbz x6,L1
L0:
ld64b x8,[x0]
add x0,x0,#64
ubfx x4,x8,#15,#16
ldr x5,[x2,x4,lsl #3]
stp x8,x9,[x5],#32
stp x10,x11,[x5,#-16]
str x5,[x2,x4,lsl #3]
ubfx x4,x12,#15,#16
ldr x5,[x2,x4,lsl #3]
stp x12,x13,[x5],#32
stp x14,x15,[x5,#-16]
str x5,[x2,x4,lsl #3]
ld64b x8,[x0]
add x0,x0,#64
ubfx x4,x8,#15,#16
ldr x5,[x2,x4,lsl #3]
stp x8,x9,[x5],#32
stp x10,x11,[x5,#-16]
str x5,[x2,x4,lsl #3]
ubfx x4,x12,#15,#16
ldr x5,[x2,x4,lsl #3]
stp x12,x13,[x5],#32
stp x14,x15,[x5,#-16]
str x5,[x2,x4,lsl #3]
ld64b x8,[x0]
add x0,x0,#64
ubfx x4,x8,#15,#16
ldr x5,[x2,x4,lsl #3]
stp x8,x9,[x5],#32
stp x10,x11,[x5,#-16]
str x5,[x2,x4,lsl #3]
ubfx x4,x12,#15,#16
ldr x5,[x2,x4,lsl #3]
stp x12,x13,[x5],#32
stp x14,x15,[x5,#-16]
str x5,[x2,x4,lsl #3]
ld64b x8,[x0]
add x0,x0,#64
ubfx x4,x8,#15,#16
ldr x5,[x2,x4,lsl #3]
stp x8,x9,[x5],#32
stp x10,x11,[x5,#-16]
str x5,[x2,x4,lsl #3]
ubfx x4,x12,#15,#16
ldr x5,[x2,x4,lsl #3]
stp x12,x13,[x5],#32
stp x14,x15,[x5,#-16]
str x5,[x2,x4,lsl #3]
ld64b x8,[x0]
add x0,x0,#64
ubfx x4,x8,#15,#16
ldr x5,[x2,x4,lsl #3]
stp x8,x9,[x5],#32
stp x10,x11,[x5,#-16]
str x5,[x2,x4,lsl #3]
ubfx x4,x12,#15,#16
ldr x5,[x2,x4,lsl #3]
stp x12,x13,[x5],#32
stp x14,x15,[x5,#-16]
str x5,[x2,x4,lsl #3]
ld64b x8,[x0]
add x0,x0,#64
ubfx x4,x8,#15,#16
ldr x5,[x2,x4,lsl #3]
stp x8,x9,[x5],#32
stp x10,x11,[x5,#-16]
str x5,[x2,x4,lsl #3]
ubfx x4,x12,#15,#16
ldr x5,[x2,x4,lsl #3]
stp x12,x13,[x5],#32
stp x14,x15,[x5,#-16]
str x5,[x2,x4,lsl #3]
ld64b x8,[x0]
add x0,x0,#64
ubfx x4,x8,#15,#16
ldr x5,[x2,x4,lsl #3]
stp x8,x9,[x5],#32
stp x10,x11,[x5,#-16]
str x5,[x2,x4,lsl #3]
ubfx x4,x12,#15,#16
ldr x5,[x2,x4,lsl #3]
stp x12,x13,[x5],#32
stp x14,x15,[x5,#-16]
str x5,[x2,x4,lsl #3]
ld64b x8,[x0]
add x0,x0,#64
ubfx x4,x8,#15,#16
ldr x5,[x2,x4,lsl #3]
stp x8,x9,[x5],#32
stp x10,x11,[x5,#-16]
str x5,[x2,x4,lsl #3]
ubfx x4,x12,#15,#16
ldr x5,[x2,x4,lsl #3]
stp x12,x13,[x5],#32
stp x14,x15,[x5,#-16]
str x5,[x2,x4,lsl #3]
ld64b x8,[x0]
add x0,x0,#64
ubfx x4,x8,#15,#16
ldr x5,[x2,x4,lsl #3]
stp x8,x9,[x5],#32
stp x10,x11,[x5,#-16]
str x5,[x2,x4,lsl #3]
ubfx x4,x12,#15,#16
ldr x5,[x2,x4,lsl #3]
stp x12,x13,[x5],#32
stp x14,x15,[x5,#-16]
str x5,[x2,x4,lsl #3]
ld64b x8,[x0]
add x0,x0,#64
ubfx x4,x8,#15,#16
ldr x5,[x2,x4,lsl #3]
stp x8,x9,[x5],#32
stp x10,x11,[x5,#-16]
str x5,[x2,x4,lsl #3]
ubfx x4,x12,#15,#16
ldr x5,[x2,x4,lsl #3]
stp x12,x13,[x5],#32
stp x14,x15,[x5,#-16]
str x5,[x2,x4,lsl #3]
ld64b x8,[x0]
add x0,x0,#64
ubfx x4,x8,#15,#16
ldr x5,[x2,x4,lsl #3]
stp x8,x9,[x5],#32
stp x10,x11,[x5,#-16]
str x5,[x2,x4,lsl #3]
ubfx x4,x12,#15,#16
ldr x5,[x2,x4,lsl #3]
stp x12,x13,[x5],#32
stp x14,x15,[x5,#-16]
str x5,[x2,x4,lsl #3]
ld64b x8,[x0]
add x0,x0,#64
ubfx x4,x8,#15,#16
ldr x5,[x2,x4,lsl #3]
stp x8,x9,[x5],#32
stp x10,x11,[x5,#-16]
str x5,[x2,x4,lsl #3]
ubfx x4,x12,#15,#16
ldr x5,[x2,x4,lsl #3]
stp x12,x13,[x5],#32
stp x14,x15,[x5,#-16]
str x5,[x2,x4,lsl #3]
ld64b x8,[x0]
add x0,x0,#64
ubfx x4,x8,#15,#16
ldr x5,[x2,x4,lsl #3]
stp x8,x9,[x5],#32
stp x10,x11,[x5,#-16]
str x5,[x2,x4,lsl #3]
ubfx x4,x12,#15,#16
ldr x5,[x2,x4,lsl #3]
stp x12,x13,[x5],#32
stp x14,x15,[x5,#-16]
str x5,[x2,x4,lsl #3]
ld64b x8,[x0]
add x0,x0,#64
ubfx x4,x8,#15,#16
ldr x5,[x2,x4,lsl #3]
stp x8,x9,[x5],#32
stp x10,x11,[x5,#-16]
str x5,[x2,x4,lsl #3]
ubfx x4,x12,#15,#16
ldr x5,[x2,x4,lsl #3]
stp x12,x13,[x5],#32
stp x14,x15,[x5,#-16]
str x5,[x2,x4,lsl #3]
ld64b x8,[x0]
add x0,x0,#64
ubfx x4,x8,#15,#16
ldr x5,[x2,x4,lsl #3]
stp x8,x9,[x5],#32
stp x10,x11,[x5,#-16]
str x5,[x2,x4,lsl #3]
ubfx x4,x12,#15,#16
ldr x5,[x2,x4,lsl #3]
stp x12,x13,[x5],#32
stp x14,x15,[x5,#-16]
str x5,[x2,x4,lsl #3]
ld64b x8,[x0]
add x0,x0,#64
ubfx x4,x8,#15,#16
ldr x5,[x2,x4,lsl #3]
stp x8,x9,[x5],#32
stp x10,x11,[x5,#-16]
str x5,[x2,x4,lsl #3]
ubfx x4,x12,#15,#16
ldr x5,[x2,x4,lsl #3]
stp x12,x13,[x5],#32
stp x14,x15,[x5,#-16]
str x5,[x2,x4,lsl #3]
subs x6,x6,#1
b.ne L0
L1:
and x6,x1,#31
cbz x6,L3
L2:
ldp x8,x9,[x0],#32
ldp x10,x11,[x0,#-16]
ubfx x4,x8,#15,#16
ldr x5,[x2,x4,lsl #3]
stp x8,x9,[x5],#32
stp x10,x11,[x5,#-16]
str x5,[x2,x4,lsl #3]
subs x6,x6,#1
b.ne L2
L3:
ret
.globl _part_comb_req16_1pass_v77_asm
_part_comb_req16_1pass_v77_asm:
cbz x1,L7
lsr x6,x1,#4
cbz x6,L5
L4:
ld64b x8,[x0]
add x0,x0,#64
and x4,x8,#0xffff
ldr x5,[x2,x4,lsl #3]
stp x8,x9,[x5],#16
str x5,[x2,x4,lsl #3]
and x4,x10,#0xffff
ldr x5,[x2,x4,lsl #3]
stp x10,x11,[x5],#16
str x5,[x2,x4,lsl #3]
and x4,x12,#0xffff
ldr x5,[x2,x4,lsl #3]
stp x12,x13,[x5],#16
str x5,[x2,x4,lsl #3]
and x4,x14,#0xffff
ldr x5,[x2,x4,lsl #3]
stp x14,x15,[x5],#16
str x5,[x2,x4,lsl #3]
ld64b x8,[x0]
add x0,x0,#64
and x4,x8,#0xffff
ldr x5,[x2,x4,lsl #3]
stp x8,x9,[x5],#16
str x5,[x2,x4,lsl #3]
and x4,x10,#0xffff
ldr x5,[x2,x4,lsl #3]
stp x10,x11,[x5],#16
str x5,[x2,x4,lsl #3]
and x4,x12,#0xffff
ldr x5,[x2,x4,lsl #3]
stp x12,x13,[x5],#16
str x5,[x2,x4,lsl #3]
and x4,x14,#0xffff
ldr x5,[x2,x4,lsl #3]
stp x14,x15,[x5],#16
str x5,[x2,x4,lsl #3]
ld64b x8,[x0]
add x0,x0,#64
and x4,x8,#0xffff
ldr x5,[x2,x4,lsl #3]
stp x8,x9,[x5],#16
str x5,[x2,x4,lsl #3]
and x4,x10,#0xffff
ldr x5,[x2,x4,lsl #3]
stp x10,x11,[x5],#16
str x5,[x2,x4,lsl #3]
and x4,x12,#0xffff
ldr x5,[x2,x4,lsl #3]
stp x12,x13,[x5],#16
str x5,[x2,x4,lsl #3]
and x4,x14,#0xffff
ldr x5,[x2,x4,lsl #3]
stp x14,x15,[x5],#16
str x5,[x2,x4,lsl #3]
ld64b x8,[x0]
add x0,x0,#64
and x4,x8,#0xffff
ldr x5,[x2,x4,lsl #3]
stp x8,x9,[x5],#16
str x5,[x2,x4,lsl #3]
and x4,x10,#0xffff
ldr x5,[x2,x4,lsl #3]
stp x10,x11,[x5],#16
str x5,[x2,x4,lsl #3]
and x4,x12,#0xffff
ldr x5,[x2,x4,lsl #3]
stp x12,x13,[x5],#16
str x5,[x2,x4,lsl #3]
and x4,x14,#0xffff
ldr x5,[x2,x4,lsl #3]
stp x14,x15,[x5],#16
str x5,[x2,x4,lsl #3]
subs x6,x6,#1
b.ne L4
L5:
and x6,x1,#15
cbz x6,L7
L6:
ldp x8,x9,[x0],#16
and x4,x8,#0xffff
ldr x5,[x2,x4,lsl #3]
stp x8,x9,[x5],#16
str x5,[x2,x4,lsl #3]
subs x6,x6,#1
b.ne L6
L7:
ret
.globl _radix16_pass_u64_asm
_radix16_pass_u64_asm:
cbz x1,L15
mov x5,x0
lsr x6,x1,#3
cbz x6,L9
L8:
ld64b x8,[x5]
add x5,x5,#64
lsr x7,x8,x4
and x7,x7,#0xffff
ldr x16,[x2,x7,lsl #3]
add x16,x16,#1
str x16,[x2,x7,lsl #3]
lsr x7,x10,x4
and x7,x7,#0xffff
ldr x16,[x2,x7,lsl #3]
add x16,x16,#1
str x16,[x2,x7,lsl #3]
lsr x7,x12,x4
and x7,x7,#0xffff
ldr x16,[x2,x7,lsl #3]
add x16,x16,#1
str x16,[x2,x7,lsl #3]
lsr x7,x14,x4
and x7,x7,#0xffff
ldr x16,[x2,x7,lsl #3]
add x16,x16,#1
str x16,[x2,x7,lsl #3]
ld64b x8,[x5]
add x5,x5,#64
lsr x7,x8,x4
and x7,x7,#0xffff
ldr x16,[x2,x7,lsl #3]
add x16,x16,#1
str x16,[x2,x7,lsl #3]
lsr x7,x10,x4
and x7,x7,#0xffff
ldr x16,[x2,x7,lsl #3]
add x16,x16,#1
str x16,[x2,x7,lsl #3]
lsr x7,x12,x4
and x7,x7,#0xffff
ldr x16,[x2,x7,lsl #3]
add x16,x16,#1
str x16,[x2,x7,lsl #3]
lsr x7,x14,x4
and x7,x7,#0xffff
ldr x16,[x2,x7,lsl #3]
add x16,x16,#1
str x16,[x2,x7,lsl #3]
subs x6,x6,#1
b.ne L8
L9:
and x6,x1,#7
cbz x6,L11
L10:
ldr x7,[x5],#16
lsr x7,x7,x4
and x7,x7,#0xffff
ldr x16,[x2,x7,lsl #3]
add x16,x16,#1
str x16,[x2,x7,lsl #3]
subs x6,x6,#1
b.ne L10
L11:
lsr x6,x1,#3
cbz x6,L13
L12:
ld64b x8,[x0]
add x0,x0,#64
lsr x7,x8,x4
and x7,x7,#0xffff
ldr x16,[x3,x7,lsl #3]
stp x8,x9,[x16],#16
str x16,[x3,x7,lsl #3]
lsr x7,x10,x4
and x7,x7,#0xffff
ldr x16,[x3,x7,lsl #3]
stp x10,x11,[x16],#16
str x16,[x3,x7,lsl #3]
lsr x7,x12,x4
and x7,x7,#0xffff
ldr x16,[x3,x7,lsl #3]
stp x12,x13,[x16],#16
str x16,[x3,x7,lsl #3]
lsr x7,x14,x4
and x7,x7,#0xffff
ldr x16,[x3,x7,lsl #3]
stp x14,x15,[x16],#16
str x16,[x3,x7,lsl #3]
ld64b x8,[x0]
add x0,x0,#64
lsr x7,x8,x4
and x7,x7,#0xffff
ldr x16,[x3,x7,lsl #3]
stp x8,x9,[x16],#16
str x16,[x3,x7,lsl #3]
lsr x7,x10,x4
and x7,x7,#0xffff
ldr x16,[x3,x7,lsl #3]
stp x10,x11,[x16],#16
str x16,[x3,x7,lsl #3]
lsr x7,x12,x4
and x7,x7,#0xffff
ldr x16,[x3,x7,lsl #3]
stp x12,x13,[x16],#16
str x16,[x3,x7,lsl #3]
lsr x7,x14,x4
and x7,x7,#0xffff
ldr x16,[x3,x7,lsl #3]
stp x14,x15,[x16],#16
str x16,[x3,x7,lsl #3]
subs x6,x6,#1
b.ne L12
L13:
and x6,x1,#7
cbz x6,L15
L14:
ldp x8,x9,[x0],#16
lsr x7,x8,x4
and x7,x7,#0xffff
ldr x16,[x3,x7,lsl #3]
stp x8,x9,[x16],#16
str x16,[x3,x7,lsl #3]
subs x6,x6,#1
b.ne L14
L15:
ret
.globl _chain_hash_probe_insert_v81_tracka_asm
_chain_hash_probe_insert_v81_tracka_asm:
cbz x1,L35
sub sp,sp,#128
stp x19,x20,[sp,#0]
stp x21,x22,[sp,#16]
stp x23,x24,[sp,#32]
stp x25,x26,[sp,#48]
stp x27,x28,[sp,#64]
stp x29,x30,[sp,#80]
stp x4,x6,[sp,#96]
and x16,x1,#3
str x16,[sp,#112]
lsr x21,x1,#2
ldr x19,[x4]
ldr x20,[x6]
ldr x24,[x7,#0]
ldp x1,x4,[x7,#8]
ldp x6,x7,[x7,#24]
sub x23,x19,#1
add x23,x3,x23,lsl #4
cbz x21,L29
L16:
ld64b x8,[x0]
add x0,x0,#64
extr x28,x9,x8,#31
ubfx x29,x10,#0,#28
extr x29,x29,x9,#31
umulh x27,x28,x1
umulh x16,x29,x6
add x27,x27,x16
madd x27,x28,x4,x27
madd x27,x29,x7,x27
lsr x11,x27,x24
ldr x16,[x2,x11,lsl #3]
cbz x16,L19
mov x28,x16
L17:
sub x29,x28,#1
add x29,x3,x29,lsl #4
ldp x17,x22,[x29]
cmp x22,x27
b.ne L18
add x29,x5,x20,lsl #4
stp x28,x19,[x29]
add x20,x20,#1
L18:
mov x28,x17
cbnz x28,L17
L19:
stp x16,x27,[x23],#16
str x19,[x2,x11,lsl #3]
add x19,x19,#1
extr x28,x13,x12,#31
ubfx x29,x14,#0,#28
extr x29,x29,x13,#31
umulh x27,x28,x1
umulh x16,x29,x6
add x27,x27,x16
madd x27,x28,x4,x27
madd x27,x29,x7,x27
lsr x11,x27,x24
ldr x16,[x2,x11,lsl #3]
cbz x16,L22
mov x28,x16
L20:
sub x29,x28,#1
add x29,x3,x29,lsl #4
ldp x17,x22,[x29]
cmp x22,x27
b.ne L21
add x29,x5,x20,lsl #4
stp x28,x19,[x29]
add x20,x20,#1
L21:
mov x28,x17
cbnz x28,L20
L22:
stp x16,x27,[x23],#16
str x19,[x2,x11,lsl #3]
add x19,x19,#1
ld64b x8,[x0]
add x0,x0,#64
extr x28,x9,x8,#31
ubfx x29,x10,#0,#28
extr x29,x29,x9,#31
umulh x27,x28,x1
umulh x16,x29,x6
add x27,x27,x16
madd x27,x28,x4,x27
madd x27,x29,x7,x27
lsr x11,x27,x24
ldr x16,[x2,x11,lsl #3]
cbz x16,L25
mov x28,x16
L23:
sub x29,x28,#1
add x29,x3,x29,lsl #4
ldp x17,x22,[x29]
cmp x22,x27
b.ne L24
add x29,x5,x20,lsl #4
stp x28,x19,[x29]
add x20,x20,#1
L24:
mov x28,x17
cbnz x28,L23
L25:
stp x16,x27,[x23],#16
str x19,[x2,x11,lsl #3]
add x19,x19,#1
extr x28,x13,x12,#31
ubfx x29,x14,#0,#28
extr x29,x29,x13,#31
umulh x27,x28,x1
umulh x16,x29,x6
add x27,x27,x16
madd x27,x28,x4,x27
madd x27,x29,x7,x27
lsr x11,x27,x24
ldr x16,[x2,x11,lsl #3]
cbz x16,L28
mov x28,x16
L26:
sub x29,x28,#1
add x29,x3,x29,lsl #4
ldp x17,x22,[x29]
cmp x22,x27
b.ne L27
add x29,x5,x20,lsl #4
stp x28,x19,[x29]
add x20,x20,#1
L27:
mov x28,x17
cbnz x28,L26
L28:
stp x16,x27,[x23],#16
str x19,[x2,x11,lsl #3]
add x19,x19,#1
subs x21,x21,#1
b.ne L16
L29:
ldr x21,[sp,#112]
cbz x21,L34
L30:
ldp x8,x9,[x0],#32
ldr x10,[x0,#-16]
extr x28,x9,x8,#31
ubfx x29,x10,#0,#28
extr x29,x29,x9,#31
umulh x27,x28,x1
umulh x16,x29,x6
add x27,x27,x16
madd x27,x28,x4,x27
madd x27,x29,x7,x27
lsr x11,x27,x24
ldr x16,[x2,x11,lsl #3]
cbz x16,L33
mov x28,x16
L31:
sub x29,x28,#1
add x29,x3,x29,lsl #4
ldp x17,x22,[x29]
cmp x22,x27
b.ne L32
add x29,x5,x20,lsl #4
stp x28,x19,[x29]
add x20,x20,#1
L32:
mov x28,x17
cbnz x28,L31
L33:
stp x16,x27,[x23],#16
str x19,[x2,x11,lsl #3]
add x19,x19,#1
subs x21,x21,#1
b.ne L30
L34:
ldp x4,x6,[sp,#96]
str x19,[x4]
str x20,[x6]
ldp x19,x20,[sp,#0]
ldp x21,x22,[sp,#16]
ldp x23,x24,[sp,#32]
ldp x25,x26,[sp,#48]
ldp x27,x28,[sp,#64]
ldp x29,x30,[sp,#80]
add sp,sp,#128
L35:
ret
.globl _chain_hash_tag165_cmp_v65_asm
_chain_hash_tag165_cmp_v65_asm:
ldp x4,x5,[x0]
ldp x6,x7,[x1]
eor x8,x4,x6
eor x9,x5,x7
orr x8,x8,x9
cbnz x8,L36
ldp x4,x5,[x0,#16]
ldp x6,x7,[x1,#16]
ubfx x8,x4,#0,#36
ubfx x9,x6,#0,#36
cmp x8,x9
b.ne L36
extr x10,x5,x4,#36
lsr x11,x5,#36
extr x12,x7,x6,#36
lsr x13,x7,#36
stp x10,x11,[x2]
stp x12,x13,[x2,#16]
mov x0,#1
ret
L36:
mov x0,#0
ret
.globl _v65_ch_zero64_ls64_asm
_v65_ch_zero64_ls64_asm:
cbz x1,L40
mov x2,#0
mov x3,#0
mov x4,#0
mov x5,#0
mov x6,#0
mov x7,#0
mov x8,#0
mov x9,#0
and x16,x1,#31
lsr x1,x1,#5
cbz x1,L38
L37:
st64b x2,[x0]
add x0,x0,#64
st64b x2,[x0]
add x0,x0,#64
st64b x2,[x0]
add x0,x0,#64
st64b x2,[x0]
add x0,x0,#64
st64b x2,[x0]
add x0,x0,#64
st64b x2,[x0]
add x0,x0,#64
st64b x2,[x0]
add x0,x0,#64
st64b x2,[x0]
add x0,x0,#64
st64b x2,[x0]
add x0,x0,#64
st64b x2,[x0]
add x0,x0,#64
st64b x2,[x0]
add x0,x0,#64
st64b x2,[x0]
add x0,x0,#64
st64b x2,[x0]
add x0,x0,#64
st64b x2,[x0]
add x0,x0,#64
st64b x2,[x0]
add x0,x0,#64
st64b x2,[x0]
add x0,x0,#64
st64b x2,[x0]
add x0,x0,#64
st64b x2,[x0]
add x0,x0,#64
st64b x2,[x0]
add x0,x0,#64
st64b x2,[x0]
add x0,x0,#64
st64b x2,[x0]
add x0,x0,#64
st64b x2,[x0]
add x0,x0,#64
st64b x2,[x0]
add x0,x0,#64
st64b x2,[x0]
add x0,x0,#64
st64b x2,[x0]
add x0,x0,#64
st64b x2,[x0]
add x0,x0,#64
st64b x2,[x0]
add x0,x0,#64
st64b x2,[x0]
add x0,x0,#64
st64b x2,[x0]
add x0,x0,#64
st64b x2,[x0]
add x0,x0,#64
st64b x2,[x0]
add x0,x0,#64
st64b x2,[x0]
add x0,x0,#64
subs x1,x1,#1
b.ne L37
L38:
cbz x16,L40
L39:
st64b x2,[x0]
add x0,x0,#64
subs x16,x16,#1
b.ne L39
L40:
ret
.globl _v69_ckpt_768b_copy_ls64_asm
_v69_ckpt_768b_copy_ls64_asm:
ld64b x8,[x1]
st64b x8,[x0]
add x1,x1,#64
add x0,x0,#64
ld64b x8,[x1]
st64b x8,[x0]
add x1,x1,#64
add x0,x0,#64
ld64b x8,[x1]
st64b x8,[x0]
add x1,x1,#64
add x0,x0,#64
ld64b x8,[x1]
st64b x8,[x0]
add x1,x1,#64
add x0,x0,#64
ld64b x8,[x1]
st64b x8,[x0]
add x1,x1,#64
add x0,x0,#64
ld64b x8,[x1]
st64b x8,[x0]
add x1,x1,#64
add x0,x0,#64
ld64b x8,[x1]
st64b x8,[x0]
add x1,x1,#64
add x0,x0,#64
ld64b x8,[x1]
st64b x8,[x0]
add x1,x1,#64
add x0,x0,#64
ld64b x8,[x1]
st64b x8,[x0]
add x1,x1,#64
add x0,x0,#64
ld64b x8,[x1]
st64b x8,[x0]
add x1,x1,#64
add x0,x0,#64
ld64b x8,[x1]
st64b x8,[x0]
add x1,x1,#64
add x0,x0,#64
ld64b x8,[x1]
st64b x8,[x0]
ret
.globl _v69_comb_loc_load1152_unpack768_ls64_asm
_v69_comb_loc_load1152_unpack768_ls64_asm:
lsl x16,x2,#10
add x16,x16,x2,lsl #7
add x1,x1,x16
mov x14,#0
mov x15,#0
ldp x8,x9,[x1]
ldp x10,x11,[x1,#16]
ldp x12,x13,[x1,#32]
st64b x8,[x0]
add x0,x0,#64
ldp x8,x9,[x1,#48]
ldp x10,x11,[x1,#64]
ldp x12,x13,[x1,#80]
st64b x8,[x0]
add x0,x0,#64
ldp x8,x9,[x1,#96]
ldp x10,x11,[x1,#112]
ldp x12,x13,[x1,#128]
st64b x8,[x0]
add x0,x0,#64
ldp x8,x9,[x1,#144]
ldp x10,x11,[x1,#160]
ldp x12,x13,[x1,#176]
st64b x8,[x0]
add x0,x0,#64
ldp x8,x9,[x1,#192]
ldp x10,x11,[x1,#208]
ldp x12,x13,[x1,#224]
st64b x8,[x0]
add x0,x0,#64
ldp x8,x9,[x1,#240]
ldp x10,x11,[x1,#256]
ldp x12,x13,[x1,#272]
st64b x8,[x0]
add x0,x0,#64
ldp x8,x9,[x1,#288]
ldp x10,x11,[x1,#304]
ldp x12,x13,[x1,#320]
st64b x8,[x0]
add x0,x0,#64
ldp x8,x9,[x1,#336]
ldp x10,x11,[x1,#352]
ldp x12,x13,[x1,#368]
st64b x8,[x0]
add x0,x0,#64
add x1,x1,#384
ldp x8,x9,[x1]
ldp x10,x11,[x1,#16]
ldp x12,x13,[x1,#32]
st64b x8,[x0]
add x0,x0,#64
ldp x8,x9,[x1,#48]
ldp x10,x11,[x1,#64]
ldp x12,x13,[x1,#80]
st64b x8,[x0]
add x0,x0,#64
ldp x8,x9,[x1,#96]
ldp x10,x11,[x1,#112]
ldp x12,x13,[x1,#128]
st64b x8,[x0]
add x0,x0,#64
ldp x8,x9,[x1,#144]
ldp x10,x11,[x1,#160]
ldp x12,x13,[x1,#176]
st64b x8,[x0]
add x0,x0,#64
ldp x8,x9,[x1,#192]
ldp x10,x11,[x1,#208]
ldp x12,x13,[x1,#224]
st64b x8,[x0]
add x0,x0,#64
ldp x8,x9,[x1,#240]
ldp x10,x11,[x1,#256]
ldp x12,x13,[x1,#272]
st64b x8,[x0]
add x0,x0,#64
ldp x8,x9,[x1,#288]
ldp x10,x11,[x1,#304]
ldp x12,x13,[x1,#320]
st64b x8,[x0]
add x0,x0,#64
ldp x8,x9,[x1,#336]
ldp x10,x11,[x1,#352]
ldp x12,x13,[x1,#368]
st64b x8,[x0]
add x0,x0,#64
add x1,x1,#384
ldp x8,x9,[x1]
ldp x10,x11,[x1,#16]
ldp x12,x13,[x1,#32]
st64b x8,[x0]
add x0,x0,#64
ldp x8,x9,[x1,#48]
ldp x10,x11,[x1,#64]
ldp x12,x13,[x1,#80]
st64b x8,[x0]
add x0,x0,#64
ldp x8,x9,[x1,#96]
ldp x10,x11,[x1,#112]
ldp x12,x13,[x1,#128]
st64b x8,[x0]
add x0,x0,#64
ldp x8,x9,[x1,#144]
ldp x10,x11,[x1,#160]
ldp x12,x13,[x1,#176]
st64b x8,[x0]
add x0,x0,#64
ldp x8,x9,[x1,#192]
ldp x10,x11,[x1,#208]
ldp x12,x13,[x1,#224]
st64b x8,[x0]
add x0,x0,#64
ldp x8,x9,[x1,#240]
ldp x10,x11,[x1,#256]
ldp x12,x13,[x1,#272]
st64b x8,[x0]
add x0,x0,#64
ldp x8,x9,[x1,#288]
ldp x10,x11,[x1,#304]
ldp x12,x13,[x1,#320]
st64b x8,[x0]
add x0,x0,#64
ldp x8,x9,[x1,#336]
ldp x10,x11,[x1,#352]
ldp x12,x13,[x1,#368]
st64b x8,[x0]
ret
.globl _hash_p64_k18_asm
_hash_p64_k18_asm:
mov x2,#59
mul x7,x0,x0
umulh x16,x0,x0
mul x17,x16,x2
umulh x6,x16,x2
adds x7,x7,x17
adc x6,x6,xzr
mul x6,x6,x2
adds x3,x7,x6
csel x17,x2,xzr,hs
add x3,x3,x17
mul x7,x3,x0
umulh x16,x3,x0
mul x17,x16,x2
umulh x6,x16,x2
adds x7,x7,x17
adc x6,x6,xzr
mul x6,x6,x2
adds x4,x7,x6
csel x17,x2,xzr,hs
add x4,x4,x17
mul x7,x3,x3
umulh x16,x3,x3
mul x17,x16,x2
umulh x6,x16,x2
adds x7,x7,x17
adc x6,x6,xzr
mul x6,x6,x2
adds x5,x7,x6
csel x17,x2,xzr,hs
add x5,x5,x17
ld64b x8,[x1]
mul x7,x8,x0
umulh x16,x8,x0
adds x7,x7,x9
adc x16,x16,xzr
mul x17,x16,x2
umulh x8,x16,x2
adds x7,x7,x17
adc x8,x8,xzr
mul x8,x8,x2
adds x6,x7,x8
csel x17,x2,xzr,hs
add x6,x6,x17
mul x7,x6,x5
umulh x16,x6,x5
mul x8,x10,x4
umulh x9,x10,x4
adds x7,x7,x8
adcs x16,x16,x9
adc x17,xzr,xzr
mul x8,x11,x3
umulh x9,x11,x3
adds x7,x7,x8
adcs x16,x16,x9
adc x17,x17,xzr
mul x8,x12,x0
umulh x9,x12,x0
adds x7,x7,x8
adcs x16,x16,x9
adc x17,x17,xzr
adds x7,x7,x13
adcs x16,x16,xzr
adc x17,x17,xzr
mul x8,x16,x2
umulh x9,x16,x2
adds x7,x7,x8
adc x9,x9,xzr
madd x9,x17,x2,x9
mul x9,x9,x2
adds x6,x7,x9
csel x8,x2,xzr,hs
add x6,x6,x8
ldp x10,x11,[x1,#64]
mul x7,x6,x5
umulh x16,x6,x5
mul x8,x14,x4
umulh x9,x14,x4
adds x7,x7,x8
adcs x16,x16,x9
adc x17,xzr,xzr
mul x8,x15,x3
umulh x9,x15,x3
adds x7,x7,x8
adcs x16,x16,x9
adc x17,x17,xzr
mul x8,x10,x0
umulh x9,x10,x0
adds x7,x7,x8
adcs x16,x16,x9
adc x17,x17,xzr
adds x7,x7,x11
adcs x16,x16,xzr
adc x17,x17,xzr
mul x8,x16,x2
umulh x9,x16,x2
adds x7,x7,x8
adc x9,x9,xzr
madd x9,x17,x2,x9
mul x9,x9,x2
adds x6,x7,x9
csel x8,x2,xzr,hs
add x6,x6,x8
ldp x10,x11,[x1,#80]
ldp x12,x13,[x1,#96]
mul x7,x6,x5
umulh x16,x6,x5
mul x8,x10,x4
umulh x9,x10,x4
adds x7,x7,x8
adcs x16,x16,x9
adc x17,xzr,xzr
mul x8,x11,x3
umulh x9,x11,x3
adds x7,x7,x8
adcs x16,x16,x9
adc x17,x17,xzr
mul x8,x12,x0
umulh x9,x12,x0
adds x7,x7,x8
adcs x16,x16,x9
adc x17,x17,xzr
adds x7,x7,x13
adcs x16,x16,xzr
adc x17,x17,xzr
mul x8,x16,x2
umulh x9,x16,x2
adds x7,x7,x8
adc x9,x9,xzr
madd x9,x17,x2,x9
mul x9,x9,x2
adds x6,x7,x9
csel x8,x2,xzr,hs
add x6,x6,x8
ldp x10,x11,[x1,#112]
ldp x12,x13,[x1,#128]
mul x7,x6,x5
umulh x16,x6,x5
mul x8,x10,x4
umulh x9,x10,x4
adds x7,x7,x8
adcs x16,x16,x9
adc x17,xzr,xzr
mul x8,x11,x3
umulh x9,x11,x3
adds x7,x7,x8
adcs x16,x16,x9
adc x17,x17,xzr
mul x8,x12,x0
umulh x9,x12,x0
adds x7,x7,x8
adcs x16,x16,x9
adc x17,x17,xzr
adds x7,x7,x13
adcs x16,x16,xzr
adc x17,x17,xzr
mul x8,x16,x2
umulh x9,x16,x2
adds x7,x7,x8
adc x9,x9,xzr
madd x9,x17,x2,x9
mul x9,x9,x2
adds x6,x7,x9
csel x8,x2,xzr,hs
add x6,x6,x8
adds x7,x6,x2
csel x0,x7,x6,hs
ret
.globl _tbld_cmq10_128r_fill_v77_ls64_asm
_tbld_cmq10_128r_fill_v77_ls64_asm:
cbz x1,L44
sub sp,sp,#112
stp x19,x20,[sp,#0]
stp x21,x22,[sp,#16]
stp x23,x24,[sp,#32]
stp x25,x26,[sp,#48]
stp x27,x28,[sp,#64]
stp x29,x30,[sp,#80]
and x16,x1,#1
stp x2,x16,[sp,#96]
mov x24,x0
lsr x25,x1,#1
mov x26,x4
mov x17,x2
mov x16,x3
ldp x19,x20,[x17,#64]
ldp x21,x22,[x16,#64]
ldp x23,x28,[x26,#48]
ldp x29,x30,[x26,#64]
ld64b x0,[x17]
ld64b x8,[x16]
cbz x25,L42
L41:
st64b x0,[x24]
stp x19,x20,[x24,#64]
add x24,x24,#128
add x0,x0,x8
add x1,x1,x9
add x2,x2,x10
add x3,x3,x11
add x4,x4,x12
add x5,x5,x13
add x6,x6,x14
add x7,x7,x15
add x19,x19,x21
add x20,x20,x22
ldp x16,x17,[x26,#0]
subs x27,x0,x16
csel x0,x27,x0,hs
subs x27,x1,x17
csel x1,x27,x1,hs
ldp x16,x17,[x26,#16]
subs x27,x2,x16
csel x2,x27,x2,hs
subs x27,x3,x17
csel x3,x27,x3,hs
ldp x16,x17,[x26,#32]
subs x27,x4,x16
csel x4,x27,x4,hs
subs x27,x5,x17
csel x5,x27,x5,hs
subs x27,x6,x23
csel x6,x27,x6,hs
subs x27,x7,x28
csel x7,x27,x7,hs
subs x27,x19,x29
csel x19,x27,x19,hs
subs x27,x20,x30
csel x20,x27,x20,hs
st64b x0,[x24]
stp x19,x20,[x24,#64]
add x24,x24,#128
add x0,x0,x8
add x1,x1,x9
add x2,x2,x10
add x3,x3,x11
add x4,x4,x12
add x5,x5,x13
add x6,x6,x14
add x7,x7,x15
add x19,x19,x21
add x20,x20,x22
ldp x16,x17,[x26,#0]
subs x27,x0,x16
csel x0,x27,x0,hs
subs x27,x1,x17
csel x1,x27,x1,hs
ldp x16,x17,[x26,#16]
subs x27,x2,x16
csel x2,x27,x2,hs
subs x27,x3,x17
csel x3,x27,x3,hs
ldp x16,x17,[x26,#32]
subs x27,x4,x16
csel x4,x27,x4,hs
subs x27,x5,x17
csel x5,x27,x5,hs
subs x27,x6,x23
csel x6,x27,x6,hs
subs x27,x7,x28
csel x7,x27,x7,hs
subs x27,x19,x29
csel x19,x27,x19,hs
subs x27,x20,x30
csel x20,x27,x20,hs
subs x25,x25,#1
b.ne L41
L42:
ldr x25,[sp,#104]
cbz x25,L43
st64b x0,[x24]
stp x19,x20,[x24,#64]
add x24,x24,#128
add x0,x0,x8
add x1,x1,x9
add x2,x2,x10
add x3,x3,x11
add x4,x4,x12
add x5,x5,x13
add x6,x6,x14
add x7,x7,x15
add x19,x19,x21
add x20,x20,x22
ldp x16,x17,[x26,#0]
subs x27,x0,x16
csel x0,x27,x0,hs
subs x27,x1,x17
csel x1,x27,x1,hs
ldp x16,x17,[x26,#16]
subs x27,x2,x16
csel x2,x27,x2,hs
subs x27,x3,x17
csel x3,x27,x3,hs
ldp x16,x17,[x26,#32]
subs x27,x4,x16
csel x4,x27,x4,hs
subs x27,x5,x17
csel x5,x27,x5,hs
subs x27,x6,x23
csel x6,x27,x6,hs
subs x27,x7,x28
csel x7,x27,x7,hs
subs x27,x19,x29
csel x19,x27,x19,hs
subs x27,x20,x30
csel x20,x27,x20,hs
L43:
ldr x17,[sp,#96]
st64b x0,[x17]
stp x19,x20,[x17,#64]
ldp x19,x20,[sp,#0]
ldp x21,x22,[sp,#16]
ldp x23,x24,[sp,#32]
ldp x25,x26,[sp,#48]
ldp x27,x28,[sp,#64]
ldp x29,x30,[sp,#80]
add sp,sp,#112
L44:
ret
.globl _tbld_modp6_fill_v77_ls64_asm
_tbld_modp6_fill_v77_ls64_asm:
cbz x1,L48
sub sp,sp,#96
stp x19,x20,[sp,#0]
stp x21,x22,[sp,#16]
stp x23,x24,[sp,#32]
stp x25,x26,[sp,#48]
stp x27,x28,[sp,#64]
stp x29,x30,[sp,#80]
mov x25,x0
lsr x26,x1,#2
and x29,x1,#3
mov x27,x2
mov x28,x3
mov x30,x4
ldp x19,x20,[x30,#0]
ldp x21,x22,[x30,#16]
ldp x23,x24,[x30,#32]
ld64b x0,[x27]
mov x6,xzr
mov x7,xzr
ld64b x8,[x28]
lsr x16,x24,#1
cmp x13,x16
b.hi Lmp_gt_init
cbz x26,Lmp_le_tchk
Lmp_le_loop:
st64b x0,[x25]
add x25,x25,#64
adds x0,x0,x8
adcs x1,x1,x9
adcs x2,x2,x10
adcs x3,x3,x11
adcs x4,x4,x12
adc x5,x5,x13
cmp x5,x24
b.lo Lmp_le_n0
b.hi Lmp_le_s0
subs xzr,x0,x19
sbcs xzr,x1,x20
sbcs xzr,x2,x21
sbcs xzr,x3,x22
sbcs xzr,x4,x23
sbcs xzr,x5,x24
b.lo Lmp_le_n0
Lmp_le_s0:
subs x0,x0,x19
sbcs x1,x1,x20
sbcs x2,x2,x21
sbcs x3,x3,x22
sbcs x4,x4,x23
sbc x5,x5,x24
Lmp_le_n0:
st64b x0,[x25]
add x25,x25,#64
adds x0,x0,x8
adcs x1,x1,x9
adcs x2,x2,x10
adcs x3,x3,x11
adcs x4,x4,x12
adc x5,x5,x13
cmp x5,x24
b.lo Lmp_le_n1
b.hi Lmp_le_s1
subs xzr,x0,x19
sbcs xzr,x1,x20
sbcs xzr,x2,x21
sbcs xzr,x3,x22
sbcs xzr,x4,x23
sbcs xzr,x5,x24
b.lo Lmp_le_n1
Lmp_le_s1:
subs x0,x0,x19
sbcs x1,x1,x20
sbcs x2,x2,x21
sbcs x3,x3,x22
sbcs x4,x4,x23
sbc x5,x5,x24
Lmp_le_n1:
st64b x0,[x25]
add x25,x25,#64
adds x0,x0,x8
adcs x1,x1,x9
adcs x2,x2,x10
adcs x3,x3,x11
adcs x4,x4,x12
adc x5,x5,x13
cmp x5,x24
b.lo Lmp_le_n2
b.hi Lmp_le_s2
subs xzr,x0,x19
sbcs xzr,x1,x20
sbcs xzr,x2,x21
sbcs xzr,x3,x22
sbcs xzr,x4,x23
sbcs xzr,x5,x24
b.lo Lmp_le_n2
Lmp_le_s2:
subs x0,x0,x19
sbcs x1,x1,x20
sbcs x2,x2,x21
sbcs x3,x3,x22
sbcs x4,x4,x23
sbc x5,x5,x24
Lmp_le_n2:
st64b x0,[x25]
add x25,x25,#64
adds x0,x0,x8
adcs x1,x1,x9
adcs x2,x2,x10
adcs x3,x3,x11
adcs x4,x4,x12
adc x5,x5,x13
cmp x5,x24
b.lo Lmp_le_n3
b.hi Lmp_le_s3
subs xzr,x0,x19
sbcs xzr,x1,x20
sbcs xzr,x2,x21
sbcs xzr,x3,x22
sbcs xzr,x4,x23
sbcs xzr,x5,x24
b.lo Lmp_le_n3
Lmp_le_s3:
subs x0,x0,x19
sbcs x1,x1,x20
sbcs x2,x2,x21
sbcs x3,x3,x22
sbcs x4,x4,x23
sbc x5,x5,x24
Lmp_le_n3:
subs x26,x26,#1
b.ne Lmp_le_loop
Lmp_le_tchk:
cbz x29,L47
Lmp_le_t:
st64b x0,[x25]
add x25,x25,#64
adds x0,x0,x8
adcs x1,x1,x9
adcs x2,x2,x10
adcs x3,x3,x11
adcs x4,x4,x12
adc x5,x5,x13
cmp x5,x24
b.lo Lmp_le_tn
b.hi Lmp_le_ts
subs xzr,x0,x19
sbcs xzr,x1,x20
sbcs xzr,x2,x21
sbcs xzr,x3,x22
sbcs xzr,x4,x23
sbcs xzr,x5,x24
b.lo Lmp_le_tn
Lmp_le_ts:
subs x0,x0,x19
sbcs x1,x1,x20
sbcs x2,x2,x21
sbcs x3,x3,x22
sbcs x4,x4,x23
sbc x5,x5,x24
Lmp_le_tn:
subs x29,x29,#1
b.ne Lmp_le_t
b L47
Lmp_gt_init:
subs x19,x19,x8
sbcs x20,x20,x9
sbcs x21,x21,x10
sbcs x22,x22,x11
sbcs x23,x23,x12
sbc x24,x24,x13
ldp x8,x9,[x30,#0]
ldp x10,x11,[x30,#16]
ldp x12,x13,[x30,#32]
cbz x26,Lmp_gt_tchk
Lmp_gt_loop:
st64b x0,[x25]
add x25,x25,#64
subs x0,x0,x19
sbcs x1,x1,x20
sbcs x2,x2,x21
sbcs x3,x3,x22
sbcs x4,x4,x23
sbcs x5,x5,x24
b.hs Lmp_gt_n0
adds x0,x0,x8
adcs x1,x1,x9
adcs x2,x2,x10
adcs x3,x3,x11
adcs x4,x4,x12
adc x5,x5,x13
Lmp_gt_n0:
st64b x0,[x25]
add x25,x25,#64
subs x0,x0,x19
sbcs x1,x1,x20
sbcs x2,x2,x21
sbcs x3,x3,x22
sbcs x4,x4,x23
sbcs x5,x5,x24
b.hs Lmp_gt_n1
adds x0,x0,x8
adcs x1,x1,x9
adcs x2,x2,x10
adcs x3,x3,x11
adcs x4,x4,x12
adc x5,x5,x13
Lmp_gt_n1:
st64b x0,[x25]
add x25,x25,#64
subs x0,x0,x19
sbcs x1,x1,x20
sbcs x2,x2,x21
sbcs x3,x3,x22
sbcs x4,x4,x23
sbcs x5,x5,x24
b.hs Lmp_gt_n2
adds x0,x0,x8
adcs x1,x1,x9
adcs x2,x2,x10
adcs x3,x3,x11
adcs x4,x4,x12
adc x5,x5,x13
Lmp_gt_n2:
st64b x0,[x25]
add x25,x25,#64
subs x0,x0,x19
sbcs x1,x1,x20
sbcs x2,x2,x21
sbcs x3,x3,x22
sbcs x4,x4,x23
sbcs x5,x5,x24
b.hs Lmp_gt_n3
adds x0,x0,x8
adcs x1,x1,x9
adcs x2,x2,x10
adcs x3,x3,x11
adcs x4,x4,x12
adc x5,x5,x13
Lmp_gt_n3:
subs x26,x26,#1
b.ne Lmp_gt_loop
Lmp_gt_tchk:
cbz x29,L47
Lmp_gt_t:
st64b x0,[x25]
add x25,x25,#64
subs x0,x0,x19
sbcs x1,x1,x20
sbcs x2,x2,x21
sbcs x3,x3,x22
sbcs x4,x4,x23
sbcs x5,x5,x24
b.hs Lmp_gt_tn
adds x0,x0,x8
adcs x1,x1,x9
adcs x2,x2,x10
adcs x3,x3,x11
adcs x4,x4,x12
adc x5,x5,x13
Lmp_gt_tn:
subs x29,x29,#1
b.ne Lmp_gt_t
L47:
st64b x0,[x27]
ldp x19,x20,[sp,#0]
ldp x21,x22,[sp,#16]
ldp x23,x24,[sp,#32]
ldp x25,x26,[sp,#48]
ldp x27,x28,[sp,#64]
ldp x29,x30,[sp,#80]
add sp,sp,#96
L48:
ret
.p2align 4
.globl _tbld_tab3_fill_v77_ls64_asm
_tbld_tab3_fill_v77_ls64_asm:
cbz x1,L53
sub sp,sp,#64
stp x19,x20,[sp,#0]
stp x21,x22,[sp,#16]
stp x23,x24,[sp,#32]
stp x25,x26,[sp,#48]
mov x19,x0
ldr x20,[x2,#0]
mov x21,x3
mov x22,x4
mov x23,x5
mov x24,x2
lsr x25,x1,#3
and x26,x1,#7
cbz x25,L50
L49:
add x20,x20,x21
lsr x16,x20,#30
eor x0,x20,x16
mul x0,x0,x22
lsr x16,x0,#27
eor x0,x0,x16
mul x0,x0,x23
lsr x16,x0,#31
eor x0,x0,x16
add x20,x20,x21
lsr x16,x20,#30
eor x1,x20,x16
mul x1,x1,x22
lsr x16,x1,#27
eor x1,x1,x16
mul x1,x1,x23
lsr x16,x1,#31
eor x1,x1,x16
add x20,x20,x21
lsr x16,x20,#30
eor x2,x20,x16
mul x2,x2,x22
lsr x16,x2,#27
eor x2,x2,x16
mul x2,x2,x23
lsr x16,x2,#31
eor x2,x2,x16
add x20,x20,x21
lsr x16,x20,#30
eor x3,x20,x16
mul x3,x3,x22
lsr x16,x3,#27
eor x3,x3,x16
mul x3,x3,x23
lsr x16,x3,#31
eor x3,x3,x16
add x20,x20,x21
lsr x16,x20,#30
eor x4,x20,x16
mul x4,x4,x22
lsr x16,x4,#27
eor x4,x4,x16
mul x4,x4,x23
lsr x16,x4,#31
eor x4,x4,x16
add x20,x20,x21
lsr x16,x20,#30
eor x5,x20,x16
mul x5,x5,x22
lsr x16,x5,#27
eor x5,x5,x16
mul x5,x5,x23
lsr x16,x5,#31
eor x5,x5,x16
add x20,x20,x21
lsr x16,x20,#30
eor x6,x20,x16
mul x6,x6,x22
lsr x16,x6,#27
eor x6,x6,x16
mul x6,x6,x23
lsr x16,x6,#31
eor x6,x6,x16
add x20,x20,x21
lsr x16,x20,#30
eor x7,x20,x16
mul x7,x7,x22
lsr x16,x7,#27
eor x7,x7,x16
mul x7,x7,x23
lsr x16,x7,#31
eor x7,x7,x16
st64b x0,[x19]
add x19,x19,#64
subs x25,x25,#1
b.ne L49
L50:
cbz x26,L52
L51:
add x20,x20,x21
lsr x16,x20,#30
eor x8,x20,x16
mul x8,x8,x22
lsr x16,x8,#27
eor x8,x8,x16
mul x8,x8,x23
lsr x16,x8,#31
eor x8,x8,x16
str x8,[x19],#8
subs x26,x26,#1
b.ne L51
L52:
str x20,[x24,#0]
ldp x19,x20,[sp,#0]
ldp x21,x22,[sp,#16]
ldp x23,x24,[sp,#32]
ldp x25,x26,[sp,#48]
add sp,sp,#64
L53:
ret
.globl _fp381_sub6_modp_asm
_fp381_sub6_modp_asm:
ldp x4,x5,[x1]
ldp x6,x7,[x1,#16]
ldp x8,x9,[x1,#32]
ldp x10,x11,[x2]
ldp x12,x13,[x2,#16]
ldp x14,x15,[x2,#32]
subs x4,x4,x10
sbcs x5,x5,x11
sbcs x6,x6,x12
sbcs x7,x7,x13
sbcs x8,x8,x14
sbcs x9,x9,x15
b.hs L54
ldp x10,x11,[x3]
ldp x12,x13,[x3,#16]
ldp x14,x15,[x3,#32]
adds x4,x4,x10
adcs x5,x5,x11
adcs x6,x6,x12
adcs x7,x7,x13
adcs x8,x8,x14
adc x9,x9,x15
L54:
stp x4,x5,[x0]
stp x6,x7,[x0,#16]
stp x8,x9,[x0,#32]
ret
.globl _coalesce_req16_dedup_asm
_coalesce_req16_dedup_asm:
cbz x3,L58
ldp x4,x5,[x0],#16
stp x4,xzr,[x1],#16
stp xzr,x5,[x2],#16
mov x6,#0
mov x7,#1
subs x3,x3,#1
b.eq L57
L55:
ldp x8,x9,[x0],#16
cmp x8,x4
b.eq L56
mov x4,x8
mov x6,x7
add x7,x7,#1
stp x8,xzr,[x1],#16
L56:
stp x6,x9,[x2],#16
subs x3,x3,#1
b.ne L55
L57:
mov x0,x7
ret
L58:
mov x0,#0
ret
.globl _part_comb_resp1152_v60_ls64_asm
_part_comb_resp1152_v60_ls64_asm:
cbz x3,L60
sub sp,sp,#48
stp x19,x20,[sp]
stp x21,x22,[sp,#16]
stp x23,x24,[sp,#32]
mov x19,x0
mov x20,x1
mov x21,x2
mov x22,x3
L59:
ldr x23,[x20],#8
and x23,x23,#4095
ldr x24,[x21,x23,lsl #3]
ld64b x0,[x19]
add x19,x19,#64
ld64b x8,[x19]
add x19,x19,#64
st64b x0,[x24]
add x24,x24,#64
st64b x8,[x24]
add x24,x24,#64
ld64b x0,[x19]
add x19,x19,#64
ld64b x8,[x19]
add x19,x19,#64
st64b x0,[x24]
add x24,x24,#64
st64b x8,[x24]
add x24,x24,#64
ld64b x0,[x19]
add x19,x19,#64
ld64b x8,[x19]
add x19,x19,#64
st64b x0,[x24]
add x24,x24,#64
st64b x8,[x24]
add x24,x24,#64
ld64b x0,[x19]
add x19,x19,#64
ld64b x8,[x19]
add x19,x19,#64
st64b x0,[x24]
add x24,x24,#64
st64b x8,[x24]
add x24,x24,#64
ld64b x0,[x19]
add x19,x19,#64
ld64b x8,[x19]
add x19,x19,#64
st64b x0,[x24]
add x24,x24,#64
st64b x8,[x24]
add x24,x24,#64
ld64b x0,[x19]
add x19,x19,#64
ld64b x8,[x19]
add x19,x19,#64
st64b x0,[x24]
add x24,x24,#64
st64b x8,[x24]
add x24,x24,#64
ld64b x0,[x19]
add x19,x19,#64
ld64b x8,[x19]
add x19,x19,#64
st64b x0,[x24]
add x24,x24,#64
st64b x8,[x24]
add x24,x24,#64
ld64b x0,[x19]
add x19,x19,#64
ld64b x8,[x19]
add x19,x19,#64
st64b x0,[x24]
add x24,x24,#64
st64b x8,[x24]
add x24,x24,#64
ld64b x0,[x19]
add x19,x19,#64
ld64b x8,[x19]
add x19,x19,#64
st64b x0,[x24]
add x24,x24,#64
st64b x8,[x24]
add x24,x24,#64
str x24,[x21,x23,lsl #3]
subs x22,x22,#1
b.ne L59
ldp x19,x20,[sp]
ldp x21,x22,[sp,#16]
ldp x23,x24,[sp,#32]
add sp,sp,#48
L60:
ret
.globl _ntt60_tw_gen_fused_step_asm
_ntt60_tw_gen_fused_step_asm:
cbz x1,L62
sub sp,sp,#48
stp x19,x20,[sp]
stp x21,x22,[sp,#16]
stp x23,x24,[sp,#32]
mov x19,x0
mov x20,x1
mov x21,x2
lsr x22,x5,#1
neg x23,x22
movz x24,#0x8000,lsl #48
L61:
sub x8,x21,x5
cmp x21,x22
csel x21,x8,x21,gt
add x8,x21,x5
cmp x21,x23
csel x21,x8,x21,lt
add x9,x21,x5
cmp x21,#0
csel x9,x9,x21,lt
mul x10,x9,x6
mul x11,x9,x7
umulh x12,x9,x7
adds x11,x11,x24
adc x12,x12,x10
mul x13,x12,x5
neg x13,x13
add x8,x12,#1
cmp x13,x22
csel x12,x8,x12,gt
sub x8,x12,#1
cmp x13,x23
csel x12,x8,x12,lt
stp x21,x12,[x19],#16
smulh x16,x21,x4
mul x17,x21,x3
msub x21,x16,x5,x17
subs x20,x20,#1
b.ne L61
ldp x19,x20,[sp]
ldp x21,x22,[sp,#16]
ldp x23,x24,[sp,#32]
add sp,sp,#48
L62:
ret
.globl _fp381_mul_mont_v65_asm
_fp381_mul_mont_v65_asm:
sub sp,sp,#112
stp x19,x20,[sp]
stp x21,x22,[sp,#16]
stp x23,x24,[sp,#32]
stp x25,x26,[sp,#48]
stp x27,x28,[sp,#64]
stp x29,x30,[sp,#80]
stp x0,x4,[sp,#96]
mov x29,x1
mov x30,x3
ldp x19,x20,[x2]
ldp x21,x22,[x2,#16]
ldp x23,x24,[x2,#32]
mov x0,#0
mov x1,#0
mov x2,#0
mov x3,#0
mov x4,#0
mov x5,#0
mov x6,#0
mov x28,#6
L63:
ldr x25,[x29],#8
mul x7,x25,x19
mul x8,x25,x20
mul x9,x25,x21
mul x10,x25,x22
mul x11,x25,x23
mul x12,x25,x24
adds x0,x0,x7
adcs x1,x1,x8
adcs x2,x2,x9
adcs x3,x3,x10
adcs x4,x4,x11
adcs x5,x5,x12
adc x6,x6,xzr
umulh x7,x25,x19
umulh x8,x25,x20
umulh x9,x25,x21
umulh x10,x25,x22
umulh x11,x25,x23
umulh x12,x25,x24
adds x1,x1,x7
adcs x2,x2,x8
adcs x3,x3,x9
adcs x4,x4,x10
adcs x5,x5,x11
adc x6,x6,x12
ldr x26,[sp,#104]
mul x25,x0,x26
ldp x13,x14,[x30]
ldp x15,x16,[x30,#16]
ldp x17,x27,[x30,#32]
mul x7,x25,x13
mul x8,x25,x14
mul x9,x25,x15
mul x10,x25,x16
mul x11,x25,x17
mul x12,x25,x27
adds x7,x0,x7
adcs x0,x1,x8
adcs x1,x2,x9
adcs x2,x3,x10
adcs x3,x4,x11
adcs x4,x5,x12
adc x5,x6,xzr
umulh x7,x25,x13
umulh x8,x25,x14
umulh x9,x25,x15
umulh x10,x25,x16
umulh x11,x25,x17
umulh x12,x25,x27
adds x0,x0,x7
adcs x1,x1,x8
adcs x2,x2,x9
adcs x3,x3,x10
adcs x4,x4,x11
adcs x5,x5,x12
adc x6,xzr,xzr
subs x28,x28,#1
b.ne L63
subs x7,x0,x13
sbcs x8,x1,x14
sbcs x9,x2,x15
sbcs x10,x3,x16
sbcs x11,x4,x17
sbcs x12,x5,x27
csel x0,x7,x0,hs
csel x1,x8,x1,hs
csel x2,x9,x2,hs
csel x3,x10,x3,hs
csel x4,x11,x4,hs
csel x5,x12,x5,hs
ldr x16,[sp,#96]
stp x0,x1,[x16]
stp x2,x3,[x16,#16]
stp x4,x5,[x16,#32]
ldp x19,x20,[sp]
ldp x21,x22,[sp,#16]
ldp x23,x24,[sp,#32]
ldp x25,x26,[sp,#48]
ldp x27,x28,[sp,#64]
ldp x29,x30,[sp,#80]
add sp,sp,#112
ret
.globl _v65_leaf_exp_recode_asm
_v65_leaf_exp_recode_asm:
ldp x2,x3,[x1]
ldp x4,x5,[x1,#16]
ubfx x6,x2,#0,#39
lsr x7,x6,#38
movz x8,#0x80,lsl #32
sub x9,x8,x6
cmp x7,#0
csel x10,x9,x6,ne
stp x10,xzr,[x0]
str x7,[x0,#16]
extr x2,x3,x2,#39
extr x3,x4,x3,#39
extr x4,x5,x4,#39
lsr x5,x5,#39
adds x2,x2,x7
adcs x3,x3,xzr
adcs x4,x4,xzr
adc x5,x5,xzr
and x6,x3,#0xff
lsr x7,x6,#7
subs x8,xzr,x2
mov x11,#256
sbc x9,x11,x6
cmp x7,#0
csel x10,x8,x2,ne
csel x11,x9,x6,ne
stp x10,x11,[x0,#24]
str x7,[x0,#40]
extr x2,x4,x3,#8
extr x3,x5,x4,#8
lsr x4,x5,#8
adds x2,x2,x7
adcs x3,x3,xzr
adc x4,x4,xzr
and x6,x3,#0xff
lsr x7,x6,#7
subs x8,xzr,x2
mov x11,#256
sbc x9,x11,x6
cmp x7,#0
csel x10,x8,x2,ne
csel x11,x9,x6,ne
stp x10,x11,[x0,#48]
str x7,[x0,#64]
extr x2,x4,x3,#8
lsr x3,x4,#8
adds x2,x2,x7
adc x3,x3,xzr
stp x2,x3,[x0,#72]
str xzr,[x0,#88]
ret
.globl _v65_hop_barrier_asm
_v65_hop_barrier_asm:
ldr x3,[x0]
add x3,x3,#1
cmp x3,x2
b.ne L64
str xzr,[x0]
ldr x4,[x1]
add x4,x4,#1
str x4,[x1]
mov x0,#1
ret
L64:
str x3,[x0]
mov x0,#0
ret
.globl _fp381_fp12_conj_v78_ls64_asm
_fp381_fp12_conj_v78_ls64_asm:
mov x17,x0
ld64b x8,[x1]
add x16,x17,#128
ld64b x0,[x16]
subs x0,x8,x0
sbcs x1,x9,x1
sbcs x2,x10,x2
sbcs x3,x11,x3
sbcs x4,x12,x4
sbc x5,x13,x5
st64b x0,[x16]
add x16,x17,#192
ld64b x0,[x16]
subs x0,x8,x0
sbcs x1,x9,x1
sbcs x2,x10,x2
sbcs x3,x11,x3
sbcs x4,x12,x4
sbc x5,x13,x5
st64b x0,[x16]
add x16,x17,#384
ld64b x0,[x16]
subs x0,x8,x0
sbcs x1,x9,x1
sbcs x2,x10,x2
sbcs x3,x11,x3
sbcs x4,x12,x4
sbc x5,x13,x5
st64b x0,[x16]
add x16,x17,#448
ld64b x0,[x16]
subs x0,x8,x0
sbcs x1,x9,x1
sbcs x2,x10,x2
sbcs x3,x11,x3
sbcs x4,x12,x4
sbc x5,x13,x5
st64b x0,[x16]
add x16,x17,#640
ld64b x0,[x16]
subs x0,x8,x0
sbcs x1,x9,x1
sbcs x2,x10,x2
sbcs x3,x11,x3
sbcs x4,x12,x4
sbc x5,x13,x5
st64b x0,[x16]
add x16,x17,#704
ld64b x0,[x16]
subs x0,x8,x0
sbcs x1,x9,x1
sbcs x2,x10,x2
sbcs x3,x11,x3
sbcs x4,x12,x4
sbc x5,x13,x5
st64b x0,[x16]
ret
