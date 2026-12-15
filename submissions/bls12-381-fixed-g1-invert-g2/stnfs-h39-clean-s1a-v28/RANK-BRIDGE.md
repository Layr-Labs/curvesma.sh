# Stage-3 Linear Algebra & Rank-Bridge (`fm = 21`, `U33`, `W24`, `H3 = 7.48x` / `7.21x`)

**Scope:** Conservative Stage-3 filtering (`coupled_2d_np_row_rejection`), Direct-Fold Block Wiedemann (`m = 32768`, `n = 512`, `4` Schirokauer columns, surplus `+6`), Native Good–Thomas PFA (`2^31*10177`), and explicit reconciliation of `U33` ladder statistics vs `_sge_z12_core` rows/entries.

---

## 1. Exact Terminology & Conservative `U33` Pricing (`98.7624 U_unit`)

To keep the Stage-3 counts completely unambiguous across the L-LA C ladder, Python SGE simulator, and production pricing:
- **Exact L-LA FVS+PRUNE accounting identity at `U33 W24` (`verify_stage3_hx.py:u33_fvs_reconcile`):** After sparse Markowitz SGE stops at average 6-bucket row weight `W_tgt = 24`, the surviving sparse matrix has `n_cols_post = 1,320.5` post-SGE columns and `N_sw_sparse = n_cols_post + 6 = 1,326.5` alive sparse rows (mean across 2 seeds). L-LA FVS+PRUNE then partitions those `1,320.5` columns into `n_piv = 891.5` strict lower-triangular pivot columns (`L_rec`, folded implicitly during each SpMV) and `c_live_sparse = 429.0` active feedback-vertex-set columns. Adding the `h_omit = 249` conservatively omitted middle-band (`[0.68, 0.80]`) columns to **both** yields the exact identities:
  $$c_{\mathrm{live}} = c_{\mathrm{live,sparse}} + h_{\mathrm{omit}} = 429.0 + 249 = 678.0 \;\; (`7.89295882e-8 * U_lad`),$$
  $$N_{\mathrm{sw,lad}} = N_{\mathrm{sw,sparse}} + h_{\mathrm{omit}} = c_{\mathrm{live,sparse}} + n_{\mathrm{piv}} + 6 + h_{\mathrm{omit}} = c_{\mathrm{live}} + n_{\mathrm{piv}} + 6 = 1{,}575.5 \;\; (`1.834123395e-7 * U_lad`).$$
  Every Block Wiedemann SpMV pass (`price_stage3_point_live`) traverses all `N_sw = Up * nsw_cap` surviving pre-fold rows (`W_row_cap = 24.57` entries/row >= `U33` observed `W_row_exp_max = 24.023`, so `N_sw * W_row_cap` bounds the expanded 6-bucket nonzeros traversed per SpMV pass) plus `c_live * fold_ir` for dense L-LA folding across the `c_live` active FVS columns.
- **`N_sw` / `N_sw_rows` (`n_act`) & `N_entries_z12` (`nnz_exp = n_exp + n_wm`) inside `_sge_z12_core`:** In the pure-Python `verify_real_alg_scaled.py:_sge_z12_core` verifier (which evaluates post-SGE rows directly without L-LA FVS splitting), `N_sw_rows` is the active row count `n_act = c_live + 6` and `N_entries_z12` (`nnz_exp`) is the exact total expanded 6-bucket nonzero entry count.
- **Consistent `H3` Envelope Assignment:** `h3_mult = 7.476991` (`7.48x`) caps active columns (`c_live/U`), and `h3_nsw_mult = 7.214916` (`7.21x`) caps **both** surviving row ratios (`N_sw_rows`) and expanded-entry ratios (`N_entries_z12`, plus `md_cal["poisson_nw_max"] = 1.8444 <= 7.2149`) across `verify_real_alg_scaled.py:762` and `verify_stage3_hx.py`.

| Stage-3 Quantity | Value | Billed / Verified In |
|---|---|---|
| Operating point | `B_f = 80.25`, `B_g = 79.75`, `exc = 0.11`, `log2(U_p) = 71.669597` | `cm_data.json` |
| Filtering mode | `fm = 21`, `coupled_2d_np_row_rejection`, `t_mid_lo = 0.68`, `t_dense = 0.80`, `W24`, `cmax = 255` | `verify_stage3_hx.py` |
| Conservative envelope | `H3 = 7.48x` cols (`7.476991`), `7.21x` rows/entries (`7.214916`), `nc_cap = 5.9015583e-7`, `nsw_cap = 1.3233046e-6` | `verify_stage3_hx.py` |
| Live `N_cap` & BW SZ | `N_cap = 2,216,486,936,049,764`, live `p_bw_joint_log2 = -35.023240` (`<= -33.0`) | `verify_stage3_hx.py` + `audit_cm.py` |
| Billed costs | `linear_algebra = 98.7624 U_unit` (live `98.7594`), `matrix_generator = 88.8664 U_unit` (live `88.8634`) | `verify_stage3_hx.py` |
| Hot kernel charges | `fold_drow = 465.0 Ir` (live `456`), `c_row_chi = 330.0 Ir` (live `228`), `tg4_unit = 6.40` (live `6.125`), `tg4_gen = 20.25` (live `19.50`), `fr_mat_mac9 = 80.0` (live `78`), `mont4 = 165` (live `157`) | `KERNELS_LA.md` + `verify_kernels.py` |
| Native PFA NTT | `N_pfa = 2^31*10177 = 21,854,941,085,696` (Rader `q = 10177 -> 32768`, zero CRT, exact `R_BLS - 1` factorization + primitive root `g = 7`) | `certify_bounds.py:verify_native_pfa_fr_ntt_live` |
| Stage-3 & Stage-1 RAM | `13.01189 EiB` (`dense_owner`, `< 16 EiB`), Stage-1 owner peak `5.7812 EiB` (`leaf-11`; `6.9275 EiB` `leaf-9`, `< 16 EiB`) | `certify_bounds.py:cert_s5_ram_caps` |
| Retention floor | `U33` measured `one_minus_h_min = 0.027274` -> Stage-4 bills `0.020000` (`26.7%` cushion) | `verify_stage3_hx.py` + `verify_stage4_boot.py` |

---

## 2. Empirical Calibration & Honest Extrapolation Scope (`H3`)

1. **14-Scale `U20..U33` Coupled Ladder (`v2_tables.b85["s3_ladder"]`):** `34` total seeds, `14` reconstruction seeds, `4` trim pairs, strictly decreasing `c_live/U_lad` and `N_sw_exp_U_mean` across all `14` scales (`U20` through `U33`, `678.0 >= 600` active columns at `U33`, `0` lost columns, `0` missing reconstructions, max 6-bucket coeff `<= 255`).
2. **Direct Unrescaled Real-Algebraic Calibration (Zero Marginal-Degree Rescaling):**
   - **Live in `core`:** Genuine irreducible CRT `deg-(4, 4)` matrix (`s3_real_alg.b85`, `U = 157k`, `R/U = 0.11`, `u = (2.004, 2.017)`) verified live in `verify_s34_aux.py:verify_packed_real_alg_44` (`real_over_dick_z12` ratios well below `H3 = 7.48x / 7.21x`; `fast_core=True` skips full back-substitution reconstruction in `core` for speed, while `diagnostics` runs `check_recon=True` with `0` missing reconstructions, and `core` separately verifies live reconstruction in `verify_s3_klp_peel_and_missing_recon`).
   - **Stored `B = 3M` certificate (`s4_certs.b85`):** `deg-(4, 4)` at `B = 3,000,000`, `U = 433,572`, `R/U = 0.11`: `real_c_live = 900`, `real_rows = 906`, legacy entry count (`real_N_sw`) `= 19,025`, `real_missing_recon = 0`, `real_lost_cols = 0`, `real_rank_mod_q = 899 / 900` (1-dimensional kernel mod $q$), with `real_over_syn_cols = 0.4139`, `real_over_syn_rows = 0.4155`, `real_over_syn_entries = 0.5080` (`> 14x` headroom below `H3 = 7.48x / 7.21x`).
   - **Live in `diagnostics`:** High-`u` `(3, 3)` real-algebraic matrix (`s3_real_alg.b85`, `u_f, u_g >= 5.20`) AND full `check_recon=True` (`0` missing reconstructions) on `deg-(4, 4)` verified live in `verify_real_alg_scaled.py:verify_packed_real_alg_33_both_hiu` and `verify_packed_real_alg_44`.
3. **Same-Matrix Full-vs-Proxy Domination:** Live `U = 40,960` verification (`_same_matrix_full_vs_proxy_ladder_z12`) confirms bit-identical retained `Z[zeta_12]` coefficients, `full_nl <= proxy_nl`, `full_entries / proxy_entries < 1.0`, and `0` lost columns, plus live `verify_hx_on_filtered_matrix`.
4. **Honest Scope:** Extrapolation from `U_lad <= 2^33` and real-algebraic `U = 433,572` to production `U_p = 2^71.67` is an explicit **Mode-A exploratory-v1 heuristic (`H3`)** buffered by the conservative `7.48x / 7.21x` envelope; we make no formal asymptotic proof claim for `U_lad > 2^33`.

---

## 3. Direct-Fold Block Wiedemann & Unselected Mod-`R_BLS` Rank Checks

- **Direct-Fold Algebra & `H3-Rank` Premise:** On a surviving matrix $M$ with surplus `+6`, Direct-Fold applies random $P, D$ to form the folded square operator $B = D(M_{\mathrm{top}} + P M_{\mathrm{bot}})$ with associated block Hankel matrix $H_N = O_N K_N$. Under the explicit exploratory-v1 premise **`H3-Rank`** (that the surviving production matrix augmented with the 4 Schirokauer columns has full rank / required augmented kernel dimension over $\mathbb{F}_{r_{\mathrm{ord}}}$), the Schwartz–Zippel calculation yields conservative joint BW failure bound $p_{\mathrm{bw}} \le 2^{-35.02323}$ (recomputed exponent `-35.023239622`, fixed-$B$ exponent `-77.022804`, verified live in `verify_stage3_hx.py:compute_bw_schwartz_zippel_live` and `audit_cm.py:_derive_succ_head_80d`).
- **Live Unselected `F_{R_BLS}` Structural Rank Audit (`verify_stage3_hx.py:verify_sge_unselected_mod_rbls_live`):** Stored aggregate records cover `40 / 40` unselected `U25` + `U27` seeds passing pre-fold and post-fold full-rank + 4-SM checks after Hall purge (`s1014` ablation: nullity `3 -> 0`, reserve pool surplus `>= 64`); `3` full `U27 W32` structural prefold matrices (`structural_prefold_M_rank_over_F_R_BLS_not_real_SM`, distinct from production SM) are solved live by exact Gaussian elimination over 255-bit $\mathbb{F}_{R_{\mathrm{BLS}}}$.
- **Live Concealed & Unplanted 4-SM Solvers:** `verify_direct_fold_4sm_bw_concealed_solver` (`N = 16` in `core`, `N = 36` in `diagnostics`) and `verify_direct_fold_unplanted_algebraic_4sm` (using `19` unplanted algebraic rows from `toy_e2e`) plus `5`-model `verify_gf_pin_and_deletion_stress` (`Up_syn = 32768`) run live in `core`.
