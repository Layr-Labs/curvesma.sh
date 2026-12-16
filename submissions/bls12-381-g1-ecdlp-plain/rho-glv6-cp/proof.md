# BLS12-381 G1 Plain ECDLP: 6-Class GLV + Brent Power-of-2 Checkpoint DP Pollard-Rho (`2^126.61`, Gate-Free)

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
- **Explicit GLV6 canonicalization, `(a, b)` scaling & Brent power-of-2 cycle check (`868` insns):**
  - `glv6_beta_mul_x2`: `2 * 383 = 766` insns (`BETA * x mod P` and `BETA^2 * x mod P` using the submission's `383`-insn `Fp` multiplication cost).
  - `glv6_canon_compare_neg`: `20` insns (`6x64` 3-way minimum on `(x0, x1, x2)` and `min(y, P - y)`).
  - `glv6_scalar_ab_scale`: `72` insns (scaling both `a` and `b` mod `r` by the selected canonicalization factor $f \in \{\pm 1, \pm \lambda, \pm \lambda^2\}$).
  - `brent_pow2_cp_check`: `10` insns (`6` insns for 64-bit low-limb comparison `x_c == cp_x` + `4` insns for Brent power-of-2 checkpoint update `if brent_len == brent_power: cp_x = x_c; brent_power <<= 1; brent_len = 0`, zero ring buffer and zero `ckpts` set).
- **Shared batched-rho overhead (`322` insns):** `batch_fermat_inv_0_30M = 115`, `batch_prefix_mem = 6`, `fp_add_sub_6x = 108`, `table_idx_load = 17`, `scalar_mod_r = 36`, `dp_check = 8`, `lane_state_mem = 20`, `edge_check = 12`.
- **Total non-affine instructions:** `868 + 322 = 1,190` insns.
- **Total per-step cost:** `(1.0 + 1190 / 2000) * 1.01 = 1.610950` units/step (including a `1.01x` short-cycle escape overhead factor).

## 3. Brent Cycle-Escape & Gate-Free `T_max` Truncation (`P(success) >= 0.393 >= 0.39`)
- **Brent's Power-of-2 Checkpoint:** Each trail maintains a single checkpoint `cp_pt` updated at step counts $1, 2, 4, 8, \dots$ (`brent_len == brent_power`). Any cycle of length $L \le \text{trail\_cap} = 48 \cdot 2^{70}$ entered during a trail is deterministically detected within at most $2^{\lceil \log_2 L \rceil} + L$ steps and escaped via $P \mapsto [2]\operatorname{canon}(P)$ (`a, b <- 2a, 2b mod r`).
- **Longer cycles ($L > \text{trail\_cap}$):** Entering a cycle of length $L > \text{trail\_cap}$ without hitting a DP requires a single trail to self-collide on $N = (r - 1)/6 \approx 2^{252.27}$ equivalence classes within $T \le 48 \cdot 2^{70} = 2^{75.58}$ steps. By the birthday bound, single-trail self-collision probability is $\le T^2 / (2N) \le 2^{-102.10}$, so across $\le 2^{56}$ trails the union bound is $\le 2^{-45}$.
- **Gate-Free Truncation (`p_gate = 1.0`):** Truncating the run at $T_{\max} = u_{\max}\sqrt{2N}$ with $u_{\max} = \sqrt{-\ln(0.605)} = 0.708891$ yields birthday collision probability $1 - \exp(-u_{\max}^2) = 0.395$. Subtracting $p_{\text{dp\_overflow}} = 0.001$ ($2^{58}$-slot DP table vs $\sim 2^{55.91}$ expected DPs, peak memory `2^65.0 B <= 2^66 B`), $p_{\text{cycle}} = 2^{-45}$, and $p_{\text{bad\_start}} = 0.001$ gives $P(\text{success}) \ge 0.393 \ge 0.39$ without any `K_GATE` scaling.
- **Expected & Worst-Case Work:**
  - Expected steps under truncation: $E[T \wedge T_{\max}] = \sqrt{\pi N / 2}\,\operatorname{erf}(u_{\max}) = 2^{125.913688}$.
  - Expected total work: `e_run_log2 = 126.601600 <= 126.61` (`W_max <= 2^126.827611` deterministic hard cap).
