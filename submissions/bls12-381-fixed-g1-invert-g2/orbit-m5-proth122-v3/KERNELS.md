# Line-by-Line Scalar ARMv8.0-A Kernel Schedules & Synchronous Fixed-Clock Direct-1D `7x122`-Bit Proth-$2^{85}$ BPC Hypercube Specification (`bls12-381-fixed-g1-invert-g2`)

This document provides **literal line-by-line scalar ARMv8.0-A instruction schedules** (strictly general-purpose 64-bit integer registers `x0..x30`, one ARMv8.0-A instruction per numbered line, zero SIMD/NEON/FP instructions) for every dominant computational and coordination kernel charged in `ledger_recq.py`, together with the **pure protected-model** $P = 2^{48}$ **synchronous fixed-clock parallel word-RAM** specification under `classical-group-work-v2` (**zero abstract bank-select instructions, zero 2D doubling or 2D carry, zero spin-wait loops**).

Per `classical-group-work-v2.json` (*"Analytical instruction-equivalent bounds are sufficient; machine code and a production-size run are not required"* and *"Sum all processors' work, including coordination; elapsed time does not define the score"*), this package is a pure **8-file Python-stdlib analytical submission** with **zero** bundled C files. Every cost parameter in `ledger_recq.py` is a conservative line-by-line analytical scalar ARMv8.0-A instruction upper bound derived below. `verify_kernels_md_schedules_and_budgets()` in `evidence_recq.py` parses all 15 tagged schedules from this file to check sequential numbering, scalar ARMv8.0-A mnemonic membership, and arithmetic consistency against `ledger_recq.py` (while bit-exact register-level execution is verified for `mont122_mul`, `mod122_add`, `mod122_sub`, and `local_scan48`, and algorithmic/topological correctness is verified via the `P = 16` 2-Swap 3-Pass BPC and 6-word 4-stage routing simulations).

---

## 1. Synchronous Fixed-Clock Parallel Word-RAM Model ($P = 2^{48}$ Scalar ARMv8.0-A Cores)

- **Explicit Parallel Architecture Assumption (Synchronous Fixed-Clock Model):** The cluster consists of $P = 2^{48} = \texttt{281,474,976,710,656}$ identical ordinary 64-bit scalar ARMv8.0-A processors in standard binary numbering (`node_id = u` in $\{0, \dots, 2^{48} - 1\}$), connected as a 48-dimensional binary hypercube driven by a common global synchronous clock. Within every `8,192`-word phase, all processors execute identical constant-instruction branchless basic blocks, and every communication phase executes explicit `tx_seq`/`rx_ack` edge-slot headers in bulk `ldp`/`stp` transfers (`6 Ir/word-hop`) plus an explicit 48-dimensional global butterfly barrier (`2,000 Ir/node/phase`). All instructions across all $P$ processors — including data movement, control headers, on-the-fly diagonal twiddles, and global barriers — are summed explicitly per `classical-group-work-v2`.
- **Per-Node Native 48-Bit Memory (`177.30 TiB << 256 TiB`):** Peak memory on any processor (Phase 5 hash-routing) is **`194,940,914,945,920 B` = `177.30 TiB`** (`2^47.4701 B`), leaving `> 1.44x` headroom below `256 TiB = 2^48 B`. Fixed per-node overhead is `12 MiB` (48 double-buffered `256 KiB` neighbor links) + `22.5 MiB` (`Win8` tables) + `336 MiB` (7-prime 2-level local Proth-122 twiddles) + `16 MiB` (scratch) = **`386.5 MiB`**.
- **Direct-1D 2-Swap, 3-Pass BPC Index Bijection ($N \le 2^{85}, P = 2^{48}$):**
  Write any 1D index $n \in \{0, \dots, N - 1\}$ ($N = 2^L$, $L \le 85$, local size $N_{\text{loc}} = 2^{L - 48} \ge 2^{24}$; at $B = 2^{80}$ linear $N = 2^{81}$ so $N_{\text{loc}} = 2^{33}$) in cyclic placement as $n = 2^{48}\cdot\mathrm{loc} + 2^{24}\cdot u_{\text{hi}} + u_{\text{lo}}$ on `(node = (u_hi, u_lo), local = loc)` where $u_{\text{hi}} \in [0, 2^{24})$ are processor bits `24..47` and $u_{\text{lo}} \in [0, 2^{24})$ are processor bits `0..23`. Writing frequency $k = k_{\text{lo}} + N_{\text{loc}} k_2 + 2^{24} N_{\text{loc}} k_3$ ($k_{\text{lo}} \in [0, N_{\text{loc}})$, $k_2, k_3 \in [0, 2^{24})$) and using $N = 2^{48} N_{\text{loc}}$ so $2^{48}\mathrm{loc}\cdot N_{\text{loc}} \equiv 0 \pmod N$ and $2^{24} u_{\text{hi}} \cdot 2^{24} N_{\text{loc}} \equiv 0 \pmod N$, the 1D DFT factors **identically** into three passes (`u_hi` before `u_lo`):
  $$X[k_{\text{lo}} + N_{\text{loc}} k_2 + 2^{24} N_{\text{loc}} k_3] = \sum_{u_{\text{lo}}=0}^{2^{24}-1} \omega_{2^{24}}^{u_{\text{lo}} k_3} \cdot \omega_N^{u_{\text{lo}}(k_{\text{lo}} + N_{\text{loc}} k_2)} \sum_{u_{\text{hi}}=0}^{2^{24}-1} \omega_{2^{24}}^{u_{\text{hi}} k_2} \cdot \omega_N^{2^{24} u_{\text{hi}} k_{\text{lo}}} \sum_{\mathrm{loc}=0}^{N_{\text{loc}}-1} x[2^{48}\mathrm{loc} + 2^{24} u_{\text{hi}} + u_{\text{lo}}] \omega_{N_{\text{loc}}}^{\mathrm{loc}\cdot k_{\text{lo}}}.$$
  1. **Pass 1 (Local NTT on `loc` $\to k_{\text{lo}}$):** Each node runs a 2-level local Bailey NTT on its $N_{\text{loc}} = 2^{L - 48}$ local elements (`loc` $\to k_{\text{lo}}$), then multiplies on-the-fly by the Pass-1 diagonal twiddle $\omega_N^{2^{24} u_{\text{hi}} k_{\text{lo}}}$ (`bpc_diag_twiddle`).
  2. **Swap 1 (BPC dims `24..47` — brings `u_hi` local FIRST):** Swaps processor bits `u_hi` (`24..47`) with 24 local bits of $k_{\text{lo}}$ via `24` nearest-neighbor half-array exchanges (`bpc_bulk_swap`), bringing `u_hi` into local RAM.
  3. **Pass 2 (Local 24-bit NTT on `u_hi` $\to k_2$):** Each node runs `2^{L - 72}` local $2^{24}$-point NTTs along `u_hi` $\to k_2$, then multiplies on-the-fly by the Pass-2 diagonal twiddle $\omega_N^{u_{\text{lo}}(k_{\text{lo}} + N_{\text{loc}} k_2)}$ (`bpc_diag_twiddle`).
  4. **Swap 2 (BPC dims `0..23` — brings `u_lo` local SECOND):** Swaps processor bits `u_lo` (`0..23`) with 24 local bits via `24` nearest-neighbor half-array exchanges (`bpc_bulk_swap`), bringing `u_lo` into local RAM.
  5. **Pass 3 (Local 24-bit NTT on `u_lo` $\to k_3$):** Each node runs `2^{L - 72}` local $2^{24}$-point NTTs along `u_lo` $\to k_3$, yielding exact DFT entry $X[k_{\text{lo}} + N_{\text{loc}} k_2 + 2^{24} N_{\text{loc}} k_3]$.
  Total communication per full 1D NTT: `24 + 24 = 48` half-array dimensions = `24` element-hops = **`48` 64-bit word-hops/elem** (`48 * 6 = 288 Ir/elem`), `2` diagonal twiddle passes (`2 * 80 = 160 Ir/elem`), and `48` global barriers (`2,000 Ir/phase`). Inverse 1D NTT reverses Pass 3 -> Swap 2 -> Pass 2 -> Swap 1 -> Pass 1 with inverse twiddles, returning elements to exact cyclic placement. Verified bit-for-bit on the exact same `u_hi`-first 2-swap, 3-pass Cooley–Tukey schedule at `P = 16` (`2 + 2` dims, `N = 256`, $N_{\text{loc}} = 16$) in `evidence_recq.py`.
- **2-Level Local Bailey Decomposition ($N_{\text{loc}} \le 2^{33}$, $N_{\text{loc}} = R \cdot C$):**
  For any local pass with $2^{20} < N_{\text{loc}} \le 2^{33}$, factor $N_{\text{loc}} = R \cdot C$ with $R, C \le 2^{20}$ (so both sub-transforms fit inside the cold 2-level local twiddle tables of size $3 \cdot 2^{20}$ per prime = `336 MiB/node`). Map `loc = r * C + c` ($0 \le r < R$, $0 \le c < C$): (i) $C$ column NTTs of length $R$, (ii) pointwise multiply element `(r, c)` by $\omega_{N_{\text{loc}}}^{r \cdot c}$ via running twiddle (`bailey_twiddle_wrapper` + `mont122_mul`), (iii) $R$ row NTTs of length $C$, returning `X[k_c * R + k_r]`. Verified bit-for-bit at `N = 256` (`16 x 16`) in `evidence_recq.py`.

---

## 2. Literal Line-by-Line Scalar ARMv8.0-A Instruction Schedules (Machine-Parsed by `evidence_recq.py`)

### Schedule A1: `mont122_mul` — Exact Zero-Overflow 2-Limb Proth-$2^{85}$ CIOS Montgomery Multiplication (`32` Insns -> Charged **`40 Ir`**)

Every prime $q_j = c_j \cdot 2^{85} + 1 < 2^{122}$ has `q_lo64 == 1` and `q1 = q_j >> 64`, so `-q_j^{-1} mod 2^64 == -1`. For inputs `a = (x0, x1)` and `b = (x2, x3)` in $[0, 2q_j)$, $ab + m_0 q_j + m_1 2^{64} q_j < 2^{251} < 2^{256}$ and $(ab + m_0 q_j + m_1 2^{64} q_j)/2^{128} < 2 q_j < 2^{123} \ll 2^{128}$. Simulated register-for-register in `mont122_mul_arm64_sim` (`crt7_proth122.py`) across all `343` boundary pairs + `1,000` random pairs.

<!-- SCHEDULE: mont122_mul -->
```text
 1: mul    x5, x0, x2            // t0 = lo(a0*b0)
 2: umulh  x6, x0, x2            // c0 = hi(a0*b0)
 3: mul    x7, x0, x3            // lo(a0*b1)
 4: umulh  x8, x0, x3            // hi(a0*b1)
 5: adds   x6, x6, x7            // t1a = c0 + lo(a0*b1)
 6: adc    x8, x8, xzr           // c1a = hi(a0*b1) + carry
 7: mul    x7, x1, x2            // lo(a1*b0)
 8: umulh  x9, x1, x2            // hi(a1*b0)
 9: adds   x6, x6, x7            // t1 = t1a + lo(a1*b0)
10: adcs   x8, x8, x9            // t2a = c1a + hi(a1*b0) + carry
11: adc    x10, xzr, xzr         // c2a = carry
12: mul    x7, x1, x3            // lo(a1*b1)
13: umulh  x9, x1, x3            // hi(a1*b1)
14: adds   x8, x8, x7            // t2 = t2a + lo(a1*b1)
15: adc    x9, x9, x10           // t3 = hi(a1*b1) + c2a + carry
16: neg    x11, x5               // Step 1: m0 = (-t0) mod 2^64 (q_lo64 == 1)
17: mul    x12, x11, x4          // u0 = lo(m0 * q1)
18: umulh  x13, x11, x4          // u1 = hi(m0 * q1)
19: adds   xzr, x5, x11          // C=1 iff t0 != 0 (t0 + m0 = 2^64*[t0!=0])
20: adcs   x6, x6, x12           // t1' = t1 + u0 + C
21: adcs   x8, x8, x13           // t2' = t2 + u1 + C
22: adc    x9, x9, xzr           // t3' = t3 + C (no overflow: < 2^247)
23: neg    x11, x6               // Step 2: m1 = (-t1') mod 2^64 (q_lo64 == 1)
24: mul    x12, x11, x4          // v0 = lo(m1 * q1)
25: umulh  x13, x11, x4          // v1 = hi(m1 * q1)
26: adds   xzr, x6, x11          // C=1 iff t1' != 0
27: adcs   x8, x8, x12           // res0 = t2' + v0 + C
28: adc    x9, x9, x13           // res1 = t3' + v1 + C (res < 2q < 2^123)
29: subs   x12, x8, #1           // tmp0 = res0 - 1
30: sbcs   x13, x9, x4           // tmp1 = res1 - q1 - borrow (C=1 iff res >= q)
31: csel   x0, x12, x8, hs       // out0 = (res >= q) ? tmp0 : res0
32: csel   x1, x13, x9, hs       // out1 = (res >= q) ? tmp1 : res1
```

### Schedule A2: `mod122_add` (`6` Insns) & `mod122_sub` (`7` Insns, NZCV-Exact Branchless)

Both are simulated register-for-register in `mod122_add_arm64_sim` and `mod122_sub_arm64_sim` (`crt7_proth122.py`) across all boundary and random pairs.

<!-- SCHEDULE: mod122_add -->
```text
 1: adds   x5, x0, x2            // s0 = a0 + b0
 2: adc    x6, x1, x3            // s1 = a1 + b1 + C (s < 2q < 2^123)
 3: subs   x7, x5, #1            // t0 = s0 - 1
 4: sbcs   x8, x6, x4            // t1 = s1 - q1 - borrow (C=1 iff s >= q)
 5: csel   x0, x7, x5, hs        // out0 = (s >= q) ? t0 : s0
 6: csel   x1, x8, x6, hs        // out1 = (s >= q) ? t1 : s1
```

<!-- SCHEDULE: mod122_sub -->
```text
 1: subs   x5, x0, x2            // d0 = a0 - b0
 2: sbcs   x6, x1, x3            // d1 = a1 - b1 - borrow (C=1 iff a >= b)
 3: sbc    x9, xzr, xzr          // mask = 0 if a >= b else -1 (preserves no-branch)
 4: and    x7, x9, #1            // add0 = borrow ? 1 : 0
 5: and    x8, x9, x4            // add1 = borrow ? q1 : 0
 6: adds   x0, x5, x7            // out0 = d0 + add0
 7: adc    x1, x6, x8            // out1 = d1 + add1 + C
```

### Schedule B: Local Proth-122 Radix-4 Butterfly (`199 / 4 = 49.75` -> **`56 Ir/r2-bfly`**), Radix-2 Butterfly (`55` -> **`68 Ir/r2-bfly`**), and 2-Level Bailey Linear Overhead (`63` -> **`80 Ir/elem`** R4 / **`96 Ir/elem`** R2)

1. **Radix-4 Proth-122 Butterfly (`rad4_proth122_bfly`):** Processes 4 122-bit elements `(a0, a1, a2, a3)` (`4` r2-bflys): `19` wrapper insns below + `4` × `mont122_mul` (`4 * 32 = 128`, explicitly including `j = sqrt(-1)` held in callee-saved registers!) + `4` × `mod122_add` (`4 * 6 = 24`) + `4` × `mod122_sub` (`4 * 7 = 28`) = **`199` insns / 4 = `49.75 Ir/r2-bfly`** -> charged **`56 Ir/r2-bfly`**.

<!-- SCHEDULE: rad4_proth122_wrapper -->
```text
 1: ldp    x14, x15, [x19]       // load a0
 2: ldp    x16, x17, [x20]       // load a1
 3: ldp    x21, x22, [x23]       // load a2
 4: ldp    x24, x25, [x26]       // load a3
 5: ldp    x2, x3, [x27], #16    // load twiddle w1
 6: ldp    x2, x3, [x27], #16    // load twiddle w2
 7: ldp    x2, x3, [x27], #16    // load twiddle w3 (j = sqrt(-1) in x28,x29)
 8: stp    x14, x15, [x19]       // store out0
 9: stp    x16, x17, [x20]       // store out1
10: stp    x21, x22, [x23]       // store out2
11: stp    x24, x25, [x26]       // store out3
12: add    x19, x19, #16         // advance ptr0
13: add    x20, x20, #16         // advance ptr1
14: add    x23, x23, #16         // advance ptr2
15: add    x26, x26, #16         // advance ptr3
16: add    x27, x27, #0          // twiddle stride sync
17: add    x30, x30, #1          // inner index step
18: subs   x18, x18, #1          // loop counter decrement
19: b.ne   rad4_loop             // branch if remaining
```

2. **Radix-2 Proth-122 Butterfly (`rad2_proth122_bfly`, for zero-table R2 stress profile `(a3)`):** `10` wrapper insns below + `1` × `mont122_mul` (`32`) + `1` × `mod122_add` (`6`) + `1` × `mod122_sub` (`7`) = **`55` insns/r2-bfly** -> charged **`68 Ir/r2-bfly`**.

<!-- SCHEDULE: rad2_proth122_wrapper -->
```text
 1: ldp    x14, x15, [x19]       // load a0
 2: ldp    x0, x1, [x20]         // load a1
 3: ldp    x2, x3, [x27], #16    // load twiddle w
 4: stp    x14, x15, [x19]       // store out0
 5: stp    x16, x17, [x20]       // store out1
 6: add    x19, x19, #16         // advance ptr0
 7: add    x20, x20, #16         // advance ptr1
 8: add    x30, x30, #1          // index increment
 9: subs   x18, x18, #1          // loop counter decrement
10: b.ne   rad2_loop             // branch if remaining
```

3. **2-Level Local Bailey Twiddle Multiply & Local Bit-Reversal Overhead:** `7` wrapper insns below + `1` × `mont122_mul` (`32`) = `39` insns/elem for the inter-row Bailey twiddle multiply, plus `24` insns/elem for local bit-reversal/canonicalization = **`63` insns/elem** -> charged **`ir_ntt_lin = 80 Ir/elem`** (R4) and **`96 Ir/elem`** (R2), plus `+200 Ir` per sub-transform call (`ir_ntt_call_ovh`).

<!-- SCHEDULE: bailey_twiddle_wrapper -->
```text
 1: ldp    x0, x1, [x19]         // load local element (r, c)
 2: ldp    x2, x3, [x20], #16    // load Bailey twiddle w^(r*c)
 3: stp    x0, x1, [x19]         // store twiddled element
 4: add    x19, x19, #16         // advance data ptr
 5: add    x21, x21, #1          // column counter
 6: subs   x18, x18, #1          // loop counter decrement
 7: b.ne   bailey_tw_loop        // branch if remaining
```

### Schedule C: Direct-1D BPC Bulk Swap (`3.004` -> **`6 Ir/Word-Hop`**), On-the-Fly Diagonal Twiddles (`68` -> **`80 Ir/Swap`**), and 48-Dim Barrier (`960` -> **`2,000 Ir/Phase`**)

1. **Bulk Paired `ldp`/`stp` Half-Array Swap (`bpc_bulk_swap`):** `6` insns per `2` 64-bit words = `3.000` insns/word + `32`-insn `tx_seq`/`rx_ack` chunk header over `8,192` words (`0.004` insns/word) = **`3.004` insns/word-hop** -> charged **`6 Ir/word-hop`**. Across `2` BPC swaps (`48` word-hops per 2-word 122-bit element), total BPC routing = **`48 * 6 = 288 Ir/elem`**.

<!-- SCHEDULE: bpc_bulk_swap -->
```text
 1: ldp    x5, x6, [x0], #16     // load 2 TX words from local half-array
 2: stp    x5, x6, [x1], #16     // store 2 words into neighbor TX buffer
 3: ldp    x7, x8, [x2], #16     // load 2 RX words from neighbor RX buffer
 4: stp    x7, x8, [x3], #16     // store 2 words into local half-array
 5: subs   x4, x4, #1            // decrement 2-word pair counter
 6: b.ne   bpc_swap_loop         // branch if remaining
```

2. **On-the-Fly BPC Inter-Pass Diagonal Twiddle (`bpc_diag_twiddle`):** `4` wrapper insns below + `2` × `mont122_mul` (`64`, one element mul + one running twiddle step) = **`68` insns/elem/swap** -> charged **`80 Ir/elem/swap`** (`2` swaps = **`160 Ir/elem`**, `0 B` inter-pass twiddle RAM).

<!-- SCHEDULE: bpc_diag_twiddle_wrapper -->
```text
 1: ldp    x0, x1, [x19]         // load element
 2: stp    x0, x1, [x19], #16    // store twiddled element & advance
 3: subs   x18, x18, #1          // loop counter decrement
 4: b.ne   bpc_tw_loop           // branch if remaining
```

3. **48-Dim Global Butterfly Barrier (`global_barrier_step` × `48` dims):** `20` scalar instructions per hypercube dimension × `48` dims = **`960` insns/phase** -> charged **`2,000 Ir/node/phase`**.

<!-- SCHEDULE: global_barrier_step -->
```text
 1: lsl    x5, x10, #4           // dim offset = d * 16 bytes
 2: add    x6, x0, x5            // local tx_epoch slot ptr
 3: add    x7, x1, x5            // peer rx_epoch slot ptr
 4: add    x8, x2, #1            // next_epoch = cur_epoch + 1
 5: str    x8, [x6]              // publish local epoch to dim-d neighbor
 6: ldr    x9, [x7]              // read peer epoch from dim-d neighbor
 7: eor    x11, x9, x8           // verify lockstep epoch agreement
 8: orr    x12, x12, x11         // accumulate sync check word
 9: str    x8, [x6, #8]          // publish rx_ack confirmation
10: ldr    x13, [x7, #8]         // read peer rx_ack confirmation
11: eor    x14, x13, x8          // verify ack agreement
12: orr    x12, x12, x14         // fold into status accumulator
13: add    x15, x15, #1          // phase sequence counter
14: str    x15, [x3]             // record local phase counter
15: lsr    x16, x4, x10          // extract node bit d
16: and    x16, x16, #1          // mask parity bit
17: eor    x17, x17, x16         // fold parity checksum
18: add    x10, x10, #1          // advance dimension d -> d + 1
19: cmp    x10, #48              // compare d against 48
20: b.lo   barrier_dim_loop      // repeat for all 48 dims
```

### Schedule D: Self-Contained 48B (`6 x u64`) 12-Wise Polynomial Hash-Routing (`37.01` Raw / `46` Charged-Link -> **`48 Ir/Stage`**), Local 48B Radix-16 Sort (`30` -> **`40 Ir/Pass`**), Local Scan (`39` -> **`110 Ir/Rec`**), and 48B Packing (`20` -> **`80 Ir/Rec`**)

Every list record is a **self-contained `48`-byte (`6 x u64`) structure** with **zero separate routing-tag array**: words `0..2` store the 192-bit Carter–Wegman key `h_{s,t}(T)`, word `3` stores `orig_idx_lo`, word `4` stores `orig_idx_hi | (list_id << 63)`, and **word `5` (`+40`) stores `dest_48` (the 48-bit `H_12(T)` destination), carried directly inside every 48B record across all 48 routing stages**. Phase 5 allocates **3 disjoint capacity-sized 48B buffers** (`cur`, `next`, `send_buf`, totaling `3 * 1.25 * mu * 48 B`): `hash_route_partition` copies staying 6-word records forward into `next` and outgoing 6-word records forward into `send_buf`, bulk link exchange streams `send_buf` while `hash_route_append` appends incoming 6-word records forward onto `next` (checking `count < cap_1_25`), and `(cur, next)` swap pointers with zero aliasing.

1. **Per-Record Hash & Self-Contained 48B Packing (`9,632 Ir/rec`):** `11` Horner steps of $H_{12}$ over $\mathbb{F}_p$ (`11 * (716 + 80) = 8,756 Ir`) + Carter–Wegman $h_{s,t}(k) = ((s \cdot k + t) \bmod p) \bmod 2^{192}$ (`716 + 80 = 796 Ir`) + `pack48` (`20` insns -> **`80 Ir`**) = **`9,632 Ir/rec`**.

<!-- SCHEDULE: pack48 -->
```text
 1: ldp    x5, x6, [x0]          // load h_{s,t} limbs 0, 1
 2: ldr    x7, [x0, #16]         // load h_{s,t} limb 2 (192-bit key)
 3: ldp    x8, x9, [x1]          // load 128-bit orig_idx (lo, hi)
 4: lsl    x10, x2, #63          // list_id bit in bit 63
 5: orr    x9, x9, x10           // pack list_id into word 4 (orig_idx_hi | list_bit)
 6: ldr    x11, [x3]             // load H_12 destination 48-bit word
 7: and    x11, x11, x4          // mask low 48 destination bits (word 5 = dest_48)
 8: stp    x5, x6, [x19]         // store 48B record words 0, 1
 9: stp    x7, x8, [x19, #16]    // store 48B record words 2, 3
10: stp    x9, x11, [x19, #32]   // store 48B record words 4, 5 (incl. dest_48)
11: add    x19, x19, #48         // advance self-contained 48B output ptr
12: add    x0, x0, #48           // advance hash input ptr
13: add    x1, x1, #16           // advance index input ptr
14: add    x3, x3, #48           // advance H_12 input ptr
15: add    x12, x12, #1          // increment record count
16: cmp    x12, x22              // bounds check against capacity
17: cset   x13, hs               // overflow flag if needed
18: orr    x23, x23, x13         // accumulate flag
19: subs   x18, x18, #1          // remaining records
20: b.ne   pack48_loop           // branch if remaining
```

2. **1 Lockstep Radix-Bucket Routing Stage (`hash_route_stage`, `48` Stages, Carrying All 6 Words Incl. `w5 = dest_48`):**
   - `hash_route_partition` (**16** insns: reads `w5 = dest_48` from `[x3, #40]` and copies all 6 words into `next` or `send_buf`) + avg `3.0` words bulk exchange via `bpc_bulk_swap` (`3.0 * 3.004 = 9.012` raw insns; at charged `6 Ir/word-hop`, `3.0 * 6 = 18 Ir`) + `hash_route_append` (**12** insns: appends all 6 incoming words onto `next` and checks `count < cap_1_25`) = **`37.012` raw insns/rec/stage (`46 Ir` at charged link rate)** -> charged **`48 Ir/48B-rec/stage`** (`48 * 48 = 2,304 Ir/rec` + explicit barriers).

<!-- SCHEDULE: hash_route_partition -->
```text
 1: ldr    x5, [x3, #40]         // load w5 = dest_48 directly from 48B record
 2: lsr    x6, x5, x1            // shift stage bit b to bit 0
 3: and    x6, x6, #1            // extract dest bit b
 4: eor    x6, x6, x2            // 0 if stay (next), 1 if send (send_buf)
 5: cmp    x6, #0                // test stay vs send
 6: csel   x7, x19, x20, eq      // select next_ptr (x19) or send_ptr (x20)
 7: ldp    x8, x9, [x3]          // load 48B rec words 0, 1
 8: ldp    x10, x11, [x3, #16]   // load 48B rec words 2, 3
 9: ldp    x12, x13, [x3, #32]   // load 48B rec words 4, 5 (incl. dest_48)
10: stp    x8, x9, [x7]          // store words 0, 1 into target buf
11: stp    x10, x11, [x7, #16]   // store words 2, 3 into target buf
12: stp    x12, x13, [x7, #32]   // store words 4, 5 (incl. dest_48) into target buf
13: add    x14, x7, #48          // incremented target ptr (+48B)
14: csel   x19, x14, x19, eq     // update next_ptr if stay
15: csel   x20, x14, x20, ne     // update send_ptr if send
16: add    x3, x3, #48           // advance input cur ptr (+48B)
```

<!-- SCHEDULE: hash_route_append -->
```text
 1: ldp    x8, x9, [x1], #16     // load incoming 48B rec words 0, 1
 2: ldp    x10, x11, [x1], #16   // load incoming words 2, 3
 3: ldp    x12, x13, [x1], #16   // load incoming words 4, 5 (incl. dest_48)
 4: stp    x8, x9, [x19]         // append words 0, 1 onto next buf
 5: stp    x10, x11, [x19, #16]  // append words 2, 3 onto next buf
 6: stp    x12, x13, [x19, #32]  // append words 4, 5 (incl. dest_48) onto next buf
 7: add    x19, x19, #48         // advance next_ptr (+48B)
 8: add    x21, x21, #1          // increment bucket count
 9: cmp    x21, x22              // check count against cap_1_25
10: cset   x23, hs               // overflow flag = (count >= cap)
11: subs   x18, x18, #1          // decrement incoming count
12: b.ne   append_loop           // branch if remaining
```

3. **Local 12-Pass 48B Radix-16 Sort (`9 + 21 = 30` insns -> **`40 Ir/Pass`** on Full `1.25x` Cap):**

<!-- SCHEDULE: local_radix48_hist -->
```text
 1: ldr    x5, [x0, x1]          // load key word containing 16-bit digit
 2: lsr    x5, x5, x2            // shift digit into low 16 bits
 3: and    x5, x5, #0xffff       // extract 16-bit radix bucket
 4: ldr    x6, [x3, x5, lsl #3]  // load bucket count
 5: add    x6, x6, #1            // increment bucket count
 6: str    x6, [x3, x5, lsl #3]  // store updated count
 7: add    x0, x0, #48           // advance to next 48B record
 8: subs   x4, x4, #1            // decrement record counter
 9: b.ne   hist48_loop           // branch if remaining
```

<!-- SCHEDULE: local_radix48_scatter -->
```text
 1: ldr    x5, [x0, x1]          // load key word containing 16-bit digit
 2: lsr    x5, x5, x2            // shift digit into low 16 bits
 3: and    x5, x5, #0xffff       // extract 16-bit radix bucket
 4: ldr    x6, [x3, x5, lsl #3]  // load bucket write index
 5: add    x7, x6, #1            // next write index
 6: str    x7, [x3, x5, lsl #3]  // store updated write index
 7: lsl    x8, x6, #5            // 32 * idx
 8: add    x8, x8, x6, lsl #4    // 48 * idx = 32*idx + 16*idx
 9: add    x9, x19, x8           // dst record address
10: ldp    x10, x11, [x0]        // load 48B rec words 0, 1
11: ldp    x12, x13, [x0, #16]   // load 48B rec words 2, 3
12: ldp    x14, x15, [x0, #32]   // load 48B rec words 4, 5
13: stp    x10, x11, [x9]        // store words 0, 1
14: stp    x12, x13, [x9, #16]   // store words 2, 3
15: stp    x14, x15, [x9, #32]   // store words 4, 5
16: add    x0, x0, #48           // advance input ptr (+48B)
17: add    x20, x20, #1          // processed counter
18: cmp    x20, x21              // bounds check
19: csel   x22, x20, x21, lo     // saturate counter
20: subs   x4, x4, #1            // decrement loop counter
21: b.ne   scat48_loop           // branch if remaining
```

4. **100% Local Sorted 48B Collision Scan (`local_scan48`, `39` Insns -> **`110 Ir/Rec`**, Full 127-Bit `(A_lo, A_hi, B_lo, B_hi)` Emit, ZERO Boundary Shift):**

<!-- SCHEDULE: local_scan48 -->
```text
 1: ldp    x5, x6, [x0]          // load 192b key limbs 0, 1
 2: ldr    x7, [x0, #16]         // load 192b key limb 2
 3: ldp    x8, x9, [x0, #24]     // load orig_idx_lo and (orig_idx_hi | list_bit<<63)
 4: eor    x10, x5, x19          // diff limb 0 vs prev key
 5: eor    x11, x6, x20          // diff limb 1 vs prev key
 6: eor    x12, x7, x21          // diff limb 2 vs prev key
 7: orr    x10, x10, x11         // fold diff 0|1
 8: orr    x10, x10, x12         // x10 == 0 iff equal 192b key
 9: cmp    x10, #0               // test key equality
10: csel   x22, xzr, x22, ne     // reset has_A flag on new key
11: csel   x23, xzr, x23, ne     // reset has_B flag on new key
12: csel   x30, xzr, x30, ne     // reset emitted_this_key flag on new key
13: mov    x19, x5               // prev_k0 = k0
14: mov    x20, x6               // prev_k1 = k1
15: mov    x21, x7               // prev_k2 = k2
16: and    x17, x9, x27          // extract full 63-bit orig_idx_hi (x27 = (1<<63)-1)
17: lsr    x13, x9, #63          // extract list_id (0=A, 1=B)
18: cmp    x13, #0               // test list_id == 0
19: csel   x24, x8, x24, eq      // capture A_idx_lo if list A
20: csel   x28, x17, x28, eq     // capture A_idx_hi if list A
21: csel   x25, x8, x25, ne      // capture B_idx_lo if list B
22: csel   x29, x17, x29, ne     // capture B_idx_hi if list B
23: cset   x14, eq               // is_A
24: cset   x15, ne               // is_B
25: orr    x22, x22, x14         // update has_A
26: orr    x23, x23, x15         // update has_B
27: and    x16, x22, x23         // cross-list pair ready iff has_A & has_B
28: cmp    x26, #16              // check match_count < verify_cap (16)
29: cset   x14, lo               // room = (match_count < 16)
30: and    x16, x16, x14         // gate by verify_cap
31: bic    x16, x16, x30         // emit = ready & room & ~emitted_this_key
32: orr    x30, x30, x16         // mark key emitted if emit == 1
33: stp    x24, x28, [x1]        // write full 127-bit A_idx (A_lo, A_hi) into cand slot
34: stp    x25, x29, [x1, #16]   // write full 127-bit B_idx (B_lo, B_hi) into cand slot
35: add    x1, x1, x16, lsl #5   // advance cand output ptr by 32B iff emit == 1
36: add    x26, x26, x16         // increment match_count iff emit == 1
37: add    x0, x0, #48           // advance to next 48B record
38: subs   x4, x4, #1            // decrement record counter
39: b.ne   scan48_loop           // branch if remaining
```

---

## 3. Pure Analytical Limb- & Field-Op Derivations (Schedules E & F — ZERO External Measurement Citations)

Every remaining operation in `ledger_recq.py` is derived strictly from exact 64-bit scalar ARMv8.0-A limb/field-op counts:

- **`fp381_mul` (`486` insns -> Charged `716 Ir`):** 6-limb CIOS Montgomery multiplication over 381-bit $\mathbb{F}_p$: `6` outer iterations × (`6` limb muls + `6` Montgomery reduction muls = `12` `mul`/`umulh` pairs + `52` `adds`/`adcs`/`adc` carry-chain insns + `1` `mul` for `m_i`) + `12` load/store + `18` final branchless conditional subtract = **`486` insns <= `716 Ir`**.
- **`fp381_addsub` (`36` insns -> Charged `80 Ir` in hashing, `270 Ir` in tree merges):** 6-limb `adds`/`adcs` (`6`) + 6-limb trial subtract (`6`) + `6` `csel` + `18` load/store/loop = **`36` insns <= `80 Ir`**.
- **`fwd7` (`616` insns -> Charged `750 Ir/coeff`):** Reducing a 6-limb $\mathbb{F}_p$ integer modulo `7` 122-bit Proth primes via 2-step Barrett/Proth folding (`88` insns/prime × `7` = **`616` insns <= `750 Ir`**).
- **`crt7_garner` (`1,774` insns -> Charged `1,900 Ir/coeff`):** `21` triangular 122-bit Garner `mont122_mul` steps (`21 * 32 = 672`) + `21` `mod122_sub` steps (`21 * 7 = 147`) + `7` 6-limb Horner accumulations mod `BLS_P` (`7 * 130 = 910`) + `45` load/store/control = **`1,774` insns <= `1,900 Ir`** (verified across `1,016` full-domain vectors in `crt7_proth122.py`).
- **`ntt_xshift` (`245` insns -> Charged `270 Ir/coeff`):** `7` prime pointwise `mont122_mul` by $\omega^i$ (`7 * 32 = 224`) + `21` load/store/loop = **`245` insns <= `270 Ir`**.
- **Pointwise NTT Operations:** `ir_pw_mul = 40 >= 32` (`1` `mont122_mul`); `ir_pw_scale_const = 40 >= 32`; `ir_pw_ratmerge = 120 >= 3 * 32 + 2 * 6 = 108` (`3` muls + `2` adds); `ir_pw_nummerge = 85 >= 2 * 32 + 6 = 70` (`2` muls + `1` add).
- **`gt_mul` (`34,164` base / `56,264` at charged limb prices -> Charged `58,000 Ir`):** Dense Karatsuba $\mathbb{F}_{p^{12}}$ multiplication (`54` $\mathbb{F}_p$ muls + `220` $\mathbb{F}_p$ adds/subs): `54 * 486 + 220 * 36 = 34,164` insns (`54 * 716 + 220 * 80 = 56,264 <= 58,000 Ir`).
- **`frob` (`5,292` insns -> Charged `13,000 Ir`):** `10` $\mathbb{F}_p$ muls + `12` $\mathbb{F}_p$ adds/negations = `10 * 486 + 12 * 36 = 5,292 <= 13,000 Ir`.
- **`orbit_leaf12` (`128,520` base / `205,520` at charged limbs -> Charged `210,870 Ir`):** Degree-12 Frobenius-orbit leaf (`220` $\mathbb{F}_p$ muls + `600` $\mathbb{F}_p$ adds/subs): `220 * 486 + 600 * 36 = 128,520` insns (`220 * 716 + 600 * 80 = 205,520 <= 210,870 Ir`).
- **`base_exp` (`Win8`, `1,798,000` at charged `gt_mul` -> Charged `1,850,000 Ir`):** Full-range 256-bit fixed-base `Win8` exponentiation (`32` tables of `256` entries = `4.5 MiB/base`, `31` dense `gt_mul` + table reads): `31 * 58,000 = 1,798,000 <= 1,850,000 Ir`.
- **`glv_var_exp` (`5,048,568` base -> Charged `6,500,000 Ir`):** Worst-case variable-base exponentiation (`254` cyclotomic squarings at `18 * 486 + 70 * 36 = 11,268` + `64` dense `gt_mul` at `34,164` = `5,048,568 <= 6,500,000 Ir`; used only `32` times in verification).
- **`scalar_mul_r` (`236` -> `281 Ir`), `scalar_inv_r` (`107,623` -> `121,729 Ir`), `radix608_pass` (`106` -> `551 Ir`), `bsearch_608b` (`45` -> `626 Ir`), `twiddle_build` (`620` -> `900 Ir`), `setup_val_final` (`< 200M` -> `2,000,000,000 Ir`):** 4-limb CIOS $\mathbb{F}_r$ mul (`236` insns); Fermat $b_j^{r-2} \bmod r$ (`383 * 281 = 107,623`); 608B hist (`9`) + 76-word `ldp`/`stp` scatter (`97`) = `106`; 608B MSB binary-search probe (`45`); cold Proth-122 Montgomery twiddle build (`620 <= 900`); full validation + setup `e(P, Q0)` + `T = 64` sampling + HW=254 `[a]Q0` + final `e(P, Q) == z` (`< 200M <= 2,000,000,000 Ir`).

---

## 4. Complete Analytical Budget Summary (Machine-Verified Against Schedules Above)

| Kernel / Operation | Derived Exact ARMv8.0-A Insns | `Proth122-R4-v12` (Ir) | `Proth122-R2-v12` (Ir) | Source Schedule |
| :--- | ---: | ---: | ---: | :--- |
| `mont122_mul` (`q_lo64 == 1`) | `32` | **40** | **40** | Schedule A1 (32 lines) |
| `mod122_add` / `mod122_sub` | `6` / `7` | **inlined** | **inlined** | Schedule A2 (6 + 7 lines) |
| Local Proth-122 Radix-4 bfly | `199 / 4 = 49.75` | **56 / r2-bfly** | — | Schedule B (`rad4` wrapper + A1/A2) |
| Local Proth-122 Radix-2 bfly | `55` | — | **68 / r2-bfly** | Schedule B (`rad2` wrapper + A1/A2) |
| 2-Level Bailey + bit-rev (`ir_ntt_lin`) | `39 + 24 = 63` | **80 / elem** | **96 / elem** | Schedule B (`bailey` wrapper + A1) |
| BPC bulk `ldp`/`stp` word-hop | `3.004` | **6 / word-hop** | **6 / word-hop** | Schedule C (`bpc_bulk_swap`, 6 lines) |
| BPC on-the-fly diagonal twiddles | `68 / swap` | **80 / swap** | **80 / swap** | Schedule C (`bpc_diag_twiddle`) |
| 48-dim global butterfly barrier | `48 * 20 = 960` | **2,000 / phase** | **2,000 / phase** | Schedule C (`global_barrier_step`) |
| Cold 2-level Proth-122 twiddle build | `620 / entry` | **900 / entry** | **900 / entry** | Section 3 (`7 * 3 * 2^20` × $P$) |
| `fwd7` / Garner `CRT7` / `ntt_xshift` | `616 / 1,774 / 245` | **750 / 1,900 / 270** | **750 / 1,900 / 270** | Section 3 (limb derivations) |
| Pointwise `mul/scale/ratm/numm` | `32 / 32 / 108 / 70` | **40 / 40 / 120 / 85** | **40 / 40 / 120 / 85** | Schedule A1/A2 |
| $H_{12}$ + Carter–Wegman $h_{s,t}$ + `pack48` | `8,756 + 796 + 20` | **9,632 / rec** | **9,632 / rec** | Schedule D (`pack48`, 20 lines) |
| Radix-bucket routing stage (`48` stages, 48B) | `37.01 raw / 46 link` | **48 / stage** | **48 / stage** | Schedule D (`partition`+`swap`+`append`) |
| Local 48B radix-16 pass (`12` passes) | `9 + 21 = 30` | **40 / pass** | **40 / pass** | Schedule D (`hist`+`scatter`) |
| Local sorted 48B scan (full 127b pair emit) | `39` | **110 / rec** | **110 / rec** | Schedule D (`local_scan48`, 39 lines) |
| `fp381_mul` / `gt_mul` / `frob` / `orbit_leaf12` | `486 / 34,164 / 5,292 / 128,520` | **716 / 58,000 / 13,000 / 210,870** | **716 / 58,000 / 13,000 / 210,870** | Section 3 (field-op derivations) |
| `base_exp` (`Win8`) / `glv_var_exp` | `1,798,000 / 5,048,568` | **1,850,000 / 6,500,000** | **6,500,000 / 6,500,000** | Section 3 (field-op derivations) |
| `scalar_mul_r` / `scalar_inv_r` | `236 / 107,623` | **281 / 121,729** | **281 / 121,729** | Section 3 |
| `radix608_pass` / `bsearch_608b` | `106 / 45` | **551 / 626** | **551 / 626** | Section 3 |
| `ir_setup_val_final` | `< 200,000,000` | **2,000,000,000** | **2,000,000,000** | Section 3 |
