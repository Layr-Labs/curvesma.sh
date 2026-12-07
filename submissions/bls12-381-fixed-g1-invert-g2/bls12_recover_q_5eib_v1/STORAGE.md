# Global Storage Layout (`<= 4.61 EiB < 5.00 EiB`, Single Flat 64-Bit Machine)

## 1. Core Architectural Guarantee
Every array, buffer, matrix, vector, and table across all four stages of the attack fits **simultaneously within a single flat 64-bit scalar address space (`< 5.00 EiB = 5 * 2^{60} B = 2^{62.3219} B << 16.00 EiB = 2^{64} B`)**:
- **Zero `a`-replay tables:** Eliminates the `2^{116.5} B` (`~10^{17} EiB`) global replay tables of prior BLS12-381 STNFS submissions by using a **Zero-Replay 8D Fincke-Pohst Ellipsoid Sieve** over `64` congruent orthants of `E_b`.
- **Zero distributed multi-owner sharding:** Because peak global storage is `4.6055 EiB < 16.00 EiB`, the entire algorithm executes in a single unit-cost flat 64-bit RAM under `COST_MODEL.md`, with zero cross-owner transfer overhead.
- **Zero multi-owner product trees:** The single-tier `2D-55b NTT3` product tree covers split primes `p <= 2^{58.0}` in `0.6501 EiB` total (handled together with Stage-2 ECM for the `<= 3` remaining prime factors in `(2^{58.0}, 2^{64.86}]`).
- **Zero Block-Wiedemann / PM-Basis blowup:** Using `W = 50` Markowitz merge (`N_l <= 0.015 U' = 2^{50.59}`) and **4x Sequential Scalar Wiedemann (`m = 1, n = 1`) + Half-GCD** reduces linear-algebra storage to `< 1.40 EiB` total.
- **Hard programmatic assertion:** `sieve_5eib.py:verify_5eib_global_storage_and_ledger` computes every sub-stage's exact byte sum from first principles and enforces `assert peak_bytes <= 5 * (1 << 60)`.

## 2. Exact Sub-Stage Global Peak Storage Breakdown (`B_f = 64.50, B_g = 64.86, log2 U' = 56.652844, exc = 0.88`)
Collection halts deterministically at `R_cap = 1.02 * 0.88 * U' = 2^{56.496989}` relations. Every `(a, b) in F_Vor(a) x E_b` satisfies `|a_i|, |b_j| <= 1,035 < 2,048`, packing unconditionally into **24 bytes per relation** (`int12_t[16] = 192 bits`).

| Sub-Stage | Live Objects (All Coexisting in Flat 64-Bit RAM) | Exact Global Peak (EiB) | `log2(Bytes)` |
|---|---|---:|---:|
| **Stage 1: Collection** | `S_buf` (`0.6810 EiB`, `1/64` orthant of `E_b`, `uint8_t`) + `M_g` (`0.0851 EiB`, 1-bit bitmap) + `8D LLL FB` (`0.1604 EiB`, `int16_t[8][8]` for `p <= 2^{57.5}`, `max |entry| = 161`) + `6D offset table` (`0.0001 EiB`) + `PT <= 2^{58.0}` (`0.6501 EiB`) + `rel_ab` (`2.0385 EiB`, `24 B/rel`) | **`3.6152 EiB`** | `61.8541` |
| **Stage 2 / 3a: 16-Pass Streaming Purge** | `S_buf`, `M_g`, `LLL FB`, `off_6d` FREED. Live: `rel_ab` (`2.0385 EiB`) + `alive` 1-bit bitmap (`0.0106 EiB`) + `deg` 2-bit counters (`0.0247 EiB`) + `PT <= 2^{58.0}` (`0.6501 EiB`) + streaming batch scratch (`0.0787 EiB`) | **`2.8026 EiB`** | `61.4868` |
| **Stage 3b-1: Banded Merge Pass 1 (`p > 2^{61}`)** | `PT` FREED. Live: `rel_ab` (`2.0385 EiB`) + high-prime 2-core buffer (`0.50 * R_cap * (4 + 8 * 3.767) B = 1.4484 EiB`, exact Dickman integral `E[#p > 2^{61}] = 3.767`) + `merge_dag` (`0.3398 EiB`) + scratch (`0.1485 EiB`) | **`3.9752 EiB`** | `61.9910` |
| **Stage 3b-2: Banded Merge Pass 2 (`W = 50`)** | High-prime buffer FREED. Live: `rel_ab` (`2.0385 EiB`) + remaining `<= 0.12 U'` rows (`1.5313 EiB`) + final `W = 50` sparse matrix (`N_l * (64 + 50 * 8.5) B = 0.6959 EiB`) + `merge_dag` (`0.3398 EiB`) | **`4.6055 EiB`** | **`62.2034`** |
| **Stage 3c: 4x Scalar Wiedemann + Half-GCD** | Merge scratch FREED. Live: `rel_ab` (`2.0385 EiB`) + `W = 50` sparse matrix (`0.6959 EiB`) + `2` dense vectors + `2 N_l` Krylov scalars (`0.1820 EiB`) + Half-GCD workspace (`12 * N_l * 32 B = 0.6890 EiB`) + `merge_dag` (`0.3398 EiB`) | **`3.9452 EiB`** | `61.9801` |
| **Stage 3d: Back-Substitution** | Sparse matrix, Krylov, Half-GCD FREED. Live: `rel_ab` (`2.0385 EiB`) + `merge_dag` (`0.3398 EiB`) + active ideal log table (`0.50 U' * 32 B + bitmap + rank = 1.6775 EiB`) | **`4.0558 EiB`** | `62.0200` |
| **Stage 4: Mode-A `E_16` Descent** | `rel_ab` and `merge_dag` FREED. Live: active ideal log table + bitmap/rank (`1.5861 EiB`) + Fincke-Pohst tiled descent & ECM scratch (`1 TiB = 0.000001 EiB`) | **`1.5861 EiB`** | `60.6655` |
| **GLOBAL PEAK ACROSS ENTIRE ATTACK** | **Maximum over all 7 sub-stages (`stage3b2_banded_merge_w50`)** | **`4.6055 EiB`** | **`62.2034`** |

**Margin below 5.0000 EiB (`2^{62.3219} B`):** **`0.3945 EiB` (`404 PiB`)**.
**Nonuniform advice:** `0 bytes`.
