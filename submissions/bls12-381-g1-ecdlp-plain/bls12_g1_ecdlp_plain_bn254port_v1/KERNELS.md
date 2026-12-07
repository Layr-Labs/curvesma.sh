# Kernels (Raw-Opcode-Verified Scalar ARMv8.7-A `+ls64` with Disclosed `FEAT_LSE STADDB`/`STADD` & Slab-Local `FEAT_LS64 LD64B`/`ST64B`: `Arch4-K2-Lq075-ColdNP2D-NoDir1-Rot555-2D55bNTT3-M7-W1W8-Bit57-U8Fused-LS64Scan-Shoup61-Hex6`)

All hot-loop kernels use pure-scalar general-purpose-register ARMv8.7-A `+ls64` integer instructions (`-march=armv8.7-a+ls64 -mgeneral-regs-only`, `simd=0`, zero NEON/SVE, zero `DC ZVA`, zero `fp64`, zero `x18`, zero `x29`, zero `bl`/`blr` — all kernels are inline macros or leaf routines returning via `ret`), plus **four disclosed scalar atomic integer instructions** (`FEAT_LSE` `STADDB`/`STADD` and strictly slab-local 64B-aligned `FEAT_LS64` `LD64B`/`ST64B`), each priced at `1` scalar instruction = `1 / 20,000` units under `COST_MODEL.md` (explicit exploratory-v1 ISA-extension modelling assumption; Band-1a/Band-2 streaming, drain, and all cross-owner transfers remain 100% unchanged pure ARMv8.1-A):
- **`STADDB Ws, [Xn]`** (32-bit byte alias of `LDADDB Ws, WZR, [Xn]`; scalar registers; base-register `[Xn]` addressing only), used for `uint8_t` score updates on fused `S_b1` (`0.25 EiB`) and `S_b2[0..31]` (`8.00 EiB` per slab owner across `M = 15` collision-free chord slab owners) with zero wraparound (deterministically proved `<= 248 <= 255` on `g` at `4.00`b `round` with per-column odd-norm `B_{g,odd,max}(b, c)`-adaptive `T_g_lo(b, c) in [30, 115]` — realized `<= 245` at `sl_g_tgt = 428.0` — and `<= 190 <= 240 <= 255` on `f` at `4.00`b `round` from the Vandermonde limb ceiling `log2 |N_f| <= 720`, verified live in `audit_cm.py`).
- **`STADD Xs, [Xn]`** (64-bit alias of `LDADD Xs, XZR, [Xn]`; `[Xn]` addressing only), used exclusively for in-place `uint64_t pos[1..B]` byte-count accumulation during dense table build across ALL active primes `2^{33} <= p < 2^{61.3}` (`8 * N_{a,k} < 2^{61} << 2^{64}` -> overflow mathematically impossible!). All other `FEAT_LSE` opcodes (`LDADD*`, `STADDH`, `SWP*`, `CAS*`) remain forbidden.
- **`LD64B Xt, [Xn]`** & **`ST64B Xt, [Xn]`** (ARMv8.7-A DDI 0487 `FEAT_LS64` single-copy 64-byte scalar GPR load/store of 8 consecutive GPRs `Xt..Xt+7`, even `0 <= t <= 22`, `Xn` not in `{Xt..Xt+7}`, strictly 64-byte-aligned `Xn % 64 == 0`; `ST64BV`/`ST64BV0` remain forbidden). Used only inside the slab owner's own local `64`B-aligned Stage-1 scan loops (`rev_scan_g_u8_fused_256`, `rev_scan_f_u8_512` over `S_b1`, `S_b2`) and the Band-1a consumer `rev_b1a_apply_f_*` (read-only `LD64B` on the owner's `rx_buf`); no cross-owner transfer uses `LD64B`/`ST64B`.
- **Architectural & memory-system scope (`FEAT_LS64`):** All slab-local sieving score arrays (`S_b1`, `S_b2`) and the Band-1a chunk buffer `rx_buf` reside in a unified ARMv8.7-A `LS64`-capable coherent / Normal Non-Cacheable memory region supporting both `FEAT_LS64` (`LD64B`/`ST64B`, ARMv8.7-A DDI 0487) and `FEAT_LSE` (`STADDB`/`STADD`). Because `FEAT_LS64` is an optional ARMv8.7-A extension not present in baseline ARMv8.1-A / Valgrind 3.24.0 targets, pricing `LD64B`/`ST64B` at `1` architectural `Ir` per 64-byte scalar 8-GPR transfer on that region is an explicit exploratory-v1 ISA-extension modelling assumption.

## 1. Collection Kernels (`K = 2` Equal-`V_a` Radial Shells `bp = [1, 1]` + Complex-Place `L_{3/4}(b)` Ball + `M = 15` Full-Chord Slab Owners `480` Cols + Split-`p_rot` / 2-Tier Band-2 `W_B=1`/`W_B=8` + Assembled Slab-Local `ARMv8.7-A +ls64` Cold-Path 2D NP 2x/4x Scan)

Each shell `k in {0, 1}` owns `V_a,k = 0.4691 * 2^56 < 0.95 * 2^56` (`N_a,k = 4 * V_a,k = 2^56.908`, `stride = 56`, `bp = 1`). Under `K_{3/4}(R_{q,k})` (`R_{q,0} = 985.89`, `L_max = 391.25`, `|g_j| < 2^92.94`, `|f_j| < 2^89.10`), `M = 15` slab owners (`32` cols each, `480 >= 393 + 7`) hold an entire chord with zero cross-column collisions (`9.125 EiB` main arrays + `<= 0.0581 EiB` model max-bin `G_val` `<= 9.184 EiB`, or `<= 13.126 EiB < 16.000 EiB` with fixed `4.000 EiB` `G_val` + `20.5 MiB` scratch; Direct-1 Tier 2c inactive at `p_g = [61.3, 61.3] == p_dir`). Band-2 `g`-primes emit via `tx_tbl[-1..15]` before each slab applies Band-1a `g`-primes, runs `rev_scan_g_u8_fused_256` + `.Lhit64_g`, and clears `<= 7` overhang cols (`rev_pad_zero_u8_128`); Pass 2 (`f`, zero overhang) runs `rev_scan_f_u8_512` + `.Lhit128_f` testing `S_f + S_g >= T_g_lo(b, c) + 55` before refilling `S_b1` and clearing `S_b2`. Sequential shells keep peak tables `2^{116.466} B < 2^{120} B` and peak 1-owner build `9.931 EiB < 16.000 EiB`.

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
### 1.1 Band-1 Shared `k_t` Step & Pre-Based Bucket Header (`b1a_long_lk = 55.0`)
Each Band-1a prime `[2^33, 2^51.5)` owns its own dedicated `P64`-padded (`64B`-aligned bucket starts) pre-based flat table with `(1 << 57) | (((m - k_c) & 3) << 55) | oid` pre-baked across all 4 Galois conjugates `k_c in {0..3}` (ZERO runtime rotation ops in `rev_b1a_apply_f_u256`, ONE contiguous `64B`-aligned slice per residue `k_t`, exact on all 4/4 conjugates!). Pre-adding `flat_buf_base` into `off_ptr[k] = flat_buf_base + 8 * prefix_sum[k]` (rounded up to `64B` boundaries, `<= 56 B` padding/bucket billed explicitly in `m1a_bld = 2.727 EiB < 16.000 EiB` and `2^{116.466} B` global storage, plus `+2` alignment ops/bucket in `build_u`) eliminates per-bank base adjustments and `lsr #3` shifts (all byte counts `x_cnt = x_end - x_p = 8 * k` remain exact multiples of 8).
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
### 1.2 Shared `uint8_t S_b1` Band-1a (`[2^33, 2^51.5)`): `LD64B`/`ST64B` `256x` TX + `LD64B`/`STADDB` `256x` RX + Straight-Line `128-64-32-16-8-4-2-1` Binary Tail (`1.765625 <= 1.766` Ir/hit, Exact Worst-Case `b1a_long_lk = 54.6406 <= 55.0`)

Each Band-1a prime owns its own `P64`-padded (`64B`-aligned) flat table storing the exact pre-rotated 64-bit `uint8_t*` pointer `(1 << 57) | (((m - k_c) & 3) << 55) | oid` into `S_b1` (`1` `64B`-aligned slice per residue `k_t`). Per `<= 16 MiB` chunk the slab owner runs, with no calls, `rev_b1a_chunk_head` -> `rev_b1_stream_*` (`LD64B`/`ST64B` 64B-aligned transfer from `L_1a` to this owner's `64B`-aligned `rx_buf`, `130/256 = 0.5078125 <= 0.508`) -> `rev_b1a_chunk_mid` (`dmb ish`) -> `rev_b1a_apply_f_*` (`32 x (LD64B + ADD + 8 STADDB) + SUBS + B.HS = 322/256 = 1.2578125`) -> `rev_b1a_chunk_tail` = **`1.765625 <= 1.766` Ir/hit**. After the `256x` bulk loop, straight-line binary tail dispatch (`rev_b1_stream_bin128` `142` ops + `rev_b1a_apply_f_bin128` `331` ops testing bits `#10..#3` of `x_cnt = 8 * r`, `0 <= r < 256`) executes every remainder `r in 0..255`; each chunk adds `17` ops (`+1` once). `verify_b1a_ls64_live` executes this text verbatim for every `kl in 0..255` and multi-chunk buckets (`266` cases, `12,450` verified `LD64B`/`ST64B` ops, `0` unaligned): worst line excess **`54.6406 <= 55.0 = b1a_long_lk`** (incl. `6.0` step + `8.0` tagged-pointer header `rev_b1_bkt_hdr_cnt` decoding `off[k] = (L1a_base + start_k) | pad_bytes_k` -> exact genuine `8 * n_k` bytes, `0` padding words streamed or applied, end-to-end live-emulated across `266` buckets with `920` poison `0xDEADBEEFDEADBEEF` padding words untouched). Lines span `ceil(kl / 2^{21})` chunks; each adds those `17` ops (`<= 5,243` slack); the `< 64`-entry residual is paid once in `b1a_long_lk`.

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
; kernel: rev_b1_stream_pre256 items=1 charged=2.0 key=c_b1_stream_pre256
subs x_cnt,x_cnt,#2048
b.lo .Lb1s_fix256
```
```asm
; kernel: rev_b1_stream_u256 items=256 charged=0.508 key=c_b1_stream
.Lb1s256:
ld64b x0,[x_src]
st64b x0,[x_dst]
add x_src,x_src,#64
add x_dst,x_dst,#64
ld64b x0,[x_src]
st64b x0,[x_dst]
add x_src,x_src,#64
add x_dst,x_dst,#64
ld64b x0,[x_src]
st64b x0,[x_dst]
add x_src,x_src,#64
add x_dst,x_dst,#64
ld64b x0,[x_src]
st64b x0,[x_dst]
add x_src,x_src,#64
add x_dst,x_dst,#64
ld64b x0,[x_src]
st64b x0,[x_dst]
add x_src,x_src,#64
add x_dst,x_dst,#64
ld64b x0,[x_src]
st64b x0,[x_dst]
add x_src,x_src,#64
add x_dst,x_dst,#64
ld64b x0,[x_src]
st64b x0,[x_dst]
add x_src,x_src,#64
add x_dst,x_dst,#64
ld64b x0,[x_src]
st64b x0,[x_dst]
add x_src,x_src,#64
add x_dst,x_dst,#64
ld64b x0,[x_src]
st64b x0,[x_dst]
add x_src,x_src,#64
add x_dst,x_dst,#64
ld64b x0,[x_src]
st64b x0,[x_dst]
add x_src,x_src,#64
add x_dst,x_dst,#64
ld64b x0,[x_src]
st64b x0,[x_dst]
add x_src,x_src,#64
add x_dst,x_dst,#64
ld64b x0,[x_src]
st64b x0,[x_dst]
add x_src,x_src,#64
add x_dst,x_dst,#64
ld64b x0,[x_src]
st64b x0,[x_dst]
add x_src,x_src,#64
add x_dst,x_dst,#64
ld64b x0,[x_src]
st64b x0,[x_dst]
add x_src,x_src,#64
add x_dst,x_dst,#64
ld64b x0,[x_src]
st64b x0,[x_dst]
add x_src,x_src,#64
add x_dst,x_dst,#64
ld64b x0,[x_src]
st64b x0,[x_dst]
add x_src,x_src,#64
add x_dst,x_dst,#64
ld64b x0,[x_src]
st64b x0,[x_dst]
add x_src,x_src,#64
add x_dst,x_dst,#64
ld64b x0,[x_src]
st64b x0,[x_dst]
add x_src,x_src,#64
add x_dst,x_dst,#64
ld64b x0,[x_src]
st64b x0,[x_dst]
add x_src,x_src,#64
add x_dst,x_dst,#64
ld64b x0,[x_src]
st64b x0,[x_dst]
add x_src,x_src,#64
add x_dst,x_dst,#64
ld64b x0,[x_src]
st64b x0,[x_dst]
add x_src,x_src,#64
add x_dst,x_dst,#64
ld64b x0,[x_src]
st64b x0,[x_dst]
add x_src,x_src,#64
add x_dst,x_dst,#64
ld64b x0,[x_src]
st64b x0,[x_dst]
add x_src,x_src,#64
add x_dst,x_dst,#64
ld64b x0,[x_src]
st64b x0,[x_dst]
add x_src,x_src,#64
add x_dst,x_dst,#64
ld64b x0,[x_src]
st64b x0,[x_dst]
add x_src,x_src,#64
add x_dst,x_dst,#64
ld64b x0,[x_src]
st64b x0,[x_dst]
add x_src,x_src,#64
add x_dst,x_dst,#64
ld64b x0,[x_src]
st64b x0,[x_dst]
add x_src,x_src,#64
add x_dst,x_dst,#64
ld64b x0,[x_src]
st64b x0,[x_dst]
add x_src,x_src,#64
add x_dst,x_dst,#64
ld64b x0,[x_src]
st64b x0,[x_dst]
add x_src,x_src,#64
add x_dst,x_dst,#64
ld64b x0,[x_src]
st64b x0,[x_dst]
add x_src,x_src,#64
add x_dst,x_dst,#64
ld64b x0,[x_src]
st64b x0,[x_dst]
add x_src,x_src,#64
add x_dst,x_dst,#64
ld64b x0,[x_src]
st64b x0,[x_dst]
add x_src,x_src,#64
add x_dst,x_dst,#64
subs x_cnt,x_cnt,#2048
b.hs .Lb1s256
```
```asm
; kernel: rev_b1_stream_bin128 items=1 charged=142.0 key=c_b1_stream_bin128
.Lb1s_fix256:
adds x_cnt,x_cnt,#2048
b.eq .Lb1s_done
tbz x_cnt,#10,.Lb1sb64
ld64b x0,[x_src]
st64b x0,[x_dst]
add x_src,x_src,#64
add x_dst,x_dst,#64
ld64b x0,[x_src]
st64b x0,[x_dst]
add x_src,x_src,#64
add x_dst,x_dst,#64
ld64b x0,[x_src]
st64b x0,[x_dst]
add x_src,x_src,#64
add x_dst,x_dst,#64
ld64b x0,[x_src]
st64b x0,[x_dst]
add x_src,x_src,#64
add x_dst,x_dst,#64
ld64b x0,[x_src]
st64b x0,[x_dst]
add x_src,x_src,#64
add x_dst,x_dst,#64
ld64b x0,[x_src]
st64b x0,[x_dst]
add x_src,x_src,#64
add x_dst,x_dst,#64
ld64b x0,[x_src]
st64b x0,[x_dst]
add x_src,x_src,#64
add x_dst,x_dst,#64
ld64b x0,[x_src]
st64b x0,[x_dst]
add x_src,x_src,#64
add x_dst,x_dst,#64
ld64b x0,[x_src]
st64b x0,[x_dst]
add x_src,x_src,#64
add x_dst,x_dst,#64
ld64b x0,[x_src]
st64b x0,[x_dst]
add x_src,x_src,#64
add x_dst,x_dst,#64
ld64b x0,[x_src]
st64b x0,[x_dst]
add x_src,x_src,#64
add x_dst,x_dst,#64
ld64b x0,[x_src]
st64b x0,[x_dst]
add x_src,x_src,#64
add x_dst,x_dst,#64
ld64b x0,[x_src]
st64b x0,[x_dst]
add x_src,x_src,#64
add x_dst,x_dst,#64
ld64b x0,[x_src]
st64b x0,[x_dst]
add x_src,x_src,#64
add x_dst,x_dst,#64
ld64b x0,[x_src]
st64b x0,[x_dst]
add x_src,x_src,#64
add x_dst,x_dst,#64
ld64b x0,[x_src]
st64b x0,[x_dst]
add x_src,x_src,#64
add x_dst,x_dst,#64
.Lb1sb64:
tbz x_cnt,#9,.Lb1sb32
ld64b x0,[x_src]
st64b x0,[x_dst]
add x_src,x_src,#64
add x_dst,x_dst,#64
ld64b x0,[x_src]
st64b x0,[x_dst]
add x_src,x_src,#64
add x_dst,x_dst,#64
ld64b x0,[x_src]
st64b x0,[x_dst]
add x_src,x_src,#64
add x_dst,x_dst,#64
ld64b x0,[x_src]
st64b x0,[x_dst]
add x_src,x_src,#64
add x_dst,x_dst,#64
ld64b x0,[x_src]
st64b x0,[x_dst]
add x_src,x_src,#64
add x_dst,x_dst,#64
ld64b x0,[x_src]
st64b x0,[x_dst]
add x_src,x_src,#64
add x_dst,x_dst,#64
ld64b x0,[x_src]
st64b x0,[x_dst]
add x_src,x_src,#64
add x_dst,x_dst,#64
ld64b x0,[x_src]
st64b x0,[x_dst]
add x_src,x_src,#64
add x_dst,x_dst,#64
.Lb1sb32:
tbz x_cnt,#8,.Lb1sb16
ld64b x0,[x_src]
st64b x0,[x_dst]
add x_src,x_src,#64
add x_dst,x_dst,#64
ld64b x0,[x_src]
st64b x0,[x_dst]
add x_src,x_src,#64
add x_dst,x_dst,#64
ld64b x0,[x_src]
st64b x0,[x_dst]
add x_src,x_src,#64
add x_dst,x_dst,#64
ld64b x0,[x_src]
st64b x0,[x_dst]
add x_src,x_src,#64
add x_dst,x_dst,#64
.Lb1sb16:
tbz x_cnt,#7,.Lb1sb8
ld64b x0,[x_src]
st64b x0,[x_dst]
add x_src,x_src,#64
add x_dst,x_dst,#64
ld64b x0,[x_src]
st64b x0,[x_dst]
add x_src,x_src,#64
add x_dst,x_dst,#64
.Lb1sb8:
tbz x_cnt,#6,.Lb1sb4
ld64b x0,[x_src]
st64b x0,[x_dst]
add x_src,x_src,#64
add x_dst,x_dst,#64
.Lb1sb4:
tbz x_cnt,#5,.Lb1sb2
ldp x0,x1,[x_src],#16
stp x0,x1,[x_dst],#16
ldp x2,x3,[x_src],#16
stp x2,x3,[x_dst],#16
.Lb1sb2:
tbz x_cnt,#4,.Lb1sb1
ldp x0,x1,[x_src],#16
stp x0,x1,[x_dst],#16
.Lb1sb1:
tbz x_cnt,#3,.Lb1s_done
ldr x0,[x_src],#8
str x0,[x_dst],#8
.Lb1s_done:
```
```asm
; kernel: rev_b1a_chunk_mid items=1 charged=3.0 key=c_b1a_chunk_mid
dmb ish
mov x_p, x_rxb
mov x_cnt, x_chk
```
```asm
; kernel: rev_b1a_apply_pre256 items=1 charged=2.0 key=c_hit_lo_m4_pre256
subs x_cnt,x_cnt,#2048
b.lo .Lb1a_fix256
```
```asm
; kernel: rev_b1a_apply_f_u256 items=256 charged=1.258 key=c_hit_lo_m4_f
.Lb1af256:
ld64b x0,[x_p]
add x_p,x_p,#64
staddb w_lp,[x0]
staddb w_lp,[x1]
staddb w_lp,[x2]
staddb w_lp,[x3]
staddb w_lp,[x4]
staddb w_lp,[x5]
staddb w_lp,[x6]
staddb w_lp,[x7]
ld64b x0,[x_p]
add x_p,x_p,#64
staddb w_lp,[x0]
staddb w_lp,[x1]
staddb w_lp,[x2]
staddb w_lp,[x3]
staddb w_lp,[x4]
staddb w_lp,[x5]
staddb w_lp,[x6]
staddb w_lp,[x7]
ld64b x0,[x_p]
add x_p,x_p,#64
staddb w_lp,[x0]
staddb w_lp,[x1]
staddb w_lp,[x2]
staddb w_lp,[x3]
staddb w_lp,[x4]
staddb w_lp,[x5]
staddb w_lp,[x6]
staddb w_lp,[x7]
ld64b x0,[x_p]
add x_p,x_p,#64
staddb w_lp,[x0]
staddb w_lp,[x1]
staddb w_lp,[x2]
staddb w_lp,[x3]
staddb w_lp,[x4]
staddb w_lp,[x5]
staddb w_lp,[x6]
staddb w_lp,[x7]
ld64b x0,[x_p]
add x_p,x_p,#64
staddb w_lp,[x0]
staddb w_lp,[x1]
staddb w_lp,[x2]
staddb w_lp,[x3]
staddb w_lp,[x4]
staddb w_lp,[x5]
staddb w_lp,[x6]
staddb w_lp,[x7]
ld64b x0,[x_p]
add x_p,x_p,#64
staddb w_lp,[x0]
staddb w_lp,[x1]
staddb w_lp,[x2]
staddb w_lp,[x3]
staddb w_lp,[x4]
staddb w_lp,[x5]
staddb w_lp,[x6]
staddb w_lp,[x7]
ld64b x0,[x_p]
add x_p,x_p,#64
staddb w_lp,[x0]
staddb w_lp,[x1]
staddb w_lp,[x2]
staddb w_lp,[x3]
staddb w_lp,[x4]
staddb w_lp,[x5]
staddb w_lp,[x6]
staddb w_lp,[x7]
ld64b x0,[x_p]
add x_p,x_p,#64
staddb w_lp,[x0]
staddb w_lp,[x1]
staddb w_lp,[x2]
staddb w_lp,[x3]
staddb w_lp,[x4]
staddb w_lp,[x5]
staddb w_lp,[x6]
staddb w_lp,[x7]
ld64b x0,[x_p]
add x_p,x_p,#64
staddb w_lp,[x0]
staddb w_lp,[x1]
staddb w_lp,[x2]
staddb w_lp,[x3]
staddb w_lp,[x4]
staddb w_lp,[x5]
staddb w_lp,[x6]
staddb w_lp,[x7]
ld64b x0,[x_p]
add x_p,x_p,#64
staddb w_lp,[x0]
staddb w_lp,[x1]
staddb w_lp,[x2]
staddb w_lp,[x3]
staddb w_lp,[x4]
staddb w_lp,[x5]
staddb w_lp,[x6]
staddb w_lp,[x7]
ld64b x0,[x_p]
add x_p,x_p,#64
staddb w_lp,[x0]
staddb w_lp,[x1]
staddb w_lp,[x2]
staddb w_lp,[x3]
staddb w_lp,[x4]
staddb w_lp,[x5]
staddb w_lp,[x6]
staddb w_lp,[x7]
ld64b x0,[x_p]
add x_p,x_p,#64
staddb w_lp,[x0]
staddb w_lp,[x1]
staddb w_lp,[x2]
staddb w_lp,[x3]
staddb w_lp,[x4]
staddb w_lp,[x5]
staddb w_lp,[x6]
staddb w_lp,[x7]
ld64b x0,[x_p]
add x_p,x_p,#64
staddb w_lp,[x0]
staddb w_lp,[x1]
staddb w_lp,[x2]
staddb w_lp,[x3]
staddb w_lp,[x4]
staddb w_lp,[x5]
staddb w_lp,[x6]
staddb w_lp,[x7]
ld64b x0,[x_p]
add x_p,x_p,#64
staddb w_lp,[x0]
staddb w_lp,[x1]
staddb w_lp,[x2]
staddb w_lp,[x3]
staddb w_lp,[x4]
staddb w_lp,[x5]
staddb w_lp,[x6]
staddb w_lp,[x7]
ld64b x0,[x_p]
add x_p,x_p,#64
staddb w_lp,[x0]
staddb w_lp,[x1]
staddb w_lp,[x2]
staddb w_lp,[x3]
staddb w_lp,[x4]
staddb w_lp,[x5]
staddb w_lp,[x6]
staddb w_lp,[x7]
ld64b x0,[x_p]
add x_p,x_p,#64
staddb w_lp,[x0]
staddb w_lp,[x1]
staddb w_lp,[x2]
staddb w_lp,[x3]
staddb w_lp,[x4]
staddb w_lp,[x5]
staddb w_lp,[x6]
staddb w_lp,[x7]
ld64b x0,[x_p]
add x_p,x_p,#64
staddb w_lp,[x0]
staddb w_lp,[x1]
staddb w_lp,[x2]
staddb w_lp,[x3]
staddb w_lp,[x4]
staddb w_lp,[x5]
staddb w_lp,[x6]
staddb w_lp,[x7]
ld64b x0,[x_p]
add x_p,x_p,#64
staddb w_lp,[x0]
staddb w_lp,[x1]
staddb w_lp,[x2]
staddb w_lp,[x3]
staddb w_lp,[x4]
staddb w_lp,[x5]
staddb w_lp,[x6]
staddb w_lp,[x7]
ld64b x0,[x_p]
add x_p,x_p,#64
staddb w_lp,[x0]
staddb w_lp,[x1]
staddb w_lp,[x2]
staddb w_lp,[x3]
staddb w_lp,[x4]
staddb w_lp,[x5]
staddb w_lp,[x6]
staddb w_lp,[x7]
ld64b x0,[x_p]
add x_p,x_p,#64
staddb w_lp,[x0]
staddb w_lp,[x1]
staddb w_lp,[x2]
staddb w_lp,[x3]
staddb w_lp,[x4]
staddb w_lp,[x5]
staddb w_lp,[x6]
staddb w_lp,[x7]
ld64b x0,[x_p]
add x_p,x_p,#64
staddb w_lp,[x0]
staddb w_lp,[x1]
staddb w_lp,[x2]
staddb w_lp,[x3]
staddb w_lp,[x4]
staddb w_lp,[x5]
staddb w_lp,[x6]
staddb w_lp,[x7]
ld64b x0,[x_p]
add x_p,x_p,#64
staddb w_lp,[x0]
staddb w_lp,[x1]
staddb w_lp,[x2]
staddb w_lp,[x3]
staddb w_lp,[x4]
staddb w_lp,[x5]
staddb w_lp,[x6]
staddb w_lp,[x7]
ld64b x0,[x_p]
add x_p,x_p,#64
staddb w_lp,[x0]
staddb w_lp,[x1]
staddb w_lp,[x2]
staddb w_lp,[x3]
staddb w_lp,[x4]
staddb w_lp,[x5]
staddb w_lp,[x6]
staddb w_lp,[x7]
ld64b x0,[x_p]
add x_p,x_p,#64
staddb w_lp,[x0]
staddb w_lp,[x1]
staddb w_lp,[x2]
staddb w_lp,[x3]
staddb w_lp,[x4]
staddb w_lp,[x5]
staddb w_lp,[x6]
staddb w_lp,[x7]
ld64b x0,[x_p]
add x_p,x_p,#64
staddb w_lp,[x0]
staddb w_lp,[x1]
staddb w_lp,[x2]
staddb w_lp,[x3]
staddb w_lp,[x4]
staddb w_lp,[x5]
staddb w_lp,[x6]
staddb w_lp,[x7]
ld64b x0,[x_p]
add x_p,x_p,#64
staddb w_lp,[x0]
staddb w_lp,[x1]
staddb w_lp,[x2]
staddb w_lp,[x3]
staddb w_lp,[x4]
staddb w_lp,[x5]
staddb w_lp,[x6]
staddb w_lp,[x7]
ld64b x0,[x_p]
add x_p,x_p,#64
staddb w_lp,[x0]
staddb w_lp,[x1]
staddb w_lp,[x2]
staddb w_lp,[x3]
staddb w_lp,[x4]
staddb w_lp,[x5]
staddb w_lp,[x6]
staddb w_lp,[x7]
ld64b x0,[x_p]
add x_p,x_p,#64
staddb w_lp,[x0]
staddb w_lp,[x1]
staddb w_lp,[x2]
staddb w_lp,[x3]
staddb w_lp,[x4]
staddb w_lp,[x5]
staddb w_lp,[x6]
staddb w_lp,[x7]
ld64b x0,[x_p]
add x_p,x_p,#64
staddb w_lp,[x0]
staddb w_lp,[x1]
staddb w_lp,[x2]
staddb w_lp,[x3]
staddb w_lp,[x4]
staddb w_lp,[x5]
staddb w_lp,[x6]
staddb w_lp,[x7]
ld64b x0,[x_p]
add x_p,x_p,#64
staddb w_lp,[x0]
staddb w_lp,[x1]
staddb w_lp,[x2]
staddb w_lp,[x3]
staddb w_lp,[x4]
staddb w_lp,[x5]
staddb w_lp,[x6]
staddb w_lp,[x7]
ld64b x0,[x_p]
add x_p,x_p,#64
staddb w_lp,[x0]
staddb w_lp,[x1]
staddb w_lp,[x2]
staddb w_lp,[x3]
staddb w_lp,[x4]
staddb w_lp,[x5]
staddb w_lp,[x6]
staddb w_lp,[x7]
ld64b x0,[x_p]
add x_p,x_p,#64
staddb w_lp,[x0]
staddb w_lp,[x1]
staddb w_lp,[x2]
staddb w_lp,[x3]
staddb w_lp,[x4]
staddb w_lp,[x5]
staddb w_lp,[x6]
staddb w_lp,[x7]
subs x_cnt,x_cnt,#2048
b.hs .Lb1af256
```
```asm
; kernel: rev_b1a_apply_f_bin128 items=1 charged=331.0 key=c_hit_lo_m4_bin128
.Lb1a_fix256:
adds x_cnt,x_cnt,#2048
b.eq .Lb1a_done
tbz x_cnt,#10,.Lb1af_b64
ld64b x0,[x_p]
add x_p,x_p,#64
staddb w_lp,[x0]
staddb w_lp,[x1]
staddb w_lp,[x2]
staddb w_lp,[x3]
staddb w_lp,[x4]
staddb w_lp,[x5]
staddb w_lp,[x6]
staddb w_lp,[x7]
ld64b x0,[x_p]
add x_p,x_p,#64
staddb w_lp,[x0]
staddb w_lp,[x1]
staddb w_lp,[x2]
staddb w_lp,[x3]
staddb w_lp,[x4]
staddb w_lp,[x5]
staddb w_lp,[x6]
staddb w_lp,[x7]
ld64b x0,[x_p]
add x_p,x_p,#64
staddb w_lp,[x0]
staddb w_lp,[x1]
staddb w_lp,[x2]
staddb w_lp,[x3]
staddb w_lp,[x4]
staddb w_lp,[x5]
staddb w_lp,[x6]
staddb w_lp,[x7]
ld64b x0,[x_p]
add x_p,x_p,#64
staddb w_lp,[x0]
staddb w_lp,[x1]
staddb w_lp,[x2]
staddb w_lp,[x3]
staddb w_lp,[x4]
staddb w_lp,[x5]
staddb w_lp,[x6]
staddb w_lp,[x7]
ld64b x0,[x_p]
add x_p,x_p,#64
staddb w_lp,[x0]
staddb w_lp,[x1]
staddb w_lp,[x2]
staddb w_lp,[x3]
staddb w_lp,[x4]
staddb w_lp,[x5]
staddb w_lp,[x6]
staddb w_lp,[x7]
ld64b x0,[x_p]
add x_p,x_p,#64
staddb w_lp,[x0]
staddb w_lp,[x1]
staddb w_lp,[x2]
staddb w_lp,[x3]
staddb w_lp,[x4]
staddb w_lp,[x5]
staddb w_lp,[x6]
staddb w_lp,[x7]
ld64b x0,[x_p]
add x_p,x_p,#64
staddb w_lp,[x0]
staddb w_lp,[x1]
staddb w_lp,[x2]
staddb w_lp,[x3]
staddb w_lp,[x4]
staddb w_lp,[x5]
staddb w_lp,[x6]
staddb w_lp,[x7]
ld64b x0,[x_p]
add x_p,x_p,#64
staddb w_lp,[x0]
staddb w_lp,[x1]
staddb w_lp,[x2]
staddb w_lp,[x3]
staddb w_lp,[x4]
staddb w_lp,[x5]
staddb w_lp,[x6]
staddb w_lp,[x7]
ld64b x0,[x_p]
add x_p,x_p,#64
staddb w_lp,[x0]
staddb w_lp,[x1]
staddb w_lp,[x2]
staddb w_lp,[x3]
staddb w_lp,[x4]
staddb w_lp,[x5]
staddb w_lp,[x6]
staddb w_lp,[x7]
ld64b x0,[x_p]
add x_p,x_p,#64
staddb w_lp,[x0]
staddb w_lp,[x1]
staddb w_lp,[x2]
staddb w_lp,[x3]
staddb w_lp,[x4]
staddb w_lp,[x5]
staddb w_lp,[x6]
staddb w_lp,[x7]
ld64b x0,[x_p]
add x_p,x_p,#64
staddb w_lp,[x0]
staddb w_lp,[x1]
staddb w_lp,[x2]
staddb w_lp,[x3]
staddb w_lp,[x4]
staddb w_lp,[x5]
staddb w_lp,[x6]
staddb w_lp,[x7]
ld64b x0,[x_p]
add x_p,x_p,#64
staddb w_lp,[x0]
staddb w_lp,[x1]
staddb w_lp,[x2]
staddb w_lp,[x3]
staddb w_lp,[x4]
staddb w_lp,[x5]
staddb w_lp,[x6]
staddb w_lp,[x7]
ld64b x0,[x_p]
add x_p,x_p,#64
staddb w_lp,[x0]
staddb w_lp,[x1]
staddb w_lp,[x2]
staddb w_lp,[x3]
staddb w_lp,[x4]
staddb w_lp,[x5]
staddb w_lp,[x6]
staddb w_lp,[x7]
ld64b x0,[x_p]
add x_p,x_p,#64
staddb w_lp,[x0]
staddb w_lp,[x1]
staddb w_lp,[x2]
staddb w_lp,[x3]
staddb w_lp,[x4]
staddb w_lp,[x5]
staddb w_lp,[x6]
staddb w_lp,[x7]
ld64b x0,[x_p]
add x_p,x_p,#64
staddb w_lp,[x0]
staddb w_lp,[x1]
staddb w_lp,[x2]
staddb w_lp,[x3]
staddb w_lp,[x4]
staddb w_lp,[x5]
staddb w_lp,[x6]
staddb w_lp,[x7]
ld64b x0,[x_p]
add x_p,x_p,#64
staddb w_lp,[x0]
staddb w_lp,[x1]
staddb w_lp,[x2]
staddb w_lp,[x3]
staddb w_lp,[x4]
staddb w_lp,[x5]
staddb w_lp,[x6]
staddb w_lp,[x7]
.Lb1af_b64:
tbz x_cnt,#9,.Lb1af_b32
ld64b x0,[x_p]
add x_p,x_p,#64
staddb w_lp,[x0]
staddb w_lp,[x1]
staddb w_lp,[x2]
staddb w_lp,[x3]
staddb w_lp,[x4]
staddb w_lp,[x5]
staddb w_lp,[x6]
staddb w_lp,[x7]
ld64b x0,[x_p]
add x_p,x_p,#64
staddb w_lp,[x0]
staddb w_lp,[x1]
staddb w_lp,[x2]
staddb w_lp,[x3]
staddb w_lp,[x4]
staddb w_lp,[x5]
staddb w_lp,[x6]
staddb w_lp,[x7]
ld64b x0,[x_p]
add x_p,x_p,#64
staddb w_lp,[x0]
staddb w_lp,[x1]
staddb w_lp,[x2]
staddb w_lp,[x3]
staddb w_lp,[x4]
staddb w_lp,[x5]
staddb w_lp,[x6]
staddb w_lp,[x7]
ld64b x0,[x_p]
add x_p,x_p,#64
staddb w_lp,[x0]
staddb w_lp,[x1]
staddb w_lp,[x2]
staddb w_lp,[x3]
staddb w_lp,[x4]
staddb w_lp,[x5]
staddb w_lp,[x6]
staddb w_lp,[x7]
ld64b x0,[x_p]
add x_p,x_p,#64
staddb w_lp,[x0]
staddb w_lp,[x1]
staddb w_lp,[x2]
staddb w_lp,[x3]
staddb w_lp,[x4]
staddb w_lp,[x5]
staddb w_lp,[x6]
staddb w_lp,[x7]
ld64b x0,[x_p]
add x_p,x_p,#64
staddb w_lp,[x0]
staddb w_lp,[x1]
staddb w_lp,[x2]
staddb w_lp,[x3]
staddb w_lp,[x4]
staddb w_lp,[x5]
staddb w_lp,[x6]
staddb w_lp,[x7]
ld64b x0,[x_p]
add x_p,x_p,#64
staddb w_lp,[x0]
staddb w_lp,[x1]
staddb w_lp,[x2]
staddb w_lp,[x3]
staddb w_lp,[x4]
staddb w_lp,[x5]
staddb w_lp,[x6]
staddb w_lp,[x7]
ld64b x0,[x_p]
add x_p,x_p,#64
staddb w_lp,[x0]
staddb w_lp,[x1]
staddb w_lp,[x2]
staddb w_lp,[x3]
staddb w_lp,[x4]
staddb w_lp,[x5]
staddb w_lp,[x6]
staddb w_lp,[x7]
.Lb1af_b32:
tbz x_cnt,#8,.Lb1af_b16
ld64b x0,[x_p]
add x_p,x_p,#64
staddb w_lp,[x0]
staddb w_lp,[x1]
staddb w_lp,[x2]
staddb w_lp,[x3]
staddb w_lp,[x4]
staddb w_lp,[x5]
staddb w_lp,[x6]
staddb w_lp,[x7]
ld64b x0,[x_p]
add x_p,x_p,#64
staddb w_lp,[x0]
staddb w_lp,[x1]
staddb w_lp,[x2]
staddb w_lp,[x3]
staddb w_lp,[x4]
staddb w_lp,[x5]
staddb w_lp,[x6]
staddb w_lp,[x7]
ld64b x0,[x_p]
add x_p,x_p,#64
staddb w_lp,[x0]
staddb w_lp,[x1]
staddb w_lp,[x2]
staddb w_lp,[x3]
staddb w_lp,[x4]
staddb w_lp,[x5]
staddb w_lp,[x6]
staddb w_lp,[x7]
ld64b x0,[x_p]
add x_p,x_p,#64
staddb w_lp,[x0]
staddb w_lp,[x1]
staddb w_lp,[x2]
staddb w_lp,[x3]
staddb w_lp,[x4]
staddb w_lp,[x5]
staddb w_lp,[x6]
staddb w_lp,[x7]
.Lb1af_b16:
tbz x_cnt,#7,.Lb1af_b8
ld64b x0,[x_p]
add x_p,x_p,#64
staddb w_lp,[x0]
staddb w_lp,[x1]
staddb w_lp,[x2]
staddb w_lp,[x3]
staddb w_lp,[x4]
staddb w_lp,[x5]
staddb w_lp,[x6]
staddb w_lp,[x7]
ld64b x0,[x_p]
add x_p,x_p,#64
staddb w_lp,[x0]
staddb w_lp,[x1]
staddb w_lp,[x2]
staddb w_lp,[x3]
staddb w_lp,[x4]
staddb w_lp,[x5]
staddb w_lp,[x6]
staddb w_lp,[x7]
.Lb1af_b8:
tbz x_cnt,#6,.Lb1af_b4
ld64b x0,[x_p]
add x_p,x_p,#64
staddb w_lp,[x0]
staddb w_lp,[x1]
staddb w_lp,[x2]
staddb w_lp,[x3]
staddb w_lp,[x4]
staddb w_lp,[x5]
staddb w_lp,[x6]
staddb w_lp,[x7]
.Lb1af_b4:
tbz x_cnt,#5,.Lb1af_b2
ldp x0,x1,[x_p],#16
staddb w_lp,[x0]
staddb w_lp,[x1]
ldp x2,x3,[x_p],#16
staddb w_lp,[x2]
staddb w_lp,[x3]
.Lb1af_b2:
tbz x_cnt,#4,.Lb1af_b1
ldp x0,x1,[x_p],#16
staddb w_lp,[x0]
staddb w_lp,[x1]
.Lb1af_b1:
tbz x_cnt,#3,.Lb1a_done
ldr x0,[x_p],#8
staddb w_lp,[x0]
.Lb1a_done:
```
```asm
; kernel: rev_b1a_chunk_tail items=1 charged=2.0 key=c_b1a_chunk_tail
subs x_rem, x_rem, x_chk
b.ne .Lb1_chk_lp
.Lb1_empty:
```

### 1.4 `M = 15` Full-Chord Slab-Routed Band-2 (Pre-Rotated `W_B = 1` on `[2^51.5, 2^55.5)`, Shared `W_B = 1` on `[2^55.5, 2^60.0)`, `W_B = 8` on `[2^60.0, 2^61.3)`; Direct 1-Slot Tier 2c Inactive at `p_g = [61.3, 61.3] == p_dir`)

All Band-2 records store `rec = ((k & 63) << 58) | (0 << 57) | (m << 55) | oid` (`orr x3, x_om, x0, lsl #58`) across `M = 7` slab owners (`448 > 398.25` cols, zero ring collisions). Active Band-2 primes span `3` constant-weight bands per side (`w_lp in {13, 14, 15}` at `q = 4.0`b `round`) sharing `7` `512 KiB`-aligned (hence `64B`-aligned) TX buffers `tx_tbl[0..6]` (`tx_tbl[-1], tx_tbl[7]` = sinks). At `128 KiB` (`tbnz #17`), `rev_b2_rx_drain_{pre256,u256,tail8}` saves/restores `x1..x3` on stack (`pre256`: `4` ops; `tail8`: `34` ops) and drains the `64B`-aligned TX buffer via **`LD64B` + `STADDB` at `322/256 = 1.2578125` Ir/hit** (`1.2578125 + 0.015 = 1.2728125 <= 1.273`, live-emulated verbatim across `257` cases `0..256` with `0` unaligned and exact `x1..x3` preservation!); end-of-band partial drains cost `<= 4,905 <= 20,700` ops/side/chord.

1. **Tier 2a (`W_B = 1`: Pre-Rotated `[2^51.5, 2^55.5)` + Shared `[2^55.5, 2^60.0)` on `g`, `f`):** Pre-rotated 4-table split (`<= 3.345 EiB`) calls `rev_b2_emit_id_u16` on all 4/4 conjugates (`3.4603125 <= 3.461 = c_hit_hi_rot`); shared `[2^55.5, 2^60.0)` gives `4.2103125 <= 4.211 = c_hit_hi_u4`. `rev_w1_probe_fast` (`12`) + `rev_b2_w1_wrap` (`5`) + `tail_slab` (`2`) = `19 <= 20.0 = c_tile_hdr_w1`; `slab_hdr` (`11`) + `bin8421` (`<= 8.875`) = `19.875 <= 19.9 = c_sb_hdr_u4` (zero `f` overhang).
2. **Tier 2b (`W_B = 8`, `[2^60.0, 2^61.3)` `g`-only):** `rev_w8_probe_fast` (`13`) + `rev_b2_w8_wrap` (`6`) = `19 <= 20.0 = c_tile_hdr_w8`; `slab_hdr` (`16`) loads `ldp x11, x10, [x_tx]`, splits boundary bucket (`1/8`) via `emit_split_*` (`tbnz #17` every `32 B`), emits `7` interior buckets (`7/8`) via `emit_*` into `x10` (`4.624375 <= 4.625 = c_hit_hi_u2`; `30.875 <= 30.9 = c_sb_hdr_u2`; `cand_bd = 1 + 8/Lb_k`; `occ(tx[s]) <= 131,216 B << 256 KiB` unconditionally, verified in `w8_verifiers.py`).
3. **Tier 2c (`Direct 1-Slot Sparse u2`, inactive since `p_g = [61.3, 61.3] == p_dir`):** Preserved ASM blocks below (`rev_sb_probe_fast`, `rev_b2_sb_wrap`, `rev_b2_sieve_direct1_{u2,hit2,tail1}`, `c_tile_hdr = 18.0`, `3.5 + 13.0*p_ne + 11.0*ovf_m + 1.54*lam`) remain unused at runtime.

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
; kernel: rev_b2_w1_slab_hdr items=1 charged=11.0 key=c_sb_hdr_w1
.Lw1_next_slab:
ldr x2, [x_oc]
ldr x3, [x_oc, #512]
add x_oc, x_oc, #512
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
; kernel: rev_b2_rx_drain_pre256 items=1 charged=4.0 key=c_b2_rx_drain_pre256
stp x1, x2, [sp, #-32]!
str x3, [sp, #16]
subs x_fcnt, x_fcnt, #2048
b.lo .Lb2d_fix256
```
```asm
; kernel: rev_b2_rx_drain_u256 items=256 charged=1.258 key=c_b2_rx_drain_u256
.Lb2d256:
ld64b x0,[x_rx]
add x_rx,x_rx,#64
staddb w_lp,[x0]
staddb w_lp,[x1]
staddb w_lp,[x2]
staddb w_lp,[x3]
staddb w_lp,[x4]
staddb w_lp,[x5]
staddb w_lp,[x6]
staddb w_lp,[x7]
ld64b x0,[x_rx]
add x_rx,x_rx,#64
staddb w_lp,[x0]
staddb w_lp,[x1]
staddb w_lp,[x2]
staddb w_lp,[x3]
staddb w_lp,[x4]
staddb w_lp,[x5]
staddb w_lp,[x6]
staddb w_lp,[x7]
ld64b x0,[x_rx]
add x_rx,x_rx,#64
staddb w_lp,[x0]
staddb w_lp,[x1]
staddb w_lp,[x2]
staddb w_lp,[x3]
staddb w_lp,[x4]
staddb w_lp,[x5]
staddb w_lp,[x6]
staddb w_lp,[x7]
ld64b x0,[x_rx]
add x_rx,x_rx,#64
staddb w_lp,[x0]
staddb w_lp,[x1]
staddb w_lp,[x2]
staddb w_lp,[x3]
staddb w_lp,[x4]
staddb w_lp,[x5]
staddb w_lp,[x6]
staddb w_lp,[x7]
ld64b x0,[x_rx]
add x_rx,x_rx,#64
staddb w_lp,[x0]
staddb w_lp,[x1]
staddb w_lp,[x2]
staddb w_lp,[x3]
staddb w_lp,[x4]
staddb w_lp,[x5]
staddb w_lp,[x6]
staddb w_lp,[x7]
ld64b x0,[x_rx]
add x_rx,x_rx,#64
staddb w_lp,[x0]
staddb w_lp,[x1]
staddb w_lp,[x2]
staddb w_lp,[x3]
staddb w_lp,[x4]
staddb w_lp,[x5]
staddb w_lp,[x6]
staddb w_lp,[x7]
ld64b x0,[x_rx]
add x_rx,x_rx,#64
staddb w_lp,[x0]
staddb w_lp,[x1]
staddb w_lp,[x2]
staddb w_lp,[x3]
staddb w_lp,[x4]
staddb w_lp,[x5]
staddb w_lp,[x6]
staddb w_lp,[x7]
ld64b x0,[x_rx]
add x_rx,x_rx,#64
staddb w_lp,[x0]
staddb w_lp,[x1]
staddb w_lp,[x2]
staddb w_lp,[x3]
staddb w_lp,[x4]
staddb w_lp,[x5]
staddb w_lp,[x6]
staddb w_lp,[x7]
ld64b x0,[x_rx]
add x_rx,x_rx,#64
staddb w_lp,[x0]
staddb w_lp,[x1]
staddb w_lp,[x2]
staddb w_lp,[x3]
staddb w_lp,[x4]
staddb w_lp,[x5]
staddb w_lp,[x6]
staddb w_lp,[x7]
ld64b x0,[x_rx]
add x_rx,x_rx,#64
staddb w_lp,[x0]
staddb w_lp,[x1]
staddb w_lp,[x2]
staddb w_lp,[x3]
staddb w_lp,[x4]
staddb w_lp,[x5]
staddb w_lp,[x6]
staddb w_lp,[x7]
ld64b x0,[x_rx]
add x_rx,x_rx,#64
staddb w_lp,[x0]
staddb w_lp,[x1]
staddb w_lp,[x2]
staddb w_lp,[x3]
staddb w_lp,[x4]
staddb w_lp,[x5]
staddb w_lp,[x6]
staddb w_lp,[x7]
ld64b x0,[x_rx]
add x_rx,x_rx,#64
staddb w_lp,[x0]
staddb w_lp,[x1]
staddb w_lp,[x2]
staddb w_lp,[x3]
staddb w_lp,[x4]
staddb w_lp,[x5]
staddb w_lp,[x6]
staddb w_lp,[x7]
ld64b x0,[x_rx]
add x_rx,x_rx,#64
staddb w_lp,[x0]
staddb w_lp,[x1]
staddb w_lp,[x2]
staddb w_lp,[x3]
staddb w_lp,[x4]
staddb w_lp,[x5]
staddb w_lp,[x6]
staddb w_lp,[x7]
ld64b x0,[x_rx]
add x_rx,x_rx,#64
staddb w_lp,[x0]
staddb w_lp,[x1]
staddb w_lp,[x2]
staddb w_lp,[x3]
staddb w_lp,[x4]
staddb w_lp,[x5]
staddb w_lp,[x6]
staddb w_lp,[x7]
ld64b x0,[x_rx]
add x_rx,x_rx,#64
staddb w_lp,[x0]
staddb w_lp,[x1]
staddb w_lp,[x2]
staddb w_lp,[x3]
staddb w_lp,[x4]
staddb w_lp,[x5]
staddb w_lp,[x6]
staddb w_lp,[x7]
ld64b x0,[x_rx]
add x_rx,x_rx,#64
staddb w_lp,[x0]
staddb w_lp,[x1]
staddb w_lp,[x2]
staddb w_lp,[x3]
staddb w_lp,[x4]
staddb w_lp,[x5]
staddb w_lp,[x6]
staddb w_lp,[x7]
ld64b x0,[x_rx]
add x_rx,x_rx,#64
staddb w_lp,[x0]
staddb w_lp,[x1]
staddb w_lp,[x2]
staddb w_lp,[x3]
staddb w_lp,[x4]
staddb w_lp,[x5]
staddb w_lp,[x6]
staddb w_lp,[x7]
ld64b x0,[x_rx]
add x_rx,x_rx,#64
staddb w_lp,[x0]
staddb w_lp,[x1]
staddb w_lp,[x2]
staddb w_lp,[x3]
staddb w_lp,[x4]
staddb w_lp,[x5]
staddb w_lp,[x6]
staddb w_lp,[x7]
ld64b x0,[x_rx]
add x_rx,x_rx,#64
staddb w_lp,[x0]
staddb w_lp,[x1]
staddb w_lp,[x2]
staddb w_lp,[x3]
staddb w_lp,[x4]
staddb w_lp,[x5]
staddb w_lp,[x6]
staddb w_lp,[x7]
ld64b x0,[x_rx]
add x_rx,x_rx,#64
staddb w_lp,[x0]
staddb w_lp,[x1]
staddb w_lp,[x2]
staddb w_lp,[x3]
staddb w_lp,[x4]
staddb w_lp,[x5]
staddb w_lp,[x6]
staddb w_lp,[x7]
ld64b x0,[x_rx]
add x_rx,x_rx,#64
staddb w_lp,[x0]
staddb w_lp,[x1]
staddb w_lp,[x2]
staddb w_lp,[x3]
staddb w_lp,[x4]
staddb w_lp,[x5]
staddb w_lp,[x6]
staddb w_lp,[x7]
ld64b x0,[x_rx]
add x_rx,x_rx,#64
staddb w_lp,[x0]
staddb w_lp,[x1]
staddb w_lp,[x2]
staddb w_lp,[x3]
staddb w_lp,[x4]
staddb w_lp,[x5]
staddb w_lp,[x6]
staddb w_lp,[x7]
ld64b x0,[x_rx]
add x_rx,x_rx,#64
staddb w_lp,[x0]
staddb w_lp,[x1]
staddb w_lp,[x2]
staddb w_lp,[x3]
staddb w_lp,[x4]
staddb w_lp,[x5]
staddb w_lp,[x6]
staddb w_lp,[x7]
ld64b x0,[x_rx]
add x_rx,x_rx,#64
staddb w_lp,[x0]
staddb w_lp,[x1]
staddb w_lp,[x2]
staddb w_lp,[x3]
staddb w_lp,[x4]
staddb w_lp,[x5]
staddb w_lp,[x6]
staddb w_lp,[x7]
ld64b x0,[x_rx]
add x_rx,x_rx,#64
staddb w_lp,[x0]
staddb w_lp,[x1]
staddb w_lp,[x2]
staddb w_lp,[x3]
staddb w_lp,[x4]
staddb w_lp,[x5]
staddb w_lp,[x6]
staddb w_lp,[x7]
ld64b x0,[x_rx]
add x_rx,x_rx,#64
staddb w_lp,[x0]
staddb w_lp,[x1]
staddb w_lp,[x2]
staddb w_lp,[x3]
staddb w_lp,[x4]
staddb w_lp,[x5]
staddb w_lp,[x6]
staddb w_lp,[x7]
ld64b x0,[x_rx]
add x_rx,x_rx,#64
staddb w_lp,[x0]
staddb w_lp,[x1]
staddb w_lp,[x2]
staddb w_lp,[x3]
staddb w_lp,[x4]
staddb w_lp,[x5]
staddb w_lp,[x6]
staddb w_lp,[x7]
ld64b x0,[x_rx]
add x_rx,x_rx,#64
staddb w_lp,[x0]
staddb w_lp,[x1]
staddb w_lp,[x2]
staddb w_lp,[x3]
staddb w_lp,[x4]
staddb w_lp,[x5]
staddb w_lp,[x6]
staddb w_lp,[x7]
ld64b x0,[x_rx]
add x_rx,x_rx,#64
staddb w_lp,[x0]
staddb w_lp,[x1]
staddb w_lp,[x2]
staddb w_lp,[x3]
staddb w_lp,[x4]
staddb w_lp,[x5]
staddb w_lp,[x6]
staddb w_lp,[x7]
ld64b x0,[x_rx]
add x_rx,x_rx,#64
staddb w_lp,[x0]
staddb w_lp,[x1]
staddb w_lp,[x2]
staddb w_lp,[x3]
staddb w_lp,[x4]
staddb w_lp,[x5]
staddb w_lp,[x6]
staddb w_lp,[x7]
ld64b x0,[x_rx]
add x_rx,x_rx,#64
staddb w_lp,[x0]
staddb w_lp,[x1]
staddb w_lp,[x2]
staddb w_lp,[x3]
staddb w_lp,[x4]
staddb w_lp,[x5]
staddb w_lp,[x6]
staddb w_lp,[x7]
ld64b x0,[x_rx]
add x_rx,x_rx,#64
staddb w_lp,[x0]
staddb w_lp,[x1]
staddb w_lp,[x2]
staddb w_lp,[x3]
staddb w_lp,[x4]
staddb w_lp,[x5]
staddb w_lp,[x6]
staddb w_lp,[x7]
subs x_fcnt,x_fcnt,#2048
b.hs .Lb2d256
```
```asm
; kernel: rev_b2_rx_drain_tail8 items=1 charged=36.0 key=c_b2_rx_drain_tail8
.Lb2d_fix256:
adds x_fcnt,x_fcnt,#2048
b.eq .Lb2d_done
subs x_fcnt,x_fcnt,#64
b.lo .Lb2d_b4
.Lb2d8:
ld64b x0,[x_rx]
add x_rx,x_rx,#64
staddb w_lp,[x0]
staddb w_lp,[x1]
staddb w_lp,[x2]
staddb w_lp,[x3]
staddb w_lp,[x4]
staddb w_lp,[x5]
staddb w_lp,[x6]
staddb w_lp,[x7]
subs x_fcnt,x_fcnt,#64
b.hs .Lb2d8
.Lb2d_b4:
adds x_fcnt,x_fcnt,#64
b.eq .Lb2d_done
tbz x_fcnt,#5,.Lb2d_b2
ldp x0,x4,[x_rx],#16
staddb w_lp,[x0]
staddb w_lp,[x4]
ldp x5,x6,[x_rx],#16
staddb w_lp,[x5]
staddb w_lp,[x6]
.Lb2d_b2:
tbz x_fcnt,#4,.Lb2d_b1
ldp x0,x4,[x_rx],#16
staddb w_lp,[x0]
staddb w_lp,[x4]
.Lb2d_b1:
tbz x_fcnt,#3,.Lb2d_done
ldr x0,[x_rx],#8
staddb w_lp,[x0]
.Lb2d_done:
ldr x3, [sp, #16]
ldp x1, x2, [sp], #32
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
; kernel: rev_b2_w8_slab_hdr items=1 charged=16.0 key=c_sb_hdr_w8
.Lw8_next_slab:
ldp x2, x3, [x_off]
ldr x8, [x_off, #64]
add x_off, x_off, #64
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
```asm
; kernel: rev_sb_probe_fast items=1 charged=13.0 key=c_tile_hdr_probe
cbz x_lb, .Lsd1_done
lsr x4, x_k0, #6
and x0, x_k0, #63
sub x0, x_col0, x0
asr x1, x0, #6
add x_tx, x_tx_base, x1, lsl #3
lsl x0, x0, #58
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
lsr x6, x6, #6
sub x21, x6, x4
subs x21, x21, #1
b.lo .Lsd1_tail1
```
**Direct 1-Slot Sparse Band-2 (inactive at `p_g = [61.3, 61.3] == p_dir`; preserved ASM blocks below):** Overflow heads store `(1 << 57) | node_idx` decoded via `add x4, x_ovf_adj, x1, lsl #4`; `rev_b2_sieve_direct1_{u2,hit2,tail1}` (`3.5 + 13.0*p_ne + 11.0*ovf_m + 1.54*lam`) remain unused at runtime.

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
tbnz x1, #57, .Lsd1_ovf_t
adds x1, x1, x_t0
cset x6, hs
and x1, x1, #0xfdffffffffffffff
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
and x5, x5, #0xfdffffffffffffff
b.hs .Lsd1_ovf_thi
str x5, [x10], #8
tbnz x10, #17, .Lsd1_flt_lo
b .Lsd1_ovf_tc
.Lsd1_ovf_thi:
str x5, [x11], #8
tbnz x11, #17, .Lsd1_flt_hi
.Lsd1_ovf_tc:
tbnz x1, #57, .Lsd1_ovf_tlp
adds x1, x1, x_t0
and x1, x1, #0xfdffffffffffffff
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
tbnz x1, #57, .Lsd1_ovf0
adds x1, x1, x_t0
cset x6, hs
and x1, x1, #0xfdffffffffffffff
ldr x7, [x_tx, x6, lsl #3]
str x1, [x7], #8
str x7, [x_tx, x6, lsl #3]
tbnz x7, #17, .Lsd1_fl0
.Lsd1_b1:
cmn x2, #1
b.eq .Lsd1_next2
tbnz x2, #57, .Lsd1_ovf1
adds x2, x2, x_t0
csinc x6, x_one, x_one, lo
and x2, x2, #0xfdffffffffffffff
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
and x5, x5, #0xfdffffffffffffff
b.hs .Lsd1_ovf0_hi
str x5, [x10], #8
tbnz x10, #17, .Lsd1_fl0_lo
b .Lsd1_ovf0_c
.Lsd1_ovf0_hi:
str x5, [x11], #8
tbnz x11, #17, .Lsd1_fl0_hi
.Lsd1_ovf0_c:
tbnz x1, #57, .Lsd1_ovf0_lp
adds x1, x1, x_t0
and x1, x1, #0xfdffffffffffffff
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
and x5, x5, #0xfdffffffffffffff
b.hs .Lsd1_ovf1_hi
str x5, [x10], #8
tbnz x10, #17, .Lsd1_fl1_lo
b .Lsd1_ovf1_c
.Lsd1_ovf1_hi:
str x5, [x11], #8
tbnz x11, #17, .Lsd1_fl1_hi
.Lsd1_ovf1_c:
tbnz x2, #57, .Lsd1_ovf1_lp
adds x2, x2, x_t0
and x2, x2, #0xfdffffffffffffff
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

### 1.5 Fused `uint8_t S_b1 + uint8_t S_b2` Slab-Local `ARMv8.7-A +ls64` 2x/4x Cold-Path 2D NP Scan (`94/256 + 18/512 + 46/512 + pad(18/512) + wrap + cold = 0.52917 <= 0.5300 = c_scan_zero`)

Pass 1 (`rev_scan_zero_wrap` checking `cbz x12, .Lsg_exit` and loading `x28 = x12` + `rev_scan_g_u8_fused_256`, `94`-op loop body + trailing `ret` = `95` static ops, `94/256 = 0.3671875` loop rate, followed by dedicated `ST64B` `S_b2` zeroing `rev_zero_b2_512` at `18/512 = 0.03515625` in `KERNELS_NTT.md`; entry contract `x12 % 256 == 0`, with `x12 == 0` returning via `.Lsg_exit: ret`) processes `4 x 64` strictly `64`B-aligned slab-local cells per iteration (`x16 = S_b1`, `x17 = S_b2`, `x19 = M_g` `64`B-aligned, `x20..x27 = broadcast(bias_g_nxt)`, `x28 = cnt`, `[sp] = {gval_ptr, bias_g}`): two `LD64B` load `S_b1` (`x0..x7`) and `S_b2` (`x8..x15`), eight `add` form `S_b1 + S_b2`, `ST64B x20, [x16]` refills `S_b1`, `add x17, x17, #64` advances `S_b2` (cleared via `rev_zero_b2_512` `ST64B` at `18/512` Ir/cell), and a 7-`orr` tree computes `Q0 = x0|x1|x2|x3`, `Q1 = x4|x5|x6|x7`, `Q0|Q1` and tests `#0x8080808080808080`. On hit, shared `rev_scan_g_cold_128` (`129` static ops; unconditional dynamic overhead `<= 23` ops/hit-64B-block `+ 16` ops/hit, returning via 2-bit `x19` dispatch with ZERO `bl`) extracts every hitting byte MSB-first into `G_val` (`S_g = byte - bias_g`) and stores the 64-bit mask into `M_g`. Pass 2 (`rev_scan_f_u8_512`, `46`-op loop body + trailing `ret` = `47` static ops, `46/512 = 0.08984375` loop rate; entry contract `x26 > 0` and `x26 % 512 == 0`, satisfied by every production `(b, c)` scan segment padded to a positive multiple of `512` bytes `>= 2^{51}`) keeps `x0..x7 = broadcast(init_f)`, `x8..x15 = 0`, `x20 = b1_base - col_m_base`, `x21 = f_b1`, `x22 = f_b2`, `x23 = M_g`, `x24 = G_val`, `x25 = cand_out`, `x26 = cnt`, `w27 = T_jw(b, c)`, `x28 = 1<<63`; each 128-cell block checks `M_g` and refills/clears via `4` `ST64B` ops before advancing. Shared `rev_scan_f_cold_128` (`41` static ops; unconditional `<= 9` ops/hit-128B-block `+ 15` ops/g-hit, restoring `x13=x14=x15=0` before 2-bit `x23` dispatch) tests `S_f + S_g >= T_jw` in matching MSB-first order and emits exact 64-bit `(col_m_base + oid)` into `cand_out`. Per-column entry/exit overhead (`4`-op `rev_scan_zero_wrap` + `1`-op `g` `ret` + `1`-op `f` `ret` = `6` ops/segment, even at a 512-cell minimum `6/512 = 0.01172 < 0.02169 = 2.0/lb_live`) is strictly covered by the `2.0/lb_live` term in `c_scan_zero`. Every slab-local `+ls64` scan block is verified bit-exact verbatim with ZERO synthetic `ret` injection (including `x12 = 0`, `Xn % 64 == 0`, even `t <= 22`, `Xn not in Xt..Xt+7`, and dynamic op bounds counting `ret`) in `canary1_verifiers.py::verify_scan_asm_live`.

```asm
; kernel: rev_scan_zero_wrap items=1 charged=4.0 key=c_scan_zero_wrap
cbz x12, .Lsg_exit
mov x28, x12
b .Lsg_loop256
.Lsg_exit:
ret
```
```asm
; kernel: rev_scan_g_u8_fused_256 items=256 charged=0.372 key=c_scan_g_raw
.Lsg_loop256:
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
str xzr, [x19], #8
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
str xzr, [x19], #8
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
str xzr, [x19], #8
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
; kernel: rev_scan_f_u8_512 items=512 charged=0.092 key=c_scan_f_raw
.Lsf_loop512:
ldp x16, x17, [x23], #16
orr x19, x16, x17
cbnz x19, .Lhit128_f
.Lsf_ref0:
st64b x0, [x21]
add x21, x21, #64
st64b x0, [x21]
add x21, x21, #64
st64b x8, [x22]
add x22, x22, #64
st64b x8, [x22]
add x22, x22, #64
ldp x16, x17, [x23], #16
orr x19, x16, x17
cbnz x19, .Lhit128_f
.Lsf_ref1:
st64b x0, [x21]
add x21, x21, #64
st64b x0, [x21]
add x21, x21, #64
st64b x8, [x22]
add x22, x22, #64
st64b x8, [x22]
add x22, x22, #64
ldp x16, x17, [x23], #16
orr x19, x16, x17
cbnz x19, .Lhit128_f
.Lsf_ref2:
st64b x0, [x21]
add x21, x21, #64
st64b x0, [x21]
add x21, x21, #64
st64b x8, [x22]
add x22, x22, #64
st64b x8, [x22]
add x22, x22, #64
ldp x16, x17, [x23], #16
orr x19, x16, x17
cbnz x19, .Lhit128_f
.Lsf_ref3:
st64b x0, [x21]
add x21, x21, #64
st64b x0, [x21]
add x21, x21, #64
st64b x8, [x22]
add x22, x22, #64
st64b x8, [x22]
add x22, x22, #64
subs x26, x26, #512
b.ne .Lsf_loop512
ret
```
```asm
; kernel: rev_scan_f_cold_128 items=1 charged=41.0 key=c_scan_f_cold_static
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
ldrb w14, [x22, x15]
add w19, w19, w14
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
ldrb w14, [x22, x15]
add w19, w19, w14
ldrb w14, [x24], #1
add w19, w19, w14
cmp w19, w27
b.lo .Lhf_hi_sk
add x15, x13, x15
str x15, [x25], #8
.Lhf_hi_sk:
cbnz x17, .Lhf_hi_lp
.Lhf_done:
mov x13, #0
mov x14, #0
mov x15, #0
tbnz x23, #5, .Lhf_r12
tbnz x23, #4, .Lsf_ref0
b .Lsf_ref3
.Lhf_r12:
tbnz x23, #4, .Lsf_ref2
b .Lsf_ref1
```
```asm
; kernel: rev_pad_zero_u8_128 items=128 charged=0.080 key=c_pad_zero_raw
.Lpad128:
stp xzr, xzr, [x_b2, #16]
stp xzr, xzr, [x_b2, #32]
stp xzr, xzr, [x_b2, #48]
stp xzr, xzr, [x_b2, #64]
stp xzr, xzr, [x_b2, #80]
stp xzr, xzr, [x_b2, #96]
stp xzr, xzr, [x_b2, #112]
stp xzr, xzr, [x_b2], #128
subs x_cnt, x_cnt, #128
b.ne .Lpad128
```

*(Section 1.7 table-build kernels and Sections 2–5 Montgomery CIOS, NTT/Lehmer, `Z[zeta_12]` Block Wiedemann SpMV, and Descent kernels are in `KERNELS_LA.md`; `audit_cm.py` concatenates `KERNELS.md` + `KERNELS_LA.md` and verifies all 91 ASM blocks across `KERNELS.md`, `KERNELS_LA.md`, and `KERNELS_NTT.md`.)*
