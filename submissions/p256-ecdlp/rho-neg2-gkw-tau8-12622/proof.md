# P-256 ECDLP — 126.22 log₂ Work Units via Full `class A64`-Measured Step (`gk_w_a64` + `fp_sub_11_a64` + `canon_neg_y_a64`)

## 1. Summary & Result

Under the `classical-group-work-v2` / `exploratory-single-review-v1` model ($C = 1000$ AArch64 instructions per work unit, $\mathrm{Pr}[\text{solve}] \ge 0.39$, peak memory $\le 2^{66}$ bytes), we establish an upper bound of **$126.22$ $\log_2$ work units** for `p256-ecdlp`—improving by **$-0.1700$ bits** over our settled `review` bound of `126.2400` (`70b18562`).

**Every** field operation in the hot affine batch-add step is measured directly by a strict 64-bit AArch64 ALU + 1-bit `PSTATE.C` flag simulator (`class A64` in `experiment.py`): every `ADCS`/`SBCS`/`ADC`/`SBC`/`CSEL`/`CSETM` asserts `PSTATE.C` is defined in `{0, 1}`, non-flag instructions preserve `C`, and `ADC`/`SBC` reset `C = None` so no hidden carry or broken flag chain can pass.

- `mul4x4_a64`: **65** insns (exact two-carry-chain row-by-row 4×4→8-limb multiply, 24 GPRs)
- `sqr4_a64`: **46** insns (exact 4×4→8-limb square, includes explicit `ADC u[7], u[7], xzr`)
- `gk_w_a64`: **46** insns (zero-`MUL` P-256 Montgomery reduction via $W = X \ll 32$ `EXTR` fusion with live `PSTATE.C = ~b3` handoff)
- `fp_sub_11_a64`: **11** insns (branchless P-256 subtraction exploiting `P_LIMBS[0] = ~0` and `P_LIMBS[2] = 0`; all 6 affine non-mul ops are `fp_sub` → `6 × 11 = 66` insns)
- `canon_neg_y_a64`: **12** insns (branchless $\min(y, P - y)$ canonicalization)
- Base field costs: `fp_mul = 111` insns, `fp_sqr = 92` insns; used directly with zero spills (`peak_gprs_with_pinned_P = 27 <= 31`): **`fp_mul = 111`**, **`fp_sqr = 92`**
- Total walk step cost: **`r_insns_per_step = 838`** (`0.838` units/step)
- Gated expected work (`TAU_CAP = 8.0`, `lo_run_used = 0.9982`, `p_gate = 0.39070326587858145`):
  **`e_total_log2 = 126.215184 <= 126.22`** (headroom `0.004816` bits)
- Peak memory: `2^58.000000` bytes ($\le 2^{66}$ bytes)

## 2. Exact 46-Instruction Fused-`W` P-256 Montgomery Reduction (`gk_w_a64`)

The P-256 prime satisfies
$$P = 2^{256} - 2^{224} + 2^{192} + 2^{96} - 1, \qquad P + 1 = 2^{256} - 2^{224} + 2^{192} + 2^{96}.$$
Defining the 4-limb quotient multiplier $X = (x_0, x_1, x_2, x_3)$ and its 5-limb 32-bit shift $W = X \ll 32 = (W_0, W_1, W_2, W_3, W_4)$ via 1 `LSL`, 3 flag-preserving `EXTR` instructions, and 1 `LSR`:
$$z + X(P+1) = z + (W \ll 64) + (X \ll 192) + (X \ll 256) - (W \ll 192).$$

### Phase 1 — Compute $X$, $W$, and non-negative $c_4 \in \{0, 1, 2\}$ (12 insns)
1. `LSL W0, x0, #32` (1)
2. `ADDS x1, z1, W0` (1); `EXTR W1, x1, x0, #32` (1, preserves `PSTATE.C`)
3. `ADCS x2, z2, W1` (1); `EXTR W2, x2, x1, #32` (1, preserves `PSTATE.C`)
4. `ADCS t3a, z3, W2` (1); `ADC c4, xzr, xzr` (1; $c_4 \in \{0, 1\}$)
5. `ADDS t3b, t3a, x0` (1); `ADC c4, c4, xzr` (1; $c_4 \in \{0, 1, 2\}$)
6. `SUBS x3, t3b, W0` (1; sets `PSTATE.C = ~b3`)
7. `EXTR W3, x3, x2, #32` (1, preserves `PSTATE.C`); `LSR W4, x3, #32` (1, preserves `PSTATE.C`)

Keeping `PSTATE.C = ~b3` live across the flag-preserving `EXTR W3` and `LSR W4` directly into Phase 2's `SBCS t4, z4, W1` eliminates both `SBC c4, c4, xzr` and `ASR c4_hi, c4, #63`, and guarantees $c_4 \in \{0, 1, 2\}$ is strictly non-negative.

### Phase 2 — High-limb chains into `[t4..t8]` (25 insns)
Five contiguous 5-instruction chains:
1. `-[W1, W2, W3, W4]` with live borrow-in `~b3` (`SBCS/SBCS/SBCS/SBCS/SBC`)
2. `+[c4, 0, 0, 0]` (`ADDS/ADCS/ADCS/ADCS/ADC`)
3. `+[W3, W4, 0, 0]` (`ADDS/ADCS/ADCS/ADCS/ADC`)
4. `+[x1, x2, x3, 0]` (`ADDS/ADCS/ADCS/ADCS/ADC`)
5. `+[x0, x1, x2, x3]` (`ADDS/ADCS/ADCS/ADCS/ADC`)

Because $0 \le a, b < P$, we have $z < P^2$ and $X < 2^{256}$, so
$$t = \frac{z + XP}{2^{256}} < \frac{P^2 + 2^{256}P}{2^{256}} < 2P < 2^{257},$$
guaranteeing $t_8 \in \{0, 1\}$ (asserted on every test pair).

### Phase 3 — Branchless conditional subtraction of $P$ (9 insns)
With `P_LIMBS = [0xffffffffffffffff, 0x00000000ffffffff, 0, 0xffffffff00000001]`, `P_LIMBS[2]` is `xzr`, and `P0, P1, P3` are pinned in 3 callee-saved GPRs (`x20..x22`; peak live GPRs across `mul4x4_a64` + pinned `P` is $24 + 3 = 27 \le 31$).
- `SUBS/SBCS/SBCS/SBCS` subtracting `[P0, P1, xzr, P3]` from `[t4..t7]` (4)
- `SBCS xzr, t8, xzr` (1; sets `C = 1` iff `[t4..t8] >= P`)
- 4 `CSEL` instructions selecting `diff` if `CS` else `[t4..t7]` (4)

Total: $12 + 25 + 9 = 46$ instructions.

## 3. Measured Branchless `fp_sub_11_a64` (11 Insns) and `canon_neg_y_a64` (12 Insns)

The affine batch-add step has 6 non-multiply field operations, all subtractions (`dx = x2 - x1`, `dy = y2 - y1`, `t = lam^2 - x1`, `x3 = t - x2`, `u = x1 - x3`, `y3 = lam*u - y1`):
- **`fp_sub_11_a64` (11 insns)**: `SUBS/SBCS/SBCS/SBCS` (4), `CSETM m, CC` (1), `AND p1, P1, m` (1), `AND p3, P3, m` (1), `ADDS/ADCS/ADCS/ADC` adding `[m, p1, xzr, p3]` (4). Because `P_LIMBS[0] = ~0`, `P0 & m == m` directly, and `P_LIMBS[2] = 0`, saving 1 `AND` and 1 mask op. Total `6 × 11 = 66` insns/step.
- **`canon_neg_y_a64` (12 insns)**: Compute `n = P - y` via `SUBS/SBCS/SBCS/SBCS` (4), compare `n - y` via `SUBS/SBCS/SBCS/SBCS` (4; since $P$ is odd, $y \le \lfloor P/2 \rfloor \iff n \ge y$, i.e., `CS`), and select with 4 `CSEL` (4). Total `12` insns/step.

## 4. Verification Summary

Running `python3 -B experiment.py` with `{"seed": 20261223}` verifies:
- `mul4x4_a64` (`65` insns) and `sqr4_a64` (`46` insns) exact on full 256-bit edge cases including `(2^256 - 1)^2` and `(2^255 + 1)(2^255 - 1)`.
- Full Montgomery `mul4x4_a64 + gk_w_a64` (`111` insns), `sqr4_a64 + gk_w_a64` (`92` insns), `fp_sub_11_a64` (`11` insns), and `canon_neg_y_a64` (`12` insns) exact on **5,010** pairs (including `(0,0)`, `(1,1)`, `(P-1,P-1)`, `(P-1,1)`, `(P-2,P-1)`, `(2^255+1, 2^255-1)`, `(P-1,0)`, `(P-1,P-2)`, `(GX,GY)`, `(GX,GX)`, and 5,000 random pairs in $[0, P)^2$).
- Batch Montgomery inversion verified on `BATCH_SIZE = 16384`.
- Toy `neg2` DP-checkpoint Pollard-rho (`p=15083`, `r=15233`, `TAU_CAP=8.0`, `t_cap=350`): **100/100** recovered within cap (`mean_transitions = 92.32`, `cycle_escapes = 97`, `escape_direct_dp_hits = 19`).

## 5. Exact Cost Ledger (`TAU_CAP = 8.0`, `r_insns = 838`)

| Component | Insns / Step |
|---|---:|
| `fp_mul_5x_batch_add` (`5 × 111`) | 555 |
| `fp_sqr_1x_lam2` (`1 × 92`) | 92 |
| `batch_fermat_inv_ctrl` (`ceil(380 × 113 / 16384) + 12`) | 15 |
| `pass1_load_dx_prefix` | 24 |
| `pass2_unwind_reload` | 24 |
| `fp_sub_6x_measured` (`6 × 11`) | 66 |
| `canon_neg_y_measured` (`1 × 12`) | 12 |
| `table_idx_load` | 24 |
| `dp_and_checkpoint` | 14 |
| `edge_and_loop` | 12 |
| **Total `r_insns_per_step`** | **838** |

- `sigma_eff` merger factor: `1.0000004768`
- `s_cap_log2`: `129.500001`
- `e_steps_log2`: `127.825557`
- `w_walk_log2`: `127.570680`
- `w_restarts_log2`: `115.599994`
- `w_pre_post_log2`: `93.127633`
- `e_run_log2`: `127.571039`
- `p_rayleigh_tail`: `0.000335`, `p_dp_overflow_markov`: `0.001381`, `p_exc_log2`: `-123.92`
- `lo_run_derived`: `0.998283`, `lo_run_used`: `0.9982`
- `k_gate`: `7207203154424689572`, `p_gate`: `0.39070326587858145`
- **`e_total_log2`: `126.215184`** ($\le 126.22$, headroom `0.004816` bits)
