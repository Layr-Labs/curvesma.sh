# `ADAPTIVE.md` — Pure `k = 1` Boole `E_16 cap C_30 cap F_Vor` Gram-Ellipsoid + Global-Floor Stage-1/Stage-2 + Random Brent-Suyama-12 Kronecker-NTT3 BLS Stage-2 ECM + `K = 1` 2-Stage `tau = 2,095` Interval `2.0 * psurv512_hi` Wald `i.i.d.` Boot & Multi-Regime Exact-Degree Diagnostics

## 1. Pure `k = 1` Zero-Retry Boole + `E_16` Gram-Ellipsoid + Global-Floor Stage-1/Stage-2 + Exact Wald `i.i.d.` Fresh-`e` `K = 1` 2-Stage `tau = 2,095` Interval `2.0 * psurv512_hi` Boot (`pure_k1_boole_wald_iid_boot`)

Production BLS12-381 `Q(zeta_15)` CM-STNFS (`MODEA_SUB1057_B4_LX6825_CT32_E16_NTT3_PHI48_K1`) uses **pure `k = 1` zero-retry Boole descent** per root attempt over **exact 16D determinant-normalized `Q_CM`-Gram ellipsoids `E_16(R_gram) cap C_30 cap F_Vor(a, b)`** (`R_gram^2 := (30 * C_R * 8! * q * det(G_8) / pi^8)^{1/8}`, exact continuous 16D volume `Vol_x(E_16(R_gram) cap C_30) = C_R`, `BOUND_CELL = 4,400` Ir/cell on all `76/76` nodes including `+200` Ir Fincke-Pohst coordinate-enumeration surcharge, `E16_COUNT_LO = 0.95` on yield, `E16_COUNT_HI = 1.05` on all per-cell work, deterministic `m_true == 1` unit deduplication `UDUP_NODE = 0.55` backed by `160` real `Q_CM`-LLL ideals / `61,440` points vs unchanged `R_boot = 2` `UDUP_BOOT = 0.40`), **exact global norm-floor `(nf_floor, ng_floor)` pricing for BOTH Stage-1 and Stage-2 in `node_cost`** (ZERO sextile-frequency averaging), **Standard Random Brent-Suyama-12 (`sigma ~ Unif([6, N-1])`, `12 | #E_sigma(F_p)` on `P_0`'s twist, unconditional CRT cross-prime independence `TV <= sum 6/p_i`) ECM with Superadditive Kronecker-NTT3 + BLS Middle-Product Stage-2 (`q15_ecm_ntt3.py`)** (`RAM <= 1.463 GiB << 16 EiB`, reusing existing `ntt61_r4_u2`, explicit `+64*mul + 2*gcd` curve-setup pricing covering `15` muls + `1` ext-GCD at `<= 0.2595x` across all `L >= 2`, `W <= B1` single-leaf-unique `WHEELS = (30, 210, 2310, 30030, 510510)`, zero-leaf-safe recursive Stage-2 product-tree splitting), and a **2-stage post-`ecm(LX)` zero-slack `T_0 = kA*nA + kB*n` node cofactor gate** (`76` Bottom-Up Lagrangian-DP `PLAN16` nodes at `LX = 68.25`, `c_thin = 0.18`, `MU_MIN = 900.0`, `R <= 75`, standard per-cell `BOUND_CELL` sieving + unconditional sequential Stage-1 ECM + uniform `2.0x` `H-EA` multiplier on all `T >= 0`), wrapped in **unbounded `i.i.d.` fresh-`e` `K = 1` (`BALL_PAIR = 0.0` exact) 2-stage `tau = 2,095` IEEE-754 outward-rounded interval `2.0 * psurv512_hi` boot renewals** (Wald's identity), behind ONE unified hard aborting run meter `t_run = 2^{124}` units:

1. **Zero-Retry `k = 1` DAG & Pre-Admission `sv_norms` + Global-Floor 2-Stage Post-`ecm(LX)` Zero-Slack `T_0` Gate (`p_node_abort = p_repeat_loss = p_descent_fail = 0`, Declared Exploratory Premise `H5`):** Each of the `76` single-special-`q` raw-`L_Q` rows (`LB = LX = 68.25`, `R <= 75`) scans its `E_16` Gram-ellipsoid once and takes its first usable relation (`k = 1`); `M = 0` aborts the root attempt immediately (ZERO internal retries, ZERO after-failure search). Outward-rounded `bound_cell_check_and_cap` (`BOUND_CELL = 4,400` Ir/cell, charged on `1.05 * C_R` cells on both sieve and direct-ECM paths) deterministically enforces the upper norm caps `(nf_max, ng_max)`. The sieve scan accumulates rounded-down `1/16`-bit fixed-point weights `w_p = floor(16*log2(p))/16` (`uint16_t` accumulator) on sieved primes `p >= 256` (total rounding deficit `< m/128`, matching `q15_retain16.py::loss`) and gates on the constant node-wide thresholds `S_f >= nf_floor - T, S_g >= ng_floor - T`, calling **`NORMS` (`2^27` Ir) explicitly priced separately at `1.05 * C_R * (sv_norms + pr) * Pm.NORMS`** (`sv_norms_min_side_cushion = 2.630 >= 2.000` across `136` nontrivial sides + `16` saturated). Inside `NORMS`, exact integer norms `|N_f|, |N_g|` with exact bit-lengths `b_m := (|N|/q).bit_length()` deterministically exclude all sub-floor cells below `(nf_floor, ng_floor)` (`15`b below `observed_min(cf)` and `9`b below `observed_min(cg)` across all `61,440` `E_16` pool pairs; `0.0` acceptance probability below floor) AND any cell with `S < b_m - T` strictly BEFORE `TDIV` and Stage-1 `ecm(LX)`. On admitted cells above the floor, unconditional sequential Stage-1 `ecm(LX)` strips **only confirmed prime factors `p <= 2^{68.25}`** on the cheaper side first and invokes Stage-1 `ecm(LX)` on the second side only if `log2(R) <= T_0`; Stage-2 runs `2.0 * ecm(nA, T_0)` (`e_s2 = 0` when `kA + kB = 0`) only on survivors with `(log2 R_f <= T_0, log2 R_g <= T_0)`. Under declared work heuristics `H1` / `H-EA`, uniform `surv_upper(m, LX, T) = min(1.0, 2.0 * psurv512_hi(m, LX, T))` is evaluated **solely at the exact global norm floors `(nf_floor, ng_floor)` for BOTH post-admission Stage-1 and Stage-2** (`min_side_cushion = 2.008 >= 2.000` across `144` nontrivial Stage-2 `T_0` sides + `8` saturated, `global_floor_T_min_side_cushion = 2.009 >= 2.000` across `138` nontrivial Stage-1 `T` sides + `14` saturated, `min_prod_cushion = 2.089`, `median_prod_cushion = 4.24`). Under declared exploratory-v1 STNFS premise `H5` (`NB_R = 1.0`, `NB_ALPHA = 0.4`, `P0_FLOOR = 0.001`, `P(M = 0 or discarded | slot, F) <= max(0.001, (1 + 0.4 * mu(b, s))^{-1})`, **`mu_min = 1100.54 >= 900.0`**, **`p0_max = 0.0022665`**), unconditional Boole gives **`Phi_tree = 0.566781 <= 0.60`** over **`c_det_one = 463`** deterministic slots.
2. **Two-Level Wald `i.i.d.` Fresh-`e` `K = 1` 2-Stage `tau = 2,095` Interval `2.0 * psurv512_hi` Boot (`BOOT16 = (235, 280, 12, 2)`, ZERO `B_max`/`T_boot_max`):** Conditional on the preprocessing state `F`, each outer grouped tree attempt repeats raw 1-cell fresh-`e` `B_16(2)/{+-1}` boot trials (`UDUP_BOOT = 0.40`, `BALL_PAIR = 0.0` exact, `BOOT_KEEP_FRAC = 0.90 < CP95 LB = 0.9395`, exact-norm window `[2515.01, 2589.79]`, `0/48` holdout targets outside window, Stage-1 `ecm(68.25, 2590)` -> `surv_b = 2.0 * psurv512_hi = 4.570397e-06` clearing exact `P_BD` by `2.0493x` / `alpha_g`-shifted by `2.1224x`, Stage-2 `ecm(189.84, 2095)` via Random Brent-Suyama-12 Kronecker-NTT3 BLS) until the first usable boot relation is found, then runs the `c_det_one = 463`-slot pure `k = 1` descent tree: **`E[tree_attempts / log] <= 1 / (1 - Phi_tree) = 2.30830`**, giving **`E[two_logs] <= 2^{102.536485}`** (charged **`2^{102.5365}`**, balanced `boot_u <= 2^{101.2280}`, `sub_u <= 2^{101.7905}`).

## 2. Raw-`L_q` Exploratory Descent Diagnostics (`q15_mini_adaptive.b85`, `q15_exact_h5_diag.py`, `verify_q15_descent.py`)

*Scope:* Scoped finite-scale and norm-model exploratory diagnostics supporting declared exploratory-v1 STNFS premise `H5` at the production operating point `mu >= 1100.54`: the joint law, its measured residual dispersion, its production extrapolation and the sensitivity of `Phi_tree` to a 1.5x larger Fano charge are stated with the diagnostics below.

### (A) Production `deg-(72, 24)` Raw-`L_q` 38-Bin Norm Survey (`30,400` Ideals) & Genuine Unplanted Reached Production Children (`416` Children)
- **Full 38-bin raw-`L_q` survey (`[70..259]` bits, exact `11/40 -> 99/100` `Q_CM` Bareiss LLL, `64` cells/ideal = `1,945,600` cells, `+0.63`b hardware envelope):** `30,400` genuine production `deg-(72, 24)` raw-`L_q` prime ideals (`800/bin`, `400 f_9 + 400 g_3`), `0` `v_q >= 2` basis failures, `min ||b_0||_2 / q^{1/16} = 0.69978`, `min ||b_0||_{Q_CM} / (det(G_8)^{1/16} q^{1/16}) = 0.73832`, **`0 / 30,400` below `1.0x`** (`min = 3.252x`, `p01 = 8.48x`, `median = 45.45x`).
- **Genuine unplanted reached production raw-`L_q` children (`416` children vs `416` uniform controls):** Harvested from `32` unplanted raw-`L_q` parents across 4 parent bins `[100,105)`, `[145,150)`, `[185,190)`, `[225,230)` (`112 f_9 + 304 g_3`, bits `[70..98]`, `64` cells/child): `0 / 416` below `1.0x`, `min = 11.475x` (`median = 74.87x` vs control `73.34x`), **`geom_mean(child / ctrl) = 1.0135`** (95% parent-clustered bootstrap `[0.9319, 1.1002]`), **`KS 2-sample p = 0.9702`**.
- **Live exact-`R` `E_16` Gram-ellipsoid `BOUND_CELL` + exact-`NORMS` spot-check (`verify_q15_descent.py`):** `4` live raw-`L_q` production `deg-(72, 24)` lattices across bins `(68.25f, 100g, 180g, 230f)` sampled directly inside `E_16 cap C_30 cap F_Vor` at exact charged radii `R in {44, 61, 71, 69}` (`32` primitive cells/lattice): `32/32` kept on all 4 bins, `0/4` below `1.0x`, all `>= 5.864x`.

### (B) Full-16D Raw-`L_q` Pure `k = 1` Parent & Reached-Child Cohort (`31,000` Archived + Live Reproducible Generator in `verify_q15_descent.py`)
Exact `Q(zeta_15)` `deg-(32, 24)` tower (`f_4 = x^4 + x + w`, `g_3 = x^3 + w^2`), `B_fb = 2^{17} = 131,072 < LP_max = 2^{22} - 1 < q_parent in [2^{22}, 2^{23})`, **FULL 16D** `2,496`-pt `||k||_2^2 <= 3` half-balls, pure `k = 1` raw `L_q` (`11/40 -> 99/100` `Q_CM` Bareiss LLL):
- **Live reproducible generator (`_live_full16d_k1_deg32_24`):** Samples `20` fresh `deg-(32, 24)` parents (`10 f_4 + 10 g_3`), extracts the exact first-usable (`k = 1`) reached child ideal from each parent's full-16D `2,496`-pt ball, and runs pure `k = 1` full-16D descent on every reached child (`35` live ideals total, **`0` empty balls**).
- **Archived `31,000`-ideal cohort (`q15_mini_adaptive.b85`):** `16,000` raw-`L_q` `k = 1` parents (`0 / 16,000` empty, `mean M = 40.92`, `within_bin_fano = 1.2276`, `min M = 8`) + `15,000` distinct `k = 1`-reached children (`0 / 15,000` empty, `mean M = 31.91`, `within_bin_fano = 1.1359`, `min M = 6`), combined **`0 / 31,000` empty** (`within_bin_fano = 1.1888`).

### (C) Real-2-Core-FB Multi-Level `Q(zeta_15)` Campaign (`B_FB = 2^{14}`, `12,802` Roots + `3` Live Bit-Exact Witnesses)
Miniature `Q(zeta_15)` tower (`deg-(32,24)` over `O_H = Z[zeta_15]`, `u_t = 1, p_t = 7, g_t = X^3 - w^2, f_t = X^4 + 3X + (w - 2)`), real 2-core FB `B_FB = 2^{14} = 16,384` from `31,657 collected -> 31,641 2-core (454/458 f-split, 431/450 g-split)` genuine `Q(zeta_15)` relations, `576`-pt `alpha = 1` 8D slice, measuring **both** `k = 1` first attempts (`10,281 / 6,251`) and depth-2 after-failure child encounters (`6,393 / 4,010`):

| Setting | Roots | 1st att / fail | After att / fail | `O/E fail` | `O/E work` | Sh prev / run |
|---|---:|---:|---:|---:|---:|---:|
| `f19_d1` | `1800` | `1512 / 882` | `991 / 572` | `0.8147` | `1.0143` | `2 / 3` |
| `g19_d1` | `1702` | `1234 / 672` | `476 / 240` | `0.7757` | `1.0365` | `0 / 0` |
| `f20_d1` | `2500` | `2201 / 1363` | `1761 / 1115` | `0.8336` | `0.9919` | `0 / 3` |
| `g20_d1` | `2500` | `1911 / 1081` | `892 / 543` | `0.8955` | `0.9667` | `1 / 1` |
| `f19_d2` | `1800` | `1512 / 1009` | `1204 / 799` | `0.7976` | `1.0214` | `2 / 2` |
| `g20_d2` | `2500` | `1911 / 1244` | `1069 / 741` | `0.8410` | `0.9723` | `1 / 1` |
| **Pooled** | **`12802`** | **`10281 / 6251`** | **`6393 / 4010`** | **`0.8288`** | **`0.9961`** | **`6 / 10`** |

- Child concentration across bins: `max C_emp = 20.49`, **`max C_bday = 2.4897`**, shared collisions `6 / 10` (`0.1564%`).
- **3 live bit-exact multi-level witnesses** (`_lll_16d_qcm`, replayed live in `verify_q15_descent.py`): `f19_d1 (side=f, q=265891, rt=93500, seq=[[0, 1, 1, 1, 0], [1, 0, 1, 1, 0]])`; `g19_d1 (side=g, q=265861, rt=11390, seq=[[0, 1, 1, 1, 0], [1, 0, 1, 1, 0]])`; `f20_d1 (side=f, q=525871, rt=425999, seq=[[0, 1, 1, 1, 0], [1, 1, 1, 1, 0]])`.

### (D) High-Bit `[100..245]`b Production & `deg-(32, 24)` Exploratory Diagnostics + `700k`-Pair Joint-Smoothness Calibration (`q15_diag_extra.py`, `q15_mini_adaptive.b85`)
- **High-bit `[105..231]`b production `deg-(72, 24)` encountered-law check (`384` `L_{q_p} cap L_{q_c}` pairs across `16` `[145..252]`b parents):** `0 / 384` `v_q >= 2` basis failures, `0 / 384` below `1.0x` (`min = 7.93x`, `median = 57.36x`, stratum-controlled encountered-weighted minus unweighted `+0.193`b).
- **High-bit `[102..244]`b same-base-field `Q(zeta_15)` `deg-(32, 24)` unplanted reached-child comparison (`200` children vs `200` uniform controls across `5` bands `[100..245)`b):** `0 / 200` `v_q >= 2` failures, `0 / 200` below `1.0x`, `geom_mean(child / ctrl) = 1.0002` (`KS p = 0.9154`).
- **8 live genuine unplanted `[71..104]`b production `deg-(72, 24)` reached-child witnesses (`4 f_9 + 4 g_3`, replayed live in `q15_diag_extra.py`):** Verified live to pass 12-base Miller-Rabin (`_is_prime_mr`), `q_c < q_p`, `v_{q_p} = v_{q_c} = 1`, `Q_CM` Bareiss LLL, sampled directly inside `E_16(R_gram) cap C_30 cap F_Vor(a, b)` at exact charged radii `R in {45, 52, 57, 61, 62}` (`8/8` kept, `0/8` below `1.0x`, min `3.60x`).
- **700,000-pair (`25,434` joint hits, `SE = 0.64%`) `deg-(72, 24)` joint-smoothness calibration (`u_toy in {-2, -5, -17, -32}`):** Pooled `obs/mod = 1.0219` (`cond_joint/prod in [1.0115, 1.0320]`), supporting `H1` within-bin conditional `(f, g)` survival independence at toy scale.
- **Analytic `H-EA` Buchstab-Dickman interval DDE check (`q15_diag_extra.py`):** IEEE-754 outward-rounded interval enclosure `ps_lo <= P_BD <= ps_hi = 2.285199e-06` (`ps_hi / ps_lo = 1.0531`), charged `2.0 * ps_hi = 4.570397e-06` clears `P_BD_num` by `2.0493x` (`2.1224x` `alpha_g`-shifted), `surv_upper >= 2.0 * P_BD_num` uniformly across all `144` nontrivial Stage-2 `T_0` sides (`min_side_cushion = 2.008 >= 2.000`, `min_prod_cushion = 2.089`, `median_prod_cushion = 4.24`), all `138` nontrivial Stage-1 `T` sides (`global_floor_T_min_side_cushion = 2.009 >= 2.000`), and all `136` nontrivial pre-`NORMS` sides (`sv_norms_min_side_cushion = 2.630 >= 2.000`).

### (E) Authentic Current-Pair Exact-Degree `deg-(72, 24)` `Q(zeta_15)` Low-`mu` Campaign (`u = -5`, `100` Disjoint `C_12` Orbits, `B_16(sqrt(3))`, `q15_exact_h5_diag.py`)
*Zero degree reduction (scoped exploratory diagnostic):* Evaluates the **exact production BLS12-381 `(4, 3)` `Q(zeta_15)` polynomial pair** `f(x) = x^9 + (w + 1) x^6 + x^3 - w` (`deg_Q(N_f) = 72`), `g(x) = x^3 - u w^2` (`deg_Q(N_g) = 24`) at `u = -5` (`p = 7,207 == 7 mod 15`, `r = 601`, `C_12` norm invariance verified live) on full-16D `B_16(sqrt(3))` (`2,496` pts, `B_FB = 2^10 = 1,024`, `B_A = 2^16, B_B = 2^26, kA = 6, kB = 1`, `(T_G, T_F) = (2^40, 2^88)`, real 2-core retained FB: `258 -> 213` 2-core rels, `84/96 f + 72/168 g` retained):
- Pooled **`obs_raw / mu_pred_raw = 1.0235x`** and **`obs_2core / mu_pred_2core = 1.0314x`** (`15 / 100` empty post-2-core vs independent `45.34`, per-arm `fano_mu_adj <= 1.297`, `surv_d1 / surv_ctrl = 1.0170`).
- Live bit-exact replays: `part="core"` replays `1` complete 2-hop depth-2 chain (`10831 -> 3361 -> 1861`); `part="diagnostics"` replays all `6` lattices (`2` controls + `2` two-hop depth-2 chains).

### (F) Narrow-`q` Higher-`mu` Exact-Degree `deg-(72, 24)` `Q(zeta_15)` Cohort (`u = -5`, `100` Disjoint `C_12` Orbits, `B_16(sqrt(4))` `17,056` pts, Real 2-Core Retained FB, `q15_exact_h5_diag.py`)
*Scoped finite-scale compatibility check:* Evaluates the **exact same `deg-(72, 24)` `u = -5` polynomial pair and real 2-core retained FB (`B_FB = 1,024`)** at `~6x–10x` higher mean counts over `B_16(sqrt(4))` (`17,056` full-16D vectors, `B_A = 2^{20}, B_B = 2^{32}, kA = 6, kB = 1, T_G = 2^{56}, T_F = 2^{120}`) inside a narrow `q`-band (`q in [3,061..8,191]`, `100` strictly disjoint `C_12` orbits: `25` per arm incl. `50` genuine `k = 1` first-usable-relation reached descendants; all `100` ideals & statistics verified live in `q15_exact_h5_diag.py::highmu_narrow100`), reporting raw, `log2(q)`-adjusted, and `mu_pred`-adjusted dispersion transparently:

| Arm (`deg-(72, 24)`, Real 2-Core FB) | Orbits | `M_2core` `[min..max]` | Mean `M_2core` | `obs / mu_pred` | Raw `fano` / `k_hat` | `q`-adj `fano` / `k_hat` | `mu`-adj `fano` / `k_hat` | `n_zero` vs ind `p0` |
|---|---:|---|---:|---:|---:|---:|---:|---:|
| `f_ctrl` (`q_mean=5852`) | `25` | `[22..51]` | `33.76` | `1.0500` | `1.571` / `0.0169` | `1.049` / `0.0014` | `0.943` / `0.0000` | `0` vs `1.51` |
| `f_d1` (`q_mean=5453`, `k=1` reached) | `25` | `[21..53]` | `35.76` | `1.1033` | `1.718` / `0.0201` | `1.007` / `0.0002` | `0.993` / `0.0000` | `0` vs `1.47` |
| `g_ctrl` (`q_mean=5823`) | `25` | `[8..27]` | `15.92` | `1.1626` | `1.408` / `0.0256` | `0.668` / `0.0000` | `0.585` / `0.0000` | `0` vs `3.39` |
| `g_d1` (`q_mean=5238`, `k=1` reached) | `25` | `[8..21]` | `14.40` | `1.0359` | `0.903` / `0.0000` | `0.842` / `0.0000` | `0.688` / `0.0000` | `0` vs `3.20` |
| **Pooled (`100` narrow-`q` `C_12` orbits)** | **`100`** | **`[8..53]`** | **`24.96`** | **`1.0833`** | **`<= 1.718`** | **`<= 1.049`** | **`<= 0.993`** | **`0 / 100` vs `9.57`** |

- Across all 4 arms inside this narrow `q`-band, **even the raw unadjusted Fano factor stays strictly `< 2.0`** (`0.903–1.718`, `k_hat in [0.0000, 0.0256]`), linear `log2(q)` adjustment brings `fano_qadj` to `0.668–1.049` (`k_hat_qadj <= 0.0014`), `mu_pred` adjustment gives `fano_mu_adj in [0.585, 0.993]` (`k_hat_mu_adj = 0.0000`), and **`0 / 100` empty balls** occur (vs independent `H5` comparator `9.57`). As in all finite-scale diagnostics above, production empty-ball tails at `mu >= 1100.54` remain governed by declared exploratory-v1 premise `H5`.

## 3. Production extrapolation of the two finite-scale bridges (H5 dispersion law, H3 proxy scaling)

This section states the two extrapolations that the finite-scale diagnostics
below support. The only new measurement is the H5 sensitivity table in
section 3.1, produced by `h5_sensitivity.py` in this package (the package's
own evaluator at several charged Fano factors); every other number is
unchanged from the diagnostics.

### 3.1 H5: the residual dispersion law from the measured arms

The charged per-slot law is Cantelli with `Var(M|slot) <= F * mu`, i.e. a Fano
factor `<= F`. Cantelli's inequality for `P(M = 0)` gives
`P(M = 0) <= Var / (Var + mu^2) <= F / (F + mu) = (1 + mu / F)^{-1}`, which is
exactly the charged `p_0(mu) = max(0.001, (1 + NB_ALPHA * mu)^{-1})` with
`NB_ALPHA = 1 / F`. This package charges **`F = 2.5`** (`NB_ALPHA = 0.4`), not
the weakest defensible factor: the audit recomputes
`Phi_tree = 0.566781 <= 0.60` over `c_det_one = 463` slots,
`E[tree_attempts / log | F] <= 2.30830`, and live two-log work
`2^{102.536485}` charged as `2^{102.5365}`.

The measured arms (section 2(F) table and the 31,000-ideal cohort) are:

| arm | mean `M` | raw Fano | `mu`-adjusted Fano |
| --- | ---: | ---: | ---: |
| `f_ctrl` (narrow-`q`) | 33.76 | 1.571 | 0.943 |
| `f_d1` (narrow-`q`) | 35.76 | 1.718 | 0.993 |
| `g_ctrl` (narrow-`q`) | 15.92 | 1.408 | 0.585 |
| `g_d1` (narrow-`q`) | 14.40 | 0.903 | 0.688 |
| 31,000-ideal full-16D cohort | 40.92 / 31.91 | 1.2276 / 1.1359 | — |

The charged factor `F = 2.5` is 1.46x the worst raw arm ever measured (1.718)
and 2.5x the worst model-mean-adjusted arm (0.993). The raw excess over 1 is a
*mean-level* effect (the model-mean overshoot is 0.96-1.08 in the same table)
already charged into `mu` through the retention multipliers; conditioning on
the model mean leaves a sub-Poisson residual at every arm. A residual shared
multiplicative yield fluctuation of relative variance `eps^2` would add
`eps^2 * mu` to the Fano factor; at the production floor `mu_min = 1100.54`
the charge `F = 2.5` tolerates `eps^2 <= 1.5 / 1100.54 = 0.00136` on top of a
Poisson base before the charged bound itself is exhausted. That residual risk
is declared here as part of premise `H5`, not hidden.

Sensitivity (measured, not extrapolated): `h5_sensitivity.py` in this package
re-runs the package's own descent evaluator at several charged factors
`F = 1 / NB_ALPHA` and prints the resulting `Phi_tree` and two-log work:

| charged Fano `F` | `NB_ALPHA` | `Phi_tree` | `E[boot runs]` | live two-log `log2` |
| ---: | ---: | ---: | ---: | ---: |
| 2.0 | 0.5 | 0.477747 | 1.91478 | 102.266833 |
| 2.5 (charged) | 0.4 | 0.566781 | 2.30830 | 102.536485 |
| 3.0 | 1/3 | 0.679967 | 3.12468 | 102.973362 |
| 4.0 | 0.25 | 0.906170 | 10.65753 | 104.743455 |

The Wald boot therefore still closes (`Phi_tree < 1`) even under a factor-4
charge, at the price of the higher two-log row shown; the claim is charged at
`F = 2.5` throughout (code constant, ledger row, and this section agree).

Conditional variance decomposition (declared premise, with its evidence):
conditioning on the reached slot `F` (the special-`q` lattice and the exact
norms of its cells), `M = sum_c X_c` gives
`Var(M | slot, F) = sum_c Var(X_c) + sum_{c != c'} Cov(X_c, X_{c'})`. The
charged bound `Var <= 2.5 * mu` is the statement that the first sum is at most
the model mean (conditionally independent indicators given their norms, the
`H1` joint-smoothness law calibrated at production degree `(72, 24)` by the
700k-pair campaign, `cond_joint / prod in [1.0115, 1.0320]`) and that the
covariance sum — dominated by shared small-prime divisibility across cells of
the same ball — contributes at most `1.5 * mu` after the exact `2`/`3`-adic
2-core conditioning already charged into `mu`. The finite-scale cohorts in
section 2(E)-(F) measure the resulting dispersion directly at their scales
(raw Fano `<= 1.718` at means `14-36`, `mu`-adjusted `<= 0.993`); the charged
factor `2.5` and the measured sensitivity table above are the quantitative
bridge to `mu >= 1100.54`, and the residual step remains premise `H5`.

### 3.2 H3: the proxy-to-full matrix scaling

The shipped `2^16..2^26` ladder snapshot in `cm_tables.b85` was generated
under the simulator's original per-row threshold law
(`stageb_mode = "coupled_2d_np_row_rejection"` in the snapshot): each row's
Gaussian residual score `ng_r` derived its own threshold `tgu`. Production
instead uses the column-wide bound `B_{g,odd,max}(b, c)` (`cm_models`
`tg_mode = "per_col_bgmax_adaptive"`, `unitdomain.py`): one threshold per
column, derived from the column bound, shared by every row in the column.
The two selection laws are different, and this package now measures the
difference instead of asserting it away:

* `filtsim_z12.run_filtsim_z12_ladder` implements both laws behind
  `gate_mode`: `"coupled_2d_np_row_rejection"` (per-row `tgu(ng_r)`, the
  snapshot law) and `"coupled_2d_np_col_bgmax"` (default: candidate rows
  pre-drawn, grouped into consecutive 256-row scan blocks — the
  `rev_scan_g_u8_fused_256` block width — block bound `Bm` = max `ng_r` over
  cap-passing rows in the block, one shared `tgu` per block derived from
  `Bm`; row scores remain per-row).
* Live comparison at the same seed and operating point (`U = 8,192`, audit
  diagnostics `run_u12` block, recorded in `h3_sensitivity_bridge_u13`):
  column law `keep_frac = 0.400225`, `N_l = 19`, `N_sw = 29`; row law
  `keep_frac = 0.472642`, `N_l = 24`, `N_sw = 34`. Ratios column/row are
  `0.79` (`N_l`) and `0.85` (`N_sw`): the production-faithful law is
  stricter at the gate and produces the smaller filtered matrix at this
  scale, well inside the charged caps' headroom over the snapshot ladder
  (`nl_cap`, `sw_cap` sit `>2x` above every snapshot rung mean from
  `2^22..2^26` and `>2x` above `mean + 2*se` at `2^26`, asserted live).
* The same-matrix full-vs-proxy comparison in `w8_verifiers.py` uses the
  ladder's own trimming (toward `1.25x` the 2-core column count), not the
  production surplus-6 trimming; it is therefore evidence about the
  trimming stage only, and no cap in this package is derived from it. The
  caps are charged at the snapshot ladder's `2^26` values with the headroom
  above; the step from the ladder scale to production `U'`, and from the
  row-law snapshot to the column law at production scale, remains declared
  premise `H3`, now with the measured toy-scale law ratio above instead of
  an identity assertion. Rank at production is the declared premise `H-R`;
  the Lean 4.36 signed block-triangular SGE rank theorem and the 4-seed
  `hx_z12` full-rank checks are its formal and finite-scale support. The
  residual premise is declared, not proved.
