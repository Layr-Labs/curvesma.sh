# Self-Contained Supporting Lemmas (`p256-m1-v18`)

This companion document summarizes the five zero-heuristic analytical modules certified in exact `fractions.Fraction` arithmetic inside `ledger.py`:

## Lemma L1: Cold Table-Build Cost (Honest `K_DIR = 28,000,000` Prep + 7 Standard 5w Tables + 8x-Unrolled `tbld_toom6_p256`)

Every G-node (`N_G = 2^60`) builds:
1. **7 kept 5-window tables (all standard 5-window, zero carry-1 6th window):** `1 x U` (`tbld_u_p256`), `2 x L01/L23` (`tbld_u_dual_p256`), `2 x c1_0(+Q23), c1_4(+Ip1)` (`tbld_c1_modp_p256`), and `2 x c2_0(+Ip3), c2_4` (`tbld_comb_p256`, 5 windows only because QR-fold `MontSqr` reduces carry-1 mod `P` via `b.cc`, with `c1_0`/`c1_4` window 0 carrying a load-bearing `+5 << 64` centering shift). `K_DIR = 28,000,000` pigeonhole Dirichlet-stride fast paths (`slow64` bounded deterministically by `N_w / K_DIR + K_DIR` per window). To eliminate `v17`'s `5 * 350,000,000` underbill (`12.50` insns/entry at `K_DIR = 28M < log2(28M) = 24.74`), `ledger.py` charges `_k_dir_prep = 5 * max(350,000,000, K_DIR * 1024)` (`1,024` insns/entry, `143.36e9` insns/table) in `tu_1tbl_wc`, `tcm_1tbl_wc`, and `tcb_1tbl_wc`, asserted in `evidence.py`.
2. **66 rescaled Toom-6 quadratic sub-tables (`145,425,805,936,140,780` rows total):** Built by `tbld_toom6_p256` (`tt6_loop_8_wc = 283` insns per 8 rows = `35.375` insns/row WC). Total cold build work is `row_tbl_build <= 0.0487` insns/inc (`0.012%`).

## Lemma L2: Cross-Pool and Strictly-Ordered Same-Pool Chen-Stein Survival

Under extended `E_sidon` (`phase0.md`) and guard concentration (`eta_guard <= 0.001862528` with `G = (21, 14, 15)`, `L0_TAG = 9`, and carried 16-class-pair `BAD1_EFF = BAD2_EFF = 323/16`), every leaf-pair in `Gamma_g` on distinct segments has exact collision probability `p_pair_lb = (2 E_good_cond_lb / r^2) * ((r - 3)/(r - 1)) * (1 - 2 * p_efold_oct_def)`, explicitly charging unchecked 5w `efold` / single-borrow `Q01_neg` sites, the unconditional 15-site `montmul_86_c3 / montred_24_v3` defect union bound (`p_m86_def <= 2.0958e-11 < 2^-34`), AND the exact elementary 1D-DFT dropped `c55 -> x11` carry bound (`p_c56_1 <= 3.6716e-15`, `p_c56_tot <= 6.1714e-08`, `proof.md` Sec 2.3), giving `p_efold_oct_def <= 8.3192e-08` per side. With `N_G = 2^60`, `K_COH = 4,096`, `N_POOLS = 8,192`, `G_GRP = 685,350`, `SEGS_PER_GRP = 5,140,864`, `L_SEG = B_Y = 2^24`, `M_X = 8`, Arratia-Goldstein-Gordon Chen-Stein certifies `mu_g_full_lb >= 10.248520877` and `p_no_coll_full <= 3.5410e-05`.

## Lemma L3: Exact Abel-Summation `L_LAG = 72` Two-Hop Flush Convolution (`H39x34`)

Using Lemma 1's carried `[-15,+15]/[-15,+15]/[-15,+15]` (`BAD1_EFF = BAD2_EFF = 323/16`) inner routing windows across the `L2_SUB_CNT = 1,024` disjoint `2^15`-wide intervals of 39-bit `d0 = L2[53:15]` and partitioning each group (`5,140,864` segments) into `32` sub-groups of `dt_sub = 160,652` segments (`alpha_bad_rows = 1/48`, `theta_d0 = 1/64`) yields independent Hop-1 (`mu_fl_1 >= 2468.087266`) and Hop-2 (`mu_fl_2 >= 678.124654`) Chernoff tails, combined by exact discrete Abel summation by parts at `L_LAG = 72` to certify `delta_flush_1leaf <= 8.5894e-08`, `max_flush_prob_g <= 1.7635e-06`, and `E_factor <= 0.276935477`.

## Lemma L4: Forward Non-Wrapping Right-Pinned Dyadic Probing (`PROBE_CAP = 39`) and Conditional Chebyshev Capacity Tails

Partitioning `[39, M]` (`M = 2^57`) into `269` dyadic scales (`load_slot_asymp <= 0.401654 < 1/2`) certifies `delta_probe_fixed <= 1.8700e-08`. Combined with 4-part + 6-subcase second-moment bounds on `CAND_BUF` (`CAND_CAP = 3 * 2^45 = 24 PiB`, `delta_cand_fixed <= 2.4547e-08`, full two-sided `G0_PAIR_RES = 122`, `G0_2M_RES = 182`, `G0_DIFF_RES = 248`), exact pointwise conditional Chebyshev on `REQ_BUF` (`REQ_CAP_NODE = 1.89 * 2^53 = 1.890 EiB`, `delta_req_fixed <= 3.1438e-08`), and same-step resolution collision (`delta_res_blk_coll <= 4.0842e-44`), total capacity failure is `delta_cap_tot <= 7.6683e-07`.

## Lemma L5: 2-Slot Spitzer-Renewal Probing (6-Step Unrolled `hb_full_A/B`) and Actual-Bucket Classwise Poissonization

Actual-bucket classwise Poissonization across all `N_pools = 8,192` independent pools (`C_seg_pool_grp = 2^35 * 5,140,864`) with Lemma 1 marginal domination (`BKT_FREE_MULT = 8`, 9-bit `L0_TAG`) and the exact 2-slot Spitzer-Renewal PGF (`PROBE_BLK = 32`) on 6-step unrolled `hb_full_A/B` certify `row_home_cold <= 1.2977` insns/inc with zero conditioning denominator.
