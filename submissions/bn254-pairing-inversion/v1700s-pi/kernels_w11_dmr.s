.arch armv8.7-a+ls64
.text
.macro A3 d,a,b
add x\d,x\a,x\b
.endm
.macro AI d,a,i
add x\d,x\a,#\i
.endm
.macro LP d,e,b,o
ldp x\d,x\e,[x\b,#\o]
.endm
.macro LR d,b,o
ldr x\d,[x\b,#\o]
.endm
.macro M4 d,a,b,c
madd x\d,x\a,x\b,x\c
.endm
.macro CI a,i
cmp x\a,#\i
.endm
.macro MR d,a
mov x\d,x\a
.endm
.macro K9 d,a,b
sub x\d,x\a,x\b
.endm
.macro SB d,a,b
subs x\d,x\a,x\b
.endm
.macro MI d,i
mov x\d,#\i
.endm
.macro AX d,a,i
asr x\d,x\a,#\i
.endm
.macro LX d,a,i
lsl x\d,x\a,#\i
.endm
.macro UX d,a,c,e
msub x\d,x\a,x\c,x\e
.endm
.macro CZ a,l
cbz x\a,\l
.endm
.macro SV5
stp x19,x20,[sp,#16];stp x21,x22,[sp,#32];stp x23,x24,[sp,#48];stp x25,x26,[sp,#64];stp x27,x28,[sp,#80]
.endm
.macro RS5
ldp x27,x28,[sp,#80];ldp x25,x26,[sp,#64];ldp x23,x24,[sp,#48];ldp x21,x22,[sp,#32];ldp x19,x20,[sp,#16]
.endm
.macro GF s
.align 4
.globl \s
.type \s,%function
\s:
.endm
.macro GS s
.size \s,.-\s
.endm
.macro R8
ld64b x0,[x11]
.irp r,x0,x1,x2,x3,x4,x5,x6,x7
str x16,[\r],#8;add x16,x16,#1
.endr
st64b x0,[x11];add x11,x11,#64
.endm
.macro R2
ldp x0,x1,[x11];str x16,[x0],#8;add x16,x16,#1;str x16,[x1],#8;add x16,x16,#1;stp x0,x1,[x11],#16
.endm
.macro R1
ldr x14,[x11];str x16,[x14],#8;str x14,[x11],#8;add x16,x16,#1
.endm
GF b15_c3_build_b0row_ls64
CZ 4,.Lb8;MR 8,0;MR 9,1;MR 15,2;MR 16,3;MR 17,4;.Lb0:;K9 10,15,9;cmp x17,x10;csel x10,x17,x10,lo;K9 17,17,10;add x11,x8,x9,lsl #3;and x12,x9,#7;CZ 12,.Lb2;MI 13,8;K9 12,13,12;cmp x10,x12;csel x12,x10,x12,lo;K9 10,10,12;tbz x12,#2,.Lb1a;R2;R2;.Lb1a:tbz x12,#1,.Lb1b;R2;.Lb1b:tbz x12,#0,.Lb2;R1;.Lb2:CI 10,64;b.lo .Lb2b
lsr x12,x10,#6;and x10,x10,#63;add x13,x11,x12,lsl #9
.p2align 4
.Lb3:R8;R8;R8;R8;R8;R8;R8;R8;cmp x11,x13;b.lo .Lb3;.Lb2b:cmp x10,#16;b.lo .Lb4;lsr x12,x10,#4;and x10,x10,#15;add x13,x11,x12,lsl #7;.Lb3b:R8;R8;cmp x11,x13;b.lo .Lb3b;.Lb4:tbz x10,#3,.Lb5a;R8;.Lb5a:tbz x10,#2,.Lb5b;R2;R2;.Lb5b:tbz x10,#1,.Lb5c;R2;.Lb5c:tbz x10,#0,.Lb7;R1;.Lb7:mov x9,#0;cbnz x17,.Lb0;.Lb8:ret
GS b15_c3_build_b0row_ls64
.macro LD64 p
ld64b x0,[\p]
.endm
.macro TL0
add x19,x19,#64;LD64 x19;ldr x0,[x9,x0,lsl #3];br x0
.endm
.macro TL1
br x29
.endm
.macro TLO
ldr x0,[x9,x3,lsl #3];br x0
.endm
.macro E0 a,b
add \a,\a,x24;add \b,\b,x25;ldadd x1,x0,[\a];str \b,[x0]
.endm
.macro E1 a,b
add \a,\a,x22;add \b,\b,x30;ldadd x1,x0,[\a];str \b,[x0]
.endm
.macro E2 a,b
add \a,\a,x22;add \b,\b,x30;add \a,\a,x26;add \b,\b,x27;ldadd x1,x0,[\a];str \b,[x0]
.endm
.macro K1 a,b
add \a,\a,x26;add \b,\b,x27;ldadd x1,x0,[\a];str \b,[x0]
.endm
.macro K2 a,b
add \a,\a,x26,lsl #1;add \b,\b,x27,lsl #1;ldadd x1,x0,[\a];str \b,[x0]
.endm
.macro K3 a,b
add \a,\a,x12;add \b,\b,x13;ldadd x1,x0,[\a];str \b,[x0]
.endm
.macro CKM a,b,k,m
.if \k<=3
E0 \a,\b
.elseif \k<=5
E1 \a,\b
.else
E2 \a,\b
.endif
.if \k==0
.rept (\m-1)
K1 \a,\b
.endr
.elseif \k==3||\k==5||\k==6
.rept (\m-1)
K3 \a,\b
.endr
.else
.set _wi,1
.rept (\m-1)
.if ((_wi&1)&&(\k!=2))||(((_wi&1)==0)&&(\k==2))
K1 \a,\b
.else
K2 \a,\b
.endif
.set _wi,_wi+1
.endr
.endif
.endm
.macro _g a,b
K1 \a,\b;K1 \a,\b
.endm
.macro _h a,b
K1 \a,\b;K2 \a,\b
.endm
.macro _i a,b
K2 \a,\b;K1 \a,\b
.endm
.macro _j a,b
K3 \a,\b;K3 \a,\b
.endm
.macro _G a,b
_g \a,\b;_g \a,\b
.endm
.macro _H a,b
_h \a,\b;_h \a,\b
.endm
.macro _I a,b
_i \a,\b;_i \a,\b
.endm
.macro _J a,b
_j \a,\b;_j \a,\b
.endm
.macro _K a,b
_G \a,\b;_G \a,\b
.endm
.macro P0 a,b
.endm
.macro P1 a,b
E0 \a,\b
.endm
.macro P2 a,b
E1 \a,\b
.endm
.macro P3 a,b
E0 \a,\b;K1 \a,\b
.endm
.macro P4 a,b
E2 \a,\b
.endm
.macro P5 a,b
E0 \a,\b;K2 \a,\b
.endm
.macro P6 a,b
E1 \a,\b;K1 \a,\b
.endm
.macro P7 a,b
E0 \a,\b;_g \a,\b
.endm
.macro P8 a,b
E0 \a,\b;K3 \a,\b
.endm
.macro P9 a,b
E0 \a,\b;_h \a,\b
.endm
.macro P10 a,b
E0 \a,\b;_i \a,\b
.endm
.macro P11 a,b
E0 \a,\b;_g \a,\b;K1 \a,\b
.endm
.macro P12 a,b
E1 \a,\b;K3 \a,\b
.endm
.macro P13 a,b
E0 \a,\b;_h \a,\b;K1 \a,\b
.endm
.macro P14 a,b
E1 \a,\b;_h \a,\b
.endm
.macro P15 a,b
E0 \a,\b;_G \a,\b
.endm
.macro P16 a,b
E2 \a,\b;K3 \a,\b
.endm
.macro P17 a,b
E0 \a,\b;_i \a,\b;K2 \a,\b
.endm
.macro P18 a,b
E1 \a,\b;_h \a,\b;K1 \a,\b
.endm
.macro P19 a,b
E0 \a,\b;_G \a,\b;K1 \a,\b
.endm
.macro P20 a,b
E0 \a,\b;_j \a,\b
.endm
.macro P21 a,b
E0 \a,\b;_H \a,\b
.endm
.macro P22 a,b
E0 \a,\b;_I \a,\b
.endm
.macro P23 a,b
E0 \a,\b;_G \a,\b;_g \a,\b
.endm
.macro P24 a,b
E1 \a,\b;_j \a,\b
.endm
.macro P25 a,b
E0 \a,\b;_H \a,\b;K1 \a,\b
.endm
.macro P26 a,b
E1 \a,\b;_H \a,\b
.endm
.macro P27 a,b
E0 \a,\b;_G \a,\b;_g \a,\b;K1 \a,\b
.endm
.macro P28 a,b
E2 \a,\b;_j \a,\b
.endm
.macro P29 a,b
E0 \a,\b;_I \a,\b;K2 \a,\b
.endm
.macro P30 a,b
E1 \a,\b;_H \a,\b;K1 \a,\b
.endm
.macro P31 a,b
E0 \a,\b;_K \a,\b
.endm
.macro P32 a,b
E0 \a,\b;_j \a,\b;K3 \a,\b
.endm
.macro P33 a,b
E0 \a,\b;_H \a,\b;_h \a,\b
.endm
.macro P34 a,b
E0 \a,\b;_I \a,\b;_i \a,\b
.endm
.macro P35 a,b
E0 \a,\b;_K \a,\b;K1 \a,\b
.endm
.macro P36 a,b
E1 \a,\b;_j \a,\b;K3 \a,\b
.endm
.macro P37 a,b
E0 \a,\b;_H \a,\b;_h \a,\b;K1 \a,\b
.endm
.macro P38 a,b
E1 \a,\b;_H \a,\b;_h \a,\b
.endm
.macro P39 a,b
E0 \a,\b;_K \a,\b;_g \a,\b
.endm
.macro P40 a,b
E2 \a,\b;_j \a,\b;K3 \a,\b
.endm
.macro P41 a,b
E0 \a,\b;_I \a,\b;_i \a,\b;K2 \a,\b
.endm
.macro P42 a,b
E1 \a,\b;_H \a,\b;_h \a,\b;K1 \a,\b
.endm
.macro P43 a,b
E0 \a,\b;_K \a,\b;_g \a,\b;K1 \a,\b
.endm
.macro P44 a,b
E0 \a,\b;_J \a,\b
.endm
.macro P45 a,b
E0 \a,\b;_H \a,\b;_H \a,\b
.endm
.macro P46 a,b
E0 \a,\b;_I \a,\b;_I \a,\b
.endm
.macro P47 a,b
E0 \a,\b;_K \a,\b;_G \a,\b
.endm
.macro P48 a,b
E1 \a,\b;_J \a,\b
.endm
.macro P49 a,b
E0 \a,\b;_H \a,\b;_H \a,\b;K1 \a,\b
.endm
.macro P50 a,b
E1 \a,\b;_H \a,\b;_H \a,\b
.endm
.macro P51 a,b
E0 \a,\b;_K \a,\b;_G \a,\b;K1 \a,\b
.endm
.macro P52 a,b
E2 \a,\b;_J \a,\b
.endm
.macro P53 a,b
E0 \a,\b;_I \a,\b;_I \a,\b;K2 \a,\b
.endm
.macro P54 a,b
E1 \a,\b;_H \a,\b;_H \a,\b;K1 \a,\b
.endm
.macro P55 a,b
E0 \a,\b;_K \a,\b;_G \a,\b;_g \a,\b
.endm
.macro P56 a,b
E0 \a,\b;_J \a,\b;K3 \a,\b
.endm
.macro P57 a,b
E0 \a,\b;_H \a,\b;_H \a,\b;_h \a,\b
.endm
.macro P58 a,b
E0 \a,\b;_I \a,\b;_I \a,\b;_i \a,\b
.endm
.macro P59 a,b
E0 \a,\b;_K \a,\b;_G \a,\b;_g \a,\b;K1 \a,\b
.endm
.macro T3 t,a,b,c
.align 2
.Lt\t\()_\a\()_\b\()_\c:P\a x2,x3;P\b x4,x5;P\c x6,x7;TL\t
.endm
.macro L3 t,a,b,c
.long .Lt\t\()_\a\()_\b\()_\c-.Ltt3
.endm
.macro G4 m,t,a,b,q,r,s,u
\m \t,\a,\b,\q;\m \t,\a,\b,\r;\m \t,\a,\b,\s;\m \t,\a,\b,\u
.endm
.macro GN m,t,a,b,n
G4 \m,\t,\a,\b,0,1,2,3;G4 \m,\t,\a,\b,4,5,6,7
.if \n>8
G4 \m,\t,\a,\b,8,9,10,11
.endif
.if \n>12
G4 \m,\t,\a,\b,12,13,14,15
.endif
.if \n>16
G4 \m,\t,\a,\b,16,17,18,19
.endif
.if \n>20
G4 \m,\t,\a,\b,20,21,22,23
.endif
.if \n>24
G4 \m,\t,\a,\b,24,25,26,27
.endif
.if \n>28
G4 \m,\t,\a,\b,28,29,30,31
.endif
.if \n>32
G4 \m,\t,\a,\b,32,33,34,35
.endif
.if \n>36
G4 \m,\t,\a,\b,36,37,38,39
.endif
.if \n>40
G4 \m,\t,\a,\b,40,41,42,43
.endif
.endm
.macro K4 m,t,a,r0,n0,r1,n1,r2,n2,r3,n3
GN \m,\t,\a,\r0,\n0;GN \m,\t,\a,\r1,\n1;GN \m,\t,\a,\r2,\n2;GN \m,\t,\a,\r3,\n3
.endm
.macro QC m,t,a,lv
.if \lv>=1
K4 \m,\t,\a,1,8,2,8,3,12,4,8;GN \m,\t,\a,5,12;GN \m,\t,\a,6,8
.endif
.if \lv>=2
K4 \m,\t,\a,7,16,8,12,9,16,10,12
.endif
.if \lv>=3
K4 \m,\t,\a,11,20,12,16,13,16,14,20
.endif
.if \lv>=4
K4 \m,\t,\a,15,24,16,20,17,24,18,20
.endif
.if \lv>=5
K4 \m,\t,\a,19,28,20,24,21,28,22,24
.endif
.if \lv>=6
K4 \m,\t,\a,23,32,24,28,25,28,26,32
.endif
.if \lv>=7
K4 \m,\t,\a,27,36,28,32,29,36,30,32
.endif
.if \lv>=8
K4 \m,\t,\a,31,40,32,36,33,40,34,36
.endif
.endm
.macro NB m,t,a,lv,n,bs
GN \m,\t,\a,0,\n;QC \m,\t,\a,\lv
.irp b,\bs
GN \m,\t,\a,\b,\n
.endr
.endm
.macro NR m,t,a,id
.if \id==0
.irp b,0,1,2,3,4,5,6,7
GN \m,\t,\a,\b,8
.endr
.elseif \id==1
NB \m,\t,\a,1,12,"7,8,9,10,11"
.elseif \id==2
NB \m,\t,\a,2,16,"11,12,13,14,15"
.elseif \id==3
NB \m,\t,\a,3,20,"15,16,17,18,19"
.elseif \id==4
NB \m,\t,\a,4,24,"19,20,21,22,23"
.elseif \id==5
NB \m,\t,\a,5,28,"23,24,25,26,27"
.elseif \id==6
NB \m,\t,\a,6,32,"27,28,29,30,31"
.elseif \id==7
NB \m,\t,\a,7,36,"31,32,33,34,35"
.elseif \id==8
NB \m,\t,\a,8,40,"35,36,37,38,39"
.else
GN \m,\t,\a,0,44;QC \m,\t,\a,8;GN \m,\t,\a,35,44;GN \m,\t,\a,36,40;GN \m,\t,\a,37,40
.irp b,38,39,40,41,42,43
GN \m,\t,\a,\b,44
.endr
.endif
.endm
.macro N4 m,t,a0,i0,a1,i1,a2,i2,a3,i3
NR \m,\t,\a0,\i0;NR \m,\t,\a1,\i1;NR \m,\t,\a2,\i2;NR \m,\t,\a3,\i3
.endm
.macro E3 m,t
N4 \m,\t,0,9,1,0,2,0,3,1;N4 \m,\t,4,0,5,1,6,0,7,2;N4 \m,\t,8,1,9,2,10,1,11,3
N4 \m,\t,12,2,13,2,14,3,15,4;N4 \m,\t,16,3,17,4,18,3,19,5;N4 \m,\t,20,4,21,5,22,4,23,6
N4 \m,\t,24,5,25,5,26,6,27,7;N4 \m,\t,28,6,29,7,30,6,31,8;N4 \m,\t,32,7,33,8,34,7,35,9
NR \m,\t,36,8;NR \m,\t,37,8
.irp a,38,39,40,41,42,43
NR \m,\t,\a,9
.endr
.endm
E3 T3,0;E3 T3,1
.macro M2 t,a,b
.align 2
.Lp\t\()_\a\()_\b:P\a x2,x3;P\b x4,x5;TL\t
.endm
.macro L2 t,a,b
.long .Lp\t\()_\a\()_\b-.Ltp2
.endm
.macro I60 f,a,c
.irp i,0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59
\f \a,\c,\i
.endr
.endm
.macro E2A m,t,a
I60 \m,\t,\a
.endm
.macro E2T m
I60 E2A,\m,0;I60 E2A,\m,1
.endm
E2T M2
.macro SG1 k,m
.align 2
.Lsg_\k\()_0_\m:CKM x2,x5,\k,\m;TLO
.align 2
.Lsg_\k\()_1_\m:CKM x6,x7,\k,\m;TL0
.align 2
.Lsg_\k\()_2_\m:CKM x2,x5,\k,\m;TL1
.endm
.irp k,0,1,2,3,4,5,6
.irp m,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16
SG1 \k,\m
.endr
.endr
.macro FT1 k,t,m
.align 2
.Lf3_\k\()_\t\()_\m:CKM x6,x7,\k,\m;.Lf2_\k\()_\t\()_\m:CKM x4,x5,\k,\m;CKM x2,x3,\k,\m;TL\t
.endm
.irp k,0,1,2,3,4,5,6
.irp t,0,1
.irp m,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16
FT1 \k,\t,\m
.endr
.endr
.endr
.align 2
.Lsp0:TLO
.align 2
.Lsp1:TL0
.align 2
.Lsp2:br x29
GF w15_get_tri3_ptr
CI 0,1;b.hi .Lpn;CI 1,43;b.hi .Lpn;adr x4,.Ltb_max;ldrb w5,[x4,x1];cmp x2,x5;b.hi .Lpn;ldrb w6,[x4,x2];cmp x5,x6;csel x5,x5,x6,lo;cmp x3,x5;b.hi .Lpn;adr x4,.Lts_id;ldrb w5,[x4,x1];MI 6,44;M4 5,5,6,2;adr x4,.Lts_off;ldrh w5,[x4,x5,lsl #1];adr x4,.Ltr_base;ldrh w6,[x4,x1,lsl #1];A3 5,5,6;MI 6,26624;M4 0,0,6,5;A3 0,0,3
adr x4,.Ltt3;ldrsw x1,[x4,x0,lsl #2];A3 0,4,1;ret;.Lpn:MI 0,0;ret
GS w15_get_tri3_ptr
GF w15_get_pair2_ptr
CI 0,1;b.hi .Lpn;CI 1,59;b.hi .Lpn;CI 2,59;b.hi .Lpn;adr x4,.Ltp2;MI 5,3600;MI 6,60;mul x0,x0,x5;M4 0,1,6,0;A3 0,0,2;ldrsw x0,[x4,x0,lsl #2];A3 0,4,0;ret
GS w15_get_pair2_ptr
GF w15_get_ft_ptr
CI 0,6;b.hi .Lpn;CI 1,1;b.hi .Lpn;CI 2,1;b.hi .Lpn;sub x3,x3,#2;CI 3,14;b.hi .Lpn;adr x4,.Ltf2;adr x5,.Ltf3;CI 1,0;csel x4,x4,x5,eq;MI 5,30;MI 6,15;mul x0,x0,x5;M4 0,2,6,0;A3 0,0,3;ldrsw x0,[x4,x0,lsl #2];A3 0,4,0;ret
GS w15_get_ft_ptr
GF w15_get_sng_ptr
CI 0,6;b.hi .Lpn;CI 1,2;b.hi .Lpn;sub x2,x2,#1;CI 2,15;b.hi .Lpn;adr x4,.Ltsg;MI 5,48;mul x0,x0,x5;add x0,x0,x1,lsl #4;A3 0,0,2;ldrsw x0,[x4,x0,lsl #2];A3 0,4,0;ret
GS w15_get_sng_ptr
GF w15_get_special_ptr
CI 0,2;b.hi .Lpn;adr x4,.Ltsp;ldrsw x0,[x4,x0,lsl #2];A3 0,4,0;ret
GS w15_get_special_ptr
.align 2
.Ltt3:E3 L3,0;E3 L3,1
.align 2
.Ltb_max:
.byte 43,7,7,11,7,11,7,15,11,15,11,19,15,15,19,23
.byte 19,23,19,27,23,27,23,31,27,27,31,35,31,35,31,39
.byte 35,39,35,43,39,39,43,43,43,43,43,43
.align 2
.Lts_id:
.byte 9,0,0,1,0,1,0,2,1,2,1,3,2,2,3,4
.byte 3,4,3,5,4,5,4,6,5,5,6,7,6,7,6,8
.byte 7,8,7,9,8,8,9,9,9,9,9,9
.align 2
.Ltr_base:
.short 0,1216,1280,1344,1472,1536,1664,1728,1936,2064,2272,2400,2704,2912,3120,3424
.short 3840,4144,4560,4864,5408,5824,6368,6784,7472,8016,8560,9248,10096,10784,11632,12320
.short 13344,14192,15216,16064,17280,18304,19328,20544,21760,22976,24192,25408
.align 2
.Lts_off:
.irp r,0,1,2,3,4,5,6,7,8,9
.set _o,0
.set _l,4*\r+8
.set _b,0
.irp v,44,8,8,12,8,12,8,16,12,16,12,20,16,16,20,24,20,24,20,28,24,28,24,32,28,28,32,36,32,36,32,40,36,40,36,44,40,40,44,44,44,44,44,44
.if _b<_l
.short _o
.if \v<_l
.set _o,_o+\v
.else
.set _o,_o+_l
.endif
.else
.short 0
.endif
.set _b,_b+1
.endr
.endr
.align 2
.Ltp2:E2T L2
.align 2
.macro LS0 k,t,m
.long .Lsg_\k\()_\t\()_\m-.Ltsg
.endm
.Ltsg:
.irp k,0,1,2,3,4,5,6
.irp t,0,1,2
.irp m,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16
LS0 \k,\t,\m
.endr
.endr
.endr
.macro LF0 p,b,k,t,m
.long \p\()_\k\()_\t\()_\m-\b
.endm
.macro LFA p,b
.irp k,0,1,2,3,4,5,6
.irp t,0,1
.irp m,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16
LF0 \p,\b,\k,\t,\m
.endr
.endr
.endr
.endm
.align 2
.Ltf2:LFA .Lf2,.Ltf2
.align 2
.Ltf3:LFA .Lf3,.Ltf3
.align 2
.Ltsp:.long .Lsp0-.Ltsp;.long .Lsp1-.Ltsp;.long .Lsp2-.Ltsp
.macro RP3
ldp x23,x24,[sp,#48];ldp x21,x22,[sp,#32];ldp x19,x20,[sp,#16];ldp x29,x30,[sp],#64;ret
.endm
GF w15_polx_init_x17_ring
ldr x9,[sp,#0];CZ 0,.Lrib;CZ 1,.Lrib;CZ 2,.Lrib;CZ 3,.Lrib;CZ 4,.Lrib;CZ 5,.Lrib;CZ 6,.Lrib;CZ 7,.Lrib;CZ 9,.Lrib;stp x29,x30,[sp,#-64]!;stp x19,x20,[sp,#16];stp x21,x22,[sp,#32];stp x23,x24,[sp,#48];sub sp,sp,#2208;MI 19,0;add x24,sp,#736;.Lrip1:;ldrb w10,[x3,x19];ldrh w11,[x4,x19,lsl #1];ldrb w12,[x3,x11];ldrh w11,[x4,x11,lsl #1];ldrb w13,[x3,x11]
orr w10,w10,w12,lsl #1;orr w10,w10,w13,lsl #2;strb w10,[sp,x19];AI 19,19,1;CI 19,729;b.lt .Lrip1;MI 19,0;.Lrip2:;ldrb w10,[sp,x19];ldrh w11,[x5,x19,lsl #1];ldrb w12,[sp,x11];ldrh w11,[x5,x11,lsl #1];ldrb w13,[sp,x11];orr w10,w10,w12,lsl #3;orr w10,w10,w13,lsl #6;strh w10,[x24,x19,lsl #1];AI 19,19,1;CI 19,729;b.lt .Lrip2;MI 19,0;.Lrip3:
ldrh w10,[x24,x19,lsl #1];ldrh w11,[x6,x19,lsl #1];ldrh w12,[x24,x11,lsl #1];ldrh w11,[x6,x11,lsl #1];ldrh w13,[x24,x11,lsl #1];orr w10,w10,w12,lsl #9;orr w10,w10,w13,lsl #18;ldr w20,[x0,x10,lsl #2];cmn w20,#1;b.eq .Lris;M4 21,20,2,1;ldrh w22,[x7,x19,lsl #1];add x22,x9,x22,lsl #4;add x23,x9,x19,lsl #4;stp x21,x22,[x23];AI 19,19,1;CI 19,729;b.lt .Lrip3;MI 0,0;add sp,sp,#2208
RP3;.Lris:;mov x0,#-1;add sp,sp,#2208;RP3;.Lrib:mov x0,#-1;ret
GS w15_polx_init_x17_ring
.macro DLI
LP 15,8,1,32;LP 10,11,1,48;LP 24,25,1,64;LR 17,1,80;LP 4,5,20,184;LR 6,20,200;AX 0,8,32;UX 10,4,0,10;AX 1,10,32;UX 11,5,0,11;UX 11,6,1,11;AX 2,11,32;LP 4,5,20,224;LP 6,7,20,208;M4 24,0,4,24;M4 25,0,5,25;M4 24,1,6,24;M4 25,1,7,25;M4 24,2,26,24;M4 25,2,27,25
.endm
.macro ML_END c2,c1,c0,cr
lsr x3,x16,#(\cr-1);extr w3,w3,w11,#\c0;extr w3,w3,w10,#\c1;extr w3,w3,w8,#\c2;ldr x19,[x23,x3,lsl #3];ldp x9,x17,[x17];add x22,x24,x26;add x30,x25,x27
LD64 x19;ldr x0,[x9,x0,lsl #3];br x0
.endm
.macro CF_LEAF off,c2,c1,c0,cr
ldp x2,x3,[x20,#\off];add x24,x24,x2;add x25,x25,x3
ML_END \c2,\c1,\c0,\cr
.endm
.macro DL3 t,b,c2,c1,c0,cr,nb
GF w15_pt_flat3l_l3loop_cf_\t
MI 2,1;b .L\t\()e
GS w15_pt_flat3l_l3loop_cf_\t
GF \b
.L\t\()e:;cbz x2,.L\t\()m;stp x29,x30,[sp,#-112]!;SV5;stp x1,x2,[sp,#96];mov x20,x0;ldr x23,[x20,#160];ldp x26,x27,[x20,#168];ldr w28,[x20,#0];adr x29,.L\t\()mn;add x12,x26,x26,lsl #1;add x13,x27,x27,lsl #1;b .L\t\()o;.L\t\()uc:;ldr w28,[x20,#0];adr x29,.L\t\()mn;.L\t\()u:
ldp x1,x2,[sp,#96];subs x2,x2,#1;b.eq .L\t\()t;AI 1,1,88;stp x1,x2,[sp,#96];.L\t\()o:;LP 21,3,1,0;LP 16,14,1,16;SB 16,3,16;b.lt .L\t\()r;DLI;cmp x16,x3;ccmp x14,#0,#8,le;b.lt .L\t\()g;tbnz x16,#37,.L\t\()g;.L\t\()ml:
ML_END \c2,\c1,\c0,\cr
.L\t\()mn:;subs x21,x21,#1;b.eq .L\t\()u;subs x16,x16,x14;b.lt .L\t\()u;add x14,x14,x15;adds w8,w8,w28;b.cs .L\t\()c1;ldr w1,[x20,#8];adds w10,w10,w1;b.cs .L\t\()c01;ldr w1,[x20,#16];adds w11,w11,w1;b.cs .L\t\()c001
CF_LEAF 32,\c2,\c1,\c0,\cr
.L\t\()c001:
CF_LEAF 48,\c2,\c1,\c0,\cr
.L\t\()c01:;ldr w1,[x20,#20];adds w11,w11,w1;b.cs .L\t\()c011
CF_LEAF 64,\c2,\c1,\c0,\cr
.L\t\()c011:
CF_LEAF 80,\c2,\c1,\c0,\cr
.L\t\()c1:;ldr w1,[x20,#12];adds w10,w10,w1;b.cs .L\t\()c11;ldr w1,[x20,#24];adds w11,w11,w1;b.cs .L\t\()c101
CF_LEAF 96,\c2,\c1,\c0,\cr
.L\t\()c101:
CF_LEAF 112,\c2,\c1,\c0,\cr
.L\t\()c11:;ldr w1,[x20,#28];adds w11,w11,w1;b.cs .L\t\()c111
CF_LEAF 128,\c2,\c1,\c0,\cr
.L\t\()c111:
CF_LEAF 144,\c2,\c1,\c0,\cr
.L\t\()g:;mov x28,x3;adr x29,.L\t\()n;b .L\t\()l;.L\t\()r:;cmp x14,#0;b.ge .L\t\()u;cmp x21,#1;b.eq .L\t\()u;mov x28,x3;DLI;adr x29,.L\t\()n;.L\t\()ns:;ldr x17,[x17,#8];.L\t\()n:;subs x21,x21,#1;b.eq .L\t\()uc;ldp w0,w1,[x20,#0];adds w8,w8,w0;adc w0,w1,wzr;ldr w1,[x20,x0,lsl #2];adds w10,w10,w1;adc w0,w0,w0;ldr w1,[x20,x0,lsl #2];adds w11,w11,w1;adc w0,w0,w0;add x1,x20,x0,lsl #4
ldp x2,x3,[x1,#-96];A3 24,24,2;A3 25,25,3;SB 16,16,14;A3 14,14,15;b.lt .L\t\()nx;.L\t\()l:;cmp x16,x28;csel x3,x28,x16,gt;tbnz x3,#37,.L\t\()lh;lsr x3,x3,#(\cr-1);extr w3,w3,w11,#\c0;extr w3,w3,w10,#\c1;extr w3,w3,w8,#\c2;.L\t\()lg:;ldr x19,[x23,x3,lsl #3];ldp x9,x17,[x17];A3 22,24,26;A3 30,25,27
LD64 x19;ldr x0,[x9,x0,lsl #3];br x0
.L\t\()lh:;bic x3,x3,#(1<<37);lsr x3,x3,#(\cr+2);extr w3,w3,w11,#\c0;extr w3,w3,w10,#\c1;extr w3,w3,w8,#\c2;orr x3,x3,#(1<<\nb);b .L\t\()lg;.L\t\()nx:;cmp x14,#0;b.lt .L\t\()ns;b .L\t\()uc;.L\t\()t:;RS5;ldp x29,x30,[sp],#112;.L\t\()m:ret
GS \b
.endm
DL3 256m,w15_pt_flat3l_l3loop_cf_batch_256m,26,26,26,28,28
DL3 128m,w15_pt_flat3l_l3loop_cf_batch_128m,26,26,27,28,27
DL3 64m,w15_pt_flat3l_l3loop_cf_batch_64m,27,27,26,28,26
DL3 32m,w15_pt_flat3l_l3loop_cf_batch_32m,26,27,27,29,25
DL3 16m,w15_pt_flat3l_l3loop_cf_batch_16m,26,27,28,29,24
DL3 8m,w15_pt_flat3l_l3loop_cf_batch_8m,27,27,28,29,23
DL3 4m,w15_pt_flat3l_l3loop_cf_batch_4m,27,27,28,30,22
DL3 2m,w15_pt_flat3l_l3loop_cf_batch_2m,27,28,28,30,21
DL3 1m,w15_pt_flat3l_l3loop_cf_batch_1m,28,28,28,30,20
DL3 512k,w15_pt_flat3l_l3loop_cf_batch_512k,28,28,28,31,19
DL3 256k,w15_pt_flat3l_l3loop_cf_batch_256k,28,28,29,31,18
DL3 128k,w15_pt_flat3l_l3loop_cf_batch_128k,28,29,29,31,17
DL3 64k,w15_pt_flat3l_l3loop_cf_batch_64k,29,28,29,32,16
DL3 32k,w15_pt_flat3l_l3loop_cf_batch_32k,29,29,29,32,15
DL3 16k,w15_pt_flat3l_l3loop_cf_batch_16k,29,29,29,33,14
DL3 8k,w15_pt_flat3l_l3loop_cf_batch_8k,29,29,30,33,13
GF w15_cf_init_ctx
stp x29,x30,[sp,#-80]!;stp x19,x20,[sp,#16];stp x21,x22,[sp,#32];stp x23,x24,[sp,#48];stp x25,x26,[sp,#64];LR 1,0,240;neg x1,x1;mov w2,#2;stp w1,w2,[x0,#0];AX 19,1,32;LR 20,0,248;neg x20,x20;LR 21,0,256;neg x21,x21;LR 22,0,184;LR 23,0,192;LR 24,0,200;MI 25,0;.Lc2:
A3 2,19,25;UX 3,2,22,20;add x4,x0,x25,lsl #2;str w3,[x4,#8];AX 5,3,32;MI 26,0;.Lc1:;LX 6,25,1;orr x6,x6,x26;A3 7,5,26;UX 8,2,23,21;UX 8,7,24,8;add x9,x0,x6,lsl #2;str w8,[x9,#16];AX 9,8,32;LP 10,11,0,264;LP 12,13,0,224;M4 10,2,12,10;M4 11,2,13,11;LP 12,13,0,208;M4 10,7,12,10;M4 11,7,13,11;LP 12,13,0,168
M4 14,9,12,10;M4 15,9,13,11;LX 16,6,5;A3 16,0,16;stp x14,x15,[x16,#32];A3 14,14,12;A3 15,15,13;stp x14,x15,[x16,#48];AI 26,26,1;CI 26,2;b.lt .Lc1;AI 25,25,1;CI 25,2;b.lt .Lc2;ldp x25,x26,[sp,#64];ldp x23,x24,[sp,#48];ldp x21,x22,[sp,#32];ldp x19,x20,[sp,#16];ldp x29,x30,[sp],#80;ret
GS w15_cf_init_ctx
GF w15_s2_upper_level_loop
MR 3,2;MR 2,1;MI 1,1;b .Lue
GS w15_s2_upper_level_loop
.macro UE lb,rx
K9 14,10,13;AX 14,14,32;A3 15,11,13;cmp x14,x15,asr #32;b.gt \lb;AX 15,15,32;stp w3,w14,[x2],#48;stp x15,\rx,[x2,#-40];stp x11,x19,[x2,#-24];str x20,[x2,#-8];\lb:;subs x4,x4,#1;b.eq .Lus;AI 3,3,1;K9 10,10,12;K9 11,11,12;A3 19,19,21;A3 20,20,22
.endm
.macro UR r
umulh x13,\r,x9;clz x14,x13;lsl x13,x13,x14;extr x13,x14,x13,#53;ldr x13,[x1,x13,lsl #3]
.endm
GF w15_s2_upper_level_loop_batch
.Lue:;cbz x1,.Luz;stp x19,x20,[sp,#-48]!;stp x21,x22,[sp,#16];stp x25,x26,[sp,#32];MR 25,0;MR 26,1;MR 1,2;MR 2,3;MR 17,3;.Luo:;LR 4,25,0;cbz x4,.Lus;LP 3,5,25,8;LP 6,7,25,24;subs x6,x5,x6;b.lt .Lur;LP 8,9,25,40;LP 10,11,25,56;LR 12,25,80;LP 19,20,25,88;LP 21,22,25,104;.Lud0:;cmp x6,x5;b.gt .Lupp
CI 7,0;b.lt .Lul;.Lum:;UR x6;UE .Lumn,x6
SB 6,6,7;A3 7,7,8;b.ge .Lum;.Lus:;AI 25,25,120;subs x26,x26,#1;b.ne .Luo;K9 0,2,17;lsr x0,x0,#4;orr x1,xzr,#0x5555555555555555;neg x1,x1;umulh x0,x0,x1;lsr x0,x0,#1;ldp x25,x26,[sp,#32];ldp x21,x22,[sp,#16];ldp x19,x20,[sp],#48;ret;.Lul:;UR x6
UE .Luln,x6;K9 6,6,7;adds x7,x7,x8;b.ge .Lud;cmp x6,x5;b.le .Lul;.Lupp:
UR x5;.Lup:;UE .Lupn,x5
SB 6,6,7;A3 7,7,8;cmp x6,x5;b.gt .Lup;CI 6,0;b.ge .Lum;b .Lus;.Lud:;cmp x6,x5;b.gt .Lupp;b .Lum;.Lur:;CI 7,0;b.ge .Lus;CI 4,1;b.eq .Lus;LP 8,9,25,40;LP 10,11,25,56;LR 12,25,80;LP 19,20,25,88;LP 21,22,25,104;.Lurn:;subs x4,x4,#1;b.eq .Lus;AI 3,3,1;K9 10,10,12;K9 11,11,12;A3 19,19,21;A3 20,20,22
SB 6,6,7;A3 7,7,8;b.ge .Lud0;CI 7,0;b.lt .Lurn;b .Lus;.Luz:MI 0,0;ret
GS w15_s2_upper_level_loop_batch
GF w15_e8_owner_drain
CZ 1,.Ldd;MR 9,0;mov w10,w2;MR 12,1;lsr x11,x12,#9;CZ 11,.Ld8;.Ld64:
.rept 64
LD64 x9;AI 9,9,64
staddb w10,[x0];staddb w10,[x1];staddb w10,[x2];staddb w10,[x3];staddb w10,[x4];staddb w10,[x5];staddb w10,[x6];staddb w10,[x7]
.endr
subs x11,x11,#1;b.ne .Ld64;.Ld8:;ubfx x11,x12,#3,#6;CZ 11,.Ldt;.Ld8l:
LD64 x9;AI 9,9,64
staddb w10,[x0];staddb w10,[x1];staddb w10,[x2];staddb w10,[x3];staddb w10,[x4];staddb w10,[x5];staddb w10,[x6];staddb w10,[x7];subs x11,x11,#1;b.ne .Ld8l;.Ldt:;and x11,x12,#7;CZ 11,.Ldd;.Ldt1:ldr x0,[x9],#8;staddb w10,[x0];subs x11,x11,#1;b.ne .Ldt1;.Ldd:ret
GS w15_e8_owner_drain
GF w17_jv_cont_vertex_q16
.macro JVK k,r0,r1,r2,fr
mul x5,\r0,x22;madd x5,\r1,x23,x5;madd x5,\r2,x24,x5;AX 5,5,12;ldr x6,[x3,#(8*\k)];madd x6,\r0,x19,x6;madd x6,\r1,x20,x6;madd x6,\r2,x21,x6;AX 6,6,12;AI 6,6,2048;mul x7,x5,x5;smulh x8,x5,x5;mul x10,\fr,x6;smulh x11,\fr,x6;SB 7,7,10;sbcs x8,x8,x11;b.lt .Ljvc_e\k;cbnz x8,.Ljvc_e\k;CZ 7,.Ljvc_e\k;clz x10,x7;K9 10,0,10;lsr x10,x10,#1;lsl x11,x2,x10
.rept 3
udiv x12,x7,x11;A3 11,11,12;lsr x11,x11,#1
.endr
udiv x12,x7,x11;cmp x12,x11;csel x11,x12,x11,lo;lsr x9,\fr,#1;neg x12,x5;K9 13,12,11;A3 14,12,11;sdiv x13,x13,x9;AI 13,13,1;K9 15,14,9;AI 15,15,1;CI 14,0;csel x14,x15,x14,lt;sdiv x14,x14,x9;CI 13,0;csel x13,xzr,x13,lt;cmp x14,x1;csel x14,x1,x14,gt;cmp x13,x14;b.gt .Ljvc_e\k;strh w13,[x4,#(2*\k)];strh w14,[x4,#(12+2*\k)];b .Ljvc_n\k
.Ljvc_e\k:mov w13,#705;movn w14,#0;strh w13,[x4,#(2*\k)];strh w14,[x4,#(12+2*\k)];.Ljvc_n\k:
.endm
CZ 0,.Ljvc_bad;CZ 1,.Ljvc_bad;CZ 2,.Ljvc_bad;CZ 3,.Ljvc_bad;CZ 4,.Ljvc_bad;stp x29,x30,[sp,#-96]!;SV5;ldp x5,x6,[x0];LR 7,0,16;ldp x8,x9,[x1];LR 10,1,16;ldp x11,x12,[x2];LR 13,2,16;mul x14,x8,x8;A3 19,5,11;add x19,x19,x14,asr #20;AX 22,8,3
mul x14,x9,x9;A3 20,6,12;add x20,x20,x14,asr #20;AX 23,9,3;mul x14,x10,x10;A3 21,7,13;add x21,x21,x14,asr #20;AX 24,10,3;MI 25,12830;movn x26,#52597;movz x27,#15472;movk x27,#3,lsl #16;movn x28,#10729;movz x29,#4285;movk x29,#4,lsl #16;movn x30,#50064;movz x16,#33888;movk x16,#10,lsl #16;movz x17,#36104;movk x17,#12,lsl #16;MI 0,64;MI 1,704;MI 2,1
JVK 0,x25,x26,x27,x16
JVK 1,x28,x29,x30,x17
JVK 2,x27,x25,x26,x16
JVK 3,x30,x28,x29,x17
JVK 4,x29,x30,x28,x17
JVK 5,x26,x27,x25,x16
RS5;ldp x29,x30,[sp],#96;MI 0,0;ret;.Ljvc_bad:movn x0,#0;ret
GS w17_jv_cont_vertex_q16
.macro ZL p
ld64b x0,[\p]
.endm
.macro ZS p
st64b x20,[\p]
.endm
.macro ZN
ldp x12,x13,[x30],#16;add x19,x29,x12;add x1,x17,x13,lsr #32;br x1
.endm
.macro ZO r
orr \r,x0,x1;orr x2,x2,x3;orr x4,x4,x5;orr x6,x6,x7;orr \r,\r,x2;orr x4,x4,x6;orr \r,\r,x4
.endm
.macro ZF p
ZL \p;ZO x15
.endm
.macro ZA p
ZL \p;ZO x8;orr x15,x15,x8
.endm
.macro ZP k,p,o,a
.if \k==1
ldr x8,[\p,#\o];orr \a,\a,x8
.elseif \k==2
ldp x0,x1,[\p,#\o];orr x8,x0,x1;orr \a,\a,x8
.elseif \k==3
ldp x0,x1,[\p,#\o];ldr x2,[\p,#(\o+16)];orr x8,x0,x1;orr x8,x8,x2;orr \a,\a,x8
.elseif \k==4
ldp x0,x1,[\p,#\o];ldp x2,x3,[\p,#(\o+16)];orr x8,x0,x1;orr x2,x2,x3;orr x8,x8,x2;orr \a,\a,x8
.endif
.endm
.macro ZPL c,p
.if \c==5
ZP 1,\p,-8,x15
.elseif \c==6
ZP 2,\p,-16,x15
.elseif \c>0
ZP \c,\p,(-8*\c),x15
.endif
.endm
.macro ZPR c,p
.if \c==5
ZP 1,\p,64,x15
.elseif \c==6
ZP 2,\p,64,x15
.elseif \c>0
ZP \c,\p,64,x15
.endif
.endm
.macro ZEL c,p
.if \c==5
str x20,[\p,#-8]
.elseif \c==6
stp x20,x21,[\p,#-16]
.elseif \c>0
sub x0,\p,#64;ZS x0
.endif
.endm
.macro ZER c,p
.if \c==5
str x20,[\p,#64]
.elseif \c==6
stp x20,x21,[\p,#64]
.elseif \c>0
add x0,\p,#64;ZS x0
.endif
.endm
.macro ZHL1 k,p,d
.if \k==1
ldr \d,[\p]
.else
ldp x0,x1,[\p]
.if \k==3
ldr x2,[\p,#16]
.elseif \k>=4
ldp x2,x3,[\p,#16]
.endif
.if \k==5
ldr x4,[\p,#32]
.elseif \k>=6
ldp x4,x5,[\p,#32]
.endif
.if \k==7
ldr x6,[\p,#48]
.elseif \k==8
ldp x6,x7,[\p,#48]
.endif
.if \k==8
ZO \d
.else
orr \d,x0,x1
.if \k==3
orr \d,\d,x2
.elseif \k>=4
orr x2,x2,x3
.if \k>=6
orr x4,x4,x5
.endif
orr \d,\d,x2
.if \k==5
orr \d,\d,x4
.elseif \k==6
orr \d,\d,x4
.elseif \k==7
orr x4,x4,x6;orr \d,\d,x4
.endif
.endif
.endif
.endif
.endm
.macro ZHL k,p,f
.if \f==1
ZHL1 \k,\p,x15
.else
ZHL1 \k,\p,x8;orr x15,x15,x8
.endif
.endm
.macro ZSC1 p
bic x0,\p,#63;ZS x0
.endm
.macro ZSC2 p
bic x0,\p,#63;ZS x0;add x0,x0,#64;ZS x0
.endm
.macro ZSQ k,p
.if \k==1
str x20,[\p]
.else
stp x20,x21,[\p]
.endif
.endm
.macro ZMK r
.if \r==2
add x10,x19,#704
.elseif \r==4
add x10,x19,#704;add x11,x10,#704;add x12,x11,#704
.elseif \r==8
add x10,x19,#704;add x11,x10,#704;add x12,x11,#704;add x13,x12,#704;add x14,x13,#704;add x16,x14,#704;add x9,x16,#704
.endif
.endm
.macro ZPR8 op,a=""
.irp p,x19,x10,x11,x12,x13,x14,x16,x9
.ifb \a
\op \p
.else
\op \a,\p
.endif
.endr
.endm
.macro ZPR4 op,a=""
.irp p,x19,x10,x11,x12
.ifb \a
\op \p
.else
\op \a,\p
.endif
.endr
.endm
.macro ZHH r,tag,k,sop,a=""
.Lz\r\()\tag\()\k:ZMK \r;ZHL \k,x19,1
.if \r>=2
ZHL \k,x10,0
.endif
.if \r>=4
ZHL \k,x11,0;ZHL \k,x12,0
.endif
.if \r==8
.irp p,x13,x14,x16,x9
ZHL \k,\p,0
.endr
.endif
tst x15,x28;b.ne .Lzh\r
.if \r==1
.ifb \a
\sop x19
.else
\sop \a,x19
.endif
.elseif \r==2
.ifb \a
\sop x19;\sop x10
.else
\sop \a,x19;\sop \a,x10
.endif
.elseif \r==4
ZPR4 \sop,\a
.else
ZPR8 \sop,\a
.endif
ZN
.endm
.macro ZZZ r,k
.Lz\r\()z\k:ZMK \r
.if \r==1
ZS x19
.rept (\k-1)
add x19,x19,#64;ZS x19
.endr
.elseif \r==2
ZS x19;ZS x10
.rept (\k-1)
add x19,x19,#64;add x10,x10,#64;ZS x19;ZS x10
.endr
.elseif \r==4
ZPR4 ZS
.rept (\k-1)
.irp p,x19,x10,x11,x12
add \p,\p,#64
.endr
ZPR4 ZS
.endr
.else
ZPR8 ZS
.rept (\k-1)
.irp p,x19,x10,x11,x12,x13,x14,x16,x9
add \p,\p,#64
.endr
ZPR8 ZS
.endr
.endif
ZN
.endm
.macro ZR1 op,rk,nm
.if \rk>0
.if \nm==1
\op \rk,x19
.elseif \nm==2
\op \rk,x10
.elseif \nm==3
\op \rk,x11
.elseif \nm==4
\op \rk,x12
.elseif \nm==5
\op \rk,x13
.elseif \nm==6
\op \rk,x14
.elseif \nm==7
\op \rk,x16
.else
\op \rk,x9
.endif
.endif
.endm
.macro ZA1 nm,k,d,s
.if \nm>=\k
AI \d,\s,64;ZA x\d
.endif
.endm
.macro ZS1 nm,k,d
.if \nm>=\k
ZS x\d
.endif
.endm
.macro ZM1 lk,nm,rk
.Lz1_\lk\()_\nm\()_\rk:ZF x19;ZPL \lk,x19
ZA1 \nm,2,10,19;ZA1 \nm,3,11,10;ZA1 \nm,4,12,11;ZA1 \nm,5,13,12;ZA1 \nm,6,14,13;ZA1 \nm,7,16,14;ZA1 \nm,8,9,16
.if \nm>=9
.rept (\nm-8)
add x9,x9,#64;ZA x9
.endr
.endif
ZR1 ZPR,\rk,\nm
tst x15,x28;b.ne .Lzh1;ZEL \lk,x19;ZS x19
ZS1 \nm,2,10;ZS1 \nm,3,11;ZS1 \nm,4,12;ZS1 \nm,5,13;ZS1 \nm,6,14;ZS1 \nm,7,16;ZS1 \nm,8,9
ZR1 ZER,\rk,\nm
.if \nm>=9
.rept (\nm-8)
sub x9,x9,#64;ZS x9
.endr
.endif
ZN
.endm
.macro ZR2 op,rk,nm
.if \rk>0
.if \nm==1
\op \rk,x19;\op \rk,x10
.elseif \nm==2
\op \rk,x11;\op \rk,x12
.elseif \nm==3
\op \rk,x13;\op \rk,x14
.else
\op \rk,x16;\op \rk,x9
.endif
.endif
.endm
.macro ZA2 nm,k,a,c,p,q
.if \nm>=\k
AI \a,\p,64;AI \c,\q,64;ZA x\a;ZA x\c
.endif
.endm
.macro ZS2 nm,k,a,c
.if \nm>=\k
ZS x\a;ZS x\c
.endif
.endm
.macro ZM2 lk,nm,rk
.Lz2_\lk\()_\nm\()_\rk:AI 10,19,704;ZF x19;ZA x10;ZPL \lk,x19;ZPL \lk,x10
ZA2 \nm,2,11,12,19,10;ZA2 \nm,3,13,14,11,12;ZA2 \nm,4,16,9,13,14
.if \nm>=5
.rept (\nm-4)
AI 16,16,64;AI 9,9,64;ZA x16;ZA x9
.endr
.endif
ZR2 ZPR,\rk,\nm;tst x15,x28;b.ne .Lzh2;ZEL \lk,x19;ZEL \lk,x10;ZS x19;ZS x10
ZS2 \nm,2,11,12;ZS2 \nm,3,13,14;ZS2 \nm,4,16,9;ZR2 ZER,\rk,\nm
.if \nm>=5
.rept (\nm-4)
sub x16,x16,#64;sub x9,x9,#64;ZS x16;ZS x9
.endr
.endif
ZN
.endm
.macro ZM4 lk,nm,rk
.Lz4_\lk\()_\nm\()_\rk:ZMK 4;ZF x19;ZA x10;ZA x11;ZA x12;ZPR4 ZPL,\lk
.if \nm>=2
add x13,x19,#64;add x14,x10,#64;add x16,x11,#64;add x9,x12,#64;ZA x13;ZA x14;ZA x16;ZA x9
.endif
.if \nm>=3
.rept (\nm-2)
.irp p,x13,x14,x16,x9
add \p,\p,#64
.endr
ZA x13;ZA x14;ZA x16;ZA x9
.endr
.endif
.if \rk>0
.if \nm==1
ZPR4 ZPR,\rk
.else
.irp p,x13,x14,x16,x9
ZPR \rk,\p
.endr
.endif
.endif
tst x15,x28;b.ne .Lzh4;ZPR4 ZEL,\lk;ZPR4 ZS
.if \nm>=2
ZS x13;ZS x14;ZS x16;ZS x9
.endif
.if \rk>0
.if \nm==1
ZPR4 ZER,\rk
.else
.irp p,x13,x14,x16,x9
ZER \rk,\p
.endr
.endif
.endif
.if \nm>=3
.rept (\nm-2)
.irp p,x13,x14,x16,x9
sub \p,\p,#64
.endr
ZS x13;ZS x14;ZS x16;ZS x9
.endr
.endif
ZN
.endm
.macro ZM8 lk,nm,rk
.Lz8_\lk\()_\nm\()_\rk:ZMK 8;ZF x19
.irp p,x10,x11,x12,x13,x14,x16,x9
ZA \p
.endr
ZPR8 ZPL,\lk
.if \nm==2
.irp p,x19,x10,x11,x12,x13,x14,x16,x9
add \p,\p,#64
.endr
ZPR8 ZA
.endif
ZPR8 ZPR,\rk;tst x15,x28;b.ne .Lzh8;ZPR8 ZS;ZPR8 ZER,\rk
.if \nm==2
.irp p,x19,x10,x11,x12,x13,x14,x16,x9
sub \p,\p,#64
.endr
ZPR8 ZS
.endif
ZPR8 ZEL,\lk;ZN
.endm
.macro ZCT r,lk,nm,rk
.long .Lz\r\()_\lk\()_\nm\()_\rk-.Lzb
.endm
GF w17_scanzero_case_off
CI 0,1220;b.hi .Lzo;adr x1,.Lzct;ldrsw x0,[x1,x0,lsl #2];ret;.Lzo:MI 0,0;ret
GS w17_scanzero_case_off
GF w17_scanzero_b1run_batch
CZ 0,.Lzz;CZ 1,.Lzz;CZ 2,.Lzz;CZ 4,.Lzz;stp x29,x30,[sp,#-144]!;SV5;stp x4,xzr,[sp,#96];MR 29,0;MR 30,1;adr x17,.Lzb;MR 20,3;MR 21,3;MR 22,3;MR 23,3;MR 24,3;MR 25,3;MR 26,3;MR 27,3
movz x28,#0x8080;movk x28,#0x8080,lsl #16;movk x28,#0x8080,lsl #32;movk x28,#0x8080,lsl #48
ZN
.Lzb:;.Lzd:;ldr x0,[sp,#104];RS5;ldp x29,x30,[sp],#144;ret;.Lzz:mov x0,#0;ret
.irp r,1,2,4,8
.irp k,1,2,3,4,5,6,7,8
ZHH \r,a,\k,ZSC1
.endr
.endr
.irp r,1,2,4,8
.irp k,1,2
ZHH \r,q,\k,ZSQ,\k
.endr
.endr
.irp r,1,2,4,8
.irp k,2,3,4,5,6,7,8
ZHH \r,c,\k,ZSC2
.endr
.endr
.irp k,1,2,3,4,5,6,7,8,9,10,11
ZZZ 1,\k
.endr
.irp k,1,2,3,4,5,6
ZZZ 2,\k
.endr
.irp r,4,8
.irp k,1,2,3,4
ZZZ \r,\k
.endr
.endr
.macro EZ op,nms
.irp lk,0,1,2,3,4,5,6
.irp nm,\nms
.irp rk,0,1,2,3,4,5,6
\op \lk,\nm,\rk
.endr
.endr
.endr
.endm
EZ ZM1,"1,2,3,4,5,6,7,8,9,10,11"
EZ ZM2,"1,2,3,4,5,6"
EZ ZM4,"1,2,3,4"
EZ ZM8,"1,2"
.Lzh1:mov x16,#1;b .Lzhc;.Lzh2:mov x16,#2;b .Lzhc;.Lzh4:mov x16,#4;b .Lzhc;.Lzh8:mov x16,#8;.Lzhc:;ldp x12,x13,[x30,#-16];mov x0,#704;udiv x1,x12,x0;mul x3,x1,x0;ubfx x4,x13,#0,#16;ubfx x5,x13,#16,#16;ldp x14,x15,[sp,#96];.Lzhf:;A3 6,29,3;MR 7,4;.Lzhs:;ldrb w8,[x6,x7];tbz w8,#7,.Lzhk;A3 9,3,7;str x9,[x14],#8;AI 15,15,1;.Lzhk:;AI 7,7,1;cmp x7,x5;b.lt .Lzhs
bic x7,x4,#63;AI 8,5,63;bic x8,x8,#63;A3 9,6,7;.Lzhz:
ZS x9;AI 9,9,64;AI 7,7,64;cmp x7,x8;b.lt .Lzhz
AI 3,3,704;subs x16,x16,#1;b.ne .Lzhf;stp x14,x15,[sp,#96];ZN
.align 2
.Lzct:
.long .Lzd-.Lzb
.macro ZCL r,t,k
.long .Lz\r\()\t\()\k-.Lzb
.endm
.irp r,1,2,4,8
.irp k,1,2,3,4,5,6,7,8
ZCL \r,a,\k
.endr
.endr
.irp r,1,2,4,8
.irp k,1,2
ZCL \r,q,\k
.endr
.endr
.irp r,1,2,4,8
.irp k,2,3,4,5,6,7,8
ZCL \r,c,\k
.endr
.endr
.irp k,1,2,3,4,5,6,7,8,9,10,11
ZCL 1,z,\k
.endr
.irp k,1,2,3,4,5,6
ZCL 2,z,\k
.endr
.irp r,4,8
.irp k,1,2,3,4
ZCL \r,z,\k
.endr
.endr
.macro EC r,nms
.irp lk,0,1,2,3,4,5,6
.irp nm,\nms
.irp rk,0,1,2,3,4,5,6
ZCT \r,\lk,\nm,\rk
.endr
.endr
.endr
.endm
EC 1,"1,2,3,4,5,6,7,8,9,10,11"
EC 2,"1,2,3,4,5,6"
EC 4,"1,2,3,4"
EC 8,"1,2"
GS w17_scanzero_b1run_batch
