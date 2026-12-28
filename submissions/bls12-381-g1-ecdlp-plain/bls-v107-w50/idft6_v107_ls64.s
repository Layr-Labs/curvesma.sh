// Track W50 idft6_v107_ls64.s: u64 s4 + u32 s1/s2/s3/s5 + Seam B off===3(mod 8) sigma=(-,-,-,+,-,-,-,+).
// Author: odinfree | Pure 7-bit ASCII | Zero SIMD/NEON/FP/platform-reg/GOT | Zero hardcoded paths.
.text
.macro id6_pbf0
add x0,x0,x8
sub x8,x0,x8,lsl #1
add x1,x1,x9
sub x9,x1,x9,lsl #1
add x2,x2,x10
sub x10,x2,x10,lsl #1
add x3,x3,x11
sub x11,x3,x11,lsl #1
add x4,x4,x12
sub x12,x4,x12,lsl #1
add x5,x5,x13
sub x13,x5,x13,lsl #1
add x6,x6,x14
sub x14,x6,x14,lsl #1
add x7,x7,x15
sub x15,x7,x15,lsl #1
.endm
.macro id6_bar0
smulh x16,x0,x29
msub x0,x16,x28,x0
smulh x16,x1,x29
msub x1,x16,x28,x1
smulh x16,x2,x29
msub x2,x16,x28,x2
smulh x16,x3,x29
msub x3,x16,x28,x3
smulh x16,x4,x29
msub x4,x16,x28,x4
smulh x16,x5,x29
msub x5,x16,x28,x5
smulh x16,x6,x29
msub x6,x16,x28,x6
smulh x16,x7,x29
msub x7,x16,x28,x7
.endm
.macro id6_bar8_neg
smulh x16,x8,x17
madd x8,x16,x28,x8
smulh x16,x9,x17
madd x9,x16,x28,x9
smulh x16,x10,x17
madd x10,x16,x28,x10
smulh x16,x11,x17
madd x11,x16,x28,x11
smulh x16,x12,x17
madd x12,x16,x28,x12
smulh x16,x13,x17
madd x13,x16,x28,x13
smulh x16,x14,x17
madd x14,x16,x28,x14
smulh x16,x15,x17
madd x15,x16,x28,x15
.endm
.macro id6_e0_t0
add x20,x8,x0
sub x0,x0,x8,lsl #1
add x21,x9,x1
sub x1,x1,x9,lsl #1
add x22,x10,x2
sub x2,x2,x10,lsl #1
add x23,x11,x3
sub x3,x3,x11,lsl #1
add x24,x12,x4
sub x4,x4,x12,lsl #1
add x25,x13,x5
sub x5,x5,x13,lsl #1
add x26,x14,x6
sub x6,x6,x14,lsl #1
add x27,x15,x7
sub x7,x7,x15,lsl #1
.endm
.macro id6_t0_only
sub x0,x0,x8,lsl #1
sub x1,x1,x9,lsl #1
sub x2,x2,x10,lsl #1
sub x3,x3,x11,lsl #1
sub x4,x4,x12,lsl #1
sub x5,x5,x13,lsl #1
sub x6,x6,x14,lsl #1
sub x7,x7,x15,lsl #1
.endm
.macro id6_bf8_d3
smulh x16,x8,x26
madd x8,x8,x25,x0
msub x8,x16,x28,x8
sub x0,x8,x0,lsl #1
smulh x16,x9,x26
madd x9,x9,x25,x1
msub x9,x16,x28,x9
sub x1,x9,x1,lsl #1
smulh x16,x10,x26
madd x10,x10,x25,x2
msub x10,x16,x28,x10
sub x2,x10,x2,lsl #1
smulh x16,x11,x26
madd x11,x11,x25,x3
msub x11,x16,x28,x11
sub x3,x11,x3,lsl #1
smulh x16,x12,x26
madd x12,x12,x25,x4
msub x12,x16,x28,x12
sub x4,x12,x4,lsl #1
smulh x16,x13,x26
madd x13,x13,x25,x5
msub x13,x16,x28,x13
sub x5,x13,x5,lsl #1
smulh x16,x14,x26
madd x14,x14,x25,x6
msub x14,x16,x28,x14
sub x6,x14,x6,lsl #1
smulh x16,x15,x26
madd x15,x15,x25,x7
msub x15,x16,x28,x15
sub x7,x15,x7,lsl #1
.endm
.macro id6_bf_tw_lo
smulh x16,x20,x9
madd x20,x20,x8,x0
msub x20,x16,x28,x20
sub x0,x20,x0,lsl #1
smulh x16,x21,x11
madd x21,x21,x10,x1
msub x21,x16,x28,x21
sub x1,x21,x1,lsl #1
smulh x16,x22,x13
madd x22,x22,x12,x2
msub x22,x16,x28,x22
sub x2,x22,x2,lsl #1
smulh x16,x23,x15
madd x23,x23,x14,x3
msub x23,x16,x28,x23
sub x3,x23,x3,lsl #1
.endm
.macro id6_bf_tw_hi
smulh x16,x24,x9
madd x24,x24,x8,x4
msub x24,x16,x28,x24
sub x4,x24,x4,lsl #1
smulh x16,x25,x11
madd x25,x25,x10,x5
msub x25,x16,x28,x25
sub x5,x25,x5,lsl #1
smulh x16,x26,x13
madd x26,x26,x12,x6
msub x26,x16,x28,x26
sub x6,x26,x6,lsl #1
smulh x16,x27,x15
madd x27,x27,x14,x7
msub x27,x16,x28,x27
sub x7,x27,x7,lsl #1
.endm
.macro id6_bf_tw_lo_y0only
smulh x16,x20,x9
madd x20,x20,x8,x0
msub x20,x16,x28,x20
smulh x16,x21,x11
madd x21,x21,x10,x1
msub x21,x16,x28,x21
smulh x16,x22,x13
madd x22,x22,x12,x2
msub x22,x16,x28,x22
smulh x16,x23,x15
madd x23,x23,x14,x3
msub x23,x16,x28,x23
.endm
.macro id6_bf_tw_hi_y0only
smulh x16,x24,x9
madd x24,x24,x8,x4
msub x24,x16,x28,x24
smulh x16,x25,x11
madd x25,x25,x10,x5
msub x25,x16,x28,x25
smulh x16,x26,x13
madd x26,x26,x12,x6
msub x26,x16,x28,x26
smulh x16,x27,x15
madd x27,x27,x14,x7
msub x27,x16,x28,x27
.endm
.macro id6_sm_tw_lo
smulh x16,x0,x9
mul x0,x0,x8
msub x0,x16,x28,x0
smulh x16,x1,x11
mul x1,x1,x10
msub x1,x16,x28,x1
smulh x16,x2,x13
mul x2,x2,x12
msub x2,x16,x28,x2
smulh x16,x3,x15
mul x3,x3,x14
msub x3,x16,x28,x3
.endm
.macro id6_sm_tw_hi
smulh x16,x4,x9
mul x4,x4,x8
msub x4,x16,x28,x4
smulh x16,x5,x11
mul x5,x5,x10
msub x5,x16,x28,x5
smulh x16,x6,x13
mul x6,x6,x12
msub x6,x16,x28,x6
smulh x16,x7,x15
mul x7,x7,x14
msub x7,x16,x28,x7
.endm
.macro id6_bf_twd3_lo
smulh x16,x8,x21
madd x8,x8,x20,x0
msub x8,x16,x28,x8
sub x0,x8,x0,lsl #1
smulh x16,x9,x23
madd x9,x9,x22,x1
msub x9,x16,x28,x9
sub x1,x9,x1,lsl #1
smulh x16,x10,x25
madd x10,x10,x24,x2
msub x10,x16,x28,x10
sub x2,x10,x2,lsl #1
smulh x16,x11,x27
madd x11,x11,x26,x3
msub x11,x16,x28,x11
sub x3,x11,x3,lsl #1
.endm
.macro id6_bf_twd3_hi
smulh x16,x12,x21
madd x12,x12,x20,x4
msub x12,x16,x28,x12
sub x4,x12,x4,lsl #1
smulh x16,x13,x23
madd x13,x13,x22,x5
msub x13,x16,x28,x13
sub x5,x13,x5,lsl #1
smulh x16,x14,x25
madd x14,x14,x24,x6
msub x14,x16,x28,x14
sub x6,x14,x6,lsl #1
smulh x16,x15,x27
madd x15,x15,x26,x7
msub x15,x16,x28,x15
sub x7,x15,x7,lsl #1
.endm
.macro id6_fold_sub20
sub x20,x20,x0
smulh x16,x20,x29
msub x20,x16,x28,x20
sub x21,x21,x1
smulh x16,x21,x29
msub x21,x16,x28,x21
sub x22,x22,x2
smulh x16,x22,x29
msub x22,x16,x28,x22
sub x23,x23,x3
smulh x16,x23,x29
msub x23,x16,x28,x23
sub x24,x24,x4
smulh x16,x24,x29
msub x24,x16,x28,x24
sub x25,x25,x5
smulh x16,x25,x29
msub x25,x16,x28,x25
sub x26,x26,x6
smulh x16,x26,x29
msub x26,x16,x28,x26
sub x27,x27,x7
smulh x16,x27,x29
msub x27,x16,x28,x27
.endm
.macro id6_fold_add8
add x8,x8,x0
smulh x16,x8,x29
msub x8,x16,x28,x8
add x9,x9,x1
smulh x16,x9,x29
msub x9,x16,x28,x9
add x10,x10,x2
smulh x16,x10,x29
msub x10,x16,x28,x10
add x11,x11,x3
smulh x16,x11,x29
msub x11,x16,x28,x11
add x12,x12,x4
smulh x16,x12,x29
msub x12,x16,x28,x12
add x13,x13,x5
smulh x16,x13,x29
msub x13,x16,x28,x13
add x14,x14,x6
smulh x16,x14,x29
msub x14,x16,x28,x14
add x15,x15,x7
smulh x16,x15,x29
msub x15,x16,x28,x15
.endm
.macro id6_fold_o3_20_lo
add x25,x25,x0
smulh x16,x25,x29
msub x25,x16,x28,x25
add x26,x26,x1
smulh x16,x26,x29
msub x26,x16,x28,x26
add x27,x27,x2
smulh x16,x27,x29
msub x27,x16,x28,x27
.endm
.macro id6_fold_o3_20_hi
sub x20,x20,x3
smulh x16,x20,x29
msub x20,x16,x28,x20
add x21,x21,x4
smulh x16,x21,x29
msub x21,x16,x28,x21
add x22,x22,x5
smulh x16,x22,x29
msub x22,x16,x28,x22
add x23,x23,x6
smulh x16,x23,x29
msub x23,x16,x28,x23
sub x24,x24,x7
smulh x16,x24,x29
msub x24,x16,x28,x24
.endm
.macro id6_fold_o3_8_lo
sub x13,x13,x0
smulh x16,x13,x29
msub x13,x16,x28,x13
sub x14,x14,x1
smulh x16,x14,x29
msub x14,x16,x28,x14
sub x15,x15,x2
smulh x16,x15,x29
msub x15,x16,x28,x15
.endm
.macro id6_fold_o3_8_hi
add x8,x8,x3
smulh x16,x8,x29
msub x8,x16,x28,x8
sub x9,x9,x4
smulh x16,x9,x29
msub x9,x16,x28,x9
sub x10,x10,x5
smulh x16,x10,x29
msub x10,x16,x28,x10
sub x11,x11,x6
smulh x16,x11,x29
msub x11,x16,x28,x11
add x12,x12,x7
smulh x16,x12,x29
msub x12,x16,x28,x12
.endm
.macro id6_sub_bf
sub x0,x8,x0
sub x8,x0,x8,lsl #1
sub x1,x9,x1
sub x9,x1,x9,lsl #1
sub x2,x10,x2
sub x10,x2,x10,lsl #1
sub x3,x11,x3
sub x11,x3,x11,lsl #1
sub x4,x12,x4
sub x12,x4,x12,lsl #1
sub x5,x13,x5
sub x13,x5,x13,lsl #1
sub x6,x14,x6
sub x14,x6,x14,lsl #1
sub x7,x15,x7
sub x15,x7,x15,lsl #1
.endm
.macro id6_s4_nb
ldr x17,[sp,#384]
add x16,x19,x17,lsl #1
ld64b x0,[x16]
add x16,x19,x17,lsl #2
ld64b x8,[x16]
id6_pbf0
st64b x8,[sp]
id6_bar0
ld64b x8,[x19]
id6_e0_t0
st64b x20,[x19]
ld64b x8,[sp]
ldp x25,x26,[sp,#368]
id6_bf8_d3
add x16,sp,#64
st64b x0,[x16]
add x16,sp,#128
st64b x8,[x16]
add x20,x19,x17
add x16,x20,x17,lsl #1
ld64b x0,[x16]
add x16,x20,x17,lsl #2
ld64b x8,[x16]
id6_pbf0
st64b x8,[sp]
ld64b x8,[x20]
id6_e0_t0
add x16,sp,#192
st64b x0,[x16]
ld64b x0,[x19]
ld64b x8,[x30]
id6_bf_tw_lo
add x17,x30,#64
ld64b x8,[x17]
id6_bf_tw_hi
st64b x20,[x19]
ldr x16,[sp,#408]
sub x17,x19,x16
ld64b x20,[x17]
id6_fold_sub20
st64b x20,[x17]
add x16,sp,#192
ld64b x0,[x16]
id6_sm_tw_hi
ld64b x8,[x30]
id6_sm_tw_lo
ld64b x8,[sp]
add x30,x30,#128
ld64b x20,[x30]
id6_bf_twd3_lo
add x30,x30,#64
ld64b x20,[x30]
id6_bf_twd3_hi
add x30,x30,#64
st64b x0,[sp]
ldp x24,x25,[sp,#400]
ldr x21,[sp,#392]
add x24,x19,x24
add x21,x19,x21
add x16,sp,#64
ld64b x0,[x16]
id6_sub_bf
st64b x8,[x24]
sub x17,x24,x25
ld64b x8,[x17]
id6_fold_add8
st64b x8,[x17]
add x16,sp,#128
ld64b x0,[x16]
ld64b x8,[sp]
id6_pbf0
st64b x8,[x21]
sub x17,x21,x25
ld64b x8,[x17]
id6_fold_add8
st64b x8,[x17]
add x19,x19,#64
.endm
.macro id6_s4_u4_nb
id6_s4_nb
id6_s4_nb
id6_s4_nb
id6_s4_nb
.endm
.macro id6_s4_u8_nb
id6_s4_u4_nb
id6_s4_u4_nb
.endm
.macro id6_s4_u32_nb
id6_s4_u8_nb
id6_s4_u8_nb
id6_s4_u8_nb
id6_s4_u8_nb
.endm
.macro id6_s4_u64_nb
id6_s4_u32_nb
id6_s4_u32_nb
.endm
.macro id6_s4_o3_nb
ldr x17,[sp,#384]
add x16,x19,x17,lsl #1
ld64b x0,[x16]
add x16,x19,x17,lsl #2
ld64b x8,[x16]
id6_pbf0
st64b x8,[sp]
id6_bar0
ld64b x8,[x19]
id6_e0_t0
st64b x20,[x19]
ld64b x8,[sp]
ldp x25,x26,[sp,#368]
id6_bf8_d3
add x16,sp,#64
st64b x0,[x16]
add x16,sp,#128
st64b x8,[x16]
add x20,x19,x17
add x16,x20,x17,lsl #1
ld64b x0,[x16]
add x16,x20,x17,lsl #2
ld64b x8,[x16]
id6_pbf0
st64b x8,[sp]
ld64b x8,[x20]
id6_e0_t0
add x16,sp,#192
st64b x0,[x16]
ld64b x0,[x19]
ld64b x8,[x30]
id6_bf_tw_lo
add x17,x30,#64
ld64b x8,[x17]
id6_bf_tw_hi
st64b x20,[x19]
ldr x16,[sp,#408]
sub x17,x19,x16
ld64b x20,[x17]
id6_fold_o3_20_lo
st64b x20,[x17]
add x17,x17,#64
ld64b x20,[x17]
id6_fold_o3_20_hi
st64b x20,[x17]
add x16,sp,#192
ld64b x0,[x16]
id6_sm_tw_hi
ld64b x8,[x30]
id6_sm_tw_lo
ld64b x8,[sp]
add x30,x30,#128
ld64b x20,[x30]
id6_bf_twd3_lo
add x30,x30,#64
ld64b x20,[x30]
id6_bf_twd3_hi
add x30,x30,#64
st64b x0,[sp]
ldp x24,x25,[sp,#400]
ldr x21,[sp,#392]
add x24,x19,x24
add x21,x19,x21
add x16,sp,#64
ld64b x0,[x16]
id6_sub_bf
st64b x8,[x24]
sub x17,x24,x25
ld64b x8,[x17]
id6_fold_o3_8_lo
st64b x8,[x17]
add x17,x17,#64
ld64b x8,[x17]
id6_fold_o3_8_hi
st64b x8,[x17]
add x16,sp,#128
ld64b x0,[x16]
ld64b x8,[sp]
id6_pbf0
st64b x8,[x21]
sub x17,x21,x25
ld64b x8,[x17]
id6_fold_o3_8_lo
st64b x8,[x17]
add x17,x17,#64
ld64b x8,[x17]
id6_fold_o3_8_hi
st64b x8,[x17]
add x19,x19,#64
.endm
.macro id6_s4_o3_u4_nb
id6_s4_o3_nb
id6_s4_o3_nb
id6_s4_o3_nb
id6_s4_o3_nb
.endm
.macro id6_s4_o3_u8_nb
id6_s4_o3_u4_nb
id6_s4_o3_u4_nb
.endm
.macro id6_s4_o3_u32_nb
id6_s4_o3_u8_nb
id6_s4_o3_u8_nb
id6_s4_o3_u8_nb
id6_s4_o3_u8_nb
.endm
.macro id6_s4_o3_u64_nb
id6_s4_o3_u32_nb
id6_s4_o3_u32_nb
.endm
.macro id6_s1_nb
ldr x17,[sp,#384]
add x16,x19,x17,lsl #1
ld64b x0,[x16]
add x16,x19,x17,lsl #2
ld64b x8,[x16]
id6_pbf0
st64b x8,[sp]
id6_bar0
ld64b x8,[x19]
id6_t0_only
ld64b x8,[sp]
ldp x25,x26,[sp,#368]
id6_bf8_d3
add x16,sp,#64
st64b x0,[x16]
add x16,sp,#128
st64b x8,[x16]
add x20,x19,x17
add x16,x20,x17,lsl #1
ld64b x0,[x16]
add x16,x20,x17,lsl #2
ld64b x8,[x16]
id6_pbf0
st64b x8,[sp]
ld64b x8,[x20]
id6_t0_only
ld64b x8,[x30]
id6_sm_tw_lo
add x17,x30,#64
ld64b x8,[x17]
id6_sm_tw_hi
ld64b x8,[sp]
add x30,x30,#128
ld64b x20,[x30]
id6_bf_twd3_lo
add x30,x30,#64
ld64b x20,[x30]
id6_bf_twd3_hi
add x30,x30,#64
st64b x0,[sp]
ldp x20,x21,[sp,#384]
ldr x24,[sp,#400]
add x24,x19,x24
add x21,x19,x21
add x16,sp,#64
ld64b x0,[x16]
id6_sub_bf
st64b x8,[x24]
sub x17,x24,x20
st64b x0,[x17]
add x16,sp,#128
ld64b x0,[x16]
ld64b x8,[sp]
id6_pbf0
st64b x8,[x21]
add x17,x21,x20
st64b x0,[x17]
add x19,x19,#64
.endm
.macro id6_s1_u4_nb
id6_s1_nb
id6_s1_nb
id6_s1_nb
id6_s1_nb
.endm
.macro id6_s1_u8_nb
id6_s1_u4_nb
id6_s1_u4_nb
.endm
.macro id6_s1_u32_nb
id6_s1_u8_nb
id6_s1_u8_nb
id6_s1_u8_nb
id6_s1_u8_nb
.endm
.macro id6_s2_nb
ldr x17,[sp,#384]
add x16,x19,x17,lsl #1
ld64b x0,[x16]
add x16,x19,x17,lsl #2
ld64b x8,[x16]
id6_pbf0
st64b x8,[sp]
id6_bar0
ld64b x8,[x19]
id6_t0_only
ld64b x8,[sp]
ldp x25,x26,[sp,#368]
id6_bf8_d3
add x16,sp,#64
st64b x0,[x16]
add x16,sp,#128
st64b x8,[x16]
add x20,x19,x17
add x16,x20,x17,lsl #1
ld64b x0,[x16]
add x16,x20,x17,lsl #2
ld64b x8,[x16]
id6_pbf0
st64b x8,[sp]
ld64b x8,[x20]
id6_t0_only
ld64b x8,[x30]
id6_sm_tw_lo
add x17,x30,#64
ld64b x8,[x17]
id6_sm_tw_hi
ld64b x8,[sp]
add x30,x30,#128
ld64b x20,[x30]
id6_bf_twd3_lo
add x30,x30,#64
ld64b x20,[x30]
id6_bf_twd3_hi
add x30,x30,#64
st64b x0,[sp]
ldp x24,x25,[sp,#400]
ldr x21,[sp,#392]
add x24,x19,x24
add x21,x19,x21
add x16,sp,#64
ld64b x0,[x16]
id6_sub_bf
st64b x8,[x24]
sub x17,x24,x25
ld64b x8,[x17]
id6_fold_add8
st64b x8,[x17]
add x16,sp,#128
ld64b x0,[x16]
ld64b x8,[sp]
id6_pbf0
st64b x8,[x21]
sub x17,x21,x25
ld64b x8,[x17]
id6_fold_add8
st64b x8,[x17]
add x19,x19,#64
.endm
.macro id6_s2_u4_nb
id6_s2_nb
id6_s2_nb
id6_s2_nb
id6_s2_nb
.endm
.macro id6_s2_u8_nb
id6_s2_u4_nb
id6_s2_u4_nb
.endm
.macro id6_s2_u32_nb
id6_s2_u8_nb
id6_s2_u8_nb
id6_s2_u8_nb
id6_s2_u8_nb
.endm
.macro id6_s2_o3_nb
ldr x17,[sp,#384]
add x16,x19,x17,lsl #1
ld64b x0,[x16]
add x16,x19,x17,lsl #2
ld64b x8,[x16]
id6_pbf0
st64b x8,[sp]
id6_bar0
ld64b x8,[x19]
id6_t0_only
ld64b x8,[sp]
ldp x25,x26,[sp,#368]
id6_bf8_d3
add x16,sp,#64
st64b x0,[x16]
add x16,sp,#128
st64b x8,[x16]
add x20,x19,x17
add x16,x20,x17,lsl #1
ld64b x0,[x16]
add x16,x20,x17,lsl #2
ld64b x8,[x16]
id6_pbf0
st64b x8,[sp]
ld64b x8,[x20]
id6_t0_only
ld64b x8,[x30]
id6_sm_tw_lo
add x17,x30,#64
ld64b x8,[x17]
id6_sm_tw_hi
ld64b x8,[sp]
add x30,x30,#128
ld64b x20,[x30]
id6_bf_twd3_lo
add x30,x30,#64
ld64b x20,[x30]
id6_bf_twd3_hi
add x30,x30,#64
st64b x0,[sp]
ldp x24,x25,[sp,#400]
ldr x21,[sp,#392]
add x24,x19,x24
add x21,x19,x21
add x16,sp,#64
ld64b x0,[x16]
id6_sub_bf
st64b x8,[x24]
sub x17,x24,x25
ld64b x8,[x17]
id6_fold_o3_8_lo
st64b x8,[x17]
add x17,x17,#64
ld64b x8,[x17]
id6_fold_o3_8_hi
st64b x8,[x17]
add x16,sp,#128
ld64b x0,[x16]
ld64b x8,[sp]
id6_pbf0
st64b x8,[x21]
sub x17,x21,x25
ld64b x8,[x17]
id6_fold_o3_8_lo
st64b x8,[x17]
add x17,x17,#64
ld64b x8,[x17]
id6_fold_o3_8_hi
st64b x8,[x17]
add x19,x19,#64
.endm
.macro id6_s2_o3_u4_nb
id6_s2_o3_nb
id6_s2_o3_nb
id6_s2_o3_nb
id6_s2_o3_nb
.endm
.macro id6_s2_o3_u8_nb
id6_s2_o3_u4_nb
id6_s2_o3_u4_nb
.endm
.macro id6_s2_o3_u32_nb
id6_s2_o3_u8_nb
id6_s2_o3_u8_nb
id6_s2_o3_u8_nb
id6_s2_o3_u8_nb
.endm
.macro id6_s3_nb
ldr x17,[sp,#384]
add x16,x19,x17,lsl #1
ld64b x0,[x16]
add x16,x19,x17,lsl #2
ld64b x8,[x16]
id6_pbf0
st64b x8,[sp]
id6_bar0
ld64b x8,[x19]
id6_e0_t0
st64b x20,[x19]
ld64b x8,[sp]
ldp x25,x26,[sp,#368]
id6_bf8_d3
add x16,sp,#64
st64b x0,[x16]
add x16,sp,#128
st64b x8,[x16]
add x20,x19,x17
add x16,x20,x17,lsl #1
ld64b x0,[x16]
add x16,x20,x17,lsl #2
ld64b x8,[x16]
id6_pbf0
st64b x8,[sp]
ld64b x8,[x20]
id6_e0_t0
add x16,sp,#192
st64b x0,[x16]
ld64b x0,[x19]
ld64b x8,[x30]
id6_bf_tw_lo_y0only
add x17,x30,#64
ld64b x8,[x17]
id6_bf_tw_hi_y0only
st64b x20,[x19]
add x16,sp,#192
ld64b x0,[x16]
id6_sm_tw_hi
ld64b x8,[x30]
id6_sm_tw_lo
ld64b x8,[sp]
add x30,x30,#128
ld64b x20,[x30]
id6_bf_twd3_lo
add x30,x30,#64
ld64b x20,[x30]
id6_bf_twd3_hi
add x30,x30,#64
st64b x0,[sp]
ldp x24,x25,[sp,#400]
ldr x21,[sp,#392]
add x24,x19,x24
add x21,x19,x21
add x16,sp,#64
ld64b x0,[x16]
id6_sub_bf
st64b x8,[x24]
sub x17,x24,x25
ld64b x8,[x17]
id6_fold_add8
st64b x8,[x17]
add x16,sp,#128
ld64b x0,[x16]
ld64b x8,[sp]
id6_pbf0
st64b x8,[x21]
sub x17,x21,x25
ld64b x8,[x17]
id6_fold_add8
st64b x8,[x17]
add x19,x19,#64
.endm
.macro id6_s3_u4_nb
id6_s3_nb
id6_s3_nb
id6_s3_nb
id6_s3_nb
.endm
.macro id6_s3_u8_nb
id6_s3_u4_nb
id6_s3_u4_nb
.endm
.macro id6_s3_u32_nb
id6_s3_u8_nb
id6_s3_u8_nb
id6_s3_u8_nb
id6_s3_u8_nb
.endm
.macro id6_s3_o3_nb
ldr x17,[sp,#384]
add x16,x19,x17,lsl #1
ld64b x0,[x16]
add x16,x19,x17,lsl #2
ld64b x8,[x16]
id6_pbf0
st64b x8,[sp]
id6_bar0
ld64b x8,[x19]
id6_e0_t0
st64b x20,[x19]
ld64b x8,[sp]
ldp x25,x26,[sp,#368]
id6_bf8_d3
add x16,sp,#64
st64b x0,[x16]
add x16,sp,#128
st64b x8,[x16]
add x20,x19,x17
add x16,x20,x17,lsl #1
ld64b x0,[x16]
add x16,x20,x17,lsl #2
ld64b x8,[x16]
id6_pbf0
st64b x8,[sp]
ld64b x8,[x20]
id6_e0_t0
add x16,sp,#192
st64b x0,[x16]
ld64b x0,[x19]
ld64b x8,[x30]
id6_bf_tw_lo_y0only
add x17,x30,#64
ld64b x8,[x17]
id6_bf_tw_hi_y0only
st64b x20,[x19]
add x16,sp,#192
ld64b x0,[x16]
id6_sm_tw_hi
ld64b x8,[x30]
id6_sm_tw_lo
ld64b x8,[sp]
add x30,x30,#128
ld64b x20,[x30]
id6_bf_twd3_lo
add x30,x30,#64
ld64b x20,[x30]
id6_bf_twd3_hi
add x30,x30,#64
st64b x0,[sp]
ldp x24,x25,[sp,#400]
ldr x21,[sp,#392]
add x24,x19,x24
add x21,x19,x21
add x16,sp,#64
ld64b x0,[x16]
id6_sub_bf
st64b x8,[x24]
sub x17,x24,x25
ld64b x8,[x17]
id6_fold_o3_8_lo
st64b x8,[x17]
add x17,x17,#64
ld64b x8,[x17]
id6_fold_o3_8_hi
st64b x8,[x17]
add x16,sp,#128
ld64b x0,[x16]
ld64b x8,[sp]
id6_pbf0
st64b x8,[x21]
sub x17,x21,x25
ld64b x8,[x17]
id6_fold_o3_8_lo
st64b x8,[x17]
add x17,x17,#64
ld64b x8,[x17]
id6_fold_o3_8_hi
st64b x8,[x17]
add x19,x19,#64
.endm
.macro id6_s3_o3_u4_nb
id6_s3_o3_nb
id6_s3_o3_nb
id6_s3_o3_nb
id6_s3_o3_nb
.endm
.macro id6_s3_o3_u8_nb
id6_s3_o3_u4_nb
id6_s3_o3_u4_nb
.endm
.macro id6_s3_o3_u32_nb
id6_s3_o3_u8_nb
id6_s3_o3_u8_nb
id6_s3_o3_u8_nb
id6_s3_o3_u8_nb
.endm
.macro id6_s5_nb
ldr x17,[sp,#384]
add x16,x19,x17,lsl #1
ld64b x0,[x16]
add x16,x19,x17,lsl #2
ld64b x8,[x16]
id6_pbf0
st64b x8,[sp]
id6_bar0
ld64b x8,[x19]
id6_e0_t0
st64b x20,[x19]
ld64b x8,[sp]
ldp x25,x26,[sp,#368]
id6_bf8_d3
add x16,sp,#64
st64b x0,[x16]
add x16,sp,#128
st64b x8,[x16]
add x20,x19,x17
add x16,x20,x17,lsl #1
ld64b x0,[x16]
add x16,x20,x17,lsl #2
ld64b x8,[x16]
id6_pbf0
st64b x8,[sp]
ld64b x8,[x20]
id6_e0_t0
add x16,sp,#192
st64b x0,[x16]
ld64b x0,[x19]
ld64b x8,[x30]
id6_bf_tw_lo
add x17,x30,#64
ld64b x8,[x17]
id6_bf_tw_hi
st64b x20,[x19]
ldr x16,[sp,#408]
sub x17,x19,x16
ld64b x20,[x17]
id6_fold_sub20
st64b x20,[x17]
add x16,sp,#192
ld64b x0,[x16]
id6_sm_tw_hi
ld64b x8,[x30]
id6_sm_tw_lo
ld64b x8,[sp]
add x30,x30,#128
ld64b x20,[x30]
id6_bf_twd3_lo
add x30,x30,#64
ld64b x20,[x30]
id6_bf_twd3_hi
add x30,x30,#64
st64b x0,[sp]
ldp x24,x25,[sp,#400]
ldr x21,[sp,#392]
add x24,x19,x24
add x21,x19,x21
add x16,sp,#64
ld64b x0,[x16]
id6_sub_bf
st64b x8,[x24]
sub x17,x24,x25
ld64b x8,[x17]
id6_fold_add8
st64b x8,[x17]
add x16,sp,#128
ld64b x0,[x16]
ld64b x8,[sp]
id6_pbf0
sub x17,x21,x25
ld64b x8,[x17]
id6_fold_add8
st64b x8,[x17]
add x19,x19,#64
.endm
.macro id6_s5_u4_nb
id6_s5_nb
id6_s5_nb
id6_s5_nb
id6_s5_nb
.endm
.macro id6_s5_u8_nb
id6_s5_u4_nb
id6_s5_u4_nb
.endm
.macro id6_s5_u32_nb
id6_s5_u8_nb
id6_s5_u8_nb
id6_s5_u8_nb
id6_s5_u8_nb
.endm
.macro id6_s5_o3_nb
ldr x17,[sp,#384]
add x16,x19,x17,lsl #1
ld64b x0,[x16]
add x16,x19,x17,lsl #2
ld64b x8,[x16]
id6_pbf0
st64b x8,[sp]
id6_bar0
ld64b x8,[x19]
id6_e0_t0
st64b x20,[x19]
ld64b x8,[sp]
ldp x25,x26,[sp,#368]
id6_bf8_d3
add x16,sp,#64
st64b x0,[x16]
add x16,sp,#128
st64b x8,[x16]
add x20,x19,x17
add x16,x20,x17,lsl #1
ld64b x0,[x16]
add x16,x20,x17,lsl #2
ld64b x8,[x16]
id6_pbf0
st64b x8,[sp]
ld64b x8,[x20]
id6_e0_t0
add x16,sp,#192
st64b x0,[x16]
ld64b x0,[x19]
ld64b x8,[x30]
id6_bf_tw_lo
add x17,x30,#64
ld64b x8,[x17]
id6_bf_tw_hi
st64b x20,[x19]
ldr x16,[sp,#408]
sub x17,x19,x16
ld64b x20,[x17]
id6_fold_o3_20_lo
st64b x20,[x17]
add x17,x17,#64
ld64b x20,[x17]
id6_fold_o3_20_hi
st64b x20,[x17]
add x16,sp,#192
ld64b x0,[x16]
id6_sm_tw_hi
ld64b x8,[x30]
id6_sm_tw_lo
ld64b x8,[sp]
add x30,x30,#128
ld64b x20,[x30]
id6_bf_twd3_lo
add x30,x30,#64
ld64b x20,[x30]
id6_bf_twd3_hi
add x30,x30,#64
st64b x0,[sp]
ldp x24,x25,[sp,#400]
ldr x21,[sp,#392]
add x24,x19,x24
add x21,x19,x21
add x16,sp,#64
ld64b x0,[x16]
id6_sub_bf
st64b x8,[x24]
sub x17,x24,x25
ld64b x8,[x17]
id6_fold_o3_8_lo
st64b x8,[x17]
add x17,x17,#64
ld64b x8,[x17]
id6_fold_o3_8_hi
st64b x8,[x17]
add x16,sp,#128
ld64b x0,[x16]
ld64b x8,[sp]
id6_pbf0
sub x17,x21,x25
ld64b x8,[x17]
id6_fold_o3_8_lo
st64b x8,[x17]
add x17,x17,#64
ld64b x8,[x17]
id6_fold_o3_8_hi
st64b x8,[x17]
add x19,x19,#64
.endm
.macro id6_s5_o3_u4_nb
id6_s5_o3_nb
id6_s5_o3_nb
id6_s5_o3_nb
id6_s5_o3_nb
.endm
.macro id6_s5_o3_u8_nb
id6_s5_o3_u4_nb
id6_s5_o3_u4_nb
.endm
.macro id6_s5_o3_u32_nb
id6_s5_o3_u8_nb
id6_s5_o3_u8_nb
id6_s5_o3_u8_nb
id6_s5_o3_u8_nb
.endm
.macro id6_s4_b2
ldr x17,[sp,#384]
add x16,x19,x17,lsl #1
ld64b x0,[x16]
add x16,x19,x17,lsl #2
ld64b x8,[x16]
id6_pbf0
st64b x8,[sp]
id6_bar0
ld64b x8,[x19]
ldr x17,[sp,#448]
id6_bar8_neg
ldr x17,[sp,#384]
id6_e0_t0
st64b x20,[x19]
ld64b x8,[sp]
ldp x25,x26,[sp,#368]
id6_bf8_d3
add x16,sp,#64
st64b x0,[x16]
add x16,sp,#128
st64b x8,[x16]
add x20,x19,x17
add x16,x20,x17,lsl #1
ld64b x0,[x16]
add x16,x20,x17,lsl #2
ld64b x8,[x16]
id6_pbf0
st64b x8,[sp]
ld64b x8,[x20]
id6_e0_t0
add x16,sp,#192
st64b x0,[x16]
ld64b x0,[x19]
ld64b x8,[x30]
id6_bf_tw_lo
add x17,x30,#64
ld64b x8,[x17]
id6_bf_tw_hi
st64b x20,[x19]
ldr x16,[sp,#408]
sub x17,x19,x16
ld64b x20,[x17]
id6_fold_sub20
st64b x20,[x17]
add x16,sp,#192
ld64b x0,[x16]
id6_sm_tw_hi
ld64b x8,[x30]
id6_sm_tw_lo
ld64b x8,[sp]
add x30,x30,#128
ld64b x20,[x30]
id6_bf_twd3_lo
add x30,x30,#64
ld64b x20,[x30]
id6_bf_twd3_hi
add x30,x30,#64
st64b x0,[sp]
ldp x24,x25,[sp,#400]
ldr x21,[sp,#392]
add x24,x19,x24
add x21,x19,x21
add x16,sp,#64
ld64b x0,[x16]
id6_sub_bf
st64b x8,[x24]
sub x17,x24,x25
ld64b x8,[x17]
id6_fold_add8
st64b x8,[x17]
add x16,sp,#128
ld64b x0,[x16]
ld64b x8,[sp]
id6_pbf0
st64b x8,[x21]
sub x17,x21,x25
ld64b x8,[x17]
id6_fold_add8
st64b x8,[x17]
add x19,x19,#64
.endm
.macro id6_s4_u4_b2
id6_s4_b2
id6_s4_b2
id6_s4_b2
id6_s4_b2
.endm
.macro id6_s4_u8_b2
id6_s4_u4_b2
id6_s4_u4_b2
.endm
.macro id6_s4_u32_b2
id6_s4_u8_b2
id6_s4_u8_b2
id6_s4_u8_b2
id6_s4_u8_b2
.endm
.macro id6_s4_u64_b2
id6_s4_u32_b2
id6_s4_u32_b2
.endm
.macro id6_s4_o3_b2
ldr x17,[sp,#384]
add x16,x19,x17,lsl #1
ld64b x0,[x16]
add x16,x19,x17,lsl #2
ld64b x8,[x16]
id6_pbf0
st64b x8,[sp]
id6_bar0
ld64b x8,[x19]
ldr x17,[sp,#448]
id6_bar8_neg
ldr x17,[sp,#384]
id6_e0_t0
st64b x20,[x19]
ld64b x8,[sp]
ldp x25,x26,[sp,#368]
id6_bf8_d3
add x16,sp,#64
st64b x0,[x16]
add x16,sp,#128
st64b x8,[x16]
add x20,x19,x17
add x16,x20,x17,lsl #1
ld64b x0,[x16]
add x16,x20,x17,lsl #2
ld64b x8,[x16]
id6_pbf0
st64b x8,[sp]
ld64b x8,[x20]
id6_e0_t0
add x16,sp,#192
st64b x0,[x16]
ld64b x0,[x19]
ld64b x8,[x30]
id6_bf_tw_lo
add x17,x30,#64
ld64b x8,[x17]
id6_bf_tw_hi
st64b x20,[x19]
ldr x16,[sp,#408]
sub x17,x19,x16
ld64b x20,[x17]
id6_fold_o3_20_lo
st64b x20,[x17]
add x17,x17,#64
ld64b x20,[x17]
id6_fold_o3_20_hi
st64b x20,[x17]
add x16,sp,#192
ld64b x0,[x16]
id6_sm_tw_hi
ld64b x8,[x30]
id6_sm_tw_lo
ld64b x8,[sp]
add x30,x30,#128
ld64b x20,[x30]
id6_bf_twd3_lo
add x30,x30,#64
ld64b x20,[x30]
id6_bf_twd3_hi
add x30,x30,#64
st64b x0,[sp]
ldp x24,x25,[sp,#400]
ldr x21,[sp,#392]
add x24,x19,x24
add x21,x19,x21
add x16,sp,#64
ld64b x0,[x16]
id6_sub_bf
st64b x8,[x24]
sub x17,x24,x25
ld64b x8,[x17]
id6_fold_o3_8_lo
st64b x8,[x17]
add x17,x17,#64
ld64b x8,[x17]
id6_fold_o3_8_hi
st64b x8,[x17]
add x16,sp,#128
ld64b x0,[x16]
ld64b x8,[sp]
id6_pbf0
st64b x8,[x21]
sub x17,x21,x25
ld64b x8,[x17]
id6_fold_o3_8_lo
st64b x8,[x17]
add x17,x17,#64
ld64b x8,[x17]
id6_fold_o3_8_hi
st64b x8,[x17]
add x19,x19,#64
.endm
.macro id6_s4_o3_u4_b2
id6_s4_o3_b2
id6_s4_o3_b2
id6_s4_o3_b2
id6_s4_o3_b2
.endm
.macro id6_s4_o3_u8_b2
id6_s4_o3_u4_b2
id6_s4_o3_u4_b2
.endm
.macro id6_s4_o3_u32_b2
id6_s4_o3_u8_b2
id6_s4_o3_u8_b2
id6_s4_o3_u8_b2
id6_s4_o3_u8_b2
.endm
.macro id6_s4_o3_u64_b2
id6_s4_o3_u32_b2
id6_s4_o3_u32_b2
.endm
.macro id6_s1_b2
ldr x17,[sp,#384]
add x16,x19,x17,lsl #1
ld64b x0,[x16]
add x16,x19,x17,lsl #2
ld64b x8,[x16]
id6_pbf0
st64b x8,[sp]
id6_bar0
ld64b x8,[x19]
ldr x17,[sp,#448]
id6_bar8_neg
ldr x17,[sp,#384]
id6_t0_only
ld64b x8,[sp]
ldp x25,x26,[sp,#368]
id6_bf8_d3
add x16,sp,#64
st64b x0,[x16]
add x16,sp,#128
st64b x8,[x16]
add x20,x19,x17
add x16,x20,x17,lsl #1
ld64b x0,[x16]
add x16,x20,x17,lsl #2
ld64b x8,[x16]
id6_pbf0
st64b x8,[sp]
ld64b x8,[x20]
id6_t0_only
ld64b x8,[x30]
id6_sm_tw_lo
add x17,x30,#64
ld64b x8,[x17]
id6_sm_tw_hi
ld64b x8,[sp]
add x30,x30,#128
ld64b x20,[x30]
id6_bf_twd3_lo
add x30,x30,#64
ld64b x20,[x30]
id6_bf_twd3_hi
add x30,x30,#64
st64b x0,[sp]
ldp x20,x21,[sp,#384]
ldr x24,[sp,#400]
add x24,x19,x24
add x21,x19,x21
add x16,sp,#64
ld64b x0,[x16]
id6_sub_bf
st64b x8,[x24]
sub x17,x24,x20
st64b x0,[x17]
add x16,sp,#128
ld64b x0,[x16]
ld64b x8,[sp]
id6_pbf0
st64b x8,[x21]
add x17,x21,x20
st64b x0,[x17]
add x19,x19,#64
.endm
.macro id6_s1_u4_b2
id6_s1_b2
id6_s1_b2
id6_s1_b2
id6_s1_b2
.endm
.macro id6_s1_u8_b2
id6_s1_u4_b2
id6_s1_u4_b2
.endm
.macro id6_s1_u32_b2
id6_s1_u8_b2
id6_s1_u8_b2
id6_s1_u8_b2
id6_s1_u8_b2
.endm
.macro id6_s2_b2
ldr x17,[sp,#384]
add x16,x19,x17,lsl #1
ld64b x0,[x16]
add x16,x19,x17,lsl #2
ld64b x8,[x16]
id6_pbf0
st64b x8,[sp]
id6_bar0
ld64b x8,[x19]
ldr x17,[sp,#448]
id6_bar8_neg
ldr x17,[sp,#384]
id6_t0_only
ld64b x8,[sp]
ldp x25,x26,[sp,#368]
id6_bf8_d3
add x16,sp,#64
st64b x0,[x16]
add x16,sp,#128
st64b x8,[x16]
add x20,x19,x17
add x16,x20,x17,lsl #1
ld64b x0,[x16]
add x16,x20,x17,lsl #2
ld64b x8,[x16]
id6_pbf0
st64b x8,[sp]
ld64b x8,[x20]
id6_t0_only
ld64b x8,[x30]
id6_sm_tw_lo
add x17,x30,#64
ld64b x8,[x17]
id6_sm_tw_hi
ld64b x8,[sp]
add x30,x30,#128
ld64b x20,[x30]
id6_bf_twd3_lo
add x30,x30,#64
ld64b x20,[x30]
id6_bf_twd3_hi
add x30,x30,#64
st64b x0,[sp]
ldp x24,x25,[sp,#400]
ldr x21,[sp,#392]
add x24,x19,x24
add x21,x19,x21
add x16,sp,#64
ld64b x0,[x16]
id6_sub_bf
st64b x8,[x24]
sub x17,x24,x25
ld64b x8,[x17]
id6_fold_add8
st64b x8,[x17]
add x16,sp,#128
ld64b x0,[x16]
ld64b x8,[sp]
id6_pbf0
st64b x8,[x21]
sub x17,x21,x25
ld64b x8,[x17]
id6_fold_add8
st64b x8,[x17]
add x19,x19,#64
.endm
.macro id6_s2_u4_b2
id6_s2_b2
id6_s2_b2
id6_s2_b2
id6_s2_b2
.endm
.macro id6_s2_u8_b2
id6_s2_u4_b2
id6_s2_u4_b2
.endm
.macro id6_s2_u32_b2
id6_s2_u8_b2
id6_s2_u8_b2
id6_s2_u8_b2
id6_s2_u8_b2
.endm
.macro id6_s2_o3_b2
ldr x17,[sp,#384]
add x16,x19,x17,lsl #1
ld64b x0,[x16]
add x16,x19,x17,lsl #2
ld64b x8,[x16]
id6_pbf0
st64b x8,[sp]
id6_bar0
ld64b x8,[x19]
ldr x17,[sp,#448]
id6_bar8_neg
ldr x17,[sp,#384]
id6_t0_only
ld64b x8,[sp]
ldp x25,x26,[sp,#368]
id6_bf8_d3
add x16,sp,#64
st64b x0,[x16]
add x16,sp,#128
st64b x8,[x16]
add x20,x19,x17
add x16,x20,x17,lsl #1
ld64b x0,[x16]
add x16,x20,x17,lsl #2
ld64b x8,[x16]
id6_pbf0
st64b x8,[sp]
ld64b x8,[x20]
id6_t0_only
ld64b x8,[x30]
id6_sm_tw_lo
add x17,x30,#64
ld64b x8,[x17]
id6_sm_tw_hi
ld64b x8,[sp]
add x30,x30,#128
ld64b x20,[x30]
id6_bf_twd3_lo
add x30,x30,#64
ld64b x20,[x30]
id6_bf_twd3_hi
add x30,x30,#64
st64b x0,[sp]
ldp x24,x25,[sp,#400]
ldr x21,[sp,#392]
add x24,x19,x24
add x21,x19,x21
add x16,sp,#64
ld64b x0,[x16]
id6_sub_bf
st64b x8,[x24]
sub x17,x24,x25
ld64b x8,[x17]
id6_fold_o3_8_lo
st64b x8,[x17]
add x17,x17,#64
ld64b x8,[x17]
id6_fold_o3_8_hi
st64b x8,[x17]
add x16,sp,#128
ld64b x0,[x16]
ld64b x8,[sp]
id6_pbf0
st64b x8,[x21]
sub x17,x21,x25
ld64b x8,[x17]
id6_fold_o3_8_lo
st64b x8,[x17]
add x17,x17,#64
ld64b x8,[x17]
id6_fold_o3_8_hi
st64b x8,[x17]
add x19,x19,#64
.endm
.macro id6_s2_o3_u4_b2
id6_s2_o3_b2
id6_s2_o3_b2
id6_s2_o3_b2
id6_s2_o3_b2
.endm
.macro id6_s2_o3_u8_b2
id6_s2_o3_u4_b2
id6_s2_o3_u4_b2
.endm
.macro id6_s2_o3_u32_b2
id6_s2_o3_u8_b2
id6_s2_o3_u8_b2
id6_s2_o3_u8_b2
id6_s2_o3_u8_b2
.endm
.macro id6_s3_b2
ldr x17,[sp,#384]
add x16,x19,x17,lsl #1
ld64b x0,[x16]
add x16,x19,x17,lsl #2
ld64b x8,[x16]
id6_pbf0
st64b x8,[sp]
id6_bar0
ld64b x8,[x19]
ldr x17,[sp,#448]
id6_bar8_neg
ldr x17,[sp,#384]
id6_e0_t0
st64b x20,[x19]
ld64b x8,[sp]
ldp x25,x26,[sp,#368]
id6_bf8_d3
add x16,sp,#64
st64b x0,[x16]
add x16,sp,#128
st64b x8,[x16]
add x20,x19,x17
add x16,x20,x17,lsl #1
ld64b x0,[x16]
add x16,x20,x17,lsl #2
ld64b x8,[x16]
id6_pbf0
st64b x8,[sp]
ld64b x8,[x20]
id6_e0_t0
add x16,sp,#192
st64b x0,[x16]
ld64b x0,[x19]
ld64b x8,[x30]
id6_bf_tw_lo_y0only
add x17,x30,#64
ld64b x8,[x17]
id6_bf_tw_hi_y0only
st64b x20,[x19]
add x16,sp,#192
ld64b x0,[x16]
id6_sm_tw_hi
ld64b x8,[x30]
id6_sm_tw_lo
ld64b x8,[sp]
add x30,x30,#128
ld64b x20,[x30]
id6_bf_twd3_lo
add x30,x30,#64
ld64b x20,[x30]
id6_bf_twd3_hi
add x30,x30,#64
st64b x0,[sp]
ldp x24,x25,[sp,#400]
ldr x21,[sp,#392]
add x24,x19,x24
add x21,x19,x21
add x16,sp,#64
ld64b x0,[x16]
id6_sub_bf
st64b x8,[x24]
sub x17,x24,x25
ld64b x8,[x17]
id6_fold_add8
st64b x8,[x17]
add x16,sp,#128
ld64b x0,[x16]
ld64b x8,[sp]
id6_pbf0
st64b x8,[x21]
sub x17,x21,x25
ld64b x8,[x17]
id6_fold_add8
st64b x8,[x17]
add x19,x19,#64
.endm
.macro id6_s3_u4_b2
id6_s3_b2
id6_s3_b2
id6_s3_b2
id6_s3_b2
.endm
.macro id6_s3_u8_b2
id6_s3_u4_b2
id6_s3_u4_b2
.endm
.macro id6_s3_u32_b2
id6_s3_u8_b2
id6_s3_u8_b2
id6_s3_u8_b2
id6_s3_u8_b2
.endm
.macro id6_s3_o3_b2
ldr x17,[sp,#384]
add x16,x19,x17,lsl #1
ld64b x0,[x16]
add x16,x19,x17,lsl #2
ld64b x8,[x16]
id6_pbf0
st64b x8,[sp]
id6_bar0
ld64b x8,[x19]
ldr x17,[sp,#448]
id6_bar8_neg
ldr x17,[sp,#384]
id6_e0_t0
st64b x20,[x19]
ld64b x8,[sp]
ldp x25,x26,[sp,#368]
id6_bf8_d3
add x16,sp,#64
st64b x0,[x16]
add x16,sp,#128
st64b x8,[x16]
add x20,x19,x17
add x16,x20,x17,lsl #1
ld64b x0,[x16]
add x16,x20,x17,lsl #2
ld64b x8,[x16]
id6_pbf0
st64b x8,[sp]
ld64b x8,[x20]
id6_e0_t0
add x16,sp,#192
st64b x0,[x16]
ld64b x0,[x19]
ld64b x8,[x30]
id6_bf_tw_lo_y0only
add x17,x30,#64
ld64b x8,[x17]
id6_bf_tw_hi_y0only
st64b x20,[x19]
add x16,sp,#192
ld64b x0,[x16]
id6_sm_tw_hi
ld64b x8,[x30]
id6_sm_tw_lo
ld64b x8,[sp]
add x30,x30,#128
ld64b x20,[x30]
id6_bf_twd3_lo
add x30,x30,#64
ld64b x20,[x30]
id6_bf_twd3_hi
add x30,x30,#64
st64b x0,[sp]
ldp x24,x25,[sp,#400]
ldr x21,[sp,#392]
add x24,x19,x24
add x21,x19,x21
add x16,sp,#64
ld64b x0,[x16]
id6_sub_bf
st64b x8,[x24]
sub x17,x24,x25
ld64b x8,[x17]
id6_fold_o3_8_lo
st64b x8,[x17]
add x17,x17,#64
ld64b x8,[x17]
id6_fold_o3_8_hi
st64b x8,[x17]
add x16,sp,#128
ld64b x0,[x16]
ld64b x8,[sp]
id6_pbf0
st64b x8,[x21]
sub x17,x21,x25
ld64b x8,[x17]
id6_fold_o3_8_lo
st64b x8,[x17]
add x17,x17,#64
ld64b x8,[x17]
id6_fold_o3_8_hi
st64b x8,[x17]
add x19,x19,#64
.endm
.macro id6_s3_o3_u4_b2
id6_s3_o3_b2
id6_s3_o3_b2
id6_s3_o3_b2
id6_s3_o3_b2
.endm
.macro id6_s3_o3_u8_b2
id6_s3_o3_u4_b2
id6_s3_o3_u4_b2
.endm
.macro id6_s3_o3_u32_b2
id6_s3_o3_u8_b2
id6_s3_o3_u8_b2
id6_s3_o3_u8_b2
id6_s3_o3_u8_b2
.endm
.macro id6_s5_b2
ldr x17,[sp,#384]
add x16,x19,x17,lsl #1
ld64b x0,[x16]
add x16,x19,x17,lsl #2
ld64b x8,[x16]
id6_pbf0
st64b x8,[sp]
id6_bar0
ld64b x8,[x19]
ldr x17,[sp,#448]
id6_bar8_neg
ldr x17,[sp,#384]
id6_e0_t0
st64b x20,[x19]
ld64b x8,[sp]
ldp x25,x26,[sp,#368]
id6_bf8_d3
add x16,sp,#64
st64b x0,[x16]
add x16,sp,#128
st64b x8,[x16]
add x20,x19,x17
add x16,x20,x17,lsl #1
ld64b x0,[x16]
add x16,x20,x17,lsl #2
ld64b x8,[x16]
id6_pbf0
st64b x8,[sp]
ld64b x8,[x20]
id6_e0_t0
add x16,sp,#192
st64b x0,[x16]
ld64b x0,[x19]
ld64b x8,[x30]
id6_bf_tw_lo
add x17,x30,#64
ld64b x8,[x17]
id6_bf_tw_hi
st64b x20,[x19]
ldr x16,[sp,#408]
sub x17,x19,x16
ld64b x20,[x17]
id6_fold_sub20
st64b x20,[x17]
add x16,sp,#192
ld64b x0,[x16]
id6_sm_tw_hi
ld64b x8,[x30]
id6_sm_tw_lo
ld64b x8,[sp]
add x30,x30,#128
ld64b x20,[x30]
id6_bf_twd3_lo
add x30,x30,#64
ld64b x20,[x30]
id6_bf_twd3_hi
add x30,x30,#64
st64b x0,[sp]
ldp x24,x25,[sp,#400]
ldr x21,[sp,#392]
add x24,x19,x24
add x21,x19,x21
add x16,sp,#64
ld64b x0,[x16]
id6_sub_bf
st64b x8,[x24]
sub x17,x24,x25
ld64b x8,[x17]
id6_fold_add8
st64b x8,[x17]
add x16,sp,#128
ld64b x0,[x16]
ld64b x8,[sp]
id6_pbf0
sub x17,x21,x25
ld64b x8,[x17]
id6_fold_add8
st64b x8,[x17]
add x19,x19,#64
.endm
.macro id6_s5_u4_b2
id6_s5_b2
id6_s5_b2
id6_s5_b2
id6_s5_b2
.endm
.macro id6_s5_u8_b2
id6_s5_u4_b2
id6_s5_u4_b2
.endm
.macro id6_s5_u32_b2
id6_s5_u8_b2
id6_s5_u8_b2
id6_s5_u8_b2
id6_s5_u8_b2
.endm
.macro id6_s5_o3_b2
ldr x17,[sp,#384]
add x16,x19,x17,lsl #1
ld64b x0,[x16]
add x16,x19,x17,lsl #2
ld64b x8,[x16]
id6_pbf0
st64b x8,[sp]
id6_bar0
ld64b x8,[x19]
ldr x17,[sp,#448]
id6_bar8_neg
ldr x17,[sp,#384]
id6_e0_t0
st64b x20,[x19]
ld64b x8,[sp]
ldp x25,x26,[sp,#368]
id6_bf8_d3
add x16,sp,#64
st64b x0,[x16]
add x16,sp,#128
st64b x8,[x16]
add x20,x19,x17
add x16,x20,x17,lsl #1
ld64b x0,[x16]
add x16,x20,x17,lsl #2
ld64b x8,[x16]
id6_pbf0
st64b x8,[sp]
ld64b x8,[x20]
id6_e0_t0
add x16,sp,#192
st64b x0,[x16]
ld64b x0,[x19]
ld64b x8,[x30]
id6_bf_tw_lo
add x17,x30,#64
ld64b x8,[x17]
id6_bf_tw_hi
st64b x20,[x19]
ldr x16,[sp,#408]
sub x17,x19,x16
ld64b x20,[x17]
id6_fold_o3_20_lo
st64b x20,[x17]
add x17,x17,#64
ld64b x20,[x17]
id6_fold_o3_20_hi
st64b x20,[x17]
add x16,sp,#192
ld64b x0,[x16]
id6_sm_tw_hi
ld64b x8,[x30]
id6_sm_tw_lo
ld64b x8,[sp]
add x30,x30,#128
ld64b x20,[x30]
id6_bf_twd3_lo
add x30,x30,#64
ld64b x20,[x30]
id6_bf_twd3_hi
add x30,x30,#64
st64b x0,[sp]
ldp x24,x25,[sp,#400]
ldr x21,[sp,#392]
add x24,x19,x24
add x21,x19,x21
add x16,sp,#64
ld64b x0,[x16]
id6_sub_bf
st64b x8,[x24]
sub x17,x24,x25
ld64b x8,[x17]
id6_fold_o3_8_lo
st64b x8,[x17]
add x17,x17,#64
ld64b x8,[x17]
id6_fold_o3_8_hi
st64b x8,[x17]
add x16,sp,#128
ld64b x0,[x16]
ld64b x8,[sp]
id6_pbf0
sub x17,x21,x25
ld64b x8,[x17]
id6_fold_o3_8_lo
st64b x8,[x17]
add x17,x17,#64
ld64b x8,[x17]
id6_fold_o3_8_hi
st64b x8,[x17]
add x19,x19,#64
.endm
.macro id6_s5_o3_u4_b2
id6_s5_o3_b2
id6_s5_o3_b2
id6_s5_o3_b2
id6_s5_o3_b2
.endm
.macro id6_s5_o3_u8_b2
id6_s5_o3_u4_b2
id6_s5_o3_u4_b2
.endm
.macro id6_s5_o3_u32_b2
id6_s5_o3_u8_b2
id6_s5_o3_u8_b2
id6_s5_o3_u8_b2
id6_s5_o3_u8_b2
.endm
.p2align 4
.globl _ntt60_v107_idft6_nolsl_fold_nobar_x0_u64_ls64_asm
_ntt60_v107_idft6_nolsl_fold_nobar_x0_u64_ls64_asm:
cbz x1,L96n_done
mov x9,sp
sub x10,x9,#512
and sp,x10,#-64
stp x19,x20,[sp,#256]
stp x21,x22,[sp,#272]
stp x23,x24,[sp,#288]
stp x25,x26,[sp,#304]
stp x27,x28,[sp,#320]
stp x29,x30,[sp,#336]
str x9,[sp,#352]
mov x19,x0
ldp x28,x29,[x3,#0]
ldp x25,x26,[x3,#16]
stp x25,x26,[sp,#368]
str x6,[sp,#456]
lsl x16,x2,#1
stp x2,x16,[sp,#384]
add x16,x2,x2,lsl #2
stp x16,x5,[sp,#400]
mov x30,x4
cbnz x6,LID6_nb_disp
and x16,x1,#63
str x16,[sp,#360]
lsr x16,x1,#6
cbz x16,LID6_nb_s4_t8_chk
add x16,x30,x16,lsl #14
str x16,[sp,#440]
LID6_nb_s4_u64:
id6_s4_u64_nb
ldr x16,[sp,#440]
cmp x30,x16
b.ne LID6_nb_s4_u64
LID6_nb_s4_t8_chk:
ldr x16,[sp,#360]
lsr x17,x16,#3
cbz x17,LID6_nb_s4_t1_chk
and x16,x16,#7
str x16,[sp,#360]
add x17,x30,x17,lsl #11
str x17,[sp,#440]
LID6_nb_s4_u8:
id6_s4_u8_nb
ldr x16,[sp,#440]
cmp x30,x16
b.ne LID6_nb_s4_u8
LID6_nb_s4_t1_chk:
ldr x16,[sp,#360]
cbz x16,L96n_epilogue
LID6_nb_s4_t1:
id6_s4_nb
ldr x16,[sp,#360]
subs x16,x16,#1
str x16,[sp,#360]
b.ne LID6_nb_s4_t1
b L96n_epilogue
LID6_nb_disp:
cmp x6,#13
b.eq LID6_nb_s1_en
cmp x6,#5
b.eq LID6_nb_s2_en
cmp x6,#4
b.eq LID6_nb_s3_en
cmp x6,#2
b.eq LID6_nb_s5_en
b LID6_nb_edge_prep
LID6_nb_s1_en:
and x16,x1,#31
str x16,[sp,#360]
lsr x16,x1,#5
cbz x16,LID6_nb_s1_t8_chk
add x16,x30,x16,lsl #13
str x16,[sp,#440]
LID6_nb_s1_u32:
id6_s1_u32_nb
ldr x16,[sp,#440]
cmp x30,x16
b.ne LID6_nb_s1_u32
LID6_nb_s1_t8_chk:
ldr x16,[sp,#360]
lsr x17,x16,#3
cbz x17,LID6_nb_s1_t1_chk
and x16,x16,#7
str x16,[sp,#360]
add x17,x30,x17,lsl #11
str x17,[sp,#440]
LID6_nb_s1_u8:
id6_s1_u8_nb
ldr x16,[sp,#440]
cmp x30,x16
b.ne LID6_nb_s1_u8
LID6_nb_s1_t1_chk:
ldr x16,[sp,#360]
cbz x16,L96n_epilogue
LID6_nb_s1_t1:
id6_s1_nb
ldr x16,[sp,#360]
subs x16,x16,#1
str x16,[sp,#360]
b.ne LID6_nb_s1_t1
b L96n_epilogue
LID6_nb_s2_en:
and x16,x1,#31
str x16,[sp,#360]
lsr x16,x1,#5
cbz x16,LID6_nb_s2_t8_chk
add x16,x30,x16,lsl #13
str x16,[sp,#440]
LID6_nb_s2_u32:
id6_s2_u32_nb
ldr x16,[sp,#440]
cmp x30,x16
b.ne LID6_nb_s2_u32
LID6_nb_s2_t8_chk:
ldr x16,[sp,#360]
lsr x17,x16,#3
cbz x17,LID6_nb_s2_t1_chk
and x16,x16,#7
str x16,[sp,#360]
add x17,x30,x17,lsl #11
str x17,[sp,#440]
LID6_nb_s2_u8:
id6_s2_u8_nb
ldr x16,[sp,#440]
cmp x30,x16
b.ne LID6_nb_s2_u8
LID6_nb_s2_t1_chk:
ldr x16,[sp,#360]
cbz x16,L96n_epilogue
LID6_nb_s2_t1:
id6_s2_nb
ldr x16,[sp,#360]
subs x16,x16,#1
str x16,[sp,#360]
b.ne LID6_nb_s2_t1
b L96n_epilogue
LID6_nb_s3_en:
and x16,x1,#31
str x16,[sp,#360]
lsr x16,x1,#5
cbz x16,LID6_nb_s3_t8_chk
add x16,x30,x16,lsl #13
str x16,[sp,#440]
LID6_nb_s3_u32:
id6_s3_u32_nb
ldr x16,[sp,#440]
cmp x30,x16
b.ne LID6_nb_s3_u32
LID6_nb_s3_t8_chk:
ldr x16,[sp,#360]
lsr x17,x16,#3
cbz x17,LID6_nb_s3_t1_chk
and x16,x16,#7
str x16,[sp,#360]
add x17,x30,x17,lsl #11
str x17,[sp,#440]
LID6_nb_s3_u8:
id6_s3_u8_nb
ldr x16,[sp,#440]
cmp x30,x16
b.ne LID6_nb_s3_u8
LID6_nb_s3_t1_chk:
ldr x16,[sp,#360]
cbz x16,L96n_epilogue
LID6_nb_s3_t1:
id6_s3_nb
ldr x16,[sp,#360]
subs x16,x16,#1
str x16,[sp,#360]
b.ne LID6_nb_s3_t1
b L96n_epilogue
LID6_nb_s5_en:
and x16,x1,#31
str x16,[sp,#360]
lsr x16,x1,#5
cbz x16,LID6_nb_s5_t8_chk
add x16,x30,x16,lsl #13
str x16,[sp,#440]
LID6_nb_s5_u32:
id6_s5_u32_nb
ldr x16,[sp,#440]
cmp x30,x16
b.ne LID6_nb_s5_u32
LID6_nb_s5_t8_chk:
ldr x16,[sp,#360]
lsr x17,x16,#3
cbz x17,LID6_nb_s5_t1_chk
and x16,x16,#7
str x16,[sp,#360]
add x17,x30,x17,lsl #11
str x17,[sp,#440]
LID6_nb_s5_u8:
id6_s5_u8_nb
ldr x16,[sp,#440]
cmp x30,x16
b.ne LID6_nb_s5_u8
LID6_nb_s5_t1_chk:
ldr x16,[sp,#360]
cbz x16,L96n_epilogue
LID6_nb_s5_t1:
id6_s5_nb
ldr x16,[sp,#360]
subs x16,x16,#1
str x16,[sp,#360]
b.ne LID6_nb_s5_t1
b L96n_epilogue
LID6_nb_edge_prep:
str x1,[sp,#360]
add x20,x0,x2
add x21,x20,x2
add x22,x21,x2
add x23,x22,x2
add x24,x23,x2
mov x27,x4
stp x20,x22,[sp,#384]
stp x23,x27,[sp,#400]
str x5,[sp,#432]
add x30,sp,#192
L96n_edge_init:
str x1,[sp,#440]
L96n_edge_loop:
stp x20,x22,[sp,#384]
stp x23,x27,[sp,#400]
ld64b x0,[x21]
ld64b x8,[x23]
add x0,x0,x8
sub x8,x0,x8,lsl #1
add x1,x1,x9
sub x9,x1,x9,lsl #1
add x2,x2,x10
sub x10,x2,x10,lsl #1
add x3,x3,x11
sub x11,x3,x11,lsl #1
add x4,x4,x12
sub x12,x4,x12,lsl #1
add x5,x5,x13
sub x13,x5,x13,lsl #1
add x6,x6,x14
sub x14,x6,x14,lsl #1
add x7,x7,x15
sub x15,x7,x15,lsl #1
st64b x8,[x30]
smulh x16,x0,x29
msub x0,x16,x28,x0
smulh x16,x1,x29
msub x1,x16,x28,x1
smulh x16,x2,x29
msub x2,x16,x28,x2
smulh x16,x3,x29
msub x3,x16,x28,x3
smulh x16,x4,x29
msub x4,x16,x28,x4
smulh x16,x5,x29
msub x5,x16,x28,x5
smulh x16,x6,x29
msub x6,x16,x28,x6
smulh x16,x7,x29
msub x7,x16,x28,x7
ld64b x8,[x19]
stp x21,x24,[sp,#416]
add x20,x8,x0
sub x0,x0,x8,lsl #1
add x21,x9,x1
sub x1,x1,x9,lsl #1
add x22,x10,x2
sub x2,x2,x10,lsl #1
add x23,x11,x3
sub x3,x3,x11,lsl #1
add x24,x12,x4
sub x4,x4,x12,lsl #1
add x25,x13,x5
sub x5,x5,x13,lsl #1
add x26,x14,x6
sub x6,x6,x14,lsl #1
add x27,x15,x7
sub x7,x7,x15,lsl #1
st64b x20,[sp]
ld64b x8,[x30]
ldp x25,x26,[sp,#368]
smulh x16,x8,x26
madd x8,x8,x25,x0
msub x8,x16,x28,x8
sub x0,x8,x0,lsl #1
smulh x16,x9,x26
madd x9,x9,x25,x1
msub x9,x16,x28,x9
sub x1,x9,x1,lsl #1
smulh x16,x10,x26
madd x10,x10,x25,x2
msub x10,x16,x28,x10
sub x2,x10,x2,lsl #1
smulh x16,x11,x26
madd x11,x11,x25,x3
msub x11,x16,x28,x11
sub x3,x11,x3,lsl #1
smulh x16,x12,x26
madd x12,x12,x25,x4
msub x12,x16,x28,x12
sub x4,x12,x4,lsl #1
smulh x16,x13,x26
madd x13,x13,x25,x5
msub x13,x16,x28,x13
sub x5,x13,x5,lsl #1
smulh x16,x14,x26
madd x14,x14,x25,x6
msub x14,x16,x28,x14
sub x6,x14,x6,lsl #1
smulh x16,x15,x26
madd x15,x15,x25,x7
msub x15,x16,x28,x15
sub x7,x15,x7,lsl #1
add x16,sp,#64
st64b x0,[x16]
add x16,sp,#128
st64b x8,[x16]
ldp x20,x22,[sp,#384]
ldr x17,[sp,#408]
ld64b x0,[x22]
ldr x24,[sp,#424]
ld64b x8,[x24]
add x0,x0,x8
sub x8,x0,x8,lsl #1
add x1,x1,x9
sub x9,x1,x9,lsl #1
add x2,x2,x10
sub x10,x2,x10,lsl #1
add x3,x3,x11
sub x11,x3,x11,lsl #1
add x4,x4,x12
sub x12,x4,x12,lsl #1
add x5,x5,x13
sub x13,x5,x13,lsl #1
add x6,x6,x14
sub x14,x6,x14,lsl #1
add x7,x7,x15
sub x15,x7,x15,lsl #1
st64b x8,[x30]
ld64b x8,[x20]
add x20,x8,x0
sub x0,x0,x8,lsl #1
add x21,x9,x1
sub x1,x1,x9,lsl #1
add x22,x10,x2
sub x2,x2,x10,lsl #1
add x23,x11,x3
sub x3,x3,x11,lsl #1
add x24,x12,x4
sub x4,x4,x12,lsl #1
add x25,x13,x5
sub x5,x5,x13,lsl #1
add x26,x14,x6
sub x6,x6,x14,lsl #1
add x27,x15,x7
sub x7,x7,x15,lsl #1
ld64b x8,[x17]
ldr x16,[sp,#456]
tbz x16,#0,L96n_e_do_o0
tbnz x16,#2,L96n_e_skip_o0
L96n_e_do_o0:
smulh x16,x0,x9
mul x0,x0,x8
msub x0,x16,x28,x0
smulh x16,x20,x9
mul x20,x20,x8
msub x20,x16,x28,x20
smulh x16,x1,x11
mul x1,x1,x10
msub x1,x16,x28,x1
smulh x16,x21,x11
mul x21,x21,x10
msub x21,x16,x28,x21
smulh x16,x2,x13
mul x2,x2,x12
msub x2,x16,x28,x2
smulh x16,x22,x13
mul x22,x22,x12
msub x22,x16,x28,x22
smulh x16,x3,x15
mul x3,x3,x14
msub x3,x16,x28,x3
smulh x16,x23,x15
mul x23,x23,x14
msub x23,x16,x28,x23
add x17,x17,#64
ld64b x8,[x17]
smulh x16,x4,x9
mul x4,x4,x8
msub x4,x16,x28,x4
smulh x16,x24,x9
mul x24,x24,x8
msub x24,x16,x28,x24
smulh x16,x5,x11
mul x5,x5,x10
msub x5,x16,x28,x5
smulh x16,x25,x11
mul x25,x25,x10
msub x25,x16,x28,x25
smulh x16,x6,x13
mul x6,x6,x12
msub x6,x16,x28,x6
smulh x16,x26,x13
mul x26,x26,x12
msub x26,x16,x28,x26
smulh x16,x7,x15
mul x7,x7,x14
msub x7,x16,x28,x7
smulh x16,x27,x15
mul x27,x27,x14
msub x27,x16,x28,x27
add x17,x17,#64
ldr x16,[sp,#384]
st64b x20,[x16]
b L96n_e_o0_dn
L96n_e_skip_o0:
smulh x16,x0,x9
mul x0,x0,x8
msub x0,x16,x28,x0
smulh x16,x1,x11
mul x1,x1,x10
msub x1,x16,x28,x1
smulh x16,x2,x13
mul x2,x2,x12
msub x2,x16,x28,x2
smulh x16,x3,x15
mul x3,x3,x14
msub x3,x16,x28,x3
add x17,x17,#64
ld64b x8,[x17]
smulh x16,x4,x9
mul x4,x4,x8
msub x4,x16,x28,x4
smulh x16,x5,x11
mul x5,x5,x10
msub x5,x16,x28,x5
smulh x16,x6,x13
mul x6,x6,x12
msub x6,x16,x28,x6
smulh x16,x7,x15
mul x7,x7,x14
msub x7,x16,x28,x7
add x17,x17,#64
L96n_e_o0_dn:
ld64b x8,[x30]
ld64b x20,[x17]
smulh x16,x8,x21
madd x8,x8,x20,x0
msub x8,x16,x28,x8
sub x0,x8,x0,lsl #1
smulh x16,x9,x23
madd x9,x9,x22,x1
msub x9,x16,x28,x9
sub x1,x9,x1,lsl #1
smulh x16,x10,x25
madd x10,x10,x24,x2
msub x10,x16,x28,x10
sub x2,x10,x2,lsl #1
smulh x16,x11,x27
madd x11,x11,x26,x3
msub x11,x16,x28,x11
sub x3,x11,x3,lsl #1
add x17,x17,#64
ld64b x20,[x17]
smulh x16,x12,x21
madd x12,x12,x20,x4
msub x12,x16,x28,x12
sub x4,x12,x4,lsl #1
smulh x16,x13,x23
madd x13,x13,x22,x5
msub x13,x16,x28,x13
sub x5,x13,x5,lsl #1
smulh x16,x14,x25
madd x14,x14,x24,x6
msub x14,x16,x28,x14
sub x6,x14,x6,lsl #1
smulh x16,x15,x27
madd x15,x15,x26,x7
msub x15,x16,x28,x15
sub x7,x15,x7,lsl #1
add x17,x17,#64
str x17,[sp,#408]
st64b x0,[x30]
ldp x21,x24,[sp,#416]
ldr x25,[sp,#432]
ldr x26,[sp,#456]
add x16,sp,#64
ld64b x0,[x16]
sub x0,x8,x0
sub x8,x0,x8,lsl #1
sub x1,x9,x1
sub x9,x1,x9,lsl #1
sub x2,x10,x2
sub x10,x2,x10,lsl #1
sub x3,x11,x3
sub x11,x3,x11,lsl #1
sub x4,x12,x4
sub x12,x4,x12,lsl #1
sub x5,x13,x5
sub x13,x5,x13,lsl #1
sub x6,x14,x6
sub x14,x6,x14,lsl #1
sub x7,x15,x7
sub x15,x7,x15,lsl #1
st64b x8,[x24]
tbnz x26,#3,L96n_e_raw_s4
sub x17,x24,x25
ld64b x8,[x17]
add x8,x8,x0
smulh x16,x8,x29
msub x8,x16,x28,x8
add x9,x9,x1
smulh x16,x9,x29
msub x9,x16,x28,x9
add x10,x10,x2
smulh x16,x10,x29
msub x10,x16,x28,x10
add x11,x11,x3
smulh x16,x11,x29
msub x11,x16,x28,x11
add x12,x12,x4
smulh x16,x12,x29
msub x12,x16,x28,x12
add x13,x13,x5
smulh x16,x13,x29
msub x13,x16,x28,x13
add x14,x14,x6
smulh x16,x14,x29
msub x14,x16,x28,x14
add x15,x15,x7
smulh x16,x15,x29
msub x15,x16,x28,x15
st64b x8,[x17]
b L96n_e_out2
L96n_e_raw_s4:
ldr x17,[sp,#400]
st64b x0,[x17]
L96n_e_out2:
add x16,sp,#128
ld64b x0,[x16]
ld64b x8,[x30]
add x0,x0,x8
sub x8,x0,x8,lsl #1
add x1,x1,x9
sub x9,x1,x9,lsl #1
add x2,x2,x10
sub x10,x2,x10,lsl #1
add x3,x3,x11
sub x11,x3,x11,lsl #1
add x4,x4,x12
sub x12,x4,x12,lsl #1
add x5,x5,x13
sub x13,x5,x13,lsl #1
add x6,x6,x14
sub x14,x6,x14,lsl #1
add x7,x7,x15
sub x15,x7,x15,lsl #1
tbnz x26,#1,L96n_e_skip_s2
st64b x8,[x21]
L96n_e_skip_s2:
tbnz x26,#3,L96n_e_raw_s5
sub x17,x21,x25
ld64b x8,[x17]
add x8,x8,x0
smulh x16,x8,x29
msub x8,x16,x28,x8
add x9,x9,x1
smulh x16,x9,x29
msub x9,x16,x28,x9
add x10,x10,x2
smulh x16,x10,x29
msub x10,x16,x28,x10
add x11,x11,x3
smulh x16,x11,x29
msub x11,x16,x28,x11
add x12,x12,x4
smulh x16,x12,x29
msub x12,x16,x28,x12
add x13,x13,x5
smulh x16,x13,x29
msub x13,x16,x28,x13
add x14,x14,x6
smulh x16,x14,x29
msub x14,x16,x28,x14
add x15,x15,x7
smulh x16,x15,x29
msub x15,x16,x28,x15
st64b x8,[x17]
b L96n_e_out3
L96n_e_raw_s5:
ldr x17,[sp,#392]
st64b x0,[x17]
L96n_e_out3:
tbz x26,#0,L96n_e_do_s03
tbnz x26,#2,L96n_e_adv
L96n_e_do_s03:
ld64b x0,[sp]
ldr x17,[sp,#384]
ld64b x8,[x17]
add x0,x0,x8
sub x8,x0,x8,lsl #1
add x1,x1,x9
sub x9,x1,x9,lsl #1
add x2,x2,x10
sub x10,x2,x10,lsl #1
add x3,x3,x11
sub x11,x3,x11,lsl #1
add x4,x4,x12
sub x12,x4,x12,lsl #1
add x5,x5,x13
sub x13,x5,x13,lsl #1
add x6,x6,x14
sub x14,x6,x14,lsl #1
add x7,x7,x15
sub x15,x7,x15,lsl #1
tbnz x26,#0,L96n_e_skip_s0
st64b x0,[x19]
L96n_e_skip_s0:
tbnz x26,#2,L96n_e_adv
sub x17,x19,x25
ld64b x0,[x17]
add x0,x0,x8
smulh x16,x0,x29
msub x0,x16,x28,x0
add x1,x1,x9
smulh x16,x1,x29
msub x1,x16,x28,x1
add x2,x2,x10
smulh x16,x2,x29
msub x2,x16,x28,x2
add x3,x3,x11
smulh x16,x3,x29
msub x3,x16,x28,x3
add x4,x4,x12
smulh x16,x4,x29
msub x4,x16,x28,x4
add x5,x5,x13
smulh x16,x5,x29
msub x5,x16,x28,x5
add x6,x6,x14
smulh x16,x6,x29
msub x6,x16,x28,x6
add x7,x7,x15
smulh x16,x7,x29
msub x7,x16,x28,x7
st64b x0,[x17]
L96n_e_adv:
ldp x20,x22,[sp,#384]
ldp x23,x27,[sp,#400]
add x19,x19,#64
add x20,x20,#64
add x21,x21,#64
add x22,x22,#64
add x23,x23,#64
add x24,x24,#64
ldr x16,[sp,#440]
subs x16,x16,#1
str x16,[sp,#440]
b.ne L96n_edge_loop
L96n_epilogue:
ldr x9,[sp,#352]
ldp x19,x20,[sp,#256]
ldp x21,x22,[sp,#272]
ldp x23,x24,[sp,#288]
ldp x25,x26,[sp,#304]
ldp x27,x28,[sp,#320]
ldp x29,x30,[sp,#336]
mov sp,x9
L96n_done:
ret
.p2align 4
.globl _ntt60_v107_idft6_nolsl_fold_bar2_u64_ls64_asm
_ntt60_v107_idft6_nolsl_fold_bar2_u64_ls64_asm:
cbz x1,L96b_done
mov x9,sp
sub x10,x9,#512
and sp,x10,#-64
stp x19,x20,[sp,#256]
stp x21,x22,[sp,#272]
stp x23,x24,[sp,#288]
stp x25,x26,[sp,#304]
stp x27,x28,[sp,#320]
stp x29,x30,[sp,#336]
str x9,[sp,#352]
mov x19,x0
ldp x28,x29,[x3,#0]
ldp x25,x26,[x3,#16]
stp x25,x26,[sp,#368]
neg x17,x29
str x17,[sp,#448]
str x6,[sp,#456]
lsl x16,x2,#1
stp x2,x16,[sp,#384]
add x16,x2,x2,lsl #2
stp x16,x5,[sp,#400]
mov x30,x4
cbnz x6,LID6_b2_disp
and x16,x1,#63
str x16,[sp,#360]
lsr x16,x1,#6
cbz x16,LID6_b2_s4_t8_chk
add x16,x30,x16,lsl #14
str x16,[sp,#440]
LID6_b2_s4_u64:
id6_s4_u64_b2
ldr x16,[sp,#440]
cmp x30,x16
b.ne LID6_b2_s4_u64
LID6_b2_s4_t8_chk:
ldr x16,[sp,#360]
lsr x17,x16,#3
cbz x17,LID6_b2_s4_t1_chk
and x16,x16,#7
str x16,[sp,#360]
add x17,x30,x17,lsl #11
str x17,[sp,#440]
LID6_b2_s4_u8:
id6_s4_u8_b2
ldr x16,[sp,#440]
cmp x30,x16
b.ne LID6_b2_s4_u8
LID6_b2_s4_t1_chk:
ldr x16,[sp,#360]
cbz x16,L96b_epilogue
LID6_b2_s4_t1:
id6_s4_b2
ldr x16,[sp,#360]
subs x16,x16,#1
str x16,[sp,#360]
b.ne LID6_b2_s4_t1
b L96b_epilogue
LID6_b2_disp:
cmp x6,#13
b.eq LID6_b2_s1_en
cmp x6,#5
b.eq LID6_b2_s2_en
cmp x6,#4
b.eq LID6_b2_s3_en
cmp x6,#2
b.eq LID6_b2_s5_en
b LID6_b2_edge_prep
LID6_b2_s1_en:
and x16,x1,#31
str x16,[sp,#360]
lsr x16,x1,#5
cbz x16,LID6_b2_s1_t8_chk
add x16,x30,x16,lsl #13
str x16,[sp,#440]
LID6_b2_s1_u32:
id6_s1_u32_b2
ldr x16,[sp,#440]
cmp x30,x16
b.ne LID6_b2_s1_u32
LID6_b2_s1_t8_chk:
ldr x16,[sp,#360]
lsr x17,x16,#3
cbz x17,LID6_b2_s1_t1_chk
and x16,x16,#7
str x16,[sp,#360]
add x17,x30,x17,lsl #11
str x17,[sp,#440]
LID6_b2_s1_u8:
id6_s1_u8_b2
ldr x16,[sp,#440]
cmp x30,x16
b.ne LID6_b2_s1_u8
LID6_b2_s1_t1_chk:
ldr x16,[sp,#360]
cbz x16,L96b_epilogue
LID6_b2_s1_t1:
id6_s1_b2
ldr x16,[sp,#360]
subs x16,x16,#1
str x16,[sp,#360]
b.ne LID6_b2_s1_t1
b L96b_epilogue
LID6_b2_s2_en:
and x16,x1,#31
str x16,[sp,#360]
lsr x16,x1,#5
cbz x16,LID6_b2_s2_t8_chk
add x16,x30,x16,lsl #13
str x16,[sp,#440]
LID6_b2_s2_u32:
id6_s2_u32_b2
ldr x16,[sp,#440]
cmp x30,x16
b.ne LID6_b2_s2_u32
LID6_b2_s2_t8_chk:
ldr x16,[sp,#360]
lsr x17,x16,#3
cbz x17,LID6_b2_s2_t1_chk
and x16,x16,#7
str x16,[sp,#360]
add x17,x30,x17,lsl #11
str x17,[sp,#440]
LID6_b2_s2_u8:
id6_s2_u8_b2
ldr x16,[sp,#440]
cmp x30,x16
b.ne LID6_b2_s2_u8
LID6_b2_s2_t1_chk:
ldr x16,[sp,#360]
cbz x16,L96b_epilogue
LID6_b2_s2_t1:
id6_s2_b2
ldr x16,[sp,#360]
subs x16,x16,#1
str x16,[sp,#360]
b.ne LID6_b2_s2_t1
b L96b_epilogue
LID6_b2_s3_en:
and x16,x1,#31
str x16,[sp,#360]
lsr x16,x1,#5
cbz x16,LID6_b2_s3_t8_chk
add x16,x30,x16,lsl #13
str x16,[sp,#440]
LID6_b2_s3_u32:
id6_s3_u32_b2
ldr x16,[sp,#440]
cmp x30,x16
b.ne LID6_b2_s3_u32
LID6_b2_s3_t8_chk:
ldr x16,[sp,#360]
lsr x17,x16,#3
cbz x17,LID6_b2_s3_t1_chk
and x16,x16,#7
str x16,[sp,#360]
add x17,x30,x17,lsl #11
str x17,[sp,#440]
LID6_b2_s3_u8:
id6_s3_u8_b2
ldr x16,[sp,#440]
cmp x30,x16
b.ne LID6_b2_s3_u8
LID6_b2_s3_t1_chk:
ldr x16,[sp,#360]
cbz x16,L96b_epilogue
LID6_b2_s3_t1:
id6_s3_b2
ldr x16,[sp,#360]
subs x16,x16,#1
str x16,[sp,#360]
b.ne LID6_b2_s3_t1
b L96b_epilogue
LID6_b2_s5_en:
and x16,x1,#31
str x16,[sp,#360]
lsr x16,x1,#5
cbz x16,LID6_b2_s5_t8_chk
add x16,x30,x16,lsl #13
str x16,[sp,#440]
LID6_b2_s5_u32:
id6_s5_u32_b2
ldr x16,[sp,#440]
cmp x30,x16
b.ne LID6_b2_s5_u32
LID6_b2_s5_t8_chk:
ldr x16,[sp,#360]
lsr x17,x16,#3
cbz x17,LID6_b2_s5_t1_chk
and x16,x16,#7
str x16,[sp,#360]
add x17,x30,x17,lsl #11
str x17,[sp,#440]
LID6_b2_s5_u8:
id6_s5_u8_b2
ldr x16,[sp,#440]
cmp x30,x16
b.ne LID6_b2_s5_u8
LID6_b2_s5_t1_chk:
ldr x16,[sp,#360]
cbz x16,L96b_epilogue
LID6_b2_s5_t1:
id6_s5_b2
ldr x16,[sp,#360]
subs x16,x16,#1
str x16,[sp,#360]
b.ne LID6_b2_s5_t1
b L96b_epilogue
LID6_b2_edge_prep:
str x1,[sp,#360]
add x20,x0,x2
add x21,x20,x2
add x22,x21,x2
add x23,x22,x2
add x24,x23,x2
mov x27,x4
stp x20,x22,[sp,#384]
stp x23,x27,[sp,#400]
str x5,[sp,#432]
add x30,sp,#192
L96b_edge_init:
str x1,[sp,#440]
L96b_edge_loop:
stp x20,x22,[sp,#384]
stp x23,x27,[sp,#400]
ld64b x0,[x21]
ld64b x8,[x23]
add x0,x0,x8
sub x8,x0,x8,lsl #1
add x1,x1,x9
sub x9,x1,x9,lsl #1
add x2,x2,x10
sub x10,x2,x10,lsl #1
add x3,x3,x11
sub x11,x3,x11,lsl #1
add x4,x4,x12
sub x12,x4,x12,lsl #1
add x5,x5,x13
sub x13,x5,x13,lsl #1
add x6,x6,x14
sub x14,x6,x14,lsl #1
add x7,x7,x15
sub x15,x7,x15,lsl #1
st64b x8,[x30]
smulh x16,x0,x29
msub x0,x16,x28,x0
smulh x16,x1,x29
msub x1,x16,x28,x1
smulh x16,x2,x29
msub x2,x16,x28,x2
smulh x16,x3,x29
msub x3,x16,x28,x3
smulh x16,x4,x29
msub x4,x16,x28,x4
smulh x16,x5,x29
msub x5,x16,x28,x5
smulh x16,x6,x29
msub x6,x16,x28,x6
smulh x16,x7,x29
msub x7,x16,x28,x7
ld64b x8,[x19]
ldr x17,[sp,#448]
smulh x16,x8,x17
madd x8,x16,x28,x8
smulh x16,x9,x17
madd x9,x16,x28,x9
smulh x16,x10,x17
madd x10,x16,x28,x10
smulh x16,x11,x17
madd x11,x16,x28,x11
smulh x16,x12,x17
madd x12,x16,x28,x12
smulh x16,x13,x17
madd x13,x16,x28,x13
smulh x16,x14,x17
madd x14,x16,x28,x14
smulh x16,x15,x17
madd x15,x16,x28,x15
stp x21,x24,[sp,#416]
add x20,x8,x0
sub x0,x0,x8,lsl #1
add x21,x9,x1
sub x1,x1,x9,lsl #1
add x22,x10,x2
sub x2,x2,x10,lsl #1
add x23,x11,x3
sub x3,x3,x11,lsl #1
add x24,x12,x4
sub x4,x4,x12,lsl #1
add x25,x13,x5
sub x5,x5,x13,lsl #1
add x26,x14,x6
sub x6,x6,x14,lsl #1
add x27,x15,x7
sub x7,x7,x15,lsl #1
st64b x20,[sp]
ld64b x8,[x30]
ldp x25,x26,[sp,#368]
smulh x16,x8,x26
madd x8,x8,x25,x0
msub x8,x16,x28,x8
sub x0,x8,x0,lsl #1
smulh x16,x9,x26
madd x9,x9,x25,x1
msub x9,x16,x28,x9
sub x1,x9,x1,lsl #1
smulh x16,x10,x26
madd x10,x10,x25,x2
msub x10,x16,x28,x10
sub x2,x10,x2,lsl #1
smulh x16,x11,x26
madd x11,x11,x25,x3
msub x11,x16,x28,x11
sub x3,x11,x3,lsl #1
smulh x16,x12,x26
madd x12,x12,x25,x4
msub x12,x16,x28,x12
sub x4,x12,x4,lsl #1
smulh x16,x13,x26
madd x13,x13,x25,x5
msub x13,x16,x28,x13
sub x5,x13,x5,lsl #1
smulh x16,x14,x26
madd x14,x14,x25,x6
msub x14,x16,x28,x14
sub x6,x14,x6,lsl #1
smulh x16,x15,x26
madd x15,x15,x25,x7
msub x15,x16,x28,x15
sub x7,x15,x7,lsl #1
add x16,sp,#64
st64b x0,[x16]
add x16,sp,#128
st64b x8,[x16]
ldp x20,x22,[sp,#384]
ldr x17,[sp,#408]
ld64b x0,[x22]
ldr x24,[sp,#424]
ld64b x8,[x24]
add x0,x0,x8
sub x8,x0,x8,lsl #1
add x1,x1,x9
sub x9,x1,x9,lsl #1
add x2,x2,x10
sub x10,x2,x10,lsl #1
add x3,x3,x11
sub x11,x3,x11,lsl #1
add x4,x4,x12
sub x12,x4,x12,lsl #1
add x5,x5,x13
sub x13,x5,x13,lsl #1
add x6,x6,x14
sub x14,x6,x14,lsl #1
add x7,x7,x15
sub x15,x7,x15,lsl #1
st64b x8,[x30]
ld64b x8,[x20]
add x20,x8,x0
sub x0,x0,x8,lsl #1
add x21,x9,x1
sub x1,x1,x9,lsl #1
add x22,x10,x2
sub x2,x2,x10,lsl #1
add x23,x11,x3
sub x3,x3,x11,lsl #1
add x24,x12,x4
sub x4,x4,x12,lsl #1
add x25,x13,x5
sub x5,x5,x13,lsl #1
add x26,x14,x6
sub x6,x6,x14,lsl #1
add x27,x15,x7
sub x7,x7,x15,lsl #1
ld64b x8,[x17]
ldr x16,[sp,#456]
tbz x16,#0,L96b_e_do_o0
tbnz x16,#2,L96b_e_skip_o0
L96b_e_do_o0:
smulh x16,x0,x9
mul x0,x0,x8
msub x0,x16,x28,x0
smulh x16,x20,x9
mul x20,x20,x8
msub x20,x16,x28,x20
smulh x16,x1,x11
mul x1,x1,x10
msub x1,x16,x28,x1
smulh x16,x21,x11
mul x21,x21,x10
msub x21,x16,x28,x21
smulh x16,x2,x13
mul x2,x2,x12
msub x2,x16,x28,x2
smulh x16,x22,x13
mul x22,x22,x12
msub x22,x16,x28,x22
smulh x16,x3,x15
mul x3,x3,x14
msub x3,x16,x28,x3
smulh x16,x23,x15
mul x23,x23,x14
msub x23,x16,x28,x23
add x17,x17,#64
ld64b x8,[x17]
smulh x16,x4,x9
mul x4,x4,x8
msub x4,x16,x28,x4
smulh x16,x24,x9
mul x24,x24,x8
msub x24,x16,x28,x24
smulh x16,x5,x11
mul x5,x5,x10
msub x5,x16,x28,x5
smulh x16,x25,x11
mul x25,x25,x10
msub x25,x16,x28,x25
smulh x16,x6,x13
mul x6,x6,x12
msub x6,x16,x28,x6
smulh x16,x26,x13
mul x26,x26,x12
msub x26,x16,x28,x26
smulh x16,x7,x15
mul x7,x7,x14
msub x7,x16,x28,x7
smulh x16,x27,x15
mul x27,x27,x14
msub x27,x16,x28,x27
add x17,x17,#64
ldr x16,[sp,#384]
st64b x20,[x16]
b L96b_e_o0_dn
L96b_e_skip_o0:
smulh x16,x0,x9
mul x0,x0,x8
msub x0,x16,x28,x0
smulh x16,x1,x11
mul x1,x1,x10
msub x1,x16,x28,x1
smulh x16,x2,x13
mul x2,x2,x12
msub x2,x16,x28,x2
smulh x16,x3,x15
mul x3,x3,x14
msub x3,x16,x28,x3
add x17,x17,#64
ld64b x8,[x17]
smulh x16,x4,x9
mul x4,x4,x8
msub x4,x16,x28,x4
smulh x16,x5,x11
mul x5,x5,x10
msub x5,x16,x28,x5
smulh x16,x6,x13
mul x6,x6,x12
msub x6,x16,x28,x6
smulh x16,x7,x15
mul x7,x7,x14
msub x7,x16,x28,x7
add x17,x17,#64
L96b_e_o0_dn:
ld64b x8,[x30]
ld64b x20,[x17]
smulh x16,x8,x21
madd x8,x8,x20,x0
msub x8,x16,x28,x8
sub x0,x8,x0,lsl #1
smulh x16,x9,x23
madd x9,x9,x22,x1
msub x9,x16,x28,x9
sub x1,x9,x1,lsl #1
smulh x16,x10,x25
madd x10,x10,x24,x2
msub x10,x16,x28,x10
sub x2,x10,x2,lsl #1
smulh x16,x11,x27
madd x11,x11,x26,x3
msub x11,x16,x28,x11
sub x3,x11,x3,lsl #1
add x17,x17,#64
ld64b x20,[x17]
smulh x16,x12,x21
madd x12,x12,x20,x4
msub x12,x16,x28,x12
sub x4,x12,x4,lsl #1
smulh x16,x13,x23
madd x13,x13,x22,x5
msub x13,x16,x28,x13
sub x5,x13,x5,lsl #1
smulh x16,x14,x25
madd x14,x14,x24,x6
msub x14,x16,x28,x14
sub x6,x14,x6,lsl #1
smulh x16,x15,x27
madd x15,x15,x26,x7
msub x15,x16,x28,x15
sub x7,x15,x7,lsl #1
add x17,x17,#64
str x17,[sp,#408]
st64b x0,[x30]
ldp x21,x24,[sp,#416]
ldr x25,[sp,#432]
ldr x26,[sp,#456]
add x16,sp,#64
ld64b x0,[x16]
sub x0,x8,x0
sub x8,x0,x8,lsl #1
sub x1,x9,x1
sub x9,x1,x9,lsl #1
sub x2,x10,x2
sub x10,x2,x10,lsl #1
sub x3,x11,x3
sub x11,x3,x11,lsl #1
sub x4,x12,x4
sub x12,x4,x12,lsl #1
sub x5,x13,x5
sub x13,x5,x13,lsl #1
sub x6,x14,x6
sub x14,x6,x14,lsl #1
sub x7,x15,x7
sub x15,x7,x15,lsl #1
st64b x8,[x24]
tbnz x26,#3,L96b_e_raw_s4
sub x17,x24,x25
ld64b x8,[x17]
add x8,x8,x0
smulh x16,x8,x29
msub x8,x16,x28,x8
add x9,x9,x1
smulh x16,x9,x29
msub x9,x16,x28,x9
add x10,x10,x2
smulh x16,x10,x29
msub x10,x16,x28,x10
add x11,x11,x3
smulh x16,x11,x29
msub x11,x16,x28,x11
add x12,x12,x4
smulh x16,x12,x29
msub x12,x16,x28,x12
add x13,x13,x5
smulh x16,x13,x29
msub x13,x16,x28,x13
add x14,x14,x6
smulh x16,x14,x29
msub x14,x16,x28,x14
add x15,x15,x7
smulh x16,x15,x29
msub x15,x16,x28,x15
st64b x8,[x17]
b L96b_e_out2
L96b_e_raw_s4:
ldr x17,[sp,#400]
st64b x0,[x17]
L96b_e_out2:
add x16,sp,#128
ld64b x0,[x16]
ld64b x8,[x30]
add x0,x0,x8
sub x8,x0,x8,lsl #1
add x1,x1,x9
sub x9,x1,x9,lsl #1
add x2,x2,x10
sub x10,x2,x10,lsl #1
add x3,x3,x11
sub x11,x3,x11,lsl #1
add x4,x4,x12
sub x12,x4,x12,lsl #1
add x5,x5,x13
sub x13,x5,x13,lsl #1
add x6,x6,x14
sub x14,x6,x14,lsl #1
add x7,x7,x15
sub x15,x7,x15,lsl #1
tbnz x26,#1,L96b_e_skip_s2
st64b x8,[x21]
L96b_e_skip_s2:
tbnz x26,#3,L96b_e_raw_s5
sub x17,x21,x25
ld64b x8,[x17]
add x8,x8,x0
smulh x16,x8,x29
msub x8,x16,x28,x8
add x9,x9,x1
smulh x16,x9,x29
msub x9,x16,x28,x9
add x10,x10,x2
smulh x16,x10,x29
msub x10,x16,x28,x10
add x11,x11,x3
smulh x16,x11,x29
msub x11,x16,x28,x11
add x12,x12,x4
smulh x16,x12,x29
msub x12,x16,x28,x12
add x13,x13,x5
smulh x16,x13,x29
msub x13,x16,x28,x13
add x14,x14,x6
smulh x16,x14,x29
msub x14,x16,x28,x14
add x15,x15,x7
smulh x16,x15,x29
msub x15,x16,x28,x15
st64b x8,[x17]
b L96b_e_out3
L96b_e_raw_s5:
ldr x17,[sp,#392]
st64b x0,[x17]
L96b_e_out3:
tbz x26,#0,L96b_e_do_s03
tbnz x26,#2,L96b_e_adv
L96b_e_do_s03:
ld64b x0,[sp]
ldr x17,[sp,#384]
ld64b x8,[x17]
add x0,x0,x8
sub x8,x0,x8,lsl #1
add x1,x1,x9
sub x9,x1,x9,lsl #1
add x2,x2,x10
sub x10,x2,x10,lsl #1
add x3,x3,x11
sub x11,x3,x11,lsl #1
add x4,x4,x12
sub x12,x4,x12,lsl #1
add x5,x5,x13
sub x13,x5,x13,lsl #1
add x6,x6,x14
sub x14,x6,x14,lsl #1
add x7,x7,x15
sub x15,x7,x15,lsl #1
tbnz x26,#0,L96b_e_skip_s0
st64b x0,[x19]
L96b_e_skip_s0:
tbnz x26,#2,L96b_e_adv
sub x17,x19,x25
ld64b x0,[x17]
add x0,x0,x8
smulh x16,x0,x29
msub x0,x16,x28,x0
add x1,x1,x9
smulh x16,x1,x29
msub x1,x16,x28,x1
add x2,x2,x10
smulh x16,x2,x29
msub x2,x16,x28,x2
add x3,x3,x11
smulh x16,x3,x29
msub x3,x16,x28,x3
add x4,x4,x12
smulh x16,x4,x29
msub x4,x16,x28,x4
add x5,x5,x13
smulh x16,x5,x29
msub x5,x16,x28,x5
add x6,x6,x14
smulh x16,x6,x29
msub x6,x16,x28,x6
add x7,x7,x15
smulh x16,x7,x29
msub x7,x16,x28,x7
st64b x0,[x17]
L96b_e_adv:
ldp x20,x22,[sp,#384]
ldp x23,x27,[sp,#400]
add x19,x19,#64
add x20,x20,#64
add x21,x21,#64
add x22,x22,#64
add x23,x23,#64
add x24,x24,#64
ldr x16,[sp,#440]
subs x16,x16,#1
str x16,[sp,#440]
b.ne L96b_edge_loop
L96b_epilogue:
ldr x9,[sp,#352]
ldp x19,x20,[sp,#256]
ldp x21,x22,[sp,#272]
ldp x23,x24,[sp,#288]
ldp x25,x26,[sp,#304]
ldp x27,x28,[sp,#320]
ldp x29,x30,[sp,#336]
mov sp,x9
L96b_done:
ret
.p2align 4
.globl _ntt60_v107_idft6_nolsl_fold_nobar_x0_off3_u64_ls64_asm
_ntt60_v107_idft6_nolsl_fold_nobar_x0_off3_u64_ls64_asm:
cbz x1,L96n_o3_done
mov x9,sp
sub x10,x9,#512
and sp,x10,#-64
stp x19,x20,[sp,#256]
stp x21,x22,[sp,#272]
stp x23,x24,[sp,#288]
stp x25,x26,[sp,#304]
stp x27,x28,[sp,#320]
stp x29,x30,[sp,#336]
str x9,[sp,#352]
mov x19,x0
ldp x28,x29,[x3,#0]
ldp x25,x26,[x3,#16]
stp x25,x26,[sp,#368]
str x6,[sp,#456]
lsl x16,x2,#1
stp x2,x16,[sp,#384]
add x5,x5,#40
add x16,x2,x2,lsl #2
stp x16,x5,[sp,#400]
mov x30,x4
cbnz x6,LID6_nb_o3_disp
and x16,x1,#63
str x16,[sp,#360]
lsr x16,x1,#6
cbz x16,LID6_nb_o3_s4_t8_chk
add x16,x30,x16,lsl #14
str x16,[sp,#440]
LID6_nb_o3_s4_u64:
id6_s4_o3_u64_nb
ldr x16,[sp,#440]
cmp x30,x16
b.ne LID6_nb_o3_s4_u64
LID6_nb_o3_s4_t8_chk:
ldr x16,[sp,#360]
lsr x17,x16,#3
cbz x17,LID6_nb_o3_s4_t1_chk
and x16,x16,#7
str x16,[sp,#360]
add x17,x30,x17,lsl #11
str x17,[sp,#440]
LID6_nb_o3_s4_u8:
id6_s4_o3_u8_nb
ldr x16,[sp,#440]
cmp x30,x16
b.ne LID6_nb_o3_s4_u8
LID6_nb_o3_s4_t1_chk:
ldr x16,[sp,#360]
cbz x16,L96n_o3_epilogue
LID6_nb_o3_s4_t1:
id6_s4_o3_nb
ldr x16,[sp,#360]
subs x16,x16,#1
str x16,[sp,#360]
b.ne LID6_nb_o3_s4_t1
b L96n_o3_epilogue
LID6_nb_o3_disp:
cmp x6,#13
b.eq LID6_nb_o3_s1_en
cmp x6,#5
b.eq LID6_nb_o3_s2_en
cmp x6,#4
b.eq LID6_nb_o3_s3_en
cmp x6,#2
b.eq LID6_nb_o3_s5_en
b L96n_o3_epilogue
LID6_nb_o3_s1_en:
and x16,x1,#31
str x16,[sp,#360]
lsr x16,x1,#5
cbz x16,LID6_nb_o3_s1_t8_chk
add x16,x30,x16,lsl #13
str x16,[sp,#440]
LID6_nb_o3_s1_u32:
id6_s1_u32_nb
ldr x16,[sp,#440]
cmp x30,x16
b.ne LID6_nb_o3_s1_u32
LID6_nb_o3_s1_t8_chk:
ldr x16,[sp,#360]
lsr x17,x16,#3
cbz x17,LID6_nb_o3_s1_t1_chk
and x16,x16,#7
str x16,[sp,#360]
add x17,x30,x17,lsl #11
str x17,[sp,#440]
LID6_nb_o3_s1_u8:
id6_s1_u8_nb
ldr x16,[sp,#440]
cmp x30,x16
b.ne LID6_nb_o3_s1_u8
LID6_nb_o3_s1_t1_chk:
ldr x16,[sp,#360]
cbz x16,L96n_o3_epilogue
LID6_nb_o3_s1_t1:
id6_s1_nb
ldr x16,[sp,#360]
subs x16,x16,#1
str x16,[sp,#360]
b.ne LID6_nb_o3_s1_t1
b L96n_o3_epilogue
LID6_nb_o3_s2_en:
and x16,x1,#31
str x16,[sp,#360]
lsr x16,x1,#5
cbz x16,LID6_nb_o3_s2_t8_chk
add x16,x30,x16,lsl #13
str x16,[sp,#440]
LID6_nb_o3_s2_u32:
id6_s2_o3_u32_nb
ldr x16,[sp,#440]
cmp x30,x16
b.ne LID6_nb_o3_s2_u32
LID6_nb_o3_s2_t8_chk:
ldr x16,[sp,#360]
lsr x17,x16,#3
cbz x17,LID6_nb_o3_s2_t1_chk
and x16,x16,#7
str x16,[sp,#360]
add x17,x30,x17,lsl #11
str x17,[sp,#440]
LID6_nb_o3_s2_u8:
id6_s2_o3_u8_nb
ldr x16,[sp,#440]
cmp x30,x16
b.ne LID6_nb_o3_s2_u8
LID6_nb_o3_s2_t1_chk:
ldr x16,[sp,#360]
cbz x16,L96n_o3_epilogue
LID6_nb_o3_s2_t1:
id6_s2_o3_nb
ldr x16,[sp,#360]
subs x16,x16,#1
str x16,[sp,#360]
b.ne LID6_nb_o3_s2_t1
b L96n_o3_epilogue
LID6_nb_o3_s3_en:
and x16,x1,#31
str x16,[sp,#360]
lsr x16,x1,#5
cbz x16,LID6_nb_o3_s3_t8_chk
add x16,x30,x16,lsl #13
str x16,[sp,#440]
LID6_nb_o3_s3_u32:
id6_s3_o3_u32_nb
ldr x16,[sp,#440]
cmp x30,x16
b.ne LID6_nb_o3_s3_u32
LID6_nb_o3_s3_t8_chk:
ldr x16,[sp,#360]
lsr x17,x16,#3
cbz x17,LID6_nb_o3_s3_t1_chk
and x16,x16,#7
str x16,[sp,#360]
add x17,x30,x17,lsl #11
str x17,[sp,#440]
LID6_nb_o3_s3_u8:
id6_s3_o3_u8_nb
ldr x16,[sp,#440]
cmp x30,x16
b.ne LID6_nb_o3_s3_u8
LID6_nb_o3_s3_t1_chk:
ldr x16,[sp,#360]
cbz x16,L96n_o3_epilogue
LID6_nb_o3_s3_t1:
id6_s3_o3_nb
ldr x16,[sp,#360]
subs x16,x16,#1
str x16,[sp,#360]
b.ne LID6_nb_o3_s3_t1
b L96n_o3_epilogue
LID6_nb_o3_s5_en:
and x16,x1,#31
str x16,[sp,#360]
lsr x16,x1,#5
cbz x16,LID6_nb_o3_s5_t8_chk
add x16,x30,x16,lsl #13
str x16,[sp,#440]
LID6_nb_o3_s5_u32:
id6_s5_o3_u32_nb
ldr x16,[sp,#440]
cmp x30,x16
b.ne LID6_nb_o3_s5_u32
LID6_nb_o3_s5_t8_chk:
ldr x16,[sp,#360]
lsr x17,x16,#3
cbz x17,LID6_nb_o3_s5_t1_chk
and x16,x16,#7
str x16,[sp,#360]
add x17,x30,x17,lsl #11
str x17,[sp,#440]
LID6_nb_o3_s5_u8:
id6_s5_o3_u8_nb
ldr x16,[sp,#440]
cmp x30,x16
b.ne LID6_nb_o3_s5_u8
LID6_nb_o3_s5_t1_chk:
ldr x16,[sp,#360]
cbz x16,L96n_o3_epilogue
LID6_nb_o3_s5_t1:
id6_s5_o3_nb
ldr x16,[sp,#360]
subs x16,x16,#1
str x16,[sp,#360]
b.ne LID6_nb_o3_s5_t1
b L96n_o3_epilogue
L96n_o3_epilogue:
ldr x9,[sp,#352]
ldp x19,x20,[sp,#256]
ldp x21,x22,[sp,#272]
ldp x23,x24,[sp,#288]
ldp x25,x26,[sp,#304]
ldp x27,x28,[sp,#320]
ldp x29,x30,[sp,#336]
mov sp,x9
L96n_o3_done:
ret
.p2align 4
.globl _ntt60_v107_idft6_nolsl_fold_bar2_off3_u64_ls64_asm
_ntt60_v107_idft6_nolsl_fold_bar2_off3_u64_ls64_asm:
cbz x1,L96b_o3_done
mov x9,sp
sub x10,x9,#512
and sp,x10,#-64
stp x19,x20,[sp,#256]
stp x21,x22,[sp,#272]
stp x23,x24,[sp,#288]
stp x25,x26,[sp,#304]
stp x27,x28,[sp,#320]
stp x29,x30,[sp,#336]
str x9,[sp,#352]
mov x19,x0
ldp x28,x29,[x3,#0]
ldp x25,x26,[x3,#16]
stp x25,x26,[sp,#368]
neg x17,x29
str x17,[sp,#448]
str x6,[sp,#456]
lsl x16,x2,#1
stp x2,x16,[sp,#384]
add x5,x5,#40
add x16,x2,x2,lsl #2
stp x16,x5,[sp,#400]
mov x30,x4
cbnz x6,LID6_b2_o3_disp
and x16,x1,#63
str x16,[sp,#360]
lsr x16,x1,#6
cbz x16,LID6_b2_o3_s4_t8_chk
add x16,x30,x16,lsl #14
str x16,[sp,#440]
LID6_b2_o3_s4_u64:
id6_s4_o3_u64_b2
ldr x16,[sp,#440]
cmp x30,x16
b.ne LID6_b2_o3_s4_u64
LID6_b2_o3_s4_t8_chk:
ldr x16,[sp,#360]
lsr x17,x16,#3
cbz x17,LID6_b2_o3_s4_t1_chk
and x16,x16,#7
str x16,[sp,#360]
add x17,x30,x17,lsl #11
str x17,[sp,#440]
LID6_b2_o3_s4_u8:
id6_s4_o3_u8_b2
ldr x16,[sp,#440]
cmp x30,x16
b.ne LID6_b2_o3_s4_u8
LID6_b2_o3_s4_t1_chk:
ldr x16,[sp,#360]
cbz x16,L96b_o3_epilogue
LID6_b2_o3_s4_t1:
id6_s4_o3_b2
ldr x16,[sp,#360]
subs x16,x16,#1
str x16,[sp,#360]
b.ne LID6_b2_o3_s4_t1
b L96b_o3_epilogue
LID6_b2_o3_disp:
cmp x6,#13
b.eq LID6_b2_o3_s1_en
cmp x6,#5
b.eq LID6_b2_o3_s2_en
cmp x6,#4
b.eq LID6_b2_o3_s3_en
cmp x6,#2
b.eq LID6_b2_o3_s5_en
b L96b_o3_epilogue
LID6_b2_o3_s1_en:
and x16,x1,#31
str x16,[sp,#360]
lsr x16,x1,#5
cbz x16,LID6_b2_o3_s1_t8_chk
add x16,x30,x16,lsl #13
str x16,[sp,#440]
LID6_b2_o3_s1_u32:
id6_s1_u32_b2
ldr x16,[sp,#440]
cmp x30,x16
b.ne LID6_b2_o3_s1_u32
LID6_b2_o3_s1_t8_chk:
ldr x16,[sp,#360]
lsr x17,x16,#3
cbz x17,LID6_b2_o3_s1_t1_chk
and x16,x16,#7
str x16,[sp,#360]
add x17,x30,x17,lsl #11
str x17,[sp,#440]
LID6_b2_o3_s1_u8:
id6_s1_u8_b2
ldr x16,[sp,#440]
cmp x30,x16
b.ne LID6_b2_o3_s1_u8
LID6_b2_o3_s1_t1_chk:
ldr x16,[sp,#360]
cbz x16,L96b_o3_epilogue
LID6_b2_o3_s1_t1:
id6_s1_b2
ldr x16,[sp,#360]
subs x16,x16,#1
str x16,[sp,#360]
b.ne LID6_b2_o3_s1_t1
b L96b_o3_epilogue
LID6_b2_o3_s2_en:
and x16,x1,#31
str x16,[sp,#360]
lsr x16,x1,#5
cbz x16,LID6_b2_o3_s2_t8_chk
add x16,x30,x16,lsl #13
str x16,[sp,#440]
LID6_b2_o3_s2_u32:
id6_s2_o3_u32_b2
ldr x16,[sp,#440]
cmp x30,x16
b.ne LID6_b2_o3_s2_u32
LID6_b2_o3_s2_t8_chk:
ldr x16,[sp,#360]
lsr x17,x16,#3
cbz x17,LID6_b2_o3_s2_t1_chk
and x16,x16,#7
str x16,[sp,#360]
add x17,x30,x17,lsl #11
str x17,[sp,#440]
LID6_b2_o3_s2_u8:
id6_s2_o3_u8_b2
ldr x16,[sp,#440]
cmp x30,x16
b.ne LID6_b2_o3_s2_u8
LID6_b2_o3_s2_t1_chk:
ldr x16,[sp,#360]
cbz x16,L96b_o3_epilogue
LID6_b2_o3_s2_t1:
id6_s2_o3_b2
ldr x16,[sp,#360]
subs x16,x16,#1
str x16,[sp,#360]
b.ne LID6_b2_o3_s2_t1
b L96b_o3_epilogue
LID6_b2_o3_s3_en:
and x16,x1,#31
str x16,[sp,#360]
lsr x16,x1,#5
cbz x16,LID6_b2_o3_s3_t8_chk
add x16,x30,x16,lsl #13
str x16,[sp,#440]
LID6_b2_o3_s3_u32:
id6_s3_o3_u32_b2
ldr x16,[sp,#440]
cmp x30,x16
b.ne LID6_b2_o3_s3_u32
LID6_b2_o3_s3_t8_chk:
ldr x16,[sp,#360]
lsr x17,x16,#3
cbz x17,LID6_b2_o3_s3_t1_chk
and x16,x16,#7
str x16,[sp,#360]
add x17,x30,x17,lsl #11
str x17,[sp,#440]
LID6_b2_o3_s3_u8:
id6_s3_o3_u8_b2
ldr x16,[sp,#440]
cmp x30,x16
b.ne LID6_b2_o3_s3_u8
LID6_b2_o3_s3_t1_chk:
ldr x16,[sp,#360]
cbz x16,L96b_o3_epilogue
LID6_b2_o3_s3_t1:
id6_s3_o3_b2
ldr x16,[sp,#360]
subs x16,x16,#1
str x16,[sp,#360]
b.ne LID6_b2_o3_s3_t1
b L96b_o3_epilogue
LID6_b2_o3_s5_en:
and x16,x1,#31
str x16,[sp,#360]
lsr x16,x1,#5
cbz x16,LID6_b2_o3_s5_t8_chk
add x16,x30,x16,lsl #13
str x16,[sp,#440]
LID6_b2_o3_s5_u32:
id6_s5_o3_u32_b2
ldr x16,[sp,#440]
cmp x30,x16
b.ne LID6_b2_o3_s5_u32
LID6_b2_o3_s5_t8_chk:
ldr x16,[sp,#360]
lsr x17,x16,#3
cbz x17,LID6_b2_o3_s5_t1_chk
and x16,x16,#7
str x16,[sp,#360]
add x17,x30,x17,lsl #11
str x17,[sp,#440]
LID6_b2_o3_s5_u8:
id6_s5_o3_u8_b2
ldr x16,[sp,#440]
cmp x30,x16
b.ne LID6_b2_o3_s5_u8
LID6_b2_o3_s5_t1_chk:
ldr x16,[sp,#360]
cbz x16,L96b_o3_epilogue
LID6_b2_o3_s5_t1:
id6_s5_o3_b2
ldr x16,[sp,#360]
subs x16,x16,#1
str x16,[sp,#360]
b.ne LID6_b2_o3_s5_t1
b L96b_o3_epilogue
L96b_o3_epilogue:
ldr x9,[sp,#352]
ldp x19,x20,[sp,#256]
ldp x21,x22,[sp,#272]
ldp x23,x24,[sp,#288]
ldp x25,x26,[sp,#304]
ldp x27,x28,[sp,#320]
ldp x29,x30,[sp,#336]
mov sp,x9
L96b_o3_done:
ret
