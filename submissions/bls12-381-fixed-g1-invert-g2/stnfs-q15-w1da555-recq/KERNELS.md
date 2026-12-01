# Kernels (Raw-Opcode-Verified Scalar ARMv8.7-A `+ls64` with Disclosed `FEAT_LSE STADDB`/`STADD` & `FEAT_LS64 LD64B`/`ST64B`: `Arch4-K2-Lq075-ColdNP2D-NoDir1-HybridDA555-UnifiedStot-2D56bNTT3-M15-W1W8-Bit58-LS64-Shoup61-Hex6`)

All hot-loop kernels use pure-scalar general-purpose-register ARMv8.7-A `+ls64` integer instructions (`-march=armv8.7-a+ls64 -mgeneral-regs-only`, `simd=0`, zero NEON/SVE, zero `DC ZVA`, zero `fp64`, zero `x18`, zero `x29`, zero `bl`/`blr` — all kernels are inline macros or leaf routines returning via `ret`), plus **four disclosed scalar atomic integer instructions** (`FEAT_LSE` `STADDB`/`STADD` and strictly 64B-aligned `FEAT_LS64` `LD64B`/`ST64B`), each priced at `1` scalar instruction = `1 / 20,000` units under `COST_MODEL.md` (explicit exploratory-v1 ISA-extension modelling assumption; Phase 1c `[2^{55.5}, 2^{61.3})` Band-2 TX/RX streaming and drain remain 100% unchanged pure ARMv8.1-A):
- **`STADDB Ws, [Xn]`** (32-bit byte alias of `LDADDB Ws, WZR, [Xn]`; scalar registers; base-register `[Xn]` addressing only), used for `uint8_t` score updates on unified `S_tot[0..31]` (`8.000 EiB` physical per slab owner across `M = 15` collision-free chord slab owners) with zero wraparound (deterministically proved `<= 248 <= 255` on `g` at `4.00`b `round` with per-column odd-norm `B_{g,odd,max}(b, c)`-adaptive `T_g_lo(b, c) in [30, 115]` — realized `<= 245` at `sl_g_tgt = 428.0` — and `<= 190 <= 240 <= 255` on `f` at `4.00`b `round` from the Vandermonde limb ceiling `log2 |N_f| <= 720`, verified live in `audit_cm.py`).
- **`STADD Xs, [Xn]`** (64-bit alias of `LDADD Xs, XZR, [Xn]`; `[Xn]` addressing only), used exclusively for in-place `uint64_t pos[1..B]` byte-count accumulation during dense table build across ALL active primes `2^{33} <= p < 2^{61.3}` (`8 * N_{a,k} < 2^{61} << 2^{64}` -> overflow mathematically impossible!). All other `FEAT_LSE` opcodes (`LDADD*`, `STADDH`, `SWP*`, `CAS*`) remain forbidden.
- **`LD64B Xt, [Xn]`** & **`ST64B Xt, [Xn]`** (ARMv8.7-A DDI 0487 `FEAT_LS64` single-copy 64-byte scalar GPR load/store of 8 consecutive GPRs `Xt..Xt+7`, even `0 <= t <= 22`, `Xn` not in `{Xt..Xt+7}`, strictly 64-byte-aligned `Xn % 64 == 0`; `ST64BV`/`ST64BV0` remain forbidden). Used inside each slab owner's strictly disjoint `< 16.000 EiB` virtual address space for (a) read-only 64B-aligned outer table shard loads in Phase 1a (`rev_b1c_apply_u128`/`bin8` over `L_1a[q]`) and Phase 1b (`rev_b2_rot_apply_da_u64`/`tail` over `L_b2[q]`), and (b) local `64`B-aligned Stage-1 unified `S_tot` initialization/scan/clear loops (`rev_init_bias_u8_1024`, `rev_scan_g_u8_tot_256`, `rev_scan_f_u8_tot_512`). Phase 1c `[2^{55.5}, 2^{61.3})` TX/RX streaming and drain use zero `LD64B`/`ST64B`.
- **Architectural & memory-system scope (`FEAT_LS64`):** Unified score slices `S_tot[0..31]` and read-only outer table shards `L_1a[q]`, `L_b2[q]` mapped into disjoint `< 16.000 EiB` virtual windows reside in an ARMv8.7-A `LS64`-capable coherent / Normal Non-Cacheable memory region supporting both `FEAT_LS64` (`LD64B`/`ST64B`, ARMv8.7-A DDI 0487) and `FEAT_LSE` (`STADDB`/`STADD`). Because `FEAT_LS64` is an optional ARMv8.7-A extension not present in baseline ARMv8.1-A / Valgrind 3.24.0 targets, pricing `LD64B`/`ST64B` at `1` architectural `Ir` per 64-byte scalar 8-GPR transfer on that region is an explicit exploratory-v1 ISA-extension modelling assumption.

## 1. Collection Kernels (`K = 2` Equal-`V_a` Radial Shells `bp = [1, 1]` + Complex-Place `L_{3/4}(b)` Ball + `M = 15` Full-Chord Slab Owners `480` Cols + Hybrid Disjoint-VA Outer-Shard Direct-Apply `[2^33, 2^55.5)` + Unchanged TX/RX `[2^55.5, 2^61.3)` + Zero-Coupled Unified `S_tot` Scan)

Each shell `k in {0, 1}` owns `V_a,k = 0.7151 * 2^56 < 0.95 * 2^56` (`N_a,k = 4 * V_a,k = 2^57.516`, `stride = 56`, `bp = 1`). Under `K_{3/4}(R_{q,k})` (`R_{q,0} = 977.83`, `L_max = 388.05`, `|g_j| < 2^92.92`, `|f_j| < 2^89.10`), `M = 15` slab owners (`32` cols each, `480 >= 390 + 7`) hold an entire chord with zero cross-column collisions using ONE unified `S_tot[0..31]` (`8.000 EiB` = `128` contiguous `2^{56}`-B physical bank slices) + `M_g[0..31]` (`1.000 EiB`) = **`9.000 EiB` main arrays** + `<= 0.0360 EiB` model max-bin `G_val` `<= 9.036 EiB` (or `<= 13.001 EiB < 16.000 EiB` with fixed `4.000 EiB` `G_val` + `8.5 MiB` TX scratch; Direct-1 Tier 2c inactive at `p_g = [61.3, 61.3] == p_dir`). Before Pass 1 (`g`), `rev_init_bias_u8_1024` fills active columns of zeroed `S_tot` with `bias_g(b, c)`; Phase 1a (`[2^33, 2^52.5)` DA), Phase 1b (`[2^52.5, 2^55.5)` bank-major pre-rotated DA), and Phase 1c (`[2^55.5, 2^61.3)` column-major TX/RX via `tx_tbl[-1..15]`) all add directly into `S_tot`; `rev_scan_g_u8_tot_256` + `.Lhit64_g` extracts `g`-survivors and zeroes `S_tot` (and `rev_init_bias_u8_1024` with `0` clears `<= 7` overhang cols); Pass 2 (`f`, zero overhang) runs Phases 1a/1b/1c into zeroed `S_tot`, then `rev_scan_f_u8_tot_512` + simplified `.Lhit128_f` tests `S_f + S_g >= T_g_lo(b, c) + 55` and zeroes `S_tot` cleanly before the next chord (zero cross-chord coupling!). Sequential shells keep peak tables `2^{116.644} B < 2^{120} B` and peak 1-owner build `10.915 EiB < 16.000 EiB`.

### 1.1a `rev_b2_row_k0_step4` (Band-2 4-prime orbit incremental `D_(omega, sigma)` row-step `k_0` init: `33/4 = 8.25` Ir/prime/row + `<= 0.695` outer-chord reset <= `C_B2_ROW_K0 = 8.95` Ir/prime/row)
Because `sigma(omega) = omega`, all `4` primes in a Band-2 orbit share `p`, `pwk[0] = 1`, and `pwk[1] = w = s_0^5 mod p`. Every `(b_1..b_7)` fiber sieves ONE contiguous bounding span `[b_{0,min}, b_{0,max}]` of length `<= 390 < 449` (zero multi-component resets; interior non-convex gaps `< 0.1%` cleared by `rev_init_bias_u8_1024` (with `x20..x27 = 0`), covered by `H2_ALLOW = 1.005`). Maintaining `k_tail[0..3]` (`32 B`) computes overflow-proof `0 <= x10..x13 < x_p` in `33/4 = 8.25` Ir/prime/row (disjoint GPRs `x19..x23`, verified at `p = 2^64 - 59`) plus `<= 64/92.21 = 0.6941` outer-chord reset -> `8.9441 <= 8.95 = C_B2_ROW_K0`:
```asm
; kernel: rev_b2_row_k0_step4 items=4 charged=8.95 key=c_b2_row_k0
add x0, x_b0, x_p
cmp x_b0, #0
csel x0, x0, x_b0, lt
sub x1, x_p, x0
ldp x2, x3, [x_st]
ldp x4, x5, [x_st, #16]
subs x6, x2, x_pms
add x7, x2, x_d1
csel x2, x6, x7, hs
subs x6, x3, x_pms
add x7, x3, x_d1
csel x3, x6, x7, hs
subs x6, x4, x_pms
add x7, x4, x_d1
csel x4, x6, x7, hs
subs x6, x5, x_pms
add x7, x5, x_d1
csel x5, x6, x7, hs
stp x2, x3, [x_st]
stp x4, x5, [x_st, #16]
subs x6, x2, x1
add x7, x2, x0
csel x10, x6, x7, hs
subs x6, x3, x1
add x7, x3, x0
csel x11, x6, x7, hs
subs x6, x4, x1
add x7, x4, x0
csel x12, x6, x7, hs
subs x6, x5, x1
add x7, x5, x0
csel x13, x6, x7, hs
ret
```
### 1.1 Phase 1a Shard `k_t` Step & Pre-Based Bucket Header (`b1a_long_lk = 29.0`)
Each Band-1a prime `[2^33, 2^52.5)` owns its own dedicated pre-based `P64`-padded flat table storing exact 64-bit `S_tot[col]` pointers `VA_1a = (((m - k_c) & 3) << 56) | oid` in `[0, 0.25 EiB)` across all 4 Galois conjugates `k_c in {0..3}` (ZERO runtime rotation ops). Each bucket is `P64`-padded to a multiple of `8` entries (`64 B`, `<= 7` dummy copies of `x_sink = 0x0400_0000_0000_0000` in `[0.25, 0.50 EiB)`, billed deterministically at worst-case `64 B/bkt` RAM and `36.0` Ir/bkt build via `rev_build_prefix_p64_1x` (`7`) + `rev_b1a_build_scatter_u8` (`4.75`) + `rev_build_p64_pad_1x` (`<= 28`) + `0.65` zero-init in `KERNELS_LA.md` §1.7). Outer shards `L_1a[q]` (`<= 15.50 EiB`, at most `10` primes/shard, `<= 320 B` `k_t` state in `[0.25, 0.50 EiB)`) are packed via proved Next-Fit upper bound (`N_L_1a <= ceil(mem_1a / (15.50 - s_max_1a))`, `128` Ir/TTBR switch per `(shard, col)`).
```asm
; kernel: rev_b1c_shard_step items=1 charged=5.0 key=c_b1_kt_step
ldr x0, [x_st]
subs x1, x0, x_pms
add x2, x0, x_std
csel x0, x1, x2, hs
str x0, [x_st]
```
```asm
; kernel: rev_b1_bkt_hdr_cnt items=1 charged=4.0 key=c_b1_bkt_hdr_cnt
add x1, x_off, x0, lsl #3
ldp x19, x_end, [x1]
subs x25, x_end, x19
b.eq .Lb1c_done
```

### 1.2 Phase 1a Direct-Apply (`[2^33, 2^52.5)`, `W_col = 1`, Disjoint VA `[0, 0.25 EiB) + [0.50, 16.00 EiB)`): `128x` + Straight-Line `8-4-2-1` `LD64B` Binary Tail (`1.265625 <= 1.266` Ir/hit, Exact Worst-Case `b1a_long_lk <= 29.0`)
With `S_tot[col]` mapped at `[0, 0.25 EiB)`, `x_sink` + shard state at `[0.25, 0.50 EiB)`, and `L_1a[q]` at `[0.50, 16.00 EiB)`, `rev_b1c_apply_u128` (`16 x (LD64B + ADD + 8 STADDB) + SUBS + B.HS = 162/128 = 1.265625 <= 1.266` Ir/hit) eliminates Band-1a cross-owner streaming completely. Straight-line binary tail `rev_b1c_apply_bin8` tests bits `#9..#6` of `x25 = 8 * n_pad` (`64 B` granularity, zero scalar tail). `verify_wave1_da_live` executes `rev_b1c_shard_step + rev_b1_bkt_hdr_cnt + rev_b1c_apply_*` verbatim across `141` cases (`0..135` + `[192, 255, 256, 257, 300]`, `P64`-padded with `x_sink`): exact worst-case line excess is `<= 29.0 = b1a_long_lk`.
```asm
; kernel: rev_b1c_apply_pre128 items=1 charged=2.0 key=c_b1c_pre128
subs x25, x25, #1024
b.lo .Lb1c_fix128
```
```asm
; kernel: rev_b1c_apply_u128 items=128 charged=1.266 key=c_hit_lo_m4_f
.Lb1c_128:
ld64b x0, [x19]
add x19, x19, #64
staddb w26, [x0]
staddb w26, [x1]
staddb w26, [x2]
staddb w26, [x3]
staddb w26, [x4]
staddb w26, [x5]
staddb w26, [x6]
staddb w26, [x7]
ld64b x0, [x19]
add x19, x19, #64
staddb w26, [x0]
staddb w26, [x1]
staddb w26, [x2]
staddb w26, [x3]
staddb w26, [x4]
staddb w26, [x5]
staddb w26, [x6]
staddb w26, [x7]
ld64b x0, [x19]
add x19, x19, #64
staddb w26, [x0]
staddb w26, [x1]
staddb w26, [x2]
staddb w26, [x3]
staddb w26, [x4]
staddb w26, [x5]
staddb w26, [x6]
staddb w26, [x7]
ld64b x0, [x19]
add x19, x19, #64
staddb w26, [x0]
staddb w26, [x1]
staddb w26, [x2]
staddb w26, [x3]
staddb w26, [x4]
staddb w26, [x5]
staddb w26, [x6]
staddb w26, [x7]
ld64b x0, [x19]
add x19, x19, #64
staddb w26, [x0]
staddb w26, [x1]
staddb w26, [x2]
staddb w26, [x3]
staddb w26, [x4]
staddb w26, [x5]
staddb w26, [x6]
staddb w26, [x7]
ld64b x0, [x19]
add x19, x19, #64
staddb w26, [x0]
staddb w26, [x1]
staddb w26, [x2]
staddb w26, [x3]
staddb w26, [x4]
staddb w26, [x5]
staddb w26, [x6]
staddb w26, [x7]
ld64b x0, [x19]
add x19, x19, #64
staddb w26, [x0]
staddb w26, [x1]
staddb w26, [x2]
staddb w26, [x3]
staddb w26, [x4]
staddb w26, [x5]
staddb w26, [x6]
staddb w26, [x7]
ld64b x0, [x19]
add x19, x19, #64
staddb w26, [x0]
staddb w26, [x1]
staddb w26, [x2]
staddb w26, [x3]
staddb w26, [x4]
staddb w26, [x5]
staddb w26, [x6]
staddb w26, [x7]
ld64b x0, [x19]
add x19, x19, #64
staddb w26, [x0]
staddb w26, [x1]
staddb w26, [x2]
staddb w26, [x3]
staddb w26, [x4]
staddb w26, [x5]
staddb w26, [x6]
staddb w26, [x7]
ld64b x0, [x19]
add x19, x19, #64
staddb w26, [x0]
staddb w26, [x1]
staddb w26, [x2]
staddb w26, [x3]
staddb w26, [x4]
staddb w26, [x5]
staddb w26, [x6]
staddb w26, [x7]
ld64b x0, [x19]
add x19, x19, #64
staddb w26, [x0]
staddb w26, [x1]
staddb w26, [x2]
staddb w26, [x3]
staddb w26, [x4]
staddb w26, [x5]
staddb w26, [x6]
staddb w26, [x7]
ld64b x0, [x19]
add x19, x19, #64
staddb w26, [x0]
staddb w26, [x1]
staddb w26, [x2]
staddb w26, [x3]
staddb w26, [x4]
staddb w26, [x5]
staddb w26, [x6]
staddb w26, [x7]
ld64b x0, [x19]
add x19, x19, #64
staddb w26, [x0]
staddb w26, [x1]
staddb w26, [x2]
staddb w26, [x3]
staddb w26, [x4]
staddb w26, [x5]
staddb w26, [x6]
staddb w26, [x7]
ld64b x0, [x19]
add x19, x19, #64
staddb w26, [x0]
staddb w26, [x1]
staddb w26, [x2]
staddb w26, [x3]
staddb w26, [x4]
staddb w26, [x5]
staddb w26, [x6]
staddb w26, [x7]
ld64b x0, [x19]
add x19, x19, #64
staddb w26, [x0]
staddb w26, [x1]
staddb w26, [x2]
staddb w26, [x3]
staddb w26, [x4]
staddb w26, [x5]
staddb w26, [x6]
staddb w26, [x7]
ld64b x0, [x19]
add x19, x19, #64
staddb w26, [x0]
staddb w26, [x1]
staddb w26, [x2]
staddb w26, [x3]
staddb w26, [x4]
staddb w26, [x5]
staddb w26, [x6]
staddb w26, [x7]
subs x25, x25, #1024
b.hs .Lb1c_128
```
```asm
; kernel: rev_b1c_apply_bin8 items=1 charged=157.0 key=c_b1c_bin8
.Lb1c_fix128:
adds x25, x25, #1024
b.eq .Lb1c_done
tbz x25, #9, .Lb1c_b4
ld64b x0, [x19]
add x19, x19, #64
staddb w26, [x0]
staddb w26, [x1]
staddb w26, [x2]
staddb w26, [x3]
staddb w26, [x4]
staddb w26, [x5]
staddb w26, [x6]
staddb w26, [x7]
ld64b x0, [x19]
add x19, x19, #64
staddb w26, [x0]
staddb w26, [x1]
staddb w26, [x2]
staddb w26, [x3]
staddb w26, [x4]
staddb w26, [x5]
staddb w26, [x6]
staddb w26, [x7]
ld64b x0, [x19]
add x19, x19, #64
staddb w26, [x0]
staddb w26, [x1]
staddb w26, [x2]
staddb w26, [x3]
staddb w26, [x4]
staddb w26, [x5]
staddb w26, [x6]
staddb w26, [x7]
ld64b x0, [x19]
add x19, x19, #64
staddb w26, [x0]
staddb w26, [x1]
staddb w26, [x2]
staddb w26, [x3]
staddb w26, [x4]
staddb w26, [x5]
staddb w26, [x6]
staddb w26, [x7]
ld64b x0, [x19]
add x19, x19, #64
staddb w26, [x0]
staddb w26, [x1]
staddb w26, [x2]
staddb w26, [x3]
staddb w26, [x4]
staddb w26, [x5]
staddb w26, [x6]
staddb w26, [x7]
ld64b x0, [x19]
add x19, x19, #64
staddb w26, [x0]
staddb w26, [x1]
staddb w26, [x2]
staddb w26, [x3]
staddb w26, [x4]
staddb w26, [x5]
staddb w26, [x6]
staddb w26, [x7]
ld64b x0, [x19]
add x19, x19, #64
staddb w26, [x0]
staddb w26, [x1]
staddb w26, [x2]
staddb w26, [x3]
staddb w26, [x4]
staddb w26, [x5]
staddb w26, [x6]
staddb w26, [x7]
ld64b x0, [x19]
add x19, x19, #64
staddb w26, [x0]
staddb w26, [x1]
staddb w26, [x2]
staddb w26, [x3]
staddb w26, [x4]
staddb w26, [x5]
staddb w26, [x6]
staddb w26, [x7]
.Lb1c_b4:
tbz x25, #8, .Lb1c_b2
ld64b x0, [x19]
add x19, x19, #64
staddb w26, [x0]
staddb w26, [x1]
staddb w26, [x2]
staddb w26, [x3]
staddb w26, [x4]
staddb w26, [x5]
staddb w26, [x6]
staddb w26, [x7]
ld64b x0, [x19]
add x19, x19, #64
staddb w26, [x0]
staddb w26, [x1]
staddb w26, [x2]
staddb w26, [x3]
staddb w26, [x4]
staddb w26, [x5]
staddb w26, [x6]
staddb w26, [x7]
ld64b x0, [x19]
add x19, x19, #64
staddb w26, [x0]
staddb w26, [x1]
staddb w26, [x2]
staddb w26, [x3]
staddb w26, [x4]
staddb w26, [x5]
staddb w26, [x6]
staddb w26, [x7]
ld64b x0, [x19]
add x19, x19, #64
staddb w26, [x0]
staddb w26, [x1]
staddb w26, [x2]
staddb w26, [x3]
staddb w26, [x4]
staddb w26, [x5]
staddb w26, [x6]
staddb w26, [x7]
.Lb1c_b2:
tbz x25, #7, .Lb1c_b1
ld64b x0, [x19]
add x19, x19, #64
staddb w26, [x0]
staddb w26, [x1]
staddb w26, [x2]
staddb w26, [x3]
staddb w26, [x4]
staddb w26, [x5]
staddb w26, [x6]
staddb w26, [x7]
ld64b x0, [x19]
add x19, x19, #64
staddb w26, [x0]
staddb w26, [x1]
staddb w26, [x2]
staddb w26, [x3]
staddb w26, [x4]
staddb w26, [x5]
staddb w26, [x6]
staddb w26, [x7]
.Lb1c_b1:
tbz x25, #6, .Lb1c_done
ld64b x0, [x19]
add x19, x19, #64
staddb w26, [x0]
staddb w26, [x1]
staddb w26, [x2]
staddb w26, [x3]
staddb w26, [x4]
staddb w26, [x5]
staddb w26, [x6]
staddb w26, [x7]
.Lb1c_done:
ret
```

### 1.3b Phase 1b Bank-Major Pre-Rotated Direct-Apply (`[2^52.5, 2^55.5)`, `W_col = 32`, `c == 0`, Disjoint VA `[0, 8.00 EiB) + [8.25, 16.00 EiB)`): `64x` + Straight-Line `1-2-4` Align / `32-16-8` `LD64B` Tail / `4-2-1` `ldp` Epilogue (`2.28125 <= 2.282` Ir/hit, Exact 2-Piece Slab Header `<= 78.0`)
Physical bank slices `P(col_local, m)` of `S_tot[0..31]` (`8.000 EiB`) are mapped bank-major at `VA_1b = (0 << 63) | (m << 61) | (col_local << 56) | oid` in `[0, 8.000 EiB)`, scratch in `[8.000, 8.250 EiB)`, and pre-rotated outer shards `L_b2[q]` (`<= 7.750 EiB`, `s_max_rot = 1.784 EiB`, proved Next-Fit `N_L_rot <= ceil(mem_rot / (7.75 - s_max_rot))`, `128` Ir/TTBR switch per `(shard, slab)`) in `[8.250, 16.000 EiB)`. Records built by `rev_b2_build_scatter_da_u8` (`KERNELS_LA.md`) store `(m << 61) | ((k & 31) << 56) | oid`. Splitting each `<= 32`-column slab slice `[k_start, k_end)` at `k_mid = (k_start + 32) & ~31` yields `<= 2` pieces where `C_B = col_start - (k_start & 31) in [-31, 31]` is constant on each piece; for `c == 0`, adding `x23 = (C_B << 56) mod 2^{64}` produces exact `VA_1b` with ZERO `and` mask and ZERO bit-63 overflow (verified exhaustively and across `522` live end-to-end 2-piece slab emulations in `verify_wave1_da_live`: worst-case slab excess `<= 78.0 = c_sb_hdr_rot_da`).
```asm
; kernel: rev_b2_rot_da_slab_hdr items=1 charged=11.0 key=c_b2_rot_da_slab_hdr
.Lb2r_sl_lp:
add x9, x20, #32
bic x9, x9, #31
cmp x9, x21
csel x9, x21, x9, hi
and x10, x20, #31
sub x10, x22, x10
lsl x23, x10, #56
ldr x19, [x24, x20, lsl #3]
ldr x11, [x24, x9, lsl #3]
subs x25, x11, x19
b.eq .Lb2r_sl_nxt
```
```asm
; kernel: rev_b2_rot_da_align items=1 charged=28.0 key=c_b2_rot_da_align
cmp x25, #56
b.lo .Lb2r_small
tbz x19, #3, .Lb2r_al16
ldr x0, [x19], #8
add x0, x0, x23
staddb w26, [x0]
sub x25, x25, #8
.Lb2r_al16:
tbz x19, #4, .Lb2r_al32
ldp x0, x1, [x19], #16
add x0, x0, x23
add x1, x1, x23
staddb w26, [x0]
staddb w26, [x1]
sub x25, x25, #16
.Lb2r_al32:
tbz x19, #5, .Lb2r_al64
ldp x0, x1, [x19], #16
ldp x2, x3, [x19], #16
add x0, x0, x23
add x1, x1, x23
add x2, x2, x23
add x3, x3, x23
staddb w26, [x0]
staddb w26, [x1]
staddb w26, [x2]
staddb w26, [x3]
sub x25, x25, #32
.Lb2r_al64:
subs x25, x25, #512
b.lo .Lb2r_fix64
```
```asm
; kernel: rev_b2_rot_apply_da_u64 items=64 charged=2.282 key=c_hit_hi_rot
.Lb2r_64:
ld64b x0, [x19]
add x19, x19, #64
add x0, x0, x23
add x1, x1, x23
add x2, x2, x23
add x3, x3, x23
add x4, x4, x23
add x5, x5, x23
add x6, x6, x23
add x7, x7, x23
staddb w26, [x0]
staddb w26, [x1]
staddb w26, [x2]
staddb w26, [x3]
staddb w26, [x4]
staddb w26, [x5]
staddb w26, [x6]
staddb w26, [x7]
ld64b x0, [x19]
add x19, x19, #64
add x0, x0, x23
add x1, x1, x23
add x2, x2, x23
add x3, x3, x23
add x4, x4, x23
add x5, x5, x23
add x6, x6, x23
add x7, x7, x23
staddb w26, [x0]
staddb w26, [x1]
staddb w26, [x2]
staddb w26, [x3]
staddb w26, [x4]
staddb w26, [x5]
staddb w26, [x6]
staddb w26, [x7]
ld64b x0, [x19]
add x19, x19, #64
add x0, x0, x23
add x1, x1, x23
add x2, x2, x23
add x3, x3, x23
add x4, x4, x23
add x5, x5, x23
add x6, x6, x23
add x7, x7, x23
staddb w26, [x0]
staddb w26, [x1]
staddb w26, [x2]
staddb w26, [x3]
staddb w26, [x4]
staddb w26, [x5]
staddb w26, [x6]
staddb w26, [x7]
ld64b x0, [x19]
add x19, x19, #64
add x0, x0, x23
add x1, x1, x23
add x2, x2, x23
add x3, x3, x23
add x4, x4, x23
add x5, x5, x23
add x6, x6, x23
add x7, x7, x23
staddb w26, [x0]
staddb w26, [x1]
staddb w26, [x2]
staddb w26, [x3]
staddb w26, [x4]
staddb w26, [x5]
staddb w26, [x6]
staddb w26, [x7]
ld64b x0, [x19]
add x19, x19, #64
add x0, x0, x23
add x1, x1, x23
add x2, x2, x23
add x3, x3, x23
add x4, x4, x23
add x5, x5, x23
add x6, x6, x23
add x7, x7, x23
staddb w26, [x0]
staddb w26, [x1]
staddb w26, [x2]
staddb w26, [x3]
staddb w26, [x4]
staddb w26, [x5]
staddb w26, [x6]
staddb w26, [x7]
ld64b x0, [x19]
add x19, x19, #64
add x0, x0, x23
add x1, x1, x23
add x2, x2, x23
add x3, x3, x23
add x4, x4, x23
add x5, x5, x23
add x6, x6, x23
add x7, x7, x23
staddb w26, [x0]
staddb w26, [x1]
staddb w26, [x2]
staddb w26, [x3]
staddb w26, [x4]
staddb w26, [x5]
staddb w26, [x6]
staddb w26, [x7]
ld64b x0, [x19]
add x19, x19, #64
add x0, x0, x23
add x1, x1, x23
add x2, x2, x23
add x3, x3, x23
add x4, x4, x23
add x5, x5, x23
add x6, x6, x23
add x7, x7, x23
staddb w26, [x0]
staddb w26, [x1]
staddb w26, [x2]
staddb w26, [x3]
staddb w26, [x4]
staddb w26, [x5]
staddb w26, [x6]
staddb w26, [x7]
ld64b x0, [x19]
add x19, x19, #64
add x0, x0, x23
add x1, x1, x23
add x2, x2, x23
add x3, x3, x23
add x4, x4, x23
add x5, x5, x23
add x6, x6, x23
add x7, x7, x23
staddb w26, [x0]
staddb w26, [x1]
staddb w26, [x2]
staddb w26, [x3]
staddb w26, [x4]
staddb w26, [x5]
staddb w26, [x6]
staddb w26, [x7]
subs x25, x25, #512
b.hs .Lb2r_64
```
```asm
; kernel: rev_b2_rot_da_tail items=1 charged=152.0 key=c_b2_rot_da_tail
.Lb2r_fix64:
adds x25, x25, #512
b.eq .Lb2r_sl_nxt
tbz x25, #8, .Lb2r_b16
ld64b x0, [x19]
add x19, x19, #64
add x0, x0, x23
add x1, x1, x23
add x2, x2, x23
add x3, x3, x23
add x4, x4, x23
add x5, x5, x23
add x6, x6, x23
add x7, x7, x23
staddb w26, [x0]
staddb w26, [x1]
staddb w26, [x2]
staddb w26, [x3]
staddb w26, [x4]
staddb w26, [x5]
staddb w26, [x6]
staddb w26, [x7]
ld64b x0, [x19]
add x19, x19, #64
add x0, x0, x23
add x1, x1, x23
add x2, x2, x23
add x3, x3, x23
add x4, x4, x23
add x5, x5, x23
add x6, x6, x23
add x7, x7, x23
staddb w26, [x0]
staddb w26, [x1]
staddb w26, [x2]
staddb w26, [x3]
staddb w26, [x4]
staddb w26, [x5]
staddb w26, [x6]
staddb w26, [x7]
ld64b x0, [x19]
add x19, x19, #64
add x0, x0, x23
add x1, x1, x23
add x2, x2, x23
add x3, x3, x23
add x4, x4, x23
add x5, x5, x23
add x6, x6, x23
add x7, x7, x23
staddb w26, [x0]
staddb w26, [x1]
staddb w26, [x2]
staddb w26, [x3]
staddb w26, [x4]
staddb w26, [x5]
staddb w26, [x6]
staddb w26, [x7]
ld64b x0, [x19]
add x19, x19, #64
add x0, x0, x23
add x1, x1, x23
add x2, x2, x23
add x3, x3, x23
add x4, x4, x23
add x5, x5, x23
add x6, x6, x23
add x7, x7, x23
staddb w26, [x0]
staddb w26, [x1]
staddb w26, [x2]
staddb w26, [x3]
staddb w26, [x4]
staddb w26, [x5]
staddb w26, [x6]
staddb w26, [x7]
.Lb2r_b16:
tbz x25, #7, .Lb2r_b8
ld64b x0, [x19]
add x19, x19, #64
add x0, x0, x23
add x1, x1, x23
add x2, x2, x23
add x3, x3, x23
add x4, x4, x23
add x5, x5, x23
add x6, x6, x23
add x7, x7, x23
staddb w26, [x0]
staddb w26, [x1]
staddb w26, [x2]
staddb w26, [x3]
staddb w26, [x4]
staddb w26, [x5]
staddb w26, [x6]
staddb w26, [x7]
ld64b x0, [x19]
add x19, x19, #64
add x0, x0, x23
add x1, x1, x23
add x2, x2, x23
add x3, x3, x23
add x4, x4, x23
add x5, x5, x23
add x6, x6, x23
add x7, x7, x23
staddb w26, [x0]
staddb w26, [x1]
staddb w26, [x2]
staddb w26, [x3]
staddb w26, [x4]
staddb w26, [x5]
staddb w26, [x6]
staddb w26, [x7]
.Lb2r_b8:
tbz x25, #6, .Lb2r_small
ld64b x0, [x19]
add x19, x19, #64
add x0, x0, x23
add x1, x1, x23
add x2, x2, x23
add x3, x3, x23
add x4, x4, x23
add x5, x5, x23
add x6, x6, x23
add x7, x7, x23
staddb w26, [x0]
staddb w26, [x1]
staddb w26, [x2]
staddb w26, [x3]
staddb w26, [x4]
staddb w26, [x5]
staddb w26, [x6]
staddb w26, [x7]
.Lb2r_small:
tbz x25, #5, .Lb2r_b2
ldp x0, x1, [x19], #16
ldp x2, x3, [x19], #16
add x0, x0, x23
add x1, x1, x23
add x2, x2, x23
add x3, x3, x23
staddb w26, [x0]
staddb w26, [x1]
staddb w26, [x2]
staddb w26, [x3]
.Lb2r_b2:
tbz x25, #4, .Lb2r_b1
ldp x0, x1, [x19], #16
add x0, x0, x23
add x1, x1, x23
staddb w26, [x0]
staddb w26, [x1]
.Lb2r_b1:
tbz x25, #3, .Lb2r_sl_nxt
ldr x0, [x19], #8
add x0, x0, x23
staddb w26, [x0]
```
```asm
; kernel: rev_b2_rot_da_slab_end items=1 charged=6.0 key=c_b2_rot_da_slab_end
.Lb2r_sl_nxt:
sub x12, x9, x20
add x22, x22, x12
mov x20, x9
cmp x20, x21
b.lo .Lb2r_sl_lp
ret
```

### 1.4 Phase 1c: `M = 15` Full-Chord Slab-Routed Band-2 TX/RX (`[2^55.5, 2^61.3)` Shared `W_B = 1` + `W_B = 8`; Direct 1-Slot Tier 2c Inactive at `p_g = [61.3, 61.3] == p_dir`)

All Band-2 records store `rec = ((k & 31) << 59) | (0 << 58) | (m << 56) | oid` (`orr x3, x_om, x0, lsl #59`) across `M = 15` slab owners (`480 > 395.05` cols, zero ring collisions). Active Band-2 primes span `3` constant-weight bands per side (`w_lp in {13, 14, 15}` at `q = 4.0`b `round`) sharing `15` `512 KiB`-aligned TX buffers `tx_tbl[0..14]` (`tx_tbl[-1], tx_tbl[15]` = sinks). At `128 KiB` (`tbnz #17`), register-disjoint `rev_b2_rx_drain_{pre64,u64,bin32}` drains at `1.5379 <= 1.54` (`1.53125 + 0.015`) using dead scratch `{x0, x4..x7, x9, x16, x17}`; end-of-band partial drains cost `<= 4,905 <= 20,700` ops/side/chord.

1. **Tier 2a-TX (`W_B = 1`, Shared `[2^55.5, 2^60.0)` on `g`, `f`):** After 1 TTBR alias switch (`128` Ir/slab/chord) remapping the same `128` physical bank slices of `S_tot[0..31]` column-major `(col_local<<59)|(0<<58)|(m<<56)|oid`, unchanged `rev_b2_emit_*` + `rev_b2_rx_drain_*` run verbatim (`4.48375 <= 4.485 = c_hit_hi_u4`). (Pre-rotated `[2^52.5, 2^55.5)` runs Phase 1b Direct-Apply in §1.3b at `2.282` Ir/hit!) `rev_w1_probe_fast` (`12`) + `rev_b2_w1_wrap` (`5`) + `tail_slab` (`2`) = `19 <= 20.0 = c_tile_hdr_w1`; `slab_hdr` (`11`) + `bin8421` (`<= 8.875`) = `19.875 <= 19.9 = c_sb_hdr_u4` (zero `f` overhang).
2. **Tier 2b (`W_B = 8`, `[2^60.0, 2^61.3)` `g`-only):** `rev_w8_probe_fast` (`13`) + `rev_b2_w8_wrap` (`6`) = `19 <= 20.0 = c_tile_hdr_w8`; `slab_hdr` (`16`) loads `ldp x11, x10, [x_tx]`, splits boundary bucket (`1/4`) via `emit_split_*` (`tbnz #17` every `32 B`), emits `3` interior buckets (`3/4`) via `emit_*` into `x10` (`5.311875 <= 5.313 = c_hit_hi_u2`; `30.875 <= 30.9 = c_sb_hdr_u2`; `cand_bd = 1 + 8/Lb_k`; `occ(tx[s]) <= 131,216 B << 256 KiB` unconditionally, verified in `w8_verifiers.py`).
3. **Tier 2c (`Direct 1-Slot Sparse u2`, inactive since `p_g = [61.3, 61.3] == p_dir`):** Preserved ASM blocks below (`rev_sb_probe_fast`, `rev_b2_sb_wrap`, `rev_b2_sieve_direct1_{u2,hit2,tail1}`, `c_tile_hdr = 18.0`, `3.5 + 13.0*p_ne + 11.0*ovf_m + 1.54*lam`) remain unused at runtime.

```asm
; kernel: rev_w1_probe_fast items=1 charged=12.0 key=c_tile_hdr_w1_probe
cbz x_lb, .Lw1_done
sub x5, x_p, x_k0
cmp x5, x_lb
csel x5, x5, x_lb, lo
add x6, x_k0, x5
sub x0, x_col0, x_k0
lsl x0, x0, #59
orr x_t0, x0, x_crot
lsr x1, x_col0, #5
add x_tx, x_tx_base, x1, lsl #3
add x_oc, x_off, x_k0, lsl #3
add x_oe, x_off, x6, lsl #3
```
```asm
; kernel: rev_b2_w1_wrap items=1 charged=11.0 key=c_b2_w1_wrap
and x2, x_col0, #31
cbz x2, .Lw1_aligned
mov x3, #32
sub x3, x3, x2
add x_on, x_oc, x3, lsl #3
cmp x_on, x_oe
csel x_on, x_oe, x_on, hi
b .Lw1_prefix_emit
.Lw1_aligned:
sub x7, x_oe, x_oc
lsr x21, x7, #8
cbz x21, .Lw1_tail_slab
```
```asm
; kernel: rev_b2_w1_slab_hdr items=1 charged=11.0 key=c_sb_hdr_w1
.Lw1_next_slab:
ldr x2, [x_oc]
ldr x3, [x_oc, #256]
add x_oc, x_oc, #256
subs x_cnt, x3, x2
b.eq .Lw1_step
ldr x10, [x_tx]
tbnz x10, #17, .Lw1_flush_x10
.Lw1_do_emit:
str x10, [x_tx]
.Lw1_step:
add x_tx, x_tx, #8
subs x21, x21, #1
b.ne .Lw1_next_slab
```
```asm
; kernel: rev_b2_w1_tail_slab items=1 charged=9.0 key=c_b2_w1_tail
.Lw1_tail_slab:
cmp x_oc, x_oe
b.hs .Lw1_done
ldr x2, [x_oc]
ldr x3, [x_oe]
subs x_cnt, x3, x2
b.eq .Lw1_done
ldr x10, [x_tx]
tbnz x10, #17, .Lw1_flush_t10
.Lw1_tail_emit:
str x10, [x_tx]
.Lw1_done:
```
```asm
; kernel: rev_b2_w1_prefix_emit items=1 charged=10.0 key=c_b2_w1_prefix
.Lw1_prefix_emit:
ldr x2, [x_oc]
ldr x3, [x_on]
mov x_oc, x_on
subs x_cnt, x3, x2
b.eq .Lw1_pre_step
ldr x10, [x_tx]
tbnz x10, #17, .Lw1_flush_p10
.Lw1_pre_emit:
str x10, [x_tx]
.Lw1_pre_step:
add x_tx, x_tx, #8
b .Lw1_aligned
```
```asm
; kernel: rev_b2_flush_x10 items=16384 charged=0.01 key=c_b2_flush_x10
.Lw1_flush_x10:
and x_rx, x10, #0xfffffffffff80000
sub x_fcnt, x10, x_rx
mov x10, x_rx
b .Lw1_do_emit
.Lw1_flush_t10:
and x_rx, x10, #0xfffffffffff80000
sub x_fcnt, x10, x_rx
mov x10, x_rx
b .Lw1_tail_emit
.Lw1_flush_p10:
and x_rx, x10, #0xfffffffffff80000
sub x_fcnt, x10, x_rx
mov x10, x_rx
b .Lw1_pre_emit
.Lb2i_fl16:
and x_rx, x10, #0xfffffffffff80000
sub x_fcnt, x10, x_rx
mov x10, x_rx
b .Lb2i_fl16_ret
.Lb2c_fl16:
and x_rx, x10, #0xfffffffffff80000
sub x_fcnt, x10, x_rx
mov x10, x_rx
b .Lb2c_fl16_ret
```
```asm
; kernel: rev_b2_flush_w8_x10 items=16384 charged=0.01 key=c_b2_flush_w8_x10
.Lw8_flush_x10:
and x_rx, x10, #0xfffffffffff80000
sub x_fcnt, x10, x_rx
mov x10, x_rx
b .Lw8_chk_x11
.Lw8_flush_t10:
and x_rx, x10, #0xfffffffffff80000
sub x_fcnt, x10, x_rx
mov x10, x_rx
b .Lw8_tchk_x11
.Lw8_flush_p10:
and x_rx, x10, #0xfffffffffff80000
sub x_fcnt, x10, x_rx
mov x10, x_rx
b .Lw8_pre_emit
.Lw8_flush_pa10:
and x_rx, x10, #0xfffffffffff80000
sub x_fcnt, x10, x_rx
mov x10, x_rx
b .Lw8_pa_emit
.Lw8_flush_pat10:
and x_rx, x10, #0xfffffffffff80000
sub x_fcnt, x10, x_rx
mov x10, x_rx
b .Lw8_pat_emit
.Lspi_fl10:
and x_rx, x10, #0xfffffffffff80000
sub x_fcnt, x10, x_rx
mov x10, x_rx
b .Lspi_fl10_r
.Lspc_fl10:
and x_rx, x10, #0xfffffffffff80000
sub x_fcnt, x10, x_rx
mov x10, x_rx
b .Lspc_fl10_r
```
```asm
; kernel: rev_b2_flush_x11 items=16384 charged=0.01 key=c_b2_flush_x11
.Lw8_flush_x11:
and x_rx, x11, #0xfffffffffff80000
sub x_fcnt, x11, x_rx
mov x11, x_rx
b .Lw8_do_emit
.Lw8_flush_t11:
and x_rx, x11, #0xfffffffffff80000
sub x_fcnt, x11, x_rx
mov x11, x_rx
b .Lw8_tdo_emit
.Lspi_fl11:
and x_rx, x11, #0xfffffffffff80000
sub x_fcnt, x11, x_rx
mov x11, x_rx
b .Lspi_fl11_r
.Lspc_fl11:
and x_rx, x11, #0xfffffffffff80000
sub x_fcnt, x11, x_rx
mov x11, x_rx
b .Lspc_fl11_r
```
```asm
; kernel: rev_b2_rx_drain_pre64 items=1 charged=2.0 key=c_b2_rx_drain_pre64
subs x_fcnt, x_fcnt, #512
b.lo .Lb2d_fix64
```
```asm
; kernel: rev_b2_rx_drain_u64 items=64 charged=1.535 key=c_b2_rx_drain_u64
.Lb2d64:
ldp x0, x4, [x_rx], #16
staddb w_lp, [x0]
staddb w_lp, [x4]
ldp x5, x6, [x_rx], #16
staddb w_lp, [x5]
staddb w_lp, [x6]
ldp x7, x9, [x_rx], #16
staddb w_lp, [x7]
staddb w_lp, [x9]
ldp x16, x17, [x_rx], #16
staddb w_lp, [x16]
staddb w_lp, [x17]
ldp x0, x4, [x_rx], #16
staddb w_lp, [x0]
staddb w_lp, [x4]
ldp x5, x6, [x_rx], #16
staddb w_lp, [x5]
staddb w_lp, [x6]
ldp x7, x9, [x_rx], #16
staddb w_lp, [x7]
staddb w_lp, [x9]
ldp x16, x17, [x_rx], #16
staddb w_lp, [x16]
staddb w_lp, [x17]
ldp x0, x4, [x_rx], #16
staddb w_lp, [x0]
staddb w_lp, [x4]
ldp x5, x6, [x_rx], #16
staddb w_lp, [x5]
staddb w_lp, [x6]
ldp x7, x9, [x_rx], #16
staddb w_lp, [x7]
staddb w_lp, [x9]
ldp x16, x17, [x_rx], #16
staddb w_lp, [x16]
staddb w_lp, [x17]
ldp x0, x4, [x_rx], #16
staddb w_lp, [x0]
staddb w_lp, [x4]
ldp x5, x6, [x_rx], #16
staddb w_lp, [x5]
staddb w_lp, [x6]
ldp x7, x9, [x_rx], #16
staddb w_lp, [x7]
staddb w_lp, [x9]
ldp x16, x17, [x_rx], #16
staddb w_lp, [x16]
staddb w_lp, [x17]
ldp x0, x4, [x_rx], #16
staddb w_lp, [x0]
staddb w_lp, [x4]
ldp x5, x6, [x_rx], #16
staddb w_lp, [x5]
staddb w_lp, [x6]
ldp x7, x9, [x_rx], #16
staddb w_lp, [x7]
staddb w_lp, [x9]
ldp x16, x17, [x_rx], #16
staddb w_lp, [x16]
staddb w_lp, [x17]
ldp x0, x4, [x_rx], #16
staddb w_lp, [x0]
staddb w_lp, [x4]
ldp x5, x6, [x_rx], #16
staddb w_lp, [x5]
staddb w_lp, [x6]
ldp x7, x9, [x_rx], #16
staddb w_lp, [x7]
staddb w_lp, [x9]
ldp x16, x17, [x_rx], #16
staddb w_lp, [x16]
staddb w_lp, [x17]
ldp x0, x4, [x_rx], #16
staddb w_lp, [x0]
staddb w_lp, [x4]
ldp x5, x6, [x_rx], #16
staddb w_lp, [x5]
staddb w_lp, [x6]
ldp x7, x9, [x_rx], #16
staddb w_lp, [x7]
staddb w_lp, [x9]
ldp x16, x17, [x_rx], #16
staddb w_lp, [x16]
staddb w_lp, [x17]
ldp x0, x4, [x_rx], #16
staddb w_lp, [x0]
staddb w_lp, [x4]
ldp x5, x6, [x_rx], #16
staddb w_lp, [x5]
staddb w_lp, [x6]
ldp x7, x9, [x_rx], #16
staddb w_lp, [x7]
staddb w_lp, [x9]
ldp x16, x17, [x_rx], #16
staddb w_lp, [x16]
staddb w_lp, [x17]
subs x_fcnt, x_fcnt, #512
b.hs .Lb2d64
```
```asm
; kernel: rev_b2_rx_drain_bin32 items=1 charged=103.0 key=c_b2_rx_drain_bin32
.Lb2d_fix64:
adds x_fcnt, x_fcnt, #512
b.eq .Lb2d_done
tbz x_fcnt, #8, .Lb2d_b16
ldp x0, x4, [x_rx], #16
staddb w_lp, [x0]
staddb w_lp, [x4]
ldp x5, x6, [x_rx], #16
staddb w_lp, [x5]
staddb w_lp, [x6]
ldp x7, x9, [x_rx], #16
staddb w_lp, [x7]
staddb w_lp, [x9]
ldp x16, x17, [x_rx], #16
staddb w_lp, [x16]
staddb w_lp, [x17]
ldp x0, x4, [x_rx], #16
staddb w_lp, [x0]
staddb w_lp, [x4]
ldp x5, x6, [x_rx], #16
staddb w_lp, [x5]
staddb w_lp, [x6]
ldp x7, x9, [x_rx], #16
staddb w_lp, [x7]
staddb w_lp, [x9]
ldp x16, x17, [x_rx], #16
staddb w_lp, [x16]
staddb w_lp, [x17]
ldp x0, x4, [x_rx], #16
staddb w_lp, [x0]
staddb w_lp, [x4]
ldp x5, x6, [x_rx], #16
staddb w_lp, [x5]
staddb w_lp, [x6]
ldp x7, x9, [x_rx], #16
staddb w_lp, [x7]
staddb w_lp, [x9]
ldp x16, x17, [x_rx], #16
staddb w_lp, [x16]
staddb w_lp, [x17]
ldp x0, x4, [x_rx], #16
staddb w_lp, [x0]
staddb w_lp, [x4]
ldp x5, x6, [x_rx], #16
staddb w_lp, [x5]
staddb w_lp, [x6]
ldp x7, x9, [x_rx], #16
staddb w_lp, [x7]
staddb w_lp, [x9]
ldp x16, x17, [x_rx], #16
staddb w_lp, [x16]
staddb w_lp, [x17]
.Lb2d_b16:
tbz x_fcnt, #7, .Lb2d_b8
ldp x0, x4, [x_rx], #16
staddb w_lp, [x0]
staddb w_lp, [x4]
ldp x5, x6, [x_rx], #16
staddb w_lp, [x5]
staddb w_lp, [x6]
ldp x7, x9, [x_rx], #16
staddb w_lp, [x7]
staddb w_lp, [x9]
ldp x16, x17, [x_rx], #16
staddb w_lp, [x16]
staddb w_lp, [x17]
ldp x0, x4, [x_rx], #16
staddb w_lp, [x0]
staddb w_lp, [x4]
ldp x5, x6, [x_rx], #16
staddb w_lp, [x5]
staddb w_lp, [x6]
ldp x7, x9, [x_rx], #16
staddb w_lp, [x7]
staddb w_lp, [x9]
ldp x16, x17, [x_rx], #16
staddb w_lp, [x16]
staddb w_lp, [x17]
.Lb2d_b8:
tbz x_fcnt, #6, .Lb2d_b4
ldp x0, x4, [x_rx], #16
staddb w_lp, [x0]
staddb w_lp, [x4]
ldp x5, x6, [x_rx], #16
staddb w_lp, [x5]
staddb w_lp, [x6]
ldp x7, x9, [x_rx], #16
staddb w_lp, [x7]
staddb w_lp, [x9]
ldp x16, x17, [x_rx], #16
staddb w_lp, [x16]
staddb w_lp, [x17]
.Lb2d_b4:
tbz x_fcnt, #5, .Lb2d_b2
ldp x0, x4, [x_rx], #16
staddb w_lp, [x0]
staddb w_lp, [x4]
ldp x5, x6, [x_rx], #16
staddb w_lp, [x5]
staddb w_lp, [x6]
.Lb2d_b2:
tbz x_fcnt, #4, .Lb2d_b1
ldp x0, x4, [x_rx], #16
staddb w_lp, [x0]
staddb w_lp, [x4]
.Lb2d_b1:
tbz x_fcnt, #3, .Lb2d_done
ldr x0, [x_rx], #8
staddb w_lp, [x0]
.Lb2d_done:
```
```asm
; kernel: rev_b2_emit_id_pre16 items=1 charged=2.0 key=c_b2_emit_id_pre16
subs x_cnt, x_cnt, #128
b.lo .Lb2i_fix16
```
```asm
; kernel: rev_b2_emit_id_u16 items=16 charged=2.20 key=c_b2_emit_id_u16
.Lb2_id16:
ldp x0, x1, [x2], #16
add x0, x0, x_t0
add x1, x1, x_t0
stp x0, x1, [x10], #16
ldp x4, x5, [x2], #16
add x4, x4, x_t0
add x5, x5, x_t0
stp x4, x5, [x10], #16
ldp x6, x7, [x2], #16
add x6, x6, x_t0
add x7, x7, x_t0
stp x6, x7, [x10], #16
ldp x8, x9, [x2], #16
add x8, x8, x_t0
add x9, x9, x_t0
stp x8, x9, [x10], #16
ldp x0, x1, [x2], #16
add x0, x0, x_t0
add x1, x1, x_t0
stp x0, x1, [x10], #16
ldp x4, x5, [x2], #16
add x4, x4, x_t0
add x5, x5, x_t0
stp x4, x5, [x10], #16
ldp x6, x7, [x2], #16
add x6, x6, x_t0
add x7, x7, x_t0
stp x6, x7, [x10], #16
ldp x8, x9, [x2], #16
add x8, x8, x_t0
add x9, x9, x_t0
stp x8, x9, [x10], #16
tbnz x10, #17, .Lb2i_fl16
.Lb2i_fl16_ret:
subs x_cnt, x_cnt, #128
b.hs .Lb2_id16
```
```asm
; kernel: rev_b2_emit_id_bin8421 items=1 charged=37.0 key=c_b2_emit_id_bin8421
.Lb2i_fix16:
adds x_cnt, x_cnt, #128
b.eq .Lb2i_emit_done
tbz x_cnt, #6, .Lb2i_b4
ldp x0, x1, [x2], #16
add x0, x0, x_t0
add x1, x1, x_t0
stp x0, x1, [x10], #16
ldp x4, x5, [x2], #16
add x4, x4, x_t0
add x5, x5, x_t0
stp x4, x5, [x10], #16
ldp x6, x7, [x2], #16
add x6, x6, x_t0
add x7, x7, x_t0
stp x6, x7, [x10], #16
ldp x8, x9, [x2], #16
add x8, x8, x_t0
add x9, x9, x_t0
stp x8, x9, [x10], #16
.Lb2i_b4:
tbz x_cnt, #5, .Lb2i_b2
ldp x0, x1, [x2], #16
add x0, x0, x_t0
add x1, x1, x_t0
stp x0, x1, [x10], #16
ldp x4, x5, [x2], #16
add x4, x4, x_t0
add x5, x5, x_t0
stp x4, x5, [x10], #16
.Lb2i_b2:
tbz x_cnt, #4, .Lb2i_b1
ldp x0, x1, [x2], #16
add x0, x0, x_t0
add x1, x1, x_t0
stp x0, x1, [x10], #16
.Lb2i_b1:
tbz x_cnt, #3, .Lb2i_emit_done
ldr x0, [x2], #8
add x0, x0, x_t0
str x0, [x10], #8
.Lb2i_emit_done:
```
```asm
; kernel: rev_b2_emit_c123_pre16 items=1 charged=2.0 key=c_b2_emit_c123_pre16
subs x_cnt, x_cnt, #128
b.lo .Lb2c_fix16
```
```asm
; kernel: rev_b2_emit_c123_u16 items=16 charged=3.20 key=c_b2_emit_c123_u16
.Lb2_c123_16:
ldp x0, x1, [x2], #16
add x0, x0, x_t0
add x1, x1, x_t0
and x0, x0, #0xfbffffffffffffff
and x1, x1, #0xfbffffffffffffff
stp x0, x1, [x10], #16
ldp x4, x5, [x2], #16
add x4, x4, x_t0
add x5, x5, x_t0
and x4, x4, #0xfbffffffffffffff
and x5, x5, #0xfbffffffffffffff
stp x4, x5, [x10], #16
ldp x6, x7, [x2], #16
add x6, x6, x_t0
add x7, x7, x_t0
and x6, x6, #0xfbffffffffffffff
and x7, x7, #0xfbffffffffffffff
stp x6, x7, [x10], #16
ldp x8, x9, [x2], #16
add x8, x8, x_t0
add x9, x9, x_t0
and x8, x8, #0xfbffffffffffffff
and x9, x9, #0xfbffffffffffffff
stp x8, x9, [x10], #16
ldp x0, x1, [x2], #16
add x0, x0, x_t0
add x1, x1, x_t0
and x0, x0, #0xfbffffffffffffff
and x1, x1, #0xfbffffffffffffff
stp x0, x1, [x10], #16
ldp x4, x5, [x2], #16
add x4, x4, x_t0
add x5, x5, x_t0
and x4, x4, #0xfbffffffffffffff
and x5, x5, #0xfbffffffffffffff
stp x4, x5, [x10], #16
ldp x6, x7, [x2], #16
add x6, x6, x_t0
add x7, x7, x_t0
and x6, x6, #0xfbffffffffffffff
and x7, x7, #0xfbffffffffffffff
stp x6, x7, [x10], #16
ldp x8, x9, [x2], #16
add x8, x8, x_t0
add x9, x9, x_t0
and x8, x8, #0xfbffffffffffffff
and x9, x9, #0xfbffffffffffffff
stp x8, x9, [x10], #16
tbnz x10, #17, .Lb2c_fl16
.Lb2c_fl16_ret:
subs x_cnt, x_cnt, #128
b.hs .Lb2_c123_16
```
```asm
; kernel: rev_b2_emit_c123_bin8421 items=1 charged=52.0 key=c_b2_emit_c123_bin8421
.Lb2c_fix16:
adds x_cnt, x_cnt, #128
b.eq .Lb2c_emit_done
tbz x_cnt, #6, .Lb2c_b4
ldp x0, x1, [x2], #16
add x0, x0, x_t0
add x1, x1, x_t0
and x0, x0, #0xfbffffffffffffff
and x1, x1, #0xfbffffffffffffff
stp x0, x1, [x10], #16
ldp x4, x5, [x2], #16
add x4, x4, x_t0
add x5, x5, x_t0
and x4, x4, #0xfbffffffffffffff
and x5, x5, #0xfbffffffffffffff
stp x4, x5, [x10], #16
ldp x6, x7, [x2], #16
add x6, x6, x_t0
add x7, x7, x_t0
and x6, x6, #0xfbffffffffffffff
and x7, x7, #0xfbffffffffffffff
stp x6, x7, [x10], #16
ldp x8, x9, [x2], #16
add x8, x8, x_t0
add x9, x9, x_t0
and x8, x8, #0xfbffffffffffffff
and x9, x9, #0xfbffffffffffffff
stp x8, x9, [x10], #16
.Lb2c_b4:
tbz x_cnt, #5, .Lb2c_b2
ldp x0, x1, [x2], #16
add x0, x0, x_t0
add x1, x1, x_t0
and x0, x0, #0xfbffffffffffffff
and x1, x1, #0xfbffffffffffffff
stp x0, x1, [x10], #16
ldp x4, x5, [x2], #16
add x4, x4, x_t0
add x5, x5, x_t0
and x4, x4, #0xfbffffffffffffff
and x5, x5, #0xfbffffffffffffff
stp x4, x5, [x10], #16
.Lb2c_b2:
tbz x_cnt, #4, .Lb2c_b1
ldp x0, x1, [x2], #16
add x0, x0, x_t0
add x1, x1, x_t0
and x0, x0, #0xfbffffffffffffff
and x1, x1, #0xfbffffffffffffff
stp x0, x1, [x10], #16
.Lb2c_b1:
tbz x_cnt, #3, .Lb2c_emit_done
ldr x0, [x2], #8
add x0, x0, x_t0
and x0, x0, #0xfbffffffffffffff
str x0, [x10], #8
.Lb2c_emit_done:
```
```asm
; kernel: rev_w8_probe_fast items=1 charged=13.0 key=c_tile_hdr_w8_probe
cbz x_lb, .Lw8_done
sub x5, x_p, x_k0
cmp x5, x_lb
csel x5, x5, x_lb, lo
add x6, x_k0, x5
add x6, x6, #7
lsr x6, x6, #3
add x_oe, x_off_base, x6, lsl #3
lsr x21, x_k0, #3
add x_off, x_off_base, x21, lsl #3
sub x0, x_col0, x_k0
lsl x1, x0, #59
orr x_t0, x1, x_crot
```
```asm
; kernel: rev_b2_w8_wrap items=1 charged=6.0 key=c_b2_w8_wrap
cbnz x_col0, .Lw8_r2_pre
cbz x1, .Lw8_pure_align
sub x_tx, x_tx_base, #8
.Lw8_aligned:
sub x7, x_oe, x_off
lsr x21, x7, #5
cbz x21, .Lw8_tail_slab
```
```asm
; kernel: rev_b2_w8_slab_hdr items=1 charged=16.0 key=c_sb_hdr_w8
.Lw8_next_slab:
ldp x2, x3, [x_off]
ldr x8, [x_off, #32]
add x_off, x_off, #32
ldp x11, x10, [x_tx]
tbnz x10, #17, .Lw8_flush_x10
.Lw8_chk_x11:
tbnz x11, #17, .Lw8_flush_x11
.Lw8_do_emit:
subs x_cnt, x3, x2
b.eq .Lw8_int
.Lw8_int:
subs x_cnt, x8, x3
b.eq .Lw8_step
.Lw8_step:
stp x11, x10, [x_tx]
add x_tx, x_tx, #8
subs x21, x21, #1
b.ne .Lw8_next_slab
```
```asm
; kernel: rev_b2_w8_tail_slab items=1 charged=15.0 key=c_b2_w8_tail
.Lw8_tail_slab:
cmp x_off, x_oe
b.hs .Lw8_done
ldp x2, x3, [x_off]
ldr x8, [x_oe]
ldp x11, x10, [x_tx]
tbnz x10, #17, .Lw8_flush_t10
.Lw8_tchk_x11:
tbnz x11, #17, .Lw8_flush_t11
.Lw8_tdo_emit:
subs x_cnt, x3, x2
b.eq .Lw8_tint
.Lw8_tint:
subs x_cnt, x8, x3
b.eq .Lw8_tstep
.Lw8_tstep:
stp x11, x10, [x_tx]
.Lw8_done:
```
```asm
; kernel: rev_b2_w8_prefix_pure items=1 charged=63.0 key=c_b2_w8_prefix_pure
.Lw8_r2_pre:
sub x2, xzr, x0
lsr x2, x2, #3
sub x2, x2, x21
and x2, x2, #3
cbz x2, .Lw8_r2_settx
add x_on, x_off, x2, lsl #3
cmp x_on, x_oe
csel x_on, x_oe, x_on, hi
add x3, x_col0, x21, lsl #3
sub x3, x3, x_k0
asr x3, x3, #5
add x_tx, x_tx_base, x3, lsl #3
add x21, x21, x2
ldr x2, [x_off]
ldr x3, [x_on]
mov x_off, x_on
subs x_cnt, x3, x2
b.eq .Lw8_r2_settx
ldr x10, [x_tx]
tbnz x10, #17, .Lw8_flush_p10
.Lw8_pre_emit:
str x10, [x_tx]
.Lw8_r2_settx:
cmp x_off, x_oe
b.hs .Lw8_done
lsr x1, x_t0, #59
cbz x1, .Lw8_pure_align
add x2, x_col0, x21, lsl #3
sub x2, x2, x_k0
sub x2, x2, #1
asr x2, x2, #5
add x_tx, x_tx_base, x2, lsl #3
b .Lw8_aligned
.Lw8_pure_align:
add x2, x_col0, x21, lsl #3
sub x2, x2, x_k0
asr x2, x2, #5
add x_tx, x_tx_base, x2, lsl #3
sub x7, x_oe, x_off
lsr x21, x7, #5
cbz x21, .Lw8_pa_tail
.Lw8_pa_lp:
ldr x2, [x_off]
ldr x3, [x_off, #32]
add x_off, x_off, #32
subs x_cnt, x3, x2
b.eq .Lw8_pa_step
ldr x10, [x_tx]
tbnz x10, #17, .Lw8_flush_pa10
.Lw8_pa_emit:
str x10, [x_tx]
.Lw8_pa_step:
add x_tx, x_tx, #8
subs x21, x21, #1
b.ne .Lw8_pa_lp
.Lw8_pa_tail:
cmp x_off, x_oe
b.hs .Lw8_done
ldr x2, [x_off]
ldr x3, [x_oe]
subs x_cnt, x3, x2
b.eq .Lw8_done
ldr x10, [x_tx]
tbnz x10, #17, .Lw8_flush_pat10
.Lw8_pat_emit:
str x10, [x_tx]
b .Lw8_done
```
```asm
; kernel: rev_b2_emit_split_id_pre4 items=1 charged=2.0 key=c_b2_split_id_pre4
subs x_cnt, x_cnt, #32
b.lo .Lb2spi_fix4
```
```asm
; kernel: rev_b2_emit_split_id_u4 items=4 charged=6.5 key=c_b2_split_id_u4
.Lb2sp_id4:
ldp x0, x1, [x2], #16
adds x0, x0, x_t0
b.hs .Lspi0
str x0, [x11], #8
b .Lspi0_n
.Lspi0:
str x0, [x10], #8
.Lspi0_n:
adds x1, x1, x_t0
b.hs .Lspi1
str x1, [x11], #8
b .Lspi1_n
.Lspi1:
str x1, [x10], #8
.Lspi1_n:
ldp x4, x5, [x2], #16
adds x4, x4, x_t0
b.hs .Lspi2
str x4, [x11], #8
b .Lspi2_n
.Lspi2:
str x4, [x10], #8
.Lspi2_n:
adds x5, x5, x_t0
b.hs .Lspi3
str x5, [x11], #8
b .Lspi3_n
.Lspi3:
str x5, [x10], #8
.Lspi3_n:
tbnz x10, #17, .Lspi_fl10
.Lspi_fl10_r:
tbnz x11, #17, .Lspi_fl11
.Lspi_fl11_r:
subs x_cnt, x_cnt, #32
b.hs .Lb2sp_id4
```
```asm
; kernel: rev_b2_emit_split_id_bin21 items=1 charged=21.0 key=c_b2_split_id_bin21
.Lb2spi_fix4:
adds x_cnt, x_cnt, #32
b.eq .Lb2spi_done
tbz x_cnt, #4, .Lspi_b1
ldp x0, x1, [x2], #16
adds x0, x0, x_t0
b.hs .Lspi_t0
str x0, [x11], #8
b .Lspi_t0n
.Lspi_t0:
str x0, [x10], #8
.Lspi_t0n:
adds x1, x1, x_t0
b.hs .Lspi_t1
str x1, [x11], #8
b .Lspi_t1n
.Lspi_t1:
str x1, [x10], #8
.Lspi_t1n:
.Lspi_b1:
tbz x_cnt, #3, .Lb2spi_done
ldr x0, [x2], #8
adds x0, x0, x_t0
b.hs .Lspi_t2
str x0, [x11], #8
b .Lb2spi_done
.Lspi_t2:
str x0, [x10], #8
.Lb2spi_done:
```
```asm
; kernel: rev_b2_emit_split_c123_pre4 items=1 charged=2.0 key=c_b2_split_c123_pre4
subs x_cnt, x_cnt, #32
b.lo .Lb2spc_fix4
```
```asm
; kernel: rev_b2_emit_split_c123_u4 items=4 charged=7.5 key=c_b2_split_c123_u4
.Lb2sp_c4:
ldp x0, x1, [x2], #16
adds x0, x0, x_t0
and x0, x0, #0xfbffffffffffffff
b.hs .Lspc0
str x0, [x11], #8
b .Lspc0_n
.Lspc0:
str x0, [x10], #8
.Lspc0_n:
adds x1, x1, x_t0
and x1, x1, #0xfbffffffffffffff
b.hs .Lspc1
str x1, [x11], #8
b .Lspc1_n
.Lspc1:
str x1, [x10], #8
.Lspc1_n:
ldp x4, x5, [x2], #16
adds x4, x4, x_t0
and x4, x4, #0xfbffffffffffffff
b.hs .Lspc2
str x4, [x11], #8
b .Lspc2_n
.Lspc2:
str x4, [x10], #8
.Lspc2_n:
adds x5, x5, x_t0
and x5, x5, #0xfbffffffffffffff
b.hs .Lspc3
str x5, [x11], #8
b .Lspc3_n
.Lspc3:
str x5, [x10], #8
.Lspc3_n:
tbnz x10, #17, .Lspc_fl10
.Lspc_fl10_r:
tbnz x11, #17, .Lspc_fl11
.Lspc_fl11_r:
subs x_cnt, x_cnt, #32
b.hs .Lb2sp_c4
```
```asm
; kernel: rev_b2_emit_split_c123_bin21 items=1 charged=24.0 key=c_b2_split_c123_bin21
.Lb2spc_fix4:
adds x_cnt, x_cnt, #32
b.eq .Lb2spc_done
tbz x_cnt, #4, .Lspc_b1
ldp x0, x1, [x2], #16
adds x0, x0, x_t0
and x0, x0, #0xfbffffffffffffff
b.hs .Lspc_t0
str x0, [x11], #8
b .Lspc_t0n
.Lspc_t0:
str x0, [x10], #8
.Lspc_t0n:
adds x1, x1, x_t0
and x1, x1, #0xfbffffffffffffff
b.hs .Lspc_t1
str x1, [x11], #8
b .Lspc_t1n
.Lspc_t1:
str x1, [x10], #8
.Lspc_t1n:
.Lspc_b1:
tbz x_cnt, #3, .Lb2spc_done
ldr x0, [x2], #8
adds x0, x0, x_t0
and x0, x0, #0xfbffffffffffffff
b.hs .Lspc_t2
str x0, [x11], #8
b .Lb2spc_done
.Lspc_t2:
str x0, [x10], #8
.Lb2spc_done:
```
```asm
; kernel: rev_sb_probe_fast items=1 charged=13.0 key=c_tile_hdr_probe
cbz x_lb, .Lsd1_done
lsr x4, x_k0, #5
and x0, x_k0, #31
sub x0, x_col0, x0
asr x1, x0, #5
add x_tx, x_tx_base, x1, lsl #3
lsl x0, x0, #59
orr x_t0, x0, x_crot
sub x5, x_p, x_k0
cmp x5, x_lb
csel x5, x5, x_lb, lo
add x6, x_k0, x5
add x_slot, x_slot_base, x4, lsl #3
```
```asm
; kernel: rev_b2_sb_wrap items=1 charged=5.0 key=c_b2_sb_wrap
sub x6, x6, #1
lsr x6, x6, #5
sub x21, x6, x4
subs x21, x21, #1
b.lo .Lsd1_tail1
```
**Direct 1-Slot Sparse Band-2 (inactive at `p_g = [61.3, 61.3] == p_dir`; preserved ASM blocks below):** Overflow heads store `(1 << 58) | node_idx` decoded via `add x4, x_ovf_adj, x1, lsl #4`; `rev_b2_sieve_direct1_{u2,hit2,tail1}` (`3.5 + 13.0*p_ne + 11.0*ovf_m + 1.54*lam`) remain unused at runtime.

```asm
; kernel: rev_b2_sieve_direct1_u2 items=2 charged=3.5 key=c_b2_dir_empty2
.Lsd1_u2:
ldp x1, x2, [x_slot], #16
and x3, x1, x2
cmn x3, #1
b.ne .Lsd1_hit2
.Lsd1_next2:
add x_tx, x_tx, #16
subs x21, x21, #2
b.hs .Lsd1_u2
```
```asm
; kernel: rev_b2_sieve_direct1_tail1 items=1 charged=57.0 key=c_b2_dir_tail1
.Lsd1_tail1:
adds x21, x21, #2
cbz x21, .Lsd1_done
ldr x1, [x_slot]
cmn x1, #1
b.eq .Lsd1_done
tbnz x1, #58, .Lsd1_ovf_t
adds x1, x1, x_t0
cset x6, hs
and x1, x1, #0xfbffffffffffffff
ldr x7, [x_tx, x6, lsl #3]
str x1, [x7], #8
str x7, [x_tx, x6, lsl #3]
tbnz x7, #17, .Lsd1_flt_s
b .Lsd1_done
.Lsd1_flt_s:
and x_rx, x7, #0xfffffffffff80000
sub x_fcnt, x7, x_rx
str x_rx, [x_tx, x6, lsl #3]
b .Lsd1_done
.Lsd1_ovf_t:
ldp x10, x11, [x_tx]
.Lsd1_ovf_tlp:
add x4, x_ovf_adj, x1, lsl #4
ldp x5, x1, [x4]
adds x5, x5, x_t0
and x5, x5, #0xfbffffffffffffff
b.hs .Lsd1_ovf_thi
str x5, [x10], #8
tbnz x10, #17, .Lsd1_flt_lo
b .Lsd1_ovf_tc
.Lsd1_ovf_thi:
str x5, [x11], #8
tbnz x11, #17, .Lsd1_flt_hi
.Lsd1_ovf_tc:
tbnz x1, #58, .Lsd1_ovf_tlp
adds x1, x1, x_t0
and x1, x1, #0xfbffffffffffffff
b.hs .Lsd1_ovf_t2hi
str x1, [x10], #8
tbnz x10, #17, .Lsd1_flt_tlo
b .Lsd1_ovf_tend
.Lsd1_ovf_t2hi:
str x1, [x11], #8
tbnz x11, #17, .Lsd1_flt_thi
.Lsd1_ovf_tend:
stp x10, x11, [x_tx]
b .Lsd1_done
.Lsd1_flt_lo:
and x_rx, x10, #0xfffffffffff80000
sub x_fcnt, x10, x_rx
mov x10, x_rx
b .Lsd1_ovf_tc
.Lsd1_flt_hi:
and x_rx, x11, #0xfffffffffff80000
sub x_fcnt, x11, x_rx
mov x11, x_rx
b .Lsd1_ovf_tc
.Lsd1_flt_tlo:
and x_rx, x10, #0xfffffffffff80000
sub x_fcnt, x10, x_rx
mov x10, x_rx
b .Lsd1_ovf_tend
.Lsd1_flt_thi:
and x_rx, x11, #0xfffffffffff80000
sub x_fcnt, x11, x_rx
mov x11, x_rx
b .Lsd1_ovf_tend
.Lsd1_done:
ret
```
```asm
; kernel: rev_b2_sieve_direct1_hit2 items=1 charged=130.0 key=c_b2_dir_hit2
.Lsd1_hit2:
cmn x1, #1
b.eq .Lsd1_b1
tbnz x1, #58, .Lsd1_ovf0
adds x1, x1, x_t0
cset x6, hs
and x1, x1, #0xfbffffffffffffff
ldr x7, [x_tx, x6, lsl #3]
str x1, [x7], #8
str x7, [x_tx, x6, lsl #3]
tbnz x7, #17, .Lsd1_fl0
.Lsd1_b1:
cmn x2, #1
b.eq .Lsd1_next2
tbnz x2, #58, .Lsd1_ovf1
adds x2, x2, x_t0
csinc x6, x_one, x_one, lo
and x2, x2, #0xfbffffffffffffff
ldr x7, [x_tx, x6, lsl #3]
str x2, [x7], #8
str x7, [x_tx, x6, lsl #3]
tbnz x7, #17, .Lsd1_fl1
b .Lsd1_next2
.Lsd1_fl0:
and x_rx, x7, #0xfffffffffff80000
sub x_fcnt, x7, x_rx
str x_rx, [x_tx, x6, lsl #3]
b .Lsd1_b1
.Lsd1_fl1:
and x_rx, x7, #0xfffffffffff80000
sub x_fcnt, x7, x_rx
str x_rx, [x_tx, x6, lsl #3]
b .Lsd1_next2
.Lsd1_ovf0:
ldp x10, x11, [x_tx]
.Lsd1_ovf0_lp:
add x4, x_ovf_adj, x1, lsl #4
ldp x5, x1, [x4]
adds x5, x5, x_t0
and x5, x5, #0xfbffffffffffffff
b.hs .Lsd1_ovf0_hi
str x5, [x10], #8
tbnz x10, #17, .Lsd1_fl0_lo
b .Lsd1_ovf0_c
.Lsd1_ovf0_hi:
str x5, [x11], #8
tbnz x11, #17, .Lsd1_fl0_hi
.Lsd1_ovf0_c:
tbnz x1, #58, .Lsd1_ovf0_lp
adds x1, x1, x_t0
and x1, x1, #0xfbffffffffffffff
b.hs .Lsd1_ovf0_thi
str x1, [x10], #8
tbnz x10, #17, .Lsd1_fl0_tlo
b .Lsd1_ovf0_end
.Lsd1_ovf0_thi:
str x1, [x11], #8
tbnz x11, #17, .Lsd1_fl0_thi
.Lsd1_ovf0_end:
stp x10, x11, [x_tx]
b .Lsd1_b1
.Lsd1_fl0_lo:
and x_rx, x10, #0xfffffffffff80000
sub x_fcnt, x10, x_rx
mov x10, x_rx
b .Lsd1_ovf0_c
.Lsd1_fl0_hi:
and x_rx, x11, #0xfffffffffff80000
sub x_fcnt, x11, x_rx
mov x11, x_rx
b .Lsd1_ovf0_c
.Lsd1_fl0_tlo:
and x_rx, x10, #0xfffffffffff80000
sub x_fcnt, x10, x_rx
mov x10, x_rx
b .Lsd1_ovf0_end
.Lsd1_fl0_thi:
and x_rx, x11, #0xfffffffffff80000
sub x_fcnt, x11, x_rx
mov x11, x_rx
b .Lsd1_ovf0_end
.Lsd1_ovf1:
ldp x10, x11, [x_tx, #8]
.Lsd1_ovf1_lp:
add x4, x_ovf_adj, x2, lsl #4
ldp x5, x2, [x4]
adds x5, x5, x_t0
and x5, x5, #0xfbffffffffffffff
b.hs .Lsd1_ovf1_hi
str x5, [x10], #8
tbnz x10, #17, .Lsd1_fl1_lo
b .Lsd1_ovf1_c
.Lsd1_ovf1_hi:
str x5, [x11], #8
tbnz x11, #17, .Lsd1_fl1_hi
.Lsd1_ovf1_c:
tbnz x2, #58, .Lsd1_ovf1_lp
adds x2, x2, x_t0
and x2, x2, #0xfbffffffffffffff
b.hs .Lsd1_ovf1_thi
str x2, [x10], #8
tbnz x10, #17, .Lsd1_fl1_tlo
b .Lsd1_ovf1_end
.Lsd1_ovf1_thi:
str x2, [x11], #8
tbnz x11, #17, .Lsd1_fl1_thi
.Lsd1_ovf1_end:
stp x10, x11, [x_tx, #8]
b .Lsd1_next2
.Lsd1_fl1_lo:
and x_rx, x10, #0xfffffffffff80000
sub x_fcnt, x10, x_rx
mov x10, x_rx
b .Lsd1_ovf1_c
.Lsd1_fl1_hi:
and x_rx, x11, #0xfffffffffff80000
sub x_fcnt, x11, x_rx
mov x11, x_rx
b .Lsd1_ovf1_c
.Lsd1_fl1_tlo:
and x_rx, x10, #0xfffffffffff80000
sub x_fcnt, x10, x_rx
mov x10, x_rx
b .Lsd1_ovf1_end
.Lsd1_fl1_thi:
and x_rx, x11, #0xfffffffffff80000
sub x_fcnt, x11, x_rx
mov x11, x_rx
b .Lsd1_ovf1_end
```

### 1.5 Zero-Coupled Unified `uint8_t S_tot` Slab-Local `ARMv8.7-A +ls64` 2x/4x Cold-Path 2D NP Scan (`34/1024 + 54/256 + 30/512 + pad + wrap + cold = 0.33891 <= 0.3395 = c_scan_zero`)

Because `S_tot[0..31]` unifies `S_b1 + S_b2` into a single `8.000 EiB` array and is unconditionally zeroed at the end of BOTH Pass 1 (`g`) and Pass 2 (`f`), there is ZERO cross-chord coupling even when adjacent chord lengths `n_act(ci)` differ. Before Pass 1 (`g`), `rev_init_bias_u8_1024` (`34`-op loop + `ret` = `35` static ops, `34/1024 = 0.033203` Ir/cell, `x28 % 1024 == 0`) fills active columns of `S_tot` with `broadcast(bias_g(b, c))` in `x20..x27` (and is reused with `x20..x27 = 0` to clear `<= 7` overhang cols after Pass 1 at `(7/92.21)*(34/1024) = 0.00252` Ir/cell). Pass 1 (`rev_scan_zero_wrap` + `rev_scan_g_u8_tot_256`, `54`-op loop + `ret` = `55` static ops, `54/256 = 0.210938` Ir/cell, `x20..x27 = 0`) loads `S_tot` via `LD64B`, zeroes `S_tot` via `ST64B x20, [x16]`, and tests bit 7 via the 7-`orr` tree, jumping on hit to unchanged `rev_scan_g_cold_128` (`129` static ops, `<= 23/blk64 + 16/hit`). Pass 2 (`rev_scan_f_u8_tot_512`, `30`-op loop + `ret` = `31` static ops, `30/512 = 0.058594` Ir/cell, `x0..x7 = 0`) checks `M_g`, runs simplified `rev_scan_f_cold_128` (`34` static ops, `<= 6/blk128 + 13/hit`, reading ONLY `S_tot` and requiring no `x13..x15` zero-restore), and zeroes `S_tot` via `ST64B x0, [x21]`. Total scan rate `34/1024 + 54/256 + 30/512 + (7/lb_live)*(34/1024) + 2/lb_live + cold = 0.33891 <= 0.3395 = c_scan_zero` (verified bit-exact verbatim with ZERO synthetic `ret` injection in `verify_scan_asm_live`).

```asm
; kernel: rev_init_bias_u8_1024 items=1024 charged=0.035 key=c_init_bias_raw
.Linit_1024:
st64b x20, [x16]
add x16, x16, #64
st64b x20, [x16]
add x16, x16, #64
st64b x20, [x16]
add x16, x16, #64
st64b x20, [x16]
add x16, x16, #64
st64b x20, [x16]
add x16, x16, #64
st64b x20, [x16]
add x16, x16, #64
st64b x20, [x16]
add x16, x16, #64
st64b x20, [x16]
add x16, x16, #64
st64b x20, [x16]
add x16, x16, #64
st64b x20, [x16]
add x16, x16, #64
st64b x20, [x16]
add x16, x16, #64
st64b x20, [x16]
add x16, x16, #64
st64b x20, [x16]
add x16, x16, #64
st64b x20, [x16]
add x16, x16, #64
st64b x20, [x16]
add x16, x16, #64
st64b x20, [x16]
add x16, x16, #64
subs x28, x28, #1024
b.ne .Linit_1024
ret
```
```asm
; kernel: rev_scan_zero_wrap items=1 charged=4.0 key=c_scan_zero_wrap
cbz x12, .Lsg_exit
mov x28, x12
b .Lsg_loop256
.Lsg_exit:
ret
```
```asm
; kernel: rev_scan_g_u8_tot_256 items=256 charged=0.215 key=c_scan_g_raw
.Lsg_loop256:
ld64b x0, [x16]
st64b x20, [x16]
add x16, x16, #64
orr x8, x0, x1
orr x10, x2, x3
orr x8, x8, x10
orr x9, x4, x5
orr x10, x6, x7
orr x9, x9, x10
orr x10, x8, x9
tst x10, #0x8080808080808080
b.ne .Lhit64_g
str xzr, [x19], #8
.Lsg_nxt0:
ld64b x0, [x16]
st64b x20, [x16]
add x16, x16, #64
orr x8, x0, x1
orr x10, x2, x3
orr x8, x8, x10
orr x9, x4, x5
orr x10, x6, x7
orr x9, x9, x10
orr x10, x8, x9
tst x10, #0x8080808080808080
b.ne .Lhit64_g
str xzr, [x19], #8
.Lsg_nxt1:
ld64b x0, [x16]
st64b x20, [x16]
add x16, x16, #64
orr x8, x0, x1
orr x10, x2, x3
orr x8, x8, x10
orr x9, x4, x5
orr x10, x6, x7
orr x9, x9, x10
orr x10, x8, x9
tst x10, #0x8080808080808080
b.ne .Lhit64_g
str xzr, [x19], #8
.Lsg_nxt2:
ld64b x0, [x16]
st64b x20, [x16]
add x16, x16, #64
orr x8, x0, x1
orr x10, x2, x3
orr x8, x8, x10
orr x9, x4, x5
orr x10, x6, x7
orr x9, x9, x10
orr x10, x8, x9
tst x10, #0x8080808080808080
b.ne .Lhit64_g
str xzr, [x19], #8
.Lsg_nxt3:
subs x28, x28, #256
b.ne .Lsg_loop256
ret
```
```asm
; kernel: rev_scan_g_cold_128 items=1 charged=129.0 key=c_scan_g_cold_static
.Lhit64_g:
mov x10, x8
mov x11, x9
mov x8, #0
ldp x13, x14, [sp]
mov x15, #0x8000000000000000
tst x11, #0x8080808080808080
b.eq .Lhg_q0
str x10, [sp, #16]
and x10, x7, #0x8080808080808080
cbz x10, .Lhg_w6
.Lhg_b7:
clz x11, x10
lsl x12, x7, x11
lsr x12, x12, #56
sub w12, w12, w14
strb w12, [x13], #1
lsr x12, x15, x11
bic x10, x10, x12
lsr x11, x11, #3
lsr x12, x15, x11
orr x8, x8, x12
cbnz x10, .Lhg_b7
.Lhg_w6:
and x10, x6, #0x8080808080808080
cbz x10, .Lhg_w5
.Lhg_b6:
clz x11, x10
lsl x12, x6, x11
lsr x12, x12, #56
sub w12, w12, w14
strb w12, [x13], #1
lsr x12, x15, x11
bic x10, x10, x12
lsr x11, x11, #3
add x11, x11, #8
lsr x12, x15, x11
orr x8, x8, x12
cbnz x10, .Lhg_b6
.Lhg_w5:
and x10, x5, #0x8080808080808080
cbz x10, .Lhg_w4
.Lhg_b5:
clz x11, x10
lsl x12, x5, x11
lsr x12, x12, #56
sub w12, w12, w14
strb w12, [x13], #1
lsr x12, x15, x11
bic x10, x10, x12
lsr x11, x11, #3
add x11, x11, #16
lsr x12, x15, x11
orr x8, x8, x12
cbnz x10, .Lhg_b5
.Lhg_w4:
and x10, x4, #0x8080808080808080
cbz x10, .Lhg_q0_ld
.Lhg_b4:
clz x11, x10
lsl x12, x4, x11
lsr x12, x12, #56
sub w12, w12, w14
strb w12, [x13], #1
lsr x12, x15, x11
bic x10, x10, x12
lsr x11, x11, #3
add x11, x11, #24
lsr x12, x15, x11
orr x8, x8, x12
cbnz x10, .Lhg_b4
.Lhg_q0_ld:
ldr x10, [sp, #16]
.Lhg_q0:
tst x10, #0x8080808080808080
b.eq .Lhg_done
and x10, x3, #0x8080808080808080
cbz x10, .Lhg_w2
.Lhg_b3:
clz x11, x10
lsl x12, x3, x11
lsr x12, x12, #56
sub w12, w12, w14
strb w12, [x13], #1
lsr x12, x15, x11
bic x10, x10, x12
lsr x11, x11, #3
add x11, x11, #32
lsr x12, x15, x11
orr x8, x8, x12
cbnz x10, .Lhg_b3
.Lhg_w2:
and x10, x2, #0x8080808080808080
cbz x10, .Lhg_w1
.Lhg_b2:
clz x11, x10
lsl x12, x2, x11
lsr x12, x12, #56
sub w12, w12, w14
strb w12, [x13], #1
lsr x12, x15, x11
bic x10, x10, x12
lsr x11, x11, #3
add x11, x11, #40
lsr x12, x15, x11
orr x8, x8, x12
cbnz x10, .Lhg_b2
.Lhg_w1:
and x10, x1, #0x8080808080808080
cbz x10, .Lhg_w0
.Lhg_b1:
clz x11, x10
lsl x12, x1, x11
lsr x12, x12, #56
sub w12, w12, w14
strb w12, [x13], #1
lsr x12, x15, x11
bic x10, x10, x12
lsr x11, x11, #3
add x11, x11, #48
lsr x12, x15, x11
orr x8, x8, x12
cbnz x10, .Lhg_b1
.Lhg_w0:
and x10, x0, #0x8080808080808080
cbz x10, .Lhg_done
.Lhg_b0:
clz x11, x10
lsl x12, x0, x11
lsr x12, x12, #56
sub w12, w12, w14
strb w12, [x13], #1
lsr x12, x15, x11
bic x10, x10, x12
lsr x11, x11, #3
add x11, x11, #56
lsr x12, x15, x11
orr x8, x8, x12
cbnz x10, .Lhg_b0
.Lhg_done:
str x13, [sp]
str x8, [x19], #8
tbnz x19, #4, .Lhg_r12
tbnz x19, #3, .Lsg_nxt0
b .Lsg_nxt3
.Lhg_r12:
tbnz x19, #3, .Lsg_nxt2
b .Lsg_nxt1
```
```asm
; kernel: rev_scan_f_u8_tot_512 items=512 charged=0.062 key=c_scan_f_raw
.Lsf_loop512:
ldp x16, x17, [x23], #16
orr x19, x16, x17
cbnz x19, .Lhit128_f
.Lsf_ref0:
st64b x0, [x21]
add x21, x21, #64
st64b x0, [x21]
add x21, x21, #64
ldp x16, x17, [x23], #16
orr x19, x16, x17
cbnz x19, .Lhit128_f
.Lsf_ref1:
st64b x0, [x21]
add x21, x21, #64
st64b x0, [x21]
add x21, x21, #64
ldp x16, x17, [x23], #16
orr x19, x16, x17
cbnz x19, .Lhit128_f
.Lsf_ref2:
st64b x0, [x21]
add x21, x21, #64
st64b x0, [x21]
add x21, x21, #64
ldp x16, x17, [x23], #16
orr x19, x16, x17
cbnz x19, .Lhit128_f
.Lsf_ref3:
st64b x0, [x21]
add x21, x21, #64
st64b x0, [x21]
add x21, x21, #64
subs x26, x26, #512
b.ne .Lsf_loop512
ret
```
```asm
; kernel: rev_scan_f_cold_128 items=1 charged=34.0 key=c_scan_f_cold_static
.Lhit128_f:
sub x13, x21, x20
cbz x16, .Lhf_hi
.Lhf_lo_lp:
clz x19, x16
lsr x15, x28, x19
bic x16, x16, x15
mov x15, #63
sub x15, x15, x19
ldrb w19, [x21, x15]
ldrb w14, [x24], #1
add w19, w19, w14
cmp w19, w27
b.lo .Lhf_lo_sk
add x15, x13, x15
str x15, [x25], #8
.Lhf_lo_sk:
cbnz x16, .Lhf_lo_lp
.Lhf_hi:
cbz x17, .Lhf_done
.Lhf_hi_lp:
clz x19, x17
lsr x15, x28, x19
bic x17, x17, x15
mov x15, #127
sub x15, x15, x19
ldrb w19, [x21, x15]
ldrb w14, [x24], #1
add w19, w19, w14
cmp w19, w27
b.lo .Lhf_hi_sk
add x15, x13, x15
str x15, [x25], #8
.Lhf_hi_sk:
cbnz x17, .Lhf_hi_lp
.Lhf_done:
tbnz x23, #5, .Lhf_r12
tbnz x23, #4, .Lsf_ref0
b .Lsf_ref3
.Lhf_r12:
tbnz x23, #4, .Lsf_ref2
b .Lsf_ref1
```

*(Section 1.7 table-build kernels and Sections 2–5 Montgomery CIOS, NTT/Lehmer, `Z[zeta_12]` Block Wiedemann SpMV, and Descent kernels are in `KERNELS_LA.md`; `audit_cm.py` concatenates `KERNELS.md` + `KERNELS_LA.md` and verifies all 82 ASM blocks.)*
