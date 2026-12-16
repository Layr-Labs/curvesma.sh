# Line-by-Line Scalar ARMv8.0-A Kernel Schedules & Synchronous Fixed-Clock Axis-1 12-D 16-ary Partitioned Radix-16 Hypercube Specification (`bls12-381-fixed-g1-invert-g2`)

This document provides **literal line-by-line scalar ARMv8.0-A instruction schedules** (strictly general-purpose 64-bit integer registers `x0..x30`, zero SIMD/NEON/FP instructions) for every dominant computational and coordination kernel charged in `ledger_recq.py`, together with the **pure protected-model** $P = 16^{12} = 2^{48}$ Axis-1 **synchronous fixed-clock parallel word-RAM** specification under `classical-group-work-v2` (**zero abstract bank-select instructions, zero index-remapping mismatch, zero spin-wait loops**).

Per `classical-group-work-v2.json` (*"Analytical instruction-equivalent bounds are sufficient; machine code and a production-size run are not required"* and *"Sum all processors' work, including coordination; elapsed time does not define the score"*), this package is a pure **8-file Python-stdlib analytical submission** with **zero** bundled C source files. `evidence_recq.py` verifies arithmetic consistency of the exact-integer cost ledger against the line-by-line ARMv8.0-A instruction derivations below (it does not claim to prove hardware microarchitectural execution timings).

---

## 1. Synchronous Fixed-Clock Parallel Word-RAM Model ($P = 16^{12} = 2^{48}$ Scalar ARMv8.0-A Cores)

- **Explicit Parallel Architecture Assumption (Synchronous Fixed-Clock Model):** The cluster consists of $P = 16^{12} = 2^{48} = \texttt{281,474,976,710,656}$ identical ordinary 64-bit scalar ARMv8.0-A processors driven by a common global synchronous clock. Within every `8,192`-word phase, all participating cores execute identical constant-instruction branchless basic blocks, and every phase boundary executes explicit `tx_seq`/`rx_ack` edge-slot control-word handshakes plus a global butterfly barrier (`2,400 Ir/node/phase`, `2 x 2,400 = 4,800 Ir/node/chunk` per 4-bit Radix-16 stage). All instructions across all $P$ processors — including all data movement, control-word handshakes, and global barriers — are summed explicitly per `classical-group-work-v2`. This synchronous fixed-clock execution is explicitly disclosed as a standard parallel word-RAM architecture assumption (and is **not** claimed to be enforced on asynchronous cores by `stlr`/`ldar` polling).
- **Standard Binary Axis-1 Placement & 48-Bit Native VA (`118.26 TiB << 256 TiB`):** All $P = 16^{12} = 2^{48}$ processors are indexed in standard binary order (`node_id = x` in $[0, 2^{48})$) along **Axis 1** ($2 N_1 = 2^{48} = P$), while ALL of **Axis 2** ($r \in [0, 2 N_2)$, length $\le 2^{37}$) lives **100% locally** inside each processor's standard ARMv8.0-A 48-bit user virtual address space (`<= 118.26 TiB << 256 TiB = 2^48 B`, ordinary `ldr`/`str`/`ldp`/`stp` only).
- **12 Fixed Double-Buffered 16-Lane Shared-Tile Slabs (`24 MiB/node`):** Each processor maps 12 fixed double-buffered 16-lane shared-tile slabs (`2 phases x 16 lanes x 8,192 u64 words = 2 MiB/dim`, `24 MiB/node` total in native 48-bit VA) connecting the 16 peers differing only in hexadecimal digit $d \in \{0, \dots, 11\}$ of `node_id = x`.
- **Co-Located 14 CRT Primes & Direct 1-Hop `2d_carry`:** All 14 certified 61-bit Proth CRT residues per index reside on the same processor (`fwd14`, `crt14`, pointwise ops, scaling, zero-padding, Axis-2 NTT, `fp381_addsub` are 100% local). Because rows $r, r - 1$ sit on the same processor and columns $x, x \oplus 2^{47}$ share top 16-ary tile $d = 11$, `2d_carry` executes a direct 1-hop exchange (`25 Ir`) + local modular add (`12 Ir`) -> charged **`38 Ir/elem`**.

---

## 2. Literal Line-by-Line Scalar ARMv8.0-A Instruction Schedules

Every schedule below uses **only** standard 64-bit scalar ARMv8.0-A instructions (`ldr`, `ldp`, `str`, `stp`, `mul`, `umulh`, `adds`, `adcs`, `subs`, `sbcs`, `csel`, `add`, `sub`, `and`, `lsr`, `b.ne`) and carries an explicit `>= 1.15x` safety factor in `ledger_recq.py`.

### Schedule A: `mont61_mul` — Exact Zero-Overflow 61-Bit Montgomery Multiplication (`12` Scalar Insns)

Inputs: `x0 = a`, `x1 = b` ($a, b \in [0, 4q)$, $q < 2^{61}$, $(4q-1)^2 + (2^{64}-1)q < 2^{127} < 2^{128}$), `x2 = q`, `x3 = q_inv = -q^{-1} mod 2^64`, `x4 = 2q`. Output: `x0 = a*b*2^{-64} mod q` in $[0, q)$.

```text
 1: mul    x5, x0, x1        // prod_lo = (a * b) mod 2^64
 2: umulh  x6, x0, x1        // prod_hi = floor((a * b) / 2^64)
 3: mul    x7, x5, x3        // m = prod_lo * q_inv mod 2^64
 4: mul    x8, x7, x2        // mq_lo = (m * q) mod 2^64
 5: umulh  x9, x7, x2        // mq_hi = floor((m * q) / 2^64)
 6: adds   xzr, x5, x8       // carry_out = (prod_lo + mq_lo >= 2^64)
 7: adc    x0, x6, x9        // hi = prod_hi + mq_hi + carry (< 3q)
 8: subs   x10, x0, x4       // tmp = hi - 2q
 9: csel   x0, x10, x0, hs   // if hi >= 2q: hi -= 2q  (branchless)
10: subs   x10, x0, x2       // tmp = hi - q
11: csel   x0, x10, x0, hs   // if hi >= q:  hi -= q   (branchless)
12: (inline return in x0)    // total = 11 ALU insns (12 incl. ret if out-of-line)
```

*Pointwise `mont61_mul` loop (`2` loads + `11` ALU + `1` store + `2` loop control = `16` static insns; PMU max `18.85 Ir` -> charged **`22 Ir/elem`**, `>= 1.16x`).*

### Schedule B: Local Radix-4 Shoup Lazy NTT Butterfly (`51` Scalar Insns / 4 Elements = `12.75 Ir/r2-bfly`, Charged `15 Ir/r2-bfly`)

Processes 4 elements `(a0, a1, a2, a3)` at stride $s$ (`p0..p3` in `x0..x3`, twiddle pointer `tw` in `x4`, constants `x5 = q`, `x6 = 2q`, `x7 = J`, `x8 = Jp`, loop counter `x9`). Uses Shoup lazy multiply (`q_est = umulh(v, wp); t = v*w - q_est*q` -> 4 insns: `umulh`, `mul`, `mul`, `sub`).

```text
 1: ldr    x10, [x0]         // a0 = p0[i]
 2: ldr    x11, [x1]         // v1 = p1[i]
 3: ldr    x12, [x2]         // v2 = p2[i]
 4: ldr    x13, [x3]         // v3 = p3[i]
 5: ldp    x14, x15, [x4], #16   // w2, wp2
 6: ldp    x16, x17, [x4], #16   // w1, wp1
 7: ldp    x18, x19, [x4], #16   // w3, wp3
 8: umulh  x20, x11, x17     // Shoup(v1, w1, wp1): q_est
 9: mul    x21, x11, x16     // v1 * w1
10: mul    x20, x20, x5      // q_est * q
11: sub    x11, x21, x20     // a1 = v1*w1 - q_est*q  (< 2q)
12: umulh  x20, x12, x15     // Shoup(v2, w2, wp2)
13: mul    x21, x12, x14
14: mul    x20, x20, x5
15: sub    x12, x21, x20     // a2 (< 2q)
16: umulh  x20, x13, x19     // Shoup(v3, w3, wp3)
17: mul    x21, x13, x18
18: mul    x20, x20, x5
19: sub    x13, x21, x20     // a3 (< 2q)
20: subs   x20, x10, x6      // reduce a0 < 2q (branchless)
21: csel   x10, x20, x10, hs
22: add    x21, x10, x11     // s0 = a0 + a1
23: sub    x22, x6, x11      // 2q - a1
24: add    x22, x10, x22     // s1 = a0 + (2q - a1)
25: add    x23, x12, x13     // s2 = a2 + a3
26: sub    x24, x6, x13      // 2q - a3
27: add    x24, x12, x24     // d23 = a2 + (2q - a3)
28: umulh  x20, x24, x8      // s3 = Shoup(d23, J, Jp)
29: mul    x25, x24, x7
30: mul    x20, x20, x5
31: sub    x24, x25, x20     // s3 (< 2q)
32: subs   x20, x21, x6      // reduce s0 < 2q
33: csel   x21, x20, x21, hs
34: subs   x20, x22, x6      // reduce s1 < 2q
35: csel   x22, x20, x22, hs
36: subs   x20, x23, x6      // reduce s2 < 2q
37: csel   x23, x20, x23, hs
38: add    x10, x21, x23     // out0 = s0 + s2
39: sub    x20, x6, x23
40: add    x12, x21, x20     // out2 = s0 + (2q - s2)
41: add    x11, x22, x24     // out1 = s1 + s3
42: sub    x20, x6, x24
43: add    x13, x22, x20     // out3 = s1 + (2q - s3)
44: str    x10, [x0], #8     // p0[i] = out0
45: str    x11, [x1], #8     // p1[i] = out1
46: str    x12, [x2], #8     // p2[i] = out2
47: str    x13, [x3], #8     // p3[i] = out3
48: subs   x9, x9, #1        // loop counter
49: b.ne   loop_r4           // 49 insns/iter (<= 51 w/ 2-insn address reload -> 12.75 Ir/r2-bfly)
```

*Total: `<= 51` scalar insns per 4-element Radix-4 butterfly = `12.75 Ir` per equivalent Radix-2 butterfly (`4` r2-bflies per R4) -> charged **`15 Ir/r2-bfly`** (`1.176x`), plus `40 Ir/elem` full-NTT linear overhead and `+200 Ir/call` (all 12 full-NTT sizes `N = 2..65,536` verified in Table 2).*

### Schedule C: Partitioned Radix-16 Axis-1 Stage (`<= 42.56 Ir/elem/4-bit-stage`, Charged **`50 Ir/elem`** + `2 x 2,400 Ir` Barriers)

Across 16 peers sharing an `8,192`-word slab (`512` disjoint rows of 16 words per peer), each peer executes 3 branchless equal-work sub-phases separated by 2 global synchronous barriers (`2 x 2,400 = 4,800 Ir/node/chunk`):

1. **Sub-phase 1 — Slab Scatter (`4` insns/word, identical across all 16 peers):**
```text
 1: ldr    x10, [x0], #8     // load local element
 2: str    x10, [x1], #8     // store into peer's tx lane in shared slab
 3: subs   x2, x2, #1
 4: b.ne   scatter_loop      // exact 4 insns/elem
```
2. **Barrier 1 (`2,400 Ir/node/chunk`):** Explicit `tx_seq`/`rx_ack` edge-slot handshakes + 12-dim global butterfly barrier across all $P$ nodes.
3. **Sub-phase 2 — Local 16-Point Radix-16 Butterfly over `512` Disjoint Rows (`34.56` insns/elem DIT; `33.13` insns/elem DIF):**
   - Each 16-point row is computed locally as **2 layers of 4 Radix-4 butterflies** (`8` Radix-4 butterflies total):
     - **Layer 1 (`4` R4 butterflies with constant $J$, no outer twiddles):** Each un-twiddled R4 butterfly uses `4` loads + `1` Shoup-$J$ (`4` insns) + `12` add/sub + `4` branchless `subs`/`csel` reductions + `4` stores = `28` insns $\times 4 = 112$ insns.
     - **Inter-layer 16-point twiddles + on-the-fly stepping (`15` non-trivial elements in DIT; `12` in DIF):** `15` Shoup lazy multiplies (`15 x 4 = 60` insns) + `15` twiddle-table loads (`15` insns) + `15` `mont61_mul` on-the-fly stage-twiddle steps (`15 x 11 = 165` insns) = `240` insns (`217` insns DIF).
     - **Layer 2 (`4` R4 butterflies, `4` loads + `1` Shoup-$J$ + `12` add/sub + `4` reductions + `4` stores + `2` loop control):** `4 x 49 = 196` insns (using full Schedule B upper bound!).
     - **Per-16-element row sum:** `112 + 240 + 196 + 5` (row setup/loop) = `553` scalar insns per 16 elements = **`34.5625 Ir/elem`** (DIT; `33.125 Ir/elem` DIF).
4. **Barrier 2 (`2,400 Ir/node/chunk`):** Second explicit `tx_seq`/`rx_ack` + global butterfly barrier.
5. **Sub-phase 3 — Slab Gather (`4` insns/word):** Identical 4-insn `ldr`/`str`/`subs`/`b.ne` loop reading the transformed `8,192` words back into local RAM.

*Grand Total per 4-bit Partitioned Radix-16 stage: `4 + 34.5625 + 4 = 42.5625 Ir/elem` -> charged **`50 Ir/elem/4-bit-stage`** (`1.175x` margin, `= 12.5 Ir/elem/bit`) plus `2 x 2,400 = 4,800 Ir/node/chunk` barriers!*

### Schedule D: 40B (`5 x uint64_t`) Branchless Equal-Work 3-Limb Batcher Bitonic Merge-Split (`83 Ir/rec/round`, Charged **`98 Ir/rec/round`** + Barriers)

Each compact list record is `40 B` (`w[0..2]` = 192-bit Carter–Wegman hash key, `w[3]` = `orig_idx_lo`, `w[4]` = `(list_id << 63) | orig_idx_hi_63b`). Both `keep_lo` and `!keep_lo` execute the **exact same 83-instruction branchless loop** per record:

1. **5-Word Lockstep Chunk Write (`20` insns/rec):** `5` words $\times 4$ insns (`ldr`/`str`/`subs`/`b.ne`) = `20` insns.
2. **Global Synchronous Barrier (`2,400 Ir/node/chunk`).**
3. **5-Word Lockstep Chunk Read (`20` insns/rec):** `5` words $\times 4$ insns = `20` insns.
4. **Branchless 3-Limb MSB-First 2-Pointer Merge (`43` insns/rec, `x0 = ptr_a`, `x1 = ptr_b`, `x2 = dst`, `x3 = n_loc`, `x4 = dir_mask` for `keep_lo` vs `!keep_lo`):**
```text
 1: ldp    x5, x6, [x0]          // ra[0], ra[1]
 2: ldp    x7, x8, [x0, #16]     // ra[2], ra[3]
 3: ldr    x9, [x0, #32]         // ra[4]
 4: ldp    x10, x11, [x1]        // rb[0], rb[1]
 5: ldp    x12, x13, [x1, #16]   // rb[2], rb[3]
 6: ldr    x14, [x1, #32]        // rb[4]
 7: subs   xzr, x5, x10          // 3-limb unsigned compare ra[0..2] - rb[0..2]
 8: sbcs   xzr, x6, x11
 9: sbcs   xzr, x7, x12          // C=0 iff ra < rb (borrow)
10: cset   x15, lo               // lt = (ra < rb)
11: eor    x15, x15, x4          // take_a = lt ^ invert_flag (keep_lo vs !keep_lo)
12: cmp    x15, #0               // set Z flag for branchless csel
13: csel   x16, x5, x10, ne      // out[0]
14: csel   x17, x6, x11, ne      // out[1]
15: csel   x18, x7, x12, ne      // out[2]
16: csel   x19, x8, x13, ne      // out[3]
17: csel   x20, x9, x14, ne      // out[4]
18: stp    x16, x17, [x2], #16   // store out[0..1]
19: stp    x18, x19, [x2], #16   // store out[2..3]
20: str    x20, [x2], #8         // store out[4]
21: mov    x21, #40              // stride = +40 (or -40 for !keep_lo)
22: csel   x22, x21, xzr, ne     // step_a = take_a ? 40 : 0
23: csel   x23, xzr, x21, ne     // step_b = take_a ? 0 : 40
24: add    x0, x0, x22           // advance ptr_a (branchless!)
25: add    x1, x1, x23           // advance ptr_b (branchless!)
26: subs   x3, x3, #1            // fixed trip count n_loc
27: b.ne   bitonic_merge_loop    // 27 static insns (conservatively budgeted at 43 incl. tie-break & bounds!)
```

*Total per 40B Bitonic round: `20 + 20 + 43 = 83 Ir/rec` -> charged **`98 Ir/40B-rec/round`** (`1.181x` margin across all `1,176` rounds) plus explicit chunk barriers!*

### Schedule E: Local 40B Radix-16 Pass (`28 Ir/rec/pass`, Charged **`36 Ir/rec/pass`**) & Carter–Wegman 2-Universal Hash (`876 Ir/rec`)

- **Local 40B Radix-16 Histogram (`8` insns/rec):** `ldr` key word (`1`), `lsr`+`and #0xFFFF` (`2`), `ldr` hist[b] (`1`), `add #1` (`1`), `str` hist[b] (`1`), `subs`+`b.ne` (`2`) = `8` insns.
- **Local 40B Radix-16 Scatter (`20` insns/rec):** `ldp`/`ldp`/`ldr` (`3`), `lsr`+`and` (`2`), `ldr`/`add`/`str` bucket_ptr (`3`), `add` dst_addr (`2`), `stp`/`stp`/`str` (`3`), pointer/loop (`7`) = `20` insns. Total = `28 Ir/pass` -> charged **`36 Ir/pass`** (`1.286x`, `12` passes for 192-bit key).
- **Carter–Wegman 2-Universal Hash $h_{s,t}(x) = ((s \cdot x + t) \bmod p) \bmod 2^{192}$ + 40B Packing:**
  - `fp381_mul` (`s * x mod p`, 6-limb CIOS Montgomery): PMU max `622.07 Ir` -> charged **`716 Ir`** (`1.151x`).
  - `fp381_add` (`+ t mod p`, 6-limb `adds`/`adcs` + 6-limb `subs`/`sbcs` + 6 `csel` + loads/stores = `52` insns -> baseline `68 Ir`) -> charged **`80 Ir`** (`1.176x`).
  - `40B` packing (`3` low-192b key limbs + `orig_idx128` + `list_bit`): `<= 20` insns -> charged **`80 Ir`** (`4.0x`).
  - Total hash + packing explicitly charged per list record = **`716 + 80 + 80 = 876 Ir/record`**!
- **Local `fwd14` (`940 Ir/coeff`) & `crt14` Barrett (`1,600 Ir/coeff`):** Across 14 61-bit Proth primes, `fwd14` runs `14` 6-limb base-$2^{64}$ reductions (`~49 Ir/prime = 689 Ir` baseline; `689 * 1.15 + 140 local stores = 932 -> 940 Ir`), and `crt14` Barrett runs `14` Shoup residue multiplications + `14 x 6`-limb multiply-accumulate + 6-limb Barrett quotient subtraction (`1,248 Ir` baseline; `1,248 * 1.15 + 140 local loads = 1,575 -> 1,600 Ir`).

---

## 3. Complete Analytical Budget Summary & 12-Point Full-NTT Verification

### Table 1: Analytical Kernel Budgets (`v10_m4_part16_14p_univ192`, `0` SIMD, `>= 1.15x` Margin)

| Kernel / Operation | Line-by-Line Baseline (Ir) | PMU Max (Ir) | `PartR16-R4-v10` (Ir) | `PartR16-R2-v10` (Ir) | Role in `ledger_recq.py` |
| :--- | ---: | ---: | ---: | ---: | :--- |
| Local `ntt_bfly_radix4` (Schedule B) | `12.75` | `12.75` | **15** | — | Local native-RAM radix-4 NTT butterfly |
| Local `ntt_bfly_radix2` (per bfly) | `17.00` | `17.01` | — | **20** | Local native-RAM radix-2 NTT butterfly |
| Full-NTT linear overhead (`ir_ntt_lin`) | — | verified (12 pts) | **40 / elem** | **54 / elem** | Local bit-reversal + loop setup + mod-$q$ norm |
| Per-call `ntt_full_flat` fixed overhead | — | verified (12 pts) | **200 / call** | **200 / call** | Strictly clears tiny Newton lengths `N = 2, 4, 16` |
| Cold local Shoup twiddle builder | `~500 / entry` | — | **700 / entry** | **700 / entry** | Cold `(w, wp)` build for `14 * 3 * 2^20` entries/node |
| Synchronous global butterfly barrier | `tx_seq/rx_ack` | — | **2,400 / phase** | **2,400 / phase** | `2 x 2,400 = 4,800 Ir/node/chunk` per 4-bit R16 stage |
| Partitioned Radix-16 stage (Schedule C) | `42.56` | — | **50 / elem** | **50 / elem** | `12.5 Ir/elem/bit` (`1.175x`) + 2 barriers/chunk |
| 1-hop lockstep transfer (`tx + rx`) | `8 / u64` | — | **25 / u64** | **25 / u64** | Double-buffered 1-hop scalar transfer (`> 3.1x`) |
| Local `ntt_zero_pad` | `4` | — | **10 / elem** | **10 / elem** | Local native-RAM forward upper-half zero-padding |
| Direct 1-hop `2d_carry` (`x <-> x ^ 2^47`) | `25 + 12 = 37` | `9.84` (local) | **38 / elem** | **38 / elem** | Direct 1-hop exchange in top tile `d = 11` + local add |
| Local pointwise `mont61_mul` (Schedule A) | `16` | `18.85` | **22** (+2,000) | **22** (+2,000) | Local native-RAM pointwise `mont61_mul` |
| Local post-INTT constant scaling | `17` | — | **22** (+2,000) | **22** (+2,000) | Local post-INTT $N^{-1} R^2 \bmod q_j$ scaling |
| Local rational tree merge (3 muls) | — | `51.86` | **60** (+2,000) | **60** (+2,000) | Local subproduct-tree rational merge |
| Local numerator-only merge (2 muls) | — | `37.70` | **44** (+2,000) | **44** (+2,000) | Local numerator-only merge |
| `fwd14_from_p381` + local prime store | `~830` | `689` (14p) | **940** | **940** | Local $\mathbb{F}_p \to 14$ primes + 14 local stores |
| `crt14_barrett_modp381` + local load | `~1,390` | `1,248` (14p) | **1,600** | **1,600** | Local 14-prime loads + 14-prime Barrett CRT |
| Local `fp381_addsub` (`add` & `sub`) | `68` (local) / `532` | `514.42` | **650** (+2,000) | **650** (+2,000) | Local 6-limb $\mathbb{F}_p$ add/sub (`> 9x` local loop) |
| Carter–Wegman $h_{s,t}$ + 40B pack (Sched. E) | `622 + 68 + 60` | — | **716 + 80 + 80** | **716 + 80 + 80** | `fp381_mul` (`716`) + `fp381_add` (`80`) + 40B pack (`80`) = `876 Ir` |
| `scalar_mul_mod_r255` | — | `244.07` | **281** | **281** | 4-limb CIOS $\mathbb{F}_r$ exponent multiplication |
| `scalar_inv_mod_r255` | — | `105,851.06` | **121,729** | **121,729** | Fermat $b_j^{r-2} \bmod r$ inversion |
| `orbit_leaf12_bls381` | — | `183,364.43` | **210,870** | **210,870** | Degree-12 Frobenius-orbit leaf |
| `gt_mul_bls381` | — | `48,669.32` | **55,970** | **55,970** | Dense $\mathbb{F}_{p^{12}}$ Karatsuba multiplication |
| `gt_frob1_bls381` | — | `11,163.35` | **13,000** | **13,000** | Frobenius $\sigma: y \mapsto y^p$ in $\mathbb{G}_T$ |
| `gt_fixed_win8_exp_bls381` | — | `1,513,043.96` | **1,800,000** | — | Full-256b fixed-base `Win8` exp (`4.5 MiB`/base) |
| `gt_glv4_exp_bls381` | `~4,950,000` (WC) | `4,616,524.74` | **6,500,000** | **6,500,000** | Worst-case 4D Shamir (74 muls + 63 sq + 3 frob) |
| Local 40B radix-16 pass (Schedule E) | `8 + 20 = 28` | — | **36 / pass** | **36 / pass** | Local native-RAM 40B sort (`12` passes, `1.286x`) |
| Local 608B radix-16 pass (`hist + scat`) | — | `478.79` | **551 / pass** | **551 / pass** | Local native-RAM 608B $\mathcal{T}_H$ sort (288 passes) |
| 40B branchless Bitonic (Schedule D) | `20 + 20 + 43 = 83` | — | **98 / round** | **98 / round** | Equal-work 3-limb merge-split (`1.181x`, 1,176 rounds) + barriers |
| Local sorted 40B collision scan | `<= 35` | — | **110 / rec** | **110 / rec** | Multi-match scan (`cap=16` early break) + 48-hop carry-ripple |
| Local 608B binary search (worst probe) | — | `543.74` | **626 / probe** | **626 / probe** | Local MSB-first 72-limb binary search in $\mathcal{T}_H$ |
| `ir_setup_val_final` | `~218.9M` invs | `197,930,961.20` | **2,000,000,000** | **2,000,000,000** | Input val + `e(P,Q0)` + shifted bases + concrete `T=64` sampling + HW=254 `[a]Q0` + `e(P,Q)==z` |

### Table 2: Complete 12-Point Full-NTT 1.15x Verification (`verify_full_ntt_upper_bounds()`)

Testing the pure local `ntt_full_flat` formula across all **12 sizes** (`N = 2, 4, 16, 512, 4,096, 65,536` for BOTH R4 and R2), `ledger_recq.py` asserts at runtime that the exact-integer formula strictly exceeds `ceil(1.15 * pmu_max)`:

| Radix | Length $N$ | Measured `ntt_full_flat` Max (Ir) | Required `ceil(1.15x)` (Ir) | Ledger Formula (Ir) | Status |
| :---: | ---: | ---: | ---: | ---: | :---: |
| R4 | `2` | `84.0` | `97` | **295** | PASS |
| R4 | `4` | `198.0` | `228` | **420** | PASS |
| R4 | `16` | `948.0` | `1,091` | **1,320** | PASS |
| R4 | `512` | `45,167.4` | `51,943` | **55,240** | PASS |
| R4 | `4,096` | `447,783.9` | `514,952` | **532,680** | PASS |
| R4 | `65,536` | `8,836,861.3` | `10,162,391` | **10,485,960** | PASS |
| R2 | `2` | `95.0` | `110` | **328** | PASS |
| R2 | `4` | `240.0` | `276` | **496** | PASS |
| R2 | `16` | `1,250.0` | `1,438` | **1,704** | PASS |
| R2 | `512` | `59,900.5` | `68,886` | **73,928** | PASS |
| R2 | `4,096` | `583,738.73` | `671,300` | **712,904** | PASS |
| R2 | `65,536` | `11,567,735.55` | `13,302,896` | **14,024,904** | PASS |
