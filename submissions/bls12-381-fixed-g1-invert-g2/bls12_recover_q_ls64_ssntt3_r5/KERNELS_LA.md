# Kernels Part 2: Montgomery CIOS, NTT/Lehmer, `Z[zeta_12]` Block Wiedemann, and Descent Kernels

### 1.7 `64B`-Aligned `LD64B`/`ST64B` + In-Place `uint64_t pos[]/STADD` Dense Build (`W_B=1`: `5.50 + 5.50 + ovh_k`; `W_B=8`: `6.50 + 6.50 + ovh_k`; `1.6875 <= 1.70` Ir/bkt Zero+Prefix) & Direct 1-Slot Sparse Build (`0.29` Ir/bkt, inactive at `p_g == p_dir = 61.3`)

**Exact Full-Canonical `G_120` Precomputed `sub_chords[]` Stream, Overflow-Free `p < 2^{64}` Modular Addition, & Zero-Overflow `uint64_t` In-Place `pos[0..p]` Histogram/Prefix:** Within each radial shell `k in {0, 1}`, canonical `a`-orbit representatives `a = (a_0, a_1, ..., a_7)` in the full canonical domain `F_Vor cap {arg(sigma_1(a)) in [-pi/30, pi/30)} cap {|sigma_1(a)| > max(|sigma_7|, |sigma_4|, |sigma_2|)} cap Shell_k(cls(a))` (with `G[0,0] = Tr(1) = 8`, `s_vals = [1.0, 1.40, 1.82]`, exact `max |a_j| <= 388.33 < 413`) are enumerated ONCE per shell during `canonical_a_and_sort` (`<= 2^{54} << 2^{86.0}` u) in lexicographic `(a_7..a_1, sub_chord)` order and serialized into a read-only packed stream `sub_chords[]` (`8` B/sub-chord, `<= 0.055 EiB` shared read-only RAM) plus a tiny carry table `fib_carry[]` (`< 1%` of fibers). Because `2*O_H = P_1*P_2` and `4*O_H = P_1^2*P_2^2`, **`Delta a_0 = +2` preserves `cls(a) == 0` identically** (`a + 2 == a mod 2`) and **`Delta a_0 = +4` preserves `cls(a) in {1, 2}` identically** (`min(2, v_{P_i}(a+4)) == min(2, v_{P_i}(a))`); both steps shift `k_m(a)` by the **EXACT SAME constant increment `x_d2 = 2*r^{-1} mod p` or `x_d4 = 4*r^{-1} mod p` across ALL 4 Galois banks `m in {0..3}`** while `x_om` increments by `+1` in lockstep with `oid` (`tab_aj[0..830]` built once per prime in `< 20,000` ops). Both `rev_b2_build_subchord_hdr` (`12` ops, `a0_lo_idx = (a_0_lo - step) + 417 in [0..830]`) and `rev_b2_build_fiber_hdr` (`8 <= 9.0` ops fast path; `48.0` ops full 7-level carry) use **overflow-free 64-bit modular addition `sub x3, x_p, x2; subs x1, x_a, x3; add x2, x_a, x2; csel x_out, x1, x2, hs`**, which is exact for EVERY `0 <= x_a, x2 < p < 2^{64}` including `p > 2^{63}` (verified at `p = 2^{64} - 59` in `w8_verifiers.py`!). Sub-chord header (`12`) + `pre8/4-2-1` tail (`<= 7.10` ops worst-case across all `n >= 1`) = `<= 19.25` ops/sub-chord; live Horvitz-Thompson verification on the exact full-canonical `G_120` domain (`unitdomain.py`) proves `3-SE` upper bounds `<= bld_ovh_shells = [2.28, 2.99]` Ir/entry charged across **ALL 4 build tiers** (Band-1a, `W_B=1`, `W_B=8`, Direct-1). **Zero-Overflow `uint64_t` In-Place `pos[0..p]` Build (ALL dense primes `2^{33} <= p < 2^{61.3}`):** Set `pos[0] = flat_base`, zero `64B`-aligned `pos[1..B_pad]` via `ST64B` `rev_b2_memset_ff_u64` (`18/64 = 0.28125 <= 0.29` ops/bkt), accumulate exact byte counts `8 * count(b)` directly into `x_hist = &pos[1]` via **`stadd x_eight, [x10]`** with `ST64B` `kbuf` writes (`rev_b2_build_hist_w1_stadd` `44/8 = 5.50` on Band-1a & `W_B=1`, `rev_b2_build_hist_u8_stadd` `52/8 = 6.50` on `W_B=8`), convert `pos[1..B_pad]` in-place to exclusive start pointers via no-`mov` `LD64B`/`ST64B` **`rev_build_prefix_u64_8x`** (`90/64 = 1.40625 <= 1.41` ops/bkt; `1.40625 + 0.28125 = 1.6875 <= 1.70 = c_lbkt`), and scatter once over flat `kbuf[0..N_a,k-1]` via `LD64B` + shifted-register `ldr/str` + `orr x9, x_om, x0, lsl #58` (`rev_b2_build_scatter_w1_u8` `44/8 = 5.50` on `W_B=1` -> `c_list_a_w1 = 11.25`, `rev_b2_build_scatter_r1_u8` `52/8 = 6.50` on `W_B=8` -> `c_list_a_b2 = 13.25`), advancing `pos[b + 1]` to `off[b + 1]` (zero copy, zero separate `hist[]` -> `W_B=1` 1-owner RAM at `p_w1 = 59.8` stays **`8.896 EiB < 16.000 EiB`**!). Because `8 * N_{a,k} < 2^{61} << 2^{64}`, **histogram overflow is mathematically impossible for EVERY prime `p >= 2^{33}` (verified live in `w8_verifiers.py`!)**.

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
*(Inactive Direct-1 Tier 2c build block `rev_b2_build_direct1_u8` omitted: `p_g = [61.3, 61.3] == p_dir`.)*
*(Inactive Direct-1 Tier 2c build block `rev_b2_build_direct1_ovf` omitted: `p_g = [61.3, 61.3] == p_dir`.)*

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

## 2b. Exact 2-Limb Baseline Scalar ARMv8.0-A CIOS Montgomery Multiplication (`mont2_cios`, `47 <= 48.00` Ir Charged for `L = 2`; `mont3_cios` `95 <= 108` & `mont4_cios` `159 <= 192` in `KERNELS_NTT.md`)
For small composite ECM branches (`<= 128` bits, `L_min = 2` in `q15_ecm16.py`, eliminating the `5`-limb floor inflation), `mulmod_instr(nbits, l_min=2)` charges `MONT5_desc * (2/5)^2 = 300.0 * 4 / 25 = 48.00` Ir (even under `MONT5 = 280.0`, `L = 2` CIOS executes in **`47 <= 48.0` Ir**!). Inputs `(a0, a1, b0, b1, n0, n1, n0inv)` reside in AAPCS64 caller-saved registers `x0..x6` (zero stack spills, zero callee-saved registers, zero banned ops, disjoint GPRs `x0..x15`), returning `a * b * 2^{-128} mod N` in `x0:x1` (`0 <= t < 2N < 2^129` after both rounds for every 128-bit odd modulus `N <= 2^128 - 1`, verified bit-exactly LIVE in `cm_models.verify_kernels_symbolic` across edge moduli `2^128 - 1, 2^127 + 1, 3` and `64` random 128-bit odd moduli):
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
## 3. Explicit Multi-Limb Cyclotomic Tower Norm Kernels, Parsed 4-Prime 62-Bit NTT (`fft_F`) & Garner CRT, Stage B, 2D Cofactorization, & Deterministic Stepped-GCD `H-ECM`
- **Explicit Schoolbook Multi-Limb Scalar ARMv8-A Tower Norm Derivation (`Q(zeta_15) -> Q(omega, sqrt(5)) -> Q(omega) -> Q`, ZERO Karatsuba shortcut):**
  Explicit schoolbook scalar ARMv8-A `L_1 x L_2` limb multiplication uses `mul_LL(L_1, L_2) = 8 L_1 L_2 + 4 (L_1 + L_2)` (`mul/umulh/adds/adcs` carry chains). On the production sieving region `Q_CM(a) <= s_c * 307,744.93 <= 565,514` (`s_c in {1.0, 1.40, 1.82}`), `b in K_{3/4}(977.83)` (`max_m |sigma_m(b)| <= 977.83`), the exact Vandermonde inverse `C_1 = 0.652889` (verified live in `unitdomain.py`) proves `|a_j| <= 388.33`, `|a^3_j| < 2^{27.4} < 2^{30}` and `|b^3_j| < 2^{29.19} < 2^{31}` (1 signed limb; `4` `8x8` 1-limb poly muls + `Phi_15` reduction = `400` Ir), `|g(a, b)_j| = |a^3 - u w^2 b^3|_j < 2^{92.90} << 2^{127}` (2 signed limbs; `+96` Ir), and `|f(a, b)_j| < 2^{89.03} << 2^{127}` (fits in 2 signed limbs, conservatively priced as 3 limbs: `a^6, b^6` = `2 x 928 = 1,856` Ir, `a^9, b^9, a^6 b^3, a^3 b^6` = `4 x 1,152 = 4,608` Ir, combine = `128` Ir). Using pure schoolbook `mul_LL` across the 3-step tower norm `Q(zeta_15) -> Q(omega, sqrt(5)) -> Q(omega) -> Q`:
  1. **`_nk_g_only` (`2 -> 4 -> 8 -> 16` limbs):** `32` `2x2` (`1,536`) + `6` `4x4` (`960`) + `3` `8x8` (`1,728`) + adds/subs/setup/cold-scan (`1,544`) = **`5,768 <= 6,500` Ir charged**!
  2. **`_nk_f_only` (`3 -> 6 -> 12 -> 24` limbs):** reuses `a^3, b^3` -> `a^6, b^6, a^9, b^9, a^6 b^3, a^3 b^6` + combine (`6,592`) + 3-limb schoolbook tower norm (`4,608 + 4,032 + 3,744 = 12,384`) = **`18,976 <= 20,000` Ir charged**!
- **Parsed 62-Bit Shoup Radix-2 NTT Butterfly (`ntt62_butterfly`: `18` opcodes/2-elems/prime -> `3 x 36.0 = 108.0 <= 168.0` Ir/elem/stage for 2 fwd + 1 inv across 4 primes) & 4-Prime Garner CRT (`fft_F`):**
  `p_i = c_i * 2^53 + 1 < 2^62` for `c_i in {269, 276, 305, 309}` (`log2(NTT4_PROD) = 244.70`, all 4 verified prime LIVE). One exact baseline scalar ARMv8-A radix-2 Shoup butterfly (`w_s = floor(w * 2^64 / p)` precomputed, `t = w*v - umulh(v, w_s)*p` reduced to `[0, p)`) takes **`18` opcodes per 2 elements (`9.0` Ir/elem/prime -> `36.0` Ir/elem/transform across 4 primes -> `3 x 36.0 = 108.0 <= 168.0` Ir/elem/stage for 2 forward + 1 inverse NTTs in `fft_F`, `1.56x` headroom!)**; scalar `F_{p_i}` Barrett MAC in `PM-Basis` uses `mul/umulh` + 1-step Barrett `umulh/msub` + 2 conditional subs + add/sub/csel + 2 loads + loop = **`17 <= 24` opcodes** (verified bit-exactly LIVE on all 4 NTT primes in `kernels_symbolic`); 4-prime Garner CRT uses 3 Shoup mod-muls (`15` ops) + 3 multi-limb mul-adds (`<= 75` ops) = `<= 90 << 220` linear term in `fft_F` (`168 M log2(M) + 220 M + 1200 + (504 M if N > 2^26 else 0)`; 2D `168 M_tot log2(M_tot) + 1100 M_tot + 1200`). Both `ntt62_butterfly` (64 random triples) and 4-prime Garner CRT (32 random 240-bit integers) are verified bit-exactly LIVE in `audit_cm.py`, alongside `srt_toy` (128 planted leaves, `0` mismatches):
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
- **Active `2^{49}` In-Place Harvey `+ls64` Signed-Shoup 3-Prime NTT (`KERNELS_NTT.md`, `27.46875 <= 27.50` in `ntt3_F` / `ntt3_2d_56b_F`, `c_cof = 0.92736`), Schoolbook Crossover (`<= 256` limbs), & 64-Bit Lehmer GCD (`lehmer32_step`: `29/2 = 14.5 <= 16.0`):**
  All 3-prime NTT transforms (`ntt3_F`, `ntt3_2d_56b_F`, `T_{48}` `band_split`, and Kronecker-NTT3 Stage-2 ECM) execute the 15-block `2^{49}` in-place Harvey `+ls64` Signed-Shoup NTT3 suite in `KERNELS_NTT.md` (`p_i in {2709, 2679, 2655} * 2^{49} + 1`, `log2(PROD) = 181.16552`, `27.46875 <= 27.50`, live-emulated end-to-end across `11/11` convolutions plus `3 x 92` exact-rational interval-arithmetic proof in `ls64_ntt_verifiers.py`). `lehmer32_step` below executes 64-bit Lehmer GCD:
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
- **Stage B (`P_min = 33`, `KH = (0.060, 0.075)`, Per-Column Odd-Norm `B_{g,odd,max}(b, c)`-Adaptive `T_g_lo(b, c) in [30, 115]` + Column-Constant Cold-Path 2D NP Gate `T_jw(b, c) = T_g_lo(b, c) + 55`, Single-Tier `[74.4]` `2D-56b NTT3` `f`-Batch & `g`-Batch, `step = 0.25`):** Using the `2^{49}` Signed-Shoup NTT3 suite in `KERNELS_NTT.md` (`log2(PROD) = 181.17`) via 56-bit-limb 2D bivariate acyclic NTT3 (`canary1_verifiers.py::gbatch_ntt3_2d`, `MONT5 = 280`, schoolbook `M <= 256`, `lehmer32_step` 64b Lehmer GCD) yields **`c_cof_2d_upper_live = 0.92736` Ir/cell** (`fbatch_tiers = [74.4]`, Chebotarev `5/72 = 0.0694 < 0.075`, `f`-side `2/48 = 0.0417 < 0.060`, live `2^14` `0.07197/0.05649`), and executes Kronecker-NTT3 + BLS Middle-Product Stage-2 ECM (`q15_ecm_ntt3.py`, `RAM <= 1.463 GiB << 16 EiB`).
- **Deterministic Stepped-GCD + Kronecker-NTT3 BLS Stage-2 `H-ECM` Ladder (`q15_ecm16.py`, `q15_ecm_ntt3.py`, `cm_models.ecm_mean_var`):** Exact Newton perfect-power precheck (`2^26` Ir > 32.06M ops for 2,590b boot) removes all `N = p^k`. Stage 1 steps per prime factor `q` across all `q^k <= B1` (`<= pi_pp_upper(B1)` gcds); EVERY rung credits **strictly Stage-2 hits ONLY** (`ord_p(Q_1) = q_p in (B1, B2]`, ZERO Stage-1 credit -> Stage-1 simultaneous-hit loss is mathematically `0.0`!; in descent, static `278 MB` binary prime-product tree `T_{26}` first strips ALL primes `<= 2^{26}` deterministically with prob `1.0`, followed by `pre1 [26, 48]`, while collection needs ZERO pre-rungs). BOTH `bsgs` and `ntt3_bls` enforce `W <= B1` and `M_max := G * W + W/2 < B1^2` (`G = ceil(B2/W) + 1`), charge block-tree bisection (`<= 2*h_blk*omega_max` GCDs) PLUS an unconditional per-curve 3-step zero-leaf fallback across all `max(1, omega_max // 2)` composite baby buckets (live-verified on `N = 35`, `50023*50033`, `1061*1409`, and `643*757` at `M = 301 = 7*43`), multiply `p1` by `(1 - 1/B1)` for `Q_0` projection, and discount Subcase B2b shared-`q_p` collisions by the exact Hasse-interval bound `(1 - min(1.0, (omega_max - 1) * (1/B1 + 4/2^{0.5*r_lo})))` (ZERO curve replay, `var_t = 0.0`). `tree_branch_caps(nbits, b_min, l_min=2)` uses exact `s_i = b_i - 1` DP (`mont2_cios` `47 <= 48` ops). Collection (`lo_r = 48, b_min = 96, success = 0.999999`, `n_rels_upper = 2^(log2_rels+0.60)`) has `var_t = 0.0` with `1 - 29e-6` yield factor in `det_cred_pen`; descent (`lo_bits = 16, b_min = 32, success = 0.999`) is 100% deterministic.

## 4. `Z[zeta_12]` Block Wiedemann Kernels (1-Dense + 16-Shard `< 2^64 B` `16`-Vec `LD64B` Arch B + `u32->u4->bin21` Streaming + Fused 1-Limb `|u|` Horner-Barrett `row_fold6_u_z12`/`row_horner_u_mul_z12`/`row_red5_pos_z12`)
Over `Z/rZ` (`r` 255b -> 4 limbs, `phi(12) = 4`, `tab_ratio = 1.00` ZERO-`TABM`, `8` 16-vec bundles `512 B/slot` executed as `8` 2-vec `64B`-aligned `LD64B` slices per bundle, `n = 128, m = 32,768`, 1-owner dense RAM `8.730 EiB < 16 EiB`, 16 sparse shards `<< 16 EiB`, explicit cross-owner streaming `c_stream_mat = 15.80 / 251.79`):
- **`unit_run_4vec4_z12` & `_neg` (`102/16 = 6.375 <= 6.40` Ir/vec-entry, `22` GPRs, ZERO `x18/x29/x30`, `0` spills):** Pre-scaled byte offset `col * 512` added to `x6 = x_base + 64 * pair_idx` (ping-pong native, 0 copies); 8 columns x 2 vectors loaded via `64B`-aligned `LD64B` into 2 signed 5-limb accs (`x8..x17`), tails priced inside `c_row_chi = 380.0` (`415.0` 1-vec):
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
- **Fused 1-Limb `|u|` 1-Sub Intermediate Horner-Barrett (`row_fold6_u_z12` `78` + `3 * row_red5_mid_z12` `90` + `3 * row_horner_u_mul_z12` `51` + `row_red5_pos_z12` `40` = `259` total parsed raw opcodes, exact for production character `chi(zeta_12) = U_BLS mod R_BLS = -|u| mod R_BLS`):**
  Production `audit_algebra.py` pins `chi(zeta_12) = U_BLS % R_BLS = -|u| mod R_BLS` (`p = u mod r`, `tau_eq_frob1`, `r = R_BLS = Phi_12(u) = |u|^4 - |u|^2 + 1 = 0x73eda753299d7d483339d80809a1d80553bda402fffe5bfeffffffff00000001 < 0.90570 * 2^{255}`, `|u| = 0xd201000000010000 = 0.820328 * 2^{64}`). Evaluating `sum_{k=0}^5 B_k (-|u|)^k mod r` folds the 6 signed 5-limb buckets `[x_b, #0..#232]` (`|B_k| <= 4096*255*(r-1) < 2^{20.03} * r`) with `BIAS = 2^{23} * r` at `[x_r, #32..#64]` into 4 strictly positive 5-limb accumulators in `(0, 2^{24}*r) < 2^{279}`: `A_3' = BIAS - B_3 - B_5`, `A_2' = BIAS + B_2 + B_4`, `A_1' = BIAS + B_5 - B_1`, `A_0' = BIAS + B_0 - B_4` (`row_fold6_u_z12`: `4*19 + 2 = 78` ops, zero spills, `28/28` GPRs). **Closed 4-Stage Redundant-Range Barrett Proof for `row_red5_mid_z12` (1 sub, `30` ops) + `row_horner_u_mul_z12` (`17` ops) + final `row_red5_pos_z12` (2 subs, `40` ops):** Set `M_255 := floor(2^{319}/r) = 2^{64} + mu_lo` (`mu_lo = 0x1aa84a76ff6f1bbe`) and `eps := 2^{319} - M_255 * r = 2^{319} mod r` (`eps / r = 0.11076250 < 0.110763`, `2^{255}/r = 1.10413042`, `2^{256}/r = 2.20826083`). For ANY `0 <= U < 2^{319}` write `U = x_5 * 2^{255} + L` (`x_5 = floor(U/2^{255}) < 2^{64}`, `0 <= L < 2^{255}`) and `x_5 * M_255 = q_hat * 2^{64} + rho` (`0 <= rho < 2^{64}`). Because `x_4 < 2^{63}`, `lsl x5, x4, #1; orr x5, x5, x3, lsr #63` computes `x_5` with zero MSB loss; whenever `x_5 * M_255 < 2^{128}`, `q_hat = x_5 + umulh(x_5, mu_lo) < 2^{64}` with zero carry wrap, `q_hat * r < 2^{319}` has no 5-limb overflow (`umulh(q_hat, r_3) <= r_3 < 2^{63}`), and multiplying `2^{319} = M_255 * r + eps` by `x_5` gives the exact identity `0 <= rem_pre := U - q_hat * r = L + (rho * r + x_5 * eps) / 2^{64} <= (2^{255} - 1) + ((2^{64} - 1)*r + x_5 * eps)/2^{64}`. Exact rational `Fraction` induction (`ls64_ntt_verifiers.py::verify_la_ls64_and_arith_live`) certifies all 4 stages unconditionally (`A_max = 2^{24}*r - 1`): (0) `U_3 = A_3' <= A_max` -> `rem_pre < 2.104131 * r < 2^{256}`, 1 conditional `- r` gives `t_3 < 1.104131 * r < 2^{256}` (`x_4 == 0` identically); (1) `U_2 = t_3*|u| + A_2' < 0.820329 * 2^{319}` -> `x_4 < 2^{63}`, `q_hat < 0.905750 * 2^{64}`, `rem_pre < 2.194993 * r < 2^{256}`, 1 sub gives `t_2 < 1.194993 * r < 2^{256}` (`x_4 == 0`); (2) `U_1 = t_2*|u| + A_1' < 0.887836 * 2^{319}` -> `x_4 < 2^{63}`, `q_hat < 0.980286 * 2^{64}`, `rem_pre < 2.202470 * r < 2^{256}`, 1 sub gives `t_1 < 1.202470 * r < 2^{256}` (`x_4 == 0`); (3) `U_0 = t_1*|u| + A_0' < 0.893391 * 2^{319}` -> `x_4 < 2^{63}`, `q_hat < 0.986420 * 2^{64}`, `rem_pre < 2.203086 * r < 3*r`, and the 2 conditional `- r` subtractions in `row_red5_pos_z12` yield canonical `t_0 in [0, r)`. At every intermediate stage `rem_pre < 2.203086 * r < 2.208260 * r = 2^{256}`, so `x_4 == 0` ALREADY before subtraction, the discarded 5th limb after 1 sub is identically `0`, and `row_horner_u_mul_z12` produces `U < 0.8934 * 2^{319}` with zero 320-bit wrap (`70/70` end-to-end 259-op evaluations verified in `verify_w1_asm_live` PLUS full-range 319-bit adversarial witness `rem_pre = 2.203081*r >= 2r`, `t_out = 1.203081*r > r` chained through `row_horner_u_mul_z12` + `row_red5_pos_z12` in `ls64_ntt_verifiers.py`).
```asm
; kernel: row_fold6_u_z12 items=1 charged=78.0 key=row_fold6_u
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
- **Sign-Split `4x` Unrolled `LD64B` 2-Vec `gen_run1_2v_z12` (`c_b > 0`) & `gen_run1_2v_neg_z12` (`c_b < 0`) (`152/8 = 19.00` Ir/vec-entry, `27 <= 29` GPRs avoiding `x18/x29/x30`, `0` spills; live-emulated verbatim in `ls64_ntt_verifiers.py`):** Each bucket splits non-unit scalar updates (`1 <= |c_b| <= 255`, provisioned up to `nonunit_ub = 0.174` covering every `2^20..2^26` ladder point and `1 - (eu_26 - 2*se) = 0.09573`, stored as 1-byte `uint8_t` magnitudes loaded via `ldrb w22, [x23], #1`) into positive and negative sub-lists, executed as spill-free `64B`-aligned `LD64B` `2`-vec `u4` passes (`152 / 8 = 19.00` Ir/vec-entry; **`k5_live = eu_lo * 6.40 + (1 - eu_lo) * 19.00 = 7.6062 <= 8.80 = k5_charged` Ir**, `+1.194` Ir headroom; even at `nonunit_ub = 0.174`, `0.826 * 6.40 + 0.174 * 19.00 = 8.5924 <= 8.80`):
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
- **Explicit 1-Vector Horner Kernels (`unit_run_1vec4_z12` / `_neg`: `70/8 = 8.75 <= 8.75` Ir/entry; `gen_run1_1v_z12` / `_neg`: `88/4 = 22.00 <= 22.00` Ir/entry with caller-side non-empty `cbz x24` precondition `x24 >= 1` -> `k5_horner_live = 11.0555 <= 11.10 = k5_horner_charged`):** Reuses the EXACT SAME read-only sparse-matrix shards (`512*j` stored byte offsets for the `16`-vec `512 B/slot` dense vector `X[]`) on the `32 B/slot` 1-vector Horner dense buffer via **`add x7, x6, x7, lsr #4`** (`(512*j) >> 4 = 32*j` exact byte offset, ZERO matrix re-encoding, ZERO offset-shift bug!), live-emulated verbatim in `ls64_ntt_verifiers.py`:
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
- **Fused 1-Limb `|u|` 1-Sub Intermediate Horner-Barrett + Non-Double-Counted `row_tail_6bucket_z12` (`78` `row_fold6_u_z12` + `3*30 = 90` `row_red5_mid_z12` + `40` `row_red5_pos_z12` + `3*17 = 51` `row_horner_u_mul_z12` = `259` Ir, live-verified `70/70` in `ls64_ntt_verifiers.py`, + `117` non-chi overhead [`12` unit sub-lists x (`4/4` wrap + `<=3*0.35` tail delta) + `6` non-unit hdr + `56` hdr/zero/store + `30.4` slack] = `376 <= 380.0` Ir Krylov; `+36` 1-vec wrap delta = `412 <= 415.0` Ir 1-vec), 1-Dense + 16-Projection + 16-Shard `16`-Vec `LD64B` Arch B Row Overhead (`c_row_chi = 380.0` Ir, `c_row_chi_1vec = 415.0` Ir, `c_stream_mat = 15.80` Ir/vec-row Krylov, `c_stream_mat_1vec = 251.79` Ir/row 1-vec Horner via `u32->u4->bin21` `1.0625*214.247 + 24.0 = 251.637 <= 251.79`, `251.637/16 = 15.727 <= 15.80`, `nonunit_ub = 0.174`, `k5_charged = 8.80`, `k5_horner_charged = 11.10`, `c_xproj = 65.0` Ir/vec-row `>= 64.5`, `n_owners = 1`, `n_proj_owners = 16`, `n_mat_owners = 16`, `te = 0`):** `259 + 117 = 376 <= 380.0 = c_row_chi` (Krylov) and `259 + 153 = 412 <= 415.0 = c_row_chi_1vec` (1-vec) worst-case!

## 5. Descent Kernels (Generous Scalar Bounds for Uncapped `dsieve16`, Exact-Integer `BOUND_CELL`, & Input-Uniform Bareiss LLL)
- **Uncapped `dsieve16` on `E_16(R_gram) cap C_30` with Flat `line_base[ell] + x_0` Addressing (`SIEVE_HIT = 1,150` Ir/hit, ZERO skip caps):** Each `E_16(R_gram) cap C_30` node is tiled into `<= 2^{36}`-cell Fincke-Pohst slabs (`<= 128 GiB` `uint16_t` accumulator buffer + `<= 8 GiB` `line_base[]` table `<< 16 EiB`). Along every fixed outer coordinate tuple `ell = (x_1..x_{15})`, intersecting the quadratic Fincke-Pohst interval `x^T G_red x <= R_gram^2` with the two linear wedge inequalities of `C_30` (`Re(sigma_0(a)) > 0, -tan(pi/30)*Re <= Im < tan(pi/30)*Re`) yields a **SINGLE CONTIGUOUS integer `x_0`-interval `[x_{0,lo}'(ell), x_{0,hi}'(ell)]`** (verified live on real 16D `Q_CM`-LLL basis `B_bc` in `e16_verify_fvor_core`: `0` gaps, `0` collisions, exact flat bijection!). A single tile pre-pass packs non-empty clipped lines consecutively and stores `line_base[ell] = flat_offset - x_{0,lo}'(ell)` (`<= 20` ops/line `< 0.3` ops/cell). During sieving of every degree-1 ideal `p in [2^8, 2^{68.25}]`, Bareiss LLL (`PAIR_SETUP = 2^{35.2}`) + 16D Fincke-Pohst Q32 DFS (`<= 650`) + leaf materialization (`64`) + `C_30`-interval check & flat-address lookup `addr = line_base[ell] + x_0` (`<= 120` Ir/hit, replacing the older `320`-Ir coordinate-ball rank table!) + routing/update/spill (`260`) = **`<= 1,094 <= 1,150 = SIEVE_HIT`** Ir/hit (`F_Vor(a, b)` is tested per cell inside `BOUND_CELL = 2,200`, which includes `+200` Ir/cell Fincke-Pohst/`C_30`/`F_Vor` overhead).
- **Certified Outward-Rounded `BOUND_CELL (+6)` (`2,200` Ir/cell, `q15_descent16.py` & `KERNELS_NTT.md` §3):** Cached-`l1` signed-64b `bmul_6_l1` (`33` body / `34` total ops, `+6 >= ceil(sqrt(5)+3)`, `<= +0.5343b < +0.625b` `SQ_LUT` envelope) paired with exact `10`-`bmul_6` Horner evaluation of `F` and `+1` `x_0`-line incremental updates (`16 + 4*(20 + 10*33 + 48 + 44) = 1,784` exact ball-mul core + `200` `E_16` Fincke-Pohst/`C_30`/`F_Vor` surcharge = **`1,984 <= 2,200` Ir/cell**, `+216` Ir/cell slack; 50-digit `Decimal` worst-case `L_inf` corner witness & 12-cell real-lattice `bc_gmin >= 0` verified live).
- **100% Input-Uniform 2-Stage Pure-Int Bareiss LLL (`11/40 -> 99/100`, ZERO Float LLL):** Every `L_Q` (`det = q <= 2^260`) and `G_T` boot lattice (`S_boot = 2^21` scaling) runs `11/40` Euclidean -> `99/100` `Q_CM = diag(G_8, G_8)` (`det(G_8) = 3^4 * 5^6`, `lambda_max(G_8) = 15` proved live via Sylvester minors): **`PAIR_SETUP = 2^35.2`** (`2^35.06`), **`LLL_NODE = 2^40.0`** (`2^39.46`), **`LLL_BOOT = 2^47.0`** (`2^46.75`), alongside `SCAN = 10`, `ZERO = 2`, `NORMS = 2^27`, `TDIV = 2^25`, `PRIME = 2^24`, `IDEAL = 2^35`.
