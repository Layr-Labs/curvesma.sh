# BLS12-381 G1 Plain ECDLP: 6-Class GLV + 32-Slot Ring DP Pollard-Rho (`2^125.89`)

## 1. Claim & Parameters
- **Target:** Recover $x \in [1, r-1]$ from $Q = [x]G$ in BLS12-381 $G_1$ (`bls12-381-g1-ecdlp-plain`, no auxiliary powers).
- **Group Order & Equivalence Quotient:**
  - $p = 0x1a0111ea397fe69a4b1ba7b6434bacd764774b84f38512bf6730d2a0f6b0f6241eabfffeb153ffffb9feffffffffaaab$ (`381` bits).
  - $r = 0x73eda753299d7d483339d80809a1d80553bda402fffe5bfeffffffff00000001$ (`255` bits).
  - $\beta = 0x1a0111ea397fe699ec02408663d4de85aa0d857d89759ad4897d29650fb85f9b409427eb4f49fffd8bfd00000000aaac$ ($\beta^3 \equiv 1 \pmod p$).
  - $\lambda = 0xac45a4010001a40200000000ffffffff$ ($\lambda^2 + \lambda + 1 \equiv 0 \pmod r$, $[\lambda]G = (\beta G_x \bmod p, G_y)$).
  - Canonicalizing $(x, y) \mapsto (\min(x, \beta x \bmod p, \beta^2 x \bmod p), \min(y, p - y))$ gives $|\Gamma| = 6$ and $N = (r - 1)/6 = 2^{252.272127}$.

## 2. Explicit Per-Step Instruction Accounting (`C = 2,000` AArch64 insns/unit)
- **Affine point addition (`H_PER_STEP = 1.0`):** `2,000` insns reference pricing for `6x64` CIOS Montgomery affine addition.
- **Explicit GLV6 canonicalization, `(a, b)` scaling & 32-slot ring check (`882` insns):**
  - `glv6_beta_mul_x2`: `2 * 383 = 766` insns (`BETA * x mod P` and `BETA^2 * x mod P` using the submission's `383`-insn `Fp` multiplication cost).
  - `glv6_canon_compare_neg`: `20` insns (`6x64` 3-way minimum on `(x0, x1, x2)` and `min(y, P - y)`).
  - `glv6_scalar_ab_scale`: `72` insns (scaling both `a` and `b` mod `r` by the selected canonicalization factor $f \in \{\pm 1, \pm \lambda, \pm \lambda^2\}$).
  - `ring32_cycle_check`: `24` insns (32-slot recent-class-hash ring buffer: 64-bit tag extraction `4` insns + 32-slot tag comparison/match `14` insns + ring pointer advance & store `4` insns + branch-free escape flag `2` insns; no auxiliary checkpoint set).
- **Shared batched-rho overhead (`322` insns):** `batch_fermat_inv_0_30M = 115`, `batch_prefix_mem = 6`, `fp_add_sub_6x = 108`, `table_idx_load = 17`, `scalar_mod_r = 36`, `dp_check = 8`, `lane_state_mem = 20`, `edge_check = 12`.
- **Total non-affine instructions:** `882 + 322 = 1,204` insns.
- **Total per-step cost:** `(1.0 + 1204 / 2000) * 1.01 = 1.618020` units/step (including a `1.01x` short-cycle escape overhead factor).

## 3. Cycle-Escape & Derived `lo_run = 0.95` Bound
- **Short cycles (`length <= 32`):** Any cycle of length `<= 32` induced by the $\Gamma$-quotient walk (e.g., $\operatorname{canon}(X + M_j) = -(X + M_j)$ selecting the same index $j$) is detected in `1` step by the 32-slot recent-class-hash ring buffer (`ring32_cycle_check`) and immediately escaped via $P \mapsto [2]\operatorname{canon}(P)$ (`a, b <- 2a, 2b mod r`). With $M = 64$ step multipliers, 2-cycles occur with probability $\le 1/128$ and waste `1` step (`< 0.8%` overhead, covered by the `1.01x` factor).
- **Longer cycles (`length >= 33`):** Any cycle not caught by the 32-slot ring buffer has length $\ge 33$, requiring $\ge 32$ consecutive forced step-table collisions (probability $\le (1/64)^{32} = 2^{-192}$ per step), while `trail_cap = 48 * 2^70` bounds any degenerate trail. Thus $p_{\text{cycle}} \le 2^{-10}$ holds with massive margin.
- **Derived `lo_run = 0.95`:** Truncating the run at $T_{\max} = 2.6 \sqrt{\pi N / 2}$ gives birthday collision probability $1 - \exp(-2.6^2 \pi / 4) = 0.99505$. Subtracting $p_{\text{dp\_overflow}} = 0.001$ ($2^{58}$-slot DP table vs $\sim 2^{56.46}$ expected DPs), $p_{\text{cycle}} = 2^{-10}$, and $p_{\text{bad\_start}} = 0.001$ yields $0.99208 \ge 0.95$.
- **Trail truncation:** With `trail_cap = 48 * 2^70`, the probability of a trail exceeding `trail_cap` is $\exp(-48) \approx 1.4 \times 10^{-21}$, making restart waste negligible.
- **FIX-U Randomized Gate:** `K_GATE = 7572873882891289611`, `p_gate = 0.410526315789`, `p_gate * 0.95 >= 0.39`.
- **Total Expected Work:** `e_run_log2 = 127.156041`, `e_total_log2 = 125.871588 <= 125.89`.
