.macro S a,c,e,f
ldr x\a,[x\c,x\e,lsl #\f]
.endm
.macro R a,c
sub x\a,x\a,#\c
.endm
.macro Z a,c
subs x\a,x\a,x\c
.endm
.macro K a,c
cmp x\a,#\c
.endm
.macro d a,c
lsr x\a,x\a,#\c
.endm
.macro E a
b.lo \a
.endm
.macro g a,c
sbc x\a,x\a,x\c
.endm
.macro n a,c
ld64b x\a,[x\c]
.endm
.macro m a,c
st64b x\a,[x\c]
.endm
.macro l a,c
lsl x\a,x\a,#\c
.endm
.macro X a,c,e
subs x\a,x\c,x\e
.endm
.macro a a,c,e,f
madd x\a,x\c,x\e,x\f
.endm
.macro w
bl pt_ladd
.endm
.macro P a,c,e
asr x\a,x\c,#\e
.endm
.macro Y4 a,c
csel x\a,x\c,x\a,hs
.endm
.macro U a,c,e
sub x\a,x\c,x\e
.endm
.macro q a,c,e,f
ldp x\a,x\c,[x\e,#\f]
.endm
.macro Y a,c,e
sub x\a,x\c,#\e
.endm
.macro Y9 a,c,e,f
add x\a,x\c,#\e,lsl #\f
.endm
.macro Ya a,c,e
orr x\a,x\a,x\c,lsl #\e
.endm
.macro p a,c
str x\a,[x\c]
.endm
.macro z a,c
and x\a,x\a,#\c
.endm
.macro Yk
add x19,x15,#S_BPL
.endm
.macro Yl a,c
csel x\a,x\c,x\a,eq
.endm
.macro Ym
cbnz w3,.Le
b .L4
.endm
.macro Yn
add x15,x15,#(S_E3S>>12),lsl #12
.endm
.macro u a,c,e,f
msub x\a,x\c,x\e,x\f
.endm
.macro Yq
mov x3,#S_X
.endm
.macro W a
b.ne \a
.endm
.macro x a,c,e
ldr x\a,[x\c,#\e]
.endm
.macro Yt a,c
asr x\a,x\a,#\c
.endm
.macro f a,c
mov x\a,x\c
.endm
.macro e a,c
cmp x\a,x\c
.endm
.macro Yw
ldr x0,[x9,x0,lsl #3]
br x0
.endm
.macro o a,c,e
tbnz x\a,#\c,\e
.endm
.macro D a,c
add x\a,x\a,#\c
.endm
.macro J1 a,c,e,f
ldr x\a,[x\c,#\e]
add x\a,x\a,x\f
str x\a,[x\c,#\e]
.endm
.macro J2
ldr x22,[x28,#O_ARENA]
ldp x26,x27,[x28,#O_DA0]
mov x12,#KKEY
mov x21,#(KKEY*LASTADD)
mov x13,#(NMAXPOS-1)
.endm
.macro J3 a,c,e,f
ldr x\a,[x\c,#\e]
sub x\a,x\a,x\f
str x\a,[x\c,#\e]
.endm
.macro J4
str x30,[x28,#O_SPSAVE]
ldr x4,[x28,#O_GLB]
ldp x10,x11,[x4,#G_LANE]
.endm
.macro t a,c,e,f,g,j
str x\a,[x\c,#\e]
stp x\f,x\g,[x\c,#\j]
.endm
.macro A a,c
mov x\a,x\c
.endm
.macro C a,c
mov x\a,#\c
.endm
.macro O a,c
add x\a,x\a,x\c
.endm
.macro J9
ldr x30,[x28,#O_SPSAVE]
.endm
.macro Ja
ldrh w0,[x11,x0,lsl #1]
.endm
.macro Jc
str x22,[x28,#O_ARENA]
.endm
.macro Jd
str xzr,[x22,#-8]
stp xzr,xzr,[x22,#16]
.endm
.macro Je
ldr x15,[x28,#O_SCR]
.endm
.macro Jf
adds w7,w7,#1
strh w7,[x29,x6,lsl #1]
sub x4,x25,#1
csel x25,x4,x25,eq
.endm
.macro k a,c,e
madd x\a,x\c,x\e,x\a
.endm
.macro j a,c
ldr x\a,[sp,#\c]
.endm
.macro Ji
ldp x4,x5,[x17],#16
ldr x6,[x17],#8
.endm
.macro c a,c
sub x\a,x\a,x\c
.endm
.macro Jm
sub w7,w7,#1
strh w7,[x29,x6,lsl #1]
cmn w7,#1
cinc x25,x25,eq
.endm
.macro Jn
sub x3,x8,x3
ldrh w7,[x14,x3,lsl #1]
strh w13,[x14,x3,lsl #1]
.endm
.macro Jo a,c
sub sp,sp,#\a
str x\c,[sp]
.endm
.macro Jp a,c
ldr x\a,[sp]
add sp,sp,#\c
.endm
.macro I a,c
cmp x\a,x\c
.endm
.macro Jr a,c,e
add x\a,x\a,x\c,lsl #\e
.endm
.macro Js
ldrh w0,[x19],#2
ldrh w1,[x19]
.endm
.macro Jt
ldr x13,[x28,#O_SCR]
add x13,x13,#(S_BMS>>12),lsl #12
.endm
.macro Ju a,c,e,f
ldr w\a,[x\c,x\e,lsl #\f]
.endm
.macro r a,c
subs x\a,x\a,#\c
.endm
.macro Jw
orr x7,x7,x19,lsl #17
str w7,[x30,x13,lsl #2]
.endm
.macro Q a,c,e
add x\a,x\c,#\e
.endm
.macro i a,c,e
str x\a,[x\c],#\e
.endm
.macro h a,c,e
str x\a,[x\c,#\e]
.endm
.macro T a,c,e
add x\a,x\c,x\e
.endm
.macro JB a,c
str x\a,[sp,#\c]
.endm
.macro JC
ldr x24,[x28,#O_EMPTY]
.endm
.macro JD
add x2,x0,x0,lsl #2
add x2,x14,x2,lsl #4
.endm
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
.set ODDADD,2*SLOTN
.set SPANK,KKEY*3*SLOTN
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
.if ((KKEY*3*SLOTN) % 8) != 0
.error "KKEY*3*(NMAXPOS+1) must be a multiple of 8"
.endif
.if (NF+PBITS) > 30
.error "directory index field (NF+PBITS) must be <= 30 bits"
.endif
.if (1<<NF) > 1020
.error "2^NF must be <= 1020 (scratch bytemap)"
.endif
.if (KKEY*(NMAXPOS+2*SLOTN)) > 65535
.error "key constants must fit a 16-bit immediate"
.endif
.altmacro
.set _gid,0
.macro ROWDISP
ld64b x0,[x19]
add x2,x2,x24
add x5,x5,x25
ldr x0,[x9,x0,lsl #3]
br x0
.endm
.macro ROWDISP_ODD
add x2,x6,x24
add x5,x7,x25
ldr x0,[x9,x3,lsl #3]
br x0
.endm
.macro ROWDISP_EVEN
add x19,x19,#64
ld64b x0,[x19]
add x2,x2,x24
add x5,x5,x25
ldr x0,[x9,x0,lsl #3]
br x0
.endm
.macro T0 f,da,ob
.if \da == 1
add x2,x2,x26
.elseif \da == 2
add x2,x2,x26,lsl #1
.elseif \da == 3
add x2,x2,x12
.endif
ldadd x1,x0,[x2]
.if \ob == 0
ldr x28,[x5]
.elseif \ob == 1
ldr x28,[x5,x27]
.elseif \ob == 2
ldr x28,[x5,x11]
.elseif \ob == 3
ldr x28,[x5,x13]
.elseif \ob == 4
ldr x28,[x5,x15]
.elseif \ob == 5
ldr x28,[x5,x17]
.elseif \ob == 6
ldr x28,[x5,x16]
.elseif \ob == 7
ldr x28,[x5,x4]
.elseif \ob == 8
ldr x28,[x5,x27,lsl #3]
.endif
str x28,[x0]
.if \f == 9
T1 %_gid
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
.macro T1 a
tbnz x0,#15,.Lpf_\a
.Lpc_\a:
.endm
.macro T2 a
.Lpf_\a:
adr x10,.Lpc_\a
b pt_flush_sync
.endm
.macro T3 first,n
.set _c,\first
.rept \n
T2 %_c
.set _c,_c + 1
.endr
.endm
.macro T4 ell
.if \ell == 0
ROWDISP_ODD
.elseif \ell == 1
b .Lp_top2
.else
ROWDISP_EVEN
.endif
.endm
.macro LBLT f,ell,fam,k
.Lpt\f\ell\()_\fam\()_\k:
.endm
.macro T5 f,a,e
.if \a == 0
.if \e >= 1
T0 \f,0,0
.endif
.if \e >= 2
T0 \f,1,1
.endif
.if \e >= 3
T0 \f,1,2
.endif
.if \e >= 4
T0 \f,1,3
.endif
.if \e >= 5
T0 \f,1,4
.endif
.if \e >= 6
T0 \f,1,5
.endif
.if \e >= 7
T0 \f,1,6
.endif
.if \e >= 8
T0 \f,1,7
.endif
.if \e >= 9
T0 \f,1,8
.endif
.elseif \a == 1
.if \e >= 1
T0 \f,0,0
.endif
.if \e >= 2
T0 \f,1,1
.endif
.if \e >= 3
T0 \f,2,3
.endif
.if \e >= 4
T0 \f,1,4
.endif
.if \e >= 5
T0 \f,2,6
.endif
.if \e >= 6
T0 \f,1,7
.endif
.elseif \a == 2
.if \e >= 1
T0 \f,0,0
.endif
.if \e >= 2
T0 \f,2,2
.endif
.if \e >= 3
T0 \f,1,3
.endif
.if \e >= 4
T0 \f,2,5
.endif
.if \e >= 5
T0 \f,1,6
.endif
.if \e >= 6
T0 \f,2,8
.endif
.elseif \a == 3
.if \e >= 1
T0 \f,0,0
.endif
.if \e >= 2
T0 \f,3,3
.endif
.if \e >= 3
T0 \f,3,6
.endif
.elseif \a == 4
.if \e >= 1
T0 \f,1,1
.endif
.if \e >= 2
T0 \f,1,2
.endif
.if \e >= 3
T0 \f,2,4
.endif
.if \e >= 4
T0 \f,1,5
.endif
.if \e >= 5
T0 \f,2,7
.endif
.if \e >= 6
T0 \f,1,8
.endif
.elseif \a == 5
.if \e >= 1
T0 \f,1,1
.endif
.if \e >= 2
T0 \f,3,4
.endif
.if \e >= 3
T0 \f,3,7
.endif
.else
.if \e >= 1
T0 \f,2,2
.endif
.if \e >= 2
T0 \f,3,5
.endif
.if \e >= 3
T0 \f,3,8
.endif
.endif
.endm
.macro RTOWER f,ell,fam,bsz,r,qmax
.set _id0,_gid
.set _q,\qmax
.rept \qmax
LBLT \f,\ell,\fam,%(_q * \bsz + \r)
T5 \f,\fam,\bsz
ADV9 \fam
.set _q,_q - 1
.endr
LBLT \f,\ell,\fam,\r
T5 \f,\fam,\r
T4 \ell
.if \f == 9
T3 %_id0,%(\qmax * \bsz + \r)
.endif
.endm
.macro T6 f,ell,fam,bsz,nmax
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
.macro T7 f,a
T6 \f,\a,0,9,NMAXPOS
T6 \f,\a,1,6,NTWA
T6 \f,\a,2,6,NTWA
T6 \f,\a,3,3,NTWS
T6 \f,\a,4,6,NSA1
T6 \f,\a,5,3,NSS1
T6 \f,\a,6,3,NSS2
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
.set FR_MB,128
.set FR_S0,136
.set FR_S1,152
.set FR_S2,168
.set FR_S3,184
.set FR_E3,192
.set FR_M3X,200
.set FR_P2,208
.set FR_MU,256
.set FR_DA1,280
.set FR_DA2,304
.set FR_PTR0,416
.set FR_E3CUR,424
.set FR_PTRS,432
.set FR_L3PIN,440
.set FR_U3,3846
.set L3_AB,80
.set L3_D3,128
//@seg handoff3a
pt_handoff3:
ldp x20,x23,[x30,#L3_AB]
ldp x10,x13,[x30,#L3_D3]
k 20,0,10
k 23,0,13
lsr x10,x6,#EB
ubfx x13,x2,#CW3,#NF3
P 3,2,32
bfi x10,x13,#E3CELLSH,#NF3
ldr x13,[sp,#FR_E3]
S 8,13,10,3
//@end
//@seg handoff3b
ldr x5,[x8],#8
O 5,3
//@end
//@seg handoff3c
pt_handoff3c:
add sp,sp,#FR_MU
ld64b x10,[sp]
Y 3,5,1
u 21,10,3,7
u 22,12,3,4
k 20,5,16
k 23,5,17
ldp x11,x9,[sp,#(FR_M3X-FR_MU)]
ldrh w11,[x11,w5,sxtw #1]
ldrh w12,[sp,#(FR_U3-FR_MU)]
O 11,12
S 30,9,11,3
sub x0,sp,#(FR_MU-FR_MB)
n 10,0
//@end
//@seg node_L2
.Lp_top2:
ldr w19,[x8],#4
tbnz w19,#31,.Lp_exit
ld64b x0,[sp]
c 21,0
c 22,2
P 0,21,32
ubfx x2,x21,#CW,#NF
u 24,29,0,22
bfxil x19,x24,#CW,#NF
Yt 24,32
bfi x19,x2,#DIRF1SH,#NF
ldr x19,[x1,x19,lsl #3]
add x2,x0,x24,lsl #12
ldrh w2,[x4,w2,sxtw #1]
a 25,0,5,23
k 25,24,27
madd x24,x24,x26,x20
k 24,0,3
O 20,6
O 23,7
ldr x9,[x30,x2]
ldr x30,[x30]
//@end
//@seg row_disp
.Lp_row:
n 0,19
O 2,24
O 5,25
Yw
//@end
//@seg l3_exit
.Lp_exit:
sub sp,sp,#FR_MU
ldp x16,x17,[sp,#FR_L3PIN]
b pt_l3_next
//@end
//@seg pt_flush_sync
pt_flush_sync:
sub x28,x0,#8,lsl #12
ldr x0,[x28]
cbz x0,.Lpf_dummy
C 0,4089
stp x29,x30,[sp,#-16]!
ldr x29,[sp,#(480-FR_MU+16)]
stp x0,x29,[x28,#8]
A 0,28
ldr x28,[sp,#(400-FR_MU+16)]
.Lpf_apply:
bl e9_spill_push
ldp x29,x30,[sp],#16
br x10
.Lpf_dummy:
Q 0,28,64
p 0,2
br x10
//@end
//@seg null_nl
.Lq:
T 2,6,24
T 5,7,25
ldr x0,[x9,x3,lsl #3]
br x0
//@end
//@seg null_last
.Lp:
b .Lp_top2
//@end
//@seg null_ev
.Lo:
D 19,64
n 0,19
O 2,24
O 5,25
Yw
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
Je
Q 3,0,1
lsl x3,x3,#PB
R 3,1
mov x4,#(1<<38)
cmp x0,#PBMAX
csel x19,x4,x3,eq
lsl x3,x1,#DIRF1SH
orr x3,x3,x0,lsl #NF
ldr x4,[x28,#O_DIR]
add x4,x4,x3,lsl #3
str x4,[x28,#O_TDIRP]
C 27,1
l 27,32
mov x16,#NFV
C 17,1
Yq
T 9,15,3
lsl x0,x1,#CW
U 5,27,2
R 5,1
mov x3,#CELLW
T 6,2,3
R 6,1
C 7,0
C 8,0
mov x12,#OFFKEY
mov x3,#SPANK
T 14,12,3
T 13,14,3
C 10,0x7fffffffffffffff
C 11,0x8000000000000000
//@end
.macro T8 a
subs x2,x0,x20
csel x2,x2,xzr,hi
lsr x2,x2,#13
mul x2,x2,x2
umulh x2,x2,x21
subs x3,x19,x2
b.lo .Lx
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
stp x1,x2,[x9,#-40]!
stp x7,x8,[x9,#16]
str \a,[x9,#32]
add x0,x0,x27
add x5,x5,x23
add x6,x6,x23
sub x7,x7,x25
sub x8,x8,x26
.endm
//@seg gen_neg
.L09:
T8 x12
T8 x13
T8 x14
b .L09
//@end
//@seg gn_to_gp
.Lx:
str x9,[x28,#O_TNEG]
ldr x1,[x28,#O_TMP]
add x1,x1,#1
lsl x1,x1,#CW
U 0,27,1
D 0,1
ldr x2,[x28,#O_K0]
U 5,27,2
c 5,23
R 5,1
mov x3,#CELLW
T 6,2,3
c 6,23
R 6,1
A 7,25
A 8,26
Yq
T 9,15,3
mov x3,#SPANK
add x12,x3,#OFFKEY
T 13,12,3
mov x14,#OFFKEY
//@end
.macro T9 a
subs x2,x0,x20
csel x2,x2,xzr,hi
lsr x2,x2,#13
mul x2,x2,x2
umulh x2,x2,x21
subs x3,x19,x2
b.lo .Lw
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
stp x1,x2,[x9],#40
stp x7,x8,[x9,#-24]
str \a,[x9,#-8]
add x0,x0,x27
sub x5,x5,x23
sub x6,x6,x23
add x7,x7,x25
add x8,x8,x26
.endm
//@seg gen_pos
.L08:
T9 x12
T9 x13
T9 x14
b .L08
//@end
//@seg pair_post
.Lw:
P 2,10,32
P 3,11,32
mov x5,#(KKEY-4-OFFKEY)
cmn x2,#OFFKEY
ccmp x3,x5,#0,ge
cset x25,gt
ldr x11,[x28,#O_TNEG]
ldr x20,[x28,#O_TDIRP]
JC
A 16,9
str x16,[x28,#O_TPOS]
str x25,[x28,#O_TSLOW]
I 11,16
b.eq .L6
Yk
strh wzr,[x19],#2
A 4,15
mov x5,#NFV
T 6,15,5
//@end
.macro Ta r,a
\a:
rbit x7,\r
clz x7,x7
add x7,x8,x7,lsr #3
strh w7,[x19],#2
sub x9,\r,#1
ands \r,\r,x9
b.ne \a
.endm
//@seg bp_scan
.L1j:
ldp x2,x3,[x4],#16
orr x7,x2,x3
cbz x7,.L0w
stp xzr,xzr,[x4,#-16]
U 8,4,15
R 8,16
cbz x2,.L0A
Ta x2,.Lsc_b1
.L0A:
cbz x3,.L0w
add x8,x8,#8
Ta x3,.Lsc_b2
.L0w:
I 4,6
E .L1j
//@end
//@seg pair_arr_init
p zr,4
mov x5,#NFV
strh w5,[x19]
Yk
J2
cbz x25,.LX
//@end
//@seg pair_arr
.L0I:
Js
lsl x10,x0,#CW
A 17,11
bl pt_rows
add x2,x20,x0,lsl #3
U 3,1,0
tbz x3,#0,.L0b
i 7,2,8
.L0b:
d 3,1
cbz x3,.L0c
.L0a:
stp x7,x7,[x2],#16
r 3,1
W .L0a
.L0c:
cmp x1,#NFV
W .L0I
Jc
J9
ret
//@end
//@seg pair_inc_init
.LX:
Q 14,15,1024
Y9 30,15,4,12
add x10,x15,#12,lsl #12
Y9 29,15,60,12
A 17,11
lsl x11,x27,#3
c 11,27
A 9,10
A 0,29
C 13,1
C 19,0
C 25,0
D 22,63
bic x22,x22,#63
A 23,22
mov x8,#NFV
.LZ:
ldp x1,x2,[x17],#16
Ji
ubfx x3,x1,#CW,#NF
cbz x3,.L0K
Jn
Jw
D 13,1
.L0K:
ubfx x3,x2,#CW,#NF
cbz x3,.L0O
Jn
orr x7,x7,#0x10000
Jw
D 13,1
.L0O:
Yt 1,32
Yt 2,32
X 7,2,1
strh w7,[x0],#2
k 4,1,26
k 5,1,27
k 6,7,12
O 6,1
o 9,5,.L0L
C 3,8
stp x6,x3,[x9]
t 4,9,16,11,5,32
D 9,32
b .L0R
.L0L:
add x3,x6,x21,lsl #1
t 3,9,-8,4,5,16
D 9,32
.L0R:
tbnz w7,#31,.Lh
o 22,5,.L0P
C 3,8
stp x6,x3,[x22]
t 4,22,16,11,5,32
D 22,32
b .Lu
.L0P:
add x3,x6,x21,lsl #1
t 3,22,-8,4,5,16
D 22,32
b .Lu
.Lh:
D 25,1
.Lu:
D 19,1
I 17,16
E .LZ
str x19,[x28,#O_TMP]
tbz x9,#5,.L0M
J1 6,9,-32,21
h zr,9,-8
stp xzr,xzr,[x9,#16]
D 9,32
b .L0N
.L0M:
J3 6,9,-40,21
.L0N:
A 16,9
U 12,16,10
d 12,6
R 12,1
and x3,x12,#15
adr x11,.Lf
sub x11,x11,x3,lsl #4
adr x4,.L07
K 12,16
Y4 11,4
Yk
Js
I 22,23
b.eq .L00
tbz x22,#5,.L0Q
J1 6,22,-32,21
Jd
D 22,32
A 13,23
b .L0
.L0Q:
J3 6,22,-40,21
A 13,23
b .L0
.L00:
A 13,24
b .L0
//@end
//@seg pair_inc_bp
.L1u:
Js
ldrh w3,[x14,x0,lsl #1]
strh wzr,[x14,x0,lsl #1]
.Le:
Ju 4,30,3,2
and x3,x4,#0xffff
lsr x6,x4,#17
ldrsh w7,[x29,x6,lsl #1]
bic x8,x6,#1
add x8,x10,x8,lsl #5
o 6,0,.L0Y
tbnz w4,#16,.L06
J1 4,8,16,26
J1 5,8,40,27
ldr x4,[x8]
sub x4,x4,#(KKEY-1)
p 4,8
Jm
Ym
.L06:
ldr x4,[x8]
add x4,x4,#KKEY
p 4,8
Jf
Ym
.L0Y:
tbnz w4,#16,.L05
q 4,5,8,48
O 4,26
O 5,27
stp x4,x5,[x8,#48]
x 4,8,24
sub x4,x4,#(KKEY-1)
h 4,8,24
Jm
Ym
.L05:
x 4,8,24
add x4,x4,#KKEY
h 4,8,24
Jf
cbnz w3,.Le
.L4:
A 13,22
A 17,10
cbnz x25,.L03
br x11
.L07:
lsr x23,x12,#4
.L0Z:
.rept 16
n 2,17
D 17,64
m 2,22
D 22,64
.endr
r 23,1
W .L0Z
and x3,x12,#15
adr x4,.Lf
sub x4,x4,x3,lsl #4
br x4
.rept 15
n 2,17
D 17,64
m 2,22
D 22,64
.endr
.Lf:
n 2,17
m 2,22
D 22,64
.L0:
U 3,1,0
lsr x4,x3,#4
cbz x4,.L10
.L1A:
.rept 8
stp x13,x13,[x20],#16
.endr
r 4,1
W .L1A
.L10:
ubfx x4,x3,#1,#3
adr x5,.L1y
sub x5,x5,x4,lsl #2
br x5
.rept 7
stp x13,x13,[x20],#16
.endr
.L1y:
tbz x3,#0,.L1z
i 13,20,8
.L1z:
cmp x1,#NFV
W .L1u
Jc
J9
ret
.L03:
A 8,10
ldr x6,[x28,#O_TMP]
tbz x6,#0,.L01
J3 4,16,-64,21
b .L0U
.L01:
J1 4,16,-40,21
.L0U:
lsl x7,x27,#3
c 7,27
A 9,29
C 23,0
.L0x:
ldrsh w2,[x9],#2
tbnz w2,#31,.Lv
o 23,0,.L0T
ldr x4,[x8]
x 2,8,16
x 3,8,40
b .L1s
.L0T:
x 4,8,24
sub x4,x4,x21,lsl #1
q 2,3,8,48
.L1s:
o 22,5,.L0S
C 5,8
stp x4,x5,[x22]
t 2,22,16,7,3,32
D 22,32
b .Lv
.L0S:
Jr 4,21,1
t 4,22,-8,2,3,16
D 22,32
.Lv:
o 23,0,.L04
D 23,1
I 23,6
E .L0x
b .L0V
.L04:
D 8,64
D 23,1
I 23,6
E .L0x
.L0V:
tbz x6,#0,.L02
J1 4,16,-64,21
b .L0W
.L02:
J3 4,16,-40,21
.L0W:
I 22,13
b.eq .L1t
tbz x22,#5,.L0X
J1 4,22,-32,21
Jd
D 22,32
b .L0
.L0X:
J3 4,22,-40,21
b .L0
.L1t:
A 13,24
b .L0
//@end
//@seg pair_empty
.L6:
A 0,24
A 1,24
A 2,24
A 3,24
A 4,24
A 5,24
A 6,24
A 7,24
.if NFV>=32
mov x9,#(NFV/32)
.L1m:
.rept 4
m 0,20
D 20,64
.endr
r 9,1
W .L1m
.else
mov x9,#(NFV/8)
.L0J:
m 0,20
D 20,64
r 9,1
W .L0J
.endif
J9
ret
//@end
//@seg rows_fast
pt_rows:
D 22,63
bic x22,x22,#63
A 23,22
cbnz x25,.LT
lsl x14,x27,#3
c 14,27
C 15,8
.L0F:
ldp x2,x3,[x17],#16
Ji
O 2,10
O 3,10
Yt 2,32
Yt 3,32
X 7,3,2
b.lt .Lc
k 4,2,26
k 5,2,27
k 6,7,12
O 6,2
o 22,5,.LW
stp x6,x15,[x22]
t 4,22,16,14,5,32
D 22,32
b .Lc
.LW:
Jr 6,21,1
t 6,22,-8,4,5,16
D 22,32
.Lc:
I 17,16
E .L0F
b .LU
//@end
//@seg rows_slow
.LT:
.L0B:
ldp x2,x3,[x17],#16
Ji
O 2,10
O 3,10
Yt 2,32
Yt 3,32
.Lm:
X 7,3,2
b.lt .LS
I 7,13
csel x7,x7,x13,ls
add x8,x2,#OFFKEY
cmp x8,#(KKEY-3)
csel x9,x2,xzr,ls
b.ls .L0D
C 14,3
sdiv x15,x2,x14
u 9,15,14,2
K 9,0
Q 15,9,3
csel x9,x15,x9,lt
.L0D:
a 15,7,12,6
O 15,9
a 8,2,26,4
a 9,2,27,5
o 22,5,.L0C
C 14,8
stp x15,x14,[x22]
lsl x14,x27,#3
c 14,27
t 8,22,16,14,9,32
D 22,32
b .L0E
.L0C:
Jr 15,21,1
t 15,22,-8,8,9,16
D 22,32
.L0E:
O 2,7
D 2,1
b .Lm
.LS:
I 17,16
E .L0B
//@end
//@seg rows_post
.LU:
I 22,23
b.eq .LV
tbz x22,#5,.Ln
J1 6,22,-32,21
Jd
D 22,32
A 7,23
ret
.Ln:
J3 6,22,-40,21
A 7,23
ret
.LV:
A 7,24
ret
//@end
//@seg e3_cell
pt_e3_cell:
ldp x2,x3,[x28,#O_K2]
Je
Yn
C 27,1
l 27,32
C 26,1
l 26,38
lsl x4,x0,#CW3
Q 5,0,1
lsl x5,x5,#CW3
R 5,1
mvn x9,xzr
C 17,0xffff
Y9 1,15,4,12
Y9 19,15,3,12
A 6,4
Q 7,15,1024
Q 10,15,56
Q 11,19,512
Q 20,1,256
//@end
.macro Tb a,e,f,g,j,k
subs x8,x6,x2
csel x8,x8,xzr,hi
lsr x8,x8,#13
mul x8,x8,x8
umulh x8,x8,x3
cmp x8,x26
b.hi \g
str x8,[x7],#\a
lsr x12,x8,#EB
strh w12,[x20],#\e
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
\f x11,x11,#4
add x6,x6,x27
cmp x7,x10
b.\k \j
\g:
str x9,[x7]
strh w17,[x20]
.endm
//@seg e3_cell_neg
.L0i:
Tb -8,-2,sub,.Le3_nd,.L0i,hi
//@end
//@seg e3_cell_mid
U 6,27,5
Q 7,15,1032
Q 10,15,1992
Q 11,19,516
Q 20,1,258
//@end
//@seg e3_cell_pos
.L0h:
Tb 8,2,add,.Le3_pd,.L0h,lo
//@end
//@seg e3_cell_end
U 8,27,5
I 4,8
cset x0,hi
ret
//@end
//@seg e3_build_cell
pt_e3_build:
Jo 48,30
ldr x0,[x28,#O_CELL0]
JB 0,8
.L1D:
bl pt_e3_cell
Je
Yn
Y9 16,15,4,12
Q 1,16,256
add x1,x1,x0,lsl #1
Y 4,1,2
A 5,1
j 6,8
ldr x7,[x28,#O_E3]
lsl x8,x6,#E3CELLSH
Jr 7,8,3
ldr x22,[x28,#O_ARENA]
ldr x24,[x28,#O_EMPTY3]
C 9,0
C 17,0
C 19,0
mov w20,#0x80000000
C 26,1
l 26,38
//@end
//@seg e3_build_bin
.L1E:
I 9,17
b.hs .Lz
.LA:
cbz x19,.L5
p 10,22
i 22,7,8
D 22,8
and x3,x9,#3
add x12,x21,x3,lsl #10
bic x2,x9,#3
lsl x2,x2,#(NF-2)
orr x25,x2,x2,lsl #32
cbz x23,.L0g
T 13,12,23
//@end
.macro Tc
ldp x2,x11,[x12],#16
sub x2,x25,x2
sub x11,x25,x11
stp x2,x11,[x22],#16
.endm
//@seg e3_build_cand
.L13:
Tc
Tc
I 12,13
E .L13
.L0g:
tbz x19,#2,.L14
Tc
.L14:
tbz x19,#1,.L15
ldr x2,[x12],#8
sub x2,x25,x2
i 2,22,8
.L15:
tbz x19,#0,.L0f
ldr w2,[x12],#4
sub w2,w25,w2
str w2,[x22],#4
str w20,[x22],#4
b .Le3_nx
.L0f:
i 20,22,8
//@end
//@seg e3_build_next
.Le3_nx:
D 9,1
cmp x9,#E3BMAX
b.ls .L1E
Jc
j 0,8
D 0,1
JB 0,8
ldr x1,[x28,#O_CELL1]
I 0,1
E .L1D
Jp 30,48
ret
//@end
//@seg e3_build_empty
.L5:
i 24,7,8
b .Le3_nx
//@end
.macro Td a,c,e,f
\a:
ldrh w11,[x5]
cmp x11,x9
b.hi \c
add x5,x5,#2
b \a
\c:
ldrh w\f,[x4]
cmp x\f,x9
b.hi \e
sub x4,x4,#2
b \c
\e:
.endm
//@seg e3_build_grow
.Lz:
cmp x9,#E3BMAX
b.eq .Ly
Td .Le3_up,.Le3_dn,.Le3_gd,12
I 11,12
csel x17,x11,x12,lo
mov x13,#E3BMAX
I 17,13
csel x17,x17,x13,lo
Q 12,4,2
Y 13,5,2
I 12,13
b.hi .L17
c 12,16
d 12,1
c 13,16
d 13,1
U 19,13,12
D 19,1
Y 10,12,128
Y9 21,15,3,12
Jr 21,12,2
bic x23,x19,#7
l 23,2
b .LA
.L17:
C 19,0
b .L5
//@end
//@seg e3_build_last
.Ly:
Td .Le3_lup,.Le3_ldn,.Le3_lem,11
Q 12,4,2
Y 13,5,2
I 12,13
b.hi .L5
A 14,22
c 12,16
d 12,1
c 13,16
d 13,1
Y 2,12,128
i 2,22,8
add x12,x15,x12,lsl #3
add x13,x15,x13,lsl #3
mov x25,#PBMAX
.L16:
ldr x2,[x12],#8
sub x2,x26,x2
lsr x2,x2,#PB
I 2,25
csel x2,x2,x25,ls
lsl x2,x2,#NF
str w2,[x22],#4
I 12,13
b.ls .L16
str w20,[x22],#4
D 22,7
z 22,-8
i 14,7,8
b .Le3_nx
//@end
//@seg ladd
pt_ladd:
C 2,0x9249
O 0,1
T 3,0,2
d 3,2
and x3,x3,x2
add x3,x3,x3,lsl #1
c 0,3
ret
//@end
//@seg wheel_static
pt_wheel_static:
ldp x10,x11,[x0,#G_LANE]
ldr x12,[x0,#G_BAD]
mov x3,#3
C 9,0
.L1h:
A 4,9
C 8,0
C 7,0
.L1i:
udiv x5,x4,x3
u 6,5,3,4
lsl x6,x6,x7
orr x8,x8,x6
A 4,5
D 7,3
K 7,18
E .L1i
str w8,[x10,x9,lsl #2]
strh w9,[x11,x8,lsl #1]
lsr x5,x8,#9
orr x5,x8,x5
and x6,x5,#7
ubfx x7,x5,#3,#3
ubfx x4,x5,#6,#3
K 6,0
ccmp x7,#0,#4,ne
ccmp x4,#0,#4,ne
cset x5,eq
strb w5,[x12,x9]
D 9,1
K 9,729
E .L1h
ret
//@end
//@seg bms_build
pt_bms_build:
J4
ldr x12,[x4,#G_BAD]
ldr x5,[x28,#O_AE0]
Ju 6,10,5,2
A 0,6
A 1,6
w
A 7,0
Jt
C 9,0
.L1N:
Ju 14,10,9,2
ldrb w15,[x12,x9]
A 0,14
A 1,6
w
Ja
ldrb w0,[x12,x0]
Ya 15,0,1
A 0,14
A 1,7
w
Ja
ldrb w0,[x12,x0]
Ya 15,0,2
strb w15,[x13,x9]
D 9,1
K 9,729
E .L1N
J9
ret
//@end
//@seg rec_build
pt_rec_build:
J4
ldr x5,[x28,#O_AE1]
Ju 6,10,5,2
A 0,6
A 1,6
w
A 7,0
ldr x5,[x28,#O_AE2]
Ju 8,10,5,2
Jt
ldr x14,[x28,#O_REC]
ldr x2,[x28,#O_FLAV]
add x3,x4,#G_TB8
ldr x15,[x3,x2,lsl #3]
movz x19,#(REGBYTES & 0xffff)
movk x19,#(REGBYTES >> 16),lsl #16
C 9,0
A 20,14
.L1K:
Ju 21,10,9,2
A 0,21
A 1,8
w
Ja
JD
p 2,20
ldrb w22,[x13,x9]
A 0,21
A 1,6
w
Ja
ldrb w23,[x13,x0]
A 0,21
A 1,7
w
Ja
ldrb w24,[x13,x0]
lsl x2,x22,#6
Jr 2,23,3
O 2,24
a 3,2,19,15
h 3,20,8
D 3,8
h 3,20,16
D 3,8
h 3,20,24
lsl x2,x23,#6
Jr 2,24,3
O 2,22
a 3,2,19,15
h 3,20,32
D 3,8
h 3,20,40
D 3,8
h 3,20,48
lsl x2,x24,#6
Jr 2,22,3
O 2,23
a 3,2,19,15
h 3,20,56
D 3,8
h 3,20,64
D 3,8
h 3,20,72
D 20,80
D 9,1
K 9,729
E .L1K
J9
ret
//@end
//@seg p2_build
pt_p2_build:
J4
ldr x5,[x28,#O_AE2]
Ju 8,10,5,2
A 0,8
A 1,8
w
A 9,0
ldr x14,[x28,#O_REC]
ldr x15,[x28,#O_P2]
C 7,0
C 6,0
.L1o:
C 5,0
.L1n:
Ju 21,10,5,2
A 0,21
A 1,7
w
Ja
JD
i 2,15,8
D 5,1
K 5,729
E .L1n
D 6,1
K 6,1
csel x7,x8,x9,eq
K 6,3
E .L1o
J9
ret
//@end
//@seg m3x_build
pt_m3x_build:
ldr x0,[x0,#G_M3X]
sub x1,x0,#((2*M3XR)>>12),lsl #12
add x2,x0,#((2*M3XR)>>12),lsl #12
mov x5,#(M3XR0*729)
.L1r:
strh w5,[x1],#2
D 5,729
K 5,2187
Yl 5,zr
I 1,2
E .L1r
ret
//@end
//@seg mb_blocks
pt_mb_build:
ldr x4,[x0,#G_MB]
ldr x1,[x0,#G_SCR]
movz x5,#((2*(4096*MBT0+2048)) & 0xffff)
movk x5,#((2*(4096*MBT0+2048)) >> 16),lsl #16
U 0,4,5
A 2,1
C 3,0
.LY:
mov x6,#(8+24*MBR0)
lsl x7,x3,#3
O 6,7
Q 9,7,80
C 5,0
.L1p:
strh w6,[x2],#2
D 6,24
Y 8,6,72
I 6,9
Y4 6,8
D 5,1
K 5,4096
E .L1p
D 3,1
cmp x3,#3
E .LY
//@end
//@seg mb_copy
mov x10,#(2*MBT0)
mov x3,#MBTM0
Q 11,1,8192
Q 12,11,8192
.Lmb_t:
K 3,0
csel x13,x1,x11,eq
K 3,2
Yl 13,12
Q 14,0,8192
.L1q:
.rept 8
ldp x15,x16,[x13],#16
stp x15,x16,[x0],#16
.endr
I 0,14
E .L1q
D 3,1
cmp x3,#3
Yl 3,zr
r 10,1
W .Lmb_t
ret
//@end
//@seg tb_chb3
pt_tb_chb3:
adr x12,famof_tab
C 17,255
C 5,0
.L1I:
ldrb w7,[x12,x5]
eor x8,x5,#7
C 6,0
.L1J:
ldrsw x9,[x3,x6,lsl #2]
add x9,x2,x9
C 10,7
madd x10,x6,x10,x7
mov x11,#(NMAXPOS*4)
madd x10,x10,x11,x1
C 13,0
C 14,0
C 15,0
.L1G:
lsr x16,x8,x14
z 16,1
O 13,16
D 14,1
K 14,3
Yl 14,zr
K 13,0
ccmp x7,x17,#4,ne
b.eq .LR
Y 16,13,1
ldrsw x16,[x10,x16,lsl #2]
add x16,x2,x16
i 16,0,8
b .L1H
.LR:
i 9,0,8
.L1H:
D 15,1
cmp x15,#NMAXPOS
E .L1G
i 9,0,8
D 6,1
K 6,3
E .L1J
D 5,1
K 5,8
E .L1I
ret
//@end
//@seg tb_fb
pt_tb_fb:
C 5,0
mov x20,#(3*SLOTN*8)
.L1x:
lsr x6,x5,#1
Ya 6,5,2
z 6,7
lsr x7,x5,#2
Ya 7,5,1
and x7,x7,#7
a 8,5,20,1
a 9,6,20,1
a 10,7,20,1
mov x11,#(3*SLOTN)
.L1w:
ldr x12,[x8],#8
ldr x13,[x9],#8
ldr x14,[x10],#8
mov x15,#(KKEY/6)
.L1v:
stp x12,x13,[x0],#16
stp x14,x12,[x0],#16
stp x13,x14,[x0],#16
r 15,1
W .L1v
r 11,1
W .L1w
D 5,1
K 5,8
E .L1x
ret
//@end
//@seg tb_regions
pt_tb_regions:
movz x20,#((SPANK*8) & 0xffff)
movk x20,#((SPANK*8) >> 16),lsl #16
C 5,0
.Lrg_r:
lsr x6,x5,#6
ubfx x7,x5,#3,#3
and x8,x5,#7
C 9,0
.L1l:
K 9,0
csel x10,x6,x7,eq
K 9,2
Yl 10,8
a 11,10,20,1
T 12,0,20
.L1k:
.rept 4
ldp x13,x14,[x11],#16
stp x13,x14,[x0],#16
.endr
I 0,12
E .L1k
D 9,1
K 9,3
E .L1l
D 5,1
K 5,512
E .Lrg_r
ret
//@end
//@seg tb_driver
pt_tb_build:
Jo 48,30
stp x0,x1,[sp,#8]
ldr x2,[x0,#G_SCR]
JB 2,24
adr x3,ct_base
mov x4,#(21*NMAXPOS*4)
madd x1,x1,x4,x3
movz x4,#(42*NMAXPOS*4)
add x4,x3,x4
A 0,2
A 2,3
A 3,4
bl pt_tb_chb3
j 2,24
Y9 0,2,16,12
A 1,2
bl pt_tb_fb
ldp x3,x4,[sp,#8]
add x3,x3,#G_TB8
ldr x0,[x3,x4,lsl #3]
j 2,24
Y9 1,2,16,12
bl pt_tb_regions
Jp 30,48
ret
//@end
//@seg global_init
pt_global_init:
Jo 32,30
JB 0,8
bl pt_wheel_static
j 0,8
bl pt_m3x_build
j 0,8
bl pt_mb_build
j 0,8
C 1,0
bl pt_tb_build
j 0,8
mov x1,#1
bl pt_tb_build
Jp 30,32
ret
//@end
//@seg orbit_check
pt_orbit_check:
ldr x1,[x28,#O_K1]
mov x2,#CHK_K1
I 1,2
C 0,1
b.hi .Lck_ret
C 2,1
l 2,39
ldr x1,[x28,#O_EK1]
I 1,2
C 0,3
E .Lck_ret
ldr x1,[x28,#O_EK2]
I 1,2
C 0,5
E .Lck_ret
ldr x1,[x28,#O_GW0]
C 0,4
o 1,63,.Lck_ret
mov x0,#0
.Lck_ret:
ret
//@end
//@seg empty_init
pt_empty_init:
ldr x8,[x28,#O_EMPTY]
ldr x3,[x28,#O_DB0]
lsl x4,x3,#3
c 4,3
mov x0,#(KKEY*(NULLSLOT+LASTADD))
C 1,8
C 2,0
C 3,0
C 5,0
C 6,0
C 7,0
m 0,8
ldr x2,[x28,#O_EMPTY3]
p zr,2
mov w3,#0x80000000
str w3,[x2,#8]
ldr x2,[x28,#O_SENT]
str w3,[x2]
ldr x2,[x28,#O_SCR]
mov x3,#(S_BPL/16)
.L1C:
stp xzr,xzr,[x2],#16
r 3,1
W .L1C
ret
//@end
//@seg build_dir
pt_build_dir:
Jo 32,30
ldr x2,[x28,#O_BIN0]
JB 2,8
.L1c:
C 3,0
JB 3,16
.L1F:
j 0,8
j 1,16
bl pt_pair
j 3,16
D 3,1
JB 3,16
cmp x3,#NFV
E .L1F
j 2,8
D 2,1
JB 2,8
ldr x4,[x28,#O_BIN1]
I 2,4
E .L1c
Jp 30,32
ret
//@end
//@seg orbit_build
pt_orbit_build:
Jo 32,30
bl pt_orbit_check
cbnz x0,.Lr
bl pt_empty_init
bl pt_bms_build
bl pt_rec_build
bl pt_p2_build
bl pt_e3_build
bl pt_build_dir
mov x0,#0
.Lr:
Jp 30,32
ret
//@end
//@seg frame_init
pt_frame_init:
ldp x2,x3,[x28,#O_DA0]
add x12,x2,x2,lsl #1
add x11,x3,x3
T 13,11,3
add x15,x11,x11
T 17,15,3
add x16,x13,x13
T 4,16,3
T 14,16,13
ldr x5,[x28,#O_GLB]
ldp x2,x10,[x5,#G_M3X]
str x2,[sp,#FR_M3X]
add x5,sp,#FR_MB
m 10,5
ldp x0,x2,[x28,#O_MU21]
ldr x1,[x28,#O_DIR]
ldp x3,x5,[x28,#O_DA1]
A 4,10
ldp x6,x7,[x28,#O_DA2]
add x9,sp,#FR_MU
m 0,9
ldr x2,[x28,#O_E3]
str x2,[sp,#FR_E3]
ldr x2,[x28,#O_P2]
str x2,[sp,#FR_P2]
ldr x2,[x28,#O_PTR0]
str x2,[sp,#FR_PTR0]
ldr x2,[x28,#O_PTRS]
str x2,[sp,#FR_PTRS]
ldr x3,[x28,#O_LUT]
stp x3,x2,[sp,#FR_L3PIN]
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
.Lg:
ldp x24,x25,[x28,#O_A0]
ldr x4,[x28,#O_REC]
x 9,4,8
ldr x8,[x28,#O_SENT]
bl pt_pin
stp x16,x17,[sp,#FR_L3PIN]
add sp,sp,#FR_MU
sub x0,sp,#(FR_MU-FR_MB)
n 10,0
b .Lp_row
//@end
//@seg entry_m1
pt_entry_m1:
A 28,0
mov x0,#PBMAX
C 1,0
bl pt_pair
Je
Yq
T 17,15,3
ldr x16,[x28,#O_TPOS]
ldr x25,[x28,#O_TSLOW]
C 10,0
J2
JC
I 17,16
A 7,24
b.eq .LB
bl pt_rows
.LB:
Jc
A 19,7
b .Lg
//@end
//@seg entry_m0
pt_entry_m0:
A 28,0
mov x0,#PBMAX
C 1,0
bl pt_pair
Je
Yq
T 16,15,3
Y 17,16,40
ldr x2,[x28,#O_TNEG]
ldr x25,[x28,#O_TSLOW]
C 10,0
J2
JC
C 4,1
l 4,32
I 2,16
A 7,24
b.eq .LC
p 4,17
bl pt_rows
.LC:
Jc
A 19,7
b .Lg
//@end
//@seg entry_m2
pt_entry_m2:
A 28,0
ldr x13,[x28,#O_E3]
mov x10,#E3BMAX
S 8,13,10,3
ldr x5,[x8],#8
C 3,1
Z 3,5
C 6,1
csel x5,x5,x6,le
b.le .Lt
.Ls:
ldr w6,[x8]
tbnz w6,#31,.Lt
D 8,4
r 3,1
W .Ls
.Lt:
ldp x20,x23,[x28,#O_A0]
C 7,0
C 4,0
bl pt_pin
strh wzr,[sp,#FR_U3]
b pt_handoff3c
//@end
ct_base:
CHAFL 8,0
CHAFL 8,1
CHAFL 8,2
CHAFL 9,0
CHAFL 9,1
CHAFL 9,2
cha_null:
.long .Lq - ct_base
.long .Lp - ct_base
.long .Lo - ct_base
famof_tab:
.byte 0,4,2,6,1,5,3,255
.balign 4
T7 8,0
T7 8,1
T7 8,2
T7 9,0
T7 9,1
T7 9,2
.noaltmacro
//@ntt55_start
.text
.balign 4
