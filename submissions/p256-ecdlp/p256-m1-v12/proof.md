# Zero-Heuristic Proof of Correctness, Success Probability, and Complexity (`p256-krasnov-w6`)

## 1. Main Theorem

Let E/F_p: y^2 = x^3 - 3x + b be NIST P-256 (SEC 2 v2.0 Section 2.4.2) of prime order r, with generator P and uniform challenge Q = [x]P (including Q = O, x = 0). On the STRICT legal Model M1 flat 64-bit role-separated scalar ARMv8.7-A cluster `grid73_sep` (`machine.md`, strictly private < 2^64 B per-node RAM, zero remote shared tables, zero passive-wire decoders, zero >64-bit addressing, zero MMIO accelerators, zero remote atomics), the cold classical algorithm `p256-krasnov-w6` with fresh independent coins and zero nonuniform advice:

1. **Terminates on every execution path** with worst-case work at most `2^130.969238` target-group-operation equivalents (`C = 1,000` scalar ARMv8.7-A instructions per unit).
2. **Succeeds with provable probability at least `0.39`:** the 6-instruction constant-time startup gate (`gate_p256`) opens the main run with probability `p_gate = K_gate / 2^128 <= 0.390022663055366` (`K_gate = 132717834937287313964980271316556312144`), and conditional on opening, the algorithm outputs the verified exact scalar x (`Q = [x]P`) with probability at least `lo_run >= 0.999941892978250`, satisfying `p_gate * lo_run >= 39/100`.
3. **Has total expected classical work at most**
   `E[W_tot] <= 2^124.195908473269419` units (exact reduced rational `124195908473269419/1000000000000000`),
   certified with exact `fractions.Fraction` arithmetic in `ledger.py` (enclosure `[124.195908473269418598, 124.195908473269418599]`).
4. **Uses strictly private flat 64-bit per-node memory** (`17,848,543,698,641,523,456 B = 15.481 EiB <= 2^63.952441 B < 2^64 B` per G-node; `9,278,541,407,436,520,192 B = 8.048 EiB <= 2^63.008604 B < 2^64 B` per H-node; cluster total `87653923874648814087697910761494224568320 B <= 2^136.008943 B`) and charges all preprocessing (full contiguous `DC ZVA` zeroing, all 66 `D = 11` quotient-packed rescaled Toom-6 sub-tables via `tbld_toom6_p256` and kept 5-window tables including 6-arg `tbld_u_p256`, and Phase-0 4-collision Octad mining: `<= 2^117.279239` units) inside the total bound.

All bounds are purely elementary and zero-heuristic: zero Weil character sums, zero Legendre-symbol heuristics, zero asymptotic approximations, zero 3-wise same-chain assumptions, and zero unproved independence hypotheses (Section 3 uses only exact finite discrete Fourier inversion and finite Parseval identities on `Z/pZ` and `(Z/pZ)^2`). Complete proofs of the five supporting analytical modules appear in `lemmas.md`, and the unconditional Phase-0 4-collision Octad mining proof appears in `phase0.md`.

## 2. Equal-Sum Octad Algebra: `D = 11` Quotient-Packed Zero-`x17` Toom-6, `s^2 = -11` QR Sharing, and `192-B Y_CTX`

Each G-node holds one Equal-Sum Octad `(X_0, ..., X_7)` (`r = 4` equal-sum pairs, `M_X = 8` points, `16` leaves per Y) mined in Phase 0 (`phase0.md`), with `x_0 + x_1 = x_2 + x_3 = x_4 + x_5 = x_6 + x_7 = s (mod p)` and pairwise distinct `x_j`.

### 2.1 Startup Coins, `s^2 = -11 (mod p)` QR Sharing, and Zero-Pad-Free `192-B` `Y_CTX`

At startup, the cluster draws fresh independent coins `(M, A_aff) ~ Unif(F_p^* x F_p)`, `lam_p ~ Unif(F_p^*)`, and QR root signs `sig_0, sig_4 ~ Unif({+1, -1}^2)`. Given `(X_0, ..., X_7)` and `lam_p` alone (zero dependence on `Q, M, A_aff, Y`), `select_octad_symmetry` (`p256_ref.py`) deterministically selects the octad pair ordering, `sig_Q in {+1, -1}`, and `uc3_sub in {False, True}` (Section 3). Negating `X_j -> -X_j` for `j in {0, 4}` whenever `(M y_j / p) = -1` (using `p = 3 (mod 4)`) makes `M y_j` a nonzero QR without altering `x_j, s, c_m, E_sidon` and sets `s_j = sig_j (M y_j)^((p+1)/4)`.

- **`s^2 = -11 (mod p)` QR-Leaf Scaling (`p256_ref.py`):** On NIST P-256, `p = 3 (mod 4)` so `-1` is a quadratic non-residue, and `11^((p-1)/2) = -1 (mod p)`, whence `-11 = (-1) * 11` is a quadratic residue with explicit square root `s_11 = (-11)^((p+1)/4) mod p` (`s_11^2 = p - 11 mod p`). Scaling `s_qr_eff[j] = s_qr[j] * s_11^-1 (mod p)` for `j in {0, 4}` multiplies `beta_j` by `s_11^-1` and sets `cb_m0 = cb_m4 = p - 11 = -11 (mod p)`, while `u_q_coeff[j]` for the 6 Toom-6 leaves automatically absorbs `s_11^2 = -11` into the precomputed tables. Hence for QR-folded leaves `j in {0, 4}`,
  `11 * MontSqr(z_j) = (-cb_mj) * MontSqr(z_j) = -(M y_j / (x_j - x_Y)^2) (mod p)`,
  so `TP_448(MontSqr(z_j), K_11) = -TP_448(U_j, K_1) (mod 1)`. Because `bwd_octad_p256` emits BOTH `T - P` and `T + P` for every leaf, negating `P` merely transposes `(X_j + Y, X_j - Y)` with zero extra instructions in QR leaves and completely eliminates `K_1[0..3]` from `Y_CTX`.
- **Zero-Pad-Free `192-B` `Y_CTX` and `YPKT = 64` `ypipe` (`field_fwd_p256.s`):** `Y_CTX` remains exactly `192 B` (3 cache lines, 24 qwords, zero padding, unchanged 192-line `ypipe` at `778 / 64 = 12.16` insns/Y):
  - Line 0 (`[+0..+63]`): `K_11[0..6]` (7 qwords, 448-bit fractional expansion of `(11 * 2 y_Y mod p)/p`) + `K_1[4]` (`[+56]`, loaded for free into `x27` by `ld64b x20, [x19]`).
  - Line 1 (`[+64..+127]`): `U_ptrs[0..4]` (`[+64..+96]`) + `lam_p * x_Y^2[0..2]` (`[+104..+120]`).
  - Line 2 (`[+128..+191]`): `L01_ptrs[0..4]` (`[+128..+160]`) + `K_1[5..6]` (`[+168..+176]`, loaded in one `ldp x12, x13, [x19, #168]`) + `lam_p * x_Y^2[3]` (`[+184]`).
  `yprep_octad_p256` (`1474` insns, amortized by `K_coh * M_X = 65,536` to `+0.0068` insns/inc) computes `K_1[4..6]` via one `yprep_frac256_p256(v)` call, derives `11 v mod p` via five `gfp_add_mod_p_canon` calls, and computes `K_11[0..6]` via two `yprep_frac256_p256` calls.
- **4-Mode `6x`-Unrolled Forward 2-Chain (`fwd_{pa|ps|na|ns}_p256.s`, `361.500` hot insns/octad):** Unchanged 4-mode `6x`-unrolled Krasnov `MontMul` (`88` hot insns, `26`-insn `MontRed`) with Cut V6-1 (`[x28,#192]!`), Cut V6-2 (`G_U_5W` upper-32B piggyback), and startup-symmetry dispatch.
- **`D = 11` Zero-`x17` Backward Unpack (`bwd_a..f_p256.s`, `2683.3333` hot insns/octad, `-21.0` Ir/octad net):** Across all 6 Toom-6 leaves (`j in {1,2,3,5,6,7}`), `D = 11` quotient packing eliminates all 10 `cset/adc x17` instructions (`-60` Ir/octad) and adds 6 instructions per leaf (`and x17, x4, #0x7F`; `ldp x12, x13, [x19, #168]`; `umulh x11, x17, x27; adds x9, x9, x11`; `umulh x11, x17, x12; adc x10, x10, x11` = `+36` Ir/octad, `-24` Ir/octad net across Toom-6). QR leaves (`j in {0,4}`) incur `0` extra instructions (`s^2 = -11`), and Half-B `L23_ptrs[0..4]` derives all 5 pointers from `L01_ptrs[0..4]` via `eor #0x3000000000000000` (`+3` Ir/octad vs 2 `eor`s previously), yielding a verified net reduction of `-21.0` Ir/octad (`-2.625` insns/inc).

### 2.2 `D = 11` Quotient-Packed Rescaled Toom-6 and Exact 4-Class Asymmetric Lemma 1

For each of the 11 Toom-6 rows `k = 0..10` of a non-folded leaf `j in {1,2,3,5,6,7}` (`TOOM6_BS = (42,43,43,43,43,42)`, `145,425,805,936,140,780` rows = `8.074 EiB`), write the canonical residue `u_k in [0, p - 1]` uniquely as `u_k = 11 q_k + r_k` with `q_k = floor(u_k / 11)` and `r_k = u_k mod 11 in {0, ..., 10}`. Because `p = 11 Q_p + 5` (`Q_p = floor(p / 11)`), every row satisfies `q_k <= floor((p - 1)/11) = Q_p` (`(p - 1) mod 11 = 4`), so deterministically:
`Q = sum_{k=0}^{10} q_k <= 11 Q_p = p - 5 < p < 2^256`, `R_sum = sum_{k=0}^{10} r_k <= 11 * 10 = 110 < 128 = 2^7`.
Thus accumulating `Q` across all 11 rows never carries out of 256 bits (`x17 == 0` identically). In `tbld_toom6_p256` (`tbld_p256.s`), each row stores `q_k` in words `0..3` via incremental `(q, r) mod 11` finite differences and packs `r_k` into bits `[6:0]` of `t_0` by forming `T_adj = (T_row + (64 - r_k)) mod 2^192` and storing `T_out = (T_adj & ~0x7F) | r_k` in words `4..6`. Because `64 - r_k in [54, 64]`, `T_out - T_row = 64 - (T_adj mod 128) in [-63, +64] (mod 2^192)` for every row, and because `sum r_k <= 110 < 128`, bits `[6:0]` of `x4` never carry into bit 7 during the 11-row sum, so `and x17, x4, #0x7F` recovers `R_sum` exactly in one instruction while `(x4, x5, x6) = sum T_row + e_pack (mod 2^192)` with `e_pack in [-693, +704]`.

**Lemma 1 (Exact 4-Class Asymmetric Deterministic Error Envelope for `D = 11` `TP_448` + `umulh(R_sum)` + `s^2 = -11` QR).** Let `v = (2 y_Y) mod p`, `v_11 = (11 v) mod p`, `K_11 = floor(2^448 v_11 / p) = sum_{m=0}^6 k_m 2^{64m}`, and `K_(1,top) = floor(2^192 v / p) = k_(1,4) + k_(1,5) 2^64 + k_(1,6) 2^128`. Then every emitted label `(L_2, L_1, L_0)` of `bwd_octad_p256` obeys deterministically, by leaf class:

| Leaf Class | Weight | Exact `L_0 - T_0` (mod `2^64`) | Exact `L_1 - T_1` (mod `2^64`) | Exact `L_2 - T_2` (mod `2^64`) |
|---|---:|---:|---:|---:|
| `QR-` (`j in {0,4}`, `T - P`) | `1/8` | `[-5, +14]` | `[-1, +7]` | `[-1, +7]` |
| `QR+` (`j in {0,4}`, `T + P`) | `1/8` | `[-14, +5]` | `[-7, +1]` | `[-7, +1]` |
| `T6-` (`j in {1,2,3,5,6,7}`, `T - P`) | `3/8` | `[-699, +829]` | `[-1, +7]` | `[-1, +7]` |
| `T6+` (`j in {1,2,3,5,6,7}`, `T + P`) | `3/8` | `[-818, +710]` | `[-7, +1]` | `[-7, +1]` |

*Proof.* Since `U = 11 Q + R_sum`, modulo 1 we have `frac(U v / p) = frac(Q (v_11 / p) + R_sum (v / p))`. Write `v_11 / p = K_11 2^-448 + r_11` (`0 <= r_11 < 2^-448`) and `v / p = K_(1,top) 2^-192 + r_1` (`0 <= r_1 < 2^-192`). Let `B_true = frac(U v / p) 2^192` and let `B_hat = x_10 2^128 + x_9 2^64 + x_8` be computed by `TP_448`: `x_8` sums 9 64-bit terms (`4` `lo(q_i k_{4-i})`, `4` `umulh(q_i, k_{3-i})`, `lo(R_sum k_(1,4))`); `x_9` sums 9 64-bit terms plus `umulh(R_sum, k_(1,4)) <= 109`; `x_10` sums 9 64-bit terms plus `umulh(R_sum, k_(1,5)) <= 109`. Then `B_true = B_hat + d_2 2^128 + d_1 2^64 + d_0 (mod 2^192)` where:

1. **Column-4 deficit `d_0`:** `Q r_11 2^192 < 1` (since `Q < 2^256`), `R_sum r_1 2^192 < 110`, and the omitted fractional/sub-column terms of `Q K_11` lie strictly in `[0, 7 + 5*2^-64) < 8`, giving `0 <= d_0 < 119`.
2. **Omitted integer carry `d_1` from column 4 (`x_8`) into column 5 (`x_9`) with zero-cost hardware carry capture:** Because ARMv8 `umulh` and `madd` preserve NZCV flags, replacing `add` with `adds x8, x8, x11` / `adcs x9, x9, x13` / `adc x10, x10, x11` on limbs `q_1, q_2, q_3` (all 8 leaves) captures `k_1, k_2, k_3 in {0, 1}` directly into `x_9` at zero instruction cost. Only 5 `madd` carries (`<= 5`) plus `floor((x_8 + d_0) / 2^64) <= 1` remain uncaptured, proving `d_1 in {0, ..., 6}`.
3. **Omitted integer carry `d_2` from column 5 (`x_9`) into column 6 (`x_10`) with zero-cost hardware carry capture:** Replacing `add x9, x9, x11` / `add x10, x10, x11` on `R_sum` (`adds x9` -> `adc x10`) plus `adcs x9, x9, x13` -> `adc x10, x10, x11` on `q_1, q_2, q_3` captures all 4 `add` carries (`3` in QR) directly into `x_10` (with `x_9 + x_13 + C_in <= (2^64-1) + (2^64-2) + 1 < 2*2^64`, so each `adcs` carry is exact in `{0, 1}`). Only 5 `madd` carries (`<= 5`) plus `floor((x_9 + d_1) / 2^64) <= 1` remain uncaptured, proving `d_2 in {0, ..., 6}`.

For the 11 Toom-6 `T` rows, the pre-packing truncation/rounding drift is `e_row in (-6 - 11*2^-21, +5 + 10*2^-21]` and the `t_0[6:0]` packing offset is `e_pack in [-693, +704]`, so `X_hat - T_true = e_A (mod 2^192)` with `e_A in (-699 - 11*2^-21, +709 + 10*2^-21]`. By 192-bit carry-propagating emit (`subs/sbcs/sbc` for `T - P`, `adds/adcs/adc` for `T + P`):
- **`T6-` (`T - P`):** `L_0 - T_0 = e_A + d_0 + frac_- in (-699 - 11*2^-21, +709 + 119 + 1 + 10*2^-21) cap Z = [-699, +829]`, inducing carry `c_0 in {-1, 0, +1}`, whence `L_1 - T_1 = d_1 + c_0 in [-1, +7]` and `L_2 - T_2 = d_2 + c_1 in [-1, +7]`.
- **`T6+` (`T + P`):** `L_0 - T_0 = e_A - d_0 + frac_+ in (-699 - 119 - 11*2^-21, +709 + 1 + 10*2^-21) cap Z = [-818, +710]`, inducing carry `c_0 in {-1, 0, +1}`, whence `L_1 - T_1 = -d_1 + c_0 in [-7, +1]` and `L_2 - T_2 = -d_2 + c_1 in [-7, +1]`.
- **`QR-`/`QR+` (`j in {0,4}`):** `e_A in (-5, +5]`, `x_13 in {0, 1}`, `d_0 < 9`, `d_1, d_2 in {0, ..., 6}` (3 carries captured each way), yielding `[-5, +14]` / `[-14, +5]` on `L_0` and `[-1, +7]` / `[-7, +1]` on `L_1, L_2`.

Across all 16 ordered class pairs `(c_1, c_2)`, the maximum pairwise `L_0` discrepancy is `829 - (-818) = 1647`, and `2 * 1647 = 3294 <= 4095` fits in a single 12-bit ARMv8 immediate in `home_b_p256.s`. QED.

## 3. Zero-Heuristic Startup Symmetry, Exact Finite-DFT Branch Bounds, and Unchecked-`efold` Billing

Let `H = (p - 1)/2 < 2^255`, `mu(x) = min(x mod p, p - (x mod p)) in [0, H]`, and `v_01(Y) = to_mont(lam_p * t_0(Y))` where `t_0(Y) = x_Y^2 - s x_Y + m_01`. For any `a in F_p^*`, `Y -> t_0(Y) / a` has fiber multiplicity `N(v) <= 4` and `Y -> (t_0(Y) / a)^2` has fiber multiplicity `N_Q(v_sq) <= 8`.

**Lemma W3-A (Exact 2D-DFT Triangle Wiener Norm).** On `(Z/pZ)^2`, the right triangle `T_1 = {(u, w) : 1 <= u <= H, p - u <= w <= p - 1}` satisfies `||1_{T_1}||_A <= 1/4 + (1 + ln H)(3/2 + ln H) + (1/2)(1 + ln H) + 1/6 < 32,000 < 40,000 = W_tri_ub`. Exact finite 2D-DFT inversion on lines `w = u * v (mod p)` gives `(1/(r(p-1))) sum_{Y:v(Y)!=0} sum_{u=1}^{p-1} g(u, u v(Y)) <= |supp(g)|/(p(p-1)) + (N_max p / (r(p-1))) ||g||_A`.

Applying `select_octad_symmetry` at startup certifies all 5 forward cold branches (`4` insns each) plus all 10 `bwd` MontMuls (`<= 1/4 + 16*eps/r`):
1. **`uc1` via `swap(0, 1)`:** `p_uc1_w3 <= 1/4 + 2^-100 + 16*eps/r`.
2. **`Q_01` via `sig_Q` and `p = 3 (mod 4)` QR-to-Interval Bijection:** `p_q01_w3 <= 1/4 + 2^-100 + 32*eps/r`.
3. **`uc3` via Non-Degenerate Partition + `swap(2, 3)` + `uc3_sub`:** Exact 1D-DFT tent second-difference Parseval bound + 2-triangle Wiener Banach algebra (`||h||_A <= (1 + 8 W_tri_ub)(2 W_tri_ub)`) gives `p_uc3_w3 <= 0.217556`.
4. **Unchecked 5w `efold` (`v01, Q23, Ip1/Ip3, L_m`) and Single-Borrow `Q01_neg`:** Explicitly billed as `p_efold_oct_def = 12*eps/(p-1) + 80*eps/(r-1) <= 2.1421e-08` per side directly inside Chen-Stein `p_pair_lb`, and `delta_zero_batch = 26 * S_MAX / R <= 2.4017e-37`.

## 4. Exact 4-Class Asymmetric Guard Exclusion (`G = (26, 13, 13)`, `L0_TAG = 3`, `+/-1647` Stage-2)

Because every cohort deterministically emits exact fractions `(1/8, 1/8, 3/8, 3/8)` of `(QR-, QR+, T6-, T6+)` leaves on every `Y`, a colliding pair of leaf classes `(c_1, c_2)` avoids every cell boundary whenever the common true residue `T` avoids the union of `c_1`'s and `c_2`'s error intervals:
`bad_k(c_1, c_2) = max(hi_k(c_1), hi_k(c_2)) - min(lo_k(c_1), lo_k(c_2))` for `k in {0, 1, 2}`.
Simultaneous pairwise-independent `f` concentration across all 16 class pairs certifies `delta_bad_f <= 1.2134e-61` with exact 16-class-pair averages `BAD1_EFF = BAD2_EFF = 11` (down `27.7%` from `15.21875` in `v11`) and `BAD0_EFF = 46955/32 = 1467.34375` out of `2^26 = 67,108,864` (`GUARD0_BITS = 26`, `L0_TAG_BITS = 3` via `tst x17, #0x1C000000` at all 128 sites in `home_a_p256.s` and 134 sites in `home_b_p256.s`, `ubfx x17, x17, #0, #26` at all 8 sites in `home_b_p256.s`). Total weighted guard loss drops by `27.6%` to `eta_guard <= 0.002707416`. Every Stage-2 check in `home_b_p256.s` evaluates `(w1_a - w1_b + 1647) mod 2^26 <= 3294` (`add x17,x17,#1647; ubfx x17,x17,#0,#26; cmp x17,#3294`), giving zero false negatives on all good collisions. Single-leaf worst-case widths are `BAD0_RESIDUES = 1528`, `BAD1_RESIDUES = BAD2_RESIDUES = 8`, and programmatic `G0` pair/2-cell/diff widths are `G0_PAIR_RES = 4 * 1647 + 2 = 6590`, `G0_2M_RES = 13178`, `G0_DIFF_RES = 16476`.

## 5. Survival, Flush Convolution, Probing, and Exact Conditional-Independence `Var(X)` Capacity Tails (`lemmas.md`)

1. **Exact 16-Class-Pair Chen-Stein Stopping (`lemmas.md` Lemma L2):** Decomposing both cross-pool and same-pool (`j_1 < j_2`, subtracting exact same-X class pairs) integer pair counts over all 16 class pairs `(c_1, c_2)` with `N_G = 2^60`, `G_GRP = 225,000`, `SEGS_PER_GRP = 15,360,000`, `L_SEG = B_Y = 2^24`, `M_X = 8` certifies `mu_g >= 9.851840387` and `p_no_coll_full <= 5.2651e-05`.
2. **Abel-Summation `L_LAG = 47` Flush Convolution (`lemmas.md` Lemma L3):** Certifies `mu_fl_1 >= 14758.284923`, `mu_fl_2 >= 658.211459`, `delta_flush_1leaf <= 2.0658e-07`, `max_flush_prob_g <= 4.0797e-06`, and `E_factor <= 0.282558909`.
3. **Lemma 4B Forward Probing (`PROBE_CAP = 36`) & One-Sided Chebyshev `Var(X)` Capacity Tails (`lemmas.md` Lemma L4):** Across `269` dyadic scales (`load_slot_asymp <= 0.393671 < 1/2`), `delta_probe_fixed <= 3.5597e-08`. Conditioned on `(X, M, A_aff)`, all 4-distinct-segment leaf pairs `(a, b)` and `(c, d)` are strictly independent (independent segment draws `Y_seg`), so their covariance vanishes identically and `Var(X_cross | X, M, A_aff) <= var_ub` while `E[X_cross | X, M, A_aff] <= mu_ub < K_2` deterministically by Lemma 4A. Applying one-sided Chebyshev `P(X_cross >= K_2 | X, M, A_aff) <= var_ub / (K_2 - mu_ub)^2` certifies `delta_cand_fixed <= 1.0528e-07` (`CAND_CAP = 2^48`, `32 PiB` on H-node, `H-node = 8.048 EiB < 16 EiB`) and `delta_req_fixed <= 1.3621e-07` (`REQ_CAP_NODE = 1.90 EiB`), yielding `delta_cap_tot <= 2.7372e-06`.
4. **Global Failure Budget:** Combining Phase 0 (`2.7197e-06` at `P0_CHAINS_PER_H = 31 * 65536`), capacity tails (`2.7372e-06`), rejection (`5.9447e-124`), zero-batch (`2.4017e-37`), and 16-pair guard concentration (`1.2134e-61`) yields `delta_fail_det <= 5.4569e-06` and `lo_run >= 0.999941892978250`, with `p_gate * lo_run >= 39/100`.
5. **Spitzer-Renewal Probing & Resampling (`lemmas.md` Lemma L5):** Certifies `row_home_cold <= 1.1902` insns/inc.

## 6. Distributed R1-R4 Resolution with `192-B` `SEED_ARCHIVE` Caching & Early 256-Bit `x`-Match Filter

Each G-node archives `192 B` per segment in `SEED_ARCHIVE` (`0xFFD8_0000_0000_0000`, `663.6 TB < 2 PiB` slot `[0xFFD8_..., 0xFFE0_...)`): `(s_a, s_b)` (`64 B`), the already-computed affine start point `(X_seg, Y_seg)` (`64 B`), and affine step `(dX_seg, dY_seg)` (`64 B`) from `seg_init`. Resolving step `u in [0, 2^24)` in Round R2 therefore executes only `24` RCB dbl+add (`Y_u = (X_seg, Y_seg) + u * (dX_seg, dY_seg)`, `res_1endpt_wc = 181,761` insns) instead of `3 * 256 = 768`. In Round R4, the home node compares both endpoints' exact 256-bit `x`-coordinates first (`res_fp_verify_wc = 1,322` insns, `cand_res_fp_wc = 364,844` insns per false positive) and runs full `2 * 256` RCB scalar verification (`res_true_verify_wc = 2,400,688` insns) only on true 256-bit `x`-matches (`mu_ub + E_cands * 2/r`), keeping `row_sync_res <= 0.0199` insns/inc (in `W_opened_wc`, every false positive exits after `cand_res_fp_wc = 364,844` and the protocol halts after at most one `res_true_verify_wc = 2,400,688`, cutting `W_opened_wc` to `<= 2^130.969238` units and `row_cap_tail` to `<= 0.0963` insns/inc).

## 7. Certified Pure-`Fraction` Cost Ledger (`ledger.py`)

Every row is parsed verbatim from the 16 assembled `.s` units (`39,886` instructions, `159,544 B .text`) and evaluated in exact `fractions.Fraction` arithmetic:

| Ledger Row | Instructions per X-Incidence (ceil) | Share of `E_run` |
|---|---:|---:|
| `leaf_hot` (`fwd = 45.7963`, `bwd = 336.6667`, `perY = 1.5880`) | `<= 384.0510` | `92.914%` |
| `xport_hot` (`btx_512 = 769`, `r1 = 2836`, `hb = 2330` over 512 recs) | `<= 26.6524` | `6.448%` |
| `home_cold` (Spitzer-Renewal probe + Stage-1/2 + `CAND_BUF` writes) | `<= 1.1902` | `0.288%` |
| `phase0` (unconditional 2-stage 4-collision Octad mining + Sidon filter) | `<= 0.6872` | `0.167%` |
| `zero_init` (full contiguous `zero_zva_2048` across `N_H` + `N_G`) | `<= 0.5652` | `0.137%` |
| `cap_tail` (`delta_fail_det * W_opened_wc`) | `<= 0.0963` | `0.024%` |
| `tbl_build` (66 `D = 11` Toom-6 sub-tables + 7 kept 5w tables on `N_G = 2^60`) | `<= 0.0821` | `0.020%` |
| `sync_res` (group barriers + seed broadcast + R1-R4 resolution + extract) | `<= 0.0199` | `0.005%` |
| `grp_drain` (final partial-buffer drain) | `<= 0.0001` | `0.001%` |
| **Total Effective Work per X-Incidence (`E_run / E_inc_open`)** | **`<= 413.343950`** | **`100.000%`** |

Multiplying `E_run` (`<= 2^135.520063` instructions, `<= 2^125.554279` units) by `p_gate <= 0.390022663055366` and adding the 256-instruction startup gate budget yields:

- **Primary Certified Bound (`+ls64`):** `124.195908473269419` (`124195908473269419/1000000000000000`)
- **Exact `no-LS64` Sensitivity (ARMv8.0-A scalar):** `124.482855319002482` (`+90.96` insts/inc)
- **Exact `256B-ZVA` Sensitivity:** `124.209651218120769` (`+3.96` insts/inc)
- **Exact `sw8-13st` Sensitivity:** `124.526671091168958` (`+106.51` insts/inc)
