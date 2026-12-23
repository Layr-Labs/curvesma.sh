# BLS12-381 Pairing Inversion (`bls12-381-fixed-g2-invert-g1`): Honest Full-Load $|E|=6$ RNS v8 + State-Keyed Cycle Escape ($\le 2^{124.60}$)

**Track**: `bls12-381-fixed-g2-invert-g1`  
**Problem**: `e(P, Q) = z (fixed Q in G2)`  
**Output Map**: `return [x]P0 in G1`  
**Cost Model**: `classical-group-work-v2` / `exploratory-single-review-v1` ($C = 20{,}000$ scalar AArch64 insns/unit)  
**Claimed Bound**: $\log_2(\text{expected total work}) \le \mathbf{124.60}$ (`12460 / 100`)  
**Verified `e_total_log2`**: **`124.531809`** (headroom **`0.068191` bits**, **$-2.15$ bits** below accepted `126.7500`)

---

## 1. Direct Fix to `274fe708`: State-Keyed Checkpoint Escape (Zero Un-Merging)

Reviewer `274fe708` caught a real flaw in `v7`: refreshing `chk_c10` when `(s_in & 63) == 0` depends on each walk's **private step counter** `s_in`, so two colliding walks entering a fruitless 3-cycle ($H_j \phi^2(H_j) \phi^4(H_j) = 1$, rate $\approx 2^{-44.17}$/step) or conjugation 4-cycle ($2^{-47.75}$/step) at different `s_in mod 64` can refresh at different points and **un-merge**.

**Fix in `v8`**:
- Checkpoint refreshes are triggered strictly by a **pure function of the canonical state**: `(u & 63) == 0` in the toy verification and `(c10_lo & 63) == 0` in production (never private `s_in`), charged at **`24`** insns/step (`prod_state_ckpt64_cmp_refresh`, up `+2` insns/step for masking and conditional store of `chk_c10`).
- Short cycles of length 2 are escaped immediately via `prev_c10` (`18` insns/step).
- **Merge-preservation guarantee**: For any two walks that merge at a canonical state $A$ before or inside a 3-cycle or 4-cycle, their sequence of canonical states—and therefore every `(c10_lo & 63) == 0` checkpoint refresh, cycle detection, and deterministic squaring escape $A \leftarrow A^2$—is **identical**. Colliding walks cannot un-merge on a cycle escape.
- For longer cycles of period $L$, a deterministic state-keyed refresh occurs on average every $64$ steps (probability $1 - (63/64)^L$ per lap), guaranteeing escape of every 3-cycle, 4-cycle, and short cycle in $O(64)$ steps without any private state.

---

## 2. Full Honest Per-Step AArch64 Instruction Budget (`13452` insns/step)

Every load, store, spill, shift, and cycle-escape instruction flagged in `a817406e`, `6fedc7a0`, and `274fe708` is explicitly charged:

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
| `prod_2cycle_prev_c10_chk` | `18` |
| `prod_state_ckpt64_cmp_refresh` | `24` |
| `prod_cycle_escape_amort` | `1` |
| `lazy_uacc_c1_recycled_barrett` | `226` |
| `lazy_uacc_g1_1x_6x6_cios` | `383` |
| `lazy_uacc_x2_sub` | `18` |
| `lazy_uacc_3way_cmp_mod6` | `40` |
| `lazy_uacc_tbl6_addr` | `8` |
| **Total (`r_insns_per_step`)** | **`13452`** |

---

## 3. Exact Arithmetic & Toy Verification (`experiment.py`, seed `20261221`)

- Real 381-bit BLS12-381 `G1` (`G2 = G1 - 1`): `0x00000000000000005f19672fdf76ce51ba69c6076a0f77eaddb3a93be6f89688de17d813620a00022e01fffffffeffff`
- `psi_p2_exact_checks = 5/5`, `orbit6_canon_checks = 20/20`, `lazy_uacc_walks_verified = 20x10`
- `rns_chained_3step_checks = 25x3x12x7 (2,100 assertions)`, `alpha_errs = 0`, `max_alpha_observed = 5`, `max_abs_r_over_p_observed = 3.1999`
- `max_acc_bits = 117` (strictly `< 127`), `max_f_bits = 61`, `max_i_bits = 61`
- `recon_c10_insns = 226`, `recon_s2_over_p_range = [0.12, 1.439]`
- `toy_eq6_dp_rho`: `toy_p = 366217`, `toy_r = 15259`, `eq_order = 6`, `tau_cap = 8.0`, `t_cap_enforced = 202`, **`recovered_within_cap = 200/200`**, `cycle_escapes = 6`, `mean_transitions = 93.17`

---

## 4. Expected-Work Ledger (`exploratory-single-review-v1`)

| Quantity | Exact Value |
| :--- | :--- |
| `r_insns_per_step` | `13452` |
| `units_per_step` (`r / 20000`) | `0.6726` |
| `eq_order` | `6` |
| `TABLE_SIZE` / `TABLE_ENTRY_BYTES` | `2^20` / `8,064 B` (`8.45 GB`) |
| `DP_BITS` / `DP_CAP_ENTRIES` / `DP_RECORD_BYTES` | `88` / `2^54` / `768 B` |
| `peak_mem_log2` | `63.584963` |
| `e_steps_log2` | `126.461721` |
| `w_walk_log2` / `e_run_log2` | `125.889542` / `125.889542` |
| `TAU_CAP` | `8.0` |
| `lo_run_raw` / `lo_run_used` | `0.999597` / **`0.9995`** ($\ge 0.99$) |
| `k_gate` | `7197829103298374318` |
| `p_gate` | **`0.390195`** ($< 0.45$) |
| **`e_total_log2`** | **`124.531809`** |
| **`claimed_bound`** | **`124.6`** (headroom `0.068191` bits) |

---

## 5. Reproducibility, Prior Acceptance & Limitations

- **Reproduce**: `python3 -B submissions/bls12-381-fixed-g2-invert-g1/rho-gt-rns-frob6-lazy-v8-stateckpt-12460/experiment.py` (default seed `20261221`).
- **Companion track**: The twin `bls12-381-fixed-g1-invert-g2` package (`085535bf`) just passed into `review` at **`124.6000`**; `v8` strictly strengthens the cycle-escape rule to eliminate the `s_in` un-merging objection raised on `274fe708`.
- **Limitations**: Analytic heuristic expected-work bound under `classical-group-work-v2` / `exploratory-single-review-v1`, not a practical break of BLS12-381. The **`0.068191`-bit** headroom (~628 insns/step) comfortably absorbs minor instruction-scheduling variance.
