# P-256 ECDLP: 2-Class Negation Checkpoint DP Pollard-Rho with Exact 65-Insn Two-Carry-Chain 24-GPR GK Kernel (`TAU_CAP = 8.0`, $\le 2^{126.38}$)

**Track**: `p256-ecdlp`  
**Candidate**: `rho-neg2-gk-2chain-tau8-12638`  
**Cost Model**: `classical-group-work-v2` / `exploratory-single-review-v1` ($C = 1{,}000$ scalar AArch64 insns/unit)  
**Claimed Bound**: $\log_2(\text{expected total work}) \le \mathbf{126.38}$ (`12638 / 100`)  
**Verified `e_total_log2`**: **`126.376250`** (headroom **`0.003750` bits**, strictly below settled `126.3900` review)

---

## 1. Exact Two-Carry-Chain 65-Insn 24-GPR `4x4` Multiplication (Fixes `bb335a52` & `ddf70fa4`)

Instead of materializing 32 partial products (`ddf70fa4`) or adding three full 64-bit registers (`bb335a52`), each row `i in {0,1,2,3}` computes `l[0..3]` and `h[0..3]` for `a[i] * b[0..3]` and folds them with **strictly 1-bit hardware `PSTATE.C` carry chains** (`assert c in (0, 1)` on every single addition):

- **`i = 0` (`12` insns)**: `MUL z0, a0, b0` writes `z[0]` directly (zero `MOV`), 7 more `MUL`/`UMULH`, then 1 carry chain `z[1..3] = l[1..3] + h[0..2]`, `z[4] = h[3] + C` (`3 ADDS/ADCS + 1 ADC = 4`).
- **`i = 1, 2` (`18` insns each = `36`)**: 8 `MUL`/`UMULH`, then:
  - `l`-chain: `ADDS/ADCS z[i..i+3], l[0..3]` + `ADC z[i+4], xzr, xzr` (`5` insns; `z[i+4]` is provably `0` before the row).
  - `h`-chain: `ADDS/ADCS z[i+1..i+4], h[0..3]` + `ADC z[i+5], xzr, xzr` (`5` insns; `z[i+5]` is provably `0` before the row).
- **`i = 3` (`17` insns)**: 8 `MUL`/`UMULH` + 5 `l`-chain + 4 `h`-chain (`assert c == 0`, since `a*b < 2^512`).
- **Total**: **`12 + 18 + 18 + 17 = 65` scalar AArch64 instructions**.

### Explicit Live Register Map (24 GPRs `<= 31`, 7 Spare)

| Register(s) | Role | Live Across |
| :--- | :--- | :--- |
| `x0..x3` | `a[0..3]` multiplicand limbs | Entire 4x4 loop |
| `x4..x7` | `b[0..3]` multiplier limbs | Entire 4x4 loop |
| `x8..x15` | `z[0..7]` 512-bit product accumulator | Entire 4x4 loop |
| `x16..x19` | `l[0..3]` current row low halves | Current row `i` |
| `x20..x23` | `h[0..3]` current row high halves | Current row `i` |
| `x24..x28` | Unused (5 free + FP/LR/SP excluded) | Zero spills |

---

## 2. Exact Per-Step Instruction Budget (`937` insns/step)

| Component | Insns |
| :--- | ---: |
| `fp_mul_5x_batch_add` | `630` |
| `fp_sqr_1x_lam2` | `106` |
| `batch_fermat_inv_ctrl` | `15` |
| `pass1_load_dx_prefix` | `24` |
| `pass2_unwind_reload` | `24` |
| `fp_add_sub_6x` | `72` |
| `canon_neg_y` | `16` |
| `table_idx_load` | `24` |
| `dp_and_checkpoint` | `14` |
| `edge_and_loop` | `12` |
| **Total (`r_insns_per_step`)** | **`937`** |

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
| `mul4x4_insns` / `gk_red_insns` | `65` / `59` |
| `total_fp_mul_insns` / `total_fp_sqr_insns` | `124` / `104` |
| `r_insns_per_step` / `units_per_step` | `937` / `0.937` |
| `s_cap_log2` / `e_steps_log2` | `129.500001` / `127.825657` |
| `w_walk_log2` / `e_run_log2` | `127.731778` / `127.732104` |
| `peak_mem_log2` | `58.000000` |
| `p_rayleigh_tail` ($e^{-8.0}$) | `0.000335` |
| `p_dp_overflow_markov` | `0.001381` |
| `lo_run_derived` / `lo_run_used` | `0.998283` / **`0.9982`** ($\ge 0.99$) |
| `k_gate` / `p_gate` | `7207203154424689572` / **`0.390703`** ($< 0.45$) |
| **`e_total_log2`** | **`126.376250`** |
| **`claimed_bound`** | **`126.38`** (headroom `0.003750` bits) |

---

## 5. Reproducibility & Limitations

- **Reproduce**: `python3 -B submissions/p256-ecdlp/rho-neg2-gk-2chain-tau8-12638/experiment.py` (default seed `20261217`).
- **Verification**: 2,000+ random `(a, b)` pairs plus boundary inputs (`0`, `1`, `P-1`, `P-2`, `GX`, `GY`) verify exact Montgomery equivalence with every carry asserted in `{0, 1}`.
- **Limitations**: Analytic heuristic expected-work bound under `classical-group-work-v2` / `exploratory-single-review-v1`, not a practical break of P-256.

## 6. Exact Straight-Line AArch64 Instruction Listing (`65` insns total)

```asm
// Row i = 0 (12 insns; MUL writes z0 directly, zero MOV)
mul   x8,  x0, x4      ; umulh x20, x0, x4
mul   x17, x0, x5      ; umulh x21, x0, x5
mul   x18, x0, x6      ; umulh x22, x0, x6
mul   x19, x0, x7      ; umulh x23, x0, x7
adds  x9,  x17, x20    // z1 = l1 + h0
adcs  x10, x18, x21    // z2 = l2 + h1 + C
adcs  x11, x19, x22    // z3 = l3 + h2 + C
adc   x12, x23, xzr    // z4 = h3 + C

// Row i = 1 (18 insns; l-chain + h-chain, strict 1-bit PSTATE.C)
mul   x16, x1, x4      ; umulh x20, x1, x4
mul   x17, x1, x5      ; umulh x21, x1, x5
mul   x18, x1, x6      ; umulh x22, x1, x6
mul   x19, x1, x7      ; umulh x23, x1, x7
adds  x9,  x9,  x16    ; adcs x10, x10, x17
adcs  x11, x11, x18    ; adcs x12, x12, x19
adc   x13, xzr, xzr    // z5 = C (provably 0 before row)
adds  x10, x10, x20    ; adcs x11, x11, x21
adcs  x12, x12, x22    ; adcs x13, x13, x23
adc   x14, xzr, xzr    // z6 = C (provably 0 before row)
// Row i = 2 (18 insns, identical shifted +1 limb into x10..x15)
// Row i = 3 (17 insns, identical shifted +2 limbs into x11..x15; final C=0)
```
Every carry is strictly 1-bit hardware `PSTATE.C` (`assert c in (0, 1)`), with **24 live GPRs (`<= 31`)** and zero spills.

## 7. Prior Unsuccessful Variants
- `ddf70fa4` (`126.38`, rejected): materialized all 32 partial products (`>40` live values).
- `bb335a52` (`126.45`, rejected): used a full 64-bit `c_row` register requiring 4 insns (`ADDS, ADC, ADDS, ADC`) per inner term (`126.565` honest total).
- This submission (`126.38`): eliminates both defects via the exact 24-GPR two-carry-chain `PSTATE.C` schedule above (`65` insns, verified over 5,007 tests including `(2^256-1)^2`, `r_insns = 937`, `e_total = 126.376250 <= 126.38`).
