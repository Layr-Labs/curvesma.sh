# Zero-Heuristic Proof of Correctness, Success Probability, and Complexity (`p256-krasnov-w3`)

## 1. Main Theorem

Let E/F_p: y^2 = x^3 - 3x + b be NIST P-256 (SEC 2 v2.0 Section 2.4.2) of prime order r, with generator P and uniform challenge Q = [x]P (including Q = O, x = 0). On the STRICT legal Model M1 flat 64-bit role-separated scalar ARMv8.7-A cluster `grid73_sep` (`machine.md`, strictly private < 2^64 B per-node RAM, zero remote shared tables, zero passive-wire decoders, zero >64-bit addressing, zero MMIO accelerators, zero remote atomics), the cold classical algorithm `p256-krasnov-w3` with fresh independent coins and zero nonuniform advice:

1. **Terminates on every execution path** with worst-case work at most `2^131.366151` target-group-operation equivalents (`C = 1,000` scalar ARMv8.7-A instructions per unit).
2. **Succeeds with provable probability at least `0.39`:** the 6-instruction constant-time startup gate (`gate_p256`) opens the main run with probability `p_gate = K_gate / 2^128 <= 0.390022057315909` (`K_gate = 132717628814831266827159432844970244059`), and conditional on opening, the algorithm outputs the verified exact scalar x (`Q = [x]P`) with probability at least `lo_run >= 0.999943445978260`, satisfying `p_gate * lo_run >= 39/100`.
3. **Has total expected classical work at most**
   `E[W_tot] <= 2^124.224377015362686` units (exact reduced rational `62112188507681343/500000000000000`),
   certified with exact `fractions.Fraction` arithmetic in `ledger.py` (enclosure `[124.224377015362685590, 124.224377015362685591]`).
4. **Uses strictly private flat 64-bit per-node memory** (`17,848,322,514,641,523,456 B = 15.481 EiB <= 2^63.952423 B < 2^64 B` per G-node; `9,244,764,410,231,241,856 B = 8.019 EiB <= 2^63.003343 B < 2^64 B` per H-node; cluster total `87334908900652647830017614371330465988608 B <= 2^136.003683 B`) and charges all preprocessing (full contiguous `DC ZVA` zeroing, all 66 rescaled Toom-6 sub-tables via `tbld_toom6_p256` and kept 5-window tables including 6-arg `tbld_u_p256`, and Phase-0 4-collision Octad mining: `<= 2^117.266511` units) inside the total bound.

All bounds are purely elementary and zero-heuristic: zero Weil character sums, zero Legendre-symbol heuristics, zero asymptotic approximations, zero 3-wise same-chain assumptions, and zero unproved independence hypotheses (Section 3 uses only exact finite discrete Fourier inversion and finite Parseval identities on `Z/pZ` and `(Z/pZ)^2`). Complete proofs of the five supporting analytical modules appear in `lemmas.md`, and the unconditional Phase-0 4-collision Octad mining proof appears in `phase0.md`.

## 2. Equal-Sum Octad Algebra: Krasnov `MontMul`, 4-Mode `6x` `fwd_octad`, `6x` `bwd_octad`, and Rescaled Toom-6

Each G-node holds one Equal-Sum Octad `(X_0, ..., X_7)` (`r = 4` equal-sum pairs, `M_X = 8` points, `16` leaves per Y) mined in Phase 0 (`phase0.md`), with `x_0 + x_1 = x_2 + x_3 = x_4 + x_5 = x_6 + x_7 = s (mod p)` and pairwise distinct `x_j`.

### 2.1 Startup Coins, Deterministic Octad Symmetry (`select_octad_symmetry`), QR Folding, and 2-Chain Tree Unpack

At startup, the cluster draws fresh independent coins `(M, A_aff) ~ Unif(F_p^* x F_p)`, `lam_p ~ Unif(F_p^*)`, and QR root signs `sig_0, sig_4 ~ Unif({+1, -1}^2)`. Given `(X_0, ..., X_7)` and `lam_p` alone (zero dependence on `Q, M, A_aff, Y`), `select_octad_symmetry` (`p256_ref.py`) deterministically selects the octad pair ordering, `sig_Q in {+1, -1}`, and `uc3_sub in {False, True}` (Section 3), after which negating `X_j -> -X_j` for `j in {0, 4}` whenever `(M y_j / p) = -1` (using `p = 3 (mod 4)`) makes `M y_j` a nonzero QR without altering `x_j, s, c_m, E_sidon` and sets `s_j = sig_j (M y_j)^((p+1)/4)` exact uniform on `F_p^*`.

- **4-Mode `6x`-Unrolled Forward 2-Chain (`fwd_{pa|ps|na|ns}_p256.s`, `361.500` hot insns/octad, `366.370` total expected insns/octad):** Dispatched once per batch in `batch_y_driver_octad_p256` (`tbld_p256.s`, `tbnz x24, #1` / `tbnz x24, #0`) according to `(sig_Q, uc3_sub) in {+1,-1} x {add, sub}`. Each of the 4 units is `6x`-unrolled with exact reciprocal-multiply `n % 6` Duff dispatch (`0xAAAAAAAAAAAAAAAA + 1`, `umulh`, `lsr #2`, `2,345` insns, `38,863 B < 65,536 B`) and retains Cut V6-1 (pre-indexed `stp x24,x25,[x28,#192]!`), Cut V6-2 (`c_1_off` and `c_3_store` piggybacked into the upper 32 B of `G_U_5W` windows 0 and 4 via 6-arg `tbld_u_p256`), unchecked `v01`/`Q23` 5w `efold`s, symmetric 4-insn single-borrow `Q01`, and 26-insn Krasnov `MontRed` (`88`-insn hot `MontMul`). When `uc3_sub = True` (`fwd_ps`, `fwd_ns`), window 4 stores `c_3_store = (p - c_3_off) mod p <= (p - 1)/2` and the kernel computes `v_01 - c_3_store` with 4-insn `+p` borrow repair (`subs #1; adcs x16; adcs xzr; adc x17`), delivering the identical canonical residue `uc3 = (v_01 + c_3_off) mod p` into `PBUF[i] + 160` so `bwd_octad_p256` is completely unchanged.
- **Sign-Unified Backward Unpack (`bwd_octad_p256`, `6x`-unrolled Mach-O-clean across `bwd_a..f_p256.s`, `2728.3333` hot insns/octad):** Peels `B_A, B_B` to recover `I_01, I_23, I_{p,0}, I_{p,2}`; computes `I_{p,1}` via `c1_4[32..63]` and `I_{p,3}` via unused `c2_0[0..31]` with leaf-local unchecked 5w `efold`; evaluates dual `(L_0, L_1)` and `(L_2, L_3)` via `Y_CTX` pointers with leaf-local unchecked 5w `efold`; computes `z_{2m} = MontMul(I_{p,m}, L_m(t))` with `S1e` register re-coloring preserving Word-7 chained `x15 = BASE_0(j=1, 5)`; uses exact `n % 6` Duff dispatch with local trampolines `L_bo_go1..4` (zero `b.cond external`, 100% Mach-O clean).

### 2.2 128-Bit-Aligned Rescaled Toom-6 (`TOOM6_BS = (42, 43, 43, 43, 43, 42)`) and Tightened `[-10,+10]` Lemma 1

For each non-folded leaf `j in {1, 2, 3, 5, 6, 7}`, `2 * z_j = (2 * d_0) + sum_{i=1}^5 d_i B^i` (`B = 2^43`, `8`-insn extraction, `139` insns/leaf, minimal `29`-op Vandermonde shift-add DAG, `145,425,805,936,140,780` Toom-6 rows = `8.074 EiB`). QR-folded leaves `j in {0, 4}` retain the `129`-insn `c1 + MontSqr + c2` path.

**Lemma 1 (Exact Tightened Centered 11-Row Toom-6 Error Envelope Including 320-Bit Builder Drift).** Initializing Toom-6 sub-table `k = 0` with truncation (`0` bias, error in `(-1 - 2^-21, 0]`) while `k = 1..10` retain nearest-rounding (`+(1 << 127)`), and nearest-rounding `carry_fold[0..10]` word 0 in `yprep_octad_p256` (`add x4, x4, x7, lsr #63`), every emitted label `(L_2, L_1, L_0)` of `bwd_octad_p256` satisfies
`L_0 - T_0 in [-10, +10] (mod 2^64)`, `L_1 - T_1 in [-6, +6] (mod 2^64)`, `L_2 - T_2 in [-6, +6] (mod 2^64)`.

*Proof.* Summing the 11 Toom-6 rows yields `e_A in (-6 - 11*2^-21, +5 + 10*2^-21]`; adding `frac_+- in [0, 1)` centers `e_A + frac_+- in (-6 - 11*2^-21, +6 + 10*2^-21)`. For `TP_448`, the 4 `umulh` truncations and 4 omitted tails have deficit in `[0, 8)` while nearest-rounded `carry_fold` word 0 has error in `[-0.5, +0.5]`, so `+4` puts `e_{B,0} in (-4.5, +4.5]`. Combining gives `(-10.5 - 11*2^-21, +10.5 + 10*2^-21) cap Z = [-10, +10]` on all 12 Toom-6 leaves (and `[-9, +10]` on all 4 QR-fold leaves), and `[-6, +6]` on words 1 and 2. QED.

## 3. Zero-Heuristic Startup Symmetry, Exact Finite-DFT Branch Bounds, and Unchecked-`efold` Billing

Let `H = (p - 1)/2 < 2^255`, `mu(x) = min(x mod p, p - (x mod p)) in [0, H]`, and `v_01(Y) = to_mont(lam_p * t_0(Y))` where `t_0(Y) = x_Y^2 - s x_Y + m_01`. For any `a in F_p^*`, the map `Y -> t_0(Y) / a` on `E(F_p)` has fiber multiplicity `N(v) <= 4` (`<= 2` values of `x_Y`, `<= 2` of `y_Y`), and `Y -> (t_0(Y) / a)^2` has fiber multiplicity `N_Q(v_sq) <= 8`.

**Lemma W3-A (Exact 2D-DFT Triangle Wiener Norm).** On `(Z/pZ)^2`, for the right triangle `T_1 = {(u, w) : 1 <= u <= H, p - u <= w <= p - 1}`, the discrete 2D Fourier transform `ghat_1(j, k) = sum_{(u,w) in T_1} e_p(-ju - kw)` satisfies, for all `k != 0`, the exact geometric-series identity
`ghat_1(j, k) = [e_p(k) / (1 - e_p(k))] * (D_H(-j) - D_H(k - j))`, where `D_H(t) = sum_{u=1}^H e_p(tu)`.
Since `|D_H(t)| <= 2 / |1 - e_p(t)|` (`t != 0`), `D_H(0) = H`, and `S_p = sum_{k=1}^{p-1} 1 / |1 - e_p(k)| = sum_{k=1}^H 1 / sin(pi k / p) <= (p/2)(1 + ln H)` (from `sin(x) >= (2/pi) x` on `[0, pi/2]`), summing `|ghat_1(j, k)|` over all `(j, k)` (plus the `k = 0` line bounded by `1/4 + (1/2)(1 + ln H) + 1/6`) yields the Wiener norm bound
`||1_{T_1}||_A = (1/p^2) sum_{j,k} |ghat_1(j, k)| <= 1/4 + (1 + ln H)(3/2 + ln H) + (1/2)(1 + ln H) + 1/6 < 32,000 < 40,000 = W_tri_ub`
for NIST P-256 (`1 + ln H < 178`). For ANY function `g` on `(Z/pZ)^2` with 2D Wiener norm `||g||_A`, exact finite 2D-DFT inversion on lines `w = u * v (mod p)` gives
`(1 / (r(p-1))) sum_{Y : v(Y) != 0} sum_{u=1}^{p-1} g(u, u v(Y)) <= |supp(g)| / (p(p-1)) + (N_max * p / (r(p-1))) * ||g||_A`.

Applying `select_octad_symmetry` at startup yields exact zero-heuristic bounds for all 5 forward cold branches (`4` insns each) plus all `10` `bwd` MontMuls (`P_A, P_B` and `bwd` MontMuls retain Theorem 1C `<= 1/4 + 16*eps/r`):

1. **`uc1` via `swap(0, 1)` (`p_uc1_w3 <= 1/4 + 2^-100 + 16*eps/r`, saving `-1.000` Ir/octad):** Swapping pairs `(0, 1)` negates `d_01 = (c_1 - c_0)/2` while leaving `m_01 = (c_0 + c_1)/2` and `v_01` unchanged, forcing `c_1_off = to_mont(d_01) in [1, H]`. The carry event `v_01 + c_1_off >= p` across `u = to_mont(lam_p d_01) in F_p^*` is the 2-triangle indicator `T = T_1 union T_2` (`|T| = (p^2 - 1)/4`, `||1_T||_A <= 2 W_tri_ub`). By Lemma W3-A with `N_max = 4`, the discrepancy is `<= (8 p / (r(p-1))) W_tri_ub < 2^-238 < 2^-100 = p_dft_1tri`, plus `16*eps/r` for the `v_01 >= p` / `[p, 2^256)` edge.
2. **`Q_01` via `sig_Q` and `p = 3 (mod 4)` QR-to-Interval Bijection (`p_q01_w3 <= 1/4 + 2^-100 + 32*eps/r`, saving `-1.000` Ir/octad):** Let `u_Q = to_mont(lam_p^2 d_01^2) in QR_p`. Choosing `sig_Q = +1` iff `u_Q <= H` (`fwd_pa`/`fwd_ps`, borrow iff `v_01^2 < u_Q`) and `sig_Q = -1` iff `u_Q > H` (`fwd_na`/`fwd_ns`, borrow iff `v_01^2 > u_Q`): because `p = 3 (mod 4)`, `-1` is a QNR so `x = min(u_Q, p - u_Q)` bijects `QR_p` onto `{1, ..., H}`. For every `x in {1, ..., H}` and `y = (x v^2) mod p`: if `x in QR_p` then `u_Q = x` and borrow iff `y < x`; if `x not in QR_p` then `u_Q = p - x > H`, `v_01^2 = p - y`, and borrow iff `p - y > p - x`, identically `y < x`! Thus `QR_p` cancels out completely with zero Legendre symbols or Weil sums, leaving a single triangle `T_Q` (`|T_Q| = H(H-1)/2 < (p-1)H/4`, `||1_{T_Q}||_A <= W_tri_ub`) averaged over `x in {1..H}` and `N_Q <= 8`, with discrepancy `<= (16 p / (r(p-1))) W_tri_ub < 2^-236 < 2^-100`, plus `32*eps/r` for `v_01^2 < eps` or `d_01^2 < eps`.
3. **`uc3` via Non-Degenerate Partition + `swap(2, 3)` + `uc3_sub` (`p_uc3_w3 <= 0.217556`, saving `-1.130` Ir/octad gross, `-1.005` Ir/octad net after `6x` unroll):** Since an octad has 4 distinct pair products `c_m = lam_p x_{2m} x_{2m+1}`, at least one of the 3 partitions `(01|23), (02|13), (03|12)` satisfies `c_a + c_b != c_c + c_d`. Setting `alpha = c_2 - m_01` and `beta = c_3 - m_01`: if either is `0`, `uc3` carries/borrows with probability `0`; otherwise `gamma = beta / alpha in F_p \ {0, +1, -1}`. Choosing pair `3` to minimize `mu(u_m)` and setting `uc3_sub = (c_3_off > H)` gives `c_3_store = min(mu(u), mu(gamma u))` where `u = to_mont(lam_p alpha) ~ Unif(F_p^*)`.
   - **Exact 1D-DFT Tent Second-Difference Bound:** `Delta^2 mu(u) = mu(u+1) - 2 mu(u) + mu(u-1) = 2 delta_0 - delta_H - delta_{H+1}` gives exact Fourier coefficients `fhat(k) = -1/(4 p^2 sin^2(pi k / (2p)))` (odd `k`) and `-1/(4 p^2 cos^2(pi k / (2p)))` (even `k`) for `f(u) = mu(u)/p - mean`. Hence `|fhat(1)| = |fhat(p-1)| > 1/pi^2 = a_1` and every other `k in {2..p-2}` has `|fhat(k)| <= |fhat(3)| < 1/(9 pi^2) + 1/p = a_3`. Since `|f(u) - f(gamma u)| <= 1/2`, pointwise `|f(u) - f(gamma u)| >= 2(f(u) - f(gamma u))^2`, and exact finite Parseval over the 4 distinct modes `{1, p-1, gamma, p-gamma}` (`gamma not in {0, +-1}`) yields
     `E_u[min(mu(u), mu(gamma u))/p] = mean - (1/2) E_u[|f(u) - f(gamma u)|] <= 1/4 - 4(a_1 - a_3)^2 + 4/p < 0.217556`.
   - **2-Triangle Wiener Banach Algebra Discrepancy:** The carry/borrow indicator is `h(u, w) = 1_S(u, gamma u) g_1(u, w) + (1 - 1_S(u, gamma u)) g_1(gamma u, w)`, where `S = {(a, b) : mu(a) <= mu(b)}` is a union of 4 triangles (`||1_S||_A <= 4 W_tri_ub`) and `||g_1||_A <= 2 W_tri_ub`. By Wiener restriction `||1_S(u, gamma u)||_A <= ||1_S||_A` and the Wiener Banach algebra inequality `||F * G||_A <= ||F||_A ||G||_A`, `||h||_A <= (1 + 8 W_tri_ub)(2 W_tri_ub) < 2.6e10`, so Lemma W3-A (`N_max = 4`) gives discrepancy `<= (4 p / (r(p-1))) ||h||_A < 2^-219 < 2^-85 = p_dft_2tri`.

**Explicit Billing of Unchecked 5w `efold` (`v01, Q23, Ip1/Ip3, L_m`) and Single-Borrow `Q01_neg` (`p_efold_oct_def <= 2.1421e-08`):** Unchanged conservative billing: `delta_zero_batch = 26 * S_MAX / R <= 2.4017e-37`, and `p_efold_oct_def = 12*eps/(p-1) + 80*eps/(r-1) <= 2.1421e-08` per side (`2 * p_efold_oct_def = 4.2841e-08 > 156*eps / E_good_cond_lb`) directly inside Chen-Stein `p_pair_lb`.

## 4. Guard Exclusion, Thickened-Box Domination, and Stage-2 `+/-20` Matching (`L0_TAG = 8`, `GUARD0 = 21`)

With Lemma 1's tightened `[-10,+10]/[-6,+6]/[-6,+6]` envelope and `G = (21, 13, 13)` (`L0_TAG_BITS = 8` on bits `[28:21]` via `tst x17, #0x1FE00000` at all 128 sites in `home_a_p256.s` and 134 sites in `home_b_p256.s`, `GUARD0_BITS = 21` via `ubfx x17, x17, #0, #21` at all 8 sites in `home_b_p256.s`) on `H_ROWS x H_COLS = 2^38 x 2^35`, `S_guard` excludes `20` mod `2^21`, `12` mod `2^13`, and `12` mod `2^13`, cutting `eta_guard <= 0.002939228` (`delta_bad_f <= 6.4613e-63`) with zero hot cost. Every `home_block_p256` Stage-2 comparison checks `(w1_a - w1_b + 20) mod 2^21 <= 40` (`add x17,x17,#20; cmp x17,#40`), giving zero false negatives on good collisions.

## 5. Survival, Flush Convolution, Probing, and Capacity Tails (`lemmas.md`)

1. **Chen-Stein Stopping (`lemmas.md` Lemma L2):** `N_G = 2^60` (`G_ROWS = 2^25`, `K_COH = 8,192`, `N_POOLS = 4,096`), `G_GRP = 225,000`, `SEGS_PER_GRP = 15,360,000`, `L_SEG = B_Y = 2^24`, `M_X = 8` certify `mu_g >= 9.849550421` and `p_no_coll_full <= 5.2771e-05`. All 126 provenance bits pack cleanly into `w2[62:0]` (`r_src` 25b | `seg_lo` 38b) and `w3[62:0]` (`c_src` 35b | `u` 24b | `seg_hi` 4b) with `w3[63] = 1` (`225,000 * 15,360,000 = 3,456,000,000,000 < 2^42`).
2. **Abel-Summation `L_LAG = 47` Flush Convolution (`lemmas.md` Lemma L3):** `dt_sub = 480,000` segments/sub-group (`alpha_bad_rows = 1/48`, `theta_d0 = 1/64`) certifies `mu_fl_1 >= 14758.284042`, `mu_fl_2 >= 658.213269`, `delta_flush_1leaf <= 2.0657e-07`, `max_flush_prob_g <= 4.0794e-06`, and `E_factor <= 0.282591723`.
3. **Lemma 4B Forward Probing (`PROBE_CAP = 42`) & Capacity Tails (`lemmas.md` Lemma L4):** Across `268` dyadic scales (`load_slot_asymp <= 0.394055 < 1/2`), `delta_probe_fixed <= 1.3634e-08`, `delta_cand_fixed <= 1.1151e-07` (`CAND_CAP = 2^44`), `delta_req_fixed <= 8.5335e-08` (`REQ_CAP_NODE = 1.90 EiB`), `delta_res_blk_coll <= 4.2423e-45`, `delta_cap_tot <= 2.0793e-06`.
4. **Global Failure Budget:** Combining Phase 0 (`1.7039e-06`), capacity tails (`2.0793e-06`), rejection (`5.9447e-124`), zero-batch (`2.4017e-37`), and guard concentration (`6.4613e-63`) yields `delta_fail_det <= 3.7832e-06` and `lo_run >= 0.999943445978260`, with `p_gate * lo_run >= 39/100`.
5. **Spitzer-Renewal Probing & Resampling (`lemmas.md` Lemma L5):** Actual-bucket classwise Poissonization and 2-slot Spitzer-Renewal (`PROBE_BLK = 4`) certify `row_home_cold <= 1.1861` insns/inc.

## 6. Distributed Round R1-R4 Resolution (`cand_res_wc = 9,422,588`)

Identical deadlock-free R1-R4 protocol over `route_p256.s` 1-packet FIFOs (`res_1endpt_wc = 3,510,417`, `res_final_verify_wc = 2,401,754`, `rcb_dbl_wc = 2,086`, `rcb_add_wc = 2,388`), decoding 25-bit `r_src`, 42-bit `seg_idx`, 35-bit `c_src`, and 24-bit `u`, matching `+/-20` mod `2^21` with 8-bit `L0_TAG` in Round R2, and verifying `Q = [x]P` in Round R4 via complete RCB-2016 arithmetic.

## 7. Certified Pure-`Fraction` Cost Ledger (`ledger.py`)

Every row is parsed verbatim from the 16 assembled `.s` units (`40,031` instructions, `160,124 B .text`) and evaluated in exact `fractions.Fraction` arithmetic:

| Ledger Row | Instructions per X-Incidence (ceil) | Share of `E_run` |
|---|---:|---:|
| `leaf_hot` (`fwd = 45.7963`, `bwd = 342.2917`, `perY = 4.1900`) | `<= 392.2780` | `93.060%` |
| `xport_hot` (`btx_512 = 769`, `r1 = 2836`, `hb = 2330` over 512 recs) | `<= 26.6524` | `6.323%` |
| `home_cold` (Spitzer-Renewal probe + Stage-1/2 + `CAND_BUF` writes) | `<= 1.1861` | `0.282%` |
| `phase0` (unconditional 2-stage 4-collision Octad mining + Sidon filter) | `<= 0.7085` | `0.169%` |
| `zero_init` (full contiguous `zero_zva_2048` across `N_H` + `N_G`) | `<= 0.5652` | `0.135%` |
| `cap_tail` (`delta_fail_det * W_opened_wc`) | `<= 0.0879` | `0.021%` |
| `tbl_build` (66 rescaled Toom-6 sub-tables + 7 kept 5w tables on `N_G = 2^60`) | `<= 0.0490` | `0.012%` |
| `sync_res` (group barriers + seed broadcast + R1-R4 resolution + extract) | `<= 0.0064` | `0.002%` |
| `grp_drain` (final partial-buffer drain) | `<= 0.0001` | `0.001%` |
| **Total Effective Work per X-Incidence (`E_run / E_inc_open`)** | **`<= 421.533130`** | **`100.000%`** |

Multiplying `E_run` (`<= 2^135.548534` instructions, `<= 2^125.582750` units) by `p_gate <= 0.390022057315909` and adding the 256-instruction startup gate budget yields:

- **Primary Certified Bound (`+ls64`):** `124.224377015362686` (`62112188507681343/500000000000000`)
- **Exact `no-LS64` Sensitivity (ARMv8.0-A scalar):** `124.522010253422627` (`+96.59` insts/inc)
- **Exact `256B-ZVA` Sensitivity:** `124.237852441122924` (`+3.96` insts/inc)
- **Exact `sw8-13st` Sensitivity:** `124.549369224553474` (`+106.51` insts/inc)
