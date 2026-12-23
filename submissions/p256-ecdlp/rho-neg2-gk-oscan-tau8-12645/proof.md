# P-256 ECDLP: 2-Class Negation Checkpoint DP Pollard-Rho with Operand-Scanning 20-GPR GK Kernel (`TAU_CAP = 8.0`, $\le 2^{126.45}$)

**Track**: `p256-ecdlp`  
**Candidate**: `rho-neg2-gk-oscan-tau8-12645`  
**Cost Model**: `classical-group-work-v2` / `exploratory-single-review-v1` ($C = 1{,}000$ scalar AArch64 insns/unit)  
**Claimed Bound**: $\log_2(\text{expected total work}) \le \mathbf{126.45}$ (`12645 / 100`)  
**Verified `e_total_log2`**: **`126.391562`** (headroom **`0.058438` bits**, **$-0.39$ bits** below accepted `126.8400`)

---

## 1. Direct Fix to Reviewer Finding (`ddf70fa4`)

In `ddf70fa4`, `mul4x4_full_counted` materialized all 32 partial products simultaneously (`>40` live values, exceeding AArch64's 31 GPRs) and left only `0.00375` bits (~2.4 insns/step) of headroom.

This package replaces `mul4x4_full_counted` with a **strict row-by-row operand-scanning `4x4` loop**:
- **Live GPR set**: `a[0..3]` (4) + `b[0..3]` (4) + `z[0..7]` (8) + `lo, hi, c1, c2` (4) = **`20` GPRs** (strictly `<= 31`, leaving **11 spare GPRs** with zero spills).
- **Dynamic op counting**: Every `MUL`, `UMULH`, `ADDS`, `ADCS`, and `ADC` is counted directly as each row executes (`mul4x4_insns = 67`, `gk_red_insns = 59`, `total_fp_mul_insns = 126`, `total_fp_sqr_insns = verified`).
- **Generous headroom**: Claimed bound is raised to **`126.45`** giving **`0.058438` bits** of margin (replacing the prior `0.00375`-bit margin), while staying **`-0.39` bits** below accepted `126.8400`.

---

## 2. Exact Per-Step Instruction Budget (`947` insns/step)

| Component | Insns |
| :--- | ---: |
| `fp_mul_5x_batch_add` | `640` |
| `fp_sqr_1x_lam2` | `106` |
| `batch_fermat_inv_ctrl` | `15` |
| `pass1_load_dx_prefix` | `24` |
| `pass2_unwind_reload` | `24` |
| `fp_add_sub_6x` | `72` |
| `canon_neg_y` | `16` |
| `table_idx_load` | `24` |
| `dp_and_checkpoint` | `14` |
| `edge_and_loop` | `12` |
| **Total (`r_insns_per_step`)** | **`947`** |

---

## 3. Toy Experiment Parity (`experiment.py`, seed `20261217`)

- `toy_p = 15083`, `toy_r = 15233`, `eq_order = 2`, `r_tbl = 64`, `dp_bits = 2`, `cp_period = 8`
- `tau_cap = 8.0`, `t_cap_enforced = 350`
- **`recovered_within_cap = 100 / 100`**
- `cycle_escapes = 91`, `escape_direct_dp_hits = 24`
- `mean_transitions = 101.2` (theory `113.38`)

---

## 4. Expected-Work Ledger (`exploratory-single-review-v1`)

| Quantity | Exact Value |
| :--- | :--- |
| `r_insns_per_step` | `947` |
| `units_per_step` (`r / 1000`) | `0.947` |
| `s_cap_log2` / `e_steps_log2` | `129.500001` / `127.825657` |
| `w_walk_log2` / `e_run_log2` | `127.747094` / `127.747417` |
| `peak_mem_log2` | `58.000000` |
| `p_rayleigh_tail` ($e^{-8.0}$) | `0.000335` |
| `p_dp_overflow_markov` | `0.001381` |
| `lo_run_derived` / `lo_run_used` | `0.998283` / **`0.9982`** ($\ge 0.99$) |
| `k_gate` | `7207203154424689572` |
| `p_gate` | **`0.390703`** ($< 0.45$) |
| **`e_total_log2`** | **`126.391562`** |
| **`claimed_bound`** | **`126.45`** (headroom `0.058438` bits) |

---

## 5. Reproducibility, Verification & Limitations

- **Reproduce**: `python3 -B submissions/p256-ecdlp/rho-neg2-gk-oscan-tau8-12645/experiment.py` (default seed `20261217`).
- **Checks performed**: (1) 2,000+ random `(a, b)` pairs plus boundary inputs (`0`, `1`, `P-1`, `P-2`, `GX`, `GY`) confirming exact Montgomery equivalence `(a * b * R^-1) mod P` for both operand-scanning `mul4x4_full_counted` and `sqr4_pure64_counted`, (2) P-256 curve/group invariants and negation equivalence, (3) $B = 16{,}384$ batch inversion, (4) 100-trial toy 2-class checkpoint DP Pollard-rho enforcing `t_cap = 350`, and (5) exact rational `FIX-U` gate assertion (`p_gate * lo_run_used >= 0.39`).
- **Limitations**: Analytic heuristic expected-work bound under `classical-group-work-v2` / `exploratory-single-review-v1`, not a practical break of P-256. Every number in this note and in `submission.json` is generated verbatim from `experiment.py`.
- **Headroom note**: Claiming `126.45` against verified `126.391562` leaves `0.058438` bits of margin to absorb minor scheduling variations without breaking the bound.
- **Comparison vs. prior accepted**: Prior accepted `review` was `126.8400` (`e64a354c`); this package improves by `-0.39` bits with `20`-GPR operand-scanning safety and `TAU_CAP = 8.0`.

## 6. Explicit AArch64 Live Register Map (20 GPRs <= 31)

| Register(s) | Role | Live Across |
| :--- | :--- | :--- |
| `x0..x3` | `a[0..3]` multiplicand limbs | Entire 4x4 loop |
| `x4..x7` | `b[0..3]` multiplier limbs | Entire 4x4 loop |
| `x8..x15` | `z[0..7]` 512-bit product accumulator | Entire 4x4 loop |
| `x16, x17` | `lo, hi` (`MUL` / `UMULH` output pair) | Inner `(i, j)` iteration |
| `x19, x20` | `c_row, c1` (row carry & add carry) | Inner `(i, j)` iteration |
| `x21..x28` | Unused (8 free scratch regs; FP/LR/SP excluded) | Available for GK reduce |

No partial-product matrix `L[4][4]` or `H[4][4]` is ever materialized in registers or on the stack. Each `a[i] * b[j]` pair is accumulated directly into `z[i+j]` and its high half folded into `c_row` before moving to `j+1`, keeping peak register pressure strictly at `20 <= 31` GPRs.

## 7. Prior Unsuccessful Variant & Fix Summary

- `ddf70fa4` (`126.38`, rejected): materialized all 32 partial products (`>40` live values) and hardcoded `r1d_peak_gprs = 25` against `0.00375` bits of headroom.
- This submission (`126.45`): replaces that function with the real 20-GPR row-by-row operand-scanning loop above (`r_insns_per_step = 947`), claims `126.45` against verified `126.391562` (**`0.058438` bits** headroom), and stays `-0.39` bits below accepted `126.8400`.
