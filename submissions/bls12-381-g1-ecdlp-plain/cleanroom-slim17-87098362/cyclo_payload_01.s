.text
.arch armv8.7-a+ls64
// production x18-free cyclo17-shave W48 entrypoint + c17 helpers
.global cyclo16_sqr_w48
.type cyclo16_sqr_w48, %function
cyclo16_sqr_w48:
    mov x9, sp
    sub sp, sp, #3136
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
    mov x24, x0
    mov x25, x1
    mov x26, x2
    add x27, sp, #640
    add x28, sp, #1792
    add x29, sp, #2944
    add x2, x25, #432
    ldp x3, x4, [x25, #384]
    ldp x5, x6, [x25, #400]
    ldp x7, x8, [x25, #416]
    ldp x9, x10, [x2, #0]
    subs x3, x3, x9
    sbcs x4, x4, x10
    ldp x9, x10, [x2, #16]
    sbcs x5, x5, x9
    sbcs x6, x6, x10
    ldp x9, x10, [x2, #32]
    sbcs x7, x7, x9
    sbcs x8, x8, x10
    stp x3, x4, [x27, #-512]
    stp x5, x6, [x27, #-496]
    stp x7, x8, [x27, #-480]
    add x2, x25, #432
    ldp x3, x4, [x25, #384]
    ldp x5, x6, [x25, #400]
    ldp x7, x8, [x25, #416]
    ldp x9, x10, [x2, #0]
    adds x3, x3, x9
    adcs x4, x4, x10
    ldp x9, x10, [x2, #16]
    adcs x5, x5, x9
    adcs x6, x6, x10
    ldp x9, x10, [x2, #32]
    adcs x7, x7, x9
    adcs x8, x8, x10
    stp x3, x4, [x27, #-384]
    stp x5, x6, [x27, #-368]
    stp x7, x8, [x27, #-352]
    ldp x3, x4, [x25, #192]
    ldp x5, x6, [x25, #208]
    ldp x7, x8, [x25, #224]
    ldp x9, x10, [x25, #240]
    subs x3, x3, x9
    sbcs x4, x4, x10
    ldp x9, x10, [x25, #256]
    sbcs x5, x5, x9
    sbcs x6, x6, x10
    ldp x9, x10, [x25, #272]
    sbcs x7, x7, x9
    sbcs x8, x8, x10
    stp x3, x4, [x27, #-256]
    stp x5, x6, [x27, #-240]
    stp x7, x8, [x27, #-224]
    ldp x3, x4, [x25, #192]
    ldp x5, x6, [x25, #208]
    ldp x7, x8, [x25, #224]
    ldp x9, x10, [x25, #240]
    adds x3, x3, x9
    adcs x4, x4, x10
    ldp x9, x10, [x25, #256]
    adcs x5, x5, x9
    adcs x6, x6, x10
    ldp x9, x10, [x25, #272]
    adcs x7, x7, x9
    adcs x8, x8, x10
    stp x3, x4, [x27, #-128]
    stp x5, x6, [x27, #-112]
    stp x7, x8, [x27, #-96]
    add x1, x25, #480
    add x2, x25, #528
    ldp x3, x4, [x1, #0]
    ldp x5, x6, [x1, #16]
    ldp x7, x8, [x1, #32]
    ldp x9, x10, [x2, #0]
    subs x3, x3, x9
    sbcs x4, x4, x10
    ldp x9, x10, [x2, #16]
    sbcs x5, x5, x9
    sbcs x6, x6, x10
    ldp x9, x10, [x2, #32]
    sbcs x7, x7, x9
    sbcs x8, x8, x10
    stp x3, x4, [x27, #0]
    stp x5, x6, [x27, #16]
    stp x7, x8, [x27, #32]
    add x1, x25, #480
    add x2, x25, #528
    ldp x3, x4, [x1, #0]
    ldp x5, x6, [x1, #16]
    ldp x7, x8, [x1, #32]
    ldp x9, x10, [x2, #0]
    adds x3, x3, x9
    adcs x4, x4, x10
    ldp x9, x10, [x2, #16]
    adcs x5, x5, x9
    adcs x6, x6, x10
    ldp x9, x10, [x2, #32]
    adcs x7, x7, x9
    adcs x8, x8, x10
    stp x3, x4, [x27, #128]
    stp x5, x6, [x27, #144]
    stp x7, x8, [x27, #160]
    add x0, x27, #512
    mov x1, x25
    add x2, x25, #48
    mov x3, x25
    add x4, x25, #48
    bl lz_l6_mul12_c17_sa
    add x0, x27, #384
    mov x1, x25
    add x2, x25, #48
    bl lz_l6_mul12_c17
    ldp x3, x4, [x27, #384]
    ldp x5, x6, [x27, #400]
    ldp x7, x8, [x27, #416]
    ldp x9, x10, [x27, #432]
    ldp x11, x12, [x27, #448]
    ldp x13, x14, [x27, #464]
    extr x14, x14, x13, #63
    extr x13, x13, x12, #63
    extr x12, x12, x11, #63
    extr x11, x11, x10, #63
    extr x10, x10, x9, #63
    extr x9, x9, x8, #63
    extr x8, x8, x7, #63
    extr x7, x7, x6, #63
    extr x6, x6, x5, #63
    extr x5, x5, x4, #63
    extr x4, x4, x3, #63
    lsl x3, x3, #1
    stp x3, x4, [x27, #256]
    stp x5, x6, [x27, #272]
    stp x7, x8, [x27, #288]
    stp x9, x10, [x27, #304]
    stp x11, x12, [x27, #320]
    stp x13, x14, [x27, #336]
    sub x0, x28, #384
    add x1, x25, #288
    add x2, x25, #336
    add x3, x25, #288
    add x4, x25, #336
    bl lz_l6_mul12_c17_sa
    sub x0, x28, #512
    add x1, x25, #288
    add x2, x25, #336
    bl lz_l6_mul12_c17
    ldp x3, x4, [x28, #-512]
    ldp x5, x6, [x28, #-496]
    ldp x7, x8, [x28, #-480]
    ldp x9, x10, [x28, #-464]
    ldp x11, x12, [x28, #-448]
    ldp x13, x14, [x28, #-432]
    extr x14, x14, x13, #63
    extr x13, x13, x12, #63
    extr x12, x12, x11, #63
    extr x11, x11, x10, #63
    extr x10, x10, x9, #63
    extr x9, x9, x8, #63
    extr x8, x8, x7, #63
    extr x7, x7, x6, #63
    extr x6, x6, x5, #63
    extr x5, x5, x4, #63
    extr x4, x4, x3, #63
    lsl x3, x3, #1
    stp x3, x4, [x27, #384]
    stp x5, x6, [x27, #400]
    stp x7, x8, [x27, #416]
    stp x9, x10, [x27, #432]
    stp x11, x12, [x27, #448]
    stp x13, x14, [x27, #464]
    ldp x3, x4, [x25, #0]
    ldp x5, x6, [x25, #16]
    ldp x7, x8, [x25, #32]
    ldp x9, x10, [x25, #288]
    adds x3, x3, x9
    adcs x4, x4, x10
    ldp x9, x10, [x25, #304]
    adcs x5, x5, x9
    adcs x6, x6, x10
    ldp x9, x10, [x25, #320]
    adcs x7, x7, x9
    adcs x8, x8, x10
    stp x3, x4, [x28, #-512]
    stp x5, x6, [x28, #-496]
    stp x7, x8, [x28, #-480]
    ldp x3, x4, [x25, #48]
    ldp x5, x6, [x25, #64]
    ldp x7, x8, [x25, #80]
    ldp x9, x10, [x25, #336]
    adds x3, x3, x9
    adcs x4, x4, x10
    ldp x9, x10, [x25, #352]
    adcs x5, x5, x9
    adcs x6, x6, x10
    ldp x9, x10, [x25, #368]
    adcs x7, x7, x9
    adcs x8, x8, x10
    stp x3, x4, [x28, #-256]
    stp x5, x6, [x28, #-240]
    stp x7, x8, [x28, #-224]
    add x0, x28, #128
    sub x1, x28, #512
    sub x2, x28, #256
    sub x3, x28, #512
    sub x4, x28, #256
    bl lz_l6_mul12_c17_sa_ls64
    mov x0, x28
    sub x1, x28, #512
    sub x2, x28, #256
    bl lz_l6_mul12_c17_ls64
    add x1, x27, #512
    ldp x3, x4, [x1, #0]
    ldp x5, x6, [x1, #16]
    ldp x7, x8, [x1, #32]
    ldp x9, x10, [x1, #48]
    ldp x11, x12, [x1, #64]
    ldp x13, x14, [x1, #80]
    add x0, x28, #-384
    ldp x16, x17, [x0, #0]
    ldp x19, x20, [x0, #16]
    ldp x21, x15, [x0, #32]
    ldp x23, x2, [x0, #48]
    adds x3, x3, x16
    adcs x4, x4, x17
    adcs x5, x5, x19
    adcs x6, x6, x20
    adcs x7, x7, x21
    adcs x8, x8, x15
    adcs x9, x9, x23
    adcs x10, x10, x2
    ldp x16, x17, [x0, #64]
    adcs x11, x11, x16
    adcs x12, x12, x17
    ldp x16, x17, [x0, #80]
    adcs x13, x13, x16
    adcs x14, x14, x17
    add x0, x27, #384
    ldp x16, x17, [x0, #0]
    ldp x19, x20, [x0, #16]
    ldp x21, x15, [x0, #32]
    ldp x23, x2, [x0, #48]
    subs x3, x3, x16
    sbcs x4, x4, x17
    sbcs x5, x5, x19
    sbcs x6, x6, x20
    sbcs x7, x7, x21
    sbcs x8, x8, x15
    sbcs x9, x9, x23
    sbcs x10, x10, x2
    ldp x16, x17, [x0, #64]
    sbcs x11, x11, x16
    sbcs x12, x12, x17
    ldp x16, x17, [x0, #80]
    sbcs x13, x13, x16
    sbcs x14, x14, x17
    stp x3, x4, [x28, #-256]
    stp x5, x6, [x28, #-240]
    stp x7, x8, [x28, #-224]
    stp x9, x10, [x28, #-208]
    stp x11, x12, [x28, #-192]
    stp x13, x14, [x28, #-176]
    ldp x3, x4, [x27, #256]
    ldp x5, x6, [x27, #272]
    ldp x7, x8, [x27, #288]
    ldp x9, x10, [x27, #304]
    ldp x11, x12, [x27, #320]
    ldp x13, x14, [x27, #336]
    add x0, x28, #-384
    ldp x16, x17, [x0, #0]
    ldp x19, x20, [x0, #16]
    ldp x21, x15, [x0, #32]
    ldp x23, x2, [x0, #48]
    adds x3, x3, x16
    adcs x4, x4, x17
    adcs x5, x5, x19
    adcs x6, x6, x20
    adcs x7, x7, x21
    adcs x8, x8, x15
    adcs x9, x9, x23
    adcs x10, x10, x2
    ldp x16, x17, [x0, #64]
    adcs x11, x11, x16
    adcs x12, x12, x17
    ldp x16, x17, [x0, #80]
    adcs x13, x13, x16
    adcs x14, x14, x17
    add x0, x27, #384
    ldp x16, x17, [x0, #0]
    ldp x19, x20, [x0, #16]
    ldp x21, x15, [x0, #32]
    ldp x23, x2, [x0, #48]
    adds x3, x3, x16
    adcs x4, x4, x17
    adcs x5, x5, x19
    adcs x6, x6, x20
    adcs x7, x7, x21
    adcs x8, x8, x15
    adcs x9, x9, x23
    adcs x10, x10, x2
    ldp x16, x17, [x0, #64]
    adcs x11, x11, x16
    adcs x12, x12, x17
    ldp x16, x17, [x0, #80]
    adcs x13, x13, x16
    adcs x14, x14, x17
    stp x3, x4, [x28, #-512]
    stp x5, x6, [x28, #-496]
    stp x7, x8, [x28, #-480]
    stp x9, x10, [x28, #-464]
    stp x11, x12, [x28, #-448]
    stp x13, x14, [x28, #-432]
    ldp x3, x4, [x28, #128]
    ldp x5, x6, [x28, #144]
    ldp x7, x8, [x28, #160]
    ldp x9, x10, [x28, #176]
    ldp x11, x12, [x28, #192]
    ldp x13, x14, [x28, #208]
    add x1, x27, #512
    ldp x16, x17, [x1, #0]
    ldp x19, x20, [x1, #16]
    ldp x21, x15, [x1, #32]
    ldp x23, x2, [x1, #48]
    subs x3, x3, x16
    sbcs x4, x4, x17
    sbcs x5, x5, x19
    sbcs x6, x6, x20
    sbcs x7, x7, x21
    sbcs x8, x8, x15
    sbcs x9, x9, x23
    sbcs x10, x10, x2
    ldp x16, x17, [x1, #64]
    sbcs x11, x11, x16
    sbcs x12, x12, x17
    ldp x16, x17, [x1, #80]
    sbcs x13, x13, x16
    sbcs x14, x14, x17
    add x0, x28, #-384
    ldp x16, x17, [x0, #0]
    ldp x19, x20, [x0, #16]
    ldp x21, x15, [x0, #32]
    ldp x23, x2, [x0, #48]
    subs x3, x3, x16
    sbcs x4, x4, x17
    sbcs x5, x5, x19
    sbcs x6, x6, x20
    sbcs x7, x7, x21
    sbcs x8, x8, x15
    sbcs x9, x9, x23
    sbcs x10, x10, x2
    ldp x16, x17, [x0, #64]
    sbcs x11, x11, x16
    sbcs x12, x12, x17
    ldp x16, x17, [x0, #80]
    sbcs x13, x13, x16
    sbcs x14, x14, x17
    stp x3, x4, [x28, #-128]
    stp x5, x6, [x28, #-112]
    stp x7, x8, [x28, #-96]
    stp x9, x10, [x28, #-80]
    stp x11, x12, [x28, #-64]
    stp x13, x14, [x28, #-48]
    ldp x16, x17, [x28, #0]
    ldp x19, x20, [x28, #16]
    ldp x21, x15, [x28, #32]
    ldp x23, x2, [x28, #48]
    lsl x3, x16, #1
    extr x4, x17, x16, #63
    extr x5, x19, x17, #63
    extr x6, x20, x19, #63
    extr x7, x21, x20, #63
    extr x8, x15, x21, #63
    extr x9, x23, x15, #63
    extr x10, x2, x23, #63
    ldp x16, x17, [x28, #64]
    extr x11, x16, x2, #63
    extr x12, x17, x16, #63
    ldp x20, x21, [x28, #80]
    extr x13, x20, x17, #63
    extr x14, x21, x20, #63
    add x0, x27, #256
    ldp x16, x17, [x0, #0]
    ldp x19, x20, [x0, #16]
    ldp x21, x15, [x0, #32]
    ldp x23, x2, [x0, #48]
    subs x3, x3, x16
    sbcs x4, x4, x17
    sbcs x5, x5, x19
    sbcs x6, x6, x20
    sbcs x7, x7, x21
    sbcs x8, x8, x15
    sbcs x9, x9, x23
    sbcs x10, x10, x2
    ldp x16, x17, [x0, #64]
    sbcs x11, x11, x16
    sbcs x12, x12, x17
    ldp x16, x17, [x0, #80]
    sbcs x13, x13, x16
    sbcs x14, x14, x17
    add x0, x27, #384
    ldp x16, x17, [x0, #0]
    ldp x19, x20, [x0, #16]
    ldp x21, x15, [x0, #32]
    ldp x23, x2, [x0, #48]
    subs x3, x3, x16
    sbcs x4, x4, x17
    sbcs x5, x5, x19
    sbcs x6, x6, x20
    sbcs x7, x7, x21
    sbcs x8, x8, x15
    sbcs x9, x9, x23
    sbcs x10, x10, x2
    ldp x16, x17, [x0, #64]
    sbcs x11, x11, x16
    sbcs x12, x12, x17
    ldp x16, x17, [x0, #80]
    sbcs x13, x13, x16
    sbcs x14, x14, x17
    stp x3, x4, [x28, #-384]
    stp x5, x6, [x28, #-368]
    stp x7, x8, [x28, #-352]
    stp x9, x10, [x28, #-336]
    stp x11, x12, [x28, #-320]
    stp x13, x14, [x28, #-304]
    mov x0, x28
    sub x1, x27, #512
    sub x2, x27, #384
    sub x3, x27, #512
    sub x4, x27, #384
    bl lz_l6_mul12_c17_sa_ls64
    add x0, x27, #256
    sub x1, x27, #512
    sub x2, x27, #384
    bl lz_l6_mul12_c17_ls64
    ldp x3, x4, [x27, #256]
    ldp x5, x6, [x27, #272]
    ldp x7, x8, [x27, #288]
    ldp x9, x10, [x27, #304]
    ldp x11, x12, [x27, #320]
    ldp x13, x14, [x27, #336]
    extr x14, x14, x13, #63
    extr x13, x13, x12, #63
    extr x12, x12, x11, #63
    extr x11, x11, x10, #63
    extr x10, x10, x9, #63
    extr x9, x9, x8, #63
    extr x8, x8, x7, #63
    extr x7, x7, x6, #63
    extr x6, x6, x5, #63
    extr x5, x5, x4, #63
    extr x4, x4, x3, #63
    lsl x3, x3, #1
    stp x3, x4, [x27, #384]
    stp x5, x6, [x27, #400]
    stp x7, x8, [x27, #416]
    stp x9, x10, [x27, #432]
    stp x11, x12, [x27, #448]
    stp x13, x14, [x27, #464]
    add x0, x28, #128
    add x1, x25, #96
    add x2, x25, #144
    add x3, x25, #96
    add x4, x25, #144
    bl lz_l6_mul12_c17_sa
    add x0, x27, #512
    add x1, x25, #96
    add x2, x25, #144
    bl lz_l6_mul12_c17
    add x1, x27, #512
    ldp x3, x4, [x1, #0]
    ldp x5, x6, [x1, #16]
    ldp x7, x8, [x1, #32]
    ldp x9, x10, [x1, #48]
    ldp x11, x12, [x1, #64]
    ldp x13, x14, [x1, #80]
    extr x14, x14, x13, #63
    extr x13, x13, x12, #63
    extr x12, x12, x11, #63
    extr x11, x11, x10, #63
    extr x10, x10, x9, #63
    extr x9, x9, x8, #63
    extr x8, x8, x7, #63
    extr x7, x7, x6, #63
    extr x6, x6, x5, #63
    extr x5, x5, x4, #63
    extr x4, x4, x3, #63
    lsl x3, x3, #1
    stp x3, x4, [x27, #256]
    stp x5, x6, [x27, #272]
    stp x7, x8, [x27, #288]
    stp x9, x10, [x27, #304]
    stp x11, x12, [x27, #320]
    stp x13, x14, [x27, #336]
    add x0, x27, #512
    ldp x3, x4, [x27, #-512]
    ldp x5, x6, [x27, #-496]
    ldp x7, x8, [x27, #-480]
    ldp x9, x10, [x25, #96]
    adds x3, x3, x9
    adcs x4, x4, x10
    ldp x9, x10, [x25, #112]
    adcs x5, x5, x9
    adcs x6, x6, x10
    ldp x9, x10, [x25, #128]
    adcs x7, x7, x9
    adcs x8, x8, x10
    stp x3, x4, [x0, #0]
    stp x5, x6, [x0, #16]
    stp x7, x8, [x0, #32]
    ldp x3, x4, [x27, #-384]
    ldp x5, x6, [x27, #-368]
    ldp x7, x8, [x27, #-352]
    ldp x9, x10, [x25, #144]
    adds x3, x3, x9
    adcs x4, x4, x10
    ldp x9, x10, [x25, #160]
    adcs x5, x5, x9
    adcs x6, x6, x10
    ldp x9, x10, [x25, #176]
    adcs x7, x7, x9
    adcs x8, x8, x10
    stp x3, x4, [x28, #256]
    stp x5, x6, [x28, #272]
    stp x7, x8, [x28, #288]
    sub x0, x29, #512
    add x1, x27, #512
    add x2, x28, #256
    add x3, x27, #512
    add x4, x28, #256
    bl lz_l6_mul12_c17_sa_ls64
    add x0, x28, #512
    add x1, x27, #512
    add x2, x28, #256
    bl lz_l6_mul12_c17_ls64
    ldp x3, x4, [x28, #0]
    ldp x5, x6, [x28, #16]
    ldp x7, x8, [x28, #32]
    ldp x9, x10, [x28, #48]
    ldp x11, x12, [x28, #64]
    ldp x13, x14, [x28, #80]
    add x0, x28, #128
    ldp x16, x17, [x0, #0]
    ldp x19, x20, [x0, #16]
    ldp x21, x15, [x0, #32]
    ldp x23, x2, [x0, #48]
    adds x3, x3, x16
    adcs x4, x4, x17
    adcs x5, x5, x19
    adcs x6, x6, x20
    adcs x7, x7, x21
    adcs x8, x8, x15
    adcs x9, x9, x23
    adcs x10, x10, x2
    ldp x16, x17, [x0, #64]
    adcs x11, x11, x16
    adcs x12, x12, x17
    ldp x16, x17, [x0, #80]
    adcs x13, x13, x16
    adcs x14, x14, x17
    add x0, x27, #256
    ldp x16, x17, [x0, #0]
    ldp x19, x20, [x0, #16]
    ldp x21, x15, [x0, #32]
    ldp x23, x2, [x0, #48]
    subs x3, x3, x16
    sbcs x4, x4, x17
    sbcs x5, x5, x19
    sbcs x6, x6, x20
    sbcs x7, x7, x21
    sbcs x8, x8, x15
    sbcs x9, x9, x23
    sbcs x10, x10, x2
    ldp x16, x17, [x0, #64]
    sbcs x11, x11, x16
    sbcs x12, x12, x17
    ldp x16, x17, [x0, #80]
    sbcs x13, x13, x16
    sbcs x14, x14, x17
    stp x3, x4, [x28, #256]
    stp x5, x6, [x28, #272]
    stp x7, x8, [x28, #288]
    stp x9, x10, [x28, #304]
    stp x11, x12, [x28, #320]
    stp x13, x14, [x28, #336]
    ldp x3, x4, [x27, #384]
    ldp x5, x6, [x27, #400]
    ldp x7, x8, [x27, #416]
    ldp x9, x10, [x27, #432]
    ldp x11, x12, [x27, #448]
    ldp x13, x14, [x27, #464]
    add x0, x28, #128
    ldp x16, x17, [x0, #0]
    ldp x19, x20, [x0, #16]
    ldp x21, x15, [x0, #32]
    ldp x23, x2, [x0, #48]
    adds x3, x3, x16
    adcs x4, x4, x17
    adcs x5, x5, x19
    adcs x6, x6, x20
    adcs x7, x7, x21
    adcs x8, x8, x15
    adcs x9, x9, x23
    adcs x10, x10, x2
    ldp x16, x17, [x0, #64]
    adcs x11, x11, x16
    adcs x12, x12, x17
    ldp x16, x17, [x0, #80]
    adcs x13, x13, x16
    adcs x14, x14, x17
    add x0, x27, #256
    ldp x16, x17, [x0, #0]
    ldp x19, x20, [x0, #16]
    ldp x21, x15, [x0, #32]
    ldp x23, x2, [x0, #48]
    adds x3, x3, x16
    adcs x4, x4, x17
    adcs x5, x5, x19
    adcs x6, x6, x20
    adcs x7, x7, x21
    adcs x8, x8, x15
    adcs x9, x9, x23
    adcs x10, x10, x2
    ldp x16, x17, [x0, #64]
    adcs x11, x11, x16
    adcs x12, x12, x17
    ldp x16, x17, [x0, #80]
    adcs x13, x13, x16
    adcs x14, x14, x17
    add x0, x27, #512
    stp x3, x4, [x0, #0]
    stp x5, x6, [x0, #16]
    stp x7, x8, [x0, #32]
    stp x9, x10, [x0, #48]
    stp x11, x12, [x0, #64]
    stp x13, x14, [x0, #80]
    ldp x3, x4, [x29, #-512]
    ldp x5, x6, [x29, #-496]
    ldp x7, x8, [x29, #-480]
    ldp x9, x10, [x29, #-464]
    ldp x11, x12, [x29, #-448]
    ldp x13, x14, [x29, #-432]
    ldp x16, x17, [x28, #0]
    ldp x19, x20, [x28, #16]
    ldp x21, x15, [x28, #32]
    ldp x23, x2, [x28, #48]
    subs x3, x3, x16
    sbcs x4, x4, x17
    sbcs x5, x5, x19
    sbcs x6, x6, x20
    sbcs x7, x7, x21
    sbcs x8, x8, x15
    sbcs x9, x9, x23
    sbcs x10, x10, x2
    ldp x16, x17, [x28, #64]
    sbcs x11, x11, x16
    sbcs x12, x12, x17
    ldp x16, x17, [x28, #80]
    sbcs x13, x13, x16
    sbcs x14, x14, x17
    add x0, x28, #128
    ldp x16, x17, [x0, #0]
    ldp x19, x20, [x0, #16]
    ldp x21, x15, [x0, #32]
    ldp x23, x2, [x0, #48]
    subs x3, x3, x16
    sbcs x4, x4, x17
    sbcs x5, x5, x19
    sbcs x6, x6, x20
    sbcs x7, x7, x21
    sbcs x8, x8, x15
    sbcs x9, x9, x23
    sbcs x10, x10, x2
    ldp x16, x17, [x0, #64]
    sbcs x11, x11, x16
    sbcs x12, x12, x17
    ldp x16, x17, [x0, #80]
    sbcs x13, x13, x16
    sbcs x14, x14, x17
    stp x3, x4, [x28, #384]
    stp x5, x6, [x28, #400]
    stp x7, x8, [x28, #416]
    stp x9, x10, [x28, #432]
    stp x11, x12, [x28, #448]
    stp x13, x14, [x28, #464]
    add x1, x28, #512
    add x1, x28, #512
    ldp x16, x17, [x1, #0]
    ldp x19, x20, [x1, #16]
    ldp x21, x15, [x1, #32]
    ldp x23, x2, [x1, #48]
    lsl x3, x16, #1
    extr x4, x17, x16, #63
    extr x5, x19, x17, #63
    extr x6, x20, x19, #63
    extr x7, x21, x20, #63
    extr x8, x15, x21, #63
    extr x9, x23, x15, #63
    extr x10, x2, x23, #63
    ldp x16, x17, [x1, #64]
    extr x11, x16, x2, #63
    extr x12, x17, x16, #63
    ldp x20, x21, [x1, #80]
    extr x13, x20, x17, #63
    extr x14, x21, x20, #63
    add x0, x27, #384
    ldp x16, x17, [x0, #0]
    ldp x19, x20, [x0, #16]
    ldp x21, x15, [x0, #32]
    ldp x23, x2, [x0, #48]
    subs x3, x3, x16
    sbcs x4, x4, x17
    sbcs x5, x5, x19
    sbcs x6, x6, x20
    sbcs x7, x7, x21
    sbcs x8, x8, x15
    sbcs x9, x9, x23
    sbcs x10, x10, x2
    ldp x16, x17, [x0, #64]
    sbcs x11, x11, x16
    sbcs x12, x12, x17
    ldp x16, x17, [x0, #80]
    sbcs x13, x13, x16
    sbcs x14, x14, x17
    add x0, x27, #256
    ldp x16, x17, [x0, #0]
    ldp x19, x20, [x0, #16]
    ldp x21, x15, [x0, #32]
    ldp x23, x2, [x0, #48]
    subs x3, x3, x16
    sbcs x4, x4, x17
    sbcs x5, x5, x19
    sbcs x6, x6, x20
    sbcs x7, x7, x21
    sbcs x8, x8, x15
    sbcs x9, x9, x23
    sbcs x10, x10, x2
    ldp x16, x17, [x0, #64]
    sbcs x11, x11, x16
    sbcs x12, x12, x17
    ldp x16, x17, [x0, #80]
    sbcs x13, x13, x16
    sbcs x14, x14, x17
    stp x3, x4, [x28, #128]
    stp x5, x6, [x28, #144]
    stp x7, x8, [x28, #160]
    stp x9, x10, [x28, #176]
    stp x11, x12, [x28, #192]
    stp x13, x14, [x28, #208]
    add x0, x28, #512
    sub x1, x27, #256
    sub x2, x27, #128
    sub x3, x27, #256
    sub x4, x27, #128
    bl lz_l6_mul12_c17_sa_ls64
    add x0, x27, #384
    sub x1, x27, #256
    sub x2, x27, #128
    bl lz_l6_mul12_c17_ls64
    ldp x3, x4, [x27, #384]
    ldp x5, x6, [x27, #400]
    ldp x7, x8, [x27, #416]
    ldp x9, x10, [x27, #432]
    ldp x11, x12, [x27, #448]
    ldp x13, x14, [x27, #464]
    extr x14, x14, x13, #63
    extr x13, x13, x12, #63
    extr x12, x12, x11, #63
    extr x11, x11, x10, #63
    extr x10, x10, x9, #63
    extr x9, x9, x8, #63
    extr x8, x8, x7, #63
    extr x7, x7, x6, #63
    extr x6, x6, x5, #63
    extr x5, x5, x4, #63
    extr x4, x4, x3, #63
    lsl x3, x3, #1
    stp x3, x4, [x27, #256]
    stp x5, x6, [x27, #272]
    stp x7, x8, [x27, #288]
    stp x9, x10, [x27, #304]
    stp x11, x12, [x27, #320]
    stp x13, x14, [x27, #336]
    sub x0, x29, #512
    mov x1, x27
    add x2, x27, #128
    mov x3, x27
    add x4, x27, #128
    bl lz_l6_mul12_c17_sa_ls64
    mov x0, x28
    mov x1, x27
    add x2, x27, #128
    bl lz_l6_mul12_c17_ls64
    ldp x3, x4, [x28, #0]
    ldp x5, x6, [x28, #16]
    ldp x7, x8, [x28, #32]
    ldp x9, x10, [x28, #48]
    ldp x11, x12, [x28, #64]
    ldp x13, x14, [x28, #80]
    extr x14, x14, x13, #63
    extr x13, x13, x12, #63
    extr x12, x12, x11, #63
    extr x11, x11, x10, #63
    extr x10, x10, x9, #63
    extr x9, x9, x8, #63
    extr x8, x8, x7, #63
    extr x7, x7, x6, #63
    extr x6, x6, x5, #63
    extr x5, x5, x4, #63
    extr x4, x4, x3, #63
    lsl x3, x3, #1
    stp x3, x4, [x27, #384]
    stp x5, x6, [x27, #400]
    stp x7, x8, [x27, #416]
    stp x9, x10, [x27, #432]
    stp x11, x12, [x27, #448]
    stp x13, x14, [x27, #464]
    ldp x3, x4, [x27, #-256]
    ldp x5, x6, [x27, #-240]
    ldp x7, x8, [x27, #-224]
    ldp x9, x10, [x27, #0]
    adds x3, x3, x9
    adcs x4, x4, x10
    ldp x9, x10, [x27, #16]
    adcs x5, x5, x9
    adcs x6, x6, x10
    ldp x9, x10, [x27, #32]
    adcs x7, x7, x9
    adcs x8, x8, x10
    stp x3, x4, [x28, #0]
    stp x5, x6, [x28, #16]
    stp x7, x8, [x28, #32]
    ldp x3, x4, [x27, #-128]
    ldp x5, x6, [x27, #-112]
    ldp x7, x8, [x27, #-96]
    ldp x9, x10, [x27, #128]
    adds x3, x3, x9
    adcs x4, x4, x10
    ldp x9, x10, [x27, #144]
    adcs x5, x5, x9
    adcs x6, x6, x10
    ldp x9, x10, [x27, #160]
    adcs x7, x7, x9
    adcs x8, x8, x10
    stp x3, x4, [x29, #-384]
    stp x5, x6, [x29, #-368]
    stp x7, x8, [x29, #-352]
    mov x0, x29
    mov x1, x28
    sub x2, x29, #384
    mov x3, x28
    sub x4, x29, #384
    bl lz_l6_mul12_c17_sa_ls64
    sub x0, x29, #128
    mov x1, x28
    sub x2, x29, #384
    bl lz_l6_mul12_c17_ls64
    add x1, x28, #512
    ldp x3, x4, [x1, #0]
    ldp x5, x6, [x1, #16]
    ldp x7, x8, [x1, #32]
    ldp x9, x10, [x1, #48]
    ldp x11, x12, [x1, #64]
    ldp x13, x14, [x1, #80]
    add x0, x29, #-512
    ldp x16, x17, [x0, #0]
    ldp x19, x20, [x0, #16]
    ldp x21, x15, [x0, #32]
    ldp x23, x2, [x0, #48]
    adds x3, x3, x16
    adcs x4, x4, x17
    adcs x5, x5, x19
    adcs x6, x6, x20
    adcs x7, x7, x21
    adcs x8, x8, x15
    adcs x9, x9, x23
    adcs x10, x10, x2
    ldp x16, x17, [x0, #64]
    adcs x11, x11, x16
    adcs x12, x12, x17
    ldp x16, x17, [x0, #80]
    adcs x13, x13, x16
    adcs x14, x14, x17
    add x0, x27, #384
    ldp x16, x17, [x0, #0]
    ldp x19, x20, [x0, #16]
    ldp x21, x15, [x0, #32]
    ldp x23, x2, [x0, #48]
    subs x3, x3, x16
    sbcs x4, x4, x17
    sbcs x5, x5, x19
    sbcs x6, x6, x20
    sbcs x7, x7, x21
    sbcs x8, x8, x15
    sbcs x9, x9, x23
    sbcs x10, x10, x2
    ldp x16, x17, [x0, #64]
    sbcs x11, x11, x16
    sbcs x12, x12, x17
    ldp x16, x17, [x0, #80]
    sbcs x13, x13, x16
    sbcs x14, x14, x17
    stp x3, x4, [x29, #-384]
    stp x5, x6, [x29, #-368]
    stp x7, x8, [x29, #-352]
    stp x9, x10, [x29, #-336]
    stp x11, x12, [x29, #-320]
    stp x13, x14, [x29, #-304]
    ldp x3, x4, [x27, #256]
    ldp x5, x6, [x27, #272]
    ldp x7, x8, [x27, #288]
    ldp x9, x10, [x27, #304]
    ldp x11, x12, [x27, #320]
    ldp x13, x14, [x27, #336]
    add x0, x29, #-512
    ldp x16, x17, [x0, #0]
    ldp x19, x20, [x0, #16]
    ldp x21, x15, [x0, #32]
    ldp x23, x2, [x0, #48]
    adds x3, x3, x16
    adcs x4, x4, x17
    adcs x5, x5, x19
    adcs x6, x6, x20
    adcs x7, x7, x21
    adcs x8, x8, x15
    adcs x9, x9, x23
    adcs x10, x10, x2
    ldp x16, x17, [x0, #64]
    adcs x11, x11, x16
    adcs x12, x12, x17
    ldp x16, x17, [x0, #80]
    adcs x13, x13, x16
    adcs x14, x14, x17
    add x0, x27, #384
    ldp x16, x17, [x0, #0]
    ldp x19, x20, [x0, #16]
    ldp x21, x15, [x0, #32]
    ldp x23, x2, [x0, #48]
    adds x3, x3, x16
    adcs x4, x4, x17
    adcs x5, x5, x19
    adcs x6, x6, x20
    adcs x7, x7, x21
    adcs x8, x8, x15
    adcs x9, x9, x23
    adcs x10, x10, x2
    ldp x16, x17, [x0, #64]
    adcs x11, x11, x16
    adcs x12, x12, x17
    ldp x16, x17, [x0, #80]
    adcs x13, x13, x16
    adcs x14, x14, x17
    stp x3, x4, [x28, #0]
    stp x5, x6, [x28, #16]
    stp x7, x8, [x28, #32]
    stp x9, x10, [x28, #48]
    stp x11, x12, [x28, #64]
    stp x13, x14, [x28, #80]
    ldp x3, x4, [x29, #0]
    ldp x5, x6, [x29, #16]
    ldp x7, x8, [x29, #32]
    ldp x9, x10, [x29, #48]
    ldp x11, x12, [x29, #64]
    ldp x13, x14, [x29, #80]
    add x1, x28, #512
    ldp x16, x17, [x1, #0]
    ldp x19, x20, [x1, #16]
    ldp x21, x15, [x1, #32]
    ldp x23, x2, [x1, #48]
    subs x3, x3, x16
    sbcs x4, x4, x17
    sbcs x5, x5, x19
    sbcs x6, x6, x20
    sbcs x7, x7, x21
    sbcs x8, x8, x15
    sbcs x9, x9, x23
    sbcs x10, x10, x2
    ldp x16, x17, [x1, #64]
    sbcs x11, x11, x16
    sbcs x12, x12, x17
    ldp x16, x17, [x1, #80]
    sbcs x13, x13, x16
    sbcs x14, x14, x17
    add x0, x29, #-512
    ldp x16, x17, [x0, #0]
    ldp x19, x20, [x0, #16]
    ldp x21, x15, [x0, #32]
    ldp x23, x2, [x0, #48]
    subs x3, x3, x16
    sbcs x4, x4, x17
    sbcs x5, x5, x19
    sbcs x6, x6, x20
    sbcs x7, x7, x21
    sbcs x8, x8, x15
    sbcs x9, x9, x23
    sbcs x10, x10, x2
    ldp x16, x17, [x0, #64]
    sbcs x11, x11, x16
    sbcs x12, x12, x17
    ldp x16, x17, [x0, #80]
    sbcs x13, x13, x16
    sbcs x14, x14, x17
    stp x3, x4, [x29, #-256]
    stp x5, x6, [x29, #-240]
    stp x7, x8, [x29, #-224]
    stp x9, x10, [x29, #-208]
    stp x11, x12, [x29, #-192]
    stp x13, x14, [x29, #-176]
    add x0, x29, #-128
    ldp x16, x17, [x0, #0]
    ldp x19, x20, [x0, #16]
    ldp x21, x15, [x0, #32]
    ldp x23, x2, [x0, #48]
    lsl x3, x16, #1
    extr x4, x17, x16, #63
    extr x5, x19, x17, #63
    extr x6, x20, x19, #63
    extr x7, x21, x20, #63
    extr x8, x15, x21, #63
    extr x9, x23, x15, #63
    extr x10, x2, x23, #63
    ldp x16, x17, [x0, #64]
    extr x11, x16, x2, #63
    extr x12, x17, x16, #63
    ldp x20, x21, [x0, #80]
    extr x13, x20, x17, #63
    extr x14, x21, x20, #63
    add x0, x27, #256
    ldp x16, x17, [x0, #0]
    ldp x19, x20, [x0, #16]
    ldp x21, x15, [x0, #32]
    ldp x23, x2, [x0, #48]
    subs x3, x3, x16
    sbcs x4, x4, x17
    sbcs x5, x5, x19
    sbcs x6, x6, x20
    sbcs x7, x7, x21
    sbcs x8, x8, x15
    sbcs x9, x9, x23
    sbcs x10, x10, x2
    ldp x16, x17, [x0, #64]
    sbcs x11, x11, x16
    sbcs x12, x12, x17
    ldp x16, x17, [x0, #80]
    sbcs x13, x13, x16
    sbcs x14, x14, x17
    add x0, x27, #384
    ldp x16, x17, [x0, #0]
    ldp x19, x20, [x0, #16]
    ldp x21, x15, [x0, #32]
    ldp x23, x2, [x0, #48]
    subs x3, x3, x16
    sbcs x4, x4, x17
    sbcs x5, x5, x19
    sbcs x6, x6, x20
    sbcs x7, x7, x21
    sbcs x8, x8, x15
    sbcs x9, x9, x23
    sbcs x10, x10, x2
    ldp x16, x17, [x0, #64]
    sbcs x11, x11, x16
    sbcs x12, x12, x17
    ldp x16, x17, [x0, #80]
    sbcs x13, x13, x16
    sbcs x14, x14, x17
    stp x3, x4, [x29, #-512]
    stp x5, x6, [x29, #-496]
    stp x7, x8, [x29, #-480]
    stp x9, x10, [x29, #-464]
    stp x11, x12, [x29, #-448]
    stp x13, x14, [x29, #-432]
    ldp x3, x4, [x28, #-256]
    ldp x5, x6, [x28, #-240]
    ldp x7, x8, [x28, #-224]
    ldp x9, x10, [x28, #-208]
    ldp x11, x12, [x28, #-192]
    ldp x13, x14, [x28, #-176]
    ldp x0, x1, [x25, #0]
    ldp x2, x19, [x25, #16]
    ldp x16, x17, [x25, #32]
    asr x21, x17, #63
    subs x3, x3, x0
    sbcs x4, x4, x1
    sbcs x5, x5, x2
    sbcs x6, x6, x19
    sbcs x7, x7, x16
    sbcs x8, x8, x17
    sbcs x9, x9, x21
    sbcs x10, x10, x21
    sbcs x11, x11, x21
    sbcs x12, x12, x21
    sbcs x13, x13, x21
    sbcs x14, x14, x21
    extr x14, x14, x13, #63
    extr x13, x13, x12, #63
    extr x12, x12, x11, #63
    extr x11, x11, x10, #63
    extr x10, x10, x9, #63
    extr x9, x9, x8, #63
    extr x8, x8, x7, #63
    extr x7, x7, x6, #63
    extr x6, x6, x5, #63
    extr x5, x5, x4, #63
    extr x4, x4, x3, #63
    lsl x3, x3, #1
    add x0, x28, #-256
    ldp x16, x17, [x0, #0]
    ldp x19, x20, [x0, #16]
    ldp x21, x15, [x0, #32]
    ldp x23, x2, [x0, #48]
    adds x3, x3, x16
    adcs x4, x4, x17
    adcs x5, x5, x19
    adcs x6, x6, x20
    adcs x7, x7, x21
    adcs x8, x8, x15
    adcs x9, x9, x23
    adcs x10, x10, x2
    ldp x16, x17, [x0, #64]
    adcs x11, x11, x16
    adcs x12, x12, x17
    ldp x16, x17, [x0, #80]
    adcs x13, x13, x16
    adcs x14, x14, x17
    adr x22, .Lk16_qtab
    movz x30, #64
    lsl x30, x30, #48
    mov x0, x9
    mov x1, x10
    mov x19, x11
    mov x20, x12
    mov x21, x13
    mov x9, x14
    mov x23, xzr
    mov x2, x26
    ubfx x11, x0, #0, #48
    add x11, x2, x11, lsl #6
    ld64b x10, [x11]
    adds x3, x3, x10
    adcs x4, x4, x11
    adcs x5, x5, x12
    adcs x6, x6, x13
    adcs x7, x7, x14
    adcs x8, x8, x15
    adc x23, x23, x16
    add x2, x2, x30
    extr x11, x1, x0, #48
    ubfx x11, x11, #0, #48
    add x11, x2, x11, lsl #6
    ld64b x10, [x11]
    adds x3, x3, x10
    adcs x4, x4, x11
    adcs x5, x5, x12
    adcs x6, x6, x13
    adcs x7, x7, x14
    adcs x8, x8, x15
    adc x23, x23, x16
    add x2, x2, x30
    extr x11, x19, x1, #32
    ubfx x11, x11, #0, #48
    add x11, x2, x11, lsl #6
    ld64b x10, [x11]
    adds x3, x3, x10
    adcs x4, x4, x11
    adcs x5, x5, x12
    adcs x6, x6, x13
    adcs x7, x7, x14
    adcs x8, x8, x15
    adc x23, x23, x16
    add x2, x2, x30
    ubfx x11, x19, #16, #48
    add x11, x2, x11, lsl #6
    ld64b x10, [x11]
    adds x3, x3, x10
    adcs x4, x4, x11
    adcs x5, x5, x12
    adcs x6, x6, x13
    adcs x7, x7, x14
    adcs x8, x8, x15
    adc x23, x23, x16
    add x2, x2, x30
    ubfx x11, x20, #0, #48
    add x11, x2, x11, lsl #6
    ld64b x10, [x11]
    adds x3, x3, x10
    adcs x4, x4, x11
    adcs x5, x5, x12
    adcs x6, x6, x13
    adcs x7, x7, x14
    adcs x8, x8, x15
    adc x23, x23, x16
    add x2, x2, x30
    extr x11, x21, x20, #48
    ubfx x11, x11, #0, #48
    add x11, x2, x11, lsl #6
    ld64b x10, [x11]
    adds x3, x3, x10
    adcs x4, x4, x11
    adcs x5, x5, x12
    adcs x6, x6, x13
    adcs x7, x7, x14
    adcs x8, x8, x15
    adc x23, x23, x16
    add x2, x2, x30
    extr x11, x9, x21, #32
    ubfx x11, x11, #0, #48
    add x11, x2, x11, lsl #6
    ld64b x10, [x11]
    adds x3, x3, x10
    adcs x4, x4, x11
    adcs x5, x5, x12
    adcs x6, x6, x13
    adcs x7, x7, x14
    adcs x8, x8, x15
    adc x23, x23, x16
    add x2, x2, x30
    ubfx x11, x9, #16, #48
    add x11, x2, x11, lsl #6
    ld64b x10, [x11]
    adds x3, x3, x10
    adcs x4, x4, x11
    adcs x5, x5, x12
    adcs x6, x6, x13
    adcs x7, x7, x14
    adcs x8, x8, x15
    adc x23, x23, x16
    ldur x1, [x22, #-8]
    umulh x11, x8, x1
    madd x12, x23, x1, x11
    lsr x12, x12, #32
    add x1, x22, x12, lsl #6
    ld64b x10, [x1]
    subs x3, x3, x10
    sbcs x4, x4, x11
    sbcs x5, x5, x12
    sbcs x6, x6, x13
    sbcs x7, x7, x14
    sbcs x8, x8, x15
    sbcs x23, x23, x16
    ldr x1, [x22, #104]
    cmp x8, x1
    b.lo .Lcyclo16_sqr_w48_ri1_keep
    add x1, x22, #64
    ld64b x10, [x1]
    subs x3, x3, x10
    sbcs x4, x4, x11
    sbcs x5, x5, x12
    sbcs x6, x6, x13
    sbcs x7, x7, x14
    sbcs x8, x8, x15
    b.cs .Lcyclo16_sqr_w48_ri1_keep
    adds x3, x3, x10
    adcs x4, x4, x11
    adcs x5, x5, x12
    adcs x6, x6, x13
    adcs x7, x7, x14
    adcs x8, x8, x15
.Lcyclo16_sqr_w48_ri1_keep:
    tbnz x9, #63, .Lcyclo16_sqr_w48_ri1_neg
.Lcyclo16_sqr_w48_ri1_back:
    stp x3, x4, [x24, #0]
    stp x5, x6, [x24, #16]
    stp x7, x8, [x24, #32]
    ldp x3, x4, [x28, #-512]
    ldp x5, x6, [x28, #-496]
    ldp x7, x8, [x28, #-480]
    ldp x9, x10, [x28, #-464]
    ldp x11, x12, [x28, #-448]
    ldp x13, x14, [x28, #-432]
    ldp x0, x1, [x25, #48]
    ldp x2, x19, [x25, #64]
    ldp x16, x17, [x25, #80]
    asr x21, x17, #63
    subs x3, x3, x0
    sbcs x4, x4, x1
    sbcs x5, x5, x2
    sbcs x6, x6, x19
    sbcs x7, x7, x16
    sbcs x8, x8, x17
    sbcs x9, x9, x21
    sbcs x10, x10, x21
    sbcs x11, x11, x21
    sbcs x12, x12, x21
    sbcs x13, x13, x21
    sbcs x14, x14, x21
    extr x14, x14, x13, #63
    extr x13, x13, x12, #63
    extr x12, x12, x11, #63
    extr x11, x11, x10, #63
    extr x10, x10, x9, #63
    extr x9, x9, x8, #63
    extr x8, x8, x7, #63
    extr x7, x7, x6, #63
    extr x6, x6, x5, #63
    extr x5, x5, x4, #63
    extr x4, x4, x3, #63
    lsl x3, x3, #1
    add x0, x28, #-512
    ldp x16, x17, [x0, #0]
    ldp x19, x20, [x0, #16]
    ldp x21, x15, [x0, #32]
    ldp x23, x2, [x0, #48]
    adds x3, x3, x16
    adcs x4, x4, x17
    adcs x5, x5, x19
    adcs x6, x6, x20
    adcs x7, x7, x21
    adcs x8, x8, x15
    adcs x9, x9, x23
    adcs x10, x10, x2
    ldp x16, x17, [x0, #64]
    adcs x11, x11, x16
    adcs x12, x12, x17
    ldp x16, x17, [x0, #80]
    adcs x13, x13, x16
    adcs x14, x14, x17
    mov x0, x9
    mov x1, x10
    mov x19, x11
    mov x20, x12
    mov x21, x13
    mov x9, x14
    mov x23, xzr
    mov x2, x26
    ubfx x11, x0, #0, #48
    add x11, x2, x11, lsl #6
    ld64b x10, [x11]
    adds x3, x3, x10
    adcs x4, x4, x11
    adcs x5, x5, x12
    adcs x6, x6, x13
    adcs x7, x7, x14
    adcs x8, x8, x15
    adc x23, x23, x16
    add x2, x2, x30
    extr x11, x1, x0, #48
    ubfx x11, x11, #0, #48
    add x11, x2, x11, lsl #6
    ld64b x10, [x11]
    adds x3, x3, x10
    adcs x4, x4, x11
    adcs x5, x5, x12
    adcs x6, x6, x13
    adcs x7, x7, x14
    adcs x8, x8, x15
    adc x23, x23, x16
    add x2, x2, x30
    extr x11, x19, x1, #32
    ubfx x11, x11, #0, #48
    add x11, x2, x11, lsl #6
    ld64b x10, [x11]
    adds x3, x3, x10
    adcs x4, x4, x11
    adcs x5, x5, x12
    adcs x6, x6, x13
    adcs x7, x7, x14
    adcs x8, x8, x15
    adc x23, x23, x16
    add x2, x2, x30
    ubfx x11, x19, #16, #48
    add x11, x2, x11, lsl #6
    ld64b x10, [x11]
    adds x3, x3, x10
    adcs x4, x4, x11
    adcs x5, x5, x12
    adcs x6, x6, x13
    adcs x7, x7, x14
    adcs x8, x8, x15
    adc x23, x23, x16
    add x2, x2, x30
    ubfx x11, x20, #0, #48
    add x11, x2, x11, lsl #6
    ld64b x10, [x11]
    adds x3, x3, x10
    adcs x4, x4, x11
    adcs x5, x5, x12
    adcs x6, x6, x13
    adcs x7, x7, x14
    adcs x8, x8, x15
    adc x23, x23, x16
    add x2, x2, x30
    extr x11, x21, x20, #48
    ubfx x11, x11, #0, #48
    add x11, x2, x11, lsl #6
    ld64b x10, [x11]
    adds x3, x3, x10
    adcs x4, x4, x11
    adcs x5, x5, x12
    adcs x6, x6, x13
    adcs x7, x7, x14
    adcs x8, x8, x15
    adc x23, x23, x16
    add x2, x2, x30
    extr x11, x9, x21, #32
    ubfx x11, x11, #0, #48
    add x11, x2, x11, lsl #6
    ld64b x10, [x11]
    adds x3, x3, x10
    adcs x4, x4, x11
    adcs x5, x5, x12
    adcs x6, x6, x13
    adcs x7, x7, x14
    adcs x8, x8, x15
    adc x23, x23, x16
    add x2, x2, x30
    ubfx x11, x9, #16, #48
    add x11, x2, x11, lsl #6
    ld64b x10, [x11]
    adds x3, x3, x10
    adcs x4, x4, x11
    adcs x5, x5, x12
    adcs x6, x6, x13
    adcs x7, x7, x14
    adcs x8, x8, x15
    adc x23, x23, x16
    ldur x1, [x22, #-8]
    umulh x11, x8, x1
    madd x12, x23, x1, x11
    lsr x12, x12, #32
    add x1, x22, x12, lsl #6
    ld64b x10, [x1]
    subs x3, x3, x10
    sbcs x4, x4, x11
    sbcs x5, x5, x12
    sbcs x6, x6, x13
    sbcs x7, x7, x14
    sbcs x8, x8, x15
    sbcs x23, x23, x16
    ldr x1, [x22, #104]
    cmp x8, x1
    b.lo .Lcyclo16_sqr_w48_ri2_keep
    add x1, x22, #64
    ld64b x10, [x1]
    subs x3, x3, x10
    sbcs x4, x4, x11
    sbcs x5, x5, x12
    sbcs x6, x6, x13
    sbcs x7, x7, x14
    sbcs x8, x8, x15
    b.cs .Lcyclo16_sqr_w48_ri2_keep
    adds x3, x3, x10
    adcs x4, x4, x11
    adcs x5, x5, x12
    adcs x6, x6, x13
    adcs x7, x7, x14
    adcs x8, x8, x15
.Lcyclo16_sqr_w48_ri2_keep:
    tbnz x9, #63, .Lcyclo16_sqr_w48_ri2_neg
.Lcyclo16_sqr_w48_ri2_back:
    stp x3, x4, [x24, #48]
    stp x5, x6, [x24, #64]
    stp x7, x8, [x24, #80]
    ldp x3, x4, [x28, #-128]
    ldp x5, x6, [x28, #-112]
    ldp x7, x8, [x28, #-96]
    ldp x9, x10, [x28, #-80]
    ldp x11, x12, [x28, #-64]
    ldp x13, x14, [x28, #-48]
    ldp x0, x1, [x25, #288]
    ldp x2, x19, [x25, #304]
    ldp x16, x17, [x25, #320]
    asr x21, x17, #63
    adds x3, x3, x0
    adcs x4, x4, x1
    adcs x5, x5, x2
    adcs x6, x6, x19
    adcs x7, x7, x16
    adcs x8, x8, x17
    adcs x9, x9, x21
    adcs x10, x10, x21
    adcs x11, x11, x21
    adcs x12, x12, x21
    adcs x13, x13, x21
    adcs x14, x14, x21
    extr x14, x14, x13, #63
    extr x13, x13, x12, #63
    extr x12, x12, x11, #63
    extr x11, x11, x10, #63
    extr x10, x10, x9, #63
    extr x9, x9, x8, #63
    extr x8, x8, x7, #63
    extr x7, x7, x6, #63
    extr x6, x6, x5, #63
    extr x5, x5, x4, #63
    extr x4, x4, x3, #63
    lsl x3, x3, #1
    add x0, x28, #-128
    ldp x16, x17, [x0, #0]
    ldp x19, x20, [x0, #16]
    ldp x21, x15, [x0, #32]
    ldp x23, x2, [x0, #48]
    adds x3, x3, x16
    adcs x4, x4, x17
    adcs x5, x5, x19
    adcs x6, x6, x20
    adcs x7, x7, x21
    adcs x8, x8, x15
    adcs x9, x9, x23
    adcs x10, x10, x2
    ldp x16, x17, [x0, #64]
    adcs x11, x11, x16
    adcs x12, x12, x17
    ldp x16, x17, [x0, #80]
    adcs x13, x13, x16
    adcs x14, x14, x17
    mov x0, x9
    mov x1, x10
    mov x19, x11
    mov x20, x12
    mov x21, x13
    mov x9, x14
    mov x23, xzr
    mov x2, x26
    ubfx x11, x0, #0, #48
    add x11, x2, x11, lsl #6
    ld64b x10, [x11]
    adds x3, x3, x10
    adcs x4, x4, x11
    adcs x5, x5, x12
    adcs x6, x6, x13
    adcs x7, x7, x14
    adcs x8, x8, x15
    adc x23, x23, x16
    add x2, x2, x30
    extr x11, x1, x0, #48
    ubfx x11, x11, #0, #48
    add x11, x2, x11, lsl #6
    ld64b x10, [x11]
    adds x3, x3, x10
    adcs x4, x4, x11
    adcs x5, x5, x12
    adcs x6, x6, x13
    adcs x7, x7, x14
    adcs x8, x8, x15
    adc x23, x23, x16
    add x2, x2, x30
    extr x11, x19, x1, #32
    ubfx x11, x11, #0, #48
    add x11, x2, x11, lsl #6
    ld64b x10, [x11]
    adds x3, x3, x10
    adcs x4, x4, x11
    adcs x5, x5, x12
    adcs x6, x6, x13
    adcs x7, x7, x14
    adcs x8, x8, x15
    adc x23, x23, x16
    add x2, x2, x30
    ubfx x11, x19, #16, #48
    add x11, x2, x11, lsl #6
    ld64b x10, [x11]
    adds x3, x3, x10
    adcs x4, x4, x11
    adcs x5, x5, x12
    adcs x6, x6, x13
    adcs x7, x7, x14
    adcs x8, x8, x15
    adc x23, x23, x16
    add x2, x2, x30
    ubfx x11, x20, #0, #48
    add x11, x2, x11, lsl #6
    ld64b x10, [x11]
    adds x3, x3, x10
    adcs x4, x4, x11
    adcs x5, x5, x12
    adcs x6, x6, x13
    adcs x7, x7, x14
    adcs x8, x8, x15
    adc x23, x23, x16
    add x2, x2, x30
    extr x11, x21, x20, #48
    ubfx x11, x11, #0, #48
    add x11, x2, x11, lsl #6
    ld64b x10, [x11]
    adds x3, x3, x10
    adcs x4, x4, x11
    adcs x5, x5, x12
    adcs x6, x6, x13
    adcs x7, x7, x14
    adcs x8, x8, x15
    adc x23, x23, x16
    add x2, x2, x30
    extr x11, x9, x21, #32
    ubfx x11, x11, #0, #48
    add x11, x2, x11, lsl #6
    ld64b x10, [x11]
    adds x3, x3, x10
    adcs x4, x4, x11
    adcs x5, x5, x12
    adcs x6, x6, x13
    adcs x7, x7, x14
    adcs x8, x8, x15
    adc x23, x23, x16
    add x2, x2, x30
    ubfx x11, x9, #16, #48
    add x11, x2, x11, lsl #6
    ld64b x10, [x11]
    adds x3, x3, x10
    adcs x4, x4, x11
    adcs x5, x5, x12
    adcs x6, x6, x13
    adcs x7, x7, x14
    adcs x8, x8, x15
    adc x23, x23, x16
    ldur x1, [x22, #-8]
    umulh x11, x8, x1
    madd x12, x23, x1, x11
    lsr x12, x12, #32
    add x1, x22, x12, lsl #6
    ld64b x10, [x1]
    subs x3, x3, x10
    sbcs x4, x4, x11
    sbcs x5, x5, x12
    sbcs x6, x6, x13
    sbcs x7, x7, x14
    sbcs x8, x8, x15
    sbcs x23, x23, x16
    ldr x1, [x22, #104]
    cmp x8, x1
    b.lo .Lcyclo16_sqr_w48_ri3_keep
    add x1, x22, #64
    ld64b x10, [x1]
    subs x3, x3, x10
    sbcs x4, x4, x11
    sbcs x5, x5, x12
    sbcs x6, x6, x13
    sbcs x7, x7, x14
    sbcs x8, x8, x15
    b.cs .Lcyclo16_sqr_w48_ri3_keep
    adds x3, x3, x10
    adcs x4, x4, x11
    adcs x5, x5, x12
    adcs x6, x6, x13
    adcs x7, x7, x14
    adcs x8, x8, x15
.Lcyclo16_sqr_w48_ri3_keep:
    tbnz x9, #63, .Lcyclo16_sqr_w48_ri3_neg
.Lcyclo16_sqr_w48_ri3_back:
    stp x3, x4, [x24, #288]
    stp x5, x6, [x24, #304]
    stp x7, x8, [x24, #320]
    ldp x3, x4, [x28, #-384]
    ldp x5, x6, [x28, #-368]
    ldp x7, x8, [x28, #-352]
    ldp x9, x10, [x28, #-336]
    ldp x11, x12, [x28, #-320]
    ldp x13, x14, [x28, #-304]
    ldp x0, x1, [x25, #336]
    ldp x2, x19, [x25, #352]
    ldp x16, x17, [x25, #368]
    asr x21, x17, #63
    adds x3, x3, x0
    adcs x4, x4, x1
    adcs x5, x5, x2
    adcs x6, x6, x19
    adcs x7, x7, x16
    adcs x8, x8, x17
    adcs x9, x9, x21
    adcs x10, x10, x21
    adcs x11, x11, x21
    adcs x12, x12, x21
    adcs x13, x13, x21
    adcs x14, x14, x21
    extr x14, x14, x13, #63
    extr x13, x13, x12, #63
    extr x12, x12, x11, #63
    extr x11, x11, x10, #63
    extr x10, x10, x9, #63
    extr x9, x9, x8, #63
    extr x8, x8, x7, #63
    extr x7, x7, x6, #63
    extr x6, x6, x5, #63
    extr x5, x5, x4, #63
    extr x4, x4, x3, #63
    lsl x3, x3, #1
    add x0, x28, #-384
    ldp x16, x17, [x0, #0]
    ldp x19, x20, [x0, #16]
    ldp x21, x15, [x0, #32]
    ldp x23, x2, [x0, #48]
    adds x3, x3, x16
    adcs x4, x4, x17
    adcs x5, x5, x19
    adcs x6, x6, x20
    adcs x7, x7, x21
    adcs x8, x8, x15
    adcs x9, x9, x23
    adcs x10, x10, x2
    ldp x16, x17, [x0, #64]
    adcs x11, x11, x16
    adcs x12, x12, x17
    ldp x16, x17, [x0, #80]
    adcs x13, x13, x16
    adcs x14, x14, x17
    mov x0, x9
    mov x1, x10
    mov x19, x11
    mov x20, x12
    mov x21, x13
    mov x9, x14
    mov x23, xzr
    mov x2, x26
    ubfx x11, x0, #0, #48
    add x11, x2, x11, lsl #6
    ld64b x10, [x11]
    adds x3, x3, x10
    adcs x4, x4, x11
    adcs x5, x5, x12
    adcs x6, x6, x13
    adcs x7, x7, x14
    adcs x8, x8, x15
    adc x23, x23, x16
    add x2, x2, x30
    extr x11, x1, x0, #48
    ubfx x11, x11, #0, #48
    add x11, x2, x11, lsl #6
    ld64b x10, [x11]
    adds x3, x3, x10
    adcs x4, x4, x11
    adcs x5, x5, x12
    adcs x6, x6, x13
    adcs x7, x7, x14
    adcs x8, x8, x15
    adc x23, x23, x16
    add x2, x2, x30
    extr x11, x19, x1, #32
    ubfx x11, x11, #0, #48
    add x11, x2, x11, lsl #6
    ld64b x10, [x11]
    adds x3, x3, x10
    adcs x4, x4, x11
    adcs x5, x5, x12
    adcs x6, x6, x13
    adcs x7, x7, x14
    adcs x8, x8, x15
    adc x23, x23, x16
    add x2, x2, x30
    ubfx x11, x19, #16, #48
    add x11, x2, x11, lsl #6
    ld64b x10, [x11]
    adds x3, x3, x10
    adcs x4, x4, x11
    adcs x5, x5, x12
    adcs x6, x6, x13
    adcs x7, x7, x14
    adcs x8, x8, x15
    adc x23, x23, x16
    add x2, x2, x30
    ubfx x11, x20, #0, #48
    add x11, x2, x11, lsl #6
    ld64b x10, [x11]
    adds x3, x3, x10
    adcs x4, x4, x11
    adcs x5, x5, x12
    adcs x6, x6, x13
    adcs x7, x7, x14
    adcs x8, x8, x15
    adc x23, x23, x16
    add x2, x2, x30
    extr x11, x21, x20, #48
    ubfx x11, x11, #0, #48
    add x11, x2, x11, lsl #6
    ld64b x10, [x11]
    adds x3, x3, x10
    adcs x4, x4, x11
    adcs x5, x5, x12
    adcs x6, x6, x13
    adcs x7, x7, x14
    adcs x8, x8, x15
    adc x23, x23, x16
    add x2, x2, x30
    extr x11, x9, x21, #32
    ubfx x11, x11, #0, #48
    add x11, x2, x11, lsl #6
    ld64b x10, [x11]
    adds x3, x3, x10
    adcs x4, x4, x11
    adcs x5, x5, x12
    adcs x6, x6, x13
    adcs x7, x7, x14
    adcs x8, x8, x15
    adc x23, x23, x16
    add x2, x2, x30
    ubfx x11, x9, #16, #48
    add x11, x2, x11, lsl #6
    ld64b x10, [x11]
    adds x3, x3, x10
    adcs x4, x4, x11
    adcs x5, x5, x12
    adcs x6, x6, x13
    adcs x7, x7, x14
    adcs x8, x8, x15
    adc x23, x23, x16
    ldur x1, [x22, #-8]
    umulh x11, x8, x1
    madd x12, x23, x1, x11
    lsr x12, x12, #32
    add x1, x22, x12, lsl #6
    ld64b x10, [x1]
    subs x3, x3, x10
    sbcs x4, x4, x11
    sbcs x5, x5, x12
    sbcs x6, x6, x13
    sbcs x7, x7, x14
    sbcs x8, x8, x15
    sbcs x23, x23, x16
    ldr x1, [x22, #104]
    cmp x8, x1
    b.lo .Lcyclo16_sqr_w48_ri4_keep
    add x1, x22, #64
    ld64b x10, [x1]
    subs x3, x3, x10
    sbcs x4, x4, x11
    sbcs x5, x5, x12
    sbcs x6, x6, x13
    sbcs x7, x7, x14
    sbcs x8, x8, x15
    b.cs .Lcyclo16_sqr_w48_ri4_keep
    adds x3, x3, x10
    adcs x4, x4, x11
    adcs x5, x5, x12
    adcs x6, x6, x13
    adcs x7, x7, x14
    adcs x8, x8, x15
.Lcyclo16_sqr_w48_ri4_keep:
    tbnz x9, #63, .Lcyclo16_sqr_w48_ri4_neg
.Lcyclo16_sqr_w48_ri4_back:
    stp x3, x4, [x24, #336]
    stp x5, x6, [x24, #352]
    stp x7, x8, [x24, #368]
    ldp x3, x4, [x29, #-384]
    ldp x5, x6, [x29, #-368]
    ldp x7, x8, [x29, #-352]
    ldp x9, x10, [x29, #-336]
    ldp x11, x12, [x29, #-320]
    ldp x13, x14, [x29, #-304]
    ldp x16, x17, [x28, #0]
    ldp x19, x20, [x28, #16]
    ldp x21, x15, [x28, #32]
    ldp x23, x2, [x28, #48]
    adds x3, x3, x16
    adcs x4, x4, x17
    adcs x5, x5, x19
    adcs x6, x6, x20
    adcs x7, x7, x21
    adcs x8, x8, x15
    adcs x9, x9, x23
    adcs x10, x10, x2
    ldp x16, x17, [x28, #64]
    adcs x11, x11, x16
    adcs x12, x12, x17
    ldp x16, x17, [x28, #80]
    adcs x13, x13, x16
    adcs x14, x14, x17
    tst x3, #1
    b.eq .Lhpf_cyclo16_sqr_w48_121_even
    adr x19, .Llz_p64
    ldp x16, x17, [x19, #0]
    adds x3, x3, x16
    adcs x4, x4, x17
    ldp x16, x17, [x19, #16]
    adcs x5, x5, x16
    adcs x6, x6, x17
    ldp x16, x17, [x19, #32]
    adcs x7, x7, x16
    adcs x8, x8, x17
    adcs x9, x9, xzr
    adcs x10, x10, xzr
    adcs x11, x11, xzr
    adcs x12, x12, xzr
    adcs x13, x13, xzr
    adcs x14, x14, xzr
.Lhpf_cyclo16_sqr_w48_121_even:
    extr x3, x4, x3, #1
    extr x4, x5, x4, #1
    extr x5, x6, x5, #1
    extr x6, x7, x6, #1
    extr x7, x8, x7, #1
    extr x8, x9, x8, #1
    extr x9, x10, x9, #1
    extr x10, x11, x10, #1
    extr x11, x12, x11, #1
    extr x12, x13, x12, #1
    extr x13, x14, x13, #1
    asr x14, x14, #1
    stp x3, x4, [x28, #-384]
    stp x5, x6, [x28, #-368]
    stp x7, x8, [x28, #-352]
    stp x9, x10, [x28, #-336]
    stp x11, x12, [x28, #-320]
    stp x13, x14, [x28, #-304]
    ldp x3, x4, [x28, #0]
    ldp x5, x6, [x28, #16]
    ldp x7, x8, [x28, #32]
    ldp x9, x10, [x28, #48]
    ldp x11, x12, [x28, #64]
    ldp x13, x14, [x28, #80]
    add x0, x29, #-384
    ldp x16, x17, [x0, #0]
    ldp x19, x20, [x0, #16]
    ldp x21, x15, [x0, #32]
    ldp x23, x2, [x0, #48]
    subs x3, x3, x16
    sbcs x4, x4, x17
    sbcs x5, x5, x19
    sbcs x6, x6, x20
    sbcs x7, x7, x21
    sbcs x8, x8, x15
    sbcs x9, x9, x23
    sbcs x10, x10, x2
    ldp x16, x17, [x0, #64]
    sbcs x11, x11, x16
    sbcs x12, x12, x17
    ldp x16, x17, [x0, #80]
    sbcs x13, x13, x16
    sbcs x14, x14, x17
    tst x3, #1
    b.eq .Lhpf_cyclo16_sqr_w48_123_even
    adr x19, .Llz_p64
    ldp x16, x17, [x19, #0]
    adds x3, x3, x16
    adcs x4, x4, x17
    ldp x16, x17, [x19, #16]
    adcs x5, x5, x16
    adcs x6, x6, x17
    ldp x16, x17, [x19, #32]
    adcs x7, x7, x16
    adcs x8, x8, x17
    adcs x9, x9, xzr
    adcs x10, x10, xzr
    adcs x11, x11, xzr
    adcs x12, x12, xzr
    adcs x13, x13, xzr
    adcs x14, x14, xzr
.Lhpf_cyclo16_sqr_w48_123_even:
    extr x3, x4, x3, #1
    extr x4, x5, x4, #1
    extr x5, x6, x5, #1
    extr x6, x7, x6, #1
    extr x7, x8, x7, #1
    extr x8, x9, x8, #1
    extr x9, x10, x9, #1
    extr x10, x11, x10, #1
    extr x11, x12, x11, #1
    extr x12, x13, x12, #1
    extr x13, x14, x13, #1
    asr x14, x14, #1
    stp x3, x4, [x29, #-384]
    stp x5, x6, [x29, #-368]
    stp x7, x8, [x29, #-352]
    stp x9, x10, [x29, #-336]
    stp x11, x12, [x29, #-320]
    stp x13, x14, [x29, #-304]
    ldp x3, x4, [x29, #-256]
    ldp x5, x6, [x29, #-240]
    ldp x7, x8, [x29, #-224]
    ldp x9, x10, [x29, #-208]
    ldp x11, x12, [x29, #-192]
    ldp x13, x14, [x29, #-176]
    add x0, x29, #-512
    ldp x16, x17, [x0, #0]
    ldp x19, x20, [x0, #16]
    ldp x21, x15, [x0, #32]
    ldp x23, x2, [x0, #48]
    adds x3, x3, x16
    adcs x4, x4, x17
    adcs x5, x5, x19
    adcs x6, x6, x20
    adcs x7, x7, x21
    adcs x8, x8, x15
    adcs x9, x9, x23
    adcs x10, x10, x2
    ldp x16, x17, [x0, #64]
    adcs x11, x11, x16
    adcs x12, x12, x17
    ldp x16, x17, [x0, #80]
    adcs x13, x13, x16
    adcs x14, x14, x17
    tst x3, #1
    b.eq .Lhpf_cyclo16_sqr_w48_125_even
    adr x19, .Llz_p64
    ldp x16, x17, [x19, #0]
    adds x3, x3, x16
    adcs x4, x4, x17
    ldp x16, x17, [x19, #16]
    adcs x5, x5, x16
    adcs x6, x6, x17
    ldp x16, x17, [x19, #32]
    adcs x7, x7, x16
    adcs x8, x8, x17
    adcs x9, x9, xzr
    adcs x10, x10, xzr
    adcs x11, x11, xzr
    adcs x12, x12, xzr
    adcs x13, x13, xzr
    adcs x14, x14, xzr
.Lhpf_cyclo16_sqr_w48_125_even:
    extr x3, x4, x3, #1
    extr x4, x5, x4, #1
    extr x5, x6, x5, #1
    extr x6, x7, x6, #1
    extr x7, x8, x7, #1
    extr x8, x9, x8, #1
    extr x9, x10, x9, #1
    extr x10, x11, x10, #1
    extr x11, x12, x11, #1
    extr x12, x13, x12, #1
    extr x13, x14, x13, #1
    asr x14, x14, #1
    stp x3, x4, [x28, #0]
    stp x5, x6, [x28, #16]
    stp x7, x8, [x28, #32]
    stp x9, x10, [x28, #48]
    stp x11, x12, [x28, #64]
    stp x13, x14, [x28, #80]
    ldp x3, x4, [x29, #-512]
    ldp x5, x6, [x29, #-496]
    ldp x7, x8, [x29, #-480]
    ldp x9, x10, [x29, #-464]
    ldp x11, x12, [x29, #-448]
    ldp x13, x14, [x29, #-432]
    add x0, x29, #-256
    ldp x16, x17, [x0, #0]
    ldp x19, x20, [x0, #16]
    ldp x21, x15, [x0, #32]
    ldp x23, x2, [x0, #48]
    subs x3, x3, x16
    sbcs x4, x4, x17
    sbcs x5, x5, x19
    sbcs x6, x6, x20
    sbcs x7, x7, x21
    sbcs x8, x8, x15
    sbcs x9, x9, x23
    sbcs x10, x10, x2
    ldp x16, x17, [x0, #64]
    sbcs x11, x11, x16
    sbcs x12, x12, x17
    ldp x16, x17, [x0, #80]
    sbcs x13, x13, x16
    sbcs x14, x14, x17
    tst x3, #1
    b.eq .Lhpf_cyclo16_sqr_w48_127_even
    adr x19, .Llz_p64
    ldp x16, x17, [x19, #0]
    adds x3, x3, x16
    adcs x4, x4, x17
    ldp x16, x17, [x19, #16]
    adcs x5, x5, x16
    adcs x6, x6, x17
    ldp x16, x17, [x19, #32]
    adcs x7, x7, x16
    adcs x8, x8, x17
    adcs x9, x9, xzr
    adcs x10, x10, xzr
    adcs x11, x11, xzr
    adcs x12, x12, xzr
    adcs x13, x13, xzr
    adcs x14, x14, xzr
.Lhpf_cyclo16_sqr_w48_127_even:
    extr x3, x4, x3, #1
    extr x4, x5, x4, #1
    extr x5, x6, x5, #1
    extr x6, x7, x6, #1
    extr x7, x8, x7, #1
    extr x8, x9, x8, #1
    extr x9, x10, x9, #1
    extr x10, x11, x10, #1
    extr x11, x12, x11, #1
    extr x12, x13, x12, #1
    extr x13, x14, x13, #1
    asr x14, x14, #1
    stp x3, x4, [x29, #-256]
    stp x5, x6, [x29, #-240]
    stp x7, x8, [x29, #-224]
    stp x9, x10, [x29, #-208]
    stp x11, x12, [x29, #-192]
    stp x13, x14, [x29, #-176]
    ldp x3, x4, [x28, #-384]
    ldp x5, x6, [x28, #-368]
    ldp x7, x8, [x28, #-352]
    ldp x9, x10, [x28, #-336]
    ldp x11, x12, [x28, #-320]
    ldp x13, x14, [x28, #-304]
    ldp x0, x1, [x27, #-512]
    ldp x2, x19, [x27, #-496]
    ldp x16, x17, [x27, #-480]
    asr x21, x17, #63
    subs x3, x3, x0
    sbcs x4, x4, x1
    sbcs x5, x5, x2
    sbcs x6, x6, x19
    sbcs x7, x7, x16
    sbcs x8, x8, x17
    sbcs x9, x9, x21
    sbcs x10, x10, x21
    sbcs x11, x11, x21
    sbcs x12, x12, x21
    sbcs x13, x13, x21
    sbcs x14, x14, x21
    extr x14, x14, x13, #63
    extr x13, x13, x12, #63
    extr x12, x12, x11, #63
    extr x11, x11, x10, #63
    extr x10, x10, x9, #63
    extr x9, x9, x8, #63
    extr x8, x8, x7, #63
    extr x7, x7, x6, #63
    extr x6, x6, x5, #63
    extr x5, x5, x4, #63
    extr x4, x4, x3, #63
    lsl x3, x3, #1
    add x0, x28, #-384
    ldp x16, x17, [x0, #0]
    ldp x19, x20, [x0, #16]
    ldp x21, x15, [x0, #32]
    ldp x23, x2, [x0, #48]
    adds x3, x3, x16
    adcs x4, x4, x17
    adcs x5, x5, x19
    adcs x6, x6, x20
    adcs x7, x7, x21
    adcs x8, x8, x15
    adcs x9, x9, x23
    adcs x10, x10, x2
    ldp x16, x17, [x0, #64]
    adcs x11, x11, x16
    adcs x12, x12, x17
    ldp x16, x17, [x0, #80]
    adcs x13, x13, x16
    adcs x14, x14, x17
    stp x3, x4, [x27, #-512]
    stp x5, x6, [x27, #-496]
    stp x7, x8, [x27, #-480]
    stp x9, x10, [x27, #-464]
    stp x11, x12, [x27, #-448]
    stp x13, x14, [x27, #-432]
    ldp x3, x4, [x29, #-384]
    ldp x5, x6, [x29, #-368]
    ldp x7, x8, [x29, #-352]
    ldp x9, x10, [x29, #-336]
    ldp x11, x12, [x29, #-320]
    ldp x13, x14, [x29, #-304]
    ldp x0, x1, [x27, #-384]
    ldp x2, x19, [x27, #-368]
    ldp x16, x17, [x27, #-352]
    asr x21, x17, #63
    subs x3, x3, x0
    sbcs x4, x4, x1
    sbcs x5, x5, x2
    sbcs x6, x6, x19
    sbcs x7, x7, x16
    sbcs x8, x8, x17
    sbcs x9, x9, x21
    sbcs x10, x10, x21
    sbcs x11, x11, x21
    sbcs x12, x12, x21
    sbcs x13, x13, x21
    sbcs x14, x14, x21
    extr x14, x14, x13, #63
    extr x13, x13, x12, #63
    extr x12, x12, x11, #63
    extr x11, x11, x10, #63
    extr x10, x10, x9, #63
    extr x9, x9, x8, #63
    extr x8, x8, x7, #63
    extr x7, x7, x6, #63
    extr x6, x6, x5, #63
    extr x5, x5, x4, #63
    extr x4, x4, x3, #63
    lsl x3, x3, #1
    add x0, x29, #-384
    ldp x16, x17, [x0, #0]
    ldp x19, x20, [x0, #16]
    ldp x21, x15, [x0, #32]
    ldp x23, x2, [x0, #48]
    adds x3, x3, x16
    adcs x4, x4, x17
    adcs x5, x5, x19
    adcs x6, x6, x20
    adcs x7, x7, x21
    adcs x8, x8, x15
    adcs x9, x9, x23
    adcs x10, x10, x2
    ldp x16, x17, [x0, #64]
    adcs x11, x11, x16
    adcs x12, x12, x17
    ldp x16, x17, [x0, #80]
    adcs x13, x13, x16
    adcs x14, x14, x17
    stp x3, x4, [x27, #-384]
    stp x5, x6, [x27, #-368]
    stp x7, x8, [x27, #-352]
    stp x9, x10, [x27, #-336]
    stp x11, x12, [x27, #-320]
    stp x13, x14, [x27, #-304]
    ldp x3, x4, [x28, #0]
    ldp x5, x6, [x28, #16]
    ldp x7, x8, [x28, #32]
    ldp x9, x10, [x28, #48]
    ldp x11, x12, [x28, #64]
    ldp x13, x14, [x28, #80]
    ldp x0, x1, [x25, #96]
    ldp x2, x19, [x25, #112]
    ldp x16, x17, [x25, #128]
    asr x21, x17, #63
    adds x3, x3, x0
    adcs x4, x4, x1
    adcs x5, x5, x2
    adcs x6, x6, x19
    adcs x7, x7, x16
    adcs x8, x8, x17
    adcs x9, x9, x21
    adcs x10, x10, x21
    adcs x11, x11, x21
    adcs x12, x12, x21
    adcs x13, x13, x21
    adcs x14, x14, x21
    extr x14, x14, x13, #63
    extr x13, x13, x12, #63
    extr x12, x12, x11, #63
    extr x11, x11, x10, #63
    extr x10, x10, x9, #63
    extr x9, x9, x8, #63
    extr x8, x8, x7, #63
    extr x7, x7, x6, #63
    extr x6, x6, x5, #63
    extr x5, x5, x4, #63
    extr x4, x4, x3, #63
    lsl x3, x3, #1
    ldp x16, x17, [x28, #0]
    ldp x19, x20, [x28, #16]
    ldp x21, x15, [x28, #32]
    ldp x23, x2, [x28, #48]
    adds x3, x3, x16
    adcs x4, x4, x17
    adcs x5, x5, x19
    adcs x6, x6, x20
    adcs x7, x7, x21
    adcs x8, x8, x15
    adcs x9, x9, x23
    adcs x10, x10, x2
    ldp x16, x17, [x28, #64]
    adcs x11, x11, x16
    adcs x12, x12, x17
    ldp x16, x17, [x28, #80]
    adcs x13, x13, x16
    adcs x14, x14, x17
    mov x0, x9
    mov x1, x10
    mov x19, x11
    mov x20, x12
    mov x21, x13
    mov x9, x14
    mov x23, xzr
    mov x2, x26
    ubfx x11, x0, #0, #48
    add x11, x2, x11, lsl #6
    ld64b x10, [x11]
    adds x3, x3, x10
    adcs x4, x4, x11
    adcs x5, x5, x12
    adcs x6, x6, x13
    adcs x7, x7, x14
    adcs x8, x8, x15
    adc x23, x23, x16
    add x2, x2, x30
    extr x11, x1, x0, #48
    ubfx x11, x11, #0, #48
    add x11, x2, x11, lsl #6
    ld64b x10, [x11]
    adds x3, x3, x10
    adcs x4, x4, x11
    adcs x5, x5, x12
    adcs x6, x6, x13
    adcs x7, x7, x14
    adcs x8, x8, x15
    adc x23, x23, x16
    add x2, x2, x30
    extr x11, x19, x1, #32
    ubfx x11, x11, #0, #48
    add x11, x2, x11, lsl #6
    ld64b x10, [x11]
    adds x3, x3, x10
    adcs x4, x4, x11
    adcs x5, x5, x12
    adcs x6, x6, x13
    adcs x7, x7, x14
    adcs x8, x8, x15
    adc x23, x23, x16
    add x2, x2, x30
    ubfx x11, x19, #16, #48
    add x11, x2, x11, lsl #6
    ld64b x10, [x11]
    adds x3, x3, x10
    adcs x4, x4, x11
    adcs x5, x5, x12
    adcs x6, x6, x13
    adcs x7, x7, x14
    adcs x8, x8, x15
    adc x23, x23, x16
    add x2, x2, x30
    ubfx x11, x20, #0, #48
    add x11, x2, x11, lsl #6
    ld64b x10, [x11]
    adds x3, x3, x10
    adcs x4, x4, x11
    adcs x5, x5, x12
    adcs x6, x6, x13
    adcs x7, x7, x14
    adcs x8, x8, x15
    adc x23, x23, x16
    add x2, x2, x30
    extr x11, x21, x20, #48
    ubfx x11, x11, #0, #48
    add x11, x2, x11, lsl #6
    ld64b x10, [x11]
    adds x3, x3, x10
    adcs x4, x4, x11
    adcs x5, x5, x12
    adcs x6, x6, x13
    adcs x7, x7, x14
    adcs x8, x8, x15
    adc x23, x23, x16
    add x2, x2, x30
    extr x11, x9, x21, #32
    ubfx x11, x11, #0, #48
    add x11, x2, x11, lsl #6
    ld64b x10, [x11]
    adds x3, x3, x10
    adcs x4, x4, x11
    adcs x5, x5, x12
    adcs x6, x6, x13
    adcs x7, x7, x14
    adcs x8, x8, x15
    adc x23, x23, x16
    add x2, x2, x30
    ubfx x11, x9, #16, #48
    add x11, x2, x11, lsl #6
    ld64b x10, [x11]
    adds x3, x3, x10
    adcs x4, x4, x11
    adcs x5, x5, x12
    adcs x6, x6, x13
    adcs x7, x7, x14
    adcs x8, x8, x15
    adc x23, x23, x16
    ldur x1, [x22, #-8]
    umulh x11, x8, x1
    madd x12, x23, x1, x11
    lsr x12, x12, #32
    add x1, x22, x12, lsl #6
    ld64b x10, [x1]
    subs x3, x3, x10
    sbcs x4, x4, x11
    sbcs x5, x5, x12
    sbcs x6, x6, x13
    sbcs x7, x7, x14
    sbcs x8, x8, x15
    sbcs x23, x23, x16
    ldr x1, [x22, #104]
    cmp x8, x1
    b.lo .Lcyclo16_sqr_w48_ri5_keep
    add x1, x22, #64
    ld64b x10, [x1]
    subs x3, x3, x10
    sbcs x4, x4, x11
    sbcs x5, x5, x12
    sbcs x6, x6, x13
    sbcs x7, x7, x14
    sbcs x8, x8, x15
    b.cs .Lcyclo16_sqr_w48_ri5_keep
    adds x3, x3, x10
    adcs x4, x4, x11
    adcs x5, x5, x12
    adcs x6, x6, x13
    adcs x7, x7, x14
    adcs x8, x8, x15
.Lcyclo16_sqr_w48_ri5_keep:
    tbnz x9, #63, .Lcyclo16_sqr_w48_ri5_neg
.Lcyclo16_sqr_w48_ri5_back:
    stp x3, x4, [x24, #96]
    stp x5, x6, [x24, #112]
    stp x7, x8, [x24, #128]
    ldp x3, x4, [x29, #-256]
    ldp x5, x6, [x29, #-240]
    ldp x7, x8, [x29, #-224]
    ldp x9, x10, [x29, #-208]
    ldp x11, x12, [x29, #-192]
    ldp x13, x14, [x29, #-176]
    ldp x0, x1, [x25, #144]
    ldp x2, x19, [x25, #160]
    ldp x16, x17, [x25, #176]
    asr x21, x17, #63
    adds x3, x3, x0
    adcs x4, x4, x1
    adcs x5, x5, x2
    adcs x6, x6, x19
    adcs x7, x7, x16
    adcs x8, x8, x17
    adcs x9, x9, x21
    adcs x10, x10, x21
    adcs x11, x11, x21
    adcs x12, x12, x21
    adcs x13, x13, x21
    adcs x14, x14, x21
    extr x14, x14, x13, #63
    extr x13, x13, x12, #63
    extr x12, x12, x11, #63
    extr x11, x11, x10, #63
    extr x10, x10, x9, #63
    extr x9, x9, x8, #63
    extr x8, x8, x7, #63
    extr x7, x7, x6, #63
    extr x6, x6, x5, #63
    extr x5, x5, x4, #63
    extr x4, x4, x3, #63
    lsl x3, x3, #1
    add x0, x29, #-256
    ldp x16, x17, [x0, #0]
    ldp x19, x20, [x0, #16]
    ldp x21, x15, [x0, #32]
    ldp x23, x2, [x0, #48]
    adds x3, x3, x16
    adcs x4, x4, x17
    adcs x5, x5, x19
    adcs x6, x6, x20
    adcs x7, x7, x21
    adcs x8, x8, x15
    adcs x9, x9, x23
    adcs x10, x10, x2
    ldp x16, x17, [x0, #64]
    adcs x11, x11, x16
    adcs x12, x12, x17
    ldp x16, x17, [x0, #80]
    adcs x13, x13, x16
    adcs x14, x14, x17
    mov x0, x9
    mov x1, x10
    mov x19, x11
    mov x20, x12
    mov x21, x13
    mov x9, x14
    mov x23, xzr
    mov x2, x26
    ubfx x11, x0, #0, #48
    add x11, x2, x11, lsl #6
    ld64b x10, [x11]
    adds x3, x3, x10
    adcs x4, x4, x11
    adcs x5, x5, x12
    adcs x6, x6, x13
    adcs x7, x7, x14
    adcs x8, x8, x15
    adc x23, x23, x16
    add x2, x2, x30
    extr x11, x1, x0, #48
    ubfx x11, x11, #0, #48
    add x11, x2, x11, lsl #6
    ld64b x10, [x11]
    adds x3, x3, x10
    adcs x4, x4, x11
    adcs x5, x5, x12
    adcs x6, x6, x13
    adcs x7, x7, x14
    adcs x8, x8, x15
    adc x23, x23, x16
    add x2, x2, x30
    extr x11, x19, x1, #32
    ubfx x11, x11, #0, #48
    add x11, x2, x11, lsl #6
    ld64b x10, [x11]
    adds x3, x3, x10
    adcs x4, x4, x11
    adcs x5, x5, x12
    adcs x6, x6, x13
    adcs x7, x7, x14
    adcs x8, x8, x15
    adc x23, x23, x16
    add x2, x2, x30
    ubfx x11, x19, #16, #48
    add x11, x2, x11, lsl #6
    ld64b x10, [x11]
    adds x3, x3, x10
    adcs x4, x4, x11
    adcs x5, x5, x12
    adcs x6, x6, x13
    adcs x7, x7, x14
    adcs x8, x8, x15
    adc x23, x23, x16
    add x2, x2, x30
    ubfx x11, x20, #0, #48
    add x11, x2, x11, lsl #6
    ld64b x10, [x11]
    adds x3, x3, x10
    adcs x4, x4, x11
    adcs x5, x5, x12
    adcs x6, x6, x13
    adcs x7, x7, x14
    adcs x8, x8, x15
    adc x23, x23, x16
    add x2, x2, x30
    extr x11, x21, x20, #48
    ubfx x11, x11, #0, #48
    add x11, x2, x11, lsl #6
    ld64b x10, [x11]
    adds x3, x3, x10
    adcs x4, x4, x11
    adcs x5, x5, x12
    adcs x6, x6, x13
    adcs x7, x7, x14
    adcs x8, x8, x15
    adc x23, x23, x16
    add x2, x2, x30
    extr x11, x9, x21, #32
    ubfx x11, x11, #0, #48
    add x11, x2, x11, lsl #6
    ld64b x10, [x11]
    adds x3, x3, x10
    adcs x4, x4, x11
    adcs x5, x5, x12
    adcs x6, x6, x13
    adcs x7, x7, x14
    adcs x8, x8, x15
    adc x23, x23, x16
    add x2, x2, x30
    ubfx x11, x9, #16, #48
    add x11, x2, x11, lsl #6
    ld64b x10, [x11]
    adds x3, x3, x10
    adcs x4, x4, x11
    adcs x5, x5, x12
    adcs x6, x6, x13
    adcs x7, x7, x14
    adcs x8, x8, x15
    adc x23, x23, x16
    ldur x1, [x22, #-8]
    umulh x11, x8, x1
    madd x12, x23, x1, x11
    lsr x12, x12, #32
    add x1, x22, x12, lsl #6
    ld64b x10, [x1]
    subs x3, x3, x10
    sbcs x4, x4, x11
    sbcs x5, x5, x12
    sbcs x6, x6, x13
    sbcs x7, x7, x14
    sbcs x8, x8, x15
    sbcs x23, x23, x16
    ldr x1, [x22, #104]
    cmp x8, x1
    b.lo .Lcyclo16_sqr_w48_ri6_keep
    add x1, x22, #64
    ld64b x10, [x1]
    subs x3, x3, x10
    sbcs x4, x4, x11
    sbcs x5, x5, x12
    sbcs x6, x6, x13
    sbcs x7, x7, x14
    sbcs x8, x8, x15
    b.cs .Lcyclo16_sqr_w48_ri6_keep
    adds x3, x3, x10
    adcs x4, x4, x11
    adcs x5, x5, x12
    adcs x6, x6, x13
    adcs x7, x7, x14
    adcs x8, x8, x15
.Lcyclo16_sqr_w48_ri6_keep:
    tbnz x9, #63, .Lcyclo16_sqr_w48_ri6_neg
.Lcyclo16_sqr_w48_ri6_back:
    stp x3, x4, [x24, #144]
    stp x5, x6, [x24, #160]
    stp x7, x8, [x24, #176]
    ldp x3, x4, [x28, #256]
    ldp x5, x6, [x28, #272]
    ldp x7, x8, [x28, #288]
    ldp x9, x10, [x28, #304]
    ldp x11, x12, [x28, #320]
    ldp x13, x14, [x28, #336]
    ldp x0, x1, [x27, #-256]
    ldp x2, x19, [x27, #-240]
    ldp x16, x17, [x27, #-224]
    asr x21, x17, #63
    subs x3, x3, x0
    sbcs x4, x4, x1
    sbcs x5, x5, x2
    sbcs x6, x6, x19
    sbcs x7, x7, x16
    sbcs x8, x8, x17
    sbcs x9, x9, x21
    sbcs x10, x10, x21
    sbcs x11, x11, x21
    sbcs x12, x12, x21
    sbcs x13, x13, x21
    sbcs x14, x14, x21
    extr x14, x14, x13, #63
    extr x13, x13, x12, #63
    extr x12, x12, x11, #63
    extr x11, x11, x10, #63
    extr x10, x10, x9, #63
    extr x9, x9, x8, #63
    extr x8, x8, x7, #63
    extr x7, x7, x6, #63
    extr x6, x6, x5, #63
    extr x5, x5, x4, #63
    extr x4, x4, x3, #63
    lsl x3, x3, #1
    add x0, x28, #256
    ldp x16, x17, [x0, #0]
    ldp x19, x20, [x0, #16]
    ldp x21, x15, [x0, #32]
    ldp x23, x2, [x0, #48]
    adds x3, x3, x16
    adcs x4, x4, x17
    adcs x5, x5, x19
    adcs x6, x6, x20
    adcs x7, x7, x21
    adcs x8, x8, x15
    adcs x9, x9, x23
    adcs x10, x10, x2
    ldp x16, x17, [x0, #64]
    adcs x11, x11, x16
    adcs x12, x12, x17
    ldp x16, x17, [x0, #80]
    adcs x13, x13, x16
    adcs x14, x14, x17
    stp x3, x4, [x27, #-256]
    stp x5, x6, [x27, #-240]
    stp x7, x8, [x27, #-224]
    stp x9, x10, [x27, #-208]
    stp x11, x12, [x27, #-192]
    stp x13, x14, [x27, #-176]
    add x1, x27, #512
    ldp x3, x4, [x1, #0]
    ldp x5, x6, [x1, #16]
    ldp x7, x8, [x1, #32]
    ldp x9, x10, [x1, #48]
    ldp x11, x12, [x1, #64]
    ldp x13, x14, [x1, #80]
    ldp x0, x1, [x27, #-128]
    ldp x2, x19, [x27, #-112]
    ldp x16, x17, [x27, #-96]
    asr x21, x17, #63
    subs x3, x3, x0
    sbcs x4, x4, x1
    sbcs x5, x5, x2
    sbcs x6, x6, x19
    sbcs x7, x7, x16
    sbcs x8, x8, x17
    sbcs x9, x9, x21
    sbcs x10, x10, x21
    sbcs x11, x11, x21
    sbcs x12, x12, x21
    sbcs x13, x13, x21
    sbcs x14, x14, x21
    extr x14, x14, x13, #63
    extr x13, x13, x12, #63
    extr x12, x12, x11, #63
    extr x11, x11, x10, #63
    extr x10, x10, x9, #63
    extr x9, x9, x8, #63
    extr x8, x8, x7, #63
    extr x7, x7, x6, #63
    extr x6, x6, x5, #63
    extr x5, x5, x4, #63
    extr x4, x4, x3, #63
    lsl x3, x3, #1
    add x1, x27, #512
    ldp x16, x17, [x1, #0]
    ldp x19, x20, [x1, #16]
    ldp x21, x15, [x1, #32]
    ldp x23, x2, [x1, #48]
    adds x3, x3, x16
    adcs x4, x4, x17
    adcs x5, x5, x19
    adcs x6, x6, x20
    adcs x7, x7, x21
    adcs x8, x8, x15
    adcs x9, x9, x23
    adcs x10, x10, x2
    ldp x16, x17, [x1, #64]
    adcs x11, x11, x16
    adcs x12, x12, x17
    ldp x16, x17, [x1, #80]
    adcs x13, x13, x16
    adcs x14, x14, x17
    stp x3, x4, [x27, #-128]
    stp x5, x6, [x27, #-112]
    stp x7, x8, [x27, #-96]
    stp x9, x10, [x27, #-80]
    stp x11, x12, [x27, #-64]
    stp x13, x14, [x27, #-48]
    ldp x3, x4, [x28, #384]
