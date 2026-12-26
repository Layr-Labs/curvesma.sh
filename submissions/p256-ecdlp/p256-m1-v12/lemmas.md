# Self-Contained Supporting Lemmas (`p256-krasnov-w6`)

This companion document summarizes the five zero-heuristic analytical modules certified in exact `fractions.Fraction` arithmetic inside `ledger.py`:

## Lemma L1: Cold Table-Build Cost (`K_DIR = 262,144` + 6-Arg `tbld_u_p256` + 8x-Unrolled `tbld_toom6_p256`)

Every G-node (`N_G = 2^60`) builds:
1. **7 kept 5-window tables:** `1 x U` (`tbld_u_p256`, 6-arg builder piggybacking `c_1_off <= (p-1)/2` on window 0 and `c_3_store <= (p-1)/2` on window 4 into the free upper 32 B of each 64 B line for Cut V6-2 and W3-1, `tu_pro_epi = 30`), `2 x L01/L23` (`tbld_u_dual_p256`), `2 x c1_0(+Q23), c1_4(+Ip1)` (`tbld_c1_modp_p256`), and `2 x c2_0(+Ip3), c2_4` (`tbld_comb_p256`), using `K_DIR = 262,144` pigeonhole Dirichlet-stride fast paths (`slow64` bounded deterministically by `N_w / K_DIR + K_DIR` per window).
2. **66 rescaled Toom-6 quadratic sub-tables (`145,425,805,936,140,780` rows total):** Built by the 8x-unrolled register-resident second-order finite-difference kernel `tbld_toom6_p256` (`tbld_p256.s`, `tt6_loop_8_wc = 522` insns per 8 rows = `65.250` insns/row WC, supporting both `+64` and `-64` strides, zero multiplies, zero `x18`, zero `ld64b` overlaps). Sub-table `k = 0` initializes `T0` with `0` bias (truncation, error in `(-1 - 2^-21, 0]`) while `k = 1..10` initialize with `+(1 << 127)` (nearest-rounding, error in `[-0.5 - 2^-21, +0.5 + 2^-21]`). Cumulative 320-bit truncation drift over `<= 2^53.5` rows is `< 2^107 << 2^128` (`< 2^-21` ULP). Total cold build work is `row_tbl_build <= 0.0821` insns/inc (`0.012%`).

## Lemma L2: Cross-Pool and Strictly-Ordered Same-Pool Chen-Stein Survival

Under extended `E_sidon` (`phase0.md`) and guard concentration (`eta_guard <= 0.002707416` with `G = (26, 13, 13)`, `L0_TAG = 3`, `BAD0_RESIDUES = 1528`, `BAD1_RESIDUES = BAD2_RESIDUES = 8`), every leaf-pair in `Gamma_g` on distinct segments has exact collision probability `p_pair_lb = (2 E_good_cond_lb / r^2) * ((r - 3)/(r - 1)) * (1 - 2 * p_efold_oct_def)` (explicitly charging all unchecked 5w `efold` sites `v01, Q23, Ip1/Ip3, L_m` and single-borrow `Q01_neg`: `p_efold_oct_def <= 2.1421e-08` per side, `2 * p_efold_oct_def <= 4.2841e-08 > 156*eps/E_good_cond_lb`). Two-shared-segment rank-1 events are deterministically empty under extended `E_sidon`, and full-rank events have probability `<= 4/r^2`. With `N_G = 2^60`, `G_GRP = 225,000`, `SEGS_PER_GRP = 15,360,000`, `L_SEG = B_Y = 2^24`, `M_X = 8`, Arratia-Goldstein-Gordon Chen-Stein certifies `mu_g >= 9.851840387` and `p_no_coll_full <= 5.2651e-05`.

## Lemma L3: Exact Abel-Summation `L_LAG = 47` Two-Hop Flush Convolution

Using Lemma 1's `4-class [-818,+829]/[-7,+7]/[-7,+7]` carry-invariant inner routing windows (`L2_SLICE_IN = 2^26 - 8`, `L0_SLICE_IN = 2^29 - 1528`) and partitioning each group (`15,360,000` segments) into `32` sub-groups of `dt_sub = 480,000` segments (`alpha_bad_rows = 1/48`, `theta_d0 = 1/64`) yields independent Hop-1 (`mu_fl_1 >= 14758.284923`) and Hop-2 (`mu_fl_2 >= 658.211459`) Chernoff tails, combined by exact discrete Abel summation by parts at `L_LAG = 47` to certify `delta_flush_1leaf <= 2.0658e-07`, `max_flush_prob_g <= 4.0797e-06`, and `E_factor <= 0.282558909`.

## Lemma L4: Forward Non-Wrapping Right-Pinned Dyadic Probing (`PROBE_CAP = 36`) and Capacity Tails

On `HH_TABLE` (`M = 2^57` buckets plus `36` tail-guard buckets, `home_b_p256.s`), dropping a target leaf at `PROBE_CAP = 36` forces a full interval `[a, b_end]` (`b_end = b^* + 35`, `L >= 36`) receiving `>= 2L - 2` non-target arrivals in `[a, min(b_end, M - 1)]`. Partitioning `[36, M]` into `269` dyadic scales (`load_slot_asymp <= 0.393671 < 1/2`) and taking `min(Chernoff, Chebyshev)` per scale certifies `delta_probe_fixed <= 3.5597e-08`. Combined with programmatic `G0` thickening (`G0_PAIR_RES = 6590`, `G0_2M_RES = 13178`, `G0_DIFF_RES = 16476`), conditional-independence one-sided Chebyshev Var(X)/(K-mu)^2 bounds on `CAND_BUF` (`CAND_CAP = 2^48`, `delta_cand_fixed <= 1.0528e-07`), `REQ_BUF` (`REQ_CAP_NODE = 3.8 * 2^52 = 1.90 EiB`, `delta_req_fixed <= 1.3621e-07`), and same-step resolution collision (`delta_res_blk_coll <= 3.3897e-43`), total capacity failure is `delta_cap_tot <= 2.7372e-06`.

## Lemma L5: 2-Slot Spitzer-Renewal Probing and Actual-Bucket Classwise Poissonization

Conditioning on startup state `(X, M, A_aff, C_blind)` so every leaf emits a unique non-overlapping actual bucket `b_actual(Q)`, actual-bucket classwise Poissonization across all `N_pools = 4,096` independent pools (`C_seg_pool_grp = 2^35 * 15,360,000`, `p_pois_under < 10^-30`) with Lemma 1 marginal domination and independent top-up to i.i.d. `Pois(2 u)` buckets, combined with the exact 2-slot Spitzer-Renewal PGF (`PROBE_BLK = 32, L_EXACT = 24`, `3 Pr[K_0 >= 1] + 4 Pr[K_0 >= 2] + 10 E[D]`) and thickened-window resampling coupling (`delta_es_resamp <= 10^-20`), certifies `row_home_cold <= 1.1902` insns/inc with zero conditioning denominator.
