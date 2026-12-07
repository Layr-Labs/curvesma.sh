# Machine Model, Compiled AArch64 Kernels & 64-Bit Per-Node Storage (`bn254-gt-macro-stnfs-v8`)

## 1. Target ISA & Compilation Verification

- **Architecture:** 64-bit scalar AArch64 (`ARMv8.7-A` with `FEAT_LSE` and `FEAT_LS64`).
- **Compiler & Flags:** `clang -arch arm64 -march=armv8.7-a+ls64 -O3 -fno-tree-vectorize -mgeneral-regs-only -Wall -Wextra -Werror`.
- **Prohibited Features (verified `0` occurrences across the entire compiled assembly of `kernels.c`):** ZERO NEON/SVE/SIMD (`v0..v31`, `q0..q31`), ZERO floating-point (`d0..d31`, `s0..s31`), ZERO `DC ZVA`, ZERO platform register `x18`/`w18`, ZERO compiler-rt overflow helper calls (`__muloti4`).
- **Disclosed Exploratory-v1 ISA Assumptions:**
  1. `FEAT_LSE` scalar read-modify-write atomics `LDADD` (64-bit pointer bump) and `STADDB` (8-bit score accumulation modulo 256) are counted as `1` scalar AArch64 instruction each.
  2. `FEAT_LS64` 64-byte single-copy scalar transfers `LD64B` and `ST64B` (8 consecutive general-purpose registers `x0..x7` or `x8..x15`) are counted as `1` scalar AArch64 instruction each.
  3. All other scalar instructions (integer ALU, multiply, branch, load/store, address arithmetic, loop control) are counted at `1` Ir each, summing all executed instructions across all processors.

---

## 2. Exact Compiled Instruction Counts & Hardware-PMU Audit (`kernels.c`)

All **17** public kernels in `kernels.c` compile cleanly with zero warnings under `-Wall -Wextra -Werror` and zero disallowed registers/instructions. Hot-loop instruction counts match the emitted ARM64 assembly verbatim; all three certified 12D LLL regimes and all Stage-3 254-bit mod-$r$ kernels (`mont4_cios_bw`, `modr_mac4_bw`, `bt_dot12_lazy_bw`, `bt_dot12_lazy_reduce`) are measured directly via Apple Silicon hardware PMU retired-instruction counters (`proc_pid_rusage` `RUSAGE_INFO_V4::ri_instructions`) on real compiled `-mgeneral-regs-only` binaries:

| # | Kernel in `kernels.c` | Purpose | Exact Compiled Assembly / HW-PMU Count | Model Charge |
|---|---|---|---|---|
| 1 | `homotopy_pure_int_lll_12_band2` | 2-step homotopy `{32, 0}` `qflt112_t` $L^2$-loop 12D proposal (`__int128 B`, $p \in [2^{41}, 2^{64.5}]$) with inline `i128_submul_checked` signed-126b overflow trap (`return -1`) | HW-PMU combined with `certify_lll_exact_12_band2`: `[2^41,2^64)` (`100/100` PASS, `0` ov): `max = 15.83M` Ir; `[2^64,2^64.5]` (`100/100` PASS, `0` ov): `mean = 14.52M / max = 16.36M` Ir | **`28.0M` Ir cap** (incl. `2%` full Bareiss fallback!) |
| 2 | `certify_lll_exact_12_band2` | **100% exact** multi-limb original-lattice membership ($\forall i,\, p \mid \sum_{c=0}^{11} r_c B_{i,c}$) + Bareiss Lovász (`95/100`) + size-red (`51/100`) + $\det^2 = p^2$ for full `__uint128_t p` | Included in combined HW-PMU totals above (`200/200` PASS; live C negative controls: forged same-det wrong-lattice REJECTED `0`, injected `i128` overflow TRAPPED `-1`) | Included in **`28.0M` Ir cap** |
| 3 | `homotopy_pure_int_lll_12_boot` (`split_col=6`) | 5-step homotopy `{200,150,100,50,0}` `qflt112_t` $L^2$-loop 254b Boot proposal (`i320_t`) with inline 6-limb `i320_submul_checked` overflow trap (`return -1`) | HW-PMU combined with `certify_lll_exact_12_boot` (`20/20` PASS, `0` ov): `mean = 445.87M / max = 453.79M` Ir | **`1.0B` Ir cap** (incl. headroom & fallback reserve) |
| 4 | `certify_lll_exact_12_boot` (`split_col=6` or `1`) | **100% exact** 112-limb original-lattice congruence membership (`n_congr` exact `bi_div_exact` checks: 6 mod $P_{\text{BN}}$ for Boot; 12 mod $\det W$ + 1 mod $q\det W$ for descent) + Bareiss Lovász (`95/100`) + size-red (`51/100`) + $\det^2 = \det(B_{\text{in}})^2$ | Included in combined HW-PMU totals above (`20/20` Boot PASS `max = 453.79M`; `20/20` 200b descent PASS `max = 64.11M`; forged Boot membership REJECTED `0`, injected `i320` overflow TRAPPED `-1`) | Included in **`1.0B` Ir cap** |
| 5 | `init_256b_const` | One-time boot zeroing (`ST64B`, **ZERO `DC ZVA`**) of the $N_{\text{phys}} = 2^{16}$ physical Stage-1/2 Score Nodes & Stage-4 Descent Score Node (`chi_setup`) | `10` insns / 256 B = **`0.0390625` Ir/B** | Charged in full in **`chi_setup`** (`2^{59.93}` u) |
| 6 | `emit_pt_ld64b_16x` | Single-hop flat-`b` linear PT `LD64B`+`LDADD` emitter (16 hits/iter) | `76` insns / 16 hits = **`4.7500` Ir/hit** | `4.7500` Ir/hit (`5.375` tail) |
| 7 | `emit_direct_ldadd_8x` | Single-hop flat-`b` linear direct-chord emitter (8 hits/iter; Stage-1 fallback, Band-2 boundary stream & Stage-4 `D2a`/`D2b`) | `34` insns / 8 hits = **`4.2500` Ir/hit** | `4.2500` Ir/hit (`+0.50` Ir/bnd-hit tail pad) |
| 8 | `copy_64b_32x` | Explicit Emitter-to-Score-node `LD64B`+`ST64B` transfer (32 hits/iter) | `18` insns / 32 hits = **`0.5625` Ir/hit** | `0.5625` Ir/hit |
| 9 | `apply_va_32x` | Monotone-$\log p$ & Band-1/Stage-4 `D2a` raw-VA `LD64B`+`STADDB` applier (32 hits/iter) | `42` insns / 32 hits = **`1.3125` Ir/hit** | `1.3125` Ir/hit |
| 10 | `zero_va_32x` | Post-scan zeroing of Band-2 `E3` boundary-shell hit list (`4x LD64B` + `32x STRB wzr`, 32 hits/iter, zero spills) | `42` insns / 32 hits = **`1.3125` Ir/hit** | `1.3125 * 1.05 + 0.50` emit pad = **`0.11530` Ir/cell** |
| 11 | `scan_128b_fast` | Reference 128-byte `LD64B` MSB-mask (`0x80`) scanner | `26` insns / 128 B = `0.203125` Ir/B | Superseded in sieve by `#12` |
| 12 | `scan_and_zero_ellipsoid_line_64b` | Fused `0`-start clipped-ellipsoid $b_1$-line `LD64B`+`ST64B` scan-and-zero (`x8..x15 = 0` hoisted once per $b_1$-line, `isqrt_tab[115000]`, 64B-aligned `stride_b1 = 768` B) over exact untruncated $E_{12}$ (Stage-1/2) and exact $U_{\text{ball}}(R)$ (Stage-4 `D2a`) | `24` fixed/chord + `26`/128B + `11`/odd-64B $\implies$ **`0.61075` Ir/cell** exact on $E_{12}$ ($L_0 = 185.17$ B) | **`0.65106` Ir/cell** (`+6.6%` pad; `+0.11530` `#10` = **`0.76635` Ir/cell**) |
| 13 | `resieve_check_32x` | Stage-4 Pass-2 (`D2b`) exact resieve `LD64B` survivor-flag prime-factor extractor (`surv_flag[va]` reuses dead `score_f` byte arena in-place, 32 hits/iter) | `28/8 + 7/32` = **`3.71875` Ir/hit** (zero SIMD/fp64) | **`4.0000` Ir/hit** (`D2b = 10.35`, `D2a+D2b = 18.01` Ir/hit) |
| 14 | `mont4_cios_bw` | Pure-C 254-bit 4-limb CIOS Montgomery mul mod $r$ (`D_i * y_i` in $A = M_{\text{sp}}^T D M_{\text{sp}}$) | **`210` static insns**; HW-PMU **`216.5` Ir** incl. call/loop | **`226.0` Ir** (`diag_ir = 210 + 16`) |
| 15 | `modr_mac4_bw` | Pure-C 254-bit mod-$r$ MAC (`acc = (acc + mont4(a, b)) mod r`) for Evaluation $Y (F_k c)$ & Precomp | `63` static insns + `mont4_cios_bw`; HW-PMU **`280.7` Ir** incl. call/loop | **`285.0` Ir** (`mac4_ir = 210 + 75`) |
| 16 | `bt_dot12_lazy_bw` | Stage-3 Schur-BW branchless 9-limb (576-bit) lazy dense $B^T v$ accumulator across all **12 general mod-$r$ SM columns** (`b[3] < 0.38*2^{62} \implies$ inner $< 2^{126} \ll 2^{128}$; outer $< 2^{545.2} < 2^{576}$, zero overflow!) | HW-PMU **`1,370.545` Ir/col** (bit-exact `12/12` vs Python exact BN254 `R_BN` on 500x random & 1000x max-254b limbs) | **`1,440.0` Ir/col** (`+5.1%` pad) |
| 17 | `bt_dot12_lazy_reduce` | Exact 576-bit $\to$ 254-bit mod-$r$ Montgomery reduction (6 conditional subtractions per 256b chunk, $6r > 1.13 \cdot 2^{256}$) run ONCE per Krylov step | `12/12` bit-exact mod BN254 `R_BN` | **`1,200.0` Ir** per `(step, chain, SM)` |

### 2.1 Unconditional `p_num = 0` Correctness (Membership + Determinant + Overflow Traps) vs. Disclosed `2%` Empirical Fallback Reserve (`H1-LLL`)

The `qflt112_t` block-exponent arithmetic in `homotopy_pure_int_lll_12_{band2,boot}` is rounded integer-emulated floating point and is **never** assumed exact. We enforce a strict mathematical separation between **unconditional correctness (`p_num = 0`)** and the **disclosed empirical fallback cost rate (`H1-LLL`)**:

1. **Inline Overflow Traps (Zero Signed-Overflow UB):**
   - `homotopy_pure_int_lll_12_band2` updates every entry via `i128_submul_checked(&B[k][c], B[j][c], q)` using pure unsigned 128-bit magnitude arithmetic enforcing $|q \cdot B_{j,c}| < 2^{126}$ and $|B_{k,c} - q B_{j,c}| < 2^{126}$; any overflow returns `-1` immediately to trigger exact fallback.
   - `homotopy_pure_int_lll_12_boot` updates every 320-bit entry via `i320_submul_checked(&B[k][c], &B[j][c], q)` computing the exact 6-limb (384-bit) two's-complement result and checking `res[5] == ((int64_t)res[4] < 0 ? ~0ULL : 0ULL)`; any 320-bit overflow returns `-1` immediately to trigger exact fallback.
   - All `bi_t` arithmetic (`BI_MAX = 112` limbs = `7,168` bits) checks limb capacity and returns `0` on any overflow.
2. **Unconditional Lattice-Equality Certificate (`L(B_out) = L(B_in)`):**
   - Immediately upon completion, `certify_lll_exact_12_band2` and `certify_lll_exact_12_boot` verify in exact `bi_t` integer arithmetic: (a) exact original-lattice membership ($\mathcal{L}(B_{\text{out}}) \subseteq \mathcal{L}(B_{\text{in}})$ via `bi_div_exact`), (b) exact Bareiss Gram determinant ($d_{12} = \det(B_{\text{in}})^2 \implies [\mathcal{L}(B_{\text{in}}) : \mathcal{L}(B_{\text{out}})] = 1$), and (c) exact Lovász (`95/100`) & size-reduction (`51/100`). Any overflow (`-1`), swap-cap exit, or certificate failure (`0`) unconditionally runs exact integer Bareiss LLL (`293.36M` Ir Band-2; `41.0B` Ir Boot/descent).
3. **Disclosed Empirical Fallback Rate (`H1-LLL`) & Negative Controls:**
   - **Band-2 & $q \le 65$b Descent (`28.0M` Ir cap):** Worst-case HW-PMU across `200/200` compiled ARM64 runs (`0` ov, `0` fallbacks) is `16.36M` Ir (`mean 14.52M`). Charging `28.0M` Ir covers `16.36M` + `5.77M` headroom + a full `2.0%` exact Bareiss fallback reserve (`5.87M` Ir).
   - **Boot 254b & $q > 65$b Descent (`1.0B` Ir cap):** Worst-case HW-PMU is `453.79M` Ir (`20/20` Boot PASS) and `64.11M` Ir (`20/20` 200b descent PASS). Sensitivity to a `10%` fallback rate (`51.34M` / `5.10B` Ir) is `+0.019145` b (`verify_all.py` `part="sensitivity"`).
   - **Compiled C & Pure-Python Sandbox Negative Controls (`4/4` PASS):** Verified in both compiled C (`kernels.c`) and pure-Python fixed-width (`126b`/`319b`) emulation (`verify_all.py`).

### 2.2 Clipped-Ellipsoid `0`-Start `scan_and_zero` (`score[a_5][b_5..b_1][b_0]`), Boundary-Shell `zero_va_32x` & Stage-4 Resieving

- **Clean-Arena Inductive Invariant (ZERO Per-Tile Whole-Slab Initialization!):**
  The $N_5 = 2^{36.8484}$ logical `(a_0..a_4)` Score Nodes execute in waves across **$N_{\text{phys}} = 2^{16}$ physical Score Nodes** (aggregate physical Score Node RAM $2^{16} \cdot 2^{62.8986} = 2^{78.8986}$ B). Each physical Score Node allocates a `1.045x`-guarded untruncated $E_{12}$ arena in row-major order **`score[a_5][b_5][b_4][b_3][b_2][b_1][b_0]`** (`b_5 >= 0` sign-canonicalized so shortest $O_h$ axis $b_0$ has full signed chords, $G_{00} = 6.000$; `stride_b1 = (755 + 63) & ~63 = 768` B so every $b_1$-row starts on a 64-byte boundary and `LD64B`/`ST64B` can never cross rows!).
  1. **Base Case (One-Time Boot Zeroing):** At machine boot, all $2^{16}$ physical Score Nodes + `isqrt_tab[115000]` + Stage-4 Descent Score Node are zeroed ONCE via `init_256b_const` (explicitly charged in `chi_setup`, `boot_zero = 2^{59.9328}` u).
  2. **Sieve Apply (`0`-Start, $\Delta_g = 2.95$, Global Cutoff `377.6` b):** Every byte starts at `0x00` (no per-slab `init_val(a)` needed!). Every Band-1 write lands inside $E_{12,\text{trunc}} \subset E_{12}$; every Band-2 `E3` interior write ($\|p_{3d} + x_c\| \le r_{\text{rem}} - \delta_q$) lands strictly inside $1.000 \cdot E_{12}$ by the triangle inequality; every Band-2 `E3` boundary-shell write ($r_{\text{rem}} - \delta_q < \|p_{3d} + x_c\| \le r_{\text{rem}} + \delta_q$, strictly $\le 2(\text{pad\_ov} - 1)$ of true hits for all $x > 0$!) is routed to `bnd_ptrs[]` and lands strictly inside the `1.045x`-guarded arena ($2\delta_q \le 0.0445$ even at $p = 2^{64.5}, Q = 12$).
  3. **Fused Clipped $E_{12}$ `scan_and_zero_ellipsoid_line_64b` + `zero_va_32x`:** Sweeps every $b_0$-chord of exact $E_{12}$ ($L_{0,E_{12}} = \frac{231\pi}{1024} \frac{R_b}{\sqrt{G_{00}}} = 185.17$ B, $V_{E_{12}}/V_{\text{reg}} = 1.5363$), detecting all `0x80` survivors and zeroing 100% of $E_{12}$ in ONE pass (`0.61075` exact $\to$ `0.65106` charged Ir/cell), followed immediately by `zero_va_32x` on 100% of `bnd_ptrs[]` (`0.11530` Ir/cell incl. `+5%` pad & `+0.50` Ir/bnd-hit emit-tail pad). Total: **`0.76635` Ir/cell** with **100.000% of written bytes restored to `0x00`** (`0` unzeroed bytes across tiles, verified live on a 6D $O_h$ arena in `verify_all.py`)!
- **Stage-4 Descent 2-Pass Resieving (`D2a` + `D2b`, Clipped 12D-Ball `scan_and_zero`):**
  The Descent Score Node holds both `score_f` and `score_g` byte arenas simultaneously with 64B-aligned innermost stride `stride_desc = (231 + 63) & ~63 = 256` B ($2 \cdot 256 \cdot 231^6 + 128\text{ MiB} = 2^{56.1105}$ B $\le 2^{56.12}$ B), zeroed once at boot in `chi_setup` and swept per node by clipped 12D-ball `scan_and_zero` (direct 12D chord sieving writes strictly inside $U_{\text{ball}}(R)$ with zero boundary overshoot; $\Delta_{\text{desc}} = 3.5$, $\text{score}_{\max} \le 165 < 256$). Dead `score_f` is overwritten in-place as `surv_flag[va]` for `D2b` (`resieve_check_32x`, `D2a+D2b = 18.01` Ir/hit, `2.0x` full `28.0M` Ir certified LLL).

---

## 3. Exact 64-Bit Per-Node Storage & Programmatically Asserted Upper Bounds

At $(B_f, B_g) = (64.5, 64.5)$, $\log_2 V = 88.123380$, $R_a = 481.868$, $R_b = 640.000$, the `1.045x`-guarded untruncated $E_{12}$ coordinate bounds under $G_{\mathcal{O}_h}$ ($\det = 184{,}832$) are $\max|a_k| \le [284, 265, 248, 189, 189, 189]$ (spans $[569, 531, 497, 379, 379, 379]$) and $\max|b_k| \le [377, 351, 329, 251, 251, 251]$ (sign-canonicalized $b_5 \ge 0$: spans $[755, 703, 659, 503, 503, 252]$, 64B-aligned `stride_b1 = 768` B). Every single declared per-node storage bound below is strictly upward-rounded and programmatically asserted inside `model_bn254_macro.py::compute_ledger()` (`all_below_63 = True` AND `all_le_declared_bounds = True`):

| Node Role | Exact Allocation Formula | Computed ($\log_2$ B) | Declared Upper Bound ($\log_2$ B) |
|---|---|---:|---:|
| Stage-1/2 Band-2 Emitter Node ($2^{29}$ nodes) | $2^{62} + 21{,}569{,}575{,}405{,}203 \cdot 16 + 2^{32}$ (both interior + boundary cursor tables) | `62.0001` | **`<= 62.01`** (`< 63`) |
| Stage-1/2 Physical Score Node ($N_{\text{phys}} = 2^{16}$ nodes) | $379 \cdot 768 \cdot 703 \cdot 659 \cdot 503^2 \cdot 252 + 128\text{ MiB} + 230\text{ KiB}$ (`isqrt_tab`) | `62.8986` | **`<= 62.91`** (`< 63`) |
| Stage-3 LA Owner Node (`bw = (384, 24)`) | Unmodified $M_{\text{sp}}$ ($4.8 N_c$, $W = 20.5$) + dense $S, B, W, Y$ (`12` SM cols) + BW buffers | `59.4733` | **`<= 59.48`** (`< 63`) |
| Stage-4 Descent Score Node (`max_R = 115`) | $2 \cdot 256 \cdot 231^6 + 128\text{ MiB}$ (64B-aligned; both `f` & `g` arenas; reuses `score_f` for `surv_flag`) | `56.1105` | **`<= 56.12`** (`< 63`) |
| Stage-4 Descent Emitter Node (`max_R = 115`) | $231^5 \cdot 8 + 4\text{ GiB}$ | `42.2599` | **`<= 42.27`** (`< 63`) |

- **Aggregate Storage & Advice:** Peak per-node RAM `<= 2^{62.91}` B (`< 2^{63}` B on every node across Stages 1–4); peak aggregate machine RAM across $2^{29}$ Emitter Nodes ($2^{91.0001}$ B holding all $2^{90.65}$ B of emitted Band-2 hit buffers) plus $2^{16}$ physical Score Nodes ($2^{78.8986}$ B) is $2^{91.0004}$ B **`<= 2^{91.02}` B** (`memory_log2_bytes <= 91.02`, `-7.4` bits below full-parallel materialization!); uncharged non-uniform advice `0` B. All $2^{29}$ Stage-1/2 dual `cursor[]` table resets ($2^{74.46}$ Ir) are explicitly charged in `misc`.
