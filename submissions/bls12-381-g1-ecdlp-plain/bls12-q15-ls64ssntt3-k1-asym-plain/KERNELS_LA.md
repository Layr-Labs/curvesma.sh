# Kernels Part 2: Build, Montgomery CIOS, NTT/Lehmer, `Z[zeta_12]` Block Wiedemann, and Descent

### 1.7 `64B`-Aligned `LD64B`/`ST64B` + In-Place `uint64_t pos[]/STADD` Dense Build (`c_list_a_w1 = 11.00`, `c_list_a_b2 = 13.00`, `c_lbkt = 1.688`, `bld_ovh = [2.25, 2.95]`, `<= 5.879 EiB`)
Precomputed `sub_chords[]` (`<= 0.055 EiB`) + `fib_carry[]` stream `G_120` canonical `a`-orbits with constant `Delta a_0 in {2, 4}` preserving 2-adic class `cls(a)` and overflow-free 64-bit modular addition (`p < 2^{64}`). In-place `uint64_t pos[0..B]` (`8*N_{a,k} < 2^{61} << 2^{64}`) runs `rev_b2_memset_ff_u64` (`0.28125`), `STADD` hist (`5.50`/`6.50`), `rev_build_prefix_u64_8x` (`1.40625`; sum `1.6875 <= 1.688`), and `LD64B` scatter (`5.50`/`6.50`), keeping `W_B=1` 1-owner RAM `<= 5.879 EiB < 16.000 EiB` (`STORAGE.md`):

```asm
; kernel: rev_b2_build_subchord_hdr items=1 charged=12.0 key=c_bld_sub_hdr
ldr x0, [x_sc], #8
tbnz x0, #63, .Lbld_upd_fib
.Lbld_sub_go:
ubfx x1, x0, #0, #10
ldr x2, [x_tab0, x1, lsl #3]
sub x3, x_p, x2
subs x1, x_kbase, x3
add x2, x_kbase, x2
csel x_k, x1, x2, hs
ubfx x_cnt, x0, #10, #10
tst x0, #0x100000
csel x_d, x_d4, x_d2, ne
csel x_pms, x_pms4, x_pms2, ne
```
```asm
; kernel: rev_b2_build_fiber_hdr items=1 charged=9.0 key=c_bld_fib_hdr
.Lbld_upd_fib:
tbnz x0, #62, .Lbld_upd_carry
ubfx x1, x0, #24, #10
ldr x2, [x_tab1, x1, lsl #3]
sub x3, x_p, x2
subs x1, x_klvl2, x3
add x2, x_klvl2, x2
csel x_kbase, x1, x2, hs
b .Lbld_sub_go
.Lbld_upd_carry:
```

```asm
; kernel: rev_b2_build_hist_w1_stadd items=8 charged=5.50 key=c_bld_hist_w1
.Lbhw1:
subs x8, x7, x_pms
add x9, x7, x_d
csel x0, x8, x9, hs
add x10, x_hist, x0, lsl #3
stadd x_eight, [x10]
subs x8, x0, x_pms
add x9, x0, x_d
csel x1, x8, x9, hs
add x10, x_hist, x1, lsl #3
stadd x_eight, [x10]
subs x8, x1, x_pms
add x9, x1, x_d
csel x2, x8, x9, hs
add x10, x_hist, x2, lsl #3
stadd x_eight, [x10]
subs x8, x2, x_pms
add x9, x2, x_d
csel x3, x8, x9, hs
add x10, x_hist, x3, lsl #3
stadd x_eight, [x10]
subs x8, x3, x_pms
add x9, x3, x_d
csel x4, x8, x9, hs
add x10, x_hist, x4, lsl #3
stadd x_eight, [x10]
subs x8, x4, x_pms
add x9, x4, x_d
csel x5, x8, x9, hs
add x10, x_hist, x5, lsl #3
stadd x_eight, [x10]
subs x8, x5, x_pms
add x9, x5, x_d
csel x6, x8, x9, hs
add x10, x_hist, x6, lsl #3
stadd x_eight, [x10]
subs x8, x6, x_pms
add x9, x6, x_d
csel x7, x8, x9, hs
add x10, x_hist, x7, lsl #3
stadd x_eight, [x10]
st64b x0, [x_kbuf]
add x_kbuf, x_kbuf, #64
subs x_cnt, x_cnt, #8
b.hs .Lbhw1
```
```asm
; kernel: rev_b2_build_scatter_w1_u8 items=8 charged=5.50 key=c_bld_scat_w1
.Lscw1:
ld64b x0, [x_kbuf]
add x_kbuf, x_kbuf, #64
orr x9, x_om, x0, lsl #58
ldr x10, [x_pos, x0, lsl #3]
str x9, [x10], #8
str x10, [x_pos, x0, lsl #3]
add x_om, x_om, #1
orr x9, x_om, x1, lsl #58
ldr x10, [x_pos, x1, lsl #3]
str x9, [x10], #8
str x10, [x_pos, x1, lsl #3]
add x_om, x_om, #1
orr x9, x_om, x2, lsl #58
ldr x10, [x_pos, x2, lsl #3]
str x9, [x10], #8
str x10, [x_pos, x2, lsl #3]
add x_om, x_om, #1
orr x9, x_om, x3, lsl #58
ldr x10, [x_pos, x3, lsl #3]
str x9, [x10], #8
str x10, [x_pos, x3, lsl #3]
add x_om, x_om, #1
orr x9, x_om, x4, lsl #58
ldr x10, [x_pos, x4, lsl #3]
str x9, [x10], #8
str x10, [x_pos, x4, lsl #3]
add x_om, x_om, #1
orr x9, x_om, x5, lsl #58
ldr x10, [x_pos, x5, lsl #3]
str x9, [x10], #8
str x10, [x_pos, x5, lsl #3]
add x_om, x_om, #1
orr x9, x_om, x6, lsl #58
ldr x10, [x_pos, x6, lsl #3]
str x9, [x10], #8
str x10, [x_pos, x6, lsl #3]
add x_om, x_om, #1
orr x9, x_om, x7, lsl #58
ldr x10, [x_pos, x7, lsl #3]
str x9, [x10], #8
str x10, [x_pos, x7, lsl #3]
add x_om, x_om, #1
subs x_cnt, x_cnt, #8
b.ne .Lscw1
```
```asm
; kernel: rev_b2_build_hist_u8_stadd items=8 charged=6.50 key=c_bld_hist
.Lbh8:
subs x8, x7, x_pms
add x9, x7, x_d
csel x0, x8, x9, hs
bic x10, x0, #7
add x10, x_hist, x10
stadd x_eight, [x10]
subs x8, x0, x_pms
add x9, x0, x_d
csel x1, x8, x9, hs
bic x10, x1, #7
add x10, x_hist, x10
stadd x_eight, [x10]
subs x8, x1, x_pms
add x9, x1, x_d
csel x2, x8, x9, hs
bic x10, x2, #7
add x10, x_hist, x10
stadd x_eight, [x10]
subs x8, x2, x_pms
add x9, x2, x_d
csel x3, x8, x9, hs
bic x10, x3, #7
add x10, x_hist, x10
stadd x_eight, [x10]
subs x8, x3, x_pms
add x9, x3, x_d
csel x4, x8, x9, hs
bic x10, x4, #7
add x10, x_hist, x10
stadd x_eight, [x10]
subs x8, x4, x_pms
add x9, x4, x_d
csel x5, x8, x9, hs
bic x10, x5, #7
add x10, x_hist, x10
stadd x_eight, [x10]
subs x8, x5, x_pms
add x9, x5, x_d
csel x6, x8, x9, hs
bic x10, x6, #7
add x10, x_hist, x10
stadd x_eight, [x10]
subs x8, x6, x_pms
add x9, x6, x_d
csel x7, x8, x9, hs
bic x10, x7, #7
add x10, x_hist, x10
stadd x_eight, [x10]
st64b x0, [x_kbuf]
add x_kbuf, x_kbuf, #64
subs x_cnt, x_cnt, #8
b.hs .Lbh8
```
```asm
; kernel: rev_build_prefix_u64_8x items=64 charged=1.41 key=c_lbkt_pre
.Lpre8:
ld64b x0, [x_pos]
add x9, x8, x0
add x10, x9, x1
add x11, x10, x2
add x12, x11, x3
add x13, x12, x4
add x14, x13, x5
add x15, x14, x6
st64b x8, [x_pos]
add x8, x15, x7
add x_pos, x_pos, #64
ld64b x0, [x_pos]
add x9, x8, x0
add x10, x9, x1
add x11, x10, x2
add x12, x11, x3
add x13, x12, x4
add x14, x13, x5
add x15, x14, x6
st64b x8, [x_pos]
add x8, x15, x7
add x_pos, x_pos, #64
ld64b x0, [x_pos]
add x9, x8, x0
add x10, x9, x1
add x11, x10, x2
add x12, x11, x3
add x13, x12, x4
add x14, x13, x5
add x15, x14, x6
st64b x8, [x_pos]
add x8, x15, x7
add x_pos, x_pos, #64
ld64b x0, [x_pos]
add x9, x8, x0
add x10, x9, x1
add x11, x10, x2
add x12, x11, x3
add x13, x12, x4
add x14, x13, x5
add x15, x14, x6
st64b x8, [x_pos]
add x8, x15, x7
add x_pos, x_pos, #64
ld64b x0, [x_pos]
add x9, x8, x0
add x10, x9, x1
add x11, x10, x2
add x12, x11, x3
add x13, x12, x4
add x14, x13, x5
add x15, x14, x6
st64b x8, [x_pos]
add x8, x15, x7
add x_pos, x_pos, #64
ld64b x0, [x_pos]
add x9, x8, x0
add x10, x9, x1
add x11, x10, x2
add x12, x11, x3
add x13, x12, x4
add x14, x13, x5
add x15, x14, x6
st64b x8, [x_pos]
add x8, x15, x7
add x_pos, x_pos, #64
ld64b x0, [x_pos]
add x9, x8, x0
add x10, x9, x1
add x11, x10, x2
add x12, x11, x3
add x13, x12, x4
add x14, x13, x5
add x15, x14, x6
st64b x8, [x_pos]
add x8, x15, x7
add x_pos, x_pos, #64
ld64b x0, [x_pos]
add x9, x8, x0
add x10, x9, x1
add x11, x10, x2
add x12, x11, x3
add x13, x12, x4
add x14, x13, x5
add x15, x14, x6
st64b x8, [x_pos]
add x8, x15, x7
add x_pos, x_pos, #64
subs x_cnt, x_cnt, #64
b.ne .Lpre8
```
```asm
; kernel: rev_b2_build_scatter_r1_u8 items=8 charged=6.50 key=c_bld_scat
.Lsc8:
ld64b x0, [x_kbuf]
add x_kbuf, x_kbuf, #64
bic x8, x0, #7
orr x9, x_om, x0, lsl #58
ldr x10, [x_pos, x8]
str x9, [x10], #8
str x10, [x_pos, x8]
add x_om, x_om, #1
bic x8, x1, #7
orr x9, x_om, x1, lsl #58
ldr x10, [x_pos, x8]
str x9, [x10], #8
str x10, [x_pos, x8]
add x_om, x_om, #1
bic x8, x2, #7
orr x9, x_om, x2, lsl #58
ldr x10, [x_pos, x8]
str x9, [x10], #8
str x10, [x_pos, x8]
add x_om, x_om, #1
bic x8, x3, #7
orr x9, x_om, x3, lsl #58
ldr x10, [x_pos, x8]
str x9, [x10], #8
str x10, [x_pos, x8]
add x_om, x_om, #1
bic x8, x4, #7
orr x9, x_om, x4, lsl #58
ldr x10, [x_pos, x8]
str x9, [x10], #8
str x10, [x_pos, x8]
add x_om, x_om, #1
bic x8, x5, #7
orr x9, x_om, x5, lsl #58
ldr x10, [x_pos, x8]
str x9, [x10], #8
str x10, [x_pos, x8]
add x_om, x_om, #1
bic x8, x6, #7
orr x9, x_om, x6, lsl #58
ldr x10, [x_pos, x8]
str x9, [x10], #8
str x10, [x_pos, x8]
add x_om, x_om, #1
bic x8, x7, #7
orr x9, x_om, x7, lsl #58
ldr x10, [x_pos, x8]
str x9, [x10], #8
str x10, [x_pos, x8]
add x_om, x_om, #1
subs x_cnt, x_cnt, #8
b.ne .Lsc8
```
```asm
; kernel: rev_b2_memset_ff_u64 items=64 charged=0.29 key=c_memset_dir
.Lmff64:
st64b x0, [x_slot]
add x_slot, x_slot, #64
st64b x0, [x_slot]
add x_slot, x_slot, #64
st64b x0, [x_slot]
add x_slot, x_slot, #64
st64b x0, [x_slot]
add x_slot, x_slot, #64
st64b x0, [x_slot]
add x_slot, x_slot, #64
st64b x0, [x_slot]
add x_slot, x_slot, #64
st64b x0, [x_slot]
add x_slot, x_slot, #64
st64b x0, [x_slot]
add x_slot, x_slot, #64
subs x_cnt, x_cnt, #512
b.ne .Lmff64
```
*(Inactive Direct-1 Tier 2c build block `rev_b2_build_direct1_u8` omitted: `p_g = [61.1, 61.1] == p_dir`.)*
*(Inactive Direct-1 Tier 2c build block `rev_b2_build_direct1_ovf` omitted: `p_g = [61.1, 61.1] == p_dir`.)*

*(Continuation of `KERNELS.md`; all ASM blocks are parsed and verified together by `audit_cm.py`.)*

## 2. Exact 5-Limb Baseline Scalar ARMv8-A CIOS Montgomery Multiplication (`MONT5 = 280.0`, `279` Opcodes, AAPCS64-Compliant)
One complete carry-exact, shift-included two-chain CIOS outer round executes **`48`** baseline scalar ARMv8-A opcodes (`5 x 48 = 240` across 5 unrolled rounds) + **`39`** AAPCS64 callee-saved `x19..x27` prologue/epilogue (`sub sp, sp, #80` / `add sp, sp, #80` explicit frame allocation; exact fixed argument register assignment **`x_a = x5, x_b = x6, x_n0 = x7, x_out = x8, x_p = x9`**, so `x_a = x5` and `x_p = x9` are consumed before the 5 rounds reuse `x5` and `x9` as scratch while `x_b = x6, x_n0 = x7, x_out = x8` remain untouched!) + load/zero-init/final-sub/store opcodes = **`279 <= 280.0 = MONT5`** Ir (inlined macro without `ret` uses `278` ops, or `279` ops as an internal leaf routine; bit-exactness of this exact 279-opcode register machine is verified LIVE on 32 random 320-bit `(a, b, p)` triples inside `audit_cm.py`):
```asm
; kernel: mont5_cios_round items=1 charged=48.0 key=mont5_round
ldr x5, [x_b], #8
mul x10, x0, x5
mul x11, x1, x5
mul x12, x2, x5
mul x13, x3, x5
mul x14, x4, x5
adds x15, x15, x10
adcs x16, x16, x11
adcs x17, x17, x12
adcs x27, x27, x13
adcs x19, x19, x14
adcs x20, x20, xzr
adc x21, xzr, xzr
umulh x10, x0, x5
umulh x11, x1, x5
umulh x12, x2, x5
umulh x13, x3, x5
umulh x14, x4, x5
adds x16, x16, x10
adcs x17, x17, x11
adcs x27, x27, x12
adcs x19, x19, x13
adcs x20, x20, x14
adc x21, x21, xzr
mul x9, x15, x_n0
mul x10, x9, x22
mul x11, x9, x23
mul x12, x9, x24
mul x13, x9, x25
mul x14, x9, x26
adds xzr, x15, x10
adcs x15, x16, x11
adcs x16, x17, x12
adcs x17, x27, x13
adcs x27, x19, x14
adcs x19, x20, xzr
adc x20, x21, xzr
umulh x10, x9, x22
umulh x11, x9, x23
umulh x12, x9, x24
umulh x13, x9, x25
umulh x14, x9, x26
adds x15, x15, x10
adcs x16, x16, x11
adcs x17, x17, x12
adcs x27, x27, x13
adcs x19, x19, x14
adc x20, x20, xzr
```
```asm
; kernel: mont5_cios_epilogue items=1 charged=39.0 key=mont5_epi
sub sp, sp, #80
stp x19, x20, [sp, #0]
stp x21, x22, [sp, #16]
stp x23, x24, [sp, #32]
stp x25, x26, [sp, #48]
str x27, [sp, #64]
ldp x0, x1, [x_a, #0]
ldp x2, x3, [x_a, #16]
ldr x4, [x_a, #32]
ldp x22, x23, [x_p, #0]
ldp x24, x25, [x_p, #16]
ldr x26, [x_p, #32]
mov x15, #0
mov x16, #0
mov x17, #0
mov x27, #0
mov x19, #0
mov x20, #0
subs x10, x15, x22
sbcs x11, x16, x23
sbcs x12, x17, x24
sbcs x13, x27, x25
sbcs x14, x19, x26
sbcs xzr, x20, xzr
csel x15, x10, x15, hs
csel x16, x11, x16, hs
csel x17, x12, x17, hs
csel x27, x13, x27, hs
csel x19, x14, x19, hs
stp x15, x16, [x_out, #0]
stp x17, x27, [x_out, #16]
str x19, [x_out, #32]
ldp x19, x20, [sp, #0]
ldp x21, x22, [sp, #16]
ldp x23, x24, [sp, #32]
ldp x25, x26, [sp, #48]
ldr x27, [sp, #64]
add sp, sp, #80
ret
```
Total exact AAPCS64-compliant `MONT5 = 5 * 48 + 39 = 279 <= 280.0` Ir.

## 2b. Exact 2-Limb Baseline Scalar ARMv8.0-A CIOS Montgomery Multiplication (`mont2_cios`, `47 <= 48.00` Ir Charged for `L = 2`; `mont3_cios` `95 <= 108.00` & `mont4_cios` `159 <= 192.00` in `KERNELS_NTT.md`)
For small composite ECM branches (`<= 128` bits, `L_min = 2` in `q15_ecm16.py`, eliminating the `5`-limb floor inflation), `mulmod_instr(nbits, l_min=2)` charges the conservative Stage-4 descent/ECM envelope `MONT5_desc * (2/5)^2 = 300.0 * 4 / 25 = 48.00` Ir (`12*L^2` uniform envelope distinct from `cm_models.MONT5 = 280.0` backed by `mont5_cios = 279 <= 280.0` in collection/Stage B/LA; `L = 2` CIOS executes in **`47 <= 48.00` Ir**!). Inputs `(a0, a1, b0, b1, n0, n1, n0inv)` reside in AAPCS64 caller-saved registers `x0..x6` (zero stack spills, zero callee-saved registers, zero banned ops, disjoint GPRs `x0..x15`), returning `a * b * 2^{-128} mod N` in `x0:x1` (`0 <= t < 2N < 2^129` after both rounds for every 128-bit odd modulus `N <= 2^128 - 1`, verified bit-exactly LIVE in `cm_models.verify_kernels_symbolic` across edge moduli `2^128 - 1, 2^127 + 1, 3` and `64` random 128-bit odd moduli):
```asm
; kernel: mont2_cios items=1 charged=48.0 key=mont2_cios
mul x7, x0, x2
umulh x8, x0, x2
mul x9, x1, x2
umulh x10, x1, x2
adds x8, x8, x9
adc x9, x10, xzr
mul x11, x7, x6
mul x12, x11, x4
umulh x13, x11, x4
mul x14, x11, x5
umulh x15, x11, x5
adds xzr, x7, x12
adcs x7, x8, x14
adcs x8, x9, xzr
adc x9, xzr, xzr
adds x7, x7, x13
adcs x8, x8, x15
adc x9, x9, xzr
mul x10, x0, x3
umulh x11, x0, x3
mul x12, x1, x3
umulh x13, x1, x3
adds x7, x7, x10
adcs x8, x8, x12
adcs x9, x9, xzr
adc x10, xzr, xzr
adds x8, x8, x11
adcs x9, x9, x13
adc x10, x10, xzr
mul x11, x7, x6
mul x12, x11, x4
umulh x13, x11, x4
mul x14, x11, x5
umulh x15, x11, x5
adds xzr, x7, x12
adcs x7, x8, x14
adcs x8, x9, xzr
adc x9, x10, xzr
adds x7, x7, x13
adcs x8, x8, x15
adc x9, x9, xzr
subs x10, x7, x4
sbcs x11, x8, x5
sbcs xzr, x9, xzr
csel x0, x10, x7, hs
csel x1, x11, x8, hs
ret
```
## 3. Schoolbook Cyclotomic Norms, 4-Prime 62-Bit NTT (`fft_F`), Stage B, & `H-ECM`
- **Schoolbook scalar norms (`mul_LL = 8 L_1 L_2 + 4(L_1+L_2)`):** Vandermonde bounds (`|g_j| < 2^{92.68}`, `|f_j| < 2^{88.36}`, `unitdomain.py`) give `_nk_g_only = 5,768 <= 6,500` Ir and `_nk_f_only = 18,976 <= 20,000` Ir.
- **4-Prime 62b Shoup NTT (`ntt62_butterfly`: `18/2 = 9.0` Ir/el/prime -> `108.0 <= 168.0` in `fft_F`) & Garner CRT (`<= 90 << 220`):** `p_i = c_i*2^53 + 1`, `c_i in {269, 276, 305, 309}` (`NTT4_PROD = 2^{244.70}`), Barrett MAC `17 <= 24` ops, verified live with `srt_toy`:
```asm
; kernel: ntt62_butterfly items=2 charged=10.0 key=ntt62_elem_prime
.Lntt:
ldr x0, [x_u]
ldr x1, [x_v]
ldp x2, x3, [x_w], #16
mul x4, x1, x2
umulh x5, x1, x3
msub x4, x5, x_p, x4
subs x6, x4, x_p
csel x4, x6, x4, hs
add x7, x0, x4
subs x8, x7, x_p
csel x7, x8, x7, hs
subs x9, x0, x4
add x10, x9, x_p
csel x9, x9, x10, hs
str x7, [x_u], #8
str x9, [x_v], #8
subs x_cnt, x_cnt, #1
b.ne .Lntt
```
- **Active `2^{49}` Signed-Shoup NTT3 (`KERNELS_NTT.md`, `27.46875 <= 27.50`, `c_cof = 0.76740`) & `lehmer32_step` (`29/2 = 14.5 <= 16.0`):**
```asm
; kernel: lehmer32_step items=2 charged=16.0 key=lehmer32_step_op
.Lleh_loop:
cbz x1, .Lleh_done
udiv x9, x0, x1
msub x10, x9, x1, x0
madd x11, x9, x4, x2
madd x12, x9, x5, x3
cmp x10, x12
b.lo .Lleh_done
sub x8, x1, x10
add x13, x4, x11
cmp x8, x13
b.lo .Lleh_done
cbz x10, .Lleh_done
udiv x9, x1, x10
msub x14, x9, x10, x1
madd x15, x9, x11, x4
madd x16, x9, x12, x5
cmp x14, x15
b.lo .Lleh_done
sub x8, x10, x14
add x13, x12, x16
cmp x8, x13
b.lo .Lleh_done
mov x0, x10
mov x1, x14
mov x2, x11
mov x3, x12
mov x4, x15
mov x5, x16
b .Lleh_loop
.Lleh_done:
```
- **Stage B & Descent `H-ECM` (`proof.md` §3, `DESCENT.md` §3):** Single-tier `[77.00]` 2-stage `f`-batch + `g`-batch 1D/2D-56b Cached-Z NTT3 (`c_cof_2d_upper_live = 0.76740`, `524,288` owners) + deterministic zero-ECM sharded `band_split` (`92.1676 <= 92.1677` u, `<= 13.850 EiB`); Stage-4 descent uses `T_{26}` + Random Brent-Suyama-12 Kronecker-NTT3 BLS Stage-2 `H-ECM` (`MONT5_desc = 300.0`, `RAM <= 1.464 GiB`, `q15_ecm16.py`, `q15_ecm_ntt3.py`).

## 4. `Z[zeta_12]` Block Wiedemann Kernels (`16`-Vec `LD64B` SpMV + Horner-Barrett + Zero-Drop Cauchy-Binet)
`16`-vec `512B`-aligned `LD64B` SpMV (`<= 5.592 EiB` dense, `<= 1.789 EiB` proj, `<= 0.592 EiB` shards, `c_stream_mat = 15.88 / 255.00`, `k5_live = 8.6474 <= 9.22`, `k5_horner_live = 11.2013 <= 11.25`, `c_row_chi = 428.0 / 469.0`):
- **`unit_run_4vec4_z12` & `_neg` (`102/16 = 6.375` Ir/vec-entry, `22` GPRs, ZERO `x18/x29/x30`, `0` spills):** Pre-scaled byte offset `col * 512` added to `x21 = x_base + 64 * pair_idx` (ping-pong native, 0 copies); 8 columns x 2 vectors loaded via `64B`-aligned `LD64B` into limbs `x0..x7` (with `x6` holding limb 2 of the second vector) and accumulated into 2 signed 5-limb accs (`x8..x17`), tails priced inside `c_row_chi = 428.0` (`469.0` 1-vec):
```asm
; kernel: unit_run_4vec4_wrap items=1 charged=4.0 key=unit_run_4vec4_wrap
subs x20, x20, #8
b.lo .Lrun4_tail
.Lrun4_tail:
adds x20, x20, #8
b.eq .Lrun4_done
.Lrun4_done:
```
```asm
; kernel: unit_run_4vec4_z12 items=16 charged=6.40 key=unit_run_4vec4
.Lrun4v4:
ldp x22, x23, [x19], #16
add x22, x21, x22
ld64b x0, [x22]
adds x8, x8, x0
adcs x9, x9, x1
adcs x10, x10, x2
adcs x11, x11, x3
adc x12, x12, xzr
adds x13, x13, x4
adcs x14, x14, x5
adcs x15, x15, x6
adcs x16, x16, x7
adc x17, x17, xzr
add x23, x21, x23
ld64b x0, [x23]
adds x8, x8, x0
adcs x9, x9, x1
adcs x10, x10, x2
adcs x11, x11, x3
adc x12, x12, xzr
adds x13, x13, x4
adcs x14, x14, x5
adcs x15, x15, x6
adcs x16, x16, x7
adc x17, x17, xzr
ldp x22, x23, [x19], #16
add x22, x21, x22
ld64b x0, [x22]
adds x8, x8, x0
adcs x9, x9, x1
adcs x10, x10, x2
adcs x11, x11, x3
adc x12, x12, xzr
adds x13, x13, x4
adcs x14, x14, x5
adcs x15, x15, x6
adcs x16, x16, x7
adc x17, x17, xzr
add x23, x21, x23
ld64b x0, [x23]
adds x8, x8, x0
adcs x9, x9, x1
adcs x10, x10, x2
adcs x11, x11, x3
adc x12, x12, xzr
adds x13, x13, x4
adcs x14, x14, x5
adcs x15, x15, x6
adcs x16, x16, x7
adc x17, x17, xzr
ldp x22, x23, [x19], #16
add x22, x21, x22
ld64b x0, [x22]
adds x8, x8, x0
adcs x9, x9, x1
adcs x10, x10, x2
adcs x11, x11, x3
adc x12, x12, xzr
adds x13, x13, x4
adcs x14, x14, x5
adcs x15, x15, x6
adcs x16, x16, x7
adc x17, x17, xzr
add x23, x21, x23
ld64b x0, [x23]
adds x8, x8, x0
adcs x9, x9, x1
adcs x10, x10, x2
adcs x11, x11, x3
adc x12, x12, xzr
adds x13, x13, x4
adcs x14, x14, x5
adcs x15, x15, x6
adcs x16, x16, x7
adc x17, x17, xzr
ldp x22, x23, [x19], #16
add x22, x21, x22
ld64b x0, [x22]
adds x8, x8, x0
adcs x9, x9, x1
adcs x10, x10, x2
adcs x11, x11, x3
adc x12, x12, xzr
adds x13, x13, x4
adcs x14, x14, x5
adcs x15, x15, x6
adcs x16, x16, x7
adc x17, x17, xzr
add x23, x21, x23
ld64b x0, [x23]
adds x8, x8, x0
adcs x9, x9, x1
adcs x10, x10, x2
adcs x11, x11, x3
adc x12, x12, xzr
adds x13, x13, x4
adcs x14, x14, x5
adcs x15, x15, x6
adcs x16, x16, x7
adc x17, x17, xzr
subs x20, x20, #8
b.hs .Lrun4v4
```
```asm
; kernel: unit_run_4vec4_neg_z12 items=16 charged=6.40 key=unit_run_4vec4_neg
.Lrun4v4n:
ldp x22, x23, [x19], #16
add x22, x21, x22
ld64b x0, [x22]
subs x8, x8, x0
sbcs x9, x9, x1
sbcs x10, x10, x2
sbcs x11, x11, x3
sbc x12, x12, xzr
subs x13, x13, x4
sbcs x14, x14, x5
sbcs x15, x15, x6
sbcs x16, x16, x7
sbc x17, x17, xzr
add x23, x21, x23
ld64b x0, [x23]
subs x8, x8, x0
sbcs x9, x9, x1
sbcs x10, x10, x2
sbcs x11, x11, x3
sbc x12, x12, xzr
subs x13, x13, x4
sbcs x14, x14, x5
sbcs x15, x15, x6
sbcs x16, x16, x7
sbc x17, x17, xzr
ldp x22, x23, [x19], #16
add x22, x21, x22
ld64b x0, [x22]
subs x8, x8, x0
sbcs x9, x9, x1
sbcs x10, x10, x2
sbcs x11, x11, x3
sbc x12, x12, xzr
subs x13, x13, x4
sbcs x14, x14, x5
sbcs x15, x15, x6
sbcs x16, x16, x7
sbc x17, x17, xzr
add x23, x21, x23
ld64b x0, [x23]
subs x8, x8, x0
sbcs x9, x9, x1
sbcs x10, x10, x2
sbcs x11, x11, x3
sbc x12, x12, xzr
subs x13, x13, x4
sbcs x14, x14, x5
sbcs x15, x15, x6
sbcs x16, x16, x7
sbc x17, x17, xzr
ldp x22, x23, [x19], #16
add x22, x21, x22
ld64b x0, [x22]
subs x8, x8, x0
sbcs x9, x9, x1
sbcs x10, x10, x2
sbcs x11, x11, x3
sbc x12, x12, xzr
subs x13, x13, x4
sbcs x14, x14, x5
sbcs x15, x15, x6
sbcs x16, x16, x7
sbc x17, x17, xzr
add x23, x21, x23
ld64b x0, [x23]
subs x8, x8, x0
sbcs x9, x9, x1
sbcs x10, x10, x2
sbcs x11, x11, x3
sbc x12, x12, xzr
subs x13, x13, x4
sbcs x14, x14, x5
sbcs x15, x15, x6
sbcs x16, x16, x7
sbc x17, x17, xzr
ldp x22, x23, [x19], #16
add x22, x21, x22
ld64b x0, [x22]
subs x8, x8, x0
sbcs x9, x9, x1
sbcs x10, x10, x2
sbcs x11, x11, x3
sbc x12, x12, xzr
subs x13, x13, x4
sbcs x14, x14, x5
sbcs x15, x15, x6
sbcs x16, x16, x7
sbc x17, x17, xzr
add x23, x21, x23
ld64b x0, [x23]
subs x8, x8, x0
sbcs x9, x9, x1
sbcs x10, x10, x2
sbcs x11, x11, x3
sbc x12, x12, xzr
subs x13, x13, x4
sbcs x14, x14, x5
sbcs x15, x15, x6
sbcs x16, x16, x7
sbc x17, x17, xzr
subs x20, x20, #8
b.hs .Lrun4v4n
```
- **Hybrid 1-Limb `|u|` Horner-Barrett + Unconditional Zero-Drop Cauchy-Binet (`row_fold6_a3_z12` `19` + `row_fold6_a2_z12` `19` + `row_fold6_a1_z12` `19` + `row_fold6_a0_z12` `19` + `row_fold6_store_z12` `2` = `78` + `2 * row_red5_mid_z12` `60` + `2 * row_red5_pos_z12` `80` + `3 * row_horner_u_mul_z12` `51` = `269` Ir + `cb_spare2_load_z12` `6` once/row + `cb_spare2_mac_z12` `41` Ir/vec-row):**
  Production `audit_algebra.py` pins `chi(zeta_12) = U_BLS % R_BLS = -|u| mod R_BLS` (`p = u mod r`, `tau_eq_frob1`, `r = R_BLS = Phi_12(u) = |u|^4 - |u|^2 + 1 = 0x73eda753299d7d483339d80809a1d80553bda402fffe5bfeffffffff00000001 < 0.90570 * 2^{255}`, `|u| = 0xd201000000010000 = 0.820328 * 2^{64}`). Evaluating `sum_{k=0}^5 B_k (-|u|)^k mod r` folds the 6 signed 5-limb buckets `[x_b, #0..#232]` (`|B_k| <= 4096*255*(r-1) < 2^{20.03} * r`) with `BIAS = 2^{23} * r` at `[x_r, #32..#64]` into 4 strictly positive 5-limb accumulators in `(0, 2^{24}*r) < 2^{279}` in exact interleaved Horner sequence (`row_fold6_a3_z12` -> `row_red5_mid_z12` -> `row_fold6_a2_z12` -> `row_horner_u_mul_z12` -> `row_red5_mid_z12` -> `row_fold6_a1_z12` -> `row_horner_u_mul_z12` -> `row_red5_pos_z12` -> `row_fold6_a0_z12` -> `row_horner_u_mul_z12` -> `cb_spare2_mac_z12` -> `row_red5_pos_z12` -> `row_fold6_store_z12`; `78` fold/store ops across 5 explicit non-clobbering fragment blocks, zero spills, `28/28` GPRs). Stages 0 and 1 reduce via 1-sub `row_red5_mid_z12` (`30` ops, exact `Fraction` induction `t_2 < 1.194993 * r < 2^{256}`); stage 2 reduces strictly into `[0, r)` via 2-sub `row_red5_pos_z12` (`40` ops) so that adding the 60-bit Cauchy-Binet spare-row term `2 * (2^{60} - 1) * (r - 1)` in `cb_spare2_mac_z12` (`KERNELS_NTT.md`) at stage 3 stays strictly `< 0.8562 * 2^{319} < 2^{64} * r` before the final `row_red5_pos_z12` (`40` ops) produces canonical `t_0 in [0, r)` (`ls64_ntt_verifiers.py::verify_la_ls64_and_arith_live` + `ls64_ntt_verifiers.py::verify_cb_spare2_mac_live`, `256/256` chained trials + 319-bit adversarial witness verified live).
```asm
; kernel: row_fold6_a3_z12 items=1 charged=19.0 key=row_fold6_a3
.Lfold_a3:
ldp x0, x1, [x_r, #32]
ldp x2, x3, [x_r, #48]
ldr x4, [x_r, #64]
ldp x5, x6, [x_b, #120]
ldp x7, x8, [x_b, #136]
ldr x9, [x_b, #152]
subs x0, x0, x5
sbcs x1, x1, x6
sbcs x2, x2, x7
sbcs x3, x3, x8
sbc x4, x4, x9
ldp x5, x6, [x_b, #200]
ldp x7, x8, [x_b, #216]
ldr x9, [x_b, #232]
subs x0, x0, x5
sbcs x1, x1, x6
sbcs x2, x2, x7
sbcs x3, x3, x8
sbc x4, x4, x9
```
```asm
; kernel: row_fold6_a2_z12 items=1 charged=19.0 key=row_fold6_a2
.Lfold_a2:
ldp x14, x15, [x_r, #32]
ldp x16, x17, [x_r, #48]
ldr x19, [x_r, #64]
ldp x5, x6, [x_b, #80]
ldp x7, x8, [x_b, #96]
ldr x9, [x_b, #112]
adds x14, x14, x5
adcs x15, x15, x6
adcs x16, x16, x7
adcs x17, x17, x8
adc x19, x19, x9
ldp x5, x6, [x_b, #160]
ldp x7, x8, [x_b, #176]
ldr x9, [x_b, #192]
adds x14, x14, x5
adcs x15, x15, x6
adcs x16, x16, x7
adcs x17, x17, x8
adc x19, x19, x9
```
```asm
; kernel: row_fold6_a1_z12 items=1 charged=19.0 key=row_fold6_a1
.Lfold_a1:
ldp x14, x15, [x_r, #32]
ldp x16, x17, [x_r, #48]
ldr x19, [x_r, #64]
ldp x5, x6, [x_b, #200]
ldp x7, x8, [x_b, #216]
ldr x9, [x_b, #232]
adds x14, x14, x5
adcs x15, x15, x6
adcs x16, x16, x7
adcs x17, x17, x8
adc x19, x19, x9
ldp x5, x6, [x_b, #40]
ldp x7, x8, [x_b, #56]
ldr x9, [x_b, #72]
subs x14, x14, x5
sbcs x15, x15, x6
sbcs x16, x16, x7
sbcs x17, x17, x8
sbc x19, x19, x9
```
```asm
; kernel: row_fold6_a0_z12 items=1 charged=19.0 key=row_fold6_a0
.Lfold_a0:
ldp x14, x15, [x_r, #32]
ldp x16, x17, [x_r, #48]
ldr x19, [x_r, #64]
ldp x5, x6, [x_b, #0]
ldp x7, x8, [x_b, #16]
ldr x9, [x_b, #32]
adds x14, x14, x5
adcs x15, x15, x6
adcs x16, x16, x7
adcs x17, x17, x8
adc x19, x19, x9
ldp x5, x6, [x_b, #160]
ldp x7, x8, [x_b, #176]
ldr x9, [x_b, #192]
subs x14, x14, x5
sbcs x15, x15, x6
sbcs x16, x16, x7
sbcs x17, x17, x8
sbc x19, x19, x9
```
```asm
; kernel: row_fold6_store_z12 items=1 charged=2.0 key=row_fold6_store
.Lfold_store:
stp x0, x1, [x_out, #0]
stp x2, x3, [x_out, #16]
```
```asm
; kernel: row_horner_u_mul_z12 items=1 charged=17.0 key=row_horner_u_mul
mul x6, x0, x_u
mul x7, x1, x_u
mul x8, x2, x_u
mul x9, x3, x_u
umulh x10, x0, x_u
umulh x11, x1, x_u
umulh x12, x2, x_u
umulh x13, x3, x_u
adds x7, x7, x10
adcs x8, x8, x11
adcs x9, x9, x12
adc x13, x13, xzr
adds x0, x6, x14
adcs x1, x7, x15
adcs x2, x8, x16
adcs x3, x9, x17
adc x4, x13, x19
```
```asm
; kernel: row_red5_pos_z12 items=1 charged=40.0 key=row_red5_pos
lsl x5, x4, #1
orr x5, x5, x3, lsr #63
umulh x6, x5, x_mu
add x5, x5, x6
mul x6, x5, x22
mul x7, x5, x23
mul x8, x5, x24
mul x9, x5, x25
umulh x10, x5, x22
umulh x11, x5, x23
umulh x12, x5, x24
umulh x13, x5, x25
adds x7, x7, x10
adcs x8, x8, x11
adcs x9, x9, x12
adc x13, x13, xzr
subs x0, x0, x6
sbcs x1, x1, x7
sbcs x2, x2, x8
sbcs x3, x3, x9
sbc x4, x4, x13
subs x6, x0, x22
sbcs x7, x1, x23
sbcs x8, x2, x24
sbcs x9, x3, x25
sbcs x10, x4, xzr
csel x0, x6, x0, hs
csel x1, x7, x1, hs
csel x2, x8, x2, hs
csel x3, x9, x3, hs
csel x4, x10, x4, hs
subs x6, x0, x22
sbcs x7, x1, x23
sbcs x8, x2, x24
sbcs x9, x3, x25
sbcs xzr, x4, xzr
csel x0, x6, x0, hs
csel x1, x7, x1, hs
csel x2, x8, x2, hs
csel x3, x9, x3, hs
```
```asm
; kernel: row_red5_mid_z12 items=1 charged=30.0 key=row_red5_mid
lsl x5, x4, #1
orr x5, x5, x3, lsr #63
umulh x6, x5, x_mu
add x5, x5, x6
mul x6, x5, x22
mul x7, x5, x23
mul x8, x5, x24
mul x9, x5, x25
umulh x10, x5, x22
umulh x11, x5, x23
umulh x12, x5, x24
umulh x13, x5, x25
adds x7, x7, x10
adcs x8, x8, x11
adcs x9, x9, x12
adc x13, x13, xzr
subs x0, x0, x6
sbcs x1, x1, x7
sbcs x2, x2, x8
sbcs x3, x3, x9
sbc x4, x4, x13
subs x6, x0, x22
sbcs x7, x1, x23
sbcs x8, x2, x24
sbcs x9, x3, x25
sbcs xzr, x4, xzr
csel x0, x6, x0, hs
csel x1, x7, x1, hs
csel x2, x8, x2, hs
csel x3, x9, x3, hs
```
- **Sign-Split `4x` Unrolled `LD64B` 2-Vec `gen_run1_2v_z12` (`c_b > 0`) & `gen_run1_2v_neg_z12` (`c_b < 0`) (`152/8 = 19.00` Ir/vec-entry, `27 <= 29` GPRs avoiding `x18/x29/x30`, `0` spills; live-emulated verbatim in `ls64_ntt_verifiers.py`):** Each bucket splits non-unit scalar updates (`1 <= |c_b| <= 255`, provisioned up to `nonunit_ub = 0.185` covering `2^22..2^29` ladder points and `1 - (eu_29 - 2*se) = 0.179985`, stored as 1-byte `uint8_t` magnitudes loaded via `ldrb w22, [x23], #1`) into positive and negative sub-lists, executed as spill-free `64B`-aligned `LD64B` `2`-vec `u4` passes (`152 / 8 = 19.00` Ir/vec-entry; **`k5_live = ceil(eu_lo * 6.375 + (1 - eu_lo) * 19.00) = 8.6474 <= 9.22 = k5_charged` Ir**, `+0.572` Ir headroom; even at `nonunit_ub = 0.185`, `0.815 * 6.375 + 0.185 * 19.00 <= 8.7107 <= 9.22`):
```asm
; kernel: gen_run1_2v_z12 items=8 charged=19.00 key=gen_run1_2v_coord
.Lgen2v:
ldp x8, x28, [x21], #16
add x8, x9, x8
ld64b x0, [x8]
ldrb w22, [x23], #1
mul x8, x0, x22
mul x25, x1, x22
mul x26, x2, x22
mul x27, x3, x22
adds x10, x10, x8
adcs x11, x11, x25
adcs x12, x12, x26
adcs x13, x13, x27
adc x14, x14, xzr
umulh x8, x0, x22
umulh x25, x1, x22
umulh x26, x2, x22
umulh x27, x3, x22
adds x11, x11, x8
adcs x12, x12, x25
adcs x13, x13, x26
adc x14, x14, x27
mul x8, x4, x22
mul x25, x5, x22
mul x26, x6, x22
mul x27, x7, x22
adds x15, x15, x8
adcs x16, x16, x25
adcs x17, x17, x26
adcs x19, x19, x27
adc x20, x20, xzr
umulh x8, x4, x22
umulh x25, x5, x22
umulh x26, x6, x22
umulh x27, x7, x22
adds x16, x16, x8
adcs x17, x17, x25
adcs x19, x19, x26
adc x20, x20, x27
add x8, x9, x28
ld64b x0, [x8]
ldrb w22, [x23], #1
mul x8, x0, x22
mul x25, x1, x22
mul x26, x2, x22
mul x27, x3, x22
adds x10, x10, x8
adcs x11, x11, x25
adcs x12, x12, x26
adcs x13, x13, x27
adc x14, x14, xzr
umulh x8, x0, x22
umulh x25, x1, x22
umulh x26, x2, x22
umulh x27, x3, x22
adds x11, x11, x8
adcs x12, x12, x25
adcs x13, x13, x26
adc x14, x14, x27
mul x8, x4, x22
mul x25, x5, x22
mul x26, x6, x22
mul x27, x7, x22
adds x15, x15, x8
adcs x16, x16, x25
adcs x17, x17, x26
adcs x19, x19, x27
adc x20, x20, xzr
umulh x8, x4, x22
umulh x25, x5, x22
umulh x26, x6, x22
umulh x27, x7, x22
adds x16, x16, x8
adcs x17, x17, x25
adcs x19, x19, x26
adc x20, x20, x27
ldp x8, x28, [x21], #16
add x8, x9, x8
ld64b x0, [x8]
ldrb w22, [x23], #1
mul x8, x0, x22
mul x25, x1, x22
mul x26, x2, x22
mul x27, x3, x22
adds x10, x10, x8
adcs x11, x11, x25
adcs x12, x12, x26
adcs x13, x13, x27
adc x14, x14, xzr
umulh x8, x0, x22
umulh x25, x1, x22
umulh x26, x2, x22
umulh x27, x3, x22
adds x11, x11, x8
adcs x12, x12, x25
adcs x13, x13, x26
adc x14, x14, x27
mul x8, x4, x22
mul x25, x5, x22
mul x26, x6, x22
mul x27, x7, x22
adds x15, x15, x8
adcs x16, x16, x25
adcs x17, x17, x26
adcs x19, x19, x27
adc x20, x20, xzr
umulh x8, x4, x22
umulh x25, x5, x22
umulh x26, x6, x22
umulh x27, x7, x22
adds x16, x16, x8
adcs x17, x17, x25
adcs x19, x19, x26
adc x20, x20, x27
add x8, x9, x28
ld64b x0, [x8]
ldrb w22, [x23], #1
mul x8, x0, x22
mul x25, x1, x22
mul x26, x2, x22
mul x27, x3, x22
adds x10, x10, x8
adcs x11, x11, x25
adcs x12, x12, x26
adcs x13, x13, x27
adc x14, x14, xzr
umulh x8, x0, x22
umulh x25, x1, x22
umulh x26, x2, x22
umulh x27, x3, x22
adds x11, x11, x8
adcs x12, x12, x25
adcs x13, x13, x26
adc x14, x14, x27
mul x8, x4, x22
mul x25, x5, x22
mul x26, x6, x22
mul x27, x7, x22
adds x15, x15, x8
adcs x16, x16, x25
adcs x17, x17, x26
adcs x19, x19, x27
adc x20, x20, xzr
umulh x8, x4, x22
umulh x25, x5, x22
umulh x26, x6, x22
umulh x27, x7, x22
adds x16, x16, x8
adcs x17, x17, x25
adcs x19, x19, x26
adc x20, x20, x27
subs x24, x24, #4
b.hs .Lgen2v
```
```asm
; kernel: gen_run1_2v_neg_z12 items=8 charged=19.00 key=gen_run1_2v_neg_coord
.Lgen2vn:
ldp x8, x28, [x21], #16
add x8, x9, x8
ld64b x0, [x8]
ldrb w22, [x23], #1
mul x8, x0, x22
mul x25, x1, x22
mul x26, x2, x22
mul x27, x3, x22
subs x10, x10, x8
sbcs x11, x11, x25
sbcs x12, x12, x26
sbcs x13, x13, x27
sbc x14, x14, xzr
umulh x8, x0, x22
umulh x25, x1, x22
umulh x26, x2, x22
umulh x27, x3, x22
subs x11, x11, x8
sbcs x12, x12, x25
sbcs x13, x13, x26
sbc x14, x14, x27
mul x8, x4, x22
mul x25, x5, x22
mul x26, x6, x22
mul x27, x7, x22
subs x15, x15, x8
sbcs x16, x16, x25
sbcs x17, x17, x26
sbcs x19, x19, x27
sbc x20, x20, xzr
umulh x8, x4, x22
umulh x25, x5, x22
umulh x26, x6, x22
umulh x27, x7, x22
subs x16, x16, x8
sbcs x17, x17, x25
sbcs x19, x19, x26
sbc x20, x20, x27
add x8, x9, x28
ld64b x0, [x8]
ldrb w22, [x23], #1
mul x8, x0, x22
mul x25, x1, x22
mul x26, x2, x22
mul x27, x3, x22
subs x10, x10, x8
sbcs x11, x11, x25
sbcs x12, x12, x26
sbcs x13, x13, x27
sbc x14, x14, xzr
umulh x8, x0, x22
umulh x25, x1, x22
umulh x26, x2, x22
umulh x27, x3, x22
subs x11, x11, x8
sbcs x12, x12, x25
sbcs x13, x13, x26
sbc x14, x14, x27
mul x8, x4, x22
mul x25, x5, x22
mul x26, x6, x22
mul x27, x7, x22
subs x15, x15, x8
sbcs x16, x16, x25
sbcs x17, x17, x26
sbcs x19, x19, x27
sbc x20, x20, xzr
umulh x8, x4, x22
umulh x25, x5, x22
umulh x26, x6, x22
umulh x27, x7, x22
subs x16, x16, x8
sbcs x17, x17, x25
sbcs x19, x19, x26
sbc x20, x20, x27
ldp x8, x28, [x21], #16
add x8, x9, x8
ld64b x0, [x8]
ldrb w22, [x23], #1
mul x8, x0, x22
mul x25, x1, x22
mul x26, x2, x22
mul x27, x3, x22
subs x10, x10, x8
sbcs x11, x11, x25
sbcs x12, x12, x26
sbcs x13, x13, x27
sbc x14, x14, xzr
umulh x8, x0, x22
umulh x25, x1, x22
umulh x26, x2, x22
umulh x27, x3, x22
subs x11, x11, x8
sbcs x12, x12, x25
sbcs x13, x13, x26
sbc x14, x14, x27
mul x8, x4, x22
mul x25, x5, x22
mul x26, x6, x22
mul x27, x7, x22
subs x15, x15, x8
sbcs x16, x16, x25
sbcs x17, x17, x26
sbcs x19, x19, x27
sbc x20, x20, xzr
umulh x8, x4, x22
umulh x25, x5, x22
umulh x26, x6, x22
umulh x27, x7, x22
subs x16, x16, x8
sbcs x17, x17, x25
sbcs x19, x19, x26
sbc x20, x20, x27
add x8, x9, x28
ld64b x0, [x8]
ldrb w22, [x23], #1
mul x8, x0, x22
mul x25, x1, x22
mul x26, x2, x22
mul x27, x3, x22
subs x10, x10, x8
sbcs x11, x11, x25
sbcs x12, x12, x26
sbcs x13, x13, x27
sbc x14, x14, xzr
umulh x8, x0, x22
umulh x25, x1, x22
umulh x26, x2, x22
umulh x27, x3, x22
subs x11, x11, x8
sbcs x12, x12, x25
sbcs x13, x13, x26
sbc x14, x14, x27
mul x8, x4, x22
mul x25, x5, x22
mul x26, x6, x22
mul x27, x7, x22
subs x15, x15, x8
sbcs x16, x16, x25
sbcs x17, x17, x26
sbcs x19, x19, x27
sbc x20, x20, xzr
umulh x8, x4, x22
umulh x25, x5, x22
umulh x26, x6, x22
umulh x27, x7, x22
subs x16, x16, x8
sbcs x17, x17, x25
sbcs x19, x19, x26
sbc x20, x20, x27
subs x24, x24, #4
b.hs .Lgen2vn
```
- **Explicit 1-Vector Horner Kernels (`unit_run_1vec4_z12` / `_neg`: `70/8 = 8.75 <= 8.75` Ir/entry; `gen_run1_1v_z12` / `_neg`: `88/4 = 22.00 <= 22.00` Ir/entry with caller-side non-empty `cbz x24` precondition `x24 >= 1` -> `k5_horner_live = 11.2013 <= 11.25 = k5_horner_charged`):** Reuses the EXACT SAME read-only sparse-matrix shards (`512*j` stored byte offsets for the `16`-vec `512 B/slot` dense vector `X[]`) on the `32 B/slot` 1-vector Horner dense buffer via **`add x7, x6, x7, lsr #4`** (`(512*j) >> 4 = 32*j` exact byte offset, ZERO matrix re-encoding, ZERO offset-shift bug!), live-emulated verbatim in `ls64_ntt_verifiers.py`:
```asm
; kernel: unit_run_1vec4_z12 items=8 charged=8.75 key=unit_run_1vec4
.Lrun1v4:
ldp x7, x13, [x4], #16
add x7, x6, x7, lsr #4
ldp x0, x1, [x7, #0]
ldp x2, x3, [x7, #16]
adds x8, x8, x0
adcs x9, x9, x1
adcs x10, x10, x2
adcs x11, x11, x3
adc x12, x12, xzr
add x13, x6, x13, lsr #4
ldp x0, x1, [x13, #0]
ldp x2, x3, [x13, #16]
adds x8, x8, x0
adcs x9, x9, x1
adcs x10, x10, x2
adcs x11, x11, x3
adc x12, x12, xzr
ldp x7, x13, [x4], #16
add x7, x6, x7, lsr #4
ldp x0, x1, [x7, #0]
ldp x2, x3, [x7, #16]
adds x8, x8, x0
adcs x9, x9, x1
adcs x10, x10, x2
adcs x11, x11, x3
adc x12, x12, xzr
add x13, x6, x13, lsr #4
ldp x0, x1, [x13, #0]
ldp x2, x3, [x13, #16]
adds x8, x8, x0
adcs x9, x9, x1
adcs x10, x10, x2
adcs x11, x11, x3
adc x12, x12, xzr
ldp x7, x13, [x4], #16
add x7, x6, x7, lsr #4
ldp x0, x1, [x7, #0]
ldp x2, x3, [x7, #16]
adds x8, x8, x0
adcs x9, x9, x1
adcs x10, x10, x2
adcs x11, x11, x3
adc x12, x12, xzr
add x13, x6, x13, lsr #4
ldp x0, x1, [x13, #0]
ldp x2, x3, [x13, #16]
adds x8, x8, x0
adcs x9, x9, x1
adcs x10, x10, x2
adcs x11, x11, x3
adc x12, x12, xzr
ldp x7, x13, [x4], #16
add x7, x6, x7, lsr #4
ldp x0, x1, [x7, #0]
ldp x2, x3, [x7, #16]
adds x8, x8, x0
adcs x9, x9, x1
adcs x10, x10, x2
adcs x11, x11, x3
adc x12, x12, xzr
add x13, x6, x13, lsr #4
ldp x0, x1, [x13, #0]
ldp x2, x3, [x13, #16]
adds x8, x8, x0
adcs x9, x9, x1
adcs x10, x10, x2
adcs x11, x11, x3
adc x12, x12, xzr
subs x5, x5, #8
b.hs .Lrun1v4
```
```asm
; kernel: unit_run_1vec4_neg_z12 items=8 charged=8.75 key=unit_run_1vec4_neg
.Lrun1v4n:
ldp x7, x13, [x4], #16
add x7, x6, x7, lsr #4
ldp x0, x1, [x7, #0]
ldp x2, x3, [x7, #16]
subs x8, x8, x0
sbcs x9, x9, x1
sbcs x10, x10, x2
sbcs x11, x11, x3
sbc x12, x12, xzr
add x13, x6, x13, lsr #4
ldp x0, x1, [x13, #0]
ldp x2, x3, [x13, #16]
subs x8, x8, x0
sbcs x9, x9, x1
sbcs x10, x10, x2
sbcs x11, x11, x3
sbc x12, x12, xzr
ldp x7, x13, [x4], #16
add x7, x6, x7, lsr #4
ldp x0, x1, [x7, #0]
ldp x2, x3, [x7, #16]
subs x8, x8, x0
sbcs x9, x9, x1
sbcs x10, x10, x2
sbcs x11, x11, x3
sbc x12, x12, xzr
add x13, x6, x13, lsr #4
ldp x0, x1, [x13, #0]
ldp x2, x3, [x13, #16]
subs x8, x8, x0
sbcs x9, x9, x1
sbcs x10, x10, x2
sbcs x11, x11, x3
sbc x12, x12, xzr
ldp x7, x13, [x4], #16
add x7, x6, x7, lsr #4
ldp x0, x1, [x7, #0]
ldp x2, x3, [x7, #16]
subs x8, x8, x0
sbcs x9, x9, x1
sbcs x10, x10, x2
sbcs x11, x11, x3
sbc x12, x12, xzr
add x13, x6, x13, lsr #4
ldp x0, x1, [x13, #0]
ldp x2, x3, [x13, #16]
subs x8, x8, x0
sbcs x9, x9, x1
sbcs x10, x10, x2
sbcs x11, x11, x3
sbc x12, x12, xzr
ldp x7, x13, [x4], #16
add x7, x6, x7, lsr #4
ldp x0, x1, [x7, #0]
ldp x2, x3, [x7, #16]
subs x8, x8, x0
sbcs x9, x9, x1
sbcs x10, x10, x2
sbcs x11, x11, x3
sbc x12, x12, xzr
add x13, x6, x13, lsr #4
ldp x0, x1, [x13, #0]
ldp x2, x3, [x13, #16]
subs x8, x8, x0
sbcs x9, x9, x1
sbcs x10, x10, x2
sbcs x11, x11, x3
sbc x12, x12, xzr
subs x5, x5, #8
b.hs .Lrun1v4n
```
```asm
; kernel: gen_run1_1v_z12 items=4 charged=22.00 key=gen_run1_1v_coord
.Lgen1v:
ldp x8, x25, [x21], #16
add x8, x9, x8, lsr #4
ldrb w22, [x23], #1
ldp x0, x1, [x8, #0]
ldp x2, x3, [x8, #16]
mul x4, x0, x22
mul x5, x1, x22
mul x6, x2, x22
mul x7, x3, x22
adds x10, x10, x4
adcs x11, x11, x5
adcs x12, x12, x6
adcs x13, x13, x7
adc x14, x14, xzr
umulh x4, x0, x22
umulh x5, x1, x22
umulh x6, x2, x22
umulh x7, x3, x22
adds x11, x11, x4
adcs x12, x12, x5
adcs x13, x13, x6
adc x14, x14, x7
add x8, x9, x25, lsr #4
ldrb w22, [x23], #1
ldp x0, x1, [x8, #0]
ldp x2, x3, [x8, #16]
mul x4, x0, x22
mul x5, x1, x22
mul x6, x2, x22
mul x7, x3, x22
adds x10, x10, x4
adcs x11, x11, x5
adcs x12, x12, x6
adcs x13, x13, x7
adc x14, x14, xzr
umulh x4, x0, x22
umulh x5, x1, x22
umulh x6, x2, x22
umulh x7, x3, x22
adds x11, x11, x4
adcs x12, x12, x5
adcs x13, x13, x6
adc x14, x14, x7
ldp x8, x25, [x21], #16
add x8, x9, x8, lsr #4
ldrb w22, [x23], #1
ldp x0, x1, [x8, #0]
ldp x2, x3, [x8, #16]
mul x4, x0, x22
mul x5, x1, x22
mul x6, x2, x22
mul x7, x3, x22
adds x10, x10, x4
adcs x11, x11, x5
adcs x12, x12, x6
adcs x13, x13, x7
adc x14, x14, xzr
umulh x4, x0, x22
umulh x5, x1, x22
umulh x6, x2, x22
umulh x7, x3, x22
adds x11, x11, x4
adcs x12, x12, x5
adcs x13, x13, x6
adc x14, x14, x7
add x8, x9, x25, lsr #4
ldrb w22, [x23], #1
ldp x0, x1, [x8, #0]
ldp x2, x3, [x8, #16]
mul x4, x0, x22
mul x5, x1, x22
mul x6, x2, x22
mul x7, x3, x22
adds x10, x10, x4
adcs x11, x11, x5
adcs x12, x12, x6
adcs x13, x13, x7
adc x14, x14, xzr
umulh x4, x0, x22
umulh x5, x1, x22
umulh x6, x2, x22
umulh x7, x3, x22
adds x11, x11, x4
adcs x12, x12, x5
adcs x13, x13, x6
adc x14, x14, x7
subs x24, x24, #4
b.hs .Lgen1v
```
```asm
; kernel: gen_run1_1v_neg_z12 items=4 charged=22.00 key=gen_run1_1v_neg_coord
.Lgen1vn:
ldp x8, x25, [x21], #16
add x8, x9, x8, lsr #4
ldrb w22, [x23], #1
ldp x0, x1, [x8, #0]
ldp x2, x3, [x8, #16]
mul x4, x0, x22
mul x5, x1, x22
mul x6, x2, x22
mul x7, x3, x22
subs x10, x10, x4
sbcs x11, x11, x5
sbcs x12, x12, x6
sbcs x13, x13, x7
sbc x14, x14, xzr
umulh x4, x0, x22
umulh x5, x1, x22
umulh x6, x2, x22
umulh x7, x3, x22
subs x11, x11, x4
sbcs x12, x12, x5
sbcs x13, x13, x6
sbc x14, x14, x7
add x8, x9, x25, lsr #4
ldrb w22, [x23], #1
ldp x0, x1, [x8, #0]
ldp x2, x3, [x8, #16]
mul x4, x0, x22
mul x5, x1, x22
mul x6, x2, x22
mul x7, x3, x22
subs x10, x10, x4
sbcs x11, x11, x5
sbcs x12, x12, x6
sbcs x13, x13, x7
sbc x14, x14, xzr
umulh x4, x0, x22
umulh x5, x1, x22
umulh x6, x2, x22
umulh x7, x3, x22
subs x11, x11, x4
sbcs x12, x12, x5
sbcs x13, x13, x6
sbc x14, x14, x7
ldp x8, x25, [x21], #16
add x8, x9, x8, lsr #4
ldrb w22, [x23], #1
ldp x0, x1, [x8, #0]
ldp x2, x3, [x8, #16]
mul x4, x0, x22
mul x5, x1, x22
mul x6, x2, x22
mul x7, x3, x22
subs x10, x10, x4
sbcs x11, x11, x5
sbcs x12, x12, x6
sbcs x13, x13, x7
sbc x14, x14, xzr
umulh x4, x0, x22
umulh x5, x1, x22
umulh x6, x2, x22
umulh x7, x3, x22
subs x11, x11, x4
sbcs x12, x12, x5
sbcs x13, x13, x6
sbc x14, x14, x7
add x8, x9, x25, lsr #4
ldrb w22, [x23], #1
ldp x0, x1, [x8, #0]
ldp x2, x3, [x8, #16]
mul x4, x0, x22
mul x5, x1, x22
mul x6, x2, x22
mul x7, x3, x22
subs x10, x10, x4
sbcs x11, x11, x5
sbcs x12, x12, x6
sbcs x13, x13, x7
sbc x14, x14, xzr
umulh x4, x0, x22
umulh x5, x1, x22
umulh x6, x2, x22
umulh x7, x3, x22
subs x11, x11, x4
sbcs x12, x12, x5
sbcs x13, x13, x6
sbc x14, x14, x7
subs x24, x24, #4
b.hs .Lgen1vn
```
- **Hybrid Horner-Barrett + Cauchy-Binet (`c_row_chi = 428.0 / 469.0`, `c_stream_mat = 15.88 / 255.00`, `k5_live = 8.6474 <= 9.22`, `k5_horner_live = 11.2013 <= 11.25`, `c_xproj = 64.5`):** Verified live in `audit_cm.py` (strict ceilings of exact `8.64731` and `11.20125`).
- **1-Power Frobenius-Lift Schirokauer Map (`schirokauer_4col_crt <= 2^{84.0}` Core Units, Verified Live in `audit_algebra.py`):** Since `r_bls == 13 mod 15` (`255`b, popcount `134`, `ord_15(r_bls) = 4`), `Phi_15(y)` splits into two irreducible quartics `h_1, h_2 mod r_bls`; over `h_1` (`g`: `3 x deg-4`, `f`: `1 x deg-36`) and `h_2` (`g`: `1 x deg-12`, `f`: `1 x deg-36`), every residue ring `(Z/r^2)[X]/(F)` of degree `d` admits a unique precomputed Frobenius lift `sigma` with `sigma^d = id mod r^2` and `Lambda(alpha) = (alpha^{r^d - 1} - 1)/r == sigma^{-1}(((alpha^r - sigma(alpha))/r) * sigma(alpha)^{-1}) mod r` (`20/20` live mod-`r^2` checks; on `g`'s `h_1` blocks, `(alpha^{r^4 - 1})^{r^8 + r^4 + 1} == 1 + r*Lambda_4(alpha) mod r^2` since `r^8 + r^4 + 1 == 1 mod r`, so `Lambda_{12} == Lambda_4 mod r` with exact factor `1`, verified `10/10` live). Using explicit schoolbook `R_4` (`28` `MONT8`/mul, `22` `MONT8`/sqr) at conservative 8-limb CIOS-with-spills `MONT8 = 900` Ir (`14.06 * L^2`), `f` (`deg-9` over `R_4`) takes `<= 1,400` `MONT8`/sqr and `512` `MONT8`/lin-mul (`423,696` `MONT8`/block) and `g` (`deg-3` over `R_4`) takes `<= 200` `MONT8`/sqr and `172` `MONT8`/lin-mul (`73,676` `MONT8`/block); adding an itemized `10,000,000` Ir post-power budget (Itoh-Tsujii/Frobenius inversions + `sigma`/`sigma^{-1}` + `P_chi` + `W_f, W_g` `4`-col compression, `~3.5M <= 10M` Ir) gives `905,269,600` Ir/rel (`45,263.48` core u/rel), totaling **`<= 2^{83.4371} <= 2^{84.0}` core units (`>= 1.47x` slack)** over all `<= 2^{67.9710}` collected relations.

## 5. Descent Kernels (`SIEVE_HIT = 1,150`, `BOUND_CELL = 2,600`, Bareiss LLL)
- **`dsieve16` (`SIEVE_HIT = 1,150`):** 16D `Q_CM`-Gram ellipsoid `E_16(R_gram) cap C_30 cap F_Vor(a, b)` tiled in `<= 2^{36}`-cell Fincke-Pohst slabs (`<= 128 GiB`), flat contiguous `x_0` addressing `line_base[ell] + x_0`: `650 + 64 + 120 + 260 = 1,094 <= 1,150` Ir/hit.
- **`BOUND_CELL` (`2,600`):** `bmul_6_l1` (`33` body ops, `KERNELS_NTT.md` §3) gives `1,784 + 200 = 1,984 <= 2,600` Ir/cell (`+616` slack).
- **2-Stage Pure-Int Bareiss LLL (`11/40 -> 99/100`):** `PAIR_SETUP = 2^35.2` (`2^35.06`), `LLL_NODE = 2^40.0` (`2^39.46`), `LLL_BOOT = 2^47.0` (`2^46.75`); `SCAN = 10`, `ZERO = 2`, `NORMS = 2^27`, `TDIV = 2^25`, `PRIME = 2^24`, `IDEAL = 2^35`.
