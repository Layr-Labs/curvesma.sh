# Self-Contained Supporting Lemmas (`p256-m1-toom6-v2`)

This companion document summarizes the five zero-heuristic analytical modules certified in exact `fractions.Fraction` arithmetic inside `ledger.py`:

## Lemma L1: Cold Table-Build Cost (`K_DIR = 262,144` + 8x-Unrolled `tbld_toom6_p256`)

Every G-node (`N_G = 2^63`) builds:
1. **7 kept 5-window tables:** `1 x U` (`tbld_u_p256`), `2 x L01/L23` (`tbld_u_dual_p256`), `2 x c1_0(+Q23), c1_4(+Ip1)` (`tbld_c1_modp_p256`), and `2 x c2_0(+Ip3), c2_4` (`tbld_comb_p256`), using `K_DIR = 262,144` pigeonhole Dirichlet-stride fast paths (`slow64` bounded deterministically by `N_w / K_DIR + K_DIR` per window).
2. **66 Toom-6 quadratic sub-tables (`164,953,132,445,440,524` rows total):** Built by the 8x-unrolled register-resident second-order finite-difference kernel `tbld_toom6_p256` (`tbld_p256.s`, `tt6_loop_8_wc = 283` insns per 8 rows = `35.375` insns/row WC, supporting both `+64` and `-64` strides, zero multiplies, zero `x18`, zero `ld64b` overlaps). Each sub-table initializes `u(0), neg_du(0) = (p - du(0)) mod p, d2u = 2a mod p` and 320-bit torus `T(0) + 2^127, dT(0), d2T` with Word-7 `next_base` chaining. Cumulative 320-bit truncation drift over `<= 2^53.5` rows is `< 2^107 << 2^128` (`< 2^-21` ULP). Total cold build cost across all `N_G = 2^63` G-nodes is billed explicitly in `row_tbl_build <= 0.4336` insns/inc (`0.102%`).

## Lemma L2: Cross-Pool and Strictly-Ordered Same-Pool Chen-Stein Survival

Under extended `E_sidon` (`phase0.md`) and guard concentration (`eta_guard <= 0.002950672`), every leaf-pair in `Gamma_g` on distinct segments has exact collision probability `p_pair_lb = (2 E_good_cond_lb / r^2) * ((r - 3)/(r - 1)) * (1 - 2 * p_efold_oct_def)` (explicitly charging the unchecked leaf-local `efold` defect `p_efold_oct_def <= 1.0245e-08` on both endpoints). Two-shared-segment rank-1 events are deterministically empty under extended `E_sidon`, and full-rank events have probability `<= 4/r^2`. With `G_GRP = 116,000`, `SEGS_PER_GRP = 3,840,000`, `L_SEG = B_Y = 2^24`, `M_X = 8`, Arratia-Goldstein-Gordon Chen-Stein certifies `mu_g >= 10.471824767` and `p_no_coll_full <= 2.8324e-05`.

## Lemma L3: Exact Abel-Summation `L_LAG = 25` Two-Hop Flush Convolution

Using Lemma 1's `[-11,+11]/[-6,+6]/[-6,+6]` carry-invariant inner routing windows (`L2_SLICE_IN = 2^26 - 12`, `L0_SLICE_IN = 2^29 - 22`) and partitioning each group (`3,840,000` segments) into `8` sub-groups of `dt_sub = 480,000` segments yields independent Hop-1 (`mu_fl_1 >= 3614.236274`) and Hop-2 (`mu_fl_2 >= 666.111631`) Chernoff tails, combined by exact discrete Abel summation by parts to certify `delta_flush_1leaf <= 4.4038e-08`, `max_flush_prob_g <= 9.2464e-07`, and `E_factor <= 0.274082085`.

## Lemma L4: Forward Non-Wrapping Right-Pinned Dyadic Probing (`PROBE_CAP = 43`) and Capacity Tails

On `HH_TABLE` (`M = 2^57` buckets plus `43` tail-guard buckets, `home_b_p256.s`), dropping a target leaf at `PROBE_CAP = 43` forces a full interval `[a, b_end]` (`b_end = b^* + 42`, `L >= 43`) receiving `>= 2L - 2` non-target arrivals in `[a, min(b_end, M - 1)]`. Partitioning `[43, M]` into `268` dyadic scales (`load_slot_asymp <= 0.406314 < 1/2`) and taking `min(Chernoff, Chebyshev)` per scale certifies `delta_probe_fixed <= 1.5285e-08`. Combined with 4-part + 6-subcase second-moment bounds on `CAND_BUF` (`CAND_CAP = 2^46`, `delta_cand_fixed <= 1.1231e-08`), `REQ_BUF` (`REQ_CAP_NODE = 2^52`, `delta_req_fixed <= 2.9173e-08`), and same-step resolution collision (`delta_res_blk_coll <= 4.6541e-45`), total capacity failure is `delta_cap_tot <= 5.8489e-07`.

## Lemma L5: 2-Slot Spitzer-Renewal Probing and Actual-Bucket Classwise Poissonization

Conditioning on startup state `(X, M, A_aff, C_blind)` so every leaf emits a unique non-overlapping actual bucket `b_actual(Q)`, actual-bucket classwise Poissonization across all `N_pools = 4,096` independent pools (`C_seg_pool_grp = 2^38 * 3,840,000`, `p_pois_under < 10^-30`) with Lemma 1 marginal domination and independent top-up to i.i.d. `Pois(2 u)` buckets, combined with the exact 2-slot Spitzer-Renewal PGF (`3 Pr[K_0 >= 1] + 4 Pr[K_0 >= 2] + 10 E[D]`) and thickened-window resampling coupling (`delta_es_resamp <= 10^-20`), certifies `row_home_cold <= 1.1831` insns/inc with zero conditioning denominator.
