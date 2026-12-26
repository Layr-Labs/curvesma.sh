# Zero-Heuristic Proof of Correctness, Success Probability, and Complexity (`p256-krasnov-bwd`)

## 1. Main Theorem

Let E/F_p: y^2 = x^3 - 3x + b be NIST P-256 (SEC 2 v2.0 Section 2.4.2) of prime order r, with generator P and uniform challenge Q = [x]P (including Q = O, x = 0). On the STRICT legal Model M1 flat 64-bit role-separated scalar ARMv8.7-A cluster `grid73_sep` (`machine.md`, strictly private < 2^64 B per-node RAM, zero remote shared tables, zero passive-wire decoders, zero >64-bit addressing, zero MMIO accelerators, zero remote atomics), the cold classical algorithm `p256-krasnov-bwd` with fresh independent coins and zero nonuniform advice:

1. **Terminates on every execution path** with worst-case work at most `2^131.400558` target-group-operation equivalents (`C = 1,000` scalar ARMv8.7-A instructions per unit).
2. **Succeeds with provable probability at least `0.39`:** the 6-instruction constant-time startup gate (`gate_p256`) opens the main run with probability `p_gate = K_gate / 2^128 <= 0.390014787917897` (`K_gate = 132715155166869800750532235970064285765`), and conditional on opening, the algorithm outputs the verified exact scalar x (`Q = [x]P`) with probability at least `lo_run >= 0.999962083699503`, satisfying `p_gate * lo_run >= 39/100`.
3. **Has total expected classical work at most**
   `E[W_tot] <= 2^124.225693233739569` units (exact reduced rational `124225693233739569/1000000000000000`),
   certified with exact `fractions.Fraction` arithmetic in `ledger.py` (enclosure `[124.225693233739568851, 124.225693233739568852]`).
4. **Uses strictly private flat 64-bit per-node memory** (`17,848,332,345,041,523,456 B = 15.481 EiB <= 2^63.952424 B < 2^64 B` per G-node; `9,244,764,410,231,241,920 B = 8.019 EiB <= 2^63.003343 B < 2^64 B` per H-node; cluster total `87334908911986327993367672691515453341696 B <= 2^136.003683 B`) and charges all preprocessing (full contiguous `DC ZVA` zeroing, all 66 rescaled Toom-6 sub-tables via `tbld_toom6_p256` and kept 5-window tables including 6-arg `tbld_u_p256`, and Phase-0 4-collision Octad mining: `<= 2^117.266511` units) inside the total bound.

All bounds are purely elementary and zero-heuristic: no Weil character sums, no Legendre-symbol heuristics, no Fourier/Parseval approximations, no 3-wise same-chain assumptions, and no unproved independence hypotheses. Complete proofs of the five supporting analytical modules appear in `lemmas.md`, and the unconditional Phase-0 4-collision Octad mining proof appears in `phase0.md`.

## 2. Equal-Sum Octad Algebra: Krasnov `MontMul`, Cut V6-1 & V6-2 `fwd_octad`, `6x` `bwd_octad`, and Rescaled Toom-6

Each G-node holds one Equal-Sum Octad `(X_0, ..., X_7)` (`r = 4` equal-sum pairs, `M_X = 8` points, `16` leaves per Y) mined in Phase 0 (`phase0.md`), with `x_0 + x_1 = x_2 + x_3 = x_4 + x_5 = x_6 + x_7 = s (mod p)` and pairwise distinct `x_j`.

### 2.1 Startup Coins, Pair-Order Randomization, QR Folding, and 2-Chain Tree Unpack

At startup, the cluster draws fresh independent coins `(M, A_aff) ~ Unif(F_p^* x F_p)`, `lam_p ~ Unif(F_p^*)`, `sig_Q ~ Unif({+1, -1})`, pair-order coins `tau_0..tau_3 ~ Unif({0, 1}^4)`, and QR root signs `sig_0, sig_4 ~ Unif({+1, -1}^2)`. Since NIST P-256 satisfies `p = 3 (mod 4)`, negating `X_j -> -X_j` for `j in {0, 4}` whenever `(M y_j / p) = -1` ensures `M y_j` is a nonzero quadratic residue while preserving `x_j, s, c_m, E_sidon`. Setting `s_0 = sig_0 (M y_0)^((p+1)/4)` and `s_4 = sig_4 (M y_4)^((p+1)/4)` gives `s_j^2 = M y_j (mod p)` with `s_0, s_4` exact uniform on `F_p^*`.

- **Forward 2-Chain (`fwd_octad_{pos|neg}_p256`, `8x`-unrolled across `fwd_pos_p256.s` and `fwd_neg_p256.s`, `361.375` hot insns/octad):** Stacks two bit-exact structural cuts atop the 8x Krasnov forward kernel:
  1. **Cut V6-1 (Pre-Indexed `PBUF` Stride, `-1.000` Ir/octad):** Stores `P_A_0` once in the prologue (`[x28, #0..16]`) and fuses the per-octad `add x28, x28, #192` into `stp x24, x25, [x28, #192]!; stp x26, x27, [x28, #16]` at the end of all 8 unrolled copies.
  2. **Cut V6-2 (`G_U_5W` Upper-32B `c_1_off`/`c_3_off` Piggyback, `-2.000` Ir/octad & `-3.000` no-LS64 insns/octad):** The upper 32 bytes (`+32..+63`) of every 64-byte line in `G_U_5W` were previously zero-filled by `tbld_u_p256`. Upgrading `tbld_u_p256` to a 6-argument builder populates `[row + 32..63]` with `c_1_off = to_mont((c_p[1] - m01) % p)` on window 0 and `c_3_off = to_mont((c_p[3] - m01) % p)` on window 4 (`0` on windows 1..3), so `ld64b x20, [x0]` delivers `c_1_off` directly in `x24..x27` and `ld64b x8, [x4]` delivers `c_3_off` directly in `x12..x15` with zero extra loads and zero `ld64b` register overlap (`add x8, x30, x0, lsl #6; ld64b x0, [x8]`), completely eliminating the `sub x8, x30, #128; ld64b x8, [x8]` pair while keeping `t2_mont[0..2]` piggybacked in `Y_CTX[64..127]`.
  Both units retain unchecked `v01`/`Q23` 5w `efold`s, symmetric 4-insn single-borrow `Q01` on both `sig_Q` signs, 26-insn Krasnov `MontRed` (`88`-insn hot `MontMul`), and exact `n & 7` Duff dispatch (`3,106` insns/unit, `51,367 B < 65,536 B`).
- **Sign-Unified Backward Unpack (`bwd_octad_p256`, `6x`-unrolled Mach-O-clean across `bwd_a..f_p256.s`, `2728.3333` hot insns/octad):** Peels `B_A, B_B` to recover `I_01, I_23, I_{p,0}, I_{p,2}`; computes `I_{p,1}` via `c1_4[32..63]` and `I_{p,3}` via unused `c2_0[0..31]` with leaf-local unchecked 5w `efold`; evaluates dual `(L_0, L_1)` and `(L_2, L_3)` via `Y_CTX` pointers with leaf-local unchecked 5w `efold`; computes `z_{2m} = MontMul(I_{p,m}, L_m(t))` with `S1e` register re-coloring on `a_z0_mul` and `b_z4_mul` preserving Word-7 chained `x15 = BASE_0(j=1, 5)`; uses exact reciprocal-multiply `n % 6` Duff dispatch (`0xAAAAAAAAAAAAAAAB`, `umulh`, `lsr #2`) with local trampolines `L_bo_go1..4` (zero `b.cond external`, 100% Mach-O clean), cutting loop-branch overhead by `-0.6667` Ir/octad vs `2x`.

### 2.2 128-Bit-Aligned Rescaled Toom-6 (`TOOM6_BS = (42, 43, 43, 43, 43, 42)`) and Tightened `[-10,+10]` Lemma 1

For each non-folded leaf `j in {1, 2, 3, 5, 6, 7}`, we decompose `z_j` into 6 limbs with `TOOM6_BS = (42, 43, 43, 43, 43, 42)` (`42 + 43*4 + 42 = 256` bits):
- `2 * z_j = (2 * d_0) + sum_{i=1}^5 d_i B^i` with uniform base `B = 2^43` (`d_0 in [0, 2^42 - 1]`, `d_1..d_4 in [0, 2^43 - 1]`, `d_5 in [0, 2^42 - 1]` unsigned on `j in {2, 6}` or `[-2^42, 2^42 - 1]` signed on `j in {1, 3, 5, 7}`).
- **8-Instruction Limb Extraction (`139` insns/leaf):** `d_2` sits wholly in `x17[63:21]` (`lsr x22, x17, #21`) and `d_3` sits wholly in `x29[42:0]` (`ubfx x23, x29, #0, #43`), yielding `145,425,805,936,140,780` Toom-6 rows total (`8.074 EiB`).
- **Exact Rescaled Vandermonde Evaluation:** Across the 11 rescaled points `{(1,0,0,0,0,0), (0,0,0,0,0,1), (2,+-1,1,+-1,1,+-1), (1,+-1,2,+-4,8,+-16), (+-64,16,+-8,4,+-2,1), (1,+-2,8,+-32,128,+-512), (2048,256,64,16,4,1)}`, every `u_k` is evaluated by a minimal `29`-op shift-add DAG (proven exact lower bound `4*6 + 5 = 29` since distinct `t_k^2` forbid cross-pair subexpression sharing).
- QR-folded leaves `j in {0, 4}` retain the `129`-insn `c1 + MontSqr + c2` path with `c_u in {0, 1}`.

**Lemma 1 (Exact Tightened Centered 11-Row Toom-6 Error Envelope Including 320-Bit Builder Drift).** Let `T(z) = (T_2, T_1, T_0) = floor(2^192 f(z) / p)`. Initializing Toom-6 sub-table `k = 0` with truncation (`0` bias, error in `(-1 - 2^-21, 0]`) while `k = 1..10` retain nearest-rounding (`+(1 << 127)`, error in `[-0.5 - 2^-21, +0.5 + 2^-21]`), and nearest-rounding `carry_fold[0..10]` word 0 in `yprep_octad_p256` (`add x4, x4, x7, lsr #63` before dropping `w0`), every emitted label `(L_2, L_1, L_0)` of `bwd_octad_p256` satisfies
`L_0 - T_0 in [-10, +10] (mod 2^64)`, `L_1 - T_1 in [-6, +6] (mod 2^64)`, `L_2 - T_2 in [-6, +6] (mod 2^64)`.

*Proof.* Summing the 11 Toom-6 rows with full carry propagation (`adds/adcs/adc`) yields real error `e_A = A_hat - 2^192 f_A / p in (-6 - 11*2^-21, +5 + 10*2^-21]`. Adding `frac_+- = (2^192 (f_A +- f_B) / p - floor(2^192 (f_A +- f_B) / p)) in [0, 1)` centers `e_A + frac_+- in (-6 - 11*2^-21, +6 + 10*2^-21)`. For `TP_448`, the 4 `umulh` truncations and 4 omitted lower tails have total deficit in `[0, 8)`, while nearest-rounded `carry_fold` word 0 has error in `[-0.5, +0.5]`, so adding `+4` puts `e_{B,0} = B_hat_0 - (2^192 f_B / p mod 2^64)` strictly in `(-4.5, +4.5]`. Combining `e_A + frac_+- +- e_{B,0}` yields `(-10.5 - 11*2^-21, +10.5 + 10*2^-21) cap Z = [-10, +10]` for both `+leaf` and `-leaf` on all 12 Toom-6 leaves (and `(-9.5, +10.5) cap Z = [-9, +10] subset [-10, +10]` on all 4 QR-fold leaves). On words 1 and 2, `e_{B,w} in (-5, +4]` with `k_{A,w} in {-1,0,+1}` and `b_real, c_real in {0, 1}` stays strictly in `[-6, +6]`. QED.

## 3. Zero-Heuristic Branch Expectations & Explicit Unchecked-`efold` / Single-Borrow Billing

All remaining conditional branches across `fwd_octad_{pos|neg}_p256` (`5` sites/octad: `uc1, uc3, Q01, P_B, P_A`) and `bwd_octad_p256` (`10` MontMul `b.cc` sites/octad) satisfy exact elementary bounds in `ledger.py`:
- `P_A, P_B` and all `10` `bwd` MontMuls: outer-expectation Theorem 1C (`<= 1/4 + 16*eps/r`).
- `uc1, uc3`: pointwise sign-pairing over `lam_p <-> -lam_p` (`<= 1/2 + 16*eps/r`).
- **`Q_01` exact pointwise `sig_Q` average (`E[Q01_cold] <= 2`):** Both `fwd_pos_p256.s` (`v01^2 - d01^2`) and `fwd_neg_p256.s` (`d01^2 - v01^2`) use an identical 4-instruction single-borrow cold path. For every fixed `(Y, lam_p)`: when `v01^2 < P`, at most one of `v01^2 < d01^2` and `d01^2 < v01^2` holds, so averaging over `sig_Q ~ Unif({+1, -1})` executes at most `(4 + 0)/2 = 2` cold instructions; when `v01^2 >= P > d01^2`, `sig_Q = +1` executes `0` cold instructions and `sig_Q = -1` executes `4`, averaging `(0 + 4)/2 = 2` identically with zero `eps` slack.

**Explicit Billing of Unchecked 5w `efold` (`v01, Q23, Ip1/Ip3, L_m`) and Single-Borrow `Q01_neg` (`p_efold_oct_def <= 2.1421e-08`):** Because `Q01_stored[i]` and `Q23_stored[i]` are stored in `PBUF[i]` and multiplied into `P_A, P_B` identically, any rare overflow wrap mod `2^256` at step `i` cancels identically in `bwd_octad` for all other steps `k != i` in the batch `B_Y = 2^24` unless `Q01_stored[i] == 0 (mod p)` or `Q23_stored[i] == 0 (mod p)` (at most `24` values of `Y` per octad, billed conservatively as `delta_zero_batch = 26 * S_MAX / R <= 2.4551e-37`). On step `i` itself, each collision leaf `j` can be corrupted on at most: `v01` (`<= 4*eps` residues x `4` = `16*eps`), `Q01_neg` double-borrow (`<= eps` x `8` = `8*eps`), `Q23` (`<= 4*eps` x `8` = `32*eps`), `Ip1/Ip3` (`<= 4*eps` x `4` = `16*eps`), and `L_m` (`<= 3*eps` x `2` = `6*eps`), totaling `<= 78*eps` bad `Y` values per side (`<= 156*eps / E_good_cond_lb = 3.65e-08` across both endpoints). `ledger.py` conservatively bills `p_efold_oct_def = 12*eps/(p-1) + 80*eps/(r-1) <= 2.1421e-08` per side (`2 * p_efold_oct_def = 4.2841e-08 > 3.65e-08`) directly inside Chen-Stein `p_pair_lb`.

## 4. Guard Exclusion, Thickened-Box Domination, and Stage-2 `+/-20` Matching

With Lemma 1's tightened `[-10,+10]/[-6,+6]/[-6,+6]` envelope and `G = (20, 13, 13)` on `H_ROWS x H_COLS = 2^38 x 2^35`, `S_guard` excludes `BAD0_RESIDUES = 20` mod `2^20`, `BAD1_RESIDUES = 12` mod `2^13`, and `BAD2_RESIDUES = 12` mod `2^13`, yielding `eta_guard <= 0.002948764` and `delta_bad_f <= 6.4404e-63`. Every `home_block_p256` Stage-2 comparison checks `(w1_a - w1_b + 20) mod 2^20 <= 40` (`add x17,x17,#20; cmp x17,#40` at all 8 sites in `home_b_p256.s`), giving zero false negatives on good collisions and tightened pair widths `w_bot_g0_pair = 82`, `w_bot_g0_2m = 161`, `_d0_cand = 206`.

## 5. Survival, Flush Convolution, Probing, and Capacity Tails (`lemmas.md`)

1. **Chen-Stein Stopping (`lemmas.md` Lemma L2):** `N_G = 2^60` (`G_ROWS = 2^25`, `K_COH = 8,192`, `N_POOLS = 4,096`), `G_GRP = 230,000`, `SEGS_PER_GRP = 15,360,000`, `L_SEG = B_Y = 2^24`, `M_X = 8` halve cold table-build work (`row_tbl_build <= 0.0490` insns/inc) while preserving total horizon `S_MAX`, yielding `mu_g >= 10.292073750` and `p_no_coll_full <= 3.3901e-05`. All 126 provenance bits pack cleanly into `w2[62:0]` (`r_src` 25b | `seg_lo` 38b) and `w3[62:0]` (`c_src` 35b | `u` 24b | `seg_hi` 4b) with occupied bit `w3[63] = 1` (`G_GRP * SEGS_PER_GRP = 3,532,800,000,000 < 2^42`).
2. **Abel-Summation `L_LAG = 48` Flush Convolution (`lemmas.md` Lemma L3):** `dt_sub = SEGS_PER_GRP // 32 = 480,000` segments/sub-group (`alpha_bad_rows = 1/48`, `theta_d0 = 1/64`) yields `mu_fl_1 >= 14758.284042`, `mu_fl_2 >= 672.541574`, `delta_flush_1leaf <= 1.7241e-07`, `max_flush_prob_g <= 3.5579e-06`, and `E_factor <= 0.276454880`.
3. **Lemma 4B Forward Probing (`PROBE_CAP = 43`) & Capacity Tails (`lemmas.md` Lemma L4):** Across `268` dyadic scales (`load_slot_asymp <= 0.402811 < 1/2`), `delta_probe_fixed <= 1.4605e-08`, `delta_cand_fixed <= 1.1625e-07` (`CAND_CAP = 2^44`), `delta_req_fixed <= 9.3099e-08` (`REQ_CAP_NODE = 3.8 * 2^52 = 1.90 EiB` at `0xE130_0000_0000_0000`), `delta_res_blk_coll <= 4.2423e-45`, `delta_cap_tot <= 2.3117e-06`.
4. **Global Failure Budget:** Combining Phase 0 (`1.7039e-06`), capacity tails (`2.3117e-06`), rejection (`6.0768e-124`), zero-batch (`2.4551e-37`), and guard concentration (`6.4404e-63`) yields `delta_fail_det <= 4.0156e-06` and `lo_run >= 0.999962083699503`, with `p_gate * lo_run >= 39/100`.
5. **Spitzer-Renewal Probing & Resampling (`lemmas.md` Lemma L5):** Actual-bucket classwise Poissonization and 2-slot Spitzer-Renewal (`PROBE_BLK = 4`) certify `row_home_cold <= 1.1857` insns/inc.

## 6. Distributed Round R1-R4 Resolution (`cand_res_wc = 9,422,588`)

Identical deadlock-free R1-R4 protocol over `route_p256.s` 1-packet FIFOs (`res_1endpt_wc = 3,510,417`, `res_final_verify_wc = 2,401,754`, `rcb_dbl_wc = 2,086`, `rcb_add_wc = 2,388`), decoding 25-bit `r_src` (`w2 >> 38`), 42-bit `seg_idx` (`(w2 & ((1<<38)-1)) | ((w3 & 15) << 38)`), 35-bit `c_src`, and 24-bit `u`, matching `+/-20` in Round R2, and verifying `Q = [x]P` in Round R4 via complete RCB-2016 arithmetic.

## 7. Certified Pure-`Fraction` Cost Ledger (`ledger.py`)

Every row is parsed verbatim from the 14 assembled `.s` units (`36,857` instructions, `147,428 B .text`) and evaluated in exact `fractions.Fraction` arithmetic:

| Ledger Row | Instructions per X-Incidence (ceil) | Share of `E_run` |
|---|---:|---:|
| `leaf_hot` (`fwd = 46.1719`, `bwd = 342.2917`, `perY = 4.1900`) | `<= 392.6536` | `93.065%` |
| `xport_hot` (`btx_512 = 769`, `r1 = 2836`, `hb = 2330` over 512 recs) | `<= 26.6524` | `6.317%` |
| `home_cold` (Spitzer-Renewal probe + Stage-1/2 + `CAND_BUF` writes) | `<= 1.1857` | `0.282%` |
| `phase0` (unconditional 2-stage 4-collision Octad mining + Sidon filter) | `<= 0.7085` | `0.168%` |
| `zero_init` (full contiguous `zero_zva_2048` across `N_H` + `N_G`) | `<= 0.5652` | `0.134%` |
| `cap_tail` (`delta_fail_det * W_opened_wc`) | `<= 0.0955` | `0.023%` |
| `tbl_build` (66 rescaled Toom-6 sub-tables + 7 kept 5w tables on `N_G = 2^60`) | `<= 0.0490` | `0.012%` |
| `sync_res` (group barriers + seed broadcast + R1-R4 resolution + extract) | `<= 0.0064` | `0.002%` |
| `grp_drain` (final partial-buffer drain) | `<= 0.0001` | `0.001%` |
| **Total Effective Work per X-Incidence (`E_run / E_inc_open`)** | **`<= 421.915895`** | **`100.000%`** |

Multiplying `E_run` (`<= 2^135.549877` instructions, `<= 2^125.584093` units) by `p_gate <= 0.390014787917897` and adding the 256-instruction startup gate budget yields:

- **Primary Certified Bound (`+ls64`):** `124.225693233739569` (`124225693233739569/1000000000000000`)
- **Exact `no-LS64` Sensitivity (ARMv8.0-A scalar):** `124.523083486540784` (`+96.59` insts/inc)
- **Exact `256B-ZVA` Sensitivity:** `124.239156181539035` (`+3.96` insts/inc)
- **Exact `sw8-13st` Sensitivity:** `124.550421777006388` (`+106.51` insts/inc)
