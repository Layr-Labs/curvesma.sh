.text
.arch armv8.7-a+ls64
// production leaf17-shave W48 entrypoint
.global leaf16_eval5_red384_w48
.type leaf16_eval5_red384_w48, %function
leaf16_eval5_red384_w48:
    mov x9, sp
    sub sp, sp, #4080
    sub sp, sp, #3920
    mov x10, sp
    and x10, x10, #-64
    mov sp, x10
    str x9, [sp, #120]
    stp x19, x20, [sp, #0]
    stp x21, x22, [sp, #16]
    stp x23, x24, [sp, #32]
    stp x29, x30, [sp, #48]
    stp x25, x26, [sp, #64]
    stp x27, x28, [sp, #80]
    mov x19, x0
    mov x20, x1
    mov x21, x2
    mov x22, x3
    str x19, [sp, #96]
    str x22, [sp, #104]
    add x23, sp, #640
    add x24, sp, #1792
    add x29, sp, #2944
    add x25, sp, #4080
    add x25, x25, #16
    add x26, sp, #4080
    add x26, x26, #1168
    add x27, sp, #4080
    add x27, x27, #2320
    add x28, sp, #4080
    add x28, x28, #3472
    adr x0, .Llz_p64
    ldp x13, x14, [x0, #0]
    ldp x15, x16, [x0, #16]
    ldp x17, x30, [x0, #32]
    ldp x1, x8, [x0, #96]
    ldp x9, x10, [x0, #112]
    ldp x11, x12, [x0, #128]
    ldp x2, x3, [x20, #0]
    ldp x4, x5, [x20, #16]
    ldp x6, x7, [x20, #32]
    cmp x7, x12
    b.lo .Lcen9_leaf16_eval5_red384_w48_24_keep
    b.hi .Lcen9_leaf16_eval5_red384_w48_24_sub
    subs xzr, x2, x1
    sbcs xzr, x3, x8
    sbcs xzr, x4, x9
    sbcs xzr, x5, x10
    sbcs xzr, x6, x11
    b.cc .Lcen9_leaf16_eval5_red384_w48_24_keep
.Lcen9_leaf16_eval5_red384_w48_24_sub:
    subs x2, x2, x13
    sbcs x3, x3, x14
    sbcs x4, x4, x15
    sbcs x5, x5, x16
    sbcs x6, x6, x17
    sbcs x7, x7, x30
.Lcen9_leaf16_eval5_red384_w48_24_keep:
    sub x0, x23, #512
    st64b x2, [x0]
    ldp x2, x3, [x20, #48]
    ldp x4, x5, [x20, #64]
    ldp x6, x7, [x20, #80]
    cmp x7, x12
    b.lo .Lcen9_leaf16_eval5_red384_w48_25_keep
    b.hi .Lcen9_leaf16_eval5_red384_w48_25_sub
    subs xzr, x2, x1
    sbcs xzr, x3, x8
    sbcs xzr, x4, x9
    sbcs xzr, x5, x10
    sbcs xzr, x6, x11
    b.cc .Lcen9_leaf16_eval5_red384_w48_25_keep
.Lcen9_leaf16_eval5_red384_w48_25_sub:
    subs x2, x2, x13
    sbcs x3, x3, x14
    sbcs x4, x4, x15
    sbcs x5, x5, x16
    sbcs x6, x6, x17
    sbcs x7, x7, x30
.Lcen9_leaf16_eval5_red384_w48_25_keep:
    sub x0, x23, #384
    st64b x2, [x0]
    ldp x2, x3, [x20, #96]
    ldp x4, x5, [x20, #112]
    ldp x6, x7, [x20, #128]
    cmp x7, x12
    b.lo .Lcen9_leaf16_eval5_red384_w48_26_keep
    b.hi .Lcen9_leaf16_eval5_red384_w48_26_sub
    subs xzr, x2, x1
    sbcs xzr, x3, x8
    sbcs xzr, x4, x9
    sbcs xzr, x5, x10
    sbcs xzr, x6, x11
    b.cc .Lcen9_leaf16_eval5_red384_w48_26_keep
.Lcen9_leaf16_eval5_red384_w48_26_sub:
    subs x2, x2, x13
    sbcs x3, x3, x14
    sbcs x4, x4, x15
    sbcs x5, x5, x16
    sbcs x6, x6, x17
    sbcs x7, x7, x30
.Lcen9_leaf16_eval5_red384_w48_26_keep:
    sub x0, x23, #256
    st64b x2, [x0]
    ldp x2, x3, [x20, #144]
    ldp x4, x5, [x20, #160]
    ldp x6, x7, [x20, #176]
    cmp x7, x12
    b.lo .Lcen9_leaf16_eval5_red384_w48_27_keep
    b.hi .Lcen9_leaf16_eval5_red384_w48_27_sub
    subs xzr, x2, x1
    sbcs xzr, x3, x8
    sbcs xzr, x4, x9
    sbcs xzr, x5, x10
    sbcs xzr, x6, x11
    b.cc .Lcen9_leaf16_eval5_red384_w48_27_keep
.Lcen9_leaf16_eval5_red384_w48_27_sub:
    subs x2, x2, x13
    sbcs x3, x3, x14
    sbcs x4, x4, x15
    sbcs x5, x5, x16
    sbcs x6, x6, x17
    sbcs x7, x7, x30
.Lcen9_leaf16_eval5_red384_w48_27_keep:
    sub x0, x23, #128
    st64b x2, [x0]
    ldp x2, x3, [x20, #192]
    ldp x4, x5, [x20, #208]
    ldp x6, x7, [x20, #224]
    cmp x7, x12
    b.lo .Lcen9_leaf16_eval5_red384_w48_28_keep
    b.hi .Lcen9_leaf16_eval5_red384_w48_28_sub
    subs xzr, x2, x1
    sbcs xzr, x3, x8
    sbcs xzr, x4, x9
    sbcs xzr, x5, x10
    sbcs xzr, x6, x11
    b.cc .Lcen9_leaf16_eval5_red384_w48_28_keep
.Lcen9_leaf16_eval5_red384_w48_28_sub:
    subs x2, x2, x13
    sbcs x3, x3, x14
    sbcs x4, x4, x15
    sbcs x5, x5, x16
    sbcs x6, x6, x17
    sbcs x7, x7, x30
.Lcen9_leaf16_eval5_red384_w48_28_keep:
    st64b x2, [x23]
    ldp x2, x3, [x20, #240]
    ldp x4, x5, [x20, #256]
    ldp x6, x7, [x20, #272]
    cmp x7, x12
    b.lo .Lcen9_leaf16_eval5_red384_w48_29_keep
    b.hi .Lcen9_leaf16_eval5_red384_w48_29_sub
    subs xzr, x2, x1
    sbcs xzr, x3, x8
    sbcs xzr, x4, x9
    sbcs xzr, x5, x10
    sbcs xzr, x6, x11
    b.cc .Lcen9_leaf16_eval5_red384_w48_29_keep
.Lcen9_leaf16_eval5_red384_w48_29_sub:
    subs x2, x2, x13
    sbcs x3, x3, x14
    sbcs x4, x4, x15
    sbcs x5, x5, x16
    sbcs x6, x6, x17
    sbcs x7, x7, x30
.Lcen9_leaf16_eval5_red384_w48_29_keep:
    add x0, x23, #128
    st64b x2, [x0]
    ldp x2, x3, [x20, #288]
    ldp x4, x5, [x20, #304]
    ldp x6, x7, [x20, #320]
    cmp x7, x12
    b.lo .Lcen9_leaf16_eval5_red384_w48_30_keep
    b.hi .Lcen9_leaf16_eval5_red384_w48_30_sub
    subs xzr, x2, x1
    sbcs xzr, x3, x8
    sbcs xzr, x4, x9
    sbcs xzr, x5, x10
    sbcs xzr, x6, x11
    b.cc .Lcen9_leaf16_eval5_red384_w48_30_keep
.Lcen9_leaf16_eval5_red384_w48_30_sub:
    subs x2, x2, x13
    sbcs x3, x3, x14
    sbcs x4, x4, x15
    sbcs x5, x5, x16
    sbcs x6, x6, x17
    sbcs x7, x7, x30
.Lcen9_leaf16_eval5_red384_w48_30_keep:
    add x0, x23, #256
    st64b x2, [x0]
    ldp x2, x3, [x20, #336]
    ldp x4, x5, [x20, #352]
    ldp x6, x7, [x20, #368]
    cmp x7, x12
    b.lo .Lcen9_leaf16_eval5_red384_w48_31_keep
    b.hi .Lcen9_leaf16_eval5_red384_w48_31_sub
    subs xzr, x2, x1
    sbcs xzr, x3, x8
    sbcs xzr, x4, x9
    sbcs xzr, x5, x10
    sbcs xzr, x6, x11
    b.cc .Lcen9_leaf16_eval5_red384_w48_31_keep
.Lcen9_leaf16_eval5_red384_w48_31_sub:
    subs x2, x2, x13
    sbcs x3, x3, x14
    sbcs x4, x4, x15
    sbcs x5, x5, x16
    sbcs x6, x6, x17
    sbcs x7, x7, x30
.Lcen9_leaf16_eval5_red384_w48_31_keep:
    add x0, x23, #384
    st64b x2, [x0]
    ldp x2, x3, [x20, #384]
    ldp x4, x5, [x20, #400]
    ldp x6, x7, [x20, #416]
    cmp x7, x12
    b.lo .Lcen9_leaf16_eval5_red384_w48_32_keep
    b.hi .Lcen9_leaf16_eval5_red384_w48_32_sub
    subs xzr, x2, x1
    sbcs xzr, x3, x8
    sbcs xzr, x4, x9
    sbcs xzr, x5, x10
    sbcs xzr, x6, x11
    b.cc .Lcen9_leaf16_eval5_red384_w48_32_keep
.Lcen9_leaf16_eval5_red384_w48_32_sub:
    subs x2, x2, x13
    sbcs x3, x3, x14
    sbcs x4, x4, x15
    sbcs x5, x5, x16
    sbcs x6, x6, x17
    sbcs x7, x7, x30
.Lcen9_leaf16_eval5_red384_w48_32_keep:
    add x0, x23, #512
    st64b x2, [x0]
    add x0, x20, #432
    ldp x2, x3, [x0, #0]
    ldp x4, x5, [x0, #16]
    ldp x6, x7, [x0, #32]
    cmp x7, x12
    b.lo .Lcen9_leaf16_eval5_red384_w48_33_keep
    b.hi .Lcen9_leaf16_eval5_red384_w48_33_sub
    subs xzr, x2, x1
    sbcs xzr, x3, x8
    sbcs xzr, x4, x9
    sbcs xzr, x5, x10
    sbcs xzr, x6, x11
    b.cc .Lcen9_leaf16_eval5_red384_w48_33_keep
.Lcen9_leaf16_eval5_red384_w48_33_sub:
    subs x2, x2, x13
    sbcs x3, x3, x14
    sbcs x4, x4, x15
    sbcs x5, x5, x16
    sbcs x6, x6, x17
    sbcs x7, x7, x30
.Lcen9_leaf16_eval5_red384_w48_33_keep:
    sub x0, x24, #512
    st64b x2, [x0]
    add x0, x20, #480
    ldp x2, x3, [x0, #0]
    ldp x4, x5, [x0, #16]
    ldp x6, x7, [x0, #32]
    cmp x7, x12
    b.lo .Lcen9_leaf16_eval5_red384_w48_34_keep
    b.hi .Lcen9_leaf16_eval5_red384_w48_34_sub
    subs xzr, x2, x1
    sbcs xzr, x3, x8
    sbcs xzr, x4, x9
    sbcs xzr, x5, x10
    sbcs xzr, x6, x11
    b.cc .Lcen9_leaf16_eval5_red384_w48_34_keep
.Lcen9_leaf16_eval5_red384_w48_34_sub:
    subs x2, x2, x13
    sbcs x3, x3, x14
    sbcs x4, x4, x15
    sbcs x5, x5, x16
    sbcs x6, x6, x17
    sbcs x7, x7, x30
.Lcen9_leaf16_eval5_red384_w48_34_keep:
    sub x0, x24, #384
    st64b x2, [x0]
    add x0, x20, #528
    ldp x2, x3, [x0, #0]
    ldp x4, x5, [x0, #16]
    ldp x6, x7, [x0, #32]
    cmp x7, x12
    b.lo .Lcen9_leaf16_eval5_red384_w48_35_keep
    b.hi .Lcen9_leaf16_eval5_red384_w48_35_sub
    subs xzr, x2, x1
    sbcs xzr, x3, x8
    sbcs xzr, x4, x9
    sbcs xzr, x5, x10
    sbcs xzr, x6, x11
    b.cc .Lcen9_leaf16_eval5_red384_w48_35_keep
.Lcen9_leaf16_eval5_red384_w48_35_sub:
    subs x2, x2, x13
    sbcs x3, x3, x14
    sbcs x4, x4, x15
    sbcs x5, x5, x16
    sbcs x6, x6, x17
    sbcs x7, x7, x30
.Lcen9_leaf16_eval5_red384_w48_35_keep:
    sub x0, x24, #256
    st64b x2, [x0]
    ldp x2, x3, [x21, #0]
    ldp x4, x5, [x21, #16]
    ldp x6, x7, [x21, #32]
    cmp x7, x12
    b.lo .Lcen9_leaf16_eval5_red384_w48_36_keep
    b.hi .Lcen9_leaf16_eval5_red384_w48_36_sub
    subs xzr, x2, x1
    sbcs xzr, x3, x8
    sbcs xzr, x4, x9
    sbcs xzr, x5, x10
    sbcs xzr, x6, x11
    b.cc .Lcen9_leaf16_eval5_red384_w48_36_keep
.Lcen9_leaf16_eval5_red384_w48_36_sub:
    subs x2, x2, x13
    sbcs x3, x3, x14
    sbcs x4, x4, x15
    sbcs x5, x5, x16
    sbcs x6, x6, x17
    sbcs x7, x7, x30
.Lcen9_leaf16_eval5_red384_w48_36_keep:
    sub x0, x24, #128
    st64b x2, [x0]
    ldp x2, x3, [x21, #48]
    ldp x4, x5, [x21, #64]
    ldp x6, x7, [x21, #80]
    cmp x7, x12
    b.lo .Lcen9_leaf16_eval5_red384_w48_37_keep
    b.hi .Lcen9_leaf16_eval5_red384_w48_37_sub
    subs xzr, x2, x1
    sbcs xzr, x3, x8
    sbcs xzr, x4, x9
    sbcs xzr, x5, x10
    sbcs xzr, x6, x11
    b.cc .Lcen9_leaf16_eval5_red384_w48_37_keep
.Lcen9_leaf16_eval5_red384_w48_37_sub:
    subs x2, x2, x13
    sbcs x3, x3, x14
    sbcs x4, x4, x15
    sbcs x5, x5, x16
    sbcs x6, x6, x17
    sbcs x7, x7, x30
.Lcen9_leaf16_eval5_red384_w48_37_keep:
    st64b x2, [x24]
    ldp x2, x3, [x21, #96]
    ldp x4, x5, [x21, #112]
    ldp x6, x7, [x21, #128]
    cmp x7, x12
    b.lo .Lcen9_leaf16_eval5_red384_w48_38_keep
    b.hi .Lcen9_leaf16_eval5_red384_w48_38_sub
    subs xzr, x2, x1
    sbcs xzr, x3, x8
    sbcs xzr, x4, x9
    sbcs xzr, x5, x10
    sbcs xzr, x6, x11
    b.cc .Lcen9_leaf16_eval5_red384_w48_38_keep
.Lcen9_leaf16_eval5_red384_w48_38_sub:
    subs x2, x2, x13
    sbcs x3, x3, x14
    sbcs x4, x4, x15
    sbcs x5, x5, x16
    sbcs x6, x6, x17
    sbcs x7, x7, x30
.Lcen9_leaf16_eval5_red384_w48_38_keep:
    add x0, x24, #128
    st64b x2, [x0]
    ldp x2, x3, [x21, #144]
    ldp x4, x5, [x21, #160]
    ldp x6, x7, [x21, #176]
    cmp x7, x12
    b.lo .Lcen9_leaf16_eval5_red384_w48_39_keep
    b.hi .Lcen9_leaf16_eval5_red384_w48_39_sub
    subs xzr, x2, x1
    sbcs xzr, x3, x8
    sbcs xzr, x4, x9
    sbcs xzr, x5, x10
    sbcs xzr, x6, x11
    b.cc .Lcen9_leaf16_eval5_red384_w48_39_keep
.Lcen9_leaf16_eval5_red384_w48_39_sub:
    subs x2, x2, x13
    sbcs x3, x3, x14
    sbcs x4, x4, x15
    sbcs x5, x5, x16
    sbcs x6, x6, x17
    sbcs x7, x7, x30
.Lcen9_leaf16_eval5_red384_w48_39_keep:
    add x0, x24, #256
    st64b x2, [x0]
    ldp x2, x3, [x21, #192]
    ldp x4, x5, [x21, #208]
    ldp x6, x7, [x21, #224]
    cmp x7, x12
    b.lo .Lcen9_leaf16_eval5_red384_w48_40_keep
    b.hi .Lcen9_leaf16_eval5_red384_w48_40_sub
    subs xzr, x2, x1
    sbcs xzr, x3, x8
    sbcs xzr, x4, x9
    sbcs xzr, x5, x10
    sbcs xzr, x6, x11
    b.cc .Lcen9_leaf16_eval5_red384_w48_40_keep
.Lcen9_leaf16_eval5_red384_w48_40_sub:
    subs x2, x2, x13
    sbcs x3, x3, x14
    sbcs x4, x4, x15
    sbcs x5, x5, x16
    sbcs x6, x6, x17
    sbcs x7, x7, x30
.Lcen9_leaf16_eval5_red384_w48_40_keep:
    add x0, x24, #384
    st64b x2, [x0]
    ldp x2, x3, [x21, #240]
    ldp x4, x5, [x21, #256]
    ldp x6, x7, [x21, #272]
    cmp x7, x12
    b.lo .Lcen9_leaf16_eval5_red384_w48_41_keep
    b.hi .Lcen9_leaf16_eval5_red384_w48_41_sub
    subs xzr, x2, x1
    sbcs xzr, x3, x8
    sbcs xzr, x4, x9
    sbcs xzr, x5, x10
    sbcs xzr, x6, x11
    b.cc .Lcen9_leaf16_eval5_red384_w48_41_keep
.Lcen9_leaf16_eval5_red384_w48_41_sub:
    subs x2, x2, x13
    sbcs x3, x3, x14
    sbcs x4, x4, x15
    sbcs x5, x5, x16
    sbcs x6, x6, x17
    sbcs x7, x7, x30
.Lcen9_leaf16_eval5_red384_w48_41_keep:
    add x0, x24, #512
    st64b x2, [x0]
    ldp x2, x3, [x21, #288]
    ldp x4, x5, [x21, #304]
    ldp x6, x7, [x21, #320]
    cmp x7, x12
    b.lo .Lcen9_leaf16_eval5_red384_w48_42_keep
    b.hi .Lcen9_leaf16_eval5_red384_w48_42_sub
    subs xzr, x2, x1
    sbcs xzr, x3, x8
    sbcs xzr, x4, x9
    sbcs xzr, x5, x10
    sbcs xzr, x6, x11
    b.cc .Lcen9_leaf16_eval5_red384_w48_42_keep
.Lcen9_leaf16_eval5_red384_w48_42_sub:
    subs x2, x2, x13
    sbcs x3, x3, x14
    sbcs x4, x4, x15
    sbcs x5, x5, x16
    sbcs x6, x6, x17
    sbcs x7, x7, x30
.Lcen9_leaf16_eval5_red384_w48_42_keep:
    sub x0, x29, #512
    st64b x2, [x0]
    ldp x2, x3, [x21, #336]
    ldp x4, x5, [x21, #352]
    ldp x6, x7, [x21, #368]
    cmp x7, x12
    b.lo .Lcen9_leaf16_eval5_red384_w48_43_keep
    b.hi .Lcen9_leaf16_eval5_red384_w48_43_sub
    subs xzr, x2, x1
    sbcs xzr, x3, x8
    sbcs xzr, x4, x9
    sbcs xzr, x5, x10
    sbcs xzr, x6, x11
    b.cc .Lcen9_leaf16_eval5_red384_w48_43_keep
.Lcen9_leaf16_eval5_red384_w48_43_sub:
    subs x2, x2, x13
    sbcs x3, x3, x14
    sbcs x4, x4, x15
    sbcs x5, x5, x16
    sbcs x6, x6, x17
    sbcs x7, x7, x30
.Lcen9_leaf16_eval5_red384_w48_43_keep:
    sub x0, x29, #384
    st64b x2, [x0]
    ldp x2, x3, [x21, #384]
    ldp x4, x5, [x21, #400]
    ldp x6, x7, [x21, #416]
    cmp x7, x12
    b.lo .Lcen9_leaf16_eval5_red384_w48_44_keep
    b.hi .Lcen9_leaf16_eval5_red384_w48_44_sub
    subs xzr, x2, x1
    sbcs xzr, x3, x8
    sbcs xzr, x4, x9
    sbcs xzr, x5, x10
    sbcs xzr, x6, x11
    b.cc .Lcen9_leaf16_eval5_red384_w48_44_keep
.Lcen9_leaf16_eval5_red384_w48_44_sub:
    subs x2, x2, x13
    sbcs x3, x3, x14
    sbcs x4, x4, x15
    sbcs x5, x5, x16
    sbcs x6, x6, x17
    sbcs x7, x7, x30
.Lcen9_leaf16_eval5_red384_w48_44_keep:
    sub x0, x29, #256
    st64b x2, [x0]
    add x0, x21, #432
    ldp x2, x3, [x0, #0]
    ldp x4, x5, [x0, #16]
    ldp x6, x7, [x0, #32]
    cmp x7, x12
    b.lo .Lcen9_leaf16_eval5_red384_w48_45_keep
    b.hi .Lcen9_leaf16_eval5_red384_w48_45_sub
    subs xzr, x2, x1
    sbcs xzr, x3, x8
    sbcs xzr, x4, x9
    sbcs xzr, x5, x10
    sbcs xzr, x6, x11
    b.cc .Lcen9_leaf16_eval5_red384_w48_45_keep
.Lcen9_leaf16_eval5_red384_w48_45_sub:
    subs x2, x2, x13
    sbcs x3, x3, x14
    sbcs x4, x4, x15
    sbcs x5, x5, x16
    sbcs x6, x6, x17
    sbcs x7, x7, x30
.Lcen9_leaf16_eval5_red384_w48_45_keep:
    sub x0, x29, #128
    st64b x2, [x0]
    add x0, x21, #480
    ldp x2, x3, [x0, #0]
    ldp x4, x5, [x0, #16]
    ldp x6, x7, [x0, #32]
    cmp x7, x12
    b.lo .Lcen9_leaf16_eval5_red384_w48_46_keep
    b.hi .Lcen9_leaf16_eval5_red384_w48_46_sub
    subs xzr, x2, x1
    sbcs xzr, x3, x8
    sbcs xzr, x4, x9
    sbcs xzr, x5, x10
    sbcs xzr, x6, x11
    b.cc .Lcen9_leaf16_eval5_red384_w48_46_keep
.Lcen9_leaf16_eval5_red384_w48_46_sub:
    subs x2, x2, x13
    sbcs x3, x3, x14
    sbcs x4, x4, x15
    sbcs x5, x5, x16
    sbcs x6, x6, x17
    sbcs x7, x7, x30
.Lcen9_leaf16_eval5_red384_w48_46_keep:
    st64b x2, [x29]
    add x0, x21, #528
    ldp x2, x3, [x0, #0]
    ldp x4, x5, [x0, #16]
    ldp x6, x7, [x0, #32]
    cmp x7, x12
    b.lo .Lcen9_leaf16_eval5_red384_w48_47_keep
    b.hi .Lcen9_leaf16_eval5_red384_w48_47_sub
    subs xzr, x2, x1
    sbcs xzr, x3, x8
    sbcs xzr, x4, x9
    sbcs xzr, x5, x10
    sbcs xzr, x6, x11
    b.cc .Lcen9_leaf16_eval5_red384_w48_47_keep
.Lcen9_leaf16_eval5_red384_w48_47_sub:
    subs x2, x2, x13
    sbcs x3, x3, x14
    sbcs x4, x4, x15
    sbcs x5, x5, x16
    sbcs x6, x6, x17
    sbcs x7, x7, x30
.Lcen9_leaf16_eval5_red384_w48_47_keep:
    add x0, x29, #128
    st64b x2, [x0]
    sub x0, x23, #512
    add x1, x23, #512
    ld64b x10, [x0]
    ld64b x2, [x1]
    adds x10, x10, x2
    adcs x11, x11, x3
    adcs x12, x12, x4
    adcs x13, x13, x5
    adcs x14, x14, x6
    adcs x15, x15, x7
    add x0, x29, #256
    st64b x10, [x0]
    sub x0, x23, #384
    sub x1, x24, #512
    ld64b x10, [x0]
    ld64b x2, [x1]
    adds x10, x10, x2
    adcs x11, x11, x3
    adcs x12, x12, x4
    adcs x13, x13, x5
    adcs x14, x14, x6
    adcs x15, x15, x7
    add x0, x29, #384
    st64b x10, [x0]
    add x0, x29, #256
    ld64b x10, [x0]
    ld64b x2, [x23]
    adds x10, x10, x2
    adcs x11, x11, x3
    adcs x12, x12, x4
    adcs x13, x13, x5
    adcs x14, x14, x6
    adcs x15, x15, x7
    add x0, x29, #512
    st64b x10, [x0]
    add x0, x29, #384
    add x1, x23, #128
    ld64b x10, [x0]
    ld64b x2, [x1]
    adds x10, x10, x2
    adcs x11, x11, x3
    adcs x12, x12, x4
    adcs x13, x13, x5
    adcs x14, x14, x6
    adcs x15, x15, x7
    sub x0, x25, #512
    st64b x10, [x0]
    add x0, x29, #256
    ld64b x10, [x0]
    ld64b x2, [x23]
    subs x10, x10, x2
    sbcs x11, x11, x3
    sbcs x12, x12, x4
    sbcs x13, x13, x5
    sbcs x14, x14, x6
    sbcs x15, x15, x7
    st64b x10, [x0]
    add x0, x29, #384
    ld64b x10, [x0]
    ld64b x2, [x1]
    subs x10, x10, x2
    sbcs x11, x11, x3
    sbcs x12, x12, x4
    sbcs x13, x13, x5
    sbcs x14, x14, x6
    sbcs x15, x15, x7
    st64b x10, [x0]
    sub x16, x23, #512
    ld64b x0, [x16]
    add x16, x23, #512
    ld64b x8, [x16]
    subs x0, x0, x8
    sbcs x1, x1, x9
    sbcs x2, x2, x10
    sbcs x3, x3, x11
    sbcs x4, x4, x12
    sbcs x5, x5, x13
    add x16, x23, #128
    ld64b x8, [x16]
    subs x0, x0, x8
    sbcs x1, x1, x9
    sbcs x2, x2, x10
    sbcs x3, x3, x11
    sbcs x4, x4, x12
    sbcs x5, x5, x13
    sub x16, x25, #384
    st64b x0, [x16]
    sub x16, x23, #384
    ld64b x0, [x16]
    sub x16, x24, #512
    ld64b x8, [x16]
    subs x0, x0, x8
    sbcs x1, x1, x9
    sbcs x2, x2, x10
    sbcs x3, x3, x11
    sbcs x4, x4, x12
    sbcs x5, x5, x13
    ld64b x8, [x23]
    adds x0, x0, x8
    adcs x1, x1, x9
    adcs x2, x2, x10
    adcs x3, x3, x11
    adcs x4, x4, x12
    adcs x5, x5, x13
    sub x16, x25, #256
    st64b x0, [x16]
    sub x0, x24, #128
    sub x1, x29, #256
    ld64b x10, [x0]
    ld64b x2, [x1]
    adds x10, x10, x2
    adcs x11, x11, x3
    adcs x12, x12, x4
    adcs x13, x13, x5
    adcs x14, x14, x6
    adcs x15, x15, x7
    sub x0, x25, #128
    st64b x10, [x0]
    sub x1, x29, #128
    ld64b x10, [x24]
    ld64b x2, [x1]
    adds x10, x10, x2
    adcs x11, x11, x3
    adcs x12, x12, x4
    adcs x13, x13, x5
    adcs x14, x14, x6
    adcs x15, x15, x7
    st64b x10, [x25]
    add x1, x24, #384
    ld64b x10, [x0]
    ld64b x2, [x1]
    adds x10, x10, x2
    adcs x11, x11, x3
    adcs x12, x12, x4
    adcs x13, x13, x5
    adcs x14, x14, x6
    adcs x15, x15, x7
    add x0, x25, #128
    st64b x10, [x0]
    add x1, x24, #512
    ld64b x10, [x25]
    ld64b x2, [x1]
    adds x10, x10, x2
    adcs x11, x11, x3
    adcs x12, x12, x4
    adcs x13, x13, x5
    adcs x14, x14, x6
    adcs x15, x15, x7
    add x0, x25, #256
    st64b x10, [x0]
    sub x0, x25, #128
    add x1, x24, #384
    ld64b x10, [x0]
    ld64b x2, [x1]
    subs x10, x10, x2
    sbcs x11, x11, x3
    sbcs x12, x12, x4
    sbcs x13, x13, x5
    sbcs x14, x14, x6
    sbcs x15, x15, x7
    st64b x10, [x0]
    add x1, x24, #512
    ld64b x10, [x25]
    ld64b x2, [x1]
    subs x10, x10, x2
    sbcs x11, x11, x3
    sbcs x12, x12, x4
    sbcs x13, x13, x5
    sbcs x14, x14, x6
    sbcs x15, x15, x7
    st64b x10, [x25]
    sub x16, x24, #128
    ld64b x0, [x16]
    sub x16, x29, #256
    ld64b x8, [x16]
    subs x0, x0, x8
    sbcs x1, x1, x9
    sbcs x2, x2, x10
    sbcs x3, x3, x11
    sbcs x4, x4, x12
    sbcs x5, x5, x13
    add x16, x24, #512
    ld64b x8, [x16]
    subs x0, x0, x8
    sbcs x1, x1, x9
    sbcs x2, x2, x10
    sbcs x3, x3, x11
    sbcs x4, x4, x12
    sbcs x5, x5, x13
    add x16, x25, #384
    st64b x0, [x16]
    ld64b x0, [x24]
    sub x16, x29, #128
    ld64b x8, [x16]
    subs x0, x0, x8
    sbcs x1, x1, x9
    sbcs x2, x2, x10
    sbcs x3, x3, x11
    sbcs x4, x4, x12
    sbcs x5, x5, x13
    add x16, x24, #384
    ld64b x8, [x16]
    adds x0, x0, x8
    adcs x1, x1, x9
    adcs x2, x2, x10
    adcs x3, x3, x11
    adcs x4, x4, x12
    adcs x5, x5, x13
    add x16, x25, #512
    st64b x0, [x16]
    sub x0, x23, #256
    sub x1, x24, #384
    ld64b x10, [x0]
    ld64b x2, [x1]
    adds x10, x10, x2
    adcs x11, x11, x3
    adcs x12, x12, x4
    adcs x13, x13, x5
    adcs x14, x14, x6
    adcs x15, x15, x7
    sub x0, x26, #512
    st64b x10, [x0]
    sub x0, x23, #128
    sub x1, x24, #256
    ld64b x10, [x0]
    ld64b x2, [x1]
    adds x10, x10, x2
    adcs x11, x11, x3
    adcs x12, x12, x4
    adcs x13, x13, x5
    adcs x14, x14, x6
    adcs x15, x15, x7
    sub x0, x26, #384
    st64b x10, [x0]
    sub x0, x26, #512
    add x1, x23, #256
    ld64b x10, [x0]
    ld64b x2, [x1]
    adds x10, x10, x2
    adcs x11, x11, x3
    adcs x12, x12, x4
    adcs x13, x13, x5
    adcs x14, x14, x6
    adcs x15, x15, x7
    sub x0, x26, #256
    st64b x10, [x0]
    sub x0, x26, #384
    add x1, x23, #384
    ld64b x10, [x0]
    ld64b x2, [x1]
    adds x10, x10, x2
    adcs x11, x11, x3
    adcs x12, x12, x4
    adcs x13, x13, x5
    adcs x14, x14, x6
    adcs x15, x15, x7
    sub x0, x26, #128
    st64b x10, [x0]
    sub x0, x26, #512
    add x1, x23, #256
    ld64b x10, [x0]
    ld64b x2, [x1]
    subs x10, x10, x2
    sbcs x11, x11, x3
    sbcs x12, x12, x4
    sbcs x13, x13, x5
    sbcs x14, x14, x6
    sbcs x15, x15, x7
    st64b x10, [x0]
    sub x0, x26, #384
    add x1, x23, #384
    ld64b x10, [x0]
    ld64b x2, [x1]
    subs x10, x10, x2
    sbcs x11, x11, x3
    sbcs x12, x12, x4
    sbcs x13, x13, x5
    sbcs x14, x14, x6
    sbcs x15, x15, x7
    st64b x10, [x0]
    sub x16, x23, #256
    ld64b x0, [x16]
    sub x16, x24, #384
    ld64b x8, [x16]
    subs x0, x0, x8
    sbcs x1, x1, x9
    sbcs x2, x2, x10
    sbcs x3, x3, x11
    sbcs x4, x4, x12
    sbcs x5, x5, x13
    add x16, x23, #384
    ld64b x8, [x16]
    subs x0, x0, x8
    sbcs x1, x1, x9
    sbcs x2, x2, x10
    sbcs x3, x3, x11
    sbcs x4, x4, x12
    sbcs x5, x5, x13
    st64b x0, [x26]
    sub x16, x23, #128
    ld64b x0, [x16]
    sub x16, x24, #256
    ld64b x8, [x16]
    subs x0, x0, x8
    sbcs x1, x1, x9
    sbcs x2, x2, x10
    sbcs x3, x3, x11
    sbcs x4, x4, x12
    sbcs x5, x5, x13
    add x16, x23, #256
    ld64b x8, [x16]
    adds x0, x0, x8
    adcs x1, x1, x9
    adcs x2, x2, x10
    adcs x3, x3, x11
    adcs x4, x4, x12
    adcs x5, x5, x13
    add x16, x26, #128
    st64b x0, [x16]
    add x0, x24, #128
    ld64b x10, [x0]
    ld64b x2, [x29]
    adds x10, x10, x2
    adcs x11, x11, x3
    adcs x12, x12, x4
    adcs x13, x13, x5
    adcs x14, x14, x6
    adcs x15, x15, x7
    add x0, x26, #256
    st64b x10, [x0]
    add x0, x24, #256
    add x1, x29, #128
    ld64b x10, [x0]
    ld64b x2, [x1]
    adds x10, x10, x2
    adcs x11, x11, x3
    adcs x12, x12, x4
    adcs x13, x13, x5
    adcs x14, x14, x6
    adcs x15, x15, x7
    add x0, x26, #384
    st64b x10, [x0]
    add x0, x26, #256
    sub x1, x29, #512
    ld64b x10, [x0]
    ld64b x2, [x1]
    adds x10, x10, x2
    adcs x11, x11, x3
    adcs x12, x12, x4
    adcs x13, x13, x5
    adcs x14, x14, x6
    adcs x15, x15, x7
    add x0, x26, #512
    st64b x10, [x0]
    add x0, x26, #384
    sub x1, x29, #384
    ld64b x10, [x0]
    ld64b x2, [x1]
    adds x10, x10, x2
    adcs x11, x11, x3
    adcs x12, x12, x4
    adcs x13, x13, x5
    adcs x14, x14, x6
    adcs x15, x15, x7
    sub x0, x27, #512
    st64b x10, [x0]
    add x0, x26, #256
    sub x1, x29, #512
    ld64b x10, [x0]
    ld64b x2, [x1]
    subs x10, x10, x2
    sbcs x11, x11, x3
    sbcs x12, x12, x4
    sbcs x13, x13, x5
    sbcs x14, x14, x6
    sbcs x15, x15, x7
    st64b x10, [x0]
    add x0, x26, #384
    sub x1, x29, #384
    ld64b x10, [x0]
    ld64b x2, [x1]
    subs x10, x10, x2
    sbcs x11, x11, x3
    sbcs x12, x12, x4
    sbcs x13, x13, x5
    sbcs x14, x14, x6
    sbcs x15, x15, x7
    st64b x10, [x0]
    add x16, x24, #128
    ld64b x0, [x16]
    ld64b x8, [x29]
    subs x0, x0, x8
    sbcs x1, x1, x9
    sbcs x2, x2, x10
    sbcs x3, x3, x11
    sbcs x4, x4, x12
    sbcs x5, x5, x13
    sub x16, x29, #384
    ld64b x8, [x16]
    subs x0, x0, x8
    sbcs x1, x1, x9
    sbcs x2, x2, x10
    sbcs x3, x3, x11
    sbcs x4, x4, x12
    sbcs x5, x5, x13
    sub x16, x27, #384
    st64b x0, [x16]
    add x16, x24, #256
    ld64b x0, [x16]
    add x16, x29, #128
    ld64b x8, [x16]
    subs x0, x0, x8
    sbcs x1, x1, x9
    sbcs x2, x2, x10
    sbcs x3, x3, x11
    sbcs x4, x4, x12
    sbcs x5, x5, x13
    sub x16, x29, #512
    ld64b x8, [x16]
    adds x0, x0, x8
    adcs x1, x1, x9
    adcs x2, x2, x10
    adcs x3, x3, x11
    adcs x4, x4, x12
    adcs x5, x5, x13
    sub x16, x27, #256
    st64b x0, [x16]
    adr x20, .Llz_hp1
    ldr x21, [x20, #40]
    ldr x30, [x20, #88]
    sub x0, x23, #512
    sub x1, x23, #256
    ld64b x2, [x0]
    ld64b x10, [x1]
    adds x2, x2, x10
    adcs x3, x3, x11
    adcs x4, x4, x12
    adcs x5, x5, x13
    adcs x6, x6, x14
    adcs x7, x7, x15
    tbz x7, #63, .Lacen_leaf16_eval5_red384_w48_88_pos
    cmp x7, x30
    b.lt .Lacen_leaf16_eval5_red384_w48_88_addp
    b.gt .Lacen_leaf16_eval5_red384_w48_88_keep
    adr x0, .Llz_negH
    ldr x1, [x0, #0]
    subs xzr, x2, x1
    ldr x1, [x0, #8]
    sbcs xzr, x3, x1
    ldr x1, [x0, #16]
    sbcs xzr, x4, x1
    ldr x1, [x0, #24]
    sbcs xzr, x5, x1
    ldr x1, [x0, #32]
    sbcs xzr, x6, x1
    b.cc .Lacen_leaf16_eval5_red384_w48_88_addp
    b .Lacen_leaf16_eval5_red384_w48_88_keep
.Lacen_leaf16_eval5_red384_w48_88_pos:
    cmp x7, x21
    b.hi .Lacen_leaf16_eval5_red384_w48_88_subp
    b.lo .Lacen_leaf16_eval5_red384_w48_88_keep
    ldp x9, x10, [x20, #0]
    subs xzr, x2, x9
    sbcs xzr, x3, x10
    ldp x9, x10, [x20, #16]
    sbcs xzr, x4, x9
    sbcs xzr, x5, x10
    ldr x9, [x20, #32]
    sbcs xzr, x6, x9
    b.cc .Lacen_leaf16_eval5_red384_w48_88_keep
.Lacen_leaf16_eval5_red384_w48_88_subp:
    ldp x1, x9, [x20, #-96]
    subs x2, x2, x1
    sbcs x3, x3, x9
    ldp x1, x9, [x20, #-80]
    sbcs x4, x4, x1
    sbcs x5, x5, x9
    ldp x1, x9, [x20, #-64]
    sbcs x6, x6, x1
    sbcs x7, x7, x9
    b .Lacen_leaf16_eval5_red384_w48_88_keep
.Lacen_leaf16_eval5_red384_w48_88_addp:
    ldp x1, x9, [x20, #-96]
    adds x2, x2, x1
    adcs x3, x3, x9
    ldp x1, x9, [x20, #-80]
    adcs x4, x4, x1
    adcs x5, x5, x9
    ldp x1, x9, [x20, #-64]
    adcs x6, x6, x1
    adcs x7, x7, x9
.Lacen_leaf16_eval5_red384_w48_88_keep:
    sub x0, x27, #128
    st64b x2, [x0]
    sub x0, x23, #384
    sub x1, x23, #128
    ld64b x2, [x0]
    ld64b x10, [x1]
    adds x2, x2, x10
    adcs x3, x3, x11
    adcs x4, x4, x12
    adcs x5, x5, x13
    adcs x6, x6, x14
    adcs x7, x7, x15
    tbz x7, #63, .Lacen_leaf16_eval5_red384_w48_89_pos
    cmp x7, x30
    b.lt .Lacen_leaf16_eval5_red384_w48_89_addp
    b.gt .Lacen_leaf16_eval5_red384_w48_89_keep
    adr x0, .Llz_negH
    ldr x1, [x0, #0]
    subs xzr, x2, x1
    ldr x1, [x0, #8]
    sbcs xzr, x3, x1
    ldr x1, [x0, #16]
    sbcs xzr, x4, x1
    ldr x1, [x0, #24]
    sbcs xzr, x5, x1
    ldr x1, [x0, #32]
    sbcs xzr, x6, x1
    b.cc .Lacen_leaf16_eval5_red384_w48_89_addp
    b .Lacen_leaf16_eval5_red384_w48_89_keep
.Lacen_leaf16_eval5_red384_w48_89_pos:
    cmp x7, x21
    b.hi .Lacen_leaf16_eval5_red384_w48_89_subp
    b.lo .Lacen_leaf16_eval5_red384_w48_89_keep
    ldp x9, x10, [x20, #0]
    subs xzr, x2, x9
    sbcs xzr, x3, x10
    ldp x9, x10, [x20, #16]
    sbcs xzr, x4, x9
    sbcs xzr, x5, x10
    ldr x9, [x20, #32]
    sbcs xzr, x6, x9
    b.cc .Lacen_leaf16_eval5_red384_w48_89_keep
.Lacen_leaf16_eval5_red384_w48_89_subp:
    ldp x1, x9, [x20, #-96]
    subs x2, x2, x1
    sbcs x3, x3, x9
    ldp x1, x9, [x20, #-80]
    sbcs x4, x4, x1
    sbcs x5, x5, x9
    ldp x1, x9, [x20, #-64]
    sbcs x6, x6, x1
    sbcs x7, x7, x9
    b .Lacen_leaf16_eval5_red384_w48_89_keep
.Lacen_leaf16_eval5_red384_w48_89_addp:
    ldp x1, x9, [x20, #-96]
    adds x2, x2, x1
    adcs x3, x3, x9
    ldp x1, x9, [x20, #-80]
    adcs x4, x4, x1
    adcs x5, x5, x9
    ldp x1, x9, [x20, #-64]
    adcs x6, x6, x1
    adcs x7, x7, x9
.Lacen_leaf16_eval5_red384_w48_89_keep:
    mov x0, x27
    st64b x2, [x0]
    add x1, x23, #256
    ld64b x2, [x23]
    ld64b x10, [x1]
    adds x2, x2, x10
    adcs x3, x3, x11
    adcs x4, x4, x12
    adcs x5, x5, x13
    adcs x6, x6, x14
    adcs x7, x7, x15
    tbz x7, #63, .Lacen_leaf16_eval5_red384_w48_90_pos
    cmp x7, x30
    b.lt .Lacen_leaf16_eval5_red384_w48_90_addp
    b.gt .Lacen_leaf16_eval5_red384_w48_90_keep
    adr x0, .Llz_negH
    ldr x1, [x0, #0]
    subs xzr, x2, x1
    ldr x1, [x0, #8]
    sbcs xzr, x3, x1
    ldr x1, [x0, #16]
    sbcs xzr, x4, x1
    ldr x1, [x0, #24]
    sbcs xzr, x5, x1
    ldr x1, [x0, #32]
    sbcs xzr, x6, x1
    b.cc .Lacen_leaf16_eval5_red384_w48_90_addp
    b .Lacen_leaf16_eval5_red384_w48_90_keep
.Lacen_leaf16_eval5_red384_w48_90_pos:
    cmp x7, x21
    b.hi .Lacen_leaf16_eval5_red384_w48_90_subp
    b.lo .Lacen_leaf16_eval5_red384_w48_90_keep
    ldp x9, x10, [x20, #0]
    subs xzr, x2, x9
    sbcs xzr, x3, x10
    ldp x9, x10, [x20, #16]
    sbcs xzr, x4, x9
    sbcs xzr, x5, x10
    ldr x9, [x20, #32]
    sbcs xzr, x6, x9
    b.cc .Lacen_leaf16_eval5_red384_w48_90_keep
.Lacen_leaf16_eval5_red384_w48_90_subp:
    ldp x1, x9, [x20, #-96]
    subs x2, x2, x1
    sbcs x3, x3, x9
    ldp x1, x9, [x20, #-80]
    sbcs x4, x4, x1
    sbcs x5, x5, x9
    ldp x1, x9, [x20, #-64]
    sbcs x6, x6, x1
    sbcs x7, x7, x9
    b .Lacen_leaf16_eval5_red384_w48_90_keep
.Lacen_leaf16_eval5_red384_w48_90_addp:
    ldp x1, x9, [x20, #-96]
    adds x2, x2, x1
    adcs x3, x3, x9
    ldp x1, x9, [x20, #-80]
    adcs x4, x4, x1
    adcs x5, x5, x9
    ldp x1, x9, [x20, #-64]
    adcs x6, x6, x1
    adcs x7, x7, x9
.Lacen_leaf16_eval5_red384_w48_90_keep:
    add x0, x23, #256
    st64b x2, [x0]
    add x0, x23, #128
    add x1, x23, #384
    ld64b x2, [x0]
    ld64b x10, [x1]
    adds x2, x2, x10
    adcs x3, x3, x11
    adcs x4, x4, x12
    adcs x5, x5, x13
    adcs x6, x6, x14
    adcs x7, x7, x15
    tbz x7, #63, .Lacen_leaf16_eval5_red384_w48_91_pos
    cmp x7, x30
    b.lt .Lacen_leaf16_eval5_red384_w48_91_addp
    b.gt .Lacen_leaf16_eval5_red384_w48_91_keep
    adr x0, .Llz_negH
    ldr x1, [x0, #0]
    subs xzr, x2, x1
    ldr x1, [x0, #8]
    sbcs xzr, x3, x1
    ldr x1, [x0, #16]
    sbcs xzr, x4, x1
    ldr x1, [x0, #24]
    sbcs xzr, x5, x1
    ldr x1, [x0, #32]
    sbcs xzr, x6, x1
    b.cc .Lacen_leaf16_eval5_red384_w48_91_addp
    b .Lacen_leaf16_eval5_red384_w48_91_keep
.Lacen_leaf16_eval5_red384_w48_91_pos:
    cmp x7, x21
    b.hi .Lacen_leaf16_eval5_red384_w48_91_subp
    b.lo .Lacen_leaf16_eval5_red384_w48_91_keep
    ldp x9, x10, [x20, #0]
    subs xzr, x2, x9
    sbcs xzr, x3, x10
    ldp x9, x10, [x20, #16]
    sbcs xzr, x4, x9
    sbcs xzr, x5, x10
    ldr x9, [x20, #32]
    sbcs xzr, x6, x9
    b.cc .Lacen_leaf16_eval5_red384_w48_91_keep
.Lacen_leaf16_eval5_red384_w48_91_subp:
    ldp x1, x9, [x20, #-96]
    subs x2, x2, x1
    sbcs x3, x3, x9
    ldp x1, x9, [x20, #-80]
    sbcs x4, x4, x1
    sbcs x5, x5, x9
    ldp x1, x9, [x20, #-64]
    sbcs x6, x6, x1
    sbcs x7, x7, x9
    b .Lacen_leaf16_eval5_red384_w48_91_keep
.Lacen_leaf16_eval5_red384_w48_91_addp:
    ldp x1, x9, [x20, #-96]
    adds x2, x2, x1
    adcs x3, x3, x9
    ldp x1, x9, [x20, #-80]
    adcs x4, x4, x1
    adcs x5, x5, x9
    ldp x1, x9, [x20, #-64]
    adcs x6, x6, x1
    adcs x7, x7, x9
.Lacen_leaf16_eval5_red384_w48_91_keep:
    add x0, x23, #384
    st64b x2, [x0]
    add x0, x23, #512
    sub x1, x24, #384
    ld64b x2, [x0]
    ld64b x10, [x1]
    adds x2, x2, x10
    adcs x3, x3, x11
    adcs x4, x4, x12
    adcs x5, x5, x13
    adcs x6, x6, x14
    adcs x7, x7, x15
    tbz x7, #63, .Lacen_leaf16_eval5_red384_w48_92_pos
    cmp x7, x30
    b.lt .Lacen_leaf16_eval5_red384_w48_92_addp
    b.gt .Lacen_leaf16_eval5_red384_w48_92_keep
    adr x0, .Llz_negH
    ldr x1, [x0, #0]
    subs xzr, x2, x1
    ldr x1, [x0, #8]
    sbcs xzr, x3, x1
    ldr x1, [x0, #16]
    sbcs xzr, x4, x1
    ldr x1, [x0, #24]
    sbcs xzr, x5, x1
    ldr x1, [x0, #32]
    sbcs xzr, x6, x1
    b.cc .Lacen_leaf16_eval5_red384_w48_92_addp
    b .Lacen_leaf16_eval5_red384_w48_92_keep
.Lacen_leaf16_eval5_red384_w48_92_pos:
    cmp x7, x21
    b.hi .Lacen_leaf16_eval5_red384_w48_92_subp
    b.lo .Lacen_leaf16_eval5_red384_w48_92_keep
    ldp x9, x10, [x20, #0]
    subs xzr, x2, x9
    sbcs xzr, x3, x10
    ldp x9, x10, [x20, #16]
    sbcs xzr, x4, x9
    sbcs xzr, x5, x10
    ldr x9, [x20, #32]
    sbcs xzr, x6, x9
    b.cc .Lacen_leaf16_eval5_red384_w48_92_keep
.Lacen_leaf16_eval5_red384_w48_92_subp:
    ldp x1, x9, [x20, #-96]
    subs x2, x2, x1
    sbcs x3, x3, x9
    ldp x1, x9, [x20, #-80]
    sbcs x4, x4, x1
    sbcs x5, x5, x9
    ldp x1, x9, [x20, #-64]
    sbcs x6, x6, x1
    sbcs x7, x7, x9
    b .Lacen_leaf16_eval5_red384_w48_92_keep
.Lacen_leaf16_eval5_red384_w48_92_addp:
    ldp x1, x9, [x20, #-96]
    adds x2, x2, x1
    adcs x3, x3, x9
    ldp x1, x9, [x20, #-80]
    adcs x4, x4, x1
    adcs x5, x5, x9
    ldp x1, x9, [x20, #-64]
    adcs x6, x6, x1
    adcs x7, x7, x9
.Lacen_leaf16_eval5_red384_w48_92_keep:
    add x0, x23, #128
    st64b x2, [x0]
    sub x0, x24, #512
    sub x1, x24, #256
    ld64b x2, [x0]
    ld64b x10, [x1]
    adds x2, x2, x10
    adcs x3, x3, x11
    adcs x4, x4, x12
    adcs x5, x5, x13
    adcs x6, x6, x14
    adcs x7, x7, x15
    tbz x7, #63, .Lacen_leaf16_eval5_red384_w48_93_pos
    cmp x7, x30
    b.lt .Lacen_leaf16_eval5_red384_w48_93_addp
    b.gt .Lacen_leaf16_eval5_red384_w48_93_keep
    adr x0, .Llz_negH
    ldr x1, [x0, #0]
    subs xzr, x2, x1
    ldr x1, [x0, #8]
    sbcs xzr, x3, x1
    ldr x1, [x0, #16]
    sbcs xzr, x4, x1
    ldr x1, [x0, #24]
    sbcs xzr, x5, x1
    ldr x1, [x0, #32]
    sbcs xzr, x6, x1
    b.cc .Lacen_leaf16_eval5_red384_w48_93_addp
    b .Lacen_leaf16_eval5_red384_w48_93_keep
.Lacen_leaf16_eval5_red384_w48_93_pos:
    cmp x7, x21
    b.hi .Lacen_leaf16_eval5_red384_w48_93_subp
    b.lo .Lacen_leaf16_eval5_red384_w48_93_keep
    ldp x9, x10, [x20, #0]
    subs xzr, x2, x9
    sbcs xzr, x3, x10
    ldp x9, x10, [x20, #16]
    sbcs xzr, x4, x9
    sbcs xzr, x5, x10
    ldr x9, [x20, #32]
    sbcs xzr, x6, x9
    b.cc .Lacen_leaf16_eval5_red384_w48_93_keep
.Lacen_leaf16_eval5_red384_w48_93_subp:
    ldp x1, x9, [x20, #-96]
    subs x2, x2, x1
    sbcs x3, x3, x9
    ldp x1, x9, [x20, #-80]
    sbcs x4, x4, x1
    sbcs x5, x5, x9
    ldp x1, x9, [x20, #-64]
    sbcs x6, x6, x1
    sbcs x7, x7, x9
    b .Lacen_leaf16_eval5_red384_w48_93_keep
.Lacen_leaf16_eval5_red384_w48_93_addp:
    ldp x1, x9, [x20, #-96]
    adds x2, x2, x1
    adcs x3, x3, x9
    ldp x1, x9, [x20, #-80]
    adcs x4, x4, x1
    adcs x5, x5, x9
    ldp x1, x9, [x20, #-64]
    adcs x6, x6, x1
    adcs x7, x7, x9
.Lacen_leaf16_eval5_red384_w48_93_keep:
    mov x0, x23
    st64b x2, [x0]
    sub x0, x24, #128
    add x1, x24, #128
    ld64b x2, [x0]
    ld64b x10, [x1]
    adds x2, x2, x10
    adcs x3, x3, x11
    adcs x4, x4, x12
    adcs x5, x5, x13
    adcs x6, x6, x14
    adcs x7, x7, x15
    tbz x7, #63, .Lacen_leaf16_eval5_red384_w48_94_pos
    cmp x7, x30
    b.lt .Lacen_leaf16_eval5_red384_w48_94_addp
    b.gt .Lacen_leaf16_eval5_red384_w48_94_keep
    adr x0, .Llz_negH
    ldr x1, [x0, #0]
    subs xzr, x2, x1
    ldr x1, [x0, #8]
    sbcs xzr, x3, x1
    ldr x1, [x0, #16]
    sbcs xzr, x4, x1
    ldr x1, [x0, #24]
    sbcs xzr, x5, x1
    ldr x1, [x0, #32]
    sbcs xzr, x6, x1
    b.cc .Lacen_leaf16_eval5_red384_w48_94_addp
    b .Lacen_leaf16_eval5_red384_w48_94_keep
.Lacen_leaf16_eval5_red384_w48_94_pos:
    cmp x7, x21
    b.hi .Lacen_leaf16_eval5_red384_w48_94_subp
    b.lo .Lacen_leaf16_eval5_red384_w48_94_keep
    ldp x9, x10, [x20, #0]
    subs xzr, x2, x9
    sbcs xzr, x3, x10
    ldp x9, x10, [x20, #16]
    sbcs xzr, x4, x9
    sbcs xzr, x5, x10
    ldr x9, [x20, #32]
    sbcs xzr, x6, x9
    b.cc .Lacen_leaf16_eval5_red384_w48_94_keep
.Lacen_leaf16_eval5_red384_w48_94_subp:
    ldp x1, x9, [x20, #-96]
    subs x2, x2, x1
    sbcs x3, x3, x9
    ldp x1, x9, [x20, #-80]
    sbcs x4, x4, x1
    sbcs x5, x5, x9
    ldp x1, x9, [x20, #-64]
    sbcs x6, x6, x1
    sbcs x7, x7, x9
    b .Lacen_leaf16_eval5_red384_w48_94_keep
.Lacen_leaf16_eval5_red384_w48_94_addp:
    ldp x1, x9, [x20, #-96]
    adds x2, x2, x1
    adcs x3, x3, x9
    ldp x1, x9, [x20, #-80]
    adcs x4, x4, x1
    adcs x5, x5, x9
    ldp x1, x9, [x20, #-64]
    adcs x6, x6, x1
    adcs x7, x7, x9
.Lacen_leaf16_eval5_red384_w48_94_keep:
    add x0, x27, #128
    st64b x2, [x0]
    add x1, x24, #256
    ld64b x2, [x24]
    ld64b x10, [x1]
    adds x2, x2, x10
    adcs x3, x3, x11
    adcs x4, x4, x12
    adcs x5, x5, x13
    adcs x6, x6, x14
    adcs x7, x7, x15
    tbz x7, #63, .Lacen_leaf16_eval5_red384_w48_95_pos
    cmp x7, x30
    b.lt .Lacen_leaf16_eval5_red384_w48_95_addp
    b.gt .Lacen_leaf16_eval5_red384_w48_95_keep
    adr x0, .Llz_negH
    ldr x1, [x0, #0]
    subs xzr, x2, x1
    ldr x1, [x0, #8]
    sbcs xzr, x3, x1
    ldr x1, [x0, #16]
    sbcs xzr, x4, x1
    ldr x1, [x0, #24]
    sbcs xzr, x5, x1
    ldr x1, [x0, #32]
    sbcs xzr, x6, x1
    b.cc .Lacen_leaf16_eval5_red384_w48_95_addp
    b .Lacen_leaf16_eval5_red384_w48_95_keep
.Lacen_leaf16_eval5_red384_w48_95_pos:
    cmp x7, x21
    b.hi .Lacen_leaf16_eval5_red384_w48_95_subp
    b.lo .Lacen_leaf16_eval5_red384_w48_95_keep
    ldp x9, x10, [x20, #0]
    subs xzr, x2, x9
    sbcs xzr, x3, x10
    ldp x9, x10, [x20, #16]
    sbcs xzr, x4, x9
    sbcs xzr, x5, x10
    ldr x9, [x20, #32]
    sbcs xzr, x6, x9
    b.cc .Lacen_leaf16_eval5_red384_w48_95_keep
.Lacen_leaf16_eval5_red384_w48_95_subp:
    ldp x1, x9, [x20, #-96]
    subs x2, x2, x1
    sbcs x3, x3, x9
    ldp x1, x9, [x20, #-80]
    sbcs x4, x4, x1
    sbcs x5, x5, x9
    ldp x1, x9, [x20, #-64]
    sbcs x6, x6, x1
    sbcs x7, x7, x9
    b .Lacen_leaf16_eval5_red384_w48_95_keep
.Lacen_leaf16_eval5_red384_w48_95_addp:
    ldp x1, x9, [x20, #-96]
    adds x2, x2, x1
    adcs x3, x3, x9
    ldp x1, x9, [x20, #-80]
    adcs x4, x4, x1
    adcs x5, x5, x9
    ldp x1, x9, [x20, #-64]
    adcs x6, x6, x1
    adcs x7, x7, x9
.Lacen_leaf16_eval5_red384_w48_95_keep:
    add x0, x27, #256
    st64b x2, [x0]
    add x0, x24, #384
    sub x1, x29, #512
    ld64b x2, [x0]
    ld64b x10, [x1]
    adds x2, x2, x10
    adcs x3, x3, x11
    adcs x4, x4, x12
    adcs x5, x5, x13
    adcs x6, x6, x14
    adcs x7, x7, x15
    tbz x7, #63, .Lacen_leaf16_eval5_red384_w48_96_pos
    cmp x7, x30
    b.lt .Lacen_leaf16_eval5_red384_w48_96_addp
    b.gt .Lacen_leaf16_eval5_red384_w48_96_keep
    adr x0, .Llz_negH
    ldr x1, [x0, #0]
    subs xzr, x2, x1
    ldr x1, [x0, #8]
    sbcs xzr, x3, x1
    ldr x1, [x0, #16]
    sbcs xzr, x4, x1
    ldr x1, [x0, #24]
    sbcs xzr, x5, x1
    ldr x1, [x0, #32]
    sbcs xzr, x6, x1
    b.cc .Lacen_leaf16_eval5_red384_w48_96_addp
    b .Lacen_leaf16_eval5_red384_w48_96_keep
.Lacen_leaf16_eval5_red384_w48_96_pos:
    cmp x7, x21
    b.hi .Lacen_leaf16_eval5_red384_w48_96_subp
    b.lo .Lacen_leaf16_eval5_red384_w48_96_keep
    ldp x9, x10, [x20, #0]
    subs xzr, x2, x9
    sbcs xzr, x3, x10
    ldp x9, x10, [x20, #16]
    sbcs xzr, x4, x9
    sbcs xzr, x5, x10
    ldr x9, [x20, #32]
    sbcs xzr, x6, x9
    b.cc .Lacen_leaf16_eval5_red384_w48_96_keep
.Lacen_leaf16_eval5_red384_w48_96_subp:
    ldp x1, x9, [x20, #-96]
    subs x2, x2, x1
    sbcs x3, x3, x9
    ldp x1, x9, [x20, #-80]
    sbcs x4, x4, x1
    sbcs x5, x5, x9
    ldp x1, x9, [x20, #-64]
    sbcs x6, x6, x1
    sbcs x7, x7, x9
    b .Lacen_leaf16_eval5_red384_w48_96_keep
.Lacen_leaf16_eval5_red384_w48_96_addp:
    ldp x1, x9, [x20, #-96]
    adds x2, x2, x1
    adcs x3, x3, x9
    ldp x1, x9, [x20, #-80]
    adcs x4, x4, x1
    adcs x5, x5, x9
    ldp x1, x9, [x20, #-64]
    adcs x6, x6, x1
    adcs x7, x7, x9
.Lacen_leaf16_eval5_red384_w48_96_keep:
    sub x0, x29, #512
    st64b x2, [x0]
    add x0, x24, #512
    sub x1, x29, #384
    ld64b x2, [x0]
    ld64b x10, [x1]
    adds x2, x2, x10
    adcs x3, x3, x11
    adcs x4, x4, x12
    adcs x5, x5, x13
    adcs x6, x6, x14
    adcs x7, x7, x15
    tbz x7, #63, .Lacen_leaf16_eval5_red384_w48_97_pos
    cmp x7, x30
    b.lt .Lacen_leaf16_eval5_red384_w48_97_addp
    b.gt .Lacen_leaf16_eval5_red384_w48_97_keep
    adr x0, .Llz_negH
    ldr x1, [x0, #0]
    subs xzr, x2, x1
    ldr x1, [x0, #8]
    sbcs xzr, x3, x1
    ldr x1, [x0, #16]
    sbcs xzr, x4, x1
    ldr x1, [x0, #24]
    sbcs xzr, x5, x1
    ldr x1, [x0, #32]
    sbcs xzr, x6, x1
    b.cc .Lacen_leaf16_eval5_red384_w48_97_addp
    b .Lacen_leaf16_eval5_red384_w48_97_keep
.Lacen_leaf16_eval5_red384_w48_97_pos:
    cmp x7, x21
    b.hi .Lacen_leaf16_eval5_red384_w48_97_subp
    b.lo .Lacen_leaf16_eval5_red384_w48_97_keep
    ldp x9, x10, [x20, #0]
    subs xzr, x2, x9
    sbcs xzr, x3, x10
    ldp x9, x10, [x20, #16]
    sbcs xzr, x4, x9
    sbcs xzr, x5, x10
    ldr x9, [x20, #32]
    sbcs xzr, x6, x9
    b.cc .Lacen_leaf16_eval5_red384_w48_97_keep
.Lacen_leaf16_eval5_red384_w48_97_subp:
    ldp x1, x9, [x20, #-96]
    subs x2, x2, x1
    sbcs x3, x3, x9
    ldp x1, x9, [x20, #-80]
    sbcs x4, x4, x1
    sbcs x5, x5, x9
    ldp x1, x9, [x20, #-64]
    sbcs x6, x6, x1
    sbcs x7, x7, x9
    b .Lacen_leaf16_eval5_red384_w48_97_keep
.Lacen_leaf16_eval5_red384_w48_97_addp:
    ldp x1, x9, [x20, #-96]
    adds x2, x2, x1
    adcs x3, x3, x9
    ldp x1, x9, [x20, #-80]
    adcs x4, x4, x1
    adcs x5, x5, x9
    ldp x1, x9, [x20, #-64]
    adcs x6, x6, x1
    adcs x7, x7, x9
.Lacen_leaf16_eval5_red384_w48_97_keep:
    sub x0, x29, #384
    st64b x2, [x0]
    sub x0, x29, #256
    ld64b x2, [x0]
    ld64b x10, [x29]
    adds x2, x2, x10
    adcs x3, x3, x11
    adcs x4, x4, x12
    adcs x5, x5, x13
    adcs x6, x6, x14
    adcs x7, x7, x15
    tbz x7, #63, .Lacen_leaf16_eval5_red384_w48_98_pos
    cmp x7, x30
    b.lt .Lacen_leaf16_eval5_red384_w48_98_addp
    b.gt .Lacen_leaf16_eval5_red384_w48_98_keep
    adr x0, .Llz_negH
    ldr x1, [x0, #0]
    subs xzr, x2, x1
    ldr x1, [x0, #8]
    sbcs xzr, x3, x1
    ldr x1, [x0, #16]
    sbcs xzr, x4, x1
    ldr x1, [x0, #24]
    sbcs xzr, x5, x1
    ldr x1, [x0, #32]
    sbcs xzr, x6, x1
    b.cc .Lacen_leaf16_eval5_red384_w48_98_addp
    b .Lacen_leaf16_eval5_red384_w48_98_keep
.Lacen_leaf16_eval5_red384_w48_98_pos:
    cmp x7, x21
    b.hi .Lacen_leaf16_eval5_red384_w48_98_subp
    b.lo .Lacen_leaf16_eval5_red384_w48_98_keep
    ldp x9, x10, [x20, #0]
    subs xzr, x2, x9
    sbcs xzr, x3, x10
    ldp x9, x10, [x20, #16]
    sbcs xzr, x4, x9
    sbcs xzr, x5, x10
    ldr x9, [x20, #32]
    sbcs xzr, x6, x9
    b.cc .Lacen_leaf16_eval5_red384_w48_98_keep
.Lacen_leaf16_eval5_red384_w48_98_subp:
    ldp x1, x9, [x20, #-96]
    subs x2, x2, x1
    sbcs x3, x3, x9
    ldp x1, x9, [x20, #-80]
    sbcs x4, x4, x1
    sbcs x5, x5, x9
    ldp x1, x9, [x20, #-64]
    sbcs x6, x6, x1
    sbcs x7, x7, x9
    b .Lacen_leaf16_eval5_red384_w48_98_keep
.Lacen_leaf16_eval5_red384_w48_98_addp:
    ldp x1, x9, [x20, #-96]
    adds x2, x2, x1
    adcs x3, x3, x9
    ldp x1, x9, [x20, #-80]
    adcs x4, x4, x1
    adcs x5, x5, x9
    ldp x1, x9, [x20, #-64]
    adcs x6, x6, x1
    adcs x7, x7, x9
.Lacen_leaf16_eval5_red384_w48_98_keep:
    add x0, x24, #512
    st64b x2, [x0]
    sub x0, x29, #128
    add x1, x29, #128
    ld64b x2, [x0]
    ld64b x10, [x1]
    adds x2, x2, x10
    adcs x3, x3, x11
    adcs x4, x4, x12
    adcs x5, x5, x13
    adcs x6, x6, x14
    adcs x7, x7, x15
    tbz x7, #63, .Lacen_leaf16_eval5_red384_w48_99_pos
    cmp x7, x30
    b.lt .Lacen_leaf16_eval5_red384_w48_99_addp
    b.gt .Lacen_leaf16_eval5_red384_w48_99_keep
    adr x0, .Llz_negH
    ldr x1, [x0, #0]
    subs xzr, x2, x1
    ldr x1, [x0, #8]
    sbcs xzr, x3, x1
    ldr x1, [x0, #16]
    sbcs xzr, x4, x1
    ldr x1, [x0, #24]
    sbcs xzr, x5, x1
    ldr x1, [x0, #32]
    sbcs xzr, x6, x1
    b.cc .Lacen_leaf16_eval5_red384_w48_99_addp
    b .Lacen_leaf16_eval5_red384_w48_99_keep
.Lacen_leaf16_eval5_red384_w48_99_pos:
    cmp x7, x21
    b.hi .Lacen_leaf16_eval5_red384_w48_99_subp
    b.lo .Lacen_leaf16_eval5_red384_w48_99_keep
    ldp x9, x10, [x20, #0]
    subs xzr, x2, x9
    sbcs xzr, x3, x10
    ldp x9, x10, [x20, #16]
    sbcs xzr, x4, x9
    sbcs xzr, x5, x10
    ldr x9, [x20, #32]
    sbcs xzr, x6, x9
    b.cc .Lacen_leaf16_eval5_red384_w48_99_keep
.Lacen_leaf16_eval5_red384_w48_99_subp:
    ldp x1, x9, [x20, #-96]
    subs x2, x2, x1
    sbcs x3, x3, x9
    ldp x1, x9, [x20, #-80]
    sbcs x4, x4, x1
    sbcs x5, x5, x9
    ldp x1, x9, [x20, #-64]
    sbcs x6, x6, x1
    sbcs x7, x7, x9
    b .Lacen_leaf16_eval5_red384_w48_99_keep
.Lacen_leaf16_eval5_red384_w48_99_addp:
    ldp x1, x9, [x20, #-96]
    adds x2, x2, x1
    adcs x3, x3, x9
    ldp x1, x9, [x20, #-80]
    adcs x4, x4, x1
    adcs x5, x5, x9
    ldp x1, x9, [x20, #-64]
    adcs x6, x6, x1
    adcs x7, x7, x9
.Lacen_leaf16_eval5_red384_w48_99_keep:
    add x0, x24, #384
    st64b x2, [x0]
    sub x0, x27, #128
    add x1, x23, #128
    ld64b x10, [x0]
    ld64b x2, [x1]
    adds x10, x10, x2
    adcs x11, x11, x3
    adcs x12, x12, x4
    adcs x13, x13, x5
    adcs x14, x14, x6
    adcs x15, x15, x7
    add x0, x27, #384
    st64b x10, [x0]
    ld64b x10, [x27]
    ld64b x2, [x23]
    adds x10, x10, x2
    adcs x11, x11, x3
    adcs x12, x12, x4
    adcs x13, x13, x5
    adcs x14, x14, x6
    adcs x15, x15, x7
    add x0, x27, #512
    st64b x10, [x0]
    add x0, x27, #384
    add x1, x23, #256
    ld64b x10, [x0]
    ld64b x2, [x1]
    adds x10, x10, x2
    adcs x11, x11, x3
    adcs x12, x12, x4
    adcs x13, x13, x5
    adcs x14, x14, x6
    adcs x15, x15, x7
    sub x0, x28, #512
    st64b x10, [x0]
    add x0, x27, #512
    add x1, x23, #384
    ld64b x10, [x0]
    ld64b x2, [x1]
    adds x10, x10, x2
    adcs x11, x11, x3
    adcs x12, x12, x4
    adcs x13, x13, x5
    adcs x14, x14, x6
    adcs x15, x15, x7
    sub x0, x28, #384
    st64b x10, [x0]
    add x0, x27, #384
    add x1, x23, #256
    ld64b x10, [x0]
    ld64b x2, [x1]
    subs x10, x10, x2
    sbcs x11, x11, x3
    sbcs x12, x12, x4
    sbcs x13, x13, x5
    sbcs x14, x14, x6
    sbcs x15, x15, x7
    st64b x10, [x0]
    add x0, x27, #512
    add x1, x23, #384
    ld64b x10, [x0]
    ld64b x2, [x1]
    subs x10, x10, x2
    sbcs x11, x11, x3
    sbcs x12, x12, x4
    sbcs x13, x13, x5
    sbcs x14, x14, x6
    sbcs x15, x15, x7
    st64b x10, [x0]
    sub x16, x27, #128
    ld64b x0, [x16]
    add x16, x23, #128
    ld64b x8, [x16]
    subs x0, x0, x8
    sbcs x1, x1, x9
    sbcs x2, x2, x10
    sbcs x3, x3, x11
    sbcs x4, x4, x12
    sbcs x5, x5, x13
    add x16, x23, #384
    ld64b x8, [x16]
    subs x0, x0, x8
    sbcs x1, x1, x9
    sbcs x2, x2, x10
    sbcs x3, x3, x11
    sbcs x4, x4, x12
    sbcs x5, x5, x13
    st64b x0, [x16]
    ld64b x0, [x27]
    ld64b x8, [x23]
    subs x0, x0, x8
    sbcs x1, x1, x9
    sbcs x2, x2, x10
    sbcs x3, x3, x11
    sbcs x4, x4, x12
    sbcs x5, x5, x13
    add x16, x23, #256
    ld64b x8, [x16]
    adds x0, x0, x8
    adcs x1, x1, x9
    adcs x2, x2, x10
    adcs x3, x3, x11
    adcs x4, x4, x12
    adcs x5, x5, x13
    st64b x0, [x16]
    add x0, x27, #128
    add x1, x24, #512
    ld64b x10, [x0]
    ld64b x2, [x1]
    adds x10, x10, x2
    adcs x11, x11, x3
    adcs x12, x12, x4
    adcs x13, x13, x5
    adcs x14, x14, x6
    adcs x15, x15, x7
    sub x0, x28, #256
    st64b x10, [x0]
    add x0, x27, #256
    add x1, x24, #384
    ld64b x10, [x0]
    ld64b x2, [x1]
    adds x10, x10, x2
    adcs x11, x11, x3
    adcs x12, x12, x4
    adcs x13, x13, x5
    adcs x14, x14, x6
    adcs x15, x15, x7
    sub x0, x28, #128
    st64b x10, [x0]
    sub x0, x28, #256
    sub x1, x29, #512
    ld64b x10, [x0]
    ld64b x2, [x1]
    adds x10, x10, x2
    adcs x11, x11, x3
    adcs x12, x12, x4
    adcs x13, x13, x5
    adcs x14, x14, x6
    adcs x15, x15, x7
    st64b x10, [x28]
    sub x0, x28, #128
    sub x1, x29, #384
    ld64b x10, [x0]
    ld64b x2, [x1]
    adds x10, x10, x2
    adcs x11, x11, x3
    adcs x12, x12, x4
    adcs x13, x13, x5
    adcs x14, x14, x6
    adcs x15, x15, x7
    add x0, x28, #128
    st64b x10, [x0]
    sub x0, x28, #256
    sub x1, x29, #512
    ld64b x10, [x0]
    ld64b x2, [x1]
    subs x10, x10, x2
    sbcs x11, x11, x3
    sbcs x12, x12, x4
    sbcs x13, x13, x5
    sbcs x14, x14, x6
    sbcs x15, x15, x7
    st64b x10, [x0]
    sub x0, x28, #128
    sub x1, x29, #384
    ld64b x10, [x0]
    ld64b x2, [x1]
    subs x10, x10, x2
    sbcs x11, x11, x3
    sbcs x12, x12, x4
    sbcs x13, x13, x5
    sbcs x14, x14, x6
    sbcs x15, x15, x7
    st64b x10, [x0]
    add x16, x27, #128
    ld64b x0, [x16]
    add x16, x24, #512
    ld64b x8, [x16]
    subs x0, x0, x8
    sbcs x1, x1, x9
    sbcs x2, x2, x10
    sbcs x3, x3, x11
    sbcs x4, x4, x12
    sbcs x5, x5, x13
    sub x16, x29, #384
    ld64b x8, [x16]
    subs x0, x0, x8
    sbcs x1, x1, x9
    sbcs x2, x2, x10
    sbcs x3, x3, x11
    sbcs x4, x4, x12
    sbcs x5, x5, x13
    st64b x0, [x16]
    add x16, x27, #256
    ld64b x0, [x16]
    add x16, x24, #384
    ld64b x8, [x16]
    subs x0, x0, x8
    sbcs x1, x1, x9
    sbcs x2, x2, x10
    sbcs x3, x3, x11
    sbcs x4, x4, x12
    sbcs x5, x5, x13
    sub x16, x29, #512
    ld64b x8, [x16]
    adds x0, x0, x8
    adcs x1, x1, x9
    adcs x2, x2, x10
    adcs x3, x3, x11
    adcs x4, x4, x12
    adcs x5, x5, x13
    st64b x0, [x16]
    add x0, x28, #256
    sub x19, x23, #512
    sub x22, x23, #384
    sub x20, x24, #128
    ld64b x2, [x19]
    ldp x1, x9, [x22, #0]
    adds x2, x2, x1
    adcs x3, x3, x9
    ldp x1, x9, [x22, #16]
    adcs x4, x4, x1
    adcs x5, x5, x9
    ldp x1, x9, [x22, #32]
    adcs x6, x6, x1
    adcs x7, x7, x9
    extr x7, x7, x6, #62
    extr x6, x6, x5, #62
    extr x5, x5, x4, #62
    extr x4, x4, x3, #62
    extr x3, x3, x2, #62
    lsl x2, x2, #2
    ld64b x10, [x20]
    mul x1, x2, x10
    umulh x8, x2, x10
    mul x17, x2, x11
    adds x8, x8, x17
    umulh x17, x2, x11
    adcs x9, x17, xzr
    cset x16, cs
    mul x17, x3, x10
    adds x8, x8, x17
    umulh x17, x3, x10
    adcs x9, x9, x17
    adc x16, x16, xzr
    stp x1, x8, [x0, #0]
    mul x17, x2, x12
    adds x9, x9, x17
    umulh x17, x2, x12
    adcs x16, x16, x17
    cset x8, cs
    mul x17, x3, x11
    adds x9, x9, x17
    umulh x17, x3, x11
    adcs x16, x16, x17
    adc x8, x8, xzr
    mul x17, x4, x10
    adds x9, x9, x17
    umulh x17, x4, x10
    adcs x16, x16, x17
    adc x8, x8, xzr
    mul x17, x2, x13
    adds x16, x16, x17
    umulh x17, x2, x13
    adcs x8, x8, x17
    cset x1, cs
    mul x17, x3, x12
    adds x16, x16, x17
    umulh x17, x3, x12
    adcs x8, x8, x17
    adc x1, x1, xzr
    mul x17, x4, x11
    adds x16, x16, x17
    umulh x17, x4, x11
    adcs x8, x8, x17
    adc x1, x1, xzr
    mul x17, x5, x10
    adds x16, x16, x17
    umulh x17, x5, x10
    adcs x8, x8, x17
    adc x1, x1, xzr
    stp x9, x16, [x0, #16]
    mul x17, x2, x14
    adds x8, x8, x17
    umulh x17, x2, x14
    adcs x1, x1, x17
    cset x16, cs
    mul x17, x3, x13
    adds x8, x8, x17
    umulh x17, x3, x13
    adcs x1, x1, x17
    adc x16, x16, xzr
    mul x17, x4, x12
    adds x8, x8, x17
    umulh x17, x4, x12
    adcs x1, x1, x17
    adc x16, x16, xzr
    mul x17, x5, x11
    adds x8, x8, x17
    umulh x17, x5, x11
    adcs x1, x1, x17
    adc x16, x16, xzr
    mul x17, x6, x10
    adds x8, x8, x17
    umulh x17, x6, x10
    adcs x1, x1, x17
    adc x16, x16, xzr
    mul x17, x2, x15
    adds x1, x1, x17
    umulh x17, x2, x15
    adcs x16, x16, x17
    cset x9, cs
    mul x17, x3, x14
    adds x1, x1, x17
    umulh x17, x3, x14
    adcs x16, x16, x17
    adc x9, x9, xzr
    mul x17, x4, x13
    adds x1, x1, x17
    umulh x17, x4, x13
    adcs x16, x16, x17
    adc x9, x9, xzr
    mul x17, x5, x12
    adds x1, x1, x17
    umulh x17, x5, x12
    adcs x16, x16, x17
    adc x9, x9, xzr
    mul x17, x6, x11
    adds x1, x1, x17
    umulh x17, x6, x11
    adcs x16, x16, x17
    adc x9, x9, xzr
    mul x17, x7, x10
    adds x1, x1, x17
    umulh x17, x7, x10
    adcs x16, x16, x17
    adc x9, x9, xzr
    stp x8, x1, [x0, #32]
    mul x17, x3, x15
    adds x16, x16, x17
    umulh x17, x3, x15
    adcs x9, x9, x17
    cset x1, cs
    mul x17, x4, x14
    adds x16, x16, x17
    umulh x17, x4, x14
    adcs x9, x9, x17
    adc x1, x1, xzr
    mul x17, x5, x13
    adds x16, x16, x17
    umulh x17, x5, x13
    adcs x9, x9, x17
    adc x1, x1, xzr
    mul x17, x6, x12
    adds x16, x16, x17
    umulh x17, x6, x12
    adcs x9, x9, x17
    adc x1, x1, xzr
    mul x17, x7, x11
    adds x16, x16, x17
    umulh x17, x7, x11
    adcs x9, x9, x17
    adc x1, x1, xzr
    mul x17, x4, x15
    adds x9, x9, x17
    umulh x17, x4, x15
    adcs x1, x1, x17
    cset x8, cs
    mul x17, x5, x14
    adds x9, x9, x17
    umulh x17, x5, x14
    adcs x1, x1, x17
    adc x8, x8, xzr
    mul x17, x6, x13
    adds x9, x9, x17
    umulh x17, x6, x13
    adcs x1, x1, x17
    adc x8, x8, xzr
    mul x17, x7, x12
    adds x9, x9, x17
    umulh x17, x7, x12
    adcs x1, x1, x17
    adc x8, x8, xzr
    stp x16, x9, [x0, #48]
    mul x17, x5, x15
    adds x1, x1, x17
    umulh x17, x5, x15
    adcs x8, x8, x17
    cset x9, cs
    mul x17, x6, x14
    adds x1, x1, x17
    umulh x17, x6, x14
    adcs x8, x8, x17
    adc x9, x9, xzr
    mul x17, x7, x13
    adds x1, x1, x17
    umulh x17, x7, x13
    adcs x8, x8, x17
    adc x9, x9, xzr
    mul x17, x6, x15
    adds x8, x8, x17
    umulh x17, x6, x15
    adcs x9, x9, x17
    cset x16, cs
    mul x17, x7, x14
    adds x8, x8, x17
    umulh x17, x7, x14
    adcs x9, x9, x17
    adc x16, x16, xzr
    mul x17, x7, x15
    adds x9, x9, x17
    umulh x17, x7, x15
    adcs x16, x16, x17
    tbz x7, #63, .Lmflex_inl_123_chkb
    tbz x15, #63, .Lmflex_inl_123_onlya
    adds x2, x2, x10
    adcs x3, x3, x11
    adcs x4, x4, x12
    adcs x5, x5, x13
    adcs x6, x6, x14
    adcs x7, x7, x15
    ldp x10, x11, [x0, #48]
    subs x10, x10, x2
    sbcs x11, x11, x3
    stp x10, x11, [x0, #48]
    sbcs x1, x1, x4
    sbcs x8, x8, x5
    sbcs x9, x9, x6
    sbcs x16, x16, x7
    b .Lmflex_inl_123_done
.Lmflex_inl_123_chkb:
    tbz x15, #63, .Lmflex_inl_123_done
    ldp x10, x11, [x0, #48]
    subs x10, x10, x2
    sbcs x11, x11, x3
    stp x10, x11, [x0, #48]
    sbcs x1, x1, x4
    sbcs x8, x8, x5
    sbcs x9, x9, x6
    sbcs x16, x16, x7
    b .Lmflex_inl_123_done
.Lmflex_inl_123_onlya:
    ldp x2, x3, [x0, #48]
    subs x2, x2, x10
    sbcs x3, x3, x11
    stp x2, x3, [x0, #48]
    sbcs x1, x1, x12
    sbcs x8, x8, x13
    sbcs x9, x9, x14
    sbcs x16, x16, x15
    b .Lmflex_inl_123_done
.Lmflex_inl_123_done:
    stp x1, x8, [x0, #64]
    stp x9, x16, [x0, #80]
    sub x0, x23, #384
    mov x21, x24
    ld64b x2, [x22]
    extr x7, x7, x6, #62
    extr x6, x6, x5, #62
    extr x5, x5, x4, #62
    extr x4, x4, x3, #62
    extr x3, x3, x2, #62
    lsl x2, x2, #2
    ld64b x10, [x20]
    ldp x8, x9, [x21, #0]
    adds x10, x10, x8
    adcs x11, x11, x9
    ldp x8, x9, [x21, #16]
    adcs x12, x12, x8
    adcs x13, x13, x9
    ldp x8, x9, [x21, #32]
    adcs x14, x14, x8
    adcs x15, x15, x9
    mul x1, x2, x10
    umulh x8, x2, x10
    mul x17, x2, x11
    adds x8, x8, x17
    umulh x17, x2, x11
    adcs x9, x17, xzr
    cset x16, cs
    mul x17, x3, x10
    adds x8, x8, x17
    umulh x17, x3, x10
    adcs x9, x9, x17
    adc x16, x16, xzr
    stp x1, x8, [x0, #0]
    mul x17, x2, x12
    adds x9, x9, x17
    umulh x17, x2, x12
    adcs x16, x16, x17
    cset x8, cs
    mul x17, x3, x11
    adds x9, x9, x17
    umulh x17, x3, x11
    adcs x16, x16, x17
    adc x8, x8, xzr
    mul x17, x4, x10
    adds x9, x9, x17
    umulh x17, x4, x10
    adcs x16, x16, x17
    adc x8, x8, xzr
    mul x17, x2, x13
    adds x16, x16, x17
    umulh x17, x2, x13
    adcs x8, x8, x17
    cset x1, cs
    mul x17, x3, x12
    adds x16, x16, x17
    umulh x17, x3, x12
    adcs x8, x8, x17
    adc x1, x1, xzr
    mul x17, x4, x11
    adds x16, x16, x17
    umulh x17, x4, x11
    adcs x8, x8, x17
    adc x1, x1, xzr
    mul x17, x5, x10
    adds x16, x16, x17
    umulh x17, x5, x10
    adcs x8, x8, x17
    adc x1, x1, xzr
    stp x9, x16, [x0, #16]
    mul x17, x2, x14
    adds x8, x8, x17
    umulh x17, x2, x14
    adcs x1, x1, x17
    cset x16, cs
    mul x17, x3, x13
    adds x8, x8, x17
    umulh x17, x3, x13
    adcs x1, x1, x17
    adc x16, x16, xzr
    mul x17, x4, x12
    adds x8, x8, x17
    umulh x17, x4, x12
    adcs x1, x1, x17
    adc x16, x16, xzr
    mul x17, x5, x11
    adds x8, x8, x17
    umulh x17, x5, x11
    adcs x1, x1, x17
    adc x16, x16, xzr
    mul x17, x6, x10
    adds x8, x8, x17
    umulh x17, x6, x10
    adcs x1, x1, x17
    adc x16, x16, xzr
    mul x17, x2, x15
    adds x1, x1, x17
    umulh x17, x2, x15
    adcs x16, x16, x17
    cset x9, cs
    mul x17, x3, x14
    adds x1, x1, x17
    umulh x17, x3, x14
    adcs x16, x16, x17
    adc x9, x9, xzr
    mul x17, x4, x13
    adds x1, x1, x17
    umulh x17, x4, x13
    adcs x16, x16, x17
    adc x9, x9, xzr
    mul x17, x5, x12
    adds x1, x1, x17
    umulh x17, x5, x12
    adcs x16, x16, x17
    adc x9, x9, xzr
    mul x17, x6, x11
    adds x1, x1, x17
    umulh x17, x6, x11
    adcs x16, x16, x17
    adc x9, x9, xzr
    mul x17, x7, x10
    adds x1, x1, x17
    umulh x17, x7, x10
    adcs x16, x16, x17
    adc x9, x9, xzr
    stp x8, x1, [x0, #32]
    mul x17, x3, x15
    adds x16, x16, x17
    umulh x17, x3, x15
    adcs x9, x9, x17
    cset x1, cs
    mul x17, x4, x14
    adds x16, x16, x17
    umulh x17, x4, x14
    adcs x9, x9, x17
    adc x1, x1, xzr
    mul x17, x5, x13
    adds x16, x16, x17
    umulh x17, x5, x13
    adcs x9, x9, x17
    adc x1, x1, xzr
    mul x17, x6, x12
    adds x16, x16, x17
    umulh x17, x6, x12
    adcs x9, x9, x17
    adc x1, x1, xzr
    mul x17, x7, x11
    adds x16, x16, x17
    umulh x17, x7, x11
    adcs x9, x9, x17
    adc x1, x1, xzr
    mul x17, x4, x15
    adds x9, x9, x17
    umulh x17, x4, x15
    adcs x1, x1, x17
    cset x8, cs
    mul x17, x5, x14
    adds x9, x9, x17
    umulh x17, x5, x14
    adcs x1, x1, x17
    adc x8, x8, xzr
    mul x17, x6, x13
    adds x9, x9, x17
    umulh x17, x6, x13
    adcs x1, x1, x17
    adc x8, x8, xzr
    mul x17, x7, x12
    adds x9, x9, x17
    umulh x17, x7, x12
    adcs x1, x1, x17
    adc x8, x8, xzr
    stp x16, x9, [x0, #48]
    mul x17, x5, x15
    adds x1, x1, x17
    umulh x17, x5, x15
    adcs x8, x8, x17
    cset x9, cs
    mul x17, x6, x14
    adds x1, x1, x17
    umulh x17, x6, x14
    adcs x8, x8, x17
    adc x9, x9, xzr
    mul x17, x7, x13
    adds x1, x1, x17
    umulh x17, x7, x13
    adcs x8, x8, x17
    adc x9, x9, xzr
    mul x17, x6, x15
    adds x8, x8, x17
    umulh x17, x6, x15
    adcs x9, x9, x17
    cset x16, cs
    mul x17, x7, x14
    adds x8, x8, x17
    umulh x17, x7, x14
    adcs x9, x9, x17
    adc x16, x16, xzr
    mul x17, x7, x15
    adds x9, x9, x17
    umulh x17, x7, x15
    adcs x16, x16, x17
    tbz x7, #63, .Lmflex_inl_124_chkb
    tbz x15, #63, .Lmflex_inl_124_onlya
    adds x2, x2, x10
    adcs x3, x3, x11
    adcs x4, x4, x12
    adcs x5, x5, x13
    adcs x6, x6, x14
    adcs x7, x7, x15
    ldp x10, x11, [x0, #48]
    subs x10, x10, x2
    sbcs x11, x11, x3
    stp x10, x11, [x0, #48]
    sbcs x1, x1, x4
    sbcs x8, x8, x5
    sbcs x9, x9, x6
    sbcs x16, x16, x7
    b .Lmflex_inl_124_done
.Lmflex_inl_124_chkb:
    tbz x15, #63, .Lmflex_inl_124_done
    ldp x10, x11, [x0, #48]
    subs x10, x10, x2
    sbcs x11, x11, x3
    stp x10, x11, [x0, #48]
    sbcs x1, x1, x4
    sbcs x8, x8, x5
    sbcs x9, x9, x6
    sbcs x16, x16, x7
    b .Lmflex_inl_124_done
.Lmflex_inl_124_onlya:
    ldp x2, x3, [x0, #48]
    subs x2, x2, x10
    sbcs x3, x3, x11
    stp x2, x3, [x0, #48]
    sbcs x1, x1, x12
    sbcs x8, x8, x13
    sbcs x9, x9, x14
    sbcs x16, x16, x15
    b .Lmflex_inl_124_done
.Lmflex_inl_124_done:
    stp x1, x8, [x0, #64]
    stp x9, x16, [x0, #80]
    mov x0, x24
    ld64b x2, [x19]
    extr x7, x7, x6, #62
    extr x6, x6, x5, #62
    extr x5, x5, x4, #62
    extr x4, x4, x3, #62
    extr x3, x3, x2, #62
    lsl x2, x2, #2
    ld64b x10, [x20]
    ldp x8, x9, [x21, #0]
    subs x10, x10, x8
    sbcs x11, x11, x9
    ldp x8, x9, [x21, #16]
    sbcs x12, x12, x8
    sbcs x13, x13, x9
    ldp x8, x9, [x21, #32]
    sbcs x14, x14, x8
    sbcs x15, x15, x9
    mul x1, x2, x10
    umulh x8, x2, x10
    mul x17, x2, x11
    adds x8, x8, x17
    umulh x17, x2, x11
    adcs x9, x17, xzr
    cset x16, cs
    mul x17, x3, x10
    adds x8, x8, x17
    umulh x17, x3, x10
    adcs x9, x9, x17
    adc x16, x16, xzr
    stp x1, x8, [x0, #0]
    mul x17, x2, x12
    adds x9, x9, x17
    umulh x17, x2, x12
    adcs x16, x16, x17
    cset x8, cs
    mul x17, x3, x11
    adds x9, x9, x17
    umulh x17, x3, x11
    adcs x16, x16, x17
    adc x8, x8, xzr
    mul x17, x4, x10
    adds x9, x9, x17
    umulh x17, x4, x10
    adcs x16, x16, x17
    adc x8, x8, xzr
    mul x17, x2, x13
    adds x16, x16, x17
    umulh x17, x2, x13
    adcs x8, x8, x17
    cset x1, cs
    mul x17, x3, x12
    adds x16, x16, x17
    umulh x17, x3, x12
    adcs x8, x8, x17
    adc x1, x1, xzr
    mul x17, x4, x11
    adds x16, x16, x17
    umulh x17, x4, x11
    adcs x8, x8, x17
    adc x1, x1, xzr
    mul x17, x5, x10
    adds x16, x16, x17
    umulh x17, x5, x10
    adcs x8, x8, x17
    adc x1, x1, xzr
    stp x9, x16, [x0, #16]
    mul x17, x2, x14
    adds x8, x8, x17
    umulh x17, x2, x14
    adcs x1, x1, x17
    cset x16, cs
    mul x17, x3, x13
    adds x8, x8, x17
    umulh x17, x3, x13
    adcs x1, x1, x17
    adc x16, x16, xzr
    mul x17, x4, x12
    adds x8, x8, x17
    umulh x17, x4, x12
    adcs x1, x1, x17
    adc x16, x16, xzr
    mul x17, x5, x11
    adds x8, x8, x17
    umulh x17, x5, x11
    adcs x1, x1, x17
    adc x16, x16, xzr
    mul x17, x6, x10
    adds x8, x8, x17
    umulh x17, x6, x10
    adcs x1, x1, x17
    adc x16, x16, xzr
    mul x17, x2, x15
    adds x1, x1, x17
    umulh x17, x2, x15
    adcs x16, x16, x17
    cset x9, cs
    mul x17, x3, x14
    adds x1, x1, x17
    umulh x17, x3, x14
    adcs x16, x16, x17
    adc x9, x9, xzr
    mul x17, x4, x13
    adds x1, x1, x17
    umulh x17, x4, x13
    adcs x16, x16, x17
    adc x9, x9, xzr
    mul x17, x5, x12
    adds x1, x1, x17
    umulh x17, x5, x12
    adcs x16, x16, x17
    adc x9, x9, xzr
    mul x17, x6, x11
    adds x1, x1, x17
    umulh x17, x6, x11
    adcs x16, x16, x17
    adc x9, x9, xzr
    mul x17, x7, x10
    adds x1, x1, x17
    umulh x17, x7, x10
    adcs x16, x16, x17
    adc x9, x9, xzr
    stp x8, x1, [x0, #32]
    mul x17, x3, x15
    adds x16, x16, x17
    umulh x17, x3, x15
    adcs x9, x9, x17
    cset x1, cs
    mul x17, x4, x14
    adds x16, x16, x17
    umulh x17, x4, x14
    adcs x9, x9, x17
    adc x1, x1, xzr
    mul x17, x5, x13
    adds x16, x16, x17
    umulh x17, x5, x13
    adcs x9, x9, x17
    adc x1, x1, xzr
    mul x17, x6, x12
    adds x16, x16, x17
    umulh x17, x6, x12
    adcs x9, x9, x17
    adc x1, x1, xzr
    mul x17, x7, x11
    adds x16, x16, x17
    umulh x17, x7, x11
    adcs x9, x9, x17
    adc x1, x1, xzr
    mul x17, x4, x15
    adds x9, x9, x17
    umulh x17, x4, x15
    adcs x1, x1, x17
    cset x8, cs
    mul x17, x5, x14
    adds x9, x9, x17
    umulh x17, x5, x14
    adcs x1, x1, x17
    adc x8, x8, xzr
    mul x17, x6, x13
    adds x9, x9, x17
    umulh x17, x6, x13
    adcs x1, x1, x17
    adc x8, x8, xzr
    mul x17, x7, x12
    adds x9, x9, x17
    umulh x17, x7, x12
    adcs x1, x1, x17
    adc x8, x8, xzr
    stp x16, x9, [x0, #48]
    mul x17, x5, x15
    adds x1, x1, x17
    umulh x17, x5, x15
    adcs x8, x8, x17
    cset x9, cs
    mul x17, x6, x14
    adds x1, x1, x17
    umulh x17, x6, x14
    adcs x8, x8, x17
    adc x9, x9, xzr
    mul x17, x7, x13
    adds x1, x1, x17
    umulh x17, x7, x13
    adcs x8, x8, x17
    adc x9, x9, xzr
    mul x17, x6, x15
    adds x8, x8, x17
    umulh x17, x6, x15
    adcs x9, x9, x17
    cset x16, cs
    mul x17, x7, x14
    adds x8, x8, x17
    umulh x17, x7, x14
    adcs x9, x9, x17
    adc x16, x16, xzr
    mul x17, x7, x15
    adds x9, x9, x17
    umulh x17, x7, x15
    adcs x16, x16, x17
    tbz x7, #63, .Lmflex_inl_125_chkb
    tbz x15, #63, .Lmflex_inl_125_onlya
    adds x2, x2, x10
    adcs x3, x3, x11
    adcs x4, x4, x12
    adcs x5, x5, x13
    adcs x6, x6, x14
    adcs x7, x7, x15
    ldp x10, x11, [x0, #48]
    subs x10, x10, x2
    sbcs x11, x11, x3
    stp x10, x11, [x0, #48]
    sbcs x1, x1, x4
    sbcs x8, x8, x5
    sbcs x9, x9, x6
    sbcs x16, x16, x7
    b .Lmflex_inl_125_done
.Lmflex_inl_125_chkb:
    tbz x15, #63, .Lmflex_inl_125_done
    ldp x10, x11, [x0, #48]
    subs x10, x10, x2
    sbcs x11, x11, x3
    stp x10, x11, [x0, #48]
    sbcs x1, x1, x4
    sbcs x8, x8, x5
    sbcs x9, x9, x6
    sbcs x16, x16, x7
    b .Lmflex_inl_125_done
.Lmflex_inl_125_onlya:
    ldp x2, x3, [x0, #48]
    subs x2, x2, x10
    sbcs x3, x3, x11
    stp x2, x3, [x0, #48]
    sbcs x1, x1, x12
    sbcs x8, x8, x13
    sbcs x9, x9, x14
    sbcs x16, x16, x15
    b .Lmflex_inl_125_done
.Lmflex_inl_125_done:
    stp x1, x8, [x0, #64]
    stp x9, x16, [x0, #80]
    sub x0, x24, #128
    add x19, x29, #512
    sub x22, x25, #512
    add x20, x25, #128
    ld64b x2, [x19]
    ldp x1, x9, [x22, #0]
    adds x2, x2, x1
    adcs x3, x3, x9
    ldp x1, x9, [x22, #16]
    adcs x4, x4, x1
    adcs x5, x5, x9
    ldp x1, x9, [x22, #32]
    adcs x6, x6, x1
    adcs x7, x7, x9
    ld64b x10, [x20]
    mul x1, x2, x10
    umulh x8, x2, x10
