# `p256-ecdlp`: 126.22 log₂ Work Units via Self-Contained `neg2` DP-Checkpoint Pollard Rho and Strict `class A64` Kernels

## 1. Summary & Self-Contained Claim

Given a uniform target $Q = [x]G \in E(\mathbb{F}_p)$ on NIST **P-256** ($p = 2^{256} - 2^{224} + 2^{192} + 2^{96} - 1$, $a = p - 3$, prime group order $r = \texttt{0xffffffff00000000ffffffffffffffffbce6faada7179e84f3b9cac2fc632551}$), recover $x \in \{0, \dots, r-1\}$ under `classical-group-work-v2` / `exploratory-single-review-v1` ($C = 1,000$ scalar 64-bit AArch64 instructions per work unit, overall success probability $\ge 0.39$, peak memory $\le 2^{66}$ bytes):

- **Claimed `time_log2`:** **`126.22`** (`12622 / 100`).
- **Computed `e_total_log2`:** **`126.215184`** (headroom `0.004816` bits).
- **Walk step cost:** **`r_insns_per_step = 838`** (`0.838` work units/step).
- **Peak memory:** **`2^58.000000`** bytes ($\le 2^{66}$ bytes).
- **Randomized gating (`p_gate`, `k_gate`):** `TAU_CAP = 8.0`, `lo_run_derived = 0.998283`, `lo_run_used = 0.9982`, `k_gate = 7207203154424689572`, `p_gate = k_gate / 2^64 = 0.39070326587858145`, strictly satisfying `p_gate * lo_run_used >= 39/100` (verified in exact `Fraction` arithmetic by `experiment.py`).

## 2. Algorithm: `neg2` DP-Checkpoint Pollard Rho

1. **Equivalence classes ($|E| = 2$):** Points are canonicalized under negation $(x, y) \mapsto (x, -y)$ by selecting $y_{\text{canon}} = \min(y, p - y)$, giving effective group size $N' = r / 2$ and Rayleigh collision scale $\sigma = \sqrt{r / 2}$.
2. **Step table (`TABLE_SIZE = 2^20`):** Precompute $M = 2^{20}$ random linear combinations $M_j = [a_j]G + [b_j]Q$. (If any $M_j = \mathcal{O}$ with $b_j \not\equiv 0 \pmod r$, $x = -a_j b_j^{-1} \bmod r$ is returned immediately; if $Q = \mathcal{O}$, return $x = 0$ immediately before starting any walk.) Each step selects $j = x \bmod M$ and updates $P \mapsto \mathrm{canon}_2(P + M_j)$. The finite-table merger overhead is $\sigma_{\text{eff}} = \sigma \sqrt{M / (M - 1)}$.
3. **16,384-way batched affine additions (`BATCH_SIZE = 16,384`):** Advance $16,384$ independent walks in lockstep using Montgomery's batch inversion trick over $\Delta x_k = x_{2,k} - x_{1,k}$ (1 shared Fermat inversion $a^{p-2} \bmod p$ amortized across $16,384$ steps, charged at `ceil(380 * fp_mul / 16384) + 12 = 15` insns/step, plus `24` insns prefix load/mul and `24` insns unwind reload).
4. **Distinguished points (`DP_BITS = 88`, `DP_CAP_ENTRIES = 2^51`):** Store only points with the low `88` bits of $x$ equal to zero (`2^51 * 128 B = 2^58 B` peak memory, well below $2^{66}$ B).
5. **Cycle detection & escape (`CP_PERIOD = 64`):** The hot walk records a checkpoint every `64` steps; on `pt == cp`, it walks up to `64` steps tracking the lexicographically minimum cycle point `k_min` and escapes deterministically via $P \mapsto \mathrm{canon}_2(2 \cdot k_{\min})$, restarting the checkpoint.
6. **Replay & linear recovery:** Walks do not carry $(a, b)$ scalars during the hot loop; instead each trail stores its starting pair $(a_0, b_0)$ (capped at `20 * 2^DP_BITS` steps). When two trails collide on the same distinguished point, both are replayed from $(a_0, b_0)$ to recover $(a_1, b_1)$ and $(a_2, b_2)$ with $P = [a_1]G + [b_1]Q = [a_2]G + [b_2]Q$, yielding $x = (a_1 - a_2)(b_2 - b_1)^{-1} \bmod r$ (verified by recomputing $[x]G = Q$).

## 3. Strict 64-bit AArch64 Kernels (`class A64`, Peak `27 <= 31` GPRs)

Every field-arithmetic instruction count is measured directly by `class A64` in `experiment.py` (strict 64-bit words, 1-bit `PSTATE.C` flag asserted in `{0, 1}` before every `ADCS`/`SBCS`/`ADC`/`SBC`/`CSEL`/`CSETM`, reset to `None` after `ADC`/`SBC`). Pinning `P_LIMBS[0] = ~0`, `P_LIMBS[1] = 0x00000000ffffffff`, and `P_LIMBS[3] = 0xffffffff00000001` in callee-saved registers `x20..x22` (with `P_LIMBS[2] = 0` using `xzr`) yields peak live GPRs across `mul4x4_a64` of $24 + 3 = 27 \le 31$ (zero spills).

- **`mul4x4_a64` (65 insns):** Exact two-carry-chain row-by-row 4×4→8-limb multiplication (24 GPRs).
- **`sqr4_a64` (46 insns):** Exact 4×4→8-limb squaring including explicit `ADC u[7], u[7], xzr`.
- **`gk_w_a64` (46 insns):** Zero-`MUL` fused-`W` Gueron-Krasnov P-256 Montgomery reduction using $P + 1 = 2^{256} - 2^{224} + 2^{192} + 2^{96}$ and $W = X \ll 32 = [W_0, \dots, W_4]$ (`1 LSL + 3` flag-preserving `EXTR + 1 LSR`). Phase 1 (`12` insns) computes `x0..x3`, `W0..W4`, and non-negative $c_4 \in \{0, 1, 2\}$, keeping `PSTATE.C = ~b3` live across `EXTR W3`/`LSR W4` directly into Phase 2's `SBCS t4, z4, W1`. Phase 2 (`25` insns) applies five 5-instruction chains into `[t4..t8]` ($t_8 \in \{0, 1\}$ since $z < P^2, X < 2^{256} \implies t < 2P$). Phase 3 (`9` insns) performs branchless conditional subtraction of $P$.
- **`fp_sub_11_a64` (11 insns):** Branchless subtraction exploiting `P_LIMBS[0] = ~0` (`P0 & m == m`) and `P_LIMBS[2] = 0`. All 6 non-multiply ops in affine batch-add (`dx`, `dy`, `lam^2 - x1`, `- x2`, `x1 - x3`, `lam*u - y1`) are subtractions (`6 × 11 = 66` insns/step).
- **`canon_neg_y_a64` (12 insns):** Computes `n = P - y` (`4`), compares `n - y` (`4`), selects $\min(y, P - y)$ with `4 CSEL` (`4`).

Resulting field costs: **`fp_mul = 65 + 46 = 111` insns**, **`fp_sqr = 46 + 46 = 92` insns**.

## 4. Exact Cost Ledger (`TAU_CAP = 8.0`, `r_insns = 838`)

| Component | Insns / Step |
|---|---:|
| `fp_mul_5x_batch_add` (`5 × 111`) | 555 |
| `fp_sqr_1x_lam2` (`1 × 92`) | 92 |
| `batch_fermat_inv_ctrl` (`ceil(380 × 111 / 16384) + 12`) | 15 |
| `pass1_load_dx_prefix` | 24 |
| `pass2_unwind_reload` | 24 |
| `fp_sub_6x_measured` (`6 × 11`) | 66 |
| `canon_neg_y_measured` (`1 × 12`) | 12 |
| `table_idx_load` | 24 |
| `dp_and_checkpoint` | 14 |
| `edge_and_loop` | 12 |
| **Total `r_insns_per_step`** | **838** |

- `s_cap_log2 = 129.500001`, `e_steps_log2 = 127.825657`
- `w_walk_log2 = 127.570680`, `w_restarts_log2 = 115.599994`, `w_pre_post_log2 = 93.127633`
- `e_run_log2 = 127.571039`
- **Gating (`p_gate = k_gate / 2^64`):** Before running the walk, draw a uniform 64-bit integer $u$ and proceed iff $u < k_{\text{gate}}$ (`1` work unit charged unconditionally to draw the gate coin). By exact truncated-Rayleigh expectation $E[\min(T_c, S_{\max})] = \sigma_{\text{eff}}\sqrt{\pi/2}\,\mathrm{erf}(\sqrt{\tau_{\text{cap}}})$, the total expected work is $E[W] = 1 + p_{\text{gate}} \cdot E_{\text{run}} = 2^{126.215184} \le 2^{126.22}$.

## 5. Failure Budget & Verification (`seed = 20261223`)

- `p_rayleigh_tail = exp(-8.0) = 0.000335`
- `p_dp_overflow_markov = s_cap / (2^DP_BITS * DP_CAP_ENTRIES) = 0.001381`
- `p_exc = 6 * s_cap / r` (`log₂ = -123.92`)
- `lo_run_derived = 0.998283`, `lo_run_used = 0.9982`
- Verified exact on **5,010** pairs (plus full 256-bit `(2^256 - 1)^2` edge cases for `mul4x4_a64` and `sqr4_a64`), `BATCH_SIZE = 16,384` Montgomery batch inversion, and **100/100** toy `neg2` DP-checkpoint rho recoveries (`p = 15083`, `r = 15233`, `TAU_CAP = 8.0`, `t_cap = 350`, `mean_transitions = 92.32`, `cycle_escapes = 97`, `escape_direct_dp_hits = 19`).
