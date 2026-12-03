# Scalar ARMv8.0-A (`-mgeneral-regs-only`) Kernel Architecture & Verification (v3)

All six performance-critical arithmetic and control-plane kernels are emitted as strict scalar ARMv8.0-A assembly targeting standard Linux AAPCS64 ([asm_core.py](asm_core.py) + [kernels.py](kernels.py)):
- **General-purpose scalar registers only:** Zero NEON/ASIMD (`v0..v31`, `q0..q31`, `d0..d31`, `s0..s31`) or floating-point instructions ([experiment.py](experiment.py) statically asserts every register operand belongs to `x0..x30, xzr, sp`). Standard Linux AAPCS64 caller-saved registers `x0..x18` (including `x18` as an ordinary GPR in `mul6x6`) are used freely, and all callee-saved registers `x19..x29` and `sp` are preserved and verified bit-exact by the NZCV emulator on every call.
- **Verification Scope Distinction:**
  1. **Container-verified (reproduced inside [experiment.py](experiment.py)):** Full instruction-by-instruction NZCV emulation of all 6 kernels on real BLS12-381 $G_T$ elements (matching reference Python `fp12_mul` / `ref_min_key` bit-exact), forced `slow_min` tie execution, 4 instruction-level negative-control mutants (dropped carries & corrupted constants), 192-bit `CAP_ABORT` across $2^{132}\cdot 20{,}000$ Ir (`16` Ir), `TRAIL_TIMEOUT`, direct ARM64 detection of `8-ring L=8`, `T0 L=16`, `T2 L=256`, and `T5 (P_5 = 2^{17}) L=16,385`, absolute worst-case `hex_step_glue_kernel` Ir (`486` Ir), worst-case `exp_update_kernel` Ir (`970` Ir), and an end-to-end emulated BLS12-381 lazy walk including real mid-block norm-13 materialization.
  2. **Local compiler audit (optional inside container if `clang` is present):** All 6 emitted `.s` files compile cleanly with `clang -O3 -arch arm64 -mgeneral-regs-only -Wall -Wextra -Werror -c` (`rc = 0`, zero warnings). If `clang` is not installed in a minimal Python runtime container, [experiment.py](experiment.py) reports `clang_available_in_container: false` accurately without failing.

---

## Kernel Inventory & Exact Instruction Counts

| Kernel | Fast / Typical Executed Ir | Worst-Case Executed Ir | Ledger Charge (Ir) | Function |
|---|---:|---:|---:|---|
| `root_key_kernel` | **2,377** | 2,673 (`slow_min`, prob $< 2^{-55}$) | 2,377 (exp) / 2,673 (wc) | Precompute `base[0], base[1]=pi^6(base[0])` + 12-key + folded min |
| `lazy_step_kernel` | **3,330** | 3,626 (`slow_min`, prob $< 2^{-55}$) | 3,330 (exp) / 3,626 (wc) | Norm-paired cyclotomic Winograd 9-mul + 2 `REDC6` + 3-limb H90 12-key |
| `flush_toom6_kernel` | **16,144** | **16,144** (constant-time) | **16,144** | 33-mul signed 13-limb Toom-6 + branchless $+2^{448}p$ fix + 12 `REDC7` |
| `cyclotomic_sqr_kernel` | **7,656** | **7,656** (constant-time) | **7,656** | 18-mul Granger–Scott cyclotomic squaring in $G_T$ |
| `hex_step_glue_kernel` | ~372.1 (walk avg) | **486** (`s_det=2^{35}` + 6-limb tie + flip) | **510** (+24 Ir headroom) | 192-bit meter, strict-$F_1$ 2-cycle, DP, trail timeout, 8-ring, 12-tier geometric ladder, hex rank |
| `exp_update_kernel` | ~660 (avg) | **970** (max $L_1=26$, all 12 nonzero, flip=1) | **1,060** (+90 Ir headroom) | Exact 4-limb $(a, b) \bmod r$ update + conditional $\pi^6$ negation |

---

## Key Arithmetic & Control-Plane Innovations

### 1. Zero-6-Limb Hilbert-90 + $(u + 1)/C_3$ 12-Key Engine (`root_key_kernel` & `lazy_step_kernel`)
On BLS12-381, $\gamma_1 = \xi^{(p-1)/6}$ satisfies $N_{\mathbb{F}_{p^2}/\mathbb{F}_p}(\gamma_1) = \zeta_6 \in \mathbb{F}_p$ where $(u + 1)\zeta_6 \equiv C_3 \pmod p$ (`X1 = -(u+1)` = 1 limb, `C3` = 3 limbs = 192 bits). Using Cornacchia's solution $A_0^2 + A_1^2 \equiv 16\zeta_6 \pmod p$ (`A0, A1` = 191 bits) and Hilbert's Theorem 90, $\theta_{\text{H90}} = 1 + \frac{A_0 + A_1 u}{4}\gamma_1^{-1}$ obeys
$$\theta_{\text{H90}}\gamma_1 = \frac{A_0 + A_1 u}{4}\overline{\theta_{\text{H90}}}.$$
Given $(A, B) = \theta_{\text{H90}} c_1(y) \cdot R_{\text{mont}} \bmod p$, all 12 Frobenius keys $K_j = 4(u+1)\operatorname{Re}(\theta_{\text{H90}} c_1(\pi^j(y))) \bmod p$ are computed using only 1-limb (`X1`), 3-limb (`C3`, `A0`, `A1`) multiplies and `REDC3` (zero 6-limb multiplies!). Final subtractions on intermediate $E$ and $D$ are skipped safely because $C_3 E < 0.56 \cdot 2^{192} p$ and $C_3 D < 0.976 \cdot 2^{192} p$ stay strictly within the 9-limb `REDC3` range. Folded pair-minimum comparison checks top limb `K[5]` first (`fast` path) and falls back to full 6-limb comparison (`slow_min`, `+296` Ir) only on a top-limb tie (probability $< 2^{-55}$).

### 2. Cyclotomic Norm-Paired Winograd Lazy Key (`lazy_step_kernel`: `3,330` Ir)
For $y_{\text{root}} \in G_T$, $(y_{\text{root}} \cdot M(\vec{h}))_1$ is bilinear in the 6 $\mathbb{F}_{p^2}$ coordinates of $y_{\text{root}}$ and the 6 coordinates of $M(\vec{h})$. Precomputing `base[0]` and `base[1] = Base(\pi^6(y_root))` once per block (`root_key_kernel`) and storing 7 $\mathbb{F}_{p^2}$ precombined Winograd words per entry (`672` B for shells $L = 1\dots 12$) computes $\theta_{\text{H90}} c_1(y_{\text{root}} M(\vec{h}))$ in just **9** 6×6 schoolbook multiplies + **2** `REDC6` reductions + the 12-key engine = **3,330 Ir**.

### 3. 33-Mul Signed 13-Limb Toom-6 Flush (`flush_toom6_kernel`: `16,144` Ir)
Evaluates $\mathbb{F}_{p^{12}} = \mathbb{F}_{p^2}[w]/(w^6 - \xi)$ at the 11 points $\{0, \pm 1, \pm u, \pm(1 \pm u), 2, \infty\}$ using Karatsuba over $\mathbb{F}_{p^2}$ (`3 * 11 = 33` 6×6 multiplies). Shell-13 entries store pre-scaled `(2^{64}/48000) \cdot B(w_j) \cdot R_{\text{mont}}` (`b0, b1, b0+b1`, `1,584` B/entry). Exact interpolation runs in signed 13-limb 2's complement (`832` bits): every intermediate satisfies $|c| \le 2^{781} \ll 2^{828.7} = 2^{448} p < 2^{831}$ (`50` bits signed headroom), followed by branchless conditional $+2^{448}p$ sign-fix (`ASR + AND + ADDS/ADCS`) and 12 in-register 7-step Montgomery `REDC7` reductions. Constant-time **16,144 Ir**.

### 4. Granger–Scott Cyclotomic Squaring (`cyclotomic_sqr_kernel`: `7,656` Ir)
Squares $y \in G_T$ via three $\mathbb{F}_{p^4}$ squarings (`18` 6×6 multiplies + `12` `REDC6` + additions). Constant-time **7,656 Ir**.

### 5. Upgraded v3 Control Plane (`hex_step_glue_kernel`: `<= 486` Ir, charged `510` Ir)
State struct (`528` bytes, 9 L1 cache lines):
- **192-bit pointwise scalar instruction meter** (`offsets 360..407`): adds `x3` (`step_ir_charge`) to `(ir_0, ir_1, ir_2)` on EVERY call (including rolled-back probes!) and immediately returns `CAP_ABORT` (`64`, `16` Ir) if $\ge (\text{cap}_0, \text{cap}_1, \text{cap}_2) = W_{\text{cap\_ir}} - 100{,}000$. Zero overflow up to $2^{192}$ Ir $\gg 2^{146.3}$ Ir.
- **Strict-$F_1$ 2-cycle check** (`was_redir` at offset `344`): checks `j_canon - prev_j == 6 mod 12` and `r_sel == prev_r_sel` only when `was_redir == 0`. On `K_prev < K_cur`, returns `ROLLBACK_2C` (`8`) before modifying ring/checkpoints/hex state; on `K_cur < K_prev`, redirects immediately to `(r_sel + 1) % 3` and sets `was_redir = 1`.
- **DP predicate** (`bit 0 = 1`: `K0 == 0` and bottom 43 bits of `K1 == 0`) & **128-bit Van Oorschot–Wiener trail timeout** (`offsets 408..431`, `T_trail = 24 * 2^{107}`, `bit 7 = 128`).
- **8-entry ring buffer (`L <= 8`)** (`offsets 240..303`, `ring_idx` at `232`, `bit 1 = 2`): compares `K0` against all 8 recent canonical keys on every step (cold path verifies all 6 limbs `K[1..5]`), catching every $L \le 8$ cycle of $F_1$ with 0 lag.
- **12-tier geometric overwrite-every-$P_k$ + EVERY-STEP compare ladder (`1 <= L <= 2^{35}`)** (`offsets 432..527`, `s_det` at `224`, `bit 4 = 16`): checkpoints with periods
  $$P_k \in \{2^4, 2^6, 2^8, 2^{11}, 2^{14}, 2^{17}, 2^{20}, 2^{23}, 2^{26}, 2^{29}, 2^{32}, 2^{35}\}$$
  (adjacent ratio $\le 8\times \implies$ worst-case detect + 1-rev overhead $\le P_k + 2L \le 10L$ for every $L \in [9, 2^{35}]$!). Every step compares `K0` against all 12 checkpoints; nested `TST + B_NE` overwrite checks stop at Tier 0 on 15/16 steps.
- **Hexagonal update & bijective $\pi^6$-quotient ranking** (`out_rank` at `304`, `out_flip` at `312`, `out_flags` at `320`, `out_r_sel` at `328`, `out_j_canon` at `336`). Absolute worst-case executed count (measured at `s_det = 2^{35}` overwriting all 12 tiers + 6-limb tie redirect + all 6 hexagons nonzero with `flip = 1`): **`486` Ir** (charged at **`510` Ir**).

### 6. Direct 4-Limb Exponent Tracking (`exp_update_kernel`: `<= 970` Ir, charged `1,060` Ir)
Accumulates exact 4-limb $(a, b) \bmod r$ from the 12 signed coordinates of $\vec{h}$ (worst-case $L_1 = 26$, all 12 nonzero, `flip = 1`: **`970` Ir**, charged at **`1,060` Ir**).
