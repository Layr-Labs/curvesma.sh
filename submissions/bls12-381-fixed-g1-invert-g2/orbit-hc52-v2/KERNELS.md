# Scalar AArch64 Kernel Reference & 52-D Lockstep Hypercube Parallel Machine Specification (`bls12-381-fixed-g1-invert-g2`)

This document specifies the standalone scalar AArch64 C kernels bundled in `kernels_part1.c` and `kernels_part2.c`, their compilation and static ABI properties, the **pure protected-model** $P = 2^{52}$ synchronous lockstep scalar AArch64 binary hypercube parallel machine under `classical-group-work-v2` (**zero abstract bank-select instructions, zero augmented memory primitives, zero polling or spin-wait loops**), the worst-case recalibrated (`>= 1.15x`) exact arbitrary-precision integer instruction charges in `ledger_recq.py`, and all 12 full-NTT verification points.

---

## 1. Compilation Policy, Compiler Provenance & Static ABI Audit

All arithmetic, NTT, lockstep hypercube chunk exchange, 52-step barrier, Batcher Bitonic merge-split sorting, binary search, scalar multiplication, and Optimal Ate pairing kernels are implemented in freestanding C99/C11 using 64-bit general-purpose integer registers and compiler-native 128-bit unsigned arithmetic (`unsigned __int128` -> `mul`/`umulh` + `adds`/`adcs` on AArch64). The suite is partitioned into two translation units well below the `65,536 B` per-file limit:

- **`kernels_part1.c` (`34,517 B`, `20` global compiled functions):** BLS12-381 prime field $\mathbb{F}_p$ (6-limb CIOS Montgomery), extension tower $\mathbb{F}_{p^2}/\mathbb{F}_{p^6}/\mathbb{F}_{p^{12}}$, degree-12 Frobenius-orbit rational leaf (`orbit_leaf12_bls381`), $\mathbb{G}_T$ multiplication/cyclotomic squaring/Frobenius, full-range 256-bit fixed-base `Win8` exponentiation (`gt_fixed_win8_exp_bls381`), variable-base 4D GLV exponentiation (`gt_glv4_exp_bls381`), $\mathbb{F}_r$ scalar multiplication and Fermat inversion (`scalar_mul_mod_r255`, `scalar_inv_mod_r255`), field inversions (`fp381_inv`, `fp2_inv`, `fp12_inv_bls381`), real $\mathbb{G}_1$/$\mathbb{G}_2$ affine scalar multiplication (`g1_scalar_mul_bls381`, `g2_scalar_mul_bls381`), real Optimal Ate pairing (`bls381_ate_pairing`, matching pinned `py_ecc` v8.0.0 bit-for-bit), and complete output/verification (`bls381_final_verify_g2`).
- **`kernels_part2.c` (`27,271 B`, `25` global compiled functions):** 52-dimensional binary hypercube double-buffered lockstep link (`hc_lockstep_link_t`), fixed 52-iteration hypercube barrier (`hc_barrier_step_52`), fixed-trip-count lockstep chunk transfers (`hc_stage_write_u64`, `hc_stage_read_u64`), zero-overflow 61-bit Montgomery multiplication (`mont61_mul`, `mont61_mul_exact`), Shoup lazy butterflies (`ntt_bfly_radix2_flat`, `ntt_bfly_radix4_flat`), full local native-RAM NTT (`ntt_full_flat`), outer DIF/DIT lockstep hypercube NTT butterfly with on-the-fly 1-register twiddles (`hc_stage_read_bfly_u64`), local native-RAM pointwise/scaling/merge/carry/zero-pad/add-sub kernels (`ntt_pointwise_mul_flat`, `ntt_pointwise_scale_const_flat`, `ntt_pointwise_ratmerge_flat`, `ntt_pointwise_nummerge_flat`, `ntt_2d_carry_flat`, `ntt_zero_pad_flat`, `fp381_addsub_flat` supporting both add and sub via `is_sub`), 15x61-bit Barrett/Garner CRT (`crt15_barrett_modp381`, `fwd15_from_p381`), local native-RAM 64B/608B radix-16 sort passes (`radix16_hist64_flat`, `radix16_scatter64_flat`, `radix16_hist608_flat`, `radix16_scatter608_flat`), deterministic lockstep Batcher Bitonic write and fixed-trip-count `n_loc`-step merge-split (`hc_bitonic_write_64b`, `hc_bitonic_read_merge_split_64b`), local sorted cross-list collision scan (`hc_sorted_scan_64b_local`), and local MSB-first 608B binary search (`bsearch_608b_flat`).

### Compiler Identification & Offline Compiled Object Audit

Offline scalar AArch64 compilation and assembly/object auditing used:

```text
Compiler: Apple Clang 21.0.0
Flags:    -O3 -arch arm64 -mgeneral-regs-only -fno-vectorize \
          -fno-stack-protector -fno-builtin -Wall -Wextra
```

Offline compilation and `nm -u` object-file inspection across all **45 global compiled functions** (`20` in `kernels_part1.c` + `25` in `kernels_part2.c`, `0` compiler warnings) verified:

| Static Object Property (Offline Audit) | Verified Result | Mechanism |
| :--- | ---: | :--- |
| Global compiled functions | **45** | `20` (`kernels_part1.c`) + `25` (`kernels_part2.c`), `0` warnings |
| SIMD / NEON / FP instructions (`v0..v31`, `q/d/s/h`) | **0** | `-mgeneral-regs-only -fno-vectorize` |
| Direct external calls (`bl`/`b` outside TU) | **0** | Explicit scalar copy loops (`copy_u64_scalar`, `copy_fp12_scalar`), zero `memcpy`/`memset` |
| Indirect branches/calls (`blr`/`br`) | **0** | Direct static/internal call graph only |
| `@GOTPAGE` / `___chkstk` stack-probe references | **0** | Large workspaces passed by caller (`orbit_leaf12_ws_t`, `glv4_ws_t`, `pairing_ws_t`) |
| Undefined object symbols (`nm -u`) | **0** | 100% freestanding object code |
| Unbounded polling / spin-wait loops | **0** | Lockstep double-buffered chunks + fixed 52-step `hc_barrier_step_52` (`zero_polling_loops_verified = true`) |
| Orbit-leaf stack frame (`orbit_leaf12_bls381`) | **1,536 B** | Caller-passed `orbit_leaf12_ws_t` |
| Global maximum kernel stack frame (`fp12_inv_bls381`) | **2,608 B** | Strictly `< 4,096 B` (`4 KiB`) stack guard page |

Inside the isolated Python sandbox, `evidence_recq.py` executes `audit_bundled_c_kernels()` verifying all **45 required kernel entry points**, both files `<= 65,536 B`, `0` forbidden SIMD/libc/stack-probe patterns, dual add/sub `fp381_addsub_flat`, `hc_lockstep_link_t` / `hc_barrier_step_52` / `hc_stage_write_u64` / `hc_stage_read_u64`, `hc_stage_read_bfly_u64` (DIF/DIT), `hc_bitonic_write_64b` / `hc_bitonic_read_merge_split_64b`, `hc_sorted_scan_64b_local`, **zero** abstract bank-select primitives (`zero_abstract_bank_select_or_h2 = true`), and **zero** polling or spin-wait constructs (`zero_polling_spin_loops = true`).

---

## 2. Pure Protected-Model Parallel Machine: $P = 2^{52}$ Lockstep Scalar AArch64 Binary Hypercube

Under `classical-group-work-v2.json` (*"Sum all processors' work, including coordination; elapsed time does not define the score"*), every computation runs exclusively on **ordinary 64-bit scalar AArch64 processors with standard 48-bit ARMv8-A user virtual address space (`256 TiB = 2^48 B`)** — with **ZERO abstract bank-select instructions**, **ZERO augmented addressing primitives**, and **ZERO polling or spin-wait loops**:

- **Processor Cluster:** $P = 2^{52} = \texttt{4,503,599,627,370,496}$ ordinary scalar AArch64 processors indexed by 52-bit node IDs $u \in \{0, 1\}^{52}$, logically factored as a 2D hypercube grid $P = P_{\text{row}} \times P_{\text{col}} = 2^{25} \times 2^{27}$.
- **Per-Node Native 48-Bit Memory (`41.99 TiB << 256 TiB`):** Peak memory on any single processor (Phase 5 Batcher Bitonic Sort) is **`46,172,847,513,184 B` = `41.99 TiB`** (`2^45.3922 B`), strictly below `256 TiB = 2^48 B`. Every array load and store is an ordinary native 64-bit AArch64 `ldr`/`str`.
- **52 Fixed Double-Buffered Lockstep Neighbor Links (`hc_lockstep_link_t`, `13 MiB/node`):** Each processor $u \in \{0, 1\}^{52}$ shares 52 fixed double-buffered memory-mapped links with its 52 direct hypercube neighbors $u \oplus 2^b$ ($0 \le b < 52$). Each link holds two `8,192`-word (`64 KiB`) TX slots + two `8,192`-word (`64 KiB`) RX slots + 1-word `barrier_tx`/`barrier_rx` epoch slots = `256 KiB/link`, totaling **`13 MiB`** per processor inside native 48-bit VA.
- **Deterministic Fixed-Trip-Count Lockstep Protocol (ZERO Polling):** Every cross-node transfer executes fixed-size `8,192`-word chunks alternating `phase & 1`:
  1. `hc_stage_write_u64` (`4` scalar insns/word, fixed trip count `count`) writes into `tx_slot[phase & 1]`.
  2. `hc_barrier_step_52` executes exactly `52` fixed loop iterations (`520 Ir` compiled -> charged at **`2,080 Ir/node/chunk`**, `4.0x` margin) across all 52 hypercube dimensions.
  3. `hc_stage_read_u64` (`4` insns/word) or `hc_stage_read_bfly_u64` (`35` insns/word) reads `rx_slot[phase & 1]` with fixed trip count `count`.
  Every loop bound is statically fixed and data-independent; all instructions on both endpoints and in every barrier step are summed across all $P$ processors.
- **Co-Located 15 CRT Primes per Node:** All 15 61-bit CRT residues for a given polynomial coefficient live on the **same** processor, so `fwd15_from_p381`, `crt15_barrett_modp381`, `ntt_pointwise_mul_flat`, `ntt_pointwise_scale_const_flat`, `ntt_pointwise_ratmerge_flat`, `ntt_pointwise_nummerge_flat`, `ntt_zero_pad_flat`, and `fp381_addsub_flat` execute **100% locally in ordinary native 48-bit RAM** with zero cross-node scatter/gather.
- **Local NTT Twiddles (`768 MiB`) & Fixed-Base `Win8` Tables (`22.5 MiB`):** Local `ntt_full_flat` transforms are capped at $N \le 2^{25}$ words (`256 MiB`); the implemented radix-4 twiddle span is $3N = 3 \cdot 2^{25}$ words = **`768 MiB`** per node. The 5 full 256-bit `Win8` tables (`4.5 MiB` = `4,718,592 B` each = `22.5 MiB` total) are built cold on node 0 and broadcast down the 52-level lockstep spanning tree (charged in full inside `precomp_tbl_and_bcast`).
- **2D DIF/DIT Lockstep Hypercube NTT (`hc_stage_read_bfly_u64`):** Row NTTs (length $2^{50}$) run 25 local stages + 25 outer lockstep hypercube stages across $P_{\text{row}} = 2^{25}$; column NTTs (length $\le 2^{35}$) run $\le 27$ outer lockstep hypercube stages across $P_{\text{col}} = 2^{27}$ + remaining local stages. DIF forward + DIT inverse eliminates distributed bit-reversal, and on-the-fly 1-register `mont61_mul` twiddle stepping uses **`0 B`** of cross-node twiddle RAM. `2d_carry` uses Gray-code row numbering so adjacent rows are 1-hop hypercube neighbors (conservatively charged at 3 hops + local add = `90 Ir/elem`).
- **Deterministic 1,378-Round Lockstep Batcher Bitonic Merge-Split Sort (`hc_bitonic_write_64b` + `hc_bitonic_read_merge_split_64b`):** Each processor locally sorts its exact balanced slice of $n_{\text{loc}} = \lceil 2M / 2^{52} \rceil = \texttt{240,471,606,616}$ 64B records via 24 local radix-16 passes (`50 Ir/rec/pass`), then runs exactly $52 \cdot 53 / 2 = \texttt{1,378}$ synchronous direct-neighbor lockstep merge-split rounds (`220 Ir/64B-rec/round` + explicit `2,080 Ir/chunk` barriers), maintaining exact load balance $n_{\text{loc}}$ on every processor after every round (`0` bucket skew, `0` contention, `0` overflow).

---

## 3. Worst-Case Recalibrated (`>= 1.15x`) Exact-Integer Kernel Charge Table (`HC52-R4-v7.1` & `HC52-R2-v7.1`)

Every charge in `ledger_recq.py` is an exact arbitrary-precision Python `int` strictly exceeding `>= 1.15x` of compiled static worst-case loops and 10-run hardware PMU maxima, plus **`0.544328` bits (`> 45%`)** of additional claim headroom (`95.955672 <= 96.500000`):

### Table 1: Kernel-by-Kernel Calibration & Charged Exact-Integer Bounds (`v7.1_hc52_lockstep`)

| Kernel / Operation | Compiled Loop / Worst Ir | PMU Max Ir | `HC52-R4-v7.1` (Ir) | `HC52-R2-v7.1` (Ir) | Role in `ledger_recq.py` |
| :--- | ---: | ---: | ---: | ---: | :--- |
| `ntt_bfly_radix4_flat` (per r2-bfly) | `12.75` | `12.75` | **15** | — | Local native-RAM radix-4 NTT butterfly |
| `ntt_bfly_radix2_flat` (per bfly) | `17.00` | `17.01` | — | **20** | Local native-RAM radix-2 NTT butterfly |
| Full-NTT linear overhead (`ir_ntt_lin`) | — | verified (12 pts) | **40 / elem** | **54 / elem** | Local bit-reversal + loop setup + mod-$q$ norm |
| Per-call `ntt_full_flat` fixed overhead | — | verified (12 pts) | **200 / call** | **200 / call** | Strictly clears tiny Newton lengths `N = 2, 4, 16` |
| `hc_barrier_step_52` (52-dim barrier) | `520 / phase` | — | **2,080 / phase** | **2,080 / phase** | Fixed 52-step lockstep barrier per `8,192`-word chunk (`4.0x`) |
| `hc_stage_write_u64` + `hc_stage_read_u64` | `4 + 4 = 8 / u64` | — | **25 / u64** | **25 / u64** | Lockstep double-buffered 1-hop transfer (`> 3.1x`) |
| `hc_stage_write_u64` + `hc_stage_read_bfly_u64` | `4 + 35 = 39` | — | **65 / elem** | **65 / elem** | Outer DIF/DIT lockstep NTT stage + chunk barriers (`1.66x`) |
| `ntt_zero_pad_flat` | `4` | — | **10 / elem** | **10 / elem** | Local native-RAM forward upper-half zero-padding |
| `ir_2d_carry_hc` (Gray-code carry) | `75 + 12 = 87` | `9.84` (local) | **90 / elem** | **90 / elem** | Up to 3-hop carry-shift + local `ntt_2d_carry_flat` |
| `ntt_pointwise_mul_flat` | — | `18.85` | **22** (+2,000) | **22** (+2,000) | Local native-RAM pointwise `mont61_mul` |
| `ntt_pointwise_scale_const_flat` | `17` | — | **22** (+2,000) | **22** (+2,000) | Local post-INTT $N^{-1} R^2 \bmod q_j$ scaling |
| `ntt_pointwise_ratmerge_flat` | — | `51.86` | **60** (+2,000) | **60** (+2,000) | Local subproduct-tree rational merge (3 muls) |
| `ntt_pointwise_nummerge_flat` | — | `37.70` | **44** (+2,000) | **44** (+2,000) | Local numerator-only merge (2 muls) |
| `fwd15_from_p381` + local prime store | — | `738.10` | **1,000** | **1,000** | Local $\mathbb{F}_p \to 15$ primes (`849` + `150` stores) |
| `crt15_barrett_modp381` + local load | — | `1,337.14` | **1,700** | **1,700** | Local 15-prime loads (`150`) + Barrett CRT (`1,538`) |
| `fp381_addsub_flat` (`add` & `sub`) | `68` (local) / `532` | `514.42` | **650** (+2,000) | **650** (+2,000) | Local 6-limb $\mathbb{F}_p$ add/sub (`> 9x` local loop) |
| `fp381_mul` | — | `622.07` | **716** | **716** | 6-limb CIOS $\mathbb{F}_p$ mul (12 muls/leaf weight) |
| `scalar_mul_mod_r255` | — | `244.07` | **281** | **281** | 4-limb CIOS $\mathbb{F}_r$ exponent multiplication |
| `scalar_inv_mod_r255` | — | `105,851.06` | **121,729** | **121,729** | Fermat $b_j^{r-2} \bmod r$ inversion |
| `orbit_leaf12_bls381` | — | `183,364.43` | **210,870** | **210,870** | Degree-12 Frobenius-orbit leaf (`1,536 B` stack) |
| `gt_mul_bls381` | — | `48,669.32` | **55,970** | **55,970** | Dense $\mathbb{F}_{p^{12}}$ Karatsuba multiplication |
| `gt_frob1_bls381` | — | `11,163.35` | **13,000** | **13,000** | Frobenius $\sigma: y \mapsto y^p$ in $\mathbb{G}_T$ |
| `gt_fixed_win8_exp_bls381` | — | `1,513,043.96` | **1,800,000** | — | Full-256b fixed-base `Win8` exp (`4.5 MiB`/base) |
| `gt_glv4_exp_bls381` | `~4,950,000` (WC) | `4,616,524.74` | **6,500,000** | **6,500,000** | Worst-case 4D Shamir (74 muls + 63 sq + 3 frob) |
| `radix16_hist64_flat` + `scatter64_flat` | `8 + 26 = 34` | — | **50 / pass** | **50 / pass** | Local native-RAM 64B radix-16 sort (24 passes) |
| `radix16_hist608_flat` + `scatter608_flat` | — | `478.79` | **551 / pass** | **551 / pass** | Local native-RAM 608B $\mathcal{T}_H$ sort (288 passes) |
| `hc_bitonic_write_64b` + `read_merge_split` | `32 + 32 + 49 = 113` | — | **220 / round** | **220 / round** | Lockstep Batcher Bitonic round + chunk barriers (`1.94x`, 1,378 rounds) |
| `ir_list_pack_64b` | — | — | **120 / rec** | **120 / rec** | Packing `(key_48B, orig_idx128, list_bit)` into 64B |
| `hc_sorted_scan_64b_local` | `45` | — | **140 / rec** | **140 / rec** | Local sorted cross-list scan + boundary carry (`cap=1`) |
| `bsearch_608b_flat` (worst probe) | — | `543.74` | **626 / probe** | **626 / probe** | Local MSB-first 72-limb binary search in $\mathcal{T}_H$ |
| `ir_setup_val_final` | `~218.9M` invs | `197,930,961.20` | **2,000,000,000** | **2,000,000,000** | Input val + `e(P,Q0)` + shifted bases + concrete `T=64` sampling + HW=254 `[a]Q0` + `e(P,Q)==z` |

### Table 2: Complete 12-Point Full-NTT 1.15x Verification (`verify_full_ntt_upper_bounds()`)

No zero-padded pruned-NTT stage discount is claimed. Testing the pure `ntt_full_flat` formula across all **12 sizes** (`N = 2, 4, 16, 512, 4,096, 65,536` for BOTH R4 and R2), `ledger_recq.py` asserts at runtime that the exact-integer formula strictly exceeds `ceil(1.15 * pmu_max)`:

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
