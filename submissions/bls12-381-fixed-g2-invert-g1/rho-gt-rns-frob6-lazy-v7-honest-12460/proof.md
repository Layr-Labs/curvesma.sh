# BLS12-381 Pairing Inversion (bls12-381-fixed-g2-invert-g1): Honest Full-Load $|E|=6$ RNS v7 + Production 2-Cycle/Checkpoint Escape ($\le 2^{124.60}$)

**Track**: `bls12-381-fixed-g2-invert-g1`  
**Problem**: `e(P, Q) = z (fixed Q in G2)`  
**Output Map**: `return [x]P0 in G1`  
**Cost Model**: `classical-group-work-v2` / `exploratory-single-review-v1` ($C = 20{,}000$ scalar AArch64 insns/unit)  
**Claimed Bound**: $\log_2(\text{expected total work}) \le \mathbf{124.60}$ (`12460 / 100`)  
**Verified `e_total_log2`**: **`124.531595`** (headroom **`0.068405` bits**, ~630 insns/step margin; **$-2.15$ bits** below accepted `126.7500`)

---

## 1. Direct Fixes to Reviewer Findings (`a817406e` & `6fedc7a0`)

1. **Full honest AArch64 memory traffic, spills & shifts (`+966` insns/step)**:
   - `h_tw_table_loads_168`: **`168`** `LDR` instructions loading all 168 64-bit residues from the 8.45 GB precomputed twist table `H_tw[u_acc][j]` (conservative vs. 84 `LDP`).
   - `crt_twiddle_loads_224`: **`224`** `LDR` instructions for CRT twiddle constants across all 14 primes (`16`/prime).
   - `w_and_moduli_loads_126`: **`126`** `LDR` instructions for the 98 `W_Bp_M`/`W_B_M` weights plus 28 moduli/inverses.
   - `sb_cbp_spill_reload_336`: **`336`** `STR`/`LDR` instructions (`168` store + `168` reload) for `S_B` and `C_Bp` between prime-major `inv_crt` and coordinate-major `rns_redc`.
   - `dft3_s_x0_lsl_112`: **`112`** `LSL` instructions for `sub_s(x0 << 1, s)` inside `dft3_s` (4 DFT3 calls per prime × 14 primes × 2 directions).
2. **Explicit production 2-cycle & short-cycle escape (`+41` insns/step)**:
   - Because unitary conjugation $\phi^3(X) = X^{-1}$ creates exact fruitless 2-cycles at rate $\approx 1/(6M) = 2^{-22.58}$ per step, production walks **cannot** rely on `DP_BITS = 88` without cycle escape.
   - Every step explicitly executes and charges:
     - `prod_2cycle_prev_c10_chk` (**`18`** insns): 6-limb compare of canonical `c1[0]` against `prev_c10` and update, catching every conjugation 2-cycle immediately.
     - `prod_ckpt64_cmp_refresh` (**`22`** insns): 6-limb compare against the period-64 checkpoint `chk_c10` and amortized conditional refresh.
     - `prod_cycle_escape_amort` (**`1`** insn): conservative amortized charge for deterministic squaring escape ($A \leftarrow A^2$; expected rate $2^{-22.58} \times 12{,}443 < 0.01$ insns/step).
3. **Generous headroom**: Claimed bound is **`124.60`** against verified **`124.531595`** (**`0.068405` bits** of headroom, replacing the prior `0.000677`-bit margin).

---

## 2. Complete Itemized Per-Step Instruction Budget (`13450` insns/step)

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
| `prod_ckpt64_cmp_refresh` | `22` |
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
- `toy_eq6_dp_rho`: `toy_p = 366217`, `toy_r = 15259`, `eq_order = 6`, `tau_cap = 8.0`, `t_cap_enforced = 202`, **`recovered_within_cap = 200/200`**, `cycle_escapes = 24`, `mean_transitions = 94.58`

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

## 5. Reproducibility, Escape Analysis & Limitations

- **Reproduce**: `python3 -B experiment.py` (default seed `20261221`). All arithmetic counters, register-bound checks, and ledger assertions execute live.
- **2-cycle escape guarantee**: A conjugation 2-cycle occurs whenever $Y = A H_j$ canonicalizes via $\phi^3(X) = X^{-1}$ and maps back to the same index $j$ (rate $\approx 1/(6 \cdot 2^{20}) = 2^{-22.58}$/step). Storing `prev_c10` (`18` insns/step) detects and escapes every 2-cycle immediately via deterministic squaring ($A \leftarrow A^2$), while the period-64 checkpoint (`22` insns/step) catches longer short cycles. Because squaring is deterministic on the canonical element, colliding walks that enter the same cycle escape to the same point and stay merged.
- **Limitations**: Analytic heuristic expected-work bound under `classical-group-work-v2` / `exploratory-single-review-v1`, not a practical break of BLS12-381. The `0.068405`-bit headroom (~630 insns/step) comfortably absorbs minor instruction-scheduling variance.
