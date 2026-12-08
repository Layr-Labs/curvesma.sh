# Stage-3 Direct-Fold Block Wiedemann, `/12` Orbit `chi`-SpMV & 61-Bit Harvey/Shoup NTT3 Pure-Scalar ARMv8.7-A (+ls64) Kernels (`KERNELS_LA.md`)

All 9 Stage-3 / NTT3 kernels compile cleanly with `/usr/bin/clang -O3 -arch arm64 -march=armv8.7-a+ls64 -mgeneral-regs-only -Wall -Wextra -Werror`.
Every kernel is live-emulated in `verify_kernels.py` with strict `owner_id` LS64 isolation and callee-saved/SP verification.

## Exact `/12` Character-Weighted 6-Bucket Signed-Byte + 3-Horner `chi` SpMV & `c_row_chi = 2000.0` Breakdown
- **Algebraic `/12` Orbit Representation (`chi = p mod r = u mod r`):** On BLS12-381 (`r = u^4 - u^2 + 1 = Phi_12(u)`), `chi` is a primitive 12th root of unity in `F_r^*` satisfying **`chi^6 == -1`**, **`chi^4 == chi^2 - 1`**, and **`chi^5 == chi^3 - chi (mod r)`**. Every nonzero `(col, v * chi^j)` (`|v| in 1..255`, `j in 0..11`) folds `j in {6..11}` to `j' = j - 6 in {0..5}` with exact sign flip (`v -> -v`) and is grouped into **6 half-orbit buckets** `j' = 0..5` (zero extra rows/columns). During Stage-3 Markowitz merging, row linear combinations in `Z[zeta_12]` reduce modulo `chi^6 = -1`, expand any same-column multi-term sum (e.g. `1 + chi`) into separate signed terms across buckets `0..5`, reject any merge yielding a bucket coefficient `|v| > 255`, and charge the expanded bucket-term count in `W_row_cap = 24.0`. Within each bucket `j'`, the 4 signed-byte SpMV run kernels (`+1, -1, +c, -c`, `c in 1..255` via `ldrb`) accumulate 2 bundled vectors into biased 5-limb accumulators `A_{j'}` (`init = 2^32 * R_BLS`, stride `80 B`, `480 B` L1 scratchpad/core). Each row stores `24 x uint16_t = 48 B` of bucket-run counts (`112 B = 14 u64` total header/row, explicitly billed in both `mat_owner` RAM — incl. the `+112 B` per-owner max-row allowance — and `_df_csr_stream_pure_tx`).
- **Per-Vec-Row Budget (`c_row_chi = 2000.0 Ir/vec-row`: live-emulated `1227` combiner + `591` analytical caller allowance = `1818.0 <= 2000.0`, `>= 182 Ir` headroom):** Explicitly covers ALL work outside the inner run loops and fused fold call:
  1. *Analytical caller allowance — bucket init:* Initialize 6 biased 5-limb accumulators (`2^32 * R_BLS`, 30 u64 stores/vec): **`<= 45 Ir/vec-row`**;
  2. *Analytical caller allowance — worst-case 24-run dispatch & pro/epi/tail:* Even if ALL 24 runs (6 buckets x 4 signs) are simultaneously non-empty: 24 header count checks/call setups (`<= 72 Ir/vec`) + 12 unit-run pro/epi & worst-case `cnt % 8 = 7` tail surcharge (`<= 258 Ir/vec`) + 12 general-run pro/epi (`<= 180 Ir/vec`) = **`<= 510 Ir/vec-row`**;
  3. *Live-emulated compiled ARM64 kernel* **`_spmv_chi12_combine_bls12`**: 6 biased 5-limb buckets -> 4 cyclotomic basis accumulators `B_0..B_3` -> 3-Horner `chi_mont` multiply + 4 fused 5->4 CIOS reductions mod `R_BLS` -> canonical `y_row in [0, R_BLS - 1]` = **`1227 Ir/vec-row` exact constant time** (live-emulated on full 12-conjugate 255-bit rows!);
  4. *Analytical caller allowance — fold header:* Loading the 6-bit sign mask, precomputed `D_row` pointer, and `p_abs[0..5]` fold header: **`<= 36 Ir/vec-row`**;
  - **Total:** `1227` (live-emulated) `+ 591` (analytical caller allowance) `= 1818.0 <= 2000.0 Ir/vec-row` billed!
- **Precomputed Row-Invariant Inputs:** The 6 surplus dot products `y_surp[0..5]` and their negations `(R_BLS - y_surp[j]) mod R_BLS` are computed ONCE per Krylov step (`6` rows total, amortized `0` per `c_live` row), and `D_row` is stored in Montgomery form once at setup.
- **`_df_fold_p6_128_and_drow_bls12`:** Executes all 6 signed `128b x 255b` MACs, `y_row` addition, exact 7->4 CIOS reduction mod `R_BLS`, and `D_row` CIOS Montgomery multiply in **one single call** (`711 Ir/row` exact measured, `720.0 Ir/row` billed).

### `_df_unit_run_8x2_pos_ls64` (144 words, charged=6.375, ls64=1, dmb=0)

Positive `+1` unit-weight SpMV run across 2 bundled 255-bit vectors (`102 / 16 = 6.375 <= 6.40 Ir/vec-entry`) using owner-local `ld64b` on `X[]` into biased 5-limb accumulators (`init = 2^32 * R_BLS`).

```asm
; kernel: _df_unit_run_8x2_pos_ls64 words=144 charged=6.375 ls64=1 dmb=0
; opcodes: 0xa9bd53f3 0xa9015bf5 0xa90263f7 0xaa0003f3 0xaa0103f4 0xaa0203f5 0xaa0303f8 0xa9402708
; opcodes: 0xa9412f0a 0xf940130c 0xa942bb0d 0xa943c30f 0xf9402711 0xf1002294 0x54000ce3 0xa8c15e76
; opcodes: 0x8b1602b6 0xf83fd2c0 0xab000108 0xba010129 0xba02014a 0xba03016b 0x9a1f018c 0xab0401ad
; opcodes: 0xba0501ce 0xba0601ef 0xba070210 0x9a1f0231 0x8b1702b7 0xf83fd2e0 0xab000108 0xba010129
; opcodes: 0xba02014a 0xba03016b 0x9a1f018c 0xab0401ad 0xba0501ce 0xba0601ef 0xba070210 0x9a1f0231
; opcodes: 0xa8c15e76 0x8b1602b6 0xf83fd2c0 0xab000108 0xba010129 0xba02014a 0xba03016b 0x9a1f018c
; opcodes: 0xab0401ad 0xba0501ce 0xba0601ef 0xba070210 0x9a1f0231 0x8b1702b7 0xf83fd2e0 0xab000108
; opcodes: 0xba010129 0xba02014a 0xba03016b 0x9a1f018c 0xab0401ad 0xba0501ce 0xba0601ef 0xba070210
; opcodes: 0x9a1f0231 0xa8c15e76 0x8b1602b6 0xf83fd2c0 0xab000108 0xba010129 0xba02014a 0xba03016b
; opcodes: 0x9a1f018c 0xab0401ad 0xba0501ce 0xba0601ef 0xba070210 0x9a1f0231 0x8b1702b7 0xf83fd2e0
; opcodes: 0xab000108 0xba010129 0xba02014a 0xba03016b 0x9a1f018c 0xab0401ad 0xba0501ce 0xba0601ef
; opcodes: 0xba070210 0x9a1f0231 0xa8c15e76 0x8b1602b6 0xf83fd2c0 0xab000108 0xba010129 0xba02014a
; opcodes: 0xba03016b 0x9a1f018c 0xab0401ad 0xba0501ce 0xba0601ef 0xba070210 0x9a1f0231 0x8b1702b7
; opcodes: 0xf83fd2e0 0xab000108 0xba010129 0xba02014a 0xba03016b 0x9a1f018c 0xab0401ad 0xba0501ce
; opcodes: 0xba0601ef 0xba070210 0x9a1f0231 0xf1002294 0x54fff362 0xb1002294 0x54000200 0xf8408676
; opcodes: 0x8b1602b6 0xf83fd2c0 0xab000108 0xba010129 0xba02014a 0xba03016b 0x9a1f018c 0xab0401ad
; opcodes: 0xba0501ce 0xba0601ef 0xba070210 0x9a1f0231 0xf1000694 0x54fffe41 0xa9002708 0xa9012f0a
; opcodes: 0xf900130c 0xa902bb0d 0xa903c30f 0xf9002711 0xa94263f7 0xa9415bf5 0xa8c353f3 0xd65f03c0
  stp x19, x20, [sp, #-0x30]!
  stp x21, x22, [sp, #0x10]
  stp x23, x24, [sp, #0x20]
  mov x19, x0
  mov x20, x1
  mov x21, x2
  mov x24, x3
  ldp x8, x9, [x24]
  ldp x10, x11, [x24, #0x10]
  ldr x12, [x24, #0x20]
  ldp x13, x14, [x24, #0x28]
  ldp x15, x16, [x24, #0x38]
  ldr x17, [x24, #0x48]
  subs x20, x20, #0x8
  b.lo 0x1d4
  ldp x22, x23, [x19], #0x10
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
; ... remaining unrolled/cold-block instructions encoded in full in opcodes above ...
  subs x20, x20, #0x1
  b.ne 0x1dc
  stp x8, x9, [x24]
  stp x10, x11, [x24, #0x10]
  str x12, [x24, #0x20]
  stp x13, x14, [x24, #0x28]
  stp x15, x16, [x24, #0x38]
  str x17, [x24, #0x48]
  ldp x23, x24, [sp, #0x20]
  ldp x21, x22, [sp, #0x10]
  ldp x19, x20, [sp], #0x30
  ret
```

### `_df_unit_run_8x2_neg_ls64` (144 words, charged=6.375, ls64=1, dmb=0)

Negative `-1` unit-weight SpMV run across 2 bundled vectors (`102 / 16 = 6.375 <= 6.40 Ir/vec-entry`, exact borrow-propagating `subs`/`sbcs`/`sbc` on biased 5-limb accumulators).

```asm
; kernel: _df_unit_run_8x2_neg_ls64 words=144 charged=6.375 ls64=1 dmb=0
; opcodes: 0xa9bd53f3 0xa9015bf5 0xa90263f7 0xaa0003f3 0xaa0103f4 0xaa0203f5 0xaa0303f8 0xa9402708
; opcodes: 0xa9412f0a 0xf940130c 0xa942bb0d 0xa943c30f 0xf9402711 0xf1002294 0x54000ce3 0xa8c15e76
; opcodes: 0x8b1602b6 0xf83fd2c0 0xeb000108 0xfa010129 0xfa02014a 0xfa03016b 0xda1f018c 0xeb0401ad
; opcodes: 0xfa0501ce 0xfa0601ef 0xfa070210 0xda1f0231 0x8b1702b7 0xf83fd2e0 0xeb000108 0xfa010129
; opcodes: 0xfa02014a 0xfa03016b 0xda1f018c 0xeb0401ad 0xfa0501ce 0xfa0601ef 0xfa070210 0xda1f0231
; opcodes: 0xa8c15e76 0x8b1602b6 0xf83fd2c0 0xeb000108 0xfa010129 0xfa02014a 0xfa03016b 0xda1f018c
; opcodes: 0xeb0401ad 0xfa0501ce 0xfa0601ef 0xfa070210 0xda1f0231 0x8b1702b7 0xf83fd2e0 0xeb000108
; opcodes: 0xfa010129 0xfa02014a 0xfa03016b 0xda1f018c 0xeb0401ad 0xfa0501ce 0xfa0601ef 0xfa070210
; opcodes: 0xda1f0231 0xa8c15e76 0x8b1602b6 0xf83fd2c0 0xeb000108 0xfa010129 0xfa02014a 0xfa03016b
; opcodes: 0xda1f018c 0xeb0401ad 0xfa0501ce 0xfa0601ef 0xfa070210 0xda1f0231 0x8b1702b7 0xf83fd2e0
; opcodes: 0xeb000108 0xfa010129 0xfa02014a 0xfa03016b 0xda1f018c 0xeb0401ad 0xfa0501ce 0xfa0601ef
; opcodes: 0xfa070210 0xda1f0231 0xa8c15e76 0x8b1602b6 0xf83fd2c0 0xeb000108 0xfa010129 0xfa02014a
; opcodes: 0xfa03016b 0xda1f018c 0xeb0401ad 0xfa0501ce 0xfa0601ef 0xfa070210 0xda1f0231 0x8b1702b7
; opcodes: 0xf83fd2e0 0xeb000108 0xfa010129 0xfa02014a 0xfa03016b 0xda1f018c 0xeb0401ad 0xfa0501ce
; opcodes: 0xfa0601ef 0xfa070210 0xda1f0231 0xf1002294 0x54fff362 0xb1002294 0x54000200 0xf8408676
; opcodes: 0x8b1602b6 0xf83fd2c0 0xeb000108 0xfa010129 0xfa02014a 0xfa03016b 0xda1f018c 0xeb0401ad
; opcodes: 0xfa0501ce 0xfa0601ef 0xfa070210 0xda1f0231 0xf1000694 0x54fffe41 0xa9002708 0xa9012f0a
; opcodes: 0xf900130c 0xa902bb0d 0xa903c30f 0xf9002711 0xa94263f7 0xa9415bf5 0xa8c353f3 0xd65f03c0
  stp x19, x20, [sp, #-0x30]!
  stp x21, x22, [sp, #0x10]
  stp x23, x24, [sp, #0x20]
  mov x19, x0
  mov x20, x1
  mov x21, x2
  mov x24, x3
  ldp x8, x9, [x24]
  ldp x10, x11, [x24, #0x10]
  ldr x12, [x24, #0x20]
  ldp x13, x14, [x24, #0x28]
  ldp x15, x16, [x24, #0x38]
  ldr x17, [x24, #0x48]
  subs x20, x20, #0x8
  b.lo 0x414
  ldp x22, x23, [x19], #0x10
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
; ... remaining unrolled/cold-block instructions encoded in full in opcodes above ...
  subs x20, x20, #0x1
  b.ne 0x41c
  stp x8, x9, [x24]
  stp x10, x11, [x24, #0x10]
  str x12, [x24, #0x20]
  stp x13, x14, [x24, #0x28]
  stp x15, x16, [x24, #0x38]
  str x17, [x24, #0x48]
  ldp x23, x24, [sp, #0x20]
  ldp x21, x22, [sp, #0x10]
  ldp x19, x20, [sp], #0x30
  ret
```

### `_df_gen_run_2vec_pos_ls64` (69 words, charged=21.0, ls64=1, dmb=0)

Positive `+c` (`c in [1..255]`) general-coefficient SpMV run across 2 bundled vectors (`42 / 2 = 21.00 Ir/vec-entry`).

```asm
; kernel: _df_gen_run_2vec_pos_ls64 words=69 charged=21.0 ls64=1 dmb=0
; opcodes: 0xa9bb53f3 0xa9015bf5 0xa90263f7 0xa9036bf9 0xa90473fb 0xaa0003f3 0xaa0103f4 0xaa0203f5
; opcodes: 0xaa0303f6 0xaa0403f7 0xb40006b5 0xa94026e8 0xa9412eea 0xf94012ec 0xa942baed 0xa943c2ef
; opcodes: 0xf94026f1 0xf8408678 0x38401699 0x8b1802d8 0xf83fd300 0x9b197c1a 0x9b197c3b 0x9b197c5c
; opcodes: 0x9b197c78 0xab1a0108 0xba1b0129 0xba1c014a 0xba18016b 0x9a1f018c 0x9bd97c1a 0x9bd97c3b
; opcodes: 0x9bd97c5c 0x9bd97c78 0xab1a0129 0xba1b014a 0xba1c016b 0x9a18018c 0x9b197c9a 0x9b197cbb
; opcodes: 0x9b197cdc 0x9b197cf8 0xab1a01ad 0xba1b01ce 0xba1c01ef 0xba180210 0x9a1f0231 0x9bd97c9a
; opcodes: 0x9bd97cbb 0x9bd97cdc 0x9bd97cf8 0xab1a01ce 0xba1b01ef 0xba1c0210 0x9a180231 0xf10006b5
; opcodes: 0x54fffb21 0xa90026e8 0xa9012eea 0xf90012ec 0xa902baed 0xa903c2ef 0xf90026f1 0xa94473fb
; opcodes: 0xa9436bf9 0xa94263f7 0xa9415bf5 0xa8c553f3 0xd65f03c0
  stp x19, x20, [sp, #-0x50]!
  stp x21, x22, [sp, #0x10]
  stp x23, x24, [sp, #0x20]
  stp x25, x26, [sp, #0x30]
  stp x27, x28, [sp, #0x40]
  mov x19, x0
  mov x20, x1
  mov x21, x2
  mov x22, x3
  mov x23, x4
  cbz x21, 0x57c
  ldp x8, x9, [x23]
  ldp x10, x11, [x23, #0x10]
  ldr x12, [x23, #0x20]
  ldp x13, x14, [x23, #0x28]
  ldp x15, x16, [x23, #0x38]
  ldr x17, [x23, #0x48]
  ldr x24, [x19], #0x8
  ldrb w25, [x20], #0x1
  add x24, x22, x24
  ld64b x0, [x24]
  mul x26, x0, x25
  mul x27, x1, x25
  mul x28, x2, x25
  mul x24, x3, x25
  adds x8, x8, x26
  adcs x9, x9, x27
  adcs x10, x10, x28
  adcs x11, x11, x24
  adc x12, x12, xzr
  umulh x26, x0, x25
  umulh x27, x1, x25
  umulh x28, x2, x25
  umulh x24, x3, x25
  adds x9, x9, x26
  adcs x10, x10, x27
  adcs x11, x11, x28
  adc x12, x12, x24
  mul x26, x4, x25
  mul x27, x5, x25
  mul x28, x6, x25
  mul x24, x7, x25
  adds x13, x13, x26
  adcs x14, x14, x27
  adcs x15, x15, x28
  adcs x16, x16, x24
  adc x17, x17, xzr
  umulh x26, x4, x25
  umulh x27, x5, x25
  umulh x28, x6, x25
  umulh x24, x7, x25
  adds x14, x14, x26
  adcs x15, x15, x27
  adcs x16, x16, x28
  adc x17, x17, x24
  subs x21, x21, #0x1
  b.ne 0x4c4
  stp x8, x9, [x23]
  stp x10, x11, [x23, #0x10]
  str x12, [x23, #0x20]
  stp x13, x14, [x23, #0x28]
  stp x15, x16, [x23, #0x38]
  str x17, [x23, #0x48]
  ldp x27, x28, [sp, #0x40]
  ldp x25, x26, [sp, #0x30]
  ldp x23, x24, [sp, #0x20]
  ldp x21, x22, [sp, #0x10]
  ldp x19, x20, [sp], #0x50
  ret
```

### `_df_gen_run_2vec_neg_ls64` (69 words, charged=21.0, ls64=1, dmb=0)

Negative `-c` (`c in [1..255]`) general-coefficient SpMV run across 2 bundled vectors (`42 / 2 = 21.00 Ir/vec-entry`, exact `subs`/`sbcs`/`sbc` on biased 5-limb accumulators).

```asm
; kernel: _df_gen_run_2vec_neg_ls64 words=69 charged=21.0 ls64=1 dmb=0
; opcodes: 0xa9bb53f3 0xa9015bf5 0xa90263f7 0xa9036bf9 0xa90473fb 0xaa0003f3 0xaa0103f4 0xaa0203f5
; opcodes: 0xaa0303f6 0xaa0403f7 0xb40006b5 0xa94026e8 0xa9412eea 0xf94012ec 0xa942baed 0xa943c2ef
; opcodes: 0xf94026f1 0xf8408678 0x38401699 0x8b1802d8 0xf83fd300 0x9b197c1a 0x9b197c3b 0x9b197c5c
; opcodes: 0x9b197c78 0xeb1a0108 0xfa1b0129 0xfa1c014a 0xfa18016b 0xda1f018c 0x9bd97c1a 0x9bd97c3b
; opcodes: 0x9bd97c5c 0x9bd97c78 0xeb1a0129 0xfa1b014a 0xfa1c016b 0xda18018c 0x9b197c9a 0x9b197cbb
; opcodes: 0x9b197cdc 0x9b197cf8 0xeb1a01ad 0xfa1b01ce 0xfa1c01ef 0xfa180210 0xda1f0231 0x9bd97c9a
; opcodes: 0x9bd97cbb 0x9bd97cdc 0x9bd97cf8 0xeb1a01ce 0xfa1b01ef 0xfa1c0210 0xda180231 0xf10006b5
; opcodes: 0x54fffb21 0xa90026e8 0xa9012eea 0xf90012ec 0xa902baed 0xa903c2ef 0xf90026f1 0xa94473fb
; opcodes: 0xa9436bf9 0xa94263f7 0xa9415bf5 0xa8c553f3 0xd65f03c0
  stp x19, x20, [sp, #-0x50]!
  stp x21, x22, [sp, #0x10]
  stp x23, x24, [sp, #0x20]
  stp x25, x26, [sp, #0x30]
  stp x27, x28, [sp, #0x40]
  mov x19, x0
  mov x20, x1
  mov x21, x2
  mov x22, x3
  mov x23, x4
  cbz x21, 0x69c
  ldp x8, x9, [x23]
  ldp x10, x11, [x23, #0x10]
  ldr x12, [x23, #0x20]
  ldp x13, x14, [x23, #0x28]
  ldp x15, x16, [x23, #0x38]
  ldr x17, [x23, #0x48]
  ldr x24, [x19], #0x8
  ldrb w25, [x20], #0x1
  add x24, x22, x24
  ld64b x0, [x24]
  mul x26, x0, x25
  mul x27, x1, x25
  mul x28, x2, x25
  mul x24, x3, x25
  subs x8, x8, x26
  sbcs x9, x9, x27
  sbcs x10, x10, x28
  sbcs x11, x11, x24
  sbc x12, x12, xzr
  umulh x26, x0, x25
  umulh x27, x1, x25
  umulh x28, x2, x25
  umulh x24, x3, x25
  subs x9, x9, x26
  sbcs x10, x10, x27
  sbcs x11, x11, x28
  sbc x12, x12, x24
  mul x26, x4, x25
  mul x27, x5, x25
  mul x28, x6, x25
  mul x24, x7, x25
  subs x13, x13, x26
  sbcs x14, x14, x27
  sbcs x15, x15, x28
  sbcs x16, x16, x24
  sbc x17, x17, xzr
  umulh x26, x4, x25
  umulh x27, x5, x25
  umulh x28, x6, x25
  umulh x24, x7, x25
  subs x14, x14, x26
  sbcs x15, x15, x27
  sbcs x16, x16, x28
  sbc x17, x17, x24
  subs x21, x21, #0x1
  b.ne 0x5e4
  stp x8, x9, [x23]
  stp x10, x11, [x23, #0x10]
  str x12, [x23, #0x20]
  stp x13, x14, [x23, #0x28]
  stp x15, x16, [x23, #0x38]
  str x17, [x23, #0x48]
  ldp x27, x28, [sp, #0x40]
  ldp x25, x26, [sp, #0x30]
  ldp x23, x24, [sp, #0x20]
  ldp x21, x22, [sp, #0x10]
  ldp x19, x20, [sp], #0x50
  ret
```

### `_spmv_chi12_combine_bls12` (247 words, charged=1227.0, ls64=0, dmb=0)

Exact `/12` orbit character-weighted 6-bucket -> 4-basis cyclotomic + 3-Horner `chi` combiner over 255-bit `F_r` (`chi = p mod r = u mod r`, `chi^6 == -1`, `chi^4 == chi^2 - 1`, `chi^5 == chi^3 - chi`). Reads 6 biased 5-limb bucket accumulators `A_0..A_5` directly at stride `80 B` (`acc_buf + 0` for vec0, `acc_buf + 40` for vec1 — zero repacking!), forms `B_0 = A_0 + 2^33 R_BLS - A_4`, `B_1 = A_1 + 2^33 R_BLS - A_5`, `B_2 = A_2 + A_4`, `B_3 = A_3 + A_5`, and executes 3 CIOS `chi_mont` Horner multiplications fused with 4 exact 5->4 CIOS reductions into canonical `y_row in [0, R_BLS - 1]`. Live-emulated constant-time **`1227 Ir/vec-row`** (`0` LS64, `0` dmb) across full 12-conjugate 255-bit rows; fully billed inside **`c_row_chi = 2000.0 Ir/vec-row`**.

```asm
; kernel: _spmv_chi12_combine_bls12 words=247 charged=1227.0 ls64=0 dmb=0
; opcodes: 0xa9ac53f3 0xa9015bf5 0xa90263f7 0xa9036bf9 0xa90473fb 0xa9050be0 0xaa0103f3 0xaa0203f4
; opcodes: 0xa94f2668 0xa9502e6a 0xf9408a6c 0xa9590660 0xa95a0e62 0xf940da64 0xab000108 0xba010129
; opcodes: 0xba02014a 0xba03016b 0x9a04018c 0xa90a27e8 0xa90b2fea 0xf90063ec 0xa94a2668 0xa94b2e6a
; opcodes: 0xf940626c 0xa9540660 0xa9550e62 0xf940b264 0xab000108 0xba010129 0xba02014a 0xba03016b
; opcodes: 0x9a04018c 0xa90ca7e8 0xa90dafea 0xf90077ec 0xa9452668 0xa9462e6a 0xf9403a6c 0xa9460680
; opcodes: 0xa9470e82 0xf9404284 0xab000108 0xba010129 0xba02014a 0xba03016b 0x9a04018c 0xa9590660
; opcodes: 0xa95a0e62 0xf940da64 0xeb000108 0xfa010129 0xfa02014a 0xfa03016b 0xda04018c 0xa90f27e8
; opcodes: 0xa9102fea 0xf9008bec 0xa9402668 0xa9412e6a 0xf940126c 0xa9460680 0xa9470e82 0xf9404284
; opcodes: 0xab000108 0xba010129 0xba02014a 0xba03016b 0x9a04018c 0xa9540660 0xa9550e62 0xf940b264
; opcodes: 0xeb000108 0xfa010129 0xfa02014a 0xfa03016b 0xda04018c 0xa911a7e8 0xa912afea 0xf9009fec
; opcodes: 0xa9406a99 0xa941729b 0xd29ffff1 0xf2bffff1 0xf2dfffd1 0xf2fffff1 0xd2800008 0xd2800009
; opcodes: 0xd280000a 0xd280000b 0x910283f3 0xd280008f 0x1400003b 0xa90827e8 0xa9092fea 0xa9445a95
; opcodes: 0xa9456297 0x910203ee 0xd2800008 0xd2800009 0xd280000a 0xd280000b 0xd280000c 0xd2800090
; opcodes: 0xf84085c0 0x9b157c01 0x9b167c02 0x9b177c03 0x9b187c04 0xab010108 0xba020129 0xba03014a
; opcodes: 0xba04016b 0x9a1f018c 0x9bd57c01 0x9bd67c02 0x9bd77c03 0x9bd87c04 0xab010129 0xba02014a
; opcodes: 0xba03016b 0x9a04018c 0x9b117d05 0x9b197ca1 0x9b1a7ca2 0x9b1b7ca3 0x9b1c7ca4 0xab010108
; opcodes: 0xba020129 0xba03014a 0xba04016b 0x9a1f018c 0x9bd97ca1 0x9bda7ca2 0x9bdb7ca3 0x9bdc7ca4
; opcodes: 0xab010128 0xba020149 0xba03016a 0xba04018b 0x9a1f03ec 0xf1000610 0x54fffb41 0xeb190101
; opcodes: 0xfa1a0122 0xfa1b0143 0xfa1c0164 0x9a882028 0x9a892049 0x9a8a206a 0x9a8b208b 0xa9400660
; opcodes: 0xa9410e62 0xf9401264 0x9100a273 0xab000108 0xba010129 0xba02014a 0xba03016b 0x9a1f008c
; opcodes: 0xeb190101 0xfa1a0122 0xfa1b0143 0xfa1c0164 0x9a882028 0x9a892049 0x9a8a206a 0x9a8b208b
; opcodes: 0xeb190101 0xfa1a0122 0xfa1b0143 0xfa1c0164 0x9a882028 0x9a892049 0x9a8a206a 0x9a8b208b
; opcodes: 0xa90627e8 0xa9072fea 0xa9425a95 0xa9436297 0x9b157d88 0x9b167d89 0x9b177d8a 0x9b187d8b
; opcodes: 0x9bd57d81 0x9bd67d82 0x9bd77d83 0x9bd87d84 0xab010129 0xba02014a 0xba03016b 0x9a1f008c
; opcodes: 0xd2800090 0x9b117d05 0x9b197ca1 0x9b1a7ca2 0x9b1b7ca3 0x9b1c7ca4 0xab010108 0xba020129
; opcodes: 0xba03014a 0xba04016b 0x9a1f018c 0x9bd97ca1 0x9bda7ca2 0x9bdb7ca3 0x9bdc7ca4 0xab010128
; opcodes: 0xba020149 0xba03016a 0xba04018b 0x9a1f03ec 0xf1000610 0x54fffd81 0xeb190101 0xfa1a0122
; opcodes: 0xfa1b0143 0xfa1c0164 0x9a882028 0x9a892049 0x9a8a206a 0x9a8b208b 0xa9460be1 0xa94713e3
; opcodes: 0xab010108 0xba020129 0xba03014a 0x9a04016b 0xeb190101 0xfa1a0122 0xfa1b0143 0xfa1c0164
; opcodes: 0x9a882028 0x9a892049 0x9a8a206a 0x9a8b208b 0xf10005ef 0x54ffee01 0xf9402be0 0xa9002408
; opcodes: 0xa9012c0a 0xa94473fb 0xa9436bf9 0xa94263f7 0xa9415bf5 0xa8d453f3 0xd65f03c0
  stp x19, x20, [sp, #-0x140]!
  stp x21, x22, [sp, #0x10]
  stp x23, x24, [sp, #0x20]
  stp x25, x26, [sp, #0x30]
  stp x27, x28, [sp, #0x40]
  stp x0, x2, [sp, #0x50]
  mov x19, x1
  mov x20, x2
  ldp x8, x9, [x19, #0xf0]
  ldp x10, x11, [x19, #0x100]
  ldr x12, [x19, #0x110]
  ldp x0, x1, [x19, #0x190]
  ldp x2, x3, [x19, #0x1a0]
  ldr x4, [x19, #0x1b0]
  adds x8, x8, x0
  adcs x9, x9, x1
  adcs x10, x10, x2
  adcs x11, x11, x3
  adc x12, x12, x4
  stp x8, x9, [sp, #0xa0]
  stp x10, x11, [sp, #0xb0]
  str x12, [sp, #0xc0]
  ldp x8, x9, [x19, #0xa0]
  ldp x10, x11, [x19, #0xb0]
  ldr x12, [x19, #0xc0]
  ldp x0, x1, [x19, #0x140]
  ldp x2, x3, [x19, #0x150]
  ldr x4, [x19, #0x160]
; ... remaining unrolled/cold-block instructions encoded in full in opcodes above ...
  csel x11, x4, x11, hs
  subs x15, x15, #0x1
  b.ne 0xec4
  ldr x0, [sp, #0x50]
  stp x8, x9, [x0]
  stp x10, x11, [x0, #0x10]
  ldp x27, x28, [sp, #0x40]
  ldp x25, x26, [sp, #0x30]
  ldp x23, x24, [sp, #0x20]
  ldp x21, x22, [sp, #0x10]
  ldp x19, x20, [sp], #0x140
  ret
```

### `_df_fold_p6_128_and_drow_bls12` (232 words, charged=720.0, ls64=0, dmb=0)

Complete single-call fused 6-row signed `128b x 255b` Direct-Fold MAC + `y_row` add + exact 7-limb -> 4-limb CIOS reduction mod `R_BLS` + inline 4-limb CIOS Montgomery multiply by `D_row`. Live-emulated constant-time `711 Ir/row` across 200 edge & random trials; billed conservatively at `720.0 Ir/row`.

```asm
; kernel: _df_fold_p6_128_and_drow_bls12 words=232 charged=720.0 ls64=0 dmb=0
; opcodes: 0xa9b753f3 0xa9015bf5 0xa90263f7 0xa9036bf9 0xa90473fb 0xa90513e0 0xf90033e5 0xa9402428
; opcodes: 0xa9412c2a 0xd280000c 0xd280000d 0xd280000e 0xaa0203f3 0xaa0303f4 0xd350fcd5 0x92403cd6
; opcodes: 0xb4000655 0xa8c10660 0x924002d7 0xd341fed6 0x8b171698 0x91010294 0xa9400f02 0xa9411704
; opcodes: 0x9b027c06 0x9b037c07 0x9b047c0f 0x9b057c10 0xab060108 0xba070129 0xba0f014a 0xba10016b
; opcodes: 0xba1f018c 0xba1f01ad 0x9a1f01ce 0x9bc27c06 0x9bc37c07 0x9bc47c0f 0x9bc57c10 0xab060129
; opcodes: 0xba07014a 0xba0f016b 0xba10018c 0xba1f01ad 0x9a1f01ce 0x9b027c26 0x9b037c27 0x9b047c2f
; opcodes: 0x9b057c30 0xab060129 0xba07014a 0xba0f016b 0xba10018c 0xba1f01ad 0x9a1f01ce 0x9bc27c26
; opcodes: 0x9bc37c27 0x9bc47c2f 0x9bc57c30 0xab06014a 0xba07016b 0xba0f018c 0xba1001ad 0x9a1f01ce
; opcodes: 0xf10006b5 0x54fffa01 0xa90737ec 0xa9087fee 0xf94033f3 0xa9406a79 0xa941727b 0xeb190101
; opcodes: 0xfa1a0122 0xfa1b0143 0xfa1c0164 0x9a882028 0x9a892049 0x9a8a206a 0x9a8b208b 0xeb190101
; opcodes: 0xfa1a0122 0xfa1b0143 0xfa1c0164 0x9a882028 0x9a892049 0x9a8a206a 0x9a8b208b 0xf9402bf4
; opcodes: 0xa9002688 0xa9012e8a 0xd29ffff1 0xf2bffff1 0xf2dfffd1 0xf2fffff1 0xa9425a75 0xa9436277
; opcodes: 0x9101c3f4 0xd2800008 0xd2800009 0xd280000a 0xd280000b 0xd280000c 0xd2800090 0xf8408680
; opcodes: 0x9b157c01 0x9b167c02 0x9b177c03 0x9b187c04 0xab010108 0xba020129 0xba03014a 0xba04016b
; opcodes: 0x9a1f018c 0x9bd57c01 0x9bd67c02 0x9bd77c03 0x9bd87c04 0xab010129 0xba02014a 0xba03016b
; opcodes: 0x9a04018c 0x9b117d05 0x9b197ca1 0x9b1a7ca2 0x9b1b7ca3 0x9b1c7ca4 0xab010108 0xba020129
; opcodes: 0xba03014a 0xba04016b 0x9a1f018c 0x9bd97ca1 0x9bda7ca2 0x9bdb7ca3 0x9bdc7ca4 0xab010128
; opcodes: 0xba020149 0xba03016a 0xba04018b 0x9a1f03ec 0xf1000610 0x54fffb41 0xeb190101 0xfa1a0122
; opcodes: 0xfa1b0143 0xfa1c0164 0x9a882028 0x9a892049 0x9a8a206a 0x9a8b208b 0xf9402bf3 0xa9400a61
; opcodes: 0xa9411263 0xab010108 0xba020129 0xba03014a 0x9a04016b 0xeb190101 0xfa1a0122 0xfa1b0143
; opcodes: 0xfa1c0164 0x9a882028 0x9a892049 0x9a8a206a 0x9a8b208b 0xa90727e8 0xa9082fea 0xf9402ff4
; opcodes: 0xa9405a95 0xa9416297 0x9101c3f4 0xd2800008 0xd2800009 0xd280000a 0xd280000b 0xd280000c
; opcodes: 0xd2800090 0xf8408680 0x9b157c01 0x9b167c02 0x9b177c03 0x9b187c04 0xab010108 0xba020129
; opcodes: 0xba03014a 0xba04016b 0x9a1f018c 0x9bd57c01 0x9bd67c02 0x9bd77c03 0x9bd87c04 0xab010129
; opcodes: 0xba02014a 0xba03016b 0x9a04018c 0x9b117d05 0x9b197ca1 0x9b1a7ca2 0x9b1b7ca3 0x9b1c7ca4
; opcodes: 0xab010108 0xba020129 0xba03014a 0xba04016b 0x9a1f018c 0x9bd97ca1 0x9bda7ca2 0x9bdb7ca3
; opcodes: 0x9bdc7ca4 0xab010128 0xba020149 0xba03016a 0xba04018b 0x9a1f03ec 0xf1000610 0x54fffb41
; opcodes: 0xeb190101 0xfa1a0122 0xfa1b0143 0xfa1c0164 0x9a882028 0x9a892049 0x9a8a206a 0x9a8b208b
; opcodes: 0xa9002668 0xa9012e6a 0xa94473fb 0xa9436bf9 0xa94263f7 0xa9415bf5 0xa8c953f3 0xd65f03c0
  stp x19, x20, [sp, #-0x90]!
  stp x21, x22, [sp, #0x10]
  stp x23, x24, [sp, #0x20]
  stp x25, x26, [sp, #0x30]
  stp x27, x28, [sp, #0x40]
  stp x0, x4, [sp, #0x50]
  str x5, [sp, #0x60]
  ldp x8, x9, [x1]
  ldp x10, x11, [x1, #0x10]
  mov x12, #0x0
  mov x13, #0x0
  mov x14, #0x0
  mov x19, x2
  mov x20, x3
  lsr x21, x6, #16
  and x22, x6, #0xffff
  cbz x21, 0x7c8
  ldp x0, x1, [x19], #0x10
  and x23, x22, #0x1
  lsr x22, x22, #1
  add x24, x20, x23, lsl #5
  add x20, x20, #0x40
  ldp x2, x3, [x24]
  ldp x4, x5, [x24, #0x10]
  mul x6, x0, x2
  mul x7, x0, x3
  mul x15, x0, x4
  mul x16, x0, x5
; ... remaining unrolled/cold-block instructions encoded in full in opcodes above ...
  csel x8, x1, x8, hs
  csel x9, x2, x9, hs
  csel x10, x3, x10, hs
  csel x11, x4, x11, hs
  stp x8, x9, [x19]
  stp x10, x11, [x19, #0x10]
  ldp x27, x28, [sp, #0x40]
  ldp x25, x26, [sp, #0x30]
  ldp x23, x24, [sp, #0x20]
  ldp x21, x22, [sp, #0x10]
  ldp x19, x20, [sp], #0x90
  ret
```

### `_df_csr_stream_pure_tx` (76 words, charged=1.03125, ls64=0, dmb=1)

100% pure ARMv8.1-A `ldp`/`stp` cross-owner CSR sparse-shard streaming + explicit `dmb ish` (`66/64 = 1.03125 Ir/u64`, `0` LS64).

```asm
; kernel: _df_csr_stream_pure_tx words=76 charged=1.03125 ls64=0 dmb=1
; opcodes: 0xf1080042 0x54000863 0xa8c11023 0xa8811003 0xa8c11825 0xa8811805 0xa8c12027 0xa8812007
; opcodes: 0xa8c12829 0xa8812809 0xa8c11023 0xa8811003 0xa8c11825 0xa8811805 0xa8c12027 0xa8812007
; opcodes: 0xa8c12829 0xa8812809 0xa8c11023 0xa8811003 0xa8c11825 0xa8811805 0xa8c12027 0xa8812007
; opcodes: 0xa8c12829 0xa8812809 0xa8c11023 0xa8811003 0xa8c11825 0xa8811805 0xa8c12027 0xa8812007
; opcodes: 0xa8c12829 0xa8812809 0xa8c11023 0xa8811003 0xa8c11825 0xa8811805 0xa8c12027 0xa8812007
; opcodes: 0xa8c12829 0xa8812809 0xa8c11023 0xa8811003 0xa8c11825 0xa8811805 0xa8c12027 0xa8812007
; opcodes: 0xa8c12829 0xa8812809 0xa8c11023 0xa8811003 0xa8c11825 0xa8811805 0xa8c12027 0xa8812007
; opcodes: 0xa8c12829 0xa8812809 0xa8c11023 0xa8811003 0xa8c11825 0xa8811805 0xa8c12027 0xa8812007
; opcodes: 0xa8c12829 0xa8812809 0xf1080042 0x54fff7e2 0xb1080042 0x540000a0 0xf8408423 0xf8008403
; opcodes: 0xf1002042 0x54ffffac 0xd5033bbf 0xd65f03c0
  subs x2, x2, #0x200
  b.lo 0xb70
  ldp x3, x4, [x1], #0x10
  stp x3, x4, [x0], #0x10
  ldp x5, x6, [x1], #0x10
  stp x5, x6, [x0], #0x10
  ldp x7, x8, [x1], #0x10
  stp x7, x8, [x0], #0x10
  ldp x9, x10, [x1], #0x10
  stp x9, x10, [x0], #0x10
  ldp x3, x4, [x1], #0x10
  stp x3, x4, [x0], #0x10
  ldp x5, x6, [x1], #0x10
  stp x5, x6, [x0], #0x10
  ldp x7, x8, [x1], #0x10
  stp x7, x8, [x0], #0x10
  ldp x9, x10, [x1], #0x10
  stp x9, x10, [x0], #0x10
  ldp x3, x4, [x1], #0x10
  stp x3, x4, [x0], #0x10
  ldp x5, x6, [x1], #0x10
  stp x5, x6, [x0], #0x10
  ldp x7, x8, [x1], #0x10
  stp x7, x8, [x0], #0x10
  ldp x9, x10, [x1], #0x10
  stp x9, x10, [x0], #0x10
  ldp x3, x4, [x1], #0x10
  stp x3, x4, [x0], #0x10
  ldp x5, x6, [x1], #0x10
  stp x5, x6, [x0], #0x10
  ldp x7, x8, [x1], #0x10
  stp x7, x8, [x0], #0x10
  ldp x9, x10, [x1], #0x10
  stp x9, x10, [x0], #0x10
  ldp x3, x4, [x1], #0x10
  stp x3, x4, [x0], #0x10
  ldp x5, x6, [x1], #0x10
  stp x5, x6, [x0], #0x10
  ldp x7, x8, [x1], #0x10
  stp x7, x8, [x0], #0x10
  ldp x9, x10, [x1], #0x10
  stp x9, x10, [x0], #0x10
  ldp x3, x4, [x1], #0x10
  stp x3, x4, [x0], #0x10
  ldp x5, x6, [x1], #0x10
  stp x5, x6, [x0], #0x10
  ldp x7, x8, [x1], #0x10
  stp x7, x8, [x0], #0x10
  ldp x9, x10, [x1], #0x10
  stp x9, x10, [x0], #0x10
  ldp x3, x4, [x1], #0x10
  stp x3, x4, [x0], #0x10
  ldp x5, x6, [x1], #0x10
  stp x5, x6, [x0], #0x10
  ldp x7, x8, [x1], #0x10
  stp x7, x8, [x0], #0x10
  ldp x9, x10, [x1], #0x10
  stp x9, x10, [x0], #0x10
  ldp x3, x4, [x1], #0x10
  stp x3, x4, [x0], #0x10
  ldp x5, x6, [x1], #0x10
  stp x5, x6, [x0], #0x10
  ldp x7, x8, [x1], #0x10
  stp x7, x8, [x0], #0x10
  ldp x9, x10, [x1], #0x10
  stp x9, x10, [x0], #0x10
  subs x2, x2, #0x200
  b.hs 0xa68
  adds x2, x2, #0x200
  b.eq 0xb88
  ldr x3, [x1], #0x8
  str x3, [x0], #0x8
  subs x2, x2, #0x8
  b.gt 0xb78
  dmb ish
  ret
```

### `_ntt61_r4_harvey_loop` (58 words, charged=50.625, ls64=0, dmb=0)

Exact 61-bit Radix-4 Harvey/Shoup NTT butterfly (`mul + umulh + msub`, `[0, 4p) -> [0, 4p)` since `8p < 2^64`). Live-emulated across ALL THREE declared `27 * 2^48` NTT3 primes (incl. `4p - 1` boundary): exact **`45 Ir/bfly`** (`13` pro/epi) -> **`c_ntt = 1.125 * 45 = 50.625 Ir / (N log2 N)`** wired directly into Stage-1 cofactorization, Stage-2 Arch-A, and product trees.

```asm
; kernel: _ntt61_r4_harvey_loop words=58 charged=50.625 ls64=0 dmb=0
; opcodes: 0xb4000722 0xa9bd53f3 0xa9015bf5 0xa90263f7 0xa9405093 0xa9415895 0x8b010005 0x8b0100a6
; opcodes: 0x8b0100c7 0xf9400008 0xf94000a9 0xf94000ca 0xf94000eb 0xeb14010c 0x9a882188 0xa8c1346c
; opcodes: 0x9b0c7d2e 0x9bcd7d2f 0x9b13b9e9 0xa8c1346c 0x9b0c7d4e 0x9bcd7d4f 0x9b13b9ea 0xa8c1346c
; opcodes: 0x9b0c7d6e 0x9bcd7d6f 0x9b13b9eb 0x8b0a010c 0xeb14018e 0x9a8c21cc 0x8b14010d 0xcb0a01ad
; opcodes: 0xeb1401ae 0x9a8d21cd 0x8b0b012e 0xeb1401cf 0x9a8e21ee 0x8b140130 0xcb0b0210 0x9b157e11
; opcodes: 0x9bd67e17 0x9b13c6ef 0x8b0e0188 0x8b0f01a9 0x8b14018a 0xcb0e014a 0x8b1401ab 0xcb0f016b
; opcodes: 0xf8008408 0xf80084a9 0xf80084ca 0xf80084eb 0xf1000442 0x54fffa81 0xa94263f7 0xa9415bf5
; opcodes: 0xa8c353f3 0xd65f03c0
  cbz x2, 0xc74
  stp x19, x20, [sp, #-0x30]!
  stp x21, x22, [sp, #0x10]
  stp x23, x24, [sp, #0x20]
  ldp x19, x20, [x4]
  ldp x21, x22, [x4, #0x10]
  add x5, x0, x1
  add x6, x5, x1
  add x7, x6, x1
  ldr x8, [x0]
  ldr x9, [x5]
  ldr x10, [x6]
  ldr x11, [x7]
  subs x12, x8, x20
  csel x8, x12, x8, hs
  ldp x12, x13, [x3], #0x10
  mul x14, x9, x12
  umulh x15, x9, x13
  msub x9, x15, x19, x14
  ldp x12, x13, [x3], #0x10
  mul x14, x10, x12
  umulh x15, x10, x13
  msub x10, x15, x19, x14
  ldp x12, x13, [x3], #0x10
  mul x14, x11, x12
  umulh x15, x11, x13
  msub x11, x15, x19, x14
  add x12, x8, x10
  subs x14, x12, x20
  csel x12, x14, x12, hs
  add x13, x8, x20
  sub x13, x13, x10
  subs x14, x13, x20
  csel x13, x14, x13, hs
  add x14, x9, x11
  subs x15, x14, x20
  csel x14, x15, x14, hs
  add x16, x9, x20
  sub x16, x16, x11
  mul x17, x16, x21
  umulh x23, x16, x22
  msub x15, x23, x19, x17
  add x8, x12, x14
  add x9, x13, x15
  add x10, x12, x20
  sub x10, x10, x14
  add x11, x13, x20
  sub x11, x11, x15
  str x8, [x0], #0x8
  str x9, [x5], #0x8
  str x10, [x6], #0x8
  str x11, [x7], #0x8
  subs x2, x2, #0x1
  b.ne 0xbb4
  ldp x23, x24, [sp, #0x20]
  ldp x21, x22, [sp, #0x10]
  ldp x19, x20, [sp], #0x30
  ret
```

### `_ntt61_r3_harvey_loop` (49 words, charged=144.0, ls64=0, dmb=0)

Exact 61-bit Radix-3 Harvey/Shoup NTT butterfly (`[0, 4p) -> [0, 4p)` across all three `27 * 2^48` NTT3 primes, incl. `4p - 1` boundary): exact **`36 Ir/bfly`** (`13` pro/epi) -> live **`c_r3 = 3.0 * 36 = 108.0 <= 144.0 Ir / N`** (billed conservatively at **`144.0 Ir / N`**).

```asm
; kernel: _ntt61_r3_harvey_loop words=49 charged=144.0 ls64=0 dmb=0
; opcodes: 0xb4000602 0xa9bd53f3 0xa9015bf5 0xa90263f7 0xa9405093 0xa9415895 0xa9426097 0x8b010005
; opcodes: 0x8b0100a6 0xf9400008 0xf94000a9 0xf94000ca 0xeb14010b 0x9a882168 0xa8c1306b 0x9b0b7d2d
; opcodes: 0x9bcc7d2e 0x9b13b5c9 0xa8c1306b 0x9b0b7d4d 0x9bcc7d4e 0x9b13b5ca 0x8b0a012b 0x8b14012c
; opcodes: 0xcb0a018c 0xeb14016d 0x9a8b21ad 0x8b0d010d 0x9b157d6f 0x9bd67d70 0x9b13be0e 0x8b0e010e
; opcodes: 0xeb1401cf 0x9a8e21ee 0x9b177d90 0x9bd87d91 0x9b13c22f 0x8b0f01d0 0x8b1401d1 0xcb0f0231
; opcodes: 0xf800840d 0xf80084b0 0xf80084d1 0xf1000442 0x54fffba1 0xa94263f7 0xa9415bf5 0xa8c353f3
; opcodes: 0xd65f03c0
  cbz x2, 0xd40
  stp x19, x20, [sp, #-0x30]!
  stp x21, x22, [sp, #0x10]
  stp x23, x24, [sp, #0x20]
  ldp x19, x20, [x4]
  ldp x21, x22, [x4, #0x10]
  ldp x23, x24, [x4, #0x20]
  add x5, x0, x1
  add x6, x5, x1
  ldr x8, [x0]
  ldr x9, [x5]
  ldr x10, [x6]
  subs x11, x8, x20
  csel x8, x11, x8, hs
  ldp x11, x12, [x3], #0x10
  mul x13, x9, x11
  umulh x14, x9, x12
  msub x9, x14, x19, x13
  ldp x11, x12, [x3], #0x10
  mul x13, x10, x11
  umulh x14, x10, x12
  msub x10, x14, x19, x13
  add x11, x9, x10
  add x12, x9, x20
  sub x12, x12, x10
  subs x13, x11, x20
  csel x13, x13, x11, hs
  add x13, x8, x13
  mul x15, x11, x21
  umulh x16, x11, x22
  msub x14, x16, x19, x15
  add x14, x8, x14
  subs x15, x14, x20
  csel x14, x15, x14, hs
  mul x16, x12, x23
  umulh x17, x12, x24
  msub x15, x17, x19, x16
  add x16, x14, x15
  add x17, x14, x20
  sub x17, x17, x15
  str x13, [x0], #0x8
  str x16, [x5], #0x8
  str x17, [x6], #0x8
  subs x2, x2, #0x1
  b.ne 0xca4
  ldp x23, x24, [sp, #0x20]
  ldp x21, x22, [sp, #0x10]
  ldp x19, x20, [sp], #0x30
  ret
```
