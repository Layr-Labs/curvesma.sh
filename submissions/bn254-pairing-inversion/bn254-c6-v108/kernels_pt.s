.arch armv8.7-a+ls64
.text
.set CW,26
.set PB,28
.set CW3,24
.set EB,26
.set NMAXPOS,128
.set KKEY,96
.set OFFKEY,48
.set NF,32-CW
.set PBITS,38-PB
.set NF3,32-CW3
.set EBITS,38-EB
.set E3CELLSH,EBITS+1
.set DIRF1SH,NF+PBITS
.set SLOTN,NMAXPOS+1
.set NULLSLOT,NMAXPOS
.set LASTADD,SLOTN
.set SPANK,KKEY*2*SLOTN
.set REGBYTES,8*3*SPANK
.set NTWA,(NMAXPOS+2)/3+(NMAXPOS+1)/3
.set NTWS,(NMAXPOS+2)/3
.set NSA1,(NMAXPOS+1)/3+NMAXPOS/3
.set NSS1,(NMAXPOS+1)/3
.set NSS2,NMAXPOS/3
.if (KKEY-3) > (NMAXPOS-1)
.error "KKEY-3 must not exceed NMAXPOS-1"
.endif
.if (OFFKEY % 3) != 0
.error "OFFKEY must be a multiple of 3"
.endif
.if (KKEY % 6) != 0
.error "KKEY must be a multiple of 6"
.endif
.if ((KKEY*2*SLOTN) % 8) != 0
.error "KKEY*2*(NMAXPOS+1) must be a multiple of 8"
.endif
.if (NF+PBITS) > 30
.error "directory index field (NF+PBITS) must be <= 30 bits"
.endif
.if (1<<NF) > 1020
.error "2^NF must be <= 1020 (scratch bytemap)"
.endif
.if (KKEY*(NMAXPOS+SLOTN)) > 65535
.error "key constants must fit a 16-bit immediate"
.endif
.altmacro
.set _gid,0
.macro ROWDISP
ldp x2,x5,[x19],#16
ldr x9,[x19],#8
add x2,x2,x24
add x5,x5,x25
ldr x8,[x6,x9,lsl #3]
br x8
.endm
.macro ES f,da,ob
.if \da == 1
add x2,x2,x26
.elseif \da == 2
add x2,x2,x26,lsl #1
.elseif \da == 3
add x2,x2,x12
.endif
ldadd x1,x0,[x2]
.if \ob == 0
ldr x3,[x5]
.elseif \ob == 1
ldr x3,[x5,x27]
.elseif \ob == 2
ldr x3,[x5,x11]
.elseif \ob == 3
ldr x3,[x5,x13]
.elseif \ob == 4
ldr x3,[x5,x15]
.elseif \ob == 5
ldr x3,[x5,x17]
.elseif \ob == 6
ldr x3,[x5,x16]
.elseif \ob == 7
ldr x3,[x5,x4]
.elseif \ob == 8
ldr x3,[x5,x27,lsl #3]
.endif
str x3,[x0]
.if \f == 9
E9CHK %_gid
.set _gid,_gid + 1
.endif
.endm
.macro ADV9 fam
.if \fam == 0 || \fam == 2 || \fam == 4 || \fam == 6
add x2,x2,x26
.elseif \fam == 1 || \fam == 5
add x2,x2,x26,lsl #1
.else
add x2,x2,x12
.endif
add x5,x5,x14
.endm
.macro E9CHK id
tbnz x0,#15,.Lpf_\id
.Lpc_\id:
.endm
.macro E9FLUSH id
.Lpf_\id:
adr x9,.Lpc_\id
b pt_flush_sync
.endm
.macro STUBS first,n
.set _c,\first
.rept \n
E9FLUSH %_c
.set _c,_c + 1
.endr
.endm
.macro TAIL ell
.if \ell == 0
ROWDISP
.else
b .Lp_top2
.endif
.endm
.macro LBLT f,ell,fam,k
.Lpt\f\ell\()_\fam\()_\k:
.endm
.macro BLK_FAM f,fam,cnt
.if \fam == 0
.if \cnt >= 1
ES \f,0,0
.endif
.if \cnt >= 2
ES \f,1,1
.endif
.if \cnt >= 3
ES \f,1,2
.endif
.if \cnt >= 4
ES \f,1,3
.endif
.if \cnt >= 5
ES \f,1,4
.endif
.if \cnt >= 6
ES \f,1,5
.endif
.if \cnt >= 7
ES \f,1,6
.endif
.if \cnt >= 8
ES \f,1,7
.endif
.if \cnt >= 9
ES \f,1,8
.endif
.elseif \fam == 1
.if \cnt >= 1
ES \f,0,0
.endif
.if \cnt >= 2
ES \f,1,1
.endif
.if \cnt >= 3
ES \f,2,3
.endif
.if \cnt >= 4
ES \f,1,4
.endif
.if \cnt >= 5
ES \f,2,6
.endif
.if \cnt >= 6
ES \f,1,7
.endif
.elseif \fam == 2
.if \cnt >= 1
ES \f,0,0
.endif
.if \cnt >= 2
ES \f,2,2
.endif
.if \cnt >= 3
ES \f,1,3
.endif
.if \cnt >= 4
ES \f,2,5
.endif
.if \cnt >= 5
ES \f,1,6
.endif
.if \cnt >= 6
ES \f,2,8
.endif
.elseif \fam == 3
.if \cnt >= 1
ES \f,0,0
.endif
.if \cnt >= 2
ES \f,3,3
.endif
.if \cnt >= 3
ES \f,3,6
.endif
.elseif \fam == 4
.if \cnt >= 1
ES \f,1,1
.endif
.if \cnt >= 2
ES \f,1,2
.endif
.if \cnt >= 3
ES \f,2,4
.endif
.if \cnt >= 4
ES \f,1,5
.endif
.if \cnt >= 5
ES \f,2,7
.endif
.if \cnt >= 6
ES \f,1,8
.endif
.elseif \fam == 5
.if \cnt >= 1
ES \f,1,1
.endif
.if \cnt >= 2
ES \f,3,4
.endif
.if \cnt >= 3
ES \f,3,7
.endif
.else
.if \cnt >= 1
ES \f,2,2
.endif
.if \cnt >= 2
ES \f,3,5
.endif
.if \cnt >= 3
ES \f,3,8
.endif
.endif
.endm
.macro RTOWER f,ell,fam,bsz,r,qmax
.set _id0,_gid
.set _q,\qmax
.rept \qmax
LBLT \f,\ell,\fam,%(_q * \bsz + \r)
BLK_FAM \f,\fam,\bsz
ADV9 \fam
.set _q,_q - 1
.endr
LBLT \f,\ell,\fam,\r
BLK_FAM \f,\fam,\r
TAIL \ell
.if \f == 9
STUBS %_id0,%(\qmax * \bsz + \r)
.endif
.endm
.macro FTOW f,ell,fam,bsz,nmax
.set _r,1
.rept \bsz
RTOWER \f,\ell,\fam,\bsz,%_r,%((\nmax - _r) / \bsz)
.set _r,_r + 1
.endr
.endm
.macro LREFT f,ell,fam,k
.long .Lpt\f\ell\()_\fam\()_\k - ct_base
.endm
.macro CHAFAM f,ell,fam
.set _n,1
.rept NMAXPOS
.if \fam == 0
LREFT \f,\ell,0,%_n
.elseif \fam == 1
.if _n <= NTWA
LREFT \f,\ell,1,%_n
.else
.long 0
.endif
.elseif \fam == 2
.if _n <= NTWA
LREFT \f,\ell,2,%_n
.else
.long 0
.endif
.elseif \fam == 3
.if _n <= NTWS
LREFT \f,\ell,3,%_n
.else
.long 0
.endif
.elseif \fam == 4
.if _n <= NSA1
LREFT \f,\ell,4,%_n
.else
.long 0
.endif
.elseif \fam == 5
.if _n <= NSS1
LREFT \f,\ell,5,%_n
.else
.long 0
.endif
.else
.if _n <= NSS2
LREFT \f,\ell,6,%_n
.else
.long 0
.endif
.endif
.set _n,_n + 1
.endr
.endm
.macro CHAFL f,ell
CHAFAM \f,\ell,0
CHAFAM \f,\ell,1
CHAFAM \f,\ell,2
CHAFAM \f,\ell,3
CHAFAM \f,\ell,4
CHAFAM \f,\ell,5
CHAFAM \f,\ell,6
.endm
.macro CHAINS f,ell
FTOW \f,\ell,0,9,NMAXPOS
FTOW \f,\ell,1,6,NTWA
FTOW \f,\ell,2,6,NTWA
FTOW \f,\ell,3,3,NTWS
FTOW \f,\ell,4,6,NSA1
FTOW \f,\ell,5,3,NSS1
FTOW \f,\ell,6,3,NSS2
.endm
.set O_K1,0
.set O_EK1,8
.set O_GW0,16
.set O_MU10,24
.set O_K0,32
.set O_DA1,40
.set O_DB1,48
.set O_LUT,56
.set O_DA0,64
.set O_DB0,72
.set O_MU21,80
.set O_MU20,88
.set O_DA2,96
.set O_DB2,104
.set O_K2,112
.set O_EK2,120
.set O_AE0,128
.set O_AE1,136
.set O_AE2,144
.set O_FLAV,152
.set O_A0,160
.set O_B0,168
.set O_PTRS,176
.set O_PTR0,184
.set O_DIR,192
.set O_E3,200
.set O_ARENA,208
.set O_ARENAEND,216
.set O_REC,224
.set O_P2,232
.set O_EMPTY,240
.set O_EMPTY3,248
.set O_SCR,256
.set O_GLB,264
.set O_STATUS,272
.set O_TNEG,280
.set O_TDIRP,288
.set O_TMP,296
.set O_SENT,304
.set O_SPSAVE,312
.set O_TPOS,320
.set O_TSLOW,328
.set O_FRAME,336
.set O_CELL0,344
.set O_CELL1,352
.set O_BIN0,360
.set O_BIN1,368
.set G_M3X,0
.set G_MB,8
.set G_TB8,16
.set G_TB9,24
.set G_LANE,32
.set G_SOFL,40
.set G_BAD,48
.set S_BM,0
.set S_BPL,2048
.set S_E3S,4096
.set S_X,262144
.set S_SIZE,524288
.set CELLW,1<<CW
.set NFV,1<<NF
.set PBMAX,(1<<PBITS)-1
.set E3BMAX,1<<EBITS
.set JMIN,-120
.set JMAX,120
.set MBT0,8192
.set MBS1,2048
.set M3XR,4096
.set M3XR0,(3-(M3XR%3))%3
.set MBR0,(3-(MBS1%3))%3
.set MBTM0,(3-(MBT0%3))%3
.set S_BMS,8192
.set G_SCR,56
.set CHK_K1,2*(MBS1-2)-120
.set CHK_KT,(4*(MBT0-3))/3-120
.if CHK_KT < CHK_K1
.set CHK_K1,CHK_KT
.endif
.set FR_MU,0
.set FR_S0_0,16
.set FR_DA1,24
.set FR_MB,40
.set FR_DA2,48
.set FR_M3X,64
.set FR_S0_1,72
.set FR_S1,80
.set FR_S2,96
.set FR_S3,112
.set FR_E3,224
.set FR_P2,232
.set FR_PTR0,240
.set FR_E3CUR,248
.set FR_PTRS,256
.set FR_L3PIN,264
.set FR_U3,3846
.set L3_AB,80
.set L3_D3,128
//@seg handoff3a
pt_handoff3:
ldp x20,x23,[x30,#L3_AB]
ldp x10,x13,[x30,#L3_D3]
madd x20,x0,x10,x20
madd x23,x0,x13,x23
lsr x10,x6,#(EB-NF3)
bfxil x10,x2,#CW3,#NF3
asr x3,x2,#32
ldr x8,[sp,#FR_E3]
ldr x8,[x8,x10,lsl #3]
//@end
//@seg handoff3b
ldr x5,[x8],#8
add x5,x5,x3
//@end
//@seg handoff3c
pt_handoff3c:
ld64b x10,[sp]
sub x3,x5,#1
msub x21,x10,x3,x7
msub x22,x11,x3,x4
madd x20,x5,x16,x20
madd x23,x5,x17,x23
add x19,sp,#FR_M3X
ld64b x10,[x19]
ldrh w2,[x10,w5,sxtw #1]
ldrh w3,[sp,#FR_U3]
ldr x9,[sp,#FR_P2]
add x2,x2,x3
ldr x30,[x9,x2,lsl #3]
mov x10,x8
mov x1,#8
//@end
//@seg node_L2
.Lp_top2:
ldr w19,[x10],#4
tbnz w19,#31,.Lp_exit
ld64b x2,[sp]
sub x21,x21,x2
sub x22,x22,x3
asr x3,x21,#32
ubfx x2,x21,#CW,#NF
msub x0,x29,x3,x22
bfxil x19,x0,#CW,#NF
bfi x19,x2,#DIRF1SH,#NF
ldr x19,[x28,x19,lsl #3]
asr x2,x0,#32
madd x24,x3,x5,x20
madd x25,x3,x6,x23
madd x24,x2,x26,x24
madd x25,x2,x27,x25
add x20,x20,x8
add x23,x23,x9
add x9,x3,x2,lsl #12
ldrh w9,[x7,w9,sxtw #1]
ldr x6,[x30,x9]
ldr x30,[x30]
//@end
//@seg row_disp
.Lp_row:
ldp x2,x5,[x19],#16
ldr x9,[x19],#8
add x2,x2,x24
add x5,x5,x25
ldr x8,[x6,x9,lsl #3]
br x8
//@end
//@seg l3_exit
.Lp_exit:
ldp x16,x17,[sp,#FR_L3PIN]
b pt_l3_next
//@end
//@seg pt_flush_sync
pt_flush_sync:
sub x3,x0,#8,lsl #12
ldr x0,[x3]
cbz x0,.Lpf_dummy
add x3,x3,#8
mov x0,#4089
ldr x8,[sp,#480]
stp x0,x8,[x3]
stp x29,x30,[sp,#-16]!
.Lpf_apply:
bl lat_sync_apply
ldp x29,x30,[sp],#16
add x0,x3,#56
str x0,[x2]
br x9
.Lpf_dummy:
add x0,x3,#64
str x0,[x2]
br x9
//@end
//@seg null_nl
.Lp_null0:
ldp x2,x5,[x19],#16
ldr x9,[x19],#8
add x2,x2,x24
add x5,x5,x25
ldr x8,[x6,x9,lsl #3]
br x8
//@end
//@seg null_last
.Lp_null1:
b .Lp_top2
//@end
.ifdef PT_TEST
pt_l3_next:
nop
.endif
//@seg pair_init
pt_pair:
str x30,[x28,#O_SPSAVE]
str x1,[x28,#O_TMP]
ldp x20,x21,[x28,#O_K1]
ldp x22,x23,[x28,#O_GW0]
ldp x2,x25,[x28,#O_K0]
ldp x26,x24,[x28,#O_DB1]
ldr x15,[x28,#O_SCR]
add x3,x0,#1
lsl x3,x3,#PB
sub x3,x3,#1
mov x4,#(1<<38)
cmp x0,#PBMAX
csel x19,x4,x3,eq
lsl x3,x1,#DIRF1SH
orr x3,x3,x0,lsl #NF
ldr x4,[x28,#O_DIR]
add x4,x4,x3,lsl #3
str x4,[x28,#O_TDIRP]
mov x27,#1
lsl x27,x27,#32
mov x16,#NFV
mov x17,#1
mov x3,#S_X
add x9,x15,x3
lsl x0,x1,#CW
sub x5,x27,x2
sub x5,x5,#1
mov x3,#CELLW
add x6,x2,x3
sub x6,x6,#1
mov x7,#0
mov x8,#0
mov x12,#OFFKEY
mov x3,#SPANK
add x14,x12,x3
add x13,x14,x3
mov x10,#0x7fffffffffffffff
mov x11,#0x8000000000000000
//@end
.macro K_GH l
subs x2,x0,x20
csel x2,x2,xzr,hi
lsr x2,x2,#13
mul x2,x2,x2
umulh x2,x2,x21
subs x3,x19,x2
b.lo \l
umulh x4,x3,x22
ldr x4,[x24,x4,lsl #3]
sub x1,x5,x4
add x2,x6,x4
cmp x1,x10
csel x10,x1,x10,lt
cmp x2,x11
csel x11,x2,x11,gt
ubfx x3,x1,#CW,#NF
sub x3,x16,x3
strb w17,[x15,x3]
ubfx x3,x2,#CW,#NF
sub x3,x16,x3
strb w17,[x15,x3]
.endm
.macro GN kreg
K_GH .Lq
stp x1,x2,[x9,#-40]!
stp x7,x8,[x9,#16]
str \kreg,[x9,#32]
add x0,x0,x27
add x5,x5,x23
add x6,x6,x23
sub x7,x7,x25
sub x8,x8,x26
.endm
//@seg gen_neg
.LK:
GN x12
GN x13
GN x14
b .LK
//@end
//@seg gn_to_gp
.Lq:
str x9,[x28,#O_TNEG]
ldr x1,[x28,#O_TMP]
add x1,x1,#1
lsl x1,x1,#CW
sub x0,x27,x1
add x0,x0,#1
ldr x2,[x28,#O_K0]
sub x5,x27,x2
sub x5,x5,x23
sub x5,x5,#1
mov x3,#CELLW
add x6,x2,x3
sub x6,x6,x23
sub x6,x6,#1
mov x7,x25
mov x8,x26
mov x3,#S_X
add x9,x15,x3
mov x3,#SPANK
add x12,x3,#OFFKEY
add x13,x12,x3
mov x14,#OFFKEY
//@end
.macro GP kreg
K_GH .Lr
stp x1,x2,[x9],#40
stp x7,x8,[x9,#-24]
str \kreg,[x9,#-8]
add x0,x0,x27
sub x5,x5,x23
sub x6,x6,x23
add x7,x7,x25
add x8,x8,x26
.endm
//@seg gen_pos
.LL:
GP x12
GP x13
GP x14
b .LL
//@end
//@seg pair_post
.Lr:
asr x2,x10,#32
asr x3,x11,#32
mov x5,#(KKEY-4-OFFKEY)
cmn x2,#OFFKEY
ccmp x3,x5,#0,ge
cset x25,gt
ldr x11,[x28,#O_TNEG]
ldr x20,[x28,#O_TDIRP]
ldr x24,[x28,#O_EMPTY]
mov x16,x9
str x16,[x28,#O_TPOS]
str x25,[x28,#O_TSLOW]
cmp x11,x16
b.eq .Lp_allempty
add x19,x15,#S_BPL
strh wzr,[x19],#2
mov x4,x15
mov x5,#NFV
add x6,x15,x5
//@end
.macro BP_EXT r,lbl
\lbl:
rbit x7,\r
clz x7,x7
add x7,x8,x7,lsr #3
strh w7,[x19],#2
sub x9,\r,#1
ands \r,\r,x9
b.ne \lbl
.endm
//@seg bp_scan
.L0M:
ldp x2,x3,[x4],#16
orr x7,x2,x3
cbz x7,.L6
stp xzr,xzr,[x4,#-16]
sub x8,x4,x15
sub x8,x8,#16
cbz x2,.L0o
BP_EXT x2,.L1L
.L0o:
cbz x3,.L6
add x8,x8,#8
BP_EXT x3,.L1M
.L6:
cmp x4,x6
b.lo .L0M
//@end
//@seg pair_arr_init
str xzr,[x4]
mov x5,#NFV
strh w5,[x19]
add x19,x15,#S_BPL
ldr x22,[x28,#O_ARENA]
ldp x26,x27,[x28,#O_DA0]
mov x12,#KKEY
mov x21,#(KKEY*LASTADD)
mov x13,#(NMAXPOS-1)
cbz x25,.Lp_fast
//@end
//@seg pair_arr
.Lp_arr:
ldrh w0,[x19],#2
ldrh w1,[x19]
lsl x10,x0,#CW
mov x17,x11
bl pt_rows
add x2,x20,x0,lsl #3
sub x3,x1,x0
tbz x3,#0,.LI
str x7,[x2],#8
.LI:
lsr x3,x3,#1
cbz x3,.LH
.LJ:
stp x7,x7,[x2],#16
subs x3,x3,#1
b.ne .LJ
.LH:
cmp x1,#NFV
b.ne .Lp_arr
str x22,[x28,#O_ARENA]
ldr x30,[x28,#O_SPSAVE]
ret
//@end
//@seg pair_inc_init
.Lp_fast:
add x14,x15,#1024
add x30,x15,#4,lsl #12
add x10,x15,#12,lsl #12
add x29,x15,#60,lsl #12
mov x17,x11
mov x9,x10
mov x0,x29
mov x13,#1
mov x19,#0
mov x25,#0
add x22,x22,#63
bic x22,x22,#63
mov x23,x22
mov x8,#NFV
.LQ:
ldp x1,x2,[x17],#16
ldp x4,x5,[x17],#16
ldr x6,[x17],#8
ubfx x3,x1,#CW,#NF
cbz x3,.L0h
sub x3,x8,x3
ldrh w7,[x14,x3,lsl #1]
strh w13,[x14,x3,lsl #1]
orr x7,x7,x19,lsl #17
str w7,[x30,x13,lsl #2]
add x13,x13,#1
.L0h:
ubfx x3,x2,#CW,#NF
cbz x3,.L0g
sub x3,x8,x3
ldrh w7,[x14,x3,lsl #1]
strh w13,[x14,x3,lsl #1]
orr x7,x7,#0x10000
orr x7,x7,x19,lsl #17
str w7,[x30,x13,lsl #2]
add x13,x13,#1
.L0g:
asr x1,x1,#32
asr x2,x2,#32
subs x7,x2,x1
strh w7,[x0],#2
madd x4,x1,x26,x4
madd x5,x1,x27,x5
madd x6,x7,x12,x6
add x6,x6,x1
stp x4,x5,[x9],#16
str x6,[x9],#8
b.lt .Lf
stp x4,x5,[x22],#16
str x6,[x22],#8
b .L0i
.Lf:
add x25,x25,#1
.L0i:
add x19,x19,#1
cmp x17,x16
b.lo .LQ
mov x16,x9
ldr x6,[x16,#-8]
add x6,x6,x21
str x6,[x16,#-8]
sub x12,x16,x10
add x12,x12,#63
lsr x12,x12,#6
sub x12,x12,#1
and x3,x12,#15
adr x11,.L3
sub x11,x11,x3,lsl #4
adr x4,.LN
cmp x12,#16
csel x11,x4,x11,hs
add x19,x15,#S_BPL
ldrh w0,[x19],#2
ldrh w1,[x19]
cmp x22,x23
b.eq .LP
ldr x6,[x22,#-8]
add x6,x6,x21
str x6,[x22,#-8]
add x22,x22,#63
bic x22,x22,#63
mov x13,x23
b .L0
.LP:
mov x13,x24
b .L0
//@end
//@seg pair_inc_bp
.L0E:
ldrh w0,[x19],#2
ldrh w1,[x19]
ldrh w3,[x14,x0,lsl #1]
strh wzr,[x14,x0,lsl #1]
.L5:
ldr w4,[x30,x3,lsl #2]
and x3,x4,#0xffff
lsr x6,x4,#17
ldrsh w7,[x29,x6,lsl #1]
add x8,x6,x6,lsl #1
add x8,x10,x8,lsl #3
tbnz w4,#16,.L0d
ldp x4,x5,[x8]
add x4,x4,x26
add x5,x5,x27
stp x4,x5,[x8]
ldr x4,[x8,#16]
sub x4,x4,#(KKEY-1)
str x4,[x8,#16]
sub w7,w7,#1
strh w7,[x29,x6,lsl #1]
cmn w7,#1
cinc x25,x25,eq
cbnz w3,.L5
b .Le
.L0d:
ldr x4,[x8,#16]
add x4,x4,#KKEY
str x4,[x8,#16]
adds w7,w7,#1
strh w7,[x29,x6,lsl #1]
sub x4,x25,#1
csel x25,x4,x25,eq
cbnz w3,.L5
.Le:
mov x13,x22
mov x17,x10
cbnz x25,.LO
br x11
.LN:
lsr x3,x12,#4
.L0c:
.rept 16
ld64b x2,[x17]
add x17,x17,#64
st64b x2,[x22]
add x22,x22,#64
.endr
subs x3,x3,#1
b.ne .L0c
and x3,x12,#15
adr x4,.L3
sub x4,x4,x3,lsl #4
br x4
.rept 15
ld64b x2,[x17]
add x17,x17,#64
st64b x2,[x22]
add x22,x22,#64
.endr
.L3:
ld64b x2,[x17]
st64b x2,[x22]
add x22,x22,#64
.L0:
sub x3,x1,x0
lsr x4,x3,#4
cbz x4,.L08
.L0y:
.rept 8
stp x13,x13,[x20],#16
.endr
subs x4,x4,#1
b.ne .L0y
.L08:
ubfx x4,x3,#1,#3
adr x5,.L0A
sub x5,x5,x4,lsl #2
br x5
.rept 7
stp x13,x13,[x20],#16
.endr
.L0A:
tbz x3,#0,.L0z
str x13,[x20],#8
.L0z:
cmp x1,#NFV
b.ne .L0E
str x22,[x28,#O_ARENA]
ldr x30,[x28,#O_SPSAVE]
ret
.LO:
mov x8,x10
ldr x4,[x16,#-8]
sub x4,x4,x21
str x4,[x16,#-8]
mov x9,x29
.L0G:
ldrsh w2,[x9],#2
tbnz w2,#31,.L0f
ldp x2,x3,[x8],#16
ldr x4,[x8],#8
stp x2,x3,[x22],#16
str x4,[x22],#8
b .L0e
.L0f:
add x8,x8,#24
.L0e:
cmp x8,x16
b.lo .L0G
ldr x4,[x16,#-8]
add x4,x4,x21
str x4,[x16,#-8]
cmp x22,x13
b.eq .L0F
ldr x4,[x22,#-8]
add x4,x4,x21
str x4,[x22,#-8]
add x22,x22,#63
bic x22,x22,#63
b .L0
.L0F:
mov x13,x24
b .L0
//@end
//@seg pair_empty
.Lp_allempty:
mov x0,x24
mov x1,x24
mov x2,x24
mov x3,x24
mov x4,x24
mov x5,x24
mov x6,x24
mov x7,x24
mov x9,#(NFV/32)
.Lp_ae:
.rept 4
st64b x0,[x20]
add x20,x20,#64
.endr
subs x9,x9,#1
b.ne .Lp_ae
ldr x30,[x28,#O_SPSAVE]
ret
//@end
//@seg rows_fast
pt_rows:
mov x23,x22
cbnz x25,.LV
.L0l:
ldp x2,x3,[x17],#16
ldp x4,x5,[x17],#16
ldr x6,[x17],#8
add x2,x2,x10
add x3,x3,x10
asr x2,x2,#32
asr x3,x3,#32
subs x7,x3,x2
b.lt .LS
madd x4,x2,x26,x4
madd x5,x2,x27,x5
madd x6,x7,x12,x6
add x6,x6,x2
stp x4,x5,[x22],#16
str x6,[x22],#8
.LS:
cmp x17,x16
b.lo .L0l
b .LU
//@end
//@seg rows_slow
.LV:
.L0n:
ldp x2,x3,[x17],#16
ldp x4,x5,[x17],#16
ldr x6,[x17],#8
add x2,x2,x10
add x3,x3,x10
asr x2,x2,#32
asr x3,x3,#32
.Lu:
subs x7,x3,x2
b.lt .LW
cmp x7,x13
csel x7,x7,x13,ls
add x8,x2,#OFFKEY
cmp x8,#(KKEY-3)
csel x9,x2,xzr,ls
b.ls .L0m
mov x14,#3
sdiv x15,x2,x14
msub x9,x15,x14,x2
cmp x9,#0
add x15,x9,#3
csel x9,x15,x9,lt
.L0m:
madd x15,x7,x12,x6
add x15,x15,x9
madd x8,x2,x26,x4
madd x9,x2,x27,x5
stp x8,x9,[x22],#16
str x15,[x22],#8
add x2,x2,x7
add x2,x2,#1
b .Lu
.LW:
cmp x17,x16
b.lo .L0n
//@end
//@seg rows_post
.LU:
cmp x22,x23
b.eq .LT
ldr x6,[x22,#-8]
add x6,x6,x21
str x6,[x22,#-8]
mov x7,x23
ret
.LT:
mov x7,x24
ret
//@end
//@seg e3_cell
pt_e3_cell:
ldp x2,x3,[x28,#O_K2]
ldr x15,[x28,#O_SCR]
add x15,x15,#(S_E3S>>12),lsl #12
mov x27,#1
lsl x27,x27,#32
mov x26,#1
lsl x26,x26,#38
lsl x4,x0,#CW3
add x5,x0,#1
lsl x5,x5,#CW3
sub x5,x5,#1
mvn x9,xzr
mov x17,#0xffff
add x1,x15,#4,lsl #12
add x19,x15,#3,lsl #12
mov x6,x4
add x7,x15,#1024
add x10,x15,#56
add x11,x19,#512
add x20,x1,#256
//@end
.macro EC d8,d2,op4,done,top,cc
subs x8,x6,x2
csel x8,x8,xzr,hi
lsr x8,x8,#13
mul x8,x8,x8
umulh x8,x8,x3
cmp x8,x26
b.hi \done
str x8,[x7],#\d8
lsr x12,x8,#EB
strh w12,[x20],#\d2
lsr x13,x12,#2
lsl x13,x13,#NF
add x14,x13,#(1<<NF)
and x12,x12,#3
cmp x12,#0
csel x16,x13,x14,eq
str w16,[x11]
cmp x12,#1
csel x16,x13,x14,ls
str w16,[x11,#1024]
cmp x12,#2
csel x16,x13,x14,ls
str w16,[x11,#2048]
str w13,[x11,#3072]
\op4 x11,x11,#4
add x6,x6,x27
cmp x7,x10
b.\cc \top
\done:
str x9,[x7]
strh w17,[x20]
.endm
//@seg e3_cell_neg
.LD:
EC -8,-2,sub,.L1G,.LD,hi
//@end
//@seg e3_cell_mid
sub x6,x27,x5
add x7,x15,#1032
add x10,x15,#1992
add x11,x19,#516
add x20,x1,#258
//@end
//@seg e3_cell_pos
.LE:
EC 8,2,add,.L1H,.LE,lo
//@end
//@seg e3_cell_end
sub x8,x27,x5
cmp x4,x8
cset x0,hi
ret
//@end
//@seg e3_build_cell
pt_e3_build:
sub sp,sp,#48
str x30,[sp]
ldr x0,[x28,#O_CELL0]
str x0,[sp,#8]
.L0w:
bl pt_e3_cell
ldr x15,[x28,#O_SCR]
add x15,x15,#(S_E3S>>12),lsl #12
add x16,x15,#4,lsl #12
add x1,x16,#256
add x1,x1,x0,lsl #1
sub x4,x1,#2
mov x5,x1
ldr x6,[sp,#8]
ldr x7,[x28,#O_E3]
add x7,x7,x6,lsl #3
ldr x22,[x28,#O_ARENA]
ldr x24,[x28,#O_EMPTY3]
mov x9,#0
mov x17,#0
mov x19,#0
mov w20,#0x80000000
mov x26,#1
lsl x26,x26,#38
//@end
//@seg e3_build_bin
.L0v:
cmp x9,x17
b.hs .Lo
.Ln:
cbz x19,.L2
str x10,[x22]
str x22,[x7]
add x22,x22,#8
and x3,x9,#3
add x12,x21,x3,lsl #10
bic x2,x9,#3
lsl x2,x2,#(NF-2)
orr x25,x2,x2,lsl #32
cbz x23,.LF
add x13,x12,x23
//@end
.macro E4
ldp x2,x11,[x12],#16
sub x2,x25,x2
sub x11,x25,x11
stp x2,x11,[x22],#16
.endm
//@seg e3_build_cand
.L07:
E4
E4
cmp x12,x13
b.lo .L07
.LF:
tbz x19,#2,.L06
E4
.L06:
tbz x19,#1,.L05
ldr x2,[x12],#8
sub x2,x25,x2
str x2,[x22],#8
.L05:
tbz x19,#0,.LG
ldr w2,[x12],#4
sub w2,w25,w2
str w2,[x22],#4
str w20,[x22],#4
b .Le3_nx
.LG:
str x20,[x22],#8
//@end
//@seg e3_build_next
.Le3_nx:
add x7,x7,#(8<<NF3)
add x9,x9,#1
cmp x9,#E3BMAX
b.ls .L0v
str x22,[x28,#O_ARENA]
ldr x0,[sp,#8]
add x0,x0,#1
str x0,[sp,#8]
ldr x1,[x28,#O_CELL1]
cmp x0,x1
b.lo .L0w
ldr x30,[sp]
add sp,sp,#48
ret
//@end
//@seg e3_build_empty
.L2:
str x24,[x7]
b .Le3_nx
//@end
.macro EA lu,ld,le,rn
\lu:
ldrh w11,[x5]
cmp x11,x9
b.hi \ld
add x5,x5,#2
b \lu
\ld:
ldrh w\rn,[x4]
cmp x\rn,x9
b.hi \le
sub x4,x4,#2
b \ld
\le:
.endm
//@seg e3_build_grow
.Lo:
cmp x9,#E3BMAX
b.eq .Lp
EA .L1I,.L1E,.L1F,12
cmp x11,x12
csel x17,x11,x12,lo
mov x13,#E3BMAX
cmp x17,x13
csel x17,x17,x13,lo
add x12,x4,#2
sub x13,x5,#2
cmp x12,x13
b.hi .L03
sub x12,x12,x16
lsr x12,x12,#1
sub x13,x13,x16
lsr x13,x13,#1
sub x19,x13,x12
add x19,x19,#1
sub x10,x12,#128
add x21,x15,#3,lsl #12
add x21,x21,x12,lsl #2
bic x23,x19,#7
lsl x23,x23,#2
b .Ln
.L03:
mov x19,#0
b .L2
//@end
//@seg e3_build_last
.Lp:
EA .L1g,.L1e,.L1f,11
add x12,x4,#2
sub x13,x5,#2
cmp x12,x13
b.hi .L2
mov x14,x22
sub x12,x12,x16
lsr x12,x12,#1
sub x13,x13,x16
lsr x13,x13,#1
sub x2,x12,#128
str x2,[x22],#8
add x12,x15,x12,lsl #3
add x13,x15,x13,lsl #3
mov x25,#PBMAX
.L04:
ldr x2,[x12],#8
sub x2,x26,x2
lsr x2,x2,#PB
cmp x2,x25
csel x2,x2,x25,ls
lsl x2,x2,#NF
str w2,[x22],#4
cmp x12,x13
b.ls .L04
str w20,[x22],#4
add x22,x22,#7
and x22,x22,#-8
str x14,[x7]
b .Le3_nx
//@end
//@seg ladd
pt_ladd:
mov x2,#0x9249
add x0,x0,x1
add x3,x0,x2
lsr x3,x3,#2
and x3,x3,x2
add x3,x3,x3,lsl #1
sub x0,x0,x3
ret
//@end
//@seg wheel_static
pt_wheel_static:
ldp x10,x11,[x0,#G_LANE]
ldr x12,[x0,#G_BAD]
mov x3,#3
mov x9,#0
.L0O:
mov x4,x9
mov x8,#0
mov x7,#0
.L0N:
udiv x5,x4,x3
msub x6,x5,x3,x4
lsl x6,x6,x7
orr x8,x8,x6
mov x4,x5
add x7,x7,#3
cmp x7,#18
b.lo .L0N
str w8,[x10,x9,lsl #2]
strh w9,[x11,x8,lsl #1]
lsr x5,x8,#9
orr x5,x8,x5
and x6,x5,#7
ubfx x7,x5,#3,#3
ubfx x4,x5,#6,#3
cmp x6,#0
ccmp x7,#0,#4,ne
ccmp x4,#0,#4,ne
cset x5,eq
strb w5,[x12,x9]
add x9,x9,#1
cmp x9,#729
b.lo .L0O
ret
//@end
//@seg bms_build
pt_bms_build:
str x30,[x28,#O_SPSAVE]
ldr x4,[x28,#O_GLB]
ldp x10,x11,[x4,#G_LANE]
ldr x12,[x4,#G_BAD]
ldr x5,[x28,#O_AE0]
ldr w6,[x10,x5,lsl #2]
mov x0,x6
mov x1,x6
bl pt_ladd
mov x7,x0
ldr x13,[x28,#O_SCR]
add x13,x13,#(S_BMS>>12),lsl #12
mov x9,#0
.L0P:
ldr w14,[x10,x9,lsl #2]
ldrb w15,[x12,x9]
mov x0,x14
mov x1,x6
bl pt_ladd
ldrh w0,[x11,x0,lsl #1]
ldrb w0,[x12,x0]
orr x15,x15,x0,lsl #1
mov x0,x14
mov x1,x7
bl pt_ladd
ldrh w0,[x11,x0,lsl #1]
ldrb w0,[x12,x0]
orr x15,x15,x0,lsl #2
strb w15,[x13,x9]
add x9,x9,#1
cmp x9,#729
b.lo .L0P
ldr x30,[x28,#O_SPSAVE]
ret
//@end
//@seg rec_build
pt_rec_build:
str x30,[x28,#O_SPSAVE]
ldr x4,[x28,#O_GLB]
ldp x10,x11,[x4,#G_LANE]
ldr x5,[x28,#O_AE1]
ldr w6,[x10,x5,lsl #2]
mov x0,x6
mov x1,x6
bl pt_ladd
mov x7,x0
ldr x5,[x28,#O_AE2]
ldr w8,[x10,x5,lsl #2]
ldr x13,[x28,#O_SCR]
add x13,x13,#(S_BMS>>12),lsl #12
ldr x14,[x28,#O_REC]
ldr x2,[x28,#O_FLAV]
add x3,x4,#G_TB8
ldr x15,[x3,x2,lsl #3]
movz x19,#(REGBYTES & 0xffff)
movk x19,#(REGBYTES >> 16),lsl #16
mov x9,#0
mov x20,x14
.L0S:
ldr w21,[x10,x9,lsl #2]
mov x0,x21
mov x1,x8
bl pt_ladd
ldrh w0,[x11,x0,lsl #1]
add x2,x0,x0,lsl #2
add x2,x14,x2,lsl #4
str x2,[x20]
ldrb w22,[x13,x9]
mov x0,x21
mov x1,x6
bl pt_ladd
ldrh w0,[x11,x0,lsl #1]
ldrb w23,[x13,x0]
mov x0,x21
mov x1,x7
bl pt_ladd
ldrh w0,[x11,x0,lsl #1]
ldrb w24,[x13,x0]
lsl x2,x22,#6
add x2,x2,x23,lsl #3
add x2,x2,x24
madd x3,x2,x19,x15
str x3,[x20,#8]
add x3,x3,#8
str x3,[x20,#16]
add x3,x3,#8
str x3,[x20,#24]
lsl x2,x23,#6
add x2,x2,x24,lsl #3
add x2,x2,x22
madd x3,x2,x19,x15
str x3,[x20,#32]
add x3,x3,#8
str x3,[x20,#40]
add x3,x3,#8
str x3,[x20,#48]
lsl x2,x24,#6
add x2,x2,x22,lsl #3
add x2,x2,x23
madd x3,x2,x19,x15
str x3,[x20,#56]
add x3,x3,#8
str x3,[x20,#64]
add x3,x3,#8
str x3,[x20,#72]
add x20,x20,#80
add x9,x9,#1
cmp x9,#729
b.lo .L0S
ldr x30,[x28,#O_SPSAVE]
ret
//@end
//@seg p2_build
pt_p2_build:
str x30,[x28,#O_SPSAVE]
ldr x4,[x28,#O_GLB]
ldp x10,x11,[x4,#G_LANE]
ldr x5,[x28,#O_AE2]
ldr w8,[x10,x5,lsl #2]
mov x0,x8
mov x1,x8
bl pt_ladd
mov x9,x0
ldr x14,[x28,#O_REC]
ldr x15,[x28,#O_P2]
mov x7,#0
mov x6,#0
.L0K:
mov x5,#0
.L0L:
ldr w21,[x10,x5,lsl #2]
mov x0,x21
mov x1,x7
bl pt_ladd
ldrh w0,[x11,x0,lsl #1]
add x2,x0,x0,lsl #2
add x2,x14,x2,lsl #4
str x2,[x15],#8
add x5,x5,#1
cmp x5,#729
b.lo .L0L
add x6,x6,#1
cmp x6,#1
csel x7,x8,x9,eq
cmp x6,#3
b.lo .L0K
ldr x30,[x28,#O_SPSAVE]
ret
//@end
//@seg m3x_build
pt_m3x_build:
ldr x0,[x0,#G_M3X]
sub x1,x0,#((2*M3XR)>>12),lsl #12
add x2,x0,#((2*M3XR)>>12),lsl #12
mov x5,#(M3XR0*729)
.L0H:
strh w5,[x1],#2
add x5,x5,#729
cmp x5,#2187
csel x5,xzr,x5,eq
cmp x1,x2
b.lo .L0H
ret
//@end
//@seg mb_blocks
pt_mb_build:
ldr x4,[x0,#G_MB]
ldr x1,[x0,#G_SCR]
movz x5,#((2*(4096*MBT0+2048)) & 0xffff)
movk x5,#((2*(4096*MBT0+2048)) >> 16),lsl #16
sub x0,x4,x5
mov x2,x1
mov x3,#0
.LR:
mov x6,#(8+24*MBR0)
lsl x7,x3,#3
add x6,x6,x7
add x9,x7,#80
mov x5,#0
.L0J:
strh w6,[x2],#2
add x6,x6,#24
sub x8,x6,#72
cmp x6,x9
csel x6,x8,x6,hs
add x5,x5,#1
cmp x5,#4096
b.lo .L0J
add x3,x3,#1
cmp x3,#3
b.lo .LR
//@end
//@seg mb_copy
mov x10,#(2*MBT0)
mov x3,#MBTM0
add x11,x1,#8192
add x12,x11,#8192
.Lmb_t:
cmp x3,#0
csel x13,x1,x11,eq
cmp x3,#2
csel x13,x12,x13,eq
add x14,x0,#8192
.L0I:
.rept 8
ldp x15,x16,[x13],#16
stp x15,x16,[x0],#16
.endr
cmp x0,x14
b.lo .L0I
add x3,x3,#1
cmp x3,#3
csel x3,xzr,x3,eq
subs x10,x10,#1
b.ne .Lmb_t
ret
//@end
//@seg tb_chb3
pt_tb_chb3:
adr x12,famof_tab
mov x17,#255
mov x5,#0
.L0r:
ldrb w7,[x12,x5]
eor x8,x5,#7
mov x6,#0
.L0q:
cmp x6,#0
csel x9,x3,x4,eq
mov x10,#7
madd x10,x6,x10,x7
mov x11,#(NMAXPOS*4)
madd x10,x10,x11,x1
mov x13,#0
mov x14,#0
mov x15,#0
.L0t:
lsr x16,x8,x14
and x16,x16,#1
add x13,x13,x16
add x14,x14,#1
cmp x14,#3
csel x14,xzr,x14,eq
cmp x13,#0
ccmp x7,x17,#4,ne
b.eq .Lg
sub x16,x13,#1
ldrsw x16,[x10,x16,lsl #2]
add x16,x2,x16
str x16,[x0],#8
b .L0s
.Lg:
str x9,[x0],#8
.L0s:
add x15,x15,#1
cmp x15,#NMAXPOS
b.lo .L0t
str x9,[x0],#8
add x6,x6,#1
cmp x6,#2
b.lo .L0q
add x5,x5,#1
cmp x5,#8
b.lo .L0r
ret
//@end
//@seg tb_fb
pt_tb_fb:
mov x5,#0
mov x20,#(2*SLOTN*8)
.L0B:
lsr x6,x5,#1
orr x6,x6,x5,lsl #2
and x6,x6,#7
lsr x7,x5,#2
orr x7,x7,x5,lsl #1
and x7,x7,#7
madd x8,x5,x20,x1
madd x9,x6,x20,x1
madd x10,x7,x20,x1
mov x11,#(2*SLOTN)
.L0C:
ldr x12,[x8],#8
ldr x13,[x9],#8
ldr x14,[x10],#8
mov x15,#(KKEY/6)
.L0D:
stp x12,x13,[x0],#16
stp x14,x12,[x0],#16
stp x13,x14,[x0],#16
subs x15,x15,#1
b.ne .L0D
subs x11,x11,#1
b.ne .L0C
add x5,x5,#1
cmp x5,#8
b.lo .L0B
ret
//@end
//@seg tb_regions
pt_tb_regions:
movz x20,#((SPANK*8) & 0xffff)
movk x20,#((SPANK*8) >> 16),lsl #16
mov x5,#0
.Lrg_r:
lsr x6,x5,#6
ubfx x7,x5,#3,#3
and x8,x5,#7
mov x9,#0
.Lrg_b:
cmp x9,#0
csel x10,x6,x7,eq
cmp x9,#2
csel x10,x8,x10,eq
madd x11,x10,x20,x1
add x12,x0,x20
.Lrg_c:
.rept 4
ldp x13,x14,[x11],#16
stp x13,x14,[x0],#16
.endr
cmp x0,x12
b.lo .Lrg_c
add x9,x9,#1
cmp x9,#3
b.lo .Lrg_b
add x5,x5,#1
cmp x5,#512
b.lo .Lrg_r
ret
//@end
//@seg tb_driver
pt_tb_build:
sub sp,sp,#48
str x30,[sp]
stp x0,x1,[sp,#8]
ldr x2,[x0,#G_SCR]
str x2,[sp,#24]
adr x3,ct_base
mov x4,#(14*NMAXPOS*4)
madd x1,x1,x4,x3
movz x4,#(28*NMAXPOS*4)
add x4,x3,x4
ldpsw x5,x6,[x4]
add x5,x3,x5
add x6,x3,x6
mov x0,x2
mov x2,x3
mov x3,x5
mov x4,x6
bl pt_tb_chb3
ldr x2,[sp,#24]
add x0,x2,#16,lsl #12
mov x1,x2
bl pt_tb_fb
ldp x3,x4,[sp,#8]
add x3,x3,#G_TB8
ldr x0,[x3,x4,lsl #3]
ldr x2,[sp,#24]
add x1,x2,#16,lsl #12
bl pt_tb_regions
ldr x30,[sp]
add sp,sp,#48
ret
//@end
//@seg global_init
pt_global_init:
sub sp,sp,#32
str x30,[sp]
str x0,[sp,#8]
bl pt_wheel_static
ldr x0,[sp,#8]
bl pt_m3x_build
ldr x0,[sp,#8]
bl pt_mb_build
ldr x0,[sp,#8]
mov x1,#0
bl pt_tb_build
ldr x0,[sp,#8]
mov x1,#1
bl pt_tb_build
ldr x30,[sp]
add sp,sp,#32
ret
//@end
//@seg orbit_check
pt_orbit_check:
ldr x1,[x28,#O_K1]
mov x2,#CHK_K1
cmp x1,x2
mov x0,#1
b.hi .Lck_ret
mov x2,#1
lsl x2,x2,#39
ldr x1,[x28,#O_EK1]
cmp x1,x2
mov x0,#3
b.lo .Lck_ret
ldr x1,[x28,#O_EK2]
cmp x1,x2
mov x0,#5
b.lo .Lck_ret
ldr x1,[x28,#O_GW0]
mov x0,#4
tbnz x1,#63,.Lck_ret
mov x0,#0
.Lck_ret:
ret
//@end
//@seg empty_init
pt_empty_init:
ldr x2,[x28,#O_EMPTY]
stp xzr,xzr,[x2]
mov x3,#(KKEY*(NULLSLOT+LASTADD))
str x3,[x2,#16]
ldr x2,[x28,#O_EMPTY3]
str xzr,[x2]
mov w3,#0x80000000
str w3,[x2,#8]
ldr x2,[x28,#O_SENT]
str w3,[x2]
ldr x2,[x28,#O_SCR]
mov x3,#(S_BPL/16)
.L0x:
stp xzr,xzr,[x2],#16
subs x3,x3,#1
b.ne .L0x
ret
//@end
//@seg build_dir
pt_build_dir:
sub sp,sp,#32
str x30,[sp]
ldr x2,[x28,#O_BIN0]
str x2,[sp,#8]
.LY:
mov x3,#0
str x3,[sp,#16]
.L0u:
ldr x0,[sp,#8]
ldr x1,[sp,#16]
bl pt_pair
ldr x3,[sp,#16]
add x3,x3,#1
str x3,[sp,#16]
cmp x3,#NFV
b.lo .L0u
ldr x2,[sp,#8]
add x2,x2,#1
str x2,[sp,#8]
ldr x4,[x28,#O_BIN1]
cmp x2,x4
b.lo .LY
ldr x30,[sp]
add sp,sp,#32
ret
//@end
//@seg orbit_build
pt_orbit_build:
sub sp,sp,#32
str x30,[sp]
bl pt_orbit_check
cbnz x0,.Lt
bl pt_empty_init
bl pt_bms_build
bl pt_rec_build
bl pt_p2_build
bl pt_e3_build
bl pt_build_dir
mov x0,#0
.Lt:
ldr x30,[sp]
add sp,sp,#32
ret
//@end
//@seg frame_init
pt_frame_init:
ldp x2,x3,[x28,#O_MU21]
stp x2,x3,[sp,#FR_MU]
ldp x2,x3,[x28,#O_DA1]
stp x2,x3,[sp,#FR_DA1]
ldp x2,x3,[x28,#O_DA2]
stp x2,x3,[sp,#FR_DA2]
ldr x2,[x28,#O_E3]
str x2,[sp,#FR_E3]
ldr x4,[x28,#O_GLB]
ldp x2,x3,[x4,#G_M3X]
str x2,[sp,#FR_M3X]
str x3,[sp,#FR_MB]
ldr x2,[x28,#O_P2]
str x2,[sp,#FR_P2]
ldr x2,[x28,#O_PTR0]
str x2,[sp,#FR_PTR0]
ldr x2,[x28,#O_LUT]
ldr x3,[x28,#O_PTRS]
str x3,[sp,#FR_PTRS]
stp x2,x3,[sp,#FR_L3PIN]
ldp x2,x3,[x28,#O_DA0]
add x12,x2,x2,lsl #1
add x11,x3,x3
add x13,x11,x3
add x15,x11,x11
add x17,x15,x3
add x16,x13,x13
add x4,x16,x3
add x14,x16,x13
str x4,[sp,#FR_S0_0]
str x11,[sp,#FR_S0_1]
stp x12,x13,[sp,#FR_S1]
stp x14,x15,[sp,#FR_S2]
stp x16,x17,[sp,#FR_S3]
strh wzr,[sp,#FR_U3]
//@end
//@seg pin_regs
pt_pin:
ldr x16,[x28,#O_LUT]
ldr x17,[x28,#O_PTRS]
ldp x26,x27,[x28,#O_DA0]
ldr x29,[x28,#O_MU10]
ldr x28,[x28,#O_DIR]
ret
//@end
//@seg entry_go
.Lent_go:
ldp x24,x25,[x28,#O_A0]
ldr x4,[x28,#O_REC]
ldr x6,[x4,#8]
ldr x10,[x28,#O_SENT]
mov x1,#8
bl pt_pin
stp x16,x17,[sp,#FR_L3PIN]
add x12,x26,x26,lsl #1
add x11,x27,x27
add x13,x11,x27
add x15,x11,x11
add x17,x15,x27
add x16,x13,x13
add x4,x16,x27
add x14,x16,x13
b .Lp_row
//@end
.macro K_PE1
mov x28,x0
mov x0,#PBMAX
mov x1,#0
bl pt_pair
ldr x15,[x28,#O_SCR]
mov x3,#S_X
.endm
.macro K_PE2
ldr x25,[x28,#O_TSLOW]
mov x10,#0
ldr x22,[x28,#O_ARENA]
ldp x26,x27,[x28,#O_DA0]
mov x12,#KKEY
mov x21,#(KKEY*LASTADD)
mov x13,#(NMAXPOS-1)
ldr x24,[x28,#O_EMPTY]
.endm
//@seg entry_m1
pt_entry_m1:
K_PE1
add x17,x15,x3
ldr x16,[x28,#O_TPOS]
K_PE2
cmp x17,x16
mov x7,x24
b.eq .Lm
bl pt_rows
.Lm:
str x22,[x28,#O_ARENA]
mov x19,x7
b .Lent_go
//@end
//@seg entry_m0
pt_entry_m0:
K_PE1
add x16,x15,x3
sub x17,x16,#40
ldr x2,[x28,#O_TNEG]
K_PE2
mov x4,#1
lsl x4,x4,#32
cmp x2,x16
mov x7,x24
b.eq .Ll
str x4,[x17]
bl pt_rows
.Ll:
str x22,[x28,#O_ARENA]
mov x19,x7
b .Lent_go
//@end
//@seg entry_m2
pt_entry_m2:
mov x28,x0
ldr x13,[x28,#O_E3]
mov x10,#(E3BMAX<<NF3)
ldr x8,[x13,x10,lsl #3]
ldr x5,[x8],#8
mov x3,#1
subs x3,x3,x5
mov x6,#1
csel x5,x5,x6,le
b.le .L4
.Ls:
ldr w6,[x8]
tbnz w6,#31,.L4
add x8,x8,#4
subs x3,x3,#1
b.ne .Ls
.L4:
ldp x20,x23,[x28,#O_A0]
mov x7,#0
mov x4,#0
bl pt_pin
strh wzr,[sp,#FR_U3]
b pt_handoff3c
//@end
ct_base:
CHAFL 8,0
CHAFL 8,1
CHAFL 9,0
CHAFL 9,1
cha_null:
.long .Lp_null0 - ct_base
.long .Lp_null1 - ct_base
famof_tab:
.byte 0,4,2,6,1,5,3,255
.balign 4
CHAINS 8,0
CHAINS 8,1
CHAINS 9,0
CHAINS 9,1
.noaltmacro
//@ntt55_start
.macro MU u,v,a,b
mul \u,\a,\b
umulh \v,\a,\b
.endm
.text
.balign 4
.macro HC r,m
subs x15,\r,\m
csel \r,x15,\r,hs
.endm
.macro HM r,w,p
umulh x15,\r,\p
mul \r,\r,\w
msub \r,x15,x19,\r
.endm
.macro HA d,a,b,m
add \d,\a,\b
HC \d,\m
.endm
.macro HS d,a,b,m
subs \d,\a,\b
add x15,\d,\m
csel \d,\d,x15,hs
.endm
.macro H4B a,b,c,d
HC \a,x20
HM \b,x9,x10
HM \c,x11,x12
HM \d,x13,x14
HA x27,\a,\c,x20
HS x28,\a,\c,x20
HA x29,\b,\d,x20
add x21,\b,x20
sub x21,x21,\d
HM x21,x22,x23
add \a,x27,x29
add \c,x27,x20
sub \c,\c,x29
add \b,x28,x21
add \d,x28,x20
sub \d,\d,x21
.endm
.macro H1B a,b,c,d
HM \b,x9,x10
HC \b,x19
HM \c,x11,x12
HC \c,x19
HM \d,x13,x14
HC \d,x19
HA x27,\a,\c,x19
HS x28,\a,\c,x19
HA x29,\b,\d,x19
add x21,\b,x19
sub x21,x21,\d
HM x21,x22,x23
HC x21,x19
HA \a,x27,x29,x19
HS \c,x27,x29,x19
HA \b,x28,x21,x19
HS \d,x28,x21,x19
.endm
.macro PW a,b,o
subs x5,\a,x20
csel \a,x5,\a,hs
subs x5,\a,x19
csel \a,x5,\a,hs
subs x5,\b,x20
csel \b,x5,\b,hs
subs x5,\b,x19
csel \b,x5,\b,hs
MU x5,\o,\a,\b
mul x7,x5,x21
umulh x8,x7,x19
cmp x5,#1
adc \o,\o,x8
subs x7,\o,x19
csel \o,x7,\o,hs
.endm
.macro GH
ldr x4,[x0],#8
ldr x5,[x1],#8
ldr x6,[x2],#8
ldp x15,x16,[x14]
umulh x7,x4,x16
mul x4,x4,x15
msub x4,x7,x19,x4
subs x8,x4,x19
csel x4,x8,x4,hs
ldp x15,x16,[x14,#16]
umulh x7,x5,x16
mul x5,x5,x15
msub x5,x7,x20,x5
subs x8,x5,x20
csel x5,x8,x5,hs
ldp x15,x16,[x14,#32]
umulh x7,x6,x16
mul x6,x6,x15
msub x6,x7,x21,x6
subs x8,x6,x21
csel x6,x8,x6,hs
subs x8,x4,x20
csel x7,x8,x4,hs
subs x5,x5,x7
add x8,x5,x20
csel x5,x5,x8,hs
umulh x7,x5,x23
mul x5,x5,x22
msub x5,x7,x20,x5
subs x8,x5,x20
csel x5,x8,x5,hs
.endm
.macro GS inv_lo,inv_hi
subs x6,x6,x7
add x8,x6,x21
csel x6,x6,x8,hs
umulh x7,x6,\inv_hi
mul x6,x6,\inv_lo
msub x6,x7,x21,x6
subs x8,x6,x21
csel x6,x8,x6,hs
.endm
.macro GT lbl
MU x9,x10,x5,x19
adds x9,x9,x4
adc x10,x10,xzr
ldp x15,x16,[x14,#48]
MU x7,x8,x6,x15
adds x9,x9,x7
adcs x10,x10,x8
adc x11,xzr,xzr
MU x7,x8,x6,x16
adds x10,x10,x7
adc x11,x11,x8
adds x9,x9,x12
adcs x12,x10,x13
adc x13,x11,xzr
str x9,[x3],#8
cmp x0,x17
b.lo \lbl
.endm
.macro MR
mul x5,x12,x3
ldp x6,x7,[x2]
MU x0,x17,x6,x5
adds xzr,x12,x0
MU x0,x6,x7,x5
adcs x12,x13,x0
ldp x7,x0,[x2,#16]
mul x13,x7,x5
adcs x13,x14,x13
umulh x7,x7,x5
mul x14,x0,x5
adcs x14,x15,x14
umulh x0,x0,x5
adc x15,x16,x0
adds x12,x12,x17
adcs x13,x13,x6
adcs x14,x14,x7
adc x15,x15,xzr
.endm
.macro M1 off
ldr x5,[x1,\off]
MU x6,x7,x8,x5
adds x12,x12,x6
MU x6,x0,x9,x5
adcs x13,x13,x6
MU x6,x17,x10,x5
adcs x14,x14,x6
mul x6,x11,x5
adcs x15,x15,x6
umulh x16,x11,x5
adc x16,x16,xzr
adds x13,x13,x7
adcs x14,x14,x0
adcs x15,x15,x17
adc x16,x16,xzr
MR
.endm
.macro Q2
adds xzr,x6,x6
adc x9,x9,x9
add x6,x6,x7
add x7,x7,x8
.endm
.macro DS src,dst,cnt,lbl
mov x10,#0
mov x11,#0
\lbl:
ldr x12,[\src,x10,lsl #3]
lsl x13,x12,x8
orr x13,x13,x11
str x13,[\dst,x10,lsl #3]
lsr x11,x12,x9
add x10,x10,#1
cmp x10,\cnt
b.lo \lbl
.endm
.macro DI inp,out,lok,lfix
udiv \out,\inp,x11
cmp \out,x12
csel \out,x12,\out,hi
lsr x14,\inp,#32
orr x15,x12,\inp,lsl #32
MU x16,x17,\out,x19
subs x15,x15,x16
sbcs x14,x14,x17
b.ge \lok
\lfix:
sub \out,\out,#1
adds x15,x15,x19
adcs x14,x14,xzr
b.lt \lfix
\lok:
.endm
.macro DQ l1,l2
MU x14,x15,x10,x20
adds x14,x14,x11
adc x12,x15,x10
add x12,x12,#1
msub x13,x12,x19,x11
cmp x13,x14
b.ls \l1
sub x12,x12,#1
add x13,x13,x19
\l1:
cmp x13,x19
b.lo \l2
add x12,x12,#1
sub x13,x13,x19
\l2:
.endm
.macro U3 a0,a1,a2,m,r0,r1,r2,r3
MU \r0,\r1,\a0,\m
MU x19,\r2,\a1,\m
adds \r1,\r1,x19
MU x19,\r3,\a2,\m
adcs \r2,\r2,x19
adc \r3,\r3,xzr
asr x19,\a2,#63
and x19,x19,\m
sub \r3,\r3,x19
.endm
.macro SR3 a,b,c,d,s,r,t
lsr \a,\a,\s
lsl \t,\b,\r
orr \a,\a,\t
lsr \b,\b,\s
lsl \t,\c,\r
orr \b,\b,\t
lsr \c,\c,\s
lsl \t,\d,\r
orr \c,\c,\t
.endm
.macro SL3 a,b,c,s,r,t
lsl \a,\a,\s
lsr \t,\b,\r
orr \a,\a,\t
lsl \b,\b,\s
lsr \t,\c,\r
orr \b,\b,\t
lsl \c,\c,\s
.endm
.macro M3S m,r0,a,b,c,d,o
MU x19,x10,x6,\m
subs \r0,\a,x19
MU x22,x11,x7,\m
sbcs \b,\b,x10
MU x19,x12,x8,\m
sbcs \c,\c,x11
\o \d,\d,x12
.endm
.macro M3H m,d
MU x19,x10,x6,\m
adds \d,\d,x19
MU x19,x11,x7,\m
adcs x10,x10,x19
MU x19,x12,x8,\m
adcs x11,x11,x19
adc x12,x12,xzr
.endm
.macro U3S dst,lbl,sh,rs,iv,d0,p0,p1,p2,t0,t1
cbz \sh,\lbl
SR3 x14,x15,x16,x17,\sh,\rs,x19
\lbl:
mul \p0,x14,\iv
umulh \t0,\p0,\d0
subs x15,x15,\t0
sbc x16,x16,xzr
mul \p1,x15,\iv
umulh \t1,\p1,\d0
sub x16,x16,\t1
mul \p2,x16,\iv
stp \p0,\p1,[\dst]
str \p2,[\dst,#16]
.endm
.macro SC2 a,b,m,d0,d1,o1,o2,t0,t1
and \t0,\a,\m
and \t1,\b,\m
\o1 \d0,\d0,\t0
\o2 \d1,\d1,\t1
.endm
.macro SC3 a,b,c,m,d0,d1,d2,o1,o2,o3,t0,t1,t2
and \t0,\a,\m
and \t1,\b,\m
and \t2,\c,\m
\o1 \d0,\d0,\t0
\o2 \d1,\d1,\t1
\o3 \d2,\d2,\t2
.endm
.macro G2 uh,ul,dn,v,q,r,l1,l2
MU x14,x15,\uh,\v
adds x14,x14,\ul
adc \q,x15,\uh
add \q,\q,#1
msub \r,\q,\dn,\ul
cmp \r,x14
b.ls \l1
sub \q,\q,#1
add \r,\r,\dn
\l1:
cmp \r,\dn
b.lo \l2
add \q,\q,#1
sub \r,\r,\dn
\l2:
.endm
.macro G3 u2,u1,u0,d1,d0,v,q,r1,r0,l1,l2,l3
MU x14,x15,\u2,\v
adds x14,x14,\u1
adc \q,x15,\u2
msub \r1,\q,\d1,\u1
MU x15,x16,\d0,\q
subs \r0,\u0,x15
sbc \r1,\r1,x16
subs \r0,\r0,\d0
sbc \r1,\r1,\d1
add \q,\q,#1
cmp \r1,x14
b.lo \l1
sub \q,\q,#1
adds \r0,\r0,\d0
adc \r1,\r1,\d1
\l1:
cmp \r1,\d1
b.lo \l3
b.hi \l2
cmp \r0,\d0
b.lo \l3
\l2:
add \q,\q,#1
subs \r0,\r0,\d0
sbc \r1,\r1,\d1
\l3:
.endm
.macro BP r0,r1,s0,s1
MU x4,x5,x2,\s0
madd x5,x2,\s1,x5
madd x5,x3,\s0,x5
subs \r0,\r0,x4
sbc \r1,\r1,x5
.endm
.macro B0
ld64b x10,[x0]
ld64b x20,[x1]
BP x10,x11,x20,x21
BP x12,x13,x22,x23
BP x14,x15,x24,x25
BP x16,x17,x26,x27
st64b x10,[x0]
.endm
.macro B6 off
add x6,x0,#\off
add x7,x1,#\off
ld64b x10,[x6]
ld64b x20,[x7]
BP x10,x11,x20,x21
BP x12,x13,x22,x23
BP x14,x15,x24,x25
BP x16,x17,x26,x27
st64b x10,[x6]
.endm
.macro B1 off
ldp x6,x7,[x0,#\off]
ldp x8,x9,[x1,#\off]
BP x6,x7,x8,x9
stp x6,x7,[x0,#\off]
.endm
.macro U2 a0,a1,m,r0,r1,r2
MU \r0,\r1,\a0,\m
MU x19,\r2,\a1,\m
adds \r1,\r1,x19
adc \r2,\r2,xzr
asr x19,\a1,#63
and x19,x19,\m
sub \r2,\r2,x19
.endm
.macro UD dst,lbl
cbz x7,\lbl
lsr x14,x14,x7
lsl x19,x15,x25
orr x14,x14,x19
lsr x15,x15,x7
lsl x19,x16,x25
orr x15,x15,x19
\lbl:
mul x20,x14,x6
umulh x19,x20,x5
sub x15,x15,x19
mul x21,x15,x6
stp x20,x21,[\dst]
.endm
.macro M4 a0,a1,a2,m0,m1,r0,r1,r2,r3
MU \r0,\r1,\a0,\m0
MU x19,\r2,\a1,\m0
adds \r1,\r1,x19
MU x19,\r3,\a2,\m0
adcs \r2,\r2,x19
adc \r3,\r3,xzr
MU x19,x17,\a0,\m1
adds \r1,\r1,x19
mul x19,\a1,\m1
adcs x17,x17,x19
umulh x19,\a1,\m1
adc x19,x19,xzr
madd x19,\a2,\m1,x19
adds \r2,\r2,x17
adc \r3,\r3,x19
.endm
.macro M5 a0,a1,a2,m0,m1
MU x13,x14,\a0,\m0
MU x19,x15,\a1,\m0
adds x14,x14,x19
MU x19,x16,\a2,\m0
adcs x15,x15,x19
adc x16,x16,xzr
MU x19,x10,\a0,\m1
adds x14,x14,x19
MU x19,x11,\a1,\m1
adcs x10,x10,x19
MU x19,x17,\a2,\m1
adcs x11,x11,x19
adc x17,x17,xzr
adds x15,x15,x10
adcs x16,x16,x11
adc x17,x17,xzr
.endm
.macro S2 dst,ln
cbz x29,\ln
SR3 x13,x14,x15,x16,x29,x9,x19
\ln:
mul x10,x13,x28
umulh x11,x10,x26
subs x14,x14,x11
sbc x15,x15,xzr
MU x11,x12,x10,x27
subs x14,x14,x11
sbc x15,x15,x12
mul x11,x14,x28
umulh x12,x11,x26
sub x15,x15,x12
msub x15,x11,x27,x15
mul x12,x15,x28
stp x10,x11,[\dst]
str x12,[\dst,#16]
.endm
.macro M6 a0,a1,a2,a3,m0,m1
MU x11,x12,\a0,\m0
MU x19,x13,\a1,\m0
adds x12,x12,x19
MU x19,x14,\a2,\m0
adcs x13,x13,x19
MU x19,x15,\a3,\m0
adcs x14,x14,x19
adc x15,x15,xzr
mov x16,#0
MU x19,x17,\a0,\m1
adds x12,x12,x19
mul x19,\a1,\m1
adcs x13,x13,x17
umulh x17,\a1,\m1
adcs x14,x14,x17
MU x2,x17,\a2,\m1
adcs x15,x15,x17
umulh x17,\a3,\m1
adc x16,x16,x17
adds x13,x13,x19
adcs x14,x14,x2
mul x19,\a3,\m1
adcs x15,x15,x19
adc x16,x16,xzr
.endm
.macro MO a0,a1,a2,a3,m0,m1,p1,p2,p3
MU x19,x17,\a0,\m0
\p1 x11,x11,x19
\p2 x12,x12,x17
MU x19,x17,\a1,\m0
\p2 x13,x13,x17
umulh x17,\a2,\m0
\p2 x14,x14,x17
MU x2,x17,\a3,\m0
\p2 x15,x15,x17
\p3 x16,x16,xzr
\p1 x12,x12,x19
mul x19,\a2,\m0
\p2 x13,x13,x19
\p2 x14,x14,x2
\p2 x15,x15,xzr
\p3 x16,x16,xzr
MU x19,x17,\a0,\m1
\p1 x12,x12,x19
\p2 x13,x13,x17
MU x19,x17,\a1,\m1
\p2 x14,x14,x17
mul x2,\a3,\m1
umulh x17,\a2,\m1
\p2 x15,x15,x17
umulh x17,\a3,\m1
\p3 x16,x16,x17
\p1 x13,x13,x19
mul x19,\a2,\m1
\p2 x14,x14,x19
\p2 x15,x15,x2
\p3 x16,x16,xzr
.endm
.macro U4H a,b,c,o
MU x17,x19,\a,x27
subs \b,\b,x17
\o \c,\c,x19
.endm
.macro U4L a,b,c
mul \a,\a,x28
umulh x17,\a,x26
subs \b,\b,x17
sbc \c,\c,xzr
.endm
.macro U4 dst,lw,ln,lh1,ls
tbz x29,#6,\lw
mov x11,x12
mov x12,x13
mov x13,x14
mov x14,x15
mov x15,x16
\lw:
and x19,x29,#63
cbz x19,\ln
mov x17,#64
sub x17,x17,x19
SR3 x11,x12,x13,x14,x19,x17,x2
lsr x14,x14,x19
lsl x2,x15,x17
orr x14,x14,x2
\ln:
mul x11,x11,x28
umulh x17,x11,x26
subs x12,x12,x17
sbcs x13,x13,xzr
sbc x14,x14,xzr
cbz x27,\lh1
U4H x11,x12,x13,sbcs
sbc x14,x14,xzr
U4L x12,x13,x14
U4H x12,x13,x14,sbc
mul x13,x13,x28
umulh x17,x13,x26
sub x14,x14,x17
msub x14,x13,x27,x14
mul x14,x14,x28
b \ls
\lh1:
U4L x12,x13,x14
mul x13,x13,x28
umulh x17,x13,x26
sub x14,x14,x17
mul x14,x14,x28
\ls:
stp x11,x12,[\dst]
stp x13,x14,[\dst,#16]
.endm
//@seg r4_harvey4p_x8
seg_r4_harvey4p_x8:
.L0k:
.rept 4
ldp x5,x16,[x0]
ldp x6,x17,[x1]
ldp x7,x25,[x2]
ldp x8,x26,[x3]
H4B x5,x6,x7,x8
H4B x16,x17,x25,x26
stp x5,x16,[x0],#16
stp x6,x17,[x1],#16
stp x7,x25,[x2],#16
stp x8,x26,[x3],#16
.endr
cmp x0,x24
b.lo .L0k
//@end
//@seg ntt_pwise_mont_u
seg_ntt_pwise_mont_u:
.L0R:
.rept 2
ldp x3,x9,[x0],#16
ldp x4,x10,[x1],#16
PW x3,x4,x6
PW x9,x10,x11
stp x6,x11,[x2],#16
.endr
cmp x0,x24
b.lo .L0R
//@end
//@seg ntt3_crt_garner_u
seg_ntt3_crt_garner_u:
.L0Q:
GH
subs x8,x4,x21
csel x7,x8,x4,hs
subs x8,x7,x21
csel x7,x8,x7,hs
GS x25,x26
subs x8,x5,x21
csel x7,x8,x5,hs
GS x27,x28
GT .L0Q
//@end
//@seg r4_harvey1p_x8
seg_r4_harvey1p_x8:
.L0j:
.rept 4
ldp x5,x16,[x0]
ldp x6,x17,[x1]
ldp x7,x25,[x2]
ldp x8,x26,[x3]
H1B x5,x6,x7,x8
H1B x16,x17,x25,x26
stp x5,x16,[x0],#16
stp x6,x17,[x1],#16
stp x7,x25,[x2],#16
stp x8,x26,[x3],#16
.endr
cmp x0,x24
b.lo .L0j
//@end
//@seg ntt3_crt_garner_u56
seg_ntt3_crt_garner_u56:
.LX:
GH
add x9,x21,x21
subs x8,x4,x9
csel x7,x8,x4,hs
subs x8,x7,x21
csel x7,x8,x7,hs
GS x25,x26
subs x8,x5,x9
csel x7,x8,x5,hs
subs x8,x7,x21
csel x7,x8,x7,hs
GS x27,x28
GT .LX
//@end

.globl _desc_bound_q2_line8
_desc_bound_q2_line8:
madd x7,x0,x3,x1
madd x6,x7,x3,x2
madd x7,x0,x3,x7
add x7,x7,x0
lsl x8,x0,#1
subs x4,x4,#8
b.le .L9
.L8:
.rept 8
Q2
.endr
strb w9,[x5],#1
subs x4,x4,#8
b.gt .L8
.L9:
mov x9,#0
adr x11,.LZ
sub x11,x11,x4,lsl #4
br x11
.LZ:
.rept 7
Q2
.endr
adds xzr,x6,x6
adc x9,x9,x9
strb w9,[x5]
ret
.globl _seg_mont4_cios
_seg_mont4_cios:
ldp x8,x9,[x0]
ldp x10,x11,[x0,#16]
ldr x5,[x1,#0]
MU x12,x13,x8,x5
MU x6,x14,x9,x5
adds x13,x13,x6
MU x6,x15,x10,x5
adcs x14,x14,x6
MU x6,x16,x11,x5
adcs x15,x15,x6
adc x16,x16,xzr
MR
M1 #8
M1 #16
M1 #24
ldp x6,x7,[x2]
ldp x0,x5,[x2,#16]
subs x16,x12,x6
sbcs x17,x13,x7
sbcs x6,x14,x0
sbcs x7,x15,x5
csel x12,x16,x12,hs
csel x13,x17,x13,hs
csel x14,x6,x14,hs
csel x15,x7,x15,hs
stp x12,x13,[x4]
stp x14,x15,[x4,#16]
ret
.globl _bareiss_vec_sub2x2_1
_bareiss_vec_sub2x2_1:
B1 0
ret
.globl _bareiss_vec_sub2x2_2
_bareiss_vec_sub2x2_2:
B1 0
B1 16
ret
.globl _bareiss_vec_sub2x2_3
_bareiss_vec_sub2x2_3:
B1 0
B1 16
B1 32
ret
.globl _bareiss_vec_sub2x2_4
_bareiss_vec_sub2x2_4:
B0
ret
.globl _bareiss_vec_sub2x2_5
_bareiss_vec_sub2x2_5:
B0
B1 64
ret
.globl _bareiss_vec_sub2x2_6
_bareiss_vec_sub2x2_6:
B0
B1 64
B1 80
ret
.globl _bareiss_vec_sub2x2_7
_bareiss_vec_sub2x2_7:
B0
B1 64
B1 80
B1 96
ret
.globl _bareiss_vec_sub2x2_8
_bareiss_vec_sub2x2_8:
B0
B6 64
ret
.globl _bareiss_vec_sub2x2_9
_bareiss_vec_sub2x2_9:
B0
B6 64
B1 128
ret
.globl _bareiss_vec_sub2x2_10
_bareiss_vec_sub2x2_10:
B0
B6 64
B1 128
B1 144
ret
.globl _bareiss_vec_sub2x2_11
_bareiss_vec_sub2x2_11:
B0
B6 64
B1 128
B1 144
B1 160
ret
.globl _bareiss_vec_sub2x2_12
.globl _bareiss_vec_sub2x2
_bareiss_vec_sub2x2_12:
_bareiss_vec_sub2x2:
B0
B6 64
B6 128
ret
.globl _bareiss_vec_sub3x1
_bareiss_vec_sub3x1:
ldp x4,x5,[x0]
ldr x6,[x0,#16]
MU x7,x8,x1,x2
MU x9,x10,x1,x3
adds x8,x8,x9
adc x10,x10,xzr
asr x11,x1,#63
and x12,x11,x2
and x13,x11,x3
subs x8,x8,x12
sbc x10,x10,x13
asr x11,x3,#63
and x12,x11,x1
sub x10,x10,x12
subs x4,x4,x7
sbcs x5,x5,x8
sbc x6,x6,x10
stp x4,x5,[x0]
str x6,[x0,#16]
ret
.globl _bareiss_vec_sub3x2_n
_bareiss_vec_sub3x2_n:
asr x15,x3,#63
.L0p:
ldp x5,x6,[x0]
ldr x7,[x0,#16]
ldp x8,x9,[x1],#16
MU x10,x11,x8,x2
MU x12,x13,x9,x2
adds x11,x11,x12
adc x13,x13,xzr
MU x12,x14,x8,x3
adds x11,x11,x12
adc x13,x13,x14
madd x13,x9,x3,x13
asr x14,x9,#63
and x14,x14,x2
sub x13,x13,x14
and x14,x15,x8
sub x13,x13,x14
subs x5,x5,x10
sbcs x6,x6,x11
sbc x7,x7,x13
stp x5,x6,[x0]
str x7,[x0,#16]
add x0,x0,#24
subs x4,x4,#1
b.ne .L0p
ret
.globl _bareiss_inv_d1
_bareiss_inv_d1:
clz x2,x0
lsl x19,x0,x2
mvn x10,x19
lsr x11,x19,#32
mov x12,#0xffffffff
DI x10,x13,.L1k,.L1j
DI x15,x10,.L1i,.L1h
orr x0,x10,x13,lsl #32
mov x1,x19
ret
.globl _bareiss_inv_d2
_bareiss_inv_d2:
clz x3,x1
cbz x3,.L0b
mov x4,#64
sub x4,x4,x3
lsl x19,x1,x3
lsr x5,x0,x4
orr x19,x19,x5
lsl x1,x0,x3
b .LM
.L0b:
mov x19,x1
mov x1,x0
.LM:
mvn x10,x19
lsr x11,x19,#32
mov x12,#0xffffffff
DI x10,x13,.L1o,.L1n
DI x15,x10,.L1m,.L1l
orr x0,x10,x13,lsl #32
MU x5,x6,x0,x1
mvn x7,x5
subs x8,x15,x1
sbc x9,xzr,xzr
subs x8,x8,x6
sbc x9,x9,xzr
tbz x9,#63,.L0a
.L09:
sub x0,x0,#1
adds x7,x7,x1
adcs x8,x8,x19
adc x9,x9,xzr
tbnz x9,#63,.L09
.L0a:
mov x2,x19
ret
.globl _bareiss_div_u2d1_inv
_bareiss_div_u2d1_inv:
udiv x9,x1,x2
msub x1,x9,x2,x1
cbz x5,.Lw
lsl x1,x1,x5
lsr x7,x0,x6
orr x1,x1,x7
lsl x0,x0,x5
.Lw:
G2 x1,x0,x3,x4,x7,x8,.L1r,.L1s
mov x0,x7
mov x1,x9
ret
.globl _bareiss_div_u3d1_2q
_bareiss_div_u3d1_2q:
cbz x5,.Lx
SL3 x2,x1,x0,x5,x6,x7
.Lx:
G2 x2,x1,x3,x4,x9,x10,.L1t,.L1u
G2 x10,x0,x3,x4,x7,x8,.L1v,.L1w
mov x0,x7
mov x1,x9
ret
.globl _bareiss_div_u3d2_1q
_bareiss_div_u3d2_1q:
cbz x6,.Lh
SL3 x2,x1,x0,x6,x7,x8
.Lh:
G3 x2,x1,x0,x4,x3,x5,x9,x10,x11,.L11,.L12,.L13
mov x0,x9
ret
.globl _bareiss_div_u3d2_inv
_bareiss_div_u3d2_inv:
cbz x6,.Li
lsr x8,x2,x7
SL3 x2,x1,x0,x6,x7,x9
G3 x8,x2,x1,x4,x3,x5,x12,x10,x11,.L14,.L15,.L16
b .Lj
.Li:
subs x11,x1,x3
sbcs x10,x2,x4
cset x12,hs
csel x11,x11,x1,hs
csel x10,x10,x2,hs
.Lj:
G3 x10,x11,x0,x4,x3,x5,x9,x10,x11,.L17,.L18,.L19
mov x0,x9
mov x1,x12
ret
.globl _bareiss_div_u4d2_2q
_bareiss_div_u4d2_2q:
ldp x5,x6,[x0]
ldp x7,x8,[x0,#16]
cbz x4,.Ly
lsl x8,x8,x4
lsr x10,x7,x9
orr x8,x8,x10
SL3 x7,x6,x5,x4,x9,x10
.Ly:
G3 x8,x7,x6,x2,x1,x3,x12,x10,x11,.L1x,.L1y,.L1z
G3 x10,x11,x5,x2,x1,x3,x9,x10,x11,.L1A,.L1B,.L1C
mov x0,x9
mov x1,x12
ret
.globl _bareiss_div_knuth
_bareiss_div_knuth:
sub x6,x4,#1
ldr x7,[x1,x6,lsl #3]
clz x8,x7
mov x9,#64
sub x9,x9,x8
cbz x8,.Lk
DS x1,x5,x4,.L1c
DS x0,x0,x3,.L1d
str x11,[x0,x3,lsl #3]
mov x1,x5
b .LA
.Lk:
str xzr,[x0,x3,lsl #3]
.LA:
ldr x19,[x1,x6,lsl #3]
mvn x10,x19
lsr x11,x19,#32
mov x12,#0xffffffff
DI x10,x13,.L10,.L0U
DI x15,x10,.L0Z,.L0T
orr x20,x10,x13,lsl #32
cmp x4,#1
b.eq .L7
sub x10,x4,#2
ldr x21,[x1,x10,lsl #3]
sub x22,x3,x4
.La:
add x23,x22,x4
ldr x10,[x0,x23,lsl #3]
sub x24,x23,#1
ldr x11,[x0,x24,lsl #3]
cmp x10,x19
b.lo .Lb
mvn x12,xzr
adds x13,x11,x19
b.hs .L1
b .L02
.Lb:
DQ .L1D,.L02
sub x25,x24,#1
ldr x14,[x0,x25,lsl #3]
.LC:
MU x15,x16,x12,x21
cmp x16,x13
b.lo .L1
b.hi .Lc
cmp x15,x14
b.ls .L1
.Lc:
sub x12,x12,#1
adds x13,x13,x19
b.lo .LC
.L1:
add x25,x0,x22,lsl #3
mov x26,x1
mov x27,x4
mov x14,#0
.L01:
ldr x15,[x26],#8
ldr x16,[x25]
MU x17,x13,x12,x15
adds x17,x17,x14
adc x14,x13,xzr
subs x16,x16,x17
cinc x14,x14,lo
str x16,[x25],#8
subs x27,x27,#1
b.ne .L01
ldr x16,[x25]
subs x16,x16,x14
str x16,[x25]
b.hs .LB
sub x12,x12,#1
add x25,x0,x22,lsl #3
mov x26,x1
mov x27,x4
adds xzr,xzr,xzr
.L00:
ldr x15,[x26],#8
ldr x16,[x25]
adcs x16,x16,x15
str x16,[x25],#8
sub x27,x27,#1
cbnz x27,.L00
ldr x16,[x25]
adc x16,x16,xzr
str x16,[x25]
.LB:
str x12,[x2,x22,lsl #3]
subs x22,x22,#1
b.ge .La
ret
.L7:
mov x22,x3
ldr x10,[x0,x22,lsl #3]
.Lz:
sub x22,x22,#1
ldr x11,[x0,x22,lsl #3]
DQ .L1a,.L1b
str x12,[x2,x22,lsl #3]
mov x10,x13
cbnz x22,.Lz
str x10,[x0]
ret
.globl _bareiss_swap_u3d1
_bareiss_swap_u3d1:
ldp x8,x9,[x0]
ldr x10,[x0,#16]
ldp x11,x12,[x1]
ldr x13,[x1,#16]
mov x25,#64
sub x25,x25,x7
asr x26,x2,#63
U3 x8,x9,x10,x2,x14,x15,x16,x17
SC3 x8,x9,x10,x26,x15,x16,x17,subs,sbcs,sbc,x20,x21,x22
U3 x11,x12,x13,x3,x23,x20,x21,x22
adds x14,x14,x23
adcs x15,x15,x20
adcs x16,x16,x21
adc x17,x17,x22
U3S x0,.L1p,x7,x25,x6,x5,x20,x21,x22,x19,x19
U3 x8,x9,x10,x4,x14,x15,x16,x17
U3 x11,x12,x13,x2,x27,x20,x21,x22
SC3 x11,x12,x13,x26,x20,x21,x22,subs,sbcs,sbc,x23,x24,x19
subs x14,x14,x27
sbcs x15,x15,x20
sbcs x16,x16,x21
sbc x17,x17,x22
U3S x1,.L1q,x7,x25,x6,x5,x20,x21,x22,x19,x19
ret
.globl _bareiss_swap_u2d1
_bareiss_swap_u2d1:
ldp x8,x9,[x0]
ldp x11,x12,[x1]
mov x25,#64
sub x25,x25,x7
asr x26,x2,#63
U2 x8,x9,x2,x14,x15,x16
SC2 x8,x9,x26,x15,x16,subs,sbc,x20,x21
U2 x11,x12,x3,x23,x20,x21
adds x14,x14,x23
adcs x15,x15,x20
adc x16,x16,x21
UD x0,.L1J
U2 x8,x9,x4,x14,x15,x16
U2 x11,x12,x2,x27,x20,x21
SC2 x11,x12,x26,x20,x21,subs,sbc,x23,x24
subs x14,x14,x27
sbcs x15,x15,x20
sbc x16,x16,x21
UD x1,.L1K
ret
.globl _bareiss_swap_u3d1g2
_bareiss_swap_u3d1g2:
ldp x9,x10,[x0]
ldr x11,[x0,#16]
ldp x12,x13,[x1]
ldr x28,[x1,#16]
mov x25,#64
sub x25,x25,x8
asr x26,x2,#63
U3 x9,x10,x11,x2,x14,x15,x16,x17
SC3 x9,x10,x11,x26,x15,x16,x17,subs,sbcs,sbc,x20,x21,x22
U3 x12,x13,x28,x3,x23,x20,x21,x22
adds x14,x14,x23
adcs x15,x15,x20
adcs x16,x16,x21
adc x17,x17,x22
U3S x0,.L1V,x8,x25,x7,x6,x20,x21,x22,x19,x19
U3 x9,x10,x11,x4,x14,x15,x16,x17
MU x19,x20,x9,x5
adds x15,x15,x19
MU x19,x21,x10,x5
adcs x20,x20,x19
adc x21,x21,xzr
madd x21,x11,x5,x21
adds x16,x16,x20
adc x17,x17,x21
U3 x12,x13,x28,x2,x27,x20,x21,x22
SC3 x12,x13,x28,x26,x20,x21,x22,subs,sbcs,sbc,x23,x24,x19
subs x14,x14,x27
sbcs x15,x15,x20
sbcs x16,x16,x21
sbc x17,x17,x22
U3S x1,.L1W,x8,x25,x7,x6,x20,x21,x22,x19,x19
ret
.globl _bareiss_swap_u3d2
_bareiss_swap_u3d2:
ld64b x20,[x2]
ldp x28,x29,[x2,#64]
ldp x3,x4,[x0]
ldr x5,[x0,#16]
ldp x6,x7,[x1]
ldr x8,[x1,#16]
tbnz x29,#6,.Lv
mov x9,#64
sub x9,x9,x29
M4 x3,x4,x5,x20,x21,x13,x14,x15,x16
asr x10,x5,#63
and x19,x20,x10
sub x16,x16,x19
asr x11,x21,#63
SC2 x3,x4,x11,x15,x16,subs,sbc,x19,x17
asr x19,x8,#63
and x19,x19,x22
sub x16,x16,x19
M4 x6,x7,x8,x22,x23,x10,x11,x12,x22
adds x13,x13,x10
adcs x14,x14,x11
adcs x15,x15,x12
adc x16,x16,x22
S2 x0,.L0X
M4 x3,x4,x5,x24,x25,x13,x14,x15,x16
asr x10,x5,#63
and x19,x24,x10
sub x16,x16,x19
asr x19,x8,#63
and x19,x19,x20
add x16,x16,x19
M4 x6,x7,x8,x20,x21,x22,x23,x10,x12
asr x11,x21,#63
SC2 x6,x7,x11,x10,x12,subs,sbc,x19,x17
subs x13,x13,x22
sbcs x14,x14,x23
sbcs x15,x15,x10
sbc x16,x16,x12
S2 x1,.L0Y
ret
.Lv:
and x29,x29,#63
mov x9,#64
sub x9,x9,x29
M5 x3,x4,x5,x20,x21
asr x27,x5,#63
SC2 x20,x21,x27,x16,x17,subs,sbc,x19,x10
asr x2,x21,#63
SC3 x3,x4,x5,x2,x15,x16,x17,subs,sbcs,sbc,x19,x10,x11
M3H x22,x13
adds x14,x14,x10
adcs x15,x15,x11
adcs x16,x16,x12
adc x17,x17,xzr
M3H x23,x14
adds x15,x15,x10
adcs x16,x16,x11
adc x17,x17,x12
asr x12,x8,#63
SC2 x22,x23,x12,x16,x17,subs,sbc,x19,x10
mov x23,x12
U3S x0,.L0V,x29,x9,x28,x26,x10,x11,x12,x11,x12
M5 x3,x4,x5,x24,x25
SC2 x24,x25,x27,x16,x17,subs,sbc,x19,x10
M3S x20,xzr,x13,x14,x15,x16,sbcs
sbc x17,x17,xzr
subs x14,x14,x22
sbcs x15,x15,x19
sbcs x16,x16,xzr
sbc x17,x17,xzr
M3S x21,x14,x14,x15,x16,x17,sbc
subs x15,x15,x22
sbcs x16,x16,x19
sbc x17,x17,xzr
SC2 x20,x21,x23,x16,x17,adds,adc,x19,x10
SC3 x6,x7,x8,x2,x15,x16,x17,adds,adcs,adc,x19,x10,x11
U3S x1,.L0W,x29,x9,x28,x26,x10,x11,x12,x11,x12
ret
.globl _bareiss_swap_u4d2
_bareiss_swap_u4d2:
ld64b x20,[x2]
ldp x28,x29,[x2,#64]
ldp x3,x4,[x0]
ldp x5,x6,[x0,#16]
ldp x7,x8,[x1]
ldp x9,x10,[x1,#16]
M6 x3,x4,x5,x6,x20,x21
asr x2,x6,#63
SC2 x20,x21,x2,x15,x16,subs,sbc,x19,x17
asr x2,x21,#63
and x19,x3,x2
and x17,x4,x2
subs x13,x13,x19
sbcs x14,x14,x17
and x19,x5,x2
and x17,x6,x2
sbcs x15,x15,x19
sbc x16,x16,x17
MO x7,x8,x9,x10,x22,x23,adds,adcs,adc
asr x2,x10,#63
SC2 x22,x23,x2,x15,x16,subs,sbc,x19,x17
U4 x0,.L1T,.L1P,.L1N,.L1R
M6 x3,x4,x5,x6,x24,x25
asr x2,x6,#63
SC2 x24,x25,x2,x15,x16,subs,sbc,x19,x17
MO x7,x8,x9,x10,x20,x21,subs,sbcs,sbc
asr x2,x10,#63
SC2 x20,x21,x2,x15,x16,adds,adc,x19,x17
asr x2,x21,#63
and x19,x7,x2
and x17,x8,x2
adds x13,x13,x19
adcs x14,x14,x17
and x19,x9,x2
and x17,x10,x2
adcs x15,x15,x19
adc x16,x16,x17
U4 x1,.L1U,.L1Q,.L1O,.L1S
ret
