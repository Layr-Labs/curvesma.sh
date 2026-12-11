# Kernels (Raw-Opcode-Verified Scalar ARMv8.7-A `+ls64` with Disclosed `FEAT_LSE STADDB`/`STADD` & `FEAT_LS64 LD64B`/`ST64B`: `Arch4-K2-Lq075-ColdNP2D-NoDir1-Rot550-2D56bNTT3-2StageF-ZeroECM-M7-W1W8-Bit57-U8Fused-LS64Scan-SS49NTT3-Hex6`)

All hot-loop kernels use pure-scalar general-purpose-register ARMv8.7-A `+ls64` integer instructions (`-march=armv8.7-a+ls64 -mgeneral-regs-only`, `simd=0`, zero NEON/SVE, zero `DC ZVA`, zero `fp64`, zero `x18`, zero `x29`, zero `bl`/`blr`; all kernels are inline macros or leaf routines returning via `ret`), plus **four disclosed scalar atomic integer instructions** (`FEAT_LSE` `STADDB`/`STADD` and 64B-aligned `FEAT_LS64` `LD64B`/`ST64B`), each priced at `1` scalar instruction = `1 / 20,000` units under `COST_MODEL.md` (explicit exploratory-v1 ISA-extension modelling assumption):
- **`STADDB Ws, [Xn]`** (32-bit byte alias of `LDADDB Ws, WZR, [Xn]`; scalar registers; base-register `[Xn]` addressing only), used for `uint8_t` score updates on fused `S_b1` (`0.125 EiB`) and `S_b2[0..63]` (`8.000 EiB` per slab owner across `M = 7` collision-free chord slab owners) with zero wraparound (deterministically proved `<= 248 <= 255` on `g` at `4.00`b `round` with per-column odd-norm `B_{g,odd,max}(b, c)`-adaptive `T_g_lo(b, c) in [24, 115]` at `sl_g_tgt = 456.0` and `<= 240 <= 255` on `f` at `4.00`b `round` from the Vandermonde limb ceiling `log2 |N_f| <= 720`, verified live in `audit_cm.py`).
- **`STADD Xs, [Xn]`** (64-bit alias of `LDADD Xs, XZR, [Xn]`; `[Xn]` addressing only), used exclusively for in-place `uint64_t pos[1..B]` byte-count accumulation during dense table build across ALL active primes `2^{27} <= p < 2^{61.1}` (`8 * N_{a,k} < 2^{61} << 2^{64}` -> overflow mathematically impossible!). All other `FEAT_LSE` opcodes (`LDADD*`, `STADDH`, `SWP*`, `CAS*`) remain forbidden.
- **`LD64B Xt, [Xn]`** & **`ST64B Xt, [Xn]`** (ARMv8.7-A DDI 0487 `FEAT_LS64` single-copy 64-byte scalar GPR load/store of 8 consecutive GPRs `Xt..Xt+7`, even `0 <= t <= 22`, `Xn` not in `{Xt..Xt+7}`, strictly 64-byte-aligned `Xn % 64 == 0`; `ST64BV`/`ST64BV0` remain forbidden). Used on strictly `64B`-aligned regions across slab-local Stage-1 scan loops (`rev_scan_g_u8_fused_512`, `rev_scan_f_u8_512`), Band-1a `P64`-padded TX+RX (`rx_buf`, `L_1a`), Tier-2a Band-2 dual-stream `tx_bulk` emitters (`KERNELS_NTT.md`) and `tx_tbl` RX drains, replay prefix/memset (`pos[]`), `512B`-aligned 16-vec LA dense vector `X[]`, and `64B`-aligned Signed-Shoup NTT3 working arrays (`KERNELS_NTT.md`).
- **Architectural & memory-system scope (`FEAT_LS64`):** Slab-local sieving score arrays (`S_b1`, `S_b2`), the `64B`-aligned Band-1a chunk buffer `rx_buf` and `P64`-padded `L_1a` slices, `64B`-aligned Band-2 `tx_tbl[s]` and Tier-2a `tx_bulk` buffers, `64B`-aligned replay `pos[]` arrays, `512B`-aligned `16`-vec LA dense vector `X[]`, and `64B`-aligned Signed-Shoup NTT3 working/scratch arrays reside in unified ARMv8.7-A `LS64`-capable coherent / Normal Non-Cacheable memory regions supporting both `FEAT_LS64` (`LD64B`/`ST64B`, ARMv8.7-A DDI 0487) and `FEAT_LSE` (`STADDB`/`STADD`). Because `FEAT_LS64` is an optional ARMv8.7-A extension not present in baseline ARMv8.1-A / Valgrind 3.24.0 targets, pricing `LD64B`/`ST64B` at `1` architectural `Ir` per 64-byte scalar 8-GPR transfer on those `64B`-aligned regions is an explicit exploratory-v1 ISA-extension modelling assumption.

## 1. Collection Kernels (`K = 2` Equal-`V_a` Radial Shells `bp = [1, 1]` + Complex-Place `L_{3/4}(b)` Ball + `M = 7` Full-Chord Slab Owners `448` Cols + Split-`p_rot` / 2-Tier Band-2 `W_B=1`/`W_B=8` + Pre-Biased Slab-Local `ARMv8.7-A +ls64` Cold-Path 2D NP `512B` Scan)

Each shell `k in {0, 1}` owns `V_a,k = 0.4558 * 2^56 < 0.95 * 2^56` (`N_a,k = 4 * V_a,k = 2^56.866`, `stride = 56`, `bp = 1`). Under `K_{3/4}(R_{q,k})` (`R_{q,0} = 928.87`, `L_max = 368.62`, `|g_j| < 2^92.68`, `|f_j| < 2^88.36`), `M = 7` slab owners (`64` cols each, `448 > 368.62 + 7`) hold an entire chord with zero cross-column collisions (`9.125 EiB` main arrays + `<= 0.0975 EiB` model max-bin `G_val` `<= 9.223 EiB`, or `<= 13.126 EiB < 16.000 EiB` with fixed `4.000 EiB` `G_val` + `25.0 MiB` scratch; Direct-1 Tier 2c inactive at `p_g = [61.1, 61.1] == p_dir`). Band-2 `g`-primes emit via `tx_bulk`/`tx_tail` (`tx_tbl[-1..7]`) into pre-biased `S_b2[0..n_act-1]` before each slab applies Band-1a `g`-primes to zeroed `S_b1`, runs `rev_scan_g_u8_fused_512` + `.Lhit64_g` (zeroing `M_g`, `S_b1`, and `S_b2[r]`), and clears `<= 7` `g`-overhang cols (`rev_pad_zero_u8_128`); Pass 2 (`f`) runs `rev_scan_f_u8_512` + `.Lhit512_f` testing column-constant `S_f + S_g >= T_jw(b, c)` (`sl_tot = 744.0`, `delta_jw = -744` `sl_tot`-mode sentinel; column-constant `dj in [62, 80] > 0`, mean `dj = +66`), zeroing `S_b1` and pre-biasing `S_b2[r]` for the next chord, then calls `rev_pad_zero_u8_128` on newly-active columns (`bias_g_nxt`) and any remaining `<= 7` `f`-overhang columns (`0`). Sequential shells keep peak tables `2^{115.670} B < 2^{120} B` and peak 1-owner build `5.878 EiB < 16.000 EiB` (`104` verified raw-opcode scalar ARMv8.7-A `+ls64` blocks across `KERNELS.md`, `KERNELS_LA.md`, and `KERNELS_NTT.md`).

### 1.1a `rev_b2_row_k0_step4` (Band-2 4-prime orbit incremental `D_(omega, sigma)` row-step `k_0` init: `33/4 = 8.25` Ir/prime/row + `<= 0.7802` outer-chord reset <= `C_B2_ROW_K0 = 9.04` Ir/prime/row)
Because `sigma(omega) = omega`, all `4` primes in a Band-2 orbit share `p`, `pwk[0] = 1`, and `pwk[1] = w = s_0^5 mod p`. Every `(b_1..b_7)` fiber sieves ONE contiguous bounding span `[b_{0,min}, b_{0,max}]` of length `<= 370 < 449` (zero multi-component resets; interior non-convex gaps `< 0.1%` cleared by `rev_pad_zero_u8_128`, covered by `H2_ALLOW = 1.0033`). Maintaining `k_tail[0..3]` (`32 B`) computes overflow-proof `0 <= x10..x13 < x_p` in `33/4 = 8.25` Ir/prime/row (disjoint GPRs `x19..x23`, verified at `p = 2^64 - 59`) plus `<= 64/87.59 = 0.7307` outer-chord reset -> `8.9807 <= 9.04 = C_B2_ROW_K0`:
```asm
; kernel: rev_b2_row_k0_step4 items=4 charged=9.04 key=c_b2_row_k0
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
### 1.1 Band-1 Shared `k_t` Step & Pre-Based Bucket Header (`b1a_long_lk = 48.6`)
Each Band-1a prime `[2^{29}, 2^51.5)` (`f`) / `[2^27, 2^51.5)` (`g`) owns its own dedicated `P64`-padded (`64B`-aligned bucket starts) pre-based flat table with `(1 << 57) | (((m - k_c) & 3) << 55) | oid` pre-baked across all 4 Galois conjugates `k_c in {0..3}` (ZERO runtime rotation ops in `rev_b1a_apply_f_u128`, ONE contiguous `64B`-aligned slice per residue `k_t`, exact on all 4/4 conjugates!). Pre-adding `flat_buf_base` into `off_ptr[k] = flat_buf_base + 8 * prefix_sum[k]` (rounded up to `64B` boundaries, `<= 56 B` padding/bucket billed explicitly in `m1a_bld = 2.674 EiB < 16.000 EiB` and `2^{115.670} B` global storage, plus `+6` alignment ops/bucket in `build_u`) eliminates per-bank base adjustments and `lsr #3` shifts (all byte counts `x_cnt = x_end - x_p = 8 * k` remain exact multiples of 8).
```asm
; kernel: rev_b1_kt_step_shared items=1 charged=3.0 key=c_b1_kt_step
subs x1, x0, x_pms
add x2, x0, x_st
csel x0, x1, x2, hs
```
```asm
; kernel: rev_b1_bkt_hdr_cnt items=1 charged=8.0 key=c_b1_bkt_hdr_cnt
add x1, x_off, x0, lsl #3
ldp x_p, x_end, [x1]
and x2, x_p, #63
and x_p, x_p, #-64
and x_end, x_end, #-64
sub x_end, x_end, x_p
subs x_cnt, x_end, x2
b.eq .Lb1_empty
```
### 1.2 Shared `uint8_t S_b1` Band-1a (`[2^{29}, 2^51.5)` `f`, `[2^27, 2^51.5)` `g`): `LD64B`/`ST64B` `128x` TX + `LD64B`/`STADDB` `128x` RX + `adds`-Free `64-32-16-8-4-2-1` Binary Tail (`1.78125 <= 1.782` Ir/hit, Exact Worst-Case `b1a_long_lk = 48.5312 <= 48.6`)

Each Band-1a prime owns its own `P64`-padded (`64B`-aligned) flat table storing the exact pre-rotated 64-bit `uint8_t*` pointer `(1 << 57) | (((m - k_c) & 3) << 55) | oid` into `S_b1` (`1` `64B`-aligned slice per residue `k_t`). Per `<= 16 MiB` chunk the slab owner runs, with no calls, `rev_b1a_chunk_head` -> `rev_b1_stream_{u128,bin64}` (`LD64B`/`ST64B` 64B-aligned transfer from `L_1a` to this owner's `64B`-aligned `rx_buf`, `66/128 = 0.515625 <= 0.520`) -> `rev_b1a_chunk_mid` (`dmb ish`) -> `rev_b1a_apply_f_{u128,bin64}` (`16 x (LD64B + ADD + 8 STADDB) + SUBS + B.HS = 162/128 = 1.265625 <= 1.270`) -> `rev_b1a_chunk_tail` = **`1.78125 <= 1.782` Ir/hit**. After the `128x` bulk loop, straight-line `adds`-free binary tail dispatch (`rev_b1_stream_bin64` `75` ops + `rev_b1a_apply_f_bin64` `168` ops testing bits `#9..#3` of `x_chk` directly without `adds #1024`) executes every remainder `r in 0..127`; each `16 MiB` chunk adds `<= 27` ops (`<= 0.000013` Ir/hit << `0.00075` Ir/hit slack). `verify_b1a_ls64_live` executes this text verbatim for every `kl in 0..255` and multi-chunk buckets (`266` cases, `12,852` verified `LD64B`/`ST64B` ops, `0` unaligned): worst line excess **`48.5312 <= 48.6 = b1a_long_lk`** (incl. `6.0` step + `8.0` tagged-pointer header `rev_b1_bkt_hdr_cnt` decoding `off[k] = (L1a_base + start_k) | pad_bytes_k` -> exact genuine `8 * n_k` bytes, `0` padding words streamed or applied, end-to-end live-emulated across `266` buckets with `922` poison `0xDEADBEEFDEADBEEF` padding words untouched). Lines span `ceil(kl / 2^{21})` chunks; each adds `<= 27` ops (`<= 7,864` slack); the `< 128`-entry residual is paid once in `b1a_long_lk`.

```asm
; kernel: rev_b1a_chunk_head items=1 charged=5.0 key=c_b1a_chunk_head
mov x_rem, x_cnt
.Lb1_chk_lp:
cmp x_rem, x_cap
csel x_chk, x_cap, x_rem, hi
mov x_dst, x_rxb
mov x_cnt, x_chk
```
```asm
; kernel: rev_b1_stream_pre128 items=1 charged=2.0 key=c_b1_stream_pre128
subs x_cnt, x_cnt, #1024
b.lo .Lb1_st_fix128
```
```asm
; kernel: rev_b1_stream_u128 items=128 charged=0.520 key=c_b1_stream
.Lb1_st128:
ld64b x0, [x_src]
add x_src, x_src, #64
st64b x0, [x_dst]
add x_dst, x_dst, #64
ld64b x0, [x_src]
add x_src, x_src, #64
st64b x0, [x_dst]
add x_dst, x_dst, #64
ld64b x0, [x_src]
add x_src, x_src, #64
st64b x0, [x_dst]
add x_dst, x_dst, #64
ld64b x0, [x_src]
add x_src, x_src, #64
st64b x0, [x_dst]
add x_dst, x_dst, #64
ld64b x0, [x_src]
add x_src, x_src, #64
st64b x0, [x_dst]
add x_dst, x_dst, #64
ld64b x0, [x_src]
add x_src, x_src, #64
st64b x0, [x_dst]
add x_dst, x_dst, #64
ld64b x0, [x_src]
add x_src, x_src, #64
st64b x0, [x_dst]
add x_dst, x_dst, #64
ld64b x0, [x_src]
add x_src, x_src, #64
st64b x0, [x_dst]
add x_dst, x_dst, #64
ld64b x0, [x_src]
add x_src, x_src, #64
st64b x0, [x_dst]
add x_dst, x_dst, #64
ld64b x0, [x_src]
add x_src, x_src, #64
st64b x0, [x_dst]
add x_dst, x_dst, #64
ld64b x0, [x_src]
add x_src, x_src, #64
st64b x0, [x_dst]
add x_dst, x_dst, #64
ld64b x0, [x_src]
add x_src, x_src, #64
st64b x0, [x_dst]
add x_dst, x_dst, #64
ld64b x0, [x_src]
add x_src, x_src, #64
st64b x0, [x_dst]
add x_dst, x_dst, #64
ld64b x0, [x_src]
add x_src, x_src, #64
st64b x0, [x_dst]
add x_dst, x_dst, #64
ld64b x0, [x_src]
add x_src, x_src, #64
st64b x0, [x_dst]
add x_dst, x_dst, #64
ld64b x0, [x_src]
add x_src, x_src, #64
st64b x0, [x_dst]
add x_dst, x_dst, #64
subs x_cnt, x_cnt, #1024
b.hs .Lb1_st128
```
```asm
; kernel: rev_b1_stream_bin64 items=1 charged=80.0 key=c_b1_stream_bin64
.Lb1_st_fix128:
tbz x_cnt, #9, .Lb1_st_b32
ld64b x0, [x_src]
add x_src, x_src, #64
st64b x0, [x_dst]
add x_dst, x_dst, #64
ld64b x0, [x_src]
add x_src, x_src, #64
st64b x0, [x_dst]
add x_dst, x_dst, #64
ld64b x0, [x_src]
add x_src, x_src, #64
st64b x0, [x_dst]
add x_dst, x_dst, #64
ld64b x0, [x_src]
add x_src, x_src, #64
st64b x0, [x_dst]
add x_dst, x_dst, #64
ld64b x0, [x_src]
add x_src, x_src, #64
st64b x0, [x_dst]
add x_dst, x_dst, #64
ld64b x0, [x_src]
add x_src, x_src, #64
st64b x0, [x_dst]
add x_dst, x_dst, #64
ld64b x0, [x_src]
add x_src, x_src, #64
st64b x0, [x_dst]
add x_dst, x_dst, #64
ld64b x0, [x_src]
add x_src, x_src, #64
st64b x0, [x_dst]
add x_dst, x_dst, #64
.Lb1_st_b32:
tbz x_cnt, #8, .Lb1_st_b16
ld64b x0, [x_src]
add x_src, x_src, #64
st64b x0, [x_dst]
add x_dst, x_dst, #64
ld64b x0, [x_src]
add x_src, x_src, #64
st64b x0, [x_dst]
add x_dst, x_dst, #64
ld64b x0, [x_src]
add x_src, x_src, #64
st64b x0, [x_dst]
add x_dst, x_dst, #64
ld64b x0, [x_src]
add x_src, x_src, #64
st64b x0, [x_dst]
add x_dst, x_dst, #64
.Lb1_st_b16:
tbz x_cnt, #7, .Lb1_st_b8
ld64b x0, [x_src]
add x_src, x_src, #64
st64b x0, [x_dst]
add x_dst, x_dst, #64
ld64b x0, [x_src]
add x_src, x_src, #64
st64b x0, [x_dst]
add x_dst, x_dst, #64
.Lb1_st_b8:
tbz x_cnt, #6, .Lb1_st_b4
ld64b x0, [x_src]
add x_src, x_src, #64
st64b x0, [x_dst]
add x_dst, x_dst, #64
.Lb1_st_b4:
tbz x_cnt, #5, .Lb1_st_b2
ldp x0, x1, [x_src], #16
stp x0, x1, [x_dst], #16
ldp x2, x3, [x_src], #16
stp x2, x3, [x_dst], #16
.Lb1_st_b2:
tbz x_cnt, #4, .Lb1_st_b1
ldp x0, x1, [x_src], #16
stp x0, x1, [x_dst], #16
.Lb1_st_b1:
tbz x_cnt, #3, .Lb1_st_done
ldr x0, [x_src], #8
str x0, [x_dst], #8
.Lb1_st_done:
```
```asm
; kernel: rev_b1a_chunk_mid items=1 charged=3.0 key=c_b1a_chunk_mid
dmb ish
mov x_p, x_rxb
mov x_cnt, x_chk
```
```asm
; kernel: rev_b1a_apply_pre128 items=1 charged=2.0 key=c_hit_lo_m4_pre128
subs x_cnt, x_cnt, #1024
b.lo .Lb1a_fix128
```
```asm
; kernel: rev_b1a_apply_f_u128 items=128 charged=1.270 key=c_hit_lo_m4_f
.Lb1a_ap128:
ld64b x0, [x_p]
add x_p, x_p, #64
staddb w_lp, [x0]
staddb w_lp, [x1]
staddb w_lp, [x2]
staddb w_lp, [x3]
staddb w_lp, [x4]
staddb w_lp, [x5]
staddb w_lp, [x6]
staddb w_lp, [x7]
ld64b x0, [x_p]
add x_p, x_p, #64
staddb w_lp, [x0]
staddb w_lp, [x1]
staddb w_lp, [x2]
staddb w_lp, [x3]
staddb w_lp, [x4]
staddb w_lp, [x5]
staddb w_lp, [x6]
staddb w_lp, [x7]
ld64b x0, [x_p]
add x_p, x_p, #64
staddb w_lp, [x0]
staddb w_lp, [x1]
staddb w_lp, [x2]
staddb w_lp, [x3]
staddb w_lp, [x4]
staddb w_lp, [x5]
staddb w_lp, [x6]
staddb w_lp, [x7]
ld64b x0, [x_p]
add x_p, x_p, #64
staddb w_lp, [x0]
staddb w_lp, [x1]
staddb w_lp, [x2]
staddb w_lp, [x3]
staddb w_lp, [x4]
staddb w_lp, [x5]
staddb w_lp, [x6]
staddb w_lp, [x7]
ld64b x0, [x_p]
add x_p, x_p, #64
staddb w_lp, [x0]
staddb w_lp, [x1]
staddb w_lp, [x2]
staddb w_lp, [x3]
staddb w_lp, [x4]
staddb w_lp, [x5]
staddb w_lp, [x6]
staddb w_lp, [x7]
ld64b x0, [x_p]
add x_p, x_p, #64
staddb w_lp, [x0]
staddb w_lp, [x1]
staddb w_lp, [x2]
staddb w_lp, [x3]
staddb w_lp, [x4]
staddb w_lp, [x5]
staddb w_lp, [x6]
staddb w_lp, [x7]
ld64b x0, [x_p]
add x_p, x_p, #64
staddb w_lp, [x0]
staddb w_lp, [x1]
staddb w_lp, [x2]
staddb w_lp, [x3]
staddb w_lp, [x4]
staddb w_lp, [x5]
staddb w_lp, [x6]
staddb w_lp, [x7]
ld64b x0, [x_p]
add x_p, x_p, #64
staddb w_lp, [x0]
staddb w_lp, [x1]
staddb w_lp, [x2]
staddb w_lp, [x3]
staddb w_lp, [x4]
staddb w_lp, [x5]
staddb w_lp, [x6]
staddb w_lp, [x7]
ld64b x0, [x_p]
add x_p, x_p, #64
staddb w_lp, [x0]
staddb w_lp, [x1]
staddb w_lp, [x2]
staddb w_lp, [x3]
staddb w_lp, [x4]
staddb w_lp, [x5]
staddb w_lp, [x6]
staddb w_lp, [x7]
ld64b x0, [x_p]
add x_p, x_p, #64
staddb w_lp, [x0]
staddb w_lp, [x1]
staddb w_lp, [x2]
staddb w_lp, [x3]
staddb w_lp, [x4]
staddb w_lp, [x5]
staddb w_lp, [x6]
staddb w_lp, [x7]
ld64b x0, [x_p]
add x_p, x_p, #64
staddb w_lp, [x0]
staddb w_lp, [x1]
staddb w_lp, [x2]
staddb w_lp, [x3]
staddb w_lp, [x4]
staddb w_lp, [x5]
staddb w_lp, [x6]
staddb w_lp, [x7]
ld64b x0, [x_p]
add x_p, x_p, #64
staddb w_lp, [x0]
staddb w_lp, [x1]
staddb w_lp, [x2]
staddb w_lp, [x3]
staddb w_lp, [x4]
staddb w_lp, [x5]
staddb w_lp, [x6]
staddb w_lp, [x7]
ld64b x0, [x_p]
add x_p, x_p, #64
staddb w_lp, [x0]
staddb w_lp, [x1]
staddb w_lp, [x2]
staddb w_lp, [x3]
staddb w_lp, [x4]
staddb w_lp, [x5]
staddb w_lp, [x6]
staddb w_lp, [x7]
ld64b x0, [x_p]
add x_p, x_p, #64
staddb w_lp, [x0]
staddb w_lp, [x1]
staddb w_lp, [x2]
staddb w_lp, [x3]
staddb w_lp, [x4]
staddb w_lp, [x5]
staddb w_lp, [x6]
staddb w_lp, [x7]
ld64b x0, [x_p]
add x_p, x_p, #64
staddb w_lp, [x0]
staddb w_lp, [x1]
staddb w_lp, [x2]
staddb w_lp, [x3]
staddb w_lp, [x4]
staddb w_lp, [x5]
staddb w_lp, [x6]
staddb w_lp, [x7]
ld64b x0, [x_p]
add x_p, x_p, #64
staddb w_lp, [x0]
staddb w_lp, [x1]
staddb w_lp, [x2]
staddb w_lp, [x3]
staddb w_lp, [x4]
staddb w_lp, [x5]
staddb w_lp, [x6]
staddb w_lp, [x7]
subs x_cnt, x_cnt, #1024
b.hs .Lb1a_ap128
```
```asm
; kernel: rev_b1a_apply_f_bin64 items=1 charged=168.0 key=c_hit_lo_m4_bin64
.Lb1a_fix128:
tbz x_cnt, #9, .Lb1a_b32
ld64b x0, [x_p]
add x_p, x_p, #64
staddb w_lp, [x0]
staddb w_lp, [x1]
staddb w_lp, [x2]
staddb w_lp, [x3]
staddb w_lp, [x4]
staddb w_lp, [x5]
staddb w_lp, [x6]
staddb w_lp, [x7]
ld64b x0, [x_p]
add x_p, x_p, #64
staddb w_lp, [x0]
staddb w_lp, [x1]
staddb w_lp, [x2]
staddb w_lp, [x3]
staddb w_lp, [x4]
staddb w_lp, [x5]
staddb w_lp, [x6]
staddb w_lp, [x7]
ld64b x0, [x_p]
add x_p, x_p, #64
staddb w_lp, [x0]
staddb w_lp, [x1]
staddb w_lp, [x2]
staddb w_lp, [x3]
staddb w_lp, [x4]
staddb w_lp, [x5]
staddb w_lp, [x6]
staddb w_lp, [x7]
ld64b x0, [x_p]
add x_p, x_p, #64
staddb w_lp, [x0]
staddb w_lp, [x1]
staddb w_lp, [x2]
staddb w_lp, [x3]
staddb w_lp, [x4]
staddb w_lp, [x5]
staddb w_lp, [x6]
staddb w_lp, [x7]
ld64b x0, [x_p]
add x_p, x_p, #64
staddb w_lp, [x0]
staddb w_lp, [x1]
staddb w_lp, [x2]
staddb w_lp, [x3]
staddb w_lp, [x4]
staddb w_lp, [x5]
staddb w_lp, [x6]
staddb w_lp, [x7]
ld64b x0, [x_p]
add x_p, x_p, #64
staddb w_lp, [x0]
staddb w_lp, [x1]
staddb w_lp, [x2]
staddb w_lp, [x3]
staddb w_lp, [x4]
staddb w_lp, [x5]
staddb w_lp, [x6]
staddb w_lp, [x7]
ld64b x0, [x_p]
add x_p, x_p, #64
staddb w_lp, [x0]
staddb w_lp, [x1]
staddb w_lp, [x2]
staddb w_lp, [x3]
staddb w_lp, [x4]
staddb w_lp, [x5]
staddb w_lp, [x6]
staddb w_lp, [x7]
ld64b x0, [x_p]
add x_p, x_p, #64
staddb w_lp, [x0]
staddb w_lp, [x1]
staddb w_lp, [x2]
staddb w_lp, [x3]
staddb w_lp, [x4]
staddb w_lp, [x5]
staddb w_lp, [x6]
staddb w_lp, [x7]
.Lb1a_b32:
tbz x_cnt, #8, .Lb1a_b16
ld64b x0, [x_p]
add x_p, x_p, #64
staddb w_lp, [x0]
staddb w_lp, [x1]
staddb w_lp, [x2]
staddb w_lp, [x3]
staddb w_lp, [x4]
staddb w_lp, [x5]
staddb w_lp, [x6]
staddb w_lp, [x7]
ld64b x0, [x_p]
add x_p, x_p, #64
staddb w_lp, [x0]
staddb w_lp, [x1]
staddb w_lp, [x2]
staddb w_lp, [x3]
staddb w_lp, [x4]
staddb w_lp, [x5]
staddb w_lp, [x6]
staddb w_lp, [x7]
ld64b x0, [x_p]
add x_p, x_p, #64
staddb w_lp, [x0]
staddb w_lp, [x1]
staddb w_lp, [x2]
staddb w_lp, [x3]
staddb w_lp, [x4]
staddb w_lp, [x5]
staddb w_lp, [x6]
staddb w_lp, [x7]
ld64b x0, [x_p]
add x_p, x_p, #64
staddb w_lp, [x0]
staddb w_lp, [x1]
staddb w_lp, [x2]
staddb w_lp, [x3]
staddb w_lp, [x4]
staddb w_lp, [x5]
staddb w_lp, [x6]
staddb w_lp, [x7]
.Lb1a_b16:
tbz x_cnt, #7, .Lb1a_b8
ld64b x0, [x_p]
add x_p, x_p, #64
staddb w_lp, [x0]
staddb w_lp, [x1]
staddb w_lp, [x2]
staddb w_lp, [x3]
staddb w_lp, [x4]
staddb w_lp, [x5]
staddb w_lp, [x6]
staddb w_lp, [x7]
ld64b x0, [x_p]
add x_p, x_p, #64
staddb w_lp, [x0]
staddb w_lp, [x1]
staddb w_lp, [x2]
staddb w_lp, [x3]
staddb w_lp, [x4]
staddb w_lp, [x5]
staddb w_lp, [x6]
staddb w_lp, [x7]
.Lb1a_b8:
tbz x_cnt, #6, .Lb1a_b4
ld64b x0, [x_p]
add x_p, x_p, #64
staddb w_lp, [x0]
staddb w_lp, [x1]
staddb w_lp, [x2]
staddb w_lp, [x3]
staddb w_lp, [x4]
staddb w_lp, [x5]
staddb w_lp, [x6]
staddb w_lp, [x7]
.Lb1a_b4:
tbz x_cnt, #5, .Lb1a_b2
ldp x0, x1, [x_p], #16
staddb w_lp, [x0]
staddb w_lp, [x1]
ldp x2, x3, [x_p], #16
staddb w_lp, [x2]
staddb w_lp, [x3]
.Lb1a_b2:
tbz x_cnt, #4, .Lb1a_b1
ldp x0, x1, [x_p], #16
staddb w_lp, [x0]
staddb w_lp, [x1]
.Lb1a_b1:
tbz x_cnt, #3, .Lb1a_done
ldr x0, [x_p], #8
staddb w_lp, [x0]
.Lb1a_done:
```
```asm
; kernel: rev_b1a_chunk_tail items=1 charged=2.0 key=c_b1a_chunk_tail
subs x_rem, x_rem, x_chk
b.ne .Lb1_chk_lp
.Lb1_empty:
```

### 1.4 `M = 7` Full-Chord Slab-Routed Band-2 (Pre-Rotated `W_B = 1` on `[2^51.5, 2^55.0)`, Shared `W_B = 1` on `[2^55.0, 2^59.0)`, `W_B = 8` on `[2^59.0, 2^61.1)`; Direct 1-Slot Tier 2c Inactive at `p_g = [61.1, 61.1] == p_dir`)

All Band-2 records store `rec = ((k & 63) << 58) | (0 << 57) | (m << 55) | oid` (`orr x3, x_om, x0, lsl #58`) across `M = 7` slab owners (`448 > 352.22` cols, zero ring collisions). Active Band-2 primes span `3` constant-weight bands per side (`w_lp in {13, 14, 15}` at `q = 4.0`b `round`) sharing dual-stream `512 KiB`-aligned (hence `64B`-aligned) TX buffers `tx_bulk[-1..7]` + `tx_tail[-1..7]` (`9.0 MiB` TX scratch per owner). At `128 KiB` (`tbnz #17`), `rev_b2_rx_drain_{pre128,u128,bin64}` saves/restores `x1..x3` on stack (`pre128`: `4` ops; `bin64`: `34` ops incl. compact `lp64` + binary tail) and drains the `64B`-aligned TX buffer via **`LD64B` + `STADDB` at `162/128 = 1.265625` Ir/hit** (`256` standalone cases / `3,968` verified `LD64B` ops AND composed end-to-end with `KERNELS_NTT.md` emitters + `rev_b2_flush_x10`/`rev_b2_flush_x11` across live `128 KiB` flush crossings with `0` unaligned and exact `x1..x3`/`sp` preservation); end-of-band partial drains cost `<= 4,905 <= 20,700` ops/side/chord.

1. **Tier 2a (`W_B = 1`: Pre-Rotated `[2^51.5, 2^55.0)` + Shared `[2^55.0, 2^59.0)` on `g`, `f`; `KERNELS_NTT.md`):** Pre-rotated 4-table split (`2.878 EiB`) runs the `adds`-free dual-stream `+ls64` emitter `rev_b2_emit_id_ls64` (`99/64 = 1.546875`, `1.546875 + 1.265625 + 99/16384 = 2.81854 <= 2.819 = c_hit_hi_rot`; `12 + 28.34375 <= 40.4 = c_sb_hdr_rot`) on all 4/4 conjugates; shared `[2^55.0, 2^59.0)` runs `adds`-free `U = 16` (`2 x ST64B`) `rev_b2_emit_{id,c123}_ldp_st64b` (`31/16` id, `47/16` c123, weighted `2.6875 + 1.265625 + 47/16384 = 3.95599 <= 3.956 = c_hit_hi_u4`; `12 + 8.4375 = 20.4375 <= 20.5 = c_sb_hdr_u4`, `16,536` verified `LD64B`/`ST64B` ops, `0` unaligned). `rev_w1_probe_fast` (`12`) + `rev_b2_w1_wrap` (`5` + `2` dual-stream) = `19.0 = c_tile_hdr_w1`.
2. **Tier 2b (`W_B = 8`, `[2^59.0, 2^61.1)` on `g`, `[2^59.0, 2^60.3)` on `f`):** `rev_w8_probe_fast` (`13`) + `rev_b2_w8_wrap` (`6`) = `19.0 = c_tile_hdr_w8`; `slab_hdr` (`13`) loads `ldp x11, x10, [x_tx]`, splits boundary bucket (`1/8`) via `U = 1` `rev_b2_emit_split_{id,c123}_u1` (`7.75` id / `9.75` c123), and emits `7` interior buckets (`7/8`) via `U = 4` `rev_b2_emit_{id,c123}_{pre4,u4,bin21}` (`2.75` id / `3.75` c123; combined `0.875*(3.5 + 1.265625) + 0.125*(9.25 + 1.265625) + flush = 5.5535 <= 5.554 = c_hit_hi_u2`; `13 + 4.25 = 17.25 <= 17.3 = c_sb_hdr_u2`; `cand_bd = 1 + 8/Lb_k`; `occ(tx[s]) <= 131,216 B << 256 KiB` unconditionally, verified in `w8_verifiers.py`).
3. **Tier 2c (`Direct 1-Slot Sparse u2`, inactive since `p_g = [61.1, 61.1] == p_dir`):** Inactive Direct-1 blocks are omitted because `p_g == p_dir = 61.1` (`0` primes routed to Tier 2c).

```asm
; kernel: rev_w1_probe_fast items=1 charged=12.0 key=c_tile_hdr_w1_probe
cbz x_lb, .Lw1_done
sub x5, x_p, x_k0
cmp x5, x_lb
csel x5, x5, x_lb, lo
add x6, x_k0, x5
sub x0, x_col0, x_k0
lsl x0, x0, #58
orr x_t0, x0, x_crot
lsr x1, x_col0, #6
add x_tx, x_tx_base, x1, lsl #4
add x_oc, x_off, x_k0, lsl #3
add x_oe, x_off, x6, lsl #3
```
```asm
; kernel: rev_b2_w1_wrap items=1 charged=11.0 key=c_b2_w1_wrap
and x2, x_col0, #63
cbz x2, .Lw1_aligned
mov x3, #64
sub x3, x3, x2
add x_on, x_oc, x3, lsl #3
cmp x_on, x_oe
csel x_on, x_oe, x_on, hi
b .Lw1_prefix_emit
.Lw1_aligned:
sub x7, x_oe, x_oc
lsr x21, x7, #9
cbz x21, .Lw1_tail_slab
```
```asm
; kernel: rev_b2_w1_slab_hdr items=1 charged=12.0 key=c_sb_hdr_w1
.Lw1_next_slab:
ldr x12, [x_oc]
ldr x3, [x_oc, #512]
add x_oc, x_oc, #512
subs x_cnt, x3, x12
b.eq .Lw1_step
ldp x10, x11, [x_tx]
tbnz x10, #17, .Lw1_flush_x10
.Lw1_chk_x11:
tbnz x11, #17, .Lw1_flush_x11
.Lw1_do_emit:
stp x10, x11, [x_tx]
.Lw1_step:
add x_tx, x_tx, #16
subs x21, x21, #1
b.ne .Lw1_next_slab
```
```asm
; kernel: rev_b2_w1_tail_slab items=1 charged=10.0 key=c_b2_w1_tail
.Lw1_tail_slab:
cmp x_oc, x_oe
b.hs .Lw1_done
ldr x12, [x_oc]
ldr x3, [x_oe]
subs x_cnt, x3, x12
b.eq .Lw1_done
ldp x10, x11, [x_tx]
tbnz x10, #17, .Lw1_flush_t10
.Lw1_tchk_x11:
tbnz x11, #17, .Lw1_flush_t11
.Lw1_tail_emit:
stp x10, x11, [x_tx]
.Lw1_done:
```
```asm
; kernel: rev_b2_w1_prefix_emit items=1 charged=11.0 key=c_b2_w1_prefix
.Lw1_prefix_emit:
ldr x12, [x_oc]
ldr x3, [x_on]
mov x_oc, x_on
subs x_cnt, x3, x12
b.eq .Lw1_pre_step
ldp x10, x11, [x_tx]
tbnz x10, #17, .Lw1_flush_p10
.Lw1_pchk_x11:
tbnz x11, #17, .Lw1_flush_p11
.Lw1_pre_emit:
stp x10, x11, [x_tx]
.Lw1_pre_step:
add x_tx, x_tx, #16
b .Lw1_aligned
```
```asm
; kernel: rev_b2_flush_x10 items=16384 charged=0.01 key=c_b2_flush_x10
.Lw1_flush_x10:
and x_rx, x10, #0xfffffffffff80000
sub x_fcnt, x10, x_rx
mov x10, x_rx
b .Lw1_chk_x11
.Lw1_flush_t10:
and x_rx, x10, #0xfffffffffff80000
sub x_fcnt, x10, x_rx
mov x10, x_rx
b .Lw1_tchk_x11
.Lw1_flush_p10:
and x_rx, x10, #0xfffffffffff80000
sub x_fcnt, x10, x_rx
mov x10, x_rx
b .Lw1_pchk_x11
.Lb2i_fl4:
and x_rx, x10, #0xfffffffffff80000
sub x_fcnt, x10, x_rx
mov x10, x_rx
b .Lb2i_fl4_ret
.Lb2c_fl4:
and x_rx, x10, #0xfffffffffff80000
sub x_fcnt, x10, x_rx
mov x10, x_rx
b .Lb2c_fl4_ret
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
.Lw1_flush_x11:
and x_rx, x11, #0xfffffffffff80000
sub x_fcnt, x11, x_rx
mov x11, x_rx
b .Lw1_do_emit
.Lw1_flush_t11:
and x_rx, x11, #0xfffffffffff80000
sub x_fcnt, x11, x_rx
mov x11, x_rx
b .Lw1_tail_emit
.Lw1_flush_p11:
and x_rx, x11, #0xfffffffffff80000
sub x_fcnt, x11, x_rx
mov x11, x_rx
b .Lw1_pre_emit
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
; kernel: rev_b2_rx_drain_pre128 items=1 charged=4.0 key=c_b2_rx_drain_pre128
.Lb2_rx_ent:
stp x1, x2, [sp, #-32]!
str x3, [sp, #16]
subs x_fcnt, x_fcnt, #1024
b.lo .Lb2_rx_fix128
```
```asm
; kernel: rev_b2_rx_drain_u128 items=128 charged=1.270 key=c_b2_rx_drain_u128
.Lb2_rx128:
ld64b x0, [x_rx]
add x_rx, x_rx, #64
staddb w_lp, [x0]
staddb w_lp, [x1]
staddb w_lp, [x2]
staddb w_lp, [x3]
staddb w_lp, [x4]
staddb w_lp, [x5]
staddb w_lp, [x6]
staddb w_lp, [x7]
ld64b x0, [x_rx]
add x_rx, x_rx, #64
staddb w_lp, [x0]
staddb w_lp, [x1]
staddb w_lp, [x2]
staddb w_lp, [x3]
staddb w_lp, [x4]
staddb w_lp, [x5]
staddb w_lp, [x6]
staddb w_lp, [x7]
ld64b x0, [x_rx]
add x_rx, x_rx, #64
staddb w_lp, [x0]
staddb w_lp, [x1]
staddb w_lp, [x2]
staddb w_lp, [x3]
staddb w_lp, [x4]
staddb w_lp, [x5]
staddb w_lp, [x6]
staddb w_lp, [x7]
ld64b x0, [x_rx]
add x_rx, x_rx, #64
staddb w_lp, [x0]
staddb w_lp, [x1]
staddb w_lp, [x2]
staddb w_lp, [x3]
staddb w_lp, [x4]
staddb w_lp, [x5]
staddb w_lp, [x6]
staddb w_lp, [x7]
ld64b x0, [x_rx]
add x_rx, x_rx, #64
staddb w_lp, [x0]
staddb w_lp, [x1]
staddb w_lp, [x2]
staddb w_lp, [x3]
staddb w_lp, [x4]
staddb w_lp, [x5]
staddb w_lp, [x6]
staddb w_lp, [x7]
ld64b x0, [x_rx]
add x_rx, x_rx, #64
staddb w_lp, [x0]
staddb w_lp, [x1]
staddb w_lp, [x2]
staddb w_lp, [x3]
staddb w_lp, [x4]
staddb w_lp, [x5]
staddb w_lp, [x6]
staddb w_lp, [x7]
ld64b x0, [x_rx]
add x_rx, x_rx, #64
staddb w_lp, [x0]
staddb w_lp, [x1]
staddb w_lp, [x2]
staddb w_lp, [x3]
staddb w_lp, [x4]
staddb w_lp, [x5]
staddb w_lp, [x6]
staddb w_lp, [x7]
ld64b x0, [x_rx]
add x_rx, x_rx, #64
staddb w_lp, [x0]
staddb w_lp, [x1]
staddb w_lp, [x2]
staddb w_lp, [x3]
staddb w_lp, [x4]
staddb w_lp, [x5]
staddb w_lp, [x6]
staddb w_lp, [x7]
ld64b x0, [x_rx]
add x_rx, x_rx, #64
staddb w_lp, [x0]
staddb w_lp, [x1]
staddb w_lp, [x2]
staddb w_lp, [x3]
staddb w_lp, [x4]
staddb w_lp, [x5]
staddb w_lp, [x6]
staddb w_lp, [x7]
ld64b x0, [x_rx]
add x_rx, x_rx, #64
staddb w_lp, [x0]
staddb w_lp, [x1]
staddb w_lp, [x2]
staddb w_lp, [x3]
staddb w_lp, [x4]
staddb w_lp, [x5]
staddb w_lp, [x6]
staddb w_lp, [x7]
ld64b x0, [x_rx]
add x_rx, x_rx, #64
staddb w_lp, [x0]
staddb w_lp, [x1]
staddb w_lp, [x2]
staddb w_lp, [x3]
staddb w_lp, [x4]
staddb w_lp, [x5]
staddb w_lp, [x6]
staddb w_lp, [x7]
ld64b x0, [x_rx]
add x_rx, x_rx, #64
staddb w_lp, [x0]
staddb w_lp, [x1]
staddb w_lp, [x2]
staddb w_lp, [x3]
staddb w_lp, [x4]
staddb w_lp, [x5]
staddb w_lp, [x6]
staddb w_lp, [x7]
ld64b x0, [x_rx]
add x_rx, x_rx, #64
staddb w_lp, [x0]
staddb w_lp, [x1]
staddb w_lp, [x2]
staddb w_lp, [x3]
staddb w_lp, [x4]
staddb w_lp, [x5]
staddb w_lp, [x6]
staddb w_lp, [x7]
ld64b x0, [x_rx]
add x_rx, x_rx, #64
staddb w_lp, [x0]
staddb w_lp, [x1]
staddb w_lp, [x2]
staddb w_lp, [x3]
staddb w_lp, [x4]
staddb w_lp, [x5]
staddb w_lp, [x6]
staddb w_lp, [x7]
ld64b x0, [x_rx]
add x_rx, x_rx, #64
staddb w_lp, [x0]
staddb w_lp, [x1]
staddb w_lp, [x2]
staddb w_lp, [x3]
staddb w_lp, [x4]
staddb w_lp, [x5]
staddb w_lp, [x6]
staddb w_lp, [x7]
ld64b x0, [x_rx]
add x_rx, x_rx, #64
staddb w_lp, [x0]
staddb w_lp, [x1]
staddb w_lp, [x2]
staddb w_lp, [x3]
staddb w_lp, [x4]
staddb w_lp, [x5]
staddb w_lp, [x6]
staddb w_lp, [x7]
subs x_fcnt, x_fcnt, #1024
b.hs .Lb2_rx128
```
```asm
; kernel: rev_b2_rx_drain_bin64 items=1 charged=38.0 key=c_b2_rx_drain_bin64
.Lb2_rx_fix128:
adds x_fcnt, x_fcnt, #1024
b.eq .Lb2_rx_done
subs x_fcnt, x_fcnt, #64
b.lo .Lb2_rx_b4
.Lb2_rx_lp64:
ld64b x0, [x_rx]
add x_rx, x_rx, #64
staddb w_lp, [x0]
staddb w_lp, [x1]
staddb w_lp, [x2]
staddb w_lp, [x3]
staddb w_lp, [x4]
staddb w_lp, [x5]
staddb w_lp, [x6]
staddb w_lp, [x7]
subs x_fcnt, x_fcnt, #64
b.hs .Lb2_rx_lp64
.Lb2_rx_b4:
adds x_fcnt, x_fcnt, #64
b.eq .Lb2_rx_done
tbz x_fcnt, #5, .Lb2_rx_b2
ldp x0, x1, [x_rx], #16
staddb w_lp, [x0]
staddb w_lp, [x1]
ldp x2, x3, [x_rx], #16
staddb w_lp, [x2]
staddb w_lp, [x3]
.Lb2_rx_b2:
tbz x_fcnt, #4, .Lb2_rx_b1
ldp x0, x1, [x_rx], #16
staddb w_lp, [x0]
staddb w_lp, [x1]
.Lb2_rx_b1:
tbz x_fcnt, #3, .Lb2_rx_done
ldr x0, [x_rx], #8
staddb w_lp, [x0]
.Lb2_rx_done:
ldr x3, [sp, #16]
ldp x1, x2, [sp], #32
```
```asm
; kernel: rev_b2_emit_id_pre4 items=1 charged=2.0 key=c_b2_emit_id_pre4
subs x_cnt, x_cnt, #32
b.lo .Lb2i_fix4
```
```asm
; kernel: rev_b2_emit_id_u4 items=4 charged=2.75 key=c_b2_emit_id_u4
.Lb2_id4:
ldp x0, x1, [x2], #16
add x0, x0, x_t0
add x1, x1, x_t0
stp x0, x1, [x10], #16
ldp x4, x5, [x2], #16
add x4, x4, x_t0
add x5, x5, x_t0
stp x4, x5, [x10], #16
tbnz x10, #17, .Lb2i_fl4
.Lb2i_fl4_ret:
subs x_cnt, x_cnt, #32
b.hs .Lb2_id4
```
```asm
; kernel: rev_b2_emit_id_bin21 items=1 charged=10.0 key=c_b2_emit_id_bin21
.Lb2i_fix4:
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
; kernel: rev_b2_emit_c123_pre4 items=1 charged=2.0 key=c_b2_emit_c123_pre4
subs x_cnt, x_cnt, #32
b.lo .Lb2c_fix4
```
```asm
; kernel: rev_b2_emit_c123_u4 items=4 charged=3.75 key=c_b2_emit_c123_u4
.Lb2_c123_4:
ldp x0, x1, [x2], #16
add x0, x0, x_t0
add x1, x1, x_t0
and x0, x0, #0xfdffffffffffffff
and x1, x1, #0xfdffffffffffffff
stp x0, x1, [x10], #16
ldp x4, x5, [x2], #16
add x4, x4, x_t0
add x5, x5, x_t0
and x4, x4, #0xfdffffffffffffff
and x5, x5, #0xfdffffffffffffff
stp x4, x5, [x10], #16
tbnz x10, #17, .Lb2c_fl4
.Lb2c_fl4_ret:
subs x_cnt, x_cnt, #32
b.hs .Lb2_c123_4
```
```asm
; kernel: rev_b2_emit_c123_bin21 items=1 charged=13.0 key=c_b2_emit_c123_bin21
.Lb2c_fix4:
tbz x_cnt, #4, .Lb2c_b1
ldp x0, x1, [x2], #16
add x0, x0, x_t0
add x1, x1, x_t0
and x0, x0, #0xfdffffffffffffff
and x1, x1, #0xfdffffffffffffff
stp x0, x1, [x10], #16
.Lb2c_b1:
tbz x_cnt, #3, .Lb2c_emit_done
ldr x0, [x2], #8
add x0, x0, x_t0
and x0, x0, #0xfdffffffffffffff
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
lsl x1, x0, #58
orr x_t0, x1, x_crot
```
```asm
; kernel: rev_b2_w8_wrap items=1 charged=6.0 key=c_b2_w8_wrap
cbnz x_col0, .Lw8_r2_pre
cbz x1, .Lw8_pure_align
sub x_tx, x_tx_base, #8
.Lw8_aligned:
sub x7, x_oe, x_off
lsr x21, x7, #6
cbz x21, .Lw8_tail_slab
```
```asm
; kernel: rev_b2_w8_slab_hdr items=1 charged=13.0 key=c_sb_hdr_w8
.Lw8_next_slab:
ldp x2, x3, [x_off], #64
ldr x8, [x_off]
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
and x2, x2, #7
cbz x2, .Lw8_r2_settx
add x_on, x_off, x2, lsl #3
cmp x_on, x_oe
csel x_on, x_oe, x_on, hi
add x3, x_col0, x21, lsl #3
sub x3, x3, x_k0
asr x3, x3, #6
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
lsr x1, x_t0, #58
cbz x1, .Lw8_pure_align
add x2, x_col0, x21, lsl #3
sub x2, x2, x_k0
sub x2, x2, #1
asr x2, x2, #6
add x_tx, x_tx_base, x2, lsl #3
b .Lw8_aligned
.Lw8_pure_align:
add x2, x_col0, x21, lsl #3
sub x2, x2, x_k0
asr x2, x2, #6
add x_tx, x_tx_base, x2, lsl #3
sub x7, x_oe, x_off
lsr x21, x7, #6
cbz x21, .Lw8_pa_tail
.Lw8_pa_lp:
ldr x2, [x_off]
ldr x3, [x_off, #64]
add x_off, x_off, #64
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
; kernel: rev_b2_emit_split_id_u1 items=1 charged=10.0 key=c_b2_split_id_u1
.Lb2sp_id1:
ldr x0, [x2], #8
adds x0, x0, x_t0
b.hs .Lspi0
str x0, [x11], #8
b .Lspi0_n
.Lspi0:
str x0, [x10], #8
.Lspi0_n:
tbnz x10, #17, .Lspi_fl10
.Lspi_fl10_r:
tbnz x11, #17, .Lspi_fl11
.Lspi_fl11_r:
subs x_cnt, x_cnt, #8
b.ne .Lb2sp_id1
```
```asm
; kernel: rev_b2_emit_split_c123_u1 items=1 charged=11.0 key=c_b2_split_c123_u1
.Lb2sp_c1:
ldr x0, [x2], #8
adds x0, x0, x_t0
and x0, x0, #0xfdffffffffffffff
b.hs .Lspc0
str x0, [x11], #8
b .Lspc0_n
.Lspc0:
str x0, [x10], #8
.Lspc0_n:
tbnz x10, #17, .Lspc_fl10
.Lspc_fl10_r:
tbnz x11, #17, .Lspc_fl11
.Lspc_fl11_r:
subs x_cnt, x_cnt, #8
b.ne .Lb2sp_c1
```
*(Inactive Direct-1 Tier 2c block `rev_sb_probe_fast` omitted: `p_g = [61.1, 61.1] == p_dir`.)*
*(Inactive Direct-1 Tier 2c block `rev_b2_sb_wrap` omitted: `p_g = [61.1, 61.1] == p_dir`.)*
**Direct 1-Slot Sparse Band-2 (inactive at `p_g = [61.1, 61.1] == p_dir`; omitted below):** Overflow heads store `(1 << 57) | node_idx` decoded via `add x4, x_ovf_adj, x1, lsl #4`; `rev_b2_sieve_direct1_{u2,hit2,tail1}` (`3.5 + 13.0*p_ne + 11.0*ovf_m + 1.54*lam`) remain unused at runtime.

*(Inactive Direct-1 Tier 2c block `rev_b2_sieve_direct1_u2` omitted: `p_g = [61.1, 61.1] == p_dir`.)*
*(Inactive Direct-1 Tier 2c block `rev_b2_sieve_direct1_tail1` omitted: `p_g = [61.1, 61.1] == p_dir`.)*
*(Inactive Direct-1 Tier 2c block `rev_b2_sieve_direct1_hit2` omitted: `p_g = [61.1, 61.1] == p_dir`.)*

### 1.5 Variable-Chord-Safe Pre-Biased `S_b2` Fused `uint8_t S_b1 + uint8_t S_b2` Slab-Local `ARMv8.7-A +ls64` `512B` Cold-Path 2D NP Scan (`188/512 + 44/512 + 16-col pad + wrap + cold = 0.53109 <= 0.5311 = c_scan_zero`)

Invariant entering chord `ci` Pass 1 (`n_act` active cols): `S_b1 == 0`, and `S_b2[r] == broadcast(bias_g(ci, r))` for every `0 <= r < n_act`. Pass 1 (`rev_scan_zero_wrap` checking `cbz x12, .Lsg_exit` and setting `x28 = x12` + `rev_scan_g_u8_fused_512`, `188`-op loop body + trailing `ret` = `189` static ops, `188/512 = 0.3671875`; entry `x12 % 512 == 0`, `x12 == 0` exits via `.Lsg_exit: ret`) processes `8 x 64 = 512` strictly `64`B-aligned slab-local cells per iteration (`x16 = S_b1`, `x17 = S_b2`, `x19 = M_g` `64`B-aligned, `x20..x27 = 0`, `x28 = cnt`, `[sp] = {gval_ptr, bias_g}`): `st64b x20, [x19]` zeroes `8` `M_g` mask words (`64 B`), then for each `64B` block `ld64b x0, [x16]` and `ld64b x8, [x17]` load `S_b1` and `S_b2[r]`, eight `add` form `S_b1 + S_b2[r]`, `st64b x20, [x16]` and `st64b x20, [x17]` zero BOTH `S_b1` and `S_b2[r]` (zero `stp xzr`), and a 7-`orr` tree tests `#0x8080808080808080`. On hit, shared `rev_scan_g_cold_128` extracts every hitting byte MSB-first into `G_val` (`S_g = byte - bias_g`) and stores the 64-bit mask into `M_g` (`max_g_cold_exc = -3 <= 0` live). At Pass-1 end, `rev_pad_zero_u8_128` (`x8..x15 = 0`, `6/128 = 0.046875`) clears the `<= 7` `g`-side Tier-2b `W_B=8` overhang columns `n_act .. min(63, n_act+6)`. Pass 2 (`rev_scan_f_u8_512`, `44`-op loop body + trailing `ret` = `45` static ops, `44/512 = 0.0859375`; entry `x28 > 0` and `x28 % 512 == 0`, satisfied by every `(b, c)` column `>= 2^{51}`) uses `ld64b x20, [x19]` to load `8` `M_g` masks (clobbering `x20..x27` incl. `x26`), branches on `orr`-combined masks to `rev_scan_f_cold_512` (`max_f_cold_exc = -3 <= 0` live, preserving `x8..x15` via `mov x13/14/15, x8`), zeroes `S_b1` via `st64b x0, [x16]` (`x0..x7 = 0`), and pre-biases `S_b2[r]` for chord `ci_next` via `st64b x8, [x17]` (`x8..x15 = broadcast(bias_g(ci_next, r))` if `r < n_act_next` else `0`). At Pass-2 end, `rev_pad_zero_u8_128` pre-biases any newly-active columns `r in n_act .. n_act_next - 1` (`x8..x15 = broadcast(bias_g(ci_next, r))`, simultaneously overwriting any `f`-overhang there) and zeroes remaining `f`-overhang `r in max(n_act, n_act_next) .. min(63, n_act+6)` (`x8..x15 = 0`). Total `rev_pad_zero_u8_128` cost explicitly billed in `cm_models.py`: `_pad_cols = 16.0` cols/chord (`7.0` `g`-overhang + `7.0` `f`-overhang + `2.0` newly-active variable-chord budget, exceeding exact `K_{3/4}` `b_1`-line MC `7.0 + 7.59 = 14.59 <= 16.0`). Per-column entry/exit (`4` ops / `>= 2^{51}` cells `< 10^{-16}` Ir/cell) is covered by the `0.0001` conservative wrap allowance -> `0.53109 <= 0.5311 = c_scan_zero`. Verified bit-exact verbatim incl. a live variable-chord 3-chord (`n_act = 3 -> 1 -> 3`) ASM transition (`1,073` cases, `28,150` verified `LD64B`/`ST64B` ops, `0` unaligned) in `canary1_verifiers.py::verify_scan_asm_live` and `n_act = (16, 11, 16)` with both `g` & `f` overhang in `verify_cold_np_3chord_live`.

```asm
; kernel: rev_scan_zero_wrap items=1 charged=4.0 key=c_scan_zero_wrap
cbz x12, .Lsg_exit
mov x28, x12
b .Lsg_loop512
.Lsg_exit:
ret
```
```asm
; kernel: rev_scan_g_u8_fused_512 items=512 charged=0.370 key=c_scan_g_raw
.Lsg_loop512:
st64b x20, [x19]
ld64b x0, [x16]
ld64b x8, [x17]
add x0, x0, x8
add x1, x1, x9
add x2, x2, x10
add x3, x3, x11
add x4, x4, x12
add x5, x5, x13
add x6, x6, x14
add x7, x7, x15
st64b x20, [x16]
add x16, x16, #64
st64b x20, [x17]
add x17, x17, #64
orr x8, x0, x1
orr x10, x2, x3
orr x8, x8, x10
orr x9, x4, x5
orr x10, x6, x7
orr x9, x9, x10
orr x10, x8, x9
tst x10, #0x8080808080808080
b.ne .Lhit64_g
.Lsg_nxt0:
ld64b x0, [x16]
ld64b x8, [x17]
add x0, x0, x8
add x1, x1, x9
add x2, x2, x10
add x3, x3, x11
add x4, x4, x12
add x5, x5, x13
add x6, x6, x14
add x7, x7, x15
st64b x20, [x16]
add x16, x16, #64
st64b x20, [x17]
add x17, x17, #64
orr x8, x0, x1
orr x10, x2, x3
orr x8, x8, x10
orr x9, x4, x5
orr x10, x6, x7
orr x9, x9, x10
orr x10, x8, x9
tst x10, #0x8080808080808080
b.ne .Lhit64_g
.Lsg_nxt1:
ld64b x0, [x16]
ld64b x8, [x17]
add x0, x0, x8
add x1, x1, x9
add x2, x2, x10
add x3, x3, x11
add x4, x4, x12
add x5, x5, x13
add x6, x6, x14
add x7, x7, x15
st64b x20, [x16]
add x16, x16, #64
st64b x20, [x17]
add x17, x17, #64
orr x8, x0, x1
orr x10, x2, x3
orr x8, x8, x10
orr x9, x4, x5
orr x10, x6, x7
orr x9, x9, x10
orr x10, x8, x9
tst x10, #0x8080808080808080
b.ne .Lhit64_g
.Lsg_nxt2:
ld64b x0, [x16]
ld64b x8, [x17]
add x0, x0, x8
add x1, x1, x9
add x2, x2, x10
add x3, x3, x11
add x4, x4, x12
add x5, x5, x13
add x6, x6, x14
add x7, x7, x15
st64b x20, [x16]
add x16, x16, #64
st64b x20, [x17]
add x17, x17, #64
orr x8, x0, x1
orr x10, x2, x3
orr x8, x8, x10
orr x9, x4, x5
orr x10, x6, x7
orr x9, x9, x10
orr x10, x8, x9
tst x10, #0x8080808080808080
b.ne .Lhit64_g
.Lsg_nxt3:
ld64b x0, [x16]
ld64b x8, [x17]
add x0, x0, x8
add x1, x1, x9
add x2, x2, x10
add x3, x3, x11
add x4, x4, x12
add x5, x5, x13
add x6, x6, x14
add x7, x7, x15
st64b x20, [x16]
add x16, x16, #64
st64b x20, [x17]
add x17, x17, #64
orr x8, x0, x1
orr x10, x2, x3
orr x8, x8, x10
orr x9, x4, x5
orr x10, x6, x7
orr x9, x9, x10
orr x10, x8, x9
tst x10, #0x8080808080808080
b.ne .Lhit64_g
.Lsg_nxt4:
ld64b x0, [x16]
ld64b x8, [x17]
add x0, x0, x8
add x1, x1, x9
add x2, x2, x10
add x3, x3, x11
add x4, x4, x12
add x5, x5, x13
add x6, x6, x14
add x7, x7, x15
st64b x20, [x16]
add x16, x16, #64
st64b x20, [x17]
add x17, x17, #64
orr x8, x0, x1
orr x10, x2, x3
orr x8, x8, x10
orr x9, x4, x5
orr x10, x6, x7
orr x9, x9, x10
orr x10, x8, x9
tst x10, #0x8080808080808080
b.ne .Lhit64_g
.Lsg_nxt5:
ld64b x0, [x16]
ld64b x8, [x17]
add x0, x0, x8
add x1, x1, x9
add x2, x2, x10
add x3, x3, x11
add x4, x4, x12
add x5, x5, x13
add x6, x6, x14
add x7, x7, x15
st64b x20, [x16]
add x16, x16, #64
st64b x20, [x17]
add x17, x17, #64
orr x8, x0, x1
orr x10, x2, x3
orr x8, x8, x10
orr x9, x4, x5
orr x10, x6, x7
orr x9, x9, x10
orr x10, x8, x9
tst x10, #0x8080808080808080
b.ne .Lhit64_g
.Lsg_nxt6:
ld64b x0, [x16]
ld64b x8, [x17]
add x0, x0, x8
add x1, x1, x9
add x2, x2, x10
add x3, x3, x11
add x4, x4, x12
add x5, x5, x13
add x6, x6, x14
add x7, x7, x15
st64b x20, [x16]
add x16, x16, #64
st64b x20, [x17]
add x17, x17, #64
orr x8, x0, x1
orr x10, x2, x3
orr x8, x8, x10
orr x9, x4, x5
orr x10, x6, x7
orr x9, x9, x10
orr x10, x8, x9
tst x10, #0x8080808080808080
b.ne .Lhit64_g
.Lsg_nxt7:
add x19, x19, #64
subs x28, x28, #512
b.ne .Lsg_loop512
ret
```
```asm
; kernel: rev_scan_g_cold_128 items=1 charged=138.0 key=c_scan_g_cold_static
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
sub x11, x16, #64
and x11, x11, #448
lsr x11, x11, #3
str x8, [x19, x11]
tbnz x11, #5, .Lhg_r47
tbnz x11, #4, .Lhg_r23
tbnz x11, #3, .Lsg_nxt1
b .Lsg_nxt0
.Lhg_r23:
tbnz x11, #3, .Lsg_nxt3
b .Lsg_nxt2
.Lhg_r47:
tbnz x11, #4, .Lhg_r67
tbnz x11, #3, .Lsg_nxt5
b .Lsg_nxt4
.Lhg_r67:
tbnz x11, #3, .Lsg_nxt7
b .Lsg_nxt6
```
```asm
; kernel: rev_scan_f_u8_512 items=512 charged=0.088 key=c_scan_f_raw
.Lsf_loop512:
ld64b x20, [x19]
add x19, x19, #64
orr x20, x20, x21
orr x22, x22, x23
orr x20, x20, x22
orr x24, x24, x25
orr x26, x26, x27
orr x24, x24, x26
orr x20, x20, x24
cbnz x20, .Lhit512_f
.Lsf_ref:
st64b x0, [x16]
add x16, x16, #64
st64b x0, [x16]
add x16, x16, #64
st64b x0, [x16]
add x16, x16, #64
st64b x0, [x16]
add x16, x16, #64
st64b x0, [x16]
add x16, x16, #64
st64b x0, [x16]
add x16, x16, #64
st64b x0, [x16]
add x16, x16, #64
st64b x0, [x16]
add x16, x16, #64
st64b x8, [x17]
add x17, x17, #64
st64b x8, [x17]
add x17, x17, #64
st64b x8, [x17]
add x17, x17, #64
st64b x8, [x17]
add x17, x17, #64
st64b x8, [x17]
add x17, x17, #64
st64b x8, [x17]
add x17, x17, #64
st64b x8, [x17]
add x17, x17, #64
st64b x8, [x17]
add x17, x17, #64
subs x28, x28, #512
b.ne .Lsf_loop512
ret
```
```asm
; kernel: rev_scan_f_cold_512 items=1 charged=33.0 key=c_scan_f_cold_static
.Lhit512_f:
ldp x20, x21, [sp, #0]
ldp x22, x23, [sp, #16]
sub x20, x16, x20
sub x24, x19, #64
mov x26, #0x8000000000000000
mov x15, #0
.Lhf_wlp:
ldr x25, [x24], #8
cbz x25, .Lhf_wnxt
.Lhf_blp:
clz x27, x25
lsr x14, x26, x27
bic x25, x25, x14
mov x14, #63
sub x14, x14, x27
add x14, x14, x15
ldrb w27, [x16, x14]
ldrb w13, [x17, x14]
add w27, w27, w13
ldrb w13, [x21], #1
add w27, w27, w13
cmp w27, w23
b.lo .Lhf_sk
add x14, x20, x14
str x14, [x22], #8
.Lhf_sk:
cbnz x25, .Lhf_blp
.Lhf_wnxt:
add x15, x15, #64
cmp x15, #512
b.ne .Lhf_wlp
str x21, [sp, #8]
str x22, [sp, #16]
mov x13, x8
mov x14, x8
mov x15, x8
b .Lsf_ref
```
```asm
; kernel: rev_pad_zero_u8_128 items=128 charged=0.055 key=c_pad_zero_raw
.Lpad128:
st64b x8, [x_b2]
add x_b2, x_b2, #64
st64b x8, [x_b2]
add x_b2, x_b2, #64
subs x_cnt, x_cnt, #128
b.ne .Lpad128
ret
```

*(Section 1.7 table-build kernels and Sections 2-5 Montgomery CIOS, NTT/Lehmer, `Z[zeta_12]` Block Wiedemann SpMV, and Descent kernels are in `KERNELS_LA.md` and `KERNELS_NTT.md`; `audit_cm.py` concatenates `KERNELS.md` + `KERNELS_LA.md` + `KERNELS_NTT.md` and verifies all 104 ASM blocks.)*
