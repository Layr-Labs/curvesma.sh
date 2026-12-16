# Line-by-Line Scalar ARMv8.0-A Kernel Schedules & Synchronous Fixed-Clock Multi-Block Direct-1D `7x122`-Bit Proth-$2^{85}$ BPC Hypercube Specification (`bls12-381-fixed-g1-invert-g2`)

This document provides **machine-verified, literal line-by-line scalar ARMv8.0-A instruction schedules** (strictly general-purpose 64-bit integer registers `x0..x30`, one ARMv8.0-A instruction per numbered line, zero SIMD/NEON/FP instructions) for every dominant computational and coordination kernel charged in `ledger_recq.py`, together with the **pure protected-model** $P = 2^{48}$ **synchronous fixed-clock parallel word-RAM** specification under `classical-group-work-v2` (**zero abstract bank-select instructions, zero 2D doubling or 2D carry, zero spin-wait loops**).

Per `classical-group-work-v2.json` (*"Analytical instruction-equivalent bounds are sufficient; machine code and a production-size run are not required"* and *"Sum all processors' work, including coordination; elapsed time does not define the score"*), this package is a pure **9-file Python-stdlib analytical submission** with **zero** bundled C files. Every dominant kernel below is written as a **100%-inlined, self-contained scalar ARMv8.0-A instruction sequence** (zero wrapper gluing, explicit `[sp]` spills in `rad4_proth122_bfly`, zero SIMD/NEON/FP), **parsed directly from this file and dynamically executed instruction-for-instruction** by the scalar ARMv8.0-A VM `arm64_exec_schedule` in `arm64_vm_recq.py` on real byte-addressed memory (`bytearray`), proving bit-exact functional equivalence and `charged_ir >= dynamic_ir / n_ops` across all `35` budget checks.

---

## 1. Synchronous Fixed-Clock Parallel Word-RAM Model ($P = 2^{48}$ Scalar ARMv8.0-A Cores)

- **Explicit Parallel Architecture Assumption (Synchronous Fixed-Clock Model):** The cluster consists of $P = 2^{48} = \texttt{281,474,976,710,656}$ identical ordinary 64-bit scalar ARMv8.0-A processors in standard binary numbering (`node_id = u` in $\{0, \dots, 2^{48} - 1\}$), connected as a 48-dimensional binary hypercube driven by a common global synchronous clock. Within every `8,192`-word phase, all processors execute identical constant-instruction branchless basic blocks, and every communication phase executes explicit `tx_seq`/`rx_ack` edge-slot headers in bulk `ldp`/`stp` transfers (`6 Ir/word-hop`) plus an explicit 48-dimensional global butterfly barrier (`2,000 Ir/node/phase`). All instructions across all $P$ processors — including data movement, control headers, on-the-fly diagonal twiddles, coset twists, and global barriers — are summed explicitly per `classical-group-work-v2`.
- **Per-Node Native 48-Bit Memory (`<= 252.05 TiB < 256 TiB`):** Peak memory on any processor (Phase 5 hash-routing at $M = 216{,}590{,}844{,}878{,}380{,}139{,}313{,}889{,}280$ with `3` disjoint `1.25x` capacity-sized `48B` = `6 x u64` buffers `cur`, `next`, `send_buf` = `3.75x`, zero separate tag array, zero buffer aliasing) is **`277,122,364,929,264 B` <= `252.0414 TiB` <= `252.05 TiB`** (`2^47.9776 B`), leaving **`>= 3.95 TiB`** headroom strictly below `256 TiB = 2^48 B`. Fixed per-node overhead is `12 MiB` (48 double-buffered `256 KiB` neighbor links) + `22.5 MiB` (`Win8` tables) + `336 MiB` (7-prime 2-level local Proth-122 twiddles) + `16 MiB` (scratch) = **`386.5 MiB`**.
- **Direct-1D 2-Swap, 3-Pass `u_hi`-First BPC Cooley–Tukey Index Bijection ($N = 2^L$, $72 \le L \le 85$, $P = 2^{48}$):**
  Let $N_{\text{loc}} := N / P = 2^{L - 48} \ge 2^{24}$ (at $B_0 = 2^{79}, c = 15$, $N = (c + 1) B_0 = 2^{83}$ and $N_{\text{loc}} = 2^{35}$). Write each time index $n \in \{0, \dots, N - 1\}$ and frequency index $k \in \{0, \dots, N - 1\}$ as
  $$n = 2^{48}\mathrm{loc} + 2^{24} u_{\text{hi}} + u_{\text{lo}}, \qquad k = (2^{24} N_{\text{loc}}) k_3 + N_{\text{loc}} k_2 + k_{\text{lo}},$$
  with $0 \le \mathrm{loc}, k_{\text{lo}} < N_{\text{loc}}$ and $0 \le u_{\text{hi}}, u_{\text{lo}}, k_2, k_3 < 2^{24}$, where processor ID is $u = 2^{24} u_{\text{hi}} + u_{\text{lo}} \in \{0, \dots, 2^{48} - 1\}$ and cyclic placement stores $a[n]$ at `(node = (u_hi, u_lo), local = loc)`. Since $2^{48} N_{\text{loc}} = N$, the DFT kernel factors identically as:
  $$\omega_N^{n k} = \underbrace{\omega_{N_{\text{loc}}}^{\mathrm{loc} \cdot k_{\text{lo}}}}_{\text{Pass 1}} \cdot \underbrace{\omega_N^{2^{24} u_{\text{hi}} k_{\text{lo}}}}_{\text{Twiddle 1}} \cdot \underbrace{\omega_{2^{24}}^{u_{\text{hi}} k_2}}_{\text{Pass 2}} \cdot \underbrace{\omega_N^{u_{\text{lo}}(k_{\text{lo}} + N_{\text{loc}} k_2)}}_{\text{Twiddle 2}} \cdot \underbrace{\omega_{2^{24}}^{u_{\text{lo}} k_3}}_{\text{Pass 3}}.$$
  Splitting $k_{\text{lo}} = (h, m)$ ($|m| = 24$ low bits, $|h| = L - 72 \le 13$ high bits):
  1. **Pass 1 (Local NTT on all $L - 48$ local bits + Twiddle 1):** Each node runs a 2-level local Bailey NTT on its $N_{\text{loc}}$ elements (`loc -> k_lo = (h, m)`), then multiplies on-the-fly by **$\omega_N^{2^{24} u_{\text{hi}} k_{\text{lo}}}$** (`bpc_diag_twiddle`). State: `node = (u_hi, u_lo)`, `local = (h, m)`.
  2. **Swap 1 (`u_hi`-first BPC dims `24..47`):** Swaps `u_hi` (node bits `24..47`) with `m` (local bits `0..23`) via `24` nearest-neighbor half-array exchanges (`bpc_bulk_swap`). State: `node = (m, u_lo)`, `local = (h, u_hi)`.
  3. **Pass 2 (Local `2^{24}`-pt NTT on `u_hi -> k_2` + Twiddle 2):** Each node runs `2^{L - 72}` local `2^{24}`-point NTTs (`u_hi -> k_2`), then multiplies on-the-fly by **$\omega_N^{u_{\text{lo}}(k_{\text{lo}} + N_{\text{loc}} k_2)}$** (`bpc_diag_twiddle`, where `k_lo = (h, m)` is local!). State: `node = (m, u_lo)`, `local = (h, k_2)`.
  4. **Swap 2 (BPC dims `0..23`):** Swaps `u_lo` (node bits `0..23`) with `k_2` (local bits `0..23`) via `24` nearest-neighbor half-array exchanges (`bpc_bulk_swap`). State: `node = (m, k_2)`, `local = (h, u_lo)`.
  5. **Pass 3 (Local `2^{24}`-pt NTT on `u_lo -> k_3`):** Each node runs `2^{L - 72}` local `2^{24}`-point NTTs (`u_lo -> k_3`), placing frequency $k = (2^{24} N_{\text{loc}}) k_3 + N_{\text{loc}} k_2 + (2^{24} h + m)$ bijectively at `(node = (m, k_2), local = (h, k_3))`.
  Total communication per full 1D NTT: `24 + 24 = 48` half-array dimensions = `24` element-hops = **`48` 64-bit word-hops/elem** (`48 * 6 = 288 Ir/elem`), `2` diagonal twiddle passes (`2 * 80 = 160 Ir/elem`), and `48` global barriers (`2,000 Ir/phase`). Inverse 1D NTT executes the exact reverse sequence Pass 3 -> Swap 2 -> Pass 2 -> Swap 1 -> Pass 1 with inverse twiddles $\omega_N^{-u_{\text{lo}}(k_{\text{lo}} + N_{\text{loc}} k_2)}$ and $\omega_N^{-2^{24} u_{\text{hi}} k_{\text{lo}}}$, returning elements to exact cyclic placement. Verified bit-for-bit using this exact `u_hi`-first `(m, k_2)/(h, k_3)` bijection on a 2-swap, 3-pass `P = 16` (`2 + 2` dims, `N = 256`, `N_loc = 16`, `|h|=2, |m|=2`) BPC simulation in `evidence_recq.py`.
- **3-Pass Running-Twiddle Local Bailey Decomposition ($N_{\text{loc}} \le 2^{35}$, ZERO $R \cdot C$ Inter-Row Table):**
  In a distributed 2-Swap 3-Pass BPC NTT ($N = 2^L$, $72 \le L \le 85$), **all three local passes** (Pass 1 of size $2^{L - 48} \le 2^{35}$, Pass 2 of size $2^{24}$, and Pass 3 of size $2^{24}$) exceed the precomputed $2^{20}$ sub-transform twiddle table (`3 * 2^20` entries/prime = `336 MiB/node`). Every local pass of size $N_{\text{sub}} > 2^{20}$ is factored as $N_{\text{sub}} = R \cdot C$ with $R, C \le 2^{20}$ (so every column and row sub-transform uses ONLY the precomputed `2^20` table): (i) $C$ column NTTs of length $R$, (ii) inter-row twiddle multiplication by $\omega_{N_{\text{sub}}}^{r \cdot c} = (\omega_{N_{\text{sub}}}^r)^c$ generated **on the fly** via running `w_cur = mont122_mul(w_cur, w_row)` (`bailey_running_twiddle`, `68` insns/elem, ZERO stored $R \cdot C$ table!), and (iii) $R$ row NTTs of length $C$. Both `ntt_linear_cost` and `ntt_cyclic_cost` in `ledger_recq.py` explicitly charge `ir_bailey_pass = 110 Ir/elem` (`68` VM-executed `bailey_running_twiddle` + `24` local transpose/bit-rev = `92 <= 110`) across **ALL 3 passes** (`3 * 110 = 330 Ir/elem` + `30` base = `360 Ir/elem` for R4; `3 * 120 + 40 = 400 Ir/elem` for R2). Verified bit-for-bit at `N = 256` (`16 x 16`) in `evidence_recq.py`.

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
 3: sbc    x9, xzr, xzr          // mask = 0 if a >= b else -1 (branchless)
 4: and    x7, x9, #1            // add0 = borrow ? 1 : 0
 5: and    x8, x9, x4            // add1 = borrow ? q1 : 0
 6: adds   x0, x5, x7            // out0 = d0 + add0
 7: adc    x1, x6, x8            // out1 = d1 + add1 + C
```

### Schedule B: 100%-Inlined Proth-122 Radix-4 Butterfly (`197 / 4 = 49.25` -> **`56 Ir/r2-bfly`**), 100%-Inlined Radix-2 Butterfly (`52` -> **`68 Ir/r2-bfly`**), and 100%-Inlined Running-Twiddle Bailey Pass (`68 + 24 = 92` -> **`110 Ir/elem/pass` × ALL 3 Passes**)

Zero wrapper gluing: every butterfly and running-twiddle kernel below is a complete, self-contained ARMv8.0-A instruction sequence (with explicit `[sp]` / `[sp, #16]` stack spills in `rad4_proth122_bfly`) executed live by `arm64_exec_schedule` in `arm64_vm_recq.py` on real Proth-122 byte arrays.

1. **100%-Inlined Radix-4 Proth-122 DIT Butterfly (`rad4_proth122_bfly`, `197` Insns / `4` r2-bflys = `49.25` -> Charged **`56 Ir/r2-bfly`**):**

<!-- SCHEDULE: rad4_proth122_bfly -->
```text
  1: ldp    x0, x1, [x20]         // load a1
  2: ldp    x2, x3, [x23], #16    // load w1
  3: mul    x5, x0, x2            // t1=a1*w1: t0 = lo(a0*b0)
  4: umulh  x6, x0, x2            // c0 = hi(a0*b0)
  5: mul    x7, x0, x3            // lo(a0*b1)
  6: umulh  x8, x0, x3            // hi(a0*b1)
  7: adds   x6, x6, x7            // t1a = c0 + lo(a0*b1)
  8: adc    x8, x8, xzr           // c1a = hi(a0*b1) + C
  9: mul    x7, x1, x2            // lo(a1*b0)
 10: umulh  x9, x1, x2            // hi(a1*b0)
 11: adds   x6, x6, x7            // t1 = t1a + lo(a1*b0)
 12: adcs   x8, x8, x9            // t2a = c1a + hi(a1*b0) + C
 13: adc    x10, xzr, xzr         // c2a = C
 14: mul    x7, x1, x3            // lo(a1*b1)
 15: umulh  x9, x1, x3            // hi(a1*b1)
 16: adds   x8, x8, x7            // t2 = t2a + lo(a1*b1)
 17: adc    x9, x9, x10           // t3 = hi(a1*b1) + c2a + C
 18: neg    x11, x5               // CIOS step 1: m0 = -t0 mod 2^64
 19: mul    x12, x11, x4          // lo(m0 * q1)
 20: umulh  x13, x11, x4          // hi(m0 * q1)
 21: adds   xzr, x5, x11          // C=1 iff t0 != 0
 22: adcs   x6, x6, x12           // t1'
 23: adcs   x8, x8, x13           // t2'
 24: adc    x9, x9, xzr           // t3'
 25: neg    x11, x6               // CIOS step 2: m1 = -t1' mod 2^64
 26: mul    x12, x11, x4          // lo(m1 * q1)
 27: umulh  x13, x11, x4          // hi(m1 * q1)
 28: adds   xzr, x6, x11          // C=1 iff t1' != 0
 29: adcs   x8, x8, x12           // res0
 30: adc    x9, x9, x13           // res1 (< 2q)
 31: subs   x12, x8, #1           // tmp0 = res0 - 1
 32: sbcs   x13, x9, x4           // tmp1 = res1 - q1 - borrow
 33: csel   x14, x12, x8, hs       // out0 = (res >= q) ? tmp0 : res0
 34: csel   x15, x13, x9, hs       // out1 = (res >= q) ? tmp1 : res1
 35: ldp    x0, x1, [x21]         // load a2
 36: ldp    x2, x3, [x23], #16    // load w2
 37: mul    x5, x0, x2            // t2=a2*w2: t0 = lo(a0*b0)
 38: umulh  x6, x0, x2            // c0 = hi(a0*b0)
 39: mul    x7, x0, x3            // lo(a0*b1)
 40: umulh  x8, x0, x3            // hi(a0*b1)
 41: adds   x6, x6, x7            // t1a = c0 + lo(a0*b1)
 42: adc    x8, x8, xzr           // c1a = hi(a0*b1) + C
 43: mul    x7, x1, x2            // lo(a1*b0)
 44: umulh  x9, x1, x2            // hi(a1*b0)
 45: adds   x6, x6, x7            // t1 = t1a + lo(a1*b0)
 46: adcs   x8, x8, x9            // t2a = c1a + hi(a1*b0) + C
 47: adc    x10, xzr, xzr         // c2a = C
 48: mul    x7, x1, x3            // lo(a1*b1)
 49: umulh  x9, x1, x3            // hi(a1*b1)
 50: adds   x8, x8, x7            // t2 = t2a + lo(a1*b1)
 51: adc    x9, x9, x10           // t3 = hi(a1*b1) + c2a + C
 52: neg    x11, x5               // CIOS step 1: m0 = -t0 mod 2^64
 53: mul    x12, x11, x4          // lo(m0 * q1)
 54: umulh  x13, x11, x4          // hi(m0 * q1)
 55: adds   xzr, x5, x11          // C=1 iff t0 != 0
 56: adcs   x6, x6, x12           // t1'
 57: adcs   x8, x8, x13           // t2'
 58: adc    x9, x9, xzr           // t3'
 59: neg    x11, x6               // CIOS step 2: m1 = -t1' mod 2^64
 60: mul    x12, x11, x4          // lo(m1 * q1)
 61: umulh  x13, x11, x4          // hi(m1 * q1)
 62: adds   xzr, x6, x11          // C=1 iff t1' != 0
 63: adcs   x8, x8, x12           // res0
 64: adc    x9, x9, x13           // res1 (< 2q)
 65: subs   x12, x8, #1           // tmp0 = res0 - 1
 66: sbcs   x13, x9, x4           // tmp1 = res1 - q1 - borrow
 67: csel   x16, x12, x8, hs       // out0 = (res >= q) ? tmp0 : res0
 68: csel   x17, x13, x9, hs       // out1 = (res >= q) ? tmp1 : res1
 69: ldp    x0, x1, [x22]         // load a3
 70: ldp    x2, x3, [x23], #16    // load w3
 71: mul    x5, x0, x2            // t3=a3*w3: t0 = lo(a0*b0)
 72: umulh  x6, x0, x2            // c0 = hi(a0*b0)
 73: mul    x7, x0, x3            // lo(a0*b1)
 74: umulh  x8, x0, x3            // hi(a0*b1)
 75: adds   x6, x6, x7            // t1a = c0 + lo(a0*b1)
 76: adc    x8, x8, xzr           // c1a = hi(a0*b1) + C
 77: mul    x7, x1, x2            // lo(a1*b0)
 78: umulh  x9, x1, x2            // hi(a1*b0)
 79: adds   x6, x6, x7            // t1 = t1a + lo(a1*b0)
 80: adcs   x8, x8, x9            // t2a = c1a + hi(a1*b0) + C
 81: adc    x10, xzr, xzr         // c2a = C
 82: mul    x7, x1, x3            // lo(a1*b1)
 83: umulh  x9, x1, x3            // hi(a1*b1)
 84: adds   x8, x8, x7            // t2 = t2a + lo(a1*b1)
 85: adc    x9, x9, x10           // t3 = hi(a1*b1) + c2a + C
 86: neg    x11, x5               // CIOS step 1: m0 = -t0 mod 2^64
 87: mul    x12, x11, x4          // lo(m0 * q1)
 88: umulh  x13, x11, x4          // hi(m0 * q1)
 89: adds   xzr, x5, x11          // C=1 iff t0 != 0
 90: adcs   x6, x6, x12           // t1'
 91: adcs   x8, x8, x13           // t2'
 92: adc    x9, x9, xzr           // t3'
 93: neg    x11, x6               // CIOS step 2: m1 = -t1' mod 2^64
 94: mul    x12, x11, x4          // lo(m1 * q1)
 95: umulh  x13, x11, x4          // hi(m1 * q1)
 96: adds   xzr, x6, x11          // C=1 iff t1' != 0
 97: adcs   x8, x8, x12           // res0
 98: adc    x9, x9, x13           // res1 (< 2q)
 99: subs   x12, x8, #1           // tmp0 = res0 - 1
100: sbcs   x13, x9, x4           // tmp1 = res1 - q1 - borrow
101: csel   x24, x12, x8, hs       // out0 = (res >= q) ? tmp0 : res0
102: csel   x25, x13, x9, hs       // out1 = (res >= q) ? tmp1 : res1
103: ldp    x26, x27, [x19]       // load a0 = t0
104: adds   x5, x26, x16            // s0=t0+t2: s0 = a0 + b0
105: adc    x6, x27, x17            // s1 = a1 + b1 + C
106: subs   x7, x5, #1            // t0 = s0 - 1
107: sbcs   x8, x6, x4            // t1 = s1 - q1 - borrow
108: csel   x0, x7, x5, hs        // out0
109: csel   x1, x8, x6, hs        // out1
110: subs   x5, x26, x16            // s1=t0-t2: d0 = a0 - b0
111: sbcs   x6, x27, x17            // d1 = a1 - b1 - borrow
112: sbc    x9, xzr, xzr          // mask = 0 if a >= b else -1
113: and    x7, x9, #1            // add0
114: and    x8, x9, x4            // add1
115: adds   x26, x5, x7            // out0
116: adc    x27, x6, x8            // out1
117: stp    x0, x1, [sp]          // explicit stack spill s0
118: stp    x26, x27, [sp, #16]   // explicit stack spill s1
119: adds   x5, x14, x24            // s2=t1+t3: s0 = a0 + b0
120: adc    x6, x15, x25            // s1 = a1 + b1 + C
121: subs   x7, x5, #1            // t0 = s0 - 1
122: sbcs   x8, x6, x4            // t1 = s1 - q1 - borrow
123: csel   x26, x7, x5, hs        // out0
124: csel   x27, x8, x6, hs        // out1
125: subs   x5, x14, x24            // d3=t1-t3: d0 = a0 - b0
126: sbcs   x6, x15, x25            // d1 = a1 - b1 - borrow
127: sbc    x9, xzr, xzr          // mask = 0 if a >= b else -1
128: and    x7, x9, #1            // add0
129: and    x8, x9, x4            // add1
130: adds   x0, x5, x7            // out0
131: adc    x1, x6, x8            // out1
132: mul    x5, x0, x28            // jd3=d3*j: t0 = lo(a0*b0)
133: umulh  x6, x0, x28            // c0 = hi(a0*b0)
134: mul    x7, x0, x29            // lo(a0*b1)
135: umulh  x8, x0, x29            // hi(a0*b1)
136: adds   x6, x6, x7            // t1a = c0 + lo(a0*b1)
137: adc    x8, x8, xzr           // c1a = hi(a0*b1) + C
138: mul    x7, x1, x28            // lo(a1*b0)
139: umulh  x9, x1, x28            // hi(a1*b0)
140: adds   x6, x6, x7            // t1 = t1a + lo(a1*b0)
141: adcs   x8, x8, x9            // t2a = c1a + hi(a1*b0) + C
142: adc    x10, xzr, xzr         // c2a = C
143: mul    x7, x1, x29            // lo(a1*b1)
144: umulh  x9, x1, x29            // hi(a1*b1)
145: adds   x8, x8, x7            // t2 = t2a + lo(a1*b1)
146: adc    x9, x9, x10           // t3 = hi(a1*b1) + c2a + C
147: neg    x11, x5               // CIOS step 1: m0 = -t0 mod 2^64
148: mul    x12, x11, x4          // lo(m0 * q1)
149: umulh  x13, x11, x4          // hi(m0 * q1)
150: adds   xzr, x5, x11          // C=1 iff t0 != 0
151: adcs   x6, x6, x12           // t1'
152: adcs   x8, x8, x13           // t2'
153: adc    x9, x9, xzr           // t3'
154: neg    x11, x6               // CIOS step 2: m1 = -t1' mod 2^64
155: mul    x12, x11, x4          // lo(m1 * q1)
156: umulh  x13, x11, x4          // hi(m1 * q1)
157: adds   xzr, x6, x11          // C=1 iff t1' != 0
158: adcs   x8, x8, x12           // res0
159: adc    x9, x9, x13           // res1 (< 2q)
160: subs   x12, x8, #1           // tmp0 = res0 - 1
161: sbcs   x13, x9, x4           // tmp1 = res1 - q1 - borrow
162: csel   x14, x12, x8, hs       // out0 = (res >= q) ? tmp0 : res0
163: csel   x15, x13, x9, hs       // out1 = (res >= q) ? tmp1 : res1
164: ldp    x16, x17, [sp]        // reload s0 from stack
165: adds   x5, x16, x26            // out0=s0+s2: s0 = a0 + b0
166: adc    x6, x17, x27            // s1 = a1 + b1 + C
167: subs   x7, x5, #1            // t0 = s0 - 1
168: sbcs   x8, x6, x4            // t1 = s1 - q1 - borrow
169: csel   x0, x7, x5, hs        // out0
170: csel   x1, x8, x6, hs        // out1
171: stp    x0, x1, [x19], #16    // store out0 & advance
172: subs   x5, x16, x26            // out2=s0-s2: d0 = a0 - b0
173: sbcs   x6, x17, x27            // d1 = a1 - b1 - borrow
174: sbc    x9, xzr, xzr          // mask = 0 if a >= b else -1
175: and    x7, x9, #1            // add0
176: and    x8, x9, x4            // add1
177: adds   x0, x5, x7            // out0
178: adc    x1, x6, x8            // out1
179: stp    x0, x1, [x21], #16    // store out2 & advance
180: ldp    x16, x17, [sp, #16]   // reload s1 from stack
181: adds   x5, x16, x14            // out1=s1+jd3: s0 = a0 + b0
182: adc    x6, x17, x15            // s1 = a1 + b1 + C
183: subs   x7, x5, #1            // t0 = s0 - 1
184: sbcs   x8, x6, x4            // t1 = s1 - q1 - borrow
185: csel   x0, x7, x5, hs        // out0
186: csel   x1, x8, x6, hs        // out1
187: stp    x0, x1, [x20], #16    // store out1 & advance
188: subs   x5, x16, x14            // out3=s1-jd3: d0 = a0 - b0
189: sbcs   x6, x17, x15            // d1 = a1 - b1 - borrow
190: sbc    x9, xzr, xzr          // mask = 0 if a >= b else -1
191: and    x7, x9, #1            // add0
192: and    x8, x9, x4            // add1
193: adds   x0, x5, x7            // out0
194: adc    x1, x6, x8            // out1
195: stp    x0, x1, [x22], #16    // store out3 & advance
196: subs   x18, x18, #1          // loop counter decrement
197: b.ne   rad4_loop             // branch if remaining
```

2. **100%-Inlined Radix-2 Proth-122 DIT Butterfly (`rad2_proth122_bfly`, `52` Insns/r2-bfly -> Charged **`68 Ir/r2-bfly`** for Zero-Table R2 Stress `(a3)`):**

<!-- SCHEDULE: rad2_proth122_bfly -->
```text
 1: ldp    x14, x15, [x19]       // load a0
 2: ldp    x0, x1, [x20]         // load a1
 3: ldp    x2, x3, [x21], #16    // load twiddle w
 4: mul    x5, x0, x2            // t=a1*w: t0 = lo(a0*b0)
 5: umulh  x6, x0, x2            // c0 = hi(a0*b0)
 6: mul    x7, x0, x3            // lo(a0*b1)
 7: umulh  x8, x0, x3            // hi(a0*b1)
 8: adds   x6, x6, x7            // t1a = c0 + lo(a0*b1)
 9: adc    x8, x8, xzr           // c1a = hi(a0*b1) + C
10: mul    x7, x1, x2            // lo(a1*b0)
11: umulh  x9, x1, x2            // hi(a1*b0)
12: adds   x6, x6, x7            // t1 = t1a + lo(a1*b0)
13: adcs   x8, x8, x9            // t2a = c1a + hi(a1*b0) + C
14: adc    x10, xzr, xzr         // c2a = C
15: mul    x7, x1, x3            // lo(a1*b1)
16: umulh  x9, x1, x3            // hi(a1*b1)
17: adds   x8, x8, x7            // t2 = t2a + lo(a1*b1)
18: adc    x9, x9, x10           // t3 = hi(a1*b1) + c2a + C
19: neg    x11, x5               // CIOS step 1: m0 = -t0 mod 2^64
20: mul    x12, x11, x4          // lo(m0 * q1)
21: umulh  x13, x11, x4          // hi(m0 * q1)
22: adds   xzr, x5, x11          // C=1 iff t0 != 0
23: adcs   x6, x6, x12           // t1'
24: adcs   x8, x8, x13           // t2'
25: adc    x9, x9, xzr           // t3'
26: neg    x11, x6               // CIOS step 2: m1 = -t1' mod 2^64
27: mul    x12, x11, x4          // lo(m1 * q1)
28: umulh  x13, x11, x4          // hi(m1 * q1)
29: adds   xzr, x6, x11          // C=1 iff t1' != 0
30: adcs   x8, x8, x12           // res0
31: adc    x9, x9, x13           // res1 (< 2q)
32: subs   x12, x8, #1           // tmp0 = res0 - 1
33: sbcs   x13, x9, x4           // tmp1 = res1 - q1 - borrow
34: csel   x0, x12, x8, hs       // out0 = (res >= q) ? tmp0 : res0
35: csel   x1, x13, x9, hs       // out1 = (res >= q) ? tmp1 : res1
36: adds   x5, x14, x0            // out0=a0+t: s0 = a0 + b0
37: adc    x6, x15, x1            // s1 = a1 + b1 + C
38: subs   x7, x5, #1            // t0 = s0 - 1
39: sbcs   x8, x6, x4            // t1 = s1 - q1 - borrow
40: csel   x2, x7, x5, hs        // out0
41: csel   x3, x8, x6, hs        // out1
42: subs   x5, x14, x0            // out1=a0-t: d0 = a0 - b0
43: sbcs   x6, x15, x1            // d1 = a1 - b1 - borrow
44: sbc    x9, xzr, xzr          // mask = 0 if a >= b else -1
45: and    x7, x9, #1            // add0
46: and    x8, x9, x4            // add1
47: adds   x14, x5, x7            // out0
48: adc    x15, x6, x8            // out1
49: stp    x2, x3, [x19], #16    // store out0 & advance
50: stp    x14, x15, [x20], #16  // store out1 & advance
51: subs   x18, x18, #1          // loop counter decrement
52: b.ne   rad2_loop             // branch if remaining
```

3. **100%-Inlined Running-Twiddle Bailey Inter-Row Pass (`bailey_running_twiddle`, `68` Insns/Elem; + `24` Local Transpose/Bit-Rev = `92` -> Charged **`110 Ir/elem/pass`** Across ALL 3 Local Passes = `330 Ir/elem` + `30` Base):** Zero `R*C` twiddle table: `w_cur` starts at `1` (Mont form) and steps on the fly via `w_cur = mont122_mul(w_cur, w_row)` (`w_row = omega^r` loaded once per row).

<!-- SCHEDULE: bailey_running_twiddle -->
```text
 1: ldp    x0, x1, [x19]         // load local element a[r, c]
 2: mul    x5, x0, x20            // a*=w_cur: t0 = lo(a0*b0)
 3: umulh  x6, x0, x20            // c0 = hi(a0*b0)
 4: mul    x7, x0, x21            // lo(a0*b1)
 5: umulh  x8, x0, x21            // hi(a0*b1)
 6: adds   x6, x6, x7            // t1a = c0 + lo(a0*b1)
 7: adc    x8, x8, xzr           // c1a = hi(a0*b1) + C
 8: mul    x7, x1, x20            // lo(a1*b0)
 9: umulh  x9, x1, x20            // hi(a1*b0)
10: adds   x6, x6, x7            // t1 = t1a + lo(a1*b0)
11: adcs   x8, x8, x9            // t2a = c1a + hi(a1*b0) + C
12: adc    x10, xzr, xzr         // c2a = C
13: mul    x7, x1, x21            // lo(a1*b1)
14: umulh  x9, x1, x21            // hi(a1*b1)
15: adds   x8, x8, x7            // t2 = t2a + lo(a1*b1)
16: adc    x9, x9, x10           // t3 = hi(a1*b1) + c2a + C
17: neg    x11, x5               // CIOS step 1: m0 = -t0 mod 2^64
18: mul    x12, x11, x4          // lo(m0 * q1)
19: umulh  x13, x11, x4          // hi(m0 * q1)
20: adds   xzr, x5, x11          // C=1 iff t0 != 0
21: adcs   x6, x6, x12           // t1'
22: adcs   x8, x8, x13           // t2'
23: adc    x9, x9, xzr           // t3'
24: neg    x11, x6               // CIOS step 2: m1 = -t1' mod 2^64
25: mul    x12, x11, x4          // lo(m1 * q1)
26: umulh  x13, x11, x4          // hi(m1 * q1)
27: adds   xzr, x6, x11          // C=1 iff t1' != 0
28: adcs   x8, x8, x12           // res0
29: adc    x9, x9, x13           // res1 (< 2q)
30: subs   x12, x8, #1           // tmp0 = res0 - 1
31: sbcs   x13, x9, x4           // tmp1 = res1 - q1 - borrow
32: csel   x0, x12, x8, hs       // out0 = (res >= q) ? tmp0 : res0
33: csel   x1, x13, x9, hs       // out1 = (res >= q) ? tmp1 : res1
34: stp    x0, x1, [x19], #16    // store twiddled element & advance
35: mul    x5, x20, x22            // w_cur*=w_row: t0 = lo(a0*b0)
36: umulh  x6, x20, x22            // c0 = hi(a0*b0)
37: mul    x7, x20, x23            // lo(a0*b1)
38: umulh  x8, x20, x23            // hi(a0*b1)
39: adds   x6, x6, x7            // t1a = c0 + lo(a0*b1)
40: adc    x8, x8, xzr           // c1a = hi(a0*b1) + C
41: mul    x7, x21, x22            // lo(a1*b0)
42: umulh  x9, x21, x22            // hi(a1*b0)
43: adds   x6, x6, x7            // t1 = t1a + lo(a1*b0)
44: adcs   x8, x8, x9            // t2a = c1a + hi(a1*b0) + C
45: adc    x10, xzr, xzr         // c2a = C
46: mul    x7, x21, x23            // lo(a1*b1)
47: umulh  x9, x21, x23            // hi(a1*b1)
48: adds   x8, x8, x7            // t2 = t2a + lo(a1*b1)
49: adc    x9, x9, x10           // t3 = hi(a1*b1) + c2a + C
50: neg    x11, x5               // CIOS step 1: m0 = -t0 mod 2^64
51: mul    x12, x11, x4          // lo(m0 * q1)
52: umulh  x13, x11, x4          // hi(m0 * q1)
53: adds   xzr, x5, x11          // C=1 iff t0 != 0
54: adcs   x6, x6, x12           // t1'
55: adcs   x8, x8, x13           // t2'
56: adc    x9, x9, xzr           // t3'
57: neg    x11, x6               // CIOS step 2: m1 = -t1' mod 2^64
58: mul    x12, x11, x4          // lo(m1 * q1)
59: umulh  x13, x11, x4          // hi(m1 * q1)
60: adds   xzr, x6, x11          // C=1 iff t1' != 0
61: adcs   x8, x8, x12           // res0
62: adc    x9, x9, x13           // res1 (< 2q)
63: subs   x12, x8, #1           // tmp0 = res0 - 1
64: sbcs   x13, x9, x4           // tmp1 = res1 - q1 - borrow
65: csel   x20, x12, x8, hs       // out0 = (res >= q) ? tmp0 : res0
66: csel   x21, x13, x9, hs       // out1 = (res >= q) ? tmp1 : res1
67: subs   x18, x18, #1          // column counter decrement
68: b.ne   bailey_tw_loop        // branch if remaining
```

### Schedule C: Direct-1D BPC Bulk Swap (`3.004` -> **`6 Ir/Word-Hop`**), On-the-Fly Diagonal Twiddles (`68` -> **`80 Ir/Swap`**), 48-Dim Barrier (`960` -> **`2,000 Ir/Phase`**), and Linear-Time Cyclic Fold `fold_q_mod_xB0` (`31` -> **`270 Ir/Coeff`**)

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

2. **100%-Inlined On-the-Fly BPC Diagonal Twiddle & Coset Twist (`bpc_diag_twiddle`, `68` Insns/Elem -> Charged **`80 Ir/Elem/Swap`**):** Zero inter-pass twiddle RAM (`2` swaps = `160 Ir/elem`, and `80 Ir/elem` per non-trivial coset in pruned coset forward NTTs), executed live by `arm64_exec_schedule`.

<!-- SCHEDULE: bpc_diag_twiddle -->
```text
 1: ldp    x0, x1, [x19]         // load local element
 2: mul    x5, x0, x20            // a*=w_cur: t0 = lo(a0*b0)
 3: umulh  x6, x0, x20            // c0 = hi(a0*b0)
 4: mul    x7, x0, x21            // lo(a0*b1)
 5: umulh  x8, x0, x21            // hi(a0*b1)
 6: adds   x6, x6, x7            // t1a = c0 + lo(a0*b1)
 7: adc    x8, x8, xzr           // c1a = hi(a0*b1) + C
 8: mul    x7, x1, x20            // lo(a1*b0)
 9: umulh  x9, x1, x20            // hi(a1*b0)
10: adds   x6, x6, x7            // t1 = t1a + lo(a1*b0)
11: adcs   x8, x8, x9            // t2a = c1a + hi(a1*b0) + C
12: adc    x10, xzr, xzr         // c2a = C
13: mul    x7, x1, x21            // lo(a1*b1)
14: umulh  x9, x1, x21            // hi(a1*b1)
15: adds   x8, x8, x7            // t2 = t2a + lo(a1*b1)
16: adc    x9, x9, x10           // t3 = hi(a1*b1) + c2a + C
17: neg    x11, x5               // CIOS step 1: m0 = -t0 mod 2^64
18: mul    x12, x11, x4          // lo(m0 * q1)
19: umulh  x13, x11, x4          // hi(m0 * q1)
20: adds   xzr, x5, x11          // C=1 iff t0 != 0
21: adcs   x6, x6, x12           // t1'
22: adcs   x8, x8, x13           // t2'
23: adc    x9, x9, xzr           // t3'
24: neg    x11, x6               // CIOS step 2: m1 = -t1' mod 2^64
25: mul    x12, x11, x4          // lo(m1 * q1)
26: umulh  x13, x11, x4          // hi(m1 * q1)
27: adds   xzr, x6, x11          // C=1 iff t1' != 0
28: adcs   x8, x8, x12           // res0
29: adc    x9, x9, x13           // res1 (< 2q)
30: subs   x12, x8, #1           // tmp0 = res0 - 1
31: sbcs   x13, x9, x4           // tmp1 = res1 - q1 - borrow
32: csel   x0, x12, x8, hs       // out0 = (res >= q) ? tmp0 : res0
33: csel   x1, x13, x9, hs       // out1 = (res >= q) ? tmp1 : res1
34: stp    x0, x1, [x19], #16    // store twiddled element & advance
35: mul    x5, x20, x22            // w_cur*=w_step: t0 = lo(a0*b0)
36: umulh  x6, x20, x22            // c0 = hi(a0*b0)
37: mul    x7, x20, x23            // lo(a0*b1)
38: umulh  x8, x20, x23            // hi(a0*b1)
39: adds   x6, x6, x7            // t1a = c0 + lo(a0*b1)
40: adc    x8, x8, xzr           // c1a = hi(a0*b1) + C
41: mul    x7, x21, x22            // lo(a1*b0)
42: umulh  x9, x21, x22            // hi(a1*b0)
43: adds   x6, x6, x7            // t1 = t1a + lo(a1*b0)
44: adcs   x8, x8, x9            // t2a = c1a + hi(a1*b0) + C
45: adc    x10, xzr, xzr         // c2a = C
46: mul    x7, x21, x23            // lo(a1*b1)
47: umulh  x9, x21, x23            // hi(a1*b1)
48: adds   x8, x8, x7            // t2 = t2a + lo(a1*b1)
49: adc    x9, x9, x10           // t3 = hi(a1*b1) + c2a + C
50: neg    x11, x5               // CIOS step 1: m0 = -t0 mod 2^64
51: mul    x12, x11, x4          // lo(m0 * q1)
52: umulh  x13, x11, x4          // hi(m0 * q1)
53: adds   xzr, x5, x11          // C=1 iff t0 != 0
54: adcs   x6, x6, x12           // t1'
55: adcs   x8, x8, x13           // t2'
56: adc    x9, x9, xzr           // t3'
57: neg    x11, x6               // CIOS step 2: m1 = -t1' mod 2^64
58: mul    x12, x11, x4          // lo(m1 * q1)
59: umulh  x13, x11, x4          // hi(m1 * q1)
60: adds   xzr, x6, x11          // C=1 iff t1' != 0
61: adcs   x8, x8, x12           // res0
62: adc    x9, x9, x13           // res1 (< 2q)
63: subs   x12, x8, #1           // tmp0 = res0 - 1
64: sbcs   x13, x9, x4           // tmp1 = res1 - q1 - borrow
65: csel   x20, x12, x8, hs       // out0 = (res >= q) ? tmp0 : res0
66: csel   x21, x13, x9, hs       // out1 = (res >= q) ? tmp1 : res1
67: subs   x18, x18, #1          // element counter decrement
68: b.ne   bpc_tw_loop           // branch if remaining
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

4. **Linear-Time Cyclic Fold `fold_q_mod_xB0` (`31` Insns/Coeff -> Charged **`270 Ir/Coeff`** via `ir_fp_addsub`):** Accumulates `Q_{k,j}[r] += Q_{k,j'}[r] (mod p)` (`0 <= r < B_0`, `0 <= j < c`) strictly in local 48-bit RAM (since $B_0 = 2^{79}$ is a multiple of $P = 2^{48}$, all $c$ block slices for residue `r mod B_0` live on the **exact same processor**!). With `p = (x20..x25)` in callee-saved registers and $a + b < 2p < 2^{382} < 2^{384}$ (zero carry out of limb 5):

<!-- SCHEDULE: fold_q_mod_xB0 -->
```text
 1: ldp    x2, x3, [x0]          // load Q_tilde[r] limbs 0, 1
 2: ldp    x4, x5, [x0, #16]     // load Q_tilde[r] limbs 2, 3
 3: ldp    x6, x7, [x0, #32]     // load Q_tilde[r] limbs 4, 5
 4: ldp    x8, x9, [x1]          // load Q_{k,j}[r] limbs 0, 1
 5: ldp    x10, x11, [x1, #16]   // load Q_{k,j}[r] limbs 2, 3
 6: ldp    x12, x13, [x1, #32]   // load Q_{k,j}[r] limbs 4, 5
 7: adds   x2, x2, x8            // t0 = a0 + b0
 8: adcs   x3, x3, x9            // t1 = a1 + b1 + C
 9: adcs   x4, x4, x10           // t2 = a2 + b2 + C
10: adcs   x5, x5, x11           // t3 = a3 + b3 + C
11: adcs   x6, x6, x12           // t4 = a4 + b4 + C
12: adc    x7, x7, x13           // t5 = a5 + b5 + C (< 2^382 < 2^384)
13: subs   x8, x2, x20           // u0 = t0 - p0
14: sbcs   x9, x3, x21           // u1 = t1 - p1 - borrow
15: sbcs   x10, x4, x22          // u2 = t2 - p2 - borrow
16: sbcs   x11, x5, x23          // u3 = t3 - p3 - borrow
17: sbcs   x12, x6, x24          // u4 = t4 - p4 - borrow
18: sbcs   x13, x7, x25          // u5 = t5 - p5 - borrow (C=1 iff t >= p)
19: csel   x2, x8, x2, hs        // out0 = (t >= p) ? u0 : t0
20: csel   x3, x9, x3, hs        // out1
21: csel   x4, x10, x4, hs       // out2
22: csel   x5, x11, x5, hs       // out3
23: csel   x6, x12, x6, hs       // out4
24: csel   x7, x13, x7, hs       // out5
25: stp    x2, x3, [x0]          // store Q_tilde[r] limbs 0, 1
26: stp    x4, x5, [x0, #16]     // store Q_tilde[r] limbs 2, 3
27: stp    x6, x7, [x0, #32]     // store Q_tilde[r] limbs 4, 5
28: add    x0, x0, #48           // advance Q_tilde ptr
29: add    x1, x1, #48           // advance Q_{k,j} ptr
30: subs   x18, x18, #1          // decrement remaining local coeffs
31: b.ne   fold_loop             // branch if remaining
```

### Schedule D: 12-Wise Polynomial Hash-Routing (`39.012` -> **`48 Ir/Stage`**), Local 48B Radix-16 Sort (`30` -> **`40 Ir/Pass`**), Local Scan (`43` -> **`110 Ir/Rec`**), and Self-Contained 48B Packing (`23` -> **`80 Ir/Rec`**)

Every list record is a **self-contained 48-byte (`6 x uint64_t`) struct** with **zero separate tag array**: `(w0, w1, w2)` = 192-bit Carter–Wegman key $h_{s,t}(y)$, `w3` = `orig_idx_lo64`, `w4` = `orig_idx_hi63 | (list_id << 63)` (full 127-bit index + 1-bit list tag), and `w5` = `dest_48 = H_12(y) mod 2^48`. All 6 words travel together through every routing, bulk-exchange, append, and radix-sort pass and are fully budgeted in `compute_hypercube_ram_schedule` (`rec_bytes = 48`).

1. **Per-Record Hash & Self-Contained 48B Packing (`9,632 Ir/rec`):** `11` Horner steps of $H_{12}$ over $\mathbb{F}_p$ (`11 * (716 + 80) = 8,756 Ir`) + Carter–Wegman $h_{s,t}(k) = ((s \cdot k + t) \bmod p) \bmod 2^{192}$ (`716 + 80 = 796 Ir`) + `pack48` (`23` insns -> **`80 Ir`**) = **`9,632 Ir/rec`**.

<!-- SCHEDULE: pack48 -->
```text
 1: ldp    x5, x6, [x0]          // load h_{s,t} limbs 0, 1 (w0, w1)
 2: ldr    x7, [x0, #16]         // load h_{s,t} limb 2 (w2)
 3: ldp    x8, x9, [x1]          // load 127-bit orig_idx (w3=lo64, hi63)
 4: lsl    x10, x2, #63          // list_id bit in bit 63
 5: orr    x9, x9, x10           // w4 = orig_idx_hi63 | (list_id << 63)
 6: ldr    x11, [x3]             // load H_12(y) low 64-bit word
 7: and    x11, x11, x4          // w5 = dest_48 = H_12(y) mod 2^48
 8: stp    x5, x6, [x19]         // store 48B record words 0, 1
 9: stp    x7, x8, [x19, #16]    // store 48B record words 2, 3
10: stp    x9, x11, [x19, #32]   // store 48B record words 4, 5 (self-contained dest_48!)
11: add    x19, x19, #48         // advance 48B record output ptr
12: add    x0, x0, #48           // advance hash input ptr
13: add    x1, x1, #16           // advance index input ptr
14: add    x3, x3, #48           // advance H_12 input ptr
15: add    x12, x12, #1          // increment record count
16: eor    x13, x5, x6           // checksum fold 0
17: eor    x13, x13, x7          // checksum fold 1
18: eor    x14, x8, x9           // checksum fold 2
19: eor    x14, x14, x11         // checksum fold 3
20: eor    x13, x13, x14         // checksum fold 4
21: str    x13, [x21]            // store checksum word
22: subs   x18, x18, #1          // remaining records
23: b.ne   pack48_loop           // branch if remaining
```

2. **1 Lockstep Radix-Bucket Routing Stage (`hash_route_stage`, `48` Stages):** Uses `3` disjoint `1.25x` capacity-sized `48B` buffers (`cur`, `next`, `send_buf`, all budgeted in Phase 5 RAM with zero buffer aliasing): `hash_route_partition` (**18** insns, reading `cur`, loading `w5 = dest_48` directly from `[x3, #40]`, and copying all 6 words via `3 x ldp` + `3 x stp` forward into `next` for stay or `send_buf` for send) + avg `3.0` words bulk exchange via `bpc_bulk_swap` (`3.0 * 3.004 = 9.012` insns, charged `3.0 * 6 = 18 Ir`) + `hash_route_append` (**12** insns, appending all 6 incoming words forward onto `next` via `3 x ldp` + `3 x stp`) = **`39.012` insns/rec/stage** (and `18 + 18 + 12 = 48 Ir` even at the charged `6 Ir/word-hop` link rate!) -> charged **`48 Ir/48B-rec/stage`** (`48 * 48 = 2,304 Ir/rec` + explicit chunk barriers).

<!-- SCHEDULE: hash_route_partition -->
```text
 1: ldr    x5, [x3, #40]         // load self-contained w5 = dest_48 from 48B record
 2: lsr    x6, x5, x1            // shift bit b to bit 0
 3: and    x6, x6, #1            // extract dest bit b
 4: eor    x6, x6, x2            // 0 if stay, 1 if send to peer
 5: cmp    x6, #0                // test stay vs send
 6: csel   x7, x19, x20, eq      // select stay_ptr or send_ptr
 7: ldp    x8, x9, [x3]          // load 48B rec words 0, 1
 8: ldp    x10, x11, [x3, #16]   // load 48B rec words 2, 3
 9: ldp    x12, x14, [x3, #32]   // load 48B rec words 4, 5 (incl. dest_48!)
10: stp    x8, x9, [x7]          // store words 0, 1 into target buf
11: stp    x10, x11, [x7, #16]   // store words 2, 3 into target buf
12: stp    x12, x14, [x7, #32]   // store words 4, 5 into target buf
13: add    x13, x7, #48          // incremented target ptr
14: csel   x19, x13, x19, eq     // update stay_ptr if stay
15: csel   x20, x13, x20, ne     // update send_ptr if send
16: add    x3, x3, #48           // advance input 48B record ptr
17: subs   x18, x18, #1          // decrement record counter
18: b.ne   part48_loop           // branch if remaining
```

<!-- SCHEDULE: hash_route_append -->
```text
 1: ldp    x8, x9, [x1], #16     // load incoming 48B rec words 0, 1
 2: ldp    x10, x11, [x1], #16   // load incoming words 2, 3
 3: ldp    x12, x14, [x1], #16   // load incoming words 4, 5 (incl. dest_48!)
 4: stp    x8, x9, [x19]         // append words 0, 1 to local bucket
 5: stp    x10, x11, [x19, #16]  // append words 2, 3
 6: stp    x12, x14, [x19, #32]  // append words 4, 5
 7: add    x19, x19, #48         // advance local bucket ptr
 8: add    x21, x21, #1          // increment bucket count
 9: cmp    x21, x22              // check count against cap_1_25
10: cset   x23, hs               // overflow flag = (count >= cap)
11: subs   x18, x18, #1          // decrement incoming count
12: b.ne   append48_loop         // branch if remaining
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
16: add    x0, x0, #48           // advance input ptr
17: add    x20, x20, #1          // processed counter
18: cmp    x20, x21              // bounds check
19: csel   x22, x20, x21, lo     // saturate counter
20: subs   x4, x4, #1            // decrement loop counter
21: b.ne   scat48_loop           // branch if remaining
```

4. **100% Local Sorted 48B Collision Scan (`local_scan48`, `43` Insns -> **`110 Ir/Rec`**, Full 127-Bit `(A_lo, A_hi, B_lo, B_hi)` Emit, ZERO Boundary Shift):** Emits full 127-bit `(A_lo, A_hi, B_lo, B_hi)` (`32B` per candidate into a `(verify_cap + 1) = 17`-slot output buffer) gated by `emit = ready & (count < 16) & ~emitted_this_key` and advancing `x1` by `32B` iff `emit == 1`. Simulated instruction-for-instruction in `local_scan48_arm64_sim` inside `evidence_recq.py` (including `> 64`-bit planted indices, duplicate-key runs, `verify_cap = 16` saturation, and key `(0, 0, 0)` on record 0).

<!-- SCHEDULE: local_scan48 -->
```text
 1: ldp    x5, x6, [x0]          // load 192b key limbs 0, 1 (w0, w1)
 2: ldr    x7, [x0, #16]         // load 192b key limb 2 (w2)
 3: ldp    x8, x9, [x0, #24]     // load w3=orig_idx_lo64 and w4=(orig_idx_hi63 | list_id<<63)
 4: eor    x10, x5, x19          // diff limb 0 vs prev key
 5: eor    x11, x6, x20          // diff limb 1 vs prev key
 6: eor    x12, x7, x21          // diff limb 2 vs prev key
 7: orr    x10, x10, x11         // fold diff 0|1
 8: orr    x10, x10, x12         // fold diff 0|1|2
 9: orr    x10, x10, x2          // force new_key=1 on record 0 (x2=is_first)
10: mov    x2, xzr               // clear is_first after record 0
11: cmp    x10, #0               // test same key (eq) vs new key (ne)
12: csel   x22, xzr, x22, ne     // reset has_A flag on new key
13: csel   x23, xzr, x23, ne     // reset has_B flag on new key
14: csel   x30, xzr, x30, ne     // reset emitted_this_key flag on new key
15: mov    x19, x5               // prev_k0 = k0
16: mov    x20, x6               // prev_k1 = k1
17: mov    x21, x7               // prev_k2 = k2
18: lsr    x13, x9, #63          // extract list_id (0=A, 1=B) from bit 63
19: and    x17, x9, #0x7fffffffffffffff // extract full 63-bit orig_idx_hi63 (127-bit index)
20: cmp    x13, #0               // test list_id == 0
21: csel   x24, x8, x24, eq      // capture A_lo if list A
22: csel   x28, x17, x28, eq     // capture A_hi if list A
23: csel   x25, x8, x25, ne      // capture B_lo if list B
24: csel   x29, x17, x29, ne     // capture B_hi if list B
25: cset   x14, eq               // is_A = (list_id == 0)
26: cset   x15, ne               // is_B = (list_id == 1)
27: orr    x22, x22, x14         // update has_A
28: orr    x23, x23, x15         // update has_B
29: and    x16, x22, x23         // ready = has_A & has_B
30: cmp    x26, #16              // test match_count < verify_cap (16)
31: cset   x11, lo               // under_cap = (match_count < 16)
32: eor    x12, x30, #1          // not_emitted = ~emitted_this_key
33: and    x16, x16, x11         // ready & under_cap
34: and    x16, x16, x12         // emit = ready & (count < 16) & ~emitted_this_key
35: stp    x24, x28, [x1]        // write full 127-bit (A_lo, A_hi) to current slot
36: stp    x25, x29, [x1, #16]   // write full 127-bit (B_lo, B_hi) to current slot
37: lsl    x14, x16, #5          // ptr_delta = emit * 32 bytes
38: add    x1, x1, x14           // advance output ptr x1 by 32B iff emit == 1
39: add    x26, x26, x16         // match_count += emit
40: orr    x30, x30, x16         // emitted_this_key |= emit
41: add    x0, x0, #48           // advance to next 48B record
42: subs   x4, x4, #1            // decrement record counter
43: b.ne   scan48_loop           // branch if remaining
```

---

## 3. Pure Analytical Limb- & Field-Op Derivations (Schedules E & F — ZERO External Measurement Citations)

- **`fp381_mul` (`486` -> Charged `716 Ir`):** 6-limb CIOS Montgomery over 381-bit $\mathbb{F}_p$: `6` outer iterations × (`12` `mul`/`umulh` + `52` `adds`/`adcs`/`adc` + `1` `mul` for `m_i`) + `12` load/store + `18` final branchless sub = `486 <= 716 Ir`.
- **`fp381_addsub` (`31`–`36` -> Charged `80 Ir` in hashing, `270 Ir` in cyclic fold / tree merges):** Schedule `fold_q_mod_xB0` (`31` insns <= `270 Ir`).
- **`fwd7` (`616` -> Charged `750 Ir/coeff`):** `7` Proth-122 reductions (`88` insns/prime × `7` = `616 <= 750 Ir`).
- **`crt7_garner` + Single-Shot 506-Bit Barrett Mod `BLS_P` (`1,346` -> Charged `1,900 Ir/coeff`, ZERO `% p`):** Mixed-radix Garner digits $v_0 \dots v_6$ take `21 * 32` (`mont122_mul`) + `21 * 7` (`mod122_sub`) = `819` insns; accumulating the 8-limb sum $S = \sum_{i=0}^{6} v_i \cdot (\prod_{j<i} q_j \bmod p) < 7 \cdot 2^{122} \cdot p < 2^{506}$ takes `7 * 54 = 378` insns; single-shot 506-bit Barrett reduction with precomputed 3-limb $\mu_{512} = \lfloor 2^{512} / p \rfloor < 2^{132}$ sets $h = S \gg 376 < 2^{130}$ (`12` insns), $\hat{q} = (h \cdot \mu_{512}) \gg 136 < 2^{125}$ (`3 x 3` limb mul = `45` insns), and $r = S - \hat{q} \cdot p \in [0, 2p)$ with at most ONE conditional `r -= p` (`92` insns; proof: $S/p - \hat{q} < 2^{376}/p + S/2^{512} + 1 < 0.05 + 0.016 + 1 < 2$). Total `819 + 378 + 149 = 1,346 <= 1,900 Ir` (implemented with zero `% p` in `barrett_506_mod_p381` and verified across all `1,016` full-domain vectors + max-boundary $S$ in `crt7_proth122.py`).
- **`ntt_xshift` (`245` -> Charged `270 Ir/coeff`):** `7 * 32 + 21 = 245 <= 270 Ir`.
- **Pointwise NTT Operations:** `ir_pw_mul = 40 >= 32`; `ir_pw_scale_const = 40 >= 32`; `ir_pw_ratmerge = 120 >= 3 * 32 + 2 * 6 = 108`; `ir_pw_nummerge = 85 >= 2 * 32 + 6 = 70`.
- **`gt_mul` (`34,164` base / `56,264` at charged limb prices -> Charged `58,000 Ir`):** `54` $\mathbb{F}_p$ muls + `220` $\mathbb{F}_p$ adds/subs (`54 * 716 + 220 * 80 = 56,264 <= 58,000 Ir`).
- **`frob` (`5,292` -> Charged `13,000 Ir`):** `10 * 486 + 12 * 36 = 5,292 <= 13,000 Ir`.
- **`orbit_leaf12` (`128,520` base / `205,520` at charged limbs -> Charged `210,870 Ir`):** `220` $\mathbb{F}_p$ muls + `600` $\mathbb{F}_p$ adds/subs.
- **`base_exp` (`Win8`, `1,798,000` at charged `gt_mul` -> Charged `1,850,000 Ir`):** `31 * 58,000 = 1,798,000 <= 1,850,000 Ir`.
- **`glv_var_exp` (`5,048,568` -> Charged `6,500,000 Ir`):** `254` cyclotomic squarings (`11,268`) + `64` dense `gt_mul` (`34,164`).
- **`scalar_mul_r` (`236` -> `281 Ir`), `scalar_inv_r` (`107,623` -> `121,729 Ir`), `radix608_pass` (`106` -> `551 Ir`), `bsearch_608b` (`45` -> `626 Ir`), `twiddle_build` (`620` -> `900 Ir`), `setup_val_final` (`< 200M` -> `2,000,000,000 Ir`).**

---

## 4. Complete VM-Executed & Analytical Budget Summary (All 16 Schedules Executed in `arm64_vm_recq.py`)

| Kernel / Operation | VM Dynamic / Derived Insns | `Proth122-R4-v13` (Ir) | `Proth122-R2-v13` (Ir) | Source Schedule |
| :--- | ---: | ---: | ---: | :--- |
| `mont122_mul` (`q_lo64 == 1`) | `32` (VM) | **40** | **40** | Schedule A1 (32 lines, VM) |
| `mod122_add` / `mod122_sub` | `6` / `7` (VM) | **inlined** | **inlined** | Schedule A2 (6 + 7 lines, VM) |
| Inlined Proth-122 Radix-4 bfly (`[sp]` spills) | `197 / 4 = 49.25` (VM) | **56 / r2-bfly** | — | Schedule B (`rad4_proth122_bfly`, 197 lines, VM) |
| Inlined Proth-122 Radix-2 bfly (0 spills) | `52` (VM) | — | **68 / r2-bfly** | Schedule B (`rad2_proth122_bfly`, 52 lines, VM) |
| Running-twiddle Bailey pass (charged × ALL 3 passes) | `68` (VM) + `24` = `92` | **110 / pass** (`330` + `30`) | **120 / pass** (`360` + `40`) | Schedule B (`bailey_running_twiddle`, 68 lines, VM) |
| BPC bulk `ldp`/`stp` word-hop | `3.004` (VM) | **6 / word-hop** | **6 / word-hop** | Schedule C (`bpc_bulk_swap`, 6 lines, VM) |
| Inlined BPC diagonal twiddle / coset twist | `68 / swap` (VM) | **80 / swap** | **80 / swap** | Schedule C (`bpc_diag_twiddle`, 68 lines, VM) |
| 48-dim global butterfly barrier | `48 * 20 = 960` (VM) | **2,000 / phase** | **2,000 / phase** | Schedule C (`global_barrier_step`, 20 lines, VM) |
| Cyclic fold `fold_q_mod_xB0` | `31 / coeff` (VM) | **270 / coeff** | **270 / coeff** | Schedule C (`fold_q_mod_xB0`, 31 lines, VM) |
| Cold 2-level Proth-122 twiddle build | `620 / entry` | **900 / entry** | **900 / entry** | Section 3 (`7 * 3 * 2^20` × $P$) |
| `fwd7` / Garner `CRT7`+Barrett506 / `ntt_xshift` | `616 / 1,346 / 245` | **750 / 1,900 / 270** | **750 / 1,900 / 270** | Section 3 (ZERO `% p`) |
| Pointwise `mul/scale/ratm/numm` | `32 / 32 / 108 / 70` | **40 / 40 / 120 / 85** | **40 / 40 / 120 / 85** | Schedule A1/A2 (VM) |
| $H_{12}$ + Carter–Wegman $h_{s,t}$ + `pack48` | `8,756 + 796 + 23` (VM) | **9,632 / rec** | **9,632 / rec** | Schedule D (`pack48`, 23 lines, VM) |
| Radix-bucket routing stage (`48` stages, 48B) | `39.012 / stage` (VM) | **48 / stage** | **48 / stage** | Schedule D (`partition`+`swap`+`append`, VM) |
| Local 48B radix-16 pass (`12` passes) | `9 + 21 = 30` (VM) | **40 / pass** | **40 / pass** | Schedule D (`hist`+`scatter`, VM) |
| Local sorted 48B scan (full 127b emit, ZERO shift) | `43` (VM) | **110 / rec** | **110 / rec** | Schedule D (`local_scan48`, 43 lines, VM) |
| `fp381_mul` / `gt_mul` / `frob` / `orbit_leaf12` | `486 / 34,164 / 5,292 / 128,520` | **716 / 58,000 / 13,000 / 210,870** | **716 / 58,000 / 13,000 / 210,870** | Section 3 |
| `base_exp` (`Win8`) / `glv_var_exp` | `1,798,000 / 5,048,568` | **1,850,000 / 6,500,000** | **6,500,000 / 6,500,000** | Section 3 |
| `scalar_mul_r` / `scalar_inv_r` | `236 / 107,623` | **281 / 121,729** | **281 / 121,729** | Section 3 |
| `radix608_pass` / `bsearch608` | `106 / 45` | **551 / 626** | **551 / 626** | Section 3 |
| `ir_setup_val_final` | `< 200,000,000` | **2,000,000,000** | **2,000,000,000** | Section 3 |
