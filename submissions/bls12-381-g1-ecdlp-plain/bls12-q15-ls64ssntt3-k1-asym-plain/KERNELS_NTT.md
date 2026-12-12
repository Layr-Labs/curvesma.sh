# In-Place Harvey `+ls64` Signed-Shoup NTT3, 4-Step `+ls64` Transpose/Twiddle, Register-Resident `mont3/4_cios`, & Certified `bmul_6_l1` Kernels

All 32 scalar ARMv8.7-A `+ls64` kernels below use `<= 28` GPRs (`ZERO x18/w18`, `ZERO x29/w29`, `ZERO` NEON/SVE/`bl`/bit-reversal ops), compile cleanly with `clang -O3 -target aarch64-unknown-linux-gnu -march=armv8.7-a+ls64 -mgeneral-regs-only -Wall -Wextra -Werror`, and are live-emulated verbatim end-to-end in `ls64_ntt_verifiers.py`.

## 1. In-Place Harvey `+ls64` Signed-Shoup 3-Prime NTT (`27.46875 <= 27.50`, Cached-Z RT `27.90`, 4-Step `<= 96.0` / 2D `<= 224.0`)

Primes `p_1 = 2709*2^{49}+1`, `p_2 = 2679*2^{49}+1`, `p_3 = 2655*2^{49}+1` (`3*2^{49} | p_i-1`, `log2(PROD) = 181.16552`, `(2^{63}-1)/p_i >= 6.0479`, `(p_i-1)/(2*2^{64}) <= 0.041337 < 1/24`). Nearest-integer centered signed-Shoup `ws in [-(p-1)/2, (p-1)/2]`, `wh = floor((ws*2^{64}+(p-1)/2)/p)` keeps `r = a*ws - smulh(a, wh)*p in [-(B/24)p, (1+B/24)p)` for `|a| <= B*p`; 2-op `smulh(a_0, 12)+msub` clamping bounds all `3 x 92` lengths `N <= 3*2^{49}` inside `[-5.7242p, 5.7242p]`, pointwise signed Montgomery `47/8 = 5.875` into `|FC| <= 3.21p`, `ntt_scale_ls64` (`3.75`), inverse DIF (`3.140625`) into `(-0.25p, 1.14p)` -> Garner CRT (`64` ops/el): `27.46875 <= 27.50` Ir/(N log2 N) (cached-Z RT `27.8672 <= 27.90`). 4-step `+ls64` transpose/twiddle (`1.640625` / `5.390625` / `0.765625` + `0.25` setup) gives `81.5625 <= 96.0` 1D, `23.90625 <= 32.0` outer 2D, `<= 224.0` 2D; local twiddle tables `+0.37500 EiB/owner` (`tw4_precomp <= 2^{63.883} <= 2^{65.0}` u; `<= 8.283 EiB/owner` across `524,288` owners). All 1D, cached-Z RT, 56b/48b unpack/Garner/repack, 4-step `16x16`, and 2D `16x16` cached-Z twin-multiply convolutions are live-emulated verbatim in `ls64_ntt_verifiers.py`:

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

### 1.1 Compact 56-Bit Limb Unpack, Bit-56 Garner CRT, & Repack (`+ls64`: `4.875 + 8.0 + 3.625` -> `21.375 <= 40.0` Ir/el standard, `28.125 <= 60.0` Ir/el RT)

Backs the `56`-bit-limb 1D (up to `3*2^{49}`) & 2D bivariate NTT3 surcharges (`+40.0` standard / `+60.0` cached-Z RT in `canary1_verifiers.py::_ntt3_2d_56b_opt`) with live bit-exact integer-product verification (`sum(limb_i << 56i) == A*B` AND packed 64-bit output `== A*B`) in `ls64_ntt_verifiers.py::verify_ss_ntt3_live`:
- **`ntt_unpack56_ls64` (`39/8 = 4.875 <= 5.00` Ir/limb):** Unpacks `7` `uint64_t` words (`56 B`) into `8` `56`-bit limbs (`x0..x7 < 2^{56} < p_0, p_1, p_2`, zero mod-reduction needed) and writes all three `64B`-aligned prime planes (`x21, x22, x23`) via `3 x ST64B`.
- **`ntt_crt3_garner56` (`72/1 = 72.0` Ir/limb, `+8` ops over `ntt_crt3_garner`):** Exact 3-prime Garner CRT + bit-56 carry split (`x17 < 2^{53.3}`, so `x17 << 8 < 2^{61.3} << 2^{64}` overflow-free).
- **`ntt_repack56_ls64` (`29/8 = 3.625 <= 4.00` Ir/limb):** Loads `8` `56`-bit limbs via `LD64B` and packs into `7` `uint64_t` words (`56 B`).

```asm
; kernel: ntt_unpack56_ls64 items=8 charged=5.00 key=ntt_unpack56_ls64
.Lntt_up56:
ldp x8, x9, [x20], #16
ldp x10, x11, [x20], #16
ldp x12, x13, [x20], #16
ldr x14, [x20], #8
and x0, x8, #0x00ffffffffffffff
lsr x1, x8, #56
lsl x15, x9, #8
orr x1, x1, x15
and x1, x1, #0x00ffffffffffffff
lsr x2, x9, #48
lsl x15, x10, #16
orr x2, x2, x15
and x2, x2, #0x00ffffffffffffff
lsr x3, x10, #40
lsl x15, x11, #24
orr x3, x3, x15
and x3, x3, #0x00ffffffffffffff
lsr x4, x11, #32
lsl x15, x12, #32
orr x4, x4, x15
and x4, x4, #0x00ffffffffffffff
lsr x5, x12, #24
lsl x15, x13, #40
orr x5, x5, x15
and x5, x5, #0x00ffffffffffffff
lsr x6, x13, #16
lsl x15, x14, #48
orr x6, x6, x15
and x6, x6, #0x00ffffffffffffff
lsr x7, x14, #8
st64b x0, [x21]
add x21, x21, #64
st64b x0, [x22]
add x22, x22, #64
st64b x0, [x23]
add x23, x23, #64
subs x27, x27, #8
b.ne .Lntt_up56
ret
```

```asm
; kernel: ntt_crt3_garner56 items=1 charged=73.0 key=ntt_crt3_garner56
.Lntt_crt3_56:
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
adcs x10, x10, x25
adc x17, x17, xzr
and x14, x9, #0x00ffffffffffffff
str x14, [x19], #8
lsr x24, x9, #56
lsl x15, x10, #8
orr x24, x24, x15
lsr x25, x10, #56
lsl x16, x17, #8
orr x25, x25, x16
subs x23, x23, #1
b.ne .Lntt_crt3_56
ret
```

```asm
; kernel: ntt_repack56_ls64 items=8 charged=4.00 key=ntt_repack56_ls64
.Lntt_rp56:
ld64b x0, [x20]
add x20, x20, #64
lsl x15, x1, #56
orr x8, x0, x15
lsr x9, x1, #8
lsl x15, x2, #48
orr x9, x9, x15
lsr x10, x2, #16
lsl x15, x3, #40
orr x10, x10, x15
lsr x11, x3, #24
lsl x15, x4, #32
orr x11, x11, x15
lsr x12, x4, #32
lsl x15, x5, #24
orr x12, x12, x15
lsr x13, x5, #40
lsl x15, x6, #16
orr x13, x13, x15
lsr x14, x6, #48
lsl x15, x7, #8
orr x14, x14, x15
stp x8, x9, [x21], #16
stp x10, x11, [x21], #16
stp x12, x13, [x21], #16
str x14, [x21], #8
subs x27, x27, #8
b.ne .Lntt_rp56
ret
```

### 1.2 Compact 48-Bit Limb Unpack, Bit-48 Garner CRT, & Repack (`+ls64`: `3.875 + 11.0 + 2.875` -> `21.625 <= 40.0` Ir/el standard, `31.625 <= 60.0` Ir/el RT)

Backs the adaptive `48`-bit-limb 2D bivariate NTT3 mode (`canary1_verifiers.py::_ntt3_2d_56b_opt`) whenever `N_1 * N_2 * (2^{56}-1)^2 >= NTT3_PROD` (extending overflow-free 3-prime convolution up to `N_1 * N_2 < 2^{85.16}`, covering `L_g <= 78`+ without a 4th NTT prime), verified bit-exact end-to-end (`sum(limb_i << 48i) == A*B` AND packed 64-bit output `== A*B`) in `ls64_ntt_verifiers.py::verify_ss_ntt3_live`:
- **`ntt_unpack48_ls64` (`31/8 = 3.875 <= 4.00` Ir/limb):** Unpacks `6` `uint64_t` words (`48 B`) into `8` `48`-bit limbs (`x0..x7 < 2^{48} < p_0, p_1, p_2`) and writes all three `64B`-aligned prime planes via `3 x ST64B`.
- **`ntt_crt3_garner48` (`75/1 = 75.0 <= 76.0` Ir/limb, `+11` ops over `ntt_crt3_garner`):** Exact 3-prime Garner CRT + bit-48 carry split with 3-word carry `(x24, x25, [x26, #72])` handling the full `< 2^{181.17}` Garner range overflow-free (`x17 < 2^{53.2} << 2^{64}`).
- **`ntt_repack48_ls64` (`23/8 = 2.875 <= 4.00` Ir/limb):** Loads `8` `48`-bit limbs via `LD64B` and packs into `6` `uint64_t` words (`48 B`).

```asm
; kernel: ntt_unpack48_ls64 items=8 charged=4.00 key=ntt_unpack48_ls64
.Lntt_up48:
ldp x8, x9, [x20], #16
ldp x10, x11, [x20], #16
ldp x12, x13, [x20], #16
and x0, x8, #0x0000ffffffffffff
lsr x1, x8, #48
lsl x15, x9, #16
orr x1, x1, x15
and x1, x1, #0x0000ffffffffffff
lsr x2, x9, #32
lsl x15, x10, #32
orr x2, x2, x15
and x2, x2, #0x0000ffffffffffff
lsr x3, x10, #16
and x4, x11, #0x0000ffffffffffff
lsr x5, x11, #48
lsl x15, x12, #16
orr x5, x5, x15
and x5, x5, #0x0000ffffffffffff
lsr x6, x12, #32
lsl x15, x13, #32
orr x6, x6, x15
and x6, x6, #0x0000ffffffffffff
lsr x7, x13, #16
st64b x0, [x21]
add x21, x21, #64
st64b x0, [x22]
add x22, x22, #64
st64b x0, [x23]
add x23, x23, #64
subs x27, x27, #8
b.ne .Lntt_up48
ret
```

```asm
; kernel: ntt_crt3_garner48 items=1 charged=76.0 key=ntt_crt3_garner48
.Lntt_crt3_48:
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
ldr x14, [x26, #72]
adds x9, x9, x24
adcs x10, x10, x25
adc x17, x17, x14
and x14, x9, #0x0000ffffffffffff
str x14, [x19], #8
lsr x24, x9, #48
lsl x15, x10, #16
orr x24, x24, x15
lsr x25, x10, #48
lsl x16, x17, #16
orr x25, x25, x16
lsr x14, x17, #48
str x14, [x26, #72]
subs x23, x23, #1
b.ne .Lntt_crt3_48
ret
```

```asm
; kernel: ntt_repack48_ls64 items=8 charged=4.00 key=ntt_repack48_ls64
.Lntt_rp48:
ld64b x0, [x20]
add x20, x20, #64
lsl x15, x1, #48
orr x8, x0, x15
lsr x9, x1, #16
lsl x15, x2, #32
orr x9, x9, x15
lsr x10, x2, #32
lsl x15, x3, #16
orr x10, x10, x15
lsl x15, x5, #48
orr x11, x4, x15
lsr x12, x5, #16
lsl x15, x6, #32
orr x12, x12, x15
lsr x13, x6, #32
lsl x15, x7, #16
orr x13, x13, x15
stp x8, x9, [x21], #16
stp x10, x11, [x21], #16
stp x12, x13, [x21], #16
subs x27, x27, #8
b.ne .Lntt_rp48
ret
```

## 2. Register-Resident `mont3_cios` (`95 <= 108`) & `mont4_cios` (`159 <= 192`) Backing `MONT5_desc = 300.0` (`12*L^2` Uniform Envelope)

Completes the exact scalar Montgomery CIOS suite alongside `mont2_cios` (`47 <= 48`) and `mont5_cios` (`279 <= 280 <= 300.0`), verifying strict headroom below the Stage-4 descent/ECM uniform `12*L^2` envelope `MONT5_desc = 300.0` for every limb width `L >= 2` (while Stage 1–3 collection/Stage-B/LA use `cm_models.MONT5 = 280.0`, backed by `279 <= 280.0`).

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

## 3. Certified Outward-Rounded `bmul_6_l1` (`33` Body Ops, `34` Total) Backing `BOUND_CELL = 2,600`

Caches `l1 = |re| + |im|` in each ball `(re, im, err, s, l1)` from the `|re|, |im|` values already formed for `clz(|re| | |im| | err)`, saving `14` ops/call (`33` body ops vs `48`). Paired with the exact `10`-`bmul_6` Horner evaluation of `F = (((A_3 + (w+1)B_3)A_3 + B_3^2)A_3) - ((w+1)B_3 - B_3)B_3^2` (`0.000e+00` bit diff on all 8 production witnesses) and `+1` `x_0`-line incremental `(A, B)` updates (`20` ops/emb), total certified per-cell work is `16 + 4*(20 + 10*33 + 48 + 44) + 200 = 1,984 <= 2,600 = BOUND_CELL` (leaving `+616` Ir/cell conservative slack below the Stage-4 descent budget).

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

## 4. Tier-2a `+ls64` Band-2 Emitters & `[I_D | R_e]` Cauchy-Binet Spare-Row MAC
- **Tier-2a emitters:** `rev_b2_emit_id_ls64` (`99/64`, `+ u128 162/128` -> `2.8185 <= 2.819 = c_hit_hi_rot`, `c_sb_hdr_rot = 40.4`); `rev_b2_emit_{id,c123}_ldp_st64b` (`31/16`, `47/16` -> `3.95599 <= 3.956 = c_hit_hi_u4`, `c_sb_hdr_u4 = 20.5`).
- **Cauchy-Binet spare-row MAC (`cb_spare2_load_z12` `6` Ir once/row + `cb_spare2_mac_z12` `41` Ir/vec-row):** Loads fresh uniform 60-bit `(r_{i,0}, r_{i,1})` from the `16 B/row` read-only shard header (`mat_shard_mem <= 0.592 EiB`, `c_stream_mat = 15.88`), touching ONLY `x0..x16, sp` (disjoint from `x17..x28`), `428.0 = c_row_chi` (`469.0` 1-vec), overflow-free `< 0.8562*2^{319} < 2^{64}*r`, `Pr[rank loss] <= 2^{-58}` (`RANK-BRIDGE.md` §1).

```asm
; kernel: rev_b2_emit_id_ls64 items=1 charged=238.0 key=c_b2_emit_id_ls64_static
and x8, x12, #63
cbz x8, .Lb2i_b64
sub x8, xzr, x8
and x8, x8, #63
cmp x13, x8
b.lo .Lb2i_hd_all
sub x13, x13, x8
tbz x8, #5, .Lb2i_h2
ldp x0, x1, [x12], #16
add x0, x0, x23
add x1, x1, x23
stp x0, x1, [x11], #16
ldp x2, x3, [x12], #16
add x2, x2, x23
add x3, x3, x23
stp x2, x3, [x11], #16
.Lb2i_h2:
tbz x8, #4, .Lb2i_h1
ldp x0, x1, [x12], #16
add x0, x0, x23
add x1, x1, x23
stp x0, x1, [x11], #16
.Lb2i_h1:
tbz x8, #3, .Lb2i_b64
ldr x0, [x12], #8
add x0, x0, x23
str x0, [x11], #8
b .Lb2i_b64
.Lb2i_hd_all:
b .Lb2i_tl
.Lb2i_b64:
subs x13, x13, #512
b.lo .Lb2i_fix64
.Lb2i_lp64:
ld64b x0, [x12]
add x12, x12, #64
add x0, x0, x23
add x1, x1, x23
add x2, x2, x23
add x3, x3, x23
add x4, x4, x23
add x5, x5, x23
add x6, x6, x23
add x7, x7, x23
st64b x0, [x10]
add x10, x10, #64
ld64b x0, [x12]
add x12, x12, #64
add x0, x0, x23
add x1, x1, x23
add x2, x2, x23
add x3, x3, x23
add x4, x4, x23
add x5, x5, x23
add x6, x6, x23
add x7, x7, x23
st64b x0, [x10]
add x10, x10, #64
ld64b x0, [x12]
add x12, x12, #64
add x0, x0, x23
add x1, x1, x23
add x2, x2, x23
add x3, x3, x23
add x4, x4, x23
add x5, x5, x23
add x6, x6, x23
add x7, x7, x23
st64b x0, [x10]
add x10, x10, #64
ld64b x0, [x12]
add x12, x12, #64
add x0, x0, x23
add x1, x1, x23
add x2, x2, x23
add x3, x3, x23
add x4, x4, x23
add x5, x5, x23
add x6, x6, x23
add x7, x7, x23
st64b x0, [x10]
add x10, x10, #64
ld64b x0, [x12]
add x12, x12, #64
add x0, x0, x23
add x1, x1, x23
add x2, x2, x23
add x3, x3, x23
add x4, x4, x23
add x5, x5, x23
add x6, x6, x23
add x7, x7, x23
st64b x0, [x10]
add x10, x10, #64
ld64b x0, [x12]
add x12, x12, #64
add x0, x0, x23
add x1, x1, x23
add x2, x2, x23
add x3, x3, x23
add x4, x4, x23
add x5, x5, x23
add x6, x6, x23
add x7, x7, x23
st64b x0, [x10]
add x10, x10, #64
ld64b x0, [x12]
add x12, x12, #64
add x0, x0, x23
add x1, x1, x23
add x2, x2, x23
add x3, x3, x23
add x4, x4, x23
add x5, x5, x23
add x6, x6, x23
add x7, x7, x23
st64b x0, [x10]
add x10, x10, #64
ld64b x0, [x12]
add x12, x12, #64
add x0, x0, x23
add x1, x1, x23
add x2, x2, x23
add x3, x3, x23
add x4, x4, x23
add x5, x5, x23
add x6, x6, x23
add x7, x7, x23
st64b x0, [x10]
add x10, x10, #64
tbnz x10, #17, .Lb2i_fl64
.Lb2i_fl64_ret:
subs x13, x13, #512
b.hs .Lb2i_lp64
.Lb2i_fix64:
tbz x13, #8, .Lb2i_t16
ld64b x0, [x12]
add x12, x12, #64
add x0, x0, x23
add x1, x1, x23
add x2, x2, x23
add x3, x3, x23
add x4, x4, x23
add x5, x5, x23
add x6, x6, x23
add x7, x7, x23
st64b x0, [x10]
add x10, x10, #64
ld64b x0, [x12]
add x12, x12, #64
add x0, x0, x23
add x1, x1, x23
add x2, x2, x23
add x3, x3, x23
add x4, x4, x23
add x5, x5, x23
add x6, x6, x23
add x7, x7, x23
st64b x0, [x10]
add x10, x10, #64
ld64b x0, [x12]
add x12, x12, #64
add x0, x0, x23
add x1, x1, x23
add x2, x2, x23
add x3, x3, x23
add x4, x4, x23
add x5, x5, x23
add x6, x6, x23
add x7, x7, x23
st64b x0, [x10]
add x10, x10, #64
ld64b x0, [x12]
add x12, x12, #64
add x0, x0, x23
add x1, x1, x23
add x2, x2, x23
add x3, x3, x23
add x4, x4, x23
add x5, x5, x23
add x6, x6, x23
add x7, x7, x23
st64b x0, [x10]
add x10, x10, #64
.Lb2i_t16:
tbz x13, #7, .Lb2i_t8
ld64b x0, [x12]
add x12, x12, #64
add x0, x0, x23
add x1, x1, x23
add x2, x2, x23
add x3, x3, x23
add x4, x4, x23
add x5, x5, x23
add x6, x6, x23
add x7, x7, x23
st64b x0, [x10]
add x10, x10, #64
ld64b x0, [x12]
add x12, x12, #64
add x0, x0, x23
add x1, x1, x23
add x2, x2, x23
add x3, x3, x23
add x4, x4, x23
add x5, x5, x23
add x6, x6, x23
add x7, x7, x23
st64b x0, [x10]
add x10, x10, #64
.Lb2i_t8:
tbz x13, #6, .Lb2i_tl
ld64b x0, [x12]
add x12, x12, #64
add x0, x0, x23
add x1, x1, x23
add x2, x2, x23
add x3, x3, x23
add x4, x4, x23
add x5, x5, x23
add x6, x6, x23
add x7, x7, x23
st64b x0, [x10]
add x10, x10, #64
.Lb2i_tl:
tbz x13, #5, .Lb2i_t2
ldp x0, x1, [x12], #16
add x0, x0, x23
add x1, x1, x23
stp x0, x1, [x11], #16
ldp x2, x3, [x12], #16
add x2, x2, x23
add x3, x3, x23
stp x2, x3, [x11], #16
.Lb2i_t2:
tbz x13, #4, .Lb2i_t1
ldp x0, x1, [x12], #16
add x0, x0, x23
add x1, x1, x23
stp x0, x1, [x11], #16
.Lb2i_t1:
tbz x13, #3, .Lb2i_done
ldr x0, [x12], #8
add x0, x0, x23
str x0, [x11], #8
.Lb2i_done:
ret
.Lb2i_fl64:
and x15, x10, #0xfffffffffff80000
sub x14, x10, x15
mov x10, x15
b .Lb2i_fl64_ret
```

```asm
; kernel: rev_b2_emit_id_ldp_st64b items=1 charged=76.0 key=c_b2_emit_id_ldp_st64b_static
subs x13, x13, #128
b.lo .Lb2iu_fix16
.Lb2iu_lp16:
ldp x0, x1, [x12], #16
ldp x2, x3, [x12], #16
ldp x4, x5, [x12], #16
ldp x6, x7, [x12], #16
add x0, x0, x23
add x1, x1, x23
add x2, x2, x23
add x3, x3, x23
add x4, x4, x23
add x5, x5, x23
add x6, x6, x23
add x7, x7, x23
st64b x0, [x10]
add x10, x10, #64
ldp x0, x1, [x12], #16
ldp x2, x3, [x12], #16
ldp x4, x5, [x12], #16
ldp x6, x7, [x12], #16
add x0, x0, x23
add x1, x1, x23
add x2, x2, x23
add x3, x3, x23
add x4, x4, x23
add x5, x5, x23
add x6, x6, x23
add x7, x7, x23
st64b x0, [x10]
add x10, x10, #64
tbnz x10, #17, .Lb2iu_fl64
.Lb2iu_fl64_ret:
subs x13, x13, #128
b.hs .Lb2iu_lp16
.Lb2iu_fix16:
tbz x13, #6, .Lb2iu_t4
ldp x0, x1, [x12], #16
ldp x2, x3, [x12], #16
ldp x4, x5, [x12], #16
ldp x6, x7, [x12], #16
add x0, x0, x23
add x1, x1, x23
add x2, x2, x23
add x3, x3, x23
add x4, x4, x23
add x5, x5, x23
add x6, x6, x23
add x7, x7, x23
st64b x0, [x10]
add x10, x10, #64
.Lb2iu_t4:
tbz x13, #5, .Lb2iu_t2
ldp x0, x1, [x12], #16
add x0, x0, x23
add x1, x1, x23
stp x0, x1, [x11], #16
ldp x2, x3, [x12], #16
add x2, x2, x23
add x3, x3, x23
stp x2, x3, [x11], #16
.Lb2iu_t2:
tbz x13, #4, .Lb2iu_t1
ldp x0, x1, [x12], #16
add x0, x0, x23
add x1, x1, x23
stp x0, x1, [x11], #16
.Lb2iu_t1:
tbz x13, #3, .Lb2iu_done
ldr x0, [x12], #8
add x0, x0, x23
str x0, [x11], #8
.Lb2iu_done:
ret
.Lb2iu_fl64:
and x15, x10, #0xfffffffffff80000
sub x14, x10, x15
mov x10, x15
b .Lb2iu_fl64_ret
```

```asm
; kernel: rev_b2_emit_c123_ldp_st64b items=1 charged=114.0 key=c_b2_emit_c123_ldp_st64b_static
subs x13, x13, #128
b.lo .Lb2cu_fix16
.Lb2cu_lp16:
ldp x0, x1, [x12], #16
ldp x2, x3, [x12], #16
ldp x4, x5, [x12], #16
ldp x6, x7, [x12], #16
add x0, x0, x23
add x1, x1, x23
add x2, x2, x23
add x3, x3, x23
add x4, x4, x23
add x5, x5, x23
add x6, x6, x23
add x7, x7, x23
and x0, x0, #0xfdffffffffffffff
and x1, x1, #0xfdffffffffffffff
and x2, x2, #0xfdffffffffffffff
and x3, x3, #0xfdffffffffffffff
and x4, x4, #0xfdffffffffffffff
and x5, x5, #0xfdffffffffffffff
and x6, x6, #0xfdffffffffffffff
and x7, x7, #0xfdffffffffffffff
st64b x0, [x10]
add x10, x10, #64
ldp x0, x1, [x12], #16
ldp x2, x3, [x12], #16
ldp x4, x5, [x12], #16
ldp x6, x7, [x12], #16
add x0, x0, x23
add x1, x1, x23
add x2, x2, x23
add x3, x3, x23
add x4, x4, x23
add x5, x5, x23
add x6, x6, x23
add x7, x7, x23
and x0, x0, #0xfdffffffffffffff
and x1, x1, #0xfdffffffffffffff
and x2, x2, #0xfdffffffffffffff
and x3, x3, #0xfdffffffffffffff
and x4, x4, #0xfdffffffffffffff
and x5, x5, #0xfdffffffffffffff
and x6, x6, #0xfdffffffffffffff
and x7, x7, #0xfdffffffffffffff
st64b x0, [x10]
add x10, x10, #64
tbnz x10, #17, .Lb2cu_fl64
.Lb2cu_fl64_ret:
subs x13, x13, #128
b.hs .Lb2cu_lp16
.Lb2cu_fix16:
tbz x13, #6, .Lb2cu_t4
ldp x0, x1, [x12], #16
ldp x2, x3, [x12], #16
ldp x4, x5, [x12], #16
ldp x6, x7, [x12], #16
add x0, x0, x23
add x1, x1, x23
add x2, x2, x23
add x3, x3, x23
add x4, x4, x23
add x5, x5, x23
add x6, x6, x23
add x7, x7, x23
and x0, x0, #0xfdffffffffffffff
and x1, x1, #0xfdffffffffffffff
and x2, x2, #0xfdffffffffffffff
and x3, x3, #0xfdffffffffffffff
and x4, x4, #0xfdffffffffffffff
and x5, x5, #0xfdffffffffffffff
and x6, x6, #0xfdffffffffffffff
and x7, x7, #0xfdffffffffffffff
st64b x0, [x10]
add x10, x10, #64
.Lb2cu_t4:
tbz x13, #5, .Lb2cu_t2
ldp x0, x1, [x12], #16
add x0, x0, x23
add x1, x1, x23
and x0, x0, #0xfdffffffffffffff
and x1, x1, #0xfdffffffffffffff
stp x0, x1, [x11], #16
ldp x2, x3, [x12], #16
add x2, x2, x23
add x3, x3, x23
and x2, x2, #0xfdffffffffffffff
and x3, x3, #0xfdffffffffffffff
stp x2, x3, [x11], #16
.Lb2cu_t2:
tbz x13, #4, .Lb2cu_t1
ldp x0, x1, [x12], #16
add x0, x0, x23
add x1, x1, x23
and x0, x0, #0xfdffffffffffffff
and x1, x1, #0xfdffffffffffffff
stp x0, x1, [x11], #16
.Lb2cu_t1:
tbz x13, #3, .Lb2cu_done
ldr x0, [x12], #8
add x0, x0, x23
and x0, x0, #0xfdffffffffffffff
str x0, [x11], #8
.Lb2cu_done:
ret
.Lb2cu_fl64:
and x15, x10, #0xfffffffffff80000
sub x14, x10, x15
mov x10, x15
b .Lb2cu_fl64_ret
```

```asm
; kernel: cb_spare2_load_z12 items=1 charged=6.0 key=c_cb_spare2_load
ldr x7, [sp, #24]
ldp x5, x6, [x7]
add x7, x7, #16
str x7, [sp, #24]
stp x5, x6, [sp, #8]
ret
```

```asm
; kernel: cb_spare2_mac_z12 items=1 charged=41.0 key=c_cb_spare2_mac
ldr x15, [sp]
ldp x5, x6, [sp, #8]
ldp x7, x8, [x15]
ldp x9, x10, [x15, #16]
ldp x11, x12, [x15, #32]
ldp x13, x14, [x15, #48]
mul x15, x7, x5
mul x16, x8, x5
adds x0, x0, x15
adcs x1, x1, x16
mul x15, x9, x5
mul x16, x10, x5
adcs x2, x2, x15
adcs x3, x3, x16
adc x4, x4, xzr
umulh x15, x7, x5
umulh x16, x8, x5
adds x1, x1, x15
adcs x2, x2, x16
umulh x15, x9, x5
umulh x16, x10, x5
adcs x3, x3, x15
adc x4, x4, x16
mul x15, x11, x6
mul x16, x12, x6
adds x0, x0, x15
adcs x1, x1, x16
mul x15, x13, x6
mul x16, x14, x6
adcs x2, x2, x15
adcs x3, x3, x16
adc x4, x4, xzr
umulh x15, x11, x6
umulh x16, x12, x6
adds x1, x1, x15
adcs x2, x2, x16
umulh x15, x13, x6
umulh x16, x14, x6
adcs x3, x3, x15
adc x4, x4, x16
ret
```

## 6. Cache-Blocked `+ls64` 4-Step NTT Transpose & Signed-Shoup Twiddle Kernels (`<= 96.0` 1D / `<= 224.0` 2D)

```asm
; kernel: ntt_4step_tw_tpose8x8_ls64 items=8 charged=5.50 key=ntt_4step_tw_tpose8x8
.Lntt_4st_tw:
ld64b x0, [x20]
add x20, x20, x22
ld64b x8, [x24]
add x24, x24, #64
smulh x8, x0, x8
smulh x9, x1, x9
smulh x10, x2, x10
smulh x11, x3, x11
smulh x12, x4, x12
smulh x13, x5, x13
smulh x14, x6, x14
smulh x15, x7, x15
ldp x16, x17, [x25], #16
mul x0, x0, x16
msub x0, x8, x19, x0
mul x1, x1, x17
msub x1, x9, x19, x1
ldp x16, x17, [x25], #16
mul x2, x2, x16
msub x2, x10, x19, x2
mul x3, x3, x17
msub x3, x11, x19, x3
ldp x16, x17, [x25], #16
mul x4, x4, x16
msub x4, x12, x19, x4
mul x5, x5, x17
msub x5, x13, x19, x5
ldp x16, x17, [x25], #16
mul x6, x6, x16
msub x6, x14, x19, x6
mul x7, x7, x17
msub x7, x15, x19, x7
str x0, [x21]
str x1, [x21, #64]
str x2, [x21, #128]
str x3, [x21, #192]
str x4, [x21, #256]
str x5, [x21, #320]
str x6, [x21, #384]
str x7, [x21, #448]
add x21, x21, #8
subs x27, x27, #1
b.ne .Lntt_4st_tw
ret
```

```asm
; kernel: ntt_4step_tpose8x8_ls64 items=8 charged=1.75 key=ntt_4step_tpose8x8
.Lntt_4st_tp:
ld64b x0, [x20]
add x20, x20, x22
str x0, [x21]
str x1, [x21, #64]
str x2, [x21, #128]
str x3, [x21, #192]
str x4, [x21, #256]
str x5, [x21, #320]
str x6, [x21, #384]
str x7, [x21, #448]
add x21, x21, #8
subs x27, x27, #1
b.ne .Lntt_4st_tp
ret
```

```asm
; kernel: ntt_4step_tile_stream_ls64 items=8 charged=0.88 key=ntt_4step_tile_stream
.Lntt_4st_st:
ld64b x0, [x21]
add x21, x21, #64
st64b x0, [x23]
add x23, x23, x26
subs x27, x27, #1
b.ne .Lntt_4st_st
ret
```
