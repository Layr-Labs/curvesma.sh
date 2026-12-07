# Machine Model, Compiled AArch64 Kernels & 64-Bit Per-Node Storage (`bn254-gt-macro-stnfs-v4`)

## 1. Target ISA & Compilation Verification

- **Architecture:** 64-bit scalar AArch64 (`ARMv8.7-A` with `FEAT_LSE` and `FEAT_LS64`).
- **Compiler & Flags:** `clang -arch arm64 -march=armv8.7-a+ls64 -O3 -fno-tree-vectorize -mgeneral-regs-only -Wall -Wextra -Werror`.
- **Prohibited Features (verified `0` occurrences across the entire compiled assembly of `kernels.c`):** ZERO NEON/SVE/SIMD (`v0..v31`, `q0..q31`), ZERO floating-point (`d0..d31`, `s0..s31`), ZERO `DC ZVA`, ZERO platform register `x18`/`w18`.
- **Disclosed Exploratory-v1 ISA Assumptions:**
  1. `FEAT_LSE` scalar read-modify-write atomics `LDADD` (64-bit pointer bump) and `STADDB` (8-bit score accumulation) are counted as `1` scalar AArch64 instruction each.
  2. `FEAT_LS64` 64-byte single-copy scalar transfers `LD64B` and `ST64B` (8 consecutive general-purpose registers `x0..x7` or `x8..x15`) are counted as `1` scalar AArch64 instruction each.
  3. All other scalar instructions (integer ALU, multiply, branch, load/store, address arithmetic, loop control) are counted at `1` Ir each, summing all executed instructions across all processors.

---

## 2. Exact Compiled Instruction Counts & Certified LLL Hardware-PMU Audit (`kernels.c`)

Every kernel in `kernels.c` compiles cleanly with zero warnings under `-Wall -Wextra -Werror` and zero disallowed registers/instructions. Hot-loop instruction counts match the emitted ARM64 assembly verbatim; all three certified 12D LLL regimes—Band-2 ($p \in [2^{41}, 2^{64})$ and 65-bit $[2^{64}, 2^{64.5}]$ via `__uint128_t p`), 200-bit Minkowski-weighted special-$q$ descent (`split_col=1`), and 254-bit BN254 Boot (`split_col=6`)—and their exact multi-limb integer Bareiss certificates are measured directly via Apple Silicon hardware PMU retired-instruction counters (`proc_pid_rusage` `RUSAGE_INFO_V4::ri_instructions`) on real compiled `-mgeneral-regs-only` binaries:

| # | Kernel in `kernels.c` | Purpose | Exact Compiled Assembly / HW-PMU Count | Model Charge |
|---|---|---|---|---|
| 1 | `homotopy_pure_int_lll_12_band2` | 2-step homotopy `{32, 0}` `qflt112_t` $L^2$-loop 12D proposal (`__int128 B`, $p \in [2^{41}, 2^{64.5}]$) | HW-PMU (`[2^41,2^64)` `100`): `avg=10,492,444 / max=14,308,975`; (`[2^64,2^64.5]` `100`): `avg=12,942,016 / max=15,607,625` Ir | Included in `22.0M` Ir cap |
| 2 | `certify_lll_exact_12_band2` | **100% exact** multi-limb Bareiss Lovász (`95/100`) + size-red (`51/100`) + $\det^2 = p^2$ for full **`__uint128_t p`** (`bi_from_u128`, ZERO 64-bit truncation!) | HW-PMU (`200/200` PASS: `100/100` in `[2^41,2^64)` + `100/100` in `[2^64,2^64.5]`): `avg=1,102,192 / max=1,187,168` Ir | **`22.0M` Ir cap** (incl. `1%` full Bareiss fallback!) |
| 3 | `homotopy_pure_int_lll_12_boot` (`split_col=6`) | 5-step homotopy `{200,150,100,50,0}` `qflt112_t` $L^2$-loop 254b Boot proposal (`i320_t`) | HW-PMU (`20` lattices): `avg = 271,340,821`, `max = 280,842,118` Ir | Included in `1.0B` Ir cap |
| 4 | `certify_lll_exact_12_boot` (`split_col=6`) | **100% exact** 112-limb Bareiss Lovász (`95/100`) + size-red (`51/100`) + $\det^2 = P_{\text{BN}}^{12}$ | HW-PMU (`20/20` PASS): `avg = 152,533,813`, `max = 152,887,357` Ir | **`1.0B` Ir cap** (incl. `1%` full Bareiss fallback!) |
| 5 | `homotopy_pure_int_lll_12_boot` + `certify_lll_exact_12_boot` (`split_col=1`) | Unified 5-step `{200,150,100,50,0}` `i320_t` proposal + exact Bareiss cert ($\det^2 = (q \cdot \det W)^2$) for all $q > 65$b Minkowski-weighted special-$q$ descent | HW-PMU (`20/20` real 200b BN254 `MONIC_M1` lattices PASS): prop `avg=53,075,479 / max=56,135,166`; cert `avg=7,870,974 / max=7,974,381`; `max_tot = 64,109,547` Ir | **`1.0B` Ir cap** (`15.6x` headroom, incl. `1%` fallback!) |
| 6 | `init_256b_const` | Score-arena threshold initializer (`128 - T_g`) via `ST64B` (**ZERO `DC ZVA`**) | `10` insns / 256 B = **`0.0390625` Ir/cell** | **`0.0600` Ir/cell** (incl. segment setup & tails) |
| 7 | `emit_pt_ld64b_16x` | Single-hop flat-`b` linear PT `LD64B`+`LDADD` emitter (16 hits/iter) | `76` insns / 16 hits = **`4.7500` Ir/hit** | `4.7500` Ir/hit (`5.375` tail) |
| 8 | `emit_direct_ldadd_8x` | Single-hop flat-`b` linear direct-chord emitter (8 hits/iter; Stage-1 fallback & Stage-4 D2 direct sieve) | `34` insns / 8 hits = **`4.2500` Ir/hit** | `4.2500` Ir/hit (`7.66` Ir/hit total in Stage-4 D2) |
| 9 | `copy_64b_32x` | Explicit Emitter-to-Score-node `LD64B`+`ST64B` transfer (32 hits/iter) | `18` insns / 32 hits = **`0.5625` Ir/hit** | `0.5625` Ir/hit |
| 10 | `apply_va_32x` | Monotone-$\log p$ & Band-1/Stage-4 raw-VA `LD64B`+`STADDB` applier (32 hits/iter) | `42` insns / 32 hits = **`1.3125` Ir/hit** | `1.3125` Ir/hit |
| 11 | `scan_128b_fast` | Zero-branch 128-byte `LD64B` MSB-mask score scanner | `26` insns / 128 B = **`0.203125` Ir/cell** | **`0.2400` Ir/cell** (incl. `b_5` loop & survivor emit) |
| 12 | `mont4_cios_bw` | Pure-C 254-bit 4-limb CIOS Montgomery mul mod $r$ (`200/200` exact mod $r$) | **`210` insns** (exact straight-line C, zero asm) | `210` Ir |

### 2.1 Unconditional `p_num = 0` Certified LLL Pipeline, Full `__uint128_t p` & 200-Bit Descent Correspondence

The `qflt112_t` block-exponent arithmetic in `homotopy_pure_int_lll_12_{band2,boot}` is rounded integer-emulated floating point and is **never** assumed exact. Instead:
1. All basis row operations (`B[k] -= q * B[j]` and row swaps) execute in exact integer arithmetic (`__int128` for Band-2 and $q \le 65$b descent; 5-limb `i320_t` for 254-bit Boot with `split_col=6` and all $q > 65$b Minkowski-weighted special-$q$ descent with `split_col=1`), preserving the exact lattice unimodularly.
2. Immediately upon completion, `certify_lll_exact_12_band2(B, __uint128_t p)` (`bi_from_u128`, zero 64-bit truncation on $[2^{64}, 2^{64.5}]$) and `certify_lll_exact_12_boot(B, expected_det_sq)` compute the **100% exact** integer Gram matrix $G_{ij} = \langle B_i, B_j \rangle$ and run exact multi-limb fraction-free Bareiss Gram-Schmidt (`bi_t`, `BI_MAX = 112` limbs = `7,168` bits, zero rounding, exact divisibility checks), checking: (i) $d_k > 0$, (ii) $100|\lambda_{ij}| \le 51 d_{j+1}$, (iii) $100(d_{k-1} d_{k+1} + \lambda_{k,k-1}^2) \ge 95 d_k^2$, and (iv) exact determinant $d_{12} = p^2$ (Band-2, 129-bit exact on $[2^{64}, 2^{64.5}]$), $d_{12} = (q \cdot \det W)^2$ (descent), or $d_{12} = P_{\text{BN}}^{12}$ (Boot).
3. **Bit-Exact C-vs-Python Verification & Negative Control:**
   - **65-bit Band-2:** On $p = 2^{64} + \text{0x243f6a8885a308d3} \in [2^{64}, 2^{64.5}]$, compiled C `homotopy_pure_int_lll_12_band2` and Python `_homotopy_q112_lll` produce **identical swap counts (`503 == 503`) and all `144/144` identical integer matrix entries**, passing exact Bareiss certification (`det_sq_bits = 129`); passing truncated `(uint64_t)p` fails certification (`0`) in both C and Python (negative control).
   - **200-bit Minkowski Descent:** On a real 200-bit BN254 `MONIC_M1` Minkowski-weighted special-$q$ lattice (seed `700`), compiled C `homotopy_pure_int_lll_12_boot(B, 2500, 1)` and Python `_homotopy_q112_lll(..., split_col=1, shifts=(200,150,100,50,0), max_swaps_stage=2500)` produce **identical swap counts (`1597 == 1597`) and all `144/144` identical 320-bit integer basis entries**, passing exact Bareiss certification (`det^2 = (q * det_W)^2`).
4. **Unconditional Fallback & Explicit `1%` Cost Reserve:** Any certificate failure or swap-cap exit unconditionally runs exact integer Bareiss LLL (`293.36M` Ir for Band-2, `41.0B` Ir for Boot / high-bit descent) on the original basis (`p_num = 0` unconditionally). Although observed fallback rates are `0/200` (Band-2), `0/20` (200b descent), and `0/20` (254b Boot), our model explicitly reserves a **`1%` full Bareiss fallback budget** inside both caps:
   - Band-2 / $q \le 65$b descent: `15.61M` (worst-case `[2^64,2^64.5]` max proposal) + `1.19M` (max exact cert) + `2.27M` headroom + `0.01 * 293.36M = 2.93M` (1% fallback reserve) = **`22.0M` Ir/orbit** (charged at `25.0M` Ir including ideal setup on every Stage-4 D2 sieving prime ideal!).
   - Boot 254b & all $q > 65$b special-$q$ descent: `280.84M` (worst-case Boot max proposal; 200b descent max is only `56.14M`) + `152.89M` (worst-case Boot cert; 200b descent max is `7.97M`) + `156.27M` headroom + `0.01 * 41.0B = 410.0M` (1% fallback reserve) = **`1.0B` Ir**.

### 2.2 Explicit Score-Arena Initialization (`init_256b_const`) + Scanning (`scan_128b_fast`)

Before any additive `STADDB` updates begin on a Score Node, every valid $b_5$-fiber inside $E_{12,\text{trunc}}$ is initialized to its threshold bias `fill_byte = 128 - T_g(a, b)` via `init_256b_const` (`10` insns / `256` B = `0.0390625` Ir/cell, ZERO `DC ZVA`), charged at **`0.0600` Ir/cell** including segment setup and non-256-byte tails. After Band-1 and Band-2 `STADDB` updates finish, `scan_128b_fast` (`26/128 = 0.203125` Ir/cell, charged at **`0.2400` Ir/cell** including `b_5`-fiber bounds and survivor emission) detects every MSB-set (`0x80`) survivor. Combined Stage-1 `init + scan = 0.0600 + 0.2400 = 0.3000` Ir/cell (Stage-4 D2 doubles this to `0.6000` Ir/cell to initialize and scan BOTH `f`-side and `g`-side score arenas!).

---

## 3. Exact 64-Bit Per-Node Storage & Inter-Node Movement Accounting

At the locked operating point $(B_f, B_g) = (64.5, 64.5)$, $\log_2 V = 88.128655$, $R_a = 482.015$, $R_b = 640.195$, $A_c = R_a \sqrt{0.85} = 444.395$, $B_c = R_b \sqrt{0.85} = 590.231$, the exact coordinate bounds under $G_{\mathcal{O}_h}$ ($\det = 184{,}832$) are:
- $\max |a_k| \le [251, 234, 219, 167, 167, 167]$ (spans $[503, 469, 439, 335, 335, 335]$),
- $\max |b_k| \le [334, 310, 290, 221, 221, 221]$ (sign-canonicalized $b_0 \ge 0$: spans $[335, 621, 581, 443, 443, 443]$).

1. **Stage-1/2 Score Node (`2^{61.6061}` B `< 2^{63}` B):** Each valid 5-tuple $(a_0, \dots, a_4) \in B_5(A_c)/C_6$ ($N_5 = 2^{36.8506}$ nodes) holds the contiguous flat local byte arena `score[a_5][b_0..b_5]` (`335 * 335 * 621 * 581 * 443^3 = 2^{61.6061}` B) plus a `128 MiB` (`2^{27}` B) batch receive buffer.
2. **Stage-1/2 Band-2 Emitter Node (`2^{62.0001}` B `< 2^{63}` B):** Holds the flat linear cursor array `cursor[0 .. 11,622,377,089,924]` (`2^{46.4021}` B), `E3` PT tables (`< 2^{32}` B), and a single `2^{62.0}` B contiguous `bucket_slab`. Band-2 primes $[2^{41}, 2^{64.5}]$ execute in $B_{\text{pass}} = 2^{29}$ monotone-$\log p$ batches ($\sim 2^{61.65}$ B/batch across all nodes, $\sim 29$ MiB/node), explicitly copied via `copy_64b_32x` (`0.5625` Ir/hit) and applied via `apply_va_32x` (`1.3125` Ir/hit). All $2^{29}$ `cursor[]` resets ($2^{72.57}$ Ir) are explicitly charged in `misc`.
3. **Stage-3 Linear Algebra Owner Node (`2^{59.5182}` B `< 2^{63}` B):** At $(64.5, 64.5)$ with unmodified $M_{\text{prod}}$ (`0` rows dropped, $N_c \le 5.0 \times 10^{-7} U' = 2^{36.5343}$, $N_r \le 3.5 \times 10^{-6} U' = 7.0 N_c$, $W_{\text{row}} = 20.5$, `bw = (512, 32)`), sparse matrix + SpMV vectors + Krylov buffers + Berlekamp-Massey (`pm_basis`) occupy `2^{59.5182}` B `< 2^{63}` B.
4. **Stage-4 Descent Nodes (`<= 2^{55.0493}` B `< 2^{63}` B):** Across all 434 planned descent nodes (`max_R = 116`, coordinate span $2R + 1 \le 233$), each 7D local score arena holds $\le 233^7 + 128\text{ MiB} = \mathbf{2^{55.0493}}$ B `< 2^{63}` B (or `2^{56.05}` B holding both `f` and `g` byte arenas simultaneously), and the 5D emitter cursor array holds $\le 233^5 \cdot 8 + 4\text{ GiB} = \mathbf{2^{42.3221}}$ B `< 2^{63}` B.
5. **Aggregate Storage & Advice:** Peak per-node RAM `<= 2^{62.0001}` B (`< 2^{63}` B on every node across Stages 1–4); aggregate peak RAM across all $N_5$ score nodes `<= 2^{98.46}` B (`memory_log2_bytes <= 98.46`); uncharged non-uniform advice `0` B.
