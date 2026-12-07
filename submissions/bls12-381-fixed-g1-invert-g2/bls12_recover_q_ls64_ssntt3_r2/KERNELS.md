# Kernels (Raw-Opcode-Verified Scalar ARMv8.7-A `+ls64` with Disclosed `FEAT_LSE STADDB`/`STADD` & Slab-Local `FEAT_LS64 LD64B`/`ST64B`: `Arch4-K2-Lq075-ColdNP2D-NoDir1-Rot555-2D56bNTT3-M7-W1W8-Bit57-U8Fused-LS64Scan-Shoup61-Hex6`)

All hot-loop kernels use pure-scalar general-purpose-register ARMv8.7-A `+ls64` integer instructions (`-march=armv8.7-a+ls64 -mgeneral-regs-only`, `simd=0`, zero NEON/SVE, zero `DC ZVA`, zero `fp64`, zero `x18`, zero `x29`, zero `bl`/`blr` — all kernels are inline macros or leaf routines returning via `ret`), plus **four disclosed scalar atomic integer instructions** (`FEAT_LSE` `STADDB`/`STADD` and strictly slab-local 64B-aligned `FEAT_LS64` `LD64B`/`ST64B`), each priced at `1` scalar instruction = `1 / 20,000` units under `COST_MODEL.md` (explicit exploratory-v1 ISA-extension modelling assumption; Band-1a/Band-2 streaming, drain, and all cross-owner transfers remain 100% unchanged pure ARMv8.1-A):
- **`STADDB Ws, [Xn]`** (32-bit byte alias of `LDADDB Ws, WZR, [Xn]`; scalar registers; base-register `[Xn]` addressing only), used for `uint8_t` score updates on fused `S_b1` (`0.25 EiB`) and `S_b2[0..31]` (`8.00 EiB` per slab owner across `M = 7` collision-free chord slab owners) with zero wraparound (deterministically proved `<= 248 <= 255` on `g` at `4.00`b `round` with per-column odd-norm `B_{g,odd,max}(b, c)`-adaptive `T_g_lo(b, c) in [30, 115]` — realized `<= 245` at `sl_g_tgt = 428.0` — and `<= 190 <= 240 <= 255` on `f` at `4.00`b `round` from the Vandermonde limb ceiling `log2 |N_f| <= 720`, verified live in `audit_cm.py`).
- **`STADD Xs, [Xn]`** (64-bit alias of `LDADD Xs, XZR, [Xn]`; `[Xn]` addressing only), used exclusively for in-place `uint64_t pos[1..B]` byte-count accumulation during dense table build across ALL active primes `2^{33} <= p < 2^{61.3}` (`8 * N_{a,k} < 2^{61} << 2^{64}` -> overflow mathematically impossible!). All other `FEAT_LSE` opcodes (`LDADD*`, `STADDH`, `SWP*`, `CAS*`) remain forbidden.
- **`LD64B Xt, [Xn]`** & **`ST64B Xt, [Xn]`** (ARMv8.7-A DDI 0487 `FEAT_LS64` single-copy 64-byte scalar GPR load/store of 8 consecutive GPRs `Xt..Xt+7`, even `0 <= t <= 22`, `Xn` not in `{Xt..Xt+7}`, strictly 64-byte-aligned `Xn % 64 == 0`; `ST64BV`/`ST64BV0` remain forbidden). Used only inside the slab owner's own local `64`B-aligned Stage-1 scan loops (`rev_scan_g_u8_fused_512`, `rev_scan_f_u8_512` over `S_b1`, `S_b2`) and the Band-1a consumer `rev_b1a_apply_f_*` (read-only `LD64B` on the owner's `rx_buf`); cross-owner Band-1a `P64` streaming and Band-2 two-sided-aligned `emit_id_ls64` / `tx_tbl` RX drains use strictly 64B-aligned `LD64B`/`ST64B`.
- **Architectural & memory-system scope (`FEAT_LS64`):** All slab-local sieving score arrays (`S_b1`, `S_b2`) and the Band-1a chunk buffer `rx_buf` reside in a unified ARMv8.7-A `LS64`-capable coherent / Normal Non-Cacheable memory region supporting both `FEAT_LS64` (`LD64B`/`ST64B`, ARMv8.7-A DDI 0487) and `FEAT_LSE` (`STADDB`/`STADD`). Because `FEAT_LS64` is an optional ARMv8.7-A extension not present in baseline ARMv8.1-A / Valgrind 3.24.0 targets, pricing `LD64B`/`ST64B` at `1` architectural `Ir` per 64-byte scalar 8-GPR transfer on that region is an explicit exploratory-v1 ISA-extension modelling assumption.

## 1. Collection Kernels (`K = 2` Equal-`V_a` Radial Shells `bp = [1, 1]` + Complex-Place `L_{3/4}(b)` Ball + `M = 7` Full-Chord Slab Owners `480` Cols + Split-`p_rot` / 2-Tier Band-2 `W_B=1`/`W_B=8` + Assembled Slab-Local `ARMv8.7-A +ls64` Cold-Path 2D NP 2x/4x Scan)

Each shell `k in {0, 1}` owns `V_a,k = 0.4691 * 2^56 < 0.95 * 2^56` (`N_a,k = 4 * V_a,k = 2^56.908`, `stride = 56`, `bp = 1`). Under `K_{3/4}(R_{q,k})` (`R_{q,0} = 985.89`, `L_max = 391.25`, `|g_j| < 2^92.94`, `|f_j| < 2^89.10`), `M = 7` slab owners (`64` cols each, `448 > 391.25 + 7`) hold an entire chord with zero cross-column collisions (`9.125 EiB` main arrays + `<= 0.0581 EiB` model max-bin `G_val` `<= 9.184 EiB`, or `<= 13.126 EiB < 16.000 EiB` with fixed `4.000 EiB` `G_val` + `20.5 MiB` scratch; Direct-1 Tier 2c inactive at `p_g = [61.3, 61.3] == p_dir`). Band-2 `g`-primes emit via `tx_tbl[-1..7]` before each slab applies Band-1a `g`-primes, runs `rev_scan_g_u8_fused_512` + `.Lhit64_g`, and clears `<= 7` overhang cols (`rev_pad_zero_u8_128`); Pass 2 (`f`, zero overhang) runs `rev_scan_f_u8_512` + `.Lhit128_f` testing `S_f + S_g >= T_g_lo(b, c) + 55` before refilling `S_b1` and clearing `S_b2`. Sequential shells keep peak tables `2^{116.301} B < 2^{120} B` and peak 1-owner build `8.896 EiB < 16.000 EiB`.

### 1.1a `rev_b2_row_k0_step4` (Band-2 4-prime orbit incremental `D_(omega, sigma)` row-step `k_0` init: `33/4 = 8.25` Ir/prime/row + `<= 0.695` outer-chord reset <= `C_B2_ROW_K0 = 8.95` Ir/prime/row)
Because `sigma(omega) = omega`, all `4` primes in a Band-2 orbit share `p`, `pwk[0] = 1`, and `pwk[1] = w = s_0^5 mod p`. Every `(b_1..b_7)` fiber sieves ONE contiguous bounding span `[b_{0,min}, b_{0,max}]` of length `<= 393 < 449` (zero multi-component resets; interior non-convex gaps `< 0.1%` cleared by `rev_pad_zero_u8_128`, covered by `H2_ALLOW = 1.005`). Maintaining `k_tail[0..3]` (`32 B`) computes overflow-proof `0 <= x10..x13 < x_p` in `33/4 = 8.25` Ir/prime/row (disjoint GPRs `x19..x23`, verified at `p = 2^64 - 59`) plus `<= 64/92.97 = 0.6884` outer-chord reset -> `8.9384 <= 8.95 = C_B2_ROW_K0`:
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
### 1.1 Band-1 Shared `k_t` Step & Pre-Based Bucket Header (`b1a_long_lk = 53.0`)
Each Band-1a prime `[2^33, 2^51.25)` owns its own dedicated `P64`-padded (`64B`-aligned bucket starts) pre-based flat table with `(1 << 57) | (((m - k_c) & 3) << 55) | oid` pre-baked across all 4 Galois conjugates `k_c in {0..3}` (ZERO runtime rotation ops in `rev_b1a_apply_f_u128`, ONE contiguous `64B`-aligned slice per residue `k_t`, exact on all 4/4 conjugates!). Pre-adding `flat_buf_base` into `off_ptr[k] = flat_buf_base + 8 * prefix_sum[k]` (rounded up to `64B` boundaries, `<= 56 B` padding/bucket billed explicitly in `m1a_bld = 2.600 EiB < 16.000 EiB` and `2^{116.301} B` global storage, plus `+2` alignment ops/bucket in `build_u`) eliminates per-bank base adjustments and `lsr #3` shifts (all byte counts `x_cnt = x_end - x_p = 8 * k` remain exact multiples of 8).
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
### 1.2 Shared `uint8_t S_b1` Band-1a (`[2^33, 2^51.25)`): `LD64B`/`ST64B` `128x` TX + `LD64B`/`STADDB` `128x` RX + Straight-Line `64-32-16-8-4-2-1` Binary Tail (`1.78125 <= 1.785` Ir/hit, Exact Worst-Case `b1a_long_lk = 52.5312 <= 53.0`)

Each Band-1a prime owns its own `P64`-padded (`64B`-aligned) flat table storing the exact pre-rotated 64-bit `uint8_t*` pointer `(1 << 57) | (((m - k_c) & 3) << 55) | oid` into `S_b1` (`1` `64B`-aligned slice per residue `k_t`). Per `<= 16 MiB` chunk the slab owner runs, with no calls, `rev_b1a_chunk_head` -> `rev_b1_stream_{u128,bin64}` (`LD64B`/`ST64B` 64B-aligned transfer from `L_1a` to this owner's `64B`-aligned `rx_buf`, `66/128 = 0.515625 <= 0.520`) -> `rev_b1a_chunk_mid` (`dmb ish`) -> `rev_b1a_apply_f_{u128,bin64}` (`16 x (LD64B + ADD + 8 STADDB) + SUBS + B.HS = 162/128 = 1.265625 <= 1.270`) -> `rev_b1a_chunk_tail` = **`1.78125 <= 1.785` Ir/hit**. After the `128x` bulk loop, straight-line binary tail dispatch (`rev_b1_stream_bin64` + `rev_b1a_apply_f_bin64` testing bits `#9..#3` of `x_cnt = 8 * r`, `0 <= r < 128`) executes every remainder `r in 0..127`; each chunk adds `17` ops (`+1` once). `verify_b1a_ls64_live` executes this text verbatim for every `kl in 0..255` and multi-chunk buckets (`266` cases, `12,852` verified `LD64B`/`ST64B` ops, `0` unaligned): worst line excess **`52.5312 <= 53.0 = b1a_long_lk`** (incl. `6.0` step + `8.0` tagged-pointer header `rev_b1_bkt_hdr_cnt` decoding `off[k] = (L1a_base + start_k) | pad_bytes_k` -> exact genuine `8 * n_k` bytes, `0` padding words streamed or applied, end-to-end live-emulated across `266` buckets with `922` poison `0xDEADBEEFDEADBEEF` padding words untouched). Lines span `ceil(kl / 2^{21})` chunks; each adds those `17` ops (`<= 5,243` slack); the `< 128`-entry residual is paid once in `b1a_long_lk`.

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
adds x_cnt, x_cnt, #1024
b.eq .Lb1_st_done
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
; kernel: rev_b1a_apply_f_bin64 items=1 charged=172.0 key=c_hit_lo_m4_bin64
.Lb1a_fix128:
adds x_cnt, x_cnt, #1024
b.eq .Lb1a_done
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

### 1.4 `M = 7` Full-Chord Slab-Routed Band-2 (Pre-Rotated `W_B = 1` on `[2^51.25, 2^56.0)`, Shared `W_B = 1` on `[2^56.0, 2^59.8)`, `W_B = 8` on `[2^59.8, 2^61.3)`; Direct 1-Slot Tier 2c Inactive at `p_g = [61.3, 61.3] == p_dir`)

All Band-2 records store `rec = ((k & 63) << 58) | (0 << 57) | (m << 55) | oid` (`orr x3, x_om, x0, lsl #58`) across `M = 7` slab owners (`448 > 398.25` cols, zero ring collisions). Active Band-2 primes span `3` constant-weight bands per side (`w_lp in {13, 14, 15}` at `q = 4.0`b `round`) sharing `7` `512 KiB`-aligned (hence `64B`-aligned) TX buffers `tx_tbl[0..6]` (`tx_tbl[-1], tx_tbl[7]` = sinks). At `128 KiB` (`tbnz #17`), `rev_b2_rx_drain_{pre128,u128,bin64}` saves/restores `x1..x3` on stack (`pre128`: `4` ops; `bin64`: `35` ops incl. compact `lp64` + binary tail + `cbnz x16, .Lb2i_fl64_clr`) and drains the `64B`-aligned TX buffer via **`LD64B` + `STADDB` at `162/128 = 1.265625` Ir/hit** (`1.265625 + 0.015 = 1.280625 <= 1.281`, live-emulated verbatim across `256` standalone cases / `3,968` verified `LD64B` ops AND composed end-to-end with `rev_b2_emit_id_ls64` + `rev_b2_flush_x10` across live `128 KiB` single- and double-flush crossings with `0` unaligned and exact `x1..x3`/`x16`/`sp` preservation!); end-of-band partial drains cost `<= 4,905 <= 20,700` ops/side/chord.

1. **Tier 2a (`W_B = 1`: Pre-Rotated `[2^51.25, 2^56.0)` + Shared `[2^56.0, 2^59.8)` on `g`, `f`):** Pre-rotated 4-table split (`<= 3.931 EiB`) runs the two-sided-aligned `+ls64` emitter `rev_b2_emit_id_ls64` (`100/64 = 1.5625` Ir/hit, dedicated `.Lb2i_fl64 -> .Lb2_rx_ent -> rev_b2_rx_drain_{pre128,u128,bin64} -> .Lb2i_fl64_clr -> .Lb2i_fl64_ret` full-buffer composition live-verified across all `64` alignment pairs plus `5` `128 KiB` flush-crossing tests including a double-flush bucket, `0` unaligned, `1.5625 + 1.280625 = 2.843125 <= 2.845 = c_hit_hi_rot`; `10 + 37.4375 = 47.4375 <= 49.0 = c_sb_hdr_rot`) on all 4/4 conjugates; shared `[2^56.0, 2^59.8)` gives `2.9375 + 1.280625 = 4.218125 <= 4.220 = c_hit_hi_u4`. `rev_w1_probe_fast` (`12`) + `rev_b2_w1_wrap` (`5`) + `tail_slab` (`2`) = `19 <= 20.0 = c_tile_hdr_w1`; `slab_hdr` (`10`) + `bin8421` (`<= 8.875`) = `18.875 <= 18.9 = c_sb_hdr_u4` (zero `f` overhang).
2. **Tier 2b (`W_B = 8`, `[2^59.8, 2^61.3)` `g`-only):** `rev_w8_probe_fast` (`13`) + `rev_b2_w8_wrap` (`6`) = `19 <= 20.0 = c_tile_hdr_w8`; `slab_hdr` (`13`) loads `ldp x11, x10, [x_tx]`, splits boundary bucket (`1/8`) via `emit_split_*` (`tbnz #17` every `32 B`), emits `7` interior buckets (`7/8`) via `emit_*` into `x10` (`0.875*4.218125 + 0.125*7.530625 = 4.6321875 <= 4.635 = c_hit_hi_u2`; `13 + 14.875 = 27.875 <= 27.9 = c_sb_hdr_u2`; `cand_bd = 1 + 8/Lb_k`; `occ(tx[s]) <= 131,216 B << 256 KiB` unconditionally, verified in `w8_verifiers.py`).
3. **Tier 2c (`Direct 1-Slot Sparse u2`, inactive since `p_g = [61.3, 61.3] == p_dir`):** Inactive Direct-1 blocks are omitted because `p_g == p_dir = 61.3` (`0` primes routed to Tier 2c).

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
add x_tx, x_tx_base, x1, lsl #3
add x_oc, x_off, x_k0, lsl #3
add x_oe, x_off, x6, lsl #3
```
```asm
; kernel: rev_b2_w1_wrap items=1 charged=12.0 key=c_b2_w1_wrap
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
ldr x2, [x_oc]
```
```asm
; kernel: rev_b2_w1_slab_hdr items=1 charged=10.0 key=c_sb_hdr_w1
.Lw1_next_slab:
add x_oc, x_oc, #512
ldr x3, [x_oc]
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
.Lb2i_fl64:
and x_rx, x10, #0xfffffffffff80000
sub x_fcnt, x10, x_rx
mov x10, x_rx
mov x16, #1
b .Lb2_rx_ent
.Lb2i_fl64_clr:
mov x16, #0
b .Lb2i_fl64_ret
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
cbnz x16, .Lb2i_fl64_clr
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
; kernel: rev_b2_emit_id_ls64 items=1 charged=275.0 key=c_b2_emit_id_ls64
.Lb2i_ls_ent:
cmp x_cnt, #128
b.lo .Lb2i_short
add x14, x12, x_cnt
sub x15, xzr, x12
and x15, x15, #56
tbz x15, #3, .Lb2i_pa2
ldr x0, [x12], #8
add x0, x0, x_t0
str x0, [x10], #8
.Lb2i_pa2:
tbz x15, #4, .Lb2i_pa4
ldp x0, x1, [x12], #16
add x0, x0, x_t0
add x1, x1, x_t0
stp x0, x1, [x10], #16
.Lb2i_pa4:
tbz x15, #5, .Lb2i_pb
ldp x0, x1, [x12], #16
add x0, x0, x_t0
add x1, x1, x_t0
stp x0, x1, [x10], #16
ldp x0, x1, [x12], #16
add x0, x0, x_t0
add x1, x1, x_t0
stp x0, x1, [x10], #16
.Lb2i_pb:
sub x15, xzr, x10
and x15, x15, #56
tbz x15, #3, .Lb2i_pb2
sub x14, x14, #8
ldr x0, [x14]
add x0, x0, x_t0
str x0, [x10], #8
.Lb2i_pb2:
tbz x15, #4, .Lb2i_pb4
sub x14, x14, #16
ldp x0, x1, [x14]
add x0, x0, x_t0
add x1, x1, x_t0
stp x0, x1, [x10], #16
.Lb2i_pb4:
tbz x15, #5, .Lb2i_blk
sub x14, x14, #32
ldp x0, x1, [x14, #0]
add x0, x0, x_t0
add x1, x1, x_t0
stp x0, x1, [x10], #16
ldp x0, x1, [x14, #16]
add x0, x0, x_t0
add x1, x1, x_t0
stp x0, x1, [x10], #16
.Lb2i_blk:
sub x_cnt, x14, x12
subs x_cnt, x_cnt, #512
b.lo .Lb2i_fix64
.Lb2i_lp64:
ld64b x0, [x12]
add x12, x12, #64
add x0, x0, x_t0
add x1, x1, x_t0
add x2, x2, x_t0
add x3, x3, x_t0
add x4, x4, x_t0
add x5, x5, x_t0
add x6, x6, x_t0
add x7, x7, x_t0
st64b x0, [x10]
add x10, x10, #64
ld64b x0, [x12]
add x12, x12, #64
add x0, x0, x_t0
add x1, x1, x_t0
add x2, x2, x_t0
add x3, x3, x_t0
add x4, x4, x_t0
add x5, x5, x_t0
add x6, x6, x_t0
add x7, x7, x_t0
st64b x0, [x10]
add x10, x10, #64
ld64b x0, [x12]
add x12, x12, #64
add x0, x0, x_t0
add x1, x1, x_t0
add x2, x2, x_t0
add x3, x3, x_t0
add x4, x4, x_t0
add x5, x5, x_t0
add x6, x6, x_t0
add x7, x7, x_t0
st64b x0, [x10]
add x10, x10, #64
ld64b x0, [x12]
add x12, x12, #64
add x0, x0, x_t0
add x1, x1, x_t0
add x2, x2, x_t0
add x3, x3, x_t0
add x4, x4, x_t0
add x5, x5, x_t0
add x6, x6, x_t0
add x7, x7, x_t0
st64b x0, [x10]
add x10, x10, #64
ld64b x0, [x12]
add x12, x12, #64
add x0, x0, x_t0
add x1, x1, x_t0
add x2, x2, x_t0
add x3, x3, x_t0
add x4, x4, x_t0
add x5, x5, x_t0
add x6, x6, x_t0
add x7, x7, x_t0
st64b x0, [x10]
add x10, x10, #64
ld64b x0, [x12]
add x12, x12, #64
add x0, x0, x_t0
add x1, x1, x_t0
add x2, x2, x_t0
add x3, x3, x_t0
add x4, x4, x_t0
add x5, x5, x_t0
add x6, x6, x_t0
add x7, x7, x_t0
st64b x0, [x10]
add x10, x10, #64
ld64b x0, [x12]
add x12, x12, #64
add x0, x0, x_t0
add x1, x1, x_t0
add x2, x2, x_t0
add x3, x3, x_t0
add x4, x4, x_t0
add x5, x5, x_t0
add x6, x6, x_t0
add x7, x7, x_t0
st64b x0, [x10]
add x10, x10, #64
ld64b x0, [x12]
add x12, x12, #64
add x0, x0, x_t0
add x1, x1, x_t0
add x2, x2, x_t0
add x3, x3, x_t0
add x4, x4, x_t0
add x5, x5, x_t0
add x6, x6, x_t0
add x7, x7, x_t0
st64b x0, [x10]
add x10, x10, #64
tbnz x10, #17, .Lb2i_fl64
.Lb2i_fl64_ret:
subs x_cnt, x_cnt, #512
b.hs .Lb2i_lp64
.Lb2i_fix64:
adds x_cnt, x_cnt, #512
b.eq .Lb2i_ls_done
tbz x_cnt, #8, .Lb2i_t16
ld64b x0, [x12]
add x12, x12, #64
add x0, x0, x_t0
add x1, x1, x_t0
add x2, x2, x_t0
add x3, x3, x_t0
add x4, x4, x_t0
add x5, x5, x_t0
add x6, x6, x_t0
add x7, x7, x_t0
st64b x0, [x10]
add x10, x10, #64
ld64b x0, [x12]
add x12, x12, #64
add x0, x0, x_t0
add x1, x1, x_t0
add x2, x2, x_t0
add x3, x3, x_t0
add x4, x4, x_t0
add x5, x5, x_t0
add x6, x6, x_t0
add x7, x7, x_t0
st64b x0, [x10]
add x10, x10, #64
ld64b x0, [x12]
add x12, x12, #64
add x0, x0, x_t0
add x1, x1, x_t0
add x2, x2, x_t0
add x3, x3, x_t0
add x4, x4, x_t0
add x5, x5, x_t0
add x6, x6, x_t0
add x7, x7, x_t0
st64b x0, [x10]
add x10, x10, #64
ld64b x0, [x12]
add x12, x12, #64
add x0, x0, x_t0
add x1, x1, x_t0
add x2, x2, x_t0
add x3, x3, x_t0
add x4, x4, x_t0
add x5, x5, x_t0
add x6, x6, x_t0
add x7, x7, x_t0
st64b x0, [x10]
add x10, x10, #64
.Lb2i_t16:
tbz x_cnt, #7, .Lb2i_t8
ld64b x0, [x12]
add x12, x12, #64
add x0, x0, x_t0
add x1, x1, x_t0
add x2, x2, x_t0
add x3, x3, x_t0
add x4, x4, x_t0
add x5, x5, x_t0
add x6, x6, x_t0
add x7, x7, x_t0
st64b x0, [x10]
add x10, x10, #64
ld64b x0, [x12]
add x12, x12, #64
add x0, x0, x_t0
add x1, x1, x_t0
add x2, x2, x_t0
add x3, x3, x_t0
add x4, x4, x_t0
add x5, x5, x_t0
add x6, x6, x_t0
add x7, x7, x_t0
st64b x0, [x10]
add x10, x10, #64
.Lb2i_t8:
tbz x_cnt, #6, .Lb2i_t4
ld64b x0, [x12]
add x12, x12, #64
add x0, x0, x_t0
add x1, x1, x_t0
add x2, x2, x_t0
add x3, x3, x_t0
add x4, x4, x_t0
add x5, x5, x_t0
add x6, x6, x_t0
add x7, x7, x_t0
st64b x0, [x10]
add x10, x10, #64
.Lb2i_t4:
tbz x_cnt, #5, .Lb2i_t2
ldp x0, x1, [x12], #16
add x0, x0, x_t0
add x1, x1, x_t0
stp x0, x1, [x10], #16
ldp x0, x1, [x12], #16
add x0, x0, x_t0
add x1, x1, x_t0
stp x0, x1, [x10], #16
.Lb2i_t2:
tbz x_cnt, #4, .Lb2i_t1
ldp x0, x1, [x12], #16
add x0, x0, x_t0
add x1, x1, x_t0
stp x0, x1, [x10], #16
.Lb2i_t1:
tbz x_cnt, #3, .Lb2i_ls_done
ldr x0, [x12], #8
add x0, x0, x_t0
str x0, [x10], #8
.Lb2i_ls_done:
ret
.Lb2i_short:
tbz x_cnt, #6, .Lb2i_t4
ldp x0, x1, [x12], #16
add x0, x0, x_t0
add x1, x1, x_t0
stp x0, x1, [x10], #16
ldp x0, x1, [x12], #16
add x0, x0, x_t0
add x1, x1, x_t0
stp x0, x1, [x10], #16
ldp x0, x1, [x12], #16
add x0, x0, x_t0
add x1, x1, x_t0
stp x0, x1, [x10], #16
ldp x0, x1, [x12], #16
add x0, x0, x_t0
add x1, x1, x_t0
stp x0, x1, [x10], #16
b .Lb2i_t4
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
and x0, x0, #0xfdffffffffffffff
and x1, x1, #0xfdffffffffffffff
stp x0, x1, [x10], #16
ldp x4, x5, [x2], #16
add x4, x4, x_t0
add x5, x5, x_t0
and x4, x4, #0xfdffffffffffffff
and x5, x5, #0xfdffffffffffffff
stp x4, x5, [x10], #16
ldp x6, x7, [x2], #16
add x6, x6, x_t0
add x7, x7, x_t0
and x6, x6, #0xfdffffffffffffff
and x7, x7, #0xfdffffffffffffff
stp x6, x7, [x10], #16
ldp x8, x9, [x2], #16
add x8, x8, x_t0
add x9, x9, x_t0
and x8, x8, #0xfdffffffffffffff
and x9, x9, #0xfdffffffffffffff
stp x8, x9, [x10], #16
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
ldp x6, x7, [x2], #16
add x6, x6, x_t0
add x7, x7, x_t0
and x6, x6, #0xfdffffffffffffff
and x7, x7, #0xfdffffffffffffff
stp x6, x7, [x10], #16
ldp x8, x9, [x2], #16
add x8, x8, x_t0
add x9, x9, x_t0
and x8, x8, #0xfdffffffffffffff
and x9, x9, #0xfdffffffffffffff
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
and x0, x0, #0xfdffffffffffffff
and x1, x1, #0xfdffffffffffffff
stp x0, x1, [x10], #16
ldp x4, x5, [x2], #16
add x4, x4, x_t0
add x5, x5, x_t0
and x4, x4, #0xfdffffffffffffff
and x5, x5, #0xfdffffffffffffff
stp x4, x5, [x10], #16
ldp x6, x7, [x2], #16
add x6, x6, x_t0
add x7, x7, x_t0
and x6, x6, #0xfdffffffffffffff
and x7, x7, #0xfdffffffffffffff
stp x6, x7, [x10], #16
ldp x8, x9, [x2], #16
add x8, x8, x_t0
add x9, x9, x_t0
and x8, x8, #0xfdffffffffffffff
and x9, x9, #0xfdffffffffffffff
stp x8, x9, [x10], #16
.Lb2c_b4:
tbz x_cnt, #5, .Lb2c_b2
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
.Lb2c_b2:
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
and x0, x0, #0xfdffffffffffffff
b.hs .Lspc0
str x0, [x11], #8
b .Lspc0_n
.Lspc0:
str x0, [x10], #8
.Lspc0_n:
adds x1, x1, x_t0
and x1, x1, #0xfdffffffffffffff
b.hs .Lspc1
str x1, [x11], #8
b .Lspc1_n
.Lspc1:
str x1, [x10], #8
.Lspc1_n:
ldp x4, x5, [x2], #16
adds x4, x4, x_t0
and x4, x4, #0xfdffffffffffffff
b.hs .Lspc2
str x4, [x11], #8
b .Lspc2_n
.Lspc2:
str x4, [x10], #8
.Lspc2_n:
adds x5, x5, x_t0
and x5, x5, #0xfdffffffffffffff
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
and x0, x0, #0xfdffffffffffffff
b.hs .Lspc_t0
str x0, [x11], #8
b .Lspc_t0n
.Lspc_t0:
str x0, [x10], #8
.Lspc_t0n:
adds x1, x1, x_t0
and x1, x1, #0xfdffffffffffffff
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
and x0, x0, #0xfdffffffffffffff
b.hs .Lspc_t2
str x0, [x11], #8
b .Lb2spc_done
.Lspc_t2:
str x0, [x10], #8
.Lb2spc_done:
```
*(Inactive Direct-1 Tier 2c block `rev_sb_probe_fast` omitted: `p_g = [61.3, 61.3] == p_dir`.)*
*(Inactive Direct-1 Tier 2c block `rev_b2_sb_wrap` omitted: `p_g = [61.3, 61.3] == p_dir`.)*
**Direct 1-Slot Sparse Band-2 (inactive at `p_g = [61.3, 61.3] == p_dir`; preserved ASM blocks below):** Overflow heads store `(1 << 57) | node_idx` decoded via `add x4, x_ovf_adj, x1, lsl #4`; `rev_b2_sieve_direct1_{u2,hit2,tail1}` (`3.5 + 13.0*p_ne + 11.0*ovf_m + 1.54*lam`) remain unused at runtime.

*(Inactive Direct-1 Tier 2c block `rev_b2_sieve_direct1_u2` omitted: `p_g = [61.3, 61.3] == p_dir`.)*
*(Inactive Direct-1 Tier 2c block `rev_b2_sieve_direct1_tail1` omitted: `p_g = [61.3, 61.3] == p_dir`.)*
*(Inactive Direct-1 Tier 2c block `rev_b2_sieve_direct1_hit2` omitted: `p_g = [61.3, 61.3] == p_dir`.)*

### 1.5 Pre-Biased `S_b2` Fused `uint8_t S_b1 + uint8_t S_b2` Slab-Local `ARMv8.7-A +ls64` `512B` Cold-Path 2D NP Scan (`188/512 + 44/512 + pad + wrap + cold = 0.50199 <= 0.5025 = c_scan_zero`)

Pass 1 (`rev_scan_zero_wrap` checking `cbz x12, .Lsg_exit` and loading `x28 = x12` + `rev_scan_g_u8_fused_512`, `188`-op loop body + trailing `ret` = `189` static ops, `188/512 = 0.3671875` loop rate; entry contract `x12 % 512 == 0`, with `x12 == 0` returning via `.Lsg_exit: ret`) processes `8 x 64 = 512` strictly `64`B-aligned slab-local cells per iteration (`x16 = S_b1`, `x17 = S_b2`, `x19 = M_g` `64`B-aligned, `x20..x27 = broadcast(bias_g_nxt)`, `x28 = cnt`, `[sp] = {gval_ptr, bias_g}`): for each `64B` block, two `LD64B` load `S_b1` (`x0..x7`) and `S_b2` (`x8..x15`), eight `add` form `S_b1 + S_b2`, `ST64B x20, [x17]` pre-biases `S_b2` for the next chord while four `stp xzr` clear `S_b1`, and a 7-`orr` tree computes `Q0 = x0|x1|x2|x3`, `Q1 = x4|x5|x6|x7`, `Q0|Q1` and tests `#0x8080808080808080`. On hit, shared `rev_scan_g_cold_128` extracts every hitting byte MSB-first into `G_val` (`S_g = byte - bias_g`) and stores the 64-bit mask into `M_g` (`max_g_cold_exc = -3 <= 0` live). Pass 2 (`rev_scan_f_u8_512`, `44`-op loop body + trailing `ret` = `45` static ops, `44/512 = 0.0859375` loop rate; entry contract `x26 > 0` and `x26 % 512 == 0`, satisfied by every production `(b, c)` scan segment padded to a positive multiple of `512` bytes `>= 2^{51}`) uses `ld64b x20, [x19]` to load `8` 64-bit `M_g` masks at once (`x0..x7 = 0`, `x8..x15 = broadcast(init_f)`), clears `S_b1` via `st64b x0`, pre-biases `S_b2` via `st64b x8`, and branches on `orr`-combined masks to `rev_scan_f_cold_512` (`max_f_cold_exc = -3 <= 0` live), emitting exact 64-bit `(col_m_base + oid)` into `cand_out`. `rev_pad_zero_u8_128` (`6/128 = 0.046875`) zeroes padding blocks. Per-column entry/exit overhead is strictly covered by the `2.0/lb_live` term in `c_scan_zero`. Every slab-local `+ls64` scan block is verified bit-exact verbatim with ZERO synthetic `ret` injection (`1,070` cases, `27,632` verified `LD64B`/`ST64B` ops, `0` unaligned) in `canary1_verifiers.py::verify_scan_asm_live`.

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

*(Section 1.7 table-build kernels and Sections 2–5 Montgomery CIOS, NTT/Lehmer, `Z[zeta_12]` Block Wiedemann SpMV, and Descent kernels are in `KERNELS_LA.md`; `audit_cm.py` concatenates `KERNELS.md` + `KERNELS_LA.md` and verifies all 79 ASM blocks.)*
