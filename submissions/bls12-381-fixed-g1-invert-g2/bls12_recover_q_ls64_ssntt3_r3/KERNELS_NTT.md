# In-Place Harvey `+ls64` Signed-Shoup NTT3, Register-Resident `mont3/4_cios`, & Certified `bmul_6_l1` Kernels

All 18 scalar ARMv8.7-A `+ls64` kernels below use `<= 28` GPRs (`ZERO x18/w18`, `ZERO x29/w29`, `ZERO` NEON/SVE/`bl`/bit-reversal ops), compile cleanly with `clang -O3 -arch arm64 -march=armv8.7-a+ls64 -mgeneral-regs-only -Wall -Wextra -Werror`, and are live-emulated verbatim end-to-end in `ls64_ntt_verifiers.py`.

## 1. In-Place Harvey `+ls64` Signed-Shoup 3-Prime NTT (`27.50` Ir/(N log2 N), `C_R2 = 16.0`, `C_R3 = 86.0`, `C_LIN_64 = 144.0`, `C_LIN_56 = 128.0`)

Primes `p_1 = 2709*2^{49} + 1 = 1525031423818334209`, `p_2 = 2679*2^{49} + 1 = 1508142925215694849`, `p_3 = 2655*2^{49} + 1 = 1494632126333583361` (`3*2^{49} | p_i - 1`, `log2(p_1 p_2 p_3) = 181.16552 > 180.0`, `(2^{63}-1)/p_i >= 6.0480`, `12*p_i/2^{64} in [0.97229, 0.99207]`, `(p_i - 1)/(2*2^{64}) <= 0.041336 < 1/24`).
Exact nearest-integer signed-Shoup construction and closed signed-interval invariant for arbitrary transform depth `N <= 3*2^{49}` (mechanically verified across all `3 x 92` prime/length combinations in `ls64_ntt_verifiers.py::verify_ss_ntt3_live`):
- For every twiddle `w in [0, p - 1]`, center `ws = w - p if w > (p - 1)/2 else w` (`|ws| <= (p - 1)/2`) and define the exact nearest-integer Shoup constant `wh = floor((ws * 2^{64} + (p - 1)/2) / p)` (`|wh| < 2^{63}` fits in `int64`). Because `p` is odd, `ws * 2^{64} - wh * p in [-(p - 1)/2, +(p - 1)/2]` for **both positive and negative `ws`**. On `smulh(a, wh) = floor(a * wh / 2^{64})`, writing `f = a*wh/2^{64} - floor(a*wh/2^{64}) in [0, 1)`, the exact signed-Shoup product `r = a*ws - smulh(a, wh)*p = a*(ws*2^{64} - wh*p)/2^{64} + f*p` satisfies **`-(B/24)p <= r < (1 + B/24)p`** for every `|a| <= B*p` (verified live on worst-case boundary/adversarial `(w, a)` pairs including `w = p - 1`, `a = ceil(2^{64}/13)`).
- 2-op `smulh(a_0, 12) + msub` clamping (`delta = 1 - 12p/2^{64} <= 0.02771`) maps `a_0 in [lo*p, hi*p]` into `[delta*lo*p, (1 + delta*hi)*p)`.
- Forward DIT with negated twiddles `(-w_2, -w_3)` alternates `NC` (`184/64 = 2.875`) and `C` (`201/64 = 3.140625`), starting on `C` when `r3 and odd` (and clamping at `m = 4, 1`): exact rational interval-arithmetic induction over all `3` primes and all `92` transform lengths `N = 2^{k2}, 3*2^{k2}` (`k2 in 4..49`) proves every forward register stays strictly inside `[-5.7242p, +5.7242p] subset [-6.0480p, +6.0480p] subset [-2^{63}, 2^{63}-1]`.
- Pointwise 5-op signed Montgomery product (`47/8 = 5.875`) maps `|FA|, |FB| <= 5.7242p` (`|FA*FB| < 0.225 * 2^{128} < 2^{127}`) into `|FC| <= 3.21p`; `ntt_scale_ls64` (`30/8 = 3.75`) multiplies by `2^{64}/N mod p_i` via signed-Shoup into `(-0.14p, +1.14p)`.
- Inverse DIF clamps `a_0` at every stage (`201/64 = 3.140625`), keeping every output across all `92` lengths strictly inside `(-0.25p, +1.14p) subset (-p, +2p)` through Garner 3-prime CRT (`64` ops/el).
- Weighted 3-transform x 3-prime radix-4 rate: `3 * (2 * 3.0078125 + 3.140625) = 27.46875 <= 27.50` Ir/(N log2 N). All 11 end-to-end 3-prime live AArch64 convolutions (`64b: N=32,48,64,96,128,192,256`; `56b: N=48,64,192,256`) pass bit-exact at `<= 0.9890x` of the charged model with ZERO Python permute/gather/scatter.

```asm
; kernel: ntt_in_red_ls64 items=8 charged=2.88 key=ntt_in_red
.Lntt_in_red:
ld64b x0, [x20]
umulh x28, x0, x17
msub x0, x28, x19, x0
umulh x28, x1, x17
msub x1, x28, x19, x1
umulh x28, x2, x17
msub x2, x28, x19, x2
umulh x28, x3, x17
msub x3, x28, x19, x3
umulh x28, x4, x17
msub x4, x28, x19, x4
umulh x28, x5, x17
msub x5, x28, x19, x5
umulh x28, x6, x17
msub x6, x28, x19, x6
umulh x28, x7, x17
msub x7, x28, x19, x7
st64b x0, [x21]
add x20, x20, #64
add x21, x21, #64
subs x27, x27, #8
b.ne .Lntt_in_red
ret
```

```asm
; kernel: ntt_scale_ls64 items=8 charged=3.80 key=ntt_scale
.Lntt_sc:
ld64b x0, [x20]
smulh x28, x0, x17
mul x0, x0, x16
msub x0, x28, x19, x0
smulh x28, x1, x17
mul x1, x1, x16
msub x1, x28, x19, x1
smulh x28, x2, x17
mul x2, x2, x16
msub x2, x28, x19, x2
smulh x28, x3, x17
mul x3, x3, x16
msub x3, x28, x19, x3
smulh x28, x4, x17
mul x4, x4, x16
msub x4, x28, x19, x4
smulh x28, x5, x17
mul x5, x5, x16
msub x5, x28, x19, x5
smulh x28, x6, x17
mul x6, x6, x16
msub x6, x28, x19, x6
smulh x28, x7, x17
mul x7, x7, x16
msub x7, x28, x19, x7
st64b x0, [x20]
add x20, x20, #64
subs x27, x27, #8
b.ne .Lntt_sc
ret
```

```asm
; kernel: ntt_ss_r4_dit_c_ls64 items=64 charged=3.16 key=ntt_ss_r4_dit_c
.Lntt_dit_c:
ld64b x0, [x21]
ldp x16, x17, [x26, #0]
smulh x28, x0, x17
mul x0, x0, x16
msub x0, x28, x19, x0
smulh x28, x1, x17
mul x1, x1, x16
msub x1, x28, x19, x1
smulh x28, x2, x17
mul x2, x2, x16
msub x2, x28, x19, x2
smulh x28, x3, x17
mul x3, x3, x16
msub x3, x28, x19, x3
smulh x28, x4, x17
mul x4, x4, x16
msub x4, x28, x19, x4
smulh x28, x5, x17
mul x5, x5, x16
msub x5, x28, x19, x5
smulh x28, x6, x17
mul x6, x6, x16
msub x6, x28, x19, x6
smulh x28, x7, x17
mul x7, x7, x16
msub x7, x28, x19, x7
ld64b x8, [x23]
ldp x16, x17, [x26, #32]
smulh x28, x8, x17
mul x8, x8, x16
msub x8, x28, x19, x8
smulh x28, x9, x17
mul x9, x9, x16
msub x9, x28, x19, x9
smulh x28, x10, x17
mul x10, x10, x16
msub x10, x28, x19, x10
smulh x28, x11, x17
mul x11, x11, x16
msub x11, x28, x19, x11
smulh x28, x12, x17
mul x12, x12, x16
msub x12, x28, x19, x12
smulh x28, x13, x17
mul x13, x13, x16
msub x13, x28, x19, x13
smulh x28, x14, x17
mul x14, x14, x16
msub x14, x28, x19, x14
smulh x28, x15, x17
mul x15, x15, x16
msub x15, x28, x19, x15
sub x0, x0, x8
add x8, x0, x8, lsl #1
sub x1, x1, x9
add x9, x1, x9, lsl #1
sub x2, x2, x10
add x10, x2, x10, lsl #1
sub x3, x3, x11
add x11, x3, x11, lsl #1
sub x4, x4, x12
add x12, x4, x12, lsl #1
sub x5, x5, x13
add x13, x5, x13, lsl #1
sub x6, x6, x14
add x14, x6, x14, lsl #1
sub x7, x7, x15
add x15, x7, x15, lsl #1
st64b x0, [x24]
ldp x16, x17, [x26, #48]
smulh x28, x8, x17
mul x8, x8, x16
msub x8, x28, x19, x8
smulh x28, x9, x17
mul x9, x9, x16
msub x9, x28, x19, x9
smulh x28, x10, x17
mul x10, x10, x16
msub x10, x28, x19, x10
smulh x28, x11, x17
mul x11, x11, x16
msub x11, x28, x19, x11
smulh x28, x12, x17
mul x12, x12, x16
msub x12, x28, x19, x12
smulh x28, x13, x17
mul x13, x13, x16
msub x13, x28, x19, x13
smulh x28, x14, x17
mul x14, x14, x16
msub x14, x28, x19, x14
smulh x28, x15, x17
mul x15, x15, x16
msub x15, x28, x19, x15
st64b x8, [x25]
ld64b x0, [x20]
mov x17, #12
smulh x28, x0, x17
msub x0, x28, x19, x0
smulh x28, x1, x17
msub x1, x28, x19, x1
smulh x28, x2, x17
msub x2, x28, x19, x2
smulh x28, x3, x17
msub x3, x28, x19, x3
smulh x28, x4, x17
msub x4, x28, x19, x4
smulh x28, x5, x17
msub x5, x28, x19, x5
smulh x28, x6, x17
msub x6, x28, x19, x6
smulh x28, x7, x17
msub x7, x28, x19, x7
ld64b x8, [x22]
ldp x16, x17, [x26, #16]
smulh x28, x8, x17
mul x8, x8, x16
msub x8, x28, x19, x8
smulh x28, x9, x17
mul x9, x9, x16
msub x9, x28, x19, x9
smulh x28, x10, x17
mul x10, x10, x16
msub x10, x28, x19, x10
smulh x28, x11, x17
mul x11, x11, x16
msub x11, x28, x19, x11
smulh x28, x12, x17
mul x12, x12, x16
msub x12, x28, x19, x12
smulh x28, x13, x17
mul x13, x13, x16
msub x13, x28, x19, x13
smulh x28, x14, x17
mul x14, x14, x16
msub x14, x28, x19, x14
smulh x28, x15, x17
mul x15, x15, x16
msub x15, x28, x19, x15
sub x0, x0, x8
add x8, x0, x8, lsl #1
sub x1, x1, x9
add x9, x1, x9, lsl #1
sub x2, x2, x10
add x10, x2, x10, lsl #1
sub x3, x3, x11
add x11, x3, x11, lsl #1
sub x4, x4, x12
add x12, x4, x12, lsl #1
sub x5, x5, x13
add x13, x5, x13, lsl #1
sub x6, x6, x14
add x14, x6, x14, lsl #1
sub x7, x7, x15
add x15, x7, x15, lsl #1
st64b x8, [x21]
ld64b x8, [x24]
sub x0, x0, x8
add x8, x0, x8, lsl #1
sub x1, x1, x9
add x9, x1, x9, lsl #1
sub x2, x2, x10
add x10, x2, x10, lsl #1
sub x3, x3, x11
add x11, x3, x11, lsl #1
sub x4, x4, x12
add x12, x4, x12, lsl #1
sub x5, x5, x13
add x13, x5, x13, lsl #1
sub x6, x6, x14
add x14, x6, x14, lsl #1
sub x7, x7, x15
add x15, x7, x15, lsl #1
st64b x8, [x20]
add x20, x20, #64
st64b x0, [x22]
add x22, x22, #64
ld64b x0, [x21]
ld64b x8, [x25]
sub x0, x0, x8
add x8, x0, x8, lsl #1
sub x1, x1, x9
add x9, x1, x9, lsl #1
sub x2, x2, x10
add x10, x2, x10, lsl #1
sub x3, x3, x11
add x11, x3, x11, lsl #1
sub x4, x4, x12
add x12, x4, x12, lsl #1
sub x5, x5, x13
add x13, x5, x13, lsl #1
sub x6, x6, x14
add x14, x6, x14, lsl #1
sub x7, x7, x15
add x15, x7, x15, lsl #1
st64b x8, [x21]
add x21, x21, #64
st64b x0, [x23]
add x23, x23, #64
subs x27, x27, #8
b.ne .Lntt_dit_c
ret
```

```asm
; kernel: ntt_ss_r4_dit_nc_ls64 items=64 charged=2.90 key=ntt_ss_r4_dit_nc
.Lntt_dit_nc:
ld64b x0, [x21]
ldp x16, x17, [x26, #0]
smulh x28, x0, x17
mul x0, x0, x16
msub x0, x28, x19, x0
smulh x28, x1, x17
mul x1, x1, x16
msub x1, x28, x19, x1
smulh x28, x2, x17
mul x2, x2, x16
msub x2, x28, x19, x2
smulh x28, x3, x17
mul x3, x3, x16
msub x3, x28, x19, x3
smulh x28, x4, x17
mul x4, x4, x16
msub x4, x28, x19, x4
smulh x28, x5, x17
mul x5, x5, x16
msub x5, x28, x19, x5
smulh x28, x6, x17
mul x6, x6, x16
msub x6, x28, x19, x6
smulh x28, x7, x17
mul x7, x7, x16
msub x7, x28, x19, x7
ld64b x8, [x23]
ldp x16, x17, [x26, #32]
smulh x28, x8, x17
mul x8, x8, x16
msub x8, x28, x19, x8
smulh x28, x9, x17
mul x9, x9, x16
msub x9, x28, x19, x9
smulh x28, x10, x17
mul x10, x10, x16
msub x10, x28, x19, x10
smulh x28, x11, x17
mul x11, x11, x16
msub x11, x28, x19, x11
smulh x28, x12, x17
mul x12, x12, x16
msub x12, x28, x19, x12
smulh x28, x13, x17
mul x13, x13, x16
msub x13, x28, x19, x13
smulh x28, x14, x17
mul x14, x14, x16
msub x14, x28, x19, x14
smulh x28, x15, x17
mul x15, x15, x16
msub x15, x28, x19, x15
sub x0, x0, x8
add x8, x0, x8, lsl #1
sub x1, x1, x9
add x9, x1, x9, lsl #1
sub x2, x2, x10
add x10, x2, x10, lsl #1
sub x3, x3, x11
add x11, x3, x11, lsl #1
sub x4, x4, x12
add x12, x4, x12, lsl #1
sub x5, x5, x13
add x13, x5, x13, lsl #1
sub x6, x6, x14
add x14, x6, x14, lsl #1
sub x7, x7, x15
add x15, x7, x15, lsl #1
st64b x0, [x24]
ldp x16, x17, [x26, #48]
smulh x28, x8, x17
mul x8, x8, x16
msub x8, x28, x19, x8
smulh x28, x9, x17
mul x9, x9, x16
msub x9, x28, x19, x9
smulh x28, x10, x17
mul x10, x10, x16
msub x10, x28, x19, x10
smulh x28, x11, x17
mul x11, x11, x16
msub x11, x28, x19, x11
smulh x28, x12, x17
mul x12, x12, x16
msub x12, x28, x19, x12
smulh x28, x13, x17
mul x13, x13, x16
msub x13, x28, x19, x13
smulh x28, x14, x17
mul x14, x14, x16
msub x14, x28, x19, x14
smulh x28, x15, x17
mul x15, x15, x16
msub x15, x28, x19, x15
st64b x8, [x25]
ld64b x0, [x20]
ld64b x8, [x22]
ldp x16, x17, [x26, #16]
smulh x28, x8, x17
mul x8, x8, x16
msub x8, x28, x19, x8
smulh x28, x9, x17
mul x9, x9, x16
msub x9, x28, x19, x9
smulh x28, x10, x17
mul x10, x10, x16
msub x10, x28, x19, x10
smulh x28, x11, x17
mul x11, x11, x16
msub x11, x28, x19, x11
smulh x28, x12, x17
mul x12, x12, x16
msub x12, x28, x19, x12
smulh x28, x13, x17
mul x13, x13, x16
msub x13, x28, x19, x13
smulh x28, x14, x17
mul x14, x14, x16
msub x14, x28, x19, x14
smulh x28, x15, x17
mul x15, x15, x16
msub x15, x28, x19, x15
sub x0, x0, x8
add x8, x0, x8, lsl #1
sub x1, x1, x9
add x9, x1, x9, lsl #1
sub x2, x2, x10
add x10, x2, x10, lsl #1
sub x3, x3, x11
add x11, x3, x11, lsl #1
sub x4, x4, x12
add x12, x4, x12, lsl #1
sub x5, x5, x13
add x13, x5, x13, lsl #1
sub x6, x6, x14
add x14, x6, x14, lsl #1
sub x7, x7, x15
add x15, x7, x15, lsl #1
st64b x8, [x21]
ld64b x8, [x24]
sub x0, x0, x8
add x8, x0, x8, lsl #1
sub x1, x1, x9
add x9, x1, x9, lsl #1
sub x2, x2, x10
add x10, x2, x10, lsl #1
sub x3, x3, x11
add x11, x3, x11, lsl #1
sub x4, x4, x12
add x12, x4, x12, lsl #1
sub x5, x5, x13
add x13, x5, x13, lsl #1
sub x6, x6, x14
add x14, x6, x14, lsl #1
sub x7, x7, x15
add x15, x7, x15, lsl #1
st64b x8, [x20]
add x20, x20, #64
st64b x0, [x22]
add x22, x22, #64
ld64b x0, [x21]
ld64b x8, [x25]
sub x0, x0, x8
add x8, x0, x8, lsl #1
sub x1, x1, x9
add x9, x1, x9, lsl #1
sub x2, x2, x10
add x10, x2, x10, lsl #1
sub x3, x3, x11
add x11, x3, x11, lsl #1
sub x4, x4, x12
add x12, x4, x12, lsl #1
sub x5, x5, x13
add x13, x5, x13, lsl #1
sub x6, x6, x14
add x14, x6, x14, lsl #1
sub x7, x7, x15
add x15, x7, x15, lsl #1
st64b x8, [x21]
add x21, x21, #64
st64b x0, [x23]
add x23, x23, #64
subs x27, x27, #8
b.ne .Lntt_dit_nc
ret
```

```asm
; kernel: ntt_ss_r4_dif_c_ls64 items=64 charged=3.16 key=ntt_ss_r4_dif_c
.Lntt_dif_c:
ld64b x0, [x20]
ld64b x8, [x22]
sub x0, x0, x8
add x8, x0, x8, lsl #1
sub x1, x1, x9
add x9, x1, x9, lsl #1
sub x2, x2, x10
add x10, x2, x10, lsl #1
sub x3, x3, x11
add x11, x3, x11, lsl #1
sub x4, x4, x12
add x12, x4, x12, lsl #1
sub x5, x5, x13
add x13, x5, x13, lsl #1
sub x6, x6, x14
add x14, x6, x14, lsl #1
sub x7, x7, x15
add x15, x7, x15, lsl #1
st64b x0, [x24]
st64b x8, [x25]
ld64b x0, [x21]
ld64b x8, [x23]
sub x0, x0, x8
add x8, x0, x8, lsl #1
sub x1, x1, x9
add x9, x1, x9, lsl #1
sub x2, x2, x10
add x10, x2, x10, lsl #1
sub x3, x3, x11
add x11, x3, x11, lsl #1
sub x4, x4, x12
add x12, x4, x12, lsl #1
sub x5, x5, x13
add x13, x5, x13, lsl #1
sub x6, x6, x14
add x14, x6, x14, lsl #1
sub x7, x7, x15
add x15, x7, x15, lsl #1
ldp x16, x17, [x26, #48]
smulh x28, x0, x17
mul x0, x0, x16
msub x0, x28, x19, x0
smulh x28, x1, x17
mul x1, x1, x16
msub x1, x28, x19, x1
smulh x28, x2, x17
mul x2, x2, x16
msub x2, x28, x19, x2
smulh x28, x3, x17
mul x3, x3, x16
msub x3, x28, x19, x3
smulh x28, x4, x17
mul x4, x4, x16
msub x4, x28, x19, x4
smulh x28, x5, x17
mul x5, x5, x16
msub x5, x28, x19, x5
smulh x28, x6, x17
mul x6, x6, x16
msub x6, x28, x19, x6
smulh x28, x7, x17
mul x7, x7, x16
msub x7, x28, x19, x7
st64b x0, [x21]
ld64b x0, [x25]
sub x0, x0, x8
add x8, x0, x8, lsl #1
sub x1, x1, x9
add x9, x1, x9, lsl #1
sub x2, x2, x10
add x10, x2, x10, lsl #1
sub x3, x3, x11
add x11, x3, x11, lsl #1
sub x4, x4, x12
add x12, x4, x12, lsl #1
sub x5, x5, x13
add x13, x5, x13, lsl #1
sub x6, x6, x14
add x14, x6, x14, lsl #1
sub x7, x7, x15
add x15, x7, x15, lsl #1
mov x17, #12
smulh x28, x8, x17
msub x8, x28, x19, x8
smulh x28, x9, x17
msub x9, x28, x19, x9
smulh x28, x10, x17
msub x10, x28, x19, x10
smulh x28, x11, x17
msub x11, x28, x19, x11
smulh x28, x12, x17
msub x12, x28, x19, x12
smulh x28, x13, x17
msub x13, x28, x19, x13
smulh x28, x14, x17
msub x14, x28, x19, x14
smulh x28, x15, x17
msub x15, x28, x19, x15
st64b x8, [x20]
add x20, x20, #64
ldp x16, x17, [x26, #16]
smulh x28, x0, x17
mul x0, x0, x16
msub x0, x28, x19, x0
smulh x28, x1, x17
mul x1, x1, x16
msub x1, x28, x19, x1
smulh x28, x2, x17
mul x2, x2, x16
msub x2, x28, x19, x2
smulh x28, x3, x17
mul x3, x3, x16
msub x3, x28, x19, x3
smulh x28, x4, x17
mul x4, x4, x16
msub x4, x28, x19, x4
smulh x28, x5, x17
mul x5, x5, x16
msub x5, x28, x19, x5
smulh x28, x6, x17
mul x6, x6, x16
msub x6, x28, x19, x6
smulh x28, x7, x17
mul x7, x7, x16
msub x7, x28, x19, x7
st64b x0, [x22]
add x22, x22, #64
ld64b x0, [x24]
ld64b x8, [x21]
sub x0, x0, x8
add x8, x0, x8, lsl #1
sub x1, x1, x9
add x9, x1, x9, lsl #1
sub x2, x2, x10
add x10, x2, x10, lsl #1
sub x3, x3, x11
add x11, x3, x11, lsl #1
sub x4, x4, x12
add x12, x4, x12, lsl #1
sub x5, x5, x13
add x13, x5, x13, lsl #1
sub x6, x6, x14
add x14, x6, x14, lsl #1
sub x7, x7, x15
add x15, x7, x15, lsl #1
ldp x16, x17, [x26, #0]
smulh x28, x8, x17
mul x8, x8, x16
msub x8, x28, x19, x8
smulh x28, x9, x17
mul x9, x9, x16
msub x9, x28, x19, x9
smulh x28, x10, x17
mul x10, x10, x16
msub x10, x28, x19, x10
smulh x28, x11, x17
mul x11, x11, x16
msub x11, x28, x19, x11
smulh x28, x12, x17
mul x12, x12, x16
msub x12, x28, x19, x12
smulh x28, x13, x17
mul x13, x13, x16
msub x13, x28, x19, x13
smulh x28, x14, x17
mul x14, x14, x16
msub x14, x28, x19, x14
smulh x28, x15, x17
mul x15, x15, x16
msub x15, x28, x19, x15
st64b x8, [x21]
add x21, x21, #64
ldp x16, x17, [x26, #32]
smulh x28, x0, x17
mul x0, x0, x16
msub x0, x28, x19, x0
smulh x28, x1, x17
mul x1, x1, x16
msub x1, x28, x19, x1
smulh x28, x2, x17
mul x2, x2, x16
msub x2, x28, x19, x2
smulh x28, x3, x17
mul x3, x3, x16
msub x3, x28, x19, x3
smulh x28, x4, x17
mul x4, x4, x16
msub x4, x28, x19, x4
smulh x28, x5, x17
mul x5, x5, x16
msub x5, x28, x19, x5
smulh x28, x6, x17
mul x6, x6, x16
msub x6, x28, x19, x6
smulh x28, x7, x17
mul x7, x7, x16
msub x7, x28, x19, x7
st64b x0, [x23]
add x23, x23, #64
subs x27, x27, #8
b.ne .Lntt_dif_c
ret
```

```asm
; kernel: ntt_ss_r4_dit_m4 items=16 charged=4.10 key=ntt_ss_r4_dit_m4
.Lntt_dit_m4:
ldp x16, x17, [x22], #16
ldp x8, x9, [x22], #16
ldp x10, x11, [x22], #16
mov x21, #2
.Lntt_dit_m4_in:
ldp x0, x1, [x20, #0]
ldp x2, x3, [x20, #32]
ldp x4, x5, [x20, #64]
ldp x6, x7, [x20, #96]
smulh x28, x0, x26
msub x0, x28, x19, x0
smulh x28, x1, x26
msub x1, x28, x19, x1
smulh x28, x2, x17
mul x2, x2, x16
msub x2, x28, x19, x2
smulh x28, x3, x17
mul x3, x3, x16
msub x3, x28, x19, x3
smulh x28, x4, x9
mul x4, x4, x8
msub x4, x28, x19, x4
smulh x28, x5, x9
mul x5, x5, x8
msub x5, x28, x19, x5
smulh x28, x6, x11
mul x6, x6, x10
msub x6, x28, x19, x6
smulh x28, x7, x11
mul x7, x7, x10
msub x7, x28, x19, x7
sub x0, x0, x4
add x4, x0, x4, lsl #1
sub x1, x1, x5
add x5, x1, x5, lsl #1
sub x2, x2, x6
add x6, x2, x6, lsl #1
sub x3, x3, x7
add x7, x3, x7, lsl #1
smulh x28, x6, x25
mul x6, x6, x24
msub x6, x28, x19, x6
smulh x28, x7, x25
mul x7, x7, x24
msub x7, x28, x19, x7
add x12, x4, x6
sub x6, x4, x6
sub x4, x0, x2
add x0, x0, x2
mov x2, x12
add x13, x5, x7
sub x7, x5, x7
sub x5, x1, x3
add x1, x1, x3
mov x3, x13
stp x0, x1, [x20, #0]
stp x2, x3, [x20, #32]
stp x4, x5, [x20, #64]
stp x6, x7, [x20, #96]
add x20, x20, #16
subs x21, x21, #1
b.ne .Lntt_dit_m4_in
add x20, x20, #96
subs x27, x27, #16
b.ne .Lntt_dit_m4
ret
```

```asm
; kernel: ntt_ss_r4_dit_m1 items=8 charged=4.50 key=ntt_ss_r4_dit_m1
.Lntt_dit_m1:
ldp x0, x1, [x20, #0]
ldp x2, x3, [x20, #16]
smulh x28, x0, x26
msub x0, x28, x19, x0
ldp x16, x17, [x23], #16
smulh x28, x1, x17
mul x1, x1, x16
msub x1, x28, x19, x1
ldp x16, x17, [x23], #16
smulh x28, x2, x17
mul x2, x2, x16
msub x2, x28, x19, x2
ldp x16, x17, [x23], #16
smulh x28, x3, x17
mul x3, x3, x16
msub x3, x28, x19, x3
sub x0, x0, x2
add x2, x0, x2, lsl #1
sub x1, x1, x3
add x3, x1, x3, lsl #1
smulh x28, x3, x25
mul x3, x3, x24
msub x3, x28, x19, x3
add x16, x2, x3
sub x3, x2, x3
sub x2, x0, x1
add x0, x0, x1
mov x1, x16
stp x0, x1, [x20, #0]
stp x2, x3, [x20, #16]
add x20, x20, #32
subs x27, x27, #4
b.ne .Lntt_dit_m1
ret
```

```asm
; kernel: ntt_ss_r4_dif_m1 items=8 charged=4.50 key=ntt_ss_r4_dif_m1
.Lntt_dif_m1:
ldp x0, x1, [x20, #0]
ldp x2, x3, [x20, #16]
sub x0, x0, x2
add x2, x0, x2, lsl #1
sub x1, x1, x3
add x3, x1, x3, lsl #1
smulh x28, x1, x25
mul x1, x1, x24
msub x1, x28, x19, x1
add x16, x2, x3
sub x2, x2, x3
sub x3, x0, x1
add x1, x0, x1
smulh x28, x16, x26
msub x0, x28, x19, x16
ldp x16, x17, [x23], #16
smulh x28, x1, x17
mul x1, x1, x16
msub x1, x28, x19, x1
ldp x16, x17, [x23], #16
smulh x28, x2, x17
mul x2, x2, x16
msub x2, x28, x19, x2
ldp x16, x17, [x23], #16
smulh x28, x3, x17
mul x3, x3, x16
msub x3, x28, x19, x3
stp x0, x1, [x20, #0]
stp x2, x3, [x20, #16]
add x20, x20, #32
subs x27, x27, #4
b.ne .Lntt_dif_m1
ret
```

```asm
; kernel: ntt_ss_r4_dif_m4 items=16 charged=4.00 key=ntt_ss_r4_dif_m4
.Lntt_dif_m4:
ldp x16, x17, [x22], #16
ldp x8, x9, [x22], #16
ldp x10, x11, [x22], #16
mov x21, #2
.Lntt_dif_m4_in:
ldp x0, x1, [x20, #0]
ldp x2, x3, [x20, #32]
ldp x4, x5, [x20, #64]
ldp x6, x7, [x20, #96]
sub x0, x0, x4
add x4, x0, x4, lsl #1
sub x1, x1, x5
add x5, x1, x5, lsl #1
sub x2, x2, x6
add x6, x2, x6, lsl #1
sub x3, x3, x7
add x7, x3, x7, lsl #1
smulh x28, x2, x25
mul x2, x2, x24
msub x2, x28, x19, x2
smulh x28, x3, x25
mul x3, x3, x24
msub x3, x28, x19, x3
add x12, x4, x6
sub x4, x4, x6
sub x6, x0, x2
add x2, x0, x2
add x13, x5, x7
sub x5, x5, x7
sub x7, x1, x3
add x3, x1, x3
smulh x28, x12, x26
msub x0, x28, x19, x12
smulh x28, x13, x26
msub x1, x28, x19, x13
smulh x28, x2, x17
mul x2, x2, x16
msub x2, x28, x19, x2
smulh x28, x3, x17
mul x3, x3, x16
msub x3, x28, x19, x3
smulh x28, x4, x9
mul x4, x4, x8
msub x4, x28, x19, x4
smulh x28, x5, x9
mul x5, x5, x8
msub x5, x28, x19, x5
smulh x28, x6, x11
mul x6, x6, x10
msub x6, x28, x19, x6
smulh x28, x7, x11
mul x7, x7, x10
msub x7, x28, x19, x7
stp x0, x1, [x20, #0]
stp x2, x3, [x20, #32]
stp x4, x5, [x20, #64]
stp x6, x7, [x20, #96]
add x20, x20, #16
subs x21, x21, #1
b.ne .Lntt_dif_m4_in
add x20, x20, #96
subs x27, x27, #16
b.ne .Lntt_dif_m4
ret
```

```asm
; kernel: ntt_pwise_mont_ls64 items=8 charged=6.00 key=ntt_pwise_mont
.Lntt_pw:
ld64b x0, [x20]
ld64b x8, [x21]
add x21, x21, #64
mul x24, x0, x8
smulh x25, x0, x8
mul x24, x24, x22
smulh x26, x24, x19
sub x0, x25, x26
mul x24, x1, x9
smulh x25, x1, x9
mul x24, x24, x22
smulh x26, x24, x19
sub x1, x25, x26
mul x24, x2, x10
smulh x25, x2, x10
mul x24, x24, x22
smulh x26, x24, x19
sub x2, x25, x26
mul x24, x3, x11
smulh x25, x3, x11
mul x24, x24, x22
smulh x26, x24, x19
sub x3, x25, x26
mul x24, x4, x12
smulh x25, x4, x12
mul x24, x24, x22
smulh x26, x24, x19
sub x4, x25, x26
mul x24, x5, x13
smulh x25, x5, x13
mul x24, x24, x22
smulh x26, x24, x19
sub x5, x25, x26
mul x24, x6, x14
smulh x25, x6, x14
mul x24, x24, x22
smulh x26, x24, x19
sub x6, x25, x26
mul x24, x7, x15
smulh x25, x7, x15
mul x24, x24, x22
smulh x26, x24, x19
sub x7, x25, x26
st64b x0, [x20]
add x20, x20, #64
subs x23, x23, #8
b.ne .Lntt_pw
ret
```

```asm
; kernel: ntt_ss_r2_dit items=4 charged=4.50 key=ntt_ss_r2_dit
.Lntt_r2_dit:
ldp x0, x1, [x20]
ldp x2, x3, [x21]
smulh x28, x2, x17
mul x2, x2, x16
msub x2, x28, x19, x2
sub x0, x0, x2
add x2, x0, x2, lsl #1
smulh x28, x3, x17
mul x3, x3, x16
msub x3, x28, x19, x3
sub x1, x1, x3
add x3, x1, x3, lsl #1
stp x2, x3, [x20], #16
stp x0, x1, [x21], #16
subs x27, x27, #2
b.ne .Lntt_r2_dit
ret
```

```asm
; kernel: ntt_ss_r2_dif items=4 charged=5.50 key=ntt_ss_r2_dif
.Lntt_r2_dif:
ldp x0, x1, [x20]
ldp x2, x3, [x21]
sub x0, x0, x2
add x2, x0, x2, lsl #1
sub x1, x1, x3
add x3, x1, x3, lsl #1
smulh x28, x2, x26
msub x2, x28, x19, x2
smulh x28, x3, x26
msub x3, x28, x19, x3
smulh x28, x0, x17
mul x0, x0, x16
msub x0, x28, x19, x0
smulh x28, x1, x17
mul x1, x1, x16
msub x1, x28, x19, x1
stp x2, x3, [x20], #16
stp x0, x1, [x21], #16
subs x27, x27, #2
b.ne .Lntt_r2_dif
ret
```

```asm
; kernel: ntt_ss_r3_dit items=6 charged=9.00 key=ntt_ss_r3_dit
.Lntt_r3_dit:
ldp x0, x1, [x20]
ldp x2, x3, [x21]
ldp x4, x5, [x22]
mov x17, #12
smulh x28, x0, x17
msub x0, x28, x19, x0
smulh x28, x1, x17
msub x1, x28, x19, x1
ldp x16, x17, [x26, #0]
smulh x28, x2, x17
mul x2, x2, x16
msub x2, x28, x19, x2
smulh x28, x3, x17
mul x3, x3, x16
msub x3, x28, x19, x3
ldp x16, x17, [x26, #16]
smulh x28, x4, x17
mul x4, x4, x16
msub x4, x28, x19, x4
smulh x28, x5, x17
mul x5, x5, x16
msub x5, x28, x19, x5
sub x2, x2, x4
add x4, x2, x4, lsl #1
sub x3, x3, x5
add x5, x3, x5, lsl #1
ldp x16, x17, [x26, #48]
smulh x28, x2, x17
mul x2, x2, x16
msub x2, x28, x19, x2
smulh x28, x3, x17
mul x3, x3, x16
msub x3, x28, x19, x3
ldp x16, x17, [x26, #32]
smulh x28, x4, x17
mul x6, x4, x16
msub x6, x28, x19, x6
smulh x28, x5, x17
mul x7, x5, x16
msub x7, x28, x19, x7
add x6, x0, x6
add x7, x1, x7
add x0, x0, x4
add x1, x1, x5
sub x4, x6, x2
add x2, x6, x2
sub x5, x7, x3
add x3, x7, x3
stp x0, x1, [x20], #16
stp x2, x3, [x21], #16
stp x4, x5, [x22], #16
subs x27, x27, #2
b.ne .Lntt_r3_dit
ret
```

```asm
; kernel: ntt_ss_r3_dif items=6 charged=10.00 key=ntt_ss_r3_dif
.Lntt_r3_dif:
ldp x0, x1, [x20]
ldp x2, x3, [x21]
ldp x4, x5, [x22]
sub x2, x2, x4
add x4, x2, x4, lsl #1
sub x3, x3, x5
add x5, x3, x5, lsl #1
ldp x16, x17, [x26, #48]
smulh x28, x2, x17
mul x2, x2, x16
msub x2, x28, x19, x2
smulh x28, x3, x17
mul x3, x3, x16
msub x3, x28, x19, x3
ldp x16, x17, [x26, #32]
smulh x28, x4, x17
mul x6, x4, x16
msub x6, x28, x19, x6
smulh x28, x5, x17
mul x7, x5, x16
msub x7, x28, x19, x7
add x6, x0, x6
add x7, x1, x7
add x0, x0, x4
add x1, x1, x5
mov x17, #12
smulh x28, x0, x17
msub x0, x28, x19, x0
smulh x28, x1, x17
msub x1, x28, x19, x1
sub x4, x6, x2
add x2, x6, x2
sub x5, x7, x3
add x3, x7, x3
ldp x16, x17, [x26, #0]
smulh x28, x2, x17
mul x2, x2, x16
msub x2, x28, x19, x2
smulh x28, x3, x17
mul x3, x3, x16
msub x3, x28, x19, x3
ldp x16, x17, [x26, #16]
smulh x28, x4, x17
mul x4, x4, x16
msub x4, x28, x19, x4
smulh x28, x5, x17
mul x5, x5, x16
msub x5, x28, x19, x5
stp x0, x1, [x20], #16
stp x2, x3, [x21], #16
stp x4, x5, [x22], #16
subs x27, x27, #2
b.ne .Lntt_r3_dif
ret
```

```asm
; kernel: ntt_crt3_garner items=1 charged=65.0 key=ntt_crt3_garner
.Lntt_crt3:
ldr x0, [x20], #8
add x3, x0, x27
cmp x0, #0
csel x0, x3, x0, lt
subs x3, x0, x27
csel x0, x3, x0, ge
ldr x1, [x21], #8
add x3, x1, x28
cmp x1, #0
csel x1, x3, x1, lt
subs x3, x1, x28
csel x1, x3, x1, ge
ldr x2, [x22], #8
ldr x4, [x26, #0]
add x3, x2, x4
cmp x2, #0
csel x2, x3, x2, lt
subs x3, x2, x4
csel x2, x3, x2, ge
sub x5, x1, x0
ldp x6, x7, [x26, #8]
smulh x8, x5, x7
mul x5, x5, x6
msub x5, x8, x28, x5
add x3, x5, x28
cmp x5, #0
csel x5, x3, x5, lt
subs x3, x5, x28
csel x5, x3, x5, ge
mul x9, x5, x27
umulh x10, x5, x27
adds x9, x9, x0
adc x10, x10, xzr
ldp x6, x7, [x26, #24]
smulh x8, x5, x7
mul x11, x5, x6
msub x11, x8, x4, x11
add x11, x11, x0
sub x11, x2, x11
ldp x6, x7, [x26, #40]
smulh x8, x11, x7
mul x11, x11, x6
msub x11, x8, x4, x11
add x3, x11, x4
cmp x11, #0
csel x11, x3, x11, lt
subs x3, x11, x4
csel x11, x3, x11, ge
ldp x12, x13, [x26, #56]
mul x14, x11, x12
umulh x15, x11, x12
mul x16, x11, x13
umulh x17, x11, x13
adds x15, x15, x16
adc x17, x17, xzr
adds x9, x9, x14
adcs x10, x10, x15
adc x17, x17, xzr
adds x9, x9, x24
adcs x24, x10, x25
adc x25, x17, xzr
str x9, [x19], #8
subs x23, x23, #1
b.ne .Lntt_crt3
ret
```

## 2. Register-Resident `mont3_cios` (`95 <= 108`) & `mont4_cios` (`159 <= 192`) -> `MONT5 = 300.0` (`12.0 * L^2`)

Completes the exact scalar Montgomery CIOS suite alongside `mont2_cios` (`47 <= 48`) and `mont5_cios` (`279 <= 300`), verifying `MONT5 = 300.0` (`12.0 * L^2`) for every limb width `L >= 2`.

```asm
; kernel: mont3_cios items=1 charged=108.0 key=mont3_cios
mul x10, x0, x3
mul x11, x1, x3
mul x12, x2, x3
umulh x16, x0, x3
umulh x17, x1, x3
umulh x19, x2, x3
adds x11, x11, x16
adcs x12, x12, x17
adc x13, x19, xzr
mul x15, x10, x9
mul x16, x15, x6
mul x17, x15, x7
mul x19, x15, x8
adds xzr, x10, x16
adcs x10, x11, x17
adcs x11, x12, x19
adcs x12, x13, xzr
adc x13, xzr, xzr
umulh x16, x15, x6
umulh x17, x15, x7
umulh x19, x15, x8
adds x10, x10, x16
adcs x11, x11, x17
adcs x12, x12, x19
adc x13, x13, xzr
mul x16, x0, x4
mul x17, x1, x4
mul x19, x2, x4
adds x10, x10, x16
adcs x11, x11, x17
adcs x12, x12, x19
adcs x13, x13, xzr
adc x14, xzr, xzr
umulh x16, x0, x4
umulh x17, x1, x4
umulh x19, x2, x4
adds x11, x11, x16
adcs x12, x12, x17
adcs x13, x13, x19
adc x14, x14, xzr
mul x15, x10, x9
mul x16, x15, x6
mul x17, x15, x7
mul x19, x15, x8
adds xzr, x10, x16
adcs x10, x11, x17
adcs x11, x12, x19
adcs x12, x13, xzr
adc x13, x14, xzr
umulh x16, x15, x6
umulh x17, x15, x7
umulh x19, x15, x8
adds x10, x10, x16
adcs x11, x11, x17
adcs x12, x12, x19
adc x13, x13, xzr
mul x16, x0, x5
mul x17, x1, x5
mul x19, x2, x5
adds x10, x10, x16
adcs x11, x11, x17
adcs x12, x12, x19
adcs x13, x13, xzr
adc x14, xzr, xzr
umulh x16, x0, x5
umulh x17, x1, x5
umulh x19, x2, x5
adds x11, x11, x16
adcs x12, x12, x17
adcs x13, x13, x19
adc x14, x14, xzr
mul x15, x10, x9
mul x16, x15, x6
mul x17, x15, x7
mul x19, x15, x8
adds xzr, x10, x16
adcs x10, x11, x17
adcs x11, x12, x19
adcs x12, x13, xzr
adc x13, x14, xzr
umulh x16, x15, x6
umulh x17, x15, x7
umulh x19, x15, x8
adds x10, x10, x16
adcs x11, x11, x17
adcs x12, x12, x19
adc x13, x13, xzr
subs x16, x10, x6
sbcs x17, x11, x7
sbcs x19, x12, x8
sbcs xzr, x13, xzr
csel x0, x16, x10, hs
csel x1, x17, x11, hs
csel x2, x19, x12, hs
ret
```

```asm
; kernel: mont4_cios items=1 charged=192.0 key=mont4_cios
mul x13, x0, x4
mul x14, x1, x4
mul x15, x2, x4
mul x16, x3, x4
umulh x21, x0, x4
umulh x22, x1, x4
umulh x23, x2, x4
umulh x24, x3, x4
adds x14, x14, x21
adcs x15, x15, x22
adcs x16, x16, x23
adc x17, x24, xzr
mul x20, x13, x12
mul x21, x20, x8
mul x22, x20, x9
mul x23, x20, x10
mul x24, x20, x11
adds xzr, x13, x21
adcs x13, x14, x22
adcs x14, x15, x23
adcs x15, x16, x24
adcs x16, x17, xzr
adc x17, xzr, xzr
umulh x21, x20, x8
umulh x22, x20, x9
umulh x23, x20, x10
umulh x24, x20, x11
adds x13, x13, x21
adcs x14, x14, x22
adcs x15, x15, x23
adcs x16, x16, x24
adc x17, x17, xzr
mul x21, x0, x5
mul x22, x1, x5
mul x23, x2, x5
mul x24, x3, x5
adds x13, x13, x21
adcs x14, x14, x22
adcs x15, x15, x23
adcs x16, x16, x24
adcs x17, x17, xzr
adc x19, xzr, xzr
umulh x21, x0, x5
umulh x22, x1, x5
umulh x23, x2, x5
umulh x24, x3, x5
adds x14, x14, x21
adcs x15, x15, x22
adcs x16, x16, x23
adcs x17, x17, x24
adc x19, x19, xzr
mul x20, x13, x12
mul x21, x20, x8
mul x22, x20, x9
mul x23, x20, x10
mul x24, x20, x11
adds xzr, x13, x21
adcs x13, x14, x22
adcs x14, x15, x23
adcs x15, x16, x24
adcs x16, x17, xzr
adc x17, x19, xzr
umulh x21, x20, x8
umulh x22, x20, x9
umulh x23, x20, x10
umulh x24, x20, x11
adds x13, x13, x21
adcs x14, x14, x22
adcs x15, x15, x23
adcs x16, x16, x24
adc x17, x17, xzr
mul x21, x0, x6
mul x22, x1, x6
mul x23, x2, x6
mul x24, x3, x6
adds x13, x13, x21
adcs x14, x14, x22
adcs x15, x15, x23
adcs x16, x16, x24
adcs x17, x17, xzr
adc x19, xzr, xzr
umulh x21, x0, x6
umulh x22, x1, x6
umulh x23, x2, x6
umulh x24, x3, x6
adds x14, x14, x21
adcs x15, x15, x22
adcs x16, x16, x23
adcs x17, x17, x24
adc x19, x19, xzr
mul x20, x13, x12
mul x21, x20, x8
mul x22, x20, x9
mul x23, x20, x10
mul x24, x20, x11
adds xzr, x13, x21
adcs x13, x14, x22
adcs x14, x15, x23
adcs x15, x16, x24
adcs x16, x17, xzr
adc x17, x19, xzr
umulh x21, x20, x8
umulh x22, x20, x9
umulh x23, x20, x10
umulh x24, x20, x11
adds x13, x13, x21
adcs x14, x14, x22
adcs x15, x15, x23
adcs x16, x16, x24
adc x17, x17, xzr
mul x21, x0, x7
mul x22, x1, x7
mul x23, x2, x7
mul x24, x3, x7
adds x13, x13, x21
adcs x14, x14, x22
adcs x15, x15, x23
adcs x16, x16, x24
adcs x17, x17, xzr
adc x19, xzr, xzr
umulh x21, x0, x7
umulh x22, x1, x7
umulh x23, x2, x7
umulh x24, x3, x7
adds x14, x14, x21
adcs x15, x15, x22
adcs x16, x16, x23
adcs x17, x17, x24
adc x19, x19, xzr
mul x20, x13, x12
mul x21, x20, x8
mul x22, x20, x9
mul x23, x20, x10
mul x24, x20, x11
adds xzr, x13, x21
adcs x13, x14, x22
adcs x14, x15, x23
adcs x15, x16, x24
adcs x16, x17, xzr
adc x17, x19, xzr
umulh x21, x20, x8
umulh x22, x20, x9
umulh x23, x20, x10
umulh x24, x20, x11
adds x13, x13, x21
adcs x14, x14, x22
adcs x15, x15, x23
adcs x16, x16, x24
adc x17, x17, xzr
subs x21, x13, x8
sbcs x22, x14, x9
sbcs x23, x15, x10
sbcs x24, x16, x11
sbcs xzr, x17, xzr
csel x0, x21, x13, hs
csel x1, x22, x14, hs
csel x2, x23, x15, hs
csel x3, x24, x16, hs
ret
```

## 3. Certified Outward-Rounded `bmul_6_l1` (`33` Body Ops, `34` Total) -> `BOUND_CELL = 2,200`

Caches `l1 = |re| + |im|` in each ball `(re, im, err, s, l1)` from the `|re|, |im|` values already formed for `clz(|re| | |im| | err)`, saving `14` ops/call (`33` body ops vs `48`). Paired with the exact `10`-`bmul_6` Horner evaluation of `F = (((A_3 + (w+1)B_3)A_3 + B_3^2)A_3) - ((w+1)B_3 - B_3)B_3^2` (`0.000e+00` bit diff on all 8 production witnesses) and `+1` `x_0`-line incremental `(A, B)` updates (`20` ops/emb), total certified per-cell work is `16 + 4*(20 + 10*33 + 48 + 44) + 200 = 1,984 <= 2,200 = BOUND_CELL` (`+216` Ir/cell slack).

```asm
; kernel: bmul_6_l1 items=1 charged=34.0 key=bmul_6_l1
smulh x10, x0, x5
smulh x15, x1, x6
sub x10, x10, x15
smulh x11, x0, x6
smulh x15, x1, x5
add x11, x11, x15
umulh x12, x4, x7
umulh x15, x9, x2
add x12, x12, x15
umulh x15, x2, x7
add x12, x12, x15, lsl #1
add x12, x12, #6
asr x15, x10, #63
eor x16, x10, x15
sub x16, x16, x15
asr x15, x11, #63
eor x17, x11, x15
sub x17, x17, x15
orr x15, x16, x17
orr x15, x15, x12
clz x19, x15
subs x19, x19, #4
csel x19, xzr, x19, lo
cmp x15, #0
csel x19, xzr, x19, eq
lsl x10, x10, x19
lsl x11, x11, x19
lsl x12, x12, x19
add x14, x16, x17
lsl x14, x14, x19
add x13, x3, x8
add x13, x13, #64
sub x13, x13, x19
ret
```
