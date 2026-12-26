# Zero-Heuristic Proof of Correctness, Success Probability, and Complexity (`p256-m1-v9`)

## 1. Main Theorem

Let E/F_p: y^2 = x^3 - 3x + b be NIST P-256 (SEC 2 v2.0 Section 2.4.2) of prime order r, with generator P and uniform challenge Q = [x]P (including Q = O, x = 0). On the STRICT legal Model M1 flat 64-bit role-separated scalar ARMv8.7-A cluster `grid73_sep` (`machine.md`, strictly private < 2^64 B per-node RAM, zero remote shared tables, zero passive-wire decoders, zero >64-bit addressing, zero MMIO accelerators, zero remote atomics), the cold classical algorithm `p256-m1-v9` with fresh independent coins and zero nonuniform advice:

1. **Terminates on every execution path** with worst-case work at most `2^131.365933` target-group-operation equivalents (`C = 1,000` scalar ARMv8.7-A instructions per unit).
2. **Succeeds with provable probability at least `0.39`:** the 6-instruction constant-time startup gate (`gate_p256`) opens the main run with probability `p_gate = K_gate / 2^128` (`K_gate = 132718427628230750800462201423888517044`, `0.390024404817504 <= p_gate <= 0.390024404817505`), and conditional on opening, the algorithm outputs the verified exact scalar x (`Q = [x]P`) with probability at least `lo_run >= 0.999937427460427`, satisfying `p_gate * lo_run >= 39/100`.
3. **Has total expected classical work at most**
   `E[W_tot] <= 2^124.223009495976036` units (exact reduced rational `31055752373994009/250000000000000`),
   certified with exact `fractions.Fraction` arithmetic in `ledger.py` (enclosure `[124.223009495976035090, 124.223009495976035091]`).
4. **Uses strictly private flat 64-bit per-node memory** (`17,848,322,514,641,523,456 B = 15.481 EiB <= 2^63.952423 B < 2^64 B` per G-node; `9,244,764,410,231,241,856 B = 8.019 EiB <= 2^63.003343 B < 2^64 B` per H-node; cluster total `87334908900652647830017614371330465988608 B <= 2^136.003683 B`) and charges all preprocessing (full contiguous `DC ZVA` zeroing, all 66 rescaled Toom-6 sub-tables via `tbld_toom6_p256` and kept 5-window tables including 6-arg `tbld_u_p256`, and Phase-0 4-collision Octad mining: `<= 2^117.266507` units) inside the total bound.

All bounds are purely elementary and zero-heuristic: zero Weil character sums, zero Legendre-symbol heuristics, zero asymptotic approximations, zero 3-wise same-chain assumptions, and zero unproved independence hypotheses (Section 3 uses only exact finite discrete Fourier inversion and finite Parseval identities on `Z/pZ` and `(Z/pZ)^2`). No external submission or prior score serves as a mathematical premise.

### 1.1 Self-Contained ECDLP Reduction

Each G-node emits `(w0, w1, w2, w3)` encoding the affine x-coordinate label of `X_j +/- Y` under startup-chosen affine hash `h(x) = (M x + A_aff) mod p` with `(M, A_aff) ~ Unif(F_p^* x F_p)`: specifically, `w2[62:0] = (r_src << 38) | seg_lo` (25-bit `r_src`, low 38 bits of 42-bit `seg_idx`), `w3[62:0] = (c_src << 28) | (u << 4) | seg_hi` (35-bit `c_src`, 24-bit `u`, high 4 bits of `seg_idx`, `w3[63] = 1`), and `(d0, w0, w1)` carry the top 192 bits of `frac256(h(x))` with `d0` (38 bits) routing Hop 1, `w0[63:29]` (35 bits) routing Hop 2, and `w1[28:21]` holding the 8-bit `L0_TAG`. When two distinct leaves on distinct segments match in `d0`, `w0`, `L0_TAG`, and `+/-46` on `w1[20:0]` (Stage 2 in `home_block_p256`), `CAND_BUF` records both provenances. In Round R1-R4, the cluster reconstructs the exact endpoint points `P_a = s_a P + t_a Q` and `P_b = s_b P + t_b Q` via complete RCB-2016 scalar multiplication (`res_1endpt_wc = 3,510,417`), verifies `x(P_a) = x(P_b)` (so `P_a = +/- P_b`), checks the non-degeneracy condition `(t_b - t_a) != 0 mod r` (for `+` sign) or `(t_b + t_a) != 0 mod r` (for `-` sign; rank-1 collisions are excluded by extended `E_sidon` in `phase0.md`), solves `x = (s_a - s_b) (t_b - t_a)^(-1) mod r` (or `+` sign), and verifies `Q = [x]P` in Round R4 (`res_final_verify_wc = 2,401,754`) before outputting `x`.

## 2. Equal-Sum Octad Algebra, 192-B 3-Line `Y_CTX`, and Inline Exact `k * f448(2y)` Carry-Fold

Each G-node holds one Equal-Sum Octad `(X_0, ..., X_7)` (`r = 4` equal-sum pairs, `M_X = 8` points, `16` leaves per Y) mined in Phase 0 (`phase0.md`), with `x_0 + x_1 = x_2 + x_3 = x_4 + x_5 = x_6 + x_7 = s (mod p)` and pairwise distinct `x_j`.

### 2.1 Startup Coins, 4-Mode `6x` `fwd_octad`, `6x` `bwd_octad`, and `YPKT = 96` Compact Pipe

At startup, the cluster draws `(M, A_aff) ~ Unif(F_p^* x F_p)`, `lam_p ~ Unif(F_p^*)`, and QR root signs `sig_0, sig_4 ~ Unif({+1, -1}^2)`. `select_octad_symmetry` (`p256_ref.py`) deterministically chooses the pair ordering, `sig_Q in {+1, -1}`, and `uc3_sub in {False, True}`, flipping `X_j -> -X_j` for `j in {0, 4}` when `(M y_j / p) = -1`.

- **4-Mode `6x`-Unrolled Forward 2-Chain (`fwd_{pa|ps|na|ns}_p256.s`, `361.5000` hot insns/octad):** Reads `U_ptrs[0..4]` and `lam*x^2[0..2]` via `ld64b x0,[x19]` (`x19 = Y_CTX + 64`) and `lam*x^2[3]` via `ldur x1,[x19,#-8]`, advancing `add x19,x19,#192`. Retains Cut V6-1 (`stp x24,x25,[x28,#192]!`), Cut V6-2 (`c_1_off`/`c_3_store` in upper 32 B of `G_U_5W`), unchecked `v01`/`Q23` 5w `efold`s, symmetric 4-insn single-borrow `Q01`, and 26-insn Krasnov `MontRed` (`88`-insn hot `MontMul`).
- **6x-Unrolled Backward Unpack (`bwd_a..f_p256.s`, `2741.3333` hot insns/octad):** Eliminates the 320-B `cf[0..10]` table and the 10-iteration `L_yp_cf` loop completely by computing the carry-fold contribution directly from `f448 = ((2y << 512) // p) >> 64` loaded in `ld64b x20,[x19]`:
  * On the 6 Toom-6 leaves (`j in {1,2,3,5,6,7}`, `k = x17 in {0..10}`), 5 inline instructions (`mul x8,x17,x20; umulh x9,x17,x20; madd x9,x17,x21,x9; umulh x10,x17,x21; madd x10,x17,x22,x10`) initialize `(x8, x9, x10)` directly (`+2` insns/leaf = `+12` insns/octad).
  * On the 2 QR-fold leaves (`j in {0,4}`, `k = x13 in {0,1}`), 3 inline instructions (`mul x8,x13,x20; mul x9,x13,x21; mul x10,x13,x22`) initialize `(x8, x9, x10)` with zero overhead (`0` extra insns).
  * `L01_ptrs[0..4]` live at `[x19,#128..#167]` (`0` extra insns). `L23_ptrs[0..2]` are packed directly into the previously-zero 24-B slot `[x19,#168..#191]` (via `eor #0x3000_0000_0000_0000` in `L_yp_l_ptrs`, zero extra bytes or FIFO lines), saving 2 `orr` insns/octad in `Leaf 4` (`-0.8573 mbit`); only `L23_ptrs[3..4]` are derived inline from `U_ptrs[3..4] | 0x2000_0000_0000_0000`.
- **192-B (3-Line, Zero-Pad-Free) `Y_CTX` and `YPKT = 96` (`288 <= 320` FIFO Lines):**
  * `[+0..+55]`: `f448[0..6]`, `[+56..+63]`: `lam*x^2[3]`, `[+64..+103]`: `U_ptrs[0..4]`, `[+104..+127]`: `lam*x^2[0..2]`, `[+128..+167]`: `L01_ptrs[0..4]`, `[+168..+191]`: `L23_ptrs[0..2]` (192/192 B utilized).
  * `ypipe_tx_pkt96_p256` (`905` insns) and `y_pipe_step_p256` (`1169` insns/96 Ys, `3x` loop of `96` unrolled 64-B lines = `288 <= 320` `PORT_YPIPE` lines) cut `perY` from `4.1900` (`p256-m1-v4`) to `1.5721` insns/inc (`-2.6179` insns/inc = `-8.96 mbit` gross, `-1.7873 mbit` net vs `p256-m1-v4` after `+13` insns/octad in `bwd`, `ERR0/1/2` widening, and conservative `PROBE_BLK = 32`, which adds `+0.001490 mbit` vs `PROBE_BLK = 4`, `+0.001649 mbit` vs `1`).

### 2.2 Exact Analytical Error Envelope for Inline `k * f448(2y)` (`[-23,+23]/[-10,+10]/[-11,+11]`)

For each non-folded leaf `j in {1,2,3,5,6,7}`, `2 * z_j = (2 * d_0) + sum_{i=1}^5 d_i B^i` (`B = 2^43`, `TOOM6_BS = (42,43,43,43,43,42)`, 29-op DAG, `145,425,805,936,140,780` rows = `8.074 EiB`).

**Lemma 1 (Exact Analytical Error Envelope Including Inline `k * f448(2y)` Without `+4` Offset).** Let `u_sum = u_raw + k * 2^256` (`0 <= u_raw < 2^256`, `k in {0..10}`, `k in {0,1}` for QR-fold) and `f448 = ((2y << 448) // p)`. Since `2y/p = f448 * 2^-448 + delta_f` with `0 <= delta_f < 2^-448`, the truncation error `(u_sum * delta_f) * 2^192 < (10 + 1) * 2^256 * 2^-448 * 2^192 = 11` (i.e., `< 11` ULPs at bit `-192`). Moreover, the omitted lower columns of `u_raw * f448` divided by `2^256` sum to `< (4*(2^64-1)*2^192 + 3*(2^64-1)^2*2^128 + 2*(2^64-1)^2*2^64 + (2^64-1)^2) / 2^256 < 7` ULPs. Comparing exact `((u_sum * f448) >> 256) mod 2^192` to the 3-word output `(x8, x9, x10)` of inline `k * f448` plus `TP_448`:

1. **Word 0 (`x8`, weight `2^-192`):** Combining the omitted lower columns (`< 7`) and truncation term (`< 11`) gives total omitted contribution `< 7 + 11 = 18` ULPs, so exact carry `e_{B,0} in [0, 17]` strictly. Combining with Toom-6 `e_{A,0} + frac_{+-} in (-6 - 11*2^-21, +6 + 10*2^-21)` across both `+` (`e_A - e_B`) and `-` (`e_A + e_B`) signs yields **`L_0 - T_0 in [-23, +23] (mod 2^64)`** (`BAD0_RESIDUES = 46`, Stage-2 `add x17,x17,#46; cmp x17,#92` in all 8 sites of `home_b_p256.s`).
2. **Word 1 (`x9`, weight `2^-128`):** Column 4 sums 4 `lo`, 4 `hi`, `lo(k * f_0)`, and column-3 carry `<= 17` -> `<= 9 * 2^64 + 4`, so `e_{B,1} in [0, 9]`. Adding Toom-6 carry `e_{A,1} in {-1, 0, +1}` yields **`L_1 - T_1 in [-10, +10] (mod 2^64)`** (`BAD1_RESIDUES = 20`).
3. **Word 2 (`x10`, weight `2^-64`):** Column 5 sums 4 `lo`, 4 `hi`, `lo(k * f_1)`, `hi(k * f_0)`, and column-4 carry `<= 9` (plus at most 1 omitted carry from `hi(k * f_0) + lo(k * f_1)`) -> `e_{B,2} in [0, 10]`. Adding `e_{A,2} in {-1, 0, +1}` yields **`L_2 - T_2 in [-11, +11] (mod 2^64)`** (`BAD2_RESIDUES = 22`). QED.

## 3. Zero-Heuristic Startup Symmetry, Exact Finite-DFT Branch Bounds, and Unchecked-`efold` Billing

Identical to `p256-m1-v4`: deterministic `select_octad_symmetry` selects pair ordering, `sig_Q`, and `uc3_sub` from `(X_0..X_7, lam_p)` alone, certifying via exact finite 2D-DFT triangle Wiener algebra (`W_tri_ub = 40,000`, `p_dft_1tri = 2^-100`, `p_dft_2tri = 2^-85`) and 1D-DFT tent-rearrangement (`a_1 = 1/pi_ub^2`, `a_3 = 1/(9 pi_lb^2) + 1/p`): `p_uc1_w3 <= 1/4 + 2^-100 + 16*eps/r`, `p_q01_w3 <= 1/4 + 2^-100 + 32*eps/r`, `p_uc3_w3 <= 0.217556`. Unchecked 5w `efold` defect remains conservatively billed at `p_efold_oct_def <= 2.1421e-08` per side (`delta_zero_batch <= 2.4017e-37`).

## 4. Guard Exclusion, Thickened-Box Domination, and Stage-2 `+/-46` Matching (`L0_TAG = 8`, `GUARD0 = 21`)

With Lemma 1's `[-23,+23]/[-10,+10]/[-11,+11]` envelope and `G = (21, 13, 13)` (`L0_TAG_BITS = 8` on bits `[28:21]` via `tst x17, #0x1FE00000` at all 128 sites in `home_a_p256.s` and 134 sites in `home_b_p256.s`, `GUARD0_BITS = 21` via `ubfx x17, x17, #0, #21` at all 8 sites in `home_b_p256.s`), `S_guard` excludes `46` mod `2^21`, `20` mod `2^13`, and `22` mod `2^13`, certifying `eta_guard <= 0.005148893` (`delta_bad_f <= 3.6884e-63`). Every `home_block_p256` Stage-2 comparison checks `(w1_a - w1_b + 46) mod 2^21 <= 92` (`add x17,x17,#46; cmp x17,#92`, accepting `93` residues mod `2^21`), guaranteeing zero false negatives on good collisions. In `ledger.py`, all candidate/request/difference-window widths are derived directly from `BAD0_RESIDUES = 46` with full two-sided `[-23,+23]` thickening: `G0_PAIR_RES = 4 * BAD0_RESIDUES + 2 = 186` (`[-92,+92]` = `185` residues + `1` boundary), `G0_2M_RES = 6 * BAD0_RESIDUES + 2 = 278` (adding both wrap strips + `1` boundary), and `G0_DIFF_RES = 8 * BAD0_RESIDUES + 8 = 376` (`[-92,+92]` + both `+/-2^21` wrap strips + `eta in {-1,0}` endpoint shifts), cross-asserted live against all 8 Stage-2 sites in `home_b_p256.s`.

## 5. Survival, Flush Convolution, Probing, and Capacity Tails (`lemmas.md`)

1. **Chen-Stein Stopping:** `N_G = 2^60`, `G_GRP = 225,000`, `SEGS_PER_GRP = 15,360,000`, `L_SEG = B_Y = 2^24`, `M_X = 8` certify `mu_g >= 9.827722051` and `p_no_coll_full <= 5.3936e-05`.
2. **Abel-Summation `L_LAG = 47` Flush Convolution:** `mu_fl_1 >= 14758.281840`, `mu_fl_2 >= 658.213139`, `delta_flush_1leaf <= 2.0657e-07`, `max_flush_prob_g <= 4.0794e-06`, `E_factor <= 0.282905086`.
3. **Lemma 4B Forward Probing (`PROBE_CAP = 42`) & Capacity Tails:** `load_slot_asymp <= 0.394920`, `delta_probe_fixed <= 1.3826e-08`, `delta_cand_fixed <= 2.4988e-07`, `delta_req_fixed <= 4.3814e-07`, `delta_res_blk_coll <= 7.7601e-45`, `delta_cap_tot <= 6.9332e-06`.
4. **Global Failure Budget (`ledger.py` exact `Fraction` sum):** `delta_fail_det = Phase 0 (1.7039e-06) + capacity (6.9332e-06) + rejection (5.9447e-124) + zero-batch (2.4017e-37) + guard (3.6884e-63) <= 8.6371e-06`. Adding the dominant non-collision term `p_no_coll_full <= 5.3936e-05` gives `delta_tot = p_no_coll_full + delta_fail_det <= 6.2573e-05`, hence `lo_run = 1 - delta_tot >= 0.999937427460427` and `p_gate * lo_run >= 39/100` (with `p_gate >= 0.390024404817504`).
5. **Spitzer-Renewal Probing & Resampling:** Actual-bucket classwise Poissonization and 2-slot Spitzer-Renewal (`PROBE_BLK = 32`) certify `row_home_cold <= 1.1915` insns/inc.

## 6. Distributed Round R1-R4 Resolution (`cand_res_wc = 9,422,588`)

Identical deadlock-free R1-R4 protocol over `route_p256.s` 1-packet FIFOs (`res_1endpt_wc = 3,510,417`, `res_final_verify_wc = 2,401,754`, `rcb_dbl_wc = 2086`, `rcb_add_wc = 2388`), matching `+/-46` mod `2^21` with 8-bit `L0_TAG` in Round R2 and verifying `Q = [x]P` in Round R4 via complete RCB-2016 arithmetic.

## 7. Certified Pure-`Fraction` Cost Ledger (`ledger.py`)

Every row is parsed verbatim from the 16 assembled `.s` units (`39,540` instructions, `158,160 B .text`) and evaluated in exact `fractions.Fraction` arithmetic:

| Ledger Row | Instructions per X-Incidence (ceil) | Share of `E_run` |
|---|---:|---:|
| `leaf_hot` (`fwd = 45.7963`, `bwd = 343.9167`, `perY = 1.5721`) | `<= 391.2851` | `93.016%` |
| `xport_hot` (`btx_512 = 769`, `r1 = 2836`, `hb = 2330` over 512 recs) | `<= 26.6524` | `6.336%` |
| `home_cold` (Spitzer-Renewal probe + Stage-1/2 + `CAND_BUF` writes) | `<= 1.1915` | `0.283%` |
| `phase0` (unconditional 2-stage 4-collision Octad mining + Sidon filter) | `<= 0.7077` | `0.168%` |
| `zero_init` (full contiguous `zero_zva_2048` across `N_H` + `N_G`) | `<= 0.5645` | `0.134%` |
| `cap_tail` (`delta_fail_det * W_opened_wc`) | `<= 0.2003` | `0.048%` |
| `tbl_build` (66 rescaled Toom-6 sub-tables + 7 kept 5w tables on `N_G = 2^60`) | `<= 0.0489` | `0.012%` |
| `sync_res` (group barriers + seed broadcast + R1-R4 resolution + extract) | `<= 0.0146` | `0.003%` |
| `grp_drain` (final partial-buffer drain) | `<= 0.0001` | `0.000%` |
| **Total Effective Work per X-Incidence (`E_run / E_inc_open`)** | **`<= 420.664746`** | **`100.000%`** |

Multiplying `E_run` (`<= 2^135.547158` instructions, `<= 2^125.581374` units) by `p_gate <= 0.390024404817505` and adding the 256-instruction startup gate budget yields:

- **Primary Certified Bound (`+ls64`):** `124.223009495976036` (`31055752373994009/250000000000000`)
- **Exact `no-LS64` Sensitivity (ARMv8.0-A scalar):** `124.505439388108983` (`+90.96` insts/inc)
- **Exact `256B-ZVA` Sensitivity:** `124.236497787461373` (`+3.96` insts/inc)
- **Exact `sw8-13st` Sensitivity:** `124.548607341219019` (`+106.51` insts/inc)
