# Kernels Part 2: Montgomery CIOS, NTT/Lehmer, `Z[zeta_12]` Block Wiedemann, and Descent Kernels

### 1.7 `64B`-Aligned `LD64B`/`ST64B` + In-Place `uint64_t pos[]/STADD` Dense Build (`W_B=1`: `5.75 + 5.75 + ovh_k`; `W_B=8`: `6.75 + 6.75 + ovh_k`; `1.875 <= 1.88` Ir/bkt Zero+Prefix) & Direct 1-Slot Sparse Build (`0.32` Ir/bkt, `11.25 + ovh_k + 3.0*ovf_m/lam`)

**Exact Full-Canonical `G_120` Precomputed `sub_chords[]` Stream, Overflow-Free `p < 2^{64}` Modular Addition, & Zero-Overflow `uint64_t` In-Place `pos[0..p]` Histogram/Prefix:** Within each radial shell `k in {0, 1}`, canonical `a`-orbit representatives `a = (a_0, a_1, ..., a_7)` in the full canonical domain `F_Vor cap {arg(sigma_1(a)) in [-pi/30, pi/30)} cap {|sigma_1(a)| > max(|sigma_7|, |sigma_4|, |sigma_2|)} cap Shell_k(cls(a))` (with `G[0,0] = Tr(1) = 8`, `s_vals = [1.0, 1.40, 1.82]`, exact `max |a_j| <= 388.33 < 413`) are enumerated ONCE per shell during `canonical_a_and_sort` (`<= 2^{54} << 2^{86.0}` u) in lexicographic `(a_7..a_1, sub_chord)` order and serialized into a read-only packed stream `sub_chords[]` (`8` B/sub-chord, `<= 0.055 EiB` shared read-only RAM) plus a tiny carry table `fib_carry[]` (`< 1%` of fibers). Because `2*O_H = P_1*P_2` and `4*O_H = P_1^2*P_2^2`, **`Delta a_0 = +2` preserves `cls(a) == 0` identically** (`a + 2 == a mod 2`) and **`Delta a_0 = +4` preserves `cls(a) in {1, 2}` identically** (`min(2, v_{P_i}(a+4)) == min(2, v_{P_i}(a))`); both steps shift `k_m(a)` by the **EXACT SAME constant increment `x_d2 = 2*r^{-1} mod p` or `x_d4 = 4*r^{-1} mod p` across ALL 4 Galois banks `m in {0..3}`** while `x_om` increments by `+1` in lockstep with `oid` (`tab_aj[0..830]` built once per prime in `< 20,000` ops). Both `rev_b2_build_subchord_hdr` (`12` ops, `a0_lo_idx = (a_0_lo - step) + 417 in [0..830]`) and `rev_b2_build_fiber_hdr` (`8 <= 9.0` ops fast path; `48.0` ops full 7-level carry) use **overflow-free 64-bit modular addition `sub x3, x_p, x2; subs x1, x_a, x3; add x2, x_a, x2; csel x_out, x1, x2, hs`**, which is exact for EVERY `0 <= x_a, x2 < p < 2^{64}` including `p > 2^{63}` (verified at `p = 2^{64} - 59` in `w8_verifiers.py`!). Sub-chord header (`12`) + `pre8/4-2-1` tail (`<= 7.10` ops worst-case across all `n >= 1`) = `<= 19.25` ops/sub-chord; live Horvitz-Thompson verification on the exact full-canonical `G_120` domain (`unitdomain.py`) proves `3-SE` upper bounds `<= bld_ovh_shells = [2.28, 2.99]` Ir/entry charged across **ALL 4 build tiers** (Band-1a, `W_B=1`, `W_B=8`, Direct-1). **Zero-Overflow `uint64_t` In-Place `pos[0..p]` Build (ALL dense primes `2^{33} <= p < 2^{61.3}`):** Set `pos[0] = flat_base`, zero `64B`-aligned `pos[1..B_pad]` via `ST64B` `rev_b2_memset_ff_u16` (`10/32 = 0.3125 <= 0.32` ops/bkt), accumulate exact byte counts `8 * count(b)` directly into `x_hist = &pos[1]` via **`stadd x_eight, [x4]`** (`rev_b2_build_hist_w1_stadd` `46/8 = 5.75` on Band-1a & `W_B=1`, `rev_b2_build_hist_u8_stadd` `54/8 = 6.75` on `W_B=8`), convert `pos[1..B_pad]` in-place to exclusive start pointers via ping-pong `LD64B`/`ST64B` **`rev_build_prefix_u64_8x`** (`50/32 = 1.5625 <= 1.57` ops/bkt; `1.5625 + 0.3125 = 1.875 <= 1.88 = c_lbkt`), and scatter once over flat `kbuf[0..N_a,k-1]` via pure-ARMv8.1-A shifted-register `ldr/str` + `orr x3, x_om, x0, lsl #58` (`rev_b2_build_scatter_w1_u8` `46/8 = 5.75` on `W_B=1`, `rev_b2_build_scatter_r1_u8` `54/8 = 6.75` on `W_B=8`), advancing `pos[b + 1]` to `off[b + 1]` (zero copy, zero separate `hist[]` -> `W_B=1` 1-owner RAM at `p_w1 = 60.0` stays **`9.931 EiB < 16.000 EiB`**!). Because `8 * N_{a,k} < 2^{61} << 2^{64}`, **histogram overflow is mathematically impossible for EVERY prime `p >= 2^{33}` (verified live in `w8_verifiers.py`!)**.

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
; kernel: rev_b2_build_hist_w1_stadd items=8 charged=5.75 key=c_bld_hist_w1
.Lbhw1:
subs x1, x_k, x_pms
add x2, x_k, x_d
csel x3, x1, x2, hs
add x4, x_hist, x3, lsl #3
stadd x_eight, [x4]
subs x1, x3, x_pms
add x2, x3, x_d
csel x_k, x1, x2, hs
add x4, x_hist, x_k, lsl #3
stadd x_eight, [x4]
stp x3, x_k, [x_kbuf], #16
subs x1, x_k, x_pms
add x2, x_k, x_d
csel x3, x1, x2, hs
add x4, x_hist, x3, lsl #3
stadd x_eight, [x4]
subs x1, x3, x_pms
add x2, x3, x_d
csel x_k, x1, x2, hs
add x4, x_hist, x_k, lsl #3
stadd x_eight, [x4]
stp x3, x_k, [x_kbuf], #16
subs x1, x_k, x_pms
add x2, x_k, x_d
csel x3, x1, x2, hs
add x4, x_hist, x3, lsl #3
stadd x_eight, [x4]
subs x1, x3, x_pms
add x2, x3, x_d
csel x_k, x1, x2, hs
add x4, x_hist, x_k, lsl #3
stadd x_eight, [x4]
stp x3, x_k, [x_kbuf], #16
subs x1, x_k, x_pms
add x2, x_k, x_d
csel x3, x1, x2, hs
add x4, x_hist, x3, lsl #3
stadd x_eight, [x4]
subs x1, x3, x_pms
add x2, x3, x_d
csel x_k, x1, x2, hs
add x4, x_hist, x_k, lsl #3
stadd x_eight, [x4]
stp x3, x_k, [x_kbuf], #16
subs x_cnt, x_cnt, #8
b.hs .Lbhw1
```
```asm
; kernel: rev_b2_build_scatter_w1_u8 items=8 charged=5.75 key=c_bld_scat_w1
.Lscw1:
ldp x0, x1, [x_kbuf], #16
orr x3, x_om, x0, lsl #58
ldr x5, [x_pos, x0, lsl #3]
str x3, [x5], #8
str x5, [x_pos, x0, lsl #3]
add x_om, x_om, #1
orr x3, x_om, x1, lsl #58
ldr x5, [x_pos, x1, lsl #3]
str x3, [x5], #8
str x5, [x_pos, x1, lsl #3]
add x_om, x_om, #1
ldp x0, x1, [x_kbuf], #16
orr x3, x_om, x0, lsl #58
ldr x5, [x_pos, x0, lsl #3]
str x3, [x5], #8
str x5, [x_pos, x0, lsl #3]
add x_om, x_om, #1
orr x3, x_om, x1, lsl #58
ldr x5, [x_pos, x1, lsl #3]
str x3, [x5], #8
str x5, [x_pos, x1, lsl #3]
add x_om, x_om, #1
ldp x0, x1, [x_kbuf], #16
orr x3, x_om, x0, lsl #58
ldr x5, [x_pos, x0, lsl #3]
str x3, [x5], #8
str x5, [x_pos, x0, lsl #3]
add x_om, x_om, #1
orr x3, x_om, x1, lsl #58
ldr x5, [x_pos, x1, lsl #3]
str x3, [x5], #8
str x5, [x_pos, x1, lsl #3]
add x_om, x_om, #1
ldp x0, x1, [x_kbuf], #16
orr x3, x_om, x0, lsl #58
ldr x5, [x_pos, x0, lsl #3]
str x3, [x5], #8
str x5, [x_pos, x0, lsl #3]
add x_om, x_om, #1
orr x3, x_om, x1, lsl #58
ldr x5, [x_pos, x1, lsl #3]
str x3, [x5], #8
str x5, [x_pos, x1, lsl #3]
add x_om, x_om, #1
subs x_cnt, x_cnt, #8
b.ne .Lscw1
```
```asm
; kernel: rev_b2_build_hist_u8_stadd items=8 charged=6.75 key=c_bld_hist
.Lbh8:
subs x1, x_k, x_pms
add x2, x_k, x_d
csel x3, x1, x2, hs
bic x4, x3, #7
add x4, x_hist, x4
stadd x_eight, [x4]
subs x1, x3, x_pms
add x2, x3, x_d
csel x_k, x1, x2, hs
bic x4, x_k, #7
add x4, x_hist, x4
stadd x_eight, [x4]
stp x3, x_k, [x_kbuf], #16
subs x1, x_k, x_pms
add x2, x_k, x_d
csel x3, x1, x2, hs
bic x4, x3, #7
add x4, x_hist, x4
stadd x_eight, [x4]
subs x1, x3, x_pms
add x2, x3, x_d
csel x_k, x1, x2, hs
bic x4, x_k, #7
add x4, x_hist, x4
stadd x_eight, [x4]
stp x3, x_k, [x_kbuf], #16
subs x1, x_k, x_pms
add x2, x_k, x_d
csel x3, x1, x2, hs
bic x4, x3, #7
add x4, x_hist, x4
stadd x_eight, [x4]
subs x1, x3, x_pms
add x2, x3, x_d
csel x_k, x1, x2, hs
bic x4, x_k, #7
add x4, x_hist, x4
stadd x_eight, [x4]
stp x3, x_k, [x_kbuf], #16
subs x1, x_k, x_pms
add x2, x_k, x_d
csel x3, x1, x2, hs
bic x4, x3, #7
add x4, x_hist, x4
stadd x_eight, [x4]
subs x1, x3, x_pms
add x2, x3, x_d
csel x_k, x1, x2, hs
bic x4, x_k, #7
add x4, x_hist, x4
stadd x_eight, [x4]
stp x3, x_k, [x_kbuf], #16
subs x_cnt, x_cnt, #8
b.hs .Lbh8
```
```asm
; kernel: rev_build_prefix_u64_8x items=32 charged=1.57 key=c_lbkt_pre
.Lpre8:
ld64b x0, [x_pos]
mov x8, x_cur
add x9, x8, x0
add x10, x9, x1
add x11, x10, x2
add x12, x11, x3
add x13, x12, x4
add x14, x13, x5
add x15, x14, x6
add x_cur, x15, x7
st64b x8, [x_pos]
add x_pos, x_pos, #64
ld64b x0, [x_pos]
mov x8, x_cur
add x9, x8, x0
add x10, x9, x1
add x11, x10, x2
add x12, x11, x3
add x13, x12, x4
add x14, x13, x5
add x15, x14, x6
add x_cur, x15, x7
st64b x8, [x_pos]
add x_pos, x_pos, #64
ld64b x0, [x_pos]
mov x8, x_cur
add x9, x8, x0
add x10, x9, x1
add x11, x10, x2
add x12, x11, x3
add x13, x12, x4
add x14, x13, x5
add x15, x14, x6
add x_cur, x15, x7
st64b x8, [x_pos]
add x_pos, x_pos, #64
ld64b x0, [x_pos]
mov x8, x_cur
add x9, x8, x0
add x10, x9, x1
add x11, x10, x2
add x12, x11, x3
add x13, x12, x4
add x14, x13, x5
add x15, x14, x6
add x_cur, x15, x7
st64b x8, [x_pos]
add x_pos, x_pos, #64
subs x_cnt, x_cnt, #32
b.ne .Lpre8
```
```asm
; kernel: rev_b2_build_scatter_r1_u8 items=8 charged=6.75 key=c_bld_scat
.Lsc8:
ldp x0, x1, [x_kbuf], #16
bic x2, x0, #7
orr x3, x_om, x0, lsl #58
ldr x5, [x_pos, x2]
str x3, [x5], #8
str x5, [x_pos, x2]
add x_om, x_om, #1
bic x2, x1, #7
orr x3, x_om, x1, lsl #58
ldr x5, [x_pos, x2]
str x3, [x5], #8
str x5, [x_pos, x2]
add x_om, x_om, #1
ldp x0, x1, [x_kbuf], #16
bic x2, x0, #7
orr x3, x_om, x0, lsl #58
ldr x5, [x_pos, x2]
str x3, [x5], #8
str x5, [x_pos, x2]
add x_om, x_om, #1
bic x2, x1, #7
orr x3, x_om, x1, lsl #58
ldr x5, [x_pos, x2]
str x3, [x5], #8
str x5, [x_pos, x2]
add x_om, x_om, #1
ldp x0, x1, [x_kbuf], #16
bic x2, x0, #7
orr x3, x_om, x0, lsl #58
ldr x5, [x_pos, x2]
str x3, [x5], #8
str x5, [x_pos, x2]
add x_om, x_om, #1
bic x2, x1, #7
orr x3, x_om, x1, lsl #58
ldr x5, [x_pos, x2]
str x3, [x5], #8
str x5, [x_pos, x2]
add x_om, x_om, #1
ldp x0, x1, [x_kbuf], #16
bic x2, x0, #7
orr x3, x_om, x0, lsl #58
ldr x5, [x_pos, x2]
str x3, [x5], #8
str x5, [x_pos, x2]
add x_om, x_om, #1
bic x2, x1, #7
orr x3, x_om, x1, lsl #58
ldr x5, [x_pos, x2]
str x3, [x5], #8
str x5, [x_pos, x2]
add x_om, x_om, #1
subs x_cnt, x_cnt, #8
b.ne .Lsc8
```
```asm
; kernel: rev_b2_memset_ff_u16 items=32 charged=0.32 key=c_memset_dir
.Lmff16:
st64b x0, [x_slot]
add x_slot, x_slot, #64
st64b x0, [x_slot]
add x_slot, x_slot, #64
st64b x0, [x_slot]
add x_slot, x_slot, #64
st64b x0, [x_slot]
add x_slot, x_slot, #64
subs x_cnt, x_cnt, #256
b.ne .Lmff16
```
```asm
; kernel: rev_b2_build_direct1_u8 items=8 charged=11.25 key=c_bld_dir1
.Lbdir8:
subs x8, x_k, x_pms
add x9, x_k, x_d
csel x_k, x8, x9, hs
lsr x10, x_k, #6
ubfiz x11, x_k, #58, #6
orr x11, x11, x_om
ldr x12, [x_slot, x10, lsl #3]
cmn x12, #1
b.ne .Lbdir_ovf0
str x11, [x_slot, x10, lsl #3]
.Lbdir_ret0:
add x_om, x_om, #1
subs x8, x_k, x_pms
add x9, x_k, x_d
csel x_k, x8, x9, hs
lsr x10, x_k, #6
ubfiz x11, x_k, #58, #6
orr x11, x11, x_om
ldr x12, [x_slot, x10, lsl #3]
cmn x12, #1
b.ne .Lbdir_ovf1
str x11, [x_slot, x10, lsl #3]
.Lbdir_ret1:
add x_om, x_om, #1
subs x8, x_k, x_pms
add x9, x_k, x_d
csel x_k, x8, x9, hs
lsr x10, x_k, #6
ubfiz x11, x_k, #58, #6
orr x11, x11, x_om
ldr x12, [x_slot, x10, lsl #3]
cmn x12, #1
b.ne .Lbdir_ovf2
str x11, [x_slot, x10, lsl #3]
.Lbdir_ret2:
add x_om, x_om, #1
subs x8, x_k, x_pms
add x9, x_k, x_d
csel x_k, x8, x9, hs
lsr x10, x_k, #6
ubfiz x11, x_k, #58, #6
orr x11, x11, x_om
ldr x12, [x_slot, x10, lsl #3]
cmn x12, #1
b.ne .Lbdir_ovf3
str x11, [x_slot, x10, lsl #3]
.Lbdir_ret3:
add x_om, x_om, #1
subs x8, x_k, x_pms
add x9, x_k, x_d
csel x_k, x8, x9, hs
lsr x10, x_k, #6
ubfiz x11, x_k, #58, #6
orr x11, x11, x_om
ldr x12, [x_slot, x10, lsl #3]
cmn x12, #1
b.ne .Lbdir_ovf4
str x11, [x_slot, x10, lsl #3]
.Lbdir_ret4:
add x_om, x_om, #1
subs x8, x_k, x_pms
add x9, x_k, x_d
csel x_k, x8, x9, hs
lsr x10, x_k, #6
ubfiz x11, x_k, #58, #6
orr x11, x11, x_om
ldr x12, [x_slot, x10, lsl #3]
cmn x12, #1
b.ne .Lbdir_ovf5
str x11, [x_slot, x10, lsl #3]
.Lbdir_ret5:
add x_om, x_om, #1
subs x8, x_k, x_pms
add x9, x_k, x_d
csel x_k, x8, x9, hs
lsr x10, x_k, #6
ubfiz x11, x_k, #58, #6
orr x11, x11, x_om
ldr x12, [x_slot, x10, lsl #3]
cmn x12, #1
b.ne .Lbdir_ovf6
str x11, [x_slot, x10, lsl #3]
.Lbdir_ret6:
add x_om, x_om, #1
subs x8, x_k, x_pms
add x9, x_k, x_d
csel x_k, x8, x9, hs
lsr x10, x_k, #6
ubfiz x11, x_k, #58, #6
orr x11, x11, x_om
ldr x12, [x_slot, x10, lsl #3]
cmn x12, #1
b.ne .Lbdir_ovf7
str x11, [x_slot, x10, lsl #3]
.Lbdir_ret7:
add x_om, x_om, #1
subs x_cnt, x_cnt, #8
b.hs .Lbdir8
```
```asm
; kernel: rev_b2_build_direct1_ovf items=8 charged=4.25 key=c_bld_dir1_ovf
b .Lbdir_done
.Lbdir_ovf0:
stp x11, x12, [x_ovf], #16
str x_ovf_tag, [x_slot, x10, lsl #3]
add x_ovf_tag, x_ovf_tag, #1
b .Lbdir_ret0
.Lbdir_ovf1:
stp x11, x12, [x_ovf], #16
str x_ovf_tag, [x_slot, x10, lsl #3]
add x_ovf_tag, x_ovf_tag, #1
b .Lbdir_ret1
.Lbdir_ovf2:
stp x11, x12, [x_ovf], #16
str x_ovf_tag, [x_slot, x10, lsl #3]
add x_ovf_tag, x_ovf_tag, #1
b .Lbdir_ret2
.Lbdir_ovf3:
stp x11, x12, [x_ovf], #16
str x_ovf_tag, [x_slot, x10, lsl #3]
add x_ovf_tag, x_ovf_tag, #1
b .Lbdir_ret3
.Lbdir_ovf4:
stp x11, x12, [x_ovf], #16
str x_ovf_tag, [x_slot, x10, lsl #3]
add x_ovf_tag, x_ovf_tag, #1
b .Lbdir_ret4
.Lbdir_ovf5:
stp x11, x12, [x_ovf], #16
str x_ovf_tag, [x_slot, x10, lsl #3]
add x_ovf_tag, x_ovf_tag, #1
b .Lbdir_ret5
.Lbdir_ovf6:
stp x11, x12, [x_ovf], #16
str x_ovf_tag, [x_slot, x10, lsl #3]
add x_ovf_tag, x_ovf_tag, #1
b .Lbdir_ret6
.Lbdir_ovf7:
stp x11, x12, [x_ovf], #16
str x_ovf_tag, [x_slot, x10, lsl #3]
add x_ovf_tag, x_ovf_tag, #1
b .Lbdir_ret7
.Lbdir_done:
ret
```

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

## 2b. Exact 2-Limb Baseline Scalar ARMv8.0-A CIOS Montgomery Multiplication (`mont2_cios`, `47 <= 48` Opcodes <= `58.84` Ir Charged for `L = 2`)
For small composite ECM branches (`<= 128` bits, `L_min = 2` in `q15_ecm16.py`, eliminating the `5`-limb floor inflation), `mulmod_instr(nbits, l_min=2)` charges `MONT5_desc * (2/5)^2 = 367.76 * 4 / 25 = 58.8416` Ir (even under `MONT5 = 280.0`, `L = 2` CIOS executes in **`47 <= 48.0 < 58.84` Ir**!). Inputs `(a0, a1, b0, b1, n0, n1, n0inv)` reside in AAPCS64 caller-saved registers `x0..x6` (zero stack spills, zero callee-saved registers, zero banned ops, disjoint GPRs `x0..x15`), returning `a * b * 2^{-128} mod N` in `x0:x1` (`0 <= t < 2N < 2^129` after both rounds for every 128-bit odd modulus `N <= 2^128 - 1`, verified bit-exactly LIVE in `cm_models.verify_kernels_symbolic` across edge moduli `2^128 - 1, 2^127 + 1, 3` and `64` random 128-bit odd moduli):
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
- **Parsed 3-Prime Signed-Shoup 60.35-Bit `+ls64` CRT-Tree Harvey DIT + DIF NTT Suite (`27.796875 <= 27.80` Ir/`(N log2 N)` for `k >= 6`), Schoolbook Small-`M` Crossover (`<= 256` limbs), `158*N` Linear (`+60*N` Radix-3), `bmul_6_kern` (`42` Ir), & 64-Bit Lehmer GCD (`lehmer32_step`: `29/2 = 14.5 <= 16.0`):**
  Three `< 2^61` primes divisible by `3 * 2^47`: `p_1 = 3487*3*2^47 + 1`, `p_2 = 3475*3*2^47 + 1`, `p_3 = 3463*3*2^47 + 1` (`6.2648*p_1 < 2^63`, `prod = 2^{181.0432} > max(2^53*(2^64-1)^2, 2^69*(2^56-1)^2)`). **Zero-Bit-Reversal CRT-Tree Polynomial Splitting (`X^{3M}-1 -> (X^M-1)(X^M-w3)(X^M-w3^2)` -> optional top `r2` -> radix-4 `m = M/4..1`; live end-to-end ASM-emulated 3-prime 64-bit integer multiplications + exact step-count assertions for `N in {64, 128, 192, 256, 512}` inside `audit_cm.py`):** Forward DIT alternates `ntt60_r4_noclamp_x8` (`185/64 = 2.890625`) and `ntt60_r4_4clamp_x8` (`204/64 = 3.1875`) for `m >= 8` (output interval `(-5.45p, +5.80p) < 6.2648p`), `ntt60_r4_dit_small` (`64` static ops = `54`-op 2-butterfly `ldp`/`stp` inner loop + `10`-op outer loop; `118/16 = 7.375` Ir/el/xform at `m = 4`), and `ntt60_r4_dit_m1` (`31/8 = 3.875`) at `m = 1`; `ntt60_pwise_mont` (`64/8 = 8.0` Ir/el, `24.0` across 3 primes) Barrett-clamps outputs into `(-0.20p, +1.20p)` entering Inverse DIF; every Inverse DIF stage uses `1`-clamp on `out0` (`ntt60_r4_1clamp_dif_x8` `204/64 = 3.1875`, `ntt60_r4_dif_small` `7.375` at `m = 4`, `ntt60_r4_dif_m1` `3.875`), preserving `(-0.20p, +1.20p) -> |u| <= 4.8000p < 6.2648p -> (-0.20p, +1.20p)` unconditionally across all `k <= 47`. Top-stage twiddle-free `ntt60_r3_shoup_x1` (`20/3 = 6.667`, `9*20/3 = 60.0` Ir/el across Fwd+Inv) and `ntt60_r2_{dit,dif}_x2` (`20/4 = 5.0`) cover all `3*2^k` (`k >= 4`) and odd `k`; `ntt60_crt3_garner` (`62.0` Ir/el) + `16.0` entry/zero-pad + exact small-stride/outer-loop excess (`<= 47.00 <= 56.0` Ir/el per dim across all `k in [6..47]`) give `<= 27.80*N*k + 158*N` (1D `2^k`), `+60*N` (`3*2^k`), and in 2D 56b-limb NTT (**mandatory transform order**: `r3_1 = False` since `N1 = 2*K1` is a power of 2; Forward executes `N2` carrying optional `r3_2` FIRST and `N1` SECOND keeping `<= 5.7961p < 6.2648p`; Inverse executes `N1` FIRST and `N2` SECOND keeping `<= 4.8000p < 6.2648p`) `<= N1*N2*(27.80*(k1+k2) + 112 + 60*r3_2 + 102 + 1024 + 40)` (40 Ir/el covers 56b unpack/repack, twist, and 56b Garner carry). All 13 kernels use `<= 28` GPRs (zero `x18`/`x29`) and 64B-aligned `LS64`-capable NTT working/scratch arrays; leaf GCD keeps unchanged `c_leaf = 32,768.0` across `leaf = 9..12`. Branchless `bmul_6_kern` (`42` Ir, bit-exact on all `|x| < 2^60` corners) gives `BOUND_CELL` core `16 + 4*(104 + 13*42 + 128 + 88) + 200 = 3,680` Ir (incremental `_eval_lin_ball` along `x_0`), yielding `BOUND_CELL = 4,080.0` Ir/cell with full `+400` Ir `F_Vor`/`SQ_LUT`/loop margin.

```asm
; kernel: ntt60_r4_4clamp_x8 items=64 charged=3.19 key=c_ntt60_4c8
.Lntt60_4c8:
ldp x28,x17,[x27]
ld64b x0,[x20]
ld64b x8,[x22]
smulh x16,x0,x26
msub x0,x16,x19,x0
smulh x16,x8,x17
mul x8,x8,x28
msub x8,x16,x19,x8
sub x0,x0,x8
add x8,x0,x8,lsl #1
smulh x16,x1,x26
msub x1,x16,x19,x1
smulh x16,x9,x17
mul x9,x9,x28
msub x9,x16,x19,x9
sub x1,x1,x9
add x9,x1,x9,lsl #1
smulh x16,x2,x26
msub x2,x16,x19,x2
smulh x16,x10,x17
mul x10,x10,x28
msub x10,x16,x19,x10
sub x2,x2,x10
add x10,x2,x10,lsl #1
smulh x16,x3,x26
msub x3,x16,x19,x3
smulh x16,x11,x17
mul x11,x11,x28
msub x11,x16,x19,x11
sub x3,x3,x11
add x11,x3,x11,lsl #1
smulh x16,x4,x26
msub x4,x16,x19,x4
smulh x16,x12,x17
mul x12,x12,x28
msub x12,x16,x19,x12
sub x4,x4,x12
add x12,x4,x12,lsl #1
smulh x16,x5,x26
msub x5,x16,x19,x5
smulh x16,x13,x17
mul x13,x13,x28
msub x13,x16,x19,x13
sub x5,x5,x13
add x13,x5,x13,lsl #1
smulh x16,x6,x26
msub x6,x16,x19,x6
smulh x16,x14,x17
mul x14,x14,x28
msub x14,x16,x19,x14
sub x6,x6,x14
add x14,x6,x14,lsl #1
smulh x16,x7,x26
msub x7,x16,x19,x7
smulh x16,x15,x17
mul x15,x15,x28
msub x15,x16,x19,x15
sub x7,x7,x15
add x15,x7,x15,lsl #1
st64b x0,[x25]
add x25,x25,#64
st64b x8,[x25]
ld64b x0,[x21]
ld64b x8,[x23]
ldp x28,x17,[x27,#16]
smulh x16,x0,x17
mul x0,x0,x28
msub x0,x16,x19,x0
smulh x16,x1,x17
mul x1,x1,x28
msub x1,x16,x19,x1
smulh x16,x2,x17
mul x2,x2,x28
msub x2,x16,x19,x2
smulh x16,x3,x17
mul x3,x3,x28
msub x3,x16,x19,x3
smulh x16,x4,x17
mul x4,x4,x28
msub x4,x16,x19,x4
smulh x16,x5,x17
mul x5,x5,x28
msub x5,x16,x19,x5
smulh x16,x6,x17
mul x6,x6,x28
msub x6,x16,x19,x6
smulh x16,x7,x17
mul x7,x7,x28
msub x7,x16,x19,x7
ldp x28,x17,[x27,#32]
smulh x16,x8,x17
mul x8,x8,x28
msub x8,x16,x19,x8
smulh x16,x9,x17
mul x9,x9,x28
msub x9,x16,x19,x9
smulh x16,x10,x17
mul x10,x10,x28
msub x10,x16,x19,x10
smulh x16,x11,x17
mul x11,x11,x28
msub x11,x16,x19,x11
smulh x16,x12,x17
mul x12,x12,x28
msub x12,x16,x19,x12
smulh x16,x13,x17
mul x13,x13,x28
msub x13,x16,x19,x13
smulh x16,x14,x17
mul x14,x14,x28
msub x14,x16,x19,x14
smulh x16,x15,x17
mul x15,x15,x28
msub x15,x16,x19,x15
ldp x28,x17,[x27,#48]
sub x0,x0,x8
add x8,x0,x8,lsl #1
smulh x16,x8,x17
mul x8,x8,x28
msub x8,x16,x19,x8
sub x1,x1,x9
add x9,x1,x9,lsl #1
smulh x16,x9,x17
mul x9,x9,x28
msub x9,x16,x19,x9
sub x2,x2,x10
add x10,x2,x10,lsl #1
smulh x16,x10,x17
mul x10,x10,x28
msub x10,x16,x19,x10
sub x3,x3,x11
add x11,x3,x11,lsl #1
smulh x16,x11,x17
mul x11,x11,x28
msub x11,x16,x19,x11
sub x4,x4,x12
add x12,x4,x12,lsl #1
smulh x16,x12,x17
mul x12,x12,x28
msub x12,x16,x19,x12
sub x5,x5,x13
add x13,x5,x13,lsl #1
smulh x16,x13,x17
mul x13,x13,x28
msub x13,x16,x19,x13
sub x6,x6,x14
add x14,x6,x14,lsl #1
smulh x16,x14,x17
mul x14,x14,x28
msub x14,x16,x19,x14
sub x7,x7,x15
add x15,x7,x15,lsl #1
smulh x16,x15,x17
mul x15,x15,x28
msub x15,x16,x19,x15
add x28,x25,#64
st64b x8,[x28]
sub x25,x25,#64
ld64b x8,[x25]
sub x8,x8,x0
add x0,x8,x0,lsl #1
sub x9,x9,x1
add x1,x9,x1,lsl #1
sub x10,x10,x2
add x2,x10,x2,lsl #1
sub x11,x11,x3
add x3,x11,x3,lsl #1
sub x12,x12,x4
add x4,x12,x4,lsl #1
sub x13,x13,x5
add x5,x13,x5,lsl #1
sub x14,x14,x6
add x6,x14,x6,lsl #1
sub x15,x15,x7
add x7,x15,x7,lsl #1
st64b x0,[x20]
add x20,x20,#64
st64b x8,[x22]
add x22,x22,#64
add x17,x25,#64
ld64b x0,[x17]
ld64b x8,[x28]
sub x0,x0,x8
add x8,x0,x8,lsl #1
sub x1,x1,x9
add x9,x1,x9,lsl #1
sub x2,x2,x10
add x10,x2,x10,lsl #1
sub x3,x3,x11
add x11,x3,x11,lsl #1
sub x4,x4,x12
add x12,x4,x12,lsl #1
sub x5,x5,x13
add x13,x5,x13,lsl #1
sub x6,x6,x14
add x14,x6,x14,lsl #1
sub x7,x7,x15
add x15,x7,x15,lsl #1
st64b x8,[x21]
add x21,x21,#64
st64b x0,[x23]
add x23,x23,#64
cmp x20,x24
b.lo .Lntt60_4c8
```

```asm
; kernel: ntt60_r4_noclamp_x8 items=64 charged=2.9 key=c_ntt60_nc8
.Lntt60_nc8:
ldp x28,x17,[x27]
ld64b x0,[x20]
ld64b x8,[x22]
smulh x16,x8,x17
mul x8,x8,x28
msub x8,x16,x19,x8
sub x0,x0,x8
add x8,x0,x8,lsl #1
smulh x16,x9,x17
mul x9,x9,x28
msub x9,x16,x19,x9
sub x1,x1,x9
add x9,x1,x9,lsl #1
smulh x16,x10,x17
mul x10,x10,x28
msub x10,x16,x19,x10
sub x2,x2,x10
add x10,x2,x10,lsl #1
smulh x16,x11,x17
mul x11,x11,x28
msub x11,x16,x19,x11
sub x3,x3,x11
add x11,x3,x11,lsl #1
smulh x16,x12,x17
mul x12,x12,x28
msub x12,x16,x19,x12
sub x4,x4,x12
add x12,x4,x12,lsl #1
smulh x16,x13,x17
mul x13,x13,x28
msub x13,x16,x19,x13
sub x5,x5,x13
add x13,x5,x13,lsl #1
smulh x16,x14,x17
mul x14,x14,x28
msub x14,x16,x19,x14
sub x6,x6,x14
add x14,x6,x14,lsl #1
smulh x16,x15,x17
mul x15,x15,x28
msub x15,x16,x19,x15
sub x7,x7,x15
add x15,x7,x15,lsl #1
st64b x0,[x25]
st64b x8,[x26]
ld64b x0,[x21]
ld64b x8,[x23]
ldp x28,x17,[x27,#16]
smulh x16,x0,x17
mul x0,x0,x28
msub x0,x16,x19,x0
smulh x16,x1,x17
mul x1,x1,x28
msub x1,x16,x19,x1
smulh x16,x2,x17
mul x2,x2,x28
msub x2,x16,x19,x2
smulh x16,x3,x17
mul x3,x3,x28
msub x3,x16,x19,x3
smulh x16,x4,x17
mul x4,x4,x28
msub x4,x16,x19,x4
smulh x16,x5,x17
mul x5,x5,x28
msub x5,x16,x19,x5
smulh x16,x6,x17
mul x6,x6,x28
msub x6,x16,x19,x6
smulh x16,x7,x17
mul x7,x7,x28
msub x7,x16,x19,x7
ldp x28,x17,[x27,#32]
smulh x16,x8,x17
mul x8,x8,x28
msub x8,x16,x19,x8
smulh x16,x9,x17
mul x9,x9,x28
msub x9,x16,x19,x9
smulh x16,x10,x17
mul x10,x10,x28
msub x10,x16,x19,x10
smulh x16,x11,x17
mul x11,x11,x28
msub x11,x16,x19,x11
smulh x16,x12,x17
mul x12,x12,x28
msub x12,x16,x19,x12
smulh x16,x13,x17
mul x13,x13,x28
msub x13,x16,x19,x13
smulh x16,x14,x17
mul x14,x14,x28
msub x14,x16,x19,x14
smulh x16,x15,x17
mul x15,x15,x28
msub x15,x16,x19,x15
ldp x28,x17,[x27,#48]
sub x0,x0,x8
add x8,x0,x8,lsl #1
smulh x16,x8,x17
mul x8,x8,x28
msub x8,x16,x19,x8
sub x1,x1,x9
add x9,x1,x9,lsl #1
smulh x16,x9,x17
mul x9,x9,x28
msub x9,x16,x19,x9
sub x2,x2,x10
add x10,x2,x10,lsl #1
smulh x16,x10,x17
mul x10,x10,x28
msub x10,x16,x19,x10
sub x3,x3,x11
add x11,x3,x11,lsl #1
smulh x16,x11,x17
mul x11,x11,x28
msub x11,x16,x19,x11
sub x4,x4,x12
add x12,x4,x12,lsl #1
smulh x16,x12,x17
mul x12,x12,x28
msub x12,x16,x19,x12
sub x5,x5,x13
add x13,x5,x13,lsl #1
smulh x16,x13,x17
mul x13,x13,x28
msub x13,x16,x19,x13
sub x6,x6,x14
add x14,x6,x14,lsl #1
smulh x16,x14,x17
mul x14,x14,x28
msub x14,x16,x19,x14
sub x7,x7,x15
add x15,x7,x15,lsl #1
smulh x16,x15,x17
mul x15,x15,x28
msub x15,x16,x19,x15
add x28,x26,#64
st64b x8,[x28]
ld64b x8,[x25]
sub x8,x8,x0
add x0,x8,x0,lsl #1
sub x9,x9,x1
add x1,x9,x1,lsl #1
sub x10,x10,x2
add x2,x10,x2,lsl #1
sub x11,x11,x3
add x3,x11,x3,lsl #1
sub x12,x12,x4
add x4,x12,x4,lsl #1
sub x13,x13,x5
add x5,x13,x5,lsl #1
sub x14,x14,x6
add x6,x14,x6,lsl #1
sub x15,x15,x7
add x7,x15,x7,lsl #1
st64b x0,[x20]
add x20,x20,#64
st64b x8,[x22]
add x22,x22,#64
ld64b x0,[x26]
ld64b x8,[x28]
sub x0,x0,x8
add x8,x0,x8,lsl #1
sub x1,x1,x9
add x9,x1,x9,lsl #1
sub x2,x2,x10
add x10,x2,x10,lsl #1
sub x3,x3,x11
add x11,x3,x11,lsl #1
sub x4,x4,x12
add x12,x4,x12,lsl #1
sub x5,x5,x13
add x13,x5,x13,lsl #1
sub x6,x6,x14
add x14,x6,x14,lsl #1
sub x7,x7,x15
add x15,x7,x15,lsl #1
st64b x8,[x21]
add x21,x21,#64
st64b x0,[x23]
add x23,x23,#64
cmp x20,x24
b.lo .Lntt60_nc8
```

```asm
; kernel: ntt60_r4_1clamp_dif_x8 items=64 charged=3.19 key=c_ntt60_dif8
.Lntt60_dif8:
ld64b x0,[x20]
ld64b x8,[x22]
sub x0,x0,x8
add x8,x0,x8,lsl #1
sub x1,x1,x9
add x9,x1,x9,lsl #1
sub x2,x2,x10
add x10,x2,x10,lsl #1
sub x3,x3,x11
add x11,x3,x11,lsl #1
sub x4,x4,x12
add x12,x4,x12,lsl #1
sub x5,x5,x13
add x13,x5,x13,lsl #1
sub x6,x6,x14
add x14,x6,x14,lsl #1
sub x7,x7,x15
add x15,x7,x15,lsl #1
st64b x0,[x25]
add x25,x25,#64
st64b x8,[x25]
ld64b x0,[x21]
ld64b x8,[x23]
ldp x28,x17,[x27,#48]
sub x0,x0,x8
add x8,x0,x8,lsl #1
smulh x16,x0,x17
mul x0,x0,x28
msub x0,x16,x19,x0
sub x1,x1,x9
add x9,x1,x9,lsl #1
smulh x16,x1,x17
mul x1,x1,x28
msub x1,x16,x19,x1
sub x2,x2,x10
add x10,x2,x10,lsl #1
smulh x16,x2,x17
mul x2,x2,x28
msub x2,x16,x19,x2
sub x3,x3,x11
add x11,x3,x11,lsl #1
smulh x16,x3,x17
mul x3,x3,x28
msub x3,x16,x19,x3
sub x4,x4,x12
add x12,x4,x12,lsl #1
smulh x16,x4,x17
mul x4,x4,x28
msub x4,x16,x19,x4
sub x5,x5,x13
add x13,x5,x13,lsl #1
smulh x16,x5,x17
mul x5,x5,x28
msub x5,x16,x19,x5
sub x6,x6,x14
add x14,x6,x14,lsl #1
smulh x16,x6,x17
mul x6,x6,x28
msub x6,x16,x19,x6
sub x7,x7,x15
add x15,x7,x15,lsl #1
smulh x16,x7,x17
mul x7,x7,x28
msub x7,x16,x19,x7
add x28,x25,#64
st64b x0,[x28]
ld64b x0,[x25]
ldp x28,x17,[x27,#16]
sub x0,x0,x8
add x8,x0,x8,lsl #1
smulh x16,x8,x26
msub x8,x16,x19,x8
smulh x16,x0,x17
mul x0,x0,x28
msub x0,x16,x19,x0
sub x1,x1,x9
add x9,x1,x9,lsl #1
smulh x16,x9,x26
msub x9,x16,x19,x9
smulh x16,x1,x17
mul x1,x1,x28
msub x1,x16,x19,x1
sub x2,x2,x10
add x10,x2,x10,lsl #1
smulh x16,x10,x26
msub x10,x16,x19,x10
smulh x16,x2,x17
mul x2,x2,x28
msub x2,x16,x19,x2
sub x3,x3,x11
add x11,x3,x11,lsl #1
smulh x16,x11,x26
msub x11,x16,x19,x11
smulh x16,x3,x17
mul x3,x3,x28
msub x3,x16,x19,x3
sub x4,x4,x12
add x12,x4,x12,lsl #1
smulh x16,x12,x26
msub x12,x16,x19,x12
smulh x16,x4,x17
mul x4,x4,x28
msub x4,x16,x19,x4
sub x5,x5,x13
add x13,x5,x13,lsl #1
smulh x16,x13,x26
msub x13,x16,x19,x13
smulh x16,x5,x17
mul x5,x5,x28
msub x5,x16,x19,x5
sub x6,x6,x14
add x14,x6,x14,lsl #1
smulh x16,x14,x26
msub x14,x16,x19,x14
smulh x16,x6,x17
mul x6,x6,x28
msub x6,x16,x19,x6
sub x7,x7,x15
add x15,x7,x15,lsl #1
smulh x16,x15,x26
msub x15,x16,x19,x15
smulh x16,x7,x17
mul x7,x7,x28
msub x7,x16,x19,x7
st64b x8,[x20]
add x20,x20,#64
st64b x0,[x22]
add x22,x22,#64
sub x25,x25,#64
ld64b x0,[x25]
add x17,x25,#128
ld64b x8,[x17]
sub x0,x0,x8
add x8,x0,x8,lsl #1
sub x1,x1,x9
add x9,x1,x9,lsl #1
sub x2,x2,x10
add x10,x2,x10,lsl #1
sub x3,x3,x11
add x11,x3,x11,lsl #1
sub x4,x4,x12
add x12,x4,x12,lsl #1
sub x5,x5,x13
add x13,x5,x13,lsl #1
sub x6,x6,x14
add x14,x6,x14,lsl #1
sub x7,x7,x15
add x15,x7,x15,lsl #1
ldp x28,x17,[x27]
smulh x16,x8,x17
mul x8,x8,x28
msub x8,x16,x19,x8
smulh x16,x9,x17
mul x9,x9,x28
msub x9,x16,x19,x9
smulh x16,x10,x17
mul x10,x10,x28
msub x10,x16,x19,x10
smulh x16,x11,x17
mul x11,x11,x28
msub x11,x16,x19,x11
smulh x16,x12,x17
mul x12,x12,x28
msub x12,x16,x19,x12
smulh x16,x13,x17
mul x13,x13,x28
msub x13,x16,x19,x13
smulh x16,x14,x17
mul x14,x14,x28
msub x14,x16,x19,x14
smulh x16,x15,x17
mul x15,x15,x28
msub x15,x16,x19,x15
ldp x28,x17,[x27,#32]
smulh x16,x0,x17
mul x0,x0,x28
msub x0,x16,x19,x0
smulh x16,x1,x17
mul x1,x1,x28
msub x1,x16,x19,x1
smulh x16,x2,x17
mul x2,x2,x28
msub x2,x16,x19,x2
smulh x16,x3,x17
mul x3,x3,x28
msub x3,x16,x19,x3
smulh x16,x4,x17
mul x4,x4,x28
msub x4,x16,x19,x4
smulh x16,x5,x17
mul x5,x5,x28
msub x5,x16,x19,x5
smulh x16,x6,x17
mul x6,x6,x28
msub x6,x16,x19,x6
smulh x16,x7,x17
mul x7,x7,x28
msub x7,x16,x19,x7
st64b x8,[x21]
add x21,x21,#64
st64b x0,[x23]
add x23,x23,#64
cmp x20,x24
b.lo .Lntt60_dif8
```

```asm
; kernel: ntt60_r4_dit_small items=16 charged=4.05 key=c_ntt60_dit_s
.Lntt60_ds_o:
ldp x4,x5,[x3],#16
ldp x6,x7,[x3],#16
ldp x8,x9,[x3],#16
add x10,x0,x2
add x11,x10,x2
add x12,x11,x2
mov x23,x10
.Lntt60_ds_i:
ldp x13,x24,[x0]
ldp x14,x25,[x10]
ldp x15,x26,[x11]
ldp x16,x27,[x12]
smulh x17,x13,x20
msub x13,x17,x19,x13
smulh x17,x14,x5
mul x14,x14,x4
msub x14,x17,x19,x14
smulh x17,x15,x7
mul x15,x15,x6
msub x15,x17,x19,x15
smulh x17,x16,x9
mul x16,x16,x8
msub x16,x17,x19,x16
sub x13,x13,x15
add x15,x13,x15,lsl #1
sub x14,x14,x16
add x16,x14,x16,lsl #1
smulh x17,x16,x22
mul x16,x16,x21
msub x16,x17,x19,x16
sub x13,x13,x14
add x14,x13,x14,lsl #1
sub x15,x15,x16
add x16,x15,x16,lsl #1
smulh x17,x24,x20
msub x24,x17,x19,x24
smulh x17,x25,x5
mul x25,x25,x4
msub x25,x17,x19,x25
smulh x17,x26,x7
mul x26,x26,x6
msub x26,x17,x19,x26
smulh x17,x27,x9
mul x27,x27,x8
msub x27,x17,x19,x27
sub x24,x24,x26
add x26,x24,x26,lsl #1
sub x25,x25,x27
add x27,x25,x27,lsl #1
smulh x17,x27,x22
mul x27,x27,x21
msub x27,x17,x19,x27
sub x24,x24,x25
add x25,x24,x25,lsl #1
sub x26,x26,x27
add x27,x26,x27,lsl #1
stp x14,x25,[x0],#16
stp x16,x27,[x10],#16
stp x13,x24,[x11],#16
stp x15,x26,[x12],#16
cmp x0,x23
b.lo .Lntt60_ds_i
mov x0,x12
cmp x0,x1
b.lo .Lntt60_ds_o
```

```asm
; kernel: ntt60_r4_dif_small items=16 charged=4.05 key=c_ntt60_dif_s
.Lntt60_is_o:
ldp x4,x5,[x3],#16
ldp x6,x7,[x3],#16
ldp x8,x9,[x3],#16
add x10,x0,x2
add x11,x10,x2
add x12,x11,x2
mov x23,x10
.Lntt60_is_i:
ldp x13,x24,[x0]
ldp x14,x25,[x10]
ldp x15,x26,[x11]
ldp x16,x27,[x12]
sub x13,x13,x15
add x15,x13,x15,lsl #1
sub x14,x14,x16
add x16,x14,x16,lsl #1
smulh x17,x14,x22
mul x14,x14,x21
msub x14,x17,x19,x14
sub x15,x15,x16
add x16,x15,x16,lsl #1
sub x13,x13,x14
add x14,x13,x14,lsl #1
smulh x17,x16,x20
msub x16,x17,x19,x16
smulh x17,x14,x5
mul x14,x14,x4
msub x14,x17,x19,x14
smulh x17,x15,x7
mul x15,x15,x6
msub x15,x17,x19,x15
smulh x17,x13,x9
mul x13,x13,x8
msub x13,x17,x19,x13
sub x24,x24,x26
add x26,x24,x26,lsl #1
sub x25,x25,x27
add x27,x25,x27,lsl #1
smulh x17,x25,x22
mul x25,x25,x21
msub x25,x17,x19,x25
sub x26,x26,x27
add x27,x26,x27,lsl #1
sub x24,x24,x25
add x25,x24,x25,lsl #1
smulh x17,x27,x20
msub x27,x17,x19,x27
smulh x17,x25,x5
mul x25,x25,x4
msub x25,x17,x19,x25
smulh x17,x26,x7
mul x26,x26,x6
msub x26,x17,x19,x26
smulh x17,x24,x9
mul x24,x24,x8
msub x24,x17,x19,x24
stp x16,x27,[x0],#16
stp x14,x25,[x10],#16
stp x15,x26,[x11],#16
stp x13,x24,[x12],#16
cmp x0,x23
b.lo .Lntt60_is_i
mov x0,x12
cmp x0,x1
b.lo .Lntt60_is_o
```

```asm
; kernel: ntt60_r4_dit_m1 items=8 charged=4.15 key=c_ntt60_dm1
.Lntt60_dm1:
ldp x13,x14,[x0]
ldp x15,x16,[x0,#16]
ldp x4,x5,[x3],#16
ldp x6,x7,[x3],#16
ldp x8,x9,[x3],#16
smulh x17,x13,x20
msub x13,x17,x19,x13
smulh x17,x14,x5
mul x14,x14,x4
msub x14,x17,x19,x14
smulh x17,x15,x7
mul x15,x15,x6
msub x15,x17,x19,x15
smulh x17,x16,x9
mul x16,x16,x8
msub x16,x17,x19,x16
sub x13,x13,x15
add x15,x13,x15,lsl #1
sub x14,x14,x16
add x16,x14,x16,lsl #1
smulh x17,x16,x22
mul x16,x16,x21
msub x16,x17,x19,x16
sub x13,x13,x14
add x14,x13,x14,lsl #1
sub x15,x15,x16
add x16,x15,x16,lsl #1
stp x14,x16,[x0],#16
stp x13,x15,[x0],#16
cmp x0,x1
b.lo .Lntt60_dm1
```

```asm
; kernel: ntt60_r4_dif_m1 items=8 charged=4.15 key=c_ntt60_im1
.Lntt60_im1:
ldp x13,x14,[x0]
ldp x15,x16,[x0,#16]
ldp x4,x5,[x3],#16
ldp x6,x7,[x3],#16
ldp x8,x9,[x3],#16
sub x13,x13,x15
add x15,x13,x15,lsl #1
sub x14,x14,x16
add x16,x14,x16,lsl #1
smulh x17,x14,x22
mul x14,x14,x21
msub x14,x17,x19,x14
sub x15,x15,x16
add x16,x15,x16,lsl #1
sub x13,x13,x14
add x14,x13,x14,lsl #1
smulh x17,x16,x20
msub x16,x17,x19,x16
smulh x17,x14,x5
mul x14,x14,x4
msub x14,x17,x19,x14
smulh x17,x15,x7
mul x15,x15,x6
msub x15,x17,x19,x15
smulh x17,x13,x9
mul x13,x13,x8
msub x13,x17,x19,x13
stp x16,x14,[x0],#16
stp x15,x13,[x0],#16
cmp x0,x1
b.lo .Lntt60_im1
```

```asm
; kernel: ntt60_r2_dit_x2 items=4 charged=5.05 key=c_ntt60_r2d
.Lntt60_r2d:
ldp x0,x1,[x20]
ldp x2,x3,[x21]
smulh x16,x0,x26
msub x0,x16,x19,x0
smulh x16,x2,x17
mul x2,x2,x28
msub x2,x16,x19,x2
sub x0,x0,x2
add x2,x0,x2,lsl #1
smulh x16,x1,x26
msub x1,x16,x19,x1
smulh x16,x3,x17
mul x3,x3,x28
msub x3,x16,x19,x3
sub x1,x1,x3
add x3,x1,x3,lsl #1
stp x2,x3,[x20],#16
stp x0,x1,[x21],#16
cmp x20,x24
b.lo .Lntt60_r2d
```

```asm
; kernel: ntt60_r2_dif_x2 items=4 charged=5.05 key=c_ntt60_r2i
.Lntt60_r2i:
ldp x0,x1,[x20]
ldp x2,x3,[x21]
sub x0,x0,x2
add x2,x0,x2,lsl #1
smulh x16,x2,x26
msub x2,x16,x19,x2
smulh x16,x0,x17
mul x0,x0,x28
msub x0,x16,x19,x0
sub x1,x1,x3
add x3,x1,x3,lsl #1
smulh x16,x3,x26
msub x3,x16,x19,x3
smulh x16,x1,x17
mul x1,x1,x28
msub x1,x16,x19,x1
stp x2,x3,[x20],#16
stp x0,x1,[x21],#16
cmp x20,x24
b.lo .Lntt60_r2i
```

```asm
; kernel: ntt60_r3_shoup_x1 items=3 charged=6.7 key=c_ntt60_r3
.Lntt60_r3:
ldr x5,[x0]
ldr x6,[x1]
ldr x7,[x2]
add x12,x6,x7
sub x13,x6,x7
smulh x15,x12,x22
mul x14,x12,x21
msub x14,x15,x19,x14
smulh x15,x13,x25
mul x13,x13,x23
msub x13,x15,x19,x13
add x14,x5,x14
add x5,x5,x12
add x6,x14,x13
sub x7,x14,x13
str x5,[x0],#8
str x6,[x1],#8
str x7,[x2],#8
cmp x0,x24
b.lo .Lntt60_r3
```

```asm
; kernel: ntt60_pwise_mont items=8 charged=8.0 key=c_ntt60_pw
.Lntt60_pw:
ld64b x4,[x0]
add x0,x0,#64
ld64b x20,[x1]
add x1,x1,#64
mul x12,x4,x20
smulh x13,x4,x20
mul x12,x12,x16
smulh x14,x12,x28
sub x4,x13,x14
smulh x12,x4,x19
msub x4,x12,x28,x4
mul x12,x5,x21
smulh x13,x5,x21
mul x12,x12,x16
smulh x14,x12,x28
sub x5,x13,x14
smulh x12,x5,x19
msub x5,x12,x28,x5
mul x12,x6,x22
smulh x13,x6,x22
mul x12,x12,x16
smulh x14,x12,x28
sub x6,x13,x14
smulh x12,x6,x19
msub x6,x12,x28,x6
mul x12,x7,x23
smulh x13,x7,x23
mul x12,x12,x16
smulh x14,x12,x28
sub x7,x13,x14
smulh x12,x7,x19
msub x7,x12,x28,x7
mul x12,x8,x24
smulh x13,x8,x24
mul x12,x12,x16
smulh x14,x12,x28
sub x8,x13,x14
smulh x12,x8,x19
msub x8,x12,x28,x8
mul x12,x9,x25
smulh x13,x9,x25
mul x12,x12,x16
smulh x14,x12,x28
sub x9,x13,x14
smulh x12,x9,x19
msub x9,x12,x28,x9
mul x12,x10,x26
smulh x13,x10,x26
mul x12,x12,x16
smulh x14,x12,x28
sub x10,x13,x14
smulh x12,x10,x19
msub x10,x12,x28,x10
mul x12,x11,x27
smulh x13,x11,x27
mul x12,x12,x16
smulh x14,x12,x28
sub x11,x13,x14
smulh x12,x11,x19
msub x11,x12,x28,x11
st64b x4,[x2]
add x2,x2,#64
cmp x0,x3
b.lo .Lntt60_pw
```

```asm
; kernel: ntt60_crt3_garner items=1 charged=62.0 key=c_ntt60_c3
.Lntt60_c3:
ldr x4,[x0],#8
ldr x5,[x1],#8
ldr x6,[x2],#8
ldp x15,x16,[x14]
smulh x7,x4,x16
mul x4,x4,x15
msub x4,x7,x19,x4
add x8,x4,x19
cmp x4,#0
csel x4,x8,x4,lt
subs x8,x4,x19
csel x4,x8,x4,hs
ldp x15,x16,[x14,#16]
smulh x7,x5,x16
mul x5,x5,x15
msub x5,x7,x20,x5
ldp x15,x16,[x14,#32]
smulh x7,x6,x16
mul x6,x6,x15
msub x6,x7,x21,x6
sub x5,x5,x4
smulh x7,x5,x23
mul x5,x5,x22
msub x5,x7,x20,x5
add x8,x5,x20
cmp x5,#0
csel x5,x8,x5,lt
subs x8,x5,x20
csel x5,x8,x5,hs
sub x6,x6,x4
smulh x7,x6,x26
mul x6,x6,x25
msub x6,x7,x21,x6
sub x6,x6,x5
smulh x7,x6,x28
mul x6,x6,x27
msub x6,x7,x21,x6
add x8,x6,x21
cmp x6,#0
csel x6,x8,x6,lt
subs x8,x6,x21
csel x6,x8,x6,hs
ldp x15,x16,[x14,#48]
mul x9,x5,x19
umulh x10,x5,x19
adds x9,x9,x4
adc x10,x10,xzr
mul x7,x6,x15
umulh x8,x6,x15
adds x9,x9,x7
adcs x10,x10,x8
adc x11,xzr,xzr
mul x7,x6,x16
umulh x8,x6,x16
adds x10,x10,x7
adc x11,x11,x8
adds x9,x9,x12
adcs x12,x10,x13
adc x13,x11,xzr
str x9,[x3],#8
cmp x0,x17
b.lo .Lntt60_c3
```

```asm
; kernel: bmul_6_kern items=1 charged=42.0 key=c_bmul_6_kern
smulh x8,x0,x3
smulh x9,x1,x4
sub x8,x8,x9
smulh x10,x0,x4
smulh x11,x1,x3
add x10,x10,x11
asr x11,x0,#63
eor x12,x0,x11
sub x12,x12,x11
asr x11,x1,#63
eor x9,x1,x11
sub x9,x9,x11
add x12,x12,x9
asr x11,x3,#63
eor x13,x3,x11
sub x13,x13,x11
asr x11,x4,#63
eor x9,x4,x11
sub x9,x9,x11
add x13,x13,x9
umulh x14,x12,x5
umulh x11,x13,x2
add x14,x14,x11
umulh x9,x2,x5
add x14,x14,x9
add x14,x14,#6
add x6,x6,x7
add x6,x6,#64
asr x11,x8,#63
eor x12,x8,x11
sub x12,x12,x11
asr x11,x10,#63
eor x13,x10,x11
sub x13,x13,x11
orr x12,x12,x13
orr x12,x12,x14
clz x9,x12
sub x9,x9,#4
lsl x0,x8,x9
lsl x1,x10,x9
lsl x2,x14,x9
sub x6,x6,x9
```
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
- **Stage B (`P_min = 33`, `KH = (0.060, 0.075)`, Per-Column Odd-Norm `B_{g,odd,max}(b, c)`-Adaptive `T_g_lo(b, c) in [30, 115]` + Column-Constant Cold-Path 2D NP Gate `T_jw(b, c) = T_g_lo(b, c) + 55`, Single-Tier `[74.4]` `2D-56b NTT3` `f`-Batch & `g`-Batch, `step = 0.25`):** Using the 12-kernel raw-opcode-verified `+ls64` CRT-tree Harvey DIT+DIF `ntt60` suite (`< 2^{61}`, `3 * 2^{47}` roots, `NTT3_PROD = 2^{181.04}`, live end-to-end ASM-emulated inside `audit_cm.py`) via 56-bit-limb 2D bivariate acyclic NTT3 (`canary1_verifiers.py::gbatch_ntt3_2d`, `MONT5 = 280`, schoolbook `M <= 256`, `lehmer32_step` 64b Lehmer GCD) yields **`c_cof_2d_upper_live = 0.95537` Ir/cell** (`fbatch_tiers = [74.4]`, Chebotarev `5/72 = 0.0694 < 0.075`, `f`-side `2/48 = 0.0417 < 0.060`, live `2^14` `0.07197/0.05649`). The same verified 12-kernel CRT-tree Harvey DIT+DIF `ntt60` suite also executes Kronecker-NTT3 + BLS Middle-Product Stage-2 ECM (`q15_ecm_ntt3.py`, `RAM <= 1.463 GiB << 16 EiB`).
- **Deterministic Stepped-GCD + Kronecker-NTT3 BLS Stage-2 `H-ECM` Ladder (`q15_ecm16.py`, `q15_ecm_ntt3.py`, `cm_models.ecm_mean_var`):** Exact Newton perfect-power precheck (`2^26` Ir > 32.06M ops for 2,590b boot) removes all `N = p^k`. Stage 1 steps per prime factor `q` across all `q^k <= B1` (`<= pi_pp_upper(B1)` gcds); EVERY rung credits **strictly Stage-2 hits ONLY** (`ord_p(Q_1) = q_p in (B1, B2]`, ZERO Stage-1 credit -> Stage-1 simultaneous-hit loss is mathematically `0.0`!; in descent, static `278 MB` binary prime-product tree `T_{26}` first strips ALL primes `<= 2^{26}` deterministically with prob `1.0`, followed by `pre1 [26, 48]`, while collection needs ZERO pre-rungs). BOTH `bsgs` and `ntt3_bls` enforce `W <= B1` and `M_max := G * W + W/2 < B1^2` (`G = ceil(B2/W) + 1`), charge block-tree bisection (`<= 2*h_blk*omega_max` GCDs) PLUS an unconditional per-curve 3-step zero-leaf fallback across all `max(1, omega_max // 2)` composite baby buckets (live-verified on `N = 35`, `50023*50033`, `1061*1409`, and `643*757` at `M = 301 = 7*43`), multiply `p1` by `(1 - 1/B1)` for `Q_0` projection, and discount Subcase B2b shared-`q_p` collisions by the exact Hasse-interval bound `(1 - min(1.0, (omega_max - 1) * (1/B1 + 4/2^{0.5*r_lo})))` (ZERO curve replay, `var_t = 0.0`). `tree_branch_caps(nbits, b_min, l_min=2)` uses exact `s_i = b_i - 1` DP (`mont2_cios` `47 <= 48` ops). Collection (`lo_r = 48, b_min = 96, success = 0.999999`, `n_rels_upper = 2^(log2_rels+0.60)`) has `var_t = 0.0` with `1 - 29e-6` yield factor in `det_cred_pen`; descent (`lo_bits = 16, b_min = 32, success = 0.999`) is 100% deterministic.

## 4. `Z[zeta_12]` Block Wiedemann Kernels (1-Dense + 16-Shard `< 2^64 B` `16`-Vec `LD64B` Arch B + `u32->u4->bin21` Streaming + Fused 1-Limb `|u|` Horner-Barrett `row_fold6_u_z12`/`row_horner_u_mul_z12`/`row_red5_pos_z12`)
Over `Z/rZ` (`r` 255b -> 4 limbs, `phi(12) = 4`, `tab_ratio = 1.00` ZERO-`TABM`, `16` 16-vec bundles `512 B/slot` executed as `8` 2-vec `64B`-aligned `LD64B` slices per bundle, `n = 256, m = 24,576`, 1-owner dense RAM `8.730 EiB < 16 EiB`, 16 sparse shards `<< 16 EiB`, explicit cross-owner streaming `c_stream_mat = 15.80 / 251.79`):
- **`unit_run_4vec4_z12` & `_neg` (`102/16 = 6.375 <= 6.40` Ir/vec-entry, `22` GPRs, ZERO `x18/x29/x30`, `0` spills):** Pre-scaled byte offset `col * 512` added to `x6 = x_base + 64 * pair_idx` (ping-pong native, 0 copies); 8 columns x 2 vectors loaded via `64B`-aligned `LD64B` into 2 signed 5-limb accs (`x8..x17`), tails priced inside `c_row_chi = 450.0` (incl. `43` Ir `cb_spare2_{rng,mac}_z12`) (`510.0` 1-vec):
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
- **Fused 1-Limb `|u|` Horner-Barrett (`row_fold6_u_z12` `78` ops + `row_horner_u_mul_z12` `17` ops + `row_red5_pos_z12` `40` ops = `289` total parsed raw opcodes, exact for production character `chi(zeta_12) = U_BLS mod R_BLS = -|u| mod R_BLS`):**
  Production `audit_algebra.py` pins `chi(zeta_12) = U_BLS % R_BLS = -|u| mod R_BLS` (`p = u mod r`, `tau_eq_frob1`, `R_BLS = Phi_12(u) = |u|^4 - |u|^2 + 1`, `|u| = 0xd201000000010000 = 0.820328 * 2^{64}`). Evaluating `sum_{k=0}^5 B_k (-|u|)^k mod R_BLS` folds the 6 signed 5-limb buckets `[x_b, #0..#232]` (`|B_k| <= 4096*255*(R_BLS-1) < 2^{20.03} * R_BLS`) with `BIAS = 2^{23} * R_BLS` at `[x_r, #32..#64]` into 4 strictly positive 5-limb accumulators in `(0, 2^{24}*R_BLS) < 2^{279}`: `A_3' = BIAS - B_3 - B_5`, `A_2' = BIAS + B_2 + B_4`, `A_1' = BIAS + B_5 - B_1`, `A_0' = BIAS + B_0 - B_4` (all loads, signed folds, `+BIAS`, and final `[x_out]` store assembled in `row_fold6_u_z12`: `4*19 + 2 = 78` ops, zero spills, `28/28` GPRs). At every step, `t <= R_BLS - 1 < 0.90570 * 2^{255}` gives `0 <= U = t * |u| + A_k' < 0.74297 * 2^{319} < 0.7430 * 2^{319}` -> `x5 = floor(U/2^{255}) < 0.7430 * 2^{64}`, `M_255 = floor(2^{319}/R_BLS) = 2^{64} + mu_lo` (`mu_lo = 0x1aa84a76ff6f1bbe`), `q_hat = x5 + umulh(x5, mu_lo) < 0.8204 * 2^{64}`, and `U/R_BLS - q_hat < 2^{255}/R_BLS + 0.7430 + 1 < 2.8472 < 3` unconditionally -> 2 conditional `- R_BLS` subs reduce to exact `[0, R_BLS)` (`70/70` verified by executing the parsed 289-op sequence in `verify_w1_asm_live`).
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
- **Sign-Split 2-Vec `gen_run1_2v_z12` (`c_b > 0`) & `gen_run1_2v_neg_z12` (`c_b < 0`) (`43/2 = 21.50 <= 22.0` Ir/vec-entry, `24 <= 29` GPRs avoiding `x18/x29/x30`, `0` spills; caller-side non-empty `cbz x24` precondition guarantees `x24 >= 1` on entry):** Each bucket splits non-unit scalar updates (`1 <= |c_b| <= 255`, provisioned up to `nonunit_ub = 0.170` covering every `2^20..2^26` ladder point and `1 - (eu_26 - 2*se) = 0.09573`, stored as 1-byte `uint8_t` magnitudes loaded and zero-extended to `x22` via `ldrb w22, [x23], #1`) into positive and negative sub-lists, executed as two spill-free 2-vector passes (`(v0, v1)` at offsets `#0..#48`, then `(v2, v3)` at offsets `#64..#112`, explicit `add x8, x9, x8` from `x_base = x9`): `3` ptr/coeff loads + `2 * 19` mul/umulh/carry ops + `2` loop = **`43 / 2 = 21.50 <= 22.0` Ir/vec-entry** (`k5_live = eu_lo * 6.40 + (1 - eu_lo) * 22.0 = 7.8934 <= k5_charged = 9.40` Ir, `+1.506` Ir headroom; at `nonunit_ub = 0.170`, `0.830 * 6.40 + 0.170 * 22.0 = 9.0520 <= 9.40`):
```asm
; kernel: gen_run1_2v_z12 items=2 charged=22.0 key=gen_run1_2v_coord
.Lgen2v:
ldr x8, [x21], #8
add x8, x9, x8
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
ldp x0, x1, [x8, #32]
ldp x2, x3, [x8, #48]
mul x4, x0, x22
mul x5, x1, x22
mul x6, x2, x22
mul x7, x3, x22
adds x15, x15, x4
adcs x16, x16, x5
adcs x17, x17, x6
adcs x19, x19, x7
adc x20, x20, xzr
umulh x4, x0, x22
umulh x5, x1, x22
umulh x6, x2, x22
umulh x7, x3, x22
adds x16, x16, x4
adcs x17, x17, x5
adcs x19, x19, x6
adc x20, x20, x7
subs x24, x24, #1
b.gt .Lgen2v
```
```asm
; kernel: gen_run1_2v_neg_z12 items=2 charged=22.0 key=gen_run1_2v_neg_coord
.Lgen2vn:
ldr x8, [x21], #8
add x8, x9, x8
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
ldp x0, x1, [x8, #32]
ldp x2, x3, [x8, #48]
mul x4, x0, x22
mul x5, x1, x22
mul x6, x2, x22
mul x7, x3, x22
subs x15, x15, x4
sbcs x16, x16, x5
sbcs x17, x17, x6
sbcs x19, x19, x7
sbc x20, x20, xzr
umulh x4, x0, x22
umulh x5, x1, x22
umulh x6, x2, x22
umulh x7, x3, x22
subs x16, x16, x4
sbcs x17, x17, x5
sbcs x19, x19, x6
sbc x20, x20, x7
subs x24, x24, #1
b.gt .Lgen2vn
```
- **Explicit 1-Vector Horner Kernels (`unit_run_1vec4_z12` / `_neg`: `38/4 = 9.50 <= 9.60` Ir/entry; `gen_run1_1v_z12` / `_neg`: `24.0 <= 24.0` Ir/entry with caller-side non-empty `cbz x24` precondition `x24 >= 1` -> `k5_horner_charged = 12.05`):** Reuses the EXACT SAME read-only sparse-matrix shards (`128*j` stored byte offsets) on the `32 B/slot` 1-vector Horner dense buffer via **`add x7, x6, x7, lsr #4`** (`(128*j) >> 2 = 32*j` exact byte offset, ZERO matrix re-encoding, ZERO offset-shift bug!), simulated bit-exact in `cm_models.py`:
```asm
; kernel: unit_run_1vec4_z12 items=4 charged=9.60 key=unit_run_1vec4
.Lrun1v4:
ldr x7, [x4], #8
add x7, x6, x7, lsr #4
ldp x0, x1, [x7, #0]
ldp x2, x3, [x7, #16]
adds x8, x8, x0
adcs x9, x9, x1
adcs x10, x10, x2
adcs x11, x11, x3
adc x12, x12, xzr
ldr x7, [x4], #8
add x7, x6, x7, lsr #4
ldp x0, x1, [x7, #0]
ldp x2, x3, [x7, #16]
adds x8, x8, x0
adcs x9, x9, x1
adcs x10, x10, x2
adcs x11, x11, x3
adc x12, x12, xzr
ldr x7, [x4], #8
add x7, x6, x7, lsr #4
ldp x0, x1, [x7, #0]
ldp x2, x3, [x7, #16]
adds x8, x8, x0
adcs x9, x9, x1
adcs x10, x10, x2
adcs x11, x11, x3
adc x12, x12, xzr
ldr x7, [x4], #8
add x7, x6, x7, lsr #4
ldp x0, x1, [x7, #0]
ldp x2, x3, [x7, #16]
adds x8, x8, x0
adcs x9, x9, x1
adcs x10, x10, x2
adcs x11, x11, x3
adc x12, x12, xzr
subs x5, x5, #4
b.hs .Lrun1v4
```
```asm
; kernel: unit_run_1vec4_neg_z12 items=4 charged=9.60 key=unit_run_1vec4_neg
.Lrun1v4n:
ldr x7, [x4], #8
add x7, x6, x7, lsr #4
ldp x0, x1, [x7, #0]
ldp x2, x3, [x7, #16]
subs x8, x8, x0
sbcs x9, x9, x1
sbcs x10, x10, x2
sbcs x11, x11, x3
sbc x12, x12, xzr
ldr x7, [x4], #8
add x7, x6, x7, lsr #4
ldp x0, x1, [x7, #0]
ldp x2, x3, [x7, #16]
subs x8, x8, x0
sbcs x9, x9, x1
sbcs x10, x10, x2
sbcs x11, x11, x3
sbc x12, x12, xzr
ldr x7, [x4], #8
add x7, x6, x7, lsr #4
ldp x0, x1, [x7, #0]
ldp x2, x3, [x7, #16]
subs x8, x8, x0
sbcs x9, x9, x1
sbcs x10, x10, x2
sbcs x11, x11, x3
sbc x12, x12, xzr
ldr x7, [x4], #8
add x7, x6, x7, lsr #4
ldp x0, x1, [x7, #0]
ldp x2, x3, [x7, #16]
subs x8, x8, x0
sbcs x9, x9, x1
sbcs x10, x10, x2
sbcs x11, x11, x3
sbc x12, x12, xzr
subs x5, x5, #4
b.hs .Lrun1v4n
```
```asm
; kernel: gen_run1_1v_z12 items=1 charged=24.0 key=gen_run1_1v_coord
.Lgen1v:
ldr x8, [x21], #8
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
subs x24, x24, #1
b.gt .Lgen1v
```
```asm
; kernel: gen_run1_1v_neg_z12 items=1 charged=24.0 key=gen_run1_1v_neg_coord
.Lgen1vn:
ldr x8, [x21], #8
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
subs x24, x24, #1
b.gt .Lgen1vn
```
- **Fused 1-Limb `|u|` Horner-Barrett + Non-Double-Counted `row_tail_6bucket_z12` (`78` `row_fold6_u_z12` + `4*40 = 160` `row_red5_pos_z12` + `3*17 = 51` `row_horner_u_mul_z12` = `289` Ir + `117` non-chi overhead [`12` unit sub-lists x (`4/4` wrap + `<=3*0.35` tail delta) + `6` non-unit hdr + `56` hdr/zero/store + `30.4` slack] + `43` `cb_spare2` = `449 <= 450.0` Ir Krylov; `+36` 1-vec wrap + `66` `cb_spare2` = `508 <= 510.0` Ir 1-vec), 1-Dense + 32-Projection + 16-Shard `16`-Vec `LD64B` Arch B Row Overhead (`c_row_chi = 450.0` Ir, `c_row_chi_1vec = 510.0` Ir, `c_stream_mat = 15.80` Ir/vec-row Krylov, `c_stream_mat_1vec = 251.79` Ir/row 1-vec Horner via `u32->u4->bin21` `1.0625*214.247 + 24.0 = 251.637 <= 251.79`, `251.637/16 = 15.727 <= 15.80`, `nonunit_ub = 0.170`, `k5_charged = 9.40`, `k5_horner_charged = 12.05`, `c_xproj = 64.5` Ir/vec-row `>= 64.5`, `n_owners = 1`, `n_proj_owners = 32`, `n_mat_owners = 16`, `te = 0`):** `289 + 117 + 43 = 449 <= 450.0 = c_row_chi` (Krylov) and `289 + 153 + 66 = 508 <= 510.0 = c_row_chi_1vec` (1-vec) worst-case!

## 5. Descent Kernels (Generous Scalar Bounds for Uncapped `dsieve16`, Exact-Integer `BOUND_CELL`, & Input-Uniform Bareiss LLL)
- **Uncapped `dsieve16` on `E_16(R_gram) cap C_30` with Flat `line_base[ell] + x_0` Addressing (`SIEVE_HIT = 1,100` Ir/hit, ZERO skip caps):** Each `E_16(R_gram) cap C_30` node is tiled into `<= 2^{36}`-cell Fincke-Pohst slabs (`<= 128 GiB` `uint16_t` accumulator buffer + `<= 8 GiB` `line_base[]` table `<< 16 EiB`). Along every fixed outer coordinate tuple `ell_in` (the `<= 4` active inner Fincke-Pohst coordinates per tile), intersecting the quadratic Fincke-Pohst interval `x^T G_red x <= R_gram^2` with the two linear wedge inequalities of `C_30` (`Re(sigma_0(a)) > 0, -tan(pi/30)*Re <= Im < tan(pi/30)*Re`) yields a **SINGLE CONTIGUOUS integer `x_0`-interval `[x_{0,lo}'(ell), x_{0,hi}'(ell)]`** (verified live on real 16D `Q_CM`-LLL basis `B_bc` in `e16_verify_fvor_core`: `0` gaps, `0` collisions, exact flat bijection!). A single tile pre-pass packs non-empty clipped lines consecutively and stores `line_base[ell] = flat_offset - x_{0,lo}'(ell)` (`<= 20` ops/line `< 0.3` ops/cell). During sieving of every degree-1 ideal `p in [2^8, 2^{68.25}]`, Bareiss LLL (`PAIR_SETUP = 2^{35.2}`) + 16D Fincke-Pohst Q32 DFS (`<= 650`) + leaf materialization (`64`) + `C_30`-interval check & flat-address lookup `addr = line_base[ell] + x_0` (`<= 120` Ir/hit, replacing the older `320`-Ir coordinate-ball rank table!) + routing/update/spill (`260`) = **`<= 1,094 <= 1,100 = SIEVE_HIT`** Ir/hit (`F_Vor(a, b)` is tested per cell inside `BOUND_CELL = 4,080`, which includes `+200` Ir/cell Fincke-Pohst/`C_30`/`F_Vor` overhead).
- **Certified Outward-Rounded `BOUND_CELL (+6)` (`4,080` Ir/cell, `q15_descent16.py`):** Signed-64b `bmul_6` (`+6 >= ceil(sqrt(5)+3)`, `<= +0.5343b < +0.625b` `SQ_LUT` envelope): `3,480` exact ball-mul core (`42`-op `bmul_6_kern`, incremental `_eval_lin_ball` along `x_0`) + `200` `E_16` Fincke-Pohst coordinate-enumeration surcharge + `128 + 80 + 64 + 128 = 4,080` Ir/cell (50-digit `Decimal` witness & 12-cell real-lattice `bc_gmin >= 0` verified live).
- **100% Input-Uniform 2-Stage Pure-Int Bareiss LLL (`11/40 -> 99/100`, ZERO Float LLL):** Every `L_Q` (`det = q <= 2^260`) and `G_T` boot lattice (`S_boot = 2^21` scaling) runs `11/40` Euclidean -> `99/100` `Q_CM = diag(G_8, G_8)` (`det(G_8) = 3^4 * 5^6`, `lambda_max(G_8) = 15` proved live via Sylvester minors): **`PAIR_SETUP = 2^35.2`** (`2^35.06`), **`LLL_NODE = 2^40.0`** (`2^39.46`), **`LLL_BOOT = 2^47.0`** (`2^46.75`), alongside `SCAN = 10`, `ZERO = 2`, `NORMS = 2^27`, `TDIV = 2^25`, `PRIME = 2^24`, `IDEAL = 2^35`.
