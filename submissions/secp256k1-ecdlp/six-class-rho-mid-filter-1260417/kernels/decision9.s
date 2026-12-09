/* Exact canonical-index decision; layout optimized for 9 worst-case
 * ordinary AArch64 instructions. Inputs x17=F0, x18=F1, x20=F2,
 * x27=40 (one batch load). Scratch x21,x22; output x19=j.
 * Two RETs are test wrappers and not priced per arrival.
 */
.text
.globl _decision9
.p2align 2
_decision9:
    subs x21, x18, x17
    b.lo Lfirst1
    subs x22, x20, x17
    b.lo Lmin2_from0
Lmin0:
    cmp x21, #40
    ccmp x22, x27, #0, hi
    b.ls Lfallback
    mov x19, #0
    b Ldone
Lmin2_from0:
    neg x22, x22
    cmp x22, #40
    b.ls Lfallback
    mov x19, #2
    b Ldone
Lmin2_from1:
    neg x22, x22
    cmp x22, #40
    b.ls Lfallback
    mov x19, #2
    b Ldone
Lfirst1:
    subs x22, x20, x18
    b.lo Lmin2_from1
Lmin1:
    neg x21, x21
    cmp x21, #40
    ccmp x22, x27, #0, hi
    b.ls Lfallback
    mov x19, #1
Ldone:
    ret
Lfallback:
    ret
