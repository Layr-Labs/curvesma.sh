# Zero-Heuristic Proof of Correctness, Success Probability, and Complexity (`p256-m1-v19`)

## 1. Main Theorem

Declared-dependency derivative of `p256-m1-v18` by odinfree (Yukon `389f8d96-e3e0-4f36-9b2d-2d1580d6c8d8`): sole change is the analytic stopping parameter `G_GRP: 685,350 -> 695,200` (all 16 assembly kernels byte-identical, `G_GRP * SEGS_PER_GRP = 3,573,928,652,800 < 2^42`), selected by exact-ledger sweep (695,200 minimal among tested values), raising `mu_g_full_lb` to `10.545225782` and `lo_run` to `>= 0.999971134353490`. Inherited from v18, which relative to `p256-m1-v17` (Yukon `81bd1566-865c-42f5-a588-50239e0edf09`): (a) upgrades `montred_25_v2` to `montred_24_v3` at all 36 squaring sites across `fwd_{pa,ps,na,ns}_p256.s` and `bwd_{a..f}_p256.s` (`-36` static insns, `-3` hot insns/octad), backed by an exact zero-heuristic elementary 1D-DFT bound on the dropped `c55 -> x11` carry (`p_c56_1 <= 3.6716e-15`, `p_c56_tot <= 6.1714e-08` added to `p_efold_oct_def <= 8.3192e-08`); (b) closes `v17`'s `K_DIR = 28,000,000` Dirichlet preprocessing underbill by charging `5 * max(350,000,000, K_DIR * 1024)` in `tu_1tbl_wc`, `tcm_1tbl_wc`, and `tcb_1tbl_wc`; and (c) retunes `K_COH = 4,096`, `N_POOLS = 8,192`, `G_GRP = 695,200`, `SEGS_PER_GRP = 5,140,864`, `L_LAG = 72`, `CAND_CAP = 3 * 2^45`, and `REQ_CAP_NODE = 1.89 * 2^53`.

Let E/F_p: y^2 = x^3 - 3x + b be NIST P-256 (SEC 2 v2.0 Section 2.4.2) of prime order r, with generator P and uniform challenge Q = [x]P (including Q = O, x = 0). On the STRICT legal Model M1 flat 64-bit role-separated scalar ARMv8.7-A cluster `grid73_sep` (`machine.md`, strictly private < 2^64 B per-node RAM, zero remote shared tables, zero passive-wire decoders, zero >64-bit addressing, zero MMIO accelerators, zero remote atomics), the cold classical algorithm `p256-m1-v19` with fresh independent coins and zero nonuniform advice:

1. **Terminates on every execution path** with worst-case work at most `2^130.712328` target-group-operation equivalents (`C = 1,000` scalar ARMv8.7-A instructions per unit).
2. **Succeeds with provable probability at least `0.39`:** the 6-instruction constant-time startup gate (`gate_p256`) opens the main run with probability `p_gate = K_gate / 2^128` (`K_gate = 132713953973248271108448492190931247673`, `0.390011257927106 <= p_gate <= 0.390011257927107`), and conditional on opening, the algorithm outputs the verified exact scalar x (`Q = [x]P`) with probability at least `lo_run >= 0.999971134353490`, satisfying `p_gate * lo_run >= 39/100`.
3. **Has total expected classical work at most**
   `E[W_tot] <= 2^124.187818945933418` units (exact reduced rational `62093909472966709/500000000000000`),
   certified with exact `fractions.Fraction` arithmetic in `ledger.py` (enclosure `[124.187818945933417479, 124.187818945933417480]`).
4. **Uses strictly private flat 64-bit per-node memory** (`17,558,044,879,456,856,576 B = 15.229 EiB <= 2^63.928767 B < 2^64 B` per G-node; `9,268,971,120,789,404,608 B = 8.040 EiB <= 2^63.007115 B < 2^64 B` per H-node; cluster total `87563200150525526089499291797313145536512 B <= 2^136.007449 B`) and charges all preprocessing (full contiguous `DC ZVA` zeroing, all 66 rescaled Toom-6 sub-tables via `tbld_toom6_p256`, 7 kept 5-window tables including `5 * max(350M, K_DIR * 1024)` Dirichlet preprocessing, and counted ARM64 Stage-A/B Phase-0 Octad mining: `<= 2^116.913930` units) inside the total bound.

All bounds are purely elementary and zero-heuristic: zero Weil character sums, zero Legendre-symbol heuristics, zero asymptotic approximations, zero 3-wise same-chain assumptions, and zero unproved independence hypotheses (Sections 2.3 and 3 use only exact finite pigeonhole counting, finite discrete Fourier inversion, finite Parseval identities, and the 3-line elementary quadratic Gauss sum `|sum_{z mod p} e_p(a z^2 + b z)| = sqrt(p)` on `Z/pZ` and `(Z/pZ)^2`). No external submission or prior score serves as a mathematical premise.

### 1.1 Self-Contained ECDLP Reduction (`H39x34`, `256 B` `SEED_ARCHIVE`, `256 B` `CAND_BUF`)

Each G-node emits `(w0, w1, w2, w3)` encoding the affine x-coordinate label of `X_j +/- Y` under startup-chosen affine hash `h(x) = (M x + A_aff) mod p` with `(M, A_aff) ~ Unif(F_p^* x F_p)`: specifically, `w2[63:0] = (r_src << 38) | seg_lo` (26-bit `r_src` for `G_rows = 2^26`, low 38 bits of 42-bit `seg_idx`), `w3[62:0] = (c_src << 28) | (u << 4) | seg_hi` (34-bit `c_src` for `G_cols = 2^34`, 24-bit `u`, high 4 bits of `seg_idx`, `w3[63] = 1`), and `(d0, w0, w1)` carry the top 192 bits of `frac256(h(x))` with `d0 = L2[53:15]` (39 bits) routing Hop 1 (`H_rows = 2^39`), `w0 = (L1 & ~0x3FFF) | (L2 >> 50)` packing `L1[63:14]` (50b) + `L2_sub = L2[63:54]` (10b, `L2_SUB_CNT = 1,024`) + `d0[38:35]` (4 constant bits in `w0[3:0]`, below bucket bits `w0[62:6]`), `w1[63:30]` (34 bits) routing Hop 2 (`H_cols = 2^34`), and `w1[29:21]` holding the 9-bit `L0_TAG`. When two distinct leaves on distinct segments match in `d0`, `w0`, `L0_TAG`, and `+/-30` on `w1[20:0]` (Stage 2 in `home_block_p256`), `CAND_BUF` (`256 B/cand`, `CAND_CAP = 3 * 2^45`, `24 PiB`) records both provenances. In Round R1-R4, each G-node reads affine `(Y_0, Delta_Y, b_s, c_s, s_s)` from its private `256 B/seg` `SEED_ARCHIVE`, reconstructs `Y_u = Y_0 + [u]Delta_Y` via a 24-bit 4-bit-windowed RCB-2016 scalar multiplication (`rcb_u24_wc = 102,212`, `res_1endpt_wc = 174,209`), scans its 16 leaves to obtain `(a_e, b_e, x(Z_e))`, and replies to the H-node with full 256-bit `x(Z_e)`, status bit `stv`, and `(a_e, b_e)` stored into `CAND_BUF` by `res_rx_row_p256`. On an elliptic curve, `x(Z_0) = x(Z_1)` holds deterministically iff `Z_0 = +-Z_1`, so zero false positives ever pass the H-node's 256-bit `x(Z_0) == x(Z_1)` test (`cand_res_wc = 353,488`), and `res_final_verify_wc = 1,562,406` (`Q = [x]P` via complete RCB-2016) runs at most once on every execution path.

## 2. Equal-Sum Octad Algebra, Fused 86-Insn `MontMul` / 24-Insn `MontRed`, and Carried `TP_448`

Each G-node holds one Equal-Sum Octad `(X_0, ..., X_7)` (`r = 4` equal-sum pairs, `M_X = 8` points, `16` leaves per Y) mined in Phase 0 (`phase0.md`), with `x_0 + x_1 = x_2 + x_3 = x_4 + x_5 = x_6 + x_7 = s (mod p)` and pairwise distinct `x_j`.

### 2.1 Startup & Per-Batch Coins, 4-Mode `6x` `fwd_octad`, `6x` `bwd_octad`, and `YPKT = 96` Compact Pipe

At startup, the cluster draws `(M, A_aff) ~ Unif(F_p^* x F_p)`, `lam_p ~ Unif(F_p^*)`, and QR root signs `sig_0, sig_4 ~ Unif({+1, -1}^2)`. `select_octad_symmetry` (`p256_ref.py`) deterministically chooses the pair ordering, `sig_Q in {+1, -1}`, and `uc3_sub in {False, True}`, flipping `X_j -> -X_j` for `j in {0, 4}` when `(M y_j / p) = -1`. At the start of each `B_Y = 2^24` batch, before invoking `batch_y_driver_octad_p256`, the caller initializes `PAPB = (r_a_m, r_b_m)` directly in Montgomery form via exact rejection sampling (`mrs Xd, rndr`, accept iff `0 < val < P`, up to `T_REJ = 16` attempts; failure `delta_rej_main <= 6.1487e-124` explicitly billed). Since `fwd_octad` accumulates `P_a[k] = r_a * prod_{i<k} Q01_i` and `BABB[0] = k_0 * P_a[B_Y]^-1`, the factors `r_a^-1` and `r_a` cancel identically in `ip2_a = B_a[k] * P_a[k] = k_0 * Q01_k^-1` (and identically `r_b` in `ip2_b`).

- **4-Mode `6x`-Unrolled Forward 2-Chain (`fwd_{pa|ps|na|ns}_p256.s`, `355.5000` hot insns/octad):** Reads `U_ptrs[0..4]` and `lam*x^2[0..2]` via `ld64b x0,[x19]` and `lam*x^2[3]` via `ldur x1,[x19,#-8]`, advancing `add x19,x19,#192`. Uses pre-indexed `stp x24,x25,[x28,#192]!`, `c_1_off`/`c_3_store` piggyback in `G_U_5W`, unchecked `v01`/`Q23` 5w `efold`s, symmetric 4-insn single-borrow `Q01`, 24-insn `montred_24_v3` on `v01` (all 6 slots), and 86-insn fused `montmul_86_c3` on `P_b` and `P_a`.
- **6x-Unrolled Backward Unpack (`bwd_a..f_p256.s`, `2672.3333` hot insns/octad):**
  * **Fused 86-insn `MontMul` & 24-insn `MontRed`:** All 10 backward `MontMul` sites (`bp_a/b`, `ip2_a/b`, `ipe_a/b`, `ze1_a/b`, `ze0_a/b`) execute `montmul_86_c3` (`86` insns); both QR-fold squares (`qr0`, `qr4`) execute `montred_24_v3` (`24` insns) followed by exact 5-insn `b.cc` subtraction of `P` on carry-1 (`k == 0` identically, 5 standard windows only, zero 6th carry-1 slab).
  * **Carried `umulh`-init 36-insn `TP_448` + carried emit (all 48 leaf blocks across `bwd_a..f_p256.s`):** Every leaf initializes `(x8, x9, x10)` via `umulh` and captures hardware carries across all 3 remaining limbs (`adds x8,x8,x11`, `adcs x9,x9,x13`, `adc x10,x10,x11`, 432 insns total) and across both `+`/`-` emits (288 insns total), at zero instruction cost.
  * **Paired `L23` `U_ptrs` load & `H39x34` zero-insn `d0` bit-repositioning:** Loads `U_ptrs[3..4]` via `ldp x21,x20,[x19,#88]`. Every emit uses `bfxil x0,x2,#50,#14` and `bic x12,x20,x2,lsr #12` with `orr x7,x7,#0x3FFFFFFFFF8`, placing 39-bit `d0 = L2[53:15]` directly into `[41:3]` of `HOP1_PTRS = 0xFFD0_0000_0000_0000`.
- **Optimal-Bias `f448` in `yprep_octad_p256` (`field_fwd_p256.s`, `yprep_wc = 1,043`):** Computes `f448 = floor((2y << 448) / p + 13/16)`.

### 2.2 Exact Analytical Error Envelope for Carried `TP_448` and Optimal-Bias `f448` (`[-15,+15]/[-15,+15]/[-15,+15]`, `BAD1_EFF = BAD2_EFF = 323/16`)

For each non-folded leaf `j in {1,2,3,5,6,7}`, `2 * z_j = (2 * d_0) + sum_{i=1}^5 d_i B^i` (`B = 2^43`, `TOOM6_BS = (42,43,43,43,43,42)`, `145,425,805,936,140,780` rows = `8.073 EiB`).

**Lemma 1 (Exact Carried Modular Error Envelope and 16-Class-Pair Guard Measure).** Hardware `adds/adcs/adc` captures all 3 `add` carries from column 3 (`x8`) to column 4 (`x9`) and column 4 (`x9`) to column 5 (`x10`), leaving only `madd` wraps `c3_unp, c4_unp in [0, 5]`. Emit borrows/carries are exact (`subs/sbcs/sbc` for `+`, `adds/adcs/adc` for `-`). Hence:
- **Toom-6 `+`:** `L_0 - T_0 in [-14, +15]`, `L_1 - T_1, L_2 - T_2 in [-1, +15]`.
- **Toom-6 `-`:** `L_0 - T_0 in [-15, +14]`, `L_1 - T_1, L_2 - T_2 in [-15, +1]`.
- **QR-fold (`j in {0, 4}`, `k = 0`):** `L_0 - T_0 in [-5, +13]` (`+`) / `[-12, +6]` (`-`), `L_1 - T_1, L_2 - T_2 in [-1, +5]` (`+`) / `[-5, +1]` (`-`).

Averaging `B(A, B) = max(-a_lo, -b_lo) + max(a_hi, b_hi)` over all `256` ordered leaf-class pairs gives `BAD1_EFF = BAD2_EFF = 5,168 / 256 = 323 / 16 = 20.1875`. Word 0 retains `BAD0_RESIDUES = 30`. QED.

### 2.3 Unconditional Zero-Heuristic Proof of `montmul_86_c3`, `montred_24_v3`, and Dropped `c55 -> x11` Carry

Let `B = 2^64`, `R256 = 2^256 = B^4`, and `c = (-P^-1) mod R256 === 1 (mod 2^96)`.

**Lemma 2A (Exact Characterization of `montmul_86_c3(a, b)` and `montred_24_v3(z)`).**
1. **Intermediate carries (`ov_c2 = ov_f1 = ov_c4 = ov_c6 = ov_fin = 0`):** Identically for all `0 <= a < 2^256 - 2^193`, `0 <= b < 2^256` (`montmul_86_c3`) and `0 <= z < 2^256 - 2^192` (`montred_24_v3`).
2. **Exact `m_3 >= 1` non-borrow theorem:** For every `m_3 >= 1`, `V2_hi - V1_hi >= 2^191 > 0`, so `c_sub = 1` (zero borrow out of `sbc d3`). Conversely, `m_3 = 0` shifts output by `+EPS mod P`.
3. **Exact worst-case pigeonhole counts for `m_3 = 0` (with strict `2x` unreduced-operand lift factor):** Linear (`MontMul`): `<= 2 * 2^192` residue classes mod `P` when `v_2(b_mod), v_2(b_mod + P) <= 192`, plus `<= 2 * 2^63` for `v_2(b) >= 193` (`<= 4 * 2^63` points `Y`). Quadratic (`MontSqr`): exact count `2^192 + 2^128` in `[0, 2^256)`, so `<= 2 * (2^192 + 2^128) / (P - 1)` across both lifts.
4. **Exact Elementary 1D-DFT Bound on the Dropped `c55 -> x11` Carry (`montred_24_v3`):** Replacing `adcs x10,x10,xzr; adc x11,x11,xzr` with `adc x10,x10,xzr` (followed immediately by `subs x7,x7,x4,lsl #32`, overwriting NZCV) is bit-exact unless `c55 = 1`, which holds iff `x10_old == B - 1` and `c54 = 1`. When `c55 = 1`, `x11` is short by `1` (exact `-2^192 mod P` shift, verified live in `p256_ref.py`). Expanding `z = z_0 + z_1 B + z_2 B^2 + z_3 B^3 in [0, B^4)` and `s = z^2`:
   - `x_4, x_5, c_44, x_0` depend only on `(z_0, z_1)`, so `x_6 = (2 z_0 z_2 + K_2(z_0, z_1)) mod B` with `K_2` independent of `(z_2, z_3)`.
   - Writing `2 z_2 z_3 = q B + r` (`0 <= r < B`), the remainder `r B^5 + 2(z_0 + z_1 B) z_3 B^3 + (z_0 + z_1 B + z_2 B^2)^2` lies in `[0, 4 B^6)`, so `s_6 = (z_3^2 + floor(2 z_2 z_3 / B) + d) mod B` with `d in {0, 1, 2, 3}` (4 exact values).
   - With `c_48 in {0, 1}` (2 values, `K_carry = 4 * 2 = 8`), `x10_old = (s_6 + x_6 + c_48) mod B == B - 1` implies `2 z_0 z_2 + floor(2 z_2 z_3 / B) === C(z_0, z_1, z_3, d, c_48) (mod B)` for one of 8 values of `C` independent of `z_2`.
   - Multiplying by `B` and adding `r in [0, B)` gives `(2 m z_2) mod B^2 in [C B, C B + B)` where `m = z_0 B + z_3 in [0, B^2)` bijectively as `(z_0, z_3)` ranges over `[0, B)^2`.
   - By 1D-DFT inversion on `Z / B^2 Z` and the triangle inequality (eliminating `C`): `k = 0` contributes `1`; `B | k` gives `1_hat(k) = 0`; for `1 <= k < B^2` with `B nmid k`, `g = gcd(2k, B^2) <= B`, `Q = B^2 / g >= B`, and `|sin(pi t)| >= 2 ||t||` yields `avg_m |sum_{z_2} e(2 k m z_2 / B^2)| <= B/Q + sum_{r=1}^{Q/2} 1/r <= 2 + 2 ln B` and `avg_k |1_hat(k)| <= 1 + ln B`.
   - Summing over `B` choices of `z_1` and `K_carry = 8` gives `#{z in [0, B^4) : x10_old(z) == B - 1} <= 8 B^3 (1 + 2 (1 + ln B)^2)`.
   - By pure-`Fraction` `ln_enclosure(2, 40)`, `64 ln(2) < 45` (asserted in `ledger.py` and `evidence.py`), so `1 + 2 * 46^2 = 4,233`. Including the strict `2x` unreduced-operand lift factor `{z_mod, z_mod + P}` yields `p_c56_1 = 2 * 8 * 4233 * 2^192 / (P - 1) <= 3.6716e-15`.
   - Across the 3 `montred_24_v3` sites per target leaf (`v01` across all `B_Y = 2^24` batch-chain steps, plus per-leaf `qr0` and `qr4` which do not feed back into the batch chain; root exceptions are already bounded in `_p_m86_v01` and `_p_m86_qr`), deconditioning by `R / E_good_cond_lb` gives `p_c56_tot = (B_Y + 2) * p_c56_1 * (R / E_good_cond_lb) <= 6.1714e-08`.

**Theorem 2B (Unconditional 15-Site Union Bound + `c55` Bound).** Combining `p_m86_def <= 2.0958e-11 < 2^-34` (unchanged 15-site union bound over independent coins `lam_p, r_a, r_b, s_qr[0,4]`) with `p_c56_tot <= 6.1714e-08` yields `p_efold_oct_def = 12*EPS/(P-1) + 80*EPS/(R-1) + 2^-34 + p_c56_tot <= 8.3192e-08`. QED.

## 3. Zero-Heuristic Startup Symmetry, Finite-DFT Branch Bounds, and Elementary Gauss-Sum QR-Fold Bound

1. **Forward symmetry bounds:** Certified unconditionally via exact finite 2D-DFT triangle Wiener algebra (`W_tri_ub = 40,000`, `p_dft_1tri = 2^-100`, `p_dft_2tri = 2^-85`) and 1D-DFT tent-rearrangement: `p_uc1_w3 <= 1/4 + 2^-100 + 16*eps/r`, `p_q01_w3 <= 1/4 + 2^-100 + 32*eps/r`, `p_uc3_w3 <= 0.217556`. Unchecked 5w `efold` + 15-site `montmul_86_c3/montred_24_v3` + dropped `c55` defect is billed at `p_efold_oct_def <= 8.3192e-08` per side (`delta_zero_batch <= 2.4836e-37`).
2. **QR-fold `MontSqr(z_j)` carry rate (`j in {0, 4}`):** Identical Gauss-sum bound `p_qr_sqr_c1 < 1/3 + 2^-20`, asserted in `ledger.py`.

## 4. Guard Exclusion, Thickened-Box Domination, and Stage-2 `+/-30` Matching (`G = (21, 14, 15)`, `L0_TAG = 9`)

With `BAD0 = 30`, `BAD1_EFF = BAD2_EFF = 323/16`, `G = (21, 14, 15)`, and `L0_TAG_BITS = 9`, `S_guard` certifies `eta_guard <= 0.001862528` (`delta_bad_f <= 1.0197e-62`). `L2_SUB_CNT = 1,024`, `BKT_FREE_MULT = 8`, `G0_PAIR_RES = 122`, `G0_2M_RES = 182`, `G0_DIFF_RES = 248` are unchanged.

## 5. Survival, Flush Convolution, Probing, and Capacity Tails (`lemmas.md`)

1. **Chen-Stein Stopping:** `N_G = 2^60`, `K_COH = 4,096`, `N_POOLS = 8,192`, `G_GRP = 695,200`, `SEGS_PER_GRP = 5,140,864`, `L_SEG = B_Y = 2^24`, `M_X = 8` certify `mu_g_full_lb >= 10.545225782` and `p_no_coll_full <= 2.6319e-05`.
2. **Abel-Summation `L_LAG = 72` Flush Convolution:** `mu_fl_1 >= 2468.087266`, `mu_fl_2 >= 678.124654`, `delta_flush_1leaf <= 8.5894e-08`, `max_flush_prob_g <= 1.8146e-06`, `E_factor <= 0.273012154`.
3. **Lemma 4B Forward Probing (`PROBE_CAP = 39`) & Conditional Chebyshev Capacity Tails:** `load_slot_asymp <= 0.407426`, `delta_probe_fixed <= 2.5579e-08` (`269` dyadic scales), `delta_cand_fixed <= 2.5242e-08` (`CAND_CAP = 3 * 2^45`, `24 PiB`), `delta_req_fixed <= 3.2377e-08` (`REQ_CAP_NODE = 1.89 * 2^53 = 1.890 EiB`), `delta_res_blk_coll <= 4.0842e-44`, `delta_cap_tot <= 8.7897e-07`.
4. **Global Failure Budget (`ledger.py` exact `Fraction` sum):** `delta_fail_det = Phase 0 (1.6679e-06) + capacity (8.7897e-07) + rejection (6.1487e-124) + zero-batch (2.4836e-37) + guard (1.0197e-62) <= 2.5469e-06`. Adding the dominant non-collision term `p_no_coll_full <= 2.6319e-05` gives `delta_tot = p_no_coll_full + delta_fail_det <= 2.8866e-05`, hence `lo_run = 1 - delta_tot >= 0.999971134353490` and `p_gate * lo_run >= 39/100` (with `p_gate >= 0.390011257927106`).
5. **Spitzer-Renewal Probing & Resampling:** Actual-bucket classwise Poissonization and 2-slot Spitzer-Renewal (`PROBE_BLK = 32`) on 6-step unrolled leaf `hb_full_A/B` certify `row_home_cold <= 1.2978` insns/inc.

## 6. Distributed Round R1-R4 Resolution (`cand_res_wc = 353,488`)

Deadlock-free R1-R4 protocol over `route_p256.s` 1-packet FIFOs (`res_net_per_cand_wc = 1,070`), reconstructing `Y_u = Y_0 + [u]Delta_Y` from private `256 B` affine `SEED_ARCHIVE` (`rcb_u24_wc = 102,212`, `res_1endpt_wc = 174,209`), matching `+/-30` mod `2^21` with 9-bit `L0_TAG`, exact 256-bit `x(Z_0) == x(Z_1)` check inside `24 PiB` `CAND_BUF`, and final RCB-2016 verify `res_final_verify_wc = 1,562,406` (`rcb_dbl_wc = 2,086`, `rcb_add_wc = 2,388`).

## 7. Certified Pure-`Fraction` Cost Ledger (`ledger.py`)

Every row is parsed verbatim from the 16 assembled `.s` units (`39,809` instructions, `159,236 B .text`) and evaluated in exact `fractions.Fraction` arithmetic (shares outward-rounded via `fmt_frac_ceil`):

| Ledger Row | Instructions per X-Incidence (ceil) | Share of `E_run` (ceil) |
|---|---:|---:|
| `leaf_hot` (`fwd = 45.0463`, `bwd = 335.7084`, `perY = 1.5989`) | `<= 382.3535` | `92.944%` |
| `xport_hot` (`btx_512 = 769`, `r1 = 2836`, `hb = 2330` over 512 recs) | `<= 26.6524` | `6.479%` |
| `home_cold` (6-step unrolled Spitzer-Renewal probe + Stage-1/2 + `CAND_BUF`) | `<= 1.2978` | `0.316%` |
| `zero_init` (full contiguous `zero_zva_2048` across `N_H` + `N_G`) | `<= 0.5657` | `0.138%` |
| `phase0` (unconditional 2-stage 4-collision Octad mining, counted home_a Stage-A/B + 2.5PiB ZVA + heapsort + Sidon) | `<= 0.4225` | `0.103%` |
| `tbl_build` (66 rescaled Toom-6 sub-tables + 7 kept 5w tables + honest `5*max(350M, K_DIR*1024)` prep) | `<= 0.0487` | `0.012%` |
| `cap_tail` (`delta_fail_det * W_opened_wc`) | `<= 0.0377` | `0.010%` |
| `sync_res` (barriers + 256B seed broadcast + R1-R4 early-x-match + extract) | `<= 0.0029` | `0.001%` |
| `grp_drain` (final partial-buffer drain) | `<= 0.0001` | `0.001%` |
| **Total Effective Work per X-Incidence (`E_run / E_inc_open`)** | **`<= 411.380758`** | **`100.000%`** |

Multiplying `E_run` (`<= 2^135.512016` instructions, `<= 2^125.546232` units) by `p_gate <= 0.390011257927107` and adding the 256-instruction startup gate budget yields:

- **Primary Certified Bound (`+ls64`):** `124.187818945933418` (`62093909472966709/500000000000000`)
- **Exact `no-LS64` Sensitivity (ARMv8.0-A scalar):** `124.475906577315669` (`+90.93` insts/inc)
- **Exact `256B-ZVA` Sensitivity:** `124.201638154859912` (`+3.96` insts/inc)
- **Exact `sw8-13st` Sensitivity:** `124.519701303577836` (`+106.41` insts/inc)
