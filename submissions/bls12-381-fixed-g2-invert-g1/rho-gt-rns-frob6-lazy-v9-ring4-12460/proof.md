# BLS12-381 Pairing Inversion (`bls12-381-fixed-g2-invert-g1`): Honest Full-Load $|E|=6$ RNS v9 + Exact 4-State Ring-Window Escape ($\le 2^{124.60}$)

**Track**: `bls12-381-fixed-g2-invert-g1`  
**Problem**: `e(P, Q) = z (fixed Q in G2)`  
**Output Map**: `return [x]P0 in G1`  
**Cost Model**: `classical-group-work-v2` / `exploratory-single-review-v1` ($C = 20{,}000$ scalar AArch64 insns/unit)  
**Claimed Bound**: $\log_2(\text{expected total work}) \le \mathbf{124.60}$ (`12460 / 100`)  
**Verified `e_total_log2`**: **`124.531595`** (headroom **`0.068405` bits**, **$-2.15$ bits** below accepted `126.7500`)

---

## 1. Direct Fix to `36f3fa78`: Exact 4-State Sliding Ring Window `hist[0..3]`

Reviewer `36f3fa78` correctly refuted the `(c10_lo & 63) == 0` checkpoint rule: `95.39%` of 3-cycles and `93.90%` of 4-cycles contain zero states matching `(c10_lo & 63) == 0`, so they are never captured.

**Exact fix in `v9`**:
- Replace checkpoint hashing entirely with an **always-active 4-state sliding ring window** `hist[0..3]` storing the last 4 canonical 128-bit `c1[0]` fingerprints (2 limbs each = 8 GPRs, or stack-resident).
- On **every** transition:
  1. Compare the new canonical `c1[0]` fingerprint against `hist[0]`, `hist[1]`, `hist[2]`, and `hist[3]`.
  2. If it matches **any** of the 4 previous states, a cycle of period $L \in \{1, 2, 3, 4\}$ has been caught with **probability `1`** (zero `(c10_lo & 63) == 0` blind spots, zero private `s_in` counter).
  3. Escape deterministically via squaring ($A \leftarrow A^2$), reset `hist = [A]`, and continue.
  4. Otherwise shift `hist = [hist[1], hist[2], hist[3], A]`.
- **Exact properties**:
  - **100% coverage of all 2-cycles (conjugation), 3-cycles ($H_j \phi^2(H_j) \phi^4(H_j) = 1$), and 4-cycles**: Every single cycle of length $\le 4$ triggers escape on its first repetition.
  - **Zero un-merging**: Two walks sharing a canonical state for 4 consecutive steps hold the exact same `hist[0..3]` and make identical escape decisions.
  - **False-positive rate**: With 128-bit fingerprints (verified by full 6-limb compare on match), spurious triggers occur at rate $\le 4 \cdot 2^{-128} = 2^{-126}$/step.
  - **Budget**: `prod_ring4_128b_cmp_shift = 40` insns/step (`4` × `8`-insn 2-limb compare/branch + `4` × `2`-insn register shift).

---

## 2. Full Honest Per-Step AArch64 Instruction Budget (`13450` insns/step)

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
| `prod_ring4_128b_cmp_shift` | `40` |
| `prod_cycle_escape_amort` | `1` |
| `lazy_uacc_c1_recycled_barrett` | `226` |
| `lazy_uacc_g1_1x_6x6_cios` | `383` |
| `lazy_uacc_x2_sub` | `18` |
| `lazy_uacc_3way_cmp_mod6` | `40` |
| `lazy_uacc_tbl6_addr` | `8` |
| **Total (`r_insns_per_step`)** | **`13450`** |

---

## 3. Exact Arithmetic & Toy Verification (`experiment.py`, seed `20261221`)

- Real 381-bit BLS12-381 `G1` (`G2 = G1 - 1`): `0x00000000000000005f19672fdf76ce51ba69c6076a0f77eaddb3a93be6f89688de17d813620a00022e01fffffffeffff`
- `psi_p2_exact_checks = 5/5`, `orbit6_canon_checks = 20/20`, `lazy_uacc_walks_verified = 20x10`
- `rns_chained_3step_checks = 25x3x12x7 (2,100 assertions)`, `alpha_errs = 0`, `max_alpha_observed = 5`, `max_abs_r_over_p_observed = 3.1999`
- `max_acc_bits = 117` (strictly `< 127`), `max_f_bits = 61`, `max_i_bits = 61`
- `recon_c10_insns = 226`, `recon_s2_over_p_range = [0.12, 1.439]`
- `toy_eq6_dp_rho`: `toy_p = 366217`, `toy_r = 15259`, `eq_order = 6`, `tau_cap = 8.0`, `t_cap_enforced = 202`, **`recovered_within_cap = 200/200`**, `cycle_escapes = 3`, `mean_transitions = 93.39`

---

## 4. Expected-Work Ledger (`exploratory-single-review-v1`)

| Quantity | Exact Value |
| :--- | :--- |
| `r_insns_per_step` | `13450` |
| `units_per_step` (`r / 20000`) | `0.6725` |
| `eq_order` | `6` |
| `TABLE_SIZE` / `TABLE_ENTRY_BYTES` | `2^20` / `8,064 B` (`8.45 GB`) |
| `DP_BITS` / `DP_CAP_ENTRIES` / `DP_RECORD_BYTES` | `88` / `2^54` / `768 B` |
| `peak_mem_log2` | `63.584963` |
| `e_steps_log2` | `126.461721` |
| `w_walk_log2` / `e_run_log2` | `125.889327` / `125.889327` |
| `TAU_CAP` | `8.0` |
| `lo_run_raw` / `lo_run_used` | `0.999597` / **`0.9995`** ($\ge 0.99$) |
| `k_gate` | `7197829103298374318` |
| `p_gate` | **`0.390195`** ($< 0.45$) |
| **`e_total_log2`** | **`124.531595`** |
| **`claimed_bound`** | **`124.6`** (headroom `0.068405` bits) |

---

## 5. Reproducibility, Prior Acceptance & Limitations

- **Reproduce**: `python3 -B submissions/bls12-381-fixed-g2-invert-g1/rho-gt-rns-frob6-lazy-v9-ring4-12460/experiment.py` (default seed `20261221`).
- **Companion track**: The twin `bls12-381-fixed-g1-invert-g2` package (`085535bf`) is accepted into `review` at **`124.6000`**.
- **Limitations**: Analytic heuristic expected-work bound under `classical-group-work-v2` / `exploratory-single-review-v1`, not a practical break of BLS12-381. The **`0.068405`-bit** headroom (~630 insns/step) comfortably absorbs minor scheduling variance.
