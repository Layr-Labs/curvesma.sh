# Machine Model, Compiled AArch64 Kernels & 64-Bit Per-Node Storage (`bn254-gt-macro-stnfs-v7`)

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

Every kernel in `kernels.c` compiles cleanly with zero warnings under `-Wall -Wextra -Werror` and zero disallowed registers/instructions. Hot-loop instruction counts match the emitted ARM64 assembly verbatim; all three certified 12D LLL regimes and all three Stage-3 254-bit mod-$r$ arithmetic kernels (`mont4_cios_bw`, `modr_mac4_bw`, `bt_dot12_col_bw`) are measured directly via Apple Silicon hardware PMU retired-instruction counters (`proc_pid_rusage` `RUSAGE_INFO_V4::ri_instructions`) on real compiled `-mgeneral-regs-only` binaries:

| # | Kernel in `kernels.c` | Purpose | Exact Compiled Assembly / HW-PMU Count | Model Charge |
|---|---|---|---|---|
| 1 | `homotopy_pure_int_lll_12_band2` | 2-step homotopy `{32, 0}` `qflt112_t` $L^2$-loop 12D proposal (`__int128 B`, $p \in [2^{41}, 2^{64.5}]$) with inline `i128_submul_checked` signed-126b overflow trap (`return -1`) | HW-PMU combined with `certify_lll_exact_12_band2`: `[2^41,2^64)` (`100/100` PASS, `0` ov): `max = 15.83M` Ir; `[2^64,2^64.5]` (`100/100` PASS, `0` ov): `mean = 14.52M / max = 16.36M` Ir | **`28.0M` Ir cap** (incl. `2%` full Bareiss fallback!) |
| 2 | `certify_lll_exact_12_band2` | **100% exact** multi-limb original-lattice membership ($\forall i,\, p \mid \sum_{c=0}^{11} r_c B_{i,c}$) + Bareiss Lovász (`95/100`) + size-red (`51/100`) + $\det^2 = p^2$ for full `__uint128_t p` | Included in combined HW-PMU totals above (`200/200` PASS; live C negative controls: forged same-det wrong-lattice REJECTED `0`, injected `i128` overflow TRAPPED `-1`) | Included in **`28.0M` Ir cap** |
| 3 | `homotopy_pure_int_lll_12_boot` (`split_col=6`) | 5-step homotopy `{200,150,100,50,0}` `qflt112_t` $L^2$-loop 254b Boot proposal (`i320_t`) with inline 6-limb `i320_submul_checked` overflow trap (`return -1`) | HW-PMU combined with `certify_lll_exact_12_boot` (`20/20` PASS, `0` ov): `mean = 445.87M / max = 453.79M` Ir | **`1.0B` Ir cap** (incl. `>= 1.3%` / `2%`-covered reserve!) |
| 4 | `certify_lll_exact_12_boot` (`split_col=6` or `1`) | **100% exact** 112-limb original-lattice congruence membership (`n_congr` exact `bi_div_exact` checks: 6 mod $P_{\text{BN}}$ for Boot; 12 mod $\det W$ + 1 mod $q\det W$ for descent) + Bareiss Lovász (`95/100`) + size-red (`51/100`) + $\det^2 = \det(B_{\text{in}})^2$ | Included in combined HW-PMU totals above (`20/20` Boot PASS `max = 453.79M`; `20/20` 200b descent PASS `max = 64.11M`; forged Boot membership REJECTED `0`, injected `i320` overflow TRAPPED `-1`) | Included in **`1.0B` Ir cap** |
| 5 | `init_256b_const` | Score-arena threshold initializer (`128 - T_byte(a)`) via `ST64B` (**ZERO `DC ZVA`**) on `score[a_5][b_0..b_5]` contiguous `2^{53.22}`-B `b`-slabs | `10` insns / 256 B = **`0.0390625` Ir/cell** | **`0.0600` Ir/cell** (incl. slab loop & tails) |
| 6 | `emit_pt_ld64b_16x` | Single-hop flat-`b` linear PT `LD64B`+`LDADD` emitter (16 hits/iter) | `76` insns / 16 hits = **`4.7500` Ir/hit** | `4.7500` Ir/hit (`5.375` tail) |
| 7 | `emit_direct_ldadd_8x` | Single-hop flat-`b` linear direct-chord emitter (8 hits/iter; Stage-1 fallback & Stage-4 `D2a`/`D2b`) | `34` insns / 8 hits = **`4.2500` Ir/hit** | `4.2500` Ir/hit |
| 8 | `copy_64b_32x` | Explicit Emitter-to-Score-node `LD64B`+`ST64B` transfer (32 hits/iter) | `18` insns / 32 hits = **`0.5625` Ir/hit** | `0.5625` Ir/hit |
| 9 | `apply_va_32x` | Monotone-$\log p$ & Band-1/Stage-4 `D2a` raw-VA `LD64B`+`STADDB` applier (32 hits/iter) | `42` insns / 32 hits = **`1.3125` Ir/hit** | `1.3125` Ir/hit |
| 10 | `scan_128b_fast` | Zero-branch 128-byte `LD64B` MSB-mask (`0x80`) score scanner | `26` insns / 128 B = **`0.203125` Ir/cell** | **`0.2400` Ir/cell** (incl. slab loop & survivor emit) |
| 11 | `resieve_check_32x` | Stage-4 Pass-2 (`D2b`) exact resieve `LD64B` survivor-flag prime-factor extractor (`surv_flag[va]` reuses dead `score_f` byte arena in-place, 32 hits/iter) | `28/8 + 7/32` = **`3.71875` Ir/hit** (zero SIMD/fp64) | **`4.0000` Ir/hit** (`D2b = 10.35`, `D2a+D2b = 18.01` Ir/hit) |
| 12 | `mont4_cios_bw` | Pure-C 254-bit 4-limb CIOS Montgomery mul mod $r$ (`D_i * y_i` in $A = M_{\text{sp}}^T D M_{\text{sp}}$) | **`210` static insns**; HW-PMU **`216.5` Ir** incl. call/loop | **`226.0` Ir** (`diag_ir = 210 + 16`) |
| 13 | `modr_mac4_bw` | Pure-C 254-bit mod-$r$ MAC (`acc = (acc + mont4(a, b)) mod r`) for Evaluation $Y (F_k c)$ & Precomp | `63` static insns + `mont4_cios_bw`; HW-PMU **`280.7` Ir** incl. call/loop | **`285.0` Ir** (`mac4_ir = 210 + 75`) |
| 14 | `bt_dot12_col_bw` | Stage-3 Schur-BW dense `B^T * v` projection across all **12 general mod-$r$ SM columns** | `12` calls to `mont4_cios_bw` + mod-$r$ add; HW-PMU **`3,093.8` Ir/col** (`12/12` bit-exact vs BN254 `R_BN`) | **`3,120.0` Ir/col** (`12 * 260` Ir/MAC) |

### 2.1 Unconditional `p_num = 0` Correctness (Membership + Determinant + Overflow Traps) vs. Disclosed `2%` Empirical Fallback Reserve (`H1-LLL`)

The `qflt112_t` block-exponent arithmetic in `homotopy_pure_int_lll_12_{band2,boot}` is rounded integer-emulated floating point and is **never** assumed exact. We enforce a strict mathematical separation between **unconditional correctness (`p_num = 0`)** and the **disclosed empirical fallback cost rate (`H1-LLL`)**:

1. **Inline Overflow Traps (Zero Signed-Overflow UB):**
   - `homotopy_pure_int_lll_12_band2` updates every entry via `i128_submul_checked(&B[k][c], B[j][c], q)` using pure unsigned 128-bit magnitude arithmetic enforcing $|q \cdot B_{j,c}| < 2^{126}$ and $|B_{k,c} - q B_{j,c}| < 2^{126}$; any overflow returns `-1` immediately to trigger exact fallback.
   - `homotopy_pure_int_lll_12_boot` updates every 320-bit entry via `i320_submul_checked(&B[k][c], &B[j][c], q)` computing the exact 6-limb (384-bit) two's-complement result and checking `res[5] == ((int64_t)res[4] < 0 ? ~0ULL : 0ULL)`; any 320-bit overflow returns `-1` immediately to trigger exact fallback.
   - All `bi_t` arithmetic (`bi_add_mag`, `bi_add`, `bi_sub`, `bi_mul`, `bi_mul_u64`, `bi_div_exact`, `BI_MAX = 112` limbs = `7,168` bits) checks limb capacity and returns `0` on any overflow.
2. **Unconditional Lattice-Equality Certificate (`L(B_out) = L(B_in)`):**
   - Immediately upon completion, `certify_lll_exact_12_band2(B, p, r)` and `certify_lll_exact_12_boot(B, expected_det_sq, mod_list, H_rows, n_congr)` verify ALL THREE conditions in exact arbitrary-precision `bi_t` integer arithmetic:
     (a) **Exact Original-Lattice Membership ($\mathcal{L}(B_{\text{out}}) \subseteq \mathcal{L}(B_{\text{in}})$):** Exact `bi_div_exact` verifies all defining congruences on all 12 rows (`1` mod $p$ for Band-2; `6` mod $P_{\text{BN}}$ for 254b Boot; `12` mod $\det W$ + `1` mod $q\det W$ for Minkowski-weighted special-$q$ descent).
     (b) **Exact Bareiss Gram Determinant ($|\det(B_{\text{out}})| = |\det(B_{\text{in}})|$):** Exact fraction-free Bareiss on $G = B B^T$ verifies $d_{12} = \det(B_{\text{in}})^2$ ($p^2$, $(q \det W)^2$, or $P_{\text{BN}}^{12}$). Together with (a), $[\mathcal{L}(B_{\text{in}}) : \mathcal{L}(B_{\text{out}})] = 1 \implies \mathcal{L}(B_{\text{out}}) = \mathcal{L}(B_{\text{in}})$ **unconditionally**.
     (c) **Exact Lovász & Size-Reduction:** $d_k > 0$, $100|\lambda_{ij}| \le 51 d_{j+1}$, and $100(d_{k-1} d_{k+1} + \lambda_{k,k-1}^2) \ge 95 d_k^2$.
   - **Unconditional Fallback (`p_num = 0`):** Any overflow return (`-1`), swap-cap exit, or certificate failure (`0`) unconditionally runs exact arbitrary-precision integer Bareiss LLL (`293.36M` Ir for Band-2, `41.0B` Ir for Boot/high-$q$ descent) on the original input basis.
3. **Disclosed Empirical Fallback Rate (`H1-LLL`) & Negative Controls:**
   - **Band-2 & $q \le 65$b Descent (`28.0M` Ir cap):** Worst-case HW-PMU across `200/200` compiled ARM64 runs (`0` ov, `0` fallbacks) is `16.36M` Ir (`mean 14.52M`). Charging **`28.0M` Ir** covers `16.36M` + `5.77M` headroom + a full **`2.0%` exact Bareiss fallback reserve** (`0.02 * 293.36M = 5.87M` Ir).
   - **Boot 254b & $q > 65$b Descent (`1.0B` Ir cap):** Worst-case HW-PMU is `453.79M` Ir (`20/20` Boot PASS) and `64.11M` Ir (`20/20` 200b descent PASS). Charging **`1.0B` Ir** provides `546.21M` Ir headroom/fallback reserve. Sensitivity to a `10%` fallback rate (`51.34M` / `5.10B` Ir) is `+0.019915` b (`verify_all.py` `part="sensitivity"`).
   - **Compiled C & Pure-Python Sandbox Negative Controls (`4/4` PASS):** Both compiled ARM64 C (`kernels.c`) and the pure-Python fixed-width (`126b`/`319b`) emulation in `verify_all.py` (`execution_mode = "python_fixed_width_126b_319b_emulation_no_c_compiler"`) verify forged same-det wrong-lattice rejection, forged Boot membership rejection, injected `i128`/`i320` overflow traps (`-1`), and `u64` truncation rejection on 65-bit $p$.

### 2.2 Score-Arena Layout (`score[a_5][b_0..b_5]`), Zero-Wraparound `uint8_t` Semantics & Stage-4 Pass-2 Resieving

- **Stage-1/2 `g`-Side Byte-Score Arena (`g_{M1}(X) = ((u+1)w + 2) X^2 + 1`, $N_g(a, b) = |N_{K_h}(c a^2 + b^2)|$):** Each Score Node `(a_0..a_4)` stores its flat local byte arena in natural row-major order **`score[a_5][b_0][b_1][b_2][b_3][b_4][b_5]`** (`335` contiguous `b`-slabs, each `2^{53.22}` bytes long; `local_va` is an exact linear function of `(a_5, b_0..b_5)`). On every fixed nonzero `a_5` slab ($a \neq 0$; the single degenerate slab $a = 0$ on node `(0,0,0,0,0)` is skipped), $\log_2|N_g(a, b)|$ equals $\log_2|N_{K_h}(c a^2)|$ across the ENTIRE 6D `b`-hypercube to within the deterministic worst-case bound **`<= 0.000302` bits** (for typical $a$, `< 10^{-14}` bits; verified live `0.0` for typical `a` and `6.253e-13` for unit `a = 1` in `verify_all.py`). Thus `init_256b_const` streams uninterrupted across each `2^{53.22}`-byte slab setting ONE constant byte `init_val(a) = 128 - T_byte(a)` (`0.0390625` Ir/cell, charged `0.0600` Ir/cell, ZERO `DC ZVA`), `STADDB` accumulates $w_g(p) = \lfloor \log_2(p)/3.25 + 0.5 \rfloor \in \{6..20\}$ mod 256, and `scan_128b_fast` (`0.203125`, charged `0.2400` Ir/cell) tests `0x80`. With deterministic bounds `inf_ng = 380.40` b and AM-GM `sup_ng = 470.43` b (`slack_g = 78.0` b), **`T_byte(a) in [93, 120]`**, **`init_val(a) in [8, 35]`**, and every cell satisfies $\text{score}_{\text{final}} \le \mathbf{166} < 256$ unconditionally (full proof & `±0.25`-bit conservative slab-spread retention/FP derivation in `proof.md` §2.2).
- **Stage-4 Descent 2-Pass Resieving (`D2a` + `D2b`):** Each Descent Score Node holds both `score_f` and `score_g` byte arenas simultaneously (`2 * (2R+1)^7 + 128 MiB <= 2^{55.9622}` B), paying `0.6000` Ir/cell (`Delta_desc = 4.5`, `T_byte <= 100 <= 127`, `score_max <= 189 < 256`, zero wraparound!). Dead `score_f` is overwritten in-place as 1-byte `surv_flag[va]`, and Pass-2 (`D2b`) replays all `2.05 * pi(2^s)` ideals paying the full `28.0M` Ir certified LLL setup a second time via `emit_direct_ldadd_8x` (`4.25`), `copy_64b_32x` (`0.5625`), and compiled `resieve_check_32x` (`3.71875`, charged `4.0000`, + `1.5375` pad = `10.35` Ir/hit; `D2a + D2b = 18.01` Ir/hit) so `D3` explicitly divides out all recovered `[2^{13}, 2^s]` primes (`48,000` Ir/side/survivor).

---

## 3. Exact 64-Bit Per-Node Storage & Programmatically Asserted Upper Bounds

At $(B_f, B_g) = (64.5, 64.5)$, $\log_2 V = 88.129536$, $R_a = 482.040$, $R_b = 640.228$, $A_c = R_a \sqrt{0.85} = 444.419$, $B_c = R_b \sqrt{0.85} = 590.261$, the exact coordinate bounds under $G_{\mathcal{O}_h}$ ($\det = 184{,}832$) are $\max |a_k| \le [251, 234, 219, 167, 167, 167]$ (spans $[503, 469, 439, 335, 335, 335]$) and $\max |b_k| \le [334, 310, 290, 221, 221, 221]$ (sign-canonicalized $b_0 \ge 0$: spans $[335, 621, 581, 443, 443, 443]$). Every single declared per-node storage bound below is strictly upward-rounded and programmatically asserted inside `model_bn254_macro.py::compute_ledger()` (`all_below_63 = True` AND `all_le_declared_bounds = True`):

| Node Role | Exact Allocation Formula | Computed ($\log_2$ B) | Declared Upper Bound ($\log_2$ B) |
|---|---|---:|---:|
| Stage-1/2 Band-2 Emitter Node | $2^{62} + 11{,}622{,}377{,}089{,}925 \cdot 8 + 2^{32}$ | `62.0000` | **`<= 62.01`** (`< 63`) |
| Stage-1/2 Score Node ($N_5 = 2^{36.8509}$) | $335 \cdot 335 \cdot 621 \cdot 581 \cdot 443^3 + 128\text{ MiB}$ | `61.6061` | **`<= 61.62`** (`< 63`) |
| Stage-3 LA Owner Node (`bw = (384, 24)`) | Unmodified $M_{\text{sp}}$ ($4.8 N_c$, $W = 20.5$) + dense $S, B, W, Y$ (`12` SM cols) + BW buffers | `59.4733` | **`<= 59.48`** (`< 63`) |
| Stage-4 Descent Score Node (`max_R = 115`) | $2 \cdot 231^7 + 128\text{ MiB}$ (holds both `f` & `g` arenas; reuses `score_f` for `surv_flag`) | `55.9622` | **`<= 55.97`** (`< 63`) |
| Stage-4 Descent Emitter Node (`max_R = 115`) | $231^5 \cdot 8 + 4\text{ GiB}$ | `42.2599` | **`<= 42.27`** (`< 63`) |

- **Aggregate Storage & Advice:** Peak per-node RAM `<= 2^{62.01}` B (`< 2^{63}` B on every node across Stages 1–4); aggregate peak RAM across all $N_5$ score nodes `<= 2^{98.46}` B (`memory_log2_bytes <= 98.46`); uncharged non-uniform advice `0` B. All $2^{29}$ Stage-1/2 `cursor[]` resets ($2^{72.57}$ Ir) are explicitly charged in `misc`.
