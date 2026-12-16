# BLS12-381 G1 Plain ECDLP: 6-Class GLV + 1/2-Cycle & Checkpoint DP Pollard-Rho (`2^125.87`)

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
- **Explicit GLV6 canonicalization, `(a, b)` scaling & cycle check (`872` insns):**
  - `glv6_beta_mul_x2`: `2 * 383 = 766` insns (`BETA * x mod P` and `BETA^2 * x mod P` using the submission's `383`-insn `Fp` multiplication cost).
  - `glv6_canon_compare_neg`: `20` insns (`6x64` 3-way minimum on `(x0, x1, x2)` and `min(y, P - y)`).
  - `glv6_scalar_ab_scale`: `72` insns (scaling both `a` and `b` mod `r` by the selected canonicalization factor $f \in \{\pm 1, \pm \lambda, \pm \lambda^2\}$).
  - `cp_2pow20_and_1_2cycle_check`: `14` insns (`6` insns for immediate 1-cycle and 2-cycle `x_c == prev1_x` / `x_c == prev2_x` 64-bit low-limb comparison + `6` insns for periodic checkpoint `x_c == cp_x` comparison updated every `R_CP = 2^20` steps + `2` insns branch-free escape flag; zero multi-slot ring scan).
- **Shared batched-rho overhead (`322` insns):** `batch_fermat_inv_0_30M = 115`, `batch_prefix_mem = 6`, `fp_add_sub_6x = 108`, `table_idx_load = 17`, `scalar_mod_r = 36`, `dp_check = 8`, `lane_state_mem = 20`, `edge_check = 12`.
- **Total non-affine instructions:** `872 + 322 = 1,194` insns.
- **Total per-step cost:** `(1.0 + 1194 / 2000) * 1.01 = 1.612970` units/step (including a `1.01x` short-cycle escape overhead factor).

## 3. Cycle-Escape & Derived `lo_run = 0.95` Bound
- **1-Cycles, 2-Cycles, and Periodic Checkpointing (`R_CP = 2^20`):**
  - Immediate 1-cycles and 2-cycles induced by the $\Gamma$-quotient walk (e.g., $\operatorname{canon}(X + M_j) = -(X + M_j)$) are detected in 1 step via `prev1_pt` / `prev2_pt` and escaped via $P \mapsto [2]\operatorname{canon}(P)$ (`a, b <- 2a, 2b mod r`).
  - Every `R_CP = 2^20` steps, the walk records a 1-slot checkpoint `cp_pt = x_c` and checks `x_c == cp_pt` on each step. Any cycle of length $L \le 2^{20}$ entered during a trail is deterministically detected within $\le 2^{20}$ steps and escaped.
- **Longer cycles ($L > 2^{20}$):** Any cycle of length $L > 2^{20}$ not caught by `cp_pt` requires the walk to self-collide on $N = (r - 1)/6 \approx 2^{252.27}$ equivalence classes within a single trail of length $T \le \text{trail\_cap} = 48 \cdot 2^{70} = 2^{75.58}$. By the birthday bound on a single trail, self-collision probability is at most $T^2 / (2N) \le 2^{151.17} / 2^{253.27} = 2^{-102.10}$ per trail; across $\sim 2^{56.46}$ expected trails, the union bound is $\le 2^{-45.64} \ll 2^{-10}$. Thus $p_{\text{cycle}} \le 2^{-10}$ holds with over $35$ bits of margin.
- **Derived `lo_run = 0.95`:** Truncating the run at $T_{\max} = 2.6 \sqrt{\pi N / 2}$ gives birthday collision probability $1 - \exp(-2.6^2 \pi / 4) = 0.99505$. Subtracting $p_{\text{dp\_overflow}} = 0.001$ ($2^{58}$-slot DP table vs $\sim 2^{56.46}$ expected DPs), $p_{\text{cycle}} = 2^{-10}$, and $p_{\text{bad\_start}} = 0.001$ yields $0.99208 \ge 0.95$.
- **Trail truncation:** With `trail_cap = 48 * 2^70`, the probability of a trail exceeding `trail_cap` is $\exp(-48) \approx 1.4 \times 10^{-21}$, making restart waste negligible.
- **FIX-U Randomized Gate:** `K_GATE = 7572873882891289611`, `p_gate = 0.410526315789`, `p_gate * 0.95 >= 0.39`.
- **Total Expected Work:** `e_run_log2 = 127.151531`, `e_total_log2 = 125.867078 <= 125.87`.
