# Scalar ARMv8.0-A Kernel Specification & Instruction Audit (`-mgeneral-regs-only`)

All six kernels in [`kernels.py`](kernels.py) (built on [`asm_core.py`](asm_core.py)) target strict scalar 64-bit ARMv8.0-A (`-mgeneral-regs-only`, zero NEON/SVE/SIMD, zero crypto extensions, zero x18 usage for macOS/AAPCS64 safety, 16-byte aligned `sp`, all callee-saved registers `x19..x28` preserved). Every kernel is:
1. Emitted programmatically by `kernels.py` into a structured IR and GAS assembly (`to_gas()`).
2. Executed instruction-by-instruction in the strict NZCV/64-bit emulator (`emulate()`) on real BLS12-381 $G_T$ elements and checked bit-for-bit against exact Python big-integer arithmetic.
3. Verified with `clang -O3 -arch arm64 -mgeneral-regs-only -Wall -Wextra -Werror -c` (`rc = 0`, zero warnings).
4. Tested against four negative-control mutants in `experiment.py` (dropped carry `ADCS -> ADD`, inverted `CSEL HS -> LO`, clobbered callee-saved `x19`, and unaligned stack restore), all four of which fail as required.

## 1. Exact Verified Instruction Counts

| Kernel | Static Ir | Executed Ir (Fast / Typical) | Worst-Case / Fallback Ir | Clang `-Werror` |
|---|---:|---:|---:|---|
| `root_key_kernel` | 2,790 | **2,377** | 2,673 (`slow_min`, prob $< 2^{-55}$) | `rc=0` |
| `lazy_step_kernel` | 3,743 | **3,330** | 3,626 (`slow_min`, prob $< 2^{-55}$) | `rc=0` |
| `flush_toom6_kernel` | 16,144 | **16,144** (constant-time) | 16,144 | `rc=0` |
| `cyclotomic_sqr_kernel` | 7,656 | **7,656** (constant-time) | 7,656 | `rc=0` |
| `hex_step_glue_kernel` | 210 | 279.5 avg | **326** (ledger charges **350** incl. outer dispatch) | `rc=0` |
| `exp_update_kernel` | 88 | ~660 avg | **970** (at max $L_1=26$, all 12 coords nonzero, `flip=1`; ledger charges **1,060**) | `rc=0` |

Fixed cost-model normalization: $C = 20{,}000$ scalar AArch64 instruction equivalents per dense $\mathbb{F}_{p^{12}}$ multiplication unit.

---

## 2. Shared Data Representations & Constants Layout

- **Prime field $\mathbb{F}_p$:** $p < 2^{380.70} < 2^{384}/9.84$, stored as 6 little-endian 64-bit limbs (`48` bytes) in Montgomery form $a_m = a \cdot R_{\text{mont}} \bmod p$ with $R_{\text{mont}} = 2^{384} \bmod p$ and $p_{\text{inv}} = -p^{-1} \bmod 2^{64} = \text{0x89f3fffcfffcfffd}$.
- **Tower:** $\mathbb{F}_{p^2} = \mathbb{F}_p[u]/(u^2 + 1)$ (`96` bytes: `re` at `+0`, `im` at `+48`), $\xi = 1 + u$, $\mathbb{F}_{p^{12}} = \mathbb{F}_{p^2}[w]/(w^6 - \xi)$ (`576` bytes: $y_0, \dots, y_5$).
  - Isomorphism to `target-profile.json` flat basis $\mathbb{F}_p[w]/(w^{12} - 2w^6 + 2)$ where $u \mapsto w^6 - 1$: $c_i = (y_{i,\text{re}} - y_{i,\text{im}}) \bmod p$, $c_{i+6} = y_{i,\text{im}} \bmod p$ for $0 \le i < 6$.
- **Constants block (`consts_ptr`, `488` bytes):**
  - `+0..47`: $p$ (6 limbs)
  - `+48..95`: $2p$ (6 limbs)
  - `+96..191`: $12 p^2$ (12 limbs)
  - `+192`: $p_{\text{inv}}$ (1 limb)
  - `+200`: $X_1 = -(u_{\text{BLS}} + 1) = \text{0xd20100000000ffff}$ (1 limb)
  - `+208..231`: $C_3 = -u_{\text{BLS}}^3 + u_{\text{BLS}}^2 + u_{\text{BLS}}$ (3 limbs, 192 bits)
  - `+232..255`: $A_{0,\text{H90}} = \text{0x4d7e5826ee540414482401c6e21bea1bd0e39c337c08c327}$ (3 limbs, 191 bits)
  - `+256..279`: $A_{1,\text{H90}} = \text{0x762d7bf6d43a9ec5fabd5fed89bde724c71825d73806e340}$ (3 limbs, 191 bits)
  - `+280`: $p_5 - 1$, `+288`: $\lfloor p_5 / 2 \rfloor$
  - `+296..391`: 12-entry `code -> j` table `[6, 0, 2, 8, 4, 10, 7, 1, 3, 9, 5, 11]`
  - `+392..487`: $\theta_{\text{H90}} \cdot R_{\text{mont}} \bmod p$ (2 $\times$ 6 limbs)

---

## 3. Core Primitives & Exact Overflow Proofs

### 3.1 In-Register 6xN Multiplication, Fused-Carry MACC, and $k$-Step REDC
- **`emit_mul6xN_reg`:** Unreduced $6 \times N$ multiply in `acc[0..5+N]` using only 1 temporary register `t0`: $N=1$: 18 Ir; $N=3$: 68 Ir; $N=6$: 143 Ir.
- **`emit_macc6xN_reg`:** Fused-carry $6 \times N$ multiply-accumulate into `acc[0..5+N]` (159 Ir for $N=6$, 78 Ir for $N=3$). On each row $i \in \{1, \dots, N-2\}$, `acc[i+6] + c_hi + carry_low <= (2^64 - 1) + 2 + 1 = 2^64 + 2 < 2 \cdot 2^64`, so the single carry `t1` is strictly in $\{0, 1\}$, and `ADC c_hi, t1, xzr` keeps `c_hi` in $\{0, 1, 2\}$.
- **`emit_redc_k_reg`:** In-register $k$-step Montgomery REDC ($k \in \{3, 6, 7\}$) with $c_{\text{hi}} = 0$ specialized on $i = 0$ and optional `zero_from` specialization when upper accumulator limbs are statically zero.

### 3.2 `lazy_step_kernel` (3,330 Ir fast path, 672 B table entry)
For $y \in G_T$ (satisfying the cyclotomic identity $2 y_0 y_3 - y_1 y_2 - \xi y_4 y_5 = -y_3$) and any multiplier $\Pi \in G_T$, let $\gamma = (\Pi_1, \Pi_0, \xi \Pi_5, \xi \Pi_4, \xi \Pi_3, \xi \Pi_2)$ and $g_k = \theta_{\text{H90}} \gamma_k \in \mathbb{F}_{p^2}$. Then:
$$\theta_{\text{H90}} \cdot c_1(y \cdot \Pi) = (-2 y_0 + g_3)(-\tfrac{1}{2} g_0 + y_3) + (y_1 + g_2)(g_1 + y_2) + (\xi y_4 + g_5)(\xi^{-1} g_4 + y_5) - y_3 + T(\Pi),$$
where $T(\Pi) = \frac{1}{2} g_3 g_0 - g_2 g_1 - \xi^{-1} g_5 g_4$.
- **Table entry layout (`672` bytes):** 7 canonical Montgomery $\mathbb{F}_{p^2}$ elements $(g_3, -g_0/2, g_2, g_1, g_5, \xi^{-1} g_4, T(\Pi))$.
- **Root base layout (`1,152` bytes = `2 x 576` B):** `base[0]` holds $(-2y_0, y_1, y_2, y_3, \xi y_4, y_5)$ and `base[1]` holds $\pi^6(\text{base}[0]) = (-2y_0, -y_1, y_2, -y_3, \xi y_4, -y_5)$ (both built once per block by `root_key_kernel`). Selecting `base[flip]` evaluates $\pi^6(y) \cdot \pi^6(\Pi) = \pi^6(y \cdot \Pi)$ with zero Frobenius work!
- **Exact limb & REDC6 overflow proof:**
  - Each sum $X_{\text{re}}, X_{\text{im}}, Y_{\text{re}}, Y_{\text{im}} \in [0, 2p)$.
  - Pass 1 (`acc_m0`): $\sum_{i=0}^2 X_{\text{re},i} Y_{\text{re},i} < 12 p^2 < 0.124 \cdot 2^{768}$.
  - Pass 2 (`acc_m1`): $\sum_{i=0}^2 X_{\text{im},i} Y_{\text{im},i} < 12 p^2 < 0.124 \cdot 2^{768}$.
  - Pass 3 (`acc_m2`): $X_s, Y_s < 4p \implies \sum_{i=0}^2 X_{s,i} Y_{s,i} < 48 p^2 < 0.496 \cdot 2^{768}$ (strictly $< 2^{768}$, 1 full bit headroom!).
  - `acc_im = acc_m2 - acc_m0 - acc_m1` $\in [0, 24 p^2) \subset [0, 2.44 \cdot 2^{384} p) \implies$ after 6 REDC steps, result $< 3.44 p < 4p$; `extra_sub_2p=True` + `sub_p` lands strictly in $[0, p)$.
  - `acc_re = acc_m0 + 12 p^2 - acc_m1` $\in (0, 24 p^2) \implies$ after 6 REDC steps, result $< 3.44 p < 4p$; `extra_sub_2p=True` + `sub_p` lands strictly in $[0, p)$.

### 3.3 3-Limb Hilbert-90 + $(u_{\text{BLS}}+1)/C_3$ 12-Key Engine & Folded Min
Given canonical $(A, B) = (\operatorname{Re}(\theta c_1), \operatorname{Im}(\theta c_1)) \cdot R_{\text{mont}} \bmod p$:
- Using $(u_{\text{BLS}} + 1)\zeta_6 \equiv C_3 \pmod p$ (`X1` = 1 limb, `C3` = 3 limbs) and $A_{0,\text{H90}}^2 + A_{1,\text{H90}}^2 \equiv 16 \zeta_6 \pmod p$ (`A0_H90`, `A1_H90` = 3 limbs, 191 bits), with $\theta_{\text{H90}} \gamma_1 = \frac{A_0 + A_1 u}{4} \overline{\theta_{\text{H90}}}$:
  1. $E = (4A) \cdot 2^{-192} \bmod p$ (`REDC3`, `skip_final_sub=True`): since $4A < 4p$, raw output $E < p + 3p/2^{192}$.
  2. $K_6 = (X_1 E) \cdot 2^{-192} \bmod p$ (`mul6x1` + `REDC3`, exact in $[0, p)$).
  3. $K_2 = (C_3 E) \cdot 2^{-192} \bmod p$: since $C_3 < 0.553 \cdot 2^{192}$, $C_3 E < 0.56 \cdot 2^{192} p \implies$ `REDC3` exact in $[0, p)$!
  4. $K_4 = (K_2 + K_6) \bmod p$.
  5. $D = (A_0 A + A_1 B) \cdot 2^{-192} \bmod p$ (`mul6x3` + `macc6x3` + `REDC3`, `skip_final_sub=True`): since $A_0 + A_1 < 0.765 \cdot 2^{192}$, raw output $D < 1.765 p$.
  6. $K_7 = (X_1 D) \cdot 2^{-192} \bmod p$ (`mul6x1` + `REDC3`, exact in $[0, p)$).
  7. $K_3 = (C_3 D) \cdot 2^{-192} \bmod p$: since $C_3 D < 0.553 \cdot 1.765 \cdot 2^{192} p = 0.976 \cdot 2^{192} p < 2^{192} p \implies$ `REDC3` exact in $[0, p)$!
  8. $K_5 = (K_3 + K_7) \bmod p$.
- **Exactness:** Since $R_{\text{mont}} \cdot 2^{-384} \equiv 1 \pmod p$, the 12 values $\{\pm K_6, \pm K_2, \pm K_4, \pm K_7, \pm K_3, \pm K_5\} \bmod p$ equal $4(u_{\text{BLS}}+1)\operatorname{Re}(\theta_{\text{H90}} \pi^j(c_1)) \bmod p$ for $j = 0, \dots, 11$ with **zero** full 6-limb multiplications!
- **Folded top-limb 12-way minimum:** For each slot $s \in \{0..5\}$, checks top limb $x_5 \notin \{0, \lfloor p_5/2 \rfloor\}$ and folds $\{x_5, p_5 - 1 - x_5\}$, tracking `best_m` and `second_m`. If `second_m - best_m >= 2`, the winning 381-bit residue is **uniquely determined** (since lower 320 bits can contribute at most 1 borrow into limb 5). Otherwise (prob $< 2^{-55}$), falls back to an exact full 6-limb scan (`slow_min`), verified explicitly in `experiment.py` on the all-zero tie case $y = 1$.

### 3.4 `flush_toom6_kernel` (16,144 Ir constant-time, 1,584 B table entry)
Computes $y_{\text{out}} = y \cdot \Pi \in \mathbb{F}_{p^{12}}$ in Montgomery form using 11-point Toom-6 evaluation over $\mathbb{F}_{p^2}$ at $\{0, \pm 1, \pm u, \pm(1+u), \pm(1-u), 2, \infty\}$:
- **Pre-expanded entry (`1,584` bytes):** 11 $\times$ 3 6-limb values `(b_re, b_im, b_re + b_im)` where $B_{\text{scaled}}(w_j) = (2^{64}/48000) \cdot B(w_j) \cdot R_{\text{mont}} \bmod p$ (`b_re, b_im < p`, `b_re + b_im < 2p`).
- **Phase 1:** Evaluates $A(w_j) \bmod p$ for $j = 1..9$ ($A(0) = y_0$, $A(\infty) = y_5$ read directly from `y_ptr`).
- **Phase 2:** 11 Karatsuba $\mathbb{F}_{p^2}$ products = **33** in-register $6 \times 6$ $\mathbb{F}_p$ multiplies, producing 11 signed 13-limb two's-complement $\mathbb{F}_{p^2}$ values $P_0, \dots, P_{10}$ (832-bit signed integers).
- **Phase 3 (Exact Signed 13-Limb Factored Reconstruction):** Division-free Vandermonde inversion using in-register `mul13x1` (`*80, *40, *20, *60, *300, *600`), fused butterflies, and $\mathbb{F}_{p^{12}}$ reduction mod $w^6 - \xi$ (scaling by 600 on only the 5 needed $\mathbb{F}_{p^2}$ components).
  - **Exact signed overflow proof:** Every intermediate and final 48,000-scaled coefficient satisfies $|c| \le 2^{781} \ll 2^{828.7} = 2^{448} p < 2^{831}$, giving **50 bits of signed two's-complement headroom**.
- **Phase 4 (Branchless Sign-Fix + 12x In-Register `REDC7`):** Extracts sign mask `m = -(rX[12] >> 63)` and adds $m \cdot 2^{448} p$ into limbs `7..12` (14 ops), mapping every output strictly into $[0, 2^{448} p)$. Seven Montgomery REDC steps divide by $2^{448} = 2^{64} \cdot R_{\text{mont}}$, cancelling the pre-baked $2^{64}/48000$ factor and leaving canonical Montgomery form in $[0, p)$!

### 3.5 `cyclotomic_sqr_kernel` (7,656 Ir), `hex_step_glue_kernel` ($\le 326$ Ir), `exp_update_kernel` ($\le 970$ Ir)
- **`cyclotomic_sqr_kernel`:** Granger-Scott squaring in $G_T$ using 3 Karatsuba $\mathbb{F}_{p^4}$ squares = **18** $\mathbb{F}_p$ multiplications + 12 `REDC6`s (constant-time `7,656` Ir), used solely for rare $\ge 5$-cycle escapes.
- **`hex_step_glue_kernel`:** Uses only caller-saved `x0..x17` (zero spills). Performs `j_t = (j_min + 6*prev_flip) % 12`, DP test (`K0 == 0 && (K1 & mask43) == 0`), 4-entry ring-buffer 3/4-cycle check, period-8 checkpoint check, unbiased 3-way partition `r_sel = (K0 * 3) >> 64` (`UMULH`), exact 2-cycle detection (`r_sel == prev_r && (j_t - prev_j) % 12 == 6`) with full 6-limb fallback tie-break, single-hexagon coordinate update, cached `(k_h, idx_h)` update, and exact bijective $\pi^6$-quotient ranking over $\mathbb{Z}[\zeta_6]^6$ via L1-resident tables (`36,576` B).
- **`exp_update_kernel`:** Updates `(a, b) mod r` at each norm-13 flush from the 12 signed coordinates `(a_0, b_0, ..., a_5, b_5)` (where $\sum_{h=0}^5 (|a_h| + |b_h|) \le 2 \cdot 13 = 26$) and conditionally negates `(a, b) mod r` when `flip == 1`. Verified worst-case at max $L_1 = 26$ with all 12 coordinates nonzero and `flip = 1`: **970 Ir** (ledger charges **1,060 Ir**).
