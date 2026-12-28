// Track W52 inv12_v108_ls64.s: u64 inv12_r4fuse (+, -, Seam B s8 & ns8 at 0 extra Ir!).
// Author: odinfree | Pure 7-bit ASCII | Zero SIMD/NEON/FP/platform-reg/GOT | Zero hardcoded paths.
.text
.macro i12_sub8q
sub x0,x0,x28,lsl #3
sub x1,x1,x28,lsl #3
sub x2,x2,x28,lsl #3
sub x3,x3,x28,lsl #3
sub x4,x4,x28,lsl #3
sub x5,x5,x28,lsl #3
sub x6,x6,x28,lsl #3
sub x7,x7,x28,lsl #3
.endm
.macro i12_bf8 rw, rsh
smulh x16,x8,\rsh
madd x8,x8,\rw,x0
msub x8,x16,x28,x8
sub x0,x8,x0,lsl #1
smulh x16,x9,\rsh
madd x9,x9,\rw,x1
msub x9,x16,x28,x9
sub x1,x9,x1,lsl #1
smulh x16,x10,\rsh
madd x10,x10,\rw,x2
msub x10,x16,x28,x10
sub x2,x10,x2,lsl #1
smulh x16,x11,\rsh
madd x11,x11,\rw,x3
msub x11,x16,x28,x11
sub x3,x11,x3,lsl #1
smulh x16,x12,\rsh
madd x12,x12,\rw,x4
msub x12,x16,x28,x12
sub x4,x12,x4,lsl #1
smulh x16,x13,\rsh
madd x13,x13,\rw,x5
msub x13,x16,x28,x13
sub x5,x13,x5,lsl #1
smulh x16,x14,\rsh
madd x14,x14,\rw,x6
msub x14,x16,x28,x14
sub x6,x14,x6,lsl #1
smulh x16,x15,\rsh
madd x15,x15,\rw,x7
msub x15,x16,x28,x15
sub x7,x15,x7,lsl #1
.endm
.macro i12_bar8
smulh x16,x0,x24
msub x0,x16,x28,x0
smulh x16,x1,x24
msub x1,x16,x28,x1
smulh x16,x2,x24
msub x2,x16,x28,x2
smulh x16,x3,x24
msub x3,x16,x28,x3
smulh x16,x4,x24
msub x4,x16,x28,x4
smulh x16,x5,x24
msub x5,x16,x28,x5
smulh x16,x6,x24
msub x6,x16,x28,x6
smulh x16,x7,x24
msub x7,x16,x28,x7
.endm
.macro i12_add8q
add x0,x0,x28,lsl #3
add x1,x1,x28,lsl #3
add x2,x2,x28,lsl #3
add x3,x3,x28,lsl #3
add x4,x4,x28,lsl #3
add x5,x5,x28,lsl #3
add x6,x6,x28,lsl #3
add x7,x7,x28,lsl #3
.endm
.macro i12_sm8_hi rw, rsh
smulh x16,x8,\rsh
mul x8,x8,\rw
msub x8,x16,x28,x8
smulh x16,x9,\rsh
mul x9,x9,\rw
msub x9,x16,x28,x9
smulh x16,x10,\rsh
mul x10,x10,\rw
msub x10,x16,x28,x10
smulh x16,x11,\rsh
mul x11,x11,\rw
msub x11,x16,x28,x11
smulh x16,x12,\rsh
mul x12,x12,\rw
msub x12,x16,x28,x12
smulh x16,x13,\rsh
mul x13,x13,\rw
msub x13,x16,x28,x13
smulh x16,x14,\rsh
mul x14,x14,\rw
msub x14,x16,x28,x14
smulh x16,x15,\rsh
mul x15,x15,\rw
msub x15,x16,x28,x15
.endm
.macro i12_pbf_ab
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
.macro i12_neg0
neg x0,x0
neg x1,x1
neg x2,x2
neg x3,x3
neg x4,x4
neg x5,x5
neg x6,x6
neg x7,x7
.endm
.macro i12_add_hi0
add x8,x8,x0
add x9,x9,x1
add x10,x10,x2
add x11,x11,x3
add x12,x12,x4
add x13,x13,x5
add x14,x14,x6
add x15,x15,x7
.endm
.macro i12_sub_hi0
sub x8,x0,x8
sub x9,x1,x9
sub x10,x2,x10
sub x11,x3,x11
sub x12,x4,x12
sub x13,x5,x13
sub x14,x6,x14
sub x15,x7,x15
.endm
.macro i12_mt_pos
sub x0,x0,x8,lsl #1
sub x1,x1,x9,lsl #1
sub x2,x2,x10,lsl #1
sub x3,x3,x11,lsl #1
sub x4,x4,x12,lsl #1
sub x5,x5,x13,lsl #1
sub x6,x6,x14,lsl #1
sub x7,x7,x15,lsl #1
.endm
.macro i12_mt_neg
add x0,x0,x8,lsl #1
add x1,x1,x9,lsl #1
add x2,x2,x10,lsl #1
add x3,x3,x11,lsl #1
add x4,x4,x12,lsl #1
add x5,x5,x13,lsl #1
add x6,x6,x14,lsl #1
add x7,x7,x15,lsl #1
.endm
.macro i12_add8q_s8
add x0,x0,x28,lsl #3
add x1,x1,x28,lsl #3
add x2,x2,x28,lsl #3
add x3,x3,x28,lsl #3
sub x4,x4,x28,lsl #3
sub x5,x5,x28,lsl #3
sub x6,x6,x28,lsl #3
sub x7,x7,x28,lsl #3
.endm
.macro i12_add8q_ns8
sub x0,x0,x28,lsl #3
sub x1,x1,x28,lsl #3
sub x2,x2,x28,lsl #3
sub x3,x3,x28,lsl #3
add x4,x4,x28,lsl #3
add x5,x5,x28,lsl #3
add x6,x6,x28,lsl #3
add x7,x7,x28,lsl #3
.endm
.macro i12_neg0_lo4
neg x0,x0
neg x1,x1
neg x2,x2
neg x3,x3
.endm
.macro i12_neg0_hi4
neg x4,x4
neg x5,x5
neg x6,x6
neg x7,x7
.endm
.macro i12_pbf_lo_sub_hi_add
sub x8,x8,x0
add x0,x8,x0,lsl #1
sub x9,x9,x1
add x1,x9,x1,lsl #1
sub x10,x10,x2
add x2,x10,x2,lsl #1
sub x11,x11,x3
add x3,x11,x3,lsl #1
add x4,x4,x12
sub x12,x4,x12,lsl #1
add x5,x5,x13
sub x13,x5,x13,lsl #1
add x6,x6,x14
sub x14,x6,x14,lsl #1
add x7,x7,x15
sub x15,x7,x15,lsl #1
.endm
.macro i12_pbf_lo_add_hi_sub
add x0,x0,x8
sub x8,x0,x8,lsl #1
add x1,x1,x9
sub x9,x1,x9,lsl #1
add x2,x2,x10
sub x10,x2,x10,lsl #1
add x3,x3,x11
sub x11,x3,x11,lsl #1
sub x12,x12,x4
add x4,x12,x4,lsl #1
sub x13,x13,x5
add x5,x13,x5,lsl #1
sub x14,x14,x6
add x6,x14,x6,lsl #1
sub x15,x15,x7
add x7,x15,x7,lsl #1
.endm
.macro i12_hi0_lo_sub_hi_add
sub x8,x0,x8
sub x9,x1,x9
sub x10,x2,x10
sub x11,x3,x11
add x12,x12,x4
add x13,x13,x5
add x14,x14,x6
add x15,x15,x7
.endm
.macro i12_hi0_lo_add_hi_sub
add x8,x8,x0
add x9,x9,x1
add x10,x10,x2
add x11,x11,x3
sub x12,x4,x12
sub x13,x5,x13
sub x14,x6,x14
sub x15,x7,x15
.endm
.macro i12_mt_lo_add_hi_sub
add x0,x0,x8,lsl #1
add x1,x1,x9,lsl #1
add x2,x2,x10,lsl #1
add x3,x3,x11,lsl #1
sub x4,x4,x12,lsl #1
sub x5,x5,x13,lsl #1
sub x6,x6,x14,lsl #1
sub x7,x7,x15,lsl #1
.endm
.macro i12_mt_lo_sub_hi_add
sub x0,x0,x8,lsl #1
sub x1,x1,x9,lsl #1
sub x2,x2,x10,lsl #1
sub x3,x3,x11,lsl #1
add x4,x4,x12,lsl #1
add x5,x5,x13,lsl #1
add x6,x6,x14,lsl #1
add x7,x7,x15,lsl #1
.endm
.macro i12_one96
ld64b x0,[x20]
i12_bar8
add x16,x20,#384
ld64b x8,[x16]
i12_bf8 x21, x22
st64b x0,[sp]
st64b x8,[x27]
add x16,x20,#192
ld64b x0,[x16]
add x16,x20,#576
ld64b x8,[x16]
i12_bf8 x21, x22
add x19,sp,#512
st64b x0,[x19]
ld64b x0,[x27]
i12_bf8 x25, x26
add x16,sp,#320
st64b x8,[x16]
add x16,sp,#704
st64b x0,[x16]
ld64b x0,[sp]
ld64b x8,[x19]
i12_bf8 x17, x23
st64b x0,[x19]
add x16,sp,#896
st64b x8,[x16]
add x16,x20,#256
ld64b x0,[x16]
i12_bar8
i12_add8q
add x16,x20,#640
ld64b x8,[x16]
i12_bf8 x21, x22
st64b x0,[sp]
st64b x8,[x27]
add x16,x20,#448
ld64b x0,[x16]
add x16,x20,#64
ld64b x8,[x16]
i12_bf8 x21, x22
add x19,sp,#576
st64b x0,[x19]
ld64b x0,[x27]
i12_bf8 x25, x26
add x16,sp,#384
st64b x8,[x16]
add x16,sp,#768
st64b x0,[x16]
ld64b x0,[sp]
ld64b x8,[x19]
i12_bf8 x17, x23
st64b x0,[x19]
add x16,sp,#960
st64b x8,[x16]
add x16,x20,#512
ld64b x0,[x16]
i12_bar8
i12_add8q
add x16,x20,#128
ld64b x8,[x16]
i12_bf8 x21, x22
st64b x0,[sp]
st64b x8,[x27]
add x16,x20,#704
ld64b x0,[x16]
add x16,x20,#320
ld64b x8,[x16]
i12_bf8 x21, x22
add x19,sp,#640
st64b x0,[x19]
ld64b x0,[x27]
i12_bf8 x25, x26
add x16,sp,#448
st64b x8,[x16]
add x16,sp,#832
st64b x0,[x16]
ld64b x0,[sp]
ld64b x8,[x19]
i12_bf8 x17, x23
st64b x0,[x19]
ldp x25,x26,[sp,#176]
add x16,sp,#960
ld64b x0,[x16]
sub x8,x8,x0
add x0,x8,x0,lsl #1
sub x9,x9,x1
add x1,x9,x1,lsl #1
sub x10,x10,x2
add x2,x10,x2,lsl #1
sub x11,x11,x3
add x3,x11,x3,lsl #1
sub x12,x12,x4
add x4,x12,x4,lsl #1
sub x13,x13,x5
add x5,x13,x5,lsl #1
sub x14,x14,x6
add x6,x14,x6,lsl #1
sub x15,x15,x7
add x7,x15,x7,lsl #1
i12_sm8_hi x25, x26
st64b x8,[sp]
i12_neg0
add x19,sp,#896
ld64b x8,[x19]
i12_sub_hi0
add x16,x30,#1920
st64b x8,[x16]
ld64b x8,[x19]
i12_mt_neg
ld64b x8,[sp]
i12_pbf_ab
st64b x0,[x29]
add x16,x29,#2560
st64b x8,[x16]
add x16,sp,#832
ld64b x0,[x16]
add x16,sp,#768
ld64b x8,[x16]
i12_pbf_ab
i12_sm8_hi x25, x26
st64b x8,[sp]
i12_neg0
add x19,sp,#704
ld64b x8,[x19]
i12_sub_hi0
add x16,x30,#3840
st64b x8,[x16]
ld64b x8,[x19]
i12_mt_neg
ld64b x8,[sp]
i12_pbf_ab
add x16,x29,#1920
st64b x0,[x16]
add x16,x30,#1280
st64b x8,[x16]
add x16,sp,#576
ld64b x0,[x16]
add x16,sp,#640
ld64b x8,[x16]
i12_pbf_ab
i12_sm8_hi x25, x26
st64b x8,[sp]
add x19,sp,#512
ld64b x8,[x19]
i12_add_hi0
add x16,x29,#1280
st64b x8,[x16]
ld64b x8,[x19]
i12_mt_pos
ld64b x8,[sp]
i12_pbf_ab
add x16,x30,#640
st64b x0,[x16]
add x16,x30,#3200
st64b x8,[x16]
add x16,sp,#384
ld64b x0,[x16]
add x16,sp,#448
ld64b x8,[x16]
i12_pbf_ab
i12_sm8_hi x25, x26
st64b x8,[sp]
add x19,sp,#320
ld64b x8,[x19]
i12_add_hi0
st64b x8,[x30]
ld64b x8,[x19]
i12_mt_pos
ld64b x8,[sp]
i12_pbf_ab
add x16,x30,#2560
st64b x0,[x16]
add x16,x29,#640
st64b x8,[x16]
ldp x25,x26,[sp,#192]
add x20,x20,#768
mov x16,#7680
add x30,x30,x16
add x29,x29,x16
.endm
.macro i12_one96_neg
ld64b x0,[x20]
i12_bar8
add x16,x20,#384
ld64b x8,[x16]
i12_bf8 x21, x22
st64b x0,[sp]
st64b x8,[x27]
add x16,x20,#192
ld64b x0,[x16]
add x16,x20,#576
ld64b x8,[x16]
i12_bf8 x21, x22
add x19,sp,#512
st64b x0,[x19]
ld64b x0,[x27]
i12_bf8 x25, x26
add x16,sp,#320
st64b x8,[x16]
add x16,sp,#704
st64b x0,[x16]
ld64b x0,[sp]
ld64b x8,[x19]
i12_bf8 x17, x23
st64b x0,[x19]
add x16,sp,#896
st64b x8,[x16]
add x16,x20,#256
ld64b x0,[x16]
i12_bar8
i12_sub8q
add x16,x20,#640
ld64b x8,[x16]
i12_bf8 x21, x22
st64b x0,[sp]
st64b x8,[x27]
add x16,x20,#448
ld64b x0,[x16]
add x16,x20,#64
ld64b x8,[x16]
i12_bf8 x21, x22
add x19,sp,#576
st64b x0,[x19]
ld64b x0,[x27]
i12_bf8 x25, x26
add x16,sp,#384
st64b x8,[x16]
add x16,sp,#768
st64b x0,[x16]
ld64b x0,[sp]
ld64b x8,[x19]
i12_bf8 x17, x23
st64b x0,[x19]
add x16,sp,#960
st64b x8,[x16]
add x16,x20,#512
ld64b x0,[x16]
i12_bar8
i12_sub8q
add x16,x20,#128
ld64b x8,[x16]
i12_bf8 x21, x22
st64b x0,[sp]
st64b x8,[x27]
add x16,x20,#704
ld64b x0,[x16]
add x16,x20,#320
ld64b x8,[x16]
i12_bf8 x21, x22
add x19,sp,#640
st64b x0,[x19]
ld64b x0,[x27]
i12_bf8 x25, x26
add x16,sp,#448
st64b x8,[x16]
add x16,sp,#832
st64b x0,[x16]
ld64b x0,[sp]
ld64b x8,[x19]
i12_bf8 x17, x23
st64b x0,[x19]
ldp x25,x26,[sp,#176]
add x16,sp,#960
ld64b x0,[x16]
i12_pbf_ab
i12_sm8_hi x25, x26
st64b x8,[sp]
add x19,sp,#896
ld64b x8,[x19]
i12_add_hi0
add x16,x30,#1920
st64b x8,[x16]
ld64b x8,[x19]
i12_mt_pos
ld64b x8,[sp]
i12_pbf_ab
st64b x0,[x29]
add x16,x29,#2560
st64b x8,[x16]
add x16,sp,#768
ld64b x0,[x16]
add x16,sp,#832
ld64b x8,[x16]
i12_pbf_ab
i12_sm8_hi x25, x26
st64b x8,[sp]
add x19,sp,#704
ld64b x8,[x19]
i12_add_hi0
add x16,x30,#3840
st64b x8,[x16]
ld64b x8,[x19]
i12_mt_pos
ld64b x8,[sp]
i12_pbf_ab
add x16,x29,#1920
st64b x0,[x16]
add x16,x30,#1280
st64b x8,[x16]
add x16,sp,#640
ld64b x0,[x16]
add x16,sp,#576
ld64b x8,[x16]
i12_pbf_ab
i12_sm8_hi x25, x26
st64b x8,[sp]
i12_neg0
add x19,sp,#512
ld64b x8,[x19]
i12_sub_hi0
add x16,x29,#1280
st64b x8,[x16]
ld64b x8,[x19]
i12_mt_neg
ld64b x8,[sp]
i12_pbf_ab
add x16,x30,#640
st64b x0,[x16]
add x16,x30,#3200
st64b x8,[x16]
add x16,sp,#448
ld64b x0,[x16]
add x16,sp,#384
ld64b x8,[x16]
i12_pbf_ab
i12_sm8_hi x25, x26
st64b x8,[sp]
i12_neg0
add x19,sp,#320
ld64b x8,[x19]
i12_sub_hi0
st64b x8,[x30]
ld64b x8,[x19]
i12_mt_neg
ld64b x8,[sp]
i12_pbf_ab
add x16,x30,#2560
st64b x0,[x16]
add x16,x29,#640
st64b x8,[x16]
ldp x25,x26,[sp,#192]
add x20,x20,#768
mov x16,#7680
add x30,x30,x16
add x29,x29,x16
.endm
.macro i12_one96_s8
ld64b x0,[x20]
i12_bar8
add x16,x20,#384
ld64b x8,[x16]
i12_bf8 x21, x22
st64b x0,[sp]
st64b x8,[x27]
add x16,x20,#192
ld64b x0,[x16]
add x16,x20,#576
ld64b x8,[x16]
i12_bf8 x21, x22
add x19,sp,#512
st64b x0,[x19]
ld64b x0,[x27]
i12_bf8 x25, x26
add x16,sp,#320
st64b x8,[x16]
add x16,sp,#704
st64b x0,[x16]
ld64b x0,[sp]
ld64b x8,[x19]
i12_bf8 x17, x23
st64b x0,[x19]
add x16,sp,#896
st64b x8,[x16]
add x16,x20,#256
ld64b x0,[x16]
i12_bar8
i12_add8q_s8
add x16,x20,#640
ld64b x8,[x16]
i12_bf8 x21, x22
st64b x0,[sp]
st64b x8,[x27]
add x16,x20,#448
ld64b x0,[x16]
add x16,x20,#64
ld64b x8,[x16]
i12_bf8 x21, x22
add x19,sp,#576
st64b x0,[x19]
ld64b x0,[x27]
i12_bf8 x25, x26
add x16,sp,#384
st64b x8,[x16]
add x16,sp,#768
st64b x0,[x16]
ld64b x0,[sp]
ld64b x8,[x19]
i12_bf8 x17, x23
st64b x0,[x19]
add x16,sp,#960
st64b x8,[x16]
add x16,x20,#512
ld64b x0,[x16]
i12_bar8
i12_add8q_s8
add x16,x20,#128
ld64b x8,[x16]
i12_bf8 x21, x22
st64b x0,[sp]
st64b x8,[x27]
add x16,x20,#704
ld64b x0,[x16]
add x16,x20,#320
ld64b x8,[x16]
i12_bf8 x21, x22
add x19,sp,#640
st64b x0,[x19]
ld64b x0,[x27]
i12_bf8 x25, x26
add x16,sp,#448
st64b x8,[x16]
add x16,sp,#832
st64b x0,[x16]
ld64b x0,[sp]
ld64b x8,[x19]
i12_bf8 x17, x23
st64b x0,[x19]
ldp x25,x26,[sp,#176]
add x16,sp,#960
ld64b x0,[x16]
i12_pbf_lo_sub_hi_add
i12_sm8_hi x25, x26
st64b x8,[sp]
i12_neg0_lo4
add x19,sp,#896
ld64b x8,[x19]
i12_hi0_lo_sub_hi_add
add x16,x30,#1920
st64b x8,[x16]
ld64b x8,[x19]
i12_mt_lo_add_hi_sub
ld64b x8,[sp]
i12_pbf_ab
st64b x0,[x29]
add x16,x29,#2560
st64b x8,[x16]
add x16,sp,#832
ld64b x0,[x16]
add x16,sp,#768
ld64b x8,[x16]
i12_pbf_lo_add_hi_sub
i12_sm8_hi x25, x26
st64b x8,[sp]
i12_neg0_lo4
add x19,sp,#704
ld64b x8,[x19]
i12_hi0_lo_sub_hi_add
add x16,x30,#3840
st64b x8,[x16]
ld64b x8,[x19]
i12_mt_lo_add_hi_sub
ld64b x8,[sp]
i12_pbf_ab
add x16,x29,#1920
st64b x0,[x16]
add x16,x30,#1280
st64b x8,[x16]
add x16,sp,#576
ld64b x0,[x16]
add x16,sp,#640
ld64b x8,[x16]
i12_pbf_lo_add_hi_sub
i12_sm8_hi x25, x26
st64b x8,[sp]
i12_neg0_hi4
add x19,sp,#512
ld64b x8,[x19]
i12_hi0_lo_add_hi_sub
add x16,x29,#1280
st64b x8,[x16]
ld64b x8,[x19]
i12_mt_lo_sub_hi_add
ld64b x8,[sp]
i12_pbf_ab
add x16,x30,#640
st64b x0,[x16]
add x16,x30,#3200
st64b x8,[x16]
add x16,sp,#384
ld64b x0,[x16]
add x16,sp,#448
ld64b x8,[x16]
i12_pbf_lo_add_hi_sub
i12_sm8_hi x25, x26
st64b x8,[sp]
i12_neg0_hi4
add x19,sp,#320
ld64b x8,[x19]
i12_hi0_lo_add_hi_sub
st64b x8,[x30]
ld64b x8,[x19]
i12_mt_lo_sub_hi_add
ld64b x8,[sp]
i12_pbf_ab
add x16,x30,#2560
st64b x0,[x16]
add x16,x29,#640
st64b x8,[x16]
ldp x25,x26,[sp,#192]
add x20,x20,#768
mov x16,#7680
add x30,x30,x16
add x29,x29,x16
.endm
.macro i12_one96_ns8
ld64b x0,[x20]
i12_bar8
add x16,x20,#384
ld64b x8,[x16]
i12_bf8 x21, x22
st64b x0,[sp]
st64b x8,[x27]
add x16,x20,#192
ld64b x0,[x16]
add x16,x20,#576
ld64b x8,[x16]
i12_bf8 x21, x22
add x19,sp,#512
st64b x0,[x19]
ld64b x0,[x27]
i12_bf8 x25, x26
add x16,sp,#320
st64b x8,[x16]
add x16,sp,#704
st64b x0,[x16]
ld64b x0,[sp]
ld64b x8,[x19]
i12_bf8 x17, x23
st64b x0,[x19]
add x16,sp,#896
st64b x8,[x16]
add x16,x20,#256
ld64b x0,[x16]
i12_bar8
i12_add8q_ns8
add x16,x20,#640
ld64b x8,[x16]
i12_bf8 x21, x22
st64b x0,[sp]
st64b x8,[x27]
add x16,x20,#448
ld64b x0,[x16]
add x16,x20,#64
ld64b x8,[x16]
i12_bf8 x21, x22
add x19,sp,#576
st64b x0,[x19]
ld64b x0,[x27]
i12_bf8 x25, x26
add x16,sp,#384
st64b x8,[x16]
add x16,sp,#768
st64b x0,[x16]
ld64b x0,[sp]
ld64b x8,[x19]
i12_bf8 x17, x23
st64b x0,[x19]
add x16,sp,#960
st64b x8,[x16]
add x16,x20,#512
ld64b x0,[x16]
i12_bar8
i12_add8q_ns8
add x16,x20,#128
ld64b x8,[x16]
i12_bf8 x21, x22
st64b x0,[sp]
st64b x8,[x27]
add x16,x20,#704
ld64b x0,[x16]
add x16,x20,#320
ld64b x8,[x16]
i12_bf8 x21, x22
add x19,sp,#640
st64b x0,[x19]
ld64b x0,[x27]
i12_bf8 x25, x26
add x16,sp,#448
st64b x8,[x16]
add x16,sp,#832
st64b x0,[x16]
ld64b x0,[sp]
ld64b x8,[x19]
i12_bf8 x17, x23
st64b x0,[x19]
ldp x25,x26,[sp,#176]
add x16,sp,#960
ld64b x0,[x16]
i12_pbf_lo_add_hi_sub
i12_sm8_hi x25, x26
st64b x8,[sp]
i12_neg0_hi4
add x19,sp,#896
ld64b x8,[x19]
i12_hi0_lo_add_hi_sub
add x16,x30,#1920
st64b x8,[x16]
ld64b x8,[x19]
i12_mt_lo_sub_hi_add
ld64b x8,[sp]
i12_pbf_ab
st64b x0,[x29]
add x16,x29,#2560
st64b x8,[x16]
add x16,sp,#832
ld64b x0,[x16]
add x16,sp,#768
ld64b x8,[x16]
i12_pbf_lo_sub_hi_add
i12_sm8_hi x25, x26
st64b x8,[sp]
i12_neg0_hi4
add x19,sp,#704
ld64b x8,[x19]
i12_hi0_lo_add_hi_sub
add x16,x30,#3840
st64b x8,[x16]
ld64b x8,[x19]
i12_mt_lo_sub_hi_add
ld64b x8,[sp]
i12_pbf_ab
add x16,x29,#1920
st64b x0,[x16]
add x16,x30,#1280
st64b x8,[x16]
add x16,sp,#576
ld64b x0,[x16]
add x16,sp,#640
ld64b x8,[x16]
i12_pbf_lo_sub_hi_add
i12_sm8_hi x25, x26
st64b x8,[sp]
i12_neg0_lo4
add x19,sp,#512
ld64b x8,[x19]
i12_hi0_lo_sub_hi_add
add x16,x29,#1280
st64b x8,[x16]
ld64b x8,[x19]
i12_mt_lo_add_hi_sub
ld64b x8,[sp]
i12_pbf_ab
add x16,x30,#640
st64b x0,[x16]
add x16,x30,#3200
st64b x8,[x16]
add x16,sp,#384
ld64b x0,[x16]
add x16,sp,#448
ld64b x8,[x16]
i12_pbf_lo_sub_hi_add
i12_sm8_hi x25, x26
st64b x8,[sp]
i12_neg0_lo4
add x19,sp,#320
ld64b x8,[x19]
i12_hi0_lo_sub_hi_add
st64b x8,[x30]
ld64b x8,[x19]
i12_mt_lo_add_hi_sub
ld64b x8,[sp]
i12_pbf_ab
add x16,x30,#2560
st64b x0,[x16]
add x16,x29,#640
st64b x8,[x16]
ldp x25,x26,[sp,#192]
add x20,x20,#768
mov x16,#7680
add x30,x30,x16
add x29,x29,x16
.endm
.macro i12_u4
i12_one96
i12_one96
i12_one96
i12_one96
.endm
.macro i12_u16
i12_u4
i12_u4
i12_u4
i12_u4
.endm
.macro i12_u64
i12_u16
i12_u16
i12_u16
i12_u16
.endm
.macro i12_u128
i12_u64
i12_u64
.endm
.macro i12_u4_neg
i12_one96_neg
i12_one96_neg
i12_one96_neg
i12_one96_neg
.endm
.macro i12_u16_neg
i12_u4_neg
i12_u4_neg
i12_u4_neg
i12_u4_neg
.endm
.macro i12_u64_neg
i12_u16_neg
i12_u16_neg
i12_u16_neg
i12_u16_neg
.endm
.macro i12_u128_neg
i12_u64_neg
i12_u64_neg
.endm
.macro i12_u4_s8
i12_one96_s8
i12_one96_s8
i12_one96_s8
i12_one96_s8
.endm
.macro i12_u16_s8
i12_u4_s8
i12_u4_s8
i12_u4_s8
i12_u4_s8
.endm
.macro i12_u64_s8
i12_u16_s8
i12_u16_s8
i12_u16_s8
i12_u16_s8
.endm
.macro i12_u128_s8
i12_u64_s8
i12_u64_s8
.endm
.macro i12_u4_ns8
i12_one96_ns8
i12_one96_ns8
i12_one96_ns8
i12_one96_ns8
.endm
.macro i12_u16_ns8
i12_u4_ns8
i12_u4_ns8
i12_u4_ns8
i12_u4_ns8
.endm
.macro i12_u64_ns8
i12_u16_ns8
i12_u16_ns8
i12_u16_ns8
i12_u16_ns8
.endm
.macro i12_u128_ns8
i12_u64_ns8
i12_u64_ns8
.endm
.p2align 4
.globl _ntt60_v108_18x_inv12_r4fuse_crt10_aosoa8_640_u128_ls64_asm
_ntt60_v108_18x_inv12_r4fuse_crt10_aosoa8_640_u128_ls64_asm:
cbz x1,LI12_ret
mov x9,sp
sub x10,x9,#1152
and sp,x10,#-64
stp x19,x20,[sp,#64]
stp x21,x22,[sp,#80]
stp x23,x24,[sp,#96]
stp x25,x26,[sp,#112]
stp x27,x28,[sp,#128]
stp x29,x30,[sp,#144]
str x9,[sp,#160]
ldp x16,x17,[x2,#32]
stp x16,x17,[sp,#176]
mov x20,x0
mov x30,x3
add x29,x30,#1,lsl #12
add x29,x29,#384
ldp x28,x24,[x2,#0]
ldp x21,x22,[x4,#0]
ldp x25,x26,[x4,#16]
stp x25,x26,[sp,#192]
ldp x17,x23,[x4,#32]
add x27,sp,#256
lsr x16,x1,#7
and x15,x1,#127
stp x16,x15,[sp,#208]
cbz x16,LI12_tl_chk
LI12_u128:
i12_u128
ldr x16,[sp,#208]
subs x16,x16,#1
str x16,[sp,#208]
b.ne LI12_u128
LI12_tl_chk:
ldr x16,[sp,#216]
cbz x16,LI12_exit
LI12_tl:
i12_one96
ldr x16,[sp,#216]
subs x16,x16,#1
str x16,[sp,#216]
b.ne LI12_tl
LI12_exit:
ldr x9,[sp,#160]
ldp x19,x20,[sp,#64]
ldp x21,x22,[sp,#80]
ldp x23,x24,[sp,#96]
ldp x25,x26,[sp,#112]
ldp x27,x28,[sp,#128]
ldp x29,x30,[sp,#144]
mov sp,x9
LI12_ret:
ret
.p2align 4
.globl _ntt60_v108_18x_inv12_r4fuse_neg_crt10_aosoa8_640_u128_ls64_asm
_ntt60_v108_18x_inv12_r4fuse_neg_crt10_aosoa8_640_u128_ls64_asm:
cbz x1,LI12_neg_ret
mov x9,sp
sub x10,x9,#1152
and sp,x10,#-64
stp x19,x20,[sp,#64]
stp x21,x22,[sp,#80]
stp x23,x24,[sp,#96]
stp x25,x26,[sp,#112]
stp x27,x28,[sp,#128]
stp x29,x30,[sp,#144]
str x9,[sp,#160]
ldp x16,x17,[x2,#32]
stp x16,x17,[sp,#176]
mov x20,x0
mov x30,x3
add x29,x30,#1,lsl #12
add x29,x29,#384
ldp x28,x24,[x2,#0]
ldp x21,x22,[x4,#0]
ldp x25,x26,[x4,#16]
stp x25,x26,[sp,#192]
ldp x17,x23,[x4,#32]
add x27,sp,#256
lsr x16,x1,#7
and x15,x1,#127
stp x16,x15,[sp,#208]
cbz x16,LI12_neg_tl_chk
LI12_neg_u128:
i12_u128_neg
ldr x16,[sp,#208]
subs x16,x16,#1
str x16,[sp,#208]
b.ne LI12_neg_u128
LI12_neg_tl_chk:
ldr x16,[sp,#216]
cbz x16,LI12_neg_exit
LI12_neg_tl:
i12_one96_neg
ldr x16,[sp,#216]
subs x16,x16,#1
str x16,[sp,#216]
b.ne LI12_neg_tl
LI12_neg_exit:
ldr x9,[sp,#160]
ldp x19,x20,[sp,#64]
ldp x21,x22,[sp,#80]
ldp x23,x24,[sp,#96]
ldp x25,x26,[sp,#112]
ldp x27,x28,[sp,#128]
ldp x29,x30,[sp,#144]
mov sp,x9
LI12_neg_ret:
ret
.p2align 4
.globl _ntt60_v108_18x_inv12_r4fuse_s8_crt10_aosoa8_640_u128_ls64_asm
_ntt60_v108_18x_inv12_r4fuse_s8_crt10_aosoa8_640_u128_ls64_asm:
cbz x1,LI12_s8_ret
mov x9,sp
sub x10,x9,#1152
and sp,x10,#-64
stp x19,x20,[sp,#64]
stp x21,x22,[sp,#80]
stp x23,x24,[sp,#96]
stp x25,x26,[sp,#112]
stp x27,x28,[sp,#128]
stp x29,x30,[sp,#144]
str x9,[sp,#160]
ldp x16,x17,[x2,#32]
stp x16,x17,[sp,#176]
mov x20,x0
mov x30,x3
add x29,x30,#1,lsl #12
add x29,x29,#384
ldp x28,x24,[x2,#0]
ldp x21,x22,[x4,#0]
ldp x25,x26,[x4,#16]
stp x25,x26,[sp,#192]
ldp x17,x23,[x4,#32]
add x27,sp,#256
lsr x16,x1,#7
and x15,x1,#127
stp x16,x15,[sp,#208]
cbz x16,LI12_s8_tl_chk
LI12_s8_u128:
i12_u128_s8
ldr x16,[sp,#208]
subs x16,x16,#1
str x16,[sp,#208]
b.ne LI12_s8_u128
LI12_s8_tl_chk:
ldr x16,[sp,#216]
cbz x16,LI12_s8_exit
LI12_s8_tl:
i12_one96_s8
ldr x16,[sp,#216]
subs x16,x16,#1
str x16,[sp,#216]
b.ne LI12_s8_tl
LI12_s8_exit:
ldr x9,[sp,#160]
ldp x19,x20,[sp,#64]
ldp x21,x22,[sp,#80]
ldp x23,x24,[sp,#96]
ldp x25,x26,[sp,#112]
ldp x27,x28,[sp,#128]
ldp x29,x30,[sp,#144]
mov sp,x9
LI12_s8_ret:
ret
.p2align 4
.globl _ntt60_v108_18x_inv12_r4fuse_ns8_crt10_aosoa8_640_u128_ls64_asm
_ntt60_v108_18x_inv12_r4fuse_ns8_crt10_aosoa8_640_u128_ls64_asm:
cbz x1,LI12_ns8_ret
mov x9,sp
sub x10,x9,#1152
and sp,x10,#-64
stp x19,x20,[sp,#64]
stp x21,x22,[sp,#80]
stp x23,x24,[sp,#96]
stp x25,x26,[sp,#112]
stp x27,x28,[sp,#128]
stp x29,x30,[sp,#144]
str x9,[sp,#160]
ldp x16,x17,[x2,#32]
stp x16,x17,[sp,#176]
mov x20,x0
mov x30,x3
add x29,x30,#1,lsl #12
add x29,x29,#384
ldp x28,x24,[x2,#0]
ldp x21,x22,[x4,#0]
ldp x25,x26,[x4,#16]
stp x25,x26,[sp,#192]
ldp x17,x23,[x4,#32]
add x27,sp,#256
lsr x16,x1,#7
and x15,x1,#127
stp x16,x15,[sp,#208]
cbz x16,LI12_ns8_tl_chk
LI12_ns8_u128:
i12_u128_ns8
ldr x16,[sp,#208]
subs x16,x16,#1
str x16,[sp,#208]
b.ne LI12_ns8_u128
LI12_ns8_tl_chk:
ldr x16,[sp,#216]
cbz x16,LI12_ns8_exit
LI12_ns8_tl:
i12_one96_ns8
ldr x16,[sp,#216]
subs x16,x16,#1
str x16,[sp,#216]
b.ne LI12_ns8_tl
LI12_ns8_exit:
ldr x9,[sp,#160]
ldp x19,x20,[sp,#64]
ldp x21,x22,[sp,#80]
ldp x23,x24,[sp,#96]
ldp x25,x26,[sp,#112]
ldp x27,x28,[sp,#128]
ldp x29,x30,[sp,#144]
mov sp,x9
LI12_ns8_ret:
ret
