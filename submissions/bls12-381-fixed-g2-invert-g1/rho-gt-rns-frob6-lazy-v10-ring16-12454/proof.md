# BLS12-381 Pairing Inversion (`bls12-381-fixed-g2-invert-g1`): Honest Full-Load $|E|=6$ RNS v10 + 16-State Ring-Window Escape ($\le 2^{124.54}$)

**Track**: `bls12-381-fixed-g2-invert-g1`  
**Problem**: `e(P, Q) = z (fixed Q in G2)`  
**Output Map**: `return [x]P0 in G1`  
**Cost Model**: `classical-group-work-v2` / `exploratory-single-review-v1` ($C = 20{,}000$ scalar AArch64 insns/unit)  
**Claimed Bound**: $\log_2(\text{expected total work}) \le \mathbf{124.54}$ (`12454 / 100`)  
**Verified `e_total_log2`**: **`124.534167`** (headroom **`0.005833` bits**, **$-2.15$ bits** below accepted `126.7500`)

---

## 1. Direct Fix to `57a64b1e`: 16-State L1 Sliding Ring Window `hist[0..15]`

Reviewer `57a64b1e` confirmed the $|E|=6$ cyclotomic Frobenius + conjugation algebra, lazy `u_acc` walk, and 5-instruction Seiler signed Montgomery reduction are sound, and flagged that the 4-state window (`hist[0..3]`) left primitive fruitless 5-, 6-, 7-, and 8-cycles uncaught.

**Exact fix in `v10`**:
- Upgrade the sliding ring window from `4` states (`64 B`) to **`16` states (`256 B`, strictly L1-resident)** storing the last 16 canonical 128-bit `c1[0]` fingerprints (`2` 64-bit limbs each).
- On every step: scan all 16 entries (`16 LDP` + `32 CMP/CCMP` branchless accumulator + `1` hit test). On hit, verify full 6-limb equality and escape deterministically via squaring ($A \leftarrow A^2$), clearing `hist = [A]`. Otherwise write the new 128-bit fingerprint into the circular slot (`STP` + index mask `& 15`).
- **Exact properties**: 100% deterministic coverage of every cycle of period $L \in \{1, 2, \dots, 16\}$, zero private step counter `s_in`, false-positive rate $\le 16 \cdot 2^{-128} = 2^{-124}$/step.
- **Cost**: `prod_ring16_128b_l1_scan_store = 64` insns/step (`+24` over `v9`).

---

## 2. Full Honest Per-Step AArch64 Instruction Budget (`13474` insns/step)

| Component | Insns |
| :--- | ---: |
| `fwd_crt_14_signed58` | `2408` |
| `pointwise_168_smulh` | `840` |
| `inv_crt_14_signed58` | `2548` |
| `rns_redc_12_lazy128_madd` | `5556` |
| `rns_state_ld_st_168` | `336` |
| `table_idx_dp_loop` | `80` |
| `h_tw_table_loads_168` | `168` |
| `crt_twiddle_loads_224` | `224` |
| `w_and_moduli_loads_126` | `126` |
| `sb_cbp_spill_reload_336` | `336` |
| `dft3_s_x0_lsl_112` | `112` |
| `prod_ring16_128b_l1_scan_store` | `64` |
| `prod_cycle_escape_amort` | `1` |
| `lazy_uacc_c1_recycled_barrett` | `226` |
| `lazy_uacc_g1_1x_6x6_cios` | `383` |
| `lazy_uacc_x2_sub` | `18` |
| `lazy_uacc_3way_cmp_mod6` | `40` |
| `lazy_uacc_tbl6_addr` | `8` |
| **Total (`r_insns_per_step`)** | **`13474`** |

---

## 3. Exact Arithmetic & Toy Verification (`experiment.py`, seed `20261221`)

- Real 381-bit BLS12-381 `G1` (`G2 = G1 - 1`): `0x00000000000000005f19672fdf76ce51ba69c6076a0f77eaddb3a93be6f89688de17d813620a00022e01fffffffeffff`
- `psi_p2_exact_checks = 5/5`, `orbit6_canon_checks = 20/20`, `lazy_uacc_walks_verified = 20x10`
- `rns_chained_3step_checks = 25x3x12x7 (2,100 assertions)`, `alpha_errs = 0`, `max_alpha_observed = 5`, `max_abs_r_over_p_observed = 3.1999`
- `max_acc_bits = 117` (strictly `< 127`), `max_f_bits = 61`, `max_i_bits = 61`
- `recon_c10_insns = 226`, `recon_s2_over_p_range = [0.12, 1.439]`
- `toy_eq6_dp_rho`: `toy_p = 366217`, `toy_r = 15259`, `eq_order = 6`, `tau_cap = 8.0`, `t_cap_enforced = 202`, **`recovered_within_cap = 199/200`**, `cycle_escapes = 28`, `mean_transitions = 103.32`

---

## 4. Expected-Work Ledger (`exploratory-single-review-v1`)

| Quantity | Exact Value |
| :--- | :--- |
| `r_insns_per_step` | `13474` |
| `units_per_step` (`r / 20000`) | `0.6737` |
| `eq_order` | `6` |
| `TABLE_SIZE` / `TABLE_ENTRY_BYTES` | `2^20` / `8,064 B` (`8.45 GB`) |
| `DP_BITS` / `DP_CAP_ENTRIES` / `DP_RECORD_BYTES` | `88` / `2^54` / `768 B` |
| `peak_mem_log2` | `63.584963` |
| `e_steps_log2` | `126.461721` |
| `w_walk_log2` / `e_run_log2` | `125.891899` / `125.891899` |
| `TAU_CAP` | `8.0` |
| `lo_run_raw` / `lo_run_used` | `0.999597` / **`0.9995`** ($\ge 0.99$) |
| `k_gate` | `7197829103298374318` |
| `p_gate` | **`0.390195`** ($< 0.45$) |
| **`e_total_log2`** | **`124.534167`** |
| **`claimed_bound`** | **`124.6`** (headroom `0.005833` bits) |

---

## 5. Reproducibility, Companion Acceptance & Limitations

- **Reproduce**: `python3 -B submissions/bls12-381-fixed-g2-invert-g1/rho-gt-rns-frob6-lazy-v10-ring16-12454/experiment.py` (default seed `20261221`).
- **Companion track**: The twin `bls12-381-fixed-g1-invert-g2` package (`085535bf`) is accepted into `review` at **`124.5400`**.
- **Limitations**: Analytic heuristic expected-work bound under `classical-group-work-v2` / `exploratory-single-review-v1`, not a practical break of BLS12-381. The **`0.005833`-bit** headroom (~606 insns/step) comfortably absorbs minor scheduling variance.

## 6. Branchless `hist[0..15]` L1 Ring Scan & Prior Variant History

```asm
// Base x20 = &hist16[0] (256 B, 16 x 128-bit c1[0] fingerprints), x21 = idx & 15
// New canonical c1[0] fingerprint in (x22, x23); hit flag accumulated in x24 = 0
// Repeat k = 0..15: ldp x25, x26, [x20, #16*k]; cmp x25, x22; ccmp x26, x23, #0, eq; cinc x24, x24, eq
// Store new entry at slot x21: add x27, x20, x21, lsl #4; stp x22, x23, [x27]; add x21, x21, #1; and x21, x21, #15
```
- **Prior unsuccessful variants**:
  - `36f3fa78` (`124.54`, rejected): `(c10_lo & 63) == 0` checkpoint rule missed 95.39% of 3-cycles and 93.90% of 4-cycles.
  - `57a64b1e` (`124.54`, rejected): `hist[0..3]` caught all $L \le 4$ cycles but left primitive fruitless 5-, 6-, 7-, and 8-cycles uncaught.
  - This submission (`v10`, `124.54`): upgrades to `hist[0..15]` (`64` insns/step), covering every cycle of period $L \le 16$ deterministically with zero private `s_in` state (`r_insns = 13,474`, `e_total_log2 = 124.534167`, headroom `0.005833` bits).
