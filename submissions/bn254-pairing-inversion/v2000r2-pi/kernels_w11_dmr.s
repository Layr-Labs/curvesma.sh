.arch armv8.7-a+ls64
.text
.macro R8
ld64b x0,[x11]
str x16,[x0],#8;add x16,x16,#1;str x16,[x1],#8;add x16,x16,#1
str x16,[x2],#8;add x16,x16,#1;str x16,[x3],#8;add x16,x16,#1
str x16,[x4],#8;add x16,x16,#1;str x16,[x5],#8;add x16,x16,#1
str x16,[x6],#8;add x16,x16,#1;str x16,[x7],#8;add x16,x16,#1
st64b x0,[x11];add x11,x11,#64
.endm
.macro R2
ldp x0,x1,[x11];str x16,[x0],#8;add x16,x16,#1;str x16,[x1],#8;add x16,x16,#1;stp x0,x1,[x11],#16
.endm
.macro R1
ldr x14,[x11];str x16,[x14],#8;str x14,[x11],#8;add x16,x16,#1
.endm
.p2align 4
.globl b15_c3_build_b0row_ls64
.type b15_c3_build_b0row_ls64,%function
b15_c3_build_b0row_ls64:
cbz x4,.Lb8
mov x8,x0;mov x9,x1;mov x15,x2;mov x16,x3;mov x17,x4
.Lb0:
sub x10,x15,x9;cmp x17,x10;csel x10,x17,x10,lo;sub x17,x17,x10
add x11,x8,x9,lsl #3;and x12,x9,#7;cbz x12,.Lb2
mov x13,#8;sub x12,x13,x12;cmp x10,x12;csel x12,x10,x12,lo;sub x10,x10,x12
tbz x12,#2,.Lb1a;R2;R2
.Lb1a: tbz x12,#1,.Lb1b;R2
.Lb1b: tbz x12,#0,.Lb2;R1
.Lb2: cmp x10,#64;b.lo .Lb2b
lsr x12,x10,#6;and x10,x10,#63;add x13,x11,x12,lsl #9
.p2align 4
.Lb3: R8;R8;R8;R8;R8;R8;R8;R8;cmp x11,x13;b.lo .Lb3
.Lb2b: cmp x10,#16;b.lo .Lb4
lsr x12,x10,#4;and x10,x10,#15;add x13,x11,x12,lsl #7
.Lb3b: R8;R8;cmp x11,x13;b.lo .Lb3b
.Lb4: tbz x10,#3,.Lb5a;R8
.Lb5a: tbz x10,#2,.Lb5b;R2;R2
.Lb5b: tbz x10,#1,.Lb5c;R2
.Lb5c: tbz x10,#0,.Lb7;R1
.Lb7: mov x9,#0;cbnz x17,.Lb0
.Lb8: ret
.size b15_c3_build_b0row_ls64,.-b15_c3_build_b0row_ls64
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
.macro TL04
add x19,x19,#64;ldr x23,[x9,x1,lsl #3];LD64 x19;br x23
.endm
.macro TL1R
ldr x23,[x20,#160];br x29
.endm
.macro J a,b,rd=x0
add \a,\a,x24;add \b,\b,x25;ldadd x21,\rd,[\a];str \b,[\rd]
.endm
.macro O a,b,rd=x0
add \a,\a,x22;add \b,\b,x30;ldadd x21,\rd,[\a];str \b,[\rd]
.endm
.macro E2 a,b,rd=x0
add \a,\a,x22;add \b,\b,x30;add \a,\a,x26;add \b,\b,x27;ldadd x21,\rd,[\a];str \b,[\rd]
.endm
.macro K a,b,rd=x0
add \a,\a,x26;add \b,\b,x27;ldadd x21,\rd,[\a];str \b,[\rd]
.endm
.macro P a,b,rd=x0
add \a,\a,x26,lsl #1;add \b,\b,x27,lsl #1;ldadd x21,\rd,[\a];str \b,[\rd]
.endm
.macro K3 a,b,rd=x0
add \a,\a,x12;add \b,\b,x13;ldadd x21,\rd,[\a];str \b,[\rd]
.endm
.macro E a,b,rd=x0
K \a,\b,\rd;K \a,\b,\rd
.endm
.macro F a,b,rd=x0
K \a,\b,\rd;P \a,\b,\rd
.endm
.macro G a,b,rd=x0
P \a,\b,\rd;K \a,\b,\rd
.endm
.macro K33 a,b,rd=x0
K3 \a,\b,\rd;K3 \a,\b,\rd
.endm
.macro P0 a,b,rd=x0
.endm
.macro P1 a,b,rd=x0
J \a,\b,\rd
.endm
.macro P2 a,b,rd=x0
O \a,\b,\rd
.endm
.macro P3 a,b,rd=x0
J \a,\b,\rd;K \a,\b,\rd
.endm
.macro P4 a,b,rd=x0
E2 \a,\b,\rd
.endm
.macro P5 a,b,rd=x0
J \a,\b,\rd;P \a,\b,\rd
.endm
.macro P6 a,b,rd=x0
O \a,\b,\rd;K \a,\b,\rd
.endm
.macro P7 a,b,rd=x0
J \a,\b,\rd;K \a,\b,\rd;K \a,\b,\rd
.endm
.macro P8 a,b,rd=x0
J \a,\b,\rd;K3 \a,\b,\rd
.endm
.macro P9 a,b,rd=x0
J \a,\b,\rd;K \a,\b,\rd;P \a,\b,\rd
.endm
.macro P10 a,b,rd=x0
J \a,\b,\rd;P \a,\b,\rd;K \a,\b,\rd
.endm
.macro P11 a,b,rd=x0
J \a,\b,\rd;K \a,\b,\rd;K \a,\b,\rd;K \a,\b,\rd
.endm
.macro P12 a,b,rd=x0
O \a,\b,\rd;K3 \a,\b,\rd
.endm
.macro P13 a,b,rd=x0
J \a,\b,\rd;K \a,\b,\rd;P \a,\b,\rd;K \a,\b,\rd
.endm
.macro P14 a,b,rd=x0
O \a,\b,\rd;K \a,\b,\rd;P \a,\b,\rd
.endm
.macro P15 a,b,rd=x0
J \a,\b,\rd;K \a,\b,\rd;K \a,\b,\rd;K \a,\b,\rd;K \a,\b,\rd
.endm
.macro P16 a,b,rd=x0
E2 \a,\b,\rd;K3 \a,\b,\rd
.endm
.macro P17 a,b,rd=x0
J \a,\b,\rd;P \a,\b,\rd;K \a,\b,\rd;P \a,\b,\rd
.endm
.macro P18 a,b,rd=x0
O \a,\b,\rd;K \a,\b,\rd;P \a,\b,\rd;K \a,\b,\rd
.endm
.macro P19 a,b,rd=x0
J \a,\b,\rd;K \a,\b,\rd;K \a,\b,\rd;K \a,\b,\rd;K \a,\b,\rd;K \a,\b,\rd
.endm
.macro P20 a,b,rd=x0
J \a,\b,\rd;K33 \a,\b,\rd
.endm
.macro P21 a,b,rd=x0
J \a,\b,\rd;F \a,\b,\rd;F \a,\b,\rd
.endm
.macro P22 a,b,rd=x0
J \a,\b,\rd;G \a,\b,\rd;G \a,\b,\rd
.endm
.macro P23 a,b,rd=x0
J \a,\b,\rd;E \a,\b,\rd;E \a,\b,\rd;E \a,\b,\rd
.endm
.macro P24 a,b,rd=x0
O \a,\b,\rd;K33 \a,\b,\rd
.endm
.macro P25 a,b,rd=x0
J \a,\b,\rd;F \a,\b,\rd;F \a,\b,\rd;K \a,\b,\rd
.endm
.macro P26 a,b,rd=x0
O \a,\b,\rd;F \a,\b,\rd;F \a,\b,\rd
.endm
.macro P27 a,b,rd=x0
J \a,\b,\rd;E \a,\b,\rd;E \a,\b,\rd;E \a,\b,\rd;K \a,\b,\rd
.endm
.macro P28 a,b,rd=x0
E2 \a,\b,\rd;K33 \a,\b,\rd
.endm
.macro P29 a,b,rd=x0
J \a,\b,\rd;G \a,\b,\rd;G \a,\b,\rd;P \a,\b,\rd
.endm
.macro P30 a,b,rd=x0
O \a,\b,\rd;F \a,\b,\rd;F \a,\b,\rd;K \a,\b,\rd
.endm
.macro P31 a,b,rd=x0
J \a,\b,\rd;E \a,\b,\rd;E \a,\b,\rd;E \a,\b,\rd;E \a,\b,\rd
.endm
.macro P32 a,b,rd=x0
J \a,\b,\rd;K33 \a,\b,\rd;K3 \a,\b,\rd
.endm
.macro P33 a,b,rd=x0
J \a,\b,\rd;F \a,\b,\rd;F \a,\b,\rd;F \a,\b,\rd
.endm
.macro P34 a,b,rd=x0
J \a,\b,\rd;G \a,\b,\rd;G \a,\b,\rd;G \a,\b,\rd
.endm
.macro P35 a,b,rd=x0
J \a,\b,\rd;E \a,\b,\rd;E \a,\b,\rd;E \a,\b,\rd;E \a,\b,\rd;K \a,\b,\rd
.endm
.macro P36 a,b,rd=x0
O \a,\b,\rd;K33 \a,\b,\rd;K3 \a,\b,\rd
.endm
.macro P37 a,b,rd=x0
J \a,\b,\rd;F \a,\b,\rd;F \a,\b,\rd;F \a,\b,\rd;K \a,\b,\rd
.endm
.macro P38 a,b,rd=x0
O \a,\b,\rd;F \a,\b,\rd;F \a,\b,\rd;F \a,\b,\rd
.endm
.macro P39 a,b,rd=x0
J \a,\b,\rd;E \a,\b,\rd;E \a,\b,\rd;E \a,\b,\rd;E \a,\b,\rd;E \a,\b,\rd
.endm
.macro P40 a,b,rd=x0
E2 \a,\b,\rd;K33 \a,\b,\rd;K3 \a,\b,\rd
.endm
.macro P41 a,b,rd=x0
J \a,\b,\rd;G \a,\b,\rd;G \a,\b,\rd;G \a,\b,\rd;P \a,\b,\rd
.endm
.macro P42 a,b,rd=x0
O \a,\b,\rd;F \a,\b,\rd;F \a,\b,\rd;F \a,\b,\rd;K \a,\b,\rd
.endm
.macro P43 a,b,rd=x0
J \a,\b,\rd;E \a,\b,\rd;E \a,\b,\rd;E \a,\b,\rd;E \a,\b,\rd;E \a,\b,\rd;K \a,\b,\rd
.endm
.macro P44 a,b,rd=x0
J \a,\b,\rd;K33 \a,\b,\rd;K33 \a,\b,\rd
.endm
.macro P45 a,b,rd=x0
J \a,\b,\rd;F \a,\b,\rd;F \a,\b,\rd;F \a,\b,\rd;F \a,\b,\rd
.endm
.macro P46 a,b,rd=x0
J \a,\b,\rd;G \a,\b,\rd;G \a,\b,\rd;G \a,\b,\rd;G \a,\b,\rd
.endm
.macro P47 a,b,rd=x0
J \a,\b,\rd;E \a,\b,\rd;E \a,\b,\rd;E \a,\b,\rd;E \a,\b,\rd;E \a,\b,\rd;E \a,\b,\rd
.endm
.macro P48 a,b,rd=x0
O \a,\b,\rd;K33 \a,\b,\rd;K33 \a,\b,\rd
.endm
.macro P49 a,b,rd=x0
J \a,\b,\rd;F \a,\b,\rd;F \a,\b,\rd;F \a,\b,\rd;F \a,\b,\rd;K \a,\b,\rd
.endm
.macro P50 a,b,rd=x0
O \a,\b,\rd;F \a,\b,\rd;F \a,\b,\rd;F \a,\b,\rd;F \a,\b,\rd
.endm
.macro P51 a,b,rd=x0
J \a,\b,\rd;E \a,\b,\rd;E \a,\b,\rd;E \a,\b,\rd;E \a,\b,\rd;E \a,\b,\rd;E \a,\b,\rd;K \a,\b,\rd
.endm
.macro P52 a,b,rd=x0
E2 \a,\b,\rd;K33 \a,\b,\rd;K33 \a,\b,\rd
.endm
.macro P53 a,b,rd=x0
J \a,\b,\rd;G \a,\b,\rd;G \a,\b,\rd;G \a,\b,\rd;G \a,\b,\rd;P \a,\b,\rd
.endm
.macro P54 a,b,rd=x0
O \a,\b,\rd;F \a,\b,\rd;F \a,\b,\rd;F \a,\b,\rd;F \a,\b,\rd;K \a,\b,\rd
.endm
.macro P55 a,b,rd=x0
J \a,\b,\rd;E \a,\b,\rd;E \a,\b,\rd;E \a,\b,\rd;E \a,\b,\rd;E \a,\b,\rd;E \a,\b,\rd;E \a,\b,\rd
.endm
.macro P56 a,b,rd=x0
J \a,\b,\rd;K33 \a,\b,\rd;K33 \a,\b,\rd;K3 \a,\b,\rd
.endm
.macro P57 a,b,rd=x0
J \a,\b,\rd;F \a,\b,\rd;F \a,\b,\rd;F \a,\b,\rd;F \a,\b,\rd;F \a,\b,\rd
.endm
.macro P58 a,b,rd=x0
J \a,\b,\rd;G \a,\b,\rd;G \a,\b,\rd;G \a,\b,\rd;G \a,\b,\rd;G \a,\b,\rd
.endm
.macro P59 a,b,rd=x0
J \a,\b,\rd;E \a,\b,\rd;E \a,\b,\rd;E \a,\b,\rd;E \a,\b,\rd;E \a,\b,\rd;E \a,\b,\rd;E \a,\b,\rd;K \a,\b,\rd
.endm
.macro TL2
TL04
.endm
.macro T3 t,a,c,e
.align 2
.Lt\t\()_\a\()_\c\()_\e:
P\a x2,x3;P\c x4,x5;P\e x6,x7;TL\t
.endm
.macro D t,a,c,p0,p1,p2,p3
T3 \t,\a,\c,\p0;T3 \t,\a,\c,\p1;T3 \t,\a,\c,\p2;T3 \t,\a,\c,\p3
.endm
.macro G16_0 t,a,c
D \t,\a,\c,0,1,2,3;D \t,\a,\c,4,5,6,7;D \t,\a,\c,8,9,10,11;D \t,\a,\c,12,13,14,15
.endm
.macro G16_16 t,a,c
D \t,\a,\c,16,17,18,19;D \t,\a,\c,20,21,22,23;D \t,\a,\c,24,25,26,27;D \t,\a,\c,28,29,30,31
.endm
.macro G16_32 t,a,c
D \t,\a,\c,32,33,34,35;D \t,\a,\c,36,37,38,39;D \t,\a,\c,40,41,42,43;D \t,\a,\c,44,45,46,47
.endm
.macro G8 t,a,c
D \t,\a,\c,0,1,2,3;D \t,\a,\c,4,5,6,7
.endm
.macro G12 t,a,c
D \t,\a,\c,0,1,2,3;D \t,\a,\c,4,5,6,7;D \t,\a,\c,8,9,10,11
.endm
.macro G16 t,a,c
G16_0 \t,\a,\c
.endm
.macro G20 t,a,c
G16_0 \t,\a,\c;D \t,\a,\c,16,17,18,19
.endm
.macro G24 t,a,c
G16_0 \t,\a,\c;D \t,\a,\c,16,17,18,19;D \t,\a,\c,20,21,22,23
.endm
.macro G28 t,a,c
G16_0 \t,\a,\c;D \t,\a,\c,16,17,18,19;D \t,\a,\c,20,21,22,23;D \t,\a,\c,24,25,26,27
.endm
.macro G32 t,a,c
G16_0 \t,\a,\c;G16_16 \t,\a,\c
.endm
.macro G36 t,a,c
G16_0 \t,\a,\c;G16_16 \t,\a,\c;D \t,\a,\c,32,33,34,35
.endm
.macro G40 t,a,c
G16_0 \t,\a,\c;G16_16 \t,\a,\c;D \t,\a,\c,32,33,34,35;D \t,\a,\c,36,37,38,39
.endm
.macro G44 t,a,c
G16_0 \t,\a,\c;G16_16 \t,\a,\c;D \t,\a,\c,32,33,34,35;D \t,\a,\c,36,37,38,39;D \t,\a,\c,40,41,42,43
.endm
.macro G48 t,a,c
G16_0 \t,\a,\c;G16_16 \t,\a,\c;G16_32 \t,\a,\c
.endm
.macro G52 t,a,c
G16_0 \t,\a,\c;G16_16 \t,\a,\c;G16_32 \t,\a,\c;D \t,\a,\c,48,49,50,51
.endm
.macro G56 t,a,c
G16_0 \t,\a,\c;G16_16 \t,\a,\c;G16_32 \t,\a,\c;D \t,\a,\c,48,49,50,51;D \t,\a,\c,52,53,54,55
.endm
.macro G60 t,a,c
G16_0 \t,\a,\c;G16_16 \t,\a,\c;G16_32 \t,\a,\c;D \t,\a,\c,48,49,50,51;D \t,\a,\c,52,53,54,55;D \t,\a,\c,56,57,58,59
.endm
.macro U1 t,a
G8 \t,\a,1;G8 \t,\a,2;G12 \t,\a,3;G8 \t,\a,4;G12 \t,\a,5;G8 \t,\a,6
.endm
.macro U2 t,a
G16 \t,\a,7;G12 \t,\a,8;G16 \t,\a,9;G12 \t,\a,10
.endm
.macro U3 t,a
G20 \t,\a,11;G16 \t,\a,12;G16 \t,\a,13;G20 \t,\a,14
.endm
.macro U4 t,a
G24 \t,\a,15;G20 \t,\a,16;G24 \t,\a,17;G20 \t,\a,18
.endm
.macro U5 t,a
G28 \t,\a,19;G24 \t,\a,20;G28 \t,\a,21;G24 \t,\a,22
.endm
.macro U6 t,a
G32 \t,\a,23;G28 \t,\a,24;G28 \t,\a,25;G32 \t,\a,26
.endm
.macro U7 t,a
G36 \t,\a,27;G32 \t,\a,28;G36 \t,\a,29;G32 \t,\a,30
.endm
.macro U8 t,a
G40 \t,\a,31;G36 \t,\a,32;G40 \t,\a,33;G36 \t,\a,34
.endm
.macro U9 t,a
G44 \t,\a,35;G40 \t,\a,36;G40 \t,\a,37;G44 \t,\a,38
.endm
.macro U10 t,a
G48 \t,\a,39;G44 \t,\a,40;G48 \t,\a,41;G44 \t,\a,42
.endm
.macro U11 t,a
G52 \t,\a,43;G48 \t,\a,44;G52 \t,\a,45;G48 \t,\a,46
.endm
.macro U12 t,a
G56 \t,\a,47;G52 \t,\a,48;G52 \t,\a,49;G56 \t,\a,50
.endm
.macro A4 t,p
U1 \t,\p;U2 \t,\p;U3 \t,\p;U4 \t,\p
.endm
.macro A8 t,p
U1 \t,\p;U2 \t,\p;U3 \t,\p;U4 \t,\p;U5 \t,\p;U6 \t,\p;U7 \t,\p;U8 \t,\p
.endm
.macro A12 t,p
U1 \t,\p;U2 \t,\p;U3 \t,\p;U4 \t,\p;U5 \t,\p;U6 \t,\p;U7 \t,\p;U8 \t,\p;U9 \t,\p;U10 \t,\p;U11 \t,\p;U12 \t,\p
.endm
.macro N7 t,a
G8 \t,\a,0;G8 \t,\a,1;G8 \t,\a,2;G8 \t,\a,3;G8 \t,\a,4;G8 \t,\a,5;G8 \t,\a,6;G8 \t,\a,7
.endm
.macro N11 t,a
G12 \t,\a,0;U1 \t,\a;G12 \t,\a,7;G12 \t,\a,8;G12 \t,\a,9;G12 \t,\a,10;G12 \t,\a,11
.endm
.macro N15 t,a
G16 \t,\a,0;U1 \t,\a;U2 \t,\a;G16 \t,\a,11;G16 \t,\a,12;G16 \t,\a,13;G16 \t,\a,14;G16 \t,\a,15
.endm
.macro N19 t,a
G20 \t,\a,0;U1 \t,\a;U2 \t,\a;U3 \t,\a;G20 \t,\a,15;G20 \t,\a,16;G20 \t,\a,17;G20 \t,\a,18;G20 \t,\a,19
.endm
.macro N23 t,a
G24 \t,\a,0;A4 \t,\a;G24 \t,\a,19;G24 \t,\a,20;G24 \t,\a,21;G24 \t,\a,22;G24 \t,\a,23
.endm
.macro N27 t,a
G28 \t,\a,0;A4 \t,\a;U5 \t,\a;G28 \t,\a,23;G28 \t,\a,24;G28 \t,\a,25;G28 \t,\a,26;G28 \t,\a,27
.endm
.macro N31 t,a
G32 \t,\a,0;A4 \t,\a;U5 \t,\a;U6 \t,\a;G32 \t,\a,27;G32 \t,\a,28;G32 \t,\a,29;G32 \t,\a,30;G32 \t,\a,31
.endm
.macro N35 t,a
G36 \t,\a,0;A4 \t,\a;U5 \t,\a;U6 \t,\a;U7 \t,\a;G36 \t,\a,31;G36 \t,\a,32;G36 \t,\a,33;G36 \t,\a,34;G36 \t,\a,35
.endm
.macro N39 t,a
G40 \t,\a,0;A8 \t,\a;G40 \t,\a,35;G40 \t,\a,36;G40 \t,\a,37;G40 \t,\a,38;G40 \t,\a,39
.endm
.macro N43 t,a
G44 \t,\a,0;A8 \t,\a;U9 \t,\a;G44 \t,\a,39;G44 \t,\a,40;G44 \t,\a,41;G44 \t,\a,42;G44 \t,\a,43
.endm
.macro N47 t,a
G48 \t,\a,0;A8 \t,\a;U9 \t,\a;U10 \t,\a;G48 \t,\a,43;G48 \t,\a,44;G48 \t,\a,45;G48 \t,\a,46;G48 \t,\a,47
.endm
.macro N51 t,a
G52 \t,\a,0;A8 \t,\a;U9 \t,\a;U10 \t,\a;U11 \t,\a;G52 \t,\a,47;G52 \t,\a,48;G52 \t,\a,49;G52 \t,\a,50
G52 \t,\a,51
.endm
.macro N55 t,a
G56 \t,\a,0;A12 \t,\a;G56 \t,\a,51;G56 \t,\a,52;G56 \t,\a,53
G56 \t,\a,54;G56 \t,\a,55
.endm
.macro N59 t,a
G60 \t,\a,0;A12 \t,\a;G60 \t,\a,51;G56 \t,\a,52;G60 \t,\a,53
G56 \t,\a,54;G60 \t,\a,55;G60 \t,\a,56;G60 \t,\a,57;G60 \t,\a,58;G60 \t,\a,59
.endm
.macro M316 f,t
\f\()59 \t,0;\f\()7 \t,1;\f\()7 \t,2;\f\()11 \t,3;\f\()7 \t,4;\f\()11 \t,5;\f\()7 \t,6;\f\()15 \t,7;\f\()11 \t,8;\f\()15 \t,9;\f\()11 \t,10;\f\()19 \t,11;\f\()15 \t,12;\f\()15 \t,13;\f\()19 \t,14;\f\()23 \t,15
\f\()19 \t,16;\f\()23 \t,17;\f\()19 \t,18;\f\()27 \t,19;\f\()23 \t,20;\f\()27 \t,21;\f\()23 \t,22;\f\()31 \t,23;\f\()27 \t,24;\f\()27 \t,25;\f\()31 \t,26;\f\()35 \t,27;\f\()31 \t,28;\f\()35 \t,29;\f\()31 \t,30;\f\()39 \t,31
\f\()35 \t,32;\f\()39 \t,33;\f\()35 \t,34;\f\()43 \t,35;\f\()39 \t,36;\f\()39 \t,37;\f\()43 \t,38;\f\()47 \t,39;\f\()43 \t,40;\f\()47 \t,41;\f\()43 \t,42;\f\()51 \t,43;\f\()47 \t,44;\f\()51 \t,45;\f\()47 \t,46;\f\()55 \t,47
\f\()51 \t,48;\f\()51 \t,49;\f\()55 \t,50;\f\()59 \t,51;\f\()55 \t,52;\f\()59 \t,53;\f\()55 \t,54;\f\()59 \t,55;\f\()59 \t,56;\f\()59 \t,57;\f\()59 \t,58;\f\()59 \t,59
.endm
.macro T3T16 t
M316 N,\t
.endm
.macro M312 f,t
\f\()43 \t,0;\f\()7 \t,1;\f\()7 \t,2;\f\()11 \t,3;\f\()7 \t,4;\f\()11 \t,5;\f\()7 \t,6;\f\()15 \t,7;\f\()11 \t,8;\f\()15 \t,9;\f\()11 \t,10;\f\()19 \t,11;\f\()15 \t,12;\f\()15 \t,13;\f\()19 \t,14;\f\()23 \t,15
\f\()19 \t,16;\f\()23 \t,17;\f\()19 \t,18;\f\()27 \t,19;\f\()23 \t,20;\f\()27 \t,21;\f\()23 \t,22;\f\()31 \t,23;\f\()27 \t,24;\f\()27 \t,25;\f\()31 \t,26;\f\()35 \t,27;\f\()31 \t,28;\f\()35 \t,29;\f\()31 \t,30;\f\()39 \t,31
\f\()35 \t,32;\f\()39 \t,33;\f\()35 \t,34;\f\()43 \t,35;\f\()39 \t,36;\f\()39 \t,37;\f\()43 \t,38;\f\()43 \t,39;\f\()43 \t,40;\f\()43 \t,41;\f\()43 \t,42;\f\()43 \t,43
.endm
.macro T3T12 t
M312 N,\t
.endm
T3T16 0;T3T16 1;T3T12 2
.macro T4_0 a,c,e,g
.align 2
ldr x0,[x19,#64]!
.Lt4_0_\a\()_\c\()_\e\()_\g:
P\a x0,x1,x23;P\c x2,x3;P\e x4,x5;P\g x6,x7;TL0
.endm
.macro T4_1 a,c,e,g
.align 2
ldr x0,[x19,#64]
.Lt4_1_\a\()_\c\()_\e\()_\g:
P\a x0,x1,x23;P\c x2,x3;P\e x4,x5;P\g x6,x7;TL1R
.endm
.macro T4_2 a,c,e,g
.align 2
.Lt4_2_\a\()_\c\()_\e\()_\g:
P\c x2,x3;P\e x4,x5;P\g x6,x7;ldr x0,[x19,#64];P\a x0,x1,x2;TL1
.endm
.macro T4_4 t,a,c,e,p0,p1,p2,p3
T4_\t \a,\c,\e,\p0;T4_\t \a,\c,\e,\p1;T4_\t \a,\c,\e,\p2;T4_\t \a,\c,\e,\p3
.endm
.macro D4_8 t,a,c,e
T4_4 \t,\a,\c,\e,0,1,2,3;T4_4 \t,\a,\c,\e,4,5,6,7
.endm
.macro D4_12 t,a,c,e
T4_4 \t,\a,\c,\e,0,1,2,3;T4_4 \t,\a,\c,\e,4,5,6,7;T4_4 \t,\a,\c,\e,8,9,10,11
.endm
.macro D4_16 t,a,c,e
T4_4 \t,\a,\c,\e,0,1,2,3;T4_4 \t,\a,\c,\e,4,5,6,7;T4_4 \t,\a,\c,\e,8,9,10,11;T4_4 \t,\a,\c,\e,12,13,14,15
.endm
.macro D4_20 t,a,c,e
T4_4 \t,\a,\c,\e,0,1,2,3;T4_4 \t,\a,\c,\e,4,5,6,7;T4_4 \t,\a,\c,\e,8,9,10,11;T4_4 \t,\a,\c,\e,12,13,14,15;T4_4 \t,\a,\c,\e,16,17,18,19
.endm
.macro MC4_7 f,t,a,c
\f\()8 \t,\a,\c,0;\f\()8 \t,\a,\c,1;\f\()8 \t,\a,\c,2;\f\()8 \t,\a,\c,3;\f\()8 \t,\a,\c,4;\f\()8 \t,\a,\c,5;\f\()8 \t,\a,\c,6;\f\()8 \t,\a,\c,7
.endm
.macro C4_7 t,a,c
MC4_7 D4_,\t,\a,\c
.endm
.macro MC4_11 f,t,a,c
\f\()12 \t,\a,\c,0;\f\()8 \t,\a,\c,1;\f\()8 \t,\a,\c,2;\f\()12 \t,\a,\c,3;\f\()8 \t,\a,\c,4;\f\()12 \t,\a,\c,5;\f\()8 \t,\a,\c,6;\f\()12 \t,\a,\c,7;\f\()12 \t,\a,\c,8;\f\()12 \t,\a,\c,9;\f\()12 \t,\a,\c,10;\f\()12 \t,\a,\c,11
.endm
.macro C4_11 t,a,c
MC4_11 D4_,\t,\a,\c
.endm
.macro C4_15 t,a,c
MC4_15 D4_,\t,\a,\c
.endm
.macro MCB f,t,a,c
\f\()8 \t,\a,\c,1;\f\()8 \t,\a,\c,2;\f\()12 \t,\a,\c,3;\f\()8 \t,\a,\c,4;\f\()12 \t,\a,\c,5;\f\()8 \t,\a,\c,6;\f\()16 \t,\a,\c,7;\f\()12 \t,\a,\c,8;\f\()16 \t,\a,\c,9;\f\()12 \t,\a,\c,10
.endm
.macro MC4_19 f,t,a,c
\f\()20 \t,\a,\c,0;MCB \f,\t,\a,\c;\f\()20 \t,\a,\c,11;\f\()16 \t,\a,\c,12;\f\()16 \t,\a,\c,13;\f\()20 \t,\a,\c,14;\f\()20 \t,\a,\c,15;\f\()20 \t,\a,\c,16;\f\()20 \t,\a,\c,17;\f\()20 \t,\a,\c,18;\f\()20 \t,\a,\c,19
.endm
.macro MC4_15 f,t,a,c
\f\()16 \t,\a,\c,0;MCB \f,\t,\a,\c;\f\()16 \t,\a,\c,11;\f\()16 \t,\a,\c,12;\f\()16 \t,\a,\c,13;\f\()16 \t,\a,\c,14;\f\()16 \t,\a,\c,15
.endm
.macro C4_19 t,a,c
MC4_19 D4_,\t,\a,\c
.endm
.macro MB4_7 f,t,a
\f\()7 \t,\a,0;\f\()7 \t,\a,1;\f\()7 \t,\a,2;\f\()7 \t,\a,3;\f\()7 \t,\a,4;\f\()7 \t,\a,5;\f\()7 \t,\a,6;\f\()7 \t,\a,7
.endm
.macro B4_7 t,a
MB4_7 C4_,\t,\a
.endm
.macro MB4_11 f,t,a
\f\()11 \t,\a,0;\f\()7 \t,\a,1;\f\()7 \t,\a,2;\f\()11 \t,\a,3;\f\()7 \t,\a,4;\f\()11 \t,\a,5;\f\()7 \t,\a,6;\f\()11 \t,\a,7;\f\()11 \t,\a,8;\f\()11 \t,\a,9;\f\()11 \t,\a,10;\f\()11 \t,\a,11
.endm
.macro B4_11 t,a
MB4_11 C4_,\t,\a
.endm
.macro B4_15 t,a
MB4_15 C4_,\t,\a
.endm
.macro MBB f,t,a
\f\()7 \t,\a,1;\f\()7 \t,\a,2;\f\()11 \t,\a,3;\f\()7 \t,\a,4;\f\()11 \t,\a,5;\f\()7 \t,\a,6;\f\()15 \t,\a,7;\f\()11 \t,\a,8;\f\()15 \t,\a,9;\f\()11 \t,\a,10
.endm
.macro MB4_19 f,t,a
\f\()19 \t,\a,0;MBB \f,\t,\a;\f\()19 \t,\a,11;\f\()15 \t,\a,12;\f\()15 \t,\a,13;\f\()19 \t,\a,14;\f\()19 \t,\a,15;\f\()19 \t,\a,16;\f\()19 \t,\a,17;\f\()19 \t,\a,18;\f\()19 \t,\a,19
.endm
.macro MB4_15 f,t,a
\f\()15 \t,\a,0;MBB \f,\t,\a;\f\()15 \t,\a,11;\f\()15 \t,\a,12;\f\()15 \t,\a,13;\f\()15 \t,\a,14;\f\()15 \t,\a,15
.endm
.macro B4_19 t,a
MB4_19 C4_,\t,\a
.endm
.macro T4T t
B4_19 \t,0;B4_7 \t,1;B4_7 \t,2;B4_11 \t,3;B4_7 \t,4;B4_11 \t,5;B4_7 \t,6;B4_15 \t,7;B4_11 \t,8;B4_15 \t,9;B4_11 \t,10;B4_19 \t,11
B4_15 \t,12;B4_15 \t,13;B4_19 \t,14;B4_19 \t,15;B4_19 \t,16;B4_19 \t,17;B4_19 \t,18;B4_19 \t,19
.endm
T4T 0;T4T 1;T4T 2
.macro M2 t,a,b
.align 2
.Lp\t\()_\a\()_\b:
P\a x2,x3;P\b x4,x5;TL\t
.endm
.macro I t,a,p0,p1,p2,p3
M2 \t,\a,\p0;M2 \t,\a,\p1;M2 \t,\a,\p2;M2 \t,\a,\p3
.endm
.macro C t,a
I \t,\a,0,1,2,3
I \t,\a,4,5,6,7
I \t,\a,8,9,10,11
I \t,\a,12,13,14,15
I \t,\a,16,17,18,19
I \t,\a,20,21,22,23
I \t,\a,24,25,26,27
I \t,\a,28,29,30,31
I \t,\a,32,33,34,35
I \t,\a,36,37,38,39
I \t,\a,40,41,42,43
I \t,\a,44,45,46,47
I \t,\a,48,49,50,51
I \t,\a,52,53,54,55
I \t,\a,56,57,58,59
.endm
.macro M2L q,t
.irp i,0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59
\q \t,\i
.endr
.endm
.macro M2T t
M2L C,\t
.endm
.macro L2T t
M2L A,\t
.endm
M2T 0;M2T 1
.macro CKM a,b,k,m,rd=x0
.if \k==0
J \a,\b,\rd
.rept (\m-1)
K \a,\b,\rd
.endr
.elseif \k==1
J \a,\b,\rd;.set _wi,1
.rept (\m-1)
.if (_wi&1)==1
K \a,\b,\rd
.else
P \a,\b,\rd
.endif
.set _wi,_wi+1
.endr
.elseif \k==2
J \a,\b,\rd;.set _wi,1
.rept (\m-1)
.if (_wi&1)==1
P \a,\b,\rd
.else
K \a,\b,\rd
.endif
.set _wi,_wi+1
.endr
.elseif \k==3
J \a,\b,\rd
.rept (\m-1)
K3 \a,\b,\rd
.endr
.elseif \k==4
O \a,\b,\rd;.set _wi,1
.rept (\m-1)
.if (_wi&1)==1
K \a,\b,\rd
.else
P \a,\b,\rd
.endif
.set _wi,_wi+1
.endr
.elseif \k==5
O \a,\b,\rd
.rept (\m-1)
K3 \a,\b,\rd
.endr
.else
E2 \a,\b,\rd
.rept (\m-1)
K3 \a,\b,\rd
.endr
.endif
.endm
.macro M k,m
.align 2
.Lsg_\k\()_0_\m: CKM x2,x5,\k,\m;TLO
.align 2
.Lsg_\k\()_1_\m: CKM x6,x7,\k,\m;TL0
.align 2
.Lsg_\k\()_2_\m: CKM x2,x5,\k,\m;TL1
.endm
.macro SGK k
M \k,1;M \k,2;M \k,3;M \k,4;M \k,5;M \k,6;M \k,7;M \k,8
M \k,9;M \k,10;M \k,11;M \k,12;M \k,13;M \k,14;M \k,15;M \k,16
.endm
SGK 0;SGK 1;SGK 2;SGK 3;SGK 4;SGK 5;SGK 6
.macro FT1 k,t,m
.align 2
.Lf3_\k\()_\t\()_\m: CKM x6,x7,\k,\m
.Lf2_\k\()_\t\()_\m: CKM x4,x5,\k,\m;CKM x2,x3,\k,\m;TL\t
.endm
.macro FTKT k,t
FT1 \k,\t,2;FT1 \k,\t,3;FT1 \k,\t,4;FT1 \k,\t,5;FT1 \k,\t,6;FT1 \k,\t,7;FT1 \k,\t,8;FT1 \k,\t,9
FT1 \k,\t,10;FT1 \k,\t,11;FT1 \k,\t,12;FT1 \k,\t,13;FT1 \k,\t,14;FT1 \k,\t,15;FT1 \k,\t,16
.endm
.macro FTK k
FTKT \k,0;FTKT \k,1
.endm
FTK 0;FTK 1;FTK 2;FTK 3;FTK 4;FTK 5;FTK 6
.align 2
.Lsp0: TLO
.align 2
.Lsp1: TL0
.align 2
.Lsp2: br x29
.Lpn: mov x0,#0;ret
.align 4
.globl w15_get_pair2_ptr
.type w15_get_pair2_ptr,%function
w15_get_pair2_ptr:
cmp x0,#1;b.hi .Lpn;cmp x1,#59;b.hi .Lpn;cmp x2,#59;b.hi .Lpn
adr x4,.Ltp2;mov x5,#3600;mov x6,#60;mul x0,x0,x5;madd x0,x1,x6,x0;add x0,x0,x2
ldrsw x0,[x4,x0,lsl #2];add x0,x4,x0;ret
.size w15_get_pair2_ptr,.-w15_get_pair2_ptr
.align 4
.globl w15_get_ft_ptr
.type w15_get_ft_ptr,%function
w15_get_ft_ptr:
cmp x0,#6;b.hi .Lpn;cmp x1,#1;b.hi .Lpn;cmp x2,#1;b.hi .Lpn;sub x3,x3,#2;cmp x3,#14;b.hi .Lpn
adr x4,.Ltf2;adr x5,.Ltf3;cmp x1,#0;csel x4,x4,x5,eq
mov x5,#30;mov x6,#15;mul x0,x0,x5;madd x0,x2,x6,x0;add x0,x0,x3
ldrsw x0,[x4,x0,lsl #2];add x0,x4,x0;ret
.size w15_get_ft_ptr,.-w15_get_ft_ptr
.align 4
.globl w15_get_sng_ptr
.type w15_get_sng_ptr,%function
w15_get_sng_ptr:
cmp x0,#6;b.hi .Lpn;cmp x1,#2;b.hi .Lpn;sub x2,x2,#1;cmp x2,#15;b.hi .Lpn
adr x4,.Ltsg;mov x5,#48;mul x0,x0,x5;add x0,x0,x1,lsl #4;add x0,x0,x2
ldrsw x0,[x4,x0,lsl #2];add x0,x4,x0;ret
.size w15_get_sng_ptr,.-w15_get_sng_ptr
.align 4
.globl w15_get_special_ptr
.type w15_get_special_ptr,%function
w15_get_special_ptr:
cmp x0,#2;b.hi .Lpn;adr x4,.Ltsp;ldrsw x0,[x4,x0,lsl #2];add x0,x4,x0;ret
.size w15_get_special_ptr,.-w15_get_special_ptr
.macro H t,a,p0,p1,p2,p3
.long .Lp\t\()_\a\()_\p0-.Ltp2;.long .Lp\t\()_\a\()_\p1-.Ltp2;.long .Lp\t\()_\a\()_\p2-.Ltp2;.long .Lp\t\()_\a\()_\p3-.Ltp2
.endm
.macro A t,a
H \t,\a,0,1,2,3
H \t,\a,4,5,6,7
H \t,\a,8,9,10,11
H \t,\a,12,13,14,15
H \t,\a,16,17,18,19
H \t,\a,20,21,22,23
H \t,\a,24,25,26,27
H \t,\a,28,29,30,31
H \t,\a,32,33,34,35
H \t,\a,36,37,38,39
H \t,\a,40,41,42,43
H \t,\a,44,45,46,47
H \t,\a,48,49,50,51
H \t,\a,52,53,54,55
H \t,\a,56,57,58,59
.endm
.align 2
.Ltp2:
L2T 0;L2T 1
.macro LS1 k,t
.irp i,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16
.long .Lsg_\k\()_\t\()_\i-.Ltsg
.endr
.endm
.macro LSK k
LS1 \k,0;LS1 \k,1;LS1 \k,2
.endm
.align 2
.Ltsg: LSK 0;LSK 1;LSK 2;LSK 3;LSK 4;LSK 5;LSK 6
.macro LF1 p,b,k,t
.irp i,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16
.long \p\()_\k\()_\t\()_\i-\b
.endr
.endm
.macro LFK p,b,k
LF1 \p,\b,\k,0;LF1 \p,\b,\k,1
.endm
.macro LFA p,b
LFK \p,\b,0;LFK \p,\b,1;LFK \p,\b,2;LFK \p,\b,3;LFK \p,\b,4;LFK \p,\b,5;LFK \p,\b,6
.endm
.align 2
.Ltf2: LFA .Lf2,.Ltf2
.align 2
.Ltf3: LFA .Lf3,.Ltf3
.align 2
.Ltsp: .long .Lsp0-.Ltsp;.long .Lsp1-.Ltsp;.long .Lsp2-.Ltsp
.align 4
.globl w15_polx_init_x17_ring
.type w15_polx_init_x17_ring,%function
w15_polx_init_x17_ring:
ldr x9,[sp,#0]
cbz x0,.Lrib;cbz x1,.Lrib;cbz x2,.Lrib;cbz x3,.Lrib;cbz x4,.Lrib;cbz x5,.Lrib;cbz x6,.Lrib;cbz x7,.Lrib;cbz x9,.Lrib
stp x29,x30,[sp,#-64]!;stp x19,x20,[sp,#16];stp x21,x22,[sp,#32];stp x23,x24,[sp,#48]
sub sp,sp,#2208
mov x19,#0;add x24,sp,#736
.Lrip1:
ldrb w10,[x3,x19];ldrh w11,[x4,x19,lsl #1];ldrb w12,[x3,x11];ldrh w11,[x4,x11,lsl #1];ldrb w13,[x3,x11]
orr w10,w10,w12,lsl #1;orr w10,w10,w13,lsl #2;strb w10,[sp,x19]
add x19,x19,#1;cmp x19,#729;b.lt .Lrip1
mov x19,#0
.Lrip2:
ldrb w10,[sp,x19];ldrh w11,[x5,x19,lsl #1];ldrb w12,[sp,x11];ldrh w11,[x5,x11,lsl #1];ldrb w13,[sp,x11]
orr w10,w10,w12,lsl #3;orr w10,w10,w13,lsl #6;strh w10,[x24,x19,lsl #1]
add x19,x19,#1;cmp x19,#729;b.lt .Lrip2
mov x19,#0
.Lrip3:
ldrh w10,[x24,x19,lsl #1];ldrh w11,[x6,x19,lsl #1];ldrh w12,[x24,x11,lsl #1];ldrh w11,[x6,x11,lsl #1];ldrh w13,[x24,x11,lsl #1]
orr w10,w10,w12,lsl #9;orr w10,w10,w13,lsl #18
ldr w20,[x0,x10,lsl #2];cmn w20,#1;b.eq .Lris
madd x21,x20,x2,x1
ldrh w22,[x7,x19,lsl #1];add x22,x9,x22,lsl #4
add x23,x9,x19,lsl #4;stp x21,x22,[x23]
add x19,x19,#1;cmp x19,#729;b.lt .Lrip3
mov x0,#0;add sp,sp,#2208
ldp x23,x24,[sp,#48];ldp x21,x22,[sp,#32];ldp x19,x20,[sp,#16];ldp x29,x30,[sp],#64;ret
.Lris:
mov x0,#-1;add sp,sp,#2208
ldp x23,x24,[sp,#48];ldp x21,x22,[sp,#32];ldp x19,x20,[sp,#16];ldp x29,x30,[sp],#64;ret
.Lrib: mov x0,#-1;ret
.size w15_polx_init_x17_ring,.-w15_polx_init_x17_ring
.align 4
.globl w15_get_tri3_ptr
.type w15_get_tri3_ptr,%function
w15_get_tri3_ptr:
cmp x0,#2;b.hi .Lpn_t3;b.eq .Lt3_m12
cmp x1,#59;b.hi .Lpn_t3
adr x4,.Ltb_max16;ldrb w5,[x4,x1];cmp x2,x5;b.hi .Lpn_t3
ldrb w6,[x4,x2];cmp x5,x6;csel x5,x5,x6,lo;cmp x3,x5;b.hi .Lpn_t3
adr x4,.Lts_id16;ldrb w5,[x4,x1];mov x6,#60;madd x5,x5,x6,x2
adr x4,.Lts_off16;ldrh w5,[x4,x5,lsl #1]
adr x4,.Ltr_base16;ldrh w6,[x4,x1,lsl #1];add x5,x5,x6
mov x6,#58752;madd x0,x0,x6,x5;add x0,x0,x3
adr x4,.Ltt3;ldrsw x1,[x4,x0,lsl #2];add x0,x4,x1;ret
.Lt3_m12:
cmp x1,#43;b.hi .Lpn_t3
adr x4,.Ltb_max16;mov x7,#43
ldrb w5,[x4,x1];cmp x5,x7;csel x5,x5,x7,lo;cmp x2,x5;b.hi .Lpn_t3
ldrb w6,[x4,x2];cmp x5,x6;csel x5,x5,x6,lo;cmp x3,x5;b.hi .Lpn_t3
adr x4,.Lts_id16;ldrb w5,[x4,x1];mov x7,#9;cmp x5,x7;csel x5,x5,x7,lo
mov x6,#60;madd x5,x5,x6,x2;adr x4,.Lts_off16;ldrh w5,[x4,x5,lsl #1]
adr x4,.Ltr_base12;ldrh w6,[x4,x1,lsl #1];add x5,x5,x6
mov x6,#51968;movk x6,#1,lsl #16;add x0,x6,x5;add x0,x0,x3
adr x4,.Ltt3;ldrsw x1,[x4,x0,lsl #2];add x0,x4,x1;ret
.Lpn_t3: mov x0,#0;ret
.size w15_get_tri3_ptr,.-w15_get_tri3_ptr
.align 2
.Ltb_max16:
.byte 59,7,7,11,7,11,7,15,11,15,11,19,15,15,19,23,19,23,19,27,23,27,23,31
.byte 27,27,31,35,31,35,31,39,35,39,35,43,39,39,43,47,43,47,43,51,47,51,47,55
.byte 51,51,55,59,55,59,55,59,59,59,59,59
.align 2
.Lts_id16:
.byte 13,0,0,1,0,1,0,2,1,2,1,3,2,2,3,4,3,4,3,5,4,5,4,6
.byte 5,5,6,7,6,7,6,8,7,8,7,9,8,8,9,10,9,10,9,11,10,11,10,12
.byte 11,11,12,13,12,13,12,13,13,13,13,13
.align 2
.Ltr_base16:
.short 0,2144,2208,2272,2400,2464,2592,2656,2864,2992,3200,3328,3632,3840,4048,4352,4768,5072,5488,5792,6336,6752,7296,7712
.short 8400,8944,9488,10176,11024,11712,12560,13248,14272,15120,16144,16992,18208,19232,20256,21472,22896,24112,25536,26752,28400,29824,31472,32896
.short 34784,36432,38080,39968,42112,44000,46144,48032,50176,52320,54464,56608
.align 2
.Ltr_base12:
.short 0,1216,1280,1344,1472,1536,1664,1728,1936,2064,2272,2400,2704,2912,3120,3424,3840,4144,4560,4864,5408,5824,6368,6784
.short 7472,8016,8560,9248,10096,10784,11632,12320,13344,14192,15216,16064,17280,18304,19328,20544,21760,22976,24192,25408
.align 2
.Lts_off16:
.short 0,8,16,24,32,40,48,56;.zero 32
.zero 48
.zero 26;.short 12,20,28,40,48,60,68,80,92,104,116
.zero 48
.zero 48
.short 0,16,24,32,44,52,64,72,88,100,116,128,144,160,176,192;.zero 16
.zero 48
.zero 26;.short 20,28,36,48,56,68,76,92,104,120,132
.short 152,168,184,204,224,244,264,284;.zero 32
.zero 48
.short 0,24,32,40,52,60,72,80,96,108,124,136,156,172,188,208,232,252,276,296,320,344,368,392
.zero 48
.zero 26;.short 28,36,44,56,64,76,84,100,112,128,140
.short 160,176,192,212,236,256,280,300,328,352,380,404,432,460,488,516;.zero 16
.zero 48
.short 0,32,40,48,60,68,80,88,104,116,132,144,164,180,196,216,240,260,284,304,332,356,384,408
.short 440,468,496,528,560,592,624,656;.zero 32
.zero 26;.short 36,44,52,64,72,84,92,108,120,136,148
.short 168,184,200,220,244,264,288,308,336,360,388,412,444,472,500,532,568,600,636,668,704,740,776,812
.zero 48
.short 0,40,48,56,68,76,88,96,112,124,140,152,172,188,204,224,248,268,292,312,340,364,392,416
.short 448,476,504,536,572,604,640,672,712,748,788,824,864,904,944,984;.zero 16
.zero 26;.short 44,52,60,72,80,92,100,116,128,144,156
.short 176,192,208,228,252,272,296,316,344,368,396,420,452,480,508,540,576,608,644,676,716,752,792,828
.short 872,912,952,996,1040,1084,1128,1172;.zero 32
.short 0,48,56,64,76,84,96,104,120,132,148,160,180,196,212,232,256,276,300,320,348,372,400,424
.short 456,484,512,544,580,612,648,680,720,756,796,832,876,916,956,1000,1048,1092,1140,1184,1232,1280,1328,1376
.zero 26;.short 52,60,68,80,88,100,108,124,136,152,164
.short 184,200,216,236,260,280,304,324,352,376,404,428,460,488,516,548,584,616,652,684,724,760,800,836
.short 880,920,960,1004,1052,1096,1144,1188,1240,1288,1340,1388,1440,1492,1544,1596;.zero 16
.short 0,56,64,72,84,92,104,112,128,140,156,168,188,204,220,240,264,284,308,328,356,380,408,432
.short 464,492,520,552,588,620,656,688,728,764,804,840,884,924,964,1008,1056,1100,1148,1192,1244,1292,1344,1392
.short 1448,1500,1552,1608,1664,1720,1776,1832,0,0,0,0,0,60,68,76,88,96,108,116,132,144,160,172
.short 192,208,224,244,268,288,312,332,360,384,412,436,468,496,524,556,592,624,660,692,732,768,808,844
.short 888,928,968,1012,1060,1104,1152,1196,1248,1296,1348,1396,1452,1504,1556,1612,1672,1728,1788,1844,1904,1964,2024,2084
.macro L t,a,c,p0,p1,p2,p3
.long .Lt\t\()_\a\()_\c\()_\p0-.Ltt3;.long .Lt\t\()_\a\()_\c\()_\p1-.Ltt3;.long .Lt\t\()_\a\()_\c\()_\p2-.Ltt3;.long .Lt\t\()_\a\()_\c\()_\p3-.Ltt3
.endm
.macro Y0 t,a,c
L \t,\a,\c,0,1,2,3;L \t,\a,\c,4,5,6,7;L \t,\a,\c,8,9,10,11;L \t,\a,\c,12,13,14,15
.endm
.macro Y1 t,a,c
L \t,\a,\c,16,17,18,19;L \t,\a,\c,20,21,22,23;L \t,\a,\c,24,25,26,27;L \t,\a,\c,28,29,30,31
.endm
.macro Y2 t,a,c
L \t,\a,\c,32,33,34,35;L \t,\a,\c,36,37,38,39;L \t,\a,\c,40,41,42,43;L \t,\a,\c,44,45,46,47
.endm
.macro F8 t,a,c
L \t,\a,\c,0,1,2,3;L \t,\a,\c,4,5,6,7
.endm
.macro F12 t,a,c
L \t,\a,\c,0,1,2,3;L \t,\a,\c,4,5,6,7;L \t,\a,\c,8,9,10,11
.endm
.macro F16 t,a,c
Y0 \t,\a,\c
.endm
.macro F20 t,a,c
Y0 \t,\a,\c;L \t,\a,\c,16,17,18,19
.endm
.macro F24 t,a,c
Y0 \t,\a,\c;L \t,\a,\c,16,17,18,19;L \t,\a,\c,20,21,22,23
.endm
.macro F28 t,a,c
Y0 \t,\a,\c;L \t,\a,\c,16,17,18,19;L \t,\a,\c,20,21,22,23;L \t,\a,\c,24,25,26,27
.endm
.macro F32 t,a,c
Y0 \t,\a,\c;Y1 \t,\a,\c
.endm
.macro F36 t,a,c
Y0 \t,\a,\c;Y1 \t,\a,\c;L \t,\a,\c,32,33,34,35
.endm
.macro F40 t,a,c
Y0 \t,\a,\c;Y1 \t,\a,\c;L \t,\a,\c,32,33,34,35;L \t,\a,\c,36,37,38,39
.endm
.macro F44 t,a,c
Y0 \t,\a,\c;Y1 \t,\a,\c;L \t,\a,\c,32,33,34,35;L \t,\a,\c,36,37,38,39;L \t,\a,\c,40,41,42,43
.endm
.macro F48 t,a,c
Y0 \t,\a,\c;Y1 \t,\a,\c;Y2 \t,\a,\c
.endm
.macro F52 t,a,c
Y0 \t,\a,\c;Y1 \t,\a,\c;Y2 \t,\a,\c;L \t,\a,\c,48,49,50,51
.endm
.macro F56 t,a,c
Y0 \t,\a,\c;Y1 \t,\a,\c;Y2 \t,\a,\c;L \t,\a,\c,48,49,50,51;L \t,\a,\c,52,53,54,55
.endm
.macro F60 t,a,c
Y0 \t,\a,\c;Y1 \t,\a,\c;Y2 \t,\a,\c;L \t,\a,\c,48,49,50,51;L \t,\a,\c,52,53,54,55;L \t,\a,\c,56,57,58,59
.endm
.macro W1 t,a
F8 \t,\a,1;F8 \t,\a,2;F12 \t,\a,3;F8 \t,\a,4;F12 \t,\a,5;F8 \t,\a,6
.endm
.macro W2 t,a
F16 \t,\a,7;F12 \t,\a,8;F16 \t,\a,9;F12 \t,\a,10
.endm
.macro W3 t,a
F20 \t,\a,11;F16 \t,\a,12;F16 \t,\a,13;F20 \t,\a,14
.endm
.macro W4 t,a
F24 \t,\a,15;F20 \t,\a,16;F24 \t,\a,17;F20 \t,\a,18
.endm
.macro W5 t,a
F28 \t,\a,19;F24 \t,\a,20;F28 \t,\a,21;F24 \t,\a,22
.endm
.macro W6 t,a
F32 \t,\a,23;F28 \t,\a,24;F28 \t,\a,25;F32 \t,\a,26
.endm
.macro W7 t,a
F36 \t,\a,27;F32 \t,\a,28;F36 \t,\a,29;F32 \t,\a,30
.endm
.macro W8 t,a
F40 \t,\a,31;F36 \t,\a,32;F40 \t,\a,33;F36 \t,\a,34
.endm
.macro W9 t,a
F44 \t,\a,35;F40 \t,\a,36;F40 \t,\a,37;F44 \t,\a,38
.endm
.macro W10 t,a
F48 \t,\a,39;F44 \t,\a,40;F48 \t,\a,41;F44 \t,\a,42
.endm
.macro W11 t,a
F52 \t,\a,43;F48 \t,\a,44;F52 \t,\a,45;F48 \t,\a,46
.endm
.macro W12 t,a
F56 \t,\a,47;F52 \t,\a,48;F52 \t,\a,49;F56 \t,\a,50
.endm
.macro Z4 t,p
W1 \t,\p;W2 \t,\p;W3 \t,\p;W4 \t,\p
.endm
.macro Z8 t,p
W1 \t,\p;W2 \t,\p;W3 \t,\p;W4 \t,\p;W5 \t,\p;W6 \t,\p;W7 \t,\p;W8 \t,\p
.endm
.macro Z12 t,p
W1 \t,\p;W2 \t,\p;W3 \t,\p;W4 \t,\p;W5 \t,\p;W6 \t,\p;W7 \t,\p;W8 \t,\p;W9 \t,\p;W10 \t,\p;W11 \t,\p;W12 \t,\p
.endm
.macro I7 t,a
F8 \t,\a,0;F8 \t,\a,1;F8 \t,\a,2;F8 \t,\a,3;F8 \t,\a,4;F8 \t,\a,5;F8 \t,\a,6;F8 \t,\a,7
.endm
.macro I11 t,a
F12 \t,\a,0;W1 \t,\a;F12 \t,\a,7;F12 \t,\a,8;F12 \t,\a,9;F12 \t,\a,10;F12 \t,\a,11
.endm
.macro I15 t,a
F16 \t,\a,0;W1 \t,\a;W2 \t,\a;F16 \t,\a,11;F16 \t,\a,12;F16 \t,\a,13;F16 \t,\a,14;F16 \t,\a,15
.endm
.macro I19 t,a
F20 \t,\a,0;W1 \t,\a;W2 \t,\a;W3 \t,\a;F20 \t,\a,15;F20 \t,\a,16;F20 \t,\a,17;F20 \t,\a,18;F20 \t,\a,19
.endm
.macro I23 t,a
F24 \t,\a,0;Z4 \t,\a;F24 \t,\a,19;F24 \t,\a,20;F24 \t,\a,21;F24 \t,\a,22;F24 \t,\a,23
.endm
.macro I27 t,a
F28 \t,\a,0;Z4 \t,\a;W5 \t,\a;F28 \t,\a,23;F28 \t,\a,24;F28 \t,\a,25;F28 \t,\a,26;F28 \t,\a,27
.endm
.macro I31 t,a
F32 \t,\a,0;Z4 \t,\a;W5 \t,\a;W6 \t,\a;F32 \t,\a,27;F32 \t,\a,28;F32 \t,\a,29;F32 \t,\a,30;F32 \t,\a,31
.endm
.macro I35 t,a
F36 \t,\a,0;Z4 \t,\a;W5 \t,\a;W6 \t,\a;W7 \t,\a;F36 \t,\a,31;F36 \t,\a,32;F36 \t,\a,33;F36 \t,\a,34;F36 \t,\a,35
.endm
.macro I39 t,a
F40 \t,\a,0;Z8 \t,\a;F40 \t,\a,35;F40 \t,\a,36;F40 \t,\a,37;F40 \t,\a,38;F40 \t,\a,39
.endm
.macro I43 t,a
F44 \t,\a,0;Z8 \t,\a;W9 \t,\a;F44 \t,\a,39;F44 \t,\a,40;F44 \t,\a,41;F44 \t,\a,42;F44 \t,\a,43
.endm
.macro I47 t,a
F48 \t,\a,0;Z8 \t,\a;W9 \t,\a;W10 \t,\a;F48 \t,\a,43;F48 \t,\a,44;F48 \t,\a,45;F48 \t,\a,46;F48 \t,\a,47
.endm
.macro I51 t,a
F52 \t,\a,0;Z8 \t,\a;W9 \t,\a;W10 \t,\a;W11 \t,\a;F52 \t,\a,47;F52 \t,\a,48;F52 \t,\a,49;F52 \t,\a,50
F52 \t,\a,51
.endm
.macro I55 t,a
F56 \t,\a,0;Z12 \t,\a;F56 \t,\a,51;F56 \t,\a,52;F56 \t,\a,53
F56 \t,\a,54;F56 \t,\a,55
.endm
.macro I59 t,a
F60 \t,\a,0;Z12 \t,\a;F60 \t,\a,51;F56 \t,\a,52;F60 \t,\a,53
F56 \t,\a,54;F60 \t,\a,55;F60 \t,\a,56;F60 \t,\a,57;F60 \t,\a,58;F60 \t,\a,59
.endm
.macro L3T16 t
M316 I,\t
.endm
.macro L3T12 t
M312 I,\t
.endm
.align 4
.globl w20_get_tri3_ptr
.type w20_get_tri3_ptr,%function
w20_get_tri3_ptr:
cmp x0,#3;b.hi .Lp3;cmp x1,#59;b.hi .Lp3;adr x4,.Ltb_max16;ldrb w5,[x4,x1];cmp x2,x5;b.hi .Lp3
ldrb w6,[x4,x2];cmp x5,x6;csel x5,x5,x6,lo;cmp x3,x5;b.hi .Lp3;adr x4,.Lts_id16;ldrb w5,[x4,x1]
mov x6,#60;madd x5,x5,x6,x2;adr x4,.Lts_off16;ldrh w5,[x4,x5,lsl #1];adr x4,.Ltr_base16;ldrh w6,[x4,x1,lsl #1]
add x5,x5,x6;mov x6,#58752;madd x0,x0,x6,x5;add x0,x0,x3;adr x4,.Lwtt3;ldrsw x1,[x4,x0,lsl #2];add x0,x4,x1;ret
.Lp3: mov x0,#0;ret
.size w20_get_tri3_ptr,.-w20_get_tri3_ptr
.align 2
.Ltt3:
L3T16 0;L3T16 1;L3T12 2
.purgem L
.macro L t,a,c,p0,p1,p2,p3
.long .LW\t\()_\a\()_\c\()_\p0-.Lwtt3;.long .LW\t\()_\a\()_\c\()_\p1-.Lwtt3;.long .LW\t\()_\a\()_\c\()_\p2-.Lwtt3;.long .LW\t\()_\a\()_\c\()_\p3-.Lwtt3
.endm
.align 2
.Lwtt3: L3T16 0;L3T16 1;L3T16 2;L3T16 3
.align 4
.globl w19_get_quad4_ptr
.type w19_get_quad4_ptr,%function
w19_get_quad4_ptr:
cmp x0,#4;b.hi .Lpn_t4;cmp x1,#19;b.hi .Lpn_t4
adr x5,.Lq4_bmax;ldrb w6,[x5,x1];cmp x2,x6;b.hi .Lpn_t4
ldrb w7,[x5,x2];cmp x6,x7;csel x6,x6,x7,lo;cmp x3,x6;b.hi .Lpn_t4
ldrb w7,[x5,x3];cmp x6,x7;csel x6,x6,x7,lo;cmp x4,x6;b.hi .Lpn_t4
adr x5,.Lq4_sid;ldrb w6,[x5,x1];ldrb w7,[x5,x2];cmp x6,x7;csel x7,x6,x7,lo
mov x8,#20;madd x6,x6,x8,x2;madd x7,x7,x8,x3
adr x5,.Lq4_boff;ldrh w6,[x5,x6,lsl #1]
adr x5,.Lq4_coff;ldrh w7,[x5,x7,lsl #1];add x6,x6,x7
adr x5,.Lq4_abase;ldrh w7,[x5,x1,lsl #1];add x6,x6,x7;add x6,x6,x4
cmp x0,#4;b.eq .Lq4_m4
and x7,x0,#1;and x8,x0,#2;lsl x8,x8,#1;b .Lq4_lk
.Lq4_m4: mov x7,#2;mov x8,#0
.Lq4_lk:
mov x5,#49152;madd x6,x7,x5,x6
adr x5,.Ltt4;ldrsw x0,[x5,x6,lsl #2];add x0,x5,x0;sub x0,x0,x8;ret
.Lpn_t4: mov x0,#0;ret
.size w19_get_quad4_ptr,.-w19_get_quad4_ptr
.align 2
.Lq4_bmax:
.byte 19,7,7,11,7,11,7,15,11,15,11,19,15,15,19,19,19,19,19,19
.Lq4_sid:
.byte 3,0,0,1,0,1,0,2,1,2,1,3,2,2,3,3,3,3,3,3
.align 2
.Lq4_abase:
.short 0,4032,4544,5056,6336,6848,8128,8640,11072,12352,14784,16064,20096,22528,24960,28992,33024,37056,41088,45120
.align 2
.Lq4_boff:
.short 0,64,128,192,256,320,384,448;.zero 26;.short 128,192,256
.short 384,448,576,640,768,896,1024,1152;.zero 18;.short 208,272,336,464,528,656,720
.short 928,1056,1264,1392,1600,1808,2016,2224,0,0,0,0,0,304,368,432,560,624,752,816,1024,1152,1360,1488
.short 1792,2000,2208,2512,2816,3120,3424,3728
.align 2
.Lq4_coff:
.short 0,8,16,24,32,40,48,56;.zero 26;.short 12,20,28
.short 40,48,60,68,80,92,104,116;.zero 18;.short 16,24,32,44,52,64,72
.short 88,100,116,128,144,160,176,192,0,0,0,0,0,20,28,36,48,56,68,76,92,104,120,132
.short 152,168,184,204,224,244,264,284
.macro R4 t,a,c,e,p0,p1,p2,p3
.long .Lt4_\t\()_\a\()_\c\()_\e\()_\p0-.Ltt4;.long .Lt4_\t\()_\a\()_\c\()_\e\()_\p1-.Ltt4;.long .Lt4_\t\()_\a\()_\c\()_\e\()_\p2-.Ltt4;.long .Lt4_\t\()_\a\()_\c\()_\e\()_\p3-.Ltt4
.endm
.macro X4_8 t,a,c,e
R4 \t,\a,\c,\e,0,1,2,3;R4 \t,\a,\c,\e,4,5,6,7
.endm
.macro X4_12 t,a,c,e
R4 \t,\a,\c,\e,0,1,2,3;R4 \t,\a,\c,\e,4,5,6,7;R4 \t,\a,\c,\e,8,9,10,11
.endm
.macro X4_16 t,a,c,e
R4 \t,\a,\c,\e,0,1,2,3;R4 \t,\a,\c,\e,4,5,6,7;R4 \t,\a,\c,\e,8,9,10,11;R4 \t,\a,\c,\e,12,13,14,15
.endm
.macro X4_20 t,a,c,e
R4 \t,\a,\c,\e,0,1,2,3;R4 \t,\a,\c,\e,4,5,6,7;R4 \t,\a,\c,\e,8,9,10,11;R4 \t,\a,\c,\e,12,13,14,15;R4 \t,\a,\c,\e,16,17,18,19
.endm
.macro LC4_7 t,a,c
MC4_7 X4_,\t,\a,\c
.endm
.macro LC4_11 t,a,c
MC4_11 X4_,\t,\a,\c
.endm
.macro LC4_15 t,a,c
MC4_15 X4_,\t,\a,\c
.endm
.macro LC4_19 t,a,c
MC4_19 X4_,\t,\a,\c
.endm
.macro LB4_7 t,a
MB4_7 LC4_,\t,\a
.endm
.macro LB4_11 t,a
MB4_11 LC4_,\t,\a
.endm
.macro LB4_15 t,a
MB4_15 LC4_,\t,\a
.endm
.macro LB4_19 t,a
MB4_19 LC4_,\t,\a
.endm
.macro L4T t
LB4_19 \t,0;LB4_7 \t,1;LB4_7 \t,2;LB4_11 \t,3;LB4_7 \t,4;LB4_11 \t,5;LB4_7 \t,6;LB4_15 \t,7;LB4_11 \t,8;LB4_15 \t,9;LB4_11 \t,10;LB4_19 \t,11
LB4_15 \t,12;LB4_15 \t,13;LB4_19 \t,14;LB4_19 \t,15;LB4_19 \t,16;LB4_19 \t,17;LB4_19 \t,18;LB4_19 \t,19
.endm
.align 4
.globl w20_get_quad4_ptr
.type w20_get_quad4_ptr,%function
w20_get_quad4_ptr:
cmp x0,#1;b.hi .Lp4;cmp x1,#19;b.hi .Lp4;adr x5,.Lq4_bmax;ldrb w6,[x5,x1];cmp x2,x6;b.hi .Lp4
ldrb w7,[x5,x2];cmp x6,x7;csel x6,x6,x7,lo;cmp x3,x6;b.hi .Lp4;ldrb w7,[x5,x3];cmp x6,x7;csel x6,x6,x7,lo
cmp x4,x6;b.hi .Lp4;adr x5,.Lq4_sid;ldrb w6,[x5,x1];ldrb w7,[x5,x2];cmp x6,x7;csel x7,x6,x7,lo
mov x8,#20;madd x6,x6,x8,x2;madd x7,x7,x8,x3;adr x5,.Lq4_boff;ldrh w6,[x5,x6,lsl #1]
adr x5,.Lq4_coff;ldrh w7,[x5,x7,lsl #1];add x6,x6,x7;adr x5,.Lq4_abase;ldrh w7,[x5,x1,lsl #1]
add x6,x6,x7;add x6,x6,x4;mov x5,#49152;madd x6,x0,x5,x6;adr x5,.Lwtt4;ldrsw x0,[x5,x6,lsl #2];add x0,x5,x0;ret
.Lp4: mov x0,#0;ret
.size w20_get_quad4_ptr,.-w20_get_quad4_ptr
.align 2
.Ltt4:
L4T 0;L4T 1;L4T 2
.purgem R4
.macro R4 t,a,c,e,p0,p1,p2,p3
.long .LQ\t\()_\a\()_\c\()_\e\()_\p0-.Lwtt4;.long .LQ\t\()_\a\()_\c\()_\e\()_\p1-.Lwtt4;.long .LQ\t\()_\a\()_\c\()_\e\()_\p2-.Lwtt4;.long .LQ\t\()_\a\()_\c\()_\e\()_\p3-.Lwtt4
.endm
.align 2
.Lwtt4: L4T 0;L4T 1
.macro M0 c2,c1,c0
extr w3,w3,w11,#\c0;extr w3,w3,w10,#\c1;extr w3,w3,w8,#\c2
ldr x19,[x23,x3,lsl #3];ldp x9,x17,[x17];add x22,x24,x26;add x30,x25,x27
LD64 x19;ldr x0,[x9,x0,lsl #3];br x0
.endm
.macro CF_LEAF off,c2,c1,c0
ldp x2,x4,[x20,#\off];add x24,x24,x2;add x25,x25,x4
M0 \c2,\c1,\c0
.endm
.macro NP l1,l2,l3
cbz x2,\l1
stp x29,x30,[sp,#-128]!;stp x19,x20,[sp,#16];stp x21,x22,[sp,#32]
stp x23,x24,[sp,#48];stp x25,x26,[sp,#64];stp x27,x28,[sp,#80];stp x1,x2,[sp,#96]
mov x20,x0;mov x21,#8;ldr x23,[x20,#160];ldp x26,x27,[x20,#168];ldr w28,[x20,#0];adr x29,\l2
add x12,x26,x26,lsl #1;add x13,x27,x27,lsl #1;b \l3
.endm
.macro NB r=x8
ldp x4,x5,[x20,#184];ldr x6,[x20,#200]
asr x0,\r,#32;msub x10,x4,x0,x10;asr x1,x10,#32
msub x11,x5,x0,x11;msub x11,x6,x1,x11;asr x2,x11,#32
ldp x4,x5,[x20,#224];ldp x6,x7,[x20,#208]
madd x24,x0,x4,x24;madd x25,x0,x5,x25;madd x24,x1,x6,x24;madd x25,x1,x7,x25
madd x24,x2,x26,x24;madd x25,x2,x27,x25
.endm
.macro NC d,r=w8
ldr w0,[x20,#0];adds \r,\r,w0;b.cs .L\@1
ldp w1,w2,[x20,#8];adds w10,w10,w1;b.cs .L\@2
adds w11,w11,w2;b.cs .L\@3
ldp x2,x4,[x20,#32];b \d
.L\@3: ldp x2,x4,[x20,#48];b \d
.L\@2:
ldr w2,[x20,#24];adds w11,w11,w2;b.cs .L\@4
ldp x2,x4,[x20,#64];b \d
.L\@4: ldp x2,x4,[x20,#80];b \d
.L\@1:
ldp w1,w2,[x20,#16];adds w10,w10,w1;b.cs .L\@5
adds w11,w11,w2;b.cs .L\@6
ldp x2,x4,[x20,#96];b \d
.L\@6: ldp x2,x4,[x20,#112];b \d
.L\@5:
ldr w2,[x20,#28];adds w11,w11,w2;b.cs .L\@7
ldp x2,x4,[x20,#128];b \d
.L\@7: ldp x2,x4,[x20,#144]
\d:
add x24,x24,x2;add x25,x25,x4
.endm
.macro N s,b,c,c2,c1,c0,cr,nb
.align 4
.globl \s
.type \s,%function
\s: mov x2,#1;b .L\@e
.size \s,.-\s
.align 4
.globl \b
.type \b,%function
\b:
.L\@e:
NP .L\@m,.L\@M,.L\@o
.L\@U:
ldr w28,[x20,#0];adr x29,.L\@M
.L\@u:
ldp x1,x2,[sp,#96];subs x2,x2,#1;b.eq .L\@t;add x1,x1,#88;stp x1,x2,[sp,#96]
.L\@o:
ldp x0,x3,[x1,#0];cbz x0,.L\@u;str x0,[sp,#112]
ldp x16,x14,[x1,#16];subs x16,x3,x16;b.lt .L\@r
ldp x15,x8,[x1,#32];ldp x10,x11,[x1,#48];ldp x24,x25,[x1,#64];ldr x17,[x1,#80]
NB
cmp x16,x3;ccmp x14,#0,#8,le;b.lt .L\@g
tbnz x16,#37,.L\@g
lsr x3,x16,#(\cr-1)
M0 \c2,\c1,\c0
.L\@M:
ldr x0,[sp,#112];subs x0,x0,#1;b.eq .L\@u;str x0,[sp,#112]
subs x16,x16,x14;b.lt .L\@u
add x14,x14,x15
lsr x3,x16,#(\cr-1)
b .L\@C
.L\@g:
mov x28,x3;adr x29,.L\@n;b .L\@l
.L\@r:
cmp x14,#0;b.ge .L\@u;ldr x0,[sp,#112];cmp x0,#1;b.eq .L\@u
mov x28,x3
ldp x15,x8,[x1,#32];ldp x10,x11,[x1,#48];ldp x24,x25,[x1,#64];ldr x17,[x1,#80]
NB;adr x29,.L\@n
.L\@S:
ldr x17,[x17,#8]
.L\@n:
ldr x0,[sp,#112];subs x0,x0,#1;b.eq .L\@U;str x0,[sp,#112]
NC .L\@D
subs x16,x16,x14;add x14,x14,x15;b.lt .L\@X
.L\@l:
cmp x16,x28;csel x3,x28,x16,gt
tbnz x3,#37,.L\@H
lsr x3,x3,#(\cr-1);extr w3,w3,w11,#\c0;extr w3,w3,w10,#\c1;extr w3,w3,w8,#\c2
.L\@G:
ldr x19,[x23,x3,lsl #3];ldp x9,x17,[x17];add x22,x24,x26;add x30,x25,x27
LD64 x19;ldr x0,[x9,x0,lsl #3];br x0
.L\@H:
bic x3,x3,#(1<<37);lsr x3,x3,#(\cr+2)
extr w3,w3,w11,#\c0;extr w3,w3,w10,#\c1;extr w3,w3,w8,#\c2
orr x3,x3,#(1<<\nb);b .L\@G
.L\@X:
cmp x14,#0;b.lt .L\@S;b .L\@U
.L\@t:
ldp x27,x28,[sp,#80];ldp x25,x26,[sp,#64];ldp x23,x24,[sp,#48]
ldp x21,x22,[sp,#32];ldp x19,x20,[sp,#16];ldp x29,x30,[sp],#128
.L\@m: ret
.size \b,.-\b
.align 4
.globl \c
.type \c,%function
\c:
NP .L\@m,.L\@P,.L\@O
.L\@W:
ldr w28,[x20,#0];adr x29,.L\@P
.L\@Q:
ldp x1,x2,[sp,#96];subs x2,x2,#1;b.eq .L\@t;add x1,x1,#88;stp x1,x2,[sp,#96]
.L\@O:
ldr x3,[x1,#8];cmp x3,#0;b.lt .L\@Q
ldp x16,x14,[x1,#16];ldp x15,x8,[x1,#32];cmp x15,#0;b.le .L\@Q
subs x16,x3,x16;b.lt .L\@R
ldp x10,x11,[x1,#48];ldp x24,x25,[x1,#64];ldr x17,[x1,#80]
NB
add x0,x3,#(1<<23);tst x0,#-0x2000000000;b.ne .L\@Z
lsr x3,x16,#(\cr-1)
M0 \c2,\c1,\c0
.L\@P:
subs x16,x16,x14;b.lt .L\@Q
add x14,x14,x15
lsr x3,x16,#(\cr-1)
.L\@C:
adds w8,w8,w28;b.cs .L\@1
ldp w1,w2,[x20,#8];adds w10,w10,w1;b.cs .L\@2
adds w11,w11,w2;b.cs .L\@3
CF_LEAF 32,\c2,\c1,\c0
.L\@3:
CF_LEAF 48,\c2,\c1,\c0
.L\@2:
ldr w2,[x20,#24];adds w11,w11,w2;b.cs .L\@4
CF_LEAF 64,\c2,\c1,\c0
.L\@4:
CF_LEAF 80,\c2,\c1,\c0
.L\@1:
ldp w1,w2,[x20,#16];adds w10,w10,w1;b.cs .L\@5
adds w11,w11,w2;b.cs .L\@6
CF_LEAF 96,\c2,\c1,\c0
.L\@6:
CF_LEAF 112,\c2,\c1,\c0
.L\@5:
ldr w2,[x20,#28];adds w11,w11,w2;b.cs .L\@7
CF_LEAF 128,\c2,\c1,\c0
.L\@7:
CF_LEAF 144,\c2,\c1,\c0
.L\@Z:
mov x28,x3;adr x29,.L\@N;b .L\@l
.L\@R:
cmp x14,#0;b.ge .L\@Q
mov x28,x3
ldp x10,x11,[x1,#48];ldp x24,x25,[x1,#64];ldr x17,[x1,#80]
NB;adr x29,.L\@N
.L\@K:
ldr x17,[x17,#8]
.L\@N:
NC .L\@F
subs x16,x16,x14;add x14,x14,x15;b.lt .L\@Y
b .L\@l
.L\@Y:
cmp x14,#0;b.lt .L\@K;b .L\@W
.size \c,.-\c
.endm
N w15_pt_flat3l_l3loop_cf_256m,w15_pt_flat3l_l3loop_cf_batch_256m,w18_pt_flat3l_l3loop_pb_batch_256m,26,26,26,28,28
N w15_pt_flat3l_l3loop_cf_128m,w15_pt_flat3l_l3loop_cf_batch_128m,w18_pt_flat3l_l3loop_pb_batch_128m,26,26,27,28,27
N w15_pt_flat3l_l3loop_cf_64m,w15_pt_flat3l_l3loop_cf_batch_64m,w18_pt_flat3l_l3loop_pb_batch_64m,27,27,26,28,26
N w15_pt_flat3l_l3loop_cf_32m,w15_pt_flat3l_l3loop_cf_batch_32m,w18_pt_flat3l_l3loop_pb_batch_32m,26,27,27,29,25
N w15_pt_flat3l_l3loop_cf_16m,w15_pt_flat3l_l3loop_cf_batch_16m,w18_pt_flat3l_l3loop_pb_batch_16m,26,27,28,29,24
N w15_pt_flat3l_l3loop_cf_8m,w15_pt_flat3l_l3loop_cf_batch_8m,w18_pt_flat3l_l3loop_pb_batch_8m,27,27,28,29,23
N w15_pt_flat3l_l3loop_cf_4m,w15_pt_flat3l_l3loop_cf_batch_4m,w18_pt_flat3l_l3loop_pb_batch_4m,27,27,28,30,22
N w15_pt_flat3l_l3loop_cf_2m,w15_pt_flat3l_l3loop_cf_batch_2m,w18_pt_flat3l_l3loop_pb_batch_2m,27,28,28,30,21
N w15_pt_flat3l_l3loop_cf_1m,w15_pt_flat3l_l3loop_cf_batch_1m,w18_pt_flat3l_l3loop_pb_batch_1m,28,28,28,30,20
N w15_pt_flat3l_l3loop_cf_512k,w15_pt_flat3l_l3loop_cf_batch_512k,w18_pt_flat3l_l3loop_pb_batch_512k,28,28,28,31,19
N w15_pt_flat3l_l3loop_cf_256k,w15_pt_flat3l_l3loop_cf_batch_256k,w18_pt_flat3l_l3loop_pb_batch_256k,28,28,29,31,18
N w15_pt_flat3l_l3loop_cf_128k,w15_pt_flat3l_l3loop_cf_batch_128k,w18_pt_flat3l_l3loop_pb_batch_128k,28,29,29,31,17
N w15_pt_flat3l_l3loop_cf_64k,w15_pt_flat3l_l3loop_cf_batch_64k,w18_pt_flat3l_l3loop_pb_batch_64k,29,28,29,32,16
N w15_pt_flat3l_l3loop_cf_32k,w15_pt_flat3l_l3loop_cf_batch_32k,w18_pt_flat3l_l3loop_pb_batch_32k,29,29,29,32,15
N w15_pt_flat3l_l3loop_cf_16k,w15_pt_flat3l_l3loop_cf_batch_16k,w18_pt_flat3l_l3loop_pb_batch_16k,29,29,29,33,14
N w15_pt_flat3l_l3loop_cf_8k,w15_pt_flat3l_l3loop_cf_batch_8k,w18_pt_flat3l_l3loop_pb_batch_8k,29,29,30,33,13
.align 4
.macro Q
add x3,x3,#1;sub x10,x10,x12;sub x11,x11,x12;add x19,x19,x21;add x20,x20,x22
.endm
.macro R
subs x4,x4,#1;b.eq .Lus
.endm
.macro S
umulh x13,x6,x9;clz x14,x13;lsl x13,x13,x14;extr x13,x14,x13,#53;ldr x13,[x1,x13,lsl #3]
.endm
.macro T
asr x15,x15,#32;stp w3,w14,[x2],#48;stp x15,x6,[x2,#-40];stp x11,x19,[x2,#-24];str x20,[x2,#-8]
.endm
.globl w15_cf_init_ctx
.type w15_cf_init_ctx,%function
w15_cf_init_ctx:
stp x29,x30,[sp,#-80]!;stp x19,x20,[sp,#16];stp x21,x22,[sp,#32];stp x23,x24,[sp,#48];stp x25,x26,[sp,#64]
ldr x1,[x0,#240];neg x1,x1;mov w2,#2;stp w1,w2,[x0,#0];asr x19,x1,#32
ldr x20,[x0,#248];neg x20,x20;ldr x21,[x0,#256];neg x21,x21
ldr x22,[x0,#184];ldr x23,[x0,#192];ldr x24,[x0,#200];mov x25,#0
.Lc2:
add x2,x19,x25;msub x3,x2,x22,x20;add x4,x0,x25,lsl #3;str w3,[x4,#8];asr x5,x3,#32;mov x26,#0
.Lc1:
lsl x6,x25,#1;orr x6,x6,x26;add x7,x5,x26;msub x8,x2,x23,x21;msub x8,x7,x24,x8
cbnz x26,.Lc1_o1
add x9,x0,x25,lsl #3;str w8,[x9,#12];b .Lc1_st
.Lc1_o1:
add x9,x0,x25,lsl #2;str w8,[x9,#24]
.Lc1_st:
asr x9,x8,#32
ldp x10,x11,[x0,#264];ldp x12,x13,[x0,#224];madd x10,x2,x12,x10;madd x11,x2,x13,x11
ldp x12,x13,[x0,#208];madd x10,x7,x12,x10;madd x11,x7,x13,x11;ldp x12,x13,[x0,#168]
madd x14,x9,x12,x10;madd x15,x9,x13,x11;lsl x16,x6,#5;add x16,x0,x16;stp x14,x15,[x16,#32]
add x14,x14,x12;add x15,x15,x13;stp x14,x15,[x16,#48]
add x26,x26,#1;cmp x26,#2;b.lt .Lc1
add x25,x25,#1;cmp x25,#2;b.lt .Lc2
ldp x25,x26,[sp,#64];ldp x23,x24,[sp,#48];ldp x21,x22,[sp,#32];ldp x19,x20,[sp,#16];ldp x29,x30,[sp],#80;ret
.size w15_cf_init_ctx,.-w15_cf_init_ctx
.align 4
.globl w15_s2_upper_level_loop
.type w15_s2_upper_level_loop,%function
w15_s2_upper_level_loop: mov x3,x2;mov x2,x1;mov x1,#1;b .Lue
.size w15_s2_upper_level_loop,.-w15_s2_upper_level_loop
.align 4
.globl w15_s2_upper_level_loop_batch
.type w15_s2_upper_level_loop_batch,%function
w15_s2_upper_level_loop_batch:
.Lue:
cbz x1,.Luz
stp x19,x20,[sp,#-48]!;stp x21,x22,[sp,#16];stp x25,x26,[sp,#32]
mov x25,x0;mov x26,x1;mov x1,x2;mov x2,x3;mov x17,x3
.Luo:
ldr x4,[x25,#0];cbz x4,.Lus
ldp x3,x5,[x25,#8];ldp x6,x7,[x25,#24];subs x6,x5,x6;b.lt .Lur
ldp x8,x9,[x25,#40];ldp x10,x11,[x25,#56];ldr x12,[x25,#80];ldp x19,x20,[x25,#88];ldp x21,x22,[x25,#104]
.Lud0:
cmp x6,x5;b.gt .Lupp
cmp x7,#0;b.lt .Lul
.Lum:
S
sub x14,x10,x13;asr x14,x14,#32;add x15,x11,x13;cmp x14,x15,asr #32;b.gt .Lumn
T
.Lumn:
R
Q
subs x6,x6,x7;add x7,x7,x8;b.ge .Lum
.Lus:
add x25,x25,#120;subs x26,x26,#1;b.ne .Luo
sub x0,x2,x17;lsr x0,x0,#4;orr x1,xzr,#0x5555555555555555;neg x1,x1;umulh x0,x0,x1;lsr x0,x0,#1
ldp x25,x26,[sp,#32];ldp x21,x22,[sp,#16];ldp x19,x20,[sp],#48;ret
.Lul:
S
sub x14,x10,x13;asr x14,x14,#32;add x15,x11,x13;cmp x14,x15,asr #32;b.gt .Luln
T
.Luln:
R
Q
sub x6,x6,x7;adds x7,x7,x8;b.ge .Lud
cmp x6,x5;b.le .Lul
.Lupp:
umulh x13,x5,x9;clz x14,x13;lsl x13,x13,x14;extr x13,x14,x13,#53;ldr x13,[x1,x13,lsl #3]
.Lup:
sub x14,x10,x13;asr x14,x14,#32;add x15,x11,x13;cmp x14,x15,asr #32;b.gt .Lupn
asr x15,x15,#32;stp w3,w14,[x2],#48;stp x15,x5,[x2,#-40];stp x11,x19,[x2,#-24];str x20,[x2,#-8]
.Lupn:
R
Q
subs x6,x6,x7;add x7,x7,x8;cmp x6,x5;b.gt .Lup
cmp x6,#0;b.ge .Lum;b .Lus
.Lud:
cmp x6,x5;b.gt .Lupp;b .Lum
.Lur:
cmp x7,#0;b.ge .Lus;cmp x4,#1;b.eq .Lus
ldp x8,x9,[x25,#40];ldp x10,x11,[x25,#56];ldr x12,[x25,#80];ldp x19,x20,[x25,#88];ldp x21,x22,[x25,#104]
.Lurn:
R
Q
subs x6,x6,x7;add x7,x7,x8;b.ge .Lud0
cmp x7,#0;b.lt .Lurn;b .Lus
.Luz: mov x0,#0;ret
.size w15_s2_upper_level_loop_batch,.-w15_s2_upper_level_loop_batch
.align 4
.globl w18_s2_upper_level_loop_pb_batch
.type w18_s2_upper_level_loop_pb_batch,%function
w18_s2_upper_level_loop_pb_batch:
cbz x1,.Lpuz
stp x19,x20,[sp,#-48]!;stp x21,x22,[sp,#16];stp x25,x26,[sp,#32]
mov x25,x0;mov x26,x1;mov x1,x2;mov x2,x3;mov x17,x3
.Lpuo:
ldp x3,x5,[x25,#8];cmp x5,#0;b.lt .Lpus
ldp x6,x7,[x25,#24];ldp x8,x9,[x25,#40];cmp x8,#0;b.le .Lpus
subs x6,x5,x6;b.lt .Lpur
ldp x10,x11,[x25,#56];ldr x12,[x25,#80];ldp x19,x20,[x25,#88];ldp x21,x22,[x25,#104]
add x0,x5,#(1<<23);tst x0,#-0x4000000000;b.ne .Lpuc
.Lpum:
S
sub x14,x10,x13;asr x14,x14,#32;add x15,x11,x13;cmp x14,x15,asr #32;b.gt .Lpumn
T
.Lpumn:
Q
subs x6,x6,x7;add x7,x7,x8;b.ge .Lpum
.Lpus:
add x25,x25,#120;subs x26,x26,#1;b.ne .Lpuo
sub x0,x2,x17;lsr x0,x0,#4;orr x1,xzr,#0x5555555555555555;neg x1,x1;umulh x0,x0,x1;lsr x0,x0,#1
ldp x25,x26,[sp,#32];ldp x21,x22,[sp,#16];ldp x19,x20,[sp],#48;ret
.Lpuc:
cmp x6,x5;csel x16,x5,x6,gt
umulh x13,x16,x9;clz x14,x13;lsl x13,x13,x14;extr x13,x14,x13,#53;ldr x13,[x1,x13,lsl #3]
sub x14,x10,x13;asr x14,x14,#32;add x15,x11,x13;cmp x14,x15,asr #32;b.gt .Lpucn
asr x15,x15,#32;stp w3,w14,[x2],#48;stp x15,x16,[x2,#-40];stp x11,x19,[x2,#-24];str x20,[x2,#-8]
.Lpucn:
Q
subs x6,x6,x7;add x7,x7,x8;b.ge .Lpuc;b .Lpus
.Lpur:
cmp x7,#0;b.ge .Lpus
ldp x10,x11,[x25,#56];ldr x12,[x25,#80];ldp x19,x20,[x25,#88];ldp x21,x22,[x25,#104]
.Lpurn:
Q
subs x6,x6,x7;add x7,x7,x8;b.ge .Lpur_go
cmp x7,#0;b.lt .Lpurn;b .Lpus
.Lpur_go:
add x0,x5,#(1<<23);tst x0,#-0x4000000000;b.ne .Lpuc;b .Lpum
.Lpuz: mov x0,#0;ret
.size w18_s2_upper_level_loop_pb_batch,.-w18_s2_upper_level_loop_pb_batch
.align 4
.globl w15_e8_owner_drain
.type w15_e8_owner_drain,%function
w15_e8_owner_drain:
cbz x1,.Ldd;mov x9,x0;mov w10,w2;mov x12,x1;lsr x11,x12,#9;cbz x11,.Ld8
.Ld64:
.rept 64
LD64 x9;add x9,x9,#64
staddb w10,[x0];staddb w10,[x1];staddb w10,[x2];staddb w10,[x3]
staddb w10,[x4];staddb w10,[x5];staddb w10,[x6];staddb w10,[x7]
.endr
subs x11,x11,#1;b.ne .Ld64
.Ld8:
ubfx x11,x12,#3,#6;cbz x11,.Ldt
.Ld8l:
LD64 x9;add x9,x9,#64
staddb w10,[x0];staddb w10,[x1];staddb w10,[x2];staddb w10,[x3]
staddb w10,[x4];staddb w10,[x5];staddb w10,[x6];staddb w10,[x7]
subs x11,x11,#1;b.ne .Ld8l
.Ldt:
and x11,x12,#7;cbz x11,.Ldd
.Ldt1: ldr x0,[x9],#8;staddb w10,[x0];subs x11,x11,#1;b.ne .Ldt1
.Ldd: ret
.size w15_e8_owner_drain,.-w15_e8_owner_drain
.macro ZL p
ld64b x0,[\p]
.endm
.macro EC
ld64b x2,[x0];ldr x1,[x19,x2,lsl #3];br x1
.endm
.macro OC
ld64b x0,[x9];ldr x8,[x19,x1,lsl #3];br x8
.endm
.macro US
add x2,x2,#1;sub x10,x10,x12;sub x4,x4,x12;add x5,x5,x21;add x6,x6,x22;subs x3,x3,x14;add x14,x14,x8
.endm
.macro UL r
umulh x13,\r,x9;clz x15,x13;lsl x13,x13,x15;extr x13,x15,x13,#53;ldr x13,[x20,x13,lsl #3]
sub x0,x10,x13;asr x0,x0,#32;add x1,x4,x13;asr x1,x1,#32;cmp x0,x1
.endm
.macro FN s
.align 4
.globl \s
.type \s,%function
\s:
.endm
FN w20_s2_upper_level_loop_pb_batch
cbz x0,.Lz;cbz x1,.Lz;cbz x2,.Lz;cbz x3,.Lz
stp x19,x20,[sp,#-64]!;stp x21,x22,[sp,#16];stp x24,x25,[sp,#32];stp x26,x27,[sp,#48]
mov x25,x0;mov x26,x1;mov x20,x2;mov x24,x3;mov x17,x3;mov x7,#0
.p2align 4
.Lo: ldp x2,x19,[x25,#8];cmp x19,#0;b.lt .Ls;ldp x3,x14,[x25,#24];ldp x8,x9,[x25,#40];cmp x8,#0;b.le .Ls
subs x3,x19,x3;b.lt .Lr;ldp x10,x4,[x25,#56];ldr x12,[x25,#80];ldp x5,x6,[x25,#88];ldp x21,x22,[x25,#104]
add x0,x19,#(1<<23);tst x0,#-0x4000000000;b.ne .Lc
.p2align 4
.Lm: UL x3;b.gt .Ln;st64b x0,[x24];add x24,x24,#64
.Ln: US;b.ge .Lm
.Ls: add x25,x25,#120;subs x26,x26,#1;b.ne .Lo;sub x0,x24,x17;lsr x0,x0,#6
ldp x26,x27,[sp,#48];ldp x24,x25,[sp,#32];ldp x21,x22,[sp,#16];ldp x19,x20,[sp],#64;ret
.Lc: cmp x3,x19;csel x16,x19,x3,gt;UL x16;b.gt .Lcn;mov x27,x3;mov x3,x16;st64b x0,[x24];mov x3,x27;add x24,x24,#64
.Lcn: US;b.ge .Lc;b .Ls
.Lr: cmp x14,#0;b.ge .Ls;ldp x10,x4,[x25,#56];ldr x12,[x25,#80];ldp x5,x6,[x25,#88];ldp x21,x22,[x25,#104]
.Lrn: US;b.ge .Lrg;cmp x14,#0;b.lt .Lrn;b .Ls
.Lrg: add x0,x19,#(1<<23);tst x0,#-0x4000000000;b.ne .Lc;b .Lm
.Lz: mov x0,#0;ret
.size w20_s2_upper_level_loop_pb_batch,.-w20_s2_upper_level_loop_pb_batch
.macro WE c2,c1,c0
extr w3,w3,w11,#\c0;extr w3,w3,w10,#\c1;extr w3,w3,w15,#\c2
ldr x9,[x23,x3,lsl #3];ldp x19,x17,[x17];add x22,x24,x26;add x30,x25,x27;ld64b x0,[x9];ldr x8,[x19,x1,lsl #3];br x8
.endm
.macro WC o,c2,c1,c0
ldp x2,x4,[x20,#\o];add x24,x24,x2;add x25,x25,x4;WE \c2,\c1,\c0
.endm
.macro WT p,c2,c1,c0,cr,nb
FN w20_pt_flat3l_l3loop_pp3i_pb_batch_\p
cbz x0,.LM\p;cbz x1,.LM\p;NP .LM\p,.LP\p,.LO\p
.LK\p: ldr w28,[x20,#0];adr x29,.LP\p
.LU\p: ldp x1,x2,[sp,#96];subs x2,x2,#1;b.eq .LT\p;add x1,x1,#88;stp x1,x2,[sp,#96]
.LO\p: ldr x3,[x1,#8];cmp x3,#0;b.lt .LU\p;ldp x16,x14,[x1,#16];ldp x0,x15,[x1,#32];cmp x0,#0;b.le .LU\p;str x0,[sp,#112]
subs x16,x3,x16;b.lt .LR\p;ldp x10,x11,[x1,#48];ldp x24,x25,[x1,#64];ldr x17,[x1,#80];NB x15
add x0,x3,#(1<<23);tst x0,#-0x2000000000;b.ne .LG\p;lsr x3,x16,#(\cr-1);WE \c2,\c1,\c0
.p2align 4
.LP\p: subs x16,x16,x14;b.lt .LU\p;ldr x0,[sp,#112];add x14,x14,x0;lsr x3,x16,#(\cr-1)
adds w15,w15,w28;b.cs .LC1\p;ldp w1,w2,[x20,#8];adds w10,w10,w1;b.cs .LC2\p;adds w11,w11,w2;b.cs .LC3\p;WC 32,\c2,\c1,\c0
.LC3\p: WC 48,\c2,\c1,\c0
.LC2\p: ldr w2,[x20,#24];adds w11,w11,w2;b.cs .LC4\p;WC 64,\c2,\c1,\c0
.LC4\p: WC 80,\c2,\c1,\c0
.LC1\p: ldp w1,w2,[x20,#16];adds w10,w10,w1;b.cs .LC5\p;adds w11,w11,w2;b.cs .LC6\p;WC 96,\c2,\c1,\c0
.LC6\p: WC 112,\c2,\c1,\c0
.LC5\p: ldr w2,[x20,#28];adds w11,w11,w2;b.cs .LC7\p;WC 128,\c2,\c1,\c0
.LC7\p: WC 144,\c2,\c1,\c0
.LG\p: mov x28,x3;adr x29,.LN\p;b .LL\p
.LR\p: cmp x14,#0;b.ge .LU\p;mov x28,x3;ldp x10,x11,[x1,#48];ldp x24,x25,[x1,#64];ldr x17,[x1,#80];NB x15;adr x29,.LN\p
.LS\p: ldr x17,[x17,#8]
.LN\p: NC .LD\p,w15
ldr x0,[sp,#112];subs x16,x16,x14;add x14,x14,x0;b.lt .LX\p
.LL\p: cmp x16,x28;csel x3,x28,x16,gt;tbnz x3,#37,.LH\p;lsr x3,x3,#(\cr-1);WE \c2,\c1,\c0
.LH\p: bic x3,x3,#(1<<37);lsr x3,x3,#(\cr+2);extr w3,w3,w11,#\c0;extr w3,w3,w10,#\c1;extr w3,w3,w15,#\c2;orr x3,x3,#(1<<\nb)
ldr x9,[x23,x3,lsl #3];ldp x19,x17,[x17];add x22,x24,x26;add x30,x25,x27;ld64b x0,[x9];ldr x8,[x19,x1,lsl #3];br x8
.LX\p: cmp x14,#0;b.lt .LS\p;b .LK\p
.LT\p: ldp x27,x28,[sp,#80];ldp x25,x26,[sp,#64];ldp x23,x24,[sp,#48];ldp x21,x22,[sp,#32];ldp x19,x20,[sp,#16];ldp x29,x30,[sp],#128
.LM\p: ret
.size w20_pt_flat3l_l3loop_pp3i_pb_batch_\p,.-w20_pt_flat3l_l3loop_pp3i_pb_batch_\p
.endm
WT 256m,26,26,26,28,28;WT 128m,26,26,27,28,27;WT 64m,27,27,26,28,26;WT 32m,26,27,27,29,25
WT 16m,26,27,28,29,24;WT 8m,27,27,28,29,23;WT 4m,27,27,28,30,22;WT 2m,27,28,28,30,21
WT 1m,28,28,28,30,20;WT 512k,28,28,28,31,19;WT 256k,28,28,29,31,18;WT 128k,28,29,29,31,17
WT 64k,29,28,29,32,16;WT 32k,29,29,29,32,15;WT 16k,29,29,29,33,14;WT 8k,29,29,30,33,13
FN w20_get_pair2_ptr
cmp x0,#3;b.hi .Lwn;cmp x1,#59;b.hi .Lwn;cmp x2,#59;b.hi .Lwn;adr x4,.Lwp2;mov x5,#3600;mov x6,#60
mul x0,x0,x5;madd x0,x1,x6,x0;add x0,x0,x2;ldrsw x0,[x4,x0,lsl #2];add x0,x4,x0;ret
.size w20_get_pair2_ptr,.-w20_get_pair2_ptr
FN w20_get_ft_ptr
cmp x0,#6;b.hi .Lwn;cmp x1,#1;b.hi .Lwn;cmp x2,#3;b.hi .Lwn;sub x3,x3,#2;cmp x3,#14;b.hi .Lwn
adr x4,.Lwf2;adr x5,.Lwf3;cmp x1,#0;csel x4,x4,x5,eq;mov x5,#60;mov x6,#15;mul x0,x0,x5;madd x0,x2,x6,x0;add x0,x0,x3
ldrsw x0,[x4,x0,lsl #2];add x0,x4,x0;ret
.size w20_get_ft_ptr,.-w20_get_ft_ptr
FN w20_get_sng_ptr
cmp x0,#6;b.hi .Lwn;cmp x1,#9;b.hi .Lwn;sub x2,x2,#1;cmp x2,#15;b.hi .Lwn
adr x4,.Lwsg;mov x5,#160;mul x0,x0,x5;add x0,x0,x1,lsl #4;add x0,x0,x2;ldrsw x0,[x4,x0,lsl #2];add x0,x4,x0;ret
.size w20_get_sng_ptr,.-w20_get_sng_ptr
FN w20_get_special_ptr
cmp x0,#5;b.hi .Lwn;adr x4,.Lwsp;ldrsw x0,[x4,x0,lsl #2];add x0,x4,x0;ret
.Lwn: mov x0,#0;ret
.size w20_get_special_ptr,.-w20_get_special_ptr
.purgem H
.macro H t,a,p0,p1,p2,p3
.long .LB\t\()_\a\()_\p0-.Lwp2;.long .LB\t\()_\a\()_\p1-.Lwp2;.long .LB\t\()_\a\()_\p2-.Lwp2;.long .LB\t\()_\a\()_\p3-.Lwp2
.endm
.align 2
.Lwp2: L2T 0;L2T 1;L2T 2;L2T 3
.align 2
.macro L4 k,t,a,b,c,d
.long .LG\k\()_\t\()_\a-.Lwsg;.long .LG\k\()_\t\()_\b-.Lwsg;.long .LG\k\()_\t\()_\c-.Lwsg;.long .LG\k\()_\t\()_\d-.Lwsg
.endm
.macro L1 k,t
L4 \k,\t,1,2,3,4;L4 \k,\t,5,6,7,8;L4 \k,\t,9,10,11,12;L4 \k,\t,13,14,15,16
.endm
.macro LK k
L1 \k,0;L1 \k,1;L1 \k,2;L1 \k,3;L1 \k,4;L1 \k,5;L1 \k,6;L1 \k,7;L1 \k,8;L1 \k,9
.endm
.Lwsg: LK 0;LK 1;LK 2;LK 3;LK 4;LK 5;LK 6
.macro WF p,b,k
LF1 \p,\b,\k,0;LF1 \p,\b,\k,1;LF1 \p,\b,\k,2;LF1 \p,\b,\k,3
.endm
.macro WA p,b
WF \p,\b,0;WF \p,\b,1;WF \p,\b,2;WF \p,\b,3;WF \p,\b,4;WF \p,\b,5;WF \p,\b,6
.endm
.align 2
.Lwf2: WA .LY2,.Lwf2
.align 2
.Lwf3: WA .LY3,.Lwf3
.align 2
.Lwsp:
.irp i,0,1,2,3,4,5
.long .LZ\i-.Lwsp
.endr
.align 2;.LZ0: ldr x1,[x19,x3,lsl #3];br x1
.align 2;.LZ1: EC
.align 2;.LZ2: br x29
.align 2;.LZ3: ldr x2,[x19,x4,lsl #3];br x2
.align 2;.LZ4: OC
.align 2;.LZ5: br x29
.macro SG k,m
.align 2;.LG\k\()_0_\m: CKM x2,x5,\k,\m,x1;ldr x1,[x19,x3,lsl #3];br x1
.align 2;.LG\k\()_1_\m: CKM x6,x7,\k,\m,x1;EC
.align 2;.LG\k\()_2_\m: CKM x6,x7,\k,\m,x1;br x29
.align 2;.LG\k\()_3_\m: CKM x2,x5,\k,\m,x1;EC
.align 2;.LG\k\()_4_\m: CKM x2,x5,\k,\m,x1;br x29
.align 2;.LG\k\()_5_\m: CKM x3,x5,\k,\m,x2;ldr x2,[x19,x4,lsl #3];br x2
.align 2;.LG\k\()_6_\m: CKM x7,x8,\k,\m,x2;OC
.align 2;.LG\k\()_7_\m: CKM x7,x8,\k,\m,x2;br x29
.align 2;.LG\k\()_8_\m: CKM x3,x5,\k,\m,x2;OC
.align 2;.LG\k\()_9_\m: CKM x3,x5,\k,\m,x2;br x29
.endm
.macro S4 k,a,b,c,d
SG \k,\a;SG \k,\b;SG \k,\c;SG \k,\d
.endm
.macro SK k
S4 \k,1,2,3,4;S4 \k,5,6,7,8;S4 \k,9,10,11,12;S4 \k,13,14,15,16
.endm
SK 0;SK 1;SK 2;SK 3;SK 4;SK 5;SK 6
.macro FT k,m
.align 2;.LY3_\k\()_0_\m: CKM x6,x7,\k,\m,x1;.LY2_\k\()_0_\m: CKM x4,x5,\k,\m,x1;CKM x2,x3,\k,\m,x1;EC
.align 2;.LY3_\k\()_1_\m: CKM x6,x7,\k,\m,x1;.LY2_\k\()_1_\m: CKM x4,x5,\k,\m,x1;CKM x2,x3,\k,\m,x1;br x29
.align 2;.LY3_\k\()_2_\m: CKM x7,x8,\k,\m,x2;.LY2_\k\()_2_\m: CKM x5,x6,\k,\m,x2;CKM x3,x4,\k,\m,x2;OC
.align 2;.LY3_\k\()_3_\m: CKM x7,x8,\k,\m,x2;.LY2_\k\()_3_\m: CKM x5,x6,\k,\m,x2;CKM x3,x4,\k,\m,x2;br x29
.endm
.macro FK k
FT \k,2;FT \k,3;FT \k,4;FT \k,5;FT \k,6;FT \k,7;FT \k,8;FT \k,9;FT \k,10;FT \k,11;FT \k,12;FT \k,13;FT \k,14;FT \k,15;FT \k,16
.endm
FK 0;FK 1;FK 2;FK 3;FK 4;FK 5;FK 6
.purgem M2
.macro M2 t,a,b
.align 2;.LB\t\()_\a\()_\b:
.if \t==0
P\a x2,x3,x1;P\b x4,x5,x1;EC
.elseif \t==1
P\a x2,x3,x1;P\b x4,x5,x1;br x29
.elseif \t==2
P\a x3,x4,x2;P\b x5,x6,x2;OC
.else
P\a x3,x4,x2;P\b x5,x6,x2;br x29
.endif
.endm
M2T 0;M2T 1;M2T 2;M2T 3
.purgem T3
.macro T3 t,a,c,e
.align 2;.LW\t\()_\a\()_\c\()_\e:
.if \t==0
P\a x2,x3,x1;P\c x4,x5,x1;P\e x6,x7,x1;EC
.elseif \t==1
P\a x2,x3,x1;P\c x4,x5,x1;P\e x6,x7,x1;br x29
.elseif \t==2
P\a x3,x4,x2;P\c x5,x6,x2;P\e x7,x8,x2;OC
.else
P\a x3,x4,x2;P\c x5,x6,x2;P\e x7,x8,x2;br x29
.endif
.endm
T3T16 0;T3T16 1;T3T16 2;T3T16 3
.purgem T4_0
.macro T4_0 a,c,e,g
.align 2;.LQ0_\a\()_\c\()_\e\()_\g: ldr x1,[x9,#64];P\a x0,x1,x9;P\c x2,x3,x9;P\e x4,x5,x9;P\g x6,x7,x9;br x29
.endm
.purgem T4_1
.macro T4_1 a,c,e,g
.align 2;.LQ1_\a\()_\c\()_\e\()_\g: ldr x2,[x0,#64];P\a x9,x2,x0;P\c x3,x4,x0;P\e x5,x6,x0;P\g x7,x8,x0;br x29
.endm
T4T 0;T4T 1
