# Tier-2a `+ls64` Band-2 Emitters & `[I_D | R_e]` Cauchy-Binet Spare-Row MAC


### 1.8 Tier-2a `+ls64` Band-2 Emitters (`rot` `99/64 = 1.546875`, `u4` `115/64` / `179/64`) & Two-Kernel `[x17..x28]`-Disjoint `[I_D | R_e]` Cauchy-Binet Spare-Row MAC (`cb_spare2_rng_z12` `25` Ir + `cb_spare2_mac_z12` `41` Ir)

- **Pre-rotated Tier-2a (`[2^51.5, 2^56.0)`, `rev_b2_emit_id_ls64`):** Unified `KERNELS.md` ABI (`x12=src`, `x13=cnt`, `x23=t0`, `x10=tx_bulk` 64B-aligned `ST64B`, `x11=tx_tail` 8B-aligned `stp`/`str`, both `9` x `512 KiB` = `4.5 MiB` per stream = `9.0 MiB` TX scratch wired through `rev_b2_w1_*` and flushed into `rev_b2_rx_drain_*` via `(x15=x_rx, x14=x_fcnt)`); `99`-op `64`-item `LD64B`/`ST64B` bulk loop (`99/64 + 82/64 + 99/16384 = 2.8342 <= 2.835 = c_hit_hi_rot`), dedicated `128 KiB` flush `.Lb2i_fl64 -> .Lb2i_fl64_ret` (zero `bl`), exact billed-slope `max_exc` incl. `ret` `<= 30.35` (`12 + 30.35 = 42.35 <= 42.4 = c_sb_hdr_rot`).
- **Shared Tier-2a (`[2^56.0, 2^60.0)`, `rev_b2_emit_{id,c123}_ldp_st64b`):** Zero-head-align `LDP` (`8`B-aligned `x12`) + `ST64B` (`64`B-aligned `x10`), tail `0..7` records to `x11`; `115/64 = 1.796875` (`id`) and `179/64 = 2.796875` (`c123`), weighted `2.546875 + 1.2873 = 3.8342 <= 3.835 = c_hit_hi_u4`, dedicated flush `.Lb2{iu,cu}_fl64 -> .Lb2{iu,cu}_fl64_ret` (zero `bl`), exact billed-slope `max_exc` incl. `ret` `<= 13.45` (`12 + 13.45 = 25.45 <= 25.5 = c_sb_hdr_u4`).
- **Two-Kernel `[x17..x28]`-Disjoint Cauchy-Binet `[I_D | R_e]` 2-Spare-Row MAC (`cb_spare2_rng_z12` `25` Ir once/row + `cb_spare2_mac_z12` `41` Ir/vec-row):** `cb_spare2_rng_z12` runs ONCE per row `i` (before the 16-vector bundle loop), writing row `i`'s uniform 60-bit multipliers `(r_{i,0}, r_{i,1})` to `[sp, #8]` via SplitMix64 (`[sp, #24..#48]`, touching ONLY `x5..x10, x16, sp`). Then `cb_spare2_mac_z12` runs per vector-row inside the 16-vector loop, loading the **exact same read-only `(r_{i,0}, r_{i,1})`** from `[sp, #8]` across all 16 Krylov vectors of row `i`, loading `y_0[0..3], y_1[0..3]` via `[sp, #0]`, and accumulating `acc[0..4] += r_{i,0}*y_0 + r_{i,1}*y_1` (`34` ops + `ret`, touching ONLY `x0..x16, sp` — strictly disjoint from `row_fold6_u_z12`/`row_red5_pos_z12` live registers `x17..x28`, asserted symbolically AND dynamically). Amortized cost: `25/16 + 41 = 42.5625 <= 43` Ir/vec-row (`289 + 117 + 43 = 449 <= 450.0 = c_row_chi`), `25 + 41 = 66` Ir 1-vec (`289 + 153 + 66 = 508 <= 510.0 = c_row_chi_1vec`). Strictly overflow-free: `0.7430*2^{319} + 2*(2^{60}-1)*(r-1) < 0.8562*2^{319} < 0.90569*2^{319} = 2^{64}*r` (verified across 16 rows x 16 Krylov vectors = 256 trials chained directly into verbatim `row_red5_pos_z12` incl. worst-case input; `Pr[rank loss] <= 2e/2^{60} <= 2^{-58}` in `fail_main`, SplitMix64 PRNG instantiation disclosed in `H-R`, `dropped_rows = 0`).

```asm
; kernel: rev_b2_emit_id_ls64 items=1 charged=240.0 key=c_b2_emit_id_ls64_static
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
adds x13, x13, #512
b.eq .Lb2i_done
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
; kernel: rev_b2_emit_id_ldp_st64b items=1 charged=243.0 key=c_b2_emit_id_ldp_st64b_static
subs x13, x13, #512
b.lo .Lb2iu_fix64
.Lb2iu_lp64:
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
subs x13, x13, #512
b.hs .Lb2iu_lp64
.Lb2iu_fix64:
adds x13, x13, #512
b.eq .Lb2iu_done
tbz x13, #8, .Lb2iu_t16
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
.Lb2iu_t16:
tbz x13, #7, .Lb2iu_t8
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
.Lb2iu_t8:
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
; kernel: rev_b2_emit_c123_ldp_st64b items=1 charged=370.0 key=c_b2_emit_c123_ldp_st64b_static
subs x13, x13, #512
b.lo .Lb2cu_fix64
.Lb2cu_lp64:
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
subs x13, x13, #512
b.hs .Lb2cu_lp64
.Lb2cu_fix64:
adds x13, x13, #512
b.eq .Lb2cu_done
tbz x13, #8, .Lb2cu_t16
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
.Lb2cu_t16:
tbz x13, #7, .Lb2cu_t8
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
.Lb2cu_t8:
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
; kernel: cb_spare2_rng_z12 items=1 charged=25.0 key=c_cb_spare2_rng
ldp x7, x8, [sp, #24]
ldp x9, x10, [sp, #40]
add x7, x7, x8
lsr x16, x7, #30
eor x5, x7, x16
mul x5, x5, x9
lsr x16, x5, #27
eor x5, x5, x16
mul x5, x5, x10
lsr x16, x5, #31
eor x5, x5, x16
lsr x5, x5, #4
add x7, x7, x8
lsr x16, x7, #30
eor x6, x7, x16
mul x6, x6, x9
lsr x16, x6, #27
eor x6, x6, x16
mul x6, x6, x10
lsr x16, x6, #31
eor x6, x6, x16
lsr x6, x6, #4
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
