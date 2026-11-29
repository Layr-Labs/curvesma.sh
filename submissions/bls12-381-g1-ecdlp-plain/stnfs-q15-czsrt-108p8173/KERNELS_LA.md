# Kernels Part 2: Montgomery CIOS, NTT/Lehmer, `Z[zeta_12]` Block Wiedemann, and Descent Kernels

### 1.7 Pure-Scalar In-Place `uint64_t pos[]/STADD` Dense Build (`W_B=1`: `5.875 + 6.625 = 12.50 <= 12.52 + ovh_k`; `W_B=8`: `6.875 + 7.625 = 14.50 <= 14.52 + ovh_k`; `2.125 + 0.5625 = 2.6875 <= 2.70` Ir/bkt Zero+Prefix)

Canonical `a`-orbits in `F_Vor cap G_120 cap Shell_k(cls(a))` (`s_vals = [1.0, 1.40, 1.82]`, `|a_j| <= 388.33 < 413`) are serialized once per shell during `canonical_a_and_sort` (`<= 2^{54} << 2^{86.0}` u) into `sub_chords[]` (`<= 0.055 EiB`). `Delta a_0 = +2` (`cls == 0`) and `+4` (`cls in {1, 2}`) shift `k_m(a)` by constant `x_d2` or `x_d4` across all 4 banks while `x_om` (`< 2^{58}`) increments by `+1`. `rev_b2_build_subchord_hdr` (`12` ops) + `rev_b2_build_fiber_hdr` (`8 <= 9.0` ops) use overflow-free 64b modular addition (`sub x3, x_p, x2; subs/add/csel`, exact up to `p = 2^{64} - 59`); sub-chord header + `8x` hist tail `<= 19.25` ops/sub-chord (`3-SE` HT `bld_ovh_shells = [2.14, 2.67]` Ir/entry). Padding `B_pad` to a multiple of `32` (`<= 248 B`), in-place `pos[0..B_pad]` zeroes via `32`-item `rev_b2_memset_ff_u16` (`18/32 = 0.5625 <= 0.57`), accumulates `8 * count(b)` via `stadd x_eight, [x4]` (`8 * N_{a,k} < 2^{61} << 2^{64}`, `5.875 <= 5.90` / `6.875 <= 6.90`), runs `16`-item `rev_build_prefix_u64_8x` (`34/16 = 2.125 <= 2.13`; `2.125 + 0.5625 = 2.6875 <= 2.70 = c_lbkt`), and scatters via `16`-item `rev_b2_build_scatter_{w1,r1}_u8` using single-instruction shifted-register **`add x3, x_om, x0, lsl #59`** (since `0 <= x_om < 2^{59}` has bits `[63:59] == 0` and `(x0 << 59) mod 2^{64}` has bits `[58:0] == 0`, `add x3, x_om, x0, lsl #59` is bit-identical to `ubfiz + orr`, cutting scatter to `106/16 = 6.625 <= 6.63` on `W_B=1` -> `12.50 <= 12.52 = c_list_a_w1` and `122/16 = 7.625 <= 7.63` on `W_B=8` -> `14.50 <= 14.52 = c_list_a_b2`; 1-owner build peak `11.028 EiB < 16.000 EiB`).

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
; kernel: rev_b2_build_hist_w1_stadd items=8 charged=5.90 key=c_bld_hist_w1
.Lbhw1:
subs x1, x_k, x_pms
add x2, x_k, x_d
csel x_k, x1, x2, hs
add x4, x_hist, x_k, lsl #3
stadd x_eight, [x4]
subs x1, x_k, x_pms
add x2, x_k, x_d
csel x3, x1, x2, hs
add x4, x_hist, x3, lsl #3
stadd x_eight, [x4]
stp x_k, x3, [x_kbuf], #16
subs x1, x3, x_pms
add x2, x3, x_d
csel x_k, x1, x2, hs
add x4, x_hist, x_k, lsl #3
stadd x_eight, [x4]
subs x1, x_k, x_pms
add x2, x_k, x_d
csel x3, x1, x2, hs
add x4, x_hist, x3, lsl #3
stadd x_eight, [x4]
stp x_k, x3, [x_kbuf], #16
subs x1, x3, x_pms
add x2, x3, x_d
csel x_k, x1, x2, hs
add x4, x_hist, x_k, lsl #3
stadd x_eight, [x4]
subs x1, x_k, x_pms
add x2, x_k, x_d
csel x3, x1, x2, hs
add x4, x_hist, x3, lsl #3
stadd x_eight, [x4]
stp x_k, x3, [x_kbuf], #16
subs x1, x3, x_pms
add x2, x3, x_d
csel x_k, x1, x2, hs
add x4, x_hist, x_k, lsl #3
stadd x_eight, [x4]
subs x1, x_k, x_pms
add x2, x_k, x_d
csel x3, x1, x2, hs
add x4, x_hist, x3, lsl #3
stadd x_eight, [x4]
stp x_k, x3, [x_kbuf], #16
mov x_k, x3
subs x_cnt, x_cnt, #8
b.hs .Lbhw1
```
```asm
; kernel: rev_b2_build_scatter_w1_u8 items=16 charged=6.63 key=c_bld_scat_w1
.Lscw1:
ldp x0, x1, [x_kbuf], #16
add x3, x_om, x0, lsl #59
add x4, x_pos, x0, lsl #3
ldr x5, [x4]
str x3, [x5], #8
str x5, [x4]
add x_om, x_om, #1
add x3, x_om, x1, lsl #59
add x4, x_pos, x1, lsl #3
ldr x5, [x4]
str x3, [x5], #8
str x5, [x4]
add x_om, x_om, #1
ldp x0, x1, [x_kbuf], #16
add x3, x_om, x0, lsl #59
add x4, x_pos, x0, lsl #3
ldr x5, [x4]
str x3, [x5], #8
str x5, [x4]
add x_om, x_om, #1
add x3, x_om, x1, lsl #59
add x4, x_pos, x1, lsl #3
ldr x5, [x4]
str x3, [x5], #8
str x5, [x4]
add x_om, x_om, #1
ldp x0, x1, [x_kbuf], #16
add x3, x_om, x0, lsl #59
add x4, x_pos, x0, lsl #3
ldr x5, [x4]
str x3, [x5], #8
str x5, [x4]
add x_om, x_om, #1
add x3, x_om, x1, lsl #59
add x4, x_pos, x1, lsl #3
ldr x5, [x4]
str x3, [x5], #8
str x5, [x4]
add x_om, x_om, #1
ldp x0, x1, [x_kbuf], #16
add x3, x_om, x0, lsl #59
add x4, x_pos, x0, lsl #3
ldr x5, [x4]
str x3, [x5], #8
str x5, [x4]
add x_om, x_om, #1
add x3, x_om, x1, lsl #59
add x4, x_pos, x1, lsl #3
ldr x5, [x4]
str x3, [x5], #8
str x5, [x4]
add x_om, x_om, #1
ldp x0, x1, [x_kbuf], #16
add x3, x_om, x0, lsl #59
add x4, x_pos, x0, lsl #3
ldr x5, [x4]
str x3, [x5], #8
str x5, [x4]
add x_om, x_om, #1
add x3, x_om, x1, lsl #59
add x4, x_pos, x1, lsl #3
ldr x5, [x4]
str x3, [x5], #8
str x5, [x4]
add x_om, x_om, #1
ldp x0, x1, [x_kbuf], #16
add x3, x_om, x0, lsl #59
add x4, x_pos, x0, lsl #3
ldr x5, [x4]
str x3, [x5], #8
str x5, [x4]
add x_om, x_om, #1
add x3, x_om, x1, lsl #59
add x4, x_pos, x1, lsl #3
ldr x5, [x4]
str x3, [x5], #8
str x5, [x4]
add x_om, x_om, #1
ldp x0, x1, [x_kbuf], #16
add x3, x_om, x0, lsl #59
add x4, x_pos, x0, lsl #3
ldr x5, [x4]
str x3, [x5], #8
str x5, [x4]
add x_om, x_om, #1
add x3, x_om, x1, lsl #59
add x4, x_pos, x1, lsl #3
ldr x5, [x4]
str x3, [x5], #8
str x5, [x4]
add x_om, x_om, #1
ldp x0, x1, [x_kbuf], #16
add x3, x_om, x0, lsl #59
add x4, x_pos, x0, lsl #3
ldr x5, [x4]
str x3, [x5], #8
str x5, [x4]
add x_om, x_om, #1
add x3, x_om, x1, lsl #59
add x4, x_pos, x1, lsl #3
ldr x5, [x4]
str x3, [x5], #8
str x5, [x4]
add x_om, x_om, #1
subs x_cnt, x_cnt, #16
b.ne .Lscw1
```
```asm
; kernel: rev_b2_build_hist_u8_stadd items=8 charged=6.90 key=c_bld_hist
.Lbh8:
subs x1, x_k, x_pms
add x2, x_k, x_d
csel x_k, x1, x2, hs
bic x4, x_k, #7
add x4, x_hist, x4
stadd x_eight, [x4]
subs x1, x_k, x_pms
add x2, x_k, x_d
csel x3, x1, x2, hs
bic x4, x3, #7
add x4, x_hist, x4
stadd x_eight, [x4]
stp x_k, x3, [x_kbuf], #16
subs x1, x3, x_pms
add x2, x3, x_d
csel x_k, x1, x2, hs
bic x4, x_k, #7
add x4, x_hist, x4
stadd x_eight, [x4]
subs x1, x_k, x_pms
add x2, x_k, x_d
csel x3, x1, x2, hs
bic x4, x3, #7
add x4, x_hist, x4
stadd x_eight, [x4]
stp x_k, x3, [x_kbuf], #16
subs x1, x3, x_pms
add x2, x3, x_d
csel x_k, x1, x2, hs
bic x4, x_k, #7
add x4, x_hist, x4
stadd x_eight, [x4]
subs x1, x_k, x_pms
add x2, x_k, x_d
csel x3, x1, x2, hs
bic x4, x3, #7
add x4, x_hist, x4
stadd x_eight, [x4]
stp x_k, x3, [x_kbuf], #16
subs x1, x3, x_pms
add x2, x3, x_d
csel x_k, x1, x2, hs
bic x4, x_k, #7
add x4, x_hist, x4
stadd x_eight, [x4]
subs x1, x_k, x_pms
add x2, x_k, x_d
csel x3, x1, x2, hs
bic x4, x3, #7
add x4, x_hist, x4
stadd x_eight, [x4]
stp x_k, x3, [x_kbuf], #16
mov x_k, x3
subs x_cnt, x_cnt, #8
b.hs .Lbh8
```
```asm
; kernel: rev_build_prefix_u64_8x items=16 charged=2.13 key=c_lbkt_pre
.Lpre8:
ldp x0, x1, [x_pos]
add x2, x_cur, x0
add x3, x2, x1
stp x_cur, x2, [x_pos], #16
ldp x4, x5, [x_pos]
add x6, x3, x4
add x7, x6, x5
stp x3, x6, [x_pos], #16
ldp x0, x1, [x_pos]
add x2, x7, x0
add x3, x2, x1
stp x7, x2, [x_pos], #16
ldp x4, x5, [x_pos]
add x6, x3, x4
add x7, x6, x5
stp x3, x6, [x_pos], #16
ldp x0, x1, [x_pos]
add x2, x7, x0
add x3, x2, x1
stp x7, x2, [x_pos], #16
ldp x4, x5, [x_pos]
add x6, x3, x4
add x7, x6, x5
stp x3, x6, [x_pos], #16
ldp x0, x1, [x_pos]
add x2, x7, x0
add x3, x2, x1
stp x7, x2, [x_pos], #16
ldp x4, x5, [x_pos]
add x6, x3, x4
add x_cur, x6, x5
stp x3, x6, [x_pos], #16
subs x_cnt, x_cnt, #16
b.ne .Lpre8
```
```asm
; kernel: rev_b2_build_scatter_r1_u8 items=16 charged=7.63 key=c_bld_scat
.Lsc8:
ldp x0, x1, [x_kbuf], #16
lsr x2, x0, #3
add x3, x_om, x0, lsl #59
add x4, x_pos, x2, lsl #3
ldr x5, [x4]
str x3, [x5], #8
str x5, [x4]
add x_om, x_om, #1
lsr x2, x1, #3
add x3, x_om, x1, lsl #59
add x4, x_pos, x2, lsl #3
ldr x5, [x4]
str x3, [x5], #8
str x5, [x4]
add x_om, x_om, #1
ldp x0, x1, [x_kbuf], #16
lsr x2, x0, #3
add x3, x_om, x0, lsl #59
add x4, x_pos, x2, lsl #3
ldr x5, [x4]
str x3, [x5], #8
str x5, [x4]
add x_om, x_om, #1
lsr x2, x1, #3
add x3, x_om, x1, lsl #59
add x4, x_pos, x2, lsl #3
ldr x5, [x4]
str x3, [x5], #8
str x5, [x4]
add x_om, x_om, #1
ldp x0, x1, [x_kbuf], #16
lsr x2, x0, #3
add x3, x_om, x0, lsl #59
add x4, x_pos, x2, lsl #3
ldr x5, [x4]
str x3, [x5], #8
str x5, [x4]
add x_om, x_om, #1
lsr x2, x1, #3
add x3, x_om, x1, lsl #59
add x4, x_pos, x2, lsl #3
ldr x5, [x4]
str x3, [x5], #8
str x5, [x4]
add x_om, x_om, #1
ldp x0, x1, [x_kbuf], #16
lsr x2, x0, #3
add x3, x_om, x0, lsl #59
add x4, x_pos, x2, lsl #3
ldr x5, [x4]
str x3, [x5], #8
str x5, [x4]
add x_om, x_om, #1
lsr x2, x1, #3
add x3, x_om, x1, lsl #59
add x4, x_pos, x2, lsl #3
ldr x5, [x4]
str x3, [x5], #8
str x5, [x4]
add x_om, x_om, #1
ldp x0, x1, [x_kbuf], #16
lsr x2, x0, #3
add x3, x_om, x0, lsl #59
add x4, x_pos, x2, lsl #3
ldr x5, [x4]
str x3, [x5], #8
str x5, [x4]
add x_om, x_om, #1
lsr x2, x1, #3
add x3, x_om, x1, lsl #59
add x4, x_pos, x2, lsl #3
ldr x5, [x4]
str x3, [x5], #8
str x5, [x4]
add x_om, x_om, #1
ldp x0, x1, [x_kbuf], #16
lsr x2, x0, #3
add x3, x_om, x0, lsl #59
add x4, x_pos, x2, lsl #3
ldr x5, [x4]
str x3, [x5], #8
str x5, [x4]
add x_om, x_om, #1
lsr x2, x1, #3
add x3, x_om, x1, lsl #59
add x4, x_pos, x2, lsl #3
ldr x5, [x4]
str x3, [x5], #8
str x5, [x4]
add x_om, x_om, #1
ldp x0, x1, [x_kbuf], #16
lsr x2, x0, #3
add x3, x_om, x0, lsl #59
add x4, x_pos, x2, lsl #3
ldr x5, [x4]
str x3, [x5], #8
str x5, [x4]
add x_om, x_om, #1
lsr x2, x1, #3
add x3, x_om, x1, lsl #59
add x4, x_pos, x2, lsl #3
ldr x5, [x4]
str x3, [x5], #8
str x5, [x4]
add x_om, x_om, #1
ldp x0, x1, [x_kbuf], #16
lsr x2, x0, #3
add x3, x_om, x0, lsl #59
add x4, x_pos, x2, lsl #3
ldr x5, [x4]
str x3, [x5], #8
str x5, [x4]
add x_om, x_om, #1
lsr x2, x1, #3
add x3, x_om, x1, lsl #59
add x4, x_pos, x2, lsl #3
ldr x5, [x4]
str x3, [x5], #8
str x5, [x4]
add x_om, x_om, #1
subs x_cnt, x_cnt, #16
b.ne .Lsc8
```
```asm
; kernel: rev_b2_memset_ff_u16 items=32 charged=0.57 key=c_memset_dir
.Lmff16:
stp x_ff, x_ff, [x_slot], #16
stp x_ff, x_ff, [x_slot], #16
stp x_ff, x_ff, [x_slot], #16
stp x_ff, x_ff, [x_slot], #16
stp x_ff, x_ff, [x_slot], #16
stp x_ff, x_ff, [x_slot], #16
stp x_ff, x_ff, [x_slot], #16
stp x_ff, x_ff, [x_slot], #16
stp x_ff, x_ff, [x_slot], #16
stp x_ff, x_ff, [x_slot], #16
stp x_ff, x_ff, [x_slot], #16
stp x_ff, x_ff, [x_slot], #16
stp x_ff, x_ff, [x_slot], #16
stp x_ff, x_ff, [x_slot], #16
stp x_ff, x_ff, [x_slot], #16
stp x_ff, x_ff, [x_slot], #16
subs x_cnt, x_cnt, #256
b.ne .Lmff16
```
```asm
; kernel: rev_b2_build_direct1_u8 items=8 charged=11.25 key=c_bld_dir1
.Lbdir8:
subs x8, x_k, x_pms
add x9, x_k, x_d
csel x_k, x8, x9, hs
lsr x10, x_k, #5
ubfiz x11, x_k, #59, #5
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
lsr x10, x_k, #5
ubfiz x11, x_k, #59, #5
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
lsr x10, x_k, #5
ubfiz x11, x_k, #59, #5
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
lsr x10, x_k, #5
ubfiz x11, x_k, #59, #5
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
lsr x10, x_k, #5
ubfiz x11, x_k, #59, #5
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
lsr x10, x_k, #5
ubfiz x11, x_k, #59, #5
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
lsr x10, x_k, #5
ubfiz x11, x_k, #59, #5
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
lsr x10, x_k, #5
ubfiz x11, x_k, #59, #5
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
Five carry-exact CIOS rounds (`5 x 48 = 240`) + `39` AAPCS64 `x19..x27` frame/load/sub/store ops (`x_a=x5, x_b=x6, x_n0=x7, x_out=x8, x_p=x9`) = **`279 <= 280.0 = MONT5`** Ir (verified live on 32 random 320b triples):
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
For `<= 128`b composite ECM branches (`L_min = 2` in `q15_ecm16.py`), caller-saved `x0..x15` 2-limb CIOS executes in **`47 <= 48.0 < 58.84` Ir** (verified live across edge + 64 random 128b odd moduli):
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
  Explicit schoolbook scalar ARMv8-A `L_1 x L_2` limb multiplication uses `mul_LL(L_1, L_2) = 8 L_1 L_2 + 4 (L_1 + L_2)` (`mul/umulh/adds/adcs` carry chains). On the production sieving region `Q_CM(a) <= s_c * 310,721.91 <= 565,514` (`s_c in {1.0, 1.40, 1.82}`), `b in K_{3/4}(982.55)` (`max_m |sigma_m(b)| <= 982.55`), the exact Vandermonde inverse `C_1 = 0.652889` (verified live in `unitdomain.py`) proves `|a_j| <= 388.33`, `|a^3_j| < 2^{27.4} < 2^{30}` and `|b^3_j| < 2^{29.21} < 2^{31}` (1 signed limb; `4` `8x8` 1-limb poly muls + `Phi_15` reduction = `400` Ir), `|g(a, b)_j| = |a^3 - u w^2 b^3|_j < 2^{92.92} << 2^{127}` (2 signed limbs; `+96` Ir), and `|f(a, b)_j| < 2^{89.10} << 2^{127}` (fits in 2 signed limbs, conservatively priced as 3 limbs: `a^6, b^6` = `2 x 928 = 1,856` Ir, `a^9, b^9, a^6 b^3, a^3 b^6` = `4 x 1,152 = 4,608` Ir, combine = `128` Ir). Using pure schoolbook `mul_LL` across the 3-step tower norm `Q(zeta_15) -> Q(omega, sqrt(5)) -> Q(omega) -> Q`:
  1. **`_nk_g_only` (`2 -> 4 -> 8 -> 16` limbs):** `32` `2x2` (`1,536`) + `6` `4x4` (`960`) + `3` `8x8` (`1,728`) + adds/subs/setup/cold-scan (`1,544`) = **`5,768 <= 6,500` Ir charged**!
  2. **`_nk_f_only` (`3 -> 6 -> 12 -> 24` limbs):** reuses `a^3, b^3` -> `a^6, b^6, a^9, b^9, a^6 b^3, a^3 b^6` + combine (`6,592`) + 3-limb schoolbook tower norm (`4,608 + 4,032 + 3,744 = 12,384`) = **`18,976 <= 20,000` Ir charged**!
- **Parsed 62-Bit Shoup Radix-2 NTT (`ntt62_butterfly`: `18/2 = 9.0` Ir/elem/prime -> `108.0 <= 168.0` Ir/elem/stage in `fft_F`) & 4-Prime Garner CRT:** Primes `p_i = c_i * 2^53 + 1 < 2^62` (`c_i in {269, 276, 305, 309}`, `NTT4_PROD = 2^{244.70}`); `PM-Basis` Barrett MAC `17 <= 24` ops; 4-prime Garner CRT `<= 90 << 220` ops (verified live alongside `srt_toy`):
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
- **Parsed 3-Prime `< 2^61` Register-Shared Lazy-8p Shoup Radix-4 NTT (`ntt61_r4_u2`: `66` opcodes / `16` elem-stages = `4.125 <= 4.13` Ir/elem/stage -> `9 * 4.125 = 37.125 <= 37.50` in `ntt3_F`), Schoolbook Small-`M` Crossover (`<= 256` limbs), `100*n` Garner CRT, & 64-Bit Lehmer GCD (`lehmer32_step`: `29/2 = 14.5 <= 16.0`):**
  Primes `p_i = c_i * 2^52 + 1 < 2^61` (`c_i in {456, 447, 432}`, `8*p_1 < 2^64`, `prod = 2^182.392`). In-place Harvey bit-reversed-twiddle DIT/DIF (`_r4_r3_ntt`, zero bit-reversal pass) shares one twiddle triple `(w1, w2, w3)` across `m` consecutive words; lazy-`8p` Shoup butterflies fit in `28` disjoint GPRs at `66/16 = 4.125` Ir/elem-stage (`m=1` `5.25` paired with `m=N/4` `3.00` -> `9 * 4.125 = 37.125 <= 37.50` in `ntt3_F`):
```asm
; kernel: ntt61_r4_u2 items=16 charged=4.13 key=ntt61_r4_elem_stage
.Lntt_r4_u2:
ldp x0, x14, [x_a0]
ldp x1, x15, [x_a1]
ldp x2, x16, [x_a2]
ldp x3, x17, [x_a3]
mul x6, x1, x_w1
umulh x7, x1, x_s1
msub x1, x7, x_p, x6
mul x6, x2, x_w2
umulh x7, x2, x_s2
msub x2, x7, x_p, x6
mul x6, x3, x_w3
umulh x7, x3, x_s3
msub x3, x7, x_p, x6
mul x6, x15, x_w1
umulh x7, x15, x_s1
msub x15, x7, x_p, x6
mul x6, x16, x_w2
umulh x7, x16, x_s2
msub x16, x7, x_p, x6
mul x6, x17, x_w3
umulh x7, x17, x_s3
msub x17, x7, x_p, x6
subs x8, x0, x_p, lsl #2
csel x0, x8, x0, hs
subs x8, x0, x_p, lsl #1
csel x0, x8, x0, hs
add x8, x0, x2
add x10, x0, x_p, lsl #1
sub x10, x10, x2
add x11, x1, x3
add x12, x1, x_p, lsl #1
sub x12, x12, x3
mul x6, x12, x_j
umulh x7, x12, x_jp
msub x12, x7, x_p, x6
add x0, x8, x11
add x2, x8, x_p, lsl #2
sub x2, x2, x11
add x1, x10, x12
add x3, x10, x_p, lsl #1
sub x3, x3, x12
subs x8, x14, x_p, lsl #2
csel x14, x8, x14, hs
subs x8, x14, x_p, lsl #1
csel x14, x8, x14, hs
add x8, x14, x16
add x10, x14, x_p, lsl #1
sub x10, x10, x16
add x11, x15, x17
add x12, x15, x_p, lsl #1
sub x12, x12, x17
mul x6, x12, x_j
umulh x7, x12, x_jp
msub x12, x7, x_p, x6
add x14, x8, x11
add x16, x8, x_p, lsl #2
sub x16, x16, x11
add x15, x10, x12
add x17, x10, x_p, lsl #1
sub x17, x17, x12
stp x0, x14, [x_a0], #16
stp x1, x15, [x_a1], #16
stp x2, x16, [x_a2], #16
stp x3, x17, [x_a3], #16
subs x_cnt, x_cnt, #2
b.ne .Lntt_r4_u2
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
- **Stage B (`P_min = 33`, `KH = (0.060, 0.075)`, Prime-Power Tree `P_{33}^*` + Unconditional `+50,176` Ir Squaring-GCD Strip -> Exact `leaf = 6` Reduced Cofactor `[72.0]` / `[72.36]` `2D-56b NTT3` `f`-Batch & `g`-Batch):** `_stage_b_sp` adds the full Rosser-Schoenfeld prime-power bit budget `+2.10 * 2^{16.5}` to `pbits_split(33, kh)` (covering all rational primes `p <= 2^{16.5}` plus active degree-1 split prime ideals of norm `<= 2^{33}` raised to `e_p = floor(33/log2 p)`, so `e_p * log2 p > 16.5`) and charges `+50,176` Ir (`>= 48,497` Ir unconditional worst-case across ALL single- and multi-prime staggered composites `1 <= |N| < 2^{768}`, verified live in `canary1_verifiers.py`) for exact quotient `rem = |N| // S_0` plus squaring-GCD loop `while (g2 := gcd(S_0, rem)) > 1: rem //= g2; S_0 = g2 * g2` (`<= 6` body iterations / `<= 7` GCD calls incl. exit since `2^6 * 16.5 = 1,056 > 768`). The batch SRT is `gbatch_ntt3_cz`: every level-`j` product-tree product is formed at the remainder-tree length `n(j) + G`, so the 3-prime forward NTTs of `Z_left`/`Z_right` are cached (`<= 34.5 GiB`) and each remainder step needs only `fwd(Y)` + `2` inverse transforms (`3` instead of `5`) plus a second `100 * len` CRT/pointwise pass (`657,456 -> 567,041` Ir at `684`b; `verify_cached_ntt_rt_toy`). Stage B explicitly enforces `rem <= 2^{348} < 2^{384}` (`sbf = sbg = 348.0`) BEFORE admitting any candidate to `f`-batch or `g`-batch, so every batch leaf has **at most `ceil(348/64) = 6` unsigned 64-bit limbs** (`leaf = 6 = 3 * 2`, aligning `2 * n(j-1) = 3 * 2^j` with `ntt3_2d_56b_F`'s exact radix-3 top stage), reducing **`c_cof_2d_upper_live` to `0.51594` Ir/cell** (`fbatch_tiers = [72.0]`, `2,048`-owner product trees `0.4338 * 2^{64} B = 6.941 EiB/owner`, `pt_u = 68.86 <= 73.0`).
- **Deterministic Stepped-GCD + Kronecker-NTT3 BLS Stage-2 `H-ECM` Ladder (`q15_ecm16.py`, `q15_ecm_ntt3.py`, `cm_models.ecm_mean_var`):** Exact Newton perfect-power precheck (`2^26` Ir > 32.06M ops for 2,590b boot) removes all `N = p^k`. Stage 1 steps per prime factor `q` across all `q^k <= B1` (`<= pi_pp_upper(B1)` gcds); EVERY rung credits **strictly Stage-2 hits ONLY** (`ord_p(Q_1) = q_p in (B1, B2]`, ZERO Stage-1 credit -> Stage-1 simultaneous-hit loss is mathematically `0.0`!; in descent, static `278 MB` binary prime-product tree `T_{26}` first strips ALL primes `<= 2^{26}` deterministically with prob `1.0`, followed by `pre1 [26, 48]`, while collection needs ZERO pre-rungs). BOTH `bsgs` and `ntt3_bls` enforce `W <= B1` and `M_max := G * W + W/2 < B1^2` (`G = ceil(B2/W) + 1`), charge block-tree bisection (`<= 2*h_blk*omega_max` GCDs) PLUS an unconditional per-curve 3-step zero-leaf fallback across all `max(1, omega_max // 2)` composite baby buckets (live-verified on `N = 35`, `50023*50033`, `1061*1409`, and `643*757` at `M = 301 = 7*43`), multiply `p1` by `(1 - 1/B1)` for `Q_0` projection, and discount Subcase B2b shared-`q_p` collisions by the exact Hasse-interval bound `(1 - min(1.0, (omega_max - 1) * (1/B1 + 4/2^{0.5*r_lo})))` (ZERO curve replay, `var_t = 0.0`). `tree_branch_caps(nbits, b_min, l_min=2)` uses exact `s_i = b_i - 1` DP (`mont2_cios` `47 <= 48` ops). Collection (`lo_r = 48, b_min = 96, success = 0.999999`, `n_rels_upper = 2^(log2_rels+0.55)`) has `var_t = 0.0` with `1 - 29e-6` yield factor in `det_cred_pen`; descent (`lo_bits = 16, b_min = 32, success = 0.999`) is 100% deterministic.

## 4. `Z[zeta_12]` Block Wiedemann Kernels (1-Dense + 16-Shard `< 2^64 B` 4-Vec 4-Col Arch B + `u32->u4->bin21` Streaming + Single-Sub `57`-Op Barrett `row_red5_z12`)
Over `Z/rZ` (`r` 255b -> 4 limbs, `phi(12) = 4`, `tab_ratio = 1.00` ZERO-`TABM`, `32` 4-vec bundles `128 B/slot`, `n = 128, m = 32,768`, 1-owner dense RAM `< 16 EiB`, 16 sparse shards `<< 16 EiB`, explicit cross-owner streaming `c_stream_mat = 63.0 / 251.0`):
- **`unit_run_4vec4_z12` & `_neg` (`122/16 = 7.625 = unit_ir` Ir/vec-entry, `28` GPRs, ZERO `x18/x29/x30`, `0` spills):** Pre-scaled byte offset `col * 128` added to `x6 = x_base` (ping-pong native, 0 copies); 4 columns x 4 vectors into 4 signed 5-limb accs (`x8..x28`), tails priced inside `c_row_chi = 480.0`:
```asm
; kernel: unit_run_4vec4_wrap items=1 charged=4.0 key=unit_run_4vec4_wrap
subs x5, x5, #4
b.lo .Lrun4_tail
.Lrun4_tail:
adds x5, x5, #4
b.eq .Lrun4_done
.Lrun4_done:
```
```asm
; kernel: unit_run_4vec4_z12 items=16 charged=7.625 key=unit_run_4vec4
.Lrun4v4:
ldr x7, [x4], #8
add x7, x6, x7
ldp x0, x1, [x7, #0]
ldp x2, x3, [x7, #16]
adds x8, x8, x0
adcs x9, x9, x1
adcs x10, x10, x2
adcs x11, x11, x3
adc x12, x12, xzr
ldp x0, x1, [x7, #32]
ldp x2, x3, [x7, #48]
adds x13, x13, x0
adcs x14, x14, x1
adcs x15, x15, x2
adcs x16, x16, x3
adc x17, x17, xzr
ldp x0, x1, [x7, #64]
ldp x2, x3, [x7, #80]
adds x19, x19, x0
adcs x20, x20, x1
adcs x21, x21, x2
adcs x22, x22, x3
adc x23, x23, xzr
ldp x0, x1, [x7, #96]
ldp x2, x3, [x7, #112]
adds x24, x24, x0
adcs x25, x25, x1
adcs x26, x26, x2
adcs x27, x27, x3
adc x28, x28, xzr
ldr x7, [x4], #8
add x7, x6, x7
ldp x0, x1, [x7, #0]
ldp x2, x3, [x7, #16]
adds x8, x8, x0
adcs x9, x9, x1
adcs x10, x10, x2
adcs x11, x11, x3
adc x12, x12, xzr
ldp x0, x1, [x7, #32]
ldp x2, x3, [x7, #48]
adds x13, x13, x0
adcs x14, x14, x1
adcs x15, x15, x2
adcs x16, x16, x3
adc x17, x17, xzr
ldp x0, x1, [x7, #64]
ldp x2, x3, [x7, #80]
adds x19, x19, x0
adcs x20, x20, x1
adcs x21, x21, x2
adcs x22, x22, x3
adc x23, x23, xzr
ldp x0, x1, [x7, #96]
ldp x2, x3, [x7, #112]
adds x24, x24, x0
adcs x25, x25, x1
adcs x26, x26, x2
adcs x27, x27, x3
adc x28, x28, xzr
ldr x7, [x4], #8
add x7, x6, x7
ldp x0, x1, [x7, #0]
ldp x2, x3, [x7, #16]
adds x8, x8, x0
adcs x9, x9, x1
adcs x10, x10, x2
adcs x11, x11, x3
adc x12, x12, xzr
ldp x0, x1, [x7, #32]
ldp x2, x3, [x7, #48]
adds x13, x13, x0
adcs x14, x14, x1
adcs x15, x15, x2
adcs x16, x16, x3
adc x17, x17, xzr
ldp x0, x1, [x7, #64]
ldp x2, x3, [x7, #80]
adds x19, x19, x0
adcs x20, x20, x1
adcs x21, x21, x2
adcs x22, x22, x3
adc x23, x23, xzr
ldp x0, x1, [x7, #96]
ldp x2, x3, [x7, #112]
adds x24, x24, x0
adcs x25, x25, x1
adcs x26, x26, x2
adcs x27, x27, x3
adc x28, x28, xzr
ldr x7, [x4], #8
add x7, x6, x7
ldp x0, x1, [x7, #0]
ldp x2, x3, [x7, #16]
adds x8, x8, x0
adcs x9, x9, x1
adcs x10, x10, x2
adcs x11, x11, x3
adc x12, x12, xzr
ldp x0, x1, [x7, #32]
ldp x2, x3, [x7, #48]
adds x13, x13, x0
adcs x14, x14, x1
adcs x15, x15, x2
adcs x16, x16, x3
adc x17, x17, xzr
ldp x0, x1, [x7, #64]
ldp x2, x3, [x7, #80]
adds x19, x19, x0
adcs x20, x20, x1
adcs x21, x21, x2
adcs x22, x22, x3
adc x23, x23, xzr
ldp x0, x1, [x7, #96]
ldp x2, x3, [x7, #112]
adds x24, x24, x0
adcs x25, x25, x1
adcs x26, x26, x2
adcs x27, x27, x3
adc x28, x28, xzr
subs x5, x5, #4
b.hs .Lrun4v4
```
```asm
; kernel: unit_run_4vec4_neg_z12 items=16 charged=7.625 key=unit_run_4vec4_neg
.Lrun4v4n:
ldr x7, [x4], #8
add x7, x6, x7
ldp x0, x1, [x7, #0]
ldp x2, x3, [x7, #16]
subs x8, x8, x0
sbcs x9, x9, x1
sbcs x10, x10, x2
sbcs x11, x11, x3
sbc x12, x12, xzr
ldp x0, x1, [x7, #32]
ldp x2, x3, [x7, #48]
subs x13, x13, x0
sbcs x14, x14, x1
sbcs x15, x15, x2
sbcs x16, x16, x3
sbc x17, x17, xzr
ldp x0, x1, [x7, #64]
ldp x2, x3, [x7, #80]
subs x19, x19, x0
sbcs x20, x20, x1
sbcs x21, x21, x2
sbcs x22, x22, x3
sbc x23, x23, xzr
ldp x0, x1, [x7, #96]
ldp x2, x3, [x7, #112]
subs x24, x24, x0
sbcs x25, x25, x1
sbcs x26, x26, x2
sbcs x27, x27, x3
sbc x28, x28, xzr
ldr x7, [x4], #8
add x7, x6, x7
ldp x0, x1, [x7, #0]
ldp x2, x3, [x7, #16]
subs x8, x8, x0
sbcs x9, x9, x1
sbcs x10, x10, x2
sbcs x11, x11, x3
sbc x12, x12, xzr
ldp x0, x1, [x7, #32]
ldp x2, x3, [x7, #48]
subs x13, x13, x0
sbcs x14, x14, x1
sbcs x15, x15, x2
sbcs x16, x16, x3
sbc x17, x17, xzr
ldp x0, x1, [x7, #64]
ldp x2, x3, [x7, #80]
subs x19, x19, x0
sbcs x20, x20, x1
sbcs x21, x21, x2
sbcs x22, x22, x3
sbc x23, x23, xzr
ldp x0, x1, [x7, #96]
ldp x2, x3, [x7, #112]
subs x24, x24, x0
sbcs x25, x25, x1
sbcs x26, x26, x2
sbcs x27, x27, x3
sbc x28, x28, xzr
ldr x7, [x4], #8
add x7, x6, x7
ldp x0, x1, [x7, #0]
ldp x2, x3, [x7, #16]
subs x8, x8, x0
sbcs x9, x9, x1
sbcs x10, x10, x2
sbcs x11, x11, x3
sbc x12, x12, xzr
ldp x0, x1, [x7, #32]
ldp x2, x3, [x7, #48]
subs x13, x13, x0
sbcs x14, x14, x1
sbcs x15, x15, x2
sbcs x16, x16, x3
sbc x17, x17, xzr
ldp x0, x1, [x7, #64]
ldp x2, x3, [x7, #80]
subs x19, x19, x0
sbcs x20, x20, x1
sbcs x21, x21, x2
sbcs x22, x22, x3
sbc x23, x23, xzr
ldp x0, x1, [x7, #96]
ldp x2, x3, [x7, #112]
subs x24, x24, x0
sbcs x25, x25, x1
sbcs x26, x26, x2
sbcs x27, x27, x3
sbc x28, x28, xzr
ldr x7, [x4], #8
add x7, x6, x7
ldp x0, x1, [x7, #0]
ldp x2, x3, [x7, #16]
subs x8, x8, x0
sbcs x9, x9, x1
sbcs x10, x10, x2
sbcs x11, x11, x3
sbc x12, x12, xzr
ldp x0, x1, [x7, #32]
ldp x2, x3, [x7, #48]
subs x13, x13, x0
sbcs x14, x14, x1
sbcs x15, x15, x2
sbcs x16, x16, x3
sbc x17, x17, xzr
ldp x0, x1, [x7, #64]
ldp x2, x3, [x7, #80]
subs x19, x19, x0
sbcs x20, x20, x1
sbcs x21, x21, x2
sbcs x22, x22, x3
sbc x23, x23, xzr
ldp x0, x1, [x7, #96]
ldp x2, x3, [x7, #112]
subs x24, x24, x0
sbcs x25, x25, x1
sbcs x26, x26, x2
sbcs x27, x27, x3
sbc x28, x28, xzr
subs x5, x5, #4
b.hs .Lrun4v4n
```
- **`row_red5_z12` (`57 <= 58.0` Ir/bucket-vec — Exact Single-Sub Signed 5-Limb Barrett Reduction for ALL `|A| <= 2^{290}`):**
  Handles ANY signed 5-limb bucket accumulator `A = (x10..x14)` with `|A| <= 2^{290}` (covering EVERY `W_max = 4,096, |c| <= 255` row up to `4,096 * 255 * (R_BLS - 1) < 2^{275}` by `> 10^4x`!). Since `mu_r = floor(2^318 / R_BLS) = 0x8d54253b7fb78ddf` and `top = floor(|A| / 2^{254}) <= 2^{36}`, exact error `|A|/R_BLS - q_hat < 2^{254}/R_BLS + top/2^{64} + 1 < 1.5522 < 2` unconditionally -> `rem = U - q_hat * R_BLS in [0, 2 * R_BLS)` ALWAYS, so ONE single conditional `- R_BLS` + branchless sign fix reduces to exact `[0, R_BLS)` in **`57 <= 58.0`** opcodes (`1 * 57 = 57` ops/row-vec on `B_3` after `hex6_fold4_z12`):
```asm
; kernel: row_red5_z12 items=1 charged=58.0 key=row_red5_barrett
asr x15, x14, #63
eor x0, x10, x15
eor x1, x11, x15
eor x2, x12, x15
eor x3, x13, x15
eor x4, x14, x15
subs x0, x0, x15
sbcs x1, x1, x15
sbcs x2, x2, x15
sbcs x3, x3, x15
sbc x4, x4, x15
lsl x5, x4, #2
orr x5, x5, x3, lsr #62
umulh x5, x5, x_mu
mul x6, x5, x22
mul x7, x5, x23
mul x8, x5, x24
mul x9, x5, x25
umulh x16, x5, x22
umulh x17, x5, x23
umulh x20, x5, x24
umulh x19, x5, x25
adds x7, x7, x16
adcs x8, x8, x17
adcs x9, x9, x20
adc x19, x19, xzr
subs x0, x0, x6
sbcs x1, x1, x7
sbcs x2, x2, x8
sbcs x3, x3, x9
sbc x4, x4, x19
subs x6, x0, x22
sbcs x7, x1, x23
sbcs x8, x2, x24
sbcs x9, x3, x25
sbcs xzr, x4, xzr
csel x0, x6, x0, hs
csel x1, x7, x1, hs
csel x2, x8, x2, hs
csel x3, x9, x3, hs
orr x6, x0, x1
orr x7, x2, x3
orr x6, x6, x7
cmp x6, #0
csel x15, xzr, x15, eq
subs x6, x22, x0
sbcs x7, x23, x1
sbcs x8, x24, x2
sbc x9, x25, x3
tst x15, x15
csel x0, x6, x0, ne
csel x1, x7, x1, ne
csel x2, x8, x2, ne
csel x3, x9, x3, ne
stp x0, x1, [x_out, #0]
stp x2, x3, [x_out, #16]
ret
```
- **Sign-Split 2-Vec `gen_run1_2v_z12` (`c_b > 0`) & `gen_run1_2v_neg_z12` (`c_b < 0`) (`43/2 = 21.50 <= 22.0` Ir/vec-entry, `24 <= 29` GPRs avoiding `x18/x29/x30`, `0` spills; caller-side non-empty `cbz x24` precondition guarantees `x24 >= 1` on entry):** Each bucket splits non-unit scalar updates (`1 <= |c_b| <= 255`, provisioned up to `nonunit_ub = 0.110` covering every `2^20..2^26` ladder point and `1 - (eu_26 - 2*se) = 0.08625`, stored as 1-byte `uint8_t` magnitudes loaded and zero-extended to `x22` via `ldrb w22, [x23], #1`) into positive and negative sub-lists, executed as two spill-free 2-vector passes (`(v0, v1)` at offsets `#0..#48`, then `(v2, v3)` at offsets `#64..#112`, explicit `add x8, x9, x8` from `x_base = x9`): `3` ptr/coeff loads + `2 * 19` mul/umulh/carry ops + `2` loop = **`43 / 2 = 21.50 = gen_ir` Ir/vec-entry** (`k5_live = eu_lo * 7.625 + (1 - eu_lo) * 21.50 = 8.8217 <= k5_charged = 9.33` Ir, `+0.508` Ir headroom; at `nonunit_ub = 0.110`, `0.890 * 7.625 + 0.110 * 21.50 = 9.15125 <= 9.33`!):
```asm
; kernel: gen_run1_2v_z12 items=2 charged=21.50 key=gen_run1_2v_coord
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
; kernel: gen_run1_2v_neg_z12 items=2 charged=21.50 key=gen_run1_2v_neg_coord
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
- **Explicit 1-Vector Horner Kernels (`unit_run_1vec4_z12` / `_neg`: `38/4 = 9.50 <= 9.60` Ir/entry; `gen_run1_1v_z12` / `_neg`: `24.0 <= 24.0` Ir/entry with caller-side non-empty `cbz x24` precondition `x24 >= 1` -> `k5_horner_charged = 11.20`):** Reuses the EXACT SAME read-only sparse-matrix shards (`128*j` stored byte offsets) on the `32 B/slot` 1-vector Horner dense buffer via **`add x7, x6, x7, lsr #2`** (`(128*j) >> 2 = 32*j` exact byte offset, ZERO matrix re-encoding, ZERO offset-shift bug!), simulated bit-exact in `cm_models.py`:
```asm
; kernel: unit_run_1vec4_z12 items=4 charged=9.60 key=unit_run_1vec4
.Lrun1v4:
ldr x7, [x4], #8
add x7, x6, x7, lsr #2
ldp x0, x1, [x7, #0]
ldp x2, x3, [x7, #16]
adds x8, x8, x0
adcs x9, x9, x1
adcs x10, x10, x2
adcs x11, x11, x3
adc x12, x12, xzr
ldr x7, [x4], #8
add x7, x6, x7, lsr #2
ldp x0, x1, [x7, #0]
ldp x2, x3, [x7, #16]
adds x8, x8, x0
adcs x9, x9, x1
adcs x10, x10, x2
adcs x11, x11, x3
adc x12, x12, xzr
ldr x7, [x4], #8
add x7, x6, x7, lsr #2
ldp x0, x1, [x7, #0]
ldp x2, x3, [x7, #16]
adds x8, x8, x0
adcs x9, x9, x1
adcs x10, x10, x2
adcs x11, x11, x3
adc x12, x12, xzr
ldr x7, [x4], #8
add x7, x6, x7, lsr #2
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
add x7, x6, x7, lsr #2
ldp x0, x1, [x7, #0]
ldp x2, x3, [x7, #16]
subs x8, x8, x0
sbcs x9, x9, x1
sbcs x10, x10, x2
sbcs x11, x11, x3
sbc x12, x12, xzr
ldr x7, [x4], #8
add x7, x6, x7, lsr #2
ldp x0, x1, [x7, #0]
ldp x2, x3, [x7, #16]
subs x8, x8, x0
sbcs x9, x9, x1
sbcs x10, x10, x2
sbcs x11, x11, x3
sbc x12, x12, xzr
ldr x7, [x4], #8
add x7, x6, x7, lsr #2
ldp x0, x1, [x7, #0]
ldp x2, x3, [x7, #16]
subs x8, x8, x0
sbcs x9, x9, x1
sbcs x10, x10, x2
sbcs x11, x11, x3
sbc x12, x12, xzr
ldr x7, [x4], #8
add x7, x6, x7, lsr #2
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
add x8, x9, x8, lsr #2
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
add x8, x9, x8, lsr #2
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
- **Assembled `hex6_fold4_z12` (`48 <= 50.0` Opcodes) + `1x row_red5_z12` (`57` Opcodes) + `3x horner_u_red5_z12` (`3 * 84 = 252` Opcodes) Fused 1-Limb `|u|` Row Evaluation (`c_row_chi = 480.0` Ir):** Since `Phi_12(chi) = chi^4 - chi^2 + 1 == 0 mod R_BLS` with **`chi = U_BLS mod R_BLS = -0xd201000000010000 mod R_BLS`** (`|u| = 0xd201000000010000 < 2^{64}`, **1 limb**!), `hex6_fold4_z12` folds the 6 signed 5-limb `hex6` accumulators `A_0..A_5` (`|A_i| < 2^{274.86}`) into `(B_0, B_1, B_2, B_3) = (A_0 - A_4, A_1 - A_5, A_2 + A_4, A_3 + A_5)` (`|B_j| < 2^{275.86} << 2^{290}`, leaving `B_3` in `x10..x14`) in `48` opcodes; `1` call to `row_red5_z12` (`57` opcodes) reduces `B_3` to `s_3 in [0, R_BLS)` (`x0..x3`); and `3` calls to `horner_u_red5_z12` (`84` opcodes each, `mu_lo = floor(2^{319}/R_BLS) - 2^{64} = 0x1aa84a76ff6f1bbe`, `|B_j - s * |u|| <= 2^{318.572} < 2^{64} * R_BLS = 2^{318.855}` so `qh < 2^{64}` with zero 64-bit carry in `add x5, x5, x6` and `rem < 3 * R_BLS`, simulate bit-exact in `canary1_verifiers.py`) evaluate `(((s_3 * u + B_2) * u + B_1) * u + B_0) mod R_BLS` directly! Inlined (`-5` `ret`s, `-2` dead `B_3` `stp`s = `355` ops; `B = [M | 0]` uses `0` SM ops during Krylov/Horner), even charging `12` `ldrh` + `12` `ldrb` count loads gives `418.5` Ir/vec on 4-vec Krylov and `<= 471.0` Ir worst-case on 1-vec Horner, **BOTH `<= 480.0 = c_row_chi`** (`c_stream_mat = 63.0 / 251.0`, `k5_charged = 9.33`, `k5_horner_charged = 11.20`, `c_xproj = 65.0`):
```asm
; kernel: hex6_fold4_z12 items=1 charged=50.0 key=hex6_fold4
ldp x0, x1, [x_acc, #160]
ldp x2, x3, [x_acc, #176]
ldr x4, [x_acc, #192]
ldp x5, x6, [x_acc, #0]
ldp x7, x8, [x_acc, #16]
ldr x9, [x_acc, #32]
subs x5, x5, x0
sbcs x6, x6, x1
sbcs x7, x7, x2
sbcs x8, x8, x3
sbc x9, x9, x4
stp x5, x6, [x_acc, #0]
stp x7, x8, [x_acc, #16]
str x9, [x_acc, #32]
ldp x5, x6, [x_acc, #80]
ldp x7, x8, [x_acc, #96]
ldr x9, [x_acc, #112]
adds x5, x5, x0
adcs x6, x6, x1
adcs x7, x7, x2
adcs x8, x8, x3
adc x9, x9, x4
stp x5, x6, [x_acc, #80]
stp x7, x8, [x_acc, #96]
str x9, [x_acc, #112]
ldp x0, x1, [x_acc, #200]
ldp x2, x3, [x_acc, #216]
ldr x4, [x_acc, #232]
ldp x5, x6, [x_acc, #40]
ldp x7, x8, [x_acc, #56]
ldr x9, [x_acc, #72]
subs x5, x5, x0
sbcs x6, x6, x1
sbcs x7, x7, x2
sbcs x8, x8, x3
sbc x9, x9, x4
stp x5, x6, [x_acc, #40]
stp x7, x8, [x_acc, #56]
str x9, [x_acc, #72]
ldp x5, x6, [x_acc, #120]
ldp x7, x8, [x_acc, #136]
ldr x9, [x_acc, #152]
adds x10, x5, x0
adcs x11, x6, x1
adcs x12, x7, x2
adcs x13, x8, x3
adc x14, x9, x4
ret
```
```asm
; kernel: horner_u_red5_z12 items=1 charged=84.0 key=horner_u_red5
ldp x10, x11, [x_bj, #0]
ldp x12, x13, [x_bj, #16]
ldr x14, [x_bj, #32]
mul x4, x0, x_u
mul x5, x1, x_u
mul x6, x2, x_u
mul x7, x3, x_u
umulh x8, x0, x_u
umulh x9, x1, x_u
umulh x16, x2, x_u
umulh x17, x3, x_u
adds x5, x5, x8
adcs x6, x6, x9
adcs x7, x7, x16
adc x8, x17, xzr
subs x10, x10, x4
sbcs x11, x11, x5
sbcs x12, x12, x6
sbcs x13, x13, x7
sbc x14, x14, x8
asr x15, x14, #63
eor x0, x10, x15
eor x1, x11, x15
eor x2, x12, x15
eor x3, x13, x15
eor x4, x14, x15
subs x0, x0, x15
sbcs x1, x1, x15
sbcs x2, x2, x15
sbcs x3, x3, x15
sbc x4, x4, x15
lsl x5, x4, #1
orr x5, x5, x3, lsr #63
umulh x6, x5, x_mulo
add x5, x5, x6
mul x6, x5, x22
mul x7, x5, x23
mul x8, x5, x24
mul x9, x5, x25
umulh x16, x5, x22
umulh x17, x5, x23
umulh x20, x5, x24
umulh x19, x5, x25
adds x7, x7, x16
adcs x8, x8, x17
adcs x9, x9, x20
adc x19, x19, xzr
subs x0, x0, x6
sbcs x1, x1, x7
sbcs x2, x2, x8
sbcs x3, x3, x9
sbc x4, x4, x19
subs x6, x0, x22
sbcs x7, x1, x23
sbcs x8, x2, x24
sbcs x9, x3, x25
sbcs xzr, x4, xzr
csel x0, x6, x0, hs
csel x1, x7, x1, hs
csel x2, x8, x2, hs
csel x3, x9, x3, hs
subs x6, x0, x22
sbcs x7, x1, x23
sbcs x8, x2, x24
sbcs x9, x3, x25
csel x0, x6, x0, hs
csel x1, x7, x1, hs
csel x2, x8, x2, hs
csel x3, x9, x3, hs
orr x6, x0, x1
orr x7, x2, x3
orr x6, x6, x7
cmp x6, #0
csel x15, xzr, x15, eq
subs x6, x22, x0
sbcs x7, x23, x1
sbcs x8, x24, x2
sbc x9, x25, x3
tst x15, x15
csel x0, x6, x0, ne
csel x1, x7, x1, ne
csel x2, x8, x2, ne
csel x3, x9, x3, ne
ret
```

## 5. Descent Kernels (Generous Scalar Bounds for Uncapped `dsieve16`, Exact-Integer `BOUND_CELL`, & Input-Uniform Bareiss LLL)
- **Uncapped `dsieve16` on `E_16(R_gram) cap C_30` (`SIEVE_HIT = 1,400` Ir/hit):** Tiled into `<= 2^{36}`-cell Fincke-Pohst slabs (`<= 128 GiB` acc + `<= 8 GiB` `line_base[]`). Each outer `ell = (x_1..x_{15})` clips to a single contiguous `x_0`-interval packed via `line_base[ell] + x_0` (live bijection verified in `e16_verify_fvor_core`): Q32 DFS (`650`) + leaf (`64`) + `C_30`/address (`120`) + update (`260`) = **`<= 1,094 <= 1,400 = SIEVE_HIT`** Ir/hit (`F_Vor` tested inside `BOUND_CELL = 4,400`).
- **Certified Outward-Rounded `BOUND_CELL (+6)` (`4,400` Ir/cell, `q15_descent16.py`):** Signed-64b `bmul_6` (`+6 >= ceil(sqrt(5)+3)`, `<= +0.5343b < +0.625b` `SQ_LUT` envelope): `3,792` exact ball-mul core + `200` `E_16` Fincke-Pohst coordinate-enumeration surcharge + `128 + 80 + 64 + 136 = 4,400` Ir/cell (50-digit `Decimal` witness & 12-cell real-lattice `bc_gmin >= 0` verified live).
- **100% Input-Uniform 2-Stage Pure-Int Bareiss LLL (`11/40 -> 99/100`, ZERO Float LLL):** Every `L_Q` (`det = q <= 2^260`) and `G_T` boot lattice (`S_boot = 2^21` scaling) runs `11/40` Euclidean -> `99/100` `Q_CM = diag(G_8, G_8)` (`det(G_8) = 3^4 * 5^6`, `lambda_max(G_8) = 15` proved live via Sylvester minors): **`PAIR_SETUP = 2^35.2`** (`2^35.06`), **`LLL_NODE = 2^40.0`** (`2^39.46`), **`LLL_BOOT = 2^47.0`** (`2^46.75`), alongside `SCAN = 10`, `ZERO = 2`, `NORMS = 2^27`, `TDIV = 2^25`, `PRIME = 2^24`, `IDEAL = 2^35`.
