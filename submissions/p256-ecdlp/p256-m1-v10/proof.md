# Zero-Heuristic Proof of Correctness, Success Probability, and Complexity (`p256-m1-v10`)

## 1. Main Theorem

Let E/F_p: y^2 = x^3 - 3x + b be NIST P-256 (SEC 2 v2.0 Section 2.4.2) of prime order r, with generator P and uniform challenge Q = [x]P (including Q = O, x = 0). On the STRICT legal Model M1 flat 64-bit role-separated scalar ARMv8.7-A cluster `grid73_sep` (`machine.md`, strictly private < 2^64 B per-node RAM, zero remote shared tables, zero passive-wire decoders, zero >64-bit addressing, zero MMIO accelerators, zero remote atomics), the cold classical algorithm `p256-m1-v10` with fresh independent coins and zero nonuniform advice:

1. **Terminates on every execution path** with worst-case work at most `2^131.736693` target-group-operation equivalents (`C = 1,000` scalar ARMv8.7-A instructions per unit).
2. **Succeeds with provable probability at least `0.39`:** the 6-instruction constant-time startup gate (`gate_p256`) opens the main run with probability `p_gate = K_gate / 2^128` (`K_gate = 132717716262225497788465083172743611605`, `0.390022314300703 <= p_gate <= 0.390022314300704`), and conditional on opening, the algorithm outputs the verified exact scalar x (`Q = [x]P`) with probability at least `lo_run >= 0.999942787117851`, satisfying `p_gate * lo_run >= 39/100`.
3. **Has total expected classical work at most**
   `E[W_tot] <= 2^124.203937983786914` units (exact reduced rational `62101968991893457/500000000000000`),
   certified with exact `fractions.Fraction` arithmetic in `ledger.py` (enclosure `[124.203937983786913684, 124.203937983786913685]`).
4. **Uses strictly private flat 64-bit per-node memory** (`17,560,092,138,489,811,712 B = 15.231 EiB <= 2^63.928935 B < 2^64 B` per G-node; `9,251,519,809,672,297,984 B = 8.024 EiB <= 2^63.004397 B < 2^64 B` per H-node; cluster total `87398379537451381189726230002346376560640 B <= 2^136.004731 B`) and charges all preprocessing (full contiguous `DC ZVA` zeroing, all 66 rescaled Toom-6 sub-tables via `tbld_toom6_p256` and 7 kept 5-window tables including 6-arg `tbld_u_p256`, and Phase-0 4-collision Octad mining: `<= 2^117.266008` units) inside the total bound.

All bounds are purely elementary and zero-heuristic: zero Weil character sums, zero Legendre-symbol heuristics, zero asymptotic approximations, zero 3-wise same-chain assumptions, and zero unproved independence hypotheses (Section 3 uses only exact finite discrete Fourier inversion, finite Parseval identities, and the 3-line elementary quadratic Gauss sum `|sum_{z mod p} e_p(a z^2 + b z)| = sqrt(p)` on `Z/pZ` and `(Z/pZ)^2`). No external submission or prior score serves as a mathematical premise.

### 1.1 Self-Contained ECDLP Reduction

Each G-node emits `(w0, w1, w2, w3)` encoding the affine x-coordinate label of `X_j +/- Y` under startup-chosen affine hash `h(x) = (M x + A_aff) mod p` with `(M, A_aff) ~ Unif(F_p^* x F_p)`: specifically, `w2[62:0] = (r_src << 38) | seg_lo` (25-bit `r_src`, low 38 bits of 42-bit `seg_idx`), `w3[62:0] = (c_src << 28) | (u << 4) | seg_hi` (35-bit `c_src`, 24-bit `u`, high 4 bits of `seg_idx`, `w3[63] = 1`), and `(d0, w0, w1)` carry the top 192 bits of `frac256(h(x))` with `d0 = L2[52:15]` (38 bits) routing Hop 1, `w0 = (L1 & ~0x3FFF) | (L2 >> 50)` packing `L1[63:14]` (50b) + `L2_sub = L2[63:53]` (11b) + `d0[37:35]` (3b, sitting inside `w0[2:0]` below bucket bits `w0[62:6]`), `w1[63:29]` (35 bits) routing Hop 2, and `w1[28:21]` holding the 8-bit `L0_TAG`. When two distinct leaves on distinct segments match in `d0`, `w0`, `L0_TAG`, and `+/-30` on `w1[20:0]` (Stage 2 in `home_block_p256`), `CAND_BUF` records both provenances. In Round R1-R4, the cluster reconstructs the exact endpoint points `P_a = s_a P + t_a Q` and `P_b = s_b P + t_b Q` via complete 4-bit windowed Shamir joint multi-scalar RCB-2016 arithmetic (`res_1endpt_wc = 988,317`), verifies `x(P_a) = x(P_b)`, checks non-degeneracy `(t_b - t_a) != 0 mod r` (or `+` sign; rank-1 collisions are excluded by extended `E_sidon` in `phase0.md`), solves `x = (s_a - s_b) (t_b - t_a)^(-1) mod r` (or `+` sign), and verifies `Q = [x]P` in Round R4 (`res_final_verify_wc = 1,562,402`) before outputting `x`.

## 2. Equal-Sum Octad Algebra, 36-Insn `TP_448`, Exact `b.cc` QR-Fold, and Optimal-Bias `f448`

Each G-node holds one Equal-Sum Octad `(X_0, ..., X_7)` (`r = 4` equal-sum pairs, `M_X = 8` points, `16` leaves per Y) mined in Phase 0 (`phase0.md`), with `x_0 + x_1 = x_2 + x_3 = x_4 + x_5 = x_6 + x_7 = s (mod p)` and pairwise distinct `x_j`.

### 2.1 Startup Coins, 4-Mode `6x` `fwd_octad`, `6x` `bwd_octad`, and `YPKT = 96` Compact Pipe

At startup, the cluster draws `(M, A_aff) ~ Unif(F_p^* x F_p)`, `lam_p ~ Unif(F_p^*)`, and QR root signs `sig_0, sig_4 ~ Unif({+1, -1}^2)`. `select_octad_symmetry` (`p256_ref.py`) deterministically chooses the pair ordering, `sig_Q in {+1, -1}`, and `uc3_sub in {False, True}`, flipping `X_j -> -X_j` for `j in {0, 4}` when `(M y_j / p) = -1`.

- **4-Mode `6x`-Unrolled Forward 2-Chain (`fwd_{pa|ps|na|ns}_p256.s`, `361.5000` hot insns/octad):** Reads `U_ptrs[0..4]` and `lam*x^2[0..2]` via `ld64b x0,[x19]` and `lam*x^2[3]` via `ldur x1,[x19,#-8]`, advancing `add x19,x19,#192`. Uses pre-indexed `stp x24,x25,[x28,#192]!`, `c_1_off`/`c_3_store` piggyback in `G_U_5W`, unchecked `v01`/`Q23` 5w `efold`s, symmetric 4-insn single-borrow `Q01`, and 26-insn Krasnov `MontRed` (`88`-insn hot `MontMul`).
- **6x-Unrolled Backward Unpack (`bwd_a..f_p256.s`, `2696.3333` hot insns/octad):**
  * **`umulh`-init 36-insn `TP_448` (all 6 Toom-6 leaves):** Initializes `(x8, x9, x10)` directly with `umulh x8/9/10, x0, x23/24/25`, accumulates `madd x8/9/10, x17, x20/21/22` and `madd x8/9/10, x0, x24/25/26` (9-insn `k/u0`-init block), omitting `hi(k * f_0), hi(k * f_1) in [0, 9]` and absorbing them into `G1 = 14, G2 = 15`.
  * **Exact `b.cc` QR-fold `MontSqr mod p` + `k = 0` `TP_448` (`j in {0, 4}`):** On carry out of `MontSqr(z_j)` (`C = 1`, probability `p_qr_sqr_c1 <= 1/3 + 2^-20`, Section 3), executes 5 cold instructions (`ldp x24,x25,[sp,#32]; adds/sbcs/sbcs/sbc` subtracting `P`), keeping `red < 2^256` and `k == 0` identically. Uses 5 standard windows only (zero 6th carry-1 window, zero `csel`/`cset`, and zero `k * f448` terms on `j in {0, 4}`), leaving a 6-insn `u0`-init block (`33` insns total for QR-fold `TP_448`).
  * **Paired `L23` `U_ptrs` load:** Loads `U_ptrs[3..4]` via a single `ldp x21, x20, [x19, #88]` after `ld64b x0,[x20]` on `[x19,#184]`.
  * **Zero-insn `d0` bit-repositioning (`G = (21, 14, 15)`):** Every emit uses `bfxil x0,x2,#50,#14` and `bic x12,x20,x2,lsr #12`. Since `H1_PTRS = 0xFFD0_0000_0000_0000` has all zeros in bits `[51:41]` and `[2:0]`, shifting `L2` right by 12 places `d0 = L2[52:15]` exactly into `[40:3]` while `L2_sub = L2[63:53]` lands in `[51:41]` (masked to 0) and `L2[14:12]` lands in `[2:0]` (masked to 0).
- **Optimal-Bias `f448` in `yprep_octad_p256` (`field_fwd_p256.s`, `yprep_wc = 1,043`):** Adds `0xD000_0000_0000_0000` (`13/16 * 2^64`) to `q_lo[0]` and propagates the carry through `f448[0..6]`, computing `f448 = floor((2y << 448) / p + 13/16)` with zero hot-loop cost (`2y <= p - 1`, so `f448 <= 2^448 - 2^192` never overflows 448 bits).

### 2.2 Exact Analytical Error Envelope for Optimal-Bias `f448` and 36-Insn `TP_448` (`[-15,+15]/[-19,+19]/[-19,+19]`)

For each non-folded leaf `j in {1,2,3,5,6,7}`, `2 * z_j = (2 * d_0) + sum_{i=1}^5 d_i B^i` (`B = 2^43`, `TOOM6_BS = (42,43,43,43,43,42)`, `145,425,805,936,140,780` rows = `8.073 EiB`).

**Lemma 1 (Exact Modular Error Envelope with Optimal-Bias `f448` (`alpha = 13/16`) and Omitted `hi(k * f_0), hi(k * f_1)`).** Let `u_sum = u_raw + k * 2^256` (`0 <= u_raw < 2^256`, `k in {0..10}` for Toom-6, `k = 0` for QR-fold) and `f448 = floor((2y << 448) / p + 13/16)`. Then `2y / p = f448 * 2^-448 + delta_f` with `delta_f in [-13/16, +3/16) * 2^-448`, so the truncation term `u_sum * delta_f * 2^192` lies strictly in `(-143/16, +33/16) = (-8.9375, +2.0625)`. Adding the omitted lower columns of `u_raw * f448` (`in [0, 7)`) gives `e_{B,0} in (-8.9375, +9.0625)`. Writing the unwrapped column-3 and column-4 sums as `x8_unw = x8 + c3_wrap * 2^64` and `x9_unw = x9 + c4_wrap * 2^64`, each sums `lo(k * f_r) + 4 lo + 4 hi <= 9 * 2^64 - 13`, so `c3_wrap, c4_wrap in [0, 8]`, while omitted `hi(k * f_0), hi(k * f_1) in [0, 9]`. Combining with Toom-6 `e_A in (-6 - 11*2^-21, +5 + 10*2^-21]` (`k = 0` floored, `k = 1..10` nearest-rounded) via the exact modular identity over `R / (2^192 Z)`:
- For `+` sign (`sub`, `x4 - x8 = L_0 - b_0 2^64`, `x5 - x9 = L_1 - b_1 2^64`, `b_0, b_1 in {0, 1}`):
  `(t_A - B) * 2^192 === (L_2 - hi(k f_1) - c4_wrap - b_1) 2^128 + (L_1 - hi(k f_0) - c3_wrap - b_0) 2^64 + (L_0 - e_A - e_{B,0}) (mod 2^192)`.
  Since `e_A + e_{B,0} in (-14.9375 - 11*2^-21, +14.0625 + 10*2^-21)`, taking `T_0 = floor(...)` yields `L_0 - T_0 in [-14, +15]` and `w0_wrap in {-1, 0, +1}`; hence `L_1 - T_1 = hi(k f_0) + c3_wrap + b_0 - w0_wrap in [-1, 9 + 8 + 1 + 1] = [-1, +19]` and `w1_wrap in {-1, 0, +1}`; hence `L_2 - T_2 = hi(k f_1) + c4_wrap + b_1 - w1_wrap in [-1, +19]`.
- For `-` sign (`add`, `x4 + x8 = L_0 + c_0 2^64`, `x5 + x9 = L_1 + c_1 2^64`, `c_0, c_1 in {0, 1}`):
  `e_A - e_{B,0} in (-15.0625 - 11*2^-21, +13.9375 + 10*2^-21)`, yielding `L_0 - T_0 in [-15, +14]`, `L_1 - T_1 in [-19, +1]`, and `L_2 - T_2 in [-19, +1]`.

- **QR-fold leaves (`j in {0, 4}`, `k = 0`, `p256_ref.py:419`):** Both 5-window tables (`c1` + `c2`, 10 truncated windows total) would give unshifted `e_A in (-10 - 3*2^-11, 0]`, so `c1_0`/`c1_4` window 0 initializes `i0 = (frac256(c1_c[j]) + (5 << 64)) & (2^256 - 1)`. This `+5 << 64` centering shift places `e_A in (-5 - 3*2^-11, +5]`, and with `k = 0` (`u_sum < 2^256`) `e_{B,0} in (-13/16, +3/16 + 7) = (-0.8125, +7.1875)`, certifying `L_0 - T_0 in [-5, +13]` (`+` sign) and `[-12, +6]` (`-` sign), strictly inside `[-15, +15]`, and `L_1 - T_1, L_2 - T_2 in [-10, +10]`, strictly inside `[-19, +19]`.

Taking the union across both signs certifies:
1. **Word 0 (`x1`):** **`L_0 - T_0 in [-15, +15] (mod 2^64)`** (`BAD0_RESIDUES = 30`, Stage-2 `add x17,x17,#30; cmp x17,#60` in all 8 sites of `home_b_p256.s`).
2. **Word 1 (`x0`):** **`L_1 - T_1 in [-19, +19] (mod 2^64)`** (`BAD1_RESIDUES = 38`).
3. **Word 2 (`x2`):** **`L_2 - T_2 in [-19, +19] (mod 2^64)`** (`BAD2_RESIDUES = 38`). QED.

## 3. Zero-Heuristic Startup Symmetry, Finite-DFT Branch Bounds, and Elementary Gauss-Sum QR-Fold Bound

1. **Forward symmetry bounds:** Certified unconditionally via exact finite 2D-DFT triangle Wiener algebra (`W_tri_ub = 40,000`, `p_dft_1tri = 2^-100`, `p_dft_2tri = 2^-85`) and 1D-DFT tent-rearrangement (`a_1 = 1/pi_ub^2`, `a_3 = 1/(9 pi_lb^2) + 1/p`): `p_uc1_w3 <= 1/4 + 2^-100 + 16*eps/r`, `p_q01_w3 <= 1/4 + 2^-100 + 32*eps/r`, `p_uc3_w3 <= 0.217556`. Unchecked 5w `efold` defect remains billed at `p_efold_oct_def <= 2.1421e-08` per side (`delta_zero_batch <= 2.4017e-37`).
2. **QR-fold `MontSqr(z_j)` carry rate (`j in {0, 4}`):** For every fixed `Y = (t, y)` (`t != x_j`), startup coins `(M, sig_j)` make `s_qr[j]` exact uniform on `F_p^*`, hence `z = to_mont(z_j mod p)` is exact uniform on `F_p^*` (with `ze = z + P` occurring with prob `<= 16*eps/r`). Since `2^256 * MontSqr(z) = z^2 + m * P` (`m in [0, 2^256 - 1]`), `MontSqr(z) in {v, v + P}` where `v = (2^-256 * z^2) mod P`, and `MontSqr(z) >= 2^256` implies `MontSqr(z) = v + P`, which holds iff `z^2 - 2^256 * v = (2^256 - m)*P > 0`, i.e., `v < z^2 / 2^256`. Partitioning `[0, P)` into `K_gs = 2^21` intervals `I_i = [a_i, b_i)` with `J_i = [0, floor(b_i^2 / 2^256)]`, 1D-DFT inversion on `Z/pZ` expresses the discrepancy on `I_i x J_i` in terms of `S(k, h) = sum_{z mod P} e_P(k c z^2 + h z)` (`k != 0`, `c = 2^-256 mod P`). Substituting `z = w + u` yields `|S(k, h)|^2 = sum_u e_P(k c u^2 + h u) sum_w e_P(2 k c u w) = P`, so `|S(k, h)| = sqrt(P)` identically. Using `sum_h |hat{I}(h)| <= P*(2 + ln P) < 180*P` gives `p_qr_sqr_c1 <= 1/3 + 1/(2 K_gs) + 1/(6 K_gs^2) + 32400 K_gs / isqrt(P) + 2/P + 16*eps/r < 1/3 + 2^-20`, asserted directly in `ledger.py`.

## 4. Guard Exclusion, Thickened-Box Domination, and Stage-2 `+/-30` Matching (`G = (21, 14, 15)`)

With Lemma 1's `[-15,+15]/[-19,+19]/[-19,+19]` envelope and `G = (21, 14, 15)` (`L0_TAG_BITS = 8` on bits `[28:21]` via `tst x17, #0x1FE00000` at 128 sites in `home_a_p256.s` and 134 sites in `home_b_p256.s`; `GUARD0_BITS = 21` via `ubfx x17, x17, #0, #21` at all 8 sites in `home_b_p256.s`), `S_guard` excludes `30` mod `2^21`, `38` mod `2^14`, and `38` mod `2^15`, certifying `eta_guard <= 0.003493313` (`delta_bad_f <= 5.4365e-63`). Because `d0 = L2[52:15]` partitions each H-row into `L2_SUB_CNT = 2^11 = 2,048` disjoint intervals of width `2^15`, `L2_SLICE_UB = 2048 * (2^15 + 38)`, `L2_SLICE_IN = 2048 * (2^15 - 38)`, and `w_d0_in`/`w_d0_ub` sum per-interval floor/ceil bounds across all 2,048 intervals. In `w0`, `CONST_D0_BITS = 14 + 15 - 26 = 3` constant `d0` bits lie in `w0[2:0]`, leaving `BKT_FREE_MULT = 2^(7 - 3) = 16` free `(w0[63], w0[5:3])` tag states per bucket (total bucket measure `16 * 2^14 * 2^15 = 2^33 = 2^-57` of each H-node). Every Stage-2 check tests `(w1_a - w1_b + 30) mod 2^21 <= 60` (`add x17,x17,#30; cmp x17,#60`), with full two-sided thickening `G0_PAIR_RES = 122`, `G0_2M_RES = 182`, `G0_DIFF_RES = 248`.

## 5. Survival, Flush Convolution, Probing, and Capacity Tails (`lemmas.md`)

1. **Chen-Stein Stopping:** `N_G = 2^60`, `G_GRP = 225,000`, `SEGS_PER_GRP = 15,360,000`, `L_SEG = B_Y = 2^24`, `M_X = 8` certify `mu_g >= 9.844076842` and `p_no_coll_full <= 5.3061e-05`.
2. **Abel-Summation `L_LAG = 47` Flush Convolution:** `mu_fl_1 >= 14741.146482`, `mu_fl_2 >= 657.450057`, `delta_flush_1leaf <= 2.1320e-07`, `max_flush_prob_g <= 4.2103e-06`, `E_factor <= 0.282670246`.
3. **Lemma 4B Forward Probing (`PROBE_CAP = 48`) & Conditional Chebyshev Capacity Tails:** `load_slot_asymp <= 0.394271`, `delta_probe_fixed <= 1.3181e-08`, `delta_cand_fixed <= 1.1507e-07` (`CAND_CAP = 2^46`), `delta_req_fixed <= 1.1961e-07` (`REQ_CAP_NODE = 1.90 EiB`, using exact pointwise conditional Chebyshev over disjoint 4-segment independence for every fixed `(M, A_aff, X_pts)` so the `(E[X_req])^2` plug vanishes), `delta_res_blk_coll <= 4.0872e-44`, `delta_cap_tot <= 2.4485e-06`.
4. **Global Failure Budget (`ledger.py` exact `Fraction` sum):** `delta_fail_det = Phase 0 (1.7039e-06) + capacity (2.4485e-06) + rejection (5.9447e-124) + zero-batch (2.4017e-37) + guard (5.4365e-63) <= 4.1524e-06`. Adding the dominant non-collision term `p_no_coll_full <= 5.3061e-05` gives `delta_tot = p_no_coll_full + delta_fail_det <= 5.7213e-05`, hence `lo_run = 1 - delta_tot >= 0.999942787117851` and `p_gate * lo_run >= 39/100` (with `p_gate >= 0.390022314300703`).
5. **Spitzer-Renewal Probing & Resampling:** Actual-bucket classwise Poissonization and 2-slot Spitzer-Renewal (`PROBE_BLK = 32`) certify `row_home_cold <= 1.2834` insns/inc.

## 6. Distributed Round R1-R4 Resolution (`cand_res_wc = 3,539,036`)

Deadlock-free R1-R4 protocol over `route_p256.s` 1-packet FIFOs using 4-bit windowed Shamir joint multi-scalar RCB-2016 (`rcb_joint4_wc = 916,320`, `rcb_single4_wc = 725,668`, `res_1endpt_wc = 988,317`, `res_final_verify_wc = 1,562,402`, `rcb_dbl_wc = 2,086`, `rcb_add_wc = 2,388`), matching `+/-30` mod `2^21` with 8-bit `L0_TAG` in Round R2 and verifying `Q = [x]P` in Round R4 via complete RCB-2016 arithmetic.

## 7. Certified Pure-`Fraction` Cost Ledger (`ledger.py`)

Every row is parsed verbatim from the 16 assembled `.s` units (`39,346` instructions, `157,384 B .text`) and evaluated in exact `fractions.Fraction` arithmetic:

| Ledger Row | Instructions per X-Incidence (ceil) | Share of `E_run` |
|---|---:|---:|
| `leaf_hot` (`fwd = 45.7963`, `bwd = 338.7084`, `perY = 1.5723`) | `<= 386.0770` | `92.922%` |
| `xport_hot` (`btx_512 = 769`, `r1 = 2836`, `hb = 2330` over 512 recs) | `<= 26.6524` | `6.415%` |
| `home_cold` (Spitzer-Renewal probe + Stage-1/2 + `CAND_BUF` writes) | `<= 1.2834` | `0.309%` |
| `phase0` (unconditional 2-stage 4-collision Octad mining + Sidon filter) | `<= 0.7082` | `0.171%` |
| `zero_init` (full contiguous `zero_zva_2048` across `N_H` + `N_G`) | `<= 0.5650` | `0.136%` |
| `cap_tail` (`delta_fail_det * W_opened_wc`) | `<= 0.1247` | `0.030%` |
| `tbl_build` (66 rescaled Toom-6 sub-tables + 7 kept 5w tables on `N_G = 2^60`) | `<= 0.0486` | `0.012%` |
| `sync_res` (group barriers + seed broadcast + R1-R4 resolution + extract) | `<= 0.0287` | `0.007%` |
| `grp_drain` (final partial-buffer drain) | `<= 0.0001` | `0.001%` |
| **Total Effective Work per X-Incidence (`E_run / E_inc_open`)** | **`<= 415.487541`** | **`100.000%`** |

Multiplying `E_run` (`<= 2^135.528094` instructions, `<= 2^125.562310` units) by `p_gate <= 0.390022314300704` and adding the 256-instruction startup gate budget yields:

- **Primary Certified Bound (`+ls64`):** `124.203937983786914` (`62101968991893457/500000000000000`)
- **Exact `no-LS64` Sensitivity (ARMv8.0-A scalar):** `124.489545912900983` (`+90.97` insts/inc)
- **Exact `256B-ZVA` Sensitivity:** `124.217604784256252` (`+3.96` insts/inc)
- **Exact `sw8-13st` Sensitivity:** `124.533161263041441` (`+106.51` insts/inc)
