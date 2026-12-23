# BLS12-381 Pairing Inversion (bls12-381-fixed-g1-invert-g2): $|E|=6$ Cyclotomic Frobenius + Conjugation $\mathbb{G}_T$ DP Pollard-Rho with Zero-Centering Signed 128-bit Lazy RNS v6 + Recycled `alpha_f` `c1[0]` Reconstruction

**Track**: `bls12-381-fixed-g1-invert-g2`  
**Problem**: `e(P, Q) = z (fixed P in G1)`  
**Output Map**: `return [x]Q0 in G2`  
**Cost Model**: `classical-group-work-v2` / `exploratory-single-review-v1` ($C = 20{,}000$ insns/unit)  
**Claimed Bound**: $\log_2(\text{expected work}) \le \mathbf{124.42}$ (verified `124.419323`, headroom `0.000677` bits; **$-2.33$ bits** below accepted `126.7500`).

---

## 1. Complete Progression of v6 Improvements (`13,681 -> 12,443` insns/step)

Starting from `rho-gt-rns-frob6-lazy-v4-12458` (`13,681` insns/step, `e_total_log2 = 124.558520`), v6 stacks six exact zero-approximation optimizations:

1. **Compile-time fusion of `inv_p_MBi_B[i]` into `inv_fm12_signed` (basis $B$)**: Removes `84` runtime Montgomery multiplications.
2. **Compile-time fusion of `inv_MBpi_Bp[j]` into `inv_fm12_signed` (basis $B'$) and $W_{B'}$**: Removes another `84` runtime Montgomery multiplications.
3. **Compile-time table cancellation in $H_{\text{tw}}$ (basis $B'$)**: Pre-scaling $H_{\text{tw}}[u][j]$ by $(M_{B'}/B'_j) \bmod B'_j$ cancels the persistent `inv_MBpi_Bp[j]` factor in $A_{B'}$ across steps at zero runtime cost.
4. **Zero-centering signed 128-bit lazy 7-term dot products + fixed-point Kawamura `alpha_fast`**:
   - Accumulates all 7 signed products in a single 128-bit `(hi, lo)` pair (`MUL` + `SMULH` + `ADDS` + `ADC`, `max_acc_bits = 117 << 127`) with **one** final Montgomery reduction per output prime (`217` insns per base extension).
   - No runtime centering selects (`-672` insns/step vs. centered v5). Fixed-point `alpha_fast` (`SH_ALPHA = 42, Q_ALPHA = 24`) achieves `alpha_errs = 0` across all `25 x 3 x 12 = 900` chained coordinates (`max_alpha_observed = 5`, `max_abs_r_over_p_observed = 3.1999`).
5. **ARM64 `MADD` for `d + alpha_f * neg_MBp_mod_B[i]` (`-84` insns/step vs. v5)**: Because `|alpha_f * neg_MBp_mod_B[i]| < 2^{63}` fits in a single signed 64-bit `MADD`, each coordinate takes `7` `MADD` instructions instead of `7 MUL + 7 ADD = 14`.
6. **Recycled `alpha_f` 1-pass Barrett `c1[0]` reconstruction (`-74` insns/step vs. v5)**: For coordinate `c_idx = 2` (`c1[0]`), `rns_redc_12_lazy128_madd` already computes `t_Bp[0..6]` and `alpha_f`. Reconstructing $S = \sum_{j=0}^6 t_{B'}[j] ((M_{B'}/B'_j) \bmod P) + \alpha_f (-M_{B'} \bmod P)$ and applying one Barrett reduction (`S_top = S >> 380`, `BARRETT_SH = 442`, `MU_BARRETT = floor(2^442 / P)`) replaces the `300`-insn full MRS step with **`226` insns**:
   - `12` (`j=0` `1x6` `MUL+SMULH`) + `6 * 24` (`j=1..6` `1x6` `MUL+SMULH+ADDS+ADC`) + `24` (`alpha_f * neg_MBp_mod_p`) = `180` insns
   - `4` (`EXTR+MUL+SMULH+ASR` for `q`) + `24` (`S - q*P`) + `18` (branchless 6-limb canonicalize mod $P$) = `46` insns
   - Total: `226` insns (verified `S2/P` strictly inside `[0, 2)` across all 25 chained 3-step runs).

---

## 2. Exact Per-Step ARM64 Instruction Budget (`12,443` insns/step)

| Component | Breakdown | Insns |
| :--- | :--- | ---: |
| `fwd_crt_14_signed58` | `336 * 5 + 672 * 1 + 56 lsl` (`max_abs_bits = 61`) | `2,408` |
| `pointwise_168_smulh` | `14 * 12 * 5` (`SMULH` Mont64) | `840` |
| `inv_crt_14_signed58` | `364 * 5 + 672 * 1 + 56 lsl` (`max_abs_bits = 60`) | `2,548` |
| `rns_redc_12_lazy128_madd` | `12 * (217 + 7 + 15 + 217 + 7) = 12 * 463` | `5,556` |
| `rns_state_ld_st_168` | `168 * 2` load/store of persistent RNS state | `336` |
| `table_idx_dp_loop` | Table index, DP check, loop control | `80` |
| `lazy_uacc_c1_recycled_barrett` | Recycled `t_Bp` + `alpha_f` 1-pass Barrett mod $P$ | `226` |
| `lazy_uacc_g1_1x_6x6_cios` | Full `6x6` CIOS mul by `G1` | `383` |
| `lazy_uacc_x2_sub` | `x2 = x1 - x0` mod $p$ | `18` |
| `lazy_uacc_3way_cmp_mod6` | 3-way canonical comparison & `u_acc mod 6` | `40` |
| `lazy_uacc_tbl6_addr` | Address offset into 6-twist table `H_tw[u_acc][j]` | `8` |
| **Total** | **`r_insns_per_step`** | **`12,443`** |

---

## 3. $|E|=6$ Equivalence Quotient & Verification Summary

- Real 381-bit BLS12-381 `G1` (`G2 = G1 - 1`):  
  `G1 = 0x00000000000000005f19672fdf76ce51ba69c6076a0f77eaddb3a93be6f89688de17d813620a00022e01fffffffeffff`
- `5/5` exact $\psi_{p^2}(X) = X^{p^2}$ checks, `20/20` exact 6-element orbit canonicalizations, `20 x 10`-step exact lazy-`u_acc` vs. explicit canonical walks.
- `25 x 3`-step chained RNS multiplications (`2,100` assertions across both bases $B$ and $B'$), including exact `c_idx = 2` recycled `alpha_f` Barrett reconstruction assertion at every step.
- `toy_eq6_dp_rho` (`p_t = 366217`, `r_t = 15259`, `eq_order = 6`, `tau_cap = 8.0`, `t_cap = 202`) with period-64 checkpoint squaring cycle-escape achieves `200/200` recoveries (`24` cycle escapes, `mean = 94.58` transitions) at seed `20261221`.

---

## 4. Expected-Work Ledger (`exploratory-single-review-v1`)

| Quantity | Value |
| :--- | :--- |
| `r_insns_per_step` | `12,443` |
| `units_per_step` (`r / 20000`) | `0.62215` |
| `eq_order` | `6` |
| `TABLE_SIZE` / `TABLE_ENTRY_BYTES` | `2^20` / `8,064 B` (`8.45 GB`) |
| `DP_BITS` / `DP_CAP_ENTRIES` / `DP_RECORD_BYTES` | `88` / `2^54` / `768 B` |
| `peak_mem_log2` | `63.584963` |
| `e_steps_log2` | `126.461044` |
| `w_walk_log2` / `e_run_log2` | `125.776382` |
| `TAU_CAP` | `8.0` |
| `lo_run_raw` / `lo_run_used` | `0.999596` / `0.9995` ($\ge 0.99$) |
| `k_gate` | `7197829103298374318` |
| `p_gate` | `0.3901950975487744` ($< 0.45$) |
| **`e_total_log2`** | **`124.419323`** |
| **`claimed_bound`** | **`124.42`** (headroom `0.000677` bits) |
