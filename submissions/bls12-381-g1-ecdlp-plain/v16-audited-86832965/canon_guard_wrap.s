// Retargeted clean-room canonical <p guards for slim17/v5 W48 production symbols; KCM guard validates ctx->xvec 12 coords.
// Original work derived from cr-canon-guard/cr-integrate17 cleanroom guard template.
.text
.align 2
.global canon_check_w8
.type canon_check_w8, %function
canon_check_w8:
    adr x6, .Lcanon_p
    ldp x8, x9, [x6, #0]
    ldp x10, x11, [x6, #16]
    ldp x12, x13, [x6, #32]
    mov x14, x0
    mov x15, x1
    cbz x15, .Lcc_ok
.Lcc_loop:
    ldp x4, x5, [x14, #0]
    subs x4, x4, x8
    sbcs x5, x5, x9
    ldp x4, x5, [x14, #16]
    sbcs x4, x4, x10
    sbcs x5, x5, x11
    ldp x4, x5, [x14, #32]
    sbcs x4, x4, x12
    sbcs x5, x5, x13
    b.cs .Lcc_fail
    add x14, x14, #48
    subs x15, x15, #1
    b.ne .Lcc_loop
.Lcc_ok:
    mov x0, #0
    ret
.Lcc_fail:
    mov x0, #1
    ret
.size canon_check_w8, .-canon_check_w8
.align 2
.global leaf16_eval5_red384_w48_g
.type leaf16_eval5_red384_w48_g, %function
leaf16_eval5_red384_w48_g:
    adr x6, .Lcanon_p
    ldp x8, x9, [x6, #0]
    ldp x10, x11, [x6, #16]
    ldp x12, x13, [x6, #32]
    mov x14, x1
    add x15, x14, #288
    ldp x4, x5, [x14, #0]
    subs x4, x4, x8
    sbcs x5, x5, x9
    ldp x4, x5, [x14, #16]
    sbcs x4, x4, x10
    sbcs x5, x5, x11
    ldp x4, x5, [x14, #32]
    sbcs x4, x4, x12
    sbcs x5, x5, x13
    b.cs .Lcg_fail_leaf16_eval5_red384_w48_g
    ldp x4, x5, [x14, #48]
    subs x4, x4, x8
    sbcs x5, x5, x9
    ldp x4, x5, [x14, #64]
    sbcs x4, x4, x10
    sbcs x5, x5, x11
    ldp x4, x5, [x14, #80]
    sbcs x4, x4, x12
    sbcs x5, x5, x13
    b.cs .Lcg_fail_leaf16_eval5_red384_w48_g
    ldp x4, x5, [x14, #96]
    subs x4, x4, x8
    sbcs x5, x5, x9
    ldp x4, x5, [x14, #112]
    sbcs x4, x4, x10
    sbcs x5, x5, x11
    ldp x4, x5, [x14, #128]
    sbcs x4, x4, x12
    sbcs x5, x5, x13
    b.cs .Lcg_fail_leaf16_eval5_red384_w48_g
    ldp x4, x5, [x14, #144]
    subs x4, x4, x8
    sbcs x5, x5, x9
    ldp x4, x5, [x14, #160]
    sbcs x4, x4, x10
    sbcs x5, x5, x11
    ldp x4, x5, [x14, #176]
    sbcs x4, x4, x12
    sbcs x5, x5, x13
    b.cs .Lcg_fail_leaf16_eval5_red384_w48_g
    ldp x4, x5, [x14, #192]
    subs x4, x4, x8
    sbcs x5, x5, x9
    ldp x4, x5, [x14, #208]
    sbcs x4, x4, x10
    sbcs x5, x5, x11
    ldp x4, x5, [x14, #224]
    sbcs x4, x4, x12
    sbcs x5, x5, x13
    b.cs .Lcg_fail_leaf16_eval5_red384_w48_g
    ldp x4, x5, [x14, #240]
    subs x4, x4, x8
    sbcs x5, x5, x9
    ldp x4, x5, [x14, #256]
    sbcs x4, x4, x10
    sbcs x5, x5, x11
    ldp x4, x5, [x14, #272]
    sbcs x4, x4, x12
    sbcs x5, x5, x13
    b.cs .Lcg_fail_leaf16_eval5_red384_w48_g
    ldp x4, x5, [x15, #0]
    subs x4, x4, x8
    sbcs x5, x5, x9
    ldp x4, x5, [x15, #16]
    sbcs x4, x4, x10
    sbcs x5, x5, x11
    ldp x4, x5, [x15, #32]
    sbcs x4, x4, x12
    sbcs x5, x5, x13
    b.cs .Lcg_fail_leaf16_eval5_red384_w48_g
    ldp x4, x5, [x15, #48]
    subs x4, x4, x8
    sbcs x5, x5, x9
    ldp x4, x5, [x15, #64]
    sbcs x4, x4, x10
    sbcs x5, x5, x11
    ldp x4, x5, [x15, #80]
    sbcs x4, x4, x12
    sbcs x5, x5, x13
    b.cs .Lcg_fail_leaf16_eval5_red384_w48_g
    ldp x4, x5, [x15, #96]
    subs x4, x4, x8
    sbcs x5, x5, x9
    ldp x4, x5, [x15, #112]
    sbcs x4, x4, x10
    sbcs x5, x5, x11
    ldp x4, x5, [x15, #128]
    sbcs x4, x4, x12
    sbcs x5, x5, x13
    b.cs .Lcg_fail_leaf16_eval5_red384_w48_g
    ldp x4, x5, [x15, #144]
    subs x4, x4, x8
    sbcs x5, x5, x9
    ldp x4, x5, [x15, #160]
    sbcs x4, x4, x10
    sbcs x5, x5, x11
    ldp x4, x5, [x15, #176]
    sbcs x4, x4, x12
    sbcs x5, x5, x13
    b.cs .Lcg_fail_leaf16_eval5_red384_w48_g
    ldp x4, x5, [x15, #192]
    subs x4, x4, x8
    sbcs x5, x5, x9
    ldp x4, x5, [x15, #208]
    sbcs x4, x4, x10
    sbcs x5, x5, x11
    ldp x4, x5, [x15, #224]
    sbcs x4, x4, x12
    sbcs x5, x5, x13
    b.cs .Lcg_fail_leaf16_eval5_red384_w48_g
    ldp x4, x5, [x15, #240]
    subs x4, x4, x8
    sbcs x5, x5, x9
    ldp x4, x5, [x15, #256]
    sbcs x4, x4, x10
    sbcs x5, x5, x11
    ldp x4, x5, [x15, #272]
    sbcs x4, x4, x12
    sbcs x5, x5, x13
    b.cs .Lcg_fail_leaf16_eval5_red384_w48_g
    mov x14, x2
    add x15, x14, #288
    ldp x4, x5, [x14, #0]
    subs x4, x4, x8
    sbcs x5, x5, x9
    ldp x4, x5, [x14, #16]
    sbcs x4, x4, x10
    sbcs x5, x5, x11
    ldp x4, x5, [x14, #32]
    sbcs x4, x4, x12
    sbcs x5, x5, x13
    b.cs .Lcg_fail_leaf16_eval5_red384_w48_g
    ldp x4, x5, [x14, #48]
    subs x4, x4, x8
    sbcs x5, x5, x9
    ldp x4, x5, [x14, #64]
    sbcs x4, x4, x10
    sbcs x5, x5, x11
    ldp x4, x5, [x14, #80]
    sbcs x4, x4, x12
    sbcs x5, x5, x13
    b.cs .Lcg_fail_leaf16_eval5_red384_w48_g
    ldp x4, x5, [x14, #96]
    subs x4, x4, x8
    sbcs x5, x5, x9
    ldp x4, x5, [x14, #112]
    sbcs x4, x4, x10
    sbcs x5, x5, x11
    ldp x4, x5, [x14, #128]
    sbcs x4, x4, x12
    sbcs x5, x5, x13
    b.cs .Lcg_fail_leaf16_eval5_red384_w48_g
    ldp x4, x5, [x14, #144]
    subs x4, x4, x8
    sbcs x5, x5, x9
    ldp x4, x5, [x14, #160]
    sbcs x4, x4, x10
    sbcs x5, x5, x11
    ldp x4, x5, [x14, #176]
    sbcs x4, x4, x12
    sbcs x5, x5, x13
    b.cs .Lcg_fail_leaf16_eval5_red384_w48_g
    ldp x4, x5, [x14, #192]
    subs x4, x4, x8
    sbcs x5, x5, x9
    ldp x4, x5, [x14, #208]
    sbcs x4, x4, x10
    sbcs x5, x5, x11
    ldp x4, x5, [x14, #224]
    sbcs x4, x4, x12
    sbcs x5, x5, x13
    b.cs .Lcg_fail_leaf16_eval5_red384_w48_g
    ldp x4, x5, [x14, #240]
    subs x4, x4, x8
    sbcs x5, x5, x9
    ldp x4, x5, [x14, #256]
    sbcs x4, x4, x10
    sbcs x5, x5, x11
    ldp x4, x5, [x14, #272]
    sbcs x4, x4, x12
    sbcs x5, x5, x13
    b.cs .Lcg_fail_leaf16_eval5_red384_w48_g
    ldp x4, x5, [x15, #0]
    subs x4, x4, x8
    sbcs x5, x5, x9
    ldp x4, x5, [x15, #16]
    sbcs x4, x4, x10
    sbcs x5, x5, x11
    ldp x4, x5, [x15, #32]
    sbcs x4, x4, x12
    sbcs x5, x5, x13
    b.cs .Lcg_fail_leaf16_eval5_red384_w48_g
    ldp x4, x5, [x15, #48]
    subs x4, x4, x8
    sbcs x5, x5, x9
    ldp x4, x5, [x15, #64]
    sbcs x4, x4, x10
    sbcs x5, x5, x11
    ldp x4, x5, [x15, #80]
    sbcs x4, x4, x12
    sbcs x5, x5, x13
    b.cs .Lcg_fail_leaf16_eval5_red384_w48_g
    ldp x4, x5, [x15, #96]
    subs x4, x4, x8
    sbcs x5, x5, x9
    ldp x4, x5, [x15, #112]
    sbcs x4, x4, x10
    sbcs x5, x5, x11
    ldp x4, x5, [x15, #128]
    sbcs x4, x4, x12
    sbcs x5, x5, x13
    b.cs .Lcg_fail_leaf16_eval5_red384_w48_g
    ldp x4, x5, [x15, #144]
    subs x4, x4, x8
    sbcs x5, x5, x9
    ldp x4, x5, [x15, #160]
    sbcs x4, x4, x10
    sbcs x5, x5, x11
    ldp x4, x5, [x15, #176]
    sbcs x4, x4, x12
    sbcs x5, x5, x13
    b.cs .Lcg_fail_leaf16_eval5_red384_w48_g
    ldp x4, x5, [x15, #192]
    subs x4, x4, x8
    sbcs x5, x5, x9
    ldp x4, x5, [x15, #208]
    sbcs x4, x4, x10
    sbcs x5, x5, x11
    ldp x4, x5, [x15, #224]
    sbcs x4, x4, x12
    sbcs x5, x5, x13
    b.cs .Lcg_fail_leaf16_eval5_red384_w48_g
    ldp x4, x5, [x15, #240]
    subs x4, x4, x8
    sbcs x5, x5, x9
    ldp x4, x5, [x15, #256]
    sbcs x4, x4, x10
    sbcs x5, x5, x11
    ldp x4, x5, [x15, #272]
    sbcs x4, x4, x12
    sbcs x5, x5, x13
    b.cs .Lcg_fail_leaf16_eval5_red384_w48_g
    sub sp, sp, #16
    str x30, [sp]
    bl leaf16_eval5_red384_w48
    mov x0, #0
    ldr x30, [sp]
    add sp, sp, #16
    ret
.Lcg_fail_leaf16_eval5_red384_w48_g:
    mov x0, #1
    ret
.size leaf16_eval5_red384_w48_g, .-leaf16_eval5_red384_w48_g
.align 2
.global cyclo16_sqr_w48_g
.type cyclo16_sqr_w48_g, %function
cyclo16_sqr_w48_g:
    adr x6, .Lcanon_p
    ldp x8, x9, [x6, #0]
    ldp x10, x11, [x6, #16]
    ldp x12, x13, [x6, #32]
    mov x14, x1
    add x15, x14, #288
    ldp x4, x5, [x14, #0]
    subs x4, x4, x8
    sbcs x5, x5, x9
    ldp x4, x5, [x14, #16]
    sbcs x4, x4, x10
    sbcs x5, x5, x11
    ldp x4, x5, [x14, #32]
    sbcs x4, x4, x12
    sbcs x5, x5, x13
    b.cs .Lcg_fail_cyclo16_sqr_w48_g
    ldp x4, x5, [x14, #48]
    subs x4, x4, x8
    sbcs x5, x5, x9
    ldp x4, x5, [x14, #64]
    sbcs x4, x4, x10
    sbcs x5, x5, x11
    ldp x4, x5, [x14, #80]
    sbcs x4, x4, x12
    sbcs x5, x5, x13
    b.cs .Lcg_fail_cyclo16_sqr_w48_g
    ldp x4, x5, [x14, #96]
    subs x4, x4, x8
    sbcs x5, x5, x9
    ldp x4, x5, [x14, #112]
    sbcs x4, x4, x10
    sbcs x5, x5, x11
    ldp x4, x5, [x14, #128]
    sbcs x4, x4, x12
    sbcs x5, x5, x13
    b.cs .Lcg_fail_cyclo16_sqr_w48_g
    ldp x4, x5, [x14, #144]
    subs x4, x4, x8
    sbcs x5, x5, x9
    ldp x4, x5, [x14, #160]
    sbcs x4, x4, x10
    sbcs x5, x5, x11
    ldp x4, x5, [x14, #176]
    sbcs x4, x4, x12
    sbcs x5, x5, x13
    b.cs .Lcg_fail_cyclo16_sqr_w48_g
    ldp x4, x5, [x14, #192]
    subs x4, x4, x8
    sbcs x5, x5, x9
    ldp x4, x5, [x14, #208]
    sbcs x4, x4, x10
    sbcs x5, x5, x11
    ldp x4, x5, [x14, #224]
    sbcs x4, x4, x12
    sbcs x5, x5, x13
    b.cs .Lcg_fail_cyclo16_sqr_w48_g
    ldp x4, x5, [x14, #240]
    subs x4, x4, x8
    sbcs x5, x5, x9
    ldp x4, x5, [x14, #256]
    sbcs x4, x4, x10
    sbcs x5, x5, x11
    ldp x4, x5, [x14, #272]
    sbcs x4, x4, x12
    sbcs x5, x5, x13
    b.cs .Lcg_fail_cyclo16_sqr_w48_g
    ldp x4, x5, [x15, #0]
    subs x4, x4, x8
    sbcs x5, x5, x9
    ldp x4, x5, [x15, #16]
    sbcs x4, x4, x10
    sbcs x5, x5, x11
    ldp x4, x5, [x15, #32]
    sbcs x4, x4, x12
    sbcs x5, x5, x13
    b.cs .Lcg_fail_cyclo16_sqr_w48_g
    ldp x4, x5, [x15, #48]
    subs x4, x4, x8
    sbcs x5, x5, x9
    ldp x4, x5, [x15, #64]
    sbcs x4, x4, x10
    sbcs x5, x5, x11
    ldp x4, x5, [x15, #80]
    sbcs x4, x4, x12
    sbcs x5, x5, x13
    b.cs .Lcg_fail_cyclo16_sqr_w48_g
    ldp x4, x5, [x15, #96]
    subs x4, x4, x8
    sbcs x5, x5, x9
    ldp x4, x5, [x15, #112]
    sbcs x4, x4, x10
    sbcs x5, x5, x11
    ldp x4, x5, [x15, #128]
    sbcs x4, x4, x12
    sbcs x5, x5, x13
    b.cs .Lcg_fail_cyclo16_sqr_w48_g
    ldp x4, x5, [x15, #144]
    subs x4, x4, x8
    sbcs x5, x5, x9
    ldp x4, x5, [x15, #160]
    sbcs x4, x4, x10
    sbcs x5, x5, x11
    ldp x4, x5, [x15, #176]
    sbcs x4, x4, x12
    sbcs x5, x5, x13
    b.cs .Lcg_fail_cyclo16_sqr_w48_g
    ldp x4, x5, [x15, #192]
    subs x4, x4, x8
    sbcs x5, x5, x9
    ldp x4, x5, [x15, #208]
    sbcs x4, x4, x10
    sbcs x5, x5, x11
    ldp x4, x5, [x15, #224]
    sbcs x4, x4, x12
    sbcs x5, x5, x13
    b.cs .Lcg_fail_cyclo16_sqr_w48_g
    ldp x4, x5, [x15, #240]
    subs x4, x4, x8
    sbcs x5, x5, x9
    ldp x4, x5, [x15, #256]
    sbcs x4, x4, x10
    sbcs x5, x5, x11
    ldp x4, x5, [x15, #272]
    sbcs x4, x4, x12
    sbcs x5, x5, x13
    b.cs .Lcg_fail_cyclo16_sqr_w48_g
    sub sp, sp, #16
    str x30, [sp]
    bl cyclo16_sqr_w48
    mov x0, #0
    ldr x30, [sp]
    add sp, sp, #16
    ret
.Lcg_fail_cyclo16_sqr_w48_g:
    mov x0, #1
    ret
.size cyclo16_sqr_w48_g, .-cyclo16_sqr_w48_g
.align 2
.global wsd16_kummer_w48_g
.type wsd16_kummer_w48_g, %function
wsd16_kummer_w48_g:
    adr x6, .Lcanon_p
    ldp x8, x9, [x6, #0]
    ldp x10, x11, [x6, #16]
    ldp x12, x13, [x6, #32]
    mov x14, x1
    add x15, x14, #288
    ldp x4, x5, [x14, #0]
    subs x4, x4, x8
    sbcs x5, x5, x9
    ldp x4, x5, [x14, #16]
    sbcs x4, x4, x10
    sbcs x5, x5, x11
    ldp x4, x5, [x14, #32]
    sbcs x4, x4, x12
    sbcs x5, x5, x13
    b.cs .Lcg_fail_wsd16_kummer_w48_g
    ldp x4, x5, [x14, #48]
    subs x4, x4, x8
    sbcs x5, x5, x9
    ldp x4, x5, [x14, #64]
    sbcs x4, x4, x10
    sbcs x5, x5, x11
    ldp x4, x5, [x14, #80]
    sbcs x4, x4, x12
    sbcs x5, x5, x13
    b.cs .Lcg_fail_wsd16_kummer_w48_g
    ldp x4, x5, [x14, #96]
    subs x4, x4, x8
    sbcs x5, x5, x9
    ldp x4, x5, [x14, #112]
    sbcs x4, x4, x10
    sbcs x5, x5, x11
    ldp x4, x5, [x14, #128]
    sbcs x4, x4, x12
    sbcs x5, x5, x13
    b.cs .Lcg_fail_wsd16_kummer_w48_g
    ldp x4, x5, [x14, #144]
    subs x4, x4, x8
    sbcs x5, x5, x9
    ldp x4, x5, [x14, #160]
    sbcs x4, x4, x10
    sbcs x5, x5, x11
    ldp x4, x5, [x14, #176]
    sbcs x4, x4, x12
    sbcs x5, x5, x13
    b.cs .Lcg_fail_wsd16_kummer_w48_g
    ldp x4, x5, [x14, #192]
    subs x4, x4, x8
    sbcs x5, x5, x9
    ldp x4, x5, [x14, #208]
    sbcs x4, x4, x10
    sbcs x5, x5, x11
    ldp x4, x5, [x14, #224]
    sbcs x4, x4, x12
    sbcs x5, x5, x13
    b.cs .Lcg_fail_wsd16_kummer_w48_g
    ldp x4, x5, [x14, #240]
    subs x4, x4, x8
    sbcs x5, x5, x9
    ldp x4, x5, [x14, #256]
    sbcs x4, x4, x10
    sbcs x5, x5, x11
    ldp x4, x5, [x14, #272]
    sbcs x4, x4, x12
    sbcs x5, x5, x13
    b.cs .Lcg_fail_wsd16_kummer_w48_g
    ldp x4, x5, [x15, #0]
    subs x4, x4, x8
    sbcs x5, x5, x9
    ldp x4, x5, [x15, #16]
    sbcs x4, x4, x10
    sbcs x5, x5, x11
    ldp x4, x5, [x15, #32]
    sbcs x4, x4, x12
    sbcs x5, x5, x13
    b.cs .Lcg_fail_wsd16_kummer_w48_g
    ldp x4, x5, [x15, #48]
    subs x4, x4, x8
    sbcs x5, x5, x9
    ldp x4, x5, [x15, #64]
    sbcs x4, x4, x10
    sbcs x5, x5, x11
    ldp x4, x5, [x15, #80]
    sbcs x4, x4, x12
    sbcs x5, x5, x13
    b.cs .Lcg_fail_wsd16_kummer_w48_g
    ldp x4, x5, [x15, #96]
    subs x4, x4, x8
    sbcs x5, x5, x9
    ldp x4, x5, [x15, #112]
    sbcs x4, x4, x10
    sbcs x5, x5, x11
    ldp x4, x5, [x15, #128]
    sbcs x4, x4, x12
    sbcs x5, x5, x13
    b.cs .Lcg_fail_wsd16_kummer_w48_g
    ldp x4, x5, [x15, #144]
    subs x4, x4, x8
    sbcs x5, x5, x9
    ldp x4, x5, [x15, #160]
    sbcs x4, x4, x10
    sbcs x5, x5, x11
    ldp x4, x5, [x15, #176]
    sbcs x4, x4, x12
    sbcs x5, x5, x13
    b.cs .Lcg_fail_wsd16_kummer_w48_g
    ldp x4, x5, [x15, #192]
    subs x4, x4, x8
    sbcs x5, x5, x9
    ldp x4, x5, [x15, #208]
    sbcs x4, x4, x10
    sbcs x5, x5, x11
    ldp x4, x5, [x15, #224]
    sbcs x4, x4, x12
    sbcs x5, x5, x13
    b.cs .Lcg_fail_wsd16_kummer_w48_g
    ldp x4, x5, [x15, #240]
    subs x4, x4, x8
    sbcs x5, x5, x9
    ldp x4, x5, [x15, #256]
    sbcs x4, x4, x10
    sbcs x5, x5, x11
    ldp x4, x5, [x15, #272]
    sbcs x4, x4, x12
    sbcs x5, x5, x13
    b.cs .Lcg_fail_wsd16_kummer_w48_g
    sub sp, sp, #16
    str x30, [sp]
    bl wsd16_kummer_w48
    mov x0, #0
    ldr x30, [sp]
    add sp, sp, #16
    ret
.Lcg_fail_wsd16_kummer_w48_g:
    mov x0, #1
    ret
.size wsd16_kummer_w48_g, .-wsd16_kummer_w48_g
.align 2
.global kcm20_cycloref2358_w48_g
.type kcm20_cycloref2358_w48_g, %function
kcm20_cycloref2358_w48_g:
    adr x6, .Lcanon_p
    ldp x8, x9, [x6, #0]
    ldp x10, x11, [x6, #16]
    ldp x12, x13, [x6, #32]
    ldr x14, [x0]
    add x15, x14, #288
    ldp x4, x5, [x14, #0]
    subs x4, x4, x8
    sbcs x5, x5, x9
    ldp x4, x5, [x14, #16]
    sbcs x4, x4, x10
    sbcs x5, x5, x11
    ldp x4, x5, [x14, #32]
    sbcs x4, x4, x12
    sbcs x5, x5, x13
    b.cs .Lcg_fail_kcm20_cycloref2358_w48_g
    ldp x4, x5, [x14, #48]
    subs x4, x4, x8
    sbcs x5, x5, x9
    ldp x4, x5, [x14, #64]
    sbcs x4, x4, x10
    sbcs x5, x5, x11
    ldp x4, x5, [x14, #80]
    sbcs x4, x4, x12
    sbcs x5, x5, x13
    b.cs .Lcg_fail_kcm20_cycloref2358_w48_g
    ldp x4, x5, [x14, #96]
    subs x4, x4, x8
    sbcs x5, x5, x9
    ldp x4, x5, [x14, #112]
    sbcs x4, x4, x10
    sbcs x5, x5, x11
    ldp x4, x5, [x14, #128]
    sbcs x4, x4, x12
    sbcs x5, x5, x13
    b.cs .Lcg_fail_kcm20_cycloref2358_w48_g
    ldp x4, x5, [x14, #144]
    subs x4, x4, x8
    sbcs x5, x5, x9
    ldp x4, x5, [x14, #160]
    sbcs x4, x4, x10
    sbcs x5, x5, x11
    ldp x4, x5, [x14, #176]
    sbcs x4, x4, x12
    sbcs x5, x5, x13
    b.cs .Lcg_fail_kcm20_cycloref2358_w48_g
    ldp x4, x5, [x14, #192]
    subs x4, x4, x8
    sbcs x5, x5, x9
    ldp x4, x5, [x14, #208]
    sbcs x4, x4, x10
    sbcs x5, x5, x11
    ldp x4, x5, [x14, #224]
    sbcs x4, x4, x12
    sbcs x5, x5, x13
    b.cs .Lcg_fail_kcm20_cycloref2358_w48_g
    ldp x4, x5, [x14, #240]
    subs x4, x4, x8
    sbcs x5, x5, x9
    ldp x4, x5, [x14, #256]
    sbcs x4, x4, x10
    sbcs x5, x5, x11
    ldp x4, x5, [x14, #272]
    sbcs x4, x4, x12
    sbcs x5, x5, x13
    b.cs .Lcg_fail_kcm20_cycloref2358_w48_g
    ldp x4, x5, [x15, #0]
    subs x4, x4, x8
    sbcs x5, x5, x9
    ldp x4, x5, [x15, #16]
    sbcs x4, x4, x10
    sbcs x5, x5, x11
    ldp x4, x5, [x15, #32]
    sbcs x4, x4, x12
    sbcs x5, x5, x13
    b.cs .Lcg_fail_kcm20_cycloref2358_w48_g
    ldp x4, x5, [x15, #48]
    subs x4, x4, x8
    sbcs x5, x5, x9
    ldp x4, x5, [x15, #64]
    sbcs x4, x4, x10
    sbcs x5, x5, x11
    ldp x4, x5, [x15, #80]
    sbcs x4, x4, x12
    sbcs x5, x5, x13
    b.cs .Lcg_fail_kcm20_cycloref2358_w48_g
    ldp x4, x5, [x15, #96]
    subs x4, x4, x8
    sbcs x5, x5, x9
    ldp x4, x5, [x15, #112]
    sbcs x4, x4, x10
    sbcs x5, x5, x11
    ldp x4, x5, [x15, #128]
    sbcs x4, x4, x12
    sbcs x5, x5, x13
    b.cs .Lcg_fail_kcm20_cycloref2358_w48_g
    ldp x4, x5, [x15, #144]
    subs x4, x4, x8
    sbcs x5, x5, x9
    ldp x4, x5, [x15, #160]
    sbcs x4, x4, x10
    sbcs x5, x5, x11
    ldp x4, x5, [x15, #176]
    sbcs x4, x4, x12
    sbcs x5, x5, x13
    b.cs .Lcg_fail_kcm20_cycloref2358_w48_g
    ldp x4, x5, [x15, #192]
    subs x4, x4, x8
    sbcs x5, x5, x9
    ldp x4, x5, [x15, #208]
    sbcs x4, x4, x10
    sbcs x5, x5, x11
    ldp x4, x5, [x15, #224]
    sbcs x4, x4, x12
    sbcs x5, x5, x13
    b.cs .Lcg_fail_kcm20_cycloref2358_w48_g
    ldp x4, x5, [x15, #240]
    subs x4, x4, x8
    sbcs x5, x5, x9
    ldp x4, x5, [x15, #256]
    sbcs x4, x4, x10
    sbcs x5, x5, x11
    ldp x4, x5, [x15, #272]
    sbcs x4, x4, x12
    sbcs x5, x5, x13
    b.cs .Lcg_fail_kcm20_cycloref2358_w48_g
    sub sp, sp, #16
    str x30, [sp]
    bl kcm20_cycloref2358_w48
    mov x0, #0
    ldr x30, [sp]
    add sp, sp, #16
    ret
.Lcg_fail_kcm20_cycloref2358_w48_g:
    mov x0, #1
    ret
.size kcm20_cycloref2358_w48_g, .-kcm20_cycloref2358_w48_g

.section .rodata
.align 3
.Lcanon_p:
    .quad 0xb9feffffffffaaab
    .quad 0x1eabfffeb153ffff
    .quad 0x6730d2a0f6b0f624
    .quad 0x64774b84f38512bf
    .quad 0x4b1ba7b6434bacd7
    .quad 0x1a0111ea397fe69a
