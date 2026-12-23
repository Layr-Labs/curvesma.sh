# P-256 ECDLP — 126.28 log₂ Work Units via Fused-`W` Gueron-Krasnov Reduction (`gk_w_a64`)

## 1. Summary & Result

Under the `classical-group-work-v2` / `exploratory-single-review-v1` model ($C = 1000$ AArch64 instructions per work unit, $\mathrm{Pr}[\text{solve}] \ge 0.39$, peak memory $\le 2^{66}$ bytes), we establish an upper bound of **$126.28$ $\log_2$ work units** for `p256-ecdlp`—improving by **$-0.1100$ bits** over our prior `review` bound of `126.3900` (`1fae9f58`).

All field-arithmetic instruction counts are measured directly by a **strict 64-bit AArch64 ALU + 1-bit `PSTATE.C` flag simulator** (`class A64` in `experiment.py`): every `ADCS`/`SBCS`/`ADC`/`SBC`/`CSEL` asserts `PSTATE.C` is defined in `{0, 1}`, non-flag instructions preserve `C`, and `ADC`/`SBC` reset `C = None` so no hidden carry or broken flag chain can pass.

- `mul4x4_a64`: **65** insns (exact two-carry-chain row-by-row 4×4→8-limb multiply, 24 GPRs)
- `sqr4_a64`: **46** insns (exact 4×4→8-limb square, includes explicit `ADC u[7], u[7], xzr`)
- `gk_w_a64`: **48** insns (zero-`MUL` P-256 Montgomery reduction via $W = X \ll 32$ `EXTR` fusion)
- Base field costs: `fp_mul = 113` insns, `fp_sqr = 94` insns; with a conservative **+2 insns/op** register-pressure buffer: **`fp_mul = 115`**, **`fp_sqr = 96`**
- Total walk step cost: **`r_insns_per_step = 872`** (`0.872` units/step)
- Gated expected work (`TAU_CAP = 8.0`, `lo_run_used = 0.9982`, `p_gate = 0.39070326587858145`):
  **`e_total_log2 = 126.272550 <= 126.28`** (headroom `0.007450` bits)
- Peak memory: `2^58.000000` bytes ($\le 2^{66}$ bytes)

## 2. Exact Fused-`W` P-256 Montgomery Reduction (`gk_w_a64`, 48 Insns)

The P-256 prime satisfies
$$P = 2^{256} - 2^{224} + 2^{192} + 2^{96} - 1, \qquad P + 1 = 2^{256} - 2^{224} + 2^{192} + 2^{96}.$$
Given an 8-limb product $z = a \cdot b < P^2$ with limbs $z_0, \dots, z_7$, standard limb-by-limb Gueron-Krasnov reduction runs 4 iterations that each split $x_i$ into `x_lo`/`x_hi` and propagate carries/borrows through $t_8$ on every iteration (61 insns when all carries through $t_8$ are properly propagated).

Instead, define the 4-limb multiplier $X = (x_0, x_1, x_2, x_3)$ and its 5-limb 32-bit shift $W = X \ll 32 = (W_0, W_1, W_2, W_3, W_4)$, computed with 1 `LSL`, 3 flag-preserving `EXTR` instructions, and 1 `LSR`:
$$W_0 = x_0 \ll 32, \quad W_k = \mathrm{EXTR}(x_k, x_{k-1}, 32)\;(k=1,2,3), \quad W_4 = x_3 \gg 32.$$
Then the entire Montgomery cancellation is:
$$z + X(P+1) = z + (W \ll 64) + (X \ll 192) + (X \ll 256) - (W \ll 192).$$

### Phase 1 — Compute $X$, $W$, and signed limb-3 carry $c_4$ (13 insns)
1. `LSL W0, x0, #32` (1)
2. `ADDS x1, z1, W0` (1); `EXTR W1, x1, x0, #32` (1, preserves `PSTATE.C`)
3. `ADCS x2, z2, W1` (1); `EXTR W2, x2, x1, #32` (1, preserves `PSTATE.C`)
4. `ADCS t3a, z3, W2` (1); `ADC c4, xzr, xzr` (1; $c_4 \in \{0, 1\}$)
5. `ADDS t3b, t3a, x0` (1); `ADC c4, c4, xzr` (1; $c_4 \in \{0, 1, 2\}$)
6. `SUBS x3, t3b, W0` (1); `SBC c4, c4, xzr` (1; $c_4 \in \{-1, 0, 1, 2\}$ using AArch64 `SBC`: $c_4 - 0 - (1 - C)$)
7. `EXTR W3, x3, x2, #32` (1); `LSR W4, x3, #32` (1)

No high limbs $t_4, \dots, t_7$ influence $x_0, \dots, x_3$, and the entire carry/borrow out of limb 3 is compressed into one signed integer $c_4 \in \{-1, 0, 1, 2\}$.

### Phase 2 — Fold $c_4$ and apply high-limb chains (26 insns)
1. Sign-extend $c_4$ into `[c4, c4_hi, c4_hi, c4_hi, c4_hi]` via `ASR c4_hi, c4, #63` (1) and add into `[z4..z7, 0]` → `[t4..t8]` with `ADDS/ADCS/ADCS/ADCS/ADC` (5).
2. Four contiguous 5-instruction chains (20 insns):
   - `+[W3, W4, 0, 0]` (`ADDS/ADCS/ADCS/ADCS/ADC`)
   - `+[x1, x2, x3, 0]` (`ADDS/ADCS/ADCS/ADCS/ADC`)
   - `+[x0, x1, x2, x3]` (`ADDS/ADCS/ADCS/ADCS/ADC`)
   - `-[W1, W2, W3, W4]` (`SUBS/SBCS/SBCS/SBCS/SBC`)

Because $0 \le a, b < P$, we have $z < P^2$ and $X < 2^{256}$, so
$$t = \frac{z + XP}{2^{256}} < \frac{P^2 + 2^{256}P}{2^{256}} < 2P < 2^{257},$$
which guarantees $t_8 \in \{0, 1\}$ (asserted on every test pair).

### Phase 3 — Branchless conditional subtraction of $P$ (9 insns)
With `P_LIMBS = [0xffffffffffffffff, 0x00000000ffffffff, 0, 0xffffffff00000001]`, `P_LIMBS[2]` is `xzr`, and `P0, P1, P3` are pinned in 3 callee-saved GPRs (`x20..x22`; peak live GPRs across `mul4x4_a64` + pinned `P` is $24 + 3 = 27 \le 31$).
- `SUBS/SBCS/SBCS/SBCS` subtracting `[P0, P1, xzr, P3]` from `[t4..t7]` (4)
- `SBCS xzr, t8, xzr` (1; sets `C = 1` iff `[t4..t8] >= P`)
- 4 `CSEL` instructions selecting `diff` if `CS` else `[t4..t7]` (4)

Total: $13 + 6 + 20 + 9 = 48$ instructions.

## 3. Verification Summary

Running `python3 -B experiment.py` with `{"seed": 20261223}` verifies:
- `mul4x4_a64` (`65` insns) and `sqr4_a64` (`46` insns) exact on full 256-bit edge cases including `(2^256 - 1)^2` and `(2^255 + 1)(2^255 - 1)`.
- Full Montgomery `mul4x4_a64 + gk_w_a64` (`113` insns) and `sqr4_a64 + gk_w_a64` (`94` insns) exact on **5,010** pairs (including `(0,0)`, `(1,1)`, `(P-1,P-1)`, `(P-1,1)`, `(P-2,P-1)`, `(2^255+1, 2^255-1)`, `(P-1,0)`, `(P-1,P-2)`, `(GX,GY)`, `(GX,GX)`, and 5,000 random pairs in $[0, P)^2$).
- Batch Montgomery inversion verified on `BATCH_SIZE = 16384`.
- Toy `neg2` DP-checkpoint Pollard-rho (`p=15083`, `r=15233`, `TAU_CAP=8.0`, `t_cap=350`): **100/100** recovered within cap (`mean_transitions = 92.32`, `cycle_escapes = 97`, `escape_direct_dp_hits = 19`).

## 4. Exact Cost Ledger (`TAU_CAP = 8.0`, `r_insns = 872`)

| Component | Insns / Step |
|---|---:|
| `fp_mul_5x_batch_add` (`5 × 115`) | 575 |
| `fp_sqr_1x_lam2` (`1 × 96`) | 96 |
| `batch_fermat_inv_ctrl` (`ceil(380 × 115 / 16384) + 12`) | 15 |
| `pass1_load_dx_prefix` | 24 |
| `pass2_unwind_reload` | 24 |
| `fp_add_sub_6x` | 72 |
| `canon_neg_y` | 16 |
| `table_idx_load` | 24 |
| `dp_and_checkpoint` | 14 |
| `edge_and_loop` | 12 |
| **Total `r_insns_per_step`** | **872** |

- `sigma_eff` merger factor: `1.0000004768`
- `s_cap_log2`: `129.500001`
- `e_steps_log2`: `127.825657`
- `w_walk_log2`: `127.628057`
- `w_restarts_log2`: `115.607176`
- `w_pre_post_log2`: `93.182692`
- `e_run_log2`: `127.628405`
- `p_rayleigh_tail`: `0.000335`, `p_dp_overflow_markov`: `0.001381`, `p_exc_log2`: `-123.92`
- `lo_run_derived`: `0.998283`, `lo_run_used`: `0.9982`
- `k_gate`: `7207203154424689572`, `p_gate`: `0.39070326587858145`
- **`e_total_log2`: `126.272550`** ($\le 126.28$, headroom `0.007450` bits)
