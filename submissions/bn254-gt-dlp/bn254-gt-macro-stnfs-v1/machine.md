# Machine Model, Compiled AArch64 Kernels & 64-Bit Per-Node Storage (`bn254-gt-macro-stnfs-v1`)

## 1. Target ISA & Compilation Verification

- **Architecture:** 64-bit scalar AArch64 (`ARMv8.7-A` with `FEAT_LSE` and `FEAT_LS64`).
- **Compiler & Flags:** `clang -arch arm64 -march=armv8.7-a+ls64 -O3 -fno-tree-vectorize -mgeneral-regs-only -Wall -Wextra -Werror`.
- **Prohibited Features (verified `0` occurrences in compiled assembly of `kernels.c`):** ZERO NEON/SVE/SIMD (`v0..v31`, `q0..q31`), ZERO floating-point (`d0..d31`, `s0..s31`), ZERO `DC ZVA`, ZERO platform register `x18`/`w18`.
- **Disclosed Exploratory-v1 ISA Assumptions:**
  1. `FEAT_LSE` scalar read-modify-write atomics `LDADD` (64-bit pointer bump) and `STADDB` (8-bit score accumulation) are counted as `1` scalar AArch64 instruction each.
  2. `FEAT_LS64` 64-byte single-copy scalar transfers `LD64B` and `ST64B` (8 consecutive general-purpose registers `x0..x7` or `x8..x15`) are counted as `1` scalar AArch64 instruction each.
  3. All other instructions (integer ALU, multiply, branch, load/store, address arithmetic, loop control) are counted at `1` Ir each, summing all executed instructions across all processors.

---

## 2. Exact Compiled Instruction Counts (`kernels.c`)

Every kernel in `kernels.c` compiles with zero warnings under `-Wall -Wextra -Werror` and zero disallowed registers. All hot-loop instruction counts below match the exact emitted AArch64 assembly:

| # | Kernel in `kernels.c` | Purpose | Exact Compiled Assembly Count | Model Charge |
|---|---|---|---:|---:|
| 1 | `pure_int_lll_12_band2` | 12D pure-int `qflt56_t` + `__int128` LLL ($p \le 2^{65}$) | `avg = 1,308,155` Ir, `max = 1,572,026` Ir (100 lattices) | `2,000,000` Ir cap |
| 2 | `homotopy_pure_int_lll_12_boot` | 5-step homotopy 112-bit `qflt112_t` + `i320` 12D Boot LLL (254b) | `avg = 96,810,928` Ir, `max = 98,919,206` Ir (20 lattices) | `110,000,000` Ir cap |
| 3 | `emit_pt_ld64b_16x` | Single-hop flat-`b` linear PT `LD64B`+`LDADD` emitter (16 hits/iter) | `76` insns / 16 hits = **`4.7500` Ir/hit** | `4.7500` Ir/hit (`5.375` tail) |
| 4 | `emit_direct_ldadd_8x` | Single-hop flat-`b` linear direct-chord emitter (8 hits/iter) | `34` insns / 8 hits = **`4.2500` Ir/hit** | `4.2500` Ir/hit (fallback) |
| 5 | `copy_64b_32x` | Explicit Emitter-to-Score-node `LD64B`+`ST64B` transfer (32 hits/iter) | `18` insns / 32 hits = **`0.5625` Ir/hit** | `0.5625` Ir/hit |
| 6 | `apply_va_32x` | Monotone-$\log p$ raw-VA `LD64B`+`STADDB` applier (32 hits/iter) | `42` insns / 32 hits = **`1.3125` Ir/hit** | `1.3125` Ir/hit |
| 7 | `scan_128b_fast` | Zero-branch 128-byte `LD64B` MSB-mask score scanner | `26` insns / 128 B = **`0.203125` Ir/cell** | `0.2250` Ir/cell (incl. `b_5` loop) |
| 8 | `mont4_cios_bw` | Pure-C 254-bit 4-limb CIOS Montgomery mul mod $r$ ($r < 2^{254}$) | **`210` insns** (exact straight-line C, zero asm) | `210` Ir |

---

## 3. Exact 64-Bit Per-Node Storage & Inter-Node Movement Accounting

At the locked operating point $(B_f, B_g) = (64.5, 64.5)$, $\log_2 V = 88.128655$, $R_a = 482.015$, $R_b = 640.195$, $A_c = R_a \sqrt{0.85} = 444.395$, $B_c = R_b \sqrt{0.85} = 590.231$, the exact coordinate bounds under the $\mathcal{O}_h$ Gram matrix $G_{\mathcal{O}_h}$ ($\det = 184{,}832$) are:
- $\max |a_k| \le [251, 234, 219, 167, 167, 167]$ (spans $[503, 469, 439, 335, 335, 335]$),
- $\max |b_k| \le [334, 310, 290, 221, 221, 221]$ (with sign canonicalization $b_0 \ge 0$, spans $[335, 621, 581, 443, 443, 443]$).

### 3.1 Score Node (`<= 2^61.6061 B < 2^63 B`)
- **Node Indexing:** Each valid 5-tuple $(a_0, a_1, a_2, a_3, a_4) \in B_5(A_c) / C_6$ defines one 64-bit Score Node ($N_5 = 2^{36.8506}$ valid score nodes).
- **Local Score Arena:** Contiguous flat linear byte array `score[a_5][b_0..b_5]` ($b_0 \ge 0$) of size
  $$335 \times 335 \times 621 \times 581 \times 443^3 = 3.52 \times 10^{18}\text{ B} = 2^{61.6061}\text{ B} < 2^{63}\text{ B}.$$
  Only valid cells along contiguous $b_5$-fibers inside $E_{12,\text{trunc}}$ (exactly $V / N_5 = 2^{51.28}$ bytes/node) are ever zeroed or scanned; untouched exterior box bytes are never read or written.
- **Batch Receive Buffer:** `128 MiB` (`2^{27}` B) reused across monotone-$\log p$ batches.
- **Total Score-Node RAM:** `2^{61.6061} + 2^{27} = 2^{61.6061}` B `< 2^{63}` B.

### 3.2 Band-2 Emitter Node & Time-Striped Monotone-$\log p$ Batches (`<= 2^62.0001 B < 2^63 B`)
- **Linear Cursor Array:** `cursor[0 .. 11,622,377,089,924]` (`503 * 469 * 439 * 335 * 335` entries $\times$ 8 B = `2^{46.4021}` B). Both `slot_offset` into `cursor[]` and `local_va` inside `score[]` are exact linear combinations of $(a, b)$, so `emit_pt_ld64b_16x` performs single-hop direct emission with zero `rank_a`/`rank_b` lookups.
- **64-Bit Addressable Batch Staging Slab:** Total Band-2 emitted hits across all primes $[2^{41}, 2^{64.5}]$ equal $\sim 0.72 \cdot 2^{88.13} \approx 2^{87.65}$ hits ($\approx 2^{90.65}$ B globally). Partitioning Band-2 primes into $B_{\text{pass}} = 2^{29}$ monotone-$\log p$ batches ensures every batch emits only $\sim 2^{61.65}$ B across all $N_5$ nodes (mean $\sim 2^{24.8}$ B $\approx 29$ MiB/node, fitting cleanly inside a single contiguous **`2^{62.0}` B `bucket_slab`** on the Emitter node, with `2^{50}` B overflow spill). Every `*dst = base_va + v_i` inside `emit_pt_ld64b_16x` addresses a valid 64-bit virtual pointer inside `bucket_slab`.
- **Total Emitter-Node RAM:** `2^{62.0}` (`bucket_slab`) + `2^{46.402}` (`cursor[]`) + `< 2^{32}` (`E3` PT tables) = **`2^{62.0001}` B `< 2^{63}` B**.
- **Explicit Movement & Reset Accounting (ZERO Uncharged Transfers):**
  1. **Cross-Node Transfer:** At the end of each batch, every node's contiguous hit slice is explicitly copied from Emitter `bucket_slab` to Score-node `128 MiB` receive buffer via compiled `copy_64b_32x` (`18/32 = 0.5625` Ir/hit, charged inside `lat_b2`), then applied in-place via `apply_va_32x` (`1.3125` Ir/hit) using the batch's single constant `uint8_t logp`.
  2. **Cursor Re-initialization:** Resetting all $1.162 \times 10^{13}$ `cursor[]` pointers once per batch across all $B_{\text{pass}} = 2^{29}$ batches via `ST64B` ($1.125$ Ir/entry) costs $2^{29} \cdot 1.162 \times 10^{13} \cdot 1.125 = 2^{72.57}$ Ir $= 2^{58.28}$ u, explicitly charged inside `misc`.

### 3.3 Stage-3 Linear Algebra Owner Node (`<= 2^59.3391 B < 2^63 B`)
- At $(64.5, 64.5)$, $N_c \le 5.0 \times 10^{-7} U' = 2^{36.53}$, $N_{r,\text{trim}} = 1.15 N_c$, $W_{\text{trim}} = 16.50$, `bw = (256, 24)`:
  - Sparse matrix + SpMV vectors + Krylov buffers + Berlekamp-Massey (`pm_basis`) total `2^{59.3391}` B `< 2^{63}` B.

### 3.4 Aggregate Storage Summary
- **Per-node maximum RAM:** `2^{62.0001}` B (`< 2^{63}` B across all Emitter, Score, Band-1, and LA nodes).
- **Global aggregate peak RAM (all $N_5 = 2^{36.8506}$ score nodes simultaneously resident):** `<= 2^{98.46}` B (`memory_log2_bytes <= 98.46`).
- **Uncharged non-uniform advice:** `0` B (`nonuniform_advice_log2_bytes = 0`).
